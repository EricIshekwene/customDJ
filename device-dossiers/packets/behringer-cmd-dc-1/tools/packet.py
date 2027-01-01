"""Behringer CMD DC-1 packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/behringer-cmd-dc-1/. x right from the player's left edge, y from the rear edge toward the player,
z above the desk, h above the top face. The maker's Top and Rear pictures are orthographic (no perspective), so they are read like drawings.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "behringer-cmd-dc-1"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
load_ = lambda n: json.load(open(f"{RAW}/work/{n}.json"))
G, E_, B_, J_ = (
    "manual/301381.pdf",
    "empowertribe_Image_BE_0700-AAH_CMD-DC-1_",
    "bonedo_Behringer_CMD_DC-1_",
    "djworx_behringer-cmd_",
)

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source("SPEC", G, page=11, title="Quick start guide, pdf page 11 (printed 20/21): specifications, 305 x 152 x 57 mm, 0.9 kg")
P.source(
    "G6",
    G,
    page=6,
    title="Quick start guide, pdf page 6 (printed 10): DC-1 top drawing with the names of the control groups",
    tag="drw",
    tol=0.5,
)
P.source("G5", G, page=5, title="Quick start guide, pdf page 5: hook-up, USB cable to the computer")
P.source(
    "UNDER_D",
    G,
    page=10,
    title="Quick start guide, pdf page 10 (printed 18/19): underside of a CMD module (sister LC-1) with mounting plate, vector drawing",
    tag="drw",
    tol=0.4,
)
P.source(
    "TOP", E_ + "Top_XL.png", title="Maker picture, straight from above, 894 x 2000 px, 5.84 px per mm", tag="photo", tol=0.15
)
P.source(
    "REAR", E_ + "Rear_XL.png", title="Maker picture, rear wall square on, 2000 x 972 px, 13.11 px per mm", tag="photo", tol=0.1
)
P.source(
    "LEFT",
    E_ + "Left_XL.png",
    title="Maker picture, three-quarter view from the front left, 1672 x 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "RIGHT",
    E_ + "Right_XL.png",
    title="Maker picture, three-quarter view from the front right, 1672 x 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAL", B_ + "6.jpg", title="bonedo photo: real DC-1 straight from above, light off, 3339 x 1964 px", tag="photo", tol=0.5
)
P.source("REAL_FR", B_ + "13.jpg", title="bonedo photo: small keys and 16 pads from the front, light off", tag="photo", tol=0.5)
P.source(
    "REAL_KN",
    B_ + "12.jpg",
    title="bonedo photo: encoder, navigation keys and eight knobs from the front, light off",
    tag="photo",
    tol=0.5,
)
P.source(
    "REAL_EN", B_ + "11.jpg", title="bonedo photo: encoder, light ring, title print and rear right corner", tag="photo", tol=0.5
)
P.source("UNDER", B_ + "15.jpg", title="bonedo photo: underside and rear wall of a real DC-1", tag="photo", tol=0.7)
P.source("LIT", B_ + "10.jpg", title="bonedo photo: real DC-1 as a whole, lit orange")
P.source("LIT2", B_ + "9.jpg", title="bonedo photo: real DC-1, keys lit orange, pink and blue")
P.source("PADS", B_ + "17.jpg", title="bonedo photo: finger on pad 14")
P.source("BOX", B_ + "4.jpg", title="bonedo photo: box, guide, sticker, USB cable and the unit")
P.source("HAND", B_ + "16.jpg", title="bonedo photo: fingers on the encoder, rear right corner")
P.source("DJW_EN", J_ + "37.jpg", title="DJWORX photo: DC-1 encoder with lit ring, navigation keys, title print, USB plug")
P.source("DJW", J_ + "dc-1.jpg", title="DJWORX photo: real DC-1 as a whole from the front left, lit")
P.source(
    "DJW_UN",
    J_ + "1.jpg",
    title="DJWORX photo: undersides of joined CMD modules, mounting plates and screws close up",
    tag="photo",
    tol=0.8,
)
P.source("DJW_SIDE", J_ + "41.jpg", title="DJWORX photo: sister LC-1 from the side: left wall, joint, knobs")
P.source("DJW_KN", J_ + "38.jpg", title="DJWORX photo: sister PL-1, the same knobs in the same dark panel")
P.source(
    "PL1_REAR",
    "bonedo_Behringer_CMD_PL-1_3_Backpanel-2048x1205.jpg",
    title="bonedo photo: sister PL-1 from behind: the same rear wall, socket and lock slot",
    tag="photo",
    tol=0.5,
)
P.source("DJTT", "djtechtools_behringer-cmd-DC-1.jpg", title="DJ TechTools photo: finger on a lit pad")
P.source("BONEDO", "page/bonedo_behringer-cmd-dc-1-test.html", kind="page", title="bonedo review of the DC-1 (German)")
P.source(
    "DJWORX",
    "page/djworx_review-behringer-cmd-modular-dj-controllers.html",
    kind="page",
    title="DJWORX review of the five CMD modules",
)
P.source(
    "PRODUCT",
    url="https://www.behringer.com/en/products/0700-AAH",
    kind="page",
    title="Maker: product page of the CMD DC-1 with its pictures",
)

top = lambda v, how="read on the straight top picture", tol=0.12: photo(v, "TOP", how, tol)
rear = lambda v, how="read on the straight rear picture", tol=0.1: photo(v, "REAR", how, tol)
ud = lambda v, how="read on the drawing of the underside", tol=0.4: drw(v, "UNDER_D", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
Wf, Df, Hf, F0 = 152.4, 304.8, 42.07, 4.03
W = pub(Wf, "SPEC", "6.0 in; 152 mm in the metric figure")
D = pub(Df, "SPEC", "12.0 in; 305 mm in the metric figure")
H, FOOT = rear(Hf, "top face above the desk"), rear(F0, "underside of the case above the desk")
CASE, FACE, GLOSS, RUBBER = "#1f1f20", "#161617", "#0e0e0f", "#262827"
MILK, WIN, DIGIT, WHITE = "#8f949e", "#2b2a28", "#868681", "#e1e6f0"
ORANGE, BLUE, PINK = "#ff5f3e", "#6676e8", "#e060a0"
P.identity = dict(
    brand="Behringer",
    model="CMD DC-1",
    maker="Behringer (MUSIC Group, now Music Tribe)",
    category="modular controller",
    article="0700-AAH",
    decks=0,
    mixer_channels=0,
    year_released=tp(2013, "BONEDO", "reviewed in 2013"),
    status="still shown on the maker's site (December 2026)",
    made_in="China (underside)",
    naming='Show as "in the style of a 16-pad DJ control module"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(4.83, "corner of the lid", 0.1),
    published=dict(
        width_mm=pub(152, "SPEC", "6.0 in"),
        depth_mm=pub(305, "SPEC", "12.0 in"),
        height_mm=pub(57, "SPEC", "2.2 in, with the knobs"),
        weight_kg=pub(0.9, "SPEC", "2.0 lbs"),
    ),
    measured=dict(
        overall_height_mm=rear(57.0, "desk to the top of the eight small knobs"),
        encoder_top_above_desk_mm=rear(54.6),
        key_tops_above_desk_mm=rear(45.1),
        underside_above_desk_mm=FOOT,
        joint_above_desk_mm=rear(38.8, "middle of the dark joint under the lid"),
        wall_draft_mm=rear(1.15, "each wall leans in from the joint to z 5"),
    ),
    feet=dict(
        count=4,
        w_mm=37.9,
        d_mm=38.3,
        centres_mm=[[22.07, 26.53], [129.91, 26.53], [22.07, 282.75], [129.91, 282.75]],
        note="large square rubber pads with round corners and a screw well",
    ),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=FACE,
        legend_color=WHITE,
        top_roughness=0.4,
        top_metalness=0.6,
        body_roughness=0.6,
    ),
    note="The listed 157 x 305 x 60 mm has no source; the maker's guide says 305 x 152 x 57 mm.",
)
P.materials = [
    dict(
        part="face plate",
        material="black anodised aluminium (DJWORX)",
        finish="brushed, fine lines run from front to rear",
        color=FACE,
        src="REAL_KN+REAL_FR+TOP",
        note="the maker picture shows it lighter, #323334",
    ),
    dict(part="case and lid", material="black plastic (est)", finish="fine matt grain", color=CASE, src="UNDER"),
    dict(
        part="panel under the knobs",
        material="glossy plastic (bonedo)",
        finish="high gloss, mirrors the knobs",
        color=GLOSS,
        src="REAL_KN",
    ),
    dict(
        part="keys and pads",
        material="hard plastic (DJWORX), milky and translucent, with a dark printed top",
        finish="satin sides, matt print",
        color=MILK,
        src="REAL_KN+REAL_FR",
        note="white balance of the photos is bluish",
    ),
    dict(
        part="knobs",
        material="smooth rubber or rubber coated (DJWORX: smooth rubber)",
        finish="matt",
        color=RUBBER,
        src="REAL_KN",
    ),
    dict(
        part="light ring of the encoder", material="clear plastic", finish="clear; glows orange", color="#8a8178", src="REAL_EN"
    ),
]
P.specs = dict(
    power="USB bus",
    computer="USB 2.0 type B",
    weight_kg=0.9,
    midi="default MIDI channel 6 (DJWORX)",
    controls="16 pads, 8 small keys, 8 navigation keys, 8 endless encoders with 15 lights each, 1 large push encoder",
    key_colours="orange when off, blue when on; other colours by MIDI",
)
P.io = [dict(panel="rear", what="USB 2.0 type B", count=1), dict(panel="rear", what="Kensington lock slot", count=1)]
P.check("depth: body box of the straight top picture at the published width", 1782 / 890 * 152.4, 304.8, "SPEC", 0.3)
P.check("height: desk to the top of the small knobs, rear picture at the published width", 57.0, 57, "SPEC", 0.5)
P.check("underside drawing: depth at the published width", 304.81, 304.8, "SPEC", 0.3)
P.check("pad pitch against 1.2 inch", 30.56, 30.48, "TOP", 0.5)


# ---- helpers -------------------------------------------------------------------------------------------------------------
def rr(w, d, r, x=0.0, y=0.0, n=5):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


box_ = lambda x0, y0, x1, y1, r, cx=0.0, cy=0.0: rr(abs(x1 - x0), abs(y1 - y0), r, (x0 + x1) / 2 - cx, (y0 + y1) / 2 - cy)
circ = lambda r, x=0.0, y=0.0, n=72: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
mx = lambda L: [[-x, y] for x, y in L][::-1]


def clean(L, eps=0.12):
    out = []
    for p in L:
        if not out or math.dist(p, out[-1]) > eps:
            out.append(list(p))
    return out[:-1] if math.dist(out[0], out[-1]) < eps else out


def grow(L, g):
    """outline moved outward by g"""
    A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(L, L[1:] + L[:1]))
    s = 1 if A > 0 else -1
    out = []
    for i, p in enumerate(L):
        a, b = L[i - 1], L[(i + 1) % len(L)]
        u = (p[0] - a[0], p[1] - a[1])
        v = (b[0] - p[0], b[1] - p[1])
        lu, lv = math.hypot(*u), math.hypot(*v)
        n = (s * (u[1] / lu + v[1] / lv), -s * (u[0] / lu + v[0] / lv))
        q = math.hypot(*n)
        k = min(1.6, 2 / q) if q > 0.2 else 1
        out.append([round(p[0] + g * n[0] / q * k, 3), round(p[1] + g * n[1] / q * k, 3)])
    return out


at_ = lambda L, x, y: [[round(a + x, 3), round(b + y, 3)] for a, b in L]

# ---- layout --------------------------------------------------------------------------------------------------------------
PX, SX = (30.38, 60.95, 91.54, 122.06), (30.30, 60.97, 91.51, 122.07)
PY, SY = (278.35, 247.85, 217.20, 186.77), (143.48, 161.32)
PADS = [(f"pad_{4 * r + c + 1}", PX[c], PY[r]) for r in range(4) for c in range(4)]
KEYS = [(f"key_{4 * r + c + 1}", SX[c], SY[r]) for r in range(2) for c in range(4)]
KNOBS = [
    (f"knob_{4 * r + c + 1}", x, y) for r, y in enumerate((87.49, 116.74)) for c, x in enumerate((30.32, 60.94, 91.55, 122.16))
]
ENC = (76.2, 43.0)
N = load_("nav_shapes")
OUTB, OUTW, INB, INW = (clean(N[k]) for k in ("outer_out", "outer_inn", "inner_out", "inner_inn"))
rot = lambda L: [[-x, -y] for x, y in L]
NAV = [
    ("outer_rear_left", "nav_outer_a", 26.11, 29.90, None, OUTB),
    ("outer_rear_right", "nav_outer_b", 126.29, 29.90, None, mx(OUTB)),
    ("outer_front_left", "nav_outer_b", 26.11, 55.97, 180, rot(mx(OUTB))),
    ("outer_front_right", "nav_outer_a", 126.29, 55.97, 180, rot(OUTB)),
    ("inner_rear_left", "nav_inner_a", 59.5, 29.90, None, INB),
    ("inner_rear_right", "nav_inner_b", 92.9, 29.90, None, mx(INB)),
    ("inner_front_left", "nav_inner_b", 59.5, 56.03, 180, rot(mx(INB))),
    ("inner_front_right", "nav_inner_a", 92.9, 56.03, 180, rot(INB)),
]
GAP = 0.35
PANEL = (11.80, 69.62, 140.59, 134.61)
holes = (
    [box_(*PANEL, 2.8, 76.2, 152.4)]
    + [rr(22.95 + 2 * GAP, 23.0 + 2 * GAP, 2.6, x - 76.2, y - 152.4) for _, x, y in PADS]
    + [rr(19.73 + 2 * GAP, 9.75 + 2 * GAP, 2.4, x - 76.2, y - 152.4) for _, x, y in KEYS]
)
holes += [at_(grow(L, GAP), x - 76.2, y - 152.4) for *_, x, y, r, L in NAV] + [circ(14.65, 0, ENC[1] - 152.4)]

# ==== case ================================================================================================================
z_ = lambda z: round(z - F0, 3)
BAY0, BAY1 = ud(114.8, "rear step of the bay"), ud(190.6, "front step of the bay")
PLATE_Z, FLOOR_Z = photo(6.3, "UNDER", "outer face of the plate above the desk, from the solved picture", 0.7), photo(
    7.6, "LEFT", "step of the bay in the lower edge of the left wall, seen with the solved camera", 0.5
)
LOCKZ = photo(
    19.3,
    "UNDER+PL1_REAR",
    "middle of the slot: 19.8 with the solved camera, 19.4 by the size of the socket beside it, 19.1 on the sister. The maker picture shows it lower, at 16.8",
    0.7,
)
RECY = photo(2.3, "UNDER", "floor of the sunk panel, from the solved picture", 0.7)
WELLS = [(11.5, 16.6), (140.0, 16.6), (11.97, 292.67), (140.48, 292.67)]
SHELL = [
    dict(inset=[[1.83, 0], [1.4, 0.3], [1.15, 0.97], [0, z_(38.4)], [0.76, z_(38.62)], [0.76, z_(39.0)]], w=Wf, d=Df, r=4.83),
    dict(inset=[[0, 0], [0, 40]], w=Wf - 7.4, d=Df - 7.4, r=3, at=[0, 0, 7.0], cut=True),
    dict(box=[Wf + 4, 75.8, z_(7.6) + 2], at=[0, (114.8 + 190.6) / 2 - Df / 2, -2], cut=True),
    dict(pts=[[-54.7, -3], [54.7, -3], [54.0, z_(36.3)], [-54.0, z_(36.3)]], d=2.6, at=[0, -Df / 2 - 0.3, 0], cut=True),
    dict(xy=box_(24.66, 196.89, 127.34, 261.06, 2.07, 76.2, 152.4), h=2.3, at=[0, 0, -2], cut=True),
    dict(box=[7.0, 3.0, 8], r=1.0, at=[13.95 - 76.2, -Df / 2 + 5, z_(19.3)], axis=[0, -1, 0], cut=True),
    dict(box=[12.3, 11.1, 9], r=0.2, at=[0, -Df / 2 + 7, z_(18.68)], axis=[0, -1, 0], cut=True),
] + [dict(cyl=[7.6, 5.5], at=[x - 76.2, y - 152.4, -0.5], cut=True) for x, y in WELLS]
SHELL[1:2] = [dict(inset=[[0, 0], [0, 40]], w=Wf - 9, d=Df - 9, r=3, at=[0, 0, 6.6], cut=True)]
P.part(
    "case_shell",
    "Lower case: floor and four walls",
    "chassis",
    dict(w=W, d=D, h=rear(34.59, "underside at 4.03 to the joint at 38.62")),
    dims=dict(
        corner_r=top(4.83, "corner of the outline", 0.1),
        wall_draft=rear(1.15, "each wall, from the joint down to z 5"),
        lower_edge_r=rear(0.7, "lower corners", 0.2),
        joint_h=rear(0.38, "dark joint, z 38.62 to 39.0"),
        joint_depth=rear(0.76, "dark joint"),
        rear_panel_x0=rear(21.5, "outer line below; 22.2 above"),
        rear_panel_x1=rear(130.9, "outer line below; 130.2 above"),
        rear_panel_top_z=rear(36.3, "outer line; 35.2 at the foot of the bevel"),
        rear_panel_bevel_w=rear(1.8, "slanted side seen from behind", 0.2),
        rear_panel_depth=RECY,
        bay_y0=BAY0,
        bay_y1=BAY1,
        bay_floor_z=FLOOR_Z,
        lock_slot_w=rear(7.0, "also 7.0 on the photo"),
        lock_slot_h=photo(3.0, "REAR+UNDER", "3.1 in the maker picture, 2.3 to 3 on the photo", 0.4),
        lock_slot_x=rear(13.95),
        lock_slot_z=LOCKZ,
        label_field_w=ud(102.68),
        label_field_d=ud(64.17),
        label_field_r=ud(2.07),
        label_field_depth=est(0.3, "only a fine shadow line is seen round the field", 0.2),
        foot_well_dia=photo(7.5, "UNDER", "dark holes in the feet", 0.5),
        wall_thickness=est(2.5, "usual moulded wall; no picture of the inside", 1),
    ),
    profile=dict(
        kind="solids",
        what="hollow box with leaning walls; the bay for the mounting plate, the sunk rear panel, the label field, the lock slot, the socket opening and the four screw wells are cut out. Heights count from its underside, 4.03 above the desk",
        base="underside, z 4.03",
        c="photo",
        src="REAR+UNDER+UNDER_D",
        tol=0.3,
        solids=SHELL,
    ),
    look=dict(type="chassis"),
    material="black plastic (est)",
    colour=CASE,
    finish="fine matt grain",
    printed=dict(
        rear="USB sign above the socket, the word USB below it, a padlock with a K above the lock slot: all white",
        underside="white print in the sunk field, see underside_print",
    ),
    detail=[
        "Front wall and both end walls are plain; only the bay for the plate cuts a step out of the lower edge of both end walls.",
        "All four walls lean inward by 1.15 mm toward the bottom.",
        "A dark joint, 0.4 mm high and 0.8 mm deep, runs all round under the lid.",
        "The rear wall has a sunk panel 109 mm wide, open toward the bottom, with slanted sides; the USB socket sits in it, the lock slot lies outside it near the player's left end.",
    ],
    refs=[
        ("REAR", "outline, joint, sunk panel, socket and slot"),
        ("UNDER", "underside and rear wall of a real unit"),
        ("UNDER_D", "underside to scale"),
        ("LEFT", "front and left wall"),
        ("RIGHT", "front and right wall"),
        ("PL1_REAR", "the same rear wall on the sister PL-1"),
        ("DJW_SIDE", "end wall and joint close up on the sister LC-1"),
    ],
    build=[
        "Rounded box 152.4 x 304.8, corners 4.83, walls leaning in 1.15 mm, lower edge rounded 0.7 mm.",
        "Hollow it out.",
        "Cut the bay right across the underside.",
        "Sink the rear panel with slanted sides, open below.",
        "Cut the socket opening, the lock slot, the label field and four screw wells.",
    ],
    unknown=[
        "wall thickness, ribs and posts inside",
        "whether the floor is a piece of its own",
        "the small screw or hole in the floor of the bay that the guide drawing hints at",
    ],
)
LID = rear(3.07, "z 39.0 to 42.07")
lidhole = [
    dict(inset=[[0, 0], [0, 6]], w=Wf - 8, d=Df - 8, r=2, at=[0, 0, -1], cut=True),
    dict(inset=[[0, 0], [0, 3]], w=150.35 + 0.1, d=302.54 + 0.1, r=3.85, at=[0, 0, 2.07], cut=True),
]
P.part(
    "lid",
    "Lid: frame that carries the face plate",
    "plate",
    dict(w=W, d=D, h=LID),
    dims=dict(
        corner_r=top(4.83, "outer corner", 0.1),
        rim_w=top(1.03, "smooth rim round the brushed plate: 1.00 left, 1.05 right, 1.03 rear, 1.23 front", 0.15),
        top_edge_r=rear(0.4, "rounded upper edge", 0.1),
        ledge_w=est(3.0, "hidden under the face plate", 1.5),
        pocket_depth_=est(1.0, "thickness of the face plate, hidden", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="frame with a rounded upper edge; the face plate lies in it. Heights from its lower edge",
        base="lower edge, z 39.0",
        c="photo",
        src="REAR+TOP",
        tol=0.15,
        solids=[dict(inset=[[0, 0], [0, 0.3], [0.07, 2.6], [0.17, 2.9], [0.36, 3.07]], w=Wf, d=Df, r=4.83)] + lidhole,
    ),
    look=dict(type="plate"),
    material="black plastic (est)",
    colour="#1a1a1b",
    finish="satin, smooth; the rounded edge draws a thin light line",
    detail=[
        "Seen from above it is only a smooth rim 1 mm wide round the brushed plate.",
        "Side of the lid: 3.1 mm high, level with the case wall.",
    ],
    refs=[
        ("TOP", "rim round the brushed plate"),
        ("REAR", "height, edge and joint"),
        ("REAL_EN", "rear right corner of a real unit"),
        ("DJW_SIDE", "edge and joint on the sister LC-1"),
    ],
    build=[
        "Frame 152.4 x 304.8 x 3.07, corners 4.83, upper edge rounded 0.4 mm.",
        "Sink a pocket for the face plate, open it in the middle.",
    ],
    unknown=[
        "whether lid and face plate are one folded metal cover: both reviews only say that the top is brushed aluminium",
        "how it is fixed",
    ],
)
P.part(
    "face_plate",
    "Brushed face plate",
    "plate",
    dict(
        w=top(150.35, "x 1.00 to 151.35"), d=top(302.54, "y 1.03 to 303.57"), h=est(1.0, "usual sheet, no edge is visible", 0.5)
    ),
    dims=dict(
        corner_r=top(3.8, "outer corner minus the rim", 0.3),
        gap_round_keys=top(0.37, "dark line between key and plate: 0.35 to 0.4", 0.1),
        encoder_opening_dia=top(29.3, "outside of the light ring", 0.15),
        panel_opening_w=top(128.8),
        panel_opening_d=top(65.0),
    ),
    profile=dict(
        kind="solids",
        what="flat sheet with 34 openings in their true shape: 16 pads, 8 small keys, 8 navigation keys, the encoder, the knob panel",
        base="underside of the sheet, z 41.07",
        c="photo",
        src="TOP",
        tol=0.15,
        solids=[dict(xy=rr(150.35, 302.54, 3.8), holes=holes, h=1.0)],
    ),
    look=dict(type="plate"),
    material='brushed black anodised aluminium (DJWORX: "anodized aluminum")',
    colour=FACE,
    finish="brushed: fine straight lines from front to rear, satin; almost black in daylight, dark grey under a lamp",
    printed=dict(
        title="maker's name at the left (leave blank), CMD, DC-1 in outline letters and MIDI CONTROLLER at the right, all white"
    ),
    detail=[
        "No screw is seen on the top.",
        "Openings follow the shape of each key with a gap of 0.35 to 0.4 mm that looks black.",
        "The four inner navigation keys leave a round band free round the encoder.",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("REAL", "a real unit from above"),
        ("REAL_FR", "finish in soft light"),
        ("DJW_EN", "brushed lines close up"),
        ("G6", "the same layout as a drawing"),
    ],
    build=[
        "Sheet 150.35 x 302.54 with corners 3.8.",
        "Cut the openings: key outline plus 0.35 mm.",
        "Brushed grain along y (anisotropic), roughness about 0.4.",
    ],
    unknown=["thickness"],
)
P.part(
    "knob_panel",
    "Glossy panel under the eight knobs",
    "plate",
    dict(w=top(128.79, "x 11.80 to 140.59"), d=top(64.99, "y 69.62 to 134.61"), h=est(1.0, "hidden edge", 0.5)),
    dims=dict(
        corner_r=top(2.7, "four corners", 0.2),
        shaft_hole_dia=est(8.0, "hidden under the knob, whose foot is 14.4 wide", 2),
        level_against_plate=est(0.0, "a fine line runs round it and no step can be seen", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="flat sheet with eight round holes",
        base="underside, z 41.07",
        c="photo",
        src="TOP",
        tol=0.15,
        solids=[dict(xy=rr(128.6, 64.8, 2.7), holes=[circ(4.0, x - 76.195, y - 102.115, 32) for _, x, y in KNOBS], h=1.0)],
    ),
    look=dict(type="plate"),
    material='glossy plastic (bonedo: "Hochglanz-Kunststoff")',
    colour=GLOSS,
    finish="high gloss, mirrors the knobs; the light marks show through it as slightly lighter bars when off",
    printed=dict(digits="1 to 8 in white in front of the knobs"),
    detail=[
        "15 light marks round every knob lie behind the gloss.",
        "A thin line, a little lighter than the plate, runs round the panel.",
    ],
    refs=[
        ("TOP", "outline and digits"),
        ("REAL_KN", "gloss and mirrored knobs, light off"),
        ("DJW_KN", "the same panel on the sister PL-1"),
        ("LIT", "lit"),
    ],
    build=[
        "Sheet 128.8 x 65.0 with corners 2.7, level with the face plate.",
        "Roughness about 0.05.",
        "Light marks just below the surface.",
    ],
    unknown=["thickness", "size of the holes under the knobs"],
)

# ==== feet, plate, screws, print of the underside =========================================================================
P.part(
    "foot",
    "Rubber foot with a screw well",
    "foot",
    dict(w=ud(37.93, "x 3.10 to 41.03"), d=ud(38.29, "y 7.38 to 45.67"), h=FOOT),
    dims=dict(
        corner_r=ud(9.6, "four corners"),
        taper_each_side=rear(0.4, "at z 1.05"),
        sole_edge_each_side=rear(1.1, "at z 0.14", 0.2),
        well_dia=photo(7.5, "UNDER", "dark hole", 0.5),
        well_from_middle_x=ud(10.57, "toward the end of the unit"),
        well_from_middle_y=ud(9.93, "toward the rear or the front"),
    ),
    profile=dict(
        kind="solids",
        what="rounded pad, a little narrower below, with a round well; heights from the desk",
        base="desk",
        c="drw",
        src="UNDER_D+REAR",
        tol=0.4,
        solids=[
            dict(inset=[[1.3, 0], [1.05, 0.14], [0.7, 0.5], [0.4, 1.05], [0, 4.03]], w=37.93, d=38.29, r=9.6),
            dict(cyl=[7.5, 8], at=[-10.57, -9.93, -2], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber (bonedo: bulky rubber feet)",
    colour="#262626",
    finish="matt",
    detail=["All four are alike; each is mirrored or turned so that its well lies toward the outer corner."],
    refs=[("UNDER", "all four feet of a real unit"), ("UNDER_D", "size and place"), ("REAR", "two feet from behind")],
    build=["Rounded square, corners 9.6.", "Sides lean in 0.4 mm, sole edge rounded.", "Cut the round well right through."],
    unknown=["whether it is glued"],
)
P.part(
    "foot_screw",
    "Case screw deep in the well of a foot",
    "screw",
    dict(dia=ud(5.9, "head drawn in the well"), h=est(2.2, "usual pan head", 0.6)),
    dims=dict(depth_below_sole=est(6.8, "the wells look black in every photo", 2), cross_w=est(3.2, "usual for this head", 0.6)),
    profile=dict(
        kind="solids",
        what="pan head with a cross",
        c="drw",
        src="UNDER_D",
        tol=0.5,
        solids=[
            dict(rz=[[2.95, 0], [2.95, 0.9], [2.5, 1.7], [1.5, 2.1], [0, 2.2]]),
            dict(box=[3.2, 0.8, 2], at=[0, 0, 1.2], cut=True),
            dict(box=[0.8, 3.2, 2], at=[0, 0, 1.2], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("UNDER_D", "four heads in the wells"), ("UNDER", "the dark wells on a real unit")],
    build=["Pan head with a cross recess at the bottom of the well."],
    unknown=["depth in the well", "thread and length"],
)
gro = lambda y: dict(xy=rr(113, 7, 3.4, 73.5 - 76.08, y - 152.65), h=1.8, at=[0, 0, -1.0], cut=True)
P.part(
    "mounting_plate",
    "Steel plate that joins two modules",
    "panel",
    dict(w=ud(138.16, "x 7.0 to 145.15"), d=ud(75.45, "y 114.92 to 190.37"), h=est(1.2, "steel sheet seen at an angle", 0.4)),
    dims=dict(
        corner_r=ud(5.72),
        slot_w=ud(4.2, "y 150.65 to 154.85"),
        slot_len=ud(79.95, "x 36.06 to 116.01"),
        groove_len=photo(113, "UNDER", "two pressed grooves, x 17 to 130", 2),
        groove_w=photo(7, "UNDER+DJW_UN", "y 127 to 134 and 167 to 174", 1),
        groove_depth=est(0.8, "soft shading only", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="sheet with one long slot and two pressed grooves; heights from its outer (lower) face",
        base="outer face, z 6.3",
        c="drw",
        src="UNDER_D",
        tol=0.5,
        solids=[
            dict(xy=rr(138.16, 75.45, 5.72), holes=[box_(36.06, 150.65, 116.01, 154.85, 2.05, 76.08, 152.65)], h=1.2),
            gro(130.5),
            gro(170.5),
        ],
    ),
    look=dict(type="plate"),
    material="steel",
    colour="#19191a",
    finish="black paint, satin",
    detail=[
        "Two screws stand in one long slot: loosen them and the plate slides sideways to hold the next module.",
        "The case floor shows through the slot.",
    ],
    refs=[
        ("UNDER", "plate in its place on a real DC-1"),
        ("DJW_UN", "plates close up"),
        ("UNDER_D", "to scale, and how it is used"),
    ],
    build=["Sheet with corners 5.72.", "Cut the slot, press the two grooves."],
    unknown=["sheet thickness", "depth of the grooves"],
)
P.part(
    "plate_screw",
    "Screw of the mounting plate",
    "screw",
    dict(dia=ud(8.47, "7.8 on the photo", 0.7), h=est(1.8, "flat dome seen at an angle", 0.5)),
    dims=dict(cross_w=est(4.2, "half of the head in the photos", 0.8)),
    profile=dict(
        kind="solids",
        what="wide dome head with a cross",
        c="drw",
        src="UNDER_D",
        tol=0.5,
        solids=[
            dict(rz=[[4.235, 0], [4.235, 0.4], [3.7, 1.0], [2.6, 1.5], [1.3, 1.75], [0, 1.8]]),
            dict(box=[4.2, 1.0, 2], at=[0, 0, 0.8], cut=True),
            dict(box=[1.0, 4.2, 2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1d1d1e",
    finish="black, satin",
    refs=[("UNDER", "both screws on a real DC-1"), ("DJW_UN", "heads close up"), ("UNDER_D", "place and size")],
    build=["Dome head with a cross recess."],
    unknown=["thread and length"],
)
LAB = lambda *q: box_(*q[:4], q[4], 76.0, 228.975)
u_ = lambda v, how: photo(v, "UNDER", how, 0.5)
frame = lambda x0, y0, x1, y1, r, t: dict(
    xy=LAB(x0, y0, x1, y1, r), holes=[LAB(x0 + t, y0 + t, x1 - t, y1 - t, max(0.2, r - t))], h=0.05, colour="#d9dcdf"
)
bar = lambda x0, y0, x1, y1: dict(xy=LAB(x0, y0, x1, y1, 0.2), h=0.05, colour="#d9dcdf")
P.part(
    "underside_print",
    "White print in the sunk field of the underside",
    "label",
    dict(w=ud(102.68, "x 24.66 to 127.34"), d=ud(64.17, "y 196.89 to 261.06"), h=est(0.06, "ink", 0.05)),
    dims=dict(
        model_line_h=u_(3.8, "capitals of DJ CONTROLLER CMD DC-1, x 53.6 to 98.75, y 219.2 to 223.0"),
        origin_line_h=u_(3.5, "capitals of the line below, x 39.5 to 113.0, y 225.4 to 228.9"),
        frame_line=u_(0.8, "three frames"),
        notice_box_w=u_(47.4, "x 77.2 to 124.6, y 230.1 to 238.6"),
        serial_box_w=u_(47.4, "x 77.2 to 124.6, y 240.0 to 259.1"),
        address_box_w=u_(47.3, "x 27.8 to 75.1, y 244.2 to 257.2"),
    ),
    profile=dict(
        kind="solids",
        what="only the three frames and the two text lines as bars; the words themselves are listed under printed",
        base="floor of the field",
        c="photo",
        src="UNDER",
        tol=0.5,
        solids=[
            dict(xy=rr(102.4, 63.9, 2.0), h=0.03, at=[0, 0, 0.03], colour="#1c1c1d"),
            frame(77.2, 230.1, 124.6, 238.6, 1.2, 0.8),
            frame(77.2, 240.0, 124.6, 259.1, 0.6, 0.8),
            frame(27.8, 244.2, 75.1, 257.2, 1.2, 0.8),
        ],
    ),
    look=dict(type="label"),
    material="white ink on the black case",
    colour="#d9dcdf",
    finish="matt",
    printed=dict(
        reads="upright when you look from below with the rear edge up; x runs from right to left then",
        items=[
            dict(what="maker's sign and name: leave blank", x=[65.6, 86.9], y=[200.1, 218.0]),
            dict(text="DJ CONTROLLER CMD DC-1", x=[53.6, 98.75], y=[219.2, 223.0]),
            dict(
                text="CONCEIVED AND DESIGNED BY BEHRINGER GERMANY",
                x=[39.5, 113.0],
                y=[225.4, 228.9],
                note="leave the maker's name blank",
            ),
            dict(what="frame with three lines of small print", x=[77.2, 124.6], y=[230.1, 238.6]),
            dict(what="CE mark, four corner marks and a framed number below it: leave blank", x=[57.2, 75.1], y=[230.3, 243.9]),
            dict(what="FCC mark: leave blank", x=[39.0, 52.0], y=[232.2, 242.3]),
            dict(what="crossed-out bin", x=[27.8, 33.3], y=[233.6, 241.4]),
            dict(what="frame for serial number and date, filled by two white stickers", x=[77.2, 124.6], y=[240.0, 259.1]),
            dict(what="frame with four lines, partly Chinese, begins with CMD DC-1", x=[27.8, 75.1], y=[244.2, 257.2]),
            dict(text="MADE IN CHINA", x=[44.9, 58.3], y=[257.1, 259.1]),
        ],
    ),
    refs=[
        ("UNDER", "the print on a real DC-1"),
        ("DJW_UN", "the same print close up on the sister MM-1"),
        ("UNDER_D", "outline of the field"),
    ],
    build=["Print the words at the places listed; leave maker's sign, name and approval marks blank."],
    unknown=["exact words of the small print: too small in the only photo"],
)
P.part(
    "serial_sticker",
    "White serial number sticker",
    "label",
    dict(w=u_(45.5, "x 78.3 to 123.75"), d=u_(10.2, "y 240.9 to 251.1"), h=est(0.1, "paper", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=est(0.3, "looks square", 0.3)),
    material="paper or film sticker",
    colour="#e8e9ea",
    finish="matt white with a black bar code",
    refs=[("UNDER", "on a real DC-1"), ("DJW_UN", "on the sister MM-1")],
    build=["Flat white rectangle with a bar code; use an invented number."],
)
P.part(
    "date_sticker",
    "White date code sticker",
    "label",
    dict(w=u_(36.9, "x 86.7 to 123.6"), d=u_(5.3, "y 252.2 to 257.5"), h=est(0.1, "paper", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=est(0.3, "looks square", 0.3)),
    material="paper or film sticker",
    colour="#e8e9ea",
    finish="matt white",
    refs=[("UNDER", "on a real DC-1"), ("DJW_UN", "on the sister MM-1")],
    build=["Flat white rectangle with a short black code."],
)

# ==== rear wall ===========================================================================================================
METAL = "#c9c8c2"
bx = lambda w, h, x, y, z0, z1, c, **k: dict(box=[w, h, round(z1 - z0, 3)], at=[x, y, z0], colour=c, **k)
mouth = [[-4.32, 3.93], [4.32, 3.93], [4.32, -2.9], [3.3, -3.93], [-3.3, -3.93], [-4.32, -2.9]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rear(11.94, "shell"), hgt=rear(10.7, "shell"), protrude=est(0.3, "looks almost level with the sunk panel", 0.4)),
    dims=dict(
        mouth_w=rear(8.64, "clear opening"),
        mouth_h=rear(7.87, "clear opening"),
        mouth_corner_cut=rear(1.0, "the two UPPER corners", 0.15),
        flare_w=rear(9.28, "rounded edge of the mouth"),
        tongue_w=rear(6.46, "block with the contacts", 0.15),
        tongue_h=rear(3.63, "block with the contacts", 0.15),
        mouth_depth=est(8.5, "depth of a type B plug", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="block with the shaped mouth and the contact block; own height points out of the wall, own y runs down",
        base="1.2 mm inside the wall panel",
        c="photo",
        src="REAR",
        tol=0.15,
        solids=[
            bx(11.94, 10.7, 0, 0, -9, 0.3, METAL, metal=True),
            dict(xy=mouth, h=12, at=[0, 0, -8.5], cut=True),
            dict(xy=mouth, h=0.3, at=[0, 0, -8.5], colour="#101011"),
            bx(6.46, 3.63, 0, 0, -8.5, -0.6, "#161617"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel-plated steel shell, black plastic inside",
    colour=METAL,
    finish="bright metal frame, black mouth",
    mount="on the board behind the wall (est)",
    refs=[
        ("REAR", "straight on"),
        ("PL1_REAR", "the same socket on a real sister: bright frame, black inside"),
        ("UNDER", "on a real DC-1"),
        ("DJW_EN", "plug in place"),
        ("G5", "which cable goes there"),
    ],
    build=["Use the standard part; cut corners of the mouth up."],
    unknown=["how far it stands out of the sunk panel"],
)
P.part(
    "usb_cable",
    "USB cable A to B, in the box",
    "cable",
    dict(
        dia=est(4.5, "usual cable; seen rolled up in the photo of the box", 1),
        h=est(4.5, "the same", 1),
        w=est(90, "rolled up", 40),
        d=est(60, "rolled up", 30),
    ),
    dims=dict(length=est(1500, "not stated", 600)),
    profile=dict(
        kind="path",
        what="short stand-in for the rolled cable",
        c="est",
        src="BOX",
        path=[[-45, 0, 2.3], [-20, 14, 2.3], [20, -14, 2.3], [45, 0, 2.3]],
        dia=4.5,
    ),
    look=dict(type="cable"),
    material="PVC",
    colour="#141415",
    finish="black, satin",
    refs=[("BOX", "cable beside box, guide and unit"), ("G5", "drawing of its use")],
    build=["Loose piece, left off in the normal view."],
    unknown=["length", "shape of the plugs"],
)

# ==== controls ============================================================================================================
HK, HN = rear(3.02, "pads and small keys above the top face, 45.1 above the desk"), rear(3.07, "navigation keys: 3.05 to 3.1")
LIGHT = dict(
    colour=ORANGE,
    second_colour=BLUE,
    where="the whole milky body and the digit in the window",
    off=MILK,
    note="orange when off, blue when on (DJWORX); pink and other colours by MIDI (bonedo photo)",
)
PRESS = dict(kind="press", axis="z", travel_mm=est(0.5, "short click (bonedo: the keys click); nothing published", 0.4))
LOOK = dict(type="button", style="framed", light=ORANGE, cap_color=WIN)
KM = dict(
    material="hard plastic, milky and translucent, top printed dark",
    colour=MILK,
    finish="satin body, matt dark grey window",
    light=LIGHT,
    motion=PRESS,
)
KD = [
    "Light off: light grey body, dark warm grey window, digit a little lighter than the window.",
    "The body shows as a frame 1.4 mm wide round the window and as the side below it.",
]
KB = [
    "Pull the outline up 3 mm, round the upper edge 0.45 mm.",
    "Lay the dark window on top; leave the digit clear so that light comes through.",
]
soft_ = lambda h: [[0, -1.5], [0.02, 1.2], [0.06, h - 0.45], [0.18, h - 0.16], [0.45, h]]
rkey = lambda w, d, r, ww, wd, wr, h: [
    dict(inset=soft_(h), w=w, d=d, r=r, colour=MILK),
    dict(box=[ww, wd, 0.05], r=wr, at=[0, 0, h - 0.01], colour=WIN),
]
P.part(
    "pad",
    "Trigger pad",
    "pad",
    dict(w=top(22.95), d=top(23.0), h=HK, corner_r=top(2.2, "corner", 0.3)),
    look=dict(LOOK, type="performance_pad"),
    dims=dict(
        window_w=top(20.1),
        window_d=top(20.0),
        window_corner_r=top(0.9, "corner", 0.2),
        top_edge_r=rear(0.45, "upper edge", 0.15),
        opening_w=top(23.65, "pad plus the dark gap"),
        opening_d=top(23.7, "pad plus the dark gap"),
        opening_corner_r=top(2.6, "the same", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="block with a rounded upper edge and a dark window; heights from the top face, 1.5 mm goes down into the opening",
        base="top face",
        c="photo",
        src="TOP+REAR",
        tol=0.15,
        solids=rkey(22.95, 23.0, 2.2, 20.1, 20.0, 0.9, 3.02),
    ),
    **KM,
    printed=dict(digit="its number, 1 to 16, near the front right corner of the window, 2.9 mm high"),
    detail=KD
    + [
        "A switch, not a pressure pad: both reviews describe on and off only.",
        "In the maker picture a soft red spot shines through the middle of each window; the photo of the real unit with light off does not show it.",
    ],
    refs=[
        ("TOP", "sixteen pads from above"),
        ("REAL_FR", "light off, from the front"),
        ("PADS", "a finger gives the scale"),
        ("REAR", "height"),
        ("LIT", "lit orange"),
        ("DJTT", "lit, in use"),
    ],
    build=KB,
    unknown=["what lies below the plate"],
)
P.part(
    "key_small",
    "Small key",
    "button",
    dict(w=top(19.73), d=top(9.75), h=HK, corner_r=top(2.0, "corner", 0.3)),
    look=LOOK,
    dims=dict(
        window_w=top(16.91),
        window_d=top(6.75),
        window_corner_r=top(0.7, "corner", 0.2),
        top_edge_r=rear(0.45, "upper edge", 0.15),
        opening_w=top(20.43, "key plus the dark gap"),
        opening_d=top(10.45, "key plus the dark gap"),
        opening_corner_r=top(2.4, "the same", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="block with a rounded upper edge and a dark window; heights from the top face",
        base="top face",
        c="photo",
        src="TOP+REAR",
        tol=0.15,
        solids=rkey(19.73, 9.75, 2.0, 16.91, 6.75, 0.7, 3.02),
    ),
    **KM,
    printed=dict(digit="1 to 8 in the middle of the window, 2.9 mm high"),
    detail=KD,
    refs=[("TOP", "eight keys from above"), ("REAL_FR", "light off, from the front"), ("REAL_KN", "light off"), ("LIT", "lit")],
    build=KB,
    unknown=["what lies below the plate"],
)


def nav(id, name, body, win, w, d, more, detail, same=None):
    sm = lambda g: grow(body, -g)
    P.part(
        id,
        name,
        "button",
        dict(w=top(w), d=top(d), h=HN),
        look=LOOK,
        dims=dict(
            window_edge=top(1.43, "milky frame between outline and window", 0.12),
            top_edge_r=rear(0.45, "upper edge", 0.15),
            gap=top(0.37, "dark line round the key", 0.1),
            **more,
        ),
        profile=dict(
            kind="solids",
            what="true outline from above pulled up, with a dark window of its own outline; heights from the top face",
            base="top face",
            c="photo",
            src="TOP+REAR",
            tol=0.12,
            solids=[
                dict(xy=body, h=4.12, at=[0, 0, -1.5], colour=MILK),
                dict(xy=sm(0.12), h=0.28, at=[0, 0, 2.62], colour=MILK),
                dict(xy=sm(0.4), h=0.17, at=[0, 0, 2.9], colour=MILK),
                dict(xy=win, h=0.05, at=[0, 0, 3.05], colour=WIN),
            ],
        ),
        **KM,
        detail=detail + KD[:1] + ["No sign or word on the window."],
        refs=[
            ("TOP", "outline"),
            ("REAL_KN", "light off, from the front"),
            ("DJW_EN", "lit and unlit keys close up"),
            ("REAL_EN", "light off, at an angle"),
        ],
        build=["Pull the outline up 3.07 mm, round the upper edge 0.45 mm.", "Lay the window on top."],
        unknown=["what lies below the plate"],
        same_as=same,
    )


arcd = dict(encoder_side_r=top(19.3, "round side, same centre as the encoder", 0.15))
nav(
    "nav_outer_a",
    "Outer navigation key, rear left and front right",
    OUTB,
    OUTW,
    25.17,
    17.98,
    dict(
        opening_w=top(25.87, "key plus the gap; the round corner makes the true opening smaller", 0.15),
        opening_d=top(18.68, "the same", 0.15),
    ),
    [
        "One corner is a wide arc: it runs from the middle of the left side to the middle of the rear side. The outline is given point by point."
    ],
)
nav(
    "nav_outer_b",
    "Outer navigation key, rear right and front left",
    mx(OUTB),
    mx(OUTW),
    25.17,
    17.98,
    dict(opening_w=top(25.87, "key plus the gap", 0.15), opening_d=top(18.68, "the same", 0.15)),
    ["Mirror image of the other outer key."],
    "nav_outer_a",
)
nav(
    "nav_inner_a",
    "Inner navigation key, rear left and front right",
    INB,
    INW,
    25.15,
    17.96,
    arcd,
    [
        "Its side toward the encoder is a hollow arc of radius 19.3 round the encoder; the two tips are cut short and rounded.",
        "Its opening follows the outline; a rectangle round it would run into the opening of the encoder.",
    ],
)
nav(
    "nav_inner_b",
    "Inner navigation key, rear right and front left",
    mx(INB),
    mx(INW),
    25.15,
    17.96,
    arcd,
    ["Mirror image of the other inner key."],
    "nav_inner_a",
)

ENDLESS = dict(kind="rotate", axis="z", endless=True, range_deg=360)
SK = [
    [7.17, 0.5],
    [7.145, 3.3],
    [7.125, 5.0],
    [7.10, 6.1],
    [7.08, 7.3],
    [7.015, 8.8],
    [6.925, 10.0],
    [6.77, 11.2],
    [6.66, 12.0],
    [6.59, 12.45],
    [6.50, 12.9],
    [6.37, 13.2],
    [6.17, 13.5],
    [5.82, 13.8],
    [5.53, 14.0],
    [4.52, 14.3],
    [3.15, 14.6],
    [2.16, 14.75],
    [0, 14.9],
]
P.part(
    "knob_small",
    "Small endless knob",
    "encoder",
    dict(dia=rear(14.34, "14.29 where it is first seen, 3.3 above the face"), h=rear(14.9, "top 57.0 above the desk")),
    look=dict(type="encoder", style="smooth", cap_color=RUBBER, body_color=RUBBER, no_pointer=True),
    dims=dict(
        top_edge_dia=rear(13.0, "where the side turns into the dome"),
        dome_h=rear(2.0, "from there to the top"),
        gap_below=est(0.5, "a narrow dark gap is seen on the photos", 0.3),
        collar_dia=est(9.0, "hidden in the shadow", 2),
    ),
    profile=dict(
        kind="solids",
        what="turned outline: almost upright side, softly domed top; heights from the panel",
        base="top face",
        c="photo",
        src="REAR",
        tol=0.08,
        solids=[dict(rz=SK, colour=RUBBER), dict(cyl=[7.6, 1.4], at=[0, 0, -0.6], colour="#0c0c0d")],
    ),
    material="smooth rubber, or plastic with a rubber skin (est)",
    colour=RUBBER,
    finish="matt, soft, no grip ribs",
    detail=[
        "No pointer, no dot, no ribs: the position is shown only by the lights round it.",
        "Endless encoder (DJWORX, bonedo).",
    ],
    motion=dict(ENDLESS, note="nothing says that it can be pushed"),
    mount="push fit on the shaft (est)",
    refs=[
        ("REAR", "side outline"),
        ("TOP", "from above"),
        ("REAL_KN", "eight real knobs"),
        ("DJW_KN", "the same knobs on the sister PL-1"),
    ],
    build=["Revolve the outline."],
    unknown=["shaft", "clicks for each turn"],
)
EK = [
    [12.66, 0.4],
    [12.6, 1.5],
    [12.47, 3.4],
    [12.39, 4.0],
    [12.32, 4.9],
    [12.24, 5.9],
    [12.17, 6.8],
    [12.09, 7.7],
    [12.01, 8.5],
    [11.94, 9.5],
    [11.86, 10.0],
    [11.71, 10.5],
    [11.63, 10.7],
    [11.4, 10.9],
    [11.2, 11.2],
    [10.9, 11.4],
    [10.0, 11.65],
    [8.6, 12.0],
    [5.0, 12.35],
    [0, 12.53],
]
P.part(
    "knob_encoder",
    "Large push encoder knob",
    "encoder",
    dict(dia=top(25.3, "foot of the knob inside the ring"), h=rear(12.53, "top 54.6 above the desk")),
    look=dict(type="encoder", style="large", cap_color=RUBBER, body_color=RUBBER, light=ORANGE),
    dims=dict(
        top_edge_dia=rear(23.3, "where the side turns into the top"),
        side_lean_each=rear(0.8, "from the foot to 10 mm height", 0.15),
        dome_h=rear(0.9, "top above the edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned outline: side leaning in, small round edge, softly domed top; heights from the face plate",
        base="top face",
        c="photo",
        src="REAR+TOP",
        tol=0.12,
        solids=[dict(rz=EK, colour=RUBBER), dict(cyl=[16, 1.2], at=[0, 0, -0.7], colour="#0c0c0d")],
    ),
    material="smooth rubber, or plastic with a rubber skin (est)",
    colour=RUBBER,
    finish="matt, soft, no ribs",
    detail=["No mark on it.", "Push to press (bonedo: rotary push encoder)."],
    motion=dict(ENDLESS, press_mm=est(0.7, "usual push encoder", 0.5)),
    mount="push fit on the shaft (est)",
    refs=[
        ("REAR", "side outline"),
        ("TOP", "from above"),
        ("REAL_EN", "real knob at an angle"),
        ("DJW_EN", "real knob, ring lit"),
        ("HAND", "in use"),
    ],
    build=["Revolve the outline."],
    unknown=["shaft", "clicks for each turn"],
)
P.part(
    "encoder_ring",
    "Clear light ring round the encoder",
    "ring",
    dict(dia=top(29.2, "outer edge"), h=est(1.3, "1.0 let in, 0.3 above the face", 0.5)),
    dims=dict(
        inner_dia=top(25.5, "edge at the knob"),
        bright_band_inner_dia=top(26.6),
        bright_band_outer_dia=top(28.4),
        height_above_face=est(0.3, "looks slightly raised on two photos", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="ring with a round upper side; heights from 1.0 below the face",
        base="z 41.07",
        c="photo",
        src="TOP+REAL_EN",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [12.75, 0],
                    [14.6, 0],
                    [14.6, 1.0],
                    [14.45, 1.15],
                    [14.1, 1.27],
                    [13.7, 1.3],
                    [13.2, 1.25],
                    [12.85, 1.12],
                    [12.75, 1.0],
                    [12.75, 0],
                ],
                colour="#8a8178",
                alpha=0.6,
            )
        ],
    ),
    look=dict(type="led", style="ring", light=ORANGE),
    light=dict(colour=ORANGE, where="the whole ring"),
    material="clear plastic",
    colour="#8a8178",
    finish="clear and glossy; brownish when off, orange when lit",
    refs=[
        ("REAL_EN", "clear ring, light off"),
        ("DJW_EN", "lit ring"),
        ("TOP", "width"),
        ("REAL_KN", "light off, from the front"),
    ],
    build=["Revolve the small outline; glass-like material.", "Let it glow evenly."],
    unknown=["height above the plate"],
)
TW, TL, TR = 0.7, 2.05, 11.41
ticks = [
    dict(
        xy=rr(TW, TL, 0.34, n=3),
        h=0.05,
        at=[round(TR * math.sin(math.radians(a)), 3), round(-TR * math.cos(math.radians(a)), 3), 0],
        turn=a,
        colour="#3f3f42",
    )
    for a in [-157.5 + 22.5 * i for i in range(15)]
]
P.part(
    "led_ring_15",
    "Fifteen light marks round a small knob",
    "led",
    dict(dia=top(24.9, "outer ends of the marks"), h=est(0.05, "behind the gloss panel, no thickness to be seen", 0.05)),
    dims=dict(
        mark_w=top(TW, "one mark", 0.1),
        mark_len=top(TL, "one mark", 0.15),
        middle_circle_dia=top(2 * TR, "middle of the marks, eight rings alike within 0.02", 0.05),
        step_deg=top(22.5, "from -157.5 to +157.5 degrees; none at the front", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="fifteen short bars with round ends, every 22.5 degrees",
        base="top face",
        c="photo",
        src="TOP",
        tol=0.1,
        solids=ticks,
    ),
    look=dict(type="led", style="ring", light=ORANGE),
    light=dict(
        colour=ORANGE,
        where="one mark at a time in the maker picture: knob 1 mark +3, knob 2 mark 0 (rear), 3: -1, 4: -3, 5: +2, 6: +4, 7: +3, 8: +1 (counted clockwise from the rear)",
        off="#3f3f42",
    ),
    material="light behind the gloss panel",
    colour="#3f3f42",
    finish="dim grey bars when off",
    refs=[("TOP", "eight rings"), ("REAL_KN", "light off"), ("LIT", "lit"), ("BONEDO", "15 segments")],
    build=["Bars 0.7 x 2.05 on a circle of 22.8 mm.", "Lit: orange with a soft glow round it."],
)

# ==== places ==============================================================================================================
P.place("case_shell", "body", 76.2, 152.4, FOOT)
P.place("lid", "lid", 76.2, 152.4, rear(39.0, "upper side of the joint"), parent="body")
P.place("face_plate", "face_plate", top(76.18), top(152.3), Hf - 1.0, parent="lid")
P.place("knob_panel", "knob_panel", top(76.2), top(102.12), Hf - 1.0, parent="lid")
for i, (x, y, r, m) in enumerate(
    ((22.07, 26.53, None, None), (129.91, 26.53, None, True), (22.07, 282.75, 180, True), (129.91, 282.75, 180, None)), 1
):
    P.place("foot", f"foot_{i}", ud(x), ud(y), 0, rot=r, mirror=m, parent="body")
for i, (x, y) in enumerate(WELLS, 1):
    P.place(
        "foot_screw",
        f"foot_screw_{i}",
        ud(x),
        ud(y),
        est(9.0, "bottom of the well, looks black", 2),
        face="bottom",
        parent="body",
    )
P.place("mounting_plate", "mounting_plate", ud(76.08), ud(152.65), PLATE_Z, parent="body")
for i, x in enumerate((37.98, 114.2), 1):
    P.place("plate_screw", f"plate_screw_{i}", ud(x), ud(152.8), PLATE_Z, face="bottom", parent="mounting_plate")
P.place("underside_print", "underside_print", ud(76.0), ud(228.98), F0 + 0.24, parent="body")
P.place("serial_sticker", "serial_sticker", u_(101.0, "middle"), u_(246.0, "middle"), F0 + 0.14, parent="body")
P.place("date_sticker", "date_sticker", u_(105.15, "middle"), u_(254.85, "middle"), F0 + 0.14, parent="body")
P.place("usb_cable", "usb_cable", 230, 60, 0, shown=False, note="loose in the box")
P.put("usb_b", "rear.usb", (rear(76.2), rear(18.68)), "Rear", "USB", face="rear", face_y=2.3, label="USB")
for id, x, y in PADS:
    P.put("pad", id, (top(x), top(y)), "Trigger buttons", f"Pad {id[4:]}", label=id[4:], manual_ref="guide p.10: Trigger Buttons")
for id, x, y in KEYS:
    P.put("key_small", id, (top(x), top(y)), "Trigger buttons", f"Key {id[4:]}", label=id[4:])
for id, part, x, y, r, _ in NAV:
    P.put(
        part,
        f"nav_{id}",
        (top(x), top(y)),
        "Navigation control",
        "Navigation key, " + id.replace("_", " "),
        manual_ref="guide p.10: Navigation Control",
        **(dict(rot_deg=r) if r else {}),
    )
P.put(
    "knob_encoder",
    "encoder",
    (top(ENC[0]), top(ENC[1])),
    "Navigation control",
    "Push encoder",
    manual_ref="guide p.10: Navigation Control",
)
P.place("encoder_ring", "encoder_ring", top(ENC[0]), top(ENC[1]), Hf - 1.0, parent="face_plate")
for id, x, y in KNOBS:
    P.put("knob_small", id, (top(x), top(y)), "FX control", f"Knob {id[5:]}", label=id[5:], manual_ref="guide p.10: FX Control")
    P.place("led_ring_15", "leds_" + id[5:], top(x), top(y), Hf, parent="knob_panel")

# ==== printing ============================================================================================================
T = load_("top_prints")
for i in range(1, 9):
    P.text(str(i), T[f"k{i}"], "TOP", color=WHITE, level=0.02, note="white, bold; in front of the knob")
    P.text(str(i), T[f"s{i}"], "TOP", color=DIGIT, on=f"key_{i}", note="clear in the dark window: grey when off, bright when lit")
for i in range(1, 17):
    P.text(str(i), T[f"p{i}"], "TOP", color=DIGIT, on=f"pad_{i}", note="clear in the dark window: grey when off, bright when lit")
P.text("CMD", [80.0, 7.36, 96.23, 11.12], "TOP", color=WHITE, level=0.02, note="wide bold letters")
P.text(
    "DC-1",
    [99.2, 7.35, 114.76, 11.17],
    "TOP",
    color=WHITE,
    level=0.02,
    note="wide letters, only their outline is drawn, line about 0.35",
)
P.text("MIDI", [117.81, 8.6, 124.0, 11.17], "TOP", color=WHITE, level=0.02, note="wide bold letters")
P.text("CONTROLLER", [125.97, 8.6, 143.75, 11.17], "TOP", color=WHITE, level=0.02, note="wide bold letters")
P.brand([8.56, 5.67, 44.26, 13.0], "TOP", "maker's name in white")
S = load_("rear_shapes")
back = lambda L: [[round(Wf - x, 2), z] for x, z in L]
P.print(
    "printed_icon",
    [Wf - 81.83, 26.23, Wf - 71.63, 30.87],
    "REAR",
    face="rear",
    icon="USB sign",
    outlines=[back(L) for L in S["usb"]],
    color=WHITE,
)
P.text("USB", [Wf - 79.91, 8.08, Wf - 73.62, 11.17], "REAR", face="rear", color=WHITE, note="narrow bold letters")
P.print(
    "printed_icon",
    [Wf - 141.39, 22.88, Wf - 137.75, 27.99],
    "REAR",
    face="rear",
    icon="padlock with a K",
    outlines=[back(L) for L in S["lock"][:1]],
    color=WHITE,
    note="the K and the bow are left clear; inner outlines in the source picture",
    inner=None,
)

# ==== proof and words =====================================================================================================
P.gaps = [
    "No picture of the inside was found (looked on the maker's site, reviews, used-goods sites): wall thickness, posts and boards are unknown.",
    "No square-on picture of the left or right end wall; both walls are seen at an angle in the maker's Left and Right pictures and are plain apart from the step of the bay.",
    "Estimated: thickness of face plate, gloss panel and lid ledge; gap under the small knobs; height of the clear ring above the face (0.3 +- 0.3); key travel; depth of the foot screws; sheet thickness and groove depth of the mounting plate; USB cable.",
    "Depth of the rear panel (2.3) and height of the mounting plate (6.3 above the desk) come from one photo with a tolerance of 0.7 mm.",
    "The maker's rear picture shows the lock slot at z 16.8, a real DC-1 and a real PL-1 show it higher, near 19.3: the photo value is used.",
    "The underside was measured on the guide's drawing of the sister LC-1 and checked on a photo of a real DC-1: feet, wells, plate, screws and label field agree within about 1 mm.",
    "Small print on the underside cannot be read in the only photo of it.",
    "The studio's plain opening for the inner navigation keys is not given (a rectangle would run into the encoder opening): their true outline is in the face plate.",
    "Shops that refused to open (Thomann, B&H, zZounds, Adorama, Musician's Friend, Music Store and others) were left alone; no used DC-1 offer was found.",
    "No spare part of the DC-1 was found on its own.",
    "The checker says that the inner navigation keys overlap the encoder: only their bounding boxes do. The true outlines keep a band of 4.7 mm free round the light ring.",
    "USB cable: only its presence and colour are known (photo of the box).",
]
P.brief = dict(
    summary="A slim black module, 152 x 305 mm, 42 mm high without knobs: brushed black top, sixteen milky pads with dark windows, eight small keys, a glossy field with eight smooth knobs, and a big smooth encoder between eight navigation keys.",
    start_from="The sister packets behringer-cmd-pl-1 and behringer-cmd-mm-1 share case, feet, mounting plate, screws and socket.",
    new_shapes=[
        "Navigation keys: one wide round corner outside, a hollow arc toward the encoder inside; take the outlines from the parts.",
        "Clear light ring round the encoder.",
        "Dark window on a milky body: the frame is the body itself, not a print.",
    ],
    look=[
        "With the light off the keys are light grey, not white.",
        "The gloss panel mirrors the knobs; the face plate beside it does not.",
        "The brushed lines run from front to rear.",
    ],
)
P.play = [
    "16 pads and 8 small keys send notes; colour orange when off, blue when on.",
    "8 endless knobs, each with 15 lights.",
    "Turn the large encoder to scroll, push it to choose; the eight keys round it are free to assign.",
]
for k, f in (("LEFT", "cam-left"), ("RIGHT", "cam-right"), ("REAL", "cam-real"), ("LIT", "cam-lit"), ("REAL_KN", "cam-kn")):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.camera_file(
            k,
            f"work/{f}.json",
            note=dict(
                REAL="photo of the real unit: 32 key windows and 8 printed digits, places from the maker picture; pad 10, key 7, two navigation keys, the encoder ring and knob 3 were laid over it and fit",
                REAL_KN="photo of the real unit: 16 key windows and 8 printed digits",
            ).get(k),
        )
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="orthographic maker picture")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
