"""Allen & Heath Xone:DB2 packet. Run from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-db2/ (links and checksums are in sources.json).

Axes: x from the left side, y from the rear wall toward the player, z up from the desk.
How it was measured: the user guide prints the top 1:1 (320 x 358 mm at 96 dpi) and the rear at 2.84 px per mm. Both lie on the maker's
straight photos to 0.05 to 0.3 mm. Heights come from the rear drawing and from four pictures with a solved camera."""

import json as _json
import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-db2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources -----------------------------------------------------------------------------------------------------------
UG = "download_292325.pdf"
P.source("TOPD", UG, page=8, title="User guide AP8640, p.8: top panel drawing, printed 1:1", tag="drw", tol=0.1)
P.source(
    "REARD", UG, page=6, title="User guide AP8640, p.6: rear panel drawing with side outlines of the knobs", tag="drw", tol=0.15
)
P.source("SPEC", UG, page=38, title="User guide AP8640, p.38: specifications and sizes")
P.source("UGC", UG, page=11, title="User guide AP8640: input channel, functions of every control")
P.source("BRO", "ah_xonedb2.pdf", page=1, title="Preliminary brochure AP8739")
P.source(
    "TOP",
    "vintageking_allen-_-heath-xone_db2_55657_1_627ab858-51f0-4004-9f8c-60fa23e4cab9.jpg",
    title="Maker studio photo, straight from above, 1500 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAR",
    "vintageking_allen-_-heath-xone_db2_55657_2_7a13f39b-040c-459c-9dc7-bf99bf51a15a.jpg",
    title="Maker studio photo, straight rear, 1500 px",
    tag="photo",
    tol=0.2,
)
P.source("FRONT", "djworx_xone_db2_front.jpg", title="Maker studio photo, straight front, 2000 px", tag="photo", tol=0.3)
P.source(
    "HERO",
    "bonedo_XoneDB2.jpg",
    title="Maker studio photo from the front right and above, 3484 px (camera solved)",
    tag="photo",
    tol=0.2,
)
P.source(
    "G4F",
    "gear4music_preview_4e6d20.jpg",
    title="Maker studio photo from the front and above (camera solved)",
    tag="photo",
    tol=0.3,
)
P.source(
    "G4S",
    "gear4music_preview_864cb0.jpg",
    title="Maker photo: right side close up, with the rack ear screws",
    tag="photo",
    tol=0.5,
)
P.source("G4EQ", "gear4music_preview_16ef2c.jpg", title="Maker photo: EQ knobs and effects keys close up")
P.source("G4A", "gear4music_preview_90a080.jpg", title="Maker photo, three-quarter view")
P.source(
    "DDJR",
    "digitaldjtips_XONE-DB2.jpg",
    title="Shop photo from behind and above (squeezed 1.17 times in height; camera solved after stretching)",
    tag="photo",
    tol=0.5,
)
P.source("DDJK", "digitaldjtips_xone_k2_review_next_to_mixer.jpg", title="Review photo: the mixer beside a Xone:K2")
P.source("DJW11", "djworx_xone_db2_11.jpg", title="Maker photo: front wall close up")
for k, what in dict(
    I3412="supplied parts: guide, cables, spare knobs, CD",
    I3414="rear",
    I3415="rear close-up: digital sockets, X-Link, USB, corner",
    I3417="right side and front wall, low",
    I3418="front right corner, ON keys, filter knobs",
    I3419="straight from above (camera solved)",
    I3420="rear left corner and left wall",
    I3421="left half from the front",
    I3422="faders and crossfader (camera solved)",
    I3424="effects section, display lit",
    I3425="right side, ON keys and filter LED lit",
    I3431="input selectors",
    I3433="front left corner, faders",
    I3435="whole unit, all LEDs lit",
    I3439="in the dark, channel meters and CUE keys lit",
).items():
    P.source(k, f"bonedo_IMG_{k[1:]}.jpg", title=f"Bonedo review photo: {what}", tag="photo", tol=0.4)
P.source("DISP", "bonedo_Display_EQ.jpg", title="Bonedo review photo: display close up, EQ setup page", tag="photo", tol=0.4)
P.source("DISP2", "bonedo_Display_Crossfader.jpg", title="Bonedo review photo: display close up, crossfader page")
P.source(
    "YA1",
    "yimg_i-img675x1200-17877253895765r2olh3532.jpg",
    title="Used unit, Yahoo Auctions v1242164230: microphone column and EQ",
)
P.source("YA2", "yimg_i-img675x1200-1787725389574996ss2a60724.jpg", title="Used unit, Yahoo Auctions v1242164230: input section")
P.source(
    "ENCSP",
    url="https://www.fullcompass.com/prod/189454-xone-aj6379-encoder-knob",
    title="Spare part AJ6379: encoder knob (link only, the shop turns tools away)",
    kind="page",
)
P.source(
    "FXSP",
    url="https://fullcompass.com/prod/239688-allen-heath-aj5613-xone-mixer-effects-knob",
    title="Spare part AJ5613: effects knob (link only)",
    kind="page",
)
P.source(
    "LINESP",
    url="https://www.fullcompass.com/prod/219172-allen-heath-aj7304-black-knob-with-white-line",
    title="Spare part AJ7304: black knob with white line (link only)",
    kind="page",
)
P.source(
    "CAPSP",
    url="https://www.bax-shop.co.uk/dj-gear-replacement-parts/allen-heath-aj9174-fader-cap-for-xone-db4-orange",
    title="Spare part AJ9174: orange-line fader cap of the sister Xone:DB4",
    kind="page",
)
P.source(
    "PROX",
    url="https://support.allen-heath.com/hc/en-gb/articles/4403429010065",
    title="Allen & Heath support: Pro X-Fade crossfader option (link only)",
    kind="page",
)
P.source(
    "ISO81",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581 table 1: countersunk screw with hexalobular socket",
    kind="page",
)
P.source(
    "ISO83",
    url="https://cdn.standards.iteh.ai/samples/56457/0bac81ddea0f4a65ac3ef4f2233e35e0/ISO-14583-2011.pdf",
    title="ISO 14583 table 1: pan head screw with hexalobular socket",
    kind="page",
)
P.source(
    "NTKM",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf#page=19",
    title="Neutrik connector guide p.19: XLR, A series",
    kind="page",
)
P.source(
    "DIN464",
    url="https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    title="DIN 464 knurled thumb screw M4: data sheet",
    kind="page",
)
P.source(
    "RS60",
    url="https://tech.alpsalpine.com/e/products/detail/RS6011YA9A07/",
    title="Alps slide pot RS60 series: 60 mm travel, slim steel body",
    kind="page",
)
P.source(
    "X24",
    url="https://support.allen-heath.com/hc/en-gb/articles/39799443772689-Xone-24-User-Guide",
    title="Sister Xone:24: the same knob family, measured on four straight photos (outlines taken over and laid on the DB2 picture)",
    kind="page",
)

M, RM = P.drawing("work/marks.json", "TOPD"), P.drawing("work/rmarks.json", "REAR")

# ---- 2. body --------------------------------------------------------------------------------------------------------------
W, D = pub(320, "SPEC", "320 wide; the 1:1 drawing gives 320.1", 0.3), pub(
    358, "SPEC", "358 deep; the 1:1 drawing gives 358.2", 0.3
)
FOOT = photo(
    4.1,
    "REAR",
    "2.94 mm seen below the base plate; the camera looks down on feet that stand 39 mm behind the rear edge, which adds 1.2",
    0.4,
)
LIFT = (
    1.3  # the wall heights below were read with a foot of 2.8; the foot is 4.1, so everything on the walls goes up by this much
)
H = drw(90.8 + LIFT, "REARD", "88.0 from the underside of the base plate to the top face, on 4.1 mm feet", 0.4)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:DB2",
    maker="Allen & Heath Limited",
    category="mixer",
    decks=4,
    mixer_channels=4,
    year_released=pub(2011, "BRO", "AP8739 issue 1"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel digital DJ mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(10.35, "TOPD", "legs of the four corner arcs", 0.2),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(88, "SPEC", "case without feet and knobs"), weight_kg=pub(5.1, "SPEC")),
    measured=dict(
        case_height_mm=drw(88.0, "REARD", "base plate to top face", 0.2),
        overall_height_mm=photo(111.3 + LIFT, "HERO", "DRY/WET knob, the highest piece", 0.6),
    ),
    feet=dict(count=4, dia_mm=19.8, centres_mm=[[40.3, 39], [280.3, 39], [40.3, 319], [280.3, 319]]),
    engine=dict(
        body_color="#262628",
        face_color="#262628",
        top_color="#25262a",
        legend_color="#f2f2f0",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top cover",
        material="aluminium or steel sheet 2 mm (est)",
        finish="black powder coat, very fine grain, satin with a slightly blue tone",
        color="#25262a",
        src="HERO",
    ),
    dict(
        part="printed fields",
        material="screen print",
        finish="neutral black ink, a little lighter and matter than the panel",
        color="#2a2a2b",
        src="TOP",
    ),
    dict(
        part="case",
        material="folded sheet 1.5 mm (est)",
        finish="black powder coat, fine texture, satin",
        color="#262628",
        src="I3418",
    ),
]
P.specs = dict(
    power="mains 100 - 240 V AC, 47 - 63 Hz, 20 W, fuse T1A L 250 V 20 mm",
    weight_kg=5.1,
    channels="4 stereo + 1 mic / line",
    display="amber graphic display, two halves for the two effects units",
    computer="USB 2.0",
    rack="ears kit X:DB4-RK19 (483 mm), six black screws on the sides",
    packed="530 x 470 x 260 mm, 8.6 kg",
)
P.io = [
    dict(panel="rear", what="IEC mains inlet with push switch and fuse", count=1),
    dict(panel="rear", what="MAIN MIX OUT, XLR male", count=2),
    dict(panel="rear", what="RECORD OUT, RCA pair", count=1),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm", count=2),
    dict(panel="rear", what="ANALOGUE IN 1 to 4, RCA pairs, 2 and 3 with LN / PH switch", count=4),
    dict(panel="rear", what="DIGITAL IN, RCA", count=2),
    dict(panel="rear", what="RECORD DIGITAL OUT, RCA", count=1),
    dict(panel="rear", what="X:LINK, RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="top", what="MIC, XLR female", count=1),
    dict(panel="top", what="LINE, RCA pair", count=1),
    dict(panel="top", what="headphones 6.35 mm and 3.5 mm", count=2),
]
P.check("width of the 1:1 drawing", 320.1, 320, "SPEC", 0.3)
P.check("depth of the 1:1 drawing", 358.2, 358, "SPEC", 0.3)
P.check("case height on the rear drawing, base plate to top face", 88.0, 88, "SPEC", 0.5)
P.check("width by depth on the maker's top photo (1262 : 1410.5 px, as width)", 320.3, 320, "SPEC", 0.5)
P.check("RCA pitch on the rear, record out", 64.69 - 50.76, 14.0, "X24", 1.0)

# ---- 3. helpers ------------------------------------------------------------------------------------------------------------
WHITE, INK, ORANGE, FIELD_C = "#f2f2f0", "#101012", "#f07c2e", "#2a2a2b"
CHROME, NICKEL, GOLD = "#d9dcdf", "#c9c6bc", "#d9b45a"
PITCH = 44.97  # one channel to the next
Hf = float(H)


def arc(cx, cy, r, a0, a1, n=8):
    """points of an arc; degrees from +x, counter-clockwise in the plane drawn"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def star(point, valley, n=72):
    """outline of a six-lobed (Torx) socket"""
    return [
        [
            round(
                ((point + valley) / 4 + (point - valley) / 4 * math.cos(12 * math.pi * i / n)) * math.cos(2 * math.pi * i / n), 3
            ),
            round(
                ((point + valley) / 4 + (point - valley) / 4 * math.cos(12 * math.pi * i / n)) * math.sin(2 * math.pi * i / n), 3
            ),
        ]
        for i in range(n)
    ]


def turn(q, deg):
    a = math.radians(deg)
    return [q[0] * math.cos(a) - q[1] * math.sin(a), q[0] * math.sin(a) + q[1] * math.cos(a)]


ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
hexagon = lambda af, a0=0: [
    [
        round(af / 2 / math.cos(math.pi / 6) * math.cos(math.radians(60 * k + a0)), 3),
        round(af / 2 / math.cos(math.pi / 6) * math.sin(math.radians(60 * k + a0)), 3),
    ]
    for k in range(6)
]
at = lambda x, y, how="centre of its rings", tol=0.15: (drw(x, "TOPD", how, tol), drw(y, "TOPD", how, tol))
rat = lambda x, z, how="centre of its rings", tol=0.15: (drw(x, "REARD", how, tol), drw(z + LIFT, "REARD", how, tol))

# ---- 4. case ---------------------------------------------------------------------------------------------------------------
Z0 = photo(5.3 + LIFT, "REAR", "lower edge of the walls, 0.6 above the base plate", 0.2)
z0, HX, HY = float(Z0) - LIFT, 160.0, 179.0  # z0 in the numbers of the outlines below, before the lift
LEG = 10.35  # from the case edge to the end of a corner arc
rf = 9.0


def field(xl, xr, zb, zt, xa, xb, zs):
    """the pressed field: rounded rectangle whose lower edge climbs from zb to zs between xa and xb (heights before the lift)"""
    s = 1 if xb > xa else -1
    L, R = (xl, xr) if s == 1 else (xr, xl)
    pts = arc(xl + rf, zt - rf, rf, 180, 90) + arc(xr - rf, zt - rf, rf, 90, 0)
    low = [[R, zs + rf]] + [
        [R - s * (rf - rf * math.cos(math.radians(a))), zs + rf - rf * math.sin(math.radians(a))] for a in range(15, 91, 15)
    ]
    low += [[xb + s * 1.5, zs], [xb - s * 1.5, zs - 0.9], [xa + s * 1.5, zb + 0.9], [xa - s * 1.5, zb]]
    low += [[L + s * (rf - rf * math.sin(math.radians(a))), zb + rf - rf * math.cos(math.radians(a))] for a in range(0, 91, 15)]
    return [[round(a, 3), round(b, 3)] for a, b in (pts + low if s == 1 else pts[::-1] + low)]


def grown(pts, k):
    """the outline moved outward by k: every point along the middle of its two neighbours' normals"""
    out, n = [], len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    for i in range(n):
        a, b = pts[i - 1], pts[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        q = math.hypot(dx, dy) or 1
        e = 1 if area > 0 else -1
        out.append([round(pts[i][0] + e * k * dy / q, 3), round(pts[i][1] - e * k * dx / q, 3)])
    return out


# The wall fields were first read on the hero picture as if they lay in the wall plane; they lie 1 mm deeper. These two move a
# point along the line of sight onto the pressed field (camera of cam-hero.json; vents checked by a fit on all 18 slots).
sunk_f = lambda x, z: [round(x - 1.3 + 0.00187 * (x - 21.9), 2), round(z - 1.18 + 0.002 * (z - 19), 2)]
sunk_s = lambda y, z: [round(y - 2.16 + 0.00255 * (y - 39.5), 2), round(z - 1.59 + 0.0025 * (z - 19.7), 2)]
low = lambda pts, dx: [[round(x - dx, 3), round(z - z0, 3)] for x, z in pts]
FF = [sunk_f(*q) for q in field(21.9, 300.0, 19.0, 70.3, 203.1, 219.4, 29.6)]  # front, x
SF = [sunk_s(*q) for q in field(39.5, 337.3, 19.7, 70.7, 152.3, 137.2, 30.1)]  # both sides, y: the raised part lies at the rear
STEP, SINK = 1.4, 1.0


def slot(x, z, a, L=9.3, w=2.0):
    """outline of one slanted vent slot, its middle at x, z"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    e = (L - w) / 2
    return arc(x + e * c, z + e * s, w / 2, a - 90, a + 90, 4) + arc(x - e * c, z - e * s, w / 2, a + 90, a + 270, 4)


VF = [34.0 + 9.98 * k for k in range(18)]
VS = [318.7 - 9.88 * k for k in range(18)]
SH = 90.8 - z0
CASE = [
    dict(inset=[[0.6, 0], [0, 0.6], [0, SH]], w=320, d=358, r=LEG),
    dict(box=[316, 354, 200], at=[0, 0, -20], r=8.35, cut=True),
]
CASE += [
    dict(pts=low(grown(FF, STEP), HX), d=8, at=[0, HY, 0], cut=True),
    dict(pts=low(grown(SF, STEP), HY), d=8, at=[-HX, 0, 0], turn=90, cut=True),
    dict(pts=low(grown(SF, STEP), HY), d=8, at=[HX, 0, 0], turn=90, cut=True),
]
# the straight stretches of the top edge are taken by the bent-down edge of the top cover
CASE += [dict(box=[320 - 2 * LEG, 8, 4], at=[0, s * HY, SH - 2.1], cut=True) for s in (-1, 1)] + [
    dict(box=[8, 358 - 2 * LEG, 4], at=[s * HX, 0, SH - 2.1], cut=True) for s in (-1, 1)
]
# folded inward under the cover and above the base plate: a dark gap that ends in small notches
for s in (-1, 1):
    CASE += [
        dict(box=[8, 306.6, 1.3], at=[s * (HX + 2.7), 5.25, SH - 3.3], cut=True),
        dict(box=[8, 306.6, 1.2], at=[s * (HX + 2.7), 5.25, -0.1], cut=True),
    ]
    CASE += [dict(box=[8, 2.0, 3.1], at=[s * HX, t, h], cut=True) for t in (-148.8, 159.3) for h in (SH - 5.2, -0.1)]
    CASE += [dict(box=[2.1, 8, 3.1], at=[t * 141.1, s * HY, -0.1], cut=True) for t in (-1, 1)] + [
        dict(box=[280, 8, 1.2], at=[0, s * (HY + 2.7), -0.1], cut=True)
    ]
CASE += [dict(box=[2.1, 8, 3.1], at=[t * 141.1, -HY, SH - 5.2], cut=True) for t in (-1, 1)] + [
    dict(box=[280, 8, 1.3], at=[0, -HY - 2.7, SH - 3.3], cut=True)
]
CASE += [dict(pts=low(grown(FF, 0.05), HX), d=1.2, at=[0, HY - SINK - 0.6, 0])] + [
    dict(pts=low(grown(SF, 0.05), HY), d=1.2, at=[s * (HX - SINK - 0.6), 0, 0], turn=90) for s in (-1, 1)
]
CASE += [dict(pts=low(grown(FF, STEP), HX), d=0.4, at=[0, HY - SINK - 1.2, 0])] + [
    dict(pts=low(grown(SF, STEP), HY), d=0.4, at=[s * (HX - SINK - 1.2), 0, 0], turn=90) for s in (-1, 1)
]
CASE += [dict(pts=low(slot(x, 24.9, 33), HX), d=9, at=[0, HY, 0], cut=True) for x in VF]
CASE += [dict(pts=low(slot(y, 25.2, 180 - 35), HY), d=9, at=[s * HX, 0, 0], turn=90, cut=True) for s in (-1, 1) for y in VS]
# openings of the rear wall; the kit cuts only the top cover by itself, so they belong to this piece
hole = lambda x, z, dia: dict(cyl=[dia, 14], at=[round(x - HX, 3), -HY - 5, round(z - z0, 3)], axis=[0, 1, 0], cut=True)
oblong = lambda x, z, w, h: dict(
    pts=[[round(x - HX + a * w / 2, 3), round(z - z0 + b * h / 2, 3)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
    d=14,
    at=[0, -HY, 0],
    cut=True,
)
CASE += (
    [hole(x, 55.72, 22.4) for x in (268.0, 238.04)]
    + [hole(x, z, 8.4) for x in (209.08, 149.16, 121.2, 93.23, 65.27) for z in (64.69, 50.76)]
    + [hole(x, 62.7, 8.6) for x in (188.11, 170.14)]
)
CASE += [hole(90.33, 23.04, 8.4), hole(76.36, 23.04, 8.4), hole(59.66, 21.52, 8.4), hole(289.69, 30.39, 9.4)] + [
    oblong(x, 57.75, 7.4, 7.4) for x in (109.25, 81.23)
]
CASE += [oblong(256.8, 30.1, 27.0, 19.0), oblong(41.5, 21.15, 15.0, 12.0), oblong(19.65, 21.1, 11.8, 10.7)]
P.part(
    "case_shell",
    "Case walls: front, both sides and rear with the four round corners",
    "chassis",
    dict(w=W, d=D, h=drw(85.5, "REARD", "from 6.6 to 92.1 above the desk", 0.3)),
    dims=dict(
        corner_r=drw(10.35, "TOPD", "corner arcs", 0.2),
        corner_arc_t=drw(2.0, "TOPD", "arc seen beside the top cover", 0.15),
        wall_t=est(1.5, "folded sheet; the vent slots show about this", 0.5),
        field_step_depth=est(1.0, "shadow of the step on the solved picture", 0.4),
        field_step_w=photo(1.4, "HERO", "sloping step round the field", 0.3),
        front_field_x0=photo(sunk_f(21.9, 45)[0], "HERO", "inner edge", 0.4),
        front_field_x1=photo(sunk_f(300.0, 45)[0], "HERO", "inner edge", 0.4),
        front_field_z0=photo(round(sunk_f(160, 19.0)[1] + LIFT, 2), "HERO", "lower inner edge", 0.4),
        front_field_z1=photo(round(sunk_f(160, 70.3)[1] + LIFT, 2), "HERO", "upper inner edge", 0.4),
        front_lift_z=photo(round(sunk_f(250, 29.6)[1] + LIFT, 2), "HERO", "raised right part of the lower edge", 0.4),
        front_lift_x0=photo(sunk_f(203.1, 25)[0], "HERO", "start of the slope", 0.6),
        front_lift_x1=photo(sunk_f(219.4, 25)[0], "HERO", "end of the slope", 0.6),
        side_field_y0=photo(sunk_s(39.5, 45)[0], "HERO", "inner edge, right wall", 0.6),
        side_field_y1=photo(sunk_s(337.3, 45)[0], "HERO", "inner edge, right wall", 0.6),
        side_lift_z=photo(round(sunk_s(100, 30.1)[1] + LIFT, 2), "HERO", "raised rear part", 0.5),
        side_lift_y0=photo(sunk_s(137.2, 25)[0], "HERO", "end of the slope", 0.8),
        side_lift_y1=photo(sunk_s(152.3, 25)[0], "HERO", "start of the slope", 0.8),
        field_corner_r=photo(9.0, "HERO+FRONT", "corners of the fields", 0.6),
        vent_count_each_wall=18,
        vent_pitch=photo(10.0, "HERO", "front; 9.9 on the side", 0.1),
        vent_len=photo(9.3, "HERO", "end to end", 0.4),
        vent_w=photo(2.0, "HERO", "slot", 0.3),
        vent_angle_deg=photo(33, "HERO", "against the desk; 35 on the side", 3),
        notch_w=drw(2.1, "REARD", "small notches at the ends of the folds", 0.2),
        side_notch_y_front=photo(338.3, "HERO", "middle of the notch, top and bottom", 0.5),
        side_notch_y_rear=photo(
            30.2, "HERO", "middle of the notch, top and bottom; further in because the rear wall wraps round the corners", 0.6
        ),
        notch_h=drw(2.9, "REARD", "small notches", 0.3),
        top_edge_set_back=drw(2.1, "REARD", "height of the cover edge that lies over the walls", 0.15),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="folded sheet",
        solids=CASE,
        base="lower edge of the walls, 6.6 mm above the desk; x and y from the middle",
        c="photo",
        src="HERO+REARD+FRONT",
        tol=0.4,
    ),
    material="folded sheet metal, 1.5 mm (est); the brochure says aluminium chassis",
    colour="#262628",
    finish="black powder coat, fine texture, satin",
    detail=[
        "Only at the four round corners do the walls reach the top face; there they stand as 2 mm arcs beside the cut-out corners of the cover, with a thin dark gap.",
        "Front and both sides carry a flat field pressed 1 mm inward with a soft sloping step; its lower edge climbs 10 mm over a slope.",
        "18 slanted vent slots stand in the lower part of each field, on the front, left and right wall.",
        "The left wall is the mirror image of the right one: vents toward the player, raised part toward the rear.",
        "At the top of the sides and of the rear, and at the bottom of all four walls, the sheet folds inward between two small notches; a dark gap stays there.",
        "The rear wall with both rear corners is a sheet of its own: its seam runs down the sides about 12 mm from the rear edge, held by two bright screws on each side.",
    ],
    refs=[
        ("HERO", "front and right wall"),
        ("I3417", "front and right wall from low down"),
        ("I3418", "front right corner"),
        ("I3420", "left wall"),
        ("REARD", "rear wall, notches and corners"),
        ("FRONT", "front wall straight on"),
        ("G4S", "right wall, rear part"),
        ("I3415", "rear corner from below"),
        ("DJW11", "vent slots and field of the front"),
    ],
    build=[
        "Fold the walls round 10.35 mm corners, 85.5 high.",
        "Press the three fields inward with a 1.4 mm wide step.",
        "Cut 3 x 18 slanted slots.",
        "Lower the straight top edges by 2.1 mm for the cover.",
        "Cut the notches and leave the dark gap of the folds.",
        "Cut the socket holes of the rear wall (assembly.json gives the centres).",
    ],
    unknown=[
        "sheet thickness",
        "inner flanges and standoffs",
        "size of the hole behind the mains inlet, RJ45 and USB (taken a little smaller than their frames)",
    ],
)
P.part(
    "top_cover",
    "Top cover, flat part",
    "plate",
    dict(
        w=drw(316, "TOPD", "between the corner arcs", 0.3),
        d=drw(354, "TOPD", "between the corner arcs", 0.3),
        h=drw(2.1, "REARD", "edge of the cover from behind", 0.2),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(8.35, "TOPD", "inside the corner arcs", 0.2), edge_bend_r=est(1.2, "soft bright line along the edges", 0.5)
    ),
    material="sheet metal, 2 mm (est)",
    colour="#25262a",
    finish="black powder coat, very fine grain, satin; screen print in white, orange and a lighter matt black",
    detail=[
        "One sheet with its four edges bent down softly; the bent edges are the pieces cover_edge_long and cover_edge_short here, because the corners are cut out round the corner arcs.",
        "Held by six bright pan head screws near the edge; the black countersunk screws hold the boards below.",
    ],
    refs=[
        ("TOPD", "outline, openings and print"),
        ("TOP", "straight photo"),
        ("I3418", "bent edge and cut-out corner"),
        ("I3419", "sold unit from above"),
    ],
    build=[
        "Plate 316 x 354 x 2.1 with 8.35 mm corners, joined to the four edge strips.",
        "Cut every opening from assembly.json.",
        "Print the neutral black fields first, then white and orange.",
    ],
    unknown=["metal and thickness"],
)
edge = lambda L: [dict(box=[L, 2.0, 2.1], bevel=0.7)]
P.part(
    "cover_edge_long",
    "Bent edge of the top cover, sides",
    "strip",
    dict(
        w=drw(337.3, "TOPD", "between two corner arcs", 0.3),
        d=drw(2.0, "TOPD", "as the corner arcs", 0.2),
        h=drw(2.1, "REARD", "edge from behind", 0.15),
    ),
    look=dict(type="trim"),
    profile=dict(kind="solids", solids=edge(337.3), base="top of the walls", c="drw", src="REARD", tol=0.2),
    material="same sheet as top_cover",
    colour="#25262a",
    finish="as the cover",
    refs=[("I3418", "edge at the front right corner"), ("REARD", "height of the edge"), ("HERO", "right edge")],
    build=["Part of the cover sheet: bend down with a soft outer radius."],
)
P.part(
    "cover_edge_short",
    "Bent edge of the top cover, front and rear",
    "strip",
    dict(
        w=drw(299.3, "TOPD", "between two corner arcs", 0.3),
        d=drw(2.0, "TOPD", "as the corner arcs", 0.2),
        h=drw(2.1, "REARD", "edge from behind", 0.15),
    ),
    look=dict(type="trim"),
    profile=dict(kind="solids", solids=edge(299.3), base="top of the walls", c="drw", src="REARD", tol=0.2),
    material="same sheet as top_cover",
    colour="#25262a",
    finish="as the cover",
    refs=[("I3418", "edge at the front right corner"), ("REARD", "height of the edge"), ("HERO", "front edge")],
    build=["Part of the cover sheet: bend down with a soft outer radius."],
)
P.part(
    "base_plate",
    "Base plate",
    "plate",
    dict(w=W, d=D, h=drw(1.85, "REARD", "4.1 to 5.95 above the desk", 0.2)),
    look=dict(type="plate"),
    dims=dict(corner_r=photo(10.35, "I3415", "follows the corners of the case", 1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0.7, 0], [0, 0.7], [0, 1.2], [0.6, 1.85]], w=320, d=358, r=10.35)],
        base="on the feet",
        c="photo",
        src="REAR+I3415",
        tol=0.3,
    ),
    material="sheet metal",
    colour="#1f1f21",
    finish="black powder coat, satin",
    detail=["A plate as large as the case with a soft edge; 0.6 mm of dark gap stays between it and the walls."],
    refs=[
        ("REAR", "edge of the plate"),
        ("I3415", "rear corner of the plate"),
        ("HERO", "front right corner of the plate"),
        ("REARD", "rear drawing"),
    ],
    build=[
        "Rounded plate 320 x 358 x 1.85, edge rounded.",
        "The underside is not on any picture: leave it plain, with four feet.",
    ],
    unknown=["everything on its underside: screws, vents, label"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(19.8, "REAR", "19.7 and 19.8 wide on the straight photo", 0.4), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [8.6, 0], [9.5, 0.6], [9.9, 2.0], [9.9, 4.1]],
        base="desk",
        c="photo",
        src="REAR+FRONT",
        tol=0.4,
    ),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("REAR", "two feet from behind"), ("FRONT", "two feet from the front"), ("SPEC", "fitted with rubber feet")],
    build=["Turn the outline."],
    unknown=["shape seen from below", "how it is fixed"],
)

# ---- 5. screws -------------------------------------------------------------------------------------------------------------
CSK = [[1.5, 0], [2.85, 1.3], [2.85, 1.6], [0, 1.6]]
P.part(
    "panel_screw",
    "Black countersunk Torx screw of the top cover and of the faders",
    "screw",
    dict(dia=photo(5.7, "HERO", "head in its countersink", 0.3), h=pub(1.65, "ISO81", "head height M3", 0.1)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=drw(6.35, "TOPD", "outer ring 6.39, the countersink", 0.1),
        torx_point_to_point=pub(2.8, "ISO81", "T10", 0.1),
        sunk_below_cover=est(0.3, "dark ring round the head", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=CSK,
        solids=[
            dict(rz=CSK),
            dict(rz=[[2.6, 0.9], [3.17, 1.85], [3.17, 0.2], [2.6, 0.2], [2.6, 0.9]], colour="#0c0c0d"),
            dict(xy=star(2.8, 2.0), h=2, at=[0, 0, 0.8], cut=True),
        ],
        base="lowest point of the head",
        c="photo",
        src="HERO",
        tol=0.2,
    ),
    standard="screw_countersunk_torx_iso14581",
    material="steel",
    colour="#2e2e30",
    finish="black, satin",
    refs=[
        ("HERO", "close to the faders and in the effects section"),
        ("I3422", "fourteen heads"),
        ("TOPD", "places and rings"),
        ("ISO81", "head sizes"),
    ],
    build=["Turn the head, cut the six-lobed socket 0.8 deep.", "Set it just below the face in a dark countersink."],
)
PANH = [[2.8, 0], [2.8, 1.3], [2.2, 1.9], [1.1, 2.3], [0, 2.4]]
pan = lambda k, tx: [dict(rz=[[r * k, z * k] for r, z in PANH]), dict(xy=star(tx, tx * 0.71), h=3, at=[0, 0, 1.2 * k], cut=True)]
P.part(
    "cover_screw",
    "Bright pan head Torx screw of the top cover and the rear wall",
    "screw",
    dict(dia=photo(5.6, "HERO", "head on the cover; 5.5 on the rear photo", 0.3), h=pub(2.4, "ISO83", "M3 head", 0.1)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO83", "T10", 0.1)),
    profile=dict(kind="revolve", rz=PANH, solids=pan(1, 2.8), base="face it holds", c="pub", src="ISO83", tol=0.2),
    standard="screw_pan_torx_iso14583",
    material="steel, zinc or nickel plated",
    colour="#c9ccd0",
    finish="bright",
    refs=[
        ("HERO", "right edge and rear edge of the cover"),
        ("REAR", "case screws of the rear"),
        ("I3431", "close up"),
        ("ISO83", "head sizes"),
    ],
    build=["Turn the head, cut the socket."],
)
P.part(
    "side_screw",
    "Bright countersunk Torx screw of the front and side walls",
    "screw",
    dict(dia=photo(5.5, "HERO", "head on the front wall", 0.3), h=pub(1.65, "ISO81", "head height M3", 0.1)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(2.8, "ISO81", "T10", 0.1)),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [2.75, 1.3], [2.75, 1.65], [0, 1.65]],
        solids=[
            dict(rz=[[1.5, 0], [2.75, 1.3], [2.75, 1.65], [0, 1.65]]),
            dict(xy=star(2.8, 2.0), h=2, at=[0, 0, 0.85], cut=True),
        ],
        base="lowest point of the head",
        c="photo",
        src="HERO",
        tol=0.2,
    ),
    standard="screw_countersunk_torx_iso14581",
    material="steel, zinc or nickel plated",
    colour="#c9ccd0",
    finish="bright",
    refs=[
        ("HERO", "two on the front, two at the rear end of the right wall"),
        ("I3418", "front, close up"),
        ("I3417", "right wall"),
        ("I3420", "left wall"),
        ("ISO81", "head sizes"),
    ],
    build=["Turn the head, cut the socket, flush with the wall."],
)
RS = [[3.55, 0], [3.6, 0.3], [3.6, 2.6], [3.2, 3.5], [2.4, 3.9], [0, 3.9]]
P.part(
    "rack_screw",
    "Black button head Torx screw for the rack ears",
    "screw",
    dict(dia=photo(7.2, "HERO", "head on the right wall", 0.5), h=photo(4.2, "HERO", "how far it stands out", 0.6)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=pub(3.95, "ISO83", "T20, seen as wide", 0.3)),
    profile=dict(
        kind="revolve",
        rz=RS,
        solids=[dict(rz=RS), dict(xy=star(3.95, 2.85), h=4, at=[0, 0, 2.0], cut=True)],
        base="side wall",
        c="photo",
        src="HERO+G4S",
        tol=0.5,
    ),
    material="steel",
    colour="#19191b",
    finish="black, glossy",
    detail=[
        "Three on each side; they hold the optional rack ears and are left in place without them. The upper bend of the field runs round the front and the middle one."
    ],
    refs=[
        ("HERO", "three on the right wall"),
        ("G4S", "two close up"),
        ("I3417", "three on the right wall"),
        ("I3420", "one on the left wall"),
    ],
    build=["Turn the head with a flat face and a round edge, cut the T20 socket."],
)
P.part(
    "socket_screw",
    "Black pan head Torx screw of the sockets",
    "screw",
    dict(dia=photo(4.5, "REAR", "4.4 to 4.6 on ten heads", 0.3), h=est(1.9, "as the M3 head, scaled to 4.5", 0.3)),
    look=dict(type="screw"),
    dims=dict(torx_point_to_point=est(2.3, "scaled", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[r * 0.8, z * 0.8] for r, z in PANH],
        solids=pan(0.8, 2.3),
        base="wall or cover",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    material="steel",
    colour="#232325",
    finish="black",
    refs=[
        ("REAR", "beside XLR, RCA and digital sockets"),
        ("I3415", "beside the digital sockets"),
        ("TOP", "beside MIC and LINE"),
        ("REARD", "places"),
    ],
    build=["Turn the head, cut the socket."],
)

# ---- 6. knobs --------------------------------------------------------------------------------------------------------------
KS = [
    [6.0, 0],
    [6.2, 0.3],
    [6.15, 0.7],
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
    [7.9, 0.5],
    [7.75, 0.9],
    [7.71, 1.5],
    [7.66, 2.1],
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
FLUTES = (60, 120, 180, 240, 300)


def knob_solids(rz, z0, r_mid, top, r_top, flutes=FLUTES, pointer=True, w=1.6):
    """the turned body, its flutes and the white pointer; z counted from the cover"""
    S = [dict(rz=[[q, round(h + z0, 3)] for q, h in rz])]
    for a in flutes:
        x, y = turn([0, -r_mid - 0.35], a)
        S += [dict(cyl=[w, top], at=[round(x, 3), round(y, 3), z0 + (4.6 if r_mid < 5.5 else 6.4)], cut=True)]
    if not pointer:
        return S
    foot_ = 2.6 if r_mid < 5.5 else 5.0
    up = [(q, h) for q, h in rz if h >= foot_ and q > 1.0]
    tip = [(1.0, up[-1][1] + (top - up[-1][1]) * 0.7)]
    out = [[round(-q - 0.06, 3), round(h + z0 + 0.06, 3)] for q, h in up + tip]
    return S + [dict(side=out + [[round(y + 0.5, 3), round(h - 0.5, 3)] for y, h in out[::-1]], w=1.2, colour=WHITE)]


def knob(id, name, rz, z0, dia, top, r_mid, r_top, refs, pointer=True, motion=None, tol=0.4, **kw):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=dia,
            h=photo(float(top) + float(z0), "HERO", "top above the cover, outline laid on the solved picture", tol),
            top_dia=est(2 * r_top, "outline of the sister knob", 0.4),
        ),
        look=dict(
            type="knob",
            style="knob_pointer fluted soft-touch" if pointer else "encoder fluted soft-touch",
            body_color="#151516",
            cap_color="#1b1b1c",
            **(dict(pointer_color=WHITE) if pointer else {}),
        ),
        dims=dict(
            underside_above_cover=z0,
            body_dia=drw(2 * r_mid, "REARD", "grip, middle", 0.3),
            flute_count=5 if pointer else 6,
            **(dict(pointer_w=drw(1.2, "TOPD", "white line", 0.15)) if pointer else {}),
        ),
        profile=dict(
            kind="revolve",
            rz=[[q, round(h + float(z0), 2)] for q, h in rz],
            solids=knob_solids(
                rz, float(z0), r_mid, float(top), r_top, FLUTES if pointer else (0, 60, 120, 180, 240, 300), pointer
            ),
            base="top cover; the skirt hangs above it",
            c="photo",
            src="HERO+REARD",
            tol=0.3,
        ),
        material="plastic with a soft-touch skin",
        colour="#151516",
        finish="matt soft-touch black, slightly domed top" + (", white pointer let in" if pointer else ", no pointer"),
        motion=motion or dict(kind="rotate", axis="z", range_deg=drw(300, "TOPD", "end marks at 150 degrees each side", 3)),
        refs=refs,
        **kw,
    )


stretch = lambda rz, k: [[r, round(z * k, 3)] for r, z in rz]
knob(
    "knob_small",
    "Tall knob: GAIN, mic EQ, LEVEL, CUE / MIX, MONITOR, TRIM, MIX, BOOTH, EXPRESSION",
    stretch(KS, 0.9636),
    photo(0.2, "HERO+DDJR", "gap under the skirt, 0 to 0.4: outline laid on four knobs", 0.3),
    drw(12.47, "TOPD", "outer ring of the skirt", 0.1),
    photo(
        15.9,
        "HERO+DDJR+REAR",
        "top at 16.1 above the cover on five knobs of the solved photo, three of a sold unit and the straight rear photo (16.3), less the gap; the knob alone is 16.2 on the rear drawing",
        0.3,
    ),
    5.13,
    4.5,
    [
        ("HERO", "BOOTH, TRIM and EXPRESSION close up"),
        ("TOPD", "rings 7.27, 8.87, 10.03, 11.16 and 12.47"),
        ("REARD", "side outline"),
        ("I3433", "CUE / MIX and MONITOR close up"),
        ("I3431", "TRIM close up"),
        ("LINESP", "spare knob with a white line"),
    ],
    detail=[
        "Flared skirt 12.5 wide, grip narrows from 10.5 to 9.9.",
        "Five long round-ended flutes and the let-in white pointer over the top and down the side to the skirt.",
        "On the photos (maker and two sold units) it sits almost on the cover, top at 16.1. The rear drawing shows the same knob 2.1 mm higher, top at 18.3: not pushed home.",
    ],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the white pointer flush: over the top, round the rim, down the side."],
    unknown=["shaft bore"],
)
KLE = stretch(KL, 1.0)
knob(
    "knob_large",
    "Wide knob: channel EQ",
    KLE,
    photo(0.9, "HERO", "gap under the collar", 0.4),
    drw(15.8, "TOPD", "outer ring of the collar on the FILTER knob", 0.15),
    photo(14.5, "HERO", "outline laid on the solved picture", 0.4),
    5.8,
    4.9,
    [
        ("HERO", "EQ knobs close up"),
        ("G4EQ", "EQ knobs close up"),
        ("TOPD", "rings"),
        ("REARD", "side outline"),
        ("I3422", "sold unit"),
    ],
    detail=[
        "Wide collar 15.8 with a soft shoulder, grip 12 narrowing to 11.",
        "An orange ring is printed round it on the cover.",
    ],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut the flutes.", "Set the white pointer."],
    unknown=["shaft bore"],
)
knob(
    "knob_filter",
    "Wide knob: FILTER of the effects units",
    KLE,
    photo(0.3, "HERO", "gap under the collar", 0.4),
    drw(15.8, "TOPD", "outer ring of the collar", 0.1),
    photo(14.5, "HERO", "outline laid on the solved picture", 0.4),
    5.8,
    4.9,
    [
        ("HERO", "both close up"),
        ("I3418", "both close up on the sold unit"),
        ("TOPD", "rings 9.76, 11.4, 12.1, 14.7 and 15.8"),
        ("REARD", "side outline"),
    ],
    same_as="knob_large",
    detail=["The same knob as on the EQ, with a click in the middle (OFF)."],
    mount="push fit on a 6 mm shaft (est)",
    build=["Same knob as knob_large, set 0.6 lower."],
    unknown=["shaft bore"],
)
knob(
    "encoder_knob",
    "Push encoder knob: TIME, SEL / ADJ",
    stretch(KL, 1.03),
    photo(2.0, "HERO", "gap under the collar", 0.4),
    photo(15.8, "HERO", "collar; 15.5 to 16 on the drawing", 0.3),
    photo(14.95, "HERO", "outline laid on the solved picture", 0.4),
    5.8,
    4.9,
    [("HERO", "both close up"), ("DISP", "both below the display"), ("TOPD", "rings"), ("ENCSP", "spare part AJ6379")],
    pointer=False,
    motion=dict(kind="rotate", axis="z", range_deg=360, endless=True, press_mm=est(0.5, "push encoder: TOGGLE VIEW", 0.3)),
    maker_part="AJ6379",
    detail=[
        "Same family as the EQ knob, no pointer, six flutes all round, a shallow round dish in the top.",
        "Turns without end and can be pressed (TOGGLE VIEW).",
    ],
    mount="push fit on a 6 mm shaft (est)",
    build=["Revolve the outline.", "Cut six flutes.", "Dish the top 0.3 mm deep over 7 mm."],
    unknown=["shaft bore"],
)
WZ = photo(2.6, "HERO", "gap under the skirt; 2.85 on the rear drawing", 0.4)
WT = photo(20.5, "HERO", "top above the cover, laid on the solved picture", 0.5)
wz, wt = float(WZ), float(WT)
WD = [
    [10.0, wz],
    [10.5, wz + 0.4],
    [10.5, wz + 1.6],
    [10.28, wz + 5.5],
    [9.6, wt - 2.0],
    [9.35, wt - 0.8],
    [9.0, wt - 0.15],
    [8.8, wt],
    [0, wt],
]
P.part(
    "knob_wetdry",
    "Big knob: DRY / WET",
    "knob",
    dict(dia=drw(21.0, "TOPD", "outer ring", 0.1), h=WT, top_dia=drw(18.5, "TOPD", "inner ring", 0.15)),
    look=dict(type="knob", style="knob_large ribbed", body_color="#141415", cap_color="#1a1a1b", pointer_color=WHITE),
    dims=dict(
        underside_above_cover=WZ,
        pointer_w=drw(1.0, "TOPD", "white line", 0.15),
        rib_count=est(36, "fine ribs seen on the close-up", 8),
        rib_depth=est(0.15, "very flat ribs", 0.1),
    ),
    profile=dict(
        kind="revolve",
        rz=WD,
        solids=[dict(rz=WD)]
        + [
            dict(
                box=[0.35, 0.5, wt - wz - 5.0],
                at=[round(10.42 * math.sin(math.radians(a + 5)), 3), round(-10.42 * math.cos(math.radians(a + 5)), 3), wz + 2.0],
                turn=a + 5,
                cut=True,
            )
            for a in range(0, 360, 10)
        ]
        + [
            dict(box=[1.0, 9.2, 0.2], at=[0, -4.7, wt - 0.1], colour=WHITE),
            dict(
                pts=[[-0.5, 0], [0.5, 0], [0.5, wt - wz - 1.6], [-0.5, wt - wz - 1.6]],
                d=0.5,
                at=[0, -9.95, wz + 1.0],
                colour=WHITE,
            ),
        ],
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.4,
    ),
    material="plastic with a soft-touch skin",
    colour="#141415",
    finish="matt black, flat top with a soft edge, sides with fine flat ribs, thin white line from the middle over the edge and down the side",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOPD", "end marks at 150 degrees each side", 3)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("HERO", "both close up"),
        ("I3418", "ribs and white line close up"),
        ("TOPD", "rings 18.5 and 21.0"),
        ("REARD", "side outline"),
        ("FXSP", "spare effects knob"),
    ],
    build=["Revolve the outline.", "Cut the fine ribs from the skirt to below the top edge.", "Set the thin white line."],
    unknown=["exact number of ribs", "shaft bore"],
)
LOB = [
    [
        round((5.1 + 0.36 * math.cos(math.radians(10 * a))) * math.sin(math.radians(a)), 3),
        round(-(5.1 + 0.36 * math.cos(math.radians(10 * a))) * math.cos(math.radians(a)), 3),
    ]
    for a in range(0, 360, 4)
]
SELZ, SELT = photo(0.9, "HERO", "underside", 0.4), photo(
    16.6, "HERO", "highest point of the dome; the same on the straight rear photo", 0.4
)
P.part(
    "knob_selector",
    "Chrome input selector knob",
    "knob",
    dict(dia=drw(10.9, "TOPD", "over the ribs", 0.2), h=SELT, top_dia=est(9.6, "smooth cap above the ribs", 0.5)),
    look=dict(type="rotary_switch", style="chrome fluted", body_color=CHROME, cap_color=CHROME, metal=True),
    dims=dict(
        rib_count=drw(10, "TOPD", "bumps round the outline", 1),
        dome_h=photo(
            1.2, "REAR", "low dome above the ribs; the higher outline on the rear drawing is the TRIM knob behind it", 0.4
        ),
        foot_ring_h=photo(1.5, "HERO", "smooth ring at the bottom", 0.4),
        underside_above_cover=SELZ,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.6, 0.9], [5.2, 1.1], [5.3, 1.7], [5.2, 2.4], [0, 2.4]]),
            dict(xy=LOB, h=13.1, at=[0, 0, 2.3]),
            dict(rz=[[0, 15.2], [5.3, 15.2], [5.2, 15.6], [4.8, 16.0], [3.9, 16.3], [2.5, 16.5], [0, 16.6]]),
        ],
        base="top cover",
        c="photo",
        src="HERO+REARD",
        tol=0.4,
    ),
    material="chrome-plated plastic",
    colour=CHROME,
    finish="mirror chrome",
    motion=dict(kind="rotate", axis="z", positions=4, step_deg=est(30, "usual rotary switch; four printed lines lead to it", 5)),
    refs=[
        ("HERO", "one close up"),
        ("I3431", "four close up"),
        ("TOP", "four from above"),
        ("TOPD", "outline from above"),
        ("YA2", "used unit"),
    ],
    detail=[
        "Ten rounded ribs run up to a smooth low dome; a smooth ring closes the foot.",
        "The drawing shows a small pointer nose at the foot toward the printed lines; it is not visible on the photos.",
    ],
    build=["Outline with ten lobes, 13.1 high.", "Dome on top, ring at the foot, all mirror chrome."],
    unknown=["pointer nose on the drawing", "switch angle"],
)

# ---- 7. switches and keys ---------------------------------------------------------------------------------------------------
lean = 13
sx, cz = math.sin(math.radians(lean)), math.cos(math.radians(lean))
lever = lambda z0, L, d0, d1: [
    dict(cyl=[d0, L * 0.55], at=[0, 0, z0], axis=[-sx, 0, cz], metal=True),
    dict(
        rz=[
            [0, 0],
            [d0 / 2, 0],
            [d1 / 2, L - 2.2],
            [d1 / 2 + 0.2, L - 1.8],
            [d1 / 2 + 0.2, L - 0.6],
            [d1 / 2 - 0.3, L],
            [0, L + 0.1],
        ],
        at=[0, 0, z0],
        axis=[-sx, 0, cz],
        metal=True,
    ),
]
P.part(
    "toggle_large",
    "Toggle switch X / MIX / Y with a tall smooth bushing",
    "switch",
    dict(
        dia=drw(6.34, "TOPD", "outer ring of the bushing", 0.1),
        h=photo(11.4, "HERO+I3422+DDJR+G4F", "tip of the lever above the cover, the same on four pictures", 0.4),
    ),
    look=dict(type="switch", style="toggle metal", lever_color=CHROME),
    dims=dict(
        opening_dia=est(6.6, "just wider than the bushing", 0.2),
        bushing_h=photo(5.4, "HERO+I3422+DDJR+G4F", "bushing above the cover, the same on four pictures", 0.3),
        bushing_bore=drw(3.99, "TOPD", "middle ring", 0.15),
        lever_dia=drw(2.56, "TOPD", "inner ring", 0.15),
        lever_lean_deg=photo(13, "HERO", "in the X place", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[2.0, -3], [3.17, -3], [3.17, 5.1], [2.95, 5.4], [2.15, 5.4], [2.0, 5.2], [2.0, -3]],
                colour=NICKEL,
                metal=True,
            )
        ]
        + lever(2.0, 9.6, 2.2, 1.9),
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.4,
    ),
    material="nickel-plated brass",
    colour=CHROME,
    finish="bright nickel",
    motion=dict(kind="tilt", axis="y", tilt_deg=photo(13, "HERO", "each side of upright", 4), positions=3),
    refs=[
        ("HERO", "one close up"),
        ("TOPD", "rings 2.56, 3.99 and 6.34"),
        ("I3422", "four close up"),
        ("I3439", "four from above"),
        ("I3417", "from the side"),
    ],
    detail=["Drawn in the X place, as on the maker's photo; upright = MIX, to the right = Y."],
    build=["Smooth tube with a wide bore.", "Round lever with a small thicker tip, leaning inside the bore."],
)
P.part(
    "toggle_small",
    "Small toggle switch ANA / USB / DIG",
    "switch",
    dict(dia=drw(4.86, "TOPD", "outer ring of the bushing", 0.1), h=photo(7.2, "HERO", "tip of the lever above the cover", 0.5)),
    look=dict(type="switch", style="toggle metal small", lever_color=CHROME),
    dims=dict(
        opening_dia=est(5.2, "just wider than the bushing", 0.2),
        bushing_h=photo(1.3, "HERO", "bushing above the cover", 0.3),
        lever_dia=drw(1.9, "TOPD", "lever ring 2.5 with its tip", 0.3),
        lever_lean_deg=photo(13, "HERO", "in the ANA place", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.6, -3], [2.43, -3], [2.43, 1.0], [2.2, 1.3], [1.75, 1.3], [1.6, 1.1], [1.6, -3]], colour=NICKEL, metal=True
            )
        ]
        + lever(-0.4, 7.7, 1.7, 1.5),
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.4,
    ),
    material="nickel-plated brass",
    colour=CHROME,
    finish="bright nickel",
    motion=dict(kind="tilt", axis="y", tilt_deg=photo(13, "HERO", "each side of upright", 4), positions=3),
    refs=[("HERO", "one close up"), ("I3431", "four close up"), ("TOPD", "rings"), ("TOP", "four from above")],
    detail=["Drawn in the ANA place, as on the maker's photo; upright = USB, to the right = DIG."],
    build=["Low ring, thin lever with a small thicker tip."],
)
KEYH = photo(1.2, "HERO", "highest line of the arched key above the cover", 0.4)
WIN = [[-5.1, -3.0], [4.4, -3.0], [4.4, 1.55], [1.6, 1.55], [0.7, 2.75], [-5.1, 2.75]]


def key(id, name, light, glow, words, light_words, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(13.98, "TOPD", "inner outline", 0.15),
            d=drw(9.85, "TOPD", "inner outline", 0.15),
            h=KEYH,
            corner_r=drw(1.2, "TOPD", "inner outline", 0.3),
        ),
        look=dict(type="button", style="chrome framed key", light=light, off_color="#8b8d92"),
        dims=dict(
            opening_w=drw(14.95, "TOPD", "outer outline", 0.15),
            opening_d=drw(11.05, "TOPD", "outer outline", 0.15),
            opening_corner_r=drw(1.8, "TOPD", "outer outline", 0.3),
            window_w=photo(9.5, "TOP", "grey window", 0.3),
            window_d=photo(5.75, "TOP", "grey window, left part", 0.3),
            window_step=photo(1.2, "TOP", "the right part of its lower edge is higher", 0.3),
            arch=photo(0.6, "HERO", "the top is arched from front to rear", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0.2, -2.5], [0, 0], [0, 0.2], [0.35, 0.55]], w=13.98, d=9.85, r=1.2, metal=True, colour=CHROME),
                dict(
                    side=[[-4.6, 0.3], [4.6, 0.3], [4.3, 0.65], [2.6, 1.0], [0, 1.15], [-2.6, 1.0], [-4.3, 0.65]],
                    w=13.2,
                    round=0.3,
                    metal=True,
                    colour=CHROME,
                ),
                dict(xy=WIN, h=1.2, at=[0, 0, 0.0], colour=light, glow=glow),
            ],
            base="top cover",
            c="photo",
            src="HERO+TOP+TOPD",
            tol=0.3,
        ),
        material="chrome-plated plastic with a milky window under clear plastic",
        colour=CHROME,
        finish="mirror chrome frame, smooth window",
        light=dict(colour=light, where=light_words),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
        refs=refs,
        detail=[
            "The window is a rectangle whose lower right part is cut 1.2 mm higher, with a short slope between.",
            "Unlit the window is grey (#8b8d92).",
            "The chrome mirrors its surroundings: on dark photos the frame looks black.",
        ],
        build=[
            "Low rounded block, arched from front to rear, in mirror chrome.",
            "Window as an even glowing field, almost flush.",
        ],
        **kw,
    )


key(
    "key_red",
    "Lit key, red to orange: channel CUE",
    "#ff5a2a",
    1.1,
    ("CUE",),
    "the window glows orange-red, a red shine falls on the frame",
    [
        ("I3439", "four lit in the dark"),
        ("I3422", "four lit"),
        ("I3433", "one lit close up"),
        ("HERO", "unlit, close up"),
        ("TOPD", "outlines"),
        ("UGC", "the switch lights red"),
    ],
)
key(
    "key_on",
    "Lit key, yellow-green: effects ON",
    "#d4f22a",
    1.1,
    ("ON",),
    "the window glows yellow-green",
    [("I3418", "both lit, close up"), ("I3425", "both lit"), ("HERO", "both unlit"), ("TOPD", "outlines")],
    same_as="key_red",
)
key(
    "key_plain",
    "Same key, seen unlit: MIC CUE, CH ON, MIDI SHIFT, MENU",
    "#8b8d92",
    0.0,
    ("CUE", "CH ON", "MIDI SHIFT", "MENU"),
    "colour when lit not seen clearly; the guide says that MENU and CUE light up",
    [("TOP", "four from above"), ("HERO", "MENU close up"), ("G4EQ", "close to the EQ"), ("TOPD", "outlines")],
    same_as="key_red",
    unknown=["light colour of CH ON, MIDI SHIFT and MENU"],
)
OV = [
    [
        round(6.6 * math.copysign(abs(math.cos(math.radians(a))) ** 0.95, math.cos(math.radians(a))), 3),
        round(3.4 * math.sin(math.radians(a)), 3),
    ]
    for a in range(0, 360, 6)
]
ovs = lambda k, z, h, **kw: dict(
    xy=[[round(x * k + (0 if k == 1 else 0), 3), round(y * k, 3)] for x, y in OV], h=h, at=[0, 0, z], **kw
)
P.part(
    "key_oval",
    "Oval chrome effects key: DLY, VRB, RES, MOD, DMG",
    "button",
    dict(
        w=drw(13.2, "TOPD", "inner outline", 0.15),
        d=drw(6.8, "TOPD", "inner outline", 0.15),
        h=photo(1.1, "HERO", "middle of the arched top above the cover", 0.4),
        corner_r=drw(3.4, "TOPD", "ellipse", 0.2),
    ),
    look=dict(type="button", style="chrome oval", light="#d6f53a", off_color="#c9ccd0"),
    dims=dict(
        opening_w=drw(13.9, "TOPD", "outer outline", 0.2),
        opening_d=drw(7.5, "TOPD", "outer outline", 0.2),
        opening_corner_r=drw(3.7, "TOPD", "ellipse", 0.2),
        letter_h=photo(2.7, "TOP", "letters", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            ovs(1, -2.5, 2.7, metal=True),
            ovs(0.97, 0.1, 0.35, metal=True),
            ovs(0.9, 0.4, 0.35, metal=True),
            ovs(0.78, 0.7, 0.25, metal=True),
            ovs(0.6, 0.9, 0.2, metal=True),
        ],
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.4,
    ),
    material="chrome-plated plastic, letters see-through",
    colour=CHROME,
    finish="mirror chrome",
    light=dict(colour="#d6f53a", where="the letters glow yellow-green; unlit they are dark grey"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
    refs=[
        ("HERO", "ten close up"),
        ("I3424", "one lit"),
        ("I3439", "ten in the dark"),
        ("TOP", "ten from above"),
        ("TOPD", "outlines"),
    ],
    detail=["The top is a smooth pillow, so its lower edge shows a bright line."],
    build=["Ellipse 13.2 x 6.8 with a softly domed top.", "Letters 2.7 high, flush, dark grey or glowing."],
    unknown=["exact height of the dome"],
)
P.part(
    "key_select",
    "Chrome bar key: SELECT",
    "button",
    dict(
        w=drw(13.2, "TOPD", "inner outline", 0.15),
        d=drw(3.1, "TOPD", "inner outline", 0.15),
        h=photo(0.9, "HERO", "arched top above the cover", 0.4),
        corner_r=drw(0.9, "TOPD", "inner outline", 0.3),
    ),
    look=dict(type="button", style="chrome bar", off_color="#c9ccd0"),
    dims=dict(
        opening_w=drw(13.9, "TOPD", "outer outline", 0.2),
        opening_d=drw(4.3, "TOPD", "outer outline", 0.2),
        opening_corner_r=drw(1.3, "TOPD", "outer outline", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.1, -2.5], [0, 0], [0.1, 0.3], [0.5, 0.7], [1.0, 0.9]], w=13.2, d=3.1, r=0.9, metal=True, colour=CHROME)
        ],
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.3,
    ),
    material="chrome-plated plastic",
    colour=CHROME,
    finish="mirror chrome",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a tact switch", 0.3)),
    refs=[("HERO", "one close up"), ("I3422", "one close up"), ("TOP", "both from above"), ("TOPD", "outlines")],
    build=["Narrow bar with rounded long edges."],
)
P.part(
    "push_button",
    "Black push button MIC / LINE",
    "button",
    dict(dia=drw(6.0, "TOPD", "inner ring", 0.2), h=photo(4.6, "HERO", "top above the cover, button out", 0.6)),
    look=dict(type="button", style="round black push", off_color="#1c1c1e"),
    dims=dict(opening_dia=drw(7.26, "TOPD", "outer ring", 0.15)),
    profile=dict(
        kind="revolve",
        rz=[[0, -3], [3.3, -3], [3.3, 0.6], [3.05, 0.9], [3.0, 4.2], [2.7, 4.6], [0, 4.45]],
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    motion=dict(kind="press", axis="z", travel_mm=est(2.5, "latching push switch, out = MIC, in = LINE by its signs", 0.8)),
    refs=[("HERO", "beside the MIC socket"), ("TOP", "from above"), ("YA1", "used unit"), ("TOPD", "rings")],
    build=["Round cap with a small collar at its foot."],
    unknown=["exact height"],
)

# ---- 8. LEDs and display ----------------------------------------------------------------------------------------------------
LEDH = photo(1.0, "HERO", "flat top above the cover", 0.3)


def led(id, name, colour, refs, **kw):
    P.part(
        id,
        name,
        "led",
        dict(dia=drw(3.0, "TOPD", "ring 3.24 with its line", 0.15), h=LEDH),
        look=dict(type="led", light=colour),
        dims=dict(opening_dia=drw(3.3, "TOPD", "hole", 0.1)),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, -2], [1.5, -2], [1.5, 0.6], [1.3, 0.9], [0, 0.95]], colour=colour, glow=0.9)],
            base="top cover",
            c="photo",
            src="HERO",
            tol=0.3,
        ),
        light=dict(colour=colour, where="whole lens"),
        material="clear epoxy",
        colour="#6f7174",
        finish="clear, grey when off",
        refs=refs,
        detail=["3 mm LED with a nearly flat top."],
        build=["Short clear cylinder with a soft edge."],
        **kw,
    )


led(
    "led_green",
    "LED, green",
    "#c8f03c",
    [
        ("HERO", "meters and FILTER, lit"),
        ("I3431", "input selectors, lit and unlit"),
        ("I3439", "lowest LED of the meters"),
        ("TOPD", "rings"),
    ],
)
led(
    "led_red",
    "LED, red: PK",
    "#ff2d1f",
    [("I3439", "peak LEDs lit"), ("I3435", "peak LEDs lit"), ("HERO", "unlit beside TRIM"), ("TOPD", "rings")],
    same_as="led_green",
)
led(
    "led_blue",
    "LED, blue",
    "#4a6bff",
    [("I3439", "channel meters lit"), ("HERO", "main meter lit"), ("I3435", "main meter lit"), ("TOPD", "rings")],
    same_as="led_green",
)
P.part(
    "display",
    "Display with a dark window",
    "display",
    dict(
        w=drw(63.26, "TOPD", "window", 0.15),
        d=drw(32.31, "TOPD", "window", 0.15),
        h=est(0.5, "thickness of the visible glass", 0.3),
    ),
    look=dict(type="display", style="amber graphic", light="#ffb629"),
    dims=dict(
        opening_w=drw(63.26, "TOPD", "window", 0.15),
        opening_d=drw(32.31, "TOPD", "window", 0.15),
        opening_corner_r=drw(2.0, "TOPD", "corners", 0.3),
        glass_below_cover=photo(1.8, "HERO", "bright edge of the opening at the rear side", 0.5),
        picture_w=photo(59.5, "DISP", "lit area", 1.0),
        picture_d=photo(29.5, "DISP", "lit area", 1.0),
        pixels="about 128 x 64 (counted roughly on the close-up)",
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[63.2, 32.2, 0.5], r=1.9, colour="#3c3b39"),
            dict(box=[59.5, 29.5, 0.05], at=[0, 0, 0.5], colour="#2a2622"),
        ]
        + [dict(box=[59.5, 0.4, 0.05], at=[0, y, 0.55], colour="#ffb629", glow=1.0) for y in (-14.6, 0.4, 9.2, 14.6)]
        + [dict(box=[0.4, 29.5, 0.05], at=[x, 0, 0.55], colour="#ffb629", glow=1.0) for x in (-29.6, 0, 29.6)],
        base="glass",
        c="photo",
        src="HERO+DISP",
        tol=0.5,
    ),
    light=dict(colour="#ffb629", where="amber dots; menus show a filled amber title bar with dark letters"),
    material="glass over an amber (OLED) dot display",
    colour="#3c3b39",
    finish="glossy, dark grey when off",
    refs=[
        ("DISP", "EQ page close up"),
        ("DISP2", "crossfader page close up"),
        ("HERO", "both halves with tempo, edge of the opening"),
        ("I3424", "effects list"),
        ("TOPD", "window"),
    ],
    detail=[
        "Two halves: left FX-X, right FX-Y. Each shows a title line, the tempo in large figures, a beat field and a parameter line, divided by thin amber lines.",
        "On setup pages the picture runs over the whole width.",
    ],
    build=["Dark glass 1.8 mm below the cover.", "Put the page as a picture on an emissive plane 59.5 x 29.5."],
    unknown=["exact number of dots"],
)

# ---- 9. faders -------------------------------------------------------------------------------------------------------------
GAPC, CAPT = drw(1.0, "REARD", "underside of the crossfader cap above the cover", 0.3), drw(
    15.9, "REARD", "orange line above the cover; 15.4 on the solved picture", 0.5
)
CAPN = [
    [-4.75, 1.0],
    [4.75, 1.0],
    [4.7, 1.8],
    [4.45, 5.0],
    [4.1, 9.0],
    [3.75, 12.5],
    [3.5, 14.4],
    [3.0, 15.4],
    [2.2, 15.8],
    [1.0, 15.9],
    [-1.0, 15.9],
    [-2.2, 15.8],
    [-3.0, 15.4],
    [-3.5, 14.4],
    [-3.75, 12.5],
    [-4.1, 9.0],
    [-4.45, 5.0],
    [-4.7, 1.8],
]
CAPW = [
    [-10.17, 1.0],
    [10.17, 1.0],
    [10.12, 2.0],
    [9.75, 7.0],
    [9.25, 13.0],
    [9.0, 14.6],
    [8.3, 15.6],
    [7.2, 15.9],
    [-7.2, 15.9],
    [-8.3, 15.6],
    [-9.0, 14.6],
    [-9.25, 13.0],
    [-9.75, 7.0],
    [-10.12, 2.0],
]
swap = lambda S: [dict(q, turn=90) for q in S]
# the body both outlines share is cut out of a block; the orange line is a thin slice of the wide outline, a hair larger
WO = [[round(x * 1.008, 3), round(z + (0.08 if z > 10 else 0), 3)] for x, z in CAPW]
capS = [
    dict(pts=CAPW, d=9.5, within=dict(pts=[[y, z] for y, z in CAPN], d=30, turn=90), round=0.5),
    dict(pts=WO, d=1.0, colour="#ff6a1f"),
    dict(box=[1.2, 5.0, 5.2], at=[0, 0, -3.4], colour="#cfd2d5", metal=True),
]
CR = [
    ("HERO", "channel caps close up"),
    ("I3422", "five caps"),
    ("I3433", "caps close up"),
    ("TOPD", "from above"),
    ("REARD", "crossfader cap from behind"),
    ("CAPSP", "spare part AJ9174 of the sister Xone:DB4"),
]
CD = [
    "Slim cap: both long faces are slightly hollow, all edges rounded.",
    "The orange line runs over the top and down both short ends.",
    "The maker's sign of small raised dots is moulded into one long face: the one toward the player on the channels. Leave it blank.",
]
P.part(
    "fader_cap",
    "Fader cap with an orange line, channels",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.35, "TOPD", "x 57.9 to 78.3", 0.2),
            d=drw(9.5, "TOPD", "ends; 9.0 in the hollow middle", 0.2),
            h=CAPT,
            color="#141415",
            finish="satin",
            line=True,
            line_color="#ff6a1f",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=GAPC,
        top_w=photo(17.9, "HERO", "near the top", 0.5),
        top_d=drw(6.9, "REARD", "near the top", 0.3),
        waist_d=drw(9.0, "TOPD", "hollow middle of the long faces", 0.2),
        line_w=photo(1.0, "HERO", "orange line", 0.2),
        line_groove_w=drw(0.95, "TOPD", "two lines in the middle", 0.2),
    ),
    profile=dict(
        kind="solids", solids=capS, base="top cover; the cap hangs 1 mm above it", c="photo", src="HERO+REARD+TOPD", tol=0.4
    ),
    material="plastic with a soft-touch skin, orange inlay",
    colour="#141415",
    finish="satin black, orange line",
    motion=dict(kind="slide", travel_mm=drw(60.96, "TOPD", "first to last tick of the scale", 0.3)),
    detail=CD,
    refs=CR,
    build=[
        "Loft from the 20.35 x 9.5 foot to the 17.9 x 6.9 top.",
        "Hollow both long faces by 0.25 mm.",
        "Orange line 1.0 wide, flush, along the middle over the top and down both ends.",
    ],
    unknown=["stem under the cap"],
    standard=None,
    maker_part=None,
)
P.part(
    "xfader_cap",
    "Fader cap with an orange line, crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(9.5, "TOPD", "x 130.8 to 140.3, across the travel line", 0.2),
            d=drw(20.35, "TOPD", "y 331.7 to 351.7", 0.3),
            h=CAPT,
            color="#141415",
            finish="satin",
            line=True,
            line_color="#ff6a1f",
        )
    ),
    look=dict(type="crossfader"),
    dims=dict(base_above_panel=GAPC),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=CAPW, d=9.5, turn=90, within=dict(pts=CAPN, d=30), round=0.5),
            dict(pts=WO, d=1.0, turn=90, colour="#ff6a1f"),
            dict(box=[5.0, 1.2, 5.2], at=[0, 0, -3.4], colour="#cfd2d5", metal=True),
        ],
        base="top cover; the cap hangs 1 mm above it",
        c="photo",
        src="HERO+REARD+TOPD",
        tol=0.4,
    ),
    material="plastic with a soft-touch skin, orange inlay",
    colour="#141415",
    finish="satin black, orange line",
    motion=dict(kind="slide", axis="x", travel_mm=est(45, "slot 58 long, screws 64.9 apart", 3)),
    detail=CD + ["Drawn as it stands on the mixer: long side toward the player. The moulded sign looks to the left."],
    refs=CR,
    same_as="fader_cap",
    build=["The same cap as fader_cap, turned 90 degrees."],
    unknown=["stem under the cap"],
)
P.part(
    "channel_fader",
    "Channel fader below the cover, seen through its slot",
    "other",
    dict(
        w=est(8.0, "slim steel slide pot of this class", 1.5),
        d=est(88, "screws 79.9 apart plus the ends", 3),
        h=est(10, "body of a slim slide pot", 3),
    ),
    look=dict(type="fader"),
    dims=dict(screw_spacing=drw(79.93, "TOPD", "y 237.93 to 317.86", 0.15), travel=drw(60.96, "TOPD", "scale length", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[8, 88, 7], at=[0, 0, -10.5], colour="#1a1a1b")],
        base="top cover",
        c="est",
        src="TOPD",
        tol=2,
    ),
    standard="fader_alps_rs6011_60",
    material="steel body",
    colour="#1a1a1b",
    finish="dark in the slot; a bright metal stem shows beside the cap",
    refs=[("I3422", "slots and stems"), ("HERO", "bright stem under the caps"), ("RS60", "same class of slide pot")],
    build=["Dark body 3.5 mm below the slot.", "Bright metal stem under the cap."],
    unknown=["maker and type", "size of the hidden body"],
)
P.part(
    "xfader_body",
    "Crossfader below the cover, seen through its slot",
    "other",
    dict(w=est(75, "screws 64.9 apart plus the ends", 5), d=est(13, "slim crossfader", 4), h=est(30, "hidden", 15)),
    look=dict(type="fader"),
    dims=dict(screw_spacing=drw(64.93, "TOPD", "x 103.07 to 168.0", 0.15)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[75, 13, 26], at=[0, 0, -30], colour="#151516")],
        base="top cover",
        c="est",
        src="TOPD",
        tol=5,
    ),
    material="unknown",
    colour="#151516",
    finish="dark in the slot",
    refs=[("I3422", "slot and stem"), ("TOPD", "screws and slot"), ("PROX", "a Pro X-Fade crossfader is offered as an option")],
    build=["Dark body below the slot."],
    unknown=["maker and type", "size of the hidden body"],
)

# ---- 10. sockets on the top ----------------------------------------------------------------------------------------------------
P.part(
    "xlr_female",
    "XLR female socket MIC, black plastic",
    "socket",
    dict(
        dia=drw(21.4, "TOPD", "outer ring of the collar; 22.4 with the cut-out", 0.2),
        h=drw(0.8, "REARD", "edge above the cover", 0.3),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        opening_dia=drw(22.4, "TOPD", "outermost ring", 0.15),
        bore_dia=drw(19.6, "TOPD", "inside of the collar", 0.2),
        insert_dia=photo(15.2, "TOP", "grey insert; 15.7 on the drawing", 0.3),
        pin_hole_dia=photo(2.7, "TOP", "three holes", 0.3),
        pin_radius=drw(4.0, "TOPD", "middle of the holes", 0.15),
        insert_below_top=est(1.0, "insert just below the collar", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[9.8, -10], [11.1, -10], [11.1, -0.2], [10.7, -0.2], [10.7, 0.5], [10.4, 0.8], [9.8, 0.8], [9.8, -10]],
                colour="#19191a",
            ),
            dict(cyl=[19.8, 0.6], at=[0, 0, -10], colour="#0c0c0d"),
            dict(cyl=[15.2, 9.2], at=[0, 0, -10], bevel=0.3, colour="#3b3c3f"),
            *[dict(cyl=[2.7, 12], at=[x, y, -9], cut=True) for x, y in ((-4, 0), (4, 0), (0, -4))],
            dict(box=[6.6, 4.0, 2.2], at=[0, 9.3, -1.6], r=0.6, colour="#1d1d1f"),
        ],
        base="top cover",
        c="photo",
        src="TOP+TOPD",
        tol=0.4,
    ),
    standard="xlr_female_pcb_neutrik_a",
    material="black plastic, dark grey insert",
    colour="#19191a",
    finish="satin",
    refs=[("TOPD", "rings and holes"), ("TOP", "from above"), ("YA1", "used unit"), ("NTKM", "A series")],
    detail=["Release tab at the edge toward the player.", "The connector maker's name on the insert is left out."],
    build=["Collar ring, insert with three holes, release tab."],
    unknown=["depth of the insert"],
)
RT = [[2.95, 5.3], [3.3, 5.6], [3.75, 5.6], [4.1, 5.2], [4.1, -1.5], [2.95, -1.5], [2.95, 5.3]]


def rca(id, name, metal_c, inner, h, refs, **kw):
    k = float(h) - 5.6
    rz = [[r, round(z + k, 2) if z > 0 else z] for r, z in RT]
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=drw(10.85, "REARD", "outer ring of the black collar", 0.2),
            **({"h": h} if id == "rca_nickel_top" else {"protrude": h}),
        ),
        look=dict(type="socket", style="rca"),
        dims=dict(
            opening_dia=drw(11.0, "TOPD", "outermost ring", 0.2),
            barrel_dia=drw(8.2, "REARD", "sleeve", 0.1),
            rim_inner_dia=drw(5.9, "REARD", "front ring inside, 6.2 with its edge", 0.3),
            pin_hole_dia=drw(3.4, "REARD", "dark hole", 0.2),
            pitch=drw(13.95, "REARD", "one to the next", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=ring(4.1, 5.42, -1.5, 0.1), colour="#101011"),
                dict(rz=rz, colour=metal_c, metal=True),
                dict(rz=ring(1.7, 2.95, -1.5, float(h) - 1.0), colour=inner),
                dict(cyl=[3.5, 0.3], at=[0, 0, -1.8], colour="#060606"),
            ],
            base="wall or cover",
            c="drw",
            src="REARD+TOPD",
            tol=0.3,
        ),
        standard="rca_jack_pcb",
        finish="polished",
        refs=refs,
        build=[
            "Black collar flush with the face.",
            f"Metal sleeve 8.2 wide, {float(h):.1f} high, rounded front ring.",
            "Plastic insulator inside with a 3.4 mm hole.",
        ],
        **kw,
    )


RH = drw(6.1, "TOPD", "sockets behind the rear edge of the top drawing", 0.3)
rca(
    "rca_nickel_top",
    "RCA socket LINE on the top, nickel",
    NICKEL,
    "#141415",
    drw(5.6, "REARD", "above the top face on the rear drawing", 0.3),
    [("HERO", "both close up"), ("TOPD", "rings"), ("REARD", "side outline"), ("YA1", "used unit")],
    material="nickel-plated sleeve, black insulator",
    colour=NICKEL,
)
rca(
    "rca_red",
    "RCA socket, gold with a red insulator: right",
    GOLD,
    "#d8322a",
    RH,
    [("REAR", "five from behind"), ("I3414", "sold unit"), ("REARD", "rings"), ("TOPD", "how far they stand out")],
    material="gold-plated sleeve, red insulator, black collar",
    colour=GOLD + " sleeve, #d8322a insulator",
)
rca(
    "rca_white",
    "RCA socket, gold with a white insulator: left",
    GOLD,
    "#efeee8",
    RH,
    [("REAR", "five from behind"), ("I3415", "two close up"), ("REARD", "rings"), ("TOPD", "how far they stand out")],
    same_as="rca_red",
    material="gold-plated sleeve, white insulator, black collar",
    colour=GOLD + " sleeve, #efeee8 insulator",
)
rca(
    "rca_nickel_rear",
    "RCA socket DIGITAL IN, nickel",
    NICKEL,
    "#141415",
    drw(5.7, "TOPD", "sockets behind the rear edge of the top drawing", 0.3),
    [("I3415", "both close up"), ("REAR", "from behind"), ("REARD", "rings"), ("TOPD", "how far they stand out")],
    material="nickel-plated sleeve, black insulator",
    colour=NICKEL,
)
rca(
    "rca_gold_black",
    "RCA socket RECORD DIGITAL OUT, gold with a black insulator",
    GOLD,
    "#141415",
    RH,
    [("I3415", "close up"), ("REAR", "from behind"), ("REARD", "rings"), ("TOPD", "how far it stands out")],
    material="gold-plated sleeve, black insulator",
    colour=GOLD,
)
P.part(
    "jack_6_35_top",
    "6.35 mm headphone socket with a hexagon nut",
    "socket",
    dict(
        dia=photo(14.6, "HERO", "black washer under the nut", 0.5),
        h=photo(3.6, "HERO", "front face of the nut above the cover", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        opening_dia=est(11.6, "ring 11.24 on the drawing is the nut bore side", 0.6),
        nut_af=photo(11.9, "HERO+TOP", "across flats", 0.5),
        washer_t=photo(1.0, "HERO", "black ring", 0.4),
        bore_dia=drw(6.34, "TOPD", "inner ring", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[14.6, 1.0], bevel=0.3, colour="#141415"),
            dict(xy=hexagon(11.9, 30), h=2.6, at=[0, 0, 1.0], colour=CHROME, metal=True, round=0.35),
            dict(cyl=[6.4, 14], at=[0, 0, -8], cut=True),
            dict(cyl=[6.6, 0.4], at=[0, 0, -8], colour="#050505"),
        ],
        base="top cover",
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    material="nickel-plated nut, black washer",
    colour=CHROME + " nut, #141415 washer",
    finish="bright nickel",
    refs=[("HERO", "close up"), ("I3433", "close up"), ("TOP", "from above"), ("TOPD", "rings 6.34, 7.78 and 11.24")],
    build=["Black washer 14.6 x 1.", "Hexagon nut 11.9 mm, bore 6.4."],
)
P.part(
    "jack_3_5_top",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=drw(6.25, "TOPD", "outer ring", 0.2), h=photo(0.7, "HERO", "short nose above the cover", 0.4)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=drw(6.4, "TOPD", "outer ring", 0.2), bore_dia=drw(3.5, "TOPD", "inner ring", 0.15)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.75, -4], [3.1, -4], [3.1, 0.4], [2.8, 0.7], [2.3, 0.7], [1.75, 0.2], [1.75, -4]], colour=NICKEL, metal=True
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -4], colour="#050505"),
        ],
        base="top cover",
        c="photo",
        src="HERO+TOPD",
        tol=0.3,
    ),
    standard="jack_3_5_thread_lumberg_1503_09",
    material="nickel-plated bush",
    colour=NICKEL,
    finish="bright nickel",
    refs=[("HERO", "close up"), ("I3433", "close up"), ("TOPD", "rings"), ("TOP", "from above")],
    build=["Smooth ring with a funnel, no nut."],
)

# ---- 11. rear pieces -----------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR male output, black",
    "socket",
    dict(
        dia=drw(21.3, "REARD", "collar; 22.4 with the cut-out", 0.2),
        protrude=drw(0.8, "TOPD", "behind the rear edge of the top drawing", 0.2),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        recess_dia=drw(22.4, "REARD", "cut-out", 0.15),
        bore_dia=drw(16.7, "REARD", "inside of the collar", 0.2),
        pin_dia=pub(2.4, "NTKM", "scaled on the drawing", 0.2),
        pin_radius=photo(4.05, "REAR", "middle of the pins", 0.1),
        screw_dx=drw(19.8, "REARD", "between its two screws, both ways", 0.1),
        floor_depth=est(13, "usual cup depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.35, 0.8], [10.3, 0.8], [10.65, 0.5], [10.65, -14], [8.35, -14], [8.35, 0.8]], colour="#232325"),
            dict(cyl=[17.2, 1.0], at=[0, 0, -13], colour="#141415"),
        ]
        + [
            dict(cyl=[2.4, 11], at=[x, y, -12.5], bevel=0.7, colour=GOLD, metal=True)
            for x, y in ((-4.05, 0), (4.05, 0), (0, 4.05))
        ],
        base="rear wall",
        c="photo",
        src="REAR+REARD",
        tol=0.3,
    ),
    standard="xlr_male_pcb_neutrik_a",
    material="black plastic, gold pins",
    colour="#232325",
    finish="satin",
    refs=[("REAR", "both straight on"), ("DDJR", "both from above"), ("REARD", "rings"), ("NTKM", "A series drawing")],
    detail=["Two pins side by side, the third below them; a small key groove at the upper right."],
    build=["Ring collar, cup, three gold pins."],
    unknown=["cup depth"],
)
P.part(
    "jack_6_35_rear",
    "6.35 mm booth output with a hexagon nut and a long bushing",
    "socket",
    dict(dia=photo(12.0, "REAR", "nut over its corners", 0.4), protrude=drw(5.0, "TOPD", "bushing behind the rear edge", 0.2)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_af=drw(10.4, "REARD", "across flats", 0.3),
        nut_t=drw(1.6, "TOPD", "nut", 0.3),
        bushing_dia=drw(8.5, "REARD", "threaded bushing", 0.15),
        bore_dia=drw(6.9, "REARD", "front opening", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexagon(10.4), h=1.6, colour=CHROME, metal=True, round=0.3),
            dict(cyl=[8.5, 3.4], at=[0, 0, 1.6], bevel=0.4, colour=NICKEL, metal=True),
            dict(cyl=[6.6, 14], at=[0, 0, -8], cut=True),
            dict(cyl=[6.8, 0.4], at=[0, 0, -8], colour="#050505"),
        ],
        base="rear wall",
        c="drw",
        src="REARD+TOPD",
        tol=0.3,
    ),
    standard="jack_6_35_nut_bushing",
    material="nickel-plated brass",
    colour=CHROME,
    finish="bright nickel",
    refs=[("REAR", "both straight on"), ("DDJR", "both from above"), ("TOPD", "side outline"), ("REARD", "rings")],
    build=["Hexagon nut 10.4, bushing 8.5, bore 6.6."],
)
P.part(
    "push_switch",
    "Grey push switch LN / PH",
    "switch",
    dict(
        w=drw(6.7, "REARD", "cap", 0.2), hgt=drw(6.7, "REARD", "cap", 0.2), protrude=drw(2.7, "TOPD", "behind the rear edge", 0.3)
    ),
    look=dict(type="switch", style="square push"),
    dims=dict(cutout_w=drw(7.4, "REARD", "opening", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.4, 7.4, 0.05], colour="#0b0b0c"), dict(box=[6.7, 6.7, 2.7], r=0.3, bevel=0.3, colour="#c9cacb")],
        base="rear wall",
        c="photo",
        src="REAR+TOPD",
        tol=0.3,
    ),
    material="light grey plastic",
    colour="#c9cacb",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching push switch", 1.0)),
    refs=[("REAR", "two straight on"), ("DDJR", "two from above"), ("REARD", "places"), ("TOPD", "how far they stand out")],
    detail=["Out = line, in = phono by the two small signs above it."],
    build=["Square cap in a dark opening."],
)
P.part(
    "power_button",
    "Mains push button",
    "button",
    dict(dia=drw(8.8, "REARD", "cap", 0.2), protrude=drw(3.8, "TOPD", "behind the rear edge", 0.6)),
    look=dict(type="button", style="round black push", off_color="#141415"),
    dims=dict(cutout_dia=drw(10.0, "REARD", "opening", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0.02], [5.0, 0.02], [5.0, 0.06], [4.4, 0.06], [4.4, 3.3], [4.0, 3.8], [0, 3.6]],
        base="rear wall",
        c="drw",
        src="REARD+TOPD",
        tol=0.6,
    ),
    material="black plastic",
    colour="#141415",
    finish="glossy",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "latching mains switch", 1.0)),
    refs=[("REAR", "straight on"), ("DDJR", "from above"), ("REARD", "rings 8.8 and 10")],
    build=["Round cap with a soft edge and a slightly hollow face."],
)
P.part(
    "iec_inlet",
    "Mains inlet IEC C14 with a screw flange",
    "socket",
    dict(
        w=drw(30.85, "REARD", "raised frame, x 241.4 to 272.25", 0.3),
        hgt=drw(22.5, "REARD", "raised frame, z 18.8 to 41.3", 0.4),
        protrude=est(1.8, "frame in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        opening_w=drw(23.96, "REARD", "mouth", 0.3),
        opening_h=drw(15.9, "REARD", "mouth", 0.3),
        screw_spacing=drw(39.94, "REARD", "two screws", 0.15),
        blade_w=est(4.0, "standard blades", 0.3),
        depth=est(16, "standard mouth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.6, 1.8]], w=30.85, d=22.5, r=5.0),
            dict(inset=[[0, -16], [0, 5]], w=24.0, d=15.9, r=2.0, cut=True),
            dict(box=[24.0, 15.9, 0.4], at=[0, 0, -12], colour="#060607"),
        ]
        + [
            dict(xy=q, h=13.5, at=[0, 0, -11.7], colour="#19191b")
            for q in ([[-12.1, 8.05], [-12.1, 2.4], [-6.6, 8.05]], [[12.1, 8.05], [6.6, 8.05], [12.1, 2.4]])
        ]
        + [
            dict(box=[1.8 if i < 2 else 1.8, 4.0, 10], at=[x, y, -11.8], colour="#b9babc", metal=True)
            for i, (x, y) in enumerate(((-6.8, -1.6), (6.8, -1.6), (0, 2.2)))
        ],
        base="rear wall",
        c="photo",
        src="REAR+REARD",
        tol=0.5,
    ),
    standard="iec_c14_screw_flange",
    material="black thermoplastic, nickel-plated blades",
    colour="#1b1b1d",
    finish="satin",
    refs=[("REAR", "straight on"), ("DDJR", "from above"), ("REARD", "outline")],
    detail=["The two lower corners of the mouth are cut off at 45 degrees."],
    build=["Rounded frame, deep mouth, three blades."],
    unknown=["how far the frame stands out"],
)
P.part(
    "fuse_holder",
    "Fuse holder with a slotted cap",
    "other",
    dict(dia=drw(13.5, "REARD", "outer ring", 0.2), h=est(2.6, "low collar with the cap inside", 1.0)),
    look=dict(type="fuse"),
    dims=dict(cap_dia=drw(10.0, "REARD", "cap", 0.2), slot_w=photo(1.8, "REAR", "screwdriver slot", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[5.1, 0], [6.75, 0], [6.75, 1.8], [6.2, 2.6], [5.1, 2.6], [5.1, 0]]),
            dict(cyl=[10.0, 2.2], bevel=0.3, colour="#1d1d1f"),
            dict(box=[8.6, 1.8, 3], at=[0, 0, 1.2], cut=True),
            dict(box=[1.6, 2.2, 3], at=[1.9, -5.5, 1.4], cut=True),
            dict(box=[1.6, 2.2, 3], at=[-1.9, 5.5, 1.4], cut=True),
        ],
        base="rear wall",
        c="photo",
        src="REAR+REARD",
        tol=0.6,
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    refs=[
        ("REAR", "straight on"),
        ("DDJR", "from above"),
        ("REARD", "rings 9.1, 10, 12.6 and 13.5"),
        ("SPEC", "T1A L 250 V 20 mm"),
    ],
    build=["Ring collar with a slotted cap inside."],
    unknown=["how far it stands out"],
)
EP = [[3.9, 0], [3.9, 3.0], [7.6, 3.0], [8.05, 3.4], [8.05, 7.6], [7.6, 8.0], [0, 8.0]]
P.part(
    "earth_post",
    "Earth post: knurled thumb screw M4",
    "terminal",
    dict(
        dia=photo(16.0, "REAR", "face 16.3 wide seen a little closer than the wall", 0.3),
        protrude=photo(8.0, "TOP", "behind the rear edge from above, at least 5.5; the DIN screw is 9.5 long", 1.5),
    ),
    look=dict(type="terminal", style="ground_post"),
    dims=dict(collar_dia=pub(8.0, "DIN464", "neck", 0.4), knurl_pitch=est(0.6, "DIN knurl", 0.2)),
    profile=dict(kind="revolve", rz=EP, base="rear wall", c="photo", src="REAR+I3415", tol=1.0),
    standard="ground_terminal_knurled_din464_m4",
    material="steel, zinc or nickel plated",
    colour="#d4d6d8",
    finish="bright face, straight knurl on the rim",
    refs=[
        ("REAR", "straight on"),
        ("I3415", "lower half close up, knurl"),
        ("DDJR", "from above"),
        ("DIN464", "sizes of the type"),
    ],
    build=["Turn the outline.", "Straight knurl round the rim.", "Bright, faintly brushed face."],
    unknown=["exact length"],
)
P.part(
    "rj45",
    "X:LINK socket, RJ45",
    "socket",
    dict(
        w=drw(15.6, "REARD", "metal frame in its opening", 0.5),
        hgt=drw(12.6, "REARD", "metal frame in its opening", 0.5),
        recess=est(0.5, "just behind the wall", 0.4),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        cutout_w=drw(16.8, "REARD", "opening in the wall, x 33.1 to 49.9", 0.2),
        cutout_h=drw(12.9, "REARD", "opening in the wall, z 14.7 to 27.6", 0.2),
        mouth_w=photo(12.6, "REAR", "mouth", 0.4),
        mouth_h=photo(7.3, "REAR", "mouth", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[16.8, 12.9, 0.05], at=[0, 0, 0.0], colour="#0a0a0b"),
            dict(box=[15.6, 12.4, 0.25], at=[0, 0, 0.05], colour="#b9babc", metal=True),
            dict(box=[12.6, 7.3, 0.05], at=[0, -0.6, 0.3], colour="#070708"),
            dict(box=[6.6, 3.0, 0.05], at=[0, 4.4, 0.3], colour="#070708"),
        ]
        + [dict(box=[0.45, 2.0, 0.05], at=[-3.55 + 1.02 * i, -3.0, 0.35], colour=GOLD, metal=True) for i in range(8)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    standard="rj45_8p8c_pcb",
    material="metal shell, black mouth",
    colour="#b9babc",
    finish="dull metal",
    refs=[("REAR", "straight on"), ("I3415", "close up"), ("REARD", "opening")],
    detail=["Drawn flat: the mouth is really about 12 mm deep.", "Contacts at the top, latch groove at the bottom."],
    build=["Opening 16.8 x 12.9, metal shell just behind it, eight gold contacts at the top of the mouth."],
    unknown=["depth behind the wall"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=drw(12.0, "REARD", "metal shell", 0.3),
        hgt=drw(10.9, "REARD", "metal shell", 0.4),
        recess=est(0.5, "just behind the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        cutout_w=drw(12.1, "REARD", "opening, x 13.6 to 25.7", 0.3), cutout_h=drw(12.2, "REARD", "opening, z 15.2 to 27.4", 0.3)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.1, 12.2, 0.05], colour="#0a0a0b"),
            dict(box=[11.6, 10.9, 0.25], at=[0, 0.2, 0.05], colour="#c3c4c6", metal=True),
            dict(
                xy=[[-4.6, 4.5], [-4.6, -2.4], [-2.6, -3.9], [2.6, -3.9], [4.6, -2.4], [4.6, 4.5]],
                h=0.05,
                at=[0, 0, 0.3],
                colour="#070708",
            ),
            dict(box=[5.4, 3.0, 0.2], at=[0, 0.3, 0.35], colour="#4a4b4e"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+I3415",
        tol=0.4,
    ),
    standard="usb_b_pcb",
    material="metal shell, black tongue",
    colour="#c3c4c6",
    finish="dull metal",
    refs=[("I3415", "close up"), ("REAR", "straight on"), ("REARD", "opening")],
    detail=["Drawn flat: the mouth is really about 9 mm deep."],
    build=["Opening 12.1 x 12.2, metal shell, mouth with two cut upper corners, tongue in the middle."],
    unknown=["depth behind the wall"],
)
P.part(
    "lock_slot",
    "Slot for a security lock",
    "grille",
    dict(
        w=drw(7.0, "REARD", "x 294.5 to 301.5", 0.2),
        hgt=drw(2.8, "REARD", "z 62.85 to 65.67", 0.2),
        recess=est(1.5, "goes through the wall", 0.5),
    ),
    look=dict(type="vent", style="slot"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.0, 2.8, 0.05], r=0.8, colour="#050506")],
        base="rear wall",
        c="photo",
        src="REAR+REARD",
        tol=0.2,
    ),
    material="opening in the sheet",
    colour="#050506",
    finish="dark",
    refs=[("REAR", "straight on"), ("REARD", "opening"), ("DDJR", "from above")],
    build=["Cut a rounded slot 7.0 x 2.8 through the rear wall; the thin dark plate only marks it."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(32.0, "REAR", "x 275.9 to 307.8", 0.3),
        hgt=photo(6.6, "REAR", "z 11.2 to 17.8", 0.3),
        protrude=est(0.1, "paper or foil", 0.05),
    ),
    look=dict(type="label"),
    material="white foil",
    colour="#eceef2",
    finish="matt",
    refs=[("REAR", "blank label"), ("DDJR", "with a printed number on a sold unit")],
    build=["Thin white plate; leave it blank."],
)

# ---- 12. places: case and screws --------------------------------------------------------------------------------------------
P.place("base_plate", "base", 160, 179, FOOT)
P.place("case_shell", "body", 160, 179, Z0)
P.place("top_cover", "cover", 160, 179, Hf - 2.1, parent="body")
for n, x in (("l", 1.0), ("r", 319.0)):
    P.place("cover_edge_long", f"cover_edge_{n}", x, 179, Hf - 2.1, rot=90, parent="cover")
for n, y in (("rear", 1.0), ("front", 357.0)):
    P.place("cover_edge_short", f"cover_edge_{n}", 160, y, Hf - 2.1, parent="cover")
for n, x, y in (("rear_l", 40.3, 39), ("rear_r", 280.3, 39), ("front_l", 40.3, 319), ("front_r", 280.3, 319)):
    P.place(
        "foot",
        "foot_" + n,
        photo(x, "REAR+FRONT", "foot seen below the plate, corrected for its distance", 2),
        est(
            y,
            "the spacing of 240 (the same as on the DB4 drawing) puts the rear feet 39 mm in; the front ones are taken alike",
            8,
        ),
        0,
        parent="base",
    )
for i, (x, y) in enumerate(((80.02, 6.75), (239.89, 6.75), (6.62, 80.16), (313.31, 80.16), (6.61, 287.98), (313.31, 287.99))):
    P.place("cover_screw", f"cover_screw_{i + 1}", *at(x, y), Hf, face="top", parent="cover")
PS = [(91.67 + PITCH * c, y) for c in range(3) for y in (116.13, 218.05, 306.97)] + [(225.06, 87.16), (264.0, 151.1)]
for i, (x, y) in enumerate(PS):
    P.place("panel_screw", f"panel_screw_{i + 1}", *at(x, y), Hf - 1.9, face="top", parent="cover")
for c in range(4):
    for n, y in (("rear", 237.93), ("front", 317.86)):
        P.place("panel_screw", f"fader_{c + 1}_screw_{n}", *at(68.09 + PITCH * c, y), Hf - 1.9, face="top", parent="cover")
for n, x in (("l", 103.07), ("r", 168.0)):
    P.place("panel_screw", f"xfader_screw_{n}", *at(x, 341.85), Hf - 1.9, face="top", parent="cover")
for i, (x, y) in enumerate(((13.43, 9.21), (33.21, 29.0), (26.02, 61.07))):
    P.place("socket_screw", f"mic_line_screw_{i + 1}", *at(x, y), Hf, face="top", parent="cover")
for i, (x, z) in enumerate(
    (
        (230.84, 78.66),
        (89.4, 78.67),
        (295.53, 50.09),
        (175.25, 34.01),
        (23.48, 44.02),
        (276.69, 30.14),
        (236.75, 30.14),
        (19.84, 28.72),
    )
):
    q = rat(x, z)
    P.place("cover_screw", f"rear_screw_{i + 1}", q[0], 0, q[1], face="rear", parent="body")
for i, (x, z) in enumerate(
    (
        (277.89, 65.61),
        (258.08, 45.82),
        (247.93, 65.61),
        (228.12, 45.82),
        (216.05, 57.72),
        (156.14, 57.72),
        (128.22, 57.72),
        (100.18, 57.72),
        (72.26, 57.72),
        (83.32, 31.99),
        (52.68, 28.55),
    )
):
    q = rat(x, z)
    P.place("socket_screw", f"rear_socket_screw_{i + 1}", q[0], 0, q[1], face="rear", parent="body")
for i, x in enumerate((79.0, 241.1)):
    P.place(
        "side_screw",
        f"front_screw_{i + 1}",
        photo(x, "HERO", "head on the front wall", 0.4),
        358 - 1.55,
        photo(82.7 + LIFT, "HERO", "head on the front wall", 0.4),
        face="front",
        parent="body",
    )
for s, x in (("l", 1.55), ("r", 320 - 1.55)):
    for i, z in enumerate((77.5, 19.4)):
        P.place(
            "side_screw",
            f"side_screw_{s}{i + 1}",
            x,
            photo(23.9, "HERO", "right wall; the left one mirrored", 1.0),
            photo(z + LIFT, "HERO", "right wall; the left one mirrored", 0.6),
            face={"l": "left", "r": "right"}[s],
            parent="body",
        )
    for i, (y, z) in enumerate(((64.6, 76.4), (181.7, 76.2), (298.1, 74.6))):
        P.place(
            "rack_screw",
            f"rack_screw_{s}{i + 1}",
            0 if s == "l" else 320,
            photo(y, "HERO", "right wall; the left one mirrored", 1.0),
            photo(z + LIFT, "HERO", "middle of the head; right wall, the left one mirrored", 0.8),
            face={"l": "left", "r": "right"}[s],
            parent="body",
        )

# ---- 13. places: top controls -------------------------------------------------------------------------------------------------
P.put("xlr_female", "mic.xlr", at(23.32, 19.12), "mic", "Microphone in, XLR", label="MIC", manual_ref="guide p.8 and p.15")
P.put("push_button", "mic.source", at(18.83, 37.09), "mic", "MIC or LINE", label="MIC", sublabel="LINE")
for n, x in (("l", 19.03), ("r", 33.0)):
    P.put(
        "rca_nickel_top",
        "mic.line_" + n,
        at(x, 52.08),
        "mic",
        "Line in, " + {"l": "left", "r": "right"}[n],
        label=n.upper(),
        group_label="LINE",
    )
T3 = dict(kind="ticks", from_deg=-150, to_deg=150)
F3 = dict(kind="figures", from_deg=-150, to_deg=150)
KN = [
    ("mic.gain", 22.12, 73.56, "mic", "Mic / line gain", "GAIN", F3),
    ("mic.hf", 22.12, 94.55, "mic", "Mic / line high EQ", "HF", T3),
    ("mic.lf", 22.12, 116.03, "mic", "Mic / line low EQ", "LF", T3),
    ("mic.level", 22.13, 160.99, "mic", "Mic / line level", "LEVEL", F3),
    ("phones.mix", 22.12, 274.9, "headphones", "Cue / mix", None, T3),
    ("phones.level", 22.12, 298.88, "headphones", "Headphones level", "MONITOR", F3),
    ("master.mix", 285.91, 28.1, "master", "Main mix level", "MIX", F3),
    ("master.booth", 285.91, 55.58, "master", "Booth level", "BOOTH", F3),
    ("fx_x.expression", 250.94, 255.92, "effects_x", "Effect expression", "EXPRESSION", T3),
    ("fx_y.expression", 287.41, 255.92, "effects_y", "Effect expression", "EXPRESSION", T3),
]
for id, x, y, g, name, lab, sc in KN:
    P.put(
        "knob_small",
        id,
        at(x, y),
        g,
        name,
        **({"label": lab} if lab else {"label": "CUE", "sublabel": "MIX"}),
        **({} if sc is T3 else {"scale": sc}),
    )
P.put("led_red", "mic.pk", at(16.13, 127.01), "mic", "Mic peak LED", label="PK!")
P.put("key_plain", "mic.cue", at(25.92, 141.0), "mic", "Mic cue", label="CUE")
P.put("key_plain", "mic.on", at(25.92, 184.93), "mic", "Mic channel on", label="CH ON")
P.put("key_plain", "midi.shift", at(25.92, 218.08), "midi", "MIDI shift", label="MIDI SHIFT")
P.put(
    "toggle_large",
    "mic.xfade",
    at(22.0, 200.9),
    "mic",
    "Mic to crossfader / effects X, mix or Y",
    label="XFADE/FX",
    positions=["X", "MIX", "Y"],
)
P.put("jack_6_35_top", "phones.jack_6_35", at(20.42, 321.86), "headphones", "Headphones 6.35 mm", label="PHONES")
P.put("jack_3_5_top", "phones.jack_3_5", at(14.93, 341.84), "headphones", "Headphones 3.5 mm", label="PHONES")
CAPY = (247.0, 247.4, 249.2, 251.6)
for c in range(4):
    d, n, g = PITCH * c, f"ch{c + 1}", f"channel_{c + 1}"
    for i, x in enumerate((61.47, 66.55, 71.63, 76.70)):
        P.put("led_green", f"{n}.input_led_{i + 1}", at(x + d, 23.11), g, f"Input {i + 1} selected", label=str(i + 1))
    P.put(
        "knob_selector",
        f"{n}.input",
        at(69.11 + d, 40.11),
        g,
        "Input selector",
        label="INPUT SELECT",
        positions=["1", "2", "3", "4"],
    )
    P.put(
        "toggle_small",
        f"{n}.source",
        at(69.09 + d, 59.07),
        g,
        "Input type",
        positions=["ANA", "USB", "DIG"],
        label="ANA",
        sublabel="DIG",
    )
    P.put("knob_small", f"{n}.trim", at(69.08 + d, 85.06), g, "Trim", label="TRIM")
    P.put("led_red", f"{n}.pk", at(66.09 + d, 95.06), g, "Input peak LED", label="PK!")
    P.put("knob_large", f"{n}.hf", at(68.97 + d, 115.9), g, "High EQ or low pass filter", label="HF")
    P.put("knob_large", f"{n}.mf", at(57.03 + d, 145.92), g, "Mid EQ or resonance", label="MF", sublabel="RES")
    P.put("knob_large", f"{n}.lf", at(68.96 + d, 175.86), g, "Low EQ or high pass filter", label="LF")
    P.put(
        "toggle_large",
        f"{n}.xfade",
        at(69.09 + d, 200.97),
        g,
        "To crossfader / effects X, mix or Y",
        label="XFADE/FX",
        positions=["X", "MIX", "Y"],
    )
    P.put("key_red", f"{n}.cue", at(68.96 + d, 218.08), g, "Cue", label="CUE")
    for i, (y, w) in enumerate(((234.03, "PK!"), (239.11, "+6"), (244.18, "+3"), (249.26, "0"), (254.33, "-6"), (259.41, "-15"))):
        P.put(
            "led_red" if i == 0 else "led_green" if i == 5 else "led_blue",
            f"{n}.meter_{i + 1}",
            at(48.6 + d, y),
            g,
            "Channel meter " + w,
            label=w,
        )
    P.put(
        "fader_cap",
        f"{n}.fader",
        (drw(68.1 + d, "TOPD", "middle of the slot", 0.1), photo(CAPY[c], "HERO", "pictured place of the cap", 0.6)),
        g,
        f"Channel fader {c + 1}",
        slot=dict(x=round(68.1 + d, 2), y0=241.4, y1=314.4, w=3.1),
    )
    P.place("channel_fader", f"{n}.fader_body", *at(68.09 + d, 277.9, "middle between its screws"), Hf, parent="cover")
P.put(
    "xfader_cap",
    "xfader.fader",
    (photo(113.0, "HERO", "pictured place of the cap", 0.6), drw(341.8, "TOPD", "middle of the slot", 0.1)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    slot=dict(y=341.82, x0=106.2, x1=164.9, w=3.0),
)
P.place("xfader_body", "xfader.fader_body", *at(135.54, 341.85, "middle between its screws"), Hf, parent="cover")
MM = ("PK!", "+6", "+3", "+2", "+1", "0", "-1", "-2", "-3", "-6", "-15", "-20", "-25")
for s, x in (("l", 244.57), ("r", 257.55)):
    for i, w in enumerate(MM):
        P.put(
            "led_red" if i < 4 else "led_blue" if i < 8 else "led_green",
            f"master.meter_{s}{i + 1}",
            at(x, 18.11 + 5.077 * i),
            "master",
            f"Main meter {'left' if s == 'l' else 'right'} {w}",
            label=w,
        )
P.put("key_plain", "menu", at(285.85, 82.75), "display", "Menu", label="MENU")
P.put("display", "display", at(264.01, 120.52), "display", "Display", z_base=Hf - 2.3)
for n, d in (("x", 0.0), ("y", 36.47)):
    g = "effects_" + n
    P.put(
        "encoder_knob",
        f"fx_{n}.time",
        at(245.9 + d, 150.96),
        g,
        "Time; turn to select and adjust, press to toggle the view",
        label="TIME",
        sublabel="SEL/ADJ",
    )
    for i, (w, what) in enumerate(
        (("DLY", "Delay"), ("VRB", "Reverb"), ("RES", "Resonator"), ("MOD", "Modulator"), ("DMG", "Damage"))
    ):
        P.put("key_oval", f"fx_{n}.{w.lower()}", at(246.2 + d, 173.2 + 11.5 * i), g, "Effect type " + what.lower(), cap_text=w)
    P.put("key_select", f"fx_{n}.select", at(246.15 + d, 232.85), g, "Select effect", label="SELECT")
    P.put("knob_wetdry", f"fx_{n}.wetdry", at(245.94 + d, 285.87), g, "Dry / wet mix", label="DRY", sublabel="WET")
    P.put(
        "knob_filter",
        f"fx_{n}.filter",
        at(245.95 + d, 317.86),
        g,
        "Effect filter: low pass to the left, high pass to the right",
        label="FILTER",
        sublabel="OFF",
    )
    P.put(
        "led_green",
        f"fx_{n}.filter_led",
        at(255.53 + d, 305.88),
        g,
        "Filter LED: green = off, red = filter active",
        label="FILTER",
    )
    P.put("key_on", f"fx_{n}.on", at(245.98 + d, 339.92), g, "Effect on", label="ON")

# ---- 14. places: rear ------------------------------------------------------------------------------------------------------------
R9 = dict(face="rear")
P.put("xlr_male", "rear.mix_l", rat(268.0, 55.72), "rear", "Main mix out, left", label="LEFT", group_label="MAIN MIX OUT", **R9)
P.put(
    "xlr_male", "rear.mix_r", rat(238.04, 55.72), "rear", "Main mix out, right", label="RIGHT", group_label="MAIN MIX OUT", **R9
)
for id, x, name, gl in (
    ("record", 209.08, "Record out", "RECORD OUT"),
    ("in4", 149.16, "Analogue in 4", "ANALOGUE IN"),
    ("in3", 121.2, "Analogue in 3", "ANALOGUE IN"),
    ("in2", 93.23, "Analogue in 2", "ANALOGUE IN"),
    ("in1", 65.27, "Analogue in 1", "ANALOGUE IN"),
):
    P.put("rca_red", f"rear.{id}_r", rat(x, 64.69), "rear", name + ", right", label="R", group_label=gl, **R9)
    P.put("rca_white", f"rear.{id}_l", rat(x, 50.76), "rear", name + ", left", label="L", group_label=gl, **R9)
P.put("jack_6_35_rear", "rear.booth_l", rat(188.11, 62.7), "rear", "Booth out, left", label="LEFT", group_label="BOOTH OUT", **R9)
P.put(
    "jack_6_35_rear", "rear.booth_r", rat(170.14, 62.7), "rear", "Booth out, right", label="RIGHT", group_label="BOOTH OUT", **R9
)
for n, x in ((3, 109.25), (2, 81.23)):
    P.put("push_switch", f"rear.lnph_{n}", rat(x, 57.75), "rear", f"Analogue in {n}: line or phono", label="LN / PH", **R9)
P.put("power_button", "rear.power", rat(289.69, 30.39), "rear", "Mains switch", label="ON", sublabel="OFF", **R9)
P.put("iec_inlet", "rear.mains", rat(256.75, 30.05), "rear", "Mains in", label="AC MAINS IN ~", **R9)
P.place("fuse_holder", "rear.fuse", rat(223.82, 21.39)[0], 0, rat(223.82, 21.39)[1], face="rear", parent="body")
P.place(
    "earth_post",
    "rear.earth",
    photo(26.4, "REAR+REARD", "middle of the knob; the printed sign stands at 27.2", 0.8),
    0,
    drw(60.72 + LIFT, "REARD", "centre", 0.4),
    face="rear",
    parent="body",
)
P.put("rca_nickel_rear", "rear.digital_2", rat(90.33, 23.04), "rear", "Digital in 2", label="2", group_label="DIGITAL IN", **R9)
P.put("rca_nickel_rear", "rear.digital_1", rat(76.36, 23.04), "rear", "Digital in 1", label="1", group_label="DIGITAL IN", **R9)
P.put("rca_gold_black", "rear.digital_out", rat(59.66, 21.52), "rear", "Record digital out", label="RECORD DIGITAL OUT", **R9)
P.put("rj45", "rear.xlink", rat(41.5, 21.15), "rear", "X:LINK for a controller", **R9)
P.put("usb_b", "rear.usb", rat(19.65, 21.1), "rear", "USB 2.0 to the computer", label="USB 2.0", **R9)
P.place("lock_slot", "rear.lock_slot", rat(298.0, 64.26)[0], 0, rat(298.0, 64.26)[1], face="rear", parent="body")
P.place(
    "serial_label",
    "rear.serial_label",
    photo(291.75, "REAR", "label", 0.3),
    0,
    photo(14.5 + LIFT, "REAR", "label", 0.3),
    face="rear",
    parent="body",
)

# ---- 15. printing on the top ---------------------------------------------------------------------------------------------------
S_ = "TOPD"
box_ = lambda r, col, what, cr=3.0, **kw: P.print(
    "printed_fill", r, kw.pop("src", "TOP"), color=col, corner_r=cr, title=what, **kw
)


def frame(q, w, what, cr=3.0, color=WHITE):
    """a frame with round corners, given as one closed stroke, so that its corners are drawn too"""
    x0, y0, x1, y1 = q
    pts = [
        [cx + cr * math.cos(math.radians(a)), cy + cr * math.sin(math.radians(a))]
        for cx, cy, a0 in ((x1 - cr, y1 - cr, 0), (x0 + cr, y1 - cr, 90), (x0 + cr, y0 + cr, 180), (x1 - cr, y0 + cr, 270))
        for a in range(a0, a0 + 91, 15)
    ]
    pts = [[round(a, 3), round(b, 3)] for a, b in pts + pts[:1]]
    P.print("printed_line", q, S_, points=pts, line_mm=w, color=color, title=what, corner_r=cr)


line = lambda pts, w, what, src=S_, face="top", color=WHITE, **kw: P.print(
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
fill = lambda pts, what, color=WHITE, src=S_, face="top", **kw: P.print(
    "printed_icon",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    face=face,
    icon="shape",
    outline=pts,
    color=color,
    title=what,
    **kw,
)
pol = lambda c, r, a: [round(c[0] + r * math.sin(math.radians(a)), 3), round(c[1] - r * math.cos(math.radians(a)), 3)]
box_([39.1, 97.5, 220.1, 190.3], FIELD_C, "lighter black field behind the EQ of all four channels", 3.0)
box_([3.3, 263.7, 36.35, 354.5], FIELD_C, "black field of the headphones", 3.0)
box_([226.9, 98.4, 301.0, 354.5], FIELD_C, "black field of the effects units", 4.0)
box_([238.9, 54.5, 263.0, 92.7], FIELD_C, "black field of the main meter, lower part", 3.0)
box_([240.4, 14.1, 261.0, 56.0], FIELD_C, "black field of the main meter, upper part", 3.0)
box_([6.4, 210.2, 35.2, 225.4], FIELD_C, "black field of MIDI SHIFT", 3.0)
for c in range(4):
    d = PITCH * c
    box_([57.1 + d, 15.6, 80.1 + d, 65.3], FIELD_C, "black field of the input selector", 3.5)
    box_([39.4 + d, 230.0, 52.1 + d, 263.6], FIELD_C, "black field of the channel meter", 3.0)
    frame([57.1 + d, 15.6, 80.1 + d, 65.3], 0.45, "frame of the input selector", 3.5)
    frame([39.4 + d, 230.0, 52.1 + d, 263.6], 0.45, "frame of the channel meter", 3.0)
frame([6.4, 210.2, 35.2, 225.4], 0.45, "frame of MIDI SHIFT", 3.0, ORANGE)
frame([226.9, 98.4, 301.0, 354.5], 0.42, "frame of the effects units", 4.0)
line(
    [
        [6.3, 263.7],
        [33.4, 263.7],
        [35.5, 264.6],
        [36.35, 266.7],
        [36.35, 351.5],
        [35.5, 353.6],
        [33.4, 354.5],
        [11.5, 354.5],
        [7.6, 353.2],
        [4.6, 350.2],
        [3.3, 346.3],
        [3.3, 266.7],
        [4.2, 264.6],
        [6.3, 263.7],
    ],
    0.42,
    "frame of the headphones, wider corner at the front left",
)
line(
    [
        [243.4, 14.1],
        [258.0, 14.1],
        [260.1, 15.0],
        [261.0, 17.1],
        [261.0, 50.0],
        [263.0, 55.0],
        [263.0, 89.7],
        [262.1, 91.8],
        [260.0, 92.7],
        [241.9, 92.7],
        [239.8, 91.8],
        [238.9, 89.7],
        [238.9, 55.0],
        [240.4, 50.0],
        [240.4, 17.1],
        [241.3, 15.0],
        [243.4, 14.1],
    ],
    0.42,
    "frame of the main meter, wider below",
)
line(
    [
        [278.6, 76.4],
        [293.0, 76.4],
        [294.0, 77.4],
        [294.0, 88.1],
        [293.0, 89.1],
        [278.6, 89.1],
        [277.6, 88.1],
        [277.6, 77.4],
        [278.6, 76.4],
    ],
    1.45,
    "wide frame round MENU",
    color=ORANGE,
)

for f in _json.load(open(f"{P.raw}/work/marks.json"))["features"]:
    q = M[f["id"]]
    kw = dict(color=ORANGE if f["color"] == "#e8742a" else WHITE)
    if f.get("outline"):
        kw["style"] = "outlined digit: the socket pair that belongs to this channel"
    if f.get("font") == "wide":
        kw["font"] = "wide square letters"
    if f.get("cond"):
        kw["font"] = "narrow bold"
    if f.get("turn"):
        # turned letters: written on a circle of 3 m, so the kit draws them turned; their feet stand on a straight line at x1
        x0, y0, x1, y1 = [float(v) for v in q.rect]
        half = math.degrees((y1 - y0) / 2 / 3000)
        P.print(
            "printed_arc_text",
            q.rect,
            S_,
            text=f["text"],
            size_mm=q.w,
            centre=[round(x1 + 3000, 3), round((y0 + y1) / 2, 3)],
            r_mm=3000,
            from_deg=round(270 - half, 5),
            to_deg=round(270 + half, 5),
            title="straight word, read from the player's end toward the rear, letters turned 90 degrees counter-clockwise",
            **kw,
        )
    else:
        P.text(f["text"], q, **kw)
for t, x, y in (
    ("6", 25.7, 154.6),
    ("7", 28.5, 157.4),
    ("8", 29.1, 161.0),
    ("9", 28.2, 164.7),
):  # they touch the knob on the drawing: read by eye
    P.print("printed_text", [x - 0.55, y - 0.85, x + 0.55, y + 0.85], S_, text=t, size_mm=1.7, color=WHITE)
small = lambda c, r0, r1, w, degs, what, color=WHITE: P.print(
    "printed_ticks",
    [c[0] - r1, c[1] - r1, c[0] + r1, c[1] + r1],
    S_,
    centre=list(c),
    r0=r0,
    r1=r1,
    marks=[[a, w] for a in degs],
    color=color,
    title=what,
)
TEN = [a for a in range(-150, 151, 30)]
for c, s in [((22.12, 94.55), 1), ((22.12, 116.03), 1)] + [((69.08 + PITCH * k, 85.06), 1) for k in range(4)]:
    small(c, 6.5, 8.55, 0.32, TEN[1:-1], "scale")
    for e in (-1, 1):
        a, b = pol(c, 6.5, 150 * e), pol(c, 7.7, 150 * e)
        line([a, b, [round(b[0] + e * 1.9, 3), b[1]]], 0.32, "end tick that runs on to its figure")
small((22.12, 274.9), 6.4, 8.1, 0.32, TEN, "scale of CUE / MIX")
for d in (0.0, 36.47):
    small((250.94 + d, 255.92), 6.5, 8.2, 0.32, TEN, "scale of EXPRESSION")
    small((245.94 + d, 285.87), 10.9, 12.6, 0.32, TEN, "scale of DRY / WET")
for c in range(4):
    d = PITCH * c
    hf, mf, lf = (68.97 + d, 115.9), (57.03 + d, 145.92), (68.96 + d, 175.86)
    line([[65.6 + d, 124.2], [60.2 + d, 137.9]], 1.65, "white bar from HF to MF")
    line([[60.2 + d, 153.9], [65.6 + d, 167.5]], 1.65, "white bar from MF to LF")
    for q in (hf, mf, lf):
        P.print(
            "printed_arc",
            [q[0] - 9.05, q[1] - 9.05, q[0] + 9.05, q[1] + 9.05],
            S_,
            centre=list(q),
            r_outer=9.05,
            arcs=[dict(a0=0, a1=360, w0=1.95, w1=1.95)],
            color=ORANGE,
            title="orange ring round an EQ knob",
        )
        small(q, 9.1, 11.1, 0.35, (-150, -111, -75, -38, 0, 38, 75, 111, 150), "scale of the EQ knob", ORANGE)
        fill(
            [[q[0] - 0.95, q[1] - 14.65], [q[0] + 0.95, q[1] - 14.65], [q[0], q[1] - 12.55]],
            "small white triangle above the scale",
        )
    fill([[75.4 + d, 126.5], [77.0 + d, 128.0], [75.3 + d, 128.8]], "small orange triangle at MAX of HF", ORANGE)
    fill([[62.9 + d, 186.3], [60.9 + d, 187.8], [62.6 + d, 188.8]], "small orange triangle at MIN of LF", ORANGE)
    for x in (61.15, 66.25):
        line([[x + d, 25.7], [x + d, 26.6]], 0.32, "line to an input figure")
    for pts in (
        [[61.15, 30.1], [61.15, 32.8], [63.5, 35.0]],
        [[66.2, 30.1], [66.35, 31.3], [66.8, 33.3]],
        [[71.4, 25.6], [71.4, 31.0], [70.65, 33.3]],
        [[76.45, 25.6], [76.45, 32.7], [74.0, 35.1]],
    ):
        line([[round(x + d, 2), y] for x, y in pts], 0.35, "line from the selector to an input LED")
    for i, y in enumerate(
        (247.39, 251.78, 256.18, 260.58, 265.08, 269.5, 273.9, 278.2, 282.6, 287.08, 291.49, 295.85, 300.30, 304.31, 308.35)
    ):
        line([[56.4 + d, y], [62.4 + d, y]], 0.79 if i in (0, 14) else 0.35, "fader scale")
for x0 in (22.0,) + tuple(69.0 + PITCH * c for c in range(4)):
    fill([[x0 - 7.3, 200.8], [x0 - 5.0, 199.6], [x0 - 5.0, 202.0]], "arrow to the left, X")
    fill([[x0 + 7.4, 200.8], [x0 + 5.0, 199.6], [x0 + 5.0, 202.0]], "arrow to the right, Y")
for c in range(3):
    x = round(91.55 + PITCH * c, 2)
    for y0, y1 in ((15.3, 94.9), (101.3, 109.1), (194.0, 211.3)):
        line([[x, y0], [x, y1]], 0.42, "line between two channels")
    bow = [pol((x + 10.0, 145.7), 21.1, a) for a in range(-28, -153, -4)]
    line(
        [[x, 122.2], [x, 127.1]] + [q for q in bow if q[0] < x] + [[x, 164.3], [x, 187.5]],
        0.42,
        "line between two channels, bows round the MF knob",
    )
line([[264.05, 155.8], [264.05, 345.2]], 0.85, "thick line between the two effects units")
for d in (0.0, 36.47):
    frame([235.2 + d, 167.8, 256.3 + d, 241.0], 0.42, "orange frame round the effects keys", 3.0, ORANGE)
    c = (245.9 + d, 150.96)
    P.print(
        "printed_arc",
        [c[0] - 8.6, c[1] - 8.6, c[0] + 8.6, c[1] + 8.6],
        S_,
        centre=list(c),
        r_outer=8.6,
        arcs=[dict(a0=0, a1=360, w0=1.8, w1=1.8)],
        color=ORANGE,
        title="orange ring round the encoder",
    )
    fill([[251.5 + d, 160.9], [254.1 + d, 160.9], [252.8 + d, 163.0]], "triangle pointing to the player")
    f = (245.95 + d, 317.86)
    for s in (-1, 1):
        line([pol(f, 10.65, s * a) for a in range(30, 116, 5)], 0.5, "bowed double arrow of the filter")
        m = lambda x: round(f[0] + s * (x - 245.95), 2)
        fill([[m(248.85), 307.4], [m(251.5), 307.3], [m(250.1), 309.4]], "arrow head toward OFF")
        fill([[m(253.9), 324.9], [m(256.3), 323.8], [m(254.4), 322.3]], "arrow head toward the end")
box_([23.6, 49.2, 28.4, 55.1], WHITE, "white bar that joins the two LINE sockets", 0.05)
box_([24.1, 35.1, 25.3, 36.2], WHITE, "sign: button out", 0.05, src=S_)
line([[23.6, 36.3], [25.8, 36.3]], 0.22, "sign: button out, base")
box_([24.1, 38.6, 25.3, 39.3], WHITE, "sign: button in", 0.05, src=S_)
line([[23.6, 39.4], [25.8, 39.4]], 0.22, "sign: button in, base")
for x0, x1, y in ((245.2, 248.0, 84.9), (253.9, 256.6, 84.9), (245.8, 247.6, 89.1), (254.2, 255.7, 89.1)):
    line([[x0, y], [x1, y]], 0.25, "dash")
line(
    [[26.9, 321.6], [28.3, 321.6], [29.1, 322.0], [29.4, 322.8], [29.4, 340.4], [29.1, 341.3], [28.3, 341.6], [18.6, 341.6]],
    0.4,
    "line that joins the two headphone sockets",
)
hb = lambda R: [
    [round(14.7 + R * math.cos(math.radians(a)), 2), round(335.9 - R * math.sin(math.radians(a)), 2)] for a in range(0, 181, 15)
]
fill(hb(3.4) + hb(2.9)[::-1], "headphones sign: head band")
for x0 in (11.2, 16.8):
    box_([x0, 335.2, x0 + 1.4, 337.5], WHITE, "headphones sign: ear cup", 0.4, src=S_)
for d in (0.0, 36.47):
    for i, w in enumerate(("DLY", "VRB", "RES", "MOD", "DMG")):
        ww = (7.2, 7.4, 7.0, 8.0, 7.8)[i]
        P.print(
            "printed_text",
            [246.2 + d - ww / 2, 173.2 + 11.5 * i - 1.35, 246.2 + d + ww / 2, 173.2 + 11.5 * i + 1.35],
            "TOP",
            text=w,
            size_mm=2.7,
            level=1.1,
            color="#3a3c3e",
            title="see-through word on the oval key; glows yellow-green when lit",
        )
P.brand([109.8, 6.2, 163.2, 13.0], S_, "maker name")
P.brand([98.3, 322.1, 172.2, 330.8], S_, "model name with its sign")

# ---- 16. printing on the walls -------------------------------------------------------------------------------------------------
for f in _json.load(open(f"{P.raw}/work/rmarks.json"))["features"]:
    P.text(f["text"], RM[f["id"]], face="rear", color=WHITE, **({"font": "wide square letters"} if f.get("font") else {}))
RK2 = dict(src="REAR", face="rear")
P.print("printed_text", [14.6, 8.9, 24.2, 10.5], "I3415", face="rear", text="MADE IN UK", size_mm=1.5, color=WHITE)
line(
    [[308.3, 8.1], [308.3, 72.7], [307.6, 74.4], [305.9, 75.1], [13.96, 75.1], [12.26, 74.4], [11.56, 72.7], [11.56, 8.1]],
    0.45,
    "outer frame, open below",
    **RK2,
)


def titled(x0, x1, z0, z1, g0, g1, what, r=2.2):
    """a frame whose upper line leaves a gap for its title between g0 and g1"""
    line(
        [
            [g1, z1],
            [x1 - r, z1],
            [x1 - 0.3 * r, z1 - 0.3 * r],
            [x1, z1 - r],
            [x1, z0 + r],
            [x1 - 0.3 * r, z0 + 0.3 * r],
            [x1 - r, z0],
            [x0 + r, z0],
            [x0 + 0.3 * r, z0 + 0.3 * r],
            [x0, z0 + r],
            [x0, z1 - r],
            [x0 + 0.3 * r, z1 - 0.3 * r],
            [x0 + r, z1],
            [g0, z1],
        ],
        0.42,
        what,
        **RK2,
    )


titled(224.5, 281.7, 43.0, 73.4, 242.9, 263.2, "frame MAIN MIX OUT")
titled(198.75, 221.2, 43.0, 73.4, 201.8, 220.0, "frame RECORD OUT", 1.9)
titled(161.75, 196.7, 54.9, 73.4, 171.4, 187.7, "frame BOOTH OUT")
titled(56.4, 160.1, 43.0, 73.4, 98.0, 116.7, "frame ANALOGUE IN")
titled(68.9, 98.2, 11.5, 35.8, 76.3, 90.6, "frame DIGITAL IN")
rbox = lambda r, col, what, cr=0.05: P.print("printed_fill", r, "REAR", face="rear", color=col, corner_r=cr, title=what)
for x in (209.08, 149.16, 121.2, 93.23, 65.27):
    rbox([x - 3.0, 55.6, x + 3.0, 60.2], WHITE, "white bar that joins R and L")
for x in (109.25, 81.23):
    rbox([x + 1.65, 62.9, x + 2.95, 64.1], WHITE, "sign: button out")
    rbox([x - 2.65, 62.9, x - 1.15, 63.5], WHITE, "sign: button in")
    line([[x + 1.1, 62.75], [x + 3.4, 62.75]], 0.2, "sign: base", **RK2)
    line([[x - 3.2, 62.75], [x - 0.9, 62.75]], 0.2, "sign: base", **RK2)
    line(
        [[x + 0.15, 53.6], [x + 0.15, 48.3], [x + 0.5, 47.0], [x + 1.4, 46.4], [x + 4.6, 46.4]],
        0.4,
        "line from the switch to its channel figure",
        **RK2,
    )
rbox([297.9, 31.7, 300.7, 34.0], WHITE, "sign OFF: button out")
line([[297.1, 31.45], [301.5, 31.45]], 0.3, "sign OFF: base", **RK2)
rbox([297.9, 28.4, 300.7, 29.6], WHITE, "sign ON: button in")
line([[297.1, 28.1], [301.5, 28.1]], 0.3, "sign ON: base", **RK2)
rfr = lambda r, what, w=0.35: P.print("printed_frame", r, "REAR", face="rear", color=WHITE, corner_r=0.1, line_mm=w, what=what)
rfr([181.2, 29.7, 231.5, 41.3], "frame of the shock warning")
rfr([194.4, 30.7, 218.3, 40.4], "frame of CAUTION")
rbox([194.6, 30.8, 218.1, 37.0], WHITE, "white field of the warning")
P.print("printed_text", [200.9, 37.7, 212.4, 39.6], "REAR", face="rear", text="CAUTION", size_mm=1.9, color=WHITE)
P.print("printed_text", [195.2, 33.95, 217.4, 35.8], "REAR", face="rear", text="RISK OF ELECTRIC SHOCK", size_mm=1.85, color=INK)
P.print("printed_text", [200.5, 31.75, 212.2, 33.5], "REAR", face="rear", text="DO NOT OPEN", size_mm=1.75, color=INK)
fill([[224.6, 40.0], [229.9, 30.8], [219.3, 30.8]], "white triangle with a black lightning arrow", src="REAR", face="rear")
fill(
    [[224.9, 37.9], [225.6, 34.3], [224.4, 34.6], [224.9, 31.6], [223.6, 35.6], [224.7, 35.3]],
    "black lightning arrow",
    color=INK,
    src="REAR",
    face="rear",
)
fill([[187.8, 40.0], [193.1, 30.8], [182.5, 30.8]], "white triangle with a black exclamation mark", src="REAR", face="rear")
fill([[187.3, 38.4], [188.3, 38.4], [188.0, 33.2], [187.6, 33.2]], "black exclamation mark", color=INK, src="REAR", face="rear")
P.print(
    "printed_dots",
    [187.4, 31.5, 188.2, 32.3],
    "REAR",
    face="rear",
    points=[[187.8, 31.9]],
    dot_mm=0.75,
    color=INK,
    title="dot of the exclamation mark",
)
rfr([246.7, 13.2, 267.1, 16.1], "frame round 100 - 240V~")
rfr([207.7, 11.0, 237.9, 14.1], "frame of the fuse values")
line([[227.0, 11.0], [227.0, 14.1]], 0.3, "divider of the fuse values", **RK2)
line([[27.2, 53.3], [27.2, 52.2]], 0.3, "earth sign", **RK2)
for x0, x1, z in ((23.7, 30.8, 52.2), (25.4, 29.2, 50.65), (26.6, 27.9, 49.2)):
    line([[x0, z], [x1, z]], 0.32, "earth sign", **RK2)
P.print(
    "printed_icon",
    [296.4, 66.9, 299.8, 71.7],
    "REAR",
    face="rear",
    icon="lock",
    color=WHITE,
    title="padlock with a cut-out letter K: security slot",
)
P.print(
    "printed_icon", [282.8, 51.3, 291.2, 59.6], "REAR", face="rear", icon="weee", color=WHITE, title="crossed-out wheeled bin"
)
rbox([283.5, 49.0, 290.0, 50.6], WHITE, "bar below the crossed-out bin")
P.print("printed_icon", [283.4, 42.7, 290.9, 47.7], "REAR", face="rear", icon="ce", color=WHITE, title="CE sign")
P.print(
    "printed_icon",
    [15.1, 33.0, 24.1, 36.9],
    "REAR",
    face="rear",
    icon="usb",
    color=WHITE,
    title="USB trident, its ball to the left as seen from behind",
)
P.brand([246.4, 76.1, 306.7, 84.1], "REAR", "maker name", face="rear")
P.brand([129.2, 76.1, 193.0, 84.1], "REAR", "model name with its sign", face="rear")
P.brand([34.2, 29.4, 48.0, 32.1], "REAR", "X:LINK sign", face="rear")
P.brand(sunk_f(69.7, 39.2) + sunk_f(251.2, 61.4), "HERO", "model name with its sign, large", face="front")
P.brand(sunk_s(97.8, 38.1) + sunk_s(261.7, 61.9), "HERO", "maker name, letters about 23 high", face="right")
P.brand(sunk_s(97.8, 38.1) + sunk_s(261.7, 61.9), "I3420", "maker name; seen in part, taken as on the right wall", face="left")

# ---- 17. proof and words -------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="88 of 152 pieces within 0.5 mm. The others are mostly tall pieces (knobs, caps, toggles lean outward because the lens looks at them from the side) or shiny ones whose highlight was matched. Printed words, screws and frames on the face itself lie within about 0.3 mm by eye.",
    )
for k, f in (("HERO", "cam-hero.json"), ("G4F", "cam-g4f.json"), ("I3422", "cam-3422.json"), ("I3419", "cam-3419.json")):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, "work/" + f)
P.gaps = [
    "Underside: no picture shows it. Nothing on it is described except the outline of the base plate and four feet; the feet stand about 39 mm from the rear edge (+-8, from the perspective of the rear photo); the front pair is taken alike. The rear drawing leaves the feet out but includes the base plate: its 88.0 is the published height.",
    "Bottom view: missing for the reason above; the used listing that was found shows the top and the closed flight case, not the underside.",
    "Inside: no picture, service manual or exploded view was found. Bodies of faders and sockets behind the panel are estimates.",
    "Left wall: only its rear half is seen, on one oblique review photo. Its field, vents, screws and letters are taken as the mirror image of the right wall.",
    "Light colour of the MIC CUE, CH ON, MIDI SHIFT and MENU keys was not seen lit.",
    "The maker's studio photos show a pre-production panel: there the EQ scale has no small triangles and the -6 LED of the channel meters is green. The packet follows the user guide drawing and the sold unit (Bonedo): triangles present, -6 blue.",
    "Sound card connector depth (RJ45, USB) and the depth of the mains inlet are not seen; the mouths are drawn flat.",
    "Heights: read on one solved maker photo (0.15 mm on left-out marks) and laid on two photos of the sold unit and a second maker photo; the small knob also on the straight rear photo (16.4 against 15.8 mm, 16.1 used). Take +-0.4 mm for every height above the cover.",
    "At the rear right corner the case outline lies about 0.8 mm outside the edge on the solved photo; the 320 x 358 of the guide was kept.",
    "On the hero picture the edge of the base plate shows about 1 to 1.5 mm further out or lower along the front than built here (inset 0.7 like at the sides). Only one picture shows it and the published depth is 358, so the plate was left as it is.",
    "The 45 mm travel of the crossfader and the cap places are read from the slot and from one photo, not measured on a moving fader.",
    "The test build draws every LED lit and every toggle in one place; on the maker's top photo the toggles stand at MIC = MIX, 1 and 2 = X, 3 and 4 = Y.",
    "Allen & Heath's own support pages, eBay, Full Compass and other shops turn tools away: only their links are kept.",
]
P.brief = dict(
    summary="Black four-channel digital mixer, 320 x 358 mm, with rounded case corners, pressed wall fields with slanted vents, tall fluted knobs, orange-ringed EQ knobs, chrome input selectors, chrome-framed lit keys, oval chrome effects keys and slim fader caps with an orange line.",
    start_from="allen-heath-xone-24 (same knob family and case maker).",
    new_shapes=[
        "Case walls with round corners that stand as thin arcs beside the cut-out corners of the cover.",
        "Chrome fluted selector knob with a dome.",
        "Arched chrome-framed key with a stepped window.",
        "Oval chrome key and chrome bar key.",
        "Slim fader cap with an orange line over the top and down both ends.",
        "Big DRY / WET knob with fine ribs.",
    ],
)
P.play = [
    "INPUT SELECT picks input 1 to 4, the small toggle picks analogue, USB or digital.",
    "Turn TRIM until the channel meter reads 0; PK! warns 3 dB before clipping.",
    "HF, MF and LF work as EQ, as isolator or as filter (MENU, EQ setup): then HF is low pass, MF resonance, LF high pass.",
    "XFADE/FX sends a channel to X, to the plain mix or to Y.",
    "CUE sends a channel to the headphones; CUE / MIX blends cue and main mix.",
    "An oval key picks the effect type; hold SELECT to choose from its library with SEL / ADJ.",
    "TIME sets the effect time in beats, press it to toggle the view; EXPRESSION changes the character, DRY / WET the amount.",
    "FILTER: left is low pass, right is high pass, the middle is off (green LED).",
    "ON switches the effect in.",
    "MIDI SHIFT turns the controls into MIDI controls for the computer.",
]
# the print on the walls was read before the lift
for face in ("front", "rear", "left", "right"):
    for q in P.prints[face]:
        if q.get("rect"):
            q["rect"] = [round(v + LIFT * (i % 2), 3) for i, v in enumerate(q["rect"])]
        for key in ("points", "outline"):
            if q.get(key):
                q[key] = [[round(v + LIFT * (i % 2), 3) for i, v in enumerate(p)] for p in q[key]]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
