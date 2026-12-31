"""Allen & Heath Xone:24 packet. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-24/ (links and checksums are in sources.json).
Sister: allen-heath-xone-24c (same case, same panel, with a USB sound card). The same part ids are meant to be used in both.

Axes: x from the left side, y from the rear wall toward the player, z up from the desk.
Pictures: the maker's five straight studio photos were solved together (one bundle for front, rear, left, right; rms 0.5 to 1.2 px,
0.1 to 0.2 mm), the top photo was laid flat on the outline of the pan."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-24"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources -----------------------------------------------------------------------------------------------------------
A = "allen-heath_Xone24-"
P.source(
    "TOP",
    A + "Top-inc-Master-Insert-Shorting-Plugs-scaled.jpg",
    title="Maker studio photo, straight from above, 2560 px",
    tag="photo",
    tol=0.2,
)
P.source("FRONT", A + "Front-scaled.jpg", title="Maker studio photo, straight front, 2560 px", tag="photo", tol=0.2)
P.source("REAR", A + "Rear-scaled.jpg", title="Maker studio photo, straight rear, 2560 px", tag="photo", tol=0.2)
P.source("LEFT", A + "Left-scaled.jpg", title="Maker studio photo, straight left side, 2560 px", tag="photo", tol=0.2)
P.source("RIGHT", A + "Right-scaled.jpg", title="Maker studio photo, straight right side, 2560 px", tag="photo", tol=0.2)
P.source(
    "LANGLE", "allen-heath_Xone-24-LeftAngle-with-turntables-scaled.jpg", title="Maker photo in blue light, from the front left"
)
P.source("HEAD", "allen-heath_Xone-24-Header-1.jpg", title="Maker photo in blue light, close crop of the front half")
P.source("HEADC", "allen-heath_Xone-24C-Header-2.jpg", title="Maker photo of the sister Xone:24C in blue light")
for k, what in dict(
    TH301="straight front",
    TH302="straight left side",
    TH303="straight rear",
    TH304="rear edge and top, from above",
    TH321="unit switched off with power supply and shorting plugs",
    TH322="from the front and above",
    TH331="straight bottom",
    TH336="close-up: meter, gain, EQ and filter knobs",
    TH341="close-up: front right corner, crossfader, switches",
    TH346="close-up: lit and unlit keys, front wall",
    TH351="straight from above",
    TH356="three-quarter view from the front right",
    TH357="three-quarter view from the front left",
).items():
    P.source(k, f"static-thomann_20783{k[2:]}_800.jpg", title=f"Thomann studio photo, {what}")
P.source(
    "U23",
    "AP9433_5_X23C_UG.pdf",
    page=22,
    title="User guide AP9433 of the sister Xone:23C, p.22: dimension drawing of the shared case",
    tag="drw",
    tol=0.1,
)
S_ = "https://support.allen-heath.com/hc/"
P.source(
    "GUIDE",
    url=S_ + "en-gb/articles/39799443772689-Xone-24-User-Guide",
    title="Xone:24 user guide (web article): functions, item numbers, specifications",
    kind="page",
)
for k, n, t in (
    ("GTOP", 39938510610321, "top panel drawing"),
    ("GREAR", 39938510612241, "rear panel drawing"),
    ("GFRONT", 39938535286289, "front panel drawing"),
    ("GLEFT", 39938510614673, "left side drawing"),
    ("GLINE", 39836345998353, "top panel line drawing"),
    ("GREARN", 39939725830417, "rear connectors with item numbers"),
    ("GTOPN", 39945024000273, "top panel with item numbers"),
):
    P.source(
        k, url=f"{S_}article_attachments/{n}", title=f"Xone:24 user guide: {t} (link only, host closed from here)", kind="drawing"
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
    "WROCK",
    url="https://www.we-online.com/catalog/datasheet/471016264142.pdf",
    title="Wurth WS-RSTV rocker switch, 13 x 19 mm cut-out: data sheet",
    kind="page",
)
P.source(
    "DCJ",
    url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Connector_BarrelJack.3dshapes/BarrelJack_Horizontal.step",
    title="DC barrel jack 5.5 x 2.1 mm, sizes of the common type",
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
    "POT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK097_Single_Horizontal.kicad_mod",
    title="9 mm pot with M7 bushing: footprint sizes",
    kind="page",
)
P.source(
    "GNDP",
    url=S_ + "article_attachments/4403375000849",
    title="Allen & Heath spare earth screw DIN 464 M4 x 10: photo (link only)",
    kind="photo",
)
P.source(
    "GNDA",
    url=S_ + "en-gb/articles/4403375023377-Xone-Replacement-Ground-Terminal-Screw-Nut",
    title="Allen & Heath: replacement ground terminal screw",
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
    title="3M Bumpon brochure: SJ5744 19.1 x 4.1 mm, the nearest standard foot",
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
    title="Alps slide pot RS60 series (45 mm sister RS45): slim steel body",
    kind="page",
)

T = P.drawing("work/top.json", "TOP")  # places snapped on the flat top picture
M = P.drawing("work/marks-top.json", "TOP")  # white marks of the top
R_, F_ = P.drawing("work/rear.json", "REAR"), P.drawing("work/front.json", "FRONT")
RM, FM = P.drawing("work/cc-rear-flat.json", "REAR"), P.drawing("work/cc-front-flat.json", "FRONT")

# ---- 2. body --------------------------------------------------------------------------------------------------------------
W = pub(190, "GUIDE", "specifications: 190 x 314 x 108 mm", 0.5)
D = drw(300, "U23", "depth of the pan, the same on both", 0.2)
FOOT = drw(4.2, "U23", "foot 4.20; 4.0 to 4.15 seen on the four straight photos", 0.2)
H = drw(88.2, "U23", "foot 4.20 + 84.00 from the pan bottom to the plate; 83.7 measured on the solved photos", 0.3)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:24",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=pub(2025, "GUIDE", "news page of August 2025"),
    status="current",
    naming='Show as "in the style of a 2-channel DJ mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.6, "TOP", "corner of the top plate seen from above", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(314, "GUIDE", "with the earth post and the headphone nut"),
        height_mm=pub(108, "GUIDE", "with knobs and feet"),
        weight_kg=pub(2.7, "GUIDE"),
    ),
    measured=dict(
        pan_height_mm=drw(82, "U23", "pan alone", 0.2),
        plate_top_above_pan_bottom_mm=photo(83.7, "FRONT+REAR+LEFT+RIGHT", "bundle of four photos", 0.1),
        overall_height_mm=photo(106.7, "LEFT+RIGHT+FRONT", "highest knob above the desk", 0.3),
    ),
    feet=dict(count=4, dia_mm=20, centres_mm=[[29.9, 29.9], [160.2, 29.9], [29.9, 270.0], [160.2, 270.0]]),
    engine=dict(
        body_color="#1a1a1c",
        face_color="#1b1b1d",
        top_color="#212123",
        legend_color="#f2f2f0",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm (est)",
        finish="black powder coat, very fine grain, satin",
        color="#212123",
        src="TOP",
    ),
    dict(
        part="pan",
        material="folded steel sheet 1.2 mm (est)",
        finish="black powder coat with a leather-like fine texture, satin",
        color="#1a1a1c",
        src="LEFT",
    ),
]
P.specs = dict(
    power="external supply, DC 12 V 1.25 A, centre plus",
    weight_kg=2.7,
    channels="2 stereo + 1 mic/aux",
    crossfader="Innofader, 45 mm",
    meter="2 x 12 LEDs",
    unpacked="190 x 314 x 108 mm",
)
P.io = [
    dict(panel="rear", what="DC 12 V input, 5.5 x 2.1 mm", count=1),
    dict(panel="rear", what="MASTER out, XLR male", count=2),
    dict(panel="rear", what="channel 1 and 2 LINE and PHONO in, RCA pairs", count=4),
    dict(panel="rear", what="MASTER INSERT send and return, RCA pairs", count=2),
    dict(panel="rear", what="BOOTH, RECORD out, RCA pairs", count=2),
    dict(panel="rear", what="AUX in, RCA pair", count=1),
    dict(panel="rear", what="MIC in, XLR / 6.35 mm combo", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("height with knobs", 106.7, 108, "GUIDE", 1.5)
P.check("depth with earth post and headphone nut (300 + 9.6 + 4.6)", 314.2, 314, "GUIDE", 0.5)
P.check("plate top above the pan bottom: four solved photos against the drawing", 83.7, 84.0, "U23", 0.6)
P.check("crossfader screws apart (Innofader)", T["sx2"].x - T["sx1"].x, 65, "INNO", 1)
P.check("RCA pitch on the rear", (R_["rca_ch2_line_l"].x - R_["rca_ch2_phono_l"].x), 14.0, "PJRAS", 0.6)

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
WHITE, INK = "#f2f2f0", "#101012"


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
    return [
        [
            round(
                ((point + valley) / 4 + (point - valley) / 4 * math.cos(6 * 2 * math.pi * i / n)) * math.cos(2 * math.pi * i / n),
                3,
            ),
            round(
                ((point + valley) / 4 + (point - valley) / 4 * math.cos(6 * 2 * math.pi * i / n)) * math.sin(2 * math.pi * i / n),
                3,
            ),
        ]
        for i in range(n)
    ]


def turn(q, deg):
    a = math.radians(deg)
    return [q[0] * math.cos(a) - q[1] * math.sin(a), q[0] * math.sin(a) + q[1] * math.cos(a)]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]

# ---- 4. case ---------------------------------------------------------------------------------------------------------------
SINK = est(1.0, "to be proved: step of the pressed fields", 0.4)
PAN = drw(82, "U23", "height of the pan", 0.2)
WALL = photo(1.2, "LEFT+RIGHT", "edge of the front and rear wall seen from the side", 0.2)
r = 9.0
side_field = (
    arc(-135.8 + r, 13.9 + r, r, 270, 180)
    + arc(-135.8 + r, 67.6 - r, r, 180, 90)
    + arc(135.8 - r, 67.6 - r, r, 90, 0)
    + arc(135.8 - r, 13.9 + r, r, 0, -90)
)
s_low = [[63.9, 13.9]] + [
    [round(63.9 - r * math.sin(math.radians(a)), 3), round(13.9 + r - r * math.cos(math.radians(a)), 3)] for a in range(8, 46, 9)
]
s_low += [
    [round(46.6 + r * math.sin(math.radians(a)), 3), round(23.8 - r + r * math.cos(math.radians(a)), 3)]
    for a in range(44, -1, -9)
] + [[46.6, 23.8]]
side_field += s_low + [[-x, z] for x, z in s_low[::-1]]
rf = 8.9
c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
front_field = (
    arc(-80.96 + rf, 13.9 + rf, rf, 270, 180) + arc(-80.96 + rf, 67.6 - rf, rf, 180, 90) + arc(80.96 - rf, 67.6 - rf, rf, 90, 0)
)
zc = 27.5 + (80.96 - rf - 55) * math.tan(math.radians(30)) + rf / c30  # centre of the arc that ends the 30 degree slope
xb = 55 - (27.5 - (13.9 + rf) + rf / c30) / math.tan(math.radians(30))  # centre of the arc that starts it
front_field += arc(80.96 - rf, zc, rf, 0, -60) + arc(xb, 13.9 + rf, rf, -60, -90)
wide = lambda pts, k: [
    [round(x * (1 + k / 81 if abs(x) < 82 else 1 + k / 136), 3), round(40.75 + (z - 40.75) * (1 + k / 26.85), 3)] for x, z in pts
]
hole = lambda dia, x, z, face: dict(
    cyl=[dia, 8], at=[x - 95, -146 if face == "rear" else 146, z - 4.2], axis=[0, -1 if face == "rear" else 1, 0], cut=True
)
CASE = [
    dict(inset=[[1.8, 0], [0.9, 0.25], [0.25, 0.9], [0, 1.8], [0, 82]], w=190, d=300, r=0.4),
    dict(box=[187.6, 297.6, 81], at=[0, 0, 1.2], cut=True),
]
CASE += [
    dict(pts=wide(front_field, 1.35), d=6, at=[0, 150, 0], cut=True),
    dict(pts=wide(side_field, 1.4), d=6, at=[-95, 0, 0], turn=90, cut=True),
    dict(pts=wide(side_field, 1.4), d=6, at=[95, 0, 0], turn=90, cut=True),
]
CASE += [
    dict(pts=front_field, d=1.2, at=[0, 150 - float(SINK) - 0.6, 0]),
    dict(pts=side_field, d=1.2, at=[-95 + float(SINK) + 0.6, 0, 0], turn=90),
    dict(pts=side_field, d=1.2, at=[95 - float(SINK) - 0.6, 0, 0], turn=90),
]
P.part(
    "case_pan",
    "Folded steel pan: bottom, front, rear and both sides in one piece",
    "chassis",
    dict(w=W, d=D, h=PAN),
    dims=dict(
        wall_t=WALL,
        corner_seam_w=photo(0.8, "LEFT+RIGHT", "dark gap between the end walls and the side walls", 0.15),
        bottom_bend_r=photo(1.8, "FRONT+REAR", "bright line of the bend", 0.5),
        field_step=SINK,
        field_inset_sides=photo(14.0, "FRONT", "case edge to the sharp inner edge of the sunk field: x 14.04 to 175.96", 0.15),
        field_z0=photo(18.1, "FRONT+LEFT+RIGHT", "lower inner edge above the desk", 0.1),
        field_z1=photo(71.8, "FRONT+LEFT+RIGHT", "upper inner edge above the desk", 0.1),
        field_y0=photo(14.2, "LEFT+RIGHT", "rear inner edge on the sides", 0.2),
        field_y1=photo(285.8, "LEFT+RIGHT", "front inner edge on the sides", 0.2),
        field_corner_r=photo(9.0, "LEFT+RIGHT+FRONT", "arcs fitted to the traced inner edge: 8.2 to 9.2", 0.4),
        step_w=photo(1.35, "FRONT+LEFT+RIGHT", "from the soft outer bend to the sharp inner edge", 0.15),
        side_lift_z=photo(28.0, "LEFT+RIGHT", "raised middle part of the lower edge", 0.1),
        side_lift_y0=photo(103.4, "LEFT+RIGHT", "start of the raised part", 0.5),
        side_lift_y1=photo(196.6, "LEFT+RIGHT", "end of the raised part", 0.5),
        front_slope_deg=photo(30, "FRONT", "29.8 fitted on 14 points, rms 0.04 mm", 0.3),
        front_slope_z_at_x150=photo(31.7, "FRONT", "line above the headphone sockets", 0.1),
        relief_w=photo(2.0, "FRONT+REAR+LEFT+RIGHT", "small notch in the top edge", 0.15),
        relief_h=photo(3.0, "FRONT+REAR+LEFT+RIGHT", "small notch in the top edge", 0.2),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="bottom of the pan, 4.2 mm above the desk; x and y from the middle",
        c="photo",
        src="FRONT+REAR+LEFT+RIGHT",
        tol=0.2,
    ),
    material="folded steel sheet, 1.2 mm",
    colour="#1a1a1c",
    finish="black powder coat with a fine leather-like texture, satin",
    detail=[
        "The front and both sides carry a flat field that is pressed INWARD (sunk): the outer bend is soft, the inner edge sharp; from above you see the lower step and not the upper one.",
        "Side field: rounded rectangle with 9 mm corners; in the middle its lower edge climbs 9.9 mm over two 45 degree slopes with 9 mm arcs.",
        "Front field: the lower right corner is cut off by a 30 degree slope that leaves room for the headphone sockets.",
        "The front and rear walls run over the full width; behind their 1.2 mm edge an open seam 0.8 mm wide separates them from the side walls.",
        "The top edge is folded inward between two small notches on each wall; the short end pieces stay 0.5 mm lower, so a gap opens under the corners of the plate.",
    ],
    refs=[
        ("U23", "case 190 x 300 x 82 with feet and plate"),
        ("LEFT", "side field, seams, notches"),
        ("RIGHT", "the same, other side"),
        ("FRONT", "front field and 30 degree slope"),
        ("TH341", "sunk field from above: the lower step shows"),
        ("TH331", "bottom with its own pressed field"),
        ("GLEFT", "side drawing"),
    ],
    build=[
        "Fold the pan from 1.2 mm sheet: 190 x 300 x 82, outer bend radius 1.8 at the bottom.",
        "Leave the 0.8 mm corner seams open, front and rear wall outside.",
        "Press the four fields inward with a 1.35 mm wide sloping step.",
        "Fold the top edge inward and cut the eight 2 x 3 mm notches.",
        "Cut the socket holes of the rear and front wall (assembly.json gives the centres).",
    ],
    unknown=["sheet thickness of the bottom", "inner flanges and standoffs"],
)
COVER_W, COVER_D = photo(189.0, "TOP", "plate, 0.5 inside the pan on both sides", 0.2), photo(
    299.2, "TOP", "plate, 0.4 inside the pan front and rear", 0.2
)
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=COVER_W, d=COVER_D, h=drw(2.0, "U23", "84.00 less the 82 mm pan", 0.2)),
    look=dict(type="plate"),
    dims=dict(
        edge_r=photo(0.4, "FRONT+LEFT", "light line on the edge", 0.2),
        gap_under=photo(0.4, "FRONT+LEFT", "dark line between plate and pan", 0.15),
    ),
    material="steel sheet, 2 mm",
    colour="#212123",
    finish="black powder coat, very fine grain, satin; white screen print",
    detail=[
        "One flat plate, held by eight countersunk screws.",
        "On the photographed unit it sits 0.36 mm to the right of the pan at the front: assembly play.",
    ],
    refs=[
        ("TOP", "outline, openings and print"),
        ("U23", "plate 84.00 above the pan bottom"),
        ("TH351", "the sold unit from above"),
        ("GLINE", "line drawing"),
    ],
    build=[
        "Flat plate 189 x 299.2 x 2 with 1.6 mm corner radius.",
        "Cut every opening from assembly.json, countersink the screw holes.",
        "Screen print in warm white.",
    ],
    unknown=["material"],
)
P.part(
    "foot",
    "Rubber foot with a glossy fixing in the middle",
    "foot",
    dict(dia=photo(19.9, "FRONT+LEFT+TH331", "19.7 to 20.0", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(centre_fixing_dia=photo(7.0, "TH331", "glossy black disc in the middle", 0.8)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0.5], [3.2, 0.5], [3.5, 0.2], [7.6, 0], [8.8, 0.35], [9.5, 1.2], [9.85, 2.4], [9.95, 4.2]],
        base="desk",
        c="photo",
        src="FRONT+TH331",
        tol=0.3,
    ),
    material="rubber",
    colour="#0f0f10",
    finish="matt, glossy fixing",
    detail=["Three concentric steps on the underside, a glossy black push-in fixing in the middle."],
    refs=[
        ("U23", "4.20 high, 130 apart"),
        ("TH331", "the four feet from below"),
        ("FRONT", "side view"),
        ("BUMPON", "nearest standard foot"),
    ],
    build=["Turn the outline.", "Add two shallow rings on the underside."],
    unknown=["exact step heights"],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
P.part(
    "plate_screw",
    "Countersunk Torx screw M3 of the top plate",
    "screw",
    dict(dia=T["s1"].w, h=pub(1.65, "ISO81", "head height M3", 0.1)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(
            6.5,
            "TOP",
            "hole as cut in the build: 0.16 under the countersink edge, so the right crossfader hole stays clear of the slot end",
            0.2,
        ),
        countersink_dia=photo(6.66, "TOP", "edge of the countersink", 0.1),
        torx_point_to_point=pub(2.8, "ISO81", "T10", 0.1),
        sunk_below_plate=photo(0.6, "TOP", "from the 5.38 head in its 6.66 countersink", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.69, 1.3], [2.69, 1.65], [0, 1.65]],
        solids=[
            dict(rz=[[1.5, 0], [2.69, 1.3], [2.69, 1.65], [0, 1.65]]),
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
    finish="black on the maker's photos; bright zinc on the sold unit at Thomann",
    detail=["Use black (maker) or bright silver (shop unit): both exist."],
    refs=[
        ("TOP", "ten heads from above"),
        ("TH336", "bright heads close up"),
        ("TH341", "bright head close up"),
        ("ISO81", "head sizes"),
    ],
    build=["Turn the head, cut the six-lobed socket 0.8 deep."],
)
P.part(
    "fader_screw",
    "Countersunk Torx screw M2 of the channel faders",
    "screw",
    dict(dia=T["sf1a"].w, h=est(1.2, "head height of an M2 countersunk screw", 0.2)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=est(
            3.9,
            "hole as cut in the build: just wider than the head; the countersink edge itself (countersink_dia) reaches the end of the fader slot",
            0.4,
        ),
        countersink_dia=photo(4.84, "TOP", "edge of the countersink", 0.1),
        torx_point_to_point=est(1.75, "T6 fits an M2 head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.0, 0], [1.8, 0.95], [1.8, 1.2], [0, 1.2]],
        solids=[dict(rz=[[1.0, 0], [1.8, 0.95], [1.8, 1.2], [0, 1.2]]), dict(xy=star(1.75, 1.25), h=2, at=[0, 0, 0.6], cut=True)],
        base="lowest point of the head",
        c="photo",
        src="TOP",
        tol=0.1,
    ),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("TOP", "four heads from above"), ("TH341", "close up"), ("TH351", "black on the sold unit too")],
    build=["Turn the head, cut the socket."],
)
PANH = [[2.75, 0], [2.75, 1.45], [2.0, 1.95], [1.0, 2.25], [0, 2.35]]
P.part(
    "socket_screw",
    "Pan head Torx screw of the rear sockets",
    "screw",
    dict(dia=photo(5.5, "REAR", "5.3 to 5.5 on eleven heads", 0.2), h=pub(2.35, "ISO83", "M3 head 2.26 to 2.4", 0.1)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.1)),
    profile=dict(
        kind="revolve",
        rz=PANH,
        solids=[dict(rz=PANH), dict(xy=star(2.8, 2.0), h=3, at=[0, 0, 1.25], cut=True)],
        base="rear wall",
        c="pub",
        src="ISO83",
        tol=0.2,
    ),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#1c1c1e",
    finish="black",
    refs=[("REAR", "eleven heads"), ("TH303", "the same on the sold unit"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)
P.part(
    "hook_screw",
    "Pan head Torx screw of the cable clip",
    "screw",
    dict(dia=R_["hook_screw"].w, h=est(2.9, "M4 pan head 2.92 to 3.1", 0.2)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(3.95, "ISO83", "T20", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[3.63, 0], [3.63, 1.8], [2.7, 2.45], [1.4, 2.8], [0, 2.9]],
        solids=[
            dict(rz=[[3.63, 0], [3.63, 1.8], [2.7, 2.45], [1.4, 2.8], [0, 2.9]]),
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
    finish="black on the maker's photo, bright on the sold unit",
    refs=[("REAR", "head"), ("TH303", "bright head"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------
KS = [
    [6.0, 0],
    [6.25, 0.3],
    [6.2, 0.7],
    [5.95, 1.3],
    [5.6, 1.9],
    [5.38, 2.5],
    [5.29, 3.1],
    [5.27, 4],
    [5.2, 6],
    [5.13, 8],
    [5.08, 10],
    [5.02, 12],
    [4.97, 13.5],
    [4.95, 14.2],
    [4.9, 14.8],
    [4.7, 15.4],
    [4.0, 16.0],
    [3.1, 16.3],
    [0, 16.5],
]
KL = [
    [7.95, 0],
    [7.9, 0.5],
    [7.75, 0.9],
    [7.71, 1.5],
    [7.66, 2.1],
    [7.6, 2.8],
    [7.28, 3.4],
    [6.57, 4.1],
    [6.11, 4.7],
    [6.0, 5.3],
    [5.97, 6.0],
    [5.81, 8.5],
    [5.64, 11.1],
    [5.52, 12.4],
    [5.38, 13.0],
    [4.92, 13.7],
    [2.57, 14.3],
    [0, 14.5],
]
FLUTES = (60, 120, 180, 240, 300)


def knob_solids(rz, z0, r_mid, top, r_top, flutes=FLUTES, w=1.6):
    """the turned body, its flutes and the white pointer; z counted from the plate"""
    S = [dict(rz=[[q, h + z0] for q, h in rz])]
    for a in flutes:
        x, y = turn([0, -r_mid - 0.35], a)
        S += [dict(cyl=[w, top], at=[round(x, 3), round(y, 3), z0 + 4.6 if r_mid < 5.5 else z0 + 6.2], cut=True)]
    return S + [
        dict(box=[1.2, r_top + 0.2, 0.25], at=[0, -(r_top + 0.2) / 2 - 0.3, z0 + top - 0.45], r=0.5, colour=WHITE),
        dict(
            box=[1.2, 0.5, top - 3.6 if r_mid < 5.5 else top - 6.2],
            at=[0, -r_mid + 0.12, z0 + (3.2 if r_mid < 5.5 else 5.6)],
            colour=WHITE,
        ),
    ]


def knob(id, name, rz, z0, dia, top, r_mid, r_top, refs, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(dia=dia, h=top + z0, top_dia=photo(2 * r_top, "LEFT+RIGHT+FRONT+REAR", "flat of the top", 0.3)),
        look=dict(
            type="knob", style="knob_pointer fluted soft-touch", body_color="#151516", cap_color="#1b1b1c", pointer_color=WHITE
        ),
        dims=dict(
            underside_above_plate=z0,
            body_dia=photo(2 * r_mid, "LEFT+RIGHT+FRONT+REAR", "grip, middle", 0.2),
            pointer_w=photo(1.2, "TOP", "white line", 0.15),
            pointer_len=photo(5.2, "TOP", "from near the centre to the rim", 0.3),
            flute_w=est(1.6, "seen on the close-ups", 0.4),
        ),
        profile=dict(
            kind="revolve",
            rz=[[q, round(h + float(z0), 2)] for q, h in rz],
            solids=knob_solids(rz, float(z0), r_mid, float(top), r_top),
            base="top plate; the skirt hangs above it",
            c="photo",
            src="LEFT+RIGHT+FRONT+REAR",
            tol=0.2,
        ),
        material="plastic with a soft-touch skin",
        colour="#151516",
        finish="matt soft-touch black, slightly domed top, white pointer let in",
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "end marks at 150 degrees each side", 3)),
        refs=refs,
        **kw,
    )


SKS = photo(2.0, "LEFT+RIGHT", "gap under the skirt", 0.2)
SKL = photo(0.5, "LEFT+RIGHT", "lowest seated knobs: RES, FREQ", 0.3)
knob(
    "knob_small",
    "Tall knob: gains, aux EQ, MASTER, BOOTH, CUE/MST, LEVEL",
    KS,
    SKS,
    T["k_booth"].w,
    photo(16.5, "LEFT+RIGHT+FRONT+REAR", "top 18.38 to 18.58 above the plate on nine knobs", 0.1),
    5.13,
    4.5,
    [
        ("LEFT", "side outline of GAIN, HF, LF"),
        ("RIGHT", "side outline of MASTER, BOOTH, CUE/MST, LEVEL"),
        ("TH336", "flutes, skirt and pointer close up"),
        ("TOP", "nine from above"),
    ],
    detail=[
        "Flared skirt 12.6 wide, grip narrows from 10.5 to 9.9.",
        "Long round-ended flutes run from the top rim down to the skirt.",
        "The white pointer is let in: over the top and down the side to the skirt.",
    ],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the white pointer flush: over the top, round the rim, down the side."],
    unknown=["shaft bore"],
)
knob(
    "knob_large",
    "Wide knob: channel EQ, RES, FREQ",
    KL,
    SKL,
    T["k_freq"].w,
    photo(14.5, "LEFT+RIGHT", "own height; top 14.8 to 15.3 above the plate when pushed home", 0.15),
    5.8,
    4.9,
    [
        ("LEFT", "side outline of the channel knobs"),
        ("RIGHT", "side outline"),
        ("TH336", "flutes, wide collar and pointer close up"),
        ("TOP", "eight from above"),
        ("HEAD", "FREQ knob in blue light"),
    ],
    detail=[
        "Wide collar 15.9 with a soft shoulder, grip 12 narrowing to 11.",
        "Same flutes and pointer as the tall knob, only shorter.",
        "On the maker's unit the three knobs of channel 2 sit 1.5 to 2 mm higher: not pushed home.",
    ],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the white pointer."],
    unknown=["shaft bore"],
)
P.part(
    "pot_nut",
    "Round nut of the potentiometer under the knob",
    "ring",
    dict(
        dia=photo(11.2, "LEFT+RIGHT", "dark ring under the skirt, 10.6 to 11.6", 0.6),
        h=photo(1.8, "LEFT+RIGHT", "from the plate to the skirt", 0.3),
    ),
    look=dict(type="ring"),
    dims=dict(opening_dia=est(7.2, "clearance for an M7 bushing", 0.3), bore=pub(7.0, "POT", "M7 bushing", 0.1)),
    profile=dict(kind="revolve", rz=ring(3.5, 5.6, 0, 1.8), base="top plate", c="photo", src="LEFT", tol=0.4),
    standard="pot_9mm_m7",
    material="nickel-plated steel",
    colour="#8c8e90",
    finish="bright, mostly in the shadow of the skirt",
    refs=[
        ("LEFT", "seen under the knobs"),
        ("RIGHT", "seen under the knobs"),
        ("TH302", "bright spots under the skirts"),
        ("POT", "bushing size"),
    ],
    build=["Flat ring on the plate."],
    unknown=["nut or washer: only its edge is seen"],
)

# ---- 7. keys ---------------------------------------------------------------------------------------------------------------
KEYH = photo(1.45, "LEFT+RIGHT", "keys stand 1.4 to 1.5 above the plate", 0.15)


def key(id, name, light, glow, words, **kw):
    K = [[0.35, -2.5], [0.05, 0.0], [0, 0.35], [0.2, 1.0], [0.42, 1.3], [0.75, 1.45]]
    P.part(
        id,
        name,
        "button",
        dict(w=T["b_on"].w, d=T["b_on"].h, h=KEYH, corner_r=photo(1.0, "TOP", "outer corner", 0.2)),
        look=dict(type="button", style="framed key_word", light=light, off_color="#c9c6d2"),
        dims=dict(
            opening_w=est(16.9, "a dark line all round the key", 0.3),
            opening_d=est(9.9, "a dark line all round the key", 0.3),
            field_w=photo(14.46, "TOP", "dark field", 0.1),
            field_d=photo(7.39, "TOP", "dark field", 0.1),
            frame_w=photo(0.92, "TOP", "light frame seen from above", 0.1),
            word_h=photo(2.3, "TOP", "letters", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=K, w=16.28, d=9.29, r=1.0, colour=light, glow=glow),
                dict(box=[14.46, 7.39, 0.06], at=[0, 0, 1.42], r=0.3, colour="#0b0b0c"),
            ],
            base="top plate",
            c="photo",
            src="TOP+LEFT+RIGHT",
            tol=0.15,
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
    1.2,
    ("ON", "IN"),
    refs=[("TOP", "both lit"), ("TH346", "ON lit, from the side"), ("TH351", "IN off")],
    detail=[OFF_],
    build=[
        "Rounded box with sloping sides and a soft top edge.",
        "Dark field 14.46 x 7.39 on top, word cut out of it.",
        "Emissive frame, sides and word.",
    ],
)
key(
    "key_blue",
    "Lit key, blue: FILTER",
    "#4aa3ff",
    1.2,
    ("FILTER",),
    refs=[("TOP", "three lit"), ("TH346", "two lit, from the side"), ("LANGLE", "blue keys from the front left")],
    detail=[OFF_],
    same_as="key_green",
    build=["Same key as key_green, blue light, word FILTER."],
)
key(
    "key_red",
    "Lit key, red: CUE",
    "#ff3b46",
    1.2,
    ("CUE",),
    refs=[("TOP", "three lit"), ("TH346", "one off, from the side"), ("TH341", "lit in the background")],
    detail=[OFF_],
    same_as="key_green",
    build=["Same key as key_green, red light, word CUE."],
)
key(
    "key_orange",
    "Lit key, orange: HPF and LPF",
    "#ff9a3c",
    1.2,
    ("HPF", "LPF"),
    refs=[("TOP", "HPF lit, LPF off"), ("TH336", "HPF lit and LPF off, from the side"), ("HEAD", "both keys in blue light")],
    detail=[OFF_, "Under the word a small filter curve in the same light."],
    same_as="key_green",
    build=["Same key as key_green, orange light, word and curve."],
)

# ---- 8. switches, meter, LEDs -----------------------------------------------------------------------------------------------
SLH = photo(2.5, "LEFT+RIGHT", "levers stand 2.25 to 2.7 above the plate", 0.25)


def slide(id, name, off, refs, **kw):
    lever = [[-3.3, -3], [3.3, -3], [3.3, 1.2], [3.0, 1.9], [2.05, 2.5], [-2.05, 2.5], [-3.0, 1.9], [-3.3, 1.2]]
    P.part(
        id,
        name,
        "switch",
        dict(w=photo(13.4, "TOP", "opening", 0.2), d=photo(8.6, "TOP", "opening", 0.2), h=SLH),
        look=dict(type="switch", style="slide", lever_color="#1b1b1c", line_color=WHITE),
        dims=dict(
            opening_w=photo(13.4, "TOP", "opening", 0.2),
            opening_d=photo(8.6, "TOP", "opening", 0.2),
            opening_corner_r=photo(1.6, "TOP", "rounded corners", 0.3),
            lever_w=photo(6.6, "TOP", "along the travel", 0.2),
            lever_d=photo(6.7, "TOP", "across the travel", 0.2),
            lever_off_centre=photo(2.4, "TOP", "mean of six levers", 0.3),
            line_w=photo(1.1, "TOP", "white line", 0.1),
            line_len=photo(5.7, "TOP", "white line", 0.2),
            floor_below_plate=est(3.0, "the dark floor behind the lever", 1.0),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(box=[13.4, 8.6, 0.5], at=[0, 0, -3.5], r=1.6, colour="#2c2c2e"),
                dict(pts=lever, d=6.7, at=[off, 0, 0], round=0.35, colour="#1b1b1c"),
                dict(box=[0.35, 6.2, 0.5], at=[off - 1.45, 0, 2.35], colour="#0a0a0b"),
                dict(box=[0.35, 6.2, 0.5], at=[off + 1.45, 0, 2.35], colour="#0a0a0b"),
                dict(box=[1.1, 5.7, 0.5], at=[off, 0, 2.06], colour=WHITE),
            ],
            base="top plate",
            c="photo",
            src="TOP+LEFT+RIGHT",
            tol=0.2,
        ),
        material="plastic lever, dark grey carrier behind the opening",
        colour="#1b1b1c",
        finish="satin black, white line",
        refs=refs,
        **kw,
    )


slide(
    "slide_switch",
    "Slide switch, two places: MIC/AUX, PH/LN, SPLIT CUE, X FADER ON/OFF",
    2.4,
    [("TOP", "five from above"), ("TH336", "three close up"), ("TH341", "two close up"), ("CKOS", "same class of switch")],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.8, "TOP", "between the two seen places", 0.5), positions=2),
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
    2.4,
    [("TOP", "from above"), ("TH341", "close up"), ("GTOPN", "item 27")],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.8, "TOP", "as the two-place switch", 0.8), positions=3),
    same_as="slide_switch",
    build=["Same switch as slide_switch with a third place in the middle."],
)
MW, MD = T["mw1"].w, T["mw1"].h
P.part(
    "meter_window",
    "Meter strip: smoked window with 12 LEDs",
    "display",
    dict(w=MW, d=MD, h=est(0.1, "flush with the plate", 0.2)),
    look=dict(type="led_meter", style="flush strip"),
    dims=dict(
        opening_w=photo(9.45, "TOP", "dark gap line round the strip", 0.15),
        opening_d=photo(50.65, "TOP", "dark gap line round the strip", 0.2),
        opening_corner_r=photo(2.2, "TOP", "rounded ends", 0.2),
        corner_r=photo(1.8, "TOP", "strip", 0.2),
        led_w=photo(4.9, "TOP", "lit bar", 0.2),
        led_d=photo(2.0, "TOP", "lit bar", 0.15),
        led_pitch=photo(3.99, "TOP", "12 bars", 0.02),
        leds_below_window_top=est(0.1, "they glow at the surface", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[8.56, 49.5, 2.0], at=[0, 0, -1.9], r=1.8, bevel=0.15, colour="#26262a")],
        base="top plate",
        c="photo",
        src="TOP",
        tol=0.1,
    ),
    light=dict(colour="#58c43c", count=12, where="from the rear: 1 red, 4 blue, 7 green"),
    material="smoked translucent plastic",
    colour="#26262a",
    finish="satin, nearly the colour of the plate",
    refs=[("TOP", "both strips lit"), ("TH336", "close up, lit and unlit bars"), ("TH304", "from the rear edge")],
    build=[
        "Rounded strip flush in its opening, 0.45 mm gap line all round.",
        "Twelve emissive bars 4.9 x 2.0, pitch 3.99.",
        "Unlit bars are pale grey-green.",
    ],
    unknown=["which way the strip is held"],
)
P.part(
    "sig_led",
    "Signal LED",
    "led",
    dict(dia=T["l_aux"].w, h=est(0.0, "flush or just below the plate", 0.3)),
    look=dict(type="led", light="#6fb8ff"),
    dims=dict(opening_dia=photo(2.2, "TOP", "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.08, -1.5], [1.08, -0.5], [0.8, -0.2], [0, -0.1]], colour="#6fb8ff", glow=1.0)],
        base="top plate",
        c="photo",
        src="TOP",
        tol=0.2,
    ),
    light=dict(colour="#6fb8ff", where="green, blue and red: three-colour LED"),
    material="clear epoxy",
    colour="#3a3f44",
    finish="clear; dark hole when off",
    refs=[
        ("TOP", "three lit blue"),
        ("TH346", "aux LED off, a dark hole with a clear dome"),
        ("GUIDE", "items 15 and 24: green, blue, red"),
    ],
    build=["2.2 mm hole with a clear dome just below the surface."],
)

# ---- 9. faders -------------------------------------------------------------------------------------------------------------
CAPN = [
    [-4.83, 0],
    [4.83, 0],
    [4.75, 0.6],
    [4.2, 4.5],
    [3.65, 8.0],
    [3.27, 11.2],
    [3.2, 12.6],
    [2.95, 13.5],
    [2.2, 14.3],
    [0.8, 14.7],
    [-0.8, 14.7],
    [-2.2, 14.3],
    [-2.95, 13.5],
    [-3.2, 12.6],
    [-3.27, 11.2],
    [-3.65, 8.0],
    [-4.2, 4.5],
    [-4.75, 0.6],
]
CAPW = [
    [-9.8, 0],
    [9.8, 0],
    [9.75, 1.5],
    [9.55, 9.0],
    [9.45, 13.2],
    [9.25, 14.1],
    [8.7, 14.6],
    [7.8, 14.65],
    [4.0, 14.35],
    [0, 14.25],
    [-4.0, 14.35],
    [-7.8, 14.65],
    [-8.7, 14.6],
    [-9.25, 14.1],
    [-9.45, 13.2],
    [-9.55, 9.0],
    [-9.75, 1.5],
]
GAPC = photo(2.9, "LEFT+RIGHT", "underside of the channel caps above the plate", 0.2)
up = lambda pts: [[a, round(b + float(GAPC), 2)] for a, b in pts]
P.part(
    "fader_cap",
    "Fader cap, the same on both channels and on the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(19.6, "TOP+LEFT", "base length", 0.15),
            d=photo(9.7, "TOP+FRONT", "base width", 0.15),
            h=photo(17.6, "LEFT+RIGHT", "top corners above the plate on the channels", 0.2),
            color="#111112",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=GAPC,
        own_height=photo(14.7, "LEFT+RIGHT+FRONT", "cap alone", 0.2),
        top_w=photo(18.9, "FRONT", "near the top", 0.2),
        top_d=photo(6.5, "FRONT", "near the top", 0.2),
        dish=photo(0.4, "LEFT+RIGHT", "the top sags in the middle", 0.15),
        line_w=photo(1.2, "TOP", "white line", 0.1),
        line_h=est(0.1, "let in, just proud", 0.1),
    ),
    profile=dict(
        kind="two outlines",
        wide=up(CAPW),
        narrow=up(CAPN),
        base="top plate; the cap hangs 2.9 above it on the channels, 2.0 on the crossfader",
        c="photo",
        src="LEFT+RIGHT+FRONT",
        tol=0.2,
    ),
    material="plastic with a soft-touch skin",
    colour="#111112",
    finish="satin black, white line over the top and down both short ends",
    motion=dict(kind="slide", travel_mm=pub(45, "GUIDE", "items 25 and 26")),
    detail=[
        "Slim cap: both long faces are hollowed, the foot flares out.",
        "The maker's sign is moulded into one long face only: front face on the channels, left face on the crossfader. Leave it blank.",
    ],
    refs=[
        ("LEFT", "crossfader cap in full width"),
        ("FRONT", "crossfader cap from its narrow side"),
        ("TOP", "all three from above"),
        ("TH341", "crossfader cap close up"),
        ("TH322", "channel caps from the front"),
    ],
    build=[
        "Loft from the 19.6 x 9.7 foot to the 18.9 x 6.5 top, faces slightly hollow.",
        "Dish the top 0.4 mm, round the corners.",
        "White line 1.2 wide let in along the top and down both ends.",
    ],
    unknown=["stem under the cap"],
)
P.part(
    "channel_fader",
    "Channel fader below the plate, seen through its slot",
    "other",
    dict(
        w=est(8.0, "slim steel slide pot of this class", 1.0),
        d=est(60, "screws 55.75 apart plus the ends", 3),
        h=est(10, "body of a slim slide pot", 2),
    ),
    look=dict(type="fader"),
    dims=dict(
        screw_spacing=T["sf1b"].y - T["sf1a"].y,
        travel=pub(45, "GUIDE", "item 25"),
        track_w=photo(1.7, "TOP", "bright steel strip in the slot", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8, 60, 7], at=[0, 0, -10.5], colour="#b9babd", metal=True),
            dict(box=[1.7, 48, 0.4], at=[0, 0, -3.5], colour="#d5d6d8", metal=True),
            dict(box=[2.0, 5.0, 6.5], at=[0, -4.6, -3.3], colour="#1a1a1b"),
        ],
        base="top plate",
        c="est",
        src="TOP",
        tol=1.5,
    ),
    standard="fader_alps_rs6011_60",
    material="steel cover",
    colour="#b9babd",
    finish="bright steel, a strip of it shines through the slot",
    refs=[("TOP", "two slots with the bright track"), ("TH351", "the sold unit"), ("RS60", "same class of slide pot")],
    build=["Bright steel strip 3 mm below the slot.", "Black stem under the cap."],
    unknown=["maker and type", "size of the hidden body"],
)
INN = [
    dict(box=[77.5, 13, 41], at=[0, 0, -45], colour="#131314"),
    dict(box=[57.5, 2.6, 0.5], at=[0, 0, -3.6], colour="#070708"),
    dict(box=[19.5, 2.4, 1.0], at=[0.3, 0, -3.2], colour="#303032"),
    dict(box=[8.0, 1.6, 5.2], at=[0.5, 0, -2.6], colour="#cfd0d2", metal=True),
]
INN += [dict(box=[1.1, 2.2, 0.8], at=[x - 95.1, 0, -3.0], colour="#e6c53a") for x in (84.8, 105.6)] + [
    dict(rz=ring(0.55, 0.95, 0, 0.25), at=[x - 95.1, -0.5, -2.3], colour="#c8743c", metal=True) for x in (87.3, 103.1)
]
INN += [dict(rz=ring(0.45, 0.8, 0, 0.2), at=[x - 95.1, 0, -3.1], colour="#c9a14a", metal=True) for x in (68.4, 121.7)] + [
    dict(box=[0.7, 2.2, 0.9], at=[x - 95.1, 0, -3.0], colour="#d8d8d6") for x in (66.5, 90.4, 100.6, 123.7)
]
P.part(
    "innofader",
    "Crossfader below the plate (Innofader), seen through its slot",
    "other",
    dict(w=pub(77.5, "INNO", "body length"), d=pub(13, "INNO", "body thickness"), h=pub(45, "INNO", "body depth")),
    look=dict(type="fader"),
    dims=dict(screw_spacing=pub(65, "INNO", "M3"), stem_w=pub(8, "INNO", "stem")),
    profile=dict(kind="solids", solids=INN, base="top plate", c="pub", src="INNO", tol=1.0),
    standard="crossfader_innofader",
    material="black plastic and circuit board, metal stem",
    colour="#131314",
    finish="satin black; small brass, copper and yellow parts show in the slot",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "GUIDE", "item 26")),
    detail=[
        "In the slot: a dark channel, yellow buffers at x 84.8 and 105.6, copper rings at 87.3 and 103.1, brass eyelets at 68.4 and 121.7, pale posts at both ends and beside the cap."
    ],
    refs=[("TOP", "the slot from above"), ("INNO", "body, screws and stem"), ("TH341", "slot at an angle")],
    build=["Black body 77.5 x 13 x 45 under the plate.", "Set the small coloured parts at the listed places."],
    unknown=["heights inside the slot"],
)

# ---- 10. rear and front pieces ----------------------------------------------------------------------------------------------
RCAZ = photo(6.5, "LEFT", "gold barrels in front of the rear wall", 0.3)
P.part(
    "rca_socket",
    "RCA socket, gold-plated",
    "socket",
    dict(dia=tp(10.5, "PJRAS", "collar; 10.7 seen with its dark gap", 0.2), protrude=RCAZ),
    look=dict(type="socket", style="rca_gold"),
    dims=dict(
        barrel_dia=photo(8.3, "REAR+LEFT", "gold sleeve", 0.15),
        rim_inner_dia=photo(5.9, "REAR", "front ring inside", 0.2),
        pin_hole_dia=photo(3.6, "REAR", "dark hole", 0.3),
        pitch=tp(14.0, "PJRAS", "both ways; the same measured", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(4.1, 5.25, -1.5, 0.05), colour="#121213"),
            dict(
                rz=[[2.95, 6.1], [3.3, 6.5], [3.9, 6.5], [4.15, 6.2], [4.15, -1.5], [2.95, -1.5], [2.95, 6.1]],
                colour="#d9b45a",
                metal=True,
            ),
            dict(rz=ring(1.8, 2.95, -1.5, 5.2), colour="#161617"),
            dict(cyl=[3.6, 0.3], at=[0, 0, -1.8], colour="#060606"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+LEFT",
        tol=0.2,
    ),
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    material="gold-plated sleeve, black insulator and collar",
    colour="#d9b45a sleeve, #121213 insulator",
    finish="polished gold",
    refs=[("REAR", "all eighteen"), ("TH304", "from above"), ("LEFT", "how far they stand out"), ("PJRAS", "block of four")],
    detail=[
        "The sockets come in blocks of four with one screw in the middle: insert, channel 1, channel 2 and booth/record; the aux pair is a half block."
    ],
    build=[
        "Black collar flush with the wall.",
        "Gold sleeve 8.3 wide, 6.5 out of the wall, rounded front ring.",
        "Black insulator inside with a 3.6 mm hole.",
    ],
)
P.part(
    "xlr_male",
    "XLR male output, black plastic flange type",
    "socket",
    dict(
        dia=photo(22.0, "REAR", "collar; 22.7 seen with the dark cut-out line", 0.3),
        protrude=est(1.5, "2.7 collar on a flange behind the 1.2 mm wall", 0.4),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=photo(16.3, "REAR", "inside of the collar", 0.2),
        pin_dia=pub(2.4, "NTKM", "scaled on the drawing", 0.1),
        pin_radius=photo(4.05, "REAR", "4.0 seen", 0.1),
        screw_dx=pub(19.8, "NTKX", "9.45 and 10.05 seen each side", 0.1),
        floor_depth=est(13, "usual cup depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.15, 1.5], [10.7, 1.5], [11.0, 1.2], [11.0, -14], [8.15, -14], [8.15, 1.5]], colour="#1d1d1e"),
            dict(cyl=[17, 1.0], at=[0, 0, -13], colour="#141415"),
        ]
        + [
            dict(cyl=[2.4, 11.5], at=[x, y, -12.5], bevel=0.7, colour="#d9b45a", metal=True)
            for x, y in ((-4.05, 0), (4.05, 0), (0, 4.05))
        ]
        + [dict(cyl=[1.8, 4], at=[6.3, -5.9, -1.0], cut=True)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#1d1d1e",
    finish="satin",
    refs=[("REAR", "both close up"), ("NTKM", "A series drawing"), ("TH303", "the sold unit"), ("GREARN", "item 7")],
    detail=[
        "Pin 1 right, 2 left, 3 below as seen from behind; a small key groove at the upper left and a notch at the bottom.",
        "The connector maker's name on the floor of the cup is left out.",
    ],
    build=["Ring collar, cup, three gold pins."],
    unknown=["cup depth"],
)
P.part(
    "mic_combo",
    "XLR / 6.35 mm combo socket for the microphone",
    "socket",
    dict(
        dia=photo(21.9, "REAR", "collar 21.65 snapped", 0.3),
        protrude=est(4.5, "insert 5.7 in front of the flange, wall 1.2", 0.4),
    ),
    look=dict(type="socket", style="combo"),
    dims=dict(
        collar_protrude=est(2.1, "3.3 less the 1.2 mm wall", 0.4),
        bore_dia=pub(19.5, "NTKC", "scaled on the drawing", 0.2),
        insert_dia=photo(15.0, "REAR", "15.0 seen, flat at the bottom; 15.8 on the drawing", 0.4),
        jack_hole_dia=photo(6.4, "REAR", "middle hole", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(9.75, 10.95, -12, 2.1), colour="#1c1c1d"),
            dict(rz=[[0, -10], [9.7, -10], [9.7, -9], [0, -9]], colour="#0c0c0d"),
            dict(rz=[[0, -9.5], [7.9, -9.5], [7.9, 3.9], [7.4, 4.5], [0, 4.5]], colour="#202022"),
            dict(cyl=[6.4, 20], at=[0, 0, -8], cut=True),
            dict(cyl=[2.6, 20], at=[-4.05, 0, -8], cut=True),
            dict(cyl=[2.6, 20], at=[4.05, 0, -8], cut=True),
            dict(cyl=[2.6, 20], at=[0, -4.0, -8], cut=True),
            dict(box=[16, 3, 30], at=[0, 8.2, -9], cut=True),
            dict(box=[7.0, 4.2, 9.5], at=[0.5, 9.0, -8.5], r=0.6, colour="#101011"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+NTKC",
        tol=0.4,
    ),
    standard="combo_neutrik_ncj6fa",
    material="black plastic",
    colour="#1c1c1d",
    finish="satin",
    refs=[("REAR", "straight on"), ("NTKC", "A series combo drawing"), ("TH304", "from above"), ("GREARN", "item 5")],
    detail=["Release tab at the bottom, insert with a flat lower side, three contact holes round the middle hole."],
    build=["Collar ring, insert, holes, release tab."],
    unknown=["depth of the gap round the insert"],
)
RK = [[-6.4, 2.0], [6.4, 2.0], [6.4, 2.1], [2.0, 3.1], [-2.2, 4.1], [-5.9, 5.6], [-6.4, 5.3]]
P.part(
    "power_switch",
    "Rocker power switch",
    "switch",
    dict(
        w=photo(15.0, "REAR", "15.5 with its shadow line", 0.4),
        hgt=photo(21.0, "REAR", "20.99 snapped", 0.3),
        protrude=photo(5.6, "RIGHT", "pressed-out end of the rocker, camera solved", 0.4),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(
        flange_t=photo(2.0, "RIGHT", "flange, camera solved", 0.3),
        rocker_w=photo(10.0, "REAR", "8.8 at the ends, 10.4 in the middle", 0.3),
        rocker_h=photo(15.3, "REAR", "z 48.6 to 63.9", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.6, 2.0]], w=15.0, d=21.0, r=1.0),
            dict(box=[10.6, 15.6, 4], at=[0, 0, 0.6], r=1.5, cut=True),
            dict(box=[10.6, 15.6, 0.4], at=[0, 0, 0.3], colour="#060606"),
            dict(
                pts=[[-7.4, 0.6], [7.4, 0.6], [7.4, 2.2], [3.0, 3.0], [-1.0, 3.7], [-4.0, 4.8], [-6.2, 5.6], [-7.4, 3.4]],
                d=9.4,
                turn=90,
                round=0.5,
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
    finish="fine texture",
    refs=[
        ("REAR", "straight on"),
        ("RIGHT", "outline of the rocker"),
        ("TH303", "the sold unit"),
        ("WROCK", "size class 15 x 21"),
    ],
    detail=["The lower end stands out here: the unit is off. The marks are printed on the case, not on the rocker."],
    motion=dict(kind="rock", axis="x", tilt_deg=est(12, "as drawn from the side", 4)),
    build=["Bevelled frame, barrel-shaped rocker with one end pressed in."],
)
P.part(
    "cable_clip",
    "Swivelling cable clip for the supply lead",
    "other",
    dict(w=photo(19.7, "REAR", "end to end", 0.5), d=photo(8.6, "REAR", "across", 0.3), h=est(6.5, "loop round a 5 mm lead", 2)),
    look=dict(type="clip"),
    dims=dict(
        tab_len=photo(13.9, "REAR", "flat part with the screw", 0.4),
        loop_len=photo(5.8, "REAR", "loop seen from outside", 0.5),
        sheet_t=est(1.2, "thickness of the strap", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.0, 8.6, 2.4], at=[-2.8, 0, 0], r=0.4),
            dict(rz=ring(2.3, 3.4, -4.3, 4.3), at=[6.6, 0, 3.4], axis=[0, 1, 0]),
            dict(box=[1.3, 8.6, 3.0], at=[-9.2, 0, 0], r=0.3),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.6,
    ),
    material="black nylon",
    colour="#19191a",
    finish="satin",
    detail=[
        "Turns freely round its screw: on the maker's photo the loop points to the edge of the case and hangs 7 degrees down, on the sold unit it points the other way.",
        "It is missing on the maker's side photo.",
    ],
    refs=[("REAR", "loop toward the edge"), ("TH303", "loop toward the middle"), ("TH304", "from above")],
    build=["Folded strap: two layers under the screw, a round loop at one end."],
    unknown=["how far the loop stands out"],
)
P.part(
    "dc_socket",
    "DC input 5.5 x 2.1 mm in a square cut-out",
    "socket",
    dict(
        w=photo(9.0, "REAR", "front plate 166.8 to 175.9", 0.2),
        hgt=photo(8.9, "REAR", "front plate z 16.1 to 25.0", 0.2),
        recess=est(0.6, "dark edge of the cut-out round it", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        cutout_w=photo(10.5, "REAR", "square hole in the wall", 0.2),
        cutout_h=photo(10.3, "REAR", "square hole in the wall", 0.2),
        hole_dia=R_["dc_hole"].w,
        pin_dia=tp(2.0, "DCJ", "centre pin", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.0, 8.9, 11], at=[0, 0, -11.6], r=0.2, colour="#d6d8da", metal=True),
            dict(cyl=[6.28, 14], at=[0, 0, -10], cut=True),
            dict(cyl=[6.2, 0.4], at=[0, 0, -9.8], colour="#0a0a0b"),
            dict(cyl=[2.0, 8.5], at=[0, 0, -9.8], bevel=0.4, colour="#cfae5a", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    standard="dc_jack_pcb_5_5x2_1",
    material="bright metal front, brass pin",
    colour="#d6d8da",
    finish="bright",
    refs=[("REAR", "straight on"), ("TH303", "the sold unit"), ("DCJ", "sizes of the type"), ("GREARN", "item 6")],
    build=["Square hole 10.5 x 10.3 in the wall.", "Metal front plate just behind it, hole 6.3, pin 2.0."],
    unknown=["how deep the plate sits"],
)
EP = [[4.0, 0], [4.0, 3.5], [7.6, 3.5], [8.05, 3.9], [8.05, 9.0], [7.6, 9.5], [0, 9.5]]
P.part(
    "earth_post",
    "Earth post: knurled thumb screw M4",
    "terminal",
    dict(dia=R_["earth"].w, protrude=drw(9.6, "U23", "rear projection; 9.3 to 9.6 on the left photo, DIN 464 says 9.5", 0.2)),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(
        collar_dia=pub(8.0, "DIN464", "7.7 seen", 0.2),
        collar_h=pub(3.5, "DIN464", "neck", 0.2),
        face_dia=photo(15.2, "REAR", "flat face inside the bevel", 0.2),
        knurl_pitch=est(0.6, "DIN knurl", 0.2),
    ),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="photo", src="LEFT+REAR", tol=0.2),
    standard="ground_terminal_knurled_din464_m4",
    material="steel, bright zinc or nickel plated",
    colour="#d4d6d8",
    finish="turned face with a fan highlight, straight knurl on the rim",
    maker_part="AB8418",
    refs=[
        ("REAR", "turned face"),
        ("LEFT", "from the side"),
        ("GNDP", "the spare screw"),
        ("GNDA", "part list"),
        ("DIN464", "sizes"),
    ],
    build=["Turn the outline.", "Straight knurl round the rim, about 84 teeth.", "Radial brushed face."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(23.3, "REAR", "x 1.0 to 24.3", 0.2),
        hgt=photo(6.4, "REAR", "z 6.7 to 13.1", 0.2),
        protrude=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(1.2, "REAR", "corner", 0.3)),
    material="white paper or foil",
    colour="#f4f4f2",
    finish="matt, blank on the photos",
    refs=[("REAR", "blank label"), ("TH303", "the same place on the sold unit")],
    build=["Thin white plate; leave it blank."],
)
HEXR = 5.5 / math.cos(math.radians(30))
P.part(
    "jack_6_35",
    "6.35 mm headphone socket with hexagon nut",
    "socket",
    dict(dia=F_["jack635_washer"].w, protrude=drw(4.6, "U23", "front projection", 0.3)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=photo(11.0, "FRONT", "across flats", 0.15),
        washer_dia=F_["jack635_washer"].w,
        washer_t=est(1.0, "black washer under the nut", 0.3),
        bore_dia=photo(6.6, "FRONT", "dark hole; its bright rim is 7.3 to 7.5", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[15.2, 1.0], colour="#1a1a1b", bevel=0.2),
            dict(
                xy=[
                    [round(HEXR * math.cos(math.radians(60 * k)), 3), round(HEXR * math.sin(math.radians(60 * k)), 3)]
                    for k in range(6)
                ],
                h=3.6,
                at=[0, 0, 1.0],
                colour="#d3d5d7",
                metal=True,
            ),
            dict(cyl=[6.6, 12], at=[0, 0, -2], cut=True),
            dict(cyl=[6.6, 0.4], at=[0, 0, -2], colour="#050505"),
        ],
        base="front wall",
        c="photo",
        src="FRONT",
        tol=0.2,
    ),
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    material="nickel-plated nut, black washer",
    colour="#d3d5d7 nut, #1a1a1b washer",
    finish="bright nickel",
    refs=[("FRONT", "straight on"), ("NMJ2", "nut of this class"), ("TH301", "the sold unit"), ("GFRONT", "front drawing")],
    build=["Black washer 15.2 x 1.", "Hexagon nut 11 mm with a chamfered bore."],
)
P.part(
    "jack_3_5",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=F_["jack35"].w, protrude=photo(0.8, "TH341+LEFT", "short nose", 0.5)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bore_dia=photo(3.7, "FRONT", "3.6 to 4.3 with its bevel", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.85, -3], [3.0, -3], [3.0, 0.5], [2.7, 0.8], [2.2, 0.8], [1.85, 0.45], [1.85, -3]],
                colour="#d3d5d7",
                metal=True,
            ),
            dict(cyl=[3.7, 0.3], at=[0, 0, -3], colour="#050505"),
        ],
        base="front wall",
        c="photo",
        src="FRONT",
        tol=0.3,
    ),
    standard="jack_3_5_thread_lumberg_1503_09",
    material="nickel-plated bush",
    colour="#d3d5d7",
    finish="bright nickel",
    refs=[("FRONT", "straight on"), ("LUMB", "6 mm bush"), ("TH301", "the sold unit"), ("GFRONT", "front drawing")],
    build=["Smooth ring 6 mm wide, no nut outside."],
    unknown=["how far it stands out"],
)
P.part(
    "shorting_plug",
    "Shorting plug: bridges a send and a return socket",
    "other",
    dict(
        w=photo(22.5, "TOP", "across the grip", 0.8),
        d=est(12, "seen on the shop photo", 3),
        h=photo(18, "TOP", "in front of the rear wall", 2),
    ),
    look=dict(type="plug"),
    dims=dict(pin_pitch=tp(14.0, "PJRAS", "bridges two sockets", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[22.5, 11.5, 11], at=[0, 0, 7.0], r=2.0, bevel=1.0)],
        base="rear wall",
        c="photo",
        src="TOP",
        tol=1.5,
    ),
    material="black plastic",
    colour="#1b1b1c",
    finish="satin, ribbed grip",
    detail=["Two are supplied: one for left, one for right. With them in place the insert loop is closed."],
    refs=[("TOP", "two plugs behind the rear edge"), ("TH321", "two loose plugs")],
    build=["Ribbed grip block with two RCA pins 14 mm apart."],
    unknown=["depth of the grip"],
)

# ---- 11. places: case, screws, nuts ------------------------------------------------------------------------------------------
X0, Y0 = 95.0, 150.0
P.place("case_pan", "body", X0, Y0, FOOT)
P.place("top_cover", "cover", X0, Y0, H - 2.0)
for i, x in enumerate((29.9, 160.2)):
    for j, y in enumerate((29.9, 270.0)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            photo(x, "FRONT+REAR", "foot centre", 0.4),
            photo(y, "LEFT+RIGHT", "foot centre", 0.4),
            0,
            parent="body",
        )
for k in ("s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "sx1", "sx2"):
    P.place(
        "plate_screw",
        {"sx1": "xfader_screw_l", "sx2": "xfader_screw_r"}.get(k, "plate_screw_" + k[1:]),
        T[k].x,
        T[k].y,
        float(H) - 0.6 - 1.65,
        face="top",
        parent="cover",
    )
for k, n in (
    ("sf1a", "fader_1_screw_rear"),
    ("sf1b", "fader_1_screw_front"),
    ("sf2a", "fader_2_screw_rear"),
    ("sf2b", "fader_2_screw_front"),
):
    P.place("fader_screw", n, T[k].x, T[k].y, float(H) - 0.6 - 1.2, face="top", parent="cover")
seen = lambda v, src, how, tol=0.2: photo(v, src, how, tol)
for n, x, z in (
    ("rca_ch2", 137.0, 63.6),
    ("rca_insert", 95.0, 63.4),
    ("rca_ch1", 52.9, 63.5),
    ("rca_booth", 53.3, 28.8),
    ("rca_aux", 22.95, 28.65),
    ("xlr_left_a", 116.97, 38.10),
    ("xlr_left_b", 97.47, 17.99),
    ("xlr_right_a", 91.75, 37.99),
    ("xlr_right_b", 72.30, 17.76),
    ("mic_a", 35.0, 74.6),
    ("mic_b", 14.93, 55.02),
):
    P.place(
        "socket_screw",
        "screw_" + n,
        seen(x, "REAR", "head centre"),
        0,
        seen(z, "REAR", "head centre"),
        face="rear",
        parent="body",
    )

# ---- 12. places: top controls -------------------------------------------------------------------------------------------------
G = dict(aux="aux", ch1="channel_1", ch2="channel_2", flt="filter", mst="master", hp="headphones", xf="crossfader")
C = lambda x, y, how="centre of the printed scale": (photo(x, "TOP", how, 0.15), photo(y, "TOP", how, 0.15))
KN = [
    ("knob_small", "aux.gain", 25.35, 48.0, "aux", "Mic / aux gain", "GAIN", "item 13: infinity to +10 dB"),
    ("knob_small", "aux.hf", 25.35, 72.9, "aux", "Mic / aux high EQ", "HF", "item 14: +-12 dB"),
    ("knob_small", "aux.lf", 25.4, 102.85, "aux", "Mic / aux low EQ", "LF", "item 14: +-12 dB"),
    ("knob_small", "ch1.gain", 60.2, 48.0, "ch1", "Channel 1 gain", "GAIN", "item 20"),
    ("knob_large", "ch1.hf", 60.2, 72.95, "ch1", "Channel 1 high EQ", "HF", "item 21: kill to +6 dB"),
    ("knob_large", "ch1.mf", 60.2, 102.85, "ch1", "Channel 1 mid EQ", "MF", "item 21"),
    ("knob_large", "ch1.lf", 60.2, 132.75, "ch1", "Channel 1 low EQ", "LF", "item 21"),
    ("knob_small", "ch2.gain", 129.9, 47.9, "ch2", "Channel 2 gain", "GAIN", "item 20"),
    ("knob_large", "ch2.hf", 129.9, 72.85, "ch2", "Channel 2 high EQ", "HF", "item 21"),
    ("knob_large", "ch2.mf", 129.9, 102.75, "ch2", "Channel 2 mid EQ", "MF", "item 21"),
    ("knob_large", "ch2.lf", 129.9, 132.7, "ch2", "Channel 2 low EQ", "LF", "item 21"),
    ("knob_large", "filter.res", 95.1, 92.5, "flt", "Filter resonance", "RES", "item 30: MILD to WILD"),
    ("knob_large", "filter.freq", 95.1, 156.75, "flt", "Filter frequency", "FREQ", "item 33"),
    ("knob_small", "master.level", 164.8, 48.0, "mst", "Master level", "MASTER", "item 35"),
    ("knob_small", "booth.level", 164.8, 78.2, "mst", "Booth level", "BOOTH", "item 36"),
    ("knob_small", "phones.mix", 164.8, 122.65, "hp", "Cue / master mix", None, "item 38"),
    ("knob_small", "phones.level", 164.75, 147.7, "hp", "Headphones level", "LEVEL", "item 39"),
]
for part, id, x, y, g, name, lab, ref in KN:
    kind = (
        "ticks"
        if "gain" in id
        else (
            "segments"
            if id[-2:] in ("hf", "mf", "lf")
            else (
                "figures" if id in ("master.level", "booth.level", "phones.level") else "dots" if id == "filter.freq" else "ticks"
            )
        )
    )
    P.put(part, id, C(x, y), G[g], name, label=lab, manual_ref=ref, scale=dict(kind=kind, from_deg=-150, to_deg=150))
    P.place("pot_nut", id + "_nut", C(x, y)[0], C(x, y)[1], H, face="top", parent="cover")
KY = [
    ("key_green", "aux.on", "b_on", "aux", "Mic / aux on", "ON", "item 16"),
    ("key_blue", "aux.filter", "b_filter_aux", "aux", "Mic / aux to filter", "FILTER", "item 17"),
    ("key_red", "aux.cue", "b_cue_aux", "aux", "Mic / aux cue", "CUE", "item 18"),
    ("key_blue", "ch1.filter", "b_filter_1", "ch1", "Channel 1 to filter", "FILTER", "item 22"),
    ("key_red", "ch1.cue", "b_cue_1", "ch1", "Channel 1 cue", "CUE", "item 23"),
    ("key_blue", "ch2.filter", "b_filter_2", "ch2", "Channel 2 to filter", "FILTER", "item 22"),
    ("key_red", "ch2.cue", "b_cue_2", "ch2", "Channel 2 cue", "CUE", "item 23"),
    ("key_orange", "filter.hpf", "b_hpf", "flt", "High pass filter", "HPF", "item 31"),
    ("key_orange", "filter.lpf", "b_lpf", "flt", "Low pass filter", "LPF", "item 32"),
    ("key_green", "master.insert", "b_insert_in", "mst", "Master insert in", "IN", "item 34"),
]
for part, id, s, g, name, word, ref in KY:
    P.put(part, id, T[s], G[g], name, cap_text=word, manual_ref=ref, **({"label": "MASTER INSERT"} if word == "IN" else {}))
SW = [
    ("slide_switch", "aux.source", 25.75, 30.1, 0, "aux", "MIC or AUX", "item 12"),
    ("slide_switch", "ch1.source", 60.5, 30.1, 180, "ch1", "Channel 1 phono or line", "item 19"),
    ("slide_switch", "ch2.source", 129.75, 30.3, 180, "ch2", "Channel 2 phono or line", "item 19"),
    ("slide_switch", "phones.split", 164.75, 108.45, 0, "hp", "Split cue", "item 37"),
    ("slide_switch_3", "xfader.curve", 164.65, 182.05, 180, "xf", "Crossfader curve", "item 27"),
    ("slide_switch", "xfader.on", 164.65, 196.85, 180, "xf", "Crossfader on / off", "item 28"),
]
for part, id, x, y, rot, g, name, ref in SW:
    P.put(
        part,
        id,
        (photo(x, "TOP", "middle of the opening", 0.2), photo(y, "TOP", "middle of the opening", 0.2)),
        G[g],
        name,
        manual_ref=ref,
        **({"rot_deg": rot} if rot else {}),
        **({"label": "SPLIT CUE"} if id == "phones.split" else {}),
    )
LEDC = ["#ff3b30"] + ["#4aa3ff"] * 4 + ["#48e04c"] * 7
for id, s in (("meter.left", "mw1"), ("meter.right", "mw2")):
    P.put(
        "meter_window",
        id,
        T[s],
        "meter",
        "Level meter " + id[6:],
        leds=dict(
            count=12,
            pitch=3.99,
            y0=26.5,
            columns=[88.6 if s == "mw1" else 101.5],
            w=4.9,
            d=2.0,
            colors=LEDC,
            values=["PK!", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-16", "-20", "-25"],
        ),
        manual_ref="item 29",
    )
for id, s, g in (("aux.sig", "l_aux", "aux"), ("ch1.sig", "l_1", "ch1"), ("ch2.sig", "l_2", "ch2")):
    P.put("sig_led", id, T[s], G[g], "Signal LED", label="SIG", manual_ref="item 15" if g == "aux" else "item 24")
FAD = [("ch1", 60.45, 218.75, 58.9, 62.0, 68.5, 73.2), ("ch2", 129.85, 219.55, 128.3, 131.4, 117.0, 121.7)]
for g, x, y, a, b, t0, t1 in FAD:
    P.put(
        "fader_cap",
        g + ".fader",
        (
            photo((a + b) / 2, "TOP", "middle of the slot", 0.15),
            photo(y, "TOP", "pictured place of the cap, corrected for its height", 0.4),
        ),
        G[g],
        "Channel fader " + g[2],
        slot=dict(x=(a + b) / 2, y0=199.0, y1=250.6, w=round(b - a, 2)),
        scale=dict(x0=t0, x1=t1, y0=202.7, y1=247.18, ticks=11, major_every=10, line_mm=0.5, major_line_mm=0.85),
        manual_ref="item 25: 45 mm",
    )
    P.place(
        "channel_fader",
        g + ".fader_body",
        photo((a + b) / 2, "TOP", "middle of the slot", 0.15),
        photo(224.75, "TOP", "middle between its screws", 0.15),
        H,
        parent="cover",
    )
P.put(
    "fader_cap",
    "xfader.fader",
    (
        photo(95.3, "TOP", "pictured place of the cap, corrected for its height", 0.4),
        photo(277.0, "TOP", "middle of the slot", 0.6),
    ),
    G["xf"],
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    z_base=float(H) - 0.9,
    cap=dict(
        w=photo(9.7, "TOP+FRONT", "across the slot, as placed", 0.15),
        d=photo(19.6, "TOP+LEFT", "along y, as placed", 0.15),
        h=photo(16.7, "LEFT+RIGHT+FRONT", "white line above the plate", 0.2),
        color="#111112",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    slot=dict(y=277.9, x0=66.2, x1=124.1, w=3.8),
    manual_ref="item 26: 45 mm, Innofader",
)
P.place(
    "innofader",
    "xfader.fader_body",
    photo(95.1, "TOP", "middle between its screws", 0.1),
    photo(277.9, "TOP", "middle between its screws", 0.1),
    H,
    parent="cover",
)

# ---- 13. places: rear and front -----------------------------------------------------------------------------------------------
RC = [
    ("ch2_line_l", 144.08, 70.5, "Channel 2 line in, left", "item 2"),
    ("ch2_line_r", 144.08, 56.46, "Channel 2 line in, right", "item 2"),
    ("ch2_phono_l", 130.08, 70.5, "Channel 2 phono in, left", "item 4"),
    ("ch2_phono_r", 130.08, 56.46, "Channel 2 phono in, right", "item 4"),
    ("insert_send_l", 102.06, 70.5, "Master insert send, left", "item 3"),
    ("insert_send_r", 102.06, 56.46, "Master insert send, right", "item 3"),
    ("insert_return_l", 88.05, 70.5, "Master insert return, left", "item 3"),
    ("insert_return_r", 88.05, 56.46, "Master insert return, right", "item 3"),
    ("ch1_line_l", 60.03, 70.5, "Channel 1 line in, left", "item 2"),
    ("ch1_line_r", 60.03, 56.46, "Channel 1 line in, right", "item 2"),
    ("ch1_phono_l", 46.04, 70.5, "Channel 1 phono in, left", "item 4"),
    ("ch1_phono_r", 46.04, 56.46, "Channel 1 phono in, right", "item 4"),
    ("booth_l", 59.92, 35.85, "Booth out, left", "item 8"),
    ("booth_r", 59.92, 21.80, "Booth out, right", "item 8"),
    ("record_l", 45.90, 35.85, "Record out, left", "item 9"),
    ("record_r", 45.90, 21.80, "Record out, right", "item 9"),
    ("aux_l", 29.90, 35.85, "Aux line in, left", "item 10"),
    ("aux_r", 29.90, 21.80, "Aux line in, right", "item 10"),
]
at = lambda x, z, src="REAR", tol=0.15: (
    photo(x, src, "centre on the flat wall", tol),
    photo(z, src, "centre on the flat wall", tol),
)
for id, x, z, name, ref in RC:
    P.put("rca_socket", "rear." + id, at(x, z), "rear", name, face="rear", manual_ref=ref)
P.put(
    "xlr_male",
    "rear.master_l",
    at(107.52, 27.78),
    "rear",
    "Master out, left",
    face="rear",
    label="LEFT",
    group_label="MASTER",
    manual_ref="item 7",
)
P.put(
    "xlr_male",
    "rear.master_r",
    at(82.50, 27.78),
    "rear",
    "Master out, right",
    face="rear",
    label="RIGHT",
    group_label="MASTER",
    manual_ref="item 7",
)
P.put("mic_combo", "rear.mic", at(25.05, 64.79), "rear", "Microphone in", face="rear", label="MIC", manual_ref="item 5")
P.put("power_switch", "rear.power", at(173.56, 56.20), "rear", "Power switch", face="rear", manual_ref="item 1")
P.put("dc_socket", "rear.dc_in", at(171.4, 20.55), "rear", "DC 12 V in", face="rear", label="DC 12V", manual_ref="item 6")
P.place("earth_post", "rear.earth", at(8.8, 36.4)[0], 0, at(8.8, 36.4)[1], face="rear", parent="body")
P.place(
    "cable_clip",
    "rear.cable_clip",
    photo(179.6, "REAR", "middle of the clip", 0.6),
    0,
    photo(36.6, "REAR", "middle of the clip", 0.4),
    rot=187,
    face="rear",
    parent="body",
)
P.place("hook_screw", "screw_cable_clip", R_["hook_screw"].x, -2.4, R_["hook_screw"].y, face="rear", parent="body")
P.place(
    "serial_label",
    "rear.serial_label",
    photo(12.65, "REAR", "label", 0.2),
    0,
    photo(9.9, "REAR", "label", 0.2),
    face="rear",
    parent="body",
)
P.put(
    "jack_6_35",
    "front.phones_6_35",
    (photo(170.3, "FRONT", "nut 170.5, washer 169.96", 0.3), photo(21.4, "FRONT", "nut and washer", 0.15)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="item 40",
)
P.put("jack_3_5", "front.phones_3_5", F_["jack35"], "front", "Headphones 3.5 mm", face="front", manual_ref="item 40")
for i, z in enumerate((70.5, 56.46)):
    P.place(
        "shorting_plug",
        f"shorting_plug_{'lr'[i]}",
        photo(95.05, "TOP", "between send and return", 0.4),
        -2.0,
        z,
        face="rear",
        parent="body",
        shown=False,
    )

# ---- 14. printing on the top ---------------------------------------------------------------------------------------------------
say = lambda w, x0, y0, x1, y1, **kw: P.text(w, M.box(x0, y0, x1, y1), color=WHITE, **kw)
for w, *b in (
    ("MASTER INSERT", 156.3, 21.8, 173.2, 24.0),
    ("MIC", 13.2, 29.0, 17.3, 31.4),
    ("AUX", 33.3, 29.0, 37.9, 31.4),
    ("PH", 49, 29, 52.3, 31.4),
    ("LN", 68, 29, 71, 31.4),
    ("PH", 118.7, 29, 121.9, 31.4),
    ("LN", 137.8, 29, 140.8, 31.4),
    ("GAIN", 16, 37, 22.3, 39.6),
    ("GAIN", 50.9, 37, 57.2, 39.6),
    ("GAIN", 120.6, 37, 127, 39.6),
    ("0", 24.7, 37.5, 26.1, 39.6),
    ("0", 59.4, 37.4, 61, 39.6),
    ("0", 129.1, 37.4, 130.7, 39.6),
    ("∞", 16.4, 53.9, 19, 56),
    ("∞", 51.2, 53.9, 53.9, 55.9),
    ("∞", 121, 53.9, 123.6, 55.9),
    ("+10", 31.5, 54, 35.5, 56.1),
    ("+10", 66.3, 53.9, 70.4, 56),
    ("+10", 136.1, 53.8, 140.1, 56),
    ("HF", 16.6, 63.4, 20.1, 65.8),
    ("HF", 51, 60.2, 55, 62.8),
    ("HF", 120.4, 60.1, 124.4, 62.7),
    ("-12", 17.5, 79.4, 20.6, 81.2),
    ("+12", 29.9, 79.4, 33.4, 81.3),
    ("LF", 16.6, 93.1, 19.7, 95.5),
    ("-12", 17.5, 109.3, 20.7, 111.2),
    ("+12", 29.9, 109.3, 33.5, 111.2),
    ("MF", 51, 90, 55.3, 92.5),
    ("MF", 120.4, 89.9, 124.7, 92.5),
    ("LF", 51.1, 120.4, 54.6, 123),
    ("LF", 120.4, 120.3, 123.9, 123),
    ("∞", 51, 81.5, 54, 83.8),
    ("+6", 66.2, 81.4, 69.3, 83.7),
    ("∞", 51.1, 111.5, 54, 113.7),
    ("+6", 66.2, 111.3, 69.3, 113.7),
    ("∞", 51.1, 141.3, 54, 143.6),
    ("+6", 66.2, 141.2, 69.4, 143.5),
    ("∞", 120.8, 81.5, 123.7, 83.7),
    ("+6", 135.9, 81.3, 139.1, 83.7),
    ("∞", 120.8, 111.4, 123.7, 113.6),
    ("+6", 135.9, 111.2, 139.1, 113.6),
    ("∞", 120.8, 141.3, 123.8, 143.5),
    ("+6", 136, 141.1, 139.1, 143.5),
    ("L", 88, 75.4, 89.4, 77.5),
    ("MIX", 93, 75.4, 97, 77.5),
    ("R", 100.6, 75.4, 102.2, 77.5),
    ("CUE", 85.8, 78.6, 90.3, 80.7),
    ("SPLIT", 91.9, 78.6, 98.2, 80.7),
    ("PRG", 99.7, 78.6, 104.4, 80.7),
    ("RES", 81.8, 83.1, 87.5, 85.7),
    ("MILD", 83.4, 103.3, 89.9, 105.7),
    ("WILD", 100, 103.3, 106.7, 105.7),
    ("FREQ", 81.9, 143.6, 89.7, 146.8),
    ("MASTER", 159, 57.5, 170.5, 60.2),
    ("BOOTH", 159.6, 88.1, 169.7, 90.8),
    ("SPLIT CUE", 159.3, 101.2, 170.2, 103.5),
    ("ON", 153, 107.1, 156.5, 109.4),
    ("OFF", 172.7, 107.1, 177, 109.4),
    ("CUE", 155.7, 129.3, 160.9, 131.8),
    ("MST", 168.7, 129.5, 174.2, 131.9),
    ("LEVEL", 161.5, 157.3, 168.1, 159.6),
    ("ON", 153.2, 195.8, 156.7, 198),
    ("OFF", 172.7, 195.8, 177.1, 198),
    ("SIG", 23.6, 129.4, 27.3, 131.6),
    ("SIG", 58.4, 188.9, 62.2, 191.1),
    ("SIG", 128.1, 188.9, 131.9, 191.2),
    ("∞", 69.1, 249.3, 72.6, 252),
    ("∞", 117.6, 249.3, 121.1, 252),
    ("PK!", 93.5, 25.8, 96.5, 27.4),
):
    say(w, *b)
FIG = [
    (-150, "0", 1.4),
    (-120, "1", 1.1),
    (-90, "2", 1.2),
    (-60, "3", 1.2),
    (-30, "4", 1.3),
    (0, "5", 1.2),
    (30, "6", 1.3),
    (60, "7", 1.2),
    (90, "8", 1.3),
    (120, "9", 1.3),
    (150, "10", 2.3),
]
BOXF = {
    "0": (159.95, 54.3),
    "1": (157.4, 51.2),
    "2": (156.4, 47.0),
    "3": (157.5, 43.3),
    "4": (160.0, 40.2),
    "5": (164.4, 39.0),
    "6": (168.4, 40.1),
    "7": (171.6, 43.3),
    "8": (172.3, 46.9),
    "9": (171.5, 51.2),
    "10": (168.25, 54.3),
}
for y0, dx in ((0.0, 0.0), (30.27, 0.0), (99.67, -0.05)):  # MASTER, BOOTH, LEVEL carry the same eleven upright figures
    for a, t, w in FIG:
        bx, by = BOXF[t]
        P.print("printed_text", [bx + dx, by + y0, bx + dx + w, by + y0 + 1.45], "TOP", text=t, size_mm=1.45, color=WHITE)
for t, y in (
    ("+9", 30.5),
    ("+6", 34.45),
    ("+3", 38.45),
    ("0", 42.35),
    ("-3", 46.25),
    ("-6", 50.35),
    ("-9", 54.2),
    ("-12", 58.3),
    ("-16", 62.6),
    ("-20", 66.4),
    ("-25", 70.4),
):
    w = {1: 1.0, 2: 1.75, 3: 2.4}[len(t)]
    P.print("printed_text", [95.1 - w / 2, y - 0.62, 95.1 + w / 2, y + 0.62], "TOP", text=t, size_mm=1.24, color=WHITE)
line = lambda pts, w, what, src="TOP", face="top", color=WHITE, **kw: P.print(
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
for y in (76.65, 79.8):
    for x in ((91.15, 98.75) if y < 77 else (91.1, 98.95)):
        line([[x - 0.3, y], [x + 0.3, y]], 0.3, "dash")
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
for c, r0, r1 in [((x, y), 7.7, 9.2) for x in (60.2, 129.9) for y in (72.9, 102.8, 132.72)] + [
    ((25.38, y), 6.1, 7.05) for y in (72.9, 102.85)
]:
    g = math.degrees(0.62 / ((r0 + r1) / 2))  # half of the 1.24 mm gap between two segments
    for k in range(10):
        a0, a1 = -150 + 30 * k + g, -120 + 30 * k - g
        line([pol(c, (r0 + r1) / 2, a0 + (a1 - a0) * i / 6) for i in range(7)], round(r1 - r0, 2), "EQ ring segment")
for c in ((25.35, 48.0), (60.2, 48.0), (129.9, 47.95)):
    for a in range(-120, 121, 30):
        line([pol(c, 6.0, a), pol(c, 8.1, a)], 0.5, "gain tick")
    for s in (-1, 1):
        line(
            [[c[0] + s * 2.95, c[1] + 5.2], [c[0] + s * 4.0, c[1] + 6.95], [c[0] + s * 6.0, c[1] + 6.95]],
            0.5,
            "end tick that runs on to its sign",
        )
for a, r0, r1, w in ((0, 7.8, 9.7, 0.8), (-150, 8.2, 10.6, 0.8), (150, 8.2, 10.6, 0.8)):
    line([pol((95.1, 92.5), r0, a), pol((95.1, 92.5), r1, a)], w, "RES tick")
for a in (0, -60, 60, -120, 120):
    line([pol((164.8, 122.65), 6.1, a), pol((164.8, 122.65), 8.05, a)], 0.42, "CUE/MST tick")
for x, y, d in (
    (95.12, 146.24, 3.3),
    (88.11, 149.62, 2.65),
    (85.3, 156.65, 2.4),
    (88.32, 163.45, 1.85),
    (102.68, 149.05, 3.95),
    (106.42, 156.62, 4.8),
    (103.56, 164.99, 5.85),
):
    P.print(
        "printed_dots",
        [x - d / 2, y - d / 2, x + d / 2, y + d / 2],
        "TOP",
        points=[[x, y]],
        dot_mm=d,
        color=WHITE,
        title="FREQ dot: the dots grow clockwise from the lower left",
    )
for s, x in ((1, 42.72), (-1, 147.5)):
    line(
        [
            [x + s * 2.15, 23.6],
            [x + s * 0.9, 24.8],
            [x + s * 0.25, 26.2],
            [x, 27.6],
            [x, 247.6],
            [x + s * 0.25, 249.0],
            [x + s * 0.9, 250.4],
            [x + s * 2.15, 251.6],
        ],
        0.55,
        "section line",
    )
line(
    [[78.75, 83.1], [77.7, 84.3], [77.1, 85.7], [76.95, 87.0], [76.95, 163.8], [77.1, 165.1], [77.7, 166.5], [78.75, 167.7]],
    0.42,
    "filter frame, left",
)
line([[111.45, 83.1], [112.5, 84.3], [113.1, 85.7], [113.25, 87.0], [113.25, 118.0]], 0.42, "filter frame, right above the word")
line(
    [[113.25, 132.7], [113.25, 163.8], [113.1, 165.1], [112.5, 166.5], [111.45, 167.7]],
    0.42,
    "filter frame, right below the word",
)
line([[179.7, 101.6], [180.5, 102.6], [181.05, 104.0], [181.25, 105.6], [181.25, 118.3]], 0.42, "headphones bracket, rear part")
line([[181.25, 142.5], [181.25, 155.2], [181.05, 156.8], [180.5, 158.2], [179.7, 159.2]], 0.42, "headphones bracket, front part")
line([[179.6, 171.7], [180.4, 172.7], [180.95, 174.1], [181.15, 175.6], [181.15, 179.0]], 0.42, "crossfader bracket, rear part")
line([[181.15, 194.9], [181.15, 198.3], [180.95, 199.8], [180.4, 201.2], [179.6, 202.2]], 0.42, "crossfader bracket, front part")
for pts in (
    [[155.3, 172.45], [159.8, 173.6]],
    [[155.3, 173.6], [159.8, 172.45]],
    [[162.5, 172.0], [167.1, 172.0]],
    [[163.8, 172.1], [162.55, 174.1]],
    [[165.9, 172.1], [167.05, 174.1]],
    [[169.9, 174.1], [169.9, 172.0], [174.45, 172.0], [174.45, 174.1]],
    [[157.6, 175.1], [160.7, 177.2]],
    [[164.85, 175.1], [164.85, 177.2]],
    [[172.1, 175.1], [168.5, 177.2]],
):
    line(pts, 0.48, "crossfader curve sign")
for y0, y1 in ((265.3, 268.3), (288.7, 290.7)):
    line([[95.2, y0], [95.2, y1]], 0.75, "crossfader centre mark")
for w, b in (
    ("FILTER", (111.9, 120.1, 114.7, 130.6)),
    ("HEADPHONES", (180.0, 119.4, 182.8, 141.2)),
    ("X FADER", (180.0, 180.3, 182.8, 193.3)),
):
    q = M.box(*b)
    P.print(
        "printed_text",
        q.rect,
        "TOP",
        text=w,
        size_mm=q.w,
        turn_deg=90,
        reads="top to bottom, letters turned 90 degrees clockwise",
        color=WHITE,
    )
for id, s, w, dx, dy, ww in (
    ("aux.on", "b_on", "ON", -0.2, -0.24, 4.25),
    ("aux.filter", "b_filter_aux", "FILTER", 0, 0, 9.6),
    ("aux.cue", "b_cue_aux", "CUE", 0, 0, 5.8),
    ("ch1.filter", "b_filter_1", "FILTER", 0, 0, 9.7),
    ("ch1.cue", "b_cue_1", "CUE", 0, 0, 5.8),
    ("ch2.filter", "b_filter_2", "FILTER", 0, 0, 9.7),
    ("ch2.cue", "b_cue_2", "CUE", 0, 0, 5.8),
    ("filter.hpf", "b_hpf", "HPF", 0.1, -1.2, 5.85),
    ("filter.lpf", "b_lpf", "LPF", 0, -1.2, 5.25),
    ("master.insert", "b_insert_in", "IN", 0.2, -0.25, 3.0),
):
    x, y = float(T[s].x) + dx, float(T[s].y) + dy
    col = {"ON": "#6df08c", "IN": "#6df08c", "FILTER": "#9ad0ff", "CUE": "#ff8a86", "HPF": "#ffc07a", "LPF": "#ffc07a"}[w]
    P.print(
        "printed_text",
        [x - ww / 2, y - 1.15, x + ww / 2, y + 1.15],
        "TOP",
        text=w,
        size_mm=2.3,
        level=1.45,
        color=col,
        title="lit word on the key " + id,
    )
hx, hy, lx, ly = float(T["b_hpf"].x), float(T["b_hpf"].y), float(T["b_lpf"].x), float(T["b_lpf"].y)
line(
    [[hx - 2.45, hy + 2.4], [hx - 1.45, hy + 0.45], [hx - 1.0, hy + 0.85], [hx + 2.7, hy + 0.85]],
    0.28,
    "high pass curve under the word",
    color="#ffc07a",
    level=1.45,
)
line(
    [[lx - 2.65, ly + 0.75], [lx + 1.25, ly + 0.75], [lx + 1.65, ly + 0.35], [lx + 2.65, ly + 2.2]],
    0.28,
    "low pass curve under the word",
    color="#ffc07a",
    level=1.45,
)
P.brand([70.1, 8.3, 120.1, 15.1], "TOP", "maker name")
P.brand([17.5, 206.0, 25.7, 270.1], "TOP", "model name with its sign, turned 90 degrees")
P.brand([130.8, 283.3, 147.7, 290.4], "TOP", "crossfader maker's logo")

# ---- 15. printing on the walls -------------------------------------------------------------------------------------------------
rsay = lambda w, x0, z0, x1, z1, color=WHITE, **kw: P.text(w, RM.box(x0, z0, x1, z1), face="rear", color=color, **kw)
for w, *b in (
    ("MASTER INSERT", 85.8, 80.0, 104.7, 82.3),
    ("MIC", 22.9, 76.9, 27.4, 79.2),
    ("PHONO", 41.8, 76.9, 50.7, 79.2),
    ("PHONO", 125.5, 76.9, 134.5, 79.3),
    ("1", 51.5, 74.0, 54.5, 78.5),
    ("2", 135.4, 74.0, 138.7, 78.6),
    ("L", 66.4, 69.4, 68.0, 71.7),
    ("L", 108.9, 69.4, 110.5, 71.7),
    ("L", 150.6, 69.4, 152.3, 71.7),
    ("R", 66.2, 55.4, 67.9, 57.7),
    ("R", 108.7, 55.4, 110.5, 57.7),
    ("R", 150.4, 55.4, 152.3, 57.7),
    ("RTN", 80.1, 62.3, 85.4, 64.7),
    ("SND", 104.7, 62.3, 110.3, 64.8),
    ("AUX", 27.4, 43.4, 32.5, 45.8),
    ("RECORD", 40.9, 43.4, 50.9, 45.8),
    ("MASTER", 90.2, 45.8, 100.0, 48.2),
    ("RIGHT", 78.7, 40.2, 86.5, 42.5),
    ("LEFT", 104.8, 40.2, 110.8, 42.5),
    ("L", 34.0, 40.2, 35.5, 42.5),
    ("L", 50.0, 40.2, 51.6, 42.5),
    ("R", 33.7, 14.7, 35.4, 17.0),
    ("R", 49.2, 14.7, 51.0, 17.0),
    ("DC 12V", 169.7, 28.5, 177.5, 30.7),
    ("1.25 A", 168.0, 26.1, 174.7, 28.3),
    ("SERIAL NO:", 14.6, 13.3, 24.4, 15.2),
    ("MADE IN CHINA", 55.8, 7.1, 72.1, 9.2),
    ("ENGINEERED IN ENGLAND BY ALLEN & HEATH LIMITED", 77.0, 7.0, 134.2, 9.2),
):
    rsay(w, *b)
RK2 = dict(src="REAR", face="rear")
fr = lambda x0, x1, z0, z1, what: line(
    [
        [x0 + 0.2, z0],
        [x0 + 0.2, z1 - 1.2],
        [x0 + 0.55, z1 - 0.55],
        [x0 + 1.2, z1 - 0.2],
        [x1 - 1.2, z1 - 0.2],
        [x1 - 0.55, z1 - 0.55],
        [x1 - 0.2, z1 - 1.2],
        [x1 - 0.2, z0],
    ],
    0.4,
    what,
    **RK2,
)
fr(38.5, 67.6, 77.3, 81.0, "bracket channel 1")
fr(122.8, 151.9, 77.3, 81.0, "bracket channel 2")
fr(23.5, 36.4, 43.3, 47.0, "bracket AUX")
fr(39.5, 52.3, 43.3, 47.0, "bracket RECORD")
for x0, x1, z0, z1, s, what in (
    (80.3, 85.0, 77.4, 81.0, 1, "bracket MASTER INSERT, right half"),
    (105.4, 110.3, 77.4, 81.0, -1, "bracket MASTER INSERT, left half"),
    (70.8, 89.3, 43.3, 47.0, 1, "bracket MASTER, right half"),
    (100.7, 119.5, 43.3, 47.0, -1, "bracket MASTER, left half"),
):
    e, f = (x0, x1) if s == 1 else (x1, x0)
    line(
        [[e + s * 0.2, z0], [e + s * 0.2, z1 - 1.2], [e + s * 0.55, z1 - 0.55], [e + s * 1.2, z1 - 0.2], [f, z1 - 0.2]],
        0.4,
        what,
        **RK2,
    )
line(
    [[13.0, 64.5], [11.8, 64.5], [11.0, 64.1], [10.6, 63.2], [10.6, 48.0], [11.0, 47.2], [11.8, 46.8], [22.9, 46.8]],
    0.4,
    "bracket that joins MIC and AUX",
    **RK2,
)
for x0, x1 in ((55.5, 64.6), (139.5, 148.7)):
    P.print(
        "printed_box",
        [x0, 59.4, x1, 79.75],
        "REAR",
        face="rear",
        color=WHITE,
        corner_r=1.0,
        title="white LINE field behind two sockets",
    )
    m = (x0 + x1) / 2
    P.print(
        "printed_fill",
        [m - 1.45, 61.5, m + 1.45, 65.5],
        "REAR",
        face="rear",
        color="#1a1a1c",
        corner_r=0.05,
        title="dark gap between the two sockets",
    )
    P.print("printed_text", [m - 2.6, 77.1, m + 2.6, 79.1], "REAR", face="rear", text="LINE", size_mm=1.95, color="#1a1a1c")
P.print(
    "printed_box",
    [53.5, 11.6, 66.4, 47.0],
    "REAR",
    face="rear",
    color=WHITE,
    corner_r=1.0,
    title="white BOOTH field behind two sockets",
)
P.print(
    "printed_fill",
    [58.5, 26.8, 61.4, 30.8],
    "REAR",
    face="rear",
    color="#1a1a1c",
    corner_r=0.05,
    title="dark gap between the two sockets",
)
P.print("printed_text", [55.6, 43.65, 64.2, 45.6], "REAR", face="rear", text="BOOTH", size_mm=1.95, color="#1a1a1c")
P.print("printed_text", [64.6, 40.4, 65.8, 42.3], "REAR", face="rear", text="L", size_mm=1.9, color="#1a1a1c")
P.print("printed_text", [64.4, 14.9, 65.8, 16.8], "REAR", face="rear", text="R", size_mm=1.9, color="#1a1a1c")
for x, z0, z1 in (
    (46.05, 61.6, 65.35),
    (88.05, 61.6, 65.4),
    (102.1, 61.6, 65.4),
    (130.0, 61.6, 65.35),
    (29.85, 26.9, 30.7),
    (45.95, 26.9, 30.7),
):
    P.print(
        "printed_fill",
        [x - 1.55, z0, x + 1.55, z1],
        "REAR",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        title="white bar that joins a left and a right socket",
    )
P.print(
    "printed_icon",
    [161.7, 61.0, 164.6, 64.1],
    "REAR",
    face="rear",
    icon="power",
    color=WHITE,
    title="ring open at the top with a short upright line, 2.9 wide",
)
line([[163.15, 48.4], [163.15, 51.7]], 0.45, "ON mark", **RK2)
line([[165.4, 29.75], [169.3, 29.75]], 0.42, "DC sign, full line", **RK2)
for x in (165.95, 167.35, 168.75):
    line([[x - 0.55, 29.15], [x + 0.55, 29.15]], 0.42, "DC sign, dashes", **RK2)
line([[166.35, 16.4], [166.35, 24.6], [167.2, 25.4], [168.0, 25.4]], 0.4, "corner line of the DC socket", **RK2)
line([[176.25, 16.4], [176.25, 24.6], [175.4, 25.4], [174.6, 25.4]], 0.4, "corner line of the DC socket", **RK2)
P.print(
    "printed_icon",
    [179.2, 17.5, 186.4, 22.9],
    "REAR",
    face="rear",
    icon="manual",
    color=WHITE,
    title="open book with an i: read the manual",
)
P.print(
    "printed_icon",
    [179.9, 10.4, 186.1, 15.8],
    "REAR",
    face="rear",
    icon="warning",
    color=WHITE,
    title="triangle with an exclamation mark, line 0.45",
)
P.print(
    "printed_icon",
    [167.2, 10.4, 176.1, 13.4],
    "REAR",
    face="rear",
    icon="dc_polarity",
    color=WHITE,
    title="minus ring, open ring with a dot, plus ring: centre plus",
)
line([[9.8, 27.1], [9.8, 25.4]], 0.35, "earth sign", **RK2)
for x0, x1, z in ((6.3, 13.3, 25.4), (8.0, 11.6, 23.85), (9.2, 10.4, 22.4)):
    line([[x0, z], [x1, z]], 0.38, "earth sign", **RK2)
P.brand([154.4, 75.6, 187.5, 79.9], "REAR", "model name with its sign", face="rear")
P.brand([20.9, 46.6, 165.8, 65.5], "FRONT", "model name with its sign, large", face="front")
FK = dict(src="FRONT", face="front")
line([[153.15, 12.2], [153.15, 10.3], [153.5, 9.4], [154.4, 9.1], [157.5, 9.1]], 0.42, "bracket to the 3.5 mm socket", **FK)
line([[170.25, 12.3], [170.25, 10.3], [169.9, 9.4], [169.0, 9.2], [165.9, 9.2]], 0.42, "bracket to the 6.35 mm socket", **FK)
P.print(
    "printed_icon",
    [158.8, 7.8, 164.8, 13.3],
    "FRONT",
    face="front",
    icon="headphones",
    color=WHITE,
    title="headband arc 0.45 thick over two split ear cups 1.9 x 2.6",
)
P.brand([61.5, 37.4, 238.9, 61.1], "LEFT", "maker name, letters 22.8 high", face="left")
P.brand([61.8, 37.4, 238.9, 61.1], "RIGHT", "maker name, letters 22.8 high", face="right")

# ---- 16. proof and words -------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for k, f in (
    ("TH356", "cam-356.json"),
    ("TH357", "cam-357.json"),
    ("TH322", "cam-322.json"),
    ("TH304", "cam-304.json"),
    ("TH336", "cam-336.json"),
    ("TH341", "cam-341.json"),
    ("TH346", "cam-346.json"),
):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, "work/" + f)
P.gaps = [
    "No inside picture was found (looked at the maker, Thomann, the user guide and the news page): the sizes of the fader bodies and the inner flanges of the pan stay open.",
    "The user guide drawings are on a host that is closed from here: their links are kept in images.json.",
]
P.brief = dict(
    summary="Small black steel two-channel mixer, 190 x 300 mm, with pressed side fields, tall fluted knobs, glowing framed keys and one slim cap on all three faders.",
    start_from="allen-heath-xone-23c (same pan and plate size, other panel).",
    new_shapes=[
        "Pan with sunk fields on the front, sides and bottom.",
        "Tall fluted knob with a let-in pointer and its wide sister.",
        "Framed glowing key.",
        "Roof-shaped slide switch lever.",
        "Slim hollow-faced fader cap.",
    ],
)
P.play = [
    "ON: switches the mic / aux channel in.",
    "FILTER: sends the channel to the filter.",
    "CUE: sends the channel to the headphones.",
    "HPF / LPF: high pass and low pass filter, both together make a band pass.",
    "FREQ: filter frequency, RES: resonance from MILD to WILD.",
    "IN: closes the master insert loop over an outside effect.",
    "SPLIT CUE: cue left, programme right in the headphones.",
    "Curve switch: slow, medium or fast crossfader cut; ON / OFF takes the crossfader out.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
