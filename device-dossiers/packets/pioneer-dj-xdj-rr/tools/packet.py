"""XDJ-RR packet. Run:  MEASURE_KIT=<kit folder> python3 packet.py   (needs the private raw folder; see sources.json)

Places: x from the left end, y from the main rear wall toward the player (the screen housing hangs over that wall: its y is negative),
z above the desk, h above the level top face. The top drawing counts from the rear edge of the housing: y = drawing - 37.387.
Everything on the leaning screen housing lies in the window plane z = 74.17 - 0.17633 * (y + 31.327), 10 degrees down toward the player.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-xdj-rr"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, Q, SM = "manual/XDJ-RR_DRI1568B_manual.pdf", "manual/XDJ-RR_DRH1517C_quickstart_manual.pdf", "service/XDJ-RR.pdf"
P.source("M10", M, page=10, title="Operating instructions p.10: top view drawing", tag="drw", tol=0.2)
P.source("M8r", M, page=8, title="Operating instructions p.8: rear view drawing", tag="drw", tol=0.15)
P.source("M8f", M, page=8, title="Operating instructions p.8: front view drawing with the headphone sockets", tag="drw", tol=0.15)
P.source("M11", M, page=11, title="Operating instructions p.11: what the deck controls do")
P.source("M16", M, page=16, title="Operating instructions p.16: what the browse section does")
P.source(
    "M23", M, page=23, title="Operating instructions p.23: mixer section and the CROSS FADER CURVE switch", tag="drw", tol=0.2
)
P.source("Q17", Q, page=17, title="Quick start guide p.17: specifications")
P.source("SV1", SM, page=1, title="Service manual RRV4687 p.61: packing with the accessories")
P.source(
    "SV3", SM, page=3, title="Service manual RRV4687 p.63: exploded view, bottom section, true isometric", tag="drw", tol=0.4
)
P.source("SV4", SM, page=4, title="Service manual RRV4687 p.64: part numbers of the bottom section")
P.source("SV5", SM, page=5, title="Service manual RRV4687 p.65: boards behind the rear wall")
P.source(
    "SV6", SM, page=6, title="Service manual RRV4687 p.66: exploded view, control panel (1/2), true isometric", tag="drw", tol=0.2
)
P.source("SV7", SM, page=7, title="Service manual RRV4687 p.67: part numbers, control panel (1/2)")
P.source("SV8", SM, page=8, title="Service manual RRV4687 p.68: exploded view, control panel (2/2)", tag="drw", tol=0.4)
P.source("SV9", SM, page=9, title="Service manual RRV4687 p.69: part numbers, control panel (2/2)")
P.source("SV10", SM, page=10, title="Service manual RRV4687 p.70: exploded view, LCD section, true isometric", tag="drw", tol=0.2)
P.source("SV11", SM, page=11, title="Service manual RRV4687 p.71: part numbers, LCD section")
for k, f, t in (
    ("HERO", "pioneerdj_xdj-rr_2.png", "Maker render, three-quarter view, 3000 px"),
    ("FRONT", "pioneerdj_xdj-rr_3.png", "Maker render, high front view, 3000 px"),
    ("FLAT", "pioneerdj_xdj-rr_8.png", "Maker render, straight-on top view, 3000 px"),
    ("REAR", "microcms-assets_51184CCD-1681-4D1E-943E-D68F04D58A2F.png", "Maker render, straight rear view, 3000 px"),
    ("TOPB", "pioneerdj_xdj-rr_1.png", "Maker render, top view, 3095 px"),
    ("JOGUSB", "pioneerdj_xdj-rr_9.png", "Maker close-up, USB strip and jog"),
    ("STICK", "pioneerdj_xdj-rr_4.png", "Maker render, front view with a USB stick in place"),
    ("C_PADS", "microcms-assets_080C9FDA-909E-4685-9C8F-C234BBFD6FD5.jpg", "Maker close-up, pads and mode keys"),
    ("C_SCREEN", "microcms-assets_980A51EA-D1C8-43FF-9932-83C668606921.jpg", "Maker close-up, screen housing"),
    ("C_USB", "microcms-assets_AE775E6A-C18C-4FEB-8950-D614C9B6970D.jpg", "Maker close-up, USB slots"),
    ("C_AUXMIC", "microcms-assets_E709BA63-6CC4-45FA-9024-5913E12DAFD9.jpg", "Maker close-up, AUX and MIC sockets"),
    ("C_REC", "microcms-assets_EC316D5D-00E2-4B98-9691-8C0467640ADD.jpg", "Maker close-up, USB 2 slot and MASTER REC"),
    ("C_MIX", "microcms-assets_FC032357-791F-4B3F-81BE-E0F7BF2AAB72.jpg", "Maker close-up, mixer"),
    ("B00", "bonedo_00_Pioneer_XDJ-RR_DJ-Controller_Test.jpg", "Test unit, front from above, switched on"),
    ("B06", "bonedo_06_Pioneer_XDJ-RR.jpg", "Test unit, contents of the box"),
    ("B07", "bonedo_07_Pioneer_XDJ-RR.jpg", "Test unit, front from above, switched off"),
    ("B08", "bonedo_08_Pioneer_XDJ-RR.jpg", "Test unit, straight rear view"),
    ("B10", "bonedo_10_Pioneer_XDJ-RR.jpg", "Test unit, from above at an angle"),
    ("B13", "bonedo_13_Pioneer_XDJ-RR.jpg", "Test unit, screen switched on"),
    ("B14", "bonedo_14_Pioneer_XDJ-RR.jpg", "Test unit, mixer and screen close up"),
    ("B15", "bonedo_15_Pioneer_XDJ-RR.jpg", "Test unit, pads and tempo slider close up"),
    ("B16", "bonedo_16_Pioneer_XDJ-RR.jpg", "Test unit, SOUND COLOR FX keys and headphone knobs"),
    ("B18", "bonedo_18_Pioneer_XDJ-RR.jpg", "Test unit, channel 2 fader and BEAT FX"),
    ("B20", "bonedo_20_Pioneer_XDJ-RR.jpg", "Test unit, MIC strip and loop keys"),
    ("B21", "bonedo_21_Pioneer_XDJ-RR.jpg", "Test unit, jog wheel from above"),
    ("B24", "bonedo_24_Pioneer_XDJ-RR.jpg", "Test unit, USB strip"),
    ("B25", "bonedo_25_Pioneer_XDJ-RR.jpg", "Test unit, EQ and COLOR knobs"),
    ("B28", "bonedo_28_Pioneer_XDJ-RR.jpg", "Test unit, screen and browse knob"),
    ("U_FR", "yimg_i-img1080x1080-179775517017757qooii36.jpg", "Used unit, front and rear on one sheet"),
    ("U_MIX", "yimg_i-img1080x1080-17977551702012pstxmy36.jpg", "Used unit, mixer and screen from above"),
    ("U_USB", "yimg_i-img1080x1080-17977551702225ib0cc636.jpg", "Used unit, right deck and USB strip"),
    ("U_EDGE", "yimg_i-img1080x1080-17977551702421fdrl3c36.jpg", "Used unit, rear edge of the screen housing"),
    ("BOTTOM", "yimg_i-img1080x1080-17977551702619jchfza36.jpg", "Used unit, the whole underside"),
    ("LABEL", "yimg_i-img1080x1080-17977551702820yk40p036.jpg", "Used unit, name label"),
    (
        "CORNER",
        "yimg_i-img1080x1080-17977551703045dsnchv36.jpg",
        "Used unit, MIC strip and a corner of the underside with the hand grip",
    ),
    ("U_MIC", "yimg_i-img1080x1080-17977551703259f8xvrd36.jpg", "Used unit, left deck and MIC strip"),
    ("U_REAR", "yimg_i-img1080x1080-17977551703456u0zefh36.jpg", "Used unit, both socket panels at the rear"),
    ("U_ALL", "yimg_i-img1080x1080-17977551703671qdvui536.jpg", "Used unit with cables and adapter"),
    ("XFSHOP", "bigcommerce_cross-fader-vr3801-1__82813.1556868555.jpg", "Spare part DCV1023, crossfader"),
    ("ADSHOP", "bigcommerce_DWR1574__46670.1568312584.jpg", "Spare part DWR1574, mains adapter"),
):
    P.source(k, f, title=t)
T, R, F = P.drawing("work/top.json", "M10"), P.drawing("work/rear.json", "M8r"), P.drawing("work/front.json", "M8f")

# ---- frame and helpers ---------------------------------------------------------------------------------------------------
Y0, TILT = 37.387, 10.0
SN, CS = math.sin(math.radians(TILT)), math.cos(math.radians(TILT))
plane = lambda y: 74.17 - (float(y) + 31.327) * 0.17633  # height of the window plane over a plan y
W, D = pub(625, "Q17"), drw(349.98, "M10", "main body, rear wall to front wall (F4281 to F4421)", 0.15)
H, FOOT = drw(52.0, "M8r", "F3, top face", 0.12), drw(2.0, "M8r", "F3, foot", 0.1)
HX, HY = float(W) / 2, float(D) / 2
m10 = lambda v, how=None, tol=0.2: drw(v, "M10", how, tol)
sv = lambda v, how=None, tol=0.15, src="SV6": drw(v, src, how or "exploded view, true isometric scale", tol)


def S(x, yd, w=None, h=None, tol=0.3, d=T):
    """the drawn shape whose middle lies at x and yd (counted as on the drawing, from the rear edge of the screen housing)"""
    L = [
        (abs(f["x"] - x) + abs(f["y"] - yd + Y0) + (abs(f["w"] - w) if w else 0) + (abs(f["h"] - h) if h else 0), i)
        for i, f in d.F.items()
        if abs(f["x"] - x) < tol
        and abs(f["y"] - yd + Y0) < tol
        and (w is None or abs(f["w"] - w) < 0.3)
        and (h is None or abs(f["h"] - h) < 0.3)
    ]
    if not L:
        raise SystemExit(f"no shape at {x}, {yd} ({w} x {h})")
    return d[min(L)[1]]


def ledge(x, yd, w):
    """foot and level on the leaning housing for a mark that the drawing shows at x, yd and that stands w above the window"""
    y = yd - Y0 - w * SN
    return (m10(x, "plan of its top"), m10(y, "plan of its top, minus the lean")), dict(
        z_base=round(plane(y), 2), tilt_deg=TILT, plane="screen_housing"
    )


def rect(cx, cy, w, d):
    return [cx - w / 2, cy - d / 2, cx + w / 2, cy + d / 2]


def rrect(w, d, r, n=5):
    """rounded rectangle as an outline, x right, y toward the player"""
    out = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        out += [
            [
                round(sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 2),
                round(sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 2),
            ]
            for i in range(n + 1)
        ]
    return out


def shift(P_, dx, dy):
    return [[round(a + dx, 2), round(b + dy, 2)] for a, b in P_]


def around(n, r, first=0):
    return [
        (r * math.sin(math.radians(first + 360 * k / n)), -r * math.cos(math.radians(first + 360 * k / n)), first + 360 * k / n)
        for k in range(n)
    ]


# ---- unit ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Pioneer DJ",
    model="XDJ-RR",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="all-in-one",
    decks=2,
    mixer_channels=2,
    year_released=pub(2018, "M10", "manual (c) 2018, launch news of September 2018"),
    status="discontinued",
    naming='Show as "in the style of a two-deck all-in-one DJ system"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m10(3.5, "F4581, F4494: all four corners in plan", 0.1),
    published=dict(
        width_mm=pub(625, "Q17"),
        depth_mm=pub(
            388.5, "Q17", "screen housing (37.39 behind the rear wall) to the headphone socket (1.10 in front of the front wall)"
        ),
        height_mm=pub(74.2, "Q17", "desk to the top of the browse knob; the 107.7 mm that some lists give is wrong"),
        weight_kg=pub(5.2, "Q17"),
    ),
    measured=dict(
        overall_height_mm=drw(74.26, "M8r", "F3 highest point: the browse knob"),
        housing_overhang_rear_mm=m10(37.39, "F7347 to F4281"),
        end_wall_lean_mm=drw(2.49, "M8r", "from the lower to the upper edge of each end wall"),
        front_bevel=dict(
            run_mm=m10(4.63, "top edge F4476 to the front wall F4421"),
            drop_mm=drw(2.89, "M8f", "top edge of the front wall to the top face"),
        ),
        screen_plane=dict(
            tilt_deg=sv(10.0, "edges of the housing in the exploded view, key pitch 9.995", 0.1, "SV10"),
            rear_edge_y=m10(-31.33),
            rear_edge_z=drw(74.17, "M8r", "F3"),
            front_edge_y=m10(94.76),
            front_edge_z=sv(51.95, src="SV10"),
        ),
    ),
    feet=dict(
        count=5,
        size_mm=[40, 20],
        centres_mm=[[57.51, 310.3], [567.49, 310.2], [57.5, 40.2], [567.49, 40.1], [312.5, 169.3]],
        note="oblong rubber feet",
    ),
    engine=dict(
        body_color="#1b1b1b",
        face_color="#191919",
        top_color="#1d1d1e",
        legend_color="#d0d0d0",
        legend_dim_color="#a9a9a9",
        top_roughness=0.42,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 231.1], finish="brushed look, hairlines run from the rear to the front", color="#232324"),
        dict(id="mixer", x=[231.91, 393.1], finish="smooth gloss black", color="#0a0a0b"),
        dict(id="deck_right", x=[393.9, 625], finish="brushed look, hairlines run from the rear to the front", color="#232324"),
    ],
    seams=[dict(x=231.51, y0=95, y1=349.98, w=0.8), dict(x=393.49, y0=95, y1=349.98, w=0.8)],
)
P.materials = [
    dict(
        part="control panel (top, walls)",
        material="ABS plastic",
        finish="walls: fine leather-like grain, matt; decks: brushed look with hairlines from rear to front; mixer: smooth gloss black",
        color="#1d1d1e",
        src="FLAT+REAR+B07",
    ),
    dict(
        part="MIC and USB plates",
        material="acrylic plate",
        finish="smooth gloss black, mirrors the room",
        color="#0b0b0c",
        src="FLAT+HERO",
    ),
    dict(part="bottom tray, rear cover", material="ABS plastic", finish="fine matt grain", color="#141414", src="BOTTOM+REAR"),
    dict(
        part="screen window",
        material="acrylic plate",
        finish="smooth gloss black print on the back, clear field over the display",
        color="#050505",
        src="HERO+B13",
    ),
    dict(part="jog plate", material="printed plate", finish="spun metal, circular hairlines", color="#8f8f92", src="B21+HERO"),
]
P.specs = dict(
    power="DC 12 V 2500 mA, mains adapter 12 V 3 A",
    weight_kg=5.2,
    display="7-inch colour LCD",
    audio_out="MASTER 1 XLR pair, MASTER 2 RCA pair, two PHONES sockets",
    audio_in="MIC combo socket, AUX RCA pair",
    usb="2 x USB A (5 V 1 A), 1 x USB B",
    jog="touch top, 131.99 mm",
    pads="4 for each deck",
    software="rekordbox dj",
)
P.io = [
    dict(panel="rear", what="MASTER 1 out, XLR male", count=2),
    dict(panel="rear", what="MASTER 2 out, RCA", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AUX in, RCA", count=2),
    dict(panel="rear", what="MIC in, XLR and 6.35 mm combo socket", count=1),
    dict(panel="rear", what="DC 12 V", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo", count=1),
    dict(panel="front", what="PHONES, 3.5 mm stereo mini", count=1),
    dict(panel="top", what="USB type A slot under a door", count=2),
]

# ---- case ----------------------------------------------------------------------------------------------------------------
X, Y = lambda x: round(float(x) - HX, 2), lambda y: round(float(y) - HY, 2)
XZ, YZ = lambda L: [[X(a), b] for a, b in L], lambda L: [[Y(a), b] for a, b in L]
BACK = [0, -1, 0]  # out of the rear wall
rear_hole = lambda x, z, dia: dict(cyl=[dia, 9], at=[X(x), Y(4.5), z], axis=BACK, cut=True)
rear_cut = lambda L: dict(pts=XZ(L), d=9, at=[0, Y(0), 0], cut=True)
rear_slab = lambda x0, x1, z0, z1: rear_cut([[x0, z0], [x1, z0], [x1, z1], [x0, z1]])


def well(x0, x1, y0, y1, z0, r=0, z1=60):
    return dict(box=[round(x1 - x0, 2), round(y1 - y0, 2), z1 - z0], r=r, at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), z0], cut=True)


SHEET, WALL = est(2.0, "thickness of the modelled sheet; the wall behind it cannot be seen", 0.8), est(
    2.6, "the bottom tray stands 3.15 mm behind the outer face, so the wall is a little thinner", 0.5
)
ENDS = [[1.91, 2.0], [0, 3.98], [2.49, 51.52], [2.99, 52.0], [622.01, 52.0], [622.51, 51.52], [625, 3.98], [623.09, 2.0]]
SIDE = [[0, 2.0], [0, 51.5], [0.5, 52.0], [345.35, 52.0], [349.98, 49.11], [349.98, 2.0]]
LOW = [
    [3.0, -2],
    [3.0, 3.98],
    [75.6, 3.98],
    [76.24, 4.32],
    [82.37, 21.23],
    [84.17, 22.99],
    [85.7, 23.65],
    [181.4, 23.65],
    [185.77, 21.85],
    [201.06, 6.52],
    [202.7, 5.85],
    [346.7, 5.85],
    [347.2, 5.5],
    [347.2, -2],
]  # lower edge of the end walls
SHEETS = dict(
    mic=(3.77, 178.5, 1.25, 94.75),
    usb=(446.5, 621.24, 1.25, 94.75),
    left=(3.0, 230.6, 95.04, 345.35),
    mixer=(232.41, 392.58, 95.04, 345.35),
    right=(394.41, 622.0, 95.04, 345.35),
)
DX = S(507.45, 241.38, 131.99).x - S(117.51, 241.38, 131.99).x  # right deck = left deck + this
JOG = S(117.51, 241.38, 142.78)
USB1 = (516.49, 94.39 - Y0)
SLOT_IN = (18.8, 17.2)
SLOTS = [(291.0, 294.0, 285.88, 336.86), (331.0, 334.0, 285.88, 336.86), (287.1, 337.4, 366.87, 369.87)] + [
    (206.01 + q, 209.01 + q, 297.95, 364.8) for q in (0, 389.94)
]
groove = lambda x: [
    dict(
        pts=XZ(
            [
                [x - 0.91, 52.3],
                [x - 0.91, 52.0],
                [x - 0.4, 51.49],
                [x - 0.4, 51.0],
                [x + 0.4, 51.0],
                [x + 0.4, 51.49],
                [x + 0.91, 52.0],
                [x + 0.91, 52.3],
            ]
        ),
        d=251.2,
        at=[0, Y(220.2), 0],
        cut=True,
    ),
    dict(
        box=[0.8, 7.2, 6],
        at=[X(x), round(Y(347.67) - math.sin(math.radians(32)), 2), round(50.56 - math.cos(math.radians(32)), 2)],
        axis=[0, math.sin(math.radians(32)), math.cos(math.radians(32))],
        cut=True,
    ),
    dict(
        xy=[
            [X(a), Y(b)]
            for a, b in (
                [x - 0.91, 351],
                [x - 0.91, 349.98],
                [x - 0.4, 349.48],
                [x - 0.4, 348.98],
                [x + 0.4, 348.98],
                [x + 0.4, 349.48],
                [x + 0.91, 349.98],
                [x + 0.91, 351],
            )
        ],
        h=48.6,
        at=[0, 0, 1],
        cut=True,
    ),
]
RCA_EAR = lambda x: [
    rear_hole(x, 19.6, 14.18),
    rear_hole(x, 33.6, 14.18),
    rear_hole(x - 6.99, 26.6, 8.48),
    rear_cut(
        [
            [x - 6.99, 22.35],
            [x - 6.67, 22.03],
            [x, 24.5],
            [x + 3.8, 25.6],
            [x + 3.8, 27.6],
            [x, 29],
            [x - 6.67, 31.17],
            [x - 6.99, 30.85],
        ]
    ),
]
shell = (
    [
        dict(pts=XZ(ENDS), d=float(D), within=[dict(pts=YZ(SIDE), d=700, turn=90), dict(box=[625, 349.98, 60], r=3.5)]),
        dict(pts=[[X(2.4), -2], [X(4.6), 44], [X(620.4), 44], [X(622.6), -2]], d=float(D) - 2 * 2.6, cut=True),
        dict(pts=YZ(LOW), d=700, turn=90, cut=True),
        well(-1, 231.51, 344, 352, -3, z1=5.5),
        well(393.49, 626, 344, 352, -3, z1=5.5),
        well(231.5, 393.5, 344, 352, -3, z1=3.49),
    ]
    + groove(231.51)
    + groove(393.49)
    + [well(a, b, c, d, 50.0) for a, b, c, d in SHEETS.values()]
    + [
        rear_cut([[177.65, -2], [179.46, 53], [445.54, 53], [447.35, -2]]),
        rear_hole(533.99, 25.6, 25.0),
        rear_hole(559.99, 25.6, 25.0),
    ]
    + [rear_hole(x, z, 7.5) for x, z in ((524.09, 15.7), (543.88, 35.49), (550.09, 15.7), (569.88, 35.5))]
    + [
        rear_cut(
            [
                [542, 23],
                [543.9, 32.5],
                [547.17, 32.22],
                [547.64, 31.74],
                [549.21, 31.94],
                [552, 28],
                [550.1, 18.7],
                [546.8, 18.98],
                [546.33, 19.46],
                [544.76, 19.26],
            ]
        ),
        rear_hole(119.51, 28.1, 27.38),
        rear_hole(109.52, 16.6, 8.18),
        rear_hole(129.51, 39.59, 8.18),
    ]
    + RCA_EAR(149.51)
    + RCA_EAR(504.49)
    + [
        rear_slab(454.99, 469.99, 11.74, 25.74),
        rear_hole(462.5, 26.74, 6.06),
        rear_hole(78.51, 19.6, 12.99),
        rear_slab(588.88, 592.08, 21.4, 28.6),
        rear_slab(70.12, 86.91, 35.3, 47.9),
    ]
    + [
        dict(cyl=[10.99, 9], at=[X(183.5), Y(345.5), 23.0], axis=[0, 1, 0], cut=True),
        dict(cyl=[7.19, 9], at=[X(213.5), Y(345.5), 23.0], axis=[0, 1, 0], cut=True),
        dict(
            inset=[[0, -0.2], [0, 0], [0.9, 0.3]],
            w=23.75,
            d=13.75,
            r=2.9,
            at=[X(353.5), Y(349.98), 23.0],
            axis=[0, -1, 0],
            cut=True,
        ),
        dict(box=[13.8, 8.3, 8], r=1.5, at=[X(353.5), Y(352), 23.0], axis=[0, -1, 0], cut=True),
    ]
    + [dict(cyl=[142.78, 20], at=[X(JOG.x + q), Y(JOG.y), 40], cut=True) for q in (0, DX)]
    + [well(USB1[0] - 9.4 + q, USB1[0] + 9.4 + q, USB1[1] - 8.6, USB1[1] + 8.6, 38) for q in (0, 43.5)]
    + [well(a, b, c - Y0, d - Y0, 38) for a, b, c, d in SLOTS]
)
P.part(
    "control_panel",
    "Control panel: top and four walls, one moulding",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    maker_part="DNK6771",
    dims=dict(
        wall=WALL,
        end_wall_lean=drw(2.49, "M8r", "F3"),
        top_edge_chamfer=drw(0.5, "M8r", "F3, both ends"),
        front_bevel_run=m10(4.63),
        front_bevel_drop=drw(2.89, "M8f", "top line of the front wall"),
        end_edge_z=sv(3.98, "lower edge of the end walls behind and in front of the grips: 3.98 rear, 5.85 front", 0.3, "SV3"),
        grip_edge_z=sv(23.65, "lower edge of the end walls over the hand grips", 0.4, "SV3"),
        front_edge_z_decks=drw(5.5, "M8f", "seam to the bottom tray"),
        front_edge_z_mixer=photo(3.49, "HERO", "the mixer part reaches lower", 0.3),
        groove_w=m10(0.8, "F4372 to F4373"),
        groove_depth=m10(1.0, "F4467 lies 1.0 behind the front wall"),
        groove_chamfer=m10(0.5),
        rear_opening_w_top=m10(266.08),
        rear_opening_w_low=photo(269.6, "REAR", "beside the rear cover", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="shell, heights from the desk: outline seen from the front and from the end, both intersected, then every opening cut",
        c="drw",
        src="M8r+M10+SV3",
        tol=0.2,
        solids=shell,
    ),
    look=dict(type="chassis"),
    material="ABS plastic",
    colour="#1b1b1b",
    finish="walls and front bevel: fine leather-like grain, matt; decks: brushed look with hairlines from the rear to the front; mixer: smooth gloss black; no seam between them, only a groove on each side of the mixer",
    detail=[
        "One single moulding: both decks, the mixer top and all four walls.",
        "The front edge is bevelled over the whole width: 4.63 mm deep and 2.89 mm high, in the grain of the walls; the brushed and the gloss faces end at that line.",
        "Two grooves, 0.8 wide and 1.0 deep with 0.5 mm chamfers, run along both sides of the mixer, down the bevel and down the front wall.",
        "The end walls lean in by 2.49 mm toward the top; their lower edge steps up over the hand grips.",
        "The front wall of the mixer reaches 2 mm lower than that of the decks.",
        "Rear openings for the sockets show the grey metal shield behind the wall.",
        "A shallow notch, 9.4 wide and 1.5 high, lies over each XLR opening.",
    ],
    refs=[
        ("M8r", "rear outline with the leaning ends"),
        ("M10", "plan"),
        ("SV8", "the bare moulding, no. 9"),
        ("HERO", "front bevel, grooves and right end"),
        ("FRONT", "front wall"),
        ("B07", "grain and gloss on a real unit"),
    ],
    build=[
        "Pull the front outline (ENDS in this script) along the depth and intersect it with the side outline.",
        "Round the four upright corners 3.5 mm.",
        "Hollow it from below, then cut the lower edge of the end walls.",
        "Cut the two grooves with their chamfers.",
        "Sink the five finish areas for the sheets (gloss plates, decks, mixer) so that they lie flush.",
        "Cut the rear and front openings.",
    ],
    unknown=["wall thickness", "ribs and posts on the inside"],
)
P.place("control_panel", "body", HX, HY, 0)


def sheet(id, name, box, finish, colour, refs, **kw):
    a, b, c, d = box
    how = kw.pop("how", "edge lines")
    P.part(
        id,
        name,
        "plate",
        dict(w=m10(b - a, how), d=m10(d - c, how), h=kw.pop("h", SHEET), corner_r=est(0.4, "small, seen on the render", 0.3)),
        look=dict(type="plate"),
        colour=colour,
        finish=finish,
        refs=refs,
        material=kw.pop("material", "ABS plastic, part of the control panel"),
        build=kw.pop(
            "build",
            ["Flat sheet, every opening cut at the place of its key, knob or slot.", "Lay it flush into the control panel."],
        ),
        **kw,
    )


sheet(
    "face_deck",
    "Brushed face of a deck",
    SHEETS["left"],
    "brushed look: fine hairlines from the rear to the front, satin",
    "#232324",
    [("M10", "edges"), ("B21", "hairlines close up"), ("FLAT", "from above")],
    detail=[
        "Not a piece of its own: the brushed area of the control panel, given as a sheet so that openings and print can be cut into it."
    ],
    maker_part="DNK6771",
)
sheet(
    "face_mixer",
    "Gloss face of the mixer",
    SHEETS["mixer"],
    "smooth gloss black",
    "#0a0a0b",
    [("M10", "edges"), ("C_MIX", "gloss"), ("FLAT", "from above")],
    detail=[
        "Not a piece of its own: the gloss area of the control panel.",
        "Printed bands of fine grey dots lie behind the group names.",
    ],
    maker_part="DNK6771",
)
gap = dict(
    gap_w=m10(0.3, "recess line to plate line, F4295 to F4600"), opening_w=m10(175.34, "recess"), opening_d=m10(94.1, "recess")
)
sheet(
    "gloss_plate_mic",
    "Gloss plate at the rear left (MIC)",
    SHEETS["mic"],
    "smooth gloss black",
    "#0b0b0c",
    [("SV8", "plate no. 2"), ("M10", "outline"), ("B20", "gloss plate on a real unit"), ("FLAT", "from above")],
    maker_part="DAH3218",
    material="acrylic plate (est)",
    detail=["Separate plate, glued into a recess of the control panel, 0.3 mm gap all round, flush."],
    h=est(1.5, "as the window plate of the screen, which the exploded view shows 1.5 thick", 0.5),
)
sheet(
    "gloss_plate_usb",
    "Gloss plate at the rear right (USB)",
    SHEETS["usb"],
    "smooth gloss black",
    "#0b0b0c",
    [("SV8", "plate no. 3"), ("M10", "outline"), ("B24", "gloss plate on a real unit"), ("JOGUSB", "close up")],
    maker_part="DAH3219",
    material="acrylic plate (est)",
    detail=["Separate plate, glued into a recess of the control panel, 0.3 mm gap all round, flush."],
    h=est(1.5, "as the window plate of the screen, which the exploded view shows 1.5 thick", 0.5),
)
for id, i, k, h in (
    ("face_deck", "deck_left.face", "left", 2.0),
    ("face_mixer", "mixer.face", "mixer", 2.0),
    ("face_deck", "deck_right.face", "right", 2.0),
    ("gloss_plate_mic", "mic.plate", "mic", 1.5),
    ("gloss_plate_usb", "usb.plate", "usb", 1.5),
):
    a, b, c, d = SHEETS[k]
    P.place(id, i, m10((a + b) / 2), m10((c + d) / 2), H - h, parent="body")

# the leaning housing: a point w above the window plane over the drawn place (x, yd)
LEAN, DOWN = [0, round(SN, 5), round(CS, 5)], [0, round(-SN, 5), round(-CS, 5)]


def on(x, yd, w=0):
    y = yd - Y0
    return [float(x), round(y + w * SN, 3), round(plane(y) + w * CS, 3)]


def abs_at(p, z0=0):
    return [X(p[0]), Y(p[1]), round(p[2] - z0, 3)]  # for solids of a piece that stands at z0 on the middle of the body


# bottom tray: heights count from its floor (2.0 above the desk)
B0 = 2.0
floor = [
    [3.3, 2.9],
    [178, 2.9],
    [178, 0.6],
    [447, 0.6],
    [447, 2.9],
    [621.7, 2.9],
    [621.7, 75.6],
    [588.3, 75.6],
    [588.3, 205.6],
    [618.1, 205.6],
    [618.1, 335.8],
    [393.5, 335.8],
    [393.5, 346.9],
    [231.5, 346.9],
    [231.5, 335.8],
    [6.9, 335.8],
    [6.9, 205.6],
    [36.7, 205.6],
    [36.7, 75.6],
    [3.3, 75.6],
]
XY = lambda L: [[X(a), Y(b)] for a, b in L]
hood = [
    [73.4, 0],
    [80.6, 20.4],
    [85.2, 23.5],
    [182.5, 23.5],
    [187.0, 21.4],
    [208.4, 0],
    [205.45, 0],
    [186.0, 19.45],
    [181.6, 21.3],
    [85.9, 21.3],
    [82.4, 19.2],
    [75.6, 0],
]
HOLES = [
    (18.47, 341.27, 3.55),
    (606.53, 341.27, 3.55),
    (15.41, 15.2, 0),
    (609.59, 15.2, 0),
    (50.95, 181.75, 0),
    (574.05, 181.75, 0),
    (231.5, 328.3, 0),
    (393.5, 328.3, 0),
    (231.5, 210.3, 0),
    (393.5, 210.3, 0),
    (231.5, 115.3, 0),
]
FLUSH = [(164.5, 18.9), (312.5, 11.9), (482.6, 18.9)]
tray = [dict(xy=XY(floor), h=2.1)]
for s in (0, 1):  # left half, then its mirror image
    m = (lambda x: 625 - x) if s else (lambda x: x)
    flip = lambda L: [[m(a), b] for a, b in (reversed(L) if s else L)]
    tray += [
        dict(xy=XY(flip([[3.3, 333.7], [231.5, 333.7], [231.5, 347.0], [3.3, 347.0]])), h=2.1, at=[0, 0, 3.55]),
        dict(xy=XY(flip([[3.3, 203.0], [9.0, 203.0], [9.0, 335.0], [3.3, 335.0]])), h=2.1, at=[0, 0, 3.55]),
        dict(xy=XY(flip([[6.9, 333.7], [231.5, 333.7], [231.5, 335.8], [6.9, 335.8]])), h=5.6),
        dict(xy=XY(flip([[6.9, 205.6], [9.0, 205.6], [9.0, 335.8], [6.9, 335.8]])), h=5.6),
        dict(pts=YZ(hood), d=35.5, turn=90, at=[X(m(21.05)), 0, 0]),
        dict(pts=YZ(hood[:6]), d=2.1, turn=90, at=[X(m(37.75)), 0, 0]),
    ]
    tray += [dict(box=[1.2, 81.1, 1.0], r=0.6, at=[X(m(x)), Y(134.25), 21.3], cut=True) for x in (10.0, 15.5, 21.0)]
tray += [dict(pts=YZ([[345.5, 0], [346.9, 0], [348.4, 1.5], [348.4, 3.6], [345.5, 3.6]]), d=161.6, turn=90, at=[0, 0, 0])]
for x, y, z in HOLES + [(a, b, 0) for a, b in FLUSH]:
    deep = 9.0 if (x, y) not in FLUSH else 3.4
    tray += [dict(cyl=[11.4, deep + 1], at=[X(x), Y(y), z]), dict(cyl=[8.8, deep], at=[X(x), Y(y), z - 0.5], cut=True)]
P.part(
    "bottom_tray",
    "Bottom tray with the two hand grips",
    "panel",
    dict(
        w=m10(618.4, "inside the end walls"),
        d=sv(347.8, "rear edge to the front edge of the mixer part", 0.8, "SV3"),
        h=sv(23.5, "floor to the top of the grip hoods", 0.8, "SV3"),
    ),
    maker_part="DNK6770",
    dims=dict(
        floor_underside_z=drw(2.0, "M8r", "F3"),
        floor_thickness=sv(2.1, "cut edge at the grips", 0.3, "SV3"),
        front_strip_underside_z=sv(5.55, "both decks, 11.9 deep", 0.3, "SV3"),
        grip_mouth_x=sv(36.7, "from the end", 0.8, "SV3"),
        grip_mouth_y=[sv(75.6, src="SV3", tol=0.6), sv(205.6, src="SV3", tol=0.6)],
        grip_roof_z=sv(23.3, src="SV3", tol=0.5),
        grip_roof_y=[sv(85.9, src="SV3", tol=0.6), sv(181.6, src="SV3", tol=0.6)],
        grip_groove_x=[photo(v, "BOTTOM+CORNER", "three grooves, from the end", 1.0) for v in (10.0, 15.5, 21.0)],
        grip_groove_w=photo(1.2, "CORNER", None, 0.4),
        grip_groove_depth=est(1.0, "seen as a dark line, depth not visible", 0.5),
        screw_hole_dia=photo(8.8, "BOTTOM", "all fourteen on the flat-laid photo", 0.5),
        screw_hole_depth=est(9.0, "too dark on the photo", 4),
        front_chamfer=sv(1.5, "mixer part, 45 degrees", 0.3, "SV3"),
    ),
    profile=dict(
        kind="solids",
        what="floor, raised strips, grip hoods; heights from the floor 2.0 above the desk",
        c="drw",
        src="SV3+BOTTOM",
        tol=0.6,
        solids=tray,
    ),
    material="ABS plastic",
    colour="#151515",
    finish="fine matt grain",
    detail=[
        "One tray, screwed into the control panel from below; 3.15 mm behind the outer face of the end walls.",
        "A hand grip at each end: open at the end wall, roof 21.3 mm above the floor, front side at 45 degrees, rear side at about 70 degrees, three long grooves in the roof for the fingers.",
        "Under both decks the front 12 mm of the tray and a 3.7 mm strip along each end in front of the grip are raised by 3.55 mm; the part under the mixer runs to the front with a 45 degree chamfer.",
        "Fourteen screw holes: eleven deep dark holes and three with flush cross heads in the rear row. No vents.",
        "Five sunk pads for the feet.",
    ],
    refs=[
        ("SV3", "no. 12, seen from above"),
        ("BOTTOM", "the whole underside of a used unit"),
        ("CORNER", "grip with its three grooves"),
        ("SV4", "part number"),
    ],
    build=[
        "Pull the floor outline up by 2.1.",
        "Add the raised strips with their risers.",
        "Add one grip hood and its inner wall, cut three grooves, mirror to the other end.",
        "Cut the fourteen screw holes.",
        "Slide it into the control panel from below.",
    ],
    unknown=["ribs on the inside", "depth of the screw holes"],
)
P.place("bottom_tray", "body.bottom", HX, HY, B0, parent="body")

# rear cover: the upright wall in the rear opening and the underside of the overhang, one piece
C0 = 4.6
cover = [
    dict(
        pts=XZ([[178.45, 0.61], [179.58, 32.97], [445.42, 32.97], [446.55, 0.61], [446.3, 0], [178.7, 0]]),
        d=4.9,
        at=[0, Y(2.45), 0],
    ),
    dict(
        xy=XY([[177.9, -0.6], [180.94, 2.4], [444.06, 2.4], [447.1, -0.6]]),
        h=60,
        at=[0, 0, -10],
        cut=True,
        within=[
            dict(pts=YZ([[-1, 2.1], [2.4, 3.02], [2.4, 30.15], [-1, 33.4]]), d=700, turn=90),
            dict(
                pts=XZ(
                    [
                        [180.9, 3.0],
                        [178.4, 0.6],
                        [179.6, 33],
                        [182.0, 33.4],
                        [443.0, 33.4],
                        [445.4, 33],
                        [446.6, 0.6],
                        [444.1, 3.0],
                    ]
                ),
                d=700,
            ),
        ],
    ),
    dict(
        inset=[[0, 0], [0, 1.0], [7.58, 3.05]],
        w=266.0,
        d=62.0,
        r=3.0,
        at=abs_at(on(312.5, -36.9 + Y0 + 31.0 * CS, -29.96 + 0.0), C0),
        axis=DOWN,
        within=[
            dict(pts=YZ([[-36.9, 39.17], [-26.1, 35.19], [2.5, 30.15], [4.9, 29.8], [4.9, 60], [-36.9, 60]]), d=700, turn=90)
        ],
    ),
]
for x in (206.9, 312.5, 418.1):
    cover.append(dict(cyl=[10.4, 1.8], at=[X(x), Y(-13.1), round(37.5 - C0 - 0.3, 2)], axis=[0, 0.17365, 0.98481], cut=True))
for x in (196.24, 273.72, 351.10, 428.66):
    cover.append(dict(cyl=[9.15, 5], at=[X(x), Y(3.1), 19.7 - C0], axis=BACK, cut=True))
P.part(
    "rear_cover",
    "Rear cover under the screen housing",
    "panel",
    dict(
        w=photo(268.1, "REAR", "frame, lower edge", 0.4),
        d=sv(41.8, "overhang and wall", 0.8, "SV3"),
        h=drw(39.17, "M8r", "z 4.60 to 43.77", 0.3),
    ),
    maker_part="DNK6773",
    dims=dict(
        wall_y=est(2.4, "as deep as its bevels are wide (2.4 to 2.5)", 0.5),
        wall_z=[photo(7.62, "REAR", None, 0.2), photo(34.75, "REAR", None, 0.2)],
        bevel_w=photo(2.45, "REAR", "all four sides of the wall", 0.2),
        underside_bevel=[sv(v, "at the two ends, at the rear edge", 0.5, "SV3") for v in (7.58, 10.8)],
        underside_drop=sv(3.0, "flat part under the edge of the housing walls", 0.3, "SV3"),
        underside_tilt_deg=sv(10, src="SV3", tol=0.5),
        underside_well_dia=sv(10.4, "three sunk places for the screws", 0.3, "SV3"),
        wall_well_dia=photo(9.15, "REAR", "four shallow round places for the screws", 0.2),
        wall_well_depth=est(0.7, "shadow line on the render", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="wall and underside, heights from the lower edge 4.60 above the desk",
        c="drw",
        src="REAR+SV3",
        tol=0.5,
        solids=cover,
    ),
    material="ABS plastic",
    colour="#121212",
    finish="fine matt grain",
    detail=[
        "Closes the rear opening of the control panel and the underside of the screen housing.",
        "The wall lies 2.4 mm behind a bevelled frame.",
        "The underside leans like the screen, its flat part stands 3 mm lower than the lower edge of the housing.",
        "Four black pan head screws hold the wall, three the underside; each stands in a shallow round sunk place.",
    ],
    refs=[
        ("REAR", "wall, frame and four screws"),
        ("SV3", "no. 13"),
        ("B08", "on a real unit"),
        ("BOTTOM", "underside of the overhang with its three screws"),
        ("SV4", "part number"),
    ],
    build=[
        "Pull the frame outline 4.9 deep and sink the wall 2.4 with bevelled sides.",
        "Add the leaning underside as a flat pyramid stump.",
        "Sink the seven screw places.",
    ],
    unknown=["how it hooks into the control panel"],
)
P.place("rear_cover", "body.rear_cover", HX, HY, C0, parent="body")


# ==== the leaning screen housing ==========================================================================================
def at(x, y, how="middle of the opening, plan", tol=0.1):
    return (m10(x, how, tol), m10(y, how, tol))


# Everything here stands on the plane 'screen': x to the right, y down the face, height square to the face; height 0 = surface of the window.
P.plane(
    "screen",
    (
        m10(181.76, "edge of the window"),
        m10(-30.06, "edge of the window"),
        drw(73.85, "M8r", "F3: rim at 74.17, window 0.1 lower", 0.15),
    ),
    sv(10.0, "edges of the housing, key pitch 9.995", 0.1, "SV10"),
    (m10(261.48, "x 181.76 to 443.24"), m10(126.74, "y -30.06 to 94.76, along the slope")),
    "M10",
    "the leaning window plate of the screen housing",
)
CX, CV = 312.5, 63.37  # middle of the window: x, and down the face
lx, lv = lambda x: round(float(x) - CX, 2), lambda y: round(
    (float(y) + 30.06) / CS - CV, 2
)  # a place in plan as a place on the window, from its middle
loc = lambda L, cx=CX, cy=None: [[round(x - cx, 2), round((y - cy) / CS, 2) if cy is not None else lv(y)] for x, y in L]
face = lambda v, how=None, tol=0.15: drw(v, "M10", how or "plan, along the slope", tol)


def solids(*q, src, tol=0.2, c="drw", **kw):
    return dict(kind="solids", solids=[s for s in q if s], c=c, src=src, tol=tol, **kw)


def rr(x, y, w, d, r):
    return shift(rrect(w, d, r), x, y)


def circle(x, y, dia, n=48):
    return [
        [round(x + dia / 2 * math.cos(2 * math.pi * i / n), 2), round(y + dia / 2 * math.sin(2 * math.pi * i / n), 2)]
        for i in range(n)
    ]


INK, WHT, GRYP = "#0b0b0c", "#d6d6d6", "#a9a9ab"  # black field on a key, white print, grey print
YG, AMBER, BLUE, RED, CYAN = "#c6dc12", "#ffa51f", "#1f6fff", "#ff1f1f", "#23c4e8"  # lit colours as the renders show them

END = [
    [-65.37, -30.9],
    [-64.67, 0.1],
    [63.4, 0.1],
    [63.56, -0.82],
    [-28.81, -17.11],
    [-26.38, -30.9],
]  # seen from the end: rear wall, rim, front edge, underside, where it goes through the top face
P.part(
    "screen_housing",
    "Screen housing",
    "panel",
    dict(
        w=m10(264.01, "x 180.50 to 444.51, upper outer edge"),
        d=face(128.07, "rear edge to the front edge, along the slope"),
        h=sv(31.0, "rear wall, square to the window", 0.3, "SV10"),
    ),
    maker_part="DNK6772",
    dims=dict(
        lower_w=drw(266.1, "M8r", "lower edge, x 179.44 to 445.56"),
        rear_wall_h=drw(30.4, "M8r", "z 43.77 to 74.17"),
        corner_r=m10(3.5, "rear corners"),
        rim_w=m10(1.27, "rim round the window"),
        rim_drop_at_the_sides=drw(0.27, "M8r", "rim falls outward", 0.08),
        rim_above_window=drw(0.1, "M8r", None, 0.08),
        window_recess_depth=sv(1.5, "thickness of the window", 0.2, "SV10"),
        side_wall_lean_deg=drw(2.0, "M8r", "1.02 in 29.4"),
        deep_recess=est(8.0, "room for display and key boards under the window; not seen", 4),
    ),
    profile=solids(
        dict(
            side=END,
            w=280,
            within=[
                dict(
                    pts=[[-133.05, -30.9], [-132.0, -0.17], [-130.74, 0.1], [130.74, 0.1], [132.0, -0.17], [133.05, -30.9]], d=400
                ),
                dict(box=[266.4, 135.4, 40], r=3.5, at=[0, 2.3, -35]),
            ],
        ),
        dict(inset=[[0, -1.5], [0, 2]], w=261.6, d=126.86, r=2.3, at=[0, 0, 0], cut=True),
        dict(box=[256, 115, 8], r=2, at=[0, -4.5, -9.5], cut=True),
        src="M8r+M10+SV10",
        base="height 0 = surface of the window, square to the slope",
    ),
    look=dict(type="chassis"),
    material="ABS plastic",
    colour="#141415",
    finish="fine matt grain on the walls, satin rim",
    refs=[
        ("M8r", "rear outline of the housing"),
        ("SV10", "the bare housing, true isometric"),
        ("M10", "plan"),
        ("REAR", "rear wall"),
        ("U_EDGE", "rear edge on a used unit"),
        ("HERO", "side wall and rim"),
    ],
    detail=[
        "Its top leans 10 degrees toward the player and runs out level with the top face at y 94.8.",
        "A 1.27 mm wide rim stands 0.1 mm above the window on three sides.",
        "The rear wall hangs 37.4 mm behind the main rear wall and leans in by 6 mm toward the top.",
    ],
    build=[
        "Pull the end outline (rear wall, rim, underside) along the width.",
        "Cut the side walls 2 degrees leaning and round the rear corners 3.5 mm.",
        "Sink the window 1.5 mm; below it leave a dark hollow for display and keys.",
        "Lean the whole piece 10 degrees.",
    ],
    unknown=["inside of the housing", "wall thickness"],
)
P.place("screen_housing", "screen.housing", CX, 32.35, 0, on="screen", parent="body")

# places: middle of each opening in plan
SEL = (417.08, 35.67)
KEYS = [
    ("browse", 259.1, "BROWSE", "Browse"),
    ("tag_list", 294.64, "TAG LIST", "Tag list"),
    ("info", 330.24, "INFO", "Info"),
    ("menu", 365.86, "MENU", "Menu"),
]
SOURCES = [
    ("rekordbox", -8.14, None, "Source: software"),
    ("midi", 7.79, "MIDI", "MIDI mode"),
    ("usb1", 23.36, "USB 1", "Source: USB 1"),
    ("usb2", 39.34, "USB 2", "Source: USB 2"),
]
arc_pts = lambda r, a0, a1, n: [
    [
        round(SEL[0] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(SEL[1] - r * CS * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
FRAME_TOP = [
    [401.90, 23.6],
    [401.90, 6.35],
    [402.35, 5.0],
    [403.59, 4.02],
    [408.23, 3.19],
    [412.65, 2.74],
    [417.10, 2.59],
    [421.53, 2.74],
    [425.95, 3.19],
    [430.59, 4.02],
    [431.83, 5.0],
    [432.29, 6.35],
    [432.29, 23.6],
]
CUTOUT = FRAME_TOP + arc_pts(19.3, 51.9, 308.1, 60)[1:-1]  # opening for the dish and the two keys above it
HOLES_W = (
    [rr(lx(x), lv(-15.73), 29.7, 8.2, 1.4) for _, x, _, _ in KEYS]
    + [rr(lx(417.09), lv(-15.73), 21.7, 8.2, 1.4)]
    + [rr(lx(207.86), lv(y), 21.09, 9.25, 1.3) for _, y, _, _ in SOURCES]
    + [rr(lx(x), lv(78.02), 15.3, 9.04, 0.9) for x in (405.59, 428.59)]
    + [circle(lx(207.91), lv(y), 8.2) for y in (60.29, 78.02)]
    + [loc(CUTOUT)]
)
DISP = [lx(234.77), lv(-0.57), lx(390.16), lv(86.53)]
HOLES_W.append(rr((DISP[0] + DISP[2]) / 2, (DISP[1] + DISP[3]) / 2, 155.39, 88.44, 0.2))
W_OUT = [
    [lx(181.76), CV],
    [lx(181.76), round(2.25 - CV, 2)],
    [round(0.66 - 130.74, 2), round(0.66 - CV, 2)],
    [round(2.25 - 130.74, 2), -CV],
    [round(130.74 - 2.25, 2), -CV],
    [round(130.74 - 0.66, 2), round(0.66 - CV, 2)],
    [130.74, round(2.25 - CV, 2)],
    [130.74, CV],
]
P.part(
    "screen_window",
    "Window plate over the whole screen housing",
    "panel",
    dict(w=m10(261.48, "x 181.76 to 443.24"), d=face(126.74, "y -30.06 to 94.76"), h=sv(1.5, "edge of the plate", 0.2, "SV10")),
    maker_part="DAH3217",
    dims=dict(
        corner_r=m10(2.25, "rear corners"),
        clear_field_w=m10(155.39, "F10612"),
        clear_field_d=face(88.44, "F10612 to F10618"),
        frame_line=m10(0.8, "second line round the clear field, F10611"),
    ),
    profile=dict(
        kind="xy", xy=W_OUT, holes=HOLES_W, c="drw", src="M10+SV10", tol=0.2, base="floor of its recess, 1.5 under the surface"
    ),
    look=dict(type="plate"),
    material="acrylic plate, black print on its back",
    colour="#050506",
    finish="smooth mirror gloss",
    refs=[
        ("SV10", "the bare plate, no. 6"),
        ("M10", "outline and every opening"),
        ("B28", "on a real unit"),
        ("HERO", "reflections"),
        ("U_MIX", "on a used unit"),
    ],
    detail=[
        "One plate from edge to edge; keys, dish and display show through 17 openings and one clear field.",
        "The field over the display is not cut: it is the unprinted part of the plate, given here as a pane of its own (screen_pane).",
        "White print lies on the back or front of the plate; it looks level with the surface.",
    ],
    build=[
        "Cut the outline with every opening.",
        "Lay it 0.1 mm under the rim of the housing.",
        "Fill the display opening with the clear pane.",
    ],
    unknown=["whether the white print is on the front or the back"],
)
P.place("screen_window", "screen.window", CX, 32.35, -1.5, on="screen", parent="screen.housing")
P.part(
    "screen_pane",
    "Clear field of the window over the display",
    "lens",
    dict(w=m10(155.39, "F10612"), d=face(88.44, "F10612 to F10618"), h=sv(1.5, "as the plate", 0.2, "SV10")),
    profile=solids(dict(box=[155.39, 88.44, 1.5], alpha=0.12), src="M10"),
    look=dict(type="lens"),
    material="the same acrylic plate, unprinted",
    colour="#0a0b0d",
    finish="clear, mirror gloss",
    maker_part="DAH3217",
    refs=[("M10", "inner line"), ("B28", "dark margin between the picture and the print"), ("HERO", "lit")],
    detail=["Not a piece of its own."],
    build=["Clear pane, level with the window."],
)
P.place("screen_pane", "screen.pane", CX - 0.035, 42.98, -1.5, on="screen", parent="screen.window")
P.part(
    "display",
    "Colour display, 7 inch",
    "display",
    dict(
        w=est(
            154.1,
            "usual picture of a 7 inch panel, 800 x 480 or 1024 x 600; the real unit shows a dark margin of about 0.6 at the sides and 1.2 above and below",
            0.8,
        ),
        d=est(85.9, "usual picture of a 7 inch panel", 0.8),
        h=est(3.0, "hidden", 1.5),
    ),
    maker_part="CWX4352",
    look=dict(type="display", style="lcd", accent="#3f6fd0"),
    material="TFT LCD with LED backlight",
    colour="#0c0d10",
    finish="black behind the gloss window when off",
    light=dict(colour="own picture", where="whole face"),
    refs=[
        ("SV10", "TFT LCD, no. 2"),
        ("Q17", "7-inch"),
        ("B28", "track list and two deck fields on a real unit"),
        ("B13", "lit"),
        ("M16", "what the screen shows"),
    ],
    detail=[
        "Track list, upper 60 %: blue title bar, rows of cover, note sign and title in white on dark grey and black stripes, the chosen row white with dark letters, the playing one green.",
        "Lower 40 %: one field for each deck: blue title line, DECK 1 or 2, TRACK, REMAIN time in large white figures, TEMPO in percent, BPM in a white frame, blue wave form of the whole track on black.",
        "Dark margin of 0.5 to 1.5 mm between the lit picture and the edge of the clear field.",
    ],
    build=[
        "Emissive plane 1.7 mm under the surface of the window.",
        "Draw an own picture in this layout; do not copy the maker's screens.",
    ],
    unknown=["size of the lit picture to 0.1 mm"],
)
P.put(
    "display",
    "screen.display",
    (m10(312.47, "middle of the clear field"), m10(42.98, "middle of the clear field")),
    "screen",
    "Colour display",
    on="screen",
    h_seat=-4.7,
    manual_ref="LCD unit",
)

HB = [[0, -4], [0, 1.0], [0.5, 1.5]]  # housing key: straight to 1.0, bevel to 1.5


def slab(w, d, r, colour, glow=0, prof=HB, **k):
    return dict(dict(inset=prof, w=w, d=d, r=r, colour=colour), **(dict(glow=glow) if glow else {}), **k)


def tile(w, d, h, colour=INK, r=0.3, **k):
    return dict(box=[w, d, 0.04], r=r, at=[0, 0, h - 0.01], colour=colour, **k)


TACT = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))
hk = lambda how, tol=0.1: sv(1.5, how, tol, "SV10")


def housing_key(id, name, number, w, d, field, colour, off, letters, refs, detail=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=m10(w, "body"), d=face(d, "body"), h=hk("top above the window"), corner_r=m10(1.0, "corner of the body", 0.2)),
        dims=dict(
            top_w=m10(w - 1),
            top_d=face(d - 1),
            top_bevel=sv(0.5, "body edge at 1.0, top at 1.5", 0.1, "SV10"),
            printed_field_w=m10(field[0]),
            printed_field_d=face(field[1]),
            **kw.pop("dims", {}),
        ),
        look=dict(type="button", style="framed", light=letters),
        profile=solids(
            slab(w, d, 1.0, colour, glow=0.45), tile(*field, 1.5), src="M10+SV10", base="height 0 = surface of the window"
        ),
        material="see-through plastic with a black printed top",
        colour=f"{colour} lit, {off} off",
        finish="frosted sides, smooth black print",
        light=dict(colour=colour, where="sides and bevel glow; the letters shine through the black top", letters=letters),
        motion=TACT,
        maker_part=number,
        refs=refs,
        detail=["Off: the sides look " + off + " like frosted plastic, the letters grey."] + list(detail),
        build=[
            "Rounded box, 0.5 mm bevel round the top.",
            "Black printed field on the top, a little inside the bevel.",
            "Letters are left open in the print.",
        ],
        **kw,
    )


KR = [("M10", "plan: opening, body, top edge, printed field"), ("SV10", "height"), ("B28", "lit and unlit on a real unit")]
housing_key(
    "key_browse",
    "Key of the BROWSE row",
    "DAC3292",
    28.5,
    7.0,
    (26.93, 5.51),
    YG,
    "grey #6e6f6a",
    "#e4f03a",
    KR + [("C_SCREEN", "from above")],
    ["BROWSE is lit after switching on; the other three stay grey until they are pressed."],
)
housing_key(
    "key_source",
    "Source key (software, MIDI, USB 1, USB 2)",
    "DAC3293",
    19.95,
    8.06,
    (18.34, 6.41),
    YG,
    "grey #6e6f6a",
    "#e4f03a",
    KR + [("FLAT", "from above: white, orange and green")],
    ["Lit colours: software source white, MIDI orange, USB 1 and USB 2 yellow-green."],
)
housing_key(
    "key_load",
    "LOAD key 1 or 2",
    "DAC3290",
    14.0,
    7.77,
    (12.41, 6.16),
    "#f1f1f1",
    "white, milky",
    "#ffffff",
    KR + [("HERO", "at an angle")],
    ["The milky white body stays bright even when it is not lit."],
)
P.part(
    "key_deck12",
    "DECK1/2 key",
    "button",
    dict(w=m10(20.0, "body"), d=face(7.0, "body"), h=hk("top above the window"), corner_r=m10(1.0, "corner of the body", 0.2)),
    dims=dict(top_w=m10(19.0), top_d=face(6.0), top_bevel=sv(0.5, "body edge at 1.0", 0.1, "SV10")),
    look=dict(type="button", style="rubber"),
    profile=solids(slab(20.0, 7.0, 1.0, "#101012"), src="M10+SV10", base="height 0 = surface of the window"),
    material="ABS plastic",
    colour="#101012",
    finish="satin black, white print",
    motion=TACT,
    maker_part="DAC3412",
    refs=KR,
    detail=["Not lit; white letters printed on the top."],
    build=["Rounded box, 0.5 mm bevel.", "White letters."],
)


def small_round(id, name, lens, refs):
    rz = [[0, -4], [3.6, -4], [3.6, -0.3], [3.5, 0.0], [3.16, 0.45], [2.2, 0.75], [1.3, 0.88], [0, 0.9]]
    P.part(
        id,
        name,
        "button",
        dict(dia=est(7.2, "opening 8.20 less a gap of 0.5 all round", 0.3), h=sv(0.9, "summit above the window", 0.15, "SV10")),
        dims=dict(
            opening=m10(8.2, "F7377, F7378"),
            edge_dia=m10(6.33, "F7619: edge between side and dome"),
            edge_h=sv(0.45, None, 0.1, "SV10"),
            **(dict(lens_dia=m10(2.6, "F7616")) if lens else {}),
        ),
        look=dict(type="button", style="rubber", shape="round"),
        profile=solids(
            dict(rz=rz),
            dict(cyl=[2.6, 0.5], at=[0, 0, 0.47], colour="#8f8f90") if lens else None,
            src="SV10+M10",
            rz=rz,
            base="height 0 = surface of the window",
        ),
        material="ABS plastic",
        colour="#0d0d0f",
        finish="satin black dome",
        motion=TACT,
        maker_part="DAC3291",
        refs=refs,
        detail=["Shallow dome in a round opening."]
        + (["Grey lens in the middle; lit red while QUANTIZE is on."] if lens else ["Not lit."]),
        light=dict(colour=RED, where="lens") if lens else None,
        build=["Turn the outline."] + (["Set the lens flush into the summit."] if lens else []),
    )


small_round(
    "key_time_mode",
    "TIME MODE / AUTO CUE key",
    False,
    [("M10", "circles F7377, F7619"), ("SV10", "dome"), ("B28", "on a real unit")],
)
small_round(
    "key_quantize",
    "QUANTIZE key",
    True,
    [("M10", "circles F7378, F7615, F7616"), ("SV10", "dome with a lens"), ("B28", "on a real unit")],
)

for i, x, t, n in KEYS:
    P.put(
        "key_browse",
        f"screen.{i}_key",
        at(x, -15.73),
        "screen",
        n,
        on="screen",
        cap_text=t,
        light=YG if i == "browse" else None,
        **({"label": "SEARCH"} if i == "browse" else {"label": "UTILITY"} if i == "menu" else {}),
        manual_ref=f"browse section, {t}",
    )
P.put(
    "key_deck12",
    "screen.deck_layer",
    at(417.09, -15.73),
    "screen",
    "Deck 1 or 2 for one-deck software control",
    on="screen",
    cap_text="DECK1/2",
    manual_ref="DECK1/2",
)
for i, y, t, n in SOURCES:
    P.put(
        "key_source",
        f"screen.{i}",
        at(207.86, y),
        "screen",
        n,
        on="screen",
        cap_text=t,
        light={"rekordbox": "#f4f4f4", "midi": "#ff8a1e"}.get(i, YG),
        manual_ref="source keys",
    )
for i, x in ((1, 405.59), (2, 428.59)):
    P.put(
        "key_load",
        f"screen.load_{i}",
        at(x, 78.02),
        "screen",
        f"Load to deck {i}",
        on="screen",
        cap_text=str(i),
        group_label="LOAD",
        light="#f4f4f4",
        manual_ref="LOAD 1, 2",
    )
P.put(
    "key_time_mode",
    "screen.time_mode",
    at(207.91, 60.29),
    "screen",
    "Time mode, auto cue when held",
    on="screen",
    label="TIME MODE",
    sublabel="AUTO CUE",
    manual_ref="TIME MODE/AUTO CUE",
)
P.put(
    "key_quantize",
    "screen.quantize",
    at(207.91, 78.02),
    "screen",
    "Quantize",
    on="screen",
    label="QUANTIZE",
    manual_ref="QUANTIZE",
)

# dish, frame and the two keys round the browse knob
OV = lambda L: [[round(x - SEL[0], 2), round((y - SEL[1]) / CS, 2)] for x, y in L]  # from the middle of the knob, along the face
BACKKEY = [
    [403.49, 20.71],
    [403.49, 6.35],
    [404.29, 5.39],
    [406.15, 5.03],
    [409.91, 4.49],
    [412.74, 4.23],
    [415.58, 4.10],
    [416.10, 4.59],
    [416.10, 15.96],
    [415.63, 16.45],
    [412.55, 16.93],
    [409.60, 17.87],
    [406.84, 19.27],
    [404.32, 21.09],
    [403.51, 20.85],
]
CREASE = [[403.49, 13.06], [406.60, 11.54], [409.58, 10.49], [412.68, 9.79], [416.10, 9.44]]
WINDOW_L = [
    [402.99, 22.6],
    [402.99, 6.1],
    [403.9, 4.95],
    [406.1, 4.55],
    [409.9, 4.0],
    [412.74, 3.73],
    [416.1, 3.6],
    [416.6, 4.1],
    [416.6, 16.2],
] + [
    [round(SEL[0] - 19.0 * math.sin(math.radians(a)), 2), round(SEL[1] - 19.0 * CS * math.cos(math.radians(a)), 2)]
    for a in (3, 12, 22, 32, 40)
]
flipx = lambda L: [[round(2 * 417.09 - x, 2), y] for x, y in reversed(L)]
P.part(
    "browse_dish",
    "Dish round the browse knob with the frame of the two keys",
    "ring",
    dict(
        w=m10(38.0, "ring", 0.3),
        d=face(52.6, "rear edge of the frame to the front of the ring", 0.4),
        h=est(4.5, "depth of the frame, hidden", 1.5),
    ),
    dims=dict(
        ring_dia=sv(38.0, "outer edge", 0.3, "SV10"),
        bright_edge_dia=sv(36.92, "top of the edge, 0.5 above the window", 0.3, "SV10"),
        inner_edge_dia=m10(22.78, "F7330"),
        knob_hole_dia=m10(20.67, "F7328"),
        hole_edge_h=sv(-0.7, "the dish falls to the knob", 0.3, "SV10"),
        rib_w=m10(1.0, "between the two keys, x 416.6 to 417.59"),
        rib_len=m10(13.7, "y 3.23 to 16.97"),
        frame_w=m10(1.1, "outer line to inner line"),
        cutout_dia=sv(38.6, "opening in the window", 0.3, "SV10"),
    ),
    profile=solids(
        dict(
            xy=OV([[x + (0.15 if x < SEL[0] else -0.15), y + 0.15] for x, y in FRAME_TOP]),
            holes=[OV(WINDOW_L), OV(flipx(WINDOW_L))],
            h=4.0,
            at=[0, 0, -4.0],
            colour="#0c0c0e",
        ),
        dict(cyl=[38.0, 6], at=[0, 0, -4.8], cut=True),
        dict(xy=OV(FRAME_TOP), h=0.6, at=[0, 0, -4.5], colour="#060607", within=dict(box=[60, 30, 8], at=[0, -26, -5])),
        dict(
            rz=[
                [10.33, -4.5],
                [19.0, -4.5],
                [19.0, 0.15],
                [18.75, 0.42],
                [18.46, 0.5],
                [11.39, -0.55],
                [10.9, -0.6],
                [10.33, -0.7],
                [10.33, -4.5],
            ],
            colour="#1a1a1c",
            metal=True,
        ),
        dict(
            rz=[[18.42, 0.3], [18.95, 0.1], [18.98, 0.2], [18.75, 0.46], [18.46, 0.53], [18.42, 0.3]],
            colour="#b9babc",
            metal=True,
        ),
        src="SV10+M10+HERO",
        tol=0.4,
        base="height 0 = surface of the window",
    ),
    material="ABS plastic, the dish with a spun metal look (est)",
    colour="#1a1a1c",
    finish="spun gloss black dish with a bright thin outer edge, satin black key frame",
    refs=[
        ("M10", "circles F7328, F7330 and the frame"),
        ("SV10", "dish and frame, true isometric"),
        ("FLAT", "bright edge and spun shine"),
        ("HERO", "at an angle"),
        ("B28", "on a real unit"),
    ],
    detail=[
        "The dish falls from its bright outer edge toward the knob.",
        "Shine: four light and dark fans like spun metal.",
        "The two keys behind it share one frame with a rib between them.",
    ],
    build=[
        "Turn the dish.",
        "Add the frame with its two windows and the rib.",
        "Bright metal line 0.5 mm wide on the outer edge.",
    ],
    unknown=["whether dish and frame are one piece"],
    maker_part=None,
)


def fan_key(id, name, flip, number, refs, mark):
    O = flipx(BACKKEY) if flip else BACKKEY
    C_ = flipx(CREASE) if flip else CREASE
    mid = SEL[0] + (7.29 if flip else -7.29), 12.3
    Lc = lambda L: [[round(x - mid[0], 2), round((y - mid[1]) / CS, 2)] for x, y in L]
    front = [q for q in O if q[1] > 12.0]
    lower = (
        (C_ + [q for q in (sorted(front, key=lambda q: -q[0]))])
        if not flip
        else (C_ + [q for q in sorted(front, key=lambda q: q[0], reverse=True)])
    )
    P.part(
        id,
        name,
        "button",
        dict(
            w=m10(12.61, "outline"),
            d=face(17.25, "outline"),
            h=est(0.9, "the crease stands a little above the window, read off light and shade", 0.5),
        ),
        dims=dict(crease_y=[m10(9.44, "at the rib"), m10(13.06, "at the outer side")]),
        look=dict(type="button", style="rubber"),
        profile=solids(
            dict(xy=Lc(O), h=4.9, at=[0, 0, -4.0], colour="#55565a", round=0.25),
            dict(
                rz=[[11.5, 0.35], [19.6, 0.0], [26.6, 1.0], [26.6, 5], [11.5, 5], [11.5, 0.35]],
                at=[round(SEL[0] - mid[0], 2), round((SEL[1] - mid[1]) / CS, 2), 0],
                cut=True,
            ),
            (
                dict(
                    box=[9.54, 1.03, 0.3], r=0.4, at=[*Lc([[mid[0] + (0.0 if not flip else 0), 7.7]])[0], 0.75], colour="#77787c"
                )
                if mark
                else None
            ),
            src="M10+FLAT",
            tol=0.4,
            base="height 0 = surface of the window",
        ),
        material="smoky see-through plastic",
        colour="#3a3b3e",
        finish="fine matt, dark grey, a little see-through; the rear facet looks lighter than the front one",
        motion=TACT,
        maker_part=number,
        refs=refs,
        detail=[
            "Two facets meet in a crease that runs round the knob at 26.6 mm from its middle; behind the crease the key is flat, in front of it the face falls toward the dish."
        ]
        + (["A raised bar 9.5 x 1.0 mm on the rear facet, to be felt with the finger."] if mark else []),
        build=["Cut the outline.", "Cut the front facet with a flat cone round the middle of the knob."]
        + (["Add the raised bar."] if mark else []),
        unknown=["heights of the facets"],
    )
    return mid


mB = fan_key(
    "key_back",
    "BACK key",
    False,
    "DAC3113",
    [
        ("M10", "outline, crease and raised bar"),
        ("FLAT", "light and dark facet"),
        ("B28", "on a real unit"),
        ("SV11", "part number"),
    ],
    True,
)
mT = fan_key(
    "key_tag_track",
    "TAG TRACK / REMOVE key",
    True,
    "DAC3118",
    [("M10", "outline and crease"), ("FLAT", "light and dark facet"), ("B28", "on a real unit"), ("SV11", "part number")],
    False,
)
P.place("browse_dish", "screen.browse_dish", *SEL, 0, on="screen", parent="screen.window")
P.put("key_back", "screen.back", at(*mB), "screen", "Back", on="screen", label="BACK", manual_ref="BACK")
P.put(
    "key_tag_track",
    "screen.tag_track",
    at(*mT),
    "screen",
    "Tag track, remove",
    on="screen",
    label="TAG TRACK",
    sublabel="/ REMOVE",
    manual_ref="TAG TRACK/REMOVE",
)

# ==== knobs ===============================================================================================================
# The same maker's part numbers stand in the parts list of the DDJ-RR; its rear drawing shows them larger. The isometric view of this unit gives the same outlines within 0.1.
P.source(
    "R12",
    url="https://downloads.support.alphatheta.com/manuals/dj-controllers/DDJ-RR/DDJ-RR_DRI1367B_manual.pdf",
    page=12,
    title="DDJ-RR operating instructions p.12: rear view drawing with the same knobs and caps",
    tag="drw",
    tol=0.15,
)
r12 = lambda v, how=None, tol=0.15: drw(v, "R12", how or "side outline of the same part number, checked on SV6", tol)
KTOP, PTR = "#5b5b5c", "#f2f2f2"


def flutes(angles, r_low, z_low, r_high, z_high, rho):
    """round grooves in a turned body: the bottom of a groove runs from radius r_low at height z_low to r_high at z_high; rho = radius of the round cutter"""
    lean, out = math.atan2(r_low - r_high, z_high - z_low), []
    for a in angles:
        s, c, r = math.sin(math.radians(a)), math.cos(math.radians(a)), r_low + rho
        out.append(
            dict(
                cyl=[2 * rho, round((z_high - z_low) / math.cos(lean) + 3, 3)],
                at=[round(r * s, 3), round(-r * c, 3), z_low],
                axis=[round(-math.sin(lean) * s, 5), round(math.sin(lean) * c, 5), round(math.cos(lean), 5)],
                cut=True,
            )
        )
    return out


def bar(past, foot, z_foot, edge, top, h, w):
    """white pointer: a rib over the flat top and down the rear side"""
    return dict(
        pts=[
            [past, top - 0.6],
            [past, round(h - 0.12, 3)],
            [round(past - 0.15, 3), h],
            [round(-edge - 0.15, 3), h],
            [round(-edge - 0.62, 3), round(h - 0.35, 3)],
            [-foot, z_foot],
            [round(-foot + 1.0, 3), z_foot],
            [round(-edge + 0.4, 3), top - 0.6],
        ],
        d=w,
        turn=90,
        colour=PTR,
    )


K12, K11, K15 = [30 * i for i in range(12)], [30 * i for i in range(1, 12)], [15 + 30 * i for i in range(12)]


def knob(
    id,
    name,
    number,
    skirt,
    foot,
    body,
    top,
    h,
    groove,
    notch,
    rho,
    line,
    refs,
    angles=K11,
    neck=3.0,
    colour="#1b1b1d",
    cap=KTOP,
    src="R12",
    how=r12,
    **kw,
):
    """skirt and foot: [radius, height] up to where the grooves begin; body: radius of the ridges above that; top = [radius, height] of the flat top"""
    rz = [[0, -1.0], [neck, -1.0], [neck, skirt[0][1]]] + skirt + foot + body + [top, [0, top[1]]]
    q = (
        [dict(rz=rz)]
        + flutes(angles, *groove, rho)
        + (flutes(angles, notch + 0.12, top[1] - 0.75, notch, top[1], rho) if notch else [])
    )
    q += [dict(cyl=[round(2 * min(top[0], notch or top[0]) - 0.02, 2), 0.03], at=[0, 0, top[1]], colour=cap)] + (
        [bar(line[0], line[1], line[2], top[0], top[1], float(h), line[3])] if line else []
    )
    big = max(p[0] for p in skirt + foot)
    dims = dict(
        skirt_dia=how(round(2 * skirt[0][0], 2), "skirt"),
        skirt_bottom_h=how(skirt[0][1], "gap under the skirt"),
        skirt_top_h=how(skirt[-1][1], "top of the rim"),
        body_dia_low=how(round(2 * foot[-1][0], 2), "foot of the grooves"),
        top_dia=how(round(2 * top[0], 2), "ridges of the flat top", 0.25),
        top_h=how(top[1], "flat top"),
        shaft_dia=how(2 * neck, "neck under the skirt", 0.3),
        flute_count=m10(
            len(angles), "counted; the pointer takes the place of the twelfth" if len(angles) == 11 else "counted", 0
        ),
        flute_cutter_r=how(rho, "arc of the scalloped top edge", 0.3),
        flute_foot_h=how(groove[1], "round end of the grooves", 0.4),
        pointer_line_w=m10(line[3], "white rib", 0.1),
        pointer_line_past_centre=m10(line[0], "round end", 0.2),
        pointer_rise=how(round(float(h) - top[1], 2), "rib above the flat top"),
        pointer_foot_h=how(line[2], "lower end above the skirt", 0.3),
        hole_dia=est(7.0, "hidden under the skirt", 1),
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=how(round(2 * big, 2), "widest part"), h=h),
        dims=dims,
        look=dict(type="knob", style="fluted knob_pointer", cap_color=colour),
        profile=solids(*q, src=f"{src}+M10+SV6", rz=rz),
        material="ABS plastic (est)",
        colour=colour,
        finish=kw.pop("finish", "matt black, flat top a little lighter, pointer white"),
        motion=dict(kind="rotate", axis="z", range_deg=300),
        maker_part=number,
        refs=refs,
        build=kw.pop(
            "build",
            [
                "Turn the outline.",
                "Cut the wide round grooves with leaning cylinders; they end round above the skirt and notch the edge of the flat top.",
                "White rib from just past the centre over the edge and down the side to the skirt.",
            ],
        ),
        **kw,
    )


EQF = (
    [[8.0, 1.20], [8.0, 2.40]],
    [[6.748, 3.0], [6.648, 4.14]],
    [[6.563, 5.12], [6.203, 9.93], [5.944, 14.65], [5.749, 19.38]],
    [5.224, 19.89],
)
knob(
    "knob_eq",
    "Knob with skirt (EQ, headphones, LEVEL/DEPTH)",
    "DAA1361",
    *EQF,
    r12(20.39, "pointer; the cap itself ends at 19.89"),
    [6.263, 4.14, 5.264, 19.38],
    4.865,
    2.27,
    (0.68, 7.37, 2.7, 1.2),
    [
        ("M10", "plan: twelve places, eleven grooves, pointer"),
        ("R12", "side outline of the same part number"),
        ("SV6", "true isometric"),
        ("SV7", "part number"),
        ("B25", "EQ knobs close up on a real unit"),
    ],
    detail=[
        "Twelve places 30 degrees apart: eleven grooves and the pointer, which stands on a wide land.",
        "The skirt floats 1.2 mm above the panel on a 6 mm neck.",
        "Nine of them on this unit.",
    ],
)
knob(
    "knob_level",
    "Knob with skirt, low (AUX TRIM, MASTER LEVEL)",
    "DAA1360",
    [[8.0, 1.20], [8.0, 2.40]],
    [[6.903, 2.90], [6.793, 4.10]],
    [[6.733, 4.83], [6.063, 15.67]],
    [5.514, 16.18],
    r12(16.69, "pointer; the cap itself ends at 16.18"),
    [6.393, 4.10, 5.574, 15.67],
    5.035,
    2.39,
    (0.67, 7.50, 2.7, 1.2),
    [
        ("M10", "plan"),
        ("R12", "side outline of the same part number"),
        ("SV6", "true isometric"),
        ("SV7", "part number"),
        ("B14", "on a real unit"),
    ],
    detail=["Eleven grooves; at the pointer a land 3.6 mm wide stays.", "3.7 mm lower than the EQ knobs."],
)
knob(
    "knob_trim",
    "Knob with skirt, slim, grey (TRIM)",
    "DAA1392",
    [[6.995, 1.0], [6.995, 2.0]],
    [[5.504, 2.90], [5.464, 4.20]],
    [[5.449, 4.72], [4.825, 17.27]],
    [4.32, 17.68],
    sv(18.19, "pointer; the cap itself ends at 17.68", 0.2),
    [5.204, 4.20, 4.45, 17.27],
    None,
    2.01,
    (0.62, 6.28, 2.7, 1.04),
    [
        ("M10", "plan"),
        ("SV6", "side outline in true isometric"),
        ("SV7", "part number"),
        ("B28", "grey knob on a real unit"),
        ("B14", "grey knob on a real unit"),
    ],
    colour="#878289",
    cap="#938e95",
    src="SV6",
    how=sv,
    finish="satin light grey with a touch of violet, pointer white",
    detail=[
        "The only grey knobs on the unit.",
        "Slimmer than the EQ knob; its shallow grooves run out just below the top edge, so the flat top is a plain circle.",
        "Same outline as the black DAA1359 of the DDJ-RR; the isometric view of this unit gives the same heights within 0.1.",
    ],
)
knob(
    "knob_mic",
    "Knob with skirt, MIC strip",
    "DAA1284",
    [[7.49, 1.2], [7.49, 2.2]],
    [[6.15, 3.0], [6.07, 4.2]],
    [[5.85, 5.2], [5.2, 18.08]],
    [4.55, 18.7],
    drw(19.2, "M8r", "pointer; the cap itself ends at 18.7", 0.1),
    [5.47, 4.2, 4.70, 18.08],
    4.35,
    2.27,
    (0.6, 6.9, 2.7, 1.2),
    [
        ("M8r", "side outline of the three knobs"),
        ("M10", "plan"),
        ("SV9", "part number"),
        ("B20", "on a real unit"),
        ("U_MIC", "on a used unit"),
    ],
    src="M8r",
    how=lambda v, how=None, tol=0.1: drw(v, "M8r", how, tol),
    finish="satin black, flat top a little lighter, pointer white",
    detail=["Eleven grooves and the pointer, 30 degrees apart.", "Stands on the gloss plate, 1.2 mm above it."],
)
FZ = [[7.232, 1.2], [6.423, 16.19], [6.403, 16.64], [5.454, 17.59]]
P.part(
    "knob_color",
    "COLOR knob, no skirt, metal top",
    "knob",
    dict(dia=r12(14.46, "ridges at the foot", 0.3), h=r12(18.09, "pointer above the top face", 0.3)),
    dims=dict(
        top_h=r12(17.59, "flat top", 0.3),
        top_dia=r12(10.9, "spun metal disc", 0.2),
        side_dia_top=r12(12.85, "ridges at the top of the side"),
        chamfer_h=r12(0.95, "bright chamfer", 0.3),
        foot_gap=r12(1.2, "dark gap under the knob", 0.5),
        flute_count=m10(12, "counted", 0),
        flute_first_deg=m10(15, "the pointer stands on a ridge", 1),
        flute_cutter_r=r12(1.8, "arcs along the edge", 0.3),
        flute_foot_r=r12(6.79, "bottom of a groove at the foot", 0.2),
        flute_top_r=r12(5.97, "bottom of a groove at the top edge", 0.2),
        pointer_line_w=m10(1.6, "outer line of the rib; its flat top is 1.2 wide", 0.15),
        pointer_line_past_centre=m10(0.62, "end in front of the middle", 0.2),
        pointer_rise=r12(0.5, "rib above the top", 0.3),
        hole_dia=est(7.0, "hidden", 1),
    ),
    profile=solids(
        dict(rz=[[0, -1], [2.7, -1], [2.7, 1.2], FZ[0], [6.40, 16.35], [0, 16.35]]),
        *flutes(K15, 6.793, 1.2, 5.974, 16.35, 1.80),
        dict(rz=[[0, 16.3], [6.40, 16.3], FZ[2], FZ[3], [0, 17.59]], colour="#3a3a3c", metal=True),
        *flutes(K15, 5.979, 16.2, 5.944, 17.0, 1.70),
        dict(
            pts=[
                [0.62, 17.18],
                [0.62, 17.97],
                [0.47, 18.09],
                [-6.393, 18.09],
                [-7.192, 17.58],
                [-8.181, 1.9],
                [-6.992, 1.9],
                [-5.194, 17.18],
            ],
            d=1.5,
            turn=90,
            colour=PTR,
        ),
        src="R12+M10+SV6",
        rz=[[0, -1], [2.7, -1], [2.7, 1.2]] + FZ + [[0, 17.59]],
        tol=0.3,
    ),
    look=dict(type="knob", style="fluted knob_pointer", cap_color="#161618", cap_top="#3a3a3c"),
    material="ABS plastic with a metal-coated top (est)",
    colour="#161618",
    finish="satin black side, dark polished chamfer, spun black top",
    motion=dict(kind="rotate", axis="z", range_deg=300),
    maker_part="DAA1366",
    refs=[
        ("M10", "plan with twelve grooves and the pointer"),
        ("R12", "side outline of the same part number"),
        ("SV7", "part number"),
        ("B25", "spun black top on a real unit"),
        ("C_MIX", "close up"),
    ],
    detail=[
        "No skirt: the side runs down to a 1.2 mm gap above the panel.",
        "The grooves bite round notches into the shining chamfer.",
        "The spun top is dark on this unit, with light and dark fans.",
    ],
    build=[
        "Turn the black body and the dark metal cap.",
        "Cut twelve grooves at 15, 45, 75 ... degrees over the whole height.",
        "White rib from the middle over the rear edge down to the foot.",
    ],
    unknown=["the lower part stands behind other knobs in the side view"],
)
BZ = [[9.26, 0], [8.94, 11.17], [8.711, 11.7], [8.331, 12.05], [7.512, 12.69]]
P.part(
    "browse_knob",
    "Browse knob",
    "encoder",
    dict(dia=r12(18.51, "foot"), h=r12(12.69, "flat top; 10.75 of it above the window")),
    dims=dict(
        top_dia=r12(15.05, "top edge"),
        chamfer_h=r12(1.53, "bright chamfer"),
        flute_count=m10(12, "counted", 0),
        flute_cutter_r=r12(2.0, "arcs along the edge", 0.3),
        flute_foot_r=r12(8.56, "bottom of a groove at the foot", 0.2),
        flute_top_r=r12(8.18, "bottom of a groove at the top edge", 0.2),
        sunk=drw(1.94, "M8r", "its top stands at z 74.26, so 10.75 above the window", 0.15),
    ),
    profile=solids(
        dict(rz=[[0, -3], [9.3, -3], BZ[0], [8.95, 10.89], [0, 10.89]]),
        *flutes(K12, 8.561, -3.2, 8.241, 11.0, 2.0),
        dict(rz=[[0, 10.84], [8.95, 10.84]] + BZ[1:] + [[0, 12.69]], colour="#a9aaac", metal=True),
        *flutes(K12, 8.241, 10.8, 8.181, 11.5, 2.0),
        dict(cyl=[15.0, 0.03], at=[0, 0, 12.69], colour="#55565a", metal=True),
        src="R12+M10+SV10",
        rz=[[0, -3], [9.3, -3]] + BZ + [[0, 12.69]],
    ),
    look=dict(type="encoder", style="encoder fluted metal", cap_color="#17171a", cap_top="#6a6b6f"),
    material="ABS plastic with a metal-coated top (est)",
    colour="#17171a",
    finish="gloss black side, bright polished chamfer, spun dark top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    maker_part="DAA1246",
    refs=[
        ("R12", "side outline of the same part number"),
        ("M10", "plan with twelve grooves"),
        ("M8r", "its top is the highest point of the unit"),
        ("FLAT", "spun top and bright chamfer"),
        ("B28", "on a real unit"),
    ],
    detail=[
        "Twelve shallow round grooves that bite into the bright chamfer; no pointer.",
        "Stands in the middle of the dish and leans with the screen.",
        "Turns without end and can be pressed.",
    ],
    build=["Turn body and bright cap.", "Cut twelve shallow grooves.", "Spun metal shader on the top."],
)
P.put(
    "browse_knob",
    "screen.browse",
    at(*SEL, "middle of the dish"),
    "screen",
    "Browse knob, turn and press",
    on="screen",
    h_seat=-1.94,
    manual_ref="rotary selector",
)


# ==== deck controls (left deck; the right one is the same, 389.94 further right) ==========================================
def dome(r, h0, h1, n=4, r_end=0.0):
    """ball-shaped summit from [r, h0] up to [r_end, h1]"""
    k = (h1 - h0) / (r * r - r_end * r_end)
    return [
        [round(r + (r_end - r) * i / n, 3), round(h1 - k * ((r + (r_end - r) * i / n) ** 2 - r_end**2), 3)] for i in range(n + 1)
    ]


rear = lambda v, how=None, tol=0.1: drw(v, "M8r", how, tol)
front = lambda v, how=None, tol=0.1: drw(v, "M8f", how, tol)
DECK = "#232324"


def ring(id, name, outer, hole, depth, refs, rz=None, colour=DECK, **kw):
    a, b = outer / 2, hole / 2
    P.part(
        id,
        name,
        "ring",
        dict(dia=m10(outer, "outer circle"), h=est(2.0, "thickness of the modelled sheet", 0.8)),
        dims=dict(
            opening_dia=m10(outer, "outer circle"),
            hole_dia=m10(hole, "inner circle"),
            slope_w=m10(round(a - b, 2), "between both circles"),
            slope_depth=est(depth, "taken as 45 degrees; the shine on the render fits", 0.4),
        ),
        profile=solids(
            dict(rz=rz or [[b, -2], [a - 0.02, -2], [a - 0.02, 0], [b, -depth], [b, -2]]),
            src="M10+FLAT",
            tol=0.3,
            base="height 0 = top face",
        ),
        look=dict(type="label"),
        material="ABS plastic, part of the control panel",
        colour=colour,
        finish="smooth slope that catches the light",
        refs=refs,
        maker_part="DNK6771",
        detail=["Not a piece of its own: the sloped edge of the hole in the control panel."],
        build=["Ring with a sloping upper face, set into the round opening of the face sheet."],
        **kw,
    )


ring(
    "rim_loop",
    "Sloped edge round LOOP IN, LOOP OUT and ON/OFF",
    15.99,
    13.99,
    1.0,
    [("M10", "circles F4363, F4518"), ("FLAT", "bright slope at the front right"), ("B20", "on a real unit")],
)
ring(
    "rim_reloop",
    "Sloped edge round RELOOP/EXIT",
    10.99,
    9.37,
    0.8,
    [("M10", "two circles"), ("FLAT", "bright slope"), ("B20", "on a real unit")],
)
ring(
    "rim_delete",
    "Sloped edge round DELETE",
    10.68,
    9.26,
    0.7,
    [("M10", "circles F4369, F4521"), ("FLAT", "bright slope"), ("U_MIC", "on a used unit")],
)
ring(
    "rim_transport",
    "Sloped edge round CUE and PLAY/PAUSE",
    28.97,
    25.59,
    0.9,
    [("M10", "two circles"), ("FLAT", "bright line at the front right"), ("B15", "on a real unit")],
    rz=[[12.795, -2], [14.465, -2], [14.465, 0], [13.65, -0.8], [12.795, -0.9], [12.795, -2]],
)


def recess(id, name, w, d, r, slope, depth, holes, refs, **kw):
    """sunk field with sloping sides and a flat black floor"""
    P.part(
        id,
        name,
        "panel",
        dict(
            w=m10(w, "outer line"),
            d=m10(d, "outer line"),
            h=est(2.4, "thickness of the modelled sheet", 0.8),
            corner_r=m10(r, "outer line"),
        ),
        dims=dict(
            opening_w=m10(w, "outer line"),
            opening_d=m10(d, "outer line"),
            opening_corner_r=m10(r, "outer line"),
            slope_w=(
                m10(slope, "outer line to floor line")
                if kw.pop("drawn", True)
                else photo(slope, "FLAT", "bright line on the slope", 0.2)
            ),
            depth=est(depth, "taken as 45 degrees; the shine on the render fits", 0.4),
        ),
        profile=solids(
            dict(box=[round(w - 0.03, 2), round(d - 0.03, 2), 2.4], r=r, at=[0, 0, -2.4]),
            dict(inset=[[slope, -depth], [0, 0], [0, 0.5]], w=w, d=d, r=r, at=[0, 0, 0], cut=True),
            *holes,
            src="M10+FLAT",
            tol=0.3,
            base="height 0 = top face",
        ),
        look=dict(type="plate"),
        material="ABS plastic, part of the control panel",
        colour="#161617",
        finish="slopes smooth and bright at the front and right, floor satin black",
        refs=refs,
        maker_part="DNK6771",
        detail=["Not a piece of its own: a sunk field of the control panel."],
        build=["Sink the outline with 45 degree sides.", "Cut the holes for the keys through the floor."],
        unknown=["exact depth"],
        **kw,
    )


recess(
    "well_sync",
    "Sunk field round SYNC and MASTER",
    33.67,
    15.87,
    7.93,
    0.945,
    0.95,
    [dict(cyl=[13.98, 6], at=[x, 0, -4], cut=True) for x in (-8.9, 8.9)],
    [("M10", "two stadium lines"), ("FLAT", "bright slope at the front right"), ("U_MIC", "on a used unit")],
)
recess(
    "well_search",
    "Sunk field round a pair of search keys",
    29.53,
    13.58,
    6.79,
    0.945,
    0.95,
    [dict(cyl=[11.69, 6], at=[x, 0, -4], cut=True) for x in (-8.0, 8.0)],
    [("M10", "two stadium lines"), ("FLAT", "bright slope at the front right"), ("U_MIC", "on a used unit")],
)
recess(
    "well_shift",
    "Sunk field round SHIFT",
    21.62,
    11.63,
    1.8,
    0.8,
    0.8,
    [dict(box=[15.69, 7.70, 6], r=1.0, at=[0, 0, -4], cut=True)],
    [("M10", "outer line and opening"), ("FLAT", "bright slope at the front right"), ("U_MIC", "on a used unit")],
    drawn=False,
)
recess(
    "well_vinyl",
    "Sunk field round VINYL",
    23.53,
    14.83,
    1.75,
    0.8,
    0.8,
    [dict(box=[14.99, 9.0, 6], r=1.0, at=[0, 0, -4], cut=True)],
    [("M10", "outer line and opening"), ("FLAT", "bright slope at the front right"), ("U_MIC", "on a used unit")],
    drawn=False,
)


def round_key(
    id,
    name,
    number,
    foot,
    rz,
    h,
    colour,
    refs,
    opening=None,
    lens=None,
    lens_h=None,
    light=None,
    detail=(),
    extra=(),
    finish="satin black",
    style="rubber",
    dims=None,
    material="ABS plastic",
    src="M8r+M10",
    glow=0,
    **kw,
):
    rz = [[0, -4], [foot / 2, -4], [foot / 2, -0.6]] + rz
    q = (
        [dict(rz=rz, **(dict(glow=glow) if glow else {}))]
        + ([dict(cyl=[lens, 0.8], at=[0, 0, round(lens_h - 0.8, 2)], colour=kw.pop("lens_colour", "#8c8c8e"))] if lens else [])
        + list(extra)
    )
    P.part(
        id,
        name,
        "button",
        dict(dia=m10(foot, "foot"), h=rear(h, "summit above the top face")),
        dims=dict(
            dict(top_edge_dia=m10(kw.pop("top", 0) or 2 * rz[4][0], "top edge")),
            **(dict(opening_dia=m10(opening, "hole in the panel")) if opening else {}),
            **(dict(lens_dia=m10(lens, "lens")) if lens else {}),
            **(dims or {}),
        ),
        look=dict(type="button", style=style, shape="round", cap_color=colour),
        profile=solids(*q, src=src, rz=rz, tol=0.15, base="height 0 = top face"),
        material=material,
        colour=colour,
        finish=finish,
        light=light,
        motion=TACT,
        maker_part=number,
        refs=refs,
        detail=list(detail),
        build=["Turn the outline."] + (["Set the lens flush into the summit."] if lens else []),
        **kw,
    )


LOOPK = [[6.27, 0], [6.25, 0.82]] + dome(5.87, 1.30, 2.0)
round_key(
    "key_loop",
    "LOOP IN or LOOP OUT key",
    "DAC3074",
    12.79,
    LOOPK,
    2.0,
    "#f08a16",
    [("M10", "circles"), ("M8r", "dome"), ("B20", "lit on a real unit"), ("FLAT", "lit, from above"), ("SV7", "part number")],
    glow=0.8,
    material="milky see-through plastic",
    style="lit_full",
    top=11.74,
    finish="satin orange",
    light=dict(colour=AMBER, where="the whole dome glows, brightest in the middle"),
    detail=["Off: dull orange brown."],
)
round_key(
    "key_onoff",
    "ON/OFF key of BEAT FX",
    "DAC3074",
    12.79,
    LOOPK,
    2.0,
    "#2a5fd0",
    [
        ("M10", "circles F4386 to F4978"),
        ("SV6", "dome"),
        ("B18", "lit blue on a real unit"),
        ("C_MIX", "close up"),
        ("SV7", "part number"),
    ],
    glow=0.8,
    material="milky see-through plastic",
    style="lit_full",
    top=11.74,
    finish="satin blue",
    light=dict(colour=BLUE, where="the whole dome glows, brightest in the middle"),
    detail=["The same shape as the LOOP keys, in blue."],
)
round_key(
    "key_reloop",
    "RELOOP/EXIT key",
    "DAC3030",
    8.27,
    [[3.97, 0]] + dome(3.69, 0.29, 0.88, 4, 1.55) + [[0, 0.88]],
    0.9,
    "#111113",
    [("M10", "circles"), ("M8r", "dome"), ("B20", "on a real unit"), ("FLAT", "lit lens")],
    lens=3.10,
    lens_h=0.9,
    lens_colour="#c98a1c",
    top=7.38,
    light=dict(colour=AMBER, where="lens in the middle"),
    detail=["Black dome with an orange lens of 3.1 mm in its summit."],
)
SMALL = [[4.0, 0], [3.97, 0.29]] + dome(3.75, 0.63, 1.5)
round_key(
    "key_call",
    "CALL key, one of a pair",
    "DAC3020",
    8.45,
    SMALL,
    1.5,
    "#111113",
    [("M10", "circles F4366, F4865, F4864"), ("M8r", "dome"), ("FLAT", "from above"), ("B20", "on a real unit")],
    opening=9.56,
    top=7.49,
    detail=["A small grey triangle is printed on the summit: left or right."],
)
round_key(
    "key_memory",
    "MEMORY or USB STOP key",
    "DAC2845",
    8.45,
    SMALL,
    1.5,
    "#111113",
    [("M10", "circles F4368, F4871, F4870"), ("M8r", "dome"), ("FLAT", "from above"), ("JOGUSB", "USB STOP close up")],
    opening=9.56,
    top=7.49,
    detail=["The same outline as the CALL keys, no print.", "The two USB STOP keys stand in holes of 9.66 mm."],
)
round_key(
    "key_delete",
    "DELETE key",
    "DAC3021",
    8.08,
    [[4.04, -1.15]] + dome(3.645, -0.74, 0.0),
    0.0,
    "#111113",
    [
        ("M10", "circles F4868, F4869"),
        ("M8r", "does not stand above the top face"),
        ("FLAT", "from above"),
        ("U_MIC", "on a used unit"),
    ],
    top=7.29,
    detail=["Sunk: its summit is level with the top face, so that it is not pressed by mistake."],
)
TMP = [[4.01, 0], [4.0, 0.34]]
round_key(
    "key_tempo_range",
    "TEMPO range or TRACK MARK key",
    "DAC3029",
    8.27,
    TMP + dome(3.69, 0.79, 1.5),
    1.45,
    "#111113",
    [("M10", "circles"), ("M8r", "dome"), ("FLAT", "from above"), ("B24", "TRACK MARK on a real unit")],
    opening=9.46,
    top=7.38,
    detail=["Black dome without a lens.", "TRACK MARK stands in a hole of 9.66 mm."],
)
round_key(
    "key_master_tempo",
    "MASTER TEMPO or MASTER REC key",
    "DAC3029",
    8.27,
    TMP + dome(3.69, 0.79, 1.38, 4, 1.55) + [[0, 1.38]],
    1.4,
    "#111113",
    [
        ("M10", "circles F4371 to F4894"),
        ("M8r", "dome with a flat lens"),
        ("B15", "grey lens on a real unit"),
        ("B24", "MASTER REC on a real unit"),
        ("FLAT", "lit red"),
    ],
    opening=9.46,
    top=7.38,
    lens=3.10,
    lens_h=1.4,
    light=dict(colour=RED, where="lens in the middle"),
    detail=["Grey lens of 3.1 mm in the summit, red when on.", "MASTER REC stands in a hole of 9.66 mm."],
)
SPUN = "spun metal look: fine circles, light and dark fans, polished bevel"
round_key(
    "key_search",
    "TRACK SEARCH or SEARCH key",
    "DAC3363, DAC3413",
    10.56,
    [[5.04, 0], [4.99, 1.0], [4.49, 1.5], [0, 1.5]],
    1.5,
    "#151517",
    [
        ("M10", "circles"),
        ("M8r", "flat top and bevel"),
        ("FLAT", "spun shine and white signs"),
        ("U_MIC", "on a used unit"),
        ("SV7", "part numbers of the two pairs"),
    ],
    top=9.0,
    extra=[dict(cyl=[8.9, 0.03], at=[0, 0, 1.5], colour="#1d1d20", metal=True)],
    finish=SPUN,
    material="ABS plastic with a metal-coated top (est)",
    detail=["White sign printed on the top."],
)
round_key(
    "key_sync",
    "SYNC or MASTER key",
    "DAC3032",
    12.78,
    [[6.27, 0], [6.25, 1.0], [5.75, 1.5], [0, 1.5]],
    1.5,
    "#1c1c1e",
    [
        ("M10", "circles and the lit field"),
        ("M8r", "flat top and bevel"),
        ("FLAT", "SYNC white, MASTER orange"),
        ("U_MIC", "on a used unit"),
    ],
    top=11.50,
    extra=[dict(box=[9.66, 3.64, 0.05], at=[0, 0, 1.5], colour="#d9d9e2", glow=0.6, within=dict(cyl=[10.0, 4], at=[0, 0, 0]))],
    dims=dict(field_w=m10(9.66, "its ends are arcs round the middle of the key"), field_d=m10(3.64)),
    finish="satin black with a polished bevel",
    light=dict(colour="#f2f2ff", where="field in the middle; the letters stay black", letters="#0b0b0c"),
    detail=["Lit field 9.66 x 3.64 mm across the middle: SYNC glows white, MASTER orange."],
)
round_key(
    "key_transport",
    "CUE or PLAY/PAUSE key",
    "DAC3409",
    24.0,
    [[12.07, 0], [12.02, 1.0], [11.02, 1.5], [0, 1.5]],
    1.5,
    "#121214",
    [
        ("M10", "circles"),
        ("M8r", "flat top and bevel"),
        ("B15", "both keys lit on a real unit"),
        ("FLAT", "spun shine"),
        ("HERO", "at an angle"),
    ],
    top=22.0,
    extra=[dict(cyl=[21.9, 0.03], at=[0, 0, 1.5], colour="#17171a", metal=True)],
    finish=SPUN,
    material="ABS plastic with a metal-coated top (est)",
    light=dict(colour=AMBER, where="only the letters or the sign glow", letters=AMBER),
    detail=[
        "CUE letters orange, play and pause sign yellow-green, open in the spun black top.",
        "Polished bevel of 1.0 x 0.5 mm round the top.",
    ],
)

TOPK = [[0, -4], [0, -0.3], [0.31, 0], [0.32, 1.0], [0.815, 1.5]]
P.part(
    "key_mode",
    "Pad mode key",
    "button",
    dict(w=m10(21.83, "foot"), d=m10(6.63, "foot"), h=rear(1.5, "top above the top face"), corner_r=m10(1.0, "foot", 0.2)),
    dims=dict(
        opening_w=m10(23.0),
        opening_d=m10(7.80),
        opening_corner_r=m10(1.2, "opening", 0.2),
        top_w=m10(20.20),
        top_d=m10(5.0),
        body_w_at_1mm=rear(21.2),
        printed_field_w=m10(19.63, "F1894"),
        printed_field_d=m10(4.40, "F1894"),
    ),
    look=dict(type="button", style="framed", light="#e4f03a"),
    profile=solids(
        slab(21.83, 6.63, 1.1, YG, glow=0.5, prof=TOPK), tile(19.63, 4.40, 1.5), src="M10+M8r", base="height 0 = top face"
    ),
    material="clear plastic with a black printed top",
    colour=f"{YG} lit, grey-green #7f877c off",
    finish="frosted clear sides, smooth black print",
    light=dict(colour=YG, where="sides and bevel glow, the letters shine through the black top", letters="#e4f03a"),
    motion=TACT,
    maker_part="DAC3410",
    refs=[
        ("M10", "opening, foot, top edge, printed field"),
        ("M8r", "height and bevel"),
        ("B15", "one lit and three unlit on a real unit"),
        ("C_PADS", "close up"),
        ("FLAT", "from above"),
    ],
    detail=[
        "Off: sides and letters are grey-green like frosted glass.",
        "Four different prints: HOT CUE, BEAT LOOP, SLIP LOOP, BEAT JUMP.",
    ],
    build=[
        "Rounded box, straight to 1.0 mm, bevel to 1.5 mm.",
        "Black printed field 0.3 mm inside the top edge.",
        "Letters are left open in the print.",
    ],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=m10(21.83, "foot"), d=m10(16.63, "foot"), h=rear(1.5, "top above the top face"), corner_r=m10(0.9, "foot", 0.2)),
    dims=dict(
        opening_w=m10(23.0),
        opening_d=m10(17.81),
        opening_corner_r=m10(1.0, "opening", 0.2),
        top_w=m10(19.68),
        top_d=m10(14.48),
        top_edge_radius=rear(0.8, "round from the side to the top", 0.2),
        frame_w=photo(18.4, "FLAT", "lit line, outer edge", 0.2),
        frame_d=photo(13.3, "FLAT", "lit line, outer edge", 0.2),
        frame_line=photo(0.8, "FLAT", None, 0.15),
    ),
    look=dict(type="performance_pad", style="framed", pad_color="#19191b", light=BLUE, hole=dict(w=23.0, d=17.81)),
    profile=solids(
        dict(
            inset=[[0, -4], [0, -0.3], [0.225, 0], [0.265, 0.74], [0.35, 1.1], [0.62, 1.37], [1.075, 1.5]],
            w=21.83,
            d=16.63,
            r=1.2,
        ),
        dict(box=[18.4, 13.3, 0.05], r=0.15, at=[0, 0, 1.49], colour=BLUE, glow=1.0),
        dict(box=[16.8, 11.7, 0.07], r=0.1, at=[0, 0, 1.49], colour="#19191b"),
        src="M10+M8r+FLAT",
        base="height 0 = top face",
    ),
    material="ABS plastic key on a rubber contact mat (est)",
    colour="#19191b",
    finish="satin black, smooth",
    light=dict(colour=BLUE, where="a line that runs round the top 0.65 mm inside its edge"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "pad on a contact mat", 0.5)),
    maker_part="DAC3411, DEC3804",
    refs=[
        ("M10", "opening, foot, top edge"),
        ("M8r", "height and round edge"),
        ("B15", "two lit bright, two dim on a real unit"),
        ("C_PADS", "close up"),
        ("SV7", "pad and its diffuser"),
    ],
    detail=[
        "Black keys, not translucent rubber: only the blue frame line shines.",
        "Dim blue when a pad holds a point, bright while pressed.",
    ],
    build=["Rounded box with a soft top edge.", "Blue glowing frame line, level with the top."],
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(
        w=m10(14.63, "foot"),
        d=m10(6.63, "foot"),
        h=est(1.5, "as the mode keys; hidden behind other keys in the side view", 0.3),
        corner_r=m10(0.8, "foot", 0.2),
    ),
    dims=dict(top_w=m10(12.99), top_d=m10(5.0), printed_frame_w=m10(11.78, "F2958"), printed_frame_d=m10(3.87, "F2958")),
    look=dict(type="button", style="rubber"),
    profile=solids(slab(14.63, 6.63, 0.8, "#141416", prof=TOPK), src="M10+M8r", base="height 0 = top face"),
    material="ABS plastic",
    colour="#141416",
    finish="satin black",
    motion=TACT,
    maker_part="DAC3288",
    refs=[
        ("M10", "opening, foot, top edge, printed frame"),
        ("FLAT", "from above"),
        ("B20", "on a real unit"),
        ("SV7", "part number"),
    ],
    detail=["White word in a white frame, printed on the top; not lit.", "Stands in a sunk field."],
    build=["Rounded box with a bevel.", "White frame and word."],
)
P.part(
    "key_vinyl",
    "VINYL jog mode key",
    "button",
    dict(w=m10(13.77, "foot"), d=m10(7.74, "foot"), h=rear(0.5, "top above the top face", 0.2), corner_r=m10(0.5, "foot", 0.2)),
    dims=dict(printed_field_w=m10(11.93, "F1902"), printed_field_d=m10(6.14, "F1902")),
    look=dict(type="button", style="framed", light=CYAN),
    profile=solids(
        dict(inset=[[0, -4], [0, 0.0], [0.5, 0.5]], w=13.77, d=7.74, r=0.6, colour=BLUE, glow=0.7),
        tile(11.93, 6.14, 0.5, r=0.2),
        src="M10+M8r",
        tol=0.3,
        base="height 0 = top face",
    ),
    material="clear plastic with a black printed top",
    colour=f"{BLUE} lit, grey off",
    finish="frosted sides, smooth black print",
    light=dict(colour=BLUE, where="rim of the key; the letters shine light blue", letters=CYAN),
    motion=TACT,
    maker_part="DAC3414",
    refs=[
        ("M10", "opening, foot, printed field"),
        ("M8r", "lowest line of the key row"),
        ("FLAT", "lit"),
        ("B21", "on a real unit"),
        ("HERO", "at an angle"),
    ],
    detail=["Stands low in a sunk field; blue rim, light blue letters."],
    build=["Rounded box with a bevel.", "Black printed field, letters left open."],
    unknown=["its height is hard to read: the rear drawing gives 0.5 above, the isometric view 0.25 below the top face"],
)

# ==== jog wheel ===========================================================================================================
RIM = [
    [65.94, 0],
    [65.66, 1.03],
    [65.18, 2.41],
    [64.99, 3.14],
    [64.39, 4.74],
    [63.72, 6.32],
    [63.23, 7.36],
    [62.72, 8.40],
    [61.95, 9.81],
    [61.12, 11.19],
    [60.24, 12.54],
    [59.30, 13.85],
    [58.95, 14.15],
    [58.6, 14.26],
]
BALL_R, DENT, MIDH = 17.8, 1.6, 7.1  # finger hollow: part of a ball that cuts 1.6 deep and 14.8 wide
tiltb = math.radians(26.6)
rb = 63.36 + (BALL_R - DENT) * math.cos(tiltb)
zb = MIDH + (BALL_R - DENT) * math.sin(tiltb)
hollows = [dict(ball=2 * BALL_R, at=[round(x, 3), round(y, 3), round(zb - BALL_R, 3)], cut=True) for x, y, a in around(18, rb)]
bump = lambda r, z, lean: dict(r=r, count=18, first_deg=10, dia=2.1, top_dia=1.1, z=z, lean_deg=lean, rise=0.28)
P.part(
    "jog_rim",
    "Jog wheel rim",
    "jog",
    dict(dia=m10(131.99, "F7051", 0.1), h=rear(14.26, "upper edge, z 66.26", 0.1)),
    dims=dict(
        opening_dia=m10(142.78, "F4311"),
        foot_dia=m10(134.19, "F4542: below the top face"),
        top_edge_dia=m10(118.60, "F7048"),
        plate_dia=m10(117.0, "F7049"),
        hollow_count=m10(18, "counted, first one at the rear", 0),
        hollow_pitch_deg=m10(20, "counted", 0),
        hollow_w=rear(14.76, "outline of the one that faces the viewer", 0.3),
        hollow_from_h=rear(0.84, None, 0.2),
        hollow_to_h=rear(13.37, None, 0.2),
        hollow_depth=est(1.6, "not drawn; read off the shading on a photo", 0.6),
        bump_rows=m10(3, "one above the other between two hollows", 0),
        bump_h=[rear(2.07, None, 0.2), rear(7.36, None, 0.2), rear(12.28, None, 0.2)],
        bump_dia=rear(2.1, "in the side view", 0.3),
        bump_rise=rear(0.28, "in the outline", 0.1),
        goes_below_top=est(6, "the gap is dark; the floor is not seen", 4),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8r+M10+SV6",
        tol=0.2,
        base="height 0 = top face",
        solids=[dict(rz=[[0, -5], [67.1, -5], [67.1, -0.6]] + RIM + [[58.53, 14.2], [58.53, 13.2], [0, 13.2]])] + hollows,
        dots=[bump(65.31, 2.07, 19.5), bump(63.23, 7.36, 26.3), bump(60.41, 12.28, 33.4)],
        rz=[[0, -5], [67.1, -5], [67.1, -0.6]] + RIM + [[58.53, 14.2], [58.53, 13.2], [0, 13.2]],
    ),
    look=dict(type="jog_wheel", style="dimpled rim", dot_color="#161617", rim_color="#161617", top_color="#8f8d93"),
    material="ABS plastic (est)",
    colour="#161617",
    finish="satin black, like hard rubber",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top plate senses the hand"),
    maker_part="DNK6763",
    refs=[
        ("M8r", "side outline of both wheels"),
        ("M10", "plan: circles, hollows and bumps"),
        ("SV6", "the bare dial, no. 46"),
        ("B21", "from above on a real unit"),
        ("B15", "hollows and bumps close up"),
        ("HERO", "at an angle"),
    ],
    detail=[
        "Its side is a wide convex slope: from radius 65.9 at the top face to 58.5 at a height of 14.26.",
        "Eighteen round finger hollows, 20 degrees apart, the first at the rear.",
        "Between two hollows stand three small round bumps, one above the other: 54 in all.",
        "A dark ring of 5.4 mm lies between wheel and panel.",
    ],
    build=[
        "Turn the outline.",
        "Cut eighteen shallow round hollows with a ball of 35.6 mm.",
        "Add three rows of eighteen bumps at 10, 30, 50 ... degrees.",
    ],
    unknown=["depth of the hollows", "depth of the gap round the wheel"],
)
P.part(
    "jog_plate",
    "Printed top plate of the jog wheel",
    "plate",
    dict(dia=m10(117.0, "F7049", 0.1), h=sv(1.0, "edge of the plate", 0.3)),
    dims=dict(
        disc_dia=m10(55.91, "black field in the middle", 0.1),
        bare_ring_dia=[m10(55.92, None, 0.1), m10(57.8, None, 0.1)],
        line_ring_dia=m10(58.7, "thin dark line outside the bare ring", 0.15),
    ),
    look=dict(type="plate", style="spun"),
    profile=solids(
        dict(cyl=[117.0, 0.97], colour="#8f8d93", metal=True),
        dict(cyl=[58.7, 0.01], at=[0, 0, 0.965], colour="#151517"),
        dict(cyl=[57.8, 0.015], at=[0, 0, 0.965], colour="#dcdcde", metal=True),
        dict(cyl=[55.91, 0.02], at=[0, 0, 0.965], colour="#0d0d0f"),
        src="M10+B21",
        base="under side of the plate",
    ),
    material="aluminium or metal-coated plate, printed",
    colour="#8f8d93",
    finish="satin grey metal, very fine circular hairlines; black field in the middle",
    maker_part="DAH3222",
    refs=[
        ("M10", "circles"),
        ("SV6", "the plate, no. 53"),
        ("B21", "on a real unit"),
        ("B15", "grey face and white dashes close up"),
        ("FLAT", "from above"),
    ],
    detail=[
        "Lies level with the upper edge of the rim, 0.75 mm in from it.",
        "Black field with a bright ring round it, seven rings of 100 short dashes each, and a six-sided maker sign in the middle, which stays blank.",
        "It is a touch sensor: no gap to the rim.",
    ],
    build=["Flat disc.", "Print the black field, the bright ring and the dashes."],
)
# gap round the wheel: dark ring that slopes down from the edge of the opening
P.part(
    "jog_gap",
    "Dark ring round the jog wheel",
    "ring",
    dict(dia=m10(142.78, "F4311"), h=est(6.0, "depth of the gap", 4)),
    dims=dict(inner_dia=m10(134.19, "F4542"), lip_w=photo(0.6, "B15", "thin light line on the edge of the opening", 0.3)),
    profile=solids(
        dict(rz=[[66.0, -6.5], [71.37, -6.5], [71.37, 0], [70.9, -0.45], [69.8, -3.6], [66.0, -6.0], [66.0, -6.5]]),
        src="M10+B15",
        c="est",
        tol=2,
        base="height 0 = top face",
    ),
    look=dict(type="label"),
    material="ABS plastic, part of the control panel",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("M10", "circles F4311, F4542"), ("B15", "gap in the light on a real unit"), ("B21", "from above")],
    detail=["The opening has a small rounded edge; below it the wall slopes inward into the dark."],
    build=["Ring with a sloping upper face, 6 mm deep at the wheel."],
    unknown=["depth and shape of the floor"],
    maker_part="DNK6771",
)

# ---- tempo slider ---------------------------------------------------------------------------------------------------------
P.part(
    "tempo_panel",
    "Smooth field of the tempo slider",
    "panel",
    dict(
        w=m10(21.40, "outer line"),
        d=m10(90.79, "outer line"),
        h=est(2.0, "thickness of the modelled sheet", 0.8),
        corner_r=m10(3.2, "outer line", 0.2),
    ),
    dims=dict(
        opening_w=m10(21.40),
        opening_d=m10(90.79),
        opening_corner_r=m10(3.2, "outer line", 0.2),
        inner_w=m10(19.99, "inner line"),
        inner_d=m10(89.39, "inner line"),
        edge_groove_w=m10(0.7, "between both lines"),
        slot_w=m10(3.0),
        slot_len=m10(67.0, "y 260.49 to 327.49"),
        groove_depth=est(0.4, "shine on the edge", 0.3),
    ),
    profile=solids(
        dict(inset=[[0, 0], [0, 1.6], [0.35, 1.6], [0.7, 2.0]], w=21.37, d=90.76, r=3.2),
        dict(box=[3.0, 67.0, 9], r=0.3, at=[0, 0, -4], cut=True),
        src="M10+FLAT",
        tol=0.3,
        base="under side of the sheet",
    ),
    look=dict(type="plate"),
    material="ABS plastic, part of the control panel",
    colour="#0e0e10",
    finish="smooth satin black, without hairlines",
    refs=[("M10", "both lines and the slot"), ("FLAT", "thin light edge"), ("B15", "on a real unit")],
    maker_part="DNK6771",
    detail=[
        "Not a piece of its own: a smooth field of the deck with a fine groove round it.",
        "The word TEMPO stands on its front end.",
    ],
    build=["Rounded plate, level with the deck, its edge falls 0.4 mm into a fine groove.", "Cut the slot through it."],
)
mir = lambda L: L + [[-a, b] for a, b in L[::-1]]
SAD = mir(
    [[-9.49, 1.0], [-9.49, 2.75], [-9.2, 3.0]]
    + [
        [round(-9.2 + 5.62 * math.sin(math.radians(a)), 2), round(8.62 - 5.62 * math.cos(math.radians(a)), 2)]
        for a in (12, 25, 38, 51, 64, 77, 90)
    ]
    + [[-3.55, 11.6], [-3.4, 11.8], [-1.8, 12.2], [-0.4, 12.39]]
)
WID = mir([[-8.5, 1.0], [-8.35, 7.38], [-7.6, 11.7], [-7.4, 12.1], [-7.05, 12.39]])
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=front(17.0, "foot"),
            d=m10(18.99, "foot"),
            h=front(12.7, "top of the white line"),
            color="#121214",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=front(1.0, "gap under the cap"),
        lip_h=front(3.0, "upper edge of the thin front and rear lip"),
        hollow_r=sv(5.6, "round sweep from the lip to the ridge, on the end face", 0.3),
        saddle_top_h=sv(8.6, "where the hollow meets the ridge", 0.4),
        ridge_d=m10(7.1, "raised middle, y"),
        ridge_w_top=front(14.1, "top edge"),
        ridge_top_h=front(12.39, "middle"),
        ridge_edge_h=sv(11.73, "front and rear edge of the ridge", 0.15),
        line_d=m10(0.8, "white line"),
        line_len=m10(14.1, "white line"),
        lever_w=est(2.0, "usual lever", 0.6),
    ),
    profile=solids(
        dict(pts=SAD, d=17.4, turn=90, colour="#121214", within=dict(pts=WID, d=40)),
        dict(box=[14.1, 0.8, 0.5], at=[0, 0, 12.2], colour="#f2f2f2"),
        dict(box=[2.0, 1.4, 5.0], at=[0, 0, -3.5], colour="#777779", metal=True),
        src="M8f+M10+SV6",
        base="height 0 = top face",
    ),
    material="ABS plastic",
    colour="#121214",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=m10(60.0, "first to last long line", 0.2)),
    maker_part="DNK6769",
    refs=[
        ("M8f", "front outline"),
        ("M10", "plan"),
        ("SV6", "hollow sides in true isometric"),
        ("B15", "on a real unit"),
        ("FLAT", "from above"),
    ],
    detail=[
        "A ridge with a white line stands between two hollow slopes; a thin lip at the front and at the rear.",
        "The ends of the ridge have a soft 0.5 mm edge.",
    ],
    build=[
        "Side outline: thin lip, hollow sweep up to a ridge.",
        "Intersect it with the front outline.",
        "White line on the ridge, 0.3 mm proud.",
    ],
)

# ==== both decks ==========================================================================================================
PADX = (77.01, 104.0, 131.0, 158.0)
MODES = [
    ("hot_cue", "HOT CUE", "HOT CUE2", "Hot cue mode"),
    ("beat_loop", "BEAT LOOP", "BEAT LOOP2", "Beat loop mode"),
    ("slip_loop", "SLIP LOOP", "SLIP LOOP2", "Slip loop mode"),
    ("beat_jump", "BEAT JUMP", "BEAT JUMP2", "Beat jump mode"),
]
for s, q, n in (("deck_left", 0.0, 1), ("deck_right", float(DX), 2)):
    A = lambda x, y, how="middle, plan": at(round(x + q, 2), y, how)
    G = lambda x: round(x + q, 2)
    top = f"{s}.face"
    for i, x in (("loop_in", 27.01), ("loop_out", 52.51)):
        P.place("rim_loop", f"{s}.{i}_rim", *A(x, 116.0), H, parent=top)
    P.put(
        "key_loop",
        f"{s}.loop_in",
        A(27.01, 116.0),
        s,
        "Loop in, 4-beat loop when held",
        label="IN /",
        sublabel="4BEAT",
        group_label="LOOP",
        light=AMBER,
        manual_ref="LOOP IN/4BEAT",
    )
    P.put(
        "key_loop",
        f"{s}.loop_out",
        A(52.51, 116.0),
        s,
        "Loop out",
        label="OUT",
        group_label="LOOP",
        light=AMBER,
        manual_ref="LOOP OUT",
    )
    P.place("rim_reloop", f"{s}.reloop_rim", *A(83.01, 115.99), H, parent=top)
    P.put(
        "key_reloop",
        f"{s}.reloop",
        A(83.01, 115.99),
        s,
        "Reloop, exit loop",
        label="RELOOP/EXIT",
        group_label="LOOP",
        light=AMBER,
        manual_ref="RELOOP/EXIT",
    )
    P.put(
        "key_call",
        f"{s}.call_left",
        A(142.99, 116.0),
        s,
        "Call cue or loop, backward; halve the loop",
        cap_icon="arrow_left",
        group_label="CUE/LOOP CALL",
        sublabel="1/2X",
        manual_ref="CUE/LOOP CALL",
    )
    P.put(
        "key_call",
        f"{s}.call_right",
        A(163.99, 116.0),
        s,
        "Call cue or loop, forward; double the loop",
        cap_icon="arrow_right",
        group_label="CUE/LOOP CALL",
        sublabel="2X",
        manual_ref="CUE/LOOP CALL",
    )
    P.place("rim_delete", f"{s}.delete_rim", *A(187.5, 116.0), H, parent=top)
    P.put(
        "key_delete",
        f"{s}.delete",
        A(187.5, 116.0),
        s,
        "Delete a stored point",
        label="DELETE",
        group_label="CUE/LOOP",
        manual_ref="CUE/LOOP DELETE",
    )
    P.put(
        "key_memory",
        f"{s}.memory",
        A(207.49, 116.0),
        s,
        "Store a cue or loop point",
        label="MEMORY",
        group_label="CUE/LOOP",
        manual_ref="CUE/LOOP MEMORY",
    )
    P.place("well_vinyl", f"{s}.vinyl_well", *A(207.5, 145.0), H, parent=top)
    P.put(
        "key_vinyl",
        f"{s}.vinyl",
        A(207.5, 145.0),
        s,
        "Jog mode vinyl",
        cap_text="VINYL",
        label="JOG MODE",
        light=CYAN,
        manual_ref="JOG MODE VINYL",
    )
    P.place("well_sync", f"{s}.sync_well", *A(207.5, 173.99), H, parent=top)
    P.put(
        "key_sync",
        f"{s}.sync",
        A(198.60, 173.99),
        s,
        "Beat sync, instant doubles when held",
        cap_text="SYNC",
        group_label="BEAT SYNC",
        sublabel="INST. DOUBLES",
        light="#f2f2ff",
        manual_ref="BEAT SYNC",
    )
    P.put(
        "key_sync",
        f"{s}.master",
        A(216.40, 173.99),
        s,
        "Tempo master",
        cap_text="MASTER",
        group_label="BEAT SYNC",
        light=AMBER,
        manual_ref="BEAT SYNC MASTER",
    )
    for i, y, t in (("track_search", 191.99, "TRACK SEARCH"), ("search", 215.99, "SEARCH")):
        P.place("well_search", f"{s}.{i}_well", *A(27.01, y), H, parent=top)
        P.put(
            "key_search",
            f"{s}.{i}_back",
            A(19.01, y),
            s,
            f"{t.capitalize()} backward",
            cap_icon="previous" if y < 200 else "rewind",
            group_label=t,
            manual_ref=t,
        )
        P.put(
            "key_search",
            f"{s}.{i}_forward",
            A(35.01, y),
            s,
            f"{t.capitalize()} forward",
            cap_icon="next" if y < 200 else "fast forward",
            group_label=t,
            manual_ref=t,
        )
    P.place("well_shift", f"{s}.shift_well", *A(27.02, 244.98), H, parent=top)
    P.put("key_shift", f"{s}.shift", A(27.02, 244.98), s, "Shift", cap_text="SHIFT", manual_ref="SHIFT")
    P.put(
        "key_tempo_range",
        f"{s}.tempo_range",
        A(207.49, 217.5),
        s,
        "Range of the tempo slider",
        label="TEMPO",
        sublabel="±6/±10/±16/WIDE",
        manual_ref="TEMPO",
    )
    P.put(
        "key_master_tempo",
        f"{s}.master_tempo",
        A(207.49, 239.99),
        s,
        "Master tempo: keeps the key",
        label="MASTER TEMPO",
        light=RED,
        manual_ref="MASTER TEMPO",
    )
    for i, y, t in (("cue", 280.98, "Cue"), ("play", 318.98, "Play and pause")):
        P.place("rim_transport", f"{s}.{i}_rim", *A(29.5, y), H, parent=top)
    P.put("key_transport", f"{s}.cue", A(29.5, 280.98), s, "Cue", cap_text="CUE", light=AMBER, manual_ref="CUE")
    P.put(
        "key_transport",
        f"{s}.play",
        A(29.5, 318.98),
        s,
        "Play and pause",
        cap_icon="play_pause",
        label="PLAY/PAUSE",
        light=YG,
        manual_ref="PLAY/PAUSE",
    )
    P.place("jog_gap", f"{s}.jog_gap", *A(117.51, 203.99), H, parent=top)
    P.put("jog_rim", f"{s}.jog", A(117.51, 203.99), s, "Jog wheel", manual_ref="Jog dial")
    P.place("jog_plate", f"{s}.jog_plate", *A(117.51, 203.99), H + 13.27, parent=f"{s}.jog")
    for x, (i, t, u, name) in zip(PADX, MODES):
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            A(x, 292.99),
            s,
            name,
            cap_text=t,
            sublabel=u,
            light=YG,
            **(dict(label="CALL") if i == "hot_cue" else {}),
            manual_ref=f"{t} mode",
        )
    for k, x in enumerate(PADX):
        P.put(
            "pad", f"{s}.pad{k + 1}", A(x, 318.99), s, f"Pad {k + 1}", light=BLUE, photo_color=BLUE, manual_ref="performance pads"
        )
    P.place("tempo_panel", f"{s}.tempo_panel", *A(207.51, 293.99), H - 2.0, parent=top)
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        A(207.51, 293.99),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=G(207.51), y0=260.49, y1=327.49, w=3.0),
        scale=dict(x0=G(198.48), x1=G(216.53), y0=263.99, y1=323.99, ticks=31, major_every=5, line_mm=0.2, major_line_mm=0.4),
        manual_ref="TEMPO slider",
    )

# ==== mixer ===============================================================================================================
wideR = lambda k=0.0: [
    [-10.375 + k, 1.2],
    [-10.19 + k, 5.52],
    [-10.015 + k, 9.52],
    [-9.84 + k, 13.52],
    [-9.715 + k, 15.12 - 0.3 * k],
    [-9.52 + k, 15.52 - 0.6 * k],
    [-9.105 + k, 15.92 - 0.8 * k],
    [-8.29 + k, 16.18 - k],
]
rnd = lambda L: [[round(a, 3), round(b, 3)] for a, b in L]
NARROW = mir([[-4.49, 1.2], [-3.995, 5.52], [-3.59, 9.52], [-3.245, 13.52], [-3.145, 14.72], [-2.785, 15.92], [-2.5, 16.18]])


def cap(id, name, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=r12(20.75, "foot of the cap"),
                d=r12(8.98, "foot of the cap seen from the end"),
                h=r12(16.18, "top"),
                color="#0c0c0d",
                finish="satin",
                line=True,
                line_color="#f0f0f0",
            )
        ),
        look=dict(type=kw.get("type", "channel_fader")),
        dims=dict(
            base_above_panel=r12(1.20, "gap under the cap"),
            top_w=r12(18.2, "at 15.9 mm"),
            top_d=r12(5.57, "at 15.9 mm"),
            foot_w=m10(20.8),
            foot_d=m10(9.0),
            line_w=r12(1.6, "white insert", 0.15),
            line_groove=r12(0.37, "the insert lies this much lower than the black", 0.1),
            lever_w=est(2.0, "usual fader lever", 0.5),
        ),
        profile=solids(
            dict(pts=rnd(mir(wideR())), d=12, colour="#0c0c0d", within=dict(pts=NARROW, d=24, turn=90)),
            dict(box=[24, 1.62, 20], at=[0, 0, 0], cut=True),
            dict(pts=rnd(mir(wideR(0.37))), d=1.6, colour="#f0f0f0"),
            dict(box=[1.6, 1.2, 3.2], at=[0, 0, -1.8], colour="#777779", metal=True),
            src="R12+SV6",
            base="height 0 = top face",
        ),
        material="ABS plastic, black with a white insert",
        colour="#0c0c0d",
        finish="satin",
        motion=dict(kind="slide", axis=kw.get("axis", "y"), travel_mm=kw["travel"]),
        maker_part="DAC2684, DAC2685",
        refs=refs,
        detail=["Cap and white insert are two pieces.", "Sides lean inward; the top edges are round."],
        build=[
            "Shared body of the wide and the narrow outline.",
            "Groove 1.6 mm wide over the top and down both ends, white insert 0.37 mm lower in it.",
        ],
        **({"same_as": "fader_cap"} if kw.get("type") else {}),
    )


cap(
    "fader_cap",
    "Channel fader cap",
    [
        ("M10", "plan"),
        ("R12", "side outline of the same part number"),
        ("SV6", "true isometric: agrees within 0.1"),
        ("SV7", "part numbers"),
        ("B18", "on a real unit"),
        ("C_MIX", "close up"),
    ],
    travel=m10(44.0, "line 10 to line 0", 0.15),
)
cap(
    "crossfader_cap",
    "Crossfader cap",
    [
        ("M10", "plan"),
        ("R12", "side outline of the same part number"),
        ("SV7", "part numbers"),
        ("HERO", "at an angle"),
        ("FLAT", "from above"),
    ],
    travel=m10(40.0, "first to last line", 0.2),
    axis="x",
    type="crossfader",
)

SWX = mir([[-4.9, -1.2], [-4.26, 0], [-3.35, 1.5], [-2.44, 2.99], [-2.2, 3.51], [-1.92, 3.86], [-1.455, 4.0]])
SWY = mir([[-3.0, -1.2], [-2.75, 1.5], [-2.45, 3.6], [-2.2, 4.0]])
P.part(
    "switch_well",
    "Recess of a slide switch",
    "ring",
    dict(w=m10(17.78, "F8019"), d=m10(7.58, "F8019"), h=est(3.0, "the hollow looks 2 to 3 mm deep", 1)),
    dims=dict(
        opening_w=m10(17.78),
        opening_d=m10(7.58),
        opening_corner_r=m10(1.5, "F8019"),
        edge_line=photo(0.3, "FLAT", "bright edge at the front and right", 0.15),
    ),
    look=dict(type="bezel"),
    profile=solids(
        dict(box=[17.74, 7.54, 3.0], r=1.45, at=[0, 0, -3.0]),
        dict(box=[17.0, 6.8, 5], r=1.1, at=[0, 0, -2.4], cut=True),
        src="M10+FLAT",
        tol=0.5,
        base="height 0 = top face",
    ),
    material="ABS plastic, part of the control panel",
    colour="#131314",
    finish="fine matt grain",
    refs=[
        ("M10", "outline F8019"),
        ("FLAT", "hollow with a bright front edge"),
        ("B28", "AUX switch on a real unit"),
        ("B14", "FX switches on a real unit"),
    ],
    detail=["Upright walls, a dark floor; the switch slides along it."],
    build=["Rounded pocket 2.4 mm deep."],
    unknown=["depth"],
    maker_part="DNK6771",
)
P.part(
    "slide_switch",
    "Slide switch cap, three places",
    "switch",
    dict(
        w=drw(8.86, "M8r", "at the level of the top face", 0.15),
        d=m10(5.5, "visible cap", 0.2),
        h=rear(4.0, "flat top above the top face"),
    ),
    dims=dict(
        foot_w=m10(9.6, "outer line", 0.2),
        foot_d=m10(6.2, "outer line", 0.2),
        top_w=m10(2.92, "flat top"),
        top_d=m10(4.2, "flat top"),
        groove_w=m10(1.0, "slot in the top"),
        groove_len=m10(3.6, "slot in the top"),
        step=m10(3.0, "dots of the scale"),
    ),
    look=dict(type="switch", style="slide", positions=3),
    profile=solids(
        dict(pts=SWX, d=12, colour="#1c1c1e", within=dict(pts=SWY, d=24, turn=90)),
        dict(box=[1.0, 3.6, 1.0], at=[0, 0, 3.5], cut=True),
        src="M8r+M10",
        tol=0.15,
        base="height 0 = top face",
    ),
    material="ABS plastic",
    colour="#1c1c1e",
    finish="satin black, the slot looks darker",
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=m10(6.0, "first to last dot")),
    maker_part="DAC2753",
    refs=[("M8r", "side outline"), ("M10", "plan"), ("SV7", "part number"), ("FLAT", "from above"), ("B28", "on a real unit")],
    detail=[
        "Hipped block: long slopes on the left and right, steep front and rear, a small flat top with one slot across the way it slides.",
        "Four of them: MIC, AUX, effect type, effect channel.",
    ],
    build=["Body that the two outlines share.", "Cut the slot into the top."],
    unknown=["part below the panel"],
)

KEYIN = [[0, -4], [0, 1.0], [0.5, 1.5]]


def mixer_key(id, name, number, tint, refs, extra=(), glow=0, **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=m10(9.50, "body"), d=m10(6.0, "body"), h=rear(1.5, "top above the top face"), corner_r=m10(0.8, "body", 0.15)),
        dims=dict(
            opening_w=m10(11.20),
            opening_d=m10(7.70),
            opening_corner_r=m10(1.1, "opening", 0.15),
            top_w=m10(8.50),
            top_d=m10(5.0),
            top_bevel=rear(0.5, "body edge at 1.0"),
        ),
        look=dict(dict(type="button", style="framed"), **kw.pop("look", {})),
        profile=solids(slab(9.50, 6.0, 0.8, tint, glow=glow, prof=KEYIN), *extra, src="M10+M8r", base="height 0 = top face"),
        motion=TACT,
        maker_part=number,
        refs=refs,
        build=kw.pop("build", ["Rounded box, straight to 1.0 mm, bevel to 1.5 mm."]),
        **kw,
    )


MK = [("M10", "opening, body, top edge, printed field"), ("M8r", "height and bevel")]
mixer_key(
    "key_colorfx",
    "SOUND COLOR FX key",
    "DAC3370, DAC3371",
    "#f1f1f6",
    MK
    + [("B16", "on a real unit"), ("FLAT", "lit, from above"), ("C_MIX", "close up"), ("SV8", "the pairs in the exploded view")],
    extra=[tile(7.69, 4.2, 1.5, r=0.25)],
    glow=0.5,
    look=dict(light="#ffffff"),
    material="clear plastic with a black printed top",
    colour="#f1f1f6 lit, clear grey off",
    finish="frosted sides, smooth black print",
    light=dict(colour="#f1f1ff", where="sides and bevel glow; the letters shine through the black top", letters="#ffffff"),
    detail=[
        "Black printed field 7.69 x 4.20 mm with the name left open.",
        "D.ECHO and PITCH in one pair, NOISE and FILTER in the other.",
    ],
)
mixer_key(
    "key_beat",
    "BEAT key, one of a pair",
    "DAC3372",
    "#131315",
    MK + [("B18", "on a real unit"), ("FLAT", "from above"), ("C_MIX", "close up")],
    look=dict(style="rubber"),
    material="ABS plastic",
    colour="#131315",
    finish="satin black",
    detail=["White triangle printed on the top; not lit."],
)
mixer_key(
    "key_cue_phones",
    "Headphones CUE key, one of a pair",
    "DAC3415",
    "#f39a1c",
    MK + [("B16", "on a real unit"), ("FLAT", "lit orange, dark figures"), ("C_MIX", "close up")],
    glow=0.7,
    look=dict(style="lit_full"),
    material="milky see-through plastic",
    colour="#f39a1c lit, milky white off",
    finish="satin",
    light=dict(colour=AMBER, where="the whole key glows; the figure stays dark", letters=INK),
    detail=["Dark figure 1 or 2 printed on the top."],
)

LEDY, LEDP = 141.505, 6.503


def meter(id, name, w, cols, number, refs):
    masks = [
        dict(box=[1.35, g, 0.05], at=[x, round(LEDY - 166.19 + LEDP * i + d, 3), -0.2], colour="#050506")
        for x in cols
        for i in range(9)
        for d, g in ((-1.085, 0.32), (0.035, 0.31), (1.115, 0.26))
    ]
    P.part(
        id,
        name,
        "lens",
        dict(w=m10(w, "outline"), d=m10(73.09, "outline"), h=est(0.05, "looks level with the panel", 0.2)),
        dims=dict(
            opening_w=m10(w, "outline"),
            opening_d=m10(73.09, "outline"),
            opening_corner_r=m10(0.4, "outline", 0.15),
            plate_h=est(1.5, "as the window of the screen", 0.5),
            leds_below_window_top=est(0.35, "seen from the side the bars lie just behind the surface", 0.3),
            led_columns=[m10(round(x, 2), "from the middle of the window") for x in cols],
            led_w=m10(1.03, "one piece of a bar"),
            led_piece_d=[m10(0.96), m10(0.80), m10(0.80), m10(0.96)],
            led_piece_y=[m10(0.0), m10(1.28), m10(2.39), m10(3.45)],
            group_pitch=m10(6.503, "nine groups"),
        ),
        look=dict(type="led_meter", style="gloss window"),
        profile=solids(
            dict(box=[w - 0.06, 73.03, 0.1], at=[0, 0, -1.6], colour="#050506"),
            dict(box=[w - 0.06, 73.03, 1.55], r=0.4, at=[0, 0, -1.5], colour="#0a0a0c", alpha=0.25),
            *masks,
            src="M10",
            tol=0.2,
            base="height 0 = top face",
        ),
        light=dict(colour="red, orange, green", count=9 * len(cols)),
        material="smoked acrylic",
        colour="#060607",
        finish="mirror gloss, a thin bright line round it",
        maker_part=number,
        refs=refs,
        detail=[
            "Nine lights in each column: one red (12), four orange (9, 6, 3, 0), four green (-6, -12, -18, -24).",
            "Every light is cut into four short pieces by three thin dark lines.",
            "Unlit bars look dark grey behind the gloss.",
        ],
        build=[
            "Gloss window level with the panel.",
            "Behind it nine lights for each column.",
            "Mask with three thin lines over every light.",
        ],
        unknown=["how far the lights lie behind the glass"],
    )


meter(
    "meter_channel",
    "Level meter window of both channels",
    15.78,
    (308.285 - 312.5, 316.71 - 312.5),
    "DAH3221",
    [("M10", "outline and every bar"), ("FLAT", "all bars lit"), ("B14", "on a real unit"), ("SV9", "part number")],
)
meter(
    "meter_master",
    "Level meter window, MASTER",
    23.39,
    (366.455 - 372.5, 378.49 - 372.5),
    "DAH3220",
    [("M10", "outline and every bar"), ("FLAT", "all bars lit"), ("B14", "on a real unit"), ("SV9", "part number")],
)
P.part(
    "logo_plate",
    "Plate for the maker logo",
    "panel",
    dict(
        w=m10(61.26, "x 281.87 to 343.13"), d=m10(15.46, "y 301.45 to 316.91"), h=est(0.4, "its edge shows as a fine line", 0.4)
    ),
    dims=dict(corner_r=est(0.8, "seen on the render", 0.3)),
    profile=solids(
        dict(box=[61.26, 15.46, 1.6], r=0.8, at=[0, 0, -1.55], bevel=0.15), src="M10+FLAT", tol=0.3, base="height 0 = top face"
    ),
    look=dict(type="plate"),
    material="plastic plate, glued on (est)",
    colour="#0a0a0b",
    finish="gloss black",
    maker_part="DAH3223",
    refs=[("M10", "outline"), ("SV9", "part number"), ("FLAT", "from above"), ("B14", "on a real unit")],
    detail=["Carries the maker logo in white; leave it blank or use an own word."],
    build=["Thin plate with a fine edge, almost level with the panel."],
    unknown=["how far it stands above the panel"],
)

MX = "mixer"
MP = "mixer.face"


def sw(id, x, y, step, name, **kw):
    P.place("switch_well", id + "_well", *at(x, y, "middle of the window"), H, parent=MP)
    P.put("slide_switch", id, at(round(x + step * 3.0, 2), y, "one of its three places, 3.0 apart"), MX, name, positions=3, **kw)


sw(
    "mixer.aux_input",
    252.5,
    115.99,
    0,
    "AUX input: off, line, portable",
    label="LINE",
    sublabel="OFF PORTABLE",
    group_label="AUX",
    manual_ref="AUX LINE/PORTABLE",
)
P.put(
    "knob_level",
    "mixer.aux_trim",
    at(252.5, 139.2),
    MX,
    "AUX trim",
    label="TRIM",
    group_label="AUX",
    scale=dict(dots=9, r_mm=9.5),
    manual_ref="AUX TRIM",
)
for i, x, y, t in (
    ("decho", 245.32, 199.49, "D.ECHO"),
    ("pitch", 259.80, 199.49, "PITCH"),
    ("noise", 245.32, 219.48, "NOISE"),
    ("filter", 259.80, 219.48, "FILTER"),
):
    P.put(
        "key_colorfx",
        f"mixer.color_{i}",
        at(x, y),
        MX,
        f"Sound colour effect: {t}",
        cap_text=t,
        group_label="SOUND COLOR FX",
        light="#f1f1ff",
        manual_ref="SOUND COLOR FX",
    )
P.put(
    "knob_eq",
    "mixer.phones_mix",
    at(252.55, 252.10),
    MX,
    "Headphones mixing: cue to master",
    label="MIXING",
    group_label="HEADPHONES",
    scale=dict(dots=8, r_mm=9.5),
    manual_ref="HEADPHONES MIXING",
)
P.put(
    "knob_eq",
    "mixer.phones_level",
    at(252.5, 279.99),
    MX,
    "Headphones level",
    label="LEVEL",
    group_label="HEADPHONES",
    scale=dict(dots=9, r_mm=9.5),
    manual_ref="HEADPHONES LEVEL",
)
for i, x in ((1, 245.25), (2, 259.75)):
    P.put(
        "key_cue_phones",
        f"mixer.cue_{i}",
        at(x, 304.98),
        MX,
        f"Headphones cue, channel {i}",
        cap_text=str(i),
        label="CUE",
        group_label="HEADPHONES",
        light=AMBER,
        manual_ref="HEADPHONES CUE",
    )
for c, x in ((1, 292.5), (2, 332.49)):
    P.put(
        "knob_trim",
        f"mixer.trim_{c}",
        at(x, 113.69),
        MX,
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(dots=9, r_mm=8.5),
        manual_ref="TRIM",
    )
    for i, y, t in (("hi", 139.2, "HI"), ("mid", 165.84, "MID"), ("low", 192.64, "LOW")):
        P.put(
            "knob_eq",
            f"mixer.{i}_{c}",
            at(x, y),
            MX,
            f"{t}, channel {c}",
            label=t,
            group_label="EQ/ ISO",
            scale=dict(dots=8, r_mm=9.5),
            manual_ref="EQ/ISO (HI, MID, LOW)",
        )
    P.put(
        "knob_color",
        f"mixer.color_{c}",
        at(x, 219.52),
        MX,
        f"Colour effect amount, channel {c}",
        label="COLOR",
        scale=dict(r_mm=9.75),
        manual_ref="COLOR",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (m10(x, "column of the slot"), photo(273.99, "FLAT", "shown at 5 of 10", 0.3)),
        MX,
        f"Channel fader {c}",
        label=str(c),
        slot=dict(x=x, y0=248.49, y1=299.47, w=3.0),
        scale=dict(
            x0=round(x - 13.02, 2),
            x1=round(x + 13.04, 2),
            y0=251.99,
            y1=295.99,
            ticks=11,
            major_every=10,
            line_mm=0.35,
            major_line_mm=1.0,
        ),
        manual_ref="channel fader",
    )
LEDS = dict(y0=LEDY, count=9, pitch=LEDP, w=1.03, d=4.41, shape="rect", colors=["#ff2a22"] + ["#ffa51f"] * 4 + ["#7fe01a"] * 4)
P.put(
    "meter_channel",
    "mixer.meter_channels",
    at(312.5, 166.19),
    MX,
    "Level of channels 1 and 2",
    label="CH1",
    sublabel="CH2",
    leds=dict(LEDS, columns=[308.285, 316.71]),
    manual_ref="channel level indicator",
)
P.put(
    "meter_master",
    "mixer.meter_master",
    at(372.5, 166.19),
    MX,
    "Master level",
    label="MASTER",
    sublabel="CLIP",
    leds=dict(LEDS, columns=[366.455, 378.49]),
    manual_ref="master level indicator",
)
P.put(
    "knob_level",
    "mixer.master_level",
    at(372.44, 116.0),
    MX,
    "Master level",
    label="LEVEL",
    group_label="MASTER",
    scale=dict(dots=8, r_mm=9.5),
    manual_ref="MASTER LEVEL",
)
for i, x, t, u in (("minus", 365.25, "arrow_left", "AUTO"), ("plus", 379.75, "arrow_right", "TAP")):
    P.put(
        "key_beat",
        f"mixer.beat_{i}",
        at(x, 219.49),
        MX,
        "Beat fraction " + ("down, automatic tempo with shift" if i == "minus" else "up, tap tempo with shift"),
        cap_icon=t,
        label="BEAT",
        sublabel=u,
        group_label="BEAT FX",
        manual_ref="BEAT",
    )
sw(
    "mixer.fx_type",
    372.5,
    241.5,
    1,
    "Beat effect: echo, reverb, flanger",
    label="REVERB",
    sublabel="ECHO FLANGER",
    group_label="BEAT FX",
    manual_ref="effect type switch",
)
sw(
    "mixer.fx_channel",
    372.5,
    259.5,
    1,
    "Beat effect on channel 1, 2 or master",
    label="MASTER",
    sublabel="1 2",
    group_label="BEAT FX",
    manual_ref="effect channel switch",
)
P.put(
    "knob_eq",
    "mixer.fx_depth",
    at(372.49, 282.49),
    MX,
    "Beat effect level and depth",
    label="LEVEL/DEPTH",
    group_label="BEAT FX",
    scale=dict(dots=8, r_mm=9.5),
    manual_ref="LEVEL/DEPTH",
)
P.place("rim_loop", "mixer.fx_onoff_rim", *at(372.49, 311.49), H, parent=MP)
P.put(
    "key_onoff",
    "mixer.fx_onoff",
    at(372.49, 311.49),
    MX,
    "Beat effect on and off",
    label="ON/OFF",
    group_label="BEAT FX",
    light=BLUE,
    manual_ref="BEAT FX ON/OFF",
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (photo(312.5, "FLAT", "shown in the middle", 0.3), m10(330.98, "slot")),
    MX,
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=330.98, x0=287.1, x1=337.4, w=3.0),
    scale=dict(x0=292.5, x1=332.5, y0=318.77, y1=343.19, ticks=11, major_every=10, line_mm=0.5, major_line_mm=1.0),
    manual_ref="crossfader",
)
P.place("logo_plate", "mixer.logo_plate", *at(312.5, 309.18), H, parent=MP)

# ==== MIC strip and USB strip =============================================================================================
P.part(
    "mic_switch_frame",
    "Frame of the MIC switch in the gloss plate",
    "ring",
    dict(w=m10(25.0, "flush part", 0.15), d=m10(15.0, "flush part", 0.15), h=est(3.0, "hollow 2 to 3 mm deep", 1)),
    dims=dict(
        opening_w=m10(25.6, "hole in the gloss plate"),
        opening_d=m10(15.6, "hole in the gloss plate"),
        opening_corner_r=m10(2.9, "hole in the gloss plate"),
        inner_line_w=m10(23.0, "inner line"),
        inner_line_d=m10(13.0, "inner line"),
        inner_line_r=m10(1.6),
        window_w=m10(17.78),
        window_d=m10(7.58),
        window_r=m10(1.5),
    ),
    profile=solids(
        dict(inset=[[0, -3.0], [0, -0.1], [0.1, 0]], w=25.0, d=15.0, r=2.6),
        dict(inset=[[2.6, -2.4], [2.6, -1.0], [1.0, -0.8], [0.9, 0], [0.9, 0.5]], w=25.0, d=15.0, r=2.6, cut=True),
        dict(box=[23.0, 13.0, 2.2], r=1.6, at=[0, 0, -3.0]),
        dict(box=[17.78, 7.58, 6], r=1.5, at=[0, 0, -2.4], cut=True),
        src="M10",
        tol=0.4,
        base="height 0 = top face",
    ),
    look=dict(type="bezel"),
    material="ABS plastic, part of the control panel",
    colour="#141415",
    finish="fine matt grain",
    maker_part="DNK6771",
    refs=[("M10", "four lines round the switch"), ("B20", "on a real unit"), ("U_MIC", "on a used unit"), ("FLAT", "from above")],
    detail=["A framed island of the control panel stands in the hole of the gloss plate, with a thin gap round it."],
    build=["Rounded frame, level with the plate.", "Pocket for the switch in its middle."],
    unknown=["depths"],
)
P.place("mic_switch_frame", "mic.switch_frame", *at(31.51, 60.0, "middle of the window"), H, parent="mic.plate")
P.put(
    "slide_switch",
    "mic.switch",
    at(28.51, 60.0, "drawn in its left place"),
    "mic",
    "Microphone: off, on, talk over",
    label="ON",
    sublabel="OFF TALK OVER",
    group_label="MIC",
    positions=3,
    manual_ref="MIC ON/OFF/TALK OVER",
)
P.part(
    "talkover_led",
    "TALK OVER light",
    "led",
    dict(w=m10(1.33, "outline"), d=m10(3.04, "outline"), h=est(0.05, "looks level with the plate", 0.2)),
    profile=solids(
        dict(box=[1.33, 3.04, 1.0], r=0.3, at=[0, 0, -0.95], colour="#d8d8d8", glow=0.2), src="M10", base="height 0 = top face"
    ),
    look=dict(type="led", style="bar"),
    material="clear light guide",
    colour="#d8d8d8",
    light=dict(colour="#ff8a1e", where="whole face; colour not proved"),
    finish="smooth",
    refs=[("M10", "outline"), ("M11", "part list: TALK OVER indicator"), ("B20", "unlit on a real unit")],
    build=["Small window level with the plate."],
    unknown=["colour when lit"],
)
P.put(
    "talkover_led",
    "mic.talkover_light",
    at(45.31, 46.14),
    "mic",
    "Talk over light",
    label="TALK",
    sublabel="OVER",
    manual_ref="TALK OVER indicator",
)
for i, x, t in (("level", 64.50, "LEVEL"), ("low", 94.51, "LOW"), ("hi", 124.50, "HI")):
    P.put(
        "knob_mic",
        f"mic.{i}",
        at(x, 60.0),
        "mic",
        {"LEVEL": "Microphone level", "LOW": "Microphone EQ low", "HI": "Microphone EQ high"}[t],
        label=t,
        group_label="MIC" if i == "level" else "EQ",
        scale=dict(dots=8, r_mm=9.4),
        manual_ref=f"MIC {t}",
    )

P.part(
    "usb_door",
    "Frame and door of a USB slot",
    "socket",
    dict(w=m10(21.2, "frame"), d=m10(19.6, "frame"), h=photo(0.4, "B24", "the frame stands a little above the plate", 0.3)),
    dims=dict(
        frame_inner_w=m10(20.2),
        frame_inner_d=m10(18.6),
        opening_w=m10(20.2),
        opening_d=m10(18.6),
        opening_corner_r=m10(0.8, None, 0.2),
        slot_field_w=m10(18.8),
        slot_field_d=m10(17.2),
        flap_w=m10(17.18),
        flap_d=m10(11.59),
        flap_y=m10(-0.59, "middle of the flap behind the middle of the frame"),
        finger_cut_w=photo(9.0, "B24", "arc in the front edge of the flap", 1.0),
        finger_cut_d=photo(2.0, "B24", "arc", 0.5),
        flap_h=est(-1.2, "lies a little lower than the frame", 0.6),
    ),
    profile=solids(
        dict(inset=[[0, 0], [0, 0.25], [0.15, 0.4]], w=21.2, d=19.6, r=1.0),
        dict(box=[19.6, 18.0, 6], r=0.6, at=[0, 0, -3], cut=True),
        dict(box=[20.0, 18.4, 7], r=0.6, at=[0, 0, -7]),
        dict(inset=[[0.6, -6], [0.6, -1.2], [0, -0.2], [0, 1]], w=19.6, d=18.0, r=0.6, at=[0, 0, 0], cut=True),
        dict(box=[17.18, 11.59, 1.0], r=0.4, at=[0, -0.59, -2.2], bevel=0.2, colour="#1b1b1d"),
        dict(cyl=[14.0, 4], at=[0, 10.2, -3], cut=True),
        dict(box=[17.6, 16.0, 0.4], r=0.4, at=[0, 0, -6.2], colour="#050506"),
        src="M10+B24",
        tol=0.5,
        base="height 0 = surface of the gloss plate",
    ),
    look=dict(type="socket", style="usb_a door"),
    material="ABS plastic",
    colour="#101012",
    finish="satin black, thin shining edges",
    motion=dict(kind="hinge", axis="x", range_deg=est(90, "swings down into the slot when a stick is pushed in", 20)),
    maker_part="DNK6497, DNK6710, DKB1118",
    refs=[
        ("M10", "frame, field and flap"),
        ("B24", "closed door and a stick in place on a real unit"),
        ("C_USB", "both slots with sticks"),
        ("STICK", "stick standing upright"),
        ("SV9", "door, holder and socket"),
    ],
    detail=[
        "Upright USB type A socket below a spring door: the stick stands straight up out of the panel.",
        "The flap hinges at the rear and has an arched finger cut in its front edge.",
        "The open socket is 12 x 4.5 mm (USB type A standard); its place under the door cannot be seen.",
    ],
    build=[
        "Frame with a thin shining edge.",
        "Dark pocket with a flap 1.2 mm below the surface.",
        "Arched cut in the front edge of the flap.",
    ],
    unknown=["depth of the pocket", "place of the metal socket under the door"],
    standard="USB type A",
)
fade = lambda x0, s: [
    dict(cyl=[d, 0.06], at=[round(x0 + s * (0.42 + 0.62 * i), 3), y, -0.01], colour="#cfcfd2", glow=0.15)
    for i, d in enumerate((0.42, 0.34, 0.26))
    for y in (-0.5, 0, 0.5)
]
P.part(
    "usb_light",
    "Light bar of a USB slot",
    "led",
    dict(w=m10(12.98, "with the dotted ends"), d=m10(1.53, "outline"), h=est(0.05, "printed window, level with the plate", 0.1)),
    dims=dict(solid_w=photo(9.2, "B24", "full part between the dotted ends", 0.6)),
    profile=solids(
        dict(box=[9.2, 1.53, 1.0], at=[0, 0, -0.95], colour="#cfcfd2", glow=0.15),
        *fade(4.6, 1),
        *fade(-4.6, -1),
        src="M10+B24",
        tol=0.3,
        base="height 0 = surface of the gloss plate",
    ),
    look=dict(type="led", style="bar"),
    material="window in the print of the gloss plate, diffuser behind it",
    colour="#cfcfd2",
    finish="smooth",
    light=dict(colour=RED, where="whole bar; it fades out in dots at both ends"),
    refs=[("M10", "bar and dots"), ("B24", "one lit red, one unlit"), ("JOGUSB", "both lit red")],
    detail=[
        "Unlit it is light grey; it glows or blinks red while the stick is in use.",
        "Both ends dissolve into rows of small dots.",
    ],
    build=["Flat bar 9.2 mm wide.", "Rows of shrinking dots at both ends."],
)
for k, x in ((1, 516.49), (2, 559.99)):
    P.put(
        "usb_door", f"usb.slot_{k}", at(x, 57.0), "usb", f"USB {k} slot", label="USB", sublabel=str(k), manual_ref=f"USB {k} slot"
    )
    P.put("usb_light", f"usb.light_{k}", at(x, 71.70), "usb", f"USB {k} light", manual_ref=f"USB {k} indicator")
    P.put(
        "key_memory",
        f"usb.stop_{k}",
        at(x - 0.02, 84.0),
        "usb",
        f"USB {k} stop, hold before taking the stick out",
        label=f"USB{k} STOP",
        manual_ref=f"USB{k} STOP",
    )
P.put(
    "key_master_tempo",
    "usb.master_rec",
    at(597.47, 57.0),
    "usb",
    "Record the master on a stick",
    label="MASTER REC",
    sublabel="WAKE UP",
    light=RED,
    manual_ref="MASTER REC",
)
P.put("key_tempo_range", "usb.track_mark", at(597.47, 84.0), "usb", "Track mark", label="TRACK MARK", manual_ref="TRACK MARK")
# ==== everything else goes above this line ================================================================================
sys.exit(0 if P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
