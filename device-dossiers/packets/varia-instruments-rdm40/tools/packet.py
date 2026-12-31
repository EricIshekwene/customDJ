"""Varia Instruments RDM40 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/varia-instruments-rdm40/ (or RAW=...). MEASURE_KIT names the kit folder.

Frame of the packet: x from the outer face of the left cheek, y from the rear edge toward the player (plan), z from the desk.
Frame of the readings: the lower control panel itself, x to the right, v up the panel from the row of the channel knobs, unit = 1/85 of the
distance of two channel knobs. All pictures were solved together in that frame; K turns it into mm."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "varia-instruments-rdm40"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ================================================================================================================ 1. SOURCES
P.source(
    "SHEET",
    "manual/RDM40_ProductSheet_Rev_A.pdf",
    page=1,
    title="Maker's product sheet RDM40 Rev A, 27 March 2023: size, weight, sockets, housing",
    tag="pub",
)
P.source(
    "JPSHEET",
    "manual/varia_instruments_rdm40.pdf",
    page=3,
    title="Leaflet of the Japanese distributor: size 345 x 360 x 190 mm, 5.5 kg, 35 W, materials",
)
for key, n, title, tol in (
    ("B01", "01", "Review photo, three-quarter view from the front, off", 0.3),
    ("B02", "02", "Review photo, straight front view, off", 0.3),
    ("B05", "05", "Review photo, three-quarter view from the front right", 0.3),
    ("B06", "06", "Review photo, straight top view, off", 0.2),
    ("B07", "07", "Review photo, straight rear view", 0.3),
    ("B08", "08", "Review photo, left end", 0.4),
    ("B09", "09", "Review photo, right end", 0.3),
    ("B11", "11", "Review photo, lower panel from above, switched on", 0.2),
    ("B12", "12", "Review photo, upper half from above, switched on", 0.3),
    ("B13", "13", "Review photo, rear sockets, right half", 0.3),
    ("B14", "14", "Review photo, rear sockets, left half", 0.3),
    ("B15", "15", "Review photo, type plate", 0.3),
    ("B16", "16", "Review photo, both VU meters lit", 0.3),
    ("B17", "17", "Review photo, upper panel lit", 0.4),
    ("B18", "18", "Review photo, channel knob taken off its shaft", 0.3),
    ("B19", "19", "Review photo, three-quarter view from the front left, switched on", 0.3),
    ("B21", "21", "Review photo, finger on an input toggle", 0.4),
    ("B22", "22", "Review photo, finger on a PFL key", 0.4),
    ("B24", "24", "Review photo, upper panel left, close", 0.2),
    ("B25", "25", "Review photo, upper panel right, close", 0.2),
    ("B26", "26", "Review photo, three-quarter view from the front right with headphones", 0.3),
    ("B27", "27", "Review photo, headphone socket with a plug", 0.4),
    ("B28", "28", "Review photo, PHONES knob, right cheek and its screw", 0.3),
    ("B29", "29", "Review photo, printed name, lit PFL key, left cheek", 0.3),
    ("B30", "30", "Review photo, low close view of the knobs", 0.3),
    ("B31", "31", "Review photo, low close view of the knobs", 0.3),
    ("B32", "32", "Review photo, low close view of the knobs", 0.3),
    ("B33", "33", "Review photo, low close view of the knobs", 0.3),
):
    P.source(
        key,
        f"photo/bonedo_{n}_Varia-Instruments_RDM40.jpg",
        title=title + ", 8000 px (bonedo, 2021, revision A)",
        tag="photo",
        tol=tol,
    )
for key, n, title, tol in (
    ("MF", "Front", "Maker picture, straight front view, switched on", 0.3),
    ("MI", "IsometricFront", "Maker picture, three-quarter view from the front left", 0.3),
    ("MS", "Side", "Maker picture, left end", 0.3),
    ("MR", "Rear", "Maker picture, straight rear view", 0.3),
    ("MIR", "IsometricRear", "Maker picture, three-quarter view from the rear", 0.3),
):
    P.source(
        key,
        f"photo/varia-instruments_RDM40_HiRes_{n}.jpg",
        title=title + ", 5000 px (unit 0001, revision A)",
        tag="photo",
        tol=tol,
    )
for n, title in (
    ("01", "three-quarter view from the front left"),
    ("05", "three-quarter view from the front right"),
    ("02", "straight front view"),
    ("06", "straight top view"),
    ("19", "front left, switched on"),
    ("26", "front right, with headphones"),
    ("HF", "maker, front"),
    ("IF", "maker, front left"),
    ("08", "left end"),
    ("09", "right end"),
    ("HS", "maker, left end"),
):
    P.source(
        "U" + n,
        f"photo/undistorted_{n}.jpg",
        title=f"Own copy of the picture ({title}), 2400 px, bend of the lens taken out: the camera of this packet fits this copy",
        tag="photo",
        tol=0.3,
    )
P.source("SC2", "photo/varia-instruments_RDM40_scene_2_full.jpg", title="Maker picture, the mixer in use")
P.source("SC3", "photo/varia-instruments_RDM40_scene_3_full.jpg", title="Maker picture, the mixer in use")
P.source(
    "S_XLR",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=20,
    title="Neutrik guide: XLR chassis sockets of the B series, round metal collar, screws 19.8 x 19.8 mm",
    kind="part sheet",
)

# =================================================================================================================== 2. FRAME AND BODY
K = 1.00294  # mm per unit of the solve
XL, XR = 1.191, 343.728  # outer faces of the cheeks
A = 8.56  # lean of the lower panel, degrees
PHI = 57.88  # angle between the two panels
YB, TTOP = 203.731, 88.6  # where the panels meet; upper end of the upper face
ca, sa = math.cos(math.radians(A)), math.sin(math.radians(A))
cp, sp = math.cos(math.radians(PHI)), math.sin(math.radians(PHI))
F = 3.9
SOLVED = "B06+B11+B12+B01+B05+B02+B19+B26+MF+MI"
r2 = lambda v: round(float(v), 2)
X = lambda x: r2((x - XL) * K)
yz = lambda Y, Z=0.0: (K * (311.91 - Y * ca + Z * sa), F + K * (66.585 + Y * sa + Z * ca))
LY = lambda v: r2(yz(v)[0])  # plan y of a point of the lower panel
Wn, Dn = r2((XR - XL) * K), 353.3
UX0 = 1.75  # inner face of the left cheek: left edge of the upper face
UV = lambda x, t: (r2(X(x) - UX0), r2((TTOP - t) * K))  # place on the upper face
top_corner = yz(YB + TTOP * cp, TTOP * sp)
z0 = yz(0)[1] + yz(0)[0] * math.tan(math.radians(A))

W = photo(Wn, "B06+MF+B01+B02", "outer faces of the cheeks; published 345", 0.6)
D = photo(
    Dn,
    "B09+MS+B08",
    "sheet case without sockets; the published 360 includes the RCA sockets at the rear and the headphone socket in front",
    0.6,
)
H = photo(
    r2(z0), "B09+MS+" + SOLVED, "the lower panel's plane carried on to the rear edge; the visible part begins at y 112", 0.6
)
FOOT = photo(F, "MS+B09", "gap between the desk and the underside of the case", 0.6)

P.identity = dict(
    brand="Varia Instruments",
    model="RDM40",
    maker="Varia Instruments, Switzerland",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(2020, "JPSHEET", "first shown in autumn 2020", None),
    status="current",
    colours=["black case with light grey aluminium panels"],
    naming="printed on the panel as RDM40, type plate: MODEL RDM40, REVISION A",
)
P.slope([(0, float(H)), (Dn, r2(yz(0)[1] - (Dn - yz(0)[0]) * math.tan(math.radians(A))))], "B09")
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.4, "square corners seen from above, only the paint rounds them", 0.3),
    published=dict(
        width_mm=pub(345, "SHEET"),
        depth_mm=pub(360, "SHEET", "with the rear sockets and the headphone socket"),
        height_mm=pub(190, "SHEET", "with feet, rounded"),
        weight_kg=pub(5.5, "SHEET"),
    ),
    measured=dict(
        case_height_mm=photo(r2(F + 183.67), "B09+MS", "highest point: upper front corner of the cheeks", 0.8),
        front_height_mm=photo(r2(F + 62.09), "B09+MS", "upper front corner of the cheeks", 0.5),
        lower_panel_lean_deg=photo(
            A, "B09+MS", "against the bottom edge; 8.32 against the rear wall, 8.81 against the front wall", 0.25
        ),
        upper_panel_lean_deg=photo(
            r2(A + PHI), "B09+MS+" + SOLVED, "against the bottom edge; 57.88 between the two panels", 0.25
        ),
        overall_depth_mm=photo(359.8, "MR+MF+B09", "ends of the RCA sockets to the end of the headphone socket", 1.0),
    ),
    feet=dict(
        count=4,
        dia_mm=est(15, "only their lower edge is seen", 5),
        centres_mm=[[30, 30], [313, 30], [30, 323], [313, 323]],
        note="places are an estimate: no picture shows the underside",
    ),
    engine=dict(
        body_color="#17171a",
        face_color="#17171a",
        top_color="#c9cacc",
        legend_color="#1a1a1c",
        top_roughness=0.5,
        top_metalness=0.6,
    ),
)
P.plane(
    "upper",
    (UX0, photo(r2(top_corner[0]), "B09+MS", None, 0.4), photo(r2(top_corner[1]), "B09+MS", None, 0.4)),
    photo(r2(A + PHI), "B09+MS", None, 0.25),
    (r2(Wn - 2 * UX0), r2(TTOP * K)),
    "B09",
    "the steep upper panel with the meters",
)
P.materials = [
    dict(
        part="tray: bottom and both end cheeks",
        material="steel or aluminium sheet, about 1.8 mm",
        finish="satin black powder paint, fine texture",
        color="#17171a",
        src="B09",
    ),
    dict(
        part="front wall, roof and rear wall",
        material="sheet metal",
        finish="black powder paint with a coarse orange peel",
        color="#141416",
        src="B02",
    ),
    dict(part="faceplates", material="aluminium", finish="light grey, matt, printed in black", color="#cfd0d1", src="B06"),
    dict(
        part="socket plate at the rear",
        material="aluminium or steel",
        finish="brushed from left to right",
        color="#b9b8b5",
        src="MR",
    ),
    dict(
        part="knobs",
        material="black plastic caps with spun aluminium skirts and inlays",
        finish="satin black, bright spun metal",
        color="#141416",
        src="B18",
    ),
]
P.specs = dict(
    channels="4",
    inputs="A, B, C line and phono; D line and microphone; return",
    outputs="HOUSE XLR, BOOTH 6.35 mm, REC RCA, SEND 6.35 mm, PHONES 6.35 mm",
    supply="115/230 V, switchable; 100 V on demand (product sheet)",
    power_w=tp(35, "JPSHEET"),
    weight_kg=pub(5.5, "SHEET"),
)
P.io = [
    dict(panel="rear", what="mains inlet with switch and fuse drawer", count=1),
    dict(panel="rear", what="RCA pairs: REC OUT, LN 4, LN 3, PH 3, LN 2, PH 2, LN 1, PH 1", count=8),
    dict(panel="rear", what="XLR male, HOUSE L and R", count=2),
    dict(panel="rear", what="XLR female, MIC", count=1),
    dict(panel="rear", what="6.35 mm jacks: BOOTH, RETURN, SEND, two each", count=6),
    dict(panel="rear", what="ground posts", count=3),
    dict(panel="front", what="6.35 mm headphone socket", count=1),
]
P.check("width over both cheeks", float(W), 345, "SHEET", 1.0)
P.check("depth from the ends of the RCA sockets to the end of the headphone socket", 359.8, 360, "SHEET", 1.0)
P.check("height with feet", r2(F + 183.67), 190, "SHEET", 2.0)
P.check("distance of the two screws of an XLR socket, both ways", 19.9, 19.8, "S_XLR", 1.5)

# ======================================================================================================== 3. SHAPE HELPERS


def arc(r, a0, a1, n=12):
    return [
        [
            round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def ring_of(r0, r1, z0, z1):
    return [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def flutes(r, count, depth, land=0.5):
    """outline of a fluted cap: lands on radius r, round valleys `depth` deep"""
    out, step = [], 360 / count
    for i in range(count):
        for f, d in (
            (0, 0),
            (land, 0),
            (land + (1 - land) * 0.25, 0.75),
            (land + (1 - land) * 0.5, 1),
            (land + (1 - land) * 0.75, 0.75),
        ):
            a = math.radians(step * (i + f))
            out.append([round((r - depth * d) * math.sin(a), 3), round(-(r - depth * d) * math.cos(a), 3)])
    return out


def hexagon(af, turn=0):
    return [
        [
            round(af / math.sqrt(3) * math.sin(math.radians(60 * i + 30 + turn)), 3),
            round(-af / math.sqrt(3) * math.cos(math.radians(60 * i + 30 + turn)), 3),
        ]
        for i in range(6)
    ]


def hexcut(af, top, deep):
    return dict(xy=hexagon(af), h=deep + 0.05, at=[0, 0, round(top - deep, 3)], cut=True)


def cross(top, wide, arm, depth):
    q = [[-wide / 2, top + 0.02], [wide / 2, top + 0.02], [0.45 * wide / 2, top - depth], [-0.45 * wide / 2, top - depth]]
    return [dict(pts=[[round(a, 3), round(b, 3)] for a, b in q], d=arm, turn=turn, cut=True) for turn in (0, 90)]


# ======================================================================================================== 4. PIECES OF THE CASE
T = 1.75
FT_, BD_, PK_, RT_ = 62.09, 99.28, 183.67, 163.66
Y_BD, Y_PK = 112.32, 73.53
SIDE = [[0, 0], [0, RT_], [Y_PK, PK_], [Y_BD, BD_], [Dn, FT_], [Dn, 0]]
half = lambda S: [[r2(y - Dn / 2), z] for y, z in S]
R0 = 3.0
bend_ = lambda r: [
    [round(Wn / 2 - R0 + r * math.sin(math.radians(a)), 3), round(R0 - r * math.cos(math.radians(a)), 3)]
    for a in range(0, 91, 15)
]
outer, inner = bend_(R0), bend_(R0 - T)
UTRAY = (
    [[-x, z] for x, z in outer[::-1]]
    + outer
    + [[Wn / 2, 200], [Wn / 2 - T, 200]]
    + inner[::-1]
    + [[-x, z] for x, z in inner]
    + [[-Wn / 2 + T, 200], [-Wn / 2, 200]]
)
UTRAY = [
    [-r2(Wn / 2), 200],
    *[[-x, z] for x, z in outer[::-1]],
    *outer,
    [r2(Wn / 2), 200],
    [r2(Wn / 2 - T), 200],
    *inner[::-1],
    *[[-x, z] for x, z in inner],
    [-r2(Wn / 2 - T), 200],
]
SCREWS_SIDE = [(-30.83, -4.82), (88.74, -4.57), (205.58, -1.98), (252.59, 67.94)]
P.part(
    "tray",
    "Tray: bottom and both end cheeks from one sheet",
    "chassis",
    dict(w=W, d=D, h=photo(PK_, "B09+MS", "without feet", 0.5)),
    dims=dict(
        sheet_t=photo(T, "B06+B12", "edge of the cheeks seen from above, with paint", 0.2),
        lower_corner_r=photo(R0, "B02+B07", "bend between bottom and cheeks, outside", 0.5),
        rear_height=photo(RT_, "B09+MS", None, 0.4),
        front_height=photo(FT_, "B09+MS", None, 0.4),
        roof_rise_deg=photo(15.35, "B09+MS", "upper edge of the cheeks above the roof", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=UTRAY, d=Dn, within=dict(side=half(SIDE), w=Wn))],
        base="underside of the tray",
        c="photo",
        src="B09+MS+B06",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="sheet metal",
    colour="#17171a",
    finish="satin black powder paint, finer than on the walls between the cheeks",
    detail=[
        "U-shaped tray: the bottom and both cheeks are one sheet with a round bend at the two lower corners.",
        "The cheeks stand 1.4 to 2.3 mm proud of the panels, the front wall and the roof, so a black rim frames every face.",
        "Four countersunk screws in each cheek.",
    ],
    refs=[
        ("B09", "right cheek, straight"),
        ("MS", "left cheek, straight"),
        ("B07", "rear edges of both cheeks and the round lower corners"),
        ("B28", "cheek from close"),
    ],
    build=["Extrude the U outline along y, keep the part inside the side outline."],
    unknown=["underside: no picture shows it", "metal of the sheet"],
)
WI = r2(Wn - 2 * T)
P.part(
    "front_wall",
    "Front wall",
    "panel",
    dict(
        w=photo(r2(WI - 1.0), "B02", "between the cheeks with a dark gap on both sides", 0.5),
        hgt=photo(57.0, "B02", "from the gap above the tray to the ribbed strip", 1.0),
        h=est(T, "same sheet as the tray", 0.4),
    ),
    dims=dict(
        set_back=photo(1.5, "MF+B02", "behind the front edges of the cheeks", 0.5), hole_dia=est(9.5, "hidden under the nut", 0.5)
    ),
    look=dict(type="panel"),
    material="sheet metal",
    colour="#1a1a1c",
    finish="black powder paint with a coarse orange peel, grain about 1 mm",
    refs=[("B02", "straight view"), ("MF", "straight view, maker"), ("B27", "surface from close")],
    build=["Flat sheet between the cheeks, coarse bump."],
    unknown=["how it is fixed"],
)
ZR = 65.5  # lower edge of the rear wall above the bottom
P.part(
    "roof",
    "Roof and upper rear wall, one bent sheet",
    "panel",
    dict(
        w=photo(r2(WI - 0.6), "B07+MR", "between the cheeks", 0.5),
        d=photo(r2(Y_PK), "B09", None, 1.0),
        h=photo(r2(PK_ - ZR), "MR", "lower edge above the sockets to the front edge of the roof", 1.0),
    ),
    dims=dict(
        sheet_t=est(T, "same sheet as the tray", 0.4),
        lower_edge_above_bottom=photo(ZR, "MR+B07", "folded inward over the socket plate", 0.8),
        set_back=photo(1.5, "MIR", "below and in front of the edges of the cheeks", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [1.5 - Y_PK / 2, 0],
                    [1.5 - Y_PK / 2, RT_ - ZR - 1.6],
                    [Y_PK / 2 - 0.5, PK_ - ZR - 1.6],
                    [Y_PK / 2 - 0.5, PK_ - ZR - 3.4],
                    [3.3 - Y_PK / 2, RT_ - ZR - 3.4],
                    [3.3 - Y_PK / 2, 0],
                ],
                w=r2(WI - 0.6),
            )
        ],
        base="lower edge of the rear wall",
        c="photo",
        src="B09+MR",
        tol=0.8,
    ),
    look=dict(type="panel"),
    material="sheet metal",
    colour="#141416",
    finish="black powder paint with a coarse orange peel",
    refs=[("MIR", "roof and rear wall"), ("B07", "rear wall, straight"), ("MR", "rear wall, straight")],
    build=["Bent sheet, 1.5 mm inside the cheeks' edges."],
    unknown=["fixing"],
)
V0, V1 = -27.4, 200.5
P.part(
    "lower_faceplate",
    "Lower faceplate with print (top cover of the sloping part)",
    "plate",
    dict(
        w=photo(r2(WI - 0.6), "B06+B11", "between the cheeks", 0.5),
        d=photo(r2((V1 - V0) * K * ca), "B06+B11", "in plan, between the two ribbed strips", 0.8),
        h=est(2.0, "edge not seen", 0.7),
    ),
    dims=dict(length_along_the_slope=photo(r2((V1 - V0) * K), "B06+B11", None, 0.8), corner_r=0.3),
    look=dict(type="plate"),
    material="aluminium",
    colour="#cfd0d1",
    finish="light grey, matt, very fine grain; black print",
    printed="see top.prints in dossier.json",
    refs=[("B06", "straight from above"), ("B11", "from above, close"), ("MF", "maker")],
    build=["Plate on the slope, holes for shafts, keys and lights."],
)
U0, U1 = 5.0, 80.3
P.part(
    "upper_faceplate",
    "Upper faceplate with print",
    "plate",
    dict(
        w=photo(r2(WI - 0.6), "B12+B06", "between the cheeks", 0.5),
        d=photo(r2((U1 - U0) * K), "B12+B17", "measured along the face, between the two ribbed strips", 0.8),
        h=est(2.0, "edge not seen", 0.7),
    ),
    dims=dict(),
    look=dict(type="plate"),
    material="aluminium",
    colour="#cfd0d1",
    finish="same as the lower one",
    printed="see top.prints (on: upper) in dossier.json",
    refs=[("B12", "from above"), ("B17", "angled, lit"), ("MF", "straight from the front")],
    build=["Plate on the steep face."],
)


def ribs(w, d, n, h=1.6, depth=0.5):
    """a flat strip with n fine ribs along its length"""
    p, o = d / n, [[-d / 2, 0]]
    for i in range(n):
        y = -d / 2 + p * i
        o += [
            [round(y + 0.1 * p, 3), h - depth],
            [round(y + 0.3 * p, 3), h],
            [round(y + 0.7 * p, 3), h],
            [round(y + 0.9 * p, 3), h - depth],
        ]
    return [dict(side=o + [[d / 2, 0]], w=w)]


for key, name, d_, n_, refs in (
    (
        "strip_top",
        "Ribbed strip above the upper panel",
        8.3,
        8,
        [("B12", "upper edge"), ("B28", "from close"), ("MI", "left end")],
    ),
    (
        "strip_corner",
        "Ribbed strip in the corner between both panels",
        7.5,
        7,
        [("B12", "corner"), ("B29", "from close"), ("MI", "corner")],
    ),
    (
        "strip_front",
        "Ribbed strip at the front edge",
        8.2,
        8,
        [("B06", "front edge"), ("B02", "from the front"), ("MF", "front edge")],
    ),
):
    P.part(
        key,
        name,
        "strip",
        dict(
            w=photo(r2(WI - 0.6), "B06+B12", "full width between the cheeks", 0.5),
            d=photo(d_, "B06+B12", None, 0.6),
            h=est(1.6, "its upper face lies level with the panels", 0.6),
        ),
        dims=dict(ribs=n_, rib_pitch=photo(round(d_ / n_, 2), "B12+B28", "fine ribs along the whole length", 0.2)),
        profile=dict(kind="solids", solids=ribs(r2(WI - 0.6), d_, n_), base="seat", c="photo", src="B12+B28", tol=0.4),
        look=dict(type="strip"),
        material="aluminium extrusion",
        colour="#c4c5c7",
        finish="natural matt metal with fine ribs along x",
        refs=refs,
        build=["Pull the ribbed outline along x."],
    )
P.part(
    "socket_plate",
    "Rear socket plate",
    "panel",
    dict(
        w=photo(331.0, "MR+B07", "bright brushed field between the dark side walls of the recess", 1.0),
        hgt=photo(62.0, "MR+B07", None, 1.5),
        h=est(1.5, "edge not seen", 0.5),
    ),
    dims=dict(recess=photo(14.0, "MR+MIR", "behind the rear edges of the cheeks", 0.8)),
    look=dict(type="panel"),
    material="sheet metal",
    colour="#b9b8b5",
    finish="brushed along x, no print",
    refs=[("MR", "straight"), ("B07", "straight"), ("B13", "right half"), ("B14", "left half")],
    build=["Flat sheet 14 mm inside the case with all socket holes.", "Brushing along x."],
)
P.part(
    "label_strip",
    "Printed strip below the sockets",
    "label",
    dict(
        w=photo(r2(WI - 4), "B07+MR", None, 1.5),
        d=photo(10.0, "B13+B14", "on the bottom, in front of the socket plate", 1.5),
        h=est(1.0, "thin strip", 0.5),
    ),
    look=dict(type="label"),
    material="aluminium",
    colour="#cfd0d1",
    finish="same as the faceplates, black print",
    printed="MAINS AC, REC OUT, L HOUSE R, BOOTH, RETURN, SEND, MIC, LN 4, LN 3, PH 3, LN 2, PH 2, LN 1, PH 1 with ground signs",
    refs=[("B13", "right half"), ("B14", "left half"), ("MR", "whole strip at a low angle")],
    build=["Flat strip lying on the bottom of the recess."],
)
P.part(
    "type_plate",
    "Type plate",
    "label",
    dict(
        w=photo(97.3, "MR+B15", None, 0.6),
        hgt=photo(79.0, "MR+B15", None, 0.6),
        h=est(1.5, "plate with screws at its corners", 0.5),
    ),
    dims=dict(corner_r=photo(4.0, "B15+MR", None, 0.6)),
    profile=dict(
        kind="inset", inset=[[0, 0], [0, 1.5]], w=97.3, d=79.0, r=4.0, base="rear wall", c="photo", src="MR+B15", tol=0.5
    ),
    look=dict(type="label"),
    material="aluminium",
    colour="#dcdddd",
    finish="matt light grey, black print",
    printed="name field (brand zone), MODEL RDM40, REVISION A, SERIAL Nº, VOLTAGE V, AMPS mA, CYCLE Hz, CE, bin sign, HANDCRAFTED IN SWITZERLAND",
    refs=[("B15", "from close"), ("MR", "straight"), ("B07", "straight, other unit")],
    build=["Rounded plate on the rear wall, four cap screws."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=est(15.0, "only a dark gap and its lower edge are seen", 5), h=FOOT),
    look=dict(type="foot"),
    material="black rubber",
    colour="#1c1c1e",
    finish="matt",
    refs=[("MS", "gap under the case"), ("B09", "gap under the case")],
    build=["Low disc."],
    unknown=["form, size and place: no picture from below"],
)
CSK = [[1.6, 0], [2.95, 1.5], [3.05, 1.6], [3.05, 1.8]]
P.part(
    "screw_side",
    "Countersunk screw of the cheeks, cross recess",
    "screw",
    dict(dia=photo(6.1, "B28+B09", "head", 0.4), h=est(1.8, "std:screw_countersunk_phillips_iso7046", 0.2)),
    dims=dict(recess_w=photo(3.4, "B28+B09", None, 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CSK)] + cross(1.8, 3.4, 0.8, 1.4),
        base="lower end of the cone",
        c="photo",
        src="B28",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#2a2a2c",
    finish="black, satin",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("B28", "from close"), ("B09", "all four of the right cheek"), ("MS", "all four of the left cheek")],
    build=["Cone with a cross recess, flush with the cheek."],
)
P.part(
    "screw_cap",
    "Socket head cap screw, hexagon recess, black",
    "screw",
    dict(
        dia=photo(5.5, "MR+B15", "type plate, socket plate and XLR sockets", 0.3),
        h=photo(3.0, "MR+B14", "std:screw_socket_cap_iso4762, M3", 0.4),
    ),
    dims=dict(recess_af=est(2.5, "M3 cap screw", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.75, 0], [2.75, 2.7], [2.45, 3.0], [0, 3.0]]), hexcut(2.5, 3.0, 1.5)],
        base="under the head",
        c="photo",
        src="MR+B15",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel, black oxide",
    colour="#2b2b2d",
    finish="satin black",
    standard="screw_socket_cap_iso4762",
    refs=[("B15", "corners of the type plate"), ("B14", "beside the mains inlet and the XLR sockets"), ("MR", "all")],
    build=["Cylinder with a small bevel and a hexagon recess."],
)

# ======================================================================================================== 5. KNOBS
KN = dict(
    s=dict(
        word="Small knob",
        skr=11.97,
        skh=1.31,
        ftr=7.81,
        fth=4.86,
        tpr=6.94,
        tph=14.31,
        inr=5.64,
        inh=14.12,
        n=36,
        ring=2.2,
        use="GAIN, SEND, MID, BASS, TREBLE of the four channels, HOUSE, BOOTH, REC, RETURN, PFL MIX, PHONES",
        refs=[("B24", "HOUSE, REC and BOOTH from close"), ("B28", "PHONES from close"), ("B30", "low view"), ("B33", "low view")],
    ),
    l=dict(
        word="Large knob",
        skr=18.56,
        skh=1.54,
        ftr=12.17,
        fth=5.03,
        tpr=11.57,
        tph=16.02,
        inr=9.68,
        inh=15.33,
        n=48,
        ring=0.0,
        use="channel volume A to D, isolator BASS, MID, TREBLE",
        refs=[
            ("B18", "taken off its shaft"),
            ("B31", "low view with the set screw hole"),
            ("B30", "low view"),
            ("B11", "from above"),
        ],
    ),
)
for t, k in KN.items():
    q = {a: (round(v * K, 2) if isinstance(v, float) and a not in ("ring",) else v) for a, v in k.items()}
    k["q"] = q
    tri = [[-2.0, -(q["skr"] - 0.6 - 3.4)], [2.0, -(q["skr"] - 0.6 - 3.4)], [0, -(q["skr"] - 0.6)]]
    P.part(
        f"knob_{t}_skirt",
        f"{k['word']}: aluminium skirt with a black triangle",
        "knob",
        dict(
            dia=photo(2 * q["skr"], "B11+B06+MF", "outer rim", 0.2),
            h=photo(q["fth"], "B30+B31", "rim to the foot of the cap", 0.3),
        ),
        dims=dict(
            rim_h=photo(q["skh"], "B30+B31", "upper edge of the rim above the panel", 0.3),
            rim_t=est(1.0, "thin spun sheet", 0.4),
            opening_dia=est(7.0, "hole for the shaft, hidden", 1.0),
            triangle_len=photo(3.4, "B11", "black, point outward", 0.4),
            triangle_w=photo(4.0, "B11", None, 0.4),
        ),
        profile=dict(
            kind="revolve",
            rz=[
                [3.0, 0.3],
                [q["skr"], 0.3],
                [q["skr"], q["skh"]],
                [round(q["ftr"] + 0.6 * (q["skr"] - q["ftr"]), 2), round(q["skh"] + 0.3 * (q["fth"] - q["skh"]), 2)],
                [q["ftr"], q["fth"]],
                [3.0, q["fth"]],
            ],
            base="face of the panel",
            c="photo",
            src="B30+B31+B11",
            tol=0.4,
        ),
        look=dict(type="knob", style="alu skirt", body_color="#d3d4d6", cap_color="#141416"),
        material="aluminium, spun or turned",
        colour="#d3d4d6",
        finish="fine turned rings, a sunburst of light",
        printed="black triangle, point outward, at the pointer place",
        detail=[f"Used for {k['use']}.", "Flat outer band, then a slope up to the black cap."],
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "B11+B06", "first to last line of the printed scale", 3)),
        refs=k["refs"],
        build=["Revolve the outline.", "Triangle as print on the outer band."],
    )
    cap = [
        dict(
            xy=flutes(q["ftr"], q["n"], 0.5),
            h=round(q["tph"] - q["fth"], 3),
            at=[0, 0, 0],
            within=dict(
                rz=[
                    [0, 0],
                    [q["ftr"], 0],
                    [q["tpr"] + 0.05, round(q["tph"] - q["fth"] - 0.5, 3)],
                    [q["tpr"] - 0.4, round(q["tph"] - q["fth"], 3)],
                    [0, round(q["tph"] - q["fth"], 3)],
                ]
            ),
        ),
        dict(cyl=[2 * q["inr"], 1.0], at=[0, 0, round(q["inh"] - q["fth"], 3)], cut=True),
    ]
    cap.append(
        dict(cyl=[2.6, 4.0], at=[0, round(-q["ftr"] - 0.5, 2), round(0.45 * (q["tph"] - q["fth"]), 2)], axis=[0, 1, 0], cut=True)
    )
    P.part(
        f"knob_{t}_cap",
        f"{k['word']}: black fluted cap",
        "knob",
        dict(
            dia=photo(2 * q["ftr"], "B30+B31+MF", "foot of the cap", 0.2),
            h=photo(round(q["tph"] - q["fth"], 2), "B30+B31", "above the skirt", 0.3),
            top_dia=photo(2 * q["tpr"], "B11+MF", "upper edge", 0.2),
        ),
        dims=dict(
            flutes=est(q["n"], "counted on a part of the rim", 4),
            flute_depth=est(0.5, "from the shadow", 0.2),
            set_screw_hole_dia=photo(2.6, "B31+B33", "hole in the side", 0.4),
            skirt_foot_h=photo(q["fth"], "B30+B31", "above the panel", 0.3),
        ),
        profile=dict(kind="solids", solids=cap, base="foot of the cap, on the skirt", c="photo", src="B30+B31", tol=0.4),
        look=dict(type="knob", style="fluted", cap_color="#141416"),
        material="black plastic",
        colour="#141416",
        finish="satin black",
        detail=[
            "Fine flutes all round, a round hole for the set screw in the side.",
            "The small one has a smooth ring above the flutes." if t == "s" else "The flutes run up to the top edge.",
        ],
        refs=k["refs"],
        build=[
            "Fluted cylinder, slightly narrower at the top, inside the side outline.",
            "Cut the seat of the inlay and the hole for the set screw.",
        ],
    )
    P.part(
        f"knob_{t}_inlay",
        f"{k['word']}: aluminium inlay",
        "other",
        dict(dia=photo(2 * q["inr"], "B11+MF", "bright disc in the top face", 0.2), h=est(0.5, "thin disc", 0.3)),
        dims=dict(top_above_panel=photo(q["inh"], "B30+B11", None, 0.3)),
        profile=dict(
            kind="solids", solids=[dict(cyl=[2 * q["inr"], 0.5])], base="seat in the cap", c="photo", src="B11", tol=0.2
        ),
        look=dict(type="disc"),
        material="aluminium",
        colour="#d8d9db",
        finish="spun rings, sunburst of light",
        refs=k["refs"],
        build=["Flat disc, anisotropic metal along the circle."],
    )
P.part(
    "pot_nut",
    "Nut and washer of the potentiometers",
    "other",
    dict(dia=photo(12.0, "B18", "over the corners of the nut", 1.0), h=photo(2.5, "B18", None, 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.0, 0.8]),
            dict(xy=hexagon(10.0), h=2.0, at=[0, 0, 0.8]),
            dict(cyl=[6.2, 5], at=[0, 0, -1], cut=True),
        ],
        base="face of the panel",
        c="photo",
        src="B18",
        tol=1.0,
    ),
    look=dict(type="ring"),
    material="steel, nickel plated",
    colour="#c5c7ca",
    finish="bright",
    refs=[("B18", "under the knob that was taken off"), ("B11", "seen nowhere else")],
    build=["Washer and hexagon nut; hidden while the knob is on."],
)
P.part(
    "pot_shaft",
    "Shaft of the potentiometers",
    "other",
    dict(
        dia=est(6.0, "std:pot_16mm_m7, 6 mm shaft; reads about 6 on the photo", 0.3), h=photo(13.0, "B18", "above the panel", 1.5)
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.0, 0], [3.0, 12.6], [2.6, 13.0], [0, 13.0]],
        base="face of the panel",
        c="photo",
        src="B18",
        tol=1.0,
    ),
    look=dict(type="pin"),
    material="steel or brass, nickel plated",
    colour="#bfc1c4",
    finish="bright, dark ring at its end",
    refs=[("B18", "under the knob that was taken off")],
    build=["Cylinder; hidden while the knob is on."],
)

# ======================================================================================================== 6. KEYS, LIGHTS, TOGGLES
P.part(
    "pfl_bezel",
    "Bezel of the PFL key",
    "bezel",
    dict(dia=photo(12.4, "B11+B06", "black ring", 0.3), h=photo(2.0, "B30+B22", "above the panel", 0.5)),
    dims=dict(inner_dia=photo(9.0, "B11", None, 0.4), opening_dia=est(10.0, "hidden under the ring", 1)),
    profile=dict(kind="revolve", rz=ring_of(4.5, 6.2, 0.0, 2.0), base="face of the panel", c="photo", src="B11+B30", tol=0.4),
    look=dict(type="ring"),
    material="black plastic",
    colour="#161617",
    finish="satin",
    refs=[("B11", "from above, lit"), ("B22", "from close"), ("B29", "from close")],
    build=["Ring."],
)
P.part(
    "pfl_key",
    "PFL key, green translucent cap",
    "button",
    dict(dia=photo(8.4, "B11+B06", None, 0.3), h=photo(4.0, "B22+B29", "released, above the panel", 0.6)),
    dims=dict(h_latched=est(2.5, "pressed in; not measured", 1)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[8.4, 6.0], at=[0, 0, -2.0], round=0.5)],
        base="face of the panel",
        c="photo",
        src="B22",
        tol=0.5,
    ),
    look=dict(type="button", style="round", cap_color="#7fc98b", light="#4dff6a"),
    material="green translucent plastic",
    colour="#7fc98b",
    finish="satin",
    light=dict(colour="#4dff6a", where="whole cap", off="pale green"),
    motion=dict(kind="press", travel_mm=est(1.5, "not measured", 0.8)),
    refs=[("B11", "lit, from above"), ("B06", "off, from above"), ("B22", "with a finger"), ("MS", "from the side, lit")],
    build=["Short cylinder with a rounded edge."],
)
P.part(
    "led_sig",
    "SIG / OL light",
    "led",
    dict(dia=photo(3.0, "B11+B06", None, 0.2), h=photo(1.0, "B30", "dome above the panel", 0.4)),
    dims=dict(opening_dia=photo(3.1, "B06", None, 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[1.5, -1], [1.5, 0.2], [1.3, 0.7], [0.8, 0.95], [0, 1.0]],
        base="face of the panel",
        c="photo",
        src="B06",
        tol=0.3,
    ),
    look=dict(type="led"),
    light=dict(colour="#39ff5a green (SIG), #ff3a2a red (OL)", where="whole lens", off="milky grey #b9bcba"),
    material="milky plastic",
    colour="#b9bcba",
    finish="matt",
    refs=[("B11", "from above"), ("B06", "off"), ("MF", "maker")],
    build=["Low dome."],
)
P.part(
    "toggle_nut",
    "Nut and washer of the toggles",
    "other",
    dict(dia=photo(9.0, "B24+B25", "over the corners", 0.5), h=photo(2.6, "B24", None, 0.5)),
    dims=dict(opening_dia=est(6.2, "hidden", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[9.0, 0.6]), dict(xy=hexagon(7.8), h=1.8, at=[0, 0, 0.6]), dict(cyl=[4.6, 6], at=[0, 0, -1], cut=True)],
        base="face of the panel",
        c="photo",
        src="B24",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="brass, nickel plated",
    colour="#cfcfcb",
    finish="bright",
    refs=[("B24", "CH A and CH B"), ("B25", "CH C and CH D"), ("B21", "from close")],
    build=["Washer and hexagon nut."],
)
P.part(
    "toggle",
    "Toggle switch: bushing and lever",
    "lever",
    dict(dia=photo(6.0, "B24", "thread", 0.4), h=photo(15.5, "B25+B17", "end of the lever above the panel", 1.0)),
    dims=dict(
        lever_tip_dia=photo(2.9, "B24+B25", None, 0.3),
        lever_foot_dia=photo(2.2, "B24", None, 0.3),
        bushing_h=photo(5.5, "B24", "thread above the panel", 0.7),
        swing_deg=est(25, "between both ends", 5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 5.5]),
            dict(rz=[[0, 0], [1.1, 0], [1.45, 9.0], [1.45, 9.9], [1.0, 10.4], [0, 10.5]], at=[0, 0, 5.0], axis=[0, -0.21, 0.978]),
        ],
        base="face of the panel; drawn with the lever up",
        c="photo",
        src="B24+B25",
        tol=0.8,
    ),
    look=dict(type="toggle", style="metal lever"),
    material="brass, nickel plated",
    colour="#d2d2ce",
    finish="polished",
    motion=dict(
        kind="toggle",
        axis="x",
        positions=est(2, "two positions are printed at each toggle", 0),
        turn_deg=est(25, "between both ends", 5),
    ),
    refs=[("B24", "CH A and CH B"), ("B25", "CH C and CH D"), ("B16", "the one between the meters"), ("MS", "side view")],
    build=["Threaded bushing with a tapered round lever."],
)
# ---- meters
P.part(
    "vu_body",
    "VU meter: black frame",
    "bezel",
    dict(
        w=photo(r2(56.3 * K), "B12+B06", None, 0.4),
        d=photo(r2(58.0 * K), "B12+B16", "measured down the face", 0.6),
        h=photo(6.0, "B17+MS", "in front of the panel", 1.0),
    ),
    dims=dict(
        corner_r=photo(3.0, "B16", None, 1.0), opening_w=est(52.0, "hidden behind the frame", 2), opening_d=est(54.0, "same", 2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 5.2], [0.8, 6.0]], w=r2(56.3 * K), d=r2(58.0 * K), r=3.0),
            dict(box=[49.0, 34.0, 4.0], r=2.0, at=[0, -8.0, 3.0], cut=True),
        ],
        base="face of the upper panel",
        c="photo",
        src="B16+B12",
        tol=0.8,
    ),
    look=dict(type="led_meter", style="analogue vu, black frame"),
    material="black plastic",
    colour="#151516",
    finish="satin",
    refs=[("B16", "both, lit"), ("B12", "from above"), ("B17", "angled"), ("MF", "straight from the front")],
    build=["Rounded box with a window."],
)
P.part(
    "vu_dial",
    "VU meter: dial",
    "display",
    dict(w=photo(48.0, "B16", None, 1.0), d=photo(33.0, "B16", None, 1.0), h=est(0.3, "printed card", 0.2)),
    look=dict(type="display", style="analogue vu", accent="#d2352a", screen_color="#f0ead8"),
    material="printed card",
    colour="#f0ead8",
    finish="matt white with black scale and a red band",
    printed="VU scale -20 to +3 with a red band from 0 to +3; maker's name on the dial (brand zone)",
    light=dict(colour="#ffb45a", where="whole dial, warm orange when the mixer is on", off="white"),
    refs=[("B16", "both lit"), ("MF", "straight from the front"), ("B12", "from above"), ("B06", "off")],
    build=["Card behind the window, lit from behind."],
)
P.part(
    "vu_needle",
    "VU meter: needle",
    "other",
    dict(w=est(0.6, "thin strip", 0.2), d=photo(24.0, "B16", "seen part", 2.0), h=est(0.2, "thin strip", 0.1)),
    look=dict(type="needle"),
    material="thin metal",
    colour="#1a1a1a",
    finish="matt black",
    motion=dict(kind="rotate", axis="z", range_deg=est(95, "from rest to the end of the scale", 10)),
    refs=[("B16", "both"), ("MF", "both")],
    build=["Thin strip turning round the pivot below the window."],
)
P.part(
    "vu_window",
    "VU meter: clear window",
    "lens",
    dict(w=photo(49.0, "B16", None, 1.0), d=photo(34.0, "B16", None, 1.0), h=est(1.0, "thin clear plastic", 0.4)),
    look=dict(type="lens"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[49.0, 34.0, 1.0], r=2.0, alpha=0.12)],
        base="1 mm below the face of the frame",
        c="est",
        src=None,
        tol=0.5,
    ),
    material="clear plastic",
    colour="#e8ecef",
    finish="glossy",
    refs=[("B16", "reflections"), ("B17", "reflections")],
    build=["Thin clear sheet."],
)
P.part(
    "vu_screw",
    "Screw of the VU meters",
    "screw",
    dict(dia=photo(5.5, "B16+B12", None, 0.4), h=photo(3.0, "B16", "std:screw_socket_cap_iso4762, M3", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.75, 0], [2.75, 2.7], [2.45, 3.0], [0, 3.0]]), hexcut(2.5, 3.0, 1.5)],
        base="face of the frame",
        c="photo",
        src="B16",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel, black oxide",
    colour="#202022",
    finish="satin black",
    standard="screw_socket_cap_iso4762",
    refs=[("B16", "four in each frame"), ("B12", "from above")],
    build=["Cap screw."],
)

# ======================================================================================================== 7. SOCKETS
P.part(
    "phones_jack",
    "Headphone socket 6.35 mm",
    "socket",
    dict(
        dia=photo(9.0, "MF+B02", "thread and ring", 0.4),
        protrude=photo(5.5, "MF+B27", "end of the ring in front of the wall", 1.0),
    ),
    dims=dict(bore_dia=est(6.4, "std:jack_6_35_enclosed_switchcraft_hidjax", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[3.2, -8], [4.5, -8], [4.5, 5.0], [4.1, 5.5], [3.2, 5.2], [3.2, -8]],
        base="face of the front wall",
        c="photo",
        src="MF+B27",
        tol=0.6,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="brass, nickel plated",
    colour="#cfcfcb",
    finish="bright",
    refs=[("B27", "from close with a plug"), ("B02", "straight"), ("MF", "straight, maker")],
    build=["Threaded ring with an open bore."],
)
P.part(
    "jack_nut",
    "Hexagon nut of the 6.35 mm sockets",
    "other",
    dict(dia=photo(14.7, "MR+B02", "over the corners; 12.7 across the flats", 0.4), h=photo(2.0, "MR+B14", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexagon(12.7), h=2.0, within=dict(rz=[[0, 0], [7.4, 0], [7.4, 1.6], [6.6, 2.0], [0, 2.0]])),
            dict(cyl=[9.0, 5], at=[0, 0, -1], cut=True),
        ],
        base="face of the wall",
        c="photo",
        src="MR",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="brass, nickel plated",
    colour="#cfcfcb",
    finish="bright",
    refs=[("MR", "six at the rear"), ("B02", "one in front"), ("B14", "from close")],
    build=["Hexagon with turned corners."],
)
P.part(
    "jack_rear",
    "6.35 mm socket at the rear",
    "socket",
    dict(
        dia=photo(9.0, "MR+B07", "thread and ring", 0.4),
        protrude=photo(7.0, "MR+MIR", "end of the ring in front of the socket plate", 1.0),
    ),
    dims=dict(bore_dia=photo(6.9, "MR", None, 0.4)),
    profile=dict(
        kind="revolve",
        rz=[[3.4, -8], [4.5, -8], [4.5, 6.5], [4.1, 7.0], [3.4, 6.7], [3.4, -8]],
        base="face of the socket plate",
        c="photo",
        src="MR+MIR",
        tol=0.6,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="brass, nickel plated",
    colour="#cfcfcb",
    finish="bright",
    refs=[("MR", "all six"), ("B14", "from close"), ("B07", "all six")],
    build=["Threaded ring with an open bore."],
)
P.part(
    "rca",
    "RCA socket, gold plated",
    "socket",
    dict(
        dia=photo(8.3, "MR+B13", "sleeve", 0.3),
        protrude=photo(15.5, "MR+MIR", "end of the insert in front of the socket plate", 1.0),
    ),
    dims=dict(hex_af=photo(14.0, "MR+B13", "hexagon at its foot", 0.5), sleeve_len=photo(9.0, "B13", None, 1.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexagon(14.0), h=2.5, at=[0, 0, 0.8]),
            dict(rz=[[0, 3.3], [6.2, 3.3], [6.2, 4.5], [5.4, 5.0], [5.4, 6.2], [4.15, 6.4], [4.15, 14.8], [0, 14.8]]),
        ],
        base="face of the socket plate",
        c="photo",
        src="MR+B13",
        tol=0.8,
    ),
    look=dict(type="socket", style="rca"),
    material="brass, gold plated",
    colour="#d9a93a",
    finish="polished",
    refs=[("B13", "from close"), ("MR", "all sixteen"), ("B14", "REC pair from close")],
    build=["Hexagon foot, stepped collar, sleeve."],
    unknown=["make"],
)
P.part(
    "rca_insert",
    "White insert of the RCA sockets",
    "other",
    dict(dia=photo(7.6, "MR+B13", None, 0.4), h=photo(3.0, "B13", "in front of the end of the sleeve and into it", 1.0)),
    dims=dict(hole_dia=photo(3.3, "MR+B13", None, 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[1.65, 0], [3.8, 0], [3.8, 2.6], [3.4, 3.0], [1.65, 3.0], [1.65, 0]],
        base="inside the sleeve",
        c="photo",
        src="B13",
        tol=0.6,
    ),
    look=dict(type="ring"),
    material="white plastic",
    colour="#f1efec",
    finish="satin",
    refs=[("B13", "from close"), ("MR", "all sixteen")],
    build=["Ring with a hole for the plug pin."],
)
for key, col in (("white", "#e9e9e6"), ("red", "#d4362b")):
    P.part(
        f"rca_ring_{key}",
        f"{key.capitalize()} ring under the RCA socket",
        "ring",
        dict(dia=photo(14.5, "MR+B13", None, 0.6), h=est(0.8, "thin insulating washer", 0.4)),
        profile=dict(
            kind="solids", solids=[dict(cyl=[14.5, 0.8])], base="face of the socket plate", c="photo", src="B13", tol=0.4
        ),
        look=dict(type="ring"),
        material="plastic",
        colour=col,
        finish="matt",
        detail=["Upper row (L)." if key == "white" else "Lower row (R)."],
        refs=[("B13", "from close"), ("MR", "all")],
        build=["Disc under the hexagon."],
        unknown=["colour of the upper rings: hardly seen"] if key == "white" else [],
    )
P.part(
    "xlr_male",
    "XLR male socket, HOUSE",
    "socket",
    dict(
        dia=photo(21.7, "MR+B07+S_XLR", "round metal collar", 0.2),
        protrude=photo(1.5, "MR+S_XLR", "in front of the socket plate", 0.6),
    ),
    dims=dict(
        cavity_dia=photo(16.6, "MR", None, 0.4),
        cavity_depth=est(13.0, "room for the plug", 2),
        screw_offset=photo(9.9, "MR+S_XLR", "upper left and lower right, 19.8 x 19.8 mm apart", 0.2),
        pin_circle_r=photo(4.0, "MR", None, 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.3, -13], [10.85, -13], [10.85, 1.1], [10.45, 1.5], [8.3, 1.5], [8.3, -13]]),
            dict(cyl=[16.6, 0.5], at=[0, 0, -13], colour="#0c0c0d"),
        ]
        + [dict(cyl=[7.0, 5.0], at=[s * 9.9, s * 9.9, -1.0], cut=True) for s in (-1, 1)]
        + [
            dict(rz=[[0, 0], [1.2, 0], [1.2, 11.2], [0.6, 11.9], [0, 12]], at=[x, y, -12.5], colour="#d8b060", metal=True)
            for x, y in ((-4, -0.2), (4, -0.2), (0, 3.9))
        ],
        base="face of the socket plate",
        c="photo",
        src="MR+S_XLR",
        tol=0.4,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="nickel plated metal, black inside, gold pins",
    colour="#c9c7c0",
    finish="satin nickel",
    standard="xlr_male_pcb_neutrik_b",
    refs=[("MR", "both"), ("B14", "from close"), ("S_XLR", "drawing")],
    build=["Collar with an open cup and three pins."],
)
P.part(
    "xlr_female",
    "XLR female socket, MIC",
    "socket",
    dict(dia=photo(21.7, "MR+B07+S_XLR", "round metal collar", 0.2), protrude=photo(1.5, "MR+S_XLR", None, 0.6)),
    dims=dict(insert_dia=photo(16.5, "MR+B13", "black, three holes", 0.5), screw_offset=photo(9.9, "MR+S_XLR", None, 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.9, -13], [10.85, -13], [10.85, 1.1], [10.45, 1.5], [9.9, 1.5], [9.9, -13]]),
            dict(cyl=[16.5, 13.0], at=[0, 0, -13], colour="#1b1b1d"),
        ]
        + [dict(cyl=[2.6, 9.0], at=[x, y, -8.0], cut=True) for x, y in ((-4, 0.2), (4, 0.2), (0, 4.0))]
        + [dict(cyl=[7.0, 5.0], at=[s * 9.9, s * 9.9, -1.0], cut=True) for s in (-1, 1)],
        base="face of the socket plate",
        c="photo",
        src="MR+S_XLR",
        tol=0.4,
    ),
    look=dict(type="socket", style="xlr_female"),
    material="nickel plated metal, black insert",
    colour="#c9c7c0",
    finish="satin nickel",
    standard="xlr_female_pcb_neutrik_b",
    refs=[("MR", "straight"), ("B13", "from close"), ("S_XLR", "drawing")],
    build=["Collar with a black insert and three holes."],
)
P.part(
    "xlr_latch",
    "PUSH latch of the MIC socket",
    "other",
    dict(w=photo(9.0, "MR+B13", None, 0.5), hgt=photo(5.5, "MR+B13", None, 0.5), h=photo(1.5, "MR+S_XLR", None, 0.6)),
    look=dict(type="button", style="latch"),
    material="metal, nickel plated",
    colour="#d5d3cc",
    finish="polished, raised word PUSH",
    printed="PUSH, raised",
    refs=[("B13", "from close"), ("MR", "straight")],
    build=["Small curved tab above the collar."],
)
P.part(
    "ground_post",
    "Ground post with a knurled nut",
    "terminal",
    dict(dia=photo(10.0, "MR+B13", "knurled nut", 0.4), protrude=photo(15.0, "MR+MIR", None, 1.5)),
    dims=dict(bore_dia=photo(5.0, "B13", "dark hollow in the end", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[10.0, 14.6]), dict(cyl=[7.0, 0.4], at=[0, 0, 14.6]), dict(cyl=[5.0, 6], at=[0, 0, 9.5], cut=True)],
        base="face of the socket plate",
        c="photo",
        src="B13+MR",
        tol=0.8,
    ),
    look=dict(type="terminal", style="ground"),
    material="brass, nickel plated",
    colour="#c9c8c3",
    finish="bright, knurled",
    refs=[("B13", "from close"), ("MR", "all three"), ("B07", "all three")],
    build=["Knurled cylinder with a hollow end."],
)
MW, MH = 43.6, 28.6
P.part(
    "mains_module",
    "Mains module: frame with inlet",
    "socket",
    dict(
        w=photo(MW, "MR+B07", None, 0.8),
        hgt=photo(MH, "MR+B07", None, 0.8),
        protrude=photo(1.5, "MR+B14", "in front of the socket plate", 0.8),
    ),
    dims=dict(corner_r=photo(2.0, "MR", None, 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[MW, MH, 21.5], r=2.0, at=[0, 0, -20.0]),
            dict(box=[12.6, 23.0, 14], r=1.0, at=[-14.6, 0, -4.0], cut=True),
            dict(box=[11.0, 22.0, 3], r=0.5, at=[-1.2, 0, 0.0], cut=True),
            dict(box=[15.6, 25.0, 20], r=1.0, at=[13.2, 0, -16.0], cut=True),
        ],
        base="face of the socket plate",
        c="photo",
        src="MR+B14",
        tol=0.8,
    ),
    look=dict(type="socket", style="iec"),
    material="black plastic",
    colour="#161618",
    finish="satin",
    refs=[("B14", "from close"), ("MR", "straight"), ("B07", "straight")],
    build=["Frame with three wells: rocker, fuse drawer, inlet."],
    unknown=["make"],
)
P.part(
    "mains_rocker",
    "Rocker of the mains switch",
    "switch",
    dict(w=photo(11.0, "MR+B07", None, 0.5), hgt=photo(20.0, "MR+B07", None, 0.6), h=est(4.0, "leaning face", 1.0)),
    look=dict(type="switch", style="rocker"),
    material="black plastic with a green window",
    colour="#1d1d20",
    finish="satin",
    printed="white ring (off), green window at the lower end",
    light=dict(colour="#2fe05a", where="window in the lower half", off="dark green"),
    motion=dict(kind="toggle", axis="x", positions=2, turn_deg=est(12, "usual rocker", 4)),
    refs=[("MR", "straight, lit"), ("B14", "from close"), ("B07", "straight")],
    build=["Rocker with a white ring above and a green window below."],
)
P.part(
    "fuse_drawer",
    "Fuse drawer",
    "other",
    dict(
        w=photo(10.4, "MR+B07", None, 0.5), hgt=photo(21.0, "MR+B07", None, 0.6), h=est(1.5, "almost level with the frame", 0.6)
    ),
    look=dict(type="panel"),
    material="black plastic",
    colour="#1c1c1f",
    finish="satin",
    refs=[("MR", "straight"), ("B14", "from close")],
    build=["Flat drawer front with a tab at each end."],
)
P.part(
    "mains_blade",
    "Blade of the mains inlet",
    "other",
    dict(
        w=est(4.0, "std:iec_c14_switch_fuse_module; lies along x", 0.3),
        hgt=est(2.0, "std:iec_c14_switch_fuse_module", 0.3),
        h=est(14.0, "std:iec_c14_switch_fuse_module", 2),
    ),
    look=dict(type="pin"),
    material="brass, nickel plated",
    colour="#c8cacd",
    finish="bright",
    refs=[("MR", "three in the inlet"), ("B14", "from close")],
    build=["Flat blade."],
)

# ======================================================================================================== 8. PLACES: CASE
cx = r2(Wn / 2)
P.place("tray", "tray", cx, r2(Dn / 2), F, note="heights count from its underside")
P.place(
    "front_wall",
    "front_wall",
    cx,
    r2(Dn - 1.5 - T),
    r2(F + 3.0 + 57.0 / 2),
    face="front",
    parent="tray",
    note="x and z = middle of the wall",
)
P.place("roof", "roof", cx, r2(Y_PK / 2), r2(F + ZR), parent="tray")
lower_mid = (V0 + V1) / 2
P.place(
    "lower_faceplate",
    "lower_faceplate",
    cx,
    LY(lower_mid),
    r2(float(H) - 2.0),
    parent="tray",
    note="lies along the slope: its upper face is the line top_profile; z is counted at the rear edge of the unit, where that line starts",
)
P.place(
    "upper_faceplate",
    "upper_faceplate",
    None,
    None,
    -2.0,
    parent="tray",
    on="upper",
    uv=(r2(Wn / 2 - UX0), r2((TTOP - (U0 + U1) / 2) * K)),
)
P.place("strip_top", "strip_top", None, None, -1.6, parent="tray", on="upper", uv=(r2(Wn / 2 - UX0), r2(8.3 / 2)))
P.place("strip_corner", "strip_corner", cx, LY(200.6), -1.6, parent="tray", on_top=True)
P.place("strip_front", "strip_front", cx, LY(-31.5), -1.6, parent="tray", on_top=True)
RX = lambda x: r2(Wn / 2 - x * K)
RZ = lambda z: r2(F + z * K)
YP = 14.0
P.place("socket_plate", "socket_plate", cx, YP + 1.5, RZ(33.0), face="rear", parent="tray")
P.place("label_strip", "label_strip", cx, 7.0, r2(F + T), parent="tray")
P.place("type_plate", "type_plate", RX(-113.0), 1.5, RZ(112.5), face="rear", parent="roof")
for i, (x, z) in enumerate([(-157.5, 147.5), (-70.5, 147.5), (-157.5, 78.5), (-70.5, 78.5)]):
    P.place("screw_cap", f"type_plate_screw_{i + 1}", RX(x), 0.0, RZ(z), face="rear", parent="type_plate")
for i, x in enumerate((-132.0, -3.5, 126.0)):
    P.place("screw_cap", f"socket_plate_screw_{i + 1}", RX(x), YP, RZ(61.0), face="rear", parent="socket_plate")
for side, xx in (("left", 1.8), ("right", r2(Wn - 1.8))):
    for i, (Y, Z) in enumerate(SCREWS_SIDE):
        y, z = yz(Y, Z)
        P.place(
            "screw_side",
            f"{side}_screw_{i + 1}",
            xx,
            photo(r2(y), "B09+MS", "screw centre", 0.4),
            photo(r2(z), "B09+MS", "screw centre", 0.4),
            face=side,
            parent="tray",
            rot=(15, 40, 70, 5)[i],
            note="flush with the cheek",
        )
for i, (x, y) in enumerate([(30, 30), (313, 30), (30, 323), (313, 323)]):
    P.place("foot", f"foot_{i + 1}", est(x, "no picture from below", 15), est(y, "no picture from below", 15), 0.0, parent="tray")

# ======================================================================================================== 9. PLACES: CONTROLS
CH = [45.0, 130.0, 215.0, 300.0]
DX = 21.948
ROW = dict(low=44.869, mid=79.748, top=114.632, iso=167.6)
TH, T2, UO = 62.742, -38.393, -0.1
LOW = lambda x, v: (
    photo(X(x), SOLVED, "axis, from the printed scale on ten solved pictures", 0.15),
    photo(LY(v), SOLVED, "axis, in plan", 0.2),
)


def knob(t, id, sec, name, at=None, uv=None, **kw):
    q = KN[t]["q"]
    face = dict(on="upper", uv=uv) if uv else {}
    P.put(f"knob_{t}_skirt", id, at, sec, name, scale=dict(dots=0), **face, **kw)
    where = (
        (lambda part, sub, h: P.place(part, id + sub, None, None, h, on="upper", uv=uv, parent=id))
        if uv
        else (lambda part, sub, h: P.place(part, id + sub, at[0], at[1], h, on_top=True, parent=id))
    )
    where(f"knob_{t}_cap", ".cap", q["fth"])
    where(f"knob_{t}_inlay", ".inlay", round(q["inh"] - 0.5, 2))
    where("pot_nut", ".nut", 0.0)
    where("pot_shaft", ".shaft", 0.0)


for i, c in enumerate("ABCD"):
    s_, x0 = f"channel {c}", CH[i]
    knob("l", f"ch_{c.lower()}.volume", s_, f"Channel volume CH {c}", LOW(x0, 0.0), label=f"CH {c}")
    knob("s", f"ch_{c.lower()}.bass", s_, f"BASS, channel {c}", LOW(x0 - DX, ROW["low"]), label="BASS")
    knob("s", f"ch_{c.lower()}.treble", s_, f"TREBLE, channel {c}", LOW(x0 + DX, ROW["low"]), label="TREBLE")
    knob("s", f"ch_{c.lower()}.mid", s_, f"MID, channel {c}", LOW(x0, ROW["mid"]), label="MID")
    knob("s", f"ch_{c.lower()}.gain", s_, f"GAIN, channel {c}", LOW(x0 - DX, ROW["top"]), label="GAIN")
    knob("s", f"ch_{c.lower()}.send", s_, f"SEND, channel {c}", LOW(x0 + DX, ROW["top"]), label="SEND")
    P.put("led_sig", f"ch_{c.lower()}.sig", LOW(x0, 114.7), s_, f"SIG / OL light, channel {c}", label="SIG/OL")
    P.put("pfl_key", f"ch_{c.lower()}.pfl", LOW(x0, 137.7), s_, f"PFL key, channel {c}", label="PFL")
    P.place("pfl_bezel", f"ch_{c.lower()}.pfl.bezel", X(x0), LY(137.7), 0.0, on_top=True, parent=f"ch_{c.lower()}.pfl")
for x, n in ((87.5, "BASS"), (172.5, "MID"), (257.5, "TREBLE")):
    knob("l", f"iso.{n.lower()}", "isolator", f"Isolator {n}", LOW(x, ROW["iso"]), label=n)
for x, dt, n, id_ in (
    (23.05 + UO, 0, "HOUSE", "house"),
    (66.95 + UO, 0, "REC", "rec"),
    (23.05 + UO, T2, "BOOTH", "booth"),
    (278.05 + UO, 0, "RETURN", "return"),
    (321.95 + UO, 0, "PFL MIX", "pfl_mix"),
    (321.95 + UO, T2, "PHONES", "phones"),
):
    knob("s", f"main.{id_}", "main", f"{n} level" if n != "PFL MIX" else "PFL MIX", uv=UV(x, TH + dt), label=n)
for x, t, n, id_ in (
    (58.1, 24.3, "CH A input", "ch_a"),
    (75.4, 24.6, "CH B input", "ch_b"),
    (172.2, 44.1, "VU source", "vu"),
    (269.1, 24.6, "CH C input", "ch_c"),
    (286.2, 24.6, "CH D input", "ch_d"),
):
    P.put("toggle", f"switch.{id_}", None, "main", f"Toggle {n}", on="upper", uv=UV(x, t), label=n)
    P.place("toggle_nut", f"switch.{id_}.nut", None, None, 0.0, on="upper", uv=UV(x, t), parent=f"switch.{id_}")
for x, side in ((130.05, "left"), (214.25, "right")):
    uv = UV(x, 43.6)
    P.put("vu_dial", f"meter.{side}", None, "main", f"VU meter {side}", on="upper", uv=(uv[0], r2(uv[1] - 8.0)), h_seat=3.0)
    P.place("vu_body", f"meter.{side}.frame", None, None, 0.0, on="upper", uv=uv, parent=f"meter.{side}")
    P.place("vu_window", f"meter.{side}.window", None, None, 4.0, on="upper", uv=(uv[0], r2(uv[1] - 8.0)), parent=f"meter.{side}")
    P.place("vu_needle", f"meter.{side}.needle", None, None, 3.4, on="upper", uv=(uv[0], r2(uv[1] - 6.0)), parent=f"meter.{side}")
    for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        P.place(
            "vu_screw",
            f"meter.{side}.screw_{i + 1}",
            None,
            None,
            6.0,
            face="top",
            on="upper",
            uv=(r2(uv[0] + a * 22.9), r2(uv[1] + b * 23.5)),
            parent=f"meter.{side}",
        )

# ======================================================================================================== 10. PLACES: SOCKETS
P.put(
    "phones_jack",
    "front.phones",
    (photo(X(271.8), "B02+MF", None, 0.8), photo(r2(F + 33.0), "B02+MF", None, 1.0)),
    "front",
    "Headphones",
    face="front",
    wall_y=r2(Dn - 1.5),
)
P.place("jack_nut", "front.phones.nut", X(271.8), r2(Dn - 1.5), r2(F + 33.0), face="front", parent="front.phones")
rear = dict(face="rear", wall_y=YP)
P.put(
    "mains_module",
    "rear.mains",
    (photo(RX(-136.6), "MR", None, 0.8), photo(RZ(30.4), "MR", None, 0.8)),
    "rear",
    "Mains inlet with switch and fuse",
    label="MAINS AC",
    **rear,
)
P.place("mains_rocker", "rear.mains.switch", RX(-136.6 - 14.6), YP - 1.0, RZ(30.4), face="rear", parent="rear.mains")
P.place("fuse_drawer", "rear.mains.fuse", RX(-136.6 - 1.2), YP, RZ(30.4), face="rear", parent="rear.mains")
for i, (dx, dz) in enumerate(((-1.0, 7.0), (-1.0, -7.0), (3.0, 0.0))):
    P.place(
        "mains_blade",
        f"rear.mains.blade_{i + 1}",
        RX(-136.6 + 13.2 + dx),
        YP + 15.5,
        RZ(30.4 + dz),
        face="rear",
        parent="rear.mains",
    )
for i, x in enumerate((-163.0, -111.0)):
    P.place("screw_cap", f"mains_screw_{i + 1}", RX(x), YP, RZ(30.4), face="rear", parent="rear.mains")
RCA = [("rec", "REC OUT", -96.2)] + [
    (k, n, 47.9 + 18.39 * i)
    for i, (k, n) in enumerate(
        (("ln4", "LN 4"), ("ln3", "LN 3"), ("ph3", "PH 3"), ("ln2", "LN 2"), ("ph2", "PH 2"), ("ln1", "LN 1"), ("ph1", "PH 1"))
    )
]
for k, n, x in RCA:
    for ch, z, ring in (("l", 34.2, "white"), ("r", 17.0, "red")):
        P.put(
            "rca",
            f"rear.{k}_{ch}",
            (photo(RX(x), "MR+MIR", None, 0.4), photo(RZ(z), "MR+MIR", None, 0.5)),
            "rear",
            f"{n} {ch.upper()}",
            label=n,
            **rear,
        )
        P.place("rca_insert", f"rear.{k}_{ch}.insert", RX(x), YP - 12.5, RZ(z), face="rear", parent=f"rear.{k}_{ch}")
        P.place(f"rca_ring_{ring}", f"rear.{k}_{ch}.ring", RX(x), YP, RZ(z), face="rear", parent=f"rear.{k}_{ch}")
for k, n, x, z in (("house_l", "HOUSE L", -75.97, 24.7), ("house_r", "HOUSE R", -50.94, 24.7), ("mic", "MIC", 26.3, 23.6)):
    P.put(
        "xlr_female" if k == "mic" else "xlr_male",
        f"rear.{k}",
        (photo(RX(x), "MR+MIR", None, 0.4), photo(RZ(z), "MR+MIR", None, 0.5)),
        "rear",
        n,
        label=n.split()[0],
        **rear,
    )
    for i, s in enumerate((-1, 1)):
        P.place(
            "screw_cap", f"rear.{k}.screw_{i + 1}", r2(RX(x) - s * 9.9), YP, r2(RZ(z) - s * 9.9), face="rear", parent=f"rear.{k}"
        )
P.place("xlr_latch", "rear.mic.latch", RX(26.3), YP, r2(RZ(23.6) + 14.0), face="rear", parent="rear.mic")
for k, n, x in (("booth", "BOOTH", -30.1), ("return", "RETURN", -13.0), ("send", "SEND", 4.4)):
    for ch, z in (("l", 34.0), ("r", 17.4)):
        P.put(
            "jack_rear",
            f"rear.{k}_{ch}",
            (photo(RX(x), "MR+MIR", None, 0.4), photo(RZ(z), "MR+MIR", None, 0.5)),
            "rear",
            f"{n} {ch.upper()}",
            label=n,
            **rear,
        )
        P.place("jack_nut", f"rear.{k}_{ch}.nut", RX(x), YP, RZ(z), face="rear", parent=f"rear.{k}_{ch}")
for i, x in enumerate((75.5, 112.4, 149.1)):
    P.put(
        "ground_post",
        f"rear.ground_{3 - i}",
        (photo(RX(x), "MR+MIR", None, 0.6), photo(RZ(52.0), "MR+MIR", None, 0.8)),
        "rear",
        f"Ground post {3 - i}",
        label="ground sign",
        **rear,
    )

# ======================================================================================================== 11. PRINT
INK = "#1b1b1d"


def low_text(t, x, v0, v1, w, **kw):
    """a word centred on x of the lower panel between v0 (foot) and v1 (top) of its capitals"""
    P.text(t, [r2(X(x) - w / 2), LY(v1), r2(X(x) + w / 2), LY(v0)], kw.pop("src", "B11+B06"), color=INK, **kw)


def scale(x=None, v=None, uv=None, big=False, zero=0):
    """21 radial lines, 15 degrees apart, by turns long and short"""
    long_, short, r0 = (24.4, 22.0, 7.5) if big else (16.4, 14.7, 7.5)
    marks = [[a, 0.45 if a == zero else 0.3] for a in range(-150, 151, 15)]
    for odd, r1 in ((0, long_), (1, short)):
        m = [q for i, q in enumerate(marks) if i % 2 == odd]
        c = dict(centre=[X(x), LY(v)]) if uv is None else dict(centre_uv=list(uv), on="upper")
        P.print(
            "printed_ticks", None if uv is None else None, "B11+B06+B18", r0=r2(r0 * K), r1=r2(r1 * K), marks=m, color=INK, **c
        )


W_ = lambda t, h: r2(len(t) * h * 0.78)
for i, c in enumerate("ABCD"):
    x0 = CH[i]
    scale(x0, 0.0, big=True, zero=60)
    low_text(f"CH {c}", x0, -24.4, -22.0, W_("CH A", 2.4))
    for x, v, n, f0, f1 in (
        (x0 - DX, ROW["low"], "BASS", 26.6, 28.9),
        (x0 + DX, ROW["low"], "TREBLE", 26.6, 28.9),
        (x0, ROW["mid"], "MID", 61.7, 64.1),
        (x0 - DX, ROW["top"], "GAIN", 96.5, 98.9),
        (x0 + DX, ROW["top"], "SEND", 96.5, 98.9),
    ):
        scale(x, v)
        low_text(n, x, f0, f1, W_(n, 2.4))
    low_text("SIG/OL", x0, 110.0, 111.8, W_("SIG/OL", 1.8))
    low_text("PFL", x0, 127.2, 129.6, W_("PFL", 2.4))
for x, n in ((87.5, "BASS"), (172.5, "MID"), (257.5, "TREBLE")):
    scale(x, ROW["iso"], big=True)
    low_text(n, x, 143.6, 146.0, W_(n, 2.4))
P.brand([X(13.4), LY(189.5), X(32.8), LY(171.0)], "B11+B29", "maker's name on three lines in a dark field")
low_text("RDM40", 322.2, 186.4, 189.5, 15.5)
for x, dt, n in (
    (23.05 + UO, 0, "HOUSE"),
    (66.95 + UO, 0, "REC"),
    (23.05 + UO, T2, "BOOTH"),
    (278.05 + UO, 0, "RETURN"),
    (321.95 + UO, 0, "PFL MIX"),
    (321.95 + UO, T2, "PHONES"),
):
    u, v = UV(x, TH + dt)
    scale(uv=(u, v))
    w = W_(n, 2.4)
    P.text(n, None, "B24+B25+B12", on="upper", uv=[r2(u - w / 2), r2(v + 15.8), r2(u + w / 2), r2(v + 18.2)], color=INK)
for x, n in ((X(26), "MAINS AC"),):
    pass
P.brand(
    [RX(-150.9), RZ(112.2), RX(-74.5), RZ(141.7)],
    "MR+B15",
    "maker's name on the type plate: black field 76.6 x 29.5 mm with white letters",
    face="rear",
    wall_y=0.0,
)

for n, title in (
    ("01", "Front left, 8000 px"),
    ("05", "Front right, 8000 px"),
    ("02", "Front, 8000 px"),
    ("06", "Top, 8000 px"),
    ("19", "Left, 8000 px"),
    ("26", "Right, 8000 px"),
    ("HF", "Maker front, 5000 px"),
    ("IF", "Maker front left, 5000 px"),
    ("08", "Left end"),
    ("09", "Right end"),
    ("HS", "Maker left end"),
):
    P.camera_file("U" + n, f"work/cam-{n}.json", title)

# ======================================================================================================== 12. GAPS, HISTORY
P.gaps += [
    "First version of 31 December 2026: outline, controls and main sockets are measured; prints, meters, toggles and small sockets are still rough readings (see the tolerances) and are being refined.",
    "Underside: no picture found so far. Feet and bottom screws are estimates.",
    "Inside: no picture found so far.",
]
P.brief = dict(
    what="Four-channel rotary DJ mixer: a black sheet-metal wedge with two light grey aluminium faces, a gently sloping control panel and a steep upper panel with two VU meters.",
    build_order=[
        "tray with both cheeks",
        "front wall, roof with rear wall, socket plate",
        "faceplates and ribbed strips",
        "sockets, type plate, label strip",
        "meters, toggles, keys, lights",
        "nuts, shafts, skirts, caps, inlays",
        "print",
    ],
    look_for=[
        "black rim of the cheeks round both faces",
        "spun aluminium skirts with a sunburst of light",
        "white meters that turn warm orange when lit",
        "green PFL keys",
    ],
)
P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
