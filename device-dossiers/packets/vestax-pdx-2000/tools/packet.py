"""Vestax PDX-2000 (original) packet. Run: /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/vestax-pdx-2000")
P = Packet("vestax-pdx-2000", raw=RAW, kit=KIT)
M = "manual/f9f8bb20-b771-4f1d-94c7-846af9327e29.pdf"
MK = "of the PDX-2000MkII manual; the case, keys and rear panel of the original fall on it within 0.3 mm (real photos)"
P.source(
    "MT",
    M,
    page=6,
    title="PDX-2000MkII / MkII Pro owner's manual, p.5 (pdf page 6), upper drawing: true-to-scale top view",
    tag="drw",
    tol=0.3,
)
P.source(
    "MR",
    M,
    page=6,
    title="PDX-2000MkII / MkII Pro owner's manual, p.5 (pdf page 6), lower drawing: true-to-scale rear view",
    tag="drw",
    tol=0.3,
)
P.source("MS", M, page=14, title="PDX-2000MkII / MkII Pro owner's manual, specifications (pdf page 14)")
P.source(
    "M23",
    "manual/9fb8da34-dc6d-45d4-9086-00178ac92260.pdf",
    title="PDX-2300 owner's manual: sister unit with the same published size",
)


def ph(k, part, title):
    names = [q["file"] for q in P.saved if part in q["file"]]
    if len(names) != 1:
        raise SystemExit(f"{k}: {part} fits {len(names)} files")
    P.source(k, names[0], title=title, tag="photo", tol=0.5)


ph("PTOP", "179844617073435", "Used PDX-2000 (serial 2XF010272), whole top, 1200 px, camera solved")
ph("PBOT", "17984461707519", "The same unit, straight from below, camera solved")
ph("PFRONT", "17984462496905", "The same unit, front, camera solved")
ph("PREAR", "17984461707170", "The same unit, rear, camera solved")
ph("PSIDE", "17984462853466", "The same unit, right side (upper half) and left side (lower half), cameras solved")
ph("PARM", "179844620690581", "The same unit, tonearm base from behind")
ph("PSHELL", "17984461707727", "The same unit, headshell with cartridge")
ph("PLAB", "17984463209288", "The same unit, rear label and control field")
ph("PKEY", "17984461365568", "The same unit, power switch, start keys, platter edge")
ph("PPLAT", "179844624971683", "The same unit, platter without mat")
ph("M1", "d37de244", "Second used PDX-2000 (made in Japan), whole top, 1600 px, camera solved")
ph("M3", "fd4d098d", "The second unit, right half from above")
ph("M4", "25e68342", "The second unit, right side")
ph("M5", "1fef9841", "The second unit, left side")
ph("M6", "e07f5f00", "The second unit, rear recess")
ph("N1", "1798597566496206", "Third used PDX-2000 (serial 24U421095), three-quarter view, camera solved")
ph("N2", "1798597566496418", "The third unit, control field close up")
ph("N3", "1798597566496441", "The third unit, start keys close up")
ph("N4", "1798597566496458", "The third unit, power switch and hinge holder")
ph("N5", "1798597566496466", "The third unit, tonearm from the front right")
ph("N6", "1798597566496474", "The third unit, tonearm from the front left")
ph("N7", "1798597566496481", "The third unit, sockets")
ph("N8", "1798597566496488", "The third unit, label")
ph("FEET", "17980983762231", "Four feet taken off")
ph("FOOT", "17981034881370", "One foot from above")
ph("ARM", "1788830874102493", "Tonearm for PDX-2000 / PDX-3000 on its own")
ph("JACK", "179810874200838", "Stylus light jack taken out")
ph("PANEL", "17789076176600", "Rear panel taken out")
ph("MK2", "17985564743125", "PDX-2000MkII, whole top")
ph("MK2S", "mkii-06", "PDX-2000MkII, skirt and foot")
ph("MK2A", "mkii-13", "PDX-2000MkII, arm base with static balance arm")
ph("MK2P", "mkii-14", "PDX-2000MkII Pro, arm base with spring arm")
ph("CAB", "374b8dbe", "Cables sold with a used unit")

t = lambda v, how=None, tol=0.3: drw(v, "MT", (how + "; " if how else "") + "top view " + MK, tol)
r = lambda v, how=None, tol=0.3: drw(v, "MR", (how + "; " if how else "") + "rear view " + MK, tol)


def f(v, src, how=None, tol=0.5):
    return photo(v, src, how or "laid flat with the solved camera", tol)


ba = lambda v, how="bundle of seven solved photos", tol=0.4: photo(v, "M1+PTOP+N1", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(454, "MS", "MkII sheet; the drawing gives 454.0 and the original 451.8 +- 1.0 on its photos"),
    t(375.3, "outline; the sheet says 365, the photos of the original give 375.8 +- 1.1", 0.5),
    r(85.8, "top face above the desk", 0.4),
)
CX, CY = t(192.0, "platter circles"), t(177.3, "platter circles")
PX, PY = t(387.3, "arm base circles"), t(87.3, "arm base circles")
MX, MY = 227.0, 187.65
FEET = dict(
    rl=(r(40.0), f(47.0, "PSIDE+PBOT", "the two pictures give 49.5 and 44", 3)),
    rr=(r(414.0), f(47.0, "PSIDE+PBOT", "the two pictures give 50 and 45.6", 3)),
    fl=(r(40.0), f(321.0, "PSIDE+PBOT", "the two pictures give 319.3 and 322.7", 2)),
    fr=(
        r(414.0),
        f(321.0, "PSIDE+PBOT", "this foot is missing on the unit in the pictures: taken as the mirror of the front left one", 3),
    ),
)
P.identity = dict(
    brand="Vestax",
    model="PDX-2000",
    maker="Vestax Corporation",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=None,
    status="discontinued",
    naming='Show as "in the style of a direct drive scratch turntable with a straight arm"; never as the maker\'s product.',
    colours=["silver"],
    versions=[
        dict(
            name="PDX-2000 (measured here)",
            platter="all silver, 90 curved grooves on the slope, no strobe marks",
            arm="straight, static balance (weight with pressure ring 0 to 6)",
            printing="PDX-2000; fine scale -10% / +10%, ultra scale without signs",
            power="100 V, 50 W on the label",
        ),
        dict(
            name="PDX-2000MkII",
            source="MK2",
            differs="black band with bright strobe slots on the platter slope; PDX-2000MkII printed; + and - at the ultra scale, fine scale -10 / +10; 120/230 V 10 W; same case, keys, rear panel and arm base",
        ),
        dict(
            name="PDX-2000MkII Pro",
            source="MK2P",
            differs="as the MkII, but a spring arm (dynamic balance): springs and a slider at the arm base, other base with ribs (this is the arm that the manual draws)",
        ),
    ],
)
P.body(
    W,
    D,
    H,
    r(32.8, "lower edge of the skirt; the feet carry the bottom plate"),
    corner_r=t(35.0, "outer corners", 1.0),
    published=dict(
        width_mm=W,
        depth_mm=pub(365, "MS", "does not fit the drawing (375.3) nor the photos"),
        height_mm=pub(
            162, "MS", "state of the arm is not said; the unit in the pictures is 150.5 high at the arm block and weight"
        ),
        weight_kg=pub(9.5, "MS", "MkII"),
    ),
    measured=dict(
        case_lower_edge_mm=r(47.8, "the photos give 47.0"),
        skirt_lower_edge_mm=r(32.8, "the photos give 32.4"),
        platter_top_mm=r(110.8),
        overall_height_mm=f(150.5, "PSIDE", "top of the arm block with the arm height as in the pictures", 0.8),
    ),
    feet=dict(
        count=4,
        dia_mm=68.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET.values()],
        diameter_mm=68.0,
        shape="black ring with a ribbed lower half round a soft rubber bell, rubber pad below",
    ),
    engine=dict(
        body_color="#b0b2b5",
        face_color="#b0b2b5",
        top_color="#b4b6b9",
        legend_color="#1b1b1d",
        legend_dim_color="#4a4b4d",
        top_roughness=0.42,
        top_metalness=0.35,
    ),
)
SILVER = "#b4b6b9"
P.materials = [
    dict(part="case and skirt", material="moulded plastic (est)", finish="silver metallic paint, satin", color=SILVER, src="N2"),
    dict(part="platter", material="die-cast aluminium (est)", finish="silver paint, satin", color="#b9bbbe", src="PPLAT"),
    dict(
        part="bottom plate and rear panel", material="sheet steel (est)", finish="black paint, satin", color="#2b2b2d", src="PBOT"
    ),
]
P.specs = dict(
    drive="direct drive, quartz (MkII sheet)",
    speeds="33 1/3 and 45 rpm",
    fine_pitch_pct="+-10 on a 100 mm fader",
    ultra_pitch_pct="+-50 on a 45 mm fader (MkII sheet)",
    start_time_s=0.5,
    start_angle_deg=70,
    starting_torque="2.7 kg cm (MkII sheet; its feature page says 1.7)",
    wow_flutter="0.07 % WRMS",
    signal_to_noise_db=78,
    tonearm="straight, static balance on the original",
    stylus_pressure_g="0 to 7.0",
    arm_height_range_mm=9,
    stylus_light="DC 12 V, 20 mA",
    power="100 V 50/60 Hz, 50 W (label of the original)",
    weight_kg=9.5,
)
P.io = [
    dict(panel="rear", what="RCA phono output L and R", count=2),
    dict(panel="rear", what="ground terminal", count=1),
    dict(panel="rear", what="REMOTE start, mini jack", count=1),
    dict(panel="rear", what="fixed mains cord", count=1),
    dict(panel="top", what="stylus light jack", count=1),
]
P.check(
    "body width: drawing scaled on 454; the original on front and rear photos, solved with the width left free (+-1.0)",
    451.8,
    454,
    "MS",
    0.6,
)
P.check(
    "body depth: the original on front, rear and side photos, solved with the depth left free (+-1.1), against the drawing (the published 365 fits neither)",
    375.75,
    375.3,
    "MT",
    0.4,
)
P.check(
    "platter axis: centre of the round vent field in the picture from below against the top view (x)", 191.0, 192.0, "MT", 0.8
)
P.check("the same (y)", 177.3, 177.3, "MT", 0.8)
P.check("fine pitch: printed scale from -10 to +10 % against the 100 mm fader", 333.53 - 233.54, 100, "MS", 0.5)
P.check("ultra pitch: printed scale against the 45 mm fader", 391.58 - 346.61, 45, "MS", 0.5)
P.check("screw pitch of the headshell against the half inch standard", 12.7, 12.7, "PTOP", 1)
P.check("record adapter: 38 mm", 37.9, 38.0, "PFRONT", 1)
P.check("spindle top above the desk: rear drawing against the photo of the second unit", 126.8, 126.3, "MR", 1)

z = lambda v: round(float(v), 3)


def circle(cx, cy, rad, n=24):
    return [
        [round(cx + rad * math.cos(2 * math.pi * k / n), 3), round(cy + rad * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


def rrect(w, d, q, n=8, x=0, y=0):
    o = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(n + 1):
            b = math.radians(a + 90 * k / n)
            o.append([round(x + sx * (w / 2 - q) + q * math.cos(b), 3), round(y + sy * (d / 2 - q) + q * math.sin(b), 3)])
    return o


R3 = 165.5  # what stands round the platter ends at this radius


def moon(rad, n=90):
    """circle round the arm base, bitten off by the platter; relative to the arm base centre"""
    dx, dy = float(CX) - float(PX), float(CY) - float(PY)
    out, bite = [], []
    for k in range(n * 4):
        a = 2 * math.pi * k / (n * 4)
        x, y = rad * math.cos(a), rad * math.sin(a)
        (out if math.hypot(x - dx, y - dy) > R3 else bite).append((a, x, y))
    if not bite:
        return [[round(x, 3), round(y, 3)] for _, x, y in out[::4]]
    e0, e1 = [math.atan2(y - dy, x - dx) for _, x, y in (bite[0], bite[-1])]
    arc = [(dx + R3 * math.cos(e0 + (e1 - e0) * i / 12), dy + R3 * math.sin(e0 + (e1 - e0) * i / 12)) for i in range(13)]
    i0 = next(i for i, q in enumerate(out) if q[0] > bite[-1][0]) if out[-1][0] > bite[-1][0] else 0
    seq = out[i0:] + out[:i0]
    return [[round(x, 3), round(y, 3)] for _, x, y in seq[::4]] + [[round(a, 3), round(b, 3)] for a, b in arc]


# ---- case ----------------------------------------------------------------------------------------------------------------
SHOULDER = [
    [0, 0],
    [0.51, 19.2],
    [0.71, 21.48],
    [1.17, 23.69],
    [1.88, 25.79],
    [2.82, 27.78],
    [3.97, 29.64],
    [5.33, 31.35],
    [6.88, 32.89],
    [8.59, 34.25],
    [10.47, 35.41],
    [12.48, 36.35],
    [14.62, 37.06],
    [16.87, 37.51],
    [20.33, 37.88],
    [23.81, 38.0],
]


def rise(a):
    """height of the shoulder a mm inside the wall, above 47.8"""
    for (a0, z0), (a1, z1) in zip(SHOULDER, SHOULDER[1:]):
        if a0 <= a <= a1:
            return z0 + (z1 - z0) * (a - a0) / (a1 - a0)
    return 38.0


def over(y, side, end):
    """middle line of a field groove from the flat top over the shoulder and down the side wall at y"""
    o = []
    for k in range(25):
        x = 455.0 - 22 * (1 - k / 24) ** 1.5 - 1.0 if side > 0 else -1.0 + 22 * (1 - k / 24) ** 1.5 + 1.0
        r = math.hypot(x - (419 if side > 0 else 35), y - 340.3) if y > 340.3 else (x - 419 if side > 0 else 35 - x)
        a = 35 - r
        if a < 0.55:
            break
        o.append([round(x - 227, 3), round(y - 187.65, 3), round(rise(a) + 0.15, 3)])
    w = math.sqrt(34.6**2 - max(0, y - 340.3) ** 2)
    x = round((419 + w if side > 0 else 35 - w) - 227, 3)
    yy = o[-1][1]
    return o + [[x, yy, 19.6], [x, yy, round(end - 47.8, 3)]]


_r1, _r2 = over(213.5, 1, 64.9), over(353.1, 1, 64.9)
WALLS = [
    _r1[:-1] + [_r1[-1], [226.6, 152.0, 17.1], [226.2, 158.0, 17.1], _r2[-1]],
    _r2,
    over(300.45, -1, 65.5),
    over(353.15, -1, 65.5),
]
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=r(38.0, "from 47.8 to 85.8")),
    dims=dict(
        corner_r=t(35.0, tol=1.0),
        shoulder_w=r(23.8, "the top rounds down to the wall over this width"),
        shoulder_h=r(18.8),
        rear_recess_w=r(190.0, "from x 107 to 297"),
        rear_recess_top_z=r(75.8, "photo 77"),
        rear_recess_depth=f(13.9, "PREAR", "plane of the rear panel, solved with its printing", 1.7),
        wall=est(4.0, "usual moulded wall with ribs", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="47.8 above the desk",
        solids=[
            dict(inset=SHOULDER, w=454, d=375.3, r=35),
            dict(xy=rrect(414.8, 328.0, 14.0), h=10, at=[0, 3.85, 35.0], cut=True),
            dict(xy=rrect(408.0, 321.0, 11.0), h=12, at=[0, 3.85, 28.0], cut=True),
            dict(box=[440, 361, 31], r=28, at=[0, 0, -1], cut=True),
            dict(box=[190, 30, 29], r=6, at=[-25, -187.6, -1], cut=True),
            dict(cyl=[28.1, 12], at=[-195.0, 136.65, 29], cut=True),
            dict(box=[3, 13.5, 28], at=[-121.5, -178.0, 0]),
            dict(box=[3, 13.5, 28], at=[71.5, -178.0, 0]),
        ]
        + [dict(path=w, dia=1.3, cut=True) for w in WALLS],
        c="drw",
        src="MR+MT",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour=SILVER,
    finish="silver metallic paint, satin, fine sparkle",
    detail=[
        "One moulded shell: the flat top runs over a wide soft shoulder into walls that lean out by half a millimetre.",
        "The rear wall has a wide recess in which the black rung of sockets stands 14 mm further in; the recess is closed at both ends by silver cheeks.",
        "At the right rear a round platform for the tonearm stands 2 mm proud and cuts into the shoulder.",
    ],
    refs=[
        ("MT", "outline"),
        ("MR", "shoulder, walls and recess"),
        ("PFRONT", "front with the soft shoulder"),
        ("PSIDE", "both sides"),
        ("M6", "recess with its cheeks"),
    ],
    build=["Rounded box with the shoulder of the profile.", "Hollow it, cut the rear recess, add the two cheeks."],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top face of the case (cover)",
    "plate",
    dict(
        w=r(
            414.8, "the flat part of the moulded shell: from 19.6 inside the outline, where the shoulder line has dropped 0.13", 1
        ),
        d=est(
            328.0,
            "its front edge lies where the shoulder begins; the flat strip behind its rear edge is part of the case piece",
            4,
        ),
        h=est(3.0, "usual moulded wall", 1),
    ),
    dims=dict(
        corner_r=est(14.0, "follows the case", 2),
        groove_w=t(1.3, "double line round both control fields: the two edges of one groove", 0.3),
        groove_end_z=f(65.0, "PSIDE", "the grooves of both fields run over the shoulder and down the side walls to this height"),
    ),
    look=dict(type="plate"),
    material="moulded plastic (est)",
    colour=SILVER,
    finish="silver metallic paint, satin; black printing",
    detail=[
        "In truth one moulding with the case; it is a piece of its own here so that every opening can be cut.",
        "Two control fields are bordered by a shallow groove about 1.3 wide that shows as two fine dark lines: left front (keys) and right front (pitch, reverse, quartz). It runs over the shoulder: at the right it closes along the side wall at 65 above the desk, at the left both ends stop at 65.5.",
    ],
    refs=[("MT", "every opening and groove"), ("M1", "whole top"), ("N2", "right field close up"), ("N3", "left field close up")],
    build=[
        "Flat plate flush with the case.",
        "Cut one opening for every control from assembly.json.",
        "Engrave the grooves of the printing list 0.5 mm deep.",
    ],
    unknown=["whether the two fields are separate inserts"],
)


def zigzag():
    """skirt seen from above: flat facets 8.05 wide, turned in and out by turns; ridge lines at x 33.8 + 16.1 n"""
    pts, k, a = [], 0, 0.8
    xs = [33.8 + 8.05 * i for i in range(49)]
    ys = [34.0 + (375.3 - 68.0) * i / 38 for i in range(39)]

    def add(x, y, nx, ny):
        nonlocal k
        s = a if k % 2 == 0 else -a
        pts.append([round(x + nx * s - 227.0, 3), round(y + ny * s - 187.65, 3)])
        k += 1

    ins = 4.0
    q = 33.8 - ins
    for x in xs:
        add(x, ins, 0, -1)
    for i in range(1, 6):
        b = math.radians(-90 + 15 * i)
        add(420.2 + q * math.cos(b), 34.0 + q * math.sin(b), math.cos(b), math.sin(b))
    for y in ys:
        add(454 - ins, y, 1, 0)
    for i in range(1, 6):
        b = math.radians(15 * i)
        add(420.2 + q * math.cos(b), 341.3 + q * math.sin(b), math.cos(b), math.sin(b))
    for x in xs[::-1]:
        add(x, 375.3 - ins, 0, 1)
    for i in range(1, 6):
        b = math.radians(90 + 15 * i)
        add(33.8 + q * math.cos(b), 341.3 + q * math.sin(b), math.cos(b), math.sin(b))
    for y in ys[::-1]:
        add(ins, y, -1, 0)
    for i in range(1, 6):
        b = math.radians(180 + 15 * i)
        add(33.8 + q * math.cos(b), 34.0 + q * math.sin(b), math.cos(b), math.sin(b))
    return pts


P.part(
    "skirt",
    "Skirt with flutes",
    "chassis",
    dict(
        w=r(446.0, "middle of the flutes; 447 at the top, 445 below"),
        d=r(367.3, "as far inside the case as at the sides", 1),
        h=r(15.0, "from 32.8 to 47.8"),
    ),
    dims=dict(
        facet_w=r(8.05, "33 lines read"),
        flute_pitch=r(16.1),
        flute_depth=f(1.6, "PBOT", "wavy outline against the light", 0.4),
        inset_from_case=r(4.0, "3.5 at the top, 4.5 below"),
    ),
    profile=dict(
        kind="solids",
        base="32.8 above the desk",
        solids=[
            dict(xy=zigzag(), h=15.0),
            dict(box=[434, 355, 20], r=26, at=[0, 0, -1], cut=True),
            dict(box=[190, 30, 20], at=[-25, -187.6, -1], cut=True),
            dict(box=[3, 14, 15], at=[-121.5, -177.0, 0]),
            dict(box=[3, 14, 15], at=[71.5, -177.0, 0]),
        ],
        c="drw",
        src="MR+PBOT",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#aeb0b3",
    finish="as the case; neighbouring facets catch the light differently",
    refs=[
        ("MR", "facet lines"),
        ("PFRONT", "light and dark facets"),
        ("PBOT", "wavy outline"),
        ("MK2S", "close up, same on the MkII"),
    ],
    build=["Pull the outline 15 mm up.", "Open it at the rear recess."],
    unknown=["whether it is one piece with the case"],
)
VENT = (
    [(0, 0)]
    + [(15.4, 45 * k) for k in range(8)]
    + [(30.9, a) for a in (0, 30, 60, 90, 120, 150, 180, 210, 240, 330)]
    + [(46.1, a) for a in (0, 22.5, 45, 67.5, 90, 112.5, 135, 157.5, 180, 202.5, 225, 337.5)]
)
vent = (
    [(192.0 + q * math.sin(math.radians(a)) - 227, 177.3 + q * math.cos(math.radians(a)) - 187.65) for q, a in VENT]
    + [(184.0 + 12.145 * i - 227, 82.2 - 12.05 * j - 187.65) for i in range(12) for j in range(4)]
    + [(313.5 - 227, 113.2 - 187.65), (408.2 - 227, 323.6 - 187.65)]
)
_c4 = lambda x, y, a0: [
    [round(x + 28 * math.cos(math.radians(a0 + 15 * k)), 2), round(y + 28 * math.sin(math.radians(a0 + 15 * k)), 2)]
    for k in range(7)
]
BOT = (
    _c4(-188.2, -148.2, 180)
    + [[-126.3, -176.2], [-126.3, -165.3], [76.6, -165.3], [76.6, -176.2]]
    + _c4(187.8, -148.2, 270)
    + _c4(187.8, 149.2, 0)
    + _c4(-188.2, 149.2, 90)
)
P.part(
    "bottom_plate",
    "Bottom plate with motor bulge",
    "plate",
    dict(w=f(432.0, "PBOT", None, 1), d=f(353.4, "PBOT", None, 1), h=r(22.2, "from the bulge at 11.6 to the inner side", 1.5)),
    dims=dict(
        sheet=est(1.0, "usual steel sheet", 0.3),
        bulge_dia=f(141.0, "PBOT", None, 2),
        bulge_flat_dia=f(118.0, "PBOT", None, 5),
        bulge_z=r(11.6, "line under the skirt in the rear view; dark bulge at the same height in the side picture", 1.5),
        vent_dia=f(6.0, "PBOT", None, 0.4),
        vent_ring_radii_1=f(15.4, "PBOT", None, 0.4),
        vent_ring_radii_2=f(30.9, "PBOT", None, 0.4),
        vent_ring_radii_3=f(46.1, "PBOT", None, 0.5),
        vents_round_field=31,
        vents_grid=48,
        vent_grid_pitch=f(12.1, "PBOT", None, 0.2),
        notch_w=f(202.9, "PBOT", "under the rear recess", 1),
        notch_d=f(10.9, "PBOT", None, 1),
        rib_depth=est(2.0, "usual for pressed ribs", 1),
        warning_label_w=f(41.0, "PBOT", None, 1),
        warning_label_d=f(57.0, "PBOT", None, 1),
        round_label_dia=f(17.0, "PBOT", None, 1.5),
        corner_r=f(28.0, "PBOT", None, 3),
    ),
    profile=dict(
        kind="solids",
        base="11.6 above the desk",
        solids=[
            dict(xy=BOT, holes=[circle(a, b, 3.0, 12) for a, b in vent], h=1.0, at=[0, 0, 21.2]),
            dict(
                rz=[
                    [0, 0],
                    [57, 0],
                    [61, 0.9],
                    [64.5, 4],
                    [67, 10],
                    [69, 19],
                    [70.5, 21.2],
                    [69, 21.3],
                    [66, 12],
                    [63, 5],
                    [60, 2],
                    [56, 1],
                    [0, 1],
                ],
                at=[92.4 - 227, 210.6 - 187.65, 0],
            ),
        ]
        + [
            dict(inset=[[2, 0], [0, 2.0]], w=w, d=d, r=q, at=[x - 227, y - 187.65, 19.2])
            for x, y, w, d, q in (
                (226.5, 318.9, 275, 19, 9),
                (383.8, 187.6, 14.6, 229, 7),
                (296.6, 188.4, 15, 115, 7),
                (106.2, 81.0, 90, 14.4, 7),
            )
        ]
        + [
            dict(box=[41, 57, 0.1], at=[343.5 - 227, 62.5 - 187.65, 21.1], colour="#d9d9d0"),
            dict(cyl=[17.0, 0.1], at=[46 - 227, 82 - 187.65, 21.1], colour="#d9d9d4"),
        ],
        c="photo",
        src="PBOT",
        tol=1.0,
    ),
    look=dict(type="plate"),
    material="sheet steel (est)",
    colour="#2b2b2d",
    finish="black paint, satin",
    detail=[
        "Let in 7 mm inside the skirt.",
        "A round pressed bulge for the transformer or motor electronics at the front left.",
        "31 round vents in rings round the platter axis (the rings are broken at the front left where the bulge is), 48 in a grid of 12 by 4 at the rear, two single service holes.",
        "Four long pressed ribs. A white and red warning label in Japanese sits at x 323 to 364, y 34 to 91; a small round paper label at x 46, y 82.",
    ],
    refs=[("PBOT", "everything"), ("PSIDE", "bulge from the left"), ("MR", "lowest line of the bulge")],
    build=["Flat sheet with notch and holes.", "Press the bulge and the ribs."],
    unknown=["whether the ribs stand in or out"],
)
P.part(
    "bottom_screw",
    "Screw of the bottom plate",
    "screw",
    dict(dia=f(6.0, "PBOT", "11 px", 0.6), h=est(1.8, "usual pan head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [2.7, 1.1], [1.6, 1.7], [0, 1.8]]),
            dict(box=[3.4, 0.8, 1.4], at=[0, 0, 0.9], cut=True),
            dict(box=[0.8, 3.4, 1.4], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="PBOT",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3b3b3d",
    finish="black",
    refs=[("PBOT", "14 screws"), ("PLAB", "the same screw close up at the rear")],
    build=["Pan head with a cross."],
)
# ---- feet ----------------------------------------------------------------------------------------------------------------
P.part(
    "foot_ring",
    "Foot, ribbed ring",
    "foot",
    dict(dia=r(68.0), h=r(19.2, "from 3.6 to 22.8")),
    dims=dict(
        dia_bottom=r(65.0),
        dia_top=r(65.5),
        top_face_dia=r(60.0),
        inner_dia=photo(53.0, "FOOT", "inner edge against the outer dia", 2),
        ribs=photo(150, "FOOT", "ribs counted on the visible third, times three", 20),
        rib_zone_h=r(8.0, "the lower half; line at 11.6"),
    ),
    profile=dict(
        kind="solids",
        base="3.6 above the desk",
        solids=[dict(rz=[[27.5, 0], [32.5, 0], [34.0, 8.0], [32.75, 17.2], [30.3, 19.2], [26.5, 19.2], [26.5, 3.0], [27.5, 0]])]
        + [
            dict(cyl=[0.5, 7.6], at=[33.25 * math.cos(math.radians(2.4 * k)), 33.25 * math.sin(math.radians(2.4 * k)), 0.1])
            for k in range(0, 150, 1)
        ],
        c="drw",
        src="MR",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="hard plastic",
    colour="#1d1d1f",
    finish="satin black, fine upright ribs on the lower half",
    refs=[("MR", "outline"), ("FOOT", "ring from above"), ("FEET", "four feet"), ("MK2S", "on the MkII")],
    build=["Revolve the profile.", "Fine ribs on the lower half."],
)
P.part(
    "foot_bell",
    "Foot, rubber bell with bolt",
    "foot",
    dict(dia=r(54.0), h=r(30.4, "from 2.4 to 32.8")),
    dims=dict(
        bell_dia=r(33.0),
        bell_top_z=r(28.8),
        neck_dia=r(22.5),
        disc_groove_dia=f(44.0, "PBOT", "thin ring line round the pad", 1.5),
        mark_dot_dia=f(2.8, "PBOT", "white dot near the edge of the disc", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2.4 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [26.0, 0],
                    [27.0, 0.5],
                    [27.0, 1.2],
                    [26, 4],
                    [16.5, 20.4],
                    [16.3, 22.0],
                    [15.0, 24.5],
                    [12.5, 26.2],
                    [11.25, 26.4],
                    [11.25, 30.4],
                    [0, 30.4],
                ]
            ),
            dict(cyl=[2.8, 0.1], at=[17.5, 16.5, -0.1], colour="#e6e6e6"),
        ],
        c="drw",
        src="MR+FOOT",
        tol=0.8,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#242426",
    finish="matt black",
    detail=[
        "Soft: the ring hangs in it and gives way; on the photographed unit the feet lean by a few degrees.",
        "A bolt with a hex nut (about 13 mm across flats) clamps it to the bottom plate from inside.",
    ],
    refs=[("FOOT", "bell, washer and nut"), ("MR", "outline"), ("PBOT", "disc from below")],
    build=["Revolve the profile."],
    unknown=["how it is joined to the ring inside"],
)
P.part(
    "foot_pad",
    "Foot, rubber pad",
    "foot",
    dict(dia=r(41.0), h=r(2.6)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", base="desk", rz=[[0, 0], [20.2, 0], [20.5, 0.3], [20.5, 2.6], [0, 2.6]], c="drw", src="MR", tol=0.3
    ),
    material="rubber",
    colour="#4b4a4b",
    finish="matt dark grey",
    refs=[("MR", "outline"), ("PBOT", "pads from below"), ("FEET", "pads")],
    build=["Flat disc."],
)
# ---- rear ----------------------------------------------------------------------------------------------------------------
P.part(
    "hinge_holder",
    "Holder for the dust cover hinge",
    "hinge",
    dict(
        w=f(35.5, "M1+PTOP", "both holders in both pictures", 0.6),
        hgt=f(27.0, "PREAR", "from 49.5 to 76.5", 1),
        protrude=f(5.8, "M1+PTOP", "behind the rear wall", 0.6),
    ),
    dims=dict(
        slot_w=f(29.0, "M1+PTOP", None, 0.7),
        slot_d=f(3.2, "M1+PTOP", None, 0.4),
        gap_w=f(7.0, "PREAR", "notch in the outer wall", 0.6),
        gap_h=f(5.6, "PREAR", None, 0.7),
        gap_off_centre=f(4.7, "M1+PTOP", "toward the right side of the unit on both; the pictures give 4.3 to 5.3", 0.6),
        corner_r=f(4.0, "N4", None, 1),
    ),
    profile=dict(
        kind="solids",
        base="rear wall, middle; own x to the right as seen from behind",
        solids=[
            dict(xy=rrect(35.5, 27.0, 0.6), h=2.0),
            dict(box=[35.5, 27.0, 5.8], r=0.8, bevel=3.0),
            dict(box=[29.0, 26.0, 3.2], at=[0, -2.0, 1.2], cut=True),
            dict(box=[7.0, 6.0, 6], at=[-4.7, -10.7, 3.0], cut=True),
        ],
        c="photo",
        src="M1+PTOP+PREAR+N4",
        tol=0.7,
    ),
    look=dict(type="hinge"),
    material="moulded plastic (est)",
    colour=SILVER,
    finish="as the case",
    detail=[
        "A flat pocket, open at the top, for the tongue of a dust cover hinge; its outer wall has a square notch.",
        "The MkII drawing leaves it out.",
    ],
    refs=[("N4", "from above"), ("N6", "right one from the front"), ("PREAR", "both from behind"), ("M1", "both from above")],
    build=["Rounded block on the wall.", "Cut the pocket from above and the notch."],
)
P.part(
    "rear_panel",
    "Rear panel",
    "plate",
    dict(w=r(190.0), d=f(43.0, "PREAR", "from 34 to 77", 1.5), h=est(1.2, "usual sheet", 0.4)),
    dims=dict(behind_wall=f(13.9, "PREAR", None, 1.7)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[190.0, 43.0, 1.2], r=0.3), dict(box=[190, 2.0, 5.0], at=[0, 20.5, 0])],
        c="drw",
        src="MR+PREAR",
        tol=1.0,
    ),
    look=dict(type="plate"),
    material="sheet steel (est)",
    colour="#27272a",
    finish="black paint, satin; white printing",
    refs=[
        ("MR", "printing and sockets"),
        ("PREAR", "photo"),
        ("PANEL", "taken out: a black box"),
        ("N7", "sockets"),
        ("M6", "recess"),
    ],
    build=["Flat sheet with a small foot along its lower edge."],
    unknown=["depth of the box behind it"],
)
P.part(
    "panel_screw",
    "Screw of the rear panel",
    "screw",
    dict(dia=r(6.3), h=est(1.8, "usual pan head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [2.8, 1.1], [1.6, 1.7], [0, 1.8]]),
            dict(box=[3.6, 0.9, 1.4], at=[0, 0, 0.9], cut=True),
            dict(box=[0.9, 3.6, 1.4], at=[0, 0, 0.9], cut=True),
        ],
        c="drw",
        src="MR",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2f2f31",
    finish="black",
    refs=[("MR", "two screws"), ("PLAB", "close up")],
    build=["Pan head with a cross."],
)
for _n, _w, _c in (("r", "red", "#c4202a"), ("l", "white", "#e8e8e4")):
    P.part(
        f"rca_{_n}",
        f"RCA socket, {_w}",
        "socket",
        dict(dia=r(10.5), protrude=est(9.0, "usual length of a chassis RCA socket", 1.5)),
        dims=dict(sleeve_dia=est(8.3, "RCA standard", 0.1), hole_dia=est(3.3, "RCA standard", 0.2), flange_dia=r(10.5)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[0, 0], [5.25, 0], [5.25, 1.6], [4.15, 1.8], [4.15, 8.7], [3.9, 9.0], [3.5, 9.0], [3.5, 1.8], [0, 1.8]],
                    colour="#c9c9c6",
                    metal=True,
                ),
                dict(rz=[[1.65, 1.7], [3.4, 1.7], [3.4, 8.4], [1.65, 8.4], [1.65, 1.7]]),
            ],
            c="drw",
            src="MR",
            tol=0.5,
        ),
        look=dict(type="socket", style="rca"),
        material="nickel plated brass, plastic core",
        colour=_c,
        finish="bright sleeve, coloured core",
        detail=["White core = L, red core = R.", "The two sockets differ only in the colour of the core."],
        refs=[("N7", "both sockets"), ("M6", "both sockets from above"), ("MR", "places")],
        build=["Sleeve with a coloured core."],
    )
P.part(
    "gnd",
    "Ground terminal",
    "terminal",
    dict(
        dia=r(8.0, "photo 9.5 with the ribbed head", 0.8), protrude=f(9.0, "M6", "about as long as the RCA sockets beside it", 2)
    ),
    dims=dict(screw_slot=est(1.0, "cross in the end of the head", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.0, 0], [2.0, 2.5], [4.3, 2.6], [4.5, 3.0], [4.5, 8.6], [4.1, 9.0], [0, 9.0]]),
            dict(box=[3.6, 0.8, 1.4], at=[0, 0, 8.2], cut=True),
            dict(box=[0.8, 3.6, 1.4], at=[0, 0, 8.2], cut=True),
        ]
        + [
            dict(cyl=[0.5, 5.0], at=[4.5 * math.cos(math.radians(15 * k)), 4.5 * math.sin(math.radians(15 * k)), 3.2])
            for k in range(24)
        ],
        c="photo",
        src="N7+M6",
        tol=1.0,
    ),
    look=dict(type="terminal"),
    material="brass, gilt or yellow plated",
    colour="#b98d52",
    finish="bright yellow metal, ribbed",
    motion=dict(kind="rotate", axis="out of the wall"),
    refs=[("N7", "ribbed head"), ("M6", "from above"), ("MR", "place")],
    build=["Ribbed head with a cross slot on a thread."],
)
P.part(
    "remote",
    "REMOTE jack",
    "socket",
    dict(dia=r(6.2), protrude=est(0.8, "nut of a usual 3.5 mm jack", 0.5)),
    dims=dict(hole_dia=est(3.6, "3.5 mm jack", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, 0], [3.1, 0], [3.1, 0.6], [2.8, 0.8], [1.8, 0.8], [1.8, 0]]),
            dict(cyl=[3.6, 0.15], colour="#050505"),
        ],
        c="drw",
        src="MR",
        tol=0.3,
    ),
    look=dict(type="socket", style="jack 3.5"),
    material="plastic",
    colour="#1c1c1e",
    finish="black",
    refs=[("MR", "place"), ("N7", "photo"), ("PREAR", "photo")],
    build=["Short ring round a hole."],
)
P.part(
    "cord_bush",
    "Clamp of the mains cord",
    "socket",
    dict(
        w=r(19.0, "from x 107.4 to 126.5", 0.6),
        hgt=r(15.0, "from 48.3 to 63.3", 0.6),
        protrude=f(5.0, "M6", "against the cord", 2),
    ),
    dims=dict(hole_w=r(7.5, tol=1), hole_h=r(7.0, tol=1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 3.6], [1.2, 5.0]], w=19.0, d=15.0, r=4.0),
            dict(box=[8, 7, 5], r=2, at=[0, 1.5, 1.5], cut=True),
        ],
        c="drw",
        src="MR+M6",
        tol=1.0,
    ),
    look=dict(type="socket", style="cord clamp"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("M6", "clamp with cord"), ("MR", "outline"), ("PREAR", "photo")],
    build=["Rounded block with a hole."],
)
P.part(
    "mains_cord",
    "Mains cord",
    "cable",
    dict(dia=f(4.6, "M6", "flat twin cord, 6 by 3", 1), h=est(4.6, "lies on the desk", 1)),
    dims=dict(length=est(1800, "usual; not published", 500)),
    profile=dict(
        kind="path",
        dia=4.6,
        path=[[0, 4, 57], [0, -10, 56], [6, -24, 48], [14, -36, 30], [30, -46, 10], [60, -52, 2.4], [120, -60, 2.4]],
        base="desk; the point is where it leaves the clamp",
        c="photo",
        src="M6",
        tol=8,
    ),
    look=dict(type="cable"),
    material="PVC",
    colour="#141415",
    finish="satin black",
    refs=[("PANEL", "whole cord with a flat two-pin plug"), ("M6", "cord at the clamp")],
    build=["Sweep a 4.6 mm circle; shown short."],
    unknown=["length"],
)
# ---- platter -------------------------------------------------------------------------------------------------------------
pol = lambda q, a, z=None: [round(q * math.sin(math.radians(a)), 3), round(-q * math.cos(math.radians(a)), 3)] + (
    [] if z is None else [z]
)
SLOPE = [(164.0, 1.7), (151.5, 15.7)]  # radius and height of the slope above the base (90.1)
sl = lambda q: round(1.7 + (164.0 - q) * 14.0 / 12.5, 3)
GRV = [
    (163.3, 96.5),
    (163.0, 96.8),
    (162.0, 98.0),
    (161.0, 98.6),
    (160.0, 99.0),
    (158.0, 99.6),
    (156.0, 100.2),
    (154.0, 101.1),
    (153.3, 102.0),
    (153.0, 102.6),
]
GCUT = [
    (163.0, 96.6, 1.6),
    (162.5, 97.4, 1.1),
    (161.8, 98.1, 0.8),
    (161.0, 98.6, 0.6),
    (160.0, 99.0, 0.45),
    (158.0, 99.6, 0.4),
    (156.0, 100.2, 0.4),
    (154.8, 100.7, 0.5),
    (154.0, 101.1, 0.8),
    (153.2, 101.6, 1.6),
]  # the cutter rises out of the slope at both ends, so the groove runs to a point
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=r(328.0), h=r(20.7, "from 90.1 to 110.8")),
    dims=dict(
        lip_h=r(1.7),
        slope_top_dia=r(303.0),
        slope_top_z=r(105.8),
        shoulder_h=r(4.2),
        top_dia=r(290.0),
        grooves=90,
        groove_pitch_deg=f(4.0, "PTOP+M1", "period of the pattern over half the rim", 0.02),
        groove_w=f(3.0, "PTOP", None, 0.6),
        groove_depth=est(1.0, "one steep side with a dark shade, the other runs out", 0.5),
        finger_holes=4,
        finger_hole_dia=f(24.0, "PPLAT+PTOP", None, 0.7),
        finger_hole_r=f(85.5, "PPLAT+PTOP", None, 0.7),
        screw_r=t(22.5),
        screw_recess_dia=t(7.5),
        top_ring_r=f(136.5, "PPLAT", "narrow ring step in the top", 2),
    ),
    profile=dict(
        kind="solids",
        base="90.1 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 14.7],
                    [138, 14.7],
                    [138, 4],
                    [150, 0],
                    [163.6, 0],
                    [164.0, 0.4],
                    [164.0, 1.7],
                    [151.5, 15.7],
                    [151.5, 16.5],
                    [150.6, 18.2],
                    [148.6, 19.7],
                    [145.0, 20.7],
                    [138.0, 20.7],
                    [137.6, 20.3],
                    [135.4, 20.3],
                    [135.0, 20.7],
                    [0, 20.7],
                ]
            )
        ]
        + [dict(cyl=[24.0, 14], at=pol(85.5, 17.5 + 90 * k, 12), cut=True) for k in range(4)]
        + [dict(cyl=[7.5, 3], at=pol(22.5, a, 18.2), cut=True) for a in (16, 196)]
        + [dict(path=[pol(q, a + 4 * k, sl(q) + u) for q, a, u in GCUT], dia=3.0, cut=True) for k in range(90)],
        c="drw",
        src="MR+PTOP",
        tol=0.4,
    ),
    look=dict(type="turntable_platter"),
    material="die-cast aluminium (est)",
    colour="#b4b6b9",
    finish="silver paint, satin, slightly rough",
    detail=[
        "No strobe marks: the slope carries 90 S-shaped grooves instead, each 4 degrees from the next. They run from the lip up to the shoulder while they turn 6 degrees clockwise and end in points; the side toward the shoulder is steep and dark, the other bright.",
        "Four round finger holes and two countersunk screws near the spindle hold the platter on the motor.",
        "The MkII has the same body with a black band and bright strobe slots.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.33, 45]),
    refs=[
        ("MR", "outline of the slope"),
        ("PPLAT", "without mat: holes and screws"),
        ("PTOP", "grooves from above"),
        ("N3", "grooves close up"),
        ("PKEY", "grooves close up"),
        ("M1", "whole platter"),
    ],
    build=["Revolve the profile.", "Cut one groove, repeat it 90 times.", "Cut the four holes and the two screw seats."],
    unknown=["underside and hub", "depth of the grooves"],
)
P.part(
    "platter_screw",
    "Screw of the platter",
    "screw",
    dict(dia=f(6.4, "PPLAT", None, 0.8), h=est(2.0, "lies in its seat", 0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.2, 0], [3.0, 1.2], [1.6, 1.9], [0, 2.0]]),
            dict(box=[3.8, 0.9, 1.4], at=[0, 0, 1.1], cut=True),
            dict(box=[0.9, 3.8, 1.4], at=[0, 0, 1.1], cut=True),
        ],
        c="photo",
        src="PPLAT",
        tol=0.8,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#a7a7a5",
    refs=[("PPLAT", "both screws"), ("MT", "places")],
    build=["Head with a cross."],
)
P.part(
    "platter_collar",
    "Raised ring round the platter",
    "ring",
    dict(dia=t(354.6), h=r(4.32, "from 85.8 to 90.12")),
    dims=dict(inner_dia=t(331.4), step_dia=t(346.7), step_h=r(0.5), cut_dia=f(123.7, "M1+PTOP", "the arm platform cuts it", 0.8)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[165.7, -1], [177.3, -1], [177.3, 0.05], [173.35, 0.5], [165.7, 4.32], [165.7, -1]]),
            dict(cyl=[123.8, 9], at=[195.3, -90.0, -2], cut=True),
        ],
        c="drw",
        src="MR+MT",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="moulded plastic, one piece with the top (est)",
    colour=SILVER,
    finish="as the case",
    refs=[("MT", "three circles"), ("MR", "slope"), ("N3", "ring beside the keys"), ("M1", "whole ring")],
    build=["Revolve the profile, cut it where the arm platform stands."],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=f(298.3, "M1", "edge of the felt", 0.7), h=est(1.5, "usual felt mat; not visible in the pictures", 0.5)),
    dims=dict(hole_dia=est(7.5, "fits the spindle", 0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#1b1b1c",
    finish="matt felt, light grey print",
    printed=["band with PROFESSIONAL TURNTABLE", "DIRECT DRIVE SERIES", "14 dots", "maker logo (blank)"],
    refs=[("M1", "mat with its print"), ("N1", "edge"), ("MK2", "the MkII mat")],
    build=["Flat disc.", "Print: see level 26.5."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=r(7.14), h=r(15.5, "from the platter at 110.8 to 126.3")),
    profile=dict(
        kind="revolve",
        base="top of the platter",
        rz=[[0, -0.5], [3.57, -0.5], [3.57, 11.93], [3.3, 13.3], [2.52, 14.45], [1.37, 15.2], [0, 15.5]],
        c="drw",
        src="MR",
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8c8",
    finish="polished",
    refs=[("MR", "outline"), ("PPLAT", "photo"), ("M1", "photo")],
    build=["Revolve the profile."],
)
P.part(
    "ep_adapter",
    "EP record adapter",
    "other",
    dict(dia=f(37.9, "PFRONT", "standard is 38"), h=f(14.9, "PFRONT", "top at 127.2", 0.6)),
    dims=dict(
        top_dia=f(19.6, "PFRONT", None, 0.6), cylinder_h=f(4.7, "PFRONT", None, 0.8), hole_dia=est(7.2, "fits the spindle", 0.2)
    ),
    profile=dict(
        kind="revolve",
        base="top of the mat",
        rz=[[3.6, 0], [18.95, 0], [18.95, 4.7], [9.8, 14.6], [9.4, 14.9], [3.9, 14.9], [3.6, 14.5], [3.6, 0]],
        c="photo",
        src="PFRONT",
        tol=0.8,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c3c4c6",
    finish="turned",
    refs=[("PFRONT", "on the spindle"), ("PTOP", "from above"), ("MS", "named among the accessories")],
    build=["Revolve the profile."],
    unknown=["lower side"],
)
# ---- keys ----------------------------------------------------------------------------------------------------------------
P.part(
    "start_cap",
    "START/STOP button",
    "button",
    dict(dia=t(26.0), h=r(3.1, "top at 88.9")),
    dims=dict(
        opening_dia=t(28.1),
        edge_round=est(1.6, "soft edge in the close up", 0.6),
        below_face=est(6.0, "side goes down into the gap", 2),
    ),
    profile=dict(
        kind="revolve",
        base="top face; the side goes on 6 below it",
        rz=[[0, -6], [13.0, -6], [13.0, 1.5], [12.6, 2.5], [11.5, 3.05], [10, 3.1], [0, 3.1]],
        c="drw",
        src="MT+MR",
        tol=0.3,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#b6b8ba",
    finish="silver paint, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual", 0.5)),
    refs=[("N3", "close up"), ("PKEY", "close up"), ("MT", "circles"), ("MR", "height")],
    build=["Revolve the profile; a dark gap of 1 mm runs round it."],
)
P.part(
    "start_well",
    "Well under START/STOP",
    "other",
    dict(dia=t(28.1), h=est(1.0, "dark floor", 0.5)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#141416",
    finish="dark gap",
    refs=[("N3", "gap"), ("MT", "outer circle")],
    build=["Dark disc under the opening."],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(dia=t(15.0, "inner circle; opening 16"), h=f(0.8, "N1+PTOP", "its top against the top face", 0.5)),
    dims=dict(opening_dia=t(16.0), below_face=est(4.0, "as the start button", 2)),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[0, -4], [7.5, -4], [7.5, 0], [7.1, 0.4], [4, 0.75], [0, 0.8]],
        c="photo",
        src="N3",
        tol=0.5,
    ),
    look=dict(type="button", style="round domed"),
    material="plastic",
    colour="#b6b8ba",
    finish="silver paint, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("N3", "both keys"), ("PKEY", "both keys"), ("MT", "circles")],
    build=["Low dome in an opening of 16."],
)
P.part(
    "led",
    "Light",
    "led",
    dict(dia=t(2.2), h=est(0.2, "nearly flush", 0.2)),
    dims=dict(opening_dia=t(2.2)),
    profile=dict(
        kind="revolve", base="top face", rz=[[0, -2], [1.1, -2], [1.1, 0], [0.7, 0.17], [0, 0.2]], c="drw", src="MT", tol=0.2
    ),
    look=dict(type="led"),
    light=dict(colour="#ff2418", where="red dot"),
    material="clear plastic",
    colour="#b8281e",
    refs=[("MT", "four circles"), ("N3", "two lights"), ("PLAB", "two lights")],
    build=["Small dome."],
)
P.part(
    "sunk_dish",
    "Dish of the small keys",
    "bezel",
    dict(dia=t(22.0), h=est(4.5, "depth of the dish; the key stands 3.4 below the face", 1)),
    dims=dict(opening_dia=t(22.0), key_hole_dia=t(13.0)),
    profile=dict(
        kind="solids",
        base="4.5 below the top face",
        solids=[dict(rz=[[6.5, -1.5], [6.5, 0], [8.0, 0.1], [10.2, 1.6], [10.95, 4.4], [11.0, 4.5], [11.0, -1.5], [6.5, -1.5]])],
        c="photo",
        src="N2+PLAB",
        tol=1,
    ),
    look=dict(type="bezel"),
    material="moulded plastic",
    colour=SILVER,
    finish="as the case, soft edge",
    refs=[("N2", "close up"), ("MT", "circles"), ("PLAB", "close up")],
    build=["Round dish with a soft wall."],
)
P.part(
    "small_key",
    "Small key",
    "button",
    dict(dia=t(12.5), h=est(5.0, "side of the cap; only its top is visible", 1.5)),
    dims=dict(top_below_face=f(3.4, "M1+PTOP+N1", "solved height", 0.8)),
    profile=dict(
        kind="revolve",
        base="8.4 below the top face",
        rz=[[0, 0], [6.25, 0], [6.25, 4.6], [5.9, 4.95], [0, 5.0]],
        c="photo",
        src="N2",
        tol=0.8,
    ),
    look=dict(type="button", style="round, sunk"),
    material="plastic",
    colour="#b2b4b6",
    finish="silver paint, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("N2", "both"), ("PLAB", "both"), ("MT", "circles")],
    build=["Flat round key in its dish."],
)
P.part(
    "pot_dish",
    "Dish of the speed knobs",
    "bezel",
    dict(dia=t(16.0), h=est(3.0, "depth of the dish", 1)),
    dims=dict(opening_dia=t(16.0)),
    profile=dict(
        kind="solids",
        base="3 below the top face",
        solids=[dict(rz=[[0, -1], [0, 0], [5.5, 0.1], [7.4, 1.2], [7.98, 2.9], [8.0, 3.0], [8.0, -1], [0, -1]])],
        c="photo",
        src="N2",
        tol=1,
    ),
    look=dict(type="bezel"),
    material="moulded plastic",
    colour=SILVER,
    finish="as the case",
    refs=[("N2", "close up"), ("MT", "circles")],
    build=["Round dish."],
)
P.part(
    "speed_knob",
    "START / BRAKE speed knob",
    "knob",
    dict(dia=t(7.8), h=f(2.3, "M1+PTOP+N1", "top at 88.1, solved", 0.6)),
    dims=dict(total_h=est(5.2, "stands on the floor of the dish", 1), pointer_w=f(0.9, "N2", None, 0.3)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, -2.9], [3.9, -2.9], [3.9, 1.9], [3.5, 2.3], [0, 2.3]])]
        + [
            dict(cyl=[0.5, 4.4], at=[3.85 * math.cos(math.radians(20 * k)), 3.85 * math.sin(math.radians(20 * k)), -2.7])
            for k in range(18)
        ]
        + [dict(box=[0.8, 3.4, 0.1], at=[0, -2.0, 2.25], colour="#e8e8e8")],
        c="photo",
        src="N2+PLAB",
        tol=0.6,
    ),
    look=dict(type="knob", style="small, fluted"),
    material="plastic",
    colour="#1a1a1c",
    finish="matt black, light pointer line",
    motion=dict(kind="rotate", axis="z", range_deg=est(280, "usual small potentiometer", 20)),
    refs=[("N2", "both knobs"), ("PLAB", "both knobs"), ("MT", "circles")],
    build=["Small fluted knob with a pointer."],
)
# ---- faders --------------------------------------------------------------------------------------------------------------
P.part(
    "ultra_well",
    "Well of the ULTRA PITCH fader",
    "fader_slot",
    dict(w=t(72.5), d=t(14.0), h=est(1.0, "floor", 0.5)),
    dims=dict(
        opening_w=t(72.5),
        opening_d=t(14.0),
        opening_corner_r=t(6.99),
        floor_below_face=f(12.3, "M1+PTOP+N1", "floor at 73.5", 0.8),
        slot_w=f(2.6, "N2", None, 0.5),
        slot_len=t(53.0),
    ),
    profile=dict(
        kind="solids",
        base="floor less 1",
        solids=[
            dict(xy=rrect(72.5, 14.0, 6.99), h=1.0),
            dict(xy=rrect(72.5, 14.0, 6.99), holes=[rrect(71.3, 12.8, 6.39)], h=12.8),
            dict(box=[53, 2.6, 0.1], r=1.2, at=[0, 0, 0.95], colour="#080808"),
        ],
        c="drw",
        src="MT+N2",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="moulded plastic",
    colour="#9fa1a4",
    finish="silver as the case, dark in the shade",
    refs=[("N2", "close up"), ("MT", "outline"), ("N1", "depth")],
    build=["Deep oblong well with a slot in its floor."],
)
P.part(
    "ultra_cap",
    "ULTRA PITCH fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f(10.9, "N2+M1", "long side; stands across the travel", 0.5),
            d=f(6.8, "N2+M1", None, 0.5),
            h=est(12.0, "its top lies about level with the face", 2),
            color="#19191b",
            line=True,
            line_color="#e6e6e6",
        )
    ),
    dims=dict(
        top_w=f(9.5, "N2", None, 0.5),
        top_d=f(4.4, "N2", None, 0.5),
        line_w=f(8.7, "N2", None, 0.5),
        line_d=f(1.0, "N2", None, 0.3),
    ),
    profile=dict(
        kind="solids",
        base="floor of the well",
        solids=[
            dict(inset=[[0, 0], [0, 2.0], [0.9, 5], [1.2, 11.2], [1.7, 12.0]], w=10.9, d=6.8, r=3.3),
            dict(box=[7.6, 1.0, 0.1], at=[0, 0, 11.95], colour="#e6e6e6"),
        ],
        c="photo",
        src="N2",
        tol=1.0,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#19191b",
    finish="satin black, light line across",
    motion=dict(kind="slide", axis="x", travel_mm=pub(45, "MS")),
    refs=[("N2", "close up"), ("N1", "from the side"), ("M1", "from above")],
    build=[
        "Oval cap that narrows upward, light line along its long side.",
        "Drawn like a channel fader cap (long side along x); the control is horizontal, so it is turned 90 degrees and stands across the travel.",
    ],
)
P.part(
    "fine_slot",
    "Slot of the FINE PITCH fader",
    "fader_slot",
    dict(w=t(3.0), d=t(107.0), h=est(1.0, "dark floor", 0.5)),
    dims=dict(opening_w=t(3.0), opening_d=t(107.0)),
    profile=dict(kind="solids", solids=[dict(box=[8, 112, 1])], c="est", src="MT", tol=1),
    look=dict(type="plate"),
    material="felt or plastic lips inside",
    colour="#0c0c0d",
    refs=[("MT", "outline"), ("N2", "photo"), ("PTOP", "photo")],
    build=["Dark strip under the slot."],
)
FLK = [
    [-8.45, 0.3],
    [8.45, 0.3],
    [8.45, 2.8],
    [6.4, 4.2],
    [4.6, 7.0],
    [3.7, 10.5],
    [3.5, 12.9],
    [3.1, 13.3],
    [-3.1, 13.3],
    [-3.5, 12.9],
    [-3.7, 10.5],
    [-4.6, 7.0],
    [-6.4, 4.2],
    [-8.45, 2.8],
]
P.part(
    "fine_cap",
    "FINE PITCH fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f(17.2, "N2+M1+PTOP", None, 0.4),
            d=f(16.9, "N2+M1+PTOP", None, 0.4),
            h=f(13.3, "N1+PSIDE", "top at 99.1", 1),
            color="#b4b6b8",
            line=True,
            line_color="#161617",
        )
    ),
    dims=dict(
        top_w=f(15.7, "N2", None, 0.4),
        top_d=f(7.0, "N2", None, 0.4),
        lip_h=f(2.5, "N2", None, 0.6),
        line_w=f(1.0, "N2", None, 0.3),
        gap_to_face=est(0.3, "runs free", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(side=FLK, w=17.2), dict(box=[17.3, 1.0, 0.1], at=[0, 0, 13.25], colour="#161617")],
        c="photo",
        src="N2+N1",
        tol=0.7,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#b4b6b8",
    finish="silver paint, satin; black line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=pub(100, "MS")),
    refs=[("N2", "close up"), ("M3", "close up"), ("PLAB", "from the front"), ("N1", "side")],
    build=["Side outline with hollow flanks, 17.2 wide.", "Black line over the ridge."],
)
# ---- power, light jack, stand --------------------------------------------------------------------------------------------
P.part(
    "power_disc",
    "Black disc of the power switch",
    "plate",
    dict(dia=f(38.7, "M1+PTOP+N4", None, 0.5), h=est(0.4, "flush sticker or insert", 0.3)),
    dims=dict(opening_w=f(22.0, "N4", None, 0.6), opening_d=f(22.0, "N4", None, 0.6), opening_corner_r=f(2.0, "N4", None, 0.5)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(xy=circle(0, 0, 19.35, 72), holes=[rrect(22.0, 22.0, 2.0)], h=0.25, at=[0, 0, 0])],
        c="photo",
        src="N4",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#161618",
    finish="satin black, white lettering",
    printed=["POWER", "OFF", "ON"],
    refs=[("N4", "close up"), ("PKEY", "close up"), ("MT", "circle")],
    build=["Flat ring with a square hole."],
)
P.part(
    "power_frame",
    "Frame and well of the power switch",
    "bezel",
    dict(w=f(24.0, "N4", None, 0.5), d=f(24.0, "N4", None, 0.5), h=est(8.0, "the switch lies about 6 below the face", 2)),
    profile=dict(
        kind="solids",
        base="7.6 below the top face",
        solids=[
            dict(xy=rrect(21.98, 21.98, 1.99), holes=[rrect(20.4, 20.4, 1.2)], h=7.7),
            dict(xy=rrect(24.0, 24.0, 2.5), holes=[rrect(21.6, 21.6, 1.8)], h=0.25, at=[0, 0, 7.8]),
            dict(xy=rrect(21.98, 21.98, 1.99), h=1.0),
        ],
        c="photo",
        src="N4",
        tol=1,
    ),
    look=dict(type="bezel"),
    material="moulded plastic",
    colour="#b2b4b6",
    finish="silver as the case",
    refs=[("N4", "close up"), ("PKEY", "close up")],
    build=["Square frame, silver, with a well behind it."],
)
P.part(
    "power_rocker",
    "POWER rocker",
    "switch",
    dict(w=f(20.7, "N4", "bezel of the switch", 0.5), d=f(14.3, "N4", None, 0.5), h=est(4.0, "bezel 1.5 and rocker", 1.5)),
    dims=dict(rocker_w=f(14.8, "N4", None, 0.5), rocker_d=f(9.3, "N4", None, 0.5), dot_dia=f(1.5, "N4", None, 0.4)),
    profile=dict(
        kind="solids",
        base="6.6 below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.4, 1.6]], w=20.7, d=14.3, r=0.6),
            dict(pts=[[-7.4, 0], [7.4, 0], [7.4, 2.2], [0, 2.7], [-7.4, 4.6]], d=9.3),
            dict(cyl=[1.5, 0.1], at=[4.6, 0, 2.38], colour="#e6e6e6"),
        ],
        c="photo",
        src="N4",
        tol=1,
    ),
    look=dict(type="switch", style="rocker"),
    material="plastic",
    colour="#121213",
    finish="satin black, white dot on the ON side",
    motion=dict(kind="tilt", axis="y", range_deg=est(14, "usual rocker", 4)),
    refs=[("N4", "close up"), ("PKEY", "close up"), ("M1", "place")],
    build=["Bezel, rocker leaning to one side, white dot."],
)
P.part(
    "light_jack",
    "Jack for the stylus light (RCA type)",
    "socket",
    dict(dia=f(8.8, "PFRONT+PSIDE", "foot of the sleeve; the drawing has 9.0", 0.5), h=r(12.8, "top at 98.6")),
    dims=dict(
        sleeve_top_dia=t(8.3, "photos give 7.9"),
        face_dia=r(6.9),
        step_z=f(6.9, "PFRONT", "ring line above the face", 0.6),
        hole_dia=f(3.95, "JACK+PTOP", None, 0.3),
        boss_dia=t(22.0),
        boss_top_dia=f(18.7, "PTOP", None, 0.8),
        boss_h=f(3.3, "PSIDE+PFRONT", None, 0.6),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, -1], [11.6, -1], [11.6, 0], [11.0, 0.3], [10.4, 1.4], [9.9, 2.6], [9.3, 3.2], [8.6, 3.35], [0, 3.35]]),
            dict(
                rz=[
                    [0, 3],
                    [4.4, 3],
                    [4.4, 6.7],
                    [4.4, 6.9],
                    [4.15, 7.0],
                    [4.15, 7.2],
                    [4.05, 12.2],
                    [3.5, 12.8],
                    [3.2, 12.8],
                    [3.2, 12.4],
                    [0, 12.4],
                ],
                colour="#a9a59a",
                metal=True,
            ),
            dict(rz=[[1.97, 5], [3.25, 5], [3.25, 12.75], [2.2, 12.75], [1.97, 12.4], [1.97, 5]], colour="#e4dfc9"),
            dict(cyl=[3.94, 0.4], at=[0, 0, 12.1], colour="#0b0b0b"),
        ],
        c="photo",
        src="PFRONT+PSIDE+PTOP+JACK",
        tol=0.6,
    ),
    look=dict(type="socket", style="rca on a round boss"),
    material="nickel plated sleeve with a cream plastic core; the boss is part of the moulded top",
    colour="#b4b6b9",
    finish="satin sleeve, silver boss",
    detail=[
        "An RCA type socket that stands upright on a raised round boss; a small mast lamp (supplied, DC 12 V 20 mA) plugs in here."
    ],
    refs=[
        ("JACK", "taken out"),
        ("PTOP", "from above"),
        ("PFRONT", "sleeve and boss"),
        ("PSIDE", "height of the boss"),
        ("N1", "cream core"),
        ("MT", "circles"),
    ],
    build=["Low round boss, sleeve with a ring line, cream core with a hole."],
)
P.part(
    "headshell_stand",
    "Headshell stand",
    "other",
    dict(dia=t(15.0), h=est(0.2, "flush ring", 0.2)),
    dims=dict(opening_dia=t(8.0), slot_w=t(3.0), depth=est(18.0, "a headshell plug goes in", 6)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[4.0, 0], [7.5, 0], [7.4, 0.15], [4.2, 0.2], [4.0, 0]]),
            dict(cyl=[8.0, 0.5], at=[0, 0, -5], colour="#060606"),
            dict(box=[3.0, 13.0, 0.25], r=1.4, colour="#0a0a0a"),
        ],
        c="drw",
        src="MT",
        tol=0.4,
    ),
    look=dict(type="headshell_stand"),
    material="opening in the top",
    colour="#a4a6a8",
    finish="ring line in the silver top, dark hole",
    refs=[("MT", "circle with two slots"), ("PTOP", "photo"), ("M1", "photo")],
    build=["Hole of 8 with a slot front and rear, ring line round it."],
    unknown=["depth"],
)
# ---- tonearm: rest state of the first unit (arm raised, weight as set by its owner) --------------------------------------
VX, VY, VZ = -0.0225, 1.0, -0.051
NV = math.sqrt(VX**2 + VY**2 + VZ**2)
V = [VX / NV, VY / NV, VZ / NV]
R_ = [-q for q in V]
AZ = 133.0


def arm(y, up=0.0, side=0.0):
    s = y - 87.3
    return round(387.3 + VX * s + side, 3), round(y, 3), round(AZ + VZ * s + up, 3)


YAW = 1.29
ap = lambda v, how=None, tol=0.6: f(v, "PTOP+PSIDE+PFRONT", how, tol)
P.part(
    "arm_platform",
    "Raised platform for the tonearm",
    "plate",
    dict(dia=t(123.7), h=r(2.0, "from the top face at 85.8 to its rim at 87.8")),
    dims=dict(
        cut_r=t(165.5, "the platter side ends on this radius round the platter axis"),
        side_bottom_z=f(72.0, "PSIDE", "its round wall runs down into the right shoulder to this height", 2),
    ),
    profile=dict(
        kind="solids",
        base="71.8 above the desk",
        solids=[dict(xy=moon(61.85), h=15.6, at=[0, 0, 0]), dict(xy=moon(61.2), h=0.4, at=[0, 0, 15.6])],
        c="drw",
        src="MT+MR+PSIDE",
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="moulded plastic, one piece with the case (est)",
    colour=SILVER,
    finish="as the case",
    refs=[("MT", "circle"), ("M4", "where it meets the shoulder"), ("PSIDE", "from the right"), ("N5", "close up")],
    build=["Disc cut by the circle of the platter; it runs into the shoulder on the right."],
)
P.part(
    "arm_plate",
    "Metal ring round the arm base",
    "plate",
    dict(dia=t(117.4), h=f(1.7, "PSIDE", "top at 87.9, a little proud of the platform", 0.6)),
    dims=dict(inner_dia=t(92.0), cut_r=t(165.5)),
    profile=dict(
        kind="solids",
        base="86.2 above the desk",
        solids=[dict(xy=moon(58.7), h=1.7), dict(cyl=[92.0, 4], at=[0, 0, 1.2], cut=True)],
        c="drw",
        src="MT+PTOP",
        tol=0.6,
    ),
    look=dict(type="plate", metal=True),
    material="steel or aluminium",
    colour="#c6c5c4",
    finish="polished",
    refs=[("MT", "circles"), ("PARM", "close up"), ("N5", "close up"), ("PTOP", "from above")],
    build=["Ring cut by the circle of the platter."],
)
P.part(
    "arm_plate_screw",
    "Screw of the arm ring",
    "screw",
    dict(dia=t(6.3), h=f(1.0, "PSIDE+PREAR", "heads end at 88.8, solved", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [2.7, 0.6], [1.6, 0.95], [0, 1.0]]),
            dict(box=[3.6, 0.9, 0.7], at=[0, 0, 0.5], cut=True),
            dict(box=[0.9, 3.6, 0.7], at=[0, 0, 0.5], cut=True),
        ],
        c="photo",
        src="PARM+N5",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3a3b",
    finish="black",
    refs=[("MT", "six screws"), ("PARM", "close up"), ("N5", "close up")],
    build=["Low head with a cross."],
)
CA = [[-7.3, -50], [-7.3, -7.3], [-27.3, -5.3], [-31, -1], [-43.3, 4.7], [-55, 6], [-55, -50]]
CC = [[-6.3, 50], [-6.3, 26], [-4.5, 23.5], [-1, 22.0], [14.7, 21.7], [20, 18.6], [27, 18.1], [32, 22], [50, 28], [50, 50]]
P.part(
    "arm_base",
    "Height ring and arm base",
    "other",
    dict(dia=ap(87.0, None, 0.8), h=ap(11.2, "from 88.0 to 99.2", 0.8)),
    dims=dict(
        top_dia=ap(85.0, None, 1),
        teeth=est(120, "fine edge knurl, not countable in the pictures", 40),
        cut_floor_z=ap(89.5, None, 1),
        slot_right_w=ap(7.0),
        notch_w=ap(6.0),
        thread_range=pub(9, "MS", "arm height adjustment range"),
    ),
    profile=dict(
        kind="solids",
        base="88.0 above the desk",
        solids=[dict(rz=[[0, 0], [43.0, 0], [43.5, 0.5], [43.5, 9.6], [42.5, 11.0], [41, 11.2], [15.0, 11.7], [0, 11.7]])]
        + [
            dict(cyl=[0.9, 8.8], at=[43.4 * math.cos(math.radians(3 * k)), 43.4 * math.sin(math.radians(3 * k)), 0.6])
            for k in range(120)
        ]
        + [
            dict(xy=CA, h=14, at=[0, 0, 1.5], cut=True),
            dict(cyl=[12.0, 14], at=[-35.3, 1.7, 1.5], cut=True),
            dict(box=[45, 7, 14], at=[39.2, -0.8, 1.5], cut=True),
            dict(xy=CC, h=14, at=[0, 0, 1.5], cut=True),
            dict(cyl=[16.0, 14], at=[24.7, 25.7, 1.5], cut=True),
            dict(box=[6, 9, 14], at=[15.7, -41, 1.5], cut=True),
        ],
        c="photo",
        src="PTOP+PARM+N5+N6",
        tol=1.0,
    ),
    look=dict(type="arm_height_ring"),
    material="plastic or painted metal",
    colour="#1c1c1e",
    finish="satin black, knurled edge",
    detail=[
        "One round black body with three large steps cut into it (rear left, front right, a slot to the right) down to a floor; round pan head screws lie in two of the corners.",
        "The thumb screw at the rear left locks the height.",
    ],
    motion=dict(kind="rotate", axis="z", travel_mm=pub(9, "MS")),
    refs=[
        ("PARM", "from behind"),
        ("N5", "from the front right"),
        ("N6", "from the front left"),
        ("PTOP", "from above"),
        ("MK2A", "the same base on a MkII"),
        ("ARM", "taken off"),
    ],
    build=["Revolve the profile, knurl the edge.", "Cut the three steps and the notch."],
    unknown=["thread and lower half below the ring", "whether ring and cut body turn together"],
)
P.part(
    "arm_base_screw",
    "Screw in the arm base",
    "screw",
    dict(dia=f(9.0, "N5+PTOP", None, 1.2), h=est(2.6, "round head", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.5, 0], [4.3, 1.0], [3.0, 2.2], [1.5, 2.6], [0, 2.6]]),
            dict(box=[5, 1.1, 1.8], at=[0, 0, 1.3], cut=True),
            dict(box=[1.1, 5, 1.8], at=[0, 0, 1.3], cut=True),
        ],
        c="photo",
        src="N5",
        tol=1,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#232325",
    finish="black",
    refs=[("N5", "front right one"), ("PTOP", "both")],
    build=["Round head with a cross."],
)
P.part(
    "height_lock",
    "Thumb screw for the arm height",
    "screw",
    dict(dia=ap(10.4, None, 0.6), h=ap(27.7, "whole length", 1)),
    dims=dict(
        head_len=ap(11.3, None, 0.8), shank_dia=ap(4.2, None, 0.5), axis_z=ap(95.0, None, 1), slot_w=est(1.2, "coin slot", 0.4)
    ),
    profile=dict(
        kind="solids",
        base="inner end; runs outward",
        solids=[dict(rz=[[0, 0], [2.1, 0], [2.1, 16.4], [4.7, 16.5], [5.2, 17.0], [5.2, 27.2], [4.7, 27.7], [0, 27.7]])]
        + [
            dict(cyl=[0.6, 9.8], at=[5.1 * math.cos(math.radians(12 * k)), 5.1 * math.sin(math.radians(12 * k)), 17.2])
            for k in range(30)
        ]
        + [dict(box=[12, 1.2, 1.5], at=[0, 0, 26.6], cut=True)],
        c="photo",
        src="PTOP+N6",
        tol=1,
    ),
    look=dict(type="tonearm_lock", metal=True),
    material="steel, nickel plated",
    colour="#c3c1bd",
    finish="bright, knurled",
    motion=dict(kind="rotate", axis="its own"),
    refs=[("PARM", "close up"), ("N6", "close up"), ("PTOP", "from above")],
    build=["Revolve the profile, knurl the head, slot in its end."],
)
P.part(
    "arm_column",
    "Column of the arm",
    "other",
    dict(dia=ap(16.2, None, 0.8), h=ap(8.7, "visible from 99.7 to 108.3", 1)),
    look=dict(type="tonearm", metal=True),
    material="steel, chrome plated",
    colour="#cfcfd0",
    finish="polished",
    refs=[("N5", "between base and collar"), ("PSIDE", "from the side"), ("ARM", "taken off")],
    build=["Cylinder."],
)
P.part(
    "arm_collar",
    "Collars under the bearing block",
    "other",
    dict(dia=ap(30.2, None, 0.8), h=ap(12.2, "from 108.4 to 120.6", 0.8)),
    dims=dict(lower_dia=ap(28.2, None, 0.8), lower_h=ap(6.0, None, 0.8), set_screw_dia=ap(3.0, None, 0.6)),
    profile=dict(
        kind="solids",
        base="108.4 above the desk",
        solids=[dict(rz=[[0, 0], [13.7, 0], [14.1, 0.4], [14.1, 5.8], [14.5, 6.0], [15.1, 6.2], [15.1, 12.2], [0, 12.2]])]
        + [
            dict(
                cyl=[3.0, 6],
                at=[10.5 * math.sin(math.radians(a)), -10.5 * math.cos(math.radians(a)), 3.6],
                axis=[math.sin(math.radians(a)), -math.cos(math.radians(a)), 0],
                cut=True,
            )
            for a in (120, 326)
        ],
        c="photo",
        src="PSIDE+PFRONT+PARM",
        tol=1,
    ),
    look=dict(type="tonearm"),
    material="metal",
    colour="#212124",
    finish="satin black",
    refs=[("PARM", "close up"), ("N5", "close up"), ("PSIDE", "from the side")],
    build=["Two rings; two holes with set screws in the lower one."],
)
HALF = [(0, 15.5), (5.8, 14.9), (11, 13.3), (18.5, 6.9), (19.9, -0.2), (18.5, -7.1), (12.2, -14.1)]
BLK = [[-x, round(0.955 * (h + 15.5), 2)] for x, h in HALF[::-1]] + [[x, round(0.955 * (h + 15.5), 2)] for x, h in HALF[1:]]
P.part(
    "gimbal_block",
    "Bearing block",
    "other",
    dict(w=ap(39.8, "widest place", 0.8), d=ap(26.4, "from y 73.7 to 100.1", 0.8), h=ap(29.6, "from 120.6 to 150.2", 0.8)),
    dims=dict(bore_dia=ap(24.0, "dark mouth at the front", 1), side_recess_dia=ap(7.0, None, 1)),
    profile=dict(
        kind="solids",
        base="120.6 above the desk",
        solids=[
            dict(pts=[[-12.2, 0.1], [-10, 0], [10, 0], [12.2, 0.1]] + BLK[::-1][1:-1], d=26.4, round=0.8),
            dict(cyl=[24.0, 14], at=[0, 0.4, 13.0], axis=[0, 1, 0], cut=True),
            dict(cyl=[16.0, 14], at=[0, 0.4, 13.4], axis=[0, -1, 0], cut=True),
            dict(cyl=[7.0, 3], at=[18.0, 0.1, 15.7], axis=[1, 0, 0], cut=True),
            dict(cyl=[7.0, 3], at=[-18.0, 0.1, 15.7], axis=[-1, 0, 0], cut=True),
        ],
        c="photo",
        src="PFRONT+PREAR+PSIDE+PTOP",
        tol=1,
    ),
    look=dict(type="tonearm"),
    material="metal",
    colour="#25252a",
    finish="satin black, slightly rough paint",
    detail=[
        "A block with a rounded roof and facets on both sides; the arm hangs inside on a gimbal that is only visible as a dark mouth at the front."
    ],
    refs=[
        ("N5", "front right"),
        ("N6", "front left"),
        ("PARM", "rear"),
        ("PFRONT", "outline from the front"),
        ("ARM", "taken off"),
    ],
    build=["Pull the front outline 26.4 deep.", "Bore from the front and rear, screw seats at both sides."],
    unknown=["gimbal inside"],
)
P.part(
    "gimbal_screw",
    "Bearing screw",
    "screw",
    dict(dia=ap(5.5, None, 1), h=est(2.0, "lies in its seat", 0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.5, 2.0], bevel=0.3), dict(box=[4.4, 0.8, 1], at=[0, 0, 1.2], cut=True)],
        c="photo",
        src="N5+N6",
        tol=1,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3a3e",
    finish="dark",
    refs=[("N5", "right side"), ("N6", "left side"), ("PSIDE", "from the side")],
    build=["Slotted pin with lock nut, simplified."],
)
P.part(
    "arm_neck",
    "Neck of the arm",
    "other",
    dict(dia=ap(17.6, "at the bearing", 0.8), h=ap(16.5, "length on its upper side", 0.8)),
    dims=dict(front_dia=ap(13.2, None, 0.6), end_slant_deg=ap(31.0, "its front end is cut on a slant, longer above", 5)),
    profile=dict(
        kind="solids",
        base="mouth of the block; runs to the player",
        solids=[
            dict(rz=[[0, -6], [8.8, -6], [8.8, 0], [6.6, 16.5], [0, 16.5]]),
            dict(box=[30, 30, 12], at=[0, 0, 12.5], axis=[0, 0.518, 0.855], cut=True),
        ],
        c="photo",
        src="N5+PSIDE",
        tol=1,
    ),
    look=dict(type="tonearm"),
    material="metal",
    colour="#26262a",
    finish="satin black",
    refs=[("N5", "close up"), ("N6", "close up"), ("PTOP", "front edge from above")],
    build=["Taper, cut its end on a slant."],
)
P.part(
    "arm_tube",
    "Arm tube, straight",
    "other",
    dict(dia=ap(10.5, None, 0.4), h=ap(125.0, "from inside the neck to the lock nut", 1)),
    look=dict(type="tonearm"),
    profile=dict(kind="revolve", rz=[[0, 0], [5.25, 0], [5.25, 125.0], [0, 125.0]], c="photo", src="PTOP+PSIDE", tol=0.4),
    material="aluminium tube (est)",
    colour="#2a2b30",
    finish="satin black, long soft highlight",
    refs=[("PTOP", "both edges"), ("N5", "highlight"), ("ARM", "whole")],
    build=["Cylinder."],
)
P.part(
    "rear_shaft",
    "Shaft of the balance weight",
    "other",
    dict(dia=ap(12.3, None, 0.5), h=ap(55.0, "from the block to y 23.4", 1)),
    dims=dict(bore_dia=ap(8.0, None, 0.8)),
    profile=dict(
        kind="revolve",
        base="inside the block; runs to the rear",
        rz=[[0, 0], [6.15, 0], [6.15, 54.4], [5.6, 55.0], [4.0, 55.0], [4.0, 46], [0, 46]],
        c="photo",
        src="PTOP+PREAR",
        tol=0.6,
    ),
    look=dict(type="tonearm"),
    material="aluminium (est)",
    colour="#2a2b30",
    finish="satin black, white line along its top",
    refs=[("PARM", "open end"), ("PTOP", "from above"), ("PSIDE", "from the side")],
    build=["Tube."],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=ap(31.6, None, 0.5), h=ap(27.2, "length along the arm", 0.8)),
    dims=dict(rear_chamfer=ap(5.5, None, 1)),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[
            [6.2, 3],
            [13.4, 3],
            [13.6, 0],
            [13.8, 0],
            [15.8, 2.0],
            [15.8, 21.7],
            [10.4, 27.2],
            [7.0, 27.2],
            [6.3, 25.5],
            [6.2, 3],
        ],
        c="photo",
        src="PSIDE+PTOP+PREAR",
        tol=0.8,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#29292d",
    finish="satin black",
    motion=dict(kind="rotate", axis="along the arm", travel_mm=est(20, "free length of the shaft", 6)),
    refs=[("PARM", "close up"), ("PSIDE", "side"), ("N5", "photo"), ("ARM", "taken off")],
    build=["Revolve the profile: long cone at the rear."],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "ring",
    dict(dia=ap(26.2, None, 0.6), h=ap(5.5, "length along the arm", 0.7)),
    dims=dict(marks="0 to 6 with a line each, on its front face"),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[6.2, 0], [12.6, 0], [13.1, 0.5], [13.1, 5.5], [6.2, 5.5], [6.2, 0]],
        c="photo",
        src="PSIDE+PTOP",
        tol=0.8,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#222225",
    finish="satin black, white figures",
    printed=["0 1 2 3 4 5 6 round the front face"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=360),
    refs=[("N5", "figures"), ("PTOP", "white marks"), ("PSIDE", "side")],
    build=["Ring; figures on the face toward the player."],
)
P.part(
    "locking_nut",
    "Lock nut of the headshell",
    "ring",
    dict(dia=ap(14.3, None, 0.5), h=ap(16.0, "nut 13.9 and washer 2.1", 0.8)),
    dims=dict(flutes=ap(10, "counted on the visible half, times two", 2), washer_dia=ap(11.0, None, 1)),
    profile=dict(
        kind="solids",
        base="end of the tube; runs to the shell",
        solids=[dict(rz=[[0, 0], [6.6, 0], [7.15, 0.6], [7.15, 13.3], [6.6, 13.9], [0, 13.9]])]
        + [
            dict(cyl=[2.4, 11.5], at=[7.9 * math.cos(math.radians(36 * k)), 7.9 * math.sin(math.radians(36 * k)), 1.8], cut=True)
            for k in range(10)
        ]
        + [dict(cyl=[11.0, 2.1], at=[0, 0, 13.9], colour="#d9d4c4")],
        c="photo",
        src="PSHELL+PTOP",
        tol=0.7,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#29292d",
    finish="satin black, light washer",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("PSHELL", "close up"), ("PTOP", "from above"), ("M3", "photo")],
    build=["Fluted cylinder with a light washer."],
)
SL = [(-2.9, 10.8), (4.2, 11.0), (0.6, 18.0), (-3.1, 24.5), (4.0, 24.5)]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=ap(20.5, "front half", 0.5),
        d=ap(56.0, "from y 234 to 289.5", 0.8),
        h=ap(16.1, "from the rear tab at 118.5 to the top at 134.6", 1),
    ),
    dims=dict(
        rear_w=ap(15.4, None, 0.5),
        plate_t=ap(2.6, None, 0.6),
        slot_w=ap(2.7),
        slot_len=ap(5.3),
        screw_slot_w=ap(2.6),
        screw_slot_len=ap(12.0),
        screw_pitch=ap(12.7, "half inch standard", 0.2),
        step_y=ap(29.0, None, 0.6),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate at its rear end",
        solids=[
            dict(
                xy=[
                    [-7.2, 0],
                    [8.2, 0],
                    [8.2, 27.5],
                    [10.2, 30.5],
                    [10.2, 50.5],
                    [6.5, 55.5],
                    [-6.5, 55.5],
                    [-10.3, 50.5],
                    [-10.3, 30.5],
                    [-7.2, 28],
                ],
                h=2.6,
                round=0.4,
            )
        ]
        + [dict(xy=rrect(2.7, 5.3, 1.3), h=9, at=[a, b, -3], cut=True) for a, b in SL]
        + [dict(xy=rrect(2.6, 12.0, 1.28), h=9, at=[a, 39.0, -3], cut=True) for a in (-6.35, 6.35)]
        + [
            dict(
                pts=[
                    [-7.2, 0],
                    [-7.2, -6.0],
                    [-6.2, -9.9],
                    [-3.6, -12.7],
                    [0, -13.5],
                    [3.6, -12.7],
                    [6.2, -9.7],
                    [7.2, -6.0],
                    [7.2, 0],
                ],
                d=2.4,
                at=[0.4, 1.2, 0],
            )
        ],
        c="photo",
        src="PTOP+PSHELL+PSIDE",
        tol=0.8,
    ),
    look=dict(type="headshell"),
    material="metal",
    colour="#232326",
    finish="satin black",
    detail=[
        "Flat plate, narrow behind, wide in front, with five short slots in the pattern 2-1-2 and two long ones for the cartridge screws.",
        "A rounded tab closes it against the nut.",
        "A red maker logo in front stays blank.",
    ],
    refs=[("PSHELL", "close up"), ("PTOP", "outline from above"), ("M3", "photo"), ("N1", "photo")],
    build=["Plate with slots, tab at the rear end.", "Finger lift and cartridge are pieces of their own."],
    unknown=["underside"],
)
P.part(
    "finger_lift",
    "Finger lift",
    "other",
    dict(
        w=ap(21.9, "from the plate to its tip", 0.8),
        d=ap(3.8, None, 0.8),
        h=ap(10.0, "from the underside of the plate to its highest place", 1),
    ),
    profile=dict(
        kind="solids",
        base="where it leaves the plate",
        solids=[
            dict(
                pts=[
                    [-1.5, 0],
                    [3.5, 0.2],
                    [5.2, 1.8],
                    [6.5, 5.0],
                    [8.5, 7.9],
                    [11.0, 8.7],
                    [15.0, 8.7],
                    [18.5, 7.6],
                    [21.5, 6.2],
                    [21.9, 7.3],
                    [18.9, 9.0],
                    [15.0, 10.0],
                    [10.5, 10.0],
                    [7.3, 9.0],
                    [5.2, 6.0],
                    [4.0, 3.0],
                    [2.5, 1.7],
                    [-1.5, 1.6],
                ],
                d=3.8,
                round=0.4,
            )
        ],
        c="photo",
        src="PTOP+PFRONT",
        tol=1,
    ),
    look=dict(type="headshell"),
    material="metal",
    colour="#232326",
    finish="satin black",
    refs=[("PSHELL", "close up"), ("PTOP", "from above"), ("PFRONT", "from the front")],
    build=["Strip bent upward, over and a little down at its tip."],
)
P.part(
    "shell_screw",
    "Nut of the cartridge screw",
    "screw",
    dict(dia=ap(4.8, None, 0.6), h=est(2.0, "usual M2.5 nut", 0.5)),
    profile=dict(
        kind="solids", solids=[dict(xy=circle(0, 0, 2.4, 6), h=2.0), dict(cyl=[2.5, 3.2])], c="photo", src="PSHELL", tol=0.7
    ),
    look=dict(type="screw"),
    material="brass, nickel plated",
    colour="#c9c5b8",
    finish="bright",
    refs=[("PSHELL", "close up"), ("PTOP", "both")],
    build=["Six-sided nut with the end of its screw."],
)
P.part(
    "cartridge",
    "Cartridge with stylus (not supplied)",
    "other",
    dict(w=ap(16.0, None, 1), d=ap(26.0, None, 1.5), h=ap(18.6, "from 110.5 to the plate", 1.5)),
    profile=dict(
        kind="solids",
        base="110.5 above the desk",
        solids=[
            dict(box=[16.0, 17, 14], r=1, at=[0, -2, 4]),
            dict(box=[17.5, 6, 1.2], r=1, at=[0, -1, 17.3]),
            dict(pts=[[-6, 6], [6, 6], [4, 0], [-4, 0]], d=14, at=[0, 6, 0]),
            dict(path=[[0, 9, 2.5], [0, 13, -0.6]], dia=0.7),
        ],
        c="photo",
        src="PSHELL+PFRONT",
        tol=1.5,
    ),
    look=dict(type="cartridge"),
    material="plastic",
    colour="#2c2c30",
    finish="dark; belongs to another maker",
    refs=[("PSHELL", "on the shell"), ("PFRONT", "from the front")],
    build=["Plain body only: it is not part of the unit and stays hidden in the normal view."],
    unknown=["the unit is sold without one"],
)
# ---- arm rest ------------------------------------------------------------------------------------------------------------
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(
        dia=f(15.6, "PFRONT+PSIDE", "at its foot", 0.8),
        h=f(32.7, "PFRONT+PSIDE", "silver part to 111.6, black stem to 118.5", 0.8),
    ),
    dims=dict(
        top_dia=f(10.8, "PFRONT+PSIDE", None, 0.6),
        silver_h=f(25.8, "PFRONT+PSIDE", None, 0.8),
        stem_w=f(7.2, "PFRONT", None, 0.8),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, -1], [8.9, -1], [8.9, 0], [8.0, 0.5], [7.6, 1.6], [5.6, 24.9], [5.3, 25.6], [4.8, 25.8], [0, 25.8]]),
            dict(box=[7.2, 7.0, 7.4], r=1.0, at=[0, 0.1, 25.4], colour="#1b1b1d"),
        ],
        c="photo",
        src="PFRONT+PSIDE",
        tol=0.8,
    ),
    look=dict(type="arm_rest"),
    material="moulded plastic (est)",
    colour="#b2b4b6",
    finish="silver paint, satin; black stem",
    refs=[("N5", "photo"), ("PFRONT", "outline"), ("PTOP", "from above"), ("MT", "foot")],
    build=["Cone, black stem on top."],
    unknown=["whether the cone belongs to the case moulding"],
)
P.part(
    "rest_saddle",
    "Saddle of the arm rest",
    "other",
    dict(w=f(23.5, "PFRONT", None, 1), d=f(6.8, "PTOP+PSIDE", None, 0.8), h=f(18.5, "PFRONT+PSIDE", "from 118.5 to 137", 1)),
    profile=dict(
        kind="solids",
        base="118.5 above the desk",
        solids=[
            dict(
                pts=[
                    [-10.7, 2],
                    [-8, 0],
                    [8.5, 0],
                    [12.8, 3.5],
                    [12.8, 13.5],
                    [11.5, 15.5],
                    [8.6, 15.5],
                    [7.6, 14],
                    [6.9, 9],
                    [5.0, 5.0],
                    [0.6, 3.7],
                    [-3.6, 5.3],
                    [-5.0, 9.5],
                    [-5.0, 17.5],
                    [-6.0, 18.5],
                    [-9.7, 18.5],
                    [-10.7, 17.5],
                ],
                d=6.8,
                round=0.5,
            ),
            dict(cyl=[6.2, 5.6], at=[10.0, -3.3, 4], axis=[0, -1, 0]),
        ],
        c="photo",
        src="PFRONT+PSIDE+PTOP",
        tol=1.2,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black",
    refs=[("N5", "photo"), ("N6", "photo"), ("PFRONT", "from the front"), ("PTOP", "from above")],
    build=["Fork with a high left prong, hinge hub at the right."],
)
P.part(
    "arm_clamp",
    "Clamp strap of the arm rest",
    "other",
    dict(w=f(24.6, "PFRONT+PTOP", None, 1), d=f(2.5, "PTOP", None, 0.6), h=f(16.9, "PFRONT+PSIDE", None, 1)),
    profile=dict(
        kind="solids",
        base="118.5 above the desk",
        solids=[
            dict(
                pts=[
                    [12.8, 0.8],
                    [12.8, 7.5],
                    [11.5, 12.7],
                    [8.0, 15.8],
                    [3.5, 16.9],
                    [-1.0, 16.4],
                    [-4.5, 14.3],
                    [-7.0, 11.7],
                    [-9.5, 11.5],
                    [-10.8, 13.5],
                    [-11.8, 12.6],
                    [-10.7, 10.1],
                    [-8, 8.9],
                    [-5.5, 9.4],
                    [-3.3, 12.5],
                    [-0.8, 14.4],
                    [3.2, 14.8],
                    [6.2, 12.7],
                    [7.2, 8.5],
                    [7.0, 0.8],
                ],
                d=2.5,
                round=0.4,
            )
        ],
        c="photo",
        src="PFRONT+PTOP",
        tol=1.2,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(110, "swings off the tube to the right", 30)),
    refs=[("N5", "photo"), ("N6", "hook"), ("PTOP", "from above"), ("PFRONT", "from the front")],
    build=["Curved strap over the tube with a wavy hook at the left."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
Zd = lambda v, tol=0.5: r(v, tol=tol)
P.place("case", "body", r(MX), t(MY), r(47.8))
P.place(
    "top_cover",
    "cover",
    r(MX),
    t(191.5, "the plate reaches from 27.5 to 355.5; the flat strip behind it belongs to the case piece", 2),
    Zd(H - 3.0),
    parent="body",
)
P.place("skirt", "skirt", r(MX), t(MY), r(32.8), parent="body")
P.place("bottom_plate", "bottom", r(MX), t(MY), r(11.6, tol=1.5), parent="skirt")
pb = lambda v, tol=1.0: f(v, "PBOT", None, tol)
for i, (a, b) in enumerate(
    [
        (68, 356.7),
        (146.4, 357.7),
        (226.6, 358.1),
        (306.7, 358.1),
        (386.3, 357.6),
        (226.6, 280.4),
        (17.9, 247.4),
        (17.2, 128),
        (339.8, 188),
        (436.8, 188),
        (150.5, 32.8),
        (249.7, 32.1),
        (67.1, 19.5),
        (386.9, 18.5),
    ]
):
    P.place("bottom_screw", f"bottom.screw_{i + 1}", pb(a), pb(b), pb(32.8), axis=(0, 0, -1), parent="bottom")
for n, (a, b) in FEET.items():
    P.place("foot_pad", f"foot_{n}.pad", a, b, r(0.0), parent=f"foot_{n}")
    P.place("foot_bell", f"foot_{n}", a, b, r(2.4), parent="bottom")
    P.place("foot_ring", f"foot_{n}.ring", a, b, r(3.6), parent=f"foot_{n}")
for n, a in (("l", 83.3), ("r", 370.9)):
    P.place(
        "hinge_holder", f"hinge_{n}", f(a, "M1+PTOP"), f(0.3, "M1+PTOP"), f(63.0, "PREAR", None, 1), face="rear", parent="body"
    )
YP = f(13.9, "PREAR", "plane of the rear panel, solved", 1.7)
P.place("rear_panel", "rear.panel", r(202.0), YP, f(55.5, "PREAR", None, 1), face="rear", parent="body")
for n, (a, c) in enumerate(((264.0, 62.1), (194.0, 53.1))):
    P.place(
        "panel_screw", f"rear.panel_screw_{n + 1}", r(a), est(12.7, "on the panel", 2), r(c), face="rear", parent="rear.panel"
    )
RY = 12.7
P.put(
    "rca_r",
    "rear.out_r",
    (r(271.0), r(55.1)),
    "rear",
    "OUTPUT R",
    face="rear",
    face_y=RY,
    label="R",
    core_color="#c8201c",
    signal="phono",
)
P.put(
    "rca_l",
    "rear.out_l",
    (r(257.0), r(55.1)),
    "rear",
    "OUTPUT L",
    face="rear",
    face_y=RY,
    label="L",
    core_color="#efece2",
    signal="phono",
)
P.put("gnd", "rear.ground", (r(229.0), r(55.1)), "rear", "Ground terminal", face="rear", face_y=RY)
P.put(
    "remote",
    "rear.remote",
    (r(209.0), r(51.85)),
    "rear",
    "REMOTE",
    face="rear",
    face_y=RY,
    label="REMOTE",
    signal="start/stop from a mixer",
)
P.place("cord_bush", "rear.cord_clamp", r(117.0), est(12.7, "on the panel", 2), r(55.8), face="rear", parent="rear.panel")
P.place("mains_cord", "rear.mains_cord", r(117.0), est(9.5, "in the clamp", 3), 0, parent="rear.cord_clamp")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.place("platter_collar", "deck.platter_collar", CX, CY, r(85.8), parent="body")
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=90.1,
    rim=dict(
        bottom_r=163.6,
        bottom_h=0.4,
        lip_r=164.0,
        cone_bottom_h=1.7,
        cone_top_r=151.5,
        cone_top_h=15.7,
        chamfer_top_r=145.0,
        top_h=20.7,
    ),
    grooves=dict(count=90, pitch_deg=4.0, w_mm=3.0, centreline_r_deg=[list(q) for q in GRV]),
    finger_holes=dict(count=4, dia=24.0, r=85.5, first_deg=17.5),
    slipmat=dict(dia=298.3, top_h=22.2, thickness=1.5, color="#1b1b1c"),
)
P.place("slip_mat", "deck.slip_mat", CX, CY, r(110.8), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=110.8)
P.place(
    "ep_adapter",
    "deck.ep_adapter",
    CX,
    CY,
    est(112.3, "lies on the mat", 0.5),
    parent="deck.platter",
    shown=False,
    note="supplied; put on the spindle for 45 rpm singles",
)
for n, a in enumerate((16, 196)):
    b = pol(22.5, a)
    P.place(
        "platter_screw",
        f"deck.platter_screw_{n + 1}",
        t(round(192.0 + b[0], 2)),
        t(round(177.3 + b[1], 2)),
        est(108.3, "in its seat", 0.8),
        parent="deck.platter",
        face="top",
    )
SX, SY = t(32.1), t(324.35)
P.put("start_cap", "deck.start_stop", (SX, SY), "deck", "START/STOP", label="START/STOP", hole_dia=28.1)
P.place("start_well", "deck.start_well", SX, SY, est(78.0, "below the cap", 2), parent="body")
for n, a, b in ((33, 67.0, 338.3), (45, 93.0, 342.8)):
    P.put("speed_key", f"deck.speed_{n}", (t(a), t(b)), "deck", f"Speed {n}", label=f"{n}rpm", light_color="#ff2418")
    P.put("led", f"deck.speed_{n}_light", (t(a - 10.05), t(b - 10.0)), "deck", f"Light of speed {n}", light_color="#ff2418")
for i, nm, a, lab in (("reverse", "REVERSE", 327.0, "REVERSE"), ("quartz", "QUARTZ LOCK", 352.3, "QUARTZ LOCK")):
    P.place("sunk_dish", f"pitch.{i}_dish", t(a), t(339.3), est(81.3, "floor of the dish", 1), parent="body")
    P.put("small_key", f"pitch.{i}", (t(a), t(339.3)), "pitch", nm, label=lab, z_base=77.4)
    P.put("led", f"pitch.{i}_light", (t(round(a - 10.0, 2)), t(329.3)), "pitch", f"Light of {nm}", light_color="#ff2418")
for i, nm, a in (("start_speed", "SPEED ADJUSTMENT START", 381.0), ("brake_speed", "SPEED ADJUSTMENT BRAKE", 399.0)):
    P.place("pot_dish", f"pitch.{i}_dish", t(a), t(339.3), est(82.8, "floor of the dish", 1), parent="body")
    P.put("speed_knob", f"pitch.{i}", (t(a), t(339.3)), "pitch", nm, label=nm.split()[-1], value=0.5)
P.place("ultra_well", "pitch.ultra_well", t(369.0), t(304.3), f(72.5, "M1+PTOP+N1", None, 0.8), parent="body")
P.put(
    "ultra_cap",
    "pitch.ultra",
    (t(369.0), t(304.3)),
    "pitch",
    "ULTRA PITCH",
    label="ULTRA PITCH",
    slot=dict(y=304.3, x0=342.5, x1=395.5, w=2.6),
    travel_mm=45.0,
    range="+-50 %",
    orientation="horizontal",
    z_base=73.5,
)
P.place("fine_slot", "pitch.fine_slot", t(421.0), t(283.3), est(79.0, "under the top", 2), parent="body")
P.put(
    "fine_cap",
    "pitch.fine",
    (t(421.0), t(283.3)),
    "pitch",
    "FINE PITCH",
    label="FINE PITCH",
    slot=dict(x=421.0, y0=229.8, y1=336.8, w=3.0),
    travel_mm=100.0,
    range="+-10 %",
    orientation="vertical",
)
PWX, PWY = f(39.2, "M1+PTOP+N4"), f(39.65, "M1+PTOP+N4")
P.place("power_disc", "deck.power_disc", PWX, PWY, Zd(85.8), parent="body")
P.place("power_frame", "deck.power_frame", PWX, PWY, est(78.2, "well floor", 2), parent="deck.power_disc")
P.put("power_rocker", "deck.power", (PWX, PWY), "deck", "POWER", label="POWER", z_base=79.2, legend="OFF left, ON right")
P.put("light_jack", "deck.stylus_light_jack", (t(277.0), t(347.8)), "deck", "Stylus light jack", signal="DC 12 V, 20 mA")
P.put("headshell_stand", "deck.headshell_stand", (t(322.05), t(35.6)), "deck", "Headshell stand")


# ---- placement: tonearm --------------------------------------------------------------------------------------------------
def on(q, i, x, y, zz, **k):
    return P.place(q, i, ap(round(float(x), 3)), ap(round(float(y), 3)), ap(round(float(zz), 3), None, 0.8), **k)


P.place("arm_platform", "tonearm.platform", PX, PY, f(71.8, "PSIDE", None, 2), parent="body")
P.place("arm_plate", "tonearm.ring_plate", PX, PY, f(86.2, "PSIDE", None, 0.8), parent="tonearm.platform")
for n, (a, b) in enumerate(
    ((361.05, 41.84), (413.56, 41.84), (334.81, 87.31), (439.8, 87.31), (361.05, 132.77), (413.56, 132.77))
):
    P.place(
        "arm_plate_screw",
        f"tonearm.ring_screw_{n + 1}",
        t(a),
        t(b),
        f(87.8, "PSIDE", None, 0.6),
        rot=25 * n,
        parent="tonearm.ring_plate",
        face="top",
    )
on("arm_base", "tonearm.base", PX, PY, 88.0, parent="tonearm.ring_plate")
on("arm_base_screw", "tonearm.base_screw_1", 352.0, 89.0, 89.4, parent="tonearm.base", face="top", rot=20)
on("arm_base_screw", "tonearm.base_screw_2", 412.0, 113.0, 89.4, parent="tonearm.base", face="top", rot=50)
on("height_lock", "tonearm.height_lock.screw", 376.0, 77.6, 95.0, axis=(-1, -1, 0), rot=35, parent="tonearm.base")
on("arm_column", "tonearm.column", PX, PY, 99.7, parent="tonearm.base")
on("arm_collar", "tonearm.collar", PX, PY, 108.4, parent="tonearm.column")
on("gimbal_block", "tonearm.block", PX, 86.9, 120.6, rot=YAW, parent="tonearm.collar")
for n, s in (("l", -1), ("r", 1)):
    on(
        "gimbal_screw",
        f"tonearm.bearing_screw_{n}",
        387.3 + s * 17.6,
        87.0,
        136.4,
        axis=(s, 0, 0),
        rot=30,
        parent="tonearm.block",
    )
on("arm_neck", "tonearm.neck", *arm(100.0), axis=V, parent="tonearm.block")
on("arm_tube", "tonearm.tube", *arm(92.7), axis=V, parent="tonearm.neck")
on("rear_shaft", "tonearm.rear_shaft", *arm(78.4), axis=R_, parent="tonearm.block")
on("counterweight", "tonearm.counterweight", *arm(64.5), axis=R_, parent="tonearm.rear_shaft")
on("pressure_ring", "tonearm.pressure_ring", *arm(69.6), axis=R_, parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *arm(217.5), axis=V, parent="tonearm.tube")
UPS = (0, 0.0635, 1.0)  # the plate falls 3.3 in 52 toward the player
shell = lambda q, h: (385.3, round(234.0 + q, 3), round(132.0 - 0.0635 * q + h, 3))
on("headshell", "tonearm.headshell.shell", *shell(0, 0), axis=UPS, parent="tonearm.locking_nut.nut")
on("finger_lift", "tonearm.headshell.finger_lift", 395.0, 280.5, 129.0, parent="tonearm.headshell.shell")
for n, u in (("l", -6.35), ("r", 6.35)):
    on(
        "shell_screw",
        f"tonearm.headshell.nut_{n}",
        385.3 + u,
        277.2,
        131.9,
        axis=UPS,
        parent="tonearm.headshell.shell",
        face="top",
    )
on("cartridge", "tonearm.cartridge", 385.3, 277.0, 110.5, parent="tonearm.headshell.shell", shown=False)
RX = f(384.2, "M1+PTOP+PFRONT", None, 0.6)
P.place("rest_post", "tonearm.rest_post", RX, f(199.9, "M1+PTOP+PSIDE", None, 0.6), Zd(85.8), parent="body")
on("rest_saddle", "tonearm.arm_rest.saddle", RX, 200.0, 118.5, parent="tonearm.rest_post")
on("arm_clamp", "tonearm.arm_clamp.strap", RX, 193.8, 118.5, parent="tonearm.arm_rest.saddle")
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="PTOP", c="photo", tol=0.6, **k)
at = lambda y: (ap(arm(y)[0]), ap(float(y)))
G(
    "tonearm.arm",
    "Tone arm (straight, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.platform",
        "tonearm.ring_plate",
        "tonearm.column",
        "tonearm.collar",
        "tonearm.block",
        "tonearm.neck",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=117.4,
    h=64.4,
    tonearm=dict(
        kind="straight, gimbal bearing, static balance, detachable headshell without offset angle",
        pivot=dict(x=387.3, y=87.3),
        pivot_to_spindle_mm=dict(measured=round(math.dist((387.3, 87.3), (192.0, 177.3)), 1)),
        rest_stylus=dict(x=385.3, y=290.0, note="tip of the cartridge that is mounted in the pictures, +-3"),
        offset_angle_deg=0,
        arm_axis_h_mm=round(133.0 - 85.8, 1),
        arm_slope_deg=-2.9,
        top_h_mm=64.4,
        tube_dia_mm=10.5,
        tube_path_rest_xy=dict(points=[list(arm(100)[:2]), list(arm(217.5)[:2])]),
        rear_stub=dict(dir_xy=[0.0225, -1.0], length_mm=63.9, dia_mm=12.3),
        counterweight=dict(
            centre_behind_pivot_mm=36.8, dia_mm=31.6, length_mm=27.2, pressure_ring=dict(dia_mm=26.2, len_mm=5.5, scale="0 to 6")
        ),
        gimbal_yoke=dict(len_mm=26.4, w_mm=39.8, bottom_h_mm=34.8, top_h_mm=64.4),
        turret=dict(dia_mm=30.2, h_mm=34.8),
        base_well=dict(dia_mm=117.4, depth_mm=0, rings_dia_mm=[123.7, 117.4, 92.0, 87.0]),
        height_ring=dict(dia_mm=87.0, h_mm=13.4, range_mm=9),
        headshell=dict(
            root_xy=[385.3, 234.0],
            plate_len_mm=55.5,
            plate_w_mm=20.5,
            plate_t_mm=2.6,
            nut_dia_mm=14.3,
            nut_len_mm=13.9,
            finger_lift_len_mm=21.9,
            color="#232326",
        ),
        arm_rest=dict(x=384.2, y=199.9, h_mm=51.2),
    ),
)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    at(50.5),
    ["tonearm.counterweight"],
    dia=31.6,
    h=64.6,
    part_of="tonearm.arm",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    at(66.8),
    ["tonearm.pressure_ring"],
    dia=26.2,
    h=61.4,
    scale="0 to 6",
    part_of="tonearm.arm",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (ap(385.3), ap(262.0)),
    ["tonearm.headshell.shell", "tonearm.headshell.finger_lift", "tonearm.headshell.nut_l", "tonearm.headshell.nut_r"],
    w=20.5,
    d=55.5,
    h=48.8,
    rotation_deg=0,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    at(225.0),
    ["tonearm.locking_nut.nut"],
    dia=14.3,
    h=47.3,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.base", "tonearm.base_screw_1", "tonearm.base_screw_2"],
    dia=87.0,
    h=13.4,
    range_mm=9,
)
G(
    "tonearm.height_lock",
    "Arm height lock screw",
    "tonearm_lock",
    (ap(360.5), ap(62.0)),
    ["tonearm.height_lock.screw"],
    dia=10.4,
    h=14.9,
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", (RX, ap(199.9)), ["tonearm.rest_post", "tonearm.arm_rest.saddle"], dia=15.6, h=51.2)
G(
    "tonearm.arm_clamp",
    "Arm clamp",
    "arm_clamp",
    (ap(384.5), ap(194.3)),
    ["tonearm.arm_clamp.strap"],
    w=24.6,
    d=2.5,
    h=49.6,
    part_of="tonearm.arm_rest",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
INK, PALE = "#1d1d1f", "#cfcfcf"


def say(t_, x0, y0, x1, y1, src="M1+PTOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t_, size_mm=round(y1 - y0, 2), color=k.pop("color", INK), **k)


def line(p, w, src="MT", **k):
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    P.print(
        "printed_line",
        [round(min(xs) - w / 2, 2), round(min(ys) - w / 2, 2), round(max(xs) + w / 2, 2), round(max(ys) + w / 2, 2)],
        src,
        points=[[round(a, 2), round(b, 2)] for a, b in p],
        line_mm=w,
        color=k.pop("color", INK),
        **k,
    )


say("START/STOP", 21.1, 343.0, 42.8, 346.1)
say("33rpm", 50.6, 345.1, 61.2, 347.9)
say("45rpm", 71.9, 346.9, 82.9, 349.7)
say("REVERSE", 320.3, 323.2, 334.0, 325.9)
say("QUARTZ LOCK", 339.7, 323.2, 363.8, 325.9)
say("SPEED ADJUSTMENT", 373.0, 323.2, 405.8, 325.8)
say("START", 376.0, 327.8, 385.2, 330.2)
say("BRAKE", 393.7, 327.8, 403.5, 330.3)
say("ULTRA PITCH", 357.0, 292.9, 379.8, 295.6)
say("FINE PITCH", 410.4, 224.0, 430.2, 226.7)
say("-10%", 424.3, 230.3, 432.9, 232.7)
say("+10%", 424.2, 335.8, 433.5, 338.3)
say("PDX-2000", 362.0, 280.7, 402.6, 286.2, note="wide letters drawn as outlines, line about 0.5; black")
P.brand([352.0, 267.0, 402.7, 278.7], "M1+PTOP", "maker logo above the model name")
for k in range(21):
    y = 233.55 + 5 * k
    a, b, c, d = (
        (407.8, 418.4, 423.6, 434.4)
        if k == 10
        else (408.6, 418.4, 423.6, 433.6) if k in (0, 20) else (409.0, 418.2, 423.6, 432.7)
    )
    w = 0.7 if k in (0, 10, 20) else 0.45
    line([[a, y], [b, y]], w, "M1+PTOP")
    line([[c, y], [d, y]], w, "M1+PTOP")
for k in range(11):
    line([[346.6 + 4.5 * k, 312.6], [346.6 + 4.5 * k, 315.7]], 0.7 if k in (0, 5, 10) else 0.45, "M1+PTOP")
GROOVE = dict(
    color="#6d6f72",
    note="a groove about 0.5 deep, not ink; part of a double line round the control field; it runs on over the shoulder and down the side wall",
)
import json as _j

_top = {q["id"]: q for q in _j.load(open(f"{RAW}/work/top.json"))["features"]}


def thin(p, lo, hi):
    o = []
    for a, b in zip(p, p[1:]):
        if abs(a[0] - b[0]) < 1e-6:
            seg = [a, b] if lo <= a[0] <= hi else []
        else:
            at_ = lambda x: [round(x, 2), round(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]), 2)]
            l, h = max(lo, min(a[0], b[0])), min(hi, max(a[0], b[0]))
            seg = [] if l > h else [at_(l), at_(h)] if a[0] < b[0] else [at_(h), at_(l)]
        o += [q for q in seg if not o or q != o[-1]]
    return o


for i in ("F13", "F14"):
    line(thin(_top[i]["pts"], 21, 454), 0.6, **GROOVE)
for i in ("F218", "F220"):
    line(thin(_top[i]["pts"], 0, 433), 0.6, **GROOVE)
line([[380.3, 214.88], [386, 213.4], [394.0, 212.8], [433.0, 212.8]], 0.6, **GROOVE)
line([[380.3, 216.39], [387, 214.8], [394.3, 214.22], [433.0, 214.22]], 0.6, **GROOVE)
say("POWER", 33.0, 24.7, 45.9, 27.6, "N4", level=0.25, color="#e4e4e4")
say("OFF", 21.2, 39.3, 26.9, 42.2, "N4", level=0.25, color="#e4e4e4")
say("ON", 53.0, 39.0, 57.7, 42.0, "N4", level=0.25, color="#e4e4e4")
# slip mat: turned as in the picture of the second unit
MZ = 26.5
_b = [
    [round(192.0 + q * math.sin(math.radians(a)), 2), round(177.3 - q * math.cos(math.radians(a)), 2)]
    for q, S in ((121.5, 1), (139.0, -1))
    for a in [270.8 + 71.7 * k / 24 for k in range(25)][::S]
]
P.print(
    "printed_icon",
    [53.0, 44.7, 155.5, 177.0],
    "M1",
    icon="light band with square ends, from r 121.5 to 139 round the spindle, 270.8 to 342.5 degrees",
    outline=_b,
    level=MZ,
    color=PALE,
)
P.print(
    "printed_arc_text",
    [53.0, 38.3, 331.0, 316.3],
    "M1",
    text="PROFESSIONAL TURNTABLE",
    centre=[192.0, 177.3],
    r_mm=127.4,
    from_deg=274.0,
    to_deg=340.0,
    size_mm=5.6,
    level=MZ,
    color="#1b1b1c",
    note="dark letters in the band; degrees from the rear edge, clockwise seen from above",
)
line([[190.2, 171.0], [155.0, 64.0]], 0.8, "M1", level=MZ, color=PALE)
_q = (252.3, 3000.0, 166.5, 124.9)
_c = [round(_q[2] - _q[1] * math.sin(math.radians(_q[0])), 2), round(_q[3] + _q[1] * math.cos(math.radians(_q[0])), 2)]
P.print(
    "printed_arc_text",
    [147.0, 77.0, 186.0, 172.0],
    "M1",
    text="DIRECT DRIVE SERIES",
    centre=_c,
    r_mm=_q[1] - 4.1,
    from_deg=_q[0] - 0.85,
    to_deg=_q[0] + 0.85,
    size_mm=8.2,
    level=MZ,
    color=PALE,
    note="straight line of words beside the long line, reading toward its outer end (a circle this large is straight)",
)
for a, b, q in (
    (202, 58.5, 4.3),
    (225.5, 63.5, 6.3),
    (247, 73, 7),
    (266.5, 86, 8),
    (283, 103, 9),
    (296, 123, 9.6),
    (304.7, 144.8, 11),
    (76.8, 214, 11),
    (85.3, 236, 9.5),
    (98.3, 256.3, 9),
    (114.8, 273, 8),
    (134.3, 287, 7),
    (155.7, 296.5, 6.3),
    (179.7, 301.2, 4.5),
):
    P.print("printed_dots", [a - q / 2, b - q / 2, a + q / 2, b + q / 2], "M1", points=[[a, b]], dot_mm=q, level=MZ, color=PALE)
P.brand([105.0, 192.0, 297.0, 271.0], "M1", "maker logo on the slip mat", level=MZ)
# rear: rect = [x, z, x, z]
W_ = "#dcdcdc"
back = lambda s, x0, z0, x1, z1, src="PREAR+N8": P.print(
    "printed_text", [x0, z0, x1, z1], src, face="rear", text=s, size_mm=round(z1 - z0, 2), color=W_
)
rl = lambda p, w=0.6, src="PREAR": P.print(
    "printed_line",
    [min(q[0] for q in p) - w / 2, min(q[1] for q in p) - w / 2, max(q[0] for q in p) + w / 2, max(q[1] for q in p) + w / 2],
    src,
    face="rear",
    points=p,
    line_mm=w,
    color=W_,
)


def frame(x0, z0, x1, z1, q, w=0.6):
    rl(
        [
            [x0 + q, z0],
            [x1 - q, z0],
            [x1 - 0.3 * q, z0 + 0.3 * q],
            [x1, z0 + q],
            [x1, z1 - q],
            [x1 - 0.3 * q, z1 - 0.3 * q],
            [x1 - q, z1],
            [x0 + q, z1],
            [x0 + 0.3 * q, z1 - 0.3 * q],
            [x0, z1 - q],
            [x0, z0 + q],
            [x0 + 0.3 * q, z0 + 0.3 * q],
            [x0 + q, z0],
        ],
        w,
    )


frame(221.5, 37.4, 279.5, 66.4, 4.0)
frame(142.7, 50.8, 183.5, 70.8, 2.5, 0.4)
frame(145.0, 57.5, 181.5, 67.5, 0.5, 0.3)
rl([[145.0, 37.1], [183.5, 37.1]], 0.5)
back("R", 269.8, 43.8, 271.9, 46.2)
back("L", 255.8, 43.8, 257.8, 46.2)
back("OUTPUT", 255.4, 38.9, 272.0, 41.6)
back("REMOTE", 199.8, 41.5, 217.5, 43.9)
back("MODEL NO. PDX-2000", 145.0, 68.6, 180.5, 70.3)
back("100V 50/60Hz 50W", 147.5, 58.6, 180.0, 60.4)
back("MADE IN CHINA", 158.0, 52.4, 181.0, 54.0)
back("SERIAL NO.", 164.5, 48.0, 183.5, 49.8)
P.brand(
    [145.5, 54.6, 181.0, 57.0],
    "PREAR+N8",
    "maker name on the label; the second and third unit say MADE IN JAPAN below it",
    face="rear",
)
P.brand([146.0, 61.0, 180.0, 67.0], "PREAR+N8", "approval marks", face="rear")
P.print(
    "printed_fill",
    [142.0, 39.0, 183.0, 46.2],
    "PREAR",
    face="rear",
    color="#e6e6e2",
    note="white sticker for the serial number; leave empty",
)
P.print(
    "printed_lines",
    [226.0, 42.5, 232.1, 50.2],
    "MR+N7",
    face="rear",
    points=[
        [226.0, 45.1, 231.1, 45.1],
        [229.0, 45.1, 229.0, 50.2],
        [227.9, 45.1, 226.5, 42.6],
        [229.9, 45.1, 228.5, 42.6],
        [231.9, 45.1, 230.5, 42.6],
    ],
    line_mm=0.5,
    color=W_,
    note="ground sign",
)
P.print(
    "printed_line",
    [114.8, 42.6, 118.8, 44.7],
    "MR",
    face="rear",
    points=[
        [118.8, 43.65],
        [118.2, 44.45],
        [117.7, 44.65],
        [117.2, 44.2],
        [116.8, 43.65],
        [116.4, 43.1],
        [115.9, 42.65],
        [115.4, 42.8],
        [114.8, 43.65],
    ],
    line_mm=0.5,
    color=W_,
    note="sign for alternating current",
)

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
KNOWN = dict(
    L33=(57.0, 328.3, 85.8),
    L45=(83.0, 332.8, 85.8),
    LREV=(317.1, 329.3, 85.8),
    LQ=(342.1, 329.3, 85.8),
    B33=(67.0, 338.3, 86.4),
    B45=(93.0, 342.8, 86.4),
    START=(32.1, 324.35, 85.8),
    BREV=(327.0, 339.3, 82.4),
    BQ=(352.3, 339.3, 82.4),
    S55=(361.05, 41.84, 88.5),
    S57=(413.56, 41.84, 88.5),
    S41=(334.81, 87.31, 88.5),
    S59=(439.8, 87.31, 88.5),
    S63=(361.05, 132.77, 88.5),
    S61=(413.56, 132.77, 88.5),
    STAND=(322.05, 35.6, 85.8),
    POW=(39.2, 39.65, 85.8),
    uL=(346.6, 314.3, 85.8),
    uM=(369.1, 314.3, 85.8),
    uR=(391.6, 314.3, 85.8),
    t10R=(434.4, 283.4, 85.8),
    t20R=(433.7, 333.5, 85.8),
    JACK=(277.0, 347.8, 98.6),
    HUB=(192.0, 177.3, 127.2),
    PT1=(381.0, 339.3, 88.1),
    PT2=(399.0, 339.3, 88.1),
    STC=(32.1, 324.35, 88.9),
    POSTT=(384.2, 199.9, 111.6),
    CLF=(4.2, 356.9, 47.5),
    CRF=(450.2, 356.2, 47.5),
    CLR=(3.2, 20.5, 47.5),
    CRR=(448.9, 16.8, 47.5),
    REM=(209.0, 13.9, 51.85),
    SC3=(194.0, 13.9, 53.1),
    SC1=(264.0, 13.9, 62.1),
)


def cam(src, name, seen, test, note=None):
    """marks read by hand on the photo; the camera itself: camera.py points <packet> <photo> work/pts-<src>.json work/cam-<src>.json (each mark left out once)"""
    _j.dump([[list(KNOWN[k]), v] for k, v in seen.items()], open(f"{RAW}/work/pts-{src}.json", "w"))
    P.camera_file(
        src,
        f"work/cam-{src}.json",
        name,
        note
        or "marks read by hand; small lens distortion is not taken out, so the error is a little larger than that of the marks",
    )


cam(
    "M1",
    "photo of the second unit, from above",
    {
        "L33": [215.75, 1033.25],
        "L45": [299.75, 1048.0],
        "LREV": [1048.7, 1037.7],
        "LQ": [1127.7, 1038.1],
        "B33": [247.25, 1066.5],
        "B45": [331.4, 1081.0],
        "START": [135.6, 1020.75],
        "BREV": [1077.9, 1068.3],
        "S55": [1171.2, 162.0],
        "S41": [1094.5, 291.7],
        "S59": [1408.1, 296.7],
        "S63": [1175.1, 428.7],
        "STAND": [1054.8, 142.0],
        "POW": [204.75, 138.75],
        "uL": [1140.25, 990.75],
        "uM": [1210.75, 990.75],
        "uR": [1281.0, 990.75],
        "t10R": [1410.75, 892.5],
        "t20R": [1416.0, 1054.0],
        "JACK": [925.7, 1108.9],
        "PT1": [1255.5, 1073.0],
        "PT2": [1312.3, 1073.7],
    },
    ["B33", "S59", "uM", "JACK"],
)
cam(
    "PTOP",
    "photo of the first unit, from above",
    {
        "L33": [248.7, 628.7],
        "L45": [305.1, 638.7],
        "LREV": [831.1, 629.5],
        "LQ": [885.9, 628.8],
        "B33": [269.1, 650.2],
        "B45": [326.4, 660.5],
        "START": [195.1, 619.5],
        "BREV": [853.6, 652.7],
        "BQ": [909.0, 651.8],
        "S55": [866.1, 109.9],
        "S41": [825.7, 179.1],
        "S59": [1021.1, 179.7],
        "S63": [884.1, 252.9],
        "S61": [984.9, 252.3],
        "STAND": [793.9, 101.5],
        "POW": [273.7, 109.3],
        "uL": [893.4, 595.9],
        "uM": [941.8, 595.2],
        "uR": [990.4, 594.7],
        "t10R": [1070.2, 529.3],
        "t20R": [1087.2, 633.1],
        "HUB": [551.0, 289.0],
        "POSTT": [956.8, 343.8],
    },
    ["L45", "S61", "uM", "HUB"],
)
cam(
    "N1",
    "photo of the third unit, three-quarter view",
    {
        "L33": [128.3, 615.7],
        "L45": [174.1, 646.7],
        "LREV": [708.3, 870.3],
        "LQ": [773.3, 898.8],
        "B33": [133.1, 643.1],
        "B45": [179.3, 674.9],
        "BREV": [721.8, 909.3],
        "BQ": [788.5, 938.5],
        "S55": [1050.1, 377.5],
        "S57": [1167.5, 413.1],
        "S41": [962.3, 428.5],
        "S63": [989.7, 521.1],
        "S61": [1115.9, 561.9],
        "STAND": [970.1, 346.3],
        "POW": [440.5, 190.3],
        "uL": [800.5, 868.0],
        "uM": [860.3, 893.8],
        "uR": [922.0, 920.3],
        "t10R": [1070.2, 897.1],
        "t20R": [1025.3, 1022.2],
        "JACK": [585.7, 854.3],
        "PT1": [868.8, 970.0],
        "PT2": [919.7, 993.0],
    },
    ["L45", "S63", "uM", "JACK"],
)
cam(
    "PFRONT",
    "photo of the first unit, front",
    {
        "CLF": [13.5, 466.5],
        "CRF": [1175.1, 465.7],
        "HUB": [526.7, 273.9],
        "PT1": [984.3, 356.7],
        "PT2": [1029.5, 356.7],
        "JACK": [718.3, 330.7],
        "STC": [114.3, 356.7],
        "POSTT": [899.5, 301.9],
        "S59": [942.5, 342.3],
    },
    ["JACK", "PT1"],
)
cam(
    "PREAR",
    "photo of the first unit, rear",
    {
        "CRR": [3.5, 465.5],
        "CLR": [1192.8, 469.5],
        "REM": [628.5, 456.5],
        "SC3": [669.5, 452.2],
        "SC1": [478.5, 427.2],
        "HUB": [673.0, 267.5],
        "POSTT": [311.8, 300.2],
        "S57": [119.0, 352.8],
        "S59": [110.3, 349.5],
        "S55": [245.5, 353.8],
        "S41": [344.5, 351.5],
    },
    ["SC3", "S55"],
)

# ---- gaps, brief ---------------------------------------------------------------------------------------------------------
P.gaps = [
    "Published depth 365 mm does not fit: the true-to-scale drawing gives 375.3 and seven solved photos of three original units give 375.8 +- 1.1. The listed 450 x 370 x 150 mm was found in no source; the manual of the MkII says 454 x 162 x 365 mm (width, height, depth).",
    "Published height 162 mm is not reproduced: the drawing ends at 136.8 (arm block of the Pro), the arm block of the unit in the pictures at about 150.5 with the arm raised by its owner. The arm can be raised by 9 mm.",
    "The original has no manual of its own online: the drawing used is the one in the PDX-2000MkII / MkII Pro manual. Case, keys, printing places and rear sockets were proven on photos of three original units; the arm in that drawing is the spring arm of the Pro and was not used.",
    "Tonearm: measured on solved photos only (+-0.6 to 1 mm); gimbal inside, thread of the height ring, underside of the shell and the effective length are not known. A later unit shows the arm at another height, so heights of the arm pieces are those of one setting.",
    "Feet: height and diameters come from the drawing, the front-to-back places from two pictures that differ by 5 mm (+-3); the front right foot is missing on the unit seen from below.",
    "Heights read in front, rear and side pictures may be off by about 1 mm; those of the case, platter and feet come from the drawing.",
    "Wall thickness, depth of key dishes, groove depth of the platter, underside of the platter, slip mat thickness and everything inside are estimates. Whether the two control fields and the arm platform are separate pieces could not be seen.",
    "Dust cover: the rear has two holders for hinges, but no picture or size of a cover was found; it is not modelled.",
    "Accessories only named in the manual of the MkII or seen in a listing: stylus lamp, shell weight, screwdriver, RCA and remote cables. They are not modelled. The cartridge in the pictures belongs to its owner.",
    "Length of the mains cord is not published; its plug is a flat two-pin one (Japan, 100 V). Export versions may differ.",
    "No exploded view and no spare part list was found (fetch.py spares has none for this maker); a service note is listed at elektrotanya.com but the site refuses automatic download. manualslib, reverb and zzounds pages are linked in images.json and were not opened.",
    "The second shop photo set shows signs of wear (paint, missing foot, arm height): the packet describes the clean state.",
]
P.brief = dict(
    summary="Silver scratch turntable with a straight black tonearm, 90 curved grooves on the platter slope in place of strobe dots, a sideways ULTRA PITCH fader and a long FINE PITCH fader, sockets in a black recess at the rear.",
    start_from="The PLX-500 build: replace every size. Platter, arm, case edge and feet have other shapes; the arm is straight and static balanced, so the S-tube and the anti-skating dial fall away.",
    new_shapes=[
        "Case with a soft 24 mm shoulder over walls that stand nearly upright, and a skirt of flat facets that turn in and out by turns.",
        "Platter with 90 S-shaped grooves (cut one, repeat it every 4 degrees), four finger holes, no strobe marks.",
        "Raised round arm platform that ends where the platter ring begins and runs into the right shoulder, with a polished ring and six screws.",
        "Arm base: black knurled disc with stepped cuts; bearing block with a rounded faceted roof; weight with a long cone at the rear.",
        "Headshell plate with the slot pattern 2-1-2, two long screw slots and a rounded rear tab.",
        "Arm rest on a silver cone with a wavy strap.",
        "Control fields bordered by a double groove that continues over the shoulder.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; START/STOP brings it up in 0.5 s (MkII sheet).",
    "The arm swings about the axis at x 387.3, y 87.3; it is straight, without offset angle.",
    "ULTRA PITCH slides sideways over 45 mm, FINE PITCH front to back over 100 mm; toward the player is +.",
    "The arm height can be set over 9 mm after loosening the thumb screw at the rear left of the arm base.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
