"""PLAYdifferently MODEL 1.4 packet (2021, built by Allen & Heath). Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/playdifferently-model-1-4/ (links and checksums are in sources.json).
Sibling: playdifferently-model-1 (six channels). Knobs, keys, caps and sockets were read again here on MODEL 1.4 pictures.

Axes: x from the left side, y from the rear wall toward the player, z up from the desk. Rear pieces carry the same x as the top.
The user guide holds the maker's own line drawings as bitmaps (7.8 px/mm top, 11.7 px/mm rear) and a dimensioned set on p.21:
248 x 360 plate, 86 from the underside to the top face, feet 7, knobs 18, sockets 8. So the top face lies 93 above the desk."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "playdifferently-model-1-4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources -----------------------------------------------------------------------------------------------------------
UG = "Model1.4-User-Guide-iss2.pdf"
P.source("G6", UG, page=6, title="User guide iss.2, front panel line drawing with print", tag="drw", tol=0.15)
P.source("G14", UG, page=14, title="User guide iss.2, rear panel line drawings", tag="drw", tol=0.15)
P.source(
    "G21", UG, page=21, title="User guide iss.2, specifications and dimension drawings (top, side, rear)", tag="drw", tol=0.3
)
P.source("GTXT", UG, title="User guide iss.2, text: functions", tag="pub")
P.source("GPSU", UG, page=19, title="User guide iss.2, power supply", tag="pub")
P.source("SIB", "Model1-User-Guide-iss2.pdf", title="User guide of the sibling MODEL 1")
P.source(
    "TOP",
    "co_Model1-4TopPowerOffWhiteBackground2800.jpg",
    title="Maker picture, straight from above, switched off",
    tag="photo",
    tol=0.3,
)
P.source(
    "TOPON",
    "co_Model1-4TopPowerOnWhiteBackground2800.jpg",
    title="Maker picture, straight from above, switched on",
    tag="photo",
    tol=0.3,
)
P.source("REAR", "co_Model1-4RearWhiteBackground2800.jpg", title="Maker picture, straight rear", tag="photo", tol=0.3)
P.source("TQOFF", "co_Model1-4ThreeQuarterFrontWhitePowerOff2800.jpg", title="Maker picture, three-quarter front, off")
P.source("TQON", "co_Model1-4ThreeQuarterFrontWhitePowerOn2800.jpg", title="Maker picture, three-quarter front, on")
P.source("TQ2", "co_Model1-4ThreeQuarterPowerOnWhite2800.jpg", title="Maker picture, three-quarter view, on")
P.source("CFAD", "co_Model1-4Faders2800.jpg", title="Maker close-up: faders")
P.source("CFIL", "co_Model1-4FiltersandEQ2800.jpg", title="Maker close-up: filters and sculpt EQ")
P.source("CEQ", "co_Model1-4MasterEQ2800.jpg", title="Maker close-up: master EQ")
P.source("CCUE", "co_Model1-4DualCue2800.jpg", title="Maker close-up: cue corner")
P.source("CMF", "co_Model1-4MasterFilter2800.jpg", title="Maker close-up: master filter")
for k, what in dict(
    B01="from the front and above",
    B03="from above",
    B08="straight front",
    B09="straight side",
    B10="straight other side",
    B11="straight underside",
    B14="front half from above",
    B15="from the right rear, switched on",
    B16="close-up: booth knobs",
    B17="straight rear",
    B18="close-up: XLR, rocker, serial label, supply plug",
    B19="close-up: foot, bottom edge, rear corner",
    B22="close-up: channel faders",
    B23="three-quarter view",
    B25="close-up: drive, LPF and trim knobs",
    B27="close-up: cue B corner and faders",
    B07="power supply and mains lead",
).items():
    P.source(
        k, f"bonedo_{k[1:]}_PLAYdifferently-Model14-scaled.jpg", title=f"bonedo test, real unit: {what}", tag="photo", tol=0.4
    )
for k, n, what in (
    ("U02", "6202", "from above"),
    ("U03", "6203", "front"),
    ("U04", "6204", "from above, player's side"),
    ("U07", "6207", "rear in daylight"),
):
    P.source(k, f"IMG_{n}.webp", title=f"Used unit at a shop: {what}", tag="photo", tol=0.6)
NTK = "https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf"
P.source("NTKM", url=NTK + "#page=19", title="Neutrik connector guide p.19: XLR male, A series", kind="page")
P.source("NTKX", url=NTK + "#page=32", title="Neutrik connector guide p.32: panel cut-outs, A series", kind="page")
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
    "DSUB",
    url="https://spectrumcontrol.com/asset/d-sub-board-panel-cutouts.pdf",
    title="D-sub panel cutouts: 47.04 mm between the screws of a 25-way",
    kind="page",
)
P.source(
    "POT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Potentiometer_THT.pretty/Potentiometer_Alps_RK097_Single_Horizontal.kicad_mod",
    title="9 mm pot with M7 bushing: footprint sizes",
    kind="page",
)

T = P.drawing("work/top.json", "G6")
R_ = P.drawing("work/rear.json", "G14")
WT = json.load(open(f"{P.raw}/work/words-top.json"))
WR = json.load(open(f"{P.raw}/work/words-rear.json"))

# ---- 2. body --------------------------------------------------------------------------------------------------------------
W = pub(248, "G21", "dimension drawing; the specification list says 250", 0.5)
D = pub(360, "G21", "dimension drawing, plate without the rear sockets", 0.5)
FOOT = pub(7.0, "G21", "dimension drawing", 0.3)
H = pub(93.0, "G21", "86 from the underside to the top face + feet 7", 0.4)
CASE_H = 86.0
P.identity = dict(
    brand="PLAYdifferently",
    model="MODEL 1.4",
    maker="Allen & Heath (built for PLAYdifferently)",
    category="mixer",
    decks=4,
    mixer_channels=4,
    year_released=tp(2021, "B01", "test and launch news of January 2021"),
    status="current",
    naming='Show as "in the style of a 4-channel analogue DJ mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(
        13.0,
        "the corners are straight 45 degree cuts of 9 mm; a 13 mm radius is the nearest round corner for a builder that cannot cut",
        3,
    ),
    corner_cut_mm=drw(9.0, "G21", "45 degree cut on all four corners", 0.3),
    published=dict(
        width_mm=pub(250, "G21", "specification list"),
        depth_mm=pub(370, "G21", "specification list; 368 on the drawing with the rear sockets"),
        height_mm=pub(115, "G21", "specification list"),
        weight_kg=pub(5.0, "G21"),
    ),
    measured=dict(
        case_height_mm=pub(86, "G21", "underside to top face"),
        knob_tops_above_desk_mm=pub(111, "G21", "104 + 7"),
        depth_with_sockets_mm=pub(368, "G21"),
    ),
    feet=dict(count=4, dia_mm=38, centres_mm=[[26.8, 49.1], [221.2, 49.1], [26.8, 310.9], [221.2, 310.9]]),
    engine=dict(
        body_color="#17171a",
        face_color="#17171a",
        top_color="#1f1f20",
        legend_color="#f0f0ee",
        legend_dim_color="#7f7f7f",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm (gauge read, metal est)",
        finish="black powder coat with a coarse sparkling grain, satin; white and mid-grey screen print",
        color="#1f1f20",
        src="B22",
    ),
    dict(
        part="case",
        material="folded steel sheet",
        finish="smooth fine satin black, much smoother than the top plate",
        color="#17171a",
        src="B19",
    ),
]
P.specs = dict(
    power="external supply, DC 24 V, 45 W max, 4-pole locking socket",
    weight_kg=5.0,
    channels="4 stereo",
    filters="low and high pass per channel and on the master",
    unpacked="370 x 250 x 115 mm (specification list)",
    packed="620 x 460 x 250 mm, 8.5 kg",
)
P.io = [
    dict(panel="rear", what="MASTER out, XLR male", count=2),
    dict(panel="rear", what="channel in, RCA pairs", count=4),
    dict(panel="rear", what="earth post, channels 2 and 3", count=2),
    dict(panel="rear", what="RIAA push switch, channels 2 and 3", count=2),
    dict(panel="rear", what="LINK in and out, D-sub 9 male", count=2),
    dict(panel="rear", what="DSUB in and out, D-sub 25 female", count=2),
    dict(panel="rear", what="BOOTH, AUX 1, AUX 2 out, 6.35 mm", count=6),
    dict(panel="rear", what="RETURN 1 and 2, 6.35 mm", count=4),
    dict(panel="rear", what="DC 24 V, 4-pole locking", count=1),
    dict(panel="top", what="headphones A and B, 6.35 mm and 3.5 mm", count=4),
    dict(panel="top", what="RECORD OUT, 3.5 mm", count=1),
]
P.check("overall height: 86 case + 7 feet + 17.9 to 18 knobs against the specification list", 111, 115, "G21", 4)
P.check("depth over the rear sockets (360 + 8.5 earth post)", 368.5, 368, "G21", 0.5)
P.check("foot centres across, measured on the drawing", 194.4, 195, "G21", 0.5)
P.check("width / depth on the straight maker picture", 0.6896, 248 / 360, "G21", 0.3)
P.check("screw distance of the D-sub 25", 47.0, 47.04, "DSUB", 0.5)

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
WHITE, GREY, RED, INK = "#f0f0ee", "#808080", "#d8202a", "#141416"


def arc(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def star(point, valley, n=72):
    f = lambda i: (point + valley) / 4 + (point - valley) / 4 * math.cos(6 * 2 * math.pi * i / n)
    return [[round(f(i) * math.cos(2 * math.pi * i / n), 3), round(f(i) * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def turn(q, deg):
    a = math.radians(deg)
    return [round(q[0] * math.cos(a) - q[1] * math.sin(a), 3), round(q[0] * math.sin(a) + q[1] * math.cos(a), 3)]


def octagon(w, d, c):
    a, b = w / 2, d / 2
    return [[-a + c, -b], [a - c, -b], [a, -b + c], [a, b - c], [a - c, b], [-a + c, b], [-a, b - c], [-a, -b + c]]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
hexa = lambda af, rot=0: [turn([af / 2 / math.cos(math.radians(30)), 0], 60 * k + rot) for k in range(6)]
gear = lambda r0, r1, n: [turn([r0 if k % 2 else r1, 0], 180 * k / n) for k in range(2 * n)]
slotted = lambda x0, x1, z, h: arc(x1 - h / 2, z, h / 2, -90, 90) + arc(x0 + h / 2, z, h / 2, 90, 270)

# ---- 4. case ---------------------------------------------------------------------------------------------------------------
CUT = drw(9.0, "G21", "45 degree corner", 0.3)
VZ = [(74.7, 2.0), (69.9, 2.0), (64.7, 2.0)]
VY = [(31.7, 93.7), (266.0, 328.0)]
BH = [(x, y0 + 5.04 * k) for x, y0, n in ((200.2, 123.7, 13), (193.1, 113.6, 17), (186.0, 123.7, 13)) for k in range(n)]
HOLES = [arc(round(x - 124, 2), round(y - 180, 2), 1.6, 0, 330, 11) for x, y in BH] + [
    arc(26.8 - 124, 49.1 - 180, 1.5, 0, 330, 11)
]
CASE = [
    dict(xy=octagon(246.4, 358.4, 8.7), holes=HOLES, h=0.4),
    dict(xy=octagon(247.4, 359.4, 8.9), holes=HOLES, h=0.5, at=[0, 0, 0.4]),
    dict(xy=octagon(248, 360, 9), holes=HOLES, h=0.6, at=[0, 0, 0.9]),
    dict(xy=octagon(248, 360, 9), holes=[octagon(245, 357, 8.4)], h=82.5, at=[0, 0, 1.5]),
]
CASE += [
    dict(pts=slotted(y0 - 180, y1 - 180, z - 7, h), d=8, at=[s * 124, 0, 0], turn=90, cut=True)
    for s in (-1, 1)
    for z, h in VZ
    for y0, y1 in VY
]
# front and rear: separate panels stand between 17 mm wings; the dark joints are 0.5 mm grooves
CASE += [dict(box=[0.5, 1.6, 79], at=[s * 107, 180, 3.0], cut=True) for s in (-1, 1)]
# front, read on the wall laid flat from TQOFF: a hairline joint, in it a wider slit from 15.8 to 83.8 above the desk with short hooks at its ends,
# one long slit right under the plate, and the panel ends 1.1 above the wings
for s in (-1, 1):
    CASE += [
        dict(box=[0.25, 1.2, 82.8], at=[s * 107, -180, 1.2], cut=True),
        dict(box=[0.9, 3.4, 68.0], at=[s * 106.55, -180, 8.8], cut=True),
    ]
    CASE += [dict(box=[2.5, 3.4, 1.0], at=[s * 105.75, -180, z], cut=True) for z in (8.8, 75.8)] + [
        dict(box=[1.1, 3.4, 2.1], at=[s * 99.5, -180, 81.7], cut=True)
    ]
CASE += [dict(box=[200.1, 3.4, 0.5], at=[0, -180, 83.3], cut=True), dict(box=[213.8, 3.0, 1.1], at=[0, -180, 0], cut=True)]
# rear, read on the maker's rear picture laid flat: one slit under the plate and one near the lower edge, both with 2 mm hooks toward the panel
for z, zh in ((83.2, 81.7), (2.2, 2.2)):
    CASE += [dict(box=[209.0, 3.4, 0.5], at=[-0.4, 180, z], cut=True)] + [
        dict(box=[1.0, 3.4, 2.0], at=[-0.4 + s * 104.0, 180, zh], cut=True) for s in (-1, 1)
    ]
# the four corner walls run up to the top face beside the plate
for sx in (-1, 1):
    for sy in (-1, 1):
        q = [[124, 171], [115, 180], [113.6, 180], [113.6, 179.2], [123.2, 169.6], [124, 169.6]]
        q = [[sx * a, sy * b] for a, b in q]
        CASE += [dict(xy=q if sx * sy > 0 else q[::-1], h=2.0, at=[0, 0, 84.0])]
P.part(
    "case_tray",
    "Folded steel case: bottom, sides, cut corners and wings of the front and rear",
    "chassis",
    dict(w=W, d=D, h=pub(84.0, "G21", "86 less the 2.0 top plate; the four corner walls reach 86", 0.3)),
    dims=dict(
        corner_cut=CUT,
        wall_t=est(1.5, "the strip outside the plate at the cut corners is 1.4 to 1.6 wide", 0.4),
        bottom_edge_r=photo(2.0, "B11+B19", "soft bend round the underside", 0.7),
        wing_w=drw(17.0, "G14", "dark joint 17.0 from each end of the rear; the front the same on B08", 0.2),
        vent_slot_w=drw(62.0, "G21", "side drawing", 0.3),
        vent_slot_h=drw(2.0, "G21", "side drawing", 0.2),
        vent_z=[74.7, 69.9, 64.7],
        vent_y=[[31.7, 93.7], [266.0, 328.0]],
        bottom_hole_dia=photo(3.2, "B11", "round holes", 0.3),
        bottom_hole_pitch=photo(5.04, "B11", "17 holes", 0.05),
        bottom_hole_count=43,
        joint_w=photo(0.5, "B18", "dark joint beside the rear panel", 0.2),
        front_slit_x=photo(17.0, "TQOFF", "from each end, wall laid flat", 0.2),
        front_slit_w=photo(0.9, "TQOFF", "upright slit", 0.2),
        front_slit_z=[15.8, 83.8],
        front_hook=photo(2.5, "TQOFF", "short level hook at each end of the slit, 1.0 high", 0.3),
        front_top_slit_x=[24.0, 224.1],
        rear_slit_x=[19.1, 228.1],
        rear_slit_z=photo(9.5, "REAR", "lower slit; the upper one lies right under the plate at 90.4", 0.4),
        front_panel_step=photo(1.1, "TQOFF", "lower edge of the front panel above that of the wings", 0.3),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="underside of the case, 7 mm above the desk; x and y from the middle",
        c="drw",
        src="G21+B11",
        tol=0.3,
    ),
    material="folded steel sheet",
    colour="#17171a",
    finish="fine satin black, smooth",
    detail=[
        "All four upright corners are straight 45 degree cuts, 9 mm.",
        "At the cut corners the case wall runs up beside the top plate to the same level: from above you see a 1.5 mm strip with a dark line inside it.",
        "Three vent slots with round ends at each end of both sides, 62 x 2, near the top.",
        "The front panel and the rear panel stand between 17 mm wings; the joints are fine dark lines, on the front with a 0.9 mm open slit in each joint (15.8 to 83.8 above the desk, with short hooks toward the middle) and one long slit right under the plate; the rear panel has such a slit at its top and near its lower edge.",
        "Underside: 13 + 17 + 13 round holes near the right side, four small countersunk screws, one 3 mm hole for the hidden link switch (guide p.13: under the rear right foot, seen from below).",
    ],
    refs=[
        ("G21", "size, corners, vents, feet"),
        ("B09", "side with vents"),
        ("B10", "other side"),
        ("B08", "front wings and joints"),
        ("B11", "underside"),
        ("B19", "bottom bend and cut corner close up"),
        ("U03", "front of a used unit"),
    ],
    build=[
        "Octagon 248 x 360 with 9 mm cuts, pulled up 84 mm, hollow.",
        "Round the bottom edge 2 mm.",
        "Raise only the four corner walls by 2 mm.",
        "Cut the vent slots, the underside holes and the panel joints.",
        "The print of the front and both sides stays blank (brand).",
    ],
    unknown=["sheet thickness", "inside of the case"],
)
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=W, d=D, h=drw(2.0, "G14", "1.9 to 2.0 on the rear drawing", 0.15)),
    look=dict(type="plate"),
    dims=dict(
        corner_cut=photo(11.2, "TOP", "the plate is cut 1.6 mm further in than the case", 0.4),
        edge_r=photo(0.4, "B27", "soft edge", 0.2),
    ),
    profile=dict(kind="outline", xy=octagon(248, 360, 11.2), c="drw", src="G21+TOP", tol=0.3, base="1 = its own underside"),
    material="steel sheet, 2 mm",
    colour="#1f1f20",
    finish="black powder coat with a coarse, sparkling grain, satin; white and mid-grey screen print",
    detail=[
        "One flat plate over the whole unit, held by ten countersunk black Torx screws along its edge and the eight fader screws.",
        "The plate covers the front, rear and side walls; only at the cut corners the case shows beside it.",
    ],
    refs=[
        ("G6", "outline, openings and print"),
        ("TOP", "maker picture from above"),
        ("B22", "grain and print close up"),
        ("B27", "front edge of the plate"),
        ("U02", "used unit from above"),
    ],
    build=[
        "Octagon 248 x 360 x 2, corners cut 11.2.",
        "Cut every opening from assembly.json, countersink the screw holes.",
        "Screen print: words and scales white, frames and dotted lines mid-grey.",
    ],
)
FR = [
    [0, 1.6],
    [4.0, 1.6],
    [4.6, 1.0],
    [6.8, 1.0],
    [7.4, 2.6],
    [10.2, 2.6],
    [11.0, 0.9],
    [12.2, 0.2],
    [14.0, 0.0],
    [16.0, 0.3],
    [17.8, 1.6],
    [18.7, 3.6],
    [19.0, 7.0],
]
P.part(
    "foot",
    "Round rubber foot with a dished middle",
    "foot",
    dict(dia=drw(38.0, "G21+B11", "foot 38 wide", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        centre_dome_dia=photo(9.0, "B11+B19", "glossy black screw or rivet head in the middle", 1.0),
        dish_dia=photo(22.0, "B11+B19", "inner stepped dish", 1.0),
    ),
    profile=dict(
        kind="revolve",
        rz=FR,
        solids=[dict(rz=FR), dict(rz=[[0, 0.9], [2.4, 1.1], [4.2, 1.9], [4.4, 3.0], [0, 3.0]], colour="#060607")],
        base="desk",
        c="photo",
        src="B11+B19",
        tol=0.7,
    ),
    material="rubber",
    colour="#111113",
    finish="matt rubber, glossy black fixing",
    detail=["Fat round outer ring, inside it two shallow steps and a glossy domed fixing."],
    refs=[("G21", "7 high, 195 apart"), ("B11", "all four from below"), ("B19", "close up")],
    build=["Turn the outline.", "Set the glossy dome in the dish."],
    unknown=["exact depth of the dish"],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
CS = [[1.5, 0], [2.75, 1.25], [2.75, 1.65], [0, 1.65]]
screw = lambda rz, t, v, z: [dict(rz=rz), dict(xy=star(t, v), h=3, at=[0, 0, z], cut=True)]
P.part(
    "plate_screw",
    "Countersunk Torx screw of the top plate and the faders",
    "screw",
    dict(
        dia=photo(5.5, "TOP+B27", "head; the drawing shows the 5.8 edge of the countersink", 0.3),
        h=pub(1.65, "ISO81", "head height M3", 0.1),
    ),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=drw(5.8, "G6", "edge of the countersink", 0.15),
        torx_point_to_point=drw(2.8, "G6", "2.7 to 2.9", 0.15),
        sunk_below_plate=photo(0.3, "B22+B27", "just below the face", 0.2),
    ),
    profile=dict(
        kind="revolve", rz=CS, solids=screw(CS, 2.8, 2.0, 0.85), base="lowest point of the head", c="pub", src="ISO81", tol=0.15
    ),
    standard="screw_countersunk_torx_iso14581",
    material="steel",
    colour="#1a1a1c",
    finish="black, a little glossy",
    refs=[("G6", "eighteen places"), ("B22", "fader screws close up"), ("B27", "plate screw close up"), ("ISO81", "head sizes")],
    build=["Turn the head, cut the six-lobed socket.", "Sink it 0.3 below the plate in a countersink."],
)
PH = [[3.0, 0], [3.0, 1.1], [2.5, 1.8], [1.4, 2.25], [0, 2.4]]
P.part(
    "wing_screw",
    "Pan head Torx screw of the rear wings, bright",
    "screw",
    dict(dia=R_["wsa"].w, h=pub(2.4, "ISO83", "M3 head 2.26 to 2.4", 0.15)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.1)),
    profile=dict(kind="revolve", rz=PH, solids=screw(PH, 2.8, 2.0, 1.3), base="rear wall", c="drw", src="G14", tol=0.2),
    standard="screw_pan_torx_iso14583",
    material="steel, nickel or zinc plated",
    colour="#cfd1d3",
    finish="bright on real units; black on the maker's renders",
    refs=[("G14", "four places"), ("B18", "close up"), ("U07", "all four bright"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)
PB = [[2.6, 0], [2.6, 1.2], [2.0, 1.8], [1.0, 2.15], [0, 2.25]]
P.part(
    "socket_screw",
    "Pan head Torx screw of the XLR and RCA sockets, black",
    "screw",
    dict(dia=photo(5.2, "B17+B18", "about a quarter of the 22 mm XLR collar", 0.4), h=pub(2.25, "ISO83", "M3 head", 0.15)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.1)),
    profile=dict(kind="revolve", rz=PB, solids=screw(PB, 2.7, 1.9, 1.2), base="rear wall", c="photo", src="B18", tol=0.3),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#161618",
    finish="black, a little glossy",
    refs=[("B18", "four at the XLR sockets"), ("B17", "all eight"), ("ISO83", "head sizes")],
    build=["Turn the head, cut the socket."],
)
CB = [[1.4, 0], [2.4, 1.0], [2.4, 1.3], [0, 1.3]]
P.part(
    "bottom_screw",
    "Small countersunk Torx screw of the underside",
    "screw",
    dict(dia=photo(4.8, "B11+B19", "head", 0.5), h=est(1.3, "countersunk head of this size", 0.3)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=est(2.4, "T8 class", 0.4)),
    profile=dict(kind="revolve", rz=CB, solids=screw(CB, 2.4, 1.7, 0.6), base="underside", c="photo", src="B11", tol=0.4),
    material="steel",
    colour="#1a1a1c",
    finish="black",
    refs=[("B11", "four places"), ("B19", "one close up")],
    build=["Flush countersunk head."],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------
SOFT = "matt soft-touch black"


def knob_solids(body, disc, flutes, fw, z_fl, ptr, colour, disc_colour=None, extra=()):
    """turned body, flutes, top disc, pointer: over the top and down the side. ptr = (width, inner radius, top z, foot radius, foot z, body radius at the top)"""
    r_top = ptr[5]
    S = [dict(rz=body)]
    for a in flutes:
        x, y = turn([0, -(r_top + 0.55)], a)
        S += [dict(cyl=[fw, 30], at=[x, y, z_fl], cut=True)]
    S += [dict(rz=disc, **({"colour": disc_colour} if disc_colour else {}))] + list(extra)
    w, r0, zt, rf, zf, rt = ptr
    side = [
        [-r0, zt - 1.6],
        [-r0, zt],
        [-(rt - 0.3), zt - 0.1],
        [-(rt + 0.25), zt - 0.8],
        [-(rf + 0.3), zf],
        [-(rf - 0.8), zf],
        [-(rt - 0.9), zt - 1.6],
    ]
    return S + [dict(side=side, w=w, colour=colour)]


FL = [a for a in range(30, 360, 30)]
TICK = {}


def knob(id, name, size, dims, solids, rz, refs, **kw):
    if rz[-1][1] < float(size["h"]) - 0.05:  # the raised pointer is the highest point
        rz = rz[:-1] + [[0.7, rz[-1][1]], [0.7, float(size["h"])], [0, float(size["h"])]]
    P.part(
        id,
        name,
        "knob",
        size,
        dims=dims,
        profile=dict(kind="revolve", rz=rz, solids=solids, base="top face", c="drw", src="G14+G21", tol=0.3),
        material="plastic with a soft-touch skin",
        colour="#161617",
        finish=SOFT + ", satin top disc",
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "G6", "end marks at 150 degrees each side", 3)),
        refs=refs,
        **kw,
    )


SB = [[5.6, 1.0], [5.85, 1.3], [5.85, 2.2], [5.8, 6], [5.65, 11], [5.52, 14.2], [5.3, 14.75], [4.9, 15.0], [0, 15.0]]
SD = [[0, 14.9], [3.95, 14.9], [3.95, 15.2], [3.7, 15.45], [0, 15.5]]
for k, nm, col in (("w", "white", WHITE), ("r", "red", RED)):
    knob(
        "knob_tall_" + nm,
        f"Tall small knob, {nm} pointer",
        dict(
            dia=photo(11.8, "TQOFF+B25", "body at the foot; 11.7 on the rear drawing, 11.9 on the top drawing", 0.2),
            h=drw(16.8, "G14+G21", "pointer top 16.3 to 17.2; body rim 15.0", 0.4),
            top_dia=drw(11.0, "G14", "rim of the body", 0.2),
        ),
        dict(
            opening_dia=est(7.4, "clearance for an M7 bushing", 0.3),
            foot_above_plate=photo(1.0, "B16+B25", "thin dark gap; body starts at 1 to 2", 0.6),
            disc_dia=drw(7.9, "G14", "raised disc of the top", 0.2),
            pointer_w=photo(1.4, "TOP+B25", "pointer on the top", 0.2),
            flute_count=11,
            flute_w=est(2.0, "shallow flutes on B25", 0.6),
        ),
        knob_solids(SB, SD, FL, 2.0, 2.4, (1.4, 1.2, 16.8, 5.75, 1.6, 5.45), col),
        SB[:-1] + [[3.95, 15.0], [3.95, 15.2], [3.7, 15.45], [0, 15.5]],
        [
            ("B16", "tall and sunk knobs side by side"),
            ("B25", "close up"),
            ("B15", "whole row"),
            ("G14", "side outline"),
            ("TOP", "from above"),
            ("CMF", "maker close-up"),
        ],
        look=dict(
            type="knob",
            style=f"knob_pointer tall soft-touch {'red' if k == 'r' else 'white'}",
            body_color="#161617",
            cap_color="#1c1c1d",
            pointer_color=col,
        ),
        mount="push fit on a 6 mm shaft (est)",
        detail=[
            "Slim body, a little narrower at the top, with shallow flutes from the rim to the foot.",
            "Round disc on the top with a fine groove round it.",
            f"The {nm} pointer is a raised bar: it starts near the middle, stands 1.3 above the rim and runs down the whole side.",
        ],
        build=["Turn the outline.", "Cut the flutes.", "Set the raised pointer as one bent bar."],
        unknown=["shaft bore"],
    )
LOW = photo(
    8.6,
    "B01+B23",
    "pointer top; body rim 7.0 by ring sweeps on two solved pictures of a real unit; the guide draws the rim at 4.8 and the maker picture shows 5.0 to 5.5",
    0.6,
)
DZ = round(float(LOW) - 16.8, 2)
sink = lambda pts: [[q, round(z + DZ, 2)] for q, z in pts]
for nm, col in (("white", WHITE), ("red", RED)):
    S = (
        [dict(rz=sink(SB))]
        + [dict(cyl=[2.0, 30], at=turn([0, -6.0], a) + [2.4 + DZ], cut=True) for a in FL]
        + [dict(rz=sink(SD))]
    )
    S += [
        dict(
            side=[
                [-1.2, float(LOW) - 1.6],
                [-1.2, float(LOW)],
                [-5.15, float(LOW) - 0.1],
                [-5.7, float(LOW) - 0.8],
                [-6.05, 1.6 + DZ],
                [-4.95, 1.6 + DZ],
                [-4.55, float(LOW) - 1.6],
            ],
            w=1.4,
            colour=col,
        ),
        dict(rz=[[0, -10.9], [6.6, -10.9], [6.6, -10.5], [0, -10.5]], colour="#0a0a0a"),
    ]
    knob(
        "knob_sunk_" + nm,
        f"The same small knob sunk through a wide hole, {nm} pointer",
        dict(dia=photo(11.8, "TQOFF+B16", "same cap as the tall knob", 0.2), h=LOW, top_dia=drw(11.0, "G14", "rim", 0.2)),
        dict(
            opening_dia=photo(13.4, "TOP+B16", "hole in the plate, 13.2 to 13.6", 0.3),
            gap_w=photo(0.8, "TOP", "dark gap round the knob", 0.2),
            depth_below_plate=est(8.2, "tall cap 16.8 less the 8.6 that show", 1.0),
            disc_dia=drw(7.9, "G14", "raised disc", 0.2),
            pointer_w=photo(1.4, "TOP+B16", "pointer", 0.2),
        ),
        S,
        sink(SB[:-1]) + [[3.95, 15.0 + DZ], [3.95, 15.2 + DZ], [3.7, 15.45 + DZ], [0, 15.5 + DZ]],
        [
            ("B16", "two sunk white knobs beside a tall one"),
            ("B27", "sunk red knob of cue B"),
            ("B25", "sunk red knob of the master level"),
            ("G14", "low outline in the rear drawing"),
            ("TOP", "dark gap from above"),
        ],
        look=dict(
            type="knob", style=f"knob_pointer low soft-touch {nm}", body_color="#161617", cap_color="#1c1c1d", pointer_color=col
        ),
        same_as="knob_tall_" + nm,
        detail=[
            "Same cap as the tall knob, but it stands on a deeper pot: only the upper half shows above the plate.",
            "A dark ring of about 0.8 mm is open round it; in strong light the green or red board or LED light shows below.",
        ],
        build=["Reuse the tall knob, lower it by 8.2 mm.", "Cut a 13.4 mm hole in the plate."],
        unknown=["depth of the pot below the plate"],
    )
MB = [
    [7.3, 1.6],
    [7.8, 1.9],
    [7.83, 2.6],
    [7.7, 4.6],
    [7.2, 5.5],
    [6.0, 5.9],
    [5.55, 6.4],
    [5.45, 9],
    [5.25, 13],
    [5.1, 15.7],
    [4.9, 16.3],
    [4.4, 16.5],
    [0, 16.5],
]
knob(
    "knob_medium",
    "Medium knob with a wide foot and a white top: FREQ, CUT/BOOST, master EQ, HPF RES",
    dict(
        dia=drw(15.65, "G6", "foot; 15.6 to 16.4 on the rear drawing", 0.3),
        h=drw(18.1, "G14+G21", "pointer top 17.9 to 18.4; body rim 17.0 on the solved pictures B01 and B23", 0.4),
        top_dia=drw(10.2, "G14", "rim", 0.2),
    ),
    dict(
        opening_dia=est(7.4, "clearance for an M7 bushing", 0.3),
        foot_above_plate=drw(1.6, "G14", "gap under the foot 1.6 to 2.3", 0.4),
        body_dia=drw(10.8, "G14", "grip above the foot 11.0 to 10.2", 0.2),
        disc_dia=photo(7.9, "TOP+G14", "white disc", 0.2),
        pointer_w=photo(1.5, "TOP", "white pointer", 0.2),
    ),
    knob_solids(
        MB,
        [[0, 16.4], [3.95, 16.4], [3.95, 16.75], [3.7, 17.0], [0, 17.05]],
        FL,
        1.8,
        6.6,
        (1.5, 2.2, 18.1, 5.7, 5.7, 5.0),
        WHITE,
        "#eeeeec",
        [dict(box=[1.5, 2.6, 0.5], at=[0, -6.7, 5.45], colour=WHITE)],
    ),
    MB[:-1] + [[3.95, 16.75], [3.7, 17.0], [0, 17.05]],
    [
        ("CFIL", "maker close-up"),
        ("CEQ", "maker close-up of the master EQ"),
        ("B15", "three master EQ knobs"),
        ("G14", "side outline"),
        ("TOP", "from above"),
    ],
    look=dict(type="knob", style="knob_pointer white skirt", body_color="#161617", cap_color="#eeeeec", pointer_color=WHITE),
    mount="push fit on a 6 mm shaft (est)",
    detail=[
        "Wide round foot, slim fluted grip.",
        "White disc on the top; the white pointer joins it, runs over the rim and down to the foot.",
    ],
    build=["Turn the outline.", "Cut the flutes in the grip only.", "White disc and pointer as one piece."],
    unknown=["shaft bore"],
)
LB = [
    [8.7, 0.8],
    [9.3, 1.1],
    [9.33, 2.6],
    [9.1, 4.4],
    [8.4, 5.2],
    [7.7, 5.6],
    [7.5, 6.2],
    [7.4, 9],
    [7.25, 15.6],
    [7.2, 17.2],
    [6.9, 17.8],
    [0, 17.9],
]
knob(
    "knob_large",
    "Large knob with a wide foot, black top and white ring: all LPF and HPF",
    dict(
        dia=drw(18.65, "G6", "foot", 0.2),
        h=photo(
            18.7,
            "B01+B23",
            "pointer top; body rim 18.0 to 18.5 by ring sweeps on two solved pictures of a real unit, 17.0 on the maker picture, drawn 16.0; 111 published over all = 18.0",
            0.6,
        ),
        top_dia=drw(14.4, "G14", "rim", 0.2),
    ),
    dict(
        opening_dia=est(7.4, "clearance for an M7 bushing", 0.3),
        foot_above_plate=photo(0.8, "B25", "dark gap", 0.5),
        body_dia=drw(14.8, "G14", "grip 15.0 to 14.4", 0.2),
        ring_outer_dia=photo(13.0, "TOP+CFIL", "white ring", 0.3),
        ring_inner_dia=photo(11.0, "TOP+CFIL", "white ring", 0.3),
        disc_dia=drw(11.7, "G14", "raised disc", 0.3),
        pointer_w=photo(2.0, "TOP+B25", "white pointer", 0.2),
    ),
    knob_solids(
        LB,
        [[0, 17.8], [6.5, 17.8], [6.4, 18.25], [0, 18.3]],
        FL,
        2.4,
        6.0,
        (2.0, 5.6, 18.7, 7.65, 5.4, 7.2),
        WHITE,
        WHITE,
        [dict(cyl=[11.0, 0.6], at=[0, 0, 17.8], colour="#111112"), dict(box=[2.0, 2.0, 0.5], at=[0, -8.2, 5.1], colour=WHITE)],
    ),
    LB[:-1] + [[6.5, 17.8], [6.4, 18.25], [0, 18.3]],
    [
        ("B25", "close up"),
        ("CFIL", "maker close-up"),
        ("CMF", "maker close-up of the master filter"),
        ("G14", "side outline"),
        ("TOP", "from above"),
        ("B27", "HPF on the real unit"),
    ],
    look=dict(
        type="knob",
        style="knob_pointer ring skirt",
        body_color="#161617",
        cap_color="#111112",
        ring_color=WHITE,
        pointer_color=WHITE,
    ),
    mount="push fit on a 6 mm shaft (est)",
    detail=[
        "White ring round a flat black disc; the broad white pointer starts at the ring, bends over the rim and runs down over the foot.",
        "Wide flutes in the grip.",
    ],
    build=["Turn the outline.", "Cut the flutes.", "White ring, black disc, white pointer."],
    unknown=["shaft bore"],
)
DG = gear(2.75, 3.05, 18)
P.part(
    "knob_clear",
    "Clear ribbed shaft knob, lit from below: DRIVE and the light dimmer",
    "knob",
    dict(
        dia=drw(6.1, "G6", "ribs 5.85 to 6.2", 0.3),
        h=drw(
            6.0,
            "G21+B25",
            "5.9 to 6.0 on the side drawing, about 5.9 from the ellipses on the real unit B25; the maker picture TQOFF shows it at about 4.5",
            0.7,
        ),
    ),
    look=dict(type="knob", style="lit no_pointer clear", light="#ff2a2a", body_color="#8b8f83", cap_color="#9a9e92"),
    dims=dict(
        opening_dia=drw(7.0, "G6", "hole in the plate", 0.2),
        rib_count=est(18, "ribs counted on B25: 17 to 19", 2),
        rib_depth=photo(0.3, "B25", "sharp ribs", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=DG, h=10.0, at=[0, 0, -4.5], colour="#a9ab9f", alpha=0.75),
            dict(cyl=[4.6, 0.5], at=[0, 0, 5.5], colour="#c9cbc2", alpha=0.75),
        ],
        base="top face",
        c="drw",
        src="G6+G21",
        tol=0.4,
    ),
    light=dict(
        colour="#ff2a2a", where="off: clear, grey-green; DRIVE glows red with the drive level, the dimmer always glows red"
    ),
    material="clear plastic",
    colour="#a9ab9f",
    finish="clear, polished top face, sharp upright ribs",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "as the other knobs", 20)),
    refs=[
        ("B25", "drive knob lit, close up"),
        ("B15", "dimmer lit and drive knobs off"),
        ("CFIL", "maker close-up"),
        ("G6", "ribbed outline from above"),
        ("U02", "off"),
    ],
    detail=["No cap: the clear ribbed shaft itself is the knob. No pointer."],
    build=["Ribbed rod 6.1 wide through a 7 mm hole.", "Clear material with a red light below."],
)
P.part(
    "pot_nut",
    "Round nut under the seated knobs",
    "ring",
    dict(
        dia=drw(10.0, "G14", "narrow piece under the body", 0.6),
        h=drw(1.0, "G14", "drawn 1.6 to 2.3 high; the part that shows", 0.6),
    ),
    look=dict(type="ring"),
    dims=dict(bore=pub(7.0, "POT", "M7 bushing", 0.1)),
    profile=dict(kind="revolve", rz=ring(3.5, 5.0, 0, 1.0), base="top face", c="drw", src="G14", tol=0.6),
    standard="pot_9mm_m7",
    material="nickel-plated steel",
    colour="#6f7173",
    finish="in the shadow of the knob",
    refs=[("G14", "gap under each knob"), ("B25", "shadow under the trim knob"), ("POT", "bushing size")],
    build=["Flat ring."],
    unknown=["nut or washer: only its edge is drawn"],
)

# ---- 7. keys and lights ------------------------------------------------------------------------------------------------------
OPAL = "#e6e4e4"
MILK = "milky translucent plastic"
for id, nm, dia, op, hh, tag in (
    (
        "key_small",
        "Small milky push button",
        photo(6.0, "TOP+G6", "5.95 to 6.05", 0.2),
        6.6,
        photo(4.5, "TQOFF+B25", "ring sweep on the solved maker picture 4.5; about 4.3 from the ellipses on the real unit", 0.5),
        "small",
    ),
    (
        "key_big",
        "Big milky push button",
        photo(10.2, "TOP+G6", "10.05 to 10.3", 0.2),
        10.9,
        photo(
            3.3,
            "B22+TQOFF",
            "ring sweeps on two solved pictures: shoulder 2.2 (maker) and 3.0 (real unit), dome 3.0 and 3.6",
            0.5,
        ),
        "big",
    ),
):
    r, h = float(dia) / 2, float(hh)
    K = [[0, -3], [r, -3], [r, h - 0.9], [r - 0.25, h - 0.45], [r - 0.9, h - 0.15], [0.45 * r, h - 0.02], [0, h]]
    P.part(
        id,
        nm,
        "button",
        dict(dia=dia, h=hh),
        look=dict(type="button", style="opal lit_full round", shape="round", light="#ffffff", cap_color=OPAL, photo_color=OPAL),
        dims=dict(opening_dia=photo(op, "TOP+B27", "thin dark gap round the button", 0.3)),
        profile=dict(
            kind="revolve",
            rz=K,
            solids=[dict(rz=K, colour=OPAL, glow=0.15)],
            base="top face",
            c="photo",
            src="B16+B25+B27",
            tol=0.8,
        ),
        material=MILK,
        colour=OPAL,
        finish="satin, softly domed top",
        light=dict(
            colour="#ffffff",
            where="off: milky white; pressed: the whole button glows, red for the channel input on RIAA, pink-white to white for the others",
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(1.5, "latching push switch", 0.8), latching=True),
        refs=[
            ("B27" if tag == "big" else "B25", "close up"),
            ("B22" if tag == "big" else "B16", "close up"),
            ("CFAD" if tag == "big" else "CFIL", "maker close-up"),
            ("TOP", "from above, off"),
            ("B15", "lit"),
        ],
        detail=["Plain cylinder with a softly domed top, no print on it."],
        build=["Turn the outline.", "Whole body emissive when on."],
        unknown=["travel"],
    )
P.part(
    "led_3",
    "3 mm LED of the meters",
    "led",
    dict(
        dia=photo(3.0, "TOP+B22", "lens; the drawing shows the 3.3 to 3.7 hole", 0.2),
        h=photo(0.5, "B22+B27", "low dome just above the face", 0.3),
    ),
    look=dict(type="led", light="#ff3a1e", off_color="#4b4b4e"),
    dims=dict(opening_dia=drw(3.4, "G6", "hole", 0.2), pitch=drw(5.08, "G6", "ten in a row", 0.02)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2.5], [1.5, -2.5], [1.5, -0.1], [1.25, 0.3], [0.7, 0.47], [0, 0.5]], colour="#55555a", glow=0.0)],
        base="top face",
        c="photo",
        src="B22",
        tol=0.3,
    ),
    light=dict(colour="#ff3a1e", where="off: smoky grey; lit orange-red, PK white"),
    material="smoked clear epoxy",
    colour="#4b4b4e",
    finish="clear, smoky grey when off",
    refs=[("B22", "off, close up"), ("B27", "off, close up"), ("CFAD", "maker close-up"), ("TOPON", "lit"), ("G6", "places")],
    build=["3 mm dome in a 3.4 mm hole."],
)
J6 = [[3.3, -8], [4.25, -8], [4.25, 0.2], [4.2, 0.9], [3.9, 1.05], [3.55, 0.75], [3.3, 0.2], [3.3, -8]]
P.part(
    "phones_6_35",
    "6.35 mm headphone socket in the top plate",
    "socket",
    dict(dia=photo(10.4, "TOP+G6", "black collar", 0.2), h=photo(1.0, "B27", "chrome ring a little above the face", 0.4)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        opening_dia=drw(10.8, "G6", "hole", 0.2),
        ring_dia=drw(8.5, "G6", "bright ring", 0.2),
        bore_dia=photo(6.5, "B27+TOP", "dark hole", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(4.25, 5.2, -6, 0.55), colour="#101011"),
            dict(rz=J6, colour="#d6d3cc", metal=True),
            dict(cyl=[6.6, 0.4], at=[0, 0, -8], colour="#040404"),
        ],
        base="top face",
        c="photo",
        src="B27+G6",
        tol=0.3,
    ),
    standard="jack_6_35",
    material="nickel-plated ring, black plastic collar",
    colour="#d6d3cc ring, #101011 collar",
    finish="polished ring with a wide inner chamfer",
    refs=[("B27", "cue B close up"), ("CCUE", "cue A close up"), ("G6", "from above"), ("NMJ2", "same class of socket")],
    build=["Black collar flush in the hole.", "Bright ring with an inner chamfer, dark bore."],
    unknown=["body below the plate"],
)
J3 = [[1.95, -6], [2.95, -6], [2.95, 0.3], [2.75, 0.8], [2.35, 0.8], [1.95, 0.35], [1.95, -6]]
P.part(
    "jack_3_5",
    "3.5 mm socket in the top plate: CUE A, CUE B, RECORD OUT",
    "socket",
    dict(
        dia=photo(5.9, "TOP+G6", "bright ring, 6.0 to 6.1 with its edge", 0.2),
        h=photo(0.8, "B27", "ring a little above the face", 0.4),
    ),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=drw(6.3, "G6", "hole", 0.2), bore_dia=photo(3.9, "TOP+B27", "dark hole", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=J3, colour="#d6d3cc", metal=True), dict(cyl=[3.95, 0.3], at=[0, 0, -6], colour="#040404")],
        base="top face",
        c="photo",
        src="B27+G6",
        tol=0.3,
    ),
    standard="jack_3_5_thread_lumberg_1503_09",
    material="nickel-plated bush",
    colour="#d6d3cc",
    finish="polished",
    refs=[("B27", "cue B close up"), ("B25", "record out, blurred"), ("TOP", "three from above"), ("LUMB", "6 mm bush")],
    detail=["The guide draws RECORD OUT as a ribbed knob; every picture shows a 3.5 mm socket."],
    build=["Smooth ring, dark bore."],
)

# ---- 8. faders -------------------------------------------------------------------------------------------------------------
GAP = 2.1  # dark gap under the cap
WIDE = [[-5.7, 0], [5.7, 0], [5.65, 4.5], [5.45, 7.4], [4.7, 8.5], [-4.7, 8.5], [-5.45, 7.4], [-5.65, 4.5]]
SIDE = [
    [-11.75, 0],
    [11.75, 0],
    [11.72, 4],
    [11.6, 7.8],
    [11.1, 8.35],
    [9.9, 8.5],
    [8.7, 8.2],
    [7.0, 7.2],
    [4.8, 5.8],
    [2.4, 4.95],
    [0, 4.7],
    [-2.4, 4.95],
    [-4.8, 5.8],
    [-7.0, 7.2],
    [-8.7, 8.2],
    [-9.9, 8.5],
    [-11.1, 8.35],
    [-11.6, 7.8],
    [-11.72, 4],
]
waist = [
    [-5.7, -11.75],
    [5.7, -11.75],
    [5.7, -9.0],
    [5.45, -5.5],
    [5.3, 0],
    [5.45, 5.5],
    [5.7, 9.0],
    [5.7, 11.75],
    [-5.7, 11.75],
    [-5.7, 9.0],
    [-5.45, 5.5],
    [-5.3, 0],
    [-5.45, -5.5],
    [-5.7, -9.0],
]
up = lambda pts: [[a, round(b + GAP, 2)] for a, b in pts]
P.part(
    "fader_cap",
    "Saddle-shaped fader cap with a white line",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.4, "TOP+TQOFF", "11.6 seen from above, less the perspective; drawn 11.0", 0.3),
            d=photo(23.5, "TOP+B14", "23.3 on the maker picture, about 24 on the real unit; the guide draws it 26.3", 0.6),
            h=photo(
                10.6,
                "TQOFF+TQON+B22",
                "highest ends above the plate: the front wall runs from 2.1 to 9.9 on both solved maker pictures",
                0.4,
            ),
            color="#141415",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader", style="sculpted"),
    dims=dict(
        base_above_panel=photo(GAP, "TQOFF+TQON", "lower edge of the front wall", 0.3),
        waist_w=photo(10.6, "TOP", "narrowest place in the middle", 0.3),
        hollow_w=photo(9.4, "TOP", "finger hollow", 0.3),
        hollow_len=photo(18.0, "TOP", "finger hollow", 0.5),
        middle_h=photo(6.8, "TQOFF+TQON", "rims beside the hollow at the white line, above the plate", 0.3),
        hollow_sag=photo(0.7, "TQOFF+TQON", "the hollow is also bent across: its middle lies at 6.1", 0.2),
        line_w=photo(1.2, "TOP+G6", "1.0 to 1.25", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(side=up(SIDE), w=11.4, within=[dict(xy=waist, h=30, at=[0, 0, 0]), dict(pts=up(WIDE), d=30)], round=0.45),
            dict(box=[10.5, 1.2, 0.4], at=[0, 0, GAP + 4.35], colour=WHITE),
            dict(box=[0.3, 1.2, 4.6], at=[-5.2, 0, GAP + 0.1], colour=WHITE),
            dict(box=[0.3, 1.2, 4.6], at=[5.2, 0, GAP + 0.1], colour=WHITE),
        ],
        base="top face; the cap hangs 2.1 above it",
        c="photo",
        src="TQOFF+TOP+B22",
        tol=0.4,
    ),
    material="plastic",
    colour="#141415",
    finish="fine satin grain, the hollow a little glossier; white line over the top and down both long sides",
    motion=dict(kind="slide", travel_mm=pub(60, "GTXT", "60 mm faders", 1)),
    detail=[
        "Both ends are raised, the middle is a deep finger hollow with a flat rim to the left and right; the hollow is bent both ways: along the cap and, 0.7 deep, across it.",
        "Seen from above the long sides are drawn in at the middle.",
        "The end walls are flat and nearly upright.",
    ],
    refs=[
        ("B22", "four caps close up"),
        ("B27", "three caps close up"),
        ("CFAD", "maker close-up"),
        ("G6", "outline from above"),
        ("TOP", "from above"),
        ("B08", "from the front"),
    ],
    build=[
        "Loft the plan outline with its waist.",
        "Cut the saddle hollow.",
        "Round all edges 0.5.",
        "White line 1.2 wide let in over the top and both sides.",
    ],
    unknown=["inside of the cap"],
)
P.part(
    "fader_body",
    "Channel fader below the plate, seen through its slot",
    "other",
    dict(w=est(12, "60 mm class fader", 3), d=est(88, "its screws are 80 apart", 4), h=est(12, "60 mm class fader", 4)),
    look=dict(type="fader"),
    dims=dict(screw_spacing=T["ch1_fs2"].y - T["ch1_fs1"].y, travel=pub(60, "GTXT", "60 mm twin rail", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12, 86, 8], at=[0, 0, -12], colour="#0d0d0e"),
            dict(box=[4.0, 4.5, 7.5], at=[0, 0, -4.0], colour="#0d0d0e"),
        ],
        base="top face",
        c="est",
        src="G6",
        tol=3,
    ),
    material="black body and stem",
    colour="#0d0d0e",
    finish="black: nothing shines through the slot",
    refs=[("B22", "dark slots"), ("G6", "slot and screws"), ("TOP", "slots from above")],
    build=["Dark body 4 mm below the plate.", "Dark stem under the cap."],
    unknown=["maker, type and size of the hidden body"],
)

# ---- 9. rear pieces ----------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR male output, black plastic flange type",
    "socket",
    dict(dia=R_["xlr_l"].w, protrude=drw(3.0, "G21", "collar in the side drawing", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=drw(16.0, "G14", "inside of the collar", 0.2),
        pin_dia=pub(2.4, "NTKM", "scaled on the drawing", 0.1),
        pin_radius=drw(4.05, "G14", "pins 8.1 apart", 0.15),
        screw_dx=pub(19.8, "NTKX", "20.0 measured", 0.2),
        floor_depth=est(13, "usual cup depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.0, 2.6], [8.3, 3.0], [10.7, 3.0], [11.0, 2.7], [11.0, -12], [8.0, -12], [8.0, 2.6]], colour="#1b1b1d"),
            dict(cyl=[17, 1.0], at=[0, 0, -12], colour="#0c0c0d"),
        ]
        + [
            dict(cyl=[2.4, 11.5], at=[x, y, -11.5], bevel=0.7, colour="#d9b45a", metal=True)
            for x, y in ((0, -4.05), (4.0, 0), (0, 4.05))
        ]
        + [dict(box=[3.2, 1.6, 0.6], at=[-6.6, 0, -4], colour="#2c2c2e")],
        base="rear wall",
        c="drw",
        src="G14+G21",
        tol=0.3,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#1b1b1d",
    finish="satin",
    refs=[
        ("B18", "both close up"),
        ("G14", "from behind"),
        ("G21", "how far it stands out"),
        ("NTKM", "A series drawing"),
        ("U07", "used unit"),
    ],
    detail=["Turned by 90 degrees: the three pins stand to the right as seen from behind, one above, one below, one far right."],
    build=["Ring collar, cup, three gold pins."],
    unknown=["cup depth"],
)
P.part(
    "power_switch",
    "Rocker power switch with O and I",
    "switch",
    dict(
        w=drw(15.0, "G14", "flange", 0.2),
        hgt=drw(21.0, "G14", "flange", 0.2),
        protrude=drw(5.5, "G21", "high end of the rocker", 0.4),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(
        flange_t=drw(1.6, "G21", "flange", 0.3),
        rocker_w=drw(10.3, "G14", "barrel shape, 9 at the ends", 0.3),
        rocker_h=drw(17.2, "G14", "rocker", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.0], [0.6, 1.6]], w=15.0, d=21.0, r=0.8),
            dict(box=[10.8, 17.8, 4], at=[0, 0, 0.4], r=1.2, cut=True),
            dict(box=[10.8, 17.8, 0.4], at=[0, 0, 0.1], colour="#060606"),
            dict(
                side=[[-8.4, 0.5], [8.4, 0.5], [8.4, 2.0], [3.0, 2.6], [0, 3.1], [-4.0, 4.2], [-7.4, 5.5], [-8.4, 5.0]],
                w=9.8,
                round=0.4,
                colour="#1c1c1e",
            ),
            dict(rz=ring(1.35, 1.75, 0, 0.35), at=[0, -4.3, 4.05], colour=WHITE),
            dict(box=[0.55, 3.2, 0.3], at=[0, 4.6, 2.35], colour=WHITE),
        ],
        base="rear wall",
        c="drw",
        src="G14+G21",
        tol=0.4,
    ),
    standard="rocker_13x19",
    material="black nylon",
    colour="#1c1c1e",
    finish="fine satin",
    refs=[
        ("B18", "close up"),
        ("B17", "from behind"),
        ("G14", "outline"),
        ("G21", "from the side"),
        ("WROCK", "size class 15 x 21"),
    ],
    detail=["White O at the top, white I at the bottom, printed on the rocker. The upper end stands out: switched on."],
    motion=dict(kind="rock", axis="x", tilt_deg=drw(12, "G21", "as drawn from the side", 4)),
    build=["Bevelled frame, barrel-shaped rocker, white marks."],
)
for id, nm, ins in (
    ("rca_l", "RCA socket, gold, black insert (left)", "#141415"),
    ("rca_r", "RCA socket, gold, white insert (right)", "#ecebe6"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=R_["rca1l"].w, protrude=drw(6.6, "G21", "6.2 to 6.9", 0.5)),
        look=dict(type="socket", style="rca_gold"),
        dims=dict(
            barrel_dia=drw(8.2, "G14", "8.1 to 8.4", 0.2),
            pin_hole_dia=drw(3.4, "G14", "hole 3.1 to 3.5", 0.3),
            pitch=drw(14.0, "G14", "L above R", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.1, 5.25, 0, 0.9), colour="#121213"),
                dict(
                    rz=[[3.0, 6.2], [3.3, 6.6], [3.85, 6.6], [4.1, 6.3], [4.1, -1], [3.0, -1], [3.0, 6.2]],
                    colour="#d2ac55",
                    metal=True,
                ),
                dict(rz=ring(1.7, 3.0, -1, 5.6), colour=ins),
                dict(cyl=[3.4, 0.3], at=[0, 0, -1], colour="#060606"),
            ],
            base="rear wall",
            c="drw",
            src="G14+G21",
            tol=0.3,
        ),
        standard="rca_jack_gold",
        material="gold-plated sleeve, plastic insulator",
        colour=f"#d2ac55 sleeve, {ins} insulator",
        finish="polished gold",
        refs=[
            ("B17", "all eight"),
            ("U07", "used unit in daylight"),
            ("G14", "outline"),
            ("G21", "how far they stand out"),
            ("REAR", "maker picture"),
        ],
        build=["Black collar, gold sleeve 8.2 wide, insulator with a 3.4 hole."],
    )
GPK = gear(6.05, 6.3, 64)
P.part(
    "earth_post",
    "Earth post with a knurled head",
    "terminal",
    dict(
        dia=drw(12.4, "G21+G14", "11.7 inside the knurl to 12.4", 0.4),
        protrude=drw(8.5, "G21", "8.4 to 8.6; the piece that stands out furthest", 0.3),
    ),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(
        head_t=drw(3.0, "G21", "head from 5.5 to 8.5", 0.3),
        neck_dia=est(6.0, "narrow neck behind the head", 1.5),
        knurl_count=est(64, "fine straight knurl", 12),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 5.6], colour="#c9cbcd", metal=True),
            dict(xy=GPK, h=2.6, at=[0, 0, 5.5], colour="#d3d5d7", metal=True),
            dict(rz=[[0, 8.1], [6.0, 8.1], [5.6, 8.5], [0, 8.5]], colour="#dadcde", metal=True),
        ],
        base="rear wall",
        c="drw",
        src="G21+G14",
        tol=0.4,
    ),
    standard="ground_terminal_knurled",
    material="nickel-plated metal",
    colour="#d3d5d7",
    finish="bright, turned face, straight knurl on the rim",
    refs=[
        ("U07", "two bright heads"),
        ("B17", "from behind"),
        ("G14", "knurled outline"),
        ("G21", "from the side"),
        ("U02", "from above"),
    ],
    build=["Neck, knurled head, small bevel."],
)
P.part(
    "riaa_button",
    "Red RIAA push button",
    "button",
    dict(dia=drw(6.0, "G14", "button", 0.2), protrude=photo(2.5, "U07+B17", "stands a little out of the wall", 1.5)),
    look=dict(type="button", style="round unlit", shape="round", cap_color="#c81e24"),
    dims=dict(square_plunger=drw(3.5, "G14", "one of the two is drawn with its square plunger", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2], [2.9, -2], [2.9, 2.2], [2.6, 2.5], [0, 2.5]], colour="#c81e24")],
        base="rear wall",
        c="photo",
        src="G14+U07",
        tol=1.0,
    ),
    material="plastic",
    colour="#c81e24",
    finish="satin red",
    motion=dict(kind="press", axis="y", travel_mm=est(2, "latching push switch", 1), latching=True),
    refs=[("U07", "two red buttons"), ("B17", "from behind"), ("G14", "outline")],
    build=["Red cylinder 6 wide."],
    unknown=["how far it stands out"],
)
TAPER = lambda w, h, t: [
    [-w / 2, -h / 2 + 1],
    [-w / 2 + 1, -h / 2 + 0.2],
    [w / 2 - 1, -h / 2 + t],
    [w / 2, -h / 2 + t + 1],
    [w / 2, h / 2 - t - 1],
    [w / 2 - 1, h / 2 - t],
    [-w / 2 + 1, h / 2 - 0.2],
    [-w / 2, h / 2 - 1],
]


def dsub(id, nm, hh, n, male, z_long, refs, **kw):
    """upright D-sub; the longer row stands to the left as seen from behind"""
    a, b = (n + 1) // 2, n // 2
    pins = [(-1.42, (k - (a - 1) / 2) * 2.76) for k in range(a)] + [(1.42, (k - (b - 1) / 2) * 2.76) for k in range(b)]
    S = [
        dict(xy=TAPER(10.7, hh, 1.4), h=0.9, colour="#b9babb", metal=True),
        dict(xy=TAPER(8.7, hh - 2.9, 1.3), holes=[TAPER(7.7, hh - 3.9, 1.3)], h=5.6, colour="#c6c7c8", metal=True),
    ]
    S += [dict(xy=TAPER(7.7, hh - 3.9, 1.3), h=1.2 if male else 5.3, colour="#111112")]
    S += [
        (
            dict(cyl=[1.0, 4.0], at=[x, round(y, 2), 1.0], colour="#d9b45a", metal=True)
            if male
            else dict(cyl=[1.3, 0.12], at=[x, round(y, 2), 5.25], colour="#c9a552", metal=True)
        )
        for x, y in pins
    ]
    P.part(
        id,
        nm,
        "socket",
        dict(
            w=drw(10.7, "G14", "flange", 0.2),
            hgt=drw(hh, "G14", "outer edge", 0.3),
            protrude=est(5.6, "standard shell; the side drawing shows only 3.5", 1.0),
        ),
        look=dict(type="socket", style="de9" if n == 9 else "db25", contacts=n),
        dims=dict(pin_pitch=drw(2.76, "G14", "2.74 to 2.77", 0.03), row_distance=drw(2.84, "G14", "two rows", 0.1), contacts=n),
        profile=dict(kind="solids", solids=S, base="rear wall", c="drw", src="G14", tol=0.5),
        material="nickel-plated steel shell, black insulator",
        colour="#c6c7c8 shell, #111112 insulator",
        finish="satin nickel",
        refs=refs,
        build=["Flange, D-shaped shell, black insert with two rows of contacts."],
        **kw,
    )


dsub(
    "de9_male",
    "D-sub 9 plug with pins: LINK",
    20.3,
    9,
    True,
    0,
    [("B17", "both"), ("U07", "used unit"), ("G14", "outline and pins"), ("REAR", "maker picture")],
    standard="dsub_9_male",
)
dsub(
    "db25_female",
    "D-sub 25 socket: DSUB IN and OUT",
    42.3,
    25,
    False,
    0,
    [("B17", "both"), ("U07", "used unit"), ("G14", "outline and contacts"), ("DSUB", "screw distance")],
    standard="dsub_25_female",
)
P.part(
    "dsub_post",
    "Hexagon post of the D-sub sockets",
    "screw",
    dict(dia=drw(5.5, "G14", "hexagon 4.8 to 5.6", 0.3), h=photo(4.0, "U07+B17", "short post", 1.5)),
    look=dict(type="screw"),
    dims=dict(thread_hole=drw(3.0, "G14", "hole 2.9 to 3.1", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexa(4.8), h=4.0),
            dict(cyl=[2.9, 8], at=[0, 0, 0.8], cut=True),
            dict(cyl=[2.9, 0.2], at=[0, 0, 0.8], colour="#1a1a1a"),
        ],
        base="rear wall",
        c="drw",
        src="G14",
        tol=0.6,
    ),
    standard="dsub_hex_standoff_unc_4_40",
    material="nickel-plated steel",
    colour="#c4c5c6",
    finish="bright",
    refs=[("B17", "eight"), ("U07", "eight"), ("G14", "outline"), ("DSUB", "distance")],
    build=["Hexagon with a threaded hole."],
    unknown=["length"],
)
P.part(
    "jack_6_35",
    "6.35 mm socket with a hexagon nut",
    "socket",
    dict(dia=drw(13.9, "G14", "corners of the nut", 0.3), protrude=drw(6.9, "G21", "bush in the side drawing", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        nut_af=drw(12.0, "G14", "across flats", 0.3),
        nut_t=drw(2.4, "G21", "nut with its washer", 0.4),
        bush_dia=drw(9.0, "G21+G14", "8.9 to 10.0", 0.5),
        bore_dia=drw(6.5, "G14", "hole", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[12.9, 0.7], colour="#b9b8b5", metal=True),
            dict(xy=hexa(12.0, 13), h=2.0, at=[0, 0, 0.6], colour="#c9c7c2", metal=True),
            dict(
                rz=[[3.3, -4], [4.6, -4], [4.6, 5.9], [4.75, 6.1], [4.75, 6.7], [4.5, 6.9], [3.9, 6.9], [3.3, 6.3], [3.3, -4]],
                colour="#d8d5ce",
                metal=True,
            ),
            dict(cyl=[6.6, 0.3], at=[0, 0, -4], colour="#050505"),
        ],
        base="rear wall",
        c="drw",
        src="G14+G21",
        tol=0.4,
    ),
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    material="nickel-plated bush and nut",
    colour="#d8d5ce",
    finish="polished nickel",
    refs=[
        ("B19", "close up from the side"),
        ("B17", "all ten"),
        ("G14", "outline"),
        ("G21", "how far it stands out"),
        ("NMJ2", "nut of this class"),
    ],
    build=["Washer, hexagon nut (each turned as it was tightened), bush with a rim and a chamfer."],
)
P.part(
    "psu_socket",
    "4-pole locking supply socket, 24 V",
    "socket",
    dict(dia=R_["psu"].w, protrude=photo(1.5, "B17+B18", "low rim", 0.8)),
    look=dict(type="socket", style="locking_psu din"),
    dims=dict(bore_dia=drw(10.2, "G14", "inside of the shell", 0.4), insert_w=drw(8.4, "G14", "keyed black insert", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(5.9, 7.0, 0, 1.5), colour="#141415"),
            dict(rz=ring(5.2, 5.9, -6, 1.3), colour="#8f8f8d", metal=True),
            dict(cyl=[10.6, 1], at=[0, 0, -5.5], colour="#0a0a0a"),
            dict(
                xy=[[-3.6, -4.2], [3.6, -4.2], [4.2, -3.2], [4.2, 3.2], [3.6, 4.2], [-3.6, 4.2], [-4.2, 3.4], [-4.2, -3.4]],
                h=5.6,
                at=[0, 0, -5],
                colour="#1a1a1b",
            ),
        ]
        + [dict(cyl=[q, 2.0], at=[x, y, -0.6], cut=True) for x, y, q in ((-1.6, -2.7, 1.9), (1.5, -1.4, 2.4), (-0.8, 1.3, 2.4))]
        + [dict(box=[2.6, 1.0, 2], at=[0, s * 4.0, -0.6], cut=True) for s in (-1, 1)],
        base="rear wall",
        c="drw",
        src="G14+B17",
        tol=0.5,
    ),
    standard="din_4_locking_power",
    material="black plastic, steel shell",
    colour="#141415",
    finish="satin",
    refs=[("B17", "from behind"), ("B18", "with the plug in"), ("G14", "outline"), ("GPSU", "supply")],
    detail=[
        "Bright inner shell with a keyed black insert and three holes; the fourth pole is not used (printed diagram: NC, minus, plus)."
    ],
    build=["Black rim, bright shell, keyed insert with three holes."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=drw(24.0, "G14", "x 204.0 to 228.0", 0.2),
        hgt=drw(4.8, "G14", "z 11.4 to 16.2", 0.2),
        protrude=est(0.1, "paper label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(0.6, "B18", "corner", 0.3)),
    material="white foil",
    colour="#f4f4f2",
    finish="satin; leave it blank",
    refs=[("B18", "close up"), ("G14", "place"), ("U07", "used unit")],
    build=["Thin white plate, no number."],
)
P.part(
    "rohs_sticker",
    "Round sticker, white with an orange ring",
    "label",
    dict(dia=photo(9.6, "B17+B18", "about 0.44 of the XLR collar", 0.6), protrude=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    dims=dict(ring_outer_dia=photo(7.4, "B18", "orange ring", 0.6)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[9.6, 0.08], colour="#f3f3f1"), dict(rz=ring(2.6, 3.6, 0, 0.1), colour="#ee7a1e")],
        base="rear wall",
        c="photo",
        src="B18",
        tol=0.5,
    ),
    material="white foil",
    colour="#f3f3f1",
    finish="satin",
    refs=[("B17", "place"), ("B18", "close up")],
    detail=["Only on the unit tested by bonedo (China RoHS mark). The used unit has a white safety mark printed there instead."],
    build=["White disc with an orange ring; figures optional."],
)
P.part(
    "power_supply",
    "External supply 24 V (in the box)",
    "other",
    dict(
        w=est(125, "desktop supply, seen on the test photo beside its lead", 25),
        d=est(52, "the same", 12),
        h=est(32, "the same", 8),
    ),
    look=dict(type="psu"),
    material="black plastic",
    colour="#161617",
    finish="fine texture, soft edges",
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2, 0], [0, 2], [0, 30], [2, 32]], w=125, d=52, r=5)],
        base="desk",
        c="est",
        src="B07",
        tol=25,
    ),
    refs=[("B07", "supply and mains lead"), ("GPSU", "what it delivers")],
    build=["Plain rounded box; left off in the normal view."],
    unknown=["true size"],
)

# ---- 10. places: case, screws -------------------------------------------------------------------------------------------------
P.place("case_tray", "body", 124.0, 180.0, FOOT)
P.place("top_cover", "cover", 124.0, 180.0, H - 2.0)
for a, x in (("l", 26.8), ("r", 221.2)):
    for b, y in (("rear", 49.1), ("front", 310.9)):
        P.place("foot", f"foot_{a}_{b}", drw(x, "G21", "foot centre", 0.4), drw(y, "G21", "foot centre", 0.4), 0, parent="body")
SZ = float(H) - 0.3 - 1.65
for i in range(10):
    P.place("plate_screw", f"plate_screw_{i + 1}", T[f"ps{i}"].x, T[f"ps{i}"].y, SZ, face="top", parent="cover")
for c in range(1, 5):
    for k, n in ((1, "rear"), (2, "front")):
        P.place("plate_screw", f"fader_{c}_screw_{n}", T[f"ch{c}_fs{k}"].x, T[f"ch{c}_fs{k}"].y, SZ, face="top", parent="cover")
for k in "abcd":
    P.place("wing_screw", "wing_screw_" + k, R_["ws" + k].x, 0, R_["ws" + k].z, face="rear", parent="body")
XS = lambda s, dx, dz: (R_[s].x + dx, R_[s].z + dz)
for s, n in (("xlr_l", "l"), ("xlr_r", "r")):
    for j, (dx, dz) in enumerate(((-10.0, 10.0), (10.0, -10.0))):
        x, z = XS(s, dx, dz)
        P.place("socket_screw", f"xlr_{n}_screw_{j + 1}", x, 0, z, face="rear", parent="body")
for c in range(1, 5):
    P.place("socket_screw", f"rca_{c}_screw", R_[f"rs{c}"].x, 0, R_[f"rs{c}"].z, face="rear", parent="body")
for j, (x, y) in enumerate(((193.0, 74.7), (193.0, 44.6), (191.6, 7.7), (56.2, 7.2))):
    P.place(
        "bottom_screw",
        f"bottom_screw_{j + 1}",
        photo(x, "B11", "head centre", 0.6),
        photo(y, "B11", "head centre", 0.6),
        float(FOOT) + 1.3,
        face="bottom",
        parent="body",
    )
P.place("power_supply", "power_supply", 124.0, -90.0, 0, shown=False)

# ---- 11. places: top controls -------------------------------------------------------------------------------------------------
NUT = []


def kn(part, id, s, g, name, label, scale, **kw):
    at = T[s] if isinstance(s, str) else s
    P.put(part, id, at, g, name, label=label, scale=dict(kind=scale, from_deg=-150, to_deg=150), **kw)
    if "sunk" not in part and part != "knob_clear":
        P.place(
            "pot_nut",
            id + "_nut",
            at.x if isinstance(s, str) else at[0],
            at.y if isinstance(s, str) else at[1],
            H,
            face="top",
            parent="cover",
        )


for c in range(1, 5):
    q, g, N = f"ch{c}_", f"channel_{c}", f"Channel {c} "
    kn("knob_tall_white", f"ch{c}.aux1", q + "aux1", g, N + "aux 1 send", "AUX 1", "small ticks")
    kn("knob_tall_white", f"ch{c}.aux2", q + "aux2", g, N + "aux 2 send", "AUX 2", "small ticks")
    P.put("key_small", f"ch{c}.pre", T[q + "pre"], g, N + "aux pre fade", label="PRE FADE")
    kn("knob_tall_red", f"ch{c}.trim", q + "trim", g, N + "trim", "TRIM", "small ticks")
    P.put(
        "key_small",
        f"ch{c}.input",
        T[q + "line"],
        g,
        N + ("line / phono / D-sub" if c in (2, 3) else "line / D-sub"),
        label="LINE/ PHONO/ DSUB" if c in (2, 3) else "LINE/ DSUB",
    )
    P.put("knob_clear", f"ch{c}.drive", T[q + "drive"], g, N + "drive", label="DRIVE")
    kn("knob_large", f"ch{c}.lpf", q + "lpf", g, N + "contour low pass", "LPF", "growing ticks")
    kn("knob_medium", f"ch{c}.freq", q + "freq", g, N + "sculpt frequency", "FREQ", "even ticks")
    kn("knob_medium", f"ch{c}.cut", q + "cut", g, N + "sculpt cut / boost", "CUT / BOOST", "growing ticks")
    kn("knob_large", f"ch{c}.hpf", q + "hpf", g, N + "contour high pass", "HPF", "shrinking ticks")
    P.put("key_big", f"ch{c}.filter", T[q + "filter"], g, N + "to master filter", side_label="FILTER")
    P.put("key_big", f"ch{c}.cue_a", T[q + "cuea"], g, N + "cue A", side_label="CUE A")
    P.put("key_big", f"ch{c}.cue_b", T[q + "cueb"], g, N + "cue B", side_label="CUE B")
LV = ["PK", "+9", "+6", "+3", "0", "-3", "-6", "-9", "-12", "-25"]
for c in range(1, 5):
    for k in range(10):
        P.put(
            "led_3",
            f"ch{c}.led{k}",
            T[f"ch{c}_led{k}"],
            f"channel_{c}",
            f"Channel {c} meter {LV[k]}",
            light="#ffffff" if k == 0 else "#ff3a1e",
        )
for s in "lr":
    for k in range(10):
        P.put(
            "led_3",
            f"master.{s}{k}",
            T[f"m_{s}{k}"],
            "master",
            f"Master meter {'left' if s == 'l' else 'right'} {LV[k]}",
            light="#ffffff" if k == 0 else "#ff3a1e",
        )
for n in (1, 2):
    for k, v in enumerate(("PK", "+6", "0", "-15")):
        P.put(
            "led_3",
            f"return{n}.led{k}",
            T[f"ret{n}_led{k}"],
            f"return_{n}",
            f"Return {n} meter {v}",
            light="#ffffff" if k == 0 else "#ff3a1e",
        )
    kn(
        "knob_tall_red",
        f"return{n}.trim",
        f"ret{n}_trim",
        f"return_{n}",
        f"Return {n} trim",
        "TRIM",
        "small ticks with a DRIVE bracket",
    )
    kn("knob_tall_white", f"return{n}.level", f"ret{n}_level", f"return_{n}", f"Return {n} level", "LEVEL", "small ticks")
    P.put("key_small", f"return{n}.cue", T[f"ret{n}_cue"], f"return_{n}", f"Return {n} cue", side_label="CUE")
P.put("key_small", "returns.lowcut", T["ret_lowcut"], "returns", "Return 1-2 low cut", side_label="RETURN 1-2 LOW CUT")
P.put(
    "key_big",
    "returns.filter",
    T["ret_filter"],
    "returns",
    "Return 1-2 to master filter",
    side_label="RETURN 1-2 TO MASTER FILTER",
)
kn("knob_medium", "mfilter.res", "m_res", "master_filter", "Master high pass resonance", "HPF RES", "growing ticks")
kn("knob_large", "mfilter.lpf", "m_lpf", "master_filter", "Master low pass", "LPF", "growing ticks")
kn("knob_large", "mfilter.hpf", "m_hpf", "master_filter", "Master high pass", "HPF", "shrinking ticks")
P.put("key_big", "mfilter.on", T["filter_on"], "master_filter", "Master filter on", side_label="MASTER FILTER ON")
kn("knob_sunk_red", "master.level", "master_level", "master", "Master level", "LEVEL", "long ticks")
kn("knob_medium", "master.eq_hf", "eq_hf", "master", "Master EQ high", "EQ HF", "growing ticks")
kn("knob_medium", "master.eq_mf", "eq_mf", "master", "Master EQ mid", "EQ MF", "growing ticks")
kn("knob_medium", "master.eq_lf", "eq_lf", "master", "Master EQ low", "EQ LF", "growing ticks")
P.put(
    "key_big",
    "master.eq_on",
    (photo(209.7, "TOP+TOPON", "not in the guide drawing", 0.3), photo(194.7, "TOP+TOPON", "not in the guide drawing", 0.3)),
    "master",
    "Master EQ on",
    side_label="EQ ON",
)
P.put(
    "knob_clear",
    "light.dimmer",
    (photo(187.2, "TOP+B15", "not in the guide drawing", 0.4), photo(21.5, "TOP+B15", "not in the guide drawing", 0.4)),
    "channel_4",
    "LED brightness",
)
P.put("jack_3_5", "master.record_out", T["rec_out"], "master", "Record out 3.5 mm", label="RECORD OUT")
kn("knob_sunk_white", "booth.eq_hf", "booth_hf", "booth", "Booth EQ high", "EQ HF", "ticks thickest at 0")
kn("knob_sunk_white", "booth.eq_lf", "booth_lf", "booth", "Booth EQ low", "EQ LF", "ticks thickest at 0")
kn("knob_tall_red", "booth.level", "booth_level", "booth", "Booth level", "LEVEL", "small ticks")
P.put("key_small", "cue_a.split", T["split"], "cue_a", "Split cue", side_label="SPLIT CUE")
kn("knob_sunk_red", "cue_a.source", "source", "cue_a", "Cue A source: cue to mix", "SOURCE", "long ticks")
kn("knob_tall_red", "cue_a.level", "cuea_level", "cue_a", "Cue A level", "LEVEL", "small ticks")
kn("knob_sunk_red", "cue_b.level", "cueb_level", "cue_b", "Cue B level", "LEVEL", "long ticks")
P.put("phones_6_35", "cue_a.phones_6_35", T["cuea_63"], "cue_a", "Headphones A 6.35 mm", label="CUE A")
P.put("jack_3_5", "cue_a.phones_3_5", T["cuea_35"], "cue_a", "Headphones A 3.5 mm")
P.put("phones_6_35", "cue_b.phones_6_35", T["cueb_63"], "cue_b", "Headphones B 6.35 mm", label="CUE B")
P.put("jack_3_5", "cue_b.phones_3_5", T["cueb_35"], "cue_b", "Headphones B 3.5 mm")
for c in range(1, 5):
    s = T[f"ch{c}_slot"]
    P.put(
        "fader_cap",
        f"ch{c}.fader",
        (s.x, photo(296.6, "TOP", "where the caps rest on the maker picture; the travel runs from about 281 to 327", 0.5)),
        f"channel_{c}",
        f"Channel {c} fader",
        slot=dict(
            x=s.x,
            y0=drw(267.9, "G6", "slot", 0.15),
            y1=drw(339.9, "G6", "slot", 0.15),
            w=drw(3.0, "G6", "2.7 to 3.3; 2.9 on the picture", 0.2),
        ),
    )
    P.place("fader_body", f"ch{c}.fader_body", s.x, 303.9, H, parent="cover")

# ---- 12. places: rear -----------------------------------------------------------------------------------------------------------
P.put("xlr_male", "rear.master_l", R_["xlr_l"], "rear", "Master out left", face="rear", label="L")
P.put("xlr_male", "rear.master_r", R_["xlr_r"], "rear", "Master out right", face="rear", label="R")
P.put("power_switch", "rear.power", R_["switch"], "rear", "Power", face="rear", label="POWER")
for c in range(1, 5):
    P.put("rca_l", f"rear.ch{c}_l", R_[f"rca{c}l"], "rear", f"Channel {c} in, left", face="rear")
    P.put("rca_r", f"rear.ch{c}_r", R_[f"rca{c}r"], "rear", f"Channel {c} in, right", face="rear")
for c in (2, 3):
    P.put("earth_post", f"rear.earth_{c}", R_[f"gnd{c}"], "rear", f"Earth, channel {c}", face="rear")
    P.put("riaa_button", f"rear.riaa_{c}", R_[f"riaa{c}"], "rear", f"RIAA on, channel {c}", face="rear")
for id, s, part, n, half, mid in (
    ("link_in", "de9_in", "de9_male", "Link in", 12.5, 28.5),
    ("link_out", "de9_out", "de9_male", "Link out", 12.5, 28.5),
    ("dsub_in", "db25_in", "db25_female", "D-sub in", 23.5, 39.5),
    ("dsub_out", "db25_out", "db25_female", "D-sub out", 23.5, 39.5),
):
    x = R_[s].x
    P.put(part, "rear." + id, (x, drw(mid, "G14", "middle", 0.2)), "rear", n, face="rear")
    for e, t in ((1, "top"), (-1, "bottom")):
        P.place("dsub_post", f"post_{id}_{t}", x, 0, drw(mid + e * half, "G14", "post", 0.2), face="rear", parent="rear." + id)
for id, x, z, n in (
    ("booth_l", 134.5, 38.5, "Booth out left"),
    ("booth_r", 134.5, 22.0, "Booth out right"),
    ("aux2_l", 98.5, 38.5, "Aux 2 out left"),
    ("aux2_r", 98.5, 22.0, "Aux 2 out right"),
    ("aux1_l", 62.5, 38.5, "Aux 1 out left"),
    ("aux1_r", 62.5, 22.0, "Aux 1 out right"),
    ("return1_l", 26.55, 71.5, "Return 1 in left"),
    ("return1_r", 26.55, 55.0, "Return 1 in right"),
    ("return2_l", 26.55, 38.5, "Return 2 in left"),
    ("return2_r", 26.55, 22.0, "Return 2 in right"),
):
    P.put("jack_6_35", "rear." + id, (drw(x, "G14", "bush", 0.15), drw(z, "G14", "bush", 0.15)), "rear", n, face="rear")
P.put("psu_socket", "rear.psu", R_["psu"], "rear", "Supply 24 V", face="rear", label="PSU")
P.put(
    "serial_label",
    "rear.serial",
    (drw(216.0, "G14", None, 0.2), drw(13.8, "G14", None, 0.2)),
    "rear",
    "Serial number label",
    face="rear",
)
P.put(
    "rohs_sticker",
    "rear.sticker",
    (
        photo(192.2, "B17", "between the rocker and the supply socket", 1.5),
        photo(37.5, "B17", "between the rocker and the supply socket", 1.5),
    ),
    "rear",
    "Round sticker",
    face="rear",
)

# ---- 13. printing on the top ----------------------------------------------------------------------------------------------------
box = lambda *ids: [
    min(WT[i][0] for i in ids),
    min(WT[i][1] for i in ids),
    max(WT[i][2] for i in ids),
    max(WT[i][3] for i in ids),
]


def say(word, *ids, color=WHITE, **kw):
    b = box(*ids)
    P.text(word, b, src="G6", color=color, **kw)


for w, ids in {
    "RETURN 1": [(3, 4)],
    "RETURN 2": [(168, 169)],
    "MASTER FILTER": [(287, 288)],
    "MASTER": [(2,), (272,), (492,)],
    "BOOTH": [(301,)],
    "AUX": [(5,), (6,), (7,), (8,)],
    "RECORD": [(9,)],
    "OUT": [(10,)],
    "LEFT": [(21,)],
    "RIGHT": [(22,)],
    "TRIM": [(20,), (113,), (114,), (115,), (116,), (175,)],
    "CUE": [(49,), (196,), (340,), (341,), (342,), (343,), (377,), (378,), (379,), (380,), (462,), (577,), (647,), (682,)],
    "DRIVE": [(37,), (183,), (158,), (159,), (160,), (161,)],
    "1": [(12,), (14,), (16,), (18,)],
    "2": [(65,), (67,), (69,), (71,)],
    "OFF": [
        (36,),
        (38,),
        (40,),
        (42,),
        (44,),
        (85,),
        (87,),
        (89,),
        (91,),
        (128,),
        (145,),
        (147,),
        (149,),
        (151,),
        (162,),
        (416,),
        (661,),
        (668,),
    ],
    "+12": [(39,), (41,), (43,), (45,), (86,), (88,), (90,), (92,)],
    "PRE": [(50,), (51,), (52,), (53,)],
    "FADE": [(57,), (58,), (59,), (60,)],
    "RED = RIAA": [(99, 100), (101, 102)],
    "-6": [(118,), (119,), (120,), (121,), (81,)],
    "+10": [(146,), (148,), (150,), (152,), (325,), (372,)],
    "-10": [(323,), (371,)],
    "LINE/": [(131,), (133,), (135,), (136,)],
    "DSUB": [(130,), (140,), (141,), (137,)],
    "PHONO/": [(132,), (134,)],
    "CONTOUR": [(164,), (165,), (166,), (167,), (289,), (290,), (291,), (292,)],
    "LPF": [(171,), (172,), (173,), (174,), (326,)],
    "HPF": [(294,), (295,), (296,), (297,), (293,), (406,)],
    "RES": [(300,)],
    "MIN": [(309,)],
    "MAX": [(310,)],
    "500Hz": [(184,), (186,), (188,), (190,), (369,)],
    "1kHz": [(197,), (199,), (201,), (203,), (311,), (312,), (313,), (314,), (453,)],
    "SCULPT": [(192,), (193,), (194,), (195,)],
    "FREQ": [(198,), (200,), (202,), (204,)],
    "3.5kHz": [(224,), (227,), (230,), (233,)],
    "70Hz": [(242,), (244,), (246,), (248,)],
    "7kHz": [(243,), (245,), (247,), (249,)],
    "CUT /": [(251,), (253,), (255,), (257,)],
    "BOOST": [(259,), (260,), (261,), (262,)],
    "-20": [(276,), (278,), (280,), (282,), (205,), (263,), (285,)],
    "+8": [(277,), (279,), (281,), (283,)],
    "+6": [(206,), (265,), (286,), (155,), (78,), (221,), (47,), (479,), (481,), (483,), (485,)],
    "LEVEL": [(112,), (258,), (125,), (376,), (603,), (584,)],
    "RETURN": [(144,), (270,)],
    "1-2 LOW": [(156, 157)],
    "CUT": [(163,)],
    "1-2 TO": [(273, 274)],
    "FILTER": [(284,), (500,), (327,), (328,), (329,), (330,)],
    "ON": [(517,)],
    "EQ HF": [(180, 181), (305, 306)],
    "EQ MF": [(219, 220)],
    "EQ LF": [(266, 267), (336, 337)],
    "EQ ON": [(298, 299)],
    "SPLIT": [(451,)],
    "SOURCE": [(489,)],
    "MIX": [(578,)],
    "CUE B": [(733, 734)],
    "CUE A": [(738, 739)],
    "CH.1": [(420,)],
    "CH.2": [(422,)],
    "CH.3": [(424,)],
    "CH.4": [(426,)],
    "PK": [(73,), (208,), (24,)],
    "+9": [(34,), (467,), (468,), (469,), (470,)],
    "+3": [(55,), (503,), (505,), (507,), (509,)],
    "-3": [(75,), (545,), (547,), (549,), (551,)],
    "-9": [(94,), (627,), (628,), (629,), (630,)],
    "-12": [(104,)],
    "-25": [(117,)],
    "-15": [(98,), (241,)],
    "10": [(417,)],
    "0": [
        (11,),
        (13,),
        (15,),
        (17,),
        (19,),
        (66,),
        (68,),
        (70,),
        (72,),
        (84,),
        (129,),
        (170,),
        (62,),
        (235,),
        (269,),
        (531,),
        (532,),
        (533,),
        (534,),
        (669,),
        (662,),
    ],
}.items():
    for q in ids:
        say(w, *q)
for i in (592, 594, 596, 598):
    say("-6", i)
for i in (182, 268):  # the word touches a tick in the drawing
    b = box(i)
    P.text("OFF", [b[0], b[1], b[0] + 4.55, b[3]], src="G6", color=WHITE)
for c in range(4):
    dx = 36.0 * c
    P.text("PK", [63.5 + dx, 269.85, 67.7 + dx, 271.95], src="G6", color=WHITE)
    P.text("-12", [63.0 + dx, 310.3, 67.9 + dx, 312.3], src="G6", color=WHITE)
    P.text("-25", [63.0 + dx, 315.4, 67.9 + dx, 317.4], src="G6", color=WHITE)
    P.text("A", [58.9 + dx, 238.9, 64.3 + dx, 244.35], src="G6", color=WHITE, weight="bold")
    P.text("B", [72.9 + dx, 252.5, 77.6 + dx, 257.75], src="G6", color=WHITE, weight="bold")
    P.print(
        "printed_text",
        [53.2 + dx, 140.5, 54.8 + dx, 147.4],
        "G6",
        text="150Hz",
        size_mm=1.6,
        turn_deg=-90,
        reads="bottom to top, letters turned 90 degrees counter-clockwise",
        color=WHITE,
    )
P.text("B", [8.7, 322.3, 13.7, 328.2], src="G6", color=WHITE, weight="bold")
P.text("A", [231.3, 311.65, 237.1, 317.6], src="G6", color=WHITE, weight="bold")
for i in (176, 209, 264, 250, 252, 254, 256):
    b = box(i)
    P.print("printed_box", b, "G6", color=WHITE, corner_r=0.5, title="white field")
    P.print(
        "printed_text",
        [(b[0] + b[2]) / 2 - 0.55, b[1] + 0.45, (b[0] + b[2]) / 2 + 0.55, b[3] - 0.45],
        "G6",
        text="0",
        size_mm=round(b[3] - b[1] - 0.9, 2),
        color=INK,
    )
for x0, x1, y0, y1 in (
    [(72.4 + 36 * c, 79.6 + 36 * c, 123.1, 125.5) for c in range(4)]
    + [(53.1 + 36 * c, 60.4 + 36 * c, 214.6, 216.9) for c in range(4)]
    + [(35.9, 43.1, 243.8, 246.1), (16.2, 23.5, 273.9, 276.2)]
):
    P.print("printed_box", [x0, y0, x1, y1], "G6", color=WHITE, corner_r=0.7, title="white pill")
    P.print(
        "printed_text", [x0 + 0.8, y0 + 0.5, x1 - 0.8, y1 - 0.5], "G6", text="FLAT", size_mm=round(y1 - y0 - 1.0, 2), color=INK
    )


def path(pts, w, what, color=GREY, src="G6", face="top", **kw):
    pts = [[round(a, 2), round(b, 2)] for a, b in pts]
    P.print(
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


def frame(x0, y0, x1, y1, r, what, gap=None, w=0.7, **kw):
    c = [
        arc(x1 - r, y0 + r, r, -90, 0),
        arc(x1 - r, y1 - r, r, 0, 90),
        arc(x0 + r, y1 - r, r, 90, 180),
        arc(x0 + r, y0 + r, r, 180, 270),
    ]
    a, b = gap or (x0 + r, x0 + r)
    path([[b, y0]] + sum(c, []) + [[a, y0]], w, what, **kw)


frame(11.2, 14.5, 44.3, 88.3, 2.6, "frame RETURN 1", (17.8, 38.4))
frame(11.2, 103.6, 44.3, 173.9, 2.6, "frame RETURN 2", (16.9, 37.6))
path([[44.3, 89.7], [44.3, 102.1]], 0.7, "line between the return frames")
path([[44.3, 175.1]] + arc(41.7, 185.5, 2.6, 0, 90) + [[20.4, 188.1]], 0.7, "corner line round RETURN 1-2 TO MASTER FILTER")
frame(11.2, 190.9, 44.3, 293.9, 2.6, "frame MASTER FILTER", (13.4, 42.0))
frame(199.9, 6.9, 234.4, 201.9, 2.6, "frame MASTER", (208.3, 226.4))
frame(199.9, 204.1, 234.4, 264.0, 2.6, "frame BOOTH", (209.2, 224.8))
for (y0, y1, g0, g1), what in (((14.2, 66.1, 65.5, 74.6), "frame AUX"), ((128.6, 187.7, 63.4, 76.7), "frame SCULPT")):
    for c in range(4):
        dx, r = 36.0 * c, 2.6
        x0 = 52.4 + dx
        left = [[g0 + dx, y0]] + arc(x0 + r, y0 + r, r, 270, 180) + arc(x0 + r, y1 - r, r, 180, 90)
        if c == 3:
            path(
                left + arc(195.9 - r, y1 - r, r, 90, 0) + arc(195.9 - r, y0 + r, r, 0, -90) + [[g1 + dx, y0]],
                0.7,
                f"{what} channel 4",
            )
        else:
            path(left + [[85.9 + dx, y1], [87.2 + dx, y1 - 0.5]], 0.7, f"{what} channel {c + 1}, left and front")
            path([[g1 + dx, y0], [85.9 + dx, y0], [87.2 + dx, y0 + 0.5]], 0.7, f"{what} channel {c + 1}, rear right")
for c in range(3):
    x = 88.4 + 36 * c
    path([[x, 67.5], [x, 127.0]], 0.7, "line between channels")
    path([[x, 189.1], [x, 222.5]], 0.7, "line between channels")
for c in range(4):
    x = 52.2 + 36.02 * c
    for y0, y1 in ((229.6, 249.5),) if c == 0 else ((229.6, 237.7), (244.6, 249.5)):
        path([[x, y0], [x, y1]], 0.7, "line between channels")
    path([[x, 256.5], [x, 347.1]], 0.7, "line between channels")
    dx = 36.0 * c
    frame(68.9 + dx, 222.7, 84.3 + dx, 229.5, 2.0, "frame FILTER", w=0.45)
    path([[68.0 + dx, 226.1], [68.7 + dx, 226.1]], 0.7, "stub to FILTER")
    if c < 3:
        path([[84.3 + dx, 226.1], [91.5 + dx, 226.1]], 0.7, "filter line")
    frame(57.1 + dx, 234.4, 66.5 + dx, 246.6, 2.0, "frame CUE A", w=0.45)
    frame(70.8 + dx, 247.9, 80.1 + dx, 260.1, 2.0, "frame CUE B", w=0.45)
path([[44.3, 226.1], [55.4, 226.1]], 0.7, "filter line from the master filter")
path(
    [[226.7, 126.4]] + arc(230.4, 128.3, 1.9, -90, 0) + arc(230.4, 174.3, 1.9, 0, 90) + [[226.7, 176.2]],
    0.4,
    "bracket of the master EQ",
)
path(
    [[224.2, 215.4]] + arc(230.4, 217.3, 1.9, -90, 0) + arc(230.4, 252.2, 1.9, 0, 90) + [[224.2, 254.1]],
    0.4,
    "bracket of the booth",
)
path([[35.5, 100.1], [37.9, 97.4], [41.9, 97.4]], 0.4, "low cut sign", color=WHITE)

# dotted paths of the two cue groups
near = lambda x, y, r=10.2: any(
    math.hypot(x - float(T[k].x), y - float(T[k].y)) < r
    for k in ("master_level", "booth_hf", "booth_lf", "booth_level", "source", "cuea_level", "cueb_level")
)
DOTS = [
    ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    for b in WT
    if b[4] == 1
    and 0.85 < b[2] - b[0] < 1.4
    and 0.85 < b[3] - b[1] < 1.4
    and not near((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    and not (184 < b[0] < 190 and b[1] < 32)
]
for i in (436, 437, 438, 634, 666, 698, 717):
    x0, y0, x1, y1, n = WT[i]
    DOTS += [(x0 + 0.55 + k * (x1 - x0 - 1.1) / (n - 1), (y0 + y1) / 2) for k in range(n)]
DOTS += [(230.8, 267.15), (232.7, 267.5), (201.5, 353.0), (203.3, 353.45), (205.2, 353.0)]
DOTS = [[round(a, 2), round(b, 2)] for a, b in DOTS]
P.print(
    "printed_dots",
    [min(p[0] for p in DOTS), min(p[1] for p in DOTS), max(p[0] for p in DOTS), max(p[1] for p in DOTS)],
    "G6",
    points=DOTS,
    dot_mm=1.05,
    color=GREY,
    title="dotted signal paths of CUE A and CUE B",
)

# scales: eleven marks every 30 degrees
A11 = list(range(-150, 151, 30))
GROW = [0.35, 0.4, 0.45, 0.55, 0.7, 0.85, 1.05, 1.25, 1.5, 1.85, 2.3]
LONG = [1.0, 1.0, 1.0, 1.0, 1.05, 1.15, 1.3, 1.45, 1.65, 1.85, 2.05]


def ticks(s, r0, r1s, ws, what):
    x, y = float(T[s].x), float(T[s].y)
    if len(set(zip(r1s, ws))) == 1:
        P.print(
            "printed_ticks",
            [x - r1s[0], y - r1s[0], x + r1s[0], y + r1s[0]],
            "G6+TOP",
            centre=[x, y],
            r0=r0,
            r1=r1s[0],
            marks=[[a, ws[0]] for a in A11],
            color=WHITE,
            title=what,
        )
    else:
        for a, r1, w in zip(A11, r1s, ws):
            r1 = r1 - w / 2  # round ends
            P.print(
                "printed_ticks",
                [x - r1, y - r1, x + r1, y + r1],
                "G6+TOP",
                centre=[x, y],
                r0=r0,
                r1=round(r1 + w / 2, 2),
                marks=[[a, w]],
                ends="round",
                color=WHITE,
                title=what,
            )


for c in range(1, 5):
    for k in ("aux1", "aux2", "trim"):
        ticks(f"ch{c}_{k}", 5.5, [6.8] * 11, [0.4] * 11, "small ticks")
    ticks(f"ch{c}_lpf", 9.0, [9.4 + v for v in LONG], GROW, "ticks grow clockwise")
    ticks(f"ch{c}_hpf", 9.0, [9.4 + v for v in LONG[::-1]], GROW[::-1], "ticks grow counter-clockwise")
    ticks(f"ch{c}_freq", 7.6, [10.7] * 11, [0.65] * 11, "even ticks")
    ticks(f"ch{c}_cut", 7.6, [9.5 + v for v in LONG], GROW, "ticks grow clockwise")
for s in ("ret1_trim", "ret2_trim", "ret1_level", "ret2_level", "booth_level", "cuea_level"):
    ticks(s, 5.5, [6.85] * 11, [0.4] * 11, "small ticks")
for s in ("eq_hf", "eq_mf", "eq_lf", "m_res"):
    ticks(s, 7.6, [9.5 + v for v in LONG], GROW, "ticks grow clockwise")
ticks("m_lpf", 9.0, [9.4 + v for v in LONG], GROW, "ticks grow clockwise")
ticks("m_hpf", 9.0, [9.4 + v for v in LONG[::-1]], GROW[::-1], "ticks grow counter-clockwise")
for s in ("master_level", "source", "cueb_level"):
    ticks(s, 6.9, [8.65] * 11, [0.4] * 11, "long ticks at the edge of the wide hole")
for s in ("booth_hf", "booth_lf"):
    w = [0.35, 0.42, 0.5, 0.85, 1.15, 1.9, 1.15, 0.85, 0.5, 0.42, 0.35]
    ticks(s, 7.2, [8.1, 8.3, 8.65, 8.85, 9.1, 9.3, 9.1, 8.85, 8.65, 8.3, 8.1], w, "ticks thickest at 0")
for s in ("ret1_trim", "ret2_trim"):
    x, y = float(T[s].x), float(T[s].y)
    pol = lambda r, a: [x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))]
    path(
        [pol(6.4, 91), pol(7.5, 91)] + [pol(7.5, a) for a in range(95, 146, 5)] + [pol(6.4, 145)],
        0.6,
        "DRIVE bracket",
        color=WHITE,
    )
sx, sy = 186.95, 28.35
P.print(
    "printed_dots",
    [sx - 0.8, sy - 0.8, sx + 0.8, sy + 0.8],
    "G6",
    points=[[sx, sy]],
    dot_mm=1.6,
    color=WHITE,
    title="brightness sign: sun",
)
for k in range(8):
    q = lambda r: [sx + r * math.cos(math.radians(45 * k)), sy + r * math.sin(math.radians(45 * k))]
    path([q(1.1), q(1.6)], 0.4, "ray of the brightness sign", color=WHITE)
P.brand([222.2, 336.4, 238.4, 352.6], "G6", "round maker sign")

# ---- 14. printing on the walls ---------------------------------------------------------------------------------------------------
XV = lambda x: round(248 - x, 2)


def rsay(word, *ids, color=WHITE, box=None, **kw):
    b = box or [min(WR[i][0] for i in ids), min(WR[i][1] for i in ids), max(WR[i][2] for i in ids), max(WR[i][3] for i in ids)]
    P.text(word, [XV(b[2]), round(93 - b[3], 2), XV(b[0]), round(93 - b[1], 2)], src="G14", face="rear", color=color, **kw)


for w, *ids in (
    ("POWER", 8),
    ("OFF", 24),
    ("ON", 82),
    ("L", 38),
    ("R", 119),
    ("MASTER", 98),
    ("Serial number", 221, 222),
    ("PSU", 231),
    ("DC 24V", 223),
    ("45W MAX", 232),
    ("L", 1),
    ("L", 2),
    ("L", 3),
    ("L", 4),
    ("R", 58),
    ("R", 59),
    ("R", 60),
    ("R", 62),
    ("RIAA WHEN", 67, 68),
    ("RED BUTTON", 73, 74),
    ("PRESSED", 86),
    ("RIAA WHEN", 69, 70),
    ("RED BUTTON", 75, 76),
    ("PRESSED", 87),
    ("L", 109),
    ("R", 225),
    ("L", 110),
    ("R", 227),
    ("L", 114),
    ("R", 229),
    ("L", 29),
    ("L", 118),
    ("BOOTH", 175, 176),
    ("AUX 2", 180, 181),
    ("AUX 1", 184, 185, 186),
    ("RETURN 1", 64, 65, 66),
    ("RETURN 2", 169, 170, 171),
    ("Made in the UK", 233),
    ("designed by", 6),
    ("Andy Rigby-Jones & Richie Hawtin", 9),
    ("Built in the UK by Allen & Heath", 10),
    ("THIS DEVICE COMPLIES WITH PART", 72),
    ("15 OF THE FCC RULES. OPERATION", 83, 85),
    ("IS SUBJECT TO THE FOLLOWING", 84),
    ("TWO CONDITIONS:", 92),
    ("(1) THIS DEVICE MAY NOT CAUSE", 100),
    ("HARMFUL INTERFERENCE, AND (2)", 99, 101),
    ("THIS DEVICE MUST ACCEPT ANY", 107),
    ("INTERFERENCE RECEIVED,", 121),
    ("INCLUDING INTERFERENCE THAT", 133),
    ("MAY CAUSE UNDESIRED OPERATION.", 132),
    ("CAN ICES-3 (B)/NMB-3 (B)", 144),
):
    rsay(w, *ids)
v0 = lambda px, py: (px / 14, py / 14 - 2)
v1 = lambda px, py: (122 + px / 14, py / 14 - 2)
rsay("R", box=[*v1(1461, 610), *v1(1488, 638)])
rsay("R", box=[*v1(1461, 1075), *v1(1488, 1103)])
for w, v, x0, y0, x1, y1 in (
    ("CH.4 IN", v0, 1162, 209, 1194, 392),
    ("CH.3 IN", v0, 1675, 209, 1708, 392),
    ("CH.2 IN", v1, 465, 203, 497, 388),
    ("CH.1 IN", v1, 968, 203, 1000, 388),
    ("LINK IN", v0, 1201, 842, 1229, 1005),
    ("LINK OUT", v0, 1712, 817, 1741, 1029),
    ("DSUB IN", v1, 536, 692, 564, 864),
    ("DSUB OUT", v1, 1036, 668, 1065, 886),
):
    (a, b), (c, d) = v(x0, y0), v(x1, y1)
    P.print(
        "printed_text",
        [XV(c), round(93 - d, 2), XV(a), round(93 - b, 2)],
        "G14",
        face="rear",
        text=w,
        size_mm=round(c - a, 2),
        turn_deg=-90,
        reads="bottom to top",
        color=WHITE,
    )


def rpath(v, pts, w, what, r=0.0):
    """points in px of the enlarged drawing; every corner rounded by r mm"""
    Q = [v(*p) for p in pts]
    if r and Q[0] == Q[-1]:
        out, n = [], len(Q) - 1
        for i in range(n):
            a, b, c = Q[i - 1 if i else n - 1], Q[i], Q[i + 1 if i + 1 < n else 0]
            la, lc = math.dist(a, b), math.dist(c, b)
            k = min(r, la / 2, lc / 2)
            s, e = [b[j] + (a[j] - b[j]) * k / la for j in (0, 1)], [b[j] + (c[j] - b[j]) * k / lc for j in (0, 1)]
            out += [
                [(1 - t) ** 2 * s[j] + 2 * t * (1 - t) * b[j] + t * t * e[j] for j in (0, 1)] for t in (0, 0.2, 0.4, 0.6, 0.8, 1)
            ]
        Q = out + out[:1]
    path([[248 - a, 93 - b] for a, b in Q], w, what, color=WHITE, src="G14", face="rear")


for v, L, Rr, what in ((v0, 883, 1216, "outline CH.4"), (v1, 687, 1020, "outline CH.1")):
    rpath(v, [(L + 90, 98), (Rr, 98), (Rr, 502), (L + 90, 502), (L, 300), (L + 90, 98)], 0.55, what, 3.0)
for v, L, Rr, what in ((v0, 1255, 1730, "outline CH.3"), (v1, 44, 523, "outline CH.2")):
    rpath(v, [(L, 98), (Rr, 98), (Rr, 594), (L + 177, 594), (L + 177, 713), (L, 713), (L, 98)], 0.55, what, 3.0)
for v, x0, y0, x1, y1, what in (
    (v0, 1488, 677, 1704, 1122, "frame BOOTH"),
    (v1, 284, 677, 500, 1122, "frame AUX 2"),
    (v1, 789, 677, 1005, 1122, "frame AUX 1"),
    (v1, 1270, 212, 1500, 658, "frame RETURN 1"),
    (v1, 1284, 677, 1500, 1122, "frame RETURN 2"),
):
    rpath(v, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 0.5, what, 1.6)
path([[202.7, 11.6], [202.7, 89.05]], 0.55, "line beside the master outputs", color=WHITE, src="G14", face="rear")
for v, x, w in ((v0, 1349, "3"), (v1, 131, "2")):
    a, b = v(x, 367)
    P.print(
        "printed_dots",
        [XV(a) - 0.55, 93 - b - 0.55, XV(a) + 0.55, 93 - b + 0.55],
        "G14",
        face="rear",
        points=[[XV(a), round(93 - b, 2)]],
        dot_mm=1.1,
        color=WHITE,
        title="earth sign, dot",
    )
    rpath(v, [(x, 367), (x, 393)], 0.3, "earth sign, stem")
    rpath(v, [(x - 17, 393), (x + 17, 393)], 0.3, "earth sign, bar")
    for k in (-13, 0, 13):
        rpath(v, [(x + k, 393), (x + k - 10, 411)], 0.3, "earth sign, foot")
c = v0(1035, 1009)
rpath(
    v0,
    [(1035 + 63 * math.cos(math.radians(a)), 1009 + 63 * math.sin(math.radians(a))) for a in range(35, 331, 10)],
    0.35,
    "supply diagram, open ring",
)
rsay("NC", box=[*v0(1003, 962), *v0(1026, 976)])
rsay("24", box=[*v0(1048, 1020), *v0(1078, 1035)])
for x, y, r, what in ((1014, 992, 12, "pole NC"), (1059, 992, 17, "pole minus"), (1014, 1033, 17, "pole plus")):
    rpath(
        v0,
        [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 361, 24)],
        0.25,
        "supply diagram, " + what,
    )
for p in ([(1050, 992), (1068, 992)], [(1005, 1033), (1023, 1033)], [(1014, 1024), (1014, 1042)]):
    rpath(v0, p, 0.25, "supply diagram, sign")
for x0, y0, x1, y1, ic, what in (
    (338, 102, 428, 168, "rcm", "triangle with a tick in a C"),
    (490, 103, 565, 200, "weee", "crossed-out bin over a bar"),
    (304, 198, 369, 261, "altitude_2000m", "ring with mountains, 2000 m"),
    (398, 198, 463, 261, "no_tropical", "ring with crossed-out waves"),
    (494, 213, 561, 260, "ce", "CE mark"),
):
    (a, b), (cc, d) = v0(x0, y0), v0(x1, y1)
    P.print(
        "printed_icon",
        [XV(cc), round(93 - d, 2), XV(a), round(93 - b, 2)],
        "G14",
        face="rear",
        icon=ic,
        color=WHITE,
        title="approval sign: " + what,
    )
b = WR[5]
P.brand([XV(b[2]) - 0.3, 93 - b[3] - 0.3, XV(b[0]) + 0.3, 93 - b[1] + 0.3], "G14", "model name in the small text", face="rear")
P.brand(
    [29.5, 28.8, 220.6, 71.0],
    "TQOFF+B08",
    "maker name with its sign (x 97 to 150, z 63.8 to 70.6) over the large outlined model name (x 30.8 to 219.9, z 29.6 to 57.5, white 0.5 line)",
    face="front",
)
P.brand([145.8, 65.0, 214.2, 73.6], "B23+B09", "maker name with its sign", face="left")
P.brand([62.5, 20.4, 297.5, 58.0], "B23+B09", "large outlined model name", face="left")
P.brand([145.8, 65.0, 214.2, 73.6], "B10", "maker name with its sign", face="right")
P.brand([62.5, 20.4, 297.5, 58.0], "B10", "large outlined model name", face="right")

# ---- 15. proof and words ----------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="layout from the guide drawing laid on the maker's straight picture")
for k in ("TQOFF", "TQON", "TQ2", "B01", "B22", "B27", "B08", "B09", "B15", "B23", "U02", "U04"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json")
P.gaps = [
    "Knob heights differ between the sources: the guide draws the rim of the large knobs at 16.0 and of the sunk knobs at 4.8, the maker pictures show 17.0 and 5.0 to 5.5, two solved pictures of a real unit 18.0 to 18.5 and 7.0. The real unit is used.",
    "No picture of the inside was found (looked at the maker, bonedo, digitaldjtips, DJ TechTools, shops and used listings): the fader and pot bodies below the plate are estimates.",
    "The maker's pictures, also the close-up of the faders, show a printed fader scale of 29 lines to the right of each slot (channel 1: x 81.0 to 83.6, y 268.6 to 338.6, every 2.5 mm). The two real units (bonedo test, used unit) and the guide drawing have no such scale: probably two print versions. It is left out here.",
    "The guide drawing leaves out the EQ ON button and the light dimmer and draws RECORD OUT as a ribbed knob: these three were taken from pictures.",
    "The specification list says 370 x 250 x 115 mm, the dimension drawing 368 x 248 x 111 mm: the drawing is used.",
    "The size of the external supply is an estimate from one photo.",
]
P.brief = dict(
    summary="Compact black steel four-channel mixer, 248 x 360 mm, with straight-cut corners, a grainy top plate, 45 slim knobs with raised pointers, five clear shaft knobs, 27 milky buttons, 3 mm LEDs and four saddle-shaped fader caps.",
    start_from="playdifferently-model-1 (same knobs, keys, caps and sockets, six channels).",
    new_shapes=[
        "Octagonal case with the corner walls rising beside the plate.",
        "Tall knob with a raised bar pointer, also sunk through a wide hole.",
        "Medium knob with a white top disc, large knob with a white ring.",
        "Clear ribbed shaft knob lit red.",
        "Saddle-shaped fader cap with a waist.",
    ],
)
P.play = [
    "TRIM: input level; RETURN trims go into soft drive past the bracket.",
    "DRIVE: saturation; the clear knob glows red.",
    "LPF / HPF: two continuous contour filters per channel.",
    "FREQ with CUT / BOOST: one sweeping sculpt EQ band per channel.",
    "FILTER: sends the channel through the master filter.",
    "CUE A / CUE B: two separate headphone groups for two DJs.",
    "PRE FADE: aux sends before the fader.",
    "LINE / PHONO / DSUB: input choice; red light = RIAA phono on channels 2 and 3.",
    "SOURCE: cue to mix in headphones A, SPLIT CUE: cue left, mix right.",
    "EQ ON: master three-band EQ in or out.",
    "LINK: joins two mixers.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
