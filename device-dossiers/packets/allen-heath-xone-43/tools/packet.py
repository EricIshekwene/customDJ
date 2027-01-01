"""Allen & Heath Xone:43 packet. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-43/ (links and checksums are in sources.json).
Sister: allen-heath-xone-43c (same case, same top; other rear and two extra signs). The same part ids are meant to be used in both.

Axes: x from the left side, y from the rear wall toward the player, z up from the desk. Rear x counts as on the top.
Method: page 15 of the user guide holds two true-to-scale CAD pictures (top 5.0703 px/mm, rear 5.9063 px/mm): plan, rear and heights come from them.
The walls came from Thomann's 3,000 px photos, each solved on 47 to 168 printed marks of the flat top (0.03 to 0.13 mm rms on the plate).
"""

import os, sys
import numpy as np

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-43"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources -----------------------------------------------------------------------------------------------------------
UG = "XONE-43_me.pdf"
P.source(
    "GTOP",
    UG,
    page=15,
    title="User guide AP9968, p.15: front panel drawing (true-to-scale CAD picture, 5.0703 px/mm)",
    tag="drw",
    tol=0.1,
)
P.source(
    "GREAR",
    UG,
    page=15,
    title="User guide AP9968, p.15: rear panel drawing (true-to-scale CAD picture, 5.9063 px/mm)",
    tag="drw",
    tol=0.1,
)
P.source("GSPEC", UG, page=16, title="User guide AP9968, p.16: specifications, sizes and weight", tag="pub")
P.source(
    "GFADE",
    UG,
    page=21,
    title="User guide AP9968, p.21 to 23: crossfader replacement, photos of the side, underside, inside and crossfader bracket",
    kind="manual",
)
P.source("QS", "download_291476.pdf", page=1, title="Quick start guide AP9561", kind="manual")
P.source(
    "BRO", "Xone43-43C-Brochure-AP10079-Web.pdf", page=4, title="Maker brochure AP10079: sizes, weight, functions", tag="pub"
)
for k, what in dict(
    TH446="straight from above",
    TH391="from the front and above",
    TH436="from the front right",
    TH441="from the front left",
    TH421="from the rear and above",
    TH451="straight rear",
    TH456="close-up: fader, meter, headphone sockets",
    TH461="close-up: mic and aux sockets, rear left corner",
    TH471="close-up: filter keys, front right corner",
    TH481="close-up: main meter, EQ knobs",
    TH496="close-up: rear sockets",
).items():
    P.source(k, f"thomann_9957{k[2:]}.jpg", title=f"Thomann studio photo 3,000 px, {what}", tag="photo", tol=0.3)
P.source("EFRONT", "energyson_xone-43_c7a362.jpg", title="Maker picture, straight front, 1,685 px", tag="photo", tol=0.4)
P.source("EREAR", "energyson_xone-43.jpg", title="Maker picture, straight rear, 1,685 px")
P.source(
    "SREAR",
    "sera_allen-_-heath-xone-43c-reverse-xl.jpg",
    title="Maker picture, straight rear of the sister Xone:43C (same case and feet)",
    tag="photo",
    tol=0.5,
)
P.source(
    "BREAR",
    "bonedo_Allen_u_Heath_Xone43C_Backpanel_Total.jpg",
    title="Test photo of the whole rear of the sister Xone:43C on a table (same case and feet), 3,825 px",
    tag="photo",
    tol=0.5,
)
P.source("ETOP", "co_allen-heath-xone-43.jpg", title="Maker picture, straight from above, 2,400 px")
P.source("HOL", "imageflux_20260905_155311.jpg", title="Used unit, left side", tag="photo", tol=0.6)
P.source("HOR", "imageflux_20260905_155326.jpg", title="Used unit, right side")
P.source("SOL", "sonovente_47077-3.jpg", title="Shop photo, left side")
P.source(
    "DSW",
    "djworx_IMG_4786.jpg",
    title="Close-up of the crossfader curve switch (sister Xone:43C, same part)",
    tag="photo",
    tol=0.2,
)
P.source("DKN", "djworx_IMG_4784.jpg", title="Close-up of a TRIM knob and slide switch (sister Xone:43C, same parts)")
P.source(
    "DFX", "djworx_IMG_4779.jpg", title="Close-up of the X:FX knob, XFADE switch and FILTER key (sister Xone:43C, same parts)"
)
P.source("DXF", "djworx_IMG_4753.jpg", title="Close-up of the crossfader (sister Xone:43C, same case)")
P.source("DMIC", "djworx_IMG_4783.jpg", title="Close-up of the mic and aux sockets (sister Xone:43C, same parts)")
P.source("DST", "djworx_IMG_4788.jpg", title="Close-up of the crossfader maker's sticker")
P.source(
    "SFOOT",
    "bopdj__allen_heath_ak8830_replacement_foot_for_xone-43_43c_db2.jpg",
    title="Spare foot AK8830 from below",
    tag="photo",
    tol=0.8,
)
P.source(
    "SXF", "bopdj_allen_heath_ai11470_crossfader_for_xone_96.jpg", title="Spare crossfader AI11470 of the Xone:96 and Xone:43C"
)
P.source(
    "AB5564",
    url="https://www.fullcompass.com/prod/506956-allen-heath-ab5564",
    title="Allen & Heath spare case screw AB5564, M3 x 12 (link only)",
    kind="page",
)
P.source(
    "KNOBS",
    url="https://support.allen-heath.com/hc/en-gb/articles/7453585912337",
    title="Allen & Heath spare knobs and fader caps (link only)",
    kind="page",
)
NTK = "https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf"
P.source("NTKM", url=NTK + "#page=19", title="Neutrik connector guide p.19: XLR male, A series", kind="page")
P.source("NTKX", url=NTK + "#page=32", title="Neutrik connector guide p.32: panel cut-outs, A series", kind="page")
P.source(
    "PJRAS",
    url="https://raw.githubusercontent.com/tbdtechpro/tbd-kicad/HEAD/tools/build_models.py",
    title="Switchcraft Bulletin 535 p.3 (PJRAS2X2S01), transcribed: block of four RCA sockets",
    kind="page",
)
P.source(
    "WROCK",
    url="https://www.we-online.com/catalog/datasheet/471016264142.pdf",
    title="Wurth WS-RSTV rocker switch, 13 x 19 mm cut-out: data sheet",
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
    title="Innofader fitting page: fits this mixer, screws and stem",
    kind="page",
)
P.source(
    "POT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK097_Single_Horizontal.kicad_mod",
    title="9 mm pot with M7 bushing: footprint sizes",
    kind="page",
)
P.source(
    "DIN464",
    url="https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    title="DIN 464 knurled thumb screw M4: data sheet",
    kind="page",
)
P.source(
    "BUMPON",
    url="https://multimedia.3m.com/mws/media/1994157O/3m-bumpon-protective-products-brochure-english.pdf",
    title="3M Bumpon brochure: standard rubber feet",
    kind="page",
)
P.source(
    "CKOS",
    url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Button_Switch_THT.3dshapes/SW_E-Switch_EG1224_SPDT_Angled.step",
    title="Slide switch of the same class (E-Switch EG1224)",
    kind="page",
)
P.source(
    "RS60",
    url="https://tech.alpsalpine.com/e/products/detail/RS6011YA9A07/",
    title="Alps slide pot RS60 series: steel body with a 45 mm sister",
    kind="page",
)

# ---- 2. body --------------------------------------------------------------------------------------------------------------
W = pub(320, "GSPEC", "specifications, 320 mm; the drawing gives the scale from it", 0.5)
D = drw(358.0, "GTOP", "case without sockets: 357.97 at the scale of the width; the photo from above gives 358.1", 0.3)
DRAWN_FOOT = 4.15  # the rear drawing shows small stand-in feet, 20.7 wide and 4.15 high; the real unit stands on AK8830 feet
FOOT = photo(
    6.7, "BREAR+SREAR+EREAR+EFRONT", "base plate to desk, perspective taken out: 6.5, 6.6, 6.7 and 7.0 in four photos", 0.6
)
LIFT = round(
    float(FOOT) - DRAWN_FOOT, 2
)  # heights read on the drawing or in the solved photos count from the drawn foot; on_desk() adds this once
H = photo(92.18 + LIFT, "GREAR+BREAR+SREAR+EREAR+EFRONT", "88.03 drawn from the base plate to the top face + the real foot", 0.6)
HF = float(H)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:43",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=2,
    mixer_channels=4,
    year_released=pub(2015, "GSPEC", "the guide AP9968 issue 1 is dated 2015"),
    status="current",
    naming='Show as "in the style of a 4-channel analogue DJ mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(10.2, "GTOP", "outer corner, circle fitted", 0.1),
    published=dict(
        width_mm=W,
        depth_mm=pub(370, "GSPEC", "with the earth post and the rear sockets"),
        height_mm=pub(
            110,
            "GSPEC",
            "with knobs; this is the drawing with its 4.15 mm stand-in feet. The listed 106 is the height without feet (106.05 drawn)",
        ),
        weight_kg=pub(5.1, "GSPEC", "the brochure says 5.2"),
    ),
    measured=dict(
        overall_height_mm=photo(
            110.2 + LIFT,
            "GREAR+BREAR+SREAR+EREAR+EFRONT",
            "highest knob above the desk: 106.05 drawn above the base plate + the real foot",
            0.6,
        ),
        height_without_feet_mm=drw(106.05, "GREAR", "base plate to the highest knob", 0.1),
        case_height_mm=drw(88.03, "GREAR", "base plate to top face", 0.1),
        depth_with_earth_post_mm=photo(367.9, "TH421", "post 9.9 in front of the rear wall", 0.5),
    ),
    feet=dict(count=4, dia_mm=39.5, centres_mm=[[40, 41], [280, 41], [40, 321.5], [280, 321.5]]),
    engine=dict(
        body_color="#19191b",
        face_color="#1b1b1d",
        top_color="#1f1f22",
        legend_color="#eef0f2",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm",
        finish="black powder coat, fine leather grain, satin; darker smooth black printed fields under the framed groups",
        color="#1f1f22",
        src="TH446",
    ),
    dict(
        part="case",
        material="folded steel sheet, about 2 mm (est)",
        finish="black powder coat, fine grain, satin",
        color="#19191b",
        src="TH441",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 30 W max",
    weight_kg=5.1,
    channels="4 stereo + 1 mic/aux",
    channel_fader="45 mm stereo VCA",
    crossfader="45 mm VCA, replaceable, Innofader compatible",
    meter="4 x 9 LEDs and 2 x 9 LEDs, -20 to +10 dB",
    filter="VCF: HPF, BPF, LPF",
)
P.io = [
    dict(panel="rear", what="channel 1 to 4 PHONO and LINE in, RCA pairs", count=8),
    dict(panel="rear", what="X:FX return and send, RCA pairs", count=2),
    dict(panel="rear", what="RECORD and BOOTH out, RCA pairs", count=2),
    dict(panel="rear", what="MASTER out, XLR male", count=2),
    dict(panel="rear", what="mains inlet IEC C14", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="top", what="MIC in, XLR female", count=1),
    dict(panel="top", what="AUX in, RCA pair", count=1),
    dict(panel="top", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("height with knobs, as drawn on its stand-in feet (rear drawing)", 110.2, 110, "GSPEC", 0.5)
P.check("depth with earth post (358.0 + 9.9)", 367.9, 370, "GSPEC", 1.0)
P.check(
    "depth over width of the case: photo from above (3224 / 2881 px) against the drawing (357.97 / 320)",
    1.1191,
    1.1187,
    "GTOP",
    0.3,
)
P.check("RCA pitch on the rear", 13.97, 14.0, "PJRAS", 0.6)
P.check("LED pitch (nine LEDs, 60.01 mm in all)", 7.50, 7.5, "GTOP", 0.5)

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
WHITE, INK, ORANGE, FIELD = "#eef0f2", "#101012", "#e8801e", "#0c0c0e"
tx, ty = lambda px: round((px - 1.45) / 5.0703, 2), lambda py: round((py - 1.75) / 5.0703, 2)
G_ = lambda v, tol=0.1, how="read on the drawing": drw(v, "GTOP", how, tol)
GR = lambda v, tol=0.1, how="read on the drawing": drw(v, "GREAR", how, tol)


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
    f = lambda i: (point + valley) / 4 + (point - valley) / 4 * math.cos(12 * math.pi * i / n)
    return [[round(f(i) * math.cos(2 * math.pi * i / n), 3), round(f(i) * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def inset(poly, k):
    """a closed outline (counter-clockwise) moved k mm inward along its own normals"""
    out, n = [], len(poly)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = poly[i - 1], poly[i], poly[(i + 1) % n]
        u, v = (bx - ax, by - ay), (cx - bx, cy - by)
        lu, lv = math.hypot(*u) or 1, math.hypot(*v) or 1
        nx, ny = -(u[1] / lu + v[1] / lv), u[0] / lu + v[0] / lv
        q = math.hypot(nx, ny) or 1
        c = max(0.6, q / 2)
        out.append([round(bx + nx / q * k / c, 3), round(by + ny / q * k / c, 3)])
    return out


def clean(poly):
    return [q for i, q in enumerate(poly) if math.dist(q, poly[i - 1]) > 0.02]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
circle = lambda x, y, d, n=40: arc(x, y, d / 2, 0, 360 * (n - 1) / n, n - 1)


def pill(x, y, length, w, deg):
    """slot with round ends; length over all, deg = rise to the right"""
    c, s, h = math.cos(math.radians(deg)), math.sin(math.radians(deg)), (length - w) / 2
    return arc(x + h * c, y + h * s, w / 2, deg - 90, deg + 90, 6) + arc(x - h * c, y - h * s, w / 2, deg + 90, deg + 270, 6)


def rrect(x, y, w, d, r):
    return (
        arc(x + w / 2 - r, y + d / 2 - r, r, 0, 90, 5)
        + arc(x - w / 2 + r, y + d / 2 - r, r, 90, 180, 5)
        + arc(x - w / 2 + r, y - d / 2 + r, r, 180, 270, 5)
        + arc(x + w / 2 - r, y - d / 2 + r, r, 270, 360, 5)
    )


# ---- 4. case ---------------------------------------------------------------------------------------------------------------
Z0 = float(FOOT)
SINK = est(1.1, "the print on the sunk field lies about 1 mm deeper than the wall in the solved photos (shift 1.0 to 1.3)", 0.4)
SHEET = est(2.0, "as the top plate (2.02 drawn); the rear posts measure 2.2 on the drawing", 0.4)
LAYERS = [0.85, 0.42, 0.16, 0.03]  # how far the folded edge draws back in the four outer layers: a 1 mm bend


def field(u0, u1, z0, z1, zr, us, r=10.0, rs=9.0, dips=()):
    """pressed field, counter-clockwise: lower edge z0 up to u = us, then a 45 degree step up to zr"""
    c = math.cos(math.radians(45))
    p = arc(u0 + r, z0 + r, r, 180, 270) + arc(us, z0 + rs, rs, 270, 315, 4)
    a = [us + rs * c, z0 + rs * (1 - c)]
    run = zr - z0 - 2 * rs * (1 - c)
    p += arc(a[0] + run + rs * c, zr - rs, rs, 135, 90, 4) + arc(u1 - r, zr + r, r, 270, 360) + arc(u1 - r, z1 - r, r, 0, 90)
    for m in sorted(dips, reverse=True):
        p += [[round(m + 13 - i * 26 / 12, 2), round(z1 - 2.0 * (1 - math.cos(2 * math.pi * i / 12)), 3)] for i in range(13)]
    return clean(p + arc(u0 + r, z1 - r, r, 90, 180))


def wall(u0, u1, n0, n1, deep, holes, slots=(), uc=0.0, zc=0.0, rounds=()):
    """a wall of flat layers from inside to outside; n0, n1 = the two relief notches; deep = pressed field or None. y counts down as you look at it"""

    def outline(e):
        q = [
            [u0, 6.2],
            [n0 - 0.95, 6.2],
            [n0 - 0.95, 9.23],
            [n0 + 0.95, 9.23],
            [n0 + 0.95, 8.3 + e],
            [n1 - 0.95, 8.3 + e],
            [n1 - 0.95, 9.23],
            [n1 + 0.95, 9.23],
            [n1 + 0.95, 6.2],
            [u1, 6.2],
        ]
        return q + [
            [u1, 90.1],
            [n1 + 0.95, 90.1],
            [n1 + 0.95, 87.07],
            [n1 - 0.95, 87.07],
            [n1 - 0.95, 89.3 - 1.6 * e],
            [n0 + 0.95, 89.3 - 1.6 * e],
            [n0 + 0.95, 87.07],
            [n0 - 0.95, 87.07],
            [n0 - 0.95, 90.1],
            [u0, 90.1],
        ]

    loc = lambda L: [[round(u - uc, 3), round(zc - z, 3)] for u, z in L]
    S = [dict(xy=loc(outline(0)), holes=[loc(h) for h in list(holes) + list(slots) + list(rounds)], h=0.9)]
    for i, e in enumerate(LAYERS[::-1]):
        S.append(
            dict(
                xy=loc(outline(e)),
                holes=[loc(h) for h in list(holes) + list(rounds) + ([inset(deep, 1.75 - 0.5 * i)] if deep else [])],
                h=0.275,
                at=[0, 0, round(0.9 + 0.275 * i, 3)],
            )
        )
    return S


FF = field(18.1, 301.9, 18.5, 72.4, 27.8, 202.0)  # front, x from the left
FRONT_SLOTS = [pill(33.5 + 10 * i, 26.8, 11.6, 2.0, 30) for i in range(18)]
FSX = (79.2, 240.8)
HOLES_Y = (60.8, 177.6, 297.0)
mir = lambda poly, m: [[round(m - u, 3), z] for u, z in poly][::-1]
SF = mir(field(18.0, 323.4, 16.7, 72.4, 27.8, 204.5, dips=[358 - y for y in HOLES_Y]), 358)  # left side, y from the rear
SIDE_SLOTS = [pill(149.3 + 10 * i, 26.8, 11.6, 2.0, -30) for i in range(18)]
MID = 48.15  # middle of the walls, counted from the drawn foot like all numbers in wall()
BASEP = dict(xy=rrect(0, 0, 320, 358, 10.2), h=2.03)


def corner(sx, sy, tail):
    """a round corner of the wall with a straight piece along the side (tail mm), seen from above; sx, sy = -1 / 1"""
    o, i = arc(0, 0, 10.2, 0, 90, 10), arc(0, 0, 8.2, 90, 0, 10)
    q = ([[10.2, -tail]] if tail else []) + o + i + ([[8.2, -tail]] if tail else [])
    q = [[round(sx * (149.8 + u), 3), round(sy * (168.8 + v), 3)] for u, v in q]
    return q if sx * sy > 0 else q[::-1]


POSTS = lambda sy, tail: [dict(xy=corner(sx, sy, tail), h=83.93, at=[0, 0, 2.06]) for sx in (-1, 1)] + [
    dict(
        xy=[
            [round(sx * (149.8 + u), 3), round(sy * (168.8 + v), 3)]
            for u, v in arc(0, 0, 10.25, 0, 90, 10) + arc(0, 0, 8.7, 90, 0, 10)
        ],
        h=2.1,
        at=[0, 0, 85.98],
    )
    for sx in (-1, 1)
]
WREF = [
    ("TH391", "front wall, solved camera"),
    ("TH441", "left wall, solved camera"),
    ("TH436", "right wall, solved camera"),
    ("HOL", "left side of a used unit"),
    ("EFRONT", "straight front"),
    ("GFADE", "side, underside and opened case"),
]
WMAT = dict(material="folded steel sheet, about 2 mm", colour="#19191b", finish="black powder coat, fine grain, satin")
P.part(
    "case_base",
    "Rear half of the case: base plate with the two rear corners",
    "chassis",
    dict(w=W, d=D, h=GR(88.03, 0.1, "base plate to top face")),
    look=dict(type="chassis"),
    dims=dict(
        base_plate_t=GR(2.03),
        corner_r=G_(10.2),
        rear_wrap_y=photo(15.3, "TH441+TH436+HOL", "the rear sheet runs round the corner up to here", 0.5),
        post_top_t=G_(2.2, 0.2, "bright arc that stays visible round the notched corner of the top plate"),
        sheet_t=SHEET,
    ),
    profile=dict(
        kind="folded sheet",
        solids=[BASEP] + POSTS(-1, 5.1),
        base="underside of the base plate, 6.7 mm above the desk; x and y from the middle",
        c="drw",
        src="GREAR+GTOP",
        tol=0.3,
    ),
    **WMAT,
    detail=[
        "Base plate, rear wall and rear corners are one folded sheet; the front half (front wall and both sides) is another one. They meet in an upright 0.8 mm seam 15.7 mm from the rear on each side.",
        "At all four corners the wall runs up to the level of the top plate: the plate has a stepped notch there (10.5 mm along each edge), and a dark line of about 0.5 mm runs between plate and corner.",
    ],
    refs=WREF[1:] + [("GTOP", "corner arcs"), ("GREAR", "base plate and gap lines")],
    build=[
        "Rounded plate 320 x 358 x 2, corner radius 10.2.",
        "Raise the rear wall and bend it round both corners up to y = 15.3.",
        "Cut the four corner arcs so that they end flush with the top plate.",
    ],
    unknown=["inner flanges and stand-offs (seen only on small guide photos)"],
)
P.part(
    "case_front_corners",
    "Front half of the case: the two round front corners",
    "chassis",
    dict(
        w=W,
        d=est(10.2, "only the two corners; the walls are pieces of their own", 0.3),
        h=GR(86.0, 0.1, "from the base plate to the top face"),
    ),
    look=dict(type="chassis"),
    dims=dict(corner_r=G_(10.2), sheet_t=SHEET),
    profile=dict(
        kind="folded sheet",
        solids=[{**q, "at": [0, 0, q["at"][2] - 2.06]} for q in POSTS(1, 0)],
        base="0.03 mm above the base plate; x and y from the middle of the unit",
        c="drw",
        src="GTOP+GREAR",
        tol=0.3,
    ),
    **WMAT,
    detail=["There is no seam at the front corners: join wall_front, the corners and both wall_side pieces into one sheet."],
    refs=WREF[:3] + [("GTOP", "corner arcs")],
    build=["Quarter pipe, radius 10.2 outside, 2 mm sheet, joined to the front wall and the side wall."],
)
NOTCH = dict(
    slit_top_h=photo(0.9, "HOL+TH391", "dark line between the folded edge and the plate", 0.5),
    notch_w=GR(1.9, 0.2, "relief slot at each end of the folded edge"),
    slit_h=GR(2.1, 0.4, "dark slit between base plate and wall, 8.75 to 10.85 above the desk"),
    edge_z0=GR(9.23 + LIFT, 0.1, "lower bend line"),
    edge_z1=GR(87.07 + LIFT, 0.1, "upper bend line"),
    sheet_t=SHEET,
)
FLD = dict(
    field_step=SINK,
    field_corner_r=photo(10.0, "EFRONT+HOL", "outer corner", 1.0),
    field_step_w=photo(1.75, "EFRONT+TH441", "from the soft outer bend to the sharp inner edge", 0.4),
    field_z0=photo(18.5 + LIFT, "EFRONT+TH391", "outer lower edge, front wall", 1.0),
    field_z0_side=photo(
        16.7 + LIFT, "TH441+TH436", "outer lower edge, side walls: 2 mm farther from the slots than on the front", 1.2
    ),
    field_z1=photo(72.4 + LIFT, "TH391+TH441+TH436", "outer upper edge", 0.8),
    field_z0_raised=photo(27.8 + LIFT, "TH391+TH441+TH436", "raised part of the lower edge", 1.0),
    slope_deg=photo(45, "EFRONT+HOL", "straight part between two 9 mm arcs", 6),
    slot_w=photo(2.0, "TH391+EFRONT", "vent slot", 0.2),
    slot_len=photo(11.6, "TH391+EFRONT", "over the round ends", 0.4),
    slot_pitch=photo(10.0, "TH391+TH441+TH436", "18 slots, 10.02 measured", 0.05),
    slot_deg=photo(30, "TH391+EFRONT", "27 to 31", 3),
)
P.part(
    "wall_front",
    "Front wall with its sunk field and 18 vent slots",
    "panel",
    dict(w=photo(299.6, "TH391", "between the two corners", 0.5), d=GR(83.9, 0.2, "height of the wall"), h=SHEET),
    look=dict(type="panel"),
    dims={
        **NOTCH,
        **FLD,
        "field_x0": photo(18.1, "EFRONT+TH391", "outer edge", 0.6),
        "field_x1": photo(301.9, "EFRONT+TH391", "outer edge", 0.6),
    },
    profile=dict(
        kind="layers",
        solids=wall(10.2, 309.8, 19.05, 300.95, FF, [circle(x, 84.2, 5.7) for x in FSX], FRONT_SLOTS, 160, MID),
        base="inner face of the wall",
        c="photo",
        src="TH391+EFRONT",
        tol=0.5,
    ),
    **WMAT,
    detail=[
        "The field is pressed INWARD by about 1.1 mm: soft outer bend, sharp inner edge.",
        "The lower right corner of the field is stepped up by 9.3 mm over a 45 degree slope beside the last vent slot.",
        "18 slots lean to the right (/), first middle at x 33.5, last at x 203.5, 29.35 above the desk (+/-0.8).",
        "Two countersunk Torx screws near the top edge.",
        "Top and bottom edges are folded inward between two relief slots; the end pieces stay flat.",
    ],
    refs=[WREF[0], WREF[4], ("GFADE", "case halves"), ("DST", "sticker place")],
    build=[
        "Sheet 299.6 x 83.9 x 2 with folded edges.",
        "Press the field inward.",
        "Cut 18 slots 11.6 x 2.0 at 30 degrees.",
        "Two countersunk holes at x 79.2 and 240.8, 86.75 above the desk.",
    ],
)
P.part(
    "wall_side",
    "Side wall with its sunk field, 18 vent slots and three ear holes",
    "panel",
    dict(
        w=photo(331.7, "TH441+TH436", "from the seam at the rear to the front corner", 0.6),
        d=GR(83.9, 0.2, "height of the wall"),
        h=SHEET,
    ),
    look=dict(type="panel"),
    dims={
        **NOTCH,
        **FLD,
        "field_y0": photo(34.6, "TH441+TH436+HOL", "outer rear edge", 0.8),
        "field_y1": photo(340.0, "TH441+TH436+HOL", "outer front edge", 0.8),
        "hole_dia": photo(4.0, "TH441+TH436", "three plain holes", 0.3),
        "dip_depth": photo(4.0, "HOL+TH441", "the field edge gives way under each hole", 0.8),
    },
    profile=dict(
        kind="layers",
        solids=wall(
            16.1,
            347.8,
            28.35,
            339.95,
            SF,
            [circle(20.3, z, 5.7) for z in (78.2, 18.2)],
            SIDE_SLOTS,
            181.95,
            MID,
            [circle(y, 74.7, 4.0, 24) for y in HOLES_Y],
        ),
        base="inner face of the wall; drawn as the left side",
        c="photo",
        src="TH441+TH436+HOL",
        tol=0.8,
    ),
    **WMAT,
    detail=[
        "Same sunk field as the front, here the rear part of its lower edge is raised.",
        "Three plain 4 mm holes at y 60.8, 177.6 and 297.0 (for rack ears); the upper edge of the field dips under each one.",
        "18 slots fall toward the front on the left side, first middle at y 149.3, last at y 319.3, 29.35 above the desk (+/-1); the right side is the mirror image.",
        "Two countersunk Torx screws near the rear seam.",
    ],
    refs=[WREF[1], WREF[2], WREF[3], ("HOR", "right side of a used unit"), ("GFADE", "both rear screws close up")],
    build=[
        "Sheet 331.7 x 83.9 x 2 with folded edges.",
        "Press the field inward with its three dips.",
        "Cut 18 slots, three 4 mm holes and two countersunk holes.",
        "Mirror it for the right side.",
    ],
)
RX = [242.31, 183.81, 125.32, 66.82]  # screw of the socket blocks, channel 1 to 4
RCAS = [(x + s * 6.98, z) for x in RX for s in (1, -1) for z in (74.55, 60.54)] + [
    (x, z) for x in (103.85, 89.85, 73.86, 59.86) for z in (34.2, 20.3)
]
XL, XR = (164.94, 26.2), (129.92, 26.19)
rh = (
    [circle(320 - x, z, 10.9) for x, z in RCAS]
    + [circle(320 - x, z, 22.2, 48) for x, z in (XL, XR)]
    + [
        rrect(320 - 297.48, 65.7, 13.2, 19.4, 0.4),
        rrect(320 - 269.99, 29.36, 27.97, 19.0, 0.8),
        rrect(320 - 274.0, 65.67, 6.98, 3.0, 1.0),
    ]
)
P.part(
    "wall_rear",
    "Rear wall with its openings",
    "panel",
    dict(w=GR(299.6, 0.3, "between the two corners"), d=GR(83.9, 0.2, "height of the wall"), h=SHEET),
    look=dict(type="panel"),
    dims={
        **NOTCH,
        "rca_hole_dia": GR(10.9),
        "xlr_hole_dia": GR(22.2, 0.2),
        "lock_slot_w": GR(6.98),
        "lock_slot_h": GR(3.0),
        "inlet_w": GR(27.97),
        "inlet_h": GR(19.0),
    },
    profile=dict(
        kind="layers",
        solids=wall(10.2, 309.8, 19.05, 300.95, None, rh, (), 160, MID),
        base="inner face of the wall",
        c="drw",
        src="GREAR",
        tol=0.2,
    ),
    **WMAT,
    detail=[
        "Flat, without a pressed field.",
        "The photographed shop unit also carries a small orange recycling sticker with the figure 10 beside the earth post; other units do not have it.",
        "Lock slot 7 x 3 at x 274.0 (x as on the top), 68.2 above the desk.",
    ],
    refs=[("GREAR", "all openings"), ("TH421", "rear, solved camera"), ("TH451", "straight rear"), ("EREAR", "maker picture")],
    build=[
        "Flat sheet, folded edges top and bottom.",
        "Cut 24 round holes 10.9, two 22.2, the inlet 27.97 x 19.0, the switch opening and the lock slot.",
    ],
)
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=W, d=D, h=GR(2.02, 0.05, "plate edge")),
    look=dict(type="plate"),
    dims=dict(
        corner_notch=G_(10.5, 0.1, "step along both edges at each corner"),
        corner_notch_r=G_(8.2, 0.2, "arc of the notch"),
        step_depth=G_(2.1, 0.1, "how far the step goes in"),
        gap_under=GR(2.0, 0.4, "dark slit between plate and wall"),
    ),
    material="steel sheet, 2 mm",
    colour="#1f1f22",
    finish="black powder coat, fine leather grain, satin; white and orange screen print",
    detail=[
        "Flat plate 320 x 358. Each corner is cut back: from (10.5, 0) in to (10.5, 2.1), then an 8.2 mm arc to (2.1, 10.5) and out to (0, 10.5); the case corners fill the notch flush.",
        "A slightly darker line 1.9 mm wide runs round the plate 3.6 mm inside its edge.",
        "Held by six countersunk Torx screws; two more hold the crossfader.",
    ],
    refs=[
        ("GTOP", "outline, openings and print"),
        ("TH446", "the sold unit from above"),
        ("ETOP", "maker picture"),
        ("GREAR", "thickness"),
    ],
    build=[
        "Plate 320 x 358 x 2.",
        "Cut the stepped corner notches.",
        "Cut every opening from assembly.json, countersink the eight screw holes.",
        "Screen print in white, orange and a darker black.",
    ],
)
P.part(
    "foot",
    "Large round rubber foot, dished underneath, with a screw hole",
    "foot",
    dict(
        dia=photo(
            39.5, "SREAR+EREAR+EFRONT", "39.5 and 39.8 on the 43C, 37 to 38 on the 43 where the plate hides the widest part", 1.2
        ),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(
        floor_ring_dia=photo(32.4, "SFOOT+TH451", "0.82 of the outside", 1.5),
        groove_dia=photo(30.8, "SFOOT", "outer edge of the groove, 0.78 of the outside", 1.2),
        ridge_dia=photo(25.0, "SFOOT", "ring inside the groove, 0.635 of the outside", 1.2),
        hub_dia=photo(10.1, "SFOOT", "0.256 of the outside", 0.8),
        hole_dia=photo(4.0, "SFOOT", "0.10 of the outside", 0.6),
        edge_round=photo(4.0, "TH451+SREAR", "large round from the side to the floor", 1.0),
        dish_depth=est(3.5, "not visible in any photo", 1.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [2.0, 3.1],
            [5.0, 3.1],
            [5.1, 3.5],
            [10.2, 3.4],
            [11.2, 2.2],
            [12.4, 1.5],
            [13.2, 1.8],
            [14.2, 2.6],
            [15.2, 2.2],
            [15.6, 0.3],
            [16.2, 0],
            [16.8, 0.1],
            [17.9, 0.7],
            [18.9, 1.8],
            [19.5, 3.1],
            [19.75, 4.5],
            [19.75, 6.7],
            [2.0, 6.7],
            [2.0, 3.1],
        ],
        base="desk",
        c="photo",
        src="SFOOT+TH451+SREAR",
        tol=1.0,
    ),
    material="rubber",
    colour="#0e0e0f",
    finish="matt, soft sheen on the round edge",
    maker_part="AK8830",
    detail=[
        "Upright side for 2 mm, then a large round to the floor ring.",
        "The underside is dished: floor ring, groove, low ridge, flat dish, hub with the screw hole.",
        "The rear drawing of the guide shows a simple stand-in, 20.7 wide and 4.15 high: do not use it.",
    ],
    refs=[
        ("SFOOT", "spare foot from below"),
        ("TH451", "side outline, straight rear of the 43"),
        ("SREAR", "side outline, best light"),
        ("BREAR", "standing on a table"),
        ("EFRONT", "front feet"),
        ("EREAR", "rear feet"),
        ("GFADE", "the four feet from below"),
    ],
    build=["Turn the outline."],
    unknown=["exact heights of the steps underneath"],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
TOR = dict(torx_point_to_point=pub(2.8, "ISO81", "T10 lobe size; the guide asks for a T8 driver, 2.3", 0.5))
TX = lambda p, at: dict(xy=star(p, p * 0.72), h=3, at=[0, 0, at], cut=True)
BRIGHT = dict(material="steel", colour="#c9cbcd", finish="bright zinc")
P.part(
    "plate_screw",
    "Countersunk Torx screw M3 of the plate and the case",
    "screw",
    dict(dia=G_(5.31, 0.1, "head"), h=pub(1.65, "ISO81", "head height M3", 0.1)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=G_(6.3, 0.1, "edge of the countersink"),
        **TOR,
        sunk_below_plate=est(0.25, "head 5.31 in its 6.3 countersink", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.65, 1.3], [2.65, 1.65], [0, 1.65]],
        solids=[
            dict(rz=[[1.5, 0], [2.65, 1.3], [2.65, 1.65], [0, 1.65]]),
            dict(rz=ring(2.66, 3.15, -0.4, 1.35), colour="#28282a"),
            TX(2.35, 0.85),
        ],
        base="lowest point of the head",
        c="drw",
        src="GTOP",
        tol=0.15,
    ),
    standard="screw_countersunk_torx_iso14581",
    maker_part="AB5564",
    **BRIGHT,
    detail=["Eight on the top, two on the front, two on each side, eight on the base."],
    refs=[
        ("GTOP", "head and countersink"),
        ("TH461", "close up"),
        ("DKN", "bright head very close"),
        ("ISO81", "head sizes"),
        ("AB5564", "the spare screw M3 x 12"),
    ],
    build=["Turn the head, cut the six-lobed socket 0.8 deep."],
)
P.part(
    "fader_screw",
    "Countersunk Torx screw M2 of the channel faders",
    "screw",
    dict(dia=G_(4.02, 0.1, "head"), h=est(1.2, "head height of an M2 countersunk screw", 0.2)),
    look=dict(type="screw"),
    dims=dict(opening_dia=G_(4.02, 0.1), torx_point_to_point=est(1.75, "T6 fits an M2 head", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[1.0, 0], [2.0, 0.95], [2.0, 1.2], [0, 1.2]],
        solids=[dict(rz=[[1.0, 0], [2.0, 0.95], [2.0, 1.2], [0, 1.2]]), TX(1.75, 0.6)],
        base="lowest point of the head",
        c="drw",
        src="GTOP",
        tol=0.15,
    ),
    **BRIGHT,
    detail=["It covers the end of the fader slot."],
    refs=[("GTOP", "both ends of each slot"), ("TH456", "close up"), ("TH471", "close up")],
    build=["Turn the head, cut the socket."],
)
PANH = [[2.75, 0], [2.65, 1.5], [2.0, 1.9], [1.0, 2.05], [0, 2.05]]
P.part(
    "socket_screw",
    "Pan head Torx screw M3 of the sockets",
    "screw",
    dict(dia=GR(5.43, 0.1, "head"), h=GR(2.05, 0.1, "seen from the side on the aux socket")),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.3)),
    profile=dict(kind="revolve", rz=PANH, solids=[dict(rz=PANH), TX(2.6, 1.05)], base="wall", c="drw", src="GREAR", tol=0.15),
    standard="screw_pan_torx_iso14583",
    **BRIGHT,
    refs=[("GREAR", "ten heads"), ("TH496", "close up"), ("TH461", "mic and aux heads close up"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------
KBUILD = [
    "Revolve the outline.",
    "Cut the round-bottomed flutes.",
    "Set the white pointer: over the top from the middle and down the side, standing 0.3 proud.",
]


def knob(id, name, rz, body_r, n, skip, w, fl0, fl1, pw, plen, down, dia, top, refs, **kw):
    """turned body, flutes (every 360/n degrees from the pointer), white pointer; z from the plate"""
    S = [dict(rz=rz)]
    for a in range(n):
        g = 360 / n * a + skip
        if min(g % 360, 360 - g % 360) < 5:
            continue
        g = math.radians(g)
        r0, r1 = (
            float(np.interp(z, [b for _, b in rz], [a for a, _ in rz])) + 0.1 for z in (fl0, fl1)
        )  # the groove follows the taper
        S.append(
            dict(
                cyl=[w, round(math.hypot(fl1 - fl0, r1 - r0), 3)],
                at=[round(r0 * math.sin(g), 3), round(-r0 * math.cos(g), 3), fl0],
                axis=[round((r1 - r0) * math.sin(g), 4), round(-(r1 - r0) * math.cos(g), 4), round(fl1 - fl0, 3)],
                cut=True,
            )
        )
    zt = rz[-1][1]
    q = [(a, b) for a, b in rz if b >= down and a <= body_r + 0.01][
        ::-1
    ]  # from the middle of the top over the rim and down the side
    e = rz[[b for _, b in rz].index(q[-1][1]) - 1]
    q.append((e[0] + (q[-1][0] - e[0]) * (down - e[1]) / max(0.01, q[-1][1] - e[1]), down))
    S.append(
        dict(
            side=[[0, zt + 0.13]]
            + [[-a - (0.22 if a > 0.6 * body_r else 0), b + (0.13 if a < 0.95 * body_r else 0)] for a, b in q[1:]]
            + [[-a + 0.9, b] for a, b in q[::-1] if a > 0.6 * body_r and b < zt - 1]
            + [[0, zt - 0.9]],
            w=pw,
            colour=WHITE,
        )
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=dia, h=top, top_dia=GR(2 * body_r - 1.4, 0.3, "flat of the top")),
        look=dict(
            type="knob", style="knob_pointer fluted soft-touch", body_color="#17171a", cap_color="#1c1c1f", pointer_color=WHITE
        ),
        dims=dict(
            underside_above_plate=GR(rz[0][1], 0.2, "gap under the skirt"),
            body_dia=GR(2 * body_r, 0.1, "grip at its foot"),
            pointer_w=GR(pw, 0.1, "white line"),
            pointer_len=GR(plen, 0.2, "from the middle"),
            flutes=len(S) - 2,
            flute_w=GR(w, 0.2),
        ),
        profile=dict(kind="revolve", rz=rz, solids=S, base="top plate; the skirt hangs above it", c="drw", src="GREAR", tol=0.15),
        material="plastic with a soft-touch skin",
        colour="#17171a",
        finish="matt soft-touch black, slightly domed top",
        motion=dict(kind="rotate", axis="z", range_deg=G_(300, 3, "end marks at 150 degrees each side")),
        mount="push fit on a pot shaft",
        build=KBUILD,
        unknown=["shaft bore"],
        refs=refs,
        **kw,
    )


KS = [
    [4.4, 1.75],
    [6.25, 1.75],
    [6.2, 2.3],
    [6.05, 2.7],
    [5.8, 3.0],
    [5.45, 3.3],
    [5.0, 3.75],
    [4.85, 6.5],
    [4.4, 16.4],
    [4.35, 16.8],
    [4.1, 17.2],
    [3.7, 17.4],
    [2, 17.65],
    [0, 17.85],
]
KE = [
    [6.0, 1.0],
    [8.05, 1.0],
    [7.95, 2.9],
    [7.7, 3.4],
    [7.3, 3.8],
    [6.2, 4.9],
    [6.0, 4.95],
    [5.65, 13.4],
    [5.6, 13.8],
    [5.3, 14.1],
    [4.6, 14.4],
    [2.4, 14.6],
    [0, 14.7],
]
KF = [
    [8.4, 0.9],
    [10.5, 0.9],
    [10.35, 2.9],
    [10.1, 3.5],
    [9.8, 3.9],
    [8.6, 5.0],
    [8.5, 5.2],
    [8.45, 5.3],
    [8.05, 14.8],
    [8.0, 15.2],
    [7.7, 15.7],
    [7.1, 16.1],
    [5, 16.5],
    [0, 16.9],
]
knob(
    "knob_small",
    "Tall knob: TRIM, mic GAIN, HF, LF, CUE/MIX, PHONES, MASTER, BOOTH",
    KS,
    5.0,
    5,
    36,
    1.4,
    5.75,
    17.3,
    1.0,
    5.5,
    3.3,
    G_(12.48),
    GR(17.98, 0.1, "110.2 on the drawing, top face 92.18"),
    [
        ("GREAR", "side outline"),
        ("GTOP", "from above"),
        ("DKN", "TRIM close up"),
        ("TH456", "PHONES close up"),
        ("TH461", "mic knobs"),
        ("KNOBS", "spare parts page"),
    ],
    detail=[
        "Flared skirt 12.5 wide, grip narrows from 10.0 to 8.8.",
        "Five flutes at 36, 108, 180, 252 and 324 degrees from the pointer.",
    ],
)
knob(
    "knob_eq",
    "Wide knob: channel EQ, RESONANCE, FREQ",
    KE,
    6.0,
    5,
    36,
    1.6,
    6.2,
    13.7,
    1.2,
    6.8,
    4.9,
    G_(16.0, 0.3),
    GR(14.95, 0.3, "drawn behind other knobs; top read in the middle"),
    [
        ("GREAR", "side outline"),
        ("GTOP", "from above"),
        ("TH481", "close up"),
        ("TH471", "FREQ close up"),
        ("KNOBS", "spare parts page"),
    ],
    detail=["Collar 16 wide, grip 12 narrowing to 11.3.", "Same five flutes as the tall knob, only shorter."],
)
knob(
    "knob_fx",
    "Big knob: X:FX dry/wet",
    KF,
    8.45,
    10,
    0,
    1.6,
    8.5,
    14.2,
    1.0,
    9.0,
    5.4,
    G_(20.74, 0.15),
    GR(17.15, 0.4, "drawn behind other knobs; top read in the middle"),
    [
        ("DFX", "close up"),
        ("GREAR", "side outline"),
        ("GTOP", "from above"),
        ("TH446", "four from above"),
        ("KNOBS", "spare parts page"),
    ],
    detail=[
        "Collar 21 wide, grip 16.9 narrowing to 16.1.",
        "Nine short flutes 36 degrees apart, ends rounded, they stop below the rim; the pointer takes the tenth place.",
    ],
)
HEX = lambda af: [
    [
        round(af / 2 / math.cos(math.radians(30)) * math.cos(math.radians(60 * k)), 3),
        round(af / 2 / math.cos(math.radians(30)) * math.sin(math.radians(60 * k)), 3),
    ]
    for k in range(6)
]
P.part(
    "pot_nut",
    "Hexagon nut of the tall-knob potentiometers",
    "ring",
    dict(dia=GR(11.0, 0.3, "across the flats"), h=GR(1.7, 0.2)),
    look=dict(type="ring"),
    dims=dict(opening_dia=est(7.2, "clearance for an M7 bushing", 0.3), bore=pub(7.0, "POT", "M7 bushing", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=HEX(11.0), holes=[circle(0, 0, 7, 24)], h=1.7)],
        base="top plate",
        c="drw",
        src="GREAR",
        tol=0.2,
    ),
    standard="pot_9mm_m7",
    material="nickel-plated steel",
    colour="#8c8e90",
    finish="bright, mostly in the shadow of the skirt",
    refs=[("GREAR", "seen under the knobs"), ("TH456", "corner of the nut under PHONES"), ("POT", "bushing size")],
    build=["Flat hexagon ring on the plate."],
)

# ---- 7. keys ---------------------------------------------------------------------------------------------------------------
KEYH = photo(
    1.5,
    "TH391+TH436+TH441",
    "marks on the keys in three solved photos: 1.35 to 1.85, mean 1.55; edges in two close-ups 1.4 and 1.45",
    0.2,
)
KEYP = [[0.25, -2.5], [0.05, 0.0], [0.05, 0.9], [0.2, 1.3], [0.5, 1.5]]
OFFC = "#c3c5cf"


def key(id, light, body, what, words, first=None):
    P.part(
        id,
        f"Lit key, {what}: {words}",
        "button",
        dict(w=G_(15.99), d=G_(8.99), h=KEYH, corner_r=G_(1.0, 0.2, "corner")),
        look=dict(type="button", style="translucent key_word", light=light, off_color=OFFC),
        dims=dict(
            opening_w=est(16.2, "0.1 mm play round the key", 0.2),
            opening_d=est(9.2, "0.1 mm play round the key", 0.2),
            face_w=G_(14.4, 0.2, "inner line"),
            face_d=G_(7.4, 0.2, "inner line"),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(inset=KEYP, w=15.99, d=8.99, r=1.0, colour=body, glow=0.7)],
            base="top plate",
            c="drw",
            src="GTOP+TH456",
            tol=0.15,
        ),
        material="milky translucent plastic",
        colour=f"{OFFC} off, {body} lit",
        finish="satin; dark printed word",
        light=dict(colour=light, where="the whole key glows evenly, the word stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
        refs=[("TH456", "close up, lit"), ("TH471", "close up, lit and unlit"), ("GTOP", "sizes"), ("TH446", "from above")],
        build=["Rounded block 16 x 9, edges softened by 0.4.", "Dark word on top, pale grey when off."],
        same_as=first,
    )


key("key_red", "#ff3c5a", "#ff9db4", "red", "CUE, X:FX")
key("key_blue", "#5a78ff", "#b9ccff", "blue", "FILTER", "key_red")
key("key_green", "#b6e83c", "#d3ee86", "yellow-green", "CH ON", "key_red")
key("key_orange", "#ff5a28", "#ffc4b0", "orange-red", "HPF, BPF, LPF", "key_red")

# ---- 8. switches, LEDs ------------------------------------------------------------------------------------------------------


def slide(id, name, off, refs, **kw):
    S = [
        dict(box=[11.6, 5.2, 0.5], at=[0, 0, -2.6], colour="#b5682c"),
        dict(box=[4.95, 3.9, 2.7], at=[off, 0, -2.2], r=0.15, bevel=0.1, colour="#161617"),
    ]
    S += [dict(box=[0.2, 4.4, 0.35], at=[round(off - 2.2 + 0.49 * i, 3), 0, 0.3], cut=True) for i in range(10)]
    P.part(
        id,
        name,
        "switch",
        dict(
            w=photo(11.0, "TH446+GTOP", "opening", 0.15),
            d=photo(4.7, "TH446", "opening; 3.97 to 4.5 on the drawing", 0.3),
            h=est(0.5, "the ribs stand just above the plate on the close-ups", 0.3),
        ),
        look=dict(type="switch", style="slide", lever_color="#161617", well_color="#b5682c"),
        dims=dict(
            opening_w=photo(11.0, "TH446", "opening", 0.15),
            opening_d=photo(4.7, "TH446", "opening", 0.3),
            opening_corner_r=photo(0.4, "DSW", "corner", 0.2),
            lever_w=photo(4.95, "DSW", "along the travel", 0.15),
            lever_d=photo(3.9, "DSW", "across, from its share of the opening", 0.4),
            rib_pitch=photo(0.49, "DSW", "ten ribs", 0.05),
            floor_below_plate=est(2.1, "orange-brown board under the lever", 0.6),
        ),
        profile=dict(kind="solids", solids=S, base="top plate", c="photo", src="DSW+TH446", tol=0.3),
        material="black plastic lever over an orange-brown board",
        colour="#161617 lever, #b5682c well",
        finish="satin, cross ribs on the lever",
        refs=refs,
        **kw,
    )


SWR = [("DSW", "very close"), ("DKN", "close up"), ("TH446", "from above"), ("CKOS", "same class of switch")]
slide(
    "slide_switch",
    "Slide switch, two places: PHONO/LINE, MIC/AUX, SPLIT",
    2.85,
    SWR,
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.7, "TH446", "from end to end of the opening", 0.4), positions=2),
    detail=["Drawn with the lever to the right; turn it by 180 degrees for the other place."],
    build=["Cut the opening 11 x 4.7.", "Orange-brown floor 2 mm below the plate.", "Ribbed black lever 5 x 3.9."],
)
slide(
    "slide_switch_3",
    "Slide switch, three places: XFADE X/OFF/Y and crossfader curve",
    0.0,
    SWR,
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.7, "TH446", "both ends", 0.4), positions=3),
    same_as="slide_switch",
    detail=["Drawn in its middle place."],
    build=["As slide_switch with a middle place."],
)
LW, LD = G_(2.61, 0.05, "window"), G_(5.09, 0.05, "window")
for id, on, what in (
    ("led_red", "#ff2c4a", "red, +10 dB"),
    ("led_orange", "#ffb03a", "orange, +6 to 0 dB"),
    ("led_green", "#8ef03a", "green, -3 to -20 dB"),
):
    P.part(
        id,
        f"Meter LED window, {what}",
        "led",
        dict(w=LW, d=LD, h=est(0.0, "nothing stands above the plate", 0.1)),
        look=dict(type="led", light=on, off_color="#8d97ab"),
        dims=dict(
            opening_w=G_(2.61, 0.05),
            opening_d=G_(5.09, 0.05),
            opening_corner_r=photo(0.8, "TH456", "rounded corners", 0.2),
            window_below_plate=photo(
                0.6, "TH391+TH436+TH441", "marks on the lit windows in three solved photos: 0.55 to 0.65 below the plate", 0.2
            ),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[0.02, -2], [0.02, -0.8], [0.25, -0.6]],
                    w=2.6,
                    d=5.08,
                    r=0.8,
                    colour="#8d97ab" if on != "#8ef03a" else "#8f9aa8",
                    alpha=1.0,
                )
            ],
            base="top plate",
            c="drw",
            src="GTOP",
            tol=0.1,
        ),
        light=dict(colour=on, where="the whole window"),
        material="milky plastic light guide",
        colour="#8d97ab off",
        finish="satin, blue-grey when off",
        refs=[("TH456", "lit and unlit"), ("TH481", "main meter"), ("GTOP", "sizes")],
        build=["Rounded window 2.6 x 5.1 that ends 0.6 below the plate, dark rim round it."],
        same_as=None if id == "led_red" else "led_red",
    )

# ---- 9. faders -------------------------------------------------------------------------------------------------------------
CAPN = [
    [-4.85, 2.45],
    [4.85, 2.45],
    [4.55, 5.5],
    [4.1, 10.5],
    [3.8, 15.4],
    [3.4, 16.4],
    [2.7, 17.0],
    [1.7, 17.3],
    [-1.7, 17.3],
    [-2.7, 17.0],
    [-3.4, 16.4],
    [-3.8, 15.4],
    [-4.1, 10.5],
    [-4.55, 5.5],
]
CAPW = [
    [-10.05, 2.45],
    [10.05, 2.45],
    [10.0, 6],
    [9.8, 14.9],
    [9.6, 16.1],
    [9.0, 17.0],
    [8.0, 17.3],
    [5, 17.05],
    [0, 16.9],
    [-5, 17.05],
    [-8.0, 17.3],
    [-9.0, 17.0],
    [-9.6, 16.1],
    [-9.8, 14.9],
    [-10.0, 6],
]
P.part(
    "fader_cap",
    "Fader cap, the same on the four channels and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=G_(20.0, 0.15, "19.9 drawn from above, 20.1 on the rear view"),
            d=G_(9.7, 0.15, "at both ends; 8.9 in the middle"),
            h=GR(17.3, 0.1, "top corners above the plate"),
            color="#131315",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=GR(2.45),
        own_height=GR(14.85),
        dish=GR(0.4, 0.1, "the top sags in the middle"),
        waist=G_(8.9, 0.2, "depth in the middle: both long faces are hollow"),
        top_d=GR(7.6, 0.3, "at the bevel line, 15.4 above the plate"),
        line_w=GR(1.0, 0.1),
        line_d=GR(0.5, 0.2, "groove"),
    ),
    profile=dict(
        kind="two outlines",
        wide=CAPW,
        narrow=CAPN,
        base="top plate; the cap hangs 2.45 above it",
        c="drw",
        src="GREAR+GTOP",
        tol=0.2,
    ),
    material="plastic with a soft-touch skin",
    colour="#131315",
    finish="satin black, white line over the top and down both short ends",
    motion=dict(kind="slide", travel_mm=pub(45, "GSPEC", "both kinds")),
    detail=[
        "Both long faces are hollow, the foot flares out.",
        "The maker's sign is moulded into one long face only (toward the player on the channels). Leave it blank.",
    ],
    refs=[
        ("GREAR", "both side views"),
        ("GTOP", "from above"),
        ("TH456", "close up"),
        ("DXF", "crossfader close up"),
        ("KNOBS", "spare parts page"),
    ],
    build=[
        "Loft from the 20 x 9.7 foot to the top, faces hollowed to 8.9 in the middle.",
        "Dish the top 0.4 mm, round the corners.",
        "White line 1.0 wide let in along the top and down both ends.",
    ],
    unknown=["inside of the cap"],
)
P.part(
    "channel_fader",
    "Channel fader below the plate, seen through its slot",
    "other",
    dict(
        w=est(9.0, "slim slide pot of this class", 1.0),
        d=est(60, "screws 56.1 apart plus the ends", 3),
        h=est(12, "body of a 45 mm slide pot", 3),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=G_(56.06, 0.15), travel=pub(45, "GSPEC"), stem_w=GR(3.0, 0.2, "seen under the caps")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9, 60, 7], at=[0, 0, -11], colour="#262627", metal=True),
            dict(box=[2.6, 54, 0.3], at=[0, 0, -4], colour="#2b1a14"),
            dict(box=[3.0, 1.2, 6.4], at=[0, 0.0, -3.9], colour="#c5c7c9", metal=True),
        ],
        base="top plate",
        c="est",
        src="GTOP",
        tol=1.5,
    ),
    standard="fader_alps_rs6011_60",
    material="steel and circuit board, metal stem",
    colour="#262627",
    finish="dark slot with a red-brown track",
    refs=[("TH456", "slot close up"), ("TH446", "four slots from above"), ("RS60", "same class of slide pot")],
    build=["Dark body under the slot.", "Metal stem 3 x 1.2 under the cap."],
    unknown=["maker and type", "size of the hidden body"],
)
P.part(
    "crossfader_body",
    "Crossfader below the plate on its steel bracket, seen through the slot",
    "other",
    dict(
        w=photo(114, "GFADE", "bracket, 102 mm between its screws gives the scale", 3),
        d=photo(29, "GFADE", "bracket", 3),
        h=est(20, "circuit board and connector under the bracket", 6),
    ),
    look=dict(type="fader"),
    dims=dict(
        screw_spacing=G_(102.0, 0.1),
        slot_w=G_(52.0, 0.1),
        slot_d=G_(2.89, 0.05),
        travel=pub(45, "GSPEC"),
        stem_w=photo(3.0, "GFADE", "flat metal stem", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[114, 13, 1.2], at=[0, 0, -3.4], colour="#a9acae", metal=True),
            dict(box=[52, 4, 1.4], at=[0, 0, -3.45], colour="#0b0b0c"),
            dict(box=[1.0, 2.7, 2.4], at=[-25.2, 0, -3.0], colour="#b9bbbd", metal=True),
            dict(box=[1.0, 2.7, 2.4], at=[25.2, 0, -3.0], colour="#b9bbbd", metal=True),
            dict(box=[1.2, 3.0, 6.4], at=[0, 0, -3.9], colour="#c5c7c9", metal=True),
        ],
        base="top plate",
        c="photo",
        src="GFADE",
        tol=1.5,
    ),
    standard="crossfader_innofader",
    material="steel bracket, black slide pot, green circuit board",
    colour="#a9acae",
    finish="plain zinc; the slot looks black with a bright tab at each end",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "GSPEC")),
    refs=[
        ("GFADE", "bracket and slot, pages 22 and 23"),
        ("SXF", "the spare crossfader"),
        ("INNO", "the replacement fader"),
        ("DXF", "slot close up"),
    ],
    build=[
        "Steel bracket under the plate, held by the two crossfader screws.",
        "Dark slot 52 x 2.9 with a bright tab at each end.",
        "Flat metal stem.",
    ],
    unknown=["heights below the bracket"],
)

# ---- 10. sockets and rear pieces ----------------------------------------------------------------------------------------------


def rca(id, name, h, inside, ins, refs, **kw):
    P.part(
        id,
        name,
        "socket",
        {"dia": GR(10.9, 0.1, "hole in the sheet"), ("h" if "aux" in id else "protrude"): h},
        look=dict(type="socket", style="rca_gold"),
        dims=dict(
            barrel_dia=GR(8.12, 0.1, "8.08 on the rear, 8.15 on the top"),
            rim_inner_dia=photo(5.9, "TH496+TH461", "gold ring inside", 0.3),
            pin_hole_dia=GR(3.74, 0.1),
            pitch=GR(13.97, 0.05),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.1, 5.4, -4.0, -2.2), colour="#0b0b0c"),
                dict(
                    rz=[
                        [2.95, float(h) - 0.35],
                        [3.25, float(h)],
                        [3.6, float(h)],
                        [4.06, float(h) - 0.6],
                        [4.06, -4],
                        [2.95, -4],
                        [2.95, float(h) - 0.35],
                    ],
                    colour="#c9a75a",
                    metal=True,
                ),
                dict(rz=ring(1.87, 2.96, -4, float(h) - 0.5), colour=inside),
                dict(cyl=[3.8, 0.3], at=[0, 0, -4], colour="#060606"),
            ],
            base="wall",
            c="drw",
            src="GREAR+TH461",
            tol=0.3,
        ),
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
        material="gold-plated sleeve, plastic insulator",
        colour=f"#c9a75a sleeve, {inside} insulator",
        finish="polished gold",
        refs=refs,
        **kw,
    )


rca(
    "rca_socket",
    "RCA socket on the rear, gold-plated",
    photo(6.2, "TH421", "front rings against their holes, solved camera: 5.5 to 6.7 on six", 0.5),
    "#17171a",
    "black",
    [("GREAR", "all 24"), ("TH496", "close up"), ("TH421", "how far they stand out"), ("PJRAS", "block of four")],
    build=["Black hole 10.9 in the wall, gold sleeve 8.1, rounded rim, black insulator with a 3.7 mm hole."],
    detail=["Blocks of four with one screw in the middle."],
)
rca(
    "rca_aux_white",
    "RCA socket of the AUX input, white (left)",
    GR(5.25, 0.1, "above the plate"),
    "#efeee8",
    "white",
    [("TH461", "close up"), ("GTOP", "both"), ("DMIC", "close up"), ("GREAR", "height")],
    dims=dict(opening_dia=G_(10.83)),
    build=["As rca_socket, 5.25 high, white insulator."],
)
rca(
    "rca_aux_red",
    "RCA socket of the AUX input, red (right)",
    GR(5.25, 0.1, "above the plate"),
    "#c3202c",
    "red",
    [("TH461", "close up"), ("GTOP", "both"), ("DMIC", "close up"), ("GREAR", "height")],
    dims=dict(opening_dia=G_(10.83)),
    build=["As rca_socket, 5.25 high, red insulator."],
)
P.part(
    "xlr_male",
    "XLR male output, black plastic",
    "socket",
    dict(dia=GR(22.1, 0.1, "collar"), protrude=est(0.4, "nearly flush: only a thin edge shows on the solved photo", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=GR(16.71),
        pin_dia=GR(2.4),
        pin_radius=GR(4.0),
        screw_dx=GR(19.78, 0.1),
        floor_depth=est(13, "usual cup depth", 2),
        pin_tip_depth=photo(0.6, "TH421", "tips behind the wall face, solved camera", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.35, 0.3], [8.6, 0.4], [10.7, 0.4], [11.0, 0.1], [11.0, -14], [8.35, -14], [8.35, 0.3]], colour="#1d1d1f"),
            dict(cyl=[17, 1.0], at=[0, 0, -13], colour="#0b0b0c"),
        ]
        + [
            dict(cyl=[2.4, 11.9], at=[x, y, -12.5], bevel=0.7, colour="#d9b45a", metal=True)
            for x, y in ((-4.0, -0.07), (4.0, -0.07), (0, 3.93))
        ],
        base="wall",
        c="drw",
        src="GREAR",
        tol=0.4,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#1d1d1f",
    finish="satin",
    refs=[("GREAR", "both"), ("NTKM", "A series drawing"), ("TH496", "close up"), ("TH421", "from above")],
    detail=["Third pin below, a small key groove at the upper right.", "The connector maker's name is left out."],
    build=["Ring collar, cup, three gold pins."],
    unknown=["cup depth"],
)
P.part(
    "xlr_female",
    "XLR female microphone input on the top plate",
    "socket",
    dict(dia=G_(21.9, 0.1, "opening"), h=est(0.3, "insert about level with the plate on the close-ups", 0.5)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        opening_dia=G_(21.9),
        insert_dia=photo(15.1, "TH446", "insert with the three holes", 0.3),
        pin_radius=photo(4.1, "TH446", "holes round the middle", 0.1),
        pin_hole_dia=photo(2.7, "TH446", "holes", 0.3),
        latch_w=photo(3.8, "TH446", "release latch toward the rear", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(9.6, 10.9, -12, -0.2), colour="#1a1a1c"),
            dict(cyl=[19.4, 1], at=[0, 0, -12], colour="#080809"),
            dict(cyl=[15.1, 12], at=[0, 0, -12], bevel=0.3, colour="#1f1f21"),
        ]
        + [dict(cyl=[2.7, 12], at=[x, y, -8], cut=True) for x, y in ((-4.1, 0), (4.1, 0), (0, 4.1))]
        + [dict(box=[3.8, 4.4, 10], at=[0, -9.0, -10.4], r=0.5, colour="#161617")],
        base="top plate",
        c="photo",
        src="TH446+TH461",
        tol=0.4,
    ),
    standard="xlr_female_pcb_neutrik_a",
    material="black plastic, gold contacts",
    colour="#1a1a1c",
    finish="satin",
    refs=[("TH461", "close up"), ("TH446", "from above"), ("DMIC", "close up"), ("NTKX", "A series cut-out")],
    detail=[
        "The guide draws a male symbol here; every photo shows a female socket.",
        "Contact 3 toward the player, latch toward the rear. The connector maker's name is left out.",
    ],
    build=["Collar ring, deep gap, round insert with three holes, latch."],
    unknown=["depth of the gap"],
)
P.part(
    "jack_6_35",
    "6.35 mm headphone socket with hexagon nut",
    "socket",
    dict(dia=G_(15.6, 0.1, "black washer"), h=est(4.6, "nut and washer as on the Xone:24", 0.8)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        opening_dia=est(10.0, "bushing hidden under the washer", 1.0),
        nut_af=photo(11.0, "TH446", "across flats", 0.3),
        washer_t=est(1.0, "black washer", 0.3),
        bore_dia=photo(7.0, "TH446", "dark hole", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[15.6, 1.0], colour="#18181a", bevel=0.2),
            dict(xy=HEX(11.0), h=3.4, at=[0, 0, 1.0], colour="#d3d5d7", metal=True),
            dict(cyl=[7.0, 14], at=[0, 0, -4], cut=True),
            dict(cyl=[6.6, 0.4], at=[0, 0, -4], colour="#050505"),
        ],
        base="top plate",
        c="drw",
        src="GTOP+TH446",
        tol=0.4,
    ),
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    material="nickel-plated nut, black washer",
    colour="#d3d5d7 nut, #18181a washer",
    finish="bright nickel",
    refs=[("TH456", "close up"), ("GTOP", "from above"), ("NMJ2", "nut of this class"), ("TH446", "from above")],
    build=["Black washer 15.6 x 1.", "Hexagon nut 11 mm with a chamfered bore."],
)
P.part(
    "jack_3_5",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=G_(6.12, 0.1), h=est(0.8, "short nose on the close-up", 0.5)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=G_(6.12), bore_dia=G_(3.48)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.8, -3], [3.0, -3], [3.0, 0.5], [2.7, 0.8], [2.2, 0.8], [1.8, 0.45], [1.8, -3]],
                colour="#cfd1d3",
                metal=True,
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -3], colour="#050505"),
        ],
        base="top plate",
        c="drw",
        src="GTOP",
        tol=0.3,
    ),
    standard="jack_3_5_thread_lumberg_1503_09",
    material="nickel-plated bush",
    colour="#cfd1d3",
    finish="bright nickel",
    refs=[("TH456", "close up"), ("GTOP", "from above"), ("LUMB", "6 mm bush")],
    build=["Smooth ring 6 mm wide, no nut outside."],
    unknown=["how far it stands out"],
)
P.part(
    "power_switch",
    "Rocker power switch",
    "switch",
    dict(w=GR(14.67), hgt=GR(20.66), protrude=est(5.6, "same switch as on the Xone:24 (measured there)", 0.8)),
    look=dict(type="switch", style="rocker"),
    dims=dict(flange_t=est(2.0, "same switch as on the Xone:24", 0.4), rocker_w=GR(9.6, 0.3), rocker_h=GR(16.2, 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.6, 2.0]], w=14.67, d=20.66, r=0.6),
            dict(box=[10.65, 17.44, 4], at=[0, 0, 0.6], r=1.0, cut=True),
            dict(box=[10.65, 17.44, 0.4], at=[0, 0, 0.3], colour="#060606"),
            dict(
                pts=[[-8.1, 0.6], [8.1, 0.6], [8.1, 5.0], [6.4, 5.6], [2.0, 4.4], [-3.0, 3.3], [-8.1, 2.4]],
                d=9.6,
                turn=90,
                round=0.5,
                colour="#1f1f22",
            ),
        ],
        base="wall",
        c="drw",
        src="GREAR+TH421",
        tol=0.5,
    ),
    standard="rocker_13x19",
    material="black nylon",
    colour="#1f1f22",
    finish="fine texture",
    refs=[("GREAR", "straight on"), ("TH421", "from above"), ("TH451", "straight rear"), ("WROCK", "size class 15 x 21")],
    motion=dict(kind="rock", axis="x", tilt_deg=est(12, "as on the Xone:24", 4)),
    build=["Bevelled frame 14.7 x 20.7, barrel-shaped rocker."],
    detail=["OFF 0 is printed above, ON I below, both on the case."],
    unknown=["which end stands out in each place"],
)
CUP = [[-12.15, 8.1], [-12.15, -2.6], [-8.0, -8.15], [8.0, -8.15], [12.15, -2.6], [12.15, 8.1]]
CUP = [
    [-10.2, 8.15],
    [-11.6, 7.6],
    [-12.15, 6.2],
    [-12.15, -2.9],
    [-11.6, -3.9],
    [-8.6, -7.5],
    [-7.2, -8.15],
    [7.2, -8.15],
    [8.6, -7.5],
    [11.6, -3.9],
    [12.15, -2.9],
    [12.15, 6.2],
    [11.6, 7.6],
    [10.2, 8.15],
][::-1]
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(w=GR(27.97), hgt=GR(19.0), protrude=est(0.0, "sits behind the wall: no rim shows on the photos", 0.3)),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        cup_w=GR(24.29),
        cup_h=GR(16.29),
        pin_w=GR(2.1),
        pin_h=GR(4.1),
        pin_dx=GR(7.0, 0.1),
        earth_pin_up=GR(6.0, 0.1, "the middle pin stands 6 mm higher"),
        cup_depth=est(22, "pins about 11 mm long in front of the floor", 4),
        pin_tip_depth=photo(10.5, "TH421", "tips of the two outer pins behind the wall face, solved camera", 1.5),
        earth_tip_depth=photo(7.0, "TH421", "tip of the middle pin behind the wall face", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[27.9, 18.9, 23], at=[0, 0, -23.4], r=0.8, colour="#0f0f10"),
            dict(xy=CUP, h=24, at=[0, 0, -22], cut=True),
        ]
        + [
            dict(box=[2.1, 4.1, l], at=[x, y, -22], bevel=0.6, colour="#c8c8c4", metal=True)
            for x, y, l in ((0, -2.45, 15.0), (-7.0, 3.55, 11.5), (7.0, 3.55, 11.5))
        ],
        base="wall",
        c="drw",
        src="GREAR",
        tol=0.3,
    ),
    standard="iec_c14_inlet",
    material="black plastic, nickel-plated pins",
    colour="#141416",
    finish="satin",
    refs=[("GREAR", "straight on"), ("TH421", "from above"), ("TH451", "straight rear")],
    build=["Black block behind the opening, cup 24.3 x 16.3 with two cut upper corners, three upright pins."],
    unknown=["depth of the cup"],
)
EP = [[4.0, 0], [4.0, 3.7], [7.6, 3.7], [8.0, 4.1], [8.0, 9.4], [7.6, 9.9], [0, 9.9]]
P.part(
    "earth_post",
    "Earth post: knurled thumb screw M4",
    "terminal",
    dict(dia=GR(16.0, 0.1), protrude=photo(9.9, "TH421", "face of the head, solved camera", 0.4)),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(
        collar_dia=pub(8.0, "DIN464", "neck", 0.2),
        collar_h=pub(3.5, "DIN464", "neck", 0.3),
        knurl_pitch=est(0.6, "DIN knurl", 0.2),
    ),
    profile=dict(kind="revolve", rz=EP, base="wall", c="photo", src="TH421+GREAR", tol=0.3),
    standard="ground_terminal_knurled_din464_m4",
    material="steel, bright zinc plated",
    colour="#d4d6d8",
    finish="turned face, straight knurl on the rim",
    refs=[("TH496", "close up"), ("TH421", "from above"), ("GREAR", "size and place"), ("DIN464", "sizes")],
    detail=["The guide draws a screwdriver slot across the head; the photos show a plain turned face."],
    build=["Turn the outline.", "Straight knurl round the rim."],
)
P.part(
    "fader_sticker",
    "Sticker of the crossfader maker on the front wall",
    "label",
    dict(
        w=photo(25.2, "TH391+EFRONT", "outer edge", 0.4),
        hgt=photo(17.4, "TH391+EFRONT", "outer edge", 0.4),
        protrude=est(0.1, "foil", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(1.4, "DST", "corner", 0.3), frame_w=photo(0.7, "DST", "silver frame", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 25.2, 17.4, 1.4), h=0.08, colour="#aeb2ba"),
            dict(xy=rrect(0, -2.6, 23.8, 10.8, 0.8), h=0.1, colour="#0b0b0c"),
        ],
        base="wall",
        c="photo",
        src="TH391",
        tol=0.4,
    ),
    material="printed foil",
    colour="#aeb2ba frame and lower strip, #0b0b0c field",
    finish="satin",
    refs=[("DST", "very close"), ("TH391", "place"), ("EFRONT", "place")],
    detail=["Black upper field, silver frame and lower strip. Name and sign of the crossfader maker: leave blank."],
    build=["Thin plate with a black field."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(35.0, "TH421", "outer edge, stuck over the printed field", 0.4),
        hgt=photo(7.2, "TH421", "outer edge", 0.3),
        protrude=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(printed_field_w=GR(34.2), printed_field_h=GR(5.67)),
    material="white paper or foil",
    colour="#eceef0",
    finish="matt",
    refs=[("TH421", "size"), ("GREAR", "printed field below it")],
    detail=["The serial number itself is left out."],
    build=["Thin white plate; leave it blank."],
)

# ---- 11. places: case, screws, nuts ------------------------------------------------------------------------------------------
P.place("case_base", "body", 160, 179, Z0)
P.place("case_front_corners", "front_corners", 160, 179, Z0 + 2.06, parent="body")
P.place("wall_front", "front_wall", 160, 356.0, MID, face="front", parent="body")
P.place("wall_side", "side_wall_left", 2.0, 181.95, MID, face="left", parent="body")
P.place("wall_side", "side_wall_right", 318.0, 181.95, MID, face="right", mirror=True, parent="body")
P.place("wall_rear", "rear_wall", 160, 2.0, MID, face="rear", parent="body")
P.place("top_cover", "cover", 160, 179, HF - 2.02)
for i, x in enumerate((40.0, 280.0)):
    for j, y in enumerate((41.0, 321.5)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            photo(x, "SREAR+EREAR+EFRONT", "foot centre: left 38.5 to 40.2, right 279.5 to 281.3", 1.0),
            photo(y, "GFADE", "small guide photo of the underside, laid flat on its corners: 41 and 322", 2.5),
            0,
            parent="body",
        )
SCR = [
    (79.97, 6.51),
    (239.96, 6.51),
    (6.52, 80.01),
    (313.42, 80.01),
    (6.52, 288.05),
    (313.42, 288.05),
    (103.5, 335.32),
    (205.5, 335.32),
]
for i, (x, y) in enumerate(SCR):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}" if i < 6 else ("xfader_screw_l", "xfader_screw_r")[i - 6],
        G_(x),
        G_(y),
        HF - 1.65 - 0.05,
        face="top",
        parent="cover",
    )
for i, x in enumerate(FSX):
    P.place(
        "plate_screw",
        f"front_screw_{'lr'[i]}",
        photo(x, "TH391+EFRONT", "head centre", 0.5),
        358 - 1.65,
        photo(84.2, "TH391+EFRONT", "head centre", 0.3),
        face="front",
        parent="body",
    )
for s, x in (("left", 1.65), ("right", 320 - 1.65)):
    for n, z in (("top", 78.2), ("bottom", 18.2)):
        P.place(
            "plate_screw",
            f"side_screw_{s}_{n}",
            x,
            photo(20.3, "TH441+TH436+HOL", "head centre", 0.5),
            photo(z, "TH441+TH436+HOL", "head centre", 0.7),
            face=s,
            parent="body",
        )
for i, (x, y) in enumerate([(6.5, 80), (313.5, 80), (6.5, 288), (313.5, 288), (70, 351.5), (250, 351.5), (46, 6.5), (274, 6.5)]):
    P.place(
        "plate_screw",
        f"base_screw_{i + 1}",
        photo(x, "GFADE", "small guide photo of the underside, laid flat", 3),
        photo(y, "GFADE", "small guide photo of the underside, laid flat", 3),
        Z0 + 1.65,
        face="bottom",
        parent="body",
    )
CX = [72.0, 127.0, 182.0, 237.0]
for i, c in enumerate(CX):
    for n, y in (("rear", 239.03), ("front", 295.09)):
        P.place("fader_screw", f"fader_{i + 1}_screw_{n}", G_(c + 11.26), G_(y), HF - 1.25, face="top", parent="cover")
for n, x, y in (("mic_a", 18.2, 15.11), ("mic_b", 37.98, 34.9), ("aux", 28.09, 44.61)):
    P.place("socket_screw", "screw_" + n, G_(x), G_(y), HF, face="top", parent="cover")
for n, x, z in [(f"rca_ch{i + 1}", x, 67.56) for i, x in enumerate(RX)] + [
    ("rca_fx", 96.81, 27.26),
    ("rca_out", 66.82, 27.26),
    ("xlr_left_a", 174.91, 36.16),
    ("xlr_left_b", 155.13, 16.38),
    ("xlr_right_a", 139.91, 36.16),
    ("xlr_right_b", 120.13, 16.38),
]:
    P.place("socket_screw", "screw_" + n, GR(x), 0, GR(z), face="rear", parent="body")
P.place(
    "fader_sticker",
    "front.sticker",
    photo(39.4, "TH391+EFRONT", "middle", 0.4),
    356.9,
    photo(56.0, "TH391+EFRONT", "middle", 0.6),
    face="front",
    parent="body",
)
P.place(
    "serial_label",
    "rear.serial_label",
    photo(29.1, "TH421", "middle", 0.4),
    0,
    photo(14.2, "TH421", "middle", 0.4),
    face="rear",
    parent="body",
)

# ---- 12. places: top controls -------------------------------------------------------------------------------------------------
S = dict(mic="mic", mst="master", vcf="filter", hp="headphones", xf="crossfader")
KN = [
    ("mic.gain", 101.77, "Mic / aux gain", "GAIN"),
    ("mic.hf", 121.77, "Mic / aux high EQ", "HF"),
    ("mic.lf", 141.77, "Mic / aux low EQ", "LF"),
]
KN = [("knob_small", i, 28.24, y, "mic", n, l) for i, y, n, l in KN] + [
    ("knob_small", "phones.mix", 28.24, 247.05, "hp", "Cue / mix", "CUE MIX"),
    ("knob_small", "phones.level", 28.24, 277.05, "hp", "Headphones level", "PHONES"),
    ("knob_small", "master.level", 282.5, 115.52, "mst", "Master level", "MASTER"),
    ("knob_small", "booth.level", 282.5, 141.53, "mst", "Booth level", "BOOTH"),
    ("knob_eq", "filter.resonance", 282.5, 179.81, "vcf", "Filter resonance", "RESONANCE"),
    ("knob_eq", "filter.freq", 282.5, 300.15, "vcf", "Filter frequency", "FREQ"),
]
for i, c in enumerate(CX):
    n = f"ch{i + 1}"
    KN += [
        ("knob_small", n + ".trim", c, 25.0, n, f"Channel {i + 1} trim", "TRIM"),
        ("knob_eq", n + ".hf", c, 69.57, n, f"Channel {i + 1} high EQ", "HF"),
        ("knob_eq", n + ".mf", c, 99.57, n, f"Channel {i + 1} mid EQ", "MF"),
        ("knob_eq", n + ".lf", c, 129.65, n, f"Channel {i + 1} low EQ", "LF"),
        ("knob_fx", n + ".fx", c, 159.63, n, f"Channel {i + 1} X:FX dry / wet", "X:FX"),
    ]
sec = lambda g: S.get(g) or "channel_" + g[2:]
for part, id, x, y, g, name, lab in KN:
    P.put(part, id, (G_(x), G_(y)), sec(g), name, label=lab)
    if part == "knob_small":
        P.place("pot_nut", id + "_nut", G_(x), G_(y), HF, face="top", parent="cover")
KY = [
    ("key_red", "mic.cue", 28.24, 180.03, "mic", "Mic / aux cue", "CUE"),
    ("key_green", "mic.on", 28.24, 202.04, "mic", "Mic / aux on", "CH ON"),
    ("key_red", "filter.fx", 282.5, 202.04, "vcf", "X:FX return to filter", "X:FX"),
    ("key_orange", "filter.hpf", 282.5, 224.03, "vcf", "High pass filter", "HPF"),
    ("key_orange", "filter.bpf", 282.5, 246.06, "vcf", "Band pass filter", "BPF"),
    ("key_orange", "filter.lpf", 282.5, 268.05, "vcf", "Low pass filter", "LPF"),
]
for i, c in enumerate(CX):
    KY += [
        ("key_blue", f"ch{i + 1}.filter", c, 202.04, f"ch{i + 1}", f"Channel {i + 1} to filter", "FILTER"),
        ("key_red", f"ch{i + 1}.cue", c, 224.03, f"ch{i + 1}", f"Channel {i + 1} cue", "CUE"),
    ]
for part, id, x, y, g, name, word in KY:
    P.put(part, id, (G_(x), G_(y)), sec(g), name, cap_text=word)
SW = [
    ("slide_switch", "mic.source", 28.53, 79.52, 180, "mic", "MIC or AUX"),
    ("slide_switch", "phones.split", 28.53, 224.31, 0, "hp", "Split cue on / off"),
    ("slide_switch_3", "xfader.curve", 282.49, 328.83, 0, "xf", "Crossfader curve"),
]
for i, c in enumerate(CX):
    SW += [
        ("slide_switch", f"ch{i + 1}.source", c, 42.2, 0, f"ch{i + 1}", f"Channel {i + 1} phono or line"),
        ("slide_switch_3", f"ch{i + 1}.xfade", c, 183.29, 0, f"ch{i + 1}", f"Channel {i + 1} crossfader side X / off / Y"),
    ]
for part, id, x, y, rot, g, name in SW:
    P.put(part, id, (G_(x), G_(y)), sec(g), name, **({"rot_deg": rot} if rot else {}))
COLS = ["#ff2c4a"] + ["#ffb03a"] * 3 + ["#8ef03a"] * 5
VALS = ["+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20"]


def meter(id, x, y0, section, name):
    row = []
    for i in range(9):
        q = f"{id}.led_{i + 1}"
        P.place(
            "led_red" if i == 0 else "led_orange" if i < 4 else "led_green",
            q,
            G_(x, 0.05),
            G_(y0 + 7.5 * i, 0.05),
            HF,
            parent="cover",
        )
        row.append(q)
    P.control_of(
        row,
        id,
        (G_(x, 0.05), G_(y0 + 30, 0.05)),
        section,
        name,
        "led_meter",
        src="GTOP",
        tol=0.1,
        w=2.61,
        d=65.1,
        h=0.0,
        style="led_9",
        leds=dict(count=9, w=2.61, d=5.09, pitch=7.5, y0=y0, columns=[x], colors=COLS, values=VALS),
    )


for i, c in enumerate(CX):
    meter(f"ch{i + 1}.meter", c - 8.0, 241.77, f"channel_{i + 1}", f"Channel {i + 1} level meter")
meter("meter.left", 275.98, 32.9, "meter", "Main level meter left / cue")
meter("meter.right", 288.99, 32.9, "meter", "Main level meter right / programme")
for i, c in enumerate(CX):
    x = c + 11.25
    P.put(
        "fader_cap",
        f"ch{i + 1}.fader",
        (G_(x), G_(267.0, 0.2, "drawn in the middle")),
        f"channel_{i + 1}",
        f"Channel fader {i + 1}",
        slot=dict(x=x, y0=240.6, y1=294.0, w=2.92),
        scale=dict(
            x0=round(c + 3.05, 2),
            x1=round(c + 8.2, 2),
            y0=244.97,
            y1=288.8,
            ticks=11,
            major_every=10,
            line_mm=0.35,
            major_line_mm=0.75,
        ),
        travel_mm=45,
    )
    P.place("channel_fader", f"ch{i + 1}.fader_body", G_(x), G_(267.06), HF, parent="cover")
P.put(
    "fader_cap",
    "xfader.fader",
    (G_(154.55), G_(335.3)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=335.32, x0=128.49, x1=180.49, w=2.89),
    travel_mm=45,
    cap=dict(
        w=G_(9.7, 0.2, "across the slot, as placed"),
        d=G_(20.0, 0.15, "along y, as placed"),
        h=GR(17.3, 0.1),
        color="#131315",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
)
P.place("crossfader_body", "xfader.fader_body", G_(154.5), G_(335.32), HF, parent="cover")
P.put("xlr_female", "mic.in", (G_(28.1), G_(25.08)), "mic", "Microphone in", label="MIC")
P.put("rca_aux_white", "mic.aux_l", (G_(21.13), G_(51.61)), "mic", "Aux in, left", label="L")
P.put("rca_aux_red", "mic.aux_r", (G_(35.05), G_(51.61)), "mic", "Aux in, right", label="R")
P.put("jack_6_35", "phones.out_6_35", (G_(28.09), G_(308.56)), "headphones", "Headphones 6.35 mm", label="PHONES")
P.put("jack_3_5", "phones.out_3_5", (G_(22.59), G_(328.56)), "headphones", "Headphones 3.5 mm", label="PHONES")

# ---- 13. places: rear ----------------------------------------------------------------------------------------------------------
for i, x in enumerate(RX):  # seen from behind the channels run 1 to 4 from the right: channel 1 stands behind its strip
    n = 4 - i
    for kind, z in (("phono", 74.55), ("line", 60.54)):
        for side, s in (("l", 1), ("r", -1)):
            P.put(
                "rca_socket",
                f"rear.ch{n}_{kind}_{side}",
                (GR(x + s * 6.98), GR(z)),
                "rear",
                f"Channel {n} {kind} in, {'left' if side == 'l' else 'right'}",
                face="rear",
                label=side.upper(),
                group_label=kind.upper(),
            )
for n, x, name, lab in (
    ("fx_return", 103.85, "X:FX return", "X:FX RTN"),
    ("fx_send", 89.85, "X:FX send", "X:FX SND"),
    ("record", 73.86, "Record out", "RECORD"),
    ("booth", 59.86, "Booth out", "BOOTH"),
):
    for side, z in (("l", 34.2), ("r", 20.3)):
        P.put(
            "rca_socket",
            f"rear.{n}_{side}",
            (GR(x), GR(z)),
            "rear",
            f"{name}, {'left' if side == 'l' else 'right'}",
            face="rear",
            label=side.upper(),
            group_label=lab,
        )
P.put("xlr_male", "rear.master_l", tuple(map(GR, XL)), "rear", "Master out, left", face="rear", label="L", group_label="MASTER")
P.put("xlr_male", "rear.master_r", tuple(map(GR, XR)), "rear", "Master out, right", face="rear", label="R", group_label="MASTER")
P.put("power_switch", "rear.power", (GR(297.48), GR(65.7)), "rear", "Power switch", face="rear")
P.put("iec_inlet", "rear.mains", (GR(269.99), GR(29.36)), "rear", "Mains inlet", face="rear", label="AC MAINS IN")
P.place("earth_post", "rear.earth", GR(27.11), 0, GR(62.17), face="rear", parent="body")

# ---- 14. printing on the top ---------------------------------------------------------------------------------------------------
line = lambda pts, w, what, src="GTOP", face="top", color=WHITE, **kw: P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    face=face,
    points=pts,
    line_mm=w,
    color=color,
    title=what,
    **kw,
)
solid = lambda outs, what, color=WHITE, src="GTOP", face="top", **kw: P.print(
    "printed_icon",
    [
        min(p[0] for o in outs for p in o),
        min(p[1] for o in outs for p in o),
        max(p[0] for o in outs for p in o),
        max(p[1] for o in outs for p in o),
    ],
    src,
    face=face,
    outlines=outs,
    icon=what,
    color=color,
    title=what,
    **kw,
)
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
word = lambda t, b, color=WHITE, **kw: P.text(t, [round(v, 2) for v in b], "GTOP", color=color, **kw)
rr = lambda x, y, w, d, r: rrect(x, y, w, d, r)


def frame(poly, w, what):
    """a framed group: darker smooth field with a white line round it"""
    solid([poly], "dark field under " + what, FIELD)
    line(poly + [poly[0]], w, "frame round " + what)


ex = lambda px, py: [tx(px), ty(py)]


def rounded_poly(pts, r):
    """polygon with its corners rounded (radius r or one radius per corner)"""
    out = []
    for i, b in enumerate(pts):
        a, c, q = pts[i - 1], pts[(i + 1) % len(pts)], r[i] if isinstance(r, list) else r
        u, v = [(p[0] - b[0], p[1] - b[1]) for p in (a, c)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        cut = q / max(1e-6, math.tan(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / lu / lv))) / 2))
        p, s = [b[0] + u[0] / lu * cut, b[1] + u[1] / lu * cut], [b[0] + v[0] / lv * cut, b[1] + v[1] / lv * cut]
        out += [
            [
                round((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * b[0] + t * t * s[0], 3),
                round((1 - t) ** 2 * p[1] + 2 * t * (1 - t) * b[1] + t * t * s[1], 3),
            ]
            for t in (0, 0.2, 0.4, 0.6, 0.8, 1)
        ]
    return out


edge = rrect(160, 179, 311.0, 349.0, 8.5)
line(edge + [edge[0]], 1.9, "slightly darker line round the plate", color="#141416", src="TH446")
for sx in (0, 1):
    for sy in (0, 1):
        q = (
            [[10.5, 0.0], [10.5, 2.1]]
            + [
                [round(10.3 - 8.2 * math.sin(math.radians(a)), 3), round(10.3 - 8.2 * math.cos(math.radians(a)), 3)]
                for a in range(0, 91, 9)
            ]
            + [[2.1, 10.5], [0.0, 10.5]]
        )
        line(
            [[320 - u if sx else u, 358 - v if sy else v] for u, v in q],
            0.5,
            "no print: the open gap between the notched plate and the case corner",
            color="#030303",
        )
frame(
    rounded_poly(
        [ex(286, 268), ex(1303, 268), ex(1303, 728), ex(254, 728), ex(254, 590), ex(286, 540)], [2.4, 2.4, 2.4, 2.4, 1.5, 1.5]
    ),
    0.4,
    "the EQ",
)
frame(
    rounded_poly(
        [ex(1381, 124), ex(1485, 124), ex(1485, 305), ex(1495, 335), ex(1495, 523), ex(1373, 523), ex(1373, 335), ex(1381, 305)],
        [2.4, 2.4, 1.0, 1.0, 2.4, 2.4, 1.0, 1.0],
    ),
    0.4,
    "the main meter",
)
frame(rr(28.24, 277.31, 34.16, 126.02, 2.4), 0.4, "the headphones group")
frame(rr(282.51, 239.24, 33.88, 156.03, 2.4), 0.4, "the filter")
for c in CX:
    frame(rr(c - 10.91, 271.65, 13.78, 70.49, 2.4), 0.4, "the channel meter")
for px in (506, 785, 1063.5):
    line([ex(px, 292), ex(px, 699)], 0.4, "divider between two EQ strips")
    line([ex(px, 866), ex(px, 1506)], 0.4, "divider between two channels")
line([ex(144.5, 293), ex(144.5, 381)], 0.4, "line from AUX to its switch")
line([ex(145, 779), ex(145, 866)], 0.4, "line from LF to CUE")
import json

J = json.load(open(f"{P.raw}/work/words.json"))
FIX = {"inf": "∞", "+8": "+6"}  # the guide draws +8 at the end of the EQ rings, the sold unit says +6
key_ink = {
    "CUE": "#7a1024",
    "X:FX": "#7a1024",
    "CH ON": "#3c4a10",
    "FILTER": "#1c2a66",
    "HPF": "#26262a",
    "BPF": "#26262a",
    "LPF": "#5a1a10",
}
for t, b in J["top"]:
    word(t, b)
for i, c in enumerate(CX):
    for t, b in J["ch"]:
        q = [b[0] + 55 * i, b[1], b[2] + 55 * i, b[3]]
        word(FIX.get(t, t), q, key_ink[t] if t in key_ink else WHITE, **({"level": 1.52} if t in key_ink else {}))
for t, b in J["key"]:
    word(t, b, key_ink[t], level=1.52)
P.print(
    "printed_text",
    [52.4, 118.6, 55.3, 138.7],
    "GTOP",
    text="TOTAL KILL EQ",
    size_mm=2.0,
    turn_deg=-90,
    reads="bottom to top",
    color=WHITE,
)
for x in (28.24,):  # figures and ticks of the mic section
    pass


def figures(c, names, r=8.4, size=1.5):
    for i, t in enumerate(names):
        x, y = pol(c, r + (0.3 if len(t) > 1 else 0), -150 + 300 * i / (len(names) - 1))
        w = 0.9 * len(t) * size / 1.5
        P.print(
            "printed_text",
            [round(x - w / 2, 2), round(y - size / 2, 2), round(x + w / 2, 2), round(y + size / 2, 2)],
            "GTOP",
            text=t,
            size_mm=size,
            color=WHITE,
        )


ELEVEN = [str(i) for i in range(11)]
figures((28.24, 101.77), ELEVEN)
figures((282.5, 115.52), ELEVEN)
figures((282.5, 141.53), ELEVEN)
figures((28.24, 277.05), ELEVEN + ["11"])
for c in [(28.24, 121.77), (28.24, 141.77)] + [(x, 25.0) for x in CX]:
    P.print(
        "printed_ticks",
        [c[0] - 8.1, c[1] - 8.1, c[0] + 8.1, c[1] + 8.1],
        "GTOP",
        centre=list(c),
        r0=6.55,
        r1=8.1,
        marks=[[a, 0.35] for a in range(-120, 121, 30)],
        color=WHITE,
    )
    for s in (-1, 1):
        line(
            [[c[0] + s * 3.2, c[1] + 5.75], [c[0] + s * 3.85, c[1] + 7.0], [c[0] + s * 5.9, c[1] + 7.0]],
            0.35,
            "end tick that runs on to its sign",
        )
P.print(
    "printed_ticks",
    [20.1, 238.9, 36.4, 255.2],
    "GTOP",
    centre=[28.24, 247.05],
    r0=6.55,
    r1=8.1,
    marks=[[a, 0.35] for a in range(-150, 151, 30)],
    color=WHITE,
)
RIN, ROUT = 7.05, [
    (-167, 7.95),
    (-165, 8.05),
    (-120, 8.5),
    (-90, 8.95),
    (-60, 9.2),
    (0, 9.45),
    (30, 9.7),
    (60, 9.95),
    (90, 10.05),
    (110, 10.1),
    (130, 10.1),
]


def rout(a):
    for (a0, r0), (a1, r1) in zip(ROUT, ROUT[1:]):
        if a0 <= a <= a1:
            return r0 + (r1 - r0) * (a - a0) / (a1 - a0)
    return ROUT[-1][1]


def ring_print(c, color, what):
    cuts = [-167, -107.5, -67, -30.5, 11.25, 69, 129.5]
    segs = []
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        a, b = a + (1.4 if i else 0), b - (1.4 if i < len(cuts) - 2 else 0)
        n = max(4, int((b - a) / 6))
        A_ = [a + (b - a) * k / n for k in range(n + 1)]
        segs.append([pol(c, RIN, q) for q in A_] + [pol(c, rout(q), q) for q in A_[::-1]])
    solid(segs, what, color)


tri = lambda x, y, sx, sy, a, b: [
    [x, y],
    [x + sx * a + (0 if sx else -b), y + (sy * a if sy else -b)],
    [x + sx * a + (0 if sx else b), y + (sy * a if sy else b)],
]
for c in CX:
    for y in (69.57, 99.57, 129.65):
        ring_print((c, y), WHITE, "EQ ring of six segments, growing clockwise")
        solid([[[c - 1.15, y - 13.65], [c + 1.15, y - 13.65], [c, y - 11.7]]], "middle mark")
    A_ = [15 + 112 * k / 18 for k in range(19)]
    ro = lambda a: 12.5 + 1.05 * min(1, max(0, (a - 15) / 65)) ** 0.8
    for s in (-1, 1):
        q = (
            [pol((c, 159.63), 12.35, s * a) for a in A_]
            + [[c + s * a, 159.63 + b] for a, b in ((9.57, 7.26), (8.83, 6.78), (8.83, 8.37), (10.39, 8.37))]
            + [pol((c, 159.63), ro(a), s * a) for a in A_[::-1]]
        )
        solid([q], "X:FX ring: a sickle from 15 to 129 degrees; its end is cut flat, with a barb on the inner side", src="GTOP")
ring_print((282.5, 179.81), ORANGE, "RESONANCE ring of six segments, growing clockwise")
for x, y, d in (
    (275.0, 307.3, 2.1),
    (272.1, 300.0, 2.7),
    (275.0, 292.7, 3.1),
    (282.3, 289.0, 3.8),
    (290.2, 292.1, 4.6),
    (294.2, 300.0, 5.6),
    (291.2, 308.9, 7.1),
):
    P.print(
        "printed_dots",
        [x - d / 2, y - d / 2, x + d / 2, y + d / 2],
        "GTOP+TH446",
        points=[[x, y]],
        dot_mm=d,
        color=ORANGE,
        title="FREQ dot: the dots grow clockwise from the lower left",
    )
for px in (506, 785, 1063.5):
    a, b = tx(px - 53), tx(px + 53)
    solid([[[a, ty(790)], [b, ty(790)], [b - 0.6, ty(811)], [a + 0.6, ty(811)]]], "X:FX bar between two channels", ORANGE)
    line([[a + 0.6, ty(822.5)], [b - 0.6, ty(822.5)]], 1.0, "second line under the X:FX bar", color=ORANGE)
    line([[a + 0.6, ty(831)], [b - 0.6, ty(831)]], 0.35, "third, fine line under the X:FX bar", color=ORANGE)
    m = tx(px)
    P.print("printed_text", [m - 3.4, ty(800.5) - 1.05, m + 3.4, ty(800.5) + 1.05], "GTOP", text="X:FX", size_mm=2.1, color=INK)
for x, y in [(c, 42.2) for c in CX] + [(c, 183.29) for c in CX] + [(28.53, 79.52), (28.53, 224.31)]:
    solid(
        [[[x - 9.0, y], [x - 6.6, y - 1.45], [x - 6.6, y + 1.45]], [[x + 9.0, y], [x + 6.6, y - 1.45], [x + 6.6, y + 1.45]]],
        "arrow signs beside the switch",
    )
for y in (26.98,):
    for a, b in ((277.35, 279.2), (285.8, 287.6)):
        line([[a, y], [b, y]], 0.35, "dash")
for a, b in ((278.1, 279.2), (286.75, 287.9)):
    line([[a, 99.55], [b, 99.55]], 0.35, "dash")


def bow(cx, cy, half, end, waist, upright=False):
    """white bar with hollow long edges that joins two round sockets"""
    q = [
        [-half, -end],
        [-half * 0.4, -waist],
        [half * 0.4, -waist],
        [half, -end],
        [half * 0.72, 0],
        [half, end],
        [half * 0.4, waist],
        [-half * 0.4, waist],
        [-half, end],
        [-half * 0.72, 0],
    ]
    return [[round(cx + (v if upright else u), 3), round(cy + (u if upright else v), 3)] for u, v in q]


solid([bow(28.09, 51.61, 1.75, 1.9, 1.5)], "white bar that joins the two aux sockets", src="TH446")
line([ex(174.5, 1582), ex(174.5, 1688), ex(140, 1688), ex(140, 1676)], 0.35, "line that joins both headphone sockets")
line(arc(22.35, 326.0, 4.95, 180, 360, 14), 0.8, "headband of the headphones sign", src="TH446")
solid([rr(17.5, 327.7, 2.8, 4.2, 0.9), rr(27.3, 327.7, 2.8, 4.2, 0.9)], "ear cups of the headphones sign", src="TH446")
for pts in (
    [[272.9, 320.6], [277.5, 322.1]],
    [[272.9, 322.1], [277.5, 320.6]],
    [[280.1, 320.4], [284.8, 320.4]],
    [[281.1, 320.5], [280.2, 322.7]],
    [[283.8, 320.5], [284.7, 322.7]],
    [[287.3, 322.8], [287.3, 320.4], [292.1, 320.4], [292.1, 322.8]],
    [[275.2, 323.1], [278.3, 325.1]],
    [[282.45, 323.0], [282.45, 325.1]],
    [[289.8, 323.1], [286.3, 325.1]],
):
    line(pts, 0.4, "crossfader curve sign", src="TH446")
KI = dict(color="#26262a", level=1.52)
line([[279.9, 227.0], [280.9, 225.0], [281.4, 225.3], [285.0, 225.3]], 0.25, "high pass curve under the word", src="TH446", **KI)
line(
    [[278.6, 249.0], [281.3, 249.0], [282.0, 247.9], [282.6, 246.4], [283.3, 247.9], [284.0, 249.0], [286.5, 249.0]],
    0.25,
    "band pass curve under the word",
    src="TH446",
    **KI,
)
line([[279.8, 269.4], [283.4, 269.4], [283.9, 269.1], [285.0, 271.4]], 0.25, "low pass curve under the word", src="TH446", **KI)
P.brand(J["brand"]["ah"], "GTOP", "maker name")
P.brand(J["brand"]["xone"], "GTOP", "model name with its sign")

# ---- 15. printing on the walls -------------------------------------------------------------------------------------------------
RF = dict(src="TH421", face="rear")


def rsay(t, u0, u1, z0, z1, src="TH421"):
    """a word on the rear; u = mm from the left edge as you look at the rear"""
    P.text(t, [round(320 - u1, 2), z0, round(320 - u0, 2), z1], src, face="rear", color=WHITE)


rl = lambda pts, w, what: line([[round(320 - u, 2), z] for u, z in pts], w, what, **RF)
for x in RX:
    c = 320 - x
    rsay("PHONO", c - 5.4, c + 5.3, 83.1, 85.4)
    rsay("LINE", c - 3.2, c + 3.1, 49.4, 51.8)
    for z in (74.3, 60.3):
        rsay("L", c - 17.1, c - 15.7, z - 1.15, z + 1.15)
        rsay("R", c + 14.9, c + 16.6, z - 1.15, z + 1.15)
    solid(
        [bow(x, 74.55, 1.75, 1.95, 1.5), bow(x, 60.54, 1.75, 1.95, 1.5)], "white bars that join a left and a right socket", **RF
    )
for x in (103.85, 89.85, 73.86, 59.86):
    solid([bow(x, 27.25, 1.75, 1.95, 1.5, True)], "white bar that joins a left and a right socket", **RF)
for x in (213.1, 154.5, 96.1):
    P.print(
        "printed_line",
        [x - 0.25, 49.0, x + 0.25, 85.2],
        "GREAR",
        face="rear",
        color=WHITE,
        points=[[x, 49.0], [x, 85.2]],
        line_mm=0.5,
        title="line between two channels",
    )
for t, *b in (
    ("OFF", 18.6, 23.5, 77.6, 79.8),
    ("0", 25.0, 26.3, 77.8, 79.7),
    ("ON", 19.0, 23.0, 50.8, 53.0),
    ("I", 25.1, 25.6, 50.9, 52.7),
    ("AC MAINS IN ~", 42.3, 58.0, 16.0, 17.9),
    ("100 - 240V~", 43.5, 56.5, 13.2, 15.0),
    ("50/60Hz ~ 25W", 42.8, 57.0, 10.5, 12.3),
    ("MASTER", 166.5, 178.2, 40.0, 42.2),
    ("L", 164.0, 165.4, 34.2, 36.5),
    ("R", 198.9, 200.6, 34.2, 36.5),
    ("X:FX", 213.0, 219.3, 44.5, 46.8),
    ("RTN", 213.4, 219.1, 41.0, 43.3),
    ("X:FX", 227.0, 233.3, 44.5, 46.8),
    ("SND", 227.2, 233.2, 41.0, 43.3),
    ("RECORD", 240.4, 252.0, 41.0, 43.3),
    ("BOOTH", 255.1, 265.3, 41.0, 43.3),
    ("L", 269.2, 270.7, 37.8, 40.0),
    ("R", 269.4, 271.2, 12.8, 15.0),
    ("ENGINEERED IN THE UK BY ALLEN & HEATH LIMITED", 209.4, 249.9, 9.3, 10.6),
    ("MADE IN CHINA", 254.9, 267.2, 9.3, 10.6),
    ("SERIAL No:", 273.7, 282.4, 18.1, 19.5),
):
    rsay(t, *b)
block = lambda rows, u0, z, step, h: [
    rsay(t, u0, u1, round(z - i * step - h, 2), round(z - i * step, 2)) for i, (t, u1) in enumerate(rows)
]
block(
    [
        ("WARNING: THIS", 26.1),
        ("APPLIANCE MUST BE", 30.2),
        ("CONNECTED TO A MAINS", 33.4),
        ("SOCKET OUTLET WITH A", 32.8),
        ("PROTECTIVE EARTHING", 32.3),
        ("CONNECTION.", 25.0),
    ],
    14.0,
    36.7,
    2.11,
    1.45,
)
block(
    [
        ("ATTENTION: CET", 26.8),
        ("APPAREIL DOIT ETRE", 30.2),
        ("RACCORDE A UNE PRISE", 32.6),
        ("ELECTRIQUE SECURISEE", 32.6),
        ("RELIEE A LA TERRE.", 28.8),
    ],
    14.0,
    22.9,
    2.11,
    1.45,
)
block(
    [
        ("LAITE ON LIITETTAVA", 83.5),
        ("SUOJAMAADOI-", 79.6),
        ("TUSKOSKETTIMILLA", 82.8),
        ("VARUSTETTUUN", 79.8),
        ("PISTORASIAAN", 78.9),
    ],
    67.0,
    36.5,
    2.11,
    1.45,
)
block([("APPARATET MA", 79.2), ("TILKOPLES JORDET", 82.0), ("STIKKONTAKT", 78.0)], 67.0, 25.2, 2.11, 1.45)
block([("APPARATEN SKALL", 81.8), ("ANSLUTAS TILL JORDAT", 85.4), ("UTTAG", 72.3)], 67.0, 18.1, 2.11, 1.45)
block(
    [
        ("THIS DEVICE COMPLIES WITH PART 15 OF", 305.7),
        ("THE FCC RULES. OPERATION IS SUBJECT TO", 307.1),
        ("THE FOLLOWING TWO CONDITIONS:", 301.8),
        ("(1) THIS DEVICE MAY NOT CAUSE HARMFUL", 307.3),
        ("INTERFERENCE, AND (2) THIS DEVICE MUST", 307.3),
        ("ACCEPT ANY INTERFERENCE RECEIVED,", 304.0),
        ("INCLUDING INTERFERENCE THAT MAY", 303.0),
        ("CAUSE UNDESIRED OPERATION.", 298.6),
        ("CAN ICES-3 (B)/NMB-3 (B)", 293.5),
    ],
    273.6,
    39.9,
    2.13,
    1.4,
)
rl([[39.7, 12.6], [60.1, 12.6], [60.1, 15.7], [39.7, 15.7], [39.7, 12.6]], 0.35, "box round the voltage")
rl([[138.95, 13.8], [138.95, 43.3], [139.7, 44.1], [205.3, 44.1], [206.05, 43.3], [206.05, 13.8]], 0.5, "bracket round MASTER")
rl(
    [[265.8, 39.9], [267.6, 39.9], [268.3, 39.2], [268.3, 13.5], [267.6, 12.8], [265.8, 12.8]],
    0.45,
    "bracket for the L and R rows",
)
# the small signs, u = mm from the left edge as you look at the rear
cen = lambda u, z, rr_, a0=0, a1=360, n=36: [
    [u + rr_ * math.cos(math.radians(a0 + (a1 - a0) * i / n)), z + rr_ * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
    for i in range(n + 1)
]
fillr = lambda polys, what: solid([[[round(320 - u, 2), round(z, 2)] for u, z in q] for q in polys], what, **RF)
rl(cen(278.4, 68.8, 2.9), 0.35, "ring: use up to 2,000 m only")
fillr(
    [[[276.1, 68.7], [277.0, 70.4], [277.5, 69.5], [278.4, 71.3], [279.3, 69.5], [279.8, 70.4], [280.7, 68.7]]], "three mountains"
)
rsay("<2000m", 276.1, 280.7, 67.2, 68.3)
rl(cen(278.4, 61.5, 2.9), 0.35, "ring: not for tropical climate")
fillr([cen(278.4, 61.5, 2.8, 190, 350, 16)], "water, lower part of the ring")
for u in (277.2, 278.5, 279.8):
    rl([[u, 61.4], [u + 0.35, 62.1], [u - 0.2, 62.8], [u + 0.2, 63.6]], 0.22, "steam")
rl([[276.5, 63.5], [280.6, 59.6]], 0.3, "stroke through the ring")
rl([[275.0, 57.3], [281.7, 50.5]], 0.25, "cross over the bin")
rl([[281.7, 57.3], [275.0, 50.5]], 0.25, "cross over the bin")
rl([[276.6, 56.1], [277.3, 51.1], [279.6, 51.1], [280.2, 56.1], [276.6, 56.1]], 0.25, "bin")
rl([[277.6, 56.6], [277.6, 56.95], [279.1, 56.95], [279.1, 56.6]], 0.25, "handle of the bin")
fillr([cen(279.4, 51.5, 0.7, n=20)], "wheel of the bin")
P.print("printed_fill", [38.8, 48.2, 44.4, 49.7], "TH421", face="rear", color=WHITE, title="bar under the bin")
rl(cen(277.2, 44.9, 1.9, 75, 285, 20), 0.55, "CE sign, C")
rl(cen(281.2, 44.9, 1.9, 75, 285, 20), 0.55, "CE sign, E")
rl([[279.4, 44.9], [280.9, 44.9]], 0.55, "CE sign, bar of the E")
fillr(
    [[[44.2, 68.8], [47.6, 68.8], [47.6, 71.9], [44.2, 71.9]]],
    "padlock over the lock slot; the dark letter in it is a maker sign: leave it out",
)
rl([[44.9, 71.9], [44.9, 72.6]] + cen(45.9, 72.5, 1.0, 180, 0, 10) + [[46.9, 71.9]], 0.55, "bow of the padlock")
for x0, x1, z in ((23.5, 30.7, 51.6), (25.2, 29.0, 50.0), (26.4, 27.8, 48.55)):
    line([[x0, z], [x1, z]], 0.3, "earth sign under the post", src="GREAR", face="rear")
line([[27.1, 51.6], [27.1, 54.0]], 0.25, "earth sign under the post", src="GREAR", face="rear")
P.brand([10.0, 79.4, 43.7, 83.8], "TH421", "maker name", face="rear")
P.brand([12.5, 73.6, 43.7, 78.1], "TH421", "model name with its sign", face="rear")
P.brand([76.4, 39.2, 242.6, 62.0], "TH391", "model name with its sign, large", face="front")
P.brand([95.8, 39.0, 260.8, 60.6], "HOL", "maker name, letters 21 high", face="left")
P.brand([95.8, 39.0, 260.8, 60.6], "TH436", "maker name, letters 21 high", face="right")


def on_desk():
    """every height on the walls was read from the drawn foot (4.15): lift pieces, sockets and prints to the real desk level"""
    ends = ("front", "rear", "left", "right")
    up = lambda q: [round(q[0], 3), round(q[1] + LIFT, 3)]
    for it in P.items:
        if it.get("points") in ends:
            it["z"] = it["z"] + LIFT
        elif it.get("face") in ends:
            it["b"] = it["b"] + LIFT
    for f in ends:
        for q in P.prints[f]:
            q["rect"] = [q["rect"][0], round(q["rect"][1] + LIFT, 3), q["rect"][2], round(q["rect"][3] + LIFT, 3)]
            if q.get("points"):
                q["points"] = [up(v) for v in q["points"]]
            if q.get("outlines"):
                q["outlines"] = [[up(v) for v in o] for o in q["outlines"]]


def on_desk_cam(f):
    """the cameras were solved with the top face at 92.18: the same camera, with the unit on its real feet"""
    c = json.load(open(f"{P.raw}/work/{f}"))
    c["camera_position_mm"][2] = round(c["camera_position_mm"][2] + LIFT, 2)
    json.dump(c, open(f"{P.raw}/work/desk-{f}", "w"))
    return "desk-" + f


on_desk()

# ---- 16. proof and words -------------------------------------------------------------------------------------------------------
P.spare(
    "foot",
    "AK8830",
    "https://www.bopdj.com/allen-heath-ak8830-replacement-foot-for-xone-43-43c-db2.html",
    "https://www.bopdj.com/allen-heath-ak8830-replacement-foot-for-xone-43-43c-db2.html",
    "the foot from below",
)
P.spare(
    "crossfader_body",
    "AI11470",
    "https://www.bopdj.com/allen-heath-ai11470-crossfader-for-xone-96-xone-43c.html",
    "https://www.bopdj.com/allen-heath-ai11470-crossfader-for-xone-96-xone-43c.html",
    "the crossfader on its bracket",
    of="Xone:43C and Xone:96",
)
for k, f in (
    ("TH391", "cam-391.json"),
    ("TH436", "cam-436.json"),
    ("TH441", "cam-441.json"),
    ("TH421", "cam-421.json"),
    ("TH456", "cam-456.json"),
    ("TH461", "cam-461.json"),
    ("TH471", "cam-471.json"),
    ("TH481", "cam-481.json"),
):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, "work/" + on_desk_cam(f))
if os.path.exists(f"{P.raw}/work/cam-451.json"):  # solved from hand marks that already stand on the real feet
    P.camera_file("TH451", "work/cam-451.json")
P.gaps = [
    "bottom: no photo of the underside was found except a small one in the user guide (p.21): feet along y and the eight base screws are good to about 3 mm only; the depth of the dished foot is an estimate.",
    "inside: only the small guide photos of the opened case; fader bodies, inner flanges and stand-offs stay open.",
    "Foot height 6.7 +/-0.6: four photos agree (test photo of the 43C 6.5, maker picture of the 43C 6.6, maker pictures of the 43 rear 6.7 and front 7.0). The straight rear photo TH451 (Thomann) shows only 5.1 and 4.1, but its outline was cut out by hand and its left and right foot differ by 1 mm. The unit is therefore about 112.7 high, not the published 110, which is the drawing on its 4.15 stand-in feet; the listed 106 is the height without feet.",
    "The maker's site, its support pages and several shops refuse downloads from here: their links are kept, nothing was read from them.",
    "The guide draws three small circles on the channel dividers at y 208: no photo shows them, so they are left out. It also draws +8 on the EQ rings (the sold unit says +6), a male XLR for the mic (it is female) and a slotted earth post (it is plain).",
]
P.brief = dict(
    summary="Flat black steel four-channel analogue mixer, 320 x 358 mm, sunk fields and slanted vent slots on three walls, tall fluted knobs, glowing milky keys, orange accents.",
    start_from="allen-heath-xone-23c or -24 (same knob family, sockets, keys and fader cap; other case).",
    new_shapes=[
        "Case of two folded halves with round corners that rise into notches of the top plate.",
        "Sunk wall fields with a 45 degree step, vent slots and three dips.",
        "Three sizes of fluted knob with a white pointer.",
        "EQ and resonance rings that grow clockwise.",
        "Ribbed slide switch over an orange-brown board.",
    ],
)
P.play = [
    "PHONO / LINE: input of each channel.",
    "TRIM, HF, MF, LF: gain and three-band EQ with full kill.",
    "X:FX knob: from dry to the outside effect loop.",
    "X / OFF / Y: side of the crossfader.",
    "FILTER: sends the channel to the filter; HPF, BPF, LPF pick its kind, FREQ and RESONANCE shape it.",
    "CUE: headphones; SPLIT puts cue left and programme right.",
    "Curve switch: slow, medium or fast crossfader.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
