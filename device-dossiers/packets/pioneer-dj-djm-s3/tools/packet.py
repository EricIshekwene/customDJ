"""Pioneer DJ DJM-S3 packet: two-channel scratch mixer. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/pioneer-dj-djm-s3/ (manual, pictures, work/top.json, rear.json, front.json, cameras).

Where the numbers come from
  M8, M7, M11   vector drawings of the manual, true to scale: 230.0 x 305.0 plate, 319.58 with the terminal (published 319.5)
  TOP, REAR     the maker's straight renders. The final printing differs from the manual drawing in a few places: the render counts
  HERO          the maker's three-quarter render, solved to 0.01 mm on 380 printed marks: heights, side wall, front wall, colours
Heights h count from the top face (z 87.5 above the desk)."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-djm-s3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
MAN, QS = "manual/DJM-S3_DRI1525A_manual.pdf", "manual/DJM-S3_DRH1473B_quickstart_manual.pdf"
P.source("M8", MAN, page=8, title="Operating instructions p.8: control panel from above, true to scale", tag="drw", tol=0.12)
P.source("M7", MAN, page=7, title="Operating instructions p.7: rear panel, true to scale", tag="drw", tol=0.1)
P.source("M11", MAN, page=11, title="Operating instructions p.11: front panel with both headphones sockets", tag="drw", tol=0.3)
P.source("M9", MAN, page=9, title="Operating instructions p.9: names and functions of the controls")
P.source("Q14", QS, page=14, title="Quick start guide p.14: specifications")
P.source("TOP", "pioneerdj_djm-s3_1.png", title="Maker render straight from above, 2,609 x 3,574 px", tag="photo", tol=0.12)
P.source("REAR", "pioneerdj_djm-s3_2.png", title="Maker render straight from behind, 3,500 x 1,631 px", tag="photo", tol=0.12)
P.source("HERO", "pioneerdj_djm-s3_3.png", title="Maker render, three-quarter view, 3,500 x 2,902 px", tag="photo", tol=0.3)
P.source(
    "SET",
    "pioneerdj_djm-s3_4.png",
    title="Maker picture: the mixer between two turntables, seen from the front",
    tag="photo",
    tol=0.6,
)
P.source(
    "C_TRIM",
    "4193ACD6-F292-49CA-8EE2-1FB94344446E.jpg",
    title="Maker close-up: input selector, TRIM and terminal",
    tag="photo",
    tol=0.4,
)
P.source(
    "C_XF", "96449695-F545-46CD-8CBC-B6F903184B70.jpg", title="Maker close-up: crossfader and its scale", tag="photo", tol=0.4
)
P.source(
    "C_CUE",
    "B3136E52-5EF8-4B99-AB2F-B60ED32A9846.jpg",
    title="Maker close-up: COLOR knob, FILTER and CUE keys",
    tag="photo",
    tol=0.4,
)
P.source(
    "C_34", "8698B52F-41F3-4628-B905-D3ECA8F9A714.jpg", title="Maker close-up: three-quarter view, 500 px", tag="photo", tol=0.6
)
P.source("C_REAR", "D0848710-480E-4F87-861A-37EE9793FE78.jpg", title="Maker close-up: rear panel, 500 px", tag="photo", tol=0.6)
P.source(
    "C_FRONT",
    "1F6A264F-BAC1-4105-9DD6-33D28F13DB7F.jpg",
    title="Maker close-up: front left corner with both headphones sockets",
    tag="photo",
    tol=0.5,
)
P.source(
    "MOOD",
    "3FA0DC58-592E-42DF-AD39-167E0D826E24.jpg",
    title="Maker picture: the mixer in use, seen from the front",
    tag="photo",
    tol=0.8,
)
P.source(
    "NEWS",
    "65A5CD48-846C-4F19-AF35-A7B1CD8B4509.jpg",
    title="Maker news 2017: photo of the mixer between two turntables",
    tag="photo",
    tol=0.8,
)
P.source(
    "S_TOP",
    "sera_pioneer-djm-s3-top-down-flat-xl.jpg",
    title="Software partner's page: straight from above",
    tag="photo",
    tol=0.4,
)
P.source("S_REAR", "sera_pioneer-djm-s3-reverse-xl.jpg", title="Software partner's page: rear", tag="photo", tol=0.4)
P.source(
    "S_ANGLE",
    "sera_pioneer-djm-s3-top-down-angle-xl.jpg",
    title="Software partner's page: angled from above",
    tag="photo",
    tol=0.4,
)
P.source("SP_CAP", "knob-sld-7__26351.1556868514.png", title="Spare part photo: fader cap DAC2935", tag="photo", tol=0.6)
P.source("SP_FADER", "DCV1010__86980.1568310756.webp", title="Spare part photo: channel fader DCV1010", tag="photo", tol=0.8)
P.source(
    "SP_BOARD",
    "DWX4145__13254.1569333817.jpg",
    title="Spare part photo: channel fader board DWX4145 of the DJM-S3",
    tag="photo",
    tol=0.8,
)
P.source(
    "SP_POT",
    "control-ch1-hi-mid-low-vr1-vr3-vr5-3__21526.1556868553.jpg",
    title="Spare part photo: rotary control DCS1116",
    tag="photo",
    tol=0.8,
)
P.source(
    "SP_POT2",
    "control-headphone-level-vr15-3__23111.1556868554.jpg",
    title="Spare part photo: rotary control DCS1117",
    tag="photo",
    tol=0.8,
)
P.source(
    "SP_XLR",
    "jack-master-out-1-l-r-ja3101-ja3102-3__81606.1556868594.jpg",
    title="Spare part photo: XLR socket DKB1093",
    tag="photo",
    tol=0.8,
)
P.source(
    "SP_USB",
    "usb-b-port-jack-connector-pioneer-ddj-cdj-djm-xdj-8__02917.1556868595.webp",
    title="Spare part photo: USB socket DKN1237",
    tag="photo",
    tol=0.8,
)
P.source("SP_DC", "DKN1649__60070.1677597417.png", title="Spare part photo: DC IN socket DKN1649", tag="photo", tol=0.8)
P.source("SP_MINI", "XKN3017__95031.1673029514.webp", title="Spare part photo: 3.5 mm socket XKN3017", tag="photo", tol=0.8)
P.source(
    "SP_STOP", "DNK5888__58669__73714.1642780356.webp", title="Spare part photo: fader cap stopper DNK5888", tag="photo", tol=0.8
)
P.source("SP_PSU", "DWR1571__22149.1568312326.webp", title="Spare part photo: AC adaptor DWR1571", tag="photo", tol=2)
PG = "https://www.bonedo.de/artikel/einzelansicht/pioneer-djm-s3-test.html"
P.source(
    "B_LEFT", "bonedo_02_Pioneer_DJM-S3.jpg", title="Tester's photo of a real unit: left end, top and front", tag="photo", tol=0.4
)
P.source(
    "B_REAR",
    "googleapis_01_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: rear panel straight on",
    tag="photo",
    tol=0.3,
)
P.source(
    "B_FRONT", "googleapis_03_Pioneer_DJM-S3.jpg", title="Tester's photo of a real unit: front and top", tag="photo", tol=0.4
)
P.source(
    "B_HERO",
    "googleapis_06_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: whole unit, lights off",
    tag="photo",
    tol=0.4,
)
P.source(
    "B_FADER",
    "googleapis_12_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: faders and slide switches",
    tag="photo",
    tol=0.3,
)
P.source(
    "B_PANEL",
    "bonedo_14_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: rear half of the panel, lights off",
    tag="photo",
    tol=0.3,
)
P.source(
    "B_KEYS",
    "bonedo_15_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: CUE and FILTER keys unlit, COLOR knobs",
    tag="photo",
    tol=0.3,
)
P.source(
    "B_SEL",
    "googleapis_16_Pioneer_DJM-S3.jpg",
    title="Tester's photo of a real unit: input selector, TRIM and EQ knobs",
    tag="photo",
    tol=0.3,
)
P.source(
    "B_BOX",
    "bonedo_051_Pioneer_DJM-S3.jpg",
    title="Tester's photo: unit with papers, USB cable and AC adaptor",
    tag="photo",
    tol=2,
)
P.source(
    "USED",
    "long-mcquade_lg_59_ee0a44eb196ac3e59ff34c27f3d2e5df_IMG_20250107_111919289_HDR_AE.webp",
    title="Used unit in a shop, from above: wear, lights off",
    tag="photo",
    tol=1,
)
P.source("TEST", url=PG, title="Test of the unit (German): its own photos and remarks", kind="page")
P.source(
    "NEWSPAGE",
    url="https://www.pioneerdj.com/en/news/2017/djm-s3-serato-dj-and-serato-dvs-enabled-2-channel-mixer/",
    title="Maker news of 7 September 2017",
    kind="page",
)
T, R, F = P.drawing("work/top.json", "M8"), P.drawing("work/rear.json", "M7"), P.drawing("work/front.json", "M11")

# ---- helpers ---------------------------------------------------------------------------------------------------------------
H = R["F4"].z1  # desk to the top face
W, D = T["F11"].w, T["F11"].h
FOOT = drw(3.0, "M7", "lower edge of the case (the feet F0 and F1 stand 3.0 out)", 0.1)
FY = photo(303.93, "HERO", "front wall, read on the solved picture", 0.1)
RY = est(
    1.57,
    "the rear flange of the side sheets lies as far inside the plate as the front wall (1.07); the panel lies behind it, one sheet of 0.5",
    0.7,
)
top = lambda v, how, tol=0.12: photo(v, "TOP", how, tol)
rear = lambda v, how, tol=0.1: photo(v, "REAR", how, tol)
hero = lambda v, how, tol=0.3: photo(v, "HERO", how, tol)
mdr = lambda v, how, tol=0.1: drw(v, "M7", how, tol)
tdr = lambda v, how, tol=0.12: drw(v, "M8", how, tol)


def pol(r, deg):
    """a point round a centre: degrees from the rear edge, clockwise seen from above"""
    a = math.radians(deg)
    return round(r * math.sin(a), 3), round(-r * math.cos(a), 3)


def ring(cx, cy, r, n=48):
    return [
        [round(cx + r * math.cos(2 * math.pi * i / n), 3), round(cy + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
    ]


def arc(cx, cy, r, a0, a1, n=6):
    """points on a circle, degrees counted from +x toward +y"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=5):
    w, d = w / 2 - r, d / 2 - r
    return (
        arc(cx + w, cy + d, r, 0, 90, n)
        + arc(cx - w, cy + d, r, 90, 180, n)
        + arc(cx - w, cy - d, r, 180, 270, n)
        + arc(cx + w, cy - d, r, 270, 360, n)
    )


def grooves(angles, dia, r0, h0, r1, h1, foot, top):
    """round grooves milled into a leaning side: the cutter's axis runs from radius r0 at height h0 to r1 at h1; it ends round at foot"""
    k, out = (r1 - r0) / (h1 - h0), []
    for a in angles:
        b = foot + dia / 2
        r = r0 + k * (b - h0)
        out.append(dict(ball=dia, at=[*pol(r, a), round(foot, 3)], cut=True))
        out.append(
            dict(
                cyl=[dia, round((top - b) * math.hypot(1, k) + 1.0, 3)],
                at=[*pol(r, a), round(b, 3)],
                axis=[*pol(k, a), 1.0],
                cut=True,
            )
        )
    return out


def cross(length, width, z, depth):
    """the cross recess of a screw head"""
    return [
        dict(box=[a, b, depth + 1.0], at=[0, 0, round(z - depth, 3)], cut=True) for a, b in ((length, width), (width, length))
    ]


BLACK, INK = "#101011", "#dcdcdc"

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Pioneer DJ",
    model="DJM-S3",
    maker="Pioneer DJ Corporation (today AlphaTheta)",
    category="mixer",
    mixer_channels=2,
    layout="two-channel scratch mixer for Serato DJ and DVS",
    year_released=tp(2017, "NEWSPAGE", "launch news of 7 September 2017; the manual says (c) 2017"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T["F11"].r,
    published=dict(
        width_mm=pub(230.0, "Q14"),
        depth_mm=pub(319.5, "Q14", "with the terminal at the rear and the sockets in front"),
        height_mm=pub(107.9, "Q14", "to the pointer of the EQ knobs"),
        weight_kg=pub(3.0, "Q14"),
    ),
    measured=dict(
        depth_with_terminal_and_sockets=tdr(319.58, "305.0 plate + 13.6 terminal + 0.98 front socket", 0.15),
        height_to_eq_pointer=rear(107.81, "rear camera, pointer of the HI knobs", 0.1),
        plate_overhang_side=mdr(1.5, "plate 230.0, case 227.0"),
        plate_overhang_front=305.0 - FY,
        gap_under_plate=mdr(0.3, "case top 85.2, plate from 85.5"),
    ),
    feet=dict(count=4, dia_mm=9.4, centres_mm=[[32.5, 29], [197.5, 29], [32.5, 275], [197.5, 275]]),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1f1f20",
        top_color="#242425",
        legend_color=INK,
        legend_dim_color="#d0d0d0",
        top_roughness=0.5,
        top_metalness=0.15,
        body_roughness=0.6,
        top_plate_mm=2.0,
        top_plate_color="#242425",
    ),
    size_note="the batch list gave 320.4 mm depth; the quick start guide says 319.5 and the drawing measures 319.58",
)
P.materials = [
    dict(
        part="top cover plate",
        material="painted sheet metal, 2.0 mm",
        finish="black: gloss with multicoloured fine glitter behind, satin with the same glitter in front",
        color="#242425",
        src="TOP",
    ),
    dict(
        part="front, sides", material="painted steel sheet (est)", finish="black, fine satin texture", color="#2c2c2d", src="HERO"
    ),
    dict(part="rear panel", material="painted steel sheet (est)", finish="black, satin", color="#1f1f20", src="REAR"),
    dict(part="printing", material="screen print", finish="light grey, not pure white", color=INK, src="TOP"),
]
P.specs = dict(
    power="DC 12 V, 600 mA, from the AC adaptor in the box (100 to 240 V, 12 V 2 A)",
    weight_kg=3.0,
    audio="48 kHz, 24 bit",
    midi="USB, 2.0",
    inputs="2 PHONO (RCA), 2 LINE (RCA), 1 AUX (RCA), 1 MIC (6.35 mm TS)",
    outputs="MASTER 1 (XLR), MASTER 2 (RCA), PHONES (6.35 mm and 3.5 mm)",
    usb="type B, 1",
    src="Q14",
)
P.io = [
    dict(panel="rear", what="RCA pairs: MASTER 2, CH 2 PHONO and LINE, CH 1 PHONO and LINE, AUX", count=6),
    dict(panel="rear", what="XLR male, MASTER 1 L and R", count=2),
    dict(panel="rear", what="MIC 6.35 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="rear", what="power switch", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
]
P.check("overall width", T["F11"].w, 230.0, "Q14", 0.5)
P.check("overall depth with terminal and front socket (top drawing)", 319.58, 319.5, "Q14", 0.5)
P.check("overall depth (top render: terminal tip to socket face)", 319.6, 319.5, "Q14", 0.5)
P.check("overall height to the EQ pointer (rear render)", 107.81, 107.9, "Q14", 0.5)
P.check("width of the case front, rear drawing against top drawing", R["F4"].w, 230.0, "Q14", 0.5)

# ---- 3. pieces of the case ---------------------------------------------------------------------------------------------------
# All case sheets are placed at the middle of the body (115, 152.5); their own z counts from the height given in P.place.
SX = lambda x: round(float(x) - 115.0, 3)
SY = lambda y: round(float(y) - 152.5, 3)
FYv, RYv, SHEET = float(FY), float(RY), 0.5
thin = rear(0.5, "cut edge of the side sheet at the notch in the lower rear corner; the rims of the screw holes are as deep", 0.2)


def cone(d0, d1, deep, hole=None, at=None, axis=None, through=4.0):
    """a screw dish pressed into a wall: d0 at the surface, d1 at the bottom, then straight through"""
    hole = hole or d1
    return dict(
        rz=[[0, -through], [hole / 2, -through], [hole / 2, -deep], [d1 / 2, -deep], [d0 / 2, 0], [d0 / 2, 1.0], [0, 1.0]],
        at=at,
        axis=axis,
        cut=True,
    )


# rear wall and bottom from one sheet: the lower edge of the rear wall is a bend. Outline of the wall from the render
half_wall = [
    [212.5, 77.75],
    [219.4, 77.75],
    [219.75, 78.15],
    [222.9, 78.15],
    [226.2, 78.15],
    [226.85, 77.4],
    [226.85, 4.57],
    [223.5, 4.57],
    [223.5, 3.7],
]
wall = (
    [[17.5 + 1, 85.2]]
    + [[211.5, 85.2]]
    + arc(211.5, 84.2, 1.0, 90, 0, 4)[1:]
    + half_wall
    + [[230 - x, z] for x, z in half_wall[::-1]]
    + arc(18.5, 84.2, 1.0, 180, 90, 4)
)
TAB = (
    [[111.4, 6.1], [111.4, 9.5]]
    + arc(112.2, 9.5, 0.8, 180, 0, 6)[1:]
    + [[113.0, 8.3], [113.9, 8.3], [114.2, 8.5], [115.8, 8.5], [116.1, 8.3], [117.0, 8.3]]
    + arc(117.8, 9.5, 0.8, 180, 0, 6)
    + [[118.6, 6.1]]
    + arc(118.0, 6.1, 0.6, 0, -90, 3)[1:]
    + arc(112.0, 6.1, 0.6, -90, -180, 3)[:-1]
)
Z0 = 3.0
SZ = lambda z, base=Z0: round(float(z) - base, 3)
cut_wall = lambda pts: dict(pts=[[SX(x), SZ(z)] for x, z in pts], d=6, at=[0, SY(RYv + 0.5), 0], cut=True)
P.part(
    "chassis",
    "Chassis sheet: rear panel and bottom plate",
    "chassis",
    dict(
        w=mdr(223.7, "rear wall behind the flanges, x 3.15 to 226.85"),
        d=est(301.9, "from the rear panel to the front wall; the bottom is not pictured", 1.0),
        h=mdr(82.2, "z 3.0 to 85.2"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        thickness=est(1.0, "not seen; the rear wall must carry the sockets, thicker than the 0.5 mm side sheets", 0.4),
        lower_bend_r=rear(0.7, "dark band along the lower edge, z 3.0 to 3.7", 0.2),
        shoulder_z=rear(78.15, "step of the panel below the corner flanges"),
        top_strip_x=rear(212.5, "the upper strip runs from x 17.5 to 212.5 with round corners r 1"),
        usb_opening_w=mdr(9.6, "hole round the USB shell", 0.2),
        power_opening_dia=mdr(10.0, "hole round the power button"),
        dc_opening_dia=mdr(8.0, "hole round the DC socket"),
        tab_opening_w=rear(7.2, "punched opening with a tongue, x 111.4 to 118.6, z 5.5 to 10.3"),
        tab_tongue_w=rear(4.0, "tongue between the two arms, down to z 8.3"),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="REAR",
        tol=0.15,
        base="lower edge of the case, 3.0 above the desk; x and y from the middle of the body",
        solids=[
            dict(pts=[[SX(x), SZ(z)] for x, z in wall], d=1.0, at=[0, SY(RYv + 0.5), 0]),
            dict(
                pts=[
                    [SY(y), SZ(z)]
                    for y, z in [
                        [RYv, 3.75],
                        [RYv + 0.05, 3.43],
                        [RYv + 0.2, 3.2],
                        [RYv + 0.42, 3.05],
                        [RYv + 0.7, 3.0],
                        [303.4, 3.0],
                        [303.4, 4.0],
                        [RYv + 1.0, 4.0],
                        [RYv + 1.0, 3.75],
                    ]
                ],
                d=217.0,
                turn=90,
            ),
            cut_wall([[18.95, 21.0], [18.95, 26.6], [15.95, 30.0], [12.35, 30.0], [9.35, 26.6], [9.35, 21.0]]),
            dict(cyl=[10.0, 6], at=[SX(217.2), SY(RYv + 3), SZ(25.3)], axis=[0, -1, 0], cut=True),
            dict(cyl=[8.05, 6], at=[SX(204.3), SY(RYv + 3), SZ(26.3)], axis=[0, -1, 0], cut=True),
            cut_wall(rr(3.1, 7.1, 1.0, 16.0, 58.2)),
            cut_wall(TAB),
            dict(box=[9.0, 0.3, 7.0], at=[0, SY(RYv + 3.2), SZ(4.4)], colour="#b4b4b4", metal=True),
        ],
    ),
    material="steel sheet (est), painted on the outside",
    colour="#1f1f20",
    finish="black satin, light grey print",
    detail=[
        "Behind the punched opening at the lower middle a bright bare sheet shows.",
        "The lock slot, the power button, DC IN and USB stand in holes of this wall; the other sockets cover their holes.",
        "The upper corners step down to z 78.15, where the flanges of the side sheets come round.",
    ],
    refs=[
        ("M7", "outline, all holes and print"),
        ("REAR", "the same in the final artwork, bends and gaps"),
        ("C_REAR", "the panel at 500 px"),
        ("S_REAR", "the panel at 1,800 px"),
    ],
    build=[
        "Pull the wall outline up as a 1.0 mm sheet, join it to the bottom with a 0.7 mm bend.",
        "Cut the holes, then the punched opening with its tongue.",
        "Put a bright sheet 3 mm behind the punched opening.",
    ],
    unknown=["everything on the bottom: screws, vents, label (no picture from below was found)", "sheet thickness"],
)

flange = (
    [[228.5, 85.2], [213.6, 85.2], [213.6, 78.15], [222.9, 78.15]]
    + arc(222.9, 76.15, 2.0, 90, 0, 5)[1:]
    + [[224.9, 69.0], [225.4, 67.9], [226.1, 66.7], [226.5, 64.9], [226.1, 63.1], [225.4, 61.9], [224.9, 60.8], [224.9, 6.2]]
    + arc(225.8, 6.2, 0.9, 180, 270, 4)[1:]
    + [[228.5, 5.3]]
)
Z1 = 3.3
SIDE_Y, SIDE_Z = (18.1, 150.1, 282.1), (65.2, 13.6)
P.part(
    "side_sheet",
    "Side sheet with rear flange",
    "panel",
    dict(
        w=rear(14.9, "from the outside to the end of the upper rear flange, x 213.6 to 228.5"),
        d=hero(297.1, "y 1.07 to 298.2"),
        h=mdr(81.9, "z 3.3 to 85.2"),
    ),
    look=dict(type="panel"),
    dims=dict(
        thickness=thin,
        bend_r=hero(1.0, "round lower and rear edge", 0.3),
        rear_flange_w=rear(3.6, "x 224.9 to 228.5"),
        upper_flange_w=rear(14.9, "above z 78.15"),
        lower_lip_w=rear(3.65, "x 224.85 to 228.5, z 3.3 to 3.8", 0.2),
        dish_dia=hero(10.2, "bright cone at the surface, six dishes fitted", 0.2),
        dish_floor_dia=hero(7.5, "at 0.55 deep", 0.2),
        dish_depth=hero(0.55, "best fit of six dishes", 0.15),
        hole_dia=hero(6.8, "black hole round the screw", 0.3),
        front_corner_cut=hero(1.8, "45 degree cut of the lower front corner", 0.3),
        seam_gap=hero(0.4, "between this sheet and the front sheet, y 298.2 to 298.6", 0.15),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="HERO",
        tol=0.2,
        base="lower edge of the side sheet, 3.3 above the desk; x and y from the middle of the body; the right sheet",
        solids=[
            dict(
                pts=[
                    [SX(x), SZ(z, Z1)]
                    for x, z in [[228.5, 85.2], [228.5, 4.3]]
                    + arc(227.5, 4.3, 1.0, 0, -90, 4)[1:]
                    + [[224.85, 3.3], [224.85, 3.8], [227.5, 3.8]]
                    + arc(227.5, 4.3, 0.5, -90, 0, 3)[1:]
                    + [[228.0, 85.2]]
                ],
                d=296.13,
                at=[0, SY(150.135), 0],
            ),
            dict(pts=[[SX(x), SZ(z, Z1)] for x, z in flange], d=SHEET, at=[0, SY(1.07 + SHEET / 2), 0]),
            dict(
                xy=[[SX(x), SY(y)] for x, y in arc(227.5, 2.07, 1.0, 0, -90, 5) + arc(227.5, 2.07, 0.5, -90, 0, 4)],
                h=79.9,
                at=[0, 0, SZ(5.3, Z1)],
            ),
            dict(
                pts=[[SY(y), SZ(z, Z1)] for y, z in [[296.4, 3.0], [298.6, 3.0], [298.6, 5.95], [298.2, 5.95]]],
                d=12,
                at=[113.0, 0, 0],
                turn=90,
                cut=True,
            ),
            dict(box=[8, 1.4, 1.6], at=[113.0, SY(2.6), SZ(3.8, Z1)], cut=True),
        ]
        + [cone(10.2, 7.5, 0.49, 6.8, at=[113.5, SY(y), SZ(z, Z1)], axis=[1, 0, 0]) for y in SIDE_Y for z in SIDE_Z],
    ),
    material="steel sheet (est), painted",
    colour="#171718",
    finish="black, fine satin texture; the cones of the six dishes catch the light",
    detail=[
        "Six round dishes for the side screws in two rows, 132.0 mm apart.",
        "At the rear the sheet turns inward: a narrow flange, wider above z 78.15.",
        "Only the right sheet has the small round notch in the flange at z 64.9; leave it out on the left one.",
    ],
    refs=[
        ("HERO", "the whole right side with its six screws"),
        ("REAR", "flanges, bends and cut edges from behind"),
        ("M7", "outline of the flanges"),
        ("C_34", "the right side again"),
    ],
    build=[
        "Bend the lower and the rear edge with r 1, sheet 0.5.",
        "Press the six dishes: cone 10.2 to 7.5, 0.55 deep, hole 6.8.",
        "Mirror it for the left side.",
    ],
    unknown=["the left end is not pictured: its screws are taken as the mirror image"],
)
plan_c = (
    [[-113.5, SY(298.6)]]
    + arc(-111.2, SY(FYv) - 2.3, 2.3, 180, 90, 6)
    + arc(111.2, SY(FYv) - 2.3, 2.3, 90, 0, 6)
    + [[113.5, SY(298.6)], [113.0, SY(298.6)]]
    + arc(111.2, SY(FYv) - 2.3, 1.8, 0, 90, 6)
    + arc(-111.2, SY(FYv) - 2.3, 1.8, 90, 180, 6)
    + [[-113.0, SY(298.6)]]
)
FRONT_SCREWS = [(10.5, 75.5), (57.5, 75.5), (172.5, 75.5), (219.5, 75.5), (10.5, 11.0), (219.5, 11.0)]
Z2 = 3.1
P.part(
    "front_sheet",
    "Front sheet, bent round both corners",
    "panel",
    dict(
        w=mdr(227.0, "x 1.5 to 228.5"),
        d=hero(5.33, "it runs back along both ends to y 298.6", 0.15),
        h=hero(82.1, "z 3.1 to 85.2"),
    ),
    look=dict(type="panel"),
    dims=dict(
        thickness=est(0.5, "as the side sheets; its own cut edge is not seen", 0.3),
        corner_r=hero(2.3, "both front corners, outside", 0.3),
        lower_bend_r=hero(1.0, "round lower edge", 0.3),
        dish_dia=hero(9.3, "light cone round each of the six screws", 0.2),
        dish_floor_dia=hero(7.8, "at 0.4 deep", 0.2),
        dish_depth=hero(0.4, "fitted on the lower left rims", 0.15),
        phones_635_hole_dia=hero(12.75, "light rim round the large socket", 0.2),
        phones_35_hole_dia=hero(9.2, "hole round the small socket", 0.2),
    ),
    profile=dict(
        kind="sheet",
        c="photo",
        src="HERO",
        tol=0.2,
        base="lower edge of the front, 3.1 above the desk; x and y from the middle of the body",
        solids=[
            dict(
                inset=[[1.0, 0], [0.62, 0.08], [0.29, 0.29], [0.08, 0.62], [0, 1.0]],
                w=227.0,
                d=20.0,
                r=2.3,
                at=[0, SY(FYv) - 10.0, 0],
                within=dict(box=[240, 5.33, 4], at=[0, SY(FYv) - 2.665, -1]),
            ),
            dict(xy=plan_c, h=81.1, at=[0, 0, 1.0]),
        ]
        + [cone(9.3, 7.8, 0.4, 7.8, at=[SX(x), SY(FYv), SZ(z, Z2)], axis=[0, 1, 0]) for x, z in FRONT_SCREWS]
        + [
            dict(cyl=[12.75, 6], at=[SX(28.98), SY(FYv) - 4, SZ(53.6, Z2)], axis=[0, 1, 0], cut=True),
            dict(cyl=[9.2, 6], at=[SX(50.98), SY(FYv) - 4, SZ(53.6, Z2)], axis=[0, 1, 0], cut=True),
        ]
        + [dict(cyl=[9.6, 0.6], at=[SX(x), SY(FYv) - 3.9, SZ(z, Z2)], axis=[0, 1, 0], colour="#0a0a0a") for x, z in FRONT_SCREWS],
    ),
    material="steel sheet (est), painted",
    colour="#2c2c2d",
    finish="black, fine satin texture",
    detail=[
        "Two logos are printed on it (left blank here).",
        "Six round holes with a light, coned rim; the screws sit 1.9 mm behind the wall.",
    ],
    refs=[
        ("HERO", "the whole front with its holes and sockets"),
        ("C_FRONT", "left corner with both sockets"),
        ("SET", "straight front view between two turntables"),
        ("M11", "drawing with both sockets"),
    ],
    build=[
        "Bend one 0.5 mm sheet round both ends with r 2.3 and round the lower edge with r 1.",
        "Cut six coned holes and the two socket holes.",
        "Leave a 0.4 mm seam to the side sheets.",
    ],
)
P.part(
    "top_cover",
    "Top cover plate",
    "plate",
    dict(
        w=W, d=D, h=hero(2.0, "thickness seen in the fader slots (1.92, 2.0, 2.04) and in the rear drawing (85.5 to 87.5)", 0.1)
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=T["F11"].r,
        lower_chamfer=rear(0.3, "bright line along the lower edge", 0.1),
        screw_dish_dia=top(7.3, "painted dish round each of the ten screws, at the surface"),
        screw_dish_floor_dia=hero(6.2, "at 0.75 deep", 0.2),
        screw_dish_depth=hero(0.75, "read on the solved picture", 0.2),
        knob_hole_dia=est(9.0, "hidden below the skirts of the knobs; wide enough for the bush of the control", 2.0),
        gloss_edge_y_sides=top(159.17, "lower end of the gloss black field left and right"),
        gloss_edge_y_middle=top(164.65, "the same between x 57.3 and 172.6"),
    ),
    profile=dict(
        kind="plate",
        c="drw",
        src="M8",
        tol=0.12,
        base="underside of the plate, 85.5 above the desk",
        inset=[[0.3, 0], [0, 0.3], [0, 2.0]],
    ),
    material="sheet metal, painted",
    colour="#242425",
    finish="gloss black with fine multicoloured glitter down to y 159 to 165, satin black in front of it",
    detail=[
        "All glitter grains are 0.1 to 0.3 mm, sparse, in white, blue, green, orange and red.",
        "Ten screw dishes are pressed into it and painted with it: 7.3 mm wide at the surface, 6.2 mm at 0.75 mm depth.",
        "The two sunk frames of the CROSS F. switches are pressed 0.7 mm into it.",
    ],
    refs=[
        ("M8", "outline, openings and print"),
        ("TOP", "final artwork and glitter"),
        ("HERO", "thickness, gloss and satin fields"),
        ("S_TOP", "the same from the partner's page"),
    ],
    build=[
        "Cut the outline with r 3 corners, 2.0 thick, 0.3 chamfer below.",
        "Press ten screw dishes and the two sunk frames, cut slots, key holes and the window.",
        "Two paint fields: gloss behind, satin in front of the edge in extra.fields, both with glitter.",
        "Then print.",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=R["F0"].w, h=FOOT),
    look=dict(type="foot"),
    profile=dict(kind="revolve", c="drw", src="M7", tol=0.1, base="the desk", rz=R.revolve("F0", 197.5, 0.0)),
    material="rubber",
    colour="#060606",
    finish="matt",
    refs=[("M7", "side outline"), ("REAR", "both rear feet between case and desk"), ("HERO", "front right foot")],
    build=["Turn the outline; the domed sole is 5.6 wide."],
    unknown=["depth of the feet under the unit: seen only as a shadow line, y 29 and y 275"],
)


# ---- screws ------------------------------------------------------------------------------------------------------------------
def screw(id, name, dia, h, rz, c_len, c_w, src, refs, how, dims=None, colour="#141415", unknown=(), **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(dia, src, how, 0.2), h=h),
        look=dict(type="screw", style="cross"),
        dims=dict(
            cross_w=photo(c_len, src, "length of the cross", 0.2),
            cross_arm_w=photo(c_w, src, "width of its arms", 0.1),
            **(dims or {}),
        ),
        profile=dict(
            kind="revolve",
            c="photo",
            src=src,
            tol=0.2,
            base="the seat of the head",
            rz=rz,
            solids=[dict(rz=rz)] + cross(c_len, c_w, rz[-1][1], 0.9),
        ),
        material="steel, black coated",
        colour=colour,
        finish="black, half gloss",
        refs=refs,
        build=["Turn the head, cut the cross 0.9 deep."],
        unknown=["thread size and length (hidden)", *unknown],
        **kw,
    )


screw(
    "screw_top",
    "Screw of the top plate",
    6.0,
    hero(0.65, "face 0.1 below the plate, seat 0.75 below it", 0.15),
    [[0, 0], [3.0, 0], [3.0, 0.15], [2.45, 0.65], [0, 0.65]],
    2.2,
    0.5,
    "TOP",
    [("TOP", "all ten"), ("HERO", "sunk in the painted dishes"), ("C_CUE", "one beside CUE")],
    "head at its foot; the flat face is 4.9 wide",
    dict(face_dia=top(4.9, "flat face"), opening_dia=top(7.3, "dish at the surface")),
)
screw(
    "screw_side",
    "Screw of the side sheet",
    6.0,
    est(1.6, "head height not seen, face 0.5 below the surface", 0.4),
    [[0, 0], [3.0, 0], [3.0, 1.15], [2.7, 1.45], [1.6, 1.58], [0, 1.6]],
    2.6,
    0.6,
    "HERO",
    [("HERO", "six on the right side"), ("C_34", "the right side again")],
    "slightly domed head",
    dict(face_below_surface=hero(0.5, "face of the head", 0.15)),
)
screw(
    "screw_front",
    "Screw behind the front wall",
    4.9,
    est(1.4, "head height not seen; its face is 1.9 behind the wall", 0.4),
    [[0, 0], [2.45, 0], [2.45, 0.95], [2.1, 1.3], [0, 1.4]],
    3.2,
    0.5,
    "HERO",
    [("HERO", "six holes in the front"), ("C_FRONT", "two of them beside the sockets")],
    "black head inside the hole",
    dict(face_below_surface=hero(1.9, "face of the head", 0.3)),
)
screw(
    "screw_panel",
    "Screw of the rear panel",
    6.2,
    est(1.4, "domed head; from above it does not reach the plate edge, so less than 1.57", 0.3),
    [[0, 0], [3.1, 0], [3.1, 0.35], [2.8, 0.85], [2.1, 1.2], [1.1, 1.37], [0, 1.4]],
    3.7,
    0.75,
    "REAR",
    [
        ("REAR", "six on the panel, four beside the RCA sockets"),
        ("M7", "places in the drawing"),
        ("C_REAR", "the same at 500 px"),
    ],
    "domed head",
)
screw(
    "screw_usb",
    "Screw above the USB socket",
    5.0,
    est(1.2, "domed head, not seen from the side", 0.4),
    [[0, 0], [2.5, 0], [2.5, 0.3], [2.2, 0.75], [1.3, 1.1], [0, 1.2]],
    2.7,
    0.55,
    "REAR",
    [("REAR", "above the USB socket"), ("M7", "place in the drawing")],
    "domed head",
)
screw(
    "screw_xlr",
    "Screw of the XLR socket",
    5.5,
    est(1.2, "round rim, not seen from the side", 0.4),
    [[0, 0], [2.75, 0], [2.75, 0.45], [2.45, 0.9], [1.6, 1.15], [0, 1.2]],
    3.6,
    0.8,
    "REAR",
    [("REAR", "two at each XLR socket"), ("M7", "places in the drawing"), ("SP_XLR", "the screw lobes of the socket")],
    "head with a rounded rim",
)
screw(
    "screw_hook",
    "Screw of the cord hook",
    6.2,
    est(1.8, "domed head at the bottom of the hook's round recess", 0.5),
    [[0, 0], [3.1, 0], [3.1, 0.6], [2.75, 1.15], [2.0, 1.55], [1.0, 1.77], [0, 1.8]],
    3.7,
    0.75,
    "REAR",
    [("REAR", "in the middle of the cord hook"), ("M7", "place in the drawing")],
    "domed head",
)

# ---- 4. knobs ------------------------------------------------------------------------------------------------------------------
STEM = [
    [6.69, 3.86],
    [6.57, 4.87],
    [6.43, 6.89],
    [6.30, 8.9],
    [6.17, 10.92],
    [6.03, 12.94],
    [5.90, 14.95],
    [5.77, 16.97],
    [5.69, 18.2],
    [5.25, 18.66],
]
SKIRT = [[8.25, 1.1], [8.17, 2.05], [8.07, 2.9], [7.61, 3.26], [7.17, 3.46], [6.74, 3.66]]
COLLAR = [[0, 0], [6.3, 0], [6.3, 1.1], [0, 1.1]]
FLUTES = [30 * i for i in range(1, 12)]


def tall_knob(rise, skirt_colour):
    """the black knob and the EQ knob are the same turning; the EQ stem is 1.2 taller and its skirt is white"""
    stem = [[r, z] for r, z in STEM[:-3]] + [
        [5.77 - 0.066 * rise, 16.97 + rise],
        [5.69 - 0.05 * rise, 18.2 + rise],
        [5.25 - 0.05 * rise, 18.66 + rise],
    ]
    cap = 18.66 + rise
    return dict(
        rz=[[6.3, 0], [6.3, 1.1], *SKIRT, *stem],
        cap=cap,
        solids=[
            dict(rz=[[0, 3.5], [6.72, 3.5], *stem, [0, cap]]),
            *grooves(FLUTES, 1.9, 7.18, 3.9, 5.84, 18.2, 4.0, cap + 1),
            dict(rz=[[0, 1.1], *SKIRT, [0, 3.66]], colour=skirt_colour),
            dict(rz=COLLAR, colour="#0b0b0c"),
            dict(
                pts=[
                    [0.6, cap - 0.6],
                    [0.6, cap + 0.3],
                    [0.42, cap + 0.48],
                    [-6.0, cap + 0.48],
                    [-6.3, cap + 0.2],
                    [-7.3, 3.45],
                    [-5.6, 3.45],
                    [-5.0, cap - 0.6],
                ],
                d=1.2,
                turn=90,
                colour="#e9e9e9",
                round=0.15,
            ),
        ],
    )


REFK = [
    ("REAR", "side outline of the front row"),
    ("HERO", "height, flutes and pointer"),
    ("TOP", "plan"),
    ("M7", "side outline drawn"),
]
kb, ke = tall_knob(0.0, "#141415"), tall_knob(1.22, "#f1f1f1")
rot = dict(kind="rotate", axis="z", range_deg=tdr(300, "end ticks at 150 degrees left and right of the rear edge", 2))
P.part(
    "knob_black",
    "Black knob: TONE, PARAMETER, MASTER LEVEL, MIXING, LEVEL",
    "knob",
    dict(dia=T["F914"].w, h=rear(19.14, "top of the pointer, rear camera", 0.15)),
    look=dict(type="knob", style="knob_pointer", cap_color="#2a2a2b", body_color="#141415"),
    dims=dict(
        skirt_dia=T["F914"].w,
        cap_h=rear(18.66, "flat top", 0.15),
        cap_dia=rear(10.5, "flat top inside its 0.45 chamfer", 0.2),
        stem_foot_dia=rear(13.38, "above the skirt", 0.15),
        skirt_h=rear(3.66, "upper end of the skirt's slope", 0.15),
        pointer_w=top(1.2, "white rib"),
        pointer_rises=rear(0.48, "above the flat top", 0.15),
        flute_count=11,
        flute_w=hero(1.9, "round grooves, every 30 degrees, none under the pointer", 0.2),
    ),
    profile=dict(kind="revolve", c="photo", src="REAR", tol=0.15, base="the top face", rz=kb["rz"], solids=kb["solids"]),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, fine-grained flat top, white raised pointer",
    detail=[
        "11 round grooves with a round lower end, 0.3 deep at the foot and 0.8 at the top.",
        "The pointer is a white rib that runs over the edge and down to the skirt.",
    ],
    motion=rot,
    mount="pushed on the shaft of the rotary control DCS1116 or DCS1117",
    refs=REFK + [("SP_POT", "the control under it")],
    build=[
        "Turn the stem, mill 11 grooves (cutter 1.9, axis leaning with the side).",
        "Add skirt and collar.",
        "Add the white pointer rib.",
    ],
    unknown=["bore for the shaft"],
)
P.part(
    "knob_eq",
    "EQ knob with white skirt: HI, MID, LOW",
    "knob",
    dict(dia=T["F738"].w, h=rear(20.31, "top of the pointer, rear camera", 0.15)),
    look=dict(type="knob", style="knob_white_skirt", cap_color="#2a2a2b", body_color="#141415", skirt_color="#f1f1f1"),
    dims=dict(
        skirt_dia=T["F738"].w,
        cap_h=rear(19.88, "flat top", 0.15),
        cap_dia=rear(10.4, "flat top inside its chamfer", 0.2),
        skirt_h=hero(3.66, "rings of the black knob's skirt lie on the white skirt", 0.2),
        pointer_w=top(1.2, "white rib"),
        pointer_rises=rear(0.43, "above the flat top", 0.15),
        flute_count=11,
        flute_w=hero(1.9, "as the black knob", 0.2),
    ),
    profile=dict(kind="revolve", c="photo", src="REAR", tol=0.2, base="the top face", rz=ke["rz"], solids=ke["solids"]),
    material="plastic, two colours",
    colour="#1a1a1b; skirt #f1f1f1",
    finish="satin black, the whole skirt white and slightly glossy",
    detail=["The same turning as the black knob, only the stem is 1.2 taller."],
    motion=rot,
    mount="pushed on the shaft of the rotary control DCS1116",
    refs=REFK + [("SP_POT", "the control under it: CH 1 HI, MID and LOW")],
    build=["As knob_black with a stem that is 1.22 taller.", "White skirt."],
    unknown=["bore for the shaft"],
)
GSTEM = [
    [5.63, 3.86],
    [5.54, 4.87],
    [5.41, 6.89],
    [5.28, 8.9],
    [5.14, 10.92],
    [5.01, 12.94],
    [4.87, 14.95],
    [4.76, 16.97],
    [4.72, 17.35],
    [4.3, 17.69],
]
GSKIRT = [[8.24, 1.34], [8.12, 2.65], [8.05, 2.86], [7.45, 3.26], [6.81, 3.66]]
gsol = [dict(rz=[[0, 3.5], [5.66, 3.5], *GSTEM, [0, 17.69]])]
gsol += [dict(pts=[[-3.0, 3.6], [-5.85, 3.6], [-5.44, 4.9], [-4.4, 17.35], [-4.2, 17.69], [-3.0, 17.69]], d=3.84, turn=90)]
for a in FLUTES:  # upright grooves, 1.0 wide with a round bottom at radius 4.44
    gsol += [
        dict(cyl=[1.0, 16], at=[*pol(4.94, a), 4.2], cut=True),
        dict(box=[1.0, 2.0, 16], at=[*pol(5.94, a), 4.2], turn=a, cut=True),
    ]
gsol += [
    dict(rz=[[0, 1.34], *GSKIRT, [0, 3.7]]),
    dict(rz=[[0, 0], [6.3, 0], [6.3, 1.34], [0, 1.34]], colour="#0b0b0c"),
    dict(
        pts=[[0.3, 17.2], [0.3, 18.0], [0.15, 18.18], [-5.0, 18.18], [-5.35, 17.9], [-6.35, 3.65], [-4.6, 3.65], [-4.0, 17.2]],
        d=1.0,
        turn=90,
        colour="#eeeeee",
        round=0.12,
    ),
]
P.part(
    "knob_grey",
    "Grey knob: TRIM and MIC LEVEL",
    "knob",
    dict(dia=T["F50"].w, h=rear(18.18, "top of the pointer", 0.2)),
    look=dict(type="knob", style="knob_silver", cap_color="#a6a6a7", body_color="#969697"),
    dims=dict(
        skirt_dia=T["F50"].w,
        cap_h=rear(17.69, "flat top", 0.15),
        cap_dia=top(8.6, "flat top inside its chamfer", 0.15),
        stem_foot_dia=rear(11.26, "above the skirt", 0.15),
        pointer_w=top(1.0, "white rib"),
        pointer_rises=rear(0.45, "above the flat top", 0.2),
        nose_w=tdr(3.84, "flat front of the stem that carries the pointer, F733"),
        flute_count=11,
        flute_w=tdr(1.0, "upright grooves in outline F733"),
        flute_floor_r=tdr(4.44, "bottom of the grooves in outline F733"),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.15,
        base="the top face",
        rz=[[6.3, 0], [6.3, 1.34], *GSKIRT, *GSTEM],
        solids=gsol,
    ),
    material="plastic",
    colour="#9d9d9e",
    finish="satin mid grey, white pointer",
    detail=[
        "11 narrow upright grooves, 1.1 deep at the foot and 0.3 at the top.",
        "Under the pointer the stem has a flat nose, 3.84 wide.",
    ],
    motion=rot,
    mount="pushed on the shaft of the rotary control DCS1117 (TRIM) or DCS1136 (MIC LEVEL)",
    refs=[
        ("TOP", "plan with grooves and nose"),
        ("REAR", "side outline of the front row"),
        ("HERO", "both AUX and channel knobs"),
        ("C_TRIM", "two of them close up"),
    ],
    build=["Turn the stem, add the flat nose, cut 11 upright grooves.", "Add skirt and dark collar, then the white rib."],
    unknown=["bore for the shaft"],
)
CSTEM = [[9.0, 1.25], [8.5, 9.0], [8.0, 16.7], [6.84, 17.72]]
csol = [dict(rz=[[0, 1.25], *CSTEM, [0, 17.72]], metal=True, colour="#c6c6c7")]
csol += [
    dict(cyl=[3.8, 19], at=[*pol(10.35 + 0.0647, a), 0.25], axis=[*pol(-0.0647, a), 1.0], cut=True) for a in range(0, 360, 30)
]
csol += [
    dict(rz=[[0, 0], [6.5, 0], [6.5, 1.4], [0, 1.4]], colour="#0b0b0c"),
    dict(cyl=[13.5, 0.06], at=[0, 0, 17.7], metal=True, colour="#dededf"),
    dict(
        pts=[
            [0.3, 17.4],
            [0.3, 18.0],
            [0.12, 18.2],
            [-7.7, 18.2],
            [-8.7, 17.2],
            [-9.76, 1.4],
            [-8.1, 1.4],
            [-7.0, 16.5],
            [-6.0, 17.4],
        ],
        d=1.4,
        turn=90,
        colour="#efefef",
        round=0.2,
    ),
]
P.part(
    "knob_color",
    "COLOR knob, silver",
    "knob",
    dict(
        dia=drw(18.0, "M8", "outline F47 across the ribs", 0.2),
        h=hero(18.2, "top of the pointer, five heights tried on the solved picture", 0.2),
    ),
    look=dict(type="knob", style="knob_silver_fluted", cap_color="#d8d8da", body_color="#bcbcbe"),
    dims=dict(
        cap_h=hero(17.72, "spun disc", 0.15),
        cap_dia=hero(13.68, "spun disc", 0.15),
        top_edge_dia=hero(16.0, "upper end of the ribs, 16.7 high", 0.2),
        foot_h=hero(1.25, "lower edge above the plate; best fit on both knobs", 0.2),
        flute_count=12,
        flute_w=tdr(2.8, "round scallops in outline F47", 0.2),
        flute_depth=hero(0.55, "best fit on both knobs", 0.1),
        pointer_w=top(1.4, "white rib"),
        pointer_base_w=top(2.4, "with its sloping flanks"),
    ),
    profile=dict(
        kind="revolve", c="photo", src="HERO", tol=0.2, base="the top face", rz=[[6.5, 0], [6.5, 1.25], *CSTEM], solids=csol
    ),
    material="plastic with a metal look; spun disc on top",
    colour="#cacacb",
    finish="bright silver, polished chamfer, radially spun disc",
    detail=[
        "12 round scallops, one of them under the pointer.",
        "The pointer rib runs over the chamfer and down the rear side to the foot (r 9.76).",
    ],
    motion=rot,
    mount="pushed on the shaft of the rotary control DCS1116",
    refs=[("HERO", "both knobs"), ("C_CUE", "close-up"), ("TOP", "plan with the spun disc"), ("M8", "outline F47")],
    build=[
        "Turn the leaning body, cut 12 round scallops (cutter 3.8).",
        "Chamfer to the spun disc, use an anisotropic metal for it.",
        "Add the white rib.",
    ],
    unknown=["bore for the shaft"],
)

# ---- 5. switches, keys, faders, meter --------------------------------------------------------------------------------------------
LEVER_W = [
    [-4.8, -2.3],
    [-4.8, -1.2],
    [-4.45, -0.6],
    [-4.0, 0.0],
    [-3.95, 0.7],
    [-3.35, 1.7],
    [-2.68, 2.6],
    [-2.05, 3.4],
    [-1.65, 4.0],
]
LEVER_D = [[-3.1, -2.3], [-3.0, 0.0], [-2.75, 3.2], [-2.3, 4.0]]
mirror_pts = lambda L: [list(q) for q in L] + [[-x, z] for x, z in L[::-1]]


def selector(id, name, frame, lever_x, positions, note):
    dx = round(lever_x - float(frame.x), 2)
    P.part(
        id,
        name,
        "switch",
        dict(w=frame.w, d=frame.h, h=hero(4.1, "top of the lever", 0.3)),
        look=dict(
            type="switch",
            style="slide",
            shape="slide",
            positions=positions,
            slider=dict(w=9.6, d=6.2, x=lever_x),
            frame=dict(w=plain(frame.w), d=plain(frame.h)),
        ),
        dims=dict(
            opening_w=frame.w,
            opening_d=frame.h,
            opening_corner_r=frame.r,
            lever_w=T["F1119"].w,
            lever_d=T["F1119"].h,
            lever_ridge_w=top(3.3, "flat top between the two scooped ends"),
            slot_w=top(0.9, "black slot in the ridge"),
            slot_d=top(3.6, "length of that slot"),
            step=tdr(3.0, "distance of the dots"),
            shutter_below_top=hero(2.15, "grey sliding plate in the opening", 0.3),
        ),
        profile=dict(
            kind="lever",
            c="photo",
            src="HERO",
            tol=0.3,
            base="the top face; the lever stands at its right-hand dot",
            solids=[
                dict(
                    xy=rr(plain(frame.w) + 8, 10.4, 0.6),
                    holes=[rr(10.3, 6.9, 1.2, dx, 0)],
                    h=0.6,
                    at=[0, 0, -2.75],
                    colour="#39393b",
                ),
                dict(box=[plain(frame.w) + 8, 10.4, 0.4], at=[0, 0, -4.0], colour="#050505"),
                dict(pts=[[x + dx, z] for x, z in mirror_pts(LEVER_W)], d=8, within=dict(pts=mirror_pts(LEVER_D), d=60, turn=90)),
                dict(box=[0.9, 3.6, 2.0], at=[dx, 0, 3.0], cut=True),
            ],
        ),
        material="plastic",
        colour="#2b2b2d",
        finish="satin black, light edges on the ridge",
        detail=[
            "Both ends of the lever are scooped for the finger.",
            "A dark grey plate moves with the lever and closes the opening.",
            note,
        ],
        motion=dict(kind="slide", axis="x", travel_mm=tdr(3.0 * (positions - 1), f"{positions} dots, 3.0 apart", 0.1)),
        refs=[
            ("M8", "opening, lever and dots"),
            ("TOP", "plan"),
            ("C_TRIM", "close-up from the side"),
            ("HERO", "height and scoops"),
        ],
        build=[
            "Cut the opening with r 1 corners.",
            "Grey sliding plate 2.15 below the top.",
            "Lever: pull the front outline, keep what the side outline shares, cut the slot.",
            "Scoop both ends.",
        ],
        unknown=["depth of the scoops across the lever"],
    )


selector(
    "selector_2pos",
    "AUX input selector, two positions",
    T["F51"],
    31.5,
    2,
    "The opening is 3.1 shorter than that of the channel selectors.",
)
selector(
    "selector_3pos", "Channel input selector, three positions", T["F1118"], 83.0, 3, "The same lever as in the AUX selector."
)


def slide(id, name, outer, inner, slider_x, positions, extra):
    dx = round(slider_x - float(outer.x), 2)
    P.part(
        id,
        name,
        "switch",
        dict(w=outer.w, d=outer.h, h=hero(0.0, "the slider ends 0.1 to 0.2 below the top face", 0.2)),
        look=dict(
            type="switch",
            style="slide",
            shape="slide",
            positions=positions,
            slider=dict(w=5.7, d=7.3, x=slider_x),
            frame=dict(w=plain(outer.w), d=plain(outer.h)),
        ),
        dims=dict(
            opening_w=outer.w,
            opening_d=outer.h,
            opening_corner_r=outer.r,
            inner_w=inner.w,
            inner_d=inner.h,
            inner_r=inner.r,
            sunk=hero(0.7, "painted floor of the pressed frame", 0.3),
            slider_w=T["F1532"].w,
            slider_d=T["F1532"].h,
            slider_r=T["F1532"].r,
            slot_w=top(1.0, "slot in the slider"),
            slot_d=top(5.0, "length of that slot"),
            slider_below_top=hero(0.15, "between 0.1 and 0.2", 0.2),
        ),
        profile=dict(
            kind="slider",
            c="photo",
            src="HERO",
            tol=0.3,
            base="the top face",
            solids=[
                dict(
                    xy=rr(plain(outer.w) + 0.02, plain(outer.h) + 0.02, 1.72),
                    holes=[rr(plain(inner.w), plain(inner.h), plain(inner.r), round(float(inner.x - outer.x), 2), 0)],
                    h=0.9,
                    at=[0, 0, -1.6],
                    colour="#242425",
                ),
                dict(box=[14.6, 10.0, 0.4], at=[0, 0, -4.4], colour="#060606"),
                dict(
                    inset=[[0, 0], [0, 3.35], [0.35, 3.75], [0.5, 3.85]],
                    w=5.72,
                    d=7.33,
                    r=0.86,
                    at=[dx, 0, -4.0],
                    colour="#303031",
                ),
                dict(box=[1.0, 5.0, 2.0], at=[dx, 0, -1.4], cut=True),
            ],
        ),
        material="plastic slider in the painted plate",
        colour="#303031",
        finish="satin black slider, dark inside; the sunk frame is painted like the plate, with glitter",
        detail=[extra, "The frame is pressed into the top plate with a round edge."],
        motion=dict(
            kind="slide",
            axis="x",
            travel_mm=est({2: 2.0, 3: 5.1}[positions], "drawn at one end, shown at the other or in the middle", 0.5),
        ),
        refs=[
            ("M8", "sunk frame, opening and slider"),
            ("TOP", "plan and paint"),
            ("HERO", "depth"),
            ("S_TOP", "the same from the partner's page"),
        ],
        build=[
            "Press the frame 0.7 into the plate, cut the inner opening.",
            "Rounded slider with a slot, just below the surface.",
        ],
    )


slide("switch_curve", "CROSS F. CURVE switch", T["F1531"], T["F1534"], 115.3, 3, "Three positions; shown in the middle.")
slide("switch_reverse", "CROSS F. REVERSE switch", T["F1535"], T["F1538"], 116.6, 2, "Two positions; shown at ON.")

P.part(
    "key_cue",
    "CUE key",
    "button",
    dict(w=top(19.6, "key inside its hole"), d=top(8.5, "key inside its hole"), h=hero(2.35, "top of the key", 0.2)),
    look=dict(type="button", style="rect", light="#3976ff", cap_color="#3976ff"),
    dims=dict(
        opening_w=T["F43"].w,
        opening_d=T["F43"].h,
        opening_corner_r=T["F43"].r,
        corner_r=est(1.2, "0.4 less than the hole", 0.3),
        top_bevel=hero(0.25, "upper edge at 2.1", 0.1),
        printed_field_w=T["F1498"].w,
        printed_field_d=T["F1498"].h,
    ),
    profile=dict(
        kind="key", c="photo", src="HERO", tol=0.2, base="the top face", inset=[[0, -2.0], [0, 2.1], [0.08, 2.25], [0.25, 2.35]]
    ),
    material="translucent plastic",
    colour="#3976ff",
    finish="lit through: the whole key shines blue, its edges darker (#2568ff)",
    light=dict(
        colour="#3976ff",
        where="the whole key",
        off=est(0, "every picture shows it lit; the maker does not say how it looks when it is off", 0),
    ),
    printed="CUE in black, letters 2.6 high",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under it (DSG1079)", 0.3)),
    mount="stands on a tact switch, spare number DSG1079",
    refs=[("M8", "hole and printed field"), ("HERO", "height and light"), ("C_CUE", "close-up"), ("TOP", "plan")],
    build=["Rounded box with upright sides and a 0.25 edge.", "Glow blue through, print black letters on the top."],
    unknown=["colour of the key when it is off"],
)
P.part(
    "key_filter",
    "FILTER / WAKE UP key",
    "button",
    dict(w=top(19.6, "key inside its hole"), d=top(8.7, "key inside its hole"), h=hero(2.3, "top of the key", 0.2)),
    look=dict(type="button", style="framed", light="#ebebeb", cap_color="#050505"),
    dims=dict(
        opening_w=T["F48"].w,
        opening_d=T["F48"].h,
        opening_corner_r=T["F48"].r,
        corner_r=est(1.0, "0.2 less than the hole", 0.3),
        top_bevel=hero(0.25, "upper edge", 0.1),
        printed_field_w=T["F1595"].w,
        printed_field_d=T["F1595"].h,
    ),
    profile=dict(
        kind="key", c="photo", src="HERO", tol=0.2, base="the top face", inset=[[0, -2.0], [0, 2.05], [0.08, 2.2], [0.25, 2.3]]
    ),
    material="translucent white plastic",
    colour="#ebebeb",
    finish="white frame and white letters shine, black printed field",
    light=dict(colour="#ebebeb", where="frame, sides and letters"),
    printed="black field 16.92 x 5.99 with FILTER in white",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under it (DSG1079)", 0.3)),
    mount="stands on a tact switch, spare number DSG1079",
    refs=[("M8", "hole and printed field"), ("HERO", "height and light"), ("C_CUE", "close-up"), ("TOP", "plan")],
    build=["Rounded box with upright sides and a 0.25 edge, white and lit.", "Black field on the top, letters left open."],
    unknown=["colour of the key when it is off"],
)
CAP_W = [[-10.41, 1.45], [-10.39, 2.1], [-9.85, 14.5], [-9.6, 15.15], [-8.45, 16.25]]
CAP_D = [[-4.53, 1.45], [-4.28, 3.37], [-3.94, 6.72], [-3.64, 9.87], [-3.365, 13.0], [-3.185, 15.1], [-2.525, 16.25]]
CORE_W = [[-10.0, 1.6], [-9.95, 2.1], [-9.5, 14.4], [-9.2, 14.95], [-8.2, 15.9]]
P.part(
    "fader_cap",
    "Fader cap, the same on channel faders and crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F1500"].w,
            d=T["F1500"].h,
            h=hero(16.25, "top of the cap, 1.45 gap below it included", 0.2),
            color="#c4c4c5",
            finish="satin silver",
            shape="flat",
            line=True,
            line_color="#d7d7d7",
        )
    ),
    look=dict(type="channel_fader", style="channel_fader", shape="slot"),
    dims=dict(
        foot_h=hero(1.45, "lower edge above the plate", 0.2),
        top_flat_w=hero(16.9, "flat top, long way", 0.2),
        top_flat_d=hero(5.05, "flat top, short way", 0.2),
        groove_w=top(1.7, "between the two silver halves (1.6 to 1.74)"),
        core_below_top=hero(0.35, "white core", 0.15),
        core_w=hero(20.0, "white core seen on the short sides", 0.2),
        line_w=top(1.7, "white line"),
    ),
    profile=dict(
        kind="cap",
        c="photo",
        src="HERO",
        tol=0.2,
        base="the top face",
        wide=mirror_pts(CAP_W),
        narrow=mirror_pts(CAP_D),
        solids=[
            dict(pts=mirror_pts(CAP_W), d=12, within=dict(pts=mirror_pts(CAP_D), d=30, turn=90), round=0.3),
            dict(box=[24, 1.7, 20], at=[0, 0, 0.5], cut=True),
            dict(pts=mirror_pts(CORE_W), d=1.72, colour="#d7d7d7"),
            dict(box=[4.0, 1.2, 14.0], at=[0, 0, -8.0], colour="#8d8f92", metal=True),
        ],
    ),
    material="plastic, painted silver, white core",
    colour="#c4c4c5",
    finish="satin silver with very fine grain, white core line",
    detail=[
        "Two silver halves with a white core between them that runs over the top and down both short sides.",
        "All sides lean inward.",
        "A black foam or plastic lever stands in the slot below it.",
    ],
    motion=dict(kind="slide", travel_mm=tdr(45.0, "11 scale lines, 4.5 apart")),
    mount="pushed on the lever of the fader DCV1010, held by the stopper DNK5888",
    refs=[
        ("SP_CAP", "the cap as a spare part (photo)"),
        ("C_XF", "close-up of the crossfader"),
        ("HERO", "all three caps, heights"),
        ("M8", "plan"),
        ("TOP", "plan and colour"),
        ("SP_STOP", "the stopper that holds it"),
    ],
    build=[
        "Pull the front outline, keep what the side outline shares: a leaning silver block.",
        "Cut the 1.7 groove right through and set the white core 0.35 lower in it.",
        "Round all edges 0.2.",
    ],
    unknown=["width of the fader lever inside"],
)
P.part(
    "slot_strip",
    "Black strip under a fader slot",
    "strip",
    dict(
        w=est(9.0, "wider than the slot; its ends are hidden", 3),
        d=est(60.0, "longer than the slot; its ends are hidden", 5),
        h=est(0.8, "not seen", 0.5),
    ),
    look=dict(type="strip"),
    dims=dict(slit_w=hero(0.4, "fine slit in the middle for the lever", 0.2), below_top=hero(2.0, "right under the plate", 0.2)),
    profile=dict(
        kind="strip",
        c="photo",
        src="HERO",
        tol=0.3,
        base="its underside",
        solids=[
            dict(xy=rr(9, 60, 0.5), holes=[rr(0.4, 50, 0.15)], h=0.8),
            dict(box=[2.0, 52, 0.2], at=[0, 0, -0.4], colour="#010101"),
        ],
    ),
    material="dust cover, foil or felt (est)",
    colour="#0c0c0c",
    finish="matt black",
    refs=[("HERO", "seen in all three slots"), ("C_XF", "crossfader slot"), ("SP_BOARD", "the fader below it")],
    build=["Flat black strip with a fine slit, directly under the plate."],
    unknown=["material and outer size"],
)
P.part(
    "meter_window",
    "Window of the level indicator",
    "lens",
    dict(
        w=T["F33"].w,
        d=T["F33"].h,
        h=est(1.0, "print and lights are seen 0.95 to 1.05 below the surface, so the window is about 1 thick", 0.2),
    ),
    look=dict(
        type="led_meter", style="led_meter", orientation="vertical", window=dict(rect=plain(T["F33"].rect), color="#050505")
    ),
    dims=dict(
        opening_w=T["F33"].w,
        opening_d=T["F33"].h,
        opening_corner_r=T["F33"].r,
        leds_below_window_top=hero(1.05, "lights and words behind the window", 0.2),
    ),
    profile=dict(
        kind="window",
        c="drw",
        src="M8",
        tol=0.12,
        base="1.0 below the top face",
        solids=[dict(box=[34.3, 86.1, 0.98], r=0.95, bevel=0.1, colour="#c8ccd0", alpha=0.1)],
    ),
    material="clear plastic, print on its back",
    colour="#050505",
    finish="high gloss, flush with the plate, a thin light edge all round",
    refs=[
        ("M8", "window and all lights"),
        ("HERO", "depth and gloss"),
        ("TOP", "colours and words"),
        ("S_TOP", "the same from the partner's page"),
    ],
    build=["Clear sheet flush with the plate.", "Black print on the back with open words and lights (meter_board)."],
)
LED = dict(red="#ff6666", amber="#fec359", green="#b8ff23")
ROWS = ["red"] + ["amber"] * 4 + ["green"] * 4
DB = [12, 9, 6, 3, 0, -6, -12, -18, -24]
LED_Y = [round(45.18 + 6.5 * i, 2) for i in range(9)]
cells = []
for i, c in enumerate(ROWS):
    for x in (103.0, 127.0):
        cells.append(
            dict(box=[1.3, 4.3, 0.05], at=[round(x - 115, 2), round(LED_Y[i] - 74.03, 2), 0.18], colour=LED[c], glow=1.0)
        )
    for f in ("F97", "F99", "F101", "F103"):
        q = T[f]
        cells.append(
            dict(
                box=[1.3, 1.92, 0.05],
                at=[round(float(q.x) - 115, 2), round(float(q.y) + 6.49 * i - 74.03, 2), 0.18],
                colour=LED[c],
                glow=1.0,
            )
        )
P.part(
    "meter_board",
    "Lights and black print behind the window",
    "led",
    dict(
        w=est(36.0, "a little wider than the window", 2),
        d=est(88.0, "a little longer than the window", 2),
        h=est(0.2, "print layer; the real light guides reach down to the board", 0.2),
    ),
    look=dict(type="led_board"),
    dims=dict(
        light_w=T["F59"].w,
        light_d=T["F59"].h,
        pitch=T["F61"].y - T["F59"].y,
        master_cell_w=T["F97"].w,
        master_cell_d=T["F97"].h,
        master_cell_gap_x=T["F99"].x - T["F97"].x,
        master_cell_gap_y=T["F101"].y - T["F97"].y,
        rows=9,
    ),
    profile=dict(
        kind="lights",
        c="drw",
        src="M8",
        tol=0.12,
        base="1.2 below the top face; x and y from the middle of the window",
        solids=[dict(box=[36.0, 88.0, 0.2], r=1.0, colour="#050505"), *cells],
    ),
    material="black print, light guides over LEDs",
    colour="#050505",
    finish="black; lights 1 red, 4 amber, 4 green in each column",
    light=dict(colour="#b8ff23", where="CH1 and CH2: 9 bars each; MASTER: 9 rows of four small fields"),
    detail=[
        "Rows from the top: +12 red, +9, +6, +3, 0 amber, -6, -12, -18, -24 green.",
        "MASTER has two columns, each row split in two halves.",
    ],
    refs=[
        ("M8", "places and sizes of all 54 fields"),
        ("TOP", "colours, all lit"),
        ("HERO", "colours, all lit"),
        ("M9", "what they show"),
    ],
    build=["Black sheet with 18 bars and 36 small fields that shine.", "The words stand on the same level."],
    unknown=["how the fields look when they are off"],
)
P.part(
    "led_standby",
    "STANDBY light",
    "led",
    dict(w=T["F77"].w, d=T["F77"].h, h=est(0.05, "a lit field in the print, no body of its own", 0.05)),
    look=dict(type="led", style="rect", light="#e80000"),
    profile=dict(
        kind="light",
        c="drw",
        src="M8",
        tol=0.12,
        base="1.02 below the top face",
        solids=[dict(box=[3.6, 1.3, 0.05], colour="#e80000", glow=1.0)],
    ),
    material="light field behind the window",
    colour="#e80000",
    finish="red, lit",
    light=dict(colour="#e80000", where="the whole field"),
    refs=[("M8", "place and size"), ("TOP", "colour"), ("M9", "lit in standby")],
    build=["Red field in the print behind the window."],
)

# ---- 6. sockets ----------------------------------------------------------------------------------------------------------------
# on a wall: x to the right as you look at it, y down, z out of the wall. Rear sockets stand on the rear panel (RY)
out = lambda beyond, tol=0.3: photo(
    round(beyond + RYv, 2),
    "TOP",
    f"it ends {beyond:g} behind the plate edge, seen from above; the panel lies {RYv:g} in front of that edge",
    0.8,
)


def rca(id, name, colour, ink):
    P.part(
        id,
        name,
        "socket",
        dict(dia=mdr(11.5, "metal flange"), protrude=out(4.75)),
        look=dict(type="socket", style=ink),
        dims=dict(
            barrel_dia=mdr(8.3, "barrel"),
            step_dia=mdr(10.0, "ring at the foot of the barrel"),
            mouth_dia=mdr(7.3, "inner edge of the barrel"),
            insert_dia=mdr(6.2, "coloured insert"),
            hole_dia=mdr(3.2, "centre hole"),
            flange_h=est(0.9, "it does not reach the plate edge seen from above", 0.4),
            edge_r=top(0.5, "round end of the barrel"),
        ),
        profile=dict(
            kind="socket",
            c="photo",
            src="REAR",
            tol=0.12,
            base="the rear panel",
            solids=[
                dict(
                    rz=[
                        [0, 0],
                        [5.75, 0],
                        [5.75, 0.75],
                        [5.6, 0.9],
                        [5.0, 0.9],
                        [5.0, 1.5],
                        [4.5, 1.7],
                        [4.15, 2.1],
                        [4.15, 5.85],
                        [4.0, 6.18],
                        [3.65, 6.32],
                        [3.1, 5.75],
                        [3.1, 1.0],
                        [0, 1.0],
                    ],
                    metal=True,
                    colour="#b9babc",
                ),
                dict(rz=[[1.6, 1.0], [3.1, 1.0], [3.1, 5.6], [1.6, 5.6], [1.6, 1.0]], colour=colour),
                dict(cyl=[3.2, 0.3], at=[0, 0, 1.0], colour="#4a4a46"),
            ],
        ),
        material="nickel plated steel, plastic insert",
        colour=f"{colour}; metal #b9babc",
        finish="bright metal, gloss insert",
        refs=[
            ("M7", "all twelve in the drawing"),
            ("REAR", "colours and rings"),
            ("C_REAR", "the panel at 500 px"),
            ("S_REAR", "the panel at 1,800 px"),
        ],
        build=["Turn flange, foot ring and barrel in one.", "Coloured ring insert, 0.7 inside the mouth."],
        unknown=["depth of the insert face"],
    )


rca("rca_white", "RCA socket, white (left)", "#eae4db", "rca_white")
rca("rca_red", "RCA socket, red (right)", "#fb1a1a", "rca_red")
P.part(
    "xlr",
    "XLR male socket, MASTER 1",
    "socket",
    dict(dia=mdr(21.95, "round flange"), protrude=est(1.5, "from above it does not reach the plate edge", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        face_ring_dia=mdr(21.0, "flat ring"),
        mouth_dia=mdr(14.96, "opening"),
        pin_dia=rear(1.9, "gold pins"),
        pin_offset=rear(3.7, "two pins left and right, one below"),
        lobe_r=mdr(3.85, "round lobes under the two screws"),
        screw_dx=mdr(9.93, "screws upper left and lower right of the middle"),
        depth=est(14.0, "dark floor behind the pins, not measured", 4),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear panel",
        solids=[
            dict(rz=[[0, -16], [11.0, -16], [10.975, 0], [10.975, 1.2], [10.5, 1.5], [0, 1.5]], colour="#202021"),
            dict(cyl=[7.7, 0.9], at=[-9.93, -9.98, 0], colour="#202021"),
            dict(cyl=[7.7, 0.9], at=[9.87, 9.82, 0], colour="#202021"),
            dict(xy=[[6.8, 8.7], [8.7, 6.8], [12.6, 7.1], [7.2, 12.6]], h=0.7, colour="#202021"),
            dict(xy=[[-6.8, -8.8], [-8.8, -6.8], [-12.6, -7.2], [-7.2, -12.6]], h=0.7, colour="#202021"),
            dict(cyl=[14.96, 20], at=[0, 0, -13.5], cut=True),
            dict(cyl=[14.9, 0.4], at=[0, 0, -13.9], colour="#0c0c0c"),
            *[
                dict(
                    rz=[[0, -13.6], [0.95, -13.6], [0.95, -1.6], [0.6, -1.0], [0, -0.75]],
                    at=[x, y, 0],
                    colour="#e2b200",
                    metal=True,
                )
                for x, y in ((-3.7, 0), (3.7, 0), (0, 3.7))
            ],
        ],
    ),
    material="black plastic, gold plated pins",
    colour="#202021",
    finish="satin black",
    detail=["Beside the lower screw two light wedges show: bare metal of the panel hole."],
    maker_part=None,
    refs=[
        ("M7", "flange, pins and screws"),
        ("REAR", "both, from behind"),
        ("SP_XLR", "the socket as a spare part"),
        ("C_REAR", "the panel at 500 px"),
    ],
    build=["Round flange with two screw lobes.", "Opening 14.96, dark inside, three gold pins with round tips."],
    unknown=["depth of the floor and length of the pins"],
)
hexa = [[round(8.085 * math.cos(math.radians(60 * i)), 3), round(8.085 * math.sin(math.radians(60 * i)), 3)] for i in range(6)]
P.part(
    "mic_jack",
    "MIC socket, 6.35 mm",
    "socket",
    dict(dia=rear(17.0, "round washer"), protrude=out(5.5)),
    look=dict(type="socket", style="jack_6_35_gold_hex"),
    dims=dict(
        nut_corners=mdr(16.17, "corners left and right"),
        nut_flats=mdr(14.0, "flats above and below"),
        body_dia=rear(12.0, "black threaded body"),
        body_end_dia=rear(10.6, "its end"),
        ring_dia=rear(9.2, "gold ring"),
        hole_dia=rear(6.4, "opening"),
        washer_h=est(0.8, "flat washer, not seen from the side", 0.3),
        nut_h=est(2.2, "usual height of such a nut, not seen", 0.6),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear panel",
        solids=[
            dict(cyl=[17.0, 0.8], bevel=0.1, colour="#3c3c3d"),
            dict(
                xy=hexa,
                h=2.2,
                at=[0, 0, 0.8],
                colour="#d8d8d8",
                metal=True,
                within=dict(rz=[[0, 0.7], [8.2, 0.7], [8.2, 2.4], [7.0, 3.1], [0, 3.1]]),
            ),
            dict(rz=[[0, 3.0], [6.0, 3.0], [6.0, 5.6], [5.3, 6.6], [4.65, 6.6], [4.65, 1.0], [0, 1.0]], colour="#141415"),
            dict(
                rz=[[3.2, -10], [4.6, -10], [4.6, 7.0], [4.4, 7.07], [3.9, 6.8], [3.2, 5.9], [3.2, -10]],
                colour="#d9b440",
                metal=True,
            ),
            dict(cyl=[6.4, 0.3], at=[0, 0, -9.8], colour="#1d1d1d"),
        ],
    ),
    material="plastic body, gold plated mouth, nickel nut",
    colour="#141415; ring #d9b440; nut #d8d8d8",
    finish="gloss black, bright metal",
    refs=[("M7", "nut and opening"), ("REAR", "washer, nut and gold ring"), ("C_REAR", "the panel at 500 px")],
    build=["Dark washer, hexagon nut with chamfered corners, black body, gold ring."],
    unknown=["heights of washer and nut"],
)
shell = [[-4.7, 4.4], [-4.7, -2.3], [-3.3, -4.4], [3.3, -4.4], [4.7, -2.3], [4.7, 4.4]]
inner = [[-4.2, 3.9], [-4.2, -2.05], [-3.0, -3.88], [3.0, -3.88], [4.2, -2.05], [4.2, 3.9]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=mdr(9.4, "metal shell"),
        hgt=mdr(8.8, "metal shell"),
        protrude=est(0.3, "the shell ends about flush with the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        inner_w=mdr(8.4, "opening"),
        inner_hgt=mdr(7.78, "opening"),
        tongue_w=mdr(5.65, "tongue with four contacts"),
        tongue_hgt=mdr(3.18, "tongue"),
        side_notch=rear(2.7, "gap in both side walls of the shell, z 23.2 to 25.9", 0.2),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear panel",
        solids=[
            dict(xy=shell, h=9.0, at=[0, 0, -8.7], colour="#9d9fa5", metal=True),
            dict(xy=inner, h=20.0, at=[0, 0, -8.2], cut=True),
            dict(box=[5.65, 3.18, 7.3], at=[0, 0.05, -8.0], r=0.2, colour="#2b2b2c"),
            dict(box=[8.6, 8.0, 0.3], at=[0, 0, -8.4], colour="#030303"),
            *[dict(box=[1.2, 0.45, 0.2], at=[x, y, -0.8], colour="#060606") for x in (-1.32, 1.32) for y in (-0.5, 0.55)],
        ],
    ),
    material="steel shell, black plastic tongue",
    colour="#9d9fa5",
    finish="bright metal, black inside",
    refs=[("M7", "shell and tongue"), ("REAR", "from behind"), ("SP_USB", "the socket as a spare part")],
    build=["Shell with two cut upper corners and 0.5 walls.", "Black tongue with four contacts in a black room."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=mdr(8.0, "plastic face"), protrude=est(0.2, "about flush with the panel", 0.4)),
    look=dict(type="socket", style="dc_in"),
    dims=dict(
        mouth_dia=mdr(5.04, "opening"),
        pin_dia=mdr(2.84, "centre pin"),
        pin_hole_dia=rear(1.0, "hole in the pin", 0.2),
        depth=est(9.0, "not seen", 3),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear panel",
        solids=[
            dict(
                rz=[[0, -9.5], [4.0, -9.5], [4.0, 0.05], [3.85, 0.2], [2.62, 0.2], [2.52, 0.1], [2.52, -9.0], [0, -9.0]],
                colour="#29292a",
            ),
            dict(rz=[[0, -9.1], [1.42, -9.1], [1.42, -0.8], [1.2, -0.6], [0.5, -0.6], [0.5, -3], [0, -3]], colour="#3a3a3b"),
        ],
    ),
    material="plastic",
    colour="#29292a",
    finish="satin black",
    refs=[("M7", "rings of the socket"), ("REAR", "from behind"), ("SP_DC", "the socket as a spare part")],
    build=["Round black face with a thin light edge, opening and centre pin."],
    unknown=["depth"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=mdr(9.0, "cap inside its 10.0 hole"), protrude=out(1.1)),
    look=dict(type="button", style="round_dark"),
    dims=dict(hole_dia=mdr(10.0, "hole in the panel"), face_dia=mdr(7.22, "flat face inside its slope")),
    light=None,
    profile=dict(
        kind="revolve",
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear panel",
        rz=[[4.5, -4.0], [4.5, 1.55], [4.35, 1.85], [3.61, 2.6], [0, 2.67]],
    ),
    material="plastic",
    colour="#29292a",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(1.5, "latching push switch ASG1102; lies deeper when on", 1.0)),
    mount="on the push switch ASG1102",
    refs=[
        ("M7", "three rings"),
        ("REAR", "from behind"),
        ("TOP", "it shows behind the plate edge"),
        ("C_REAR", "the panel at 500 px"),
    ],
    build=["Turn the cap with a sloping edge."],
    unknown=["how deep it lies when it is on"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=mdr(3.1, "slot in the panel"), hgt=mdr(7.1, "slot in the panel"), protrude=est(0.0, "a hole in the panel", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=mdr(1.0, "round ends")),
    profile=dict(
        kind="slot",
        c="drw",
        src="M7",
        tol=0.1,
        base="the rear panel",
        solids=[dict(box=[5.0, 9.0, 0.3], at=[0, 0, -3.0], colour="#020202")],
    ),
    material="opening, dark inside",
    colour="#020202",
    finish="black",
    refs=[("M7", "place and size"), ("REAR", "from behind")],
    build=["Cut 3.1 x 7.1 with r 1 through the panel, dark behind it."],
)
P.part(
    "gnd_terminal",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=mdr(12.0, "knurled nut"), protrude=out(13.6)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        face_dia=rear(10.6, "spun flat face"),
        chamfer=top(0.7, "polished edge"),
        groove_at=top(4.6, "groove, counted from the plate edge outward"),
        shank_dia=est(5.0, "threaded post behind the nut, hidden", 1.5),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="TOP",
        tol=0.2,
        base="the rear panel",
        rz=[
            [3.0, 0],
            [3.0, 2.4],
            [5.3, 2.4],
            [5.6, 2.7],
            [5.6, 5.6],
            [5.2, 5.9],
            [5.2, 6.4],
            [5.95, 6.7],
            [5.95, 14.47],
            [5.3, 15.17],
        ],
        solids=[
            dict(
                rz=[[0, 0], [3.0, 0], [3.0, 2.4], [5.3, 2.4], [5.6, 2.7], [5.6, 5.6], [5.2, 5.9], [5.2, 6.4], [0, 6.4]],
                metal=True,
            ),
            dict(
                xy=[
                    [
                        round((6.0 if i % 2 else 5.78) * math.cos(math.pi * i / 60), 3),
                        round((6.0 if i % 2 else 5.78) * math.sin(math.pi * i / 60), 3),
                    ]
                    for i in range(120)
                ],
                h=8.07,
                at=[0, 0, 6.4],
                metal=True,
            ),
            dict(rz=[[0, 14.4], [5.95, 14.4], [5.3, 15.17], [0, 15.17]], metal=True, colour="#d9d9da"),
        ],
    ),
    material="nickel plated metal",
    colour="#b5b5b6",
    finish="fine straight knurl, polished chamfer, radially spun face",
    motion=dict(kind="rotate", axis="out", range_deg=est(720, "a nut on a thread", 360)),
    refs=[
        ("TOP", "it stands out behind the plate"),
        ("REAR", "spun face"),
        ("C_TRIM", "close-up from the side"),
        ("M7", "place and size"),
    ],
    build=["Turn the nut, knurl the side, polish the chamfer.", "Post behind it."],
    unknown=["count of the knurls (60 taken)"],
)
HK = 12.46  # 10.89 beyond the plate edge
hook_o = (
    [[-5.1, -8.3]]
    + [[-5.1, 8.3]]
    + [[round(5.1 * math.sin(t), 3), round(8.3 + 2.7 * math.cos(t), 3)] for t in [math.radians(a) for a in range(-75, 90, 15)]]
    + [[5.1, 8.3], [5.1, -8.3]]
    + [[round(5.1 * math.sin(t), 3), round(-8.3 - 2.7 * math.cos(t), 3)] for t in [math.radians(a) for a in range(75, -90, -15)]]
)
P.part(
    "cord_hook",
    "Cord hook for the adaptor cable",
    "hinge",
    dict(w=rear(10.2, "between its bright edges"), hgt=rear(21.8, "z 56.4 to 78.4"), protrude=out(10.89)),
    look=dict(type="cord_hook", style="hook"),
    dims=dict(
        slot_w=rear(5.42, "slots above and below"),
        slot_hgt=rear(3.3, "slots"),
        recess_dia=rear(8.3, "round recess with the screw"),
        ears_w=mdr(13.2, "both ears of the foot, x 171.9 to 185.1"),
        lip_len=top(6.5, "end lip seen from above, 3.9 to 10.4 behind the plate edge", 0.3),
        plate_h=est(1.6, "thickness of the arched plate, not seen", 0.6),
    ),
    profile=dict(
        kind="hook",
        c="photo",
        src="REAR",
        tol=0.2,
        base="the rear panel",
        solids=[
            dict(pts=[[x, -y] for x, y in hook_o], d=6.5, axis=[0, 1, 0], at=[0, 0, HK - 3.25]),
            dict(box=[24, 13.0, 5.0], at=[0, 0, HK - 6.7], cut=True),
            *[dict(xy=rr(5.42, 3.3, 0.9, 0, y), h=20, at=[0, 0, HK - 10], cut=True) for y in (-8.14, 8.14)],
            dict(cyl=[8.6, HK - 1.0], at=[0, 0, 0]),
            dict(cyl=[8.3, 30], at=[0, 0, 1.6], cut=True),
            dict(rz=[[4.05, 1.2], [4.9, 1.2], [4.9, HK], [4.15, HK], [4.05, 1.2]]),
            dict(
                xy=[
                    [-6.6, -1.35],
                    [-5.9, -1.65],
                    [5.9, -1.65],
                    [6.6, -1.35],
                    [6.6, 1.35],
                    [5.9, 1.65],
                    [-5.9, 1.65],
                    [-6.6, 1.35],
                ],
                h=0.6,
            ),
        ],
    ),
    material="plastic",
    colour="#2c2c2d",
    finish="satin black, bright long edges",
    detail=[
        "An arched plate stands on a round post; the cable goes round the post and under the two end lips.",
        "Two slots with a small inner tongue.",
        "The screw sits deep in the post.",
    ],
    refs=[
        ("REAR", "from behind"),
        ("TOP", "from above, behind the plate edge"),
        ("M7", "outline with ears"),
        ("M9", "manual: names (p.7 explains the hook)"),
    ],
    build=[
        "Arched plate with two slots, end lips bent back.",
        "Round post with a deep screw hole and two small ears at its foot.",
    ],
    unknown=["shape between plate and panel, seen only from behind and above"],
)
P.part(
    "phones_635",
    "PHONES socket, 6.35 mm",
    "socket",
    dict(
        dia=hero(11.5, "black body"),
        protrude=hero(1.98, "face in front of the wall (1.9 to 2.05); 0.98 in front of the plate edge in the drawing", 0.15),
    ),
    look=dict(type="socket", style="jack_6_35_gold"),
    dims=dict(
        recess_dia=hero(12.75, "hole in the wall", 0.2),
        ring_dia=hero(10.6, "gold ring", 0.2),
        hole_dia=hero(7.03, "opening", 0.2),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="HERO",
        tol=0.2,
        base="the front wall",
        solids=[
            dict(rz=[[0, -12], [5.75, -12], [5.75, 1.6], [5.3, 1.9], [5.3, -11], [0, -11]], colour="#121213"),
            dict(
                rz=[[3.515, -11], [5.3, -11], [5.3, 1.98], [4.9, 1.98], [3.515, 0.7], [3.515, -11]], colour="#e2c05a", metal=True
            ),
            dict(cyl=[7.0, 0.3], at=[0, 0, -10.8], colour="#0a0a0a"),
        ],
    ),
    material="plastic body, gold plated mouth",
    colour="#121213; ring #e2c05a",
    finish="gloss black, bright gold cone",
    refs=[("HERO", "in the front wall"), ("C_FRONT", "close-up"), ("M11", "drawing"), ("SET", "straight front view")],
    build=["Black body in a 12.75 hole, gold cone from 10.6 to 7.03."],
)
P.part(
    "phones_35",
    "PHONES socket, 3.5 mm",
    "socket",
    dict(dia=hero(7.0, "face with its bevel"), protrude=hero(0.87, "face in front of the wall", 0.15)),
    look=dict(type="socket", style="jack_3_5_black"),
    dims=dict(
        recess_dia=hero(9.2, "hole in the wall", 0.2), face_dia=hero(6.0, "flat face", 0.2), hole_dia=hero(3.6, "opening", 0.1)
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="HERO",
        tol=0.2,
        base="the front wall",
        solids=[
            dict(rz=[[0, -9], [3.5, -9], [3.5, 0.4], [3.0, 0.87], [1.8, 0.87], [1.8, -8.8], [0, -8.8]], colour="#1b1b1c"),
            dict(cyl=[13, 0.5], at=[0, 0, -2.6], colour="#080808"),
        ],
    ),
    material="plastic",
    colour="#1b1b1c",
    finish="gloss black",
    refs=[("HERO", "in the front wall"), ("C_FRONT", "close-up"), ("SP_MINI", "the socket as a spare part"), ("M11", "drawing")],
    build=["Black face with a bevel in the middle of a 9.2 hole."],
)

# ---- 7. places -------------------------------------------------------------------------------------------------------------------
MID = "x and y = middle of the body; the outlines of this sheet count from there"
P.place("chassis", "body", 115.0, 152.5, FOOT, note=MID)
P.place("side_sheet", "side_right", 115.0, 152.5, mdr(Z1, "lower edge of the side sheet", 0.2), parent="body", note=MID)
P.place(
    "side_sheet",
    "side_left",
    115.0,
    152.5,
    est(Z1, "the left end is not pictured: mirror image of the right one", 0.5),
    parent="body",
    mirror=True,
    note=MID + "; mirror image, not pictured",
)
P.place("front_sheet", "front", 115.0, 152.5, hero(Z2, "lower edge of the front"), parent="body", note=MID)
P.place("top_cover", "cover", W / 2, D / 2, H - 2.0, parent="body")
for x, side in ((197.5, "right"), (32.5, "left")):
    P.place(
        "foot",
        f"foot_front_{side}",
        mdr(x, "F0 and F1"),
        est(275, "front right foot seen as a dark line under the case on the angled picture", 6),
        0.0,
        parent="body",
    )
    P.place(
        "foot",
        f"foot_rear_{side}",
        mdr(x, "F0 and F1"),
        est(29, "distance read off the rear picture by its perspective", 8),
        0.0,
        parent="body",
    )
TOP_SCREWS = [
    (7.72, 9.0),
    (222.32, 9.0),
    (7.72, 119.8),
    (222.32, 165.0),
    (65.03, 188.5),
    (165.03, 188.5),
    (65.03, 262.0),
    (165.03, 262.0),
    (7.73, 290.8),
    (222.33, 290.8),
]
for i, (x, y) in enumerate(TOP_SCREWS, 1):
    P.place(
        "screw_top",
        f"screw_top_{i}",
        top(x, "middle of the dish"),
        top(y, "middle of the dish"),
        H - 0.75,
        parent="cover",
        face="top",
    )
n = 0
for z in SIDE_Z:
    for y in SIDE_Y:
        n += 1
        P.place(
            "screw_side",
            f"screw_right_{n}",
            228.5 - 2.1,
            hero(y, "middle of the dish", 0.15),
            hero(z, "middle of the dish", 0.15),
            parent="side_right",
            face="right",
        )
        P.place(
            "screw_side",
            f"screw_left_{n}",
            1.5 + 2.1,
            est(y, "mirror image of the right side, not pictured", 2),
            est(z, "mirror image of the right side, not pictured", 2),
            parent="side_left",
            face="left",
        )
for i, (x, z) in enumerate(FRONT_SCREWS, 1):
    P.place(
        "screw_front",
        f"screw_front_{i}",
        hero(x, "middle of the hole", 0.15),
        FY - 3.3,
        hero(z, "middle of the hole", 0.15),
        parent="front",
        face="front",
    )
PANEL_SCREWS = [
    (217.7, 55.9),
    (127.5, 61.1),
    (43.6, 64.8),
    (12.3, 72.0),
    (173.5, 9.3),
    (56.5, 9.3),
    (181.8, 33.3),
    (107.4, 33.3),
    (77.5, 33.3),
    (47.8, 33.3),
]
for i, (x, z) in enumerate(PANEL_SCREWS, 1):
    P.place(
        "screw_panel",
        f"screw_rear_{i}",
        rear(x, "middle of the head"),
        RY,
        rear(z, "middle of the head"),
        parent="body",
        face="rear",
        note="beside the RCA sockets" if i > 6 else "rear panel",
    )
P.place(
    "screw_usb", "screw_usb", rear(14.1, "middle of the head"), RY, rear(33.5, "middle of the head"), parent="body", face="rear"
)
for i, (x, z) in enumerate([(172.75, 42.2), (152.95, 22.4), (146.7, 42.1), (126.9, 22.4)], 1):
    P.place(
        "screw_xlr",
        f"screw_xlr_{i}",
        rear(x, "middle of the head"),
        RY - 0.9,
        rear(z, "middle of the head"),
        parent="body",
        face="rear",
    )
P.place(
    "screw_hook",
    "screw_hook",
    rear(178.5, "middle of the hook"),
    RY - 1.6,
    rear(67.4, "middle of the hook"),
    parent="rear.cord_hook",
    face="rear",
)

dots9, dots8 = [30 * i for i in range(-4, 5)], [30 * i for i in range(-4, 5) if i]
KNOBS = [  # part, id, drawing shape or centre, section, name, label, dots, line in the middle, manual item
    ("knob_grey", "aux.trim", T["F50"], "aux", "AUX TRIM", "TRIM", dots9, False, "p8 #5"),
    ("knob_grey", "mic.level", T["F1446"], "mic", "MIC LEVEL", "LEVEL", dots9, False, "p8 #4"),
    ("knob_black", "mic.tone", T["F49"], "mic", "MIC TONE", "TONE", dots8, True, "p8 #3"),
    ("knob_black", "mixer.fx_parameter", T["F914"], "mixer", "SOUND COLOR FX PARAMETER", "PARAMETER", dots8, True, "p8 #2"),
    ("knob_grey", "mixer.trim_1", T["F1159"], "mixer", "TRIM, channel 1", "TRIM", dots9, False, "p9 #7"),
    ("knob_grey", "mixer.trim_2", T["F1411"], "mixer", "TRIM, channel 2", "TRIM", dots9, False, "p9 #7"),
    ("knob_eq", "mixer.hi_1", T["F738"], "mixer", "ISO HI, channel 1", "HI", dots8, True, "p9 #8"),
    ("knob_eq", "mixer.mid_1", T["F804"], "mixer", "ISO MID, channel 1", "MID", dots8, True, "p9 #8"),
    ("knob_eq", "mixer.low_1", T["F859"], "mixer", "ISO LOW, channel 1", "LOW", dots8, True, "p9 #8"),
    ("knob_eq", "mixer.hi_2", T["F1194"], "mixer", "ISO HI, channel 2", "HI", dots8, True, "p9 #8"),
    ("knob_eq", "mixer.mid_2", T["F1301"], "mixer", "ISO MID, channel 2", "MID", dots8, True, "p9 #8"),
    ("knob_eq", "mixer.low_2", T["F1356"], "mixer", "ISO LOW, channel 2", "LOW", dots8, True, "p9 #8"),
    (
        "knob_black",
        "mixer.master_level",
        T["F1249"],
        "mixer",
        "MASTER LEVEL",
        "LEVEL",
        [-120, -90, -60, -30, 0, 30],
        False,
        "p9 l",
    ),
    ("knob_black", "mixer.hp_mixing", T["F969"], "mixer", "HEADPHONES MIXING", "MIXING", dots8, True, "p9 k"),
    ("knob_black", "mixer.hp_level", T["F1024"], "mixer", "HEADPHONES LEVEL", "LEVEL", dots9, False, "p9 j"),
]
for part, id, at, section, name, label, dots, line, ref in KNOBS:
    P.put(
        part,
        id,
        at,
        section,
        name,
        label=label,
        manual_ref=ref,
        angle_deg=0,
        scale=dict(dots=len(dots), centre_mark=line, r_mm=9.8, dot_mm=1.0, sweep_deg=300, end_ticks=True),
    )
    x, y = float(at.x), float(at.y)
    P.print(
        "printed_dots",
        [round(x - 10.4, 2), round(y - 10.5, 2), round(x + 10.4, 2), round(y + 10.4, 2)],
        "TOP",
        centre=[round(x, 2), round(y, 2)],
        r_mm=9.8,
        dot_mm=1.0,
        angles_deg=dots,
        end_dashes=dict(angles_deg=[-150, 150] + ([0] if line else []), r0=7.4, r1=10.45, w=0.46),
        color=INK,
        note="angles from the rear edge, clockwise; the inner end of the ticks is hidden by the skirt",
    )
for i, y in ((1, T["F47"]), (2, T["F1079"])):
    x = {1: 80.0, 2: 150.0}[i]
    P.put(
        "knob_color",
        f"mixer.color_{i}",
        (tdr(x, "middle of the scale arcs"), tdr(148.2, "middle of the scale arcs")),
        "mixer",
        f"SOUND COLOR FX COLOR, channel {i}",
        label="COLOR",
        manual_ref="p9 c",
        angle_deg=0,
        scale=dict(arc=True, sweep_deg=300, r_mm=11.5),
    )
    P.print(
        "printed_arc",
        [x - 12, 136.2, x + 12, 158.7],
        "M8",
        centre=[x, 148.2],
        r_outer=11.97,
        arcs=[dict(a0=-150, a1=-2.4, w0=0.84, w1=0.84), dict(a0=2.4, a1=150, w0=0.84, w1=0.84)],
        color=INK,
        note="ring in two halves, open at the rear and in front",
    )
P.put(
    "selector_2pos",
    "aux.input_select",
    T["F51"],
    "aux",
    "AUX input selector: USB / LINE",
    label="AUX",
    position=1,
    manual_ref="p8 #6",
    function="source of AUX: computer or LINE sockets",
)
for i, f in ((1, "F1118"), (2, "F1143")):
    P.put(
        "selector_3pos",
        f"mixer.input_select_{i}",
        T[f],
        "mixer",
        f"Input selector, channel {i}: USB / LINE / PHONO",
        label="PHONO",
        position=2,
        slider=dict(w=9.6, d=6.2, x={1: 83.0, 2: 153.0}[i]),
        manual_ref="p8 #6",
        function="source of the channel: computer, LINE or PHONO sockets",
    )
P.put(
    "switch_curve",
    "mixer.xf_curve",
    T["F1531"],
    "mixer",
    "Crossfader curve: THRU / slow / steep",
    label="CROSS F. CURVE",
    position=1,
    manual_ref="p9 g",
    z_base=float(H),
)
P.put(
    "switch_reverse",
    "mixer.xf_reverse",
    T["F1535"],
    "mixer",
    "Crossfader reverse: OFF / ON",
    label="CROSS F. REVERSE",
    position=1,
    manual_ref="p9 h",
    z_base=float(H),
)
for i, f in ((1, "F43"), (2, "F44")):
    P.put(
        "key_cue",
        f"mixer.cue_{i}",
        T[f],
        "mixer",
        f"Headphones CUE, channel {i}",
        cap_text="CUE",
        hole=dict(w=20.6, d=9.6),
        face_size=dict(w=18.12, d=7.11),
        corner_r=1.2,
        manual_ref="p9 e",
    )
P.put(
    "key_filter",
    "mixer.filter",
    T["F48"],
    "mixer",
    "FILTER on / off, WAKE UP from standby",
    cap_text="FILTER",
    label="WAKE UP",
    hole=dict(w=20.59, d=9.66),
    face_size=dict(w=16.92, d=5.99),
    corner_r=1.0,
    manual_ref="p9 d",
)
FA = dict(line_mm=0.26, major_line_mm=0.5, ticks=11, major_every=10)
for i, cap, slot, x0, x1 in ((1, "F1500", "F713", 65.9, 94.0), (2, "F1513", "F1511", 135.9, 164.0)):
    s = T[slot]
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{i}",
        (s.x, T[cap].y),
        "mixer",
        f"Channel fader {i}",
        slot=dict(x=s.x, y0=s.y0, y1=s.y1, w=s.w),
        scale=dict(x0=x0, x1=x1, y0=199.44, y1=244.44, **FA),
        orientation="vertical",
        h=16.25,
        travel_mm=45,
        manual_ref="p9 f",
        function="channel volume",
    )
    P.place("slot_strip", f"slot_strip_{i}", s.x, s.y, H - 2.8, parent="cover")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (T["F1522"].x, tdr(285.5, "middle of its slot, y 284.0 to 287.0")),
    "mixer",
    "Crossfader",
    type="crossfader",
    style="crossfader",
    orientation="horizontal",
    cap=dict(w=9.07, d=20.82, h=16.25, color="#c4c4c5", finish="satin silver", shape="flat", line=True, line_color="#d7d7d7"),
    slot=dict(
        y=tdr(285.5, "middle of the slot"),
        x0=tdr(88.6, "left end of the slot"),
        x1=tdr(141.7, "right end of the slot"),
        w=tdr(3.0, "width of the slot"),
    ),
    scale=dict(x0=92.46, x1=137.46, y0=273.25, y1=297.46, ticks=11, major_every=5, line_mm=0.32, major_line_mm=0.56),
    h=16.25,
    travel_mm=45,
    manual_ref="p9 i",
    mechanism="magnetic, contact-free (maker: Magvel Fader)",
)
P.place(
    "slot_strip",
    "slot_strip_x",
    tdr(115.15, "middle of the slot"),
    tdr(285.5, "middle of the slot"),
    H - 2.8,
    rot=90,
    parent="cover",
)
P.put(
    "meter_window",
    "mixer.level_meter",
    T["F33"],
    "mixer",
    "Level indicator: CH1, MASTER L and R, CH2",
    z_base=float(H) - 1.0,
    leds=dict(
        count=9,
        pitch=6.5,
        y0=45.18,
        w=1.3,
        d=4.3,
        shape="rect",
        columns=[103.0, 114.1, 115.9, 127.0],
        colors=[LED[c] for c in ROWS],
        lit=9,
        scale_db=DB,
        note="each MASTER row is split in two halves of 1.92",
    ),
    manual_ref="p9 #9 and a",
)
P.place("meter_board", "meter_board", T["F33"].x, T["F33"].y, H - 1.18, parent="cover")
P.put(
    "led_standby",
    "mixer.standby",
    T["F77"],
    "mixer",
    "STANDBY light",
    label="STANDBY",
    z_base=float(H) - 1.0,
    inside="mixer.level_meter",
    manual_ref="p9 b",
)

RCA = [
    (188.8, "master_2", "MASTER 2"),
    (114.45, "ch2_phono", "PHONO"),
    (100.45, "ch2_line", "LINE"),
    (84.55, "ch1_phono", "PHONO"),
    (70.55, "ch1_line", "LINE"),
    (54.75, "aux", "AUX"),
]
for x, id, label in RCA:
    for part, side, z in (("rca_white", "l", 40.3), ("rca_red", "r", 26.3)):
        P.put(
            part,
            f"rear.{id}_{side}",
            (mdr(x, "middle of the socket"), mdr(z, "middle of the socket")),
            "rear",
            f"{id.replace('_', ' ').upper()} {side.upper()}",
            face="rear",
            face_y=RYv,
            label=label,
        )
for x, side in ((162.82, "r"), (136.8, "l")):
    P.put(
        "xlr",
        f"rear.master_1_{side}",
        (mdr(x, "middle of the socket"), mdr(32.2, "middle of the socket")),
        "rear",
        f"MASTER 1 {side.upper()}, balanced",
        face="rear",
        face_y=RYv,
        label="MASTER 1",
    )
P.put(
    "mic_jack",
    "rear.mic",
    (mdr(33.7, "middle of the socket"), mdr(26.3, "middle of the socket")),
    "rear",
    "MIC, unbalanced",
    face="rear",
    face_y=RYv,
    label="MIC",
    manual_ref="p7 #9",
)
P.put(
    "usb_b",
    "rear.usb",
    (mdr(14.15, "middle of the socket"), mdr(25.5, "middle of the socket")),
    "rear",
    "USB to the computer",
    face="rear",
    face_y=RYv,
    label="USB",
    manual_ref="p7 a",
)
P.put(
    "dc_in",
    "rear.dc",
    (mdr(204.3, "middle of the socket"), mdr(26.3, "middle of the socket")),
    "rear",
    "DC IN 12 V",
    face="rear",
    face_y=RYv,
    label="DC IN",
    manual_ref="p7 #3",
)
P.put(
    "power_button",
    "rear.power",
    (mdr(217.2, "middle of the button"), mdr(25.3, "middle of the button")),
    "rear",
    "Power on / off",
    face="rear",
    face_y=RYv,
    manual_ref="p7 #2",
)
P.put(
    "lock_slot",
    "rear.lock",
    (mdr(16.0, "middle of the slot"), mdr(58.2, "middle of the slot")),
    "rear",
    "Security lock slot",
    face="rear",
    face_y=RYv,
    manual_ref="p7 b",
)
P.put(
    "gnd_terminal",
    "rear.gnd",
    (mdr(92.5, "middle of the terminal"), mdr(64.9, "middle of the terminal")),
    "rear",
    "SIGNAL GND",
    face="rear",
    face_y=RYv,
    label="GND",
    manual_ref="p7 #8",
)
P.put(
    "cord_hook",
    "rear.cord_hook",
    (mdr(178.5, "middle of the hook"), mdr(67.4, "middle of the hook")),
    "rear",
    "Cord hook",
    face="rear",
    face_y=RYv,
    manual_ref="p7 #1",
)
P.put(
    "phones_635",
    "front.phones_6_35",
    (hero(28.98, "middle of the socket", 0.1), hero(53.6, "middle of the socket", 0.1)),
    "front",
    "PHONES 6.35 mm",
    face="front",
    face_y=FYv,
    manual_ref="p8 #1",
)
P.put(
    "phones_35",
    "front.phones_3_5",
    (hero(50.98, "middle of the socket", 0.1), hero(53.6, "middle of the socket", 0.1)),
    "front",
    "PHONES 3.5 mm",
    face="front",
    face_y=FYv,
    manual_ref="p8 #1",
)


# ---- 8. printing on the top ----------------------------------------------------------------------------------------------------------
def moved(q, dx, dy):
    """the box of a word in the drawing, moved to where the final artwork has it"""
    return type(q)(
        dict(
            x0=float(q.x0) + dx,
            x1=float(q.x1) + dx,
            y0=float(q.y0) + dy,
            y1=float(q.y1) + dy,
            x=float(q.x) + dx,
            y=float(q.y) + dy,
            w=float(q.w),
            h=float(q.h),
        ),
        "TOP",
        "photo",
        0.12,
        q.name,
    )


def word(text, x0, y0, x1, y1, dx=0.0, dy=0.0, m=0.3, D=T, **kw):
    q = D.box(x0 - m, y0 - m, x1 + m, y1 + m)
    far = max(abs(float(q.x0) - x0), abs(float(q.x1) - x1), abs(float(q.y0) - y0), abs(float(q.y1) - y1))
    if far > 0.45:
        raise SystemExit(f"{text}: found {plain(q.rect)}, expected {[x0, y0, x1, y1]}")
    kw.setdefault("color", INK)
    P.text(text, moved(q, dx, dy) if dx or dy else q, **kw)


INF = "\u2212\u221e"
for t, *b in (
    ("USB", 30.8, 2.5, 37.5, 5.1),
    ("LINE", 77.1, 3, 82.8, 5),
    ("LINE", 147.1, 3, 152.8, 5),
    ("PHONO", 87.3, 3, 96.9, 5),
    ("PHONO", 157.3, 3, 166.9, 5),
    ("AUX", 26.3, 11.9, 33.6, 14.5),
    ("TRIM", 75.8, 17.1, 84.1, 19.6),
    ("TRIM", 145.8, 17.1, 154.1, 19.6),
    ("TRIM", 25.8, 35, 34.1, 37.5),
    ("LINE", 33.4, 20.1, 39.2, 22.1),
    ("MASTER", 193, 28, 207, 30.6),
    ("LEVEL", 195, 35, 205, 37.4),
    (INF, 67.7, 41.3, 73.7, 43.3),
    (INF, 137.7, 41.3, 143.7, 43.3),
    ("+9", 86.2, 41.3, 90.2, 43.4),
    ("+9", 156.2, 41.3, 160.2, 43.4),
    ("HI", 78.4, 44.1, 81.3, 46.6),
    ("HI", 148.4, 44.1, 151.3, 46.6),
    (INF, 17.7, 59.2, 23.7, 61.2),
    ("+9", 36.2, 59.2, 40.2, 61.3),
    (INF, 188.7, 59.2, 194.7, 61.2),
    ("0", 205.8, 59.2, 207.2, 61.3),
    ("MIC", 26.8, 65.8, 33.1, 68.5),
    ("HEADPHONES", 188.2, 65.9, 211.7, 68.5),
    (INF, 68.1, 68.8, 74.1, 70.8, -0.5, 0),
    (INF, 138.2, 68.8, 144.2, 70.8, -0.5, 0),
    ("+6", 85.2, 68.8, 89.1, 70.9),
    ("+6", 155.3, 68.8, 159.2, 70.9),
    ("MID", 77, 72.6, 83.1, 75.1),
    ("MID", 147, 72.6, 153.1, 75.1),
    ("MIXING", 194.1, 73, 205.9, 75.6),
    ("LEVEL", 25, 73.1, 35, 75.5),
    (INF, 68.1, 97.2, 74.1, 99.3, -0.5, 0),
    (INF, 138.2, 97.2, 144.2, 99.3, -0.5, 0),
    ("+6", 85.2, 97.2, 89.1, 99.3),
    ("+6", 155.3, 97.2, 159.2, 99.3),
    ("CUE", 188.1, 97.2, 193.7, 99.3),
    ("MASTER", 206.1, 97.2, 217.2, 99.3),
    (INF, 17.7, 97.3, 23.7, 99.3),
    ("0", 36.2, 97.3, 37.7, 99.4),
    ("TONE", 25.4, 101.1, 34.5, 103.7),
    ("LOW", 76.4, 101.1, 83.9, 103.7),
    ("LOW", 146.4, 101.1, 153.9, 103.7),
    ("LEVEL", 195, 101.5, 205, 104),
    ("LOW", 18.8, 125.8, 24.6, 127.8),
    ("HI", 35.3, 125.9, 37.6, 127.8),
    (INF, 187.7, 125.8, 193.7, 127.8),
    ("0", 206.2, 125.8, 207.7, 127.8),
    (INF, 68.1, 125.9, 74.1, 127.9, -0.5, 0.37),
    (INF, 138.2, 125.9, 144.2, 127.9, -0.5, 0.37),
    ("+6", 85.2, 125.9, 89.1, 128, 0, 0.34),
    ("+6", 155.3, 125.9, 159.2, 128, 0, 0.34),
    ("SOUND", 97.6, 132, 111.3, 134.9, 0, 0.61),
    ("COLOR", 112.6, 132, 126.2, 134.9, 0, 0.61),
    ("FX", 127.6, 132.1, 132.2, 134.9, 0, 0.61),
    ("PARAMETER", 19.7, 133.4, 40.9, 135.8, 0, -1.4),
    ("COLOR", 54.1, 146.3, 66.0, 148.9),
    ("COLOR", 164.0, 146.3, 175.9, 148.9),
    ("MIN", 18.6, 156.6, 23.4, 158.6, -1.06, -0.82),
    ("MAX", 36.8, 156.6, 42.8, 158.6, 0.42, -0.83),
    ("LOW", 65.9, 159.3, 71.9, 161.4, 0.38, 0.73),
    ("LOW", 135.9, 159.3, 141.9, 161.4, 0.36, 0.71),
    ("HI", 89.1, 159.4, 91.4, 161.4, -1.07, 0.73),
    ("HI", 159.1, 159.4, 161.4, 161.4, -0.70, 0.72),
    ("CROSS F. CURVE", 104, 199.4, 126, 201.5),
    ("THRU", 103.4, 203.1, 110.7, 205.1),
    ("CROSS F. REVERSE", 102.3, 229.3, 127.6, 231.4),
    ("OFF", 106.7, 232.4, 111.9, 234.5),
    ("ON", 118.1, 232.4, 121.8, 234.5),
    ("2 CHANNEL DJ MIXER", 167.1, 298.9, 198.6, 301.2, -0.26, 0),
):
    word(t, *b)
for t, f in (("1", "F489"), ("2", "F488")):
    P.text(t, T[f], color=INK)
for box in ((58, 85, 70, 88.6), (161, 85, 171, 88.6)):
    P.text("ISO", T.box(*box), color=INK)

# small signs and lines along the rear edge: they name the sockets below them
line = lambda pts, wide, src="M8", **kw: P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    points=pts,
    line_mm=wide,
    **{**dict(color=INK), **kw},
)
fill = lambda rect, src="M8", **kw: P.print("printed_fill", rect, src, **{**dict(color=INK), **kw})
for rect in ([13.65, 1.5, 14.65, 3.92], [14.65, 3.63, 21.38, 3.92], [216.71, 1.5, 217.71, 3.92], [209.98, 3.63, 216.71, 3.92]):
    fill(rect, note="bracket that points to the USB socket or the power button below", corner_r=0.05)
icon = lambda what, x0, y0, x1, y1, src="M8", **kw: P.print(
    "printed_icon", [x0, y0, x1, y1], src, icon=what, **{**dict(color=INK), **kw}
)
icon(
    "laptop",
    22.44,
    1.55,
    29.77,
    6.05,
    note="screen: frame 5.6 x 3.12 outside, 4.69 x 2.58 inside, from y 1.55; base: filled trapezoid (23.3, 4.95) (28.9, 4.95) (29.77, 6.05) (22.44, 6.05)",
)
icon("power sign", 204.5, 1.2, 208.6, 5.8, note="ring open at the top with an upright bar")
for x in (0.0, 69.98):
    icon("laptop", round(68.9 + x, 2), 2.3, round(73.1 + x, 2), 5.0, note="the same laptop sign, smaller")
    line(
        [[round(72.3 + x, 2), 5.66], [round(72.3 + x, 2), 6.35], [round(72.6 + x, 2), 6.6], [round(75.66 + x, 2), 6.6]],
        0.3,
        note="bracket from the laptop sign to the first dot, rounded corner",
    )
    line(
        [[round(87.7 + x, 2), 5.66], [round(87.7 + x, 2), 6.35], [round(87.4 + x, 2), 6.6], [round(84.35 + x, 2), 6.6]],
        0.3,
        note="bracket from PHONO to the third dot, rounded corner",
    )
    P.print(
        "printed_dots",
        [round(76.4 + x, 2), 6.0, round(83.6 + x, 2), 7.2],
        "M8",
        points=[[round(q + x, 2), 6.6] for q in (77.0, 80.0, 83.0)],
        dot_mm=1.2,
        color=INK,
        note="positions of the lever",
    )
P.print(
    "printed_dots",
    [27.86, 21.37, 32.05, 22.57],
    "M8",
    points=[[28.46, 21.97], [31.45, 21.97]],
    dot_mm=1.2,
    color=INK,
    note="positions of the lever",
)
icon("laptop", 22.1, 19.5, 26.4, 22.2, note="the same laptop sign, smaller")

# lines
for x in (54.23, 175.59):
    fill([x - 0.25, 11.04, x + 0.25, 126.23], "TOP", corner_r=0.05, note="divider between the three groups")
for pts in (
    [[66.64, 58.61], [63.77, 58.61], [63.77, 84.09]],
    [[63.77, 89.46], [63.77, 115.61], [66.64, 115.61]],
    [[163.36, 58.61], [166.23, 58.61], [166.23, 84.08]],
    [[166.23, 89.52], [166.23, 115.61], [163.36, 115.61]],
):
    line(pts, 0.3, note="ISO bracket round the three EQ knobs")
line(
    [[2.3, 129.5], [54.2, 129.5], [58.6, 133.79], [96.25, 133.79]],
    0.5,
    "TOP",
    note="upper edge of the SOUND COLOR FX field, left half; final artwork",
)
line([[133.53, 133.79], [171.3, 133.79], [175.5, 129.5], [227.51, 129.5]], 0.5, "TOP", note="the same, right half")
P.print(
    "printed_arc",
    [200, 38.2, 210.8, 54.1],
    "TOP",
    centre=[200.0, 49.0],
    r_outer=10.06,
    arcs=[dict(a0=60, a1=120, w0=0.8, w1=0.8)],
    color=INK,
    note="MASTER LEVEL: the last part of the scale is a band",
)
line(
    [
        [round(200 + a, 2), round(49 + b, 2), round(200 + c, 2), round(49 + d, 2)]
        for (a, b), (c, d) in ((pol(9.26, q), pol(10.78, q)) for q in (60, 90, 120))
    ],
    0.46,
    "TOP",
    note="MASTER LEVEL: ends and middle of that band",
)
line(
    [[112.41, 205.61], [113.9, 203.6], [115.6, 202.7], [117.41, 202.61]],
    0.33,
    note="CROSS F. CURVE sign: slow curve, falling and rising branch cross",
)
line([[117.41, 205.61], [115.9, 203.6], [114.2, 202.7], [112.41, 202.61]], 0.33, note="slow curve, second branch")
line(
    [[119.78, 205.61, 121.5, 202.62], [124.76, 205.61, 123.05, 202.62], [119.78, 202.62, 124.76, 202.62]],
    0.33,
    note="CROSS F. CURVE sign: steep curve",
)
P.print(
    "printed_dots",
    [113.4, 233.3, 116.6, 234.5],
    "M8",
    points=[[114.0, 233.9], [116.0, 233.9]],
    dot_mm=1.2,
    color=INK,
    note="positions of the REVERSE switch",
)

# paint fields: satin black is the ground colour, the gloss field lies behind it with a step in the middle
GLOSS = "#060607"
fill(
    [0.0, 0.0, 230.0, 159.17],
    "TOP",
    color=GLOSS,
    corner_r=3.0,
    layer="paint",
    note="gloss black paint field, rear part; under all printing",
)
for i in range(11):
    y = 159.17 + 0.5 * i
    s = min(5.4, y + 0.25 - 159.17) * 5.23 / 5.48
    fill(
        [round(52.06 + s, 2), round(y, 2), round(177.8 - s, 2), round(min(164.65, y + 0.5), 2)],
        "TOP",
        color=GLOSS,
        corner_r=0.0,
        layer="paint",
        note="gloss field, middle part: its ends slope from (52.06, 159.17) to (57.29, 164.65) and mirrored",
    )


def dot_grid():
    """the light dots of the SOUND COLOR FX field: square grid, pitch 1.10; left out under words, scales, keys and knobs"""
    words = [f["rect"] for f in P.prints["top"] if f["kind"] == "printed_text"] + [[109.23, 152.43, 121.05, 155.41]]
    out = []
    for j in range(31):
        y = round(131.06 + 1.1 * j, 2)
        for i in range(209):
            x = round(0.68 + 1.1 * i, 2)
            edge = min(x, 230 - x)  # the field is the same on both sides
            if y < 129.75 + 0.55 and True or edge > 54.4 and y < 134.05 + min(0.0, (58.6 - edge)) + 0.45:
                continue
            if y > 159.17 and edge < 52.06 + (y - 159.17) * 5.23 / 5.48 + 0.3:
                continue
            if any(a - 0.35 < x < c + 0.35 and b - 0.35 < y < d + 0.35 for a, b, c, d in words):
                continue
            if abs(x - 115.1) < 10.6 and abs(y - 146.47) < 5.15:
                continue
            r = [math.hypot(x - q, y - 148.2) for q in (80, 150)]
            if min(r) < 8.9 or 10.85 < min(r) < 12.25:
                continue
            q = math.hypot(x - 30, y - 147.8)
            if q < 8.35 or any(
                math.hypot(x - 30 - a, y - 147.8 - b) < 0.85 for a, b in (pol(9.8, k) for k in dots8 + [0, 150, -150])
            ):
                continue
            out.append([x, y])
    return out


GRID = dot_grid()
P.print(
    "printed_dots",
    [0.45, 130.8, 229.7, 164.3],
    "TOP",
    points=GRID,
    dot_mm=0.45,
    color="#c9c9c9",
    pattern=dict(
        shape="square grid",
        step_mm=1.1,
        dot_mm=0.45,
        first=[0.68, 131.06],
        columns=209,
        rows=31,
        left_out="under words, scales, keys and knobs",
    ),
    note="light dots of the SOUND COLOR FX field",
)

# keys
P.text("CUE", T.box(76, 169.6, 84, 173), color="#141414", level=2.35, on="mixer.cue_1")
P.text("CUE", T.box(146, 169.6, 154, 173), color="#141414", level=2.35, on="mixer.cue_2")
fill(
    T["F1595"].rect,
    "M8",
    color="#050505",
    level=2.3,
    on="mixer.filter",
    corner_r=0.1,
    note="black field on the key; its letters are left open",
)
Shape = type(T["F11"])
FB = Shape(dict(x0=109.3, x1=120.7, y0=145.2, y1=147.8, x=115.0, y=146.5, w=11.4, h=2.6), "TOP", "photo", 0.15, "FILTER")
P.text("FILTER", FB, color="#ebebeb", level=2.32, on="mixer.filter")
fill(T["F1642"].rect, "M8", corner_r=0.34, note="light box round WAKE UP")
P.text(
    "WAKE UP",
    Shape(dict(x0=110.35, x1=119.95, y0=152.98, y1=154.88, x=115.15, y=153.93, w=9.6, h=1.9), "TOP", "photo", 0.2, "WAKE UP"),
    color="#121213",
)

# level indicator: words and figures behind the window
M = dict(level=-0.95, on=None)
mw = lambda t, x0, y0, x1, y1, color=INK: word(t, x0, y0, x1, y1, color=color, level=-0.95)
mw("CH1", 100.51, 33.77, 105.06, 35.71), mw("MASTER", 109.68, 33.77, 120.12, 35.71), mw("CH2", 124.51, 33.77, 129.49, 35.71), mw(
    "CLIP", 112.04, 37.78, 117.65, 39.72, "#ff5050"
), mw("STANDBY", 108.58, 109.26, 121.41, 111.36)
for t, *b in (
    ("12", 107.23, 44.27, 109.87, 46.12),
    ("9", 107.92, 50.77, 109.18, 52.65),
    ("6", 107.92, 57.26, 109.18, 59.14),
    ("3", 107.91, 63.75, 109.19, 65.63),
    ("0", 107.92, 70.24, 109.18, 72.12),
    ("-6", 106.56, 76.55, 109.18, 78.43),
    ("-12", 106.23, 83.27, 109.87, 85.11),
    ("-18", 106.23, 89.68, 109.88, 91.57),
    ("-24", 106.23, 96.24, 109.89, 98.08),
    ("dB", 107.23, 101.24, 109.86, 102.78),
):
    mw(t, *b), mw(t, round(b[0] + 12.9, 2), b[1], round(b[2] + 12.9, 2), b[3])

for rect, what in (
    ([93.9, 13.1, 136.0, 19.2], "maker logo behind the level indicator"),
    ([7.6, 295.7, 31.0, 301.4], "software partner's logo, front left corner"),
    ([201.4, 297.1, 222.4, 301.3], "model name, front right corner"),
    ([93.9, 265.7, 136.1, 268.6], "trade name of the crossfader"),
):
    P.brand(rect, "M8", what, color=INK)

# ---- 9. printing on the rear and the front ---------------------------------------------------------------------------------------------
RT = dict(face="rear", D=R, m=0.35)
DARK = "#1a1a1b"
for t, *b in (
    ("SIGNAL", 74.96, 64.03, 85, 66.11),
    ("GND", 79.05, 61.05, 84.97, 63.13),
    ("USB", 10.72, 42.9, 17.58, 45.51),
    ("MASTER 2", 178.34, 51.17, 195.26, 53.78),
    ("MASTER 1", 141.46, 51.15, 157.79, 53.75),
    ("CH2", 103.97, 51.15, 111.03, 53.75),
    ("CH1", 74.36, 51.15, 80.84, 53.75),
    ("AUX", 49.73, 51.18, 56.87, 53.72),
    ("MIC", 30.48, 51.15, 36.67, 53.75),
    ("PHONO", 109.41, 47.04, 119.15, 49.12),
    ("PHONO", 79.68, 47.04, 89.42, 49.12),
    ("LINE", 97.52, 47.09, 103.33, 49.08),
    ("LINE", 67.64, 47.09, 73.45, 49.08),
    ("LINE", 51.84, 47.09, 57.66, 49.08),
    ("L", 181.12, 43.57, 182.47, 45.55),
    ("L", 127.4, 43.57, 128.75, 45.55),
    ("L", 106.77, 43.57, 108.12, 45.55),
    ("L", 76.87, 43.57, 78.23, 45.55),
    ("L", 47.07, 43.57, 48.42, 45.55),
    ("R", 153.08, 43.57, 154.75, 45.55),
    ("R", 180.96, 21.05, 182.64, 23.04),
    ("R", 106.61, 21.05, 108.29, 23.04),
    ("R", 76.71, 21.05, 78.39, 23.04),
    ("R", 46.91, 21.05, 48.59, 23.04),
    ("UNBALANCED", 25.15, 36.96, 42.19, 38.84),
    ("DC IN", 199.81, 31.95, 208.79, 34.55),
    ("12 V", 202.06, 18.54, 206.54, 20.6),
    ("1 GND", 154.56, 15.16, 161.22, 17.04),
    ("2 HOT", 138.97, 15.15, 145.93, 17.03),
    ("3 COLD", 138.88, 12.05, 147.84, 13.93),
):
    word(t, *b, **RT, color=DARK if t in ("USB", "MASTER 2", "MASTER 1", "CH2", "CH1", "AUX", "MIC") else INK)
rf = lambda rect, src="M7", **kw: fill([round(v, 2) for v in rect], src, face="rear", **kw)
rl = lambda pts, wide, src="M7", **kw: line(pts, wide, src, face="rear", **kw)
arc_print = lambda c, r, w, a0, a1, src, face, note: P.print(
    "printed_arc",
    [round(c[0] - r, 2), round(c[1] - r, 2), round(c[0] + r, 2), round(c[1] + r, 2)],
    src,
    face=face,
    centre=list(c),
    r_outer=r,
    arcs=[dict(a0=a0, a1=a1, w0=w, w1=w)],
    color=INK,
    note=note,
)

# frames round the sockets: light headers with round upper corners, thin lines below them
for x0, x1 in ((176.55, 196.3), (122.2, 176.55), (92.3, 122.2), (62.4, 92.3), (43.7, 62.4), (23.2, 43.7)):
    rf([x0 - 0.25, 50.05, x1 + 0.25, 54.85], corner_r=2.0, note="header of a frame: only its two upper corners are round")
    rf([x0 - 0.25, 50.05, x1 + 0.25, 52.4], corner_r=0.0, note="lower half of that header, square corners")
for x in (23.2, 43.7, 62.4, 92.3, 122.2, 176.55, 196.3):
    rf([x - 0.25, 15.8, x + 0.25, 50.1], corner_r=0.0, note="upright of the frame")
rf([22.95, 15.8, 137.27, 16.3], corner_r=0.0, note="lower line of the frame"), rf(
    [162.92, 15.8, 196.55, 16.3], corner_r=0.0, note="lower line of the frame; open at the pin sign"
)
rf([7.65, 41.8, 20.65, 46.6], corner_r=2.0, note="header of the USB frame: only its two upper corners are round"), rf(
    [7.65, 41.8, 20.65, 44.0], corner_r=0.0, note="lower half of that header"
)
for rect in ([7.65, 15.8, 8.15, 42.0], [20.15, 15.8, 20.65, 42.0], [7.65, 15.8, 20.65, 16.3]):
    rf(rect, corner_r=0.0, note="USB frame")
# the header words were drawn first; the previewer paints in this order, so they are written once more on top of the light fields
HEAD = [f for f in P.prints["rear"] if f["kind"] == "printed_text" and f.get("color") == DARK]
P.prints["rear"] = [f for f in P.prints["rear"] if f not in HEAD] + HEAD

# signs on the rear
arc_print((150.25, 16.09), 2.52, 0.33, 0, 360, "M7", "rear", "pin sign of the XLR sockets: rim")
for x, z in ((151.52, 16.09), (148.96, 16.09), (150.25, 14.72)):
    arc_print((x, z), 0.58, 0.21, 0, 360, "M7", "rear", "pin sign: pin")
rl([[153.75, 16.09], [152.1, 16.09]], 0.2, note="pin sign: lead to 1 GND"), rl(
    [[148.4, 16.09], [146.75, 16.09]], 0.2, note="pin sign: lead to 2 HOT"
), rl([[150.25, 14.15], [150.25, 12.99], [148.62, 12.99]], 0.2, note="pin sign: lead to 3 COLD")
for x in (207.5, 201.09):
    rl([[x - 1.2, 16.2], [x, 17.4], [x + 1.2, 16.2], [x, 15.0], [x - 1.2, 16.2]], 0.2, note="polarity sign: diamond")
rl([[206.92, 16.2], [208.09, 16.2]], 0.2, note="minus, outside"), rl(
    [[200.51, 16.2], [201.68, 16.2]], 0.2, note="plus, centre pin"
), rl([[201.09, 15.61], [201.09, 16.79]], 0.2, note="plus")
rl([[206.3, 16.2], [205.35, 16.2]], 0.2, note="polarity sign"), rl([[204.17, 16.2], [202.3, 16.2]], 0.2, note="polarity sign")
arc_print((204.17, 16.2), 1.18, 0.22, -53, 233, "M7", "rear", "polarity sign: sleeve, open toward the plus")
P.print(
    "printed_dots",
    [203.72, 15.75, 204.62, 16.65],
    "M7",
    face="rear",
    points=[[204.17, 16.2]],
    dot_mm=0.9,
    color=INK,
    note="polarity sign: pin",
)
rl([[98.5, 64.94], [101.8, 64.94], [101.8, 61.99]], 0.28, note="ground sign: lead from the terminal"), rl(
    [[100.15, 61.99], [103.43, 61.99]], 0.28, note="ground sign: bar"
)
rl(
    [[103.35, 61.95, 103.68, 61.1], [101.8, 61.95, 102.2, 61.1], [100.3, 61.95, 100.72, 61.1]],
    0.3,
    note="ground sign: three slanted strokes",
)
arc_print(
    (217.15, 36.0),
    2.53,
    0.57,
    27,
    333,
    "REAR",
    "rear",
    "power sign: ring, open at the top; 2.1 higher than in the manual drawing",
)
rf([216.87, 36.05, 217.43, 39.05], "REAR", corner_r=0.0, note="power sign: bar")
arc_print((217.2, 25.3), 6.5, 0.52, 0, 360, "REAR", "rear", "ring printed round the power button")
icon(
    "laptop",
    11.65,
    37.22,
    16.65,
    40.59,
    "M7",
    face="rear",
    note="screen 3.82 x 2.35 with a 3.2 x 1.93 hole, base as a filled trapezoid 5.0 wide with a small notch",
)
icon(
    "padlock with a K",
    14.25,
    63.25,
    17.74,
    68.25,
    "M7",
    face="rear",
    note="lock body 3.49 x 3.2, shackle 2.5 wide, line 0.5; a dark K in the body",
)
for rect, what in (
    ([84.2, 73.28, 145.8, 82.02], "maker logo"),
    ([22.2, 73.9, 56.6, 82.1], "software partner's logo"),
    ([186.28, 77.97, 203.63, 81.49], "model name"),
    ([186.28, 70.06, 221.87, 75.21], "origin text with the maker's name in English and French, two lines"),
):
    P.brand(rect, "M7", what, face="rear", color=INK)

# front
P.print(
    "printed_line",
    [37.0, 53.45, 44.8, 53.75],
    "HERO",
    face="front",
    points=[[37.0, 53.6], [44.8, 53.6]],
    line_mm=0.3,
    color="#eeeeee",
    note="line between the two sockets",
)
arc_print((40.93, 60.6), 2.17, 0.58, -118, 118, "HERO", "front", "headphones sign: band")
line(
    [[39.42, 59.1, 39.7, 57.8], [42.43, 59.1, 42.15, 57.8]],
    0.8,
    "HERO",
    face="front",
    note="headphones sign: both ear pads, leaning",
)
for rect, what in (([69.5, 62.0, 160.3, 75.0], "maker logo"), ([94.0, 18.0, 136.0, 28.0], "software partner's logo")):
    P.brand(rect, "HERO", what, face="front", color="#eeeeee")

# ---- 10. spare parts ---------------------------------------------------------------------------------------------------------------------
AL, PAGE = "https://www.audiolights.gr/eshop/images/", "https://www.audiolights.gr/eshop/proionta.php?products_id="
for parts, number, picture, page, shows in (
    ("knob_color", "DAA1373", "pioneer-daa1373-18s.jpg", "9523", "COLOR knob"),
    ("knob_eq", "DAA1438", "pioneer-daa1438-0725s.jpg", "14253", "EQ knob"),
    ("knob_black", "DAA1382", "pioneer-daa1382-0725s.jpg", "14261", "knob of MASTER LEVEL and HEADPHONES"),
    ("knob_grey", "DAA1381", "pioneer-daa1381-0725s.jpg", "14254", "knob of TRIM and MIC LEVEL"),
    (["selector_3pos", "selector_2pos"], "DAC2773", "pioneer-dac2773-16s.jpg", "9524", "lever of the input selector"),
    ("fader_cap", "DAC2935", "pioneer-dac2935-set-1-18s.jpg", "9303", "fader cap set"),
    (["rca_white", "rca_red"], "AKB7172", "pioneer-akb7172-1023s.jpg", "13178", "block of four RCA sockets"),
    (["phones_635", "mic_jack"], "DKN1653", "pioneer-dkn1653-0719s.jpg", "10162", "6.35 mm socket, the same for PHONES and MIC"),
    ("dc_in", "DKN1649", "pioneer-dkn1649-1219s.jpg", "10393", "DC IN socket"),
    ("usb_b", "DKN1237", "pioneer-dkn1237-18s.jpg", "9255", "USB type B socket"),
    ("xlr", "DKB1093", "pioneer-dkb1093-0521s.jpg", "11685", "XLR male socket"),
    ("power_button", "ASG1102", "s6760s-asg1102-1222s.jpg", "12814", "push switch under the power button"),
    ("slot_strip", "DCV1010", "pioneer-dcv1010-1-0123s.jpg", "9211", "channel fader under the strip"),
    (["key_cue", "key_filter"], "DSG1079", "pioneer-dsg1079-1-0421s.jpg", "4589", "tact switch under the keys"),
):
    P.spare(parts, number, AL + picture, PAGE + page, shows)

# ---- 10b. cameras ----------------------------------------------------------------------------------------------------------------------
# HERO: marks matched between the straight and the angled render. The tester's photos: patches of the maker's flat artwork found again
# on the top, front and rear faces of the real unit; a fifth of the marks was left out as the test.
P.camera_file("HERO", "work/cam-hero.json", "Maker render, three-quarter view")
for key, f, name in (
    ("B_HERO", "g06", "Photo: whole unit from the front"),
    ("B_FRONT", "g03", "Photo: front and top"),
    ("B_LEFT", "b02", "Photo: left end, top and front"),
    ("B_REAR", "g01", "Photo: rear panel"),
    ("B_PANEL", "b14", "Photo: rear half of the panel"),
    ("B_KEYS", "b15", "Photo: CUE and FILTER keys"),
    ("B_SEL", "g16", "Photo: selector, TRIM and EQ knobs"),
    ("B_FADER", "g12", "Photo: faders and slide switches"),
):
    P.camera_file(key, f"work/cam-{f}.json", name)
P.flat_file("TOP", "work/flat.json", "28 of 30 pieces lie within 0.5 mm; the tool compares the CUE keys with the word on them")

# ---- 11. what is missing, how to use it ------------------------------------------------------------------------------------------------------
P.gaps = [
    "Bottom: no picture was found. Not known: screws, vents, type label, whether feet are glued or screwed. The feet are drawn from behind; their distance from front and rear was read off by perspective (+-6 to 8 mm).",
    "Inside: no picture, no service manual and no exploded view was found. The maker's spare numbers name the controls: DCS1116 (EQ, COLOR, MIXING, PARAMETER, TONE), DCS1117 (TRIM, MASTER LEVEL, HEADPHONES LEVEL), DCS1136 (MIC LEVEL), DCV1010 (channel faders), board DWX4145, AC adaptor DWR1571.",
    "Left and right end: no picture straight from the side. The right end is measured on the maker's three-quarter render, the left end on the tester's photo of a real unit.",
    "Manual drawing against final artwork: the drawing shows two divider lines at x 98.4 and 131.7 and grey bars behind the AUX and MIC labels that no picture shows; they are left out. PARAMETER, MIN, MAX, LOW, HI and the lowest row of -oo and +6 are printed up to 1.4 mm away from their places in the drawing, the power sign on the rear 2.1 mm higher; the places here are those of the final artwork.",
    "The drawing shows MASTER 2 with hexagon nuts. The maker's render and the tester's photo show the same round RCA sockets as the others; they count.",
    "MASTER LEVEL: the drawing has a tick at 12 o'clock, render and photo have a dot.",
    "Depth of the rear panel behind the plate edge (1.57 +-0.7) is reasoned, not seen; everything that stands on the panel moves with it. How far each piece stands out behind the plate edge is measured.",
    "Depth of sockets, insert faces and pins inside the housing: not visible.",
    "Release: the task names 2018; the maker's launch news is dated 7 September 2017 and the manual (c) 2017.",
]
P.brief = dict(
    summary="Two-channel scratch mixer in black: five rows of round knobs left, middle and right of a level window, three silver fader caps, two milky CUE keys that light blue, two silver COLOR knobs in a field of fine dots.",
    start_from="The DJM-250MK2 build in the repo is the closest twin (a tester calls both units identical apart from the CUE light and one logo). Compare every number with this packet.",
    new_shapes=[
        "Knobs with 11 grooves: round grooves that end round above the skirt (black and EQ), narrow upright grooves with a flat nose under the pointer (grey).",
        "COLOR knob: 12 scallops, leaning side, polished chamfer, radially spun disc, raised white rib that runs down the rear side.",
        "Fader cap: two leaning silver halves with a white core between them.",
        "Case of three thin sheets: rear panel and bottom in one, two side sheets with round screw dishes, a front sheet bent round both corners.",
        "Cord hook: arched plate on a deep round post.",
    ],
)
P.play = [
    "Input selectors: computer (USB), LINE or PHONO per channel; AUX: USB or LINE.",
    "HI, MID, LOW: -oo to +6 dB (20 kHz, 1 kHz, 20 Hz). TRIM: -oo to +9 dB.",
    "MIC TONE: left cuts the highs, right cuts the lows, 0 to -12 dB.",
    "FILTER switches the SOUND COLOR FX on (the key flashes while it is on) and wakes the unit from standby. COLOR left: low-pass, right: high-pass. PARAMETER: resonance.",
    "Red STANDBY light: the unit sleeps. CLIP above the MASTER columns flashes slowly just before distortion and fast when it distorts.",
    "CUE 1 and 2 send the channel to the headphones; MIXING blends CUE and MASTER.",
    "CROSS F. CURVE: THRU, slow, steep. CROSS F. REVERSE swaps the sides of the crossfader.",
    "MASTER LEVEL drives MASTER 1 (XLR) and MASTER 2 (RCA).",
    "Do not pull at the fader caps: a stopper holds them.",
]
P.extra = dict(
    fields=[
        dict(
            name="gloss",
            where="rear part of the plate down to y 159.17 at the sides and 164.65 in the middle",
            roughness=est(0.15, "clear reflections of the knobs in the render and in the photos", 0.05),
            colour="#060607",
            grain="fine multicoloured glitter, grains 0.1 to 0.3 mm, sparse",
        ),
        dict(
            name="satin",
            where="front part of the plate",
            roughness=est(0.5, "only a soft shine in the photos", 0.1),
            colour="#242425",
            grain="the same glitter",
        ),
    ],
    lights_off=dict(
        cue_keys="milky light grey #cbcdcc, black letters",
        filter_key="grey-white frame and sides #a5a9aa, black field, letters grey-beige #a09c90",
        level_fields="flat light grey #95999e, all the same",
        clip="grey letters #85878a",
        standby="flat light grey #acacae",
        src="B_KEYS, B_PANEL",
    ),
    in_the_box=["AC adaptor with cable (DWR1571, black, not modelled)", "USB cable", "printed papers"],
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
