"""Native Instruments Traktor X1 MK3 packet (deck and effect controller with five small screens, 2023).
Run:  MEASURE_KIT=<kit folder> python3 packet.py [out folder]      (needs the private raw folder; see sources.json)

Places and sizes of the top come from the maker's outline drawing (DRAW, read to 0.05 to 0.1 mm), proven on sixteen photographs; heights
come from solved cameras (the picture and the drawing fitted together). The underside comes from two photographs of two real units solved
together (K78 + UBOT). x runs right from the left edge, y from the rear edge toward the player, z up from the desk; h counts from the top face.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/native-instruments-traktor-x1-mk3")
P = Packet("native-instruments-traktor-x1-mk3", raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
P.source(
    "DRAW",
    "Traktor-X1-specifications-page-02-drawing.jpg",
    title="Maker outline drawing: top, right side and front",
    kind="drawing",
    tag="drw",
    tol=0.1,
)
P.source(
    "SETUP",
    "Traktor-X1-setup-page-02-serial.jpg",
    title="Maker outline drawing of the underside with the label",
    kind="drawing",
    tag="drw",
    tol=1.0,
)
P.source(
    "MAKER",
    url="https://www.native-instruments.com/en/products/traktor/dj-controllers/traktor-x1/",
    kind="page",
    title="Maker product page: 129 x 323 x 56 mm, 754 g",
)
P.source(
    "Z1PAGE",
    url="https://www.native-instruments.com/products/traktor-z1",
    kind="page",
    title="Maker page of the sister unit Z1 MK2 with the same case: 129.22 x 323.22 x 55.96 mm, 754 g",
)
MAN = "Traktor_X1_MK3_Manual_English_0923.pdf"
for k, p, t in (
    ("M7", 7, "hardware overview, top with numbers"),
    ("M8", 8, "hardware overview, rear side and bottom lights"),
    ("M9", 9, "effect section"),
    ("M10", 10, "effect displays"),
    ("M12", 12, "Pattern Player"),
    ("M14", 14, "mixer mode"),
    ("M15", 15, "transport section"),
    ("M16", 16, "deck displays"),
    ("M17", 17, "settings: lights and colours"),
    ("M18", 18, "settings: encoders and Nudge keys"),
):
    P.source(k, MAN, page=p, title=f"Manual (English, 09/23), {t}")
S = lambda k, f, t, **kw: P.source(k, f, title=t, **kw)
S("TOP", "uuid-0de6a36e-3e47-939b-d9b0-d18af8460d96.jpg", "Maker picture straight from above, lit", tag="photo", tol=0.2)
S("DESIGN", "product-page-04-design.jpg", "Maker close-up of the rear half from the front, 8 px per mm")
S("GALA", "product-page-02-gallery-a.jpg", "Maker picture from the right, whole unit")
S("GALB", "product-page-02-gallery-b.jpg", "Maker close-up of effect knobs from the right, 14 px per mm")
S("DJWAY", "product-page-08-dj-your-way.jpg", "Maker picture from the front right")
S("IMG01", "traktor-kontrol-x1-image-01.png", "Maker picture from the front right, whole unit cut out")
S("AF", "native-instruments-traktor-kontrol-x1-mk3-341394.png", "The same maker picture, larger copy")
S("NOTIF", "poi-mobile-A-get-notified.jpg", "Maker picture from the front, whole unit")
S("POIB", "poi-mobile-B-playback-and-performance-controls.jpg", "Maker close-up of the transport keys")
S("POID", "poi-mobile-D-Browser-and-loop-controls.jpg", "Maker close-up of the browse and loop encoders")
S("POIE", "poi-mobile-E-color-coded-feedback.jpg", "Maker close-up of lit keys")
S("POIF", "poi-mobile-F-advanced-displays.jpg", "Maker close-up of the screens")
S("POIG", "poi-mobile-G-three-port-usb-hub.jpg", "Maker close-up of the USB sockets")
S("EYES", "X1_Eyes_On_Gear_FB.jpg", "Maker close-up straight from above, effects shown")
S("MIXER", "X1_Mixer_Mode_FB.jpg", "Maker close-up straight from above, mixer mode")
S("RED", "X1_Red_Alert_FB.jpg", "Maker picture: red bottom lights")
S("REAR", "Traktor-X1-specifications-page-01-hero.jpg", "Maker picture straight from behind, 3,840 px", tag="photo", tol=0.15)
S("CONN", "product-page-06-connections.jpg", "Maker close-up of the rear wall")
S("MREAR", "uuid-8c0e45ae-487e-e516-4103-a6619b1d4b2e.jpg", "Manual picture of the rear wall with numbers")
S("LIGHTS", "x1_lights_profile.jpg", "Maker picture of the left side, bottom lights on, 3,840 px", tag="photo", tol=0.2)
S("FXPIC", "uuid-8a997500-0c91-45cd-f9a3-a6a31ed27814.jpg", "Manual picture: effect section from above")
S("LOOP", "uuid-4022bd31-6a24-21f5-1479-8f0e0ab14d77.jpg", "Manual picture: browse and loop section from above")
S("TRANS", "uuid-caf681df-b6c9-8338-6cef-fa7470fb9140.jpg", "Manual picture: transport section from above")
S("HOT", "uuid-7cef1f04-3e23-4c2a-b518-08a42b4fd3ec.jpg", "Manual picture: hotcue keys from above")
S("SCR", "uuid-0ae15a2e-5772-14c0-dcc7-e80ede68fe1a.png", "Manual: one effect screen, 128 x 64 pixels, pixel for pixel")
S("CLIP", "cdm_Traktor-X1-1-clipping.jpg", "Photo straight from above on white (CDM), whole unit", tag="photo", tol=0.3)
S("K72", "cdm_DSC00072.jpg", "Photo of a real unit straight from above, lit, 13 px per mm (CDM)")
S("K78", "cdm_DSC00078.jpg", "Photo of the underside of a real unit, close, green lights on (CDM)", tag="photo", tol=0.4)
S("K83", "cdm_DSC00083-1.jpg", "Photo of a real unit at an angle (CDM)")
S("K93", "cdm_DSC00093.jpg", "Photo of a real unit at an angle, close (CDM)")
S("K110", "cdm_DSC00110.jpg", "Photo of the rear wall of a real unit (CDM)")
S("K111", "cdm_DSC00111.jpg", "Photo of a real unit from the front, clear lower case (CDM)")
S("PC1", "pcdn_Kontrol-X1-_MK3-1.jpg.optimal.jpg", "Photo of a real unit from above the front, lights off (DJ TechTools)")
S(
    "PC2",
    "pcdn_Kontrol-X1-_MK3-2.jpg.optimal.jpg",
    "Photo of the front third straight from above, lights off, 15 px per mm (DJ TechTools)",
)
S("PC3", "pcdn_Kontrol-X1-_MK3-3.jpg.optimal.jpg", "Photo of the rear part at an angle, lights off (DJ TechTools)")
S("THA", "thomann_19769661.jpg", "Thomann photo at an angle, 3,000 px")
S("THR", "thomann_19769679.jpg", "Thomann photo of the rear wall, 3,000 px")
S("DDR", "digitaldjtips_rearports.jpg", "Photo of the rear sockets (Digital DJ Tips)")
S("DDU", "digitaldjtips_underneath.jpg", "Photo of the underside, lights on (Digital DJ Tips)")
U = "imageflux_"
S("UBOT", U + "IMG_1785985051711.jpg", "Used unit A straight from below, lights off", tag="photo", tol=0.3)
S("UTOP", U + "IMG_1785984897782.jpg", "Used unit A from above, front half, lights off")
S("UTOP2", U + "IMG_1785984995044.jpg", "Used unit A from above, rear half, lights off")
S("UREAR", U + "IMG_1785985085908.jpg", "Used unit A straight from behind")
S("URIGHT", U + "IMG_1785985106469.jpg", "Used unit A, right side")
S("UFRONT", U + "IMG_1785985133473.jpg", "Used unit A, front end")
S("ULEFT", U + "IMG_1785985158004.jpg", "Used unit A, left side")
S("VBOT", U + "20260126_171304.jpg", "Used unit B from below, no clear film")
S("VREAR", U + "20260126_171329.jpg", "Used unit B straight from behind")
S("VRIGHT", U + "20260126_171425.jpg", "Used unit B, right side")
S("VBOX", U + "20260126_171641.jpg", "Used unit B, box and contents")
S("DECKF", "traktor-x1-mk3-transparent_49748e.jpg", "Front end under a dust cover, 2,280 px (Decksaver)")
S("DECKL", "traktor-x1-mk3-transparent_d1db69.jpg", "Left side under a dust cover, 2,400 px (Decksaver)")
S("Z1B", "sister/thomann_19633769.jpg", "Sister unit Z1 MK2 (same case) straight from below, 3,000 x 7,059 px")
S("Z1R", "sister/thomann_19635969.jpg", "Sister unit Z1 MK2 from behind, 3,000 px")
P.source(
    "DDT",
    url="https://www.digitaldjtips.com/reviews/native-instruments-traktor-x1-mk3/",
    kind="page",
    title="Digital DJ Tips review: gloss faceplate, translucent plastic bottom, centre-click knobs, plug set in the box",
)
P.source(
    "CDMP", url="https://cdm.link/traktor-x1-mk3-hands-on/", kind="page", title="Create Digital Music hands-on with close photos"
)

D_ = lambda v, how=None, tol=0.1: drw(v, "DRAW", how, tol)
X_ = lambda v, src, how=None, tol=0.2: photo(v, src, how, tol)
BELOW = (
    "two photos of two units from below solved together with the solder points of knobs and encoders as proof (0.12 to 0.16 mm)"
)
B_ = lambda v, how=None, tol=0.4: photo(v, "K78+UBOT", how or BELOW, tol)

# ---- crops of the pictures, worked out from the solved cameras ---------------------------------------------------------------
W0, D0, H0 = 129.37, 323.32, 38.08
CAMS = dict(
    DESIGN="design",
    GALA="galA",
    GALB="galB",
    DJWAY="djway",
    IMG01="img01",
    NOTIF="notif",
    EYES="eyes",
    MIXER="mixer",
    REAR="rear",
    LIGHTS="lights",
    K78="under",
)


def crop(key, x, y, r=14, z=None, r2=None):
    """pixel box of a place on the unit in a solved picture; None when it lies outside"""
    z = H0 if z is None else z
    r2 = r if r2 is None else r2
    if key in ("K72", "TOP"):
        H = json.load(open(f"{RAW}/work/{'h-keys' if key == 'K72' else 'h-man'}.json"))["H"]
        size = P.src[key]["px"]
        pr = lambda X, Y, Z: [
            sum(a * b for a, b in zip(H[i], (X, Y, 1))) / sum(a * b for a, b in zip(H[2], (X, Y, 1))) for i in (0, 1)
        ]
    else:
        c = json.load(open(f"{RAW}/work/cam-{CAMS[key]}.json"))
        size = c["frame"]

        def pr(X, Y, Z):
            d = [a - b for a, b in zip((X - W0 / 2, D0 / 2 - Y, Z), c["camera_position_mm"])]
            q = [sum(a * b for a, b in zip(row, d)) for row in c["rotation"]]
            return [c["focal_px"] * q[i] / q[2] + c["centre_px"][i] for i in (0, 1)]

    Q = [
        pr(x + a, y + b, z + h)
        for a in (-r, r)
        for b in (-r2, r2)
        for h in (-3, 12 if key not in ("REAR", "LIGHTS", "K78") else 3)
    ]
    box = [min(q[0] for q in Q), min(q[1] for q in Q), max(q[0] for q in Q), max(q[1] for q in Q)]
    box = [max(0, box[0]), max(0, box[1]), min(size[0], box[2]), min(size[1], box[3])]
    return [round(v) for v in box] if box[2] - box[0] > 20 and box[3] - box[1] > 20 else None


def R_(key, shows, *at, **kw):
    c = crop(key, *at, **kw) if at else None
    return (key, shows, c) if c else (key, shows)


# ---- body -----------------------------------------------------------------------------------------------------------------
W, D = D_(129.37, "widest line, the lower edge of the cover"), D_(323.32, "widest line, the lower edge of the cover")
TF = X_(38.08, "DRAW+LIGHTS+REAR", "side drawing 38.05, left side photo 38.1, mirror image of the unit in the desk 38.07", 0.1)
H = TF
FOOT = X_(2.06, "DRAW+LIGHTS", "gap under the clear case", 0.1)
EDGE = X_(20.06, "DRAW+REAR+LIGHTS", "lower edge of the cover above the desk", 0.1)
CX = 64.69
COL = [19.69, 45.69, 83.69, 109.69]
FXY = [64.62, 92.64, 120.62, 148.64]
FEET = [(19.48, 19.0), (109.9, 19.0), (19.48, 304.3), (109.9, 304.3)]
P.identity = dict(
    brand="Native Instruments",
    model="Traktor X1 MK3",
    maker="Native Instruments GmbH, Berlin",
    category="deck and effect controller",
    decks=2,
    mixer_channels=0,
    year_released=drw(2023, "M7", "manual 09/23", 0),
    status="current",
    made_in="China (label under the unit)",
    naming='Show as "in the style of a compact deck and effect controller"; never as the maker\'s product.',
    colours=["black, clear smoke-grey lower case"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=X_(0.9, "TOP+K72", "corner of the cover seen from above", 0.2),
    published=dict(
        width_mm=pub(129, "MAKER"),
        depth_mm=pub(323, "MAKER"),
        height_mm=pub(56, "MAKER", "with knobs and feet"),
        weight_g=pub(754, "MAKER"),
    ),
    measured=dict(
        overall_height_mm=X_(55.98, "DRAW+LIGHTS+GALB", "desk to the top of the knob pointers", 0.12),
        cover_lower_edge_mm=EDGE,
        flat_top_mm=[D_(126.05, "inner line"), D_(320.0, "inner line")],
        clear_case_top_mm=[X_(113.6, "REAR+K111"), X_(307.92, "LIGHTS+DRAW")],
        clear_case_bottom_mm=[X_(111.85, "REAR+K111"), X_(306.3, "LIGHTS")],
    ),
    feet=dict(
        count=4,
        dia_mm=20.0,
        centres_mm=[list(q) for q in FEET],
        note="flat black domes; places read in the outline drawing and proven on the left side photo and two photos from below",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color="#1b1b1c",
        legend_color="#e4e5e0",
        legend_dim_color="#5c6063",
        top_roughness=0.55,
        lower_case_color="#2c2f32",
        lower_case_alpha=0.45,
        glass_color="#050506",
    ),
)
P.materials = [
    dict(
        part="cover: top face and side walls",
        material="plastic moulded in one piece (no source names it; the reviews call it solid)",
        finish="fine even grain, satin; soft wide reflections",
        color="#1b1b1c",
        color_in_bright_light="#2b2b29",
        src="PC1+K72+UREAR",
    ),
    dict(
        part="lower case",
        material='clear plastic coloured smoke grey ("translucent plastic", DDT)',
        finish="outside smooth with a very fine matt bottom that blurs what lies deep behind it; ribs, sockets and board show through",
        color="#2c2f32",
        src="K111+K78+VBOT+DDT",
    ),
    dict(
        part="two display panels",
        material="clear sheet, black printed behind",
        finish="high gloss, mirrors the knobs",
        color="#010101",
        src="DDT+PC2+UREAR",
    ),
    dict(
        part="keys",
        material="plastic, legends let light through",
        finish="smooth satin, half a tone lighter than the cover when the light is low",
        color="#1d1d1e",
        src="PC2+K72+UTOP",
    ),
    dict(
        part="knobs and encoders",
        material="plastic (hard, seen without a rubber bloom)",
        finish="satin, fine moulded ribs; pointer strip glossy white",
        color="#1f1f20",
        src="GALB+UREAR",
    ),
    dict(
        part="feet",
        material="rubber or soft plastic (est, from the dull surface)",
        finish="matt",
        color="#1c1c1e",
        src="UBOT+K78",
    ),
]
P.specs = dict(
    power="USB bus for one unit; power supply 15 V 1.2 A for the USB hub and brighter lights (M8)",
    displays="5 small OLED screens, white, 128 x 64 pixels each (SCR gives the picture pixel for pixel)",
    bottom_lights="12, left and right half apart, 16 colours (M17)",
    usb="1 to the computer, 3-port hub: with the supply it feeds other units",
    weight_g=754,
)
P.io = [
    dict(panel="rear", what="USB type B, to the computer", count=1),
    dict(panel="rear", what="USB type A, hub", count=3),
    dict(panel="rear", what="DC in 15 V 1.2 A, round plug, plus inside", count=1),
]

# ---- case -----------------------------------------------------------------------------------------------------------------
BLK, KEYC, KNOBC = "#1b1b1c", "#1d1d1e", "#1f1f20"


def rr(w, d, r, x=0, y=0, n=6):
    return [
        [
            round(x + sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * i / n)), 3),
            round(y + sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * i / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def circle(r, x=0, y=0, n=48):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


ring = lambda *P_: [list(q) for q in P_] + [list(P_[0])]

P.part(
    "top_cover",
    "Top cover: the flat face",
    "plate",
    dict(
        w=D_(126.05, "inner line of the outline: where the edge bevel ends"),
        d=D_(320.0, "inner line"),
        h=est(2.0, "hidden: usual wall of a moulded cover; the wall is 1.45 mm at its lower edge", 0.5),
    ),
    material="plastic",
    colour=BLK,
    finish="fine grain, satin",
    mount="one moulding with the side walls (cover_walls); the split is only for the build",
    detail=[
        "26 openings: 4 slots for keys 22.6 x 12.6 in the mode row, 16 more in the key field, 12 round ones, 8 for the knob dishes, 2 pockets for the glass panels",
        "no screw, no seam and no printing on it except the vertical logo zone between the front key columns",
    ],
    refs=[
        R_("DRAW", "top view"),
        R_("TOP", "straight from above"),
        R_("PC2", "front third, real unit, lights off"),
        R_("UTOP2", "rear half, real unit, lights off"),
    ],
    build=[
        "Plate 126.05 x 320.0 mm, flush with the upper rim of cover_walls; join both.",
        "Cut the openings from assembly.json; round every opening edge by about 0.15 mm.",
        "Material: near black, roughness 0.55, very fine noise bump (grain about 0.1 mm).",
    ],
)
P.part(
    "cover_walls",
    "Top cover: side walls with bevel",
    "chassis",
    dict(w=W, d=D, h=X_(18.02, "DRAW+REAR+LIGHTS", "top face to lower edge", 0.08)),
    dims=dict(
        corner_r=X_(0.9, "TOP+K72", None, 0.2),
        bevel_run=D_(1.06, "between the two inner lines of the top view"),
        bevel_drop=X_(1.0, "REAR+LIGHTS", "height of the bevel seen from behind and from the left", 0.1),
        wall_lean_mm=D_(0.60, "the wall leans out by this much down to the lower edge"),
        edge_r=X_(0.5, "REAR+K110", None, 0.2),
        wall_thickness=X_(1.45, "Z1B", "lower edge seen from below on the sister unit", 0.15),
    ),
    profile=dict(
        what="four walls round, leaning out downward, with a flat bevel at the top",
        c="drw",
        src="DRAW+REAR+LIGHTS",
        tol=0.1,
        base="lower edge of the cover, 20.06 mm above the desk",
        solids=[
            dict(inset=[[0.5, 0], [0.15, 0.15], [0, 0.5], [0.60, 17.02], [1.66, 18.02]], w=129.37, d=323.32, r=0.9),
            dict(inset=[[0, -0.5], [1.1, 16.02]], w=126.47, d=320.42, r=0.5, cut=True),
            dict(box=[126.05, 320.0, 4], r=0.05, at=[0, 0, 16.0], cut=True),
        ],
    ),
    material="plastic",
    colour=BLK,
    finish="fine grain, satin; the walls look lighter than the top in light from the side",
    mount="screwed to the clear lower case from below with ten screws",
    detail=[
        "bevel at 43 degrees, sharp to the eye (0.1 mm edges)",
        "the lower edge stands 8 mm out over the clear case all round: a deep shadow line",
    ],
    refs=[
        R_("DRAW", "outline and side view"),
        R_("REAR", "rear wall and bevel", 64.7, 0, r=66, r2=2, z=29),
        R_("LIGHTS", "left wall", 0, 161, r=2, r2=160, z=29),
        R_("UFRONT", "front wall, real unit"),
        R_("URIGHT", "right wall, real unit"),
    ],
    build=[
        "Rounded box 129.37 x 323.32 at the lower edge, sides leaning in by 0.60 mm over 16.5 mm, then a bevel 1.06 wide and 1.0 high.",
        "Hollow with 1.45 mm walls; same material as the top.",
    ],
)

LX, LY = 64.74, 161.66  # middle of the clear lower case
lx, ly = lambda x: round(x - LX, 3), lambda y: round(y - LY, 3)
FEETL = [(lx(x), ly(y)) for x, y in FEET]
SCREWS = [
    (5.1, 5.1),
    (124.27, 5.1),
    (5.1, 78.4),
    (124.27, 78.4),
    (5.1, 162.0),
    (124.27, 162.0),
    (5.1, 245.0),
    (124.27, 245.0),
    (5.1, 318.2),
    (124.27, 318.2),
]
RY = 8.07  # rear wall of the clear case at the height of the sockets
wall = lambda x0, x1, z0, z1, r: dict(
    box=[round(x1 - x0, 2), round(z1 - z0, 2), 9],
    r=r,
    at=[lx((x0 + x1) / 2), ly(RY) + 4, round((z0 + z1) / 2 - 2.06, 3)],
    axis=[0, -1, 0],
    cut=True,
)
RIBY = [43.5 + 33.75 * k for k in range(8)]
LOWC, LA = "#2c2f32", 0.45
low = [
    dict(inset=[[1.15, 0], [0.85, 0.3], [0, 18.3]], w=113.6, d=307.92, r=2.65, alpha=LA),
    dict(inset=[[0.85, 2.64], [0, 18.5]], w=109.3, d=303.62, r=0.9, cut=True),
    wall(101.01, 114.53, 6.52, 18.68, 0.8),
    *[wall(x - 7.725, x + 7.725, 10.145, 18.055, 1.4) for x in (81.91, 60.73, 39.56)],
    wall(15.22, 25.70, 6.38, 18.66, 0.5),
    *[dict(cyl=[21.0, 1.0], at=[x, y, -0.5], cut=True) for x, y in FEETL],
    dict(cyl=[7.2, 0.6], at=[0.2, 0.2, -0.3], cut=True),
    dict(
        xy=rr(125.67, 319.62, 0.6),
        holes=[rr(109.3, 303.62, 0.9)] + [circle(2.375, lx(x), ly(y), 32) for x, y in SCREWS],
        h=1.6,
        at=[0, 0, 18.4],
        alpha=LA,
    ),
    dict(xy=rr(125.67, 319.62, 0.6), holes=[rr(109.3, 303.62, 0.9)], h=0.8, at=[0, 0, 20.0], alpha=LA),
]
low += [
    dict(pts=[[-0.74, 0], [0.74, 0], [0.58, 3.86], [-0.58, 3.86]], d=109.2, turn=90, at=[0, ly(y), 2.62], alpha=LA) for y in RIBY
]
low += [
    dict(pts=[[-0.65, 0], [0.65, 0], [0.375, 4.36], [-0.375, 4.36]], d=303.5, at=[lx(x), 0, 2.62], alpha=LA) for x in (46.8, 82.8)
]
low += [dict(rz=ring([1.1, 0], [2.4, 0], [2.4, 4.5], [1.1, 4.5]), at=[lx(x), ly(12.8), 2.62], alpha=LA) for x in (29.4, 71.1)]
P.part(
    "lower_case",
    "Clear lower case with rim, ribs and socket openings",
    "chassis",
    dict(
        w=X_(113.6, "REAR+K111", "top end of the clear walls, without the hidden rim", 0.15),
        d=X_(307.92, "LIGHTS+DRAW", "top end of the clear walls", 0.2),
        h=X_(20.8, "REAR+LIGHTS", "bottom 2.06, rim 20.46 to about 22.9 above the desk; the rim thickness is hidden", 0.8),
    ),
    dims=dict(
        bottom_w=X_(111.85, "REAR+K111", "x 8.75 to 120.6", 0.15),
        bottom_d=X_(306.3, "LIGHTS", "y 8.5 to 314.8", 0.2),
        wall_lean_deg=X_(2.7, "REAR+LIGHTS", "walls lean in downward", 0.4),
        corner_r=X_(1.8, "UBOT+K78", "upright corners at the bottom", 0.3),
        bottom_edge_r=X_(0.3, "REAR+LIGHTS", None, 0.15),
        wall_thickness=X_(2.15, "DECKF+UFRONT", "dark frame of the side walls seen end-on from the front: 2.1 and 2.1 mm", 0.25),
        floor_thickness=X_(2.64, "REAR+CONN", "floor inside at 4.70 above the desk", 0.15),
        rim_w=X_(125.67, "UBOT+Z1B", "rim starts 1.85 mm inside the edge of the cover", 0.3),
        rim_d=X_(319.62, "UBOT+Z1B", None, 0.3),
        rim_recess=est(0.4, "the rim lies a little higher than the edge of the cover; depth not readable", 0.3),
        rib_thickness=X_(1.16, "LIGHTS+K78", "cross ribs; 1.48 at the foot", 0.1),
        rib_top_above_desk=X_(8.5, "LIGHTS+K78", None, 0.8),
        rib_pitch=X_(33.75, "LIGHTS+K78+UBOT", "eight cross ribs at y 43.5 to 279.75", 0.1),
        long_ribs_x=[X_(46.8, "K78+REAR", None, 0.2), X_(82.8, "K78+REAR", None, 0.2)],
        usb_b_opening=[X_(13.52, "REAR", "x 101.01 to 114.53"), X_(12.16, "REAR", "z 6.52 to 18.68")],
        usb_a_opening=[X_(15.45, "REAR"), X_(7.91, "REAR")],
        dc_opening=[X_(10.48, "REAR", "x 15.22 to 25.70"), X_(12.28, "REAR", "z 6.38 to 18.66")],
        gate_mark_dia=B_(7.2, "round shallow mark in the middle of the underside at (64.9, 161.9)", 0.4),
        foot_well_dia=est(21.0, "dark line round the feet; the depth of the well is not visible", 0.5),
        screw_well_dia=X_(4.75, "Z1B+UBOT", None, 0.2),
    ),
    profile=dict(
        what="tub with an outward rim, eight cross ribs, two long ribs, five openings in the rear wall",
        c="photo",
        src="REAR+LIGHTS+K78+UBOT",
        tol=0.2,
        base="underside, 2.06 mm above the desk",
        solids=low,
    ),
    material="clear plastic, smoke grey",
    colour=LOWC,
    finish="walls smooth and glossy; the underside has a very fine matt skin: things that touch it look sharp, things deep behind it look soft",
    mount="rim screwed up into the cover with ten screws",
    light=dict(
        colour="#22d47e", where="glows from inside: twelve lights shine down through the floor and out through all four walls"
    ),
    detail=[
        "over a white ground the walls look #9e9d9b, over dark #353630, at the lower edge #2c2f32",
        "walls and floor seen end-on make a darker frame 2.1 to 2.6 mm wide in front, side and rear views",
        "the ribs show as fine dark lines from below and as short posts from the side",
    ],
    refs=[
        R_("LIGHTS", "left side with lights and ribs", 8, 161, r=2, r2=155, z=11),
        R_("REAR", "rear wall", 64.7, 8, r=60, r2=2, z=11),
        R_("K111", "front, unlit"),
        R_("UBOT", "whole underside, real unit"),
        R_("VBOT", "whole underside, second real unit"),
        R_("DECKF", "front wall with its dark frame"),
        R_("DECKL", "left wall with all eight ribs"),
        R_("URIGHT", "right wall, socket seen through it"),
    ],
    build=[
        "Tub with walls 2.15 and floor 2.64 mm thick; rim 125.67 x 319.62 at 20.46 mm above the desk, hidden under the cover.",
        "Glass shader: transmission 1, index 1.49, colour smoke grey with volume absorption so that 2.15 mm lets through about half of the light, roughness 0.05 on the walls and 0.25 on the underside.",
        "Openings: rounded, with a polished edge.",
    ],
    unknown=["thickness of the rim and its exact level under the cover", "depth of the wells under the feet"],
)

FILM = [B_(15.1, "left edge"), B_(81.0, "rear edge"), B_(113.45, "right edge"), B_(292.8, "front edge")]
P.part(
    "bottom_film",
    "Clear film on the underside",
    "label",
    dict(
        w=B_(
            98.35,
            "x 15.1 to 113.45; both units agree within 0.2 mm when the edge lies on the bottom face, not when it lies on the board",
            0.3,
        ),
        d=B_(211.8, "y 81.0 to 292.8", 0.6),
        h=est(0.1, "too thin to see", 0.05),
    ),
    dims=dict(corner_r=B_(2.0, None, 0.7)),
    profile=dict(
        what="thin rounded sheet",
        c="photo",
        src="K78+UBOT",
        tol=0.3,
        solids=[dict(xy=rr(98.35, 211.8, 2.0), h=0.1, colour="#8a8d90", alpha=0.10)],
    ),
    material="clear self-adhesive film (est, from what it does: inside its edge the board is sharp, outside it is blurred)",
    colour="#8a8d90",
    finish="glossy, almost invisible; its edge is a fine line",
    detail=["found on two of three real units: the second used unit has none, and there the board letters look soft everywhere"],
    refs=[
        R_("K78", "corner and edge of the film", 105, 285, r=12, z=2),
        R_("UBOT", "whole film below the label, rear edge just in front of it"),
        R_("VBOT", "the unit without it"),
    ],
    build=[
        "Sheet 98.35 x 211.8 x 0.1, corner radius 2, roughness 0.03; leave it out for the look of a unit whose owner took it off."
    ],
    unknown=["whether it is a film or a polished field in the mould"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=X_(98.4, "UBOT+VBOT", "x 15.0 to 113.4; second unit 97.9", 0.4),
        d=X_(47.2, "UBOT", "y 31.0 to 78.2", 0.5),
        h=est(0.1, "printed film", 0.05),
    ),
    dims=dict(
        corner_r=X_(0.9, "UBOT", None, 0.3),
        white_strip_d=X_(4.6, "UBOT", "along the edge toward the player", 0.3),
        sticker_1=[X_(46.0, "UBOT"), X_(16.8, "UBOT")],
        sticker_2=[X_(46.0, "UBOT"), X_(12.65, "UBOT")],
    ),
    profile=dict(
        what="black sheet, white strip, two white stickers on it",
        c="photo",
        src="UBOT",
        tol=0.3,
        base="outer side, below",
        solids=[
            dict(xy=rr(98.4, 47.2, 0.9), h=0.07, at=[0, 0, 0.03], colour="#17171a"),
            dict(xy=rr(98.4, 4.6, 0.4), h=0.03, at=[0, 21.3, 0], colour="#f2f2f2"),
            dict(xy=rr(46.0, 16.8, 1.0), h=0.03, at=[-24.85, -14.5, 0], colour="#f4f4f4"),
            dict(xy=rr(46.0, 12.65, 1.0), h=0.03, at=[-25.15, 0.67, 0], colour="#f4f4f4"),
        ],
    ),
    material="printed plastic film",
    colour="#17171a",
    finish="half gloss",
    printed="white text and marks on black; layout with every place in bottom_panel.prints",
    detail=[
        "the words read with the rear end of the unit at the top: seen from below they run from high x to low x",
        "it sits by hand: turned by 0.3 degrees on unit A",
    ],
    refs=[
        ("UBOT", "label of unit A", [150, 445, 350, 830]),
        ("VBOT", "label of unit B", [535, 225, 775, 330]),
        ("Z1B", "the same label on the sister unit, sharp enough to read every word", [700, 470, 1720, 2570]),
        ("SETUP", "maker drawing of the label (its width there is wrong)"),
    ],
    build=["Sheet 98.4 x 47.2; print from bottom_panel.prints; no serial numbers: use plain bars."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=D_(20.0, "side view"), h=X_(2.56, "DRAW+LIGHTS", "2.06 mm stand out; about 0.5 mm in a shallow well (est)", 0.3)),
    dims=dict(dome_radius=X_(24.0, "LIGHTS+DRAW", "curve of the foot in the side view", 2)),
    profile=dict(
        what="flat dome",
        c="photo",
        src="DRAW+LIGHTS",
        tol=0.15,
        base="desk",
        rz=[[0, 0], [2, 0.08], [4, 0.34], [6, 0.76], [8, 1.37], [9, 1.75], [9.7, 2.05], [10, 2.2], [10, 2.56], [0, 2.56]],
    ),
    material="rubber or soft plastic",
    colour="#1c1c1e",
    finish="matt, dusty grey in light",
    mount="glued into round shallow wells",
    detail=["it touches the desk only with its middle"],
    refs=[
        R_("LIGHTS", "left feet from the side", 19, 161, r=5, r2=160, z=2),
        ("UBOT", "all four from below", [70, 420, 160, 860]),
        ("URIGHT", "dome seen from the side", [1100, 730, 1210, 770]),
        R_("DRAW", "side view"),
    ],
    build=["Turn the outline; roughness 0.8."],
)
P.part(
    "rim_screw",
    "Case screw",
    "screw",
    dict(
        dia=X_(4.2, "Z1B+UBOT", "head", 0.15), h=est(1.5, "pan head sunk in a well; depth read as about flush with the rim", 0.4)
    ),
    dims=dict(cross_w=X_(2.3, "Z1B", None, 0.2), cross_slot=X_(0.75, "Z1B", None, 0.15)),
    profile=dict(
        what="low round head with cross slot",
        c="photo",
        src="Z1B+UBOT",
        tol=0.3,
        base="floor of its well, pointing down",
        solids=[
            dict(rz=[[0, 0], [2.1, 0], [2.1, 0.9], [1.9, 1.25], [1.3, 1.45], [0, 1.5]]),
            dict(box=[2.3, 0.75, 1.4], at=[0, 0, 0.6], cut=True),
            dict(box=[0.75, 2.3, 1.4], at=[0, 0, 0.6], cut=True),
        ],
    ),
    material="steel, black",
    colour="#1a1a1b",
    finish="satin black, bare metal glints in the cross",
    detail=[
        "ten of them: four corners and three on each long side. The maker drawing SETUP shows one more in the middle of each short side; real unit B has none at the front and the sister unit has none at both ends"
    ],
    refs=[
        ("UBOT", "five of them along the right side", [40, 850, 1240, 890]),
        ("VBOT", "both long sides and the front corners", [470, 180, 860, 960]),
        ("Z1B", "sharp, sister unit", [150, 130, 480, 400]),
    ],
    build=["Head with cross slot in a round well."],
)

# ---- display panels -------------------------------------------------------------------------------------------------------
GX = 64.685


def glass(id, name, d, yc, windows, holes, refs):
    win = [rr(w, h, 0.5, x - GX, y - yc) for x, y, w, h in windows]
    cut = [circle(10.5, x - GX, y - yc) for x, y in holes] + ([rr(22.6, 12.6, 1.3, CX - GX, 209.86 - yc)] if holes else [])
    P.part(
        id,
        name,
        "lens",
        dict(
            w=D_(116.17, "x 6.60 to 122.77"),
            d=D_(d, "printed line of the panel"),
            h=est(1.5, "only the edge of the panel is visible: clear layer over a black print", 0.5),
        ),
        dims=dict(
            corner_r=D_(2.2, None, 0.2),
            opening_w=D_(116.51, "visible line of the opening, 0.17 mm outside the panel all round"),
            opening_d=D_(d + 0.34, "same"),
            opening_corner_r=D_(2.35, None, 0.2),
            level_above_top_face=X_(0.0, "GALB+DESIGN", "flush with the cover", 0.1),
            windows=[
                dict(
                    centre_mm=[x, y],
                    w=X_(w, "DESIGN+K72+EYES", "clear field over the screen", 0.15),
                    d=X_(h, "DESIGN+K72+EYES", None, 0.15),
                    corner_r=0.5,
                )
                for x, y, w, h in windows
            ],
            **(
                {
                    "glass_hole_dia": D_(21.0, "round the encoder collars"),
                    "glass_hole_key": [D_(22.6, "round SHIFT"), D_(12.6, "round SHIFT")],
                }
                if holes
                else {}
            ),
        ),
        profile=dict(
            what="clear sheet with a black print behind it",
            c="drw",
            src="DRAW",
            tol=0.1,
            base="1.5 mm below the top face",
            solids=[
                dict(xy=rr(116.17, d, 2.2), holes=win + cut, h=0.7, colour="#020203"),
                dict(xy=rr(116.17, d, 2.2), holes=cut, h=0.8, at=[0, 0, 0.7], colour="#0a0a0c", alpha=0.18),
            ],
        ),
        material='clear plastic or glass sheet, black print on its back ("gloss faceplate", DDT)',
        colour="#020203",
        finish="high gloss, sharp mirror images of knobs and keys",
        mount="let into a pocket of the cover, flush",
        detail=[
            "the screens sit about 0.95 mm deep behind clear windows; with the screens off the windows are a trace lighter (#0b0f18) than the black round them"
        ],
        refs=refs,
        build=["Clear sheet 0.8 thick with roughness 0.02 over a black layer; windows cut only in the black layer."],
    )


FXW = [(CX - 41.3, 34.2, 23.5, 11.5), (CX, 34.2, 22.95, 11.5), (CX + 41.3, 34.2, 23.5, 11.5)]
DKW = [(45.69, 187.3, 23.05, 11.5), (83.69, 187.3, 23.05, 11.5)]
ENC = [(CX - 45, 179.84), (CX + 45, 179.84), (CX - 32, 209.86), (CX + 32, 209.86)]
glass(
    "glass_fx",
    "Display panel over the effects",
    22.08,
    35.69,
    FXW,
    [],
    [
        R_("DESIGN", "panel, lit", 64.7, 35.7, r=62, r2=14),
        R_("EYES", "from above", 64.7, 35.7, r=62, r2=14),
        R_("PC3", "real unit, screens off"),
        R_("UTOP2", "real unit, screens off"),
    ],
)
glass(
    "glass_deck",
    "Display panel of the browse and loop section",
    56.06,
    194.70,
    DKW,
    ENC,
    [
        R_("K72", "real unit, lit", 64.7, 195, r=60, r2=30),
        R_("LOOP", "from above, lit"),
        R_("UTOP", "real unit, off, shows wear and mirror gloss"),
        R_("POID", "close-up at an angle"),
    ],
)
P.part(
    "oled",
    "Small screen, 128 x 64 pixels",
    "display",
    dict(
        w=X_(21.74, "DESIGN+SCR", "128 pixels at 0.16985 mm", 0.1),
        d=X_(10.86, "DESIGN+SCR", "64 pixels", 0.1),
        h=est(0.3, "only its face shows", 0.1),
    ),
    look=dict(type="display", pixels=[128, 64], pixel_pitch_mm=0.16985, on="#d5d8d8", off="#0b0f18"),
    dims=dict(depth_below_top_face=X_(0.95, "DESIGN+GALB+K72", "how far the pixels shift against the edge of the window", 0.2)),
    profile=dict(what="flat panel", c="photo", src="DESIGN", tol=0.1, solids=[dict(box=[21.74, 10.86, 0.3], colour="#050507")]),
    material="OLED panel",
    colour="#050507",
    finish="black, white pixels with fine dark lines between them",
    light=dict(colour="#d5d8d8", where="pixels"),
    refs=[
        R_("DESIGN", "three upper screens", 64.7, 34, r=55, r2=8),
        ("SCR", "one screen pixel for pixel"),
        R_("K72", "two lower screens, real unit", 64.7, 187.3, r=32, r2=8),
        R_("M10", "what the screens show"),
        R_("M16", "what the deck screens show"),
    ],
    build=[
        "Emissive picture 128 x 64 pixels on a black field, closest sampling, thin dark grid between pixels; white, about 5 times as bright as the key legends.",
        "Typical contents with their pixel places are in extra.screens.",
    ],
)
SYM = [
    [-1.05, -2.75],
    [-1.05, -5.32],
    [-0.47, -5.9],
    [0.47, -5.9],
    [1.05, -5.32],
    [1.05, 5.32],
    [0.47, 5.9],
    [-0.47, 5.9],
    [-1.05, 5.32],
    [-1.05, -2.2],
    [0.2, -0.9],
    [-0.5, -0.9],
    [-0.5, 5.1],
    [-0.25, 5.35],
    [0.25, 5.35],
    [0.5, 5.1],
    [0.5, -5.1],
    [0.25, -5.35],
    [-0.25, -5.35],
    [-0.5, -5.1],
    [-0.5, -2.75],
]
P.part(
    "loop_indicator",
    "Loop lamp: loop sign in the glass",
    "led",
    dict(
        w=X_(2.1, "K72+LOOP", "outside", 0.1),
        d=X_(11.8, "K72+LOOP", "outside", 0.15),
        h=est(0.1, "lit window in the black print", 0.05),
    ),
    look=dict(type="led"),
    dims=dict(stroke=X_(0.55, "K72+LOOP", None, 0.1), depth_below_glass_face=X_(0.3, "K72", "apparent", 0.2)),
    profile=dict(
        what="long loop with an arrow head on its left side, open there",
        c="photo",
        src="K72+LOOP",
        tol=0.15,
        solids=[dict(xy=SYM, h=0.1, colour="#b8a7c3", glow=1.0)],
    ),
    material="window in the black print, light from behind",
    colour="#444444",
    finish="flush under the glass",
    light=dict(colour="#b8a7c3", where="the sign glows violet when a loop is active; dim when not"),
    refs=[
        R_("K72", "right one, real unit", 114.8, 210, r=6, r2=9),
        R_("LOOP", "both, lit"),
        R_("UTOP", "both, off"),
        R_("M16", "what it means"),
    ],
    build=["Outline from profile.xy as an emissive window; the same way round on both sides."],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------
DOME = [
    [0, -2],
    [10, -2],
    [10, 0.04],
    [9, 0.42],
    [8, 0.76],
    [7, 1.06],
    [6, 1.31],
    [5, 1.52],
    [4, 1.70],
    [3, 1.83],
    [2, 1.92],
    [1, 1.98],
    [0, 2.0],
]
LITR = ring([4.70, 1.56], [5.225, 1.46], [5.225, 1.50], [4.70, 1.60])
rk = dict(
    dia=D_(20.0, "circle in the top view; visible 19.7 to 19.85"),
    h=X_(2.0, "GALB+REAR+DJWAY", "middle of the crown above the top face", 0.15),
)
rd = dict(
    opening_dia=X_(20.95, "TOP+K72+DESIGN", "visible edge of the opening; the drawing has 20.6", 0.15),
    edge_height=X_(0.1, "GALB", "rim of the key above the top face", 0.1),
    crown_radius=X_(26.5, "GALB+DJWAY", "one ball surface from rim to rim", 3),
)
fxd = dict(rd, light_ring_od=X_(10.45, "TOP+EYES+DESIGN", None, 0.1), light_ring_line=X_(0.52, "EYES+DESIGN", None, 0.08))
FXB = dict(
    material="plastic, ring lets light through",
    colour="#222223",
    finish="smooth satin",
    motion=dict(kind="push", axis="z", travel_mm=est(0.6, "short tactile key, not measured", 0.3)),
    mount="from below through a round opening",
    light=dict(
        colour="#4eb0d5",
        where="thin ring; blue in effect mode, orange, turquoise or green in others; off it is a grey line #505050",
    ),
)
P.part(
    "key_fx",
    "Effect key, round with light ring",
    "button",
    rk,
    look=dict(type="button", shape="round", cap_color="#222223", ring=True),
    dims=fxd,
    profile=dict(
        what="flat ball cap",
        c="photo",
        src="GALB+DJWAY",
        tol=0.1,
        base="top face",
        solids=[dict(rz=DOME), dict(rz=LITR, colour="#4eb0d5", glow=1.0)],
    ),
    **FXB,
    refs=[
        R_("GALB", "close-up from the side", 109.7, 92.6, r=11),
        R_("DESIGN", "left column", 19.7, 92.6, r=12),
        R_("EYES", "from above", 19.7, 92.6, r=12),
        R_("PC3", "real unit, off"),
        R_("UREAR", "crown seen from behind"),
    ],
    build=["Turn the dome outline, edge radius 0.3; add the ring as an emissive band flush with the surface."],
)
DOTFX = dict(rz=[[0, 1.9], [0.45, 1.9], [0.42, 2.2], [0.25, 2.32], [0, 2.35]])
P.part(
    "key_fx_dot",
    "Effect key of the third row, with a feel dot",
    "button",
    dict(dia=rk["dia"], h=X_(2.35, "DESIGN+UTOP2", "crown 2.0 plus the dot", 0.2)),
    look=dict(type="button", shape="round", cap_color="#222223", ring=True),
    dims=dict(
        fxd,
        dot_dia=X_(0.9, "DESIGN+UTOP2+THA", None, 0.3),
        dot_height=est(0.35, "seen as a small bright point, height not readable", 0.2),
    ),
    profile=dict(
        what="as key_fx with a small raised dot in the middle",
        c="photo",
        src="GALB+DESIGN",
        tol=0.1,
        base="top face",
        solids=[dict(rz=DOME), dict(rz=LITR, colour="#4eb0d5", glow=1.0), DOTFX],
    ),
    **FXB,
    refs=[
        R_("DESIGN", "third row, left", 19.7, 120.6, r=12),
        R_("UTOP2", "real unit, off: dots of the third row"),
        R_("EYES", "from above", 109.7, 120.6, r=12),
    ],
    build=["key_fx plus one dot, diameter 0.9, height 0.35, in the middle."],
)
P.part(
    "key_transport",
    "PLAY and SYNC key, round",
    "button",
    rk,
    look=dict(type="button", shape="round", cap_color="#222223"),
    dims=rd,
    profile=dict(what="flat ball cap", c="photo", src="GALB+DJWAY", tol=0.1, base="top face", solids=[dict(rz=DOME)]),
    material="plastic, legend lets light through",
    colour="#222223",
    finish="smooth satin",
    motion=dict(kind="push", axis="z", travel_mm=est(0.6, "short tactile key, not measured", 0.3)),
    mount="from below through a round opening",
    light=dict(colour="#91c28b", where="only the word: PLAY green, SYNC blue (red when out of phase)"),
    refs=[
        R_("K72", "PLAY and SYNC, real unit", 96.7, 304.6, r=25, r2=11),
        R_("PC2", "real unit, off"),
        R_("TRANS", "from above, lit"),
        R_("POIB", "at an angle"),
    ],
    build=["Same dome as key_fx without the ring; the word is a flush emissive window."],
)
KD = dict(
    opening_w=X_(22.6, "DRAW+K72", "line in the top view", 0.1),
    opening_d=X_(12.6, "DRAW+K72", None, 0.1),
    opening_corner_r=X_(1.3, "K72+PC2", None, 0.2),
    corner_r=X_(0.75, "K72+PC2", None, 0.1),
    flat_top_w=X_(21.6, "K72", None, 0.1),
    flat_top_d=X_(11.67, "K72", None, 0.1),
    edge_r=X_(0.18, "GALB+PC3", "narrow bright line round the top", 0.08),
)
KI = [[0, -1.5], [0, 1.8], [0.05, 1.92], [0.17, 2.0]]
ks = dict(
    w=D_(21.95, "line in the top view 22.0; key tops of two real units 21.95"),
    d=D_(11.93, "line in the top view 12.0"),
    h=X_(2.0, "REAR+GALB+PC3", "flat top above the top face", 0.1),
)
KM = dict(
    material="plastic, legend lets light through",
    colour=KEYC,
    finish="smooth satin, a touch glossier than the cover",
    motion=dict(kind="push", axis="z", travel_mm=est(0.5, "short tactile key, not measured", 0.3)),
    mount="from below through its opening",
)
HB = [
    "Box 21.95 x 11.93, corner radius 0.75, 0.33 mm gap all round, upper edges rounded by about 0.18.",
    "Legend as a flush window: emissive when lit, grey when off.",
]
P.part(
    "key_22x12",
    "Key 22 x 12: hotcue 1 and 2, arrows, CUE, REV",
    "button",
    ks,
    look=dict(type="button", shape="rect", corner_r=0.75, cap_color=KEYC),
    dims=KD,
    profile=dict(
        what="flat key with upright sides",
        c="photo",
        src="REAR+GALB",
        tol=0.1,
        base="top face",
        solids=[dict(inset=KI, w=21.95, d=11.93, r=0.75)],
    ),
    light=dict(colour="#4aadd6", where="only the legend"),
    **KM,
    refs=[
        R_("K72", "key field, real unit", 32.7, 262, r=26, r2=32),
        R_("PC2", "real unit, off"),
        R_("HOT", "hotcue keys, lit"),
        R_("TRANS", "from above"),
        R_("UTOP", "used unit"),
    ],
    build=HB,
)


def feel(x):
    return dict(rz=[[0, 1.9], [0.7, 1.9], [0.66, 2.2], [0.45, 2.36], [0, 2.4]], at=[x, 0, 0])


for n, x, side in ((3, -6.45, "left"), (4, 6.45, "right")):
    P.part(
        f"key_hotcue_{n}",
        f"Hotcue {n} key, with a feel dot at its {side} end",
        "button",
        dict(ks, h=X_(2.4, "PC2+K72", "flat top 2.0 plus the dot", 0.2)),
        look=dict(type="button", shape="rect", corner_r=0.75, cap_color=KEYC),
        dims=dict(
            KD,
            dot_dia=X_(1.4, "PC2+K72", None, 0.15),
            dot_x=X_(x, "PC2+K72", "from the middle of the key", 0.15),
            dot_height=est(0.4, "shadow of the dot, not readable", 0.2),
        ),
        profile=dict(
            what="key_22x12 with one raised dot",
            c="photo",
            src="REAR+PC2",
            tol=0.1,
            base="top face",
            solids=[dict(inset=KI, w=21.95, d=11.93, r=0.75), feel(x)],
        ),
        light=dict(colour="#4aadd6", where="only the legend"),
        **KM,
        refs=[
            R_("PC2", f"real unit, off: raised dots on hotcue 3 and 4"),
            R_("K72", "real unit, lit", 45.69 if n == 4 else 19.69, 252.7, r=13, r2=8),
            R_("UTOP", "used unit, dots visible on hotcue 3 and 4"),
        ],
        build=HB + [f"One smooth dot, diameter 1.4, height 0.4, {abs(x)} mm {side} of the middle."],
    )
VG = [[-11, -1.5], [11, -1.5], [11, 2.0], [2.025, 2.0], [0, 0.05], [-2.025, 2.0], [-11, 2.0]]
P.part(
    "key_assign",
    "Deck Assign key: one bar with a V groove across",
    "button",
    dict(w=D_(22.0, "line in the top view"), d=D_(11.95, "line in the top view"), h=X_(2.0, "REAR+PC3", None, 0.1)),
    look=dict(type="button", shape="rect", corner_r=0.75, cap_color=KEYC, halves=2),
    dims=dict(
        KD,
        groove_w=X_(4.05, "REAR+PC3+DESIGN", "at the top, across the whole depth of the key", 0.15),
        groove_depth=X_(1.95, "REAR+PC3", "down to the level of the cover", 0.15),
    ),
    profile=dict(
        what="flat key with a V groove in the middle: reads as two keys",
        c="photo",
        src="REAR+PC3",
        tol=0.1,
        base="top face",
        solids=[dict(pts=VG, d=11.95, within=dict(inset=KI, w=22.0, d=11.95, r=0.75))],
    ),
    light=dict(colour="#f6c18c", where="the arrow of the assigned side: bright orange"),
    **KM,
    refs=[
        R_("REAR", "groove seen from behind", 109.7, 9, r=13, r2=2, z=40),
        R_("PC3", "real unit, off: both keys at an angle"),
        R_("DESIGN", "lit", 19.7, 14.6, r=14, r2=9),
        R_("UREAR", "real unit from behind"),
        R_("M7", "number 1 of the overview"),
    ],
    build=[
        "Key 22 x 11.95 like the others; cut a V 4.05 wide and 1.95 deep across the middle.",
        "Left and right half are pressed on their own: rock the key about the groove by about 1 degree.",
    ],
    unknown=["whether the two halves are one moulding"],
)
P.part(
    "key_mode",
    "Mode Select key, square",
    "button",
    dict(w=D_(11.95, "line in the top view"), d=D_(11.95, "line in the top view"), h=X_(2.0, "REAR+PC3", None, 0.1)),
    look=dict(type="button", shape="rect", corner_r=0.75, cap_color=KEYC),
    dims=dict(KD, opening_w=X_(12.6, "DRAW+DESIGN", None, 0.1)),
    profile=dict(
        what="flat square key",
        c="photo",
        src="REAR+PC3",
        tol=0.1,
        base="top face",
        solids=[dict(inset=KI, w=11.95, d=11.95, r=0.75)],
    ),
    light=dict(colour="#f6c18c", where="the three bars"),
    **KM,
    refs=[
        R_("REAR", "from behind", 64.7, 9, r=9, r2=2, z=40),
        R_("DESIGN", "lit", 64.7, 14.6, r=9),
        R_("PC3", "real unit, off"),
        R_("M7", "number 2 of the overview"),
    ],
    build=["Square key 11.95, otherwise like key_22x12."],
)
P.part(
    "key_shift",
    "SHIFT key in the glass",
    "button",
    ks,
    look=dict(type="button", shape="rect", corner_r=0.75, cap_color=KEYC),
    dims={("glass_" + k if k.startswith("opening") else k): v for k, v in KD.items()},
    profile=dict(
        what="as key_22x12",
        c="photo",
        src="K72+GALB",
        tol=0.1,
        base="top face",
        solids=[dict(inset=KI, w=21.95, d=11.93, r=0.75)],
    ),
    light=dict(colour="#b0acc5", where="only the word: pale violet"),
    **KM,
    refs=[
        R_("K72", "real unit, lit", 64.7, 209.9, r=14, r2=9),
        R_("LOOP", "from above"),
        R_("UTOP", "used unit, off"),
        R_("POID", "at an angle"),
    ],
    build=["key_22x12; its opening is cut in the glass panel, not in the cover."],
)


# ---- knobs and encoders ---------------------------------------------------------------------------------------------------
def ribs(n, r0, z0, r1, z1, d=0.44):
    return [
        dict(
            path=[
                [round(r0 * math.sin(2 * math.pi * (k + 0.5) / n), 3), round(-r0 * math.cos(2 * math.pi * (k + 0.5) / n), 3), z0],
                [round(r1 * math.sin(2 * math.pi * (k + 0.5) / n), 3), round(-r1 * math.cos(2 * math.pi * (k + 0.5) / n), 3), z1],
            ],
            dia=d,
        )
        for k in range(n)
    ]


KRZ = [
    [0, -0.6],
    [6.35, -0.6],
    [6.35, 0],
    [6.12, 5.89],
    [5.90, 5.89],
    [5.63, 14.6],
    [5.85, 14.84],
    [5.80, 15.15],
    [5.55, 15.5],
    [5.25, 15.78],
    [5.0, 15.92],
    [4.9, 15.92],
    [4.15, 15.86],
    [0, 15.74],
]
stadium = lambda w, l, y: [
    [round(w / 2 * math.cos(math.radians(a)), 3), round(y + (l - w) / 2 + w / 2 * math.sin(math.radians(a)), 3)]
    for a in range(0, 181, 15)
] + [
    [round(w / 2 * math.cos(math.radians(a)), 3), round(y - (l - w) / 2 + w / 2 * math.sin(math.radians(a)), 3)]
    for a in range(180, 361, 15)
]
P.part(
    "knob",
    "Effect knob with raised pointer",
    "knob",
    dict(
        dia=X_(12.7, "GALB+DJWAY+DRAW", "foot of the body; 12.24 where the ribs start, 11.7 at the top", 0.12),
        h=X_(17.90, "GALB+DRAW+LIGHTS", "top of the pointer above the top face", 0.07),
    ),
    look=dict(type="knob", pointer="raised fin with white strip", cap_color=KNOBC, pointer_color="#e9e9e9"),
    dims=dict(
        top_dia=X_(11.7, "GALB", "upper end of the ribs", 0.1),
        flat_top_height=X_(15.92, "GALB+DRAW", None, 0.06),
        ribs_from=X_(5.89, "GALB", "height above the top face", 0.1),
        ribs_to=X_(14.84, "GALB", None, 0.1),
        ribs_count=X_(48, "GALB+DESIGN", "counted over the visible part", 1),
        rib_depth=X_(0.22, "GALB", None, 0.06),
        dished_top_dia=X_(8.3, "GALB+DESIGN", None, 0.2),
        pointer_top_w=X_(1.95, "GALB+DESIGN", None, 0.08),
        pointer_foot_w=X_(2.65, "GALB+DESIGN", None, 0.1),
        pointer_from_r=X_(1.05, "DESIGN", "inner end, an upright step", 0.15),
        pointer_to_r=X_(7.3, "DESIGN+GALB", "outer end at the top; 7.7 at the foot", 0.1),
        strip_len=X_(5.8, "DESIGN+EYES", None, 0.15),
        strip_w=X_(1.1, "DESIGN+EYES", None, 0.1),
        strip_centre_r=X_(4.11, "DESIGN+EYES", None, 0.1),
    ),
    profile=dict(
        what="slim body, smooth below and finely ribbed above, with a fin across the top that runs down the side",
        c="photo",
        src="GALB+DESIGN+DJWAY",
        tol=0.1,
        base="top face",
        solids=[dict(rz=KRZ)]
        + ribs(48, 5.90, 5.89, 5.63, 14.8)
        + [
            dict(
                pts=[[-1.325, 0], [1.325, 0], [0.975, 17.65], [0.8, 17.9], [-0.8, 17.9], [-0.975, 17.65]], d=5.3, at=[0, -3.7, 0]
            ),
            dict(rz=[[0, 0], [1.325, 0], [0.975, 17.65], [0.8, 17.9], [0, 17.9]], at=[0, -6.35, 0]),
            dict(xy=stadium(1.1, 5.8, -4.11), h=0.05, at=[0, 0, 17.88], colour="#e9e9e9"),
        ],
    ),
    material="hard plastic",
    colour=KNOBC,
    finish="satin; top smooth, ribs fine and even; white strip glossy",
    motion=dict(
        kind="turn",
        axis="z",
        range_deg=est(300, "the drawing shows one pointer at its lower stop at about 205 degrees", 15),
        detent="click in the middle (DDT)",
    ),
    mount="pushed on a potentiometer shaft",
    detail=[
        "a sharp step at 5.89 mm: the ribs stand out from the smooth foot",
        "the fin rises 2 mm over the flat top and ends as an upright rounded rib that touches the dish",
    ],
    refs=[
        R_("GALB", "close-up", 83.7, 92.6, r=11),
        R_("DESIGN", "from the front", 45.7, 120.6, r=11),
        R_("EYES", "from above", 45.7, 92.6, r=11),
        R_("UREAR", "two of them from behind, real unit"),
        R_("PC3", "real unit, off"),
        R_("VRIGHT", "side view, real unit"),
    ],
    build=[
        "Turn the body, add 48 half-round ribs, add the fin as a tapered prism with a half-round outer end.",
        "White strip: 5.8 x 1.1 with round ends, 0.03 raised, roughness 0.15.",
    ],
)
P.part(
    "knob_dish",
    "Dish round an effect knob",
    "ring",
    dict(dia=D_(20.0, "circle in the top view; visible 19.9"), h=est(1.5, "only its upper side shows", 0.5)),
    dims=dict(
        opening_dia=D_(21.0, "outer circle"),
        rim_level=X_(0.0, "GALB", "flush with the cover", 0.1),
        dish_depth=est(0.6, "shading of the inner side; not readable as a number", 0.3),
        rim_bevel=X_(0.35, "GALB+K93", "bright line", 0.15),
    ),
    profile=dict(
        what="shallow dish with a bevelled bright rim, hole in the middle for the knob",
        c="photo",
        src="GALB+DESIGN",
        tol=0.3,
        base="1.5 mm below the top face",
        solids=[dict(rz=ring([6.5, 0], [10, 0], [10, 1.3], [9.65, 1.5], [9.4, 1.42], [8.4, 1.1], [7.4, 0.95], [6.5, 0.9]))],
    ),
    material="plastic",
    colour="#18181a",
    finish="smooth, a little glossier than the cover: the rim shows as a fine light circle",
    mount="fixed, does not turn",
    refs=[
        R_("GALB", "close-up", 83.7, 120.6, r=11),
        R_("DESIGN", "from the front", 45.7, 148.6, r=11),
        R_("UTOP2", "real unit from above"),
        R_("K93", "real unit at an angle"),
    ],
    build=["Turned ring, outer diameter 20.0 in a 21.0 opening; the 0.5 mm gap is dark."],
)
ERZ = [
    [0, -1],
    [8.35, -1],
    [8.24, 6.15],
    [7.98, 6.15],
    [7.68, 13.2],
    [7.9, 13.35],
    [7.75, 13.75],
    [7.45, 14.02],
    [7.2, 14.1],
    [6.35, 14.1],
    [5.6, 13.7],
    [4.2, 13.25],
    [2.4, 12.98],
    [0, 12.9],
]
P.part(
    "encoder",
    "Push encoder knob",
    "encoder",
    dict(
        dia=X_(16.7, "GALA+DJWAY+DRAW", "foot; 16.4 where the ribs start, 15.8 at the top", 0.15),
        h=X_(14.1, "GALA+DRAW+LIGHTS", "rim above the top face", 0.17),
    ),
    look=dict(type="encoder", cap_color=KNOBC, pointer=None),
    dims=dict(
        top_dia=X_(15.8, "GALA+DJWAY", None, 0.15),
        ribs_from=X_(6.15, "GALA+DJWAY", "height above the top face", 0.15),
        ribs_to=X_(13.35, "GALA+DJWAY", None, 0.15),
        ribs_count=X_(52, "K93+GALA", "counted over the visible part", 1),
        dished_top_dia=X_(12.7, "TOP+K72", None, 0.15),
        dish_depth=est(1.2, "read from the mirror gloss in the dish", 0.4),
    ),
    profile=dict(
        what="round cap with a hollow finger dish, ribbed upper part, smooth foot",
        c="photo",
        src="GALA+DJWAY+K72",
        tol=0.15,
        base="top face",
        solids=[dict(rz=ERZ)] + ribs(52, 7.98, 6.15, 7.68, 13.3),
    ),
    material="hard plastic",
    colour=KNOBC,
    finish="satin, the dish smooth",
    motion=dict(kind="turn and push", axis="z", range_deg="endless", travel_mm=est(0.5, "push switch, not measured", 0.3)),
    mount="pushed on an encoder shaft",
    detail=["no pointer and no mark"],
    refs=[
        R_("K72", "real unit from above", 32.7, 209.9, r=11),
        R_("POID", "close-up"),
        R_("GALA", "from the right", 96.7, 209.9, r=12),
        R_("UTOP", "used unit, off"),
        R_("UFRONT", "side view, real unit"),
    ],
    build=["Turn the outline with the hollow top; 52 half-round ribs from 6.15 to 13.35 mm; smooth foot."],
)
P.part(
    "encoder_collar",
    "Collar round an encoder",
    "ring",
    dict(dia=D_(20.0, "circle in the top view; visible 19.6"), h=est(1.5, "only its upper side shows", 0.5)),
    dims=dict(
        glass_hole_dia=D_(21.0, "hole in the panel"),
        inner_dia=X_(17.0, "K72", None, 0.3),
        rim_level=X_(0.0, "GALA+K72", "flush with the glass", 0.15),
    ),
    profile=dict(
        what="narrow dished ring",
        c="photo",
        src="K72+GALA",
        tol=0.3,
        base="1.5 mm below the top face",
        solids=[dict(rz=ring([8.5, 0], [10, 0], [10, 1.35], [9.85, 1.5], [9.6, 1.45], [8.9, 1.1], [8.5, 1.0]))],
    ),
    material="plastic",
    colour="#19191b",
    finish="satin, dull against the gloss panel",
    mount="fixed in the panel",
    refs=[
        R_("K72", "real unit from above", 96.7, 209.9, r=11),
        R_("POID", "close-up"),
        R_("UTOP", "used unit"),
        R_("PC1", "real unit at an angle"),
    ],
    build=["Turned ring in a 21.0 hole of the glass."],
)

# ---- rear wall ------------------------------------------------------------------------------------------------------------
RV = dict(tol=0.15)
NI_ = "#a9abae"
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=X_(11.03, "REAR", "nickel frame"),
        hgt=X_(10.03, "REAR", "nickel frame"),
        protrude=est(0.0, "sits behind the opening", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        hole=[X_(9.38, "REAR", "x 102.68 to 112.06"), X_(8.38, "REAR", "z 8.92 to 17.30")],
        tongue=[X_(5.41, "REAR"), X_(2.96, "REAR")],
        housing=[X_(16.3, "REAR", "black frame behind the wall"), X_(14.91, "REAR")],
        shell_reaches_to_y=X_(30.4, "URIGHT+VRIGHT", "bright metal seen through the right wall from y 18 to 30", 1.0),
    ),
    profile=dict(
        what="metal shell with a square hole, two upper corners cut, tongue inside",
        c="photo",
        src="REAR+CONN",
        tol=0.2,
        base="outside of the clear rear wall",
        solids=[
            dict(xy=rr(16.3, 14.91, 0.4, -0.44, 0.85), holes=[rr(11.1, 10.1, 0.3)], h=8.0, at=[0, 0, -10.4], colour="#0c0c0d"),
            dict(
                xy=rr(11.03, 10.03, 0.4),
                holes=[[[-4.69, 4.19], [4.69, 4.19], [4.69, -2.5], [3.0, -4.19], [-3.0, -4.19], [-4.69, -2.5]]],
                h=16.0,
                at=[0, 0, -18.0],
                colour=NI_,
                metal=True,
            ),
            dict(box=[9.3, 8.3, 1.0], at=[0, 0, -10.5], colour="#4a0d12"),
            dict(box=[5.41, 2.96, 7.0], r=0.2, at=[0.08, 0.24, -9.6], colour="#9c1a24"),
        ],
    ),
    material="nickel-plated steel, red plastic tongue",
    colour=NI_,
    finish="bright metal",
    standard="USB 2.0 type B receptacle",
    refs=[
        R_("REAR", "straight from behind", 107.4, 8, r=9, r2=1, z=13),
        R_("CONN", "close-up"),
        R_("UREAR", "real unit: red inside"),
        R_("THR", "at an angle, 3,000 px"),
        R_("MREAR", "number 1"),
    ],
    build=["Socket behind a rounded opening of the clear wall; the shell goes 22 mm deep and shows through the right wall."],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=X_(13.05, "REAR", "metal shell"),
        hgt=X_(6.88, "REAR", "metal shell"),
        protrude=est(0.0, "flush with the bottom of the opening", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        tongue=[X_(11.0, "REAR"), X_(1.81, "REAR", "z 12.30 to 14.11")],
        shell_reaches_to_y=B_(19.8, "underside of the shells seen through the floor", 0.8),
    ),
    profile=dict(
        what="flat metal shell, tongue in the lower half with four contacts on top",
        c="photo",
        src="REAR+CONN",
        tol=0.2,
        base="outside of the clear rear wall",
        solids=[
            dict(xy=rr(13.05, 6.88, 0.5), holes=[rr(12.35, 6.2, 0.3)], h=11.4, at=[0, 0, -11.7], colour=NI_, metal=True),
            dict(box=[12.4, 6.3, 0.5], at=[0, 0, -11.5], colour="#0b0b0c"),
            dict(box=[11.0, 1.81, 9.5], r=0.15, at=[0, 0.9, -11.0], colour="#5d6368"),
        ]
        + [dict(box=[1.0, 0.15, 7.0], at=[x, -0.06, -9.5], colour="#c9a14a", metal=True) for x in (-3.5, -1.0, 1.0, 3.5)],
    ),
    material="nickel-plated steel, grey tongue, gold contacts",
    colour=NI_,
    finish="bright metal, black inside",
    standard="USB 2.0 type A receptacle",
    refs=[
        R_("REAR", "middle one", 60.7, 8, r=9, r2=1, z=14),
        R_("CONN", "close-up"),
        R_("POIG", "close-up at an angle"),
        R_("UREAR", "real unit"),
        R_("MREAR", "numbers 2"),
    ],
    build=["Shell in a rounded opening 15.45 x 7.91 of the clear wall; the clear edge of the opening catches light."],
)
P.part(
    "dc_jack",
    "Power socket",
    "socket",
    dict(w=X_(8.61, "REAR"), hgt=X_(11.24, "REAR"), protrude=est(0.0, "behind the opening", 0.3)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=X_(6.85, "REAR"), pin_dia=X_(2.0, "REAR+CONN", None, 0.2)),
    profile=dict(
        what="black block, round hole low in it, metal pin",
        c="photo",
        src="REAR+CONN",
        tol=0.2,
        base="outside of the clear rear wall",
        solids=[
            dict(box=[8.61, 11.24, 13.0], r=0.2, at=[0, 0, -13.6]),
            dict(cyl=[6.85, 9.5], at=[0.05, 1.15, -9.9], cut=True),
            dict(cyl=[2.0, 8.5], bevel=0.4, at=[0.05, 1.15, -9.8], colour="#b9b7ae", metal=True),
        ],
    ),
    material="black plastic, metal pin",
    colour="#0e0e0f",
    finish="satin",
    refs=[
        R_("REAR", "straight from behind", 20.4, 8, r=9, r2=1, z=12),
        R_("CONN", "close-up"),
        R_("UREAR", "real unit"),
        R_("MREAR", "number 3"),
    ],
    build=["Block behind the opening, hole 6.85 with a 2.0 pin."],
    unknown=["depth of the hole"],
)


def strokes():
    out = []
    hgt = 0.92

    def seg(x0, y0, x1, y1, w=0.3):
        out.append(
            dict(
                box=[round(math.hypot(x1 - x0, y1 - y0) + w * 0.8, 3), w, 0.25],
                at=[round((x0 + x1) / 2, 3), round((y0 + y1) / 2, 3), -0.02],
                turn=round(math.degrees(math.atan2(y1 - y0, x1 - x0)), 2),
                alpha=0.7,
            )
        )

    G = {
        "1": (0.55, [(0.05, -0.6, 0.45, -0.92), (0.45, -0.92, 0.45, 0.92)]),
        "5": (
            1.0,
            [
                (0.95, -0.92, 0.12, -0.92),
                (0.12, -0.92, 0.05, -0.1),
                (0.05, -0.1, 0.6, -0.2),
                (0.6, -0.2, 0.95, 0.3),
                (0.95, 0.3, 0.6, 0.85),
                (0.6, 0.85, 0.02, 0.75),
            ],
        ),
        "V": (1.15, [(0, -0.92, 0.55, 0.92), (0.55, 0.92, 1.1, -0.92)]),
        ".": (0.3, [(0.1, 0.85, 0.16, 0.92)]),
        "2": (1.0, [(0.05, -0.6, 0.5, -0.9), (0.5, -0.9, 0.93, -0.55), (0.93, -0.55, 0.02, 0.9), (0.02, 0.9, 0.98, 0.9)]),
        "A": (1.25, [(0, 0.92, 0.6, -0.92), (0.6, -0.92, 1.2, 0.92), (0.25, 0.3, 0.95, 0.3)]),
    }

    def word(t, x0, x1):
        wide = sum(G[c][0] for c in t) + 0.28 * (len(t) - 1)
        k = (x1 - x0) / wide
        x = x0
        for c in t:
            for a, b, c2, d in G[c][1]:
                seg(x + a * k, b, x + c2 * k, d)
            x += (G[c][0] + 0.28) * k

    X = lambda x: 20.6 - x
    word("15V", X(29.08), X(25.25))
    word("1.2A", X(24.43), X(19.77))
    for xc in (18.5, 13.04):
        out.append(dict(rz=ring([0.66, 0], [0.92, 0], [0.92, 0.23], [0.66, 0.23]), at=[round(X(xc), 3), 0, 0], alpha=0.7))
        seg(X(xc) - 0.4, 0, X(xc) + 0.4, 0, 0.22)
    seg(X(13.04), -0.4, X(13.04), 0.4, 0.22)
    seg(X(17.5), 0, X(16.5), 0, 0.22)
    seg(X(15.0), 0, X(14.0), 0, 0.22)
    out.append(dict(rz=[[0, 0], [0.3, 0], [0.3, 0.23], [0, 0.23]], at=[round(X(15.77), 3), 0, 0], alpha=0.7))
    for a0 in range(-140, 141, 40):
        a, b = math.radians(a0 - 20), math.radians(a0 + 20)
        if abs(a0) < 120:
            seg(X(15.77) - 0.8 * math.cos(a), 0.8 * math.sin(a), X(15.77) - 0.8 * math.cos(b), 0.8 * math.sin(b), 0.22)
    return out


P.part(
    "relief_text",
    "Raised lettering under the power socket",
    "label",
    dict(
        w=X_(16.97, "REAR+CONN", "x 12.11 to 29.08"),
        d=X_(1.84, "REAR+CONN", "height of the letters, z 3.67 to 5.51"),
        h=est(0.25, "raised by a hair, seen as bright edges", 0.1),
    ),
    profile=dict(
        what="strokes standing on the wall",
        c="photo",
        src="REAR+CONN",
        tol=0.2,
        base="outside of the clear rear wall",
        solids=strokes(),
    ),
    material="same clear plastic as the lower case, moulded with it",
    colour=LOWC,
    finish="smooth; only its edges catch light",
    printed="15V 1.2A, then minus in a circle, C round a dot, plus in a circle (plus on the inner pin)",
    refs=[
        R_("REAR", "straight from behind", 20.6, 8, r=11, r2=1, z=5),
        R_("CONN", "close-up"),
        R_("VREAR", "real unit B: letters readable"),
        R_("THR", "3,000 px"),
    ],
    build=["Emboss the text 0.25 mm on the clear wall, stroke 0.3 mm."],
)

# ---- what shows through the clear case -----------------------------------------------------------------------------------------
BZ = 19.3
bx, by = lambda x: round(x - 64.7, 3), lambda y: round(y - 161.7, 3)
LZ = 6.5
lugs = [
    dict(
        rz=[[0, LZ - 0.8], [1.2, LZ - 0.7], [1.9, LZ - 0.3], [1.95, LZ + 0.01], [0, LZ + 0.01]],
        at=[bx(x + s * 4.94), by(y + 0.27), 0],
        colour="#c9cbcd",
        metal=True,
    )
    for x in COL[1:3]
    for y in FXY[1:]
    for s in (-1, 1)
]
lugs += [
    dict(
        rz=[[0, LZ - 0.8], [1.6, LZ - 0.7], [2.4, LZ - 0.3], [2.5, LZ + 0.01], [0, LZ + 0.01]],
        at=[bx(x + s * 5.52), by(y + 0.31), 0],
        colour="#c9cbcd",
        metal=True,
    )
    for x, y in ENC
    for s in (-1, 1)
]
lugs += [
    dict(cyl=[1.5, 0.75], bevel=0.35, at=[bx(x + dx), by(y + dy), LZ - 0.74], colour="#c9cbcd", metal=True)
    for x, y in ENC
    for dx, dy in ((-2.5, 8.0), (0, 8.0), (2.5, 8.0), (-2.5, -6.8), (2.5, -6.8))
]
chips = [
    dict(box=[10.2, 4.4, 1.6], at=[bx(66.2), by(235.9), LZ - 1.6], colour="#101012"),
    dict(box=[10.0, 8.3, 0.3], at=[bx(66.2), by(235.8), LZ - 0.3], colour="#8d9092"),
    dict(box=[3.7, 9.8, 1.4], at=[bx(71.3), by(270.4), LZ - 1.4], colour="#101012"),
    dict(box=[8.7, 9.3, 0.3], at=[bx(71.3), by(270.4), LZ - 0.3], colour="#8d9092"),
    dict(cyl=[6.5, 6.5], bevel=0.5, at=[bx(60.3), by(271.5), 0], colour="#b9bbbd", metal=True),
    dict(box=[5.9, 3.6, 1.6], at=[bx(72.1), by(89.6), LZ - 1.6], colour="#d2d2cf"),
]
flex = [
    q
    for x in (45.4, 83.55)
    for q in (
        dict(
            pts=[
                [-4.4, 0],
                [-4.2, -0.9],
                [-2.6, -1.7],
                [0, -1.8],
                [4.6, -1.3],
                [4.6, -1.15],
                [0, -1.65],
                [-2.5, -1.55],
                [-4.05, -0.8],
                [-4.2, 0],
            ],
            d=10.8,
            turn=90,
            at=[bx(x), by(177.0), LZ],
            colour="#a8703f",
        ),
        dict(box=[14.4, 3.4, 2.2], at=[bx(x), by(183.0), LZ - 2.2], colour="#cbc6b4"),
        dict(box=[13.6, 1.2, 1.6], at=[bx(x), by(185.2), LZ - 1.6], colour="#17171a"),
    )
]
heads = [
    dict(
        rz=[[0, LZ - 1.7], [1.2, LZ - 1.6], [2.1, LZ - 1.1], [2.35, LZ - 0.4], [2.35, LZ], [0, LZ]],
        at=[bx(x), by(y), 0],
        colour="#b7b9bb",
        metal=True,
    )
    for x, y in ((96.5, 297.5), (32.0, 297.3), (64.4, 262.0))
]
vias = [
    dict(
        rz=ring([0.45, LZ - 0.03], [1.15, LZ - 0.03], [1.15, LZ + 0.01], [0.45, LZ + 0.01]),
        at=[bx(x), by(y), 0],
        colour="#c9cbcd",
        metal=True,
    )
    for x, y in ((66.3, 182.0), (66.4, 178.7), (62.9, 181.1), (62.9, 177.8), (60.2, 183.1), (59.7, 180.0))
]
P.part(
    "main_board",
    "Circuit board as it shows through the floor",
    "other",
    dict(
        w=est(106.6, "its edges are never visible: it must reach the outer solder points at x 14.2 and 115.2", 3),
        d=est(300.0, "must reach from the first knob row to the last keys", 6),
        h=X_(8.1, "K78+UBOT", "board 1.6 mm (est) and the tallest part, a capacitor", 1.2),
    ),
    dims=dict(
        underside_above_desk=B_(
            25.8, "apparent 24.9 +- 0.6 through the 2.6 mm floor, plus 0.9 for the bending of light in it", 0.8
        ),
        knob_lug_offset_x=B_(4.94, "solder point left and right of each knob axis", 0.15),
        encoder_lug_offset_x=B_(5.52, None, 0.15),
        flex_w=B_(10.8, "orange flat cable of each deck screen, comes through a slot at y 172.5", 0.5),
        flex_connector_w=B_(14.4, "centres (45.4, 183) and (83.6, 183)", 0.6),
        capacitor_dia=X_(6.5, "K78+UBOT", "at (60.3, 271.5)", 0.5),
        screw_head_dia=X_(4.7, "K78+UBOT", "at (96.5, 297.5), (32.0, 297.3), (64.4, 262.0)", 0.4),
        chip_1=[X_(10.3, "K78+UBOT", "with leads, centre (66.2, 235.9)", 0.4), X_(8.3, "K78+UBOT", None, 0.4)],
        chip_2=[X_(8.7, "K78+UBOT", "with leads, centre (71.3, 270.4)", 0.4), X_(9.3, "K78+UBOT", None, 0.4)],
    ),
    profile=dict(
        what="board with the parts that catch the eye",
        c="photo",
        src="K78+UBOT",
        tol=0.5,
        base="lowest point, the capacitor",
        solids=[dict(box=[106.6, 300.0, 1.6], r=1.0, at=[0, 0, LZ], colour="#121216")] + lugs + chips + flex + heads + vias,
    ),
    material="circuit board, black solder mask, light grey print",
    colour="#121216",
    finish="glossy black",
    mount="three screws to the cover from below",
    detail=[
        "two large light grey words, 26.4 mm high letters, run along both sides, one turned by 180 degrees: brand zones, leave blank (bottom_panel.prints)",
        "about 300 tiny parts and white part names: grey dots of 1 x 0.5 mm are enough",
    ],
    refs=[
        R_("K78", "the best view of the board", 64.7, 200, r=50, r2=80, z=25),
        R_("UBOT", "lights off, board sharp inside the film"),
        R_("VBOT", "as it looks without the film"),
        R_("CDMP", "review with this photo in full size"),
    ],
    build=[
        "Black glossy sheet 25.8 mm above the desk with solder points, two orange flat cables with cream plugs, two chips, one capacitor and three screws; keep the two word zones blank."
    ],
    unknown=["outline of the board", "whether the sockets sit on a second board"],
)
P.part(
    "led_down",
    "Bottom light",
    "led",
    dict(
        w=X_(2.4, "UBOT", "white body, blurred edges taken off", 0.4),
        d=X_(2.8, "UBOT", None, 0.4),
        h=B_(1.6, "light source 2.1 mm nearer than the board, less 0.5 for blur", 0.7),
    ),
    profile=dict(
        what="small square light",
        c="photo",
        src="UBOT+K78",
        tol=0.4,
        base="underside of the board, pointing down",
        solids=[dict(box=[2.4, 2.8, 1.6], r=0.2, colour="#e9e6df", glow=2.0)],
    ),
    material="RGB light diode",
    colour="#e9e6df",
    finish="white body",
    light=dict(
        colour="#22d47e",
        where="shines down through the floor onto the desk; left and right half have their own colour, 16 to choose from (M17); green = loop on, blinking red = end of track",
    ),
    refs=[
        R_("LIGHTS", "six on the left side, seen through the wall", 20, 178, r=2, r2=95, z=20),
        R_("K78", "all twelve, green", 64.7, 180, r=50, r2=90, z=25),
        R_("UBOT", "off: small white squares"),
        R_("RED", "red, glow on the desk"),
        R_("DDU", "blue, through floor and wall"),
        R_("M8", "what they mean"),
    ],
    build=[
        "Emissive square; give each a spot light of about 100 degrees that points down.",
        "The glow on the desk is a row of soft round pools 33.75 mm apart, about 8 mm outside the case.",
    ],
)
P.part(
    "inner_block",
    "Small light block behind the rear wall",
    "other",
    dict(
        w=X_(5.13, "REAR", "x 91.78 to 96.91"),
        d=X_(4.94, "REAR", "z 8.84 to 13.78"),
        h=est(4.0, "seen from behind and, blurred, from below", 1.5),
    ),
    dims=dict(hole_dia=X_(1.72, "REAR", "at (94.41, 11.34)")),
    profile=dict(
        what="block with a small round hole",
        c="photo",
        src="REAR+VBOT",
        tol=0.3,
        base="rear side of the board parts, pointing to the rear",
        solids=[dict(box=[5.13, 4.94, 4.0], r=0.2), dict(cyl=[1.72, 2.0], at=[-0.07, -0.03, 3.0], cut=True)],
    ),
    material="pale plastic (plug of an inner cable, est)",
    colour="#8f8f8c",
    finish="dull, dim behind the smoke-grey wall",
    refs=[
        R_("REAR", "between USB B and the first USB A", 94.4, 8, r=6, r2=1, z=11),
        R_("VBOT", "from below"),
        R_("UREAR", "real unit, faint"),
    ],
    build=["Block 6 mm behind the wall; low contrast."],
    unknown=["what it is"],
)

# ---- places: case ---------------------------------------------------------------------------------------------------------
P.place("cover_walls", "case.cover_walls", W / 2, D / 2, EDGE)
P.place("top_cover", "case.top_cover", W / 2, D / 2, H - 2.0, parent="case.cover_walls")
P.place(
    "lower_case", "case.lower", X_(LX, "REAR+K111", None, 0.1), X_(LY, "LIGHTS+DRAW", None, 0.1), FOOT, parent="case.cover_walls"
)
P.place(
    "rating_label",
    "case.label",
    X_(64.2, "UBOT+VBOT", None, 0.4),
    X_(54.6, "UBOT", None, 0.5),
    X_(1.96, "LIGHTS", None, 0.1),
    parent="case.lower",
)
P.place(
    "bottom_film", "case.film", B_(64.28, None, 0.2), B_(186.9, None, 0.5), X_(1.96, "LIGHTS", None, 0.1), parent="case.lower"
)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot.{i + 1}", D_(x, "side and bottom drawing", 0.3), D_(y, None, 0.3), 0.0, parent="case.lower")
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "rim_screw",
        f"screw.{i + 1}",
        X_(x, "Z1B+UBOT", "5.1 mm inside the edge of the cover", 0.3),
        X_(y, "Z1B+UBOT+VBOT", None, 0.4),
        est(22.06, "floor of the well", 0.5),
        face="bottom",
        parent="case.lower",
        rot=(17, 40, 8, 63, 31, 12, 50, 22, 5, 45)[i],
    )
P.place("glass_fx", "glass.fx", D_(GX), D_(35.69, "y 24.65 to 46.73"), H - 1.5, parent="case.top_cover")
P.place("glass_deck", "glass.deck", D_(GX), D_(194.70, "y 166.67 to 222.72"), H - 1.5, parent="case.top_cover")
P.place(
    "main_board",
    "inside.board",
    est(64.7, "middle of the case", 2),
    est(161.7, "middle of the case", 5),
    B_(BZ, "capacitor", 1.5),
    parent="case.cover_walls",
)
for i, y in enumerate((94.1, 127.9, 161.6, 195.4, 229.1, 262.9)):
    for s, x in (("left", 33.3), ("right", 96.05)):
        P.place(
            "led_down",
            f"light.{s}.{i + 1}",
            B_(x, "two photos: 33.15 to 33.8 and 95.6 to 96.25", 0.4),
            B_(y, "midway between two cross ribs; two photos agree within 0.3", 0.3),
            B_(25.8, None, 0.8),
            face="bottom",
            parent="inside.board",
        )
P.place(
    "inner_block",
    "inside.block",
    X_(94.35, "REAR"),
    est(12.0, "a few mm behind the wall (seen from below)", 1.5),
    X_(11.31, "REAR"),
    face="rear",
    parent="inside.board",
)
P.place(
    "relief_text",
    "case.relief_text",
    X_(20.6, "REAR"),
    X_(8.4, "REAR+LIGHTS", "the wall leans: y 8.4 at this height", 0.1),
    X_(4.59, "REAR"),
    face="rear",
    parent="case.lower",
)

# ---- places: controls -----------------------------------------------------------------------------------------------------
at = lambda x, y, tol=0.05: (D_(x, "top view", tol), D_(y, "top view", tol))
ORG, BLU, GRN, VIO, SKY = "#f6c18c", "#4aadd6", "#91c28b", "#b0acc5", "#5698c3"
P.put("key_mode", "mode", at(CX, 14.62), "top row", "Mode Select", cap_icon="menu", manual_ref="effects 2", light=ORG)
for s, c0, c1, cs in (("left", 0, 1, (0, 1)), ("right", 3, 2, (2, 3))):
    n = "A" if s == "left" else "B"
    P.put("key_assign", f"{s}.assign", at(COL[c0], 14.62), "top row", f"Deck Assign, {s} side", manual_ref="effects 1", light=ORG)
    for i, y in enumerate(FXY):
        P.put(
            "key_fx_dot" if i == 2 else "key_fx",
            f"{s}.fx{i + 1}_key",
            at(COL[c0], y),
            f"effects {s}",
            f"Effect key {i + 1}, {s} side",
            manual_ref="effects 4",
            light="#4eb0d5",
        )
        P.put(
            "knob",
            f"{s}.fx{i + 1}_knob",
            at(COL[c1], y),
            f"effects {s}",
            f"Effect knob {i + 1}, {s} side",
            manual_ref="effects 5",
        )
        P.place("knob_dish", f"{s}.fx{i + 1}_dish", *at(COL[c1], y), H - 1.5, parent="case.top_cover")
    b, l = (ENC[0], ENC[2]) if s == "left" else (ENC[1], ENC[3])
    P.put(
        "encoder", f"{s}.browse", at(*b), "browse and loop", f"Browse encoder, {s} side: turn and push", manual_ref="transport 2"
    )
    P.place("encoder_collar", f"{s}.browse_collar", *at(*b), H - 1.5, parent="glass.deck")
    P.put("encoder", f"{s}.loop", at(*l), "browse and loop", f"Loop encoder, {s} side: turn and push", manual_ref="transport 4")
    P.place("encoder_collar", f"{s}.loop_collar", *at(*l), H - 1.5, parent="glass.deck")
    P.put(
        "loop_indicator",
        f"{s}.loop_lamp",
        (X_(CX - 50.1 if s == "left" else CX + 50.1, "K72+LOOP"), X_(209.95, "K72+LOOP")),
        "browse and loop",
        f"Loop lamp, {s} side",
        z_base=H - 0.4,
        manual_ref="transport 3",
    )
    xs = [COL[i] for i in cs]
    for j, x in enumerate(xs):
        P.put(
            "key_22x12",
            f"{s}.hotcue{j + 1}",
            at(x, 236.68),
            f"keys {s}",
            f"Hotcue {j + 1}, deck {n}",
            cap_text=str(j + 1),
            manual_ref="transport 6",
            light=BLU,
        )
        P.put(
            f"key_hotcue_{j + 3}",
            f"{s}.hotcue{j + 3}",
            at(x, 252.70),
            f"keys {s}",
            f"Hotcue {j + 3}, deck {n}",
            cap_text=str(j + 3),
            manual_ref="transport 6",
            light=BLU,
        )
        P.put(
            "key_22x12",
            f'{s}.nudge_{"left" if j == 0 else "right"}',
            at(x, 268.66),
            f"keys {s}",
            f'Nudge {"left" if j == 0 else "right"}, deck {n}',
            cap_icon="arrow_left" if j == 0 else "arrow_right",
            manual_ref="transport 7",
            light=BLU,
        )
    P.put(
        "key_22x12",
        f"{s}.cue",
        at(xs[0], 284.65),
        f"keys {s}",
        f"CUE, deck {n}",
        cap_text="CUE",
        manual_ref="transport 9",
        light=SKY,
    )
    P.put(
        "key_22x12",
        f"{s}.rev",
        at(xs[1], 284.65),
        f"keys {s}",
        f"REV, deck {n}",
        cap_text="REV",
        manual_ref="transport 8",
        light=SKY,
    )
    P.put(
        "key_transport",
        f"{s}.play",
        at(xs[0], 304.64),
        f"keys {s}",
        f"PLAY, deck {n}",
        cap_text="PLAY",
        manual_ref="transport 10",
        light=GRN,
    )
    P.put(
        "key_transport",
        f"{s}.sync",
        at(xs[1], 304.64),
        f"keys {s}",
        f"SYNC, deck {n}",
        cap_text="SYNC",
        manual_ref="transport 11",
        light="#539dc7",
    )
P.put("key_shift", "shift", at(CX, 209.86), "browse and loop", "SHIFT", cap_text="SHIFT", manual_ref="transport 5", light=VIO)
for id, x, y, n in (
    ("screen.fx_left", CX - 41.3, 33.97, "Effect display, left"),
    ("screen.mode", CX, 33.97, "Mode display"),
    ("screen.fx_right", CX + 41.3, 33.97, "Effect display, right"),
    ("screen.deck_left", 45.69, 187.22, "Deck display, left"),
    ("screen.deck_right", 83.69, 187.22, "Deck display, right"),
):
    P.put(
        "oled",
        id,
        (
            X_(x, "DESIGN+EYES+K72", "middle of the 128 x 64 pixels", 0.1),
            X_(y, "DESIGN+EYES+K72", "middle of the 128 x 64 pixels", 0.1),
        ),
        "displays",
        n,
        z_base=H - 1.25,
        manual_ref="effects 3" if "deck" not in id else "transport 1",
    )
rear = lambda part, id, x, z, name, ref: P.put(
    part,
    id,
    (X_(x, "REAR", "straight rear picture, 31 marks, 0.05 mm", 0.15), X_(z, "REAR", "above the desk", 0.15)),
    "rear",
    name,
    face="rear",
    face_y=RY,
    manual_ref=ref,
)
rear("usb_b", "rear.usb", 107.38, 13.11, "USB to the computer", "rear 1")
for i, x in enumerate((81.91, 60.73, 39.56)):
    rear("usb_a", f"rear.hub{i + 1}", x, 14.10, f"USB hub socket {i + 1}", "rear 2")
rear("dc_jack", "rear.dc", 20.38, 12.69, "Power supply 15 V", "rear 3")

# ---- printing -------------------------------------------------------------------------------------------------------------
LG = "TOP+K72+PC2"


def word(id, x, y, text, w, lit, off, h=2.45):
    P.print(
        "printed_text",
        [x - w / 2, y - h / 2 + 0.1, x + w / 2, y + h / 2 + 0.1],
        LG,
        text=text,
        size_mm=h,
        text_size=round(h / 0.716, 2),
        color=lit,
        color_off=off,
        on=id,
    )


def strokes_on(id, x, y, L, line, lit, off, what):
    pts = [[round(x + a, 2), round(y + b, 2), round(x + c, 2), round(y + d, 2)] for a, b, c, d in L]
    xs_ = [q for p in pts for q in (p[0], p[2])]
    ys_ = [q for p in pts for q in (p[1], p[3])]
    P.print(
        "printed_lines",
        [min(xs_) - line / 2, min(ys_) - line / 2, max(xs_) + line / 2, max(ys_) + line / 2],
        LG,
        points=pts,
        line_mm=line,
        color=lit,
        color_off=off,
        on=id,
        what=what,
    )


ARR = lambda s, x0=0, a=2.1, tail=2.0, head=0.85, up=1.25: [
    (x0 + s * tail, 0, x0 - s * a, 0),
    (x0 - s * (a - 0.05), 0, x0 - s * head, -up),
    (x0 - s * (a - 0.05), 0, x0 - s * head, up),
]  # s = 1: points left
DOT = {1: -1.43, 2: -1.33, 3: -1.35, 4: -1.25}
DIG = {1: (1.80, 1.05), 2: (1.85, 1.65), 3: (1.88, 1.65), 4: (1.93, 1.65)}
for s, cs in (("left", (0, 1)), ("right", (2, 3))):
    for k in (1, 2, 3, 4):
        x, y, id = COL[cs[(k - 1) % 2]], 236.68 if k < 3 else 252.70, f"{s}.hotcue{k}"
        P.print(
            "printed_dots",
            [x + DOT[k] - 1.3, y - 1.2, x + DOT[k] + 1.3, y + 1.4],
            LG,
            points=[[x + DOT[k], y + 0.1]],
            dot_mm=2.6,
            color="#ffffff",
            color_off="#7f8589",
            on=id,
            what="round dot before the number; white or in the colour of the cue when a cue is stored",
        )
        word(id, x + DIG[k][0], y, str(k), DIG[k][1], BLU, "#606465")
    for j, nm in enumerate(("left", "right")):
        strokes_on(
            f"{s}.nudge_{nm}",
            COL[cs[j]],
            268.66 + 0.1,
            ARR(1 if j == 0 else -1),
            0.5,
            BLU,
            "#565c5c",
            f"arrow to the {nm}, 4.7 x 3.0 mm",
        )
    word(f"{s}.cue", COL[cs[0]], 284.65, "CUE", 6.8, SKY, "#666667")
    word(f"{s}.rev", COL[cs[1]], 284.65, "REV", 6.6, SKY, "#666667")
    word(f"{s}.play", COL[cs[0]], 304.64, "PLAY", 8.15, GRN, "#6b6c71")
    word(f"{s}.sync", COL[cs[1]], 304.64, "SYNC", 9.0, "#539dc7", "#6b6c71")
    xa = COL[0 if s == "left" else 3]
    for q in (1, -1):
        strokes_on(
            f"{s}.assign",
            xa,
            14.62,
            ARR(q, -q * 6.45, 2.05, 2.4, 0.7, 1.15),
            0.7,
            ORG,
            "#4d4d4d",
            f'arrow to the {"left" if q == 1 else "right"}, 4.8 x 3.0 mm, points to the deck beside the unit',
        )
word("shift", CX, 209.86, "SHIFT", 9.7, VIO, "#6e6e71")
for k in (-1, 0, 1):
    P.print(
        "printed_fill",
        [CX - 2.3, 14.62 + k * 1.9 - 0.375, CX + 2.3, 14.62 + k * 1.9 + 0.375],
        LG,
        color=ORG,
        color_off="#545357",
        on="mode",
        corner_r=0.1,
        what="menu sign: three bars 4.6 x 0.75, pitch 1.9",
    )
P.brand(
    [62.2, 259.2, 66.65, 314.5],
    "TOP+K72+DRAW",
    "product name in white, one line, reads upward (from the front to the rear), letters 4.4 mm high",
    colour="#e4e5e0",
)
P.brand(
    [52.8, 22.5, 77.0, 35.2],
    "K111+UFRONT+DECKF",
    "model sign in white on the front wall of the cover, letters 12.7 mm high",
    face="front",
    colour="#e4e5e0",
)
P.brand(
    [53.44, 22.51, 75.27, 35.60],
    "REAR+UREAR",
    "maker sign in white on the rear wall of the cover, 21.8 x 13.1 mm",
    face="rear",
    colour="#e4e5e0",
)

# screens: what they show in the lit pictures, at the level of the pixels
PX = 0.16985


def scr(x, y, c0, r0, c1, r1):
    return [
        round(x + (c0 - 64) * PX, 2),
        round(y + (r0 - 32) * PX, 2),
        round(x + (c1 - 64) * PX, 2),
        round(y + (r1 - 32) * PX, 2),
    ]


LEV = -0.95
WHT = "#d5d8d8"


def st(x, y, t, box, inv=False):
    P.print(
        "printed_text",
        scr(x, y, *box),
        "DESIGN+SCR",
        text=t,
        size_mm=round((box[3] - box[1]) * PX, 2),
        color="#050507" if inv else WHT,
        level=LEV,
        screen=True,
    )


def sf(x, y, box, r=0.1):
    P.print("printed_fill", scr(x, y, *box), "DESIGN+SCR", color=WHT, corner_r=r, level=LEV, screen=True)


for x, title, big in ((CX - 41.3, "FX GROUP", "FLTR 36"), (CX + 41.3, "FX GROUP", "D/W 50%")):
    st(x, 33.97, title, (2, 2, 97, 12))
    st(x, 33.97, big, (2, 41, 126, 62))
st(CX, 33.97, "EFFECTS", (2, 1, 125, 22))
[sf(CX, 33.97, b) for b in ((0, 28, 36, 63), (92, 28, 128, 63))]
[st(CX, 33.97, t, b, True) for t, b in (("1", (15, 35, 21, 56)), ("2", (102, 35, 118, 56)))]
for x, title, t, loop, let in ((45.69, "THE PLAN", "-01:19", "4", "A"), (83.69, "IN TIME", "-02:44", "4", "B")):
    st(x, 187.22, title, (2, 3, 80, 13))
    st(x, 187.22, t, (2, 29, 89, 51))
    sf(x, 187.22, (96, 15, 128, 35))
    sf(x, 187.22, (96, 36, 128, 56))
    st(x, 187.22, loop, (106, 18, 117, 32), True)
    st(x, 187.22, let, (106, 39, 118, 53), True)
    sf(x, 187.22, (1, 59, 60, 64), 0)
P.extra["screens"] = dict(
    pixels=[128, 64],
    pitch_mm=PX,
    place="pixel (col, row) from the upper left lies at x = centre + (col + 0.5 - 64) x 0.16985, y = centre + (row + 0.5 - 32) x 0.16985",
    effect_display=dict(
        title="10 pixels high, strokes 2 pixels, rows 2 to 11 from column 2: name of the effect or FX GROUP",
        value="21 pixels high, strokes 3 pixels, letters 15 wide on a step of 18, rows 41 to 61: short name of the parameter from column 2, a small up/down arrow at columns 79 to 87, value at the right end",
        src="SCR+DESIGN",
    ),
    mode_display=dict(
        title="EFFECTS or MIXER in the 21 pixel letters, rows 1 to 21",
        below="white squares 36 x 35 pixels at both ends with the number of the effect unit in black; between them two dotted fields with small humps",
        src="DESIGN+EYES",
    ),
    deck_display=dict(
        title="name of the track, 10 pixels high, rows 3 to 12",
        time="22 pixels high, rows 29 to 50, for example -01:19",
        boxes="white boxes at columns 96 to 127: rows 15 to 34 loop length, rows 36 to 55 deck letter, both in thin black figures",
        bar="progress bar along rows 59 to 63 with a one pixel frame",
        src="DESIGN+K72+M16",
    ),
    off="black glass, windows a trace lighter: #0b0f18",
)
P.extra["lettering"] = dict(
    keys="sans serif, half bold, all capitals: straight leg on the R, figure 1 without a foot, closed 4; capitals 2.45 mm high, strokes 0.45 mm (TOP, K72, PC2 agree within 0.1 mm); the name of the typeface was not found",
    nearest_free="any neutral grotesque in SemiBold, for example Inter SemiBold; set to the widths of the printed rects",
    screens="pixel letters, see screens",
    case="white signs are brand marks",
)
P.extra["light_states"] = dict(
    assign="orange #e88871 to #f6c18c on the arrow of the chosen deck; else dim",
    effect_rings="blue when the effect is on; orange, turquoise #34dddc or green in mixer mode and Pattern Player",
    hotcue="dot in white or the colour of the cue, figure blue; dim blue-grey #8ba5c3 when empty",
    cue_rev="blue",
    play="green, bright while playing",
    sync="blue, red when out of phase",
    shift="pale violet",
    loop="violet sign when a loop runs",
    off="all legends grey: dots #7f8589, figures #606465, words #666667 to #6e6e71, rings #505050",
    glow="real units photographed in dim rooms show letters with a bright core (#71edfd) and a darker blue rim (#393e71)",
    bottom="default green for a running loop, blinking red near the end of a track; 16 colours or off (M17)",
)
P.extra["regular_layout"] = dict(
    columns_x=COL,
    effect_rows_y=FXY,
    key_rows_y=[236.68, 252.70, 268.66, 284.65, 304.64],
    middle_x=CX,
    note="everything mirrors about x 64.69; key tops of two real units lie on this grid with a mean error of 0.10 and 0.12 mm",
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key, flush windows in its surface; color is the lit look, color_off the look with the light off. Places +- 0.25 mm (mean of the maker picture and two real units), letter height +- 0.1 mm. Prints with "screen" are examples of what the displays show, 0.95 mm below the top face'
)
bp = lambda kind, rect, what, src="UBOT", **k: dict(kind=kind, rect=rect, what=what, src=src, **k)
P.extra["bottom_panel"] = dict(
    note="x from the player's left, y from the rear, as on the top: seen from below the words run from high x to low x, their tops toward the rear. Label places +- 0.4 mm on unit A",
    prints=[
        bp(
            "printed_text",
            [66.75, 34.0, 110.0, 43.1],
            "three lines, capitals 1.95 mm high, step 3.2 mm",
            text=[
                "Designed by NATIVE INSTRUMENTS",
                "[Schlesische Str. 29-30, 10997 Berlin]",
                "in Germany. Manufactured in China.",
            ],
            color="#f0f0f0",
            src="UBOT+VBOT+Z1B",
        ),
        bp(
            "printed_text",
            [66.65, 45.6, 110.0, 57.0],
            "six lines set to full width, capitals 1.3 mm high, step 2.0 mm",
            text=[
                "This device complies with Part 15 of the FCC rules and",
                "CAN ICES-003(B) / NMB-3(B). Operation is subject to the",
                "following two conditions: (1) This device may not cause",
                "harmful interference, and (2) this device must accept any",
                "interference received, including interference that may",
                "cause undesired operation.",
            ],
            color="#f0f0f0",
            src="UBOT+Z1B",
        ),
        bp(
            "printed_fill",
            [16.35, 31.7, 62.35, 48.5],
            'white sticker, corner radius 1: product name, "Hardware Serial" with a number and a bar code at y 42.4 to 46.2, "HW SN" turned at its end. Use plain bars, no real number',
        ),
        bp(
            "printed_fill",
            [16.05, 48.95, 62.05, 61.6],
            'white sticker "DEVICE ID" with a bar code at y 50.95 to 56.5. Use plain bars, no real number',
        ),
        bp("brand_mark", [103.65, 65.5, 110.1, 69.5], "maker sign: leave blank"),
        bp("printed_fill", [99.8, 63.65, 100.4, 71.3], "thin white upright line"),
        bp("approval_mark", [88.9, 64.95, 96.2, 70.1], "CE"),
        bp("approval_mark", [77.2, 64.95, 84.4, 70.1], "FCC"),
        bp("approval_mark", [67.2, 64.5, 72.7, 70.1], "UKCA"),
        bp("approval_mark", [57.8, 63.35, 62.5, 71.3], "crossed-out bin with a bar 4.5 x 1.3 under it"),
        bp("approval_mark", [47.2, 62.75, 53.35, 68.75], "recycling man in a circle"),
        bp("approval_mark", [18.2, 63.2, 46.6, 69.8], "French recycling box, white frame, text lines 1 mm high"),
        bp(
            "printed_text",
            [18.35, 70.4, 52.2, 71.7],
            "one line under it",
            text="Points de collecte sur www.quefairedemesdechets.fr",
            color="#f0f0f0",
            src="UBOT+Z1B",
        ),
        bp("printed_fill", [15.0, 73.6, 113.4, 78.2], "white strip along the front edge of the label", color="#f2f2f2"),
        bp(
            "printed_text",
            [51.5, 75.3, 77.2, 76.95],
            "in black, middle of the strip",
            text="DO NOT OPEN THIS DEVICE",
            color="#1a1a1a",
            src="UBOT+VBOT+Z1B",
        ),
        bp(
            "printed_text",
            [101.5, 75.4, 110.0, 76.95],
            'type number in black at the end of the strip, "NI-" and five figures, not readable on the X1 (the sister unit has NI-29149)',
        ),
        bp(
            "brand_mark",
            [17.9, 85.6, 44.3, 294.3],
            "on the board, behind the floor: large product word in light grey, reads toward the front",
            "K78+UBOT",
            z_mm=25.8,
        ),
        bp("brand_mark", [84.6, 85.9, 111.0, 294.3], "the same word turned by 180 degrees", "K78+UBOT", z_mm=25.8),
        bp("brand_mark", [62.5, 103.4, 66.8, 163.5], "on the board: small product name", "K78+UBOT", z_mm=25.8),
    ],
)

# ---- checks, cameras, texts --------------------------------------------------------------------------------------------------
P.check("width over the lower edge of the cover", W, 129, "MAKER")
P.check("depth over the lower edge of the cover", D, 323, "MAKER")
P.check("height, desk to knob pointers", 55.98, 56, "MAKER")
P.check("width against the finer figure for the sister unit with the same case", W, 129.22, "Z1PAGE")
P.check("depth, same", D, 323.22, "Z1PAGE")
P.check("height, same", 55.98, 55.96, "Z1PAGE")
CN = dict(
    DESIGN="maker close-up from the front",
    GALB="maker close-up of the knobs from the right",
    GALA="maker picture from the right",
    DJWAY="maker picture from the front right",
    IMG01="maker picture of the whole unit, front right",
    EYES="maker close-up straight from above",
    MIXER="maker close-up straight from above, mixer mode",
    NOTIF="maker picture from the front",
    REAR="maker picture straight from behind",
    LIGHTS="maker picture of the left side",
    K78="photo from below, close",
    UBOT="photo from below, whole unit",
)
for k, f in list(CAMS.items()) + [("UBOT", "ubot")]:
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json", CN[k])
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "CLIP",
        "work/flat.json",
        "Photo by CDM, taken from about 1 m, not laid flat piece by piece: knobs lean outward, so their feet are compared.",
    )
P.gaps = [
    "No inside picture was found (looked for: teardown, FCC and UKCA papers, repair pages, spare parts). What the packet has of the inside is what shows through the clear floor.",
    "Material names: no source names the plastic of cover, knobs or feet. The look is measured, the names are the usual ones.",
    "Depths that no picture shows: thickness of the top plate and of the glass panels, hollow of the encoder tops (1.2 est), dishes round the knobs (0.6 est), wells under the feet, height of the feel dots.",
    "Outline of the circuit board: hidden by the matt skin of the floor. An edge that looks like the board in the photos from below is the edge of the clear film on the bottom.",
    "Clear film or polished field on the bottom: its place is measured on two units, what it is made of is a guess. The third unit has none.",
    "Type number on the white strip of the label: not readable on both X1 photos. Serial numbers were left out on purpose.",
    "The maker outline of the underside (SETUP) shows two more screws and a wider label than the real units; the photos were followed.",
    "Name of the typeface on the keys; key travel; colours by number for the 16 light colours (the manual lists names only).",
]
P.brief = dict(
    summary="A slim black stick 129 mm wide and 323 mm long. A thin satin cover with a crisp bevel hangs over a lower case of clear smoke-grey plastic, so the unit seems to float on its own coloured light. On top: two black mirror panels with five tiny white screens, eight slim knobs with a tall white-striped pointer fin, eight round keys with thin light rings, four fat encoders with hollow tops, and a field of flush flat keys that carry only lit words, dots and arrows.",
    start_from="The sister Traktor Z1 MK2 packet when it exists: same cover, lower case, feet, screws, label and rear wall size. Older units of the maker (Traktor MX2, S2 MK3) have other knobs and keys: do not reuse them.",
    new_shapes=[
        "Knob with a fin: a tapered blade across the top that runs down the side as a rounded rib and carries a white strip.",
        "Encoder cap with a hollow finger dish and a sharp step between the ribbed and the smooth part.",
        "Round key as a flat ball cap whose rim ends flush with the cover, with a hair-thin light ring.",
        "Deck Assign bar: one key with a V groove across, looks like two.",
        "Clear tub with rim, ribs and socket openings; board, solder points and orange flat cables show through; matt skin with a clear film on the underside.",
        "Loop sign window in the glass.",
    ],
    order=[
        "lower case, label, film, feet and screws",
        "board and lights inside",
        "cover walls and top with all openings",
        "glass panels and screens",
        "keys, dishes, collars, knobs, encoders",
        "legends as light windows",
        "rear sockets",
        "bottom lights and the glow on the desk",
    ],
)
P.play = [
    "Mode Select: steps through effect units 1 and 2, 3 and 4, and mixer mode; with SHIFT to MIDI mode.",
    "Deck Assign: each half sends that side to a deck; the arrow lights orange.",
    "Effect keys 1 to 4: effect on or off, slots of the group with SHIFT; in mixer mode cue keys and filter; ring blue when on.",
    "Effect knobs 1 to 4: first one dry/wet, the others the parameters; in mixer mode high, mid, low and volume. They click in the middle.",
    "Effect and mode displays: effect name, parameter and value; while a knob turns, its value.",
    "Browse encoder (the outer, rear one): turn to go through the tracks, push to load.",
    "Loop encoder (the inner, front one): turn for the loop length, push for loop on or off.",
    "Loop lamp: lit while a loop runs.",
    "Deck displays: track name, time left, loop length, deck letter, progress bar.",
    "SHIFT: second function of the other controls.",
    "Hotcue 1 to 4: jump to or store a cue point; with SHIFT delete it.",
    "Nudge arrows: push the track a little back or forward.",
    "REV: plays backward while held.",
    "CUE: cue point. PLAY: start and stop, green. SYNC: tempo and phase lock, red when out of phase.",
    "Bottom lights: loop on (green), end of track (blinking red), or a fixed colour for each half.",
    "Rear: USB to the computer; three hub sockets that work only with the power supply; power socket.",
]
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.exit(0 if P.write(OUT) else 1)
