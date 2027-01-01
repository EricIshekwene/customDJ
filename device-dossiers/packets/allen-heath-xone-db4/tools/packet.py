"""Allen & Heath Xone:DB4 packet. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-db4/ (links and checksums are in sources.json).
Relatives: allen-heath-xone-db2 has the same case (320 x 358, pressed fields, vents, feet) and many of the same pieces; allen-heath-xone-24 has the
same tall and wide knobs. Ids are meant to be shared.

Axes: x from the left side, y from the rear wall toward the player, z up from the desk.
Places and prints come from the maker's own vector drawings in the user guide (page 4: top and rear); they were checked by laying them on six photos.
Heights and the walls come from one 3297 px studio photo of a real unit whose camera was solved on 256 printed marks and the front logo.
"""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-db4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources -----------------------------------------------------------------------------------------------------------
UG = "download_292502.pdf"
P.source(
    "G4", UG, page=4, title="Xone:DB4 user guide AP7977 issue 3, p.4: vector drawings of the top and the rear", tag="drw", tol=0.1
)
P.source("G5", UG, page=5, title="User guide p.5: what is connected where")
P.source("G41", UG, page=41, title="User guide p.41: MIDI shift layer")
P.source("G45", UG, page=45, title="User guide p.45: rear with the digital sockets")
P.source("G46", UG, page=46, title="User guide p.46: specifications and dimension drawings", tag="pub", tol=0.5)
P.source(
    "MR",
    "futurecdn_d6a20a7f211aea53abc0edbd640338af.jpg",
    title="Studio photo of a real unit (MusicRadar), 3297 px, camera solved on 72 marks, 0.27 mm on 194 others",
    tag="photo",
    tol=0.4,
)
P.source("MKTOP", "marktplaats_2789eca8-abfa-4a38-a9a6-cb3cba077198.jpg", title="Used unit nearly straight from above")
P.source(
    "MKFRONT",
    "marktplaats_bb145219-1a3c-45d4-bfa6-611627bdd84f.jpg",
    title="Used unit, front wall and top, camera solved on 67 marks, 0.55 mm on 151 others",
    tag="photo",
    tol=0.6,
)
P.source("MKREAR", "marktplaats_73031271-8e81-47da-a8ca-d54463f025a6.jpg", title="Used unit, rear")
P.source("BAG", "marktplaats_a8b3e214-251b-4c74-93e1-e5e72d394f5a.jpg", title="Padded bag of the unit")
P.source("CTOP", "cdm_a_h_db4_top.jpg", title="Maker render straight from above, early version")
P.source("CREAR", "digitaldjtips_XoneDB4_connectors.jpg", title="Maker render, straight rear")
P.source("HERO", "digitaldjtips_XoneDB4_1200.jpg", title="Maker render, three-quarter view, early version")
P.source("XSIDE", "crossfadr_XoneDB4_side-1.jpg", title="Maker picture, front and right wall, production version")
P.source("SONO", "sonovente_54201_1.jpg", title="Crossfader module of the Xone mixers")
P.source("FCAP", "sonovente_26519_1.jpg", title="Spare crossfader")
DJW = {
    3: "under the top plate: keys, encoder, switch on the board",
    4: "opened channel fader",
    5: "USB-B and X:LINK",
    6: "MIDI SHIFT key",
    8: "display and MENU key",
    9: "SELECT key and toggles",
    10: "FILTER ON key lit blue, from above",
    11: "filter strip and phones block",
    21: "display with the setup menu, at an angle",
    25: "rear edge from above with cables",
    39: "EQ knobs with lit pointers",
    18: "display with the four effect blocks",
    19: "effect keys lit",
    20: "ISO / EQ / FILTER toggle from above",
    22: "tall and filter knobs",
    23: "headphone sockets",
    24: "USB-A socket and LED",
    26: "analogue inputs and LN/PH switches",
    27: "TIME encoder and two-digit display",
    28: "two-digit display and ROLL ON LED",
    29: "VRB key lit",
    31: "CUE key lit red, from above",
    32: "left wall and mic strip",
    33: "channel meter lit",
    34: "front right corner",
    35: "crossfader cap, slot and screws",
    40: "INPUT SELECT, EQ rings, toggles",
    41: "ANA/USB/DIG toggle and MIC LED",
    42: "INPUT SELECT knob and LEDs",
    43: "rear, left half",
    44: "rear, analogue inputs",
    45: "rear, digital inputs",
    46: "padded bag",
    47: "front wall",
    49: "DRY/WET knobs from the side",
}
for n, what in DJW.items():
    P.source(f"W{n}", f"djworx_db4_{n}.jpg", title=f"DJWORX review photo of a real unit, {what}")
P.source("BIG", "djworx_xone_db4_bigknob.jpg", title="DJWORX review photo, DRY/WET knob")
P.source(
    "SIS",
    url="https://www.gear4music.com/PA-DJ-and-Lighting/Allen-and-Heath-XONEDB2-Digital-DJ-FX-Mixer-with-Two-FX-Engines/24YW",
    title="Sister Xone:DB2, same case: right wall close up and solved (packet allen-heath-xone-db2)",
    kind="page",
    tag="photo",
    tol=1.0,
)
P.source(
    "X24",
    url="https://support.allen-heath.com/hc/en-gb/articles/39799443772689-Xone-24-User-Guide",
    title="Xone:24: the same knob family, side outlines measured in packet allen-heath-xone-24",
    kind="page",
)
P.source(
    "NTK",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    title="Neutrik connector guide: XLR A and D series, NCJ, cut-outs",
    kind="page",
)
P.source(
    "ISO83",
    url="https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
    title="ISO 14583 table 1: pan head screw with hexalobular socket",
    kind="page",
)
P.source(
    "IEC",
    url="https://catalogue.schurter.com/en/datasheet/typ_6100-3.pdf",
    title="IEC C14 screw-on inlet, usual sizes: flange 48 x 23, screws 40 apart",
    kind="page",
)
P.source(
    "INNO",
    url="http://www.innofader.com/fitting.php",
    title="Innofader fitting page: screws 65 mm apart, body 77.5 x 13 x 45",
    kind="page",
)
P.source(
    "KENS", url="https://en.wikipedia.org/wiki/Kensington_lock", title="Size of the standard lock slot: 7 x 3 mm", kind="page"
)

T = P.drawing("work/top.json", "G4")
R_ = P.drawing("work/rear.json", "G4")
RAW = {q["id"]: q for q in json.load(open(f"{P.raw}/work/top.json"))["features"]}
OUT = lambda i, dx=0.0: [[round(float(p[0]) + dx, 2), round(float(p[1]), 2)] for p in RAW[i]["pts"]]

# ---- 2. body --------------------------------------------------------------------------------------------------------------
W = pub(320, "G46", "desktop version", 0.3)
D = pub(358, "G46", "358.08 measured on the drawing", 0.3)
FOOT = drw(3.86, "G46", "feet under the rear view, at the 320 mm scale", 0.3)
PLATE = photo(
    1.9, "MR", "edge of the bottom plate under the shell, read at ten places: 1.72 to 1.95; the drawing leaves the plate out", 0.3
)
H = drw(
    91.84, "G4", "shell 86.08 on the rear drawing, bottom plate 1.9 below it, foot 3.86; shell and plate give the printed 88", 0.5
)
h_ = float(H)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:DB4",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=4,
    mixer_channels=4,
    year_released=2010,
    status="discontinued",
    naming='Show as "in the style of a 4-channel digital effects mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(10.5, "G4", "corner seen from above", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(88, "G46", "without knobs; shell and bottom plate, without the feet"),
        weight_kg=pub(5.1, "G46"),
    ),
    measured=dict(
        shell_height_mm=drw(86.08, "G4", "rear view, bottom of the shell to the face of the plate", 0.2),
        overall_height_mm=drw(112.5, "G4", "highest knob (DRY/WET) 20.7 above the top plate; the guide prints 113", 0.6),
    ),
    feet=dict(
        count=4, dia_mm=drw(20.1, "G46", "under the rear view", 0.3), centres_mm=[[40, 40], [280, 40], [40, 318], [280, 318]]
    ),
    engine=dict(
        body_color="#1c1d1f",
        face_color="#1d1e21",
        top_color="#1f2023",
        legend_color="#d8d9d6",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet 2 mm",
        finish="black powder coat with a fine sparkling grain, matt; pale grey and orange screen print",
        color="#1f2023",
        src="W10",
    ),
    dict(
        part="case",
        material="folded steel sheet 1.5 mm (est)",
        finish="black powder coat, same grain, satin",
        color="#1c1d1f",
        src="MR",
    ),
]
P.specs = dict(
    power="mains inlet 100 to 240 V, 47 to 63 Hz, 30 W, fuse T500mA",
    weight_kg=5.1,
    channels="4 stereo with input matrix, 1 mic / line",
    crossfader="65 mm screw pitch, replaceable",
    effects="four effect units, one per channel",
    meters="4 x 13 LEDs, master 2 x 13",
    rack_kit="ears X:DB4-RK19, 483 mm",
    packed="530 x 470 x 260 mm, 8.6 kg",
)
P.io = [
    dict(panel="rear", what=w, count=c)
    for w, c in (
        ("main mix out, XLR male", 2),
        ("record out, RCA pair", 1),
        ("booth out, 6.35 mm", 2),
        ("analogue in, RCA pairs, channels 1 to 4", 4),
        ("deck start, 3.5 mm", 4),
        ("digital in, RCA", 4),
        ("record digital out, RCA", 1),
        ("X:LINK, RJ45", 1),
        ("USB 2.0 type B", 1),
        ("earth screw", 1),
        ("mains inlet IEC C14", 1),
    )
]
P.io += [
    dict(panel="top", what="mic, XLR female", count=1),
    dict(panel="top", what="line in, RCA pair", count=1),
    dict(panel="top", what="USB type A", count=1),
    dict(panel="top", what="headphones 6.35 and 3.5 mm", count=2),
]

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
WHITE, ORANGE, INK = "#d8d9d6", "#c9862f", "#0b0b0c"
CHROME, NICKEL, BLACK = "#d9dbdd", "#c4c5c4", "#141416"
CH = [0.0, 52.03, 104.03, 156.05]  # channel strips, drawn


def arc(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def star(point, valley, n=72):
    f = lambda i: (point + valley) / 4 + (point - valley) / 4 * math.cos(12 * math.pi * i / n)
    return [[round(f(i) * math.cos(2 * math.pi * i / n), 3), round(f(i) * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def turn(q, deg):
    a = math.radians(deg)
    return [q[0] * math.cos(a) - q[1] * math.sin(a), q[0] * math.sin(a) + q[1] * math.cos(a)]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
hexa = lambda af: [
    [
        round(af / 2 / math.cos(math.radians(30)) * math.cos(math.radians(60 * k)), 3),
        round(af / 2 / math.cos(math.radians(30)) * math.sin(math.radians(60 * k)), 3),
    ]
    for k in range(6)
]
at = lambda x, y, src="G4", tol=0.1, how="centre on the drawing": (drw(x, src, how, tol), drw(y, src, how, tol))
ph = lambda v, how, src="MR", tol=0.4: photo(v, src, how, tol)

# ---- 4. case ---------------------------------------------------------------------------------------------------------------
# outlines are drawn about the middle of the case, z from the shell bottom (5.76 above the desk: foot and bottom plate)
F0 = float(FOOT) + float(PLATE)
rf = 9.5


def field(x0, x1, z0, z1, zs, xa, xb, r=rf):
    """the pressed field: lower edge z0 up to xa, a slope to zs at xb, then on to x1. x runs left to right as you look at the wall"""
    c = 3.0
    pts = (
        arc(x0 + r, z1 - r, r, 90, 180)
        + arc(x0 + r, z0 + r, r, 180, 270)
        + [[xa - c, z0], [xa, z0 + 0.5], [xb, zs - 0.5], [xb + c, zs]]
    )
    return pts + arc(x1 - r, zs + r, r, 270, 360) + arc(x1 - r, z1 - r, r, 0, 90)


FF = field(21.5, 299.0, 20.4 - F0, 72.4 - F0, 30.4 - F0, 203.5, 221.0)
SF = field(20.5, 320.0, 20.4 - F0, 72.4 - F0, 30.7 - F0, 205.5, 222.5)
grow = lambda pts, k, x0, x1: [
    [round(x + (k if x > (x0 + x1) / 2 else -k), 2), round(z + (k if z > 47 - F0 else -k), 2)] for x, z in pts
]
sh = lambda pts, dx: [[round(x - dx, 3), z] for x, z in pts]
slot = lambda x, z=25.0: [[x - 3.9 + a, z - F0 - 2.2 + b] for a, b in arc(0, 0, 1.05, 120, 300, 5)] + [
    [x + 3.9 + a, z - F0 + 2.2 + b] for a, b in arc(0, 0, 1.05, -60, 120, 5)
]
SLOTF = [32.7 + 10.07 * i for i in range(18)]
SLOTS = [38.5 + 9.95 * i for i in range(18)]
PLAN = (
    arc(-149.5, -168.5, 10.5, 180, 270)
    + arc(149.5, -168.5, 10.5, 270, 360)
    + arc(149.5, 168.5, 10.5, 0, 90)
    + arc(-149.5, 168.5, 10.5, 90, 180)
)
INNER = (
    arc(-149.5, -168.5, 9.0, 180, 270)
    + arc(149.5, -168.5, 9.0, 270, 360)
    + arc(149.5, 168.5, 9.0, 0, 90)
    + arc(-149.5, 168.5, 9.0, 90, 180)
)
SINK = photo(1.5, "MR+MKFRONT", "the front logo fits both cameras best 1.56 mm behind the wall", 0.4)
S = float(SINK)
CASE = [dict(xy=PLAN, h=84.05), dict(xy=INNER, h=90, at=[0, 0, -1], cut=True)]
CASE += [
    dict(pts=sh(grow(FF, 2.0, 21.5, 299), 160), d=8, at=[0, 179, 0], cut=True),
    dict(pts=sh(grow(SF, 2.0, 20.5, 320), 179), d=8, at=[160, 0, 0], turn=-90, cut=True),
    dict(pts=sh(grow(SF, 2.0, 20.5, 320), 179), d=8, at=[-160, 0, 0], turn=90, cut=True),
]
CASE += [
    dict(pts=sh(grow(FF, 2.0, 21.5, 299), 160), d=1.5, at=[0, 179 - S - 0.75, 0]),
    dict(pts=sh(grow(SF, 2.0, 20.5, 320), 179), d=1.5, at=[160 - S - 0.75, 0, 0], turn=-90),
    dict(pts=sh(grow(SF, 2.0, 20.5, 320), 179), d=1.5, at=[-160 + S + 0.75, 0, 0], turn=90),
]
CASE += [dict(pts=sh([[round(a, 3), round(b, 3)] for a, b in slot(x)], 160), d=8, at=[0, 178, 0], cut=True) for x in SLOTF]
CASE += [
    dict(pts=sh([[round(a, 3), round(b, 3)] for a, b in slot(x, 25.5)], 179), d=8, at=[s * 159, 0, 0], turn=-90 * s, cut=True)
    for x in SLOTS
    for s in (1, -1)
]
CASE += [
    dict(box=[284, 420, 3.1], at=[0, 0, -0.01], cut=True),
    dict(box=[2.0, 420, 4.6], at=[-143, 0, -0.01], cut=True),
    dict(box=[2.0, 420, 4.6], at=[143, 0, -0.01], cut=True),
]
CASE += [dict(box=[400, 318, 3.1], at=[0, 0, -0.01], cut=True)]
CASE += [dict(box=[400, 308, 2.0], at=[0, 0, 82.1], cut=True)]
for sx in (-1, 1):
    for sy in (-1, 1):
        a = {(-1, -1): (180, 270), (1, -1): (270, 360), (1, 1): (0, 90), (-1, 1): (90, 180)}[(sx, sy)]
        CASE += [
            dict(xy=arc(sx * 149.5, sy * 168.5, 10.5, *a) + arc(sx * 149.5, sy * 168.5, 8.4, *a)[::-1], h=1.9, at=[0, 0, 84.0])
        ]
P.part(
    "case_pan",
    "Folded steel case: front and both sides in one piece with round corners, rear wall flush",
    "chassis",
    dict(w=W, d=D, h=drw(84.1, "G4", "shell 86.08 less the 2 mm plate", 0.2)),
    dims=dict(
        wall_t=est(1.5, "vent slots and lower edge", 0.4),
        corner_r=drw(10.5, "G4", "upright corners", 0.2),
        field_step=SINK,
        field_x0=ph(21.5, "front, inner sharp edge", "MR+MKFRONT", 0.6),
        field_x1=ph(299.0, "front, inner sharp edge", "MR+MKFRONT", 0.8),
        field_z0=ph(20.4, "above the desk, left part", "MR+MKFRONT", 0.6),
        field_z0_raised=ph(30.4, "above the desk, right part", "MR+MKFRONT", 0.6),
        field_z1=ph(72.4, "above the desk", "MR+MKFRONT", 0.7),
        field_corner_r=ph(9.5, "corners", tol=1.0),
        field_slope_x0=ph(203.5, "start of the 30 degree slope", tol=1.0),
        field_slope_x1=ph(221.0, "end of the slope", tol=1.0),
        side_field_y0=ph(38.0, "end of the field near the rear edge, right wall", "SIS", 1.0),
        side_field_y1=ph(337.5, "end near the front edge, right wall", "SIS", 1.0),
        vent_count=18,
        vent_pitch=ph(
            10.07, "front: slots 1 to 18 at x 32.7 to 203.9, matched on both cameras in the plane of the field", "MR+MKFRONT", 0.1
        ),
        vent_side_first=ph(38.5, "sides: first slot from the front edge, pitch 9.95", "XSIDE+SIS", 2.0),
        vent_len=ph(11.0, "slanted 30 degrees, round ends", tol=0.6),
        vent_w=ph(2.1, "slot", tol=0.3),
        vent_z=ph(25.0, "front, middle above the desk: 25.1 and 24.7; sides 25.5", "MR+MKFRONT", 0.5),
        recess_h=drw(3.1, "G4", "gap over the bottom plate, x 18 to 302 with notches 2 mm wide at both ends", 0.2),
        top_gap_h=drw(3.0, "G4", "gap under the plate on the sides, with small notches at the ends", 0.4),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="bottom of the shell, 5.76 mm above the desk; x and y from the middle",
        c="photo",
        src="MR+MKFRONT+G4",
        tol=0.7,
    ),
    material="folded steel sheet",
    colour="#1c1d1f",
    finish="black powder coat with a fine grain, satin",
    detail=[
        "The front and both sides carry one wide field pressed INWARD: soft outer bend about 4 mm wide, sharp inner edge.",
        "The lower edge of the field climbs 10 mm over a 30 degree slope; under the left part lie 18 slanted vent slots, black inside.",
        "Side walls: the same field and slots, slots start at the front end on the right wall (sister Xone:DB2, same case; confirmed on XSIDE).",
        "At the four corners a 2 mm wide rounded rim of the case comes up level with the plate; the plate is cut back round it with a thin dark gap.",
        "Between x 18 and 302 the lower edge of the walls is cut back 3 mm: a dark recess, with the edge of the bottom plate below it.",
        "A seam near y 17 on the side walls: from there the rear wall wraps round the corners, held by two silver screws a side.",
    ],
    refs=[
        ("G4", "corners and rear edge lines"),
        ("MR", "front wall, right front corner, recess"),
        ("MKFRONT", "front wall of a second unit"),
        ("XSIDE", "front and right wall"),
        ("W47", "field and slots close up"),
        ("W32", "left wall: letters and black screws"),
        ("SIS", "right wall of the sister, close up"),
    ],
    build=[
        "Extrude the plan 320 x 358 with 10.5 mm corners, 84.1 high, 1.5 mm wall, open at the top and bottom.",
        "Press the three fields: soft 4 mm wide step, sharp inner edge.",
        "Cut 18 slanted slots a side.",
        "Cut the 3 mm recess at the lower edge and the gap under the plate on the sides.",
        "Add the 2 mm corner rims level with the plate.",
    ],
    unknown=["sheet thickness", "inside ribs and standoffs", "exact form of the seam to the rear wall"],
)
TC = (
    [[-149.5, -179], [149.5, -179], [149.5, -176.8]]
    + arc(149.5, -168.5, 8.2, 270, 360)
    + [[160, -168.5], [160, 168.5], [157.7, 168.5]]
    + arc(149.5, 168.5, 8.2, 0, 90)
    + [[149.5, 179], [-149.5, 179], [-149.5, 176.8]]
    + arc(-149.5, 168.5, 8.2, 90, 180)
    + [[-160, 168.5], [-160, -168.5], [-157.7, -168.5]]
    + arc(-149.5, -168.5, 8.2, 180, 270)
)
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=W, d=D, h=drw(2.0, "G4", "rear view", 0.2)),
    look=dict(type="plate"),
    dims=dict(
        corner_notch=drw(10.5, "G4", "square start of the corner cut", 0.2),
        corner_notch_r=drw(8.3, "G4", "arc round the corner rim", 0.2),
    ),
    profile=dict(kind="outline", xy=TC, h=2.0, c="drw", src="G4", tol=0.2, base="under side of the plate"),
    material="steel sheet, 2 mm",
    colour="#1f2023",
    finish="black powder coat with a fine sparkling grain, matt; pale grey and orange screen print",
    detail=[
        "Flat plate over the whole case, held by eighteen silver screws.",
        "Each corner is cut back so that the rounded rim of the case shows.",
    ],
    refs=[
        ("G4", "outline, openings, print"),
        ("MR", "front right corner"),
        ("W10", "grain close up"),
        ("W34", "corner close up"),
    ],
    build=[
        "Flat plate 320 x 358 x 2 with the four corner cuts.",
        "Cut every opening from assembly.json.",
        "Screen print in pale grey and orange.",
    ],
    unknown=["material"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=ph(320, "its edge lies under the walls, flush within 1 mm", "MR", 1.0),
        d=ph(358, "its edge lies under the walls, flush within 1 mm", "MR", 1.0),
        h=PLATE,
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids", solids=[dict(box=[320, 358, 1.9], r=10.5)], base="under side, on the feet", c="photo", src="MR", tol=1.0
    ),
    material="steel sheet",
    colour="#1c1d1f",
    finish="black powder coat, same grain as the case",
    refs=[("MR", "its edge below the seam and below the dark recess, at both front corners"), ("SIS", "the same edge")],
    detail=[
        "A plate of its own UNDER the walls, with the same round corners: a fine dark seam at the corners, a dark 3 mm recess above it between x 18 and 302.",
        "The maker's drawing leaves it out.",
    ],
    build=["Flat plate 320 x 358 x 1.9 with 10.5 mm corners, under the case."],
    unknown=["vents, screws and label of the underside: no picture found"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(20.1, "G46", "under the rear view", 0.3), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", rz=[[0, 0], [9.0, 0], [10.05, 1.0], [10.05, 3.86], [0, 3.86]], base="desk", c="est", src="G46", tol=0.8
    ),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("G46", "height under the rear view"), ("SIS", "feet of the sister from behind")],
    build=["Turn the outline."],
    unknown=["screw or glue"],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
DOME = [[2.65, 0], [2.65, 0.35], [2.4, 0.95], [1.85, 1.4], [1.2, 1.65], [0, 1.7]]
P.part(
    "plate_screw",
    "Domed Torx screw M3 of the top plate and the front",
    "screw",
    dict(dia=ph(5.3, "5.2 to 5.5 across"), h=pub(1.7, "ISO83", "low dome; 1.7 seen", 0.3)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.2)),
    profile=dict(
        kind="revolve",
        rz=DOME,
        solids=[dict(rz=DOME), dict(xy=star(2.6, 1.9), h=3, at=[0, 0, 0.6], cut=True)],
        base="top plate",
        c="photo",
        src="MR",
        tol=0.3,
    ),
    standard="screw_button_torx_m3",
    material="steel, nickel plated",
    colour="#cfcec9",
    finish="bright, slightly warm",
    refs=[("MR", "eight of them close up"), ("W35", "close up"), ("ISO83", "socket size")],
    detail=["The drawing shows them with a 3.5 mm circle: that is the head's flat, the real head is wider."],
    build=["Turn the dome, cut the six-lobed socket."],
)
XS = [[0, 0], [1.5, 0], [2.72, 1.3], [2.72, 1.5], [0, 1.5]]
CROSS = [dict(box=[2.9, 0.75, 3], at=[0, 0, 0.6], cut=True), dict(box=[0.75, 2.9, 3], at=[0, 0, 0.6], cut=True)]
P.part(
    "fader_screw",
    "Countersunk cross-head screw M3 of the crossfader",
    "screw",
    dict(dia=ph(5.45, "5.35 and 5.5"), h=est(1.5, "head M3", 0.2)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=ph(6.4, "countersink, dark rim round the head"),
        sunk_below_plate=est(0.4, "a dark crescent is seen behind the head", 0.3),
    ),
    profile=dict(
        kind="revolve", rz=XS, solids=[dict(rz=XS)] + CROSS, base="lowest point of the head", c="photo", src="MR", tol=0.3
    ),
    standard="screw_countersunk_cross_m3",
    material="steel",
    colour="#d3d0c9",
    finish="bright",
    refs=[("MR", "both heads close up"), ("W35", "both heads"), ("INNO", "65 mm apart")],
    build=["Turn the head, cut the cross."],
)
PH = [[2.8, 0], [2.8, 1.3], [2.3, 1.9], [1.2, 2.25], [0, 2.3]]
P.part(
    "panel_screw",
    "Pan head screw M3 of the rear wall and the sockets",
    "screw",
    dict(dia=drw(5.6, "G4", "M3 pan head in a ring of 6.4", 0.6), h=pub(2.3, "ISO83", "M3 head", 0.2)),
    look=dict(type="screw"),
    profile=dict(
        kind="revolve",
        rz=PH,
        solids=[dict(rz=PH), dict(xy=star(2.8, 2.0), h=3, at=[0, 0, 1.1], cut=True)],
        base="rear wall",
        c="pub",
        src="ISO83",
        tol=0.3,
    ),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#bfc0be",
    finish="silver on the case screws",
    refs=[("G4", "places"), ("MKREAR", "silver heads on a real unit"), ("W43", "close up")],
    build=["Turn the head, cut the socket."],
)
P.part(
    "socket_screw",
    "Pan head Torx screw of the sockets",
    "screw",
    dict(
        dia=photo(5.2, "MKREAR", "compared with the 14.02 mm RCA pitch; the drawing's circle of 3.5 is only its inner ring", 0.5),
        h=est(2.1, "M3 pan head", 0.4),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="revolve",
        rz=[[2.6, 0], [2.6, 1.2], [2.1, 1.7], [1.1, 2.05], [0, 2.1]],
        solids=[
            dict(rz=[[2.6, 0], [2.6, 1.2], [2.1, 1.7], [1.1, 2.05], [0, 2.1]]),
            dict(xy=star(2.6, 1.9), h=3, at=[0, 0, 1.0], cut=True),
        ],
        base="wall",
        c="photo",
        src="MKREAR",
        tol=0.4,
    ),
    standard="screw_pan_torx_iso14583",
    material="steel",
    colour="#4a4b4d",
    finish="dark metallic, darker than the case screws",
    refs=[("MKREAR", "all of them"), ("W44", "between the inputs"), ("W43", "beside the XLR sockets"), ("G4", "places")],
    build=["Turn the head, cut the socket."],
)
SS = [[3.9, 0], [3.9, 1.0], [3.3, 1.0], [3.4, 1.3], [3.4, 2.4], [2.9, 3.5], [1.9, 4.1], [0, 4.2]]
P.part(
    "side_screw",
    "Black screw with rubber washer in the side walls (bolts for the rack ears)",
    "screw",
    dict(dia=ph(7.8, "washer, sister unit", "SIS", 1.0), h=ph(4.2, "head and washer, sister unit", "SIS", 1.0)),
    look=dict(type="screw"),
    dims=dict(head_dia=ph(6.8, "head M4", "SIS", 0.8)),
    profile=dict(
        kind="revolve",
        rz=SS,
        solids=[dict(rz=SS), dict(xy=star(3.6, 2.6), h=4, at=[0, 0, 2.4], cut=True)],
        base="side wall",
        c="photo",
        src="SIS",
        tol=0.8,
    ),
    material="black steel, black washer",
    colour="#101011",
    finish="satin black",
    refs=[("XSIDE", "three on the right wall"), ("W32", "two on the left wall"), ("SIS", "close up")],
    build=["Washer, then a domed head with a six-lobed socket."],
    unknown=["thread size"],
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
    [8.0, 0.5],
    [7.85, 0.9],
    [7.76, 1.5],
    [7.7, 2.1],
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
KE = KL[:-3] + [[5.2, 13.3], [4.95, 13.5], [4.4, 13.45], [4.0, 13.1], [0, 13.0]]
FLUTES = (60, 120, 180, 240, 300)


def knob_solids(rz, z0, r_mid, top, r_top, pointer, flutes=FLUTES, w=1.6, glow=None):
    s = [dict(rz=[[q, h + z0] for q, h in rz])]
    for a in flutes:
        x, y = turn([0, -r_mid - 0.35], a)
        s += [dict(cyl=[w, top], at=[round(x, 3), round(y, 3), z0 + 4.6 if r_mid < 5.5 else z0 + 6.2], cut=True)]
    lit = dict(glow=glow) if glow else {}
    if pointer:
        s += [
            dict(box=[1.1, r_top + 0.2, 0.3], at=[0, -(r_top + 0.2) / 2 - 0.3, z0 + top - 0.45], r=0.5, colour=pointer, **lit),
            dict(
                box=[1.1, 0.5, top - 3.6 if r_mid < 5.5 else top - 6.2],
                at=[0, -r_mid + 0.12, z0 + (3.2 if r_mid < 5.5 else 5.6)],
                colour=pointer,
                **lit,
            ),
        ]
    return s


def knob(id, name, rz, z0, dia, top, r_mid, r_top, pointer, refs, flutes=FLUTES, glow=None, kind="knob", rng=300, **kw):
    P.part(
        id,
        name,
        kind,
        dict(dia=dia, h=top + z0, top_dia=est(2 * r_top, "outline of the Xone:24 knob family", 0.4)),
        look=dict(
            type=kind,
            style="knob_pointer fluted soft-touch" if pointer else "encoder fluted soft-touch",
            body_color="#18191b",
            cap_color="#1e1f21",
            **(dict(pointer_color=pointer) if pointer else {}),
        ),
        dims=dict(
            underside_above_plate=z0,
            body_dia=drw(2 * r_mid, "G4", "grip in the middle", 0.4),
            **(dict(pointer_w=drw(1.1, "G4", "line", 0.1)) if pointer else {}),
            flute_w=est(1.6, "seen close up", 0.4),
        ),
        profile=dict(
            kind="revolve",
            rz=[[q, round(h + float(z0), 2)] for q, h in rz],
            solids=knob_solids(rz, float(z0), r_mid, float(top), r_top, pointer, flutes, glow=glow),
            base="top plate; the skirt hangs above it",
            c="drw",
            src="G4+MR",
            tol=0.5,
        ),
        material="plastic with a soft-touch skin",
        colour="#18191b",
        finish="matt soft-touch black",
        motion=dict(
            kind="rotate",
            axis="z",
            **(dict(range_deg=drw(rng, "G4", "end ticks at 150 degrees each side", 3)) if pointer else dict(endless=True)),
        ),
        refs=refs,
        **kw,
    )


knob(
    "knob_small",
    "Tall knob: gains, mic EQ, LEVEL, EXPRESSION, MIX, BOOTH, CUE/MIX, MONITOR",
    KS,
    drw(2.0, "G4", "gap under the skirt, 2.0 to 2.3", 0.3),
    drw(12.5, "G4", "skirt", 0.1),
    drw(16.5, "G4", "top 18.5 above the plate", 0.2),
    5.13,
    4.5,
    "#eceae4",
    [
        ("G4", "outline from the rear, from above"),
        ("W22", "flutes and pointer close up"),
        ("W32", "three of them"),
        ("X24", "side outline measured on four straight photos"),
    ],
    detail=["Flared skirt, slim grip, five round-ended flutes, white pointer let in over the top and down the side."],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the pointer flush."],
    unknown=["shaft bore"],
    maker_part="AJ7304",
)
knob(
    "knob_large",
    "Wide knob: filter RES and FREQ",
    KL,
    ph(1.0, "top 15 to 16.5 above the plate; 13.5 on the drawing", tol=1.0),
    drw(16.05, "G4", "collar", 0.1),
    drw(14.5, "G4", "own height, as the EQ knobs", 0.5),
    5.8,
    4.9,
    "#eceae4",
    [("MR", "RES and FREQ close up"), ("G4", "from above"), ("W22", "RES beside the tall knobs"), ("X24", "side outline")],
    detail=["Wide collar with a soft shoulder, domed grip, white pointer over the top and down to the collar."],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the pointer."],
    unknown=["shaft bore"],
)
for id, nm, col in (
    ("knob_eq_red", "Wide knob of the channel EQ, pointer lit red", "#ff4436"),
    ("knob_eq_blue", "Wide knob of the channel EQ, pointer lit blue", "#2f7dff"),
):
    knob(
        id,
        nm,
        KL,
        drw(0.6, "G4", "top 15.0 above the plate", 0.3),
        drw(16.05, "G4", "collar", 0.1),
        drw(14.4, "G4", "own height", 0.3),
        5.8,
        4.9,
        col,
        [
            ("W39", "lit pointers, red and blue"),
            ("W40", "EQ knobs close up"),
            ("G4", "outline from the rear, from above"),
            ("W41", "ring and collar"),
        ],
        glow=1.0,
        mount="push fit on a clear shaft (est)",
        detail=[
            "Same body as the wide filter knob, but the pointer is a clear insert lit from below.",
            "Blue at the middle place and in EQ mode, red in ISO / FILTER mode or away from the middle: both seen.",
        ],
        build=["As knob_large with a clear, glowing pointer."],
        unknown=["which mode gives which colour"],
        **(dict(same_as="knob_eq_red") if "blue" in id else {}),
        light=dict(colour=col, where="the pointer line"),
    )
knob(
    "encoder",
    "Endless encoder with push: FX TIME, FX ADJ",
    KE,
    drw(1.6, "G4", "gap under the collar", 0.4),
    drw(16.05, "G4", "collar", 0.1),
    drw(13.5, "G4", "top 15.0 above the plate", 0.4),
    5.8,
    4.9,
    None,
    [
        ("W27", "TIME encoder close up"),
        ("G4", "from above: dished top"),
        ("MR", "seen in the background"),
        ("W3", "its shaft on the board"),
    ],
    flutes=(0, 60, 120, 180, 240, 300),
    kind="encoder",
    mount="push fit on a 6 mm shaft (est)",
    detail=["No pointer; the top is dished and flat.", "Six shallow flutes."],
    build=["Revolve the outline, dish the top.", "Cut six flutes."],
    unknown=["shaft bore"],
)
DW = [[10.9, 0], [10.95, 0.5], [10.7, 4], [9.95, 15.6], [9.7, 16.5], [9.2, 17.0], [8.9, 17.1], [0, 17.1]]
P.part(
    "knob_drywet",
    "Large knob DRY/WET",
    "knob",
    dict(
        dia=T.box(65, 184.6, 87.2, 206.6).w,
        h=drw(20.7, "G4", "top above the plate", 0.2),
        top_dia=drw(19.2, "G4", "circle of the top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer ribbed", body_color="#17181a", cap_color="#1d1e20", pointer_color="#eceae4"),
    dims=dict(
        underside_above_plate=drw(3.6, "G4", "gap", 0.2),
        rib_count=10,
        pointer_w=drw(1.5, "G4", "line", 0.1),
        pointer_len=drw(9.3, "G4", "line from the rim", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[q, round(h + 3.6, 2)] for q, h in DW],
        solids=[dict(rz=[[q, h + 3.6] for q, h in DW])]
        + [
            dict(
                box=[1.5, 0.5, 15.6],
                at=[round(turn([0, -10.75], 36 * k + 18)[0], 3), round(turn([0, -10.75], 36 * k + 18)[1], 3), 3.3],
                turn=36 * k + 18,
                cut=True,
            )
            for k in range(10)
        ]
        + [
            dict(box=[1.5, 9.2, 0.3], at=[0, -5.0, 20.5], colour="#eceae4"),
            dict(box=[1.5, 0.5, 4.0], at=[0, -9.95, 16.5], colour="#eceae4"),
        ],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    material="plastic with a soft-touch skin",
    colour="#17181a",
    finish="matt black, fine ribs",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "G4", "end ticks", 3)),
    refs=[("G4", "outline and ribs"), ("BIG", "close up"), ("W49", "three from the side"), ("MR", "in the background")],
    detail=["Cone from 21.9 to 19.2 with ten shallow flat grooves, flat top, white line over the top edge."],
    build=["Revolve the outline.", "Cut ten flat grooves.", "Let in the line."],
    unknown=["shaft bore"],
    maker_part="AJ5613",
)
FL = [
    [
        round((5.0 + 0.38 * math.cos(10 * 2 * math.pi * i / 120)) * math.cos(2 * math.pi * i / 120), 3),
        round((5.0 + 0.38 * math.cos(10 * 2 * math.pi * i / 120)) * math.sin(2 * math.pi * i / 120), 3),
    ]
    for i in range(120)
]
P.part(
    "select_knob",
    "INPUT SELECT knob, four places",
    "knob",
    dict(dia=drw(10.75, "G4", "over the flutes", 0.1), h=drw(17.2, "G4", "top above the plate", 0.2)),
    look=dict(type="knob", style="fluted chrome", body_color="#8f9194", cap_color="#a5a7aa"),
    dims=dict(
        underside_above_plate=drw(2.1, "G4", "gap", 0.2),
        flute_count=10,
        fin_len=drw(1.6, "G4", "small pointed fin beyond the body", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=FL, h=13.9, at=[0, 0, 2.1], colour="#a9abae", metal=True),
            dict(rz=[[0, 16.0], [5.05, 16.0], [4.8, 16.5], [3.8, 16.95], [2.0, 17.15], [0, 17.2]], colour="#b4b6b9", metal=True),
            dict(xy=[[-1.6, -4.6], [0, -6.9], [1.6, -4.6]], h=2.2, at=[0, 0, 2.1], colour="#a9abae", metal=True),
            dict(cyl=[1.1, 0.25], at=[0, -3.4, 16.9], colour="#c9862f"),
        ],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    material="plastic, black chrome plated",
    colour="#a9abae",
    finish="mirror, dark",
    motion=dict(kind="rotate", axis="z", positions=4, places_deg=[-45, -12, 12, 45]),
    refs=[
        ("W42", "close up with fin and orange dot"),
        ("W40", "two of them"),
        ("G4", "outline with ten flutes"),
        ("HERO", "all four"),
    ],
    detail=[
        "Ten round flutes, low domed top with a small orange dot, a pointed fin at the foot shows the place.",
        "On the drawing it points to input 1 (45 degrees to the left).",
    ],
    build=["Fluted prism, dome, fin, dot."],
    unknown=["exact plating"],
)
P.part(
    "pot_nut",
    "Round nut of the potentiometer under the knob",
    "ring",
    dict(dia=drw(9.6, "G4", "outline between plate and knob", 1.0), h=drw(1.15, "G4", "1.1 to 1.2", 0.2)),
    look=dict(type="ring"),
    dims=dict(opening_dia=est(7.2, "clearance for an M7 bushing", 0.3)),
    profile=dict(kind="revolve", rz=ring(3.5, 4.8, 0, 1.15), base="top plate", c="drw", src="G4", tol=0.4),
    standard="pot_9mm_m7",
    material="nickel-plated steel",
    colour="#8c8e90",
    finish="bright, in the shadow of the knob",
    refs=[("G4", "seen under the knobs from the rear"), ("W3", "bushing with thread on the board"), ("X24", "same class")],
    build=["Flat ring."],
    unknown=["nut or washer"],
)

# ---- 7. keys ---------------------------------------------------------------------------------------------------------------
KW, KD = drw(13.8, "G4", "metal body", 0.2), drw(9.8, "G4", "metal body", 0.2)
WINP = [
    [-4.7, -3.0],
    [4.7, -3.0],
    [4.7, 2.7],
    [1.0, 2.7],
    [0.1, 1.9],
    [-4.7, 1.9],
]  # window with its step at the front edge: seen from above, y toward the player
WINP = [[-4.7, -2.7], [4.7, -2.7], [4.7, 2.0], [1.2, 2.0], [0.4, 2.7], [-4.7, 2.7]]


def rkey(id, name, light, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=KW,
            d=KD,
            h=ph(0.3, "the metal rim lies level with the plate, 0 to 0.5", tol=0.4),
            corner_r=drw(1.2, "G4", "corner", 0.3),
        ),
        look=dict(type="button", style="chrome frame window", light=light, off_color="#8d9299"),
        dims=dict(
            opening_w=drw(15.0, "G4", "opening", 0.1),
            opening_d=drw(11.0, "G4", "opening", 0.1),
            opening_corner_r=drw(1.4, "G4", "corner", 0.3),
            window_w=ph(9.4, "clear window", "W10", 0.4),
            window_d=ph(5.4, "clear window", "W10", 0.4),
            window_step=ph(0.7, "notch in the front edge of the window, right half", "W10", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[-0.35, -4], [-0.35, -1.2], [0, -1.2], [0, -0.3], [0.45, 0.2], [0.9, 0.3]],
                    w=13.8,
                    d=9.8,
                    r=1.2,
                    colour=CHROME,
                    metal=True,
                ),
                dict(xy=WINP, h=2, at=[0, 0, -0.35], cut=True),
                dict(xy=WINP, h=0.5, at=[0, 0, -0.55], colour=light, glow=1.2),
            ],
            base="top plate",
            c="photo",
            src="W10+MR",
            tol=0.4,
        ),
        material="chrome-plated plastic with a clear window",
        colour="#8d9299",
        finish="mirror frame, clear window with a grained diffuser below",
        light=dict(colour=light, where="the window; unlit it is grey"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
        refs=refs,
        **kw,
    )


OFFK = "Unlit: grey window in a bright frame."
rkey(
    "key_red",
    "Lit key, red: CUE",
    "#ff2a22",
    [("W31", "lit, from above"), ("MR", "unlit"), ("G4", "opening and body")],
    detail=[OFFK, "The window has a small step in its front edge, right half: the mark of all rectangular keys."],
    build=["Rounded frame level with the plate, soft outer edge.", "Window 9.4 x 5.4 with the step, glowing sheet below."],
)
rkey(
    "key_orange",
    "Lit key, orange: MIDI SHIFT, MENU, HPF, BPF, LPF",
    "#ff9a1f",
    [("W6", "lit"), ("MR", "LPF lit, HPF and BPF unlit"), ("W8", "MENU lit")],
    detail=[OFFK],
    same_as="key_red",
    build=["Same key, orange light."],
)
rkey(
    "key_blue",
    "Lit key, blue: FILTER ON",
    "#3a35ff",
    [("W10", "lit, from above"), ("W11", "lit at the right strip"), ("MR", "unlit")],
    detail=[OFFK],
    same_as="key_red",
    build=["Same key, blue light."],
)
rkey(
    "key_green",
    "Lit key, green: CH FX ON, CH ON",
    "#4fdc2c",
    [("MR", "CH4 FX ON lit"), ("W32", "CH ON lit"), ("G4", "places")],
    detail=[OFFK, "CH ON looks yellow-green on the DJWORX photo."],
    same_as="key_red",
    build=["Same key, green light."],
)
oval = lambda a, b, n=40: [
    [round(a / 2 * math.cos(2 * math.pi * i / n), 3), round(b / 2 * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
P.part(
    "oval_key",
    "Oval effect key",
    "button",
    dict(
        w=drw(13.0, "G4", "body", 0.15),
        d=drw(6.5, "G4", "body", 0.15),
        h=photo(1.0, "MR", "widest edge 0.2 to 0.6 above the plate on two keys, dome about 0.5 more", 0.4),
    ),
    look=dict(type="button", style="oval mirror word", light="#ff8a1f", off_color="#8e8f92"),
    dims=dict(opening_w=drw(14.0, "G4", "opening", 0.1), opening_d=drw(7.5, "G4", "opening", 0.1), opening_shape="ellipse"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=oval(14.4, 7.9), h=1.2, at=[0, 0, -4.0], colour=CHROME, metal=True),
            dict(xy=oval(13.0, 6.5), h=3.5, at=[0, 0, -3.3], colour=CHROME, metal=True),
            dict(xy=oval(12.3, 5.8), h=0.45, at=[0, 0, 0.2], colour=CHROME, metal=True),
            dict(xy=oval(11.0, 4.7), h=0.35, at=[0, 0, 0.65], colour=CHROME, metal=True),
        ],
        base="top plate",
        c="drw",
        src="G4+W3",
        tol=0.5,
    ),
    material="chrome-plated plastic, clear letters",
    colour="#8e8f92",
    finish="mirror, softly domed",
    light=dict(colour="#ff8a1f", where="the letters only; red, orange or green"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
    refs=[("W3", "all five from the side, plate off"), ("W29", "VRB lit"), ("W19", "row lit"), ("G4", "openings and bodies")],
    detail=[
        "Words from rear to front: DLY, VRB, RES, MOD, DMG. Early drawings say RVB.",
        "Below the plate a wider plated foot and bright brackets.",
    ],
    build=["Ellipse 13 x 6.5 with a soft dome.", "Letters cut through and lit from below."],
    unknown=["form of the dome"],
)
P.part(
    "select_key",
    "Slim SELECT key",
    "button",
    dict(
        w=drw(13.1, "G4", "body", 0.2),
        d=drw(3.0, "G4", "body", 0.2),
        h=photo(0.7, "MR", "bar 0.3 to 0.7 above the plate, highest in the middle", 0.4),
        corner_r=drw(0.6, "G4", "corner", 0.3),
    ),
    look=dict(type="button", style="slim mirror", light="#ff9a1f", off_color="#8e8f92"),
    dims=dict(
        opening_w=drw(14.0, "G4", "opening", 0.1),
        opening_d=drw(4.0, "G4", "opening", 0.1),
        opening_corner_r=drw(0.9, "G4", "corner", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -3], [0, 0.0], [0.3, 0.45], [0.8, 0.7]], w=13.1, d=3.0, r=0.8, colour=CHROME, metal=True)],
        base="top plate",
        c="photo",
        src="W9",
        tol=0.4,
    ),
    material="chrome-plated plastic",
    colour="#8e8f92",
    finish="mirror",
    light=dict(colour="#ff9a1f", where="light round the key and through its middle"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("W9", "close up"), ("W19", "lit"), ("G4", "opening")],
    build=["Bar with a rounded top."],
)

# ---- 8. switches and LEDs -----------------------------------------------------------------------------------------------------


def toggle(id, name, od, tip, tip_tol, ch, rim, how, src, refs, places, **kw):
    """collar: od at the foot, rim across the top edge, ch high; lever 2.2 with a 2.5 ball, tip above the plate"""
    r = od / 2
    col = [
        [1.6, -2],
        [r, -2],
        [r, 0.7],
        [rim / 2 + 0.3, 0.9],
        [rim / 2 + 0.3, ch - 0.35],
        [rim / 2, ch],
        [2.0, ch],
        [1.6, ch - 0.5],
        [1.6, -2],
    ]
    ball = [
        [0, -1],
        [0.85, -1],
        [0.95, ch - 0.4],
        [1.1, tip - 2.4],
        [1.25, tip - 1.2],
        [1.1, tip - 0.6],
        [0.65, tip - 0.15],
        [0, tip],
    ]
    P.part(
        id,
        name,
        "switch",
        dict(dia=drw(od, "G4", "threaded collar", 0.1), h=photo(tip, src, how, tip_tol)),
        look=dict(type="switch", style="toggle bat"),
        dims=dict(
            opening_dia=drw(od + 0.2, "G4", "hole", 0.2),
            collar_h=photo(ch, src, "rim of the collar above the plate", 0.5),
            collar_rim_dia=photo(rim, src, "top edge", 0.4),
            lever_dia=drw(2.5, "G4", "ball at the tip", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=col, colour=NICKEL, metal=True),
                dict(cyl=[3.2, 0.3], at=[0, 0, max(0.2, ch - 3)], colour="#0a0a0b"),
                dict(rz=ball, colour=NICKEL, metal=True),
            ],
            base="top plate",
            c="photo",
            src=src,
            tol=0.5,
        ),
        material="nickel-plated metal",
        colour=NICKEL,
        finish="bright",
        motion=dict(kind="tilt", positions=places, tilt_deg=est(12, "usual for this size", 4)),
        refs=refs,
        **kw,
    )


toggle(
    "toggle_small",
    "Small toggle switch: ANA/USB/DIG, ISO/EQ/FILTER, fader curves",
    5.0,
    7.4,
    0.4,
    1.8,
    4.4,
    "tip above the plate on both curve switches: 7.4 and 7.3",
    "MR",
    [("MR", "CH FADER and XFADER close up"), ("W41", "ANA/USB/DIG"), ("W20", "from above"), ("G4", "collar with key slot")],
    3,
    detail=["Collar with a small key slot in its rim; lever drawn upright (middle place)."],
    build=["Collar, dark bore, round lever with a ball tip."],
    unknown=["depth below the plate"],
)
toggle(
    "toggle_large",
    "Toggle switch: FILTER 1/OFF/2 and XFADE X/OFF/Y",
    6.5,
    11.2,
    0.6,
    4.9,
    5.6,
    "tip above the plate: 11.3 to 11.9 on four switches in MR, 10.6 in the close-up W9 solved on its print",
    "MR+W9",
    [
        ("W9", "both close up; collar 4.0 to 4.3, tip 10.6"),
        ("MR", "eight of them, four read: collar 4.8 to 5.1, tip 11.3 to 11.9"),
        ("G4", "collar"),
    ],
    3,
    detail=[
        "Tall smooth collar, 4.9 above the plate, wide foot ring, narrower bright rim, open bore.",
        "Lever with a dark reflecting ball tip.",
    ],
    build=["As toggle_small with a wider stepped collar."],
    unknown=["depth below the plate"],
)
P.part(
    "slide_switch",
    "Slide switch MIX / CH1",
    "switch",
    dict(
        w=drw(7.9, "G4", "opening", 0.1),
        d=drw(4.5, "G4", "opening", 0.1),
        h=photo(1.8, "MR", "top of the rounded lever: 1.65 at the rear, 1.9 at the front", 0.4),
    ),
    look=dict(type="switch", style="slide", lever_color="#1b1b1c"),
    dims=dict(
        opening_w=drw(7.9, "G4", "opening", 0.1),
        opening_d=drw(4.5, "G4", "opening", 0.1),
        opening_corner_r=drw(0.8, "G4", "corner", 0.2),
        lever_w=drw(3.9, "G4", "lever", 0.1),
        lever_d=drw(3.7, "G4", "lever", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[7.9, 4.5, 0.5], at=[0, 0, -3.0], colour="#0e0e0f"),
            dict(
                pts=[
                    [-1.95, -2.8],
                    [1.95, -2.8],
                    [1.95, 0.7],
                    [1.6, 1.25],
                    [1.0, 1.65],
                    [0, 1.8],
                    [-1.0, 1.65],
                    [-1.6, 1.25],
                    [-1.95, 0.7],
                ],
                d=3.7,
                at=[-1.95, 0, 0],
                colour="#1b1b1c",
            ),
        ],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.4,
    ),
    material="black plastic lever",
    colour="#1b1b1c",
    finish="satin, smooth round top",
    motion=dict(kind="slide", axis="x", travel_mm=drw(3.8, "G4", "lever fills one half", 0.4), positions=2),
    refs=[("G4", "opening and lever"), ("W3", "the switch on the board"), ("W32", "in place")],
    build=["Rounded opening, a block with a round top (axis front to rear) in its left half."],
)
P.part(
    "push_switch",
    "Push switch MIC / LINE",
    "button",
    dict(dia=drw(7.3, "G4", "cap", 0.1), h=ph(4.0, "cap above the plate", "W32", 1.5)),
    look=dict(type="button", style="round black latching"),
    dims=dict(opening_dia=drw(8.0, "G4", "hole", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -3], [3.65, -3], [3.65, 3.3], [3.3, 3.8], [2.6, 4.0], [0, 3.9]], colour="#161617")],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.8,
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    motion=dict(kind="latch", axis="z", travel_mm=est(3.0, "latching push switch", 1.0)),
    refs=[("G4", "hole and cap"), ("W32", "seen from the front left"), ("W40", "seen at the left edge")],
    build=["Cylinder with a soft top edge."],
    unknown=["height"],
)
LEDP = [[0, -1.5], [1.5, -1.5], [1.5, 0.95], [1.3, 1.3], [0.9, 1.4], [0, 1.45]]


def led(id, name, colour, refs, **kw):
    P.part(
        id,
        name,
        "led",
        dict(dia=drw(3.0, "G4", "body; hole 3.5", 0.1), h=ph(1.45, "flat top above the plate", tol=0.5)),
        look=dict(type="led", light=colour),
        dims=dict(opening_dia=drw(3.5, "G4", "hole", 0.1)),
        profile=dict(
            kind="solids",
            solids=[dict(rz=ring(1.5, 1.75, -1.5, -0.1), colour="#0a0a0b"), dict(rz=LEDP, colour=colour, glow=1.0)],
            base="top plate",
            c="photo",
            src="MR+W42",
            tol=0.4,
        ),
        material="clear epoxy, 3 mm",
        colour="#6e7276",
        finish="clear, flat round top with a soft edge",
        light=dict(colour=colour),
        refs=refs,
        **kw,
    )


led(
    "led_green",
    "Signal LED, yellow-green",
    "#c9e81e",
    [("W42", "INPUT SELECT, one lit"), ("W24", "beside the USB socket"), ("G4", "places")],
    build=["Cylinder 3 mm with a soft top edge in a 3.5 mm hole."],
)
led(
    "led_red",
    "Signal LED, red",
    "#ff3020",
    [("W28", "ROLL ON lit"), ("W41", "MIC unlit"), ("G4", "places")],
    same_as="led_green",
    build=["As led_green, red."],
)
MC = ["#ff2d20"] + ["#ff8a1c"] * 3 + ["#3b6bff"] * 3 + ["#c9e81e"] * 6
MV = ["PK!", "+6", "+3", "+2", "+1", "0", "-1", "-2", "-3", "-6", "-15", "-20", "-25"]
MP = 5.092
P.part(
    "meter_13",
    "Column of thirteen LEDs",
    "display",
    dict(w=drw(3.5, "G4", "hole", 0.1), d=drw(64.6, "G4", "first to last LED", 0.1), h=ph(1.45, "LEDs above the plate", tol=0.5)),
    look=dict(type="led_meter", style="single round LEDs"),
    dims=dict(led_dia=drw(3.0, "G4", "body", 0.1), led_pitch=drw(MP, "G4", "12 steps in 61.1", 0.01)),
    profile=dict(
        kind="solids",
        solids=[
            q
            for k, c in enumerate(MC)
            for q in (
                dict(cyl=[3.5, 0.06], at=[0, round((k - 6) * MP, 3), 0], colour="#0a0a0b"),
                dict(rz=[p if p[1] > 0 else [p[0], 0] for p in LEDP], at=[0, round((k - 6) * MP, 3), 0], colour=c, glow=1.0),
            )
        ],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    material="clear epoxy",
    colour="#6e7276",
    finish="clear",
    light=dict(colour="#c9e81e", count=13, where="from the rear: 1 red, 3 orange, 3 blue, 6 yellow-green"),
    refs=[("W33", "channel meter lit"), ("MR", "unlit, stands above the plate"), ("G4", "places"), ("W24", "master meter")],
    build=["Thirteen 3 mm LEDs, pitch 5.09, each in a 3.5 mm hole."],
    detail=["Loose LEDs through single holes, no window."],
)
SEG = {"1": "bc", "4": "fgbc", "2": "abged"}


def digit(ch, cx):
    s = []
    for k in SEG[ch]:
        w, d, x, y = dict(
            a=(4.0, 0.9, 0.3, -4.4),
            g=(4.0, 0.9, 0, 0),
            d=(4.0, 0.9, -0.3, 4.4),
            b=(0.9, 3.9, 2.45, -2.2),
            c=(0.9, 3.9, 2.2, 2.2),
            f=(0.9, 3.9, -2.2, -2.2),
            e=(0.9, 3.9, -2.45, 2.2),
        )[k]
        s.append(dict(box=[w, d, 0.06], at=[cx + x, y, -0.12], r=0.35, colour="#ff2418", glow=1.6))
    return s


P.part(
    "beats_display",
    "Two-digit LED display BEATS",
    "display",
    dict(
        w=drw(20.4, "G4", "window", 0.1),
        d=drw(15.5, "G4", "window", 0.1),
        h=photo(0.05, "MR", "the glass is level with the plate within 0.3, a black gap of about 0.3 round it", 0.3),
    ),
    look=dict(type="display", style="seven segment red", light="#ff2418"),
    dims=dict(
        opening_w=drw(20.4, "G4", "window", 0.1),
        opening_d=drw(15.5, "G4", "window", 0.1),
        opening_corner_r=drw(2.0, "G4", "corner", 0.2),
        digit_h=ph(9.5, "digits", "W28", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[19.8, 14.9, 1.5], at=[0, 0, -1.6], r=2.0, colour="#12090a")] + digit("1", -4.4) + digit("4", 4.4),
        base="top plate",
        c="drw",
        src="G4+W28",
        tol=0.4,
    ),
    material="dark red filter",
    colour="#12090a",
    finish="glossy",
    light=dict(colour="#ff2418", where="two slanted digits"),
    refs=[("W28", "14 close up"), ("W27", "11"), ("G4", "window")],
    detail=["Shows the effect time in beats: 1 to 16, 1/2, 1/4 and so on. Digits slant about 8 degrees."],
    build=["Dark glass level with the plate, 0.3 gap round it, two seven-segment digits."],
)
LCD = [dict(box=[31.8, 62.8, 1.5], at=[0, 0, -1.6], r=2.0, colour="#17110a")]
for k in range(4):
    y = -22.2 + 14.8 * k
    LCD += [
        dict(
            box=[27.0, 3.4, 0.05], at=[0, y - 5.2, -0.12], colour="#c98216" if k != 1 else "#ffb732", glow=0.5 if k != 1 else 1.2
        ),
        dict(box=[19.0, 5.6, 0.05], at=[-4.0, y + 0.6, -0.12], colour="#8a5a12", glow=0.35),
        dict(box=[6.4, 9.0, 0.05], at=[10.2, y - 0.6, -0.1], colour="#5d3d0e", glow=0.25),
    ]
P.part(
    "lcd",
    "Graphic display, amber",
    "display",
    dict(
        w=drw(32.4, "G4", "window", 0.1),
        d=drw(63.4, "G4", "window", 0.1),
        h=photo(0.05, "MR", "the glass is level with the plate within 0.3, a black gap of about 0.3 round it", 0.3),
    ),
    look=dict(type="display", style="amber dot matrix", light="#ffb020"),
    dims=dict(
        opening_w=drw(32.4, "G4", "window", 0.1),
        opening_d=drw(63.4, "G4", "window", 0.1),
        opening_corner_r=drw(2.0, "G4", "corner", 0.2),
    ),
    profile=dict(kind="solids", solids=LCD, base="top plate", c="drw", src="G4+W18", tol=0.4),
    material="glass",
    colour="#17110a",
    finish="glossy",
    light=dict(colour="#ffb020", where="amber dots on black, or black on amber in the menu"),
    refs=[("W18", "the four effect blocks"), ("W8", "setup menu"), ("W21", "menu at an angle"), ("G4", "window")],
    detail=[
        "Working picture: four blocks, one per effect unit: name bar (Fat-Q, EMT250 ...), BPM 114.4, beat fraction 1/2; the chosen block is bright.",
        "Menu picture: SETUP MENU, METER MODE, DECK START, MIXER RESET, LOAD SETUP, SAVE SETUP, FIRMWARE, BPM RANGE, BRIGHTNESS, USB ROUTING, HP SETUP, RECORD SETUP, BOOTH SETUP, MIX SETUP, ABOUT.",
    ],
    build=["Glass level with the plate, 0.3 gap round it, with a glowing picture."],
    unknown=["pixel count"],
)

# ---- 9. faders -------------------------------------------------------------------------------------------------------------
CAPN = [
    [-4.8, 0],
    [4.8, 0],
    [4.7, 0.7],
    [4.1, 5.0],
    [3.6, 9.5],
    [3.35, 12.2],
    [3.0, 13.6],
    [2.2, 14.5],
    [1.2, 14.9],
    [-1.2, 14.9],
    [-2.2, 14.5],
    [-3.0, 13.6],
    [-3.35, 12.2],
    [-3.6, 9.5],
    [-4.1, 5.0],
    [-4.7, 0.7],
]
CAPW = [
    [-10.0, 0],
    [10.0, 0],
    [9.95, 1.5],
    [9.6, 9.0],
    [9.4, 12.4],
    [9.0, 13.9],
    [8.2, 14.7],
    [7.2, 14.9],
    [3.5, 14.55],
    [0, 14.45],
    [-3.5, 14.55],
    [-7.2, 14.9],
    [-8.2, 14.7],
    [-9.0, 13.9],
    [-9.4, 12.4],
    [-9.6, 9.0],
    [-9.95, 1.5],
]


def cap_solids(z0, turned):
    up = lambda pts: [[a, round(b + z0, 2)] for a, b in pts]
    line = [[round(a * 1.006, 3), round(b + z0 + 0.12 * (b > 1), 2)] for a, b in CAPW]
    body = dict(pts=up(CAPW), d=12, within=dict(pts=up(CAPN), d=24, turn=90), colour="#161719")
    mark = [
        dict(cyl=[d, 0.7], at=[x, 3.9, round(z0 + 6.6 + z, 2)], axis=[0, 1, 0], cut=True)
        for x, z, d in (
            (0, 0, 2.6),
            (0, 4.2, 1.0),
            (2.9, 2.9, 1.5),
            (4.0, 0, 1.4),
            (2.6, -2.8, 1.6),
            (0, -4.0, 1.9),
            (-2.6, -2.8, 2.0),
            (-3.9, 0, 2.2),
        )
    ]
    return [body] + mark + [dict(pts=line, d=0.95, colour="#ff7a1a")]


def cap(id, name, z0, src, how, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=drw(20.0, "G4", "long side", 0.1),
                d=drw(9.6, "G4", "short side", 0.1),
                h=ph(14.9 + z0, how, src, 0.6),
                color="#161719",
                finish="soft-touch matt",
                line=True,
                line_color="#ff7a1a",
            )
        ),
        look=dict(type="channel_fader" if id == "fader_cap" else "crossfader"),
        dims=dict(
            base_above_panel=ph(z0, "underside above the plate", src, 0.6),
            own_height=drw(14.9, "G4", "cap alone, from the rear", 0.2),
            top_w=ph(18.8, "near the top", tol=0.4),
            top_d=ph(6.6, "near the top", tol=0.5),
            line_w=ph(0.95, "orange sheet between two black halves", tol=0.2),
        ),
        profile=dict(
            kind="two outlines and a sheet", solids=cap_solids(z0, False), base="top plate", c="photo", src="MR+G4", tol=0.5
        ),
        material="two plastic halves with a soft-touch skin, orange sheet between them",
        colour="#161719",
        finish="matt black, orange line over the top and down both ends",
        refs=refs,
        maker_part="AJ9174",
        detail=[
            "Two black halves with an orange sheet between them that stands proud by a hair.",
            "The maker's molecule sign is pressed 0.4 mm into both long faces: keep eight plain round dents or leave it blank.",
            "Long faces slightly hollow, top edge sags 0.4 in the middle.",
        ],
        **kw,
    )


cap(
    "fader_cap",
    "Fader cap of the channels",
    0.5,
    "MR",
    "14.5 to 15.5 above the plate on three caps",
    [("MR", "three caps close up"), ("G4", "from above, from the rear"), ("W35", "cap close up"), ("W33", "end view")],
    motion=dict(kind="slide", axis="y", travel_mm=drw(61, "G4", "first to last scale line", 0.5)),
    build=[
        "Loft from the 20 x 9.6 foot to the 18.8 x 6.6 top.",
        "Orange sheet 0.95 in the middle.",
        "Eight shallow round dents on the long faces.",
    ],
    unknown=["stem under the cap"],
)
cap(
    "xfader_cap",
    "Fader cap of the crossfader",
    1.8,
    "MR",
    "16.2 to 17.2 above the plate",
    [("MR", "close up"), ("W35", "close up"), ("G4", "from above, from the rear")],
    motion=dict(kind="slide", axis="x", travel_mm=est(45, "slot 58.7 less the stem", 4)),
    same_as="fader_cap",
    build=["The same cap turned by 90 degrees, 1.3 mm higher."],
    unknown=["stem under the cap"],
)
P.part(
    "channel_fader",
    "Channel fader below the plate: two steel rods with a black slider",
    "other",
    dict(w=est(12, "from the opened fader", 2), d=est(88, "rods longer than the slot", 6), h=est(12, "body", 3)),
    look=dict(type="fader"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[12, 86, 1.0], at=[0, 0, -13], colour="#1a1608")]
        + [dict(cyl=[2.4, 84], at=[x, -42, -8], axis=[0, 1, 0], colour="#c9cacb", metal=True) for x in (-3.5, 3.5)]
        + [dict(box=[11, 12, 6], at=[0, 0, -10], colour="#151516"), dict(box=[2.6, 5, 8.6], at=[0, 0, -6.0], colour="#19191a")],
        base="top plate",
        c="est",
        src="W4",
        tol=3,
    ),
    material="steel rods, carbon track on a yellow board",
    colour="#c9cacb",
    finish="bright",
    refs=[("W4", "opened fader"), ("MR", "dark slot")],
    build=["Two rods 7 mm apart, slider, stem through the slot."],
    unknown=["all sizes: only a photo at an angle"],
)
P.part(
    "crossfader_unit",
    "Crossfader module below the plate",
    "other",
    dict(w=est(78, "body of this class", 3), d=est(13, "body of this class", 3), h=est(30, "body of this class", 10)),
    look=dict(type="fader"),
    dims=dict(screw_spacing=ph(65.1, "x 116.1 and 181.2")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[77, 13, 28], at=[0, 0, -33], colour="#141415"),
            dict(box=[8, 1.8, 7.5], at=[7, 0, -5.5], colour="#2a2a2b"),
        ],
        base="top plate",
        c="est",
        src="SONO",
        tol=3,
    ),
    material="metal and plastic",
    colour="#141415",
    finish="black",
    refs=[("SONO", "spare module"), ("FCAP", "spare module"), ("INNO", "screws 65 mm apart: any fader of that standard fits")],
    build=["Block under the slot."],
    unknown=["body sizes"],
)

# ---- 10. sockets -------------------------------------------------------------------------------------------------------------
P.part(
    "xlr_female",
    "XLR female mic socket in the top plate",
    "socket",
    dict(dia=drw(22.5, "G4", "outer ring", 0.1), h=drw(0.8, "G4", "collar above the plate, as the rear ones", 0.3)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        opening_dia=drw(22.3, "G4", "hole", 0.3),
        insert_dia=drw(15.8, "G4", "insert", 0.2),
        hole_dia=drw(2.6, "G4", "three contacts", 0.2),
        hole_radius=drw(4.0, "G4", "from the middle", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.6, 0.8], [11.0, 0.8], [11.25, 0.5], [11.25, -14], [9.6, -14], [9.6, 0.8]], colour="#1a1a1b"),
            dict(cyl=[19.4, 1], at=[0, 0, -14], colour="#0b0b0c"),
            dict(cyl=[15.8, 13.6], at=[0, 0, -13.5], bevel=0.3, colour="#1d1d1e"),
        ]
        + [dict(cyl=[2.6, 20], at=[x, y, -9], cut=True) for x, y in ((-4.0, 0), (4.0, 0), (0, -4.0))]
        + [dict(box=[3.4, 2.0, 12], at=[0, 8.4, -12], colour="#202021")],
        base="top plate",
        c="drw",
        src="G4",
        tol=0.4,
    ),
    standard="xlr_female_pcb_neutrik",
    material="black plastic",
    colour="#1a1a1b",
    finish="satin",
    refs=[("G4", "from above"), ("W32", "real unit"), ("NTK", "sizes of the type"), ("HERO", "rear left corner")],
    detail=["Latch tab toward the player."],
    build=["Ring, insert with three holes, latch tab."],
)


def rca(id, name, out, colour, inner, refs, barrel=8.3, top=False, **kw):
    P.part(
        id,
        name,
        "socket",
        {
            "dia": drw(11.0, "G4", "collar", 0.1),
            "h" if top else "protrude": drw(out, "G4", "seen on the drawing beyond the wall", 0.2),
        },
        look=dict(type="socket", style="rca"),
        dims=dict(
            barrel_dia=drw(barrel, "G4", "sleeve", 0.2),
            **(dict(opening_dia=est(11.2, "hole in the top plate", 0.3)) if top else {}),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.1, 5.5, -1.5, 0.6), colour="#121213"),
                dict(
                    rz=[
                        [2.95, out - 0.4],
                        [3.3, out],
                        [3.9, out],
                        [4.15, out - 0.3],
                        [4.15, -1.5],
                        [2.95, -1.5],
                        [2.95, out - 0.4],
                    ],
                    colour=colour,
                    metal=True,
                ),
                dict(rz=ring(1.7, 2.95, -1.5, out - 0.9), colour=inner),
                dict(cyl=[3.4, 0.3], at=[0, 0, -1.8], colour="#060606"),
            ],
            base="wall",
            c="drw",
            src="G4",
            tol=0.3,
        ),
        standard="rca_jack_pcb",
        material="plated sleeve, coloured insulator",
        colour=colour,
        finish="polished",
        refs=refs,
        build=["Collar, sleeve, coloured insulator with a hole."],
        **kw,
    )


rca(
    "rca_red",
    "RCA socket, red insulator (right)",
    6.2,
    "#d8b25a",
    "#c8261e",
    [("W44", "from behind"), ("W26", "from the side"), ("G4", "sizes"), ("MKREAR", "real unit")],
)
rca(
    "rca_white",
    "RCA socket, white insulator (left)",
    6.2,
    "#d8b25a",
    "#ecebe6",
    [("W44", "from behind"), ("W26", "from the side"), ("G4", "sizes")],
    same_as="rca_red",
)
rca(
    "rca_digital",
    "RCA socket of the digital inputs, black insulator",
    5.8,
    "#cfcfcd",
    "#161617",
    [("W45", "four in a row"), ("G4", "sizes"), ("MKREAR", "real unit")],
    same_as="rca_red",
)
rca(
    "rca_top",
    "RCA socket in the top plate (line in)",
    5.5,
    "#cfcfcd",
    "#161617",
    [("W32", "both on the real unit"), ("G4", "from above, from the rear"), ("W40", "at the left edge")],
    same_as="rca_red",
    top=True,
)
P.part(
    "booth_jack",
    "6.35 mm booth output with hexagon nut",
    "socket",
    dict(dia=drw(12.7, "G4", "over the corners", 0.2), protrude=drw(6.9, "G4", "nut 1.8 and bush", 0.3)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=drw(11.0, "G4", "across flats", 0.1),
        nut_t=drw(1.8, "G4", "nut", 0.2),
        bush_dia=drw(9.0, "G4", "bush", 0.3),
        bore_dia=drw(6.6, "G4", "hole", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexa(11.0), h=1.8, colour=NICKEL, metal=True),
            dict(cyl=[9.0, 6.9], bevel=0.4, colour=NICKEL, metal=True),
            dict(cyl=[6.6, 20], at=[0, 0, -8], cut=True),
            dict(cyl=[6.6, 0.4], at=[0, 0, -8], colour="#050505"),
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    standard="jack_6_35_nut",
    material="nickel-plated nut and bush",
    colour=NICKEL,
    finish="bright",
    refs=[("G4", "nut from behind and above"), ("W43", "close up"), ("MKREAR", "gold tone on a real unit")],
    build=["Hexagon nut, bush, bore."],
)
P.part(
    "phones_jack",
    "6.35 mm headphone socket with hexagon nut and black washer",
    "socket",
    dict(dia=ph(15.4, "black washer", tol=0.6), h=ph(3.6, "nut top above the plate", tol=0.5)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        opening_dia=est(9.6, "hole for the bush", 0.6),
        nut_af=drw(11.0, "G4", "across flats", 0.2),
        washer_dia=ph(15.4, "washer; black disc of 11.8 on the drawing", tol=0.6),
        bore_dia=drw(6.6, "G4", "hole", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(4.7, 7.7, 0, 1.0), colour="#141415"),
            dict(xy=hexa(11.0), h=2.6, at=[0, 0, 1.0], colour=CHROME, metal=True),
            dict(cyl=[6.6, 20], at=[0, 0, -8], cut=True),
            dict(cyl=[9.4, 1], at=[0, 0, -9], colour="#050505"),
        ],
        base="top plate",
        c="photo",
        src="MR",
        tol=0.4,
    ),
    standard="jack_6_35_nut",
    material="chrome nut, black washer",
    colour=CHROME,
    finish="mirror",
    refs=[("MR", "close up"), ("G4", "nut from above"), ("W23", "review unit: round black nut instead")],
    detail=["Studio unit: bright hexagon nut on a black washer. The review unit of DJWORX has a round black nut: both exist."],
    build=["Washer, hexagon nut with a chamfered bore."],
)
P.part(
    "jack_3_5",
    "3.5 mm socket",
    "socket",
    dict(dia=drw(6.5, "G4", "bush", 0.2), h=ph(0.6, "just above the plate", tol=0.5)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=drw(6.7, "G4", "hole", 0.2), bore_dia=drw(3.6, "G4", "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.8, -3], [3.25, -3], [3.25, 0.3], [2.95, 0.6], [2.3, 0.6], [1.8, 0.2], [1.8, -3]], colour=NICKEL, metal=True
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -3], colour="#050505"),
        ],
        base="top plate",
        c="photo",
        src="MR",
        tol=0.4,
    ),
    standard="jack_3_5_thread",
    material="nickel-plated bush",
    colour=NICKEL,
    finish="bright",
    refs=[("MR", "beside the headphone sign"), ("W23", "close up"), ("G4", "from above")],
    build=["Smooth ring with a rounded bore."],
)
P.part(
    "deck_start_jack",
    "3.5 mm deck start socket",
    "socket",
    dict(dia=drw(8.0, "G4", "ring nut", 0.1), protrude=est(1.2, "ring nut on the wall", 0.6)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bush_dia=drw(6.0, "G4", "bush", 0.1), bore_dia=drw(3.6, "G4", "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=ring(3.0, 4.0, 0, 1.0), colour="#8a8b8c", metal=True),
            dict(rz=ring(1.8, 3.0, -3, 1.2), colour="#1a1a1b"),
            dict(cyl=[3.6, 0.3], at=[0, 0, -3], colour="#050505"),
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.5,
    ),
    standard="jack_3_5_thread",
    material="plated ring nut, black bush",
    colour="#8a8b8c",
    finish="satin",
    refs=[("G4", "four in a row"), ("MKREAR", "real unit"), ("W43", "two of them")],
    build=["Ring nut with two flats, black bush."],
    unknown=["how far it stands out"],
)
P.part(
    "xlr_male",
    "XLR male output",
    "socket",
    dict(dia=drw(22.5, "G4", "collar", 0.1), protrude=drw(0.8, "G4", "beyond the wall", 0.2)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=drw(16.4, "G4", "inside", 0.3),
        pin_dia=drw(2.4, "G4", "pins", 0.1),
        pin_radius=drw(4.0, "G4", "from the middle", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.2, 0.8], [11.0, 0.8], [11.25, 0.5], [11.25, -14], [8.2, -14], [8.2, 0.8]], colour="#1a1a1b"),
            dict(cyl=[17, 1.0], at=[0, 0, -14], colour="#141415"),
        ]
        + [
            dict(cyl=[2.4, 11.5], at=[x, y, -13.3], bevel=0.7, colour="#cfcfcd", metal=True)
            for x, y in ((-4.0, 0), (4.0, 0), (0, 4.0))
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    standard="xlr_male_pcb_neutrik",
    material="black plastic, silver pins",
    colour="#1a1a1b",
    finish="satin",
    refs=[("G4", "both"), ("W43", "both close up"), ("NTK", "sizes of the type"), ("MKREAR", "real unit")],
    build=["Collar, cup, three pins."],
    unknown=["cup depth"],
)
P.part(
    "lnph_switch",
    "Push switch LN / PH, square white cap",
    "button",
    dict(
        w=drw(6.7, "G4", "cap", 0.2),
        hgt=drw(6.7, "G4", "cap", 0.2),
        protrude=drw(2.8, "G4", "beyond the wall, out position", 0.3),
    ),
    look=dict(type="switch", style="square white latching"),
    dims=dict(frame_w=drw(7.5, "G4", "hole", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.5, 7.5, 0.05], colour="#0b0b0c"), dict(box=[6.7, 6.7, 2.8], r=0.3, bevel=0.3, colour="#dcdcd8")],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    material="white plastic",
    colour="#dcdcd8",
    finish="satin",
    motion=dict(kind="latch", axis="z", travel_mm=est(2.2, "latching push switch", 0.8)),
    refs=[("W26", "both from the side"), ("W44", "from behind"), ("G4", "hole and cap")],
    detail=["White on the review unit, grey on the later used unit: both exist."],
    build=["White block in a square hole."],
)
P.part(
    "rj45",
    "X:LINK socket RJ45, shielded",
    "socket",
    dict(w=drw(17.0, "G4", "shield", 0.2), hgt=drw(12.9, "G4", "shield", 0.2), protrude=drw(0.3, "G4", "beyond the wall", 0.2)),
    look=dict(type="socket", style="rj45"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[17.0, 12.9, 14.3], at=[0, 0, -14], r=0.2, colour="#c9caca", metal=True),
            dict(box=[12.0, 7.4, 16], at=[0, 0.6, -10], cut=True),
            dict(box=[7.0, 3.2, 16], at=[0, 4.6, -10], cut=True),
            dict(box=[12, 9, 0.3], at=[0, 1, -10], colour="#101011"),
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.4,
    ),
    standard="rj45_shielded",
    material="metal shield",
    colour="#c9caca",
    finish="bright",
    refs=[("G4", "from behind"), ("W5", "close up"), ("W45", "straight on")],
    detail=["Clip slot at the bottom."],
    build=["Metal block with the stepped opening."],
)
P.part(
    "usb_b",
    "USB 2.0 type B socket",
    "socket",
    dict(w=drw(12.2, "G4", "shield", 0.2), hgt=drw(11.5, "G4", "shield", 0.2), protrude=drw(0.3, "G4", "beyond the wall", 0.3)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.2, 11.5, 12.3], at=[0, 0, -12], r=0.3, colour="#c9caca", metal=True),
            dict(
                xy=[[-4.2, 3.9], [4.2, 3.9], [4.2, -2.3], [2.5, -3.9], [-2.5, -3.9], [-4.2, -2.3]], h=16, at=[0, 0, -9], cut=True
            ),
            dict(box=[5.6, 3.2, 9], at=[0, 0, -9.5], colour="#e6e6e2"),
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.3,
    ),
    standard="usb_b_pcb",
    material="metal shield, white tongue",
    colour="#c9caca",
    finish="bright",
    refs=[("G4", "from behind"), ("W5", "above X:LINK, with a cable"), ("G45", "rear view with the digital sockets")],
    build=["Metal block, bevelled opening, tongue."],
)
P.part(
    "usb_a",
    "USB type A socket under the top plate",
    "socket",
    dict(
        w=drw(7.5, "G4", "opening, inner line", 0.1),
        d=drw(14.5, "G4", "opening, inner line", 0.1),
        h=photo(0.05, "MR", "nothing stands above the plate: the shield ends 2.0 below it", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        opening_w=drw(7.7, "G4", "opening", 0.2),
        opening_d=drw(14.7, "G4", "opening", 0.2),
        shield_below_plate=photo(2.0, "MR", "rear edge of the shield", 0.4),
        shield_w=photo(5.7, "MR+W24", "fits the picture at this depth", 0.4),
        shield_d=photo(13.1, "MR+W24", "fits the picture at this depth", 0.5),
        tongue_w=drw(1.8, "G4", "tongue", 0.1),
        tongue_d=drw(10.5, "G4", "tongue", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.7, 13.1, 12.0], at=[0, 0, -14.0], r=0.4, colour="#b9babb", metal=True),
            dict(box=[5.1, 12.5, 16], at=[0, 0, -13.4], cut=True),
            dict(box=[1.8, 10.5, 9], at=[0.9, 0, -12.2], colour="#141415"),
        ],
        base="top plate",
        c="photo",
        src="MR+G4",
        tol=0.4,
    ),
    standard="usb_a_vertical",
    material="metal shield, black tongue",
    colour="#b9babb",
    finish="bright",
    refs=[("W24", "close up"), ("G4", "from above"), ("MKTOP", "used unit from above")],
    build=["Metal frame, tongue toward the right wall."],
)
IW, IH = 30.8, 22.7
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(
        w=drw(30.8, "G4", "front rim", 0.2), hgt=drw(22.7, "G4", "front rim", 0.2), protrude=est(2.5, "rim before the wall", 1.0)
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        screw_spacing=drw(40.1, "G4", "x 236.8 and 276.9", 0.1),
        cavity_w=drw(24.0, "G4", "opening", 0.2),
        cavity_h=drw(16.2, "G4", "opening", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.8], [0.6, 2.5]], w=30.8, d=22.7, r=4.0, colour="#151516"),
            dict(xy=[[-12, -8.1], [12, -8.1], [12, 3.2], [7.0, 8.1], [-7.0, 8.1], [-12, 3.2]], h=20, at=[0, 0.3, -12], cut=True),
            dict(box=[25, 17, 0.5], at=[0, 0.3, -12], colour="#0c0c0d"),
        ]
        + [
            dict(box=[2.0, 4.0, 11], at=[x, y, -12], colour="#cfcfcd", metal=True)
            for x, y in ((-8.0, -2.0), (8.0, -2.0), (0, 2.0))
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.4,
    ),
    standard="iec_c14_panel_40mm",
    material="black plastic, metal pins",
    colour="#151516",
    finish="satin",
    refs=[("G4", "from behind"), ("W43", "close up"), ("IEC", "holes 40 mm apart"), ("MKREAR", "real unit")],
    build=["Rounded rim, bevelled cavity, three flat pins."],
)
P.part(
    "fuse_holder",
    "Fuse holder with a slotted cap",
    "other",
    dict(dia=drw(13.5, "G4", "rim", 0.1), protrude=est(3.0, "cap before the wall", 1.5)),
    look=dict(type="fuse"),
    dims=dict(cap_dia=drw(10.0, "G4", "cap", 0.3), slot_w=drw(2.0, "G4", "slot", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [6.75, 0], [6.75, 1.4], [6.3, 1.9], [5.3, 1.9], [5.0, 3.0], [0, 3.0]], colour="#141415"),
            dict(box=[9, 1.8, 3], at=[0, 0, 1.8], cut=True),
        ],
        base="rear wall",
        c="drw",
        src="G4",
        tol=0.6,
    ),
    standard="fuse_holder_5x20",
    material="black plastic",
    colour="#141415",
    finish="satin",
    refs=[("G4", "from behind"), ("W43", "beside the inlet"), ("MKREAR", "real unit")],
    build=["Rim, cap, slot for a coin."],
    unknown=["how far it stands out"],
)
P.part(
    "power_button",
    "Power switch, round latching button",
    "button",
    dict(dia=drw(9.8, "G4", "cap", 0.2), protrude=ph(4.0, "stands out when off", "MKREAR", 2.0)),
    look=dict(type="button", style="round black latching"),
    dims=dict(hole_dia=drw(10.1, "G4", "hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [4.9, 0], [4.9, 3.4], [4.5, 4.0], [0, 3.9]], colour="#171718")],
        base="rear wall",
        c="drw",
        src="G4",
        tol=1.0,
    ),
    material="black plastic",
    colour="#171718",
    finish="satin",
    motion=dict(kind="latch", axis="z", travel_mm=est(3.0, "latching switch", 1.0)),
    refs=[("G4", "from behind"), ("MKREAR", "real unit"), ("CREAR", "straight on")],
    build=["Round button with a soft edge."],
    unknown=["how far it stands out"],
)
EP = [[0, 0], [2.9, 0], [2.9, 2.0], [8.0, 2.0], [8.4, 2.4], [8.4, 7.6], [8.0, 8.0], [0, 8.0]]
P.part(
    "earth_post",
    "Earth screw with a knurled head",
    "terminal",
    dict(
        dia=ph(16.8, "head, compared with the RCA pitch beside it", "MKREAR", 1.0),
        protrude=est(8.0, "thumb screw DIN 464 M4", 2.0),
    ),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(socket_dia=drw(5.8, "G4", "bush under the head", 0.2)),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="photo", src="MKREAR", tol=1.2),
    standard="ground_terminal_knurled_din464_m4",
    material="steel, nickel plated",
    colour="#d0d1d2",
    finish="turned face, straight knurl",
    refs=[
        ("MKREAR", "big silver head"),
        ("W25", "seen from above at the right"),
        ("G4", "bush only: the head is not drawn"),
        ("X24", "a like thumb screw on the sister"),
    ],
    build=["Turn the outline, knurl the rim."],
    unknown=["length"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "other",
    dict(
        w=drw(7.0, "G4", "slot", 0.1), hgt=drw(3.0, "G4", "slot", 0.1), protrude=est(0.05, "a hole; drawn as a black plate", 0.05)
    ),
    look=dict(type="slot"),
    profile=dict(
        kind="solids", solids=[dict(box=[7.0, 3.0, 0.05], r=1.0, colour="#050505")], base="rear wall", c="drw", src="G4", tol=0.1
    ),
    material="hole",
    colour="#050505",
    finish="dark",
    refs=[("G4", "slot under the lock sign"), ("KENS", "7 x 3 mm"), ("MKREAR", "real unit")],
    build=["Rounded slot 7 x 3 through the wall."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=drw(29.9, "G4", "black field", 0.1), hgt=drw(7.0, "G4", "black field", 0.1), protrude=est(0.1, "label", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids", solids=[dict(box=[29.9, 7.0, 0.1], colour="#d9d9d5")], base="rear wall", c="drw", src="G4", tol=0.1
    ),
    material="paper or foil",
    colour="#d9d9d5",
    finish="matt; leave it blank",
    refs=[("G4", "field"), ("MKREAR", "label with a bar code"), ("W43", "review unit")],
    build=["Thin plate."],
)
P.part(
    "bag",
    "Padded shoulder bag (supplied)",
    "other",
    dict(w=est(400, "fits the unit", 40), d=est(430, "fits the unit", 40), h=est(150, "fits the unit", 40)),
    look=dict(type="bag"),
    profile=dict(kind="solids", solids=[dict(box=[400, 430, 150], r=30, bevel=15)], base="floor", c="est", src="BAG", tol=40),
    material="black nylon, orange lining",
    colour="#161617",
    finish="woven",
    refs=[("BAG", "on a table"), ("W46", "open, with its orange lining")],
    build=["Left out of the scene."],
    unknown=["all sizes"],
)

# ---- 11. places: case and screws ------------------------------------------------------------------------------------------------
P.place("case_pan", "body", 160, 179, F0)
P.place("top_cover", "cover", 160, 179, H - 2.0)
P.place("bottom_plate", "bottom", 160, 179, FOOT, parent="body")
for i, x in enumerate((drw(40.0, "G46", "under the rear view", 0.4), drw(280.0, "G46", "under the rear view", 0.4))):
    for j, y in enumerate((est(40, "taken as in x: no side view", 10), est(318, "taken as in x: no side view", 10))):
        P.place("foot", f"foot_{'lr'[i]}{'rf'[j]}", x, y, 0, parent="body")
SCR = [
    (80, 6.5),
    (240, 6.5),
    (6.5, 80),
    (313.5, 80),
    (53.5, 96.7),
    (157.5, 96.7),
    (267.3, 96.7),
    (86, 180.5),
    (138.03, 180.5),
    (190.03, 180.5),
    (242.05, 180.5),
    (6.5, 288),
    (313.7, 288),
    (88, 310.7),
    (140, 310.7),
    (192, 310.7),
    (22, 325.7),
    (266.6, 325.7),
]
for k, (x, y) in enumerate(SCR):
    P.place(
        "plate_screw",
        f"plate_screw_{k + 1}",
        drw(x, "G4", "centre", 0.1),
        drw(y, "G4", "centre", 0.1),
        h_,
        face="top",
        parent="cover",
    )
for n, x in (("l", 116.1), ("r", 181.2)):
    P.place(
        "fader_screw",
        "xfader_screw_" + n,
        ph(x, "head centre"),
        ph(340.3, "head centre"),
        h_ - 0.4 - 1.5,
        face="top",
        parent="cover",
    )
for n, x in (("l", 79.0), ("r", 241.2)):
    P.place(
        "plate_screw",
        "front_screw_" + n,
        ph(x, "head centre", "MR+MKFRONT"),
        358,
        ph(84.2, "head centre", "MR+MKFRONT", 0.6),
        face="front",
        parent="body",
    )
for k, y in enumerate((60.0, 179.0, 298.0)):
    for s, x in (("left", 0.0), ("right", 320.0)):
        P.place(
            "side_screw",
            f"{s}_screw_{k + 1}",
            x,
            photo(y, "SIS", "three of them, evenly spaced about the middle", 2.0),
            photo(75.0, "SIS", "on the upper edge of the field, 17 to 18 below the top; 72 to 75 on XSIDE", 2.0),
            face=s,
            parent="body",
        )
for k, z in enumerate((79.0, 19.0)):
    for s, x in (("left", 0.0), ("right", 320.0)):
        P.place(
            "panel_screw",
            f"{s}_rear_screw_{k + 1}",
            x,
            photo(20.0, "SIS", "near the rear corner", 2.0),
            photo(z, "SIS", "near the rear corner", 1.5),
            face=s,
            parent="body",
        )
RZ = lambda z: drw(z + F0, "G4", "rear view, shell bottom + 5.76", 0.4)
for k, (x, z) in enumerate(
    ((230.9, 74.7), (89.12, 74.71), (295.65, 45.41), (23.23, 39.33), (175.19, 29.34), (276.9, 25.6), (236.8, 25.6))
):
    P.place("panel_screw", f"rear_screw_{k + 1}", drw(x, "G4", "centre", 0.1), 0, RZ(z), face="rear", parent="body")
for k, (x, z) in enumerate(
    (
        (277.95, 61.6),
        (258.2, 41.7),
        (247.95, 61.6),
        (228.2, 41.7),
        (216.05, 53.0),
        (156.0, 53.0),
        (128.05, 53.0),
        (100.0, 53.0),
        (72.05, 53.0),
        (111.6, 27.3),
        (83.2, 27.3),
        (52.5, 23.8),
    )
):
    P.place("socket_screw", f"rear_socket_screw_{k + 1}", drw(x, "G4", "centre", 0.15), 0, RZ(z), face="rear", parent="body")
P.place(
    "socket_screw", "mic_screw_1", drw(13.3, "G4", "centre", 0.1), drw(9.1, "G4", "centre", 0.1), h_, face="top", parent="cover"
)
P.place(
    "socket_screw",
    "mic_screw_2",
    drw(33.16, "G4", "centre", 0.1),
    drw(29.04, "G4", "centre", 0.1),
    h_,
    face="top",
    parent="cover",
)

# ---- 12. places: top controls ----------------------------------------------------------------------------------------------------
MIC, FL_, FR_, MA, FXC, HP, XF = "Mic / line", "Filter 1", "Filter 2", "Master", "FX display", "Headphones", "Crossfader"


def knb(part, id, x, y, sec, name, label=None, nut=True, **kw):
    P.put(part, id, at(x, y), sec, name, **({"label": label} if label else {}), **kw)
    if nut:
        P.place("pot_nut", id + "_nut", drw(x, "G4", "centre", 0.1), drw(y, "G4", "centre", 0.1), H, face="top", parent="cover")


P.put("xlr_female", "mic.xlr", at(23.2, 19.1), MIC, "Microphone in", label="MIC")
P.put("push_switch", "mic.mic_line", at(18.7, 37.13), MIC, "Mic or line", label="MIC LINE")
P.put("rca_top", "mic.line_l", at(18.9, 52.1), MIC, "Line in, left", label="L")
P.put("rca_top", "mic.line_r", at(32.92, 52.1), MIC, "Line in, right", label="R")
P.put("led_green", "mic.signal", at(25.9, 61.1), MIC, "Signal LED")
knb("knob_small", "mic.gain", 22.04, 73.65, MIC, "Mic gain", "GAIN", scale=dict(kind="figures", from_deg=-150, to_deg=150))
knb("knob_small", "mic.hf", 22.04, 93.67, MIC, "Mic high EQ", "HF", scale=dict(kind="ticks", from_deg=-150, to_deg=150))
knb("knob_small", "mic.lf", 22.04, 113.65, MIC, "Mic low EQ", "LF", scale=dict(kind="ticks", from_deg=-150, to_deg=150))
P.put("led_red", "mic.peak", at(16.05, 124.7), MIC, "Mic peak LED", label="PK!")
P.put("key_red", "mic.cue", at(25.75, 137.7), MIC, "Mic cue", label="CUE")
knb("knob_small", "mic.level", 22.04, 155.7, MIC, "Mic level", "LEVEL", scale=dict(kind="figures", from_deg=-150, to_deg=150))
P.put("key_green", "mic.on", at(25.75, 172.7), MIC, "Mic channel on", label="CH ON")
P.put("slide_switch", "mic.route", at(22.05, 189.7), MIC, "Mic to the mix or through channel 1", label="MIX")
P.put("key_orange", "midi_shift", at(25.75, 207.65), "MIDI", "MIDI shift layer", label="MIDI SHIFT", manual_ref="p.41")
P.put("led_red", "ch1.mic_led", at(53.5, 55.1), "Channel 1", "Mic runs through channel 1", label="MIC")
FXW = ("DLY", "VRB", "RES", "MOD", "DMG")
FXN = ("Delay", "Reverb", "Resonator", "Modulator", "Damage")
CY = [292.4, 281.0, 285.8, 277.9]
for n, dx in enumerate(CH, 1):
    c, f = f"ch{n}", f"fx{n}"
    S1, S2 = f"Channel {n}", f"FX {n}"
    for k, x in enumerate((46.0, 51.1, 56.2, 61.2)):
        P.put("led_green", f"{c}.input_led_{k + 1}", at(x + dx, 10.4), S1, f"Input {k + 1} chosen", label=str(k + 1))
    P.put("select_knob", f"{c}.input_select", at(53.5 + dx, 27.6), S1, "Input select", label="INPUT SELECT", rot_deg=-45)
    knb("knob_small", f"{c}.trim", 78.05 + dx, 20.64, S1, "Trim", "TRIM", scale=dict(kind="ticks", from_deg=-150, to_deg=150))
    P.put("led_red", f"{c}.peak", at(75.0 + dx, 30.6), S1, "Peak LED", label="PK!")
    knb("knob_eq_blue", f"{c}.hf", 75.02 + dx, 45.6, S1, "High EQ", "HF", scale=dict(kind="segments", from_deg=-150, to_deg=150))
    knb(
        "knob_eq_blue",
        f"{c}.mf",
        53.5 + dx,
        71.15,
        S1,
        "Mid EQ / filter resonance",
        "MF RES",
        scale=dict(kind="segments", from_deg=-150, to_deg=150),
    )
    knb("knob_eq_red", f"{c}.lf", 75.02 + dx, 96.62, S1, "Low EQ", "LF", scale=dict(kind="segments", from_deg=-150, to_deg=150))
    P.put("toggle_small", f"{c}.source", at(53.5 + dx, 46.6), S1, "Analogue, USB or digital input", label="USB")
    P.put("toggle_small", f"{c}.eq_mode", at(75.02 + dx, 71.15), S1, "Isolator, EQ or filter mode", label="EQ")
    knb("encoder", f"{f}.time", 52.03 + dx, 125.12, S2, "Effect time; push: effect on", "TIME")
    P.put("beats_display", f"{f}.beats", at(73.2 + dx, 126.45), S2, "Beats", label="BEATS")
    P.put("led_red", f"{f}.roll", at(80.5 + dx, 138.1), S2, "Roll LED", label="ROLL ON")
    for k, y in enumerate((141.42, 152.92, 164.43, 175.93, 187.42)):
        P.put("oval_key", f"{f}.{FXW[k].lower()}", at(52.03 + dx, y), S2, FXN[k], cap_text=FXW[k])
    P.put("select_key", f"{f}.select", at(52.03 + dx, 201.1), S2, "Select the effect type", label="SELECT")
    knb(
        "knob_small",
        f"{f}.expression",
        81.06 + dx,
        165.65,
        S2,
        "Expression",
        "EXPRESSION",
        scale=dict(kind="ticks", from_deg=-150, to_deg=150),
    )
    knb(
        "knob_drywet",
        f"{f}.drywet",
        76.05 + dx,
        195.6,
        S2,
        "Dry / wet",
        "DRY WET",
        scale=dict(kind="ticks", from_deg=-150, to_deg=150),
    )
    P.put("toggle_large", f"{c}.filter_assign", at(52.03 + dx, 217.66), S1, "To filter 1, off or filter 2", label="FILTER")
    P.put("toggle_large", f"{c}.xfade_assign", at(52.03 + dx, 227.71), S1, "To crossfader side X, off or Y", label="XFADE")
    P.put("key_red", f"{c}.cue", at(75.75 + dx, 222.4), S1, "Cue", label="CUE")
    P.put(
        "meter_13",
        f"{c}.meter",
        at(52.03 + dx, 274.35),
        S1,
        f"Level meter channel {n}",
        leds=dict(count=13, pitch=MP, y0=243.8, columns=[round(52.03 + dx, 2)], dia=3.0, colors=MC, values=MV),
    )
    P.put(
        "fader_cap",
        f"{c}.fader",
        (drw(68.0 + dx, "G4", "middle of the slot", 0.1), drw(281.0, "G4", "cap as drawn", 0.2)),
        S1,
        f"Channel fader {n}",
        slot=dict(x=round(68.0 + dx, 2), y0=245.2, y1=316.2, w=4.0),
        scale=dict(
            x0=round(57.0 + dx, 2), x1=round(62.0 + dx, 2), y0=249.8, y1=311.0, ticks=15, line_mm=0.35, major_line_mm=0.65
        ),
    )
    P.place(
        "channel_fader",
        f"{c}.fader_body",
        drw(68.0 + dx, "G4", "middle of the slot", 0.1),
        drw(280.7, "G4", "middle of the slot", 0.1),
        H,
        parent="cover",
    )
for n, x in enumerate((64.75, 92.8, 203.4, 231.45), 1):
    P.put("key_green", f"ch{n}.fx_on", at(x, 340.15), f"Channel {n}", f"Channel {n} effect on", label=f"CH{n} FX ON")
for s, xk, xb, g in ((1, 22.04, 25.75, FL_), (2, 266.6, 270.4, FR_)):
    f = f"filter{s}"
    knb("knob_large", f + ".res", xk, 235.67, g, "Filter resonance", "RES", scale=dict(kind="ticks", from_deg=-150, to_deg=150))
    for w, y, nm in (("HPF", 257.0, "High pass"), ("BPF", 275.2, "Band pass"), ("LPF", 293.2, "Low pass")):
        P.put("key_orange", f"{f}.{w.lower()}", at(xb, y), g, nm, label=w)
    knb("knob_large", f + ".freq", xk, 314.7, g, "Filter frequency", "FREQ", scale=dict(kind="dots", from_deg=-135, to_deg=120))
    P.put("key_blue", f + ".on", at(xb, 340.15), g, "Filter on", label="FILTER ON")
P.put(
    "xfader_cap",
    "xfader.fader",
    (est(148.65, "middle of the slot; 154 on the studio photo, 148.5 drawn", 1.0), ph(340.1, "middle of the slot", "MR+G4", 0.3)),
    XF,
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=340.1, x0=119.3, x1=178.0, w=4.0),
)
P.place("crossfader_unit", "xfader.fader_body", ph(148.65, "middle between the screws"), 340.1, H, parent="cover")
for s, x in (("l", 260.8), ("r", 273.8)):
    P.put(
        "meter_13",
        "master.meter_" + s,
        at(x, 44.95),
        MA,
        "Master meter " + ("left" if s == "l" else "right"),
        leds=dict(count=13, pitch=MP, y0=14.4, columns=[x], dia=3.0, colors=MC, values=MV),
    )
P.put("usb_a", "master.usb", at(296.5, 27.85), MA, "USB for service and settings")
P.put("led_green", "master.usb_led", at(292.9, 41.6), MA, "USB LED")
knb("knob_small", "master.mix", 302.58, 63.65, MA, "Mix level", "MIX", scale=dict(kind="figures", from_deg=-150, to_deg=150))
knb(
    "knob_small", "master.booth", 302.58, 89.62, MA, "Booth level", "BOOTH", scale=dict(kind="figures", from_deg=-150, to_deg=150)
)
P.put("lcd", "display", at(276.6, 158.6), FXC, "Display")
knb("encoder", "display.fx_adj", 302.58, 140.16, FXC, "Adjust the effect; push: next view", "FX ADJ")
knb("encoder", "display.fx_time", 302.58, 177.19, FXC, "Effect time, select and adjust; push: tap / enter", "FX TIME")
P.put("key_orange", "display.menu", at(276.85, 208.25), FXC, "Menu", label="MENU")
knb("knob_small", "phones.mix", 302.6, 232.2, HP, "Cue / mix", "CUE MIX", scale=dict(kind="ticks", from_deg=-150, to_deg=150))
knb(
    "knob_small",
    "phones.monitor",
    302.58,
    256.7,
    HP,
    "Monitor level",
    "MONITOR",
    scale=dict(kind="figures", from_deg=-150, to_deg=150),
)
P.put("phones_jack", "phones.jack_6_35", at(300.8, 278.7), HP, "Headphones 6.35 mm", label="PHONES")
P.put("jack_3_5", "phones.jack_3_5", at(295.29, 298.73), HP, "Headphones 3.5 mm")
P.put("toggle_small", "curve.ch_fader", at(302.6, 316.7), XF, "Channel fader curve", label="CH FADER")
P.put("toggle_small", "curve.xfader", at(302.6, 336.7), XF, "Crossfader curve", label="XFADER")

# ---- 13. places: rear --------------------------------------------------------------------------------------------------------------
rz_ = lambda x, z, tol=0.1: (drw(x, "G4", "centre on the rear view", tol), RZ(z))
P.put(
    "xlr_male",
    "rear.main_l",
    rz_(268.05, 51.66),
    "Rear",
    "Main mix out, left",
    face="rear",
    label="LEFT",
    group_label="MAIN MIX OUT",
)
P.put(
    "xlr_male",
    "rear.main_r",
    rz_(238.04, 51.66),
    "Rear",
    "Main mix out, right",
    face="rear",
    label="RIGHT",
    group_label="MAIN MIX OUT",
)
P.put(
    "rca_red", "rear.record_r", rz_(209.03, 60.06), "Rear", "Record out, right", face="rear", label="R", group_label="RECORD OUT"
)
P.put(
    "rca_white", "rear.record_l", rz_(209.03, 46.04), "Rear", "Record out, left", face="rear", label="L", group_label="RECORD OUT"
)
P.put(
    "booth_jack",
    "rear.booth_l",
    rz_(188.05, 58.02),
    "Rear",
    "Booth out, left",
    face="rear",
    label="LEFT",
    group_label="BOOTH OUT",
)
P.put(
    "booth_jack",
    "rear.booth_r",
    rz_(170.07, 58.02),
    "Rear",
    "Booth out, right",
    face="rear",
    label="RIGHT",
    group_label="BOOTH OUT",
)
for n, x in ((4, 149.05), (3, 121.06), (2, 93.07), (1, 65.08)):
    P.put(
        "rca_red",
        f"rear.analogue_{n}_r",
        rz_(x, 60.06),
        "Rear",
        f"Analogue in {n}, right",
        face="rear",
        label="R",
        group_label="ANALOGUE IN",
    )
    P.put(
        "rca_white",
        f"rear.analogue_{n}_l",
        rz_(x, 46.04),
        "Rear",
        f"Analogue in {n}, left",
        face="rear",
        label="L",
        group_label="ANALOGUE IN",
    )
for n, x in ((3, 109.0), (2, 81.0)):
    P.put("lnph_switch", f"rear.lnph_{n}", rz_(x, 53.0), "Rear", f"Line or phono, input {n}", face="rear", label="LN / PH")
for n, x in ((4, 118.48), (3, 104.5), (2, 90.2), (1, 76.2)):
    P.put(
        "rca_digital",
        f"rear.digital_{n}",
        rz_(x, 18.32),
        "Rear",
        f"Digital in {n}",
        face="rear",
        label=str(n),
        group_label="DIGITAL IN",
    )
for n, x in ((4, 171.49), (3, 158.5), (2, 145.45), (1, 132.5)):
    P.put(
        "deck_start_jack",
        f"rear.deck_start_{n}",
        rz_(x, 12.9),
        "Rear",
        f"Deck start {n}",
        face="rear",
        label=str(n),
        group_label="DECK STARTS",
    )
P.put(
    "rca_digital", "rear.record_digital", rz_(59.5, 16.84), "Rear", "Record digital out", face="rear", label="RECORD DIGITAL OUT"
)
P.put("rj45", "rear.xlink", rz_(41.4, 16.45), "Rear", "X:LINK", face="rear")
P.put("usb_b", "rear.usb", rz_(19.7, 16.25), "Rear", "USB 2.0 to the computer", face="rear", label="USB 2.0")
P.put("iec_inlet", "rear.mains", rz_(256.85, 25.6), "Rear", "Mains in", face="rear", label="AC MAINS IN ~")
P.put("fuse_holder", "rear.fuse", rz_(223.85, 16.65), "Rear", "Fuse", face="rear", label="FUSE")
P.put("power_button", "rear.power", rz_(289.87, 25.9), "Rear", "Power", face="rear", label="ON")
P.place("earth_post", "rear.earth", drw(27.2, "G4", "bush centre", 0.2), 0, RZ(56.0), face="rear", parent="body")
P.place("lock_slot", "rear.lock_slot", drw(298.1, "G4", "slot centre", 0.1), 0, RZ(59.7), face="rear", parent="body")
P.place("serial_label", "rear.serial_label", drw(292.75, "G4", "field centre", 0.1), 0, RZ(10.5), face="rear", parent="body")
P.place("bag", "bag", 160, 700, 0, shown=False)


# ---- 14. printing on the top -------------------------------------------------------------------------------------------------------
def say(w, x0, y0, x1, y1, dx=0.0, color=WHITE, **kw):
    """a word: the box round its letters on the drawing; where the letters are drawn in one piece with others the read box is used"""
    try:
        q = T.box(x0 + dx - 0.15, y0 - 0.15, x1 + dx + 0.15, y1 + 0.15)
        if q.h > 0.8 * (y1 - y0) and q.w > 0.85 * (x1 - x0):
            return P.text(w, q, color=color, **kw)
    except SystemExit:
        pass
    P.print(
        "printed_text", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], "G4", text=w, size_mm=round(y1 - y0, 2), color=color, **kw
    )


MICW = [
    ("MIC", 32.4, 7.7, 37.7, 10.0),
    ("MIC", 27.0, 34.0, 32.3, 36.3),
    ("LINE", 27.0, 37.1, 33.0, 39.2),
    ("L", 18.3, 43.5, 19.7, 45.6),
    ("LINE", 23.0, 43.5, 29.1, 45.6),
    ("R", 32.2, 43.5, 33.9, 45.6),
    ("GAIN", 28.3, 63.8, 35.4, 66.0),
    ("HF", 28.3, 85.3, 31.9, 87.5),
    ("LF", 28.3, 105.4, 31.2, 107.5),
    ("0", 21.5, 83.4, 22.4, 85.0),
    ("0", 21.6, 103.4, 22.5, 105.0),
    ("PK!", 9.4, 123.7, 13.2, 125.7),
    ("CUE", 10.8, 136.4, 16.3, 138.6),
    ("LEVEL", 28.5, 146.7, 36.8, 148.9),
    ("CH", 11.3, 170.0, 15.0, 172.1),
    ("ON", 11.1, 172.8, 15.2, 175.0),
    ("MIX", 14.0, 193.8, 19.3, 196.0),
    ("CH1", 24.6, 193.8, 29.8, 196.0),
    ("20Hz", 11.5, 325.1, 16.3, 327.1),
    ("20kHz", 26.9, 327.6, 33.0, 329.7),
    ("20Hz", 256.3, 325.0, 261.1, 327.0),
    ("20kHz", 271.5, 327.6, 277.7, 329.6),
    ("FREQ", 27.1, 300.3, 33.5, 303.1),
    ("FREQ", 271.7, 300.2, 278.1, 303.1),
    ("CH1 FX ON", 57.3, 347.5, 72.2, 349.8),
    ("CH2 FX ON", 85.3, 347.5, 100.3, 349.8),
    ("CH3 FX ON", 195.8, 347.5, 210.9, 349.8),
    ("CH4 FX ON", 223.8, 347.5, 238.9, 349.8),
    ("FILTER ON", 18.8, 347.5, 32.7, 349.8),
    ("FILTER ON", 263.3, 347.5, 277.3, 349.8),
    ("MIX", 300.1, 73.5, 305.4, 75.7),
    ("BOOTH", 297.6, 99.7, 307.5, 102.0),
    ("FX ADJ", 298.0, 127.8, 307.4, 130.1),
    ("FX TIME", 297.4, 161.4, 308.2, 163.6),
    ("TAP", 300.1, 187.0, 305.4, 189.2),
    ("MONITOR", 295.7, 265.7, 309.3, 268.1),
    ("PHONES", 292.2, 287.6, 298.6, 288.6),
    ("CH FADER", 295.8, 320.5, 309.7, 322.7),
    ("XFADER", 296.7, 340.6, 308.0, 342.7),
    ("MIX", 265.6, 78.9, 269.8, 81.0),
    ("L", 259.6, 78.8, 260.7, 80.9),
    ("R", 273.9, 78.8, 275.3, 80.9),
    ("CUE", 257.5, 82.6, 261.9, 84.8),
    ("SPLIT", 264.6, 82.6, 270.7, 84.8),
    ("PRG", 273.0, 82.6, 277.4, 84.8),
]
for w, *b in MICW:
    say(w, *b)
for w, *b in (
    ("MIDI", 9.0, 204.9, 15.3, 207.1),
    ("SHIFT", 8.2, 207.7, 16.3, 210.0),
    ("MENU", 272.7, 198.5, 281.0, 200.7),
    ("SEL/ADJ", 298.5, 165.0, 306.6, 167.2),
    ("ENTER", 299.6, 193.3, 305.8, 195.3),
):
    say(w, *b, color=ORANGE)
px = lambda w, x0, y0, x1, y1, dx=0.0, color=WHITE, **kw: P.print(
    "printed_text", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], "G4", text=w, size_mm=round(y1 - y0, 2), color=color, **kw
)
for w, *b in (
    ("-15", 12.5, 99.7, 15.4, 101.3),
    ("+15", 28.6, 99.7, 31.9, 101.3),
    ("-15", 12.5, 119.7, 15.4, 121.3),
    ("+15", 28.6, 119.7, 31.9, 121.4),
    ("TOGGLE VIEW", 294.4, 150.0, 308.3, 151.9),
    ("(HOLD) RESET", 294.3, 190.4, 308.2, 192.3),
    ("CUE", 293.6, 239.9, 299.2, 242.0),
    ("MIX", 305.9, 239.9, 311.3, 242.0),
    ("X", 106.7, 337.7, 110.0, 342.8),
    ("Y", 187.6, 337.7, 190.9, 342.8),
    ("RES", 28.8, 225.4, 33.8, 227.6),
    ("RES", 273.8, 225.4, 278.7, 227.6),
    ("MILD", 12.5, 245.4, 17.0, 247.1),
    ("WILD", 27.2, 245.4, 31.9, 247.1),
    ("MILD", 257.1, 245.4, 261.6, 247.1),
    ("WILD", 271.8, 245.4, 276.5, 247.1),
):
    px(w, *b)
for x in (0.0, 244.7):
    for w, y, wd in (("HPF", 253.8, 4.9), ("BPF", 271.8, 4.6), ("LPF", 289.7, 4.4)):
        px(w, 10.7, y, 10.7 + wd, y + 2.3, x)
CHW = [
    ("INPUT", 45.0, 34.8, 52.5, 36.7),
    ("SELECT", 53.3, 34.7, 62.4, 36.7),
    ("ANA", 44.5, 47.9, 50.1, 49.8),
    ("DIG", 57.4, 47.9, 61.9, 49.8),
    ("TRIM", 82.0, 10.3, 89.0, 12.5),
    ("0", 77.5, 10.3, 78.5, 11.9),
    ("HF", 78.7, 34.0, 82.2, 36.1),
    ("LF", 78.8, 85.3, 81.7, 87.6),
    ("MF", 57.2, 59.5, 61.2, 61.7),
    ("MIN", 66.6, 54.0, 69.9, 55.6),
    ("MAX", 79.5, 54.0, 83.6, 55.6),
    ("MIN", 45.1, 79.5, 48.4, 81.2),
    ("MAX", 58.0, 79.5, 62.0, 81.2),
    ("MIN", 66.5, 105.2, 69.9, 106.8),
    ("MAX", 79.5, 105.2, 83.5, 106.8),
    ("ISO", 78.3, 65.3, 81.5, 67.3),
    ("EQ", 78.3, 70.1, 80.9, 72.4),
    ("TIME", 48.5, 113.2, 55.4, 115.4),
    ("ON", 42.0, 114.9, 46.2, 117.1),
    ("BEATS", 66.5, 114.5, 79.9, 116.7),
    ("ROLL ON", 65.6, 136.8, 77.6, 139.1),
    ("EXPRESSION", 72.5, 173.7, 89.9, 176.0),
    ("SELECT", 46.9, 205.1, 57.2, 207.3),
    ("DRY", 66.9, 207.4, 72.7, 209.7),
    ("WET", 78.9, 207.5, 85.1, 209.7),
    ("FILTER", 47.7, 211.4, 56.6, 213.5),
    ("1", 42.4, 216.4, 43.5, 218.7),
    ("2", 60.2, 216.4, 61.8, 218.7),
    ("OFF", 49.3, 221.5, 54.7, 223.8),
]
for n, dx in enumerate(CH, 1):
    for w, *b in CHW:
        say(w, *b, dx=dx)
    say("RES", 62.3, 59.5, 67.2, 61.7, dx=dx, color=ORANGE)
    say("FILTER", 78.3, 75.1, 84.6, 77.1, dx=dx, color=ORANGE)
    for k, (x0, x1) in enumerate(((45.1, 46.3), (50.1, 51.7), (55.1, 56.8), (60.2, 62.0))):
        px(str(k + 1), x0, 5.2, x1, 7.6, dx)
    for w, *b in (
        ("-10", 69.0, 26.7, 71.6, 28.3),
        ("+10", 84.3, 26.7, 87.6, 28.3),
        ("PK!", 69.0, 29.8, 71.6, 31.4),
        ("USB", 51.4, 49.9, 56.1, 51.9),
        ("X", 42.2, 226.7, 43.8, 228.9),
        ("Y", 60.2, 226.7, 61.9, 228.9),
        ("XFADE", 47.3, 231.6, 56.7, 233.7),
        ("CUE", 72.7, 229.8, 78.8, 232.1),
        (f"FX-{n}", 70.2, 146.7, 87.8, 150.9),
    ):
        px(w, *b, dx)
    px("KS", 85.0, 204.9, 87.5, 206.6, dx, color=ORANGE)
    for k, v in enumerate(MV):
        w = {1: 1.4, 2: 3.0, 3: 3.9}[len(v)] - (0.4 if v == "PK!" else 0)
        px(v, 48.3 - w, 243.8 + MP * k - 0.95, 48.3, 243.8 + MP * k + 0.95, dx)
    for k, (w, y) in enumerate(zip(FXW, (141.42, 152.92, 164.43, 175.93, 187.42))):
        P.print(
            "printed_text",
            [48.4 + dx, y - 1.45, 55.7 + dx, y + 1.45],
            "W3",
            text=w,
            size_mm=2.9,
            level=1.02,
            color="#ff8a1f",
            title=f"letters of the {w} key, lit from below",
        )
say("MIC", 56.1, 53.9, 61.3, 56.1)
for k, v in enumerate(MV):
    w = {1: 1.4, 2: 3.0, 3: 3.8}[len(v)]
    px(v, 267.4 - w / 2, 14.4 + MP * k - 0.95, 267.4 + w / 2, 14.4 + MP * k + 0.95)
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]


def figures(cx, cy, n, r=8.35, h=1.6):
    for i in range(n + 1):
        a = -150 + 300 * i / n
        x, y = pol((cx, cy), r, a)
        w = 1.0 if i < 10 else 1.95
        px(str(i), x - w / 2, round(y - h / 2, 2), x + w / 2, round(y + h / 2, 2))


for c in ((22.04, 73.65), (302.58, 63.65), (302.58, 89.62)):
    figures(*c, 10)
figures(22.04, 155.7, 10, 7.6)
figures(302.58, 256.7, 11)
line = lambda pts, w, what, src="G4", face="top", color=WHITE, **kw: P.print(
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
frame = lambda x0, y0, x1, y1, r, what, color=WHITE, w=0.36, face="top", src="G4": P.print(
    "printed_frame", [round(x0, 2), y0, round(x1, 2), y1], src, face=face, color=color, line_mm=w, corner_r=r, title=what
)
ticks = lambda cx, cy, r0, r1, w, what, step=30: P.print(
    "printed_ticks",
    [round(cx - r1, 2), round(cy - r1, 2), round(cx + r1, 2), round(cy + r1, 2)],
    "G4",
    centre=[round(cx, 2), cy],
    r0=r0,
    r1=r1,
    marks=[[a, w] for a in range(-150, 151, step)],
    color=WHITE,
    title=what,
)
for cx, cy, r0, r1, w in [
    (22.04, 93.67, 6.3, 8.2, 0.35),
    (22.04, 113.65, 6.3, 8.2, 0.35),
    (302.6, 232.2, 6.3, 8.1, 0.35),
    (22.04, 235.67, 7.6, 9.6, 0.42),
    (266.6, 235.67, 7.6, 9.6, 0.42),
] + [
    q
    for dx in CH
    for q in ((78.05 + dx, 20.64, 6.4, 8.2, 0.35), (81.06 + dx, 165.65, 6.3, 8.1, 0.35), (76.05 + dx, 195.6, 10.7, 12.4, 0.35))
]:
    ticks(cx, cy, r0, r1, w, "knob scale")
for n, dx in enumerate(CH, 1):
    for cx, cy in ((75.1 + dx, 45.5), (53.5 + dx, 70.9), (75.1 + dx, 96.55)):
        g = 1.6
        P.print(
            "printed_arc",
            [round(cx - 9, 2), round(cy - 9, 2), round(cx + 9, 2), round(cy + 9, 2)],
            "G4",
            centre=[round(cx, 2), cy],
            r_outer=9.0,
            arcs=[dict(a0=round(-150 + 30 * k + g, 1), a1=round(-120 + 30 * k - g, 1), w0=2.9, w1=2.9) for k in range(10)]
            + [dict(a0=151.6, a1=208.4, w0=2.9, w1=2.9)],
            color=WHITE,
            title="EQ ring: ten segments and a closed piece at the front",
        )
    P.print(
        "printed_arc",
        [round(43.48 + dx, 2), 116.57, round(60.58 + dx, 2), 133.67],
        "G4",
        centre=[round(52.03 + dx, 2), 125.12],
        r_outer=8.55,
        arcs=[dict(a0=0, a1=359.9, w0=2.05, w1=2.05)],
        color=ORANGE,
        title="orange ring round the TIME encoder",
    )
    P.print(
        "printed_arc",
        [round(63.4 + dx, 2), 183.0, round(88.7 + dx, 2), 208.3],
        "G4",
        centre=[round(76.05 + dx, 2), 195.6],
        r_outer=12.2,
        arcs=[dict(a0=122, a1=146, w0=1.5, w1=1.5)],
        color=ORANGE,
        title="KS arc: kill switch range of the DRY/WET knob",
    )
    frame(41.9 + dx, 2.8, 65.1 + dx, 52.8, 3.4, "INPUT SELECT frame")
    frame(42.95 + dx, 239.8, 56.0 + dx, 308.7, 3.2, "meter frame")
    frame(40.8 + dx, 136.1, 62.4 + dx, 209.6, 3.0, "effect key frame", color=ORANGE)
    if True:
        a = OUT("F2028", dx)
        a = [q for i, q in enumerate(a) if i == 0 or q != a[i - 1]]
        line(a, 0.36, "BEATS frame with its step")
    for i in ("F2006", "F2007", "F2008", "F2009"):
        P.print(
            "printed_icon",
            T[i].rect if not dx else [round(float(v) + (dx if k % 2 == 0 else 0), 2) for k, v in enumerate(T[i].rect)],
            "G4",
            icon="line from an input LED toward the INPUT SELECT knob",
            outline=OUT(i, dx),
            color=WHITE,
        )
    ax, tri = 0, lambda pts, what: P.print(
        "printed_icon",
        [round(min(p[0] for p in pts), 2), min(p[1] for p in pts), round(max(p[0] for p in pts), 2), max(p[1] for p in pts)],
        "G4",
        icon=what,
        outline=[[round(p[0], 2), p[1]] for p in pts],
        color=WHITE,
    )
    tri([[43.0 + dx, 117.6], [45.5 + dx, 117.6], [44.25 + dx, 119.7]], "arrow down: push")
    for y in (217.65, 227.75):
        tri([[47.0 + dx, y - 1.35], [47.0 + dx, y + 1.35], [44.7 + dx, y]], "arrow left")
        tri([[57.1 + dx, y - 1.35], [57.1 + dx, y + 1.35], [59.3 + dx, y]], "arrow right")
    P.print(
        "printed_lines",
        [round(57.0 + dx, 2), 249.4, round(62.0 + dx, 2), 311.3],
        "G4",
        points=[
            [round(57.0 + dx, 2), y, round(62.0 + dx, 2), y]
            for y in (254.2, 258.6, 263.0, 267.5, 271.9, 276.3, 280.8, 285.2, 289.6, 294.0, 298.4, 302.8, 306.8)
        ],
        line_mm=0.35,
        color=WHITE,
        title="fader scale",
    )
    for y in (249.8, 310.9):
        line([[57.0 + dx, y], [62.0 + dx, y]], 0.65, "fader scale, end line")
    for s in (-1, 1):
        line(
            [
                [round(78.05 + dx + s * 3.2, 2), 26.0],
                [round(78.05 + dx + s * 4.1, 2), 27.7],
                [round(78.05 + dx + s * 6.0, 2), 27.7],
            ],
            0.35,
            "end tick that runs on to its figure",
        )
for y in (93.67, 113.65):
    for s in (-1, 1):
        line(
            [[22.04 + s * 3.0, y + 5.2], [22.04 + s * 4.0, y + 7.0], [22.04 + s * 6.0, y + 7.0]],
            0.35,
            "end tick that runs on to its figure",
        )
P.print(
    "printed_fill", [23.9, 49.1, 28.0, 55.1], "G4", color=WHITE, corner_r=0.05, title="white bar that joins the two line sockets"
)
frame(6.35, 199.95, 35.45, 215.35, 3.0, "MIDI SHIFT frame", color=ORANGE)
frame(248.95, 115.2, 317.3, 219.0, 3.0, "display frame")
frame(286.0, 220.4, 317.3, 305.3, 3.0, "headphone frame")
frame(289.4, 10.3, 303.7, 44.9, 3.0, "USB frame")
line([q for i, q in enumerate(OUT("F976")) if i == 0 or q != OUT("F976")[i - 1]], 0.36, "master meter frame, wider at the front")
for i, what in (
    ("F730", "section line round channels 1 to 4, left side"),
    ("F735", "section line"),
    ("F739", "section line"),
    ("F740", "section line"),
    ("F736", "line from the MIC LED to the MIX / CH1 switch"),
    ("F2022", "USB sign"),
):
    P.print("printed_icon", T[i].rect, "G4", icon=what, outline=OUT(i), color=WHITE)
for x, y0, y1 in ((142.45, 5.9, 109.8), (194.45, 5.9, 109.8), (142.45, 113.1, 233.8), (194.45, 113.1, 233.8)):
    line([[x, y0], [x, y1]], 0.36, "section line between two channels")
line(
    [
        [194.45, 233.8],
        [194.8, 235.4],
        [196.0, 236.4],
        [197.4, 236.75],
        [247.7, 236.75],
        [249.2, 237.4],
        [250.0, 238.4],
        [250.2, 239.8],
        [250.2, 352.2],
    ],
    0.36,
    "section line, right side",
)
for x0, x1, z in ((261.8, 264.7, 79.95), (270.6, 273.3, 79.95), (262.5, 264.4, 83.85), (270.8, 272.4, 83.85)):
    line([[x0, z], [x1, z]], 0.25, "dash")
for dx in (0.0, 244.6):
    P.print(
        "printed_dots",
        [10.3 + dx, 301.9, 36.6 + dx, 327.1],
        "G4",
        points=[[14.8 + dx, 321.85]],
        dot_mm=2.0,
        color=WHITE,
        title="FREQ dot 1: the dots grow clockwise",
    )
    for k, (x, y, d) in enumerate(
        (
            (11.65, 314.7, 2.7),
            (14.6, 307.3, 3.0),
            (22.05, 303.75, 3.7),
            (29.95, 306.7, 4.55),
            (33.87, 314.66, 5.5),
            (30.8, 323.5, 6.9),
        ),
        2,
    ):
        P.print(
            "printed_dots",
            [round(x + dx - d / 2, 2), y - d / 2, round(x + dx + d / 2, 2), y + d / 2],
            "G4",
            points=[[round(x + dx, 2), y]],
            dot_mm=d,
            color=WHITE,
            title=f"FREQ dot {k}",
        )
    line(
        [
            [10.5 + dx, 260.1],
            [11.7 + dx, 257.5],
            [12.1 + dx, 257.2],
            [12.6 + dx, 257.6],
            [12.9 + dx, 257.75],
            [15.6 + dx, 257.75],
        ],
        0.35,
        "high pass curve",
    )
    line(
        [
            [10.0 + dx, 278.2],
            [11.8 + dx, 278.2],
            [12.6 + dx, 275.8],
            [13.0 + dx, 275.5],
            [13.4 + dx, 275.8],
            [14.2 + dx, 278.2],
            [16.0 + dx, 278.2],
        ],
        0.35,
        "band pass curve",
    )
    line(
        [[10.9 + dx, 294.0], [13.4 + dx, 294.0], [13.9 + dx, 293.6], [14.3 + dx, 293.5], [14.7 + dx, 294.0], [15.9 + dx, 296.4]],
        0.35,
        "low pass curve",
    )
for y in (150.0, 190.3):
    pts = [[308.7, y], [311.3, y], [310.0, y + 2.1]]
    P.print("printed_icon", [308.7, y, 311.3, y + 2.1], "G4", icon="arrow down: push", outline=pts, color=WHITE)
line(
    [
        [307.6, 278.7],
        [308.9, 278.7],
        [309.7, 279.0],
        [310.0, 280.0],
        [310.0, 297.4],
        [309.6, 298.4],
        [308.5, 298.7],
        [299.3, 298.7],
    ],
    0.35,
    "line that joins the two headphone sockets",
)
P.print(
    "printed_icon",
    [291.9, 289.4, 298.7, 294.5],
    "G4",
    icon="headphones",
    outline=arc(295.3, 292.4, 3.0, 180, 360, 12),
    line_mm=0.5,
    color=WHITE,
)
for x in (292.55, 298.05):
    P.print(
        "printed_fill", [x - 0.55, 292.3, x + 0.55, 294.5], "G4", color=WHITE, corner_r=0.3, title="ear cup of the headphone sign"
    )
for pts in (
    [[294.0, 309.6], [297.4, 307.5]],
    [[300.9, 309.2], [303.1, 308.5], [304.3, 307.4]],
    [[308.8, 309.4], [310.0, 309.0], [310.7, 307.4]],
    [[296.0, 310.2], [299.0, 312.5]],
    [[302.6, 310.2], [302.6, 312.5]],
    [[309.8, 310.2], [306.4, 312.5]],
    [[293.8, 328.4], [298.0, 329.5]],
    [[293.8, 329.5], [298.0, 328.4]],
    [[300.3, 327.9], [304.8, 327.9]],
    [[301.6, 328.0], [300.4, 330.2]],
    [[303.6, 328.0], [304.8, 330.2]],
    [[307.35, 330.2], [307.35, 327.9], [311.75, 327.9], [311.75, 330.2]],
    [[296.0, 330.4], [299.0, 332.6]],
    [[302.6, 330.4], [302.6, 332.6]],
    [[309.8, 330.4], [306.4, 332.6]],
):
    line(pts, 0.35, "fader curve sign")
for y0, up in ((34.95, 1.3), (38.55, 0.6)):
    line([[23.8, y0 + 1.33 if up > 1 else 39.15], [26.0, y0 + 1.33 if up > 1 else 39.15]], 0.12, "switch sign, base")
    P.print("printed_fill", [24.3, y0, 25.5, y0 + up], "G4", color=WHITE, corner_r=0.02, title="switch sign: out / in")
P.brand([255.5, 106.3, 309.2, 113.6], "G4", "maker name")
P.brand([111.5, 318.9, 185.4, 327.6], "G4", "model name with its sign")

# ---- 15. printing on the walls --------------------------------------------------------------------------------------------------------
# rear words are read in the drawing at 12 px per mm: u from the left as seen from behind, z from the shell bottom
RB = lambda a: [round(320 - a[2], 2), round(a[1] + F0, 2), round(320 - a[0], 2), round(a[3] + F0, 2)]
p1 = lambda x0, y0, x1, y1: [x0 / 12, 88 - y1 / 12, x1 / 12, 88 - y0 / 12]
p2 = lambda x0, y0, x1, y1: [155 + x0 / 12, 88 - y1 / 12, 155 + x1 / 12, 88 - y0 / 12]


def rear(w, r, color=WHITE, **kw):
    b = RB(r)
    P.print("printed_text", b, "G4", face="rear", text=w, size_mm=round(b[3] - b[1], 2), color=color, **kw)


for w, *b in (
    ("MAIN MIX OUT", 696, 222, 917, 248),
    ("LEFT", 587, 263, 657, 286),
    ("RIGHT", 936, 263, 1029, 286),
    ("RECORD OUT", 1222, 221, 1418, 247),
    ("R", 1397, 271, 1415, 294),
    ("L", 1397, 438, 1412, 461),
    ("BOOTH OUT", 1600, 222, 1781, 248),
    ("LEFT", 1548, 263, 1618, 286),
    ("RIGHT", 1753, 263, 1846, 286),
    ("AVIS: RISQUE DE CHOC ELECTRIQUE", 1520, 479, 1854, 496),
    ("NE PAS OUVRIR.", 1612, 505, 1762, 521),
    ("OFF", 221, 677, 281, 700),
    ("0", 195, 714, 207, 733),
    ("I", 198, 760, 203, 778),
    ("ON", 228, 792, 275, 815),
    ("SERIAL No:", 148, 869, 252, 886),
    ("AC MAINS IN ~", 666, 898, 856, 920),
    ("100 - 240V~", 681, 931, 837, 951),
    ("47-63Hz ~ 30W MAX", 648, 964, 877, 984),
    ("FUSE", 988, 912, 1064, 936),
    ("100 - 240V~", 995, 960, 1107, 977),
    ("T500mAL 250V 20mm", 1127, 960, 1343, 977),
    ("CAUTION: FOR CONTINUED PROTECTION AGAINST RISK OF FIRE REPLACE FUSE WITH SAME TYPE AND RATING.", 148, 991, 1178, 1008),
    ("CAUTION", 1293, 639, 1430, 664),
    ("WARNING: THIS APPARATUS MUST BE EARTHED", 1243, 777, 1692, 794),
    ("CET APPAREIL DOIT ETRE MIS A LA TERRE", 1243, 802, 1627, 819),
    ("APPARATET MÅ TILKOPLES JORDET STIKKONTAKT", 1243, 827, 1710, 844),
    ("APPARATEN SKALL ANSLUTAS TILL JORDAT UTTAG", 1243, 853, 1714, 870),
    ("LAITE ON LIITETTÄVÄ SUOJAMAADOITUSKOSKET", 1243, 878, 1702, 895),
    ("TIMILLA VARUSTETTUUN PISTORASIAAN", 1243, 904, 1624, 921),
    ("4", 1829, 928, 1850, 950),
):
    rear(w, p1(*b))
for w, *b in (
    ("ANALOGUE IN", 591, 222, 802, 248),
    ("R", 257, 271, 275, 294),
    ("R", 593, 271, 611, 294),
    ("R", 929, 271, 947, 294),
    ("R", 1265, 271, 1283, 294),
    ("L", 257, 438, 272, 461),
    ("L", 593, 438, 608, 461),
    ("L", 929, 438, 944, 461),
    ("L", 1265, 438, 1280, 461),
    ("4", 257, 547, 276, 570),
    ("3", 593, 547, 611, 570),
    ("2", 929, 547, 947, 570),
    ("1", 1267, 547, 1279, 570),
    ("LN / PH", 633, 317, 714, 336),
    ("LN / PH", 969, 317, 1050, 336),
    ("DECK STARTS", 57, 807, 258, 832),
    ("3", 126, 928, 144, 950),
    ("2", 282, 928, 300, 950),
    ("1", 441, 928, 451, 950),
    ("DIGITAL IN", 733, 674, 891, 699),
    ("4", 624, 881, 643, 904),
    ("3", 792, 881, 810, 904),
    ("2", 964, 881, 982, 904),
    ("1", 1133, 881, 1145, 904),
    ("RECORD", 1206, 681, 1331, 704),
    ("DIGITAL", 1206, 711, 1328, 734),
    ("OUT", 1234, 740, 1298, 763),
    ("USB 2.0", 1702, 636, 1801, 656),
    ("ENGINEERED IN THE UK BY ALLEN & HEATH LIMITED", 1176, 991, 1658, 1008),
    ("MADE IN UK", 1717, 991, 1831, 1008),
    ("X:LINK", 1408, 733, 1572, 756),
):
    rear(w, p2(*b))
rear(
    "ATTENTION: REMPLACER PAR UN FUSIBLE STRICTEMENT IDENTIQUE EN VALEURS.",
    [1236 / 12, 88 - 1008 / 12, 155 + 138 / 12, 88 - 991 / 12],
)
rear("QUAD FX CORE", [155 + 1197 / 12, 88 - 200 / 12, 155 + 1820 / 12, 88 - 155 / 12])
for k, w in enumerate(
    (
        "THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES.",
        "OPERATION IS SUBJECT TO THE FOLLOWING TWO",
        "CONDITIONS: (1)THIS DEVICE MAY NOT CAUSE",
        "HARMFUL INTERFERENCE, AND (2) THIS DEVICE MUST",
        "ACCEPT ANY INTERFERENCE RECEIVED, INCLUDING",
        "INTERFERENCE THAT MAY CAUSE UNDESIRED",
        "OPERATION.",
    )
):
    e = (475, 400, 371, 442, 416, 362, 57)[k]
    rear(w, [1800 / 12, 88 - (637 + 25.4 * k) / 12, 155 + e / 12, 88 - (620 + 25.4 * k) / 12])


def rfr(r, what, gap=None, w=0.36):
    b = RB(r)
    frame(b[0], b[1], b[2], b[3], 1.8, what, face="rear")


for r, what in (
    ([38.4, 38.0, 95.6, 68.6], "MAIN MIX OUT frame, open at its words"),
    ([98.8, 38.0, 121.3, 68.6], "RECORD OUT frame"),
    ([123.6, 50.0, 158.5, 68.6], "BOOTH OUT frame"),
    ([160.1, 38.0, 264.0, 68.6], "ANALOGUE IN frame"),
    ([143.4, 6.4, 193.7, 19.9], "DECK STARTS frame"),
    ([194.9, 6.4, 251.4, 30.9], "DIGITAL IN frame"),
):
    rfr(r, what)
for r, what in (
    ([88.6, 24.7, 139.0, 36.4], "warning frame"),
    ([53.0, 8.3, 73.4, 11.2], "voltage frame"),
    ([82.1, 6.1, 112.6, 9.2], "fuse frame"),
):
    b = RB(r)
    frame(*b, 0.1, what, face="rear", w=0.25)
RK = dict(src="G4", face="rear")
line(
    [
        [320 - 11.4, 3.0 + F0],
        [320 - 11.4, 69.2 + F0],
        [320 - 11.8, 70.0 + F0],
        [320 - 12.8, 70.4 + F0],
        [320 - 307.2, 70.4 + F0],
        [320 - 308.2, 70.0 + F0],
        [320 - 308.6, 69.2 + F0],
        [320 - 308.6, 3.0 + F0],
    ],
    0.4,
    "frame line over the whole rear",
    **RK,
)
P.print(
    "printed_fill",
    RB(p1(1222, 672, 1508, 748)),
    "G4",
    face="rear",
    color=WHITE,
    corner_r=0.05,
    title="light field of the shock warning",
)
for k, (w, a, b) in enumerate((("RISK OF ELECTRIC SHOCK", 1232, 1499), ("DO NOT OPEN", 1295, 1436))):
    q = RB(p1(a, 685 + 27 * k, b, 706 + 27 * k))
    P.print("printed_text", q, "G4", face="rear", text=w, size_mm=round(q[3] - q[1], 2), color="#1c1d1f")
P.print(
    "printed_icon",
    RB(p1(1082, 635, 1210, 748)),
    "G4",
    face="rear",
    icon="warning triangle with a flash",
    outline=[[320 - 1082 / 12, 88 - 747 / 12 + F0], [320 - 1210 / 12, 88 - 747 / 12 + F0], [320 - 1146 / 12, 88 - 635 / 12 + F0]],
    color=WHITE,
)
P.print(
    "printed_icon",
    RB(p1(1524, 635, 1654, 748)),
    "G4",
    face="rear",
    icon="warning triangle with an exclamation mark",
    outline=[[320 - 1524 / 12, 88 - 747 / 12 + F0], [320 - 1654 / 12, 88 - 747 / 12 + F0], [320 - 1589 / 12, 88 - 635 / 12 + F0]],
    color=WHITE,
)
for x in (209.03, 149.05, 121.06, 93.07, 65.08):
    P.print(
        "printed_fill",
        [x - 3.0, 51.0 + F0, x + 3.0, 55.2 + F0],
        "G4",
        face="rear",
        color=WHITE,
        corner_r=0.05,
        title="white bar that joins a right and a left socket",
    )
for u in (207.0, 235.0):
    x = 320 - u
    line(
        [[x + 1.2, 41.45 + F0], [x - 2.3, 41.45 + F0], [x - 3.6, 42.2 + F0], [x - 4.0, 43.5 + F0], [x - 4.0, 48.6 + F0]],
        0.35,
        "line from the switch to its input",
        **RK,
    )
    for a, b in ((0.8, 1.4), (5.2, 0.8)):
        P.print(
            "printed_fill",
            [x - 1.1 - a, 57.9 + F0, x + 0.3 - a, 57.9 + b + F0],
            "G4",
            face="rear",
            color=WHITE,
            corner_r=0.02,
            title="switch sign: out / in",
        )
for r, what in (
    ([19.4, 26.5, 22.1, 29.1], "switch sign: out, off"),
    ([19.4, 23.2, 22.1, 24.5], "switch sign: in, on"),
    ([30.0, 44.1, 36.4, 45.6], "bar under the bin sign"),
):
    P.print("printed_fill", RB(r), "G4", face="rear", color=WHITE, corner_r=0.02, title=what)
for z in (26.5, 23.2):
    line([[320 - 18.5, z + F0], [320 - 23.0, z + F0]], 0.2, "switch sign, base", **RK)
line([[320 - 29.0, 54.4 + F0], [320 - 37.2, 46.3 + F0]], 0.25, "crossed-out bin", **RK)
line([[320 - 37.2, 54.4 + F0], [320 - 29.0, 46.3 + F0]], 0.25, "crossed-out bin", **RK)
line(
    [[320 - 30.9, 53.0 + F0], [320 - 31.8, 47.2 + F0], [320 - 34.8, 47.2 + F0], [320 - 35.5, 53.0 + F0], [320 - 30.9, 53.0 + F0]],
    0.25,
    "bin",
    **RK,
)
for u in (32.0, 36.4):
    line(
        [
            [320 - u - 0.0, 42.4 + F0],
            [320 - u + 1.7, 42.1 + F0],
            [320 - u + 2.6, 40.2 + F0],
            [320 - u + 1.7, 38.2 + F0],
            [320 - u, 37.9 + F0],
        ],
        0.55,
        "CE sign",
        **RK,
    )
line([[320 - 34.2, 40.2 + F0], [320 - 36.0, 40.2 + F0]], 0.55, "CE sign", **RK)
P.print("printed_fill", RB([20.3, 62.0, 23.6, 64.9]), "G4", face="rear", color=WHITE, corner_r=0.1, title="lock sign, body")
line(
    [
        [320 - 20.9, 64.9 + F0],
        [320 - 20.9, 65.7 + F0],
        [320 - 21.4, 66.4 + F0],
        [320 - 21.95, 66.6 + F0],
        [320 - 22.5, 66.4 + F0],
        [320 - 23.0, 65.7 + F0],
        [320 - 23.0, 64.9 + F0],
    ],
    0.45,
    "lock sign, shackle",
    **RK,
)
for a, b, z in ((289.4, 296.5, 47.2), (291.1, 294.9, 45.7), (292.4, 293.7, 44.2)):
    line([[320 - a, z + F0], [320 - b, z + F0]], 0.3, "earth sign", **RK)
line([[320 - 293.0, 47.2 + F0], [320 - 293.0, 49.1 + F0]], 0.3, "earth sign", **RK)
line([[320 - 296.5, 30.0 + F0], [320 - 305.0, 30.0 + F0]], 0.3, "USB sign, stem", **RK)
P.print(
    "printed_dots",
    [320 - 298.0, 29.2 + F0, 320 - 296.4, 30.8 + F0],
    "G4",
    face="rear",
    points=[[320 - 297.2, 30.0 + F0]],
    dot_mm=1.6,
    color=WHITE,
    title="USB sign, root",
)
line([[320 - 299.0, 30.0 + F0], [320 - 300.2, 31.4 + F0], [320 - 301.8, 31.4 + F0]], 0.3, "USB sign, branch", **RK)
line([[320 - 300.4, 30.0 + F0], [320 - 301.6, 28.5 + F0], [320 - 303.4, 28.5 + F0]], 0.3, "USB sign, branch", **RK)
P.brand(RB([13.4, 71.4, 73.6, 79.0]), "G4", "maker name", face="rear")
P.brand(RB([127.3, 71.4, 191.0, 79.0]), "G4", "model name with its sign", face="rear")
P.brand([68.1, 38.2, 250.7, 59.7], "MR", "model name with its sign, 182.5 long, pale grey", face="front")
P.brand([96.0, 38.0, 263.0, 62.0], "SIS", "maker name in large pale letters, y from the rear", face="right")
P.brand(
    [96.0, 38.0, 263.0, 62.0],
    "W32",
    "maker name in large pale letters, reads from the rear to the front (place taken from the right wall)",
    face="left",
)

# ---- 16. checks, pictures, gaps ----------------------------------------------------------------------------------------------------------
P.check("depth of the top drawing at 320 mm width", 358.08, 358, "G46", 0.3)
P.check(
    "height without knobs and feet: shell on the drawing 86.08 and bottom plate 1.9 on the photo, against the printed 88",
    87.98,
    88,
    "G46",
    0.5,
)
P.check("height with knobs and feet: 87.98 + 20.7 + 3.86 against the printed 113", 112.5, 113, "G46", 0.8)
P.check("crossfader screws apart (standard 65 mm)", 65.1, 65, "INNO", 1)
P.check("mains inlet screws apart", 40.1, 40, "IEC", 1)
P.check("RCA pitch on the rear", 14.02, 14.0, "X24", 0.6)
P.check("6.35 mm nut across flats", 11.0, 11.0, "NTK", 1)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "CTOP",
        "work/flat.json",
        note="picture straightened by us; 68 of 160 within 0.5 mm: knobs and caps that stand high shift with the perspective, flat keys and print fit; faders stand elsewhere; maker render of the early version: MIC ON for CH ON, RVB for VRB, AUX for the line input",
    )
for k, f in (
    ("MR", "cam-mr.json"),
    ("MKFRONT", "cam-mkfront.json"),
    ("MKTOP", "cam-mktop.json"),
    ("MKREAR", "cam-mkrear.json"),
    ("XSIDE", "cam-xside.json"),
):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, "work/" + f)
P.gaps = [
    "bottom: no picture of the underside was found (maker press set, DJWORX, MusicRadar, Digital DJ Tips, shops, used units in the Netherlands, Finland and Japan): the feet's distance from the front and rear, vents and screws of the bottom plate are estimated.",
    "right: no straight picture of the right wall; its field, slots, letters and black screws are measured on the sister Xone:DB2, which has the same case, and compared with the maker's angled picture of the DB4.",
    "left: only one dark photo shows part of the left wall (letters, two black screws). Its layout is taken from the right wall.",
    "The later used unit (MADE IN CHINA) also carries a test mark with number beside the earth screw, a fuse print T1AL 250V 20mm and an orange recycling sticker; the packet follows the maker's drawing (MADE IN UK, T500mAL).",
    "No service manual, exploded view or board drawing was found; the maker's support pages refuse the tool.",
    "Heights of the push switch, fuse cap, power button and earth screw are read from close-ups without a scale: 1 to 2 mm.",
    "The drawing on the maker's page 46 leaves out the bottom plate (1.9 mm): at the 320 mm width scale it gives 86.1 and 110.6 where the guide prints 88 and 113. The packet counts from the desk: foot 3.86, plate 1.9, shell 86.1 = 91.84 to the top face.",
]
P.brief = dict(
    summary="Heavy black steel four-channel mixer, 320 x 358 mm, tilted by nothing: a flat plate full of soft-touch knobs, chrome keys with a lit window, oval mirror keys, orange lines and rings, and one amber display.",
    start_from="allen-heath-xone-db2 (same case and most pieces) or allen-heath-xone-24 (same knobs).",
    new_shapes=[
        "Case with 10.5 mm corners, pressed fields and 18 slanted slots on three sides.",
        "Chrome rectangular key with a stepped window.",
        "Oval mirror key with lit letters.",
        "Fader cap made of two halves with an orange sheet.",
        "Fluted black-chrome input knob.",
        "Single LEDs that stand up through the plate.",
    ],
)
P.play = [
    "INPUT SELECT: which of the four inputs feeds this channel; ANA / USB / DIG: its kind.",
    "ISO / EQ / FILTER: what the three EQ knobs do. In FILTER mode MF is the resonance.",
    "TIME: effect time in beats, push for on. DLY, VRB, RES, MOD, DMG: kind of effect. SELECT: list of types on the display.",
    "EXPRESSION: depth of the effect. DRY / WET: mix; the last part (KS) works as a kill switch for the dry sound.",
    "FILTER 1 / OFF / 2 and XFADE X / OFF / Y: where the channel goes.",
    "HPF, BPF, LPF: filter kind, RES: MILD to WILD, FREQ: 20 Hz to 20 kHz, FILTER ON.",
    "CH FX ON: effect of the channel into the mix.",
    "MIDI SHIFT: the lower part becomes a MIDI controller.",
    "MIX / CH1: mic straight to the mix or through channel 1.",
    "Curve switches: three curves each for channel faders and crossfader.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
