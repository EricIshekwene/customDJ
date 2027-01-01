"""Stanton SCS.3m DaMix packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder (sources.json and photo/). Coordinates: x right, y from the rear edge toward the player, z above the desk.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stanton-scs-3m-damix"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# 1. SOURCES ---------------------------------------------------------------------------------------------------------------
MAN = "manual/744b5cd7-272c-4932-9a88-d64fa4ed54d3.pdf"
BON, OD = "bonedo_Stanton_SCS3m_DaMix_", "odnd_stanton-scs3m-midi-controller-"
P.source("SPEC", MAN, page=64, title="SCS.3m manual, section 9: specifications")
P.source("TOPD", MAN, page=13, title="SCS.3m manual p.13: top view, line drawing", tag="drw", tol=0.4)
P.source(
    "UNDERD", MAN, page=8, title="SCS.3m manual p.8: underside with the back panel off, line drawing to scale", tag="drw", tol=0.3
)
P.source("KNOBD", MAN, page=7, title="SCS.3m manual p.7: taking the back panel off, quarter-turn knobs", tag="drw", tol=1.0)
P.source("REARD", MAN, page=19, title="SCS.3m manual p.19: rear panel", tag="drw", tol=1.0)
P.source(
    "FLAT",
    "futurecdn_11504aff307cd869cff6def50324731c.jpg",
    title="Maker picture straight from above, 4088 x 6144",
    tag="photo",
    tol=0.15,
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/stanton-scs3m/",
    title="Bonedo review: 216 x 120 x 35 mm, 1.2 kg, magnet strips at the sides",
    kind="page",
)
P.source("UNDER", BON + "Bodenplatte.jpg", title="Bonedo photo: underside", tag="photo", tol=0.3)
P.source("INSIDE", BON + "USB-Port.jpg", title="Bonedo photo: cable compartment with the back panel off", tag="photo", tol=0.6)
P.source("ANGLE", BON + "Frontshots.jpg", title="Bonedo photo: whole top at an angle", tag="photo", tol=0.3)
P.source("CORNER", BON + "LED_Pegelmeter.jpg", title="Bonedo photo: front left corner", tag="photo", tol=0.3)
P.source("XFADE", BON + "Crossfader.jpg", title="Bonedo photo: crossfader and MASTER key", tag="photo", tol=0.3)
P.source(
    "EQ",
    "Stanton_SCS3m_DaMix_EQ_und_Effektsektion_neu.jpg",
    title="Bonedo photo: rear half of the top, nearly straight down",
    tag="photo",
    tol=0.3,
)
P.source(
    "DECK",
    "Stanton_SCS3m_DaMix_Deckswitch-2048x1362.jpg",
    title="Bonedo photo: deck key and gain strip, right",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAR",
    "Stanton_SCS3m_DaMix_Fronthub__USB-Sideports_-2048x1453.jpg",
    title="Bonedo photo: rear wall with two USB sockets",
    tag="photo",
    tol=0.5,
)
P.source("BOX", "Stanton_SCS3m_DaMix_Lieferumfang-2048x1357.jpg", title="Bonedo photo: what is in the box")
P.source(
    "USEDL",
    OD + "2-ev2-c2-626fa8e19c4d9.jpg",
    title="Used unit, front left: side window, feet, cable notches",
    tag="photo",
    tol=0.7,
)
P.source("USEDL2", OD + "defect-ev2-c2-626fa784e77a0.jpg", title="Second used unit, front left", tag="photo", tol=0.7)
P.source("USEDB", OD + "defect-ev2-c2-626fa7859f0cf.jpg", title="Used unit from below, back panel on", tag="photo", tol=0.5)
P.source("USEDI", OD + "defect-ev2-c2-626fa7871507a.jpg", title="Used unit from below, back panel off", tag="photo", tol=0.5)
P.source("USEDI2", OD + "ev2-c2-626fa32ccc824.jpg", title="Third used unit from below, back panel off", tag="photo", tol=0.6)
P.source("LABEL", OD + "2-ev2-c2-626fa8e013ff4.jpg", title="Used unit: label on the back panel", tag="photo", tol=0.4)
P.source("CLOSE", "digitaldjtips_stanton-scs.3m-review.jpg", title="Digital DJ Tips photo: keys and strips close up")
P.source("JOINED", "digitaldjtips_stanton-scs-3m-review1.jpg", title="Digital DJ Tips photo: SCS.3m joined between two SCS.3d")
P.source("RENDER", "rekkerd_stanton_scs_3m.jpg", title="Maker picture, three-quarter view")

# 2. BODY ------------------------------------------------------------------------------------------------------------------
W, D, H = pub(120, "SPEC"), pub(216.5, "SPEC"), pub(35.25, "SPEC")
ZB = 9.2  # underside of the shell: 9.0 +- 0.3 from six photos of the top, 9.5 +- 0.4 from three photos of the underside
FOOT = photo(ZB, "UNDER", "underside of the shell above the desk; it stands on the four pads of the back panel", 0.3)
ZS = photo(13.3, "CORNER", "seam between upper and lower shell, on the front and on the rear", 0.35)
RAIL = 3.72
UNLIT, BLUE, RED = "#8c8378", "#2a80f0", "#ff2a34"
SHELL, GLOSS, BLACK = "#62625e", "#0d0d10", "#232325"
P.identity = dict(
    brand="Stanton",
    model="SCS.3m DaMix",
    maker="Stanton Magnetics",
    category="controller",
    decks=0,
    mixer_channels=2,
    year_released=pub(2009, "UNDER"),
    status="discontinued",
    colours=["dark grey metallic with a gloss black top"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.0, "FLAT", "corner of the outline seen from above; 2.0 at the rear, 2.7 at the front", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=H,
        weight_kg=pub(1.2, "SPEC", "called shipping weight in the manual; Bonedo gives 1.2 kg too"),
    ),
    feet=dict(count=4, dia_mm=None, note="four pads of the back panel, each with a let-in rubber face"),
    engine=dict(
        body_color=SHELL, face_color=SHELL, top_color=GLOSS, legend_color="#d9dde0", top_roughness=0.12, top_metalness=0.0
    ),
)
P.materials = [
    dict(
        part="shell: two side rails, front and rear bar, lower tray",
        material="plastic, painted (est)",
        finish="fine dark grey metallic",
        color=SHELL,
        src="CORNER",
    ),
    dict(
        part="top panel",
        material="clear plastic, black from behind (est: the lamp windows and signs lie under a clear layer)",
        finish="high gloss",
        color=GLOSS,
        src="EQ",
    ),
    dict(part="strip floors", material="film", finish="rough dark grey with rows of blue-grey dots", color="#3a3a3f", src="EQ"),
    dict(
        part="back panel",
        material="plastic with a soft-touch coat",
        finish="matt; the coat wears off on used units",
        color=BLACK,
        src="USEDI",
    ),
]
P.specs = dict(
    power="USB bus or 12 V DC adaptor",
    dc_input=dict(volt=pub(12, "SPEC"), amp=pub(1.5, "SPEC")),
    usb="USB 1.1, class compliant MIDI, built-in 4-port hub",
    controls=dict(buttons=pub(17, "SPEC"), sliders=pub(11, "SPEC"), level_meters=pub(2, "SPEC")),
    weight_kg=pub(1.2, "SPEC"),
    joining="units hold together by magnet strips in their sides (Bonedo); a cable between two units runs through the notches of the back panel",
    in_the_box="unit, 12 V adaptor, USB cable, manuals, Traktor LE card",
)
P.io = [
    dict(panel="rear", what="USB-A, hub", count=2),
    dict(panel="cable compartment", what="USB-A, hub", count=2),
    dict(panel="cable compartment", what="USB-B, to the computer", count=1),
    dict(panel="cable compartment", what="DC 12 V jack", count=1),
]


# 3. SHAPES ----------------------------------------------------------------------------------------------------------------
def fillet(P0, R):
    """round the corners of a polygon; R = one radius or one for each corner"""
    out, n = [], len(P0)
    for i, b in enumerate(P0):
        r = R[i] if isinstance(R, (list, tuple)) else R
        a, c = P0[i - 1], P0[(i + 1) % n]
        u, v = [(a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])]
        lu, lv = math.hypot(*u), math.hypot(*v)
        if r < 0.05 or lu < 1e-6 or lv < 1e-6:
            out.append([round(b[0], 3), round(b[1], 3)])
            continue
        u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        t = min(r / math.tan(half), 0.49 * lu, 0.49 * lv)
        r = t * math.tan(half)
        m = (u[0] + v[0], u[1] + v[1])
        lm = math.hypot(*m)
        q = r / math.sin(half)
        cx, cy = b[0] + m[0] / lm * q, b[1] + m[1] / lm * q
        a0, a1 = math.atan2(b[1] + u[1] * t - cy, b[0] + u[0] * t - cx), math.atan2(b[1] + v[1] * t - cy, b[0] + v[0] * t - cx)
        turn = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(cx + r * math.cos(a0 + turn * k / 5), 3), round(cy + r * math.sin(a0 + turn * k / 5), 3)] for k in range(6)
        ]
    return out


def bowed(w, d, sag, r):
    """a strip: straight long sides, short ends that swell outward by sag, rounded corners; centre at 0, 0. The long side is the larger one."""
    a, b = min(w, d) / 2, max(w, d) / 2
    arc = [[a * u, -b + sag * u * u] for u in (-1, -0.6, -0.3, 0, 0.3, 0.6, 1)]
    q = arc + [[-x, -y] for x, y in arc]
    q = fillet(q, [r, 0, 0, 0, 0, 0, r] * 2)
    return q if d >= w else [[-y, x] for x, y in q]


rect = lambda w, d, r: fillet([[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]], r)
box4 = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
shift = lambda Q, x, y: [[round(a + x, 3), round(b + y, 3)] for a, b in Q]
DEEP, KEYDEEP, PANEL = 1.3, 0.5, 2.0


# the wells of the top, rim to rim: [x0, x1, y0, y1], read on the maker picture; the right half mirrors the left within 0.3 mm
def both(x0, x1, y0, y1):
    return [(x0, x1, y0, y1), (120 - x1, 120 - x0, y0, y1)]


STRIPS = {}  # id: (x, y, w, d, kind)


def well(q):
    return (round((q[0] + q[1]) / 2, 2), round((q[2] + q[3]) / 2, 2), round(q[1] - q[0], 2), round(q[3] - q[2], 2))


GAIN = [well(q) for q in both(7.7, 58.05, 26.47, 42.8)]
EQS = [
    well((a, b, 44.86, 96.5))
    for a, b in ((11.06, 24.96), (27.49, 41.39), (43.92, 57.85), (62.47, 76.40), (78.91, 92.89), (95.40, 109.3))
]
CHAN = [well(q) for q in both(10.6, 25.8, 112.88, 166.6)]
XF = well((18.39, 101.78, 187.37, 205.62))
DECKK = [well(q) for q in both(7.8, 31.55, 9.97, 21.38)]
FXK, EQK = [well(q) for q in both(7.37, 27.5, 99.05, 110.31)], [well(q) for q in both(33.95, 54.14, 99.02, 110.35)]
BANK = [[well(q) for q in both(35.58, 52.77, y, y + 11.37)] for y in (114.57, 127.95, 141.33, 154.7)]
PHONE, MASTER = [well(q) for q in both(16.04, 38.23, 170.79, 182.2)], well((50.95, 69.15, 170.79, 182.21))
SAG = dict(gain=(1.1, 3.4), eq=(0.9, 3.2), chan=(0.9, 3.4), xf=(1.2, 3.6))
KEYR = 2.6


def openings(inset):
    q = []
    for L, k in (([GAIN[0], GAIN[1]], "gain"), (EQS, "eq"), (CHAN, "chan"), ([XF], "xf")):
        q += [
            shift(bowed(w - 2 * inset, d - 2 * inset, SAG[k][0], SAG[k][1] - 0.7 * inset), x - 60, y - 108.0) for x, y, w, d in L
        ]
    q += [
        shift(rect(w - 2 * inset, d - 2 * inset, KEYR - 0.8 * inset), x - 60, y - 108.0)
        for x, y, w, d in DECKK + FXK + EQK + sum(BANK, []) + PHONE + [MASTER]
    ]
    return q


# 4. PIECES: the case ------------------------------------------------------------------------------------------------------
BARD = photo(5.3, "FLAT", "from the outer edge to the bright chamfer of the black panel; 5.3 at the rear, 5.8 at the front", 0.2)
TALL = H - FOOT
hz = lambda z: round(z - ZB, 2)
T = float(TALL)
RO = fillet([[-108.25, 0], [-108.25, T], [108.25, T], [108.25, 0]], [2.2, 4.5, 4.5, 2.2])
WIN = lambda grow=0: fillet(
    [
        [-102.05 - grow, hz(15.4) - grow],
        [-102.05 - grow, hz(31.1) + grow],
        [103.35 + grow, hz(31.1) + grow],
        [103.35 + grow, hz(15.4) - grow],
    ],
    [1.2, 3.2, 3.2, 1.2],
)
P.part(
    "side_rail",
    "Side rail with its long window",
    "chassis",
    dict(w=photo(RAIL, "FLAT", "outer edge to the seam beside the panel", 0.2), d=D, h=TALL),
    dims=dict(
        window_y0=photo(6.2, "CORNER", "from six photos solved together", 0.3),
        window_y1=photo(211.6, "CORNER", "from six photos solved together", 0.3),
        window_z0=photo(15.4, "CORNER", "above the desk", 0.3),
        window_z1=photo(31.1, "CORNER", "above the desk", 0.3),
        window_depth=photo(1.5, "CORNER", "from the ledge below the strip", 0.5),
        end_radius_top=photo(4.5, "CORNER", "the flat front starts at z 31.3", 0.6),
        end_radius_bottom=photo(2.2, "CORNER", "read by eye", 0.8),
    ),
    look=dict(type="chassis"),
    profile=dict(
        c="photo",
        src="CORNER",
        tol=0.4,
        base="underside of the shell",
        solids=[dict(side=RO, w=RAIL, round=0.4), dict(side=WIN(), w=3.0, at=[-RAIL / 2, 0, 0], cut=True)],
    ),
    material="plastic, painted (est)",
    colour=SHELL,
    finish="fine dark grey metallic paint",
    detail=[
        "Both long edges of the top are broken by about 0.9 mm; the inner edge meets the bars and the panel at a fine dark seam.",
        "The window is a shallow recess with a dark strip in it; a ledge stays free below the strip.",
    ],
    refs=[
        ("CORNER", "front end, window, ledge"),
        ("USEDL", "whole left side"),
        ("UNDER", "right side with the same window"),
        ("FLAT", "width and ends from above"),
    ],
    build=["Pull the end outline over 3.72 mm.", "Cut the window 1.5 mm deep into the outer face.", "Break the edges by 0.4 mm."],
    unknown=["how the magnets sit behind the strip"],
)
P.part(
    "side_strip",
    "Dark strip in the side window (the magnet side)",
    "strip",
    dict(
        w=est(0.6, "thickness of a let-in strip, not seen", 0.3),
        d=photo(205.2, "CORNER", "window less a fine gap", 0.4),
        h=photo(14.1, "CORNER", "from the fine line above the ledge to the top of the window", 0.5),
    ),
    look=dict(type="strip"),
    profile=dict(
        c="photo",
        src="CORNER",
        tol=0.5,
        base="z 16.95 above the desk",
        solids=[dict(side=fillet([[-102.6, 0], [-102.6, 14.1], [102.6, 14.1], [102.6, 0]], [0.4, 3.1, 3.1, 0.4]), w=0.6)],
    ),
    material="plastic (est)",
    colour="#3b3c3d",
    finish="satin dark grey",
    detail=[
        "Units are joined at these sides by magnets (Bonedo); nothing of them is seen from outside.",
        "On the maker picture from above the right strip stands out of the side by 0.65 mm from y 6.8 to 209.7; on the real photos of a single unit it does not.",
    ],
    refs=[
        ("CORNER", "strip, ledge and end of the window"),
        ("USEDL2", "the whole strip"),
        ("FLAT", "right strip standing out", [3180, 1230, 3210, 4990]),
        ("BONEDO", "magnet strips at the sides"),
    ],
    build=["Thin plate with rounded upper corners.", "Set it 1.0 mm behind the outer face of the rail."],
    unknown=["magnets: number, size and place"],
)
BY0, BY1 = float(BARD), 210.7
bar = lambda y0, y1, front: fillet(
    [[y0 - 108.25, 0], [y0 - 108.25, 21.85], [y1 - 108.25, 21.85], [y1 - 108.25, 0]],
    [0, 0.3 if front else 4.5, 4.5 if front else 0.3, 0],
)
P.part(
    "upper_shell",
    "Upper shell: rear bar, front bar and the body under the panel",
    "chassis",
    dict(w=photo(112.56, "FLAT", "between the two rails", 0.4), d=D, h=photo(21.85, "CORNER", "seam to top face", 0.4)),
    dims=dict(
        rear_bar_d=BARD,
        front_bar_d=photo(5.8, "FLAT", "front edge to the panel", 0.2),
        bar_radius=photo(4.5, "CORNER", "flat part ends at z 31.3, top face starts about 4.5 mm in", 0.6),
        usb_hole_w=photo(12.7, "REAR", "left 11.8, right 12.7 on the photo", 0.6),
        usb_hole_h=photo(7.3, "REAR", "z 13.5 to 20.9", 0.4),
    ),
    look=dict(type="chassis"),
    profile=dict(
        c="photo",
        src="CORNER",
        tol=0.5,
        base="seam, z 13.4 above the desk",
        solids=[
            dict(side=bar(0, BY0, False), w=112.5),
            dict(side=bar(BY1, 216.5, True), w=112.5),
            dict(box=[112.5, 205.6, 9.2], at=[0, -0.25, 10.6]),
            dict(box=[12.7, 10, 7.4], r=0.3, at=[20.2 - 60, -108.25, 0.1], cut=True),
            dict(box=[12.7, 10, 7.4], r=0.3, at=[99.8 - 60, -108.25, 0.1], cut=True),
        ],
    ),
    material="plastic, painted (est)",
    colour=SHELL,
    finish="fine dark grey metallic paint",
    detail=["The two USB openings of the rear stand on the seam line: their lower edge is the lower shell."],
    refs=[("CORNER", "front bar, seam and radius"), ("REAR", "rear bar with the two openings"), ("FLAT", "bars from above")],
    build=[
        "Pull the two bar outlines along the width.",
        "Join them with the body below the panel.",
        "Cut the two USB openings through the rear bar.",
    ],
    unknown=["inner ribs and circuit board: no picture of the inside above the cable compartment"],
)
# lower tray: read from the underside drawing (scale 8.12 px per mm, unit between the rails = px 240 to 1154), heights from three photos of the underside
S = 8.12
ux = lambda px: round(60 - ((px - 240) / S + RAIL), 3)  # seen from below: left in the drawing is right on the unit
uy = lambda py: round((py - 86) / S - 108.25, 3)
Q = lambda pts, r=0: fillet([[ux(a), uy(b)] for a, b in pts], r)
flip = lambda pts: [(1394 - a, b) for a, b in pts]


def two(pts, r=0):
    return [Q(pts, r), Q(flip(pts), r[::-1] if isinstance(r, list) else r)]


ZP = 2.3
tz = lambda z: round(z - ZP, 2)
FLOOR = 22.4
PLUS = [
    (460, 139),
    (936, 139),
    (936, 356),
    (1140, 356),
    (1140, 1574),
    (936, 1574),
    (936, 1783),
    (460, 1783),
    (460, 1574),
    (256, 1574),
    (256, 356),
    (460, 356),
]
PADR = [(262, 172), (466, 172), (466, 268), (372, 362), (262, 362)]
PADF = [(262, 1568), (370, 1568), (464, 1658), (464, 1757), (262, 1757)]
up = lambda xy, z, holes=None, to=FLOOR: dict(xy=xy, h=round(to - z, 2), at=[0, 0, tz(z)], **({"holes": holes} if holes else {}))
LIP = rect(112.5, 216.4, 0.8)
tray = [
    up(LIP, ZB, [Q(PLUS, 1.2)], 13.25),
    up(rect(112.4, 205.0, 0.5), 13.25, [Q(PLUS, 1.2)], 24.0),
    dict(box=[112.4, 205.0, 1.5], at=[0, 0, tz(FLOOR)]),
]
tray += [
    up(
        Q(
            [(500, 225), (900, 225), (900, 268), (1018, 406), (1018, 462), (377, 462), (377, 406), (500, 268)],
            [2, 2, 3, 3, 0.4, 0.4, 3, 3],
        ),
        8.1,
    )
]
tray += [
    up(
        Q([(460, 139), (936, 139), (936, 226), (460, 226)]),
        12.6,
        [Q([(553, 146), (666, 146), (666, 176), (553, 176)]), Q([(731, 146), (842, 146), (842, 176), (731, 176)])],
    )
]
for a, b in ((541, 677), (719, 854)):
    tray += [
        up(
            Q([(a, 146), (b, 146), (b, 188), (a, 188)], 0.6),
            11.6,
            [Q([(a + 12, 146.5), (b - 12, 146.5), (b - 12, 176), (a + 12, 176)])],
            12.7,
        )
    ]
RIBS = [(362, 462), (498, 618), (660, 781), (823, 944), (985, 1107)]
for y0, y1 in RIBS:
    for z, x1, to in (
        (8.4, 333, 9.0),
        (8.8, 340, 9.8),
        (9.7, 345, 13.8),
    ):  # the edge toward the compartment is round, about 1.5 mm
        tray += [up(q, z, None, to) for q in two([(281, y0), (x1, y0), (x1, y1), (281, y1)], 1.2)]
tray += [up(q, 13.7) for q in two([(262, 356), (345, 356), (345, 1170), (262, 1170)])]
KNOBPL = [(281, 1167), (470, 1167), (470, 1538), (677, 1538), (677, 1729), (281, 1729)]
tray += [up(q, 8.8) for q in two(KNOBPL, [1, 4.2, 0.4, 0.8, 0.4, 0.4])]
tray += [
    up(Q([(677, 1530), (718, 1530), (718, 1783), (677, 1783)]), 13.0),
    up(Q([(460, 1729), (936, 1729), (936, 1783), (460, 1783)]), 13.0),
]
tray += [up(q, ZP) for q in two(PADR, [5, 5, 3.4, 3.4, 5]) + two(PADF, [5, 3.4, 3.4, 5, 5])]
SCREWS = [(300, 318), (1094, 318), (300, 1611), (1094, 1611)]
MID = [(300, 965), (1094, 965)]
tray += [dict(cyl=[5.6, 9], at=[ux(a), uy(b), -0.5], cut=True) for a, b in SCREWS] + [
    dict(cyl=[4.6, 7], at=[ux(a), uy(b), tz(13.7) - 0.5], cut=True) for a, b in MID
]
SOCK = dict(
    usb_a_1=(462, 12.4, 4.7, 16.0), usb_a_2=(592, 12.4, 4.7, 16.0), usb_b=(804, 11.8, 10.9, 14.95), dc=(917.5, 9.2, 11.1, 15.2)
)
tray += [dict(box=[w + 0.3, 9, h + 0.3], at=[ux(px), uy(462), tz(z - h / 2 - 0.15)], cut=True) for px, w, h, z in SOCK.values()]
tray += [
    dict(cyl=[4.8, 0.5], at=[0, 58.9 - 108.25, tz(FLOOR - 0.5)]),
    dict(cyl=[4.8, 0.5], at=[0, 164.8 - 108.25, tz(FLOOR - 0.5)]),
]
P.part(
    "lower_tray",
    "Lower shell with the cable compartment",
    "chassis",
    dict(
        w=photo(112.56, "FLAT", "between the two rails", 0.4),
        d=D,
        h=photo(21.7, "INSIDE", "pads to the floor of the compartment and its closure", 1.2),
    ),
    dims=dict(
        lip_z=FOOT,
        pad_z=photo(ZP, "INSIDE", "top of the four metal-coloured pads above the desk", 0.6),
        socket_block_z=photo(8.1, "INSIDE", "above the desk", 0.8),
        rib_z=photo(8.4, "INSIDE", "above the desk", 1.1),
        knob_plate_z=photo(8.8, "USEDI", "above the desk", 1.3),
        notch_floor_z=photo(13.7, "INSIDE", "above the desk", 1.0),
        floor_z=photo(FLOOR, "INSIDE", "above the desk", 0.8),
        rib_pitch=drw(20.0, "UNDERD", "four ribs on each side", 0.3),
        notch_w=drw(5.2, "UNDERD", "cable notch between two ribs", 0.3),
        pad_w=drw(25.1, "UNDERD", "each pad", 0.3),
        pad_d=drw(23.4, "UNDERD", "each pad", 0.3),
        rear_window_w=drw(13.7, "UNDERD", "two openings behind the socket block", 0.3),
        front_channel_w=drw(5.0, "UNDERD", "cable channel to the front", 0.3),
    ),
    look=dict(type="chassis"),
    profile=dict(
        c="drw",
        src="UNDERD",
        tol=0.4,
        what="places from the drawing, heights from photos (each +-0.6 to 1.3)",
        base="top of the pads, 2.3 above the desk",
        solids=tray,
    ),
    material="plastic, painted (est)",
    colour=SHELL,
    finish="fine dark grey metallic paint",
    detail=[
        "Each side has four cable ribs with notches between them; a small arrow stands raised in every notch of the drawing.",
        "The socket block carries a raised USB trident at x 73 to 63, y 38.6 and a power sign (ring with a bar, 4.7 mm) at x 33.2, y 39.9; both are only relief.",
        "Two openings behind the block let a cable out to the rear, a 5 mm channel leads one to the front.",
        "Edges are rounded by about 1 mm throughout.",
    ],
    refs=[
        ("UNDERD", "all places"),
        ("INSIDE", "block, ribs and heights"),
        ("USEDI", "whole compartment straight from below"),
        ("USEDI2", "third unit"),
    ],
    build=[
        "Lip plate with the cross-shaped opening.",
        "Add floor, socket block, ribs, knob plates and pads at their heights.",
        "Cut sockets, screw holes and the channel.",
        "Round the edges by 1 mm.",
    ],
    unknown=["wall thickness", "depth of the screw holes"],
)
# top panel in five layers: floor plate, three steps of the sloping well walls, surface
LAY = [
    (0, PANEL - DEEP, None),
    (PANEL - DEEP, 0.45, 1.0),
    (PANEL - DEEP + 0.45, 0.45, 0.7),
    (PANEL - DEEP + 0.9, 0.25, 0.35),
    (PANEL - DEEP + 1.15, 0.15, 0.0),
]
EDGE = shift(rect(112.4, 205.3, 0.6), 0, 0)
P.part(
    "top_panel",
    "Gloss black top panel with all wells",
    "plate",
    dict(
        w=photo(112.4, "FLAT", "between the rails", 0.3),
        d=photo(205.4, "FLAT", "y 5.3 to 210.7", 0.3),
        h=est(PANEL, "usual thickness; only the well depth is seen", 0.7),
    ),
    dims=dict(
        strip_depth=photo(
            DEEP,
            "CORNER+XFADE+REAR",
            "dots lie 1.0 mm below the lamp windows in two photos; the front wall of the gain strip gives 1.3",
            0.4,
        ),
        key_depth=est(
            KEYDEEP,
            "its floor is black and gives no mark; the lit signs in six key wells, each seen from two or three sides, lie 0.2 mm (+-0.3) below the lamps, as print behind a clear panel with wells about 0.5 deep would",
            0.4,
        ),
        wall_run=photo(1.0, "FLAT", "sloping wall seen from above, 1.0 to 1.4 all round", 0.2),
        edge_chamfer=photo(0.4, "FLAT", "bright line round the panel", 0.15),
    ),
    look=dict(type="plate"),
    profile=dict(
        c="photo",
        src="FLAT",
        tol=0.3,
        base="2 mm below the top face",
        solids=[
            dict(xy=EDGE, h=round(h, 2), at=[0, 0, round(z, 2)], **({} if ins is None else {"holes": openings(ins)}))
            for z, h, ins in LAY
        ],
    ),
    material="plastic",
    colour=GLOSS,
    finish="high gloss",
    detail=[
        "One moulded piece; every strip and key is a well with a sloping wall of about 1 mm run and rounded edges.",
        "The short ends of the strips swell outward by about 1 mm.",
        "A narrow chamfer round the edge catches the light.",
    ],
    refs=[
        ("FLAT", "all wells"),
        ("TOPD", "the same wells as lines"),
        ("EQ", "real unit, rear half"),
        ("CORNER", "depth and gloss"),
        ("CLOSE", "wells at a low angle"),
    ],
    build=[
        "Plate with 28 openings.",
        "Slope their walls: the steps in the profile stand for one smooth, rounded wall.",
        "Close them with the strip floors (1.3 deep) and key floors (0.5 deep, estimate).",
    ],
    unknown=["true thickness"],
)

# 5. PIECES: strips, keys, lamps ---------------------------------------------------------------------------------------------
DOT, FLOORC = "#5f8a96", "#35353a"


def strip_part(id, name, q, k, dots, refs):
    x, y, w, d = q
    P.part(
        id,
        name,
        "strip",
        dict(w=photo(w - 2, "FLAT", "floor of the well", 0.25), d=photo(d - 2, "FLAT", "floor of the well", 0.25)),
        dims=dict(
            opening_w=photo(w, "FLAT", "rim to rim", 0.2),
            opening_d=photo(d, "FLAT", "rim to rim", 0.2),
            opening_corner_r=photo(SAG[k][1], "FLAT", "read by eye", 0.6),
            end_swell=photo(SAG[k][0], "FLAT", "how far the short ends bow out", 0.3),
            depth=photo(DEEP, "CORNER+XFADE", "below the top face", 0.4),
            **dots,
        ),
        look=dict(type="touch_strip", style="matt film with dots", light=RED),
        profile=dict(
            c="photo",
            src="FLAT",
            tol=0.3,
            base="top face",
            solids=[dict(xy=bowed(w - 1.9, d - 1.9, SAG[k][0], SAG[k][1] - 0.7), h=0.3, at=[0, 0, -DEEP])],
        ),
        material="film on the touch board (est)",
        colour=FLOORC,
        finish="rough, dark grey, rows of blue-grey dots",
        detail=[
            "The floor is level; the dots are printed.",
            "The maker picture shows an early unit with another dot field; the numbers here are from photos of units that were sold.",
        ],
        motion=None,
        refs=[("FLAT", "well"), *refs],
        build=["Flat floor with the outline of the well.", "Print the dots."],
    )


strip_part(
    "strip_gain",
    "Gain strip, floor",
    GAIN[0],
    "gain",
    dict(
        dot_dia=photo(0.8, "DECK", "", 0.1),
        dot_pitch_x=photo(1.545, "DECK", "15 + 15 columns", 0.02),
        dot_pitch_y=photo(1.6, "DECK", "8 rows", 0.03),
        centre_gap=photo(3.0, "DECK", "between the two middle columns", 0.1),
    ),
    [("DECK", "dots of the right strip"), ("EQ", "both strips")],
)
strip_part(
    "strip_eq",
    "EQ / FX strip, floor",
    EQS[0],
    "eq",
    dict(
        dot_dia=photo(0.8, "EQ", "", 0.1),
        dot_pitch_x=photo(1.59, "EQ", "7 columns", 0.02),
        dot_pitch_y=photo(1.573, "EQ", "15 + 15 rows", 0.02),
        centre_gap=photo(3.15, "EQ", "between the two middle rows", 0.1),
    ),
    [("EQ", "dots of all six strips"), ("ANGLE", "at an angle")],
)
strip_part(
    "strip_channel",
    "Channel fader strip, floor",
    CHAN[0],
    "chan",
    dict(
        dot_dia=photo(0.8, "ANGLE", "", 0.12),
        dot_pitch_x=photo(1.695, "ANGLE", "7 columns", 0.03),
        dot_pitch_y=photo(1.627, "ANGLE", "15 + 16 rows, the first and the last cut by the round end", 0.03),
        centre_gap=photo(3.2, "ANGLE", "between the two middle rows", 0.15),
    ),
    [("ANGLE", "dots of both strips"), ("CLOSE", "low angle")],
)
strip_part(
    "strip_xf",
    "Crossfader strip, floor",
    XF,
    "xf",
    dict(
        dot_dia=photo(0.85, "XFADE", "", 0.1),
        dot_pitch_x=photo(1.75, "XFADE+ANGLE", "6 + 16 + 16 + 6 columns", 0.02),
        dot_pitch_y=photo(1.69, "XFADE", "9 rows", 0.02),
        centre_gap=photo(3.45, "XFADE", "between the two middle columns; the two outer gaps are the same", 0.1),
    ),
    [("XFADE", "left half"), ("ANGLE", "right half"), ("CORNER", "left end")],
)


def key_part(id, name, q, refs, light, extra=()):
    x, y, w, d = q
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(w - 1.9, "FLAT", "floor of the well", 0.3),
            d=photo(d - 1.9, "FLAT", "floor of the well", 0.3),
            h=est(0.0, "a touch key: a level floor, nothing stands up", 0.1),
            corner_r=photo(1.8, "FLAT", "read by eye", 0.5),
        ),
        dims=dict(
            opening_w=photo(w, "FLAT", "rim to rim", 0.2),
            opening_d=photo(d, "FLAT", "rim to rim", 0.2),
            opening_corner_r=photo(KEYR, "FLAT", "read by eye", 0.5),
            depth=est(KEYDEEP, "see the top panel", 0.4),
        ),
        look=dict(type="button", style="touch well, gloss black", light=light, cap_color=GLOSS),
        light=dict(colour=light, where="only its sign lights: blue, red or both together (purple), dim or bright"),
        profile=dict(
            c="photo",
            src="FLAT",
            tol=0.3,
            base="top face",
            solids=[dict(xy=rect(w - 1.8, d - 1.8, 1.9), h=round(DEEP - KEYDEEP, 2), at=[0, 0, -DEEP])],
        ),
        material="the panel itself",
        colour=GLOSS,
        finish="high gloss",
        detail=["Touch only: no moving piece, no gap round it.", *extra],
        refs=[("FLAT", "well and sign"), *refs],
        build=["Level gloss floor about 0.5 mm below the top face (estimate), in one piece with the panel."],
    )


key_part(
    "key_deck",
    "Deck key (A/C, B/D)",
    DECKK[0],
    [("EQ", "both keys"), ("DECK", "right key close up")],
    BLUE,
    ["Two letters, one at each end; the active one is lit, the other is grey."],
)
key_part("key_mode", "Mode key (FX, EQ)", FXK[0], [("EQ", "all four keys"), ("CLOSE", "low angle")], BLUE)
key_part("key_bank", "Function key", BANK[0][0], [("ANGLE", "all eight keys"), ("CLOSE", "low angle")], BLUE)
key_part("key_phones", "Headphone key", PHONE[0], [("XFADE", "left key"), ("ANGLE", "both keys")], BLUE)
key_part(
    "key_master",
    "MASTER key",
    MASTER,
    [("XFADE", "key with its sign behind it"), ("ANGLE", "at an angle")],
    BLUE,
    ["Its lit sign stands behind the key on the panel, not in the well."],
)


def lamp(id, name, w, d, r, refs, z=0.05, colour=UNLIT, lit=RED, kind="lens", tol=0.2, detail=()):
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, "FLAT", "lit window", tol),
            d=photo(d, "FLAT", "lit window", tol),
            h=est(z, "flush with the face, given a trace of height to be seen", 0.05),
        ),
        look=dict(type="lens"),
        light=dict(colour=lit, where="the whole window; blue, red or purple"),
        profile=dict(c="photo", src="FLAT", tol=tol, base="the face it lies in", solids=[dict(xy=rect(w, d, r), h=z)]),
        material="clear window under the gloss",
        colour=colour,
        finish="flush; light brown-grey when off",
        detail=["Seen at a low angle each lamp looks like a short light pipe down through the panel.", *detail],
        refs=[("FLAT", "lit"), *refs],
        build=["Flat window flush in the panel; give it the lit or the unlit colour."],
    )


lamp("lamp_eq", "Lamp of an EQ or channel strip", 2.4, 1.8, 0.45, [("EQ", "lit and unlit"), ("ANGLE", "lit row")])
lamp("lamp_gain", "Lamp of a gain strip", 1.8, 2.6, 0.4, [("EQ", "lit and unlit"), ("DECK", "unlit")])
lamp("lamp_xf", "Lamp of the crossfader", 1.75, 2.2, 0.45, [("XFADE", "lit and unlit"), ("ANGLE", "one lit")])
lamp("sign_mode", "Lit field of a mode key", 2.8, 7.65, 0.9, [("EQ", "FX blue, EQ red, dark letters")], lit=BLUE, colour=BLUE)
lamp(
    "sign_bank",
    "Lit field of a function key",
    2.87,
    3.82,
    0.75,
    [("ANGLE", "all eight"), ("CLOSE", "blue and red")],
    lit=BLUE,
    colour=BLUE,
)
lamp(
    "sign_master", "Lit field MASTER", 12.82, 2.62, 1.3, [("XFADE", "lit, dark letters"), ("ANGLE", "lit")], lit=BLUE, colour=BLUE
)
MY = [171.9, 177.25, 182.8, 188.1, 193.45, 198.7, 204.0]
MC = ["#ff3b28", "#ff8a1c"] + ["#8fd01e"] * 5
P.part(
    "meter",
    "Level meter, seven lamps",
    "lens",
    dict(
        w=photo(2.0, "CORNER", "one lamp", 0.15),
        d=photo(33.8, "FLAT", "first to last lamp, outer edges", 0.2),
        h=est(0.05, "flush", 0.05),
    ),
    dims=dict(
        lamp_w=photo(2.0, "CORNER", "", 0.15),
        lamp_d=photo(1.7, "CORNER", "", 0.15),
        pitch=photo(5.35, "FLAT", "mean of six steps, 5.25 to 5.55", 0.05),
    ),
    look=dict(type="led_meter", style="separate flush lamps"),
    light=dict(colour=MC[-1], where="from the rear: one red, one orange, five green"),
    profile=dict(
        c="photo",
        src="FLAT",
        tol=0.2,
        base="top face",
        solids=[
            dict(xy=rect(2.0, 1.7, 0.4), h=0.05, at=[0, round(y - 187.95, 2), 0], colour=c, glow=0.8) for y, c in zip(MY, MC)
        ],
    ),
    material="clear windows under the gloss",
    colour=MC[-1],
    finish="flush",
    refs=[("CORNER", "left meter lit, colours"), ("FLAT", "both meters")],
    build=["Seven flush windows in one row."],
)

# 6. PIECES: sockets, back panel, underside -----------------------------------------------------------------------------------
SHELLC = "#b9b9b4"


def usb_a(id, name, w, h, src, refs):
    P.part(
        id,
        name,
        "socket",
        dict(
            w=photo(w, src, "opening", 0.6),
            hgt=photo(h, src, "opening", 0.4),
            protrude=est(0.05, "does not stand out of the wall", 0.3),
        ),
        look=dict(type="socket", style="usb_a"),
        dims=dict(
            tongue_w=est(11.1, "USB-A standard", 0.2),
            tongue_h=est(1.84, "USB-A standard", 0.1),
            shell_w=est(12.5, "USB-A standard, inside of the metal shell", 0.1),
            shell_h=est(5.12, "USB-A standard, inside of the metal shell", 0.1),
        ),
        profile=dict(
            c="est",
            src="REAR",
            tol=0.4,
            base="the wall, heights into the wall are negative",
            solids=[
                dict(xy=rect(12.6, 6.0, 0.4), holes=[rect(12.1, 5.12, 0.3)], h=8.5, at=[0, 0.4, -8.6], metal=True, colour=SHELLC),
                dict(box=[11.1, 1.84, 7.6], at=[0, 0.1, -8.6], colour="#f2f2ee"),
                dict(box=[12.4, 5.8, 0.3], at=[0, 0.4, -8.8], colour="#1a1a1a"),
            ],
        ),
        material="steel shell, white tongue",
        colour="#f2f2ee",
        finish="bright metal, four gold contacts",
        standard="usb-a-receptacle",
        refs=refs,
        build=["Metal frame, white tongue, dark floor."],
    )


usb_a("usb_a_rear", "USB-A socket, rear wall", 12.4, 7.3, "REAR", [("REAR", "both sockets"), ("REARD", "rear panel")])
usb_a("usb_a_inner", "USB-A socket, cable compartment", 12.4, 4.7, "INSIDE", [("INSIDE", "both sockets"), ("UNDERD", "place")])
P.part(
    "usb_b",
    "USB-B socket, cable compartment",
    "socket",
    dict(w=photo(11.8, "INSIDE", "opening", 0.4), hgt=photo(10.9, "INSIDE", "opening", 0.4), protrude=est(0.05, "flush", 0.3)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        c="photo",
        src="INSIDE",
        tol=0.4,
        base="the wall",
        solids=[
            dict(
                xy=rect(11.7, 10.8, 0.3),
                holes=[fillet([[-4.2, -3.9], [-2.6, -4.9], [2.6, -4.9], [4.2, -3.9], [4.2, 3.9], [-4.2, 3.9]], 0.2)],
                h=8.5,
                at=[0, 0, -8.6],
                colour=SHELLC,
                metal=True,
            ),
            dict(box=[5.6, 3.2, 7.6], at=[0, -0.2, -8.6], colour="#f2f2ee"),
            dict(box=[11.6, 10.6, 0.3], at=[0, 0, -8.8], colour="#1a1a1a"),
        ],
    ),
    material="steel shell, white insert",
    colour="#f2f2ee",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("INSIDE", "close up"), ("UNDERD", "place")],
    build=["Metal frame, white insert with cut upper corners, tongue."],
)
P.part(
    "dc_jack",
    "DC 12 V jack, cable compartment",
    "socket",
    dict(
        w=photo(9.2, "INSIDE", "black body", 0.4), hgt=photo(11.1, "INSIDE", "black body", 0.4), protrude=est(0.05, "flush", 0.3)
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        bore_dia=photo(6.0, "INSIDE", "5.8 wide, 6.3 high", 0.4),
        pin_dia=est(2.1, "usual 5.5 / 2.1 mm plug; only its tip is seen", 0.4),
    ),
    profile=dict(
        c="photo",
        src="INSIDE",
        tol=0.4,
        base="the wall",
        solids=[
            dict(box=[9.2, 11.1, 8.6], at=[0, 0, -8.6]),
            dict(cyl=[6.0, 9], at=[0, -1.0, -8.0], cut=True),
            dict(cyl=[2.1, 7.0], at=[0, -1.0, -8.2], metal=True, colour=SHELLC),
        ],
    ),
    material="black plastic, metal pin",
    colour="#1b1b1c",
    finish="matt",
    refs=[("INSIDE", "close up"), ("UNDERD", "place")],
    build=["Black block with a round bore and a centre pin."],
)

ZT = 1.8  # outer face of the back panel above the desk
NOTCH = [48.4, 68.9, 88.8, 109.3, 129.4, 149.7, 170.0]
PL = box4(5.3, 7.6, 114.7, 208.7)
cc = lambda pts: [[round(a - 60, 3), round(b - 108.25, 3)] for a, b in pts]
padr = [(5.0, 5.3), (34.4, 5.3), (34.4, 24.0), (22.5, 35.8), (5.0, 35.8)]
padf = [(5.0, 180.3), (22.5, 180.3), (34.4, 191.8), (34.4, 210.3), (5.0, 210.3)]
mir = lambda q: [(120 - a, b) for a, b in q]
KX, KY, KR = 22.0, 144.6, 12.93
knobholes = lambda r: [
    [
        [round(s * (60 - KX) + r * math.cos(t * math.pi / 24), 3), round(KY - 108.25 + r * math.sin(t * math.pi / 24), 3)]
        for t in range(48)
    ]
    for s in (-1, 1)
]
panel = [
    dict(xy=fillet(cc(PL), 1.0), holes=knobholes(r), h=round(h, 2), at=[0, 0, round(z, 2)])
    for z, h, r in ((ZT, 0.6, KR), (ZT + 0.6, 0.8, 11.8), (ZT + 1.4, 0.8, 10.2))
]
panel += [
    dict(xy=q, h=round(h, 2), at=[0, 0, z])
    for g, h, z in ((0.9, 0.7, 0.05), (0.0, 1.45, 0.75))
    for pad in (padr, padf, mir(padr), mir(padf))
    for q in [
        fillet(
            cc(
                [
                    (
                        min(max(a, min(p[0] for p in pad) + g), max(p[0] for p in pad) - g),
                        min(max(b, min(p[1] for p in pad) + g), max(p[1] for p in pad) - g),
                    )
                    for a, b in pad
                ]
            ),
            3.2,
        )
    ]
]
for s in (-1, 1):
    panel += [dict(box=[1.0, 144.5, 6.6], at=[s * 54.2, 108.05 - 108.25, ZT])] + [
        dict(cyl=[5.0, 3], at=[s * 54.2 - 1.5, y - 108.25, 8.4], axis=[1, 0, 0], cut=True) for y in NOTCH
    ]
    panel += [dict(box=[1.0, 29.5, 8.2], at=[s * 54.5, y - 108.25, 0.75]) for y in (20.6, 195.3)] + [
        dict(box=[28.6, 0.9, 8.2], at=[s * 40.2, y - 108.25, 0.75]) for y in (5.8, 209.8)
    ]
P.part(
    "back_panel",
    "Back panel with the four foot pads",
    "panel",
    dict(
        w=photo(110.0, "UNDER", "over the pads", 0.5),
        d=photo(205.0, "UNDER", "over the pads", 0.5),
        h=photo(8.9, "USEDL", "desk to just below the shell", 0.6),
    ),
    dims=dict(
        face_z=photo(ZT, "USEDL", "flat face above the desk: the pads stand 2 mm out", 0.5),
        flat_w=photo(109.4, "UNDER", "", 0.6),
        flat_d=photo(201.1, "UNDER", "", 0.6),
        pad_w=photo(29.4, "UNDER", "", 0.4),
        pad_d=photo(30.5, "UNDER", "rear pads; front pads 30.0", 0.5),
        knob_opening_dia=photo(2 * KR, "UNDER", "both the same within 0.01 mm; the wall narrows toward 20 mm", 0.3),
        knob_x_from_side=photo(KX, "UNDER", "drawing 22.06", 0.2),
        knob_y=photo(KY, "UNDER", "drawing 144.7", 0.3),
        notch_pitch=photo(20.2, "USEDL", "seven half-round cable notches on each side, y 48.4 to 170.0", 0.4),
        notch_dia=photo(5.0, "USEDL", "", 0.8),
        rear_slot=photo(2.0, "USEDB", "dark cable slot between panel and shell at the rear, x 34 to 86", 0.6),
        wall=est(2.2, "usual moulded wall", 0.7),
    ),
    look=dict(type="plate"),
    profile=dict(c="photo", src="UNDER", tol=0.4, base="the desk", solids=panel),
    material="plastic, soft-touch coat",
    colour=BLACK,
    finish="matt black; the coat peels on used units",
    detail=[
        "Comes off after a quarter turn of the two knobs.",
        "Its side walls have seven half-round notches each, where the cables to the neighbour units leave.",
        "The label lies in a shallow recess with a bright rim.",
    ],
    refs=[
        ("UNDER", "whole panel"),
        ("USEDB", "second unit straight from below"),
        ("USEDL", "side wall with the notches"),
        ("KNOBD", "how it comes off"),
    ],
    build=[
        "Flat plate, two openings with sloping walls.",
        "Four pads with chamfered inner corner, 1.8 mm higher.",
        "Side walls with seven notches each.",
        "Let in the label and the rubber faces.",
    ],
    unknown=["inside of the panel", "exact depth of the walls behind the shell edge"],
)
FR = [(6.4, 6.9), (32.2, 6.9), (32.2, 22.7), (21.8, 33.2), (6.4, 33.2)]
FF = [(6.4, 181.7), (21.8, 181.7), (32.2, 191.8), (32.2, 207.7), (6.4, 207.7)]


def foot(id, name, pts, r):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    P.part(
        id,
        name,
        "foot",
        dict(
            w=photo(max(xs) - min(xs), "UNDER", "", 0.3),
            d=photo(max(ys) - min(ys), "UNDER", "", 0.4),
            h=est(0.9, "let-in rubber sheet, only its face is seen", 0.4),
        ),
        dims=dict(
            chamfer_x=photo(10.4, "UNDER", "cut corner toward the middle of the unit", 0.5),
            chamfer_y=photo(10.3, "UNDER", "", 0.5),
            corner_r=photo(2.6, "UNDER", "", 0.5),
        ),
        look=dict(type="foot"),
        profile=dict(
            c="photo",
            src="UNDER",
            tol=0.4,
            base="the desk",
            solids=[dict(xy=fillet([[round(a - cx, 3), round(b - cy, 3)] for a, b in pts], r), h=0.9)],
        ),
        material="rubber (est)",
        colour="#1c1c1e",
        finish="fine matt, a hairline gap round it",
        refs=[("UNDER", "all four"), ("USEDB", "second unit")],
        build=["Flat sheet with one cut corner, let into the pad and flush with its rim."],
    )
    return cx, cy


RC, FC = foot("foot_rear", "Rubber face of a rear pad", FR, [2.6, 2.6, 2, 2, 2.6]), foot(
    "foot_front", "Rubber face of a front pad", FF, [2.6, 2, 2, 2.6, 2.6]
)
P.part(
    "turn_knob",
    "Quarter-turn knob of the back panel",
    "knob",
    dict(
        dia=photo(18.6, "UNDER", "over the two locking wings", 0.5),
        h=photo(6.4, "UNDER", "wings at z 6 to 7, grip up to z 2.9", 1.0),
    ),
    look=dict(type="knob", style="winged"),
    dims=dict(
        body_dia=photo(11.6, "UNDER", "", 0.4),
        wing_w=photo(6.2, "UNDER", "", 0.3),
        grip_l=photo(17.6, "UNDER", "", 0.6),
        grip_w=photo(5.4, "UNDER", "at its foot; 3.9 at the top", 0.4),
        groove_w=photo(2.3, "UNDER", "groove along the top of the grip", 0.3),
        grip_turn_from_wings_deg=photo(60, "UNDER", "the grip was photographed half-way; closed it lies across the wings", 8),
    ),
    profile=dict(
        c="photo",
        src="UNDER",
        tol=0.6,
        base="its foot, 9.2 above the desk; it points down",
        solids=[
            dict(cyl=[11.6, 2.8]),
            dict(box=[6.2, 18.6, 2.2], r=1.0),
            dict(pts=[[-2.7, 2.6], [-1.95, 6.4], [1.95, 6.4], [2.7, 2.6]], d=17.6, turn=90),
            dict(box=[13.5, 2.3, 2], at=[0, 0, 5.6], cut=True),
        ],
    ),
    material="plastic",
    colour="#7a7a7c",
    finish="satin grey",
    motion=dict(kind="rotate", axis="z", range_deg=drw(90, "KNOBD", "quarter turn", 2)),
    refs=[("UNDER", "both knobs"), ("USEDI", "both knobs with the panel off"), ("KNOBD", "how they turn")],
    build=["Round body with two wings.", "Add the grip with sloping sides and a groove."],
)
LW, LD = 50.4, 61.0
LAB = fillet(
    [
        [-LW / 2, -LD / 2 + 5.0],
        [-LW / 2 + 4.6, -LD / 2],
        [LW / 2 - 4.6, -LD / 2],
        [LW / 2, -LD / 2 + 5.0],
        [LW / 2, LD / 2],
        [-LW / 2, LD / 2],
    ],
    [1, 1, 1, 1, 4, 4],
)
line = lambda t, x0, x1, y0, y1, c="#8f9396": dict(
    text=t,
    x=[round(59.5 - x0, 2), round(59.5 - x1, 2)],
    y=[round(y0 - 82.3, 2), round(y1 - 82.3, 2)],
    cap_height=round(y1 - y0, 2),
    color=c,
)
P.part(
    "rating_label",
    "Label on the back panel",
    "label",
    dict(w=photo(LW, "UNDER", "", 0.5), d=photo(LD, "UNDER", "", 0.5), h=est(0.2, "plate or foil in a shallow recess", 0.15)),
    dims=dict(
        top_chamfer_x=photo(4.6, "UNDER", "", 0.4),
        top_chamfer_y=photo(5.0, "UNDER", "", 0.4),
        bottom_corner_r=photo(4.0, "UNDER", "", 0.6),
    ),
    look=dict(type="label"),
    profile=dict(
        c="photo", src="UNDER", tol=0.4, base="its back; it faces down", solids=[dict(xy=[[-a, b] for a, b in LAB][::-1], h=0.2)]
    ),
    material="foil (est)",
    colour="#121214",
    finish="satin black, grey and blue print",
    printed=[
        line("SCS", 74.3, 61.5, 62.6, 68.5),
        line(".3m", 57.8, 44.4, 62.8, 68.8, "#00b5e0"),
        line("CONCEIVED IN THE UNITED STATES", 73.4, 45.0, 71.2, 72.8),
        line("ENGINEERED IN CANADA", 69.4, 49.1, 73.3, 74.9),
        line("MADE IN CHINA", 65.6, 53.0, 75.3, 76.9),
        line("®2009 STANTON MAGNETICS, INC.", 73.7, 45.2, 79.4, 81.0),
        line("PATENTS PENDING", 67.1, 51.8, 81.4, 83.0),
        line("INPUT: 12V DC 1500mA 18 VA", 71.7, 47.0, 90.2, 91.8),
        dict(
            icon="DC polarity sign, plus in the middle... minus ring left, plus ring right, centre dot joined to plus",
            x=[-7.6, 7.4],
            y=[3.3, 6.5],
            line_mm=0.4,
        ),
        dict(
            blank="maker and partner marks: never draw them",
            zones=[
                [-21.1, -28.4, -5.4, -25.1],
                [11.0, -28.1, 20.0, -23.2],
                [-22.9, 12.6, -2.2, 28.9],
                [-0.1, 15.5, 9.7, 28.6],
                [12.0, 22.1, 22.3, 28.9],
            ],
        ),
        dict(note="x and y from the middle of the label as you read it, x right, y down"),
    ],
    refs=[("UNDER", "whole label"), ("LABEL", "second unit, straight on")],
    build=["Black plate with two cut and two round corners.", "Print the lines; leave the marks blank."],
)
P.part(
    "serial_label",
    "Serial number label in the compartment",
    "label",
    dict(w=photo(40.0, "USEDI", "", 0.8), d=photo(11.6, "USEDI", "", 0.6), h=est(0.1, "paper label", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=photo(1.2, "USEDI", "", 0.4)),
    profile=dict(
        c="photo",
        src="USEDI",
        tol=0.6,
        base="its back; it faces down",
        solids=[dict(xy=rect(40, 11.6, 1.2), h=0.1)]
        + [
            dict(box=[w, 4.4, 0.05], at=[x, 2.4, 0.08], colour="#222222")
            for x, w in (
                (-14.6, 1.2),
                (-12.4, 0.6),
                (-10.6, 1.4),
                (-8, 0.7),
                (-6.2, 1.1),
                (-4, 0.5),
                (-2.2, 1.3),
                (0.2, 0.6),
                (2.1, 1.2),
                (4.4, 0.5),
                (6.2, 1.4),
                (8.6, 0.6),
                (10.6, 1.1),
                (12.8, 0.6),
                (14.6, 1),
            )
        ],
    ),
    material="paper",
    colour="#eceae4",
    finish="matt white, black bar code, serial number and 'Quality Assurance Inspected'",
    refs=[("USEDI", "label"), ("INSIDE", "another unit: the label sits about 5 mm further to one side")],
    build=["White label; print bars and two lines of text, with an invented number."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=est(5.2, "fills the 5.6 mm hole; in the photos the holes are black", 0.6), h=est(2.0, "usual pan head", 0.6)),
    look=dict(type="screw"),
    material="steel (est)",
    colour="#2a2a2b",
    finish="black (est)",
    refs=[("USEDI", "six holes"), ("UNDERD", "rings of the six screws")],
    build=["Pan head deep in its hole."],
    unknown=["kind of drive"],
)

# 7. PLACES: the case --------------------------------------------------------------------------------------------------------
P.place("lower_tray", "body", 60, 108.25, photo(ZP, "INSIDE", "top of the pads", 0.6))
P.place("upper_shell", "upper", 60, 108.25, photo(13.4, "CORNER", "just above the seam", 0.35), parent="body")
P.place("side_rail", "rail_left", RAIL / 2, 108.25, FOOT, parent="body")
P.place("side_rail", "rail_right", 120 - RAIL / 2, 108.25, FOOT, parent="body", mirror=True)
P.place(
    "side_strip",
    "strip_left",
    photo(1.3, "CORNER", "face 1.0 mm behind the rail", 0.5),
    108.9,
    photo(16.95, "CORNER", "", 0.5),
    parent="rail_left",
)
P.place(
    "side_strip",
    "strip_right",
    photo(118.7, "UNDER", "as on the left; see the note of the piece", 0.8),
    108.9,
    photo(16.95, "CORNER", "", 0.5),
    parent="rail_right",
    mirror=True,
)
P.place("top_panel", "panel", 60, 108.0, float(H) - PANEL, parent="upper")
P.place("back_panel", "back", 60, 108.25, 0, parent="body")
for n, part, (cx, cy) in (("rear", "foot_rear", RC), ("front", "foot_front", FC)):
    P.place(part, f"foot_{n}_left", photo(cx, "UNDER", "", 0.3), photo(cy, "UNDER", "", 0.4), 0, parent="back")
    P.place(
        part, f"foot_{n}_right", photo(120 - cx, "UNDER", "", 0.3), photo(cy, "UNDER", "", 0.4), 0, parent="back", mirror=True
    )
for n, x in (("left", KX), ("right", 120 - KX)):
    P.place(
        "turn_knob",
        f"knob_{n}",
        photo(x, "UNDER", "", 0.2),
        photo(KY, "UNDER", "", 0.3),
        photo(9.2, "UNDER", "", 1.0),
        face="bottom",
        rot=0,
        parent="back",
    )
P.place(
    "rating_label",
    "label",
    photo(59.5, "UNDER", "", 0.5),
    photo(82.3, "UNDER", "", 0.4),
    photo(ZT + 0.05, "UNDER", "", 0.4),
    face="bottom",
    parent="back",
)
P.place(
    "serial_label",
    "serial",
    photo(60.5, "USEDI", "", 1.0),
    photo(121.3, "USEDI", "", 1.0),
    photo(FLOOR, "INSIDE", "", 0.8),
    face="bottom",
    parent="body",
)
for i, (a, b) in enumerate(SCREWS + MID):
    P.place(
        "case_screw",
        f"screw_{i + 1}",
        drw(60 + ux(a), "UNDERD", "", 0.3),
        drw(108.25 + uy(b), "UNDERD", "", 0.3),
        est(10.0 if i < 4 else 19.5, "deep in the hole", 3),
        face="bottom",
        parent="body",
    )
P.place(
    "usb_a_inner",
    "inner_usb_1",
    drw(60 + ux(462), "UNDERD", "", 0.4),
    108.25 + uy(462),
    photo(16.0, "INSIDE", "", 0.6),
    face="front",
    parent="body",
    note="hub port in the cable compartment, points toward the player",
)
P.place(
    "usb_a_inner",
    "inner_usb_2",
    drw(60 + ux(592), "UNDERD", "", 0.4),
    108.25 + uy(462),
    photo(16.0, "INSIDE", "", 0.6),
    face="front",
    parent="body",
)
P.place(
    "usb_b",
    "inner_usb_b",
    drw(60 + ux(804), "UNDERD", "", 0.4),
    108.25 + uy(462),
    photo(14.95, "INSIDE", "", 0.6),
    face="front",
    parent="body",
)
P.place(
    "dc_jack",
    "inner_dc",
    drw(60 + ux(917.5), "UNDERD", "", 0.4),
    108.25 + uy(462),
    photo(15.2, "INSIDE", "", 0.6),
    face="front",
    parent="body",
)

# 8. PLACES: controls --------------------------------------------------------------------------------------------------------
f_ = lambda v, tol=0.2, src="FLAT": photo(v, src, "", tol)
at = lambda q: (f_(q[0]), f_(q[1]))
SIDE = (("left", "deck A/C"), ("right", "deck B/D"))
GX = [12.59, 19.34, 26.16, 32.97, 39.72, 46.66, 53.25], [66.66, 73.50, 80.34, 87.09, 93.97, 100.81, 107.56]
EY = [50.56, 57.3, 64.2, 71.0, 77.9, 84.7, 91.6]
EX = [10.3, 26.7, 43.25, 76.8, 93.3, 109.75]
CY = [119.4, 126.0, 133.1, 139.8, 146.8, 153.5, 160.5]
XX = [26.81, 34.28, 40.69, 47.09, 53.53, 59.91, 66.25, 72.66, 79.06, 85.47, 92.94]
top = float(H)


def lamps(part, owner, spots):
    for i, (x, y) in enumerate(spots):
        P.place(part, f"{owner}.lamp_{i + 1}", f_(x, 0.15), f_(y, 0.15), top, parent=owner)


for s, (n, what) in enumerate(SIDE):
    P.put("key_deck", f"{n}.deck", at(DECKK[s]), n, f"Deck switch, {what}", manual_ref="3.2.1")
    P.put(
        "strip_gain",
        f"{n}.gain",
        at(GAIN[s]),
        n,
        f"Gain / FX select strip, {what}",
        orientation="across",
        leds=dict(count=7, x0=GX[s][0], pitch=6.8, y=25.9, colors=[RED]),
        manual_ref="3.2.2",
    )
    lamps("lamp_gain", f"{n}.gain", [(x, 25.9) for x in GX[s]])
    for i in range(3):
        k = 3 * s + i
        name = ("low", "mid", "high")[i]
        P.put(
            "strip_eq",
            f"{n}.eq_{i + 1}",
            at(EQS[k]),
            n,
            f"EQ / FX strip {i + 1}, {what}",
            leds=dict(count=7, y0=EY[0], pitch=6.84, x=EX[k], colors=[RED]),
            manual_ref="3.2.2",
        )
        lamps("lamp_eq", f"{n}.eq_{i + 1}", [(EX[k], y) for y in EY])
    P.put("key_mode", f"{n}.fx", at(FXK[s]), n, f"FX mode, {what}", manual_ref="3.2.3")
    P.put("key_mode", f"{n}.eq", at(EQK[s]), n, f"EQ mode, {what}", manual_ref="3.2.3")
    P.put(
        "strip_channel",
        f"{n}.fader",
        at(CHAN[s]),
        n,
        f"Channel fader strip, {what}",
        leds=dict(count=7, y0=CY[0], pitch=6.85, x=(10.32, 109.67)[s], colors=[RED]),
        manual_ref="3.2.4",
    )
    lamps("lamp_eq", f"{n}.fader", [((10.32, 109.67)[s], y) for y in CY])
    for i in range(4):
        P.put("key_bank", f"{n}.b{i + 1}", at(BANK[i][s]), n, f"Function key {i + 1}, {what}", manual_ref="3.2.5")
    P.put("key_phones", f"{n}.monitor", at(PHONE[s]), n, f"Monitor (headphone) key, {what}", manual_ref="3.2.6")
    P.put(
        "meter",
        f"{n}.meter",
        (f_((9.88, 109.95)[s]), f_(187.95)),
        n,
        f"Level meter, {what}",
        leds=dict(count=7, y0=MY[0], pitch=5.35, w=2.0, d=1.7, colors=MC),
        manual_ref="3.2.9",
    )
    P.place("sign_mode", f"{n}.fx_sign", f_((10.3, 109.7)[s]), f_(104.85), top - KEYDEEP, parent=f"{n}.fx")
    P.place("sign_mode", f"{n}.eq_sign", f_((37.0, 83.0)[s]), f_(104.85), top - KEYDEEP, parent=f"{n}.eq")
    for i, y in enumerate((118.2, 131.6, 144.95, 158.25)):
        P.place("sign_bank", f"{n}.b{i + 1}_sign", f_((38.65, 81.4)[s]), f_(y), top - KEYDEEP, parent=f"{n}.b{i + 1}")
P.put("key_master", "master", at(MASTER), "middle", "Master / monitor mode", manual_ref="3.2.7")
P.place("sign_master", "master_sign", f_(59.97), f_(169.25), top)
P.put(
    "strip_xf",
    "crossfader",
    at(XF),
    "middle",
    "Crossfader strip",
    orientation="across",
    leds=dict(count=11, x0=XX[0], pitch=6.4, y=186.4, colors=[RED]),
    manual_ref="3.2.8",
)
lamps("lamp_xf", "crossfader", [(x, 186.4) for x in XX])
P.put(
    "usb_a_rear",
    "rear.usb_1",
    (photo(20.2, "REAR+USEDI", "20.0 on the rear photo, 20.4 from below", 0.6), photo(17.2, "REAR", "", 0.4)),
    "rear",
    "USB hub port 1",
    face="rear",
)
P.put(
    "usb_a_rear",
    "rear.usb_2",
    (photo(99.8, "REAR+USEDI", "", 0.6), photo(17.2, "REAR", "", 0.4)),
    "rear",
    "USB hub port 2",
    face="rear",
)

# 9. PRINTING ----------------------------------------------------------------------------------------------------------------
LV, KV, SV = 0.03, -KEYDEEP + 0.07, -DEEP + 0.32


def word(t, x0, y0, x1, y1, color, level, src="EQ", **k):
    P.text(t, [x0, y0, x1, y1], src, color=color, level=level, **k)


GREY = "#5a5a5c"
word("A", 9.7, 13.05, 12.35, 18.0, BLUE, KV, weight="condensed sans, round ends, 0.65 mm strokes")
word("C", 27.2, 13.05, 29.8, 17.9, GREY, KV)
word("B", 90.45, 13.2, 92.95, 17.9, GREY, KV)
word("D", 108.05, 13.0, 110.8, 18.0, RED, KV)
for x0, y0, x1, y1, t in (
    (9.5, 103.2, 11.35, 105.95, "FX"),
    (35.85, 103.05, 37.95, 106.6, "EQ"),
    (81.85, 103.05, 83.95, 106.6, "EQ"),
    (108.7, 103.2, 110.55, 106.1, "FX"),
):
    word(
        t,
        x0,
        y0,
        x1,
        y1,
        "#0b1524",
        KV,
        rot_deg=-90,
        note="turned a quarter to the left: reads from the front edge toward the rear, tops of the letters to the left; the box is round the turned word, capitals 1.9 mm (FX) and 2.1 mm (EQ) high",
        size=round(x1 - x0, 2),
    )
word("MASTER", 54.4, 168.35, 65.5, 170.2, "#0b1524", 0.09, "XFADE")


def phones(cx, y0, src):
    e = lambda a, b, t: [round(cx + a * math.cos(math.radians(t)), 2), round(y0 + 1.75 - b * math.sin(math.radians(t)), 2)]
    band = [e(1.78, 1.75, t) for t in range(0, 181, 12)] + [e(1.18, 1.15, t) for t in range(180, -1, -12)]
    cup = lambda u: fillet(
        [
            [round(u - 0.6, 2), round(y0 + 1.5, 2)],
            [round(u + 0.6, 2), round(y0 + 1.5, 2)],
            [round(u + 0.6, 2), round(y0 + 3.45, 2)],
            [round(u - 0.6, 2), round(y0 + 3.45, 2)],
        ],
        [0.35] * 4,
    )
    P.print(
        "printed_icon",
        [round(cx - 2.1, 2), y0, round(cx + 2.1, 2), round(y0 + 3.45, 2)],
        src,
        icon="headphones",
        color=BLUE,
        level=KV,
        outlines=[band, cup(cx - 1.5), cup(cx + 1.5)],
        note="over-ear headphones as one filled sign, lit from behind; band 0.6 mm, cups 1.2 x 1.95 mm",
    )


phones(19.87, 174.65, "XFADE")
phones(100.1, 174.65, "ANGLE")
P.brand([42.6, 7.4, 77.9, 15.0], "EQ", "maker name on the top panel, white and blue")
FRONT = "#c2cbcd"
P.text("SCS.3m", [7.9, 21.8, 28.7, 26.0], "CORNER", face="front", color=FRONT, weight="bold italic")
P.text("PERFORMANCE MIX SURFACE", [7.9, 17.4, 49.8, 19.8], "CORNER", face="front", color=FRONT, weight="medium italic")
P.brand([42.0, 17.4, 78.0, 25.2], "REAR", "maker name on the rear, white and blue", face="rear")


def dots(q, cols, rows, dia, color, kind, src, n=0):
    x, y, w, d = q
    a, b = (w - 2) / 2, (d - 2) / 2
    sag, r = SAG[kind][0], 2.6
    pts = []
    for c in cols:
        for e in rows:
            u, v = (c - x, e - y)
            long, short = (u, v) if w > d else (v, u)
            A, B = (a, b) if w > d else (b, a)
            lim = A - sag * (short / B) ** 2 - dia * 0.35
            corner = max(0.0, abs(short) - (B - r))
            lim -= r - math.sqrt(max(0.0, r * r - corner * corner)) if corner else 0
            if abs(long) <= lim:
                pts.append([round(c, 2), round(e, 2)])
    P.print(
        "printed_dots",
        [
            min(p[0] for p in pts) - dia / 2,
            min(p[1] for p in pts) - dia / 2,
            max(p[0] for p in pts) + dia / 2,
            max(p[1] for p in pts) + dia / 2,
        ],
        src,
        points=pts,
        dot_mm=dia,
        color=color,
        level=SV,
    )


run = lambda a, n, p: [a + i * p for i in range(n)]
for q in GAIN:
    c = q[0] + (0.0 if q[0] < 60 else 0.0)
    dots(
        q,
        run(c - 1.5 - 14 * 1.545, 15, 1.545) + run(c + 1.5, 15, 1.545),
        run(q[1] - 3.5 * 1.6 + 1.05, 8, 1.6),
        0.8,
        DOT,
        "gain",
        "DECK",
    )
for q in EQS:
    dots(
        q,
        run(q[0] - 3 * 1.59, 7, 1.59),
        run(71.0 - 1.575 - 14 * 1.573, 15, 1.573) + run(71.0 + 1.575, 15, 1.573),
        0.8,
        DOT,
        "eq",
        "EQ",
    )
for q in CHAN:
    dots(
        q,
        run(q[0] - 3 * 1.695, 7, 1.695),
        run(139.3 - 1.6 - 14 * 1.627, 15, 1.627) + run(139.3 + 1.6, 16, 1.627),
        0.8,
        DOT,
        "chan",
        "ANGLE",
    )
XM, XR = 59.7, run(XF[1] - 4 * 1.69 + 0.35, 9, 1.69)
dots(XF, run(XM - 1.72 - 15 * 1.75, 16, 1.75) + run(XM + 1.72, 16, 1.75), XR, 0.85, DOT, "xf", "XFADE")
dots(
    XF,
    run(XM - 1.72 - 15 * 1.75 - 3.45 - 5 * 1.75, 6, 1.75) + run(XM + 1.72 + 15 * 1.75 + 3.45, 6, 1.75),
    XR,
    0.9,
    "#a9bfc6",
    "xf",
    "XFADE",
)

# 10. PROOF AND WORDS --------------------------------------------------------------------------------------------------------
P.check("width to depth, maker picture", 216.5 / 1.811, 120, "SPEC", 0.6)
P.check("width to depth, manual drawing", 216.5 / 1.80, 120, "SPEC", 0.6)
P.check("depth over width, three underside photos against the manual drawing", 216.5 * 1.001, 216.5, "SPEC", 0.6)
P.check("depth over width, six photos of the top", 216.5 * 0.9863, 216.5, "SPEC", 1.5)
P.check("depth, Bonedo", 216.5, 216, "BONEDO", 0.6)
P.check("height, Bonedo", 35.25, 35, "BONEDO", 1.0)
P.check(
    "number of touch keys", len([i for i in P.items if i["face"] == "top" and str(i["part"]).startswith("key_")]), 17, "SPEC", 0.1
)
P.check(
    "number of touch strips",
    len([i for i in P.items if i["face"] == "top" and str(i["part"]).startswith("strip_")]),
    11,
    "SPEC",
    0.1,
)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="maker picture of an early unit: B and D are swapped and the dot fields differ from units that were sold; wells and lamps are the same",
    )
for key, name in (("eq", "EQ"), ("angle", "ANGLE"), ("corner", "CORNER"), ("xfade", "XFADE"), ("deck", "DECK")):
    P.camera_file(
        name,
        f"work/cam-{key}.json",
        note="marks = lamps of the top, found on the photo by their brightness; each was left out once for the test",
    )
for key, name in (("under", "UNDER"), ("inside", "INSIDE"), ("openback", "USEDI")):
    P.camera_file(name, f"work/cam-{key}.json", note="photo of the underside; shares its fit with the two other ones")
P.gaps = [
    "Compared with the draft packet of the sister SCS.3d (stanton-scs-3d-dascratch), same case: outer size, rails (3.7 mm wide), pads and total height agree. It differs in three places: the lower edge of the metal frame lies at z 10.25 +- 1.0 there and 9.2 here; its left side field is 3.0 +- 0.6 mm deep, here the strip lies 1.0 +- 0.5 mm behind the rail; its right magnet strip stands out 1.5 mm, here 0.65 mm on the maker picture and nothing on photos of a single unit. Its key signs lie 0.83 to 0.97 mm above the dots, here 0.8.",
    "Magnets: Bonedo names magnet strips at the sides, no picture or drawing shows them; number, size, place and strength are missing. On the maker picture the right side strip stands out by 0.65 mm, on real photos of a single unit it does not: whether it moves is not known.",
    "Inside of the unit above the cable compartment, circuit board: no picture found (looked for repair pages, used units and spare parts).",
    "No straight picture of the front, rear, left or right side: looked for; the places on the walls come from solved angled photos (+-0.3 to 0.6 mm). The right side is only seen from below (Bonedo underside photo and cable photo).",
    "Depth of the wells: strips 1.3 +- 0.4 mm from three photos; keys 0.5 mm is an estimate from the lit signs, which look only 0.2 +- 0.3 mm lower than the lamps. The lamps seem to lie under a clear layer, so the light bends and depths can not be measured closer.",
    "Depth: six photos of the top alone give a unit 1.4 % (3 mm) shorter than 216.5 mm for 120 mm width; the maker picture, the manual drawings and the underside photos agree with 216.5, which is used.",
    "The size in our own list, 120 x 200 x 25 mm, is wrong: the manual says 120 x 216.5 x 35.25 mm.",
    "Heights inside the cable compartment are +-0.6 to 1.3 mm. The flat face of the back panel (1.8 mm above the desk) and its notches are read from 800 px photos (+-0.5 mm).",
    "Screw heads: only black holes are seen; kind and size are estimates. Pin of the DC jack: the manual text calls the plug '8 mm 12 VDC'; the bore measures 6.0 mm.",
    "The power adaptor and the cables of the box are seen on one photo only and are not measured.",
    "Two makes of the top exist in pictures: the maker picture (early unit) has three dot fields on the gain strips and D/B swapped; sold units have one gap in the middle and B left, D right.",
    "Looked for pictures on zzounds, Musician's Friend, Equipboard, Thomann, eBay, Best Buy, ManualsLib and the Mixxx manual: refused or bot check, left alone. Spare parts: none found.",
]
P.brief = dict(
    summary="A small dark grey metallic slab with a gloss black top: eleven sunk touch strips with rows of blue-grey dots, seventeen sunk touch keys, 95 small flush lamps and 19 lit signs; nothing on it moves.",
    start_from="Shares its case idea with the SCS.3d DaScratch (stanton-scs-3d-dascratch): same rails, bars, underside and cable compartment.",
    new_shapes=[
        "Gloss panel with 28 wells whose walls slope and whose short ends swell outward.",
        "Side rail with a long window and a strip in it.",
        "Back panel with four cut-corner pads, seven cable notches on each side and two quarter-turn knobs in round openings.",
        "Cable compartment with ribs, socket block and pads.",
    ],
    look=[
        "Round every edge of the panel wells by 0.2 to 0.3 mm: the bright glints at the corners make the picture.",
        "The lit colour of keys and strip lamps is blue, red or both; unlit lamps are a light brown-grey, never black.",
        "The dots of the two outer crossfader fields are nearly white, all others blue-grey.",
        "Leave the maker and partner marks blank.",
    ],
)
P.play = [
    "Deck keys: switch the left side between A and C, the right side between B and D.",
    "Gain strip and three EQ strips on each side: touch or slide; the lamps show the value; a second finger jumps to its place and back.",
    "FX and EQ keys: choose what the strips and the four function keys of that side control.",
    "Channel strips and crossfader: volume and blend.",
    "Headphone keys: send that channel to the headphones.",
    "MASTER held down: the channel strips and the crossfader set monitor volume, master volume and monitor mix, and the meters show the master level.",
    "Nothing moves: every control is a touch surface.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
