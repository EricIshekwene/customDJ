"""Livid Instruments OhmRGB packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (from the packet folder)
It needs the private raw folder /home/user/raw/livid-ohmrgb/ (see fetch.py).

How the numbers were read. No drawing with sizes exists. The maker's printable overlay of the Ohm64 face plate (a line drawing) gives the place of every
opening; the OhmRGB uses the same layout (its own top photo fits that drawing to 0.15 mm). Seven photos of the OhmRGB were then solved together
(cameras + sizes of arcs, slots, pads, knobs and cheeks at once). All readings are in units of the overlay, 'u': x from the middle of the panel to the
right, y down the leaning panel toward the player, h square to the panel. S turns them into mm; the helpers below turn them into the frame of the
packet: x from the left end, y in plan from the rearmost point, z above the desk.

The scale S. 0.4541 mm = 25.4 mm (one inch) from knob to knob. It rests on: the pitch of the DIP switch and of the pin header on the rear (2.54 mm parts:
0.453 to 0.460), the OhmRGB Slim (same layout, 895 u wide, sold as 16 inches: 0.4541), the MIDI holes (0.456) and the USB mouth of the Ohm64 (0.448), and the
fader slots (60 mm travel + 8 mm stem need at least 0.443). The two published widths of the OhmRGB differ by 26 mm: 419 (shop) and 445 (bonedo). S gives 431.2.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "livid-ohmrgb"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ------------------------------------------------------------------------------------------------------------------
S_ = P.source
Q_ = dict(tag="photo", tol=0.4)
S_(
    "OVERLAY",
    "photo/bonedo_ohm64overlay.jpg",
    title="Maker's printable overlay of the Ohm64 face plate: line drawing of every opening (same layout as the OhmRGB)",
    tag="photo",
    tol=0.3,
)
S_("TOP", "photo/rekkerd_livid_ohm64_rgb.jpg", title="Maker photo of the OhmRGB straight from above, 1024 px", **Q_)
S_("HERO", "photo/cdm_ohmrgb_1.jpg", title="Maker photo of the OhmRGB from the front right, 1600 px", **Q_)
S_("BTOP", "photo/bonedo_IMG_3396.jpg", title="bonedo review photo: OhmRGB straight from above, keys unlit", **Q_)
S_("BTOP2", "photo/bonedo_IMG_3398.jpg", title="bonedo review photo: OhmRGB straight from above, keys lit", **Q_)
S_("LEFT", "photo/bonedo_IMG_3392.jpg", title="bonedo review photo: OhmRGB from the left end, unlit", **Q_)
S_("LOW", "photo/bonedo_IMG_3402.jpg", title="bonedo review photo: OhmRGB low from the left front, lit", **Q_)
S_("ANGLE", "photo/bonedo_IMG_3400.jpg", title="bonedo review photo: OhmRGB from the front left, lit", **Q_)
S_("ANGLE2", "photo/bonedo_IMG_3404.jpg", title="bonedo review photo: OhmRGB from the front left, three colours", **Q_)
S_("REAR", "photo/bonedo_IMG_3389.jpg", title="bonedo review photo: rear wall of the OhmRGB", tag="photo", tol=0.5)
S_("REAR_M", "photo/crossfadr_OhmRGB_back-1.jpg", title="Maker photo of the rear, 630 px", tag="photo", tol=0.8)
S_(
    "REAR_X",
    "photo/bonedo_XPC_Expansion_Controllers.jpg",
    title="Maker photo: rear with an XPC box on its ribbon cable",
    tag="photo",
    tol=0.8,
)
S_("CHEEK", "photo/bonedo_IMG_3391.jpg", title="bonedo review photo: wooden cheek with the burnt lettering, close up")
S_("XCAP", "photo/bonedo_IMG_3395.jpg", title="bonedo review photo: wooden crossfader cap and pads, close up")
S_("KNOBS", "photo/googleapis_IMG_3394.jpg", title="bonedo review photo: knobs, close up")
S_("FADERS", "photo/googleapis_IMG_3403.jpg", title="bonedo review photo: fader caps, slots and arcs, close up")
S_("FKEYS", "photo/googleapis_IMG_3407.jpg", title="bonedo review photo: F keys, tap key, lettering and right cheek")
S_("BOX", "photo/googleapis_IMG_3387.jpg", title="bonedo review photo: OhmRGB on its shipping box")
S_("CHROME", "photo/djworx_ohmRGB_chrome_2.jpg", title="Midnight Chrome edition of the OhmRGB from the front")
S_(
    "OHM_TOP",
    "photo/audiofanzine_livid-instruments-ohm64-6406892.jpg",
    title="Used Ohm64 (sister, same openings) from above, 4032 px",
    **Q_,
)
S_("OHM_REAR", "photo/audiofanzine_livid-instruments-ohm64-2233910.jpg", title="Used Ohm64 (sister) from behind, 4032 px", **Q_)
S_("OHM_ARCS", "photo/djworx_review-livid-ohm64-08.jpg", title="Ohm64 (sister): lit arcs round the knobs")
S_("OHM_FADER", "photo/djworx_review-livid-ohm64-05.jpg", title="Ohm64 (sister): fader cap in profile")
S_("OHM_KEYS", "photo/djworx_review-livid-ohm64-17.jpg", title="Ohm64 (sister): big keys 1 and 2, close up")
S_("OHM_TAP", "photo/djworx_review-livid-ohm64-23.jpg", title="Ohm64 (sister): tap key with the maker's sign")
S_("OHM_CUT", "photo/djworx_review-livid-ohm64-01.jpg", title="Ohm64 (sister): lettering cut through the panel, close up")
S_("OHM_UNDER", "photo/audiofanzine_livid-instruments-ohm64-6406895.jpg", title="Used Ohm64 (sister): underside, plain wood")
S_("OHM_FEET", "photo/futurecdn_fc01ffcde0d2b2edcd9f97a0b05a8f5b.jpg", title="Ohm64 (sister) from behind, feet under the wood")
S_("SLIM", "photo/pcdn_livid-ohm-slim-colors-on-booth.jpg", title="OhmRGB Slim (sister), face plate nearly straight on", **Q_)
S_("MANUAL", "manual/363051-01U.pdf", page=4, title="Livid Ohm64 user guide (2009), p. 4: names and numbers of the controls")
S_("MANUAL_R", "manual/363051-01U.pdf", page=5, title="Livid Ohm64 user guide (2009), p. 5: rear panel")
S_(
    "SHOP",
    url="https://www.greentoe.com/product/Livid_LVOHMRGB01",
    title="Shop page of the OhmRGB with the maker's text and sizes",
    kind="page",
)
S_(
    "BONEDO",
    url="https://www.bonedo.de/?p=410356",
    title="bonedo review of the OhmRGB (German): sizes, connections, box contents",
    kind="page",
)
S_(
    "MRADAR",
    url="https://www.musicradar.com/reviews/tech/livid-instruments-ohmrgb-505697",
    title="MusicRadar review of the OhmRGB",
    kind="page",
)
S_(
    "DJTT",
    url="https://djtechtools.com/2012/05/22/review-livid-ohmrgb-slim/",
    title="DJ TechTools review of the OhmRGB Slim: sizes of the Slim",
    kind="page",
)
S_(
    "DJWORX",
    url="https://djworx.com/review-livid-ohm64/",
    title="djworx review of the Ohm64: 60 mm faders, 8 mm and 4 mm stems",
    kind="page",
)
S_(
    "NEWS",
    url="https://www.synthtopia.com/content/2011/07/13/livid-intros-ohmrgb-midi-controller/",
    title="News, July 2011: Livid introduces the OhmRGB",
    kind="page",
)

# ---- 2. FRAME --------------------------------------------------------------------------------------------------------------------
S = 0.4541
# cheek outline: four corners [y, h] and their radii, u (joint fit of six photos); its lower edge stands on the desk
CORNER = [(-24.08, 6.51), (502.36, 4.97), (530.15, -83.76), (-21.26, -125.34)]
RAD = [16.0, 23.5, 14.6, 23.8]
XI, XO = (
    447.3,
    474.8,
)  # inner and outer face of the cheeks (edges across both ends in BTOP, HERO, ANGLE, LOW; outer 473 to 476.5, wood begins at 448.8)
A = math.atan2(CORNER[2][1] - CORNER[3][1], CORNER[2][0] - CORNER[3][0])  # 4.31 degrees down toward the player
CA, SA = math.cos(A), math.sin(A)


def rounded(V, R, n=8):
    out = []
    for i, p in enumerate(V):
        a, b = V[i - 1], V[(i + 1) % len(V)]
        la, lb = math.dist(a, p), math.dist(b, p)
        u, v = ((a[0] - p[0]) / la, (a[1] - p[1]) / la), ((b[0] - p[0]) / lb, (b[1] - p[1]) / lb)
        th = math.acos(u[0] * v[0] + u[1] * v[1])
        t, m = R[i] / math.tan(th / 2), (u[0] + v[0], u[1] + v[1])
        k = R[i] / math.sin(th / 2) / math.hypot(*m)
        c = (p[0] + m[0] * k, p[1] + m[1] * k)
        a0 = math.atan2(p[1] + u[1] * t - c[1], p[0] + u[0] * t - c[0])
        a1 = math.atan2(p[1] + v[1] * t - c[1], p[0] + v[0] * t - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + R[i] * math.cos(a0 + d * j / n), c[1] + R[i] * math.sin(a0 + d * j / n)) for j in range(n + 1)]
    return out


ROUND = rounded(CORNER, RAD)
Y0 = -min(y * CA + h * SA for y, h in ROUND)
Z0 = -min(-y * SA + h * CA for y, h in ROUND)
X = lambda x: (x + XO) * S
PY = lambda y, h=0.0: (y * CA + h * SA + Y0) * S
PZ = lambda y, h=0.0: (-y * SA + h * CA + Z0) * S
W = 2 * XO * S
D = max(PY(y, h) for y, h in ROUND)
TALL = max(PZ(y, h) for y, h in ROUND)
LINE = lambda yp: PZ((yp / S - Y0) / CA)
H0, H1 = LINE(0.0), LINE(D)
UP = [0, round(SA, 6), round(CA, 6)]
LEAN = math.degrees(A)
r3 = lambda q: [[round(float(a), 3) for a in p] for p in q]
top = lambda x, y, tol=0.3, src="OVERLAY+TOP", how=None: (photo(X(x), src, how, tol), photo(PY(y), src, how, tol))
hw, hd = W / 2, D / 2
T = 1.6  # thickness of the aluminium sheet (est)

ALU, WOOD, BLACK, RUBBER, WHITE = "#c9cbca", "#8a6443", "#141415", "#1a1a1b", "#e6e8ea"
CAPC = "#e3e6e8"

# ---- 3. BODY ---------------------------------------------------------------------------------------------------------------------
P.slope(
    [(0, photo(H0, "LEFT+LOW+ANGLE", tol=1.0)), (D, photo(H1, "LEFT+LOW+ANGLE", tol=1.0))],
    "LEFT+LOW+ANGLE",
    note="face of the aluminium panel drawn on over the whole depth of the cheeks: [y, z], y in plan from the rearmost point, z above the desk; the panel itself runs from y %.1f to %.1f"
    % (PY(-16.5), PY(499.5)),
)
P.identity = dict(
    brand="Livid Instruments",
    model="OhmRGB",
    maker="Livid Instruments (Austin, Texas, USA)",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=tp(2011, "NEWS", "OhmRGB, July 2011; the Ohm64 it follows came in 2009"),
    status="discontinued",
    colours=["silver aluminium with mahogany ends"],
)
P.body(
    photo(W, "BTOP+LEFT+LOW+ANGLE", "over the wooden cheeks", 5.0),
    photo(D, "BTOP+LEFT+LOW+ANGLE", "in plan, over the cheeks", 3.0),
    photo(H0, "LEFT+LOW+ANGLE", "face of the panel drawn on to y = 0", 1.0),
    est(0, "no foot can be seen in any picture: the lower edge of the cheeks is taken as the desk level", 3.0),
    corner_r=est(4.5, "outer edge of the cheeks, seen from above", 1.0),
    published=dict(
        width_mm=tp(419.1, "SHOP", "16.5 in; bonedo measured 445"),
        depth_mm=tp(241.3, "SHOP", "9.5 in; bonedo measured 267"),
        height_mm=tp(57.2, "SHOP", "2.25 in; bonedo measured 50"),
        weight_kg=tp(2.72, "SHOP", "6 lb; bonedo: almost 3 kg"),
    ),
    measured=dict(
        lean_deg=photo(LEAN, "LEFT+LOW+ANGLE", "panel against the lower edge of the cheeks", 0.4),
        highest_point_of_the_cheeks_mm=photo(TALL, "LEFT+LOW+ANGLE", tol=1.5),
        width_of_the_aluminium_case_mm=photo(2 * XI * S, "BTOP+LOW+ANGLE", tol=4.0),
        depth_of_the_panel_along_its_face_mm=photo(516 * S, "HERO+LOW+TOP", "rear bend to front bend", 3.0),
        scale_mm_per_unit=photo(
            S,
            "REAR+SLIM+OHM_REAR+OVERLAY",
            "see the top of tools/packet.py; every length in this packet moves with it, 1.5 percent",
            0.007,
        ),
    ),
    feet=dict(count=0, dia_mm=None, centres_mm=None),
    engine=dict(
        body_color=ALU,
        face_color=ALU,
        top_color=ALU,
        legend_color=BLACK,
        top_roughness=0.45,
        top_metalness=0.8,
        cheeks=dict(thickness_mm=round((XO - XI) * S, 1), color=WOOD),
    ),
)
P.materials = [
    dict(
        part="case and panel",
        material="anodised aluminium sheet, bent",
        finish="silver, very fine matt brushed or blasted surface, no mirror image",
        color=ALU,
        src="BTOP+HERO+BONEDO",
    ),
    dict(
        part="end cheeks",
        material="mahogany (walnut on the Midnight Chrome edition)",
        finish="oiled or clear satin coat, open pores, grain along the length",
        color=WOOD,
        src="CHEEK+LEFT+MRADAR",
    ),
    dict(
        part="keys",
        material="translucent silicone rubber",
        finish="matt, milky white, glows evenly when lit",
        color=CAPC,
        src="XCAP+LEFT",
    ),
    dict(
        part="knobs and fader caps",
        material="black plastic",
        finish="fine satin grain, white painted pointer",
        color=BLACK,
        src="KNOBS+FADERS",
    ),
]
P.specs = dict(
    power="USB bus, class compliant, no driver",
    weight_kg=2.72,
    keys="81 keys with lights in 7 colours: 64 pads, 8 track keys, 2 transform keys, 6 F keys, 1 tap key",
    knobs=16,
    faders="8 vertical + 1 crossfader, 60 mm (stated for the Ohm64)",
    expansion="10-pin header for XPC boxes or up to 8 analog controls, switched on by the DIP switch",
    box="USB cable, sticker, information card",
)
P.io = [
    dict(panel="rear", what="6.35 mm jack for a foot pedal or an analog control", count=2),
    dict(panel="rear", what="10-pin expansion header (2 x 5 pins)", count=1),
    dict(panel="rear", what="8-way DIP switch", count=1),
    dict(panel="rear", what="5-pin DIN: MIDI in and MIDI out", count=2),
    dict(panel="rear", what="USB type B", count=1),
]
P.check("width over the cheeks against the shop's 16.5 in", W, 419.1, "SHOP", 3.5)
P.check("width over the cheeks against bonedo's 44.5 cm", W, 445, "BONEDO", 3.5)
P.check("width over the cheeks against the middle of both", W, 432.05, "SHOP+BONEDO", 0.5)
P.check("depth against the middle of both published sizes", D, 254.15, "SHOP+BONEDO", 5.0)
P.check("width of the Slim in this scale", 895 * S, 406.4, "DJTT", 0.5)
P.check("DIP switch, 7 steps", 7 * 5.049 / 0.9145 * S, 17.78, "REAR", 1.6)
P.check("expansion header, 4 steps", 4 * 5.075 / 0.9145 * S, 10.16, "REAR", 1.0)
P.check("fader slot against 60 mm travel + 8 mm stem + 2 mm play", 153.6 * S, 70.0, "DJWORX", 1.0)

# ---- 4. PIECES: case ---------------------------------------------------------------------------------------------------------------
CW = 2 * XI * S
FV, FB = (499.5, 0.0), (523.8, -75.5)  # front bend and lower edge of the front wall
RV, RB = (-16.5, 0.0), (-16.5, -113.0)  # rear bend and lower edge of the rear wall
BR = 6.0  # outer radius of both bends, u
t = T / S


def off(V, d):
    """an open line of points moved to its right side by d"""
    N = []
    for a, b in zip(V, V[1:]):
        L = math.dist(a, b)
        N.append(((b[1] - a[1]) / L, -(b[0] - a[0]) / L))
    out = [(V[0][0] + N[0][0] * d, V[0][1] + N[0][1] * d)]
    for i in range(1, len(V) - 1):
        n1, n2 = N[i - 1], N[i]
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((V[i][0] + (n1[0] + n2[0]) * k, V[i][1] + (n1[1] + n2[1]) * k))
    out.append((V[-1][0] + N[-1][0] * d, V[-1][1] + N[-1][1] * d))
    return out


SKIN = [RB, RV, FV, FB]
INNER = off(SKIN, t)
outer = rounded(SKIN + [(FB[0] - 5, FB[1] - 0.01), (RB[0] + 5, RB[1] - 0.01)], [0.01, BR, BR, 0.01, 0.01, 0.01])
outer = [q for q in rounded([RB, RV, FV, FB], [0.01, BR, BR, 0.01])]
inner = rounded(INNER, [0.01, BR - t, BR - t, 0.01])
ZL = min(PZ(*RB), PZ(*FB))
desk = lambda V, z: r3([[PY(*q) - hd, PZ(*q) - z] for q in V])
low = [(INNER[0][0], INNER[0][1] - 20), (INNER[-1][0], INNER[-1][1] - 20)]
FLAT = (RV[0] + BR, FV[0] - BR * math.tan(math.radians(72) / 2))  # flat part between the bends
well = [
    (FLAT[0], 8),
    (FLAT[1], 8),
    (FLAT[1], -t - 1.5),
    (FLAT[0], -t - 1.5),
]  # a little deeper than the sheet, so that no skin stays under the panel
shell = [
    dict(side=desk(outer, ZL), w=round(CW, 3)),
    dict(side=desk(inner + [low[1], low[0]], ZL), w=round(CW + 4, 3), cut=True),
    dict(side=desk(well, ZL), w=round(CW + 4, 3), cut=True),
]
# openings of the rear wall, square to it: x from the middle, h down the wall, both u; sizes in mm
OUT = [0, round(-CA, 6), round(SA, 6)]
REARX = XI / 445.5  # the four wall corners in REAR were first laid at 445.5
for x_, h_, cut_ in (
    (351.8, -71.1, dict(cyl=[9.7, 8.0])),
    (297.1, -71.1, dict(cyl=[9.7, 8.0])),
    (239.8, -77.8, dict(box=[45.4 * S, 18.9 * S, 8.0], r=0.3)),
    (174.2, -74.7, dict(box=[47.8 * S, 16.8 * S, 8.0], r=0.9)),
    (-228.5, -41.7, dict(cyl=[36.6 * S, 8.0])),
    (-272.1, -41.7, dict(cyl=[36.6 * S, 8.0])),
    (-311.0, -52.0, dict(box=[27.8 * S, 23.2 * S, 8.0], r=0.8)),
):
    q_ = [X(x_ * REARX) - hw, PY(RV[0], h_) - hd, PZ(RV[0], h_) - ZL]
    shell.append(
        dict(
            {k: [round(v, 3) for v in w] if isinstance(w, list) else w for k, w in cut_.items()},
            at=[round(v - 4.0 * o, 3) for v, o in zip(q_, OUT)],
            axis=OUT,
            cut=True,
        )
    )
P.part(
    "shell",
    "Aluminium case: front wall, rear wall and the two bends",
    "chassis",
    dict(
        w=photo(CW, "BTOP+LOW+ANGLE", "between the cheeks", 4.0),
        d=photo(PY(*FB) - PY(*RB), "LOW+HERO+REAR", "in plan, lower rear edge to lower front edge", 3.0),
        h=photo(PZ(-10.5) - ZL, "LOW+HERO+REAR", "lower edges to the top of the rear bend", 1.5),
    ),
    dims=dict(
        front_wall_height=photo(math.dist(FV, FB) * S, "HERO+LOW", "along the wall", 1.5),
        front_wall_leans_out_deg=photo(
            17.8 - LEAN, "HERO+LOW", "from upright: its lower edge stands further out than the bend", 2.0
        ),
        rear_wall_height=photo(113 * S, "REAR", "along the wall", 1.5),
        rear_wall_leans_deg=photo(LEAN, "REAR+LEFT", "square to the panel, so its upper edge leans toward the player", 1.5),
        bend_r=photo(BR * S, "HERO+REAR", "outer radius of both bends, from the width of the light band", 0.8),
        sheet=est(T, "edges of the slots and arcs in the close-ups", 0.4),
        above_the_desk_rear=photo(PZ(*RB), "REAR+LOW", "gap under the rear wall; the cheeks reach lower", 1.5),
        above_the_desk_front=photo(PZ(*FB), "LOW+HERO", "gap under the front wall", 1.5),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=shell,
        c="photo",
        src="LOW+HERO+REAR",
        tol=1.5,
        base=f"{ZL:.2f} above the desk (lower edge of the walls)",
    ),
    material="anodised aluminium sheet",
    colour=ALU,
    finish="silver, fine matt, the same on all walls",
    detail=[
        "Front wall, panel and rear wall are one bent sheet; the panel is described as a piece of its own only because it carries all openings. No seam may show between them.",
        "The front wall leans outward going down, the rear wall is square to the leaning panel. The front wall carries nothing: no socket, no print.",
        "No screw and no letter on the panel; the only outer screws of the sheet are two at the upper corners of the rear wall.",
        "Behind each rear socket stands its own round or square hole; the edges are sharp and unpainted.",
    ],
    refs=[
        ("LOW", "front wall and its lean"),
        ("HERO", "front wall and bend"),
        ("REAR", "rear wall"),
        ("REAR_M", "rear wall, maker"),
        ("LEFT", "case against the cheek"),
    ],
    build=[
        "Draw the line rear wall, panel, front wall (SKIN in tools/packet.py), round both bends, give it 1.6 thickness and pull it over 406.2.",
        "Cut the rear openings (sizes with each socket).",
        "Set the cheeks on both open ends.",
    ],
    unknown=[
        "thickness of the sheet",
        "how the bottom is closed",
        "how the cheeks are fixed (no screw is seen on their outer faces)",
    ],
)

RING = [(x, y) for y in (51.20, 107.09, 162.97) for x in (-388.06, -332.12, -276.18, -220.24)]
RINGR = [(x, 162.97) for x in (220.24, 276.18, 332.11, 388.06)]
PX_, PY_, GY = 45.72, 45.42, 207.57
PAD = [((i - 3.5) * PX_, GY + (j - 3.5) * PY_) for j in range(8) for i in range(8)]
TRACK = [
    (-388.0, 442.68),
    (-332.1, 442.68),
    (-276.1, 442.68),
    (-220.16, 442.68),
    (220.16, 442.34),
    (275.8, 442.34),
    (331.6, 442.34),
    (388.0, 442.34),
]
TRANS = [(-140.28, 419.49), (139.6, 419.34)]
FK = [(219.99, 42.49), (275.31, 42.49), (332.13, 42.49), (219.12, 81.86), (275.08, 81.87), (331.6, 81.87)]
TAP = (385.8, 53.48)
FX = [-388.25, -332.25, -276.5, -220.5, 220.5, 276.5, 332.25, 388.25]
SY0, SY1, SW = 230.05, 383.6, 8.38
XY, XH = 417.7, 77.57
Rout, Rin, AEND, KHOLE = 25.1, 17.4, 140.5, 20.7
YM = sum(FLAT) / 2


def rr(cx, cy, w, d, r, n=5):
    out = []
    for sx, sy, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + sx * (w / 2 - r) + r * math.cos(a), cy + sy * (d / 2 - r) + r * math.sin(a)))
    return out


def sector(cx, cy, ro, ri, end, n=36):
    """an arc window: from -end to +end degrees (clockwise from the rear), with round ends"""
    rm, rw = (ro + ri) / 2, (ro - ri) / 2
    pt = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    out = [pt(ro, -end + 2 * end * i / n) for i in range(n + 1)]
    c = pt(rm, end)
    out += [
        (c[0] + rw * math.sin(math.radians(end + q)), c[1] - rw * math.cos(math.radians(end + q))) for q in range(30, 180, 30)
    ]
    out += [pt(ri, end - 2 * end * i / n) for i in range(n + 1)]
    c = pt(rm, -end)
    out += [
        (c[0] + rw * math.sin(math.radians(-end + 180 + q)), c[1] - rw * math.cos(math.radians(-end + 180 + q)))
        for q in range(30, 180, 30)
    ]
    return out


mm = lambda V: r3([[x * S, (y - YM) * S] for x, y in V])
OPEN = dict(pad=35.9, big=40.5, f=(40.5, 22.9), tap=44.8)
holes = [mm(rr(x, y, 35.9, 35.9, 11.0)) for x, y in PAD]
holes += [mm(rr(x, y, 40.5, 40.5, 9.0)) for x, y in TRACK + TRANS]
holes += [mm(rr(x, y, 40.5, 22.9, 8.0)) for x, y in FK] + [mm(rr(*TAP, 44.8, 44.8, 9.0))]
holes += [mm(rr(x, (SY0 + SY1) / 2, SW, SY1 - SY0, SW / 2 - 0.01)) for x in FX] + [mm(rr(0, XY, 2 * XH, SW, SW / 2 - 0.01))]
holes += [mm(sector(x, y, Rout, Rin, AEND)) for x, y in RING + RINGR]
FL = (FLAT[1] - FLAT[0]) * S
P.part(
    "panel",
    "Panel: the flat upper face of the aluminium case with all openings",
    "panel",
    dict(
        w=photo(CW, "BTOP+LOW+ANGLE", tol=4.0),
        d=photo(FL, "HERO+TOP", "along the face, between the bends", 3.0),
        h=est(T, "edges of the slots and arcs in the close-ups", 0.4),
    ),
    dims=dict(
        knob_pitch=photo(55.94 * S, "OVERLAY+TOP", "both ways: one inch", 0.1),
        pad_pitch_x=photo(PX_ * S, "OVERLAY+BTOP", tol=0.2),
        pad_pitch_y=photo(PY_ * S, "OVERLAY+BTOP", tol=0.2),
        arc_window_outer_r=photo(Rout * S, "OHM_TOP+TOP", tol=0.3),
        arc_window_inner_r=photo(Rin * S, "OHM_TOP", tol=0.3),
        arc_window_ends_deg=photo(AEND, "OHM_TOP", "middle of the round ends, to both sides of the rear", 2.0),
        fader_slot_w=photo(SW * S, "BTOP+LOW", tol=0.3),
        fader_slot_length=photo((SY1 - SY0) * S, "BTOP+OVERLAY", tol=0.6),
        crossfader_slot_length=photo(2 * XH * S, "BTOP+HERO", tol=0.8),
        lettering_window=photo(
            46.5, "OHM_TOP", "width of the cut-out product lettering, 13.2 high: blank zone, see the prints", 0.8
        ),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=mm(rr(0, YM, 2 * XI, FLAT[1] - FLAT[0], 0.3, 1)), holes=holes, h=T)],
        c="photo",
        src="OVERLAY+TOP+BTOP+OHM_TOP",
        tol=0.4,
        base="underside of the sheet",
    ),
    material="anodised aluminium sheet",
    colour=ALU,
    finish="silver, fine matt; no print at all",
    detail=[
        "All openings have sharp clean edges; bonedo even calls the fader slots sharp.",
        "Round each knob an arc-shaped window, open toward the player, with round ends; a milky light guide lies under it, one sheet thickness deep.",
        "The product lettering is cut through the sheet in stencil letters and lit from below (blank zone here).",
        "There is most likely a round hole for each knob shaft: the drawing shows one of 9.4 mm; it is hidden under the knob.",
        "Fader slots show the bright metal rail of the fader below.",
    ],
    refs=[
        ("OVERLAY", "place of every opening"),
        ("TOP", "real panel, maker"),
        ("BTOP", "real panel, unlit"),
        ("OHM_TOP", "same openings on the Ohm64, 4032 px"),
        ("FADERS", "edges of the slots and arcs"),
    ],
    build=[
        "Part of the bent sheet: outline and openings from HOLES in tools/packet.py.",
        "Bevel the edges of the openings by 0.1 at most.",
    ],
    unknown=["thickness of the sheet", "holes under the knobs"],
)

CZ = 0.0
CT = (XO - XI) * S
cheek_pts = r3([[PY(*q) - hd, PZ(*q)] for q in ROUND])
RO_, RI_ = 4.5, 2.3
mid_ = [sum(q[i] for q in cheek_pts) / len(cheek_pts) for i in (0, 1)]
inner_pts = [
    [round(m + (v - m) * 0.9997, 4) for v, m in zip(q, mid_)] for q in cheek_pts
]  # 0.03 smaller: no two faces in one plane
P.part(
    "cheek",
    "Wooden end cheek (left one; the right one is its mirror image)",
    "chassis",
    dict(w=photo(CT, "BTOP+REAR+LOW", tol=0.8), d=photo(D, "LEFT+LOW", "in plan", 3.0), h=photo(TALL, "LEFT+LOW", tol=1.5)),
    dims=dict(
        above_the_panel_rear=photo(6.4 * S, "LEFT+LOW", "how far the cheek stands over the aluminium", 0.7),
        above_the_panel_front=photo(5.0 * S, "LEFT+LOW", tol=0.7),
        behind_the_rear_wall=photo(3.0, "REAR+LEFT", tol=1.0),
        before_the_front_wall=photo(2.8, "LOW+LEFT", tol=1.0),
        corner_r_rear_top=photo(RAD[0] * S, "LEFT+LOW", tol=1.0),
        corner_r_front_top=photo(RAD[1] * S, "LEFT+LOW", tol=1.0),
        corner_r_front_bottom=photo(RAD[2] * S, "LEFT+LOW", tol=1.0),
        corner_r_rear_bottom=photo(RAD[3] * S, "LEFT+LOW", tol=1.0),
        outer_edge_r=photo(RO_, "LEFT+LOW+CHEEK", "round outer edge all the way round", 0.8),
        inner_edge_r=photo(RI_, "BTOP+LEFT", "smaller round on the inner edge", 0.8),
        height_front=photo(PZ(502.36, 4.97), "LEFT+LOW", "at the front upper corner", 1.5),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=cheek_pts,
                d=round(2 * RO_ + RI_ + 1.0, 3),
                turn=90,
                at=[round((2 * RO_ + RI_ + 1.0 - CT) / 2, 3), 0, 0],
                round=RO_,
            ),
            dict(pts=inner_pts, d=round(CT - RO_, 3), turn=90, at=[round(RO_ / 2, 3), 0, 0], round=RI_),
        ],
        c="photo",
        src="LEFT+LOW+ANGLE+BTOP",
        tol=1.0,
        base="lower edge (desk)",
    ),
    material="solid mahogany",
    colour=WOOD,
    finish="satin clear coat, open pores as short dark strokes, grain along the length; each piece has its own colour, from honey to dark red-brown",
    detail=[
        "A rounded four-sided board: longest side below; the front edge leans like the front wall.",
        "The maker's name is burnt into the outer face, about 0.5 deep, black, letters about 16 high, reading along the cheek: blank zone here (P.brand on the left and right side).",
        "No screw or plug on the outer face.",
    ],
    refs=[
        ("LEFT", "outline, grain"),
        ("LOW", "outline from the front"),
        ("CHEEK", "wood and round edge close up"),
        ("FKEYS", "right cheek from above"),
        ("CHROME", "walnut version"),
    ],
    build=[
        "Pull the outline over 12.5, round the outer edge with 4.5 and the inner one with 2.3.",
        "Wood grain along y; darken the pores.",
    ],
    unknown=["how it is fixed", "its inner face"],
)
yb0, yb1 = RB[0] + t + 1.0, FB[0] - t * 1.05 - 1.5
P.part(
    "base_plate",
    "Bottom plate",
    "chassis",
    dict(
        w=est(CW - 1.0, "fills the case between the cheeks", 3.0),
        d=est(PY(*FB) - PY(*RB) - 5.0, "fills the case between the walls", 3.0),
        h=est(1.5, "usual sheet", 0.5),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [-(PY(*FB) - PY(*RB) - 5.0) / 2, 0],
                    [(PY(*FB) - PY(*RB) - 5.0) / 2, 0],
                    [(PY(*FB) - PY(*RB) - 5.0) / 2, 1.5],
                    [-(PY(*FB) - PY(*RB) - 5.0) / 2, 1.5],
                ],
                w=round(CW - 1.0, 2),
            )
        ],
        c="est",
        src="OHM_UNDER",
        tol=3.0,
        base="lower face",
    ),
    material="aluminium or steel sheet (est)",
    colour="#8f9192",
    finish="unknown",
    refs=[("OHM_UNDER", "the sister's underside is wood: no help for this one"), ("REAR", "nothing hangs below the rear wall")],
    build=["A flat sheet between the walls, only so that the case is closed."],
    unknown=["everything: no picture of the underside was found (screws, vents, feet, label)"],
)

# ---- 5. PIECES: controls -----------------------------------------------------------------------------------------------------------
KR0, KR1, KZ0, KZ1 = 14.95 * S, 11.49 * S, 1.19 * S, 37.42 * S
KN = [
    [KR0 - 0.15, KZ0],
    [KR0, KZ0 + 0.15],
    [KR0, KZ0 + 2.95],
    [KR0 - 0.12, KZ0 + 3.05],
    [KR0 - 0.42, KZ0 + 3.1],
    [KR1 + 0.1, KZ1 - 1.0],
    [KR1 - 0.15, KZ1 - 0.45],
    [KR1 - 0.55, KZ1 - 0.12],
    [KR1 - 1.0, KZ1],
    [0.01, KZ1],
]
fl = []
rb_, rt_ = KR0 - 0.42, KR1 + 0.1
tilt = math.atan2(rb_ - rt_, KZ1 - 1.0 - KZ0 - 3.1)
for k in range(1, 6):
    a = math.radians(60 * k)
    fl.append(
        dict(
            box=[1.1, 0.7, 14.5],
            at=[round((rb_ + 0.05) * math.sin(a), 3), round(-(rb_ + 0.05) * math.cos(a), 3), round(KZ0 + 3.15, 3)],
            turn=60 * k,
            axis=[round(-math.sin(tilt) * math.sin(a), 5), round(math.sin(tilt) * math.cos(a), 5), round(math.cos(tilt), 5)],
            cut=True,
        )
    )
ptr = [
    dict(
        path=r3(
            [
                [0, -0.6, KZ1 + 0.0],
                [0, -(KR1 - 0.75), KZ1 - 0.02],
                [0, -(KR1 - 0.1), KZ1 - 0.65],
                [0, -(rb_ - 0.1), KZ0 + 3.2],
                [0, -(KR0 - 0.25), KZ0 + 0.7],
            ]
        ),
        dia=1.2,
        colour="#f1f1ee",
    ),
]
P.part(
    "knob",
    "Rotary knob (16)",
    "knob",
    dict(
        dia=photo(2 * KR0, "LEFT+LOW+ANGLE", "lower ring", 0.4),
        h=photo(KZ1, "LEFT+LOW+ANGLE", "panel to the flat top", 0.5),
        top_dia=photo(2 * KR1, "LEFT+LOW+ANGLE", "at the upper edge", 0.4),
    ),
    dims=dict(
        gap_under_it=photo(KZ0, "LEFT+LOW", tol=0.4),
        ring_h=photo(3.0, "KNOBS", "smooth lower ring", 0.4),
        edge_r=photo(1.0, "KNOBS", "round upper edge", 0.3),
        flute_w=photo(1.1, "KNOBS", tol=0.3),
        pointer_w=photo(1.2, "KNOBS", tol=0.25),
        shaft_dia=est(6.0, "usual pot shaft; a clear or bright bush shows under the knob", 0.5),
    ),
    look=dict(type="knob", style="pointer", cap_color=BLACK, body_color=BLACK),
    profile=dict(
        kind="solids",
        solids=[dict(rz=r3(KN)), dict(cyl=[6.0, 1.2], at=[0, 0, -0.4], colour="#a9a9a0")] + fl + ptr,
        c="photo",
        src="LEFT+LOW+KNOBS",
        tol=0.4,
        base="face of the panel",
        note="pointer drawn toward the rear (12 o'clock)",
    ),
    material="plastic",
    colour=BLACK,
    finish="satin with a fine grain; thick white paint on the pointer, a little uneven at its edges",
    detail=[
        "A cone of 13.6 to 10.4 on a smooth ring 3 high.",
        "Six grooves, 60 degrees apart, run from the ring to the upper edge; the white pointer fills one of them and runs over the edge to the middle of the flat top.",
        "The pointer stands a little proud (0.3).",
        "The unit has no detent marks or numbers.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=est(270, "the caps in the photos stand within the opening of the arc; usual pot", 30)
    ),
    mount="push fit on the pot shaft",
    refs=[
        ("KNOBS", "shape, grooves, pointer"),
        ("LEFT", "side outline"),
        ("LOW", "side outline"),
        ("OHM_TOP", "same knob from above, 4032 px"),
        ("OHM_ARCS", "same knob with the lit arc"),
    ],
    build=["Revolve the profile, cut five grooves, lay the pointer over the edge in the sixth."],
    unknown=["shaft bore and shape"],
)
P.part(
    "arc_guide",
    "Light guide under the arc window of a knob (16)",
    "light",
    dict(
        dia=photo(2 * Rout * S + 1.6, "OHM_TOP+KNOBS", "a little wider than the window; hidden edge", 0.8),
        h=est(1.5, "only its upper face can be seen", 0.7),
    ),
    dims=dict(
        seen_outer_r=photo(Rout * S, "OHM_TOP", tol=0.3),
        seen_inner_r=photo(Rin * S, "OHM_TOP", tol=0.3),
        below_the_panel=photo(1.6, "KNOBS", "its upper face lies one sheet thickness deep", 0.5),
    ),
    look=dict(type="light", light="#f4f3ff"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=r3([[a * S, b * S] for a, b in sector(0, 0, Rout + 1.6, Rin - 1.4, AEND + 3)]), h=1.5)],
        c="photo",
        src="OHM_TOP+KNOBS",
        tol=0.6,
        base="its lower face",
    ),
    material="milky silicone or acrylic",
    colour="#cdd6e4",
    finish="matt, milky; pale blue-grey when off",
    light=dict(colour="#f4f3ff", where="the whole arc, even, cold white"),
    refs=[
        ("KNOBS", "unlit, seen at an angle"),
        ("FADERS", "lit"),
        ("OHM_TOP", "unlit, from above"),
        ("OHM_ARCS", "lit, from above"),
    ],
    build=["One arc under each window, 0.05 below the sheet.", "Glow cold white when the unit is on."],
    unknown=["one piece for each knob or one mat for all"],
)


def keycap(w, d, h, r, edge, dome):
    return [
        [0.0, -1.6],
        [0.0, h - dome - edge],
        [round(edge * 0.13, 3), round(h - dome - edge * 0.5, 3)],
        [round(edge * 0.5, 3), round(h - dome - edge * 0.13, 3)],
        [edge, round(h - dome, 3)],
        [round(edge + min(w, d) * 0.2, 3), round(h - dome * 0.25, 3)],
        [round(min(w, d) * 0.42, 3), h],
    ]


def key(id, name, w, d, h, r, op, opr, kind, look, refs, detail, **kw):
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, "BTOP+OHM_TOP", tol=0.4),
            d=photo(d, "BTOP+OHM_TOP", tol=0.4),
            h=photo(h, "LOW+LEFT+ANGLE", "panel to the middle of its top", 0.5),
            corner_r=photo(r, "BTOP+HERO", tol=0.6),
        ),
        dims=dict(
            opening_w=photo(
                op[0] * S, "BTOP+HERO+OHM_TOP", "edge of the paint; the hole in the maker's paper overlay is smaller", 0.4
            ),
            opening_d=photo(op[1] * S, "BTOP+HERO+OHM_TOP", tol=0.4),
            opening_r=photo(opr * S, "BTOP+HERO", tol=0.6),
            edge_r=photo(0.7, "XCAP+LEFT", "soft upper edge", 0.3),
        ),
        look=look,
        profile=dict(
            kind="inset",
            inset=keycap(w, d, h, r, 0.7, 0.3),
            w=w,
            d=d,
            r=r,
            c="photo",
            src="LOW+LEFT+XCAP",
            tol=0.5,
            base="face of the panel; it runs on below the sheet",
        ),
        material="translucent silicone rubber",
        colour=CAPC,
        finish="matt, milky white; looks grey in dim light",
        light=dict(
            colour="#39d0ff",
            where="the whole cap from below, brightest in the middle; seven colours: red, green, blue, yellow, cyan, magenta, white",
        ),
        detail=[
            "Upright sides, soft upper edge, very slightly domed top.",
            "A gap of about 0.45 all round; the light also shines out of the gap.",
        ]
        + detail,
        motion=dict(
            kind="press", axis="z", travel_mm=est(1.2, "silicone keys over contacts; bonedo finds the pads rather high", 0.6)
        ),
        refs=refs,
        build=["Rounded box with the given steps.", "Milky, scattering material; glow from below."],
        unknown=["shape below the panel", "travel"],
        **kw,
    )


PADC = dict(type="performance_pad", style="pad_rgb", photo_color="#8fe3a4", cap_color=CAPC, light="#39d06a")
key(
    "pad",
    "Pad of the 8 x 8 grid (64)",
    round(32.4 * S, 2),
    round(32.4 * S, 2),
    2.7,
    4.6,
    (35.9, 35.9),
    11.0,
    "pad",
    PADC,
    [
        ("XCAP", "close up"),
        ("BTOP", "from above, unlit"),
        ("BTOP2", "lit"),
        ("LEFT", "height"),
        ("OHM_TOP", "same pad with a printed number on the Ohm64"),
    ],
    ["No number on it (the pads of the Ohm64 carry 1 to 64)."],
)
BTN = lambda c: dict(type="button", style="rect lit_full", light=c, cap_color=CAPC)
key(
    "key_big",
    "Large square key (8 track keys and 2 transform keys)",
    round(37.1 * S, 2),
    round(37.1 * S, 2),
    2.9,
    3.7,
    (40.5, 40.5),
    9.0,
    "button",
    BTN("#8fd8ff"),
    [
        ("BTOP", "from above, unlit"),
        ("LOW", "height, lit"),
        ("HERO", "maker"),
        ("OHM_KEYS", "same key with a number on the Ohm64"),
    ],
    ["No number on it (1 to 8 on the Ohm64)."],
)
key(
    "key_f",
    "Function key, oblong (6)",
    round(37.1 * S, 2),
    round(19.5 * S, 2),
    2.7,
    3.2,
    (40.5, 22.9),
    8.0,
    "button",
    BTN("#ff9ad5"),
    [("FKEYS", "close up"), ("BTOP", "from above"), ("HERO", "maker"), ("OHM_TOP", "same key with F1 to F6 on the Ohm64")],
    ["No letters on it (F1 to F6 on the Ohm64)."],
)
key(
    "key_tap",
    "Tap key with the maker's sign (1)",
    round(41.4 * S, 2),
    round(41.4 * S, 2),
    2.9,
    3.7,
    (44.8, 44.8),
    9.0,
    "button",
    BTN("#4be8c0"),
    [("FKEYS", "lit"), ("HERO", "maker"), ("OHM_TAP", "same key on the Ohm64, close up"), ("OHM_TOP", "from above")],
    ["The maker's sign is printed on it in black, about 10 x 15.5: blank zone here."],
)

# fader cap, seen from its end: [y from its middle, h], u
FC = [
    (-22.4, 4.6),
    (22.8, 4.9),
    (28.2, 9.8),
    (26.5, 15.5),
    (23.2, 22.3),
    (21.4, 24.6),
    (19.4, 25.3),
    (16.6, 25.0),
    (11.5, 21.2),
    (6.2, 18.5),
    (0.7, 18.1),
    (-5.0, 19.4),
    (-10.2, 22.8),
    (-13.6, 25.2),
    (-16.4, 26.0),
    (-19.0, 25.8),
    (-21.0, 24.0),
    (-25.6, 15.7),
    (-28.4, 9.7),
]
FC = [(y * S, h * S) for y, h in FC]
FW = 25.5 * S
line = [(y * 1.0, h + 0.05) for y, h in FC]
P.part(
    "fader_cap",
    "Fader cap (8)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(FW, "BTOP+LEFT", "in its middle; 11.4 above, 12.0 below", 0.5),
            d=photo(56.6 * S, "LEFT+BTOP", "along the slot", 0.6),
            h=photo(26.0 * S, "LEFT+LOW", "panel to the rear hump", 0.6),
            color=BLACK,
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(
        gap_under_it=photo(4.7 * S, "LEFT+LOW", tol=0.4),
        valley_h=photo(18.1 * S, "LEFT", "panel to the lowest point of the hollow", 0.5),
        front_hump_h=photo(25.3 * S, "LEFT", tol=0.5),
        base_length=photo(45.2 * S, "LEFT", "its lower face", 0.6),
        line_w=photo(0.8, "BTOP+LEFT", tol=0.2),
        stem_w=tp(8.0, "DJWORX", "stated for the Ohm64"),
        stem_t=est(1.2, "usual metal lever", 0.4),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        solids=[
            dict(side=r3(FC), w=round(FW, 2), round=0.35),
            dict(side=r3(line), w=round(FW + 0.12, 2), within=dict(box=[20, 0.8, 30], at=[0, 0, 0]), colour="#f2f2f0"),
            dict(box=[1.2, 8.0, 4.7 * S + 3.0], at=[0, 0, -2.0], colour="#8d8f90", metal=True),
        ],
        c="photo",
        src="LEFT+LOW+BTOP",
        tol=0.5,
        base="face of the panel",
    ),
    material="plastic",
    colour=BLACK,
    finish="satin with a fine grain; five shallow steps across the hollow",
    detail=[
        "Two humps with a hollow between them for the finger; both ends lean in below.",
        "One white line across the middle, down both sides to the lower edge.",
        "Fine cross steps in the hollow, about 1.8 apart.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=tp(60, "DJWORX", "stated for the Ohm64, same slots")),
    refs=[
        ("LEFT", "outline from the end"),
        ("LOW", "outline from the end"),
        ("FADERS", "close up"),
        ("BTOP", "from above"),
        ("OHM_FADER", "same cap in profile on the Ohm64"),
    ],
    build=["Pull the outline over 11.6, round the edges by 0.35, add the white line."],
    unknown=["exact stem"],
)
P.part(
    "crossfader_cap",
    "Wooden crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(24.8 * S, "BTOP+REAR", "along the slot, at its foot", 0.7),
            d=photo(48.6 * S, "LEFT+BTOP", "across the slot, at its foot", 0.8),
            h=photo(46.0 * S, "LEFT+REAR", "panel to its top", 1.0),
            color="#a07a55",
            line=False,
        )
    ),
    dims=dict(
        top_w=photo(16.0 * S, "BTOP+REAR", tol=0.7),
        top_d=photo(39.5 * S, "LEFT+BTOP", tol=0.8),
        gap_under_it=photo(4.8 * S, "LEFT", tol=0.6),
        edge_r=photo(1.2, "XCAP", tol=0.4),
        stem_w=tp(4.0, "DJWORX", "stated for the Ohm64"),
        stem_t=est(1.2, "usual metal lever", 0.4),
    ),
    look=dict(type="crossfader"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=r3([[-12.4 * S, 4.8 * S], [12.4 * S, 4.8 * S], [8.0 * S, 46 * S], [-8.0 * S, 46 * S]]),
                d=40,
                within=dict(
                    side=r3([[-24.3 * S, 4.8 * S], [24.3 * S, 4.8 * S], [19.75 * S, 46 * S], [-19.75 * S, 46 * S]]), w=40
                ),
                round=1.2,
            ),
            dict(box=[4.0, 1.2, 4.8 * S + 3.0], at=[0, 0, -2.0], colour="#2a2a2b"),
        ],
        c="photo",
        src="LEFT+REAR+BTOP",
        tol=0.7,
        base="face of the panel",
    ),
    material="mahogany, like the cheeks",
    colour="#a07a55",
    finish="clear satin coat, grain across the cap (toward the player)",
    detail=[
        "A wedge that gets thinner upward in both directions, all edges round.",
        "Made by hand: size and colour differ a little from unit to unit; dark walnut on the Midnight Chrome edition.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(60, "slot 70.4 long, stem 4", 6)),
    refs=[
        ("XCAP", "close up"),
        ("LEFT", "outline from the end"),
        ("REAR", "outline from behind"),
        ("BTOP", "from above"),
        ("HERO", "from the front right"),
    ],
    build=["Body shared by the two trapezoids, edges rounded by 1.2, stem below."],
    unknown=["exact stem"],
)

# ---- 6. PIECES: rear -------------------------------------------------------------------------------------------------------------
HEX = lambda d: r3([[d / 2 * math.cos(math.radians(60 * i + 20)), d / 2 * math.sin(math.radians(60 * i + 20))] for i in range(6)])
P.part(
    "jack_635",
    "6.35 mm jack with a plastic nut (2)",
    "socket",
    dict(
        dia=photo(38.3 * S, "REAR", "over the corners of the nut and its round collar", 0.8),
        protrude=est(4.5, "seen a little from above and in the picture with the XPC box", 1.5),
    ),
    dims=dict(
        bush_dia=photo(10.9, "REAR", "threaded bush", 0.6),
        hole_dia=est(9.7, "usual hole for a jack of this kind; hidden under the nut", 0.5),
        bore_dia=photo(6.7, "REAR", "dark opening; plug 6.35", 0.5),
        collar_dia=photo(17.0, "REAR", "round collar of the nut", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35 hex black"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[17.0, 1.2], bevel=0.3),
            dict(xy=HEX(17.4), h=2.8, at=[0, 0, 1.2]),
            dict(cyl=[10.9, 4.5], bevel=0.5),
            dict(cyl=[6.6, 10.0], at=[0, 0, -4.0], cut=True),
        ],
        c="photo",
        src="REAR+REAR_M",
        tol=0.8,
        base="outer face of the rear wall",
    ),
    material="black plastic",
    colour="#171819",
    finish="half gloss",
    detail=["Hexagon nut with a round collar; the two nuts are turned by different angles."],
    refs=[("REAR", "straight on"), ("REAR_M", "maker"), ("REAR_X", "at an angle")],
    build=["Collar, hexagon, bush, bore."],
    unknown=["how far it stands out"],
)
P.part(
    "header_10",
    "Expansion header, 2 x 5 pins in a plastic frame",
    "socket",
    dict(
        w=photo(45.4 * S, "REAR", "opening", 0.6),
        hgt=photo(18.9 * S, "REAR", "opening", 0.6),
        recess=est(0.3, "the frame looks level with the wall", 0.6),
    ),
    dims=dict(
        pin_pitch=photo(2.54, "REAR", "read as 2.52 in this scale", 0.05),
        pin=est(0.64, "usual square pin", 0.05),
        depth=est(6.5, "usual shrouded header", 1.0),
    ),
    look=dict(type="socket", style="header black"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.4, 8.5, 9.0], at=[0, 0, -9.3]), dict(box=[18.0, 6.3, 7.0], at=[0, 0, -7.0], cut=True)]
        + [
            dict(
                box=[0.64, 0.64, 6.0],
                at=[round(2.54 * (i - 2), 2), round(2.54 * (j - 0.5), 2), -8.5],
                colour="#c9a24a",
                metal=True,
            )
            for i in range(5)
            for j in range(2)
        ],
        c="photo",
        src="REAR",
        tol=0.6,
        base="outer face of the rear wall",
    ),
    material="black plastic, gold-coloured pins",
    colour="#121213",
    finish="matt",
    detail=["Ten pins in two rows; takes the flat ten-way cable of the XPC boxes."],
    refs=[("REAR", "straight on"), ("REAR_X", "with the cable in"), ("REAR_M", "maker")],
    build=["Frame, hollow, ten pins."],
    unknown=["place of the key notch"],
)
P.part(
    "dip_switch",
    "8-way DIP switch behind a window",
    "switch",
    dict(
        w=photo(47.8 * S, "REAR", "window", 0.6),
        hgt=photo(16.8 * S, "REAR", "window", 0.6),
        recess=est(1.0, "the levers lie behind the wall", 0.8),
    ),
    dims=dict(
        window_r=photo(0.9, "REAR", tol=0.4),
        lever_pitch=photo(2.54, "REAR", "read as 2.51 in this scale", 0.05),
        lever_w=photo(1.3, "REAR", tol=0.3),
        lever_h=photo(1.0, "REAR", tol=0.4),
    ),
    look=dict(type="switch", style="slide dip"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[21.6, 7.5, 3.0], at=[0, 0, -4.2])]
        + [dict(box=[1.4, 3.8, 1.2], at=[round(2.54 * (i - 3.5), 2), 0, -2.2], cut=True) for i in range(8)]
        + [dict(box=[1.2, 1.3, 1.4], at=[round(2.54 * (i - 3.5), 2), -0.9, -2.2], colour="#e8e8e6") for i in range(8)],
        c="photo",
        src="REAR",
        tol=0.6,
        base="outer face of the rear wall",
    ),
    material="black plastic, white levers",
    colour="#121213",
    finish="matt",
    detail=["Eight white levers, all in the upper place in the photos; they switch the analog inputs on."],
    refs=[("REAR", "straight on"), ("REAR_M", "maker"), ("REAR_X", "at an angle")],
    build=["Dark block behind the window with eight small white levers."],
    unknown=["depth behind the wall"],
)
P.part(
    "midi_din",
    "MIDI socket, 5-pin DIN (2)",
    "socket",
    dict(
        dia=photo(36.6 * S, "REAR", "round hole in the wall, filled by the black socket", 0.5),
        recess=photo(0.5, "REAR", "its face lies a little behind the wall", 0.6),
    ),
    dims=dict(
        inner_dia=photo(13.6, "REAR", "edge of the round pin field", 0.8),
        pin_circle_dia=est(10.0, "5-pin DIN", 0.4),
        pin_hole=est(1.5, "5-pin DIN", 0.3),
    ),
    look=dict(type="socket", style="din"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0.01, -8.0], [8.3, -8.0], [8.3, -0.7], [8.1, -0.5], [7.0, -0.5], [6.8, -2.2], [0.01, -2.2]])]
        + [
            dict(
                cyl=[1.6, 8.0],
                at=[round(5.0 * math.sin(math.radians(a)), 3), round(5.0 * math.cos(math.radians(a)), 3), -7.0],
                cut=True,
            )
            for a in (-90, -45, 0, 45, 90)
        ]
        + [dict(box=[3.0, 1.0, 0.6], at=[0, 7.0, -1.0], colour="#c9cac8", metal=True)],
        c="photo",
        src="REAR",
        tol=0.6,
        base="outer face of the rear wall",
    ),
    material="black plastic, metal contacts",
    colour="#101011",
    finish="matt",
    detail=[
        "Five holes on a half circle, below the middle; a bright contact spring at the lowest point.",
        "One small screw above each socket holds it to the wall.",
    ],
    refs=[
        ("REAR", "straight on"),
        ("REAR_M", "maker"),
        ("OHM_REAR", "same sockets on the Ohm64, 4032 px"),
        ("MANUAL_R", "names of the sockets"),
    ],
    build=["Ring, sunk round field, five holes, bright contact."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=est(12.0, "shared part usb-b-receptacle; the hole reads 12.6", 0.3),
        hgt=photo(10.2, "REAR", "in the hole of 10.5", 0.6),
        recess=photo(0.8, "OHM_REAR+REAR", "metal frame behind the wall", 0.6),
    ),
    dims=dict(
        hole_w=photo(27.8 * S, "REAR", "hole in the wall", 0.5),
        hole_h=photo(23.2 * S, "REAR", tol=0.6),
        hole_r=photo(0.8, "REAR+OHM_REAR", tol=0.3),
        mouth_w=est(8.45, "USB type B", 0.2),
        mouth_h=est(7.78, "USB type B", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.0, 10.2, 9.0], at=[0, 0, -9.8], colour="#b9bab8", metal=True),
            dict(
                xy=[[-4.22, 3.89], [4.22, 3.89], [4.22, -2.0], [2.5, -3.89], [-2.5, -3.89], [-4.22, -2.0]],
                h=9.0,
                at=[0, 0.2, -8.8],
                cut=True,
            ),
            dict(box=[5.6, 3.2, 7.5], at=[0, -0.2, -8.8], colour="#e9e9e4"),
        ],
        c="photo",
        src="REAR+OHM_REAR",
        tol=0.6,
        base="outer face of the rear wall",
    ),
    standard="usb-b-receptacle",
    material="tinned steel shell, white tongue",
    colour="#b9bab8",
    finish="bright metal",
    detail=["Black gap round the shell; the two cut corners of the mouth are above.", "White tongue in the middle."],
    refs=[("REAR", "straight on"), ("OHM_REAR", "same socket on the Ohm64, 4032 px"), ("REAR_M", "maker")],
    build=["Shell, mouth with two cut corners, tongue."],
)
for id, name, d, src, what in (
    (
        "wall_screw",
        "Phillips screw at the upper corners of the rear wall (2)",
        5.0,
        "REAR+REAR_M",
        "seven tenths of a millimetre proud (est)",
    ),
    ("din_screw", "Small Phillips screw above each MIDI socket (2)", 3.5, "REAR+REAR_M", "nearly flat"),
):
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(d, src, "head", 0.4), h=est(1.0 if d > 4 else 0.7, "low head in the photos", 0.5)),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [0.01, 0],
                        [d / 2, 0],
                        [d / 2 * 0.93, 0.45 if d > 4 else 0.3],
                        [d / 2 * 0.55, 0.9 if d > 4 else 0.62],
                        [0.01, 1.0 if d > 4 else 0.7],
                    ]
                ),
                dict(box=[d * 0.6, d * 0.14, 1], at=[0, 0, 0.4], cut=True),
                dict(box=[d * 0.14, d * 0.6, 1], at=[0, 0, 0.4], cut=True),
            ],
            c="photo",
            src=src,
            tol=0.4,
            base="outer face of the rear wall",
        ),
        material="steel, plated",
        colour="#a9acae",
        finish="bright, cross slot",
        refs=[("REAR", "straight on"), ("REAR_M", "maker")],
        build=["Low round head with a cross slot."],
        unknown=["thread"],
    )

# ---- 7. PLACES -------------------------------------------------------------------------------------------------------------------
P.place(
    "shell",
    "shell",
    photo(hw, "BTOP", tol=0.5),
    photo(hd, "LOW+HERO+REAR", tol=1.0),
    photo(ZL, "LOW+REAR", "lower edge of the walls", 1.5),
)
P.place(
    "panel",
    "panel",
    photo(hw, "BTOP", tol=0.5),
    photo(PY(YM, -t), "TOP+LOW", "middle of its lower face", 1.0),
    photo(PZ(YM, -t), "TOP+LOW", "middle of its lower face", 1.0),
    axis=UP,
    parent="shell",
)
P.place("cheek", "cheek_left", photo((XO - XI) / 2 * S, "BTOP", tol=0.6), photo(hd, "LEFT", tol=1.0), 0, parent="shell")
P.place(
    "cheek",
    "cheek_right",
    photo(W - (XO - XI) / 2 * S, "BTOP", tol=0.6),
    photo(hd, "LEFT", tol=1.0),
    0,
    parent="shell",
    mirror=True,
)
ym = (PY(*RB) + PY(*FB)) / 2
P.place(
    "base_plate",
    "base_plate",
    hw,
    est(ym, "middle of the case", 2.0),
    est(ZL + 0.3, "level with the lower edges of the walls", 2.0),
    parent="shell",
)

for n, (x, y) in enumerate(RING + RINGR):
    side, r, c = ("left", n // 4, n % 4) if n < 12 else ("right", 0, n - 12)
    a, b = top(x, y, 0.3)
    P.put(
        "knob",
        f"knob_{side}.{r + 1}{c + 1}" if side == "left" else f"knob_right.{c + 1}",
        (a, b),
        f"knobs_{side}",
        f"Knob, {'row %d, ' % (r + 1) if side == 'left' else 'right, '}column {c + 1}",
        opening=None,
        manual_ref="4, programmable knobs",
    )
    P.place(
        "arc_guide",
        f"arc.{n + 1}",
        photo(X(x), "OVERLAY+TOP", tol=0.3),
        photo(PY(y, -t), "OVERLAY+TOP", tol=0.3),
        -(T + 1.5 + 0.05),
        on_top=True,
        parent="panel",
    )
for n, (x, y) in enumerate(PAD):
    P.put(
        "pad",
        f"pad.{n // 8 + 1}{n % 8 + 1}",
        top(x, y, 0.3, "OVERLAY+BTOP"),
        "grid",
        f"Pad row {n // 8 + 1}, column {n % 8 + 1}",
        manual_ref="1, programmable clip bank",
    )
for n, (x, y) in enumerate(TRACK):
    P.put(
        "key_big",
        f"track.{n + 1}",
        top(x, y, 0.3, "OVERLAY+BTOP"),
        "track_keys",
        f"Track key {n + 1}",
        manual_ref="3, programmable triggers",
    )
for n, (x, y) in enumerate(TRANS):
    P.put(
        "key_big",
        f"transform.{n + 1}",
        top(x, y, 0.3, "OVERLAY+BTOP"),
        "crossfader",
        f"Transform key {'left' if n == 0 else 'right'}",
        manual_ref="6, programmable transform buttons",
    )
for n, (x, y) in enumerate(FK):
    P.put(
        "key_f",
        f"function.f{(n + 3) % 6 + 1}",
        top(x, y, 0.3, "OVERLAY+BTOP"),
        "function",
        f"Function key F{(n + 3) % 6 + 1}",
        manual_ref="5, programmable function buttons",
    )
P.put("key_tap", "function.tap", top(*TAP, 0.3, "OVERLAY+BTOP"), "function", "Tap key", manual_ref="8, programmable tap button")
for n, x in enumerate(FX):
    a, b = top(x, (SY0 + SY1) / 2, 0.4, "OVERLAY+BTOP")
    P.put(
        "fader_cap",
        f"fader.{n + 1}",
        (a, b),
        "faders_left" if n < 4 else "faders_right",
        f"Fader {n + 1}",
        slot=dict(
            x=a,
            y0=photo(PY(SY0), "BTOP+OVERLAY", tol=0.4),
            y1=photo(PY(SY1), "BTOP+OVERLAY", tol=0.4),
            w=photo(SW * S, "BTOP+LOW", tol=0.3),
        ),
        manual_ref="2, programmable sliders",
    )
a, b = top(0, XY, 0.4, "OVERLAY+BTOP")
P.put(
    "crossfader_cap",
    "crossfader",
    (a, b),
    "crossfader",
    "Crossfader",
    slot=dict(
        y=b, x0=photo(X(-XH), "BTOP+HERO", tol=0.4), x1=photo(X(XH), "BTOP+HERO", tol=0.4), w=photo(SW * S, "BTOP", tol=0.3)
    ),
    manual_ref="7, programmable crossfader",
)

# rear wall: x from the middle to the right end of the unit, h along the wall down from the panel
RW = RV[0]


def rear(part, id, x, h, name, tol=0.6, **kw):
    P.put(
        part,
        id,
        (photo(X(x * REARX), "REAR", tol=tol), photo(PZ(RW, h), "REAR", tol=tol + 0.2)),
        "rear",
        name,
        face="rear",
        face_y=round(PY(RW, h), 3),
        tilt_deg=round(-LEAN, 2),
        **kw,
    )


rear("jack_635", "rear.pedal_1", 351.8, -71.1, "Foot pedal or analog control 1")
rear("jack_635", "rear.pedal_2", 297.1, -71.1, "Foot pedal or analog control 2")
rear("header_10", "rear.expansion", 239.8, -77.8, "Expansion header")
rear("dip_switch", "rear.dip", 174.2, -74.7, "DIP switch for the analog inputs")
rear(
    "midi_din",
    "rear.midi_1",
    -228.5,
    -41.7,
    "MIDI socket, the one nearer to the middle",
    manual_ref="rear panel: MIDI in and MIDI out (which is which: not printed)",
)
rear(
    "midi_din",
    "rear.midi_2",
    -272.1,
    -41.7,
    "MIDI socket, the one nearer to the USB socket",
    manual_ref="rear panel: MIDI in and MIDI out",
)
rear("usb_b", "rear.usb", -311.0, -52.0, "USB socket", manual_ref="rear panel: USB")
OUT = [0, round(-CA, 6), round(SA, 6)]
for part, id, x, h in (
    ("wall_screw", "wall_screw.1", 439.0, -19.2),
    ("wall_screw", "wall_screw.2", -438.6, -19.4),
    ("din_screw", "din_screw.1", -227.9, -19.2),
    ("din_screw", "din_screw.2", -271.6, -19.2),
):
    P.place(
        part,
        id,
        photo(X(x * REARX), "REAR", tol=0.6),
        photo(PY(RW, h), "REAR", "outer face of the wall", 1.0),
        photo(PZ(RW, h), "REAR", tol=0.8),
        axis=OUT,
        parent="shell",
    )

# ---- 8. PRINTING ---------------------------------------------------------------------------------------------------------------
box = lambda x0, y0, x1, y1: [round(X(x0), 2), round(PY(y0), 2), round(X(x1), 2), round(PY(y1), 2)]
P.brand(
    box(248.0, 99.5, 351.0, 130.0),
    "OHM_TOP+OVERLAY",
    "product lettering cut through the panel and lit white from below, 46.8 x 13.8",
)
P.brand(
    box(TAP[0] - 11.6, TAP[1] - 17.5, TAP[0] + 11.6, TAP[1] + 17.5),
    "OHM_TOP+HERO",
    "maker's sign printed in black on the tap key",
    on="function.tap",
)
ENDY = lambda y, h: (round(PY(y, h), 2), round(PZ(y, h), 2))
# the burnt name on the cheeks: corners of the letters read in LEFT with the solved camera, on the outer face
NAME = [ENDY(*q) for q in ((157.5, -43.5), (161.5, -81.5), (347.5, -27.0), (347.5, -63.0))]
ZONE = [min(q[0] for q in NAME), min(q[1] for q in NAME), max(q[0] for q in NAME), max(q[1] for q in NAME)]
P.brand(
    ZONE,
    "LEFT+LOW",
    "maker's name burnt about 0.5 deep into the outer face of the left cheek, black, letters 17 high; reads from the rear to the front",
    face="left",
)
P.brand(
    ZONE,
    "HERO+FKEYS",
    "the same name on the right cheek, reads from the front to the rear; place taken over from the left cheek",
    face="right",
)

# ---- 9. PROOF AND WORDS ------------------------------------------------------------------------------------------------------------
P.flat_file(
    "TOP",
    "work/flat.json",
    note="maker photo, square onto the panel; the caps are drawn in the middle of their slots, in the photo they stand at the front",
)
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("ANGLE", "work/cam-angle.json")
P.camera_file("LOW", "work/cam-low.json")
P.camera_file("BTOP", "work/cam-btop.json")
P.gaps = [
    "Scale: no drawing with sizes exists and the published sizes disagree: shop 419 x 241 x 57 mm (16.5 x 9.5 x 2.25 in), bonedo 445 x 267 x 50 mm. This packet uses 25.4 mm from knob to knob, which gives 431.2 x %.1f x %.1f. Every length moves with it; +- 1.5 percent. A ruler over the four left knobs of a real unit (76.2 mm expected from the first to the fourth) settles all sizes at once."
    % (D, TALL),
    "Batch list size 430 x 280 x 60 mm: width and height fit; the depth is wrong for the OhmRGB (%.1f). It may be meant for the wooden Ohm64 (Tape Op: 17 x 11.5 x 2 in)."
    % D,
    "Bottom: no picture of the underside of an OhmRGB was found (searched: used listings with fetch.py used and search, Reverb links kept, reviews of bonedo, MusicRadar, djworx). Feet, screws, vents and label are unknown; the bottom plate here is an estimate. The shadow under the unit in one photo hints at low feet between the cheeks: then everything stands up to 3 mm higher.",
    "Right end: seen only at an angle (maker photo HERO, FKEYS); taken as the mirror image of the left end.",
    "Front: the front wall is seen in LOW, HERO, BOX and CHROME (the chrome edition straight from the front, above); it carries nothing.",
    "Inside: no picture of an open unit was found; the repair thread on the vidvox forum answered with an error (http 500). Sheet thickness, light guides, boards and shafts are estimates.",
    "The maker photo HERO has a barrel-shaped lens error. The camera file knows no lens error: the 70 marks inside fit to 0.26 mm, but at the wooden ends a drawing lies up to 3 mm too far out. The places of the ends were read with a camera that does know it.",
    "Keys in their openings: on the bonedo unit from straight above the tops of the 64 pads look 0.6 mm nearer to the rear edge of their opening than to the front one; the maker photo shows them in the middle. They are drawn in the middle. Height of the keys (2.7 to 2.9) is read from three photos with 0.5 mm doubt.",
    "Published depths, 241 and 267, lie 5 percent either side of their middle; the measured %.1f lies between them." % D,
    "Which MIDI socket is in and which is out: nothing is printed on the unit and no text says it. The two pedal jacks have no numbers either.",
    "Colours of the lights: seven (shop text and bonedo); the exact shades were read off photos only.",
    "The Ohm64 (2009, the first model; the batch list names both) differs so: wooden case in one block instead of aluminium with wooden ends, about 17 x 11.5 x 2 in (Tape Op), front edge curved inward, a bay at the rear with a small aluminium plate (MIDI in, MIDI out, USB and two screwed bushes, no pedal jacks, no expansion header, no DIP switch); a flat face plate 408 x 227 mm with 30 round-head Phillips screws and round corners of 17 mm; blue lights only; black numbers 1 to 64 on the pads, 1 to 8 on the track keys, F1 to F6 on the function keys; feet under the wood. Openings, knobs, caps and keys have the same places and sizes.",
    "The OhmRGB Slim (2012) differs so: 16 x 9 x 1.25 in, 2.26 kg (DJ TechTools); dark gunmetal case without wood, screws on the face (about ten), black plastic crossfader cap, no MIDI sockets, no pedal jacks, no expansion header; same layout, same knobs, caps and keys with lights in seven colours.",
    "The Midnight Chrome edition (2013) is an OhmRGB with a dark mirror finish and walnut ends.",
    "Sites that turned the tool away or stayed closed: B&H, zZounds, Equipboard, Juno Daily, AudioTechnology, manualmachine (bot check), Musicarts, Musician's Friend, Sweetwater, DJ Mag, Live Design (403), Reverb (not opened). Livid's own site and wiki are gone; the web archive was not used (house rule).",
    "Travel of the keys, turning range of the knobs, stems of the faders and all depths behind the rear wall are estimates.",
]
P.brief = dict(
    summary="A flat silver aluminium wedge between two rounded mahogany ends: 64 milky pads in the middle, knobs with lit arcs, eight faders and square keys on both sides, a wooden crossfader cap, and not one printed word.",
    start_from="Any pad controller with silicone pads (Akai APC40, Novation Launchpad family) for the glow of the keys; Livid Base for the maker's metal finish.",
    new_shapes=[
        "wooden end cheek with a sloping outline",
        "wedge-shaped wooden crossfader cap",
        "knob with a lit arc window",
        "ring key with a printed sign (blank)",
        "10-pin header and DIP switch in a rear wall",
    ],
)
P.play = [
    "Every key, knob and fader sends a MIDI note or controller number; the editor software changes them.",
    "Keys light in one of seven colours when the computer tells them to; the arcs round the knobs and the lettering glow white.",
    "Two pedals and up to eight analog controls can be plugged in at the rear after the DIP switch is set.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
