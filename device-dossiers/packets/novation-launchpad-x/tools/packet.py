"""Novation Launchpad X packet.
Run:  MEASURE_KIT=<kit folder> python3 -I packet.py [out folder]      (needs the private raw folder; see sources.json)

Where the numbers come from
  RENDERS  six 2,400 px pictures of one model by the maker (top, high front, high rear, two corners, rear), solved together: the printed black squares
           of the 16 keys, the edges of the case and the rear view, one camera each. Solved on 8 keys, the other 8 lie within 0.07 to 0.17 px
           (0.01 to 0.02 mm). Scale from the published width of 241 mm. This gives the nominal unit.
  REAL     five 3,000 px photos of one real unit of 08/2019 (Thomann), one camera with lens error each, adjusted together; and a 6,912 px photo from
           above. Where the real unit differs from the render the real one is used and it is said (black print of the keys, height of pads and keys,
           light square of the tile).
x runs right from the player's left edge, y from the rear edge toward the player, z up from the desk. "Level" = height against the top face.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

RAW = os.environ.get("RAW", "/home/user/raw/novation-launchpad-x")
P = Packet("novation-launchpad-x", raw=RAW, kit=KIT)

# ==== sources ==============================================================================================================================
MP, TH = "https://novationmusic.com/products/launchpad-x", "https://www.thomann.de/be/novation_launchpad_x.htm"
b_ = "bigcommerce_Launchpad-X-"
P.source(
    "MAKER",
    "page/novationmusic_launchpad-x.html",
    kind="page",
    title="Maker: product page with the specifications (241 x 241 x 17.5 mm, 64 pads, 16 buttons, 81 RGB LEDs, Kensington MiniSaver slot)",
)
P.source(
    "DEALER",
    "page/thomann_novation_launchpad_x.html",
    kind="page",
    title="Thomann: product page (0.82 kg, on sale since October 2019, article 475238)",
)
P.source(
    "RENDERS",
    url=MP + "#pictures",
    kind="page",
    title="Maker: product page, six 2,400 px renders of one model solved together",
    tag="photo",
    tol=0.05,
    note="TOP, HERO, REARHI, LEFT, RIGHT and REAR: 64 edges of the printed squares of the keys in each picture, the edges of the case and the rear view, one camera each; test on keys that had no part in the solve 0.07 to 0.17 px = 0.01 to 0.02 mm; scale from the published 241 mm",
)
P.source(
    "REAL",
    url=TH + "#pictures",
    kind="page",
    title="Thomann: product page, five 3,000 px photos of one real unit (made 08/2019) adjusted together",
    tag="photo",
    tol=0.08,
    note="T_FRONT, T_FL, T_FR, T_REARHI and T_TOP3: one camera with lens error each, the printed squares of the 16 keys, the outlines of the pads and the edges of the case; scale from the published 241 mm",
)
P.source(
    "TOP", b_ + "Top-2400-2400__28614.1773158733.png", title="Maker render, straight from above, 2,400 px", tag="photo", tol=0.05
)
P.source("HERO", b_ + "Elevated-Front-2400-2400__60381.1773159031.png", title="Maker render, high from the front, 2,400 px")
P.source("REARHI", b_ + "Elevated-Rear-2400-2400__25638.1773159031.png", title="Maker render, high from behind, 2,400 px")
P.source(
    "LEFT",
    b_ + "Angle-Left-2400-2400__98878.1773159031.png",
    title="Maker render, front left corner: front and left wall, 2,400 px",
)
P.source(
    "RIGHT",
    b_ + "Angle-Right-2400-2400__83536.1773159031.png",
    title="Maker render, front right corner: front and right wall, 2,400 px",
)
P.source(
    "REAR",
    b_ + "Rear-2400-2400__10941.1773159031.png",
    title="Maker render, straight from behind, 2,400 px",
    tag="photo",
    tol=0.05,
)
P.source(
    "BOTTOM",
    b_ + "Bottom-2400-2400__98412.1773159031.png",
    title="Maker render, straight from below, 2,400 px",
    tag="photo",
    tol=0.05,
)
t = lambda n: f"thomann_14539{n}.jpg"
P.source("T_FRONT", t(553), title="Thomann photo of a real unit, high from the front, 3,000 px", tag="photo", tol=0.1)
P.source("T_FL", t(473), title="Thomann photo, front left corner, 3,000 px", tag="photo", tol=0.1)
P.source("T_FR", t(568), title="Thomann photo, front right corner, 3,000 px", tag="photo", tol=0.1)
P.source("T_REARHI", t(563), title="Thomann photo, high from behind, 3,000 px", tag="photo", tol=0.1)
P.source("T_TOP3", t(513), title="Thomann photo, straight from above, 3,000 px", tag="photo", tol=0.1)
P.source("T_CORNER", t(533), title="Thomann photo, unit standing on a corner: rear and left wall, top, 3,000 px")
P.source(
    "T_REAR",
    t(453),
    title="Thomann photo, straight from behind, a little from below, 3,000 px, 12.4 px per mm",
    tag="photo",
    tol=0.1,
)
P.source("T_BOT", t(463), title="Thomann photo, straight from below, 3,000 px, 12.1 px per mm", tag="photo", tol=0.1)
P.source("T_PADS3", t(528), title="Thomann close-up, middle of the pad field, 3,000 px")
c_ = lambda n: f"thomann_tps_1281_475238_{n}.jpg"
P.source(
    "T_TOP",
    c_("october85794_475238"),
    title="Thomann photo of the same unit, straight from above, lit and unlit pads, 6,912 px, 27.9 px per mm",
    tag="photo",
    tol=0.1,
)
P.source("T_PADS", c_("85795_475238k1"), title="Thomann close-up, four middle pads with their cut corners, 8,126 px")
P.source("T_KEYS", c_("85820_475238k"), title="Thomann close-up, keys of the top row from behind, 1,348 px")
P.source("T_EDGE", c_("85796_475238k3"), title="Thomann close-up, rear wall and top, unit on its corner, 2,068 px")
f_ = lambda n: f"futurecdn_{n}.jpg"
P.source(
    "MR_TILE",
    f_("gQeNtZWa6euyDyj2YLhFSZ"),
    title="MusicRadar photo, rear right corner: tile with the maker's sign, keys lit, USB-C plug",
)
P.source(
    "MR_KEYS",
    f_("ykdwZnKkorHzf9UzDTSPBZ"),
    title="MusicRadar photo, low and close: keys Record Arm, Solo, Mute, their glowing sides",
)
P.source("MR_MID", f_("NzQouyDBowYQf36UeAUkvY"), title="MusicRadar photo, middle of the pad field, lit")
P.source("MR_TOP", f_("xCZXdPFxvrRtAbcFjy5VkY"), title="MusicRadar photo, straight from above")
P.source(
    "KM_MUTE",
    "kraftmusic_mute-solo-record-arm.jpg",
    title="Maker close-up: keys Mute, Solo, Record Arm with their thick light sides",
)
P.source("KM_NOTE", "kraftmusic_note-custom.jpg", title="Maker close-up from above: keys Note and Custom")
P.source("KM_REAR", "reverb_hufyys87mnxypmsukure.jpg", title="Maker close-up from behind: wall, name, keys above the edge")
P.source(
    "B_REAR",
    "delamar_novation_launchpad_x_usb.jpg",
    title="Maker photo of 2019, straight from behind, 1,812 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "E_REAR", "ebayimg_s-l1600_3c2eec.jpg", title="Maker photo of 2019, straight from behind, 1,600 px", tag="photo", tol=0.2
)
y_ = lambda n: f"yimg_i-img1200x{n}.jpg"
P.source(
    "U5_ROW",
    y_("1200-178299015877738cgsgw35"),
    title="Used unit of 09/2019, switched off: top row of keys, tile and pads close up",
    tag="photo",
    tol=0.3,
)
P.source(
    "U5_SIDE",
    y_("1200-17829901588723siuppy35"),
    title="The same unit: right column of keys, pads, edge of the case, switched off",
)
P.source(
    "U5_LOW", y_("1200-17829901586851mpyvr635"), title="The same unit low from the front: pads above the case, plain front wall"
)
P.source("U5_BOT", y_("1200-17829901585898ecr3yb35"), title="The same unit from below")
P.source("U5_CABLE", y_("1200-1782990159068764dgps35"), title="The cable of that unit")
P.source(
    "U3_BOT", y_("802-17915183401531mpj47o54721"), title="Used unit of 07/2020: underside and the plain front wall in one picture"
)
P.source(
    "U3_GLOSS", y_("802-17915183430790e7xeib13171"), title="The same unit: gloss square and words on the underside, close up"
)
P.source("U1_FRONT", y_("1200-17962879564003glp4td36"), title="Used unit of 10/2019, front, a little from above")
P.source("U1_RIGHT", y_("1200-17962879566192bfdgzv36"), title="The same unit, right side")
P.source("U1_REAR", y_("1200-17962879568341a972yf36"), title="The same unit, rear")
P.source("U1_LEFT", y_("1200-17962879570507e4ahgd36"), title="The same unit, left side")
P.source("U1_TOP", y_("1200-179628795618202e3ibr36"), title="The same unit from above, switched off")
P.source("U1_BOT", "yimg_i-img1080x1080-17962879617013tefjzz34.jpg", title="The same unit: four pictures of the underside in one")
P.source(
    "U2_TILE",
    y_("1200-17930822150036zwyil31658"),
    title="Used unit of 11/2022, rear right corner: tile, keys and pads switched off",
)
P.source("U2_RIM", y_("1200-17930822136674pejvqh1658"), title="The same unit: edge of the rubber frame above the plate, close up")
P.source(
    "U2_BOX",
    y_("1200-17930822134372uu4pi41658"),
    title="The same unit: everything from the box, both ends of the cable",
    tag="photo",
    tol=0.8,
)
P.source(
    "BON_ROW",
    "bonedo_Novation_LauchnpadX_02_navigate-1024x614.jpg",
    title="bonedo close-up: rear left corner, lit and unlit pads",
)
P.source("BON_UP", "bonedo_Novation_LauchnpadX_01_Test_Aufmacher.jpg", title="bonedo photo: unit standing upright, 4,962 px")
P.source("BON_C1", "bonedo_Novation_LauchnpadX_all_0000_Custom1-1024x614.jpg", title="bonedo photo: all pads lit in four colours")
P.source(
    "DESK",
    "cdm_lpx-makeityours-desk-1086-780-1024x735.png",
    title="Maker photo: unit in use, cable plugged in, seen from its rear",
)
P.source(
    "GTOP",
    "guide-en-p08-top-2384px.png",
    title="Maker photo out of the user guide p.8, straight from above, eight strong colours and white pads, 2,384 px",
)
P.source("GREAR", "guide-en-p09-rear-2384px.png", title="Maker photo out of the user guide p.9, straight from behind, 2,384 px")
UG, PRG = "launchpad_x_user_guide_v2_en.pdf", "Launchpad_X_-_Programmers_Reference_Manual.pdf"
for pg, ti in (
    (3, "features and what is in the box"),
    (8, "hardware overview, top"),
    (9, "hardware overview, rear"),
    (12, "arrow keys in Session mode"),
    (13, "mixer keys and their colours"),
    (14, "faders and their colours"),
    (17, "Note mode"),
    (20, "Note mode settings"),
    (24, "Custom modes"),
    (29, "settings menu"),
    (30, "LED settings: 8 levels of brightness"),
    (31, "velocity settings"),
    (32, "aftertouch settings"),
    (34, "Live, Programmer and Legacy mode"),
):
    P.source(f"G{pg}", UG, page=pg, title=f"User guide v2 p.{pg}: {ti}")
for pg, ti in (
    (10, "numbers of all pads, keys and the sign; cut pads drawn"),
    (12, "palette of 128 colours"),
    (13, "static, flashing and pulsing lights"),
    (18, "Session layout"),
    (25, "brightness and velocity"),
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

R_ = lambda v, how=None, tol=0.05, src="RENDERS": photo(v, src, how, tol)
T_ = lambda v, how=None, tol=0.08, src="REAL": photo(v, src, how, tol)
B_ = lambda v, how=None, tol=0.1, src="BOTTOM+T_BOT": photo(v, src, how, tol)
rnd = lambda o, n=3: [rnd(q, n) for q in o] if isinstance(o, (list, tuple)) else round(float(o), n)

# ==== colours, read off the pictures ==========================================================================================================
CASE, PRINT, PADOFF, BODYOFF, ORANGE, UNDER, GLOSS = "#2a2a2e", "#1f1e21", "#e4e6e0", "#c3ccd0", "#eb441a", "#242328", "#050507"
SIGN_LIT, WORD_LIT, RIM_LIT, TRI_OFF, CHEV_OFF, WORD_OFF, TILE, SQUARE, REARINK = (
    "#f5fefe",
    "#eafdfe",
    "#d5eefe",
    "#96a3ab",
    "#747879",
    "#6f7070",
    "#0b0b0e",
    "#cdd6da",
    "#dfe7ee",
)

# ==== body ===================================================================================================================================
W, D = pub(241, "MAKER"), pub(241, "MAKER")
H = R_(16.15, "top face above the lower side of the rubber, straight from behind", 0.08, "RENDERS+REAR")
HF, BASE, EDGE_Z, UNDER_Z, TOP_ = (
    16.15,
    3.886,
    4.40,
    0.95,
    1.74,
)  # top face; lower rim of the upper shell; where wall and rim would meet; flat underside: mm above the desk; pads and keys above the top face
FOOT = est(
    UNDER_Z,
    "flat underside against the desk: the slanted rim ends at 0.95 in the rear view; how far the field inside the rubber lies above the desk is in no picture",
    0.4,
)
P.identity = dict(
    brand="Novation",
    model="Launchpad X",
    maker="Focusrite Audio Engineering Ltd. (print on the underside)",
    category="pad controller",
    article="NOVLPD12 (in the approval number on the underside)",
    year_released=tp(2019, "DEALER", "on sale since October 2019; date 08/2019 on the photographed unit"),
    status="on sale",
    designed_in="England (underside)",
    made_in="China (underside)",
    naming='Show as "in the style of a 64-pad grid controller"; never as the maker\'s product.',
    colours=["black, orange rubber below"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_(1.1, "upright edges; 1.25 on the real unit", 0.2, "TOP+BOTTOM+T_TOP"),
    published=dict(
        width_mm=pub(241, "MAKER"),
        depth_mm=pub(241, "MAKER"),
        height_mm=pub(17.5, "MAKER", "pads included; our list says 17, rounded down"),
        weight_g=tp(820, "DEALER", "0.82 kg"),
    ),
    measured=dict(
        total_height_mm=T_(
            17.89, "tops of pads and keys above the desk with the height of the pads of the real unit", 0.12, "RENDERS+REAL"
        ),
        total_height_render_mm=R_(17.72, "the same on the maker's render, pads 1.57 above the case", 0.05),
        widest_edge_above_desk_mm=R_(4.62, "lower end of the upright walls, where the rounding begins", 0.08, "RENDERS+REAR"),
        seam_above_desk_mm=R_(3.82, "middle of the dark seam on the slanted rim", 0.08, "REAR+BOTTOM"),
        top_face_w_mm=R_(240.53, "the walls lean in by 0.235 mm on each side", 0.06),
        pad_field_pitch_mm=R_(24.0594, "pads and keys, both directions; 24.06 on the real unit", 0.003, "RENDERS+REAL"),
    ),
    feet=dict(count=1, kind="one flat square rubber frame", outer_mm=218.04, inner_mm=184.3, centres_mm=[[120.5, 120.5]]),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=CASE,
        legend_color=WORD_LIT,
        legend_dim_color=WORD_OFF,
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.55,
        edge_round_mm=0.3,
    ),
    note="Seen from the side: an upright wall 11.5 mm high that leans in by 1.2 degrees, below it a rim that slants in at 17.3 degrees over 11 mm down to the flat underside, then the edge of the orange rubber frame that carries the unit. The case seems to float above the desk.",
)
P.materials = [
    dict(
        part="case, both shells",
        material="plastic (est)",
        finish="very fine even grain, matt black, neutral; only edges and the slanted rim catch the light",
        color=CASE,
        src="T_TOP+T_REAR",
        note="#232122 to #303135 straight from above, walls #2f2a30; #484850 in the brighter light of the renders",
    ),
    dict(
        part="pads",
        material="translucent silicone (est)",
        finish="milky white with a slight warm tone, matt, soft edges",
        color=PADOFF,
        src="T_TOP+U5_ROW+U1_TOP",
        note="mean of five photos of real units, each set against the white beside it: from #c1cacf in the shop photo to #f6f7ef in daylight",
    ),
    dict(
        part="keys",
        material="translucent body with a black printed top (est)",
        finish="print satin black; the free edge and the sides are cool light grey, clearly cooler than the pads, and glow",
        color=PRINT,
        src="U5_ROW+U5_SIDE+T_TOP",
        note=f"body {BODYOFF} when off",
    ),
    dict(
        part="rubber frame",
        material="rubber (est)",
        finish="matt orange",
        color=ORANGE,
        src="T_BOT+BOTTOM",
        note="#e83f16 to #f65123 on the real unit, #dc532d on the render",
    ),
    dict(
        part="tile with the maker's sign",
        material="clear or smoked plastic (est)",
        finish="high gloss black, bright bevelled edge; mirrors the room: dark grey #373b43 under a lamp",
        color=TILE,
        src="U5_ROW+T_TOP+MR_TILE",
    ),
    dict(
        part="sign field and prints on the underside",
        material="print or polished mould (est)",
        finish="gloss black on the matt dark grey plate",
        color=GLOSS,
        src="T_BOT+BOTTOM",
    ),
]
P.specs = dict(
    pads="64, velocity and polyphonic aftertouch (MAKER)",
    keys="16 square buttons round the pads, all lit (MAKER)",
    lights="81 RGB LEDs (MAKER) = 64 pads + 16 keys + the sign",
    brightness="8 levels (G30)",
    colours="palette of 128 (R12), or free RGB",
    velocity="on or off, three curves (G31)",
    aftertouch="per pad, per channel or off (G32)",
    socket="USB-C, bus powered (MAKER)",
    lock="Kensington MiniSaver slot (MAKER)",
    weight_g=820,
    in_the_box="unit, USB-C to USB-A cable (G3)",
)
P.io = [dict(panel="rear", what="USB-C: data and power", count=1), dict(panel="rear", what="Kensington lock slot", count=1)]

# ==== crop boxes for the references, from the solved cameras ======================================================================================
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{f}.json"))
    for k, f in dict(
        TOP="top",
        HERO="hero",
        REARHI="rearhigh",
        LEFT="left",
        RIGHT="right",
        REAR="rear",
        T_FRONT="photo-front",
        T_FL="photo-left",
        T_FR="photo-right",
        T_REARHI="photo-rearhigh",
        T_TOP3="photo-top",
    ).items()
}
MAPS = json.load(open(f"{RAW}/work/plane-maps.json"))
LOW = dict(BOTTOM=(2400, 2400), T_BOT=(3000, 2988), T_TOP=(6912, 6901), T_REAR=(3000, 294))


def px(key, x, y, z):
    m = "T_REAR.wall" if key == "T_REAR" else key
    if m in MAPS:
        v = (x, z, 1) if key == "T_REAR" else (x, y, 1)
        q = [sum(r[i] * v[i] for i in range(3)) for r in MAPS[m]]
        return q[0] / q[2], q[1] / q[2]
    c = CAMS[key]
    b = [x - 120.5 - c["camera_position_mm"][0], 120.5 - y - c["camera_position_mm"][1], z - c["camera_position_mm"][2]]
    q = [sum(r[i] * b[i] for i in range(3)) for r in c["rotation"]]
    u, v = c["focal_px"] * q[0] / q[2], c["focal_px"] * q[1] / q[2]
    k = 1 + c.get("lens_k1", 0) * (u * u + v * v) / 1800**2
    return c["centre_px"][0] + u * k, c["centre_px"][1] + v * k


def crop(key, x0, y0, x1, y1, z0=HF, z1=HF + 1.7, pad=None):
    f = LOW[key] if key in LOW else CAMS[key]["frame"]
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
PITCH = 24.0594
K = lambda i: round(
    120.5 + (i - 4) * PITCH, 3
)  # columns 0 to 8 and rows 0 to 8 share one grid, centred on the case; row 0 = top keys, column 8 = right keys
g = lambda v: R_(
    v,
    "one grid of 24.0594 mm for pads, keys, tile and openings, centred on the case; the real unit agrees within 0.05",
    0.04,
    "RENDERS+REAL",
)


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
SIDE, OPEN, OPENR, CUT_PAD, CUT_OPEN = (
    20.65,
    21.77,
    0.72,
    11.80,
    12.27,
)  # pads and keys, their openings; middle of a centre pad to its cut face, the same for its opening
CENTRE = {
    (3, 4): 0,
    (4, 4): 90,
    (4, 5): 180,
    (3, 5): 270,
}  # the four middle pads: column, row -> turn that brings the cut corner to the middle of the field
HOLES = [
    (
        cut_square(OPEN / 2, CUT_OPEN, 0.6, K(i) - 120.5, K(j) - 120.5, CENTRE[i, j])
        if (i, j) in CENTRE
        else rrect(OPEN, OPEN, OPENR, K(i) - 120.5, K(j) - 120.5)
    )
    for j in range(9)
    for i in range(9)
]
up = lambda z: round(z - BASE, 3)  # heights inside the upper shell count from its lower rim
lev = lambda l: round(HF + l, 3)  # level against the top face -> mm above the desk
SLANT = math.tan(math.radians(17.3))
WALL = [[0, -4], [0, up(4.62)]] + [
    [round(0.235 + 0.3 * (1 - math.cos(math.radians(a))), 3), up(15.85 + 0.3 * math.sin(math.radians(a)))]
    for a in (0, 22.5, 45, 67.5, 90)
]
rim = [
    [124, up(4.62)],
    [120.5, up(4.62)],
    [120.474, up(4.498)],
    [120.401, up(4.397)],
    [120.289, up(4.334)],
    [108, round(up(4.334) - 12.289 * SLANT, 3)],
    [108, -14],
    [124, -14],
]  # lower edge of the wall rounded 0.3, then the slant
USB, SLOT = (216.94, 8.99), (24.23, 9.60)  # x, height above the desk
SHELL = [dict(xy=rrect(247, 247, 1), holes=HOLES, h=18, at=[0, 0, -4], within=dict(inset=WALL, w=241, d=241, r=1.1), round=0.25)]
SHELL += [dict(pts=rim, d=300, turn=t_, cut=True) for t_ in (0, 90, 180, 270)]
SHELL += [
    dict(box=[254, 254, 20], at=[0, 0, -20], cut=True),
    dict(box=[237, 237, up(lev(-2.0)) + 1], r=0.4, at=[0, 0, -1], cut=True),
]
SHELL += [
    dict(
        inset=[[-0.06, -0.1], [0, 0], [0.33, 0.5], [0.33, 4]],
        w=8.94,
        d=3.355,
        r=1.4,
        at=[round(USB[0] - 120.5, 3), -120.41, up(USB[1])],
        axis=[0, 1, 0],
        cut=True,
    ),
    dict(box=[7.07, 3.155, 5], r=0.55, at=[round(SLOT[0] - 120.5, 3), -122, up(SLOT[1])], axis=[0, 1, 0], cut=True),
]
P.part(
    "case_shell",
    "Upper case: top face, four walls and the first 1.65 mm of the slanted rim",
    "chassis",
    dict(
        w=pub(241, "MAKER", "widest place, lower end of the walls"),
        d=pub(241, "MAKER", "the same from front to rear"),
        h=R_(12.26, "lower rim at the seam to the top face", 0.1, "REAR+BOTTOM"),
    ),
    dims=dict(
        top_face_w=R_(240.53, "between the top edges", 0.06),
        wall_h=R_(11.53, "top face down to where the lower rounding begins", 0.08, "RENDERS+REAR"),
        wall_lean_deg=R_(1.2, "the walls lean in by 0.235 mm", 0.1),
        top_edge_r=R_(0.3, "rounding of the top edge", 0.1, "RENDERS+T_FRONT"),
        upright_edge_r=R_(1.1, "four upright edges seen from above; 1.25 on the real unit", 0.2, "TOP+BOTTOM+T_TOP"),
        lower_edge_r=R_(0.3, "where wall and slanted rim meet", 0.1, "REAR+BOTTOM"),
        rim_angle_deg=R_(17.3, "slanted rim against the desk", 0.5, "REAR"),
        rim_part_w=B_(1.65, "part of the slanted rim that belongs to this shell, seen from below", 0.08),
        seam_w=B_(0.45, "dark line all round, 1.65 to 2.10 mm in from the edge", 0.08),
        seam_depth=est(0.8, "black in every picture", 0.4),
        wall_thickness=est(2.0, "usual moulded wall; hidden", 0.6),
        top_thickness=est(2.0, "taken like the wall; the openings show black all the way", 0.6),
        hole_pitch=R_(PITCH, "both directions, 9 x 9 openings; 24.06 on the real unit", 0.003, "RENDERS+REAL"),
        first_hole_x=R_(K(0), "middle", 0.04),
        first_hole_y=R_(K(0), "middle", 0.04),
        opening_w_square=R_(
            OPEN, "openings of pads, keys and tile; the bars on the real unit agree within 0.1", 0.06, "RENDERS+T_TOP"
        ),
        opening_r_square=R_(OPENR, "their corners", 0.1, "TOP+HERO"),
        opening_rim_r=T_(0.25, "soft edge of every opening: a faint light line about 0.3 wide", 0.1, "T_TOP+T_PADS"),
        bar_between_pads=R_(2.29, "panel left between two openings", 0.06, "RENDERS+T_TOP"),
        cut_leg=R_(4.42, "corner taken off the openings of the four middle pads", 0.12, "TOP+HERO+T_PADS"),
        usb_recess_w=R_(8.94, "x 212.47 to 221.41 at the wall", 0.08, "REAR+REARHI"),
        usb_recess_h=R_(3.355, "z 7.32 to 10.67 at the wall", 0.06, "REAR+REARHI"),
        usb_recess_r=R_(1.4, "its corners", 0.2, "REAR"),
        usb_hole_w=R_(8.27, "floor of the slanted edge", 0.08, "REAR"),
        usb_hole_h=R_(2.82, "floor of the slanted edge", 0.08, "REAR"),
        usb_edge_depth=R_(
            0.5, "slanted edge of the hole: its floor shifts by 0.19 mm between two solved pictures", 0.15, "REAR+REARHI"
        ),
        lock_slot_w=R_(7.07, "x 20.69 to 27.76", 0.05, "REAR+REARHI+T_REAR"),
        lock_slot_h=R_(3.155, "z 8.02 to 11.18", 0.05, "REAR+REARHI+T_REAR"),
        lock_slot_corner_r=R_(0.55, "four corners", 0.1, "REAR+T_REAR"),
    ),
    profile=dict(
        kind="solids",
        what="one moulding: block with leaning walls and rounded top edge; 81 openings with soft rims, lower edge rounded, slanted lower rim, hollow inside, USB-C and lock slot cut through the rear wall. Heights count from its lower rim, 3.89 mm above the desk",
        base="lower rim, z 3.89",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=SHELL,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=CASE,
    finish="very fine even grain, matt black; the top edge shines as a thin light line, the slanted rim reflects the desk",
    detail=[
        "Front, left and right wall are plain: no print, no socket, no screw. There is no switch: the unit starts when USB is plugged in.",
        "Top face, walls and the first 1.65 mm of the slanted rim are one piece; no line between top and walls.",
        "81 openings in one 9 x 9 grid: 64 pads, 16 keys, the tile with the sign.",
        "The gap round pads and keys is 0.56 mm; it looks black, or takes the colour of a lit neighbour.",
        "The openings of the four middle pads have their inner corner cut at 45 degrees like the pads, so the panel forms a small square standing on its tip in the middle of the field, 9.5 mm from cut to cut.",
        "Dust shows at once on the grain in close-ups.",
    ],
    refs=seen("front and right wall", (0, 0, 241, 241), "RIGHT", "T_FR", z0=0)
    + seen("front and left wall", (0, 0, 241, 241), "LEFT", "T_FL", z0=0)
    + seen("rear wall with its openings", (0, 0, 241, 0), "REAR", "T_REAR", z0=2, z1=HF)
    + [
        ("T_PADS", "openings, their soft rims and the gap at 89 px per mm"),
        ("T_EDGE", "top edge, rear wall, bars between the keys"),
        ("U3_BOT", "plain front wall below the words of the underside"),
        ("U1_RIGHT", "plain right wall"),
        ("U1_LEFT", "plain left wall"),
        ("U1_FRONT", "plain front wall"),
    ],
    build=[
        "Rounded square 241 mm wide at z 4.62, walls leaning in by 1.2 degrees up to z 16.15, top edge rounded 0.3 mm.",
        "Cut the 9 x 9 openings (21.77 mm, corner 0.72 mm, pitch 24.0594 mm); cut the inner corner of the four middle ones at 45 degrees; round their rims 0.25 mm.",
        "Cut the lower side: edge rounded 0.3 mm, slanted rim at 17.3 degrees, upright cut 1.65 mm in from the edge.",
        "Hollow it, 2 mm walls.",
        "Cut the USB-C hole with its slanted edge and the lock slot.",
    ],
    unknown=["kind of plastic", "thickness of walls and top", "ribs, posts and screws inside"],
)

# ==== the case: lower plate, sign, rubber ===============================================================================================================
P.part(
    "case_bottom",
    "Lower case: slanted rim and flat underside",
    "plate",
    dict(
        w=B_(236.8, "outer side at the seam", 0.1),
        d=B_(236.8, "outer side at the seam", 0.1),
        h=R_(2.80, "flat underside to the seam", 0.1, "REAR+BOTTOM"),
    ),
    dims=dict(
        corner_r=B_(0.6, "corners at the seam; the four slants meet in sharp mitres", 0.3),
        flat_w=B_(218.85, "where the slanted rim ends at the groove of the rubber", 0.15),
        rim_angle_deg=R_(17.3, "the same slope as the rim of the upper case", 0.5, "REAR"),
        channel_outer_w=B_(218.85, "dark gap 0.4 round the rubber", 0.15),
        channel_inner_w=B_(183.5, "dark gap 0.4 inside the rubber", 0.15),
        channel_inner_r=B_(0.4, "corners of the field inside", 0.2),
        channel_depth=est(1.0, "the rubber hides it", 0.5),
        field_above_desk=est(UNDER_Z, "taken level with the rim outside the rubber", 0.4),
        sign_field_w=B_(55.8, "square gloss field, middle of the underside; 56.2 with its edge on the real unit", 0.2),
        sign_field_corner_r=B_(4.4, "four corners", 0.3),
        sign_field_depth=est(0.2, "a thin dark and a thin light line run round it", 0.15),
    ),
    profile=dict(
        kind="solids",
        what="flat pyramid with a square channel for the rubber and a shallow square field for the sign; heights from the flat underside",
        base="flat underside, z 0.95",
        c="photo",
        src="BOTTOM+T_BOT+REAR",
        tol=0.12,
        solids=[
            dict(inset=[[8.98, 0], [0, 2.80]], w=236.8, d=236.8, r=0.6),
            dict(inset=[[0.08, 2.7], [0.08, 4.2]], w=236.8, d=236.8, r=0.4),
            dict(xy=rrect(218.85, 218.85, 0.5), holes=[rrect(183.5, 183.5, 0.4)], h=1.1, at=[0, 0, -0.1], cut=True),
            dict(box=[55.8, 55.8, 0.4], r=4.4, at=[0.05, -0.12, -0.2], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=UNDER,
    finish="matt, the same grain as the case, dark grey",
    detail=[
        "No screw, no vent, no label and no separate foot is to be seen on the underside of eight units: whatever holds the case together lies under the rubber or inside.",
        "All words and marks are printed in gloss black on the matt plate: hard to see straight on, clear at an angle.",
        "A real unit also carries a light warm grey square code, a 14-character number and a date (month/year) near the rear edge of the field, different on every unit.",
        "The rear edge is at the top of the words: on U3_BOT the wall below the words is plain, so it is the front wall.",
    ],
    refs=[(k, "whole underside", crop(k, 0, 0, 241, 241, 0, 0)) for k in ("BOTTOM", "T_BOT")]
    + [
        ("U3_BOT", "underside of a used unit with the front wall"),
        ("U5_BOT", "underside of a second used unit"),
        ("U1_BOT", "underside of a third used unit, four pictures"),
        ("REAR", "slanted rim, seam and rubber from behind", crop("REAR", 0, 0, 241, 0, 0, 6)),
        ("T_REAR", "the same on a real unit", crop("T_REAR", 0, 0, 241, 0, 0, 6)),
    ],
    build=[
        "Square 236.8 mm wide at the seam, sides slanting in at 17.3 degrees down to 218.85 mm.",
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
    dict(
        w=B_(218.04, "outer edge, four sides", 0.3, "BOTTOM+REAR"),
        d=B_(218.04, "outer edge, four sides", 0.3, "BOTTOM+REAR"),
        h=FOOT,
    ),
    dims=dict(
        inner_w=B_(184.3, "window", 0.3, "BOTTOM"),
        band_w=B_(16.87, "outer to inner edge; 16.98 on the real unit", 0.12),
        outer_corner_r=B_(0.6, "four corners", 0.3),
        inner_corner_r=B_(0.35, "four corners", 0.15),
        contact_w=R_(212.9, "the lower outer edge slants in by 2.6 mm in line with the rim of the case", 0.3, "BOTTOM+REAR"),
        upright_part_h=R_(0.15, "between the slant and the case", 0.1, "REAR"),
        hidden_part_h=est(0.75, "let into the channel of the lower case", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="flat square frame, lower outer edge slanted; heights from the desk; the part above 0.95 is let into the lower case",
        base="desk",
        c="photo",
        src="BOTTOM+REAR+T_BOT",
        tol=0.15,
        solids=[
            dict(inset=[[2.6, 0], [0, 0.80], [0, 1.7]], w=218.04, d=218.04, r=0.6),
            dict(box=[184.3, 184.3, 4], r=0.35, at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour=ORANGE,
    finish="matt, even, no grain or tread to be seen",
    detail=[
        "One closed frame, 16.9 mm wide, the same on all four sides, its lower outer edge slanted.",
        "Seen from the side it is a thin orange line far under the black case; from normal viewing height it is hidden.",
        "On the photographed real unit it stands out about 1.25 mm instead of 0.95.",
    ],
    refs=[(k, "orange frame, one corner", crop(k, 8, 8, 50, 50, 0, 0)) for k in ("BOTTOM", "T_BOT")]
    + [
        ("U2_RIM", "edge of the frame above the plate, close up"),
        ("U5_BOT", "orange frame of a used unit"),
        ("REAR", "orange line under the rear edge", crop("REAR", 0, 0, 241, 0, 0, 4)),
        ("T_REAR", "orange line under the rear edge", crop("T_REAR", 0, 0, 241, 0, 0, 4)),
    ],
    build=["Extrude the square frame.", "Slant the lower outer edge by 2.6 mm over 0.8 mm."],
    unknown=["glued or clipped in", "whether screws lie under it"],
)
P.part(
    "gloss_field",
    "Gloss square with the maker's sign, underside",
    "label",
    dict(
        w=B_(55.6, "fills the sunk field", 0.2),
        d=B_(55.6, "fills the sunk field", 0.2),
        h=est(0.03, "gloss floor of the sunk field", 0.02),
    ),
    dims=dict(corner_r=B_(4.3, "four corners", 0.3), sunk=est(0.2, "as the field in the plate", 0.15)),
    profile=dict(
        kind="solids",
        what="thin film on the floor of the sunk field",
        base="floor of the field",
        c="photo",
        src="BOTTOM+T_BOT",
        tol=0.15,
        solids=[dict(box=[55.6, 55.6, 0.03], r=4.3)],
    ),
    look=dict(type="label"),
    material="polished mould or printed ink (est)",
    colour=GLOSS,
    finish="high gloss black; the sign in it is matt",
    printed=["the maker's sign: leave blank"],
    detail=["Lies in the middle of the underside.", "Mirrors a lamp like glass."],
    refs=[(k, "gloss square", crop(k, 90, 90, 151, 151, 0, 0)) for k in ("BOTTOM", "T_BOT")]
    + [("U3_GLOSS", "gloss square of a used unit, close up"), ("U5_BOT", "gloss square of a used unit")],
    build=["Rounded square, black, roughness 0.05; no sign."],
)

# ==== pads and keys ========================================================================================================================================
SQ = R_(SIDE, "sides of pads and keys in five renders; the bars between them agree on the 6,912 px photo", 0.05, "RENDERS+T_TOP")
TOPH = T_(TOP_, "tops above the panel: keys 1.75, pads 1.74 in five solved photos; the maker's render has 1.57", 0.06)
CORNER = R_(0.5, "corners seen from above", 0.1, "TOP+HERO+T_PADS")
PADSOFT, KEYSOFT = T_(0.5, "soft top edge of the pads", 0.2, "T_PADS+HERO+LEFT"), T_(
    0.25, "top edge of the keys, crisper than on the pads", 0.1, "U5_SIDE+HERO+LEFT"
)
DOWN = -2.6
BELOW = est(2.6, "the body goes on below the panel; its lower end is hidden", 1.5)
OPS = dict(
    opening_w=R_(OPEN, "opening in the top face", 0.06, "RENDERS+T_TOP"),
    opening_d=R_(OPEN, "opening in the top face", 0.06, "RENDERS+T_TOP"),
    opening_corner_r=R_(OPENR, "opening", 0.1, "TOP+HERO"),
    gap=R_(0.56, "dark gap all round", 0.05, "RENDERS+T_TOP"),
    side_below_panel=BELOW,
)
PADLIGHT = dict(
    colour="any (RGB)",
    where="whole pad from one LED under its middle: a light round spot about 8 mm wide, falling off softly to the edges, darkest in the corners; the sides and the gap glow too",
    off=PADOFF,
    table="light_states.pad_falloff",
)
PADMOVE = dict(
    kind="press",
    axis="z",
    travel_mm=est(0.5, "a stiff silicone pad on a pressure sensor; no figure is published", 0.4),
    senses="velocity and pressure of every single pad (MAKER)",
)
PADMAT = dict(
    material="translucent silicone rubber (est)",
    colour=PADOFF,
    finish="milky, matt, slightly warm white",
    light=PADLIGHT,
    motion=PADMOVE,
)
PLOOK = dict(type="performance_pad", style="pad_rgb", cap_color=PADOFF)
PADTXT = [
    "Off, the pad is plain milky white, by far the lightest thing on the unit; it looks warmer than the cool grey bodies of the keys.",
    "The top is flat with upright sides and a soft edge; only the light makes it look domed.",
    "Lit, a band about 2.2 mm wide along the edges looks a little different from the middle: the wall of the hollow cap (est).",
]
PADREF = lambda i, j: seen("pad", (K(i) - 12, K(j) - 12, K(i) + 12, K(j) + 12), "TOP", "T_TOP", "T_FL")
PBODY = dict(inset=soft(TOP_, 0.5, DOWN), w=SIDE, d=SIDE, r=0.5, colour=PADOFF, glow=0.2)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=dict(OPS, top_edge_r=PADSOFT),
    profile=dict(
        kind="solids",
        what="upright square block with a soft top edge; height 0 is the top face of the case, the block goes on below it",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[PBODY],
    ),
    look=PLOOK,
    detail=PADTXT + ["52 pads are this plain one."],
    refs=PADREF(1, 1)
    + [
        ("T_PADS", "lit pads close up"),
        ("U5_ROW", "pads switched off"),
        ("U5_LOW", "height of the pads above the case, low from the front"),
        ("MR_MID", "lit pads, soft edges"),
        ("BON_ROW", "lit and unlit pads side by side"),
    ],
    build=[
        "Rounded square block, upright sides, 0.5 mm soft top edge.",
        "Give it subsurface scattering and one small light under the middle; the falloff table is in light_states.",
    ],
    unknown=["hardness", "travel", "whether the pads hang together as one rubber sheet inside"],
    **PADMAT,
)
P.part(
    "pad_dot",
    "Pad with a small dot to feel",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=dict(
        OPS,
        top_edge_r=PADSOFT,
        dot_dia=T_(1.25, "small round bump in the middle of the pad", 0.25, "T_TOP"),
        dot_h=est(0.15, "as on the smaller sister unit; no picture shows it from the side", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="the plain pad with a small round bump in the middle",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.1,
        solids=[
            PBODY,
            dict(
                rz=[[0.625, -0.03], [0.625, 0.01], [0.55, 0.07], [0.32, 0.13], [0, 0.15]],
                at=[0, 0, TOP_],
                colour=PADOFF,
                glow=0.2,
            ),
        ],
    ),
    look=PLOOK,
    detail=PADTXT[:2]
    + [
        "Eight pads carry the dot: they mark the corners of a 4 x 4 and a 6 x 6 field round the middle.",
        "The maker's renders show no dots; the real units of 08/2019 and 09/2019 have them.",
        "Straight from above the dot is only a faint point; on a lit pad a tiny ring.",
    ],
    refs=seen("dot in the middle of a pad", (K(2) - 6, K(3) - 6, K(2) + 6, K(3) + 6), "T_TOP", "T_TOP3")
    + [("U5_ROW", "faint dot on the seventh pad of the second row"), ("T_PADS", "dot on a lit pad, top middle")],
    build=["As the plain pad.", "Add a dome 1.25 mm wide and 0.15 mm high in the middle."],
    same_as="pad, plus the dot",
    unknown=["height of the dot"],
    **PADMAT,
)
P.part(
    "pad_centre",
    "Middle pad with one cut corner",
    "pad",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=dict(
        OPS,
        top_edge_r=PADSOFT,
        cut_leg_w=R_(3.97, "side taken off at the corner", 0.08, "TOP+HERO+T_PADS"),
        cut_leg_d=R_(3.97, "the same", 0.08, "TOP+HERO+T_PADS"),
        cut_angle_deg=R_(45, "straight cut", 1, "TOP+T_TOP"),
        middle_to_cut=R_(CUT_PAD, "middle of the pad to the cut face", 0.06, "TOP+HERO"),
        opening_cut_leg=R_(4.42, "the opening is cut parallel, 0.47 mm outside the pad", 0.12, "TOP+T_PADS"),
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
                h=round(TOP_ - DOWN, 2),
                at=[0, 0, DOWN],
                round=0.4,
                colour=PADOFF,
                glow=0.2,
            )
        ],
    ),
    look=dict(PLOOK, outline_xy=[[0, 0], [20.65, 0], [20.65, 16.68], [16.68, 20.65], [0, 20.65]]),
    detail=PADTXT
    + [
        "The cut corners of the four middle pads face each other and leave a black square on its tip.",
        "In the gap at the cut a small lighter step of the pad body shows below the panel (T_PADS).",
    ],
    refs=seen("the four middle pads", (K(3) - 11, K(4) - 11, K(4) + 11, K(5) + 11), "TOP", "T_TOP", "HERO", "T_FRONT")
    + [
        ("T_PADS", "cut corners close up, 89 px per mm"),
        ("MR_MID", "cut corners, lit"),
        ("R10", "maker's drawing of the grid with the cut pads"),
    ],
    build=[
        "As the plain pad, then cut one corner at 45 degrees, 11.8 mm from the middle.",
        "Turn it so that the cut faces the middle of the field.",
    ],
    same_as="pad, one corner cut",
    **PADMAT,
)
PRINTW = T_(
    19.35,
    "black square on the real unit: 19.31 in five solved photos, 19.39 on T_TOP; the maker's render has 19.66",
    0.06,
    "REAL+T_TOP",
)
KEYLIGHT = dict(
    colour="any (RGB)",
    where="sign or word, the free edge 0.65 mm wide round the black print, and the side walls: the sides are the brightest part seen from the front",
    off=f"edge and sides {BODYOFF}, triangles {TRI_OFF}, arrow heads {CHEV_OFF}, words {WORD_OFF}",
    on=RIM_LIT,
)
P.part(
    "key",
    "Square key with black printed top",
    "button",
    dict(w=SQ, d=SQ, h=TOPH, corner_r=CORNER),
    dims=dict(
        OPS,
        top_edge_r=KEYSOFT,
        print_w=PRINTW,
        print_d=PRINTW,
        print_corner_r=R_(0.05, "sharp corners", 0.05, "TOP+U5_ROW"),
        free_edge_w=T_(
            0.65,
            "light edge between print and side; 0.4 to 0.9 on real keys because the print sits up to 0.3 mm off",
            0.1,
            "REAL+T_TOP",
        ),
    ),
    profile=dict(
        kind="solids",
        what="the same body as a pad with a crisper edge, on it the black print as a thin square",
        base="top face",
        c="photo",
        src="RENDERS+REAL",
        tol=0.08,
        solids=[
            dict(inset=soft(TOP_, 0.25, DOWN), w=SIDE, d=SIDE, r=0.5, colour=BODYOFF, glow=0.35),
            dict(box=[19.35, 19.35, 0.03], r=0.05, at=[0, 0, TOP_ - 0.015], colour=PRINT),
        ],
    ),
    look=dict(type="button", style="framed", cap_color=PRINT, light=RIM_LIT),
    material="translucent silicone, black print on top (est)",
    colour=PRINT,
    finish="print satin black, a little darker and smoother than the case; fine scratches show on used units",
    detail=[
        "Same body as the pads: keys and pads stand equally high.",
        "Black print covers the top except for a thin edge; signs and words are left free in it and light up with the edge.",
        "Off, the triangles stay visible, the arrow heads less, the words are dark grey.",
        "The light side walls show as a thick bright line under the black top, most of all from the front.",
        "On real keys the words sit up to 0.3 mm (Left 0.6) off the middle of the print, each key a little differently.",
    ],
    light=KEYLIGHT,
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "no figure is published", 0.3)),
    refs=seen("key Capture MIDI and the tile", (K(7) - 12, 12, 230, 37), "TOP", "T_TOP", "HERO", "T_REARHI")
    + seen("keys Volume to Send A", (K(8) - 12, K(1) - 12, K(8) + 12, K(3) + 12), "TOP", "T_TOP")
    + [
        ("U5_SIDE", "right column switched off"),
        ("U5_ROW", "top row switched off"),
        ("MR_KEYS", "lit keys low and close: glowing sides"),
        ("KM_MUTE", "thick light sides"),
        ("KM_NOTE", "keys straight from above"),
        ("T_KEYS", "keys of the top row from behind"),
    ],
    build=[
        "Body as the plain pad, light grey, translucent, 0.25 mm edge.",
        "Black square 19.35 mm on top, 0.03 mm thick, sign and word cut out of it.",
        "Emission on edge, sides, sign and word in the key colour.",
    ],
    unknown=["travel", "hardness"],
)
P.part(
    "logo_tile",
    "Gloss tile with the maker's sign (a light, not a key)",
    "lens",
    dict(
        w=T_(21.1, "tile", 0.1, "T_TOP+TOP"),
        d=T_(21.1, "tile", 0.1, "T_TOP+TOP"),
        h=est(1.5, "the body below its top is hidden", 1.0),
    ),
    dims=dict(
        OPS,
        gap=T_(0.33, "dark gap all round", 0.1, "T_TOP+TOP"),
        top_below_panel=R_(0.38, "the white square fits five pictures at this level", 0.05),
        edge_bevel=T_(0.2, "thin bright line on the edge", 0.1, "T_TOP+U5_ROW+TOP"),
        corner_r=T_(0.4, "tile", 0.2, "T_TOP"),
        lit_square_w=T_(15.17, "light square on the real unit; 13.8 on the maker's render", 0.06, "T_TOP"),
        lit_square_d=T_(15.17, "light square on the real unit; 13.8 on the maker's render", 0.06, "T_TOP"),
        lit_square_corner_r=T_(1.0, "light square", 0.15, "T_TOP"),
    ),
    profile=dict(
        kind="solids",
        what="flat gloss tile; the thin plate on it is the lit square of the sign",
        base="1.5 mm below its top",
        c="photo",
        src="RENDERS+T_TOP",
        tol=0.12,
        solids=[
            dict(box=[21.1, 21.1, 1.5], r=0.4, bevel=0.2, colour=TILE),
            dict(box=[15.17, 15.17, 0.01], r=1.0, at=[0, 0, 1.5], colour=SQUARE, glow=0.8),
        ],
    ),
    look=dict(type="lamp", style="square", color=SQUARE),
    material="clear or smoked plastic (est)",
    colour=TILE,
    finish="high gloss black that mirrors the room, thin bright line on the edge",
    printed=["the maker's sign, dark on the light square: leave blank"],
    light=dict(
        colour="any (RGB), white in most pictures",
        where="the square; the sign in it stays black",
        off="the square stays light grey (#cdcfcf) without light",
        number="CC 99 (R10)",
    ),
    refs=seen("tile with the sign", (K(8) - 12, 12, K(8) + 12, 37), "TOP", "T_TOP", "HERO", "T_REARHI")
    + [
        ("MR_TILE", "tile in its opening, lit, close up"),
        ("U2_TILE", "tile switched off"),
        ("U5_ROW", "tile switched off, straight on"),
    ],
    build=[
        "Square plate 21.1 mm, top 0.38 mm below the panel, 0.2 mm bevel, roughness 0.05, black.",
        "Light square 15.17 mm with 1 mm corners, soft emission; no sign.",
    ],
    unknown=["thickness", "whether the sign is printed behind the tile"],
)

# ==== sockets ================================================================================================================================================
wall = lambda shows, x0, z0, x1, z1, *k: [(q, shows, crop(q, x0, 0, x1, 0, z0, z1, pad=14)) for q in k]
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
        w=tp(8.34, "USBC", "standard mouth; the hole in the wall reads 8.27 at its floor"),
        hgt=tp(2.56, "USBC", "standard mouth; the hole in the wall reads 2.82 at its floor"),
        recess=est(0.7, "mouth behind the wall: the bright metal line on T_REAR lies just inside the hole", 0.3),
    ),
    dims=dict(
        shell_outside_w=tp(8.94, "USBC_GCT", "usual socket"),
        shell_outside_h=tp(3.16, "USBC_GCT", "usual socket"),
        shell_t=tp(0.3, "USBC_GCT", "usual socket"),
        tongue_w=R_(6.17, "light bar in the middle", 0.08, "REAR+REARHI"),
        tongue_h=R_(0.47, "light bar in the middle", 0.08, "REAR"),
        tongue_behind_wall=R_(2.0, "its place shifts by 0.72 mm between two solved pictures", 0.2, "REAR+REARHI"),
    ),
    profile=dict(
        kind="solids",
        what="metal shell, black tongue, dark bottom; height 0 is the mouth, the socket goes in from there",
        base="mouth of the socket",
        c="3p",
        src="USBC+USBC_GCT+REAR",
        tol=0.2,
        solids=tube(8.94, 3.16, 0.3, -6, 0, colour="#a9aaa4", metal=True)
        + [
            dict(xy=rrect(8.6, 2.8, 1.38, n=8), h=0.3, at=[0, 0, -6.1], colour="#0b0b0c"),
            dict(box=[6.17, 0.47, 4.7], r=0.1, at=[0, 0, -6], colour="#34363a"),
        ]
        + [
            dict(box=[0.25, 0.05, 4.3], at=[x, 0.25, -5.8], colour="#c9a56a", metal=True)
            for x in (-2.75, -1.75, -1.25, -0.75, -0.25, 0.25, 0.75, 1.25, 1.75, 2.75)
        ]
        + [dict(box=[1.8, 0.25, 0.3], at=[0, -1.1, -4.0], colour="#d8d2bd", metal=True)],
    ),
    look=dict(type="socket", style="usb_c"),
    material="metal shell, black plastic tongue",
    colour="#2a2a2d",
    finish="dark; the edge of the shell and the contacts catch the light",
    standard="usb_c_receptacle",
    detail=[
        "It sits behind a hole with rounded ends whose edge is slanted all round.",
        "On the real unit the edge of the metal mouth shines as a thin light line at the side and below; the tongue shows as a dark grey bar with contacts.",
        "A bent metal tab about 1.8 mm wide shines inside: at the top on the real unit, at the bottom on the maker's render.",
        "On four maker photos of real units the hole stands 0.3 mm nearer to the USB sign than on the render.",
    ],
    refs=wall("USB-C socket and its sign", 204, 6, 223, 12, "REAR", "T_REAR", "REARHI", "T_REARHI")
    + [("T_CORNER", "rear wall with the socket at an angle"), ("G9", "named in the guide (8)")],
    build=[
        "Hole 8.94 x 3.36 mm with 1.4 mm corners in the wall, edge slanted 0.33 mm over 0.5 mm.",
        "Shell as a flat tube with round ends 0.7 mm behind the wall, tongue 6.17 x 0.47 mm, 2 mm behind the wall.",
    ],
    unknown=["maker of the socket", "exact place of the mouth"],
)
P.part(
    "lock_slot",
    "Kensington lock slot",
    "socket",
    dict(
        w=R_(7.07, "x 20.69 to 27.76", 0.05, "REAR+REARHI+T_REAR"),
        hgt=R_(3.155, "z 8.02 to 11.18", 0.05, "REAR+REARHI+T_REAR"),
        recess=est(2.5, "a flat dark floor shows behind the slot, its depth does not", 1),
    ),
    dims=dict(corner_r=R_(0.55, "four corners", 0.1, "REAR+T_REAR"), standard_w=tp(7.0, "KSLOT"), standard_h=tp(3.0, "KSLOT")),
    profile=dict(
        kind="solids",
        what="dark floor behind the slot; the slot itself is cut into the case",
        base="wall",
        c="photo",
        src="REAR+T_REAR",
        tol=0.1,
        solids=[dict(box=[8.6, 4.6, 0.4], r=0.3, at=[0, 0, -3.0], colour="#151417")],
    ),
    look=dict(type="socket", style="kensington"),
    material="hole in the case, dark floor behind it",
    colour="#151417",
    finish="matt",
    standard="kensington_slot",
    detail=[
        "Rounded rectangle with a nearly sharp edge; no metal is to be seen.",
        "The maker names it a MiniSaver slot; it has the standard size.",
    ],
    refs=wall("lock slot and its sign", 18, 6, 33, 13, "REAR", "T_REAR", "REARHI", "T_REARHI")
    + [("U1_REAR", "rear wall of a used unit"), ("G9", "named in the guide (9)")],
    build=["Cut 7.07 x 3.16 mm with 0.55 mm corners through the wall; dark floor behind it."],
    unknown=["depth", "metal plate behind it"],
)
CB = lambda v, how, tol=0.8: photo(v, "U2_BOX", how + "; scale from the 12.0 mm wide USB-A plug beside it", tol)
P.part(
    "usb_cable",
    "USB-C to USB-A cable (loose, in the box)",
    "cable",
    dict(
        w=CB(10.7, "body of the USB-C plug"),
        d=CB(23.6, "USB-C plug and sleeve that stand out of the wall", 1.2),
        h=est(6.5, "usual thickness of a moulded USB-C plug; seen from above only", 1),
    ),
    dims=dict(
        plug_len=CB(17.0, "body of the USB-C plug"),
        sleeve_dia=CB(6.5, "bend relief"),
        sleeve_len=CB(6.6, "bend relief"),
        cable_dia=CB(3.6, "cable", 0.4),
        usb_a_body_w=CB(15.6, "body of the USB-A plug"),
        usb_a_body_len=CB(15.0, "body of the USB-A plug", 1.0),
        usb_a_metal_w=(
            std(12.0, "IEC 61076 USB-A plug") if "std" in globals() else est(12.0, "standard USB-A plug, used as the scale", 0.1)
        ),
        plug_corner_r=est(1.5, "soft long edges", 0.7),
    ),
    profile=dict(
        kind="solids",
        what="plug body, sleeve and the first 60 mm of cable; own y runs away from the unit",
        base="lower side of the plug",
        c="photo",
        src="U2_BOX+DESK",
        tol=0.8,
        solids=[
            dict(box=[10.7, 17.0, 6.5], r=1.0, at=[0, 8.5, 0], round=0.9),
            dict(cyl=[6.5, 6.6], at=[0, 17.0, 3.25], axis=[0, 1, 0]),
            dict(path=[[0, 23.6, 3.25], [0.3, 42, 3.2], [2, 62, 2.6], [6, 84, 2.0]], dia=3.6),
        ],
    ),
    look=dict(type="cable"),
    material="black plastic (est)",
    colour="#17181a",
    finish="satin; a small raised maker mark on the plug (leave blank)",
    detail=[
        "Black cable; the plugs of units from 2019 and 2022 have different bodies: longer and square-edged in 2019 (U5_CABLE), shorter and rounder in 2022 (U2_BOX, used here)."
    ],
    refs=[
        ("U2_BOX", "whole cable, both plugs"),
        ("U5_CABLE", "cable of a unit of 2019, close up"),
        ("DESK", "cable plugged into the unit"),
        ("MR_TILE", "plug at the rear edge"),
        ("G3", "list of what is in the box"),
    ],
    build=["Block with soft edges, short round sleeve, cable as a tube."],
    unknown=["length of the cable"],
)

# ==== placement ===============================================================================================================================================
P.place("case_shell", "case", 120.5, 120.5, R_(BASE, "lower rim of the upper shell at the seam", 0.08, "REAR+BOTTOM"))
P.place("case_bottom", "bottom", 120.5, 120.5, FOOT, parent="case")
P.place(
    "rubber_foot",
    "foot",
    B_(120.5, "middle of the underside", 0.1),
    B_(120.5, "middle of the underside", 0.1),
    0,
    parent="bottom",
)
P.place(
    "gloss_field",
    "bottom.gloss_field",
    B_(120.55, "middle of the underside", 0.1),
    B_(120.38, "middle of the underside", 0.1),
    est(1.15, "floor of the sunk field", 0.4),
    parent="bottom",
    face="bottom",
)
P.place(
    "usb_cable",
    "cable",
    217,
    0,
    5.7,
    rot=180,
    shown=False,
    note="loose piece in the box; at this place its plug would be pushed into the USB-C socket",
)
PADCOL = json.load(open(f"{RAW}/work/pad-colours.json"))  # colours of the pads on the maker's picture TOP
DOTS = {(1, 2), (6, 2), (2, 3), (5, 3), (2, 6), (5, 6), (1, 7), (6, 7)}
for j in range(1, 9):
    for i in range(8):
        n = 10 * (9 - j) + i + 1
        c = CENTRE.get((i, j))
        P.put(
            "pad_dot" if (i, j) in DOTS else "pad" if c is None else "pad_centre",
            f"pad.{n}",
            (g(K(i)), g(K(j))),
            "pads",
            f"Pad, row {9 - j} from the player, column {i + 1}",
            midi_note=n,
            photo_color=PADCOL[j - 1][i],
            scene="colour on the maker's picture TOP; off it is " + PADOFF,
            manual_ref="R10",
            **({} if c is None else dict(rot_deg=c)),
        )
TOPROW = (
    ("up", "Up", dict(cap_icon="arrow_up"), "Session mode: view up; Note mode: an octave up", "G12"),
    ("down", "Down", dict(cap_icon="arrow_down"), "Session mode: view down; Note mode: an octave down", "G12"),
    ("left", "Left", dict(cap_icon="arrow_left"), "Session mode: view left; Note mode: a semitone down", "G17"),
    ("right", "Right", dict(cap_icon="arrow_right"), "Session mode: view right; Note mode: a semitone up", "G17"),
    (
        "session",
        "Session",
        dict(label="Session", sublabel="Mixer"),
        "pads start clips; pressed again: Mixer mode; held: settings menu",
        "G13",
    ),
    ("note", "Note", dict(label="Note"), "pads play notes, a scale or drums; held: its settings", "G17"),
    ("custom", "Custom", dict(label="Custom"), "four custom modes", "G24"),
    (
        "capture_midi",
        "Capture MIDI",
        dict(label="Capture MIDI", cap_icon="record"),
        "records in Live, or captures what was just played",
        "G8",
    ),
)
for i, (id, n, kw, does, ref) in enumerate(TOPROW):
    P.put("key", id, (g(K(i)), g(K(0))), "top row", n + " key", cc=91 + i, does=does, manual_ref=ref, **kw)
RIGHTCOL = (
    ("Volume", "eight upright volume faders on the pads, green"),
    ("Pan", "eight level pan faders in the colours of the tracks"),
    ("Send A", "eight send faders, purple"),
    ("Send B", "eight send faders, blue"),
    ("Stop Clip", "the lowest row of pads stops clips"),
    ("Mute", "the lowest row of pads mutes tracks"),
    ("Solo", "the lowest row of pads solos tracks"),
    ("Record Arm", "the lowest row of pads arms tracks"),
)
for j, (n, does) in enumerate(RIGHTCOL, 1):
    P.put(
        "key",
        "scene." + n.lower().replace(" ", "_"),
        (g(K(8)), g(K(j))),
        "right column",
        f"Scene key {j}, {n}",
        cc=99 - 10 * j,
        does=f"starts the row of clips beside it; in Mixer mode: {does}",
        manual_ref="G13",
        label=n,
        cap_icon="chevron_right",
    )
P.put(
    "logo_tile",
    "logo",
    (T_(216.82, "middle of the tile", 0.1, "T_TOP+TOP"), T_(24.23, "middle of the tile", 0.1, "T_TOP+TOP")),
    "sign",
    "Light behind the maker's sign",
    z_base=R_(lev(-0.38), "top of the tile", 0.06) - 1.5,
    cc=99,
    does="a light only; answers to CC 99",
    manual_ref="R10",
)
P.put(
    "usb_c",
    "usb",
    (
        R_(USB[0], "middle of the hole; 216.65 on four maker photos of real units", 0.2, "REAR+REARHI+B_REAR+E_REAR"),
        R_(USB[1], "middle of the hole", 0.06, "REAR+REARHI"),
    ),
    "rear",
    "USB-C socket",
    face="rear",
    face_y=0.79,
    manual_ref="G9",
)
P.put(
    "lock_slot",
    "lock",
    (
        R_(SLOT[0], "middle of the slot; 24.4 on four maker photos of real units", 0.15, "REAR+REARHI+B_REAR+E_REAR"),
        R_(SLOT[1], "middle of the slot", 0.06, "REAR+REARHI"),
    ),
    "rear",
    "Kensington lock slot",
    face="rear",
    manual_ref="G9",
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
BIG, SMALL = dict(cap_mm=2.03, color=SIGN_LIT, color_off=WORD_OFF, **FONT), dict(
    cap_mm=1.88, color=WORD_LIT, color_off=WORD_OFF, **FONT
)
at = lambda i, j, q: [
    round(K(i) + q[0], 3),
    round(K(j) + q[1], 3),
    round(K(i) + q[2], 3),
    round(K(j) + q[3], 3),
]  # mm from the middle of the key -> places on the top
for on, text, i, q in (
    ("session", "Session", 4, (-4.60, -1.25, 4.55, 0.825)),
    ("note", "Note", 5, (-3.0, -1.225, 3.125, 0.80)),
    ("custom", "Custom", 6, (-4.80, -1.275, 4.725, 0.825)),
):
    word(text, *at(i, 0, q), on=on, **BIG)
for on, text, i, q in (
    ("session", "Mixer", 4, (-3.175, 5.875, 3.30, 7.75)),
    ("capture_midi", "Capture MIDI", 7, (-7.875, 5.85, 7.75, 8.45)),
):
    word(text, *at(i, 0, q), on=on, **SMALL)
for j, (n, q) in enumerate(
    (
        ("Volume", (-4.375, 5.75, 4.275, 7.775)),
        ("Pan", (-1.95, 5.875, 2.0, 7.775)),
        ("Send A", (-4.10, 5.75, 4.175, 7.775)),
        ("Send B", (-4.0, 5.75, 4.025, 7.75)),
        ("Stop Clip", (-5.325, 5.75, 5.325, 8.45)),
        ("Mute", (-2.90, 5.875, 3.0, 7.75)),
        ("Solo", (-2.45, 5.725, 2.45, 7.775)),
        ("Record Arm", (-6.80, 5.75, 6.825, 7.775)),
    ),
    1,
):
    word(n, *at(8, j, q), on="scene." + n.lower().replace(" ", "_"), **SMALL)
SIGN = dict(color=SIGN_LIT, light=True)


def triangle(p, src, icon, **kw):
    P.print(
        "printed_icon",
        [min(a for a, _ in p), min(b for _, b in p), max(a for a, _ in p), max(b for _, b in p)],
        src,
        icon=icon,
        outline=[list(v) for v in p],
        **kw,
    )  # filled, sharp corners


for i, (id, p) in enumerate(
    (
        ("up", ((0, -2.28), (2.5, 2.31), (-2.5, 2.31))),
        ("down", ((0, 2.33), (-2.5, -2.36), (2.5, -2.36))),
        ("left", ((-2.33, 0), (2.39, -2.53), (2.39, 2.53))),
        ("right", ((2.36, 0), (-2.36, 2.53), (-2.36, -2.53))),
    )
):
    triangle(
        [(round(K(i) + a, 3), round(K(0) + b, 3)) for a, b in p],
        "RENDERS",
        "filled triangle pointing " + id,
        on=id,
        color_off=TRI_OFF,
        **SIGN,
    )
P.print(
    "printed_arc",
    at(7, 0, (-2.64, -2.64, 2.64, 2.64)),
    "RENDERS",
    centre=[K(7), K(0)],
    r_outer=2.64,
    arcs=[dict(a0=0, a1=360, w0=0.27, w1=0.27)],
    icon="record: thin ring",
    on="capture_midi",
    color_off="#515253",
    **SIGN,
)
for j, (n, _) in enumerate(RIGHTCOL, 1):
    P.print(
        "printed_path",
        at(8, j, (-2.0, -2.53, 2.03, 2.53)),
        "RENDERS",
        points=[[round(K(8) + a, 3), round(K(j) + b, 3)] for a, b in ((-1.86, -2.33), (1.52, 0), (-1.86, 2.33))],
        line_mm=0.55,
        ends="flat",
        corners="sharp",
        icon="open arrow head, tip to the right",
        on="scene." + n.lower().replace(" ", "_"),
        color_off=CHEV_OFF,
        **SIGN,
    )
P.brand(
    [209.2, 16.6, 224.45, 31.85],
    "T_TOP+TOP",
    "maker's sign: a dark figure on the light square of the tile: leave blank",
    level=-0.37,
)

# ==== printing: rear wall =========================================================================================================================================
P.brand(
    [96.94, 7.26, 144.07, 12.50],
    "REAR+REARHI+T_REAR",
    "maker's name in white letters 4.0 mm high (5.05 with the t), x 96.94 to 144.07, z 7.26 to 12.50: leave blank",
    face="rear",
)
RK = dict(face="rear", color=REARINK)
US = dict(RK, icon="USB sign")  # seen from behind the arrow points to the right, away from the socket: x falls toward the tip
P.print("printed_line", [206.4, 8.485, 210.15, 8.855], "REAR+T_REAR", points=[[210.15, 8.67], [206.4, 8.67]], line_mm=0.37, **US)
P.print("printed_dots", [209.65, 8.17, 210.65, 9.17], "REAR+T_REAR", points=[[210.15, 8.67]], dot_mm=1.0, **US)
P.print(
    "printed_icon",
    [205.57, 8.145, 206.45, 9.195],
    "REAR+T_REAR",
    outline=[[205.57, 8.67], [206.45, 9.195], [206.45, 8.145]],
    **US,
)
P.print(
    "printed_path",
    [207.65, 8.67, 209.0, 9.68],
    "REAR+T_REAR",
    points=[[208.95, 8.72], [208.83, 9.10], [208.60, 9.36], [208.28, 9.48], [207.65, 9.50]],
    line_mm=0.35,
    **US,
)
P.print("printed_dots", [207.17, 9.02, 208.13, 9.98], "REAR+T_REAR", points=[[207.65, 9.50]], dot_mm=0.96, **US)
P.print(
    "printed_path",
    [207.5, 7.70, 208.75, 8.67],
    "REAR+T_REAR",
    points=[[208.62, 8.62], [208.40, 8.22], [208.10, 7.97], [207.75, 7.88], [207.4, 7.88]],
    line_mm=0.35,
    **US,
)
P.print("printed_fill", [206.76, 7.47, 207.58, 8.29], "REAR+T_REAR", corner_r=0.1, **US)
LK = dict(RK, icon="padlock", note="the original has a K in its body, the sign of the lock maker: draw a plain padlock")
P.print("printed_fill", [29.55, 8.18, 31.22, 9.74], "REAR+T_REAR", corner_r=0.12, **LK)
P.print(
    "printed_path",
    [29.76, 9.70, 31.0, 10.55],
    "REAR+T_REAR",
    points=[[30.83, 9.74], [30.83, 9.93]]
    + [
        [round(30.38 + 0.45 * math.cos(math.radians(a)), 3), round(9.93 + 0.45 * math.sin(math.radians(a)), 3)]
        for a in range(15, 180, 15)
    ]
    + [[29.93, 9.93], [29.93, 9.74]],
    line_mm=0.34,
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
                rect=rnd([120.5 - u1, 120.5 + v0, 120.5 - u0, 120.5 + v1], 2),
                seen_from_below=[u0, v0, u1, v1],
                src="BOTTOM+T_BOT",
                **kw,
            ).items()
            if v is not None
        }
    )


def mark(what, *r, **kw):
    under(None, *r, kind="brand_mark", what=what, note="approval or maker mark: leave blank", **kw)


mark("maker's sign, matt in the gloss square", -27.95, -28.0, 27.85, 27.75, corner_r=4.4)
mark("product name, one line of capitals 4.75 mm high", -29.2, 33.78, 29.1, 38.82)
for a in (
    ("Designed in England", -8.09, 44.15, 8.16, 45.86),
    ("Made in China", -5.44, 46.64, 5.48, 47.98),
    ("中国制造", -4.48, 48.99, 4.48, 51.07),
    ("Manufacturer / Fabricant / 生产商 / 제조자", -44.2, 73.20, -10.57, 74.78),
    ("Focusrite Audio Engineering Ltd. Windsor House,", -44.2, 75.29, -6.15, 77.0),
    ("Turnpike Road, High Wycombe, HP12 3FX, UK", -44.24, 77.31, -8.61, 79.02),
    ("This Class B digital apparatus complies with Canadian ICES-003", -4.44, 73.04, 44.31, 74.79),
    ("Cet appareil numérique de la classe B est conforme à la norme", -4.44, 75.05, 43.72, 76.80),
    ("NMB-003 du Canada.", -4.36, 77.15, 11.97, 78.44),
    ("UL 62368-1", -2.97, 83.08, 4.57, 84.25),
    ("140798", -2.97, 85.07, 1.57, 86.13),
    ("적합인증번호:", 34.86, 83.15, 46.86, 84.65),
    ("R-R-FAE-NOVLPD12", 34.95, 85.80, 50.49, 87.09),
):
    under(*a)
under(
    "Launchpad X",
    17.57,
    84.50,
    27.41,
    86.22,
    real_unit='two lines on the real unit: "Novation" 17.6 to 24.5 x 83.8 to 85.0 and "Launchpad X" 17.6 to 27.4 x 85.7 to 87.35',
)
for a in (
    ("RCM mark", -49.79, 82.69, -41.67, 88.73),
    ("CE mark", -39.37, 82.19, -31.59, 88.70),
    ("crossed-out bin", -28.70, 82.27, -23.60, 88.77),
    ("EAC mark", -20.55, 82.69, -14.55, 88.73),
    ("cNus recognised component mark", -11.55, 82.62, -1.25, 88.81),
    ("FCC mark", 6.35, 82.15, 15.93, 88.70),
    ("KC mark", 28.73, 81.66, 33.38, 88.70),
):
    mark(*a)
for a in (
    ("square dot code, 9.3 x 9.3 mm", -4.19, -85.62, 5.15, -76.32),
    ("number of 14 letters and figures, different on every unit: make one up", -12.18, -74.64, 11.36, -72.77),
    ("date as month/year, 08/2019 on the photographed unit", -4.21, -71.26, 5.01, -69.48),
):
    under(
        None,
        *a[1:],
        kind="laser_mark",
        what=a[0],
        color="#b4aa98",
        src_note="T_BOT, U1_BOT, U2_RIM, U5_BOT: real units, not on the render",
        finish="light warm grey, matt",
    )
P.extra["bottom_panel"] = dict(
    note="seen_from_below = mm from the middle of the underside as you look at it with the words upright, right and down positive. rect = the same place in the coordinates of the top (x from the player's left, y from the rear edge). The rear edge is at the top of the words: on U3_BOT the wall below the words is the plain front wall",
    ink="gloss black on the matt dark grey plate: visible by its shine",
    capitals_mm=1.3,
    shift_on_the_real_unit="within 0.2 mm of these places",
    prints=U,
)

# ==== more data =======================================================================================================================================================
P.extra["regular_layout"] = dict(
    columns_x=[K(i) for i in range(9)],
    rows_y=[K(j) for j in range(9)],
    pitch_mm=PITCH,
    note="one 9 x 9 grid centred on the case; row 0 is the top row of keys, column 8 the right column of keys, the tile sits where they meet",
    pads_with_dots=[f"pad.{10 * (9 - j) + i + 1}" for i, j in sorted(DOTS, key=lambda q: (q[1], q[0]))],
    pads_with_cut_corner=[f"pad.{10 * (9 - j) + i + 1}" for i, j in CENTRE],
)
FALL, GUIDE = json.load(open(f"{RAW}/work/pad-colours-real.json")), json.load(open(f"{RAW}/work/pad-colours-guide.json"))
P.extra["light_states"] = dict(
    off=dict(
        pads=PADOFF,
        key_edge_and_sides=BODYOFF,
        triangles=TRI_OFF,
        arrow_heads=CHEV_OFF,
        ring="#515253",
        words=WORD_OFF,
        tile_square="stays light grey (#cdcfcf)",
        src="U5_ROW+U5_SIDE+T_TOP",
    ),
    pad_falloff=dict(
        src="T_TOP: real unit, camera set for lit pads in a bright room",
        distance_from_the_middle_mm=[0.9, 2, 3, 4, 5, 6, 7, 8, 9, 9.8, "corner"],
        note="the camera burns out the middle; the real light is stronger there",
        **FALL,
    ),
    maker_photo=dict(
        src="GTOP: maker photo, retouched",
        distance_from_the_middle_mm=[0.4, 2, 4, 6, 8, 9.5, "corner"],
        white=["#edeff0", "#edeff0", "#edeff0", "#e9ecee", "#e6e9eb", "#e2e6e9", "#dce0e4"],
        **GUIDE,
    ),
    maker_render=dict(src="TOP", note="photo_color of every pad: flat, pale colours chosen for the picture"),
    keys_lit=dict(
        sign=SIGN_LIT,
        word=WORD_LIT,
        edge="#c8e7fe to #ebf9fe",
        red_key="Capture MIDI and Record Arm: sign #fe6b71 to #ff8e8d, edge #fea9b2",
        src="T_TOP",
    ),
    modes="Session key: pale green in Session mode, orange in Mixer mode; mixer keys: chosen one bright, the others dim white (G13)",
    faders="Volume green, Pan in the track colours, Send A purple, Send B blue (G14)",
    settings="Session held: the pads write LED, VEL, AFT or FAD in the upper four rows (G29)",
    flashing="two colours in turn, half a beat each; pulsing: dark to full and back in two beats (R13)",
    brightness="8 levels (G30)",
    at_the_start="always starts in Live mode (G34)",
)
P.extra["lettering"] = dict(
    style="plain geometric sans with round o and e, medium weight, even strokes",
    capital_large_mm=R_(2.03, "Session, Note, Custom: in the middle of the key", 0.04, "RENDERS+T_TOP"),
    capital_small_mm=R_(1.88, "words at the front edge of the key", 0.04, "RENDERS+T_TOP"),
    stroke_mm=R_(0.28, "upright strokes", 0.06, "RENDERS+T_TOP"),
    sizes_on_the_real_unit="the same within 0.1 mm; places up to 0.3 mm off (Left 0.6), each key a little differently",
    note="name of the typeface not found",
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key; color is lit, color_off is the look with the light off; cap_mm = height of a capital'
)
P.check("Height with pads and keys, real unit", 17.89, 17.5, "MAKER", 3)
P.check("Height with pads and keys, maker's render", 17.72, 17.5, "MAKER", 1.5)
P.check("Pitch: real unit against render", 24.0605, PITCH, "RENDERS+REAL", 0.1)
P.check("Number of pads", 64, 64, "MAKER", 0)
P.check("Number of keys", 16, 16, "MAKER", 0)
P.check("Lights: pads, keys and the sign", 64 + 16 + 1, 81, "MAKER", 0)
P.check("Lock slot width against the standard", 7.07, 7.0, "KSLOT", 1.5)
P.check("Hole for USB-C against the shell of a usual socket", 8.94, 8.94, "USBC_GCT", 1)

# ==== gaps, brief, what the controls do =================================================================================================================================
P.gaps = [
    "Inside: no picture of an opened unit was found, nor a service manual, exploded view or spare parts. Thickness of walls and top (2.0), depth of the seam, how far pads and keys reach below the panel, ribs, screws, boards, sensors and light guides are estimates or not known. No screw is to be seen anywhere: if there are any, they lie under the orange rubber.",
    "Height of pads and keys: 1.74 mm above the case on one real unit (five solved photos), 1.57 on the maker's render. The packet uses the real unit; laid over the renders the tops stand up to 1 px higher.",
    "Rubber frame: 0.95 mm visible below the case on the render, about 1.25 on the real unit from behind; its outer edge may be up to 0.6 mm larger on each side there. The numbers here are those of the render.",
    "Underside: how high the field inside the rubber lies above the desk is in no picture (taken 0.95 mm, level with the rim outside the rubber).",
    "Tile with the sign: the light square is 15.17 mm on the real unit and 13.8 on the maker's render. The real one is used. The thickness of the tile is not known.",
    "USB-C: on four maker photos of real units the hole stands 0.3 mm nearer to its sign and the lock slot 0.2 mm nearer to the padlock than on the render; the places here are those of the render.",
    "Dots on eight pads: seen from above only; their height (0.15) is an estimate taken from the smaller sister unit.",
    "Print on real keys is not exactly in the middle: mostly within 0.3 mm, Left 0.6. The places here are the nominal ones of the maker's model.",
    "Travel of pads and keys, hardness of the pads and the sensors: no figures found.",
    "Cable: two kinds were found (2019 and 2022); size read from one photo from above (+-0.8 mm), its length was not found.",
    "Typeface of the words not found: letters are described and measured (capitals 2.03 and 1.88 mm).",
    "Light: how bright the pads are was not found in numbers; the falloff is read from a shop photo and a retouched maker photo.",
]
P.brief = dict(
    summary="Black square, 241 x 241 mm and 17.9 mm high (the maker says 17.5), that stands on one orange rubber frame. The upright walls are 11.5 mm high; below them the case slants in at 17.3 degrees over 11 mm down to the flat underside, so it seems to float. The top is one flat face with a single 9 x 9 grid of 24.0594 mm pitch, centred on the case, first place at x 24.262, y 24.262: 64 milky white pads, 8 keys in the rear row, 8 keys in the right column, and in the rear right place a gloss tile with the maker's sign. "
    "Pads and keys are the same square block (20.65 mm, 1.74 mm above the panel) in 21.77 mm openings; pads have soft edges, keys a black print that leaves a thin light edge, the sides and the signs free. Four middle pads have one corner cut, eight pads carry a tiny dot. The rear wall has USB-C, a padlock sign and a lock slot; front, left and right wall are plain.",
    start_from="The sister units launchpad-mini-mk3 (same kind of keys, dots, rear wall) and launchpad-pro-mk3 (same pads, same tile, same slanted case) are built the same way: take the way of building, not the sizes. The sockets are in standard-parts.json (usb_c_receptacle, kensington_slot).",
    new_shapes=[
        "Case edge: upright wall, then a rim that slants in at 17.3 degrees to a flat underside, with one dark seam 1.65 mm in from the edge all round.",
        "One square rubber frame, 16.9 mm wide, as the only foot, its edge slanted like the case.",
        "Middle pads with one corner cut at 45 degrees; the panel between them forms a small square standing on its tip.",
        "Keys whose black print floats on a glowing body: light edge 0.65 mm all round, thick light sides.",
        "Gloss tile 0.38 mm below the panel with a light square 15.17 mm.",
        "Gloss-black print on matt black below: only roughness changes, not colour.",
    ],
    build_order=[
        "case_shell with its 81 openings",
        "case_bottom, gloss field and rubber frame",
        "the pad once, then dot and cut corner as copies",
        "the key once, then 16 legends",
        "tile, sockets",
        "print on top, rear wall and underside",
        "lights: one soft spot per pad and key",
    ],
    look_closely=[
        "Pads and keys are not the same white: pads warm and milky, key bodies cooler and greyer.",
        "The gap round every pad (0.56 mm) glows in the colour of the pad.",
        "The case is matt with a very fine grain, the tile and the sign field below are mirrors.",
        "The sides of the lit keys are brighter than the edge on top.",
    ],
)
P.play = [
    "Pads (Session mode): start and stop the clips of the software; lit in the colour of the clip.",
    "Up, Down, Left, Right: move the view by one row or column; in Note mode octave and semitone.",
    "Session: pads start clips; pressed again: Mixer mode (pads become faders or track keys); held: settings menu (LED, VEL, AFT, FAD).",
    "Note: pads play notes, a scale or drums with velocity and pressure; held: its settings.",
    "Custom: four custom modes, made with the maker's editor.",
    "Capture MIDI: records in the software, or captures what was just played.",
    "Right column: starts one whole row (scene); in Mixer mode Volume, Pan, Send A, Send B, Stop Clip, Mute, Solo, Record Arm.",
    "Maker's sign: a light only. It shows a colour, it is no key.",
    "Rear: USB-C for power and data; lock slot.",
]
P.camera_file("TOP", "work/cam-top.json")
P.camera_file("HERO", "work/cam-hero.json")
P.camera_file("REARHI", "work/cam-rearhigh.json")
P.camera_file("LEFT", "work/cam-left.json")
P.camera_file("RIGHT", "work/cam-right.json")
P.camera_file("REAR", "work/cam-rear.json", note="straight on: only one wall, its places are good to 0.02 mm")
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="straight picture laid flat on the top face")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
