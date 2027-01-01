"""VL12 Prime packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
All heights in the notes are above the desk unless they say otherwise; the printed top face stands at 90.97."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

P = Packet("denon-dj-vl12-prime", raw=os.environ.get("RAW", "/home/user/raw/denon-dj-vl12-prime"), kit=KIT)
M = "manual/VL12-Prime-User-Guide-v1.4.pdf"
P.source("M3", M, page=3, title="User guide p.3: list of what is in the box, true-to-scale top view", tag="drw", tol=0.3)
P.source("M4", M, page=4, title="User guide p.4: names and functions of the top controls")
P.source("M5", M, page=5, title="User guide p.5: true-to-scale views of the left and the right side", tag="drw", tol=0.3)
P.source("M6", M, page=6, title="User guide p.6: setting up platter, headshell and weight", tag="drw", tol=1)
P.source("M27", M, page=27, title="User guide p.27: technical specifications")


def pic(key, start, title):
    rec = next((r for r in P.saved if os.path.basename(r["file"]).startswith(start)), None)
    if not rec:
        raise SystemExit(f"no picture {start}")
    P.source(key, rec["file"], title=title)


for k, s, t in (
    ("TOP", "korn_254740.jpg", "Maker picture, straight from above, 1499 px"),
    ("HERO", "bonedo_Denon_DJ_Prime_VL12.jpg", "Maker picture, three-quarter view, 2340 px"),
    ("H2", "korn_254740_1", "Maker picture, three-quarter view, sharper, 1500 px"),
    ("LEFT", "korn_254740_2", "Maker picture, left side straight on"),
    ("RIGHT", "korn_254740_3", "Maker picture, right side straight on"),
    ("RIBS", "korn_254740_5", "Maker picture, mat, grooves and light ring close up"),
    ("B01", "bonedo_001", "Review photo (bonedo.de): whole deck from the front"),
    ("B03", "bonedo_003", "Review photo (bonedo.de): whole deck from high in front, headshell off"),
    ("B04", "bonedo_004", "Review photo (bonedo.de): front wall, front feet, power knob, target light"),
    ("B05", "bonedo_005", "Review photo (bonedo.de): left panel with torque, colour and brightness"),
    ("B06", "bonedo_006n", "Review photo (bonedo.de): right panel with the sockets"),
    ("B07", "bonedo_007", "Review photo (bonedo.de): start and speed keys, power knob"),
    ("B08", "bonedo_008", "Review photo (bonedo.de): target light from the platter side"),
    ("B09", "bonedo_009", "Review photo (bonedo.de): tempo slider, range and reset keys"),
    ("B12", "bonedo_012", "Review photo (bonedo.de): tonearm base from above"),
    ("B13", "bonedo_13", "Review photo (bonedo.de): arm clip and lifter"),
    ("B14", "bonedo_014", "Review photo (bonedo.de): platter removed, light ring, floor, motor"),
    ("B15", "bonedo_015", "Review photo (bonedo.de): platter from below"),
    ("B16", "bonedo_16", "Review photo (bonedo.de): everything in the box"),
    ("TF", "tmraudio_3faiv05", "Shop photo of a used unit (tmraudio.com): front wall and front feet"),
    ("TL", "tmraudio_2ZSxi9p", "Shop photo of a used unit (tmraudio.com): from the front left"),
    ("TR", "tmraudio_2ZSLqiN", "Shop photo of a used unit (tmraudio.com): from the front right"),
    ("TB", "tmraudio_3iM1bk6", "Shop photo of a used unit (tmraudio.com): rear wall"),
    ("TB2", "tmraudio_3bGuJww", "Shop photo of a second used unit (tmraudio.com): rear wall"),
    ("TS", "tmraudio_3gJILyJ", "Shop photo of a used unit (tmraudio.com): sockets close up"),
    ("TX", "tmraudio_2BLi8L9", "Shop photo (tmraudio.com): what is in the box"),
    ("W03", "djworx_denon-VL-12-turntable-review-3.", "Review photo (djworx.com): grooves of the platter and light ring, macro"),
    ("W04", "djworx_denon-VL-12-turntable-review-4.", "Review photo (djworx.com): power knob and keys"),
    ("W07", "djworx_denon-VL-12-turntable-review-7.", "Review photo (djworx.com): target light from the side"),
    ("W09", "djworx_denon-VL-12-turntable-review-9.", "Review photo (djworx.com): print and plate screw"),
    ("W11", "djworx_denon-VL-12-turntable-review-11.", "Review photo (djworx.com): tempo slider at an angle"),
    ("W12", "djworx_denon-VL-12-turntable-review-12.", "Review photo (djworx.com): tonearm from above at an angle"),
    ("W13", "djworx_denon-VL-12-turntable-review-13.", "Review photo (djworx.com): bracket, gimbal and height ring"),
    ("W14", "djworx_denon-VL-12-turntable-review-14.", "Review photo (djworx.com): arm clip close up"),
    ("W16", "djworx_denon-VL-12-turntable-review-16.", "Review photo (djworx.com): foot taken off, from above"),
    ("DS", "digitaldjtips_Denon-VL12-strobe", "Review photo (digitaldjtips.com): power knob and grooves of the platter"),
    (
        "S177",
        "skyfiaudio_denon-vl12-prime-turntable-with-ortofon-blue-cartridge-177",
        "Shop photo of a used unit (skyfiaudio.com): left panel and ledge",
    ),
    (
        "S453",
        "skyfiaudio_denon-vl12-prime-turntable-with-ortofon-blue-cartridge-453",
        "Shop photo of a used unit (skyfiaudio.com): right panel and ledge",
    ),
    (
        "S503",
        "skyfiaudio_denon-vl12-prime-turntable-with-ortofon-blue-cartridge-503",
        "Shop photo of a used unit (skyfiaudio.com): headshell from the front",
    ),
    (
        "S421",
        "skyfiaudio_denon-vl12-prime-turntable-with-ortofon-blue-cartridge-421",
        "Shop photo of a used unit (skyfiaudio.com): front edge, socket of the target light",
    ),
    (
        "S440",
        "skyfiaudio_denon-vl12-prime-turntable-with-ortofon-blue-cartridge-440",
        "Shop photo of a used unit (skyfiaudio.com): rear wall and slope below",
    ),
    ("PCAP", "bigcommerce_PT710", "Spare part photo: slider cap"),
    ("PLIGHT", "bigcommerce_TWMT322", "Spare part photo: target light with its plug"),
    ("PWEIGHT", "bigcommerce_TWMT360", "Spare part photo: weight with its scale ring"),
    ("PARM", "bigcommerce_PA15", "Spare part photo: tonearm with gimbal"),
    ("PSLIDER", "bigcommerce_VRS", "Spare part photo: slider under the cap"),
    ("PMOTOR", "bigcommerce_MD993", "Spare part photo: motor"),
    ("PBASE", "bigcommerce_TWPT350", "Spare part photo: tonearm base from above"),
    ("PSHELL", "bigcommerce_TWMMT35", "Spare part photo: headshell from above"),
    ("PCLIP", "bigcommerce_PT32", "Spare part photo: arm clip with its pin"),
    ("PFOOT", "bigcommerce_TWPT073", "Spare part photo: foot from below and from the side"),
):
    pic(k, s, t)

# ---- helpers -------------------------------------------------------------------------------------------------------------
JOIN = "cameras of 8 real photos solved together with the lens curve"


def t3(v, how="top view of the user guide, true to scale", tol=0.25):
    return drw(v, "M3", how, tol)


def s5(v, how="side views of the user guide, true to scale", tol=0.3):
    return drw(v, "M5", how, tol)


def ph(v, src, how=None, tol=0.4):
    return photo(v, src, how, tol)


r2 = lambda v: round(float(v), 3)
Z0 = 90.97


def ring(r, n=48, x=0.0, y=0.0):
    return [[r2(x + r * math.sin(2 * math.pi * i / n)), r2(y - r * math.cos(2 * math.pi * i / n))] for i in range(n)]


def rrect(w, d, r, x=0.0, y=0.0, n=5):
    return [
        [
            r2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n))),
            r2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * k / n))),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    ]


def slot(a, b, w, n=8):
    """round-ended slot of width w from point a to point b"""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    return [
        [
            r2(b[0] + w / 2 * math.cos(t - math.pi / 2 + math.pi * i / n)),
            r2(b[1] + w / 2 * math.sin(t - math.pi / 2 + math.pi * i / n)),
        ]
        for i in range(n + 1)
    ] + [
        [
            r2(a[0] + w / 2 * math.cos(t + math.pi / 2 + math.pi * i / n)),
            r2(a[1] + w / 2 * math.sin(t + math.pi / 2 + math.pi * i / n)),
        ]
        for i in range(n + 1)
    ]


def ribs(ro, ri, n, share=0.5):
    out = []
    for k in range(n):
        for r, a in ((ri, 0.02), (ro, 0.5 - share / 2), (ro, 0.5 + share / 2), (ri, 0.98)):
            t = 2 * math.pi * (k + a) / n
            out.append([r2(r * math.sin(t)), r2(-r * math.cos(t))])
    return out


arcp = lambda x, y, r, a0, a1, n=12: [
    [r2(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), r2(y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
]  # degrees from x to the right toward the player


def band(L, w):
    side = []
    for s in (1, -1):
        for i in (range(len(L)) if s > 0 else range(len(L) - 1, -1, -1)):
            a, b = L[max(i - 1, 0)], L[min(i + 1, len(L) - 1)]
            n = math.hypot(b[0] - a[0], b[1] - a[1])
            side.append([r2(L[i][0] - s * w / 2 * (b[1] - a[1]) / n), r2(L[i][1] + s * w / 2 * (b[0] - a[0]) / n)])
    return side


HEX = lambda af: [
    [r2(af / math.sqrt(3) * math.cos(math.radians(60 * k))), r2(af / math.sqrt(3) * math.sin(math.radians(60 * k)))]
    for k in range(6)
]
RZ = lambda *q: [list(p) for p in q]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(451, "M27"), t3(355.05, "outline of the top view; published 355", 0.2)
H = s5(90.97, "printed top face above the desk; the width scale of the side view gives it", 0.4)
CX, CY = t3(180.47, "circles of the platter"), t3(177.54, "circles of the platter")
PX, PY = t3(378.57, "circles of the tonearm base"), t3(97.55, "circles of the tonearm base")
cx, cy, px, py = (float(v) for v in (CX, CY, PX, PY))
rel = lambda L, x=px, y=py: [[r2(a - x), r2(b - y)] for a, b in L]
FEET = [
    (ph(a, "TF+B04+TB", "middle of the foot, circles fitted on " + JOIN, 1.0), s5(b, "middle of the foot"))
    for b in (55.2, 299.9)
    for a in (83.5, 367.5)
]
P.identity = dict(
    brand="Denon DJ",
    model="VL12 Prime",
    maker="inMusic Brands",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=est(2017, "year named in the task; the reviews were not checked for a date", 1),
    status="discontinued (est: only spare parts and used units were found)",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    s5(12.8, "underside of the lower case above the desk"),
    corner_r=est(0.5, "the corners are sharp in plan: only the edge is broken", 0.4),
    published=dict(
        width_mm=W, depth_mm=pub(355, "M27"), height_mm=pub(150, "M27", "to the top of the tonearm"), weight_kg=pub(12.4, "M27")
    ),
    measured=dict(
        overall_height_mm=s5(148.5, "screw on top of the arm bracket; the left view gives 149.5 and the right one 149.0", 0.8),
        side_wall_bottom_above_desk_mm=s5(57.84),
        foot_ring_bottom_above_desk_mm=s5(1.28),
    ),
    feet=dict(
        count=4,
        dia_mm=70.5,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=70.5,
        shape="brushed metal ring with a rubber pad below, hanging under a black cone",
    ),
    engine=dict(
        body_color="#151516",
        face_color="#1a1a1b",
        top_color="#1b1b1c",
        legend_color="#d9d9da",
        legend_dim_color="#8f8f91",
        top_roughness=0.42,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="top plate, front and rear plate",
        material="brushed aluminium",
        finish="black, fine brushing along the width",
        color="#1b1b1c",
        src="W09+B04",
    ),
    dict(part="side walls", material="metal (est)", finish="black, fine grained", color="#1a1a1b", src="S177"),
    dict(part="lower case", material="moulded plastic (est)", finish="matt black", color="#161617", src="S177+B05"),
    dict(
        part="platter", material="die-cast aluminium", finish="turned bright, grooves left as cast", color="#c9c9cb", src="M27+DS"
    ),
    dict(
        part="tonearm",
        material="chrome-plated metal, bracket and gimbal silver painted",
        finish="polished / fine grained",
        color="#c9cacc",
        src="W12+B13",
    ),
]
P.specs = dict(
    drive="direct drive, quartz lock",
    speeds="33 1/3 and 45 rpm",
    tempo_range_pct="+-8, +-16, +-50",
    starting_torque="Hi 5.0, Lo 3.2 kgf cm",
    running_torque="Hi 3.4, Lo 1.4 kgf cm",
    start_time_s="below 0.4",
    platter_mm=332,
    platter_weight_kg=2.2,
    tonearm="static balance, S-shaped, detachable headshell",
    effective_length_mm=238,
    overhang_mm=25,
    offset_angle_deg=20.5,
    arm_height_range_mm=6,
    power="100-240 V, 50/60 Hz, 65 W, IEC inlet",
    weight_kg=12.4,
)
P.io = [
    dict(panel="right, 34 behind the side wall", what="RCA output, right (red) and left (white)", count=2),
    dict(panel="right, 34 behind the side wall", what="ground screw GND", count=1),
    dict(panel="right, 34 behind the side wall", what="IEC C14 power inlet", count=1),
    dict(panel="left, 34 behind the side wall", what="TORQUE switch, COLOR knob, BRIGHTNESS switch", count=3),
]
P.check("depth of the top view at the scale of its width", 355.05, 355, "M27", 0.2)
P.check("platter diameter in the top view", 332.61, 332, "M27", 0.3)
P.check("height to the screw of the arm bracket", 148.5, 150, "M27", 1.2)
P.check("pivot to spindle against effective length less overhang", math.hypot(px - cx, py - cy), 213, "M27", 0.5)
P.check("start key, width on real photos (8 cameras) against the drawing", 34.4, 34.38, "B03+TF", 1)
P.check("feet, distance along the depth, right against left view", 244.7, 244.7, "M5", 0.3)

# ---- case ----------------------------------------------------------------------------------------------------------------
LINE = [
    (4.49, 57.53),
    (104.3, 16.2),
    (108.0, 14.9),
    (111.7, 14.0),
    (115.5, 13.4),
    (119.3, 12.8),
    (235.7, 12.8),
    (239.6, 13.4),
    (243.4, 14.0),
    (247.1, 14.9),
    (250.7, 16.2),
    (350.57, 57.53),
]
SIDE = [[r2(y - 177.525), r2(z - 12.8)] for y, z in LINE] + [
    [r2(350.57 - 177.525), r2(58.4 - 12.8)],
    [r2(4.49 - 177.525), r2(58.4 - 12.8)],
]
LEDGE = [[-222.1, 44.8], [-191.5, 33.7], [191.5, 33.7], [222.1, 44.8], [222.1, 46], [-222.1, 46]]
PLAN = [
    [191.5, -58.6],
    [191.5, 58.7],
    [209.1, 151.5],
    [209.1, 177],
    [-209.1, 177],
    [-209.1, 151.5],
    [-191.5, 58.7],
    [-191.5, -58.6],
    [-209.1, -151.3],
    [-209.1, -177],
    [209.1, -177],
    [209.1, -151.3],
]
WELLS = [(s, y) for s in (-1, 1) for y in (108.0, 177.5, 247.0)]
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(
        w=ph(444.2, "S177+S453", "between the lower edges of the side walls", 1),
        d=s5(346.1),
        h=s5(45.04, "from 12.8 to the side walls at 57.84"),
    ),
    dims=dict(
        belly_z=s5(12.8),
        belly_y0=s5(119.3),
        belly_y1=s5(235.7),
        slope_deg=s5(22.5, "front and rear slope"),
        ledge_x_outer=ph(3.4, "S177+S453", "ledge under the side wall begins here", 0.6),
        ledge_x_inner=ph(34.0, "S177+S453+B05+TS", "upright panel, from the side wall", 0.5),
        ledge_z_inner=ph(46.5, "S177+S453+B05+TS", "upper edge of the panel", 0.6),
        panel_y0=s5(118.9),
        panel_y1=s5(236.2),
        panel_z0=s5(18.3),
        pod_dia_top=s5(103.4),
        pod_dia_bottom=s5(87.6),
        pod_bottom_z=s5(25.85),
        well_dia=est(8.0, "three dark round holes in each ledge, seen at a flat angle", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="12.8 above the desk",
        solids=[
            dict(side=SIDE, w=460, within=dict(pts=LEDGE, d=400)),
            dict(side=SIDE, w=460, within=dict(xy=PLAN, h=60, at=[0, 0, -2])),
        ]
        + [
            dict(
                rz=[[0, 13.05], [43.0, 13.05], [43.8, 13.85], [51.7, 44.7], [51.7, 45.6], [0, 45.6]],
                at=[r2(float(a) - 225.5), r2(float(b) - 177.525), 0],
            )
            for a, b in FEET
        ]
        + [dict(cyl=[8.0, 30], at=[r2(s * 206.7), r2(y - 177.525), 20], cut=True) for s, y in WELLS]
        + [dict(box=[4.0, 117.3, 28.4], at=[s * 191.5, 0.025, 5.4], cut=True) for s in (-1, 1)],
        c="drw",
        src="M5+S177+S453+B05",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#161617",
    finish="matt black, fine grain",
    detail=[
        "A hull: flat belly in the middle, one straight slope of 22.5 degrees to the front and one to the rear.",
        "Under each side wall a ledge runs inward and down to an upright face 34 inside the wall; that face carries the panel and turns outward in front of and behind it.",
        "Four black cones stand out of the slopes and carry the feet.",
        "Three screws sit deep in each ledge.",
    ],
    refs=[
        ("M5", "outline from both sides"),
        ("S177", "left ledge, panel and slope"),
        ("S453", "right ledge"),
        ("B05", "left panel"),
        ("TF", "cones from the front"),
        ("S440", "rear slope"),
    ],
    build=[
        "Pull the side outline through the width.",
        "Keep what lies over the two ledges, and below them what lies inside the plan outline.",
        "Add the four cones, cut the wells.",
    ],
    unknown=[
        "plan of the belly and anything printed or screwed on it: no picture from straight below was found",
        "walls and ribs inside",
    ],
)
P.part(
    "case_core",
    "Case frame between the side walls",
    "chassis",
    dict(w=t3(444.0, "between the groove lines beside the side walls"), d=t3(355.05), h=s5(31.5, "from 57.84 to the top plate")),
    dims=dict(
        strip_z0=ph(63.2, "B04+TF", "groove under the strip, " + JOIN, 0.4),
        strip_z1=ph(65.9, "B04+TF", "groove under the front plate", 0.4),
        well_dia=ph(341.0, "B14", "round well for platter and light ring", 1),
        well_floor_z=ph(76.0, "B14", "under the floor pieces", 3),
        slider_bay=est(12.0, "depth of the slider bay", 4),
    ),
    profile=dict(
        kind="solids",
        base="57.84 above the desk",
        solids=[
            dict(box=[444.0, 352.0, 31.5]),
            dict(box=[444.0, 355.0, 5.1]),
            dict(box=[444.0, 355.0, 2.6], at=[0, 0, 5.45]),
            dict(cyl=[341.0, 40], at=[r2(cx - 225.5), r2(cy - 177.525), 18.0], cut=True),
            dict(box=[21.0, 126.0, 30], at=[r2(418.55 - 225.5), r2(241.5 - 177.525), 20.0], cut=True),
        ],
        c="photo",
        src="B04+TF+B14",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="metal or moulded plastic (est)",
    colour="#151516",
    finish="satin black",
    detail=[
        "In front and at the rear a narrow strip and a lower lip are seen under the brushed plate, with two fine dark grooves between them."
    ],
    refs=[
        ("B04", "front: plate, strip, lip"),
        ("TF", "the same on a second unit"),
        ("TB", "rear"),
        ("B14", "round well under the platter"),
    ],
    build=["Box with a round well and a bay for the slider.", "Strip and lip in front and at the rear."],
    unknown=["true inside of the case"],
)
CHEEK = [
    [-177.5, 0.6],
    [-176.9, 0],
    [176.9, 0],
    [177.5, 0.6],
    [177.5, 31.6],
    [177.1, 32.7],
    [176.0, 33.13],
    [-176.0, 33.13],
    [-177.1, 32.7],
    [-177.5, 31.6],
]
P.part(
    "side_wall",
    "Side wall",
    "chassis",
    dict(w=t3(3.46, "to the groove line"), d=t3(355.05), h=s5(33.13, "from 57.84 to 90.97")),
    dims=dict(
        groove_w=t3(0.42, "lines 3.04 and 3.46 inside the edge"),
        edge_r=s5(1.5, "broken edge all round, lines at 59.6 and 88.3", 0.4),
    ),
    profile=dict(kind="solids", solids=[dict(pts=CHEEK, d=3.1, turn=90, round=0.7)], c="drw", src="M5+M3", tol=0.3),
    look=dict(type="chassis"),
    material="metal (est)",
    colour="#1a1a1b",
    finish="black with a fine grain, edges rounded",
    detail=["One flat piece on each side, as high as the top face, with a fine groove to the top plate."],
    refs=[
        ("M5", "outline"),
        ("S177", "grain on the left wall"),
        ("B06", "right wall"),
        ("TL", "left wall"),
        ("TR", "right wall"),
    ],
    build=["Flat bar 355 long with soft edges.", "The maker name on it stays blank."],
    unknown=["how it is fixed"],
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(
        w=t3(444.0, "between the grooves"),
        d=t3(355.05, "front and rear edge"),
        h=est(1.6, "usual sheet; no cut edge is seen", 0.5),
    ),
    dims=dict(corner_r=est(0.3, "square corners", 0.3)),
    look=dict(type="plate", brushed="along x"),
    material="brushed aluminium",
    colour="#1b1b1c",
    finish="black, brushed along the width, printing light grey",
    refs=[
        ("M3", "outline and every opening"),
        ("W09", "brushing and print close up"),
        ("B03", "whole plate"),
        ("TOP", "whole plate"),
    ],
    build=["Flat plate, brushed along x.", "Cut one opening for every control from assembly.json."],
    unknown=[
        "true thickness",
        "whether it is one bent sheet with the front and rear plate: the edge looks closed in every photo",
    ],
)
P.part(
    "wall_plate",
    "Front and rear plate",
    "plate",
    dict(
        w=t3(444.0, "between the side walls"),
        d=ph(23.1, "B04+TF", "from 66.4 to 89.5, " + JOIN, 0.5),
        h=est(1.5, "usual sheet", 0.5),
    ),
    dims=dict(
        edge_r=ph(1.0, "TF+B04", "rounded upper edge", 0.5),
        hole_dia=ph(6.4, "B04", "dark ring round the screws, front laid flat", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[444.0, 23.1, 1.5], bevel=0.2)]
        + [dict(cyl=[6.4, 4], at=[r2(u - 225.55), 3.65, -1], cut=True) for u in (33.4, 113.4, 337.7, 417.7)],
        c="photo",
        src="B04+TF",
        tol=0.5,
    ),
    look=dict(type="plate", brushed="along x"),
    material="brushed aluminium",
    colour="#1b1b1c",
    finish="black, brushed along the width",
    refs=[("B04", "front with four screws"), ("TF", "front of a second unit"), ("TB", "rear"), ("TB2", "rear of a third unit")],
    build=["Flat strip with four screws; the maker name on it stays blank."],
    unknown=["true thickness"],
)
SCREW = lambda d, af, sunk: dict(
    kind="solids",
    base="3.0 under the face",
    solids=[
        dict(cyl=[3.0, 2.0]),
        dict(rz=[[0, 0.9], [1.5, 0.9], [d / 2 - 0.1, 2.6], [d / 2 - 0.1, 3.0 - sunk], [0, 3.0 - sunk]]),
        dict(xy=HEX(af), h=3, at=[0, 0, 1.7], cut=True),
    ],
    c="photo",
    src="W09+B04",
    tol=0.3,
)
P.part(
    "face_screw",
    "Screw of the top plate",
    "screw",
    dict(dia=t3(6.0), h=est(3.0, "flat head and a bit of thread", 1)),
    dims=dict(
        opening_dia=t3(6.0, "countersink in the plate"),
        hex_af=ph(2.5, "W09", "six-sided socket across the flats, against the head", 0.3),
    ),
    profile=SCREW(6.0, 2.5, 0.15),
    look=dict(type="screw"),
    material="steel",
    colour="#232324",
    finish="black",
    detail=["The maker's pictures show cross recesses; every real photo shows six-sided sockets, which are taken here."],
    refs=[
        ("W09", "close up"),
        ("B08", "close up beside the light"),
        ("S421", "two heads"),
        ("M3", "all 19 places"),
        ("TOP", "places; drawn with a cross recess"),
    ],
    build=["Countersunk head flush with the plate, six-sided socket."],
    unknown=["thread length"],
)
P.part(
    "wall_screw",
    "Screw of the front and rear plate",
    "screw",
    dict(dia=ph(6.0, "B04+TF", JOIN, 0.3), h=est(3.0, "flat head and a bit of thread", 1)),
    dims=dict(hex_af=ph(2.5, "B04", "six-sided socket", 0.3)),
    profile=SCREW(6.0, 2.5, 0.1),
    look=dict(type="screw"),
    material="steel",
    colour="#232324",
    finish="black with a bright lower edge",
    refs=[("B04", "four in front"), ("TF", "the same"), ("TB", "four at the rear")],
    build=["Countersunk head flush with the plate, six-sided socket."],
    unknown=["thread length"],
)
P.part(
    "case_screw",
    "Screw in the ledge",
    "screw",
    dict(dia=est(6.0, "dark, hardly seen in its hole", 1), h=est(2.5, "usual pan head", 0.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 1.6], [2.2, 2.5], [0, 2.5]]),
            dict(box=[3.4, 0.7, 1.4], at=[0, 0, 1.5], cut=True),
            dict(box=[0.7, 3.4, 1.4], at=[0, 0, 1.5], cut=True),
        ],
        c="est",
        src="S177+S453",
        tol=1,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("S453", "round hole in the right ledge"), ("S177", "holes in the left ledge")],
    build=["Pan head at the end of the hole."],
    unknown=["its true head and depth"],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=s5(70.5), h=s5(24.57, "from 1.28 to 25.85")),
    dims=dict(
        bottom_dia=s5(65.2), chamfer_h=s5(2.2, tol=0.5), stem_dia=ph(34, "PFOOT", "rubber stem inside, against the ring", 2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[32.0, 0], [32.6, 0], [35.25, 2.2], [35.25, 24.57], [33.2, 24.57], [33.2, 3.5], [32.0, 2.6], [32.0, 0]]),
            dict(rz=[[0, 0.6], [32.4, 0.6], [32.4, 3.0], [0, 3.0]], colour="#1a1a1b"),
            dict(cyl=[34, 21.0], at=[0, 0, 3.0], colour="#1c1c1d"),
        ],
        c="drw",
        src="M5+PFOOT",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="aluminium ring, rubber stem",
    colour="#c7bfb8",
    finish="brushed round the ring, warm silver",
    detail=["The ring is a sleeve; the unit hangs in rubber inside it and the foot turns on a thread to level the deck."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M5", "outline"),
        ("B04", "brushed ring"),
        ("PFOOT", "spare part from below and from the side"),
        ("W16", "foot taken off, with its thread"),
        ("TF", "on a used unit"),
    ],
    build=["Sleeve with a bevel at its lower edge, black floor and rubber stem inside."],
    unknown=["thread length", "rubber shape inside"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=s5(39.6), h=s5(1.88, "from the desk into the ring; 1.28 is seen")),
    look=dict(type="foot"),
    material="rubber",
    colour="#2a2a2b",
    finish="matt black",
    refs=[("M5", "pad under the ring"), ("PFOOT", "pad from below")],
    build=["Flat disc."],
)

# ---- light ring, well, motor ---------------------------------------------------------------------------------------------
UW = lambda v, how="circle fitted in the photo without the platter, " + JOIN, tol=0.6: photo(v, "B14", how, tol)
P.part(
    "well_wall",
    "Rim of the platter well",
    "ring",
    dict(dia=t3(340.6, "opening in the top plate"), h=UW(9.4, "from 81.5 to 90.9", 1)),
    dims=dict(opening_dia=t3(340.66), rim_inner_dia=t3(337.5), wall_top_r=UW(168.7), wall_foot_r=UW(165.9)),
    profile=dict(
        kind="solids",
        base="81.5 above the desk",
        solids=[dict(rz=[[165.9, 0], [168.7, 9.0], [168.9, 9.4], [170.3, 9.4], [170.3, 0], [165.9, 0]])],
        c="photo",
        src="B14+M3",
        tol=0.6,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#8e9092",
    finish="satin grey inside, dark upper edge",
    refs=[
        ("B14", "grey wall round the light ring"),
        ("M3", "two circles round the platter"),
        ("W03", "edge beside the lit ring"),
    ],
    build=["Ring with a leaning inner wall."],
)
P.part(
    "light_ring",
    "Light ring under the platter edge",
    "lamp",
    dict(dia=UW(331.8), h=UW(3.0, "from 78.5 to 81.5", 1.5)),
    dims=dict(inner_dia=UW(310.4), opening_dia=t3(340.66)),
    profile=dict(
        kind="solids",
        base="78.5 above the desk",
        solids=[dict(rz=[[155.2, 0], [165.9, 0], [165.9, 3.0], [155.2, 1.2], [155.2, 0]], glow=1.0)],
        c="photo",
        src="B14",
        tol=1,
    ),
    look=dict(type="lamp", style="ring"),
    material="milky plastic",
    colour="#e8ecef",
    finish="white when it is off",
    light=dict(
        colour="any: turned with COLOR on the left side",
        where="whole ring, seen as a bright band round the platter",
        states=["off", "three steps of brightness"],
    ),
    refs=[
        ("B14", "white ring without the platter"),
        ("W03", "lit red"),
        ("TOP", "lit blue"),
        ("RIBS", "lit blue, close up"),
        ("M5", "text: colour and brightness"),
    ],
    build=["White ring that glows; its light is seen through the gap round the platter."],
    unknown=["number of light diodes under it"],
)
VENT = lambda k: slot(
    [97.2 * math.sin(math.radians(5.5 + 6 * k)), -97.2 * math.cos(math.radians(5.5 + 6 * k))],
    [90.7 * math.sin(math.radians(8.3 + 6 * k)), -90.7 * math.cos(math.radians(8.3 + 6 * k))],
    2.8,
    4,
)
P.part(
    "well_floor",
    "Floor of the platter well",
    "panel",
    dict(dia=UW(331.0), h=UW(7.0, "from 76.0 to 83.0", 2)),
    dims=dict(
        grain_r0=UW(114.6, "finely dotted field from here outward"),
        word_ring_r0=UW(101.0),
        word_ring_r1=UW(114.6),
        vent_count=UW(60, "counted", 0),
        vent_pitch_deg=UW(6.0, tol=0.05),
        vent_w=UW(2.8, tol=0.4),
        vent_len=UW(10.8, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="76.0 above the desk",
        solids=[
            dict(cyl=[331.0, 1.5]),
            dict(rz=[[114.6, 1.4], [155.0, 1.4], [155.0, 2.4], [120.0, 6.2], [114.6, 6.4], [114.6, 1.4]]),
            dict(xy=ring(114.7, 96), holes=[ring(83.5, 96)] + [VENT(k) for k in range(60)], h=2.0, at=[0, 0, 5.0]),
            dict(rz=[[112.9, 6.9], [113.5, 6.9], [113.5, 7.2], [112.9, 7.2], [112.9, 6.9]]),
            dict(rz=[[101.4, 6.9], [102.0, 6.9], [102.0, 7.2], [101.4, 7.2], [101.4, 6.9]]),
        ],
        c="photo",
        src="B14",
        tol=1.5,
    ),
    look=dict(type="vent"),
    material="moulded plastic (est)",
    colour="#2a2a2c",
    finish="dark grey, dotted grain outside, plain rings inside",
    detail=[
        "60 slanted slots stand in a ring round the motor cover, one every 6 degrees.",
        "Between them and the grained field a plain ring carries raised words (blank: maker slogan).",
    ],
    refs=[("B14", "whole floor"), ("M6", "the platter is put on; drawn from above")],
    build=["Round floor, a raised ring with 60 slots, two raised circle lines."],
    unknown=["heights are good to about 1.5 only"],
)
P.part(
    "motor_cover",
    "Cover plate over the motor",
    "panel",
    dict(dia=UW(169.3), h=UW(3.1, "from 83.0 to 86.1", 1)),
    dims=dict(hole_dia=UW(99.65), screws=UW(8, "every 45 degrees on a radius of 77.5", 0)),
    profile=dict(
        kind="solids",
        base="83.0 above the desk",
        solids=[dict(rz=[[49.8, 0], [84.65, 0], [84.65, 2.7], [84.2, 3.1], [50.2, 3.1], [49.8, 2.7], [49.8, 0]])],
        c="photo",
        src="B14",
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#333436",
    finish="dark grey, satin",
    refs=[("B14", "plate with eight screws"), ("PMOTOR", "motor that sits under it")],
    build=["Flat ring with a wide hole."],
)
P.part(
    "cover_screw",
    "Screw of the motor cover",
    "screw",
    dict(dia=UW(6.0, "against the plate", 0.8), h=est(1.6, "flat pan head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.9], [2.2, 1.6], [0, 1.6]]),
            dict(box=[3.2, 0.7, 1.2], at=[0, 0, 0.7], cut=True),
            dict(box=[0.7, 3.2, 1.2], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="B14",
        tol=0.8,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2b",
    finish="black",
    refs=[("B14", "eight on a circle"), ("M6", "the place under the platter")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "motor_rotor",
    "Rotor of the motor",
    "other",
    dict(dia=UW(73.6), h=UW(8.6, "from 83.0 to 91.6", 1.5)),
    dims=dict(step_dia=UW(58.3), step_z=UW(89.3, tol=1), recess_dia=UW(41.0, tol=1), hole_dia=UW(4.5, tol=0.6)),
    profile=dict(
        kind="solids",
        base="83.0 above the desk",
        solids=[
            dict(rz=[[0, 0], [36.8, 0], [36.8, 6.3], [29.15, 6.3], [29.15, 8.6], [20.5, 8.6], [20.5, 5.5], [0, 5.5]]),
            dict(cyl=[4.5, 20], at=[22.7, -10.6, -2], cut=True),
            dict(cyl=[4.5, 20], at=[-22.5, 4.8, -2], cut=True),
        ],
        c="photo",
        src="B14",
        tol=1.2,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#b9bbbd",
    finish="plated",
    refs=[("B14", "in the unit"), ("PMOTOR", "spare motor from above")],
    build=["Turned drum with a step and a recess, two through holes."],
    unknown=["everything under the cover"],
)
P.part(
    "motor_hub",
    "Brass hub on the motor shaft",
    "other",
    dict(dia=UW(20.0, tol=1), h=est(14.0, "its cone goes up into the platter", 4)),
    dims=dict(top_dia=est(12.0, "cone narrows upward in the photo", 2)),
    profile=dict(
        kind="solids",
        base="88.5 above the desk",
        solids=[dict(rz=[[0, 0], [10.0, 0], [10.0, 2.5], [6.0, 14.0], [0, 14.0]])],
        c="est",
        src="B14+PMOTOR",
        tol=2,
    ),
    look=dict(type="other"),
    material="brass",
    colour="#cbb067",
    finish="turned",
    refs=[("B14", "round the spindle"), ("PMOTOR", "brass cone")],
    build=["Revolve the profile; the platter hides it."],
    unknown=["true cone"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
RIM = RZ(
    [161.0, 0],
    [165.9, 0],
    [166.3, 0.4],
    [166.3, 1.44],
    [163.5, 1.49],
    [162.3, 1.9],
    [161.1, 2.5],
    [160.0, 3.2],
    [159.0, 4.0],
    [158.1, 4.9],
    [157.2, 6.0],
    [156.5, 7.1],
    [155.55, 8.6],
    [151.75, 11.97],
    [150.2, 13.6],
    [148.9, 15.1],
    [148.4, 15.55],
    [0, 15.55],
    [0, 5.0],
    [50.0, 5.0],
    [50.0, 2.6],
    [161.0, 2.6],
    [161.0, 0],
)
LEAN = math.atan2(11.97 - 8.6, 155.55 - 151.75)


def groove(k, r=1.3, up=0.5):
    """one groove: a rod parallel to the upper cone that dips .8 into it and runs out below the edge of the cone"""
    a = math.radians(1 + 2 * k)
    q0, z0 = 151.55 + up * math.sin(LEAN), 12.15 + up * math.cos(LEAN)
    L = 9.0
    return dict(
        cyl=[2 * r, L],
        at=[r2(q0 * math.sin(a)), r2(-q0 * math.cos(a)), r2(z0)],
        axis=[r2(math.cos(LEAN) * math.sin(a)), r2(-math.cos(LEAN) * math.cos(a)), r2(-math.sin(LEAN))],
        cut=True,
    )


P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=t3(332.61, "rim; published 332"), h=s5(15.55, "from 91.26 to 106.81")),
    dims=dict(
        lip_top_h=s5(1.49),
        neck_r=s5(155.55, "edge between the hollow lower flank and the straight cone, 99.9 above the desk"),
        cone_top_r=s5(151.7, "upper end of the grooves, 103.2 above the desk"),
        cone_lean_deg=s5(41.6),
        top_dia=s5(296.8),
        grooves=ph(180, "B03+TOP", "counted by their rhythm in a real photo and in the maker's picture: one every 2 degrees", 0),
        groove_w=ph(2.4, "W03", "against the spacing of 5.34", 0.3),
        groove_depth=est(0.8, "a straight cut of this depth ends just where the drawing ends the groove, at 97.2", 0.3),
        groove_z0=s5(97.2),
        groove_z1=s5(103.4),
        underside_z=est(93.9, "rubber faced underside: no drawing of it", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="91.26 above the desk",
        solids=[dict(rz=RIM)] + [groove(k) for k in range(180)],
        c="drw",
        src="M5+M3+W03",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#bfc0c2"),
    material="die-cast aluminium",
    colour="#c9c9cb",
    finish="turned and polished; the grooves keep the rough cast skin",
    detail=[
        "No strobe dots. 180 grooves for the fingers, each 2.4 wide: a straight cut in the upper cone that runs out in the hollow flank below it.",
        "From the narrow lip the flank rises in a hollow curve, then a straight cone of about 42 degrees goes up to the shoulder.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("M5", "outline and grooves from both sides"),
        ("M3", "circles from above"),
        ("W03", "grooves and light ring, macro"),
        ("DS", "grooves with their rough floor"),
        ("B15", "underside"),
        ("RIBS", "maker close-up"),
        ("M27", "die-cast aluminium, 332 mm, 2.2 kg"),
    ],
    build=["Revolve the outline.", "Cut 180 grooves, one every 2 degrees."],
    unknown=["heights on the underside"],
)
BL = lambda v, how="picture of the underside, against the platter", tol=2: photo(v, "B15", how, tol)
P.part(
    "platter_rubber",
    "Rubber under the platter",
    "other",
    dict(dia=BL(318.0, tol=4), h=est(1.4, "thin sheet", 0.7)),
    dims=dict(hole_dia=BL(100.0), finger_hole_dia=BL(9.0, "two round holes on opposite sides", 2), finger_hole_r=BL(97.0, tol=3)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=ring(159.0, 96), holes=[ring(50.0, 64), ring(4.5, 24, 97.0, 0), ring(4.5, 24, -97.0, 0)], h=1.4)],
        c="photo",
        src="B15",
        tol=2,
    ),
    look=dict(type="other"),
    material="rubber",
    colour="#1d1d1e",
    finish="matt, fine grain",
    refs=[("B15", "whole underside"), ("B14", "what it lies over")],
    build=["Flat ring with two finger holes; it hides everything above it."],
    unknown=["thickness"],
)
P.part(
    "magnet_ring",
    "Magnet ring in the platter",
    "ring",
    dict(dia=BL(97.0), h=est(4.0, "stands round the rotor", 2)),
    dims=dict(inner_dia=BL(80.0)),
    profile=dict(
        kind="solids", solids=[dict(rz=[[40.0, 0], [48.5, 0], [48.5, 4.0], [40.0, 4.0], [40.0, 0]])], c="photo", src="B15", tol=2
    ),
    look=dict(type="ring"),
    material="magnet",
    colour="#6b3a30",
    finish="reddish brown, matt",
    refs=[("B15", "ring in the middle of the underside"), ("B14", "rotor it surrounds")],
    build=["Plain ring under the platter."],
    unknown=["its height"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=t3(300.33), h=s5(1.81, "from 106.81 to 108.62")),
    dims=dict(
        ring_r=ph(141.4, "TOP+B03+H2", "fine grey printed ring, against the edge of the mat", 1.2),
        ring_w=ph(1.0, "TOP+B03", tol=0.2),
        hole_dia=t3(7.3, tol=0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.7, 0], [149.0, 0], [149.9, 0.3], [150.17, 0.9], [149.9, 1.55], [149.0, 1.81], [3.7, 1.81], [3.7, 0]])
        ],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1b1b1c",
    finish="black felt",
    refs=[("M5", "thickness and round edge"), ("M3", "diameter"), ("B07", "felt and grey ring"), ("TOP", "whole mat")],
    build=["Flat disc, thin printed ring; the maker name on it stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=t3(7.18), h=s5(12.8, "from the mat at 108.6 to 121.4")),
    dims=dict(cylinder_top_z=s5(116.96)),
    profile=dict(
        kind="solids",
        base="top of the slip mat",
        solids=[dict(rz=[[0, -10], [3.59, -10], [3.59, 8.36], [1.2, 12.3], [0.6, 12.75], [0, 12.8]])],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c9c9cb",
    finish="polished",
    refs=[("M5", "cylinder and cone"), ("M3", "circles"), ("B14", "without the platter"), ("B03", "over the mat")],
    build=["Revolve the profile."],
)

# ---- power, start, speed, adapter ----------------------------------------------------------------------------------------
WX, WY = t3(22.84), t3(282.57)
P.part(
    "power_sleeve",
    "Power knob, chrome sleeve",
    "knob",
    dict(dia=t3(31.41), h=s5(21.9, "from the top face to 112.9")),
    dims=dict(
        top_dia=t3(28.76, "inner edge of the sleeve"),
        low_edge_z=s5(109.2, "the front left part of the edge is cut lower; photos give 108.5"),
        window_from_deg=ph(
            5,
            "HERO",
            "opening for the strobe light, lit white in the maker picture; its far end is taken as the mirror image about the line to the spindle",
            12,
        ),
        window_to_deg=ph(107, "HERO", "near end of the lit field", 6),
        low_from_deg=ph(165, "B07+W04", "from the rear edge, clockwise", 6),
        low_to_deg=ph(281, "B07+W04", None, 6),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[14.38, 0], [15.7, 0], [15.7, 21.5], [15.3, 21.9], [14.38, 21.9], [14.38, 0]]),
            dict(rz=[[0, 0], [14.5, 0], [14.5, 1.5], [0, 1.5]]),
            dict(
                xy=[[0, 0]]
                + [[r2(20 * math.sin(math.radians(a))), r2(-20 * math.cos(math.radians(a)))] for a in range(171, 276, 8)],
                h=10,
                at=[0, 0, 18.25],
                cut=True,
            ),
            dict(
                xy=[[0, 0]]
                + [[r2(20 * math.sin(math.radians(a))), r2(-20 * math.cos(math.radians(a)))] for a in range(163, 284, 8)],
                h=10,
                at=[0, 0, 20.1],
                cut=True,
            ),
            dict(
                xy=[[0, 0]]
                + [[r2(20 * math.sin(math.radians(a))), r2(-20 * math.cos(math.radians(a)))] for a in range(5, 108, 6)],
                h=15.0,
                at=[0, 0, 0.8],
                cut=True,
            ),
        ],
        c="drw",
        src="M5+M3+B07",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="chrome-plated metal or plastic",
    colour="#cfd0d2",
    finish="mirror chrome",
    detail=[
        "The upper edge falls in a soft S from the rear and right side to a lower stretch at the front left; there the ribbed cap is seen and turned.",
        "The side toward the platter is open for the strobe light.",
    ],
    refs=[
        ("M3", "circles"),
        ("M5", "outline"),
        ("B07", "from above"),
        ("W04", "from the front"),
        ("DS", "lower edge close up"),
        ("TL", "from the left"),
    ],
    build=["Chrome tube, its upper edge lowered by 3.7 over about 116 degrees with soft ends (two steps stand for the S)."],
    unknown=["upper end of the strobe opening: no real photo looks at the side toward the platter"],
)
P.part(
    "power_cap",
    "Power knob, cap",
    "knob",
    dict(
        dia=t3(27.9, "over the ribs, inside the sleeve", 0.5),
        h=s5(19.75, "face at 112.2, 0.7 below the upper edge of the sleeve"),
    ),
    dims=dict(face_dia=t3(24.92), ribs=t3(91, "from the pitch of 0.93 along the edge in both drawings", 2)),
    profile=dict(
        kind="solids",
        base="1.5 over the top face",
        solids=[dict(xy=ribs(13.95, 13.55, 91), h=19.45), dict(rz=[[0, 19.3], [13.5, 19.45], [13.2, 19.75], [0, 19.75]])],
        c="photo",
        src="B07+W04+DS+M3",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#0f0f10",
    finish="gloss black face, fine ribs, white printing",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads between OFF and ON"],
    motion=dict(kind="rotate", axis="z", range_deg=est(75, "arc between OFF and ON", 20)),
    refs=[("B07", "face and ribs"), ("DS", "ribs close up"), ("M3", "printing"), ("W04", "from the front")],
    build=["Ribbed disc with a bevel and a flat face."],
)
ARCW = lambda r0, r1, a0=6, a1=106, n=16: [
    [r2(r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))), r2(-r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + 1)
] + [
    [r2(r0 * math.sin(math.radians(a1 + (a0 - a1) * i / n))), r2(-r0 * math.cos(math.radians(a1 + (a0 - a1) * i / n)))]
    for i in range(n + 1)
]
P.part(
    "strobe_light",
    "Strobe light window in the power knob",
    "lamp",
    dict(
        w=ph(17.0, "HERO", "seen from above, from 5 to 107 degrees", 4),
        d=ph(21.0, "HERO", "seen from above", 4),
        h=est(14.8, "the lit field begins at the foot of the sleeve; its upper end is hidden by glare", 3),
    ),
    dims=dict(
        lip_r=ph(
            15.8,
            "B03+B04+TF",
            "bright lip at its foot, against the circle of the sleeve in three solved photos: 15.7, 16.1 and 16.4, in the maker picture 15.0",
            0.6,
        ),
        lip_h=ph(2.0, "B04", "against the foot of the sleeve", 1),
        r=ph(14.3, "B04+TF", "outline of the knob beside the platter, 1.4 inside the full circle", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="top face; the point is the middle of the knob",
        solids=[dict(xy=ARCW(14.0, 14.3), h=13.9, at=[0, 0, 0.9], colour="#f1f4ff", glow=0.7), dict(xy=ARCW(14.0, 15.8), h=2.0)],
        c="photo",
        src="HERO+B04+B01",
        tol=3,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#f1f4ff", where="side of the sleeve that looks at the platter; white in the maker picture"),
    material="clear plastic",
    colour="#dfe3ea",
    finish="white when lit",
    refs=[
        ("HERO", "lit field on the right side of the knob"),
        ("B04", "lip at the foot, from the front"),
        ("B01", "lip at the foot"),
        ("DS", "lip at the foot, close up"),
        ("M4", "text: power/strobe"),
    ],
    build=[
        "Curved window set back 1.4 in the sleeve toward the platter, with a lip at its foot that fills the circle of the sleeve."
    ],
    unknown=["its upper end and what lies behind it"],
)


def frame(id, name, w, d, holes, h, dims, refs, src="M3+B07"):
    P.part(
        id,
        name,
        "bezel",
        dict(w=w, d=d, h=h),
        dims=dict(opening_w=w, opening_d=d, **dims),
        profile=dict(
            kind="solids",
            base="1.6 below the top face",
            solids=[
                dict(xy=rrect(float(w), float(d), 0.4), holes=[rrect(a, b, 0.3, x, 0) for x, a, b in holes], h=1.7),
                dict(box=[float(w) - 0.4, float(d) - 0.4, 0.5]),
            ],
            c="drw",
            src=src,
            tol=0.4,
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour="#0b0b0c",
        finish="satin black",
        refs=refs,
        build=["Frame let into the top plate, almost flush."],
        unknown=["how deep it goes"],
    )


FH = est(1.7, "depth of the frame", 0.7)
frame(
    "start_frame",
    "Frame of the start key",
    t3(38.04),
    t3(38.04),
    [(0, 35.08, 35.11)],
    FH,
    dict(hole_w=t3(35.08), hole_d=t3(35.11)),
    [("M3", "frame and hole"), ("B07", "dark gap round the key"), ("W04", "at an angle")],
)
frame(
    "speed_frame",
    "Frame of the speed keys",
    t3(42.31),
    t3(11.01),
    [(-10.675, 18.1, 8.11), (10.655, 18.1, 8.11)],
    FH,
    dict(hole_w=t3(18.1), hole_d=t3(8.11), key_pitch=t3(21.33)),
    [("M3", "frame and holes"), ("B07", "both keys"), ("W04", "at an angle")],
)
frame(
    "small_frame",
    "Frame of RESET and RANGE",
    t3(21.0),
    t3(11.0),
    [(0, 18.1, 8.1)],
    FH,
    dict(
        hole_w=est(18.1, "like the speed keys; the drawing gives the key and the frame", 0.3),
        hole_d=est(8.1, "like the speed keys", 0.3),
    ),
    [("M3", "two frames"), ("B09", "both keys"), ("W11", "RESET at an angle")],
)


def key(id, name, w, d, tw, td, top, light, refs, **k):
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=top),
        dims=dict(top_w=tw, top_d=td),
        profile=dict(
            kind="solids",
            base="top face; the side goes on 1.0 below it",
            solids=[
                dict(
                    inset=[[0, -1.0], [0, r2(float(top) - 0.75)], [r2((float(w) - float(tw)) / 2), r2(float(top) - 0.15)]],
                    w=float(w),
                    d=float(d),
                    r=0.4,
                    **k.get("rim", {}),
                ),
                dict(box=[float(tw), float(td), 0.3], r=0.2, at=[0, 0, r2(float(top) - 0.3)], colour="#0c0c0d"),
            ],
            c="photo",
            src="B07+W04+B09",
            tol=0.3,
        ),
        look=dict(type="button", style="slim" if float(d) < 20 else "square"),
        material="milky plastic with a black metal face" if float(d) > 20 else "milky plastic with a black face",
        colour=k.get("colour", "#c3c6ca"),
        finish="black face, pale lit edge",
        light=light,
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual soft key", 0.4)),
        refs=refs,
        build=["Pale block with a bevel, on it a black face."] + k.get("build", []),
        unknown=["what lies under it"],
    )


key(
    "start_key",
    "START/STOP key",
    t3(33.66),
    t3(33.66),
    t3(30.63),
    t3(30.63),
    ph(2.28, "B07+W04+B03", "face at 93.25", 0.3),
    dict(colour="#ffffff", where="pale edge all round the black face"),
    [("M3", "steps of the key"), ("B07", "from above"), ("W04", "at an angle"), ("DS", "close up"), ("TL", "on a used unit")],
    rim=dict(glow=0.5),
    build=["The black face is spun metal: light runs over it in four rays."],
)
key(
    "speed_key",
    "Speed key",
    t3(17.29),
    t3(7.31),
    t3(15.52),
    t3(5.50),
    est(2.0, "as high as RESET, both look the same", 0.4),
    dict(colour="#ffffff", where="pale edge all round; the chosen speed is bright"),
    [("M3", "steps of the key"), ("B07", "from above"), ("W04", "one of them lit")],
    rim=dict(glow=0.3),
)
key(
    "small_key",
    "RESET and RANGE key",
    t3(17.32),
    t3(7.30),
    t3(15.49),
    t3(5.50),
    ph(1.9, "B09+B03", "RESET at 93.0, RANGE at 92.6", 0.4),
    dict(colour="#ffffff", where="pale edge all round"),
    [("M3", "steps of the key"), ("B09", "both keys"), ("W11", "RESET, dark when it is off"), ("S503", "RESET from the front")],
    colour="#77797c",
)
P.part(
    "adapter_seat",
    "Seat of the 45 adapter",
    "ring",
    dict(dia=t3(41.47), h=est(2.2, "the adapter stands a little out of it", 0.8)),
    dims=dict(opening_dia=t3(41.47), inner_dia=t3(40.0, tol=0.4)),
    profile=dict(
        kind="solids",
        base="2.0 below the top face",
        solids=[dict(rz=[[20.0, 0], [20.73, 0], [20.73, 2.1], [20.5, 2.2], [20.0, 2.0], [20.0, 0]]), dict(cyl=[41.0, 0.5])],
        c="drw",
        src="M3",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[("M3", "circles"), ("B03", "dark ring round the adapter")],
    build=["Shallow cup in the top plate."],
    unknown=["depth"],
)
P.part(
    "ep_adapter",
    "45 adapter",
    "other",
    dict(dia=t3(38.62), h=ph(3.0, "B03+TL", "1.5 stands over the top face", 0.8)),
    dims=dict(top_dia=t3(36.84), hole_dia=t3(7.23), hole_edge_dia=t3(8.94)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.62, 0], [19.0, 0], [19.31, 0.4], [19.31, 2.2], [18.42, 3.0], [4.47, 3.0], [3.62, 2.2], [3.62, 0]])],
        c="drw",
        src="M3+B03",
        tol=0.5,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c9cacc",
    finish="turned, bright",
    refs=[("M3", "circles"), ("B03", "on the deck"), ("B16", "in the box"), ("TX", "in the box")],
    build=["Turned disc with a bevel and a hole; it lies loose in its seat."],
    unknown=["its full thickness: only the upper part is seen"],
)

# ---- target light --------------------------------------------------------------------------------------------------------
P.part(
    "light_socket",
    "Socket of the target light",
    "ring",
    dict(dia=t3(13.2), h=est(2.2, "depth of the ring in the plate", 0.8)),
    dims=dict(opening_dia=t3(13.2), hole_dia=ph(8.3, "S421", "RCA-like socket in a bright ring", 0.8)),
    profile=dict(
        kind="solids",
        base="1.8 below the top face",
        solids=[
            dict(rz=[[5.6, 0], [6.6, 0], [6.6, 1.9], [6.2, 2.2], [5.6, 2.0], [5.6, 0]]),
            dict(rz=[[4.15, 0], [5.6, 0], [5.6, 1.7], [4.15, 1.7], [4.15, 0]], colour="#c6c6c8", metal=True),
            dict(cyl=[9.0, 0.4], colour="#101011"),
        ],
        c="photo",
        src="S421+M3",
        tol=0.6,
    ),
    look=dict(type="ring"),
    material="metal ring in black plastic",
    colour="#121213",
    finish="satin",
    refs=[("S421", "empty socket"), ("M3", "circles"), ("PLIGHT", "plug that goes in")],
    build=["Black ring with a bright one inside."],
)
P.part(
    "target_light",
    "Target light",
    "lamp",
    dict(dia=t3(12.0), h=ph(36.1, "B04+B08+B03", "from 91.6 to 127.7", 0.5)),
    dims=dict(
        joint_z=ph(121.9, "B08+W07", "fine line round it", 0.6),
        lens_dia=ph(4.7, "B08+W07", "ball in the side toward the platter", 0.4),
        lens_z=ph(121.2, "B08+W07", None, 0.5),
        flat_z0=ph(99.7, "B08", "flat recess under the lens", 0.6),
        flat_z1=ph(125.0, "B08", tol=0.6),
        flat_w=ph(5.6, "B08", tol=0.5),
        collar_dia=ph(12.6, "W07+B08", tol=0.4),
        plug_pin_dia=ph(3.2, "PLIGHT", "against the body", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top of the socket ring",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.3, 0],
                    [6.3, 0.9],
                    [6.0, 1.2],
                    [6.0, 30.1],
                    [5.85, 30.2],
                    [5.85, 30.5],
                    [6.0, 30.6],
                    [6.0, 35.5],
                    [5.5, 36.1],
                    [0, 36.1],
                ]
            ),
            dict(xy=[[-2.8, -7], [2.8, -7], [2.8, -4.6], [-2.8, -4.6]], h=25.0, at=[0, 0, 8.3], cut=True),
            dict(ball=4.7, at=[0, -5.0, 27.25], colour="#e9f0f4", glow=0.6),
            dict(cyl=[2.2, 0.5], at=[0, -5.8, 4.2], axis=[0, -1, 0], colour="#b9a26a", metal=True),
            dict(rz=[[0, -9], [1.2, -9], [1.6, -8.3], [1.6, 0], [0, 0]], colour="#c8c8ca", metal=True),
        ],
        c="photo",
        src="B08+W07+B04+PLIGHT",
        tol=0.5,
    ),
    look=dict(type="target_light"),
    material="chrome-plated metal",
    colour="#cbccce",
    finish="mirror chrome; the spare part is black chrome",
    detail=[
        "A round post with a flat recess and a ball lens on the side toward the platter.",
        "It is plugged in like an RCA plug and can be turned and pulled out.",
    ],
    light=dict(colour="#ffffff", where="ball lens"),
    motion=dict(kind="plug", axis="z", note="comes off; it turns in its socket"),
    refs=[
        ("B08", "from the platter side"),
        ("W07", "lit, from the side"),
        ("PLIGHT", "spare part with its plug"),
        ("B04", "from the front"),
        ("M3", "from above"),
    ],
    build=["Turned post, flat cut, ball lens, small screw near its foot."],
)

# ---- tempo ---------------------------------------------------------------------------------------------------------------
P.part(
    "tempo_plate",
    "Sunk plate of the tempo slider",
    "bezel",
    dict(w=t3(24.74), d=t3(128.72), h=est(2.6, "depth of the frame", 0.8)),
    dims=dict(
        opening_w=t3(24.74),
        opening_d=t3(128.72),
        rim_inner_w=t3(22.13),
        rim_inner_d=t3(126.1),
        plate_w=t3(20.54),
        plate_d=t3(124.55),
        slot_w=t3(2.79),
        slot_y0=t3(186.29),
        slot_y1=t3(296.5, tol=0.5),
        sunk=ph(1.0, "W11+B09", "the lined plate lies lower than its rim", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2.4 below the top face",
        solids=[
            dict(xy=rrect(24.74, 128.72, 2.2), holes=[rrect(22.13, 126.1, 1.6)], h=2.6),
            dict(
                xy=rrect(22.3, 126.3, 1.6),
                holes=[slot([0, r2(186.29 + 1.4 - 241.55)], [0, r2(296.5 - 1.4 - 241.55)], 2.79)],
                h=1.4,
            ),
            dict(
                xy=rrect(20.54, 124.55, 1.0),
                holes=[slot([0, r2(186.29 + 1.4 - 241.55)], [0, r2(296.5 - 1.4 - 241.55)], 2.79)],
                h=1.5,
            ),
        ],
        c="drw",
        src="M3+W11",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="satin black, light grey lines",
    refs=[("M3", "rim, plate, slot, lines"), ("W11", "close up at an angle"), ("B09", "from above"), ("S503", "from the front")],
    build=["Frame with a sunk plate and a slot, 21 printed lines."],
    unknown=["true depth"],
)
NAR = [
    [-10, 0],
    [-10, 1.2],
    [-8.4, 1.45],
    [-6.7, 2.2],
    [-5.2, 3.4],
    [-4.2, 4.7],
    [-3.7, 5.8],
    [-3.6, 6.6],
    [-3.6, 11.4],
    [-3.1, 12.2],
    [3.1, 12.2],
    [3.6, 11.4],
    [3.6, 6.6],
    [3.7, 5.8],
    [4.2, 4.7],
    [5.2, 3.4],
    [6.7, 2.2],
    [8.4, 1.45],
    [10, 1.2],
    [10, 0],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t3(18.03),
            d=t3(20.0),
            h=s5(13.2, "ridge at 104.2"),
            color="#c4c5c8",
            finish="satin metal",
            line=True,
            line_color="#141415",
        )
    ),
    dims=dict(
        foot_z=s5(92.0),
        ridge_d=s5(7.2),
        line_w=ph(1.0, "PCAP+B09", "black line across the ridge", 0.3),
        slider_blade_w=ph(1.6, "S503+PSLIDER", "thin black blade in the slot", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="92.0 above the desk",
        solids=[
            dict(side=NAR, w=18.03, round=0.25),
            dict(box=[18.1, 1.0, 1.0], at=[0, 0, 11.25], colour="#141415"),
            dict(box=[2.2, 7.0, 3.6], at=[0, 0, -3.5], colour="#101011"),
        ],
        c="drw",
        src="M5+M3",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="metallised plastic",
    colour="#c4c5c8",
    finish="silver, fine; black line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=t3(100.0, "printed lines from 191.38 to 291.40")),
    refs=[
        ("M5", "outline from the side"),
        ("M3", "from above"),
        ("PCAP", "spare part"),
        ("W11", "at an angle"),
        ("B09", "from above"),
        ("TR", "on a used unit"),
    ],
    build=["Pull the saddle outline to 18 wide, black line across the ridge.", "It stands at zero in the middle."],
)
P.part(
    "range_led",
    "Range lamp",
    "led",
    dict(dia=t3(3.11), h=est(0.5, "almost flush", 0.3)),
    dims=dict(opening_dia=t3(3.11)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, -1.0], [1.5, -1.0], [1.5, 0.1], [1.0, 0.4], [0, 0.5]])],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="led"),
    material="clear plastic",
    colour="#8f9194",
    finish="grey when off",
    light=dict(colour="#ffffff", where="whole lens"),
    refs=[("M3", "three circles"), ("B09", "three lamps"), ("S503", "under the words +-8 and +-16")],
    build=["Small round lens."],
    unknown=["colour of the light: no photo shows it well"],
)
P.part(
    "zero_led",
    "Zero lamp",
    "led",
    dict(dia=ph(2.6, "TOP+W11+B09", "dark dot beside the 0", 0.4), h=est(0.4, "almost flush", 0.3)),
    dims=dict(opening_dia=ph(2.6, "TOP+W11+B09", tol=0.4)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(rz=[[0, -1.0], [1.25, -1.0], [1.25, 0.1], [0.8, 0.35], [0, 0.4]])],
        c="photo",
        src="W11+B09",
        tol=0.4,
    ),
    look=dict(type="led"),
    material="clear plastic",
    colour="#55585a",
    finish="dark when off",
    light=dict(colour="green (est)", where="whole lens; lit when the tempo is at zero"),
    refs=[("W11", "close up"), ("B09", "from above"), ("TOP", "from above")],
    build=["Small round lens."],
    unknown=["colour of the light"],
)

# ---- left panel ----------------------------------------------------------------------------------------------------------
PNL = dict(
    kind="solids",
    solids=[dict(xy=[[-58.55, -14.0], [58.55, -14.0], [58.55, 11.4], [55.7, 14.1], [-55.7, 14.1], [-58.55, 11.4]], h=1.8)],
    c="drw",
    src="M5+B05+S177",
    tol=0.5,
)
P.part(
    "side_panel",
    "Panel in the side of the lower case",
    "panel",
    dict(w=s5(117.1), hgt=ph(28.1, "B05+S177+TS", "from 18.3 to 46.4", 0.5), protrude=est(0.2, "nearly flush", 0.3)),
    dims=dict(thick=est(1.8, "usual sheet", 0.6)),
    profile=PNL,
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#17181a",
    finish="matt black, white printing",
    refs=[("B05", "left panel"), ("S177", "left panel"), ("S453", "right panel"), ("M5", "both, straight on")],
    build=["Flat plate with two broken lower corners; the same outline on both sides."],
    unknown=["its true thickness"],
)
P.part(
    "panel_screw",
    "Screw of the side panels",
    "screw",
    dict(dia=ph(5.2, "B05+S177+S453", "against the switches", 0.4), h=est(1.8, "usual pan head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.6, 0], [2.6, 1.0], [1.9, 1.8], [0, 1.8]]),
            dict(box=[3.0, 0.7, 1.3], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.3], at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="B05+S453",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#202022",
    finish="black",
    refs=[("B05", "two on the left"), ("S453", "four on the right"), ("B06", "close up"), ("M5", "places")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)


def slider(id, name, off, steps):
    P.part(
        id,
        name,
        "switch",
        dict(
            w=ph(10.4, "B05", "dark slot, against the printed words", 0.6),
            hgt=ph(6.3, "B05", "dark slot", 0.5),
            protrude=ph(2.5, "B05+S177", "metal face of the knob over the panel", 1.2),
        ),
        dims=dict(knob_dia=s5(5.4), travel=s5(4.0, "printed dots"), steps=steps),
        profile=dict(
            kind="solids",
            base="face of the panel",
            solids=[
                dict(xy=slot([-2.05, 0], [2.05, 0], 6.3), h=0.05, colour="#050505"),
                dict(cyl=[5.2, 2.0], at=[off, 0, 0], colour="#101011"),
                dict(cyl=[5.4, 0.5], at=[off, 0, 2.0], bevel=0.15, colour="#d2d3d5", metal=True),
            ],
            c="photo",
            src="B05+S177+M5",
            tol=0.5,
        ),
        look=dict(type="switch", style="slide"),
        material="plastic with a metal face",
        colour="#101011",
        finish="black, bright spun face",
        motion=dict(kind="slide", axis="y", travel_mm=s5(4.0)),
        refs=[
            ("B05", "both slide switches"),
            ("S177", "the same on a used unit"),
            ("M5", "place and knob"),
            ("TL", "from the front left"),
        ],
        build=["Round-ended dark slot, in it a short round knob with a metal face."],
    )


slider("torque_switch", "TORQUE switch", -2.0, 2)
slider("bright_switch", "BRIGHTNESS switch", 0.0, 3)
P.part(
    "color_knob",
    "COLOR knob",
    "knob",
    dict(dia=s5(11.15), protrude=ph(9.0, "B05+S177", "shift of its face against the hole", 1.5)),
    dims=dict(
        hole_dia=s5(12.98),
        top_dia=s5(8.55),
        pointer_w=ph(0.8, "S177+B05", "white line", 0.2),
        ribs=est(18, "ribs seen on one half, doubled", 4),
    ),
    profile=dict(
        kind="solids",
        base="face of the panel",
        solids=[
            dict(cyl=[12.98, 0.05], colour="#050505"),
            dict(xy=ribs(5.57, 5.2, 18), h=5.0),
            dict(rz=[[0, 5.0], [5.2, 5.0], [4.28, 8.6], [3.9, 9.0], [0, 9.0]]),
            dict(box=[0.8, 4.0, 0.15], at=[0, -2.6, 8.95], colour="#ececec"),
        ],
        c="photo",
        src="B05+S177+M5",
        tol=0.6,
    ),
    look=dict(type="knob", style="ribbed"),
    material="plastic",
    colour="#141416",
    finish="matt black, white pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "ring of 11 dots", 20)),
    refs=[("B05", "with its dots"), ("S177", "with its dots"), ("M5", "circles")],
    build=["Ribbed skirt with a narrower smooth top, white pointer."],
)

# ---- right panel ---------------------------------------------------------------------------------------------------------
for side, c, word in (("r", "#d0202c", "red"), ("l", "#f1f1ee", "white")):
    P.part(
        f"rca_{side}",
        f'RCA output, {"right" if side == "r" else "left"}',
        "socket",
        dict(dia=s5(8.99, "flange"), protrude=ph(5.5, "B06+TS", "length of the barrel", 0.8)),
        dims=dict(barrel_dia=s5(8.11), insulator_dia=s5(6.21), hole_dia=s5(4.0)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[3.1, 0], [4.5, 0], [4.5, 0.8], [4.05, 1.0], [4.05, 5.2], [3.8, 5.5], [3.2, 5.5], [3.1, 5.3], [3.1, 0]],
                    colour="#cda64b",
                    metal=True,
                ),
                dict(rz=[[2.0, 0], [3.1, 0], [3.1, 4.9], [2.0, 4.9], [2.0, 0]], colour=c),
                dict(cyl=[4.0, 0.8], colour="#17140c"),
            ],
            c="drw",
            src="M5+B06",
            tol=0.4,
        ),
        look=dict(type="socket", style="rca_red" if side == "r" else "rca_white"),
        material="gilt brass, coloured insulator",
        colour="#cda64b",
        finish=f"gold barrel, {word} insulator",
        standard="rca-socket",
        refs=[("B06", "both close up"), ("S453", "straight on"), ("TS", "on a used unit"), ("M5", "circles")],
        build=["Use the shared RCA socket with a gold barrel."],
    )
P.part(
    "gnd",
    "Ground screw",
    "terminal",
    dict(dia=s5(8.0), protrude=s5(8.6)),
    dims=dict(face_dia=s5(6.98), ribs=est(36, "fine knurl", 8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.0, 3.0]),
            dict(xy=ribs(4.0, 3.75, 36), h=5.8, at=[0, 0, 2.2]),
            dict(rz=[[0, 7.9], [3.9, 7.9], [3.49, 8.6], [0, 8.6]]),
        ],
        c="drw",
        src="M5+B06",
        tol=0.4,
    ),
    look=dict(type="terminal"),
    material="nickel-plated metal",
    colour="#b9b9b6",
    finish="bright knurl; darker on a used unit",
    motion=dict(kind="screw", axis="x"),
    refs=[("B06", "close up"), ("S453", "straight on"), ("M5", "circles and length"), ("TS", "on a used unit")],
    build=["Knurled round nut on a thin neck."],
)
CUTR = [[-11.8, 2.6], [-11.8, 8.2], [11.8, 8.2], [11.8, 2.6], [6.4, -8.2], [-6.4, -8.2]]
CAV = [[-11.8, 8.2], [11.8, 8.2], [11.8, -4.2], [7.8, -8.2], [-7.8, -8.2], [-11.8, -4.2]]
P.part(
    "ac_inlet",
    "Power inlet IEC C14",
    "socket",
    dict(w=s5(30.57), hgt=s5(23.67), protrude=s5(3.4)),
    dims=dict(
        corner_r=s5(1.6),
        cavity_w=s5(23.61),
        cavity_h=s5(16.45),
        cavity_corner_cut=ph(4.0, "B06+S453", "the two upper corners are cut off", 0.6),
        pin_pitch=s5(13.2),
        earth_pin_shift=ph(3.0, "S453+B06", "the middle pin lies toward the cut corners", 0.8),
        pin_w=est(2.0, "standard inlet", 0.2),
        pin_h=est(4.0, "standard inlet", 0.3),
        depth=est(17.0, "standard inlet", 2),
    ),
    profile=dict(
        kind="solids",
        base="face of the panel; what lies behind it is left out",
        solids=[dict(xy=rrect(30.57, 23.67, 1.6), holes=[CAV], h=3.4), dict(xy=CAV, h=0.2, colour="#060606")]
        + [
            dict(box=[2.0, 4.0, 2.6], at=[x, y, 0.1], colour="#d5d5d3", metal=True)
            for x, y in ((-6.6, 1.0), (6.6, 1.0), (0, -2.5))
        ],
        c="drw",
        src="M5+B06",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#111112",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("B06", "close up"), ("S453", "straight on"), ("TS", "on a used unit"), ("M5", "frame and cavity")],
    build=[
        "Use the shared IEC C14 inlet in a frame that stands 3.4 out of the panel; the two upper corners of the cavity are cut off."
    ],
)
P.part(
    "ledge_label",
    "Label on the ledge",
    "label",
    dict(
        w=ph(100.0, "S177+S453", "seen at a flat angle", 12),
        d=ph(14.0, "S177+S453", "seen at a flat angle", 4),
        h=est(0.1, "sticker or print", 0.05),
    ),
    profile=dict(kind="solids", solids=[dict(box=[100.0, 14.0, 0.1])], c="photo", src="S177+S453", tol=8),
    look=dict(type="label"),
    material="print",
    colour="#1f1f20",
    finish="black with small white text; on the left also a white strip with a bar code",
    refs=[("S453", "rating text on the right ledge"), ("S177", "grey label and bar code on the left ledge")],
    build=["Leave the text blank: it is hidden from normal view."],
    unknown=["exact outline and text"],
)

# ---- tonearm: base -------------------------------------------------------------------------------------------------------
A = lambda v, how=None, tol=0.4, src="W12+B12+B13+M3+M5": photo(v, src, how, tol)
ON = lambda v, how="height over the desk from the side view", tol=0.4: s5(v, how, tol)
P.part(
    "scale_plate",
    "Arm height scale plate",
    "panel",
    dict(dia=t3(117.0), h=ph(2.6, "W12+B12", "about 1 over the top face", 0.6)),
    dims=dict(opening_dia=t3(117.0), top_dia=t3(114.0), cut_radius=t3(167.2, "cut off along the platter")),
    profile=dict(
        kind="solids",
        base="1.6 below the top face",
        solids=[
            dict(rz=[[0, 0], [58.5, 0], [58.5, 1.7], [57.0, 2.6], [0, 2.6]]),
            dict(cyl=[334.4, 12], at=[r2(cx - px), r2(cy - py), -3], cut=True),
        ],
        c="drw",
        src="M3+W12",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="metal or plastic",
    colour="#18181a",
    finish="satin black, grey printing",
    refs=[
        ("M3", "edge and cut"),
        ("W12", "scale"),
        ("B12", "from above"),
        ("TOP", "whole scale"),
        ("W13", "edge beside the lit ring"),
    ],
    build=["Turned plate, cut off along an arc round the spindle."],
)
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=t3(89.2), h=ON(7.5, "from 92.0 to 99.5")),
    dims=dict(
        ribs=est(140, "fine upright ribs: about 35 counted on a quarter", 12),
        rib_depth=est(0.9, "seen in the close-up", 0.3),
        top_dia=t3(84.8),
        inner_dia=t3(80.4),
    ),
    profile=dict(
        kind="solids",
        base="92.0 above the desk",
        solids=[
            dict(xy=ribs(44.6, 43.7, 140, 0.55), holes=[ring(41.0, 90)], h=6.6),
            dict(rz=[[40.4, 0], [43.75, 0], [43.75, 6.6], [42.4, 7.5], [40.4, 7.5], [40.4, 0]]),
        ],
        c="drw",
        src="M5+M3+W13",
        tol=0.4,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="aluminium",
    colour="#c3c4c6",
    finish="silver, upright ribs",
    motion=dict(kind="rotate", axis="z", lifts_mm=pub(6, "M4", "scale 0 to 6 mm")),
    refs=[("M5", "outline and ribs"), ("W13", "ribs close up"), ("W12", "from above"), ("M3", "circles")],
    build=["Silver ring with fine upright ribs and a bevel."],
    unknown=["thread inside"],
)
HX, HY = 397.4, 81.0
P.part(
    "arm_base",
    "Tonearm base disc",
    "panel",
    dict(dia=t3(80.4), h=ON(6.4, "from 99.6 to 106.0")),
    dims=dict(slot_w=t3(3.0, "slot of the lifter lever"), slot_d=t3(11.5), lock_ring_dia=t3(11.9)),
    profile=dict(
        kind="solids",
        base="99.6 above the desk",
        solids=[
            dict(rz=[[0, 0], [40.2, 0], [40.2, 5.4], [39.4, 6.4], [0, 6.4]]),
            dict(box=[3.0, 11.5, 9], at=[r2(396.5 - px), r2(123.75 - py), 2.0], cut=True),
            dict(rz=[[5.2, 5.6], [5.95, 5.6], [5.95, 8.0], [5.2, 8.0], [5.2, 5.6]], at=[r2(HX - px), r2(HY - py), 0], cut=True),
        ]
        + [
            dict(
                xy=[[r2(399.5 - px), r2(y - py)], [r2(402.0 - px), r2(y + 1.5 - py)], [r2(399.5 - px), r2(y + 3.0 - py)]],
                h=0.25,
                at=[0, 0, 6.35],
            )
            for y in (118.0, 124.0)
        ]
        + [dict(box=[2.4, 0.5, 0.25], at=[r2(400.7 - px), r2(127.9 - py), 6.35])],
        c="drw",
        src="M3+M5+PBASE",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="metal (the maker names an all-metal base)",
    colour="#19191b",
    finish="satin black",
    detail=["Two small raised marks beside the lever slot stand for arm up and arm down."],
    refs=[("PBASE", "spare part from above"), ("B12", "from above"), ("M3", "circles and slot"), ("W12", "at an angle")],
    build=["Disc with a bevel, a slot and a ring groove for the lock lever."],
)
DECK = (
    arcp(px, py, 17.7, 109.0, 196.0, 12)
    + [[342.3, 90.0], [349.5, 74.6], [367.2, 82.9]]
    + arcp(px, py, 17.7, 236.0, 310.0, 9)
    + [[394.0, 87.0], [417.0, 100.3]]
    + arcp(412.38, 109.83, 9.1, -55, 95, 10)
    + [[393.0, 114.6]]
)
KEYHOLE = [
    [r2(px + a * 0.9063 - b * 0.4226), r2(py + a * 0.4226 + b * 0.9063)]
    for a, b in arcp(0, 0, 16.0, -161, 161, 26) + [[-35.8, 5.2], [-35.8, -5.2]]
]
P.part(
    "arm_deck",
    "Raised deck with the bearing seat",
    "panel",
    dict(
        w=t3(79.2, "from the bracket box to the ANTI-SKATING housing", 0.5), d=t3(44.3, tol=0.6), h=ON(8.9, "from 106.0 to 114.9")
    ),
    dims=dict(
        seat_dia=t3(35.4),
        seat_inner_dia=t3(32.0),
        box_outer_w=t3(17.0),
        box_inner_w=ph(10.4, "PBASE", "inside of the box for the bracket foot", 0.6),
        housing_dia=t3(18.2),
        housing_z1=ON(114.0),
    ),
    profile=dict(
        kind="solids",
        base="106.0 above the desk; the point is the pivot",
        solids=[
            dict(xy=rel(DECK), holes=[rel(KEYHOLE)], h=8.6, round=0.3),
            dict(
                rz=[[16.0, 8.0], [17.7, 8.0], [17.7, 8.6], [16.9, 8.9], [16.0, 8.9], [16.0, 8.0]],
                within=dict(xy=[[-14, -30], [30, -30], [30, 30], [-14, 30]], h=40, at=[0, 0, -10]),
            ),
            dict(cyl=[18.2, 8.0], at=[r2(412.38 - px), r2(109.83 - py), 0]),
        ],
        c="drw",
        src="M3+M5+PBASE",
        tol=0.5,
    ),
    look=dict(type="tonearm"),
    material="metal",
    colour="#19191b",
    finish="satin black",
    detail=[
        "Round seat for the bearing, on its left a box for the foot of the bracket, on its right a web to the round housing under the ANTI-SKATING dial."
    ],
    refs=[
        ("PBASE", "without the arm, straight from above"),
        ("W13", "box and seat"),
        ("W12", "web and housing"),
        ("M3", "lines from above"),
        ("B12", "from above"),
    ],
    build=["One outline with a keyhole opening, pulled up; round housing at its right end."],
    unknown=["floor of the keyhole"],
)
P.part(
    "bearing_dome",
    "Dome of the bearing",
    "other",
    dict(dia=t3(30.6), h=ON(8.5, "from 109.0 to 117.5", 0.6)),
    dims=dict(top_dia=t3(28.1, tol=0.5)),
    profile=dict(
        kind="solids",
        base="109.0 above the desk",
        solids=[dict(rz=[[0, 0], [15.3, 0], [15.3, 5.5], [14.6, 6.6], [12.0, 7.7], [8.0, 8.5], [0, 8.5]])],
        c="drw",
        src="M3+M5+W13",
        tol=0.6,
    ),
    look=dict(type="tonearm"),
    material="metal, painted",
    colour="#c5c6c8",
    finish="silver, fine grain",
    refs=[
        ("W13", "silver dome under the gimbal"),
        ("PARM", "the same on the spare arm"),
        ("B13", "from the front"),
        ("M3", "circles"),
    ],
    build=["Low dome, revolved."],
)
P.part(
    "height_lock",
    "Lock lever of the arm height",
    "lever",
    dict(w=t3(17.6, "from the round end to the tip"), d=t3(8.0), h=ph(3.6, "W12+B12+PBASE", "over the base disc", 0.8)),
    dims=dict(tip_w=t3(4.3), length_from_hub=t3(13.6)),
    profile=dict(
        kind="solids",
        base="base disc; the point is the middle of its round end",
        solids=[dict(xy=arcp(0, 0, 4.0, 100, 260, 10) + [[13.6, -1.9], [13.6, 2.3]], h=3.6, round=0.5)],
        c="drw",
        src="M3+PBASE",
        tol=0.4,
    ),
    look=dict(type="tonearm_lock", style="pointer lever"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=est(180, "it points right in the drawing and left on the spare part", 30)),
    refs=[("M3", "from above"), ("PBASE", "close up, turned to the other side"), ("B12", "from above"), ("W12", "at an angle")],
    build=["Pointer with a round end and leaning sides.", "Clockwise locks the height ring."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=t3(18.8), h=ON(4.7, "from 114.0 to 118.7")),
    dims=dict(face_dia=t3(15.74), groove_dia=t3(16.92), ribs=est(72, "fine upright ribs; not counted all round", 12)),
    profile=dict(
        kind="solids",
        base="114.0 above the desk",
        solids=[
            dict(xy=ribs(9.4, 9.1, 72), h=3.9),
            dict(rz=[[8.46, 3.8], [9.2, 3.8], [9.0, 4.7], [8.46, 4.7], [8.46, 3.8]]),
            dict(cyl=[17.0, 0.5], at=[0, 0, 3.8]),
            dict(cyl=[15.74, 0.9], at=[0, 0, 3.8]),
        ],
        c="drw",
        src="M3+M5",
        tol=0.3,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#121213",
    finish="satin black, white printing",
    motion=dict(kind="rotate", axis="z", range_deg=ph(190, "PBASE", "from 0 to 7", 8)),
    printed=["0 to 7", "ANTI-SKATING", "four marks for each figure"],
    refs=[("PBASE", "printing"), ("W12", "printing and ribs"), ("B12", "printing"), ("M3", "circles"), ("M5", "outline")],
    build=["Ribbed knob with a flat face inside a fine groove."],
)

# ---- tonearm: bracket, gimbal, arm ---------------------------------------------------------------------------------------
BRK = [
    [-33.3, 0],
    [-31.2, 27.5],
    [-30.2, 30],
    [-28, 32],
    [-25.5, 32.5],
    [5, 32.5],
    [5, 27.5],
    [-19.5, 27.5],
    [-22.5, 26.6],
    [-24.6, 24.4],
    [-25.3, 21.5],
    [-25.3, 6],
    [-24.3, 3],
    [-21.7, 1.2],
    [-19, 0.8],
    [-17.7, 0.8],
    [-17.7, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=A(38.3, "from its round end to the foot", 0.5), d=t3(10.0), h=ON(32.5, "from 115.0 to 147.5")),
    dims=dict(
        bar_z0=ON(142.5),
        bar_z1=ON(147.5),
        round_end_r=t3(5.0, "over the pivot"),
        turn_deg=t3(25.0, "it runs from the pivot to the rear left", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="115.0 above the desk; the point is the pivot, x runs away from the foot",
        solids=[
            dict(
                pts=BRK,
                d=10.0,
                within=dict(xy=arcp(0, 0, 5.0, -90, 90, 16) + [[-40, 5.0], [-40, -5.0]], h=60, at=[0, 0, -5]),
                round=0.6,
            ),
            dict(box=[15.6, 10.0, 6.0], at=[-25.5, 0, -5.9]),
        ],
        c="photo",
        src="W12+W13+B12+B13+M3",
        tol=0.5,
    ),
    look=dict(type="tonearm"),
    material="die-cast metal, painted",
    colour="#c5c6c8",
    finish="silver, fine grain, soft edges",
    detail=[
        "A flat bar over the gimbal with a round end; on the left it bends down into a leaning post with a wide foot that stands in the box of the deck."
    ],
    refs=[
        ("W13", "from the front"),
        ("W12", "from above"),
        ("B13", "its bar from the front"),
        ("PARM", "spare arm"),
        ("M3", "from above"),
    ],
    build=["Bent outline pulled to 10 wide, round end over the pivot, soft edges."],
    unknown=["how the foot is fixed"],
)
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=t3(36.4), d=t3(10.0), h=ON(25.9, "from 115.6 to 141.5")),
    dims=dict(
        opening_w=ph(28.4, "B13+W13", tol=0.8),
        opening_h=ph(17.9, "B13+W13", "from 119.6 to 137.5", 0.8),
        bearing_dia=ph(8.0, "B13+W13", "two chrome cylinders inside", 0.8),
        bearing_z=ON(128.56),
    ),
    profile=dict(
        kind="solids",
        base="115.6 above the desk; x runs along its long side",
        solids=[
            dict(pts=rrect(36.4, 25.9, 4.8, 0, 12.95), d=10.0, round=0.6),
            dict(pts=rrect(28.4, 17.9, 3.0, 0, 12.95), d=30, cut=True),
            dict(cyl=[8.0, 7.4], at=[7.0, 0, 12.96], axis=[1, 0, 0], colour="#d5d6d8", metal=True),
            dict(cyl=[8.0, 7.4], at=[-7.0, 0, 12.96], axis=[-1, 0, 0], colour="#d5d6d8", metal=True),
            dict(cyl=[7.0, 1.0], at=[0, 0, 25.9]),
        ],
        c="photo",
        src="W12+W13+B13+M3",
        tol=0.6,
    ),
    look=dict(type="tonearm"),
    material="die-cast metal, painted",
    colour="#c5c6c8",
    finish="silver, fine grain, soft edges",
    detail=[
        "A closed upright frame with rounded corners. It turns under the round end of the bracket; the arm runs through it between two chrome bearings."
    ],
    refs=[
        ("B13", "from the front: frame, bearing, arm"),
        ("W12", "from above"),
        ("W13", "from the front"),
        ("PARM", "spare arm"),
        ("M3", "from above"),
    ],
    build=["Rounded frame pulled to 10 deep, two bearing cylinders inside."],
    unknown=["bearings inside"],
)
P.part(
    "ring_nut",
    "Ring nut with pivot screw",
    "screw",
    dict(dia=t3(6.24), h=ON(1.0, "the top one ends at 148.5", 0.3)),
    dims=dict(inner_dia=t3(5.34), screw_dia=t3(2.9)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[2.0, -0.5], [3.12, -0.5], [3.12, 0.7], [2.67, 1.0], [2.0, 1.0], [2.0, -0.5]]),
            dict(box=[0.9, 8, 1], at=[0, 0, 0.4], cut=True),
            dict(rz=[[0, -0.5], [1.45, -0.5], [1.45, 0.8], [0, 0.8]]),
            dict(box=[0.45, 3.2, 1], at=[0, 0, 0.4], turn=35, cut=True),
        ],
        c="drw",
        src="M3+W12+B13",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="nickel-plated steel",
    colour="#cdbfb0",
    finish="bright, a little warm",
    refs=[("B13", "top one close up"), ("W12", "top and side one"), ("W13", "top one"), ("M3", "circles")],
    build=["Flat ring with two notches, in it a slotted screw."],
    unknown=["length inside"],
)
ZA = ON(128.56, "axis of the arm")
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=t3(14.0), h=t3(51.7, "from 74.83 to 126.52 along the depth")),
    dims=dict(
        front_dia=t3(11.4),
        cone_from_y=t3(116.04),
        neck_dia=t3(12.0, "dark groove at its rear end"),
        keel=ph(7.0, "PARM+B13", "the lower half behind and under the pivot is a box with a flat underside", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="rear end; the height runs along the arm to the front, y points down",
        solids=[
            dict(rz=[[0, 0], [6.0, 0], [6.0, 1.7], [6.8, 1.75], [7.0, 2.0], [7.0, 41.2], [5.7, 51.2], [5.5, 51.7], [0, 51.7]]),
            dict(box=[13.6, 7.0, 37.5], at=[0, 3.5, 2.5], bevel=0.4),
        ],
        c="drw",
        src="M3+M5+PARM",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="chrome-plated metal",
    colour="#cfd0d2",
    finish="mirror chrome",
    refs=[
        ("M3", "from above"),
        ("B13", "cone from the front"),
        ("PARM", "spare arm from the side"),
        ("W12", "from above"),
        ("TOP", "from above"),
    ],
    build=["Revolve the body and add the box under it."],
)


def tube():
    p, out = [px - 0.04, 126.0], []
    h = 0.0
    out.append(tuple(p))

    def go(length, turn=0.0):
        nonlocal h
        n = max(1, int(round(abs(turn) / 2.5)))
        for _ in range(n):
            h += turn / n / 2
            p[0] += length / n * math.sin(math.radians(h))
            p[1] += length / n * math.cos(math.radians(h))
            h += turn / n / 2
            out.append(tuple(p))

    go(1.0)
    go(16.85, 22.5)
    go(69.8)
    go(33.8, -43.0)
    go(33.5)
    return out


TUBE = tube()
P.part(
    "arm_tube",
    "S-shaped arm tube",
    "tonearm",
    dict(
        dia=t3(8.95),
        length=t3(
            round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
            "along its middle line, from the arm body into the lock nut",
            1,
        ),
    ),
    dims=dict(
        bend1_r=t3(42.9, tol=1),
        bend1_deg=t3(22.5, "to the right", 0.4),
        middle_straight=t3(69.8, tol=0.6),
        bend2_r=t3(45.0, tol=1),
        bend2_deg=t3(43.0, "to the left", 0.4),
        offset_published_deg=pub(20.5, "M27"),
    ),
    profile=dict(
        kind="solids",
        base="the point is the pivot, on the axis of the arm",
        solids=[dict(path=[[r2(x - px), r2(y - py), 0] for x, y in TUBE], dia=8.95)],
        c="drw",
        src="M3",
        tol=0.3,
    ),
    look=dict(type="tonearm"),
    material="chrome-plated tube",
    colour="#cfd0d2",
    finish="mirror chrome",
    motion=dict(kind="swing", axis="z"),
    refs=[
        ("M3", "both edges of the tube"),
        ("PARM", "spare arm"),
        ("TOP", "from above"),
        ("B03", "whole arm"),
        ("TR", "on a used unit"),
    ],
    build=["Sweep a circle along the middle line."],
)
P.part(
    "rear_shaft",
    "Rear shaft",
    "other",
    dict(dia=t3(13.8), h=t3(58.0, "from 16.8 to 74.8 along the depth")),
    dims=dict(front_dia=t3(13.4, "the stretch in front of the weight")),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; the height runs to the rear",
        solids=[
            dict(rz=[[0, 0], [6.7, 0], [6.7, 12.0], [6.9, 12.2], [6.9, 57.4], [6.3, 58.0], [0, 58.0]]),
            dict(box=[2.4, 2.4, 1.9], at=[0, 7.7, 0.1], colour="#1b1b1c"),
        ],
        c="drw",
        src="M3+M5",
        tol=0.4,
    ),
    look=dict(type="tonearm"),
    material="chrome-plated metal",
    colour="#cfd0d2",
    finish="mirror chrome with fine lines round it",
    refs=[("M3", "from above"), ("PARM", "whole shaft without the weight"), ("TOP", "its end behind the weight")],
    build=["Turned shaft."],
)
CONEZ = lambda r: (r - 6.8) * 2.5 / 8.0


def onring(q, r, dz=-0.02):
    return [r2(-r * math.sin(math.radians(q))), r2(-r * math.cos(math.radians(q))), r2(CONEZ(r) + dz)]


GLYPH = {
    "0": [[(0.62 * math.sin(math.radians(a)), 1.05 - 1.0 * math.cos(math.radians(a))) for a in range(0, 361, 30)]],
    "1": [[(-0.35, 1.7), (0.1, 2.05), (0.1, 0.0)]],
    "2": [[(-0.6, 1.5), (-0.35, 1.95), (0.15, 2.05), (0.55, 1.75), (0.5, 1.25), (-0.6, 0.02), (0.65, 0.02)]],
    "5": [
        [(0.55, 2.05), (-0.4, 2.05), (-0.55, 1.1), (0, 1.35), (0.5, 1.1), (0.6, 0.6), (0.3, 0.1), (-0.25, 0.02), (-0.62, 0.35)]
    ],
    ".": [[(0, -0.05), (0, 0.3)]],
}


def word(t, q, r0, dia=0.32):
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
                    colour="#e6e6e6",
                )
            )
        at += w
    return out


MARKS = [
    dict(path=[onring(12 * k, 7.9), onring(12 * k, 10.4 if k % 5 == 0 else 9.2)], dia=0.3, colour="#e6e6e6") for k in range(30)
]
FIGURES = [q for k, t in enumerate(("0", "0.5", "1", "1.5", "2", "2.5")) for q in word(t, 60 * k, 10.9)]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=t3(29.6), h=t3(8.7, "from 64.3 to 55.6 along the depth")),
    dims=dict(
        cone_h=t3(2.5),
        hole_dia=t3(13.6),
        ribs=est(100, "fine ribs along the axis; not counted all round", 15),
        mark_every_deg=ph(12.0, "W12+B12", "0.1 g for each mark, 3 g for one turn", 0),
    ),
    profile=dict(
        kind="solids",
        base="front edge of the cone; the height runs to the rear, y points down",
        solids=[
            dict(rz=[[6.95, 0.1], [14.8, 2.5], [14.8, 2.9], [6.95, 2.9], [6.95, 0.1]]),
            dict(xy=ribs(14.8, 14.4, 100, 0.55), holes=[ring(6.95, 40)], h=5.8, at=[0, 0, 2.8]),
        ]
        + MARKS
        + FIGURES,
        c="drw",
        src="M3+W12+B12",
        tol=0.4,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#121213",
    finish="satin black, white printing",
    motion=dict(kind="rotate", axis="arm", note="it turns by itself on the weight for setting to zero"),
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "a mark every 0.1 g"],
    refs=[
        ("W12", "cone and figures"),
        ("B12", "figures 1.5, 2 and 2.5"),
        ("PWEIGHT", "spare part"),
        ("M3", "outline from above"),
    ],
    build=["Low cone with a ribbed rim.", "Thin raised strokes for marks and figures."],
)
P.part(
    "counterweight",
    "Counterweight",
    "other",
    dict(dia=t3(29.6), h=t3(23.0, "from 55.6 to 32.6 along the depth")),
    dims=dict(silver_len=t3(13.0), band_len=t3(7.0), band_dia=t3(27.5), rear_rim_len=t3(3.0)),
    profile=dict(
        kind="solids",
        base="front end; the height runs to the rear",
        solids=[
            dict(rz=[[7.0, 0], [14.6, 0], [14.8, 0.2], [14.8, 12.7], [14.5, 13.0], [7.0, 13.0], [7.0, 0]]),
            dict(rz=[[7.0, 13.0], [13.3, 13.0], [13.3, 20.0], [7.0, 20.0], [7.0, 13.0]]),
            dict(rz=[[7.0, 20.0], [14.8, 20.0], [14.8, 21.4], [13.2, 23.0], [7.0, 23.0], [7.0, 20.0]]),
        ],
        c="drw",
        src="M3+M5",
        tol=0.4,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c8c9cb",
    finish="satin silver, turned bright rear edge",
    refs=[("M3", "from above"), ("W12", "at an angle"), ("PWEIGHT", "spare part"), ("TOP", "from above"), ("B12", "from above")],
    build=["Turned body with a groove for the rubber ring."],
    unknown=["its rear face: seen only at a flat angle"],
)
P.part(
    "weight_band",
    "Rubber ring of the weight",
    "ring",
    dict(dia=t3(28.4, tol=0.6), h=t3(7.0)),
    dims=dict(ribs=est(60, "soft ribs; two rows", 12)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ribs(14.2, 13.8, 60, 0.5), holes=[ring(13.3, 60)], h=3.2, at=[0, 0, 0.1]),
            dict(xy=ribs(14.2, 13.8, 60, 0.5), holes=[ring(13.3, 60)], h=3.2, at=[0, 0, 3.7]),
        ],
        c="photo",
        src="W12+PWEIGHT+M3",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="rubber",
    colour="#1b1b1c",
    finish="matt black, ribbed",
    refs=[("W12", "two ribbed rows"), ("PWEIGHT", "spare part"), ("B12", "from above"), ("M3", "place")],
    build=["Ring with soft ribs in two rows."],
)
NUT = [
    [r2(r * math.cos(math.radians(30 * k + a))), r2(r * math.sin(math.radians(30 * k + a)))]
    for k in range(12)
    for r, a in ((6.95, -12), (7.0, 0), (6.95, 12), (6.5, 15))
]
P.part(
    "locking_nut",
    "Lock nut of the headshell",
    "other",
    dict(dia=t3(14.0), h=t3(12.9)),
    dims=dict(
        faces=est(12, "wide faces with narrow grooves, about five seen at a time", 2),
        socket_dia=est(8.6, "usual headshell plug", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="end toward the pivot; the height runs along the arm to the front",
        solids=[
            dict(xy=NUT, h=11.9, at=[0, 0, 0.5], round=0.1),
            dict(rz=[[4.4, 0], [6.3, 0], [6.6, 0.6], [4.4, 0.6], [4.4, 0]]),
            dict(rz=[[4.4, 12.3], [6.6, 12.3], [6.3, 12.9], [4.4, 12.9], [4.4, 12.3]]),
            dict(cyl=[8.9, 14], at=[0, 0, 6.0], cut=True),
        ],
        c="drw",
        src="M3+PARM",
        tol=0.4,
    ),
    look=dict(type="locking_nut"),
    material="chrome-plated metal",
    colour="#cfd0d2",
    finish="bright, wide faces",
    motion=dict(kind="rotate", axis="arm", note="turn to hold or release the headshell"),
    refs=[
        ("PARM", "end of the spare arm"),
        ("M3", "from above"),
        ("TR", "on a used unit"),
        ("B04", "open end with four contacts"),
    ],
    build=["Twelve-sided sleeve with narrow grooves."],
)

# headshell: x to the right of the arm, y along the arm from the lock nut (0 = front end of the nut), z over its lowest edge (132.5)
SH = lambda v, how=None, tol=0.4: photo(v, "M3+PSHELL+S503+M5", how, tol)
LIFT = [
    [7.3, 2.4],
    [7.3, 3.9],
    [8.3, 4.4],
    [15.0, 7.7],
    [26.5, 7.7],
    [27.4, 7.2],
    [28.5, 4.3],
    [27.2, 4.3],
    [26.0, 6.2],
    [15.3, 6.2],
    [9.0, 2.9],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=t3(20.8, "front plate"),
        d=t3(50.8, "from 1.5 to 52.3 in front of the nut"),
        h=SH(17.3, "from the block round the plug at 122.9 to the top of the finger lift at 140.2", 0.8),
    ),
    dims=dict(
        body_w=t3(15.0),
        body_len=t3(29.5),
        plate_top_z=ON(136.5),
        rail_z=ON(132.5, tol=0.6),
        hole_dia=t3(7.3, "two open holes in the body and one blind ring near the nut"),
        slot_pitch=t3(12.8),
        slot_w=t3(2.9),
        slot_len=t3(10.5),
        recess_w=t3(5.8),
        recess_len=t3(13.9),
        lift_reach=t3(28.5, "finger lift, from the middle to its end"),
        lift_w=t3(2.7),
    ),
    profile=dict(
        kind="solids",
        base="132.5 above the desk; the point is the front end of the lock nut",
        solids=[
            dict(box=[15.0, 31.5, 4.0], at=[0, 17.25, 0], bevel=0.4),
            dict(box=[11.4, 27.0, 2.1], at=[0, 18.0, -0.05], cut=True),
            dict(
                side=[[31.0, 1.0], [52.3, 0.3], [52.3, 1.6], [35.0, 4.0], [31.0, 4.0]],
                w=30,
                within=dict(
                    xy=[[-7.5, 31.0], [7.5, 31.0], [8.2, 32.4], [10.4, 33.0]]
                    + arcp(7.4, 49.3, 3.0, 0, 90, 6)
                    + arcp(-7.4, 49.3, 3.0, 90, 180, 6)
                    + [[-10.4, 33.0], [-8.2, 32.4]],
                    h=20,
                    at=[0, 0, -5],
                ),
                round=0.25,
            ),
        ]
        + [
            q
            for x in (-6.4, 6.4)
            for q in (
                dict(xy=slot([x, 37.95], [x, 46.05], 5.8), h=6, at=[0, 0, 2.0], cut=True),
                dict(xy=slot([x, 38.2], [x, 45.8], 2.9), h=12, at=[0, 0, -4], cut=True),
            )
        ]
        + [dict(cyl=[7.3, 12], at=[0, y, -4], cut=True) for y in (18.8, 27.7)]
        + [dict(rz=[[3.4, 3.85], [3.65, 3.85], [3.65, 4.4], [3.4, 4.4], [3.4, 3.85]], at=[0, 8.9, 0], cut=True)]
        + [
            dict(side=[[1.5, -9.6], [5.0, -9.6], [16.0, 0.4], [16.0, 3.6], [1.5, 3.6]], w=14.4, round=0.4),
            dict(cyl=[8.6, 20], at=[0, 1.0, -3.94], axis=[0, 1, 0], cut=True),
            dict(pts=LIFT, d=2.7, at=[0, 28.0, 0], round=0.3),
        ],
        c="drw",
        src="M3+M5+PSHELL+S503",
        tol=0.5,
    ),
    look=dict(type="headshell"),
    material="aluminium, painted",
    colour="#161617",
    finish="satin black",
    detail=[
        "A body with a round blind ring and two open holes through which the wires are seen, in front a wider plate with two slots, each in a shallow step.",
        "At the nut it is a block that goes down round the plug; from there it falls away in a slope.",
        "The finger lift leaves the body on the right, rises, runs outward and bends down at its end.",
    ],
    refs=[
        ("PSHELL", "spare part from above"),
        ("S503", "block, slope and wires from the front"),
        ("M3", "from above"),
        ("M5", "from the side"),
        ("B16", "in the box"),
    ],
    build=[
        "Body, front plate that gets thinner to the tip, two stepped slots, three rings.",
        "Block round the plug, bent finger lift.",
        "The maker name on the front plate stays blank.",
    ],
    unknown=["its underside"],
)
P.part(
    "shell_plug",
    "Plug of the headshell",
    "other",
    dict(dia=ph(12.4, "PSHELL", "bright collar, against the body width", 0.8), h=ph(12.5, "PSHELL", "whole plug", 1)),
    dims=dict(tube_dia=ph(8.4, "PSHELL", tol=0.5), rubber_ring_dia=ph(12.0, "PSHELL", "black ring", 0.8)),
    profile=dict(
        kind="solids",
        base="its free end; the height runs along the arm to the front",
        solids=[
            dict(rz=[[3.2, 0], [4.2, 0.3], [4.2, 1.2], [3.2, 1.2], [3.2, 0]], colour="#141415"),
            dict(rz=[[3.2, 1.2], [4.1, 1.2], [4.1, 11.5], [3.2, 11.5], [3.2, 1.2]]),
            dict(rz=[[4.1, 11.0], [6.0, 11.0], [6.0, 12.5], [3.2, 12.5], [3.2, 11.4], [4.1, 11.0]]),
        ],
        c="photo",
        src="PSHELL",
        tol=0.6,
    ),
    look=dict(type="headshell"),
    material="chrome-plated metal, rubber ring",
    colour="#cbccd0",
    finish="polished",
    refs=[("PSHELL", "whole plug"), ("S503", "its front end with four pins"), ("B16", "in the box")],
    build=["Turned sleeve; most of it is hidden in the nut."],
    unknown=["guide pin"],
)
WC = (("#c0302b", -2.6), ("#e6e6e0", -0.9), ("#2f8a45", 0.9), ("#3c6fb5", 2.6))
P.part(
    "lead_wires",
    "Four lead wires in the headshell",
    "cable",
    dict(
        w=ph(6.6, "PSHELL+S503", "side by side", 1),
        d=ph(24.0, "PSHELL+S503", "from the plug forward", 4),
        h=est(1.6, "bent a little", 1),
    ),
    dims=dict(wire_dia=ph(1.0, "S503", tol=0.3)),
    profile=dict(
        kind="solids",
        base="132.6 above the desk; the point is the front end of the lock nut",
        solids=[
            dict(
                path=[[a * 0.8, 13.0, 0.3], [a, 18.0, 0.8], [a * 1.1, 24.0, 1.1], [a * 1.1, 31.0, 0.5], [a * 1.1, 37.0, -1.2]],
                dia=1.0,
                colour=c,
            )
            for c, a in WC
        ],
        c="photo",
        src="PSHELL+S503",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="thin stranded wire with metal clips",
    colour="#c0302b",
    finish="red, white, green and blue",
    refs=[("PSHELL", "blue, red and white wire through the hole"), ("S503", "red, green and white wire at the plug")],
    build=["Four thin wires from the plug forward; without a cartridge they end free."],
    unknown=["which colour sits on which pin"],
)

# ---- arm rest, lifter ----------------------------------------------------------------------------------------------------
NOSE = [[368.5, 113.0], [370.4, 147.0]] + arcp(378.3, 147.9, 7.6, 172, 8, 14) + [[388.5, 113.0]]
P.part(
    "rest_housing",
    "Nose that carries clip and lifter",
    "panel",
    dict(w=t3(20.0), d=t3(42.5, "from 113.0 to 155.5"), h=ON(9.0, "from 103.0 to 112.0")),
    dims=dict(nose_r=t3(7.6)),
    profile=dict(
        kind="solids",
        base="103.0 above the desk; the point is the pivot",
        solids=[dict(xy=rel(NOSE), h=9.0, round=0.4)],
        c="drw",
        src="M3+M5+PBASE",
        tol=0.4,
    ),
    look=dict(type="arm_rest"),
    material="metal",
    colour="#19191b",
    finish="satin black",
    refs=[
        ("PBASE", "from above, without the clip"),
        ("W14", "rounded end close up"),
        ("B13", "from the front"),
        ("M3", "outline"),
        ("M5", "from the side"),
    ],
    build=["Tongue with a round nose that stands out over the edge of the base disc."],
)
P.part(
    "rest_pin",
    "Pin under the clip",
    "other",
    dict(dia=t3(8.8, tol=0.4), h=ON(26.4, "from 91.0 to 117.4")),
    dims=dict(sleeve_dia=ON(7.5), neck_dia=ON(5.0)),
    profile=dict(
        kind="solids",
        base="scale plate",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.75, 0],
                    [3.75, 7.5],
                    [2.5, 7.8],
                    [2.5, 21.0],
                    [4.4, 21.0],
                    [4.4, 23.0],
                    [2.5, 23.0],
                    [2.5, 26.4],
                    [0, 26.4],
                ]
            )
        ],
        c="drw",
        src="M5+PCLIP",
        tol=0.5,
    ),
    look=dict(type="arm_rest"),
    material="steel, upper part black plastic",
    colour="#a9a9ab",
    finish="plated",
    refs=[("M5", "under and over the nose"), ("PCLIP", "pin of the spare clip"), ("W14", "clip on its foot")],
    build=["Turned pin that goes through the nose."],
)
CLIP = [
    [-5.4, 117.4],
    [5.5, 117.4],
    [8.5, 118.5],
    [11, 123],
    [11, 137],
    [9.5, 140.5],
    [7.5, 142],
    [4.5, 142],
    [3.6, 141],
    [3.4, 139.2],
    [4.6, 138.2],
    [6.4, 137.8],
    [8, 136],
    [8.8, 133],
    [8.8, 124.5],
    [7.8, 122.2],
    [5.8, 121],
    [-2.5, 121],
    [-3.2, 121.6],
    [-3.4, 124],
    [-5.4, 124],
]
P.part(
    "arm_rest",
    "Arm clip",
    "other",
    dict(
        w=ph(16.4, "W14+B13+PCLIP", "from its lip to the outside of the hook", 0.6),
        d=ph(9.5, "W14+B13", "along the arm", 0.5),
        h=ON(24.6, "from 117.4 to 142.0"),
    ),
    dims=dict(
        wall=ph(2.2, "W14+PCLIP", tol=0.5),
        washer_dia=ph(5.6, "W14", "bright washer round a small black pin", 0.6),
        mouth=ph(8.0, "PCLIP", "opening on the left where the arm goes in", 1),
    ),
    profile=dict(
        kind="solids",
        base="117.4 above the desk; the point is the pin",
        solids=[
            dict(pts=[[r2(a + 0.4), r2(b - 117.4)] for a, b in CLIP], d=9.5, round=0.4),
            dict(rz=[[1.2, 0], [2.8, 0], [2.4, 0.7], [1.2, 0.7], [1.2, 0]], at=[0.2, 0, 3.6], colour="#c9c6bf", metal=True),
            dict(rz=[[0, 0], [1.1, 0], [1.1, 1.2], [0.5, 1.7], [0, 1.7]], at=[0.2, 0, 3.6], colour="#0c0c0d"),
        ],
        c="photo",
        src="W14+B13+PCLIP",
        tol=0.5,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    detail=[
        "One bent piece: a flat seat with a lip on the left, a wall on the right and a hook over the top. The arm goes in from the left; turned a little the hook holds it."
    ],
    motion=dict(kind="rotate", axis="z", note="turns on its pin to lock or to rest the arm"),
    refs=[
        ("W14", "close up"),
        ("PCLIP", "spare part"),
        ("B13", "with the arm in it"),
        ("B12", "from above"),
        ("M5", "from the side"),
    ],
    build=["Pull the hook outline to 9.5 along the arm, round its edges.", "Bright washer with a black pin on the seat."],
)
LO, LI = [[343.2, 112.9], [347.3, 120.0], [352.8, 126.1], [359.4, 131.0], [366.9, 134.2], [374.9, 135.9]], [
    [351.2, 111.2],
    [355.3, 117.2],
    [360.6, 122.2],
    [367.0, 125.7],
    [374.0, 127.7],
]
BAR = LO + arcp(385.2, 131.0, 4.6, 80, -90, 8) + [[380.5, 125.5], [377.5, 127.6]] + LI[::-1]
RIDGE = [[346.0, 113.6], [350.0, 119.6], [355.2, 125.0], [361.2, 129.4], [367.8, 132.2], [374.8, 133.7], [380.5, 133.9]]
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(w=t3(46.6, tol=0.6), d=t3(25.0, tol=0.8), h=ON(9.0, "from 112.0 to 121.0, lowered", 0.6)),
    dims=dict(
        ridge_dia=ph(2.4, "W14+B13", "rubber strip on top", 0.5), foot_dia=est(6.0, "post under its middle, hardly seen", 2)
    ),
    profile=dict(
        kind="solids",
        base="112.0 above the desk; the point is the pivot",
        solids=[
            dict(xy=rel(BAR), h=2.8, at=[0, 0, 5.2], round=0.4),
            dict(path=[[a, b, 7.8] for a, b in rel(RIDGE)], dia=2.4),
            dict(cyl=[8.0, 5.4], at=[r2(385.0 - px), r2(130.6 - py), 0]),
            dict(cyl=[6.0, 11.4], at=[r2(357.0 - px), r2(122.5 - py), -6.0]),
        ],
        c="drw",
        src="M3+M5+W14+B13+PBASE",
        tol=0.6,
    ),
    look=dict(type="arm_lift"),
    material="plastic, rubber strip",
    colour="#161617",
    finish="satin black, matt strip",
    motion=dict(kind="lift", axis="z", travel_mm=est(8, "the lever lifts the stylus clear of the record", 3)),
    refs=[
        ("PBASE", "from above"),
        ("W14", "strip and screw"),
        ("B13", "from the front"),
        ("M3", "outline"),
        ("W13", "from the front left"),
    ],
    build=["Curved bar with a rubber strip in its top, screwed on at its right end."],
)
P.part(
    "lifter_screw",
    "Screw of the arm lifter",
    "screw",
    dict(dia=ph(4.6, "W14+B13", "against the bar", 0.5), h=est(1.4, "flat pan head", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.3, 0], [2.3, 0.8], [1.7, 1.4], [0, 1.4]]),
            dict(box=[2.6, 0.6, 1.2], at=[0, 0, 0.7], cut=True),
            dict(box=[0.6, 2.6, 1.2], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="W14+B13",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c3b8",
    finish="bright",
    refs=[("W14", "close up"), ("B13", "close up"), ("PBASE", "from above")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
LV = [8.4 / 20.4, 0, 1.0]
P.part(
    "lifter_lever",
    "Lifter lever",
    "lever",
    dict(
        w=t3(13.0, "from its foot to the outer end", 0.6),
        d=ph(6.0, "W14+B13", "handle at its foot", 0.5),
        h=ON(33.3, "from 106.0 to 139.3"),
    ),
    dims=dict(rod_dia=t3(2.5), handle_z0=ON(118.9), handle_w_foot=ON(6.0), handle_w_tip=ON(2.1)),
    profile=dict(
        kind="solids",
        base="106.0 above the desk; the point is its foot in the slot",
        solids=[
            dict(path=[[0, 0, -2.0], [0, 0, 11.0], [0.6, 0, 13.5]], dia=2.5),
            dict(rz=[[0, 0], [1.4, 0], [3.0, 3.6], [2.4, 14.0], [1.7, 21.6], [0, 21.6]], at=[0.3, 0, 12.6], axis=LV),
            dict(box=[4.6, 0.9, 3.0], at=[8.2, 0, 31.6], turn=0, axis=LV, colour="#77787a"),
        ],
        c="drw",
        src="M5+W14+B13",
        tol=0.6,
    ),
    look=dict(type="cue_lever"),
    material="steel rod, plastic handle",
    colour="#121213",
    finish="gloss black",
    motion=dict(
        kind="swing",
        axis="x",
        range_deg=est(55, "slot 11.5 long", 15),
        note="it moves along the slot between the two marks: arm up, arm down",
    ),
    refs=[
        ("W14", "handle from the front"),
        ("B13", "handle"),
        ("PBASE", "the other way round, from above"),
        ("M5", "from the side"),
        ("M3", "from above"),
    ],
    build=["Thin rod from the slot, tapering handle with flat faces that leans to the right."],
)

# ---- what is in the box --------------------------------------------------------------------------------------------------
P.part(
    "extra_weight",
    "Additional counterweight",
    "other",
    dict(dia=ph(29, "B16+TX", "like the weight, against the headshell", 3), h=ph(9, "B16+TX", None, 3)),
    profile=dict(
        kind="solids", solids=[dict(rz=[[6.9, 0], [14.5, 0], [14.5, 9], [6.9, 9], [6.9, 0]])], c="photo", src="B16+TX", tol=3
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c8c9cb",
    finish="bright",
    refs=[("B16", "in the box"), ("TX", "in the box"), ("M3", "text: in the box")],
    build=["Turned ring; loose in the box."],
    unknown=["true size"],
)
P.part(
    "power_cord",
    "Power cord",
    "cable",
    dict(w=est(120, "coil", 30), d=est(120, "coil", 30), h=est(16, "two layers", 6)),
    dims=dict(length=est(1500, "usual length; not published", 400)),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=[[r2(50 * math.sin(k * 0.3)), r2(50 * math.cos(k * 0.3)), r2(4 + 8 * k / 63)] for k in range(64)], dia=7.0),
            dict(box=[26, 38, 16], r=2, at=[60, 40, 0]),
        ],
        c="est",
        src="B16",
        tol=20,
    ),
    look=dict(type="cable"),
    material="PVC cable",
    colour="#151516",
    finish="black",
    refs=[("B16", "in the box"), ("TX", "in the box"), ("M3", "text: in the box")],
    build=["Coil; loose in the box."],
    unknown=["length"],
)
P.part(
    "rca_cable",
    "Stereo RCA cable",
    "cable",
    dict(w=est(110, "coil", 30), d=est(110, "coil", 30), h=est(10, "two layers", 4)),
    dims=dict(length=est(1200, "usual length; not published", 400)),
    profile=dict(
        kind="solids",
        solids=[
            dict(path=[[r2(46 * math.sin(k * 0.3)), r2(46 * math.cos(k * 0.3)), r2(3 + 5 * k / 63)] for k in range(64)], dia=4.0)
        ]
        + [
            dict(rz=[[0, 0], [5, 0], [5, 14], [3, 26], [0, 26]], at=[x, 62, 5], axis=[0, 1, 0], colour=c)
            for x, c in ((-7, "#c9202c"), (7, "#eeeeea"))
        ],
        c="est",
        src="B16",
        tol=20,
    ),
    look=dict(type="cable"),
    material="PVC cable",
    colour="#151516",
    finish="black, red and white plugs",
    refs=[("B16", "in the box"), ("TX", "in the box"), ("M3", "text: in the box")],
    build=["Coil; loose in the box."],
    unknown=["length"],
)

# ---- placement: case and platter -----------------------------------------------------------------------------------------
MX, MY = 225.5, 177.525
S_ = lambda v, src="M5", how=None, tol=0.4: (drw(v, src, how, tol) if src in ("M5", "M3") else photo(v, src, how, tol))
P.place("lower_case", "body", t3(MX), t3(MY), S_(12.8, how="belly over the desk"))
P.place("case_core", "body.frame", t3(MX), t3(MY), S_(57.84), parent="body")
for n, a in (("l", 1.55), ("r", 449.45)):
    P.place("side_wall", f"body.side_{n}", t3(a), t3(MY), S_(57.84), parent="body")
P.place("top_plate", "cover", t3(MX), t3(MY), Z0 - 1.6, parent="body")
for f, b in (("front", 353.55), ("rear", 1.5)):
    P.place(
        "wall_plate",
        f"body.plate_{f}",
        t3(MX),
        t3(b),
        ph(77.95, "B04+TF", "middle, from 66.4 to 89.5", 0.5),
        face=f,
        parent="body",
    )
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, S_(1.28), parent="body")
    P.place("foot_pad", f"foot_{n}.pad", a, b, 0, parent=f"foot_{n}")
SCREWS = [
    (9.6, 9.7),
    (101.5, 9.8),
    (259.5, 9.8),
    (362.5, 9.9),
    (441.3, 9.7),
    (45.3, 55.4),
    (315.4, 55.4),
    (441.2, 55.4),
    (9.6, 99.3),
    (361.5, 177.5),
    (441.2, 177.6),
    (9.7, 255.5),
    (441.1, 255.5),
    (315.4, 299.5),
    (9.7, 345.8),
    (117.5, 345.2),
    (274.4, 345.2),
    (362.5, 345.1),
    (441.2, 345.2),
]
for i, (a, b) in enumerate(SCREWS):
    P.place(
        "face_screw",
        f"cover.screw_{i + 1:02d}",
        ph(a, "B03+TOP", "middle of maker picture and " + JOIN, 0.3),
        ph(b, "B03+TOP", "middle of maker picture and " + JOIN, 0.3),
        Z0 - 3.0,
        rot=(17 * i) % 60,
        parent="cover",
        face="top",
    )
for f, b in (("front", 355.05), ("rear", 0.0)):
    for i, a in enumerate((33.4, 113.4, 337.7, 417.7)):
        P.place(
            "wall_screw",
            f"body.plate_{f}.screw_{i + 1}",
            ph(a, "B04+TF+TB+TB2", JOIN, 0.4),
            t3(355.05 - 3.0 if f == "front" else 3.0),
            ph(74.3, "B04+TF", JOIN, 0.4),
            rot=(23 * i) % 60,
            face=f,
            parent=f"body.plate_{f}",
        )
for i, (s, b) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        est(225.5 + s * 206.7, "middle of the ledge", 3),
        ph(b, "S177+S453", "seen in the ledge", 3),
        est(36.0, "end of the hole: too dark to measure", 6),
        face="bottom",
        parent="body",
    )
P.place("well_wall", "deck.well", CX, CY, ph(81.5, "B14", JOIN, 1), parent="body")
P.put(
    "light_ring",
    "deck.light_ring",
    (CX, CY),
    "deck",
    "Light ring round the platter",
    z_base=78.5,
    light_color="#ffffff",
    manual_ref="left side: COLOR and BRIGHTNESS",
)
P.place("well_floor", "deck.well_floor", CX, CY, ph(76.0, "B14", JOIN, 2), parent="body")
P.place("motor_cover", "deck.motor_cover", CX, CY, ph(83.0, "B14", JOIN, 1), parent="deck.well_floor")
for i in range(8):
    a = math.radians(45 * i + 44.7)
    P.place(
        "cover_screw",
        f"deck.motor_cover.screw_{i + 1}",
        ph(r2(cx + 77.5 * math.sin(a)), "B14", JOIN, 0.6),
        ph(r2(cy - 77.5 * math.cos(a)), "B14", JOIN, 0.6),
        ph(86.0, "B14", JOIN, 0.6),
        rot=30 * i % 90,
        face="top",
        parent="deck.motor_cover",
    )
P.place("motor_rotor", "deck.motor_rotor", CX, CY, ph(83.0, "B14", JOIN, 1.5), parent="deck.motor_cover")
P.place("motor_hub", "deck.motor_hub", CX, CY, est(88.5, "stands in the recess of the rotor", 2), parent="deck.motor_rotor")
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=91.26,
    rim=dict(
        bottom_r=166.3,
        bottom_h=0.3,
        lip_r=163.5,
        cone_bottom_h=8.9,
        cone_top_r=151.75,
        cone_top_h=12.2,
        chamfer_top_r=148.4,
        top_h=15.8,
    ),
    grooves=dict(count=180, w_mm=2.4, from_r=157.2, to_r=151.3, z0=97.2, z1=103.4),
    slipmat=dict(dia=300.33, top_h=17.65, thickness=1.81, ring_r=134.0, ring_w=0.7, color="#1b1b1c"),
    manual_ref="5 Platter",
)
P.place("platter_rubber", "deck.platter.rubber", CX, CY, est(92.46, "under the platter", 1), parent="deck.platter")
P.place("magnet_ring", "deck.platter.magnet", CX, CY, est(92.2, "round the rotor", 2), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", CX, CY, S_(106.81), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=108.6)

# ---- placement: controls on the top --------------------------------------------------------------------------------------
P.put(
    "power_sleeve",
    "deck.power",
    (WX, WY),
    "deck",
    "POWER knob",
    face_dia=24.92,
    cap_dia=27.9,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="1 Power/Strobe",
)
P.place("power_cap", "deck.power.cap", WX, WY, Z0 + 1.5, parent="deck.power")
P.put(
    "strobe_light",
    "deck.strobe_light",
    (WX, WY),
    "deck",
    "Strobe light",
    arc=dict(centre=[22.84, 282.57], r=14.3, from_deg=5, to_deg=107),
    manual_ref="1 Power/Strobe",
)
P.place("start_frame", "deck.start_frame", t3(30.45), t3(322.56), Z0 - 1.6, parent="cover")
P.put(
    "start_key",
    "deck.start_stop",
    (t3(30.45), t3(322.55)),
    "deck",
    "START/STOP",
    cap_text="START / STOP",
    label="START STOP",
    light_color="#ffffff",
    manual_ref="2 Start/Stop",
)
P.place("speed_frame", "deck.speed_frame", t3(76.03), t3(336.08), Z0 - 1.6, parent="cover")
for n, a in ((33, 65.34), (45, 86.67)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t3(a), t3(336.06)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ffffff",
        manual_ref="3 33/45",
    )
P.place("adapter_seat", "deck.adapter_seat", t3(30.22), t3(32.49), Z0 - 2.0, parent="cover")
P.put(
    "ep_adapter",
    "deck.ep_adapter",
    (t3(30.22), t3(32.49)),
    "deck",
    "45 adapter in its holder",
    z_base=89.5,
    h=1.55,
    manual_ref="4 45 RPM adapter holder",
)
P.place("light_socket", "deck.light_socket", t3(260.0), t3(340.8), Z0 - 1.8, parent="cover")
P.put(
    "target_light",
    "deck.target_light",
    (t3(260.0), t3(340.8)),
    "deck",
    "Target light",
    z_base=91.6,
    h_up=36.1,
    manual_ref="6 Target light",
    removable=True,
)
P.place("small_frame", "pitch.reset_frame", t3(385.54), t3(241.54), Z0 - 1.6, parent="cover")
P.put(
    "small_key",
    "pitch.reset",
    (t3(385.54), t3(241.53)),
    "pitch",
    "RESET",
    label="RESET",
    legend="RESET",
    light_color="#ffffff",
    manual_ref="9 Reset",
)
P.place("small_frame", "pitch.range_frame", t3(418.55), t3(333.08), Z0 - 1.6, parent="cover")
P.put(
    "small_key",
    "pitch.range",
    (t3(418.55), t3(333.05)),
    "pitch",
    "RANGE",
    label="RANGE",
    legend="RANGE",
    light_color="#ffffff",
    manual_ref="8 Range",
)
P.place("tempo_plate", "pitch.plate", t3(418.55), t3(241.55), Z0 - 2.4, parent="cover")
P.put(
    "tempo_cap",
    "pitch.fader",
    (t3(418.55), t3(241.39)),
    "pitch",
    "TEMPO slider",
    label="TEMPO",
    z_base=92.0,
    slot=dict(x=418.55, y0=186.3, y1=296.5, w=2.8),
    travel_mm=100.0,
    range="+-8 %, +-16 %, +-50 %",
    orientation="vertical",
    manual_ref="7 Pitch fader",
)
for n, a in ((8, 408.65), (16, 418.60), (50, 428.61)):
    P.put(
        "range_led",
        f"pitch.range_led_{n}",
        (t3(a), t3(316.59)),
        "pitch",
        f"Lamp +-{n} %",
        label=f"±{n}",
        light_color="#ffffff",
        manual_ref="8 Range",
    )
P.put(
    "zero_led",
    "pitch.zero_led",
    (ph(402.7, "TOP+W11+B09", "dot beside the 0", 0.4), ph(241.5, "TOP+W11+B09", "dot beside the 0", 0.4)),
    "pitch",
    "Zero lamp",
    label="0",
    light_color="#35d04a",
)

# ---- placement: side panels ----------------------------------------------------------------------------------------------
XL, XR = 34.0, 417.0
P.place(
    "side_panel",
    "side.left_panel",
    ph(XL + 1.8, "S177+B05", "its face lies 34 behind the side wall", 0.5),
    s5(177.55),
    ph(32.45, "B05+S177", None, 0.5),
    face="left",
    parent="body",
)
P.place(
    "side_panel",
    "side.right_panel",
    ph(XR - 1.8, "S453+TS", "its face lies 34 behind the side wall", 0.5),
    s5(177.55),
    ph(32.45, "S453+TS", None, 0.5),
    face="right",
    parent="body",
)
for i, (b, z) in enumerate(((132.8, 32.1), (221.8, 32.1))):
    P.place(
        "panel_screw",
        f"side.left_panel.screw_{i + 1}",
        ph(XL, "S177+B05", None, 0.5),
        s5(b),
        s5(z),
        rot=20 + 35 * i,
        face="left",
        parent="side.left_panel",
    )
for i, (b, z) in enumerate(((229.9, 30.4), (210.0, 39.5), (173.9, 30.2), (159.0, 29.1))):
    P.place(
        "panel_screw",
        f"side.right_panel.screw_{i + 1}",
        ph(XR, "S453+TS", None, 0.5),
        s5(b),
        s5(z),
        rot=15 + 25 * i,
        face="right",
        parent="side.right_panel",
    )
left = lambda part, id, y, z, name, **k: P.put(part, "side." + id, (s5(y), s5(z)), "left side", name, face="left", face_x=XL, **k)
right = lambda part, id, y, z, name, **k: P.put(
    part, "side." + id, (s5(y), s5(z)), "right side", name, face="right", face_x=XR, **k
)
left(
    "torque_switch",
    "torque",
    147.45,
    32.55,
    "TORQUE switch",
    label="TORQUE",
    positions=["LO", "HI"],
    manual_ref="left side: Torque",
)
left("color_knob", "color", 176.0, 33.5, "COLOR knob", label="COLOR", manual_ref="left side: Platter ring color")
left(
    "bright_switch",
    "brightness",
    201.1,
    32.3,
    "BRIGHTNESS switch",
    label="BRIGHTNESS",
    positions=["OFF", "middle", "MAX"],
    manual_ref="left side: Platter ring brightness",
)
right("rca_r", "rca_r", 217.8, 31.85, "PHONO OUT, right", label="R", manual_ref="right side: Phono outputs")
right("rca_l", "rca_l", 202.7, 31.85, "PHONO OUT, left", label="L", manual_ref="right side: Phono outputs")
right("gnd", "gnd", 187.0, 30.2, "Ground screw", label="GND", manual_ref="right side: Ground terminal")
right("ac_inlet", "ac_in", 139.4, 33.46, "Power inlet", label="AC IN", manual_ref="right side: Power input")
for n, a, f in (("l", 18.7, "left"), ("r", 432.3, "right")):
    P.place(
        "ledge_label",
        f"ledge_label_{n}",
        ph(a, "S177+S453", "middle of the ledge", 4),
        ph(177.0 if n == "r" else 185.0, "S177+S453", None, 12),
        ph(51.95, "S177+S453", "on the ledge", 0.8),
        axis=(-0.341 if n == "l" else 0.341, 0, -0.94),
        parent="body",
        note="print on the sloping ledge, seen only from below",
    )


# ---- placement: tonearm --------------------------------------------------------------------------------------------------
def on(part, id, x, y, z, src="M3", tol=0.4, how=None, **k):
    P.place(
        part,
        id,
        x if isinstance(x, Num) else S_(r2(x), src, how, tol),
        y if isinstance(y, Num) else S_(r2(y), src, how, tol),
        z if isinstance(z, Num) else S_(r2(z), "M5", how, tol),
        **k,
    )


on("scale_plate", "tonearm.scale_plate", PX, PY, Z0 - 1.6, parent="cover")
on("height_ring", "tonearm.height_ring.ring", PX, PY, 92.0, parent="cover")
on("arm_base", "tonearm.base", PX, PY, 99.6, parent="tonearm.height_ring.ring")
on("arm_deck", "tonearm.deck", PX, PY, 106.0, parent="tonearm.base")
on("bearing_dome", "tonearm.bearing_dome", PX, PY, 109.0, parent="tonearm.deck")
on("height_lock", "tonearm.height_lock.lever", HX, HY, 106.0, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 412.38, 109.83, 114.0, parent="tonearm.deck")
on("arm_bracket", "tonearm.bracket", PX, PY, 115.0, rot=25.0, parent="tonearm.deck")
on("gimbal", "tonearm.gimbal", PX, PY, 115.6, rot=20.4, parent="tonearm.bracket")
on("ring_nut", "tonearm.ring_nut_top", PX, PY, 147.5, rot=30, parent="tonearm.bracket", face="top")
YU = (math.cos(math.radians(20.4)), math.sin(math.radians(20.4)))
for n, s in (("l", -1), ("r", 1)):
    on(
        "ring_nut",
        f"tonearm.ring_nut_{n}",
        px + s * 18.2 * YU[0],
        py + s * 18.2 * YU[1],
        128.56,
        axis=(s * YU[0], s * YU[1], 0),
        rot=40,
        parent="tonearm.gimbal",
    )
AX0 = px - 0.04
BACK, FWD = (0, -1, 0), (0, 1, 0)
TURN = 20.42
F3 = (-math.sin(math.radians(TURN)), math.cos(math.radians(TURN)), 0)
on("arm_body", "tonearm.body", AX0, 74.83, ZA, axis=FWD, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, ZA, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", AX0, 74.83, ZA, axis=BACK, parent="tonearm.body")
on("pressure_ring", "tonearm.pressure_ring", AX0, 64.3, ZA, axis=BACK, parent="tonearm.counterweight")
on("counterweight", "tonearm.counterweight", AX0, 55.6, ZA, axis=BACK, parent="tonearm.rear_shaft")
on("weight_band", "tonearm.weight_band", AX0, 42.6, ZA, axis=BACK, parent="tonearm.counterweight")
NX, NY = 393.6, 282.3


def sh(u, s):
    return NX + u * math.cos(math.radians(TURN)) + s * F3[0], NY + u * math.sin(math.radians(TURN)) + s * F3[1]


on("locking_nut", "tonearm.locking_nut.nut", *sh(0, -12.9), ZA, axis=F3, parent="tonearm.tube")
on("shell_plug", "tonearm.headshell.plug", *sh(0, -11.0), ZA, axis=F3, parent="tonearm.locking_nut.nut")
on("headshell", "tonearm.headshell.shell", NX, NY, 132.5, rot=TURN, parent="tonearm.locking_nut.nut")
on("lead_wires", "tonearm.lead_wires", NX, NY, 132.6, rot=TURN, parent="tonearm.headshell.shell")
on("rest_housing", "tonearm.rest_housing", PX, PY, 103.0, parent="tonearm.base")
on("rest_pin", "tonearm.rest_pin", 378.6, 147.5, 91.0, parent="tonearm.rest_housing")
on("arm_rest", "tonearm.arm_rest.clip", 378.6, 147.5, 117.4, rot=-22.5, parent="tonearm.rest_pin")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 112.0, parent="tonearm.rest_housing")
on("lifter_screw", "tonearm.lifter_screw", 385.0, 130.6, 120.0, rot=20, parent="tonearm.arm_lifter.bar", face="top")
on("lifter_lever", "tonearm.lifter_lever.lever", 396.5, 123.0, 106.0, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G_ = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M3", **k)
q2 = lambda q: (t3(round(q[0], 1)), t3(round(q[1], 1)))
TIP = sh(0, 42.0)
h_ = lambda z: round(z - Z0, 2)
G_(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.scale_plate",
        "tonearm.base",
        "tonearm.deck",
        "tonearm.bearing_dome",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.ring_nut_top",
        "tonearm.ring_nut_l",
        "tonearm.ring_nut_r",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=117.0,
    h=h_(148.5),
    manual_ref="10 Tonearm",
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=px, y=py),
        effective_length_mm=238,
        overhang_mm=25,
        offset_angle_deg=20.5,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(px - cx, py - cy), 2), published_derived=213),
        rest_stylus=dict(x=round(TIP[0], 1), y=round(TIP[1], 1)),
        pivot_to_stylus_line_deg=round(math.degrees(math.atan2(TIP[0] - px, TIP[1] - py)), 2),
        headshell_axis_deg=-TURN,
        arm_axis_h_mm=h_(128.56),
        arm_axis_falls_deg=0,
        top_h_mm=h_(148.5),
        tube_dia_mm=8.95,
        tube_path_rest_xy=dict(points=[[round(a, 1), round(b, 1)] for a, b in TUBE]),
        rear_stub=dict(dir_xy=[0, -1], length_mm=80.7, dia_mm=13.8),
        counterweight=dict(
            centre_behind_pivot_mm=53.5,
            dia_mm=29.6,
            length_mm=23.0,
            pressure_ring=dict(dia_mm=29.6, len_mm=8.7, scale_text="0 to 2.5 g, a mark every 0.1 g"),
        ),
        gimbal_yoke=dict(yaw_deg=20.4, top_h_mm=h_(147.5), bracket_deg=205.0),
        turret=dict(dia_mm=35.4, h_mm=h_(114.9)),
        base_well=dict(dia_mm=117.0, depth_mm=0, rings_dia_mm=[117.0, 89.2, 80.4, 35.4, 30.6]),
        height_ring=dict(dia_mm=89.2, h_mm=h_(99.5), scale_text="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[NX, NY],
            plate_len_mm=50.8,
            plate_w_mm=20.8,
            plate_t_mm=4.0,
            nut_dia_mm=14.0,
            nut_len_mm=12.9,
            finger_lift_len_mm=21.0,
            color="#161617",
        ),
        arm_rest=dict(x=378.6, y=147.5, h_mm=h_(142.0)),
        arm_lift=dict(x=361.2, y=129.4, dia_mm=2.4, h_mm=h_(121.0)),
    ),
)
G_(
    "tonearm.balance_weight",
    "Counterweight",
    "counterweight",
    (t3(AX0), t3(44.1)),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=29.6,
    h=h_(143.4),
    part_of="tonearm.arm",
    manual_ref="16 Counterweight",
)
G_(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (t3(AX0), t3(59.95)),
    ["tonearm.pressure_ring"],
    dia=29.6,
    h=h_(143.4),
    part_of="tonearm.arm",
    scale_text="0 to 2.5 g",
)
G_(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    q2(sh(0, 26.9)),
    ["tonearm.headshell.shell", "tonearm.headshell.plug", "tonearm.lead_wires"],
    w=20.8,
    d=50.8,
    h=h_(140.2),
    rotation_deg=-TURN,
    part_of="tonearm.arm",
    manual_ref="12 Headshell",
)
G_(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    q2(sh(0, -6.45)),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=h_(135.56),
    part_of="tonearm.arm",
    manual_ref="11 Tonearm lock nut",
)
G_(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=89.2,
    h=h_(99.5),
    scale_text="0 to 6 mm",
    legend="HEIGHT ADJ., 0 to 6 mm",
    manual_ref="17 Height adjustment",
)
G_(
    "tonearm.height_lock",
    "Arm height lock lever",
    "tonearm_lock",
    (t3(HX), t3(HY)),
    ["tonearm.height_lock.lever"],
    dia=8.0,
    h=h_(109.6),
    base_z=h_(106.0),
    legend="LOCK",
    manual_ref="17 Lock",
)
G_(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (t3(412.38), t3(109.83)),
    ["tonearm.anti_skating.dial"],
    dia=18.8,
    h=h_(118.7),
    base_z=h_(114.0),
    legend="ANTI-SKATING, 0 to 7",
    manual_ref="15 Anti-skate",
)
G_(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (t3(396.5), t3(123.0)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=404.9, y=123.0),
    w=13.0,
    d=6.0,
    h=h_(139.3),
    manual_ref="14 Tonearm lever",
)
G_(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (t3(361.2), t3(129.4)),
    ["tonearm.arm_lifter.bar", "tonearm.lifter_screw"],
    dia=2.4,
    h=h_(121.0),
    curve_r_mm=36.2,
)
G_(
    "tonearm.arm_rest",
    "Arm clip, rest and lock in one",
    "arm_rest",
    (t3(378.6), t3(147.5)),
    ["tonearm.arm_rest.clip", "tonearm.rest_pin", "tonearm.rest_housing"],
    w=16.4,
    d=9.5,
    h=h_(142.0),
    manual_ref="13 Tonearm clip",
)
for n, a in (("extra_weight", -60), ("power_cord", 560), ("rca_cable", 720)):
    P.place(
        n, f"loose.{n}", est(a, "beside the deck", 0), est(100, "beside the deck", 0), 0, shown=False, note="loose in the box"
    )

# ---- printing on the top -------------------------------------------------------------------------------------------------
GREY, WHITE = "#c9c9ca", "#e6e6e7"


def say(t, x0, y0, x1, y1, src="M3", **k):
    P.print(
        "printed_text",
        [x0, y0, x1, y1],
        src,
        text=t,
        size_mm=k.pop("size_mm", round(abs(y1 - y0), 2)),
        color=k.pop("color", GREY),
        **k,
    )


def bar(x0, y0, x1, y1, w, src="M3", **k):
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
        color=k.pop("color", GREY),
        **k,
    )


say("START", 23.15, 317.83, 38.16, 321.40, level=2.3, color=WHITE)
bar(19.6, 322.69, 41.65, 322.69, 0.53, level=2.3, color=WHITE)
say("STOP", 24.30, 324.01, 36.94, 327.57, level=2.3, color=WHITE)
say("33", 63.35, 334.95, 67.35, 337.1, "B07+M3", level=2.05, color=WHITE)
say("45", 84.65, 334.95, 88.7, 337.1, "B07+M3", level=2.05, color=WHITE)
say("RESET", 380.48, 240.43, 390.79, 242.56, level=1.95, color=WHITE)
say("RANGE", 412.89, 331.95, 424.28, 334.07, level=1.95, color=WHITE)
for t, a, b in (("±8", 406.3, 410.6), ("±16", 415.68, 421.40), ("±50", 425.37, 431.71)):
    say(
        t,
        a,
        311.53,
        b,
        313.70,
        "M3+B09",
        note="above the lamps on the drawing and on every real unit; the maker's top picture shows it below them",
    )
say("TEMPO", 412.63, 172.52, 424.35, 174.65)
say("0", 397.73, 240.37, 399.69, 242.54)
bar(395.04, 191.4, 397.94, 191.4, 0.4, note="minus")
bar(394.60, 291.6, 398.23, 291.6, 0.4, note="plus")
bar(396.42, 289.8, 396.42, 293.4, 0.4, note="plus")
for a, b in ((191.0, 238.9), (243.9, 291.9)):
    bar(402.62, a, 402.62, b, 0.25, note="spine of the scale beside the slider, open round the zero lamp")
for k in range(11):
    y = round(191.38 + 10 * k, 2)
    if k != 5:
        bar(400.1 if k in (0, 10) else 401.46, y, 402.62, y, 0.25)
for k in range(21):
    y, w = round(191.38 + 5.001 * k, 2), 0.71 if k in (0, 20) else 0.35
    bar(409.44, y, 416.9, y, w, level=-0.9)
    bar(420.2, y, 427.65, y, w, level=-0.9)
P.brand([282.42, 329.04, 323.81, 333.42], "M3+W09", "maker logo")
P.brand([327.15, 329.04, 371.5, 333.42], "M3+W09", "model name VL12 as a logo")
P.brand([373.25, 329.04, 393.0, 333.42], "M3+W09", "white box with PRIME in it, maker mark")
for t, a, b in (
    ("PROFESSIONAL", 282.64, 311.63),
    ("DJ", 313.54, 317.50),
    ("TURNTABLE", 319.40, 341.61),
    ("WITH", 343.40, 352.54),
    ("TRUE", 354.43, 364.13),
    ("QUARTZ", 366.00, 381.09),
    ("LOCK", 383.05, 393.00),
):
    say(t, a, 335.43, b, 337.97, "M3+W09")
P.print(
    "printed_arc",
    [round(cx - 141.4, 2), round(cy - 141.4, 2), round(cx + 141.4, 2), round(cy + 141.4, 2)],
    "TOP+B03+H2",
    centre=[cx, cy],
    r_outer=141.4,
    arcs=[dict(a0=0, a1=360, w0=1.0, w1=1.0)],
    level=17.7,
    color="#a9a9ab",
    note="ring on the slip mat; it turns with the mat; radius against the edge of the mat 142.8, 140.8 and 140.6 in three pictures",
)
P.brand([254, 171, 315, 184], "TOP+B03", "maker logo on the slip mat; it turns with the mat", level=17.7)

# ---- printing on the power knob ------------------------------------------------------------------------------------------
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


PW = (22.84, 282.57)
LP = 21.3
box_ = lambda Q: [min(q[0] for q in Q), min(q[1] for q in Q), max(q[0] for q in Q), max(q[1] for q in Q)]
curved("OFF", 8.6, 291 - 17, 291 + 17, 2.1, LP, PW, "M3+B07")
curved("ON", 8.6, 68 - 12, 68 + 12, 2.1, LP, PW, "M3+B07")
curved("POWER", 10.9, 211, 149, 2.1, LP, PW, "M3+B07", reads="from outside")
ARC = [rad(10.6, a, PW) for a in range(-40, 43, 4)]
P.print("printed_path", box_(ARC), "M3+B07", points=ARC, line_mm=0.35, level=LP, color=WHITE, note="arc from OFF to ON")
for a, d in ((-46, 1), (46, -1)):
    Q = [rad(10.6, a, PW), rad(11.4, a + 9 * d, PW), rad(9.8, a + 9 * d, PW)]
    P.print("printed_icon", box_(Q), "M3+B07", icon="arrow head", outline=Q, level=LP, color=WHITE)

# ---- printing on the tonearm base ----------------------------------------------------------------------------------------
PV = (px, py)
for m in range(7):
    a = 162.0 - 36.0 * m
    b, e = rad(45.6, a, PV), rad(52.6, a, PV)
    bar(*b, *e, 0.9, "TOP+W12", level=1.0)
    curved(str(m), 56.4, round(a + 1.3, 1), round(a - 1.3, 1), 2.6, 1.0, PV, "TOP+W12", reads="from outside", color=GREY)
    for j in range(1, 4):
        if m < 6:
            b, e = rad(45.6, a - 9 * j, PV), rad(49.6, a - 9 * j, PV)
            bar(*b, *e, 0.7, "TOP+W12", level=1.0)
curved("HEIGHT ADJ.", 54.9, 153.5, 134.5, 2.3, 1.0, PV, "TOP+W12", reads="from outside", color=GREY)
curved("mm", 56.2, 302.0, 298.0, 2.0, 1.0, PV, "TOP+W12", reads="from outside", color=GREY)
say(
    "LOCK",
    402.6,
    86.0,
    411.4,
    90.2,
    "PBASE+B12",
    level=h_(106.0),
    size_mm=2.2,
    rotation_deg=25,
    note="turned 25 degrees clockwise",
    color=WHITE,
)
LA = [rad(9.6, a, (HX, HY)) for a in range(10, 90, 8)]
P.print("printed_path", box_(LA), "PBASE+W12", points=LA, line_mm=0.8, level=h_(106.0), color=WHITE, note="direction of LOCK")
Q = [rad(9.6, 100, (HX, HY)), rad(10.8, 84, (HX, HY)), rad(8.4, 84, (HX, HY))]
P.print("printed_icon", box_(Q), "PBASE+W12", icon="arrow head", outline=Q, level=h_(106.0), color=WHITE)
SK = (412.38, 109.83)
A0 = 281.0
LV_ = h_(118.7)  # where the 0 of the ANTI-SKATING dial stands, degrees from the rear edge
for k in range(29):
    a = A0 - 6.6 * k
    b, e = rad(7.5, a, SK), rad(5.9 if k % 4 == 0 else 6.5, a, SK)
    bar(*b, *e, 0.4 if k % 4 == 0 else 0.28, "PBASE+B12", level=LV_, color=WHITE)
for k in range(8):
    q = A0 - 26.4 * k
    curved(str(k), 4.8, round(q + 7, 1), round(q - 7, 1), 1.35, LV_, SK, "PBASE+B12", reads="from outside")
curved("ANTI-SKATING", 5.5, round(A0 + 10, 1), round(A0 + 165, 1), 1.5, LV_, SK, "PBASE+B12")


# ---- printing on the side panels: upright faces 34 behind the side walls ---------------------------------------------------
class Wall(_kit.Plane):
    """an upright face; side -1 looks to the left (u runs toward the player), side 1 looks to the right (u runs to the rear); v down"""

    def __init__(s, at, size, what, side):
        _kit.Plane.__init__(s, at, 90, size, what)
        s.side = side

    def spot(s, u, v, h=0.0):
        return s.x + s.side * h, s.y - s.side * u, s.z - v

    def frame(s):
        return dict(
            what=s.what,
            origin_mm=[round(float(v), 2) for v in (s.x, s.y, s.z)],
            u_axis=[0, -s.side, 0],
            v_axis=[0, 0, -1],
            normal=[s.side, 0, 0],
            tilt_deg=90,
            size_uv_mm=[round(float(v), 2) for v in s.size],
        )


ZT = 46.5
WALLS = dict(left=(-1, 119.0, XL - 0.05), right=(1, 236.1, XR + 0.05))
for f, (s, y0, x) in WALLS.items():
    P.planes[f"{f}_panel"] = Wall((x, y0, ZT), (117.1, 28.2), f"the panel in the {f} side, upright", s)
    P.leans[f"{f}_panel"] = dict(P.planes[f"{f}_panel"].frame(), c="photo", src="S177+S453", tol=0.5)


def panel(f, kind, y0, y1, z0, z1, src="M5+B05", points=None, **k):
    """y0 < y1, z0 < z1 above the desk"""
    s, o, _ = WALLS[f]
    u = lambda y: round((o - y) * s, 2)
    uu = sorted((u(y0), u(y1)))
    more = dict(points_uv=[[u(a), round(ZT - b, 2)] for a, b in points]) if points else {}
    P.print(
        kind,
        None,
        src,
        face=f,
        on=f"{f}_panel",
        uv=[uu[0], round(ZT - z1, 2), uu[1], round(ZT - z0, 2)],
        color=k.pop("color", "#dededf"),
        **more,
        **k,
    )
    q = P.prints[f][-1]
    q["rect"] = [round(y0, 2), round(z0, 2), round(y1, 2), round(z1, 2)]
    if points:
        q["points"] = [[round(a, 2), round(b, 2)] for a, b in points]


def words(f, L, src, **k):
    for t, y0, y1, z0, z1 in L:
        panel(f, "printed_text", y0, y1, z0, z1, src, text=t, size_mm=round(z1 - z0, 2), **k)


def field(f, y0, y1, z0, z1, src):
    panel(
        f,
        "printed_line",
        y0,
        y1,
        z0,
        z1,
        src,
        points=[[y0, (z0 + z1) / 2], [y1, (z0 + z1) / 2]],
        line_mm=round(z1 - z0, 2),
        note="white field with rounded corners under the dark word",
    )


for t, y0, y1 in (("TORQUE", 140.39, 154.43), ("COLOR", 169.72, 182.50), ("BRIGHTNESS", 190.30, 211.36)):
    field("left", y0, y1, 19.21, 22.04, "M5+B05")
    words("left", [(t, y0 + 1.1, y1 - 1.1, 19.65, 21.6)], "M5+B05", color="#151516")
words(
    "left",
    [
        ("LO", 140.91, 144.02, 23.4, 25.0),
        ("HI", 151.11, 153.31, 23.4, 25.0),
        ("PLATTER RING", 167.66, 184.13, 23.4, 25.0),
        ("OFF", 192.40, 197.12, 23.4, 25.0),
        ("MAX", 204.78, 210.20, 23.4, 25.0),
    ],
    "M5+B05",
)
for a in (145.4, 149.4, 199.1, 201.1, 203.1):
    panel("left", "printed_dots", a - 0.4, a + 0.4, 23.8, 24.6, "M5+B05", points=[[a, 24.2]], dot_mm=0.75)
D11 = [
    [round(176.0 + 7.6 * math.sin(math.radians(a)), 2), round(33.5 + 7.6 * math.cos(math.radians(a)), 2)]
    for a in range(-125, 126, 25)
]
panel("left", "printed_dots", 168.0, 184.0, 28.8, 41.5, "M5+B05", points=D11, dot_mm=0.65, note="11 dots round the COLOR knob")
for t, y0 in (("R", 225.84), ("L", 190.39)):
    field("right", y0, y0 + 4.39, 35.0, 39.4, "M5+S453")
    words("right", [(t, y0 + 1.2, y0 + 3.2, 35.9, 38.5)], "M5+S453", color="#151516")
words(
    "right",
    [
        ("PHONO OUT", 201.70, 219.22, 21.9, 23.77),
        ("GND", 183.40, 190.67, 21.73, 23.86),
        ("AC IN", 158.56, 167.45, 42.3, 44.4),
        ("100V-240V", 156.48, 169.07, 40.13, 41.74),
        ("~50/60Hz", 157.41, 166.71, 37.5, 39.1),
        ("65W", 160.97, 165.98, 34.9, 36.5),
    ],
    "M5+S453",
)
C_ = [
    [round(167.05 + 2.2 * math.sin(math.radians(a)), 2), round(29.6 + 2.2 * math.cos(math.radians(a)), 2)]
    for a in range(0, 361, 20)
]
panel("right", "printed_path", 164.7, 169.4, 27.25, 31.95, "M5+S453", points=C_, line_mm=0.3, note="circle of the earth sign")
for a, b in (
    ((167.05, 31.2), (167.05, 29.7)),
    ((165.6, 29.7), (168.5, 29.7)),
    ((166.05, 28.9), (168.05, 28.9)),
    ((166.6, 28.15), (167.5, 28.15)),
):
    panel(
        "right",
        "printed_line",
        min(a[0], b[0]) - 0.15,
        max(a[0], b[0]) + 0.15,
        min(a[1], b[1]) - 0.15,
        max(a[1], b[1]) + 0.15,
        "M5+S453",
        points=[a, b],
        line_mm=0.3,
        note="earth sign",
    )

# ---- maker names on the walls: left blank ----------------------------------------------------------------------------------
P.brand([153.7, 72.0, 291.5, 82.0], "B04", "maker name, white; on another unit it stands 7.7 further to the right", face="front")
P.brand([152.9, 71.5, 290.7, 81.5], "TB+TB2", "maker name, white; middle of two units that differ by 2.7", face="rear")
P.brand([108.5, 69.1, 245.8, 78.8], "M5+S177", "maker name, silver grey", face="left")
P.brand([86.7, 67.4, 272.3, 81.2], "M5+S453", "maker name, larger than on the left side", face="right")

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for key, file, name, note in (
    ("H2", "work/cam-hero2.json", "H2", "the maker's three-quarter picture"),
    (
        "B03",
        "work/cam-b03.json",
        "B03 photo",
        "real photo from high in front, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 797.4 + 4807.1 a (1 + 0.2605 (a a + b b)), y = 528.6 + 4807.1 b (1 + 0.2605 (a a + b b)), with a = (u - w/2) / 4807.1, b = (v - h/2) / 4807.1",
    ),
    (
        "B14",
        "work/cam-b14.json",
        "B14 photo",
        "real photo without the platter, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 757.9 + 2816.5 a (1 + 0.1393 (a a + b b)), y = 541.8 + 2816.5 b (1 + 0.1393 (a a + b b)), with a = (u - w/2) / 2816.5, b = (v - h/2) / 2816.5",
    ),
    (
        "B04",
        "work/cam-bf.json",
        "B04 photo",
        "real photo of the front, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 812.3 + 1846.6 a (1 + -0.0845 (a a + b b)), y = 294.0 + 1846.6 b (1 + -0.0845 (a a + b b)), with a = (u - w/2) / 1846.6, b = (v - h/2) / 1846.6",
    ),
    (
        "TB",
        "work/cam-tb.json",
        "TB photo",
        "real photo of the rear, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 655.2 + 1873.8 a (1 + -0.0226 (a a + b b)), y = 352.3 + 1873.8 b (1 + -0.0226 (a a + b b)), with a = (u - w/2) / 1873.8, b = (v - h/2) / 1873.8",
    ),
    (
        "TB2",
        "work/cam-tb2.json",
        "TB2 photo",
        "real photo of the rear of a second unit, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 683.0 + 1540.9 a (1 + -0.0628 (a a + b b)), y = 300.9 + 1540.9 b (1 + -0.0628 (a a + b b)), with a = (u - w/2) / 1540.9, b = (v - h/2) / 1540.9",
    ),
    (
        "TF",
        "work/cam-tf.json",
        "TF photo",
        "real photo of the front, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 635.3 + 1804.7 a (1 + -0.0524 (a a + b b)), y = 320.1 + 1804.7 b (1 + -0.0524 (a a + b b)), with a = (u - w/2) / 1804.7, b = (v - h/2) / 1804.7",
    ),
    (
        "TR",
        "work/cam-tr.json",
        "TR photo",
        "real photo from the front right, lens curve taken out first: a picture point (u, v) of this camera is found in the file at x = 627.6 + 1706.8 a (1 + -0.0515 (a a + b b)), y = 324.3 + 1706.8 b (1 + -0.0515 (a a + b b)), with a = (u - w/2) / 1706.8, b = (v - h/2) / 1706.8",
    ),
):
    if os.path.exists(f"{P.raw}/{file}"):
        P.camera_file(key, file, name, note)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", "laid over the maker's straight picture")

# ---- spare parts ---------------------------------------------------------------------------------------------------------
SP = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-pro-vl12-prime-spare-parts/"
for parts, n, key, t in (
    ("tempo_cap", "PT0710631203", "PCAP", "the cap with its black line"),
    (["target_light"], "TWMT32203380401", "PLIGHT", "the light with its plug, in black chrome"),
    (["counterweight", "pressure_ring", "weight_band"], "TWMT36016030601", "PWEIGHT", "the weight with its scale ring"),
    (
        ["arm_tube", "arm_body", "rear_shaft", "gimbal", "arm_bracket", "locking_nut", "bearing_dome", "ring_nut"],
        "PA1505200E",
        "PARM",
        "the arm with gimbal, bracket and lock nut",
    ),
    ("tempo_plate", "VRS103610009", "PSLIDER", "the slider that sits under the plate"),
    (["motor_rotor", "motor_hub"], "MD993YAH01", "PMOTOR", "the whole motor"),
    (
        ["arm_base", "arm_deck", "rest_housing", "antiskate_dial", "height_lock", "lifter_bar", "lifter_lever"],
        "TWPT35011260101",
        "PBASE",
        "the tonearm base from above",
    ),
    (["headshell", "shell_plug", "lead_wires"], "TWMT35003100401", "PSHELL", "the headshell from above"),
    (["arm_rest", "rest_pin"], "PT3203610", "PCLIP", "the arm clip with its pin"),
    (["foot", "foot_pad"], "TWPT07306050401", "PFOOT", "the foot from below and from the side"),
):
    P.spare(parts, n, P.src[key]["url"], SP, t)

P.gaps = [
    "No picture from straight below could be found (looked at denondj.com, bonedo.de, djworx.com, digitaldjtips.com, tmraudio.com, skyfiaudio.com, korn.eu, stereoindex, sonovente.com, instrumentalparts.com): the plan of the bottom, its screws, vents and labels are not described; its side outline and the two ledges are measured.",
    "Places that turned the tools away and would have helped: thomann, sweetwater, guitarcenter, adorama, zzounds, musicstore.de, galaxus.",
    "The strobe light in the power knob is seen only in the maker's three-quarter picture (a lit field in glare) and by its lip at the foot in real photos: its upper end is an estimate, its far end is taken by symmetry.",
    "Heights inside the platter well come from one photo (good to about 1.5); heights on the underside of the platter are estimates.",
    "The user guide draws the platter with a height of 150 mm for the whole unit; the drawings give 148.5 to 149.5 to the screw of the arm bracket.",
    "The maker's top picture shows cross-recessed screws and puts the words +-8, +-16, +-50 below their lamps. The drawing and all real photos show them above the lamps, and the photos show six-sided sockets: the packet follows the real units.",
    "The maker shows a cartridge in some pictures; it is not in the box and is left out. The headshell is modelled empty.",
    "Estimates because no picture shows them: thickness of plates, depth of the frames round the keys, height of the speed keys, rib counts of ring, dial and cap, hidden ends of screws, length of the loose cables, colour of the lamps.",
    "Nothing inside the case is described: no service manual was found on line.",
]
P.brief = dict(
    summary="Direct drive turntable with a brushed black top, a hull-shaped lower case on four metal feet, a ring of coloured light round the platter, a chrome S-shaped tonearm in a silver bracket and 180 finger grooves in the platter instead of strobe dots. No dust cover.",
    start_from="The NTX1000 packet: same maker group, the same tonearm layout, height ring, LOCK lever, ANTI-SKATING dial and power knob. The PLX-500 packet for the start and speed keys. Every size here is this unit's own.",
    new_shapes=[
        "Lower case: a hull with one straight slope of 22.5 degrees to front and rear, a ledge under each side wall and an upright panel 34 behind it; four cones carry the feet.",
        "Platter: hollow lower flank, straight 42 degree cone, 180 straight grooves that run out in the flank.",
        "Light ring: a white ring under the platter edge, seen through the gap between platter and top plate.",
        "Start key: a 34 mm square with a pale lit edge and a spun black face; speed, RESET and RANGE keys are small ones of the same kind.",
        "Power knob: chrome sleeve whose upper edge falls in an S to the front left; the ribbed black cap is turned there.",
        "Arm clip in one piece: seat, wall and hook, turning on a pin.",
        "Tonearm: closed upright gimbal frame with chrome bearings, leaning bracket post in a box, chrome arm body with a box-shaped lower half.",
        "Target light: chrome post with a flat recess and a ball lens, plugged in like an RCA plug.",
        "Tempo slider cap: silver saddle, 13 high, black line.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal: the stylus is 238 mm from the pivot (published).",
    "The ribbed cap turns from OFF to ON inside the chrome sleeve; its printing turns with it.",
    "Turning the height ring lifts base, arm and weight together by up to 6 mm; the LOCK lever holds it.",
    "The light ring takes any colour (COLOR knob on the left side) in three steps of brightness, OFF, middle, MAX.",
    "START/STOP, the chosen speed and RANGE light up at their edges.",
    "The arm clip turns on its pin: one way the arm lies loose in it, the other way it is held.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
