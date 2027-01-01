"""DENON DJ DN-SC3900 packet. Run: /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-sc3900"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/sc3900em-om-20130513-en.pdf"
P.source(
    "DIM",
    MAN,
    page=55,
    title="Owner's manual p.49, Dimensions: plan, vector drawing at 1.411 mm per pt, true to the published 326.0 x 366.0",
    tag="drw",
    tol=0.1,
)
P.source("SIDE", MAN, page=55, title="Owner's manual p.49, Dimensions: right end, vector drawing", tag="drw", tol=0.1)
P.source("FRONT", MAN, page=15, title="Owner's manual p.9: front elevation, vector drawing", tag="drw", tol=0.1)
P.source("REAR", MAN, page=15, title="Owner's manual p.9: rear elevation, vector drawing", tag="drw", tol=0.1)
P.source("TOPN", MAN, page=12, title="Owner's manual p.6: top panel with the names of all controls")
P.source("M7", MAN, page=13, title="Owner's manual p.7: what the controls do")
P.source("M8", MAN, page=14, title="Owner's manual p.8: display")
P.source("M5", MAN, page=11, title="Owner's manual p.5: platter, slipmat, disc and clamp are put together")
P.source("SPEC", MAN, page=54, title="Owner's manual p.48: specifications")
B = lambda key, end, title, **k: P.source(key, end, title=title, **k)
B("FLAT", "digitaldjtips_denon-dj-sc3900-top.jpg", "Maker picture, straight from above, lights on", tag="photo", tol=0.5)
B("MREAR", "digitaldjtips_3900-rear1.jpg", "Maker picture, straight on the rear")
B("MANG", "digitaldjtips_Denon-DJ-Announces-SC3900-Player-Engine-DJ-Software-copy.jpg", "Maker picture, three-quarter view")
B("HERO", "bonedo_Teaser_Denon_SC3900_55.jpg", "Review photo: whole unit from the front left, 4,028 px")
B("OPEN", "bonedo_Lieferumfang_Denon_SC3900_10.jpg", "Review photo: contents of the box, well open, 4,226 px")
B("OPENF", "bonedo_Fronatl_noPlatter_Denon_SC3900_14.jpg", "Review photo: front with the platter taken off, 4,168 px")
B("LAST", "googleapis_Last_hinten_Denon_SC3900_56-2048x1204.jpg", "Review photo: whole unit from the rear left")
B("BACK", "googleapis_Backpanel_Denon_SC3900-2048x1205.jpg", "Review photo: rear")
B("LOOP", "bonedo_Autoloop_Denon_SC3900_43.jpg", "Review photo: loop and hot cue keys, hood, 4,261 px")
for k, e, t in (
    ("DISP", "Display_Denon_SC3900_54-2048x1204", "hood, display and SEL knob"),
    ("HOTC", "Hotcues_Denon_SC3900_49-2048x1205", "hot cue and USB keys"),
    ("KEYA", "Key_ADJust_Denon_SC3900_39-2048x1204", "TAP, PITCH BEND, KEY ADJUST"),
    ("MON2", "Montage_2_Denon_SC3900_19-2048x1204", "platter from above"),
    ("MON3", "Montage_3_Denon_SC3900_20-2048x1204", "platter without slipmat"),
    ("MON4", "Montage_4_Denon_SC3900_21-2048x1204", "slipmat on the platter"),
    ("MON5", "Montage_5_Denon_SC3900_22-2048x1204", "control disc from below"),
    ("MON6", "Montage_6_Denon_SC3900_23-2048x1204", "front with disc and clamp"),
    ("MON8", "Montage_8_Denon_SC3900_25-2048x1204", "hex key at the clamp"),
    ("MOTO", "Motorstart_Denon_SC3900_52-2048x1204", "START TIME and STOP TIME knobs, right wall"),
    ("PITR", "Pitchrange_Denon_SC3900_40-2048x1204", "pitch scale, PITCH RANGE"),
    ("PLAT", "Platter_Denon_SC3900_53-2048x1204", "platter edge, clamp and lamp"),
    ("PVS", "Plattervinylslipmat_Denon_SC3900_11_1-2048x1204", "platter, slipmat and disc side by side"),
    ("USBS", "USB_Stick_Denon_SC3900_32-2048x1204", "USB socket open, stick plugged in"),
    ("USBR", "USB_read_Denon_SC3900_36-2048x1204", "hood from the front"),
    ("WAVE", "Wavedisplay_Denon_SC3900_35-2048x1204", "hood and keys on the right"),
):
    B(k, f"bonedo_{e}.jpg", "Review photo: " + t)
for k, e, t in (
    ("CUEP", "CuePlay_Denon_SC3900_29-2048x1204", "CUE, PLAY/PAUSE, BPM SYNC"),
    ("HYB", "Hybridmode_Denon_SC3900_37-2048x1204", "display in MIDI mode"),
    ("SELE", "Select_Encoder_Denon_SC3900_28-2048x1204", "SEL knob and keys"),
    ("VINY", "Vinylmode_Denon_SC3900_41-2048x1204", "VINYL key"),
    ("REVS", "reverse_fastSearch_Denon_SC3900_30-2048x1204", "REVERSE and FAST SEARCH"),
):
    B(k, f"googleapis_{e}.jpg", "Review photo: " + t)
for k, e, t in (
    ("UA_T", "745561", "from above"),
    ("UA_F", "762511", "front"),
    ("UA_L", "775759", "left end"),
    ("UA_B", "791387", "rear"),
    ("UA_R", "805048", "right end"),
    ("UA_U", "817686", "whole underside"),
):
    B(k, f"imageflux_IMG_1797490{e}.jpg", "Used unit A: " + t)
for k, e, t in (
    ("UB_T", "12_15", "from above"),
    ("UB_1", "13_48", "rear left controls"),
    ("UB_2", "14_14", "rear right controls"),
    ("UB_3", "14_31", "front left controls"),
    ("UB_4", "14_47", "front right controls"),
    ("UB_F", "15_13", "front"),
    ("UB_B", "15_44", "rear"),
    ("UB_U", "17_23", "whole underside"),
):
    B(k, f"imageflux_2026_12_17_13_{e}.jpg", "Used unit B: " + t)
B("CORD", "imageflux_20261217_155628.jpg", "Used unit A: power cord")
for k, e, t in (
    ("SPDISC", "356510001005P", "9 inch control disc"),
    ("SPFIX", "44641005800AP", "steel fix plate"),
    ("SPSCR", "501350004002S", "clamp screw"),
    ("SPMOT", "FG3900", "motor unit"),
    ("SPCL", "disc-clamper", "disc clamp"),
    ("SPKEY", "play-cue-button", "CUE and PLAY/PAUSE keys"),
    ("SPRCA", "rca-2pin", "LINE OUT sockets"),
    ("SPPLA", "turn-table-sub", "platter"),
    ("SPUSB", "usb-cap", "USB cap"),
    ("SPCD", "mechanism-for", "CD drive"),
):
    f = next(n for n in sorted(os.listdir(f"{P.raw}/photo")) if n.startswith("bigcommerce_") and e in n)
    B(k, f, "Spare part picture: " + t)
T, F, R, S = (
    P.drawing("work/top55.json", "DIM"),
    P.drawing("work/front.json", "FRONT"),
    P.drawing("work/rear.json", "REAR"),
    P.drawing("work/side.json", "SIDE"),
)
dm = lambda v, how=None, tol=0.1: drw(v, "DIM", how, tol)
fr = lambda v, how=None, tol=0.1: drw(v, "FRONT", how, tol)
re_ = lambda v, how=None, tol=0.1: drw(v, "REAR", how, tol)
sd = lambda v, how=None, tol=0.1: drw(v, "SIDE", how, tol)
ph = lambda v, src, how=None, tol=0.5: photo(v, src, how, tol)
r3 = lambda L: [[round(float(q), 3) for q in p] for p in L]
raw_ = {f["id"]: f for f in json.load(open(f"{P.raw}/work/top55.json"))["features"]}
pts_of = lambda n: [[round(a, 3), round(b, 3)] for a, b in raw_[f"F{n}"]["pts"]]
own = lambda L, cx, cy: [[round(a - cx, 3), round(b - cy, 3)] for a, b in L]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(326.0, "DIM", '"12 53/64 in (326.0)"; the drawing gives the same'), pub(
    366.0, "DIM", '"14 13/32 in (366.0)"; the drawing gives the same'
)
H = pub(90.0, "DIM", '"3 35/64 in (90.0)": top face on its feet')
FOOT = pub(16.0, "DIM", '"5/8 in (16.0)": feet')
HH, CX, CY = 90.0, dm(163.0, "platter circles"), dm(215.0, "platter circles")
up = lambda z: round(float(z) - HH, 3)
FEET = [
    (dm(x, "feet 250.0 apart, published"), sd(y, "feet 280.0 apart, published")) for y in (42.0, 322.0) for x in (38.0, 288.0)
]
SATIN, GLOSS = "#19191b", "#0b0b0c"
P.identity = dict(
    brand="DENON DJ",
    model="DN-SC3900",
    maker="D&M Holdings (Denon DJ, now inMusic Brands)",
    category="media-player",
    decks=1,
    mixer_channels=0,
    year_released=tp(2011, "HERO", "announced autumn 2011, review of May 2012"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a motorised-platter media player"; never as the maker\'s product.',
    variants=[
        "Only one body and colour was found. Japanese units (100 V) carry a rating label with 100V, 50/60Hz, 30W; the year label and serial label sit a few mm apart from unit to unit.",
        "The DN-SC2900 of the same family has a passive platter and other keys; nothing in this packet comes from it.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=dm(20.0, "corner arcs"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(123.8, "DIM", '"4 7/8 in (123.8)": over the hood keys'),
        weight_kg=pub(5.8, "SPEC", "12 lb 12.6 oz"),
    ),
    measured=dict(
        top_edge_chamfer_w_mm=dm(6.0),
        top_edge_chamfer_h_mm=fr(3.5),
        hood_top_above_desk_mm=sd(122.0),
        hood_keys_above_desk_mm=sd(123.5),
        platter_top_above_desk_mm=ph(103.8, "MON3+HERO", "105.0 in the front elevation; 1.2 lower on three photos", 0.25),
        disc_top_above_desk_mm=ph(105.6, "MON3+HERO", "106.8 in the front elevation; 1.2 lower on three photos", 0.25),
        spindle_tip_above_desk_mm=ph(
            125.7, "MON3+HERO", "highest point of the unit; 126.9 in the drawing; the published 123.8 leaves it out", 0.3
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=55.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        shape="silver ring with a black sole; a round pad of 30 mm in the middle",
    ),
    engine=dict(
        body_color=SATIN,
        face_color=SATIN,
        top_color=SATIN,
        legend_color="#e8e9ea",
        legend_dim_color="#8a8c90",
        top_roughness=0.45,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="case",
        material="ABS (est)",
        finish="satin black lacquer with a very fine metallic flake; the front facet and the hood are glossier",
        color=SATIN,
        src="HERO+MOTO",
    ),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned rings, black cone with raised bright dots, black sheet on top",
        color="#c9cacc",
        src="MON3",
    ),
    dict(
        part="light keys", material="translucent plastic", finish="satin, grey-white when off", color="#c3cbd0", src="LOOP+MON3"
    ),
    dict(part="dark keys", material="rubber-like plastic", finish="matt black", color="#141416", src="LOOP"),
    dict(part="bottom", material="zinc-plated steel sheet", finish="bare, light grey", color="#b9bfc0", src="UA_U+UB_U"),
]
P.specs = dict(
    drive="direct drive motor, adjustable torque 1.0 to 3.0 kgf cm",
    platter="9 inch vinyl disc on a slipmat",
    media="CD, USB drives, network link, MIDI/hybrid control",
    outputs="2 RCA line, 1 RCA digital",
    power="AC, figure-8 inlet; Japanese label 100 V, 30 W",
    weight_kg=5.8,
)
P.io = [
    dict(panel="rear", what="RCA pair LINE OUT L, R", count=1),
    dict(panel="rear", what="RCA DIGITAL OUT", count=1),
    dict(panel="rear", what="3.5 mm jack FADER", count=1),
    dict(panel="rear", what="USB type B (PC/MIDI)", count=1),
    dict(panel="rear", what="RJ45 LINK", count=1),
    dict(panel="rear", what="AC inlet, figure 8", count=1),
    dict(panel="rear", what="power switch", count=1),
    dict(panel="rear", what="Kensington slot", count=1),
    dict(panel="top", what="USB type A under a cap", count=1),
    dict(panel="front", what="slot for CDs", count=1),
]
P.check("width: plan against the published width", 326.0, 326.0, "DIM", 0.1)
P.check("depth: plan against the published depth", 366.0, 366.0, "DIM", 0.1)
P.check("body without feet: side drawing", 74.0, 74.0, "SIDE", 0.2)
P.check("foot diameter", 55.0, 55.0, "FRONT", 0.2)
P.check("feet, front to rear", 280.2, 280.0, "SIDE", 0.2)
P.check("height over the hood keys", 123.5, 123.8, "SIDE", 0.5)
P.check("strobe row in the middle: dots for 33 1/3 rpm under 100 flashes a second", 180, 100 * 60 / (100 / 3), "DIM", 0.1)


# ---- case ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        (cx + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * k / n)))
        for k in range(n + 1)
    ]  # degrees clockwise from the rear


def bez(a, b, c, d, n=8):
    return [
        tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t**3 * d[i] for i in (0, 1))
        for t in (k / n for k in range(n + 1))
    ]


def line_clean(L):
    out = []
    for q in L:
        if not out or math.dist(q, out[-1]) > 0.02:
            out.append(q)
    return out


FRONT_L = (
    bez((0, 339.6), (0, 349.22), (6.84, 357.47), (16.29, 359.26))
    + bez((16.29, 359.26), (29.55, 361.76), (42.88, 363.93), (56.26, 365.76), 5)
    + bez((56.26, 365.76), (57.38, 365.91), (58.53, 365.67), (59.5, 365.09), 3)
)
LEFT = (
    arc(20, 20, 20, 360, 270)
    + [(0, 65.17), (0.15, 66.25), (0.43, 66.71), (3, 71), (3, 292), (0.43, 296.29), (0, 297.83)]
    + FRONT_L
)
FRONTC = bez((68, 360), (131.08, 368), (194.92, 368), (258, 360), 24)
mirx = lambda L: [(326 - a, b) for a, b in L[::-1]]
OUT = line_clean([(163, 3), (63, 3), (58, 0)] + LEFT + FRONTC + mirx(LEFT) + [(268, 0), (263, 3)])


def offset(L, t):  # a wall line moved t mm to its left-hand side
    out = []
    for i, q in enumerate(L):
        a, b = L[max(i - 1, 0)], L[min(i + 1, len(L) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        s = math.hypot(dx, dy)
        out.append((q[0] + dy / s * t, q[1] - dx / s * t))
    return out


def part_of(L, ok):
    return [q for q in L if ok(q)]


def strip(L, deep=1.5, over=2.0):  # ring segment along a wall: from over mm outside to deep mm inside
    a, b = offset(L, over), offset(L, -deep)
    return a + b[::-1]


# rear left corner, walking from the rear wall round to the left wall: outside is on the right-hand side, so the line is turned round
RL_ = line_clean([(0, 61.5), (0, 20)] + arc(20, 20, 20, 270, 360) + [(33.5, 0)])  # left wall up to the rear wall
FL_ = line_clean(
    [(53.4, 365.36)] + [q for q in FRONT_L[::-1] if q[0] < 53.0] + [(0, 339.6), (0, 301.7)]
)  # front wall back to the left wall
WXC, WYC = 163.0, 183.0
o2 = lambda L: r3([(a - WXC, b - WYC) for a, b in L])
GROOVE_Z = ((26.0, 32.0), (49.0, 55.0), (72.0, 78.0))
CUTS = []
for L, ends in (
    (RL_, (lambda q: q[1] > 55.4 and q[0] < 1, lambda q: q[0] > 27.4 and q[1] < 1)),
    (FL_, (lambda q: q[0] > 47.4, lambda q: q[1] < 307.8 and q[0] < 1)),
):
    dense = []
    for a, b in zip(L, L[1:]):
        n = max(1, int(math.dist(a, b) / 1.0))
        dense += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
    dense.append(L[-1])
    for flip in (False, True):
        side = lambda Q: o2([(326 - a, b) for a, b in Q]) if flip else o2(Q)
        for z0, z1 in GROOVE_Z:
            CUTS.append(dict(xy=side(strip(L)), h=round(z1 - z0, 2), at=[0, 0, round(z0 - 16, 2)], cut=True))
        for e in ends:
            CUTS.append(dict(xy=side(strip([q for q in dense if e(q)])), h=52.0, at=[0, 0, 10.0], cut=True))
FACET = [[x, round(x * x / 2243.0, 3)] for x in range(-96, 97, 8)] + [[96, 14], [-96, 14]]
WALL_CUT = [
    [-114.5, 0],
    [114.4, 0],
    [114.4, 36],
    [111, 39.5],
    [107, 44],
    [107, 58],
    [-107, 58],
    [-107, 44],
    [-111, 39.5],
    [-114.5, 36],
]
SLOT = (
    [(226.9, 34.4), (225.4, 36.2), (100.6, 36.2), (99.1, 34.6), (98.8, 33.2), (99.4, 31.6), (101, 30.7), (135, 29.2)]
    + [(163 + 29 * math.cos(math.radians(a)), 29.2 + 8.3 * math.sin(math.radians(a))) for a in range(190, 351, 16)]
    + [(191, 29.2), (225, 30.7), (226.6, 31.6), (227.2, 33.2)]
)
WELL_R, WELL_Z = dm(124.0, "inner edge of the opening"), ph(
    84.0, "OPEN+OPENF", "floor of the well above the desk: at this height the holes fall on the same places in both photos", 0.5
)
RIGHT_SIDE_GROOVES = [dict(box=[5.0, 221.0, 2.2], at=[s * 160.0, -1.5, z - 16], cut=True) for s in (-1, 1) for z in (26.4, 75.4)]
CASE = (
    [
        dict(xy=o2(OUT), h=74.0, within=dict(inset=[[0, 0], [0, 70.5], [6, 74]], w=326, d=366, r=20)),
        dict(box=[314.0, 348.5, 4], r=20, at=[0, -2.75, 71.5], cut=True),
        dict(cyl=[248.0, 30], at=[0, 32.0, round(float(WELL_Z) - 17, 2)], cut=True),
        dict(cyl=[240.0, 8], at=[0, 32.0, round(float(WELL_Z) - 17 - 7, 2)], cut=True),
        dict(box=[310.6, 339.2, 64.0], r=4.0, at=[0, -5.25, -1.0], cut=True),
        dict(pts=[[a, round(b - 0.15, 3)] for a, b in FACET], d=40, at=[0, 172.0, 74.0], axis=[0, 15, 11], cut=True),
        dict(pts=r3(WALL_CUT), d=12, at=[0, -178.0, 0], cut=True),
    ]
    + [dict(box=[4.0, 221.2, 46.8], at=[s * 160.0, -1.5, 12.55], cut=True) for s in (-1, 1)]
    + CUTS
    + RIGHT_SIDE_GROOVES
)
CASE += [
    dict(pts=[[x0, 40], [x0 + 1.2, 38.2], [x1 - 1.2, 38.2], [x1, 40], [x1, 69.5], [x0, 69.5]], d=8, at=[0, -183.0, 0], cut=True)
    for x0, x1 in ((-119, -111), (111, 118.5))
]
CASE += [
    dict(pts=[[round(a - 163, 3), round(b - 16, 3)] for a, b in SLOT], d=60, at=[0, 183.0, 0], cut=True),
    dict(inset=[[0, 0], [0, 3.8]], w=120.6, d=12, r=1.8, at=[0, 178.5, 38.7], cut=True),
]
P.part(
    "case",
    "Case, upper shell",
    "chassis",
    dict(w=W, d=D, h=sd(74.0, "from 16.0 to 90.0")),
    dims=dict(
        corner_r=dm(20.0),
        top_chamfer_w=dm(6.0),
        top_chamfer_h=fr(3.5),
        side_recess=dm(3.0, "both ends lie 3 mm deeper between y 71 and 292"),
        rear_recess=dm(3.0, "rear wall between x 63 and 263"),
        front_wall_bow=dm(6.0, "front wall runs in a flat arc from y 360 to 366"),
        bumper_groove_depth=dm(1.5, "three grooves round each corner"),
        bumper_groove_h=fr(6.0, "middle of the two lines of each bevel"),
        bumper_bevel=fr(1.0),
        pad_low_z0=fr(32.0),
        pad_low_z1=fr(49.0),
        pad_high_z0=fr(55.0),
        pad_high_z1=fr(72.0),
        field_z0=fr(26.0),
        field_z1=fr(78.0),
        facet_top_y=dm(355.0, "front facet meets the top face; 360 at x 68 and 258"),
        facet_front_z=fr(75.0, "front facet meets the front wall in the middle"),
        facet_radius=dm(1121, "hollow facet, from both edges", 30),
        disc_slot_w=fr(128.4),
        disc_slot_h=fr(5.5),
        disc_slot_z=fr(33.4),
        thumb_scoop_w=fr(58.0),
        thumb_scoop_bottom_z=fr(20.9),
        rear_opening_w=re_(214.0, "x 56 to 270"),
        rear_opening_top_z=re_(74.0),
        corner_slot_w=re_(8.0, "upright slots beside the rear panel, each with a screw"),
        corner_slot_z0=re_(54.2),
        corner_slot_z1=re_(85.5),
        well_dia=dm(248.0),
        well_floor_z=WELL_Z,
        pocket_for_cover=est(
            2.5, "the upper face is modelled as a sheet of its own; on the unit it is one moulding with the walls", 0.7
        ),
        wall=est(2.5, "usual wall of a moulded case of this size", 0.7),
    ),
    profile=dict(
        kind="solids", base="underside of the case, 16.0 above the desk", solids=CASE, c="drw", src="DIM+FRONT+REAR+SIDE", tol=0.2
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=SATIN,
    finish="satin black lacquer with a very fine metallic flake",
    detail=[
        "Each corner has a bumper look: a field sunk 1.5 with two raised pads that lie level with the wall; every edge has a bevel of 1 mm.",
        "The front wall is a flat arc between two stepped corners; a hollow glossy facet joins it to the top face and carries the maker name (keep it blank).",
        "The slot for CDs widens in the middle to a scoop for the thumb; the inside is glossy black.",
        "The rear is open for the metal panel; the opening gets wider below z 57.",
    ],
    refs=[
        ("DIM", "outline of the plan, every edge"),
        ("FRONT", "bumpers, facet, slot and light bar"),
        ("SIDE", "end wall"),
        ("REAR", "rear opening"),
        ("HERO", "corner, facet and flake"),
        ("OPEN", "the same with the well open"),
        ("MOTO", "corner bumper close up"),
        ("UA_F", "used unit: front"),
        ("UA_L", "used unit: left end"),
        ("UA_R", "used unit: right end"),
        ("UA_B", "used unit: rear"),
    ],
    build=[
        "Pull the plan outline up by 74 and chamfer its top edge 6 x 3.5.",
        "Cut the bumper grooves along the wall and bevel them by 1 mm.",
        "Cut the hollow facet, the disc slot, the light bar, the well and the rear opening.",
    ],
    unknown=["wall thickness", "inside ribs; short ribs are seen from below along the rim"],
)
P.part(
    "top_cover",
    "Upper face (cover)",
    "plate",
    dict(w=dm(314.0, "inner edge of the chamfer"), d=dm(348.5, "to the front facet"), h=est(2.5, "usual wall", 0.7)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=SATIN,
    finish="satin black lacquer with a very fine metallic flake, white printing",
    detail=[
        "One moulding with the case on the real unit; given as a sheet so that the openings can be cut. Leave no seam.",
        "Openings have a tiny edge radius of about .37.",
        "Openings with one round and one square end (AUTO LOOP minus and plus, BACK, forward) have corner radii of 5.4 and 2.4 (6.9 and 2.4).",
    ],
    refs=[("DIM", "openings and edges"), ("FLAT", "printing and colours"), ("LOOP", "surface close up"), ("MOTO", "flake")],
    build=["Flat sheet, cut every opening from assembly.json, print."],
)

# ---- well, motor ---------------------------------------------------------------------------------------------------------
WZ = float(WELL_Z)
WELL = (
    json.load(open(f"{P.raw}/work/well.json"))
    if os.path.exists(f"{P.raw}/work/well.json")
    else dict(grids=[], holes=[], screws=[], big=[], motor=dict(open_dia=70))
)
w0 = lambda x, y: (round(x - 163, 2), round(y - 215, 2))


def ring_pts(cx, cy, d, n=12):
    return [
        [round(cx + d / 2 * math.cos(2 * math.pi * k / n), 3), round(cy + d / 2 * math.sin(2 * math.pi * k / n), 3)]
        for k in range(n)
    ]


HOLES = (
    [ring_pts(*w0(x, y), 3.6, 8) for g in WELL["grids"] for x, y in g]
    + [ring_pts(*w0(x, y), d, 16) for x, y, d in WELL["holes"] + WELL["big"]]
    + [ring_pts(0, 0, WELL["motor"]["open_dia"], 40)]
)
P.part(
    "well_plate",
    "Floor of the platter well",
    "plate",
    dict(dia=dm(247.6, "fills the opening"), h=est(1.0, "steel sheet", 0.3)),
    dims=dict(
        vent_hole_pitch=ph(6.0, "OPEN", "four square fields of 5 x 5", 0.1),
        vent_hole_pitch_diagonal=ph(
            8.05, "OPEN", "three fields of 13 set like a five on a die, one more hole in the middle of each four", 0.1
        ),
        large_hole_dia=ph(14.8, "OPEN+OPENF", "three large holes", 0.5),
        motor_opening_dia=ph(WELL["motor"]["open_dia"], "OPEN", "round opening for the motor", 2),
        vent_hole_dia=ph(3.6, "OPEN", "vent holes", 0.5),
        vent_holes=ph(sum(len(g) for g in WELL["grids"]), "OPEN+OPENF", "count of vent holes, seven fields", 6),
    ),
    profile=dict(kind="plan", xy=ring_pts(0, 0, 247.6, 96), holes=HOLES, c="photo", src="OPEN+OPENF", tol=1.0),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#1a1a1b",
    finish="matt black",
    detail=[
        "Hidden while the platter is on.",
        "Seven fields of vent holes, three large round holes near the front, small holes, four screws near the edge and four round the motor.",
    ],
    refs=[("OPEN", "whole floor from above"), ("OPENF", "the same from the front"), ("BACK", "the same from the rear")],
    build=["Flat disc, cut the holes."],
    unknown=["what lies under it"],
)


def pan(id, name, d, h, note):
    a = d / 2
    P.part(
        id,
        name,
        "screw",
        dict(dia=ph(d, "OPEN+OPENF", "head", 0.6), h=ph(h, "OPEN+OPENF", "head: from the shift between the two photos", 0.8)),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, 0], [a, 0], [a, h * 0.45], [a - 0.6, h * 0.8], [a * 0.5, h], [0, h]]),
                dict(box=[a, 0.9, 1.4], at=[0, 0, h - 1.2], cut=True),
                dict(box=[0.9, a, 1.4], at=[0, 0, h - 1.2], cut=True),
            ],
            c="photo",
            src="OPEN+OPENF",
            tol=0.6,
        ),
        look=dict(type="screw"),
        material="steel",
        colour="#2a2a2c",
        finish="black, glossy",
        refs=[("OPEN", note), ("OPENF", "close up")],
        build=["Pan head with a cross."],
    )


pan("well_screw", "Screw in the floor of the well", 5.8, 3.3, "four of them near the edge")
pan("motor_screw", "Screw of the motor", 7.8, 3.2, "four of them round the motor")
MO = WELL["motor"]
P.part(
    "motor",
    "Motor: stator and hub",
    "other",
    dict(
        dia=ph(MO.get("dia", 58), "OPEN+OPENF", "black ring", 1.5),
        h=ph(MO.get("h", 12), "OPEN+OPENF", "black ring above the floor of the well", 1.5),
    ),
    dims=dict(
        ring_inner_dia=ph(MO.get("in", 34), "OPEN+OPENF", "opening of the black ring", 1.5),
        hub_dia=ph(MO.get("hub", 13), "OPENF", "brass hub", 0.8),
        poles=ph(12, "SPMOT", "iron poles round the coil, count", 3),
    ),
    profile=dict(
        kind="solids",
        base="floor of the well",
        solids=[
            dict(
                rz=[
                    [MO.get("in", 34) / 2, MO["low"]],
                    [MO.get("dia", 58) / 2, MO["low"]],
                    [MO.get("dia", 58) / 2, MO.get("h", 12) - 0.6],
                    [MO.get("dia", 58) / 2 - 0.8, MO.get("h", 12)],
                    [MO.get("in", 34) / 2, MO.get("h", 12)],
                    [MO.get("in", 34) / 2, MO["low"]],
                ],
                colour="#161617",
            )
        ]
        + [
            dict(
                box=[12.4, 9, MO["low"] + 8],
                at=[
                    round((MO.get("dia", 58) / 2 - 5.4) * math.sin(math.radians(30 * k)), 3),
                    round(-(MO.get("dia", 58) / 2 - 5.4) * math.cos(math.radians(30 * k)), 3),
                    -8.0,
                ],
                turn=30 * k,
                colour="#7d7059",
                metal=True,
            )
            for k in range(12)
        ]
        + [
            dict(cyl=[MO["dia"] - 10, MO["low"] + 8], at=[0, 0, -8], colour="#8a4a26"),
            dict(cyl=[80.0, 1.6], at=[0, 0, -10.6], colour="#0f5a3c"),
            dict(cyl=[MO["in"], 2], at=[0, 0, MO["low"] - 1], colour="#0b0b0c"),
        ]
        + [
            dict(
                rz=[[0, -9], [MO.get("hub", 13) / 2, -9], [MO.get("hub", 13) / 2, MO.get("hub_h", 12)], [0, MO.get("hub_h", 12)]],
                colour="#a5803c",
                metal=True,
            )
        ],
        c="photo",
        src="OPEN+OPENF",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="steel, copper wire, black plastic, brass hub",
    colour="#161617",
    finish="black ring, bare iron poles, brass hub",
    detail=[
        "Seen only with the platter off. Below it sits a round metal base and a green board, hidden under the floor of the well."
    ],
    refs=[
        ("SPMOT", "the motor on its own"),
        ("OPENF", "in the unit from the front"),
        ("OPEN", "from above"),
        ("BACK", "from the rear"),
    ],
    build=["Black ring on twelve iron poles, brass hub in the middle."],
    unknown=["magnet ring under the platter"],
)
P.part(
    "spindle",
    "Spindle",
    "platter",
    dict(dia=fr(7.0, "upper pin"), h=fr(20.7, "from 106.2 to the tip at 126.9", 0.5)),
    dims=dict(
        collar_dia=ph(12.4, "MON3+OPENF", "chrome collar with one flat side", 0.6),
        collar_top_z=ph(114.0, "MON3+OPENF", "collar above the desk", 0.8),
        pin_dome_z=fr(124.5),
    ),
    profile=dict(
        kind="solids",
        base="upper face of the platter sheet, 104.7 above the desk",
        solids=[
            dict(cyl=[12.4, 9.0], at=[0, 0, 0], bevel=0.4, within=dict(box=[14, 11, 20], at=[0, -1.0, 0])),
            dict(rz=[[0, 8.8], [3.5, 8.8], [3.5, 19.8], [3.14, 20.5], [2.2, 21.4], [1.1, 22.0], [0, 22.2]]),
        ],
        c="drw",
        src="FRONT+MON3",
        tol=0.5,
    ),
    look=dict(type="spindle"),
    material="chromed steel",
    colour="#c9cbcd",
    finish="polished",
    detail=[
        "A stout collar with a flat takes the clamp along; the pin on top is 7 mm thick. The collar disappears in the clamp."
    ],
    refs=[
        ("MON3", "collar and pin on the bare platter"),
        ("OPENF", "from the front"),
        ("FRONT", "pin above the clamp"),
        ("SPMOT", "on the motor"),
        ("PLAT", "close up"),
    ],
    build=["Turn collar and pin, mill the flat."],
)

# ---- platter group -------------------------------------------------------------------------------------------------------
ROWS = [
    (118.15, 186, 2.42, 1.5, 0.44, "outer row"),
    (116.17, 180, 3.03, 2.2, 1.0, "33 1/3 rpm"),
    (114.25, 175, 2.41, 1.5, 1.8, "inner row"),
]
cone_z = lambda r: 96.80 + (118.15 - r) * 1.177  # middle of the studs in the front elevation
PZ = 92.5
FING = WELL.get("fingers", [[202, 173, 26], [124, 257, 26]])
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=dm(245.0, "widest edge"), h=fr(12.5, "from 92.5 to the ring at 105.0")),
    dims=dict(
        opening_dia=WELL_R * 2,
        ring_outer_dia=fr(224.0),
        sheet_dia=ph(199.0, "MON3", "black sheet inside the bright ring", 0.8),
        finger_hole_dia=ph(FING[0][2], "MON3", "two round holes to lift it, 66.5 from the middle, opposite each other", 0.6),
        underside_z=est(88.5, "must clear the motor bolts; not seen", 2.0),
        stud_foot_dia_middle=dm(3.03),
        stud_top_dia_middle=ph(2.2, "MON3+HERO", "bright flat top; the drawing shows 1.57", 0.3),
        stud_foot_dia_outer=dm(2.42),
        stud_top_dia_outer=ph(1.5, "MON3+HERO", "bright flat top; the drawing shows .98", 0.3),
        stud_rise=drw(0.57, "FRONT+DIM", None, 0.1),
        dots_outer=dm(186, "count", 0),
        dots_middle=dm(180, "count", 0),
        dots_inner=dm(175, "count", 0),
    ),
    profile=dict(
        kind="solids",
        base="lower edge, 92.5 above the desk",
        solids=[
            dict(
                rz=r3(
                    [
                        [4, 95 - PZ],
                        [110, 95 - PZ],
                        [113, 90 - PZ],
                        [121.5, 90 - PZ],
                        [122.5, 92.5 - PZ],
                        [120.5, 94.9 - PZ],
                        [119.75, 94.95 - PZ],
                        [113.1, 102.75 - PZ],
                        [113.0, 102.9 - PZ],
                        [113.0, 103.8 - PZ],
                        [112.0, 105.0 - PZ],
                        [99.6, 105.0 - PZ],
                        [99.5, 104.7 - PZ],
                        [4, 104.7 - PZ],
                        [4, 95 - PZ],
                    ]
                ),
                colour="#c9cacc",
                metal=True,
            ),
            dict(
                rz=r3(
                    [[119.6, 94.95 - PZ], [119.85, 94.98 - PZ], [113.16, 102.86 - PZ], [113.0, 102.7 - PZ], [119.6, 94.95 - PZ]]
                ),
                colour="#141415",
            ),
            dict(
                rz=r3([[6.4, 104.6 - PZ], [99.5, 104.6 - PZ], [99.5, 104.78 - PZ], [6.4, 104.78 - PZ], [6.4, 104.6 - PZ]]),
                colour="#0e0e0f",
            ),
        ]
        + [dict(cyl=[d_, 14], at=[round(x - 163, 2), round(y - 215, 2), 0], cut=True) for x, y, d_ in FING],
        dots=[
            dict(r=r, count=n, dia=b, top_dia=t, z=round(cone_z(r) - PZ + 0.05, 3), lean_deg=49.6, rise=0.55, first_deg=f)
            for r, n, b, t, f, _ in ROWS
        ],
        c="drw",
        src="FRONT+DIM",
        tol=0.15,
    ),
    look=dict(type="platter", dot_color="#e3e4e6"),
    material="die-cast aluminium",
    colour="#c9cacc",
    finish="turned bright rings above and below a black cone with raised bright dots; satin black sheet on top",
    detail=[
        "Three rows of raised studs with bright flat tops: 186, 180 and 175.",
        "Two finger holes with a rolled edge.",
        "Slipmat and disc lie on it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("DIM", "circles and every stud"),
        ("FRONT", "side outline"),
        ("SIDE", "side outline"),
        ("MON3", "bare platter on the unit"),
        ("MON2", "from above"),
        ("SPPLA", "the platter on its own"),
        ("PLAT", "edge close up"),
    ],
    build=["Turn the outline.", "Paint the cone black, add the studs, paint their tops bright.", "Cut the two finger holes."],
    unknown=["underside with the magnet"],
)
P.part(
    "slipmat",
    "Slipmat",
    "other",
    dict(
        dia=ph(198.0, "MON4+PVS", "share of the platter; lies in the sunk black field, the bright ring stays free", 2.0),
        h=fr(0.52, "from the black sheet to the underside of the disc", 0.3),
    ),
    dims=dict(hole_dia=ph(15.5, "PVS", "share of the mat", 1.0)),
    profile=dict(kind="revolve", rz=[[7.75, 0], [99, 0], [99, 0.52], [7.75, 0.52], [7.75, 0]], c="photo", src="PVS", tol=1.5),
    look=dict(type="other"),
    material="felt",
    colour="#131314",
    finish="matt, fine fibres",
    refs=[("PVS", "beside platter and disc"), ("MON4", "on the platter"), ("OPEN", "in the box")],
    build=["Flat disc with a hole."],
)
DISC = [
    [22, 0],
    [110.0, 0],
    [110.5, 0.5],
    [110.5, 1.0],
    [110.0, 1.5],
    [108.6, 1.5],
    [108.4, 1.35],
    [61, 1.35],
    [60.6, 1.5],
    [22, 1.5],
    [22, 0],
]
P.part(
    "disc",
    "Control disc, 9 inch vinyl",
    "platter",
    dict(dia=dm(221.0, "circle in the plan"), h=fr(1.5, "from 105.3 to 106.8")),
    dims=dict(
        groove_outer_r=ph(108.5, "FLAT", "grooves begin", 1.0),
        groove_inner_r=ph(61, "FLAT", "grooves end", 1.5),
        hole_dia=ph(44, "SPDISC", "hole; the clamp covers it", 2.0),
    ),
    profile=dict(kind="revolve", base="105.3 above the desk", rz=DISC, c="drw", src="FRONT+DIM", tol=0.2),
    look=dict(type="platter"),
    material="vinyl",
    colour="#101012",
    finish="gloss black with fine record grooves in which light spreads as soft rays",
    detail=[
        "No label: smooth inside the grooves. Two used units carry a printed disc of a drinks maker; that is not the standard disc."
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("DIM", "edge"),
        ("FRONT", "height"),
        ("SPDISC", "the disc on its own"),
        ("MON6", "on the unit"),
        ("PVS", "beside the platter"),
        ("FLAT", "from above"),
    ],
    build=["Turn the disc, add very fine grooves as a bump map."],
)
P.part(
    "fix_plate",
    "Steel plate under the disc",
    "other",
    dict(dia=ph(62.0, "MON5", "share of the disc", 3), h=est(0.5, "thin sheet", 0.2)),
    dims=dict(hole_dia=ph(21, "MON5+SPFIX", "share of the plate", 2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[10.5, 0], [31, 0], [31, 0.5], [10.5, 0.5], [10.5, 0]])]
        + [
            dict(
                box=[14, 1.4, 2],
                at=[
                    round(20.5 * math.sin(math.radians(a)) + s * 3.2 * math.sin(math.radians(a)), 3),
                    round(-20.5 * math.cos(math.radians(a)) - s * 3.2 * math.cos(math.radians(a)), 3),
                    -1,
                ],
                turn=a,
                cut=True,
            )
            for a in (0, 90, 180)
            for s in (-1, 1)
        ],
        c="photo",
        src="MON5+SPFIX",
        tol=2,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#b8b4aa",
    finish="bright",
    detail=["Hidden under the disc; three screws hold it to the clamp through the disc."],
    refs=[("MON5", "disc from below"), ("SPFIX", "the plate on its own")],
    build=["Thin ring with three pressed bridges."],
    unknown=["thickness"],
)
dome = lambda r: 22.0 / 7.0
CLAMP = [
    [3.6, 4.0],
    [3.6, 7.7],
    [5.9, 7.75],
    [7.0, 8.0],
    [8.5, 8.0],
    [9.4, 7.75],
    [13, 7.3],
    [17, 6.6],
    [21, 5.55],
    [22.0, 5.1],
    [22.42, 4.64],
    [22.5, 0],
    [20.5, 0],
    [20.5, 3.2],
    [3.6, 4.0],
]
SWIRL = []
for r0, r1, n, tw, dz in ((9.8, 12.6, 9, 46, 0), (13.4, 16.6, 9, 40, 20), (17.2, 20.6, 9, 34, 0)):
    for k in range(n):
        L = []
        for j in range(6):
            t = j / 5
            r = r0 + (r1 - r0) * t
            a = math.radians(dz + 360 / n * k - tw * t)
            z = next(
                z0 + (z1 - z0) * (r - q0) / (q1 - q0)
                for (q0, z0), (q1, z1) in zip(CLAMP, CLAMP[1:])
                if q0 <= r <= q1 and q1 > q0 and z0 > 4.5
            )
            L.append([round(r * math.sin(a), 3), round(-r * math.cos(a), 3), round(z - 0.02, 3)])
        SWIRL.append(dict(path=L, dia=0.7))
P.part(
    "clamp",
    "Disc clamp",
    "other",
    dict(dia=dm(45.0, "circle in the plan"), h=fr(8.0, "from 106.8 to 114.8")),
    dims=dict(
        edge_h=fr(4.64, "upright rim"),
        hole_dia=ph(7.2, "MON8", "spindle hole", 0.3),
        swirls=ph(27, "SPCL", "pressed curved lines in three rings, count", 4),
        screw_pitch=dm(11.0, "two screws beside the spindle"),
    ),
    profile=dict(
        kind="solids",
        base="upper face of the disc, 106.8 above the desk",
        solids=[dict(rz=CLAMP)] + SWIRL,
        c="drw",
        src="FRONT+DIM",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="chromed plastic",
    colour="#d0d2d4",
    finish="mirror chrome",
    detail=[
        "Low dome with an upright rim. Three rings of short curved lines are pressed into it like a whirl.",
        "Slotted holes for two screws beside the spindle.",
    ],
    refs=[
        ("SPCL", "the clamp on its own"),
        ("DIM", "plan with the whirl"),
        ("FRONT", "side outline"),
        ("PLAT", "on the unit"),
        ("MON8", "hex key at the clamp"),
    ],
    build=["Turn the dome, press the curved lines, chrome it."],
)
P.part(
    "clamp_screw",
    "Screw in the clamp",
    "screw",
    dict(dia=dm(3.5, "circle beside the spindle"), h=fr(0.7, "above the clamp", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[3.5, 0.7], bevel=0.2), dict(cyl=[1.6, 1], at=[0, 0, 0.3], cut=True)],
        c="drw",
        src="DIM",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8f9193",
    finish="bright",
    detail=["A small hex key fits; it presses the clamp on the spindle."],
    refs=[("DIM", "two circles"), ("MON8", "hex key in one of them"), ("SPSCR", "screw of the clamp on its own")],
    build=["Small head with a hex socket."],
)

# ---- plinth, lamp, hood ---------------------------------------------------------------------------------------------------
BOW = [[x, round(x * x / 2595.0, 3)] for x in range(-66, 67, 6)] + [
    [66, 12],
    [-66, 12],
]  # front edge of the bridge: 354.5 in the middle, 356.63 at both ends
PL = [
    dict(
        pts=[[-62, 0], [62, 0], [58, 3.0], [-58, 3.0]],
        d=46,
        within=dict(
            xy=r3(
                [(-62, -15.6)]
                + [(126 * math.sin(math.radians(a)), 126 * math.cos(math.radians(a)) - 125.6) for a in range(-28, 29, 4)]
                + [(62, -15.6), (62, 16.03), (-62, 16.03)]
            ),
            h=4,
            at=[0, 0, -0.5],
        ),
    ),
    dict(pts=BOW, d=24, at=[0, 13.9, 0], axis=[0, 3.0, 3.07], cut=True),
]
P.part(
    "plinth",
    "Bridge in front of the platter",
    "panel",
    dict(w=dm(124.0), d=dm(31.9, "from y 324.7 to 356.6 at both ends"), h=sd(3.0, "from 90.0 to 93.0")),
    dims=dict(
        top_w=dm(116.0),
        front_slope=dm(3.1),
        front_edge_y_middle=dm(354.5),
        front_edge_y_ends=dm(356.63),
        front_edge_radius=dm(902, "flat arc, .5 behind the upper edge of the facet", 40),
        rear_radius=dm(126.0, "hollow rear edge round the platter"),
    ),
    profile=dict(kind="solids", base="top face", solids=PL, c="drw", src="DIM+SIDE", tol=0.2),
    look=dict(type="panel"),
    material="ABS (est), one moulding with the case",
    colour="#121213",
    finish="gloss black lacquer with metallic flake, as the facet below it",
    detail=[
        "Raised by 3 with leaning ends and front; its rear edge follows the platter, its front edge is a flat arc that runs .5 behind the facet.",
        "The leaning front (3.1 deep, 3.0 high) mirrors the room as the facet does: black in photos MON4, MON6 and UA_F, light in HERO.",
        "The strobe dots are mirrored in it.",
        "A small lamp sits in the hollow edge.",
    ],
    refs=[("DIM", "plan"), ("SIDE", "height"), ("OPENF", "with the platter off"), ("MON6", "front"), ("HERO", "from the left")],
    build=["Low bridge with leaning ends, rear edge cut on a circle."],
)
P.part(
    "front_facet",
    "Hollow facet with the maker name",
    "panel",
    dict(w=dm(190.0, "x 68 to 258"), d=dm(11.0, "y 355 to 366 in the middle"), h=fr(15.0, "z 75 to 90 in the middle")),
    dims=dict(
        upper_edge_y_middle=dm(355.0),
        upper_edge_y_ends=dm(360.0),
        lower_edge_z_middle=fr(75.0),
        lower_edge_z_ends=fr(90.0),
        lean_deg=fr(53.7, "from level; 15 down on 11 forward", 0.8),
        hollow_radius=dm(1121, "across the width, square to the face", 30),
        skin=est(0.15, "only for the model: it is the lacquered face of the case itself", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 16.0 above the desk; the lens outline comes from the front wall and the top face",
        solids=[
            dict(
                pts=[[x, b] for x, b in FACET[:-2]] + [[x, round(b - 0.15, 3)] for x, b in FACET[:-2][::-1]],
                d=40,
                at=[0, 172.0, 74.0],
                axis=[0, 15, 11],
                within=dict(xy=o2(OUT), h=74.0),
            )
        ],
        c="drw",
        src="DIM+FRONT",
        tol=0.2,
    ),
    look=dict(type="panel"),
    material="ABS (est), one moulding with the case",
    colour="#121213",
    finish="gloss black lacquer with metallic flake",
    detail=[
        "Lens-shaped: upper edge a flat arc in the top face, lower edge a flat arc on the front wall, sharp points at x 68 and 258.",
        "Its own colour is black. Reading 17 to 24 of 255 in MON4, MON6 and UA_F, where the wall beside it reads 6 to 59; it turns light (HERO 119, UB_F 73) only where it mirrors a bright room. No brushing: the grain is the flake, seen close up in MON3.",
        "White maker name in the middle: keep the zone blank.",
        "Not a separate plate: no seam to the wall; a fine line of .5 parts it from the bridge above.",
    ],
    refs=[
        ("DIM", "upper edge"),
        ("FRONT", "lower edge"),
        ("MON4", "black, straight from the front"),
        ("MON6", "black, from the front"),
        ("MON3", "flake close up"),
        ("HERO", "mirrors the light room"),
        ("UA_F", "used unit: black"),
        ("UB_F", "second used unit: mirrors a lamp"),
    ],
    build=["Cut the case with a wide hollow cylinder that leans 53.7 degrees; give the cut face gloss lacquer with flake."],
)
P.part(
    "lamp",
    "Platter lamp",
    "lamp",
    dict(
        w=dm(56.5, "x 134.75 to 191.25"),
        d=dm(2.4, "visible band", 0.6),
        h=est(1.4, "height of the window in the hollow edge", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=r3(
                    [(127.6 * math.sin(math.radians(a)), 127.6 * math.cos(math.radians(a)) - 127.6) for a in range(-12, 13, 2)]
                    + [(129.2 * math.sin(math.radians(a)), 129.2 * math.cos(math.radians(a)) - 127.6) for a in range(12, -13, -2)]
                ),
                h=1.4,
                colour="#7a2a12",
                glow=0.7,
            )
        ],
        c="drw",
        src="DIM",
        tol=0.6,
    ),
    look=dict(type="lamp", light="#ff5a1f"),
    light=dict(colour="#ff5a1f", where="red to amber glow on the platter edge while it runs"),
    material="clear plastic",
    colour="#5a2016",
    finish="dark when off",
    refs=[("FLAT", "lit, from above"), ("DIM", "arc in the bridge"), ("PLAT", "lit, from the front")],
    build=["Narrow curved window on top of the hollow edge."],
    unknown=["exact height of the window"],
)
HOODS = [[-50.0, 0], [-48.4, 30.1], [-46.4, 32.0], [-25.0, 32.0], [-24.15, 31.83], [49.02, 12.22], [49.8, 11.4], [49.8, 0]]
HOOD = [
    dict(
        side=HOODS,
        w=124,
        within=[
            dict(pts=[[-62, 0], [62, 0], [60.4, 30], [59.8, 31.4], [58.4, 32], [-58.4, 32], [-59.8, 31.4], [-60.4, 30]], d=104),
            dict(box=[124, 99.8, 34], r=2, at=[0, -0.1, 0]),
        ],
    ),
    dict(cyl=[249.1, 40], at=[0, 160.0, -2], cut=True),
] + [dict(box=[17.74, 9.74, 4], r=2.4, at=[x - 163, 19.5 - 55, 29.5], cut=True) for x in (125.5, 150.5, 175.5, 200.5)]
P.part(
    "hood",
    "Display hood",
    "bezel",
    dict(w=dm(124.0), d=dm(100.2, "from y 5.0 to 105.2"), h=sd(32.0, "from 90.0 to 122.0")),
    dims=dict(
        slope_deg=sd(15.0, "display face"),
        flat_top_d=sd(21.4, "y 8.6 to 30.0"),
        top_w=fr(120.8),
        front_radius=dm(124.55, "hollow front wall round the platter"),
        front_edge_h=sd(12.2),
        corner_r=dm(2.0),
        key_opening_w=dm(17.74),
        key_opening_d=dm(9.74),
    ),
    profile=dict(kind="solids", base="top face, 90.0 above the desk", solids=HOOD, c="drw", src="DIM+SIDE+FRONT", tol=0.2),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#121213",
    finish="satin to gloss black",
    detail=[
        "A wedge with a flat top for four keys and a display face that leans 15 degrees to the player.",
        "Its front wall is hollow and follows the platter down into the well.",
        "The rear wall carries the maker name in white: keep that zone blank.",
    ],
    refs=[
        ("DIM", "plan"),
        ("SIDE", "side outline"),
        ("FRONT", "front outline"),
        ("REAR", "rear wall"),
        ("USBR", "straight from the front"),
        ("LAST", "from the rear"),
        ("LOOP", "left side"),
        ("OPENF", "hollow front wall"),
    ],
    build=["Wedge from the side outline, narrowed to the front outline.", "Cut the hollow front wall and the four key openings."],
)
SL0 = (101.0, 30.85, 121.83)
P.plane("screen", SL0, sd(15.0), (124.0, 75.75), "SIDE", "display face of the hood")
P.plane("hoodtop", (102.6, 8.6, 122.0), 0.0, (120.8, 21.4), "SIDE", "flat top of the hood")
c15 = math.cos(math.radians(15))
flat = lambda x, y: (x - 163.0, (y - 67.0) / c15)
GLA = (
    [(108.6, 35.71), (217.4, 35.71), (219.2, 36.4), (219.95, 38.2), (220.9, 96.9), (220.0, 98.8), (217.43, 99.3)]
    + [(163 + 128.7 * math.sin(math.radians(a)), 215 - 128.7 * math.cos(math.radians(a))) for a in range(24, -25, -3)]
    + [(108.57, 99.3), (106.0, 98.8), (105.12, 96.9), (106.05, 38.2), (106.8, 36.4)]
)
P.part(
    "glass",
    "Display window",
    "lens",
    dict(
        w=dm(115.8),
        d=drw(65.9, "DIM", "measured down the face: y 35.7 to 99.4 in plan", 0.3),
        h=sd(0.73, "raised above the hood"),
    ),
    dims=dict(
        front_radius=dm(128.7, "hollow front edge"),
        corner_r=dm(2.8, tol=0.4),
        display_w=ph(92.0, "FLAT+HYB", "lit field", 1.5),
        display_d=ph(36.0, "FLAT+HYB", "lit field, down the face", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=r3([flat(*q) for q in GLA]), h=0.73),
            dict(box=[92, 36, 0.02], at=[0, round((70.5 - 67) / c15, 2), 0.73], colour="#33080c"),
        ],
        c="drw",
        src="DIM+SIDE",
        tol=0.2,
    ),
    look=dict(type="display", content="red dot-matrix text"),
    light=dict(colour="#ff3b46", where="red signs on dark red"),
    material="tinted acrylic",
    colour="#0d0607",
    finish="gloss, dark red-black",
    detail=[
        "Hollow front edge parallel to the platter. The printed name of the model stands above the lit field.",
        "Lit it shows, from the top: ELAPSED / SINGLE PITCH, track and time in seven-segment figures with M, S and F, pitch in %, a row of small marks, then three lines of dot-matrix text and a ring of bars on the right.",
    ],
    refs=[
        ("DIM", "outline"),
        ("SIDE", "height"),
        ("HYB", "lit, close up"),
        ("USBR", "lit"),
        ("M8", "what the display shows"),
        ("LOOP", "edge"),
    ],
    build=["Flat window with a hollow front edge, laid .7 proud on the leaning face."],
)

# ---- ends -----------------------------------------------------------------------------------------------------------------
P.part(
    "name_plate",
    "End plate with the maker name",
    "panel",
    dict(
        w=sd(221.0, "y 71 to 292"), hgt=sd(46.7, "z 28.6 to 75.3"), h=est(2.0, "let in so that it lies level with the wall", 0.7)
    ),
    dims=dict(
        gap_h=sd(2.2, "dark groove above and below"),
        screw_dish_dia=ph(7.3, "UA_R+HERO", "sunk seat of each screw", 0.6),
        logo_zone_w=sd(187.3),
        logo_zone_h=sd(13.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[221.0, 46.7, 2.0])]
        + [
            dict(cyl=[7.3, 3], at=[a, b, 0.9], cut=True)
            for a, b in ((-104.7, -8.5), (104.7, -8.5), (-104.7, 16.8), (104.7, 16.8), (0, 16.8))
        ],
        c="drw",
        src="SIDE+UA_R",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="ABS or aluminium (est)",
    colour="#1c1c1e",
    finish="satin black, a little finer than the case",
    detail=[
        "Level with the sunk wall; a dark groove of about 2 runs above and below it.",
        "Large white maker name in the middle: keep the zone blank.",
        "Five black cross-head screws in round dishes: two at each end, one low in the middle.",
    ],
    refs=[
        ("SIDE", "grooves and lettering zone"),
        ("UA_R", "right end, straight on"),
        ("UA_L", "left end"),
        ("HERO", "left end close up"),
        ("MOTO", "right end close up"),
    ],
    build=["Flat plate with five sunk screw seats."],
    unknown=["material and thickness"],
)
P.part(
    "end_screw",
    "Screw of the end plate",
    "screw",
    dict(dia=ph(5.6, "UA_R+MOTO", "head", 0.5), h=est(1.0, "sunk in its dish, just below the face", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.6, 1.0], bevel=0.3),
            dict(box=[3.0, 0.8, 1], at=[0, 0, 0.5], cut=True),
            dict(box=[0.8, 3.0, 1], at=[0, 0, 0.5], cut=True),
        ],
        c="photo",
        src="MOTO",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#202022",
    finish="black",
    refs=[("MOTO", "two of them close up"), ("UA_R", "all five"), ("HERO", "left end")],
    build=["Flat cross-head in a dish."],
)

# ---- rear -----------------------------------------------------------------------------------------------------------------
RZ = 40.0
rp = lambda x, z: [round(163 - x, 3), round(RZ - z, 3)]


def rrect(x, z, w, h, r, n=5):
    return [
        rp(
            x + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * k / n)),
            z + sz * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * k / n)),
        )
        for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    ]


VENTS = [169 + 6 * k for k in range(10)] + [239 + 6 * k for k in range(5)]
PANEL = [
    rp(*q)
    for q in (
        (48.5, 16),
        (76.8, 16),
        (76.8, 5),
        (249.0, 5),
        (249.0, 16),
        (277.4, 16),
        (277.4, 52),
        (274, 55.5),
        (270, 60),
        (270, 75),
        (56, 75),
        (56, 60),
        (52, 55.5),
        (48.5, 52),
    )
]
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(w=re_(228.9, "x 48.5 to 277.4"), hgt=re_(70.0, "z 5 to 75, its upper edge behind the case", 1.0), h=sd(1.0, "sheet")),
    dims=dict(
        vent_slots=re_(15, "count", 0),
        vent_w=re_(3.0),
        vent_h=re_(15.0),
        vent_pitch=re_(6.0),
        locating_hole_dia=re_(3.0),
        lock_slot_w=re_(7.8),
        lock_slot_h=re_(4.0),
        tray_part_w=re_(172.2, "x 76.8 to 249 goes down to z 5"),
    ),
    profile=dict(
        kind="plan",
        xy=PANEL,
        holes=[rrect(x, 63.0, 3.0, 15.0, 1.49) for x in VENTS]
        + [
            rrect(263.0, 38.0, 7.8, 4.0, 0.6),
            rrect(273.0, 49.0, 3.0, 3.0, 1.49),
            rrect(253.0, 27.0, 3.0, 3.0, 1.49),
            rrect(106.2, 49.5, 2.0, 4.2, 0.4),
        ],
        c="drw",
        src="REAR",
        tol=0.15,
    ),
    look=dict(type="panel"),
    material="steel sheet",
    colour="#161617",
    finish="matt black, white printing",
    detail=[
        "Lies 8 mm behind the outermost edge of the case.",
        "Fifteen upright vent slots in two groups of ten and five.",
        "Kensington slot under a small padlock sign; two bright pin heads show in the locating holes.",
    ],
    refs=[
        ("REAR", "outline and openings"),
        ("BACK", "close up"),
        ("MREAR", "maker picture, straight on"),
        ("UA_B", "used unit A"),
        ("UB_B", "used unit B"),
    ],
    build=["Cut the sheet with its slots, print it white."],
)
P.part(
    "panel_screw",
    "Screw of the rear panel",
    "screw",
    dict(dia=ph(6.2, "BACK", "head", 0.5), h=ph(2.0, "LAST+BACK", "head", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.1, 0], [3.1, 0.8], [2.5, 1.6], [1.4, 2.0], [0, 2.0]]),
            dict(box=[3.4, 0.8, 1.2], at=[0, 0, 1.1], cut=True),
            dict(box=[0.8, 3.4, 1.2], at=[0, 0, 1.1], cut=True),
        ],
        c="photo",
        src="BACK",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#29292b",
    finish="black, slightly bright on the edges",
    refs=[
        ("BACK", "fourteen on the panel, two in the upright slots"),
        ("UA_B", "the same on a used unit"),
        ("UA_U", "seen from below"),
    ],
    build=["Pan head with a cross."],
)
RING = lambda c: [
    dict(
        rz=[[4.6, 0], [5.5, 0], [5.5, 0.8], [4.3, 1.5], [4.15, 1.8], [4.15, 6.6], [3.8, 7.0], [2.9, 7.0], [2.9, 1.0], [4.6, 0]],
        colour="#c5c7c9",
        metal=True,
    ),
    dict(rz=[[1.6, 0.5], [2.9, 0.5], [2.9, 6.5], [1.6, 6.5], [1.6, 0.5]], colour=c),
]
RCA = dict(dia=re_(11.0, "flange"), protrude=dm(7.0, "edge at y 1.0 in the plan", 0.3))
for n, name, c, cn, rf in (
    ("rca_white", "RCA socket, white", "#e9e9e6", "white", [("SPRCA", "the pair on its own")]),
    ("rca_red", "RCA socket, red", "#c2202a", "red", [("SPRCA", "the pair on its own")]),
    ("rca_orange", "RCA socket, orange", "#d8602a", "orange", [("MREAR", "maker picture")]),
):
    P.part(
        n,
        name,
        "socket",
        dict(RCA),
        dims=dict(sleeve_dia=re_(8.3), hole_dia=re_(3.3)),
        profile=dict(kind="solids", solids=RING(c), c="drw", src="REAR+DIM", tol=0.3),
        look=dict(type="socket", style="rca", ring_color=c),
        material="nickel-plated brass, plastic",
        colour="#c5c7c9",
        finish=f"bright metal with a {cn} ring",
        refs=[("REAR", "circles"), ("BACK", "close up")] + rf,
        build=["Turned sleeve with a coloured ring inside."],
        standard="rca-socket",
    )
P.part(
    "jack_35",
    "3.5 mm jack FADER",
    "socket",
    dict(dia=re_(7.4, "black collar"), protrude=ph(0.8, "BACK", "collar", 0.5)),
    dims=dict(hole_dia=re_(3.6)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[1.8, 0], [3.7, 0], [3.7, 0.5], [3.4, 0.8], [1.8, 0.8], [1.8, 0]])],
        c="drw",
        src="REAR",
        tol=0.2,
    ),
    look=dict(type="socket", style="minijack"),
    material="black plastic",
    colour="#0f0f10",
    finish="matt",
    refs=[("REAR", "circles"), ("BACK", "close up"), ("MREAR", "maker picture")],
    build=["Low round collar with a hole."],
)
P.part(
    "rj45",
    "RJ45 socket LINK",
    "socket",
    dict(w=re_(17.4), hgt=re_(14.1), protrude=ph(0.4, "BACK", "metal shell", 0.3)),
    dims=dict(opening_w=re_(13.8), opening_h=re_(10.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[17.4, 14.1, 0.4], r=0.3),
            dict(box=[13.8, 7.4, 2], at=[0, 1.0, -0.6], cut=True),
            dict(box=[7.6, 3, 2], at=[0, -3.8, -0.6], cut=True),
            dict(box=[14.4, 11.4, 0.1], at=[0, 0, 0], colour="#141415"),
        ],
        c="drw",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="socket", style="rj45"),
    material="steel shell",
    colour="#a9aaa6",
    finish="bright shell, dark inside with gold contacts",
    refs=[("REAR", "shell and opening"), ("BACK", "close up"), ("UA_B", "used unit")],
    build=["Metal frame, stepped opening with the notch for the latch above."],
    standard="rj45-jack",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=re_(11.4), hgt=re_(10.0), protrude=ph(0.4, "BACK", "metal shell", 0.3)),
    dims=dict(opening_w=re_(8.4), opening_h=re_(7.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[11.4, 10.0, 0.4], r=0.3),
            dict(
                xy=[[-4.2, 3.9], [4.2, 3.9], [4.2, -1.8], [2.4, -3.9], [-2.4, -3.9], [-4.2, -1.8]], h=2, at=[0, 0, -0.6], cut=True
            ),
            dict(box=[9, 8.4, 0.1], colour="#101011"),
            dict(box=[5.6, 3.4, 0.3], at=[0, 0.2, 0.02], colour="#e2631c"),
        ],
        c="drw",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, orange insert",
    colour="#b9bab8",
    finish="bright shell, orange tongue",
    refs=[("REAR", "shell"), ("BACK", "close up"), ("UA_B", "used unit")],
    build=["Shell with bevelled upper corners, orange tongue inside."],
    standard="usb-b-receptacle",
)
EIGHT = (
    [dict(cyl=[8.6, 2], at=[s * 3.9, 0, -0.6], cut=True) for s in (-1, 1)]
    + [dict(box=[7, 5.4, 2], at=[0, 0, -0.6], cut=True)]
    + [dict(box=[17.6, 10, 0.1], colour="#0a0a0b")]
    + [dict(cyl=[2.4, 0.5], at=[s * 4.2, 0, 0.05], colour="#a9a9a5", metal=True) for s in (-1, 1)]
)
P.part(
    "ac_inlet",
    "AC inlet, figure 8",
    "socket",
    dict(w=re_(19.2), hgt=re_(11.6), protrude=ph(1.0, "BACK", "black frame", 0.5)),
    dims=dict(opening_w=re_(16.5), opening_h=re_(8.6)),
    profile=dict(kind="solids", solids=[dict(box=[19.2, 11.6, 1.0], r=0.3)] + EIGHT, c="drw", src="REAR", tol=0.3),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic",
    colour="#101011",
    finish="satin",
    refs=[("REAR", "frame and figure 8"), ("BACK", "close up"), ("UA_B", "used unit")],
    build=["Black frame, figure-8 opening with two pins."],
    standard="iec-c8-inlet",
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(w=re_(29.0, "frame"), hgt=re_(17.6, "frame"), protrude=dm(8.0, "housing reaches y 0 in the plan", 0.4)),
    dims=dict(housing_w=re_(20.4), housing_h=re_(17.0), rocker_w=re_(17.0), rocker_h=re_(14.7)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [1.2, 1.4]], w=29.0, d=17.6, r=2.0),
            dict(box=[20.4, 16.8, 8.0], r=0.8, bevel=0.5),
            dict(box=[17.0, 14.7, 3], r=0.4, at=[0, 0, 6.0], cut=True),
            dict(box=[16.4, 14.1, 6.9], r=0.4, bevel=0.5, colour="#1d1d1f"),
        ],
        c="drw",
        src="REAR+DIM",
        tol=0.4,
    ),
    look=dict(type="switch", style="push", state="released"),
    material="black plastic",
    colour="#121213",
    finish="satin",
    detail=["A push switch: in = on, out = off (small signs printed on the top face)."],
    motion=dict(kind="press", axis="y", travel_mm=est(3.0, "usual for a latching mains switch", 1.0)),
    refs=[("REAR", "frame, housing and key"), ("BACK", "close up"), ("LAST", "from the side"), ("UA_B", "used unit")],
    build=["Low frame, box housing, key inside it."],
)
P.part(
    "cord_holder",
    "Cord holder",
    "other",
    dict(w=re_(9.6), hgt=re_(18.9), protrude=dm(7.5, "reaches y .5 in the plan", 0.4)),
    dims=dict(sheet=ph(1.2, "LAST+UA_U", "strap", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=r3(
                    [
                        [-4.8, 1],
                        [-4.8, -6.6],
                        [-4.2, -8.2],
                        [-2.6, -9.2],
                        [0, -9.45],
                        [2.6, -9.2],
                        [4.2, -8.2],
                        [4.8, -6.6],
                        [4.8, 1],
                    ]
                ),
                h=1.2,
            ),
            dict(side=[[0.8, 0], [0.8, 1.2], [3.2, 6.6], [4.4, 7.5], [9.45, 7.5], [9.45, 6.3], [4.8, 6.3], [2.2, 0]], w=9.6),
        ],
        c="drw",
        src="REAR+DIM",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="white nylon",
    colour="#dcdcd6",
    finish="satin white",
    detail=["A bent strap held by one of the panel screws; the power cord hangs in it."],
    refs=[("BACK", "close up"), ("REAR", "outline"), ("UA_U", "from below"), ("UA_B", "used unit")],
    build=["Flat strap with a round upper end, bent outward below."],
    unknown=["exact bend"],
)

# ---- underside ------------------------------------------------------------------------------------------------------------
u_ = lambda v, how=None, tol=1.5: ph(v, "UA_U+UB_U", how or "two photos from below, cameras solved on the feet", tol)
BX, BY = 163.0, 178.0
b2 = lambda x, y: (round(x - BX, 2), round(y - BY, 2))
WIN = [(25.0, 160.5), (56.4, 120.3), (257.6, 161.0), (258.4, 29.5)]
wing = lambda x0, x1, wins: dict(
    xy=[[x0 - BX, 8.5 - BY], [x1 - BX, 8.5 - BY], [x1 - BX, 347 - BY], [x0 - BX, 347 - BY]],
    holes=[
        [
            [a, b]
            for a, b in (
                (x - 4.8 - BX, y - 8 - BY),
                (x + 4.8 - BX, y - 8 - BY),
                (x + 4.8 - BX, y + 8 - BY),
                (x - 4.8 - BX, y + 8 - BY),
            )
        ]
        for x, y in wins
    ],
    h=0.8,
)
THOLES = [ring_pts(*b2(x, y), 4.2, 12) for x, y in ((111.3, 334.5), (216.4, 334.0), (111.5, 223.2), (215.7, 222.8))] + [
    [[a - BX, b - BY] for a, b in ((145.4, 110.0), (155.6, 110.0), (155.6, 138.5), (145.4, 138.5))]
]
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=u_(310.0, "x 8 to 318", 3.0),
        d=u_(338.5, "y 8.5 to 347", 3.0),
        h=sd(12.3, "the trough stands 11.5 lower than the wings"),
    ),
    dims=dict(
        trough_w=re_(172.2, "x 76.8 to 249"),
        trough_z=re_(5.0, "its underside above the desk"),
        sheet=sd(1.0, tol=0.2),
        window_w=u_(9.6),
        window_d=u_(16.0),
        dimple_dia=u_(13.0),
    ),
    profile=dict(
        kind="solids",
        base="underside of the wings, 16.5 above the desk",
        solids=[
            wing(8.0, 77.0, WIN[:2]),
            wing(249.0, 318.0, WIN[2:]),
            *[
                dict(pts=[[min(a, b), 0.8], [min(a, b), -11.5], [max(a, b), -11.5], [max(a, b), 0.8]], d=338.5)
                for a, b in ((-86.2, -85.2), (85.0, 86.0))
            ],
            dict(xy=[[-85.2, -169.4], [85, -169.4], [85, 160.6], [-85.2, 160.6]], holes=THOLES, h=1.0, at=[0, 0, -11.5]),
        ]
        + [
            dict(
                rz=[[0, -1.0], [3.4, -1.0], [4.4, -0.1], [6.5, 0], [6.5, 0.1], [0, 0.1]], at=[*b2(x, y), -11.45], colour="#c9cecd"
            )
            for x, y in ((150.8, 159.2), (207.6, 113.3))
        ],
        c="photo",
        src="UA_U+UB_U+REAR",
        tol=1.5,
    ),
    look=dict(type="plate"),
    material="zinc-plated steel sheet",
    colour="#b9bfc0",
    finish="bare, light grey, faint cloud pattern",
    detail=[
        "A flat trough runs from front to rear in the middle and stands 11 mm lower than the wings; the feet stand on the wings.",
        "Four windows with bent tabs, one long window, four round holes, two pressed dimples, small tabs and holes.",
        "The vertical walls of the trough are closed; its front end is covered by the black lip.",
    ],
    refs=[
        ("UA_U", "whole underside"),
        ("UB_U", "whole underside, second unit"),
        ("REAR", "trough from the rear"),
        ("SIDE", "trough from the end"),
    ],
    build=["Bend the sheet, cut windows and holes, press two dimples."],
    unknown=["what is behind the windows"],
)
P.part(
    "bottom_screw",
    "Screw in the bottom plate",
    "screw",
    dict(dia=fr(6.0, "pan head in the front elevation", 0.3), h=fr(1.7, "z 14.2 to 16")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [2.9, 0.6], [2.2, 1.3], [1.2, 1.7], [0, 1.7]]),
            dict(box=[2.8, 0.7, 1], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.8, 1], at=[0, 0, 0.9], cut=True),
        ],
        c="drw",
        src="FRONT",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("UA_U", "five on the wings"), ("UB_U", "the same"), ("FRONT", "head in the front elevation")],
    build=["Pan head with a cross."],
)
P.part(
    "front_lip",
    "Lip under the front",
    "panel",
    dict(
        w=fr(177.0, "x 74.5 to 251.5"),
        d=sd(27.6, "y 338.4 to 366; the rear edge comes from the photos from below", 1.5),
        h=sd(14.4, "z 1.6 to 16"),
    ),
    profile=dict(
        kind="solids",
        base="1.6 above the desk",
        solids=[
            dict(
                side=[
                    [-13.8, 3.4],
                    [-13.8, 0.6],
                    [-13.2, 0],
                    [3.4, 0],
                    [5.17, 2.14],
                    [6.0, 10.84],
                    [13.0, 10.84],
                    [13.8, 12.4],
                    [13.8, 14.4],
                    [-13.8, 14.4],
                ],
                w=177.0,
            )
        ],
        c="drw",
        src="SIDE+FRONT",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#151516",
    finish="satin black",
    detail=["Covers the front end of the trough and leans back below."],
    refs=[
        ("SIDE", "side outline"),
        ("FRONT", "width"),
        ("MON6", "from the front"),
        ("UA_U", "from below"),
        ("UB_U", "from below"),
    ],
    build=["Pull the side outline along the width."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=pub(55.0, "DIM", '"(55.0)"'), h=FOOT),
    dims=dict(
        neck_dia=fr(54.0),
        ring_z0=fr(1.5),
        ring_z1=fr(12.5),
        sole_dia=u_(52.0, "black sole", 1.0),
        pad_dia=fr(30.0),
        hole_dia=u_(8.5, "hole in the middle", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(
                rz=[[25.8, 0.8], [27.0, 0.8], [27.5, 1.5], [27.5, 12.5], [27.0, 12.7], [27.0, 16.0], [25.8, 16.0], [25.8, 0.8]],
                colour="#cfd1d3",
                metal=True,
            ),
            dict(rz=[[4.2, 0.9], [15, 0.9], [25.9, 0.9], [25.9, 15.8], [4.2, 15.8], [4.2, 0.9]], colour="#141415"),
            dict(rz=[[4.2, 0], [15, 0], [15, 1], [4.2, 1], [4.2, 0]], colour="#1c1a19"),
        ],
        c="drw",
        src="FRONT+SIDE",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="plastic with a silver ring, rubber sole",
    colour="#cfd1d3",
    finish="satin silver ring, matt black sole",
    detail=["In the drawing the pad in the middle reaches .3 below the desk level: it is soft and gives by that much."],
    refs=[
        ("FRONT", "outline"),
        ("SIDE", "outline"),
        ("UB_U", "from below"),
        ("UA_U", "from below"),
        ("MON6", "silver ring from the front"),
    ],
    build=["Silver ring round a black body, softer pad below."],
    unknown=["the screw inside the hole"],
)
for n, name, w_, d_, col, fin, printed, solids in (
    (
        "label_laser",
        "Laser class label",
        51.5,
        26.5,
        "#e6bd1e",
        "yellow with a black frame",
        ['"CLASS 1 LASER PRODUCT"'],
        [dict(box=[51.5, 26.5, 0.1], r=1, colour="#121212"), dict(box=[43.5, 18.5, 0.12], r=0.5, colour="#e6bd1e")],
    ),
    (
        "label_warning",
        "Warning label",
        75.5,
        34.5,
        "#1b1b1c",
        "black with white print",
        [
            "WARNING: SHOCK HAZARD - DO NOT OPEN.",
            "AVIS: RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR.",
            "three lines of Japanese safety text",
        ],
        [dict(box=[75.5, 34.5, 0.1], r=1)],
    ),
    (
        "label_rating",
        "Rating label",
        61.5,
        35.5,
        "#a9b2bb",
        "silver-grey with black print",
        [
            "maker name (keep blank)",
            "MODEL NO. DN-SC3900",
            "100V~ 50/60Hz 30W",
            "NO. and serial number",
            "MADE IN CHINA",
            "letters A to Z in two rows",
        ],
        [dict(box=[61.5, 35.5, 0.1], r=0.5)],
    ),
    (
        "label_serial",
        "Serial number label",
        39.0,
        8.0,
        "#e9e9e4",
        "white with bars",
        ["bar code and serial number"],
        [dict(box=[39.0, 8.0, 0.1], r=0.3), dict(box=[35, 2.6, 0.12], at=[0, -1.6, 0], colour="#2a2a2a")],
    ),
    (
        "label_year",
        "Year label",
        23.8,
        8.0,
        "#eceae2",
        "white with black figures",
        ["year of make"],
        [dict(box=[23.8, 8.0, 0.1], r=0.3)],
    ),
):
    P.part(
        n,
        name,
        "label",
        dict(w=u_(w_), d=u_(d_), h=est(0.1, "film", 0.05)),
        profile=dict(kind="solids", solids=solids, c="photo", src="UA_U", tol=1.5),
        look=dict(type="label"),
        material="printed film",
        colour=col,
        finish=fin,
        printed=printed,
        refs=[("UA_U", "on unit A"), ("UB_U", "on unit B, a few mm away")],
        build=["Thin film with print."],
    )

# ---- front ----------------------------------------------------------------------------------------------------------------
P.part(
    "front_light",
    "Light bar",
    "lens",
    dict(w=fr(120.6), hgt=fr(3.8), h=est(3.0, "depth of the light guide", 1.5)),
    dims=dict(set_back=est(0.3, "looks level with the wall, a fine line round it", 0.3)),
    profile=dict(
        kind="solids", solids=[dict(inset=[[0, 0], [0, 2.8], [0.2, 3.0]], w=120.4, d=3.6, r=1.75)], c="drw", src="FRONT", tol=0.2
    ),
    look=dict(type="lens", light="#4aa3ff"),
    material="translucent plastic",
    colour="#9aa7b4",
    finish="grey-white when off",
    light=dict(colour="#dfe9f2", where="whole bar; its colour when lit is not seen on any picture"),
    refs=[("FRONT", "outline"), ("MON6", "off, from the front"), ("OPEN", "off"), ("HERO", "dark, from the left")],
    build=["Long bar with round ends."],
    unknown=["colour when lit"],
)
P.part(
    "slot_inside",
    "Inside of the disc slot",
    "panel",
    dict(w=fr(126.0), hgt=fr(16.0, tol=0.5), h=est(1.0, "dark wall that closes the slot in the model", 0.5)),
    look=dict(type="panel"),
    material="black plastic and felt (est)",
    colour="#060607",
    finish="gloss black lip in front, dark behind",
    refs=[("MON6", "slot from the front"), ("FRONT", "lines inside the slot"), ("UB_F", "used unit")],
    build=["Dark lip and dark space behind it."],
    unknown=["the dust felt"],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------
MILK, DARK = "#c3cbd0", "#141416"
KH = sd(1.5, "key tops at 91.5")
KEYREF = [("DIM", "plan"), ("SIDE", "height")]


def rad(n):
    L = pts_of(n)
    y0 = min(b for _, b in L)
    x1 = max(a for a, _ in L)
    return round(x1 - max(a for a, b in L if b < y0 + 0.02), 2)


def key_body(n_base, colour=None, h=1.5, soft=0.35, deep=2.4):
    f = raw_[f"F{n_base}"]
    w, d = round(f["w"], 3), round(f["h"], 3)
    q = dict(
        inset=[[0, -deep], [0, h - soft], [round(soft * 0.3, 3), h - round(soft * 0.3, 3)], [soft, h]],
        w=w,
        d=d,
        r=round(min(rad(n_base), w / 2 - 0.01, d / 2 - 0.01), 2),
    )
    if colour:
        q["colour"] = colour
    return q


def key(
    id,
    name,
    n_open,
    n_base,
    milk,
    refs,
    detail=(),
    h=None,
    light=None,
    travel=0.5,
    colour=None,
    shape=None,
    glow=None,
    style="flat",
    **k,
):
    b, hh = T[f"F{n_base}"], h or KH
    size = dict(dia=b.w, h=hh) if raw_[f"F{n_base}"]["kind"] == "circle" else dict(w=b.w, d=b.h, h=hh)
    dims = {}
    if n_open:
        o = T[f"F{n_open}"]
        dims = (
            dict(opening_dia=o.w)
            if "dia" in size
            else dict(opening_w=o.w, opening_d=o.h, opening_corner_r=dm(rad(n_open), "corner of the opening"))
        )
    if "dia" in size:
        rr = float(b.w) / 2
        body = dict(
            rz=[
                [0, -2.4],
                [round(rr, 3), -2.4],
                [round(rr, 3), float(hh) - 0.35],
                [round(rr - 0.1, 3), float(hh) - 0.1],
                [round(rr - 0.35, 3), float(hh)],
                [0, float(hh)],
            ]
        )
    else:
        body = shape or key_body(n_base, h=float(hh))
        dims["corner_r"] = dm(rad(n_base) if not shape else 1.35, "corner of the key")
    P.part(
        id,
        name,
        "button",
        size,
        dims=dims,
        profile=dict(kind="solids", base="top face", solids=[body], c="drw", src="DIM+SIDE", tol=0.15),
        look=dict(type="button", style=style, **({"light": light} if light else {})),
        light=dict(colour=light, where="whole key glows from inside") if light and milk else None,
        material="translucent plastic" if milk else "soft-touch plastic",
        colour=colour or (MILK if milk else DARK),
        finish="satin, grey-white when off" if milk else "matt black, white print",
        detail=["The key goes on below the face; a ring of the same material shows deep in the opening."] + list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "usual for this kind of key", 0.3)),
        refs=KEYREF + refs,
        build=["Rounded key with a small edge radius; opening about 1 mm wider all round."],
        **k,
    )


D_ = lambda base, h=1.5: dict(xy=None)


def dkey(n_base, h=1.5):
    L = pts_of(n_base)
    f = raw_[f"F{n_base}"]
    return own(L if L[0] != L[-1] else L[:-1], f["x"], f["y"])


def dbody(n_top, n_base):
    a, b = raw_[f"F{n_top}"], raw_[f"F{n_base}"]
    g = b["w"] / a["w"], b["h"] / a["h"]
    L = dkey(n_top)
    return [dict(xy=r3([(x * g[0], y * g[1]) for x, y in L]), h=3.55, at=[0, 0, -2.4]), dict(xy=L, h=0.35, at=[0, 0, 1.15])]


def dpart(id, name, n_open, n_base, n_top, refs, detail=()):
    key(id, name, n_open, n_base, False, refs, detail, shape=dict(box=[1, 1, 1]))
    P.parts[id]["profile"]["solids"] = dbody(n_top, n_base)


key("key_auto_loop", "AUTO LOOP key", 3028, 3042, True, [("LOOP", "off and lit"), ("HOTC", "close up")], light="#ff3a2c")
dpart(
    "key_minus",
    "AUTO LOOP minus key",
    3033,
    3035,
    3034,
    [("LOOP", "close up"), ("USBS", "from the front")],
    ["Round left end, square right end."],
)
dpart(
    "key_plus",
    "AUTO LOOP plus key",
    3025,
    3044,
    3043,
    [("USBS", "from the front"), ("HOTC", "close up")],
    ["Round right end, square left end."],
)
key(
    "key_cue",
    "A, B and hot cue key",
    3058,
    3061,
    True,
    [("LOOP", "six of them"), ("HOTC", "lit red"), ("HERO", "lit pink and off"), ("FLAT", "lit orange")],
    ["Six alike: A, B and hot cues 1 to 4; only the print differs."],
    light="#ff7a45",
)
key("key_big_dark", "EXIT/RELOOP and CLR key", 3046, 3049, False, [("LOOP", "close up"), ("HOTC", "close up")])
key(
    "key_round_8",
    "Small round key",
    3116,
    3115,
    False,
    [("SELE", "four in a row"), ("MOTO", "close up"), ("KEYA", "PITCH RANGE and KEY ADJUST")],
    ["Eight alike: TIME, DISPLAY, SINGLE/CONT., MEMO/UTIL., LOCK, MIDI BANK 2, PITCH RANGE, KEY ADJUST."],
)
key("key_usb_eject", "USB eject key", 3004, 3003, False, [("USBS", "close up"), ("LOOP", "close up")])
key(
    "key_reverse",
    "REVERSE and VINYL key",
    3039,
    3087,
    True,
    [("REVS", "REVERSE lit"), ("VINY", "VINYL lit"), ("MON3", "both off")],
    light="#ff3a5c",
)
key("key_hotlist", "HOT LIST key", 3008, 3127, False, [("SELE", "close up"), ("WAVE", "from the front")])
dpart("key_back", "BACK key", 3007, 3120, 3119, [("SELE", "close up"), ("WAVE", "from the front")], ["Round left end."])
dpart("key_forward", "Forward key", 3121, 3123, 3122, [("SELE", "close up"), ("MOTO", "close up")], ["Round right end."])
key(
    "key_shift",
    "SHIFT key",
    3009,
    3118,
    True,
    [("SELE", "close up"), ("MOTO", "close up"), ("MON3", "from the front")],
    ["Cream coloured; it has no light in any picture."],
    colour="#e3dec4",
)
key(
    "key_round_11",
    "DUMP and BPM SYNC key",
    2997,
    2996,
    True,
    [("CUEP", "BPM SYNC"), ("MOTO", "DUMP"), ("FLAT", "both lit")],
    light="#ff5030",
)
key(
    "key_eject",
    "DISC EJECT key",
    451,
    3125,
    True,
    [("SELE", "close up"), ("MOTO", "close up"), ("WAVE", "from the front")],
    ["Sits in a wider opening than the other round keys."],
    light="#c9f060",
)
key("key_tap", "TAP key", 2991, 3097, False, [("KEYA", "close up"), ("MON3", "from the front")])
key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    3090,
    3092,
    False,
    [("CUEP", "close up, lit signs"), ("SPKEY", "both on their own"), ("HERO", "from the left")],
    [
        "A narrow raised frame of 1.5 runs round the flat top; only the sign lights up: CUE red, PLAY/PAUSE yellow-green.",
        "Both keys come in one moulding with a common hinge.",
    ],
    h=sd(2.0, "key tops at 92.0"),
    travel=0.8,
)
P.parts["key_transport"]["profile"]["solids"] = [
    key_body(3092, h=2.0),
    dict(box=[27.0, 20.7, 1], r=0.6, at=[0, 0, 1.8], cut=True),
]
P.parts["key_transport"]["look"]["light"] = "#ff3a2c"
P.parts["key_transport"]["light"] = dict(colour="#ff3a2c", where="only the sign: CUE red, PLAY/PAUSE yellow-green #c6d92a")
SEA = [dict(xy=dkey(3082), h=3.9, at=[0, 0, -2.4])]
(
    dpart(
        "key_well_left",
        "Search and bend key, left",
        None,
        3083,
        3082,
        [("REVS", "close up"), ("KEYA", "PITCH BEND minus"), ("HERO", "from the left")],
        ["Three alike: TRACK SEARCH back, FAST SEARCH back, PITCH BEND minus. Two keys stand face to face in one oval opening."],
    )
    if raw_.get("F3083") and raw_["F3083"].get("kind")
    else None
)
dpart(
    "key_well_right",
    "Search and bend key, right",
    None,
    3085,
    3084,
    [("REVS", "close up"), ("KEYA", "PITCH BEND plus"), ("HERO", "from the left")],
    ["Mirror image of the left key."],
)
P.part(
    "key_well",
    "Oval opening for two keys",
    "panel",
    dict(w=dm(35.9), d=dm(15.9), h=est(0.4, "dark floor under the keys", 0.3)),
    dims=dict(
        opening_w=dm(36.0), opening_d=dm(16.0), opening_corner_r=dm(8.0), depth=ph(2.0, "HERO+REVS", "floor below the face", 0.8)
    ),
    profile=dict(kind="solids", solids=[dict(inset=[[0, 0], [0, 0.4]], w=35.9, d=15.9, r=7.9)], c="drw", src="DIM", tol=0.2),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("DIM", "outline"), ("REVS", "close up"), ("HERO", "from the left")],
    build=["Oval opening with a dark floor."],
)
key(
    "key_hood",
    "Source key on the hood",
    None,
    3138,
    True,
    [("USBR", "USB lit red"), ("WAVE", "four from the front"), ("FLAT", "all lit")],
    ["Four alike: CD, USB, LINK, MIDI. Lit yellow-green, red, orange and blue."],
    light="#d6ef5a",
)
P.part(
    "usb_cap",
    "USB cap",
    "button",
    dict(w=dm(25.6), d=dm(17.6), h=sd(2.0, "top at 92.0")),
    dims=dict(
        opening_w=T["F3140"].w,
        opening_d=T["F3140"].h,
        opening_corner_r=dm(2.0),
        corner_r=dm(1.8),
        tab_w=dm(14.0),
        tab_d=dm(7.2, "tab reaches y 30.7"),
        tab_raise=ph(1.0, "LOOP+HOTC", "tab above the cap", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.4], [0, 1.6], [0.4, 2.0]], w=25.6, d=17.6, r=1.8),
            dict(box=[14.0, 7.2, 1.0], r=1.6, bevel=0.4, at=[0, 9.4, 2.0]),
            dict(box=[14.0, 1.0, 0.5], at=[0, 12.4, 3.0], bevel=0.2),
        ],
        c="drw",
        src="DIM+SIDE",
        tol=0.5,
    ),
    look=dict(type="button"),
    material="soft rubber",
    colour="#121213",
    finish="matt",
    detail=[
        "Lifts off; under it lies a USB A socket. The USB sign is moulded into it and hard to see.",
        "A raised tab at its front edge gives a grip.",
    ],
    refs=[("SPUSB", "the cap on its own"), ("LOOP", "close up"), ("USBS", "taken off"), ("DIM", "plan"), ("SIDE", "height")],
    build=["Flat cap with a raised grip tab."],
)
P.part(
    "usb_a",
    "USB type A socket under the cap",
    "socket",
    dict(
        w=ph(13.4, "USBS", "share of the opening round it; the standard shell is 13.1", 1.0),
        d=est(5.7, "shared part: USB A receptacle", 0.3),
        h=est(0.3, "edge of the shell in the opening", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    material="steel shell",
    colour="#a8a8a4",
    finish="bright",
    refs=[("USBS", "open, with a stick"), ("UA_B", "open, from the rear")],
    build=["Standard USB A socket, flat in the opening."],
    standard="usb-a-receptacle",
)

# ---- knobs, fader, lights -------------------------------------------------------------------------------------------------
FL = 24
SELB = [
    dict(
        rz=(
            [[8.75, 0], [8.75, 1.2], [8.45, 1.5], [0, 1.5], [0, 0]]
            if False
            else [[0, 0], [8.75, 0], [8.75, 1.2], [8.45, 1.48], [0, 1.48]]
        ),
        colour="#1a1a1b",
    ),
    dict(rz=[[0, 1.4], [7.75, 1.4], [7.75, 9.2], [7.3, 9.7], [6.9, 10.0], [0, 10.0]]),
    *[
        dict(
            box=[1.25, 0.5, 7.8],
            r=0.12,
            at=[
                round(7.78 * math.sin(math.radians(360 / FL * k)), 3),
                round(-7.78 * math.cos(math.radians(360 / FL * k)), 3),
                1.45,
            ],
            turn=round(360 / FL * k, 2),
        )
        for k in range(FL)
    ],
]
P.part(
    "knob_sel",
    "SEL. knob",
    "encoder",
    dict(dia=dm(16.0), h=sd(10.0, "top at 100.0")),
    dims=dict(
        opening_dia=dm(20.5),
        collar_dia=dm(17.5),
        collar_h=sd(1.48),
        top_dia=dm(14.0),
        flutes=dm(24, "count of the short marks round the top", 2),
    ),
    profile=dict(kind="solids", base="top face", solids=SELB, c="drw", src="DIM+SIDE", tol=0.2),
    look=dict(type="encoder", style="fluted", cap_color="#b9bbbd"),
    material="metal or metal-plated plastic",
    colour="#b9bbbd",
    finish="satin silver, fluted, turned top",
    detail=["Turns without end; pressing it selects."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("DIM", "rings and flutes"),
        ("SIDE", "height and flutes"),
        ("SELE", "close up"),
        ("WAVE", "from the front"),
        ("MON3", "from the front"),
    ],
    build=["Turn the knob, cut the flutes, dark collar below."],
)
P.part(
    "sel_ring",
    "Light ring round SEL.",
    "ring",
    dict(dia=dm(26.0), h=est(0.3, "nearly level with the face", 0.2)),
    dims=dict(opening_dia=dm(26.6), inner_dia=dm(20.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[10.25, -2], [13.0, -2], [13.0, 0.15], [12.85, 0.3], [10.4, 0.3], [10.25, 0.15], [10.25, -2]],
                colour="#b4bcc4",
            )
        ],
        c="drw",
        src="DIM",
        tol=0.2,
    ),
    look=dict(type="ring", light="#3a6dff"),
    light=dict(colour="#3a6dff", where="whole ring blue"),
    material="translucent plastic",
    colour="#b4bcc4",
    finish="grey-white when off",
    refs=[("DIM", "circles"), ("SELE", "lit blue"), ("MON3", "off"), ("FLAT", "lit from above")],
    build=["Flat ring."],
)
KN = 14


def flute(k, n=KN):
    a = 360 / n * k
    return dict(
        cyl=[1.1, 12], at=[round(5.25 * math.sin(math.radians(a)), 3), round(-5.25 * math.cos(math.radians(a)), 3), 1.6], cut=True
    )


P.part(
    "knob_time",
    "START TIME and STOP TIME knob",
    "knob",
    dict(dia=sd(11.6, "collar"), h=sd(12.7, "top at 102.7")),
    dims=dict(
        opening_dia=dm(13.0),
        body_dia=sd(9.9, "at the foot"),
        top_dia=sd(9.3),
        flutes=dm(KN, "count of the notches", 2),
        pointer_w=dm(0.7),
        pointer_len=dm(2.5),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, 1.4], [4.95, 1.4], [4.65, 11.7], [4.24, 12.15], [2.5, 12.55], [0, 12.7]])]
        + [flute(k) for k in range(KN)]
        + [
            dict(rz=[[0, -1.5], [5.8, -1.5], [5.8, 1.2], [5.5, 1.48], [0, 1.48]]),
            dict(box=[0.7, 2.5, 0.5], at=[0, -2.75, 12.05], colour="#ededed"),
        ],
        c="drw",
        src="SIDE+DIM",
        tol=0.2,
    ),
    look=dict(type="knob", style="pointer", cap_color="#161617", body_color="#0e0e0f"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black, white pointer on top",
    detail=["Two alike. Tall and slim with narrow notches and a round collar.", "Drawn and shown with the pointer to the rear."],
    motion=dict(kind="rotate", axis="z", range_deg=dm(300, "end marks of the printed scale", 10)),
    refs=[("SIDE", "side outline"), ("DIM", "plan"), ("MOTO", "close up"), ("VINY", "STOP TIME from the front")],
    build=["Turn collar and body, cut the notches, add the pointer."],
)
P.part(
    "time_panel",
    "Panel of the START and STOP knobs",
    "panel",
    dict(w=dm(26.0), d=dm(63.0), h=ph(1.5, "MOTO+OPEN", "depth of the groove round it", 0.7)),
    dims=dict(
        opening_w=dm(26.0),
        opening_d=dm(63.0),
        opening_corner_r=dm(2.6, tol=0.4),
        island_w=dm(22.0),
        island_d=dm(59.0),
        island_r=dm(1.0),
        outer_bevel_w=dm(27.0),
        outer_bevel_d=dm(64.0),
    ),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[
            dict(box=[26.0, 63.0, 0.3], r=2.5, colour="#0c0c0d"),
            dict(box=[22.0, 59.0, 1.5], r=1.0, bevel=0.1),
            dict(cyl=[13.0, 3], at=[0, -14.25, -0.5], cut=True),
            dict(cyl=[13.0, 3], at=[0, 10.25, -0.5], cut=True),
        ],
        c="drw",
        src="DIM+MOTO",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#121213",
    finish="a little glossier than the face, white print",
    detail=["An island level with the top face, parted from it by a groove 2 mm wide."],
    refs=[("DIM", "three outlines"), ("MOTO", "groove close up"), ("OPEN", "from above")],
    build=["Cut the groove, leave the island."],
)
SAD = (
    [[-9.71, 1.5], [9.71, 1.5], [9.55, 3.98]]
    + [
        [round(9.55 - 6.0 * math.sin(math.radians(a)), 3), round(9.98 - 6.0 * math.cos(math.radians(a)), 3)]
        for a in (15, 30, 45, 60, 75, 90)
    ]
    + [[3.4, 11.4], [3.25, 11.62], [1.6, 11.84], [0, 11.9], [-1.6, 11.84], [-3.25, 11.62], [-3.4, 11.4]]
    + [
        [-round(9.55 - 6.0 * math.sin(math.radians(a)), 3), round(9.98 - 6.0 * math.cos(math.radians(a)), 3)]
        for a in (90, 75, 60, 45, 30, 15)
    ]
    + [[-9.55, 3.98]]
)
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(cap=dict(w=dm(16.0), d=dm(19.4), h=sd(11.9, "top at 101.9"), color="#17171a", line=True, line_color="#f0f0f0")),
    dims=dict(base_gap=sd(1.5, "underside above the face"), ridge_d=dm(7.0), line_w=dm(15.0), line_d=dm(1.0)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(side=SAD, w=16.0),
            dict(box=[15.0, 1.0, 0.12], at=[0, 0, 11.85], colour="#f0f0f0"),
            dict(box=[8.0, 1.2, 3.6], at=[0, 0, -2.0], colour="#8d8f91"),
        ],
        c="drw",
        src="SIDE+DIM",
        tol=0.2,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#17171a",
    finish="satin black, white line on the ridge",
    detail=["Saddle shape: two hollow flanks of radius 6 rise to a ridge with a white line."],
    motion=dict(kind="slide", axis="y", travel_mm=dm(100.0, "printed scale")),
    refs=[("SIDE", "side outline"), ("DIM", "plan"), ("MON3", "close up"), ("UB_4", "from above")],
    build=["Pull the side outline along the width, add the white line."],
)
P.part(
    "slit_floor",
    "Dark floor under the fader slit",
    "panel",
    dict(w=dm(3.1), d=dm(109.8), h=est(0.3, "closes the slit in the model", 0.2)),
    look=dict(type="panel"),
    material="black foil (est)",
    colour="#050506",
    finish="matt",
    refs=[("MON3", "dark slit"), ("PITR", "dark slit"), ("VINY", "upper end")],
    build=["Dark strip below the slit."],
)


def led(id, name, dia, refs, col, lit):
    P.part(
        id,
        name,
        "led",
        dict(dia=dm(dia), h=est(0.3, "nearly level", 0.2)),
        dims=dict(opening_dia=dm(dia + 0.05)),
        look=dict(type="led", light=lit),
        light=dict(colour=lit, where="whole light"),
        material="clear plastic",
        colour=col,
        finish="dark when off",
        refs=[("DIM", "circle")] + refs,
        build=["Small round light level with the face."],
    )


led(
    "led",
    "Small round light",
    2.5,
    [("MOTO", "LOCK, off"), ("PITR", "PITCH RANGE and KEY ADJUST"), ("FLAT", "lit")],
    "#2a2a2c",
    "#ff3a2c",
)

# ---- places: case -----------------------------------------------------------------------------------------------------------
P.place("case", "body", 163.0, WYC, 16.0)
P.place("top_cover", "cover", 163.0, 180.25, 87.5, parent="body")
P.place("well_plate", "well_plate", 163.0, 215.0, round(WZ - 1, 2), parent="body")
P.place("motor", "motor", 163.0, 215.0, WZ, parent="well_plate")
for n, (x, y) in enumerate(WELL["screws"]):
    P.place(
        "well_screw",
        f"well_screw_{n + 1}",
        ph(x, "OPEN+OPENF", None, 1.5),
        ph(y, "OPEN+OPENF", None, 2.0),
        WZ,
        face="top",
        parent="well_plate",
    )
for n, (x, y) in enumerate(WELL["motor_screws"]):
    P.place(
        "motor_screw",
        f"motor_screw_{n + 1}",
        ph(x, "OPEN+OPENF", "four in a square round the motor", 1.0),
        ph(y, "OPEN+OPENF", None, 1.5),
        WZ,
        face="top",
        parent="well_plate",
    )
LOW = -1.2  # the platter group sits this much lower on the real unit than in the drawing: see P.gaps
sit = lambda z: ph(round(z + LOW, 2), "MON3+HERO", f"{z:g} in the front elevation, {-LOW:g} lower on the real unit", 0.25)
P.place("platter", "platter", CX, CY, sit(92.5), parent="motor")
P.place("slipmat", "slipmat", CX, CY, sit(104.78), parent="platter")
P.place("disc", "disc", CX, CY, sit(105.3), parent="slipmat")
P.place("fix_plate", "fix_plate", CX, CY, sit(104.8), parent="disc")
P.place("clamp", "clamp", CX, CY, sit(106.8), parent="disc")
P.place("spindle", "spindle", CX, CY, sit(104.7), parent="motor")
for n, y in enumerate((209.5, 220.5)):
    P.place("clamp_screw", f"clamp_screw_{n + 1}", dm(163.0), dm(y), sit(114.6), face="top", parent="clamp")
P.place("front_facet", "front_facet", 163.0, WYC, 16.0, parent="body")
P.place("plinth", "plinth", 163.0, dm(340.6), 90.0, parent="body")
P.place("lamp", "lamp", dm(163.0), dm(342.6), 91.65, parent="plinth")
P.place("hood", "hood", 163.0, 55.0, 90.0, parent="body")
P.place("glass", "glass", None, None, 0.0, on="screen", uv=(62.0, round((67.0 - 30.85) / c15, 3)), parent="hood")
for s, f in ((0, "left"), (1, "right")):
    P.place("name_plate", f"name_plate_{f}", [5.0, 321.0][s], 181.5, 52.0, face=f, parent="body")
    for n, (y, z) in enumerate(((76.8, 60.5), (286.2, 60.5), (76.8, 35.2), (286.2, 35.2), (181.5, 35.2))):
        P.place(
            "end_screw",
            f"end_screw_{f}_{n + 1}",
            [4.1, 321.9][s],
            ph(y, "UA_R", "laid flat on the lettering and grooves", 0.8),
            ph(z, "UA_R", "laid flat on the lettering and grooves", 0.6),
            face=f,
            parent=f"name_plate_{f}",
        )
P.place("rear_panel", "rear_panel", 163.0, 9.0, RZ, face="rear", parent="body")
SCR = [
    (231.5, 68.2),
    (128.5, 60.4),
    (94.8, 68.4),
    (76.8, 60.4),
    (253.1, 48.7),
    (273.0, 26.7),
    (144.1, 44.2),
    (199.2, 39.0),
    (152.9, 28.2),
    (103.9, 37.1),
    (76.9, 44.1),
    (76.7, 27.7),
    (55.4, 36.7),
]
for n, x in enumerate((47.9, 278.1)):
    P.place(
        "panel_screw",
        f"corner_screw_{n + 1}",
        ph(x, "BACK", "photo laid flat on the panel; one in each upright slot", 0.8),
        ph(4.0, "BACK", "on the floor of the slot", 1.5),
        ph(59.1, "BACK", "photo laid flat on the panel", 0.8),
        face="rear",
        parent="body",
    )
for n, (x, z) in enumerate(SCR):
    P.place(
        "panel_screw",
        f"panel_screw_{n + 1}",
        ph(x, "BACK+UA_B", "two photos laid flat on the panel", 0.6),
        8.0,
        ph(z, "BACK+UA_B", "two photos laid flat on the panel", 0.5),
        face="rear",
        parent="rear_panel",
    )
P.place(
    "panel_screw",
    "panel_screw_holder",
    ph(166.9, "BACK+UA_B", None, 0.4),
    6.8,
    ph(37.8, "BACK+UA_B", None, 0.4),
    face="rear",
    parent="cord_holder",
)
for n, x in enumerate((48.0, 277.8)):
    P.place(
        "panel_screw",
        f"corner_screw_{n + 1}",
        re_(x),
        est(8.0, "at the bottom of the upright slot", 2.0),
        ph(58.5, "BACK+UA_B", None, 0.8),
        face="rear",
        parent="body",
    )
P.place("cord_holder", "cord_holder", re_(167.0), 8.0, re_(34.25), face="rear", parent="rear_panel")
P.place("bottom_plate", "bottom_plate", BX, BY, 5.0 + 11.5, parent="body")
P.place("front_lip", "front_lip", 163.0, 352.2, 1.6, parent="body")
for n, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{n + 1}", x, y, 0.0, parent="bottom_plate")
for n, (x, y) in enumerate(((70.6, 319.6), (255.7, 318.7), (71.2, 215.0), (255.0, 227.0), (257.8, 101.5))):
    P.place(
        "bottom_screw",
        f"bottom_screw_{n + 1}",
        fr(x, "x from the front elevation, y from photos", 0.8) if n < 4 else u_(x),
        u_(y),
        16.5,
        face="bottom",
        parent="bottom_plate",
    )
for n, x, y in (
    ("label_laser", 132.9, 315.2),
    ("label_warning", 203.4, 311.0),
    ("label_rating", 193.5, 43.3),
    ("label_serial", 181.5, 18.9),
    ("label_year", 147.5, 56.9),
):
    P.place(n, n, u_(x, "unit A"), u_(y, "unit A", 2.0), 5.0, face="bottom", rot=180, parent="bottom_plate")
P.place("front_light", "front_light", fr(163.0), 362.7, fr(56.6), face="front", parent="body")
P.place("slot_inside", "slot_inside", fr(163.0), 352.0, fr(29.0), face="front", parent="body")
P.place("time_panel", "time_panel", T["F3012"].x, T["F3012"].y, 88.5, parent="body")
P.place("slit_floor", "slit_floor", dm(304.0), dm(251.0), 87.5, parent="body")
for n, i in (("track_search", 3080), ("fast_search", 3037), ("pitch_bend", 3100)):
    P.place("key_well", f"well_{n}", T[f"F{i}"].x, T[f"F{i}"].y, 88.0, parent="body")

# ---- places: controls -------------------------------------------------------------------------------------------------------
Q = lambda part, id, n, sec, name, label=None, **k: P.put(
    part, id, T[f"F{n}"], sec, name, **({"label": label} if label else {}), **k
)
Q("usb_cap", "usb.cap", 3139, "usb", "USB cap", manual_ref="USB port", inside=False)
P.place(
    "usb_a",
    "usb_socket",
    ph(32.5, "USBS", "share of the opening", 1.0),
    ph(20.7, "USBS", "share of the opening; nearer to the front edge", 2.0),
    87.6,
    parent="body",
    shown=True,
)
Q("key_usb_eject", "usb.eject", 3003, "usb", "USB eject", "-USB")
P.put("led", "usb.led", (T["F3000"].x, T["F3000"].y), "usb", "USB DRIVE light")
Q("key_minus", "loop.minus", 3035, "loop", "AUTO LOOP shorter", cap_text="-")
Q("key_auto_loop", "loop.auto", 3042, "loop", "AUTO LOOP", "AUTO LOOP")
Q("key_plus", "loop.plus", 3044, "loop", "AUTO LOOP longer", cap_text="+")
Q("key_cue", "loop.a", 3065, "loop", "Loop in (A)", "A", sublabel="A TRIM")
Q("key_cue", "loop.b", 3057, "loop", "Loop out (B)", "B", sublabel="B TRIM")
Q("key_big_dark", "loop.exit", 3049, "loop", "EXIT/RELOOP", "EXIT/ RELOOP")
for n, i in ((1, 3061), (2, 3053), (3, 3073), (4, 3069)):
    Q("key_cue", f"hotcue.{n}", i, "hot_cue", f"Hot cue {n}", str(n), group_label="HOT CUE")
Q("key_big_dark", "hotcue.clr", 3045, "hot_cue", "Clear", "CLR")
Q("key_round_8", "hotcue.midi_bank", 3075, "hot_cue", "MIDI bank 2", "MIDI BANK 2")
P.put("led", "hotcue.midi_led", (dm(84.0), dm(93.5)), "hot_cue", "MIDI BANK 2 light")
Q("key_well_left", "search.track_back", 3082, "search", "Previous track", group_label="TRACK SEARCH")
Q("key_well_right", "search.track_next", 3084, "search", "Next track")
Q("key_well_left", "search.fast_back", 3076, "search", "Fast search back", group_label="FAST SEARCH")
Q("key_well_right", "search.fast_next", 3078, "search", "Fast search forward")
Q("key_reverse", "transport.reverse", 3087, "transport", "Reverse", "REVERSE")
Q("key_transport", "transport.cue", 3092, "transport", "Cue", "CUE")
Q("key_transport", "transport.play", 3088, "transport", "Play / pause", cap_icon="play_pause", light="#c6d92a")
Q("key_round_11", "transport.bpm_sync", 2996, "transport", "BPM sync", "BPM SYNC", sublabel="SYNC/-MASTER", light="#4a6dff")
Q("key_hotlist", "browse.hot_list", 3127, "browse", "Hot list", "HOT LIST", sublabel="ADD/-REMOVE")
Q("key_eject", "browse.disc_eject", 3125, "browse", "Disc eject", "DISC EJECT")
Q("key_back", "browse.back", 3120, "browse", "Back", "BACK")
Q("key_forward", "browse.forward", 3123, "browse", "Forward")
P.place("sel_ring", "sel_ring", T["F452"].x, T["F452"].y, 90.0, parent="body")
P.put("knob_sel", "browse.sel", (T["F431"].x, T["F431"].y), "browse", "Select knob", label="SEL.", light="#3a6dff")
for i, n, lab, sub in (
    (3115, "time", "TIME", "HOT LIST"),
    (3112, "display", "DISPLAY", "CRATE"),
    (3109, "single_cont", "SINGLE/ CONT.", "PLAYLIST"),
    (470, "memo_util", "MEMO -UTIL.", "FOLDER"),
):
    Q("key_round_8", f"mode.{n}", i, "mode", lab.replace("/ ", "/"), lab, sublabel=sub)
Q("key_shift", "mode.shift", 3118, "mode", "Shift", "SHIFT")
Q("key_round_8", "mode.lock", 468, "mode", "Lock", "LOCK")
P.put("led", "mode.lock_led", (dm(285.0), dm(93.5)), "mode", "LOCK light")
Q("key_round_11", "mode.dump", 466, "mode", "Dump", "DUMP")
P.put("knob_time", "platter.start_time", (T["F460"].x, T["F460"].y), "platter", "Start time", label="START TIME")
P.put("knob_time", "platter.stop_time", (T["F462"].x, T["F462"].y), "platter", "Stop time", label="STOP TIME")
Q("key_reverse", "platter.vinyl", 3107, "platter", "Vinyl mode", "VINYL", sublabel="TORQUE ADJ.")
P.put(
    "pitch_cap",
    "pitch.fader",
    (dm(304.0), dm(251.0)),
    "pitch",
    "Pitch fader",
    slot=dict(x=304.0, y0=196.0, y1=306.0, w=3.2),
    travel_mm=100.0,
    range="+-4/6/10/16/100 %",
    scale=dict(x0=295.0, x1=312.8, y0=201.0, y1=301.0, ticks=41, major_every=5),
)
Q("key_round_8", "pitch.range", 3099, "pitch", "Pitch range", "PITCH RANGE")
P.put("led", "pitch.range_led", (dm(280.0), dm(289.0)), "pitch", "PITCH RANGE light")
Q("key_round_8", "pitch.key_adjust", 2988, "pitch", "Key adjust", "KEY ADJUST")
P.put("led", "pitch.key_led", (dm(280.0), dm(311.0)), "pitch", "KEY ADJUST light")
Q("key_tap", "pitch.tap", 3097, "pitch", "Tap", "TAP", sublabel="LOCK -AUTO")
Q("key_well_left", "pitch.bend_minus", 3102, "pitch", "Pitch bend minus", cap_text="-", group_label="PITCH BEND")
Q("key_well_right", "pitch.bend_plus", 3104, "pitch", "Pitch bend plus", cap_text="+")
for x, i, n, c in (
    (125.5, 3138, "CD", "#d6ef5a"),
    (150.5, 3135, "USB", "#ff4a4a"),
    (175.5, 3132, "LINK", "#ff8a2a"),
    (200.5, 3129, "MIDI", "#4a7dff"),
):
    P.put(
        "key_hood", f"source.{n.lower()}", (T[f"F{i}"].x, T[f"F{i}"].y), "source", f"Source {n}", label=n, on="hoodtop", light=c
    )
P.control_of(
    ["platter", "slipmat", "disc", "clamp", "spindle"],
    "platter.platter",
    (CX, CY),
    "platter",
    "Motor platter with vinyl disc",
    "platter",
    dia=245.0,
    h=15.8,
    top_h=15.6,
    src="DIM",
    motor=True,
)
P.control_of(
    ["glass"],
    "display.main",
    (dm(163.0), dm(67.5)),
    "display",
    "Display",
    "display",
    w=115.8,
    d=63.7,
    h=0.73,
    src="DIM",
    tilt_deg=15.0,
    content="red dot-matrix text",
)
r_ = lambda part, id, x, z, name, **k: P.put(part, id, (re_(x), re_(z)), "rear", name, face="rear", face_y=8.0, **k)
r_("power_switch", "rear.power", 229.0, 36.2, "Power switch", label="POWER ON / OFF")
r_("ac_inlet", "rear.ac_in", 199.0, 29.8, "AC inlet", label="AC IN")
r_("rj45", "rear.link", 144.0, 62.45, "Network link", label="LINK")
r_("usb_b", "rear.usb_b", 115.0, 61.4, "USB B", label="USB B")
r_("jack_35", "rear.fader", 128.5, 30.2, "Fader start", label="FADER")
r_("rca_orange", "rear.digital_out", 111.0, 30.2, "Digital out", label="DIGITAL OUT")
r_("rca_white", "rear.line_l", 63.0, 44.2, "Line out left", label="L")
r_("rca_red", "rear.line_r", 63.0, 30.2, "Line out right", label="R")

# ---- print ------------------------------------------------------------------------------------------------------------------
WHT, BLK = "#e8e9ea", "#151517"


def word(t, x0, y0, x1, y1, **k):
    P.text(t, T.box(x0, y0, x1, y1), **{"color": WHT, **k})


def bar(x0, y0, x1, y1, **k):
    P.print("printed_line", [x0, y0, x1, y1], "DIM", **{"color": WHT, **k})


def sign(t, x0, y0, x1, y1, bars, **k):
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "DIM",
        icon={"-": "minus", "+": "plus"}[t],
        text=t,
        outlines=[[[a, b], [c, b], [c, d], [a, d]] for a, b, c, d in bars],
        **{"color": WHT, **k},
    )


def shape_(n, icon, **k):
    ns = n if isinstance(n, (list, tuple)) else [n]
    L = [pts_of(i) for i in ns]
    xs, ys = [a for q in L for a, _ in q], [b for q in L for _, b in q]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], "DIM", icon=icon, outlines=L, **{"color": WHT, **k})


KL, KB = dict(level=1.5, color=WHT), dict(level=1.5, color=BLK)
word("USB", 55, 17.6, 62.6, 20.5)
word("DRIVE", 53.5, 20.7, 64.2, 23.5)
shape_(3761, "thin line")
word("-USB", 70.4, 17.6, 79.2, 20.5)
P.print(
    "printed_icon",
    [80.4, 17.1, 83.7, 20.5],
    "DIM",
    icon="eject",
    outlines=[[[82.0, 17.1], [83.7, 19.3], [80.4, 19.3]], [[80.4, 19.85], [83.7, 19.85], [83.7, 20.5], [80.4, 20.5]]],
    color=WHT,
)
sign("-", 23.4, 39.65, 26.6, 40.4, [(23.4, 39.65, 26.6, 40.4)], **KL)
sign("+", 73.5, 38.5, 76.5, 41.5, [(73.5, 39.65, 76.5, 40.35), (74.65, 38.5, 75.35, 41.5)], **KL)
word("AUTO", 43.8, 36.8, 57.0, 39.9, **KB)
word("LOOP", 43.8, 40.1, 57.0, 43.2, **KB)
bar(35.75, 39.4, 39.2, 39.85)
bar(60.8, 39.4, 64.2, 39.85)
word("A", 22.4, 55.2, 27.4, 57.9, **KB)
word("B", 47.7, 56.1, 52.1, 58.9, **KB)
P.print(
    "printed_path",
    [19.5, 54.3, 30.2, 59.8],
    "DIM",
    points=[[22.2, 54.6], [20.6, 55.0], [19.7, 57.0], [20.6, 59.1], [22.2, 59.5], [30.1, 59.5], [28.0, 58.6]],
    line_mm=0.35,
    level=1.5,
    color=BLK,
)
P.print(
    "printed_path",
    [45.0, 54.3, 55.6, 59.8],
    "DIM",
    points=[[47.4, 55.5], [45.2, 54.5], [53.2, 54.5], [54.9, 55.2], [55.6, 57.0], [54.9, 58.9], [53.2, 59.5]],
    line_mm=0.35,
    level=1.5,
    color=BLK,
)
word("EXIT/", 68.7, 53.3, 80.5, 56.8, **KL)
word("RELOOP", 68.7, 57.2, 81.6, 60.7, **KL)


def tag_box(t, n, x0, y0, x1, y1):
    r = T[f"F{n}"].rect
    P.print("printed_line", [float(v) for v in r], "DIM", color="#d9dadb", corner_r=0.6, note="white box")
    word(t, x0, y0, x1, y1, color=BLK)


tag_box("A TRIM", 3247, 18, 66.4, 32, 69.2)
tag_box("B TRIM", 3255, 43, 66.4, 57, 69.2)
tag_box("HOT LIST", 3447, 240.3, 87.0, 256.2, 89.8)
tag_box("CRATE", 3448, 259.6, 87.0, 274, 89.8)
tag_box("PLAYLIST", 3733, 277.8, 87.0, 292.8, 89.8)
tag_box("FOLDER", 3449, 295.6, 87.0, 312, 89.8)
tag_box("TORQUE ADJ.", 3684, 295.4, 180.2, 312.6, 183.2)
for t, b in (
    ("1", (22.8, 77.9, 25.6, 82.3)),
    ("2", (46.6, 77.9, 53.6, 82.3)),
    ("3", (21.7, 96.9, 28.6, 101.4)),
    ("4", (46.5, 96.9, 53.7, 101.4)),
):
    word(t, *b, **KB)
word("CLR", 69, 78.3, 81, 81.7, **KL)
word("HOT CUE", 26, 87.8, 49.1, 91.2)
word("MIDI BANK 2", 64.7, 105.5, 85.3, 108.2)
shape_(3335, "bracket round the hot cues, left")
shape_(3334, "bracket round the hot cues, right")
word("TRACK SEARCH", 17, 135, 44.2, 138)
word("FAST SEARCH", 18.2, 160, 43, 162.8)
word("REVERSE", 16.4, 175.5, 31.6, 178.6, **KB)
tri = lambda x, y, s: [[x, y - 1.25], [x + s * 2.9, y], [x, y + 1.25]]
P.print(
    "printed_icon",
    [18.3, 123.6, 24.4, 126.6],
    "DIM",
    icon="previous track",
    outlines=[[[18.3, 123.6], [18.7, 123.6], [18.7, 126.6], [18.3, 126.6]], tri(21.5, 125.1, -1), tri(24.4, 125.1, -1)],
    **KL,
)
P.print(
    "printed_icon",
    [36.4, 123.6, 42.4, 126.6],
    "DIM",
    icon="next track",
    outlines=[tri(36.4, 125.0, 1), tri(39.3, 125.0, 1), [[42.0, 123.6], [42.4, 123.6], [42.4, 126.6], [42.0, 126.6]]],
    **KL,
)
P.print(
    "printed_icon",
    [18.6, 148.8, 24.4, 151.2],
    "DIM",
    icon="fast back",
    outlines=[tri(21.5, 150.0, -1), tri(24.4, 150.0, -1)],
    **KL,
)
P.print(
    "printed_icon",
    [36.4, 148.8, 42.2, 151.2],
    "DIM",
    icon="fast forward",
    outlines=[tri(36.4, 149.9, 1), tri(39.3, 149.9, 1)],
    **KL,
)
word("AAC", 19, 225, 29.8, 229.3)
word("AIFF", 19, 230.9, 29.8, 235.3)
word("MP3", 19.2, 236.3, 29.8, 241)
word("WAV", 19, 242, 29.8, 246.3)
P.brand([18.9, 254.1, 29.9, 262.8], "DIM", "Compact Disc Digital Audio Text sign")
word("CUE", 22.5, 293.8, 39.6, 298.2, level=1.8, color="#d8303a", lit=True)
P.print(
    "printed_icon",
    [25.1, 329.4, 37.0, 334.4],
    "DIM",
    icon="play pause",
    text="play / pause",
    outlines=[
        [[25.1, 329.4], [31.7, 331.9], [25.1, 334.4]],
        [[32.0, 329.4], [33.8, 329.4], [33.8, 334.4], [32.0, 334.4]],
        [[35.1, 329.4], [37.0, 329.4], [37.0, 334.4], [35.1, 334.4]],
    ],
    level=1.8,
    color="#b9c82e",
)
word("BPM SYNC", 67.2, 347.1, 84.8, 349.8)
word("\u2022SYNC/-MASTER", 60.8, 350.0, 89.8, 352.8)
word("HOT LIST", 241.6, 14.1, 257.3, 16.9)
word("\u2022ADD/-REMOVE", 235.2, 17.1, 262, 20)
word("DISC EJECT", 293.3, 14.1, 313.8, 16.9)
word("SEL.", 271.4, 27.5, 280.4, 30.5)
word("BACK", 243, 36.7, 253, 39.5)
word("\u2022CLR/-ALL CLR", 262.9, 61.5, 289.2, 64.4)
P.print(
    "printed_icon",
    [301.8, 24.3, 305.2, 27.7],
    "DIM",
    icon="eject",
    outlines=[[[303.5, 24.3], [305.2, 26.4], [301.8, 26.4]], [[301.8, 27.0], [305.2, 27.0], [305.2, 27.7], [301.8, 27.7]]],
    **KB,
)
P.print(
    "printed_icon",
    [245.0, 45.8, 251.0, 48.4],
    "DIM",
    icon="arrow left",
    outlines=[[[245.0, 47.0], [248.9, 45.8], [248.9, 48.4]], [[248.6, 46.75], [251.0, 46.75], [251.0, 47.3], [248.6, 47.3]]],
    **KL,
)
P.print(
    "printed_icon",
    [300.8, 45.8, 306.9, 48.4],
    "DIM",
    icon="arrow right",
    outlines=[[[306.9, 47.0], [303.1, 45.8], [303.1, 48.4]], [[300.8, 46.75], [303.4, 46.75], [303.4, 47.3], [300.8, 47.3]]],
    **KL,
)
shape_(3700, "ring with an arrow at both ends round SEL.")
shape_(3762, "line from BACK to CLR")
shape_(3763, "line from forward to CLR")
word("TIME", 243.3, 71.3, 253.4, 74.1)
word("DISPLAY", 258, 71.3, 275.5, 74.1)
word("SINGLE/", 277.3, 68.3, 293.2, 71.1)
word("CONT.", 280, 71.3, 291.3, 74.1)
word("\u2022MEMO", 297.1, 68.3, 310.4, 71.1)
word("-UTIL.", 298.2, 71.3, 309.5, 74.1)
word("SHIFT", 244.2, 97.2, 257.9, 100.6, **KB)
shape_(3446, "thin line")
word("LOCK", 271.2, 105.7, 280.8, 108.5)
word("DUMP", 271.1, 131.7, 281, 134.5)
for y, t in ((0.0, "START TIME"), (24.5, "STOP TIME")):
    word("FAST", 295.9, 118.8 + y, 302.9, 121.4 + y, level=0.05)
    word("SLOW", 305.5, 118.8 + y, 312.4, 121.4 + y, level=0.05)
    word(t, 295.6, 122.1 + y, 312.6, 125.0 + y, level=0.05)
    P.print(
        "printed_dots",
        [296.5, 102.8 + y, 312.5, 118.7 + y],
        "DIM",
        points=[
            [a, round(b + y, 2)]
            for a, b in (
                (297.0, 107.2),
                (299.95, 104.25),
                (303.97, 103.2),
                (308.0, 104.25),
                (310.95, 107.25),
                (312.05, 111.22),
                (310.95, 115.25),
                (308.0, 118.2),
            )
        ],
        dot_mm=0.8,
        level=0.05,
        color=WHT,
    )
    P.print(
        "printed_icon",
        [295.5, 110.6 + y, 296.6, 111.8 + y],
        "DIM",
        icon="small triangle",
        outlines=[[[295.5, 110.6 + y], [296.6, 111.2 + y], [295.5, 111.8 + y]]],
        level=0.05,
        color=WHT,
    )
    P.print(
        "printed_arc",
        [295.7, 113.3 + y, 300.1, 118.6 + y],
        "DIM",
        centre=[304.0, 111.25 + y],
        r_outer=8.3,
        arcs=[dict(a0=210, a1=254, w0=0.7, w1=0.35)],
        level=0.05,
        color=WHT,
    )
word("VINYL", 297.4, 171.3, 310.6, 174.5, **KB)
bar(297.0, 197.05, 299.65, 197.75)
bar(297.0, 303.65, 299.65, 304.35)
bar(297.95, 302.7, 298.7, 305.3)
for k in range(41):
    y = round(201.0 + 2.5 * k - 0.13, 2)
    w_ = 0.42 if k % 5 == 0 else 0.32
    bar(295.0, round(y - w_ / 2, 2), 302.0, round(y + w_ / 2, 2))
    bar(305.9, round(y - w_ / 2, 2), 312.85, round(y + w_ / 2, 2))
word("0", 291.3, 249.6, 294.2, 252.3)
word("OFF", 276.6, 284.0, 283.4, 286.7)
shape_(3511, "line from the light to the middle of the scale")
for t, y0 in (("\u00b16", 291.95), ("\u00b110", 294.55), ("\u00b116", 297.15), ("\u00b1100", 299.85)):
    word(t, 278.7, y0, 286.2, y0 + 2.6)
word("PITCH", 267, 303, 277.2, 305.8)
word("RANGE", 266, 306, 278, 308.8)
word("KEY ADJUST", 261.4, 325.1, 282.6, 327.8)
word("TAP", 246, 336.3, 256.3, 339.9, **KL)
word("\u2022LOCK", 245.3, 349, 256.3, 351.5)
word("-AUTO", 245.6, 351.6, 256.6, 354.2)
word("PITCH BEND", 287.6, 348.1, 308.4, 351)
sign("-", 286.8, 337.35, 290.95, 338.65, [(286.8, 337.35, 290.95, 338.65)], **KL)
sign("+", 304.9, 336.0, 309.05, 340.0, [(304.9, 337.5, 309.05, 338.5), (306.45, 336.0, 307.5, 340.0)], **KL)
shape_(3644, "line round the corner to POWER")
word("POWER", 267, 6.9, 277.4, 9.7)
for t, x0, x1 in (("ON", 280.7, 284.4), ("OFF", 287.7, 292.9)):
    P.text(t, [x0, 6.9, x1, 9.7], "FLAT+MON3", color=WHT)
P.print(
    "printed_icon",
    [278.1, 7.4, 286.8, 9.5],
    "FLAT+MON3",
    icon="pressed key and raised key",
    outlines=[[[278.1, 8.6], [279.7, 8.6], [279.7, 9.5], [278.1, 9.5]], [[285.2, 7.4], [286.8, 7.4], [286.8, 9.3], [285.2, 9.3]]],
    color=WHT,
)
for t, b in (
    ("CD", (121.9, 18.2, 129.1, 20.8)),
    ("USB", (145.4, 18.2, 155.6, 20.8)),
    ("LINK", (169.7, 18.2, 181.3, 20.8)),
    ("MIDI", (195.5, 18.2, 205.5, 20.8)),
):
    word(t, *b, on="hoodtop", h_print=1.5, level=33.5, color=BLK)
word("S", 130.4, 38.6, 141, 44.9, on="screen")
word("C", 141.3, 38.6, 151.8, 44.9, on="screen", color="#c8202c")
word("3900", 152.9, 38.6, 197.4, 44.9, on="screen")
LOWER = {
    "FADER": 0.9,
    "DIGITAL": 0.9,
    "LINE": 0.6,
    "AC IN": 1.0,
    "ON / OFF": 1.0,
    "POWER": 1.4,
}  # printed lower on the real unit than drawn: read on two photos laid flat
RW = lambda t, x0, z0, x1, z1, **k: P.text(
    t,
    [
        x0,
        round(z0 - (LOWER.get(t) or (0.7 if t == "OUT" else 0)), 2),
        x1,
        round(z1 - (LOWER.get(t) or (0.7 if t == "OUT" else 0)), 2),
    ],
    "BACK+UB_B" if t in LOWER or t == "OUT" else "REAR",
    face="rear",
    **{"color": WHT, **k},
)
for t, b in (
    ("LINK", (139.8, 51.9, 147.7, 54.6)),
    ("USB B", (109.6, 51.9, 120.2, 54.6)),
    ("(PC/MIDI)", (109.4, 48.4, 120.2, 51.5)),
    ("FADER", (122.8, 21.6, 134.2, 24.1)),
    ("DIGITAL", (104.3, 21.6, 117.6, 24.1)),
    ("OUT", (107.0, 18.4, 114.4, 20.9)),
    ("LINE", (59.0, 21.6, 66.8, 24.1)),
    ("OUT", (59.0, 18.4, 66.6, 20.9)),
    ("L", (54.0, 42.3, 55.9, 44.9)),
    ("R", (53.9, 28.4, 56.0, 30.9)),
    ("AC IN", (194.5, 20.4, 203.5, 22.9)),
    ("POWER", (222.6, 23.7, 235.4, 26.2)),
    ("ON / OFF", (221.4, 20.4, 236.5, 22.9)),
    ("MADE IN CHINA", (80.6, 8.8, 107.0, 11.4)),
    ("RISK OF ELECTRIC SHOCK", (211.5, 10.6, 233.8, 12.4)),
    ("DO NOT OPEN", (216.0, 8.4, 228.2, 10.2)),
):
    RW(t, *b)
P.print("printed_line", [210.8, 13.3, 233.9, 18.9], "REAR", face="rear", color=WHT)
RW("CAUTION", 213.2, 14.3, 231.6, 18.1, color="#161617")
P.print("printed_frame", [210.8, 8.1, 233.9, 18.9], "REAR", face="rear", color=WHT, line_mm=0.3, corner_r=0.1)
P.print(
    "printed_icon",
    [234.4, 8.1, 245.3, 17.7],
    "REAR",
    face="rear",
    icon="white triangle with a black lightning arrow",
    outline=[[234.4, 8.1], [245.3, 8.1], [239.85, 17.7]],
    color=WHT,
)
P.print(
    "printed_icon",
    [199.1, 8.1, 210.1, 17.7],
    "REAR",
    face="rear",
    icon="white triangle with a black exclamation mark",
    outline=[[199.1, 8.1], [210.1, 8.1], [204.6, 17.7]],
    color=WHT,
)
P.print(
    "printed_icon",
    [260.8, 43.2, 265.2, 49.4],
    "REAR",
    face="rear",
    icon="padlock",
    outlines=[
        [[260.8, 43.2], [265.2, 43.2], [265.2, 47.4], [260.8, 47.4]],
        [
            [261.6, 47.4],
            [262.2, 47.4],
            [262.3, 48.4],
            [263.0, 48.9],
            [263.7, 48.4],
            [263.8, 47.4],
            [264.4, 47.4],
            [264.2, 48.8],
            [263.0, 49.5],
            [261.8, 48.8],
        ],
    ],
    color=WHT,
)
P.brand([113.0, 100.7, 211.7, 108.6], "REAR", "maker name on the rear wall of the hood", face="rear")
P.brand([121.7, 81.1, 204.7, 87.1], "FRONT", "maker name on the front facet", face="front")
P.brand([88.2, 45.4, 275.5, 59.0], "SIDE", "large maker name on the end plate", face="right")
P.brand([88.2, 45.4, 275.5, 59.0], "UA_L", "large maker name on the end plate", face="left")

# ---- spares -----------------------------------------------------------------------------------------------------------------
SHOP = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-sc3900-spare-parts-dnsc-3900/"
PIC = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for part, no, pic, shows in (
    ("clamp_screw", "501350004002S", "380647/116680/501350004002S__98011.1673898549.png", "clamp screw"),
    (
        "key_transport",
        "963411101710P",
        "381104/112269/play-cue-button-denon-dn-sc3900-etc-3__30071.1544686790.jpg",
        "CUE and PLAY/PAUSE in one moulding",
    ),
    ("disc", "356510001005P", "380533/117020/356510001005P__80931.1685022317.jpg", "the disc from above"),
    ("clamp", "42451001320AP", "380613/112126/disc-clamper-dnsc3900-8__20680.1544686707.jpg", "the clamp from above"),
    (
        "usb_cap",
        "963413100340P",
        "381106/112270/usb-cap-for-media-player-controller-3__40034.1544686791.jpg",
        "the cap from above",
    ),
    ("fix_plate", "44641005800AP", "380624/115387/44641005800AP__25297.1572973252.jpg", "the plate"),
    ("motor", "FG3900", "381508/116438/FG3900__58866.1661270459.png", "the motor"),
    ("rca_white", "963643101420S", "381147/112273/rca-2pin-7__75432.1544686794.jpg", "LINE OUT pair"),
    ("platter", "963469100140P", "381121/112272/turn-table-sub-assy-2__38614.1544686792.jpg", "platter from above"),
    (
        "slot_inside",
        "963302100110S",
        "381095/112266/mechanism-for-media-player-controller-2__23935.1544686789.jpg",
        "the CD drive behind the slot",
    ),
    (
        "key_round_8",
        "963662100110S",
        "381150/112274/switch-for-media-player-controller-10__66144.1544686795.jpg",
        "the switch under the keys",
    ),
):
    P.spare(part, no, PIC + pic, SHOP, shows)

# ---- proof and words --------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="layout laid over the maker picture from above")
for k, s_, n in (
    ("hero", "HERO", "photo HERO"),
    ("open", "OPEN", "photo OPEN"),
    ("mon3", "MON3", "photo MON3"),
    ("last", "LAST", "photo LAST"),
    ("maker", "MANG", "maker angle"),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s_, f"work/cam-{k}.json", name=n)
P.gaps = [
    "No service manual or exploded view was found (one shop sells a copy; not bought). Inside, boards and power supply are not measured; only the motor and the CD drive are seen as spares.",
    "Looked for pictures on the shops, magazines and used gear sites of fetch.py search: 11 of them refused or had none (juno, djmag, bhphotovideo, zzounds, guitarcenter, equipboard, musiciansfriend, musicmatter, thomann).",
    "The colour of the light bar on the front when lit is not seen on any picture.",
    "Depth of the key openings and of the groove round the START/STOP panel is read by eye on photos.",
    "Underside of the platter is not seen: its lower rim and magnet are estimates.",
    "The case is given as a shell with one hollow space inside; wall thickness is an estimate. The floor of the well (84.0) is read on two photos; the finger holes of the platter are placed for the platter in the position of the drawing.",
    "The upper face is one moulding with the case; the packet splits it into case and cover so that the openings can be cut.",
    "Published height 123.8 against 123.5 in the drawing once the body is set to its published 16.0 and 90.0: the drawing stands .3 higher because the soft pads of the feet are drawn free.",
    "The published height leaves out the spindle, whose tip is at about 125.7.",
    "The platter, disc, clamp and spindle sit 1.2 mm lower on the real unit than in the manual drawings: the strobe dots and the white words of the top face give -1.22 in photo MON3 and -1.22 in photo HERO, and the spindle tip gives the same in photo OPEN. All parts of that group are placed 1.2 lower than drawn; shapes and sizes are as drawn.",
    "Some words on the rear panel (POWER, ON / OFF, AC IN, FADER, DIGITAL OUT, LINE OUT) are printed .6 to 1.4 lower on the real unit than in the manual; two photos agree and the packet follows the photos.",
    "Solved pictures: HERO and MON3 rest on the strobe dots, OPEN on few marks and is less exact at the rear edge (about 1 mm there); only the well was read from it.",
    "Right end: laid flat from photo UA_R on the ends of the two dark grooves; the maker-name zone, plate and five screws of the packet lie on the photo. The screw places were read from that same photo, so for the screws this is no second source. The bumpers were compared by eye only.",
    "The front facet and the slope above it look light gunmetal in HERO; that is a reflection, their own colour is black (see front_facet).",
    "In the photos the platter is turned by any angle; the first dot in the profile follows the drawing.",
]
P.brief = dict(
    summary="A black desktop player with a motor platter that carries a 9 inch vinyl disc, a raised wedge-shaped display hood behind it, about forty keys, a pitch fader, a CD slot in the front and four silver feet.",
    start_from="packets/rane-twelve (motor platter, well, spindle, disc) and packets/pioneer-dj-ddj-sb3 (keys).",
    new_shapes=[
        "Corner bumpers: sunk field with two raised pads round every corner.",
        "Hollow front facet cut by a wide cylinder.",
        "Display hood with a hollow front wall that follows the platter.",
        "Chrome disc clamp with pressed whirl lines.",
        "Oval openings with two keys face to face.",
    ],
)
P.play = [
    "PLAY/PAUSE starts and stops; CUE returns to the cue point.",
    "The platter turns at 33 1/3 while playing in VINYL mode; the disc can be held and scratched.",
    "SEL. turns and presses to choose files.",
    "Pitch fader: 100 mm way, middle is 0 %.",
    "START TIME and STOP TIME set how fast the platter spins up and down.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
