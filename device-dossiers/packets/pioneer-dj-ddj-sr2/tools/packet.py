"""Pioneer DJ DDJ-SR2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: every drawing of the manual is a projection of the same CAD model. Drawn 553.0 mm wide (the maker's own width) all steps become round numbers:
pads 30.00, lines of the sliders 5.000, channel strips 39.00, label fields 25.00 x 3.00, case depth 320.00, jog centres 334.07. x and y come from the top
view (TOP, MIX), heights from the front and the rear view (FRONT, REAR), what the drawings leave out from the maker's renders."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("pioneer-dj-ddj-sr2", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-sr2"), kit=KIT)
M, Q, Q2, SV = (
    "manual/DDJ-SR2_DRI1510A_manual.pdf",
    "manual/DDJ-SR2_DRH1466C_quickstart_manual.pdf",
    "manual/DDJ-SR2_DRH1462B_quickstart_manual.pdf",
    "service/DDJSR2.pdf",
)
P.source(
    "TOP", M, page=9, title="Operating instructions p.9: deck section, top view drawing of the whole unit", tag="drw", tol=0.15
)
P.source("MIX", M, page=12, title="Operating instructions p.12: mixer section, top view drawing", tag="drw", tol=0.15)
P.source("FRONT", M, page=7, title="Operating instructions p.7: front view drawing", tag="drw", tol=0.15)
P.source("REAR", M, page=6, title="Operating instructions p.6: rear view drawing", tag="drw", tol=0.15)
P.source("M10", M, page=10, title="Operating instructions p.10: what the deck controls do")
P.source("M11", M, page=11, title="Operating instructions p.11: what the pad and mode keys do")
P.source("M13", M, page=13, title="Operating instructions p.13: jog display")
P.source("SPEC", Q, page=14, title="Quick start guide DRH1466C p.14: specifications")
P.source("ALU", Q, page=5, title="Quick start guide DRH1466C p.5: aluminium top panel and jog plate")
P.source("SPEC2", Q2, page=13, title="Quick start guide DRH1462B p.13: specifications")
P.source("EXPL", SV, page=3, title="Service manual p.54: exploded view of the outside, with the underside", tag="photo", tol=2)
P.source("LIST", SV, page=4, title="Service manual p.55: parts list to p.54")
P.source("EXPL2", SV, page=5, title="Service manual p.56: exploded view of the panel, keys and boards")
P.source("LIST2", SV, page=6, title="Service manual p.57: parts list to p.56")
P.source("TOPR", "pioneerdj_ddj-sr2_1.png", title="Maker render, straight from above, 3584 px", tag="photo", tol=0.2)
P.source("REARR", "pioneerdj_ddj-sr2_2.png", title="Maker render, straight from behind, 3500 px", tag="photo", tol=0.2)
P.source("HERO", "pioneerdj_ddj-sr2_3.png", title="Maker render, three-quarter view, 3500 px")
P.source("HIGH", "pioneerdj_ddj-sr2_4.png", title="Maker render, high front view, 3500 px")
P.source("CKEYS", "CA82B3D7-67E3-4623-95C7-E9C04C269753.jpg", title="Maker close-up, KEY SYNC, KEY SHIFT and RESET keys")
P.source(
    "CPADS", "FA324156-C895-4603-8E33-6D6A9BB19E56.jpg", title="Maker close-up, pads, SYNC, CUE and front corner at an angle"
)
P.source("CREAR", "F34E9F5C-AB11-42DC-AC20-8F66F2B77B4A.jpg", title="Maker close-up, rear sockets")
P.source("CJOG", "1C2D8879-2593-449D-892B-9A7BBFA7133E.jpg", title="Maker close-up, jog wheel from above")
P.source("CSW", "32E929B6-D79C-4960-8E6E-A95BB7E31475.jpg", title="Maker close-up, input switch, TRIM and HI knob")
P.source("CLEV", "08BFC7D6-D8F5-4ED6-B18A-11E8EDEE1A9E.jpg", title="Maker close-up, level window")
P.source("CFX", "33938836-32BD-45BE-A9A6-C37C64BF403A.jpg", title="Maker close-up, effect section from above")
P.source("CDVS", "A0667D1A-B6A8-4495-92BF-4A505EC47888.jpg", title="Maker close-up, DVS label")
P.source("WHOLE", "047C643C-898E-482F-8805-099EC3A9C7C9.jpg", title="Maker picture, whole unit at an angle")
P.source("STAGE", "599FF345-FE66-4D1D-AED4-259170804880.jpg", title="Maker picture, unit at an angle on a stage")
P.source("SFLAT", "pioneer-ddj-sr2-top-down-flat-xl.jpg", title="Serato hardware page, straight from above, 1800 px")
P.source("SANGLE", "pioneer-ddj-sr2-top-down-angle-xl.jpg", title="Serato hardware page, from above at an angle, 1800 px")
P.source("SHERO", "pioneer-ddj-sr2-hero-shot-xl.jpg", title="Serato hardware page, unit at an angle, 1800 px")
P.source("SREAR", "pioneer-ddj-sr2-reverse-xl.jpg", title="Serato hardware page, rear side, 1800 px")
P.source("VDJ", "virtualdj_Layout.png", title="VirtualDJ page, top, front and rear drawing with numbers")
P.source("SCUE", "DAC3219__42111.1672858853.png", title="Shop photo: the two channel CUE keys DAC3219 on their own, unlit")
P.source("SHOT", "DAC3348__97062.1659465765.png", title="Shop photo: the HOT CUE and ROLL keys DAC3348 on their own, unlit")
P.source("SBROWSE", "DAA1246__38188.1644354329.jpg", title="Shop photo: browse knob DAA1246 on its own, three-quarter view")
P.source(
    "SBOARD", "DWX4122__05508.1568312880.jpg", title="Shop photo: left panel board DWX4122, what sits under the keys and knobs"
)
P.source("SMAIN", "DWX4120__28252.1571068791.webp", title="Shop photo: main board DWX4120 with the rear sockets")
P.source("SFADER", "DCV1024_New__28454.1647961650.webp", title="Shop photo: channel fader DCV1024 with its lever")
P.source("SCROSS", "cross-fader-vr3801-1__82813.1556868555.jpg", title="Shop photo: crossfader VR3801 with its lever")
P.source(
    "SINSERT", "yhst-15436568105612_2272_2461368__85510.1780601146.jpg", title="Shop photo: white insert DAC2685 of the fader cap"
)
P.source("SCLIP", "knob-fader-stopper-3__29968.1556868648.jpg", title="Shop photo: clip DNK6009 inside the fader cap")
P.source(
    "PTOP",
    "digitaldjtips_DDJ-SR2_prm_top_low_0809.jpg",
    title="Press picture, straight from above with a margin, 3776 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "PANG",
    "digitaldjtips_DDJ-SR2_prm_angle_low_0809.jpg",
    title="Press picture, three-quarter view, 3776 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "PFRONT",
    "digitaldjtips_DDJ-SR2_prm_frontangle_low_0809.jpg",
    title="Press picture, high front view, 3776 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "PREAR",
    "digitaldjtips_DDJ-SR2_prm_rear_low_0809.jpg",
    title="Press picture, straight from behind, 3776 px (early lettering)",
    tag="photo",
    tol=0.2,
)
P.source("UTOP", "imageflux_IMG_1796532576471.jpg", title="Photo of a used unit from above, switched off")
P.source("UBOT", "imageflux_IMG_1796532584173.jpg", title="Photo of a used unit, underside", tag="photo", tol=1)
P.source("UFRONT", "imageflux_IMG_1796532592709.jpg", title="Photo of a used unit from the front, switched off")
P.source("UREAR", "imageflux_IMG_1796532600849.jpg", title="Photo of a used unit from behind")
P.source("ULEFT", "imageflux_IMG_1796532607817.jpg", title="Photo of a used unit, left end", tag="photo", tol=0.6)
P.source("URIGHT", "imageflux_IMG_1796532615624.jpg", title="Photo of a used unit, right end", tag="photo", tol=0.6)
P.source("UADAPT", "imageflux_IMG_1796532630305.jpg", title="Photo of a used unit: power supply and leaflet in the box")
P.source(
    "UDAY",
    "yimg_i-img1080x1080-17943037423337pmkhfk36.jpg",
    title="Photo of a used unit in daylight, keys and pads switched off, with its power supply",
)
P.source(
    "UDAY2",
    "yimg_i-img1200x1200-17984643104509wudmm.jpg",
    title="Photo of a used unit before its box, front wall, keys and pads switched off",
)
P.source("UQUART", "marktplaats_8db594ff-f3f9-4328-b260-56ef7517e254.jpg", title="Photo of a used unit from above, switched off")
P.source(
    "ENDRR",
    "bopdj_4_3_4.png",
    title="Shop photo: right end of the sister unit DDJ-RR (same case outline) under a dust cover",
    tag="photo",
    tol=1,
)
P.source(
    "RRBOT",
    "kleinanzeigen_49e4b508-6fd2-4e28-bf26-ceca33bcce40.jpg",
    title="Photo of a used sister unit DDJ-RR (same lower case): underside and front wall from the front and below",
)
P.source(
    "KRCLOSE",
    "kleinanzeigen_9c579671-304a-4d54-b648-3ff9b90f1f73.jpg",
    title="Photo of a used unit, rear wall close by: STANDBY/ON key, cable hook, DC IN, USB, MIC",
)
P.source(
    "KREAR1",
    "kleinanzeigen_63e80bd0-5376-4ee0-a404-24645e900b2d.jpg",
    title="Photo of a used unit, rear wall straight on, CH 2 to DC IN",
)
P.source(
    "KREAR2",
    "kleinanzeigen_ebaf256b-c6d2-4261-85e9-22c94f0bfc7f.jpg",
    title="Photo of a used unit, rear wall straight on, maker logo to MASTER 1",
)
P.source(
    "KFRONT",
    "kleinanzeigen_cf1b0334-52fa-48f7-aad2-506dbebf9f08.jpg",
    title="Photo of a used unit, front wall close by: PHONES jacks and LEVEL knob",
)
P.source("KLIT", "kleinanzeigen_6be54b22-b444-485a-87a0-4cfb2b84e27f.jpg", title="Photo of a used unit from above, switched on")
P.source(
    "KTOP",
    "kleinanzeigen_a05c196f-34d2-44f4-8136-33ac3bc08c6f.jpg",
    title="Photo of a used unit from above, switched off, evenly lit",
)
P.source(
    "KBACK",
    "kleinanzeigen_006cd86c-570e-4b82-b975-1da20148b9b3.jpg",
    title="Photo of a used unit from behind and above, daylight",
)
P.source("SADAPT", "DWR1571__22149.1568312326.webp", title="Shop photo: power supply DWR1571")
T, X, B, F, R = (
    P.drawing("work/deck.json", "TOP"),
    P.drawing("work/mixer.json", "MIX"),
    P.drawing("work/browser.json", "TOP"),
    P.drawing("work/frontv.json", "FRONT"),
    P.drawing("work/rearv.json", "REAR"),
)
top = lambda v, how, tol=0.15: drw(v, "TOP", how, tol)
mix = lambda v, how, tol=0.15: drw(v, "MIX", how, tol)
fro = lambda v, how, tol=0.15: drw(v, "FRONT", how, tol)
rear = lambda v, how, tol=0.15: drw(v, "REAR", how, tol)
flat = lambda v, how, tol=0.2: photo(v, "TOPR", how, tol)
hero = lambda v, how, tol=0.3: photo(v, "HERO", how, tol)

# ---- body ------------------------------------------------------------------------------------------------------------------------------------------
W, D, H, FOOT = (
    pub(553.0, "SPEC"),
    top(320, "outer line of the case in plan"),
    fro(44.7, "top line of the case above the desk"),
    fro(1.698, "lowest line of the case above the desk"),
)
DX = top(334.07, "jog, pads, keys and knobs of the right deck against the left one")
CX = 276.5
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SR2",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2017, "TOP", "manual (c) 2017"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
SINK = est(0.8, "depth of the smooth field in the front and rear wall: only the width of its step is drawn", 0.5)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.0, "line of the rounded edge", 0.2),
    published=dict(
        width_mm=pub(553, "SPEC"),
        depth_mm=pub(334.5, "SPEC", "with the cord hook at the rear and the knobs at the front"),
        height_mm=pub(65.1, "SPEC", "desk to the pointer of the highest knobs"),
        weight_kg=pub(3.7, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + rear(20.39, "pointer of the FX and EQ knobs above the top face"),
        overall_depth_mm=D
        + rear(7.592, "cord hook behind the rear wall")
        + top(7.502, "pointer of the front knobs before the front wall"),
        end_shape=dict(
            widest_at_z_mm=fro(20.35, "side outline"),
            top_edge_x_mm=fro(3.067, "side outline"),
            cut_away_from_z_mm=fro(17.06, "side outline"),
            cut_away_to_x_mm=fro(28.44, "side outline"),
            note="seen from the front: the ends lean out by 2 mm from the top edge down to z 20.3; below it the lower corner is cut away at 33 degrees to x 28.4",
        ),
    ),
    feet=dict(
        count=6,
        shape="square rubber pad 10.6 mm with a small round dome",
        centres_mm=[[59.5, 16.9], [493.46, 16.9], [276.48, 109.7], [276.48, 210.1], [59.5, 303.0], [493.46, 303.0]],
        note="x from the front and rear view; rows from the underside photo and the exploded view, +-1 mm",
    ),
    engine=dict(
        body_color="#2b2b2c",
        face_color="#1a1a1b",
        top_color="#17171a",
        legend_color="#e6e6e6",
        legend_dim_color="#c9c9c9",
        top_roughness=0.38,
        top_metalness=0.75,
    ),
)
P.materials = [
    dict(
        part="top plate DAH3177",
        material="aluminium sheet, black, brushed",
        finish="fine hairlines run left to right; printing white, grey and red",
        color="#17171a",
        src="ALU",
    ),
    dict(
        part="upper case DNK6738",
        material="ABS (est)",
        finish="fine matt grain on the walls and the rim; a smooth satin field in the front and the rear wall",
        color="#2b2b2c",
        src="HERO",
    ),
    dict(
        part="bottom tray DNK6739",
        material="ABS (est)",
        finish="black, fine matt grain; print light grey, sticker white",
        color="#1b1b1c",
        src="UBOT",
    ),
    dict(
        part="jog plate DAH3178",
        material="aluminium sheet",
        finish="spun, circular hairlines with bright fans",
        color="#a9a9aa",
        src="ALU",
    ),
]
P.specs = dict(
    power="power supply 12 V DC, 700 mA",
    audio="24 bit / 44.1 kHz",
    jog="rim 149 mm, touch top, lit ring in the middle",
    pads="16 rubber pads, RGB light",
    software="Serato DJ Pro",
    weight_kg=pub(3.7, "SPEC"),
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER 1 out, XLR pair", count=1),
    dict(panel="rear", what="MASTER 2 out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, 6.35 mm TRS jack pair", count=1),
    dict(panel="rear", what="CH 1 and CH 2 in, RCA pairs, line or phono", count=2),
    dict(panel="rear", what="MIC in, 6.35 mm jack", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="earth terminal", count=1),
    dict(panel="front", what="PHONES, 6.35 mm jack and 3.5 mm mini jack", count=2),
]
P.check("overall height: case, highest knob and feet", float(H) + float(20.39), 65.1, "SPEC", 0.5)
P.check("overall depth: case + cord hook + front knob", float(D) + 7.592 + 7.502, 334.5, "SPEC", 0.5)
P.check(
    "case depth on the straight render: 6.3280 px/mm along the width against 6.3306 px/mm along the depth",
    320.0 * 6.3306 / 6.3280,
    float(D),
    "TOPR",
    0.2,
)
P.check("line step of the tempo scale (a round 5 mm in the design)", float(60 / 12), 5.0, "TOP", 0.2)
P.check("step of the pads (a round 30 mm in the design)", float(89.99 / 3), 30.0, "TOP", 0.2)


# ---- helpers for the shapes ------------------------------------------------------------------------------------------------------------------------
def solids(*q, src, tol=0.2, base="top face", **k):
    return dict(kind=k.pop("kind", "solids"), solids=plain(list(q)), base=base, c=k.pop("c", "drw"), src=src, tol=tol, **plain(k))


def polar(r, a):
    return [
        round(r * math.sin(math.radians(a)), 3),
        round(-r * math.cos(math.radians(a)), 3),
    ]  # a counts clockwise from the rear edge


def disc(r, z, step=6):
    return [polar(r, a) for a in range(0, 360, step)]


def oblong(w, d, r=0.0, x=0.0, y=0.0, n=4):
    r = max(0.0, min(float(r), w / 2 - 0.001, d / 2 - 0.001))
    if r < 0.05:
        return [[round(x + a * w / 2, 3), round(y + b * d / 2, 3)] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n)), 3),
        ]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def ring(r0, r1, z0, z1):
    return [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def flutes(n, first, r_low, z_low, r_high, z_high, rho, **k):
    """round grooves cut into a turned body: the bottom of the groove runs from radius r_low at height z_low to r_high at z_high, groove radius rho"""
    lean = math.atan2(r_low - r_high, z_high - z_low)
    L = (z_high - z_low) / math.cos(lean)
    out = []
    for i in range(n):
        a = first + 360 * i / n
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        r = r_low + rho
        out.append(
            dict(
                cyl=[round(2 * rho, 3), round(L + 3, 3)],
                at=[round(r * s, 3), round(-r * c, 3), z_low],
                axis=[round(-math.sin(lean) * s, 5), round(math.sin(lean) * c, 5), round(math.cos(lean), 5)],
                cut=True,
                **k,
            )
        )
    return out


def rib(pts, w, **k):
    return dict(pts=pts, d=w, turn=90, **k)  # pts = [y toward the player, height]


# ---- case ------------------------------------------------------------------------------------------------------------------------------------------
def full(left):
    return [[round(x - float(W) / 2, 3), z] for x, z in left] + [
        [round(float(W) / 2 - x, 3), z] for x, z in reversed(left)
    ]  # left half -> whole outline, x from the middle


SIDE = [
    [28.44, 1.698],
    [26.97, 1.798],
    [25.61, 2.088],
    [24.3, 2.577],
    [23.03, 3.286],
    [1.608, 17.06],
    [0.709, 17.87],
    [0.3, 18.62],
    [0.04, 19.69],
    [0.00, 20.35],
    [2.068, 43.78],
    [2.238, 44.24],
    [2.447, 44.46],
    [2.797, 44.63],
    [3.067, 44.7],
]


def bend(p, q, n=4):
    """rounded corner between two straight lines (each two points, running toward and away from the corner)"""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p[0], p[1], q[0], q[1]
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    cx, cy = (a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d
    return [
        [
            round((1 - t) ** 2 * x2 + 2 * t * (1 - t) * cx + t * t * x3, 3),
            round((1 - t) ** 2 * y2 + 2 * t * (1 - t) * cy + t * t * y3, 3),
        ]
        for t in [i / n for i in range(n + 1)]
    ]


def field(bottom, low0, low1, side0, side1, roof, x_low, x_roof):
    """left half of the smooth field in the front or rear wall: bottom line, slanted line, side line, top line"""
    a, b, c, d = [[CX, bottom], [x_low, bottom]], [low0, low1], [side0, side1], [[x_roof, roof], [CX, roof]]
    return full(bend(a, b) + bend(b, c) + bend(c, d))


FF = [
    field(*q)
    for q in (
        (6.873, [26.41, 7.252], [6.483, 20.07], [5.374, 22.33], [6.693, 37.31], 39.53, 27.73, 9.11),
        (7.502, [26.76, 7.792], [6.823, 20.6], [6.003, 22.27], [7.322, 37.26], 38.9, 27.73, 9.11),
        (8.331, [27.21, 8.491], [7.272, 21.3], [6.833, 22.2], [8.141, 37.18], 38.07, 27.73, 9.11),
    )
]
FR = [
    field(*q)
    for q in (
        (5.844, [26.13, 6.233], [5.454, 19.53], [4.335, 21.81], [5.774, 38.31], 40.56, 27.46, 8.221),
        (6.503, [26.49, 6.783], [5.804, 20.08], [4.985, 21.76], [6.423, 38.26], 39.9, 27.46, 8.221),
        (7.522, [26.99, 7.672], [6.463, 20.88], [6.013, 21.79], [7.432, 37.98], 38.88, 27.52, 8.411),
    )
]
PLT = est(1.0, "the plate is a thin aluminium sheet on tape; its edge is not drawn", 0.4)
DECK = est(2.2, "usual wall of a moulded case", 0.8)
RIM = dict(
    x0=top(3.396, "inner edge of the case rim, left and right"), y0=top(1.398, "inner edge of the case rim, rear and front")
)
TRAY = est(2.5, "usual wall of a moulded tray", 0.8)
ub = lambda v, how, tol=1.0: photo(v, "UBOT", how, tol)  # underside photo, camera solved on the four edges and the feet
FWALL = ub(3.5, "front wall under the tray joint: y 316.5 to 320", 0.8)
TRAY_D = D - FWALL * 2
SEAM = photo(19.4, "ULEFT+URIGHT", "thin dark line on both ends, 2.3 mm over the upper edge of the slanted face", 0.4)
SEAM_W = photo(0.45, "ULEFT+URIGHT", "dark line on both ends", 0.2)


def halfpipe(t):
    """the tray seen from the front: bottom, cut-away ends and the rounding up to the seam in both ends, wall t"""
    low = [q for q in SIDE if q[1] <= 18.7] + [[0.17, 19.2]]
    a = math.radians(32.75)
    up = [[x + t * math.sin(a), z + t * math.cos(a)] if z > 3.2 else [x + t * 0.3, z + t] for x, z in low if z <= 17.1] + [
        [2.93, 19.2]
    ]
    return (
        full(list(reversed(low)))[:0]
        + [[round(x - float(W) / 2, 3), z] for x, z in reversed(low)]
        + [[round(float(W) / 2 - x, 3), z] for x, z in low]
        + [[round(float(W) / 2 - x, 3), round(z, 3)] for x, z in reversed(up)]
        + [[round(x - float(W) / 2, 3), round(z, 3)] for x, z in up]
    )


yc = float(D) / 2
wall = lambda x, z, dia, deep, face: dict(
    cyl=[dia, deep + 1],
    at=[round(x - float(W) / 2, 3), round(yc + 1, 3) if face == "front" else round(-yc - 1, 3), z],
    axis=[0, -1, 0] if face == "front" else [0, 1, 0],
    cut=True,
)
slab = lambda x, z, w, h, deep, face, r=0.0: dict(
    box=[w, h, deep + 1],
    r=r,
    at=[round(x - float(W) / 2, 3), round(yc + 1, 3) if face == "front" else round(-yc - 1, 3), z],
    axis=[0, -1, 0] if face == "front" else [0, 1, 0],
    cut=True,
)
S0 = float(SINK)
ROOM = [
    [-float(W) / 2 - 1, 0],
    [-float(W) / 2 - 1, 19.65],
    [-float(W) / 2 + 2.6, 19.65],
    [-float(W) / 2 + 4.1, 38],
    [float(W) / 2 - 4.1, 38],
    [float(W) / 2 - 2.6, 19.65],
    [float(W) / 2 + 1, 19.65],
    [float(W) / 2 + 1, 0],
]  # taken away between the front and the rear wall: the place of the tray, and the hollow inside
P.part(
    "bottom_case",
    "Upper case: front, rear and end walls with the rim round the top plate",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        rim_x=RIM["x0"],
        rim_y=RIM["y0"],
        pocket_w=W - RIM["x0"] * 2,
        pocket_d=D - RIM["y0"] * 2,
        pocket_depth=PLT + DECK,
        edge_r=fro(1.0, "line of the rounded edge all round", 0.2),
        front_field_top_z=fro(39.53, "outer line of the smooth field"),
        front_field_bottom_z=fro(6.873, "outer line of the smooth field"),
        front_field_step_w=fro(1.458, "outer line to the edge of the smooth field"),
        front_field_depth=SINK,
        rear_field_top_z=rear(40.56, "outer line of the smooth field"),
        rear_field_bottom_z=rear(5.844, "outer line of the smooth field"),
        rear_field_step_w=rear(1.678, "outer line to the edge of the smooth field"),
        rear_field_depth=SINK,
        front_knob_hole_dia=fro(16, "hole round each front knob"),
        front_wall_t=FWALL,
        end_wall_low_z=SEAM + SEAM_W / 2,
        seam_w=SEAM_W,
        end_wall_t=est(2.5, "usual wall of a moulded case", 0.8),
    ),
    profile=solids(
        dict(pts=full(SIDE), d=float(D)),
        dict(pts=FF[0], d=2 * S0, at=[0, yc, 0], cut=True),
        dict(pts=FR[0], d=2 * S0, at=[0, -yc, 0], cut=True),
        dict(box=[float(W - RIM["x0"] * 2), float(D - RIM["y0"] * 2), 10], r=1.0, at=[0, 0, float(H - PLT - DECK)], cut=True),
        dict(pts=ROOM, d=float(TRAY_D) + 0.4, cut=True),
        *[
            wall(x, z, dia, deep, "front")
            for x, z, dia, deep in (
                (193.49, 18.6, 16, 12),
                (359.47, 18.6, 16, 12),
                (124.48, 18.6, 11.2, 6),
                (154.49, 18.6, 7.602, 6),
            )
        ],
        *[
            wall(x, z, dia, deep, "rear")
            for x, z, dia, deep in (
                (109.52, 18.6, 13.41, 6),
                (237.51, 18.6, 14.18, 3),
                (251.51, 18.6, 14.18, 3),
                (301.5, 18.6, 14.18, 3),
                (315.51, 18.6, 14.18, 3),
                (406.5, 18.6, 14.18, 3),
                (420.49, 18.6, 14.18, 3),
                (244.51, 25.57, 8.511, 3),
                (308.51, 25.57, 8.511, 3),
                (413.5, 25.57, 8.511, 3),
                (276.51, 29.7, 16.15, 2),
                (345.01, 24.59, 22.18, 4),
                (371, 24.59, 22.18, 4),
            )
        ],
        slab(44.12, 17.73, 18.96, 12.81, 5, "rear", 1.1),
        slab(139.52, 17.65, 15.14, 14.15, 1.4, "rear", 1.0),
        slab(267.55, 17.09, 8.111, 5.414, 4, "rear", 0.4),
        slab(285.45, 17.09, 8.111, 5.414, 4, "rear", 0.4),
        slab(497.49, 18.1, 3.127, 7.132, 6, "rear", 0.6),
        src="FRONT+REAR+TOP",
        base="desk; x and y from the middle of the case",
        what="front outline pulled along the depth, then the smooth fields, the pocket for deck and plate, the room of the tray and the wall openings taken away",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine matt grain on the walls and the rim, smooth satin field in the front and the rear wall",
    maker_part="DNK6738",
    detail=[
        "The front and the rear wall carry a smooth field that follows the case outline. Three fine lines run round it: outer edge, foot of the step (0.64 mm further in) and the edge of the smooth field (0.8 mm further in at the front, 1.0 mm at the rear).",
        "A fine dark line runs 1 mm under the top edge along the front wall: the end of the edge rounding.",
        "Both ends lean out by 2 mm from the top edge down to z 20.3 and stop at z 19.65; a thin dark seam divides them from the tray, which goes on with a rounding and a face that is cut away at 33 degrees.",
        "The front and the rear wall run past the tray: seen from the end each shows as a rim 2.5 to 3.5 mm wide beside the slanted face, with a thin dark line between them.",
        "Both ends carry the maker's name in white print, middle at y 160 (blank zones on the left and the right face).",
    ],
    refs=[
        ("FRONT", "outline and lines of the front field"),
        ("REAR", "lines of the rear field and the openings"),
        ("HERO", "front wall, right end, rim"),
        ("EXPL", "the case from below, no. 1 of the panel unit"),
        ("SREAR", "rear wall"),
        ("ULEFT", "left end: seam, lettering, slanted face"),
        ("URIGHT", "right end"),
        ("PANG", "grain of the front corner and the step round the smooth field"),
        ("UBOT", "edge of the front wall from below"),
        ("UREAR", "rear wall of a used unit"),
    ],
    build=[
        "Extrude the front outline along the full depth and round all long edges 1 mm.",
        "Sink the smooth fields into the front and the rear wall, with the step round them.",
        "Cut the pocket for the deck and the top plate; a rim 0.4 mm (front, rear) and 1.3 mm (ends) wide stays.",
        "Cut the openings of the sockets, the switch and the front knobs.",
        "Take the lower part away for the tray.",
    ],
    unknown=["depth of the sunk fields", "wall thickness", "draft of the walls"],
)
GRIP = dict(
    x=ub(34.8, "inner edge of the grip: 517.2 and 33.7 on the two ends", 1),
    y0=photo(109.0, "UBOT+ENDRR", "rear end of the opening at its upper edge", 1),
    y1=photo(211.0, "UBOT+ENDRR", "front end of the opening at its upper edge", 1),
    top=photo(16.0, "ENDRR", "upper edge of the opening, 1.1 mm under the rounding of the end", 1),
)
HOLES = [
    (291.3, 41.1),
    (519.6, 16.2),
    (78.0, 20.5),
    (510.3, 101.5),
    (54.7, 114.0),
    (504.8, 174.5),
    (43.1, 209.1),
    (378.6, 209.9),
    (220.9, 215.7),
    (504.6, 312.8),
    (335.8, 306.2),
    (216.5, 306.1),
    (37.8, 308.0),
]
JOGS = [("left", 209.2, 130.8), ("right", 344.2, 135.3)]
WELL, POST, JWELL = (
    ub(8.5, "dark round holes, 18.6 px wide", 0.4),
    photo(22.5, "EXPL", "height of the posts inside the tray, four measured", 1),
    ub(11.0, "two wider holes with a bright screw head", 0.7),
)
JPOST = photo(5.2, "EXPL", "height of the two low posts inside the tray", 0.8)


def tray():
    t, w2, d2 = float(TRAY), float(W) / 2, float(D) / 2
    gx, gy = float(GRIP["x"]), (float(GRIP["y0"]) + float(GRIP["y1"])) / 2 - d2
    gl, gz = float(GRIP["y1"]) - float(GRIP["y0"]), float(GRIP["top"]) - 1.698
    out = [dict(pts=[[x, round(z - 1.698, 3)] for x, z in halfpipe(t)], d=float(TRAY_D))]
    for s in (-1, 1):
        out.append(
            dict(
                pts=[
                    [round(s * (w2 - x), 3), z]
                    for x, z in ((gx + 2.5, 0), (28.44, 0), (23.03, 1.588), (1.608, 15.36), (1.3, 16.6), (gx + 2.5, 16.6))
                ][::s],
                d=gl + 5,
                at=[0, gy, 0],
            )
        )
    for s in (-1, 1):
        out.append(dict(box=[gx + 6, gl, gz + 1], r=5.5, at=[round(s * (w2 - (gx - 6) / 2), 3), gy, -1], cut=True))
    for x, y in HOLES:
        out.append(dict(cyl=[11.0, t + 2], at=[round(x - w2, 2), round(y - d2, 2), -1], cut=True))
    for _, x, y in JOGS:
        out.append(dict(cyl=[12.0, t + 2], at=[round(x - w2, 2), round(y - d2, 2), -1], cut=True))
    p, q = float(POST), float(JPOST)
    for x, y in HOLES:
        out.append(
            dict(
                rz=[[4.25, 0], [5.85, 0], [5.85, t + p], [1.7, t + p], [1.7, p], [4.25, p], [4.25, 0]],
                at=[round(x - w2, 2), round(y - d2, 2), 0],
            )
        )
    for _, x, y in JOGS:
        out.append(
            dict(
                rz=[[5.5, 0], [6.5, 0], [6.5, t + q], [1.7, t + q], [1.7, q], [5.5, q], [5.5, 0]],
                at=[round(x - w2, 2), round(y - d2, 2), 0],
            )
        )
    for s in (-1, 1):
        out += [dict(box=[0.8, 85, 0.5], at=[round(s * (w2 - x), 2), 0.5, round(gz - 0.5, 2)]) for x in (5, 9, 13, 17, 21)]
    return out


P.part(
    "bottom_tray",
    "Bottom tray with a hand grip at each end",
    "panel",
    dict(w=W - fro(0.17, "side outline at the seam", 0.2) * 2, d=TRAY_D, h=SEAM - SEAM_W / 2 - FOOT),
    dims=dict(
        wall_t=TRAY,
        slant_deg=fro(32.75, "slanted line of the side outline", 0.5),
        slant_top_z=fro(17.06, "upper end of the slanted face"),
        slant_low_x=fro(28.44, "the flat underside begins, from each end"),
        seam_z=SEAM,
        grip_y0=GRIP["y0"],
        grip_y1=GRIP["y1"],
        grip_len_low=photo(97, "ENDRR", "opening at the lower edge of the slanted face", 1.5),
        grip_reach=GRIP["x"],
        grip_top_z=GRIP["top"],
        grip_corner_r=ub(5.5, "inner corners of the opening", 1.5),
        grip_rib_count=photo(5, "EXPL", "fine ribs in the grip, counted on the underside sketch", 0),
        grip_rib_y0=photo(118, "EXPL", "first rib", 3),
        grip_rib_y1=photo(203, "EXPL", "last rib", 3),
        well_dia=WELL,
        well_depth=POST,
        well_count=ub(13, "counted; the sketch in the service manual shows the same", 0),
        post_dia=photo(11.7, "EXPL", "posts inside the tray", 0.6),
        jog_well_dia=JWELL,
        jog_well_depth=JPOST,
        jog_well_count=ub(2, "counted", 0),
        screw_hole_dia=est(3.4, "clears a 3 mm screw", 0.3),
    ),
    profile=solids(
        *tray(),
        src="FRONT+UBOT+EXPL",
        tol=1,
        base="underside of the tray, 1.70 mm above the desk",
        what="tray seen from the front, pulled along the depth; grips cut in, then the posts with their wells",
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#1b1b1c",
    finish="black, fine matt grain; the slanted faces shine a little when lit from below",
    maker_part="DNK6739",
    detail=[
        "Lies between the front and the rear wall of the upper case; the joint is a fine line 3.5 mm behind the front edge.",
        "At both ends its edge is rounded (z 19.2 down to 17.1), then a flat face runs down at 33 degrees to the underside.",
        "Each end has a hand grip 102 mm long, middle at y 160: it is cut through the slanted face and 6 mm into the flat underside; five fine ribs run along its roof.",
        "Thirteen screws 3 x 10 mm stand 22.5 mm deep in round wells 8.5 mm wide, so the wells look black; two screws 3 x 8 mm hold the jog bearings, 5 mm deep in wells 11 mm wide: their heads are seen.",
        "No vents: the underside has no other openings.",
        "Light print and a white sticker in the rear corner under the right deck (bottom_print, serial_sticker).",
        "Inside: fine ribs, 1 mm high, divide the floor into fields (EXPL).",
    ],
    refs=[
        ("UBOT", "the whole underside of a used unit: wells, feet, grips, print"),
        ("ENDRR", "the grip in the right end of the sister unit, clearly lit"),
        ("ULEFT", "slanted face and seam"),
        ("EXPL", "no. 42, from above, and the small view of the underside"),
        ("FRONT", "slanted ends and bottom line"),
        ("LIST", "part list, no. 42"),
    ],
    build=[
        "Extrude the tray outline between the two walls.",
        "Cut a hand grip into each end: box with 5.5 mm inner corners, its ends flare 2.5 mm outward toward the top.",
        "Cut the wells, put a post round each.",
        "Stick the feet on, then the print and the sticker.",
    ],
    unknown=["depth of the grips: the roof is taken from the upper edge of the opening", "wall thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=fro(10.6, "width of the pad"), d=fro(10.6, "the exploded view shows a square pad", 0.6), h=FOOT),
    dims=dict(
        dome_dia=fro(9, "dome in the front view"),
        dome_tip_dia=fro(4.665, "flat end of the dome"),
        pad_t=est(0.35, "pad edge above the dome", 0.2),
    ),
    profile=solids(
        dict(cyl=[4.665, 0.45], bevel=0.2),
        dict(rz=[[2.6, 0.25], [4.5, 0.55], [4.5, 1.2], [2.6, 1.2]]),
        dict(box=[10.6, 10.6, 0.7], r=0.8, at=[0, 0, 1.0]),
        src="FRONT",
        base="desk",
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    maker_part="VEB1349",
    detail=[
        "Square pad stuck to the tray with a flat round dome that touches the desk.",
        "The two middle feet end 0.3 mm above the desk in the drawing.",
    ],
    refs=[
        ("UBOT", "five of the six pads are seen, 10.3 to 11.4 mm wide"),
        ("EXPL", "no. 12: six square pads and their places"),
        ("FRONT", "side view"),
        ("LIST", "part list, no. 12"),
    ],
    build=["Square pad 0.7 mm thick with 0.8 mm corners.", "Low dome under it."],
)


def screw(id, name, head, h, number, refs, colour="#151516", cross=None, **k):
    c = cross or float(head) * 0.55
    P.part(
        id,
        name,
        "screw",
        dict(dia=head, h=h),
        dims=dict(cross_w=est(round(c, 2), "cross recess of a pan head this size", 0.5), **k.pop("dims", {})),
        profile=solids(
            dict(
                rz=[
                    [float(head) / 2, 0],
                    [float(head) / 2, float(h) * 0.35],
                    [float(head) / 2 * 0.86, float(h) * 0.75],
                    [float(head) / 2 * 0.5, float(h)],
                ]
            ),
            *[dict(box=[c, 0.8, 3], at=[0, 0, float(h) - 0.7], turn=a, cut=True) for a in (0, 90)],
            src=k.pop("src", "REAR"),
            base="surface under the head",
        ),
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish="black plated",
        maker_part=number,
        refs=refs,
        build=["Pan head with a cross recess, no. 1 or 2."],
        **k,
    )


screw(
    "screw_3x10",
    "Bottom screw 3 x 10 mm",
    photo(4.7, "REARR", "head of the same screw type BPZ30P at the rear sockets, straight from behind", 0.3),
    est(1.8, "usual head height", 0.4),
    "BPZ30P100FTB",
    [
        ("EXPL", "no. 56, thirteen places"),
        ("UBOT", "the thirteen wells"),
        ("REARR", "the same type, 8 mm long, at the rear sockets"),
        ("LIST", "part list, no. 56"),
    ],
    src="EXPL",
    dims=dict(thread=pub(3.0, "LIST", "BPZ30P100: 3.0 mm thread, 10 mm long"), length=pub(10.0, "LIST", "BPZ30P100")),
)
screw(
    "screw_3x8",
    "Bottom screw 3 x 8 mm",
    photo(5.2, "REARR", "head of the same screw type BBZ30P at the USB socket, straight from behind", 0.3),
    est(1.8, "usual head height", 0.4),
    "BBZ30P080FTB",
    [
        ("EXPL", "no. 53, two places"),
        ("UBOT", "both heads show in their wells"),
        ("REARR", "the same type, 6 mm long, at the USB socket"),
        ("LIST", "part list, no. 53"),
    ],
    src="EXPL",
    dims=dict(thread=pub(3.0, "LIST", "BBZ30P080: 3.0 mm thread, 8 mm long"), length=pub(8.0, "LIST", "BBZ30P080")),
)

# ---- print and sticker on the underside: x as on the top (seen from below it runs from right to left), rear edge up ---------------------------------
UPR = [
    ("maker logo: leave blank", 489.1, 422.5, 43.4, 54.8, 0),
    ("DJ CONTROLLER", 489.5, 459.6, 59.1, 62.8, 1),
    ("MODEL", 455.2, 443.1, 59.1, 62.8, 1),
    ("DDJ-SR2", 441.3, 425.6, 59.1, 62.8, 1),
    ("CONTRÔLEUR POUR DJ", 489.3, 447.0, 64.8, 68.7, 1),
    ("MODÈLE", 444.3, 429.0, 64.8, 68.7, 1),
    ("DDJ-SR2", 427.1, 411.1, 64.8, 68.7, 1),
    ("12 V (direct current sign) 700 mA", 489.1, 463.1, 73.5, 76.8, 1),
    ("MADE IN MALAYSIA", 489.1, 458.6, 81.1, 84.3, 1),
    ("FABRIQUÉ EN MALAISIE", 489.1, 452.0, 85.3, 88.9, 1),
    ("approval mark, square", 435.7, 429.3, 92.9, 99.6, 0),
    ("approval mark, letters", 424.7, 416.3, 93.1, 99.4, 0),
    ("approval mark, triangle", 411.6, 403.4, 93.1, 99.4, 0),
    ("approval mark, two letters", 399.1, 389.9, 93.1, 99.3, 0),
    ("crossed-out bin with a bar", 384.4, 378.8, 92.6, 100.5, 0),
    ("AlphaTheta Corporation", 353.4, 313.8, 45.5, 48.7, 1),
    ("address, line 1", 367.7, 314.0, 51.9, 54.4, 1),
    ("address, line 2", 338.6, 314.1, 55.7, 57.8, 1),
    ("address, line 3", 354.9, 313.8, 58.9, 61.3, 1),
    ("rule", 369.9, 313.4, 64.5, 65.0, 1),
    ("AlphaTheta EMEA Limited", 357.4, 313.6, 67.9, 70.9, 1),
    ("address, line 1", 364.1, 314.0, 75.0, 77.4, 1),
    ("address, line 2", 350.4, 314.0, 78.6, 81.0, 1),
    ("address, line 3", 362.7, 313.6, 82.1, 84.4, 1),
    ("rule", 370.2, 313.6, 87.2, 87.7, 1),
    ("DESIGNED BY ALPHATHETA IN JAPAN", 369.5, 313.8, 90.9, 93.7, 1),
    ("CONÇU PAR ALPHATHETA AU JAPON", 369.5, 313.8, 95.3, 98.4, 1),
    ("radio notice, line 1", 423.8, 322.3, 103.7, 105.5, 1),
    ("radio notice, line 2", 423.8, 343.4, 106.7, 108.5, 1),
    ("radio notice, line 3", 423.8, 341.9, 109.6, 111.4, 1),
    ("class note in the small box", 338.8, 315.9, 109.8, 111.6, 1),
]
UFR = [(425.2, 313.4, 101.6, 113.4), (341.4, 313.4, 106.9, 113.4)]  # frame round the notice, small box in its corner


def under_bars():
    bar = lambda x0, x1, y0, y1: dict(
        box=[round(abs(x0 - x1), 2), round(y1 - y0, 2), 0.02],
        at=[round((x0 + x1) / 2 - 401.65, 2), round(-(y0 + y1) / 2 + 78.4, 2), 0],
        colour="#b4b4b2",
    )
    out = [bar(x0, x1, y0, y1) for _, x0, x1, y0, y1, n in UPR if n]
    for x0, x1, y0, y1 in UFR:
        out += [bar(x0, x1, y0, y0 + 0.5), bar(x0, x1, y1 - 0.5, y1), bar(x0, x0 - 0.5, y0, y1), bar(x1 + 0.5, x1, y0, y1)]
    return out + [
        dict(box=[66.6, 0.02, 0.02], at=[64.15, 34.99, 0], colour="#1b1b1c")
    ]  # the blank zone of the logo: only its upper edge, so that the field has its full depth


P.part(
    "bottom_print",
    "Light print on the underside",
    "label",
    dict(w=ub(176.5, "x 313.4 to 489.9", 0.6), d=ub(70.0, "y 43.4 to 113.4", 0.5), h=est(0.02, "printed on the tray", 0.02)),
    dims=dict(
        capital_h_large=ub(3.7, "model lines", 0.4),
        capital_h_small=ub(2.3, "address lines", 0.4),
        rule_t=ub(0.5, "rules and frame", 0.2),
    ),
    profile=solids(
        *under_bars(),
        src="UBOT",
        c="photo",
        tol=0.6,
        base="underside of the tray",
        what="each printed line as a bar of its size; the words are in printed",
    ),
    look=dict(type="label"),
    material="printing",
    colour="#b4b4b2",
    finish="matt light grey",
    printed=[f"{t}: x {x0} to {x1}, y {y0} to {y1}" for t, x0, x1, y0, y1, _ in UPR]
    + [f"frame line 0.5 mm: x {x0} to {x1}, y {y0} to {y1}" for x0, x1, y0, y1 in UFR],
    refs=[("UBOT", "the print, readable in its large lines", [150, 135, 550, 310])],
    detail=[
        "Reads upright when the rear edge is up: the left block begins at x 489.5 and runs toward smaller x, the right block ends at x 313.8.",
        "The small address and notice lines are only grey lines on the photo; their words are not known.",
        "Unit sold after 2020; older units name an earlier company in the same places.",
    ],
    build=[
        "Flat print, letters of a plain sans font set to the given boxes.",
        "Leave the logo zone and the approval marks blank.",
    ],
    unknown=["words of the small lines"],
)
P.part(
    "serial_sticker",
    "White sticker with the serial number",
    "label",
    dict(w=ub(52.2, "x 437.7 to 489.9", 0.5), d=ub(22.1, "y 91.0 to 113.1", 0.5), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(
        corner_r=ub(1.0, "corners", 0.5),
        code_w=ub(44.0, "bar code, x 441.5 to 485.5", 1),
        code_h=ub(3.0, "bar code, y 101.7 to 104.7", 0.7),
    ),
    profile=solids(
        dict(box=[52.2, 22.1, 0.1], r=1.0),
        dict(box=[44, 3.0, 0.02], at=[-0.3, -1.15, 0.1], colour="#77776f"),
        *[
            dict(box=[w_, 0.9, 0.02], at=[x_, y_, 0.1], colour="#8a8a82")
            for w_, x_, y_ in ((11, 1.0, 7.0), (36, 0.5, 3.3), (14, 3.0, -4.8), (30, 1.0, -7.4))
        ],
        src="UBOT",
        c="photo",
        tol=0.6,
        base="underside of the tray",
    ),
    look=dict(type="label"),
    material="paper or film sticker",
    colour="#d8d8d0",
    finish="matt off-white, grey print",
    printed=[
        "bar code: x 485.5 to 441.5, y 101.7 to 104.7",
        "four lines of small text with a serial number: use made-up characters",
    ],
    refs=[("UBOT", "the sticker", [155, 245, 280, 305])],
    build=["Thin rounded rectangle, bar code and text lines."],
)

# ---- top plate --------------------------------------------------------------------------------------------------------------------------------------
P.part(
    "top_cover",
    "Top plate, brushed aluminium",
    "plate",
    dict(
        w=top(544.61, "outer line of the plate, 4.20 to 549.40"), d=top(315.61, "outer line of the plate, 2.20 to 318.15"), h=PLT
    ),
    dims=dict(
        corner_r=top(0.5, "corner of the plate outline", 0.2), gap=top(0.8, "dark line round the plate: plate edge to case rim")
    ),
    look=dict(type="plate"),
    material="aluminium sheet, black, brushed",
    colour="#17171a",
    finish="fine hairlines run left to right, satin; printing white, grey and red",
    maker_part="DAH3177",
    detail=[
        "Lies in the pocket of the upper case on two tape sheets, level with the case rim; a 0.8 mm dark line runs round it.",
        "Every key has two openings: a wider one in this plate and 0.4 to 0.6 mm further in the opening of the black case deck under it.",
        "The hairlines run left to right over the whole plate, also under the printing.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("TOPR", "surface and printing"),
        ("ALU", "the maker names the material"),
        ("CFX", "hairlines at close range"),
        ("EXPL2", "no. 28, plate and tape sheets 32 and 33"),
    ],
    build=[
        "Sheet with the outline above, 0.5 mm corners.",
        "Cut the slots and openings listed in assembly.json (each with its own corner radius).",
        "Anisotropic brushed metal, hairlines left to right, then the printing as a film 0.02 mm above.",
    ],
    unknown=["sheet thickness"],
)

# ---- jog wheel -------------------------------------------------------------------------------------------------------------------------------------
JRO, JOPEN = [("TOP", "plan"), ("HERO", "side view at an angle"), ("CJOG", "from above"), ("EXPL2", "exploded view")], 156.8
P.part(
    "jog_ring",
    "Bright ring round the jog wheel",
    "ring",
    dict(dia=top(155.13, "outer circle of the raised part (F191)"), h=rear(1.199, "top of the ring above the top face")),
    dims=dict(
        opening_dia=top(JOPEN, "hole in the top plate, dark line round the ring (F801)"),
        inner_dia=top(151, "inner circle (F198)"),
        flange_dia=flat(156.69, "grey flange that fills the hole of the plate"),
        top_edge_dia=top(152.79, "outer edge of the narrow top face (F195)"),
    ),
    profile=solids(
        dict(
            rz=[
                [75.5, -1.0],
                [78.34, -1.0],
                [78.34, 0],
                [77.57, 0],
                [77.57, 0.36],
                [77.4, 0.58],
                [76.69, 1.129],
                [76.4, 1.199],
                [75.82, 1.199],
                [75.62, 1.129],
                [75.5, 0.95],
                [75.5, -1.0],
            ]
        ),
        src="REAR+TOP",
        what="turned ring, [radius, height above the top face]",
    ),
    look=dict(type="ring"),
    material="ABS, painted silver (est)",
    colour="#9c9c9d",
    finish="smooth, satin, bright upper edge",
    maker_part="DNK6619",
    detail=[
        "A flat flange, level with the plate, then a rounded shoulder that falls outward; the narrow top edge catches the light.",
        "Inside it a dark gap 1.0 mm wide, then the rim of the jog wheel.",
    ],
    refs=JRO + [("LIST2", "part list, no. 39")],
    build=["Turn the outline.", "Two or three tabs under it hold it in the case (EXPL2)."],
    unknown=["material and the tabs below the panel"],
)
SC = [-0.32, 360 / 23]


def scoop(a):
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
    t = math.radians(12.72)
    return dict(
        rz=[[6.046, 0], [32.5, 10.0]],
        at=[round(67.35 * s, 3), round(-67.35 * c, 3), 15.895],
        axis=[round(math.cos(t) * s, 5), round(-math.cos(t) * c, 5), round(math.sin(t), 5)],
        cut=True,
    )


P.part(
    "jog_rim",
    "Jog wheel rim with 23 finger scoops",
    "jog",
    dict(dia=top(149, "widest circle (F780)"), h=rear(14.99, "top of the rim above the top face")),
    dims=dict(
        plate_seat_dia=top(127.03, "edge of the seat of the aluminium plate (F201)"),
        flat_ring_outer_dia=top(131.58, "outer edge of the flat top ring (F279)"),
        chamfer_dia=top(133.18, "foot of the rounding (F447)"),
        scoop_count=top(23, "counted in the drawing", 0),
        scoop_step_deg=top(15.652, "step of the scoops", 0.02),
        first_scoop_deg=top(-0.32, "turn of the scoop at the rear", 0.05),
        scoop_top_w=top(8.66, "inner edge of a scoop (F435)"),
        scoop_top_r=top(68.1, "inner edge of a scoop"),
        scoop_bottom_w=top(12.94, "outer edge of a scoop (F668)"),
        scoop_lip_h=rear(1.728, "lowest point of a scoop above the top face"),
        scoop_end_h=rear(9.99, "foot of the end face of a scoop"),
    ),
    profile=solids(
        dict(
            rz=[
                [60, 0],
                [74.5, 0],
                [74.5, 1.199],
                [74.32, 2.387],
                [74.12, 3.217],
                [66.59, 14.57],
                [66.28, 14.84],
                [65.79, 14.99],
                [63.48, 14.99],
                [63.48, 13.9],
                [60, 13.9],
                [60, 0],
            ]
        ),
        *[scoop(SC[0] + i * SC[1]) for i in range(23)],
        src="REAR+TOP",
        rz=[[74.5, 0], [74.5, 1.199], [74.32, 2.387], [74.12, 3.217], [66.59, 14.57], [65.79, 14.99], [0, 14.99]],
        kind="revolve",
        what="turned ring; each scoop is cut by a flat cone (axis point 67.35 mm from the middle and 15.9 high, axis rising 12.7 degrees outward, radius 6.05 growing 2.645 mm for each mm), fitted to the drawn edges with 0.06 mm error",
    ),
    look=dict(type="jog_wheel", top="aluminium plate", rim="silver plastic with 23 scoops"),
    material="ABS, painted silver",
    colour="#8b8b8c",
    finish="fine metallic paint, satin; flat top ring brighter with a coarse sparkle",
    maker_part="DNK6737",
    motion=dict(type="turn", axis="z", free=True),
    detail=[
        "Conical side, 34 degrees off the vertical, with 23 scoops for the fingers; the lower edge runs in soft waves where the scoops leave it.",
        "Each scoop ends at the top in a small flat face with a straight upper edge.",
        "A flat silver ring 2.3 mm wide frames the aluminium plate.",
    ],
    refs=JRO + [("REAR", "side view"), ("LIST2", "part list"), ("CPADS", "rim at close range")],
    build=[
        "Turn the outline.",
        "Cut one scoop with the cone given in the profile, copy it 23 times round the axis.",
        "Round the edges of the scoops 0.3 mm.",
    ],
    unknown=["the inside"],
)
P.part(
    "jog_plate",
    "Jog top plate, spun aluminium",
    "platter",
    dict(dia=top(126.1, "outer circle (F199)"), h=est(0.8, "thin sheet; the edge is not drawn", 0.3)),
    dims=dict(
        hole_dia=flat(59.64, "where the bright edge of the middle dish begins", 0.3), gap=top(0.27, "dark line round the plate")
    ),
    profile=solids(
        dict(rz=[[29.82, 0], [63.05, 0], [63.05, 0.7], [62.95, 0.8], [29.82, 0.8], [29.82, 0]]), src="TOP", base="seat in the rim"
    ),
    look=dict(type="platter"),
    material="aluminium sheet",
    colour="#a9a9aa",
    finish="spun: fine circular hairlines, bright fans of light at rest",
    maker_part="DAH3178",
    detail=[
        "Touch surface; lies level with the flat ring of the rim.",
        "Eight light and dark fans run from the middle outward, as on every spun disc: made by the hairlines, not printed.",
    ],
    refs=[("ALU", "the maker names the material"), ("CJOG", "hairlines"), ("TOPR", "from above"), ("EXPL2", "no. of the plate")],
    build=["Flat ring.", "Spun metal: anisotropic shader with circular tangents."],
    unknown=["sheet thickness"],
)
P.part(
    "jog_hub",
    "Dish in the middle of the jog plate",
    "ring",
    dict(
        dia=flat(59.64, "outer edge of the dish", 0.3),
        h=photo(
            1.9, "HERO", "outer edge stands 1.7 mm over the inner edge, from the offset of the two ellipses, 0.2 mm bead", 0.3
        ),
    ),
    dims=dict(
        inner_dia=flat(46.95, "inner edge of the dish, outer edge of the lit ring", 0.3),
        bead_w=flat(0.5, "bright line round the dish", 0.15),
    ),
    profile=solids(
        dict(rz=[[23.42, -0.8], [29.82, -0.8], [29.82, 1.8], [29.57, 1.9], [29.32, 1.8], [23.42, 0.1], [23.42, -0.8]]),
        src="HERO",
        tol=0.3,
        base="inner edge of the dish",
        c="photo",
    ),
    look=dict(type="ring"),
    material="aluminium or metal-coated plastic",
    colour="#b4b4b5",
    finish="spun, polished",
    maker_part="DNK6616",
    detail=[
        "Shallow funnel: falls 1.7 mm from the plate to the lit ring.",
        "A bright bead 0.5 mm wide separates it from the plate.",
    ],
    refs=[("HERO", "dish at an angle"), ("CJOG", "from above"), ("EXPL2", "jog centre")],
    build=["Turn the outline."],
    unknown=["whether it is one piece with the plate"],
)
P.part(
    "jog_light",
    "Lit ribbed ring round the jog display",
    "ring",
    dict(
        dia=flat(46.95, "outer edge of the red ring", 0.3),
        h=est(
            3.0,
            "at an angle only its outer wall is seen at the rear and the edge of the display at the front: it falls about as deep as it is wide",
            1,
        ),
    ),
    dims=dict(
        inner_dia=flat(40.56, "edge of the display disc", 0.3),
        rib_count=flat(120, "ribs counted on 90 degrees: 30", 2),
        rib_w=flat(0.5, "light bars between dark lines", 0.15),
    ),
    profile=solids(
        dict(
            rz=[[19.58, 0], [23.42, 0], [23.42, 3.0], [23.17, 3.0], [20.18, 0.4], [19.58, 0.4], [19.58, 0]],
            colour="#ff161a",
            glow=1.2,
        ),
        *[
            dict(box=[0.16, 4.4, 0.16], at=polar(21.73, a) + [1.72], axis=[0, 0, 1], turn=a, colour="#8f0a10")
            for a in range(0, 360, 12)
        ],
        src="HERO",
        c="photo",
        tol=0.8,
        base="foot of the ring",
    ),
    look=dict(type="ring"),
    material="clear plastic, frosted",
    colour="#ff161a",
    finish="fine radial ribs",
    light=dict(
        colour="#ff161a",
        what="red on both decks in the maker pictures; lights while the deck is loaded",
        unlit="#8d8d8f",
        unlit_look="switched off a ring of frosted, half-clear plastic, middle grey, its ribs light and dark",
    ),
    detail=[
        "120 fine ribs run from the dish down to the display.",
        "The narrow side of the display disc is lit too: a ribbed strip 1.1 mm high.",
    ],
    refs=[("HERO", "ribs at an angle"), ("CJOG", "ribs from above"), ("M13", "what the light means")],
    build=["Turn the cone, model one rib and copy it 120 times.", "Emission red."],
    unknown=["depth"],
)
P.part(
    "jog_display",
    "Jog display, black round window",
    "display",
    dict(dia=flat(40.56, "edge of the black disc", 0.3), h=photo(1.1, "HERO", "lit edge under the black face", 0.4)),
    dims=dict(
        outer_ring_r0=flat(14.13, "inner edge of the outer segments", 0.15),
        outer_ring_r1=flat(16.53, "outer edge of the outer segments", 0.15),
        inner_ring_r0=flat(10.21, "inner edge of the inner segments", 0.15),
        inner_ring_r1=flat(11.81, "outer edge of the inner segments", 0.15),
        segments=flat(12, "counted, both rings", 0),
        gap=flat(0.47, "dark line between two segments", 0.1),
    ),
    profile=solids(
        dict(cyl=[40.56, 0.9], colour="#ff3a3c", glow=0.8),
        dict(cyl=[40.56, 0.2], at=[0, 0, 0.9], bevel=0.08, colour="#08080a"),
        src="CJOG",
        c="photo",
        tol=0.4,
        base="underside of the disc",
    ),
    look=dict(type="display"),
    material="clear plastic, printed black from behind",
    colour="#08080a",
    finish="glossy",
    light=dict(
        colour="#e8e8e8",
        what="two rings of 12 light segments: outer = playing position (white), inner = position in the sample or in the loop",
        unlit="#d6d4cf",
        unlit_look="switched off the 24 segments are pale grey-white fields on the black disc, well seen in daylight",
    ),
    maker_part="DAH3179",
    detail=[
        "Two rings of twelve segments each, cut by dark lines at every 30 degrees, one of them pointing to the rear.",
        "Unlit the segments are light grey print.",
    ],
    refs=[("CJOG", "segments"), ("HERO", "at an angle"), ("M13", "what the segments show")],
    build=["Black glossy disc 1.1 mm thick with a lit red edge.", "Print the segments 0.05 mm above."],
    unknown=["thickness"],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------------------------------------
KBLACK, KTOP, POINT = "#232324", "#5b5b5c", "#f2f2f2"
KBUILD = [
    "Turn the outline (profile rz).",
    "Cut the 12 round grooves with leaning cylinders and notch the top edge with 12 steeper ones.",
    "Put the white pointer on as a bar that runs over the rear edge and down the side; round its ends.",
    "Grey the flat top, keep the side black, matt.",
]


def fluted(
    id,
    name,
    number,
    sk,
    base,
    body,
    topr,
    h,
    notch,
    top_notch,
    rho,
    bar,
    bw,
    shows,
    src="REAR+MIX",
    n=12,
    first=0,
    neck=2.7,
    detail=(),
    **k,
):
    """sk: skirt [radius, height]..., base: where the grooves begin [radius, height], body: the rest of the side as [radius of the ridges, height]"""
    rz = [[neck, 0], [neck, sk[0][1]]] + sk + base + body + [topr, [0, topr[1]]]
    cuts = flutes(n, first, notch[0], notch[1], notch[2], notch[3], rho)
    if top_notch:
        cuts += flutes(n, first, body[-1][0] - (body[-1][0] - notch[2]) + 0.12, topr[1] - 0.75, top_notch, topr[1], rho)
    parts = (
        [dict(rz=rz)] + cuts + [dict(cyl=[2 * min(topr[0], top_notch or topr[0]) - 0.02, 0.03], at=[0, 0, topr[1]], colour=KTOP)]
    )
    if bar:
        r0, r1, z1 = bar
        e, f = topr[0], topr[1]
        parts.append(
            rib(
                [
                    [r0, f - 0.6],
                    [r0, float(h) - 0.12],
                    [r0 - 0.15, float(h)],
                    [-e - 0.15, float(h)],
                    [-e - 0.62, float(h) - 0.35],
                    [-r1, z1],
                    [-r1 + 1.0, z1],
                    [-e + 0.4, f - 0.6],
                ],
                bw,
                colour=POINT,
                round=0.12,
            )
        )
    big = 2 * max(q[0] for q in sk + base)
    dims = dict(
        skirt_dia=rear(round(2 * sk[0][0], 2), "skirt"),
        skirt_gap=rear(sk[0][1], "the skirt ends above the plate"),
        neck_dia=rear(round(2 * neck, 2), "neck seen under the skirt", 0.3),
        body_dia_low=rear(round(2 * base[-1][0], 2), "foot of the grooves"),
        top_dia=mix(round(2 * topr[0], 2), "ridges of the flat top"),
        top_h=rear(topr[1], "flat top above the plate"),
        groove_count=mix(n, "counted", 0),
        groove_radius=mix(rho, "arc of the groove ends", 0.25),
        groove_first_deg=mix(first, "first groove against the pointer", 1),
        groove_foot_r=mix(round(notch[0], 2), "bottom of a groove at its foot"),
        groove_top_r=mix(round(notch[2], 2), "bottom of a groove at the top edge"),
        hole_dia=est(7.0, "hidden under the skirt", 1),
    )
    if bar:
        dims.update(
            pointer_w=mix(bw, "width of the bar"),
            pointer_len=mix(round(bar[0] + bar[1], 2), "length of the bar in plan"),
            pointer_past_middle=mix(bar[0], "end of the bar in front of the middle"),
            pointer_rise=rear(round(float(h) - topr[1], 2), "bar above the flat top"),
            pointer_foot_h=photo(bar[2], "REARR", "lower end of the bar on the rear side", 0.4),
        )
    return P.part(
        id,
        name,
        k.pop("kind", "knob"),
        dict(dia=mix(round(big, 2), "outer circle"), h=h),
        dims=dims,
        profile=solids(
            *parts,
            src=src,
            rz=rz[1:],
            kind="revolve",
            what="turned body [radius of the ridges, height above the plate], 12 grooves cut by leaning cylinders",
        ),
        look=dict(type=k.pop("type", "knob"), cap_color=KBLACK, pointer="bar" if bar else "none"),
        material="ABS (est)",
        colour=KBLACK,
        finish="matt black, flat top dark grey, pointer white",
        motion=k.pop("motion", dict(type="turn", from_deg=-150, to_deg=150, note="end dashes of the scale at 150 degrees")),
        maker_part=number,
        refs=shows,
        detail=list(detail)
        or [
            "The grooves begin above the skirt with a rounded end and notch the edge of the flat top.",
            "The white bar runs from just past the middle over the rear edge and down the side, 0.5 mm proud.",
            "The skirt ends 1.2 mm above the plate; the neck is seen in the gap.",
        ],
        build=k.pop("build", KBUILD),
        unknown=["inside and shaft"],
        **k,
    )


KR = [("REAR", "side view"), ("MIX", "plan"), ("HERO", "grooves and skirt"), ("CSW", "pointer and flat top from above")]
fluted(
    "knob",
    "EQ and FX knob",
    "DAA1361",
    [[8.001, 1.199], [8.001, 2.397]],
    [[6.748, 2.997], [6.648, 4.136]],
    [[6.563, 5.124], [6.203, 9.929], [5.944, 14.65], [5.749, 19.38]],
    [5.224, 19.9],
    rear(20.39, "pointer of the knobs above the top face"),
    [6.263, 4.136, 5.264, 19.38],
    4.865,
    2.27,
    [0.61, 7.372, 2.697],
    1.21,
    KR + [("CFX", "the same knob in the effect section"), ("LIST2", "part list, DAA1361")],
    neck=3.0,
)
fluted(
    "beats_knob",
    "BEATS knob, without a pointer",
    "DAA1362",
    [[8.001, 1.199], [8.001, 2.397]],
    [[6.748, 2.997], [6.648, 4.136]],
    [[6.563, 5.124], [6.203, 9.929], [5.944, 14.65], [5.749, 19.38]],
    [5.224, 19.9],
    rear(19.9, "flat top above the top face"),
    [6.263, 4.136, 5.264, 19.38],
    4.865,
    2.27,
    None,
    None,
    [("REAR", "side view"), ("TOP", "plan"), ("CFX", "from above"), ("LIST2", "part list, DAA1362")],
    neck=3.0,
    kind="encoder",
    type="encoder",
    motion=dict(type="turn", endless=True, press=True, note="pressing it sets the tempo by hand (TAP / AUTO), manual p.13"),
    detail=["Same body as the EQ knob but no pointer: turns without end and can be pressed."],
    build=["As the EQ knob, without the pointer."],
)
fluted(
    "knob_level",
    "Level knob",
    "DAA1360",
    [[8.001, 1.199], [8.001, 2.397]],
    [[6.903, 2.897], [6.793, 4.096]],
    [[6.733, 4.825], [6.063, 15.67]],
    [5.514, 16.19],
    rear(16.7, "pointer above the top face"),
    [6.393, 4.096, 5.574, 15.67],
    5.035,
    2.39,
    [0.67, 7.502, 2.697],
    1.24,
    [
        ("REAR", "side view"),
        ("MIX", "plan"),
        ("HERO", "middle row at an angle"),
        ("CLEV", "nearby, from above"),
        ("LIST2", "part list, DAA1360"),
    ],
)
fluted(
    "knob_trim",
    "TRIM knob",
    "DAA1359",
    [[7.002, 1.199], [7.002, 1.998]],
    [[5.504, 2.897], [5.464, 4.195]],
    [[5.449, 4.715], [4.825, 17.27]],
    [4.32, 17.69],
    rear(18.19, "pointer above the top face"),
    [5.204, 4.195, 4.45, 17.27],
    None,
    2.01,
    [0.62, 6.283, 2.697],
    1.04,
    KR + [("LIST2", "part list, DAA1359")],
    detail=[
        "Slimmer than the EQ knob. The grooves are shallow and run out below the top edge, so the flat top is a plain circle.",
        "In the plan drawing the foot of this knob is 0.6 mm wider than in the side view and in the picture; the side view is used.",
    ],
)
fz = [[7.232, 1.199], [6.423, 16.19], [6.403, 16.64], [5.454, 17.59]]
P.part(
    "knob_filter",
    "FILTER knob with a spun top",
    "knob",
    dict(dia=mix(14.46, "ridges at the foot"), h=rear(18.09, "pointer above the top face")),
    dims=dict(
        top_h=rear(17.59, "flat top above the plate"),
        top_dia=rear(10.91, "inner edge of the bright chamfer"),
        disc_dia=mix(10.52, "fine line round the spun top (F6581)"),
        chamfer_h=rear(0.95, "bright chamfer"),
        side_dia_top=rear(12.85, "ridges at the top of the side"),
        foot_gap=photo(1.2, "HERO", "dark gap under the knob, as at the other knobs", 0.5),
        groove_count=mix(12, "counted", 0),
        groove_first_deg=mix(15, "the pointer stands on a ridge", 1),
        groove_radius_foot=mix(1.86, "arc of a groove at the foot", 0.25),
        groove_radius_top=mix(1.68, "arc of a groove at the top", 0.25),
        groove_foot_r=mix(6.793, "bottom of a groove at the foot"),
        groove_top_r=mix(5.974, "bottom of a groove at the top edge"),
        pointer_w=mix(1.608, "width of the bar (F6582)"),
        pointer_len=mix(8.81, "length of the bar in plan"),
        pointer_past_middle=mix(0.62, "end in front of the middle"),
        pointer_rise=rear(0.5, "bar above the top"),
    ),
    profile=solids(
        dict(rz=[[2.7, 0], [2.7, fz[0][1]]] + fz[:1] + [[6.40, 16.35], [0, 16.35]]),
        *flutes(12, 15, 6.793, 1.2, 5.974, 16.35, 1.80),
        dict(rz=[[0, 16.3], [6.40, 16.3], fz[2], fz[3], [0, fz[3][1]]], colour="#c9c9ca", metal=True),
        *flutes(12, 15, 5.979, 16.2, 5.944, 17.0, 1.70),
        rib(
            [
                [0.62, 17.18],
                [0.62, 17.97],
                [0.47, 18.09],
                [-6.393, 18.09],
                [-7.192, 17.58],
                [-8.181, 1.898],
                [-6.992, 1.898],
                [-5.194, 17.18],
            ],
            1.608,
            colour=POINT,
            round=0.12,
        ),
        src="REAR+MIX",
        rz=[[2.7, 0], [2.7, fz[0][1]]] + fz + [[0, fz[3][1]]],
        kind="revolve",
        what="turned body, 12 grooves; the bright cap is a second body on top",
    ),
    look=dict(type="knob", cap_color="#1c1c1d", cap_top="#b9b9ba", pointer="bar"),
    material="ABS, top metal-coated",
    colour="#1c1c1d",
    finish="side black, semi-gloss; chamfer polished; top spun like aluminium",
    motion=dict(type="turn", from_deg=-150, to_deg=150, centre_detent=True),
    maker_part="DAA1366",
    detail=[
        "No skirt: the side runs down to the gap above the plate, its foot follows the grooves.",
        "The chamfer is bright metal; the grooves bite round notches into its lower edge.",
        "The spun top shows light and dark fans.",
    ],
    refs=[
        ("HERO", "side, chamfer and top"),
        ("MIX", "plan"),
        ("REAR", "upper part, side view"),
        ("TOPR", "from above"),
        ("LIST2", "part list, DAA1366"),
    ],
    build=[
        "Turn the black body and the bright cap.",
        "Cut 12 grooves, the first 15 degrees beside the pointer.",
        "White bar from the middle over the rear edge down to the foot.",
    ],
    unknown=["the lower part is hidden in both side views; read from the plan and the angled picture"],
)
bz = [[9.26, 0], [8.94, 11.17], [8.711, 11.7], [8.331, 12.05], [7.512, 12.7]]
P.part(
    "browse_knob",
    "Browse knob",
    "encoder",
    dict(dia=rear(18.52, "widest at the plate"), h=rear(12.7, "top above the top face")),
    dims=dict(
        top_dia=mix(15.02, "inner edge of the chamfer"),
        disc_dia=mix(14.75, "fine line round the spun top"),
        chamfer_h=rear(1.528, "bright chamfer"),
        groove_count=mix(12, "counted", 0),
        groove_first_deg=mix(0, "one groove points to the player", 2),
        groove_foot_r=mix(8.561, "bottom of a groove at the foot"),
        groove_top_r=mix(8.181, "bottom of a groove at the top edge"),
        goes_below_plate=est(3, "it stands in a well; its foot is not seen", 1.5),
    ),
    profile=solids(
        dict(rz=[[0, -3], [9.3, -3]] + [bz[0], [8.95, 10.89], [0, 10.89]]),
        *flutes(12, 0, 8.561, -3.2, 8.241, 11.0, 2.0),
        dict(rz=[[0, 10.84], [8.95, 10.84]] + bz[1:] + [[0, 12.7]], colour="#c9c9ca", metal=True),
        *flutes(12, 0, 8.241, 10.8, 8.181, 11.5, 2.0),
        src="REAR+MIX",
        rz=bz + [[0, 12.7]],
        kind="revolve",
    ),
    look=dict(type="encoder", cap_color="#1c1c1d", cap_top="#b9b9ba", pointer="none"),
    material="ABS, top metal-coated",
    colour="#1c1c1d",
    finish="side black, semi-gloss; chamfer polished; top spun",
    motion=dict(type="turn", endless=True, press=True),
    maker_part="DAA1246",
    detail=[
        "Stands in a round well (browse_ring) and goes on below the plate.",
        "Twelve grooves with round upper ends that bite into the bright chamfer.",
    ],
    refs=[
        ("HERO", "at an angle"),
        ("SBROWSE", "on its own"),
        ("MIX", "plan"),
        ("REAR", "side view"),
        ("LIST2", "part list, DAA1246"),
    ],
    build=["Turn body and bright cap.", "Cut 12 grooves.", "Spun shader on the top."],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------------------------------
OFFKEY = (
    "switched off the cap is milky light grey: a pale frame round the black printed field, the letters in it the same pale grey"
)
RED, CLEAR = "#ff161a", "#d9d9da"  # lit as in the maker's pictures; unlit the caps are milky white
KV = [
    ("REAR", "side view: height, vertical side, chamfer"),
    ("TOP", "plan"),
    ("HERO", "at an angle, lit"),
    ("LIST2", "part list"),
]


def lip(s, what="opening of the case deck under the plate"):
    return dict(deck_w=s.w, deck_d=s.h, deck_corner_r=s.r)


def tile(
    id,
    name,
    number,
    w,
    d,
    hole,
    deck,
    panel,
    refs,
    h=None,
    side=1.0,
    inset=0.5,
    r=0.45,
    colour=RED,
    light=True,
    printed=None,
    letters="lit letters in a black field",
    src="REAR+TOP",
    detail=(),
    unknown=(),
    pads=None,
    **k,
):
    if h is None:
        h = rear(1.498, "side view of the keys", 0.15)
    """moulded cap: vertical to `side`, then a chamfer to the flat top; hole = opening of the plate, deck = opening of the case under it, panel = black print on the top"""
    dims = dict(
        side_h=rear(side, "end of the vertical side", 0.15),
        chamfer_w=rear(inset, "top edge against the side", 0.15),
        corner_r=est(r, "rounding seen in the pictures", 0.2),
        below_plate=est(3.0, "the cap goes on under the plate", 1),
    )
    if hole is not None:
        dims.update(opening_w=hole.w, opening_d=hole.h, opening_corner_r=hole.r)
    if deck is not None:
        dims.update(lip(deck))
    q = [dict(inset=[[0, -3], [0, side], [inset, float(h)]], w=float(w), d=float(d), r=r, glow=0.35 if light else 0)]
    if panel is not None:
        dims.update(panel_w=panel.w, panel_d=panel.h)
        q.append(dict(box=[float(panel.w), float(panel.h), 0.05], at=[0, 0, float(h) - 0.01], r=0.1, colour="#0b0b0c"))
    return P.part(
        id,
        name,
        k.pop("kind", "button"),
        dict(w=w, d=d, h=h),
        dims=dims,
        profile=solids(*q, src=src, what="cap: [how far the sides move in, height above the plate]"),
        look=dict(type="button", style="framed" if panel is not None else "plain"),
        material="clear milky plastic, printed black on top" if light else "ABS (est)",
        colour=colour,
        finish="satin" if light else "fine matt grain",
        light=(
            dict(colour=RED, unlit=CLEAR, unlit_look=OFFKEY, what="the cap glows from inside; its frame and the letters light up")
            if light is True
            else light or None
        ),
        printed=printed or (letters if light else None),
        motion=dict(type="press", axis="-z", travel=est(0.8, "usual travel of a tact switch key", 0.5)),
        maker_part=number,
        refs=refs,
        detail=list(detail)
        or [
            "Milky cap; a thin black print on the flat top leaves a frame 0.8 mm wide and the letters free.",
            "A dark gap of 0.3 mm runs round it, then the black edge of the case deck, 0.5 mm, in the wider opening of the plate.",
        ],
        build=k.pop(
            "build",
            [
                "Box with the plan size, 0.45 mm corners, vertical up to 1.0 mm.",
                "Chamfer 0.5 mm wide to the flat top.",
                "Black field 0.05 mm thick on the top, letters cut out of it.",
                "Light the body from inside.",
            ],
        ),
        unknown=list(unknown),
        **k,
    )


BW, BD = rear(24.03, "side view of the long keys"), rear(
    6.243, "the plan drawing shows the opening; key depth from the straight render", 0.2
)
tile(
    "key_mode",
    "Long key: HOT CUE, ROLL, SLICER, SAMPLER",
    "DAC3348, DAC3216",
    BW,
    BD,
    T["F76"],
    T["F77"],
    T["F3983"],
    KV + [("SHOT", "HOT CUE and ROLL on their own, unlit")],
    light=dict(
        colour="#e8e8e8", unlit=CLEAR, unlit_look=OFFKEY, what="the lit mode shows in its own colour, see the light of each key"
    ),
    colour=CLEAR,
)
tile("key_loop", "Long key: AUTO LOOP", "DAC3350", BW, BD, T["F70"], T["F71"], T["F4047"], KV)
tile("key_fx", "Long key: FX ON", "DAC3209", BW, BD, T["F4386"], T["F4391"], T["F4385"], KV + [("CFX", "from above, lit")])
tile(
    "key_load",
    "Long key: LOAD",
    "DAC3222",
    BW,
    BD,
    B["F2"],
    B["F3"],
    B["F533"],
    [("REAR", "side view"), ("TOP", "plan"), ("HERO", "at an angle, lit"), ("LIST2", "part list")],
)
tile(
    "key_cue_ch",
    "Long key: headphone CUE of a channel",
    "DAC3219",
    BW,
    BD,
    X["F2"],
    X["F4"],
    X["F6316"],
    [("MIX", "plan"), ("HERO", "at an angle, lit"), ("SCUE", "both keys on their own, unlit"), ("LIST2", "part list")],
    src="REAR+MIX",
    detail=[
        "Same cap as the other long keys.",
        "In the shop photo both keys hang on one frame with a hinge strip behind each key; the frame lies under the deck.",
    ],
)
tile(
    "key_keysync",
    "Long key: KEY SYNC, lit all over",
    "DAC3349",
    rear(24.22, "side view"),
    rear(6.393, "straight render", 0.2),
    T["F4496"],
    T["F4497"],
    None,
    KV + [("CKEYS", "from above, lit")],
    colour="#08a3ff",
    light=dict(
        colour="#08a3ff",
        edge="#0661ff",
        unlit=CLEAR,
        unlit_look="switched off the whole cap is milky white with black letters",
        what="whole cap lit light blue, letters stay black",
    ),
    detail=["The whole cap lights up; the letters are printed black.", "Sits in the dotted field of the key functions."],
    build=["Cap as the other long keys, without the black field.", "Black letters on the top."],
)
tile(
    "key_pitch",
    "KEY SHIFT key",
    "DAC3352",
    rear(10.19, "side view"),
    top(8.521, "plan (F4509)"),
    T["F4508"],
    T["F4507"],
    None,
    KV + [("CKEYS", "from above, lit")],
    r=0.9,
    colour="#08a3ff",
    light=dict(
        colour="#08a3ff",
        edge="#0661ff",
        unlit=CLEAR,
        unlit_look="switched off the whole cap is milky white with a black arrow",
        what="whole cap lit light blue, arrow stays black",
    ),
    detail=["Lit all over, with a black arrow."],
    build=["Cap with 0.9 mm corners.", "Black arrow on the top."],
)
S1 = (rear(9.5, "side view"), rear(6.193, "straight render", 0.2))
tile(
    "key_small",
    "Small key: 1/2X, 2X, IN, OUT, PARAMETER",
    "DAC3213, DAC3212, DAC3210",
    *S1,
    None,
    T["F65"],
    T["F4017"],
    KV,
    detail=[
        "Two of them share one opening of the plate, with a black bridge between them (key_bridge).",
        "Milky cap with a black field on the flat top.",
    ],
)
tile(
    "key_assign",
    "Small key: FX ASSIGN 1 and 2",
    "DAC3351",
    rear(9.37, "side view"),
    flat(6.133, "straight render"),
    None,
    T["F4417"],
    T["F4415"],
    KV + [("CFX", "from above, lit")],
    detail=["Two of them share one opening of the plate, with a black bridge between them (assign_bridge)."],
)
tile(
    "key_lock",
    "KEY LOCK key",
    "DAC3152",
    rear(14.11, "side view"),
    rear(6.283, "straight render", 0.2),
    T["F89"],
    T["F90"],
    T["F4005"],
    KV,
)
tile(
    "key_censor",
    "CENSOR key",
    "DAC3347",
    flat(14.11, "straight render: as the KEY LOCK key"),
    flat(6.283, "straight render"),
    T["F4080"],
    T["F4082"],
    T["F4005"],
    [("TOP", "plan"), ("HERO", "at an angle, lit"), ("TOPR", "from above"), ("LIST2", "part list")],
    src="TOPR",
)
DARK = dict(
    light=False,
    colour="#38383a",
    letters=None,
    build=["Box with the plan size, corners 0.6 mm.", "Chamfer to the flat top.", "Fine grain, no light, no print."],
)
tile(
    "key_grid",
    "GRID key: ADJUST, SLIDE",
    "DAC3208",
    T["F4090"].w - 1.42,
    T["F4090"].h - 1.42,
    T["F4090"],
    T["F4091"],
    None,
    [("TOP", "plan"), ("HERO", "at an angle"), ("TOPR", "from above"), ("LIST2", "part list")],
    r=0.6,
    src="TOPR+HERO",
    detail=["Dark grey cap without a light.", "Flat top 13.05 x 4.89 mm inside a chamfer."],
    **DARK,
)
tile(
    "key_panel",
    "PANEL key",
    "DAC3208",
    T["F4073"].w - 1.42,
    T["F4073"].h - 1.42,
    T["F4073"],
    T["F4075"],
    None,
    [("TOP", "plan"), ("HERO", "at an angle"), ("TOPR", "from above"), ("LIST2", "part list")],
    r=0.6,
    src="TOPR+HERO",
    detail=["Dark grey cap without a light, only on the left deck.", "Flat top 12.53 x 4.55 mm inside a chamfer."],
    **DARK,
)
tile(
    "key_back",
    "BACK and LOAD PREPARE key",
    "DAC3221",
    rear(9.5, "side view"),
    flat(6.093, "straight render"),
    B["F582"],
    B["F583"],
    None,
    [("TOP", "plan"), ("REAR", "side view"), ("HERO", "at an angle"), ("TOPR", "from above"), ("LIST2", "part list")],
    r=0.5,
    src="REAR+TOPR",
    detail=["Dark grey cap without a light.", "Flat top 8.65 x 5.24 mm inside a chamfer."],
    **DARK,
)


def bridge(id, name, w, d, hole_w, hole_d, hole_r, refs):
    P.part(
        id,
        name,
        "bezel",
        dict(w=w, d=d, h=est(2.0, "part of the case deck; seen from above only", 0.8)),
        dims=dict(
            opening_w=hole_w,
            opening_d=hole_d,
            opening_corner_r=hole_r,
            top_below_plate=est(0.6, "the keys throw a shadow on it", 0.3),
            slant_w=flat(1.5, "bright slanted strip along the front half", 0.3),
        ),
        profile=solids(
            dict(
                pts=[[-float(d) / 2, -0.4], [float(d) / 2, -0.4], [float(d) / 2, 1.1], [0.35, 1.4], [-float(d) / 2, 1.4]],
                d=float(w),
                turn=90,
            ),
            src="TOPR+HERO",
            c="photo",
            base="1.4 mm under the plate top + 0.6",
        ),
        look=dict(type="label"),
        material="ABS (est)",
        colour="#0c0c0d",
        finish="glossy black, its slanted front half catches the light",
        refs=refs,
        detail=[
            "Part of the case deck between two keys that share one opening of the plate.",
            "Rear half level and dark, front half slants down and shines.",
        ],
        build=["Bar between the two keys, 0.6 mm under the plate."],
        unknown=["depth"],
    )


bridge(
    "key_bridge",
    "Black bridge between two small keys",
    flat(3.037, "gap between the keys"),
    flat(5.894, "as deep as the opening"),
    flat(26.37, "one opening for both keys: 11.81 mm frames, 14.51 mm apart"),
    T["F68"].h,
    T["F68"].r,
    [("TOPR", "from above"), ("HERO", "at an angle")],
)
bridge(
    "assign_bridge",
    "Black bridge between the FX ASSIGN keys",
    T["F4414"].w,
    T["F4414"].h,
    T["F4413"].w,
    T["F4413"].h,
    T["F4413"].r,
    [("TOPR", "from above"), ("HERO", "at an angle"), ("TOP", "plan")],
)


# ---- round keys, their wells -----------------------------------------------------------------------------------------------------------------------
def well(id, name, hole, lip_dia, foot_dia, deep, refs, shape=None, **k):
    """ring of the case deck: black flat band in the opening of the plate, a fine bright lip, then a dish that falls to the key"""
    R0, R1, R2, dd = float(hole) / 2, float(lip_dia) / 2, float(foot_dia) / 2, float(deep)
    q = shape or [
        dict(
            rz=[
                [R2, -dd - 1.2],
                [R0 - 0.02, -dd - 1.2],
                [R0 - 0.02, -0.25],
                [R1 + 0.3, -0.25],
                [R1 + 0.2, -0.02],
                [R1, 0.02],
                [R1 - 0.2, -0.08],
                [R2, -dd],
                [R2, -dd - 1.2],
            ]
        )
    ]
    return P.part(
        id,
        name,
        "bezel",
        k.pop("size", dict(dia=hole, h=est(dd + 1.25, "dish and the wall under it", 0.6))),
        dims=dict(
            opening_dia=hole,
            lip_dia=lip_dia,
            foot_dia=foot_dia,
            dish_depth=deep,
            lip_w=photo(0.45, "HERO", "fine bright line", 0.2),
            **k.pop("dims", {}),
        ),
        profile=solids(*q, src="TOP+HERO", c="photo", base="top face; the dish goes down"),
        look=dict(type="label"),
        material="ABS, part of the upper case",
        colour="#141415",
        finish="satin black; lip and dish catch the light",
        maker_part="DNK6738",
        refs=refs,
        detail=[
            "Moulded on the case deck and seen through a round opening of the plate.",
            "From outside to inside: flat black band, a fine bright lip level with the plate, a dish that falls to the key, a dark gap.",
        ],
        build=["Turn the ring; it is one piece with the deck of the upper case."],
        unknown=["depth of the dish"],
        **k,
    )


WR = [("TOP", "plan"), ("HERO", "at an angle"), ("TOPR", "from above")]
well(
    "key_play_ring",
    "Well of the CUE and the PLAY/PAUSE key",
    T["F4138"].dia,
    T["F4139"].dia,
    flat(26.37, "foot of the dish", 0.3),
    est(1.8, "the dish looks as steep as 45 degrees", 0.7),
    WR + [("CPADS", "close range")],
)
well(
    "key_sync_ring",
    "Well of the SYNC key",
    T["F4109"].dia,
    T["F4110"].dia,
    flat(15.98, "foot of the dish", 0.3),
    est(1.5, "the dish looks as steep as 45 degrees", 0.6),
    WR,
)
well(
    "key_slip_ring",
    "Well of the SLIP key",
    T["F84"].dia,
    T["F88"].dia,
    T["F85"].dia,
    est(1.5, "the dish looks as steep as 45 degrees", 0.6),
    WR + [("EXPL2", "panel")],
)
well(
    "key_reset_ring",
    "Well of the RESET key",
    T["F796"].dia,
    T["F846"].dia,
    T["F845"].dia,
    est(1.5, "the dish looks as steep as 45 degrees", 0.6),
    WR + [("CKEYS", "from above, close range")],
)
well(
    "browse_ring",
    "Well of the browse knob",
    B["F128"].dia,
    B["F130"].dia,
    B["F646"].dia,
    est(2.0, "the dish is wider than that of the keys", 0.8),
    WR,
    shape=[
        dict(
            rz=[
                [10.34, -3.4],
                [13.29, -3.4],
                [13.29, -0.25],
                [12.69, -0.25],
                [12.49, 0.02],
                [11.89, 0.02],
                [11.54, -0.3],
                [10.34, -2.0],
                [10.34, -3.4],
            ]
        )
    ],
)
P.part(
    "key_shift_ring",
    "Frame round the SHIFT key",
    "bezel",
    dict(w=T["F4099"].w, d=T["F4099"].h, h=est(2.4, "frame and the wall under it", 0.8)),
    dims=dict(
        opening_w=T["F4099"].w,
        opening_d=T["F4099"].h,
        opening_corner_r=T["F4099"].r,
        lip_outer_w=T["F4098"].w,
        lip_outer_d=T["F4098"].h,
        lip_w=photo(0.7, "HERO", "bright band", 0.2),
        inner_w=T["F4100"].w,
        inner_d=T["F4100"].h,
        dish_depth=est(1.4, "the walls look as steep as 45 degrees", 0.6),
    ),
    profile=solids(
        dict(inset=[[0, 0], [0, 2.15], [1.3, 2.15], [1.6, 2.42]], w=21.56, d=12.94, r=2.248),
        dict(inset=[[0, 0], [0, 1.0], [-1.95, 2.42], [-1.95, 3.5]], w=14.58, d=8.091, r=0.999, at=[0, 0, 0], cut=True),
        src="TOP+HERO",
        c="photo",
        base="2.4 mm under the top face",
    ),
    look=dict(type="label"),
    material="ABS, part of the upper case",
    colour="#141415",
    finish="satin black; the rounded lip shines light grey",
    maker_part="DNK6738",
    refs=WR,
    detail=[
        "Rounded frame seen through the opening of the plate: flat black band, bright lip, then steep walls down to the key."
    ],
    build=["Frame with 2.3 mm outer corners, cut the slanted pocket."],
    unknown=["depth"],
)
SPUN = dict(
    material="ABS with a metal skin", colour="#c4c4c5", finish="spun: fine circular hairlines with bright fans, polished chamfer"
)


def disc_key(id, name, number, dia, topd, h, side, refs, extra=(), dims=None, detail=(), **k):
    r, t, H1 = float(dia) / 2, float(topd) / 2, float(h)
    return P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(top_dia=topd, side_h=side, below_plate=est(3.0, "the key goes on under the plate", 1), **(dims or {})),
        profile=solids(
            dict(rz=[[0, -3], [r, -3], [r, 0.15], [0, 0.15]], colour="#131314"),
            dict(rz=[[0, 0.1], [r, 0.1], [r, float(side)], [t, H1], [0, H1]], metal=True, colour="#c4c4c5"),
            *extra,
            src="REAR+TOP",
            rz=[[r, 0], [r, float(side)], [t, H1], [0, H1]],
            kind="revolve",
        ),
        look=dict(type="button", cap_top="spun metal"),
        motion=dict(type="press", axis="-z", travel=est(1.0, "usual travel of a tact switch key", 0.5)),
        maker_part=number,
        refs=refs,
        detail=list(detail),
        build=[
            "Turn the cap.",
            "Spun metal shader on the top, polished chamfer.",
            "Lit letters and signs as cut-outs of the metal skin.",
        ],
        unknown=["black foot under the metal skin: seen only as a dark line"],
        **{**SPUN, **k},
    )


disc_key(
    "key_play",
    "Metal key: CUE and PLAY/PAUSE",
    "DAC3236",
    rear(25.42, "side view"),
    rear(23.42, "top edge of the chamfer"),
    rear(1.498, "side view"),
    rear(0.50, "foot of the chamfer", 0.2),
    [("REAR", "side view"), ("TOP", "plan"), ("HERO", "at an angle, both lit"), ("CPADS", "close range"), ("LIST2", "part list")],
    light=dict(
        colour="#e8c51e",
        what="CUE and the arrow sign yellow, PLAY sign green",
        unlit="#3a3a3c",
        unlit_look="switched off CUE and the play sign are dark grey cut-outs in the bright metal; the arrow sign stays light grey on its black field",
    ),
    detail=[
        "Spun metal cap with a polished chamfer 1 mm wide.",
        "The letters and the PLAY sign are cut through the metal and light up; the arrow sign under CUE is a small black field with a light grey sign.",
    ],
)
disc_key(
    "key_sync",
    "Metal key: SYNC",
    "DAC3205",
    flat(15.28, "straight render", 0.2),
    flat(13.59, "top edge of the chamfer, straight render (F4113)", 0.25),
    est(1.5, "as the CUE key", 0.4),
    est(0.6, "as the CUE key", 0.3),
    [("TOP", "plan"), ("HERO", "at an angle, lit"), ("TOPR", "from above"), ("CPADS", "close range"), ("LIST2", "part list")],
    light=dict(
        colour="#ff2410",
        what="window behind the word SYNC",
        unlit="#4a4a4c",
        unlit_look="switched off the window is dark grey, the word SYNC in it nearly black",
    ),
    dims=dict(window_w=flat(10.69, "lit window", 0.3), window_d=flat(4.545, "lit window", 0.3)),
    detail=["Spun metal cap; a window with bulging ends, lit red, carries the word SYNC in dark letters."],
)
P.part(
    "key_slip",
    "SLIP key",
    "button",
    dict(dia=T["F87"].dia, h=est(1.5, "as the other keys", 0.5)),
    dims=dict(
        print_dia=T["F4007"].dia,
        dot_dia=flat(2.098, "red dot in the middle", 0.15),
        side_h=est(1.1, "as the other keys", 0.3),
        below_plate=est(3.0, "the key goes on under the plate", 1),
    ),
    profile=solids(
        dict(rz=[[0, -3], [3.966, -3], [3.966, 1.1], [3.546, 1.5], [0, 1.5]], glow=0.35),
        dict(cyl=[6.773, 0.05], at=[0, 0, 1.49], colour="#0b0b0c"),
        dict(cyl=[2.098, 0.04], at=[0, 0, 1.53], colour="#ff4040", glow=1.0),
        src="TOP+HERO",
        c="photo",
        tol=0.3,
    ),
    look=dict(type="button", style="framed"),
    material="clear milky plastic, printed black on top",
    colour=RED,
    finish="satin",
    light=dict(
        colour=RED,
        unlit=CLEAR,
        unlit_look="switched off the edge is milky light grey, the top black, its dot milky grey",
        what="edge and dot",
    ),
    motion=dict(type="press", axis="-z", travel=est(0.8, "usual travel", 0.5)),
    maker_part="DAC2875",
    refs=[("TOP", "plan"), ("HERO", "at an angle, lit"), ("TOPR", "from above, lit"), ("LIST2", "part list")],
    detail=["Round cap in a dish of the case; black print with a red dot."],
    build=["Turn the cap, small rounding at the top edge.", "Black disc and a dot on the top."],
)
P.part(
    "key_reset",
    "RESET key",
    "button",
    dict(dia=T["F185"].dia, h=est(1.5, "side view shows its middle 1.50 above the plate", 0.3)),
    dims=dict(crown_dia=T["F186"].dia, below_plate=est(3.0, "the key goes on under the plate", 1)),
    profile=solids(
        dict(rz=[[0, -3], [3.966, -3], [3.966, 0.45], [3.736, 0.70], [2.597, 1.169], [1.299, 1.428], [0, 1.498]]),
        src="REAR+TOP",
        rz=[[3.966, 0], [3.966, 0.29], [3.736, 0.63], [2.597, 1.169], [1.299, 1.428], [0, 1.498]],
        kind="revolve",
    ),
    look=dict(type="button", style="plain"),
    material="ABS (est)",
    colour="#1d1d1e",
    finish="fine matt grain, domed",
    motion=dict(type="press", axis="-z", travel=est(0.8, "usual travel", 0.5)),
    maker_part="DAC3207",
    refs=[
        ("TOP", "plan"),
        ("REAR", "side view of the dome"),
        ("CKEYS", "close range"),
        ("HERO", "at an angle"),
        ("LIST2", "part list"),
    ],
    detail=["Black round key with a flat dome, no light."],
    build=["Turn the dome."],
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(w=rear(13.98, "side view"), d=T["F4100"].h, h=rear(1.498, "side view")),
    dims=dict(
        top_w=T["F4101"].w,
        top_d=T["F4101"].h,
        window_w=flat(11.54, "lit field", 0.3),
        window_d=flat(3.396, "lit field", 0.3),
        side_h=rear(1.0, "side view", 0.15),
        corner_r=T["F4100"].r,
        below_plate=est(3.0, "the key goes on under the plate", 1),
    ),
    profile=solids(
        dict(inset=[[0, -3], [0, 1.0], [0.45, 1.5]], w=13.98, d=7.352, r=0.97),
        dict(box=[11.54, 3.396, 0.05], at=[0.0, -0.07, 1.49], r=0.15, colour="#f4f4f4", glow=1.0),
        src="REAR+TOP",
    ),
    look=dict(type="button", style="framed"),
    material="ABS, clear window",
    colour="#1d1d1e",
    finish="fine matt grain; window white, letters grey",
    light=dict(
        colour="#ffffff",
        what="field behind the word SHIFT",
        unlit="#c9c9c8",
        unlit_look="switched off the field stays light: milky pale grey with grey letters",
    ),
    motion=dict(type="press", axis="-z", travel=est(0.8, "usual travel", 0.5)),
    maker_part="DAC3206",
    refs=[("REAR", "side view"), ("TOP", "plan"), ("HERO", "at an angle, lit"), ("TOPR", "from above"), ("LIST2", "part list")],
    detail=["Black cap with a white lit window; the word stands in it in grey."],
    build=["Cap with 1 mm corners and a chamfer.", "Lit window on the flat top."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=rear(24.09, "side view"), d=top(24.09, "square in the straight render"), h=rear(1.978, "side view")),
    dims=dict(
        opening_w=T["F4515"].w,
        opening_d=T["F4515"].h,
        opening_corner_r=T["F4515"].r,
        top_edge=rear(1.0, "soft rounding of the top edge", 0.3),
        corner_r=flat(1.3, "corner in the straight render", 0.3),
        step=top(30.0, "pad to pad, left to right and front to rear", 0.05),
        below_plate=est(3, "the pad goes on under the plate", 1),
    ),
    profile=solids(
        dict(inset=[[0, -3], [0, 0.98], [0.12, 1.42], [0.45, 1.80], [1.0, 1.98]], w=24.09, d=24.09, r=1.3, glow=0.5),
        src="REAR+TOP",
    ),
    look=dict(type="performance_pad"),
    material="silicone rubber, milky",
    colour="#e4e4e6",
    finish="matt, soft edge; the light is brighter in the middle",
    light=dict(
        colour="#ffffff",
        what="RGB from below; colours of the maker pictures are given with each pad",
        unlit="#e6e2d8",
        unlit_look="switched off every pad is milky white with a faint warm tone, matt, all alike",
    ),
    motion=dict(type="press", axis="-z", velocity=True),
    maker_part="DEB2035",
    refs=[
        ("REAR", "side view"),
        ("TOP", "openings"),
        ("CPADS", "close range, lit"),
        ("HERO", "at an angle, lit"),
        ("LIST2", "part list"),
    ],
    detail=[
        "Square pad with a soft top edge; stands 2 mm above the plate.",
        "All eight pads of a deck are one rubber mat under the case deck.",
    ],
    build=["Rounded square, soft top edge about 1 mm.", "Emission in the colour of the pad, brighter in the middle."],
)


# ---- sliders ---------------------------------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def turned(pts):
    return [[round(-x, 3), z] for x, z in reversed(pts)] + [
        [round(x, 3), z] for x, z in pts
    ]  # right half [x, z], from the top down to the foot -> whole outline


CAPR = [("REAR", "side view"), ("TOP", "plan"), ("HERO", "at an angle")]
TY = (
    [[0, 12.0], [2.75, 12.0], [3.2, 11.82], [3.44, 11.3], [3.55, 9.6]]
    + arc(9.55, 9.25, 6.0, 178, 268, 9)
    + [[9.62, 3.02], [9.85, 2.75], [9.9, 2.44], [9.9, 1.10]]
)
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=rear(18, "side view"),
            d=T["F4493"].h,
            h=rear(12, "top of the ridge above the top face"),
            color="#2b2b2c",
            finish="satin",
            line=True,
            line_color="#efefef",
        )
    ),
    dims=dict(
        ridge_d=T["F4494"].h,
        ridge_edge_h=rear(9, "foot of the upright side of the ridge"),
        foot_edge_h=rear(2.997, "upper edge of the low lips at the front and the rear"),
        foot_gap=rear(1.099, "cap above the plate"),
        line_len=T["F4495"].w,
        line_d=T["F4495"].h,
        corner_r=T["F4493"].r,
        end_edge_r=rear(0.55, "rounding of the upper side edges", 0.2),
        hollow_r=photo(6.0, "HERO", "hollow between lip and ridge", 0.8),
        stem_w=est(3.0, "as wide as the slot", 0.5),
    ),
    profile=solids(
        dict(pts=turned(TY), d=18, turn=90, round=0.3),
        dict(box=[16.84, 0.999, 0.03], at=[0, 0, 11.99], colour="#efefef"),
        dict(box=[1.6, 7, 6], at=[0, 0, -4.5], colour="#0c0c0d"),
        src="REAR+TOP+HERO",
        tol=0.3,
        what="side outline seen from the right [toward the player, height above the plate], pulled along the width",
    ),
    look=dict(type="pitch_fader", line="white"),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine matt grain",
    motion=dict(type="slide", axis="y", travel=top(59.99, "first to last line of the scale")),
    maker_part="DNK6629",
    refs=CAPR + [("LIST2", "part list")],
    detail=[
        "Ridge in the middle with a white line over its whole width (0.6 mm short at each end).",
        "Hollows for the finger in front of and behind the ridge, ending in low lips 1.4 mm high.",
        "Both ends are flat walls, the edges are rounded 0.5 mm.",
    ],
    build=[
        "Extrude the side outline 18 mm wide, round the edges.",
        "White line as a print 0.03 mm above the ridge.",
        "Stem through the slot.",
    ],
    unknown=["radius of the hollow: read by eye from the angled picture"],
)
FW = turned([[8.32, 16.21], [9.2, 15.95], [9.65, 15.3], [9.81, 14.76], [9.84, 13.92], [10.40, 1.20]])
FN = turned([[2.50, 16.21], [2.95, 15.95], [3.14, 15.6], [4.72, 1.0]])
for FID, FNAME, FAX, FTR in (
    ("fader_cap", "Channel fader cap", "y", mix(44, "line 0 to line 10")),
    (
        "crossfader_cap",
        "Crossfader cap (the channel fader cap turned by a quarter)",
        "x",
        mix(40, "first to last line of the scale"),
    ),
):
    P.part(
        FID,
        FNAME,
        "fader_cap",
        dict(
            cap=dict(
                w=X["F6583"].w,
                d=X["F6583"].h,
                h=rear(16.19, "top above the top face"),
                color="#262627",
                finish="satin",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        dims=dict(
            top_w=rear(16.62, "flat top, seen from the rear"),
            top_d=rear(4.995, "flat top of the crossfader cap, seen from the end", 0.2),
            side_corner_r=rear(1.498, "upper corners", 0.3),
            foot_gap=rear(1.199, "cap above the plate"),
            line_d=rear(1.418, "white insert between the halves"),
            insert_below_top=rear(0.40, "top of the insert against the halves", 0.2),
            corner_r=X["F6583"].r,
            lever_len=photo(5.3, "SFADER", "wide side of the steel lever, along the way of travel; scale from its slot", 0.8),
            lever_t=est(1.0, "steel sheet, fits the 3 mm slot", 0.3),
        ),
        profile=solids(
            dict(pts=FW, d=10, within=dict(pts=FN, d=24, turn=90), round=0.3),
            dict(pts=turned([[8.7, 16.35], [9.75, 15.5], [9.95, 14.8], [10.01, 13.9], [10.46, 2.0]]), d=0.999, colour="#f2f2f2"),
            dict(box=[1.0, 5.3, 7], at=[0, 0, -4.5], colour="#8f9092", metal=True),
            src="REAR+MIX+HERO",
            what="seen from the front [x, height above the plate] and from the end",
        ),
        look=dict(type="channel_fader" if FAX == "y" else "crossfader", line="white"),
        material="ABS, white ABS insert",
        colour="#262627",
        finish="fine matt grain; insert white, satin",
        motion=dict(type="slide", axis=FAX, travel=FTR),
        same_as=None if FAX == "y" else "fader_cap",
        maker_part="DAC2684, DAC2685, DNK6009",
        refs=[
            ("REAR", "side view, wide and narrow"),
            ("MIX", "plan"),
            ("HERO", "three caps at an angle"),
            ("SINSERT", "the white insert on its own"),
            ("SCLIP", "the clip inside"),
            ("SFADER" if FAX == "y" else "SCROSS", "the slider under the cap with its lever"),
            ("LIST2", "part list"),
        ],
        detail=[
            "Two dark halves with a white insert between them; the insert shows as a line over the top and down both sides.",
            "A dark hairline separates the insert from the rear half.",
            "The broad faces are slightly hollow: the light on the crossfader cap darkens toward their middle.",
            "The crossfader uses the same cap turned 90 degrees.",
        ],
        build=[
            "Wedge from the two outlines, edges rounded 0.3 mm.",
            "White slice 1.0 mm thick through the middle, 0.1 mm proud.",
            "Flat steel lever through the slot, 5.3 mm along the way of travel, 1 mm across.",
        ],
        unknown=["depth of the hollow in the broad faces"],
    )
for FID, FNAME, FW_, FD_, FS_, FNO, FAT in (
    (
        "fader_plate",
        "Black sheet under the slot of a channel fader or of the crossfader",
        18.0,
        65.5,
        53.5,
        "DEC3355",
        "DEC3355: two for the channel faders, one for the crossfader (turned by a quarter)",
    ),
    (
        "tempo_plate",
        "Black sheet under the slot of the TEMPO slider",
        13.6,
        83.7,
        69.9,
        "DEC3392",
        "DEC3392: one for each TEMPO slider",
    ),
):
    P.part(
        FID,
        FNAME,
        "panel",
        dict(
            w=photo(FW_, "EXPL2", "short side; exploded view 2.345 px/mm, set by known pieces", 1.5),
            d=photo(FD_, "EXPL2", "long side; exploded view 2.345 px/mm", 1.5),
            h=est(0.5, "thin packing", 0.3),
        ),
        dims=dict(
            slit_len=photo(FS_, "EXPL2", "slit for the lever", 1.5),
            slit_end_cut=photo(4.8, "EXPL2", "short cross cut at both ends of the slit", 1.0),
            seen_w=top(2.997, "width of the slot: the only part that is seen"),
        ),
        profile=solids(
            dict(box=[FW_, FD_, 0.5], r=0.5),
            dict(box=[0.3, FS_, 2], at=[0, 0, -0.5], cut=True),
            *[dict(box=[4.8, 0.3, 2], at=[0, s * FS_ / 2, -0.5], cut=True) for s in (-1, 1)],
            src="EXPL2",
            c="photo",
            tol=1.5,
        ),
        look=dict(type="label"),
        material="felt or soft plastic sheet",
        colour="#070708",
        finish="dull black",
        maker_part=FNO,
        refs=[
            ("EXPL2", "packings over the sliders, with slit and cross cuts"),
            ("LIST2", "part list, fader packings"),
            ("HERO", "black slots"),
            ("PTOP", "black slots from above"),
        ],
        detail=["Closes the slot against dust; the lever of the slider goes through its slit.", FAT + "."],
        build=[
            "Flat strip under the deck, long side along the slot.",
            "Slit in the middle; the lips meet, so the slot looks black all along.",
        ],
        unknown=["material and thickness"],
    )


# ---- needle search, input switch, level window, label --------------------------------------------------------------------------------------------
def frame_solids(w0, d0, r0, w1, d1, r1, w2, d2, r2, deep, lipz=0.05, t=1.0):
    """frame round a sunk part: outer edge w0 x d0, edge of the lip w1 x d1, foot of the slanted walls w2 x d2"""
    a = (w1 - w2) / 2
    b = (d1 - d2) / 2
    e = min(a, b)
    z = float(deep) + t
    return [
        dict(inset=[[0, 0], [0, z - 0.25], [0.35, z - 0.25], [0.55, z + lipz]], w=w0, d=d0, r=r0),
        dict(inset=[[0, 0], [0, t], [-e, z + lipz + 0.01], [-e, z + 2]], w=w2, d=d2, r=r2, cut=True),
    ]


P.part(
    "needle_frame",
    "Frame of the NEEDLE SEARCH strip",
    "bezel",
    dict(
        w=top(120.36, "outer lines"), d=top(15.92, "outer lines"), h=est(2.6, "slanted walls and the floor under the strip", 0.6)
    ),
    dims=dict(
        opening_w=top(120.36, "opening of the plate"),
        opening_d=top(15.92, "opening of the plate"),
        opening_corner_r=top(1.418, "corners of the outer line", 0.3),
        lip_w=top(118.64, "inner lines"),
        lip_d=top(13.92, "inner lines"),
        foot_w=T["F4425"].w + 0.1,
        foot_d=T["F4425"].h + 0.1,
        wall_depth=photo(1.6, "HERO", "slanted walls between lip and strip", 0.5),
    ),
    profile=solids(
        *frame_solids(120.32, 15.88, 1.4, 118.64, 13.92, 1.2, 115.77, 9.54, 1.0, 1.6), src="TOP+HERO", base="floor of the frame"
    ),
    look=dict(type="label"),
    material="ABS, part of the upper case",
    colour="#101011",
    finish="glossy black, bright lip",
    maker_part="DNK6738",
    refs=[("TOP", "plan"), ("HERO", "at an angle"), ("CFX", "from above"), ("EXPL2", "panel")],
    detail=["Black band in the opening of the plate, fine bright lip, then slanted glossy walls down to the strip."],
    build=["Frame 1 mm wide, slanted walls inward to the strip."],
    unknown=["depth"],
)
P.part(
    "needle_strip",
    "NEEDLE SEARCH touch strip",
    "strip",
    dict(w=T["F4425"].w, d=T["F4425"].h, h=est(0.4, "printed sheet on the sensor", 0.2)),
    dims=dict(
        corner_r=T["F4425"].r,
        below_plate=photo(1.2, "HERO", "the strip lies sunk in its frame", 0.5),
        tick_count=flat(25, "counted on the straight render", 0),
        tick_step=flat(3.916, "step of the lines", 0.03),
        tick_len=flat(3.796, "length of a line", 0.2),
        tick_w=flat(0.5, "width of a line", 0.1),
    ),
    profile=solids(dict(box=[115.67, 9.47, 0.4], r=1.1), src="TOP", base="floor of the frame"),
    look=dict(type="touch_strip"),
    material="printed plastic sheet",
    colour="#3d3d3e",
    finish="fine matt grain, dark grey; lines and triangles white",
    motion=dict(type="touch", axis="x", travel=top(115.67, "length of the strip")),
    maker_part="DEC3674",
    refs=[("TOP", "plan"), ("CFX", "from above, close range"), ("HERO", "at an angle"), ("LIST2", "part list")],
    detail=[
        "25 upright lines between two triangles that point upward.",
        "The plan drawing has more and closer lines (step 3.04 mm); the pictures all show 25 with a step of 3.92 mm, so the pictures are used.",
    ],
    build=["Flat sheet, print the lines and triangles."],
    unknown=["depth under the plate"],
)
SX = turned([[0, 3.047], [2.0, 3.047], [2.45, 2.75], [3.35, 1.498], [4.1, 0.2], [4.7, -0.9], [4.7, -2.4]])
SY = turned([[0, 3.047], [2.2, 3.047], [2.45, 2.85], [2.98, -1.0], [2.98, -2.4]])
P.part(
    "input_switch",
    "Cap of the input select switch",
    "switch",
    dict(w=flat(9.39, "foot of the cap", 0.3), d=flat(5.954, "foot of the cap", 0.3), h=rear(3.047, "top above the top face")),
    dims=dict(
        top_w=flat(3.996, "light grey flat top", 0.3),
        top_d=flat(4.595, "light grey flat top", 0.3),
        side_w_at_1_5=rear(6.693, "side view, 1.5 mm above the plate"),
        groove_w=flat(0.55, "dark groove between two ribs", 0.2),
        groove_len=photo(4.0, "HERO", "groove on the top", 0.5),
        step=flat(4.395, "dots of the bracket: position to position", 0.5),
    ),
    profile=solids(
        dict(pts=SX, d=8, within=dict(pts=SY, d=12, turn=90)),
        dict(box=[0.55, 4.0, 1], at=[0, 0, 2.55], cut=True),
        dict(box=[0.25, 4.2, 0.15], at=[-0.75, 0, 3.0]),
        dict(box=[0.25, 4.2, 0.15], at=[0.75, 0, 3.0]),
        src="REAR+TOPR+HERO",
        c="photo",
        tol=0.3,
        what="seen from the front and from the end",
    ),
    look=dict(type="switch", positions=3),
    material="ABS (est)",
    colour="#2b2b2c",
    finish="fine matt grain; the slanted sides look lighter",
    motion=dict(
        type="slide", axis="x", positions=["DECK 1 (DECK 2)", "DECK 3 (DECK 4)", "PHONO/LINE"], shown="PHONO/LINE, right end"
    ),
    maker_part="DAC2753",
    refs=[
        ("REAR", "side view"),
        ("HERO", "both switches at an angle"),
        ("CSW", "from above"),
        ("TOPR", "from above"),
        ("LIST2", "part list"),
    ],
    detail=[
        "Small hipped block: slanted, slightly hollow sides left and right, steep front and rear face, flat top with a groove between two fine ribs.",
        "The maker's pictures show both switches at the right end of the recess.",
    ],
    build=["Block from the two outlines.", "Cut the groove, add the two ribs."],
    unknown=["the part in the recess"],
)
P.part(
    "switch_well",
    "Recess of the input select switch",
    "bezel",
    dict(w=B["F539"].w, d=B["F539"].h, h=est(3.0, "the hollow looks 2 to 3 mm deep", 1)),
    dims=dict(
        opening_w=B["F539"].w,
        opening_d=B["F539"].h,
        opening_corner_r=B["F539"].r,
        inner_w=B["F537"].w,
        inner_d=B["F537"].h,
        inner_corner_r=B["F537"].r,
        depth=est(2.4, "the hollow looks 2 to 3 mm deep", 0.8),
    ),
    profile=solids(
        dict(box=[18.76, 7.891, 2.8], r=1.17),
        dict(box=[17.56, 6.683, 5], r=0.6, at=[0, 0, 0.6], cut=True),
        src="TOP+HERO",
        c="photo",
        base="floor of the recess",
    ),
    look=dict(type="label"),
    material="ABS, part of the upper case",
    colour="#1a1a1b",
    finish="fine matt grain",
    maker_part="DNK6738",
    refs=[("TOP", "plan"), ("HERO", "at an angle"), ("CSW", "from above")],
    detail=["Black edge 0.6 mm wide in the opening of the plate, then upright walls and a grained floor."],
    build=["Tray with rounded corners."],
    unknown=["depth"],
)
P.part(
    "meter_lens",
    "Window of the level display",
    "lens",
    dict(
        w=X["F1014"].w,
        d=X["F1014"].h,
        h=photo(
            0.9,
            "PANG+PFRONT+HERO+HIGH",
            "words and lights lie 0.9 mm under the top face in four solved pictures; the front is level with the plate",
            0.3,
        ),
    ),
    dims=dict(
        corner_r=X["F1014"].r,
        opening_w=mix(35.0, "opening of the plate, 259.0 to 294.0"),
        opening_d=mix(65.0, "opening of the plate, 208.0 to 273.0"),
        opening_corner_r=mix(0.8, "corners of the opening", 0.2),
        leds_below_window_top=photo(0.9, "PANG+PFRONT+HERO+HIGH", "shift of the lights in four solved pictures", 0.3),
    ),
    profile=solids(
        dict(box=[34.02, 63.89, 0.9], r=0.8, bevel=0.1, alpha=0.4),
        dict(box=[33.96, 63.83, 0.3], r=0.8, at=[0, 0, -0.6], colour="#040405"),
        src="MIX+PANG",
        base="0.9 mm under the top face",
    ),
    look=dict(type="led_meter"),
    material="clear plastic, smoked",
    colour="#0a0a0b",
    finish="glossy, level with the plate",
    maker_part="DAH3103",
    refs=[("MIX", "plan"), ("CLEV", "from above, lit"), ("HERO", "at an angle, lit"), ("LIST2", "part list")],
    detail=[
        "Black glossy window; the words LEVEL, CH 1, MASTER, CH 2 are printed on its underside in light grey.",
        "Behind it four columns of lights: 24 small squares for each channel, 12 bars twice for the master.",
    ],
    build=["Sheet with 0.8 mm corners, 0.5 mm dark gap to the plate.", "Light columns behind it."],
    unknown=["thickness"],
)
LG, LO, LR = "#7cf03c", "#ff9a1e", "#ff3322"


def column(id, name, w, d, ys, colours, refs, **k):
    P.part(
        id,
        name,
        "led",
        dict(
            w=flat(w, "width of one light", 0.15),
            d=flat(round(ys[-1] - ys[0] + d, 2), "first to last light", 0.4),
            h=est(0.2, "light spot", 0.1),
        ),
        dims=dict(light_d=flat(d, "depth of one light", 0.15), light_count=flat(len(ys), "counted", 0), **k),
        profile=solids(
            *[
                dict(box=[w, d, 0.2], at=[0, round(y - (ys[0] + ys[-1]) / 2, 3), 0], colour=c, glow=1.5)
                for y, c in zip(ys, colours)
            ],
            src="CLEV+TOPR",
            c="photo",
        ),
        look=dict(type="led"),
        material="LED behind a mask",
        colour=LG,
        finish="lit",
        light=dict(
            colours=dict(rear_group=LR, next_two=LO, front_three=LG),
            unlit="#c9c6c0",
            unlit_look="switched off every light is a small pale grey-white field, all of one colour",
        ),
        refs=refs,
        detail=["From the rear: one group red, two groups orange, three groups green."],
        build=["Row of small lit fields right under the window, 0.9 mm below the top face."],
    )


GY = [220.86, 228.85, 236.74, 244.73, 253.03, 261.02]
LV = [("CLEV", "from above, lit"), ("HERO", "at an angle, lit"), ("MIX", "plan")]
column(
    "leds_channel",
    "Level lights of a channel, 24 squares in six groups",
    1.3,
    1.3,
    [round(g + 0.65 + 1.62 * i, 2) for g in GY for i in range(4)],
    [c for c in (LR, LO, LO, LG, LG, LG) for i in range(4)],
    LV,
    step=flat(1.618, "light to light in a group", 0.1),
    group_step=flat(8.031, "group to group", 0.1),
)
column(
    "leds_master",
    "Level lights of the master, 12 bars in six groups",
    1.3,
    2.9,
    [round(g + 1.45 + 3.3 * i, 2) for g in GY for i in range(2)],
    [c for c in (LR, LO, LO, LG, LG, LG) for i in range(2)],
    LV,
    step=flat(3.296, "bar to bar in a group", 0.15),
    group_step=flat(8.031, "group to group", 0.1),
)
P.part(
    "dvs_label",
    "Label between SAMPLER VOLUME and the level window",
    "label",
    dict(w=flat(27.97, "round field and flag together", 0.4), d=flat(11.59, "round field", 0.4), h=est(0.1, "sticker", 0.05)),
    dims=dict(
        circle_dia=flat(11.59, "light ring", 0.3),
        disc_dia=flat(9.689, "black disc", 0.3),
        flag_d=flat(9.39, "grey flag right of the disc", 0.3),
    ),
    profile=solids(
        dict(box=[22.08, 9.39, 0.1], r=0.5, at=[2.947, 1.299, 0], colour="#919191"),
        dict(cyl=[11.59, 0.11], at=[-8.091, 0, 0], colour="#919191"),
        dict(cyl=[9.689, 0.13], at=[-8.091, 0, 0], colour="#0a0a0b"),
        src="TOPR+CDVS",
        c="photo",
        tol=0.4,
    ),
    look=dict(type="label"),
    material="printed film, stuck on",
    colour="#919191",
    finish="satin",
    maker_part="DRW2734",
    refs=[("CDVS", "close range"), ("HERO", "at an angle"), ("TOPR", "from above"), ("LIST2", "part list")],
    detail=["Grey flag with a round black disc at its left end.", "Carries a partner logo: that part stays blank."],
    build=["Flat print 0.1 mm thick."],
)

# ---- pieces of the rear wall (their height points out of the wall, x to the viewer's right, y down) ------------------------------------------------
STEEL, GOLD, DARKS = "#b9babd", "#d0a94a", "#2c2c2d"
RP = [("REAR", "rear view drawing"), ("REARR", "straight from behind"), ("SREAR", "rear side at an angle")]
rp = lambda v, how, tol=0.15: photo(v, "REARR", how, tol)
out = (
    lambda v, how="line in the top view behind the case", tol=0.2: top(v, how, tol) + SINK
)  # stands on the sunk field, so its own height is what the plan shows + the depth of the field


def tubez(r0, r1, z0, z1, **k):
    return dict(rz=[[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]], **k)


P.part(
    "power_switch",
    "STANDBY/ON key",
    "button",
    dict(w=rp(15.36, "key, straight from behind"), d=rp(11.58, "key, straight from behind"), h=out(3.996)),
    dims=dict(
        corner_r=rp(1.3, "corner"),
        pocket_w=rp(16.66, "black gap round the key"),
        pocket_d=rp(12.58, "black gap round the key"),
        pressed_in=est(2.0, "usual travel of a push switch", 1),
    ),
    profile=solids(
        dict(inset=[[0, -4], [0, 3.6], [0.5, 3.996 + S0]], w=15.36, d=11.58, r=1.3),
        src="REARR+TOP",
        c="photo",
        tol=0.3,
        base="smooth field of the rear wall",
    ),
    look=dict(type="switch", positions=2),
    material="ABS (est)",
    colour=DARKS,
    finish="fine matt grain",
    motion=dict(type="press", axis="-z", latching=True, positions=["out = STANDBY", "in = ON"], shown="out"),
    maker_part="DAC2306",
    refs=RP + [("CREAR", "close range"), ("LIST2", "part list")],
    detail=[
        "Rounded key in a rectangular opening, with an upright guard rib at each side.",
        "The rear drawing shows a narrower key (13.86 mm) with ribs closer together; the renders agree with each other and are used.",
    ],
    build=["Rounded box with a soft front edge."],
    unknown=["travel"],
)
P.part(
    "switch_guard",
    "Guard rib beside the STANDBY/ON key",
    "strip",
    dict(w=rp(1.4, "rib"), d=rp(13.9, "rib, z 10.5 to 24.4"), h=out(2.897)),
    profile=solids(dict(box=[1.4, 13.9, 2.897 + S0], r=0.69, bevel=0.25), src="REARR+TOP", c="photo"),
    look=dict(type="label"),
    material="ABS, part of the upper case",
    colour=DARKS,
    finish="fine matt grain",
    maker_part="DNK6738",
    refs=RP + [("CREAR", "close range")],
    detail=["Round-ended rib that keeps the key from being pressed by accident."],
    build=["Bar with round ends."],
)
HK = [
    [-8.43, -10.4],
    [-8.43, 0.32],
    [-5.4, 8.6],
    [-4.9, 9.4],
    [-4.1, 9.85],
    [4.1, 9.85],
    [4.9, 9.4],
    [5.4, 8.6],
    [8.43, 0.32],
    [8.43, -10.4],
]  # x, z against the middle (71.40, 27.4)
P.part(
    "cord_hook",
    "Hook for the cable of the power supply",
    "bezel",
    dict(w=rp(16.86, "upright sides"), d=rp(20.84, "z 16.44 to 37.28"), h=out(7.592)),
    dims=dict(
        top_w=rp(8.2, "flat upper edge"),
        upright_to_z=rp(27.1, "where the sides begin to slope"),
        pocket_w=rp(15.1, "pocket round the screw"),
        pocket_top_z=rp(23.67, "pocket"),
        pocket_bottom_z=rp(17.33, "pocket"),
        pocket_r=rp(2.3, "corner of the pocket"),
        gap_for_cable=est(5.0, "the cable is hooked behind the plate", 2),
    ),
    profile=solids(
        dict(xy=[[x, -z] for x, z in HK], h=2.4, at=[0, 0, 7.592 + S0 - 2.4], round=0.35),
        dict(box=[16.86, 7.5, 7.592 + S0 - 1.2], r=0.4, at=[0, 6.65, 0]),
        dict(box=[15.1, 6.34, 9], r=2.2, at=[0, 6.9, 2.0], cut=True),
        src="REARR+TOP",
        c="photo",
        tol=0.3,
        base="smooth field of the rear wall; the point is x 71.40, z 27.44",
    ),
    look=dict(type="label"),
    material="ABS (est)",
    colour=DARKS,
    finish="fine matt grain",
    maker_part="DNK6084",
    refs=RP + [("CREAR", "close range"), ("EXPL", "no. 40"), ("SREAR", "at an angle")],
    detail=[
        "Upright plate, narrower toward the top, on a foot that is screwed to the wall in a pocket at its lower end.",
        "The cable of the power supply is laid behind the plate, so that it can not be pulled out.",
    ],
    build=["Plate from the outline, 2.4 mm thick, 6 mm off the wall.", "Foot with the pocket for the screw."],
    unknown=["thickness of the plate and shape of the foot"],
)


def cross_screw(id, name, head, h, number, refs, colour, how, tol=0.2, cw=0.62, slot=0.8, src="REARR", **k):
    P.part(
        id,
        name,
        "screw",
        dict(dia=rp(head, how, tol), h=h),
        dims=dict(
            cross_w=rp(round(head * cw, 2), "length of the cross recess", 0.3),
            cross_slot=rp(slot, "width of the cross recess", 0.2),
        ),
        profile=solids(
            dict(
                rz=[
                    [0, 0],
                    [head / 2, 0],
                    [head / 2, float(h) * 0.3],
                    [head / 2 * 0.86, float(h) * 0.72],
                    [head / 2 * 0.5, float(h)],
                    [0, float(h)],
                ]
            ),
            *[dict(box=[head * cw, slot, 3], at=[0, 0, max(0.2, float(h) - 0.9)], turn=a, cut=True) for a in (0, 90)],
            src=src,
            c="photo",
            base="surface under the head",
        ),
        look=dict(type="screw"),
        material="steel",
        colour=colour,
        finish="plated",
        maker_part=number,
        refs=refs,
        build=["Round head with a cross recess."],
        **k,
    )


HH = est(1.7, "usual head of a screw this size; seen from the front only", 0.5)
cross_screw(
    "screw_hook",
    "Screw of the cable hook",
    6.1,
    est(2.2, "usual head of a screw this size", 0.5),
    "BBZ26P060FTB",
    RP + [("EXPL", "no. 56")],
    "#77787a",
    "head, straight from behind",
)
cross_screw(
    "screw_socket",
    "Screw of the RCA and XLR sockets",
    4.7,
    HH,
    "BPZ30P080FNI",
    RP + [("CREAR", "close range"), ("LIST2", "part list")],
    "#a4a5a8",
    "head, straight from behind",
)
cross_screw(
    "screw_usb",
    "Screw of the USB socket",
    5.2,
    HH,
    "BBZ30P060FTC",
    RP + [("CREAR", "close range")],
    "#6d6e70",
    "head, straight from behind",
)
P.part(
    "dc_jack",
    "DC IN socket",
    "socket",
    dict(dia=rp(12.6, "outer edge of the countersink"), h=est(0.1, "sunk: nothing stands out in the top view", 0.3)),
    dims=dict(
        countersink_inner_dia=rp(9.9, "foot of the slanted ring"),
        sleeve_dia=rp(7.7, "outer edge of the metal ring"),
        hole_dia=rp(5.0, "opening for the plug", 0.1),
        pin_dia=rp(2.85, "pin; the drawing says the same", 0.15),
        pin_hole_dia=rp(0.85, "hole in the pin", 0.15),
    ),
    profile=solids(
        tubez(4.95, 6.3, -2.2, 0.05, colour="#2a2a2b"),
        dict(rz=[[4.95, -1.4], [6.31, 0.06], [6.31, 1], [4.95, 1], [4.95, -1.4]], cut=True),
        dict(cyl=[9.95, 0.4], at=[0, 0, -2.4], colour="#0a0a0b"),
        tubez(2.5, 3.85, -6, -0.9, colour="#77787a", metal=True),
        dict(cyl=[5.1, 0.4], at=[0, 0, -7], colour="#050506"),
        tubez(0.42, 1.42, -6.8, -1.4, colour="#9c9da0", metal=True),
        src="REARR",
        c="photo",
        base="smooth field of the rear wall",
    ),
    look=dict(type="socket", style="dc"),
    material="metal sleeve in black plastic",
    colour="#2a2a2b",
    finish="satin",
    refs=RP + [("CREAR", "close range")],
    detail=[
        "Slanted countersink in the wall, then a metal ring round the opening of the plug, with the pin in the middle.",
        "Plug: 12 V, minus outside, plus on the pin.",
    ],
    build=["Countersink, ring, pin."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rear(8.421, "metal shell"), d=rear(7.762, "metal shell"), h=est(0.3, "level with its plate", 0.3)),
    dims=dict(
        cut_corner=rear(1.718, "slanted upper corners"),
        tongue_w=rear(5.584, "white or grey tongue"),
        tongue_h=rear(3.167, "tongue"),
        shell_t=rp(0.4, "bright edge of the shell", 0.15),
        depth=est(9, "seen as black", 3),
    ),
    profile=solids(
        dict(
            xy=[[x * 4.21, y * 3.88] for x, y in [(-1, 1), (1, 1), (1, -0.56), (0.59, -1), (-0.59, -1), (-1, -0.56)]],
            h=4,
            at=[0, 0, -3.7],
            colour=STEEL,
            metal=True,
        ),
        dict(
            xy=[[x * 3.85, y * 3.5] for x, y in [(-1, 1), (1, 1), (1, -0.52), (0.6, -1), (-0.6, -1), (-1, -0.52)]],
            h=9,
            at=[0, 0, -3.3],
            cut=True,
        ),
        dict(
            xy=[[x * 3.85, y * 3.5] for x, y in [(-1, 1), (1, 1), (1, -0.52), (0.6, -1), (-0.6, -1), (-1, -0.52)]],
            h=0.2,
            at=[0, 0, -3.35],
            colour="#050506",
        ),
        dict(box=[5.58, 3.17, 3.0], r=0.3, at=[0, 0, -3.2], colour="#6a6b6d"),
        src="REAR+REARR",
        base="its cover plate",
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, plastic tongue",
    colour=STEEL,
    finish="tin-plated",
    refs=RP + [("CREAR", "close range"), ("SMAIN", "socket on the main board")],
    detail=["Shell with two slanted upper corners, flat side down.", "Tongue with four contacts, two above and two below."],
    build=["Shell, black inside, tongue 5.6 x 3.2 mm."],
)
P.part(
    "usb_plate",
    "Steel plate round the USB socket",
    "panel",
    dict(w=rear(15.14, "plate"), d=rear(18.21, "z 10.58 to 28.81 with the ear"), h=est(0.8, "usual sheet", 0.3)),
    dims=dict(
        plate_h=rear(14.15, "z 10.58 to 24.75"),
        corner_r=rear(1.079, "corner"),
        ear_r=rear(3.077, "round ear for the screw"),
        hole_w=rear(11, "opening round the socket"),
        hole_h=rear(10.2, "opening round the socket"),
    ),
    profile=solids(
        dict(box=[15.12, 14.13, 0.8], r=1.07),
        dict(cyl=[6.153, 0.8], at=[0, -8.051, 0]),
        src="REAR",
        base="smooth field of the rear wall; the point is the middle of the plate without the ear",
    ),
    look=dict(type="label"),
    material="steel sheet",
    colour=STEEL,
    finish="bright, fine matt",
    refs=RP + [("CREAR", "close range")],
    detail=["Bright plate with a round ear on top that takes the screw."],
    build=["Sheet with an ear."],
    unknown=["thickness"],
)


def nut_jack(id, name, refs, h, **k):
    P.part(
        id,
        name,
        "socket",
        dict(dia=rp(16.17, "corners of the nut", 0.2), h=h),
        dims=dict(
            washer_dia=rp(16.5, "washer behind the nut", 0.2),
            nut_flats=rp(14.0, "across flats", 0.15),
            nut_hole_dia=rp(12.1, "thread hole of the nut"),
            bush_dia=rp(10.5, "black ring of the bush"),
            gold_dia=rp(9.2, "gold ring"),
            copper_dia=rp(7.7, "inner ring"),
            hole_dia=rp(6.3, "opening for the 6.35 mm plug", 0.1),
            depth=est(20, "the plug is 32 mm long; seen as black", 8),
        ),
        profile=solids(
            dict(cyl=[16.5, 0.5], colour="#8f9093", metal=True),
            dict(
                xy=[
                    [round(8.083 * math.cos(math.radians(a)), 3), round(8.083 * math.sin(math.radians(a)), 3)]
                    for a in range(0, 360, 60)
                ],
                h=2.0,
                at=[0, 0, 0.5],
                colour="#c9cacd",
                metal=True,
            ),
            dict(cyl=[12.1, 4], at=[0, 0, 0.6], cut=True),
            tubez(4.6, 5.25, 0.3, float(h) - 0.1, colour="#2d2d2e"),
            tubez(3.85, 4.6, 0.3, float(h), colour=GOLD, metal=True),
            tubez(3.15, 3.85, 0.3, float(h) - 0.5, colour="#b07a46", metal=True),
            dict(cyl=[12, 0.1], at=[0, 0, 0.25], colour="#070708"),
            src="REARR+TOP",
            c="photo",
            base="smooth field of the rear wall",
        ),
        look=dict(type="socket", style="jack_635"),
        material="brass bush, nickel nut, black plastic body",
        colour="#c9cacd",
        finish="nut bright nickel, lip of the bush gold",
        refs=refs,
        detail=[
            "Hexagon nut with two flats level, over a round washer.",
            "Gold lip with a copper-coloured inner ring, black hole.",
        ],
        build=["Washer, nut, bush, black hole."],
        **k,
    )


nut_jack(
    "jack_635",
    "6.35 mm jack with hexagon nut: MIC and BOOTH",
    RP + [("CREAR", "close range"), ("LIST2", "part list, nut NKX2FNI")],
    out(2.997),
    maker_part="NKX2FNI",
)
P.part(
    "jack_635_front",
    "6.35 mm PHONES jack",
    "socket",
    dict(dia=fro(10.6, "collar"), h=top(0.80, "collar before the front wall") + SINK),
    dims=dict(
        gold_dia=fro(10, "outer edge of the gold ring"),
        gold_inner_dia=fro(7.032, "inner edge of the gold ring"),
        hole_dia=fro(6.433, "opening for the 6.35 mm plug"),
        wall_hole_dia=fro(11.2, "hole in the wall"),
    ),
    profile=solids(
        tubez(4.995, 5.294, -4, 0.6 + S0, colour="#1c1c1d"),
        dict(
            rz=[
                [3.197, -4],
                [4.995, -4],
                [4.995, 0.8 + S0 - 0.15],
                [4.795, 0.8 + S0],
                [3.516, 0.55 + S0],
                [3.217, 0],
                [3.197, -4],
            ],
            colour=GOLD,
            metal=True,
        ),
        dict(cyl=[9, 0.1], at=[0, 0, -4.1], colour="#050506"),
        src="FRONT+TOP",
        base="smooth field of the front wall",
    ),
    look=dict(type="socket", style="jack_635"),
    material="brass, gold-coloured",
    colour=GOLD,
    finish="polished gold ring, black hole",
    refs=[("FRONT", "front view drawing"), ("HERO", "at an angle"), ("TOP", "plan: how far it stands out")],
    detail=["Shining gold funnel ring round the black hole, no nut."],
    build=["Funnel ring, dark collar, black hole."],
)
P.part(
    "jack_35",
    "3.5 mm PHONES jack",
    "socket",
    dict(dia=fro(7.002, "collar"), h=top(0.30, "collar before the front wall") + SINK),
    dims=dict(
        inner_ring_dia=fro(6.003, "inner edge of the collar"),
        hole_dia=fro(3.596, "opening for the 3.5 mm plug"),
        wall_hole_dia=fro(7.602, "hole in the wall"),
    ),
    profile=solids(
        dict(
            rz=[
                [1.798, -4],
                [3.496, -4],
                [3.496, 0.15 + S0],
                [3.296, 0.3 + S0],
                [2.997, 0.3 + S0],
                [2.897, 0.1 + S0],
                [1.948, 0.1 + S0],
                [1.798, -0.05 + S0],
                [1.798, -4],
            ]
        ),
        dict(cyl=[6, 0.1], at=[0, 0, -4.1], colour="#020203"),
        src="FRONT+TOP",
        base="smooth field of the front wall",
    ),
    look=dict(type="socket", style="jack_35"),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin",
    refs=[("FRONT", "front view drawing"), ("HERO", "at an angle"), ("TOP", "plan")],
    detail=["Black collar with a fine rim, black hole."],
    build=["Collar, black hole."],
)


def rca(id, name, colour, word):
    P.part(
        id,
        name,
        "socket",
        dict(dia=rp(10.78, "black housing ring"), h=out(4.195)),
        dims=dict(
            shell_dia=rp(8.34, "outer edge of the gold shell"),
            shell_inner_dia=rp(6.1, "inner edge of the shell"),
            pin_hole_dia=rp(3.0, "hole for the pin"),
            ring_h=out(0.999, "housing ring behind the shell: read from the shading", 0.6),
        ),
        profile=solids(
            tubez(3.0, 5.39, 0, 1.0, colour="#1b1b1c"),
            tubez(3.05, 4.17, 0, 4.195 + S0, colour=GOLD, metal=True),
            dict(
                rz=[[1.5, 0], [3.05, 0], [3.05, 4.195 + S0 - 0.5], [2.3, 4.195 + S0 - 0.35], [1.5, 4.195 + S0 - 0.7], [1.5, 0]],
                colour=colour,
            ),
            dict(cyl=[6, 0.1], at=[0, 0, 0.3], colour="#050506"),
            src="REARR+TOP",
            c="photo",
            base="smooth field of the rear wall",
        ),
        look=dict(type="socket", style="rca"),
        material="brass shell, plastic insulator",
        colour=colour,
        finish="shell gold, insulator glossy",
        refs=RP + [("CREAR", "close range"), ("SMAIN", "sockets on the main board")],
        detail=[
            f"{word}. Gold shell round a coloured insulator, black hole for the pin.",
            "A black ring of the housing shows between shell and steel plate.",
        ],
        build=["Ring, shell, insulator, black hole."],
    )


rca("rca_red", "RCA socket, right channel", "#d8262b", "Red")
rca("rca_white", "RCA socket, left channel", "#e9e9ea", "White")
P.part(
    "rca_plate",
    "Steel plate behind a pair of RCA sockets",
    "panel",
    dict(
        w=rp(26.74, "both lobes"), d=rp(17.5, "z 12.17 to 29.8"), h=est(0.6, "usual sheet; sunk in the opening of the wall", 0.3)
    ),
    dims=dict(
        lobe_r=rp(6.37, "round lobes"),
        hole_r=rp(5.39, "openings for the sockets"),
        spacing=rear(14.0, "socket to socket", 0.05),
        ear_r=rp(4.28, "round ear with the screw"),
        ear_up=rp(7.0, "screw above the sockets"),
        wall_opening_r=rp(7.2, "opening of the wall round each lobe"),
        wall_slot_w=rp(3.0, "small slot below, between the lobes"),
    ),
    profile=solids(
        *[dict(cyl=[12.74, 0.6], at=[x, 0, 0]) for x in (-7, 7)],
        dict(cyl=[8.56, 0.6], at=[0, -7.0, 0]),
        dict(box=[8.6, 7.6, 0.6], at=[0, -1.0, 0]),
        src="REARR",
        c="photo",
        base="floor of the opening; the point is the middle between the sockets",
    ),
    look=dict(type="label"),
    material="steel sheet",
    colour="#9b9c9f",
    finish="fine matt, bright",
    refs=RP + [("CREAR", "close range")],
    detail=[
        "Two lobes round the sockets and an ear on top for the screw.",
        "Round the lobes a dark gap 0.8 mm wide, then the edge of the opening.",
    ],
    build=["Sheet from three circles and a bridge."],
    unknown=["thickness and depth"],
)
P.part(
    "earth_terminal",
    "SIGNAL GND terminal",
    "terminal",
    dict(dia=rp(13.3, "bright dished washer", 0.3), h=out(6.093)),
    dims=dict(
        cup_dia=rear(16.15, "round hollow in the wall"),
        head_dia=rear(9.6, "screw head"),
        head_flat_dia=rear(8.241, "flat top of the head"),
        cross_w=rp(3.6, "cross recess", 0.3),
    ),
    profile=solids(
        dict(rz=[[0, 0], [6.65, 0], [6.65, 0.5], [4.9, 1.2], [0, 1.2]]),
        dict(cyl=[5, 6.093 + S0 - 1.5]),
        dict(rz=[[0, 3.197], [4.795, 3.197], [4.795, 6.093 + S0 - 0.5], [4.116, 6.093 + S0], [0, 6.093 + S0]]),
        dict(box=[3.6, 0.75, 3], at=[0, 0, 6.093 + S0 - 1.2], cut=True),
        dict(box=[0.75, 3.6, 3], at=[0, 0, 6.093 + S0 - 1.2], cut=True),
        src="REAR+REARR+TOP",
        base="floor of the hollow",
    ),
    look=dict(type="terminal"),
    material="steel, nickel-plated",
    colour="#cfd0d2",
    finish="polished",
    motion=dict(type="turn", axis="z", note="turned by hand or screwdriver"),
    maker_part="DKE1015, WS40FNI",
    refs=RP + [("EXPL", "no. 43 and 48"), ("CREAR", "close range")],
    detail=["Round head with a cross recess over a dished washer, in a shallow round hollow of the wall."],
    build=["Washer, neck, head."],
    unknown=["depth of the hollow"],
)
P.part(
    "phono_switch",
    "LINE/PHONO slide switch",
    "switch",
    dict(w=rear(8.111, "opening"), d=rear(5.414, "opening"), h=est(0.2, "the grip ends about level with the wall", 0.4)),
    dims=dict(
        grip_w=rp(2.7, "ribbed grip", 0.2),
        grip_d=rp(3.2, "ribbed grip", 0.3),
        travel=est(2.0, "the two dots stand 2.0 mm apart", 0.3),
        corner_r=rear(0.4, "corner of the opening", 0.2),
    ),
    profile=solids(
        dict(box=[8.111, 5.414, 0.3], r=0.4, at=[0, 0, -3.2], colour="#070708"),
        *[dict(box=[0.38, 3.2, 3.2], at=[1.03 + 0.56 * i, 0, -3.0], colour="#5b5c5e") for i in range(-2, 3)],
        dict(box=[2.7, 3.2, 2.7], at=[1.03, 0, -3.0], colour="#3c3d3f"),
        src="REAR+REARR",
        base="smooth field of the rear wall",
    ),
    look=dict(type="switch", positions=2),
    material="black plastic, grey grip",
    colour="#3c3d3f",
    finish="ribbed grip",
    motion=dict(type="slide", axis="x", positions=["LINE", "PHONO"], shown="PHONO (right, seen from behind)"),
    refs=RP + [("CREAR", "close range")],
    detail=["Black window with a grip of five upright ribs that stands at the PHONO side in the maker's picture."],
    build=["Black box, ribbed grip."],
    unknown=["depth"],
)
PIN = lambda x, y: dict(rz=[[0, -9], [1.0, -9], [1.0, -1.3], [0.7, -0.8], [0, -0.8]], at=[x, y, 0], colour="#d9c26a", metal=True)
P.part(
    "xlr_out",
    "XLR output, male",
    "socket",
    dict(dia=rp(21.5, "body", 0.15), h=est(0.6, "nothing stands out in the top view", 0.4)),
    dims=dict(
        insert_dia=rp(15.2, "black room with the pins", 0.15),
        pin_dia=rp(2.0, "gold dots, straight from behind", 0.3),
        pin_spacing=rp(3.7, "pins beside and below the middle", 0.1),
        latch_w=rp(9.3, "notch for the latch of the plug", 0.15),
        latch_top_z=rp(37.95, "upper edge of the notch above the desk", 0.15),
        depth=est(12, "seen as black", 4),
    ),
    profile=solids(
        tubez(7.6, 10.75, -9, 0.6, colour="#3f4042"),
        dict(cyl=[15.3, 0.3], at=[0, 0, -9.2], colour="#0b0b0c"),
        PIN(-3.7, 0),
        PIN(3.7, 0),
        PIN(0, 3.72),
        src="REARR",
        c="photo",
        base="its cover plate",
    ),
    look=dict(type="socket", style="xlr_male"),
    material="die-cast housing, plastic insert",
    colour="#3f4042",
    finish="fine matt, dark grey",
    refs=RP + [("CREAR", "close range"), ("SMAIN", "sockets on the main board")],
    detail=[
        "Wide dark flange round a deep black room with three gold pins: two beside the middle, one below.",
        "A notch for the latch of the plug shows above the flange.",
    ],
    build=["Ring, black room, three pins."],
    unknown=["depth"],
)
XE = [(-12.98, 0), (12.98, 0)]  # R at the viewer's left, L at the right, against the middle x 357.89
P.part(
    "xlr_plate",
    "Steel plate behind the two XLR outputs",
    "panel",
    dict(w=rp(51.4, "both lobes"), d=rp(27.5, "with the ears"), h=est(0.8, "usual sheet", 0.3)),
    dims=dict(
        lobe_r=rp(12.72, "round lobes"),
        hole_r=rp(11.4, "openings for the sockets"),
        spacing=rear(25.99, "socket to socket"),
        ear_r=rp(3.75, "ears with the screws"),
        ear_dx=rear(9.899, "screw beside the middle of its socket"),
        ear_dy=rear(9.899, "screw above and below the middle of its socket"),
    ),
    profile=solids(
        *[dict(cyl=[25.44, 0.8], at=[x, 0, 0]) for x, _ in XE],
        *[dict(cyl=[7.5, 0.8], at=[x + s * -9.9, s * -9.9, 0]) for x, _ in XE for s in (1, -1)],
        dict(box=[8, 12, 0.8], at=[0, 0, 0]),
        *[dict(cyl=[22.8, 3], at=[x, 0, -0.5], cut=True) for x, _ in XE],
        src="REARR+REAR",
        c="photo",
        base="smooth field of the rear wall; the point is the middle between the sockets",
    ),
    look=dict(type="label"),
    material="steel sheet",
    colour="#a8a9ac",
    finish="fine matt, bright",
    refs=RP + [("CREAR", "close range")],
    detail=[
        "One sheet for both sockets: a ring round each, an ear at the upper left and at the lower right of each (seen from behind), a bridge in the middle."
    ],
    build=["Sheet from circles and a bridge, two round openings."],
    unknown=["thickness"],
)
P.part(
    "kensington_slot",
    "Slot for a Kensington lock",
    "socket",
    dict(w=rear(3.127, "opening"), d=rear(7.132, "opening"), h=est(0.05, "opening in the wall", 0.1)),
    dims=dict(corner_r=rear(0.6, "corner", 0.2), rim_w=rp(0.25, "bright edge", 0.15)),
    profile=solids(
        dict(box=[3.127, 7.132, 0.05], r=0.6, at=[0, 0, 0], colour="#8c8d90", metal=True),
        dict(box=[2.7, 6.7, 0.03], r=0.45, at=[0, 0, 0.04], colour="#030304"),
        src="REAR+REARR",
        base="smooth field of the rear wall",
    ),
    look=dict(type="socket", style="kensington"),
    material="hole with a steel plate behind it",
    colour="#030304",
    finish="black hole, fine bright edge",
    refs=RP + [("EXPL", "rear wall")],
    detail=["Upright slot with rounded corners and a fine bright edge."],
    build=["Cut the slot, steel plate 1 mm behind the wall."],
    unknown=["depth"],
)

# ---- the assembly ----------------------------------------------------------------------------------------------------------------------------------
P.place(
    "bottom_case",
    "body",
    float(W) / 2,
    float(D) / 2,
    FOOT,
    note="z: lowest line of the case; its outline is given in heights above the desk, so the piece itself starts at z 0",
)
P.items[-1]["z"] = 0.0
P.place(
    "bottom_tray", "tray", float(W) / 2, float(D) / 2, FOOT, parent="body", note="from below, between the front and the rear wall"
)
P.place(
    "top_cover",
    "cover",
    top(276.5, "middle of the plate outline"),
    top(160.01, "middle of the plate outline"),
    H - PLT,
    parent="body",
)
FEET = [
    ("rear_left", 59.5, 16.9),
    ("rear_right", 493.46, 16.9),
    ("middle_rear", 276.48, 109.7),
    ("middle_front", 276.48, 210.1),
    ("front_left", 59.5, 303.0),
    ("front_right", 493.46, 303.0),
]
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot.{n}",
        fro(x, "front and rear view"),
        photo(y, "UBOT+EXPL", "mean of the underside photo and the exploded view, 1.5 mm apart at most", 1),
        0.3 if "middle" in n else 0.0,
        parent="tray",
    )
for i, (x, y) in enumerate(HOLES):
    P.place(
        "screw_3x10",
        f"screw.case_{i + 1}",
        ub(x, "middle of the dark well", 0.8),
        ub(y, "middle of the dark well", 0.8),
        FOOT + POST,
        rot=(23 * i) % 90,
        parent="tray",
        face="bottom",
        note="z is the floor of its well",
    )
for n, x, y in JOGS:
    P.place(
        "screw_3x8",
        f"screw.jog_{n}",
        ub(x, "middle of the well", 0.8),
        ub(y, "middle of the well", 0.8),
        FOOT + JPOST,
        parent="tray",
        face="bottom",
        note="z is the floor of its well",
    )
P.place(
    "bottom_print",
    "tray.print",
    ub(401.65, "middle of the printed field", 0.8),
    ub(78.4, "middle of the printed field", 0.8),
    FOOT,
    parent="tray",
    face="bottom",
)
P.place(
    "serial_sticker",
    "tray.sticker",
    ub(463.8, "middle of the sticker", 0.8),
    ub(102.05, "middle of the sticker", 0.8),
    FOOT,
    parent="tray",
    face="bottom",
)
LITE = dict(
    white="#f2f2f4",
    cyan="#00d2dc",
    red="#ff161a",
    purple="#a06be8",
    blue="#0785ff",
    orange="#ffb27a",
    aqua="#19d3e6",
    violet="#c46bff",
)
MODES = (
    ("hot_cue", "HOT CUE", "CUE LOOP", 16),
    ("roll", "ROLL", "SAVED LOOP", 17),
    ("slicer", "SLICER", "SLICER LOOP", 18),
    ("sampler", "SAMPLER", "PITCH PLAY", 19),
)
PADS = ("#ff6968", "#f6905b", "#4a9dfa", "#face64", "#11eb6d", "#f29bff", "#50caf9", "#c699ff")
ref = lambda s, n: dict(manual_ref=f"{s} {n}")
for s, k, fx, ch, dk in (("left", 0.0, "FX1", 1, "1/3"), ("right", 1.0, "FX2", 2, "2/4")):
    dx = DX * k
    at = lambda x, y, how="plan": (top(x, how) + dx if k else top(x, how), top(y, how))
    for i, x in enumerate((64.54, 94.53, 124.62)):
        P.put(
            "knob",
            f"{s}.fx{i + 1}_level",
            at(x, 18.85, "middle of the skirt circle"),
            s,
            f"{fx}, knob {i + 1}",
            scale=dict(dots=9, r_mm=9.5, end_deg=150),
            **ref("effects", 1),
        )
    P.put(
        "beats_knob",
        f"{s}.fx_beats",
        at(154.5, 19.01, "middle of the skirt circle"),
        s,
        f"{fx}, beats; press for tap tempo",
        label="BEATS",
        scale=dict(dots=12, r_mm=9.5),
        **ref("effects", 2),
    )
    for i, x in enumerate((64.49, 94.49, 124.48)):
        P.put(
            "key_fx",
            f"{s}.fx{i + 1}_on",
            at(x, 39.84),
            s,
            f"{fx}, effect {i + 1} on",
            cap_text="ON",
            sublabel="FX SELECT",
            light=RED,
            **ref("effects", 3),
        )
    for i, x in enumerate((147.27, 161.83)):
        P.put(
            "key_assign",
            f"{s}.assign{i + 1}",
            at(x, 39.98),
            s,
            f"{fx} assign, channel {i + 1}",
            cap_text=str(i + 1),
            sublabel=str(i + 3),
            group_label=f"{fx} ASSIGN",
            light=RED,
            **ref("effects", 4 + int(k)),
        )
    P.put("assign_bridge", f"{s}.assign_bridge", at(154.55, 39.96), s, "Bridge between the two ASSIGN keys", z_base=H - 2.0)
    P.put(
        "needle_frame",
        f"{s}.needle_frame",
        at(109.5, 57.32, "middle of the frame lines"),
        s,
        "Frame of the needle search strip",
        z_base=H - 2.6,
    )
    P.put(
        "needle_strip",
        f"{s}.needle",
        at(109.59, 57.2, "middle of the strip (F4425)"),
        s,
        "Needle search",
        label="NEEDLE SEARCH",
        z_base=H - 1.6,
        **ref("deck", 3),
    )
    P.put(
        "key_censor",
        f"{s}.censor",
        at(24.49, 57),
        s,
        "Censor; with shift: reverse",
        label="CENSOR",
        sublabel="REVERSE",
        cap_icon="arrow turning back over a dotted circle",
        light=RED,
        **ref("deck", 27),
    )
    P.put(
        "key_grid",
        f"{s}.grid_adjust",
        at(24.49, 88),
        s,
        "Beat grid adjust; with shift: set",
        label="ADJUST",
        sublabel="SET",
        group_label="GRID",
        **ref("deck", 26),
    )
    P.put(
        "key_grid",
        f"{s}.grid_slide",
        at(24.49, 108.95),
        s,
        "Beat grid slide; with shift: clear",
        label="SLIDE",
        sublabel="CLEAR",
        group_label="GRID",
        **ref("deck", 25),
    )
    P.put(
        "jog_rim",
        f"{s}.jog",
        at(109.5, 152.01, "middle of all jog circles"),
        s,
        "Jog wheel",
        sublabel="REV FWD",
        **ref("deck", 2),
    )
    jx, jy = at(109.5, 152.01)
    P.place("jog_ring", f"{s}.jog_ring", jx, jy, H, parent="body")
    P.place("jog_plate", f"{s}.jog_plate", jx, jy, H + 14.18, parent=f"{s}.jog")
    P.place("jog_hub", f"{s}.jog_hub", jx, jy, H + 13.18, parent=f"{s}.jog")
    P.place("jog_light", f"{s}.jog_light", jx, jy, H + 10.38, parent=f"{s}.jog")
    P.put(
        "jog_display",
        f"{s}.jog_display",
        at(109.5, 152.01),
        s,
        "Jog display",
        z_base=H + 12.28,
        inside=f"{s}.jog",
        **ref("deck", 1),
    )
    P.put("key_slip_ring", f"{s}.slip_ring", at(169.49, 85.81), s, "Well of the slip key", z_base=H, inside=f"{s}.slip")
    P.put(
        "key_slip",
        f"{s}.slip",
        at(169.49, 85.81),
        s,
        "Slip; with shift: vinyl mode",
        label="SLIP",
        sublabel="VINYL",
        cap_icon="dot",
        light=RED,
        **ref("deck", 4),
    )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at(196.41, 57.15, "middle of the cap"),
        s,
        "Tempo slider, shown at 0",
        label="TEMPO",
        slot=dict(x=top(196.5, "middle of the slot") + dx, y0=23.5, y1=90.5, w=3.0),
        scale=dict(x0=186.4 + dx, x1=206.6 + dx, y0=27, y1=87, ticks=13, major_every=6, major_line_mm=1.0, line_mm=0.5),
        **ref("deck", 5),
    )
    P.put(
        "key_lock",
        f"{s}.key_lock",
        at(196.49, 108.99),
        s,
        "Key lock; long press: tempo reset; with shift: tempo range",
        label="KEY LOCK / TEMPO RESET",
        sublabel="TEMPO RANGE",
        cap_icon="dash",
        light=RED,
        **ref("deck", 6),
    )
    P.put(
        "key_shift_ring", f"{s}.shift_ring", at(24.49, 195.66), s, "Frame of the shift key", z_base=H - 2.4, inside=f"{s}.shift"
    )
    P.put("key_shift", f"{s}.shift", at(24.49, 195.66), s, "Shift", cap_text="SHIFT", light="#ffffff", **ref("deck", 24))
    P.put("key_sync_ring", f"{s}.sync_ring", at(24.99, 221.2), s, "Well of the sync key", z_base=H, inside=f"{s}.sync")
    P.put(
        "key_sync",
        f"{s}.sync",
        at(24.99, 221.2),
        s,
        "Sync; with shift: sync off",
        cap_text="SYNC",
        sublabel="SYNC OFF",
        light="#ff2410",
        **ref("deck", 23),
    )
    P.put("key_play_ring", f"{s}.cue_ring", at(24.99, 255.43), s, "Well of the cue key", z_base=H, inside=f"{s}.cue")
    P.put(
        "key_play",
        f"{s}.cue",
        at(24.99, 255.43),
        s,
        "Cue; with shift: to the start of the track",
        cap_text="CUE",
        light="#e8c51e",
        **ref("deck", 22),
    )
    P.put("key_play_ring", f"{s}.play_ring", at(24.99, 295.72), s, "Well of the play key", z_base=H, inside=f"{s}.play")
    P.put(
        "key_play",
        f"{s}.play",
        at(24.99, 295.72),
        s,
        "Play / pause; with shift: stutter",
        label="PLAY/PAUSE",
        sublabel="STUTTER",
        cap_icon="play_pause",
        light="#b9e61e",
        **ref("deck", 21),
    )
    P.put("key_reset_ring", f"{s}.reset_ring", at(169.5, 219.5), s, "Well of the reset key", z_base=H, inside=f"{s}.reset")
    P.put("key_reset", f"{s}.reset", at(169.5, 219.5), s, "Key reset", label="RESET", **ref("deck", 9))
    P.put("key_keysync", f"{s}.key_sync", at(193.5, 198.5), s, "Key sync", cap_text="KEY SYNC", light="#08a3ff", **ref("deck", 7))
    for i, (n, x, t) in enumerate((("down", 186.35, "◄"), ("up", 200.65, "►"))):
        P.put(
            "key_pitch",
            f"{s}.key_shift_{n}",
            at(x, 219.54),
            s,
            f"Key shift {n}",
            cap_text=t,
            group_label="KEY SHIFT",
            light="#08a3ff",
            **ref("deck", 8),
        )
    for (i, a, b, q), x, c in zip(
        MODES, (64.49, 94.61, 124.56, 154.63), (("white", "cyan", "red", "purple"), ("blue", "orange", "aqua", "violet"))[int(k)]
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            at(x, 240.01),
            s,
            f"{a.title()} mode; with shift: {b.lower()}",
            cap_text=a,
            sublabel=b,
            light=LITE[c],
            **ref("deck", q),
        )
    P.put(
        "key_loop",
        f"{s}.auto_loop",
        at(193.49, 240.01),
        s,
        "Auto loop; with shift: loop active",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        group_label="LOOP",
        light=RED,
        **ref("deck", 10),
    )
    for y, L in (
        (
            260.62,
            (
                ("loop_half", "1/2X", "LOOP SHIFT", "Loop length halved", 12),
                ("loop_double", "2X", "LOOP SHIFT", "Loop length doubled", 11),
            ),
        ),
        (281.1, (("loop_in", "IN", "SLOT SELECT", "Loop in", 14), ("loop_out", "OUT", "RELOOP/ EXIT", "Loop out", 13))),
        (301.57, (("param_down", "◄", "PARAMETER2", "Parameter down", 15), ("param_up", "►", "PARAMETER2", "Parameter up", 15))),
    ):
        for (i, a, b, n, q), x in zip(L, (186.24, 200.73)):
            P.put(
                "key_small",
                f"{s}.{i}",
                at(x, y),
                s,
                n,
                cap_text=a,
                sublabel=b,
                group_label={260.62: "BEATS", 281.1: "4 BEAT", 301.57: "PARAMETER1"}[y],
                light=RED,
                **ref("deck", q),
            )
        P.put("key_bridge", f"{s}.bridge_{L[0][0]}", at(193.49, y), s, "Bridge between two small keys", z_base=H - 2.0)
    for r, y in enumerate((266.99, 297.06)):
        for c, x in enumerate((64.51, 94.51, 124.5, 154.5)):
            P.put(
                "pad",
                f"{s}.pad{4 * r + c + 1}",
                at(x, y),
                s,
                f"Pad {4 * r + c + 1}",
                light=PADS[4 * r + c],
                photo_color=PADS[4 * r + c],
                **ref("deck", 20),
            )
P.put(
    "key_panel",
    "left.panel",
    (top(24.62, "plan"), top(19.04, "plan")),
    "left",
    "Panel: shows the next panel of the software",
    label="PANEL",
    **ref("deck", 28),
)

mx = lambda x, y, how="plan": (mix(x, how), mix(y, how))
for c, x, y0 in ((1, 237.51, 0), (2, 315.51, 1)):
    P.put(
        "key_load",
        f"mixer.load_{c}",
        mx(x, 25.32),
        "browser",
        f'Load to deck {("1 or 3", "2 or 4")[c - 1]}; with shift: sort by {("BPM", "artist")[c - 1]}',
        cap_text="LOAD",
        sublabel=("BPM", "ARTIST")[c - 1],
        light=RED,
        **ref("browser", c + 1),
    )
    P.put(
        "switch_well",
        f"mixer.input_well_{c}",
        mx((237.53, 315.87)[c - 1], 43.84),
        "mixer",
        f"Recess of the input switch, channel {c}",
        z_base=H - 3.0,
        inside=f"mixer.input_{c}",
    )
    P.put(
        "input_switch",
        f"mixer.input_{c}",
        (flat((240.63, 318.96)[c - 1], "shown at the right end of its recess", 0.3), mix(43.84, "plan")),
        "mixer",
        f'Input select, channel {c}: deck {("1, deck 3", "2, deck 4")[c - 1]} or PHONO/LINE; shown at PHONO/LINE',
        **ref("mixer", 1),
    )
    P.put(
        "knob_trim",
        f"mixer.trim_{c}",
        mx(x, 66.8, "middle of the skirt circle"),
        "mixer",
        f"Trim, channel {c}",
        label="TRIM",
        scale=dict(dots=9, r_mm=8.4, end_deg=150, ends=["MIN", "MAX"]),
        **ref("mixer", 2),
    )
    for n, y in (("hi", 93.6), ("mid", 121.4), ("low", 149.2)):
        P.put(
            "knob",
            f"mixer.{n}_{c}",
            mx(x, y, "middle of the skirt circle"),
            "mixer",
            f"EQ {n}, channel {c}",
            label=n.upper(),
            group_label="EQ",
            scale=dict(dots=8, r_mm=9.48, end_deg=150, centre_mark=True, ends=["MIN", "MAX"]),
            **ref("mixer", 3),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{c}",
        mx((237.5, 315.48)[c - 1], 177.06, "middle of the spun top"),
        "mixer",
        f"Filter, channel {c}: low pass to the left, high pass to the right",
        label="FILTER",
        scale=dict(arc=True, arc_r_mm=9.8, color="#9a0000", ends=["LPF", "HPF"]),
        **ref("mixer", 4),
    )
    P.put(
        "key_cue_ch",
        f"mixer.cue_{c}",
        mx(x, 198.5),
        "mixer",
        f"Headphones cue, channel {c}; with shift: tap",
        cap_text="CUE",
        sublabel="TAP",
        light=RED,
        **ref("mixer", 5),
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (mix(x, "middle of the slot"), flat(244.01, "shown at line 5", 0.3)),
        "mixer",
        f"Channel fader {c}, shown at 5",
        label=str(c),
        sublabel="CH FADER START",
        slot=dict(x=mix((237.5, 315.5)[c - 1], "middle of the slot"), y0=218.4, y1=269.71, w=3.0),
        scale=dict(
            x0=(224.48, 302.42)[c - 1],
            x1=(250.53, 328.47)[c - 1],
            y0=222,
            y1=266,
            ticks=11,
            major_every=10,
            major_line_mm=1.0,
            line_mm=0.28,
        ),
        **ref("mixer", 6),
    )
P.put(
    "browse_ring",
    "mixer.browse_ring",
    (top(276.5, "plan"), top(35.3, "plan")),
    "browser",
    "Well of the browse knob",
    z_base=H,
    inside="mixer.browse",
)
P.put(
    "browse_knob",
    "mixer.browse",
    (top(276.5, "plan"), top(35.3, "plan")),
    "browser",
    "Browse, press for enter",
    **ref("browser", 1),
)
P.put(
    "key_back",
    "mixer.back",
    (top(269.23, "plan"), top(62.11, "plan")),
    "browser",
    "Back; with shift: view",
    label="BACK",
    sublabel="VIEW",
    **ref("browser", 4),
)
P.put(
    "key_back",
    "mixer.load_prepare",
    (top(283.72, "plan"), top(62.11, "plan")),
    "browser",
    "Load prepare; with shift: area",
    label="LOAD PREPARE",
    sublabel="AREA",
    **ref("browser", 5),
)
for i, y, n, t, q in (
    ("master_level", 93.6, "Master level", "MASTER LEVEL", 8),
    ("booth_level", 121.4, "Booth monitor level", "BOOTH MONITOR", 9),
    ("phones_mixing", 149.2, "Headphones mixing: cue to master", "HEADPHONES MIXING", 10),
    ("sampler_volume", 177, "Sampler volume", "SAMPLER VOLUME", 11),
):
    P.put(
        "knob_level",
        f"mixer.{i}",
        mx(276.5, y, "middle of the skirt circle"),
        "mixer",
        n,
        label=t,
        scale=dict(dots=9, r_mm=9.48, end_deg=150),
        **ref("mixer", q),
    )
P.put(
    "dvs_label",
    "mixer.dvs_label",
    (flat(276.6, "middle of the whole label", 0.4), flat(198.18, "middle of the round field", 0.4)),
    "mixer",
    "DVS label",
    z_base=H,
)
P.put(
    "meter_lens",
    "mixer.level_meter",
    X["F1014"],
    "mixer",
    "Level display",
    label="LEVEL",
    z_base=H - 0.9,
    leds=dict(
        count=24,
        columns=[265.36, 287.85],
        w=1.3,
        d=1.3,
        y0=221.51,
        step_in_group=1.618,
        groups=6,
        group_step=8.031,
        colors=[LR, LO, LO, LG, LG, LG],
        shape="rect",
        master=dict(count=12, columns=[274.64, 278.36], w=1.3, d=2.9, y0=222.31, step_in_group=3.296, groups=6, group_step=8.031),
        note="the lights themselves are pieces of their own: leds_channel and leds_master; colors = one for each group, from the rear",
    ),
    **ref("mixer", 12),
)
for i, x, p, n in (
    ("leds_ch1", 265.36, "leds_channel", "Level lights, channel 1"),
    ("leds_master_l", 274.64, "leds_master", "Level lights, master left"),
    ("leds_master_r", 278.36, "leds_master", "Level lights, master right"),
    ("leds_ch2", 287.85, "leds_channel", "Level lights, channel 2"),
):
    P.put(
        p,
        f"mixer.{i}",
        (flat(x, "middle of the column"), flat(244.01, "middle of the column", 0.3)),
        "mixer",
        n,
        z_base=H - 1.1,
        inside="mixer.level_meter",
        **ref("mixer", 12 if "ch" in i else 13),
    )
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (mix(276.5, "middle line of the scale"), mix(300.67, "middle of the slot")),
    "mixer",
    "Crossfader, shown in the middle",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=X["F6583"].h,
        d=X["F6583"].w,
        h=rear(16.19, "top above the top face"),
        color="#262627",
        finish="satin",
        line=True,
        line_color="#f2f2f2",
    ),
    slot=dict(y=photo(301.2, "PTOP", "middle of the black slot, 299.70 to 302.65", 0.2), x0=252.2, x1=301.1, w=2.95),
    scale=dict(y0=288.11, y1=313.91, x0=256.5, x1=296.5, ticks=9, major_every=4, major_line_mm=1.0, line_mm=0.5),
    **ref("mixer", 7),
)
for i, (x, y) in enumerate(((196.5, 57.01), (196.5 + float(DX), 57.01), (237.5, 244.01), (315.5, 244.01))):
    P.place("tempo_plate" if i < 2 else "fader_plate", f"packing_{i + 1}", x, y, H - 3.8, parent="body")
P.place("fader_plate", "packing_5", 276.65, 301.2, H - 3.8, rot=90, parent="body")

# rear wall: x as on the top, z above the desk; the pieces stand on the smooth field
FB, FA = S0, float(D) - S0
rr_ = lambda x, z, how="rear view": (rear(x, how), rear(z, how))


def back(part, id, x, z, name, y=FB, **kw):
    P.put(part, id, rr_(x, z), "rear", name, face="rear", face_y=y, **kw)


P.put(
    "power_switch",
    "rear.power",
    (rp(43.85, "middle of the key"), rp(17.49, "middle of the key")),
    "rear",
    "Standby / on",
    face="rear",
    face_y=FB,
    sublabel="STANDBY ON",
    **ref("rear", 12),
)
for n, x in (("left", 53.03), ("right", 34.70)):
    P.place(
        "switch_guard",
        f"rear.power_guard_{n}",
        rp(x, "middle of the rib"),
        FB,
        rp(17.45, "middle of the rib"),
        face="rear",
        parent="body",
    )
P.put(
    "cord_hook",
    "rear.cord_hook",
    (rp(71.40, "middle of the hook"), rp(27.44, "chosen point")),
    "rear",
    "Hook for the cable of the power supply",
    face="rear",
    face_y=FB,
    **ref("rear", 11),
)
P.place(
    "screw_hook",
    "rear.hook_screw",
    rp(71.47, "middle of the head"),
    FB - 1.8,
    rp(20.0, "middle of the head"),
    face="rear",
    parent="rear.cord_hook",
)
back("dc_jack", "rear.dc_in", 109.52, 18.6, "DC IN 12 V", label="DC IN", sublabel="12 V", **ref("rear", 10))
P.place(
    "usb_plate",
    "rear.usb_plate",
    rear(139.52, "middle of the plate"),
    FB,
    rear(17.64, "middle of the plate"),
    face="rear",
    parent="body",
)
back("usb_b", "rear.usb", 139.52, 17.65, "USB", y=FB - 0.8, label="USB", **ref("rear", 9))
P.place(
    "screw_usb",
    "rear.usb_screw",
    rear(139.52, "middle of the head"),
    FB - 0.8,
    rear(25.79, "middle of the head"),
    face="rear",
    parent="rear.usb_plate",
)
back("jack_635", "rear.mic", 174, 18.59, "Microphone in", label="MIC", sublabel="UNBALANCED", **ref("rear", 8))
for i, (n, xs, t, q) in enumerate(
    (
        ("ch1", (237.51, 251.51), "CH 1 in", 5),
        ("ch2", (301.5, 315.51), "CH 2 in", 5),
        ("master2", (406.5, 420.49), "Master 2 out", 3),
    )
):
    m = (xs[0] + xs[1]) / 2
    back("rca_white", f"rear.{n}_l", xs[0], 18.6, f"{t}, left", label="L", **ref("rear", q))
    back("rca_red", f"rear.{n}_r", xs[1], 18.6, f"{t}, right", label="R", **ref("rear", q))
    P.place(
        "rca_plate",
        f"rear.{n}_plate",
        rear(m, "middle between the sockets"),
        FB + 0.8,
        rear(18.6, "sockets"),
        face="rear",
        parent="body",
    )
    P.place(
        "screw_socket",
        f"rear.{n}_screw",
        rear(m, "middle between the sockets"),
        FB + 0.2,
        rear(25.57, "middle of the head"),
        face="rear",
        parent=f"rear.{n}_plate",
    )
back("earth_terminal", "rear.signal_gnd", 276.51, 29.7, "Signal earth", y=FB + 1.0, label="SIGNAL GND", **ref("rear", 7))
for c, x in ((1, 267.55), (2, 285.45)):
    back(
        "phono_switch",
        f"rear.phono_{c}",
        x,
        17.09,
        f"Channel {c}: line or phono; shown at PHONO",
        label=f"CH {c}",
        sublabel="LINE PHONO",
        **ref("rear", 6),
    )
P.place(
    "xlr_plate", "rear.xlr_plate", rear(358, "middle between the sockets"), FB, rear(24.59, "sockets"), face="rear", parent="body"
)
for n, x in (("l", 345.01), ("r", 371)):
    back(
        "xlr_out",
        f"rear.master1_{n}",
        x,
        24.59,
        f'Master 1 out, {dict(l="left", r="right")[n]}',
        label=n.upper(),
        **ref("rear", 4),
    )
    for m, a in (("up", 1), ("down", -1)):
        P.place(
            "screw_socket",
            f"rear.xlr_{n}_{m}",
            rear(x + a * 9.899, "middle of the head"),
            FB - 0.8,
            rear(24.59 + a * 9.899, "middle of the head"),
            face="rear",
            parent="rear.xlr_plate",
        )
for n, x in (("l", 443.58), ("r", 473.44)):
    back("jack_635", f"rear.booth_{n}", x, 18.58, f'Booth out, {dict(l="left", r="right")[n]}', label=n.upper(), **ref("rear", 2))
back("kensington_slot", "rear.lock", 497.49, 18.1, "Kensington lock slot", **ref("rear", 1))
# front wall
ff_ = lambda x, z=18.6: (fro(x, "front view"), fro(z, "front view"))
P.put(
    "jack_635_front",
    "front.phones",
    ff_(124.48),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    face_y=FA,
    label="PHONES",
    **ref("front", 1),
)
P.put("jack_35", "front.phones_mini", ff_(154.49), "front", "Headphones, 3.5 mm", face="front", face_y=FA, **ref("front", 1))
KN = float(D) - 9.2
P.put(
    "knob_level",
    "front.phones_level",
    ff_(193.49),
    "front",
    "Headphones level, shown at the lower end",
    face="front",
    face_y=KN,
    rot_deg=-150,
    label="LEVEL",
    group_label="HEADPHONES",
    stands_out_mm=7.502,
    scale=dict(arc=True, from_deg=-150, to_deg=150),
    **ref("front", 2),
)
P.put(
    "knob_level",
    "front.mic_level",
    ff_(359.47),
    "front",
    "Microphone level, shown at the lower end",
    face="front",
    face_y=KN,
    rot_deg=-150,
    label="MIC LEVEL",
    stands_out_mm=7.502,
    scale=dict(arc=True, from_deg=-150, to_deg=150),
    **ref("front", 3),
)


# ---- the deck of the upper case under the plate: its openings follow from the places above -------------------------------------------------------
def deck():
    x0, y0, x1, y1 = float(RIM["x0"]), float(RIM["y0"]), float(W - RIM["x0"]), float(D - RIM["y0"])
    cx, cy = float(W) / 2, float(D) / 2
    holes = []
    for it in P.items:
        if it.get("face") != "top":
            continue
        q = P.parts[it["part"]]
        d = q["dims"]
        x, y = float(it["a"]) - cx, float(it["b"]) - cy
        if "deck_w" in d:
            holes.append(oblong(float(d["deck_w"]), float(d["deck_d"]), float(d.get("deck_corner_r") or 0.5), x, y))
        elif "opening_dia" in d and q["kind"] == "bezel":
            holes.append([[round(a + x, 3), round(b + y, 3)] for a, b in disc(float(d["opening_dia"]) / 2 - 0.01, 0, 10)])
        elif "opening_w" in d and it["part"] not in ("key_bridge", "assign_bridge"):
            holes.append(oblong(float(d["opening_w"]) - 0.04, float(d["opening_d"]) - 0.04, float(d["opening_corner_r"]), x, y))
        s = it["kw"].get("slot")
        if s and "y0" in s:
            holes.append(
                oblong(float(s["w"]) + 0.3, s["y1"] - s["y0"] + 0.3, 0.3, float(s["x"]) - cx, (s["y0"] + s["y1"]) / 2 - cy)
            )
        elif s:
            holes.append(
                oblong(s["x1"] - s["x0"] + 0.3, float(s["w"]) + 0.3, 0.3, (s["x0"] + s["x1"]) / 2 - cx, float(s["y"]) - cy)
            )
        if it["part"] in ("key_bridge", "assign_bridge"):
            holes.append(oblong(float(d["opening_w"]) - 1.0, float(d["opening_d"]) - 1.0, 0.5, x, y))
    return oblong(x1 - x0, y1 - y0, 1.0), holes


XY, HOLES = deck()
P.part(
    "case_deck",
    "Deck of the upper case, under the top plate",
    "panel",
    dict(w=W - RIM["x0"] * 2, d=D - RIM["y0"] * 2, h=DECK),
    dims=dict(depth_below_rim=PLT + 0.0, openings=est(len(HOLES), "counted from the list of openings", 0)),
    profile=solids(
        dict(xy=XY, holes=HOLES, h=float(DECK)),
        src="TOP+MIX",
        base="underside of the deck",
        what="outline and openings seen from above, from the middle of the case",
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#0e0e0f",
    finish="black, satin; seen only as a dark edge 0.3 to 0.6 mm wide inside each opening of the plate",
    maker_part="DNK6738",
    refs=[
        ("TOP", "inner lines round the keys"),
        ("MIX", "inner lines round the keys"),
        ("EXPL2", "upper case"),
        ("HERO", "black edges round the keys"),
    ],
    detail=[
        "One piece with the rim and the walls of the upper case (bottom_case); given apart because all its openings can then be cut at once.",
        "Each key has its own opening here, 0.4 to 0.6 mm smaller all round than the opening of the plate.",
        "The wells of the round keys, the frames of SHIFT and NEEDLE SEARCH and the recesses of the input switches are moulded on it.",
    ],
    build=["Plate with the outline and the listed openings.", "Join it to the inside of the rim, 1.0 mm under the top edge."],
    unknown=["thickness", "ribs and posts under it"],
)
P.place("case_deck", "deck", float(W) / 2, float(D) / 2, H - PLT - DECK, parent="body")

# ==== printing of the top ===========================================================================================================
# Every print is a filled shape of the maker's drawing; the boxes below are read from those shapes. The straight render was laid over it: the
# print agrees to 0.1 mm except where the source says TOPR (there the picture was followed).
WHITE, FIELD, INK, DRED, OFFL = "#d9d9d9", "#a0a0a0", "#101011", "#9a0000", "#b9bbb4"
LIT = "#ff1c20"
r2 = lambda v: round(float(v), 2)
both, left_, right_ = (0.0, float(DX)), (0.0,), (float(DX),)
HOLLOW = "the letters are left out of the light field: the dark plate shows through"


def glyphs(D_, b, m=0.2, wide=6.0, tall=4.6, white=False):
    return [
        f
        for f in D_.inside(b[0] - m, b[1] - m, b[2] + m, b[3] + m)
        if f.get("fill") and (f["fill"] == "#ffffff") == white and f["w"] < wide and f["h"] < tall and max(f["w"], f["h"]) > 0.2
    ]


def around(D_, b, m=0.2, off=0.35, white=False):
    """box round the letters of a word in the drawing; stops when they are not where they should be"""
    L = glyphs(D_, b, m, white=white)
    if not L:
        raise SystemExit(f"no letters in {b}")
    q = [min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L)]
    if max(abs(u - v) for u, v in zip(q, b)) > off:
        raise SystemExit(f"letters stand elsewhere: {b} -> {q}")
    return q


def say(t, b, src="TOP", dx=0.0, face="top", color=WHITE, **k):
    P.print(
        "printed_text",
        [r2(b[0] + dx), r2(b[1]), r2(b[2] + dx), r2(b[3])],
        src,
        face=face,
        text=t,
        size_mm=r2(b[3] - b[1]),
        text_size=r2((b[3] - b[1]) / 0.716),
        color=color,
        **k,
    )


def word(t, x0, y0, x1, y1, dxs=both, D_=None, src=None, white=False, **k):
    D_ = D_ or T
    b = around(D_, (x0, y0, x1, y1), white=white)
    for dx in dxs:
        say(t, b, src or D_.src, dx, **k)


def keyword(t, b, id, dxs=both, color=LIT, src="TOP", sides=("left", "right"), **k):
    """letters on the top of a key; color = lit, color_off = without light"""
    for s, dx in zip(sides, dxs):
        say(
            t,
            b,
            src,
            dx,
            on=id.format(s),
            color=color if isinstance(color, str) else color[s == "right"],
            color_off=k.get("color_off", OFFL),
            **{a: c for a, c in k.items() if a != "color_off"},
        )


def field(rect, words, dxs=both, D_=None, src=None, note="second use of the key above it, together with SHIFT", **k):
    """light field with dark letters. rect: id of a shape or [x0, y0, x1, y1]; words: [(text, x0, y0, x1, y1), ...]"""
    D_ = D_ or T
    r = [float(v) for v in D_[rect].rect] if isinstance(rect, str) else rect
    src = src or D_.src
    for dx in dxs:
        P.print(
            "printed_box",
            [r2(r[0] + dx), r2(r[1]), r2(r[2] + dx), r2(r[3])],
            src,
            color=FIELD,
            corner_r=0.15,
            note=f"{note}; {HOLLOW}" if words else note,
            **k,
        )
        for t, *b in words:
            say(t, around(D_, b), src, dx, color=INK)


def sign(ids, note, dxs=both, D_=None, src=None, color=WHITE, eps=0.02, move=(0.0, 0.0), **k):
    """the exact outline of a small sign or a frame, filled"""
    D_ = D_ or T
    S = [[[p[0] + move[0], p[1] + move[1]] for p in simplify([tuple(p) for p in D_[i].pts], eps)] for i in ids]
    for dx in dxs:
        O = [[[r2(x + dx), r2(y)] for x, y in s] for s in S]
        X_, Y_ = [p[0] for o in O for p in o], [p[1] for o in O for p in o]
        P.print("printed_icon", [min(X_), min(Y_), max(X_), max(Y_)], src or D_.src, outlines=O, color=color, note=note, **k)


def bars(rows, line, dxs=both, src="TOP", color=WHITE, **k):
    """straight strokes of one width: [x0, y0, x1, y1] along the middle of each"""
    for dx in dxs:
        L = [[r2(a + dx), r2(b), r2(c + dx), r2(d)] for a, b, c, d in rows]
        h = line / 2
        up = [abs(q[0] - q[2]) < 0.01 for q in L]
        rect = [
            r2(min(min(q[0], q[2]) - h * u for q, u in zip(L, up))),
            r2(min(min(q[1], q[3]) - h * (not u) for q, u in zip(L, up))),
            r2(max(max(q[0], q[2]) + h * u for q, u in zip(L, up))),
            r2(max(max(q[1], q[3]) + h * (not u) for q, u in zip(L, up))),
        ]
        P.print(
            "printed_lines" if len(L) > 1 else "printed_line",
            rect,
            src,
            points=L if len(L) > 1 else [L[0][:2], L[0][2:]],
            line_mm=line,
            color=color,
            **k,
        )


def path(pts, line, dxs=both, src="TOP", color=WHITE, **k):
    for dx in dxs:
        L = [[r2(a + dx), r2(b)] for a, b in pts]
        h = line / 2
        P.print(
            "printed_path",
            [
                r2(min(q[0] for q in L) - h),
                r2(min(q[1] for q in L) - h),
                r2(max(q[0] for q in L) + h),
                r2(max(q[1] for q in L) + h),
            ],
            src,
            points=L,
            line_mm=line,
            color=color,
            **k,
        )


def tri(x0, y0, x1, y1, way):
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    return {"<": [[x0, ym], [x1, y0], [x1, y1]], ">": [[x1, ym], [x0, y0], [x0, y1]], "^": [[xm, y0], [x1, y1], [x0, y1]]}[way]


def shape(outlines, note, dxs=both, src="TOPR", color=WHITE, **k):
    for dx in dxs:
        O = [[[r2(x + dx), r2(y)] for x, y in o] for o in outlines]
        X_, Y_ = [p[0] for o in O for p in o], [p[1] for o in O for p in o]
        P.print("printed_icon", [min(X_), min(Y_), max(X_), max(Y_)], src, outlines=O, color=color, note=note, **k)


def dots(cx, cy, angles, r, dash=(7.98, 10.5, 0.55), tick=None, dia=0.85, src="TOP", dxs=(0.0,), **k):
    """dots on a circle round a knob (0 = rear, clockwise), a dash at both ends of its way, a mark at the middle"""
    cx, cy = float(cx), float(cy)
    for dx in dxs:
        x = cx + dx
        P.print(
            "printed_dots",
            [
                r2(x - r - dia / 2),
                r2(cy - r - dia / 2),
                r2(x + r + dia / 2),
                r2(cy + r * (1 if 180 in angles or not dash else 0.9) + dia / 2),
            ],
            src,
            centre=[r2(x), r2(cy)],
            r_mm=r,
            dot_mm=dia,
            angles_deg=list(angles),
            color=WHITE,
            **(dict(end_dashes=dict(angles_deg=[-150, 150], r0=dash[0], r1=dash[1], w=dash[2])) if dash else {}),
            **k,
        )
        if tick:
            P.print(
                "printed_line",
                [r2(x - tick[2] / 2), r2(cy - tick[1]), r2(x + tick[2] / 2), r2(cy - tick[0])],
                src,
                points=[[r2(x), r2(cy - tick[1])], [r2(x), r2(cy - tick[0])]],
                line_mm=tick[2],
                color=WHITE,
                note="mark at the middle of the way",
            )


def lattice(x0, y0, nx, ny, sx, sy, dot, src, note, skip=lambda x, y: False, **k):
    """staggered field: even rows nx dots, odd rows nx - 1 dots half a step further right"""
    pts = [[r2(x0 + sx * i + (sx / 2 if j % 2 else 0)), r2(y0 + sy * j)] for j in range(ny) for i in range(nx - j % 2)]
    pts = [p for p in pts if not skip(*p)]
    P.print(
        "printed_dots",
        [
            r2(min(p[0] for p in pts) - dot / 2),
            r2(min(p[1] for p in pts) - dot / 2),
            r2(max(p[0] for p in pts) + dot / 2),
            r2(max(p[1] for p in pts) + dot / 2),
        ],
        src,
        points=pts,
        dot_mm=dot,
        color=WHITE,
        step_x_mm=sx,
        step_y_mm=sy,
        first=[r2(x0), r2(y0)],
        columns=nx,
        rows=ny,
        note=note,
        **k,
    )


A9, A8 = tuple(range(-120, 121, 30)), (-120, -90, -60, -30, 30, 60, 90, 120)

# ---- effect section
for i, (x, b) in enumerate(
    ((64.49, (63.60, 5.02, 64.66, 7.52)), (94.49, (93.68, 5.01, 95.37, 7.52)), (124.49, (123.58, 4.96, 125.32, 7.52)))
):
    word(str(i + 1), *b)
    dots(x, 19.0, A9, 9.54, dxs=both)
    f = ("F3850", "F3849", "F3848")[i]
    q = T[f]
    bars([[float(q.x), float(q.y0), float(q.x), float(q.y1)]], 0.51, note="line from the knob to its ON key")
    keyword(
        "ON",
        around(T, ((62.03, 38.66, 66.94, 41.36), (92.03, 38.66, 96.94, 41.36), (122.03, 38.49, 126.94, 41.19))[i]),
        f"{{}}.fx{i + 1}_on",
    )
word("BEATS", 149.16, 4.99, 160.03, 7.57)
dots(154.48, 19.0, tuple(range(0, 360, 30)), 9.54, dash=None, dxs=both)
for f, x in (("F3434", 57.07), ("F3443", 87.06), ("F3452", 117.07)):
    field(f, [("FX SELECT", x, 45.23, x + 14.84, 47.41)])
field(
    "F3528",
    [("TAP", 144.18, 28.65, 149.28, 30.69)],
    note="what a press of the BEATS knob does; the dot in the field = short press",
)
sign(["F3527"], "dot: short press", color=INK)
field(
    "F3521",
    [("AUTO", 161.11, 28.61, 166.83, 30.72)],
    note="what a press of the BEATS knob does; the dash in the field = long press",
)
sign(["F3520"], "dash: long press", color=INK)
word("FX1", 23.43, 38.29, 31.09, 41.76, left_)
word("FX1 ASSIGN", 145.52, 32.42, 163.48, 34.74, left_)
say("FX2", (357.17, 38.33, 365.63, 41.89), "TOPR")
say("FX2 ASSIGN", (479.70, 32.46, 497.49, 34.84), "TOPR")
O = [[r2(x), r2(y)] for x, y in simplify([tuple(p) for p in T["F3974"].pts], 0.03)]
for dx in both:
    path(
        [[x + dx, y] for x, y in O],
        0.47,
        (0.0,),
        "TOP+TOPR",
        DRED,
        note="frame that ends in an arrow head: the name of the effect unit and where it acts",
    )
keyword("1", around(T, (146.34, 38.87, 147.34, 41.16)), "{}.assign1")
keyword("2", around(T, (160.98, 38.71, 162.68, 41.19)), "{}.assign2")
field("F3533", [("3", 146.49, 45.26, 147.96, 47.38)], note="channel 3, together with SHIFT")
field("F3531", [("4", 160.99, 45.30, 162.46, 47.34)], note="channel 4, together with SHIFT")
sign(["F3790", "F3788", "F3789"], "power sign, only on the left deck", left_)

# ---- needle search
for s, dx in zip(("left", "right"), both):
    bars(
        [[62.59 + 3.914 * i, 55.15, 62.59 + 3.914 * i, 58.97] for i in range(25)],
        0.5,
        (dx,),
        "TOPR",
        "#e6e6e6",
        on=f"{s}.needle",
        note="25 lines on the touch strip, step 3.914",
    )
    shape(
        [tri(56.88, 54.75, 58.87, 59.59, "^"), tri(160.20, 54.75, 162.23, 59.59, "^")],
        "a slim triangle at both ends of the touch strip",
        (dx,),
        on=f"{s}.needle",
    )
word("NEEDLE SEARCH", 95.19, 66.14, 123.83, 68.78)
bars([[float(T["F3693"].x0), 67.4, float(T["F3693"].x1), 67.4], [float(T["F3694"].x0), 67.4, float(T["F3694"].x1), 67.4]], 0.5)

# ---- column at the outer edge
word("PANEL", 19.07, 11.21, 29.92, 13.71, left_)
lattice(
    14.71,
    7.89,
    15,
    27,
    1.4,
    0.7013,
    0.4,
    "TOPR",
    "field of fine dots behind PANEL, only on the left deck; the letters stand on it",
    skip=lambda x, y: abs(x - 24.62) < 7.7 and abs(y - 19.04) < 3.8,
)
word("CENSOR", 17.44, 49.18, 31.73, 51.76)
field("F3410", [("REVERSE", 18.18, 62.72, 30.80, 64.90)])
for s, dx in zip(("left", "right"), both):
    sign(
        ["F4084", "F4085", "F4086", "F4087", "F4088"],
        "arrow that turns back, its tail in dots",
        (dx,),
        color=LIT,
        color_off=OFFL,
        on=f"{s}.censor",
    )
word("WAKE UP", 18.16, 67.34, 30.82, 69.39, left_)
P.print(
    "printed_frame",
    [r2(T["F3471"].x0) + 0.17, r2(T["F3471"].y0) + 0.17, r2(T["F3471"].x1) - 0.17, r2(T["F3471"].y1) - 0.17],
    "TOP",
    line_mm=0.33,
    corner_r=0.3,
    color=WHITE,
    note="thin frame round WAKE UP, only on the left deck; rect = middle of the line",
)
word("GRID", 20.38, 75.16, 28.77, 77.79)
sign(["F3730"], "frame round the two GRID keys, open at its name", eps=0.03)
word("ADJUST", 17.71, 80.14, 31.38, 82.77)
word("SLIDE", 20.06, 101.33, 29.37, 103.83)
field("F3545", [("SET", 21.85, 93.73, 27.12, 95.89)])
field("F3539", [("CLEAR", 19.90, 114.73, 29.14, 116.89)])

# ---- tempo
word("TEMPO", 190.34, 17.72, 202.66, 20.35)
q = T["F3773"]
bars([[float(q.x0), float(q.y), float(q.x1), float(q.y)]], 0.5, note="minus, beside the rear end of the slider")
word("0", 183.10, 55.72, 184.80, 58.28)
sign(["F3772"], "plus, beside the front end of the slider")
word("SLIP", 160.81, 74.37, 168.18, 77.00)
field("F3503", [("VINYL", 169.64, 74.64, 177.71, 76.73)])
for s, dx in zip(("left", "right"), both):
    sign(["F4006"], "dot", (dx,), color=LIT, color_off=OFFL, on=f"{s}.slip")
    q = T["F4004"]
    bars(
        [[float(q.x0) + 0.5, float(q.y), float(q.x1) - 0.5, float(q.y)]],
        1.01,
        (dx,),
        color=LIT,
        color_off=OFFL,
        on=f"{s}.key_lock",
        note="dash with round ends, 5.0 long",
    )
word("KEY", 186.56, 98.76, 192.35, 100.86)
word("LOCK", 185.67, 101.65, 193.51, 103.85)
word("TEMPO", 197.82, 98.71, 208.05, 100.92)
word("RESET", 198.37, 101.65, 207.67, 103.85)
sign(["F3869"], "slash between the two names")
q = T["F3876"]
bars([[float(q.x0), float(q.y), float(q.x1), float(q.y)]], 0.59, note="dash: long press")
sign(["F3877"], "dot: short press")
field("F3425", [("TEMPO", 191.53, 114.78, 201.46, 116.96), ("RANGE", 191.70, 117.30, 201.29, 119.49)])

# ---- round the jog
for s, dx in zip(("left", "right"), both):
    sign(["F3553"], "light field that follows the jog, with a thin double arrow at its inner edge", (dx,), color=FIELD, eps=0.03)
    P.print(
        "printed_arc_text",
        [r2(53.20 + dx), 86.29, r2(59.09 + dx), 92.17],
        "TOP",
        centre=[r2(109.5 + dx), 152.01],
        r_mm=81.09,
        from_deg=-42.76,
        to_deg=-37.71,
        size_mm=2.35,
        text="SKIP",
        color=INK,
        note=HOLLOW,
    )
    sign(["F3547", "F3552"], "plus and minus in the SKIP field", (dx,), color=INK)
sign(["F3742"], "arrow that follows the jog, at REV")
sign(["F3741"], "arrow that follows the jog, at FWD")
word("REV", 64.56, 226.97, 71.26, 229.45)
q = T["F3735"]
bars([[float(q.x0), float(q.y), float(q.x1), float(q.y)]], 0.38, note="minus over REV")
word("FWD", 147.76, 227.08, 155.41, 229.56)
sign(["F3740"], "plus over FWD")

# ---- transport keys
keyword(
    "SHIFT",
    (20.20, 194.44, 28.84, 196.75),
    "{}.shift",
    color="#6b6b6b",
    color_off="#3a3a3a",
    src="TOPR",
    note="grey letters on the white window of the key",
)
keyword(
    "SYNC",
    (20.73, 219.98, 29.50, 222.45),
    "{}.sync",
    color="#160706",
    color_off="#160706",
    src="TOPR",
    note="dark letters on the lit window",
)
keyword(
    "CUE",
    (20.95, 254.04, 29.19, 257.16),
    "{}.cue",
    color="#d3b70c",
    src="TOPR",
    note="letters cut through the metal cap, lit from below",
)
for s, dx in zip(("left", "right"), both):
    P.print(
        "printed_box",
        [r2(21.9 + dx), 261.3, r2(28.0 + dx), 264.4],
        "TOPR",
        on=f"{s}.cue",
        color="#141414",
        corner_r=0.2,
        note="black printed field: with SHIFT back to the start of the track",
    )
    shape(
        [[[23.54, 261.84], [23.94, 261.84], [23.94, 263.74], [23.54, 263.74]], tri(24.0, 261.86, 26.44, 263.72, "<")],
        "back to the start",
        (dx,),
        color="#b4b4b4",
        on=f"{s}.cue",
    )
    shape(
        [
            tri(19.85, 294.06, 23.66, 297.05, ">"),
            [[24.32, 297.05], [24.78, 297.05], [26.07, 294.06], [25.62, 294.06]],
            [[27.06, 293.93], [28.34, 293.93], [28.34, 297.18], [27.06, 297.18]],
            [[28.97, 293.93], [30.25, 293.93], [30.25, 297.18], [28.97, 297.18]],
        ],
        "play / pause, cut through the metal cap, lit from below",
        (dx,),
        color="#f5ff00",
        color_off=OFFL,
        on=f"{s}.play",
    )
field("F3583", [("SYNC OFF", 18.13, 233.93, 31.85, 236.09)])
word("PLAY/PAUSE", 8.98, 275.14, 29.98, 277.75)
field("F3573", [("STUTTER", 31.92, 275.39, 41.60, 277.50)])

# ---- key section
JR = float(T["F780"].dia) / 2
for s, dx in zip(("left", "right"), both):
    lattice(
        160.56 + dx,
        186.50,
        45,
        79,
        1.1,
        0.55,
        0.3,
        "TOPR",
        "field of fine dots behind the key functions; the jog cuts its corner, the letters stand on it",
        skip=lambda x, y, c=dx: math.hypot(x - 109.5 - c, y - 152.01) < 77.5
        or (abs(x - 193.5 - c) < 13 and abs(y - 198.5) < 3.9)
        or math.hypot(x - 169.5 - c, y - 219.5) < 6.8
        or any(abs(x - q - c) < 5.8 and abs(y - 219.54) < 5 for q in (186.35, 200.65))
        or (181.2 < x - c < 206.3 and 188.6 < y < 193.2),
    )
keyword(
    "KEY SYNC",
    around(T, (185.05, 197.21, 201.94, 199.79)),
    "{}.key_sync",
    color="#0a0a0b",
    color_off="#0a0a0b",
    note="black letters printed on the lit key",
)
word("RESET", 165.42, 209.38, 174.17, 211.44)
word("KEY SHIFT", 184.78, 209.11, 202.21, 211.70)
for s, dx in zip(("left", "right"), both):
    sign(["F4510"], "black arrow", (dx,), color="#0a0a0b", on=f"{s}.key_shift_down")
    sign(["F4514"], "black arrow", (dx,), color="#0a0a0b", on=f"{s}.key_shift_up")
for dx in both:
    P.brand([r2(181.5 + dx), 188.9, r2(206.0 + dx), 192.9], "TOPR", "marks of the software partner over KEY SYNC")

# ---- pad modes, loop section
for (i, t, u, q), b, c, f, n in zip(
    MODES,
    (
        (56.83, 238.65, 72.15, 241.36),
        (90.22, 238.70, 99.09, 241.39),
        (118.28, 238.65, 130.74, 241.36),
        (146.13, 238.65, 162.90, 241.36),
    ),
    (("#e2e2e2", "#10d5ff"), ("#2bf6f8", "#ffc86b"), ("#f31c14", "#60d6ff"), ("#cc81ff", "#ef94ff")),
    ("F3635", "F3626", "F3608", "F3593"),
    (
        (57.45, 245.74, 71.53, 247.91),
        (86.12, 245.74, 103.46, 247.91),
        (115.56, 245.74, 133.80, 247.91),
        (146.56, 245.74, 162.66, 247.91),
    ),
):
    keyword(t, around(T, b), f"{{}}.mode_{i}", color=c)
    field(f, [(u, *n)])
word("TRANS", 91.03, 249.78, 100.28, 251.85)
sign(["F3668"], "dash: long press")
word("LOOP", 188.74, 232.56, 198.05, 235.19)
sign(["F3975"], "red frame round the loop keys, open at its name and at the dash of 4 BEAT", src="TOP+TOPR", color=DRED, eps=0.03)
keyword("AUTO LOOP", around(T, (183.42, 238.67, 203.52, 241.35)), "{}.auto_loop")
field("F3652", [("LOOP ACTIVE", 184.51, 245.74, 202.47, 247.91)])
word("BEATS", 188.06, 252.72, 198.93, 255.30)
sign(["F3908", "F3907"], "arrows beside BEATS")
keyword("1/2X", around(T, (182.78, 259.24, 189.79, 261.81)), "{}.loop_half")
keyword("2X", around(T, (198.72, 259.23, 202.94, 261.82)), "{}.loop_double")
field("F3667", [("LOOP SHIFT", 185.50, 266.25, 201.78, 268.42)])
sign(["F3666", "F3656"], "arrows in the LOOP SHIFT field", color=INK)
word("4 BEAT", 182.31, 273.21, 193.33, 275.70)
q = T["F3513"]
bars([[float(q.x0), float(q.y), float(q.x1), float(q.y)]], 0.54, note="dash: long press")
keyword("IN", around(T, (184.70, 279.82, 187.78, 282.41)), "{}.loop_in")
keyword("OUT", around(T, (197.28, 279.83, 204.15, 282.40)), "{}.loop_out")
field("F3565", [("SLOT", 182.76, 286.31, 189.88, 288.47), ("SELECT", 181.07, 288.84, 191.58, 291.00)])
field("F3496", [("RELOOP/", 194.53, 286.31, 206.98, 288.47), ("EXIT", 197.75, 288.88, 203.73, 290.95)])
word("PARAMETER1", 182.72, 294.20, 204.97, 296.70)
field("F3467", [("PARAMETER2", 184.26, 307.29, 202.72, 309.38)])
sign(["F3466", "F3456"], "arrows in the PARAMETER2 field", color=INK)
sign(["F3497"], "line from the pads to PARAMETER")
for s, dx in zip(("left", "right"), both):
    sign(["F4024"], "arrow", (dx,), color=LIT, color_off=OFFL, on=f"{s}.param_down")
    sign(["F4026"], "arrow", (dx,), color=LIT, color_off=OFFL, on=f"{s}.param_up")

# ---- browser, on the middle strip
C1, C2 = 237.51, 315.51
for i, (x0, dts) in enumerate(((229.13, ("F353", "F354")), (307.14, ("F371", "F372")))):
    word("INST. DOUBLES", x0, 17.94, x0 + 20.68, 20.06, (0.0,), B)
    sign(dts, "two dots: press twice", (0.0,), B)
for c, b in ((1, (232.94, 23.99, 242.05, 26.65)), (2, (311.28, 23.99, 320.39, 26.65))):
    say("LOAD", around(B, b), "TOP", on=f"mixer.load_{c}", color=LIT, color_off=OFFL)
field("F332", [("BPM", 234.49, 30.59, 240.52, 32.68)], (0.0,), B)
field("F344", [("ARTIST", 310.57, 30.55, 320.40, 32.71)], (0.0,), B)
for t, *b in (
    ("DECK1", 221.37, 35.07, 230.18, 37.24),
    ("DECK3", 232.66, 35.09, 241.99, 37.26),
    ("PHONO/", 244.82, 35.09, 254.55, 37.26),
    ("LINE", 247.10, 37.92, 252.28, 40.00),
    ("DECK2", 299.27, 35.07, 308.73, 37.24),
    ("DECK4", 310.67, 35.09, 320.01, 37.26),
    ("PHONO/", 322.83, 35.09, 332.56, 37.26),
    ("LINE", 325.11, 37.92, 330.28, 40.00),
):
    word(t, *b, (0.0,), B)
sign(
    ["F420", "F423", "F421", "F422", "F419"],
    "three dots = places of the input switch, with a line from the outer names to their dots",
    (0.0,),
    B,
)
sign(
    ["F451", "F454", "F452", "F453", "F450"],
    "three dots = places of the input switch, with a line from the outer names to their dots",
    (0.0,),
    B,
)
word("BACK", 265.28, 54.62, 273.06, 56.79, (0.0,), B)
word("LOAD PREPARE", 275.61, 54.72, 291.72, 56.78, (0.0,), B)
field("F385", [("VIEW", 265.77, 67.76, 272.74, 69.85)], (0.0,), B)
field("F393", [("AREA", 279.91, 67.76, 287.60, 69.85)], (0.0,), B)
P.brand([245.7, 5.8, 307.7, 14.8], "TOP", "maker logo at the rear edge of the middle strip")
P.brand([347.9, 14.9, 378.2, 22.4], "TOPR", "mark of the software partner, only on the right deck where the left deck has PANEL")

# ---- mixer: both channel strips
for c, dx, a in ((1, 0.0, 0.02), (2, 78.0, 0.0)):
    o = (dx,)
    w1 = lambda t, x0, y0, x1, y1, D_=X, d=dx: word(t, x0 + d, y0, x1 + d, y1, (0.0,), D_)
    w1("TRIM", 233.33, 54.30, 241.68, 56.81, B)
    w1("MIN", 227.69, 75.50, 232.33, 77.39, B)
    w1("MAX", 242.62, 75.47, 248.44, 77.37, B)
    dots(C1 + dx, 66.81, A9, 8.40, dash=(6.98, 9.02, 0.5), src="MIX")
    for t, b, y in (
        ("HI", (236.02, 79.63, 238.99, 82.13), 93.60),
        ("MID", (234.44, 107.42, 240.59, 109.93), 121.40),
        ("LOW", (233.71, 135.16, 241.31, 137.80), 149.20),
    ):
        w1(t, *b)
        dots(C1 + dx, y, A8, 9.48, dash=(8.0, 10.41, 0.55), tick=(7.99, 10.47, 0.56), src="MIX")
    for y in (103.44, 131.24, 159.04):
        w1("MIN", 227.09, y, 231.73, y + 1.9)
        w1("MAX", 243.22, y, 249.04, y + 1.9)
    w1("FILTER", 231.90, 163.67, 243.12, 166.19)
    w1("LPF", 226.57, 186.35, 231.18, 188.25)
    w1("HPF", 243.88, 186.40, 248.89, 188.30)
    sign(
        ("F6310", "F6309") if c == 1 else ("F6312", "F6311"),
        "two red arcs that grow wider from the top to both ends",
        (0.0,),
        X,
        "MIX+TOPR",
        DRED,
        0.03,
    )
    say(
        "CUE",
        around(X, (233.94 + dx - (c == 2) * 0.18, 197.16, 241.07 + dx - (c == 2) * 0.18, 199.87)),
        "MIX",
        on=f"mixer.cue_{c}",
        color=LIT,
        color_off=OFFL,
    )
    field(
        ("F5635", "F5659")[c - 1],
        [("TAP", *around(X, ((234.9, 203.7, 240.1, 205.9), (312.9, 203.7, 318.1, 205.9))[c - 1], m=0.4, off=0.6))],
        (0.0,),
        X,
    )
    field(
        ("F5651", "F5675")[c - 1],
        [("CH FADER START", 225.74 + dx, 274.99, 249.27 + dx, 277.17)],
        (0.0,),
        X,
        note="what the fader does together with SHIFT",
    )
word("EQ", 220.75, 120.17, 225.31, 123.00, (0.0,), X)
word("EQ", 327.99, 120.17, 332.55, 123.00, (0.0,), X)
sign(["F6025", "F6026"], "thin bracket: the three knobs of the equaliser", (0.0,), X)
sign(["F6030", "F6031"], "thin bracket: the three knobs of the equaliser", (0.0,), X)
word("1", 236.34, 210.38, 237.98, 214.28, (0.0,), X)
sign(["F5751", "F5750"], "thick bars beside the channel number", (0.0,), X)
word("2", 314.15, 210.39, 316.82, 214.36, (0.0,), X)
sign(["F5753", "F5754"], "thick bars beside the channel number", (0.0,), X)
for x0, x1 in ((220.15, 222.98), (329.54, 332.37)):
    for i in range(11):
        L = [
            f for f in X.inside(x0 - 0.3, 220.5 + 4.4 * i, x1 + 0.3, 223.5 + 4.4 * i) if f.get("fill") and f["fill"] != "#ffffff"
        ]
        say(
            str(10 - i),
            (min(f["x0"] for f in L), min(f["y0"] for f in L), max(f["x1"] for f in L), max(f["y1"] for f in L)),
            "MIX",
        )
sign(["F5749"], "chevron at the left end of the crossfader", (0.0,), X)
sign(["F5748"], "chevron at the right end of the crossfader", (0.0,), X)
sign(["F5713", "F5714"], "long lines on both sides of the middle strip", (0.0,), X)
sign(["F5678", "F5679"], "lines on both sides of the middle knobs", (0.0,), X, color=FIELD)

# ---- mixer: middle strip
lattice(
    258.98,
    76.58,
    33,
    157,
    1.1,
    0.55,
    0.3,
    "TOPR",
    "field of fine dots behind the middle knobs; the letters stand on it",
    skip=lambda x, y: any(math.hypot(x - 276.5, y - q) < 7.6 for q in (93.6, 121.4, 149.2)),
)
for t, *b in (
    ("MASTER LEVEL", 263.45, 79.90, 289.54, 82.54),
    ("BOOTH MONITOR", 261.81, 107.71, 291.19, 110.34),
    ("HEADPHONES MIXING", 258.89, 135.16, 294.14, 137.80),
    ("CUE", 266.07, 158.91, 271.39, 160.90),
    ("MASTER", 281.65, 158.91, 292.37, 160.90),
    ("SAMPLER VOLUME", 260.43, 163.30, 292.58, 165.94),
):
    word(t, *b, (0.0,), X)
for y in (103.36, 131.16, 186.81):
    word("∞", 267.91, y, 271.30, y + 2.0, (0.0,), X)
    word("0", 282.09, y, 283.45, y + 2.04, (0.0,), X)
    L = [f for f in X.inside(264.0, y, 267.9, y + 2) if f.get("fill") == "#424143" and f["h"] < 0.6 and f["w"] > 0.8]
    q = L[0]
    bars(
        [[q["x0"], (q["y0"] + q["y1"]) / 2, q["x1"], (q["y0"] + q["y1"]) / 2]],
        round(q["h"], 2),
        (0.0,),
        "MIX",
        note="minus before the sign for endless",
    )
dots(276.5, 93.6, (-120, -90, -60, -30, 0, 30), 9.48, dash=(8.0, 10.41, 0.55), src="MIX")
sign(["F5930"], "bracket in place of the last dots: loud", (0.0,), X)
for y in (121.4, 177.0):
    dots(276.5, y, A9, 9.48, dash=(8.0, 10.41, 0.55), src="MIX")
dots(276.5, 149.2, A8, 9.48, dash=(8.0, 10.41, 0.55), tick=(7.99, 10.47, 0.56), src="MIX")
for t, *b in (
    ("LEVEL", 270.30, 210.81, 282.71, 213.83),
    ("CH 1", 262.27, 216.05, 268.01, 218.16),
    ("MASTER", 270.81, 216.05, 282.19, 218.16),
    ("CH 2", 284.75, 216.05, 290.97, 218.16),
):
    word(
        t,
        *b,
        (0.0,),
        X,
        white=True,
        on="mixer.level_meter",
        note="printed on the underside of the dark window, 0.9 mm under the top face",
    )
word("PERFORMANCE", 215.29, 308.80, 237.75, 311.00, (0.0,), X)
word("DJ CONTROLLER", 215.29, 311.78, 239.53, 313.97, (0.0,), X)
P.brand([314.0, 309.9, 337.8, 314.0], "MIX", "model name")

# ==== printing of the rear wall (x as on the top, z above the desk; from behind it reads the right way round) =====================================
RW, WALL = "#dcdcdc", "#141415"


def rword(t, *b, **k):
    q = around(R, b)
    P.print(
        "printed_text",
        [r2(v) for v in q],
        "REAR",
        face="rear",
        text=t,
        size_mm=r2(q[3] - q[1]),
        text_size=r2((q[3] - q[1]) / 0.716),
        color=k.pop("color", RW),
        **k,
    )


def rsign(ids, note, color=RW, eps=0.02, **k):
    sign(ids, note, (0.0,), R, "REAR", color, eps, face="rear", **k)


def rframe(f, name, *b):
    """title bar with two round upper corners, below it a frame 0.5 wide; open towards the sockets"""
    q = T_ = R[f]
    x0, x1, z0, z1, zb = float(q.x0), float(q.x1), float(q.y0), float(q.y1), 31.87
    bar = [[p[0], max(p[1], zb)] for p in simplify([tuple(p) for p in q.pts], 0.02)]
    shape(
        [bar], f"title bar of {name}: upper corners r 2.0; the letters are left out of it", (0.0,), "REAR", "#cccccc", face="rear"
    )
    shape(
        [[[x0, zb], [x0, z0], [x1, z0], [x1, zb], [x1 - 0.5, zb], [x1 - 0.5, z0 + 0.5], [x0 + 0.5, z0 + 0.5], [x0 + 0.5, zb]]],
        f"frame of {name}, 0.5 wide",
        (0.0,),
        "REAR",
        "#cccccc",
        face="rear",
    )
    rword(name, *b, color=INK)


rframe("F3533", "MIC", 170.84, 33.04, 177.16, 35.73)
rframe("F3648", "CH 1", 241.12, 33.04, 247.88, 35.72)
rframe("F3641", "CH 2", 304.86, 33.04, 312.15, 35.72)
rsign(["F3624"], "title bar and frame of MASTER as one shape; the bar ends at the round openings of the XLR sockets", "#cccccc")
rword("MASTER", 401.36, 33.04, 415.63, 35.72, color=INK)
rframe("F3522", "BOOTH", 452.45, 33.04, 464.42, 35.72)
rword("UNBALANCED", 164.30, 27.92, 183.73, 30.05)
rword("BALANCED", 450.87, 27.60, 466.23, 29.74)
for t, x0, x1, z in (
    ("L", 236.76, 238.11, 27.21),
    ("R", 250.60, 252.27, 27.21),
    ("L", 300.83, 302.18, 27.21),
    ("R", 314.67, 316.34, 27.21),
    ("L", 329.82, 331.17, 27.21),
    ("R", 384.75, 386.43, 27.21),
    ("L", 405.74, 407.09, 27.21),
    ("R", 419.58, 421.26, 27.21),
    ("L", 442.82, 444.17, 27.61),
    ("R", 472.66, 474.33, 27.61),
):
    rword(t, x0, z, x1, z + 1.98)
for f, g, t in (("F3626", "F3625", "1"), ("F3628", "F3627", "2")):
    rsign([f], f"light square: MASTER {t}", "#cccccc")
    q = R[g]
    P.print(
        "printed_text",
        [r2(v) for v in q.rect],
        "REAR",
        face="rear",
        text=t,
        size_mm=r2(q.h),
        text_size=r2(float(q.h) / 0.716),
        color=INK,
    )
rword("SIGNAL", 261.08, 34.77, 269.73, 36.88)
rword("GND", 262.94, 31.78, 268.04, 33.89)
rsign(["F3692"], "earth sign")
rword("CH 1", 264.99, 20.34, 270.22, 22.40)
rword("CH 2", 282.56, 20.34, 288.46, 22.40)
rword("PHONO", 260.61, 10.30, 267.95, 12.36)
rword("LINE", 269.31, 10.34, 274.63, 12.35)
rword("PHONO", 277.42, 10.30, 284.76, 12.36)
rword("LINE", 286.31, 10.34, 291.63, 12.35)
P.print(
    "printed_dots",
    [266.0, 12.85, 287.02, 13.85],
    "REAR",
    face="rear",
    points=[[266.51, 13.35], [268.52, 13.35], [284.51, 13.35], [286.52, 13.35]],
    dot_mm=1.0,
    color=RW,
    note="places of the two slide switches",
)
rword("DC IN", 105.06, 33.08, 113.99, 35.69)
rword("12 V", 100.63, 29.07, 106.01, 31.55)
rsign(["F3545", "F3547"], "polarity: plus in the middle")
rsign(["F3544", "F3546"], "inside of the two diamonds", WALL)
rsign(["F3542", "F3543"], "minus and plus in the diamonds")
rword("USB", 133.99, 31.23, 140.81, 33.84)
rsign(["F3636", "F3634"], "small computer")
rsign(["F3635"], "its screen", WALL)
rword("STANDBY", 14.14, 18.51, 27.17, 20.60)
rword("ON", 23.40, 14.90, 27.22, 16.99)
rsign(["F3559"], "key stands out: standby")
rsign(["F3562"], "key is pressed in: on")
rsign(["F3611"], "plan of the XLR pins: ring 6.2")
rsign(["F3610"], "inside of the ring", WALL)
rsign(["F3613", "F3615", "F3617"], "the three pins")
rsign(["F3612", "F3614", "F3616"], "inside of the three pins", WALL)
rsign(["F3607", "F3608", "F3609"], "lines from the pins to their names")
rword("1 GND", 392.75, 14.45, 398.42, 16.32)
rword("2 HOT", 377.04, 10.97, 382.96, 12.85)
rword("3 COLD", 391.14, 10.97, 398.42, 12.85)
rsign(["F3567"], "padlock")
rsign(["F3566", "F3564", "F3565"], "opening of the shackle and the letter K", WALL)
P.brand([491.2, 26.3, 535.2, 32.7], "REAR", "maker logo", face="rear")


# ==== printing of the front wall ====================================================================================================
def fword(t, *b, **k):
    q = around(F, b)
    P.print(
        "printed_text",
        [r2(v) for v in q],
        "FRONT",
        face="front",
        text=t,
        size_mm=r2(q[3] - q[1]),
        text_size=r2((q[3] - q[1]) / 0.716),
        color=RW,
        **k,
    )


fsign = lambda ids, note, color=RW, eps=0.02: sign(ids, note, (0.0,), F, "FRONT", color, eps, face="front")
fword("HEADPHONES", 149.62, 33.54, 173.54, 36.17)
fsign(["F2282", "F2281"], "lines beside HEADPHONES")
fword("PHONES", 133.26, 17.25, 147.51, 19.88)
fword("LEVEL", 188.32, 29.85, 198.66, 32.36)
fword("MIC LEVEL", 350.77, 29.73, 368.77, 32.37)
for x, b, m, o, a in (
    (193.49, (183.15, 9.68, 186.55, 11.67), "F2246", (200.69, 9.68, 202.04, 11.70), "F2302"),
    (359.47, (349.14, 9.68, 352.53, 11.67), "F2294", (366.67, 9.68, 368.02, 11.70), "F2303"),
):
    fword("∞", *b)
    fsign([m], "minus before the sign for endless")
    fword("0", *o)
    fsign([a], "open ring round the knob with a dash at both ends of its way")
P.brand([38.0, 15.7, 103.1, 31.6], "FRONT", "mark of the software partner", face="front")
P.brand([401.8, 13.9, 514.9, 30.5], "FRONT", "maker logo", face="front")

P.brand([115.5, 26.0, 205.0, 38.3], "ULEFT", "maker logo, y 116.0 to 204.7, z 26.3 to 38.0", face="left")
P.brand([115.5, 26.0, 205.0, 38.3], "URIGHT", "maker logo, y 116.0 to 204.7, z 26.3 to 38.0", face="right")


# ==== spare parts on their own, more pictures ===========================================================================================
def sp(parts, number, name, shows, **k):
    q = next((r for r in P.saved if name in r["file"]), None)
    if q:
        P.spare(parts, number, q["url"], q["page"], shows, **k)
    else:
        P.gaps.append(f"spare picture {name} is not in the raw folder")


sp(["fader_cap", "crossfader_cap"], "DAC2685", "yhst-15436568105612_2272", "white insert of the fader caps")
sp(["fader_cap", "crossfader_cap"], "DNK6009", "knob-fader-stopper-3", "clip that holds the cap on the lever")
sp("fader_cap", "DCV1024", "bigcommerce_DCV1024_New", "channel fader under the cap: frame and lever")
sp("crossfader_cap", "DCV1023", "cross-fader-vr3801", "crossfader under the cap: frame and lever")
sp("browse_knob", "DAA1246", "DAA1246__", "the knob from above")
sp("browse_knob", "DAA1246", "dial-knob-6", "the knob at an angle")
sp("key_cue_ch", "DAC3219", "DAC3219", "both headphone CUE keys, switched off")
sp("key_mode", "DAC3348", "DAC3348", "HOT CUE and ROLL keys, switched off")
sp(
    "case_deck",
    "DWX4122",
    "DWX4122",
    "board under the left deck: lamps and switches under the keys, shafts of the FX knobs, TEMPO slider",
)
sp("bottom_tray", "DWX4120", "DWX4120", "main board on the tray with the rear sockets")


def more(ids, *refs):
    for i in ids:
        have = {q.get("source") for q in P.parts[i]["references"]}
        P.parts[i]["references"] += [P.ref(r) for r in refs if r[0] not in have]


LITKEYS = [i for i in P.parts if i.startswith("key_") and P.parts[i].get("kind") == "button"]
more(LITKEYS, ("UQUART", "the same key on a used unit from above, switched off"))
more(
    ["key_play", "key_sync", "key_shift", "pad", "key_mode", "key_loop", "key_small"],
    ("UDAY", "on a used unit in daylight, switched off"),
    ("UDAY2", "on a used unit in daylight, switched off"),
)
more(
    [
        "pad",
        "jog_ring",
        "jog_rim",
        "jog_plate",
        "jog_hub",
        "jog_light",
        "jog_display",
        "tempo_cap",
        "fader_cap",
        "crossfader_cap",
        "needle_strip",
        "needle_frame",
        "input_switch",
        "meter_lens",
        "leds_channel",
        "leds_master",
        "dvs_label",
        "top_cover",
        "knob",
        "knob_level",
        "knob_trim",
        "knob_filter",
        "beats_knob",
        "browse_knob",
    ],
    ("UQUART", "on a used unit from above, switched off"),
)
more(
    [
        "knob",
        "knob_level",
        "knob_trim",
        "knob_filter",
        "beats_knob",
        "browse_knob",
        "jog_rim",
        "jog_ring",
        "tempo_cap",
        "fader_cap",
    ],
    ("PANG", "at an angle, press picture"),
    ("ULEFT", "side view from the left end"),
)
more(
    ["jack_635_front", "jack_35", "knob_level"],
    ("PFRONT", "front wall from high in front"),
    ("UDAY2", "front wall of a used unit"),
)
more(
    [
        "power_switch",
        "cord_hook",
        "jack_635",
        "rca_red",
        "rca_white",
        "earth_terminal",
        "phono_switch",
        "xlr_out",
        "usb_b",
        "dc_jack",
        "kensington_slot",
    ],
    ("PREAR", "rear wall, press picture"),
    ("UREAR", "rear wall of a used unit, seen from above"),
)
more(["dc_jack", "cord_hook"], ("SADAPT", "the power supply with its cable and plug"))
more(
    ["bottom_print", "serial_sticker", "bottom_tray", "foot", "screw_3x10", "screw_3x8", "bottom_case"],
    ("RRBOT", "the same tray on the sister unit DDJ-RR, seen from the front and below"),
)
more(
    ["power_switch", "switch_guard", "cord_hook", "screw_hook", "dc_jack", "usb_b", "usb_plate", "screw_usb", "jack_635"],
    ("KRCLOSE", "close by on a used unit"),
)
more(
    ["rca_red", "rca_white", "rca_plate", "screw_socket", "earth_terminal", "phono_switch", "jack_635", "usb_b", "dc_jack"],
    ("KREAR1", "straight on, used unit"),
)
more(["xlr_out", "xlr_plate", "rca_red", "rca_white", "jack_635", "kensington_slot"], ("KREAR2", "straight on, used unit"))
more(["jack_635_front", "jack_35", "knob_level"], ("KFRONT", "front wall close by, used unit"))
more(LITKEYS + ["pad", "jog_light", "jog_display", "leds_channel", "leds_master"], ("KLIT", "lit, on a used unit"))
more(
    ["jog_rim", "jog_plate", "jog_hub", "tempo_cap", "fader_cap", "input_switch", "meter_lens", "dvs_label"],
    ("KTOP", "from above, used unit, switched off"),
)

# ==== words =============================================================================================================================
P.gaps += [
    "audiolights.gr lists spare parts of this unit (https://www.audiolights.gr/eshop/index.php?cPath=22_112_390_538&language=EN) but turns our reader away; its pictures are missing here.",
    "Underside: read from one photo of a used unit (sharp to about 0.4 mm). The depth of the hand grips and of the screw wells and the height of the posts in them are estimates; the small address lines cannot be read letter by letter, so their places are given and their words left out. There are no vents.",
    "Inside: no photo of an open unit was found; the exploded views on p.54 and p.56 of the service manual show every piece and its number, a shop shows the left panel board and the main board.",
    "Left and right end: photos of a used unit straight from both ends (0.6 mm); the grip in the right end is also seen on a shop photo of the sister unit DDJ-RR, which has the same outline.",
    "Depth of the wells round the keys and of the needle strip, height of the lit ring in the jog: read from angled pictures, 0.5 mm.",
    "The press picture of the rear (3776 px) shows an early lettering: TRS where the sold units say BALANCED, and no UNBALANCED over the MIC socket. The packet follows the maker page, the manual and the used units.",
    "Phase of the finger scoops: any angle is right, the wheel turns freely. The packet uses the angle of the plan drawing.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in black: brushed plate let into a moulded case, large silver jogs with a red ring round a round display, keys as pale lit frames with black tops.",
    start_from="Nothing of an earlier unit is needed. The DDJ-RR is built on the same case, jogs, knobs, caps and pads: this packet can serve as its base.",
    new_shapes=[
        "Case: rim and four walls in one piece, ends leaning out, lower corners cut away at a slant, tray let in from below with a hand grip at each end.",
        "Jog rim: conical side with 23 scoops, each cut by one flat cone (numbers in its profile), and a silver ring round it.",
        "Jog middle: spun plate, polished dish, ribbed red ring, black window with two rings of twelve segments.",
        "Keys: milky see-through body with a 0.5 mm bevel, black printed top, glowing letters.",
        "Fader cap: two dark halves with a white insert between them.",
        "Rear wall: smooth field with countersunk sockets, two hollow XLR pockets, earth terminal, cable hook that stands out 7.6 mm.",
    ],
    watch=[
        "The published depth of 334.5 mm counts the cable hook and the front knobs; the case is 320.0 mm deep.",
        "Switched off, keys and pads are milky pale grey or white: the colour comes only from the light.",
        "Grey fields under the keys carry dark letters: second use with SHIFT.",
        "Needle strip: 25 lines as on the pictures, not the closer lines of the manual drawing.",
        "Brand marks stay blank on the top, rear, front, both ends and the underside.",
    ],
)
P.play = [
    "FX 1-3 knobs: effect amount; their ON keys switch each effect, held with SHIFT they choose it. BEATS knob: length of the effect; press for TAP.",
    "FX ASSIGN 1 and 2: which deck the effect unit works on.",
    "NEEDLE SEARCH: touch to jump inside the track.",
    "Jog: scratch on the plate, nudge on the rim; with SHIFT it searches fast.",
    "TEMPO slider: speed, plus is toward the player. KEY LOCK keeps the key; with SHIFT it resets the tempo range.",
    "SLIP: the track runs on silently under a scratch or a loop. CENSOR: plays backward while held.",
    "GRID ADJUST and SLIDE: hold and turn the jog to set the beat grid.",
    "SHIFT, SYNC, CUE, PLAY/PAUSE: transport.",
    "KEY SYNC, KEY SHIFT down and up, RESET: change the key of the track.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; PARAMETER 1 steps the setting of the pad mode.",
    "LOOP: AUTO LOOP, 1/2X, 2X, IN, OUT.",
    "Input switch above each channel: deck 1/3 or 2/4, or the PHONO/LINE input.",
    "TRIM, HI, MID, LOW, FILTER, CUE and fader for each channel; crossfader at the front.",
    "Browse knob: turn to scroll, press to open; BACK and LOAD PREPARE; LOAD puts the track on a deck.",
    "Middle: MASTER LEVEL, BOOTH MONITOR, HEADPHONES MIXING, SAMPLER VOLUME, level window with 72 lights.",
    "Front: two headphones sockets, headphones level, microphone level.",
]
if os.path.exists(P.raw + "/work/flat.json"):
    P.flat_file("PTOP", "work/flat.json", note="press picture straight from above against the layout")
for k, f, n in (
    ("PANG", "cam-angle", "press picture, three-quarter view"),
    ("PFRONT", "cam-front-angle", "press picture, high front view"),
    ("SANGLE", "cam-serato-angle", "software page, from above at an angle"),
    ("SHERO", "cam-serato-hero", "software page, unit at an angle"),
    ("HERO", "cam-3", "maker render, three-quarter view"),
    ("HIGH", "cam-4", "maker render, high front view"),
    ("UREAR", "cam-used-rear", "photo of a used unit from behind and above"),
    ("UFRONT", "cam-used-front", "photo of a used unit from the front and above"),
):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json", name=n)

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
