"""NTX1000 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Heights in the notes that say "over the top face" count from the printed top face, which stands 90.4 mm above the desk."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

P = Packet("numark-ntx1000", raw=os.environ.get("RAW", "/home/user/raw/numark-ntx1000"), kit=KIT)
M = "manual/NTX1000_-_User_Guide_-_v1.2.pdf"
G = "googleapis_Numark_NTX1000_IMG_"
P.source(
    "M3", M, page=3, title="User guide p.3: list of what is in the box, true-to-scale view of the right side", tag="drw", tol=0.4
)
P.source("M4", M, page=4, title="User guide p.4: true-to-scale top view and socket panel", tag="drw", tol=0.3)
P.source("M5", M, page=5, title="User guide p.5: tonearm from above, names of its parts", tag="drw", tol=0.6)
P.source("M6", M, page=6, title="User guide p.6: platter from below, scale ring, 3 g for one turn", tag="drw", tol=0.8)
P.source("M23", M, page=23, title="User guide p.23: specifications")
P.source("PAGE", url="https://www.numark.com/product/ntx1000", title="Maker product page", kind="page")
P.source("TOP", "numark_NTX1000_Top_HiRes.jpg", title="Maker picture, straight from above, 3000 px")
P.source("HERO", "numark_NTX1000_Angle_HiRes.jpg", title="Maker picture, three-quarter view, 3000 px")
P.source("FRONT", "numark_NTX1000_Front_HiRes.jpg", title="Maker picture, from the front, dust cover open, 3000 px")
P.source("SIDE", "numark_NTX1000_Right_HiRes.jpg", title="Maker picture, right side, dust cover closed, 3000 px")
for key, n, t in (
    ("R06", 7406, "whole deck from above"),
    ("R05", 7405, "whole deck from the front right"),
    ("R04", 7404, "right side straight on"),
    ("R01", 7401, "right side near the arm"),
    ("R07", 7407, "front right corner, lit"),
    ("R08", 7408, "front left corner"),
    ("R09", 7409, "lit controls in the dark"),
    ("R11", 7411, "from the front with the closed cover"),
    ("R12", 7412, "stylus lamp close up"),
    ("R24", 7424, "bottom at the socket side"),
    ("R25", 7425, "foot and socket recess from below"),
    ("R27", 7427, "headshells and the end of the arm"),
    ("R90", 7390, "everything in the box"),
    ("R93", 7393, "tonearm without its weight"),
    ("R94", 7394, "platter turned over, motor well"),
    ("R95", 7395, "bottom from the front edge"),
    ("R98", 7398, "tonearm from the rear right"),
):
    P.source(key, f"{G}{n}.jpg", title="Review photo (bonedo.de): " + t)
P.source("OWN1", "audiofanzine_numark-ntx1000-5604849.jpg", title="Owner photo: front left corner")
P.source(
    "OWN2", "audiofanzine_numark-ntx1000-5604850.jpg", title="Owner photo: front left corner and the left side of a second unit"
)
P.source("OWN3", "audiofanzine_numark-ntx1000-5604844.jpg", title="Owner photo: whole deck with the open cover")
P.source("OWN4", "audiofanzine_numark-ntx1000-5604847.jpg", title="Owner photo: tonearm from the front")
P.source("SPH", "bigcommerce_TWMT320030106__33396.1574792906.jpg", title="Spare part photo: headshell")
P.source("SPW", "bigcommerce_TWMT360160401__60266.1567192048.webp", title="Spare part photo: weight with its scale ring")
P.source("SPC", "bigcommerce_IMG_20200407_120601_1__12270.1590456588.webp", title="Spare part photo: hinge of the dust cover")


# ---- helpers -------------------------------------------------------------------------------------------------------------
def m4(v, how="top view of the user guide, true to scale", tol=0.3):
    return drw(v, "M4", how, tol)


def ph(v, src, how=None, tol=0.3):
    return photo(v, src, how, tol)


CAMS = "cameras of 16 pictures solved together"
H = photo(90.4, "R04+R24", "printed top face above the desk: rim of the foot on the desk in the side and bottom photos", 0.4)


def zt(v, src="R05+R06", how="height over the top face, " + CAMS, tol=0.3):
    return photo(round(90.4 + float(v), 2), src, how, tol)


r2 = lambda v: round(float(v), 3)


def poly(fn, a0, a1, n):
    return [[r2(q) for q in fn(math.radians(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]


def ring(r, n=48, x=0.0, y=0.0):
    return [[r2(x + r * math.sin(2 * math.pi * i / n)), r2(y - r * math.cos(2 * math.pi * i / n))] for i in range(n)]


def slot(x, y, length, w, n=8):
    """a round-ended slot along y, middle x, y"""
    r, h = w / 2, length / 2 - w / 2
    return [[r2(x + r * math.cos(math.pi * i / n)), r2(y + h + r * math.sin(math.pi * i / n))] for i in range(n + 1)] + [
        [r2(x - r * math.cos(math.pi * i / n)), r2(y - h - r * math.sin(math.pi * i / n))] for i in range(n + 1)
    ]


def rrect(w, d, r, x=0.0, y=0.0, n=5):
    return [
        [
            r2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n))),
            r2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * k / n))),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    ]


def pill(w, d, n=14):
    r, x = d / 2, w / 2 - d / 2
    return [[r2(x + r * math.cos(math.pi * (i / n - 0.5))), r2(r * math.sin(math.pi * (i / n - 0.5)))] for i in range(n + 1)] + [
        [r2(-x - r * math.cos(math.pi * (i / n - 0.5))), r2(-r * math.sin(math.pi * (i / n - 0.5)))] for i in range(n + 1)
    ]


def sector(r0, r1, a0, a1, n=16):
    """degrees from the rear edge, clockwise seen from above"""
    f = lambda r, a: [r2(r * math.sin(math.radians(a))), r2(-r * math.cos(math.radians(a)))]
    return [f(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [f(r0, a1 + (a0 - a1) * i / n) for i in range(n + 1)]


# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "M23"), m4(352.0, "outline of the top view; the drawing is .21 % too tall (circles), taken out")
CX, CY = ph(181.3, "R06+R05+R07", "middle of the platter rim; 181.0 in the drawing", 0.3), ph(
    176.2, "R06+R05+R07", "middle of the platter rim; 176.0 in the drawing", 0.3
)
PX, PY = ph(379.27, "R06+R98+R93", "middle of ring, base and pivot screw", 0.3), ph(
    96.05, "R06+R98+R93", "middle of ring, base and pivot screw", 0.3
)
px, py = float(PX), float(PY)
FEET = [
    (ph(73.0, "R24+R25", "mirror image of the measured right side", 1.0), ph(59.95, "R24+R25", "ground ring of the foot", 0.4)),
    (ph(377.0, "R24+R25", "ground ring of the foot", 0.4), ph(59.95, "R24+R25", "ground ring of the foot", 0.4)),
    (ph(73.0, "R24+R25", "mirror image of the measured right side", 1.0), ph(291.76, "R24+R25", "ground ring of the foot", 0.4)),
    (ph(377.0, "R24+R25", "ground ring of the foot", 0.4), ph(291.76, "R24+R25", "ground ring of the foot", 0.4)),
]
P.identity = dict(
    brand="Numark",
    model="NTX1000",
    maker="inMusic Brands",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=est(2017, "date in the picture name of a shop and of the spare parts", 1),
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black face, silver lower case"],
)
P.body(
    W,
    D,
    H,
    ph(19.3, "R04+R24", "underside of the foot blocks above the desk", 0.4),
    corner_r=est(0.6, "the corners are sharp in plan: only the edge of the side walls is broken", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(368, "M23", "includes the hinge holders at the rear"),
        height_mm=pub(156, "M23", "with the closed dust cover"),
        weight_kg=pub(8.14, "M23"),
    ),
    measured=dict(
        overall_height_mm=zt(54.1, "R04+R98", "ring nut on top of the arm bracket, arm height at 0", 0.4),
        belly_above_desk_mm=ph(30.9, "R24+R95", "raised middle of the underside", 1.0),
        depth_with_hinge_holders_mm=m4(367.5),
        closed_cover_top_above_desk_mm=ph(155.9, "SIDE+R11", "dust cover", 0.6),
    ),
    feet=dict(
        count=4,
        dia_mm=77.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=77.0,
        shape="black rubber foot, dished below, with grip notches round its edge",
    ),
    engine=dict(
        body_color="#b4b7ba",
        face_color="#19191a",
        top_color="#19191a",
        legend_color="#e9e9ea",
        legend_dim_color="#a9a9ab",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="face plate", material="aluminium sheet (est)", finish="satin black, printing white", color="#19191a", src="OWN1+TOP"
    ),
    dict(part="black housing", material="moulded plastic (est)", finish="satin black", color="#17171a", src="OWN1"),
    dict(
        part="lower case with both side walls",
        material="moulded plastic (est)",
        finish="fine metallic silver paint",
        color="#b4b7ba",
        src="R04+R95",
    ),
    dict(part="platter", material="cast aluminium", finish="turned and brushed, clear", color="#c6c7c8", src="R27+OWN1"),
]
P.specs = dict(
    drive="direct drive, 16 pole, 3 phase",
    speeds="33 1/3 and 45 rpm",
    tempo_range_pct="+-8, +-16, +-50",
    starting_torque="4 kgf cm",
    start_time_s="below 0.7",
    platter_mm=331,
    platter_weight_g=1100,
    tonearm="static balance, S-shaped, detachable headshell",
    effective_length_mm=234.5,
    overhang_mm=20.95,
    offset_angle_deg=20,
    arm_height_range_mm=6,
    usb="type B",
    power="100-240 V, 50/60 Hz, 45 W, IEC C14 inlet",
    weight_kg=8.14,
)
P.io = [
    dict(panel="right, in a recess 78.5 mm deep", what="USB type B", count=1),
    dict(panel="right, in a recess 78.5 mm deep", what="PHONO/LINE slide switch", count=1),
    dict(panel="right, in a recess 78.5 mm deep", what="RCA output, right (red) and left (white)", count=2),
    dict(panel="right, in a recess 78.5 mm deep", what="IEC C14 power inlet", count=1),
]
P.check(
    "pivot to spindle: measured against effective length less overhang",
    math.hypot(px - 181.3, py - 176.2),
    234.5 - 20.95,
    "M23",
    0.1,
)
P.check("platter diameter from five photos", 331.6, 331, "M23", 0.3)
P.check("depth with the hinge holders", 352.0 + 15.5, 368, "M23", 0.3)
P.check("height with the closed dust cover", 90.4 + 65.5, 156, "M23", 0.3)
P.check("width of the drawing at its own scale", 450.0, 450, "M23", 0.1)
P.check("pitch of the two RCA sockets, photo against drawing", 15.0, 15.0, "M4", 0.5)
P.check("foot measured over the folding rule in the photo", 77.0, 77.0, "R25", 1)

# ---- case ----------------------------------------------------------------------------------------------------------------
S = lambda z: r2(z + 71.1)  # height over the top face -> height over the underside of the foot blocks


def sym(points):
    return [[-a, b] for a, b in reversed(points)] + points


FRONTLINE = sym(
    [
        [83.5, S(-59.5)],
        [110.0, S(-70.5)],
        [112.5, 0],
        [189.0, 0],
        [191.0, S(-70.6)],
        [221.0, S(-45.4)],
        [223.0, S(-43)],
        [224.5, S(-40)],
        [225.0, S(-36.5)],
        [225.0, S(-34.3)],
    ]
)
SIDELINE = sym(
    [[150.2, 0], [152.6, S(-70.4)], [173.0, S(-43)], [174.8, S(-40.5)], [175.8, S(-38)], [176.0, S(-35.5)], [176.0, S(-34.3)]]
)
CHEEK = (
    [[-176.0, S(-35)], [-176.0, S(-4.7)]]
    + [
        [r2(-171.3 - 4.7 * math.cos(math.radians(a))), r2(S(-4.7) + 4.7 * math.sin(math.radians(a)))]
        for a in (15, 30, 45, 60, 75, 90)
    ]
    + [
        [r2(171.3 + 4.7 * math.sin(math.radians(a))), r2(S(-4.7) + 4.7 * math.cos(math.radians(a)))]
        for a in (0, 15, 30, 45, 60, 75, 90)
    ]
    + [[176.0, S(-35)]]
)
NOTCH = [[-81.6, S(-43.0)], [-76.9, S(-39.1)], [76.4, S(-39.1)], [80.9, S(-43.0)], [80.2, -2.0], [-80.9, -2.0]]
SIDE_SCREWS = (344.9, 250.85, 100.9, 7.0)  # y of the four screws in each side wall, 11.0 under the top face
WELLS = [
    (122.5, 337.0, "front slope"),
    (358.0, 337.0, "front slope"),
    (122.5, 15.0, "rear slope"),
    (358.0, 15.0, "rear slope"),
    (435.3, 60.6, "right slope"),
    (435.3, 291.5, "right slope"),
    (14.7, 60.6, "left slope"),
    (14.7, 291.5, "left slope"),
]
P.part(
    "tub",
    "Lower case with both side walls",
    "chassis",
    dict(w=W, d=D, h=ph(71.1, "R04+R24", "from the foot blocks up to the top face", 0.5)),
    dims=dict(
        side_wall_t=m4(2.9, "two lines along both sides: 2.83 and 3.1"),
        side_wall_corner_r=ph(4.7, "R04+SIDE", "upper front and rear corner", 0.4),
        slope_top_front=ph(-42.2, "M3+R04", "over the top face: the front and rear slope starts here, 2.5 in from the edge", 0.6),
        slope_foot_front=ph(24.0, "M3+R04", "the slope ends so far in from the front and rear edge", 0.6),
        slope_top_side=ph(-45.0, "R24+R95", "over the top face: the side slope starts here, 3.5 in from the edge", 1),
        slope_foot_side=ph(34.7, "R24+R25", "the slope ends so far in from the side", 0.8),
        belly_x0=ph(141.5, "R24+R95", "raised middle of the underside", 1.5),
        belly_x1=ph(308.5, "R24+R95", tol=1.5),
        belly_z=ph(-59.5, "R24+R95", "over the top face", 1.0),
        belly_ramp=ph(27.5, "R24+R95", "width of the ramp on both sides", 1.5),
        notch_y0=m4(94.4, "rear wall of the socket recess at its top; 95.1 at the bottom, 95.0 in two photos"),
        notch_y1=m4(256.9, "front wall at its top; 256.2 at the bottom"),
        notch_top=m4(-39.1, "ceiling of the recess over the top face"),
        notch_depth=ph(78.5, "R25+R04", "from the side wall to the socket panel, checked on the folding rule", 0.5),
        notch_corner_w=m4(4.5),
        notch_corner_h=m4(3.8),
        notch_inner_r=ph(6.0, "R24+R25", "upright corners beside the socket panel", 1),
        screw_well_dia=ph(8.4, "R24+R95", "deep round holes in the slopes", 0.4),
        dark_hole_dia=ph(9.0, "R95", "two blind holes in the underside", 1),
    ),
    profile=dict(
        kind="solids",
        base="underside of the foot blocks, 19.3 above the desk",
        solids=[dict(pts=FRONTLINE, d=352, within=dict(pts=SIDELINE, d=460, turn=90))]
        + [dict(pts=CHEEK, d=2.9, at=[x, 0, 0], turn=90, round=0.45) for x in (-223.55, 223.55)]
        + [dict(pts=NOTCH, d=80, at=[186.5, 0, 0], turn=90, cut=True)]
        + [dict(cyl=[8.4, 45], at=[r2(x - 225), r2(y - 176), -10], cut=True) for x, y, _ in WELLS]
        + [dict(cyl=[9.0, 14], at=[-119.5, -7.3, -4], cut=True), dict(cyl=[9.0, 24], at=[27.8, -48.3, -4], cut=True)]
        + [
            dict(
                rz=[[0, 0], [1.55, 0], [1.55, 1.7], [2.9, 3.4], [2.9, 4.0], [0, 4.0]],
                at=[s * 221.2, r2(y - 176), S(-11.0)],
                axis=[s, 0, 0],
                cut=True,
            )
            for s in (-1, 1)
            for y in SIDE_SCREWS
        ],
        c="photo",
        src="R04+R24+R95+M3",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#b4b7ba",
    finish="fine metallic silver paint, satin",
    detail=[
        "One silver piece: the underside with its four slopes and, without a seam, the two side walls that rise to the top face (2.9 thick, edges a little rounded).",
        "Four foot blocks run into a raised belly by two ramps; the belly reaches over the whole depth.",
        "On the right a recess 162 mm wide and 78.5 mm deep holds the sockets; it is open to the right and below, its two upper corners are cut off, the upright inner corners have a radius of 6.",
        "Eight round wells in the slopes go up to the case screws (four seen, the others by symmetry).",
    ],
    refs=[
        ("R04", "right side: side wall, bend, slopes, recess"),
        ("R24", "bottom at the socket side"),
        ("R95", "belly, ramps, slopes, wells"),
        ("R25", "recess with a folding rule"),
        ("M3", "outline of the right side"),
        ("SIDE", "metallic paint"),
        ("OWN2", "left side wall of a second unit"),
    ],
    build=[
        "Pull the front outline through the depth and keep only what lies inside the side outline.",
        "Add the two side walls, round their edges.",
        "Cut the recess, the screw wells and the two blind holes.",
    ],
    unknown=["walls and ribs inside", "the rear slope: only its end is seen from below"],
)
HOUSE_LINE = (
    [[-176.0, 0], [-176.0, 30.1]]
    + [
        [r2(-171.8 - 4.2 * math.cos(math.radians(a))), r2(30.1 + 4.2 * math.sin(math.radians(a)))]
        for a in (15, 30, 45, 60, 75, 90)
    ]
    + [
        [r2(171.8 + 4.2 * math.sin(math.radians(a))), r2(30.1 + 4.2 * math.cos(math.radians(a)))]
        for a in (0, 15, 30, 45, 60, 75, 90)
    ]
    + [[176.0, 0]]
)
P.part(
    "housing",
    "Black housing",
    "chassis",
    dict(
        w=m4(444.2, "between the silver side walls"),
        d=D,
        h=ph(34.3, "FRONT+R95", "black front wall down to the silver part", 0.4),
    ),
    dims=dict(
        top_edge_r=ph(4.2, "R08+OWN1", "rounded front edge, from the gap line to the front wall", 0.5),
        pocket_d=m4(343.0, "the face plate lies between two gap lines at 4.5 and 347.5"),
        gap_w=m4(0.5, "dark line between face plate and housing", 0.2),
        wall=est(3.0, "usual wall of a moulded housing", 1),
    ),
    profile=dict(
        kind="solids",
        base="34.3 under the top face",
        solids=[
            dict(pts=HOUSE_LINE, d=444.2, turn=90),
            dict(box=[450, 344.0, 20], r=0, at=[0, 0, 32.3], cut=True),
            dict(box=[438.0, 336.0, 26], r=2, at=[0, 0, 7.8], cut=True),
        ],
        c="photo",
        src="FRONT+OWN1+M4",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#17171a",
    finish="satin black",
    detail=[
        "It is the black front and rear wall and, with a rounded edge, the first 4.5 mm of the top.",
        "The face plate lies in it, a fine dark gap runs along the front and the rear.",
    ],
    refs=[
        ("OWN1", "rounded front edge and gap line"),
        ("FRONT", "black front wall between the silver walls"),
        ("R95", "front wall from below"),
        ("M4", "gap lines"),
        ("HERO", "front corner"),
    ],
    build=["Pull the side outline between the two silver walls.", "Let the face plate in, hollow below it."],
    unknown=["inside", "rear wall: no picture shows it straight on"],
)
P.part(
    "top_cover",
    "Face plate",
    "plate",
    dict(
        w=m4(444.2, "from side wall to side wall"),
        d=m4(343.0, "between the gap lines"),
        h=est(2.0, "usual aluminium sheet; its edge is not visible", 0.8),
    ),
    dims=dict(corner_r=est(0.5, "square corners in every picture", 0.4), gap_w=m4(0.5, "dark line in front and behind", 0.2)),
    look=dict(type="plate"),
    material="aluminium sheet (est)",
    colour="#19191a",
    finish="satin black, printing white",
    refs=[("M4", "outline and every opening"), ("TOP", "printing"), ("R06", "openings and screws"), ("OWN1", "surface close up")],
    build=["Flat plate.", "Cut one opening for every control from assembly.json.", "21 socket head screws lie flush in it."],
    unknown=["true thickness"],
)
P.part(
    "face_screw",
    "Screw of the face plate",
    "screw",
    dict(dia=ph(5.8, "R07+R08", "dark ring round the head: 21 of them", 0.2), h=est(3.0, "flat head and a bit of thread", 1)),
    dims=dict(
        opening_dia=ph(5.8, "R07+R08", "the countersink in the plate", 0.2),
        hex_af=ph(2.5, "R08", "six-sided socket across the flats", 0.3),
        socket_depth=est(1.2, "dark in every picture", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="3.0 under the top face",
        solids=[
            dict(cyl=[3.0, 2.0]),
            dict(rz=[[0, 0.9], [1.5, 0.9], [2.75, 2.5], [2.75, 2.9], [0, 2.9]]),
            dict(
                xy=[[r2(1.45 * math.cos(math.radians(60 * k))), r2(1.45 * math.sin(math.radians(60 * k)))] for k in range(6)],
                h=3,
                at=[0, 0, 1.7],
                cut=True,
            ),
        ],
        c="photo",
        src="R08",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2b2b2d",
    finish="black, a little shinier than the plate",
    refs=[("R08", "six-sided socket close up"), ("R07", "the same"), ("OWN1", "on a used unit"), ("TOP", "all 21 places")],
    build=["Countersunk head flush with the plate, six-sided socket."],
    unknown=["thread length"],
)
P.part(
    "side_screw",
    "Screw of the side wall",
    "screw",
    dict(dia=ph(5.7, "R04+SIDE", "outer edge of the countersunk head", 0.2), h=est(3.0, "head and a bit of thread", 1)),
    dims=dict(hex_af=ph(2.4, "SIDE", "six-sided socket", 0.3)),
    profile=dict(
        kind="solids",
        base="3.0 inside the wall",
        solids=[
            dict(cyl=[3.0, 2.0]),
            dict(rz=[[0, 0.9], [1.5, 0.9], [2.85, 2.6], [2.85, 3.0], [0, 3.0]]),
            dict(
                xy=[[r2(1.4 * math.cos(math.radians(60 * k))), r2(1.4 * math.sin(math.radians(60 * k)))] for k in range(6)],
                h=3,
                at=[0, 0, 1.8],
                cut=True,
            ),
        ],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8a84",
    finish="bright, countersunk; brass-coloured on one used unit",
    refs=[
        ("SIDE", "four heads close up"),
        ("R04", "the same on the review unit"),
        ("R05", "front one at an angle"),
        ("OWN2", "left side of a second unit"),
    ],
    build=["Countersunk head flush with the silver wall."],
    unknown=["thread length"],
)
P.part(
    "case_screw",
    "Case screw deep in its well",
    "screw",
    dict(dia=ph(6.0, "R24", "bright cross head at the bottom of the well", 0.6), h=est(2.5, "usual pan head", 0.8)),
    dims=dict(cross_w=ph(3.2, "R24", "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 1.6], [2.2, 2.5], [0, 2.5]]),
            dict(box=[3.2, 0.7, 2], at=[0, 0, 1.4], cut=True),
            dict(box=[0.7, 3.2, 2], at=[0, 0, 1.4], cut=True),
        ],
        c="photo",
        src="R24",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#a7a7a6",
    finish="bright zinc",
    refs=[("R24", "two heads in their wells"), ("R95", "wells at the front edge"), ("R25", "the same")],
    build=["Pan head with a cross recess, about 25 mm up in the well."],
    unknown=["how deep it sits"],
)


def footline():
    out = []
    for k in range(18):
        for r, a in ((38.5, 1.9), (38.5, 7.3), (38.5, 12.7), (38.5, 18.1), (37.6, 18.6), (37.6, 21.4)):
            out.append([r2(r * math.sin(math.radians(20 * k + a))), r2(-r * math.cos(math.radians(20 * k + a)))])
    return out


P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        dia=ph(77.0, "R24+R25", "over the folding rule and the solved cameras", 0.4),
        h=est(17.6, "its top is hidden behind the foot block; a small gap is seen from below", 1.0),
    ),
    dims=dict(
        ground_ring_outer_dia=ph(68.0, "R24+R04", "where the lower bevel ends", 0.6),
        ground_ring_inner_dia=ph(57.6, "R24+R25", "edge of the dish", 0.8),
        hub_dia=ph(19.2, "R24", "round hub in the dish", 0.8),
        hub_hole_dia=ph(13.5, "R24", "its hole", 0.8),
        bevel_h=ph(2.6, "R04", "lower bevel", 0.5),
        notches=ph(18, "R04+R95", "grip notches round the edge, 20 degrees apart: four seen on the near side", 1),
        notch_w=ph(1.9, "R04+R95", "dark upright lines", 0.5),
        dish_depth=est(9.0, "dark in every picture", 3),
    ),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(xy=footline(), h=13.4, at=[0, 0, 2.6]),
            dict(rz=[[28.8, 0], [34.0, 0], [35.4, 0.4], [38.5, 2.7], [28.8, 2.7], [28.8, 0]]),
            dict(rz=[[0, 15.9], [38.5, 15.9], [37.2, 17.6], [0, 17.6]]),
            dict(rz=[[0, -1], [28.8, -1], [28.8, 2.5], [26.5, 7.0], [16.0, 9.0], [0, 9.0]], cut=True),
            dict(rz=[[6.75, 3.4], [9.6, 3.4], [9.6, 9.5], [6.75, 9.5], [6.75, 3.4]]),
        ]
        + [
            dict(
                box=[2.2, 6, 2.0],
                at=[r2(8.2 * math.sin(math.radians(a))), r2(-8.2 * math.cos(math.radians(a))), 2.6],
                turn=a,
                cut=True,
            )
            for a in (20, 140, 260)
        ],
        c="photo",
        src="R24+R25+R04",
        tol=0.6,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#141416",
    finish="matt black",
    detail=[
        "A flat drum with a bevel to the ground ring, dished below, with a hub in the middle whose rim has three notches.",
        "It gives way under the thumb (soft damping).",
        "The manual draws an older foot with a narrow ring; every photo shows this one.",
    ],
    refs=[
        ("R24", "from below with a folding rule"),
        ("R25", "two feet from below"),
        ("R95", "grip notches, dish and hub at an angle"),
        ("R04", "from the side"),
    ],
    build=["Notched outline pulled up, bevel below, dish and hub from the profile."],
    unknown=["how it is fixed", "depth of the dish"],
)

# ---- socket recess on the right ------------------------------------------------------------------------------------------
pn = lambda v, how="panel laid flat from two photos", tol=0.25: photo(v, "R04+R01", how, tol)
PMID = (175.65, -55.45)  # middle of the panel: y, height over the top face


def pl(y, z):
    return [r2(PMID[0] - y), r2(PMID[1] - z)]  # place on the panel as seen from the right: x to the rear, y down


P.part(
    "socket_panel",
    "Socket panel",
    "plate",
    dict(
        w=m4(162.5, "between the two walls of the recess"),
        d=ph(32.7, "M4+R04", "from the ceiling to its lower edge", 0.5),
        h=est(2.0, "usual wall", 0.7),
    ),
    dims=dict(sunk=ph(78.5, "R25+R04", "behind the silver side wall", 0.5), corner_cut_w=m4(4.5), corner_cut_h=m4(3.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[pl(94.4, -43.0), pl(99.1, -39.1), pl(252.4, -39.1), pl(256.9, -43.0), pl(256.2, -71.8), pl(95.1, -71.8)],
                holes=[
                    [pl(229.9, -48.45), pl(241.9, -48.45), pl(241.9, -59.2), pl(229.9, -59.2)],
                    [pl(211.2, -50.6), pl(218.55, -50.6), pl(218.55, -55.6), pl(211.2, -55.6)],
                    [pl(110.65, -45.1), pl(141.3, -45.1), pl(141.3, -67.6), pl(110.65, -67.6)],
                ],
                h=2.0,
            )
        ],
        c="photo",
        src="R04+R01+M4",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="as the lower case",
    colour="#b4b7ba",
    finish="fine metallic silver paint, printing black",
    refs=[("R04", "straight on"), ("R01", "larger"), ("M4", "outline and sockets"), ("R25", "how deep it lies")],
    build=["Flat wall at the back of the recess with three openings and the holes of the RCA sockets."],
    unknown=["whether it is one piece with the lower case"],
)
P.part(
    "ac_inlet",
    "Power inlet IEC C14",
    "socket",
    dict(
        w=pn(30.65, "body, y 110.65 to 141.3"),
        hgt=pn(22.5, "body, 45.1 to 67.6 under the top face"),
        protrude=pn(1.0, "flange in front of the panel", 0.4),
    ),
    dims=dict(
        body_corner_r=pn(3.5, tol=0.5),
        cavity_w=pn(24.8),
        cavity_h=pn(17.0),
        cavity_corner_cut=pn(5.5),
        pin_pitch=pn(13.5, "two outer pins", 0.3),
        earth_pin_drop=pn(4.3, "the middle pin lies lower", 0.3),
        pin_w=est(2.0, "standard inlet", 0.2),
        pin_h=est(4.0, "standard inlet", 0.3),
        depth=est(17.0, "standard inlet", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(30.65, 22.5, 3.5),
                holes=[[[-12.4, -8.5], [12.4, -8.5], [12.4, 3.0], [6.9, 8.5], [-6.9, 8.5], [-12.4, 3.0]]],
                h=1.0,
            ),
            dict(
                xy=rrect(27.0, 19.6, 2.0),
                holes=[[[-12.4, -8.5], [12.4, -8.5], [12.4, 3.0], [6.9, 8.5], [-6.9, 8.5], [-12.4, 3.0]]],
                h=16.0,
                at=[0, 0, -16.0],
            ),
            dict(box=[25.5, 18.0, 1.0], at=[0, 0, -16.9], colour="#050505"),
        ]
        + [
            dict(box=[2.0, 4.0, 13.5], at=[x, y, -16.0], colour="#b9b9b6", metal=True)
            for x, y in ((-6.75, -1.95), (6.75, -1.95), (0, 2.35))
        ],
        c="photo",
        src="R04+R01",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#111112",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("R04", "straight on"), ("R01", "closer"), ("M4", "named and drawn"), ("R25", "from below")],
    build=["Use the shared IEC C14 inlet; two lower corners of the cavity are cut off, the earth pin lies lower."],
)
P.part(
    "inlet_screw",
    "Screw of the power inlet",
    "screw",
    dict(dia=pn(4.9), h=pn(1.5, "stands out of the panel", 0.4)),
    dims=dict(cross_w=pn(2.6, "cross recess", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.45, 0], [2.45, 0.7], [1.7, 1.5], [0, 1.5]]),
            dict(box=[2.6, 0.6, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.6, 2.6, 1.2], at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="R04+R01",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8c8c8b",
    finish="bright zinc",
    refs=[("R04", "left and right of the inlet"), ("R01", "closer")],
    build=["Pan head with a cross recess."],
    unknown=["thread"],
)
for side, y, c, word in (("l", 166.9, "#e9e7e2", "white"), ("r", 181.9, "#a5281f", "red")):
    P.part(
        f"rca_{side}",
        f'RCA output, {"left" if side == "l" else "right"}',
        "socket",
        dict(dia=pn(8.8, "barrel at the panel; 8.0 in front", 0.3), protrude=ph(6.4, "R25+R04", "length of the barrel", 0.4)),
        dims=dict(barrel_dia=pn(8.3), insulator_dia=pn(6.5), hole_dia=pn(3.4)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [3.25, 0],
                        [4.4, 0],
                        [4.4, 1.0],
                        [4.15, 1.2],
                        [4.15, 6.1],
                        [3.9, 6.4],
                        [3.35, 6.4],
                        [3.25, 6.2],
                        [3.25, 0],
                    ],
                    colour="#cda64b",
                    metal=True,
                ),
                dict(rz=[[1.7, 0], [3.25, 0], [3.25, 5.4], [1.7, 5.4], [1.7, 0]], colour=c),
                dict(cyl=[3.4, 1.0], colour="#17140c"),
            ],
            c="photo",
            src="R25+R04",
            tol=0.3,
        ),
        look=dict(type="socket", style="rca_red" if side == "r" else "rca_white"),
        material="gilt brass, coloured insulator",
        colour="#cda64b",
        finish=f"gold barrel, {word} insulator",
        standard="rca-socket",
        refs=[("R04", "both from the front"), ("R25", "length of the barrel from below"), ("R01", "closer"), ("M4", "place")],
        build=["Use the shared RCA socket with a gold barrel."],
    )
P.part(
    "line_switch",
    "PHONO/LINE switch",
    "switch",
    dict(
        w=pn(7.35, "opening, y 211.2 to 218.55"),
        hgt=pn(5.0, "opening, 50.6 to 55.6 under the top face"),
        protrude=ph(2.0, "R25+R04", "slider in front of the panel", 0.4),
    ),
    dims=dict(
        slider_w=pn(5.5, "y 211.8 to 217.3, it stands at LINE; the slider fills most of the opening", 0.5),
        travel=est(2.0, "usual small slide switch", 0.7),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[7.35, 5.0, 0.4], at=[0, 0, -3.0], colour="#060606"),
            dict(box=[3.6, 3.6, 5.0], at=[1.2, 0, -3.0], colour="#161617"),
        ],
        c="photo",
        src="R04+R01",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#161617",
    finish="black",
    motion=dict(
        kind="slide",
        axis="along the panel",
        travel_mm=est(2.0, "usual small slide switch", 0.7),
        positions=["PHONO (toward the front)", "LINE (toward the rear)"],
    ),
    refs=[("R04", "opening and slider"), ("R25", "how far it stands out"), ("M4", "drawn and named"), ("R01", "closer")],
    build=["Dark opening, short black slider in it."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=pn(12.0, "shell, y 229.9 to 241.9"),
        hgt=pn(10.75, "shell, 48.45 to 59.2 under the top face"),
        recess=est(0.3, "the shell ends flush with the panel", 0.4),
    ),
    dims=dict(
        opening_w=pn(9.7, "y 231.2 to 240.9"),
        opening_h=pn(8.4, "49.8 to 58.2"),
        tongue_w=est(5.6, "standard socket", 0.2),
        tongue_h=est(3.2, "standard socket", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-6, -5.37], [6, -5.37], [6, 5.37], [-6, 5.37]],
                holes=[[[-3.0, -4.05], [3.0, -4.05], [4.85, -2.2], [4.85, 4.35], [-4.85, 4.35], [-4.85, -2.2]]],
                h=0.6,
            ),
            dict(
                xy=[[-6, -5.37], [6, -5.37], [6, 5.37], [-6, 5.37]],
                holes=[[[-3.0, -4.05], [3.0, -4.05], [4.85, -2.2], [4.85, 4.35], [-4.85, 4.35], [-4.85, -2.2]]],
                h=11.5,
                at=[0, 0, -11.5],
            ),
            dict(box=[10.5, 9.0, 0.5], at=[0, 0, -11.9], colour="#0b0b0b"),
            dict(box=[5.6, 3.2, 9.5], at=[0, 0.3, -11.5], colour="#121213"),
        ],
        c="photo",
        src="R04+R01",
        tol=0.4,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black tongue",
    colour="#b9b7ad",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("R04", "straight on"), ("R01", "closer"), ("M4", "drawn and named"), ("R25", "flush, from below")],
    build=["Use the shared USB-B socket; its two cut corners point up."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=ph(136.8, "R95+R24", "x 156.5 to 293.3", 1.5), d=ph(64.3, "R95+R24", "y 133.5 to 197.8", 1.5), h=est(0.1, "foil", 0.05)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[136.8, 64.3, 0.1], colour="#c9cbca"),
            dict(xy=rrect(134.0, 61.5, 0.5), holes=[rrect(133.0, 60.5, 0.4)], h=0.03, at=[0, 0, 0.1], colour="#1c1c1c"),
        ],
        c="photo",
        src="R95+R24",
        tol=1.5,
    ),
    look=dict(type="label"),
    material="silver foil",
    colour="#c9cbca",
    finish="satin silver, black printing",
    printed=[
        "WARNING",
        "CAUTION",
        "MADE IN TAIWAN",
        "maker logo (leave blank)",
        "model name and ratings",
        "CE, FCC and bin signs",
    ],
    refs=[("R95", "at an angle, whole label"), ("R24", "upper half close up"), ("R25", "the same")],
    build=["Thin plate on the belly with a black line frame; its text is turned a quarter: it reads from the socket side."],
    unknown=["small text"],
)
P.part(
    "barcode_label",
    "Serial number label",
    "label",
    dict(w=ph(73.8, "R95+R24", "x 220 to 293.8", 1.5), d=ph(14.1, "R95+R24", "y 200.2 to 214.3", 1.5), h=est(0.1, "paper", 0.05)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[73.8, 14.1, 0.1], colour="#ececea")]
        + [
            dict(box=[w, 8.6, 0.03], at=[r2(-33.0 + x), 1.5, 0.1], colour="#101010")
            for x, w in (
                (0, 0.9),
                (1.8, 0.5),
                (3.2, 1.2),
                (5.4, 0.5),
                (6.6, 0.9),
                (8.6, 0.5),
                (10.1, 1.3),
                (12.4, 0.5),
                (13.7, 0.9),
                (15.6, 1.2),
                (17.7, 0.5),
                (19.2, 0.9),
                (21.1, 0.5),
                (22.5, 1.2),
                (24.8, 0.9),
                (26.7, 0.5),
                (28.0, 1.2),
                (30.3, 0.5),
                (31.8, 0.9),
                (33.7, 0.5),
                (35.2, 1.2),
                (37.3, 0.9),
                (39.1, 0.5),
                (40.6, 1.2),
                (42.8, 0.5),
                (44.3, 0.9),
                (46.2, 1.2),
                (48.4, 0.5),
                (49.8, 0.9),
                (51.7, 0.5),
                (53.2, 1.2),
                (55.4, 0.9),
                (57.3, 0.5),
                (58.8, 1.2),
                (61.0, 0.5),
                (62.5, 0.9),
            )
        ],
        c="est",
        src="R95+R24",
        tol=1.5,
    ),
    look=dict(type="label"),
    material="white paper",
    colour="#ececea",
    finish="matt, black bars",
    printed=["bar code", "serial number (leave out)"],
    refs=[("R95", "above the rating label"), ("R24", "bars and number")],
    build=["White strip with bars; invent no number, leave it blank."],
)

# ---- hinge holders on the rear wall --------------------------------------------------------------------------------------
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(
        w=m4(43.0, "flange, x 64.5 to 107.5 and 342.5 to 385.5"),
        hgt=ph(29.2, "R98+M3", "from 5.8 to 35 under the top face", 0.8),
        protrude=m4(15.48, "rear face of the box; the photos give 14.2", 1.3),
    ),
    dims=dict(
        box_w=m4(21.0, "x 75.5 to 96.5 and 353.5 to 374.5"),
        box_inside_w=m4(17.0, "x 77.5 to 94.5"),
        box_wall=m4(2.0),
        flange_protrude=ph(4.6, "R98+R06", "outer face of the flange", 0.5),
        slit_w=ph(28.9, "R98+R06", "open slit between flange and rear wall, x 71.6 to 100.5", 0.8),
        slit_d=ph(2.8, "R98+R06", tol=0.5),
        box_corner_r=ph(2.0, "R98", "upright rear corners", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is the middle of the flange",
        solids=[
            dict(box=[43.0, 29.2, 4.6]),
            dict(box=[28.9, 27.2, 3.0], at=[0, -1.1, -0.1], cut=True),
            dict(xy=[[-10.5, -14.6], [10.5, -14.6], [10.5, 14.6], [-10.5, 14.6]], h=9.4, at=[0, 0, 4.6]),
            dict(xy=[[-8.9, -14.6], [8.9, -14.6], [8.9, 14.6], [-8.9, 14.6]], h=1.5, at=[0, 0, 13.98]),
            dict(box=[17.0, 28.0, 11.6], at=[0, -1.5, 1.9], cut=True),
        ],
        c="drw",
        src="M4+M3",
        tol=0.8,
    ),
    look=dict(type="hinge"),
    material="black plastic",
    colour="#1b1b1c",
    finish="satin",
    detail=[
        "A flange on the wall with a box on it that is open at the top: the plug of the dust cover hinge drops into it from above.",
        "Between flange and rear wall an open slit.",
    ],
    refs=[
        ("M4", "both from above"),
        ("M3", "height and depth from the side"),
        ("R98", "right one from above, photo"),
        ("R06", "both from above, photo"),
        ("SIDE", "rear face beside the cover"),
    ],
    build=["Flange with a slit, box with an open top."],
    unknown=["screws and lower end: no picture from the rear"],
)

# ---- platter and what lies under it --------------------------------------------------------------------------------------
UN = lambda v, how=None, tol=0.5: photo(v, "R94+R93", how, tol)
P.part(
    "platter_well",
    "Recess round the platter",
    "ring",
    dict(
        dia=ph(334.4, "R94+R06", "edge of the opening in the face plate", 0.5),
        h=UN(8.6, "floor 6.7 under the top face, 2 thick", 0.8),
    ),
    dims=dict(
        opening_dia=ph(334.4, "R94+R06", "opening in the face plate", 0.5),
        ledge_dia=UN(315.0, "fine seam where the slope ends", 0.8),
        ledge_below_face=UN(6.7, tol=0.8),
        inner_dia=UN(299.8, "where the steel plate begins", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="8.7 under the top face",
        solids=[
            dict(
                rz=[
                    [149.9, 0],
                    [167.9, 0],
                    [167.9, 8.5],
                    [167.2, 8.6],
                    [157.6, 2.05],
                    [157.4, 1.8],
                    [157.2, 2.0],
                    [149.9, 2.0],
                    [149.9, 0],
                ]
            )
        ],
        c="photo",
        src="R94+R93",
        tol=0.8,
    ),
    look=dict(type="ring"),
    material="moulded plastic (est)",
    colour="#17171a",
    finish="satin black",
    refs=[("R94", "slope and ledge without the platter"), ("R93", "the same from the rear right"), ("R90", "whole recess")],
    build=["Revolve the ring; it closes the gap between face plate and steel plate."],
    unknown=["whether it is one piece with the black housing"],
)
cx, cy = float(CX), float(CY)
P.part(
    "motor_plate",
    "Steel plate over the motor",
    "panel",
    dict(dia=UN(299.6, "outer edge", 0.6), h=UN(5.7, "from 2.7 below to 3.0 above the top face", 0.8)),
    dims=dict(
        groove_outer_dia=UN(297.2, "fine groove inside the edge"),
        groove_inner_dia=UN(294.6),
        raised_ring_dia=UN(127.0, "where the raised ring round the motor begins"),
        motor_opening_dia=UN(98.8),
        flat_top_z=UN(1.2, "over the top face", 0.8),
        ring_top_z=UN(3.0, "over the top face", 0.8),
        hole_small_dia=UN(3.4, "two holes", 0.4),
        hole_dia=UN(5.5, "one hole", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="2.7 under the top face",
        solids=[
            dict(
                rz=[
                    [49.4, 3.9],
                    [49.4, 5.7],
                    [51.8, 5.7],
                    [56.0, 4.9],
                    [63.5, 3.9],
                    [146.7, 3.9],
                    [147.3, 3.3],
                    [147.6, 2.9],
                    [148.4, 2.6],
                    [148.8, 2.2],
                    [149.8, 1.5],
                    [149.8, 0],
                    [146, 0],
                    [146, 2.4],
                    [63, 2.4],
                    [51, 3.9],
                    [49.4, 3.9],
                ]
            ),
            dict(cyl=[3.4, 9], at=[r2(220.6 - cx), r2(50.2 - cy), 0], cut=True),
            dict(cyl=[3.4, 9], at=[r2(270.5 - cx), r2(79.3 - cy), 0], cut=True),
            dict(cyl=[5.5, 9], at=[r2(250.6 - cx), r2(55.6 - cy), 0], cut=True),
        ],
        c="photo",
        src="R94+R93",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="steel sheet, painted",
    colour="#3a3b3e",
    finish="fine grain, dark grey",
    refs=[("R94", "plate, raised ring, screws and holes"), ("R93", "the rear half"), ("R90", "whole plate")],
    build=["Revolve the sheet, bore the three holes."],
    unknown=["a small rectangular hole on the left, seen only from far away"],
)
P.part(
    "motor_screw",
    "Screw beside the motor, with washer",
    "screw",
    dict(dia=UN(6.4, "washer", 0.3), h=UN(5.2, "top 6.4 over the top face", 0.8)),
    dims=dict(head_dia=UN(5.3, tol=0.3), cross_w=UN(3.0, "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.2, 0],
                    [3.2, 0.7],
                    [2.7, 0.9],
                    [2.7, 1.6],
                    [3.0, 1.8],
                    [3.0, 2.3],
                    [2.65, 2.4],
                    [2.65, 4.4],
                    [2.1, 5.2],
                    [0, 5.2],
                ]
            ),
            dict(box=[3.0, 0.7, 2], at=[0, 0, 3.7], cut=True),
            dict(box=[0.7, 3.0, 2], at=[0, 0, 3.7], cut=True),
        ],
        c="photo",
        src="R94+R93",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfca",
    finish="bright, with spring washer",
    refs=[("R94", "three of the four"), ("R93", "the fourth")],
    build=["Pan head with a cross recess on a spring washer and a flat washer."],
)
P.part(
    "plate_screw",
    "Screw of the steel plate",
    "screw",
    dict(dia=UN(5.0, tol=0.4), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(cross_w=UN(2.7, "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.5, 1.2], [1.8, 2.0], [0, 2.0]]),
            dict(box=[2.7, 0.6, 2], at=[0, 0, 1.1], cut=True),
            dict(box=[0.6, 2.7, 2], at=[0, 0, 1.1], cut=True),
        ],
        c="photo",
        src="R94",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("R94", "six of them near the edge of the plate"), ("R93", "the ones at the rear")],
    build=["Pan head with a cross recess."],
    unknown=["the one at the far left is seen only from far away"],
)
oval = lambda x: [[r2(x + 2.5 * math.cos(2 * math.pi * i / 20)), r2(1.8 * math.sin(2 * math.pi * i / 20))] for i in range(20)]
P.part(
    "motor_rotor",
    "Rotor of the motor",
    "other",
    dict(dia=UN(92.6), h=UN(6.0, "top 4.7 over the top face; how far it goes down is hidden", 1)),
    dims=dict(
        middle_hole_dia=UN(38.6),
        oval_hole_w=UN(5.0, "two holes for the pins of the platter", 0.4),
        oval_hole_d=UN(3.6, tol=0.4),
        oval_hole_pitch=UN(47.0, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="1.3 under the top face",
        solids=[
            dict(xy=ring(46.3, 72), holes=[ring(19.3, 48), oval(-23.5), oval(23.5)], h=1.2, at=[0, 0, 4.8]),
            dict(rz=[[44.6, 0], [46.3, 0], [46.3, 5.0], [44.6, 5.0], [44.6, 0]]),
            dict(rz=[[17.0, -8], [18.6, -8], [19.3, 5.9], [18.2, 5.0], [17.0, -8]]),
        ],
        c="photo",
        src="R94",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#d9dad8",
    finish="bright, plated",
    refs=[("R94", "disc with its three holes"), ("M6", "the platter pins go into its holes")],
    build=["Shallow drum with a wide hole in the middle and two oval holes."],
    unknown=["what lies under it"],
)
P.part(
    "motor_hub",
    "Hub on the motor shaft",
    "other",
    dict(dia=UN(20.0, "flange", 0.8), h=UN(17.0, "from about 1 below to 16 above the top face", 2)),
    dims=dict(
        step_dia=UN(12.0, "the bore of the platter sits on it", 0.5),
        shaft_dia=UN(8.7, tol=0.4),
        shaft_top_z=UN(16.0, "over the top face, from the shift between base and end of the shaft", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="1.0 under the top face",
        solids=[
            dict(rz=[[0, -5], [10.0, -5], [10.0, 0], [6.0, 0], [6.0, 3.0], [4.35, 3.6], [4.35, 16.6], [3.95, 17.0], [0, 17.0]])
        ],
        c="photo",
        src="R94",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="brass",
    colour="#d8b95a",
    finish="turned, bright",
    refs=[("R94", "flange, step and shaft; the steel spindle stands in its end"), ("M6", "the platter is put on it")],
    build=["Revolve the profile."],
    unknown=["exact height of the step"],
)
ZCONE = lambda r: 1.4 + (165.8 - r) * (13.85 - 1.4) / (
    165.8 - 149.5
)  # cone of the platter over its own base, 0.8 over the top face
LEAN = math.atan2(13.85 - 1.4, 165.8 - 149.5)
SLOT0 = 2.85


def slot90(k):
    """one groove: a capsule of radius 1.9 that lies on the cone and dips 1.0 into it"""
    a = math.radians(SLOT0 + 4 * k)
    r0, r1 = 160.52, 153.4
    up = 0.9
    x = lambda r, h: [
        r2((r + h * math.sin(LEAN)) * math.sin(a)),
        r2(-(r + h * math.sin(LEAN)) * math.cos(a)),
        r2(ZCONE(r) + h * math.cos(LEAN)),
    ]
    way = [r2(-math.cos(LEAN) * math.sin(a)), r2(math.cos(LEAN) * math.cos(a)), r2(math.sin(LEAN))]
    L = (r0 - r1) / math.cos(LEAN)
    cap = [[r2(1.9 * math.cos(math.radians(q))), r2(1.9 * math.sin(math.radians(q)))] for q in (-90, -60, -30, 0)] + [
        [r2(1.9 * math.cos(math.radians(q))), r2(L + 1.9 * math.sin(math.radians(q)))] for q in (0, 30, 60, 90)
    ]
    return dict(rz=cap, at=x(r0, up), axis=way, cut=True)


hub = lambda a, r0, r1, w, h, z: dict(
    box=[w, r1 - r0, h],
    at=[r2((r0 + r1) / 2 * math.sin(math.radians(a))), r2(-(r0 + r1) / 2 * math.cos(math.radians(a))), z],
    turn=a,
)
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=ph(331.6, "R05+R08+R06+R07+HERO", "rim, five pictures; published 331", 0.3),
        h=ph(13.95, "R04+R01+R05", "from the lower edge of the rim, 0.8 over the top face, to the shoulder at 14.7", 0.4),
    ),
    dims=dict(
        published_dia=pub(331, "M23"),
        cone_top_dia=ph(299.0, "R06+R05", "bright shoulder beside the mat", 0.5),
        cone_angle_deg=ph(37.4, "R05+R06+FRONT", "slope of the cone", 1.0),
        groove_count=ph(90, "TOP+R06", "counted all round: one every 4 degrees", 0),
        groove_r_in=ph(152.0, "R05+R06+R07+R08", "inner end, from the spindle in plan", 0.3),
        groove_r_out=ph(162.0, "R05+R06+R07+R08", "outer end, from the spindle in plan", 0.3),
        groove_w=ph(3.35, "R07+R05+HERO", "on the cone", 0.2),
        groove_depth=est(1.0, "light and shade in the grooves: a shallow hollow", 0.4),
        first_groove_deg=ph(2.85, "HERO", "from the rear edge, clockwise, as the platter stands in this picture", 0.3),
        bore_dia=UN(12.0, tol=0.6),
        hub_dia=UN(92.0, "bare casting in the middle of the underside", 1),
        boss_dia=UN(24.0, tol=1),
        rim_inner_dia=UN(316.0, tol=2),
        pin_dia=UN(4.5, "two translucent pins", 0.4),
        pin_pitch=UN(46.6, tol=0.8),
        finger_hole_dia=UN(21.5, tol=0.6),
        finger_hole_rim_dia=UN(25.8, tol=0.6),
        finger_hole_r=UN(94.5, "middle of the hole from the spindle", 0.8),
        web=est(4.0, "usual casting", 1),
    ),
    profile=dict(
        kind="solids",
        base="0.8 over the top face",
        solids=[
            dict(
                rz=[
                    [6.0, -0.2],
                    [12.0, -0.2],
                    [13.2, 9.9],
                    [157.0, 9.9],
                    [158.0, 0.4],
                    [158.4, 0],
                    [165.7, 0],
                    [165.9, 0.2],
                    [165.9, 0.7],
                    [165.8, 1.4],
                    [149.5, 13.85],
                    [148.9, 13.95],
                    [6.0, 13.95],
                    [6.0, -0.2],
                ]
            )
        ]
        + [slot90(k) for k in range(90)]
        + [dict(cyl=[21.5, 30], at=[x, 0, -5], cut=True) for x in (-94.5, 94.5)]
        + [dict(rz=[[10.75, 8.0], [12.9, 8.0], [12.9, 10.0], [10.75, 10.0], [10.75, 8.0]], at=[x, 0, 0]) for x in (-94.5, 94.5)]
        + [hub(a, 12, 38, 3.6, 2.2, 7.8) for a in range(0, 360, 60)]
        + [
            dict(cyl=[7.0, 4.0], at=[r2(35 * math.sin(math.radians(a))), r2(-35 * math.cos(math.radians(a))), 6.0])
            for a in range(0, 360, 60)
        ]
        + [
            dict(rz=[[0, 1.2], [1.4, 1.2], [2.25, 2.4], [2.25, 10.0], [0, 10.0]], at=[x, 0, 0], colour="#dfe3c8")
            for x in (-23.3, 23.3)
        ],
        c="photo",
        src="R05+R06+R07+R08+R94",
        tol=0.4,
    ),
    look=dict(type="turntable_platter"),
    material="cast aluminium",
    colour="#c6c8ca",
    finish="cone and edge turned and brushed with a clear coat; the 90 grooves keep the rough cast surface, light grey",
    detail=[
        "No strobe dots: 90 shallow round-ended grooves lie on the cone, one every 4 degrees, about 12 long on the slope and 3.35 wide.",
        "The rim is a thin upright edge, 0.7 high, 1.3 from the edge of the opening.",
        "Underside: bare hub with six ribs, boss and two translucent pins that go into the oval holes of the rotor; two finger holes 94.5 from the middle.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("R27", "cone and grooves close up"),
        ("R07", "grooves beside the lit lamp"),
        ("HERO", "cone, shoulder and mat"),
        ("R94", "underside"),
        ("M6", "underside, drawn"),
        ("OWN1", "brushed cone on a used unit"),
    ],
    build=[
        "Revolve the profile.",
        "Take the 90 grooves out of the cone.",
        "Underside: ribs, posts, pins and the two finger holes.",
    ],
    unknown=["thickness of the web", "how the grooves stand to the finger holes"],
)


def sector_mat():
    f = lambda r, a: [r * math.cos(math.radians(a)), r * math.sin(math.radians(a))]
    q = math.degrees
    a0, a1 = q(math.asin(8 / 62)), 90 - q(math.asin(10.3 / 62))
    b0, b1 = q(math.asin(8 / 144)), 90 - q(math.asin(10.3 / 144))
    w = math.sqrt(24**2 - 8**2)
    P1 = (
        [f(62, a1 + (a0 - a1) * i / 14) for i in range(15)]
        + [[94.5 - w, 8.0]]
        + [[94.5 + 24 * math.cos(math.radians(t)), 24 * math.sin(math.radians(t))] for t in range(150, 20, -15)]
        + [[94.5 + w, 8.0]]
        + [f(144, b0 + (b1 - b0) * i / 20) for i in range(21)]
    )
    return [[[r2(sx * x), r2(sy * y)] for x, y in P1] for sx in (1, -1) for sy in (1, -1)]


P.part(
    "platter_damping",
    "Damping mat under the platter",
    "other",
    dict(dia=UN(304.0, "black rubber on the underside", 3), h=est(1.6, "thin rubber, its edges stand up a little", 0.6)),
    dims=dict(
        inner_dia=UN(98.0, "edge round the bare hub", 2),
        sector_r_in=UN(62.0, "fine line round four fields", 1.5),
        sector_r_out=UN(144.0, tol=1.5),
        gap_w=UN(20.6, "between two fields", 1.5),
        ring_round_finger_hole_r=UN(24.0, tol=1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ring(152.0, 90), holes=[ring(49.0, 48), ring(12.9, 32, -94.5), ring(12.9, 32, 94.5)], h=1.2, at=[0, 0, 0.4])
        ]
        + [dict(xy=q, h=0.45) for q in sector_mat()],
        c="photo",
        src="R94",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="rubber",
    colour="#1f2022",
    finish="matt, four fields with a fine edge",
    refs=[("R94", "whole underside"), ("M6", "underside, drawn")],
    build=["Ring with two holes; four fields a little proud of it."],
    unknown=["thickness"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(
        dia=ph(297.8, "R05+R06+R07+TOP", "edge of the felt", 0.6),
        h=ph(2.55, "R04+R05+TOP", "from 14.75 to 17.3 over the top face", 0.5),
    ),
    dims=dict(
        hole_dia=est(7.4, "close round the 6.94 spindle in every picture", 0.3),
        ring_outer_dia=ph(274.8, "TOP", "thin printed ring; 275.2 on the review unit", 0.4),
        ring_w=ph(1.35, "TOP", "light ring; only .3 wide on the review unit", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.7, 0], [148.7, 0], [148.9, 0.4], [148.9, 2.1], [148.5, 2.55], [3.7, 2.55], [3.7, 0]])],
        c="photo",
        src="R05+R06",
        tol=0.5,
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1c1c1e",
    finish="black felt with short fibres",
    refs=[
        ("TOP", "mat with its ring"),
        ("R06", "the same, photo"),
        ("R27", "fibres close up"),
        ("OWN4", "edge of the felt on a used unit"),
        ("R90", "mat on its own"),
    ],
    build=["Flat disc with softly rounded edges.", "One thin printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(
        dia=ph(6.94, "R04+R27+HERO", tol=0.15), h=ph(12.0, "R04+SIDE", "from the top of the mat at 17.3 to the tip at 29.3", 0.4)
    ),
    dims=dict(cone_base_h=ph(7.7, "R04+SIDE", "over the mat", 0.3), dome_dia=ph(2.0, "R04+R27", "polished round tip", 0.3)),
    profile=dict(
        kind="solids",
        base="top of the slip mat",
        solids=[dict(rz=[[0, -3.5], [3.47, -3.5], [3.47, 7.7], [1.05, 11.6], [0.75, 11.9], [0, 12.0]])],
        c="photo",
        src="R04+SIDE+R27",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfd0d0",
    finish="polished; it mirrors the black mat, so it looks dark below its cone",
    refs=[
        ("R27", "cone and tip close up"),
        ("R94", "spindle in the brass hub"),
        ("HERO", "on the mat"),
        ("FRONT", "from the front"),
    ],
    build=["Revolve the profile."],
)

# ---- power knob ----------------------------------------------------------------------------------------------------------
PWX, PWY = ph(38.0, "R08+R06+R05", "middle of the cap", 0.2), ph(295.8, "R08+R06+R05", "middle of cap and sleeve", 0.2)
W0, W1 = 18.0, 108.0
P.part(
    "power_sleeve",
    "Power knob, metal sleeve",
    "knob",
    dict(dia=ph(30.4, "R08+R05+HERO", "at the top face", 0.3), h=ph(17.8, "R05+HERO+FRONT", "upper bright edge", 0.4)),
    dims=dict(
        top_dia=ph(28.8, "R05+HERO+FRONT", tol=0.3),
        opening_dia=ph(32.2, "R08+R06", "hole in the face plate, middle at (37.94, 295.68)", 0.3),
        edge_bevel=ph(0.4, "R05+FRONT", "bright bevel at the upper edge", 0.2),
        window_a0=ph(W0, "TOP+R06", "window from here, degrees from the rear edge", 2),
        window_a1=ph(W1, "TOP+R06+HERO", "to here", 2),
        window_z0=ph(0.5, "HERO+R05", tol=0.4),
        window_z1=ph(14.8, "HERO+R05", tol=0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [13.2, -3.0],
                    [15.6, -3.0],
                    [15.6, -1.6],
                    [15.25, -1.2],
                    [15.2, 0],
                    [14.45, 17.3],
                    [14.1, 17.8],
                    [13.2, 17.8],
                    [13.2, -3.0],
                ]
            ),
            dict(xy=sector(12.0, 17.0, W0, W1), h=14.3, at=[0, 0, 0.5], cut=True),
        ],
        c="photo",
        src="R05+HERO+FRONT+R08",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#b3b5b8",
    finish="satin silver, bright upper edge and bright foot ring",
    detail=[
        "It gets a little narrower toward the top.",
        "A quarter of it, toward the platter, is the milky window of the strobe lamp.",
    ],
    refs=[
        ("HERO", "sleeve with the lit window"),
        ("R05", "the window switched off"),
        ("R08", "foot ring in its hole"),
        ("FRONT", "satin surface"),
        ("OWN1", "used unit"),
    ],
    build=["Revolve the sleeve, cut the window opening."],
    unknown=["how deep it goes into the case"],
)


def ribs(ro, ri, n, share=0.5):
    out = []
    for k in range(n):
        for r, a in ((ri, 0.02), (ro, 0.5 - share / 2), (ro, 0.5 + share / 2), (ri, 0.98)):
            t = 2 * math.pi * (k + a) / n
            out.append([r2(r * math.sin(t)), r2(-r * math.cos(t))])
    return out


P.part(
    "power_cap",
    "Power knob, cap",
    "knob",
    dict(
        dia=ph(27.8, "R08+R06+R05", "over the ribs", 0.3),
        h=ph(3.0, "R08+R05", "from the sleeve at 17.8 to the face at 20.8", 0.4),
    ),
    dims=dict(
        face_dia=ph(24.94, "R08+R06+R05", tol=0.2),
        ribs=ph(91, "R08", "fine upright ribs, counted on the visible half", 3),
        rib_depth=est(0.4, "looks like it in the close-up", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="upper edge of the sleeve",
        solids=[
            dict(cyl=[26.2, 1.0], at=[0, 0, -0.6]),
            dict(xy=ribs(13.9, 13.5, 91), h=1.7, at=[0, 0, 0.1]),
            dict(rz=[[0, 1.7], [13.6, 1.7], [13.1, 2.4], [12.47, 2.85], [12.0, 3.0], [0, 3.0]]),
        ],
        c="photo",
        src="R08+R05+R06",
        tol=0.3,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#19191b",
    finish="satin black, printing white",
    printed=["OFF", "ON", "POWER", "arc with an arrow head at both ends from OFF to ON"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=ph(
            43, "R06+R05+R94+R08+TOP+HERO", "the printing stands 43 degrees apart in two groups of three pictures: off and on", 3
        ),
    ),
    refs=[("R08", "ribs and printing close up"), ("R06", "turned the other way"), ("HERO", "at an angle"), ("TOP", "from above")],
    build=["Ribbed ring, flat face with a small bevel.", "The printing turns with the cap."],
)
P.part(
    "strobe_window",
    "Strobe lamp window",
    "lamp",
    dict(
        w=ph(14.5, "TOP+HERO", "seen from above, from 18 to 108 degrees", 0.6),
        d=ph(19.2, "TOP+HERO", "seen from above", 0.6),
        h=ph(14.3, "HERO+R05", "from 0.5 to 14.8 over the top face", 0.5),
    ),
    dims=dict(r=ph(15.0, "HERO+R05", "flush with the sleeve", 0.3)),
    profile=dict(
        kind="solids",
        base="0.5 over the top face; the point is the middle of the knob",
        solids=[
            dict(
                rz=[[13.6, 0], [15.12, 0], [14.55, 14.3], [13.6, 14.3], [13.6, 0]],
                within=dict(xy=sector(10.0, 18.0, W0, W1), h=30, at=[0, 0, -5]),
            )
        ],
        c="photo",
        src="HERO+R05+TOP",
        tol=0.4,
    ),
    look=dict(type="strobe_light"),
    light=dict(
        colour="#f4f7ff",
        where="the whole window glows evenly white and lights the grooves of the platter; switched off it is milky grey (#c9c9d2)",
    ),
    material="milky clear plastic",
    colour="#eef1f8",
    finish="smooth, flush with the metal",
    refs=[
        ("HERO", "lit"),
        ("R05", "switched off"),
        ("TOP", "lit, from above"),
        ("FRONT", "edge of the lit window"),
        ("M4", 'named "Power switch & strobe light"'),
    ],
    build=["Quarter ring that fills the opening of the sleeve."],
    unknown=["lamp behind it"],
)

# ---- start, speed, lamp, adapter -----------------------------------------------------------------------------------------
B8 = lambda v, how=None, tol=0.2: photo(v, "R08+HERO", how, tol)
frame = lambda w, d, r, iw, id_, ir=0.4: dict(xy=rrect(w, d, r), holes=[rrect(iw, id_, ir)])
P.part(
    "start_frame",
    "Frame of the START/STOP key",
    "bezel",
    dict(w=m4(41.9), d=m4(23.9), h=est(3.0, "depth of the frame is dark in every picture", 1)),
    dims=dict(
        opening_w=m4(42.13, "x 12.95 to 55.08"),
        opening_d=m4(24.09, "y 317.94 to 342.03"),
        opening_corner_r=B8(1.2, tol=0.4),
        hole_w=m4(39.4, tol=0.5),
        hole_d=m4(21.4, tol=0.5),
        rim_h=B8(0.35, "its rounded rim stands a little over the face", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="2.65 under the top face",
        solids=[
            dict(xy=rrect(41.9, 23.9, 1.2), holes=[rrect(40.6, 22.6, 0.8)], h=3.0, round=0.3),
            dict(xy=rrect(41.2, 23.2, 1.0), holes=[rrect(39.4, 21.4, 0.5)], h=2.4),
            dict(box=[40.5, 22.5, 0.6]),
        ],
        c="photo",
        src="R08+HERO+M4",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#151517",
    finish="satin black",
    refs=[("M4", "outline"), ("R08", "rim with its step, close up"), ("HERO", "at an angle"), ("OWN1", "used unit")],
    build=["Frame with a raised rounded rim and a lower inner step."],
    unknown=["depth"],
)
P.part(
    "start_key",
    "START/STOP key",
    "button",
    dict(
        w=m4(37.99, "x 15.17 to 53.16"),
        d=m4(20.0, "y 319.98 to 339.98"),
        h=B8(2.1, "over the top face, from the printed letters"),
    ),
    dims=dict(top_bevel=B8(0.35, "fine bright edge", 0.2), side_below_face=est(1.6, "the sides go down into the frame", 0.8)),
    profile=dict(
        kind="solids",
        base="top face; the sides go 1.6 below it",
        solids=[dict(inset=[[0, -1.6], [0, 1.75], [0.35, 2.1]], w=37.99, d=20.0, r=0.35)],
        c="photo",
        src="R08+HERO+M4",
        tol=0.3,
    ),
    look=dict(type="button", style="metal_top framed"),
    material="aluminium cap (est)",
    colour="#1e1f21",
    finish="brushed along its length, black, printing white",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START", "line", "STOP"],
    refs=[("R08", "brushed top and printing"), ("HERO", "key in its frame"), ("M4", "outline"), ("OWN1", "dusty used key")],
    build=["Flat cap with a fine bevel, brushed from left to right."],
)
P.part(
    "speed_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=m4(47.1), d=m4(9.95), h=est(3.0, "dark in every picture", 1)),
    dims=dict(
        opening_w=m4(47.31, "x 59.52 to 106.83"),
        opening_d=m4(10.16, "y 331.87 to 342.03"),
        opening_corner_r=B8(0.8, tol=0.3),
        key_hole_w=m4(20.9, tol=0.4),
        key_hole_d=m4(6.5, tol=0.4),
        post_w=B8(1.0, "small upright bar between the keys", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="2.9 under the top face",
        solids=[
            dict(xy=rrect(47.1, 9.95, 0.8), holes=[rrect(45.6, 8.2, 0.5)], h=3.0, round=0.2),
            dict(box=[45.6, 8.2, 1.2]),
            dict(xy=rrect(45.7, 8.3, 0.5), holes=[rrect(44.4, 6.6, 0.4)], h=2.3),
            dict(box=[1.0, 6.7, 3.0], at=[0, 0, 0]),
        ],
        c="photo",
        src="R08+HERO+M4",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#151517",
    finish="satin black",
    refs=[("M4", "outline and keys"), ("R08", "frame, keys and bar between them"), ("HERO", "at an angle")],
    build=["Frame with a lower inner step and a small bar in the middle."],
    unknown=["depth"],
)
for n, s in ((33, -1), (45, 1)):
    P.part(
        f"speed_key_{n}",
        f"Speed key {n}",
        "button",
        dict(
            w=m4(20.5, "x 61.42 to 81.92" if n == 33 else "x 84.42 to 104.92"),
            d=m4(5.99, "y 333.98 to 339.97"),
            h=B8(1.45, "over the top face, from the printed figures"),
        ),
        dims=dict(
            window_w=B8(3.1, tol=0.2),
            window_d=B8(1.5, tol=0.2),
            window_x=B8(s * 6.55, "middle of the window from the middle of the key", 0.4),
            top_bevel=B8(0.3, tol=0.15),
            side_below_face=est(1.4, "the sides go down into the frame", 0.7),
        ),
        profile=dict(
            kind="solids",
            base="top face; the sides go 1.4 below it",
            solids=[
                dict(inset=[[0, -1.4], [0, 1.15], [0.3, 1.45]], w=20.5, d=5.99, r=0.3),
                dict(
                    box=[3.1, 1.5, 0.1],
                    at=[s * 6.55, 0, 1.4],
                    colour="#efeaff" if n == 33 else "#55585c",
                    **(dict(glow=1.0) if n == 33 else {}),
                ),
            ],
            c="photo",
            src="R08+HERO+M4",
            tol=0.3,
        ),
        look=dict(type="button", style="slim metal_top"),
        material="aluminium cap (est), clear window",
        colour="#1e1f21",
        finish="brushed along its length, black, printing white",
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "usual push button", 0.4)),
        printed=[str(n)],
        refs=[("R08", "both keys, 33 lit"), ("HERO", "at an angle, 33 lit"), ("M4", "outline"), ("R09", "lit in the dark")],
        build=[
            "Flat cap with a fine bevel.",
            f'The small window near the {"left" if n == 33 else "right"} end lights white-violet when {n} is chosen; switched off it is dark grey.',
        ],
    )
    P.parts[f"speed_key_{n}"]["light"] = None
P.part(
    "light_pod",
    "Plate of the stylus lamp",
    "bezel",
    dict(w=m4(26.8, "x 266.85 to 293.65"), d=m4(15.31, "y 320.82 to 336.13"), h=est(2.6, "dark gap round it", 1)),
    dims=dict(
        opening_w=m4(27.41, "x 266.56 to 293.97"),
        opening_d=m4(15.91, "y 320.54 to 336.45"),
        opening_corner_r=m4(7.9, "round ends"),
        lamp_hole_dia=m4(10.41),
        button_hole_dia=m4(6.6),
        hole_pitch=ph(11.31, "R07+R27", "lamp to button", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="2.6 under the top face",
        solids=[
            dict(xy=pill(26.8, 15.31), holes=[ring(5.205, 36, -5.42, 0.15), ring(3.3, 30, 5.89, 0.3)], h=2.6),
            dict(xy=pill(27.5, 16.0), h=0.6, at=[0, 0, -0.6], colour="#070707"),
        ],
        c="drw",
        src="M4",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#1b1b1d",
    finish="as the face plate, flush with it, a fine dark gap round it",
    refs=[("M4", "outline and two holes"), ("R07", "close up"), ("HERO", "at an angle"), ("R12", "lamp raised")],
    build=["Pill-shaped plate with two holes, level with the face."],
)
P.part(
    "stylus_light",
    "Stylus lamp",
    "lamp",
    dict(dia=ph(9.52, "R07+R27+R05", tol=0.15), h=ph(26.55, "R07+R27+R05+SIDE", "raised, over the top face", 0.4)),
    dims=dict(
        slot_w=ph(3.5, "R12+R01", "light opening in the side toward the spindle", 0.6),
        slot_h=ph(8.0, "R12+R01", tol=0.8),
        slot_below_top=ph(2.8, "R12+R01", tol=0.6),
        slot_dir_deg=ph(325, "R12+R07", "the light falls toward the spindle; degrees from the rear edge", 8),
        edge_bevel=ph(0.35, "R07", "fine bevel round the top", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face; the post goes on below it",
        solids=[
            dict(rz=[[0, -2.4], [4.76, -2.4], [4.76, 26.2], [4.4, 26.55], [0, 26.5]]),
            dict(
                box=[3.5, 4, 8.0],
                at=[r2(4.4 * math.sin(math.radians(325))), r2(-4.4 * math.cos(math.radians(325))), 15.75],
                turn=-35,
                cut=True,
            ),
            dict(
                box=[3.3, 0.6, 7.8],
                at=[r2(2.7 * math.sin(math.radians(325))), r2(-2.7 * math.cos(math.radians(325))), 15.85],
                turn=-35,
                colour="#ffb066",
                glow=3.0,
            ),
        ],
        c="photo",
        src="R07+R27+R12",
        tol=0.4,
    ),
    look=dict(type="target_light"),
    material="aluminium",
    colour="#c3c4c5",
    finish="fine turned, bright flat top",
    motion=dict(kind="pop up", axis="z", travel_mm=est(26.5, "sinks until its top is level with the plate", 2)),
    refs=[
        ("R12", "light opening close up"),
        ("R07", "post and lit platter"),
        ("R27", "lit from the front"),
        ("HERO", "post in its plate"),
        ("M4", 'named "Target light"'),
    ],
    build=[
        "Post with a flat top and an upright light opening near its top.",
        "Warm orange light falls from the opening on the record.",
    ],
    unknown=["lamp inside"],
)
P.part(
    "light_button",
    "Button of the stylus lamp",
    "button",
    dict(dia=ph(5.96, "R07+R27+R05", tol=0.15), h=ph(4.27, "R07+R27+R05", "over the top face", 0.3)),
    dims=dict(edge_bevel=ph(0.3, "R07", tol=0.15)),
    profile=dict(
        kind="solids",
        base="top face; it goes on below it",
        solids=[dict(rz=[[0, -2.4], [2.98, -2.4], [2.98, 3.97], [2.68, 4.27], [0, 4.25]])],
        c="photo",
        src="R07+R27",
        tol=0.3,
    ),
    look=dict(type="button", style="metal round"),
    material="aluminium",
    colour="#c3c4c5",
    finish="fine turned",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("R07", "close up"), ("HERO", "beside the post"), ("M4", "circle"), ("R12", "behind the lamp")],
    build=["Revolve the profile."],
)
P.part(
    "ep_seat",
    "Seat of the 45 adapter",
    "ring",
    dict(dia=m4(42.66), h=est(6.4, "as deep as the adapter", 2)),
    dims=dict(opening_dia=m4(42.1, "edge in the face plate"), wall_dia=m4(41.7)),
    profile=dict(
        kind="solids",
        base="6.4 under the top face",
        solids=[dict(rz=[[0, 0], [21.6, 0], [21.6, 5.6], [21.05, 6.3], [20.85, 5.9], [20.85, 0.8], [0, 0.8]])],
        c="drw",
        src="M4",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="as the face plate",
    colour="#121213",
    finish="satin black, a fine bevel round the edge",
    refs=[("M4", "circles"), ("R06", "double edge round the disc"), ("OWN1", "used unit")],
    build=["Round well with a bevelled edge."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "Adapter for 45 rpm records",
    "other",
    dict(dia=m4(39.25), h=est(6.0, "usual height of a metal adapter", 2)),
    dims=dict(
        top_face_dia=ph(38.36, "R06+TOP+R05", "where the bevel ends", 0.1),
        hole_dia=m4(7.25),
        hole_bevel_dia=m4(9.2),
        top_under_face=ph(0.28, "R06+TOP+R05", "its top lies a little under the top face", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="6.3 under the top face",
        solids=[
            dict(rz=[[3.625, 0], [19.2, 0], [19.625, 0.4], [19.625, 5.55], [19.18, 6.0], [4.6, 6.0], [3.625, 5.1], [3.625, 0]])
        ],
        c="photo",
        src="R06+TOP+R05",
        tol=0.3,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#cbcccd",
    finish="turned in fine circles, bright bevels",
    refs=[
        ("TOP", "turned top with its hole"),
        ("HERO", "lying in its seat"),
        ("M4", "circles"),
        ("R90", "on its own"),
        ("FRONT", "at a low angle"),
    ],
    build=["Turned disc with a bevelled hole; it lies loose in its seat."],
    unknown=["its full height"],
)

# ---- start time, stop time, range, reset ---------------------------------------------------------------------------------
KN = lambda v, how=None, tol=0.15: photo(v, "R07+R27+R05", how, tol)
KNOB = [
    [0, -0.87],
    [7.55, -0.87],
    [7.56, 0.1],
    [7.33, 1.2],
    [7.02, 1.7],
    [6.5, 2.2],
    [6.3, 2.7],
    [6.07, 3.2],
    [5.9, 3.75],
    [5.67, 4.3],
    [5.5, 4.8],
    [5.36, 5.3],
    [5.27, 5.8],
    [5.17, 6.3],
    [5.11, 6.85],
    [5.07, 7.4],
    [4.95, 7.9],
    [4.61, 8.42],
    [0, 8.5],
]
SIDE_ON = [
    [4.0, 8.35],
    [4.75, 8.25],
    [5.25, 7.2],
    [5.36, 6.2],
    [5.55, 5.2],
    [5.9, 4.2],
    [6.3, 3.2],
    [6.0, 2.9],
    [4.0, 2.9],
]  # white line down the flank
P.part(
    "knob",
    "START TIME / STOP TIME knob",
    "knob",
    dict(dia=KN(15.12, "foot"), h=KN(8.42, "edge of its top over the top face")),
    dims=dict(
        top_dia=KN(9.22),
        opening_dia=KN(17.8, "hole in the face plate, a dark line; 18.9 in the drawing", 0.3),
        line_w=KN(1.25, "raised white line", 0.15),
        line_rise=KN(0.3, tol=0.15),
        line_len_top=KN(5.4, "from the middle to the edge", 0.4),
        seat_dia=KN(17.4, "dished ring between hole and knob", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face; its foot goes 0.87 below it",
        solids=[
            dict(rz=KNOB),
            dict(box=[1.25, 4.0, 0.6], at=[0, -2.3, 8.2], colour="#f1f1ef"),
            dict(cyl=[1.25, 0.6], at=[0, -0.3, 8.2], colour="#f1f1ef"),
            dict(side=[[-u, z] for u, z in SIDE_ON], w=1.25, colour="#f1f1ef"),
        ],
        c="photo",
        src="R07+R27+R04",
        tol=0.25,
    ),
    look=dict(type="knob", style="pointer_line"),
    material="plastic",
    colour="#161617",
    finish="satin black, hollow flank, flat top",
    detail=[
        "A raised white line runs from the middle of the top over the edge and down the flank, where it ends in a point.",
        "The maker's own pictures show an earlier unit with taller ribbed knobs; every photo of a sold unit shows this one.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=KN(302, "from the thin mark at 208 to the thick one at 150 degrees", 6)),
    refs=[
        ("R07", "both knobs close up"),
        ("R27", "from the front, flank and line"),
        ("R04", "outline from the side"),
        ("M4", "place and size"),
        ("R05", "at an angle"),
    ],
    build=["Revolve the profile.", "Raised white line over top and flank."],
)
P.part(
    "knob_seat",
    "Dished ring round a knob",
    "ring",
    dict(dia=KN(17.4, tol=0.4), h=est(1.4, "the ring falls a little toward the knob", 0.5)),
    dims=dict(inner_dia=KN(15.6, tol=0.4)),
    profile=dict(
        kind="solids",
        base="1.5 under the top face",
        solids=[dict(rz=[[0, 0], [8.7, 0], [8.7, 1.4], [8.3, 1.35], [7.8, 0.7], [0, 0.6]])],
        c="est",
        src="R07+R27",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin, as the face plate",
    refs=[("R07", "grey ring and dark line round the knob"), ("R27", "the same from the front"), ("M4", "circle")],
    build=["Shallow dish that closes the hole round the knob."],
    unknown=["depth"],
)
P.part(
    "range_key",
    "RANGE key",
    "button",
    dict(
        w=m4(27.2, "x 358.71 to 385.91"),
        d=m4(7.51, "y 250.84 to 258.35"),
        h=photo(1.53, "R07", "over the top face, from the printed letters", 0.2),
    ),
    dims=dict(
        opening_w=m4(27.97, "x 358.32 to 386.29"),
        opening_d=m4(8.29, "y 250.45 to 258.74"),
        top_w=m4(26.21),
        top_d=m4(6.53),
        side_below_face=est(2.2, "dark gap round it", 1),
    ),
    profile=dict(
        kind="solids",
        base="top face; the sides go 2.2 below it",
        solids=[dict(inset=[[0, -2.2], [0, 1.0], [0.49, 1.53]], w=27.2, d=7.51, r=0.3)],
        c="drw",
        src="M4+R07",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#19191a",
    finish="satin black, bevelled edge, printing white",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.4)),
    printed=["RANGE"],
    refs=[("R07", "close up"), ("M4", "outline and top"), ("R05", "at an angle"), ("HERO", "half hidden by the arm")],
    build=["Box with a bevelled top edge."],
)
P.part(
    "reset_key",
    "RESET key",
    "button",
    dict(
        w=m4(27.2, "x 393.42 to 420.62"),
        d=m4(7.52, "y 327.77 to 335.29"),
        h=photo(1.45, "R07+HERO", "over the top face, from the printed letters", 0.2),
    ),
    dims=dict(
        opening_w=m4(28.01, "x 392.99 to 421.00"),
        opening_d=m4(8.29, "y 327.35 to 335.64"),
        top_w=m4(26.21),
        top_d=m4(6.49),
        black_top_w=photo(26.0, "R07+HERO", "black film on the milky key", 0.3),
        black_top_d=photo(6.3, "R07+HERO", tol=0.3),
        side_below_face=est(2.2, "as the RANGE key", 1),
    ),
    profile=dict(
        kind="solids",
        base="top face; the sides go 2.2 below it",
        solids=[
            dict(inset=[[0, -2.2], [0, 1.0], [0.49, 1.4]], w=27.2, d=7.52, r=0.3, colour="#eceeff", glow=1.6),
            dict(xy=rrect(25.9, 6.2, 0.2), h=0.05, at=[0, 0, 1.4], colour="#121214"),
        ],
        c="photo",
        src="R07+HERO+M4",
        tol=0.3,
    ),
    look=dict(type="button", style="slim lit_edge"),
    material="milky plastic with a black top film",
    colour="#e9ebf4",
    finish="satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.4)),
    printed=["RESET (clear letters in the black film)"],
    detail=[
        "Lit: bevel, sides and letters glow white with a violet tint, the top stays black.",
        "Switched off: bevel and sides are milky grey (#b9bbc4), the letters light grey.",
    ],
    refs=[
        ("HERO", "lit, close up"),
        ("R07", "lit"),
        ("R09", "lit in the dark"),
        ("M4", "outline and top"),
        ("OWN3", "on a used unit"),
    ],
    build=[
        "Milky box with a bevelled edge, black film on its top.",
        "Give the milky body a light of its own when the unit is on.",
    ],
)
P.parts["reset_key"]["light"] = None
P.part(
    "range_led",
    "Range light",
    "led",
    dict(dia=m4(3.0, "lens"), h=photo(0.35, "R07", "round top just over the face", 0.2)),
    dims=dict(opening_dia=m4(3.21)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, -1.5], [1.5, -1.5], [1.5, 0.05], [1.1, 0.28], [0, 0.35]])],
        c="photo",
        src="R07+M4",
        tol=0.2,
    ),
    look=dict(type="led"),
    material="milky plastic",
    colour="#8b8d92",
    finish="satin; lit white with a violet tint, switched off grey",
    refs=[("R07", "one lit, two dark"), ("R09", "lit in the dark"), ("M4", "three circles")],
    build=["Small round lens; the first one (+-8) is lit after switching on."],
)

# ---- tempo ---------------------------------------------------------------------------------------------------------------
TB = lambda v, how=None, tol=0.3: photo(v, "R07+R05+HERO", how, tol)
P.part(
    "tempo_bezel",
    "Frame of the TEMPO slider",
    "bezel",
    dict(
        w=TB(28.7, "x 393.1 to 421.8; 28.4 in the drawing"),
        d=TB(131.4, "y 189.1 to 320.5; the same in the drawing"),
        h=est(3.2, "depth of the frame", 1),
    ),
    dims=dict(
        outer_corner_r=ph(3.6, "R07+M4", tol=0.8),
        hole_w=TB(23.3, "x 395.7 to 419.0"),
        hole_d=TB(126.4),
        hole_corner_r=m4(1.8),
        opening_w=TB(28.4),
        opening_d=TB(131.1),
        opening_corner_r=TB(3.5, tol=0.8),
        step_w=TB(1.5, "dished step inside the outer line", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="3.1 under the top face",
        solids=[
            dict(xy=rrect(28.7, 131.4, 3.6), holes=[rrect(27.6, 130.3, 3.1)], h=3.15, round=0.15),
            dict(xy=rrect(27.7, 130.4, 3.1), holes=[rrect(23.3, 126.4, 1.8)], h=2.6),
            dict(xy=rrect(25.0, 128.0, 2.3), holes=[rrect(23.3, 126.4, 1.8)], h=3.0),
        ],
        c="photo",
        src="R07+HERO",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#161618",
    finish="satin black, two fine edges",
    refs=[("R07", "both ends close up"), ("HERO", "at an angle"), ("M4", "outline"), ("R05", "whole slider")],
    build=["Frame with rounded corners, a fine outer rim and a lower step inside."],
    unknown=["depth"],
)
SLOT_TOP = [[r2(x), r2(y)] for x, y in slot(407.1 - 407.45, 254.65 - 254.8, 111.3, 3.0)]
P.part(
    "tempo_plate",
    "Sunk plate of the TEMPO slider",
    "panel",
    dict(w=TB(23.6), d=TB(126.7), h=est(1.2, "usual sheet", 0.5)),
    dims=dict(
        under_face=photo(1.65, "R07+R06+R05+R27+FRONT", "its lines agree in five pictures only at this depth", 0.15),
        slot_w=TB(3.0, "x 405.6 to 408.6"),
        slot_len=TB(111.3, "y 199.0 to 310.3", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2.85 under the top face",
        solids=[
            dict(xy=rrect(23.6, 126.7, 1.8), holes=[SLOT_TOP], h=1.2),
            dict(box=[6, 114, 0.4], at=[-0.35, 0, -2.5], colour="#030303"),
        ],
        c="photo",
        src="R07+R05",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#29292b",
    finish="fine grain, a little lighter than the frame, printing light grey",
    refs=[("R07", "grain, lines and slot"), ("HERO", "sunk plate"), ("R05", "the same from the front right")],
    build=["Sheet with a slot, sunk 1.65 mm."],
)
HALF = [
    (3.0, 10.75),
    (3.35, 9.6),
    (3.45, 6.0),
    (3.9, 4.3),
    (4.6, 2.7),
    (5.8, 1.3),
    (7.9, 0.15),
    (9.75, -0.3),
    (9.95, -0.5),
    (9.95, -1.2),
]
NARROW = [[-u, z] for u, z in reversed(HALF)] + [[u, z] for u, z in HALF]
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=TB(17.5, "x 399.0 to 416.5"),
            d=ph(19.9, "R04+R07+HERO", "foot", 0.3),
            h=ph(10.75, "R04+SIDE+R07", "top of the ridge over the top face", 0.3),
            color="#1a1a1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_d=ph(6.3, "R04+SIDE", "flat top", 0.3),
        line_w=TB(17.5, "over the whole width and down both ends"),
        line_d=ph(1.3, "R04+R07", "white line", 0.15),
        foot_below_face=ph(1.2, "R04+R05", "its foot stands just over the sunk plate", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(side=NARROW, w=17.5, round=0.25), dict(box=[17.3, 1.3, 0.1], at=[0, 0, 10.7], colour="#f2f2f2")]
        + [dict(box=[0.1, 1.3, 11.6], at=[x, 0, -0.95], colour="#e9e9e9") for x in (-8.77, 8.77)],
        c="photo",
        src="R04+SIDE+R07",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, white line over the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=TB(100.0, "printed scale from the first to the last long line")),
    refs=[
        ("R04", "outline from the side"),
        ("R07", "from above"),
        ("HERO", "hollow flanks"),
        ("SIDE", "outline over the side wall"),
        ("R05", "at an angle"),
    ],
    build=["Pull the side outline over the width, round the edges.", "White line across the ridge and down both ends."],
)

# ---- tonearm: places -----------------------------------------------------------------------------------------------------
# The arm hangs loosely in its rest and the weight slides on its shaft: UNIT=maker stands as in the maker's angled picture, UNIT=photo as in the review photos.
UNIT = os.environ.get("UNIT", "maker")
T, SLIDE = (3.93, -5.0) if UNIT == "maker" else (3.57, 0.0)
ZA, TILT, YAW = 35.13, 1.56, 24.2  # arm axis over the top face at the pivot; it falls to the front; direction of the gimbal


def slope(dx, dy):
    return math.tan(math.radians(TILT)) * (math.sin(math.radians(YAW)) * dx - math.cos(math.radians(YAW)) * dy)


def arm(u, v, h=0.0):
    """u to the right of the arm body, v from the pivot to the front, h over its axis -> x, y, height over the top face"""
    c, s = math.cos(math.radians(T)), math.sin(math.radians(T))
    dx, dy = c * u - s * v, s * u + c * v
    return px + dx, py + dy, ZA + h + slope(dx, dy)


def tube(v0=31.69, R1=44.0, a1=24.0, L1=69.0, R2=45.0, a2=-20.0):
    """middle line of the S-shaped tube in the arm frame up to the end of its second bend"""
    q = math.radians
    P_ = [[0.0, v0]]
    c = (R1, v0)
    P_ += [[c[0] - R1 * math.cos(q(a1 * i / 12)), c[1] + R1 * math.sin(q(a1 * i / 12))] for i in range(1, 13)]
    P_.append([P_[-1][0] + L1 * math.sin(q(a1)), P_[-1][1] + L1 * math.cos(q(a1))])
    c = (P_[-1][0] - R2 * math.cos(q(a1)), P_[-1][1] + R2 * math.sin(q(a1)))
    return P_ + [
        [c[0] + R2 * math.cos(q(a1 + (a2 - a1) * i / 20)), c[1] - R2 * math.sin(q(a1 + (a2 - a1) * i / 20))] for i in range(1, 21)
    ]


TUBE = tube()
END = TUBE[-1]
TURN = 20.0 + T


def sh(s, u=0.0, h=0.0):
    """headshell frame: s from the end of the second bend along the last straight, u to the right, h over the arm axis"""
    a = math.radians(-20.0)
    return arm(END[0] + s * math.sin(a) + u * math.cos(a), END[1] + s * math.cos(a) - u * math.sin(a), h)


unit3 = lambda dx, dy: (r2(dx * 1000) / 1000, r2(dy * 1000) / 1000, round(slope(dx, dy), 5))
V3 = unit3(-math.sin(math.radians(T)), math.cos(math.radians(T)))
BACK3 = tuple(-q for q in V3)
HS3 = unit3(-math.sin(math.radians(TURN)), math.cos(math.radians(TURN)))
N3 = (-round(slope(1, 0), 5), -round(slope(0, 1), 5), 1.0)
A = lambda v, how=None, tol=0.3, src="R06+R05+R98+R93": photo(v, src, how, tol)
arcp = lambda x, y, r, a0, a1, n=12: [
    [r2(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), r2(y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]  # degrees from x to the right toward the player
rel = lambda L, x=px, y=py: [[r2(a - x), r2(b - y)] for a, b in L]

# ---- tonearm: base -------------------------------------------------------------------------------------------------------
P.part(
    "scale_plate",
    "Arm height scale plate",
    "panel",
    dict(
        dia=A(119.2, "edge in the face plate; 119.0 in the drawing", 0.4),
        h=A(1.8, "from 1.2 below to 0.6 above the top face", 0.4),
    ),
    dims=dict(
        ridge_outer_dia=A(118.6),
        ridge_inner_dia=A(117.2, "thin raised line"),
        plate_dia=A(115.4, "printed plate inside it"),
        hole_in_face_dia=A(119.8, tol=0.4),
        cut_radius=A(167.2, "cut off along the platter", 0.5, "R94+TOP"),
    ),
    profile=dict(
        kind="solids",
        base="1.2 under the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [59.6, 0],
                    [59.6, 1.25],
                    [59.3, 1.55],
                    [58.6, 1.55],
                    [58.4, 1.25],
                    [57.9, 1.25],
                    [57.7, 1.8],
                    [0, 1.8],
                ]
            ),
            dict(cyl=[334.4, 9], at=[r2(cx - px), r2(cy - py), -3], cut=True),
        ],
        c="photo",
        src="R06+R98+R93",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#18181a",
    finish="satin black, printing white",
    detail=[
        "A flat round plate just over the face, with a thin raised line and a dark gap round it.",
        "Beside the platter it is cut off along the edge of the platter opening.",
    ],
    refs=[
        ("R06", "scale and edge"),
        ("R98", "scale from the rear right"),
        ("TOP", "whole scale"),
        ("M5", "drawn"),
        ("R94", "where the platter opening cuts it"),
    ],
    build=["Turned plate, cut off along an arc round the spindle.", "Printed scale: see the prints."],
)
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=A(86.8, "over the ribs"), h=A(8.7, "from 0.6 to 9.3 over the top face, ring at 0")),
    dims=dict(
        ribs=A(118, "counted on three stretches of the edge", 2, "R06+R05+HERO"),
        rib_depth=A(1.0, tol=0.3),
        top_dia=A(84.8),
        inner_dia=A(81.8),
        rise_per_turn=A(10.0, "the scale has a millimetre every 36 degrees", 0.3, "TOP+R06"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ribs(43.4, 42.4, 118, 0.55), holes=[ring(40.9, 90)], h=7.7),
            dict(rz=[[40.9, 7.6], [42.9, 7.6], [42.4, 8.7], [40.9, 8.7], [40.9, 7.6]]),
            dict(rz=[[40.9, 0], [42.45, 0], [42.45, 7.7], [40.9, 7.7], [40.9, 0]]),
        ],
        c="photo",
        src="R06+R05+R98+R04",
        tol=0.3,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#141415",
    finish="satin black, upright ribs",
    motion=dict(kind="rotate", axis="z", lifts_mm=A(6.0, "printed scale 0 to 6 mm", 0, "TOP+R06")),
    refs=[
        ("R06", "ribs from above"),
        ("R04", "ribs from the side"),
        ("HERO", "close up at an angle"),
        ("M5", 'named "Height adjustment"'),
    ],
    build=["Ring with 118 upright ribs and a small bevel."],
    unknown=["thread inside"],
)
SX_, SY_ = 397.0, 122.2
HX, HY = 398.0, 79.6
TRI = [[-1.0, -1.3], [1.0, -1.3], [0, 1.25]]


def raised(x, y, L, z, h=0.25):
    return dict(xy=[[r2(x - px + a), r2(y - py + b)] for a, b in L], h=h, at=[0, 0, z])


bar_ = [[-1.0, -0.17], [1.0, -0.17], [1.0, 0.17], [-1.0, 0.17]]
P.part(
    "arm_base",
    "Tonearm base disc",
    "panel",
    dict(dia=A(80.4), h=A(4.0, "from 8.9 to 12.9 over the top face")),
    dims=dict(
        top_dia=A(77.8, "where the bevel begins"),
        bevel_h=A(1.3, tol=0.3),
        slot_w=A(3.0, "slot of the lifter lever, x 395.5 to 398.5", 0.2),
        slot_d=A(11.9, "y 116.2 to 128.1", 0.3),
        lock_ring_outer_dia=A(12.0, "dark groove round the lock lever"),
        lock_ring_inner_dia=A(11.1),
        rest_gap_x=A(389.2, "to the left of this line the base is cut away for the arm rest housing", 0.3),
        mark_w=A(2.0, "two raised marks beside the slot", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="8.9 over the top face, ring at 0",
        solids=[
            dict(rz=[[0, 0], [40.2, 0], [40.2, 2.7], [38.9, 4.0], [0, 4.0]]),
            dict(box=[21.2, 30.0, 6], at=[r2(378.6 - px), r2(128.3 - py), 0.3], cut=True),
            dict(box=[3.0, 11.9, 9], at=[r2(SX_ - px), r2(SY_ - py), -2], cut=True),
            dict(rz=[[5.55, 3.0], [6.0, 3.0], [6.0, 5.0], [5.55, 5.0], [5.55, 3.0]], at=[r2(HX - px), r2(HY - py), 0], cut=True),
            raised(401.05, 117.9, TRI, 3.95),
            raised(401.1, 120.3, bar_, 3.95),
            raised(401.05, 124.75, TRI, 3.95),
            raised(401.1, 126.2, bar_, 3.95),
        ],
        c="photo",
        src="R98+R93+R06+TOP",
        tol=0.3,
    ),
    look=dict(type="tonearm"),
    material="plastic",
    colour="#19191b",
    finish="satin black, bright bevel, printing white",
    detail=[
        "The disc carries everything of the arm; it goes up and down with the height ring.",
        "Beside the lever slot two raised signs: a triangle over a separate bar (arm up) and a triangle that touches its bar (arm down).",
    ],
    refs=[
        ("R98", "slot, signs, lock lever"),
        ("R93", "the same from the side"),
        ("R06", "from above"),
        ("M5", "drawn"),
        ("TOP", "from above"),
    ],
    build=[
        "Turned disc with a bevel.",
        "Cut the slot of the lever, the groove round the lock lever and the room for the rest housing.",
        "Two small raised signs.",
    ],
)
POST = (412.7, 108.45)
q0 = math.radians(205.1)
u2 = lambda u, w: [px + u * math.cos(q0) - w * math.sin(q0), py + u * math.sin(q0) + w * math.cos(q0)]
DECK = (
    arcp(px, py, 18.0, 73.4, 181.5, 24)
    + [u2(34.0, -7.2), u2(35.2, -6.0), u2(35.2, 6.0), u2(34.0, 7.2)]
    + arcp(px, py, 18.0, 228.7, 326.5, 22)
    + arcp(*POST, 9.9, -60.3, 151.0, 26)
)
KEYHOLE = arcp(px, py, 15.4, 205.1 + 20.9, 205.1 + 339.1, 44) + [u2(33.3, -5.5), u2(33.3, 5.5)]
P.part(
    "turret",
    "Raised deck with the bearing seat",
    "panel",
    dict(
        w=A(
            round(max(a for a, _ in DECK) - min(a for a, _ in DECK), 1),
            "outline laid flat, from the bracket foot to the anti-skating post",
            0.5,
        ),
        d=A(round(max(b for _, b in DECK) - min(b for _, b in DECK), 1), "the same outline", 0.5),
        h=A(7.5, "from 12.9 to 20.4 over the top face"),
    ),
    dims=dict(
        seat_outer_dia=A(36.0),
        seat_inner_dia=A(30.8),
        foot_slot_w=A(11.0, "slot for the foot of the arm bracket"),
        foot_slot_end=A(33.3, "from the pivot"),
        foot_outer_w=A(14.4),
        foot_outer_end=A(35.2, "from the pivot"),
        post_dia_foot=A(20.4, "round post under the anti-skating dial", 0.4),
        post_dia_top=A(18.6),
        front_edge_y=A(113.3, "straight front wall", 0.3),
        rear_edge_deg=A(29.7, "straight rear wall from the seat to the post, degrees from x to the right", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="top of the base disc, 12.9 over the top face",
        solids=[
            dict(xy=rel(DECK), holes=[rel(KEYHOLE)], h=7.4, round=0.35),
            dict(rz=[[15.4, 4.0], [17.9, 4.0], [17.9, 7.4], [17.3, 7.75], [16.0, 7.75], [15.4, 7.4], [15.4, 4.0]]),
            dict(box=[24.0, 11.0, 20], at=rel([u2(21.3, 0)])[0] + [-1], turn=205.1, cut=True),
            dict(rz=[[0, 0], [10.2, 0], [9.5, 7.0], [9.3, 7.4], [0, 7.4]], at=[r2(POST[0] - px), r2(POST[1] - py), 0]),
            raised(399.45, 108.4, [[-1.45, -0.8], [1.45, 0], [-1.45, 0.8]], 7.35),
        ],
        c="photo",
        src="R06+R05+R98+R93+TOP",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="plastic",
    colour="#19191b",
    finish="satin black, soft edges",
    detail=[
        "One raised piece in plan like a keyhole: round seat with a raised rim, on the left a slot for the foot of the bracket, on the right a bridge to the round post of the anti-skating dial.",
        "A small raised triangle on it points to the dial: that is the reading mark.",
    ],
    refs=[
        ("R98", "rear wall, seat and post"),
        ("R06", "from above"),
        ("HERO", "at an angle"),
        ("M5", "drawn"),
        ("R04", "height from the side"),
    ],
    build=["Pull the outline up, cut the keyhole, round the edges.", "Raised rim round the seat, post for the dial."],
)
P.part(
    "bearing_dome",
    "Dome in the bearing seat",
    "other",
    dict(dia=A(30.6), h=A(5.6, "its top lies about 24 over the top face", 1, "R04+R01")),
    dims=dict(top_z=ph(24.0, "R04+R01", "over the top face", 0.6)),
    profile=dict(
        kind="solids",
        base="18.4 over the top face",
        solids=[dict(rz=[[0, 0], [15.3, 0], [15.2, 0.8], [13.5, 2.4], [10.5, 3.9], [6.5, 5.0], [3.0, 5.5], [0, 5.6]])],
        c="photo",
        src="R04+R98",
        tol=0.7,
    ),
    look=dict(type="tonearm"),
    material="plastic",
    colour="#101011",
    finish="gloss black, mirrors the arm",
    refs=[
        ("R98", "shiny dome under the gimbal"),
        ("R06", "highlight on it"),
        ("R04", "its outline from the side"),
        ("HERO", "seen through the gimbal"),
    ],
    build=["Low dome, revolved."],
    unknown=["the small hole where the wires go in"],
)
P.part(
    "height_lock",
    "Lock lever of the arm height",
    "lever",
    dict(w=A(8.6, "round foot"), d=A(18.6, "from the foot to the tip", 0.5), h=A(2.3, "from 12.9 to 15.2 over the top face")),
    dims=dict(len_from_hub=A(14.3, tol=0.4), top_w_hub=A(5.0), top_w_tip=A(1.2), foot_w_tip=A(3.7, tol=0.4)),
    profile=dict(
        kind="solids",
        base="top of the base disc; the point is the middle of its round end",
        solids=[
            dict(xy=[[4.3, 0], [1.85, -14.3], [-1.85, -14.3], [-4.3, 0]], h=2.3),
            dict(box=[60, 60, 30], at=[4.3, 0, 0], axis=[32.89, -5.635, 25.74], cut=True),
            dict(box=[60, 60, 30], at=[-4.3, 0, 0], axis=[-32.89, -5.635, 25.74], cut=True),
            dict(rz=[[0, -0.6], [4.3, -0.6], [4.3, 0], [2.5, 2.3], [0, 2.3]]),
            dict(rz=[[4.7, -0.3], [5.5, -0.3], [5.5, 0.12], [4.7, 0.12], [4.7, -0.3]]),
        ],
        c="photo",
        src="R98+TOP+R06+R05",
        tol=0.3,
    ),
    look=dict(type="tonearm_lock", style="pointer lever"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    motion=dict(
        kind="rotate", axis="z", range_deg=A(78, "it points to -52, -80 and -130 degrees in the pictures", 5, "R06+TOP+R98")
    ),
    refs=[("R98", "close up, unlocked"), ("TOP", "from above"), ("R93", "from the side"), ("M5", 'named "Lock lever"')],
    build=["Wedge-shaped pointer with leaning sides and a round end, a thin ring round it.", "Clockwise locks the height ring."],
)
RIBS = ribs(9.4, 9.15, 72)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=A(18.8), h=A(4.95, "from 21.0 to 25.95 over the top face")),
    dims=dict(
        face_dia=A(16.6, "printed face inside a fine groove"),
        groove_dia=A(17.0),
        ribs=est(72, "fine upright ribs; not counted all round", 12),
        gap_below=A(0.6, "dark line between dial and post", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="21.0 over the top face",
        solids=[
            dict(cyl=[16.0, 0.8], at=[0, 0, -0.7]),
            dict(xy=RIBS, h=4.2),
            dict(rz=[[8.65, 4.0], [9.25, 4.0], [9.0, 4.95], [8.65, 4.95], [8.65, 4.0]]),
            dict(cyl=[17.3, 0.5], at=[0, 0, 4.0]),
            dict(cyl=[16.6, 0.95], at=[0, 0, 4.0]),
        ],
        c="photo",
        src="R06+R05+R98+R93",
        tol=0.3,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#141415",
    finish="satin black, bright turned edge, printing white",
    motion=dict(kind="rotate", axis="z", range_deg=A(184.8, "from 0 to 7, 26.4 degrees for each figure", 2)),
    printed=["0 to 7", "ANTI-SKATING", "four marks for each figure"],
    refs=[("R98", "printing and ribs"), ("TOP", "printing"), ("R93", "from the side"), ("M5", 'named "Anti-skate dial"')],
    build=["Ribbed knob with a flat face, a fine groove and a bright edge."],
)
BRK = [
    [-4.9, 48.8],
    [22.4, 48.8],
    [24.2, 48.1],
    [25.2, 46.4],
    [29.6, 18.0],
    [30.2, 13.5],
    [33.4, 13.5],
    [33.0, 18.0],
    [28.7, 48.6],
    [27.9, 51.0],
    [26.0, 52.8],
    [23.0, 53.5],
    [-4.9, 53.5],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=A(38.3, "from its round end to the foot", 0.5), d=A(9.8), h=A(40.0, "from the seat to 53.5 over the top face", 0.6)),
    dims=dict(
        plate_z0=A(48.8, "over the top face"),
        plate_z1=A(53.5, "over the top face"),
        round_end=A(4.9, "radius, over the pivot"),
        post_u0=A(25.0, "post, from the pivot, at the top"),
        post_u1=A(28.2, tol=0.4),
        post_foot_u=A(33.0, "outer side 18 over the top face", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="13.5 over the top face; the point is the pivot, x runs to the post",
        solids=[
            dict(
                pts=[[a, r2(b - 13.5)] for a, b in BRK],
                d=9.8,
                within=dict(xy=arcp(0, 0, 4.9, 90, 270, 16) + [[40, -4.9], [40, 4.9]], h=60, at=[0, 0, -5]),
                round=0.6,
            )
        ],
        c="photo",
        src="R06+R05+R98+R93+R04",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="cast metal, painted",
    colour="#19191b",
    finish="satin black, soft edges",
    detail=[
        "A flat arm over the gimbal with a round end; on the left it bends down into a post that leans outward and stands in the slot of the deck."
    ],
    refs=[
        ("R98", "from the rear right"),
        ("R93", "post and arm"),
        ("HERO", "from the front right"),
        ("R05", "window between post and gimbal"),
        ("R04", "rounded corner from the side"),
        ("M5", "drawn"),
    ],
    build=["Bent outline pulled to 9.8 wide, round end, soft edges."],
    unknown=["how the foot is fixed"],
)
YOKE = [
    [-17.3, 26.1],
    [-14.5, 26.1],
    [-14.5, 41.4],
    [-13.8, 42.9],
    [-12.3, 43.6],
    [12.3, 43.6],
    [13.8, 42.9],
    [14.5, 41.4],
    [14.5, 26.1],
    [17.3, 26.1],
    [17.3, 44.6],
    [16.4, 46.7],
    [14.3, 47.6],
    [-14.3, 47.6],
    [-16.4, 46.7],
    [-17.3, 44.6],
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=A(34.6), d=A(9.7), h=A(21.5, "from 26.1 to 47.6 over the top face")),
    dims=dict(
        opening_w=A(29.0),
        wall_top=A(4.0, tol=0.4),
        wall_side=A(2.8, tol=0.4),
        side_screw_z=A(35.5, "over the top face"),
        bearing_dia=A(6.4, "two bosses between frame and arm body", 0.8, "HERO"),
    ),
    profile=dict(
        kind="solids",
        base="26.1 over the top face; x runs along the axis of the arm",
        solids=[
            dict(pts=[[a, r2(b - 26.1)] for a, b in YOKE], d=9.7, round=0.7),
            dict(cyl=[6.4, 7.6], at=[7.0, 0, 9.3], axis=[1, 0, 0], colour="#111112"),
            dict(cyl=[6.4, 7.6], at=[-7.0, 0, 9.3], axis=[-1, 0, 0], colour="#111112"),
            dict(cyl=[6.6, 1.3], at=[0, 0, 21.4]),
        ],
        c="photo",
        src="R06+R05+R98+R93+HERO",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="cast metal, painted",
    colour="#19191b",
    finish="satin black, soft edges",
    detail=[
        "An upside-down U with round shoulders; it turns under the round end of the bracket, the arm body rocks between its two legs."
    ],
    refs=[
        ("HERO", "opening with the bearings"),
        ("R98", "leg with its screw"),
        ("R04", "from the side"),
        ("R05", "from the front right"),
        ("M5", "drawn"),
    ],
    build=["Frame outline pulled to 9.7 deep, edges rounded.", "Two bearing bosses inside."],
    unknown=["bearings inside"],
)
P.part(
    "ring_nut",
    "Ring nut with pivot screw",
    "screw",
    dict(dia=A(6.0, "top one; the side ones 5.7"), h=A(0.75, "stands out of the frame", 0.3)),
    dims=dict(notch_w=A(0.9, "two notches", 0.3), screw_dia=A(3.4, "slotted screw in the middle", 0.3), slot_w=A(0.5, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, -0.8], [3.0, -0.8], [3.0, 0.4], [2.75, 0.6], [1.95, 0.6], [1.8, 0.4], [1.8, -0.8]]),
            dict(box=[0.9, 8, 1], at=[0, 0, 0.1], cut=True),
            dict(rz=[[0, -0.8], [1.7, -0.8], [1.7, 0.55], [1.4, 0.75], [0, 0.75]]),
            dict(box=[0.5, 3.6, 1], at=[0, 0, 0.3], turn=35, cut=True),
        ],
        c="photo",
        src="R98+R93+R04",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="nickel-plated steel",
    colour="#c9c9c6",
    finish="bright",
    refs=[
        ("R98", "top and side one close up"),
        ("R93", "the same"),
        ("HERO", "top and side one"),
        ("R04", "side one straight on"),
    ],
    build=["Flat ring with two notches, in it a slotted screw."],
    unknown=["length inside"],
)

# ---- tonearm: arm, weight, headshell -------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=A(14.0), h=A(50.4, "from 21.4 behind the pivot to 29.0 in front of it", 0.5)),
    dims=dict(
        front_dia=A(11.4, "end of the cone"),
        cone_from=A(39.9, "from its rear end", 0.5),
        keel_h=A(7.1, "the lower half is a box with a flat underside", 0.3, "R04+R98"),
        lip_h=ph(0.8, "R04", "small lip at the front end of the box", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="rear end of the body; the height runs along the arm to the front, y points down",
        solids=[
            dict(rz=[[0, 0], [6.7, 0], [7.0, 0.3], [7.0, 39.9], [5.9, 49.4], [5.7, 50.2], [5.5, 50.4], [0, 50.4]]),
            dict(box=[13.9, 7.1, 35.6], at=[0, 3.55, 0.1]),
            dict(box=[12.4, 1.6, 4.2], at=[0, 7.05, 35.6]),
        ],
        c="photo",
        src="R06+R05+R98+R93+R04",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=["Above it is round, below the pivot it is a box with a flat underside; in front it becomes a cone."],
    refs=[
        ("R98", "round top, box below"),
        ("R04", "from the side"),
        ("R06", "cone from above"),
        ("R93", "rear end"),
        ("M5", "drawn"),
    ],
    build=["Revolve the body and add the box under it."],
)
P.part(
    "arm_wires",
    "Wires under the arm body",
    "cable",
    dict(
        w=ph(3.0, "R04+R01", "four thin wires side by side", 1),
        d=ph(2.6, "R04+R01", tol=1),
        h=ph(5.6, "R04+R01", "from the dome to the arm body", 1),
    ),
    dims=dict(wire_dia=ph(0.6, "R01", tol=0.3)),
    profile=dict(
        kind="solids",
        base="22.8 over the top face",
        solids=[
            dict(path=[[x, 1.2, 0], [x * 1.1, 0.6, 1.8], [x * 0.9, -0.4, 4.0], [x * 0.8, -0.9, 5.8]], dia=0.6, colour=c)
            for x, c in ((-1.2, "#b8322c"), (-0.4, "#3b8f4d"), (0.4, "#d8d8d4"), (1.2, "#3f6fb0"))
        ],
        c="photo",
        src="R01+R04",
        tol=1,
    ),
    look=dict(type="cable"),
    material="thin stranded wire",
    colour="#b8322c",
    finish="red, green, white and blue insulation (red and green are seen, the others follow the headshell)",
    refs=[("R01", "red and green wire"), ("R04", "wires under the body")],
    build=["Four thin wires from the dome into the body, about 9 mm behind the pivot."],
    unknown=["number and other colours"],
)
z0 = arm(0, 0)[2]


def path3(L, dz=0.0):
    return [[r2(x - px), r2(y - py), r2(z - z0 + dz)] for x, y, z in (arm(*q) for q in L)]


P.part(
    "arm_tube",
    "S-shaped arm tube",
    "tonearm",
    dict(
        dia=A(8.8),
        length=A(
            round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])) + 28.0, 1),
            "along its middle line, from the bend at the body to the lock nut",
            1,
        ),
    ),
    dims=dict(
        first_straight_end=A(31.7, "in front of the pivot"),
        bend1_r=A(44.0, tol=1),
        bend1_deg=A(24.0, "to the right", 0.5),
        middle_straight=A(69.0, tol=0.8),
        bend2_r=A(45.0, tol=1),
        bend2_deg=A(44.0, "to the left: 20 degrees off the body axis", 0.5),
        offset_published_deg=pub(20, "M23"),
    ),
    profile=dict(
        kind="solids",
        base="the point is the pivot, on the axis of the arm",
        solids=[
            dict(
                path=path3(
                    [[0, 28.0]]
                    + TUBE
                    + [
                        [END[0] + s * math.sin(math.radians(-20)), END[1] + s * math.cos(math.radians(-20))]
                        for s in (10, 20, 29.5)
                    ]
                ),
                dia=8.8,
            )
        ],
        c="photo",
        src="R06+R05+R98+HERO+TOP",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="aluminium tube",
    colour="#1d1d1f",
    finish="satin black",
    motion=dict(kind="swing", axis="z"),
    refs=[
        ("R06", "whole arm from above"),
        ("TOP", "from above"),
        ("M5", "drawn"),
        ("HERO", "at an angle"),
        ("R05", "at an angle"),
    ],
    build=["Sweep a circle along the middle line."],
)
P.part(
    "rear_shaft",
    "Rear shaft",
    "other",
    dict(
        dia=A(13.2),
        h=A(
            44.1,
            "from 21.4 to 65.5 behind the pivot; its end is seen behind the weight only in the picture from above",
            1,
            "TOP+R98+R93",
        ),
    ),
    dims=dict(line_w=A(1.1, "white line on top", 0.2), groove_dia=A(12.4, "dark groove at the arm body", 0.4)),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; the height runs to the rear, y points down",
        solids=[
            dict(rz=[[0, 0], [6.2, 0], [6.2, 0.9], [6.6, 1.0], [6.6, 43.7], [6.2, 44.1], [0, 44.1]]),
            dict(box=[1.1, 0.1, 20.0], at=[0, -6.6, 1.6], colour="#ececea"),
            dict(box=[2.4, 1.2, 1.4], at=[0, 7.0, 1.0]),
        ],
        c="photo",
        src="R98+R93+TOP+R04",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="plastic or rubber-coated metal",
    colour="#161617",
    finish="satin black with a white line on top",
    refs=[
        ("R93", "free shaft without the weight"),
        ("R98", "white line"),
        ("TOP", "its end behind the weight"),
        ("R06", "from above"),
    ],
    build=["Turned shaft with a white line along its top."],
)
CONEZ = lambda r: (r - 7.4) * 3.4 / 7.6


def onring(q, r, dz=-0.02):
    return [
        r2(-r * math.sin(math.radians(q))),
        r2(-r * math.cos(math.radians(q))),
        r2(CONEZ(r) + dz),
    ]  # q: degrees to the right of the top, seen from the front


GLYPH = {
    "0": [[(0.62 * math.sin(math.radians(a)), 1.05 - 1.0 * math.cos(math.radians(a))) for a in range(0, 361, 30)]],
    "1": [[(-0.35, 1.7), (0.1, 2.05), (0.1, 0.0)]],
    "2": [[(-0.6, 1.5), (-0.35, 1.95), (0.15, 2.05), (0.55, 1.75), (0.5, 1.25), (-0.6, 0.02), (0.65, 0.02)]],
    "5": [
        [(0.55, 2.05), (-0.4, 2.05), (-0.55, 1.1), (0, 1.35), (0.5, 1.1), (0.6, 0.6), (0.3, 0.1), (-0.25, 0.02), (-0.62, 0.35)]
    ],
    ".": [[(0, -0.05), (0, 0.3)]],
}


def word(t, q, r0, dia=0.34):
    wide = {".": 0.75}
    total = sum(wide.get(c, 1.6) for c in t)
    at, out = -total / 2, []
    for c in t:
        w = wide.get(c, 1.6)
        for L in GLYPH[c]:
            out.append(
                dict(
                    path=[onring(q + math.degrees((at + w / 2 + a) / (r0 + 1.05)), r0 + b) for a, b in L],
                    dia=dia,
                    colour="#ececea",
                )
            )
        at += w
    return out


TOPMARK = 0.0 if UNIT == "maker" else 64.0  # where 2.5 stands, degrees to the right of the top
MARKS = [
    dict(path=[onring(TOPMARK + 12 * k, 8.35), onring(TOPMARK + 12 * k, 10.5 if k % 5 == 0 else 9.4)], dia=0.32, colour="#ececea")
    for k in range(30)
]
FIGURES = [q for k, t in enumerate(("2.5", "0", ".5", "1", "1.5", "2")) for q in word(t, TOPMARK + 60 * k, 10.85)]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(
        dia=A(30.4, "over the ribs"),
        h=A(9.3, "from 35.1 to 44.4 behind the pivot when the weight stands as in the review photos"),
    ),
    dims=dict(
        cone_h=A(3.4),
        cone_top_dia=A(30.0),
        hole_dia=A(14.8),
        knurl_len=A(4.9),
        ribs=est(100, "fine ribs along the axis; not counted all round", 15),
        figure_h=A(2.05, "figures", 0.2),
        mark_every_deg=A(12.0, "0.1 g for each mark, 3 g for one turn", 0, "R98+R06"),
    ),
    profile=dict(
        kind="solids",
        base="front edge of the cone; the height runs to the rear, y points down",
        solids=[
            dict(rz=[[6.9, 0.4], [7.4, 0], [15.0, 3.4], [15.0, 3.8], [14.4, 3.8], [6.9, 3.8], [6.9, 0.4]]),
            dict(xy=ribs(15.2, 14.75, 100, 0.55), holes=[ring(6.9, 40)], h=4.6, at=[0, 0, 3.6]),
            dict(rz=[[6.9, 8.0], [15.0, 8.0], [14.6, 8.4], [13.6, 8.5], [13.6, 9.6], [6.9, 9.6], [6.9, 8.0]]),
        ]
        + MARKS
        + FIGURES,
        c="photo",
        src="R98+R06+R05+HERO",
        tol=0.3,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#121213",
    finish="gloss black cone, satin ribs, printing white",
    motion=dict(kind="rotate", axis="arm", note="one turn = 3 g; it turns by itself on the weight for setting to zero"),
    printed=["0", ".5", "1", "1.5", "2", "2.5", "a mark every 0.1 g"],
    refs=[
        ("R98", "cone, figures, ribs"),
        ("R06", "from above"),
        ("HERO", "at an angle, 2.5 on top"),
        ("M6", "3 g for one turn"),
        ("SPW", "spare part"),
        ("TOP", "from above"),
    ],
    build=["Cone with a ribbed rim.", "Thin raised strokes for marks and figures."],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=A(29.7), h=A(22.8, "from 44.9 to 67.7 behind the pivot", 0.5)),
    dims=dict(band_groove_dia=est(29.0, "the rubber rings lie in a shallow groove", 0.4), rear_bevel=A(1.2, tol=0.4)),
    profile=dict(
        kind="solids",
        base="front end; the height runs to the rear, y points down",
        solids=[
            dict(
                rz=[
                    [6.7, 0],
                    [14.5, 0],
                    [14.85, 0.35],
                    [14.85, 21.5],
                    [14.1, 22.6],
                    [13.2, 22.8],
                    [9.0, 22.8],
                    [8.4, 22.0],
                    [6.7, 22.0],
                    [6.7, 0],
                ]
            )
        ],
        c="photo",
        src="R04+R98+R06",
        tol=0.4,
    ),
    look=dict(type="counterweight"),
    material="metal, painted",
    colour="#1b1b1d",
    finish="satin black",
    refs=[
        ("R98", "from the side"),
        ("R04", "outline"),
        ("TOP", "rear end with the shaft"),
        ("SPW", "spare part"),
        ("HERO", "at an angle"),
    ],
    build=["Turned body with a bore, rounded rear edge."],
    unknown=["its rear face: seen only from the front and from above"],
)
P.part(
    "weight_band",
    "Rubber ring of the weight",
    "ring",
    dict(dia=A(30.8), h=A(3.3, "two of them, 57.7 to 61.2 and 61.7 to 64.5 behind the pivot", 0.4)),
    dims=dict(ribs=est(72, "soft ribs; about 22 on the visible third", 10), rib_depth=est(0.45, "light and shade", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ribs(15.4, 14.95, 72, 0.5), holes=[ring(14.5, 60)], h=2.5, at=[0, 0, 0.4]),
            dict(rz=[[14.5, 0], [14.9, 0], [15.2, 0.5], [15.2, 0.55], [14.5, 0.55], [14.5, 0]]),
            dict(rz=[[14.5, 2.75], [15.2, 2.75], [14.9, 3.3], [14.5, 3.3], [14.5, 2.75]]),
        ],
        c="photo",
        src="R98+R04+R06",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="rubber",
    colour="#232324",
    finish="matt, soft ribs along the axis",
    refs=[("R98", "two ribbed rings close up"), ("HERO", "the same"), ("TOP", "from above"), ("SPW", "spare part")],
    build=["Ring with soft ribs, two side by side."],
)
NUT = [
    [r2(r * math.cos(math.radians(30 * k + a))), r2(r * math.sin(math.radians(30 * k + a)))]
    for k in range(12)
    for r, a in ((6.75, -12.5), (6.78, 0), (6.75, 12.5), (6.2, 15))
]
P.part(
    "locking_nut",
    "Lock nut of the headshell",
    "other",
    dict(dia=A(13.5), h=A(13.5, "from 28.0 to 41.5 behind the second bend")),
    dims=dict(
        faces=ph(12, "R06+R05+R27", "wide faces with narrow grooves between them: five to six seen at a time", 1),
        groove_w=ph(1.0, "R06+R27", tol=0.3),
        inner_ring_dia=ph(11.4, "R27", "bright ring in its open end", 0.5),
        socket_dia=ph(8.4, "R27", "opening for the headshell plug", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="end toward the pivot; the height runs along the arm to the front",
        solids=[
            dict(xy=NUT, h=12.5, at=[0, 0, 0.5], round=0.12),
            dict(rz=[[4.3, 0], [6.1, 0], [6.4, 0.6], [4.3, 0.6], [4.3, 0]]),
            dict(rz=[[5.8, 12.9], [6.4, 12.9], [6.2, 13.5], [5.8, 13.5], [5.8, 12.9]]),
            dict(cyl=[8.4, 12], at=[0, 0, 4.0], cut=True),
            dict(rz=[[4.2, 12.6], [5.7, 12.6], [5.7, 13.35], [4.2, 13.35], [4.2, 12.6]], colour="#b9b6a8", metal=True),
        ],
        c="photo",
        src="R06+R05+R27",
        tol=0.3,
    ),
    look=dict(type="locking_nut"),
    material="aluminium, black",
    colour="#151516",
    finish="satin to gloss black, twelve wide faces",
    motion=dict(kind="rotate", axis="arm", note="turn to hold or release the headshell"),
    refs=[
        ("R27", "open end without the headshell"),
        ("R06", "from above"),
        ("R05", "at an angle"),
        ("HERO", "at an angle"),
        ("M5", 'named "Tonearm lock nut"'),
    ],
    build=["Twelve-sided sleeve with narrow grooves, bright ring in its open end."],
)

# headshell: x to the right of the arm, y along the last straight away from the arm (0 = 68 after the second bend), z over its underside (3.5 over the arm axis)
Y0, Z0 = 68.0, 3.5
HP = lambda v, how=None, tol=0.3: photo(v, "R06+R04+TOP+SPH", how, tol)
hy = lambda s: r2(s - Y0)
hz = lambda h: r2(h - Z0)
FRONTP = (
    [[-10.35, hy(77.7)], [-9.4, hy(76.7)], [9.4, hy(76.7)], [10.35, hy(77.7)]]
    + arcp(6.05, hy(88.5), 4.3, 0, 90, 7)
    + arcp(-6.05, hy(88.5), 4.3, 90, 180, 7)
)
LIFT_ = [
    [5.6, 3.6],
    [7.6, 3.6],
    [8.5, 5.2],
    [9.3, 9.6],
    [10.3, 10.6],
    [23.6, 10.6],
    [25.0, 9.4],
    [25.0, 12.0],
    [9.7, 12.0],
    [8.3, 11.3],
    [7.5, 9.8],
    [6.8, 5.4],
    [5.6, 4.9],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=HP(20.7, "front plate"),
        d=HP(49.6, "from the collar at 43.2 to the tip at 92.8"),
        h=HP(8.5, "from its underside to the top of the finger lift", 0.4),
    ),
    dims=dict(
        body_w=HP(12.2),
        body_h=HP(3.7, "top 7.2, underside 3.5 over the arm axis"),
        front_len=HP(16.1),
        front_tip_h=HP(5.2, "top at the tip over the arm axis", 0.4),
        collar_dia=HP(14.2),
        collar_len=HP(2.1),
        slot_pitch=HP(12.8),
        slot_w=HP(2.6),
        slot_len=HP(10.4),
        recess_w=HP(5.5, "step round each slot"),
        recess_len=HP(12.7),
        trough_w=ph(8.6, "SPH", "open trough on the underside, measured against the body width", 0.8),
        trough_depth=est(2.2, "side rails stand down round the trough", 0.6),
        lift_reach=HP(26.7, "finger lift, from the middle to its end", 0.5),
        lift_w=HP(3.3),
        lift_knob_dia=HP(3.3),
    ),
    profile=dict(
        kind="solids",
        base="its underside, 3.5 over the arm axis; the point is 68 after the second bend",
        solids=[
            dict(box=[12.2, r2(76.9 - 45.0), 3.7], at=[0, r2((76.9 + 45.0) / 2 - Y0), 0], bevel=0.45),
            dict(box=[8.6, r2(79.0 - 45.9), 2.2], at=[0, r2((79.0 + 45.9) / 2 - Y0), -0.02], cut=True),
            dict(
                side=[[hy(76.7), 0], [hy(80.0), 0.1], [hy(92.8), 1.0], [hy(92.8), 1.7], [hy(78.0), 3.6], [hy(76.7), 3.7]],
                w=30,
                within=dict(xy=FRONTP, h=20, at=[0, 0, -5]),
                round=0.3,
            ),
        ]
        + [
            q
            for x in (-6.4, 6.4)
            for q in (
                dict(xy=slot(x, hy(84.35), 12.7, 5.5), h=6, at=[0, 0, 1.75], cut=True),
                dict(xy=slot(x, hy(84.5), 10.4, 2.6), h=12, at=[0, 0, -4], cut=True),
            )
        ]
        + [
            dict(
                rz=[[4.4, 0], [6.7, 0], [7.1, 0.4], [7.1, 1.7], [6.7, 2.1], [4.4, 2.1], [4.4, 0]],
                at=[0, hy(43.2), hz(0)],
                axis=[0, 1, 0],
            ),
            dict(side=[[hy(45.1), hz(5.6)], [hy(47.6), 0], [hy(47.6), 3.6], [hy(45.1), 3.6]], w=11.6),
            dict(pts=[[u, hz(h)] for u, h in LIFT_], d=3.3, at=[0, hy(71.75), 0], round=0.25),
            dict(cyl=[3.3, 3.3], at=[25.0, hy(71.75), hz(8.7)], bevel=0.5),
        ],
        c="photo",
        src="R06+R04+TOP+SPH+HERO",
        tol=0.4,
    ),
    look=dict(type="headshell"),
    material="aluminium, painted",
    colour="#1c1c1e",
    finish="satin black",
    detail=[
        "A long narrow body with an open trough below, in front a wider plate with two slots, each in a shallow step.",
        "The finger lift is a bent strip that rises beside the body, runs 25 to the right and ends in a small round knob.",
    ],
    refs=[
        ("SPH", "spare part seen from below"),
        ("R06", "from above"),
        ("R04", "from the side"),
        ("HERO", "at an angle"),
        ("R27", "headshells beside the arm"),
        ("M5", "drawn"),
    ],
    build=[
        "Body with a trough, front plate that gets thinner to the tip, slots with their steps.",
        "Round collar at the rear, bent finger lift with its end knob.",
    ],
    maker_part=None,
)
P.part(
    "shell_plug",
    "Plug of the headshell",
    "other",
    dict(dia=HP(13.0, "bright ring between nut and collar"), h=ph(13.0, "SPH", "whole plug, measured against its ring", 1)),
    dims=dict(
        ring_len=HP(1.9, "visible part"),
        tube_dia=ph(8.3, "SPH", tol=0.6),
        rubber_ring_dia=ph(12.4, "SPH", "black ring beside the bright one", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="its free end; the height runs along the arm to the front",
        solids=[
            dict(rz=[[3.2, 0], [3.9, 0], [4.15, 0.4], [4.15, 1.2], [3.2, 1.2], [3.2, 0]], colour="#141415"),
            dict(rz=[[3.2, 1.2], [4.0, 1.2], [4.0, 9.5], [3.2, 9.5], [3.2, 1.2]]),
            dict(rz=[[3.2, 9.4], [6.2, 9.4], [6.2, 10.9], [3.2, 10.9], [3.2, 9.4]], colour="#141415"),
            dict(rz=[[3.2, 10.9], [6.3, 10.9], [6.5, 11.1], [6.5, 12.7], [6.3, 13.0], [3.2, 13.0], [3.2, 10.9]]),
        ],
        c="photo",
        src="SPH+R06+R05",
        tol=0.6,
    ),
    look=dict(type="headshell"),
    material="chrome-plated metal, rubber ring",
    colour="#cbccd0",
    finish="polished",
    refs=[
        ("SPH", "whole plug"),
        ("R05", "bright ring beside the nut"),
        ("R06", "the same from above"),
        ("R27", "loose headshells"),
    ],
    build=["Turned sleeve with a bright ring and a rubber ring; most of it is hidden in the nut."],
    unknown=["guide pin and contacts"],
)

# ---- cartridge and wires (in the maker's pictures; not in the box) --------------------------------------------------------
CT = lambda v, how="maker's side and angled picture", tol=0.6: photo(v, "SIDE+HERO", how, tol)
P.part(
    "cartridge",
    "Cartridge (shown by the maker, not supplied)",
    "other",
    dict(w=CT(15.4, "across the two ears"), d=CT(33.0, "from its contacts to the slope"), h=CT(12.6, "from the headshell down")),
    dims=dict(body_w=CT(10.4), block_h=CT(7.0), slope_len=CT(9.5)),
    profile=dict(
        kind="solids",
        base="8.6 under the arm axis; the point is 68 after the second bend",
        solids=[
            dict(
                side=[
                    [hy(71.5), 5.4],
                    [hy(71.5), 12.0],
                    [hy(80.0), 12.2],
                    [hy(88.3), 12.8],
                    [hy(98.0), 4.4],
                    [hy(97.0), 4.2],
                    [hy(85.5), 4.2],
                    [hy(85.5), 5.4],
                ],
                w=10.4,
                round=0.3,
            ),
            dict(box=[15.4, 7.2, 2.6], r=2.0, at=[0, hy(84.9), 9.6]),
            dict(box=[10.0, 14.0, 5.4], at=[0, hy(78.8), 0], colour="#77787a"),
            dict(box=[9.4, 5.0, 8.0], at=[0, hy(69.5), 3.0], colour="#1b1b1c"),
        ]
        + [
            dict(cyl=[1.2, 5.0], at=[x, hy(67.0), z], axis=[0, -1, 0], colour="#d6d4cc", metal=True)
            for x in (-2.9, 2.9)
            for z in (4.6, 9.2)
        ],
        c="photo",
        src="SIDE+HERO",
        tol=0.8,
    ),
    look=dict(type="headshell"),
    material="plastic",
    colour="#101011",
    finish="gloss black, grey lower block",
    detail=["Only for the look of the maker's pictures: a turntable cartridge is bought by the owner."],
    refs=[("HERO", "at an angle"), ("SIDE", "from the side"), ("FRONT", "from the front")],
    build=["Black block with a sloping front, two ears for the screws, four contact pins at the rear."],
    unknown=["its underside"],
)
P.part(
    "stylus",
    "Red stylus (shown by the maker, not supplied)",
    "other",
    dict(w=CT(12.2), d=CT(13.3, "from 85.5 to 98.8 after the second bend"), h=CT(5.6, "with the needle")),
    dims=dict(front_h=CT(4.1), needle_dia=CT(0.9, tol=0.3)),
    profile=dict(
        kind="solids",
        base="point of the needle, 10.5 under the arm axis; the point is 68 after the second bend",
        solids=[
            dict(
                side=[[hy(85.5), 2.1], [hy(85.5), 6.1], [hy(98.4), 6.0], [hy(98.8), 5.4], [hy(97.6), 2.4], [hy(96.8), 2.1]],
                w=12.2,
                round=0.3,
            ),
            dict(box=[3.0, 1.2, 1.4], at=[0, hy(98.4), 1.9], cut=True),
            dict(path=[[0, hy(88.0), 3.0], [0, hy(93.6), 0.5]], dia=0.9, colour="#c9c6bc"),
            dict(rz=[[0, 0], [0.35, 0.7], [0, 0.75]], at=[0, hy(93.8), 0], colour="#e5e2d8"),
        ],
        c="photo",
        src="SIDE+HERO",
        tol=0.8,
    ),
    look=dict(type="headshell"),
    material="plastic",
    colour="#d3202c",
    finish="satin red",
    refs=[("HERO", "red front with a notch"), ("SIDE", "from the side")],
    build=["Red shoe under the front of the cartridge, thin needle below."],
)
P.part(
    "shell_screw",
    "Screw of the cartridge",
    "screw",
    dict(dia=ph(5.0, "HERO", "round slotted head", 0.4), h=ph(2.6, "HERO+SIDE", "head", 0.6)),
    dims=dict(slot_w=ph(0.7, "HERO", tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.5, 0], [2.5, 2.0], [2.1, 2.6], [0, 2.6]]), dict(box=[6, 0.7, 1.4], at=[0, 0, 1.7], cut=True)],
        c="photo",
        src="HERO",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfccc4",
    finish="bright",
    refs=[("HERO", "two, in the slots of the headshell"), ("TOP", "the same from above")],
    build=["Round head with one slot."],
)
WC = (("#c0302b", -2.9, 4.6, -3.0), ("#2f8a45", 2.9, 4.6, 3.0), ("#e8e6df", -2.9, 9.2, -1.0), ("#3c6fb5", 2.9, 9.2, 1.0))
P.part(
    "lead_wires",
    "Four lead wires in the headshell",
    "cable",
    dict(
        w=ph(7.4, "SPH+HERO", "side by side in the trough", 1),
        d=ph(20.0, "SPH+HERO", "from the plug to the cartridge", 2),
        h=ph(7.0, "SIDE+HERO", tol=1.5),
    ),
    dims=dict(wire_dia=ph(1.0, "SPH", tol=0.3), clip_len=ph(5.0, "SPH", "silver clip under a clear sleeve", 1)),
    profile=dict(
        kind="solids",
        base="8.6 under the arm axis; the point is 68 after the second bend",
        solids=[
            q
            for c, x, z, a in WC
            for q in (
                dict(
                    path=[
                        [a, hy(46.0), 10.6],
                        [a, hy(51.0), 10.4],
                        [a * 1.2, hy(55.0), 9.0],
                        [x, hy(59.0), z + 0.4],
                        [x, hy(62.0), z],
                    ],
                    dia=1.0,
                    colour=c,
                ),
                dict(path=[[x, hy(61.6), z], [x, hy(66.2), z]], dia=1.7, colour="#d6d4cc", metal=True),
            )
        ],
        c="photo",
        src="SPH+HERO+SIDE",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="stranded wire with metal clips",
    colour="#c0302b",
    finish="red, green, white and blue",
    refs=[
        ("SPH", "four wires with their clips on the spare part"),
        ("HERO", "green, blue and red wire"),
        ("SIDE", "from the side"),
    ],
    build=["Four thin wires from the plug through the trough to the pins of the cartridge."],
    unknown=["which colour goes to which pin"],
)


# ---- arm rest, lifter, lever ---------------------------------------------------------------------------------------------
def band(L, w):
    """outline of a stroke of width w along the points L"""
    side = []
    for s in (1, -1):
        for i in (range(len(L)) if s > 0 else range(len(L) - 1, -1, -1)):
            a, b = L[max(i - 1, 0)], L[min(i + 1, len(L) - 1)]
            n = math.hypot(b[0] - a[0], b[1] - a[1])
            side.append([L[i][0] - s * w / 2 * (b[1] - a[1]) / n, L[i][1] + s * w / 2 * (b[0] - a[0]) / n])
    return side


pol = lambda r, a: (px + r * math.cos(math.radians(a)), py + r * math.sin(math.radians(a)))
HOUSE = [
    (368.6, 113.0),
    (368.8, 128.0),
    (370.6, 137.5),
    (372.2, 146.5),
    (373.6, 150.6),
    (376.2, 153.5),
    (379.0, 154.1),
    (381.8, 153.2),
    (383.6, 150.4),
    (384.8, 146.5),
    (386.4, 138.5),
    (387.2, 130.0),
    (387.2, 113.0),
]
P.part(
    "rest_housing",
    "Nose that carries arm rest and lifter",
    "panel",
    dict(w=A(18.6, "x 368.6 to 387.2"), d=A(41.1, "y 113.0 to 154.1"), h=A(9.1, "from 8.9 to 18.0 over the top face")),
    dims=dict(nose_r=A(7.8, "round the post"), slot_w=A(2.5, "dark curved slot in its top", 0.6)),
    profile=dict(
        kind="solids",
        base="8.9 over the top face; the point is the pivot",
        solids=[
            dict(xy=rel(HOUSE), h=9.1, round=0.4),
            dict(
                xy=rel(band([(377.3, 114.5), (377.6, 118.0), (379.0, 122.0), (381.2, 125.2), (384.0, 127.5)], 2.5)),
                h=4,
                at=[0, 0, 7.4],
                cut=True,
            ),
        ],
        c="photo",
        src="R06+R05+R98+R93",
        tol=0.4,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[("R06", "from above"), ("R05", "at an angle"), ("R04", "from the side"), ("R93", "closer"), ("M5", "drawn")],
    build=["Tongue with a round nose that stands out over the edge of the base disc."],
)
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=A(8.4, "round foot"), h=A(5.0, "from 18.0 to 23.0 over the top face")),
    dims=dict(post_dia=A(4.3), foot_h=A(2.0)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [4.2, 0], [4.2, 1.7], [3.9, 2.0], [2.15, 2.0], [2.15, 5.0], [0, 5.0]])],
        c="photo",
        src="R06+R04+R98",
        tol=0.3,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[("R04", "from the side"), ("R98", "closer"), ("R93", "closer")],
    build=["Round foot with a thin post."],
)
CR = [
    (-9.4, 29.6),
    (-9.4, 24.6),
    (-7.6, 23.6),
    (-3.4, 23.0),
    (-2.6, 22.6),
    (4.2, 22.6),
    (5.6, 25.5),
    (6.6, 30.0),
    (6.6, 45.6),
    (5.2, 45.6),
    (4.4, 33.0),
    (3.2, 30.3),
    (0, 29.4),
    (-3.8, 29.6),
]
CL = [
    (-3.6, 47.5),
    (-1.6, 47.4),
    (-1.1, 43.1),
    (4.8, 43.1),
    (7.4, 42.4),
    (8.3, 40.5),
    (8.3, 25.2),
    (5.2, 25.2),
    (4.6, 37.5),
    (3.0, 38.7),
    (0.6, 39.4),
    (-1.8, 38.9),
    (-4.0, 37.8),
    (-5.0, 39.0),
    (-4.8, 43.0),
]
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=A(16.0, "from its tongue to the upright cheek"), d=A(7.0), h=A(23.0, "from 22.6 to 45.6 over the top face")),
    dims=dict(seat_h=A(29.4, "where the tube lies, over the top face"), cheek_t=A(1.4)),
    profile=dict(
        kind="solids",
        base="22.6 over the top face; the point is the post",
        solids=[dict(pts=[[a, r2(b - 22.6)] for a, b in CR], d=7.0, at=[0, -0.2, 0], round=0.35)],
        c="photo",
        src="R98+R93+R05+R06",
        tol=0.4,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    refs=[
        ("R98", "rest and clamp from the rear"),
        ("R93", "closer"),
        ("R05", "from the front"),
        ("HERO", "at an angle"),
        ("M5", 'named "Tonearm clip"'),
    ],
    build=["Flat tongue with a round seat, upright cheek on the right."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "lever",
    dict(w=A(14.6), d=A(3.5, "hook 1.8 thick, pivot leg behind it"), h=A(22.3, "from 25.2 to 47.5 over the top face, closed")),
    dims=dict(hook_t=A(1.8), thumb_h=A(4.4, "tab on top")),
    profile=dict(
        kind="solids",
        base="25.2 over the top face; the point is the post",
        solids=[
            dict(pts=[[a, r2(b - 25.2)] for a, b in CL], d=1.8, at=[0, -4.1, 0], round=0.3),
            dict(
                pts=[[5.8, 0], [9.6, 0], [9.6, 13.6], [8.6, 15.3], [6.8, 15.3], [5.8, 13.6]], d=2.9, at=[0, -5.25, 0], round=0.4
            ),
        ],
        c="photo",
        src="R98+R93+R05",
        tol=0.5,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black",
    motion=dict(kind="swing", axis="y", note="a hook over the tube; it swings up and stays open"),
    refs=[
        ("R98", "closed hook from the rear"),
        ("R93", "closer"),
        ("R05", "from the front"),
        ("M5", 'text: it stays in the "up" position while open'),
    ],
    build=["Flat hook with a tab on top, short pivot leg beside the cheek of the rest."],
)
LIFT = (
    [pol(39.6, a) for a in range(100, 155, 5)]
    + [pol(39.2, 156), pol(38.0, 157.3), pol(36.6, 156.3), pol(36.0, 154.5)]
    + [pol(36.0, a) for a in range(150, 99, -5)]
    + [(381.5, 129.7), (384.6, 129.2), (386.2, 129.9), (386.9, 131.5), (386.2, 133.1), (384.6, 133.8), (380.0, 135.0)]
)
PAD = (
    [pol(36.0, a) for a in range(100, 155, 6)] + [pol(36.0, 155.5), pol(31.5, 148.0)] + [pol(31.5, a) for a in range(142, 99, -6)]
)
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(
        w=A(round(max(a for a, _ in LIFT) - min(a for a, _ in LIFT + PAD), 1)),
        d=A(round(max(b for _, b in LIFT) - min(b for _, b in PAD), 1)),
        h=A(6.9, "from 19.5 to 26.4 over the top face, lowered", 0.4),
    ),
    dims=dict(
        curve_r=A(37.9, "middle of the ridge from the pivot"),
        ridge_w=A(3.4),
        arc_from=A(100, "degrees from the right, toward the player", 2),
        arc_to=A(157, tol=2),
    ),
    profile=dict(
        kind="solids",
        base="19.5 over the top face; the point is the pivot",
        solids=[
            dict(xy=rel(LIFT), h=4.7, round=0.3),
            dict(xy=rel(PAD), h=5.0, at=[0, 0, 0.5], round=0.3),
            dict(path=[[r2(a - px), r2(b - py), 5.2] for a, b in (pol(37.9, q) for q in range(99, 155, 5))], dia=3.4),
            dict(ball=3.4, at=rel([pol(37.9, 154)])[0] + [3.5]),
            dict(cyl=[9.2, 3.9], at=rel([(378.8, 126.35)])[0] + [-0.5]),
            dict(cyl=[5.4, 1.2], at=rel([(378.8, 126.35)])[0] + [2.4], cut=True),
        ],
        c="photo",
        src="R06+R05+R98+R93",
        tol=0.4,
    ),
    look=dict(type="arm_lift"),
    material="plastic, soft grained pad",
    colour="#161617",
    finish="satin black",
    motion=dict(kind="lift", axis="z", travel_mm=est(8, "the lever lifts the stylus clear of the record", 3)),
    refs=[("R06", "curve from above"), ("R05", "at an angle"), ("R93", "closer"), ("R98", "from the rear"), ("M5", "drawn")],
    build=["Curved bar about the pivot with a round ridge on top, screwed on at its right end."],
)
P.part(
    "lifter_screw",
    "Screw of the arm lifter",
    "screw",
    dict(dia=A(5.0, tol=0.4), h=est(1.6, "flat pan head in its seat", 0.5)),
    dims=dict(cross_w=A(2.8, tol=0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.5, 0.9], [1.8, 1.6], [0, 1.6]]),
            dict(box=[2.8, 0.6, 1.4], at=[0, 0, 0.8], cut=True),
            dict(box=[0.6, 2.8, 1.4], at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="R06+R93",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#b9b7b0",
    finish="bright",
    refs=[("R06", "from above"), ("R93", "closer"), ("R05", "at an angle")],
    build=["Pan head with a cross recess."],
)
LVA = (3.4, 6.1, 18.2)
P.part(
    "lifter_lever",
    "Lifter lever",
    "lever",
    dict(
        w=A(7.4, "x 396.0 to 403.4"),
        d=A(13.0, "from its foot in the slot to the end", 0.5),
        h=A(30.8, "from 11.5 to 42.3 over the top face, lowered", 0.5),
    ),
    dims=dict(
        rod_dia=A(2.7, tol=0.2),
        handle_len=A(19.5),
        handle_w=A(6.4, "at its foot"),
        handle_t=A(4.4, "at its foot"),
        handle_end_w=A(5.2),
        handle_end_t=A(2.8),
        lean_deg=A(21.0, "toward the player and to the right", 2),
    ),
    profile=dict(
        kind="solids",
        base="11.5 over the top face; the point is its foot in the slot",
        solids=[
            dict(path=[[0, 0, 0], [1.0, 1.95, 5.9], [2.0, 3.9, 11.8], [2.4, 4.6, 14.0]], dia=2.7),
            dict(
                inset=[[0.5, 0], [0, 0.9], [0.35, 10], [0.65, 18.9], [0.95, 19.4]],
                w=6.4,
                d=4.4,
                r=2.2,
                at=[2.0, 3.9, 11.8],
                axis=list(LVA),
            ),
            dict(
                inset=[[0, 0], [0, 0.15]],
                w=4.3,
                d=2.3,
                r=1.1,
                at=[r2(2.0 + 3.4 * 19.45 / 19.5), r2(3.9 + 6.1 * 19.45 / 19.5), r2(11.8 + 18.2 * 19.4 / 19.5)],
                axis=list(LVA),
                colour="#c9c9c7",
                metal=True,
            ),
        ],
        c="photo",
        src="R06+R05+R98+R04",
        tol=0.4,
    ),
    look=dict(type="cue_lever"),
    material="steel rod, plastic handle",
    colour="#19191b",
    finish="satin black, bright end",
    motion=dict(
        kind="swing", axis="x", range_deg=est(55, "slot 11.9 long", 15), note="toward the player: arm down; back: arm up"
    ),
    refs=[
        ("R05", "at an angle"),
        ("R98", "from the rear right"),
        ("R04", "from the side"),
        ("R06", "from above"),
        ("M5", 'named "Tonearm lever"'),
    ],
    build=["Thin rod from the slot, oval handle with a flat bright end."],
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
DC = lambda v, how="closed cover: side picture and photo through the cover", tol=0.6: photo(v, "SIDE+R11", how, tol)
YC, YH = 176.0, -9.0
OUTF = [[-222.37, -8], [-216.2, 65.5], [216.2, 65.5], [222.37, -8]]
OUTS = [[-174.93, -8], [-169.1, 65.5], [165.2, 65.5], [172.27, -8]]
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=DC(443.4, "lower edge, x 3.3 to 446.7"),
        d=DC(345.8, "lower edge, y 1.7 to 347.5"),
        h=DC(65.5, "over the top face; with 90.4 it gives the published 156"),
    ),
    dims=dict(
        top_w=DC(432.4),
        top_d=DC(334.3),
        wall_t=DC(2.5, tol=0.4),
        top_edge_r=DC(4.6, tol=0.6),
        corner_r=DC(3.4, tol=0.6),
        notch_w=ph(37.6, "R90", "two low cut-outs in the lower edge of the rear wall for the hinges", 1.5),
        notch_h=ph(4.4, "R90", tol=1.2),
    ),
    profile=dict(
        kind="solids",
        base="its lower edge",
        solids=[
            dict(pts=OUTF, d=460, within=dict(pts=OUTS, d=500, turn=90), round=4.0),
            dict(inset=[[-0.7, -9], [0, 0], [5.6, 63.0]], w=438.4, d=340.8, r=2.5, at=[0, -1.6, 0], cut=True),
            dict(box=[500, 420, 12], at=[0, 0, -12], cut=True),
        ]
        + [dict(box=[37.6, 14, 4.8], at=[x, -174.3, -0.4], cut=True) for x in (-139.0, 139.0)],
        c="photo",
        src="SIDE+R11+R90",
        tol=0.7,
    ),
    look=dict(type="other"),
    material="clear acrylic (est), smoke tint",
    colour="#8d9490",
    finish="clear, slightly grey; glossy",
    motion=dict(kind="swing", axis="x", range_deg=est(70, "stands open and leans back in the maker's front picture", 15)),
    refs=[
        ("R11", "closed, from the front"),
        ("SIDE", "closed, from the right"),
        ("OWN3", "open"),
        ("FRONT", "open, from the front"),
        ("R90", "loose, with the cut-outs"),
        ("M3", "text: in the box"),
    ],
    build=["Hollow box, 2.5 walls that lean in, soft edges.", "Two low cut-outs in the rear edge."],
)


def corners(w, z0, z1, r, n=5):
    return (
        [[-w / 2, z0], [w / 2, z0]]
        + [
            [r2(w / 2 - r + r * math.cos(math.radians(90 * i / n))), r2(z1 - r + r * math.sin(math.radians(90 * i / n)))]
            for i in range(n + 1)
        ]
        + [
            [r2(-w / 2 + r - r * math.sin(math.radians(90 * i / n))), r2(z1 - r + r * math.cos(math.radians(90 * i / n)))]
            for i in range(n + 1)
        ]
    )


HG = lambda v, how="spare part photo and side picture", tol=0.8: photo(v, "SPC+SIDE+R11", how, tol)
P.part(
    "cover_hinge",
    "Hinge of the dust cover",
    "hinge",
    dict(
        w=HG(35.5, "double plate, x 67.5 to 103 and 348 to 384"),
        d=HG(22.2, "from the inner plate to the knuckle", 1.5),
        h=HG(61.5, "from the end of the plug to the top of the plate", 3),
    ),
    dims=dict(
        plate_top_z=HG(28.5, "over the top face"),
        plate_corner_r=HG(2.5),
        plate_t=est(2.1, "two plates hold the wall of the cover between them", 0.5),
        knuckle_dia=HG(9.0),
        knuckle_y=HG(-9.0, "behind the rear edge"),
        knuckle_z=HG(1.5, "over the top face", 1.0),
        pin_dia=HG(2.9, tol=0.3),
        plug_w=est(16.8, "fits into the holder, 17.1 inside", 0.4),
        plug_plate_w=est(28.0, "fits into the slit of the holder, 28.9 wide", 0.6),
        plug_len=est(32.0, "as deep as the holder", 3),
    ),
    profile=dict(
        kind="solids",
        base="axis of the pin; the cover is closed",
        solids=[
            dict(
                side=[[9.0, -0.5], [10.9, -0.5], [12.9, 27.0], [10.8, 27.0]],
                w=60,
                at=[0, 0, 0],
                within=dict(pts=corners(35.5, -1, 27.0, 2.5), d=80),
            ),
            dict(
                side=[[13.75, -0.5], [15.7, -0.5], [17.7, 27.0], [15.6, 27.0]],
                w=60,
                within=dict(pts=corners(35.5, -1, 27.0, 2.5), d=80),
            ),
            dict(side=[[9.0, -0.5], [15.7, -0.5], [15.95, 2.7], [9.25, 2.7]], w=35.5),
        ]
        + [
            dict(
                side=[
                    [10.0, 25.0],
                    [3.4, 15.2],
                    [-3.3, 2.6],
                    [-4.4, 0.8],
                    [-4.4, -0.8],
                    [-3.0, -3.3],
                    [0, -4.5],
                    [4.4, -1.0],
                    [9.4, -0.5],
                ],
                w=2.3,
                at=[x, 0, 0],
            )
            for x in (-9.6, 9.6)
        ]
        + [dict(side=[[9.6, -0.4], [9.8, 2.2], [3.6, 6.0], [2.6, 4.0]], w=18.0)]
        + [
            q
            for s in (-1, 1)
            for q in (
                dict(cyl=[9.0, 4.2], at=[s * 10.6, 0, -4.5 + 4.5], axis=[s, 0, 0], bevel=0.8),
                dict(cyl=[2.9, 4.5], at=[s * 10.7, 0, 0], axis=[s, 0, 0], colour="#d2d1cb", metal=True),
                dict(
                    side=[
                        [6.4, -9.0],
                        [6.4, -4.0],
                        [4.7, 2.6],
                        [1.0, 5.4],
                        [-4.0, 5.2],
                        [-4.0, 4.7],
                        [4.7, 0],
                        [2.0, -5.0],
                        [-3.6, -6.0],
                        [-3.6, -9.0],
                    ],
                    w=3.6,
                    at=[s * 12.4, 0, 0],
                ),
            )
        ]
        + [dict(box=[28.0, 2.5, 26.0], r=0.3, at=[0, 7.6, -34.5]), dict(box=[16.8, 9.8, 27.0], r=0.6, at=[0, 1.4, -34.5])],
        c="photo",
        src="SPC+SIDE+R11",
        tol=1.5,
    ),
    look=dict(type="hinge"),
    material="black plastic, steel pin",
    colour="#141417",
    finish="satin",
    motion=dict(kind="swing", axis="x", range_deg=est(70, "see the dust cover", 15)),
    detail=[
        "Two parallel plates take the rear wall of the cover between them.",
        "Two cheeks run from the plates to the two round knuckles; the steel pin shows at both ends.",
        "The plug below drops into the holder on the rear wall: a box in front and a wider flat plate behind it.",
    ],
    refs=[
        ("SPC", "spare part"),
        ("R11", "through the closed cover"),
        ("SIDE", "from the side"),
        ("OWN3", "on the open cover"),
        ("R90", "two in the box"),
    ],
    build=["Double plate, two cheeks, two knuckles with a pin, plug."],
    unknown=["spring inside"],
)
P.part(
    "cover_pad",
    "Soft pad of the dust cover",
    "foot",
    dict(
        w=m4(5.2, "x 2.7 to 7.9"),
        d=m4(7.0, "y 317.0 to 324.0"),
        h=est(5.0, "a clip over the lower edge; seen only from above", 2),
    ),
    profile=dict(
        kind="solids",
        base="1 under the lower edge",
        solids=[dict(box=[5.2, 7.0, 5.0], r=0.6, bevel=0.5), dict(box=[2.3, 9.0, 5.0], at=[-0.6, 0, 1.4], cut=True)],
        c="est",
        src=None,
        tol=1.5,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("M4", "left and right, drawn"), ("R11", "black spot at the side"), ("R90", "black spots on the loose cover")],
    build=["Small clip on the lower edge near the front; the cover rests on it."],
)

# ---- loose pieces in the box ---------------------------------------------------------------------------------------------
BX = lambda v, how="beside the 39.25 adapter in the same photo", tol=1.5: photo(v, "R90", how, tol)
P.part(
    "extra_weight",
    "Additional weight",
    "other",
    dict(dia=BX(13.7), h=BX(20.5, tol=2.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [6.4, 0], [6.85, 0.5], [6.85, 20.0], [6.4, 20.5], [0, 20.5]])],
        c="photo",
        src="R90",
        tol=2,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#3b3f4a",
    finish="dark, seen through its bag",
    refs=[("R90", "small cylinder in a bag, lower right"), ("M3", 'text: "Additional Counterweight"')],
    build=["Plain small cylinder."],
    unknown=["its thread and end faces"],
)
coil = lambda w, l, d, n, s=0.0: [
    [
        r2((w / 2 - (i // 24) * d * 0.9) * math.cos(2 * math.pi * i / 24)),
        r2((l / 2 - (i // 24) * d * 0.9) * math.sin(2 * math.pi * i / 24)),
        r2(d / 2 + s * (i // 24)),
    ]
    for i in range(24 * n + 1)
]
P.part(
    "power_cord",
    "Power cable",
    "cable",
    dict(w=BX(66.0, "bundle", 6), d=BX(220.0, "bundle", 15), h=est(16.0, "two layers", 5)),
    dims=dict(
        cable_dia=BX(6.8, tol=0.8),
        plug_w=BX(36.0, "mains plug of the review unit (Schuko)", 3),
        length=est(1500, "usual length; not published", 500),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=coil(62, 215, 6.8, 3), dia=6.8),
            dict(path=[[-20, 60, 10], [-12, 85, 11], [0, 95, 11]], dia=6.8),
            dict(rz=[[0, 0], [15, 0], [18.5, 3], [18.5, 16], [12, 30], [5, 36], [0, 36]], at=[18, -85, 18], axis=[-1, 0.2, 0]),
            dict(cyl=[4.8, 19], at=[18, -94, 18], axis=[1, -0.2, 0], colour="#c9b98a", metal=True),
            dict(cyl=[4.8, 19], at=[18, -76, 18], axis=[1, -0.2, 0], colour="#c9b98a", metal=True),
            dict(box=[22, 34, 16], r=3, at=[-22, 88, 1]),
        ],
        c="est",
        src=None,
        tol=8,
    ),
    look=dict(type="cable"),
    material="PVC cable",
    colour="#141415",
    finish="satin black",
    refs=[("R90", "bundle with a European plug"), ("M3", "text: in the box")],
    build=["Bundle of cable with a mains plug and an IEC C13 plug."],
    unknown=["length"],
)
P.part(
    "rca_cable",
    "Stereo RCA cable",
    "cable",
    dict(w=BX(30.0, "bundle", 4), d=BX(178.0, "bundle with its plugs", 10), h=est(9.0, "two layers", 3)),
    dims=dict(plug_dia=BX(12.0), plug_len=BX(38.0, tol=3), length=est(1200, "usual length; not published", 400)),
    profile=dict(
        kind="solids",
        solids=[dict(path=coil(27, 118, 3.0, 3), dia=3.0), dict(path=coil(22, 112, 3.0, 2)[:49], dia=3.0)]
        + [
            q
            for x, c in ((-12, "#e0352f"), (-1, "#e0352f"), (9, "#f1f0ec"), (20, "#f1f0ec"))
            for q in (
                dict(
                    rz=[[0, 0], [5.6, 0], [6.0, 2], [6.0, 14], [3.6, 22], [3.4, 30], [0, 30]],
                    at=[x, 88, 6.0],
                    axis=[0, -1, 0],
                    colour=c,
                ),
                dict(cyl=[10.0, 3.0], at=[x, 88, 6.0], axis=[0, 1, 0], colour="#c8a33e", metal=True),
                dict(cyl=[3.2, 12.0], at=[x, 88, 6.0], axis=[0, 1, 0], colour="#c8a33e", metal=True),
            )
        ],
        c="est",
        src=None,
        tol=8,
    ),
    look=dict(type="cable"),
    material="PVC cable, gold-plated plugs",
    colour="#151516",
    finish="satin black, red and white plugs",
    refs=[("R90", "bundle with two red and two white plugs"), ("M3", "text: in the box")],
    build=["Bundle of a twin cable with two red and two white plugs."],
    unknown=["length"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 225.0, 176.0


def on(part, id, x, y, z, src="R05+R06", tol=0.4, how="height over the top face, " + CAMS, **k):
    P.place(
        part,
        id,
        x if isinstance(x, Num) else photo(r2(x), src, None, tol),
        y if isinstance(y, Num) else photo(r2(y), src, None, tol),
        zt(z, src, how, tol),
        **k,
    )


P.place("tub", "body", MX, MY, ph(19.3, "R04+R24", "underside of the foot blocks", 0.4))
on("housing", "housing", MX, MY, -34.3, "FRONT+R95", parent="body")
on("top_cover", "cover", MX, MY, -2.0, "M4", parent="housing")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, est(0.0, "stands on the desk", 0.1), parent="body")
SCREWS = [
    (11.97, 12.91),
    (123.13, 11.07),
    (239.22, 10.97),
    (363.3, 12.91),
    (438.43, 12.86),
    (46.12, 61.34),
    (316.4, 61.34),
    (438.46, 66.39),
    (12.01, 123.23),
    (363.4, 176.39),
    (438.56, 176.25),
    (11.92, 229.19),
    (363.4, 239.4),
    (438.47, 254.35),
    (316.28, 298.38),
    (69.81, 316.45),
    (7.59, 339.56),
    (129.97, 341.65),
    (239.12, 341.78),
    (363.35, 339.93),
    (438.36, 339.9),
]
for i, (a, b) in enumerate(SCREWS):
    P.place(
        "face_screw",
        f"cover.screw_{i + 1:02d}",
        m4(a),
        m4(b),
        zt(-3.0, "R07+R08", "flush with the plate", 0.2),
        rot=(17 * i) % 60,
        parent="cover",
        face="top",
    )
for n, a, f in (("l", 3.0, "left"), ("r", 447.0, "right")):
    for i, b in enumerate(SIDE_SCREWS):
        P.place(
            "side_screw",
            f"side_screw_{n}{i + 1}",
            ph(a, "R04+OWN2", "flush with the wall" + ("; places taken from the right side" if n == "l" else ""), 0.3),
            ph(
                b,
                "R04+SIDE",
                "places taken from the right side; two of the left ones are seen on the owner photo" if n == "l" else None,
                0.4 if n == "r" else 1.5,
            ),
            zt(-11.0, "R04+SIDE", None, 0.3),
            face=f,
            parent="body",
        )
for i, (a, b, w) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        ph(a, "R24+R95", w, 1.2),
        ph(
            b,
            "R24+R95",
            w if w[:4] in ("fron", "righ") else w + ", mirror image of the measured side",
            1.2 if w[:4] in ("fron", "righ") else 3,
        ),
        est(54.3, "end of the well: too dark to measure", 6),
        face="bottom",
        parent="body",
    )
RX = ph(371.5, "R25+R04", "socket panel: 78.5 behind the right side wall", 0.5)
BELLY = zt(-59.5, "R24+R95", "raised middle of the underside", 1.0)
P.place(
    "socket_panel",
    "side.panel",
    ph(369.5, "R25+R04", "its back; the face lies 78.5 behind the side wall", 0.5),
    pn(175.65),
    zt(-55.45, "R04+R01", None, 0.3),
    face="right",
    parent="body",
)
for i, b in enumerate((106.1, 146.0)):
    P.place(
        "inlet_screw",
        f"side.ac_in.screw_{i + 1}",
        RX,
        pn(b),
        zt(-56.5, "R04+R01", None, 0.3),
        rot=25 + 40 * i,
        face="right",
        parent="side.panel",
    )
P.place(
    "rating_label",
    "rating_label",
    ph(224.9, "R95+R24", None, 1.5),
    ph(165.65, "R95+R24", None, 1.5),
    BELLY,
    face="bottom",
    parent="body",
)
P.place(
    "barcode_label",
    "barcode_label",
    ph(256.9, "R95+R24", None, 1.5),
    ph(207.25, "R95+R24", None, 1.5),
    BELLY,
    face="bottom",
    parent="body",
)
for n, a in (("l", 86.0), ("r", 364.0)):
    P.place(
        "hinge_holder",
        f"hinge_holder_{n}",
        m4(a),
        m4(0.0),
        zt(-20.4, "R98+M3", "middle of the flange", 0.8),
        face="rear",
        parent="housing",
    )

# ---- placement: sockets, seen by the studio ------------------------------------------------------------------------------
sock = lambda part, id, y, z, name, **k: P.put(
    part,
    "side." + id,
    (pn(y), zt(z, "R04+R01", "height over the top face, " + CAMS, 0.3)),
    "right side",
    name,
    face="right",
    face_x=371.5,
    **k,
)
sock("usb_b", "usb", 235.9, -53.83, "USB", label="USB", manual_ref="side 4: USB port")
sock(
    "line_switch",
    "phono_line",
    214.88,
    -53.1,
    "PHONO/LINE switch",
    label="PHONO",
    manual_ref="side 3: Phono/Line switch",
    positions=["PHONO", "LINE"],
    note="the slider stands at LINE, toward the rear",
)
sock("rca_r", "rca_r", 181.9, -56.55, "RCA output, right", label="R", manual_ref="side 2: RCA outputs")
sock("rca_l", "rca_l", 166.9, -56.55, "RCA output, left", label="L", manual_ref="side 2: RCA outputs")
sock("ac_inlet", "ac_in", 125.98, -56.35, "Power inlet", label="AC IN", manual_ref="side 1: Power input")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
on("platter_well", "deck.platter_well", CX, CY, -8.7, "R94+R93", 0.8, parent="housing")
on("motor_plate", "deck.motor_plate", CX, CY, -2.7, "R94+R93", 0.8, parent="body")
on("motor_rotor", "deck.motor_rotor", CX, CY, -1.3, "R94+R93", 0.8, rot=0, parent="deck.motor_plate")
on("motor_hub", "deck.motor_hub", 181.4, 176.35, -1.0, "R94+R04", 0.8, parent="deck.motor_rotor")
for i, (a, b) in enumerate(((-48.9, -49.5), (48.9, -49.5), (-48.9, 49.5), (48.9, 49.5))):
    on(
        "motor_screw",
        f"deck.motor_screw_{i + 1}",
        cx + a,
        cy + b,
        1.2,
        "R94+R93",
        0.6,
        rot=20 + 25 * i,
        parent="deck.motor_plate",
        face="top",
    )
for i, a in enumerate((-90, -135, 0, 45, 90, 135, 180)):
    on(
        "plate_screw",
        f"deck.plate_screw_{i + 1}",
        cx + 140 * math.cos(math.radians(a)),
        cy + 140 * math.sin(math.radians(a)),
        1.2,
        "R94+R93",
        0.8 if i < 6 else 3,
        rot=15 * i,
        parent="deck.motor_plate",
        face="top",
        note=None if i < 6 else "not seen: placed by symmetry",
    )
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=91.2,
    rim=dict(bottom_r=165.7, lip_r=165.9, cone_bottom_h=1.4, cone_top_r=149.5, cone_top_h=13.85, top_h=13.95),
    strobe=dict(rows=[], note="no dots: 90 shallow grooves, one every 4 degrees"),
    slipmat=dict(dia=297.8, thickness=2.55, ring_r=137.4, ring_w=1.35, color="#1b1b1c"),
    manual_ref="5 Platter",
)
on("platter_damping", "deck.platter_damping", CX, CY, 9.1, "R94", 0.8, parent="deck.platter")
on("slip_mat", "deck.slip_mat", CX, CY, 14.75, "R04+R05", 0.4, parent="deck.platter")
P.put(
    "spindle",
    "deck.spindle",
    (ph(181.4, "R04+R05+R06", None, 0.3), ph(176.35, "R04+R05+R06", None, 0.3)),
    "deck",
    "Centre spindle",
    z_base=107.7,
)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    legend="OFF to ON arc and POWER on the cap",
    positions=["OFF", "ON"],
    manual_ref="1 Power switch and strobe light",
)
on("power_cap", "deck.power.cap", PWX, PWY, 17.8, "R08+R05", 0.4, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    z_base=90.9,
    arc=dict(centre=[38.0, 295.8], r=15.0, from_deg=W0, to_deg=W1),
    light_color="#f4f7ff",
)
on("start_frame", "deck.start_frame", m4(34.015), m4(329.985), -2.65, "R08+M4", 0.6, parent="cover")
P.put(
    "start_key",
    "deck.start_stop",
    (m4(34.165), m4(329.98)),
    "deck",
    "START/STOP",
    legend="START / STOP",
    manual_ref="2 Start/Stop",
)
on("speed_frame", "deck.speed_frame", m4(83.175), m4(336.95), -2.9, "R08+M4", 0.6, parent="cover")
for n, a in ((33, 71.67), (45, 94.67)):
    P.put(
        f"speed_key_{n}",
        f"deck.speed_{n}",
        (m4(a), m4(336.975)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#e9e6ff",
        manual_ref="3 33 and 45 RPM buttons",
    )
on("light_pod", "deck.light_pod", m4(280.265), m4(328.495), -2.6, "R07+M4", 0.6, parent="cover")
P.put(
    "stylus_light",
    "deck.stylus_light",
    (ph(274.85, "R07+R27+R05", None, 0.2), ph(328.65, "R07+R27+R05", None, 0.2)),
    "deck",
    "Stylus light",
    raised=True,
    h_up=26.55,
    light_color="#ffd9a0",
    manual_ref="6 Target light",
)
P.put(
    "light_button",
    "deck.stylus_light_button",
    (ph(286.16, "R07+R27+R05", None, 0.2), ph(328.89, "R07+R27+R05", None, 0.2)),
    "deck",
    "Stylus light button",
    manual_ref="6 Target light",
)
on("ep_seat", "deck.ep_seat", m4(31.02), m4(31.01), -6.4, "M4", 2, parent="cover")
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (m4(31.02), m4(31.01)),
    "deck",
    "EP record adapter",
    z_base=84.1,
    manual_ref="4 45 RPM adapter holder",
)
for id, a, b, q, n in (("start_time", 348.9, 317.9, 208, "START TIME"), ("stop_time", 376.44, 317.98, 218, "STOP TIME")):
    P.put(
        "knob",
        "deck." + id,
        (ph(a, "R07+R27+R05", None, 0.15), ph(b, "R07+R27+R05", None, 0.15)),
        "deck",
        n + " knob",
        label=n,
        pointer_deg=q,
        rot_deg=q,
        manual_ref="7 Start time" if "START" in n else "8 Stop time",
    )
    on("knob_seat", f"deck.{id}.seat", a, b, -1.5, "R07", 0.5, parent="cover")
P.put("range_key", "pitch.range", (m4(372.31), m4(254.6)), "pitch", "RANGE", label="RANGE", manual_ref="10 Pitch range")
P.put(
    "reset_key",
    "pitch.reset",
    (m4(407.02), m4(331.53)),
    "pitch",
    "RESET",
    label="RESET",
    light_color="#eef0ff",
    manual_ref="11 Pitch reset",
)
for n, b in ((8, 273.5), (16, 283.5), (50, 293.5)):
    P.put(
        "range_led",
        f"pitch.range_{n}",
        (m4(372.5), m4(b)),
        "pitch",
        f"Range light {n} %",
        label=f"±{n}",
        light_color="#efeaff",
        manual_ref="10 Pitch range",
    )
on("tempo_bezel", "pitch.bezel", 407.45, 254.8, -3.1, "R07+R05+HERO", 0.4, parent="cover")
on("tempo_plate", "pitch.plate", 407.45, 254.8, -2.85, "R07+R06+R05", 0.4, parent="pitch.bezel")
P.put(
    "tempo_cap",
    "pitch.fader",
    (TB(407.75), TB(254.55, "rests at 0 %")),
    "pitch",
    "TEMPO slider",
    label="TEMPO",
    slot=dict(x=407.1, y0=199.0, y1=310.3, w=3.0),
    travel_mm=100.0,
    range="+-8, +-16, +-50 %",
    orientation="vertical",
    manual_ref="9 Pitch fader",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
arm_on = lambda part, id, x, y, z, src="R06+R05+R98+R93", tol=0.4, **k: on(part, id, x, y, z, src, tol, **k)
arm_on("scale_plate", "tonearm.scale_plate", PX, PY, -1.2, parent="cover")
arm_on("height_ring", "tonearm.height_ring.ring", PX, PY, 0.6, parent="cover")
arm_on("arm_base", "tonearm.base", PX, PY, 8.9, parent="tonearm.height_ring.ring")
arm_on("turret", "tonearm.turret", PX, PY, 12.9, parent="tonearm.base")
arm_on("bearing_dome", "tonearm.bearing_dome", PX, PY, 18.4, parent="tonearm.turret")
arm_on("height_lock", "tonearm.height_lock.lever", HX, HY, 12.9, rot=20 if UNIT == "maker" else 38, parent="tonearm.base")
arm_on("antiskate_dial", "tonearm.anti_skating.dial", *POST, 21.0, parent="tonearm.turret")
arm_on("arm_bracket", "tonearm.bracket", PX, PY, 13.5, rot=205.1, parent="tonearm.turret")
arm_on("gimbal", "tonearm.gimbal", PX, PY, 26.1, rot=YAW, parent="tonearm.bracket")
YU = (math.cos(math.radians(YAW)), math.sin(math.radians(YAW)))
arm_on("ring_nut", "tonearm.ring_nut_top", PX, PY, 53.5, rot=30, parent="tonearm.bracket", face="top")
for n, s in (("l", -1), ("r", 1)):
    arm_on(
        "ring_nut",
        f"tonearm.ring_nut_{n}",
        px + s * 17.3 * YU[0],
        py + s * 17.3 * YU[1],
        35.5,
        axis=(s * YU[0], s * YU[1], 0),
        rot=40,
        parent="tonearm.gimbal",
    )


def along(part, id, v, axis, **k):
    x, y, z = arm(0, v)
    arm_on(part, id, x, y, z, axis=axis, **k)  # a piece on the middle line of the arm body


along("arm_body", "tonearm.body", -21.4, V3, parent="tonearm.gimbal")
x, y, z = arm(0, 0)
arm_on("arm_tube", "tonearm.tube", x, y, z, parent="tonearm.body")
x, y, _ = arm(0, -9.0)
arm_on("arm_wires", "tonearm.wires", x, y, 22.8, src="R01+R04", tol=1.5, rot=r2(T), parent="tonearm.body")
along("rear_shaft", "tonearm.rear_shaft", -21.4, BACK3, parent="tonearm.body")
along("pressure_ring", "tonearm.pressure_ring", -35.1 - SLIDE, BACK3, parent="tonearm.counterweight")
along("counterweight", "tonearm.counterweight", -44.9 - SLIDE, BACK3, parent="tonearm.rear_shaft")
for i, v in enumerate((57.9, 61.45)):
    along("weight_band", f"tonearm.weight_band_{i + 1}", -v - SLIDE, BACK3, rot=2.5 * i, parent="tonearm.counterweight")


def headed(part, id, s, u, h, **k):
    x, y, z = sh(s, u, h)
    arm_on(part, id, x, y, z, **k)


headed("locking_nut", "tonearm.locking_nut.nut", 28.0, 0, 0, axis=HS3, parent="tonearm.tube")
headed("shell_plug", "tonearm.headshell.plug", 30.4, 0, 0, axis=HS3, parent="tonearm.locking_nut.nut")
headed("headshell", "tonearm.headshell.shell", 68.0, 0, 3.5, axis=N3, rot=r2(TURN), parent="tonearm.locking_nut.nut")
for n, u, q in (("l", -6.4, 25), ("r", 6.4, -30)):
    headed("shell_screw", f"tonearm.shell_screw_{n}", 85.0, u, 5.25, axis=N3, rot=r2(TURN + q), parent="tonearm.headshell.shell")
headed("cartridge", "tonearm.cartridge", 68.0, 0, -8.6, axis=N3, rot=r2(TURN), parent="tonearm.headshell.shell")
headed("stylus", "tonearm.stylus", 68.0, 0, -10.5, axis=N3, rot=r2(TURN), parent="tonearm.cartridge")
headed("lead_wires", "tonearm.lead_wires", 68.0, 0, -8.6, axis=N3, rot=r2(TURN), parent="tonearm.headshell.shell")
RPX, RPY = 379.02, 146.3
arm_on("rest_housing", "tonearm.rest_housing", PX, PY, 8.9, parent="tonearm.base")
arm_on("rest_post", "tonearm.rest_post", RPX, RPY, 18.0, parent="tonearm.rest_housing")
arm_on("arm_rest", "tonearm.arm_rest.rest", RPX, RPY, 22.6, rot=-12, parent="tonearm.rest_post")
arm_on("arm_clamp", "tonearm.arm_clamp.hook", RPX, RPY, 25.2, rot=-12, parent="tonearm.arm_rest.rest")
arm_on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 19.5, parent="tonearm.rest_housing")
arm_on("lifter_screw", "tonearm.lifter_screw", 378.8, 126.35, 21.4, rot=20, parent="tonearm.arm_lifter.bar", face="top")
arm_on("lifter_lever", "tonearm.lifter_lever.lever", 397.0, 126.3, 11.5, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G_ = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M5", **k)
q2 = lambda x, y, *_: (A(round(x, 1)), A(round(y, 1)))
TIP = sh(93.8, 0, -10.5)
PATH = [[round(v, 1) for v in arm(*q)[:2]] for q in TUBE]
G_(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.scale_plate",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bearing_dome",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.ring_nut_top",
        "tonearm.ring_nut_l",
        "tonearm.ring_nut_r",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.wires",
        "tonearm.rear_shaft",
    ],
    dia=119.2,
    h=54.1,
    manual_ref="12 Tonearm",
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=379.27, y=96.05),
        effective_length_mm=234.5,
        overhang_mm=20.95,
        offset_angle_deg=20,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(px - 181.4, py - 176.35), 2), published_derived=213.55),
        rest_stylus=dict(x=round(TIP[0], 1), y=round(TIP[1], 1)),
        pivot_to_stylus_line_deg=round(math.degrees(math.atan2(TIP[0] - px, TIP[1] - py)), 2),
        headshell_axis_deg=round(-TURN, 2),
        arm_axis_h_mm=ZA,
        arm_axis_falls_deg=TILT,
        top_h_mm=54.1,
        tube_dia_mm=8.8,
        tube_path_rest_xy=dict(points=[[379.3, 96.1]] + PATH),
        rear_stub=dict(dir_xy=[BACK3[0], BACK3[1]], length_mm=65.5, dia_mm=13.2),
        counterweight=dict(
            centre_behind_pivot_mm=56.3,
            dia_mm=29.7,
            length_mm=22.8,
            pressure_ring=dict(dia_mm=30.4, len_mm=9.3, scale="0 to 2.5 g, a mark every 0.1 g, one turn = 3 g"),
        ),
        gimbal_yoke=dict(yaw_deg=YAW, top_h_mm=53.5, bracket_deg=205.1),
        turret=dict(dia_mm=36.0, h_mm=20.4),
        base_well=dict(dia_mm=119.2, depth_mm=0, rings_dia_mm=[119.2, 86.8, 80.4, 36.0, 30.8]),
        height_ring=dict(dia_mm=86.8, h_mm=9.3, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[round(v, 1) for v in sh(43.2)[:2]],
            plate_len_mm=49.6,
            plate_w_mm=20.7,
            plate_t_mm=3.7,
            nut_dia_mm=13.5,
            nut_len_mm=13.5,
            finger_lift_len_mm=20.6,
            color="#1c1c1e",
        ),
        arm_rest=dict(x=RPX, y=RPY, h_mm=45.6),
        arm_lift=dict(x=round(pol(37.9, 128)[0], 1), y=round(pol(37.9, 128)[1], 1), dia_mm=3.4, h_mm=26.4),
    ),
)
G_(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    q2(*arm(0, -56.3 - SLIDE)),
    ["tonearm.counterweight", "tonearm.weight_band_1", "tonearm.weight_band_2"],
    dia=29.7,
    h=50.9,
    part_of="tonearm.arm",
    manual_ref="19 Counterweight and scale ring",
)
G_(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    q2(*arm(0, -39.7 - SLIDE)),
    ["tonearm.pressure_ring"],
    dia=30.4,
    h=51.0,
    part_of="tonearm.arm",
    scale="0 to 2.5 g",
)
G_(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    q2(*sh(68.0)),
    [
        "tonearm.headshell.shell",
        "tonearm.headshell.plug",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=20.7,
    d=49.6,
    h=round(sh(75.0, 0, 7.2)[2], 1),
    rotation_deg=round(-TURN, 2),
    part_of="tonearm.arm",
    manual_ref="14 Headshell",
)
G_(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    q2(*sh(34.75)),
    ["tonearm.locking_nut.nut"],
    dia=13.5,
    h=round(sh(34.75, 0, 6.75)[2], 1),
    part_of="tonearm.arm",
    manual_ref="13 Tonearm lock nut",
)
G_(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=86.8,
    h=9.3,
    scale="0 to 6 mm",
    legend="HEIGHT ADJ., 0 to 6 mm",
    manual_ref="18 Height adjustment",
)
G_(
    "tonearm.height_lock",
    "Arm height lock lever",
    "tonearm_lock",
    (A(HX), A(HY)),
    ["tonearm.height_lock.lever"],
    dia=8.6,
    h=15.2,
    base_z=12.9,
    legend="LOCK",
    manual_ref="18 Lock lever",
)
G_(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (A(POST[0]), A(POST[1])),
    ["tonearm.anti_skating.dial"],
    dia=18.8,
    h=25.95,
    base_z=21.0,
    legend="ANTI-SKATING, 0 to 7",
    manual_ref="17 Anti-skate dial",
)
G_(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (A(397.0), A(126.3)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=402.4, y=136.3),
    w=6.4,
    d=13.0,
    h=42.3,
    manual_ref="16 Tonearm lever",
)
G_(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    q2(*pol(37.9, 128)),
    ["tonearm.arm_lifter.bar", "tonearm.lifter_screw"],
    dia=3.4,
    h=26.4,
    curve_r_mm=37.9,
)
G_(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (A(RPX), A(RPY)),
    ["tonearm.arm_rest.rest", "tonearm.rest_post", "tonearm.rest_housing"],
    dia=8.4,
    h=45.6,
)
G_(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (A(379.9), A(142.4)),
    ["tonearm.arm_clamp.hook"],
    w=14.6,
    d=3.5,
    h=47.5,
    part_of="tonearm.arm_rest",
    manual_ref="15 Tonearm clip",
)

# ---- dust cover, closed, and the loose pieces ----------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, MY, H, shown=False)
for n, a in (("l", 86.0), ("r", 364.0)):
    P.place(
        "cover_hinge",
        f"dust_cover.hinge_{n}",
        HG(a, "middle of the holder", 0.8),
        HG(YH),
        zt(1.5, "R11+SIDE", "axis of the pin", 1),
        parent="dust_cover",
        shown=False,
    )
for n, a in (("l", 5.3), ("r", 444.7)):
    P.place(
        "cover_pad",
        f"dust_cover.pad_{n}",
        m4(a),
        m4(320.5),
        est(89.4, "a clip round the lower edge", 1),
        parent="dust_cover",
        shown=False,
        mirror=True if n == "r" else None,
    )
P.place(
    "extra_weight",
    "loose.extra_weight",
    est(-60, "beside the deck", 0),
    est(60, "beside the deck", 0),
    0,
    shown=False,
    note="loose in the box",
)
P.place(
    "power_cord",
    "loose.power_cord",
    est(560, "beside the deck", 0),
    est(130, "beside the deck", 0),
    0,
    shown=False,
    note="loose in the box",
)
P.place(
    "rca_cable",
    "loose.rca_cable",
    est(640, "beside the deck", 0),
    est(130, "beside the deck", 0),
    0,
    shown=False,
    note="loose in the box",
)

# ---- printing on the face plate ------------------------------------------------------------------------------------------
WHITE = "#e9e9ea"


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        src,
        text=t,
        size_mm=k.pop("size_mm", round(abs(y1 - y0), 2)),
        color=k.pop("color", WHITE),
        **k,
    )


def bar(x0, y0, x1, y1, w, src="TOP", **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) - w / 2, 2),
            round(min(y0, y1) - w / 2, 2),
            round(max(x0, x1) + w / 2, 2),
            round(max(y0, y1) + w / 2, 2),
        ],
        src,
        points=[[x0, y0], [x1, y1]],
        line_mm=w,
        color=k.pop("color", WHITE),
        **k,
    )


say("START", 26.8, 325.45, 41.8, 329.2, "M4+R08", level=2.1)
bar(20.56, 330.6, 47.94, 330.6, 0.55, "M4+R08", level=2.1)
say("STOP", 27.9, 331.9, 40.3, 335.6, "M4+R08", level=2.1)
say("33", 75.75, 335.75, 79.25, 338.3, "M4+R08", level=1.45)
say("45", 87.05, 335.75, 90.65, 338.3, "M4+R08", level=1.45)
for dx, t, x0, x1 in ((0.0, "START TIME", 341.83, 356.44), (27.5, "STOP TIME", 369.94, 383.22)):
    say(t, x0, 304.22, x1, 306.33, "M4+R07")
    bar(339.9 + dx, 328.03, 341.6 + dx, 328.03, 0.45, "R07", note="minus")
    bar(357.4 + dx, 328.05, 359.17 + dx, 328.05, 0.45, "R07", note="plus")
    bar(358.28 + dx, 327.11, 358.28 + dx, 329.0, 0.45, "R07", note="plus")
    bar(344.6 + dx, 326.1, 343.0 + dx, 328.9, 0.35, "R07", note="thin end of the scale")
    bar(353.6 + dx, 326.1, 355.5 + dx, 329.0, 1.2, "R07", note="thick end of the scale")
say("RANGE", 366.6, 254.0, 376.9, 256.0, "M4+R07", level=1.53)
say("RESET", 402.3, 330.4, 412.8, 333.2, "M4+R07", level=1.45)
for n, x1, y0, y1 in ((8, 379.57, 272.29, 274.64), (16, 381.14, 282.21, 284.57), (50, 381.79, 292.21, 294.57)):
    say(f"±{n}", 375.36, y0, x1, y1, "M4+R07")
say("TEMPO", 401.8, 184.5, 413.4, 187.2, "M4+R06")
say("0%", 423.3, 252.9, 428.2, 255.7, "M4+R07")
for k in range(19):
    y = round(205.0 + 5.555 * k, 2)
    if k % 9 == 0:
        bar(396.0, y, 405.7, y, 0.9, "M4+R07", level=-1.65)
        bar(408.5, y, 419.2, y, 0.9, "M4+R07", level=-1.65)
    else:
        bar(397.6, y, 405.7, y, 0.5, "M4+R07", level=-1.65)
        bar(408.5, y, 417.8, y, 0.5, "M4+R07", level=-1.65)
say("-%", 405.8, 194.5, 410.2, 196.5, "M4+R07", level=-1.65)
say("+%", 405.25, 313.25, 409.6, 315.2, "M4+R07", level=-1.65)
say("NTX", 301.5, 327.3, 311.4, 336.3, "M4+R07", style="thin condensed capitals", note="model name, first half")
say("1000", 311.9, 327.3, 331.06, 336.3, "M4+R07", style="bold condensed figures", note="model name, second half")
P.brand([301.5, 320.75, 331.1, 326.1], "TOP", "maker logo")
P.print(
    "printed_arc",
    [44.0, 38.6, 318.9, 313.5],
    "TOP",
    centre=[181.45, 176.02],
    r_outer=137.4,
    arcs=[dict(a0=0, a1=360, w0=1.35, w1=1.35)],
    level=17.3,
    color="#dcdcdd",
    note="ring on the slip mat; it turns with the mat",
)
P.brand([254, 169, 315, 183], "TOP", "maker logo on the slip mat; it turns with the mat", level=17.3)

# ---- printing on the power knob: it turns 43 degrees; drawn with the knob at ON, as in the maker's pictures -----------------
rad = lambda r, a, c: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]


def curved(t, r, a0, a1, h, lv, c, src, **k):
    P.print(
        "printed_arc_text",
        [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
        src,
        text=t,
        centre=[float(c[0]), float(c[1])],
        r_mm=r,
        from_deg=a0,
        to_deg=a1,
        size_mm=h,
        level=lv,
        color=k.pop("color", WHITE),
        **k,
    )


PW = (38.0, 295.8)
LP = 20.8
curved("OFF", 9.45, 343 - 14.5, 343 + 14.5, 1.9, LP, PW, "TOP+R08")
curved("ON", 9.65, 106 - 9, 106 + 9, 1.9, LP, PW, "TOP+R08")
curved("POWER", 10.85, 259, 200, 1.9, LP, PW, "TOP+R08", reads="from outside")
P.print(
    "printed_path",
    [37.4, 284.9, 48.9, 296.4],
    "TOP+R08",
    points=[rad(10.7, a, PW) for a in range(8, 80, 4)],
    line_mm=0.35,
    level=LP,
    color=WHITE,
    note="arc from OFF to ON",
)
for a, d in ((0, 1), (87, -1)):
    P.print(
        "printed_icon",
        [
            round(min(q[0] for q in (rad(10.7, a, PW), rad(11.9, a + 14 * d, PW), rad(10.6, a + 14 * d, PW))), 2),
            round(min(q[1] for q in (rad(10.7, a, PW), rad(11.9, a + 14 * d, PW), rad(10.6, a + 14 * d, PW))), 2),
            round(max(q[0] for q in (rad(10.7, a, PW), rad(11.9, a + 14 * d, PW), rad(10.6, a + 14 * d, PW))), 2),
            round(max(q[1] for q in (rad(10.7, a, PW), rad(11.9, a + 14 * d, PW), rad(10.6, a + 14 * d, PW))), 2),
        ],
        "TOP+R08",
        icon="half arrow head",
        outline=[rad(10.6, a, PW), rad(11.9, a + 14 * d, PW), rad(10.85, a + 9 * d, PW), rad(10.55, a + 14 * d, PW)],
        level=LP,
        color=WHITE,
    )

# ---- printing on the tonearm base ----------------------------------------------------------------------------------------
PV = (379.27, 96.05)
for m in range(7):
    a = 161.7 - 36.0 * m
    b, e = rad(44.8, a, PV), rad(51.3, a, PV)
    bar(*b, *e, 1.0, "R06+R05", level=0.6)
    curved(str(m), 54.9, round(a + 1.4, 1), round(a - 1.4, 1), 2.6, 0.6, PV, "R06+R05", reads="from outside")
    for j in range(1, 4):
        if m < 6:
            b, e = rad(44.8, a - 9 * j, PV), rad(48.7, a - 9 * j, PV)
            bar(*b, *e, 0.45, "R06+R05", level=0.6)
curved("HEIGHT ADJ.", 53.8, 152.5, 135.0, 2.2, 0.6, PV, "R06+R05", reads="from outside")
curved("mm", 53.8, 304.5, 301.0, 2.2, 0.6, PV, "R06+R05", reads="from outside")
say(
    "LOCK",
    403.4,
    78.5,
    410.9,
    81.2,
    "R06+R05",
    level=12.9,
    size_mm=2.0,
    rotation_deg=-5,
    note="turned 5 degrees counter-clockwise",
)
P.print(
    "printed_path",
    [394.1, 68.5, 405.2, 74.6],
    "R06+R05",
    points=[[394.5, 68.9], [396.5, 69.0], [398.5, 69.4], [400.5, 70.3], [402.3, 71.5], [403.8, 73.0], [404.8, 74.2]],
    line_mm=0.7,
    level=12.9,
    color=WHITE,
    note="direction of LOCK",
)
P.print(
    "printed_icon",
    [404.1, 73.5, 406.8, 76.7],
    "R06+R05",
    icon="arrow head",
    outline=[[404.1, 74.2], [406.3, 73.5], [406.8, 76.7]],
    level=12.9,
    color=WHITE,
)
A0 = (
    19.5 if UNIT == "maker" else 316.5
)  # where the 0 of the ANTI-SKATING dial stands, degrees from the rear edge: it is turned to 7 in the maker's pictures and to about 2 in the photos
for k in range(29):
    a = A0 - 6.6 * k
    b, e = rad(7.7, a, POST), rad(5.95 if k % 4 == 0 else 6.55, a, POST)
    bar(*b, *e, 0.42 if k % 4 == 0 else 0.3, "TOP+R06", level=25.95)
for k in range(8):
    q = A0 - 26.4 * k
    curved(
        str(k),
        4.9,
        round(q + 7, 1),
        round(q - 7, 1),
        1.4,
        25.95,
        POST,
        "TOP+R06",
        reads="upright at 270",
        note="upright when it is turned to the small triangle on the left",
    )
curved("ANTI-SKATING", 5.7, round(A0 + 8.5, 1), round(A0 + 165.5, 1), 1.55, 25.95, POST, "TOP+R06")


# ---- printing on the socket panel: an upright face 78.5 behind the right side wall ----------------------------------------
class Wall(_kit.Plane):
    """an upright face that looks to the right; u runs from its front end to the rear, v down"""

    def __init__(s, at, size, what):
        _kit.Plane.__init__(s, at, 90, size, what)

    def spot(s, u, v, h=0.0):
        return s.x + h, s.y - u, s.z - v

    def frame(s):
        return dict(
            what=s.what,
            origin_mm=[round(float(v), 2) for v in (s.x, s.y, s.z)],
            u_axis=[0, -1, 0],
            v_axis=[0, 0, -1],
            normal=[1, 0, 0],
            tilt_deg=90,
            size_uv_mm=[round(float(v), 2) for v in s.size],
        )


YF, ZT = 256.9, 51.3  # front end of the panel, its upper edge above the desk
P.planes["socket_panel"] = Wall((371.55, YF, ZT), (162.5, 32.7), "the socket panel, upright, looking to the right")
P.leans["socket_panel"] = dict(P.planes["socket_panel"].frame(), c="photo", src="R25+R04", tol=0.5)


def panel(kind, y0, y1, z0, z1, src="R04+M4", points=None, **k):
    """y0 > y1 (from left to right as you look at it), z0 > z1 (from the top down), both over the top face"""
    more = dict(points_uv=[[round(YF - a, 2), round(ZT - H0 - b, 2)] for a, b in points]) if points else {}
    P.print(
        kind,
        None,
        src,
        face="right",
        on="socket_panel",
        uv=[round(YF - y0, 2), round(ZT - H0 - z0, 2), round(YF - y1, 2), round(ZT - H0 - z1, 2)],
        color=k.pop("color", "#151517"),
        **more,
        **k,
    )
    f = P.prints["right"][-1]
    f["rect"] = [round(y1, 2), round(H0 + z1, 2), round(y0, 2), round(H0 + z0, 2)]
    if points:
        f["points"] = [[round(a, 2), round(H0 + b, 2)] for a, b in points]


H0 = 90.4
for t, y0, y1, z0, z1 in (
    ("USB", 238.9, 232.8, -64.6, -67.0),
    ("PHONO", 226.6, 215.45, -64.45, -66.7),
    ("LINE", 211.9, 205.45, -64.45, -66.7),
    ("R", 182.8, 181.0, -64.3, -66.5),
    ("L", 167.6, 166.3, -64.3, -66.5),
    ("AC IN", 157.5, 148.9, -60.5, -62.7),
    ("100V-240V", 159.4, 147.1, -63.2, -64.8),
    ("~", 146.3, 144.0, -63.6, -64.4),
    ("50/60Hz", 156.9, 148.0, -65.8, -67.5),
    ("45W", 155.5, 150.6, -68.3, -70.0),
):
    panel(
        "printed_text",
        y0,
        y1,
        z0,
        z1,
        text=t,
        size_mm=round(z0 - z1, 2),
        **(dict(note="48W on the unit in the maker's picture") if t == "45W" else {}),
    )
for a, b in (
    ((214.8, -55.9), (214.8, -59.4)),
    ((221.1, -59.4), (208.55, -59.4)),
    ((221.1, -59.4), (221.1, -62.9)),
    ((208.55, -59.4), (208.55, -62.9)),
):
    panel(
        "printed_line",
        max(a[0], b[0]) + 0.17,
        min(a[0], b[0]) - 0.17,
        max(a[1], b[1]) + 0.17,
        min(a[1], b[1]) - 0.17,
        points=[a, b],
        line_mm=0.35,
        note="bracket from the switch to PHONO and LINE",
    )

# ---- maker marks on the walls: left blank ----------------------------------------------------------------------------------
P.brand([125.8, 62.1, 225.3, 79.5], "R04+SIDE", "maker logo, black on silver, 99.5 x 17.4", face="right")
P.brand([175.3, 64.0, 275.2, 80.8], "FRONT+R05", "maker logo, white on black, 99.9 x 16.8", face="front")

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
import json

for key, file, name, note in (
    (
        "HERO",
        "work/cam-hero.json",
        "HERO",
        "solved on a private copy: the maker's picture is stretched upright by 0.8 %, taken out first",
    ),
    ("R05", "work/cam-r05.json", "R05 photo", "real photo, lens curve taken out first"),
    ("R06", "work/cam-r06.json", "R06 photo", "real photo, lens curve taken out first"),
    ("R04", "work/cam-r04.json", "R04 photo", "real photo of the right side"),
    ("R24", "work/cam-r24.json", "R24 photo", "real photo from below"),
):
    if os.path.exists(f"{P.raw}/{file}"):
        P.camera_file(key, file, name, note)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", "laid over a private copy of the straight picture")

# ---- spare parts ---------------------------------------------------------------------------------------------------------
P.spare(
    ["headshell", "shell_plug", "lead_wires"],
    "TWMT320030106",
    P.src["SPH"]["url"],
    "https://instrumentalparts.com/headshell-numark/",
    "the headshell from below: trough, plug, four wires",
)
P.spare(
    ["counterweight", "pressure_ring", "weight_band"],
    "TWMT360160401",
    P.src["SPW"]["url"],
    "https://instrumentalparts.com/counterweight-numark/",
    "the weight with its pressure ring",
)
P.spare(
    "cover_hinge",
    "TWPT203040802",
    P.src["SPC"]["url"],
    "https://instrumentalparts.com/hinge-assembly-numark/",
    "one hinge of the dust cover from the rear",
)

P.gaps = [
    "No picture of the rear wall and none straight from the left could be found (looked for pictures on numark.com, bonedo.de, audiofanzine.com, reverb.com, instrumentalparts.com, the shops and reviews in images.json): the rear wall is taken as plain and black like the front, the left wall as the mirror image of the right one without the socket recess.",
    "Places that turned the tools away and would have helped: tonecontrol.eu and bhphotovideo.com (bot check), static.ra.co (403).",
    "The maker's own pictures show an earlier unit: ribbed, taller START TIME and STOP TIME knobs, 48W on the socket panel, a red and black cartridge that is not in the box. This packet follows the sold unit (review and owner photos).",
    "The arm lies loosely in its rest and the weight slides on its shaft: the packet stands as in the maker's angled picture (arm 3.93 degrees, weight 5 mm nearer to the pivot than in the review photos). For the overlays on real photos the script is run with UNIT=photo.",
    "Estimates because no picture shows them: thickness of the face plate, depth of the frames round the keys, height of the 45 adapter, hidden ends of screws, how deep the case screws sit, the plug of the cover hinges, length of both cables.",
    "Nothing inside the case is described: no service manual is on line.",
]
P.brief = dict(
    summary="Direct drive turntable with a black face plate, a silver one-piece lower case that forms both side walls, an S-shaped black tonearm, a ribless platter with 90 grooves instead of strobe dots and a hinged smoke-tinted cover. The sockets sit in a recess on the right side.",
    start_from="The PLX-500 packet: the same kind of tonearm on a height ring, the same START/STOP corner and lamp row. Every size here is this unit's own.",
    new_shapes=[
        "Platter: a 37 degree cone with 90 round-ended grooves, one every 4 degrees; no dots.",
        "Lower case: silver tub with four foot blocks, a raised belly with ramps and a recess for the sockets on the right.",
        "Power knob: bright metal sleeve with a quarter window for the strobe, black ribbed cap with OFF, ON and POWER on a circle.",
        "Tonearm base: height ring with fine ribs, keyhole deck, bracket like an upside-down U, gimbal with two bearing bosses, lifter bar with a round ridge.",
        "Headshell with an open trough below, two stepped slots and a bent finger lift with an end knob.",
        "START TIME and STOP TIME knobs with a hollow flank and a raised white line.",
        "Tempo slider in a sunk plate, cap with a saddle shape and a white line that runs down both ends.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal: the stylus is 234.5 mm from the pivot (published).",
    "The power knob turns 43 degrees from OFF to ON; its printing turns with it.",
    "Turning the height ring lifts base, arm and weight together by up to 6 mm.",
    "START/STOP, the chosen speed, the chosen range and RESET glow white with a violet tinge; off they are black with white print.",
    "The stylus lamp pops up 26.5 mm; pushed down it goes out.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
