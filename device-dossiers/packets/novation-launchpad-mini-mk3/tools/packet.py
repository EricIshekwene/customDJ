"""Novation Launchpad Mini [MK3] packet.
Run:  MEASURE_KIT=<kit folder> python3 -I packet.py [out folder]      (needs the private raw folder; see sources.json)

Seven 2,400 px renders of the maker show one and the same model. Six of them were solved together (key corners, case edges, the word
Custom; pitch 18.000 mm and the published 180 mm give the scale), which reads places to about 0.05 mm and heights to about 0.1 mm.
Everything was then read again on photos of a real unit (3,000 to 7,265 px) and on a maker photo; where the real unit differs it is said.
x runs right from the player's left edge, y from the rear edge toward the player, z up from the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

RAW = os.environ.get("RAW", "/home/user/raw/novation-launchpad-mini-mk3")
P = Packet("novation-launchpad-mini-mk3", raw=RAW, kit=KIT)
P.saved = [
    r for r in P.saved if "jnpduj0ivefdk8f0e4ql" not in r["url"] and "carrying bag" not in (r.get("shows") or "")
]  # a dealer picture of the older Launchpad Mini in the same listing; pictures of a bag only

# ---- sources --------------------------------------------------------------------------------------------------------------
MP, TH = "https://novationmusic.com/products/launchpad-mini", "https://www.thomann.de/be/novation_launchpad_mini_mk3.htm"
b_ = "bigcommerce_Launchpad-Mini-"
P.source(
    "MAKER",
    "page/novationmusic_launchpad-mini.html",
    kind="page",
    title="Maker: product page with the specifications (64 pads, 16 buttons, 81 RGB LEDs, 180 x 180 x 14.2 mm)",
)
P.source(
    "RENDERS",
    url=MP,
    kind="page",
    title="Maker: product page, six 2,400 px renders of one model solved together",
    tag="photo",
    tol=0.05,
    note="TOP, HERO, REARHI, LEFT, RIGHT and REAR: one camera each, 64 key corners in every picture, the edges of the case and the word Custom fitted at once; rest 0.2 to 0.5 px (0.02 to 0.04 mm); pitch held at 18.000 mm, the top face then comes out 180.0 x 180.0 mm as published",
)
P.source(
    "TOP", b_ + "Top-2400-2400__18302.1773160541.png", title="Maker render, straight from above, 2,400 px", tag="photo", tol=0.05
)
P.source(
    "HERO", b_ + "Elevated-Front-2400-2400__34406.1773160542_bf1893.png", title="Maker render, high from the front, 2,400 px"
)
P.source("REARHI", b_ + "Elevated-Rear-2400-2400-2__41414.1773160542.png", title="Maker render, high from behind, 2,400 px")
P.source(
    "LEFT",
    b_ + "Angle-Left-2400-2400__30065.1773160542.png",
    title="Maker render, front left corner: front and left wall, 2,400 px",
)
P.source(
    "RIGHT",
    b_ + "Angle-Right-2400-2400__94859.1773160542.png",
    title="Maker render, front right corner: front and right wall, 2,400 px",
)
P.source(
    "REAR",
    b_ + "Rear-2400-2400__56504.1773160542.png",
    title="Maker render, straight from behind, 2,400 px",
    tag="photo",
    tol=0.05,
)
P.source(
    "BOTTOM",
    b_ + "Bottom-2400-2400__56778.1773160542.png",
    title="Maker render, straight from below, 2,400 px",
    tag="photo",
    tol=0.05,
)
P.source(
    "OVER",
    "bigcommerce_launchpad-mini-mkii-overhead-2400-2400.png",
    title="Maker photo, straight from above, eight strong colours and white pads, 2,400 px (the file name says mkii, the unit is the MK3)",
    tag="photo",
    tol=0.05,
)
t = lambda n: f"thomann_{n}.jpg"
P.source("T_FRONT", t(14537213), title="Thomann photo, high from the front, 3,000 px")
P.source("T_REARHI", t(14537218), title="Thomann photo, high from behind, 3,000 px")
P.source("T_FR", t(14537223), title="Thomann photo, front right corner, 3,000 px")
P.source("T_FL", t(14537228), title="Thomann photo, front left corner, 3,000 px")
P.source("T_CORNER", t(14537233), title="Thomann photo, unit standing on a corner, rear wall and top, 3,000 px")
P.source("T_PADS", t(14537238), title="Thomann close-up, middle of the pad field, 3,000 px")
P.source("T_TOP", t(14537243), title="Thomann photo, straight from above, 3,000 px")
P.source("T_BOT", t(14537248), title="Thomann photo, straight from below, 3,000 px", tag="photo", tol=0.1)
P.source("T_REAR", t(14537253), title="Thomann photo, straight from behind, 3,000 px")
c_ = lambda n: f"thomann_tps_1281_475243_october{n}.jpg"
P.source("C_KEYS", c_("85778_475243n"), title="Thomann close-up, rear edge with two keys")
P.source("C_PADS", c_("85780_475243n"), title="Thomann close-up, four middle pads with their cut corners, 7,265 px")
P.source("C_TOP", c_("85784_475243n"), title="Thomann photo, straight from above, 5,627 px", tag="photo", tol=0.1)
P.source(
    "C_REAR", c_("85787_475243"), title="Thomann photo, straight from behind, 6,800 px, 36.9 px per mm", tag="photo", tol=0.1
)
EN = "launchpad_mini_user_guide_v2-pdf-en.pdf"
for pg, ti in (
    (3, "what is in the box"),
    (8, "hardware overview, top"),
    (9, "hardware overview, rear"),
    (13, "Stop, Solo, Mute colours"),
    (19, "light settings"),
    (20, "modes and MIDI numbers"),
    (23, "MIDI maps"),
):
    P.source(f"M{pg}", EN, page=pg, title=f"User guide v2 p.{pg}: {ti}")
PR = "novation_launchpad_mk3_mini_-_programmers_reference_manual.pdf"
P.source("PRG10", PR, page=10, title="Programmer's reference p.10: numbers of every pad and key, cut pads drawn")
P.source("PRG11", PR, page=11, title="Programmer's reference p.11: palette of 128 colours")
P.source(
    "COVER",
    "guide-de_p01_cover.jpg",
    title="Cover photo of the German guide: unit in use, lit and unlit pads, cable plugged in, 2,491 x 3,508 px",
    tag="photo",
    tol=0.4,
)
P.source("FLAT21", "guide-en_p21_flat-grid.png", title="User guide p.21: flat drawing of the top")
P.source("MR_CORNER", "futurecdn_RaPBTNphoRQoo6Dkg3psem.jpg", title="MusicRadar photo, front right corner")
P.source("MR_SIDE", "futurecdn_AoaRYP4Uozo59dkH8ebLYm.jpg", title="MusicRadar photo, keys and pads at an angle")
P.source("OFF1", "bonedo_Novation_Launchpad_Pro_MK3_02_Sizes2-1024x615.jpg", title="bonedo photo, unit switched off, from above")
P.source("OFF2", "bonedo_Novation_LauchnpadX_05_MiniSize-1024x614.jpg", title="bonedo photo, unit switched off, at an angle")
P.source("KM_REAR", "kraftmusic_nov-lpadminimk3_rear.jpg", title="Maker picture at launch, straight from behind, 1,200 px")
P.source("KM_FL", "kraftmusic_nov-lpadminimk3_topfrontleft.jpg", title="Maker picture at launch, front left, mark lit teal")
P.source("GN2", "gearnews_novation-launchpad-x-launchpad-mini-02.jpg", title="Maker picture at launch: beside the Launchpad X")
P.source("G4M", "gear4music_preview.jpg", title="Dealer photo of a used unit, all pads lit white")
P.source("GC_BOT", "guitarcenter_L68041000000000-05-600x600.webp", title="Maker render from below at a dealer, 600 px")
P.source(
    "DC_REAR", "ikebe-gakki_681938_sub01_LL.jpg", title="Dealer photo: unit switched off under a clear dust cover, from behind"
)
P.source("DC_FRONT", "ikebe-gakki_681938_sub02_LL.jpg", title="The same from the front")
P.source("DC_LEFT", "ikebe-gakki_681938_sub03_LL.jpg", title="The same from the left")
P.source(
    "U_TOP",
    "marktplaats_e45a1e63-a3f9-479e-a4d6-635ac5f862c2.jpg",
    title="Photo of a used unit, switched on in a dark room, 1,600 px",
)
P.source(
    "U_BOT",
    "marktplaats_8d944a8b-7e84-4c8e-ae75-ce7938305380.jpg",
    title="Photo of the underside of a used unit, held in a hand, 1,600 px",
)
P.source(
    "B_REAR",
    "bopdj_launchpad-mini_rear-compare-hr.png",
    title="Maker picture at launch, straight from behind, 2,000 px (micro-USB socket: not the unit on sale)",
)
m_ = lambda n: f"marktplaats_{n}.jpg"
P.source(
    "Q_TOP",
    m_("5b1743eb-0e53-4518-89bc-1da4cef7071b"),
    title="Photo of a used unit switched off, in daylight from above, 1,600 px",
)
P.source(
    "Q_BOT", m_("50fad5dd-b3ad-40ed-afe8-267a0d38ffe9"), title="Photo of the whole underside of a used unit of 11/2020, 1,600 px"
)
P.source(
    "Q_PRINT",
    m_("a16d3471-8c29-46cf-9141-fe0f97ec1d12"),
    title="Close-up of the underside of a unit of 11/2020: gloss field, print, ring; 12 px per mm",
    tag="photo",
    tol=0.2,
)
P.source(
    "N_BOT",
    m_("c93f764d-b7ad-4d45-8bec-57b0616336a5"),
    title="Photo of the whole underside of an unused unit of 10/2022, 1,024 px",
)
P.source(
    "E_BOT", "ebayimg_s-l1600_797023.jpg", title="Photo of a used unit of 10/2019 from below, its cable plugged in, 1,600 px"
)
P.source(
    "B_USB",
    "bonedo_ovation_Launchpad_MiniMK3_04_USB-C-1024x614.jpg",
    title="bonedo photo: rear wall and underside in one picture",
)
P.source(
    "B_BOX",
    "bonedo_ovation_Launchpad_MiniMK3_05_Box3-1024x614.jpg",
    title="bonedo photo: unit switched off on white, safety sheet, cable tied up with both plugs in sight",
    tag="photo",
    tol=0.5,
)
P.source(
    "CABLE",
    m_("ac7043be-69f8-4ff5-993e-3f66bed6c9bd"),
    title="Photo of a used unit switched off, from above, with both ends of its cable, 1,600 px",
    tag="photo",
    tol=0.6,
)
P.source(
    "Y_OFF",
    "yimg_i-img1200x1200-1793695437054qeinm8.jpg",
    title="Photo of a used unit switched off in a room, high from the front, 1,200 px",
)
P.source(
    "Y_BAG",
    "yimg_i-img1200x675-178730003978785teu7248430.jpg",
    title="Photo of a used unit switched off, from above, cable still rolled up in its bag",
)
P.source("F_WALL", t(14867485), title="Thomann photo, front wall straight on, 3,000 px (clear dust cover on)")
P.source("R_WALL", t(14867490), title="Thomann photo, rear wall straight on, 3,000 px (clear dust cover on)")
P.source("DC_FR", t(14867475), title="Thomann photo, switched off, front right corner, 3,000 px (clear dust cover on)")
P.source("G_LOW", "gear4music_preview_da213a.jpg", title="Maker photo in use, very low from the front right corner")
P.source(
    "B_LIT", "bonedo_Novation_Launchpad_MiniMK3_02_Test_RedBlue.jpg", title="bonedo photo, whole unit lit, on white, 5,114 px"
)
P.source(
    "USB2",
    url="https://raw.githubusercontent.com/seuscq/books/master/usb_20.pdf",
    page=127,
    kind="page",
    title="USB 2.0 standard p.99, figure 6-9: the Series A plug",
)
P.source("THOMANN", url=TH, kind="page", title="Thomann product page: 380 g, article 475243, on sale since October 2019")
P.source(
    "KSLOT", url="https://en.wikipedia.org/wiki/Kensington_lock", kind="page", title="Size of the standard lock slot: 7 x 3 mm"
)
P.source(
    "USBC",
    url="https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml",
    kind="page",
    title="USB-C socket after the USB-IF standard: mouth 8.34 x 2.56 mm (from our list of standard parts)",
)

R_ = lambda v, how=None, tol=0.05, src="RENDERS": photo(v, src, how, tol)  # the six solved renders
B_ = lambda v, how=None, tol=0.08, src="BOTTOM+T_BOT": photo(v, src, how, tol)  # underside: render, confirmed on the real unit
rnd = lambda o, n=3: [rnd(q, n) for q in o] if isinstance(o, (list, tuple)) else round(float(o), n)

# ---- body -----------------------------------------------------------------------------------------------------------------
W, D = pub(180, "MAKER"), pub(180, "MAKER")
H = R_(12.72, "top face above the desk in the joint fit; the real unit reads 12.8 +- 0.15", 0.1)
FOOT = R_(
    0.70,
    "flat underside above the desk = visible height of the rubber ring; 0.75 on the launch picture, 0.95 on one real unit",
    0.25,
    "RENDERS+KM_REAR+C_REAR",
)
WALLB, SEAM, BASE = (
    R_(4.15, "lower edge of the upright wall", 0.05, "RENDERS+C_REAR"),
    R_(3.58, "middle of the dark seam on the slanted rim", 0.08, "REAR+BOTTOM"),
    3.63,
)
CASE, RIM_OFF, RIM_LIT, PRINT, WHITE_OFF, WORD_LIT, WORD_OFF, ORANGE, UNDER, REARINK = (
    "#27272a",
    "#7e8a92",
    "#e0edf8",
    "#1d1e21",
    "#eaf0f4",
    "#f4f8fd",
    "#4d5963",
    "#ee4d26",
    "#303035",
    "#d3d9dc",
)
P.identity = dict(
    brand="Novation",
    model="Launchpad Mini [MK3]",
    maker="Focusrite Audio Engineering Ltd. (print on the underside)",
    category="pad controller",
    article="NOVLPD11 (MAKER; also in the approval number on the underside)",
    year_released=tp(2019, "THOMANN", "on sale since October 2019; date 07/2019 on the photographed unit"),
    status="on sale",
    designed_in="England (underside)",
    made_in="China (underside)",
    naming='Show as "in the style of a small 64-pad grid controller"; never as the maker\'s product.',
    colours=["black, orange ring below"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_(0.95, "upright edges at the top", 0.15),
    published=dict(
        width_mm=pub(180, "MAKER"),
        depth_mm=pub(180, "MAKER"),
        height_mm=pub(14.2, "MAKER", "pads included"),
        weight_g=tp(380, "THOMANN"),
    ),
    measured=dict(
        total_height_pads_mm=R_(14.10, "flat top of pads and keys above the desk", 0.1),
        total_height_dots_mm=R_(14.25, "top of the small dots on eight pads", 0.12),
        wall_bottom_above_desk_mm=WALLB,
        seam_above_desk_mm=SEAM,
        underside_above_desk_mm=FOOT,
        width_at_wall_bottom_mm=R_(180.26, "the walls lean in by 1 degree", 0.05),
        depth_at_wall_bottom_mm=R_(180.27, "the same", 0.05),
        real_unit_total_height_mm=photo(
            14.4, "C_REAR+T_FRONT", "one real unit of 07/2019: pads 1.55 above the case, ring 0.95 thick", 0.2
        ),
    ),
    feet=dict(count=1, kind="one square rubber ring", outer_mm=160.2, inner_mm=131.38, centres_mm=[[90, 90]]),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=WORD_LIT,
        legend_dim_color=WORD_OFF,
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.62,
        edge_round_mm=0.5,
    ),
    note="Seen from the side: an upright wall 8.6 mm high, below it a rim that slants in at 20.4 degrees over 9.4 mm, then the orange ring that carries the unit. The case seems to float above the desk.",
)
P.materials = [
    dict(
        part="case, both shells",
        material="plastic (est)",
        finish="very fine even grain, matt, black with a neutral to slightly warm tone; picks up light only on the edges and the slanted rim",
        color=CASE,
        src="C_REAR+T_FR",
        note="#242327 to #302b30 on the real photos, #3d3c44 on the renders (brighter light), #090c10 on the retouched maker photo",
    ),
    dict(
        part="pads",
        material="translucent silicone (est)",
        finish="opal white, matt, very fine grain, soft edges",
        color=WHITE_OFF,
        src="OFF1+OFF2+COVER",
    ),
    dict(
        part="keys",
        material="the same translucent body with a black printed top",
        finish="print satin black; the free edge and the sides glow",
        color=PRINT,
        src="C_KEYS+C_TOP",
    ),
    dict(part="rubber ring", material="rubber (est)", finish="matt orange", color=ORANGE, src="T_BOT+C_REAR"),
    dict(
        part="window with the maker's mark",
        material="clear plastic plate, printed on its back: black border, white square (T_FRONT, T_REARHI)",
        finish="high gloss with fine scratches; the print lies visibly deeper than the top",
        color="#1b1b1e",
        src="C_TOP+T_FRONT+T_REARHI",
    ),
    dict(
        part="field with the maker's mark, underside",
        material="the plastic of the lower case, polished in the mould",
        finish="high gloss black, sunk 0.4 mm",
        color="#0e0d10",
        src="T_BOT+Q_PRINT",
    ),
]
P.specs = dict(
    pads="64, on or off only: the default maps send momentary notes (M23)",
    keys="16 round the pads",
    lights="81 RGB LEDs: 64 pads, 16 keys, the mark (MAKER)",
    brightness="8 levels (M19)",
    colours="palette of 128, or free RGB (PRG11)",
    socket="USB-C; power from USB only (MAKER)",
    lock="Kensington MiniSaver slot (MAKER)",
    weight_g=380,
    in_the_box="unit, USB-C to USB-A cable (M3); a safety sheet lies in the box too (B_BOX)",
)
P.io = [dict(panel="rear", what="USB-C: data and power", count=1), dict(panel="rear", what="Kensington lock slot", count=1)]

# ---- places of things in the pictures: crop boxes for the references -----------------------------------------------------------------
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{f}.json"))
    for k, f in dict(TOP="top", HERO="hero", REARHI="rearhigh", LEFT="left", RIGHT="right", REAR="rear").items()
}
MAPS = json.load(open(f"{RAW}/work/plane-maps.json"))


def px(key, x, y, z, wall=False):
    if key in CAMS:
        c = CAMS[key]
        b = [x - 90 - c["camera_position_mm"][0], 90 - y - c["camera_position_mm"][1], z - c["camera_position_mm"][2]]
        q = [sum(r[i] * b[i] for i in range(3)) for r in c["rotation"]]
        return c["focal_px"] * q[0] / q[2] + c["centre_px"][0], c["focal_px"] * q[1] / q[2] + c["centre_px"][1]
    m = MAPS[key + ".wall" if wall else key]
    v = (x, z, 1) if wall else (x, y, 1)
    q = [sum(r[i] * v[i] for i in range(3)) for r in m]
    return q[0] / q[2], q[1] / q[2]


SIZE = dict(
    T_FRONT=(3000, 2143),
    T_REARHI=(3000, 2143),
    T_FR=(3000, 2260),
    T_FL=(3000, 2260),
    T_CORNER=(3000, 5085),
    T_TOP=(3000, 2994),
    C_TOP=(5627, 5627),
    C_REAR=(6800, 665),
    T_BOT=(3000, 2994),
    COVER=(2491, 3508),
)


def crop(key, x0, y0, x1, y1, z0=12.7, z1=14.1, wall=False, pad=None):
    f = SIZE.get(key, (2400, 2400))
    p = [px(key, x, y, z, wall) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    e = pad if pad is not None else 12 * f[0] / 2400
    a, b, c, d = (
        max(0, min(q[0] for q in p) - e),
        max(0, min(q[1] for q in p) - e),
        min(f[0], max(q[0] for q in p) + e),
        min(f[1], max(q[1] for q in p) + e),
    )
    return [a, b, c, d]


def seen(shows, box, *keys, more=(), **kw):
    return [(k, shows, crop(k, *box, **kw)) for k in keys] + list(more)


def below(shows, u0, v0, u1, v1, more=()):  # underside, mm from its middle as seen from below, words upright
    return [
        (k, shows, [max(0, q) for q in (*px(k, u0 - 1, v0 - 1, 0), *px(k, u1 + 1, v1 + 1, 0))]) for k in ("BOTTOM", "T_BOT")
    ] + list(more)


KX = lambda i: 18.0 + 18.0 * i  # columns 0 to 8 and rows 0 to 8 share one grid


# ---- outlines ----------------------------------------------------------------------------------------------------------------------------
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
        for a in (0, 30, 60, 90)
    ]


# ==== pieces of the case =====================================================================================================================
OPEN, OPENR, CUTD = 15.66, 0.6, 9.40
CENTRE = {
    (3, 4): 0,
    (4, 4): 90,
    (4, 5): 180,
    (3, 5): 270,
}  # the four middle pads: column, row -> turn that brings the cut corner to the middle
hole = lambda i, j: (
    cut_square(OPEN / 2, CUTD, 0.45, KX(i) - 90, KX(j) - 90, CENTRE[i, j])
    if (i, j) in CENTRE
    else rrect(OPEN, OPEN, OPENR, KX(i) - 90, KX(j) - 90)
)
HOLES = [hole(i, j) for j in range(9) for i in range(9)]
GROOVES = [(100.80, 119.13), (132.77, 151.10)]
up = lambda z: round(z - BASE, 3)  # heights inside the upper shell count from its lower rim
fillet = [
    [round(0.15 + 0.5 * (1 - math.cos(math.radians(a))), 3), up(12.22 + 0.5 * math.sin(math.radians(a)))]
    for a in (0, 22.5, 45, 67.5, 90)
]
SHELL = [
    dict(inset=[[1.475, 0], [0, up(4.18)]] + fillet, w=180.26, d=180.26, r=1.1),
    dict(inset=[[0, -0.1], [0, 0.8], [0.655, 0.801], [0.655, up(10.72)]], w=177.31, d=177.31, r=0.5, cut=True),
    dict(xy=HOLES[0], holes=HOLES[1:], h=4, at=[0, 0, up(10.0)], cut=True),
    dict(
        xy=rrect(18.33, 0.62, 0.309, (100.80 + 119.13) / 2 - 90, 7.07 - 90),
        holes=[rrect(18.33, 0.62, 0.309, (132.77 + 151.10) / 2 - 90, 7.07 - 90)],
        h=1,
        at=[0, 0, up(12.72 - 0.25)],
        cut=True,
    ),
    dict(
        inset=[[-0.06, -0.06], [0, 0], [0.64, 0.65], [0.64, 3]],
        w=9.75,
        d=4.04,
        r=2.0,
        at=[70, -90.04, up(9.12)],
        axis=[0, 1, 0],
        cut=True,
    ),
    dict(box=[7.0, 3.07, 4], r=0.5, at=[round(20.03 - 90, 2), -91, up(7.68)], axis=[0, 1, 0], cut=True),
]
P.part(
    "case_shell",
    "Upper case: top face, four walls and the upper part of the slanted rim",
    "chassis",
    dict(w=R_(180.26, "widest place, lower edge of the walls"), d=R_(180.27, "the same from front to rear"), h=H - 3.63),
    dims=dict(
        top_face_w=R_(179.96, "between the top edges", 0.06),
        wall_h=H - WALLB,
        wall_draft_deg=R_(1.0, "the walls lean in by 0.15 mm over 8.6 mm", 0.15),
        top_edge_r=R_(0.5, "rounding of the top edge", 0.1),
        upright_edge_r=R_(1.05, "four upright edges", 0.15),
        rim_angle_deg=R_(20.4, "slanted rim against the desk; 19 on the real unit", 1.0, "REAR+BOTTOM+C_REAR"),
        rim_part_w=R_(1.48, "part of the slanted rim that belongs to this shell, seen from below", 0.06, "BOTTOM"),
        seam_w=R_(0.27, "dark line all round", 0.06, "BOTTOM"),
        seam_depth=est(0.8, "black in every picture", 0.4),
        wall_thickness=est(2.0, "usual moulded wall, hidden", 0.6),
        hole_edge_r=R_(0.22, "thin bright line round every opening", 0.08, "TOP+HERO"),
        hole_pitch=R_(18.0, "both directions, 9 x 9 openings", 0.003),
        first_hole_x=R_(18.0, "middle", 0.03),
        first_hole_y=R_(18.0, "middle", 0.03),
        groove_w=R_(0.62, "y 6.76 to 7.38", 0.08),
        groove_len=R_(18.33, "x 100.80 to 119.13 and 132.77 to 151.10", 0.08),
        groove_depth=est(0.25, "thin shadow on the rear side, thin light on the front side", 0.15),
        usb_recess_w=R_(9.75, "round-ended recess in the wall", 0.1, "REAR+REARHI"),
        usb_recess_h=R_(4.04, "the same", 0.1, "REAR+REARHI"),
        usb_hole_w=R_(8.47, "floor of the recess", 0.1, "REAR"),
        usb_hole_h=R_(2.75, "floor of the recess", 0.1, "REAR"),
        usb_recess_depth=R_(
            0.65, "its slanted side: the floor shifts by 0.17 to 0.3 mm between two solved pictures", 0.2, "REAR+REARHI"
        ),
        lock_slot_w=R_(7.0, "x 16.53 to 23.54", 0.05, "REAR+C_REAR"),
        lock_slot_h=R_(3.07, "z 6.13 to 9.22", 0.05, "REAR+C_REAR"),
        lock_slot_corner_r=R_(0.5, "four corners", 0.1, "REAR+C_REAR"),
        grain=photo(
            0.10, "C_PADS", "from one spot of the grain to the next, on the panel between the pads at 61 to 66 px per mm", 0.04
        ),
    ),
    profile=dict(
        kind="solids",
        what="one moulding: block with leaning walls and a slanted lower rim, hollow inside; 81 openings, two shallow engraved lines, the USB recess and the lock slot are cut out of it. Heights count from its lower rim, 3.63 mm above the desk",
        base="lower rim, z 3.63",
        c="photo",
        src="RENDERS+C_REAR",
        tol=0.08,
        solids=SHELL,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=CASE,
    finish="very fine even grain (spots about 0.1 mm apart), matt black; the top edge and the slanted rim catch the light",
    detail=[
        "Front, left and right wall are plain: no print, no socket, no screw.",
        "Top face, walls and the first 1.5 mm of the slanted rim are one piece; there is no line between top and walls.",
        "Each of the 81 openings is 0.29 mm wider than its key on every side; the gap looks black.",
        "The openings of the four middle pads have their inner corner cut at 45 degrees, 0.38 mm outside the pad.",
        "The two lines beside the word Custom are engraved, not printed.",
        "White dust shows at once on the grain in close-ups.",
        "The lip of every opening is softly rounded over about 0.25 mm and draws a thin lighter line in close-ups.",
    ],
    refs=seen("front and right wall, slanted rim", (0, 0, 180, 180), "RIGHT", "T_FR", z0=0)
    + seen("front and left wall", (0, 0, 180, 180), "LEFT", "T_FL", z0=0)
    + [
        ("C_REAR", "rear wall, rim, seam and ring at 36.9 px per mm"),
        ("C_PADS", "openings, their thin edge and the cut corners"),
        ("F_WALL", "plain front wall straight on, 3,000 px"),
        ("R_WALL", "rear wall straight on, 3,000 px"),
        ("G_LOW", "front right corner from very low: walls, rim, pads above the case"),
        ("DC_FRONT", "plain front wall, straight on"),
        ("DC_LEFT", "plain left wall, straight on"),
    ]
    + seen("engraved lines beside Custom", (98, 4, 154, 10), "TOP", "C_TOP", "COVER"),
    build=[
        "Rounded square 180.26 mm wide, walls leaning in by 1 degree, top edge rounded 0.5 mm, lower rim slanted at 20.4 degrees.",
        "Hollow it with 2 mm walls.",
        "Cut the 9 x 9 openings (15.66 mm, corner 0.6 mm, pitch 18 mm); cut the inner corner of the four middle ones at 45 degrees.",
        "Round the edge of every opening 0.2 mm.",
        "Engrave the two lines, cut the USB recess with slanted sides and the lock slot.",
    ],
    unknown=["wall thickness", "kind of plastic", "ribs and posts inside"],
)
P.part(
    "bottom_tray",
    "Lower case: slanted rim and flat underside",
    "plate",
    dict(
        w=B_(176.77, "inner side of the seam"),
        d=B_(176.77, "inner side of the seam"),
        h=R_(2.83, "flat underside to the seam", 0.1, "REAR+BOTTOM"),
    ),
    dims=dict(
        corner_r=B_(0.5, "corners at the seam", 0.2),
        flat_w=B_(161.5, "where the slanted rim begins", 0.15, "BOTTOM"),
        rim_angle_deg=R_(20.4, "the same slope as the rim of the upper case", 1.0, "REAR+C_REAR"),
        channel_outer_w=B_(160.9, "dark gap 0.35 round the ring", 0.15, "BOTTOM"),
        channel_inner_w=B_(130.78, "dark gap 0.3 inside the ring", 0.15, "BOTTOM"),
        channel_depth=est(1.0, "hidden under the ring", 0.5),
        middle_field_w=B_(130.78, "field inside the ring", 0.1),
        middle_field_edge_bevel=B_(0.3, "thin light line round the field", 0.15, "BOTTOM"),
        lip_up_inside=est(0.9, "overlap behind the seam, hidden", 0.5),
        gloss_field_w=B_(44.0, "upper edge of the sunk gloss field in the middle, both ways", 0.1),
        gloss_field_floor_w=photo(43.28, "T_BOT", "foot of its slanted wall, a thin bright line 0.36 inside the edge", 0.1),
        gloss_field_depth=photo(
            0.4,
            "Q_PRINT+T_BOT",
            "the wall looks 0.55 wide at the far sides and 0.17 at the near side of the close-up, 0.40 straight from below; the ring served as measure",
            0.2,
        ),
    ),
    profile=dict(
        kind="solids",
        what="flat pyramid with a square channel for the ring; heights from the flat underside",
        base="flat underside, z 0.70",
        c="photo",
        src="BOTTOM+REAR",
        tol=0.12,
        solids=[
            dict(inset=[[7.635, 0], [0, 2.83], [0, 3.73]], w=176.77, d=176.77, r=0.5),
            dict(xy=rrect(160.9, 160.9, 0.5), holes=[rrect(130.78, 130.78, 0.4)], h=1.1, at=[0, 0, -0.1], cut=True),
            dict(inset=[[0, -0.1], [0, 0], [0.36, 0.4]], w=44.0, d=44.0, r=3.4, cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=UNDER,
    finish="matt, the same grain as the case, dark grey",
    detail=[
        "No screw, no vent and no label is to be seen on the underside of five units from 07/2019 to 10/2022: whatever holds the case together lies under the ring or inside.",
        "In the middle a square field of 44 mm is sunk by about 0.4 mm with a slanted wall; its floor is polished (gloss_square), the maker's mark stands in it as an island level with the underside.",
        "The field inside the ring lies level with the flat rim outside it (nothing in the pictures shows a step; +- 0.3 mm).",
        "All words and marks are printed in gloss black on the matt field: hard to see straight on, clear at an angle.",
        "A real unit also carries a small light grey square code, a 14-character number and a date (month/year), marked by laser near the rear edge of the field, different on every unit.",
        "The words stand upright when you look from below with the rear edge up: the USB-C socket is then at the upper left (B_USB, E_BOT).",
    ],
    refs=below("whole underside", -90, -90, 90, 90)
    + [
        ("Q_BOT", "whole underside of a unit of 11/2020: mitred rim, ring, print, laser code at the rear"),
        ("N_BOT", "whole underside of an unused unit of 10/2022"),
        ("Q_PRINT", "print and gloss field close up"),
        ("B_USB", "rear wall and underside together: shows which way the words stand"),
        ("U_BOT", "underside of a used unit: mitred rim, seam all round, print and laser marks"),
        ("GC_BOT", "the same render at a dealer"),
        ("C_REAR", "slanted rim and seam from behind"),
        ("B_REAR", "slanted rim and seam, launch picture, 2,000 px"),
    ],
    build=[
        "Square 176.77 mm wide at the seam, sides slanting in at 20.4 degrees down to 161.5 mm.",
        "Cut the square channel for the ring.",
        "Sink the gloss field in the middle: 44.0 mm, corners 3.4 mm, 0.4 mm deep, wall slanted by 0.36 mm.",
        "Print the marks as gloss black on the matt colour (roughness, not colour, makes them visible).",
    ],
    unknown=["where the screws are", "whether the field inside the ring is a plate of its own", "thickness"],
)
P.part(
    "rubber_ring",
    "Square rubber ring, the only foot",
    "foot",
    dict(w=B_(160.2, "outer edge, four sides"), d=B_(160.2, "outer edge, four sides"), h=FOOT),
    dims=dict(
        inner_w=B_(131.38, "window", 0.06),
        band_w=B_(14.41, "outer to inner edge", 0.06),
        outer_corner_r=B_(0.3, "four corners", 0.15, "BOTTOM"),
        inner_corner_r=B_(0.48, "four corners", 0.15, "BOTTOM"),
        contact_w=R_(157.4, "the lower outer edge slants in by 1.4 mm", 0.4, "REAR+BOTTOM"),
        upright_part_h=R_(0.2, "below the case, then the slant", 0.1, "REAR"),
        hidden_part_h=est(1.0, "let into the channel of the lower case", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="flat square ring, lower outer edge slanted; heights from the desk; the part above 0.70 is let into the lower case",
        base="desk",
        c="photo",
        src="BOTTOM+REAR+T_BOT",
        tol=0.2,
        solids=[
            dict(inset=[[1.4, 0], [0, 0.5], [0, 1.7]], w=160.2, d=160.2, r=0.3),
            dict(box=[131.38, 131.38, 3], r=0.48, at=[0, 0, -0.5], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour=ORANGE,
    finish="matt, even, no grain or tread to be seen",
    detail=[
        "One closed ring with sharp corners in the same place on all four sides.",
        "Seen from the side it is a thin orange line under the black case; it sits 9.9 mm in from the wall.",
        "On the photographed real unit it stands out 0.95 mm instead of 0.70.",
    ],
    refs=below("orange ring, corner", -81, -81, -40, -40)
    + [
        ("Q_PRINT", "corner of the ring close up: upright inner wall, matt, picks up fluff"),
        ("Q_BOT", "whole ring of a unit of 11/2020"),
        ("F_WALL", "ring as a thin orange line under the front edge"),
        ("U_BOT", "ring of a used unit: soft edges, dark gap on both sides"),
        ("C_REAR", "orange line under the rear edge"),
        ("B_REAR", "slanted lower edge of the ring, launch picture"),
        ("T_REAR", "orange line under the rear edge"),
    ],
    build=["Extrude the square ring.", "Slant the lower outer edge by 1.4 mm over 0.5 mm."],
    unknown=["glued or clipped in", "whether screws lie under it"],
)
P.part(
    "gloss_square",
    "Polished floor of the sunk field with the maker's mark, underside",
    "label",
    dict(
        w=photo(43.28, "T_BOT", "foot of the slanted wall", 0.1),
        d=photo(43.28, "T_BOT", "foot of the slanted wall", 0.1),
        h=est(0.03, "a surface of the lower case, drawn as a thin sheet to give it its own gloss", 0.02),
    ),
    dims=dict(
        corner_r=B_(3.04, "four corners; 3.4 at the upper edge", 0.25),
        upper_edge_w=B_(44.0, "edge of the field"),
        depth=photo(0.4, "Q_PRINT+T_BOT", "below the matt underside", 0.2),
        wall_w=photo(0.36, "T_BOT", "dark band between the matt field and the bright foot line, four sides", 0.06),
    ),
    profile=dict(
        kind="solids",
        what="thin sheet on the floor of the sunk field",
        base="floor of the field, 0.4 mm inside the underside",
        c="photo",
        src="BOTTOM+T_BOT",
        tol=0.1,
        solids=[dict(box=[43.28, 43.28, 0.03], r=3.04)],
    ),
    look=dict(type="label"),
    material="the plastic of the lower case, polished in the mould (est)",
    colour="#0e0d10",
    finish="high gloss black, mirrors the room; the island of the mark is matt like the case",
    printed=["the maker's mark: leave blank"],
    detail=[
        "Lies in the exact middle of the underside.",
        "It is no film and no print: a dark slanted wall and a thin bright line at its foot run all round the field and round the mark on every sharp photo.",
        "Wears early: fine scratches and dust show on every used unit.",
    ],
    refs=below("gloss field", -22, -22, 22, 22)
    + [
        ("Q_PRINT", "lower half of the field close up: wall, bright foot line, tip of the mark"),
        ("Q_BOT", "field of a unit of 11/2020 in soft light"),
        ("N_BOT", "field of an unused unit, mirrors the room"),
        ("U_BOT", "gloss field of a used unit, scratched"),
    ],
    build=[
        "Rounded square on the floor of the recess, black, roughness 0.05 to 0.08; no mark.",
        "Bevel the foot of the wall a little so that it draws a bright line.",
    ],
    unknown=["exact depth: 0.4 +- 0.2 mm"],
)

# ==== pads, keys and window ====================================================================================================================
SQ, TOPH, EDGE = (
    R_(15.08, "sides of pads and keys in all six pictures; 15.1 on the maker photo", 0.06, "RENDERS+OVER+C_TOP"),
    R_(
        1.38,
        "joint fit of the six renders; a real unit reads 1.55 +- 0.1 on five slanted photos and 1.25 +- 0.15 on the close-up, single keys differ by up to 0.15",
        0.15,
        "RENDERS+C_REAR+T_FRONT+C_PADS",
    ),
    R_(0.3, "soft top edge", 0.1, "HERO+LEFT+C_PADS"),
)
RAD = R_(
    0.55,
    "corners seen from above; lit pads of the real unit look rounder (0.9 +- 0.2), its keys sharper (0.45)",
    0.2,
    "TOP+C_PADS+C_TOP",
)
DOWN = -3.0
OP = dict(
    opening_w=R_(OPEN, "opening in the top face", 0.06, "TOP+HERO"),
    opening_d=R_(OPEN, "opening in the top face", 0.06, "TOP+HERO"),
    opening_corner_r=R_(OPENR, "opening", 0.15, "TOP+C_PADS"),
    gap=R_(0.29, "dark gap all round", 0.05, "TOP+HERO"),
    top_edge_r=EDGE,
    side_below_panel=est(3.0, "the side goes on below the panel, its lower end is hidden", 1.5),
)
LITTAB = {
    "yellow": ("#f1f472", "#e1e856", "#c0cf14", "#9eb601"),
    "red": ("#fd7774", "#ff635e", "#fa3a32", "#e42518"),
    "blue": ("#54c9ff", "#25baff", "#0096ff", "#0076fd"),
    "magenta": ("#fc84fd", "#f271f4", "#db45de", "#ca24c9"),
    "cyan": ("#00e4f4", "#00dfef", "#00c2d9", "#00a6c4"),
    "green": ("#03f575", "#00ee61", "#00d62b", "#00c301"),
    "amber": ("#fddb74", "#f8d064", "#e1b833", "#c9a606"),
    "purple": ("#bb7af8", "#af67ef", "#993fde", "#861ccc"),
}
PADLIGHT = dict(
    colour="any (RGB)",
    where="whole pad from one LED under its middle: a soft round spot, falling off toward the edges and darkest in the corners",
    off=WHITE_OFF,
    table="light_states.pad_colours: colour in the middle, 3.5 mm out, at the edge and in the corner on the maker photo OVER",
    falloff="brightness (linear) from the middle outward: 0 mm 1.0, 2 mm 0.72, 3 mm 0.48, 4 mm 0.30, 5 mm 0.18, 6 mm 0.10, 6.8 mm 0.07 (green channel of two blue pads on U_TOP, +-25 %)",
    dim="at low brightness the spot is a faint cross with four short arms along x and y (U_TOP)",
    in_a_room="a white pad burns out to white over about 8 mm on U_TOP and 6 mm on COVER, the colour shows in the outer part; the side walls glow, and bright pads throw a faint haze on the case round them",
)
PADTXT = [
    "Off, the pad is plain opal white, by far the lightest thing on the unit.",
    "The top is flat; the glow only makes it look domed.",
    "Matt with a very fine grain; the edges are soft (0.3 mm), the corners a little rounder.",
    "No print on the pads.",
]
PADREF = seen("pads at an angle", (45, 81, 99, 135), "HERO", "LEFT", "T_FL") + [
    ("T_PADS", "pads close up, lit"),
    ("OFF1", "pads switched off"),
    ("Q_TOP", "all pads switched off in daylight, dots to be seen"),
    ("Y_OFF", "all pads switched off in warm room light"),
    ("B_LIT", "lit pads on white, 5,114 px"),
    ("U_TOP", "lit, dim and unlit pads side by side in a dark room"),
    ("COVER", "lit and unlit pads side by side in a room", [900, 900, 1900, 2100]),
]
PADSOFT = "translucent silicone rubber (est)"
TRAVEL = lambda: est(0.8, "a rubber key; it cannot go deeper than the 1.38 mm it stands above the panel", 0.5)
PADMAT = dict(
    material=PADSOFT,
    colour=WHITE_OFF,
    finish="opal, matt",
    light=PADLIGHT,
    motion=dict(
        kind="press", axis="z", travel_mm=TRAVEL(), senses="on and off, no force: the default maps send momentary notes (M23)"
    ),
)
PLOOK = dict(type="performance_pad", style="pad_rgb", cap_color=WHITE_OFF, photo_color=WHITE_OFF)
BODY = dict(inset=soft(1.38, 0.3, DOWN), w=15.08, d=15.08, r=0.55, colour=WHITE_OFF, glow=0.25)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=RAD),
    dims=OP,
    profile=dict(
        kind="solids",
        what="upright square block with a soft top edge; height 0 is the top face of the case, the block goes on below it",
        base="top face",
        c="photo",
        src="RENDERS+C_PADS",
        tol=0.1,
        solids=[BODY],
    ),
    look=PLOOK,
    detail=PADTXT + ["52 pads are this plain one."],
    refs=PADREF,
    build=[
        "Rounded square block, upright sides, 0.3 mm soft top edge.",
        "Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.",
    ],
    unknown=["hardness", "whether pads and keys hang together as one rubber sheet inside"],
    **PADMAT,
)
P.part(
    "pad_dot",
    "Pad with a small dot to feel",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=RAD),
    dims=dict(
        OP,
        dot_dia=R_(0.7, "small round bump in the middle of the pad", 0.15, "HERO+LEFT+RIGHT+T_FL"),
        dot_h=R_(0.15, "height of the bump", 0.06, "HERO+LEFT+RIGHT"),
    ),
    profile=dict(
        kind="solids",
        what="the plain pad with a small round bump in the middle",
        base="top face",
        c="photo",
        src="RENDERS+C_PADS",
        tol=0.1,
        solids=[
            BODY,
            dict(
                rz=[[0.35, -0.03], [0.35, 0.01], [0.3, 0.07], [0.18, 0.13], [0, 0.15]],
                at=[0, 0, 1.38],
                colour=WHITE_OFF,
                glow=0.25,
            ),
        ],
    ),
    look=PLOOK,
    detail=PADTXT
    + [
        "On a lit pad the dot shows as a tiny dark point (U_TOP).",
        "Eight pads carry the dot: they mark the corners of a 4 x 4 and a 6 x 6 field round the middle.",
        "Straight from above the dot is only a faint point.",
    ],
    refs=seen("dot on a pad", (28.4, 46.4, 43.6, 61.6), "HERO", "LEFT", "OVER")
    + [("T_PADS", "dots on real pads"), ("C_TOP", "faint points in the middle of eight pads")],
    build=["As the plain pad.", "Add a dome 0.7 mm wide and 0.15 mm high in the middle."],
    same_as="pad, plus the dot",
    **PADMAT,
)
CUTPAD = cut_square(7.54, 9.02, 0.45)
P.part(
    "pad_cut",
    "Middle pad with one cut corner",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=RAD),
    dims=dict(
        OP,
        cut_leg_w=R_(2.32, "side taken off at the corner", 0.1, "TOP+HERO+C_PADS"),
        cut_leg_d=R_(2.32, "the same", 0.1, "TOP+HERO+C_PADS"),
        cut_angle_deg=R_(45, "straight cut", 1, "TOP+C_PADS"),
        middle_to_cut=R_(9.02, "middle of the pad to the cut face", 0.06, "TOP+HERO"),
        opening_cut_leg_w=R_(2.37, "the opening is cut the same way 0.38 mm outside the pad", 0.12, "TOP+C_PADS"),
        opening_cut_leg_d=R_(2.37, "the same", 0.12, "TOP+C_PADS"),
    ),
    profile=dict(
        kind="solids",
        what="the plain pad with its corner at the front right cut; three of the four are turned by 90, 180 and 270 degrees",
        base="top face",
        c="photo",
        src="RENDERS+C_PADS",
        tol=0.1,
        solids=[dict(xy=CUTPAD, h=4.38, at=[0, 0, DOWN], round=0.3, colour=WHITE_OFF, glow=0.25)],
    ),
    look=dict(PLOOK, outline_xy=[[0, 0], [15.08, 0], [15.08, 12.76], [12.76, 15.08], [0, 15.08]]),
    detail=PADTXT
    + [
        "The cut corners of the four middle pads face each other and leave a black square on its tip, 13.3 mm from cut to cut.",
        "In the gap at the cut a small lighter step of the pad body shows below the panel (C_PADS).",
    ],
    refs=[("C_PADS", "four cut corners close up, 7,265 px"), ("T_PADS", "the same place, 3,000 px")]
    + seen("four middle pads", (64, 82, 98, 116), "TOP", "HERO", "OVER")
    + [("PRG10", "maker drawing of the grid with the cut pads")],
    build=[
        "As the plain pad, then cut one corner at 45 degrees, 9.02 mm from the middle.",
        "Turn it so that the cut faces the middle of the field.",
    ],
    same_as="pad, one corner cut",
    **PADMAT,
)
KEYLIGHT = dict(
    colour="any (RGB)",
    where="symbol or word, the free edge 0.6 mm wide round the black print, and the side walls",
    off=f"edge {RIM_OFF}, triangles #82939a, arrow heads #58636c, words {WORD_OFF}",
    on=RIM_LIT,
)
P.part(
    "key",
    "Square key with black printed top",
    "button",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=RAD),
    dims=dict(
        OP,
        print_w=R_(13.86, "black square", 0.06, "RENDERS+C_TOP"),
        print_d=R_(13.86, "black square", 0.06, "RENDERS+C_TOP"),
        print_corner_r=R_(0.05, "sharp corners", 0.05, "TOP+C_KEYS"),
        free_edge_w=R_(
            0.61,
            "light edge between print and side; it runs from 0.4 to 0.8 because the print sits up to 0.45 mm off on real keys",
            0.1,
            "RENDERS+C_TOP",
        ),
    ),
    profile=dict(
        kind="solids",
        what="the same body as a pad, on it the black print as a thin square",
        base="top face",
        c="photo",
        src="RENDERS+C_KEYS",
        tol=0.1,
        solids=[dict(BODY, colour="#aebcc8", glow=0.35), dict(box=[13.86, 13.86, 0.03], r=0.05, at=[0, 0, 1.365], colour=PRINT)],
    ),
    look=dict(type="button", style="framed", cap_color=PRINT, light=RIM_LIT),
    material="translucent silicone, black print on top (est)",
    colour=PRINT,
    finish="print satin black, a little darker and smoother than the case",
    detail=[
        "Same body as the pads, so keys and pads stand equally high.",
        "Black print covers the top except for a thin edge; symbols and words are left free in it and light up with the edge.",
        "Off, the triangles stay visible (#82939a), the arrow heads less (#58636c), the thin words are nearly gone (#4d5963).",
        "How bright the free edge looks when off depends on the light in the room: it gives back 0.13 to 0.5 of what a pad beside it gives (five units), about 0.25 in even light. A translucent body under a black print does that by itself.",
        "From the front and from behind the light side walls show as a bright line under the black top.",
    ],
    light=KEYLIGHT,
    motion=dict(kind="press", axis="z", travel_mm=TRAVEL()),
    refs=[("C_KEYS", "two keys close up from behind")]
    + seen("key User and the window", (136, 10, 170, 26), "TOP", "HERO", "T_REARHI", "COVER")
    + [
        ("MR_CORNER", "keys of the right column at an angle"),
        ("U_TOP", "keys lit and dim in a dark room: edge, side walls and symbol glow"),
        ("OFF1", "keys switched off"),
        ("Q_TOP", "keys switched off in daylight: light blue-grey edge, legends dim but readable"),
        ("Y_OFF", "keys switched off in room light: dark grey edge, words nearly gone"),
    ],
    build=[
        "Body as the plain pad, light grey, translucent.",
        "Black square 13.86 mm on top, 0.03 mm thick, symbol cut out of it.",
        "Emission on edge, sides and symbol in the key colour.",
    ],
    unknown=["hardness"],
)
P.part(
    "logo_window",
    "Window with the maker's mark (a light, not a key)",
    "lens",
    dict(
        w=R_(15.1, "plate; 15.15 on the real unit", 0.08, "TOP+HERO+C_TOP"),
        d=R_(15.1, "plate", 0.08, "TOP+HERO+C_TOP"),
        h=R_(
            0.41,
            "how deep the print looks under the top of the clear plate; 0.32 to 0.55 on the real unit",
            0.1,
            "RENDERS+T_FRONT+T_REARHI",
        ),
    ),
    dims=dict(
        OP,
        top_below_panel=photo(
            0,
            "T_FRONT+T_REARHI+T_CORNER",
            "the gap looks equally wide at the near and at the far side on slanted photos: the top lies level with the panel",
            0.1,
        ),
        plate_thickness=photo(
            0.9,
            "T_FRONT+T_REARHI+T_FR+T_FL+T_CORNER",
            "the print moves by 0.47 to 0.60 mm against the edge of the plate between five views; worked out for clear plastic, index 1.49",
            0.2,
        ),
        edge_bevel=photo(0.25, "C_TOP", "thin bright line inside the edge, four sides", 0.1),
        lit_square_w=R_(11.08, "white square; 10.95 on the real unit", 0.1, "RENDERS+C_TOP"),
        lit_square_d=R_(11.08, "white square", 0.1, "RENDERS+C_TOP"),
        lit_square_corner_r=R_(0.91, "white square", 0.1, "TOP"),
        corner_r=R_(0.5, "plate", 0.2, "TOP+C_TOP"),
        body_below_print=est(2.0, "hidden in the opening", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="clear plate level with the panel; under it the black print with the white square. Drawn without refraction, so the print lies where it is seen: 0.41 mm deep",
        base="the print; the top of the plate is 0.41 mm higher",
        c="photo",
        src="RENDERS+C_TOP+T_FRONT",
        tol=0.1,
        solids=[
            dict(box=[15.1, 15.1, 2.0], r=0.5, at=[0, 0, -2.0], colour="#1b1b1e"),
            dict(box=[11.08, 11.08, 0.02], r=0.91, at=[-0.02, 0.1, 0], colour="#e8edf2", glow=0.6),
            dict(box=[15.1, 15.1, 0.39], r=0.5, bevel=0.12, at=[0, 0, 0.02], colour="#f4f6f8", alpha=0.08),
        ],
    ),
    look=dict(type="lamp", style="square", color="#e8edf2"),
    material="clear plastic plate (acrylic or polycarbonate, est), printed on its back",
    colour="#1b1b1e",
    finish="high gloss top with fine scratches and a thin bright edge; black border and white square lie visibly deeper",
    printed=["the maker's mark in black on the white square: leave blank"],
    detail=[
        "The plate fills an opening of the same size as a key and lies level with the panel; it does not move.",
        "Black border and white square are printed on the back of the plate: seen at a slant they shift against its edge, and at the far side the side wall of the clear plate shows as a lighter band 0.5 mm wide.",
        "It is the only glossy thing on the top: it mirrors the room, shows scratches and dust first.",
    ],
    light=dict(
        colour="white in most pictures; orange, teal and others at launch: RGB",
        where="the white square; the mark stays black",
        off="the square stays white (#e4ebf0) without light",
        number="CC 99",
    ),
    refs=seen("window", (153, 9, 171, 27), "TOP", "HERO", "C_TOP", "T_FRONT", "T_REARHI", "COVER")
    + [
        ("KM_FL", "mark lit teal"),
        ("GN2", "mark lit"),
        ("U_TOP", "window lit blue: glossy border with a thin bright edge"),
        ("Q_TOP", "window in daylight: gloss, scratches, bright edge"),
        ("OFF1", "white square switched off"),
    ],
    build=[
        "Clear plate 15.1 mm square, 0.9 mm thick, top level with the panel, edges broken by 0.12 mm.",
        "With real refraction (index 1.49) put the print on its back, 0.9 mm deep; without refraction put it 0.41 mm deep. Both look alike.",
        "Print: black, with a white square 11.08 mm, corners 0.9 mm, that glows softly; no mark.",
    ],
    unknown=["what holds the plate", "the light guide behind it"],
)

# ==== rear wall ==================================================================================================================================
wall = lambda shows, x0, z0, x1, z1: [(k, shows, crop(k, x0, 0, x1, 0, z0, z1)) for k in ("REAR", "REARHI")] + [
    (k, shows, crop(k, x0, 0, x1, 0, z0, z1, wall=True, pad=25)) for k in ("C_REAR", "T_CORNER")
]
tube = lambda w, h, t_, a, b, **kw: [
    dict(
        xy=rrect(w, h, h / 2 - 0.01, n=8),
        holes=[rrect(w - 2 * t_, h - 2 * t_, h / 2 - t_ - 0.01, n=8)],
        h=b - a,
        at=[0, 0, a],
        **kw,
    )
]
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=photo(8.65, "C_REAR", "bright metal line of the mouth", 0.15),
        hgt=photo(2.85, "C_REAR", "bright metal line of the mouth", 0.15),
        recess=R_(1.2, "mouth behind the wall: its lower edge shifts by 0.44 mm between two solved pictures", 0.3, "REAR+REARHI"),
    ),
    dims=dict(
        mouth_inside_w=tp(8.34, "USBC", "standard"),
        mouth_inside_h=tp(2.56, "USBC", "standard"),
        shell_outside_w=tp(8.94, "USBC", "same list"),
        shell_outside_h=tp(3.16, "USBC", "same list"),
        tongue_w=R_(6.2, "x 156.75 to 162.95", 0.1, "REAR+C_REAR"),
        tongue_h=R_(0.55, "z 8.85 to 9.40", 0.08, "REAR+C_REAR"),
        contact_pitch=photo(0.5, "C_REAR", "0.49 read between the six middle contacts", 0.02),
        tongue_behind_wall=R_(2.1, "shifts by 0.74 mm between two solved pictures", 0.3, "REAR+REARHI"),
    ),
    profile=dict(
        kind="solids",
        what="metal shell, black tongue, dark bottom; height 0 is the mouth, the socket goes in from there",
        base="mouth of the socket",
        c="photo",
        src="REAR+REARHI+C_REAR+USBC",
        tol=0.2,
        solids=tube(8.94, 3.16, 0.3, -5.5, 0, colour="#b9b4a8", metal=True)
        + [
            dict(xy=rrect(8.5, 2.7, 1.3, n=8), h=0.3, at=[0, 0, -5.6], colour="#0b0b0c"),
            dict(box=[6.2, 0.55, 4.5], r=0.05, at=[0, 0, -5.4], colour="#2a2a2d"),
        ]
        + [
            dict(box=[0.25, 0.06, 4.2], at=[x, 0.29, -5.2], colour="#d9a86a", metal=True)
            for x in (-2.5, -1.25, -0.75, -0.25, 0.25, 0.75, 1.25, 2.5)
        ]
        + [dict(box=[1.75, 0.25, 0.3], at=[0.1, -1.13, -5.3], colour="#d8d2bd", metal=True)],
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black plastic tongue",
    colour="#1a1b1d",
    finish="bright metal edge, warm in the light of the shop photo; gold contacts on the tongue",
    standard="usb_c_receptacle",
    detail=[
        "It sits 1.2 mm behind the wall in a round-ended recess with slanted sides.",
        "On the real unit the rim of the mouth shines as a thin gold-white line, brightest at the bottom.",
        "Eight gold contacts show on the lower side of the tongue: six in the middle 0.5 mm apart, one at each end 1.25 mm further out.",
        "Deep inside, about 5 mm behind the mouth, a bent metal tab 1.75 mm wide shines in the middle of the top (on the maker's render at the bottom).",
    ],
    refs=wall("USB-C socket in its recess", 154, 6, 166, 12)
    + [("DC_REAR", "socket of a real unit, cover on"), ("M9", "named in the guide")],
    build=["Shell as a flat tube with round ends, 0.3 mm thick.", "Tongue 6.2 x 0.55 mm, 0.9 mm behind the mouth."],
    unknown=["maker of the socket"],
)
P.part(
    "lock_slot",
    "Kensington lock slot",
    "socket",
    dict(
        w=R_(7.0, "x 16.53 to 23.54", 0.05, "REAR+C_REAR"),
        hgt=R_(3.07, "z 6.13 to 9.22", 0.05, "REAR+C_REAR"),
        recess=est(4.0, "a flat dark floor shows in the close photo, its depth does not", 2),
    ),
    dims=dict(corner_r=R_(0.5, "four corners", 0.1, "REAR+C_REAR"), standard_w=tp(7.0, "KSLOT"), standard_h=tp(3.0, "KSLOT")),
    profile=dict(
        kind="solids",
        what="dark floor behind the slot; the slot itself is cut into the case",
        base="wall",
        c="photo",
        src="REAR+C_REAR",
        tol=0.1,
        solids=[dict(box=[8.4, 4.4, 0.4], r=0.3, at=[0, 0, -4.2], colour="#19181b")],
    ),
    look=dict(type="socket", style="kensington"),
    material="hole in the case, dark floor behind it",
    colour="#19181b",
    finish="matt",
    standard="kensington_slot",
    detail=["Plain rounded rectangle with a sharp edge; no metal is to be seen."],
    refs=wall("lock slot and its sign", 14, 5, 28, 10.5)
    + [("DC_REAR", "slot and padlock of a real unit, cover on"), ("M9", "named in the guide")],
    build=["Cut 7.0 x 3.07 mm with 0.5 mm corners; dark floor 4 mm behind the wall."],
    unknown=["depth", "metal plate behind it"],
)
rr_ = lambda w, h, r: rrect(w, h, r, n=8)
P.part(
    "plug_usb_c",
    "Cable, end at the unit: USB-C plug (loose, in the box)",
    "cable",
    dict(
        w=photo(11.0, "COVER", "plug at the unit, straight from above", 0.5),
        d=photo(28.4, "COVER+B_BOX", "metal tongue, body and step", 1),
        h=est(6.5, "usual thickness of a moulded USB-C plug; seen from above only", 1),
    ),
    dims=dict(
        body_len=photo(16.2, "COVER", "wall to the step; 17.0 on B_BOX", 0.8),
        step_w=photo(6.1, "COVER", "bend relief", 0.5),
        step_len=photo(5.6, "COVER", "bend relief; 5.8 on B_BOX", 0.5),
        shell_len=photo(6.6, "B_BOX", "bare metal in front of the body", 0.5),
        shell_w=est(8.25, "goes into the 8.34 mm mouth of the socket", 0.1),
        shell_h=est(2.4, "goes into the 2.56 mm mouth of the socket", 0.1),
        body_corner_r=est(1.5, "soft long edges", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="body, step and metal tongue; own y runs away from the unit, 0 = wall of the unit",
        base="lower side of the body",
        c="photo",
        src="COVER+B_BOX",
        tol=0.6,
        solids=[
            dict(box=[11.0, 16.2, 6.5], r=1.0, at=[0, 8.1, 0], round=0.9),
            dict(box=[6.1, 5.6, 4.6], r=0.8, at=[0, 19.0, 0.95], round=0.6),
            dict(
                xy=rr_(8.25, 2.4, 1.19),
                holes=[rr_(7.65, 1.8, 0.89)],
                h=6.6,
                at=[0, 0, 3.25],
                axis=[0, -1, 0],
                colour="#cbc6bd",
                metal=True,
            ),
        ],
    ),
    look=dict(type="cable"),
    material="black moulded plastic, steel shell (est)",
    colour="#1b1f23",
    finish="satin; a small raised maker mark on the flat side (leave blank)",
    detail=[
        "On COVER it is plugged into the unit; on B_BOX its bare end is in sight.",
        "A second kind of plug is on CABLE and E_BOT: the same width, but the body narrows over 12 mm to 4.8 mm and has no step.",
    ],
    refs=[
        ("COVER", "plug, step and cable at the unit", [1850, 1240, 2491, 1420]),
        ("B_BOX", "plug with its metal tongue, tied to the cable"),
        ("CABLE", "plugged in behind the window, tapered kind"),
        ("E_BOT", "plugged in, seen from below"),
        ("M3", "list of what is in the box"),
    ],
    build=["Block with soft edges, short step, flat metal tube with round ends."],
    unknown=["thickness of the body"],
)
P.part(
    "plug_usb_a",
    "Cable, end at the computer: USB-A plug (loose, in the box)",
    "cable",
    dict(
        w=est(15.0, "the picture shows it rolled over; the standard allows 16.0 at most", 1),
        d=photo(43.0, "CABLE", "metal shell 12.7, body 30.3", 2),
        h=est(7.5, "the standard allows 8.0 at most", 0.7),
    ),
    dims=dict(
        shell_w=tp(12.0, "USB2", "plug drawing", 0.1),
        shell_h=tp(4.5, "USB2", "plug drawing", 0.1),
        shell_wall=tp(0.315, "USB2", "plug drawing", 0.03),
        shell_corner_r=tp(0.64, "USB2", "plug drawing", 0.13),
        shell_len=photo(12.7, "CABLE", "bare metal; 12.6 on B_BOX; the standard asks for 11.75 at least", 0.5),
        window_w=tp(2.5, "USB2", "two square holes in the upper side", 0.13),
        window_d=tp(2.0, "USB2", "the same", 0.13),
        window_from_mouth=tp(5.16, "USB2", "front edge of the holes", 0.1),
        free_gap_h=tp(1.95, "USB2", "open half of the mouth", 0.05),
        body_straight_len=photo(16.3, "CABLE", "part with parallel sides", 1),
        body_taper_len=photo(14.0, "CABLE", "narrows to the cable", 1),
    ),
    profile=dict(
        kind="solids",
        what="metal shell with its plastic tongue and four contacts, body that narrows to the cable; own y runs from the mouth of the shell to the cable",
        base="lower side of the body",
        c="photo",
        src="CABLE+USB2",
        tol=1,
        solids=[
            dict(
                xy=rr_(12.0, 4.5, 0.64),
                holes=[rr_(11.37, 3.87, 0.33)],
                h=12.7,
                at=[0, 0, 3.75],
                axis=[0, 1, 0],
                colour="#d4d1cb",
                metal=True,
            )
        ]
        + [dict(box=[2.5, 2.0, 2], at=[x, 6.16, 5.0], cut=True) for x in (-3.1, 3.1)]
        + [dict(box=[11.37, 12.4, 1.92], at=[0, 6.5, 1.815], colour="#1a1a1c")]
        + [
            dict(box=[1.0, l, 0.06], at=[x, 12.6 - l / 2, 3.735], colour="#d9a86a", metal=True)
            for x, l in ((-3.5, 7.4), (-1.0, 6.4), (1.0, 6.4), (3.5, 7.4))
        ]
        + [
            dict(box=[15.0, 16.3, 7.5], r=1.0, at=[0, 20.85, 0], round=1.0),
            dict(xy=[[-7.0, 28.6], [7.0, 28.6], [2.8, 43.0], [-2.8, 43.0]], h=5.6, at=[0, 0, 0.95], round=1.0),
        ],
    ),
    look=dict(type="cable"),
    material="black moulded plastic, steel shell (est)",
    colour="#1b1f23",
    finish="satin body, bright metal shell",
    detail=[
        "The picture of the body comes from CABLE (used unit, tapered plugs); of the cable on B_BOX only the metal shell of this end is in sight.",
        "Two square holes in the upper side of the shell show the inside.",
    ],
    refs=[
        ("CABLE", "whole plug, rolled over by about 40 degrees", [655, 1105, 850, 1225]),
        ("B_BOX", "metal shell of the plug behind the USB-C plug"),
        ("USB2", "maker-independent drawing of shell, holes and contacts"),
        ("M3", "list of what is in the box"),
    ],
    build=[
        "Shell as a rectangular tube, 0.315 mm thick, with two square holes.",
        "Body as a soft block that narrows to the cable.",
    ],
    unknown=["width and thickness of the body", "colour of the plastic inside"],
)
P.part(
    "cable_cord",
    "Cable between the two plugs (loose, in the box)",
    "cable",
    dict(
        dia=photo(3.8, "COVER+CABLE", "behind the step of the plug; 3.9 on CABLE", 0.2),
        w=photo(3.8, "COVER+CABLE", "the same", 0.2),
        d=est(1200, "length: the bundle on B_BOX has four to five turns of about 270 mm", 300),
    ),
    dims=dict(),
    profile=dict(
        kind="solids",
        what="the first 60 mm behind the USB-C plug; own y runs away from the unit",
        base="lower side of the USB-C plug",
        c="photo",
        src="COVER",
        tol=0.6,
        solids=[dict(path=[[0, 21.6, 3.25], [0.3, 40, 3.2], [2, 60, 2.6], [6, 82, 2.0]], dia=3.8)],
    ),
    look=dict(type="cable"),
    material="black PVC (est)",
    colour="#17191c",
    finish="satin, a soft light line along the top; small white type print along it, not readable",
    detail=["Stiff enough to lie in wide loops."],
    refs=[
        ("CABLE", "whole run in loops"),
        ("B_BOX", "tied up with a yellow band"),
        ("Y_BAG", "rolled up in its bag"),
        ("Y_OFF", "white type print on the cable, right edge of the picture"),
        ("COVER", "cable behind the plug", [1850, 1240, 2491, 1420]),
    ],
    build=["Tube 3.8 mm along a soft curve."],
    unknown=["exact length"],
)

# ==== placement ====================================================================================================================================
P.place("case_shell", "case", 90, 90, est(BASE, "lower rim of the upper shell at the seam", 0.08))
P.place("bottom_tray", "bottom", 90, 90, FOOT, parent="case")
P.place("rubber_ring", "ring", 90, 90, 0, parent="bottom")
P.place(
    "gloss_square",
    "bottom.gloss_square",
    B_(90, "middle of the underside", 0.06),
    B_(90, "middle of the underside", 0.06),
    FOOT + 0.4,
    parent="bottom",
    face="bottom",
)
P.place(
    "plug_usb_c",
    "cable.usb_c",
    160,
    0,
    5.9,
    rot=180,
    shown=False,
    note="loose piece in the box; at this place it is pushed into the USB-C socket",
)
P.place(
    "cable_cord",
    "cable.cord",
    160,
    0,
    5.9,
    rot=180,
    parent="cable.usb_c",
    shown=False,
    note="loose; starts at the step of the USB-C plug",
)
P.place(
    "plug_usb_a",
    "cable.usb_a",
    60,
    -40,
    0,
    rot=180,
    parent="cable.cord",
    shown=False,
    note="loose; other end of the cable, laid behind the unit",
)
g = lambda v: R_(v, "one grid of 18.000 mm for pads, keys, window and openings", 0.03)
SCENE = list(LITTAB)
WHITES = {(2, 2), (7, 2), (0, 3), (4, 3), (5, 3), (6, 4), (7, 4), (1, 5), (6, 5), (0, 6), (3, 6), (3, 7)}  # the picture of OVER
DOTS = {(1, 2), (6, 2), (2, 3), (5, 3), (2, 6), (5, 6), (1, 7), (6, 7)}
for j in range(1, 9):
    for i in range(8):
        n = 10 * (9 - j) + i + 1
        kind = "pad_cut" if (i, j) in CENTRE else "pad_dot" if (i, j) in DOTS else "pad"
        kw = dict(rot_deg=CENTRE[i, j]) if (i, j) in CENTRE else {}
        P.put(
            kind,
            f"pad.{n}",
            (g(KX(i)), g(KX(j))),
            "pads",
            f"Pad, row {9 - j} from the player, column {i + 1}",
            midi_note=n,
            photo_color=WHITE_OFF if (i, j) in WHITES else LITTAB[SCENE[i]][1],
            scene="colour on the maker photo OVER; off it is " + WHITE_OFF,
            **kw,
        )
TOPROW = (
    ("up", "Up", "moves the view up one row; hold for eight"),
    ("down", "Down", "moves the view down"),
    ("left", "Left", "moves the view left"),
    ("right", "Right", "moves the view right"),
    ("session", "Session", "pads start clips; press again for the mixer, hold for the settings"),
    ("drums", "Drums", "custom mode 1: pads play drums"),
    ("keys", "Keys", "custom mode 2: pads play notes of a scale"),
    ("user", "User", "custom mode 3: free"),
)
for i, (id, n, does) in enumerate(TOPROW):
    P.put(
        "key",
        id,
        (g(KX(i)), g(18.0)),
        "top row",
        n + " key",
        cc=91 + i,
        does=does,
        manual_ref="M8",
        **(dict(label=n) if i > 3 else dict(cap_icon="arrow_" + id)),
    )
for j in range(1, 8):
    P.put(
        "key",
        f"scene.{j}",
        (g(162.0), g(KX(j))),
        "right column",
        f"Scene key {j}",
        cc=99 - 10 * j,
        does="starts the row of clips beside it" + ("; opens the light settings when Session is held" if j == 1 else ""),
        manual_ref="M8",
    )
P.put(
    "key",
    "stop_solo_mute",
    (g(162.0), g(162.0)),
    "right column",
    "Stop Solo Mute key",
    cc=19,
    label="Stop Solo Mute",
    does="changes what the lowest row of pads does: clips, stop, solo, mute",
    manual_ref="M13",
)
P.put(
    "logo_window",
    "logo",
    (g(162.0), g(18.0)),
    "mark",
    "Light behind the maker's mark",
    z_base=R_(12.31, "the print under the clear plate, as it is seen", 0.1),
    cc=99,
    does="a light only; answers to CC 99",
)
P.put(
    "usb_c",
    "usb",
    (
        R_(160.0, "middle of the recess and the socket", 0.06, "REAR+C_REAR"),
        R_(9.12, "middle of the recess and the socket", 0.06, "REAR+C_REAR"),
    ),
    "rear",
    "USB-C socket",
    face="rear",
    face_y=1.2,
    x_rear=20.0,
    manual_ref="M9",
)
P.put(
    "lock_slot",
    "lock",
    (R_(20.03, "middle of the slot", 0.05, "REAR+C_REAR"), R_(7.68, "middle of the slot", 0.05, "REAR+C_REAR")),
    "rear",
    "Kensington lock slot",
    face="rear",
    manual_ref="M9",
)


# ==== printing: top ==================================================================================================================================
def word(text, x0, y0, x1, y1, src="RENDERS", cap=None, face="top", **kw):
    P.text(
        text,
        Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, "photo", 0.05, text),
        face=face,
        **(dict(cap_mm=cap) if cap else {}),
        **kw,
    )


FONT = dict(weight="Medium")
LEG = dict(color=WORD_LIT, color_off=WORD_OFF, light=True, **FONT)
word("Custom", 121.53, 5.85, 130.40, 7.83, cap=1.88, color="#e6eaee", level=0.01, light=False, **FONT)
for text, on, *r, cap in (
    ("Session", "session", 85.67, 16.85, 94.20, 18.80, 1.88),
    ("Drums", "drums", 104.30, 16.90, 111.72, 18.80, 1.88),
    ("Keys", "keys", 123.40, 16.88, 128.65, 19.38, 1.88),
    ("User", "user", 141.45, 16.88, 146.60, 18.80, 1.88),
    ("Stop", "stop_solo_mute", 159.30, 158.08, 164.63, 160.70, 1.88),
    ("Solo", "stop_solo_mute", 159.50, 160.88, 164.45, 162.83, 1.88),
    ("Mute", "stop_solo_mute", 159.07, 163.68, 164.97, 165.58, 1.88),
):
    word(text, *r, cap=cap, on=on, **LEG)


def triangle(p, src, icon, **kw):
    P.print(
        "printed_icon",
        [min(a for a, _ in p), min(b for _, b in p), max(a for a, _ in p), max(b for _, b in p)],
        src,
        icon=icon,
        outline=[list(v) for v in p],
        **kw,
    )  # filled, sharp corners


for id, p in dict(
    up=((17.985, 16.43), (16.20, 19.73), (19.77, 19.73)),
    down=((35.985, 19.65), (34.20, 16.35), (37.77, 16.35)),
    left=((52.38, 18.035), (55.65, 16.27), (55.65, 19.80)),
    right=((73.60, 18.045), (70.30, 16.27), (70.30, 19.82)),
).items():
    triangle(p, "RENDERS", "filled triangle pointing " + id, on=id, color=WORD_LIT, color_off="#82939a", light=True)
for j in range(1, 8):
    y = KX(j)
    P.print(
        "printed_line",
        [160.53, y - 1.79, 163.38, y + 1.79],
        "RENDERS",
        points=[[160.64, round(y - 1.68, 2)], [163.17, y], [160.64, round(y + 1.68, 2)]],
        line_mm=0.3,
        ends="flat",
        corners="sharp",
        icon="open arrow head, tip to the right",
        on=f"scene.{j}",
        color=WORD_LIT,
        color_off="#58636c",
        light=True,
    )
P.brand(
    [156.4, 12.56, 167.52, 23.64], "RENDERS", "maker's mark, black on the white square of the window: leave blank", level=-0.4
)

# ==== printing: rear =====================================================================================================================================
P.brand(
    [71.18, 6.25, 108.82, 10.25],
    "REAR+C_REAR",
    "maker's name in white letters 4.0 mm high, x 71.18 to 108.82, z 6.25 to 10.25: leave blank",
    face="rear",
)
RK = dict(face="rear", color=REARINK)
USB = dict(RK, icon="USB sign")
P.print("printed_line", [149.75, 8.85, 153.48, 9.20], "REAR", points=[[153.48, 9.02], [149.75, 9.02]], line_mm=0.35, **USB)
P.print("printed_dots", [153.0, 8.52, 153.96, 9.48], "REAR", points=[[153.48, 9.0]], dot_mm=0.95, **USB)
P.print("printed_dots", [150.51, 9.33, 151.45, 10.27], "REAR", points=[[150.98, 9.8]], dot_mm=0.93, **USB)
P.print("printed_fill", [150.10, 7.84, 150.90, 8.65], "REAR", corner_r=0.08, **USB)
triangle(((148.85, 9.02), (149.75, 9.53), (149.75, 8.52)), "REAR", "tip of the USB sign", **RK)
P.print(
    "printed_line",
    [150.98, 9.1, 152.4, 9.97],
    "REAR",
    points=[[152.23, 9.1], [152.1, 9.42], [151.88, 9.65], [151.55, 9.78], [151.0, 9.8]],
    line_mm=0.35,
    **USB,
)
P.print(
    "printed_line",
    [150.9, 8.07, 152.0, 8.95],
    "REAR",
    points=[[151.83, 8.95], [151.65, 8.6], [151.35, 8.35], [150.9, 8.25]],
    line_mm=0.35,
    **USB,
)
LK = dict(RK, icon="padlock", note="the original has a K in its body, the sign of the lock maker: draw a plain padlock")
P.print("printed_fill", [25.19, 6.50, 26.87, 8.03], "REAR+C_REAR", corner_r=0.1, **LK)
P.print(
    "printed_line",
    [25.41, 7.9, 26.65, 8.9],
    "REAR+C_REAR",
    points=[[26.48, 7.95], [26.48, 8.28]]
    + [
        [round(26.03 + 0.45 * math.cos(math.radians(a)), 3), round(8.28 + 0.45 * math.sin(math.radians(a)), 3)]
        for a in range(15, 180, 15)
    ]
    + [[25.58, 8.28], [25.58, 7.95]],
    line_mm=0.34,
    **LK,
)

# ==== printing: underside ===================================================================================================================================
U = []


def under(text, u0, v0, u1, v1, kind="printed_text", real=None, **kw):
    U.append(
        {
            k: v
            for k, v in dict(
                kind=kind,
                text=text,
                rect=rnd([90 - u1, 90 + v0, 90 - u0, 90 + v1], 2),
                seen_from_below=[u0, v0, u1, v1],
                real_unit=real,
                src="BOTTOM+T_BOT",
                **kw,
            ).items()
            if v is not None
        }
    )


def mark(what, u0, v0, u1, v1, **kw):
    under(None, u0, v0, u1, v1, kind="brand_mark", what=what, note="approval or maker mark: leave blank", **kw)


mark("maker's mark: a matt island, level with the underside, in the sunk gloss field", -22, -22, 22, 22, corner_r=3.4)
mark("LAUNCHPAD word mark", -21.82, 26.13, 14.35, 29.72)
mark("MINI, raised beside the word mark", 15.16, 26.22, 21.81, 28.20)
for a in (
    ("Designed in England", -8.18, 33.23, 8.16, 34.93),
    ("Made in China", -5.40, 35.83, 5.47, 37.09),
    ("中国制造", -4.50, 38.07, 4.48, 40.23),
    ("Manufacturer / Fabricant / 生产商 / 제조자", -44.45, 46.96, -10.78, 48.49),
    ("Focusrite Audio Engineering Ltd. Windsor House,", -44.36, 49.03, -6.38, 50.73),
    ("Turnpike Road, High Wycombe, HP12 3FX, UK", -44.45, 51.09, -8.81, 52.80),
    ("This Class B digital apparatus complies with Canadian ICES-003", -4.32, 46.78, 44.43, 48.58),
    ("Cet appareil numérique de la classe B est conforme à la norme", -4.23, 48.85, 43.89, 50.55),
    ("NMB-003 du Canada.", -4.23, 50.82, 12.11, 52.17),
    ("UL 62368-1", -2.97, 56.84, 4.57, 57.91),
    ("140798", -2.97, 58.81, 1.52, 59.89),
    ("적합인증번호:", 34.91, 56.84, 46.05, 58.36),
    ("R-R-FAE-NOVLPD11", 34.73, 59.53, 50.00, 60.79),
):
    under(*a)
under(
    "Launchpad",
    18.39,
    57.20,
    26.56,
    58.72,
    real='two lines like here on units of 11/2020 and 10/2022 (Q_PRINT, N_BOT); three lines on units of 07/2019 and 10/2019 (T_BOT, E_BOT): "Novation" 17.5 to 24.4 x 56.85 to 58.0, "Launchpad" 17.5 to 25.75 x 58.9 to 60.3, "Mini MK3" 17.5 to 24.75 x 60.9 to 62.1',
)
under("Mini MK3", 18.39, 59.26, 25.58, 60.61)
for a in (
    ("RCM mark", -49.83, 56.48, -41.66, 62.49),
    ("CE mark", -39.33, 55.94, -31.61, 62.40),
    ("crossed-out bin", -28.65, 56.03, -23.62, 62.49),
    ("EAC mark", -20.57, 56.48, -14.55, 62.49),
    ("cNus recognised component mark", -11.59, 56.39, -0.82, 62.49),
    ("FCC mark", 7.35, 55.94, 16.87, 62.40),
    ("KC mark", 28.72, 55.40, 33.30, 62.40),
):
    mark(*a)
for a in (
    ("square dot code, 9.1 x 9.1 mm", -3.38, -60.99, 5.69, -51.93),
    ("number of 14 letters and figures, different on every unit: make one up", -11.28, -50.31, 11.62, -48.42),
    ("date as month/year, 07/2019 on the photographed unit", -3.38, -46.99, 5.6, -45.28),
):
    under(
        None,
        *a[1:],
        kind="laser_mark",
        what=a[0],
        color="#a89a8a",
        src_note="T_BOT; on every real unit, not on the render",
        finish="light warm grey, matt",
    )
P.extra["bottom_panel"] = dict(
    note="seen_from_below = mm from the middle of the underside as you look at it with the words upright, right and down positive. rect = the same place in the coordinates of the top (x from the player's left, y from the rear edge). Proven: the words stand upright with the rear edge at the top. B_USB shows the rear wall and the laser code beside it; on E_BOT the plug enters at the upper left. Seen from below the words run from high x to low x",
    ink="gloss black (#0c0a0f to #231e23) on the matt dark grey field: visible by its shine",
    shift_on_the_real_unit="all words and marks sit about 0.7 mm further left there (seen from below); by how much changes from unit to unit",
    letters="capitals 1.35 mm in the text lines, 3.4 mm in the word mark",
    versions='two lines "Launchpad / Mini MK3" beside the FCC mark on units of 11/2020 and 10/2022 and on the render, three lines "Novation / Launchpad / Mini MK3" on units of 07/2019 and 10/2019; all else is the same',
    laser_block="code, number and date lie at the rear side of the field, the address and the approval marks at the front side",
    prints=U,
)

# ==== more data ================================================================================================================================================
P.extra["regular_layout"] = dict(
    columns_x=[KX(i) for i in range(9)],
    rows_y=[KX(j) for j in range(9)],
    pitch_mm=18.0,
    note="one 9 x 9 grid; row 0 is the top row of keys, column 8 the right column of keys, the window sits where they meet; the grid is centred on the case",
    pads_with_dots=[f"pad.{10 * (9 - j) + i + 1}" for i, j in sorted(DOTS, key=lambda q: (q[1], q[0]))],
    pads_with_cut_corner=[f"pad.{10 * (9 - j) + i + 1}" for i, j in CENTRE],
)
P.extra["light_states"] = dict(
    real_unit_in_bright_light=dict(
        src="C_TOP",
        note="Drums mode, studio light: brighter light in the room washes the colours out toward the edge; middle, then 1 to 7 mm out along x and y, then the corner",
        columns="0, 1, 2, 3, 4, 5, 6, 7 mm, corner",
        pink=["#feedfb", "#fee8fc", "#fed4fc", "#ffc7f7", "#fec2ef", "#f9bde6", "#f0b9dc", "#ebb8d5", "#cfb8c7"],
        green=["#e4f1fc", "#e2effb", "#d8edf6", "#c2ede8", "#acedd2", "#9ae9c2", "#97e1bb", "#9adbb8", "#a0ccba"],
        lime=["#fff4d9", "#fff2d7", "#feedcd", "#f6ebbd", "#e4e9af", "#d3e5a6", "#cadea4", "#c8d9a6", "#bcc9b0"],
        light_blue=["#c8edff", "#c6ecfe", "#bbebff", "#abe5fe", "#a1d9fe", "#9acffe", "#9cc8fd", "#9fc5f4", "#a9c0de"],
        edge_of_unlit_keys="#a0b4c1 to #b0c0cb",
        edge_of_lit_keys=dict(white="#a8bfcf to #acc2d0", green="#86ccc6"),
    ),
    off=dict(
        pads=WHITE_OFF,
        key_edge=RIM_OFF,
        triangles="#82939a",
        arrow_heads="#58636c",
        words=WORD_OFF,
        window="white square stays white (#e4ebf0)",
        src="OFF1+OFF2",
        key_edge_against_a_pad="gives back 0.13 (Y_OFF), 0.14 (CABLE), 0.22 (B_BOX), 0.44 (Y_BAG), 0.48 (Q_TOP) of the light of an unlit pad beside it, linear: dark grey in light from above, light grey in light from the side; key_edge is a middle value",
        pad_against_paper="as bright as white paper beside it (B_BOX)",
    ),
    pad_colours={k: dict(middle=v[0], at_3_5_mm=v[1], edge=v[2], corner=v[3]) for k, v in LITTAB.items()},
    pad_colours_src="OVER",
    white_pad=dict(middle="#e2e9ef", edge="#d0d9df", src="OVER"),
    key_lit=dict(edge="#d5e8f6 to #e0edf8", symbol="#f8fdff", src="OVER"),
    modes="the chosen mode key is green, the others white; the pad of a playing clip pulses green, recording red (M8, M13, M19)",
    stop_solo_mute=dict(clips="white", stop="red", solo="blue", mute="yellow"),
    brightness="8 levels",
    in_a_dark_room=dict(
        src="U_TOP",
        columns="middle, 2, 3, 4, 5, 6, 6.8 mm out, corner",
        white=["#ffffff", "#fefffd", "#f7fefe", "#d1fefe", "#9deffd", "#7cc5fc", "#6fa7f9", "#6c8bd4"],
        blue=["#02e7fd", "#01c7fc", "#01a6fd", "#0186fe", "#0167fe", "#014efe", "#0545fd", "#2946e7"],
        magenta=["#ffd3ff", "#feaffe", "#fe87fe", "#f464fe", "#d347fd", "#af35fe", "#a234fc", "#9b3ee2"],
        red=["#ff0027", "#fd002e", "#f90837", "#f22044", "#e83451", "#db4662", "#d15070", "#b26180"],
        dim_blue=["#588cfe", "#5383f0", "#547fe8", "#587edd", "#5d7dd1", "#637cc7", "#687cc1", "#6974a8"],
        unlit="#96866d in warm lamp light",
        note="as the phone camera saw them, under warm light from the rear",
    ),
    on_the_cover="on COVER pads lit light blue read #f5fbff in the middle and #7fb9dd at the edge",
)
P.extra["lettering"] = dict(
    style="plain geometric sans, medium weight, normal width, no serifs; round o and e, straight-legged K and y",
    capital_mm=R_(1.88, "words on the keys and Custom", 0.06, "RENDERS+C_TOP"),
    small_letter_mm=R_(1.32, "the same", 0.06, "RENDERS+C_TOP"),
    line_pitch_mm=R_(2.78, "Stop, Solo, Mute", 0.05, "RENDERS"),
    stroke_mm=R_(0.3, "upright strokes and arrow heads", 0.06, "RENDERS+C_TOP"),
    note="name of the typeface not found; print on real keys sits up to 0.45 mm off its nominal place, each key a little differently",
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key; color is lit, color_off is the look with the light off; cap_mm = height of a capital'
)
P.check("Width of the top face, scale from the 18.000 mm pitch of the keys", 179.96, 180, "MAKER", 1)
P.check("Depth of the top face, the same scale", 179.97, 180, "MAKER", 1)
P.check("Height with pads (top of the small dots)", 14.25, 14.2, "MAKER", 2)
P.check("Number of pads", 64, 64, "MAKER", 0)
P.check("Number of keys", 16, 16, "MAKER", 0)
P.check("Lights: pads, keys and the mark", 81, 81, "MAKER", 0)
P.check("Lock slot width against the standard", 7.0, 7.0, "KSLOT", 1)
P.check(
    "Width of the USB-C mouth, middle of its metal rim, against the standard (8.34 inside, 8.94 outside)", 8.65, 8.64, "USBC", 2
)

# ==== gaps, brief, what the controls do =================================================================================================================
P.gaps = [
    "Inside: no picture of an opened unit was found, nor a service manual, exploded view or spare parts (searched again on 31 December). Wall thickness (2.0), depth of the seam, how far pads and keys reach below the panel, ribs, screws, circuit board, light guides and how the two shells are held are estimates or not known. No screw is to be seen anywhere on five real units: if there are any, they lie under the orange ring. That is why the list of pieces is short: everything to be seen from outside is in it.",
    "Right side: no straight picture (view: right); it shows at an angle on RIGHT, T_FR, DC_FR and G_LOW and is plain. The left side straight on is only a small photo under a clear dust cover (DC_LEFT), plain too; the front wall is there at 3,000 px (F_WALL).",
    "USB-C socket: the studio's own plain case (a straight wall without the slanted rim) would move it by 1.03 mm. Its place here (x 160.0, 9.12 mm above the desk) was read again on the straight rear picture REAR, on REARHI and on the real unit (C_REAR): recess, socket and tongue lie on the edges within 0.1 mm. Keep it; the case has to follow case_shell.",
    "Window: on the maker's model the print lies 0.41 mm below the panel. On the real unit it is the back of a clear plate that is level with the panel; plate thickness 0.9 +- 0.2 mm comes from five slanted photos and a refraction index of 1.49 taken for clear plastic.",
    "Gloss field on the underside: that it is sunk is seen on one close-up (Q_PRINT) against the straight photo; the depth of 0.4 mm is good to +- 0.2 mm only.",
    "Heights: the maker says 14.2 mm, his model reads 14.10 on the pads and 14.25 on their dots. One real unit is a little thicker: pads and keys 1.55 instead of 1.38 above the case (single keys +-0.15; the close-up C_PADS reads 1.25), ring 0.95 instead of 0.70, together about 14.4 mm. The numbers here are those of the maker's model.",
    "Print on real keys is not exactly centred: up to 0.45 mm off, each key a little differently (seen on T_TOP and C_TOP). The places here are the nominal ones. The print on the underside is off by up to 0.7 mm in the same way.",
    "Materials are read from pictures (est); hardness and travel of the pads are not known. The maker names no force sensing: the default maps send momentary notes.",
    "Launch pictures (KM_REAR, B_REAR and dealers that copied them) show a micro-USB socket. The unit on sale has USB-C (maker's text, his newer renders, photos of real units): use USB-C.",
    "Dealer pictures of the older Launchpad Mini (MK1, MK2: 118 mm deep pads in another case, round keys) stand in many listings of this unit. Do not mix them.",
    "Cable: length (about 1.2 m), thickness of the USB-C body and width of the USB-A body are estimates. Two kinds of cable are on photos of real units: a plug with a short step (COVER, B_BOX) and one that narrows to the cable (CABLE, E_BOT).",
    "Typeface of the key legends not found: letters are described and measured (capital 1.88, small letters 1.32 mm).",
    "Light: how bright the pads are was not found in numbers; the colour falloff is read from the maker's photo OVER, the straight photo of a real unit in studio light (C_TOP) and two photos taken in rooms.",
    "The test build does not draw the print of the underside: its words, places and marks stand in dossier.json under bottom_panel.",
]
P.brief = dict(
    summary="Thin black square, 180 x 180 x 14.2 mm, that stands on one orange rubber ring. The upright walls are 8.6 mm high; below them the case slants in at 20.4 degrees over 9.4 mm, so it seems to float. The top is one flat face with a single 9 x 9 grid of 18.000 mm pitch, first place at x 18, y 18: 64 opal white pads, 8 keys in the rear row, 8 keys in the right column, and in the rear right place a glossy window with the maker's mark, level with the panel. "
    "Pads and keys are the same square body (15.08 mm, 1.38 mm above the panel, soft 0.3 mm edges); keys carry a black print that leaves a thin light edge and the symbol free. Four middle pads have one corner cut, eight pads carry a tiny dot. The rear wall has USB-C, a padlock sign and a lock slot; front, left and right wall are plain.",
    start_from="The sister units launchpad-x and launchpad-pro-mk3 are built the same way (one flat top, one pad grid, same orange ring idea), but their pads are larger and their case is thicker: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, kensington_slot).",
    new_shapes=[
        "Case edge: upright wall, then a rim that slants in to a flat underside, with one dark seam 1.5 mm in from the edge all round.",
        "One square rubber ring as the only foot.",
        "Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.",
        "Keys whose black print floats on a glowing body: thin light edge all round, light side walls.",
        "Window: a clear plate level with the panel in the same opening as a key, its black and white print on the back, so it lies visibly deeper.",
        "Underside: a square gloss field sunk by 0.4 mm.",
        "USB-C behind a round-ended recess with slanted sides.",
        "Gloss-black print on matt black below: only roughness changes, not colour (bottom_panel).",
    ],
    build_order=[
        "case_shell with its 81 openings",
        "bottom_tray and ring",
        "the pad body once, then dot and cut corner as copies",
        "the key body once, then 16 legends",
        "window, sockets",
        "print on top, rear wall and underside",
        "lights: one soft spot per pad and key",
    ],
    look_closely=[
        "The gap between key and panel is only 0.29 mm and black: it draws the whole grid.",
        "Off, the pads are bright white and the legends nearly vanish; on, the pads are brightest in the middle.",
        "The case is matt with a very fine grain (0.1 mm); do not make it glossy. The window is the only gloss on the top.",
        "Off, the key edges are much darker than the pads although both are the same white rubber.",
    ],
)
P.play = [
    "Pads (Session mode): start and stop the clips of the software; lit = clip loaded, pulsing green = playing, pulsing red = recording.",
    "Up, Down, Left, Right: move the view by one row or column; hold for eight.",
    "Session: pads start clips; press again for the mixer; hold for the settings page (LED brightness, sleep, MIDI).",
    "Drums, Keys, User: three custom modes; the user can change them with the maker's editor.",
    "Seven arrow keys of the right column: start one whole row (scene).",
    "Stop Solo Mute: changes the lowest row of pads in turn to stop (red), solo (blue), mute (yellow), then back to clips.",
    "Maker's mark: a light only. It shows a colour, it is no key.",
    "Rear: USB-C for power and data; lock slot.",
]
P.camera_file("TOP", "work/cam-top.json")
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("REARHI", "work/cam-rearhigh.json")
P.camera_file("LEFT", "work/cam-left.json")
P.camera_file("RIGHT", "work/cam-right.json")
P.camera_file("REAR", "work/cam-rear.json", note="straight on: only one wall, its places are good to 0.02 mm")
P.camera_file(
    "BOTTOM",
    "work/cam-bottom.json",
    note="straight from below; the rear edge of the unit is at the top of the picture (proven by B_USB and E_BOT)",
)
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight picture laid flat on the 180.0 x 180.0 mm top face")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
