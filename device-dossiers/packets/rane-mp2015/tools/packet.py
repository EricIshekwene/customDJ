"""RANE MP2015, 4 channel rotary mixer with a submix (2015).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/rane-mp2015)
Places and printing come from the maker's vector drawings (manual p.1, p.8, p.24), checked on the maker's straight photos (top: 223
printed dots, 0.07 mm rms). The drawing has 304.8 mm for the steel case; every x here = drawing x + 13.95, because the real wooden
sides are thicker than drawn. The shifted drawings are raw/work/*D.json (made by raw/work/shiftx.py)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "rane-mp2015"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0
OX = 13.95

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN = "manual/mp2015_manual.pdf"
for k, n, t, tol in (
    ("M1", 1, "top in colour with its printing, vector drawing (maker CAD), true to scale", 0.1),
    ("M7", 7, "top as line drawing (maker CAD)", 0.1),
    ("M8", 8, "rear wall with its printing, vector drawing (maker CAD)", 0.2),
    ("M24", 24, "top with rack ears and front view with dimensions (maker CAD)", 0.15),
):
    P.source(k, MAN, page=n, title=f"Manual p.{n}: {t}", tag="drw", tol=tol)
P.source("SPEC", MAN, page=23, title="Manual p.23: dimensions, weight and power")
for k, n, t in (
    ("M9", 9, "inputs and channel controls"),
    ("M10", 10, "EQ, filter, mix, cue"),
    ("M11", 11, "submix, isolator, FX loop"),
    ("M12", 12, "mic, session, phones"),
    ("M13", 13, "level lights, MIDI"),
    ("M18", 18, "MIDI map"),
):
    P.source(k, MAN, page=n, title=f"Manual p.{n}: {t}")
PIC = dict(
    TOP=("musicismysanctuary_mp2015_flat.jpg", "maker photo from straight above, 8.6 px per mm"),
    HERO=("cdm_mp2015_left.jpg", "maker photo from the front right: right side, front, top, 3000 px"),
    HERO2=("bigcommerce_mp2015_right__56962.1774125344.jpg", "maker photo from the front left: left side, front, top"),
    FRONT=("cdm_mp2015_front.jpg", "maker photo of the front, straight on, 4524 px"),
    REAR=("cdm_mp2015_rear.jpg", "maker photo of the rear, straight on, 3000 px, print version MADE IN U.S.A."),
    REAR2=("djworx_rane-mp2015-review-13.jpg", "djworx test unit from behind, print version with approval marks"),
    D1=("djworx_rane-mp2015-review-1.jpg", "djworx test unit: rear"),
    D2=("djworx_rane-mp2015-review-2.jpg", "djworx test unit: left side straight on"),
    D3=("djworx_rane-mp2015-review-3.jpg", "djworx test unit: front"),
    D5=("djworx_rane-mp2015-review-5.jpg", "djworx test unit from above"),
    D6=("djworx_rane-mp2015-review-6.jpg", "djworx test unit: right side straight on"),
    D8=("djworx_rane-mp2015-review-8.jpg", "djworx: wooden side close up"),
    D9=("djworx_rane-mp2015-review-9.jpg", "djworx: slots and engraving close up"),
    D11=("djworx_rane-mp2015-review-11.jpg", "djworx: both wooden sides taken off, their screws, the bare steel end with vents"),
    D16=("djworx_rane-mp2015-review-16.jpg", "djworx: from the front, lights on"),
    D19=("djworx_rane-mp2015-review-19.jpg", "djworx: filter toggle switch very close"),
    D20=("djworx_rane-mp2015-review-20.jpg", "djworx: filter knob, toggles and lit key close up"),
    D22=("djworx_rane-mp2015-review-22.jpg", "djworx: a level column lit, knobs close up"),
    D26=("djworx_rane-mp2015-review-26.jpg", "djworx: main level lights"),
    D32=("djworx_rane-mp2015-review-32.jpg", "djworx: FX loop sockets close up"),
    D33=("djworx_rane-mp2015-review-33.jpg", "djworx: rear sockets close up"),
    D34=("djworx_rane-mp2015-review-34.jpg", "djworx: ground posts and USB close up"),
    D35=("djworx_rane-mp2015-review-35.jpg", "djworx: front close up"),
    D43=("djworx_rane-mp2015-review-43.jpg", "djworx: a knob taken off, pot shaft with nut and washer"),
    B73=("bonedo_rane_mp2015_IMG_6173.jpg", "bonedo test unit: rear"),
    B71=("bonedo_rane_mp2015_IMG_6171.jpg", "bonedo test unit: front"),
    B68=("bonedo_rane_mp2015_IMG_6168_neu-1001968.jpg", "bonedo: what is in the box"),
)
for k, (f, t) in PIC.items():
    P.source(k, "photo/" + f, title=t[0].upper() + t[1:])
IMG = {}
for q in json.load(open(f"{RAW}/sources.json")):
    IMG[q["file"].split("/")[-1]] = q["url"]
SPARE = {
    "14780": ("bigcommerce_14780-R__36165.1676993280.png", "KNOB 0.93 in, black with aluminium top"),
    "14779": ("bigcommerce_medium-knob-rane-mp2015-etc-others-2__86245.1544684716.jpg", "medium knob, black with aluminium top"),
    "14778": ("bigcommerce_14778__23985.1550571899.jpg", "small knob, black with aluminium top"),
    "14809": ("bigcommerce_14809__85148.1678290124.png", "source knob, black with aluminium top"),
    "22112": ("bigcommerce_switch-push-1p1t-mom-4v-20ma-vert-grn-led-rane-2__65", "SWITCH PUSH 1P1T MOM VERT, green LED"),
    "22113": ("bigcommerce_switch-push-1p1t-mom-4v-20ma-vert-yel-led-rane-2__36", "SWITCH PUSH 1P1T MOM VERT, yellow LED"),
    "19208": ("bigcommerce_ground-post-nut-hub-screw-assy-rane-9__32292.1544684", "GROUND POST: nut, hub, screw"),
    "12058": ("bigcommerce_rca-jack-rane-mixer-2__24985.1544684696.png", "RCA jack block, 2 x 2"),
    "17540": ("bigcommerce_rubber-foot-stand-rane-part-7__21746.1544684749.jpg", "rubber foot"),
    "20259": ("bigcommerce_screw-m-m3x5mm-pfh-uc-bz-rane-7__42107.1544684775.jp", "SCREW M3x5mm PFH UC BZ"),
    "21996": ("bigcommerce_21996__04597.1550572967.jpg", "rotary pot"),
    "1943": ("bigcommerce_1943__13680.1678290064.png", "slide switch"),
    "22585": ("bigcommerce_22585__52740.1678290012.png", "wooden side panel"),
    "22586": ("bigcommerce_22586__39255.1678289922.png", "wooden side panel, the other end"),
}
for n, (f, t) in SPARE.items():
    f = next(x for x in IMG if x.startswith(f))
    SPARE[n] = (f, t)
    P.source("P" + n, "photo/" + f, title=f"Spare part {n}: {t}")
T, RR, FF = P.drawing("work/topcD.json", "M1"), P.drawing("work/rearD.json", "M8"), P.drawing("work/frontD.json", "M24")
m1 = lambda v, what="", tol=0.1: drw(v, "M1", what, tol)
m24 = lambda v, what="", tol=0.15: drw(v, "M24", what, tol)
r8 = lambda v, what="", tol=0.2: drw(v, "M8", what, tol)
top = lambda v, what="", tol=0.2: photo(v, "TOP", what, tol)
rear = lambda v, what="", tol=0.2: photo(v, "REAR", what, tol)
front = lambda v, what="", tol=0.3: photo(v, "FRONT", what, tol)
X = lambda v, what="", tol=0.1: m1(R2(v + OX), what, tol)  # drawing x of the top -> device x
RX = lambda v, what="middle", tol=0.2: r8(R2(v + OX), what, tol)
FX = lambda v, what="middle", tol=0.3: m24(R2(v + OX), what, tol)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(332.7, "SPEC", "13.1 in with the wooden sides; the rear photo gives 332.9 to 333.4", 0.8), pub(
    355.6, "SPEC", "14 in; the drawing gives the same"
)
FOOT, H = m24(6.35, "foot, 1/4 in"), m24(87.88, "printed face: case bottom 6.35, tray to 85.725, steel panel to 87.63, film 0.25")
CW, CD, CH = (
    m24(304.8, "12 in without the wood"),
    m24(355.6, "tray, level with the panel"),
    m24(79.375, "case bottom to the top of the folds"),
)
Y0, Y1 = 0.0, 355.6
CX, CY = R2(OX + 152.4), 177.8
WOODT = rear(13.5, "thickness of the wood; the drawing has 12.7", 0.35)
WGAP = rear(0.45, "gap between wood and steel", 0.3)
P.identity = dict(
    brand="RANE",
    model="MP2015",
    maker="Rane Corporation (now part of inMusic)",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(2015, "M1", "manual of 2015, shown at NAMM in January 2015; not 2014 as in the list"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel rotary mixer"; never as the maker\'s product.',
    colours=["black steel with brown wooden sides"],
    editions=[
        "Rear printing 1: MADE IN U.S.A.  RANE CORP., no approval marks (maker photos).",
        "Rear printing 2: RANE CORPORATION with CSA, CE, bin and RCM marks (manual p.8, djworx and bonedo test units).",
        "Colour of the wood differs from unit to unit: red brown on the maker photos, light walnut brown on the djworx unit.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m1(0.8, "corner of the panel", 0.3),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=pub(332.7, "SPEC", "13.1 in; the same line says 33.3 cm"),
        depth_mm=pub(355.6, "SPEC", "14 in"),
        height_mm=pub(109.2, "SPEC", "4.3 in with knobs; the same line says 8.3 cm, which is wrong"),
        weight_kg=pub(5.8, "SPEC", "12.7 lb"),
    ),
    measured=dict(
        case_width_mm=CW,
        case_depth_mm=CD,
        case_bottom_above_desk_mm=FOOT,
        case_top_above_desk_mm=m24(85.725, "top of the folds, underside of the steel panel"),
        overall_height_mm=m24(109.66, "desk to the top of the big knobs"),
        overhang=dict(
            left=R2(OX),
            right=R2(OX),
            rear=0,
            front=0,
            note="the wooden sides stand outside the steel case on both sides; front and rear are level",
        ),
        panel_stack=dict(steel=m24(1.905, "0.075 in, z 85.725 to 87.63"), film=m24(0.25, "z 87.63 to 87.88", 0.1)),
    ),
    feet=dict(
        count=4,
        dia_mm=12.7,
        centres_mm=[[52.05, 38.1], [280.65, 38.1], [52.05, 317.5], [280.65, 317.5]],
        note="x from the front drawing; y from the rear and front photos (parallax), rounded to 1.5 in",
    ),
    engine=dict(
        body_color="#222224",
        face_color="#222224",
        top_color="#262628",
        legend_color="#d4d6d5",
        legend_dim_color="#7c8180",
        top_roughness=0.7,
        top_metalness=0.0,
    ),
    seams=[],
)
P.materials = [
    dict(
        part="printed film",
        material="printed film on 0.075 in steel",
        finish="matt, fine grain that sparkles a little in hard light; white and grey printing",
        color="#262628",
        src="TOP",
    ),
    dict(
        part="case, front and rear wall",
        material="1.22 mm steel, painted",
        finish="fine black texture paint, dull",
        color="#222224",
        src="D34",
    ),
    dict(
        part="sides",
        material="solid wood, stained, thin satin lacquer",
        finish="open grain, grain runs front to rear",
        color="#6b3d22",
        src="HERO",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 20 W, inlet with switch",
    weight_kg=5.8,
    shipping_weight_kg=7,
    usb="two USB 2.0 ports, two computers at once",
    mount="optional steel ears for a 19 in rack in place of the wood (manual p.24)",
    faders="none: all levels are rotary",
)
P.io = [
    dict(panel="rear", what="MAIN, XLR male, balanced", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="EXTERNAL FX LOOP send and return, RCA", count=4),
    dict(panel="rear", what="PHONO - CD inputs I to IV, RCA", count=8),
    dict(panel="rear", what="S/PDIF inputs 1 to 4, RCA orange", count=4),
    dict(panel="rear", what="SESSION in and out, RCA", count=4),
    dict(panel="rear", what="SESSION S/PDIF in and out, RCA orange", count=2),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="MIC, XLR and 1/4 in combination socket", count=1),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="slide switches: PH-CD-SP four times, LINE-S/PDIF, LINE-MIC-+48", count=6),
    dict(panel="rear", what="push switch -10 / +4", count=1),
    dict(panel="rear", what="USB type B with a light", count=2),
    dict(panel="rear", what="power inlet with switch", count=1),
    dict(panel="front", what="PHONES 1/4 in", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="top", what="PHONES 1/4 in", count=1),
]

# ---- shapes ----------------------------------------------------------------------------------------------------------------
sind, cosd = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))


def arc(cx, cy, r, a0, a1, n=8):
    return [[R2(cx + r * cosd(a0 + (a1 - a0) * i / n)), R2(cy + r * sind(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def cuthex(flats, corners, turn=0):
    f, c = flats / 2, corners / 2
    a = math.degrees(math.acos(f / c))
    q = []
    for i in range(6):
        q += [[R2(c * sind(60 * i + b + turn)), R2(c * cosd(60 * i + b + turn))] for b in (-a, a)] + [
            [R2(c * sind(60 * i + b + turn)), R2(c * cosd(60 * i + b + turn))]
            for b in (a + (60 - 2 * a) * t for t in (1 / 3, 2 / 3))
        ]
    return q


def ribbed(r, n, deep=0.4, gap=0.42):
    """round outline with n grooves: gap = share of the pitch that the groove takes"""
    q = []
    p = 360 / n
    for i in range(n):
        q += [
            [R2(rr * sind(i * p + a)), R2(-rr * cosd(i * p + a))]
            for a, rr in (
                (-p * (1 - gap) / 2, r),
                (0, r),
                (p * (1 - gap) / 2, r),
                (p * (1 - gap) / 2 + p * gap * 0.25, r - deep),
                (p / 2 + p * gap * 0.25, r - deep),
            )
        ]
    return q


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]
CH5 = (31.75, 78.74, 125.73, 172.72, 224.79)
ROM = ("I", "II", "III", "IV")
LARGE = [
    ("iso.low", 31.75, 27.94, "isolator", "Isolator low", "LOW", "p.11"),
    ("iso.mid", 102.24, 27.94, "isolator", "Isolator mid", "MID", "p.11"),
    ("iso.high", 172.72, 27.94, "isolator", "Isolator high", "HIGH", "p.11"),
    ("main.level", 269.24, 27.94, "main", "Main level", "MAIN", "p.12"),
] + [
    (
        f"ch{i + 1}.mix" if i < 4 else "submix.mix",
        x,
        312.42,
        f"channel {i + 1}" if i < 4 else "submix",
        f"Channel {i + 1} mix level" if i < 4 else "Submix level",
        "MIX",
        "p.10",
    )
    for i, x in enumerate(CH5)
]
MED = (
    [(f"ch{i + 1}.gain", x, 114.3, f"channel {i + 1}", f"Channel {i + 1} gain", "GAIN", "p.9") for i, x in enumerate(CH5[:4])]
    + [
        (
            (f"ch{i + 1}" if i < 4 else "submix") + "." + b.lower(),
            x,
            y,
            f"channel {i + 1}" if i < 4 else "submix",
            (f"Channel {i + 1} " if i < 4 else "Submix ") + n,
            b,
            "p.10",
        )
        for i, x in enumerate(CH5)
        for b, y, n in (("HIGH", 151.13, "high"), ("MID", 186.69, "mid"), ("LOW", 222.25, "low"), ("FILTER", 266.7, "filter"))
    ]
    + [
        ("booth.level", 269.24, 67.31, "booth", "Booth level", "BOOTH", "p.12"),
        ("phones.level", 274.32, 297.18, "phones", "Headphone level", "LEVEL", "p.12"),
    ]
)
SMALL = [
    ("iso.crossover_low", 66.98, 39.37, "isolator", "Low to mid crossover", "CROSSOVER", "p.11"),
    ("iso.crossover_high", 137.46, 39.37, "isolator", "Mid to high crossover", "CROSSOVER", "p.11"),
    ("fx.dry_wet", 229.235, 119.38, "fx loop", "FX dry to wet", "DRY WET", "p.11"),
    ("session.in", 274.32, 119.38, "session", "Session in level", "SESSION IN", "p.12"),
    ("session.out", 274.32, 151.13, "session", "Session out level", "SESSION OUT", "p.12"),
    ("mic.gain", 274.32, 191.77, "mic", "Mic gain", "GAIN", "p.12"),
    ("mic.tone", 274.32, 220.98, "mic", "Mic tone", "TONE", "p.12"),
    ("submix.resonance", 242.57, 243.84, "submix", "Filter resonance", "RESONANCE", "p.11"),
    ("phones.pan", 274.32, 261.62, "phones", "Cue to mix pan", "PAN", "p.12"),
]
SRC = [
    (f"ch{i + 1}.source", x, 76.2, f"channel {i + 1}", f"Channel {i + 1} source", "SOURCE", "p.9") for i, x in enumerate(CH5[:4])
]
G, B, A = "#3fe03a", "#3a6bff", "#ffb02e"
KEYS = (
    [("iso.active", 198.12, 39.37, G, "isolator", "Isolator active", "ACTIVE", "p.11")]
    + [
        (f"ch{i + 1}.sub", x, 85.09, B, f"channel {i + 1}", f"Channel {i + 1} to submix", "SUB", "p.10")
        for i, x in enumerate((52.07, 99.06, 146.05, 193.04))
    ]
    + [
        ("fx.on", 242.57, 104.14, G, "fx loop", "FX loop on", "FX ON", "p.11"),
        ("session.sub", 288.29, 104.14, B, "session", "Session in to submix", "SUB", "p.12"),
        ("mic.duck", 288.29, 175.01, A, "mic", "Mic duck", "DUCK", "p.12"),
        ("phones.split", 288.29, 246.38, A, "phones", "Split cue", "SPLIT", "p.12"),
    ]
    + [
        (
            (f"ch{i + 1}" if i < 4 else "submix") + ".filter_on",
            x,
            284.48,
            G,
            f"channel {i + 1}" if i < 4 else "submix",
            (f"Channel {i + 1}" if i < 4 else "Submix") + " filter on",
            "FILTER",
            "p.10",
        )
        for i, x in enumerate((52.07, 99.06, 146.05, 193.04, 245.11))
    ]
    + [
        (
            (f"ch{i + 1}" if i < 4 else "submix") + ".cue",
            x,
            330.2,
            A,
            f"channel {i + 1}" if i < 4 else "submix",
            (f"Channel {i + 1}" if i < 4 else "Submix") + " cue",
            "CUE",
            "p.10",
        )
        for i, x in enumerate((52.07, 99.06, 146.05, 193.04, 245.11))
    ]
)
TOG = [
    (
        (f"ch{i + 1}" if i < 4 else "submix") + ".filter_type",
        x,
        250.44,
        f"channel {i + 1}" if i < 4 else "submix",
        (f"Channel {i + 1}" if i < 4 else "Submix") + " filter type",
        "HP / L-H / LP",
        3,
        "p.10",
    )
    for i, x in enumerate((15.24, 62.23, 109.22, 156.21, 208.28))
] + [
    ("fx.main_sub", 215.65, 104.14, "fx loop", "FX loop on main or submix", "MAIN / SUB", 2, "p.11"),
    ("session.usb_aux", 259.84, 104.14, "session", "Session in from USB or AUX", "AUX", 2, "p.12"),
    ("mic.on", 259.84, 175.01, "mic", "Mic on or off", "MIC / OFF", 2, "p.12"),
]
SCREWS = [
    (5.59, 76.71),
    (52.07, 72.34),
    (193.04, 72.34),
    (5.59, 191.01),
    (69.85, 168.86),
    (217.17, 168.86),
    (5.59, 305.31),
    (299.21, 76.71),
    (299.21, 191.01),
    (299.21, 305.31),
    (35.56, 5.59),
    (149.86, 5.59),
    (264.16, 5.59),
    (35.56, 349.61),
    (52.07, 308.56),
    (245.11, 308.56),
    (149.86, 349.61),
    (264.16, 349.61),
]
METER = [
    (f"ch{i + 1}.meter", x, 151.13, f"channel {i + 1}", f"Channel {i + 1} level")
    for i, x in enumerate((49.53, 96.52, 143.51, 190.5))
] + [
    ("submix.meter", 242.57, 151.13, "submix", "Submix level"),
    ("main.meter_l", 220.6, 13.72, "main", "Main level, left"),
    ("main.meter_r", 237.87, 13.72, "main", "Main level, right"),
]
PJ = (271.78, 331.47)


def holes(screw):
    c = lambda x, y, d, n=28: circle(x + OX, y, d, n)
    b = lambda x, y, w, d, r: rrect(x + OX - w / 2, y - d / 2, x + OX + w / 2, y + d / 2, r)
    return (
        [c(q[1], q[2], 9.7) for q in LARGE + MED + SMALL + SRC]
        + [b(k[1], k[2], 9.32, 9.32, 0.15) for k in KEYS]
        + [c(t[1], t[2], 7.24) for t in TOG]
        + [b(x, y + 5.08 * i, 5.46, 2.54, 0.1) for _, x, y, _, _ in METER for i in range(16)]
        + [c(x, y, screw) for x, y in SCREWS]
        + [c(PJ[0], PJ[1], 9.8)]
    )


# ---- case ------------------------------------------------------------------------------------------------------------------
hw, hd, ch, ro, ri, st, fl = 152.4, 177.8, 79.375, 1.82, 0.61, 1.22, 12.7
SH = est(
    1.22, "sheet 0.048 in: published for the TTM57mkII, whose tray has the same folds; the front photo shows 1.1 to 1.3", 0.2
)
U = (
    [[R2(-hw + fl), ch]]
    + arc(-hw + ro, ch - ro, ro, 90, 180, 6)
    + arc(-hw + ro, ro, ro, 180, 270, 6)
    + arc(hw - ro, ro, ro, 270, 360, 6)
    + arc(hw - ro, ch - ro, ro, 0, 90, 6)
    + [[R2(hw - fl), ch], [R2(hw - fl), R2(ch - st)]]
    + arc(hw - ro, ch - ro, ri, 90, 0, 4)
    + arc(hw - ro, ro, ri, 360, 270, 4)
    + arc(-hw + ro, ro, ri, 270, 180, 4)
    + arc(-hw + ro, ch - ro, ri, 180, 90, 4)
    + [[R2(-hw + fl), R2(ch - st)]]
)
SIDE = arc(-hd + ro, ro, ro, 270, 180, 6) + [[-hd, ch], [hd, ch], [hd, 0]]
BTOP = ch - 0.4
BACK = (
    arc(-hd + ro, ro, ro, 270, 180, 6)
    + [[-hd, R2(BTOP - 0.8)], [R2(-hd + 0.35), BTOP], [R2(-hd + st), BTOP]]
    + arc(-hd + ro, ro, ri, 180, 270, 4)
)
VENT = rrect(-12.7, -0.76, 12.7, 0.76, 0.755, 6)
VZ = [47.75, 52.83, 57.91, 62.99, 68.07, 73.15]
EAR = [(50.8, 21.4), (177.8, 63.6), (304.8, 21.4)]
P.part(
    "chassis",
    "Chassis: folded steel tray, bottom, both ends and rear wall",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=SH,
        fold_r_outside=m24(ro, "both long lower edges", 0.3),
        fold_r_inside=est(ri, "outside radius less the sheet", 0.3),
        top_flange_w=est(fl, "the folds at the top turn inward and carry the panel; not visible", 6),
        rear_joint_w=rear(0.6, "dark joint between the rear wall and each end wall", 0.2),
        rear_joint_from_side=rear(1.4, "middle of the joint", 0.3),
        rear_joint_z=[rear(8.6, "lower end above the desk", 0.4), rear(84.6, "upper end above the desk", 0.4)],
        rear_upper_corner_cut_w=rear(2.7, "cut at both upper corners of the rear wall", 0.4),
        rear_upper_corner_cut_h=rear(0.85, "the same cut", 0.3),
        vent_w=photo(25.4, "D11", "both ends; seen through the slots of the wood; size as on the TTM57mkII drawing", 1),
        vent_h=photo(1.52, "D11", "round ends, the same", 0.3),
        vent_count=photo(6, "D11", "on each end", 0),
        vent_pitch=photo(5.08, "D11", "the same", 0.3),
        vent_y=photo(265.3, "D2", "middle, behind the slots of the wood", 1.5),
        ear_hole_dia=est(4.6, "three threaded holes on each end for the screws of wood or ears", 0.6),
        ear_hole_y=[photo(a, "D2", "same as the screws in the wood", 0.5) for a, _ in EAR],
        ear_hole_z=[photo(b, "D2", "above the desk, same as the screws in the wood", 0.5) for _, b in EAR],
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M24",
        tol=0.4,
        base="case bottom, 6.35 above the desk; x and y from the middle of the steel case",
        solids=[dict(pts=U, d=355.6, within=dict(side=SIDE, w=320)), dict(side=BACK, w=302.4)]
        + [dict(box=[0.6, 1.3, 76.0], at=[R2(s * (hw - 1.4)), R2(-hd + 0.6), 2.25], cut=True) for s in (1, -1)]
        + [dict(box=[2.7, 1.5, 3], at=[R2(s * (hw - 2.95)), R2(-hd + 0.6), R2(BTOP - 0.85)], cut=True) for s in (1, -1)]
        + [
            dict(pts=[[a, b] for a, b in VENT], d=6, turn=90, at=[R2(s * 151.8), R2(265.3 - hd), R2(z - 6.35)], cut=True)
            for s in (1, -1)
            for z in VZ
        ]
        + [
            dict(cyl=[4.6, 4], at=[R2(s * 149.9), R2(y - hd), R2(z - 6.35)], axis=[s, 0, 0], cut=True)
            for s in (1, -1)
            for y, z in EAR
        ]
        + [
            dict(cyl=[d, 4], at=[R2(x - CX), R2(-hd - 1.5), R2(z - 6.35)], axis=[0, 1, 0], cut=True)
            for x, z, d in ((RX(19.81), 26.8, 21.0), (RX(44.7), 26.8, 21.0), (RX(67.31), 62.43, 23.0))
        ]
        + [dict(box=[36.4, 4, 29.2], at=[R2(RX(280.67) - CX), R2(-hd + 0.5), R2(26.29 - 14.6 - 6.35)], cut=True)],
    ),
    material="steel, painted",
    colour="#222224",
    finish="fine black texture paint, dull",
    detail=[
        "One sheet folded to a tray: round folds along both long lower edges and along the lower rear edge; the rear wall is folded up between the end walls and leaves a thin dark joint near both corners.",
        "The ends are hidden behind the wood; six vents show through the slots of the wood.",
    ],
    refs=[
        ("M24", "front view with dimensions"),
        ("REAR", "rear wall, joints, folds, cut corners"),
        ("D11", "bare end: vents and threaded holes"),
        ("FRONT", "edges of the tray round the front plate"),
        ("D34", "corner of the rear wall close up"),
    ],
    build=[
        "Pull the U outline (bottom, two ends, folds at the top) along the depth of 355.6; round the lower rear edge.",
        "Rear wall between the ends, joint 0.6 mm at 1.4 mm from each side, both upper corners cut.",
        "Cut the six vents and the three threaded holes in both ends.",
        "Openings behind the sockets are hidden by the sockets.",
    ],
    unknown=["openings, screws and labels in the bottom: no picture", "real width of the flanges under the panel"],
)
P.place("chassis", "chassis", CX, CY, FOOT, note="x and y are the middle of the unit; z is the case bottom")
PX, PZ = CX, 46.9
FH = [(277.79 + OX, 56.5, 6.7), (277.7 + OX, 44.6, 6.9), (271.7 + OX, 29.15, 9.8)]
SECT = (
    [[38.7, 0], [38.7, 1.22]]
    + [[R2(-38.7 + 1.8 - 1.8 * sind(a)), R2(1.22 - 1.8 + 1.8 * cosd(a))] for a in range(0, 91, 15)]
    + [[-38.7, -10.0], [-37.48, -10.0]]
    + [[R2(-38.7 + 1.8 - 0.58 * sind(a)), R2(1.22 - 1.8 + 0.58 * cosd(a))] for a in range(90, -1, -30)]
)
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=front(301.35, "outline of the plate", 0.5),
        hgt=front(77.4, "outline of the plate", 0.5),
        protrude=est(1.22, "sheet, as the tray", 0.2),
    ),
    dims=dict(
        middle_above_desk=front(PZ, "z 8.2 to 85.6", 0.4),
        gap_to_case=front(1.0, "black gap to the tray left, right and below", 0.3),
        top_fold_r=front(1.8, "its top edge is folded back", 0.4),
        top_fold_depth=est(11.2, "the fold runs under the panel, not visible", 6),
        lower_corner_cut_w=front(1.2, "both lower corners", 0.3),
        lower_corner_cut_h=front(1.5, "both lower corners", 0.3),
        upper_corner_cut_w=front(1.5, "both upper corners", 0.3),
        upper_corner_cut_h=front(0.9, "both upper corners", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT",
        tol=0.4,
        base="back of the plate; x right and y down as you look at the front",
        solids=[dict(side=SECT, w=301.35)]
        + [dict(cyl=[d, 4], at=[R2(x - PX), R2(PZ - z), -1.5], cut=True) for x, z, d in FH]
        + [dict(box=[1.2, 1.5, 4], at=[R2(s * (150.675 - 0.6)), 37.95, -1.5], cut=True) for s in (1, -1)]
        + [dict(box=[1.5, 0.9, 14], at=[R2(s * (150.675 - 0.75)), -38.25, -11.5], cut=True) for s in (1, -1)],
    ),
    material="steel, painted",
    colour="#222224",
    finish="fine black texture paint; white printing",
    detail=[
        "Stands between the front edges of the tray with a black gap of about 1 mm left, right and below.",
        "The top edge is a round fold; all four corners have small square cut-outs.",
    ],
    refs=[
        ("FRONT", "the whole front, straight on"),
        ("D3", "the same on the test unit"),
        ("D35", "close up"),
        ("M24", "front with its printing, vector drawing"),
    ],
    build=[
        "Flat plate, its face level with the front edges of the tray, top edge folded back with radius 1.8.",
        "Three holes: screw, 3.5 mm socket, 1/4 in socket.",
        "Cut the four corners.",
    ],
    unknown=["how the plate is fixed: only one screw shows"],
)
P.place(
    "front_plate",
    "front_plate",
    PX,
    Y1 - 1.22,
    PZ,
    face="front",
    note="x, y, z = middle of its back; its face is level with the front edges of the case",
)
P.part(
    "top_steel",
    "Steel top panel",
    "plate",
    dict(w=CW, d=D, h=m24(1.905, "0.075 in")),
    dims=dict(corner_r=m1(0.8, "upright corners", 0.3), visible_rim=m24(0.51, "seen round the film")),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M24",
        tol=0.15,
        base="underside, 85.725 above the desk; x and y from the middle",
        xy=rel(rrect(OX, 0, OX + 304.8, 355.6, 0.8), CX, CY),
        holes=[rel(q, CX, CY) for q in holes(6.2)],
    ),
    material="steel 1.9 mm, painted",
    colour="#222224",
    finish="fine black texture paint; seen as a line round the edge",
    detail=[
        "A thick plain sheet that lies on the folds of the tray, level with the case on all four sides.",
        "It shows as a straight dark edge 1.9 mm high at front and rear.",
    ],
    refs=[
        ("M24", "layers in the front view"),
        ("M1", "outline and openings"),
        ("REAR", "its rear edge over the rear wall"),
        ("D34", "its rear edge close up"),
    ],
    build=["Plate 304.8 x 355.6 x 1.9.", "Cut all openings; the screw holes are countersunk."],
)
P.place("top_steel", "top_steel", CX, CY, m24(85.725, "underside"), parent="chassis")
P.part(
    "overlay_cover",
    "Printed film on the top panel (carries the printing)",
    "plate",
    dict(w=m24(303.78), d=m1(354.58), h=m24(0.25, "film", 0.1)),
    dims=dict(corner_r=m1(0.77), rim=m1(0.51, "the film stops this far inside the panel edge")),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="M1",
        tol=0.1,
        base="underside, 87.63 above the desk; x and y from the middle",
        xy=rel(rrect(OX + 0.51, 0.51, OX + 304.29, 355.09, 0.77), CX, CY),
    ),
    material="printed plastic film",
    colour="#262628",
    finish="matt with a fine even grain",
    detail=["One film over the whole panel.", "Openings follow the steel panel; the holes of the screws are 6.72 in the film."],
    refs=[
        ("M1", "printing and openings"),
        ("TOP", "colour"),
        ("D19", "grain and edge very close"),
        ("D20", "grain and printing close up"),
    ],
    build=[
        "Thin film, 0.5 mm inside the steel on all sides.",
        "Print lines, dots and words.",
        "Cut every opening right through.",
    ],
    unknown=["film material"],
)
P.place(
    "overlay_cover",
    "overlay_cover",
    CX,
    CY,
    m24(87.63, "on the steel panel"),
    note="x and y are the middle of the panel",
    parent="top_steel",
)

# ---- wooden sides ----------------------------------------------------------------------------------------------------------
WZ = 47.0
slot = lambda x, z0, z1: rrect(x - 1.5, WZ - z1, x + 1.5, WZ - z0, 1.49, 6)
SX = [R2(265.3 - 177.8 + 7.97 * (i - 2)) for i in range(5)]
WS = [(50.8, 21.4), (177.8, 63.6), (305.0, 21.4)]
side = lambda v, what="", tol=0.3: photo(v, "D2", what, tol)
P.part(
    "wood_side",
    "Wooden side with five slots and an engraved maker sign",
    "panel",
    dict(w=side(355.6, "length, level with the case", 0.5), hgt=side(81.3, "z 6.35 to 87.65", 0.4), protrude=WOODT),
    dims=dict(
        middle_above_desk=side(WZ, "", 0.3),
        edge_r=photo(1.2, "D8", "long edges, corners about the same", 0.4),
        slot_count=side(5, "right through the wood", 0),
        slot_w=side(3.0, "round ends", 0.2),
        slot_pitch=side(7.97, "", 0.1),
        slot_middle_y=side(265.3, "middle slot from the rear edge; left 265.9, right 264.7", 0.6),
        slot_long=side(59.4, "three middle slots, z 17.3 to 76.7"),
        slot_short=side(36.9, "both outer slots, z 28.6 to 65.5"),
        counterbore_dia=side(8.6, "three round holes with a screw at the bottom"),
        counterbore_deep=est(6.0, "the screw heads lie deep in the wood", 2.5),
        screw_y=[side(a) for a, _ in WS],
        screw_z=[side(b, "above the desk") for _, b in WS],
        engraving_y=[side(64.8, "from the rear edge"), side(163.0)],
        engraving_z=[side(29.5, "above the desk"), side(64.8)],
        engraving_groove_w=photo(1.1, "D9", "V or round groove", 0.3),
        engraving_deep=est(1.0, "read from its shade", 0.6),
    ),
    look=dict(type="plate", style="wood"),
    profile=dict(
        kind="solids",
        c="photo",
        src="D2",
        tol=0.5,
        base="inner face; own x to the right and y down as you look at the left side of the unit",
        solids=[dict(inset=[[0.4, 0], [0, 0.4], [0, 12.3], [0.35, 13.15], [1.2, 13.5]], w=355.6, d=81.3, r=0.8)]
        + [
            dict(xy=slot(x, *((17.3, 76.7) if 0 < i < 4 else (28.6, 65.5))), h=16, at=[0, 0, -1], cut=True)
            for i, x in enumerate(SX)
        ]
        + [dict(cyl=[8.6, 8], at=[R2(y - 177.8), R2(WZ - z), 7.5], cut=True) for y, z in WS]
        + [dict(cyl=[4.0, 16], at=[R2(y - 177.8), R2(WZ - z), -1], cut=True) for y, z in WS],
    ),
    material="solid wood, stained and lacquered",
    colour="#6b3d22",
    finish="satin, open grain along the length; end grain darker",
    detail=[
        "Same shape on both ends, mirrored: slots toward the player, engraving toward the rear; it reads upright on both sides.",
        "The engraving is the outline of the maker sign: leave the field blank.",
        "Through the slots one sees the black steel with its six vents.",
        "Colour differs from unit to unit: red brown #6b3d22 on the maker photos, light brown #7a5a35 on the djworx unit.",
    ],
    refs=[
        ("D2", "left side straight on"),
        ("D6", "right side straight on"),
        ("HERO", "right side at an angle"),
        ("HERO2", "left side at an angle"),
        ("D11", "both taken off, with their screws"),
        ("D9", "slots close up"),
        ("P22585", "the part on its own"),
        ("REAR", "thickness"),
    ],
    build=[
        "Board 355.6 x 81.3 x 13.5 with softly rounded edges.",
        "Five upright slots with round ends right through, three long, two short.",
        "Three round counterbores with a through hole.",
        "Leave the engraving field empty.",
    ],
    maker_part="22585 / 22586",
    unknown=["kind of wood", "depth of the counterbores"],
)
P.place("wood_side", "wood_left", rear(R2(OX - 0.45), "its inner face", 0.3), 177.8, WZ, face="left")
P.place("wood_side", "wood_right", rear(R2(OX + 304.8 + 0.45), "its inner face", 0.3), 177.8, WZ, face="right", mirror=True)
P.part(
    "wood_screw",
    "Screw of the wooden side, black, cross recess",
    "screw",
    dict(dia=side(7.0, "head at the bottom of its hole", 0.5), h=est(16.0, "length is not readable", 4)),
    dims=dict(
        head_h=photo(2.4, "D11", "pan head", 0.6),
        thread_dia=est(3.5, "No. 6 screw, as for the rack ears", 0.3),
        cross_w=side(3.4, "cross", 0.5),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="D11",
        tol=0.6,
        base="tip of the thread",
        solids=[
            dict(
                rz=[[0, 0], [1.3, 0.5], [1.75, 1.2], [1.75, 13.6], [3.5, 13.6], [3.5, 14.6], [3.0, 15.5], [1.9, 15.9], [0, 16.0]]
            )
        ]
        + CROSS(3.4, 0.8, 16.0, 1.5),
    ),
    material="steel, black",
    colour="#17171a",
    finish="satin black",
    refs=[("D11", "three of them stuck in the wood"), ("D2", "three heads straight on"), ("D9", "close up")],
    build=["Turn the screw, cut the cross."],
    unknown=["screw type and length"],
)
for s, xx, f in (("left", OX - 0.45, -1), ("right", OX + 304.8 + 0.45, 1)):
    for i, (y, z) in enumerate(WS, 1):
        P.place("wood_screw", f"wood_screw_{s}_{i}", R2(xx + f * (7.5 - 13.6)), side(y), side(z), face=s, rot=(29 * i) % 90)

# ---- feet and screws -------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=m24(12.7), h=FOOT),
    dims=dict(
        edge_r=m24(3.18, "lower edge", 0.8),
        counterbore_dia=photo(6.4, "P17540", "spare part picture", 0.6),
        hole_dia=photo(3.1, "P17540", "spare part picture", 0.5),
        counterbore_h=est(3.2, "depth is not readable", 1.2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M24",
        tol=0.6,
        base="the desk",
        rz=[
            [1.55, 3.2],
            [3.2, 3.2],
            [3.2, 0],
            [4.2, 0],
            [5.2, 0.35],
            [5.95, 1.1],
            [6.3, 2.1],
            [6.35, 3.0],
            [6.35, 6.35],
            [1.55, 6.35],
            [1.55, 3.2],
        ],
    ),
    material="rubber",
    colour="#141414",
    finish="matt black",
    detail=["A plain round rubber foot with a round recess for its screw."],
    refs=[
        ("M24", "two feet in the front view"),
        ("FRONT", "the two front feet"),
        ("REAR", "the two rear feet"),
        ("P17540", "the foot on its own"),
    ],
    build=["Turn the outline."],
    maker_part="17540",
)
for i, (x, y, k) in enumerate(
    ((52.05, 38.1, "REAR"), (280.65, 38.1, "REAR"), (52.05, 317.5, "FRONT"), (280.65, 317.5, "FRONT")), 1
):
    P.place(
        "foot",
        f"foot_{i}",
        m24(x, "front view"),
        photo(y, k, "from its shift against the wall in the photo (parallax), rounded to 1.5 in from the edge", 3),
        0,
    )
P.part(
    "panel_screw",
    "Panel screw, M3 x 5 flat head",
    "screw",
    dict(dia=top(5.4, "head inside its dark ring", 0.2), h=pub(5.0, "P20259", "M3 x 5 mm in the part name")),
    dims=dict(
        opening_dia=m1(6.72, "hole in the film"),
        thread_dia=pub(3.0, "P20259", "M3"),
        head_h=est(1.65, "usual flat head M3 (ISO 7046), undercut", 0.3),
        cross_w=m1(3.17, "cross as drawn", 0.3),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M1",
        tol=0.25,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0], [1.5, 0.3], [1.5, 3.6], [2.7, 4.8], [2.7, 5.0], [0, 5.0]])]
        + CROSS(3.0, 0.75, 5.0, 1.3),
    ),
    material="steel, black zinc",
    colour="#1d1d1f",
    finish="satin black metal, cross recess",
    detail=["The head sits in a dark round hole 6.72 wide, a little under the printed face."],
    refs=[("M1", "eighteen heads"), ("TOP", "heads in their holes"), ("D22", "one close up"), ("P20259", "the screw on its own")],
    build=["Turn the screw, cut the cross."],
    maker_part="20259",
)
SCREW_TOP = est(87.3, "the head lies in the countersink of the steel panel, a little under the film", 0.4)
for i, (x, y) in enumerate(SCREWS, 1):
    P.place("panel_screw", f"panel_screw_{i}", X(x), m1(y), SCREW_TOP - 5.0, face="top", rot=(17 * i) % 90)

# ---- knobs -----------------------------------------------------------------------------------------------------------------
ALU, BLK = "#c9cbcc", "#141416"


def knob(id, nm, part, dia, n, body, cr, fr, htop, ln, dsrc, hsrc, d20, refs, unknown=(), base=2.99):
    r = dia / 2
    b0, b1 = base, body
    i0, i1 = R2(fr * 0.02), R2(fr * 0.93)
    P.part(
        id,
        nm,
        "knob",
        dict(dia=dsrc, h=hsrc),
        dims=dict(
            base_above_panel=(
                m24(b0, "the black body starts here")
                if b0 > 1
                else photo(b0, "HERO", "the body ends just over the panel, no nut shows", 0.3)
            ),
            body_top=R2(b1),
            ribs=photo(n, "D20", "grooves counted on photos: pitch 1.31 mm on every size", 2),
            rib_deep=photo(0.4, "D20", "", 0.15),
            cap_dia=m24(2 * cr, "polished rim", 0.2),
            cap_flat_dia=m24(2 * fr, "spun top", 0.2),
            line_w=photo(ln, "D20", "black line from the middle to the edge", 0.1),
            line_l=R2(i1),
        ),
        look=dict(
            type="knob",
            style="black ribbed body with an aluminium cap and a black line",
            body_color=BLK,
            cap_color=ALU,
            pointer_color="#0d0d0e",
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M24",
            tol=0.2,
            base="printed face",
            solids=[
                dict(xy=ribbed(r, n), h=R2(b1 - b0), at=[0, 0, b0]),
                dict(
                    rz=[
                        [0, b1],
                        [R2(cr - 0.2), b1],
                        [R2(cr - 0.2), R2(b1 + 0.12)],
                        [cr, R2(b1 + 0.18)],
                        [cr, R2(htop - 0.76)],
                        [R2(cr - 0.22), R2(htop - 0.3)],
                        [fr, htop],
                        [0, htop],
                    ],
                    colour=ALU,
                    metal=True,
                ),
                dict(box=[ln, R2(i1 - i0), 0.03], at=[0, R2(-(i0 + i1) / 2), htop], colour="#0d0d0e"),
            ],
        ),
        material="black plastic body, polished aluminium cap",
        colour=BLK,
        finish="body satin black; cap: polished rim, spun top with fine rings that shows a bright cross fan",
        detail=[
            "Straight grooves with round bottoms run over the whole height of the body and show as small teeth round the cap.",
            "A flat ledge of the body, 0.4 to 1 mm wide, shows round the polished rim.",
            "The rim is polished like a mirror, the top is turned: light fans on it.",
            "The line is let in and painted black; it runs from the very middle to 0.7 mm before the edge.",
        ],
        motion=(
            dict(
                kind="rotate",
                axis="z",
                from_deg=est(-150, "usual pot travel; the dots of the scales run over 300 degrees", 5),
                to_deg=est(150, "the same", 5),
            )
            if not d20
            else d20
        ),
        refs=refs,
        build=["Pull the outline with its grooves up.", "Set the turned cap on it, lay the black line in."],
        maker_part=part,
        unknown=list(unknown),
    )


knob(
    "knob_large",
    "Large knob, 0.93 in",
    "14780",
    23.37,
    56,
    20.13,
    10.67,
    9.9,
    21.78,
    0.75,
    m24(23.37),
    m24(21.78, "top of the cap over the printed face"),
    None,
    [
        ("M24", "side view of the front row"),
        ("REAR", "silhouette"),
        ("HERO", "nine at an angle"),
        ("TOP", "from above"),
        ("P14780", "the knob on its own"),
    ],
)
knob(
    "knob_medium",
    "Medium knob",
    "14779",
    18.29,
    44,
    18.8,
    7.87,
    7.11,
    20.51,
    0.75,
    m24(18.29, "drawn 18.03 to 18.3"),
    m24(20.51, "top of the cap over the printed face"),
    None,
    [
        ("D20", "close up"),
        ("D22", "three close up"),
        ("M24", "side view"),
        ("TOP", "from above"),
        ("P14779", "the knob on its own"),
    ],
)
knob(
    "knob_small",
    "Small knob",
    "14778",
    13.46,
    32,
    17.83,
    5.7,
    4.94,
    19.5,
    0.75,
    m24(13.46, "drawn 13.21 to 13.46"),
    m24(19.5, "top of the cap over the printed face"),
    None,
    [("M24", "side view"), ("HERO", "nine at an angle"), ("TOP", "from above"), ("P14778", "the knob on its own")],
)
KNOBZ = 16.7
knob(
    "knob_source",
    "SOURCE knob",
    "14809",
    13.6,
    32,
    15.0,
    5.75,
    4.95,
    KNOBZ,
    0.75,
    photo(13.6, "HERO", "the same width as the small knob beside it; the drawing has a circle of 14.97 here", 0.4),
    photo(KNOBZ, "HERO", "read on four knobs in each of two solved photos: 16.9 and 16.6", 0.3),
    dict(
        kind="rotary switch",
        axis="z",
        positions=pub(4, "M9", "USB A, PH/CD, AUX, USB B"),
        step_deg=est(30, "angle between the printed names", 8),
    ),
    [("HERO", "four at an angle"), ("HERO2", "four at an angle"), ("TOP", "from above"), ("P14809", "the knob on its own")],
    ["its outline is hidden in the drawings"],
    base=0.25,
)
for q, p in (
    [(q, "knob_large") for q in LARGE]
    + [(q, "knob_medium") for q in MED]
    + [(q, "knob_small") for q in SMALL]
    + [(q, "knob_source") for q in SRC]
):
    P.put(p, q[0], (X(q[1]), m1(q[2])), q[3], q[4], label=q[5], manual_ref=q[6])
P.part(
    "pot_nut",
    "Nut, washer and threaded neck of a pot",
    "other",
    dict(dia=photo(14.0, "D43", "washer", 0.6), h=m24(3.0, "end of the thread, hidden in the knob")),
    dims=dict(
        washer_h=m24(0.13, "the drawing starts the nut here; thickness", 0.2),
        hex_flats=m24(12.7),
        hex_corners=m24(14.2, "corners a little turned off", 0.4),
        nut_top=m24(2.29),
        thread_dia=m24(9.52, "3/8 in"),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M24",
        tol=0.2,
        base="printed face",
        solids=[
            dict(xy=circle(0, 0, 14.0, 40), h=0.25),
            dict(xy=cuthex(12.7, 14.2), h=2.04, at=[0, 0, 0.25], round=0.2),
            dict(cyl=[9.52, 0.8], at=[0, 0, 2.2]),
            dict(cyl=[6.0, 6.0], at=[0, 0, 2.9]),
        ],
    ),
    material="nickel-plated steel",
    colour="#bfc1c3",
    finish="bright nickel",
    detail=[
        "Shows as a bright line in the 3 mm gap under every knob but the four SOURCE knobs; each nut stands at its own angle."
    ],
    refs=[
        ("D43", "a knob taken off: shaft, nut, washer"),
        ("REAR", "bright nuts under the rear knobs"),
        ("HERO", "nuts under the small knobs"),
        ("M24", "nut in the side view"),
    ],
    build=["Thin washer, hexagon, thread and shaft."],
)
for i, q in enumerate(LARGE + MED + SMALL):
    P.place("pot_nut", q[0] + ".nut", X(q[1]), m1(q[2]), H, face="top", rot=(13 * i) % 60)

# ---- keys and toggles ------------------------------------------------------------------------------------------------------
P.part(
    "key",
    "Lit key: white translucent square cap",
    "button",
    dict(w=m1(8.53), d=m1(8.53), h=m24(5.15, "flat top")),
    dims=dict(opening_w=m1(9.32), opening_d=m1(9.32), flat_top_w=m1(8.06), edge_r=photo(0.3, "D20", "small round edges", 0.15)),
    look=dict(type="button", style="white translucent square cap, lit from inside", cap_color="#e4e5e2"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M1",
        tol=0.15,
        base="printed face; the key goes on below it",
        solids=[dict(inset=[[0, -3.0], [0, 4.85], [0.08, 5.07], [0.235, 5.15]], w=8.53, d=8.53, r=0.3)],
    ),
    light=dict(colour="by key, see the control"),
    material="translucent white plastic",
    colour="#e4e5e2",
    finish="satin; glows evenly in its colour when lit, white when off",
    detail=[
        "The whole cap lights: top bright, sides a little darker, a soft glow on the panel beside it.",
        "It stands in a square hole with a dark gap of 0.4 mm.",
    ],
    motion=dict(kind="press", travel_mm=est(0.5, "usual for this switch", 0.3)),
    refs=[
        ("D20", "close up, lit green"),
        ("TOP", "nineteen from above, off"),
        ("HERO", "at an angle, off"),
        ("D16", "lit"),
        ("M24", "height in the side view"),
        ("P22112", "the switch with its green light"),
    ],
    build=["Box with small round edges.", "Emissive colour inside, soft on the sides."],
    maker_part="22112 (green), 22113 (yellow)",
)
for id, x, y, c, sec, nm, lab, pg in KEYS:
    P.put("key", id, (X(x), m1(y)), sec, nm, label=lab, light=c, light_src="D5" if c != A else "D16", manual_ref=pg)
TILT = 11.0


def toggle(id, nm, tilt, pos, unk=()):
    lev = dict(
        rz=[[0, 0], [1.27, 0], [1.33, 8.0], [1.33, 8.65], [1.15, 9.35], [0.7, 9.85], [0, 10.0]],
        at=[0, 0, -3.07],
        metal=True,
        colour="#a6a7a9",
    )
    if tilt:
        lev["axis"] = [0, R2(-sind(tilt)), R2(cosd(tilt))]
    P.part(
        id,
        nm,
        "switch",
        dict(dia=m1(6.22, "threaded collar"), h=m24(6.93 if not tilt else R2(6.93 * cosd(tilt)), "tip of the lever", 0.3)),
        dims=dict(
            opening_dia=m1(7.24, "hole in the panel; the photo gives 7.0"),
            collar_top=m24(0.93),
            collar_bore=m1(3.95),
            slot_w=m1(1.0, "notch at the front of the collar", 0.3),
            lever_dia=m24(2.6, "2.54 at the foot, 2.66 at the tip"),
            tip_r=m24(1.33, "round tip"),
        ),
        look=dict(type="switch", style="toggle", cap_color="#a6a7a9"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M24",
            tol=0.25,
            base="printed face; the lever turns about 3 mm below it",
            solids=[
                dict(cyl=[6.9, 0.4], at=[0, 0, -2.6], colour="#050505"),
                dict(
                    rz=[[1.98, -2.4], [3.11, -2.4], [3.11, 0.6], [2.8, 0.93], [2.3, 0.93], [1.98, 0.5], [1.98, -2.4]],
                    metal=True,
                    colour="#b5b6b8",
                ),
                dict(box=[1.0, 1.4, 1.2], at=[0, 2.7, 0.1], cut=True),
                lev,
            ],
        ),
        material="nickel-plated brass",
        colour="#a6a7a9",
        finish="bright nickel, the lever darker chrome",
        detail=[
            "The threaded collar stands in a dark hole of the panel; there is no nut on the panel.",
            "The lever is a plain round pin with a round end.",
            "A small notch in the collar points to the player.",
        ],
        motion=dict(
            kind="toggle", positions=pos, throw_deg=est(TILT, "to each side, read from the shift of the tip on the top photo", 4)
        ),
        refs=[
            ("D19", "very close"),
            ("D20", "two of them close up"),
            ("TOP", "from above, levers in their positions"),
            ("M24", "height"),
            ("M1", "collar and hole"),
        ],
        build=["Dark hole, bright collar with its notch, pin with a round end that turns about a point 3 mm below the panel."],
        unknown=list(unk),
    )


toggle("toggle_3", "Filter switch, three positions", 0, 3)
toggle("toggle_2", "Toggle switch, two positions", TILT, 2)
for id, x, y, sec, nm, lab, n, pg in TOG:
    P.put(f"toggle_{n}", id, (X(x), m1(y)), sec, nm, label=lab, manual_ref=pg)

# ---- level lights ----------------------------------------------------------------------------------------------------------
LEDZ = photo(0.65, "D22", "flat top over the printed face, read on sixteen lit bars in the solved close-up", 0.15)
P.part(
    "led_lens",
    "Level light: small rectangular light pipe",
    "lens",
    dict(w=m1(5.0), d=m1(2.32), h=LEDZ),
    dims=dict(
        opening_w=m1(5.46),
        opening_d=m1(2.54),
        corner_r=m1(0.18),
        top_w=m1(4.72, "top with its bevel"),
        top_d=m1(2.19),
        pitch=m1(5.08, "from light to light"),
    ),
    look=dict(type="led", style="rectangular bar"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M1",
        tol=0.2,
        base="printed face; the pipe goes on below it",
        solids=[dict(inset=[[0, -2.2], [0, 0.5], [0.1, 0.65]], w=5.0, d=2.32, r=0.18)],
    ),
    light=dict(colour="see the meter"),
    material="translucent grey plastic",
    colour="#4a4b4c",
    finish="satin, dark grey when off, even colour when lit",
    detail=["Flat bar that stands a little out of its hole; a thin dark gap shows round it."],
    refs=[("D22", "one column lit, close up"), ("D26", "the main columns"), ("TOP", "all 112, off"), ("M1", "sizes")],
    build=["Small box in its hole, emissive when lit."],
)
LEDC = ["#ff2436"] + ["#ff9a1e"] * 5 + ["#4fe02c"] * 10
for id, x, y, sec, nm in METER:
    made = []
    for i in range(16):
        P.place("led_lens", f"{id}.light_{i + 1}", X(x, "column"), m1(R2(y + 5.08 * i), "light 1 is the rear one"), H, face="top")
        made.append(f"{id}.light_{i + 1}")
    P.control_of(
        made,
        id,
        (X(x), m1(R2(y + 38.1))),
        sec,
        nm,
        "led_meter",
        w=5.0,
        d=78.52,
        h=LEDZ,
        inside=True,
        leds=dict(
            count=16,
            pitch=5.08,
            y0=y,
            columns=[R2(x + OX)],
            dia=2.32,
            colors=LEDC,
            shape="bar",
            note="OL red, +10 to +2 orange, +1 to -24 green: djworx close up of a lit column",
        ),
        manual_ref="p.13",
    )

# ---- phones sockets --------------------------------------------------------------------------------------------------------
JR = [[3.2, -6.0], [4.75, -6.0], [4.75, 3.5], [4.4, 3.89], [3.5, 3.89], [3.2, 3.55], [3.2, -6.0]]
P.part(
    "phones_quarter",
    "Headphone socket 1/4 in with washer and nut",
    "socket",
    dict(
        dia=top(15.7, "washer", 0.4),
        h=m24(3.89, "front of the neck"),
        hgt=top(15.7, "washer", 0.4),
        protrude=m24(3.89, "front of the neck; in the front wall drawn 4.7 to 4.8", 0.5),
    ),
    dims=dict(
        opening_dia=est(9.8, "hole under the washer", 0.3),
        hex_flats=m24(13.09),
        hex_corners=m24(15.11),
        nut_top=m24(2.04, "", 0.3),
        neck_dia=m24(9.5, "thread", 0.3),
        hole_dia=m24(6.5, "drawn 6.44 to 6.6"),
        washer_h=est(0.4, "thin plain washer", 0.2),
        depth_inside=est(30, "usual for a 1/4 in jack", 4),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M24",
        tol=0.3,
        base="printed face or wall",
        solids=[
            dict(xy=circle(0, 0, 15.7, 44), holes=[circle(0, 0, 9.0, 30)], h=0.4, metal=True, colour="#b9bbbd"),
            dict(xy=cuthex(13.09, 14.9), holes=[circle(0, 0, 9.0, 30)], h=1.64, at=[0, 0, 0.4], round=0.25, metal=True),
            dict(rz=JR, metal=True),
            dict(cyl=[6.5, 0.4], at=[0, 0, -5.8], colour="#030303"),
        ],
    ),
    material="nickel-plated brass and steel",
    colour="#c6c8ca",
    finish="bright nickel",
    detail=["A plain washer shows as a bright ring behind the hexagon."],
    refs=[
        ("HERO", "the one on top and the one in front"),
        ("TOP", "from above"),
        ("FRONT", "the one in the front wall, straight on"),
        ("D35", "close up"),
    ],
    build=["Washer, hexagon, threaded neck with a 6.5 mm bore, black inside."],
)
P.put(
    "phones_quarter",
    "phones.jack_top",
    (X(PJ[0]), m1(PJ[1])),
    "phones",
    "Headphones 1/4 in, on top",
    label="PHONES",
    manual_ref="p.12",
)
P.put(
    "phones_quarter",
    "phones.jack_front",
    (FX(271.71, "middle", 0.3), m24(29.15, "middle, above the desk", 0.3)),
    "phones",
    "Headphones 1/4 in, front",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.12",
)
P.part(
    "phones_mini",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=m24(6.0, "barrel", 0.3), protrude=photo(0.8, "D35", "stands a little out of its hole", 0.6)),
    dims=dict(wall_hole=m24(6.98), hole_dia=m24(3.6)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M24",
        tol=0.3,
        base="face of the front plate",
        solids=[
            dict(rz=[[1.8, -3], [3.0, -3], [3.0, 0.55], [2.7, 0.8], [1.8, 0.8], [1.8, -3]], metal=True),
            dict(cyl=[3.6, 0.3], at=[0, 0, -2.8], colour="#030303"),
        ],
    ),
    material="nickel-plated barrel",
    colour="#c4c6c8",
    finish="bright nickel",
    detail=["A thin black gap shows round it; there is no nut."],
    refs=[("FRONT", "straight on"), ("D35", "close up"), ("M24", "circles")],
    build=["Metal barrel in a slightly wider hole, black inside."],
)
P.put(
    "phones_mini",
    "phones.jack_mini",
    (FX(277.71, "middle", 0.3), m24(44.64, "middle, above the desk", 0.3)),
    "phones",
    "Headphones 3.5 mm",
    face="front",
    face_y=Y1,
    label="PHONES",
    manual_ref="p.12",
)
P.part(
    "front_screw",
    "Flat head screw over the 3.5 mm socket",
    "screw",
    dict(dia=m24(6.0, "head"), h=est(6.0, "length is not visible", 2)),
    dims=dict(cross_w=m24(3.17, "cross", 0.3), hole_dia=m24(6.72), head_h=est(1.7, "usual flat head of this size", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M24",
        tol=0.4,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.3, 0.4], [1.45, 0.8], [1.45, 4.3], [3.0, 5.75], [3.0, 6.0], [0, 6.0]])]
        + CROSS(3.1, 0.75, 6.0, 1.3),
    ),
    material="steel, black",
    colour="#1b1b1d",
    finish="satin black, cross recess",
    detail=["The flat head lies level with the plate, a dark ring shows round it."],
    refs=[("FRONT", "straight on"), ("M24", "circle and cross"), ("D35", "close up")],
    build=["Turn the screw, cut the cross."],
    unknown=["screw type and length"],
)
P.place("front_screw", "front_screw", FX(277.79, "middle", 0.3), Y1 - 6.0, m24(56.5, "above the desk", 0.3), face="front", rot=10)

# ---- rear wall (own x runs to the right as one looks at the wall, own y down); stand-out read in the plan drawing p.1 ----------
o1 = lambda v, what="", tol=0.3: m1(v, what or "stand-out in the plan drawing", tol)
P.part(
    "power_inlet",
    "Power inlet with rocker switch",
    "socket",
    dict(w=r8(39.81, "black frame"), hgt=r8(32.69, "black frame"), protrude=o1(3.0, "frame")),
    dims=dict(
        frame_r=r8(1.52, "corners", 0.3),
        rocker_well_w=r8(14.2),
        rocker_well_h=r8(27.66),
        rocker_w=r8(12.43),
        rocker_h=r8(25.9),
        inlet_w=r8(16.12, "opening for the plug"),
        inlet_h=r8(23.88, "opening for the plug"),
        inlet_corner_cut=r8(4.97, "both corners toward the rocker", 0.5),
        pin_w=rear(2.0, "three pins", 0.3),
        pin_l=rear(4.2, "three pins", 0.5),
        pin_len=rear(
            14.2,
            "from the shift between tip and foot of the pins in the photo (33 px at 1063 px from the middle, camera 490 mm away)",
            3,
        ),
        wall_opening_w=est(36.4, "hidden under the frame", 1.5),
        wall_opening_h=est(29.2, "hidden under the frame", 1),
    ),
    look=dict(type="socket", style="iec_c14 with rocker"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-19.9, -16.34, 19.9, 16.34, 1.5),
                holes=[
                    rrect(-17.12, -13.83, -2.92, 13.83, 0.5),
                    [[5.4, -11.94], [16.6, -11.94], [16.6, 11.94], [5.4, 11.94], [0.5, 7.0], [0.5, -7.0]],
                ],
                h=3.0,
            ),
            dict(
                xy=rrect(-18.1, -14.5, 18.1, 14.5, 0.5),
                holes=[
                    rrect(-17.12, -13.83, -2.92, 13.83, 0.5),
                    [[5.4, -11.94], [16.6, -11.94], [16.6, 11.94], [5.4, 11.94], [0.5, 7.0], [0.5, -7.0]],
                ],
                h=12.5,
                at=[0, 0, -12.5],
            ),
            dict(box=[14.2, 27.66, 0.3], at=[-10.02, 0, 0], colour="#060606"),
            dict(box=[16.6, 24.4, 0.3], at=[8.55, 0, -12.5], colour="#0a0a0b"),
            dict(
                side=[[-12.95, 0.3], [12.95, 0.3], [12.95, 4.0], [0, 2.3], [-12.95, 1.4]],
                w=12.43,
                at=[-10.02, 0, 0],
                colour="#19191b",
            ),
        ]
        + [
            dict(box=[4.2, 2.0, 14.2], at=[a, b, -12.3], bevel=0.5, colour="#b9b6ae", metal=True)
            for a, b in ((5.8, 0), (10.8, -7.0), (10.8, 7.0))
        ],
    ),
    material="black plastic",
    colour="#101012",
    finish="satin black; I and O stand in relief on the rocker",
    detail=[
        "As you look at the rear the rocker is at the left with I above and O below, the three-pin inlet at the right.",
        "The inlet lies on its side: the two cut corners and the earth pin point to the rocker.",
    ],
    refs=[("REAR", "frame, rocker, pins"), ("M8", "all sizes"), ("D34", "upper edge close up"), ("B73", "the whole block")],
    build=["Frame with two openings.", "Tilted rocker in the left one, three flat pins in the right one."],
    standard="IEC 60320 C14 inlet",
    unknown=["part number", "which side of the rocker is pressed on the pictures"],
)
P.put(
    "power_inlet",
    "power.inlet",
    (RX(280.67, "middle of the frame"), r8(26.29, "middle of the frame, above the desk")),
    "power",
    "Power inlet and switch",
    face="rear",
    face_y=Y0,
    sublabel="100-240V~50/60 Hz 20 WATTS",
    manual_ref="p.8",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=r8(12.83, "opening in the wall"),
        hgt=r8(11.3, "opening in the wall"),
        protrude=est(0.3, "the shell ends about level with the wall", 0.4),
    ),
    dims=dict(
        shell_w=r8(11.43),
        shell_h=r8(10.05),
        mouth_w=r8(9.35, "mouth"),
        mouth_h=r8(8.11, "mouth"),
        tongue_w=rear(5.6, "orange tongue; drawn 4.88", 0.5),
        tongue_h=rear(3.1, "orange tongue; drawn 2.08", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-6.4, -5.65, 6.4, 5.65, 0.2, 2), h=0.04, colour="#050505"),
            dict(
                xy=rrect(-5.7, -5.02, 5.7, 5.02, 0.4, 2),
                holes=[[[-4.6, 4.05], [4.6, 4.05], [4.6, -2.2], [2.75, -4.05], [-2.75, -4.05], [-4.6, -2.2]]],
                h=0.3,
                colour="#b9bbbd",
                metal=True,
            ),
            dict(box=[9.2, 8.1, 0.06], colour="#7c3f00"),
            dict(box=[5.6, 3.1, 0.25], colour="#f5821f"),
        ],
    ),
    material="plated steel shell, orange plastic inside",
    colour="#b9bbbd",
    finish="bright nickel, dark orange floor with an orange tongue",
    detail=["The two upper corners of the mouth are cut."],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes"), ("D34", "one close up")],
    build=["Shell with the usual type B opening, two upper corners cut.", "Dark floor, orange tongue in the middle."],
    standard="USB type B",
)
P.part(
    "usb_led",
    "USB light, clear dome",
    "led",
    dict(dia=rear(3.0, "dome; its hole is drawn 3.56", 0.3), protrude=o1(2.12, "top of the dome")),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="drw",
        src="M8",
        tol=0.3,
        base="face of the rear wall",
        rz=[[0, 0], [1.5, 0], [1.5, 0.73], [1.3, 1.45], [0.8, 1.95], [0, 2.12]],
    ),
    light=dict(colour="#3f6bff"),
    material="clear plastic",
    colour="#b9bcc0",
    finish="clear dome",
    refs=[("REAR", "beside the USB sockets"), ("D34", "one close up"), ("M1", "outline from above")],
    build=["Clear dome."],
    unknown=[],
)
for l, x, lx in (("a", 223.42, 213.26), ("b", 252.12, 241.96)):
    P.put(
        "usb_b",
        f"usb.{l}",
        (RX(x), r8(53.32, "middle, above the desk")),
        "usb",
        f"USB {l.upper()}",
        face="rear",
        face_y=Y0,
        label=l.upper(),
        sublabel="USB",
        manual_ref="p.8",
    )
    P.put(
        "usb_led",
        f"usb.{l}_light",
        (RX(lx), r8(50.22, "middle, above the desk")),
        "usb",
        f"USB {l.upper()} light",
        face="rear",
        face_y=Y0,
        light="#3f6bff",
    )
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=r8(22.1, "round body"), protrude=o1(1.49, "its front; read at the edge of the drawing", 1.0)),
    dims=dict(
        cup_dia=r8(16.51, "inner wall of the cup"),
        step_dia=r8(18.12),
        cup_deep=est(12.0, "usual for such a socket", 3),
        pin_dia=rear(1.9, "gold pins", 0.5),
        pin_from_middle=rear(4.0, "left, right and below", 0.3),
        pin_tip=est(-1.0, "pin tips under the wall face; near the front in the photo", 1.5),
        wall_hole=est(21.0, "hidden under the ring", 0.8),
        notch_w=rear(2.4, "notch in the upper right of the ring for the lock", 0.5),
        ground_tab_w=rear(1.5, "small metal contact at the lower left of the cup", 0.4),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [8.25, -10.8],
                    [10.4, -10.8],
                    [10.4, 0],
                    [11.05, 0],
                    [11.05, 1.1],
                    [10.6, 1.49],
                    [9.06, 1.49],
                    [8.25, 0.8],
                    [8.25, -10.8],
                ],
                colour="#121214",
            ),
            dict(box=[2.4, 2.4, 3.2], at=[6.1, -5.3, -1.6], turn=45, cut=True),
            dict(cyl=[16.6, 0.3], at=[0, 0, -10.8], colour="#070708"),
            dict(box=[1.5, 1.0, 8.0], at=[-2.0, 7.5, -10.5], colour="#8d8b84", metal=True),
        ]
        + [
            dict(rz=[[0, -10.5], [1.0, -10.5], [1.0, -1.6], [0.7, -1.1], [0, -1.0]], at=[a, b, 0], colour="#c9a55c", metal=True)
            for a, b in ((-4.0, 0), (4.0, 0), (0, 4.0))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#121214",
    finish="satin black, gold pins",
    detail=[
        "Pin 1 and pin 2 right and left, pin 3 below.",
        "A small notch in the inner edge at the upper right, a small metal contact at the lower left.",
    ],
    refs=[("REAR", "both sockets"), ("M8", "places and sizes"), ("D33", "close up"), ("B73", "both")],
    build=["Black ring with a deep cup, three gold pins.", "Two screws of their own (wall_screw)."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
P.put(
    "xlr_male",
    "main.out_l",
    (RX(19.81), r8(26.8, "middle, above the desk")),
    "main",
    "Main out, left",
    face="rear",
    face_y=Y0,
    label="L",
    sublabel="MAIN",
    manual_ref="p.8",
)
P.put(
    "xlr_male",
    "main.out_r",
    (RX(44.7), r8(26.8, "middle, above the desk")),
    "main",
    "Main out, right",
    face="rear",
    face_y=Y0,
    label="R",
    sublabel="MAIN",
    manual_ref="p.8",
)
P.part(
    "jack_booth",
    "1/4 in booth socket: black threaded neck, hexagon nut",
    "socket",
    dict(dia=rear(15.7, "corners of the nut", 0.5), protrude=o1(9.98, "front of the neck")),
    dims=dict(
        nut_flats=rear(13.7, "hexagon, one corner to the side", 0.5),
        nut_top=o1(2.38),
        neck_dia=r8(9.78),
        ring_dia=rear(9.0, "nickel ring at the front", 0.4),
        hole_dia=r8(6.6),
    ),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=cuthex(13.7, 15.6, 0), holes=[circle(0, 0, 9.5, 30)], h=2.38, round=0.2, colour="#c4c0b8", metal=True),
            dict(
                rz=[[3.3, -1], [4.89, -1], [4.89, 8.7], [4.5, 9.3], [4.5, 9.7], [4.2, 9.88], [3.3, 9.88], [3.3, -1]],
                colour="#101012",
            ),
            dict(
                rz=[[3.25, 9.0], [4.35, 9.0], [4.35, 9.8], [4.0, 9.98], [3.5, 9.98], [3.25, 9.7], [3.25, 9.0]],
                colour="#b8b8b4",
                metal=True,
            ),
            dict(cyl=[6.6, 0.6], at=[0, 0, 3.0], colour="#030303"),
        ],
    ),
    material="black plastic thread, nickel-plated nut and ring",
    colour="#101012",
    finish="dull black, bright nut and front ring",
    detail=["A long black threaded neck sticks out of a bright hexagon nut and ends in a bright ring."],
    refs=[("REAR", "both sockets"), ("M8", "circles"), ("M1", "stand-out"), ("B73", "both")],
    build=["Hexagon, black threaded tube through it, bright ring in its front, black inside."],
)
for id, x, nm, lab in (("booth.out_l", 19.81, "Booth out, left", "L"), ("booth.out_r", 41.91, "Booth out, right", "R")):
    P.put(
        "jack_booth",
        id,
        (RX(x), r8(54.13, "middle, above the desk")),
        "booth",
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        sublabel="BOOTH",
        manual_ref="p.8",
    )
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eceef0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#b0202c"),
    ("rca_orange", "RCA socket, gold, orange insert (S/PDIF)", "#f08a24"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=rear(8.6, "gold barrel", 0.4), protrude=o1(6.79, "front edge of the barrel")),
        dims=dict(
            wall_hole=r8(11.56),
            collar_dia=r8(10.49, "notched collar"),
            collar_h=est(0.9, "collar", 0.4),
            notches=photo(4, "D32", "at 45 degrees", 0),
            insert_dia=r8(6.1, "plastic insert"),
            hole_dia=r8(3.43, "pin hole"),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8",
            tol=0.3,
            base="face of the rear wall",
            solids=[
                dict(rz=[[0, 0], [5.78, 0], [5.78, 0.04], [0, 0.04]], colour="#070708"),
                dict(
                    rz=[[4.0, 0.02], [5.25, 0.02], [5.25, 0.6], [4.9, 0.9], [4.0, 0.9], [4.0, 0.02]], colour="#b9b3a4", metal=True
                ),
            ]
            + [
                dict(box=[1.1, 2.4, 2.4], at=[R2(4.95 * sind(a)), R2(4.95 * cosd(a)), 0.05], turn=-a, cut=True)
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(
                    rz=[[3.1, 0.02], [4.3, 0.02], [4.3, 6.25], [4.1, 6.65], [3.7, 6.79], [3.2, 6.6], [3.1, 6.2], [3.1, 0.02]],
                    colour="#c9a964",
                    metal=True,
                ),
                dict(rz=[[1.715, 0.02], [3.1, 0.02], [3.1, 5.7], [2.8, 6.0], [2.0, 6.0], [1.715, 5.7], [1.715, 0.02]], colour=c),
                dict(cyl=[3.43, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="gold-plated brass, plastic insert, plated collar",
        colour="#c9a964",
        finish="polished gold, glossy insert",
        detail=[
            "The barrel stands on a round collar with four small notches at 45 degrees; the collar fills the hole in the wall."
        ],
        refs=[
            ("REAR", "all of them"),
            ("D32", "close up"),
            ("M8", "places, circles"),
            ("M1", "stand-out"),
            ("P12058", "the block of four on its own"),
        ],
        build=["Turn collar and barrel, cut the four notches.", "Put the insert in, leave the pin hole black."],
        maker_part="12058" if "orange" not in id else None,
    )
for x, sec, a, nm, lab in (
    (74.28, "fx loop", "fx.return", "FX loop return", "RETURN"),
    (88.28, "fx loop", "fx.send", "FX loop send", "SEND"),
    (125.12, "channel 1", "ch1.phcd", "Channel 1 phono or CD in", "I"),
    (139.09, "channel 2", "ch2.phcd", "Channel 2 phono or CD in", "II"),
    (153.06, "channel 3", "ch3.phcd", "Channel 3 phono or CD in", "III"),
    (167.03, "channel 4", "ch4.phcd", "Channel 4 phono or CD in", "IV"),
    (186.03, "session", "session.rca_in", "Session in", "IN"),
    (200.05, "session", "session.rca_out", "Session out", "OUT"),
    (218.44, "aux", "aux.in", "Aux in", "IN"),
):
    for s, z, p in (("l", 34.79, "rca_white"), ("r", 20.79, "rca_red")):
        P.put(
            p,
            f"{a}_{s}",
            (RX(x), r8(z, "middle, above the desk")),
            sec,
            f'{nm}, {"left" if s == "l" else "right"}',
            face="rear",
            face_y=Y0,
            label=s.upper(),
            sublabel=lab,
            manual_ref="p.8",
        )
for x, sec, a, nm, lab in (
    (125.12, "channel 1", "ch1.spdif", "Channel 1 S/PDIF in", "1"),
    (139.09, "channel 2", "ch2.spdif", "Channel 2 S/PDIF in", "2"),
    (153.06, "channel 3", "ch3.spdif", "Channel 3 S/PDIF in", "3"),
    (167.03, "channel 4", "ch4.spdif", "Channel 4 S/PDIF in", "4"),
    (186.03, "session", "session.spdif_in", "Session S/PDIF in", "IN"),
    (200.05, "session", "session.spdif_out", "Session S/PDIF out", "OUT"),
):
    P.put(
        "rca_orange",
        a,
        (RX(x), r8(54.13, "middle, above the desk")),
        sec,
        nm,
        face="rear",
        face_y=Y0,
        label=lab,
        sublabel="S/PDIF",
        manual_ref="p.8",
    )
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(dia=r8(24.13, "black ring"), protrude=o1(5.79, "front of the ring")),
    dims=dict(
        opening_dia=r8(19.81),
        inner_dia=r8(14.3, "inner face"),
        jack_hole=rear(6.6, "middle hole", 0.4),
        pin_hole_dia=rear(3.0, "three holes that run into the middle one", 0.4),
        pin_from_middle=rear(4.4, "left, right and below", 0.4),
        tab_w=rear(10.2, "metal PUSH tab", 0.4),
        tab_h=rear(6.6, "metal PUSH tab", 0.4),
        tab_above_middle=rear(13.8, "middle of the tab over the middle of the socket", 0.6),
        hole_deep=est(13.7, "depth of the clover hole is not readable", 5),
        wall_hole=est(23.0, "hidden under the ring", 0.8),
        tab_from=o1(6.29),
        tab_to=o1(9.99),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(xy=circle(0, 0, 24.13, 40), holes=[circle(0, 0, 19.81, 40)], h=5.79, round=0.5),
            dict(xy=circle(0, 0, 19.9, 40), holes=[circle(0, 0, 14.6, 40)], h=0.5, colour="#060606"),
            dict(cyl=[14.9, 14.0], at=[0, 0, -10.1], bevel=0.3, colour="#1a1a1c"),
            dict(cyl=[6.6, 20], at=[0, 0, -9.8], cut=True),
        ]
        + [dict(cyl=[3.0, 20], at=[a, b, -9.8], cut=True) for a, b in ((-4.4, 0), (4.4, 0), (0, 4.4))]
        + [
            dict(box=[4.8, 4.4, 1.2], at=[0, -10.8, 5.7], colour="#a9aaa6", metal=True),
            dict(box=[10.2, 6.6, 1.3], r=2.4, at=[0, -13.8, 8.69], bevel=0.3, colour="#a9aaa6", metal=True),
        ],
    ),
    material="black plastic with a steel lever",
    colour="#141416",
    finish="satin black, bright steel tab with the word PUSH",
    detail=[
        "The steel tab over the ring opens the lock of the XLR plug; it carries the word PUSH and the mark of the socket maker (leave the mark out). It hides the lower half of the printed word MIC.",
        "Three XLR holes run into the 1/4 in hole in the middle: a clover shape.",
    ],
    refs=[("REAR", "socket and tab"), ("M8", "place and circles"), ("M1", "stand-out of ring and tab"), ("D33", "close up")],
    build=["Ring, sunk black face with the clover hole.", "Steel tab on a neck above it."],
    standard="XLR / 1/4 in combination socket",
)
P.put(
    "mic_combo",
    "mic.input",
    (RX(67.31), r8(62.43, "middle, above the desk")),
    "mic",
    "Mic input, XLR or 1/4 in",
    face="rear",
    face_y=Y0,
    label="MIC",
    manual_ref="p.8",
)


def slide(id, nm, w, h, off, n, tol=0.3):
    P.part(
        id,
        nm,
        "switch",
        dict(
            w=r8(w, "slot in the wall"),
            hgt=r8(h, "slot in the wall"),
            protrude=est(0.3, "the handle ends about level with the wall", 0.5),
        ),
        dims=dict(
            handle_w=r8(2.22),
            handle_h=r8(1.94),
            positions=pub(n, "M8", "printed positions"),
            handle_off_middle=rear(off, "position on the maker photo; + to the right as you look at it", tol),
        ),
        look=dict(type="switch", style="slide", cap_color="#dcdad0"),
        profile=dict(
            kind="solids",
            c="drw",
            src="M8",
            tol=0.3,
            base="face of the rear wall",
            solids=[
                dict(box=[w, h, 0.04], colour="#050505"),
                dict(box=[2.22, 1.94, 0.3], at=[off, 0, 0], bevel=0.12, colour="#dcdad0"),
            ],
        ),
        material="white plastic handle in a black slot",
        colour="#dcdad0",
        finish="satin",
        detail=[
            "The small handle sits in the slot of the wall and is moved with a nail or a small tool.",
            "Thin ribs on the handle.",
        ],
        refs=[
            ("REAR", "all six, in their positions"),
            ("M8", "slots and handles"),
            ("D32", "one close up"),
            ("P1943", "the switch on its own"),
        ],
        build=["Dark slot with a small light block."],
        maker_part="1943" if n == 3 else None,
        motion=dict(kind="slide", positions=n, travel_mm=est(R2(w - 2.7), "slot less the handle", 0.6)),
    )


slide("slide_3", "Slide switch PH - CD - SP", 7.62, 3.17, 0, 3)
slide("slide_2", "Slide switch LINE - S/PDIF", 5.71, 2.54, -1.07, 2)
slide("slide_48", "Slide switch LINE - MIC - +48", 6.99, 2.54, -1.9, 3)
for i, x in enumerate((111.19, 128.97, 146.75, 164.53), 1):
    P.put(
        "slide_3",
        f"ch{i}.input_switch",
        (RX(x), r8(74.09, "middle, above the desk")),
        f"channel {i}",
        f"Channel {i} input type: phono, CD or S/PDIF",
        face="rear",
        face_y=Y0,
        label="PH - CD - SP",
        manual_ref="p.8",
    )
P.put(
    "slide_2",
    "session.input_switch",
    (RX(183.53), r8(74.09, "middle, above the desk")),
    "session",
    "Session input type: line or S/PDIF",
    face="rear",
    face_y=Y0,
    label="LINE - S/PDIF",
    manual_ref="p.8",
)
P.put(
    "slide_48",
    "mic.type_switch",
    (RX(91.19), r8(51.72, "middle, above the desk")),
    "mic",
    "Mic input type: line, mic or mic with 48 V",
    face="rear",
    face_y=Y0,
    label="LINE - MIC - +48",
    manual_ref="p.8",
)
P.part(
    "push_button",
    "Push switch -10 / +4",
    "button",
    dict(dia=rear(5.6, "button", 0.3), protrude=o1(4.68, "as drawn", 0.8)),
    dims=dict(wall_hole=r8(6.15), front_dia=r8(4.4, "flat front", 0.4), travel=est(3.0, "usual", 1)),
    look=dict(type="button", style="push push", cap_color="#1a1a1c"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M8",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(cyl=[6.15, 0.04], colour="#040404"),
            dict(rz=[[0, 0], [2.8, 0], [2.8, 4.2], [2.55, 4.55], [2.2, 4.68], [0, 4.68]]),
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=["In = -10 (the flat sign), out = +4 (the sign with the raised block)."],
    motion=dict(kind="push push", travel_mm=est(3.0, "usual", 1)),
    refs=[("REAR", "straight on"), ("D32", "close up"), ("M8", "circles"), ("M1", "stand-out")],
    build=["Round button in a slightly wider hole."],
    unknown=["whether the drawing shows it pressed"],
)
P.put(
    "push_button",
    "fx.level_switch",
    (RX(106.68), r8(19.28, "middle, above the desk")),
    "fx loop",
    "FX loop level: -10 or +4",
    face="rear",
    face_y=Y0,
    label="-10",
    sublabel="+4",
    manual_ref="p.8",
)
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(dia=r8(12.95, "hub and knurled ring"), protrude=o1(16.43, "front")),
    dims=dict(
        hub_h=o1(3.99, "hub on the wall"),
        neck_dia=m1(11.18),
        knurl_from=o1(8.56),
        knurl_to=o1(14.4),
        boss_dia=m1(10.54, "front face"),
    ),
    look=dict(type="terminal", style="knurled thumb nut"),
    profile=dict(
        kind="solids",
        c="drw",
        src="M1",
        tol=0.3,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.35, 0],
                    [6.35, 3.23],
                    [5.59, 3.99],
                    [5.59, 7.8],
                    [5.4, 8.0],
                    [5.4, 8.4],
                    [6.0, 8.56],
                    [6.35, 8.8],
                    [6.35, 14.4],
                    [6.1, 14.75],
                    [5.6, 14.91],
                    [5.27, 14.91],
                    [5.27, 15.93],
                    [5.1, 16.28],
                    [4.77, 16.43],
                    [0.3, 16.43],
                    [0, 16.25],
                ],
                colour="#bdbcb8",
                metal=True,
            )
        ],
    ),
    material="nickel-plated brass",
    colour="#bdbcb8",
    finish="polished nickel, fine knurl on the wide ring, turned rings on the front face",
    detail=["A thumb nut on a hub: the wide ring is finely knurled.", "A ground wire goes under the wide ring."],
    refs=[
        ("REAR", "both posts from behind"),
        ("M1", "outline from above"),
        ("D34", "both close up"),
        ("P19208", "nut, hub and screw on their own"),
    ],
    build=["Turn the outline.", "Knurl the wide ring with fine ridges."],
    unknown=["number of ridges"],
    maker_part="19208",
)
for i, x in ((1, 272.54), (2, 290.83)):
    P.put(
        "ground_post",
        f"ground.{i}",
        (RX(x), r8(57.15, "middle, above the desk")),
        "ground",
        f"Phono ground {i}",
        face="rear",
        face_y=Y0,
        manual_ref="p.8",
    )
P.part(
    "wall_screw",
    "Pan head screw in the rear wall",
    "screw",
    dict(dia=rear(5.1, "head", 0.3), h=est(10.1, "head and thread", 1.0)),
    dims=dict(
        head_h=o1(2.17, "head", 0.4), cross_w=r8(3.17, "cross", 0.3), thread_len=est(7.94, "5/16 in, usual for these mixers", 2)
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.3,
        base="tip of the thread, 7.94 inside the wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [1.0, 0.6],
                    [1.45, 1.6],
                    [1.45, 7.94],
                    [2.55, 7.94],
                    [2.55, 8.9],
                    [2.14, 9.7],
                    [1.27, 10.04],
                    [0, 10.11],
                ]
            )
        ]
        + CROSS(3.0, 0.75, 10.11, 1.2),
    ),
    material="steel, black zinc",
    colour="#19191b",
    finish="satin black, cross recess",
    refs=[("REAR", "all sixteen"), ("M8", "places"), ("D32", "two close up")],
    build=["Turn the head, cut the cross."],
    unknown=["screw type and length"],
)
for i, (x, z) in enumerate(
    (
        (81.28, 27.79),
        (132.08, 27.79),
        (160.02, 27.79),
        (193.04, 27.79),
        (211.43, 27.79),
        (9.9, 16.89),
        (34.8, 16.89),
        (29.72, 36.7),
        (54.6, 36.7),
        (57.33, 50.96),
        (77.29, 73.98),
        (103.88, 53.98),
        (234.75, 53.98),
        (132.08, 61.14),
        (160.02, 61.14),
        (193.04, 61.14),
    ),
    1,
):
    P.place("wall_screw", f"rear_screw_{i}", RX(x), Y0 + 7.94, r8(z), face="rear", rot=(23 * i) % 90)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
WHITE, GREY = "#d4d6d5", "#7c8180"
INK = {"#ffffff": WHITE, "#7c8180": GREY}
F = {q["id"]: q for q in json.load(open(f"{RAW}/work/topcD.json"))["features"]}
pts = lambda i, tol=0.02: [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in F[i]["pts"]], tol)]
box = lambda i: [F[i][k] for k in ("x0", "y0", "x1", "y1")]
for w in json.load(open(f"{RAW}/work/text_topD.json")):
    t = w["text"]
    r = [w["x0"], w["y0"], w["x1"], w["y1"]]
    if not (0 < w["y0"] < 355) or w["color"] not in INK or "MANUAL" in t:
        continue
    if t == "|":
        P.print(
            "printed_line",
            r,
            "M1",
            points=[[R2((r[0] + r[2]) / 2), r[1]], [R2((r[0] + r[2]) / 2), r[3]]],
            line_mm=0.3,
            color=GREY,
            what="middle mark of an EQ knob",
        )
        continue
    if not t.isascii():
        continue
    P.print(
        "printed_text",
        r,
        "M1",
        text=t,
        size_mm=R2(r[3] - r[1]),
        text_size=round(w["size_mm"], 2),
        color=INK[w["color"]],
        font=(
            "bold serif (drawn in Garamond Premier Bold Caption)"
            if w["size_mm"] > 6
            else "bold narrow sans (drawn in Trade Gothic Bold)"
        ),
    )
for x in (15.24, 62.23, 109.22, 156.21, 208.28):
    x0 = 199.3 if x > 200 else x - 8.94
    for t, y in (("HP", 243.88), ("L-H", 248.96), ("LP", 254.04)):
        P.print(
            "printed_text",
            [R2(x0 + OX), y, R2(x0 + OX + (4.68 if t == "L-H" else 4.58)), R2(y + 2.55)],
            "M1",
            text=t,
            size_mm=2.55,
            text_size=3.53,
            color=WHITE,
            font="bold narrow sans",
        )
for i in ("F304", "F315", "F326"):
    P.print("printed_icon", box(i), "M1", icon="sign for endless (a lying 8)", outline=pts(i, 0.01), color=GREY)
q = box("F285")
P.print(
    "printed_line",
    q,
    "M1",
    points=[[R2((q[0] + q[2]) / 2), q[1]], [R2((q[0] + q[2]) / 2), q[3]]],
    line_mm=0.35,
    color=GREY,
    what="middle mark of the TONE knob",
)
dots = [q for q in F.values() if q["fill"] == "#7c8180" and q["kind"] == "circle" and q["w"] < 1.2]
by = {}
for q in dots:
    by.setdefault(round(q["w"], 1), []).append([R2(q["x"]), R2(q["y"])])
for w, L in by.items():
    P.print(
        "printed_dots",
        [min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)],
        "M1",
        points=L,
        dot_mm=R2(next(q["w"] for q in dots if round(q["w"], 1) == w)),
        color=GREY,
    )
for i in [f"F{n}" for n in range(243, 252)]:
    P.print("printed_icon", box(i), "M1", icon="usb trident", outline=pts(i, 0.015), color=WHITE)
for n in list(range(261, 285)) + list(range(294, 304)):
    q = F[f"F{n}"]
    L = pts(q["id"])
    P.print("printed_line" if len(L) == 2 else "printed_path", box(q["id"]), "M1", points=L, line_mm=0.353, color=GREY)

# ---- printing on the rear, the front and the sides ---------------------------------------------------------------------------
RF = {q["id"]: q for q in json.load(open(f"{RAW}/work/rearD.json"))["features"]}
RW = "#dfe3e3"
rb = lambda i: [RF[i][k] for k in ("x0", "y0", "x1", "y1")]
rp = lambda i, tol=0.02: [[R2(a), R2(b)] for a, b in simplify([[p[0], p[1]] for p in RF[i]["pts"]], tol)]
for w in json.load(open(f"{RAW}/work/text_rearD.json")):
    if w["y1"] > 88 or w["color"] != "#ffffff" or "MANUAL" in w["text"]:
        continue
    r = [w["x0"], w["y0"], w["x1"], w["y1"]]
    t = w["text"]
    if t == "RANE CORPORATION":
        P.brand(r, "M8", "maker name in small letters", face="rear")
        continue
    P.print(
        "printed_text",
        r,
        "M8",
        face="rear",
        text="100-240V~50/60 Hz 20 WATTS" if t.startswith("100-240V") else t,
        size_mm=R2(r[3] - r[1]),
        text_size=round(w["size_mm"], 2),
        color=RW,
        **(dict(what="model name; leave it out or use a neutral name") if t == "MP2015" else {}),
    )
for n in range(3523, 3537):
    i = f"F{n}"
    L = rp(i)
    P.print(
        "printed_line" if len(L) == 2 else "printed_path",
        rb(i),
        "M8",
        face="rear",
        points=L,
        line_mm=0.5,
        color=RW,
        what="switch sign" if n in (3523, 3524, 3525, 3526) else "line that ties words, switches and sockets together",
    )
for i in ("F3546", "F3547"):
    P.print("printed_path", rb(i), "M8", face="rear", points=rp(i), line_mm=0.5, color=RW, what="frame round the OUTPUTS")
for i in ("F3544", "F3545"):
    P.print("printed_icon", rb(i), "M8", face="rear", icon="usb trident", outline=rp(i, 0.015), color=RW)
L = [[R2(RF[f"F{n}"]["x"]), R2(RF[f"F{n}"]["y"])] for n in range(3537, 3544)]
P.print(
    "printed_dots",
    [min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)],
    "M8",
    face="rear",
    points=L,
    dot_mm=1.02,
    color=RW,
)
P.brand([263.21 + OX, 68.11, 298.13 + OX, 80.56], "M8", "maker logo zone", face="rear")
P.brand(
    [230.5 + OX, 16.9, 258 + OX, 39.5],
    "M8",
    "approval marks (CSA, CE, bin, RCM): only on the later printing; leave blank",
    face="rear",
)
P.brand([126.9 + OX, 45.2, 177.7 + OX, 63.2], "M24", "maker logo zone", face="front")
P.print(
    "printed_text",
    [126.9 + OX, 30.6, 177.5 + OX, 40.3],
    "M24",
    face="front",
    text="MP2015",
    size_mm=9.7,
    text_size=13.9,
    color=WHITE,
    font="bold serif",
    what="model name; leave it out or use a neutral name",
)
P.print(
    "printed_text",
    [266.09 + OX, 15.77, 282.24 + OX, 18.92],
    "M24",
    face="front",
    text="PHONES",
    size_mm=3.15,
    text_size=4.23,
    color=WHITE,
)
for f in ("left", "right"):
    P.brand(
        [64.8, 29.5, 163.0, 64.8], "D2" if f == "left" else "D6", "maker sign engraved in the wood, 98 x 35; leave blank", face=f
    )

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check(
    "width over the wooden sides: rear photo (scale from the drawing) against the published 13.1 in", 333.1, 332.74, "SPEC", 0.5
)
P.check(
    "depth of the panel in the drawing, scale from its width of 12 in, against the published 14 in", T["F0"].h, 355.6, "SPEC", 0.3
)
P.check("desk to the top of the big knobs in the drawing against the published 4.3 in with knobs", 109.66, 109.22, "SPEC", 1.0)
P.check("distance LOW to MAIN knob: top photo against the drawing", 237.45, 237.49, "TOP", 0.3)

# ---- each piece on its own ---------------------------------------------------------------------------------------------------
for parts, n, shows in (
    ("knob_large", "14780", "the knob at an angle"),
    ("knob_medium", "14779", "the knob at an angle"),
    ("knob_small", "14778", "the knob at an angle"),
    ("knob_source", "14809", "the knob at an angle"),
    ("key", "22112", "the switch with its green light, without cap"),
    ("key", "22113", "the switch with its yellow light, without cap"),
    ("ground_post", "19208", "thumb nut, hub and screw"),
    (["rca_white", "rca_red"], "12058", "the block of four sockets"),
    ("foot", "17540", "the foot"),
    ("panel_screw", "20259", "the flat head screw"),
    ("pot_nut", "21996", "the whole pot with its threaded neck"),
    ("slide_3", "1943", "the switch"),
    ("wood_side", "22585", "one wooden side"),
    ("wood_side", "22586", "the other wooden side"),
):
    P.spare(parts, n, IMG[SPARE[n][0]], IMG[SPARE[n][0]], shows)

P.gaps = [
    "bottom: no picture of the underside was found. Two listings of used units (reverb.com 95596345, ebay.com 405750664728) may have one; both sites turn the tool away, so they were not opened and carry no view (the WARN of the checker on 2 images). Its screws, openings and labels are not known; the four feet come from the front drawing (x) and from their shift in the front and rear photos (y, within 3 mm).",
    "inside: no picture of the open unit was found.",
    'The manual gives the height as "8.3 cm" and "4.3 in" in one line: 4.3 in (109 mm with knobs) is right, the drawing and the photos agree. It gives the width as 33.3 cm and 13.1 in (332.7): 332.7 is used, the photo gives 333.1.',
    "The data sheet at the maker (mp2015_data.pdf) is a damaged file and could not be opened; the manual was used.",
    "The drawing has the wooden sides 12.7 mm thick; the rear photo shows 13.5 and a small gap. The photo was taken.",
    "Two versions of the rear printing exist: see identity.editions.",
    "SOURCE knob: the drawing has only a circle of 14.97 mm for it; the photos show a knob as wide as the small one that sits 2.7 mm lower. The photos were taken.",
    "The USB light is blue on two test photos; other colours were not seen.",
    "Depth of the counterbores, of the XLR cups and of the clover hole in the mic socket, and the length of all screws are estimates.",
    "The kind of wood is not named by the maker in the manual.",
]
P.brief = dict(
    summary="Four-channel rotary mixer: a low black steel case, 305 x 356 mm, between two brown wooden sides (333 mm over all), flat matt black panel with fine white and grey printing, 48 ribbed black knobs with spun aluminium caps in four sizes, 19 white square keys that light green, blue or amber, 8 small bright toggle switches and seven columns of 16 small bar lights. No faders.",
    start_from="RANE TTM57mkII packet of the same batch: same tray, front plate, RCA sockets, ground posts, combination socket, XLR, screws and foot. Knobs, keys, toggles, bar lights and wood are new.",
    new_shapes=[
        "Knob: black body with straight grooves at a pitch of 1.31 mm on every size, polished aluminium rim, turned top with a thin black line from the middle to the edge; it stands 3 mm over the panel on a bright nut.",
        "White translucent key, 8.5 mm square, 5.2 mm high, the whole cap lights.",
        "Wooden side with five slots of two lengths and three deep screw holes, mirrored on the other end.",
        "Toggle: pin with a round end in a bright collar that stands in a dark hole.",
    ],
)
P.play = [
    "SOURCE: USB A, PH/CD, AUX or USB B for each channel.",
    "GAIN, HIGH, MID, LOW: the EQ cuts to off at the left end and adds 6 dB at the right.",
    "Filter toggle: high pass, low and high together, low pass; the FILTER key switches it in, RESONANCE is one for all.",
    "MIX is the channel level (there are no faders), CUE sends it to the phones.",
    "SUB sends a channel to the submix, which has its own EQ, filter, level and cue.",
    "The isolator LOW, MID, HIGH works on the main mix with two crossover knobs; ACTIVE switches it in.",
    "FX LOOP on main or submix, FX ON, DRY to WET.",
    "SESSION IN from USB or AUX joins the mix, SESSION OUT is a record level.",
    "MIC with GAIN, TONE and DUCK.",
    "SPLIT puts cue left and mix right; PAN fades from cue to mix.",
]
for src, f in (("TOP", "flat"),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(src, f"work/{f}.json")
for k, f in (("HERO", "hero"), ("HERO2", "hero2"), ("REAR", "rear"), ("FRONT", "front"), ("D22", "d22"), ("TOP", "top")):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
