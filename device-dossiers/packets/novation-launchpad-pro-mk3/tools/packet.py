"""Novation Launchpad Pro [MK3] packet.
Run:  MEASURE_KIT=<kit folder> python3 -I packet.py [out folder]      (needs the private raw folder; see sources.json)

Where the numbers come from
  RENDERS  five 2,400 px pictures of one model by the maker (top, front, rear, two corners), solved together: sixty printed words in every
           picture, one camera each, height of the key tops left free. Words fit to 0.06 px; the edges of the 64 pads, which had no part
           in the solve, then lie within 0.05 mm. This gives the nominal unit: places to 0.05 mm, heights to 0.05 to 0.1 mm.
  REAL     ten 3,000 px photos of one real unit (Thomann), adjusted together with the words, dust specks on the panel and the edges of the
           openings: 267.94 x 268.10 mm, pitch 24.029 x 24.008 mm, keys 1.44 mm high. Where the real unit differs from the render, the
           real one is used and it is said (openings 22.0 instead of 21.5 mm, corners of the rubber).
  PRESS    the maker's 3,000 px press photo of a real unit straight from behind (camera solved: 0.8 px on 39 marks). Its two ends show the
           lower edge of the case as an outline: rounded edge, rim, step at the seam, slope, ledge, rubber. The render has one smooth
           slope there, so this part is taken from the photo.
x runs right from the player's left edge, y from the rear edge toward the player, z up from the desk. "Level" = height against the top face.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

RAW = os.environ.get("RAW", "/home/user/raw/novation-launchpad-pro-mk3")
P = Packet("novation-launchpad-pro-mk3", raw=RAW, kit=KIT)

# ==== sources ==============================================================================================================================
MP, TH = "https://novationmusic.com/products/launchpad-pro-mk3", "https://www.thomann.de/be/novation_launchpad_pro_mk3.htm"
b_ = "bigcommerce_Launchpad-Pro-"
P.source(
    "MAKER",
    url=MP,
    kind="page",
    title="Maker: product page with the specifications (268 x 268 x 18 mm, 64 pads, 42 backlit tactile-click buttons, 106 RGB LEDs, Kensington MiniSaver slot)",
)
P.source(
    "RENDERS",
    url=MP + "#pictures",
    kind="page",
    title="Maker: product page, five 2,400 px renders of one model solved together",
    tag="photo",
    tol=0.05,
    note="TOP, FRONT, REARUP, ANGL and ANGR: 60 printed words in each picture, one camera each; scale from the published 268 mm; words fit to 0.06 px, pad edges that had no part in the solve to 0.04 to 0.05 mm",
)
P.source(
    "REAL",
    url=TH,
    kind="page",
    title="Thomann: product page, ten 3,000 px photos of one real unit adjusted together",
    tag="photo",
    tol=0.1,
    note="T115, T130, T135, T85, T90, T110, T125 and three close-ups: words, 100 dust specks on the panel and 600 edges of the openings; rest 0.24 to 0.63 px (0.03 to 0.06 mm)",
)
P.source(
    "TOP", b_ + "Top-2400-2400__94636.1773159738.png", title="Maker render, straight from above, 2,400 px", tag="photo", tol=0.05
)
P.source("FRONT", b_ + "Elevated-Front-2400-2400__53967.1773159738.png", title="Maker render, high from the front, 2,400 px")
P.source(
    "REAR",
    b_ + "Rear-2400-2400__86409.1773159738.png",
    title="Maker render, straight from behind, 2,400 px",
    tag="photo",
    tol=0.1,
)
P.source("REARUP", b_ + "Elevated-Rear-2400-2400__73461.1773159738.png", title="Maker render, high from behind, 2,400 px")
P.source(
    "ANGL",
    b_ + "Angle-Left-2400-2400__12632.1773159738.png",
    title="Maker render, front left corner: front and left wall, 2,400 px",
)
P.source(
    "ANGR",
    b_ + "Angle-Right-2400-2400__08031.1773159738.png",
    title="Maker render, front right corner: front and right wall, 2,400 px",
)
P.source(
    "BOTTOM",
    b_ + "Bottom-2400-2400__16514.1773159738.png",
    title="Maker render, straight from below, 2,400 px",
    tag="photo",
    tol=0.05,
)
for n, what in (
    (85, "front right corner, high"),
    (90, "front left corner, high"),
    (95, "close-up: front left corner"),
    (100, "close-up: rear left corner and left wall"),
    (105, "close-up: right side, keys and pads"),
    (110, "rear left corner: rear and left wall"),
    (115, "straight from above"),
    (120, "straight from below"),
    (125, "low from behind: rear wall"),
    (130, "high from the front"),
    (135, "high from behind"),
    (140, "unit switched off, with everything from the box"),
):
    P.source(f"T{n}", f"thomann_14854{n:03d}.jpg", title=f"Thomann photo of a real unit, {what}, 3,000 px", tag="photo", tol=0.1)
bo = lambda n: f"bonedo_Novation_Launchpad_Pro_MK3_{n}"
P.source("BON_OFF", bo("00006-1024x683.jpg"), title="bonedo photo: unit switched off, from above, with the power adapter")
P.source("BON_CARD", bo("00004-1024x687.jpg"), title="bonedo photo: list of the contents printed in the box")
P.source("BON_PAN", bo("03_Dedicated_0001_Pan-1024x615.jpg"), title="bonedo photo: Pan view, lit and unlit pads side by side")
P.source("BON_COL", bo("04_DuplicateCo-1024x622.jpg"), title="bonedo close-up: left column of keys")
P.source(
    "BON_SEQ", bo("05_Sequenzer1-1024x615.jpg"), title="bonedo close-up: right column of keys, logo tile and rear right corner"
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/novation-launchpad-pro-mk3-test/",
    kind="page",
    title="bonedo review: weight 1 kg, contents of the box",
)
P.source(
    "MR_ROWS",
    "futurecdn_AGnYdP4nWbfLBPZLiogJUN.jpg",
    title="MusicRadar photo very close: half keys Sends, Device, Stop Clip and the bars of the select keys",
)
P.source(
    "MR_KEY",
    "futurecdn_DTn4WRjEH9D2xMbDqaXHLN.jpg",
    title="MusicRadar photo very close: key Mutation, its black sides, unlit pads",
)
P.source("MR_TOP", "futurecdn_PQUt5BcSh8rJW2UAveEPeP.jpg", title="MusicRadar close-up: top row of keys, lit and unlit pads")
P.source(
    "MT_SETUP",
    "wordpress_img_3778.jpg",
    title="Blog photo, low and close: front left corner with Capture MIDI and the flush Setup key",
)
P.source("MT_SCALE", "wordpress_img_3717-1.jpg", title="Blog photo: unit on kitchen scales, 2 lb 2 7/8 oz", tag="3p")
P.source("U_BOT", "ebayimg_s-l1600_ba242f.jpg", title="Photo of the underside of a used unit, 1,484 x 1,600 px")
P.source("U_SET", "ebayimg_s-l1600_6af339.jpg", title="Photo of a used unit with its box, two USB cables and three MIDI adapters")
P.source(
    "PRESS",
    "clynemedia_lpp-rear-HR.jpg",
    title="Maker press photo of a real unit, straight from behind, 3,000 px (an early unit: the word MIDI stands 0.9 mm nearer the edge)",
    tag="photo",
    tol=0.1,
)
P.source(
    "PRESS_3Q",
    "clynemedia_lpp-3quart-HR.jpg",
    title="Maker press photo of a real unit, high from the front left corner, 3,000 px",
)
P.source(
    "DC_REAR",
    "photo/thomann_14867040.jpg",
    title="Thomann photo: real unit under a clear dust cover, straight from behind, 3,000 px; the lower half of the wall is free",
    tag="photo",
    tol=0.15,
)
P.source(
    "DC_LEFT",
    "photo/thomann_14867050.jpg",
    title="Thomann photo: real unit under a clear dust cover, straight from the left, 3,000 px; the lower half of the wall is free",
    tag="photo",
    tol=0.1,
)
P.source("USED_TOP", "imageflux_IMG20261216133920.jpg", title="Photo of a used unit switched off, straight from above")
P.source(
    "USED_BOT",
    "imageflux_IMG20261216133930.jpg",
    title="Photo of the same used unit (made 12/2019), straight from below, sharp",
    tag="photo",
    tol=0.15,
)
P.source(
    "USED_CME",
    "chicagomusicexchange_novation-novation-launch-pad-pro-mk-iii-novation-launch-pad-pro-mk-iii-u61059473.jpg",
    title="Dealer photo of a used unit switched off, high from the front left corner, 2,000 px",
)
P.source(
    "SISTER",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2019/10/ovation_Launchpad_MiniMK3_04_USB-C-1024x614.jpg",
    kind="photo",
    title="bonedo photo of the small sister Launchpad Mini [MK3]: rear wall and underside in one picture; the same way of building",
)
P.source(
    "DIN_CABLE",
    "bigcommerce_35mmjacktoMIDIdin__28241__07342.1718729539.jpg",
    title="Maker: the MIDI adapter as a single spare, 3.5 mm TRS jack to 5-pin DIN socket",
)
P.source("DESK", "bigcommerce_header-desktop.png", title="Maker launch picture: real unit on a desk, cables plugged in")
UG, PRG = "Launchpad_Pro_User_Guide.pdf", "LPP3_prog_ref_guide_200415.pdf"
for pg, ti in (
    (7, "what is in the box"),
    (11, "hardware overview: numbered top view and rear view"),
    (12, "mode keys and their colours"),
    (13, "Shift functions and their colours"),
    (52, "LED settings: 8 levels of brightness"),
    (63, "layout of a mode"),
):
    P.source(f"G{pg}", UG, page=pg, title=f"User guide p.{pg}: {ti}")
for pg, ti in (
    (1, "flat drawing of the top"),
    (4, "flat drawing of the top"),
    (8, "static, flashing and pulsing lights"),
    (9, "numbers of all pads, keys and the logo"),
    (11, "timing of flashing and pulsing"),
):
    P.source(f"R{pg}", PRG, page=pg, title=f"Programmer's reference p.{pg}: {ti}")
P.source(
    "KSLOT",
    url="https://en.wikipedia.org/wiki/Kensington_lock",
    kind="page",
    title="Size of the standard lock slot: 7 x 3 mm (from our list of standard parts)",
)
P.source(
    "USBC",
    url="https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml",
    kind="page",
    title="USB-C socket after the USB-IF standard: mouth 8.34 x 2.56 mm (from our list of standard parts)",
)
P.source(
    "USBC_GCT",
    url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4085.step",
    kind="page",
    title="USB-C socket GCT USB4085: shell 8.94 x 3.16 mm, 0.3 mm thick (from our list of standard parts)",
)
P.source(
    "JACK35",
    url="https://raw.githubusercontent.com/ardavast/audio_connectors/HEAD/3d/SameSky_SJ1-3533NG.step",
    kind="page",
    title="3.5 mm TRS socket with a plain round nose: bore 3.58 mm (from our list of standard parts)",
)

R_ = lambda v, how=None, tol=0.05, src="RENDERS": photo(v, src, how, tol)
T_ = lambda v, how=None, tol=0.1, src="REAL": photo(v, src, how, tol)
E_ = lambda v, how=None, tol=0.1, src="PRESS": photo(
    v, src, how, tol
)  # outline of the lower edge, mean of the left and the right end
B_ = lambda v, how=None, tol=0.1, src="BOTTOM+T120": photo(v, src, how, tol)
rnd = lambda o, n=3: [rnd(q, n) for q in o] if isinstance(o, (list, tuple)) else round(float(o), n)

# ==== colours, read off the pictures ==========================================================================================================
CASE, KEY, HALF, PADOFF, ORANGE, UNDER, GLOSS = "#38393d", "#2d3034", "#2b3134", "#e2ebf3", "#f15828", "#303237", "#08090c"
LIT, DIM, TRI_OFF, SETUPINK, TILE, REARINK = "#eef6fe", "#56646b", "#7b8ea3", "#788d9a", "#121214", "#eceef1"

# ==== body ===================================================================================================================================
W, D = pub(268, "MAKER"), pub(268, "MAKER")
H = R_(
    16.13,
    "top face above the desk: key tops 1.46 and the rubber edge 16.13 below the panel in the solved rear pictures; T125 of the real unit gives the same, the press photo of another unit 16.3 to 16.4 (total 17.8 to 17.9)",
    0.2,
    "RENDERS+REAR+REAL",
)
BASE, EDGE_Z, UNDER_Z = (
    3.97,
    4.41,
    1.05,
)  # lower rim of the upper shell, lower edge of the walls (where wall and rim would meet), flat ledge of the lower shell: mm above the desk
STEP_Z, LEDGE_IN, UNDER_SLOPE = (
    3.56,
    10.62,
    0.3025,
)  # upper end of the slope of the lower shell at its outer side, inner end of the slope, rise per mm (16.8 degrees)
FOOT = E_(
    UNDER_Z,
    "flat ledge of the lower case outside the rubber against the desk; the field inside the rubber is taken level with it",
    0.1,
    "PRESS+T125+REAR",
)
P.identity = dict(
    brand="Novation",
    model="Launchpad Pro [MK3]",
    maker="Focusrite Audio Engineering Ltd. (print on the underside)",
    category="pad controller",
    article="NOVLPD13 (in the approval number on the underside)",
    year_released=tp(2020, "BONEDO", "January 2020 (guide and launch news)"),
    status="on sale",
    designed_in="England (underside)",
    made_in="China (underside)",
    naming='Show as "in the style of a large 64-pad grid controller"; never as the maker\'s product.',
    colours=["black, orange rubber below"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_(1.0, "upright edges at the widest place", 0.2, "RENDERS+REAL"),
    published=dict(
        width_mm=pub(268, "MAKER"),
        depth_mm=pub(268, "MAKER"),
        height_mm=pub(18, "MAKER", "rounded; pads included"),
        weight_g=tp(989, "MT_SCALE", "2 lb 2 7/8 oz on kitchen scales; bonedo says 1 kg", 10),
    ),
    measured=dict(
        total_height_mm=R_(17.59, "tops of pads and keys above the desk", 0.15, "RENDERS+REAR+REAL"),
        widest_edge_above_desk_mm=R_(
            EDGE_Z,
            "lower edge of the upright walls, where wall and rim would meet without the rounding",
            0.1,
            "RENDERS+REAR+PRESS",
        ),
        seam_above_desk_mm=E_(3.77, "middle of the step at the dark seam: 3.97 above it, 3.56 below it", 0.1),
        real_unit_width_mm=T_(267.94, "real unit, scale from the words", 0.1),
        real_unit_depth_mm=T_(268.10, "real unit, scale from the words", 0.1),
        top_face_flat_w_mm=R_(266.36, "flat part between the rounded top edges", 0.2, "RENDERS+REAL"),
    ),
    feet=dict(count=1, kind="one flat square rubber frame", outer_mm=245.35, inner_mm=211.4, centres_mm=[[134, 134]]),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=LIT,
        legend_dim_color=DIM,
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.55,
        edge_round_mm=0.5,
    ),
    note="Seen from the side: an upright wall 11.7 mm high that leans in by 1.6 degrees with a 0.5 mm rounded lower edge; below it a rim that slants in at about 16 degrees for 1.6 mm; then a dark groove, where the lower case stands 0.4 mm lower than the rim (a small rounded step); then its slope of 16.8 degrees down to a flat ledge 1.05 mm above the desk; then the edge of the orange rubber frame, 0.25 mm upright and slanting in for 2.7 mm. The case seems to float above the desk.",
)
P.materials = [
    dict(
        part="case, both shells",
        material="plastic (est)",
        finish="very fine even grain, matt black, neutral to slightly cool; only edges and the slanted rim catch the light",
        color=CASE,
        src="T115+T140",
        note="#373a3d straight from above, up to #4d4d50 where a lamp shines on it; walls #36363b",
    ),
    dict(
        part="pads",
        material="translucent silicone (est)",
        finish="milky white, matt, soft edges",
        color=PADOFF,
        src="T140",
        note="#dbe5ef to #e8f2fb with paper white at 255; neutral grey #b4b9bb in the bonedo review",
    ),
    dict(
        part="keys",
        material="translucent body, painted black, words left free (est)",
        finish="satin black on the top and the sides, a little darker than the case",
        color=KEY,
        src="T140+T115+MR_KEY",
    ),
    dict(part="rubber frame", material="rubber (est)", finish="matt orange", color=ORANGE, src="T120+BOTTOM"),
    dict(
        part="tile with the maker's sign",
        material="clear or smoked plastic (est)",
        finish="high gloss, bright bevelled edge",
        color=TILE,
        src="T115+T140",
    ),
    dict(
        part="sign field and prints on the underside",
        material="print or polished mould (est)",
        finish="gloss black on the matt black plate",
        color=GLOSS,
        src="T120+BOTTOM",
    ),
]
P.specs = dict(
    pads="64, velocity and polyphonic aftertouch (MAKER)",
    keys="42 tactile-click buttons (MAKER): 41 light up, Setup does not",
    lights="106 RGB LEDs (MAKER) = 64 pads + 41 keys + the sign",
    brightness="8 levels (G52)",
    colours="palette of 128, or free RGB (R9)",
    sequencer="4 tracks of 32 steps (MAKER)",
    midi="In, Out 1, Out 2/Thru on 3.5 mm TRS (MAKER)",
    usb="USB-C, bus powered; adapter for use without a computer (MAKER)",
    lock="Kensington MiniSaver slot (MAKER)",
    weight_g=989,
    in_the_box="unit, USB-C to USB-A cable, USB-C to USB-C cable, USB-A power adapter, 3 adapters TRS minijack to DIN MIDI (G7)",
)
P.io = [
    dict(panel="rear", what="USB-C: data and power", count=1),
    dict(panel="rear", what="MIDI on 3.5 mm TRS sockets: Out 2/Thru, Out 1, In", count=3),
    dict(panel="left", what="Kensington lock slot", count=1),
]

# ==== crop boxes for the references, from the solved cameras ======================================================================================
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{f}.json"))
    for k, f in dict(
        TOP="top",
        FRONT="front",
        REARUP="rear2",
        ANGL="aleft",
        ANGR="aright",
        REAR="rear",
        T115="t15",
        T85="t85",
        T90="t90",
        T130="t30",
        T135="t35",
        T110="t10",
        T125="t25",
        PRESS="press",
    ).items()
}
MAPS = json.load(open(f"{RAW}/work/plane-maps.json"))
LOW = dict(BOTTOM=2400, T120=3000)


def px(key, x, y, z):
    if key in MAPS:
        q = [sum(r[i] * v for i, v in enumerate((x, y, 1))) for r in MAPS[key]]
        return q[0] / q[2], q[1] / q[2]
    c = CAMS[key]
    b = [x - 134 - c["camera_position_mm"][0], 134 - y - c["camera_position_mm"][1], z - c["camera_position_mm"][2]]
    q = [sum(r[i] * b[i] for i in range(3)) for r in c["rotation"]]
    return c["focal_px"] * q[0] / q[2] + c["centre_px"][0], c["focal_px"] * q[1] / q[2] + c["centre_px"][1]


def crop(key, x0, y0, x1, y1, z0=16.13, z1=17.6, pad=None):
    f = [LOW[key]] * 2 if key in LOW else CAMS[key]["frame"]
    p = [px(key, x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    e = pad if pad is not None else 12 * f[0] / 2400
    return [
        max(0, min(q[0] for q in p) - e),
        max(0, min(q[1] for q in p) - e),
        min(f[0], max(q[0] for q in p) + e),
        min(f[1], max(q[1] for q in p) + e),
    ]


def seen(shows, box, *keys, more=(), **kw):
    return [(k, shows, crop(k, *box, **kw)) for k in keys] + list(more)


# ==== the grid ======================================================================================================================================
X0, PX_, Y0, PY = (
    25.88,
    24.027,
    24.39,
    24.034,
)  # column 0 = left keys, 1 to 8 = pads, 9 = right keys; row 0 = top keys, 1 to 8 = pads
KX, KY = (lambda j: X0 + PX_ * j), (lambda r: Y0 + PY * r)
SEL_Y, CTL_Y = 235.45, 248.88
gx = lambda j: R_(KX(j), f"grid: {X0} + {j} x {PX_}; the same on the real unit within 0.05", 0.05, "RENDERS+REAL")
gy = lambda r: R_(KY(r), f"grid: {Y0} + {r} x {PY}; the real unit reads up to 0.1 less toward the front", 0.08, "RENDERS+REAL")


# ==== outlines =======================================================================================================================================
def rrect(w, d, r, x=0.0, y=0.0, n=4):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def cut_square(half, dist, r, x=0.0, y=0.0, turn=0, n=3):
    """square with the corner toward +x +y cut at 45 degrees, dist = middle to the cut; every corner rounded by r; turned clockwise by turn"""
    leg = 2 * half - dist * math.sqrt(2)
    Q = [(-half, -half), (half, -half), (half, half - leg), (half - leg, half), (-half, half)]
    out = []
    for k, (a, b) in enumerate(Q):
        p, q = Q[k - 1], Q[(k + 1) % 5]
        u = [(p[0] - a), (p[1] - b)]
        v = [(q[0] - a), (q[1] - b)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u = [c / lu for c in u]
        v = [c / lv for c in v]
        ang = math.acos(u[0] * v[0] + u[1] * v[1])
        t_ = r / math.tan(ang / 2)
        m = r / math.sin(ang / 2)
        w = [u[0] + v[0], u[1] + v[1]]
        lw = math.hypot(*w)
        cx, cy = a + m * w[0] / lw, b + m * w[1] / lw
        s0, s1 = math.atan2(b + t_ * u[1] - cy, a + t_ * u[0] - cx), math.atan2(b + t_ * v[1] - cy, a + t_ * v[0] - cx)
        ds = (s1 - s0 + math.pi) % (2 * math.pi) - math.pi
        out += [(cx + r * math.cos(s0 + ds * i / n), cy + r * math.sin(s0 + ds * i / n)) for i in range(n + 1)]
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[round(x + a * c - b * s, 3), round(y + a * s + b * c, 3)] for a, b in out]


def soft(top, r, low):
    return [[0, low]] + [
        [round(r * (1 - math.cos(math.radians(a))), 3), round(top - r + r * math.sin(math.radians(a)), 3)]
        for a in (0, 22.5, 45, 67.5, 90)
    ]


# ==== the case: upper shell ============================================================================================================================
SIDE, OPEN, OPENR, HALFD, HALFOP = (
    20.65,
    22.0,
    0.85,
    10.08,
    11.49,
)  # pads and square keys, their openings, depth of the half keys and of their openings
CUT_PAD, CUT_OPEN = (SIDE - 4.05) / math.sqrt(2), (SIDE - 4.05) / math.sqrt(
    2
) + 0.68  # middle of a centre pad to its cut face; the same for its opening
CENTRE = {
    (4, 4): 0,
    (5, 4): 90,
    (5, 5): 180,
    (4, 5): 270,
}  # the four middle pads: column, row -> turn that brings the cut corner to the middle of the field
SHIFT, SETUP, LOGO = (25.9, 24.45), (25.85, 242.1), (242.1, 24.45)
HOLES = [
    (
        cut_square(OPEN / 2, CUT_OPEN, 0.6, KX(j) - 134, KY(r) - 134, CENTRE[j, r])
        if (j, r) in CENTRE
        else rrect(OPEN, OPEN, OPENR, KX(j) - 134, KY(r) - 134)
    )
    for r in range(9)
    for j in range(10)
    if (j, r) not in ((0, 0), (9, 0))
]
HOLES += [rrect(OPEN, HALFOP, OPENR, KX(j) - 134, y - 134) for y in (SEL_Y, CTL_Y) for j in range(1, 9)]
HOLES += [
    rrect(11.3, 11.35, 0.7, SHIFT[0] - 134, SHIFT[1] - 134),
    rrect(10.87, 10.75, 0.6, SETUP[0] - 134, SETUP[1] - 134),
    rrect(21.85, 21.5, 0.7, LOGO[0] - 134, LOGO[1] - 134),
]
up = lambda z: round(z - BASE, 3)  # heights inside the upper shell count from its lower rim
lev = lambda l: round(16.13 + l, 3)  # level against the top face -> mm above the desk


def corner(r, deg, x0, z0, steps=(0, 1 / 3, 2 / 3, 1)):
    """rounding between a slope of deg degrees and an upright side that would meet at inset x0, height z0: [[inset, height], ...] from the slope to the side"""
    t_ = r / math.tan(math.radians(45 + deg / 2))
    return [
        [
            round(x0 + r - r * math.sin(math.radians(deg + (90 - deg) * k)), 3),
            round(z0 + t_ - r * math.cos(math.radians(deg + (90 - deg) * k)), 3),
        ]
        for k in steps
    ]


RIM_DEG = math.degrees(math.atan((EDGE_Z - BASE) / 1.6))  # 15.4
WALL = (
    [[1.6, 0.0]]
    + corner(0.5, RIM_DEG, 0, up(EDGE_Z))
    + [
        [round(0.32 + 0.5 * (1 - math.cos(math.radians(a))), 3), up(15.63 + 0.5 * math.sin(math.radians(a)))]
        for a in (0, 22.5, 45, 67.5, 90)
    ]
)
IN_REAR = lambda x, z, y=-136: dict(
    at=[round(x - 134, 3), y, up(z)], axis=[0, 1, 0], cut=True
)  # a shape that goes into the rear wall
USB_X, USB_Z, JACKS, JACK_Z, SLOT_Y, SLOT_Z = 242.1, lev(-6.335), (32.6, 22.6, 12.6), lev(-6.6), 24.2, lev(-5.95)
SHELL = [dict(xy=rrect(274, 274, 1), holes=HOLES, h=18, at=[0, 0, -4], within=dict(inset=WALL, w=268, d=268, r=1.0), round=0.3)]
SHELL += [
    dict(box=[280, 280, 20], at=[0, 0, -20], cut=True),
    dict(box=[263.6, 263.6, up(lev(-2.0)) + 1], r=0.4, at=[0, 0, -1], cut=True),
    dict(box=[264.1, 264.1, 1.8], r=0.5, at=[0, 0, -1], cut=True),
]  # hollow; wider at the seam, so that the rim is 1.95 mm wide
NOTCH_X = 242.3
SHELL += [
    dict(
        xy=[[round(NOTCH_X - 134 + a, 2), b] for a, b in ((-5.15, -132.0), (5.15, -132.0), (4.45, -132.5), (-4.45, -132.5))],
        h=3,
        at=[0, 0, -1],
        cut=True,
    )
]  # flat recess in the inner side of the rim below the USB socket
SHELL += [dict(box=[8.9, 3.07, 5], r=1.53, **IN_REAR(USB_X, USB_Z))] + [dict(cyl=[4.1, 5], **IN_REAR(x, JACK_Z)) for x in JACKS]
SHELL += [dict(box=[7.1, 3.1, 5], r=0.6, at=[-136, SLOT_Y - 134, up(SLOT_Z)], axis=[1, 0, 0], cut=True)]
P.part(
    "case_shell",
    "Upper case: top face, four walls and the first 2 mm of the slanted rim",
    "chassis",
    dict(
        w=pub(268, "MAKER", "widest place, near the lower edge of the walls; 267.94 on the real unit"),
        d=pub(268, "MAKER", "268.10 on the real unit"),
        h=H - BASE,
    ),
    dims=dict(
        wall_h=R_(11.72, "top face down to the lower edge of the walls", 0.1, "RENDERS+REAR"),
        wall_lean_deg=R_(1.6, "the walls lean in by 0.32 mm over 11.7 mm", 0.4, "REAR+ANGL+ANGR"),
        top_edge_r=R_(0.5, "rounding of the top edge", 0.15, "RENDERS+T110+T90"),
        upright_edge_r=R_(1.0, "four upright edges", 0.2, "RENDERS+REAL"),
        lower_edge_r=E_(0.5, "rounding between wall and rim, outline at both ends; also in T125 and DC_REAR", 0.15, "PRESS+T125"),
        rim_angle_deg=E_(15.4, "slanted rim against the desk; the render shows 17.5", 1.0),
        rim_slope_w=E_(1.6, "the rim slants for this width, its inner end is flat", 0.2),
        rim_part_w=B_(1.95, "part of the rim that belongs to this shell, seen from below", 0.1),
        rim_lower_end_z=E_(3.97, "above the desk", 0.1),
        seam_w=B_(0.4, "dark groove all round, middle 2.14 mm in from the edge", 0.1),
        seam_depth=est(0.8, "black in every picture", 0.4),
        step_at_seam=E_(0.41, "the lower case stands this much lower than the rim; the render has no step", 0.1),
        notch_w=B_(
            10.3,
            "recess in the inner side of the rim on the rear edge, x 237.15 to 247.45, right below the USB socket",
            0.3,
            "T120+USED_BOT",
        ),
        notch_floor_w=B_(8.9, "its slanted ends take 0.7 each", 0.3, "T120+USED_BOT"),
        notch_d=B_(0.45, "how far it goes into the 1.95 mm wide rim", 0.15, "T120+USED_BOT"),
        notch_h=est(2.0, "how far it goes up is hidden", 1.0),
        wall_thickness=T_(
            2.0,
            "sockets behind the rear wall shift against its outside: jack faces lie 1.85 to 2.1 mm behind it in T125, T135 and T110",
            0.3,
            "T125+T135+T110",
        ),
        top_thickness=est(2.0, "taken like the wall; the openings show black all the way", 0.6),
        pitch_x=R_(PX_, "columns; 24.029 on the real unit", 0.01, "RENDERS+REAL"),
        pitch_y=R_(PY, "rows; 24.008 on the real unit", 0.03, "RENDERS+REAL"),
        opening_w_square=T_(OPEN, "openings of pads and square keys, 0.3 mm below the panel; the render shows 21.5", 0.1),
        opening_r_square=T_(OPENR, "their corners", 0.15),
        opening_rim_r=T_(0.3, "soft edge of every opening: a bright line 0.2 to 0.3 wide", 0.1, "T105+T85+T115"),
        bar_between_pads=T_(2.03, "panel left between two openings", 0.1),
        half_opening_d=T_(HALFOP, "openings of the two front rows, 22.0 wide", 0.1),
        cut_leg=T_(4.44, "corner taken off the openings of the four middle pads, parallel to the pad", 0.15, "T115+T105+TOP"),
        usb_opening_w=R_(8.9, "x 237.7 to 246.6", 0.15, "REAR+T125"),
        usb_opening_h=R_(3.07, "full round ends", 0.15, "REAR+T125"),
        jack_hole_dia=T_(4.1, "three holes in the rear wall", 0.1, "T125+T110"),
        jack_hole_edge_r=T_(0.1, "edge of the hole", 0.05, "T125+T110"),
        lock_slot_w=T_(7.1, "left wall", 0.1, "T110+DC_LEFT+ANGL"),
        lock_slot_h=T_(3.1, "left wall", 0.1, "T110+DC_LEFT+ANGL"),
        lock_slot_corner_r=T_(0.6, "four corners", 0.2, "T110+ANGL"),
    ),
    profile=dict(
        kind="solids",
        what="one moulding: block with leaning walls and rounded top edge; 107 openings with soft rims, slanted lower rim, hollow inside, sockets cut through the walls. Heights count from its lower rim, 3.97 mm above the desk",
        base="lower rim, z 3.97",
        c="photo",
        src="RENDERS+REAL+PRESS",
        tol=0.1,
        solids=SHELL,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=CASE,
    finish="very fine even grain, matt black; the rounded top edge shines as a thin light line, the slanted rim reflects the desk",
    detail=[
        "Front and right wall are plain: no print, no socket, no screw. There is no switch anywhere: the unit starts when USB is plugged in.",
        "Top face, walls and the first 2 mm of the slanted rim are one piece; no line between top and walls.",
        "Real units have a flat recess with slanted ends in the inner side of the rim right below the USB socket (10.3 mm long, 0.45 mm deep, seen from below as a wider dark place in the seam); the maker's render leaves it out.",
        "107 openings: 64 pads, 24 square keys, 16 half keys, Shift, Setup and the tile with the sign.",
        "The gap round pads and square keys is 0.68 mm and looks black; its rim is a thin bright line.",
        "The openings of the four middle pads have their inner corner cut at 45 degrees like the pads, so the panel forms a small square standing on its tip in the middle of the field.",
        "Dust shows at once on the grain in close-ups.",
    ],
    refs=seen("front and right wall, slanted rim hidden below", (0, 0, 268, 268), "ANGR", "T85", z0=0)
    + seen("front and left wall", (0, 0, 268, 268), "ANGL", "T90", z0=0)
    + seen("rear wall with its openings", (0, 0, 268, 0), "REAR", "T125", "PRESS", z0=0, z1=16.13)
    + [
        ("PRESS", "lower edge of the case as an outline: rounded edge, rim, step, slope, rubber", [205, 1000, 400, 1085]),
        ("T105", "openings, their rims and the black gap close up"),
        ("MR_KEY", "gap and rim very close"),
        ("USED_TOP", "top of a used unit, switched off"),
        ("USED_CME", "used unit, front and left wall"),
        ("PRESS_3Q", "real unit from the front left corner"),
    ],
    build=[
        "Rounded square 268 mm wide at z 4.8, walls leaning in by 1.6 degrees up to z 16.13, top edge rounded 0.5 mm.",
        "Cut the 107 openings through the top (grid 24.027 x 24.034 mm), round their rims 0.3 mm.",
        "Lower edge of the walls rounded 0.5 mm, then the rim slanting in to z 3.97 at 1.6 mm from the edge, flat to 1.95 mm, then the upright side of the groove.",
        "Cut the 10.3 mm recess into the inner side of the rim below the USB socket.",
        "Hollow it, 2 mm walls.",
        "Cut USB-C, three round holes (rear) and the lock slot (left).",
    ],
    unknown=["kind of plastic", "thickness of the top", "ribs, posts and screws inside"],
)

# ==== the case: lower plate, sign, rubber ===============================================================================================================
DROP = (LEDGE_IN - 2.33) * UNDER_SLOPE  # slope of the lower shell: from its outer side down to the ledge
P.part(
    "case_bottom",
    "Lower case: slope, flat ledge and flat underside",
    "plate",
    dict(
        w=B_(263.34, "outer side at the seam", 0.15),
        d=B_(263.34, "outer side at the seam", 0.15),
        h=E_(2.92, "flat ledge up to the rim of the upper case", 0.15),
    ),
    dims=dict(
        side_at_seam_h=E_(0.41, "upright side that shows below the rim of the upper case: the step at the seam", 0.1),
        side_edge_r=E_(0.45, "rounding between this side and the slope", 0.15),
        slope_angle_deg=E_(16.8, "the render shows 17.5 without a step", 0.5),
        slope_w=E_(8.3, "2.33 to 10.62 mm in from the edge of the unit", 0.15),
        ledge_w=E_(0.33, "flat ring between the slope and the gap round the rubber", 0.1, "PRESS+BOTTOM"),
        flat_w=B_(246.1, "outer edge of the channel that takes the rubber", 0.15),
        channel_outer_w=B_(246.1, "dark gap 0.37 round the rubber", 0.15),
        channel_inner_w=B_(210.7, "dark gap 0.35 inside the rubber", 0.15),
        channel_inner_r=B_(0.4, "corners of the field inside", 0.2),
        channel_depth=est(1.0, "the rubber hides it", 0.5),
        field_above_desk=est(UNDER_Z, "taken level with the ledge outside the rubber", 0.5),
        sign_field_w=B_(55.4, "square gloss field, middle of the underside", 0.1),
        sign_field_corner_r=B_(4.4, "four corners", 0.3),
        sign_field_depth=est(0.3, "a thin shadow and a light line on opposite sides say that it is sunk a little", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="flat pyramid with a small rounded step at its upper end, a flat ledge, a square channel for the rubber and a shallow square field for the sign; heights from the flat ledge",
        base="flat ledge, z 1.05",
        c="photo",
        src="PRESS+BOTTOM+T120",
        tol=0.12,
        solids=[
            dict(
                inset=[[round(LEDGE_IN - 2.33, 2), 0]] + corner(0.45, 16.8, 0, round(DROP, 3)) + [[0, 4.2]],
                w=263.34,
                d=263.34,
                r=0.6,
            ),
            dict(xy=rrect(246.1, 246.1, 0.5), holes=[rrect(210.7, 210.7, 0.4)], h=1.1, at=[0, 0, -0.1], cut=True),
            dict(box=[55.4, 55.4, 0.6], r=4.4, at=[0, 0.2, -0.3], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=UNDER,
    finish="matt, the same grain as the case, dark grey to black",
    detail=[
        "No screw, no vent, no label and no separate foot is to be seen on the underside: whatever holds the case together lies under the rubber or inside.",
        "All words and marks are printed in gloss black on the matt plate: hard to see straight on, clear at an angle.",
        "A real unit also carries a small light brown square code, a long number and a date near the rear edge of the field, different on every unit.",
        "The four slopes meet in sharp diagonal lines at the corners (USED_BOT).",
        "The used unit shows a pale shine from lamps all over the field: it is matt but not dull.",
    ],
    refs=[(k, "whole underside", crop(k, 0, 0, 268, 268, 0, 0)) for k in ("BOTTOM", "T120")]
    + [
        ("USED_BOT", "underside of a used unit, sharp: code and date at the rear edge, diagonal lines at the corners"),
        ("U_BOT", "underside of another used unit"),
        ("PRESS", "slope, step and rubber as an outline", [205, 1000, 400, 1085]),
        ("PRESS", "slope, seam and rubber from behind", crop("PRESS", 0, 0, 268, 0, 0, 6)),
        ("REAR", "the same on the render: no step", crop("REAR", 0, 0, 268, 0, 0, 6)),
        ("T125", "the same on a real unit", crop("T125", 0, 0, 268, 0, 0, 6)),
        ("SISTER", "small sister unit: rear wall, slope and rubber in one picture"),
    ],
    build=[
        "Square 263.34 mm wide at the seam; its upright side shows 0.41 mm below the rim of the upper case; 0.45 mm rounding.",
        "Slope at 16.8 degrees down to a flat ledge 10.62 mm in from the edge of the unit.",
        "Cut the square channel for the rubber and the shallow square field for the sign.",
        "Print the marks as gloss black on the matt colour (roughness, not colour, makes them visible).",
    ],
    unknown=[
        "where the screws are",
        "height of the field above the desk",
        "whether the field inside the rubber is a plate of its own",
        "thickness",
    ],
)
P.part(
    "rubber_foot",
    "Square orange rubber frame, the only foot",
    "foot",
    dict(w=B_(245.35, "outer edge, four sides", 0.1), d=B_(245.35, "outer edge, four sides", 0.1), h=FOOT),
    dims=dict(
        inner_w=B_(211.4, "window", 0.1),
        band_w=B_(16.98, "outer to inner edge", 0.1),
        outer_corner_r=T_(0.9, "four corners on the real unit; 0.3 on the render", 0.2, "T120"),
        inner_corner_r=B_(0.35, "four corners", 0.15),
        contact_w=E_(240.0, "the lower outer edge slants in by 2.67 mm", 0.2, "PRESS+BOTTOM+T120"),
        slant_deg=E_(16.0, "17.4 in the press photo, whose rubber stands 1.15 to 1.2 mm out of the case", 1.5),
        upright_part_h=E_(
            0.25, "between the slant and the ledge of the case: 0.34 in the press photo, 0.12 on the render", 0.1, "PRESS+REAR"
        ),
        stands_out_h=E_(
            UNDER_Z,
            "ledge of the case to the desk: 1.06 in T125, 1.0 on the render, 1.15 to 1.2 in the press photo",
            0.1,
            "PRESS+T125+REAR",
        ),
        hidden_part_h=est(0.75, "let into the channel of the lower case", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="flat square frame, lower outer edge slanted; heights from the desk; the part above 1.05 is let into the lower case",
        base="desk",
        c="photo",
        src="PRESS+BOTTOM+T120",
        tol=0.12,
        solids=[
            dict(inset=[[2.675, 0], [0.08, 0.75], [0, 0.82], [0, 1.8]], w=245.35, d=245.35, r=0.9),
            dict(box=[211.4, 211.4, 4], r=0.35, at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour=ORANGE,
    finish="matt, even, no grain or tread to be seen",
    detail=[
        "One closed frame, 17 mm wide, the same on all four sides.",
        "Seen from the side it is an orange line about 1 mm high under the black case; from normal viewing height it is hidden.",
        "Its outer edge first stands upright for 0.25 mm, then slants in at nearly the same angle as the case.",
    ],
    refs=[(k, "orange frame, one corner", crop(k, 6, 6, 50, 50, 0, 0)) for k in ("BOTTOM", "T120")]
    + [
        ("USED_BOT", "orange frame of a used unit"),
        ("U_BOT", "orange frame of another used unit"),
        ("PRESS", "its outer edge as an outline", [330, 1050, 430, 1086]),
        ("REAR", "orange line under the rear edge", crop("REAR", 0, 0, 268, 0, 0, 4)),
        ("T125", "orange line under the rear edge", crop("T125", 0, 0, 268, 0, 0, 4)),
        ("SISTER", "the same frame on the small sister unit, seen at an angle"),
    ],
    build=[
        "Extrude the square frame.",
        "Slant the lower outer edge by 2.67 mm over 0.8 mm, leave 0.25 mm upright below the case.",
    ],
    unknown=["glued or clipped in", "whether screws lie under it"],
)
P.part(
    "gloss_field",
    "Gloss square with the maker's sign, underside",
    "label",
    dict(
        w=B_(55.2, "fills the sunk field", 0.15),
        d=B_(55.2, "fills the sunk field", 0.15),
        h=est(0.03, "gloss floor of the sunk field", 0.02),
    ),
    dims=dict(corner_r=B_(4.3, "four corners", 0.3), sunk=est(0.3, "as the field in the plate", 0.2)),
    profile=dict(
        kind="solids",
        what="thin film on the floor of the sunk field",
        base="floor of the field",
        c="photo",
        src="BOTTOM+T120",
        tol=0.15,
        solids=[dict(box=[55.2, 55.2, 0.03], r=4.3)],
    ),
    look=dict(type="label"),
    material="polished mould or printed ink (est)",
    colour=GLOSS,
    finish="high gloss black; the sign in it is matt",
    printed=["the maker's sign: leave blank"],
    detail=["Lies in the middle of the underside.", "Mirrors a lamp like glass: on the used unit it looks light grey."],
    refs=[(k, "gloss square", crop(k, 104, 104, 164, 164, 0, 0)) for k in ("BOTTOM", "T120")]
    + [("U_BOT", "gloss square mirroring a lamp")],
    build=["Rounded square, black, roughness 0.05; no sign."],
)

# ==== pads and keys ========================================================================================================================================
SQ = R_(SIDE, "sides of pads and square keys in five renders and ten photos", 0.08, "RENDERS+REAL")
TOPH = R_(1.46, "tops above the panel; 1.44 +- 0.03 on the real unit", 0.05, "RENDERS+REAL")
SOFT = R_(0.35, "rounded top edge: with this radius the far pad edges fit in five pictures to 0.05 mm", 0.08)
CORNER = R_(0.5, "corners seen from above", 0.15, "TOP+T105+T115")
DOWN = -2.6
BELOW = est(2.6, "the body goes on below the panel; its lower end is hidden", 1.5)
OPS = dict(
    opening_w=T_(OPEN, "opening in the top face", 0.1),
    opening_d=T_(OPEN, "opening in the top face", 0.1),
    opening_corner_r=T_(OPENR, "opening", 0.15),
    gap=T_(0.68, "dark gap all round", 0.1),
    top_edge_r=SOFT,
    side_below_panel=BELOW,
)
PADLIGHT = dict(
    colour="any (RGB)",
    where="whole pad from one LED under its middle: brightest over the middle 10 mm, falling off to the edge and darkest in the corners; the sides and the gap glow too",
    off=PADOFF,
    table="light_states.pad_falloff",
)
PADMOVE = dict(
    kind="press",
    axis="z",
    travel_mm=est(0.5, "a stiff silicone pad on a pressure sensor; no figure is published", 0.4),
    senses="velocity and pressure of every single pad (MAKER)",
)
PADMAT = dict(material="translucent silicone rubber (est)", colour=PADOFF, finish="milky, matt", light=PADLIGHT, motion=PADMOVE)
PLOOK = dict(type="performance_pad", style="pad_rgb", cap_color=PADOFF)
PADTXT = [
    "Off, the pad is plain milky white, by far the lightest thing on the unit.",
    "The top is flat with upright sides and a soft edge; only the light makes it look domed.",
    "No print and no dot on any pad.",
]
PADREF = lambda j, r: seen("pad", (KX(j) - 12, KY(r) - 12, KX(j) + 12, KY(r) + 12), "TOP", "T115", "T90")
P.part(
    "pad",
    "Pad",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=OPS,
    profile=dict(
        kind="solids",
        what="upright square block with a soft top edge; height 0 is the top face of the case, the block goes on below it",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[dict(inset=soft(1.46, 0.35, DOWN), w=SIDE, d=SIDE, r=0.5, colour=PADOFF, glow=0.2)],
    ),
    look=PLOOK,
    detail=PADTXT + ["60 pads are this plain one."],
    refs=PADREF(2, 7)
    + [
        ("T105", "pads close up, lit and unlit"),
        ("T140", "all pads switched off", [900, 300, 2100, 1500]),
        ("MR_KEY", "unlit pads very close"),
        ("BON_PAN", "lit and unlit pads side by side"),
    ],
    build=[
        "Rounded square block, upright sides, 0.35 mm soft top edge.",
        "Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.",
    ],
    unknown=["hardness", "travel", "whether the pads hang together as one rubber sheet inside"],
    **PADMAT,
)
P.part(
    "pad_centre",
    "Middle pad with one cut corner",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=dict(
        OPS,
        cut_leg_w=R_(4.05, "side taken off at the corner", 0.1, "TOP+T115+T105"),
        cut_leg_d=R_(4.05, "the same", 0.1, "TOP+T115+T105"),
        cut_angle_deg=R_(45, "straight cut", 1, "TOP+T115"),
        middle_to_cut=R_(CUT_PAD, "middle of the pad to the cut face", 0.08, "TOP+T115"),
        opening_cut_leg=T_(4.44, "the opening is cut parallel, 0.68 mm outside the pad", 0.15, "T115+T105"),
    ),
    profile=dict(
        kind="solids",
        what="the plain pad with its corner at the front right cut; the others are turned by 90, 180 and 270 degrees",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.1,
        solids=[
            dict(
                xy=cut_square(SIDE / 2, CUT_PAD, 0.5),
                h=round(1.46 - DOWN, 2),
                at=[0, 0, DOWN],
                round=0.35,
                colour=PADOFF,
                glow=0.2,
            )
        ],
    ),
    look=dict(PLOOK, outline_xy=[[0, 0], [20.65, 0], [20.65, 16.6], [16.6, 20.65], [0, 20.65]]),
    detail=PADTXT + ["The cut corners of the four middle pads face each other and leave a black square on its tip."],
    refs=seen("the four middle pads", (108, 107, 160, 159), "TOP", "T115", "T85", "FRONT")
    + [("T105", "cut corners close up"), ("R1", "maker's drawing of the grid")],
    build=[
        "As the plain pad, then cut one corner at 45 degrees, 11.74 mm from the middle.",
        "Turn it so that the cut faces the middle of the field.",
    ],
    same_as="pad, one corner cut",
    **PADMAT,
)
KEYLIGHT = dict(
    legend_colour="any (RGB); white in most pictures",
    where="only the sign or word, through the black paint; the sides stay dark",
    off=f"signs {TRI_OFF}, words {DIM}",
    on=LIT,
)
KEYMOVE = dict(
    kind="press",
    axis="z",
    travel_mm=est(0.5, "the maker calls them tactile-click buttons; no travel is published", 0.3),
    feel="click (MAKER)",
)
KEYTXT = [
    "Black on the top and on all sides; words and signs are left free in the paint and light up.",
    "Off, the thin words are nearly gone (dark grey), arrows stay visible.",
    "Words that work with Shift stand below in smaller letters and light up on their own only when Shift is held (gold, red or green).",
]
KEYMAT = dict(
    material="translucent plastic or silicone, painted black (est)",
    colour=KEY,
    finish="satin black, very fine grain, a little darker and smoother than the case",
    light=KEYLIGHT,
    motion=KEYMOVE,
)
KLOOK = dict(type="button", cap_color=KEY, light=LIT)
P.part(
    "key_square",
    "Square key",
    "button",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=OPS,
    profile=dict(
        kind="solids",
        what="the same block as a pad, painted black",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[dict(inset=soft(1.46, 0.35, DOWN), w=SIDE, d=SIDE, r=0.5, colour=KEY)],
    ),
    look=KLOOK,
    detail=["24 of them: top row 8, left column 8, right column 8. Same size, height and opening as the pads."] + KEYTXT,
    refs=seen("key Mutation", (KX(9) - 12, KY(6) - 12, KX(9) + 12, KY(6) + 12), "TOP", "T115", "T85")
    + seen("keys of the left column", (12, 36, 40, 230), "T90")
    + [
        ("MR_KEY", "key Mutation very close"),
        ("MR_TOP", "keys of the top row"),
        ("BON_COL", "keys of the left column"),
        ("T105", "keys of the right column close up"),
        ("T100", "keys at the rear left corner close up"),
    ],
    build=["Block as the plain pad, black.", "Words and signs as thin emitting shapes level with the top."],
    unknown=["travel", "how the word is made (laser through paint is likely)"],
    **KEYMAT,
)
P.part(
    "key_half",
    "Half key",
    "button",
    dict(w=SQ, d=R_(HALFD, "front to rear, both front rows", 0.08, "RENDERS+REAL"), h=TOPH, corner_r=CORNER),
    dims=dict(
        OPS,
        opening_d=T_(HALFOP, "opening in the top face", 0.1),
        row_pitch=R_(CTL_Y - SEL_Y, "from the row of select keys to the row of control keys", 0.06, "RENDERS+REAL"),
    ),
    profile=dict(
        kind="solids",
        what="the square key, but half as deep",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[dict(inset=soft(1.46, 0.35, DOWN), w=SIDE, d=HALFD, r=0.5, colour=HALF)],
    ),
    look=dict(KLOOK, cap_color=HALF),
    detail=[
        "16 of them in two rows in front of the pads: eight track keys that carry only a light bar, eight control keys with a word and a small second word."
    ]
    + KEYTXT,
    refs=seen("two half keys, one over the other", (KX(7) - 12, 228, KX(7) + 12, 256), "TOP", "T115", "T130", "FRONT")
    + [("MR_ROWS", "both rows very close"), ("T95", "half keys at the front left corner")],
    build=["As the square key, 10.08 mm deep."],
    unknown=["travel"],
    same_as="key_square, half as deep",
    **dict(KEYMAT, colour=HALF),
)
P.part(
    "key_shift",
    "Shift key",
    "button",
    dict(
        w=R_(10.1, "left to right", 0.08, "RENDERS+REAL"),
        d=R_(10.1, "front to rear", 0.08, "RENDERS+REAL"),
        h=TOPH,
        corner_r=CORNER,
    ),
    dims=dict(
        OPS,
        opening_w=T_(11.3, "opening", 0.1),
        opening_d=T_(11.35, "opening", 0.1),
        opening_corner_r=T_(0.7, "opening", 0.2),
        gap=T_(0.6, "dark gap all round", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="the square key at half size",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[dict(inset=soft(1.46, 0.35, DOWN), w=10.1, d=10.1, r=0.5, colour=KEY)],
    ),
    look=KLOOK,
    detail=["One small square key in the rear left corner, in the middle of the place a large one would have."] + KEYTXT[:2],
    refs=seen("Shift key", (14, 12, 38, 36), "TOP", "T115", "T110", "ANGL") + [("T100", "Shift key close up")],
    build=["As the square key, 10.1 mm wide and deep."],
    unknown=["travel"],
    same_as="key_square, smaller",
    **KEYMAT,
)
P.part(
    "key_setup",
    "Setup key, level with the panel",
    "button",
    dict(
        w=R_(10.05, "left to right", 0.08, "RENDERS+REAL"),
        d=R_(10.1, "front to rear", 0.08, "RENDERS+REAL"),
        h=est(0.02, "its top is level with the panel in every angled picture (+- 0.05)", 0.05),
        corner_r=CORNER,
    ),
    dims=dict(
        opening_w=T_(10.87, "opening", 0.1),
        opening_d=T_(10.75, "opening", 0.1),
        opening_corner_r=T_(0.6, "opening", 0.2),
        gap=T_(0.4, "dark gap all round", 0.1),
        top_edge_r=R_(0.2, "softer light line than on the other keys", 0.1, "TOP+T95"),
        side_below_panel=BELOW,
    ),
    profile=dict(
        kind="solids",
        what="small square block that ends level with the panel, so that it is not pressed by mistake",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[dict(inset=soft(0.0, 0.2, DOWN), w=10.05, d=10.1, r=0.5, colour="#353a3d")],
    ),
    look=dict(type="button", cap_color="#353a3d"),
    material="plastic (est)",
    colour="#353a3d",
    finish="satin black, like the case",
    detail=["The only key that is not lit: its word is printed in grey.", "Front left corner; hold it to reach the settings."],
    motion=KEYMOVE,
    refs=seen("Setup key", (14, 232, 38, 254), "TOP", "T115", "T90", "ANGL")
    + [("MT_SETUP", "Setup key low and close: level with the panel"), ("T95", "Setup key close up")],
    build=["Block 10.05 x 10.1 mm, top level with the panel, 0.2 mm soft edge.", "Word printed in grey."],
    unknown=["travel"],
)
P.part(
    "logo_tile",
    "Gloss tile with the maker's sign (a light, not a key)",
    "lens",
    dict(
        w=R_(21.05, "tile", 0.1, "TOP+T115"),
        d=R_(21.05, "tile", 0.1, "TOP+T115"),
        h=est(1.5, "the body below its top is hidden", 1.0),
    ),
    dims=dict(
        opening_w=T_(21.85, "opening", 0.1, "T115+TOP"),
        opening_d=T_(21.5, "opening", 0.1, "T115+TOP"),
        opening_corner_r=T_(0.7, "opening", 0.2, "T115+TOP"),
        top_below_panel=T_(0.3, "the tile lies a little lower than the panel", 0.15, "T85+T110+ANGL"),
        edge_bevel=R_(0.25, "bright bevelled edge", 0.1, "TOP+T115"),
        corner_r=R_(0.3, "tile", 0.2, "TOP"),
        lit_square_w=T_(15.15, "lit sign: rounded square on the real unit; only 13.7 on the render", 0.1, "T115+USED_TOP"),
        lit_square_d=T_(15.10, "the same", 0.1, "T115+USED_TOP"),
        lit_square_corner_r=T_(1.2, "lit sign", 0.15, "T115+TOP"),
    ),
    profile=dict(
        kind="solids",
        what="flat gloss tile; the thin plate on it is the lit square of the sign",
        base="1.5 mm below its top",
        c="photo",
        src="RENDERS+REAL",
        tol=0.12,
        solids=[
            dict(box=[21.05, 21.05, 1.5], r=0.3, bevel=0.25, colour=TILE),
            dict(box=[15.15, 15.10, 0.01], r=1.2, at=[0.1, 0.05, 1.5], colour="#dfe6ec", glow=0.8),
        ],
    ),
    look=dict(type="lamp", style="square", color="#dfe6ec"),
    material="clear or smoked plastic (est)",
    colour=TILE,
    finish="high gloss, bright line on the bevelled edge",
    printed=["the maker's sign inside the lit square: leave blank"],
    detail=[
        "Gloss black: beside the square it is as dark as the keys when nothing bright stands behind it (USED_CME, USED_TOP); in a white light tent it mirrors the walls and looks #3b3b40.",
        "The square of the sign stays white-grey when the light is off.",
        "On the maker's render the square is only 13.7 mm wide; all real units show 15.1 mm.",
    ],
    light=dict(
        legend_colour="any (RGB), white in most pictures",
        where="the square of the sign shines through the tile",
        off="the sign stays visible as light grey (#bcc6cf)",
        number="CC 99",
    ),
    refs=seen("tile with the sign", (229, 11, 255, 37), "TOP", "T115", "T85", "REARUP")
    + [
        ("T140", "tile switched off"),
        ("USED_CME", "tile switched off, black, with its bright bevelled edge", [930, 350, 1110, 510]),
        ("USED_TOP", "tile switched off, straight from above", [770, 920, 860, 1040]),
        ("BON_SEQ", "tile at the rear right corner"),
    ],
    build=[
        "Square plate 21.05 mm, top 0.3 mm below the panel, 0.25 mm bevel, roughness 0.05.",
        "Lit square 15.15 x 15.1 mm with 1.2 mm corners; no sign.",
    ],
    unknown=["thickness", "whether the sign is printed behind the tile"],
)

# ==== sockets ================================================================================================================================================
wall = lambda shows, x0, l0, x1, l1, *k: [(q, shows, crop(q, x0, 0, x1, 0, lev(l0), lev(l1), pad=14)) for q in k]
tube = lambda w, h, t_, a, b, **kw: [
    dict(
        xy=rrect(w, h, h / 2 - 0.01, n=8),
        holes=[rrect(w - 2 * t_, h - 2 * t_, h / 2 - t_ - 0.01, n=8)],
        h=round(b - a, 2),
        at=[0, 0, a],
        **kw,
    )
]
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=tp(8.34, "USBC", "standard mouth; the opening in the wall reads 8.9"),
        hgt=tp(2.56, "USBC", "standard mouth; the opening in the wall reads 3.07"),
        recess=est(1.0, "mouth behind the wall: the shell shows as a second outline inside the opening", 0.5),
    ),
    dims=dict(
        shell_outside_w=tp(8.94, "USBC_GCT", "usual socket"),
        shell_outside_h=tp(3.16, "USBC_GCT", "usual socket"),
        shell_t=tp(0.3, "USBC_GCT", "usual socket"),
        tongue_w=R_(6.1, "x 238.95 to 245.05", 0.15, "REAR+T125"),
        tongue_h=R_(0.7, "light line in the middle", 0.1, "REAR+T125"),
        tongue_behind_wall=R_(1.9, "shifts between two solved renders; the real photos agree within 1 mm", 0.4, "REAR+REARUP"),
    ),
    profile=dict(
        kind="solids",
        what="metal shell, black tongue, dark bottom; height 0 is the mouth, the socket goes in from there",
        base="mouth of the socket",
        c="3p",
        src="USBC+USBC_GCT+REAR",
        tol=0.2,
        solids=tube(8.84, 3.0, 0.24, -6, 0, colour="#8d9093", metal=True)
        + [
            dict(xy=rrect(8.6, 2.8, 1.38, n=8), h=0.3, at=[0, 0, -6.1], colour="#0b0b0c"),
            dict(box=[6.1, 0.7, 5.1], r=0.1, at=[0, 0, -6], colour="#2a2a2d"),
        ]
        + [
            dict(box=[0.25, 0.05, 4.6], at=[x, s * 0.36, -5.7], colour="#c9a56a", metal=True)
            for s in (-1, 1)
            for x in (-2.75, -1.75, -1.25, -0.75, -0.25, 0.25, 0.75, 1.25, 1.75, 2.75)
        ],
    ),
    look=dict(type="socket", style="usb_c"),
    material="metal shell, black plastic tongue",
    colour="#2a2a2d",
    finish="dark; the edge of the shell and the contacts catch the light",
    standard="usb_c_receptacle",
    detail=[
        "Full round ends; the rim of the opening is a soft light line below.",
        "On the real unit the tongue shows as a light grey bar with contacts; the maker's render also shows a bent metal tab about 1.9 mm wide at the lower side of the shell.",
        "No metal plate or screw round it.",
    ],
    refs=wall("USB-C socket and its sign", 229, -8.5, 248, -4, "REAR", "T125", "T110", "REARUP")
    + [("G11", "named in the guide (17)")],
    build=[
        "Opening 8.9 x 3.07 mm with round ends in the wall.",
        "Shell as a flat tube with round ends 1 mm behind the wall, tongue 6.1 x 0.7 mm.",
    ],
    unknown=["maker of the socket", "exact recess"],
)
P.part(
    "midi_jack",
    "MIDI socket, 3.5 mm TRS",
    "socket",
    dict(
        dia=T_(4.1, "hole in the wall", 0.1, "T125+T110"),
        recess=T_(2.0, "face of the socket behind the outside of the wall: 1.85 to 2.1 in three photos", 0.3, "T125+T135+T110"),
    ),
    dims=dict(
        bore_dia=tp(3.58, "JACK35", "usual socket"),
        ring_dia=T_(3.7, "bright ring at the edge of the bore", 0.15, "T125+T110"),
        nose_dia=est(6.0, "plain nose of a usual socket, hidden behind the wall", 1.0),
        bore_depth=est(12, "open to the eye: black", 3),
    ),
    profile=dict(
        kind="solids",
        what="plain black nose behind the wall with a bright ring round its bore; height 0 is its face",
        base="face of the socket",
        c="photo",
        src="T125+T110",
        tol=0.2,
        solids=[
            dict(rz=[[1.85, -10], [3.0, -10], [3.0, 0], [1.95, 0], [1.8, -0.15], [1.85, -10]], colour="#1b1c1e"),
            dict(
                rz=[[1.8, -0.2], [1.93, -0.02], [1.99, 0.02], [1.99, -0.05], [1.86, -0.25], [1.8, -0.2]],
                colour="#b9bcc0",
                metal=True,
            ),
            dict(cyl=[3.7, 0.3], at=[0, 0, -10.2], colour="#050506"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic nose, metal ring at the bore (est)",
    colour="#1b1c1e",
    finish="dark, one thin bright ring",
    standard="jack_3_5_plain_samesky_sj1_353",
    detail=[
        "Three alike: Out 2, Out 1 and In, seen from behind from left to right.",
        "No nut and no metal plate; the wall has a plain round hole with a nearly sharp edge.",
    ],
    refs=wall("three MIDI sockets with their words", 8, -9, 46, -1.5, "REAR", "T125", "T110", "REARUP")
    + [("G11", "named in the guide (18)"), ("DC_REAR", "rear wall straight on")],
    build=["Hole 4.1 mm in the wall.", "Nose 2 mm behind it, bore 3.6 mm, thin bright ring."],
    unknown=["maker of the socket"],
)
P.part(
    "lock_slot",
    "Kensington lock slot",
    "socket",
    dict(
        w=T_(7.1, "left to right", 0.1, "T110+DC_LEFT+ANGL"),
        hgt=T_(3.1, "height", 0.1, "T110+DC_LEFT+ANGL"),
        recess=est(2.5, "a flat dark floor shows behind the slot, its depth does not", 1),
    ),
    dims=dict(corner_r=T_(0.6, "four corners", 0.2, "T110+ANGL"), standard_w=tp(7.0, "KSLOT"), standard_h=tp(3.0, "KSLOT")),
    profile=dict(
        kind="solids",
        what="dark floor behind the slot; the slot itself is cut into the case",
        base="wall",
        c="photo",
        src="T110+ANGL",
        tol=0.15,
        solids=[dict(box=[8.6, 4.6, 0.4], r=0.3, at=[0, 0, -3.0], colour="#151517")],
    ),
    look=dict(type="socket", style="kensington"),
    material="hole in the case, dark floor behind it",
    colour="#151517",
    finish="matt",
    standard="kensington_slot",
    detail=[
        "Rounded rectangle with a nearly sharp edge; no metal is to be seen.",
        "The maker names it a MiniSaver slot; it has the standard size.",
    ],
    refs=[
        (k, "lock slot and its sign on the left wall", crop(k, 0, 18, 0, 33, lev(-9), lev(-3), pad=14))
        for k in ("ANGL", "T110", "T90")
    ]
    + [("T100", "left wall close up"), ("DC_LEFT", "slot and padlock straight on", [276, 636, 436, 706])],
    build=["Cut 7.1 x 3.1 mm with 0.6 mm corners through the wall; dark floor behind it."],
    unknown=["depth", "metal plate behind it"],
)

# ==== placement ===============================================================================================================================================
P.place("case_shell", "case", 134, 134, E_(BASE, "lower rim of the upper shell at the seam", 0.1))
P.place("case_bottom", "bottom", 134, 134, FOOT, parent="case")
P.place(
    "rubber_foot", "foot", B_(134, "middle of the underside", 0.1), B_(134, "middle of the underside", 0.1), 0, parent="bottom"
)
P.place(
    "gloss_field",
    "bottom.gloss_field",
    B_(134, "middle of the underside", 0.1),
    B_(134.2, "middle of the underside", 0.1),
    est(UNDER_Z + 0.3, "floor of the sunk field", 0.5),
    parent="bottom",
    face="bottom",
)
PADCOL = json.load(open(f"{RAW}/work/pad-colours.json"))  # colours of the pads on the maker's picture TOP
for r in range(1, 9):
    for j in range(1, 9):
        n = 10 * (9 - r) + j
        c = CENTRE.get((j, r))
        P.put(
            "pad" if c is None else "pad_centre",
            f"pad.{n}",
            (gx(j), gy(r)),
            "pads",
            f"Pad, row {9 - r} from the player, column {j}",
            midi_note=n,
            photo_color=PADCOL[r - 1][j - 1],
            scene="colour on the maker's picture TOP; off it is " + PADOFF,
            **({} if c is None else dict(rot_deg=c)),
        )
TOPROW = (
    ("left", "Left", dict(cap_icon="arrow_left"), "moves the view left; in Note mode down a semitone"),
    ("right", "Right", dict(cap_icon="arrow_right"), "moves the view right; in Note mode up a semitone"),
    ("session", "Session", {}, "Session mode: pads start clips"),
    ("note", "Note", {}, "Note mode: pads play notes, scales or drums"),
    ("chord", "Chord", {}, "Chord mode"),
    ("custom", "Custom", {}, "eight custom modes, chosen with the track keys"),
    ("sequencer", "Sequencer", {}, "step sequencer, 4 tracks of 32 steps; with Shift its settings"),
    ("projects", "Projects", dict(sublabel="Save"), "saved sequencer projects; with Shift: save"),
)
for j, (id, n, kw, does) in enumerate(TOPROW, 1):
    P.put(
        "key_square",
        id,
        (gx(j), gy(0)),
        "top row",
        n + " key",
        cc=90 + j,
        does=does,
        manual_ref="G11",
        **(kw if "cap_icon" in kw else dict(kw, cap_text=n)),
    )
LEFTCOL = (
    ("up", "Up", dict(cap_icon="arrow_up"), "moves the view up; in Note mode an octave up"),
    ("down", "Down", dict(cap_icon="arrow_down"), "moves the view down; in Note mode an octave down"),
    ("clear", "Clear", {}, "hold it and press a clip, step or pattern: deletes it"),
    (
        "duplicate",
        "Duplicate",
        dict(sublabel="Double"),
        "copies a clip, step or pattern; with Shift: doubles the length of a clip",
    ),
    (
        "quantise",
        "Quantise",
        dict(sublabel="Record Quantise"),
        "snaps the notes of a clip to the grid; with Shift: Record Quantise on (green) or off (red)",
    ),
    ("fixed_length", "Fixed Length", {}, "length of new clips in bars, set with the track keys; white = off, blue = on"),
    ("play", "Play", dict(cap_icon="play"), "starts and stops"),
    ("record", "Record", dict(cap_icon="record", sublabel="Capture MIDI"), "session record; with Shift: Capture MIDI"),
)
for r, (id, n, kw, does) in enumerate(LEFTCOL, 1):
    P.put(
        "key_square",
        id,
        (gx(0), gy(r)),
        "left column",
        n + " key",
        cc=90 - 10 * r,
        does=does,
        manual_ref="G11",
        **(kw if "cap_icon" in kw else dict(kw, cap_text=n)),
    )
RIGHTCOL = (
    ("Patterns", "pattern view: 8 patterns for each track"),
    ("Steps", "step view: 32 steps on the upper half of the grid"),
    ("Pattern Settings", "how the steps of a pattern are played"),
    ("Velocity", "velocity of each step"),
    ("Probability", "chance that a step plays, 8 levels"),
    ("Mutation", "chance that a step changes, 8 levels"),
    ("Micro Step", "six places inside one step"),
    ("Print to Clip", "writes the pattern into a clip of Ableton Live"),
)
for r, (n, does) in enumerate(RIGHTCOL, 1):
    P.put(
        "key_square",
        "scene." + n.lower().replace(" ", "_"),
        (gx(9), gy(r)),
        "right column",
        f"Scene key {r}, {n}",
        cc=99 - 10 * r,
        does=f"starts the row of clips beside it; in the sequencer: {does}",
        manual_ref="G11",
        sublabel=n,
        cap_icon="chevron_right",
    )
for j in range(1, 9):
    P.put(
        "key_half",
        f"track.{j}",
        (gx(j), R_(SEL_Y, "middle of the row", 0.06, "RENDERS+REAL")),
        "track keys",
        f"Track select key {j}",
        cc=100 + j,
        does=f"selects track {j}; in a control view it arms, mutes, solos or stops that track",
        manual_ref="G11",
        cap_icon="bar",
    )
CONTROLS = (
    ("Record Arm", "Undo", "track keys arm tracks; with Shift: undo"),
    ("Mute", "Redo", "track keys mute tracks; with Shift: redo"),
    ("Solo", "Click", "track keys solo tracks; with Shift: metronome"),
    ("Volume", None, "the pads become eight upright volume faders"),
    ("Pan", None, "the pads become eight level pan faders"),
    ("Sends", "Tap", "the pads become eight send faders; with Shift: tap tempo"),
    ("Device", "Tempo", "the pads become eight macro faders; with Shift: tempo view"),
    ("Stop Clip", "Swing", "track keys stop clips; with Shift: swing view"),
)
for j, (n, s, does) in enumerate(CONTROLS, 1):
    P.put(
        "key_half",
        n.lower().replace(" ", "_"),
        (gx(j), R_(CTL_Y, "middle of the row", 0.06, "RENDERS+REAL")),
        "track control keys",
        n + " key",
        cc=j,
        does=does,
        manual_ref="G11",
        cap_text=n,
        **(dict(sublabel=s) if s else {}),
    )
P.put(
    "key_shift",
    "shift",
    (R_(SHIFT[0], "middle", 0.06, "RENDERS+REAL"), R_(SHIFT[1], "middle", 0.06, "RENDERS+REAL")),
    "top row",
    "Shift key",
    cc=90,
    cap_text="Shift",
    does="held down it calls the small words on the keys: gold = ready, red or green = switched off or on",
    manual_ref="G13",
)
P.put(
    "key_setup",
    "setup",
    (R_(SETUP[0], "middle", 0.06, "RENDERS+REAL"), R_(SETUP[1], "middle", 0.08, "RENDERS+REAL")),
    "left column",
    "Setup key",
    cap_text="Setup",
    does="held down: settings for lights, velocity, aftertouch, MIDI and faders; no light, sends no number",
    manual_ref="G11",
)
P.put(
    "logo_tile",
    "logo",
    (R_(LOGO[0], "middle", 0.06, "RENDERS+REAL"), R_(LOGO[1], "middle", 0.08, "RENDERS+REAL")),
    "sign",
    "Light behind the maker's sign",
    z_base=T_(lev(-0.3), "top of the tile", 0.15, "T85+T110+ANGL") - 1.5,
    cc=99,
    does="a light only; answers to CC 99",
    manual_ref="R9",
)
P.put(
    "usb_c",
    "usb",
    (R_(USB_X, "middle of the opening", 0.1, "REAR+T125"), R_(USB_Z, "level -6.35 against the top face", 0.15, "REAR+T125")),
    "rear",
    "USB-C socket",
    face="rear",
    face_y=1.15,
    manual_ref="G11",
)
for x, id, n in zip(JACKS, ("midi_out2", "midi_out1", "midi_in"), ("MIDI Out 2 / Thru", "MIDI Out 1", "MIDI In")):
    P.put(
        "midi_jack",
        id,
        (R_(x, "middle of the hole", 0.1, "REAR+T125"), R_(JACK_Z, "level -6.6 against the top face", 0.15, "REAR+T125")),
        "rear",
        n,
        face="rear",
        face_y=2.15,
        group_label="MIDI",
        label=dict(midi_out2="Out 2", midi_out1="Out 1", midi_in="In")[id],
        manual_ref="G11",
    )
P.put(
    "lock_slot",
    "lock",
    (
        T_(SLOT_Y, "middle of the slot: 24.24 on the render, 24.20 in T110, 23.96 in DC_LEFT", 0.15, "T110+DC_LEFT+ANGL"),
        T_(SLOT_Z, "level -5.95 against the top face", 0.1, "T110+ANGL"),
    ),
    "left",
    "Kensington lock slot",
    face="left",
    manual_ref="MAKER",
)


# ==== printing: top ============================================================================================================================================
def word(text, x0, y0, x1, y1, src="RENDERS", face="top", **kw):
    P.text(
        text,
        Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, "photo", 0.05, text),
        face=face,
        **kw,
    )


FONT = dict(weight="Medium", light=True)
BIG, SMALL = dict(cap_mm=2.03, color=LIT, color_off=DIM, **FONT), dict(
    cap_mm=1.73, color=LIT, color_off=DIM, shift_word=True, **FONT
)
for on, text, *r in (
    ("session", "Session", 93.29, 23.07, 102.46, 25.15),
    ("note", "Note", 118.91, 23.10, 125.06, 25.15),
    ("chord", "Chord", 142.15, 22.98, 149.75, 25.15),
    ("custom", "Custom", 165.20, 23.08, 174.73, 25.15),
    ("sequencer", "Sequencer", 187.44, 23.07, 200.65, 25.77),
    ("projects", "Projects", 213.21, 23.10, 223.04, 25.78),
    ("clear", "Clear", 22.60, 95.14, 29.08, 97.29),
    ("duplicate", "Duplicate", 19.97, 119.19, 31.77, 122.11),
    ("quantise", "Quantise", 20.25, 143.32, 31.43, 145.40),
    ("fixed_length", "Fixed Length", 17.73, 167.27, 33.97, 170.05),
    ("record_arm", "Record Arm", 42.53, 245.90, 57.27, 248.05),
    ("mute", "Mute", 70.77, 246.02, 77.17, 248.07),
    ("solo", "Solo", 95.29, 245.90, 100.59, 248.08),
    ("volume", "Volume", 117.28, 245.90, 126.59, 248.05),
    ("pan", "Pan", 143.90, 246.02, 148.13, 248.03),
    ("sends", "Sends", 166.33, 245.90, 173.72, 248.07),
    ("device", "Device", 189.94, 246.02, 198.25, 248.03),
    ("stop_clip", "Stop Clip", 212.32, 245.88, 223.85, 248.65),
    ("shift", "Shift", 23.45, 23.15, 28.18, 25.05),
):
    word(text, *r, on=on, **BIG)
for on, text, *r in (
    ("projects", "Save", 215.64, 30.22, 220.51, 31.98),
    ("duplicate", "Double", 22.02, 126.36, 29.70, 128.19),
    ("quantise", "Record Quantise", 16.95, 150.38, 34.82, 152.23),
    ("record", "Capture MIDI", 18.58, 222.59, 33.02, 224.99),
    ("record_arm", "Undo", 47.12, 249.65, 52.73, 251.52),
    ("mute", "Redo", 71.27, 249.65, 76.65, 251.50),
    ("solo", "Click", 95.56, 249.67, 100.29, 251.52),
    ("sends", "Tap", 168.13, 249.75, 171.83, 252.15),
    ("device", "Tempo", 190.39, 249.73, 197.64, 252.15),
    ("stop_clip", "Swing", 214.93, 249.70, 221.20, 252.03),
):
    word(text, *r, on=on, **SMALL)
for on, text, *r in (
    ("patterns", "Patterns", 237.75, 54.30, 246.55, 56.05),
    ("steps", "Steps", 239.18, 78.30, 245.05, 80.72),
    ("pattern_settings", "Pattern Settings", 234.12, 102.34, 250.20, 104.67),
    ("velocity", "Velocity", 237.73, 126.34, 246.18, 128.73),
    ("probability", "Probability", 236.45, 150.38, 247.85, 152.76),
    ("mutation", "Mutation", 237.35, 174.50, 246.88, 176.25),
    ("micro_step", "Micro Step", 236.35, 198.52, 247.93, 200.92),
    ("print_to_clip", "Print to Clip", 235.77, 222.51, 248.55, 224.97),
):
    word(text, *r, on="scene." + on, **dict(SMALL, shift_word=False))
word(
    "Setup",
    22.43,
    240.95,
    29.25,
    243.65,
    level=0.01,
    cap_mm=2.03,
    color=SETUPINK,
    weight="Medium",
    light=False,
    ink="printed, not lit",
)


def solid3(*p):  # a filled triangle for the kit: one thick closed line inside its corners
    (ax, ay), (bx, by), (cx, cy) = p
    a, b, c = math.hypot(bx - cx, by - cy), math.hypot(ax - cx, ay - cy), math.hypot(ax - bx, ay - by)
    ix, iy = (a * ax + b * bx + c * cx) / (a + b + c), (a * ay + b * by + c * cy) / (a + b + c)
    r = abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) / (a + b + c)
    q = [[round(ix + 0.5 * (x - ix), 3), round(iy + 0.5 * (y - iy), 3)] for x, y in p]
    return q + q[:2], round(r, 2)


SIGN = dict(color=LIT, color_off=TRI_OFF, light=True)
for on, p in dict(
    left=((47.55, 24.36), (52.20, 21.82), (52.20, 26.90)),
    right=((76.14, 24.37), (71.52, 21.88), (71.52, 26.87)),
    up=((25.83, 46.20), (23.35, 50.73), (28.30, 50.73)),
    down=((25.83, 74.72), (23.35, 70.09), (28.30, 70.09)),
).items():
    q, wide = solid3(*p)
    P.print(
        "printed_path",
        [min(a for a, _ in p), min(b for _, b in p), max(a for a, _ in p), max(b for _, b in p)],
        "RENDERS",
        points=q,
        line_mm=wide,
        corners="sharp",
        icon="filled triangle",
        triangle=[list(v) for v in p],
        on=on,
        **SIGN,
    )
P.print(
    "printed_path",
    [23.50, 190.24, 28.12, 195.12],
    "RENDERS",
    points=[[23.67, 190.52], [27.80, 192.68], [23.67, 194.84], [23.67, 190.52]],
    line_mm=0.33,
    corners="sharp",
    icon="play: outline of a triangle, tip to the right",
    on="play",
    **dict(SIGN, color="#10e77f", color_note="green in the maker's picture; white when ready"),
)
P.print(
    "printed_arc",
    [23.18, 214.06, 28.47, 219.36],
    "RENDERS",
    centre=[25.82, 216.71],
    r_outer=2.65,
    arcs=[dict(a0=0, a1=360, w0=0.30, w1=0.30)],
    icon="record: thin ring",
    on="record",
    **SIGN,
)
for (n, _), y in zip(RIGHTCOL, (45.90, 69.95, 94.01, 118.04, 142.08, 166.13, 190.17, 214.21)):
    P.print(
        "printed_path",
        [240.17, y, 244.10, y + 4.97],
        "RENDERS",
        points=[[240.27, round(y + 0.18, 2)], [243.66, round(y + 2.485, 2)], [240.27, round(y + 4.79, 2)]],
        line_mm=0.53,
        ends="flat",
        corners="sharp",
        icon="open arrow head, tip to the right",
        on="scene." + n.lower().replace(" ", "_"),
        **SIGN,
    )
for j, x in enumerate((45.35, 69.39, 93.41, 117.44, 141.46, 165.50, 189.50, 213.54), 1):
    P.print(
        "printed_fill",
        [x, 235.02, round(x + 9.07, 2), 235.87],
        "RENDERS",
        corner_r=0.42,
        icon="bar with round ends",
        on=f"track.{j}",
        **SIGN,
    )
P.print(
    "printed_dots",
    [121.40, 250.0, 122.54, 251.14],
    "RENDERS",
    points=[[121.97, 250.57]],
    dot_mm=1.14,
    icon="one dot: Volume",
    on="volume",
    **SIGN,
)
P.print(
    "printed_dots",
    [144.33, 250.0, 147.68, 251.14],
    "RENDERS",
    points=[[144.90, 250.57], [147.11, 250.57]],
    dot_mm=1.14,
    icon="two dots: Pan",
    on="pan",
    **SIGN,
)
P.brand(
    [234.62, 16.95, 249.78, 32.05], "T115", "maker's sign: a dark figure on the lit square of the tile: leave blank", level=-0.3
)

# ==== printing: rear and left wall ===============================================================================================================================
wz = lambda l0, l1: (min(lev(l0), lev(l1)), max(lev(l0), lev(l1)))


def rear(text, x0, l0, x1, l1, **kw):
    z0, z1 = wz(l0, l1)
    word(text, x0, z0, x1, z1, "REAR+T125", face="rear", color=REARINK, weight="Medium", **kw)


P.brand(
    [110.3, lev(-8.58), 157.6, lev(-3.38)],
    "T125+PRESS",
    "maker's name in white letters, x 110.3 to 157.6, level -3.38 to -8.58: 5.13 and 5.25 mm high on two real units, 4.8 on the render: leave blank",
    face="rear",
)
rear("MIDI", 38.1, -4.93, 43.5, -6.67)
rear("Out 2", 30.0, -2.0, 35.5, -3.67)
rear("Out 1", 20.3, -2.0, 25.4, -3.67)
rear("In", 11.9, -2.0, 13.6, -3.67)
USB = dict(face="rear", color=REARINK, icon="USB sign")
uz = lambda l: lev(l)  # seen from behind the arrow points to the right, away from the socket: x falls toward the tip
P.print(
    "printed_line",
    [232.0, uz(-6.42), 235.4, uz(-6.08)],
    "REAR+T125",
    points=[[235.4, uz(-6.25)], [232.0, uz(-6.25)]],
    line_mm=0.33,
    **USB,
)
P.print("printed_dots", [234.95, uz(-6.83), 236.1, uz(-5.67)], "REAR+T125", points=[[235.5, uz(-6.25)]], dot_mm=1.15, **USB)
q, wide = solid3((231.0, uz(-6.25)), (232.15, uz(-5.6)), (232.15, uz(-6.9)))
P.print("printed_path", [231.0, uz(-6.9), 232.15, uz(-5.6)], "REAR+T125", points=q, line_mm=wide, **USB)
P.print(
    "printed_path",
    [233.2, uz(-6.25), 234.9, uz(-5.2)],
    "REAR+T125",
    points=[[234.8, uz(-6.25)], [234.2, uz(-5.6)], [233.6, uz(-5.4)], [233.3, uz(-5.4)]],
    line_mm=0.33,
    **USB,
)
P.print("printed_dots", [232.85, uz(-5.75), 233.6, uz(-5.05)], "REAR+T125", points=[[233.2, uz(-5.4)]], dot_mm=0.72, **USB)
P.print(
    "printed_path",
    [232.6, uz(-7.45), 234.2, uz(-6.25)],
    "REAR+T125",
    points=[[234.1, uz(-6.25)], [233.5, uz(-6.95)], [232.9, uz(-7.1)]],
    line_mm=0.33,
    **USB,
)
P.print("printed_fill", [232.45, uz(-7.45), 233.15, uz(-6.75)], "REAR+T125", corner_r=0.05, **USB)
LK = dict(
    face="left",
    color=REARINK,
    icon="padlock",
    note="the original has a K in its body, the sign of the lock maker: draw a plain padlock",
)
P.print("printed_fill", [29.28, lev(-7.1), 31.08, lev(-5.55)], "T110+DC_LEFT", corner_r=0.12, **LK)
P.print(
    "printed_path",
    [29.55, lev(-5.55), 30.81, lev(-4.6)],
    "T110+DC_LEFT",
    points=[[30.63, lev(-5.5)], [30.63, lev(-5.23)]]
    + [
        [round(30.18 + 0.45 * math.cos(math.radians(a)), 3), round(lev(-5.23) + 0.45 * math.sin(math.radians(a)), 3)]
        for a in range(15, 180, 15)
    ]
    + [[29.73, lev(-5.23)], [29.73, lev(-5.5)]],
    line_mm=0.36,
    **LK,
)

# ==== printing: underside ==========================================================================================================================================
U = []


def under(text, u0, v0, u1, v1, kind="printed_text", **kw):
    U.append(
        {
            k: v
            for k, v in dict(
                kind=kind,
                text=text,
                rect=rnd([268 - u1, v0, 268 - u0, v1], 2),
                seen_from_below=[u0, v0, u1, v1],
                src="BOTTOM+T120",
                **kw,
            ).items()
            if v is not None
        }
    )


def mark(what, *r, **kw):
    under(None, *r, kind="brand_mark", what=what, note="approval or maker mark: leave blank", **kw)


mark("maker's sign, matt in the gloss square", 106.3, 106.5, 161.7, 161.9, corner_r=4.4)
mark("product name, one line", 103.4, 168.0, 164.5, 172.6)
for a in (
    ("Designed in England", 125.7, 178.35, 142.1, 179.65),
    ("Made in China", 128.4, 180.85, 139.4, 182.1),
    ("中国制造", 129.4, 183.15, 138.5, 185.2),
    ("Manufacturer / Fabricant / 生产商 / 제조자", 89.7, 220.9, 123.4, 222.2),
    ("Focusrite Audio Engineering Ltd. Windsor House,", 89.7, 222.95, 127.9, 224.3),
    ("Turnpike Road, High Wycombe, HP12 3FX, UK", 89.7, 225.0, 125.4, 226.3),
    ("This Class B digital apparatus complies with Canadian ICES-003", 129.5, 220.7, 178.3, 222.0),
    ("Cet appareil numérique de la classe B est conforme à la norme", 129.5, 222.75, 177.7, 224.1),
    ("NMB-003 du Canada.", 129.5, 224.8, 146.0, 226.1),
    ("UL 62368-1", 131.0, 230.9, 138.7, 232.0),
    ("140798", 131.0, 232.9, 135.6, 233.9),
    ("Launchpad", 152.3, 231.2, 160.6, 232.6),
    ("Pro MK3", 152.4, 233.2, 158.9, 234.4),
    ("적합인증번호:", 168.7, 230.7, 181.0, 232.3),
    ("R-R-FAE-NOVLPD13", 168.6, 233.4, 184.3, 234.7),
):
    under(*a)
for a in (
    ("RCM mark", 84.2, 230.2, 92.4, 236.2),
    ("CE mark", 94.6, 229.8, 102.4, 236.2),
    ("crossed-out bin", 105.2, 229.8, 110.4, 236.4),
    ("EAC mark", 113.3, 230.2, 119.5, 236.2),
    ("cNus recognised component mark", 122.4, 230.2, 130.6, 236.2),
    ("FCC mark", 141.3, 229.8, 150.9, 236.2),
    ("KC mark", 162.7, 229.3, 167.3, 236.3),
):
    mark(*a)
for a in (
    ("square dot code, 9.2 x 9.2 mm", 129.35, 36.5, 138.55, 45.7),
    ("long number of letters and figures, different on every unit: make one up", 122.4, 47.3, 144.9, 49.2),
    ("date as month/year", 129.2, 50.6, 138.5, 52.6),
):
    under(
        None,
        *a[1:],
        kind="laser_mark",
        what=a[0],
        color="#b3a595",
        src_note="T120 and U_BOT only: real units, not on the render",
        finish="light warm grey, matt",
    )
P.extra["bottom_panel"] = dict(
    note="seen_from_below = mm from the left and the upper edge of the underside as you look at it with the words upright. rect = the same place in the coordinates of the top (x from the player's left, y from the rear edge), taken with the rear edge at the top of the words. This way round is proved: the recess below the USB socket shows at the upper left on two real units (T120, USED_BOT), and on the sister unit one picture shows the rear wall and the words together (SISTER)",
    ink="gloss black on the matt dark plate: visible by its shine",
    capitals_mm=1.3,
    shift_on_the_real_unit="within 0.6 mm of these places",
    prints=U,
)

# ==== more data =======================================================================================================================================================
P.extra["regular_layout"] = dict(
    columns_x=rnd([KX(j) for j in range(10)], 2),
    rows_y=rnd([KY(r) for r in range(9)], 2),
    track_keys_y=SEL_Y,
    control_keys_y=CTL_Y,
    pitch_mm=[PX_, PY],
    note="column 0 = left keys, 1 to 8 = pads, 9 = right keys; row 0 = top keys, 1 to 8 = pads. The small Shift key sits in the middle of the place column 0, row 0, the tile with the sign in column 9, row 0. Setup stands alone at the front left",
    pads_with_cut_corner=[f"pad.{10 * (9 - r) + j}" for j, r in CENTRE],
)
P.extra["light_states"] = dict(
    off=dict(pads=PADOFF, words=DIM, arrows=TRI_OFF, setup=SETUPINK, sign="#bcc6cf", src="T140+T115+BON_OFF"),
    pad_falloff=dict(
        src="T115 (camera made for a lit unit in a bright room)",
        distance_from_the_middle_mm=[0, 5, 7.5, 8.5, 9.5, 11.5, "corner"],
        blue=["#7cfff7", "#7cfff7", "#6ff8ff", "#63d9fe", "#59bcfd", "#4897da", "#3f82b4"],
        green=["#ffffff", "#ffffff", "#cdfffb", None, "#a6ffd0", "#79e4a1", "#62b780"],
        white=["#ffffff", "#ffffff", "#ffffff", "#ffffff", None, "#bcf2fb", "#8ec1c9"],
        note="the camera burns out the middle; the real light is stronger there",
    ),
    maker_picture=dict(src="TOP", note="photo_color of every pad: flat, pale colours chosen for the picture"),
    keys_lit=dict(words=LIT, render="#cee7fd"),
    modes="the chosen mode key is pale green, the others white (G12)",
    shift_held="keys with a second word: gold = can be used, red = off, green = on (G13)",
    flashing="two colours, half a beat each (R11)",
    pulsing="dark to full and back in two beats (R11)",
    brightness="8 levels (G52)",
    idle="after 5 minutes without use a light show starts, if it is switched on (G52)",
    session="pad of a loaded clip in the colour of the clip; pulsing green = playing, pulsing red = recording",
    arrows="white when the view can move that way",
)
P.extra["lettering"] = dict(
    style="plain geometric sans with round o and e, medium weight, even strokes; looks like Avenir",
    capital_large_mm=R_(2.03, "main words on the keys and Setup", 0.05, "RENDERS+REAL"),
    capital_small_mm=R_(1.73, "second words and all words of the right column", 0.05, "RENDERS+REAL"),
    stroke_mm=R_(0.3, "upright strokes", 0.06, "RENDERS+T115"),
    note="every word stands in the middle of its key within 0.05 mm on the render. On the real unit words sit up to 0.2 mm (one 0.6 mm) off, each key a little differently",
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key; color is lit, color_off is the look with the light off; cap_mm = height of a capital'
)
P.check("Width of the real unit, scale from the words and the pitch", 267.94, 268, "MAKER", 0.5)
P.check("Depth of the real unit, the same scale", 268.10, 268, "MAKER", 0.5)
P.check("Height with keys (the maker rounds)", 17.59, 18, "MAKER", 3)
P.check("Pitch of the columns: real unit against render", 24.029, PX_, "RENDERS+REAL", 0.2)
P.check("Pitch of the rows: real unit against render", 24.008, PY, "RENDERS+REAL", 0.2)
P.check("Height of the keys: real unit against render", 1.440, 1.458, "RENDERS+REAL", 2)
P.check("Lights: pads, lit keys and the sign", 64 + 41 + 1, 106, "MAKER", 0)
P.check("Buttons: 41 lit keys and Setup", 42, 42, "MAKER", 0)
P.check("Lock slot width against the standard", 7.1, 7.0, "KSLOT", 3)

# ==== gaps, brief, what the controls do =================================================================================================================================
P.gaps = [
    "Inside: no picture of an opened unit was found, nor a service manual, exploded view or spare parts. Thickness of the top (2.0), depth of the seam, how far pads and keys reach below the panel, ribs, screws, boards, sensors and light guides are estimates or not known. No screw is to be seen anywhere: if there are any, they lie under the orange rubber.",
    "Right side: no straight picture (view: right); it shows at an angle in ANGR and T85 and is plain.",
    "Height above the desk: the renders and T125 give 16.13 mm for the top face, the press photo of another unit 16.3 to 16.4 (its rubber stands 0.1 to 0.15 mm further out); the maker publishes 18 mm in all, this packet has 17.59. If one number is to be changed, make the rubber up to 0.3 mm thicker.",
    "Underside: how high the field inside the rubber lies above the desk is in no picture (taken 1.05 mm, level with the ledge outside the rubber).",
    "Rear wall: some press pictures of the maker show the words LAUNCHPAD PRO in the place of the maker's name; all real units in the pictures show the name. On real units the white words of the rear wall sit up to 0.25 mm higher or lower than on the render.",
    "Openings: the real unit has 22.0 mm openings, the maker's render 21.5 mm. The numbers here are those of the real unit; laid over the render the rims stand 0.25 mm outside.",
    "Print on real keys is not exactly in the middle: mostly within 0.2 mm, up to 0.6 mm. The places here are the nominal ones of the maker's model.",
    "Travel of pads and keys, hardness of the pads and the sensors: no figures found. The maker says pressure-sensitive pads and tactile-click buttons.",
    "USB-C: how far the metal mouth stands behind the wall is an estimate (1.0 +- 0.5 mm); the maker of the sockets is not known.",
    "Tile with the sign: it lies 0.3 +- 0.15 mm below the panel; its thickness is not known.",
    "Typeface of the words not found: letters are described and measured (capitals 2.03 and 1.73 mm).",
    "Light: how bright the pads are was not found in numbers; the falloff is read from one shop photo.",
]
P.brief = dict(
    summary="Black square, 268 x 268 mm and 17.6 mm high, that stands on one orange rubber frame. The upright walls are 11.7 mm high; below them the case slants in at about 16 degrees over 14 mm down to the desk, with a small step at the seam, so it seems to float. The top is one flat face with a grid of 24.03 mm pitch, first place at x 25.88, y 24.39: 64 milky white pads in the middle, eight square keys on the left, right and rear side of them, two rows of half keys in front, a small Shift key in the rear left place, a gloss tile with the maker's sign in the rear right place and a flush Setup key at the front left. "
    "Pads and square keys are the same block (20.65 mm, 1.46 mm above the panel, 0.35 mm soft edges) in 22.0 mm openings; keys are black all over, only their words and signs light up. The four middle pads have one corner cut. The rear wall has USB-C and three 3.5 mm MIDI sockets, the left wall a lock slot; front and right wall are plain.",
    start_from="The sister units launchpad-x and launchpad-mini-mk3 are built the same way (one flat top, one pad grid, orange rubber below), but their pads and their case have other sizes and their keys have a lit edge: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, jack_3_5_plain_samesky_sj1_353, kensington_slot).",
    new_shapes=[
        "Case edge: upright wall with a 0.5 mm rounded lower edge, then a rim that slants in; a dark groove 2.1 mm in from the edge all round with a 0.4 mm step down behind it, a slope, a flat ledge, and the last 2.7 mm are rubber.",
        "One square rubber frame, 17 mm wide, as the only foot.",
        "107 openings with soft 0.3 mm rims in one top face; the black gap of 0.68 mm draws the whole grid.",
        "Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.",
        "Keys that are black on all sides, with words left free in the paint.",
        "A key that is level with the panel (Setup).",
        "Gloss tile 0.3 mm below the panel with a bright bevelled edge.",
        "Gloss-black print and a sunk gloss square on matt black below: only roughness changes, not colour.",
    ],
    build_order=[
        "case_shell with its 107 openings",
        "case_bottom, rubber frame, gloss field",
        "the pad block once, then the cut corner as a copy",
        "square key, half key and Shift from the same block, then 41 legends",
        "Setup key and tile",
        "sockets",
        "print on top, rear, left wall and underside",
        "lights: one soft spot per pad, words of the keys",
    ],
    look_closely=[
        "The gap round pads and keys is black with a thin bright rim on the side toward the light.",
        "Off, the pads are bright milky white and the words nearly vanish; on, the pads are brightest in the middle.",
        "The case is matt with a very fine grain; do not make it glossy. The tile and the square below are the only gloss parts.",
    ],
)
P.play = [
    "Session: pads start and stop the clips of the software; pulsing green = playing, pulsing red = recording. The right column starts whole rows.",
    "Note and Chord: pads play notes, scales, drums and chords with velocity and pressure; the arrows change octave and key.",
    "Custom: eight modes of one's own, chosen with the track keys.",
    "Sequencer: 4 tracks of 32 steps; the right column switches between Patterns, Steps, Pattern Settings, Velocity, Probability, Mutation and Micro Step; Print to Clip writes the pattern into the software. Projects opens saved work.",
    "Track control keys (front row): decide what the track keys behind them do (Record Arm, Mute, Solo, Stop Clip) or turn the pads into eight faders (Volume, Pan, Sends, Device).",
    "Shift: calls the small words on the keys (Save, Double, Record Quantise, Capture MIDI, Undo, Redo, Click, Tap, Tempo, Swing).",
    "Clear, Duplicate, Quantise, Fixed Length, Play, Record: work on clips, steps and patterns.",
    "Setup, held down: settings; it is level with the panel so that it is not pressed by mistake.",
    "Maker's sign: a light only, no key.",
    "Rear: USB-C for power and data; MIDI Out 2/Thru, Out 1 and In as 3.5 mm sockets (adapters to DIN are in the box). Left: lock slot.",
]
for key, f, note in (
    ("TOP", "top", None),
    ("FRONT", "front", None),
    ("REARUP", "rear2", None),
    ("ANGL", "aleft", None),
    ("ANGR", "aright", None),
    ("REAR", "rear", "straight on: only the rear wall and the slanted rim"),
    ("T85", "t85", "real unit"),
    ("T90", "t90", "real unit"),
    ("T130", "t30", "real unit"),
    ("T135", "t35", "real unit"),
    ("T110", "t10", "real unit"),
    ("T125", "t25", "real unit"),
    ("T115", "t15", "real unit, nearly straight on: focal length held at the value of the joint adjustment"),
    ("PRESS", "press", "real unit, press photo straight from behind; shows the lower edge as an outline at both ends"),
):
    P.camera_file(key, f"work/cam-{f}.json", note=note)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight picture laid flat on the top face")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
