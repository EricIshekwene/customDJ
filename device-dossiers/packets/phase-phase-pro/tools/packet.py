"""Phase Pro by Phase (announced January 2025, not on sale yet): receiver with two docks and two wireless remotes with a touch screen.
     /home/user/envs/measure/bin/python /home/user/packets/phase-phase-pro/tools/packet.py
It needs the private raw folder /home/user/raw/phase-phase-pro/ (see fetch.py). Every number is one of:
     pub(…) stated by the maker     tp(…) stated by a shop     photo(…) measured on a picture     est(…) estimate with its reason

Frame: x right, y toward the player (0 = rear edge of the metal sleeve), z up from the desk. Dock A is the left one.
X (capital) in this file counts from the middle of the receiver. Nothing here is taken over from the older Phase Essential.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "phase-phase-pro"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = P.source

# ---- 1. SOURCES ---------------------------------------------------------------------------------------------------------------
S(
    "MAKER",
    url="https://www.phasedj.com/phase-pro",
    title="Maker's page of the Phase Pro: receiver 7.3 x 11 cm, comparison with Phase Essential",
    kind="page",
)
S(
    "ARTICLE",
    url="https://www.phasedj.com/resources/articles/phase-pro-why-it-has-become-our-biggest-challenge",
    title="Maker's article: design finished, firmware not, no date",
    kind="page",
)
S(
    "SHOP",
    url="https://www.sonovente.com/en-gb/mwm-phase-pro-p102438.html",
    title="Sonovente shop page: sizes and weight",
    kind="page",
)
# real units
S(
    "REAL",
    "ytimg_maxres2.jpg",
    title="REAL unit with both remotes, still of the Beatsource first look at NAMM 2025",
    tag="photo",
    tol=0.3,
)
S("REALHAND", "ytimg_maxres3.jpg", title="REAL unit held in a hand, still of the same video", tag="photo", tol=1.5)
S(
    "REALLAP",
    "youtube_maxresdefault_f81390.jpg",
    title="REAL receiver beside a laptop: fluted front, light bar, black pads, cable at the rear",
    tag="photo",
    tol=1.0,
)
S("REALREM", "digitaldjtips_phase.jpg", title="REAL remote on a record", tag="photo", tol=0.3)
S("REALREM3", "sonovente_102438_5.jpg", title="The same photo of the remote, larger, record made lighter", tag="photo", tol=0.3)
# receiver, maker pictures
S(
    "TOP",
    "sonovente_102438_1.jpg",
    title="Receiver with both remotes from straight above, 3,000 px (maker render)",
    tag="photo",
    tol=0.1,
)
S("TOPB", "bonedo_Phase-Pro-DVS.jpg", title="The same view in a news article (maker render)", tag="photo", tol=0.2)
S(
    "TOPD",
    "website-files_69946ccf8d8e2c6e2d15a1de_Pro.avif",
    title="The same view on black, maker's page (render)",
    tag="photo",
    tol=0.3,
)
S(
    "SIDE",
    "sonovente_102438_4.jpg",
    title="Rear half of the left side, straight on, 3,000 px (maker render)",
    tag="photo",
    tol=0.1,
)
S("OBL", "sonovente_102438_2.jpg", title="Receiver at an angle, left side in front (maker render)", tag="photo", tol=0.2)
S("CLOSE", "sonovente_102438_3.jpg", title="Close view of rear band and dock A (maker render)", tag="photo", tol=0.2)
S(
    "SIDEV",
    "website-files_677c128a263a05c051a7588a_transparent-side.avif",
    title="Left side from slightly above, light bar off (maker render, first picture of the maker's film)",
    tag="photo",
    tol=0.15,
)
S(
    "CUT",
    "website-files_69b9754f5b7aef048a8cd490_phase_pro.jpg",
    title="Newest maker render, March 2026: receiver without its black top, inside to be seen",
    tag="photo",
    tol=0.2,
)
S(
    "FRONT",
    "shopify_explore-hero-poster.jpg",
    title="Receiver from the front right with the fluted front panel (first picture of the maker's film, older CAD state)",
    tag="photo",
    tol=0.3,
)
S(
    "PCB",
    "website-files_677ce44a84711c6affe9471c_front-PCB.webp",
    title="Inside of the receiver from the front left, rear wall with the socket frame (maker render)",
    tag="photo",
    tol=0.8,
)
S("SHEET8", "sonovente_102438_8.jpg", title="Sheet with four inside views, 3,000 px (maker render)", tag="photo", tol=0.4)
S("DARK", "djlifemag_phase-pro.jpg", title="Receiver from the left, lit (maker render)", tag="photo", tol=0.3)
# remote, maker pictures
S(
    "R1A",
    "website-files_677bf875c12997faba0c3519_1A.webp",
    title="Remote A, right long side and rear end (maker render)",
    tag="photo",
    tol=0.06,
)
S(
    "R1B",
    "website-files_677bf87534f614ce8ab56e89_1B.webp",
    title="Remote B, left long side and rear end (maker render)",
    tag="photo",
    tol=0.06,
)
S(
    "RREC",
    "shopify_0ed08fb916eb454fbaca220f33d1101b.thumbnail.0000000000.jpg",
    title="Remote on a record, 3,000 px (maker render)",
    tag="photo",
    tol=0.1,
)
S("R8", "sonovente_102438_7.jpg", title="Eight remotes from straight above (maker render)", tag="photo", tol=0.2)
S("R4", "sonovente_102438_6.jpg", title="Four remotes at an angle (maker render)", tag="photo", tol=0.2)
S(
    "RIN",
    "website-files_677ce43c825827de2f7c4a93_battery-1.avif",
    title="Two remotes without their metal case: fluted shell, battery, sensor ring (maker render)",
    tag="photo",
    tol=0.2,
)
S(
    "RING",
    "website-files_670551153453d8ebe889c33a_sensor-rotate-poster.jpg",
    title="Sensor ring of the hole, close (maker render)",
    tag="photo",
    tol=0.2,
)
S("RHOLE", "youtube_maxresdefault.jpg", title="Bevel of the hole with six windows, very close (maker film)", tag="photo", tol=0.2)
S(
    "USBFOOT",
    url="https://gitlab.com/kicad/libraries/kicad-footprints/-/raw/master/Connector_USB.pretty/USB_B_OST_USB-B1HSxx_Horizontal.kicad_mod",
    title="USB type B socket OST USB-B1HS: 12.1 mm wide (from the shared list of standard parts)",
    kind="page",
)


# ---- 2. SHAPES: small helpers -----------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    """points on a circle from a0 to a1 (degrees, counted from +x toward +y)"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def soft(points, r, n=6):
    """a polygon with round corners; r = one radius or a list, one for each point (0 = sharp)"""
    out, count = [], len(points)
    for i, p in enumerate(points):
        q = r[i] if isinstance(r, (list, tuple)) else r
        a, b = points[i - 1], points[(i + 1) % count]
        u, v = [a[0] - p[0], a[1] - p[1]], [b[0] - p[0], b[1] - p[1]]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [u[0] / lu, u[1] / lu], [v[0] / lv, v[1] / lv]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if q < 0.01 or half > 1.56:
            out.append([p[0], p[1]])
            continue
        long = min(q / math.tan(half), 0.49 * lu, 0.49 * lv)
        q = long * math.tan(half)
        m = [u[0] + v[0], u[1] + v[1]]
        lm = math.hypot(*m)
        c = [p[0] + m[0] / lm * q / math.sin(half), p[1] + m[1] / lm * q / math.sin(half)]
        s, e = [p[0] + u[0] * long, p[1] + u[1] * long], [p[0] + v[0] * long, p[1] + v[1] * long]
        a0, a1 = math.atan2(s[1] - c[1], s[0] - c[0]), math.atan2(e[1] - c[1], e[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[c[0] + q * math.cos(a0 + d * k / n), c[1] + q * math.sin(a0 + d * k / n)] for k in range(n + 1)]
    return [[round(x, 3), round(y, 3)] for x, y in out]


def rect(w, d):
    return [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]]


# ---- 3. THE RECEIVER IN NUMBERS ------------------------------------------------------------------------------------------------------
# x and y: TOP, scale from the published 110 mm (26.778 px per mm). Heights: joint solution of two angled renders, checked on SIDE and REAL.
D = pub(110, "MAKER", "11 cm")
W = photo(72.8, "TOP", "outside of the sleeve when its length is 110 mm; the maker says 7.3 cm", 0.15)
H = photo(
    20.8,
    "SIDE",
    "desk to the top of the sleeve; 20.83 on SIDE, 20.8 on SIDEV, 20.9 on OBL, 21.5 on CUT (weaker). The shop says 24, see gaps",
    0.7,
)
PAD = photo(
    0.9, "OBL", "black strip under each foot of the sleeve: 1.1 on OBL, 0.8 on SIDEV; also seen on the real one (REALLAP)", 0.3
)
half, mid = float(W) / 2, float(D) / 2
ux = lambda X: round(half + X, 3)  # place on the unit from a place counted from the middle
yy = lambda y: round(y - mid, 3)
hh, pad = float(H), float(PAD)
T = 1.2  # sheet
RT_, RB_ = 1.4, 1.7  # outside bends at the top and at the bottom
YB1, YB2 = 15.87, 102.09  # inner edges of the two bands
SILL, LOWZ = 9.55, 4.15  # side strip of the sleeve
ZD = 19.0  # black deck
ZR = 18.94  # face of a docked remote
RT = 6.9  # thickness of a remote
FL = round(ZR - RT, 3)  # floor of the docks
CX = 18.42  # middle of a dock
CY = 59.0

P.identity = dict(
    brand="Phase",
    model="Phase Pro",
    maker="Phase (formerly MWM Phase), Paris",
    category="wireless turntable remotes with receiver and dock (controller accessory)",
    decks=2,
    mixer_channels=0,
    year_released=None,
    status="announced January 2025; not on sale in the newest source (maker's article, March 2026)",
    colours=["dark grey aluminium with black plastic"],
)
P.body(
    W,
    D,
    H,
    PAD,
    corner_r=photo(0.3, "TOP", "cut ends of the sheet, seen from above", 0.2),
    published=dict(
        width_mm=pub(73, "MAKER", "7.3 cm"),
        depth_mm=D,
        height_mm=tp(24, "SHOP", "contradicts every picture of the unit, see gaps"),
        weight_kg=None,
    ),
    feet=dict(count=2, dia_mm=None, centres_mm=None, note="two flat pads, one under each foot of the sleeve"),
    engine=dict(
        body_color="#141415",
        face_color="#141415",
        top_color="#161617",
        legend_color="#e9e9ec",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)

# ---- 4. PIECES OF THE RECEIVER ------------------------------------------------------------------------------------------------------
OUT = soft([[-half, pad], [half, pad], [half, hh], [-half, hh]], [RB_, RB_, RT_, RT_], 8)
i = half - T
INN = soft([[-i, pad + T], [i, pad + T], [i, hh - T], [-i, hh - T]], [RB_ - T, RB_ - T, 0.3, 0.3], 5)
WIN = soft(
    [
        [yy(YB1), hh + 3],
        [yy(YB1), hh - 0.3],
        [yy(17.0), 19.0],
        [yy(24.4), SILL],
        [yy(93.6), SILL],
        [yy(101.0), 19.0],
        [yy(YB2), hh - 0.3],
        [yy(YB2), hh + 3],
    ],
    [0, 0, 0.8, 1.8, 1.8, 0.8, 0, 0],
    6,
)
LOW = soft(
    [
        [yy(17.5), pad - 1],
        [yy(17.5), pad],
        [yy(20.3), 2.9],
        [yy(22.4), 3.7],
        [yy(25.0), LOWZ],
        [yy(95.5), LOWZ],
        [yy(100.9), 3.0],
        [yy(102.0), pad],
        [yy(102.0), pad - 1],
    ],
    [0, 0.8, 2, 3, 4, 5, 0.8, 0.2, 0],
    6,
)
VREAR = soft([[yy(-2), 2.0], [yy(0), 2.0], [yy(1.75), 6.7], [yy(0), 19.4], [yy(-2), 19.4]], [0, 0.4, 0.8, 0.4, 0], 5)
VFRONT = [[-y, z] for y, z in VREAR]
P.part(
    "sleeve",
    "Metal sleeve round the receiver",
    "chassis",
    dict(w=W, d=D, h=photo(hh - pad, "SIDEV", "without the pads", 0.3)),
    look=dict(type="chassis"),
    dims=dict(
        sheet=photo(T, "CUT", "thickness of the bent sheet, seen at the slanted cut", 0.3),
        bend_r_top=photo(RT_, "SIDE", "outside bend at the top", 0.3),
        bend_r_bottom=photo(RB_, "SIDE", "outside bend at the bottom", 0.3),
        rear_band_top=photo(YB1, "TOP", "length of the rear band on the upper face", 0.05),
        front_band_top=photo(float(D) - YB2, "TOP", "length of the front band on the upper face", 0.05),
        window_sill=photo(SILL, "OBL", "lower edge of the side window above the desk; 9.64 on OBL, 9.45 on SIDEV", 0.2),
        low_cut=photo(LOWZ, "OBL", "upper edge of the cut along the desk; 4.15 on OBL, 4.2 on SIDEV, 3.6 on SIDE", 0.3),
        end_notch=photo(1.8, "SIDE", "both ends are cut in a flat V, deepest 6.7 mm above the desk", 0.2),
        seam_gap=est(0.15, "a hairline in the middle of the lower lip on FRONT", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="SIDEV",
        tol=0.3,
        base="the desk; the sleeve itself begins at the thickness of the pads",
        solids=[
            dict(pts=OUT, d=float(D)),
            dict(pts=INN, d=float(D) + 6, cut=True),
            dict(side=WIN, w=2 * half + 10, cut=True),
            dict(side=LOW, w=2 * half + 10, cut=True),
            dict(side=VREAR, w=2 * half + 10, cut=True),
            dict(side=VFRONT, w=2 * half + 10, cut=True),
            dict(box=[0.15, float(D) + 6, T + 1], at=[0, 0, pad - 0.5], cut=True),
        ],
    ),
    material="aluminium sheet, bent (the maker: full aluminium casing)",
    colour="#4a4b50",
    finish="aluminium, fine bead-blasted, anodised dark grey, half matt",
    detail=[
        "One sheet bent round the body like a flat tube: both ends are open, the two edges meet in the middle of the underside in a hairline seam.",
        "The upper face and the upper half of both sides are cut away between the two bands; the cut has slanted ends and round lower corners.",
        "Along the desk the sheet is cut away between the feet. Seen from the side both ends have a flat V notch.",
        "On REAL the metal looks nearly black, on REALHAND light grey: the tone depends strongly on the light.",
    ],
    mount="holds the black body from outside; four corner clips of the body stand inside it (PCB)",
    refs=[
        ("TOP", "outline and both bands"),
        ("SIDE", "left side: window, strip, lower cut, notch of the rear end"),
        ("REAL", "a real one from the front right"),
        ("CUT", "the sleeve alone with the inside"),
    ],
    build=[
        "Draw the outer section with round corners, offset it inward by the sheet, pull it along the depth.",
        "Cut the window through the top and both sides, the lower cut, then the V notch at both ends.",
        "Cut the seam, bevel every edge 0.15 mm.",
    ],
    unknown=["how the sleeve is fixed", "its underside"],
)
P.place("sleeve", "sleeve", half, mid, 0)

# black body with two docks, a channel between them and open outer sides
ZB, B0 = 1.45, 5.4  # underside of the base plate; seam of base plate and body on the rear wall
YR, YF = 0.76, 107.4
BY = (YR + YF) / 2
by = lambda y: round(y - BY, 3)
fz = lambda z: round(z - B0, 3)
i2 = i - 0.1
BODY = soft([[-i2, 0], [i2, 0], [i2, fz(9.7)], [34.65, fz(ZD)], [-34.65, fz(ZD)], [-i2, fz(9.7)]], [0, 0, 0, 0.35, 0.35, 0], 4)
DX0, DX1, DY0, DY1 = 3.75, 31.5, 25.1, 92.85
m2 = lambda y: 2 * CY - y
OPEN = soft(
    [
        [by(31.3), fz(ZD + 3)],
        [by(31.3), fz(ZD)],
        [by(36.0), fz(13.05)],
        [by(m2(36.0)), fz(13.05)],
        [by(m2(31.3)), fz(ZD)],
        [by(m2(31.3)), fz(ZD + 3)],
    ],
    [0, 0.5, 0.8, 0.8, 0.5, 0],
    5,
)
CHAN = [
    [by(31.5), fz(ZD + 3)],
    [by(31.5), fz(ZD)],
    [by(35.05), fz(FL)],
    [by(83.1), fz(FL)],
    [by(86.6), fz(ZD)],
    [by(86.6), fz(ZD + 3)],
]
POCK = soft(
    [[by(35.95), fz(13.2)], [by(39.2), fz(10.0)], [by(m2(39.2)), fz(10.0)], [by(m2(35.95)), fz(13.2)]], [0, 2.5, 2.5, 0], 6
)
cuts = [dict(side=CHAN, w=2 * DX0 + 1.0, cut=True)]
for s in (-1, 1):
    cuts += [
        dict(xy=soft(rect(DX1 - DX0, DY1 - DY0), 2.3), h=30, at=[s * (DX0 + DX1) / 2, by((DY0 + DY1) / 2), fz(FL)], cut=True),
        dict(side=OPEN, w=8, at=[s * 35.3, 0, 0], cut=True),
        dict(side=POCK, w=4.8, at=[s * 34.6, 0, 0], cut=True),
        dict(
            pts=[[s * 32.15, fz(10.0)], [s * 34.95, fz(10.0)], [s * 32.15, fz(13.0)]],
            d=round(m2(37.9) - 37.9, 3),
            at=[0, by(CY), 0],
        ),
    ]
P.part(
    "housing",
    "Black body with two docks",
    "panel",
    dict(
        w=photo(2 * i2, "TOP", "fills the sleeve from side to side", 0.3),
        d=photo(YF - YR, "SIDE", "from the rear wall to the front panel", 0.8),
        h=photo(ZD - B0, "SIDEV", "from its seam to the black deck", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(
        deck_below_sleeve=photo(hh - ZD, "SIDEV", "the black deck lies lower than the bands", 0.15),
        dock_w=photo(DX1 - DX0, "TOP", "opening of a dock in the deck", 0.1),
        dock_d=photo(DY1 - DY0, "TOP", "opening of a dock in the deck", 0.1),
        dock_corner_r=photo(2.3, "TOP", "corners of the opening", 0.2),
        dock_floor_below_deck=est(ZD - FL, "thickness of the remote; always covered by it, no picture of an empty dock", 1.0),
        channel_w=photo(2 * DX0, "TOP", "between the docks", 0.1),
        channel_rear_slope=photo(35.05 - 31.5, "TOP", "length of the slope at the rear end of the channel, in plan", 0.1),
        side_opening_top=photo(m2(31.3) - 31.3, "SIDEV", "length of the opening of the outer side at the deck", 0.3),
        side_opening_bottom=photo(m2(36.0) - 36.0, "SIDE", "the same at the light bar", 0.5),
        rear_set_back=photo(YR, "SIDE", "rear wall behind the edge of the sleeve", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.3,
        base="its seam with the base plate",
        solids=[dict(pts=BODY, d=round(YF - YR, 3))] + cuts,
    ),
    material="plastic (est)",
    colour="#161617",
    finish="very fine matt grain",
    detail=[
        "The deck is flush with the face of the docked remotes. A dark gap of 0.7 to 0.9 mm runs round each remote.",
        "The outer side of each dock is open down to the light bar, with slanted ends; the channel between the docks is open too, so the names on the remotes can be read.",
        "Inside (CUT, PCB): one circuit board on the base plate, about 14 LEDs along each long side, six round clips; not modelled.",
    ],
    mount="slides into the sleeve",
    refs=[
        ("TOP", "deck, docks and channel"),
        ("SIDE", "outer side with its slope and the light bar"),
        ("OBL", "the same at an angle"),
        ("REAL", "a real one"),
    ],
    build=[
        "Pull the section along the depth.",
        "Cut both docks, the channel with its sloped ends and the two side openings.",
        "Cut the slanted seat of the light bars, round every edge 0.3 mm.",
    ],
    unknown=["floor of the docks with its contacts", "wall thickness", "screws"],
)
P.place("housing", "housing", half, BY, B0)

P.part(
    "base_plate",
    "Base plate",
    "panel",
    dict(
        w=photo(2 * i2, "CUT", "between the side strips of the sleeve", 0.4),
        d=photo(YF - 0.94, "SIDE", "its rear edge stands 0.94 behind the sleeve", 0.8),
        h=photo(
            B0 - ZB, "OBL", "from its underside (1.35 above the desk on OBL, 1.65 on SIDE) to the seam on the rear wall", 0.3
        ),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="pts",
        pts=[[-i2 + 0.5, 0], [i2 - 0.5, 0], [i2, 0.6], [i2, B0 - ZB], [-i2, B0 - ZB], [-i2, 0.6]],
        c="photo",
        src="SIDE",
        tol=0.4,
        base="its underside",
    ),
    material="plastic (est)",
    colour="#131314",
    finish="matt",
    detail=["Seen as a black strip in the lower cut of the sleeve, down to 1.45 mm above the desk."],
    mount="lies on the inside of the sleeve",
    refs=[
        ("SIDE", "its edge in the lower cut and at the rear"),
        ("CUT", "its edge in the lower cut"),
        ("PCB", "from above, with the board"),
    ],
    build=["Pull the outline along the depth."],
    unknown=["underside: screws, label, vents"],
)
P.place("base_plate", "base_plate", half, round((0.94 + YF) / 2, 3), ZB, parent="housing")

# fluted front panel: 17 hollow flutes
PF, NF = 4.02, 17
FD, FW = 1.0, 3.1
YC = 108.5
front = [[-35.0, -1.5]]
for k in range(NF):
    c = 0.2 + (k - 8) * PF
    r = (FW * FW / 4 + FD * FD) / (2 * FD)
    a = math.degrees(math.asin(FW / 2 / r))
    front += [[x, round(y, 3)] for x, y in arc(c, r - FD, r, -90 - a, -90 + a, 8)]
front += [[35.0, 0], [35.0, -1.5]]
front[1:1] = [[-35.0, 0]]
P.part(
    "front_panel",
    "Fluted front panel",
    "panel",
    dict(
        w=photo(70.0, "FRONT", "between the side walls of the sleeve", 0.4),
        d=photo(1.5, "FRONT", "the flutes are 1.0 deep; the rest is hidden", 0.6),
        h=photo(17.4, "FRONT", "from the lower to the upper sheet", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        flutes=photo(NF, "FRONT", "counted", 0),
        pitch=photo(PF, "FRONT", "read in two pictures of the film", 0.05),
        flute_w=photo(FW, "FRONT", "width of one hollow", 0.3),
        flute_depth=photo(FD, "FRONT", "depth of one hollow", 0.2),
        set_back=photo(float(D) - YC, "SIDEV", "ridges behind the front edge of the sleeve", 0.3),
    ),
    profile=dict(
        kind="solids", c="photo", src="FRONT", tol=0.3, base="the lower sheet of the sleeve", solids=[dict(xy=front, h=17.4)]
    ),
    material="plastic (est)",
    colour="#141415",
    finish="matt",
    detail=["Hollow upright flutes with flat ridges of about 0.9 mm between them, from side to side."],
    mount="stands behind the front edge of the sleeve; piece of its own or one with the body",
    refs=[("FRONT", "whole panel"), ("REALLAP", "a real one from the front"), ("REAL", "place of the front band above it")],
    build=["Pull the outline up."],
    unknown=["whether it is a piece of its own"],
)
P.place("front_panel", "front_panel", half, YC, pad + T + 0.05, parent="housing")

# light bars
LX0, LX1, LZ0, LZ1, LY0, LY1 = 34.1, 32.3, 11.0, 12.9, 38.2, 79.9
LL = LY1 - LY0
for side, s in (("left", -1), ("right", 1)):
    q = lambda X, z: [round(s * (X - 33.2), 3), round(z - 10.4, 3)]
    tips = []
    for e in (-1, 1):
        E_ = lambda y: round(e * (LL / 2 - y), 3)
        o, n = round(s * 1.4, 3), round(-s * 1.4, 3)
        tips += [
            dict(
                xy=[
                    [o, E_(-1)],
                    [0, E_(-1)],
                    [0, E_(0)],
                    [round(s * 0.6, 3), E_(0.7)],
                    [round(s * 0.9, 3), E_(2.2)],
                    [o, E_(2.2)],
                ],
                h=5,
                at=[0, 0, -1],
                cut=True,
            ),
            dict(
                xy=[
                    [n, E_(-1)],
                    [0, E_(-1)],
                    [0, E_(0)],
                    [round(-s * 0.6, 3), E_(0.7)],
                    [round(-s * 0.9, 3), E_(2.2)],
                    [n, E_(2.2)],
                ],
                h=5,
                at=[0, 0, -1],
                cut=True,
            ),
        ]
    P.part(
        f"light_bar_{side}",
        f"Light bar, {side} side",
        "led",
        dict(
            w=photo(LX0 - LX1, "TOP", "seen from above", 0.2),
            d=photo(LL, "TOP", "tip to tip", 0.3),
            h=photo(LZ1 - LZ0 + 0.6, "SIDE", "11.0 to 12.9 mm above the desk, 0.6 inside", 0.4),
        ),
        look=dict(type="led", style="bar"),
        dims=dict(lean_deg=photo(45, "SIDE", "its face leans outward", 6), tip_len=photo(2.2, "SIDEV", "pointed ends", 0.4)),
        light=dict(
            colour="#23b8ff",
            where="the whole bar; on the maker's pictures it runs from cyan at the rear over blue to violet at the front, also orange or green; white-blue on REAL",
            off="light grey, milky",
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="SIDEV",
            tol=0.3,
            base="10.4 mm above the desk",
            solids=[dict(pts=[q(LX0, LZ0), q(LX1, LZ1), q(LX1 - 0.5, LZ1 - 0.5), q(LX0 - 0.5, LZ0 - 0.5)], d=round(LL, 3))]
            + tips,
        ),
        material="milky plastic",
        colour="#8f949c",
        finish="satin",
        refs=[
            ("SIDE", "lit cyan"),
            ("SIDEV", "off, with its pointed ends"),
            ("TOP", "both from above"),
            ("REAL", "lit, a real one"),
        ],
        build=["Slanted bar with pointed ends in the seat of the body."],
        unknown=["number of light zones (about 14 LEDs in a row on PCB)"],
    )
    P.put(
        f"light_bar_{side}",
        f"receiver.light_{side}",
        (photo(ux(s * 33.2), "TOP", "middle", 0.1), photo((LY0 + LY1) / 2, "TOP", "middle", 0.15)),
        "receiver",
        f"Light bar {side}",
        z_base=10.4,
    )

for name, y0, y1 in (("rear", 0.3, 17.3), ("front", 102.1, 109.8)):
    P.part(
        f"pad_{name}",
        f"Pad under the {name} foot",
        "foot",
        dict(
            w=photo(
                71.4, "OBL", "its left end is almost level with the metal foot; the right end is taken as the mirror image", 0.8
            ),
            d=photo(y1 - y0, "SIDEV", "length of the black strip", 0.6),
            h=PAD,
        ),
        look=dict(type="foot"),
        dims=dict(corner_r=est(0.3, "the corners look sharp on OBL", 0.3)),
        material="rubber (est)",
        colour="#121213",
        finish="matt",
        mount="stuck on the underside of the sleeve",
        refs=[
            ("OBL", "strip below the sleeve, almost level with its ends"),
            ("SIDEV", "the same"),
            ("REALLAP", "black strip below a real one"),
            ("DARK", "side view"),
        ],
        build=["Rounded plate."],
        unknown=["outline from below; whether it is one strip across the foot or two pads"],
    )
    P.place(f"pad_{name}", f"pad_{name}", half, round((y0 + y1) / 2, 3), 0, parent="sleeve")

# rear socket: only its frame and the gap in the board can be seen from inside
UX, UZ = 22.5, 10.0
P.part(
    "usb_socket",
    "USB socket in the rear wall (kind and place estimated)",
    "socket",
    dict(
        w=est(
            12.1,
            "the board has a gap of 11.3 mm and the wall a frame 13.7 mm wide on PCB, which fits a USB type B socket; the socket itself is left out there",
            2.0,
        ),
        hgt=est(10.9, "USB type B", 3.0),
        protrude=est(0.1, "level with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb_b_receptacle",
    material="steel, nickel plated (est)",
    colour="#c9c6c0",
    finish="metal, nickel",
    detail=["The maker names USB as the only connection of the Pro; no RCA sockets."],
    refs=[
        ("PCB", "frame in the rear wall and gap in the board"),
        ("SHEET8", "light falls through the opening"),
        ("REALLAP", "cable at the rear"),
        ("USBFOOT", "size of a type B socket"),
    ],
    build=["Standard socket. Check with the first picture of the rear."],
    unknown=["kind of socket", "exact place"],
)
P.put(
    "usb_socket",
    "rear.usb",
    (est(ux(UX), "read from PCB with a straight-line projection", 1.5), est(UZ, "between base plate and deck", 2.5)),
    "rear",
    "USB",
    face="rear",
    face_y=YR,
)

# ---- 5. THE REMOTE ---------------------------------------------------------------------------------------------------------------------
# own frame: middle of the remote, z from its underside. Plan from TOP; heights from R1A and R1B, checked on RREC (6.9) and REALREM (7.1)
RW, RL, RC = 24.87, 66.04, 2.2
CH, CI = 0.42, 0.5  # bright chamfer: height, width
HOLE = -15.98
BAND = 4.95  # lower edge of the metal at the rear end
GW, GF, GR = 11.2, 31.8, -14.2  # glass: half width, front end, rear end
SL0, SL1 = -16.0, -19.9  # slanted end of the metal side: at the underside, at the band
notch = arc(0, HOLE, 5.4, 151, 29, 16)  # edge round the hole, from the left to the right
OUTG = soft([[GW, GR], [GW, GF], [-GW, GF], [-GW, GR], [-5.75, GR]], [1.1, 1.1, 1.1, 1.1, 0], 6)
OUTG = OUTG[:-1] + arc(-6.25, GR + 1.0, 1.0, -90, -25, 4) + notch[1:-1] + arc(6.25, GR + 1.0, 1.0, 205, 270, 4)
MCUT = [[SL0 + 0.5, -1], [SL0, 0], [SL1, BAND], [-40, BAND], [-40, -1]]
P.part(
    "remote_case",
    "Remote, metal case",
    "panel",
    dict(
        w=photo(RW, "TOP", "outside; the shop says 25", 0.1),
        d=photo(RL, "TOP", "outside; the shop says 65", 0.15),
        h=photo(
            RT,
            "R1A",
            "underside to top face; 6.86 on R1A and R1B, 6.91 on RREC, 7.1 on the real one. The shop says 8, see gaps",
            0.2,
        ),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=photo(RC, "TOP", "corners in plan", 0.15),
        chamfer_w=photo(CI, "TOP", "bright polished chamfer round the top", 0.05),
        chamfer_h=photo(CH, "R1A", "the same, height", 0.07),
        rear_band=photo(RT - BAND, "R1A", "height of the metal at the rear end, with the chamfer", 0.1),
        side_cut_bottom=photo(
            SL0, "R1B", "end of the metal at the underside, from the middle of the remote toward the rear", 0.15
        ),
        side_cut_top=photo(SL1, "R1B", "the same at the band", 0.15),
        glass_seat_depth=est(0.8, "thickness of the glass is not seen", 0.4),
        wall=est(1.0, "usual wall of a milled case; not seen", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="R1A",
        tol=0.1,
        base="underside of the remote",
        solids=[
            dict(inset=[[0.25, 0], [0, 0.25], [0, round(RT - CH, 3)]], w=RW, d=RL, r=RC),
            dict(inset=[[0, 0], [CI, CH]], w=RW, d=RL, r=RC, at=[0, 0, round(RT - CH, 3)], colour="#d9dadd", metal=True),
            dict(
                inset=[[0, 0], [0, 0.03]],
                w=round(RW - 2 * CI, 3),
                d=round(RL - 2 * CI, 3),
                r=round(RC - CI, 3),
                at=[0, 0, round(RT - 0.02, 3)],
            ),
            dict(side=MCUT, w=40, cut=True),
            dict(xy=OUTG, h=3, at=[0, 0, RT - 0.8], cut=True),
            dict(cyl=[9.1, 20], at=[0, HOLE, -5], cut=True),
        ],
    ),
    material="aluminium (the maker: full aluminium casing)",
    colour="#3b3c40",
    finish="aluminium, bead-blasted, anodised graphite, half matt; chamfer cut bright and polished (#d9dadd)",
    detail=[
        "Maker's name on the left long side, white, from 14.1 mm behind to 1.9 mm in front of the middle, 1.4 to 4.85 mm above the underside: blank zone.",
        "Partner's name on the right long side, from 15.0 mm behind the middle to the middle, 1.7 to 5.3 mm above the underside: blank zone (REAL, R1A).",
        "On REALREM the flash makes the sides light grey (#a4a2ab) while the top stays dark (#2c2d31).",
    ],
    refs=[
        ("R1A", "top, right side, rear end"),
        ("R1B", "top, left side, rear end"),
        ("REALREM", "a real one"),
        ("REAL", "two real ones in the docks"),
        ("RREC", "on a record"),
    ],
    build=[
        "Rounded box with a flat chamfer round the top.",
        "Cut the rear lower part away with a slanted end.",
        "Cut the seat of the glass and the hole.",
    ],
    unknown=["underside: contacts, label, magnetic foot"],
)
SP, SW2, SD = 2.87, 2.0, 0.32
VY = [-17.75 - SP * k for k in range(5)]
RP, RD2, RW2 = 2.92, 0.4, 2.1
XE, YE = 12.43, -32.85


def hollow(c, w, d, n=6):
    """one hollow of the shell as [place along the edge, depth]"""
    r = (w * w / 4 + d * d) / (2 * d)
    a = math.degrees(math.asin(w / 2 / r))
    return [
        [c + r * math.sin(math.radians(t)), d - r + r * math.cos(math.radians(t))]
        for t in [-a + 2 * a * k / n for k in range(n + 1)]
    ]


leftside = []  # from the front to the rear
for v in VY:
    leftside += [[-(XE - max(0, d)), y] for y, d in hollow(v, SW2, SD)[::-1]]
rear = []
for k in range(7):
    rear += [[x, YE + max(0, d)] for x, d in hollow((k - 3) * RP + 0.05, RW2, RD2)]
corner = [[-12.35, -31.4], [-11.1, -32.75]]
SHELL = (
    [[-XE, -13.0]]
    + leftside
    + corner
    + rear
    + [[-x, y] for x, y in corner[::-1]]
    + [[-x, y] for x, y in leftside[::-1]]
    + [[XE, -13.0]]
)
SHELL = [[round(x, 3), round(y, 3)] for x, y in SHELL]
P.part(
    "remote_shell",
    "Remote, fluted black shell at the rear end",
    "panel",
    dict(
        w=photo(2 * XE, "R1A", "over the ridges", 0.1),
        d=photo(-13.0 - YE, "R1A", "seen part 16.9 mm; it runs on under the metal", 2.0),
        h=photo(BAND, "R1A", "underside to the metal band", 0.1),
    ),
    look=dict(type="panel"),
    dims=dict(
        side_flutes=photo(5, "R1A", "on each long side", 0),
        side_pitch=photo(SP, "R1A", "pitch", 0.05),
        side_flute_depth=photo(SD, "R1A", "depth", 0.06),
        rear_flutes=photo(7, "R1A", "on the rear end", 0),
        rear_pitch=photo(RP, "R1A", "pitch", 0.05),
        rear_flute_depth=photo(RD2, "R1A", "depth", 0.08),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="R1A",
        tol=0.1,
        base="underside of the remote",
        solids=[
            dict(xy=SHELL, h=BAND),
            dict(
                side=[
                    [SL0 - (-13.0 + YE) / 2 + 0.8, -1],
                    [SL0 - (-13.0 + YE) / 2, 0],
                    [SL1 - (-13.0 + YE) / 2, BAND],
                    [SL1 - (-13.0 + YE) / 2, BAND + 1],
                    [30, BAND + 1],
                    [30, -1],
                ],
                w=40,
                cut=True,
            ),
        ],
    ),
    material="rubber or soft-touch plastic with a coarse grain (est)",
    colour="#19191a",
    finish="matt, coarse grain",
    detail=["Hollow upright flutes with flat ridges of about 0.9 mm; both rear corners are cut flat."],
    refs=[
        ("R1A", "right side and rear"),
        ("R1B", "left side and rear"),
        ("RIN", "the shell without the metal case"),
        ("REALREM", "a real one, the same pitch"),
    ],
    build=["Pull the fluted outline up, cut its front end slanted."],
    unknown=["how it goes on under the metal case"],
)
P.part(
    "remote_glass",
    "Remote, glass of the touch screen",
    "lens",
    dict(w=photo(2 * GW, "TOP", "outline", 0.1), d=photo(GF - GR, "TOP", "outline", 0.1), h=est(0.78, "thickness not seen", 0.4)),
    look=dict(type="lens"),
    dims=dict(corner_r=photo(1.1, "TOP", "corners", 0.15), notch_r=photo(5.4, "TOP", "round notch at the hole", 0.15)),
    profile=dict(kind="solids", c="photo", src="TOP", tol=0.1, base="0.8 mm below the top face", solids=[dict(xy=OUTG, h=0.78)]),
    material="cover glass over an OLED screen",
    colour="#050506",
    finish="glossy black",
    detail=[
        "Flush with the metal; on the real ones a fine bright line runs round it.",
        "Round notch with small fillets round the hole.",
    ],
    refs=[("TOP", "outline"), ("R1A", "outline at an angle"), ("REAL", "two real ones"), ("REALREM", "edge line")],
    build=["Pull the outline up."],
)
AX0, AX1, AY0, AY1 = -9.5, 9.5, -6.8, 30.4
P.part(
    "remote_screen",
    "Remote, lit field of the OLED touch screen",
    "display",
    dict(
        w=photo(AX1 - AX0, "R1A", "lit picture", 0.4),
        d=photo(AY1 - AY0, "REALREM", "lit picture; front end from R1A, rear end from the real one", 0.8),
        h=est(0.02, "seen through the glass", 0.02),
    ),
    look=dict(type="display", style="oled"),
    dims=dict(corner_r=photo(1.6, "R1A", "corners of the lit picture", 0.4)),
    light=dict(
        colour="#5a3fd0",
        where="own pictures; here the state in the dock: dark ground with a violet and blue glow, letter A or B, charge in percent, bar, three dots",
        off="black, not to be told from the glass",
    ),
    material="OLED behind glass",
    colour="#0a0914",
    finish="glossy",
    detail=[
        "Draw an own, generic picture, not the maker's. Its layout in the dock, in mm from the middle of the remote, x right, y toward the player: box with the letter A or B x -8.1 to -3.45, y 19.9 to 24.4; charge in percent x -0.9 to 5.8, y 21.0 to 23.4; bar x -8.1 to 8.4, y 25.7 to 27.0; three dots 0.7 wide at x -1.65, 0.25, 2.1, y 28.8 (TOP).",
        "The picture turns by 180 degrees: upright for the player in the dock, upright with the hole below on the record.",
    ],
    refs=[
        ("TOP", "in the dock"),
        ("REAL", "two real ones, charging"),
        ("REALREM", "on the record"),
        ("R1A", "own picture of a user"),
    ],
    build=["A thin glowing field on the glass."],
    unknown=["pixels and exact size of the panel"],
)
ring = [[3.75, 0.2], [4.5, 0.2], [4.5, RT - 0.02], [3.7, RT - 0.7], [3.7, 1.0], [3.75, 0.2]]
P.part(
    "remote_ring",
    "Remote, turning metal sleeve of the hole (rotary sensor)",
    "ring",
    dict(dia=photo(9.1, "TOP", "outside of the bevel", 0.05), h=photo(RT - 0.2, "R1A", "through the whole remote", 0.3)),
    look=dict(type="ring"),
    dims=dict(
        hole_dia=photo(7.4, "TOP", "free hole for the spindle", 0.08),
        bevel_depth=photo(0.7, "R1A", "bevel toward the hole", 0.15),
        windows=photo(6, "TOP", "round studs in the wall of the hole", 0),
        window_dia=photo(1.5, "R1A", "one stud", 0.2),
        window_below_top=photo(2.1, "R1A", "their middle below the top face", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="R1A",
        tol=0.15,
        base="underside of the remote",
        solids=[dict(rz=ring)]
        + [
            dict(
                cyl=[1.5, 0.5],
                at=[
                    round(3.95 * math.cos(math.radians(30 + 60 * k)), 3),
                    round(3.95 * math.sin(math.radians(30 + 60 * k)), 3),
                    round(RT - 2.1, 3),
                ],
                axis=[round(-math.cos(math.radians(30 + 60 * k)), 4), round(-math.sin(math.radians(30 + 60 * k)), 4), 0],
                colour="#5c5d60",
            )
            for k in range(6)
        ],
    ),
    material="metal, polished bevel; dark wall inside",
    colour="#c6c8cc",
    finish="polished metal",
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "the maker's film shows it turning freely on the spindle", 0)),
    refs=[
        ("R1A", "bevel, wall, studs"),
        ("RHOLE", "bevel and six studs, close"),
        ("RING", "the ring alone"),
        ("RIN", "the ring with its flange"),
        ("REALREM", "with a spindle in it"),
    ],
    build=["Revolve the profile, add six small studs in the wall."],
    unknown=["what the studs are: magnets or spring balls that hold the spindle"],
)

WHITE = "#f2f2f4"
for dock, s in (("a", -1), ("b", 1)):
    N = dock.upper()
    cx, z0 = ux(s * CX), FL
    P.place(
        "remote_case",
        f"remote_{dock}.case",
        photo(cx, "TOP", "middle of the docked remote", 0.05),
        photo(CY, "TOP", "middle of the docked remote", 0.05),
        z0,
        parent="housing",
    )
    P.place("remote_shell", f"remote_{dock}.shell", cx, round(CY + (-13.0 + YE) / 2, 3), z0, parent=f"remote_{dock}.case")
    P.place(
        "remote_ring",
        f"remote_{dock}.ring",
        photo(cx, "TOP", "middle of the hole", 0.05),
        photo(CY + HOLE, "TOP", "middle of the hole", 0.05),
        z0,
        parent=f"remote_{dock}.case",
    )
    P.place("remote_glass", f"remote_{dock}.glass", cx, CY, round(z0 + RT - 0.8, 3), parent=f"remote_{dock}.case")
    P.put(
        "remote_screen",
        f"remote_{dock}.screen",
        (photo(cx, "TOP", "middle of the lit field", 0.3), photo(CY + (AY0 + AY1) / 2, "TOP", "middle of the lit field", 0.5)),
        f"dock_{dock}",
        f"Touch screen of remote {N}",
        z_base=round(z0 + RT - 0.02, 3),
    )
    on = dict(on=f"remote_{dock}.screen")
    at = lambda x0, y0, x1, y1: [round(cx + x0, 3), round(CY + y0, 3), round(cx + x1, 3), round(CY + y1, 3)]
    P.brand(at(-7.8, 5.4, 7.9, 9.0), "TOP", "maker's name on the screen", **on)
P.brand([ux(-31.5), 5.0, ux(5.1), 10.8], "TOP", "maker's name and the framed word PRO on the rear band")
P.brand(
    [round(CY - 14.3, 2), round(FL + 1.3, 2), round(CY + 2.0, 2), round(FL + 4.95, 2)],
    "SIDEV",
    "maker's name on the left side of remote A",
    face="left",
)
P.brand(
    [round(CY - 15.1, 2), round(FL + 1.6, 2), round(CY + 0.1, 2), round(FL + 5.4, 2)],
    "REAL",
    "partner's name on the right side of remote B",
    face="right",
)

# ---- 6. PROOF AND WORDS ----------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(part="sleeve", material="aluminium", finish="bead-blasted, anodised dark grey", color="#4a4b50", src="SIDE"),
    dict(part="body", material="plastic (est)", finish="fine matt grain", color="#161617", src="TOP"),
    dict(
        part="remote",
        material="aluminium",
        finish="bead-blasted, anodised graphite, polished chamfer",
        color="#3b3c40",
        src="R1A",
    ),
]
P.specs = dict(
    power="USB from the computer (receiver); battery in each remote",
    weight_remote_kg=tp(0.018, "SHOP"),
    battery_life_h=pub(15, "MAKER"),
    screen="OLED touch screen",
    radio="two antennas in the receiver",
    connection="USB, HID only; no RCA sockets",
)
P.io = [dict(panel="rear", what="USB, kind not seen", count=1)]
P.check("receiver, width (its length set to 110)", 72.75, 73, "MAKER", 1.0)
P.check("remote, width", RW, 25, "SHOP", 1.5)
P.check("remote, length", RL, 65, "SHOP", 2.0)
P.check("remote, thickness, real photo against renders", 7.07, RT, "REALREM", 4.0)
P.check("receiver, height, newest render against SIDE", 21.5, 20.83, "SIDE", 4.0)
DOCK = "The remote is counted as lying in its dock."
for key, name, note in (
    ("REAL", "REAL unit, still of the first look", "Corners of both remotes, holes, light bar and side strip."),
    ("OBL", "Receiver at an angle", "Corners read on the enlarged picture."),
    ("CUT", "Newest maker render, March 2026", "Corners of the sleeve."),
    ("R1A", "Remote A, right side", DOCK),
    ("R1B", "Remote B, left side", DOCK),
    ("RREC", "Remote on a record", DOCK),
    ("REALREM", "REAL remote on a record", DOCK),
):
    P.camera_file(
        key,
        f"work/cam-{key.lower()}.json",
        name=name,
        note="Marks are crossings of snapped edges or corners read on the enlarged picture. " + note,
    )
P.flat_file("TOP", "work/flat.json", note="maker render from straight above")
P.gaps = [
    "Not on sale: the newest source (maker's article, picture file of March 2026) says the hardware is final, the firmware is not, no date. No manual, drawing, FCC picture, spare part or used unit exists yet.",
    "Real photos: 5 (two stills of the first look at NAMM 2025, one of a receiver beside a laptop, one of a remote in two versions). Looked at: phasedj.com with its articles and support, sonovente, bonedo, gearnews, digitaldjtips, djmag (403), engadget, djlifemag, virtualclubbinglife (refused), gear4music and muziker (refused), fullcompass and thomann (bot check), enginedj forum, djcity, rekordbox, the stills of three videos, used units with fetch.py used: none.",
    "Height of the receiver: the shop says 24 mm, every picture says 20.8 (tolerance 0.5). Forced to 24 mm the angled renders miss by 4.7 px instead of 0.8. The maker gives no height. 24 is kept only as the published value.",
    "Thickness of the remote: the shop says 8 mm; two maker renders, a third one on a record and the real photo say 6.9 to 7.1. A magnetic foot of about 1 mm under the remote, hidden on every picture, would explain it. Not seen, so not modelled.",
    "Rear: no picture from outside. From inside (PCB) there is a frame 13.7 mm wide in the right half of the rear wall, taken as the USB socket (estimate), and a small metal fitting 6.8 x 5 mm with a black ring near X -15 whose use is unknown. It is not modelled.",
    "Left: straight on only for the rear half (SIDE), the rest from above at an angle. Right: only at an angle (REAL, FRONT); taken as the mirror image of the left. Detail pictures: rear band and dock A (CLOSE), hole of the remote (RHOLE, RING).",
    "Bottom: no picture. Screws, label, outline of the pads and the seam below the feet are missing.",
    "Docks: always with remotes in them. Floor, contacts and the depth are missing; the depth is taken from the thickness of the remote.",
    "Underside of the remote: no picture. Contacts, label and the hold on the record are missing.",
    "One of the 71 image entries is only a link: the poster home-hero-animation-poster.webp of the maker answered 403 and was left alone, so it has no view and no text.",
    "The CAD changed a little between the pictures. Used here: the state with a black pad under each foot, seen on OBL, on the film SIDEV and on the real photo REALLAP (cut along the desk 4.15, side strip up to 9.55, notch 6.7). SIDE and the newest render CUT show no pad and the metal down to the desk, with 3.6, 9.7 and 6.1 there and the same total on SIDE. The older film FRONT has a cut of 2.5. CUT gives a total height of 21.5, weaker than the others. A real unit should be measured there.",
    "Front panel: flutes measured on the older film only; the real one (REALLAP) shows the same flutes, too small to count.",
    "Inside: seen on maker renders (board, LEDs, batteries, screen module, sensor ring); not measured and not modelled.",
    "What is in the box besides receiver and two remotes (cable, magnetic stickers) is not confirmed for the Pro, so no cable and no sticker is given. Those of the Phase Essential are in the packet mwm-phase.",
]
P.brief = dict(
    summary="Small receiver box: a black plastic body with two docks in an open dark grey aluminium sleeve, a light bar on each side and a fluted front; two flat aluminium remotes with a glass touch screen, a spindle hole and a fluted black rear end lie in the docks.",
    start_from="mwm-phase shares only the idea (bent sleeve, two docks); every number here is the Pro's own.",
    new_shapes=["sleeve", "housing", "front_panel", "light_bar_left", "remote_case", "remote_shell", "remote_glass"],
)
P.play = [
    "Touch screen: tap or swipe for cues, stems and effects of the DJ software.",
    "Remote on the record: its turning sleeve and motion sensors send the movement to the receiver.",
]
P.extra["units"] = [
    dict(
        id="receiver",
        name="Receiver",
        pieces=[
            "sleeve",
            "housing",
            "base_plate",
            "front_panel",
            "light_bar_left",
            "light_bar_right",
            "pad_rear",
            "pad_front",
            "usb_socket",
        ],
        x0=0,
        y0=0,
        w=float(W),
        d=float(D),
        h=hh,
    ),
    dict(
        id="remote",
        name="Remote (two)",
        pieces=["remote_case", "remote_shell", "remote_glass", "remote_screen", "remote_ring"],
        x0=round(ux(-CX) - RW / 2, 2),
        y0=round(CY - RL / 2, 2),
        w=RW,
        d=RL,
        h=RT,
    ),
]

sys.exit(0 if P.write(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
