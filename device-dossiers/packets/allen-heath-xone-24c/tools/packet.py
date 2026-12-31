"""Allen & Heath Xone:24C packet. Run from the packet folder:
     MEASURE_KIT=/home/user/kit-allen-heath-xone-24c /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-24c/ (links and checksums are in sources.json).
Sister: allen-heath-xone-24 (same case, knobs, keys, caps, sockets; no USB). The same physical piece has the same part id in both.

Axes: x from the left side, y from the rear wall toward the player, z up from the desk.
How it was measured: the user guide links the maker's own vector drawings of the top, rear, front and left side. They are true 1:1 (96 units per
inch: case 190.00 x 300.00 x 82.00, screws at 30.00 / 160.00 mm), so places and print come from them. The real unit was measured by itself on 5 straight
maker photos (one camera solution, 0.3 px) and 9 Thomann photos at 3,000 px; 77 pieces of the top agree with the drawing to 0.1 mm. Sizes and
side outlines of the pieces come from the photos, because the drawing simplifies knobs, small screws and the cable clip."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-24c"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source(
    "TOPD",
    "allen-heath_39973564710929.svg",
    title="Xone:24C user guide: vector drawing of the top, 1:1 with 190 / 300 / 314 mm dimensions",
    tag="drw",
    tol=0.1,
)
P.source(
    "REARD",
    "allen-heath_39973551121297.svg",
    title="Xone:24C user guide: vector drawing of the rear, 1:1 with 84 / 108 mm dimensions",
    tag="drw",
    tol=0.1,
)
P.source(
    "FRONTD",
    "allen-heath_39973564713489.svg",
    title="Xone:24C user guide: vector drawing of the front, 1:1, feet 130 mm apart",
    tag="drw",
    tol=0.1,
)
P.source(
    "LEFTD",
    "allen-heath_39973564714769.svg",
    title="Xone:24C user guide: vector drawing of the left side, 1:1, feet 240 mm apart",
    tag="drw",
    tol=0.1,
)
P.source("LINED", "allen-heath_39836295670033.png", title="Xone:24C user guide: line drawing of the top panel")
P.source(
    "GUIDE",
    "XONE-24C_ALLEN---HEATH_me.pdf",
    title="Xone:24C user guide, issue 2 (37 pages): functions, item numbers, light colours, specifications",
)
A = "allen-heath_Xone24C-"
P.source(
    "TOP",
    A + "Top-inc-Master-Insert-Shorting-Plugs-scaled.jpg",
    title="Maker studio photo, straight from above, 2560 px",
    tag="photo",
    tol=0.15,
)
P.source("FRONT", A + "Front-scaled.jpg", title="Maker studio photo, straight front, 2560 px", tag="photo", tol=0.15)
P.source("REAR", A + "Rear-scaled.jpg", title="Maker studio photo, straight rear, 2560 px", tag="photo", tol=0.2)
P.source("LEFT", A + "Left-scaled.jpg", title="Maker studio photo, straight left side, 2560 px", tag="photo", tol=0.15)
P.source("RIGHT", A + "Right-scaled.jpg", title="Maker studio photo, straight right side, 2560 px", tag="photo", tol=0.15)
P.source(
    "K3",
    A + "LeftAngle-with-two-XoneK3-scaled.jpg",
    title="Maker photo from the front left with two controllers beside it",
    tag="photo",
    tol=0.3,
)
P.source("HDR", "allen-heath_Xone-24C-Header-2.jpg", title="Maker photo in blue light from the front left", tag="photo", tol=0.3)
for k, n, what in (
    ("T_TOP", 20815226, "straight from above"),
    ("T_BOT", 20815213, "straight from below"),
    ("T_FRONT", 20815166, "straight front"),
    ("T_REAR", 20815168, "straight rear"),
    ("T_LEFT", 20815173, "straight left side"),
    ("T_FL", 20815178, "from the front left"),
    ("T_FR", 20815179, "from the front right"),
    ("T_BACK", 20815181, "from behind and above"),
    ("T_HIGH", 20815206, "from the front, high"),
    ("T_BOX", 20815208, "switched off, with power supply, mains cable and shorting plugs"),
    ("T_CORNER", 20815167, "close-up: front right corner"),
    ("T_METER", 20815174, "close-up: meter and knobs"),
    ("T_KEYS", 20815207, "close-up: lit keys"),
):
    P.source(k, f"thomann_{n}.jpg", title=f"Thomann studio photo at 3,000 px, {what}", tag="photo", tol=0.3)
S_ = "https://support.allen-heath.com/hc/"
P.source(
    "ARTICLE",
    url=S_ + "en-gb/articles/39821017822865-Xone-24C-User-Guide",
    title="The same user guide as a web article (the page turns our tool away, its drawings open)",
    kind="page",
)
P.source("PRODUCT", url="https://www.allen-heath.com/hardware/xone-series/xone24c/", title="Maker product page", kind="page")
P.source(
    "SHOP",
    url="https://www.thomann.de/de/allen_heath_xone_24c.htm",
    title="Thomann product page with 13 own studio photos",
    kind="page",
)
NTK = "https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf"
P.source("NTKM", url=NTK + "#page=19", title="Neutrik connector guide p.19: XLR male, A series", kind="page")
P.source("NTKC", url=NTK + "#page=26", title="Neutrik connector guide p.26: combo socket NCJ6FA, A series", kind="page")
P.source("NTKX", url=NTK + "#page=32", title="Neutrik connector guide p.32: panel cut-outs, A series", kind="page")
P.source(
    "PJRAS",
    url="https://raw.githubusercontent.com/tbdtechpro/tbd-kicad/HEAD/tools/build_models.py",
    title="Switchcraft Bulletin 535 p.3 (PJRAS2X2S01), transcribed: block of four RCA sockets",
    kind="page",
)
P.source(
    "USBC",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_USB.pretty/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.kicad_mod",
    title="USB-C receptacle: opening 8.34 x 2.56, shell 8.94 x 3.16",
    kind="page",
)
P.source(
    "WROCK",
    url="https://www.we-online.com/catalog/datasheet/471016264142.pdf",
    title="Wurth WS-RSTV rocker switch, 13 x 19 mm cut-out: data sheet",
    kind="page",
)
P.source(
    "DCJ",
    url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Connector_BarrelJack.3dshapes/BarrelJack_Horizontal.step",
    title="DC barrel jack 5.5 mm, sizes of the common type",
    kind="page",
)
P.source(
    "NMJ2",
    url="https://images.static-thomann.de/pics/atg/atgdata/file/diagram/248565_zeichnung.pdf",
    title="Neutrik NMJ2HC-S drawing: 6.35 mm socket with a hexagon ferrule nut",
    kind="page",
)
P.source(
    "LUMB",
    url="https://downloads.lumberg.com/datenblaetter/en/1503_09.pdf",
    title="Lumberg 1503 09 data sheet: 3.5 mm socket with a 6 mm bush",
    kind="page",
)
P.source(
    "ISO81",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581 table 1: countersunk screw with hexalobular socket",
    kind="page",
)
P.source(
    "ISO83",
    url="https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
    title="ISO 14583 table 1: pan head screw with hexalobular socket",
    kind="page",
)
P.source(
    "INNO",
    url="http://www.innofader.com/fitting.php",
    title="Innofader fitting page: body 77.5 x 13 x 45 mm, screws 65 mm apart, stem 8 mm",
    kind="page",
)
P.source(
    "INNOM",
    url="https://www.innofader.com/products.php?id=33",
    title="Mini Innofader product page: photo of the fader",
    kind="page",
)
P.source(
    "POT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK097_Single_Horizontal.kicad_mod",
    title="9 mm pot with M7 bushing: footprint sizes",
    kind="page",
)
P.source(
    "RS60",
    url="https://tech.alpsalpine.com/e/products/detail/RS6011YA9A07/",
    title="Alps slide pot RS60 series: slim steel body with two rails",
    kind="page",
)
P.source(
    "CKOS",
    url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Button_Switch_THT.3dshapes/SW_E-Switch_EG1224_SPDT_Angled.step",
    title="Slide switch of the same class (E-Switch EG1224)",
    kind="page",
)
P.source(
    "DIN464",
    url="https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    title="DIN 464 knurled thumb screw M4: data sheet",
    kind="page",
)
P.source(
    "GNDA",
    url=S_ + "en-gb/articles/4403375023377-Xone-Replacement-Ground-Terminal-Screw-Nut",
    title="Allen & Heath: replacement ground terminal screw",
    kind="page",
)
P.source(
    "BUMPON",
    url="https://multimedia.3m.com/mws/media/1994157O/3m-bumpon-protective-products-brochure-english.pdf",
    title="3M Bumpon brochure: SJ5744 19.1 x 4.1 mm, the nearest standard foot",
    kind="page",
)

T, RT = P.drawing("work/print-top.json", "TOPD"), P.drawing(
    "work/print-rear.json", "REARD"
)  # every printed word: box of its letters
S = P.drawing("work/top-photo.json", "TOP")  # 77 pieces of the top snapped on the maker's photo, without the drawing
d = lambda v, how="1:1 drawing", src="TOPD", tol=0.1: drw(v, src, how, tol)
WHITE, INK = "#f2f2f0", "#101012"

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(190, "GUIDE", "p.31, weights and dimensions: 190 x 314 x 108 mm", 0.1), drw(
    300, "TOPD", "dimension line; the case is 190.00 x 300.00 on the four drawings", 0.1
)
FOOT = drw(4.2, "FRONTD", "foot; 4.15 on the solved photos", 0.1)
H = drw(88.2, "LEFTD", "foot 4.2 + pan 82.0 + plate 2.0; the solved photos say 88.09", 0.1)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:24C",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=pub(2025, "PRODUCT", "launched in August 2025"),
    status="current",
    naming='Show as "in the style of a 2-channel DJ mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.8, "TOPD", "corner of the plate", 0.1),
    published=dict(
        width_mm=W,
        depth_mm=pub(314, "GUIDE", "with the earth post and the headphone nut"),
        height_mm=pub(108, "GUIDE", "with knobs and feet"),
        weight_kg=pub(2.8, "GUIDE", "2.8 kg; packed 210 x 310 x 400 mm, 4 kg"),
    ),
    measured=dict(
        pan_height_mm=drw(82.0, "REARD", "pan alone", 0.05),
        plate_top_above_pan_bottom_mm=photo(
            83.93, "FRONT+REAR+LEFT+RIGHT", "one solution of the five straight photos; 84.00 on the drawing", 0.1
        ),
        overall_height_mm=photo(106.6, "LEFT+RIGHT+FRONT", "top of the tall knobs above the desk; 107.5 on the drawing", 0.2),
    ),
    feet=dict(count=4, dia_mm=20.5, centres_mm=[[30, 30], [160, 30], [30, 270], [160, 270]]),
    engine=dict(
        body_color="#1a1a1c", face_color="#1b1b1d", top_color="#212123", legend_color=WHITE, top_roughness=0.55, top_metalness=0.0
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm",
        finish="black powder coat, very fine grain, satin",
        color="#212123",
        src="TOP",
    ),
    dict(
        part="pan",
        material="folded steel sheet 1.2 mm",
        finish="black powder coat with a leather-like fine texture, satin",
        color="#1a1a1c",
        src="LEFT",
    ),
]
P.specs = dict(
    power="external supply 100-240 V, DC 12 V 4 A (supply label: 12.0 V, 4.16 A, 50 W); the mixer takes 35 W at most",
    weight_kg=2.8,
    channels="2 stereo + 1 mic / USB / aux",
    crossfader="mini Innofader, 45 mm, VCA",
    channel_faders="45 mm, dual rail, VCA",
    meter="2 x 12 LEDs, -25 to +12 dBu",
    usb="USB-C to the computer and two USB-C hub sockets, 7.5 W each; 6 in / 6 out, 24 bit / 96 kHz",
    unpacked="190 x 314 x 108 mm",
    packed="310 x 400 x 210 mm, 4 kg",
)
P.io = [
    dict(panel="rear", what="DC 12 V input", count=1),
    dict(panel="rear", what="USB-C to the computer (white field)", count=1),
    dict(panel="rear", what="USB-C hub sockets 1 and 2", count=2),
    dict(panel="rear", what="MASTER out, XLR male", count=2),
    dict(panel="rear", what="channel 1 and 2 LINE and PHONO in, RCA pairs", count=4),
    dict(panel="rear", what="MASTER INSERT send and return, RCA pairs", count=2),
    dict(panel="rear", what="BOOTH and RECORD out, RCA pairs", count=2),
    dict(panel="rear", what="AUX in, RCA pair", count=1),
    dict(panel="rear", what="MIC in, XLR / 6.35 mm combo", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("width of the pan on the rear drawing", 190.00, 190, "GUIDE", 0.2)
P.check("depth: pan 300 + earth post 9.7 + headphone nut 4.7", 314.4, 314, "GUIDE", 0.3)
P.check("height with knobs, real unit", 106.6, 108, "GUIDE", 1.5)
P.check("plate top above the pan bottom, photos against the drawing", 83.93, 84.0, "LEFTD", 0.3)
P.check("crossfader screws apart (Innofader)", S["xscr_r"].x - S["xscr_l"].x, 65, "INNO", 0.5)
P.check("case screws apart across, photo against the drawing", S["scr7"].x - S["scr6"].x, 130.0, "TOPD", 0.2)
P.check("case screws apart in depth, photo against the drawing", S["scr6"].y - S["scr0"].y, 290.0, "TOPD", 0.2)
P.check("tenth meter bar from the first, photo against the drawing", S["seg_l9"].y - S["seg_l0"].y, 36.0, "TOPD", 0.5)


# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    """points of an arc; degrees from +x, counter-clockwise in the plane drawn"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def star(point, valley, n=72):
    """outline of a six-lobed (Torx) socket"""
    f = lambda t: (point + valley) / 4 + (point - valley) / 4 * math.cos(6 * t)
    return [[round(f(t) * math.cos(t), 3), round(f(t) * math.sin(t), 3)] for t in (2 * math.pi * i / n for i in range(n))]


def turn(q, deg):
    a = math.radians(deg)
    return [round(q[0] * math.cos(a) - q[1] * math.sin(a), 3), round(q[0] * math.sin(a) + q[1] * math.cos(a), 3)]


def hexagon(af, deg=0):
    r = af / 2 / math.cos(math.radians(30))
    return [
        [round(r * math.cos(math.radians(60 * k + deg)), 3), round(r * math.sin(math.radians(60 * k + deg)), 3)] for k in range(6)
    ]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


# ---- 4. case ---------------------------------------------------------------------------------------------------------------
# The pressed fields, as drawn: an outer line (radius 10) and an inner line 1.0 mm inside it (radius 9). t = distance from the outer line.
def front_field(t):
    r, tan30 = 10 - t, math.tan(math.radians(30))
    zc = 19.07 + 37 * tan30 + 10 / math.cos(math.radians(30))  # the 30 degree edge passes x 130, z 19.07
    pts = (
        arc(23, 27.2, r, 270, 180)
        + arc(23, 63.2, r, 180, 90)
        + arc(167, 63.2, r, 90, 0)
        + arc(167, zc, r, 0, -60)
        + arc(124.08, 27.2, r, -60, -90)
    )
    return [[round(x - 95, 3), round(z - 4.2, 3)] for x, z in pts]


def side_field(t):
    r = 10 - t
    left = arc(85.87, 27.2, r, -90, -45, 5) + arc(104.15, 17.2, 10 + t, 135, 90, 5)
    right = [[300 - y, z] for y, z in left]
    pts = arc(23, 27.2, r, 270, 180) + arc(23, 63.2, r, 180, 90) + arc(277, 63.2, r, 90, 0) + arc(277, 27.2, r, 0, -90)
    return [[round(y - 150, 3), round(z - 4.2, 3)] for y, z in pts + right + left[::-1]]


# the field in the underside, read off the photo from below; symmetric about x 95.15
half = [
    (58, 14.9),
    (54.5, 15.8),
    (51.6, 18.4),
    (50.3, 22),
    (50.2, 30),
    (49.1, 36),
    (45.4, 44),
    (41.0, 47.6),
    (33.5, 49.6),
    (24, 49.9),
    (18.7, 52),
    (14.4, 56),
    (13.2, 61),
    (13.2, 85),
    (14.6, 90.4),
    (18, 95),
    (21.8, 99),
    (23.2, 105),
    (23.2, 195),
    (21.8, 201),
    (19, 205),
    (14.6, 209.6),
    (13.3, 215),
    (13.3, 240),
    (14.6, 245),
    (19.5, 248.9),
    (24, 249.9),
    (33, 250.2),
    (41.5, 253.5),
    (47.4, 260),
    (50.2, 268),
    (50.4, 277),
    (52, 282.4),
    (55.4, 285.6),
    (60, 286.6),
]
under = [[round(x - 95, 2), round(y - 150, 2)] for x, y in half + [(190.3 - x, y) for x, y in half[::-1]]]
SINK = photo(0.95, "K3+HDR+LEFT", "depth of the pressed fields: 0.94 to 1.06 in front, 0.91 to 1.05 on the side", 0.1)
WALL = drw(1.2, "LEFTD", "end edge of the front and rear wall", 0.05)
hole = lambda dia, x, z, y: dict(
    cyl=[dia, 8], at=[x - 95, y - 4 if y > 0 else y + 4, z - 4.2], axis=[0, 1 if y > 0 else -1, 0], cut=True
)
square = lambda w, h_, x, z, r=0.2: dict(box=[w, h_, 8], at=[x - 95, -146, z - 4.2], axis=[0, -1, 0], r=r, cut=True)
RCA_AT = [
    (143.95, 70.6),
    (143.95, 56.6),
    (129.97, 70.6),
    (129.97, 56.6),
    (101.94, 70.6),
    (101.94, 56.6),
    (87.96, 70.6),
    (87.96, 56.6),
    (59.94, 70.6),
    (59.94, 56.6),
    (45.96, 70.6),
    (45.96, 56.6),
    (59.84, 35.9),
    (59.84, 21.9),
    (45.92, 35.9),
    (45.92, 21.9),
    (29.93, 35.9),
    (29.93, 21.9),
]
notch = lambda y: [dict(box=[2.0, 6, 3.4], at=[x, y, 78.7], cut=True) for x in (-73.7, 73.8)] + [
    dict(box=[147.4, 0.8, 1.8], at=[0, y * 150.2 / 150, 81.1], cut=True)
]
STEP = ((0.1, 0.24), (0.35, 0.48), (0.65, 0.72), (0.95, 0.95))  # the slope of the pressed step, in four thin steps
# one wall after the other, so that every cut meets one flat plate: rear wall with its holes, front wall, side walls, bottom
CASE = (
    [dict(box=[190, 1.2, 79.8], at=[0, -149.4, 2.2])]
    + [hole(10.7, x, z, -150) for x, z in RCA_AT]
    + [hole(22.6, 107.4, 27.9, -150), hole(22.6, 82.45, 27.9, -150), hole(22.7, 25.13, 64.6, -150)]
)
CASE += (
    [square(9.5, 3.7, x, 17.2, 1.3) for x in (157.96, 142.96, 127.96)]
    + [
        square(10.6, 10.5, 171.5, 20.4),
        square(6.1, 6.1, 115.84, 70.84),
        square(6.1, 6.1, 74.06, 70.84),
        square(13.2, 19.2, 173.4, 56.3),
    ]
    + notch(-150)
)
CASE += (
    [dict(box=[190, 1.2, 79.8], at=[0, 149.4, 2.2])]
    + [dict(pts=front_field(t), d=2 * dep, at=[0, 150, 0], cut=True) for t, dep in STEP]
    + [hole(9.0, 170.0, 21.9, 150), hole(6.4, 153.0, 16.4, 150)]
    + notch(150)
)
for sx in (-1, 1):  # the side walls stand between the end walls, an open seam of 0.8 mm at both ends
    CASE += [dict(box=[1.2, 296.0, 79.8], at=[sx * 94.4, 0, 2.2])] + [
        dict(pts=side_field(t), d=2 * dep, at=[sx * 95, 0, 0], turn=90, cut=True) for t, dep in STEP
    ]
    CASE += [dict(box=[6, 1.9, 3.4], at=[sx * 95, y, 78.7], cut=True) for y in (-134.2, 134.0)] + [
        dict(box=[0.8, 268, 1.8], at=[sx * 95.2, 0, 81.1], cut=True)
    ]
CASE += [
    dict(inset=[[1.7, 0], [0.86, 0.23], [0.23, 0.86], [0, 1.7], [0, 2.2]], w=190, d=300, r=0.3),
    dict(box=[187.6, 297.6, 3], at=[0, 0, 1.2], cut=True),
    dict(xy=under, h=1.9, at=[0, 0, -0.95], cut=True),
]
CASE += [
    dict(pts=front_field(-0.6), d=1.2, at=[0, 148.45, 0]),
    dict(pts=side_field(-0.6), d=1.2, at=[-93.45, 0, 0], turn=90),
    dict(pts=side_field(-0.6), d=1.2, at=[93.45, 0, 0], turn=90),
    dict(xy=under, h=1.2, at=[0, 0, 0.95]),
]  # the pressed-in sheet itself
seam = photo(0.8, "LEFT+RIGHT", "dark gap between the end walls and the side walls, y 1.5 to 1.9 and 298.1 to 298.9", 0.15)
P.part(
    "case_pan",
    "Folded steel pan: bottom, front, rear and both sides in one piece",
    "chassis",
    dict(w=W, d=D, h=drw(82, "REARD", "pan height", 0.05)),
    dims=dict(
        wall_t=WALL,
        corner_seam_w=seam,
        bottom_bend_r=drw(1.7, "REARD", "lower corners", 0.1),
        field_step=SINK,
        step_w=drw(1.0, "FRONTD", "from the outer to the inner line of the step", 0.05),
        field_outer_r=drw(10, "FRONTD", "outer line, all corners", 0.1),
        field_inner_r=drw(9, "FRONTD", "inner line, all corners", 0.1),
        front_field_x0=drw(13.0, "FRONTD", "outer line, left", 0.05),
        front_field_x1=drw(177.0, "FRONTD", "outer line, right", 0.05),
        field_z0=drw(17.2, "FRONTD", "outer line, below", 0.05),
        field_z1=drw(73.2, "FRONTD", "outer line, above", 0.05),
        front_slope_deg=drw(30, "FRONTD", "edge above the headphone sockets, from x 126.8 at z 17.2 to x 177 at z 46.2", 0.1),
        side_field_y0=drw(13.0, "LEFTD", "outer line, rear", 0.05),
        side_field_y1=drw(287.0, "LEFTD", "outer line, front", 0.05),
        side_lift_z=drw(27.2, "LEFTD", "outer line in the raised middle part", 0.05),
        side_lift_y0=drw(100.0, "LEFTD", "45 degree slope from y 90.0 to 100.0", 0.1),
        side_lift_y1=drw(200.0, "LEFTD", "45 degree slope from y 200.0 to 210.0", 0.1),
        relief_w=photo(
            2.0,
            "FRONT+REAR+LEFT+RIGHT",
            "eight notches in the top edge: front and rear x 21.3 and 168.8, sides y 15.8 and 284.0",
            0.15,
        ),
        relief_h=photo(3.3, "FRONT+REAR+LEFT+RIGHT", "from the plate down to z 82.9", 0.15),
        gap_under_plate_ends=photo(0.35, "FRONT+REAR+LEFT+RIGHT", "short wall ends outside the notches", 0.1),
        gap_under_plate_middle=photo(
            0.9, "FRONT+REAR+LEFT+RIGHT", "folded edge between the notches: soft bend, then the flange goes inward", 0.1
        ),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="bottom of the pan, 4.2 mm above the desk; x and y from the middle",
        c="drw",
        src="FRONTD+LEFTD+REARD",
        tol=0.15,
    ),
    material="folded steel sheet, 1.2 mm",
    colour="#1a1a1c",
    finish="black powder coat with a fine leather-like texture, satin",
    detail=[
        "The front, both sides and the bottom carry a flat field that is pressed INWARD by 0.95 mm: soft outer bend (radius 10 in plan), sharp inner edge 1.0 mm further in (radius 9). From above you see the lower step and not the upper one.",
        "Side field: in the middle its lower edge climbs 10 mm over two 45 degree slopes; the convex arcs have radius 10 outside and 9 inside, the hollow arcs 10 and 11 (same centres).",
        "Front field: the lower right corner is cut off by a 30 degree slope that leaves room for the headphone sockets.",
        "Bottom field: 73 wide at both ends, 166 to 164 wide in the two shoulders, 144 wide in the middle; it runs from y 15 to y 287.",
        "The front and rear walls run over the full width; behind their 1.2 mm edge an open seam 0.8 mm wide separates them from the side walls.",
        "The top edge is folded inward between two small notches on each wall.",
    ],
    refs=[
        ("FRONTD", "front field, 30 degree slope, corners"),
        ("LEFTD", "side field, wall edges"),
        ("REARD", "190 x 82, lower corner radius"),
        ("LEFT", "seams, notches and print on the real unit"),
        ("T_BOT", "bottom field, feet, standoffs, print"),
        ("T_CORNER", "sunk field from above: the lower step shows"),
        ("K3", "depth of the front and side field"),
    ],
    build=[
        "Fold the pan from 1.2 mm sheet: 190 x 300 x 82, outer bend radius 1.7 at the bottom.",
        "Leave the 0.8 mm corner seams open, front and rear wall outside.",
        "Press the four fields inward by 0.95 mm with a 1.0 mm wide sloping step.",
        "Fold the top edge inward and cut the eight 2.0 x 3.3 mm notches.",
        "Cut the socket holes of the rear and front wall (assembly.json gives the centres).",
    ],
    unknown=["inner flanges, circuit boards and their standoffs"],
)
PLATE_W, PLATE_D = drw(189.72, "TOPD", "outline of the plate; 189.4 to 189.7 on two photos", 0.15), drw(
    299.71, "TOPD", "outline of the plate; 299.4 to 300.0 on two photos", 0.2
)
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=PLATE_W, d=PLATE_D, h=drw(2.0, "LEFTD", "plate edge", 0.05), corner_r=drw(1.8, "TOPD", "corner", 0.1)),
    look=dict(type="plate"),
    dims=dict(
        edge_r=photo(0.4, "FRONT+LEFT", "light line on the upper edge", 0.2),
        overhang=drw(-0.14, "TOPD", "the plate stays 0.14 inside the pan all round", 0.05),
    ),
    material="steel sheet, 2 mm",
    colour="#212123",
    finish="black powder coat, very fine grain, satin; white screen print",
    detail=[
        "One flat plate, held by eight countersunk screws.",
        "Openings: six for slide switches, ten for lit keys, two for the meter strips, three LED holes, 17 pot shafts, two fader slits and one crossfader slit.",
    ],
    refs=[
        ("TOPD", "outline, openings and print"),
        ("LEFTD", "2.0 mm thick"),
        ("TOP", "the real unit from above"),
        ("T_TOP", "a second real unit from above"),
        ("LINED", "line drawing"),
    ],
    build=[
        "Flat plate 189.72 x 299.71 x 2 with 1.8 mm corner radius.",
        "Cut every opening from assembly.json, countersink the screw holes.",
        "Screen print in warm white.",
    ],
    unknown=["steel or aluminium"],
)
FT = [
    [4.0, 0.0],
    [4.9, 0.0],
    [5.0, 0.45],
    [5.6, 0.45],
    [5.7, 0.0],
    [6.5, 0.0],
    [6.6, 0.45],
    [7.2, 0.45],
    [7.3, 0.0],
    [8.6, 0.0],
    [9.2, 0.2],
    [9.6, 0.7],
    [9.75, 1.2],
    [10.25, 4.2],
    [4.0, 4.2],
    [4.0, 0.0],
]
P.part(
    "foot",
    "Rubber foot with a black push rivet in the middle",
    "foot",
    dict(dia=photo(20.5, "FRONT+REAR+LEFT+RIGHT", "at the pan, 20.2 to 20.8 on four photos; 21.0 drawn", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        bottom_dia=photo(19.5, "FRONT+LEFT", "where the lower edge begins to round; 20.0 drawn", 0.3),
        edge_r=photo(1.1, "FRONT+LEFT", "lower edge", 0.2),
        hole_dia=photo(8.0, "T_BOT", "hole in the middle", 0.4),
        rivet_dia=photo(6.5, "T_BOT", "glossy domed head", 0.3),
        groove_radii=photo(6.9, "T_BOT", "outer of two ring grooves; the inner one has radius 5.3", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=FT, colour="#141415"),
            dict(
                rz=[[0, 4.2], [4.0, 4.2], [4.0, 3.4], [3.25, 3.0], [3.2, 2.4], [2.6, 1.7], [1.5, 1.2], [0, 1.0]][::-1],
                colour="#060607",
            ),
        ],
        base="desk",
        c="photo",
        src="FRONT+LEFT+T_BOT",
        tol=0.3,
    ),
    material="rubber",
    colour="#141415",
    finish="matt; the rivet head is glossy",
    detail=[
        "Leans in from 20.5 at the pan to 19.5 near the desk, then a soft edge.",
        "The underside has a flat outer ring and two ring grooves round the hole of the rivet.",
    ],
    refs=[
        ("FRONTD", "4.2 high, 130 apart"),
        ("LEFTD", "240 apart"),
        ("T_BOT", "all four from below"),
        ("FRONT", "side view"),
        ("BUMPON", "nearest standard foot"),
    ],
    build=[
        "Turn the outline with its two grooves.",
        "Set a domed rivet head 6.5 mm wide into the hole, about 1 mm above the desk.",
    ],
    unknown=["depth of the grooves"],
)
P.part(
    "standoff_head",
    "Hexagon head of a press-in standoff, flush in the bottom",
    "screw",
    dict(dia=photo(7.5, "T_BOT", "across corners", 0.3), h=est(0.2, "nearly flush; only its edge shows", 0.15)),
    look=dict(type="nut"),
    dims=dict(across_flats=photo(6.5, "T_BOT", "six heads", 0.2)),
    profile=dict(kind="solids", solids=[dict(xy=hexagon(6.5), h=0.2)], base="bottom of the pan", c="photo", src="T_BOT", tol=0.3),
    material="steel, painted over",
    colour="#19191b",
    finish="same black as the pan",
    refs=[("T_BOT", "six heads, each turned a little differently"), ("SHOP", "page of the photo")],
    build=["Six flat hexagons, 0.2 mm proud of the bottom."],
    unknown=["length of the standoffs inside"],
)
P.part(
    "code_label",
    "White code label under the case",
    "label",
    dict(
        w=photo(33.6, "T_BOT", "x 78.5 to 112.1", 0.4),
        d=photo(33.4, "T_BOT", "y 76 to 109", 0.4),
        h=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(2.5, "T_BOT", "corner", 0.4)),
    profile=dict(
        kind="solids", solids=[dict(box=[33.6, 33.4, 0.1], r=2.5)], base="bottom of the pan", c="photo", src="T_BOT", tol=0.4
    ),
    material="white paper or foil",
    colour="#f4f4f2",
    finish="matt",
    refs=[("T_BOT", "the label close up"), ("GUIDE", "p.2: QR card and safety booklet")],
    detail=[
        "Three square codes 12.8 mm wide (upper right with a book sign, lower right with a green recycling sign, lower left with a cart sign); the upper left corner holds the maker's red sign (leave it blank).",
        "Small text at the lower right: AN13825-1_2.",
    ],
    build=["Rounded white sheet with three plain square code fields. Do not copy a working code."],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
P.part(
    "plate_screw",
    "Countersunk Torx screw M3 of the top plate",
    "screw",
    dict(dia=photo(5.36, "TOP", "head, ten screws", 0.1), h=pub(1.65, "ISO81", "head height M3", 0.1)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(6.52, "TOP", "edge of the countersink; 6.32 drawn, 6.67 on the crossfader", 0.1),
        torx_point_to_point=pub(2.8, "ISO81", "T10; 2.99 drawn", 0.1),
        sunk_below_plate=photo(0.6, "TOP", "from the 5.36 head in its 6.52 countersink", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.68, 1.3], [2.68, 1.65], [0, 1.65]],
        solids=[
            dict(rz=[[1.5, 0], [2.68, 1.3], [2.68, 1.65], [0, 1.65]]),
            dict(xy=star(2.8, 2.0), h=2, at=[0, 0, 0.85], cut=True),
        ],
        base="lowest point of the head",
        c="photo",
        src="TOP",
        tol=0.1,
    ),
    standard="screw_countersunk_torx_iso14581",
    material="steel",
    colour="#2a2a2c",
    finish="black on both photographed units of the 24C",
    refs=[("TOP", "ten heads from above"), ("TOPD", "places"), ("T_CORNER", "black heads close up"), ("ISO81", "head sizes")],
    build=["Turn the head, cut the six-lobed socket 0.8 deep."],
)
P.part(
    "fader_screw",
    "Countersunk Torx screw M2 of the channel faders",
    "screw",
    dict(dia=photo(3.57, "TOP", "head, four screws", 0.1), h=est(1.2, "head height of an M2 countersunk screw", 0.2)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(4.49, "TOP", "edge of the countersink; the drawing shows them as large as the case screws", 0.1),
        torx_point_to_point=est(1.75, "T6 fits an M2 head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.0, 0], [1.78, 0.95], [1.78, 1.2], [0, 1.2]],
        solids=[
            dict(rz=[[1.0, 0], [1.78, 0.95], [1.78, 1.2], [0, 1.2]]),
            dict(xy=star(1.75, 1.25), h=2, at=[0, 0, 0.6], cut=True),
        ],
        base="lowest point of the head",
        c="photo",
        src="TOP",
        tol=0.1,
    ),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("TOP", "four heads from above"), ("T_CORNER", "close up"), ("T_TOP", "second unit")],
    build=["Turn the head, cut the socket."],
)
PANH = [[2.8, 0], [2.7, 1.5], [2.0, 1.78], [1.0, 1.95], [0, 2.0]]
P.part(
    "socket_screw",
    "Pan head Torx screw of the rear sockets",
    "screw",
    dict(
        dia=drw(5.6, "TOPD", "side outline 5.6 at the wall, 5.4 at its upper edge; 5.2 to 5.4 on the photo", 0.15),
        h=drw(2.0, "TOPD", "1.5 straight and a 0.5 dome", 0.1),
    ),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.1)),
    profile=dict(
        kind="revolve",
        rz=PANH,
        solids=[dict(rz=PANH), dict(xy=star(2.8, 2.0), h=3, at=[0, 0, 1.0], cut=True)],
        base="rear wall",
        c="drw",
        src="TOPD",
        tol=0.1,
    ),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#1c1c1e",
    finish="black",
    refs=[
        ("TOPD", "side outline"),
        ("REARD", "places"),
        ("REAR", "eleven heads"),
        ("T_BACK", "from behind and above"),
        ("ISO83", "head sizes"),
    ],
    build=["Turn the head, cut the socket."],
)
P.part(
    "usb_screw",
    "Small pan head Torx screw above each USB socket",
    "screw",
    dict(dia=photo(3.9, "REAR", "head; a ring 4.7 wide shows round it", 0.2), h=est(1.4, "M2 pan head", 0.3)),
    look=dict(type="screw"),
    dims=dict(
        ring_dia=photo(4.7, "REAR", "dark ring round the head; 5.0 drawn", 0.2),
        torx_point_to_point=est(1.75, "T6 fits an M2 head", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.7, 0.3]),
            dict(rz=[[1.95, 0.3], [1.9, 1.0], [1.3, 1.3], [0, 1.4], [0, 0.3], [1.95, 0.3]]),
            dict(xy=star(1.75, 1.25), h=2, at=[0, 0, 0.7], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    material="steel",
    colour="#1c1c1e",
    finish="black",
    refs=[("REAR", "three heads"), ("REARD", "places, rings 5.0 and 2.6"), ("T_REAR", "second unit")],
    build=["Thin washer ring, small domed head, six-lobed socket."],
    unknown=["height of the head"],
)
P.part(
    "hook_screw",
    "Pan head Torx screw of the cable clip",
    "screw",
    dict(dia=photo(6.9, "REAR", "head", 0.2), h=est(2.9, "M4 pan head 2.92 to 3.1", 0.2)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(3.95, "ISO83", "T20", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[3.45, 0], [3.45, 1.8], [2.6, 2.45], [1.4, 2.8], [0, 2.9]],
        solids=[
            dict(rz=[[3.45, 0], [3.45, 1.8], [2.6, 2.45], [1.4, 2.8], [0, 2.9]]),
            dict(xy=star(3.95, 2.85), h=3, at=[0, 0, 1.4], cut=True),
        ],
        base="top of the clip",
        c="photo",
        src="REAR",
        tol=0.2,
    ),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#1c1c1e",
    finish="black",
    refs=[("REAR", "head"), ("T_REAR", "second unit"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------
KS = [
    [5.9, 1.9],
    [6.2, 2.1],
    [6.23, 2.4],
    [6.1, 2.8],
    [5.8, 3.3],
    [5.6, 3.8],
    [5.43, 4.3],
    [5.40, 4.8],
    [5.33, 6.3],
    [5.27, 8.3],
    [5.22, 10.3],
    [5.16, 12.3],
    [5.10, 14.3],
    [5.03, 16.3],
    [4.9, 17.3],
    [4.49, 17.8],
    [4.2, 18.0],
    [2.5, 18.28],
    [0, 18.42],
]
KL = [
    [7.6, 0.9],
    [7.95, 1.2],
    [7.97, 1.8],
    [7.8, 2.8],
    [7.3, 3.7],
    [6.7, 4.5],
    [6.3, 5.0],
    [6.10, 5.4],
    [6.05, 7.2],
    [5.97, 9.6],
    [5.89, 12.0],
    [5.82, 12.8],
    [5.72, 13.2],
    [5.5, 13.7],
    [5.1, 14.2],
    [4.8, 14.4],
    [2.5, 14.9],
    [0, 15.05],
]


def knob_solids(rz, r_mid, r_top, top, z0, z1):
    """the turned body, five round-ended flutes and the let-in white pointer; heights from the plate"""
    out = [dict(rz=rz)]
    for a in (60, 120, 180, 240, 300):
        x, y = turn([0, -r_mid - 0.35], a)
        out += [
            dict(cyl=[1.5, z1 - z0], at=[x, y, z0], cut=True),
            dict(ball=1.5, at=[x, y, z0], cut=True),
            dict(ball=1.5, at=[x, y, z1], cut=True),
        ]
    return out + [
        dict(box=[1.3, r_top, 0.35], at=[0, -r_top / 2 - 0.5, top - 0.55], r=0.5, colour=WHITE),
        dict(box=[1.3, 0.6, top - 4.4], at=[0, -r_mid + 0.12, 3.7], colour=WHITE),
    ]


def knob(id, name, rz, dia, top, r_mid, r_top, z0, z1, refs, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(dia=dia, h=top, top_dia=photo(2 * r_top, "FRONT+REAR+LEFT+RIGHT", "where the top begins to round", 0.2)),
        look=dict(
            type="knob", style="knob_pointer fluted soft-touch", body_color="#151516", cap_color="#1b1b1c", pointer_color=WHITE
        ),
        dims=dict(
            underside_above_plate=photo(rz[0][1], "LEFT+RIGHT", "gap under the skirt", 0.15),
            grip_dia_low=photo(2 * [r for r, h in rz if h > 4.7][0], "FRONT+REAR+LEFT+RIGHT", "just above the skirt", 0.15),
            pointer_w=photo(1.3, "TOP+T_METER", "white line", 0.1),
            pointer_from=photo(
                0.5, "TOP+T_METER", "starts 0.5 off the centre, runs over the rim and down to 3.6 above the plate", 0.2
            ),
            flutes=photo(5, "T_METER+TOPD", "at 60, 120, 180, 240 and 300 degrees from the pointer", 0),
            flute_w=photo(1.4, "T_METER", "1.3 to 1.5", 0.2),
            flute_z0=photo(z0 - 0.7, "T_METER+LEFT", "lower end", 0.3),
            flute_z1=photo(z1 + 0.7, "T_METER+LEFT", "upper end", 0.3),
        ),
        profile=dict(
            kind="revolve",
            rz=rz,
            solids=knob_solids(rz, r_mid, r_top, float(top), z0, z1),
            base="top plate",
            c="photo",
            src="FRONT+REAR+LEFT+RIGHT",
            tol=0.12,
        ),
        material="plastic with a soft-touch skin",
        colour="#151516",
        finish="matt soft-touch black, slightly domed top, white pointer let in",
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOPD", "end marks at 150 degrees each side", 1)),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        **kw,
    )


knob(
    "knob_small",
    "Tall knob: gains, aux EQ, MASTER, BOOTH, CUE/MST, LEVEL",
    KS,
    photo(12.45, "TOP+LEFT+RIGHT", "skirt; 12.5 drawn", 0.1),
    photo(18.42, "FRONT+REAR+LEFT+RIGHT", "top above the plate, nine knobs within 0.1; 19.0 drawn", 0.1),
    5.2,
    4.5,
    7.2,
    16.8,
    [
        ("LEFT", "side outline"),
        ("RIGHT", "side outline of the right column"),
        ("LEFTD", "maker's outline with flutes"),
        ("T_METER", "flutes, skirt and pointer close up"),
        ("TOP", "nine from above"),
    ],
    detail=[
        "Flared skirt 12.45 wide, grip narrows from 10.8 to 10.0.",
        "Five round-ended flutes at 60 degree steps; the sixth place carries the pointer.",
        "The white pointer is let in: over the top and down the side almost to the skirt.",
    ],
    build=[
        "Revolve the outline.",
        "Cut five flutes 1.4 wide with round ends.",
        "Set the white pointer flush: over the top, round the rim, down the side.",
    ],
    unknown=["shaft bore"],
)
knob(
    "knob_large",
    "Wide knob: channel EQ, RES, FREQ",
    KL,
    photo(15.95, "TOP+LEFT+RIGHT", "skirt; 16.0 drawn", 0.1),
    photo(15.05, "FRONT+REAR+LEFT+RIGHT", "top above the plate, eight knobs; 15.0 to 15.4 drawn", 0.12),
    5.95,
    5.0,
    8.9,
    13.4,
    [
        ("LEFT", "side outline of the channel knobs"),
        ("RIGHT", "side outline"),
        ("FRONTD", "maker's outline"),
        ("T_METER", "flutes, wide collar and pointer close up"),
        ("TOP", "eight from above"),
    ],
    detail=[
        "Wide collar 15.95 with a soft shoulder, grip 12.2 narrowing to 11.4.",
        "Same flutes and pointer as the tall knob, only shorter.",
    ],
    build=["Revolve the outline.", "Cut five flutes.", "Set the white pointer."],
    unknown=["shaft bore"],
)
P.part(
    "pot_nut",
    "Hexagon nut of the potentiometer under the knob",
    "ring",
    dict(
        dia=drw(12.7, "LEFTD", "across corners", 0.2),
        h=drw(2.0, "LEFTD", "from the plate to the neck; 1.7 to 1.9 seen under the skirt", 0.2),
    ),
    look=dict(type="nut"),
    dims=dict(
        opening_dia=est(7.2, "clearance for an M7 bushing", 0.3),
        across_flats=drw(11.0, "LEFTD", "12.75 across corners", 0.2),
        bore=pub(7.0, "POT", "M7 bushing", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=hexagon(11.0), h=2.0), dict(cyl=[7.0, 6], at=[0, 0, -2], cut=True)],
        base="top plate",
        c="drw",
        src="LEFTD",
        tol=0.3,
    ),
    standard="pot_9mm_m7",
    material="nickel-plated steel",
    colour="#8c8e90",
    finish="bright, mostly in the shadow of the skirt",
    refs=[
        ("LEFTD", "nuts under every knob"),
        ("LEFT", "seen under the knobs"),
        ("T_LEFT", "bright spots under the skirts"),
        ("POT", "bushing size"),
    ],
    build=["Hexagon 11 across flats, 2 high, on the plate."],
    unknown=["thread length"],
)

# ---- 7. keys ---------------------------------------------------------------------------------------------------------------
KEYH = photo(1.48, "LEFT+RIGHT+K3+HDR", "top of the key above the plate, found by a plane sweep; 1.45 drawn", 0.08)


def key(id, name, light, words, **kw):
    rim = [[0.35, -2.5], [0.05, 0.0], [0, 0.35], [0.16, 0.95], [0.42, 1.3], [0.75, 1.48]]
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(16.3, "TOP", "outer edge of the glowing frame, ten keys; 15.72 is the line drawn", 0.1),
            d=photo(9.3, "TOP", "outer edge; 8.85 drawn", 0.1),
            h=KEYH,
            corner_r=photo(1.0, "TOP", "outer corner", 0.2),
        ),
        look=dict(type="button", style="framed key_word", light=light, off_color="#c9c6d2"),
        dims=dict(
            opening_w=est(16.9, "a dark line all round the key", 0.3),
            opening_d=est(9.9, "a dark line all round the key", 0.3),
            field_w=photo(14.5, "TOP", "dark field; 14.34 drawn", 0.1),
            field_d=photo(7.4, "TOP", "dark field; 7.30 drawn", 0.1),
            frame_w=photo(0.9, "TOP", "light frame seen from above", 0.1),
            edge_r=photo(1.2, "K3+LEFT", "round upper edge", 0.3),
            word_h=drw(2.2, "TOPD", "letters", 0.05),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=rim, w=16.3, d=9.3, r=1.0, colour=light, glow=1.2),
                dict(box=[14.5, 7.4, 0.06], at=[0, 0, 1.45], r=0.3, colour="#0b0b0c"),
            ],
            base="top plate",
            c="photo",
            src="TOP+LEFT+RIGHT",
            tol=0.12,
        ),
        material="milky translucent plastic, printed dark field",
        colour="#c9c6d2",
        finish="satin; dark field smooth",
        light=dict(colour=light, where="the frame, all four sides and the word glow; the field stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
        **kw,
    )


OFF_ = "Off: sides and frame are pale lavender grey, the word is the same grey, the field stays black."
key(
    "key_green",
    "Lit key, green: ON and master insert IN",
    "#3ee06a",
    ("ON", "IN"),
    refs=[("TOP", "both lit"), ("TOPD", "places and words"), ("T_KEYS", "from the side"), ("T_BOX", "both off")],
    detail=[OFF_],
    build=[
        "Rounded box with sloping sides and a soft top edge.",
        "Dark field 14.5 x 7.4 on top, word cut out of it.",
        "Emissive frame, sides and word.",
    ],
)
key(
    "key_blue",
    "Lit key, blue: FILTER",
    "#4aa3ff",
    ("FILTER",),
    refs=[("TOP", "three lit"), ("GUIDE", "p.8: illuminates blue"), ("T_KEYS", "from the side"), ("T_BOX", "off")],
    detail=[OFF_],
    same_as="key_green",
    build=["Same key as key_green, blue light, word FILTER."],
)
key(
    "key_red",
    "Lit key, red: CUE",
    "#ff3b46",
    ("CUE",),
    refs=[("TOP", "three lit"), ("GUIDE", "p.8: illuminates red"), ("T_KEYS", "from the side"), ("T_BOX", "off")],
    detail=[OFF_],
    same_as="key_green",
    build=["Same key as key_green, red light, word CUE."],
)
key(
    "key_orange",
    "Lit key, orange: HPF and LPF",
    "#ff9a3c",
    ("HPF", "LPF"),
    refs=[
        ("TOP", "HPF lit, LPF off"),
        ("TOPD", "words with their curves"),
        ("T_METER", "HPF from the side"),
        ("T_BOX", "both off"),
    ],
    detail=[
        OFF_,
        "Under the word a small filter curve in the same light.",
        "The word sits 0.8 mm above the middle of the key to leave room for the curve.",
    ],
    same_as="key_green",
    build=["Same key as key_green, orange light, word and curve."],
    unknown=["LPF was only seen unlit; its light is taken to be the orange of HPF"],
)

# ---- 8. switches, meter, LEDs ----------------------------------------------------------------------------------------------
SLH = photo(2.45, "LEFT+RIGHT+K3+HDR", "lever above the plate, found by a plane sweep; 2.5 drawn", 0.1)


def slide(id, name, off, refs, **kw):
    lever = [[-3.4, -3], [3.4, -3], [3.4, 1.2], [3.05, 1.9], [2.05, 2.45], [-2.05, 2.45], [-3.05, 1.9], [-3.4, 1.2]]
    P.part(
        id,
        name,
        "switch",
        dict(
            w=photo(13.4, "TOP", "opening; 12.65 is the line drawn", 0.15),
            d=photo(8.5, "TOP", "opening; 7.75 drawn", 0.15),
            h=SLH,
        ),
        look=dict(type="switch", style="slide", lever_color="#1b1b1c", line_color=WHITE),
        dims=dict(
            opening_w=photo(13.4, "TOP", "opening", 0.15),
            opening_d=photo(8.5, "TOP", "opening", 0.15),
            opening_corner_r=photo(1.6, "TOP", "rounded corners", 0.3),
            lever_w=photo(6.8, "TOP", "along the travel; 6.92 drawn", 0.15),
            lever_d=photo(6.6, "TOP", "across the travel; 6.82 drawn", 0.15),
            lever_off_centre=photo(off, "TOP", "place of the lever as photographed", 0.2),
            line_w=photo(1.2, "TOP", "white line", 0.1),
            line_len=photo(5.8, "TOP", "white line; 6.1 drawn", 0.1),
            floor_below_plate=est(3.0, "the dark floor behind the lever", 1.0),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(box=[13.4, 8.5, 0.5], at=[0, 0, -3.5], r=1.6, colour="#2c2c2e"),
                dict(pts=lever, d=6.6, at=[off, 0, 0], round=0.35, colour="#1b1b1c"),
                dict(box=[0.35, 6.2, 0.5], at=[off - 1.8, 0, 2.3], colour="#0a0a0b"),
                dict(box=[0.35, 6.2, 0.5], at=[off + 1.8, 0, 2.3], colour="#0a0a0b"),
                dict(box=[1.2, 5.8, 0.5], at=[off, 0, 2.0], colour=WHITE),
            ],
            base="top plate",
            c="photo",
            src="TOP+LEFT+RIGHT",
            tol=0.15,
        ),
        material="plastic lever, dark grey carrier behind the opening",
        colour="#1b1b1c",
        finish="satin black, white line",
        refs=refs,
        **kw,
    )


SWREF = [
    ("TOP", "six from above"),
    ("TOPD", "openings, lever 6.92 x 6.82, line 1.72 x 6.11"),
    ("LEFTD", "side outline, 2.5 high"),
    ("T_METER", "close up"),
    ("CKOS", "same class of switch"),
]
slide(
    "slide_switch",
    "Slide switch, two places: SPLIT CUE and X FADER ON/OFF",
    2.6,
    SWREF,
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.2, "TOP+T_TOP", "between the two seen places", 0.4), positions=2),
    detail=[
        "The lever is a roof: flat ridge with a white line, two fine grooves, sloping flanks.",
        "Behind the opening a smooth dark grey plate moves with the lever and closes the hole.",
    ],
    build=[
        "Cut the opening with 1.6 mm corners.",
        "Lever as a roof-shaped bar, white line let in.",
        "Plate 3 mm below the panel.",
    ],
    unknown=["depth of the plate behind the opening"],
)
slide(
    "slide_switch_3",
    "Slide switch, three places: crossfader curve",
    2.6,
    SWREF,
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.2, "TOP+T_TOP", "as the two-place switch", 0.6), positions=3),
    same_as="slide_switch",
    build=["Same switch as slide_switch with a third place in the middle."],
)
slide(
    "slide_switch_usb",
    "Slide switch, three places, lever in the middle: MIC/USB/AUX and PH/USB/LN",
    0.0,
    SWREF,
    motion=dict(
        kind="slide", axis="x", travel_mm=photo(5.2, "TOP+TOPD", "from the drawn left place to the right", 0.6), positions=3
    ),
    same_as="slide_switch_3",
    detail=[
        "Only on the 24C: the 24 has two places here (no USB).",
        "The middle place is USB; the maker's photo shows all three switches there.",
    ],
    build=["Same switch as slide_switch_3, lever drawn in the middle place."],
)
P.part(
    "meter_window",
    "Meter strip: smoked window with 12 LEDs",
    "display",
    dict(
        w=drw(8.96, "TOPD", "strip; 8.61 on the photo inside its dark line", 0.2),
        d=drw(49.88, "TOPD", "strip; 49.54 on the photo", 0.2),
        h=photo(0.1, "K3+HDR", "flush with the plate (sweep: 0.0)", 0.1),
    ),
    look=dict(type="led_meter", style="flush strip"),
    dims=dict(
        opening_w=photo(9.53, "TOP", "dark gap line round the strip", 0.15),
        opening_d=photo(50.64, "TOP", "dark gap line round the strip", 0.15),
        opening_corner_r=photo(2.2, "TOP", "rounded ends", 0.2),
        corner_r=photo(1.9, "TOP", "strip", 0.2),
        led_w=drw(4.82, "TOPD", "bar; lit 5.0 on the photo", 0.1),
        led_d=drw(1.82, "TOPD", "bar; lit 1.98 on the photo", 0.1),
        led_pitch=drw(4.0, "TOPD", "12 bars from y 25.98 to 69.98", 0.02),
        leds_below_window_top=est(0.1, "they glow at the surface", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[8.96, 49.88, 2.0], at=[0, 0, -1.9], r=1.9, bevel=0.15, colour="#26262a")],
        base="top plate",
        c="drw",
        src="TOPD",
        tol=0.1,
    ),
    light=dict(colour="#58c43c", count=12, where="from the rear: 1 red (PK!), 4 blue (+9 to 0), 7 green (-3 to -25)"),
    material="smoked translucent plastic",
    colour="#26262a",
    finish="satin, nearly the colour of the plate",
    refs=[
        ("TOP", "both strips lit"),
        ("TOPD", "strip, bars and pitch"),
        ("T_METER", "close up, lit and unlit bars"),
        ("T_BOX", "unlit"),
    ],
    build=[
        "Rounded strip flush in its opening, 0.3 mm gap line all round.",
        "Twelve emissive bars 4.9 x 1.9, pitch 4.0.",
        "Unlit bars are pale grey-green.",
    ],
    unknown=["PK! was not seen lit: red is the usual colour of the peak bar", "which way the strip is held"],
)
P.part(
    "sig_led",
    "Signal LED",
    "led",
    dict(dia=drw(2.47, "TOPD", "hole; 2.4 to 2.65 on the photo", 0.1), h=est(0.0, "flush or just below the plate", 0.3)),
    look=dict(type="led", light="#6fb8ff"),
    dims=dict(opening_dia=drw(2.47, "TOPD", "hole", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.15, -1.5], [1.15, -0.5], [0.8, -0.2], [0, -0.1]], colour="#6fb8ff", glow=1.0)],
        base="top plate",
        c="photo",
        src="TOP",
        tol=0.2,
    ),
    light=dict(colour="#6fb8ff", where="green = signal, blue = 0 to +9 dB, red = too loud: a three-colour LED"),
    material="clear epoxy",
    colour="#3a3f44",
    finish="clear; dark hole when off",
    refs=[("TOP", "three lit"), ("T_BOX", "off: a dark hole"), ("TOPD", "places"), ("GUIDE", "p.8 and p.10: green, blue, red")],
    build=["2.5 mm hole with a clear dome just below the surface."],
)

# ---- 9. faders -------------------------------------------------------------------------------------------------------------
# outlines of the cap, heights from its own underside; measured on the front, left and right photo, 14.9 high (14.8 drawn)
WX = [
    (10.1, 0),
    (10.02, 3.7),
    (9.975, 5.9),
    (9.93, 8.1),
    (9.885, 9.8),
    (9.85, 11.5),
    (9.805, 12.6),
    (9.72, 13.14),
    (9.48, 13.7),
    (8.96, 14.25),
    (8.4, 14.75),
    (7.9, 14.93),
    (6.0, 14.75),
    (3.5, 14.57),
    (0, 14.5),
]
NX = [
    (4.87, 0),
    (4.75, 0.4),
    (4.5, 1.3),
    (4.3, 2.25),
    (4.12, 3.44),
    (4.01, 4.1),
    (3.75, 6.0),
    (3.53, 7.9),
    (3.38, 9.8),
    (3.28, 11.65),
    (3.22, 12.6),
    (3.02, 13.4),
    (2.5, 14.1),
    (1.9, 14.5),
    (1.2, 14.75),
    (0, 14.93),
]
both = lambda half, up: [[x, round(z + up, 3)] for x, z in half] + [[-x, round(z + up, 3)] for x, z in half[::-1] if x > 0]
GAPC = photo(2.75, "LEFT+RIGHT+FRONT", "underside of the channel caps above the plate; 3.0 drawn", 0.15)
P.part(
    "fader_cap",
    "Fader cap, the same on both channels and on the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.2, "FRONT+LEFT", "at its foot; 20.0 drawn", 0.1),
            d=photo(9.74, "LEFT+RIGHT+FRONT", "at its foot; 9.7 drawn", 0.1),
            h=photo(17.7, "LEFT+RIGHT", "top corners above the plate on the channels", 0.15),
            color="#111112",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=GAPC,
        own_height=photo(14.9, "FRONT+LEFT+RIGHT", "cap alone; 14.8 drawn", 0.15),
        top_w=photo(19.6, "FRONT+LEFT", "where the top corners begin to round", 0.1),
        top_d=photo(6.45, "LEFT+RIGHT+FRONT", "just below the round top", 0.1),
        dish=photo(0.45, "FRONT+LEFT", "the top sags in the middle", 0.1),
        corner_r=photo(1.35, "TOP+T_CORNER", "upright corners", 0.25),
        line_w=photo(1.1, "TOP+T_CORNER", "white line", 0.12),
        line_groove=drw(0.5, "LEFTD", "the line lies in a groove 0.5 deep", 0.15),
    ),
    profile=dict(
        kind="two outlines",
        wide=both(WX, float(GAPC)),
        narrow=both(NX, float(GAPC)),
        base="top plate; the cap hangs 2.75 above it on the channels, 1.45 on the crossfader",
        c="photo",
        src="LEFT+RIGHT+FRONT",
        tol=0.12,
    ),
    material="plastic with a soft-touch skin",
    colour="#111112",
    finish="satin black, white line over the top and down both short ends",
    motion=dict(kind="slide", travel_mm=pub(45, "GUIDE", "p.10 and p.31: 45 mm faders")),
    detail=[
        "Slim cap: both long faces are hollowed, the foot flares out to 9.74.",
        "The maker's sign is pressed into both long faces. Leave it blank.",
        "The channel caps lean 2 degrees toward the rear on their stems; the crossfader cap stands upright.",
    ],
    refs=[
        ("LEFTD", "crossfader cap in full width, channel cap from its end"),
        ("FRONTD", "the other way round"),
        ("LEFT", "outline on the real unit"),
        ("FRONT", "outline on the real unit"),
        ("TOP", "all three from above"),
        ("T_CORNER", "crossfader cap close up"),
    ],
    build=[
        "Loft from the 20.2 x 9.74 foot to the 19.6 x 6.45 top, long faces hollow.",
        "Dish the top 0.45 mm, round the corners.",
        "White line 1.1 wide let in along the top and down both ends.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "channel_fader",
    "Channel fader below the plate, seen through its slit",
    "other",
    dict(
        w=est(8.0, "slim steel slide pot of this class", 1.0),
        d=est(60, "screws 56.1 apart plus the ends", 3),
        h=est(10, "body of a slim slide pot", 2),
    ),
    look=dict(type="fader"),
    dims=dict(
        screw_spacing=drw(56.1, "TOPD", "y 196.88 to 253.00", 0.1),
        travel=pub(45, "GUIDE", "p.10"),
        rail_w=photo(1.2, "TOP+T_TOP", "bright steel rail in the slit", 0.2),
        rail_below_plate=photo(3.6, "K3+HDR+T_HIGH", "how far it shifts between pictures", 0.6),
        slider_len=photo(12.65, "TOP", "grey slider that moves with the cap", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8, 60, 7], at=[0, 0, -12.0], colour="#1c1c1e"),
            dict(box=[1.2, 50, 0.6], at=[-0.4, 0, -4.2], colour="#d5d6d8", metal=True),
            dict(box=[2.4, 12.65, 1.2], at=[0, -5.3, -3.6], colour="#6e7072"),
            dict(box=[2.0, 5.0, 7.5], at=[0, -5.3, -3.3], colour="#1a1a1b"),
            dict(box=[2.6, 1.0, 1.2], at=[0, -25.5, -4.0], colour="#77797b"),
            dict(box=[2.6, 1.0, 1.2], at=[0, 25.0, -4.0], colour="#77797b"),
        ],
        base="top plate",
        c="est",
        src="TOP",
        tol=1.5,
    ),
    standard="fader_alps_rs6011_60",
    material="steel cover",
    colour="#b9babd",
    finish="bright steel rail shows through the slit",
    refs=[
        ("TOP", "two slits with rail, slider and end blocks"),
        ("T_TOP", "second unit"),
        ("T_CORNER", "slit at an angle"),
        ("RS60", "same class of slide pot"),
    ],
    build=[
        "Bright steel rail 1.2 wide, 3.6 mm below the plate.",
        "Grey slider 12.65 long under the cap, grey end blocks at y 199.4 and 250.",
    ],
    unknown=["maker and type", "size of the hidden body"],
)
INN = [
    dict(box=[77.5, 13, 41], at=[0, 0, -45], colour="#131314"),
    dict(box=[57.5, 2.6, 0.5], at=[0, 0, -3.6], colour="#070708"),
    dict(box=[22.0, 2.4, 1.0], at=[-0.3, 0, -3.2], colour="#303032"),
    dict(box=[8.0, 1.6, 4.9], at=[-0.3, 0, -2.6], colour="#cfd0d2", metal=True),
]
INN += [dict(box=[1.1, 2.2, 0.8], at=[x - 95.0, 0, -3.0], colour="#e6c53a") for x in (83.95, 104.7)] + [
    dict(rz=ring(0.5, 0.9, 0, 0.25), at=[x - 95.0, -0.6, -2.3], colour="#c8743c", metal=True) for x in (86.2, 102.2)
]
INN += [dict(rz=ring(0.4, 0.75, 0, 0.2), at=[x - 95.0, 0, -3.1], colour="#c9a14a", metal=True) for x in (67.8, 121.5)] + [
    dict(box=[0.7, 2.2, 0.9], at=[x - 95.0, 0, -3.0], colour="#d8d8d6") for x in (89.2, 99.5)
]
P.part(
    "innofader",
    "Crossfader below the plate (mini Innofader), seen through its slit",
    "other",
    dict(w=pub(77.5, "INNO", "body length"), d=pub(13, "INNO", "body thickness"), h=pub(45, "INNO", "body depth")),
    look=dict(type="fader"),
    dims=dict(
        screw_spacing=pub(65, "INNO", "M3; the same drawn and photographed"),
        stem_w=pub(8, "INNO", "stem"),
        carriage_len=photo(22, "TOP", "dark carriage that moves with the cap", 0.5),
    ),
    profile=dict(kind="solids", solids=INN, base="top plate", c="pub", src="INNO", tol=1.0),
    standard="crossfader_innofader",
    material="black plastic and circuit board, metal stem",
    colour="#131314",
    finish="satin black; small brass, copper and yellow parts show in the slit",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "GUIDE", "p.31")),
    detail=[
        "In the slit: a dark channel; with the cap in the middle yellow pieces at x 83.95 and 104.7, copper rings at 86.2 and 102.2, white pieces at 89.2 and 99.5 (they move with it), gold rings at 67.8 and 121.5 (fixed)."
    ],
    refs=[
        ("TOP", "the slit from above"),
        ("INNO", "body, screws and stem"),
        ("INNOM", "photo of the mini Innofader"),
        ("T_CORNER", "slit at an angle"),
    ],
    build=["Black body 77.5 x 13 x 45 under the plate.", "Set the small coloured parts at the listed places."],
    unknown=["heights inside the slit", "whether the body of the mini type is as long as the large one"],
)

# ---- 10. rear and front pieces (own x to the right and own y down as you look at the wall) ------------------------------------
P.part(
    "rca_socket",
    "RCA socket, gold-plated",
    "socket",
    dict(
        dia=tp(10.5, "PJRAS", "collar; 10.4 to 10.7 on the photo", 0.2),
        protrude=drw(6.67, "TOPD", "gold barrel in front of the rear wall; 6.5 to 6.7 on the side photos", 0.1),
    ),
    look=dict(type="socket", style="rca_gold"),
    dims=dict(
        barrel_dia=drw(8.3, "TOPD", "gold sleeve; the same on the photo", 0.1),
        chamfer=drw(0.5, "TOPD", "front edge of the sleeve", 0.1),
        step_ring_dia=photo(9.6, "REAR", "step in the black collar", 0.15),
        insulator_dia=photo(6.0, "REAR", "black ring inside the sleeve", 0.15),
        pin_hole_dia=photo(4.2, "REAR", "dark hole; 3.53 drawn", 0.3),
        pitch=drw(14.0, "REARD", "both ways", 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(4.8, 5.25, -1.5, 0.05), colour="#161617"),
            dict(rz=ring(4.1, 4.8, -1.5, 0.2), colour="#1b1b1c"),
            dict(
                rz=[[3.0, 6.3], [3.35, 6.67], [3.65, 6.67], [4.15, 6.17], [4.15, -1.5], [3.0, -1.5], [3.0, 6.3]],
                colour="#d9b45a",
                metal=True,
            ),
            dict(rz=ring(2.1, 3.0, -1.5, 5.6), colour="#161617"),
            dict(cyl=[4.2, 0.3], at=[0, 0, -1.8], colour="#060606"),
            dict(box=[2.7, 0.3, 4.5], at=[0, 0.5, -1.5], colour="#cfd1d3", metal=True),
        ],
        base="rear wall",
        c="drw",
        src="TOPD+REARD+REAR",
        tol=0.15,
    ),
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    material="gold-plated sleeve, black insulator and collar",
    colour="#d9b45a",
    finish="polished gold; black plastic satin",
    refs=[
        ("REARD", "eighteen places, ring sizes"),
        ("TOPD", "side outline"),
        ("REAR", "all eighteen"),
        ("T_BACK", "from behind and above"),
        ("PJRAS", "block of four"),
    ],
    detail=[
        "The sockets come in blocks of four with one screw in the middle: channel 2, insert, channel 1, booth and record; the aux pair is a half block.",
        "Inside the hole a bright spring contact shows as a half moon.",
        "On the photographed unit the gold sleeves hang about 0.3 mm below the middle of their holes in the wall.",
    ],
    build=[
        "Black collar flush with the wall, with a step.",
        "Gold sleeve 8.3 wide, 6.67 out of the wall, 0.5 chamfer.",
        "Black insulator inside with a 4.2 mm hole and a bright contact in it.",
    ],
    unknown=["depth of the hole"],
)
P.part(
    "xlr_male",
    "XLR male output, black plastic flange type",
    "socket",
    dict(
        dia=photo(21.7, "REAR", "collar; the cut-out line round it is 22.6 wide, 22.5 drawn", 0.2),
        protrude=drw(1.27, "TOPD", "collar in front of the wall", 0.1),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=photo(16.7, "REAR", "inside of the collar; 17.9 drawn", 0.2),
        pin_dia=pub(2.4, "NTKM", "scaled on the maker's drawing", 0.1),
        pin_radius=photo(4.0, "REAR+REARD", "4.05 and 3.88 drawn", 0.1),
        screw_dx=pub(19.8, "NTKX", "the screws are 19.80 apart, across and upright, on the drawing too", 0.05),
        floor_depth=est(13, "usual cup depth of this connector", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.35, 1.27], [10.45, 1.27], [10.85, 0.9], [10.85, -14], [8.35, -14], [8.35, 1.27]], colour="#1d1d1e"),
            dict(cyl=[17, 1.0], at=[0, 0, -13.5], colour="#141415"),
            dict(cyl=[2.2, 5], at=[6.35, -5.8, -1.0], cut=True),
        ]
        + [
            dict(cyl=[2.4, 12.0], at=[x, y, -12.7], bevel=0.7, colour="#d9b45a", metal=True)
            for x, y in ((-4.0, 0), (4.0, 0), (0.05, 3.9))
        ]
        + [dict(box=[1.7, 1.0, 6], at=[-0.5, 7.4, -9], colour="#b9b19a", metal=True)],
        base="rear wall",
        c="photo",
        src="REAR+REARD",
        tol=0.25,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#1d1d1e",
    finish="satin",
    refs=[
        ("REAR", "both close up"),
        ("REARD", "rings 23.35, 22.5 and 17.9, pins"),
        ("NTKM", "A series drawing"),
        ("T_REAR", "second unit"),
        ("T_BACK", "from behind and above"),
    ],
    detail=[
        "As seen from behind: pin 1 left, pin 2 right, pin 3 below; the figures 1, 2 and 3 stand in relief on the floor.",
        "Small key groove at the upper right (40 degrees), small metal latch at the bottom.",
        "The connector maker's sign and name on the floor of the cup are left out.",
    ],
    build=["Ring collar and cup.", "Three gold pins with round tips.", "Key groove and latch."],
    unknown=["cup depth"],
)
INS = [
    dict(rz=[[0, -9.5], [7.8, -9.5], [7.8, 3.4], [6.9, 4.3], [5.4, 4.76], [0, 4.76]], colour="#232324"),
    dict(box=[18, 4, 20], at=[0, 8.7, -10], cut=True),
    dict(cyl=[6.7, 20], at=[0, 0, -8], cut=True),
] + [dict(cyl=[2.9, 20], at=[x, y, -8], cut=True) for x, y in ((-4.3, 0), (4.3, 0), (0, -4.1))]
P.part(
    "mic_combo",
    "XLR / 6.35 mm combo socket for the microphone",
    "socket",
    dict(dia=drw(21.5, "TOPD", "collar; the same on the photo", 0.15), protrude=drw(4.76, "TOPD", "top of the dome", 0.1)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        collar_protrude=drw(2.27, "TOPD", "collar in front of the wall", 0.1),
        collar_inner_dia=photo(19.9, "REAR", "light ring", 0.3),
        insert_dia=drw(15.6, "TOPD", "15.8 on the photo", 0.2),
        insert_flat=photo(6.7, "REAR", "flat lower side below the middle", 0.2),
        jack_hole_dia=photo(6.7, "REAR", "middle hole", 0.2),
        contact_hole_dia=photo(2.9, "REAR", "three holes that run into the middle hole", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=INS
        + [
            dict(rz=ring(9.95, 10.75, -12, 2.27), colour="#262627"),
            dict(rz=ring(8.5, 9.95, -12, -2.5), colour="#141415"),
            dict(box=[7.4, 5, 8], at=[-0.8, 9.3, -4], cut=True),
            dict(rz=[[0, -12], [9.9, -12], [9.9, -10], [0, -10]], colour="#0c0c0d"),
        ],
        base="rear wall",
        c="drw",
        src="TOPD+REAR",
        tol=0.3,
    ),
    standard="combo_neutrik_ncj6fa",
    material="black plastic",
    colour="#232324",
    finish="satin",
    refs=[
        ("REAR", "straight on"),
        ("REARD", "rings 23.15 and 15.3"),
        ("TOPD", "side outline"),
        ("NTKC", "A series combo drawing"),
        ("T_BACK", "from behind and above"),
    ],
    detail=[
        "Mounted upside down: contact hole 3 on top, 1 and 2 at the sides; the collar is open at the bottom, where the latch sits deep inside.",
        "A small round mark 3.2 wide at the upper right of the insert, a word in relief below the hole (leave it out).",
        "The drawing shows a push tab 6.47 out; neither photographed unit has one.",
    ],
    build=[
        "Domed insert with a flat lower side and the clover-shaped hole.",
        "Collar ring with an opening at the bottom, dark gap between both.",
    ],
    unknown=["depth of the gap round the insert"],
)
P.part(
    "usb_c_socket",
    "USB-C socket behind a slot in the rear wall",
    "socket",
    dict(
        w=tp(8.94, "USBC", "metal shell; 9.0 on the photo", 0.1),
        hgt=tp(3.16, "USBC", "metal shell; 3.5 seen with its rim", 0.15),
        recess=est(0.2, "the rim looks level with the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        opening_in_wall_w=drw(9.5, "REARD", "slot; dark line 9.5 on the photo", 0.1),
        opening_in_wall_h=drw(3.7, "REARD", "slot", 0.1),
        opening_in_wall_r=drw(1.3, "REARD", "slot corners", 0.1),
        mouth_w=tp(8.34, "USBC", "inside of the shell; 8.2 on the photo", 0.1),
        mouth_h=tp(2.56, "USBC", "inside of the shell", 0.1),
        tongue_w=tp(6.69, "USBC", "black tongue; 6.4 on the photo", 0.2),
        tongue_h=tp(0.7, "USBC", "black tongue", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 7.0], [0.15, 7.2]], w=8.94, d=3.16, r=1.55, at=[0, 0, -7.4], colour="#cfd1d3", metal=True),
            dict(box=[8.34, 2.56, 9], at=[0, 0, -6.4], r=1.25, cut=True),
            dict(box=[6.69, 0.7, 4.6], at=[0, 0, -6.0], bevel=0.1, colour="#0f0f10"),
            dict(box=[8.3, 2.5, 0.2], at=[0, 0, -6.4], colour="#0a0a0b"),
        ],
        base="rear wall",
        c="3p",
        src="USBC",
        tol=0.15,
    ),
    standard="usb_c_receptacle_16p",
    material="stainless steel shell, black tongue",
    colour="#cfd1d3",
    finish="bright",
    refs=[
        ("REAR", "all three"),
        ("REARD", "slot 9.50 x 3.70"),
        ("USBC", "sizes of the type"),
        ("T_REAR", "second unit"),
        ("GUIDE", "p.3 to 6: computer, hub 1, hub 2"),
    ],
    detail=[
        "Three alike: the host socket stands in a white field with a laptop sign, hub 1 and hub 2 share a white frame.",
        "On the lower inside of the shell two round dimples show.",
    ],
    build=["Slot 9.5 x 3.7 in the wall.", "Bright rounded shell, black tongue deep inside."],
    unknown=["maker of the socket", "exact depth behind the wall"],
)
P.part(
    "dc_socket",
    "DC input 5.5 mm in a square cut-out",
    "socket",
    dict(
        w=photo(9.0, "REAR", "front plate x 166.9 to 175.9; 8.75 drawn", 0.15),
        hgt=photo(8.8, "REAR", "front plate z 15.7 to 24.5", 0.15),
        recess=est(0.6, "dark edge of the cut-out round it", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        cutout_w=photo(10.6, "REAR", "square hole in the wall", 0.15),
        cutout_h=photo(10.5, "REAR", "square hole in the wall", 0.15),
        hole_dia=photo(6.3, "REAR", "6.24 drawn", 0.15),
        pin_dia=photo(2.0, "REAR", "gold pin; 1.6 drawn", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.25, 9.9, 9], at=[0, 0.25, -10.4], r=1.0, colour="#d6d8da", metal=True),
            dict(box=[9.55, 9.2, 2], at=[0, 0.25, -2.4], r=0.7, cut=True),
            dict(box=[9.0, 8.8, 11], at=[0, 0.3, -11.6], r=0.2, colour="#d6d8da", metal=True),
            dict(cyl=[6.3, 14], at=[0, 0, -10], cut=True),
            dict(cyl=[6.2, 0.4], at=[0, 0, -9.8], colour="#0a0a0b"),
            dict(cyl=[2.0, 8.5], at=[0, 0, -9.8], bevel=0.4, colour="#cfae5a", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.25,
    ),
    standard="dc_jack_pcb_5_5x2_1",
    material="bright metal front, gold pin",
    colour="#d6d8da",
    finish="bright",
    refs=[
        ("REAR", "straight on"),
        ("REARD", "place, rings 8.75, 6.24 and 1.6"),
        ("DCJ", "sizes of the type"),
        ("T_REAR", "second unit"),
        ("GUIDE", "p.6: DC 12 V, 4 A"),
    ],
    detail=[
        "A thin bright rim with round upper corners runs round the front plate, a dark line between them.",
        "The round hole has four small notches at its edge.",
    ],
    build=["Square hole 10.6 x 10.5 in the wall.", "Metal front plate just behind it, hole 6.3, pin 2.0."],
    unknown=["how deep the plate sits", "bore of the plug: 2.1 or 2.5 mm"],
)
P.part(
    "push_switch",
    "Push switch LN:PH for the USB inputs, white square button",
    "button",
    dict(
        w=drw(5.0, "TOPD", "button at its front; 5.17 at the wall, 5.2 on the photo", 0.1),
        hgt=drw(5.0, "REARD", "button", 0.1),
        protrude=drw(4.47, "TOPD", "raised, as photographed (LN)", 0.1),
    ),
    look=dict(type="switch", style="push square", body_color="#f4f4ef"),
    dims=dict(
        opening_in_wall_w=photo(6.1, "REAR", "square hole; 5.65 is the line drawn", 0.1),
        corner_r=photo(0.35, "REAR", "upright corners", 0.15),
        edge_r=drw(0.3, "TOPD", "front edge", 0.1),
        pressed_protrude=est(2.5, "the lower of the two printed signs", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, 0], [0, 3], [0.085, 7.17], [0.17, 7.37], [0.385, 7.47]],
                w=5.17,
                d=5.17,
                r=0.35,
                at=[0, 0, -3.0],
                colour="#f4f4ef",
            ),
            dict(box=[6.0, 6.0, 0.4], at=[0, 0, -3.2], colour="#0a0a0b"),
        ],
        base="rear wall",
        c="drw",
        src="TOPD+REARD",
        tol=0.12,
    ),
    material="white plastic",
    colour="#f4f4ef",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(2.0, "latching push switch", 0.8), positions=2),
    refs=[
        ("REAR", "both raised"),
        ("REARD", "5.0 button in a 5.65 opening"),
        ("TOPD", "side outline, 4.47 out"),
        ("T_BACK", "from behind and above"),
        ("GUIDE", "p.4: raised = LINE, pressed = PHONO level"),
    ],
    detail=["Only on the 24C: the 24 has no such switch."],
    build=["Square hole 6.1 in the wall.", "White button 5.0 square, 4.47 out."],
)
bar = lambda half, bulge, y0, n=10: [
    [round(s * (half + bulge * (1 - (y / y0) ** 2)), 3), round(y, 3)]
    for s, ys in ((1, [y0 * (2 * i / n - 1) for i in range(n + 1)]), (-1, [y0 * (1 - 2 * i / n) for i in range(n + 1)]))
    for y in ys
]
P.part(
    "power_switch",
    "Rocker power switch",
    "switch",
    dict(
        w=photo(15.05, "REAR", "frame; 14.65 drawn", 0.2),
        hgt=photo(20.7, "REAR", "frame; 20.65 drawn", 0.2),
        protrude=photo(5.9, "RIGHT+T_BACK", "the end that stands out; the drawing says 7.42", 0.4),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(
        frame_t=drw(1.95, "TOPD", "frame in front of the wall", 0.1),
        window_w=photo(10.2, "REAR", "in the middle; 8.8 at both ends", 0.3),
        window_h=photo(14.9, "REAR", "z 48.6 to 63.5", 0.2),
        rocker_w=drw(9.4, "TOPD", "x 168.4 to 177.8", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.6, 1.95]], w=15.05, d=20.7, r=1.0, colour="#1f1f21"),
            dict(xy=bar(4.4, 0.7, 7.45), h=4, at=[0, 0, 0.5], cut=True),
            dict(xy=bar(4.35, 0.65, 7.4), h=0.3, at=[0, 0, 0.4], colour="#060606"),
            dict(
                pts=[
                    [-7.1, 0.5],
                    [7.0, 0.5],
                    [7.0, 1.1],
                    [4.75, 5.55],
                    [4.2, 5.9],
                    [2.0, 4.5],
                    [-1.0, 3.1],
                    [-4.0, 2.3],
                    [-7.1, 1.8],
                ],
                d=8.7,
                turn=90,
                round=0.3,
                colour="#1f1f21",
            ),
        ],
        base="rear wall",
        c="photo",
        src="REAR+RIGHT",
        tol=0.4,
    ),
    standard="rocker_13x19",
    material="black nylon",
    colour="#1f1f21",
    finish="fine texture, a soft shine on the bent face",
    refs=[
        ("REAR", "straight on"),
        ("REARD", "14.65 x 20.65, window 10.55 x 17.49"),
        ("TOPD", "from above"),
        ("RIGHT", "outline of the rocker"),
        ("T_BACK", "from behind and above"),
        ("WROCK", "size class 15 x 21"),
    ],
    detail=[
        "The lower end stands out: the unit is off. The marks are printed on the case, not on the rocker.",
        "Window and rocker bulge a little: 8.8 wide at both ends, 10.2 in the middle.",
    ],
    motion=dict(kind="rock", axis="x", tilt_deg=est(14, "from its side outline", 4)),
    build=["Bevelled frame, barrel-shaped window.", "Rocker with the upper end pressed in and a ridge at z 51.9."],
)
P.part(
    "cable_clip",
    "Swivelling cable clip for the supply lead",
    "other",
    dict(
        w=drw(19.9, "REARD+TOPD", "end to end; 19.6 on the photo", 0.4),
        d=photo(8.1, "REAR", "across: 8.0 to 8.3", 0.2),
        h=drw(5.24, "TOPD", "loop; about 5.5 on the photos", 0.4),
    ),
    look=dict(type="clip"),
    dims=dict(
        strap_t=drw(1.25, "TOPD", "flat part under the screw", 0.1),
        loop_outer_dia=drw(5.24, "TOPD", "loop", 0.1),
        loop_inner_dia=drw(3.7, "TOPD", "loop: room for a 3.5 mm lead", 0.1),
        loop_from_screw=drw(10.5, "TOPD", "middle of the loop", 0.1),
        end_from_screw=drw(6.5, "TOPD", "other end, with a small round rib 1.83 high", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[15.6, 8.1, 1.25], at=[-1.85, 0, 0]),
            dict(cyl=[1.14, 8.1], at=[5.93, 4.05, 1.26], axis=[0, -1, 0]),
            dict(box=[1.14, 8.1, 1.26], at=[5.93, 0, 0]),
            dict(rz=ring(1.85, 2.62, 0, 8.1), at=[-10.5, 4.05, 2.62], axis=[0, -1, 0]),
            dict(box=[3.0, 9, 0.7], at=[-13.0, 0, 1.5], cut=True),
        ],
        base="rear wall; the origin is the screw",
        c="drw",
        src="TOPD",
        tol=0.3,
    ),
    material="black nylon",
    colour="#19191a",
    finish="satin",
    detail=[
        "Turns round its screw. On both photographed units the loop points to the edge of the case and stands 6.5 degrees higher than the other end; the drawing shows it turned the other way.",
        "It reaches 0.7 mm beyond the edge of the case.",
    ],
    refs=[
        ("REAR", "loop toward the edge"),
        ("TOPD", "side outline"),
        ("T_REAR", "second unit"),
        ("T_BACK", "from behind and above"),
    ],
    build=["Flat strap 1.25 thick with a round rib at one end.", "Round loop at the other end, slit at the outer lower side."],
)
EP = [[4.0, 0], [4.0, 5.75], [4.15, 6.1], [4.5, 6.25], [7.78, 6.25], [8.18, 6.65], [8.18, 9.33], [7.78, 9.73], [0, 9.73]]
P.part(
    "earth_post",
    "Earth post: knurled thumb screw M4",
    "terminal",
    dict(
        dia=drw(16.35, "LEFTD", "head; 16.2 on the photo, 16 in the standard", 0.2),
        protrude=drw(9.73, "LEFTD+TOPD", "in front of the wall", 0.05),
    ),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(
        shaft_dia=drw(8.0, "LEFTD", "neck", 0.1),
        neck_h=drw(6.25, "LEFTD", "gap behind the head", 0.05),
        face_dia=photo(15.5, "REAR", "flat face inside the bevel", 0.2),
        knurl_pitch=est(0.6, "standard knurl", 0.2),
    ),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="drw", src="LEFTD+TOPD", tol=0.1),
    standard="ground_terminal_knurled_din464_m4",
    material="steel, bright zinc plated",
    colour="#d4d6d8",
    finish="turned face with a fan highlight, fine knurl on the rim",
    refs=[
        ("LEFTD", "side outline"),
        ("REARD", "place"),
        ("REAR", "turned face"),
        ("LEFT", "from the side"),
        ("T_BACK", "from behind and above"),
        ("DIN464", "sizes"),
        ("GNDA", "maker's page of the spare screw"),
    ],
    build=["Turn the outline.", "Fine knurl round the rim, about 84 teeth.", "Radial brushed face."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(23.3, "REAR", "x 1.0 to 24.3; 23.17 drawn", 0.2),
        hgt=photo(6.5, "REAR", "z 6.5 to 13.0; 6.35 drawn", 0.2),
        protrude=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(1.1, "REAR", "corner", 0.3)),
    profile=dict(kind="solids", solids=[dict(box=[23.3, 6.5, 0.1], r=1.1)], base="rear wall", c="photo", src="REAR", tol=0.2),
    material="white paper or foil",
    colour="#f4f4f2",
    finish="matt, blank on the maker's photo",
    refs=[("REAR", "blank label"), ("REARD", "place"), ("T_REAR", "the same place on the sold unit")],
    build=["Thin white plate; leave it blank."],
)
J6 = [
    dict(rz=[[0, 0], [7.8, 0], [7.8, 1.33], [6.65, 2.55], [0, 2.55]], colour="#1a1a1b"),
    dict(xy=hexagon(11.0, -7.8), h=1.3, at=[0, 0, 2.55], colour="#d3d5d7", metal=True),
    dict(
        rz=[[0, 3.8], [6.35, 3.8], [5.5, 4.05], [3.6, 4.67], [0, 4.67]],
        within=dict(xy=hexagon(11.0, -7.8), h=6),
        colour="#d3d5d7",
        metal=True,
    ),
    dict(cyl=[6.7, 14], at=[0, 0, -6], cut=True),
    dict(cyl=[6.7, 0.4], at=[0, 0, -6], colour="#050505"),
]
P.part(
    "jack_6_35",
    "6.35 mm headphone socket with hexagon nut",
    "socket",
    dict(
        dia=drw(15.6, "FRONTD+LEFTD", "black washer; the same on the photo", 0.1),
        protrude=drw(4.67, "LEFTD+TOPD", "top of the nut", 0.05),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=photo(11.0, "FRONT", "across flats; 11.2 drawn", 0.15),
        washer_cylinder_h=drw(1.33, "LEFTD", "then a cone to 13.3 wide at 2.55", 0.05),
        nut_base=drw(2.55, "LEFTD", "the nut starts here", 0.05),
        bore_dia=photo(6.7, "FRONT", "dark hole; 6.3 drawn", 0.2),
    ),
    profile=dict(kind="solids", solids=J6, base="front wall", c="drw", src="LEFTD+FRONTD", tol=0.12),
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    material="nickel-plated nut, black plastic washer",
    colour="#d3d5d7",
    finish="bright nickel; washer satin black",
    refs=[
        ("LEFTD", "side outline"),
        ("FRONTD", "rings and nut"),
        ("FRONT", "straight on"),
        ("NMJ2", "nut of this class"),
        ("T_FR", "from the front right"),
    ],
    build=["Black washer 15.6 x 1.33 with a cone on top.", "Hexagon nut 11 mm, domed toward the bore."],
    unknown=["the nut stands 8 degrees counter-clockwise on the maker photo; it differs from unit to unit"],
)
P.part(
    "jack_3_5",
    "3.5 mm headphone socket",
    "socket",
    dict(
        dia=drw(6.2, "FRONTD", "ring; 6.0 on the side drawing and the photo", 0.15),
        protrude=drw(0.83, "LEFTD", "short nose", 0.05),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bore_dia=drw(3.5, "FRONTD", "3.6 to 4.3 on the photo with its bevel", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.75, -3], [3.05, -3], [3.05, 0.6], [2.8, 0.83], [2.15, 0.83], [1.75, 0.45], [1.75, -3]],
                colour="#d3d5d7",
                metal=True,
            ),
            dict(cyl=[3.5, 0.3], at=[0, 0, -3], colour="#050505"),
        ],
        base="front wall",
        c="drw",
        src="LEFTD+FRONTD",
        tol=0.15,
    ),
    standard="jack_3_5_thread_lumberg_1503_09",
    material="nickel-plated bush",
    colour="#d3d5d7",
    finish="bright nickel",
    refs=[
        ("FRONT", "straight on"),
        ("FRONTD", "rings 6.2 and 3.5"),
        ("LEFTD", "0.83 out"),
        ("LUMB", "6 mm bush"),
        ("T_CORNER", "close up"),
    ],
    build=["Smooth ring 6.1 mm wide, no nut outside."],
)

# ---- 10b. loose pieces that come with the unit ----------------------------------------------------------------------------------
P.part(
    "shorting_plug",
    "Shorting plug: bridges a send and a return socket",
    "other",
    dict(
        w=photo(22.7, "T_BOX", "widest place; 21.3 at the base", 0.6),
        d=photo(11.9, "T_BOX", "across the grip", 0.6),
        h=photo(11.9, "T_BOX", "grip without its pins", 0.6),
    ),
    look=dict(type="plug"),
    dims=dict(
        pin_pitch=drw(14.0, "REARD", "bridges two sockets; 13.95 measured on the plug", 0.1),
        pin_len=photo(11.2, "T_BOX", "bright pin", 0.6),
        pin_dia=photo(3.0, "T_BOX", "2.5 to 3", 0.4),
        ribs=photo(5, "T_BOX", "upright grip ribs", 0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[
                    [-10.65, 0],
                    [10.65, 0],
                    [11.35, 5.5],
                    [10.6, 9.0],
                    [7.0, 11.2],
                    [0, 11.9],
                    [-7.0, 11.2],
                    [-10.6, 9.0],
                    [-11.35, 5.5],
                ],
                d=9.5,
                round=0.8,
                colour="#1b1b1c",
            )
        ]
        + [dict(box=[1.6, 11.9, 8.5], at=[x, 0, 1.5], bevel=0.5, colour="#1b1b1c") for x in (-7, -3.5, 0, 3.5, 7)]
        + [dict(cyl=[3.0, 11.2], at=[x, 0, 0], axis=[0, 0, -1], bevel=0.8, colour="#d3d5d7", metal=True) for x in (-7, 7)],
        base="underside of the grip, pins point down",
        c="photo",
        src="T_BOX",
        tol=0.6,
    ),
    material="black plastic, bright pins",
    colour="#1b1b1c",
    finish="satin, ribbed grip",
    detail=[
        "Two are supplied: one for left, one for right. With them in place the insert loop is closed.",
        "The maker's top photo shows both plugged in behind the rear edge, x 84 to 106.",
    ],
    refs=[("T_BOX", "both lying in front of the unit"), ("TOP", "both plugged in, from above"), ("GUIDE", "p.5: master insert")],
    build=["Arched grip with five ribs.", "Two RCA pins 14 mm apart."],
    unknown=["length of the pins inside the sockets"],
)
P.part(
    "power_supply",
    "Desktop power supply 12 V, 4.16 A",
    "other",
    dict(w=photo(108, "T_BOX", "length", 1.5), d=photo(46.6, "T_BOX", "width", 1.5), h=photo(34, "T_BOX", "height", 1.5)),
    look=dict(type="box"),
    dims=dict(corner_r=est(4, "soft corners", 2), lead_dia=est(3.5, "fits the clip loop of 3.7", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[3, 0], [0, 3], [0, 31], [3, 34]], w=108, d=46.6, r=4)],
        base="desk",
        c="photo",
        src="T_BOX",
        tol=1.5,
    ),
    material="black plastic",
    colour="#161617",
    finish="fine texture with a printed label",
    detail=[
        "Label: AC adapter, model EA10681C-120, 100-240 V, 2.0 A, 50-60 Hz, 12.0 V, 4.16 A, 50.0 W.",
        "Inlet IEC C14 on one short side, on the other the low-voltage lead with a ferrite bead and a barrel plug; a separate mains cable is supplied.",
    ],
    refs=[("T_BOX", "beside the switched-off unit"), ("GUIDE", "p.2 and p.30: supplied with the unit")],
    build=["Rounded block; only for a picture with accessories."],
    unknown=["length of the leads"],
)

# ---- 11. places: case, screws, nuts ---------------------------------------------------------------------------------------------
X0, Y0 = 95.0, 150.0
P.place("case_pan", "body", X0, Y0, FOOT)
P.place("top_cover", "cover", X0, Y0, H - 2.0)
for i, x in enumerate((30, 160)):
    for j, y in enumerate((30, 270)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            drw(x, "FRONTD", "foot centre", 0.1),
            drw(y, "LEFTD", "foot centre", 0.1),
            0,
            parent="body",
        )
for i, (x, y, a) in enumerate(
    ((30.0, 57.7, 0), (160.1, 57.7, 0), (30.0, 140.2, 7), (160.3, 140.1, 0), (146.05, 232.9, 7), (176.4, 267.7, 30)), 1
):
    P.place(
        "standoff_head",
        f"standoff_{i}",
        photo(x, "T_BOT", "hexagon in the bottom", 0.4),
        photo(round(150 + (y - 149.87) * 0.99647, 2), "T_BOT", "hexagon in the bottom", 0.5),
        FOOT,
        face="bottom",
        rot=a,
        parent="body",
    )
P.place(
    "code_label",
    "bottom.code_label",
    photo(95.3, "T_BOT", "label", 0.4),
    photo(92.4, "T_BOT", "label", 0.5),
    FOOT,
    face="bottom",
    parent="body",
)
for i, (x, y) in enumerate(((30, 5), (160, 5), (5, 37.6), (185, 37.5), (4.9, 262.6), (185, 262.5), (30, 295), (160, 295)), 1):
    P.place("plate_screw", f"plate_screw_{i}", d(x, "screw"), d(y, "screw"), float(H) - 0.6 - 1.65, face="top", parent="cover")
for n, x in (("l", 62.5), ("r", 127.5)):
    P.place(
        "plate_screw", "xfader_screw_" + n, d(x, "screw"), d(278.19, "screw"), float(H) - 0.6 - 1.65, face="top", parent="cover"
    )
for c, x in ((1, 60), (2, 130)):
    for n, y in (("rear", 196.88), ("front", 253.0)):
        P.place(
            "fader_screw", f"fader_{c}_screw_{n}", d(x, "screw"), d(y, "screw"), float(H) - 0.6 - 1.2, face="top", parent="cover"
        )
r_ = lambda x, z, how="centre", tol=0.1: (drw(x, "REARD", how, tol), drw(z, "REARD", how, tol))
for n, x, z in (
    ("rca_ch2", 136.91, 63.6),
    ("rca_insert", 94.91, 63.56),
    ("rca_ch1", 52.91, 63.6),
    ("rca_booth", 52.91, 28.9),
    ("rca_aux", 22.91, 28.9),
    ("xlr_left_a", 117.31, 37.79),
    ("xlr_left_b", 97.51, 18.0),
    ("xlr_right_a", 92.35, 37.79),
    ("xlr_right_b", 72.55, 18.0),
    ("mic_a", 35.03, 74.5),
    ("mic_b", 15.23, 54.7),
):
    P.place("socket_screw", "screw_" + n, r_(x, z)[0], 0, r_(x, z)[1], face="rear", parent="body")
for n, x in (("host", 157.96), ("hub_1", 142.96), ("hub_2", 127.96)):
    P.place("usb_screw", "screw_usb_" + n, r_(x, 22.6)[0], 0, r_(x, 22.6)[1], face="rear", parent="body")

# ---- 12. places: top controls -----------------------------------------------------------------------------------------------------
G = dict(aux="aux", ch1="channel_1", ch2="channel_2", flt="filter", mst="master", hp="headphones", xf="crossfader")
KN = [
    ("knob_small", "aux.gain", 25.0, 47.5, "aux", "Mic / USB / aux gain", "GAIN", "item 16: off to +10 dB"),
    ("knob_small", "aux.hf", 25.0, 72.5, "aux", "Mic / USB / aux high EQ", "HF", "item 17: +-12 dB"),
    ("knob_small", "aux.lf", 25.0, 102.4, "aux", "Mic / USB / aux low EQ", "LF", "item 17: +-12 dB"),
    ("knob_small", "ch1.gain", 60.0, 47.5, "ch1", "Channel 1 gain", "GAIN", "item 23"),
    ("knob_large", "ch1.hf", 60.0, 72.6, "ch1", "Channel 1 high EQ", "HF", "item 24: kill to +6 dB"),
    ("knob_large", "ch1.mf", 60.0, 102.6, "ch1", "Channel 1 mid EQ", "MF", "item 24"),
    ("knob_large", "ch1.lf", 60.0, 132.6, "ch1", "Channel 1 low EQ", "LF", "item 24"),
    ("knob_small", "ch2.gain", 130.0, 47.5, "ch2", "Channel 2 gain", "GAIN", "item 23"),
    ("knob_large", "ch2.hf", 130.0, 72.6, "ch2", "Channel 2 high EQ", "HF", "item 24"),
    ("knob_large", "ch2.mf", 130.0, 102.6, "ch2", "Channel 2 mid EQ", "MF", "item 24"),
    ("knob_large", "ch2.lf", 130.0, 132.6, "ch2", "Channel 2 low EQ", "LF", "item 24"),
    ("knob_large", "filter.res", 95.05, 92.5, "flt", "Filter resonance", "RES", "item 33: MILD to WILD"),
    ("knob_large", "filter.freq", 95.05, 156.6, "flt", "Filter frequency", "FREQ", "item 36"),
    ("knob_small", "master.level", 165.08, 47.5, "mst", "Master level", "MASTER", "item 38"),
    ("knob_small", "booth.level", 165.08, 77.8, "mst", "Booth level", "BOOTH", "item 39"),
    ("knob_small", "phones.mix", 165.0, 122.6, "hp", "Cue / master mix", None, "item 41"),
    ("knob_small", "phones.level", 165.08, 147.5, "hp", "Headphones level", "LEVEL", "item 42"),
]
for part, id, x, y, g, name, lab, ref in KN:
    kind = (
        "segments"
        if id[-2:] in ("hf", "mf", "lf")
        else "figures" if id in ("master.level", "booth.level", "phones.level") else "dots" if id == "filter.freq" else "ticks"
    )
    P.put(
        part,
        id,
        (
            d(x, "knob axis; the photo agrees to 0.1"),
            d(y, "knob axis; the photo agrees to 0.1", tol=0.2 if id == "booth.level" else 0.1),
        ),
        G[g],
        name,
        label=lab,
        manual_ref=ref,
        scale=dict(kind=kind, from_deg=-150, to_deg=150),
    )
    P.place("pot_nut", id + "_nut", d(x, "knob axis"), d(y, "knob axis"), H, face="top", parent="cover")
KY = [
    ("key_green", "aux.on", 25.0, 140.51, "aux", "Mic / USB / aux on", "ON", "item 19"),
    ("key_blue", "aux.filter", 24.97, 156.47, "aux", "Mic / USB / aux to filter", "FILTER", "item 20"),
    ("key_red", "aux.cue", 24.97, 172.47, "aux", "Mic / USB / aux cue", "CUE", "item 21"),
    ("key_blue", "ch1.filter", 60.0, 156.47, "ch1", "Channel 1 to filter", "FILTER", "item 25"),
    ("key_red", "ch1.cue", 60.0, 172.47, "ch1", "Channel 1 cue", "CUE", "item 26"),
    ("key_blue", "ch2.filter", 129.99, 156.47, "ch2", "Channel 2 to filter", "FILTER", "item 25"),
    ("key_red", "ch2.cue", 129.99, 172.47, "ch2", "Channel 2 cue", "CUE", "item 26"),
    ("key_orange", "filter.hpf", 95.0, 116.51, "flt", "High pass filter", "HPF", "item 34"),
    ("key_orange", "filter.lpf", 95.0, 132.53, "flt", "Low pass filter", "LPF", "item 35"),
    ("key_green", "master.insert", 164.98, 29.69, "mst", "Master insert in", "IN", "item 37"),
]
for part, id, x, y, g, name, word, ref in KY:
    P.put(
        part,
        id,
        (d(x, "middle of the key"), d(y, "middle of the key")),
        G[g],
        name,
        cap_text=word,
        manual_ref=ref,
        **({"label": "MASTER INSERT"} if word == "IN" else {}),
    )
SW = [
    ("slide_switch_usb", "aux.source", 25.04, 29.68, 0, "aux", "MIC, USB or AUX", "item 15"),
    ("slide_switch_usb", "ch1.source", 60.0, 29.68, 0, "ch1", "Channel 1 phono, USB or line", "item 22"),
    ("slide_switch_usb", "ch2.source", 129.74, 29.68, 0, "ch2", "Channel 2 phono, USB or line", "item 22"),
    ("slide_switch", "phones.split", 165.0, 108.22, 0, "hp", "Split cue", "item 40"),
    ("slide_switch_3", "xfader.curve", 165.0, 182.01, 180, "xf", "Crossfader curve", "item 30"),
    ("slide_switch", "xfader.on", 165.0, 196.98, 180, "xf", "Crossfader on / off", "item 31"),
]
for part, id, x, y, rot, g, name, ref in SW:
    P.put(
        part,
        id,
        (d(x, "middle of the opening"), d(y, "middle of the opening")),
        G[g],
        name,
        manual_ref=ref,
        **({"rot_deg": rot} if rot else {}),
        **({"label": "SPLIT CUE"} if id == "phones.split" else {}),
    )
LEDC = ["#ff3b30"] + ["#4aa3ff"] * 4 + ["#58e04c"] * 7
for id, x, u in (("meter.left", 88.60, 88.51), ("meter.right", 101.41, 101.51)):
    P.put(
        "meter_window",
        id,
        (d(x, "middle of the strip"), d(47.95, "middle of the strip")),
        "meter",
        "Level meter " + id[6:],
        leds=dict(
            count=12,
            pitch=4.0,
            y0=25.98,
            columns=[u],
            w=4.82,
            d=1.82,
            colors=LEDC,
            values=["PK!", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-16", "-20", "-25"],
        ),
        manual_ref="item 32",
    )
for id, x, y, g in (("aux.sig", 25.0, 127.0, "aux"), ("ch1.sig", 60.0, 187.0, "ch1"), ("ch2.sig", 130.0, 187.1, "ch2")):
    P.put(
        "sig_led",
        id,
        (d(x, "hole"), d(y, "hole")),
        G[g],
        "Signal LED",
        label="SIG",
        manual_ref="item 18" if g == "aux" else "item 27",
    )
for g, x, y, t0, t1 in (("ch1", 60.0, 219.65, 68.40, 72.75), ("ch2", 130.0, 218.7, 117.14, 121.49)):
    P.put(
        "fader_cap",
        g + ".fader",
        (
            d(
                x,
                "between its two screws; the slot on the photo runs 0.1 to the right (ch 1) and 0.25 to the left (ch 2)",
                tol=0.2,
            ),
            photo(y, "TOP", "where the cap stands on the maker photo, corrected for its height; 225 drawn", 0.3),
        ),
        G[g],
        "Channel fader " + g[2],
        slot=dict(x=x, y0=199.3, y1=250.6, w=3.05),
        scale=dict(x0=t0, x1=t1, y0=202.74, y1=247.34, ticks=11, major_every=10, line_mm=0.353, major_line_mm=0.706),
        manual_ref="item 28: 45 mm, dual rail",
    )
    P.place(
        "channel_fader", g + ".fader_body", d(x, "between its screws"), d(224.94, "middle between its screws"), H, parent="cover"
    )
P.put(
    "fader_cap",
    "xfader.fader",
    (
        photo(94.7, "TOP", "where the cap stands on the maker photo, corrected for its height; 111.3 drawn", 0.3),
        photo(278.3, "TOP+TOPD", "middle of the slot 278.18, cap drawn at 278.5", 0.25),
    ),
    G["xf"],
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    z_base=float(H) - 1.3,
    cap=dict(
        w=photo(9.74, "LEFT+RIGHT+FRONT", "across x, as placed", 0.1),
        d=photo(20.2, "FRONT+LEFT", "along y, as placed", 0.1),
        h=photo(16.35, "FRONT+LEFT+RIGHT", "top corners above the plate: 1.45 gap and 14.9 cap", 0.2),
        color="#111112",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    slot=dict(y=278.18, x0=66.0, x1=123.9, w=3.45),
    manual_ref="item 29: 45 mm, mini Innofader",
)
P.place(
    "innofader",
    "xfader.fader_body",
    d(95.0, "middle between its screws"),
    d(278.19, "middle between its screws"),
    H,
    parent="cover",
)

# ---- 13. places: rear and front ---------------------------------------------------------------------------------------------------
RC = [
    "ch2_line_l|Channel 2 line in, left|2",
    "ch2_line_r|Channel 2 line in, right|2",
    "ch2_phono_l|Channel 2 phono in, left|3",
    "ch2_phono_r|Channel 2 phono in, right|3",
    "insert_send_l|Master insert send, left|4",
    "insert_send_r|Master insert send, right|4",
    "insert_return_l|Master insert return, left|4",
    "insert_return_r|Master insert return, right|4",
    "ch1_line_l|Channel 1 line in, left|2",
    "ch1_line_r|Channel 1 line in, right|2",
    "ch1_phono_l|Channel 1 phono in, left|3",
    "ch1_phono_r|Channel 1 phono in, right|3",
    "booth_l|Booth out, left|11",
    "booth_r|Booth out, right|11",
    "record_l|Record out, left|12",
    "record_r|Record out, right|12",
    "aux_l|Aux line in, left|13",
    "aux_r|Aux line in, right|13",
]
for q, (x, z) in zip(RC, RCA_AT):
    id, name, item = q.split("|")
    P.put(
        "rca_socket",
        "rear." + id,
        r_(x, z, "centre of the drawn rings"),
        "rear",
        name,
        face="rear",
        label=dict(line="LINE", phon="PHONO", send="SND", retu="RTN", boot="BOOTH", reco="RECORD", aux_="AUX")[
            (id.split("_", 1)[1] if id[:2] in ("ch", "in") else id)[:4]
        ],
        group_label=id[-1].upper(),
        manual_ref="item " + item,
    )
P.put(
    "xlr_male",
    "rear.master_l",
    r_(107.41, 27.9, "centre of the drawn rings"),
    "rear",
    "Master out, left",
    face="rear",
    label="LEFT",
    group_label="MASTER",
    manual_ref="item 10",
)
P.put(
    "xlr_male",
    "rear.master_r",
    r_(82.45, 27.9, "centre of the drawn rings"),
    "rear",
    "Master out, right",
    face="rear",
    label="RIGHT",
    group_label="MASTER",
    manual_ref="item 10",
)
P.put(
    "mic_combo",
    "rear.mic",
    r_(25.13, 64.6, "centre of the drawn rings"),
    "rear",
    "Microphone in",
    face="rear",
    label="MIC",
    manual_ref="item 6",
)
for id, x, name, ref in (
    ("host", 157.96, "USB-C to the computer", "item 8"),
    ("hub_1", 142.96, "USB-C hub 1", "item 9"),
    ("hub_2", 127.96, "USB-C hub 2", "item 9"),
):
    P.put(
        "usb_c_socket",
        "rear.usb_" + id,
        r_(x, 17.2, "middle of the slot"),
        "rear",
        name,
        face="rear",
        label={"hub_1": "1", "hub_2": "2"}.get(id),
        group_label=None if id == "host" else "HUB",
        manual_ref=ref,
    )
for id, x, c in (("ch2", 115.84, 2), ("ch1", 74.06, 1)):
    P.put(
        "push_switch",
        "rear.usb_in_" + id,
        r_(x, 70.84, "middle of the button"),
        "rear",
        f"USB in of channel {c}: line or phono",
        face="rear",
        label="LN:PH",
        group_label="USB IN",
        manual_ref="item 5",
    )
P.put(
    "power_switch",
    "rear.power",
    r_(173.45, 56.2, "frame; z 56.05 on the photo, 56.34 drawn", 0.2),
    "rear",
    "Power switch",
    face="rear",
    manual_ref="item 1",
)
P.put(
    "dc_socket",
    "rear.dc_in",
    r_(171.41, 20.7, "pin and round hole; the square hole is centred 0.3 lower", 0.1),
    "rear",
    "DC 12 V in",
    face="rear",
    label="DC 12V",
    manual_ref="item 7",
)
P.place("earth_post", "rear.earth", r_(9.91, 36.1, "axis")[0], 0, r_(9.91, 36.1, "axis")[1], face="rear", parent="body")
P.place(
    "cable_clip",
    "rear.cable_clip",
    r_(176.46, 36.2, "screw axis")[0],
    0,
    r_(176.46, 36.2, "screw axis")[1],
    rot=6.5,
    face="rear",
    parent="body",
    note="turns freely round its screw; pictured with the loop toward the edge of the case",
)
P.place("hook_screw", "screw_cable_clip", r_(176.46, 36.2)[0], -1.25, r_(176.46, 36.2)[1], face="rear", parent="body")
P.place(
    "serial_label",
    "rear.serial_label",
    photo(12.65, "REAR", "label", 0.2),
    0,
    photo(10.0, "REAR", "label, raised by 0.25 like the print", 0.2),
    face="rear",
    parent="body",
)
P.put(
    "jack_6_35",
    "front.phones_6_35",
    (drw(170.0, "FRONTD", "centre of the rings", 0.1), drw(21.9, "FRONTD", "centre of the rings", 0.1)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="item 43",
)
P.put(
    "jack_3_5",
    "front.phones_3_5",
    (drw(153.0, "FRONTD", "centre of the rings", 0.1), drw(16.4, "FRONTD", "centre of the rings", 0.1)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="item 43",
)
for i, z in enumerate((70.6, 56.6)):
    P.place(
        "shorting_plug",
        f"shorting_plug_{'lr'[i]}",
        drw(94.95, "REARD", "between send and return", 0.1),
        -6.9,
        drw(z, "REARD", "as the sockets", 0.1),
        face="rear",
        parent="body",
        shown=False,
        note="plugged into the insert loop",
    )
P.place("power_supply", "power_supply", est(95, "lies beside the unit", 50), est(-90, "lies beside the unit", 50), 0, shown=False)

# ---- 14. printing on the top ------------------------------------------------------------------------------------------------------
line = lambda pts, w, what, src="TOPD", face="top", color=WHITE, **kw: P.print(
    "printed_line",
    [round(f(p[i] for p in pts), 3) for f in (min, max) for i in (0, 1)],
    src,
    face=face,
    points=pts,
    line_mm=w,
    color=color,
    title=what,
    **kw,
)
word = lambda t, x0, y0, x1, y1, src="TOPD", face="top", color=WHITE, **kw: P.print(
    "printed_text", [x0, y0, x1, y1], src, face=face, text=t, size_mm=round(min(y1 - y0, 99), 2), color=color, **kw
)
KEYW = {
    "k_on": ("aux.on", "#6df08c"),
    "k_in": ("master.insert", "#6df08c"),
    "k_filter_a": ("aux.filter", "#9ad0ff"),
    "k_filter_1": ("ch1.filter", "#9ad0ff"),
    "k_filter_2": ("ch2.filter", "#9ad0ff"),
    "k_cue_a": ("aux.cue", "#ff8a86"),
    "k_cue_1": ("ch1.cue", "#ff8a86"),
    "k_cue_2": ("ch2.cue", "#ff8a86"),
    "k_hpf": ("filter.hpf", "#ffc07a"),
    "k_lpf": ("filter.lpf", "#ffc07a"),
}
for f in json.load(open(f"{P.raw}/work/print-top.json"))["features"]:
    q = T[f["id"]]
    if f["id"] in KEYW:
        P.print(
            "printed_text",
            q.rect,
            "TOPD",
            text=f["text"],
            size_mm=q.h,
            level=1.53,
            color=KEYW[f["id"]][1],
            title="lit word on the key " + KEYW[f["id"]][0],
        )
    elif f["id"] in ("w_filter", "w_head", "w_xf"):
        P.print(
            "printed_text",
            q.rect,
            "TOPD",
            text=f["text"],
            size_mm=q.w,
            turn_deg=90,
            reads="top to bottom, letters turned 90 degrees clockwise",
            color=WHITE,
        )
    elif f["id"] == "w_csp":
        for t, x0, x1 in (("CUE", 85.93, 90.0), ("SPLIT", 92.0, 97.95), ("PRG", 99.97, 104.07)):
            word(t, x0, 78.41, x1, 80.08)
    else:
        P.text(f["text"], q, color=WHITE)
for x0, x1, y in ((90.8, 91.4, 76.26), (98.45, 99.05, 76.26), (90.75, 91.35, 79.46), (98.6, 99.2, 79.46)):
    line([[x0, y], [x1, y]], 0.22, "dash")
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
for c, r0, r1 in [((x, y), 7.85, 9.3) for x in (60.0, 130.0) for y in (72.6, 102.6, 132.6)] + [
    ((25.0, y), 6.0, 7.02) for y in (72.5, 102.4)
]:
    for k in range(10):  # ten dashes of 20.7 degrees, one every 30 degrees
        line(
            [pol(c, (r0 + r1) / 2, -135 + 30 * k + 20.7 * (i / 6 - 0.5)) for i in range(7)],
            round(r1 - r0, 2),
            "EQ ring dash",
            ends="cut square",
        )
for x in (25.0, 60.0, 130.0):
    for a in range(-120, 121, 30):
        line([pol((x, 47.5), 5.9, a), pol((x, 47.5), 8.1, a)], 0.37, "GAIN tick")
    for s in (-1, 1):
        line([[x + s * 2.95, 52.61], [x + s * 4.0, 54.43], [x + s * 6.02, 54.43]], 0.37, "end tick that runs on to its sign")
for x0, y0, x1, y1 in ((94.6, 82.4, 95.5, 84.4), (98.52, 99.18, 100.31, 101.65), (89.70, 99.13, 91.50, 101.65)):
    a = [[95.05, y0], [95.05, y1]] if y1 < 90 else [[99.0, 99.4], [99.85, 101.4]] if x0 > 95 else [[91.1, 99.4], [90.25, 101.4]]
    line(a, 0.9, "RES tick")
for a in (0, -60, 60, -120, 120):
    line(
        [pol((164.85, 122.8), 6.2, a), pol((164.85, 122.8), 8.1, a)], 0.4, "CUE/MST tick", src="TOP"
    )  # drawn 0.4 longer and 0.2 further back
for x, y, m in (
    (95.02, 146.09, 3.18),
    (87.99, 149.49, 2.58),
    (85.07, 156.58, 2.38),
    (88.1, 163.4, 1.75),
    (102.61, 148.92, 3.86),
    (106.38, 156.51, 4.72),
    (103.49, 164.9, 5.73),
):
    P.print(
        "printed_dots",
        [x - m / 2, y - m / 2, x + m / 2, y + m / 2],
        "TOPD",
        points=[[x, y]],
        dot_mm=m,
        color=WHITE,
        title="FREQ dot: the dots grow clockwise from the lower left",
    )
SEC = [
    [44.3, 23.3],
    [43.42, 24.48],
    [42.94, 25.53],
    [42.71, 26.42],
    [42.61, 27.56],
    [42.61, 247.44],
    [42.7, 248.59],
    [42.92, 249.48],
    [43.39, 250.53],
    [44.3, 251.6],
]
line(SEC, 0.706, "section line")
line([[round(190 - x, 2), y] for x, y in SEC], 0.706, "section line")
line(
    [
        [78.5, 82.7],
        [77.7, 83.6],
        [77.15, 84.7],
        [76.85, 85.85],
        [76.77, 87.0],
        [76.77, 163.7],
        [76.85, 164.7],
        [77.15, 165.75],
        [77.7, 166.8],
        [78.5, 167.65],
    ],
    0.353,
    "filter frame, left",
)
line(
    [[111.45, 82.7], [112.3, 83.6], [112.85, 84.7], [113.15, 85.85], [113.23, 87.0], [113.23, 117.85]],
    0.353,
    "filter frame, right above the word",
)
line(
    [[113.23, 132.45], [113.23, 163.7], [113.15, 164.7], [112.85, 165.75], [112.3, 166.8], [111.45, 167.65]],
    0.353,
    "filter frame, right below the word",
)
line(
    [[180.04, 101.39], [180.61, 102.19], [181.02, 102.99], [181.3, 103.83], [181.46, 104.73], [181.52, 105.6], [181.52, 116.65]],
    0.353,
    "headphones bracket, rear part; drawn to 118.1",
    src="TOP",
)
line(
    [[181.52, 143.75], [181.52, 154.8], [181.46, 155.71], [181.3, 156.61], [181.02, 157.44], [180.61, 158.24], [180.04, 159.05]],
    0.353,
    "headphones bracket, front part; drawn from 142.35",
    src="TOP",
)
line(
    [
        [179.85, 171.75],
        [180.37, 172.46],
        [180.74, 173.13],
        [180.98, 173.72],
        [181.2, 174.52],
        [181.3, 175.41],
        [181.38, 176.3],
        [181.38, 179.0],
    ],
    0.361,
    "crossfader bracket, rear part",
)
line(
    [
        [181.38, 195.0],
        [181.38, 197.6],
        [181.3, 198.55],
        [181.2, 199.45],
        [180.98, 200.24],
        [180.74, 200.83],
        [180.37, 201.5],
        [179.85, 202.21],
    ],
    0.361,
    "crossfader bracket, front part",
)
for pts in (
    [[155.55, 172.45], [159.95, 173.6]],
    [[155.55, 173.6], [159.95, 172.45]],
    [[162.75, 172.0], [167.25, 172.0]],
    [[163.95, 172.1], [162.75, 174.1]],
    [[166.25, 172.1], [167.25, 174.1]],
    [[170.1, 174.1], [170.1, 172.0], [174.65, 172.0], [174.65, 174.1]],
    [[157.82, 175.2], [160.9, 177.2]],
    [[165.02, 175.2], [165.02, 177.2]],
    [[172.2, 175.2], [168.75, 177.2]],
):
    line(pts, 0.35, "crossfader curve sign")
for y0, y1 in ((265.36, 274.06), (282.3, 291.0)):
    line([[95.0, y0], [95.0, y1]], 0.706, "crossfader centre mark")
HP = [[92.52, 119.11], [92.64, 119.07], [93.39, 117.56], [93.54, 117.39], [94.02, 117.73], [97.83, 117.75]]
line(HP, 0.24, "high pass curve under the word", color="#ffc07a", level=1.53)
line(
    [[round(190.05 - x, 2), round(y + 16.02, 2)] for x, y in HP],
    0.24,
    "low pass curve under the word",
    color="#ffc07a",
    level=1.53,
)
P.brand([69.9, 7.8, 120.1, 14.7], "TOPD", "maker name")
P.brand([17.1, 201.3, 25.5, 275.5], "TOPD", "model name with its sign, turned 90 degrees")
P.brand([130.8, 283.7, 147.8, 290.6], "TOPD", "crossfader maker's logo")

# ---- 15. printing on the walls ----------------------------------------------------------------------------------------------------
# x as on the top, z from the desk. Places from the drawing; on the photographed unit the whole pattern lies 0.27 mm lower.
RK = dict(src="REARD", face="rear")
SKIP = {"r_booth", "r_rb", "r_eng", "r_china", "r_serial", "r_trident", "r_laptop", "r_book", "r_warn", "r_polar"}
for f in json.load(open(f"{P.raw}/work/print-rear.json"))["features"]:
    if f["id"] not in SKIP:
        P.text(f["text"], RT[f["id"]], face="rear", color=WHITE)
# photo-only print and labels were read on the photo and raised by the same 0.25 mm, so that everything shares the drawn heights
for t, x0, z0, x1, z1 in (
    ("IN", 115.1, 74.65, 117.0, 76.35),
    ("IN", 73.2, 74.65, 75.0, 76.35),
    ("SERIAL NO:", 14.3, 13.65, 24.3, 15.15),
    ("MADE IN CHINA", 56.0, 7.4, 71.9, 9.05),
    ("ENGINEERED IN ENGLAND BY ALLEN & HEATH LIMITED", 77.2, 7.4, 133.8, 9.05),
):
    word(t, x0, z0, x1, z1, src="REAR", face="rear")
line(
    [
        [151.66, 77.14],
        [151.66, 79.6],
        [151.55, 80.2],
        [151.26, 80.65],
        [150.8, 80.88],
        [150.07, 80.91],
        [117.96, 80.91],
        [117.2, 80.88],
        [116.74, 80.75],
        [116.35, 80.4],
        [116.07, 79.91],
    ],
    0.282,
    "bracket channel 2",
    **RK,
)
line(
    [
        [38.56, 77.14],
        [38.56, 79.59],
        [38.66, 80.2],
        [38.94, 80.65],
        [39.4, 80.88],
        [40.12, 80.91],
        [71.99, 80.91],
        [72.75, 80.88],
        [73.21, 80.75],
        [73.6, 80.4],
        [73.87, 79.91],
    ],
    0.282,
    "bracket channel 1",
    **RK,
)
line(
    [[105.45, 80.95], [109.0, 80.95], [109.65, 80.8], [110.05, 80.4], [110.17, 79.75], [110.17, 77.5]],
    0.3,
    "bracket MASTER INSERT, SND side",
    src="REAR",
    face="rear",
)
line(
    [[84.95, 80.97], [81.6, 80.97], [80.95, 80.8], [80.57, 80.4], [80.45, 79.75], [80.45, 77.5]],
    0.3,
    "bracket MASTER INSERT, RTN side",
    src="REAR",
    face="rear",
)
line(
    [
        [12.95, 64.62],
        [11.7, 64.6],
        [11.16, 64.45],
        [10.75, 64.05],
        [10.64, 63.5],
        [10.63, 47.95],
        [10.75, 47.4],
        [11.18, 47.0],
        [11.7, 46.88],
        [22.87, 46.86],
    ],
    0.282,
    "bracket that joins MIC and AUX",
    **RK,
)
line(
    [[100.74, 46.85], [118.0, 46.85], [118.7, 46.7], [119.15, 46.3], [119.27, 45.7], [119.27, 43.42]],
    0.282,
    "bracket MASTER, LEFT side",
    **RK,
)
line(
    [[89.29, 46.85], [72.3, 46.85], [71.6, 46.7], [71.15, 46.3], [71.01, 45.7], [71.01, 43.42]],
    0.282,
    "bracket MASTER, RIGHT side",
    **RK,
)
for x0, x1, what in ((39.69, 52.17, "bracket RECORD"), (23.73, 36.2, "bracket AUX")):
    line(
        [
            [x0, 43.4],
            [x0, 45.75],
            [x0 + 0.16, 46.35],
            [x0 + 0.5, 46.7],
            [x0 + 1.1, 46.85],
            [x1 - 1.1, 46.85],
            [x1 - 0.5, 46.7],
            [x1 - 0.16, 46.35],
            [x1, 45.75],
            [x1, 43.4],
        ],
        0.282,
        what,
        **RK,
    )
line(
    [[147.41, 30.53], [163.1, 30.53], [163.98, 30.29], [164.28, 29.9], [164.34, 29.29], [164.34, 28.18]],
    0.282,
    "bracket USB, computer side",
    **RK,
)
line(
    [[138.81, 30.53], [123.2, 30.53], [122.35, 30.28], [122.07, 29.9], [122.0, 29.29], [122.0, 28.18]],
    0.282,
    "bracket USB, hub side",
    **RK,
)
hub = (
    [[140.59, 21.96], [138.57, 21.96]],
    [[132.42, 21.96], [130.40, 21.96]],
    [
        [125.6, 21.96],
        [123.4, 21.96],
        [122.5, 21.7],
        [121.85, 21.05],
        [121.63, 20.2],
        [121.63, 12.66],
        [121.85, 11.8],
        [122.5, 11.15],
        [123.4, 10.9],
        [147.43, 10.9],
        [148.33, 11.15],
        [148.98, 11.8],
        [149.2, 12.66],
        [149.2, 20.2],
        [148.98, 21.05],
        [148.33, 21.7],
        [147.43, 21.96],
        [145.3, 21.96],
    ],
)
for pts in hub:
    line(pts, 0.282, "frame HUB, broken at the two screws and at the word", **RK)
line([[149.21, 16.68], [151.72, 16.68]], 0.282, "line from the computer field to the HUB frame", **RK)
P.print(
    "printed_box",
    [151.33, 10.71, 164.43, 22.13],
    "REARD",
    face="rear",
    color=WHITE,
    corner_r=1.0,
    title="white field behind the computer socket",
)
word("7.5W", 155.94, 12.37, 160.23, 13.77, face="rear", color=INK)
for x0, x1, m in ((139.57, 148.57, 144.04), (55.54, 64.54, 60.01)):
    P.print(
        "printed_box",
        [x0, 57.77, x1, 79.79],
        "REARD",
        face="rear",
        color=WHITE,
        corner_r=1.0,
        title="white LINE field behind two sockets",
    )
    P.print(
        "printed_fill",
        [m - 1.5, 61.2, m + 1.5, 66.0],
        "REARD",
        face="rear",
        color="#1a1a1c",
        corner_r=0.05,
        title="dark strip between the two sockets",
    )
    word("LINE", m - 2.55, 77.25, m + 2.57, 79.09, face="rear", color=INK)
P.print(
    "printed_box",
    [53.61, 11.76, 66.39, 47.0],
    "REARD",
    face="rear",
    color=WHITE,
    corner_r=1.0,
    title="white BOOTH field behind two sockets",
)
P.print(
    "printed_fill",
    [58.5, 26.5, 61.5, 31.3],
    "REARD",
    face="rear",
    color="#1a1a1c",
    corner_r=0.05,
    title="dark strip between the two sockets",
)
word("BOOTH", 55.76, 43.74, 64.18, 45.64, face="rear", color=INK)
word("L", 64.46, 40.49, 65.61, 42.34, face="rear", color=INK)
word("R", 64.44, 15.0, 65.89, 16.85, face="rear", color=INK)
for x, z0, z1 in (
    (129.98, 61.1, 66.1),
    (102.09, 61.1, 66.1),
    (88.02, 61.1, 66.1),
    (46.05, 61.1, 66.1),
    (46.0, 26.4, 31.4),
    (29.93, 26.4, 31.4),
):
    P.print(
        "printed_fill",
        [x - 1.5, z0, x + 1.5, z1],
        "REARD",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        title="white bar that joins a left and a right socket",
    )
for x0, x1, h0 in (
    (116.30, 118.93, 1.25),
    (112.98, 115.61, 0.65),
    (74.30, 76.93, 1.25),
    (70.98, 73.61, 0.65),
):  # signs under LN:PH
    line([[x0, 62.14], [x1, 62.14]], 0.25, "sign of the push switch, base line", **RK)
    m = (x0 + x1) / 2
    P.print(
        "printed_fill",
        [m - 0.65, 62.14, m + 0.65, 62.14 + h0],
        "REAR",
        face="rear",
        color=WHITE,
        corner_r=0.02,
        title="sign of the push switch: " + ("raised = LN" if h0 > 1 else "pressed = PH"),
    )
P.print(
    "printed_icon",
    [161.7, 60.95, 164.5, 64.0],
    "REAR",
    face="rear",
    icon="power",
    color=WHITE,
    title="ring open at the top with a short upright line, line 0.4",
)
line([[162.98, 48.53], [162.98, 51.73]], 0.4, "ON mark", **RK)
line([[165.39, 29.9], [169.09, 29.9]], 0.3, "DC sign, full line", **RK)
for x0, x1 in ((165.39, 166.29), (166.80, 167.69), (168.19, 169.09)):
    line([[x0, 29.31], [x1, 29.31]], 0.3, "DC sign, dashes", **RK)
line([[9.9, 27.2], [9.9, 25.5]], 0.3, "earth sign", **RK)
for x0, x1, z in ((6.43, 13.4, 25.5), (8.17, 11.76, 24.0), (9.37, 10.5, 22.5)):
    line([[x0, z], [x1, z]], 0.35, "earth sign", **RK)
ICON = {
    "r_trident": ("usb", "USB tree: disc at the left end as seen, arrow, square and dot branches"),
    "r_laptop": ("laptop", "laptop seen from the front, line 0.25"),
    "r_book": ("manual", "open book with an i: read the manual"),
    "r_warn": ("warning", "triangle with an exclamation mark, line 0.35"),
    "r_polar": ("dc_polarity", "minus ring, open ring with a dot, plus ring: centre plus"),
}
for k, (icon, what) in ICON.items():
    P.print("printed_icon", RT[k].rect, "REARD", face="rear", icon=icon, color=WHITE, title=what)
P.brand([154.9, 76.15, 186.8, 79.85], "REAR", "model name with its sign", face="rear")
FK = dict(src="FRONT", face="front")
line(
    [[152.9, 12.8], [152.9, 10.9], [153.15, 10.2], [153.6, 9.77], [154.3, 9.62], [157.4, 9.62]],
    0.38,
    "bracket to the 3.5 mm socket",
    **FK,
)
line(
    [[170.1, 12.8], [170.1, 10.9], [169.85, 10.2], [169.4, 9.77], [168.7, 9.62], [165.7, 9.62]],
    0.38,
    "bracket to the 6.35 mm socket",
    **FK,
)
P.print(
    "printed_icon",
    [158.55, 8.35, 164.65, 13.85],
    "FRONT",
    face="front",
    icon="headphones",
    color=WHITE,
    title="headband arc 0.3 to 0.6 thick over two split ear cups 1.95 x 2.6",
)
P.brand([20.7, 49.5, 165.9, 65.9], "FRONT", "model name with its sign, large", face="front")
P.brand([62.0, 37.1, 239.1, 61.0], "LEFT", "maker name, letters 22.9 high", face="left")
P.brand([61.6, 37.1, 239.2, 60.9], "RIGHT", "maker name, letters 22.9 high", face="right")
# the underside: x as on the top, y from the rear; read on the photo from below, +-0.4 mm
yb = lambda y: round(150 + (y - 149.87) * 0.99647, 2)
BOT = [
    dict(
        kind="printed_frame",
        rect=[58.2, yb(22.1), 132.9, yb(61.4)],
        line_mm=0.4,
        corner_r=3.5,
        src="T_BOT",
        title="frame round the approvals",
    )
]
for t, x0, y0, x1, y1 in (
    ("This device complies with Part 15 of the FCC Rules. Operation is subject to the following", 63.0, 25.6, 128.1, 27.5),
    ("two conditions:", 90.0, 27.75, 101.25, 29.3),
    ("(1) this device may not cause harmful interference, and", 75.25, 29.8, 115.8, 31.8),
    ("(2) this device must accept any interference received, including interference that may cause", 61.5, 31.9, 129.5, 33.9),
    ("undesired operation", 88.6, 34.1, 103.1, 36.0),
    ("CAN ICES-3 (B)/NMB-3 (B)", 85.6, 37.0, 105.7, 39.0),
    ("ENGINEERED IN ENGLAND BY", 86.1, 63.6, 105.1, 65.0),
    ("MADE IN CHINA", 90.5, 72.5, 100.7, 73.9),
):
    BOT.append(
        dict(
            kind="printed_text",
            text=t,
            rect=[x0, yb(y0), x1, yb(y1)],
            size_mm=round((y1 - y0) * (0.72 if any(c in t for c in "gjpqy(") else 0.95), 2),
            src="T_BOT",
            reads="upright when the unit is tipped back over its rear edge",
        )
    )
for icon, x0, y0, x1, y1 in (
    ("rcm", 109.2, 42.2, 118.0, 48.7),
    ("crossed_bin", 98.2, 41.6, 105.2, 48.6),
    ("ce", 85.9, 42.5, 94.8, 48.6),
    ("ukca", 73.1, 41.5, 80.3, 48.6),
    ("ten years in a circle", 103.1, 51.8, 111.2, 59.0),
    ("not for tropics", 92.1, 51.8, 99.2, 58.9),
    ("below 2000 m", 79.8, 51.8, 87.0, 59.0),
):
    BOT.append(dict(kind="printed_icon", icon=icon, rect=[x0, yb(y0), x1, yb(y1)], src="T_BOT"))
BOT.append(
    dict(
        kind="brand_mark",
        rect=[75.5, yb(66.0), 115.6, yb(71.4)],
        what="maker name",
        note="leave blank: never draw a maker logo",
        src="T_BOT",
    )
)
P.extra["bottom_panel"] = dict(
    prints=BOT,
    color=WHITE,
    note="x as on the top, y from the rear edge; read on one photo from below, +-0.4 mm. The white code label is the piece bottom.code_label.",
)

# ---- 16. proof and words ----------------------------------------------------------------------------------------------------------
for k, f in (
    ("TOP", "top"),
    ("FRONT", "front"),
    ("REAR", "rear"),
    ("LEFT", "left"),
    ("RIGHT", "right"),
    ("K3", "k3"),
    ("HDR", "hdr"),
    ("T_TOP", "tt"),
    ("T_REAR", "tr"),
    ("T_FRONT", "tn"),
    ("T_LEFT", "tl"),
    ("T_FL", "ta"),
    ("T_FR", "tb"),
    ("T_BACK", "tc"),
    ("T_HIGH", "td"),
    ("T_BOX", "te"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json", note=json.load(open(f"{P.raw}/work/cam-{f}.json")).get("note"))
P.gaps = [
    "No picture of the inside was found (maker, Thomann, the user guide, reviews): the bodies of the faders, the circuit boards, the inner flanges of the pan and the way the pots are held stay open.",
    "The drawings show a push tab on the MIC socket, a rocker that stands out 7.42 mm and the older words USB / CH 3/4 and USB / CH 1/2; the photographed units have no tab, 5.9 mm and USB / IN. The photos were followed.",
    "On the maker's photo the whole rear wall pattern (print and holes) sits 0.27 mm lower than drawn (39 words, all the same way), the gold RCA sleeves 0.55 and the white push buttons up to 0.9 mm: they hang a little low in their holes. The packet keeps the drawn places.",
    "Places on the underside come from one photo: +-0.4 mm; how deep its field is pressed in is taken over from the side walls.",
    "The LPF key was seen only unlit and the PK! bars were not seen lit: their colours are taken from HPF and from the usual red.",
    "Depth of the socket cups, of the slide-switch floor and of the DC socket behind the wall: estimates.",
    "The web page of the user guide turns our tool away (bot check); its drawings and the guide as pdf opened.",
]
P.brief = dict(
    summary="Small black steel two-channel mixer, 190 x 300 mm, with pressed fields in the walls, tall fluted knobs, glowing framed keys, one slim cap on all three faders and three USB-C sockets.",
    start_from="allen-heath-xone-24 (same case, panel, knobs, keys and faders; this one adds the USB row at the rear and a third place on the input switches).",
    new_shapes=[
        "Pan with sunk fields on the front, sides and bottom.",
        "Tall fluted knob with a let-in pointer and its wide sister.",
        "Framed glowing key.",
        "Roof-shaped slide switch lever, here also with a middle place.",
        "Slim hollow-faced fader cap.",
        "USB-C slot with a bright shell.",
        "White square push button.",
    ],
)
P.play = [
    "MIC / USB / AUX and PH / USB / LN: choose the source of each channel.",
    "ON: switches the mic / USB / aux channel in.",
    "FILTER: sends the channel to the filter.",
    "CUE: sends the channel to the headphones.",
    "HPF / LPF: high pass and low pass filter, both together make a band pass.",
    "FREQ: filter frequency, RES: resonance from MILD to WILD.",
    "IN: closes the master insert loop over an outside effect.",
    "SPLIT CUE: cue left, programme right in the headphones.",
    "Curve switch: slow, medium or fast crossfader cut; ON / OFF takes the crossfader out.",
    "Hold both channel CUE keys while switching on: the FILTER keys then choose the USB mode (stream, DVS, DAW).",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
