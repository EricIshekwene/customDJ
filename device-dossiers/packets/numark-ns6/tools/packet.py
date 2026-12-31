"""Numark NS6 packet. Run from the packet folder:
     MEASURE_KIT=/home/user/measure-kit /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/numark-ns6/ (drawings read by vec.py, pictures, solved cameras).
Places and sizes come from the maker's own to-scale vector drawings (reference manual p.7 and p.8); heights come from the front and rear
drawing laid over the top drawing; what no drawing shows was read from pictures whose camera was solved (0.08 to 0.5 mm)."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "numark-ns6"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
sin, cos, rad = math.sin, math.cos, math.radians

# ---------------------------------------------------------------------------------------------------------------------- 1. sources
_plain_source = P.source


def _source(key, file=None, **kw):
    """like P.source, but any part of the file name is enough"""
    if file and not any(r["file"].endswith(file) for r in P.saved):
        hit = [r["file"] for r in P.saved if file in r["file"]]
        if len(set(hit)) != 1:
            raise SystemExit(f"source {key}: {len(set(hit))} files are called {file}: {sorted(set(hit))[:4]}")
        file = hit[0]
    return _plain_source(key, file, **kw)


P.source = _source
REF, QS = "manual/ns6_itch_reference_manual___v1_01.0.pdf", "manual/ns6___quickstart_guide___v1_01.0.pdf"
P.source("TOP", REF, page=8, title="Reference manual p.8: top view, vector drawing to scale", tag="drw", tol=0.2)
P.source("FR", REF, page=7, title="Reference manual p.7: front view and rear view, vector drawings to scale", tag="drw", tol=0.2)
P.source("RE", REF, page=7, title="Reference manual p.7: rear view, vector drawing to scale", tag="drw", tol=0.2)
P.source("SPEC", QS, page=33, title="Quick start guide p.33: specifications (size, weight, power)")
P.source("SPEC2", REF, page=34, title="Reference manual p.34: specifications")
P.source("QS3", QS, page=3, title="Quick start guide p.3: box contents")
P.source(
    "QS4", QS, page=4, title="Quick start guide p.4: photographs of the underside, foot, cable and tie at the rear right corner"
)
P.source("QS5", QS, page=5, title="Quick start guide p.5: names of the sockets and controls of the rear and the front")
P.source("QS6", QS, page=6, title="Quick start guide p.6: numbered top view, names of the controls")
P.source("QS8", QS, page=8, title="Quick start guide p.8: strip search, pitch, browser and effect controls")
P.source(
    "ANGLE",
    "sera_numark-ns6-top-down-angle-xl.jpg",
    title="Three-quarter picture from the front right, production unit",
    tag="photo",
    tol=0.5,
)
P.source("HERO", "sera_numark-ns6-hero-shot-xl.jpg", title="Picture from high in front, production unit", tag="photo", tol=0.5)
P.source("FRONT", "sera_numark-ns6-front-xl.jpg", title="Straight front picture, production unit", tag="photo", tol=0.4)
P.source("REAR", "sera_numark-ns6-reverse-xl.jpg", title="Straight rear picture, production unit", tag="photo", tol=0.4)
P.source("FLAT", "sera_numark-ns6-top-down-xl.jpg", title="Straight-on top picture, early unit", tag="photo", tol=1.0)
P.source(
    "MEDIA",
    "numark_ns6_angle_media_emaward.jpg",
    title="Maker's picture from the front right, early unit, right cheek",
    tag="photo",
    tol=0.8,
)
P.source("ORTHO", "numark_ns6_ortho_lrg_13.jpg", title="Maker's straight-on top picture, early unit")
P.source("BACKM", "numark_ns6_back_lrg_13.jpg", title="Maker's straight rear picture")
P.source("FRONTM", "numark_ns6_front_lrg_13.jpg", title="Maker's straight front picture")
P.source(
    "JOGPIC",
    url="https://www.numark.com/images/product_overview/ns6_platter_230.jpeg",
    title="Maker's close picture: jog wheel and pitch fader",
)
P.source(
    "MIXPIC",
    url="https://www.numark.com/images/uploads/ns6_mixer_angle_300.jpg",
    title="Maker's close picture: mixer from an angle",
)
P.source(
    "STRIPPIC", url="https://www.numark.com/images/uploads/ns6_stripsearch_230.jpg", title="Maker's close picture: strip search"
)
P.source(
    "LAYERPIC",
    url="https://www.numark.com/images/uploads/ns6_layerbutton_230.jpg",
    title="Maker's close picture: LAYER key and a hex socket screw",
)
P.source(
    "SKIPPIC",
    url="https://www.numark.com/images/uploads/ns6_skip_beatgrid_230.jpg",
    title="Maker's close picture: skip and beat grid keys",
)
P.source(
    "XLRPIC", url="https://www.numark.com/images/uploads/ns6_xlr_rca_230.jpg", title="Maker's close picture: XLR and RCA sockets"
)
P.source(
    "POT_CH", "bigcommerce_VRS50304524__51819.1640877494.jpg", title="Spare part VRS50304524: slide pot of the channel faders"
)
P.source(
    "POT_PI",
    "bigcommerce_yhst-15436568105612_2268_9997721__45680.1544686183.jpg",
    title="Spare part VRS10310013: slide pot of the pitch faders",
)
P.source(
    "POT_RO",
    "bigcommerce_AL0-09-0044__71799.1678718306.png",
    title="Spare part AL0-09-0044: rotary pot with its flatted 6 mm shaft",
)
P.source(
    "TACT",
    "bigcommerce_switch-tact-numark-ns7-and-others-stem-height-5mm-2__88612.1544686153.jpg",
    title="Spare part 5000-SMTACT: tact switch under the keys",
)
P.source(
    "ZZ", url="https://www.zzounds.com/item--NUMNS6", title="Shop page with size and weight and four large pictures", kind="page"
)
P.source(
    "DJW",
    url="https://djworx.com/numark-ns6-review/",
    title="Review: six large rubber feet, brushed one-piece top, anodised base, 60 mm faders",
    kind="page",
)
P.source(
    "DDT",
    url="https://www.digitaldjtips.com/numark-ns6-review-dj-controller/",
    title="Review: rubberised hand holds in the sides, gloss front and rear strips",
    kind="page",
)
P.source(
    "SERVICE",
    url="https://www.manualslib.com/manual/1680151/Numark-Ns6.html",
    title="Service manual (47 pages): 21 screws in the bottom, parts list on p.8 to 14",
    kind="page",
)
_b = "Review photograph of a production unit, 2048 px: "
for _k, _f, _t in (
    ("B_STRIP", "bonedo_Strip_Numark", "right strip search, TAP, loop keys unlit"),
    ("B_LED", "bonedo_Search_Led", "left strip search with 14 LEDs lit, loop keys lit and unlit"),
    ("B_LOOP", "googleapis_Loopcontrol", "right strip, loop keys, SCRATCH, REVERSE, wall screw"),
    ("B_RANGE", "bonedo_Pitchrange", "RANGE lit, SCRATCH, grooves of the jog rim, right side wall"),
    ("B_PITCH", "bonedo_Pickup", "left pitch fader, 0 % window, triangles, jog ring"),
    ("B_FADER", "bonedo_Fader_Numark", "fader caps, switches, cue keys, crossfader with its metal lever"),
    ("B_EQ", "googleapis_Equalizer", "16 channel knobs, level meters, switches"),
    ("B_NAV", "googleapis_Navigation", "centre panel from the front, everything unlit"),
    ("B_PRE", "bonedo_Preview", "headphone knobs, SPLIT CUE, both headphone sockets, caps from the side"),
    ("B_CURVE", "bonedo_Fadercurve", "front left: fader start, SLOPE knob, assign switches"),
    ("B_IN", "bonedo_Inputs", "rear: RCA, slide switches, microphone sockets, ground post"),
    ("B_JOG", "googleapis_Jogwheel", "left half with the left side wall, everything unlit"),
    ("B_ALL", "googleapis_Produktfoto", "whole unit from the front right with the right side wall"),
    ("B_BACK", "bonedo_Backpanel", "whole unit from behind, power key lit"),
    ("B_SER", "bonedo_Serato", "front right corner: tray edge, flange, gloss panel, screws"),
    ("B_FXB", "bonedo_FX_B", "effect panel B"),
    ("B_FXM", "bonedo_FX_Master", "centre panel at an angle, keys and USB lamp lit"),
    ("B_ROUTE", "bonedo_FX_Routing", "send keys and gain knobs from the front left"),
    ("B_ADJ", "bonedo_Adjust", "beat grid keys, CUE and play keys"),
    ("B_TR", "bonedo_Transport", "transport and hot cue keys unlit"),
    ("B_SKIP", "bonedo_Skip", "SKIP key lit, hot cue keys, hex screw"),
    ("B_BOX", "googleapis_Lieferumfang", "contents of the box"),
):
    P.source(_k, _f, title=_b + _t, tag="photo", tol=0.25)
for _k, _f, _t in (
    ("D_FX", "digitaldjtips_numark-ns6-effects", "effect panel B in the dark, one ring lamp lit"),
    ("D_STRIP", "digitaldjtips_numark-ns6-review-strip-search", "strip search with 10 LEDs lit"),
    ("D_LIB", "digitaldjtips_numark-ns6-review-library", "browser keys lit blue-white"),
    ("D_REAR", "digitaldjtips_numark-ns6-review-rear", "rear wall from the side"),
    ("D_MIX", "digitaldjtips_numark-ns6-review-mixer", "mixer with lit meters"),
    ("D_PHONES", "digitaldjtips_numark-ns6-review-headphones", "headphone corner of the front"),
    ("D_JOGS", "digitaldjtips_numark-ns6-review-jogs", "left deck lit"),
    ("T_CAP", "pcdn_IMG_7106.jpg", "pitch fader cap from the front, close"),
    ("T_KEYS", "pcdn_IMG_7111.jpg", "left strip, loop keys and TAP, lit and unlit"),
):
    P.source(_k, _f, title="Review photograph of a production unit: " + _t, tag="photo", tol=0.5)
T, F, R = P.drawing("work/top-j.json", "TOP"), P.drawing("work/front-j.json", "FR"), P.drawing("work/rear-j.json", "RE")
WORDS = json.load(open(f"{RAW}/work/words.json"))
LEGENDS = json.load(open(f"{RAW}/work/legends.json"))
STROKES = {int(k): v for k, v in json.load(open(f"{RAW}/work/strokes.json")).items()}
CLOSE = dict(
    B_STRIP="strip",
    B_LED="led",
    B_LOOP="loop",
    B_RANGE="range",
    B_PITCH="pitch",
    B_FADER="fader",
    B_EQ="eq",
    B_NAV="nav",
    B_PRE="pre",
    B_CURVE="curve",
    B_IN="in",
    B_JOG="jogl",
    B_ALL="whole",
)
CAMFILE = {
    **dict(ANGLE="angle", HERO="hero", FRONT="front", REAR="rear", MEDIA="media"),
    **{k: "c-" + v for k, v in CLOSE.items()},
}
CAMS = {k: json.load(open(f"{RAW}/work/cam-{f}.json")) for k, f in CAMFILE.items()}


def pick(D, x, y, w, h=None, tol=1.2, dt=0.12):
    """the drawn shape of a known size nearest to a place"""
    h = w if h is None else h
    L = [
        (math.hypot(f["x"] - x, f["y"] - y), f["id"])
        for f in D.F.values()
        if abs(f["w"] - w) < dt and abs(f["h"] - h) < dt and math.hypot(f["x"] - x, f["y"] - y) < tol
    ]
    if not L:
        raise SystemExit(f"no shape {w} x {h} near {x}, {y}")
    return D[min(L)[1]]


def word(*ids):
    """the box round one or more printed words of the drawing"""
    L = [WORDS[i] for i in ids]
    a, b, c, d = min(q["x0"] for q in L), min(q["y0"] for q in L), max(q["x1"] for q in L), max(q["y1"] for q in L)
    key = {"top": "TOP", "front": "FR", "rear": "RE"}[L[0]["face"]]
    return Shape(
        dict(x0=a, y0=b, x1=c, y1=d, x=(a + c) / 2, y=(b + d) / 2, w=c - a, h=d - b),
        key,
        "drw",
        0.2,
        "word " + "+".join(map(str, ids)),
    )


def area(x0, y0, x1, y1, src="TOP", tol=0.2, tag="drw", name="box"):
    return Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, name)


def legend(x, y):
    """the box round the lettering cut out of the black field of the key at x, y"""
    q = min(LEGENDS["keys"], key=lambda q: math.hypot(q["x"] - float(x), q["y"] - float(y)))
    return area(*q["box"], name=f'lettering in {q["id"]}')


def crop(key, x, y, z, mm=16.0):
    """where a place of the unit is in a solved picture: [x0, y0, x1, y1] px, None when it is outside"""
    c = CAMS[key]
    v = [
        float(x) - 301.5 - c["camera_position_mm"][0],
        157.285 - float(y) - c["camera_position_mm"][1],
        float(z) - c["camera_position_mm"][2],
    ]
    q = [sum(r[i] * v[i] for i in range(3)) for r in c["rotation"]]
    u, w, r = (
        c["focal_px"] * q[0] / q[2] + c["centre_px"][0],
        c["focal_px"] * q[1] / q[2] + c["centre_px"][1],
        mm * c["focal_px"] / q[2],
    )
    W_, H_ = c["frame"]
    b = [max(0, u - r), max(0, w - r), min(W_, u + r), min(H_, w + r)]
    return [round(v) for v in b] if b[2] - b[0] > r and b[3] - b[1] > r else None


def see(shows, x, y, z=50.0, mm=16.0, keys=("ANGLE", "HERO")):
    """references into the solved pictures, each with the place cut out"""
    return [(k, shows, crop(k, x, y, z, mm)) for k in keys if crop(k, x, y, z, mm)]


def drawn(key, shows):
    return (key, shows)


# ---- outlines -------------------------------------------------------------------------------------------------------------------
def circ(x, y, d, n=48):
    return [[round(x + d / 2 * cos(2 * math.pi * i / n), 3), round(y + d / 2 * sin(2 * math.pi * i / n), 3)] for i in range(n)]


def rr(x, y, w, d, r, n=6):
    """rounded rectangle"""
    L = []
    for cx, cy, a in (
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
        (w / 2 - r, -d / 2 + r, 270),
    ):
        L += [
            [round(x + cx + r * cos(rad(a + 90 * i / n)), 3), round(y + cy + r * sin(rad(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return L


def arc(cx, cy, r, a0, a1, n=8):
    """points on a circle; degrees counted from +x toward +y"""
    return [
        [round(cx + r * cos(rad(a0 + (a1 - a0) * i / n)), 3), round(cy + r * sin(rad(a0 + (a1 - a0) * i / n)), 3)]
        for i in range(n + 1)
    ]


def hexa(d_flat, turn=0.0):
    r = d_flat / 2 / cos(rad(30))
    return [[round(r * cos(rad(60 * i + turn)), 3), round(r * sin(rad(60 * i + turn)), 3)] for i in range(6)]


f_ = float
# ---------------------------------------------------------------------------------------------------------------------- 2. body
W, D = pub(603, "SPEC"), drw(314.57, "TOP", "rear edge to front edge of the tray", 0.3)
H, FOOT = drw(49.75, "FR", "desk to the top face", 0.2), drw(4.02, "FR", "desk to the underside of the tray", 0.1)
CX, CY = 301.5, 157.285
PF, PR = 313.06, 1.51  # planes of the front and the rear panel
STEEL, COVER, GLOSS, FXG, SILV = "#d0ccca", "#282725", "#171b1e", "#5f6065", "#d0d1d5"
WHITE, RED, GREY = "#e9eaec", "#d8474c", "#555457"
FROST, FIELD, LRED, LWHITE = "#6d6f72", "#141415", "#ff3b47", "#dfe9ff"
P.identity = dict(
    brand="Numark",
    model="NS6",
    maker="Numark (inMusic)",
    category="controller",
    decks=2,
    layers=4,
    mixer_channels=4,
    year_released=tp(2011, "DDT", "review of July 2011"),
    status="discontinued",
    colours=["black top, silver tray"],
    sisters="Successor NS6II and the related Numark 4TRAK: nothing of them was used here.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(0.3, "TOP", "square sheet corners, edges broken", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=pub(340, "SPEC", "with the knobs of the front and the sockets of the rear"),
        height_mm=pub(64, "SPEC", "without the feet"),
        weight_kg=pub(6.33, "SPEC"),
        shop_width_mm=tp(600.1, "ZZ", "23.625 in"),
        shop_depth_mm=tp(330.2, "ZZ", "13 in"),
        shop_height_mm=tp(66.7, "ZZ", "2.625 in"),
        shop_weight_kg=tp(6.40, "ZZ", "14.10 lbs"),
    ),
    measured=dict(
        depth_over_all_mm=drw(338.9, "TOP", "ground post to front knob pointer", 0.3),
        height_over_all_mm=drw(68.35, "FR", "desk to the pointers of the knobs", 0.2),
        cheek_top_mm=drw(51.26, "FR", "side walls of the tray stand 1.5 above the top face", 0.2),
    ),
    feet=dict(
        count=6,
        dia_mm=25.12,
        centres_mm=[[54.35, 27.8], [301.58, 27.8], [548.81, 27.8], [54.35, 286.8], [301.58, 286.8], [548.81, 286.8]],
        note="x from the front drawing; rear row from the photograph of the underside, front row its mirror image (est)",
    ),
    engine=dict(
        body_color=STEEL,
        face_color=GLOSS,
        top_color=COVER,
        legend_color=WHITE,
        legend_dim_color="#8d9092",
        top_roughness=0.38,
        top_metalness=0.55,
        body_metalness=0.8,
        body_roughness=0.35,
        cheeks=dict(thickness_mm=2.01, color=STEEL),
        edge_round_mm=3.5,
    ),
)
P.materials = [
    dict(
        part="tray",
        material="aluminium or steel sheet 2 mm, bent to a U, silver anodised look",
        finish="satin, fine bead-blasted",
        color=STEEL,
        src="ANGLE",
    ),
    dict(
        part="top cover",
        material="metal sheet, one piece, bent down at the front and the rear",
        finish="brushed from left to right, black",
        color=COVER,
        src="ANGLE",
    ),
    dict(
        part="front and rear panel, effect panel, layer plates",
        material="plastic, gloss",
        finish="mirror gloss",
        color=GLOSS,
        src="FRONT",
    ),
    dict(part="keys", material="clear frosted plastic with a black printed top", finish="satin", color=FROST, src="ANGLE"),
    dict(
        part="jog wheel",
        material="metal-look rim and spun metal plate",
        finish="satin rim, plate turned in fine circles",
        color="#e1e0de",
        src="ANGLE",
    ),
]
P.specs = dict(
    audio="44.1 kHz, 24 bit (manual p.33)",
    signal_to_noise_db=pub(99, "SPEC", "XLR, better than"),
    jog_ticks=pub(3600, "SPEC"),
    power="12 V DC, 2 A, centre plus (printed on the rear panel)",
    weight_kg=pub(6.33, "SPEC"),
    software="Serato ITCH, later Serato DJ; VirtualDJ",
    fader_travel_mm=dict(channel=tp(45, "DJW", "60 mm fader, 45 mm of travel"), pitch=tp(100, "DJW", "100 mm pitch fader")),
)
P.io = [
    dict(panel="rear", what="power key, 12 V DC socket, USB type B"),
    dict(panel="rear", what="2 XLR male, balanced master output R and L"),
    dict(panel="rear", what="12 RCA sockets: MASTER, BOOTH/ZONE, CHANNEL 4, 2, 1, 3, each R and L"),
    dict(panel="rear", what="2 microphone jacks 6.35 mm (channel 4 and 3)"),
    dict(panel="rear", what="4 slide switches: LINE/MIC for channels 4 and 3, LINE/PHONO for 2 and 1"),
    dict(panel="rear", what="ground post"),
    dict(panel="front", what="headphone sockets 6.35 mm and 3.5 mm"),
]

# ------------------------------------------------------------------------------------------------------------------- 3a. the case
SHEET, RO, RI, HT = 2.01, 12.06, 10.05, 47.24  # tray sheet, bend radii, wall height above the underside
_u = (
    [[-CX, HT], [-CX, RO]]
    + arc(-CX + RO, RO, RO, 180, 270)[1:]
    + arc(CX - RO, RO, RO, 270, 360)
    + [[CX, HT], [CX - SHEET, HT], [CX - SHEET, RO]]
)
_u += arc(CX - RO, RO, RI, 360, 270)[1:] + arc(-CX + RO, RO, RI, 270, 180) + [[-CX + SHEET, HT]]
_hd, _rc = 314.57 / 2, 5.2
_corner = (
    lambda s: [[s * (_hd + 1), HT + 1], [s * (_hd - _rc), HT + 1]]
    + [[s * a, b] for a, b in arc(_hd - _rc, HT - _rc, _rc, 90, 0)]
    + [[s * (_hd + 1), HT - _rc]]
)
# hand hold in the lower edge of both side walls: edge between silver and black found every 2 to 10 mm along the wall on three solved pictures
# (left wall B_JOG, right wall ANGLE and B_ALL; the three agree within 0.7 mm). y, z above the desk
NOTCH = [
    [85.4, 14.0],
    [86.4, 16.5],
    [88.0, 20.2],
    [90.0, 22.5],
    [92.0, 24.1],
    [94.5, 25.0],
    [98.0, 25.2],
    [222.0, 25.2],
    [224.5, 24.4],
    [226.5, 23.0],
    [228.5, 20.6],
    [230.3, 17.2],
    [232.3, 14.2],
    [233.6, 13.2],
]
_n = [[round(y - CY, 2), round(z - 4.02, 2)] for y, z in NOTCH]
_cut = [[_n[0][0], -3.0]] + _n + [[_n[-1][0], -3.0]]
P.part(
    "tray",
    "Silver tray: bottom and side walls in one bent sheet",
    "chassis",
    dict(w=W, d=D, h=drw(47.24, "FR", "underside to the top of the side walls", 0.2)),
    look=dict(type="chassis"),
    dims=dict(
        sheet=drw(SHEET, "FR", "two lines of the side wall", 0.1),
        bend_r_outside=drw(RO, "FR", "lower corner", 0.2),
        bend_r_inside=drw(RI, "FR", "lower corner", 0.2),
        wall_corner_r=photo(_rc, "ANGLE", "upper corner of the right side wall", 0.6),
        edge_break=drw(0.3, "TOP", "second line at the edges", 0.1),
        hand_hold_y0=photo(85.4, "B_JOG", "rear end at the lower edge", 0.8),
        hand_hold_y1=photo(233.6, "B_JOG", "front end at the lower edge", 1.0),
        hand_hold_top_z=photo(25.2, "B_JOG", "straight top edge above the desk; ANGLE and B_ALL give 25.0 to 26.0", 0.6),
        hand_hold_depth_in_x=est(14, "the cut goes round the bend into the bottom; how far is not visible", 6),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+ANGLE",
        tol=0.3,
        base="underside of the sheet, 4.02 mm above the desk",
        solids=[dict(pts=[[round(a, 3), round(b, 3)] for a, b in _u], d=314.57)]
        + [dict(pts=_corner(s), d=610, turn=90, cut=True) for s in (-1, 1)]
        + [dict(pts=_cut, d=18, turn=90, at=[s * (CX - 5), 0, 0], cut=True) for s in (-1, 1)],
    ),
    material="metal sheet 2 mm (aluminium, est)",
    colour=STEEL,
    finish="satin silver, fine bead-blasted metal",
    light=None,
    detail=[
        "The bottom, both side walls and the two rounded lower corners are one sheet. The front and rear edge of the sheet are visible as a silver frame round the black panels.",
        "The side walls stand 1.5 mm above the black top.",
        "A hand hold is cut into the lower edge of each side wall and lined with black rubber.",
        "Five silver screws in each side wall, 21 screws in the bottom (service manual).",
    ],
    refs=[
        drawn("FR", "outline from the front: sheet, bends, height of the walls"),
        drawn("TOP", "width and depth"),
        ("B_JOG", "whole left side wall: hand hold, five screws, rounded upper corners", [80, 270, 940, 1362]),
        ("B_ALL", "whole right side wall", [1540, 600, 1960, 1260]),
        ("ANGLE", "right side wall, lit from the side", [1450, 480, 1720, 1060]),
        ("B_SER", "front right corner: thickness of the sheet and its broken edge"),
        ("MEDIA", "right side wall of an early unit"),
        ("QS4", "underside at the rear right corner"),
    ],
    build=[
        "Pull the U outline 314.57 mm along the depth.",
        "Round the upper corners of the side walls (r 5.2).",
        "Cut the hand hold into both lower edges.",
        "Break all sheet edges by 0.3 mm.",
        "Drill 5 holes in each side wall and the 21 holes of the bottom (only one place is known).",
    ],
    unknown=[
        "how far the hand holds reach into the bottom",
        "places of 20 of the 21 bottom screws",
        "labels and vents of the bottom",
    ],
)
P.place("tray", "body", CX, CY, FOOT)

_out = [q for q in _n[1:-1]]


def _inner(L, t):
    """the outline moved inward (down and to the middle) by t"""
    o = []
    for i, (a, b) in enumerate(L):
        p, q = L[max(0, i - 1)], L[min(len(L) - 1, i + 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        n = math.hypot(dx, dy)
        o.append([round(a + dy / n * t, 2), round(b - dx / n * t, 2)])
    return o


_lip = _out + _inner(_out, 2.0)[::-1]
_plug = [[_out[0][0], 1.2]] + _out + [[_out[-1][0], 1.2]]
P.part(
    "hand_hold",
    "Rubber lining of a hand hold",
    "other",
    dict(
        w=est(14.4, "from 0.4 mm outside the wall to the end of the cut", 6),
        d=photo(147.6, "B_JOG", "length of the opening", 1.0),
        h=photo(21.2, "B_JOG", "underside of the tray to the top edge of the opening", 0.8),
    ),
    dims=dict(
        stands_out=photo(0.4, "B_ALL", "lower edge of the lip seen at two slopes (B_ALL and ANGLE)", 0.5),
        lip=photo(2.0, "B_ALL", "black band under the silver edge", 1.0),
        recess=est(8, "the moulding is hollow for the fingers", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="B_JOG",
        tol=1.0,
        base="underside of the tray; own x = 0 is the outer face of the side wall, x to the outside",
        solids=[dict(pts=_lip, d=9.4, turn=90, at=[-4.3, 0, 0]), dict(pts=_plug, d=5.0, turn=90, at=[-11.5, 0, 0])],
    ),
    material="rubber",
    colour="#19191a",
    finish="matt",
    look=dict(type="grip"),
    detail=[
        "Black lip under the whole edge of the opening, hollow behind it. At the rear end the moulding is visible as a rounded dark grey bulge."
    ],
    refs=[
        ("B_JOG", "black lip along the opening in the left side wall", [270, 600, 700, 1130]),
        ("B_ALL", "right hand hold", [1640, 790, 1840, 1080]),
        ("ANGLE", "black lip in the right side wall", [1520, 640, 1650, 890]),
        ("DDT", "text: rubberised hand holds"),
    ],
    build=[
        "Follow the opening in the side wall with a 2 mm lip that stands about 0.4 mm out of the wall.",
        "Close it with a back wall about 8 mm deeper.",
    ],
    unknown=["shape inside the hold and at the bottom"],
)
P.place("hand_hold", "hand_hold_right", CX * 2, CY, FOOT, note="B_ALL, ANGLE")
P.place("hand_hold", "hand_hold_left", 0, CY, FOOT, mirror=True, note="B_JOG: same outline within 0.7 mm")

Y0F, Y1F = 5.03, 309.54  # the flat part of the cover between its two bends
P.part(
    "top_cover",
    "Top cover, flat part",
    "plate",
    dict(
        w=drw(597.98, "TOP", "between the two side walls", 0.2),
        d=drw(304.51, "TOP", "between the two bend lines", 0.2),
        h=est(1.5, "usual sheet of a metal top; the edge is not visible", 0.5),
    ),
    look=dict(type="plate"),
    dims=dict(
        gap_to_side_wall=drw(0.5, "TOP", "between cover and side wall", 0.1),
        brush_line_mm=photo(0.15, "B_STRIP", "spacing of the brushed lines", 0.1),
    ),
    material="metal sheet",
    colour=COVER,
    finish="brushed from left to right, black",
    detail=[
        "One sheet with the front and the rear flange. The brushing runs from left to right and is clearly visible.",
        "22 black hex socket screws, each in a small dished hole.",
        "Pockets 0.5 mm deep (est) for the effect panel, the two LAYER plates and the crossfader plate: the thin black line round each of them is the gap.",
    ],
    refs=[
        drawn("TOP", "outline and every opening"),
        ("B_STRIP", "brushed metal close: thin lines from left to right"),
        ("B_JOG", "left half in neutral light"),
        ("B_ALL", "whole top"),
        ("ANGLE", "brushed finish, screws"),
        ("ORTHO", "whole top, early unit"),
    ],
    build=[
        "Plate 1.5 mm; its left and right edge stand 0.5 mm off the side walls.",
        "Cut one opening for every key, knob, slot, meter, strip and jog wheel.",
        "Add the brushed texture along x.",
        "Join it to the two flanges with a bend of 3.5 mm outside radius.",
    ],
)
P.place("top_cover", "cover", CX, drw(157.285, "TOP", "middle of the flat part", 0.1), H - 1.5)
_z0, _t, _rb = 35.38, 1.5, 3.52


def flange():
    """seen from the end: y toward the outside of the unit, height above the lower edge; the bend starts at the flat part of the cover"""
    top = 49.75 - _z0
    outer = [[1.76, 0], [1.76, top - _rb]] + arc(1.76 - _rb, top - _rb, _rb, 0, 90)[1:]
    inner = [[1.76 - _rb, top - _t]] + arc(1.76 - _rb, top - _rb, _rb - _t, 90, 0)[1:] + [[1.76 - _t, 0]]
    return [[round(a, 3), round(b, 3)] for a, b in outer + inner]


P.part(
    "cover_flange",
    "Top cover, flange bent down at the front and the rear",
    "panel",
    dict(
        w=drw(597.98, "FR", "between the side walls", 0.2),
        d=drw(3.52, "TOP", "bend line to the front face", 0.1),
        h=drw(14.37, "FR", "lower edge of the flange to the top face", 0.2),
    ),
    look=dict(type="panel"),
    dims=dict(
        bend_r=drw(3.52, "TOP", "bend line to the front face: outside radius", 0.3),
        sheet=est(1.5, "same sheet as the flat part", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.3,
        base="lower edge of the flange, 35.38 mm above the desk; own y points to the outside",
        solids=[dict(pts=flange(), d=597.98, turn=90)],
    ),
    material="metal sheet",
    colour=COVER,
    finish="brushed from left to right, black",
    detail=["Same sheet as the top cover. Four black hex socket screws in each flange, 39.8 mm above the desk."],
    refs=[
        drawn("FR", "lower edge and width"),
        ("B_SER", "right end of the front flange, bend and lower edge close"),
        ("FRONT", "front flange with its four screws", [90, 480, 1710, 560]),
        ("REAR", "rear flange with its four screws"),
        ("ANGLE", "bend at the front edge"),
    ],
    build=[
        "Bend the cover sheet down with 3.5 mm outside radius.",
        "End it 35.4 mm above the desk; the gloss panel starts 1.7 mm below.",
    ],
)
P.place("cover_flange", "flange_front", CX, drw(311.30, "TOP", "middle of the bend", 0.2), drw(35.38, "FR", "lower edge", 0.2))
P.place(
    "cover_flange", "flange_rear", CX, drw(3.27, "TOP", "middle of the bend", 0.2), drw(35.38, "RE", "lower edge", 0.2), rot=180
)

# the two gloss panels: own x to the right and own y down as you look at the wall, height = out of the wall
PZ0, PZ1, PX0, PX1, PT_ = 6.23, 33.65, 2.41, 600.59, 1.5
ZC = (PZ0 + PZ1) / 2


def wall_panel(sign):
    """outline with its two round lower corners"""
    w, hh, r = (PX1 - PX0) / 2, (PZ1 - PZ0) / 2, 9.65
    return [[-w, -hh], [w, -hh], [w, hh - r]] + arc(w - r, hh - r, r, 0, 90)[1:] + arc(-w + r, hh - r, r, 90, 180) + []


def slot2(x, y, w, h):
    return rr(x, y, w, h, min(w, h) / 2 - 0.01, 8)


FSW = [("left", 115.58), ("right", 156.78)]  # fader start switches
ASG = [(3, 180.90), (1, 198.99), (2, 220.60), (4, 238.69)]  # crossfader assign
FKN = [
    ("slope", 136.18, "Crossfader slope"),
    ("blend", 357.78, "Headphone blend CUE / PGM"),
    ("volume", 395.97, "Headphone volume"),
]
fx = lambda x, z: (x - CX, ZC - z)  # front wall
rx = lambda x, z: (CX - x, ZC - z)  # rear wall, seen from behind
_fh = (
    [slot2(*fx(x, 21.81), 7.54, 10.05) for _, x in FSW]
    + [slot2(*fx(x, 20.35), 11.56, 7.54) for _, x in ASG]
    + [slot2(*fx(376.88, 20.35), 11.56, 7.54)]
)
_fh += [circ(*fx(x, 21.82), 14.07) for _, x, _n2 in FKN] + [circ(*fx(429.64, 21.86), 11.6), circ(*fx(452.75, 21.86), 6.6)]
# the groove between the flange and the panel, 1.73 mm high, is black and closed: an upper lip of the panel behind it (depth est)
GROOVE = dict(box=[PX1 - PX0, 4.6, 1.2], at=[0, round(-(PZ1 - PZ0) / 2 - 2.2, 3), -1.3], colour="#070708")
P.part(
    "front_panel",
    "Front panel",
    "panel",
    dict(
        w=drw(598.18, "FR", "panel between the side walls", 0.2),
        d=drw(27.42, "FR", "height of the panel", 0.2),
        h=est(1.5, "moulded or glued panel; its edge is not visible", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=drw(9.65, "FR", "lower corners", 0.3),
        behind_front_edge=drw(1.51, "TOP", "front edge of the tray to the panel", 0.1),
        groove_h=drw(1.73, "FR", "black groove between the flange and the panel", 0.1),
        groove_depth=est(1.6, "it is black and closed (B_SER); the depth is not visible", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR",
        tol=0.2,
        base="back of the panel; x to the right, y down, as you look at the front",
        solids=[dict(xy=wall_panel(1), holes=_fh, h=PT_), GROOVE],
    ),
    material="gloss plastic",
    colour=GLOSS,
    finish="mirror gloss, black, white and red printing",
    detail=[
        "Stands 1.5 mm behind the front edge of the silver tray.",
        "Openings: 7 slots, 3 knobs with a wide ring, 2 sockets.",
        "Seven small cross-recess screws and two hex socket screws go through it.",
    ],
    refs=[
        drawn("FR", "outline, openings and printing"),
        ("B_CURVE", "left part close: gloss, slots, screws"),
        ("B_PRE", "right part close"),
        ("B_SER", "right end close"),
        ("FRONT", "gloss panel with everything on it", [100, 540, 1700, 690]),
        ("FRONTM", "maker's picture"),
        ("QS5", "names of the controls"),
    ],
    build=[
        "Outline with round lower corners, 1.5 mm thick.",
        "Cut the openings.",
        "Print the words and lines, leave the two logo zones blank.",
    ],
)
P.place(
    "front_panel",
    "front_panel",
    CX,
    drw(PF - PT_, "TOP", "front face 1.51 behind the edge of the tray", 0.2),
    drw(ZC, "FR", "middle of the panel", 0.1),
    face="front",
)
RCA = [
    (456.27, "R", "MASTER"),
    (441.20, "L", "MASTER"),
    (425.62, "R", "BOOTH/ZONE"),
    (410.54, "L", "BOOTH/ZONE"),
    (394.97, "R", "CHANNEL 4"),
    (379.89, "L", "CHANNEL 4"),
    (329.64, "R", "CHANNEL 2"),
    (314.57, "L", "CHANNEL 2"),
    (284.92, "R", "CHANNEL 1"),
    (269.84, "L", "CHANNEL 1"),
    (240.20, "R", "CHANNEL 3"),
    (225.12, "L", "CHANNEL 3"),
]
RSW = [(362.81, 4, "MIC"), (298.99, 2, "PHONO"), (254.27, 1, "PHONO"), (209.54, 3, "MIC")]
_rh = [circ(*rx(578.88, 19.85), 18.09), rr(*rx(562.80, 18.85), 9.65, 11.66, 0.4), rr(*rx(546.72, 18.75), 12.71, 11.46, 0.4)]
_rh += (
    [circ(*rx(x, 18.84), 17.09) for x in (519.08, 480.89)]
    + [circ(*rx(x, 21.36), 8.8) for x, *_ in RCA]
    + [slot2(*rx(x, 18.34), 11.56, 7.54) for x, *_ in RSW]
    + [circ(*rx(x, 19.85), 11.6) for x in (344.71, 191.96)]
    + [circ(*rx(171.60, 19.85), 3.6)]
)
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=drw(598.18, "RE", "panel between the side walls", 0.2),
        d=drw(27.42, "RE", "height of the panel", 0.2),
        h=est(1.5, "same kind of panel as the front", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=drw(9.65, "RE", "lower corners", 0.3),
        behind_rear_edge=drw(1.51, "TOP", "rear edge of the tray to the panel", 0.1),
        groove_h=drw(1.73, "RE", "black groove between the flange and the panel", 0.1),
        groove_depth=est(1.6, "it is black and closed (B_IN); the depth is not visible", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="RE",
        tol=0.2,
        base="back of the panel; x to the right, y down, as you look at the rear",
        solids=[dict(xy=wall_panel(-1), holes=_rh, h=PT_), GROOVE],
    ),
    material="gloss plastic",
    colour=GLOSS,
    finish="mirror gloss, black, white printing",
    detail=[
        "Openings for the power key, DC, USB, 2 XLR, 12 RCA, 4 slots, 2 microphone jacks and the ground post.",
        "Four cross-recess screws hold the XLR sockets, two hex socket screws hold the ends.",
    ],
    refs=[
        drawn("RE", "outline, openings and printing"),
        ("B_IN", "half of it close: gloss, slots, printing"),
        ("B_BACK", "whole rear"),
        ("REAR", "gloss panel with every socket", [90, 520, 1710, 700]),
        ("BACKM", "maker's picture"),
        ("QS5", "names of the sockets"),
    ],
    build=["Same outline as the front panel.", "Cut the openings.", "Print the words and lines, leave the logo zone blank."],
)
P.place(
    "rear_panel",
    "rear_panel",
    CX,
    drw(PR + PT_, "TOP", "rear face 1.51 behind the edge of the tray", 0.2),
    drw(ZC, "RE", "middle of the panel", 0.1),
    face="rear",
)

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(25.12, "FR", "foot outline", 0.1), h=FOOT),
    look=dict(type="foot"),
    dims=dict(sole=drw(1.0, "FR", "line 1.0 above the desk", 0.1)),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+QS4",
        tol=0.2,
        base="desk",
        solids=[dict(rz=[[12.1, 0], [12.56, 0.35], [12.56, 1.0]], colour="#2b2b2c"), dict(rz=[[12.56, 1.0], [12.56, 4.02]])],
    ),
    material="rubber",
    colour="#161617",
    finish="matt",
    detail=["Plain round disc, glued on; a line 1 mm above the desk shows a separate sole or a bevel."],
    refs=[
        drawn("FR", "three feet from the front: width, height and place"),
        ("QS4", "photograph of the rear right foot from below"),
        ("DJW", "text: six large rubber feet"),
    ],
    build=["Cylinder with a slightly rounded lower edge."],
    unknown=["depth of the front row"],
)
for i, x in enumerate((54.35, 301.58, 548.81)):
    P.place(
        "foot",
        f"foot_rear_{i + 1}",
        drw(x, "FR", "foot outline", 0.2),
        photo(27.8, "QS4", "photograph of the underside, camera solved on 19 marks of the rear panel", 1.5),
        0,
        parent="body",
    )
    P.place(
        "foot",
        f"foot_front_{i + 1}",
        drw(x, "FR", "foot outline", 0.2),
        est(286.8, "mirror image of the rear row", 5),
        0,
        parent="body",
    )

# ---- screws -----------------------------------------------------------------------------------------------------------------------
P.part(
    "screw_hex",
    "Black hex socket screw in a dished hole",
    "screw",
    dict(dia=photo(4.6, "ANGLE", "bright ring of the head", 0.5), h=est(0.3, "sunk in, nearly flush", 0.3)),
    dims=dict(
        opening_dia=photo(5.9, "ANGLE", "outer edge of the dark dish", 0.5),
        socket_af=photo(2.0, "ANGLE", "dark hole in the middle", 0.4),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE",
        tol=0.4,
        base="surface the screw sits in",
        solids=[
            dict(rz=[[2.95, -1.3], [2.95, 0.0], [2.45, -0.55], [2.45, -1.3], [2.95, -1.3]], colour="#0b0b0c"),
            dict(rz=[[2.4, -1.3], [2.4, -0.25], [2.2, 0.0], [1.5, 0.05]]),
            dict(xy=hexa(2.0), h=1.2, at=[0, 0, -0.9], cut=True),
            dict(cyl=[2.6, 0.1], at=[0, 0, -1.0], colour="#050505"),
        ],
    ),
    material="steel, black",
    colour="#4a4a4b",
    finish="satin black metal, lighter ring where the light catches the cone",
    detail=[
        "Looks like a dark dish with a lighter ring and a black hexagon in the middle.",
        "Same screw in the top cover, the flanges, the crossfader plate and the ends of both panels (est).",
    ],
    refs=see("screw of the top cover", 34.3, 176.5, 49.75, 7, ("B_PITCH", "B_JOG"))
    + [("B_SKIP", "screw beside the SKIP key, close"), ("LAYERPIC", "screw beside the LAYER key, close")],
    build=["Dish 5.9 mm, cone head 4.6 mm, hexagon 2 mm."],
    unknown=["thread and length"],
)
TOPSCREWS = [
    (7.2, 595.8, 67.3),
    (139.0, 464.0, 67.7),
    (71.8, 531.2, 104.9),
    (172.4, 430.6, 104.9),
    (209.6, 393.4, 176.2),
    (34.3, 568.7, 176.5),
    (7.4, 595.6, 216.7),
    (261.2, 341.8, 131.6),
    (261.2, 341.8, 244.4),
    (172.6, 430.4, 247.8),
    (71.9, 531.1, 247.7),
]
for i, (a, b, y) in enumerate(TOPSCREWS):
    for s, x in (("l", a), ("r", b)):
        P.place(
            "screw_hex",
            f"top_screw_{i + 1}{s}",
            photo(x, "ANGLE", "read on two solved pictures", 0.5),
            photo(y, "ANGLE", "read on two solved pictures", 0.5),
            H,
            face="top",
            parent="cover",
        )
for i, x in enumerate((254.8, 268.7, 334.3, 348.2)):
    P.place(
        "screw_hex",
        f"xf_screw_{i + 1}",
        photo(x, "HERO", "read on the solved picture", 0.4),
        photo(294.0, "HERO", "read on the solved picture", 0.4),
        H + 0.06,
        face="top",
        parent="crossfader_plate",
    )
for i, x in enumerate((9.2, 204.3, 398.9, 594.3)):
    P.place(
        "screw_hex",
        f"flange_front_screw_{i + 1}",
        photo(x, "FRONT", "read on the solved picture", 0.3),
        PF,
        photo(39.8, "FRONT", "read on the solved picture", 0.3),
        face="front",
        parent="flange_front",
    )
for i, x in enumerate((8.5, 202.9, 398.6, 593.9)):
    P.place(
        "screw_hex",
        f"flange_rear_screw_{i + 1}",
        photo(x, "REAR", "read on the solved picture", 0.3),
        PR,
        photo(39.8, "REAR", "read on the solved picture", 0.3),
        face="rear",
        parent="flange_rear",
    )
for i, x in enumerate((9.3, 594.0)):
    P.place(
        "screw_hex",
        f"front_end_screw_{i + 1}",
        photo(x, "FRONT", "read on the solved picture", 0.3),
        PF,
        photo(20.4, "FRONT", "read on the solved picture", 0.3),
        face="front",
        parent="front_panel",
    )
for i, x in enumerate((8.4, 593.9)):
    P.place(
        "screw_hex",
        f"rear_end_screw_{i + 1}",
        photo(x, "REAR", "read on the solved picture", 0.3),
        PR,
        photo(20.8, "REAR", "read on the solved picture", 0.3),
        face="rear",
        parent="rear_panel",
    )


def cross(dia, h, r_edge):
    """pan head with a cross recess"""
    c = [[dia / 2, 0], [dia / 2, h - r_edge]] + arc(dia / 2 - r_edge, h - r_edge, r_edge, 0, 90, 5)[1:]
    return [
        dict(rz=[[round(a, 2), round(b, 2)] for a, b in c]),
        dict(box=[2.9, 0.75, 1.2], at=[0, 0, h - 0.9], cut=True),
        dict(box=[0.75, 2.9, 1.2], at=[0, 0, h - 0.9], cut=True),
    ]


P.part(
    "screw_pan",
    "Small cross-recess screw of the front panel",
    "screw",
    dict(
        dia=drw(5.53, "TOP", "screw heads in front of the panel", 0.1),
        h=drw(1.96, "TOP", "screw heads in front of the panel", 0.1),
    ),
    dims=dict(edge_r=drw(0.95, "TOP", "rounded edge of the head", 0.2), recess=photo(2.9, "FRONT", "cross in the head", 0.5)),
    look=dict(type="screw"),
    profile=dict(kind="solids", c="drw", src="TOP", tol=0.2, base="face of the panel", solids=cross(5.53, 1.96, 0.95)),
    material="steel, black",
    colour="#2c2c2d",
    finish="satin black metal",
    detail=["Pan head, about 2 mm proud of the gloss panel; it holds the circuit boards behind the switches and sockets."],
    refs=[
        drawn("TOP", "heads seen from above at the front edge"),
        ("B_CURVE", "three of them close"),
        ("B_PRE", "three of them close"),
        ("FRONT", "seven screws between the controls", [330, 600, 1420, 660]),
        ("FRONTM", "maker's picture"),
    ],
    build=["Pan head with rounded edge.", "Cut the cross."],
    unknown=["thread and length"],
)
for i, (x, z) in enumerate(
    ((104.0, 19.9), (123.7, 21.8), (168.3, 20.1), (257.2, 19.2), (345.5, 20.9), (408.7, 21.0), (466.7, 19.6))
):
    P.place(
        "screw_pan",
        f"front_screw_{i + 1}",
        photo(x, "FRONT", "read on the solved picture", 0.3),
        PF,
        photo(z, "FRONT", "read on the solved picture", 0.3),
        face="front",
        parent="front_panel",
    )
P.part(
    "screw_xlr",
    "Cross-recess screw beside an XLR socket",
    "screw",
    dict(dia=photo(5.8, "REAR", "head", 0.5), h=photo(1.6, "QS4", "head stands out of the panel", 0.6)),
    look=dict(type="screw"),
    profile=dict(kind="solids", c="photo", src="REAR", tol=0.5, base="face of the panel", solids=cross(5.8, 1.6, 0.9)),
    material="steel, black",
    colour="#2c2c2d",
    finish="satin black metal",
    detail=["Two for each XLR socket, left and right of it."],
    refs=[
        ("REAR", "screws beside the XLR sockets", [290, 600, 520, 680]),
        ("QS4", "the same screws, close"),
        ("XLRPIC", "maker's close picture"),
    ],
    build=["Pan head with a cross."],
    unknown=["thread and length"],
)
for i, x in enumerate((532.0, 505.0, 494.1, 467.05)):
    P.place(
        "screw_xlr",
        f"xlr_screw_{i + 1}",
        photo(x, "REAR", "read on the solved picture", 0.3),
        PR,
        photo(19.1, "REAR", "read on the solved picture", 0.3),
        face="rear",
        parent="rear_panel",
    )
P.part(
    "screw_side",
    "Silver screw of a side wall",
    "screw",
    dict(dia=photo(5.3, "B_JOG", "head of the front screw", 0.5), h=est(0.2, "sunk in, flush", 0.3)),
    dims=dict(recess=photo(2.0, "B_JOG", "dark hole in the middle", 0.6)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="ANGLE",
        tol=1.0,
        base="outer face of the side wall",
        solids=[
            dict(rz=[[1.1, -1.5], [2.65, 0.0], [2.65, 0.12], [2.45, 0.2]]),
            dict(xy=hexa(2.0), h=1.2, at=[0, 0, -0.8], cut=True),
            dict(cyl=[2.6, 0.1], at=[0, 0, -0.9], colour="#3a3a3a"),
        ],
    ),
    material="steel",
    colour="#c4c1be",
    finish="silver metal, flush",
    detail=["Five in each side wall, in two heights."],
    refs=[
        ("B_JOG", "five silver screws in the left side wall", [170, 400, 800, 1200]),
        ("B_RANGE", "one of them in the right side wall, close"),
        ("B_ALL", "five in the right side wall"),
        ("MEDIA", "right side wall: the same five screws"),
    ],
    build=["Countersunk head, flush with the wall."],
    unknown=["type of recess is not clear on the pictures", "thread and length"],
)
for i, (y, z) in enumerate(((41.8, 41.1), (108.9, 30.7), (159.0, 41.1), (209.0, 30.6), (275.8, 40.6))):
    P.place(
        "screw_side",
        f"side_screw_right_{i + 1}",
        603.0,
        photo(y, "MEDIA", "mean of both walls", 0.8),
        photo(z, "MEDIA", "mean of both walls", 0.8),
        face="right",
        parent="body",
    )
    P.place(
        "screw_side",
        f"side_screw_left_{i + 1}",
        0.0,
        photo(y, "B_JOG", "mean of both walls", 0.8),
        photo(z, "B_JOG", "mean of both walls", 0.8),
        face="left",
        parent="body",
    )
P.part(
    "screw_bottom",
    "Screw in the bottom",
    "screw",
    dict(dia=photo(4.9, "QS4", "black head", 0.8), h=est(0.2, "sunk in, flush", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="QS4",
        tol=0.8,
        base="underside of the tray",
        solids=[
            dict(rz=[[1.0, -1.5], [2.45, 0.0], [2.45, 0.1], [2.2, 0.2]]),
            dict(xy=hexa(2.0), h=1.2, at=[0, 0, -0.8], cut=True),
            dict(cyl=[2.6, 0.1], at=[0, 0, -0.9], colour="#8a8a8a"),
        ],
    ),
    material="steel, black",
    colour="#1d1d1e",
    finish="satin black metal in a bright countersink",
    detail=["21 of them (service manual); the photograph shows only the one at the rear right corner."],
    refs=[("QS4", "screw beside the rear right foot"), ("SERVICE", "text: 21 screws in the bottom")],
    build=["Countersunk head, flush."],
    unknown=["places of the other 20"],
)
P.place(
    "screw_bottom",
    "bottom_screw_1",
    photo(569.7, "QS4", "photograph of the underside", 1.5),
    photo(5.4, "QS4", "photograph of the underside", 1.0),
    FOOT,
    face="bottom",
    parent="body",
)

# ------------------------------------------------------------------------------------------------- 3b. panels that lie in the top cover
at = lambda x, y, tol=0.2: (drw(x, "TOP", "middle of its outline", tol), drw(y, "TOP", "middle of its outline", tol))


def outline(D_, i, x, y):
    """a closed shape of a drawing as points round its own middle"""
    L = [[round(a - x, 3), round(b - y, 3)] for a, b in D_.F[i]["pts"]]
    return L[:-1] if L[0] == L[-1] else L


P.part(
    "fx_panel",
    "Effect and browser panel",
    "plate",
    dict(
        w=drw(305.52, "TOP", "outline of the panel", 0.1),
        d=drw(82.91, "TOP", "outline of the panel", 0.1),
        h=est(1.5, "stiff plastic sheet let into the top; its thickness is not visible", 0.6),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(8.08, "TOP", "corners", 0.1),
        gap_all_round=drw(0.5, "TOP", "between the panel and the edge of its pocket", 0.1),
        pocket_corner_r=drw(8.58, "TOP", "outer line", 0.1),
        silver_field_w=drw(156.66, "TOP", "silver field", 0.1),
        silver_field_d=drw(65.87, "TOP", "silver field", 0.1),
        silver_field_corner_r=drw(5.56, "TOP", "silver field", 0.1),
        stands_out=photo(0.05, "B_NAV", "flush with the metal; only a thin gap line is visible", 0.3),
    ),
    material="clear plastic sheet printed on its back (est)",
    colour=GLOSS,
    finish="mirror gloss black; the silver field in the middle is printed with metallic paint with fine glitter",
    detail=[
        "One sheet for both effect units and the browser. The silver field is printing on it: no joint is visible between black and silver.",
        "Black looks grey on the maker's pictures because it mirrors a white room.",
        "All openings go through it: 3 knobs, 2 ring inserts, 2 FX SELECT knobs, 2 slots, 21 keys, 11 beat lamps.",
    ],
    refs=[
        drawn("TOP", "outline, pocket line, silver field, openings"),
        ("B_NAV", "whole silver field from the front: metallic paint, dark printing, gap to the cover"),
        ("B_FXB", "right black part and the corner of the silver field"),
        ("D_FX", "right black part, close"),
        ("B_ROUTE", "front edge with the send keys"),
    ],
    build=[
        "Rounded sheet in a pocket that is 0.5 mm wider on every side; the gap reads as a black line.",
        "Print black, then the silver field, then the words.",
        "Cut the openings.",
    ],
    unknown=["thickness", "whether it is glued or screwed from below"],
)
P.place(
    "fx_panel",
    "fx_panel",
    drw(301.50, "TOP", "middle of the outline", 0.1),
    drw(51.51, "TOP", "middle of the outline", 0.1),
    H + 0.05 - 1.5,
)

_ins = outline(T, "J189", 167.33, 30.15)
P.part(
    "fx_insert",
    "Insert round an FX PARAMETER knob",
    "ring",
    dict(
        w=drw(15.32, "TOP", "outline", 0.1),
        d=drw(16.75, "TOP", "outline with its tab", 0.1),
        h=est(1.6, "same thickness as the panel", 0.6),
    ),
    dims=dict(
        hole_dia=drw(13.79, "TOP", "inner circle", 0.1),
        tab_w=drw(2.2, "TOP", "tab toward the player", 0.2),
        panel_hole_dia=drw(16.08, "TOP", "hole in the panel", 0.1),
    ),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="back of the panel",
        solids=[dict(xy=_ins, holes=[circ(0, 0, 13.79)], h=1.6)],
    ),
    material="black plastic",
    colour="#0f1011",
    finish="gloss",
    detail=["Round ring with a small square tab at the front. It guides the light of the 11 ring lamps (est)."],
    refs=[
        drawn("TOP", "two outlines, 0.4 mm apart, with the tab"),
        ("D_FX", "dark ring round the FX PARAMETER knob"),
        ("B_FXB", "the same place from the front"),
    ],
    build=["Follow the outline with the tab, cut the hole."],
    unknown=["what the tab is for"],
)
for s, x in (("left", 167.33), ("right", 435.67)):
    P.place(
        "fx_insert",
        f"fx_insert_{s}",
        drw(x, "TOP", "middle of the ring", 0.1),
        drw(30.15, "TOP", "middle of the ring", 0.1),
        H + 0.1 - 1.6,
        parent="fx_panel",
    )

P.part(
    "layer_plate",
    "Plate round a LAYER key",
    "plate",
    dict(
        w=drw(33.77, "TOP", "outline", 0.1),
        d=drw(20.70, "TOP", "outline", 0.1),
        h=est(1.5, "same sheet as the effect panel", 0.6),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(5.59, "TOP", "corners", 0.1),
        key_hole_dia=drw(15.07, "TOP", "hole of the key", 0.1),
        gap_all_round=drw(0.5, "TOP", "between the plate and the edge of its pocket", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="back of the plate",
        solids=[dict(xy=rr(0, 0, 33.77, 20.70, 5.59), holes=[circ(0, 0, 15.07)], h=1.5)],
    ),
    material="clear plastic printed on its back (est)",
    colour=GLOSS,
    finish="mirror gloss",
    detail=[
        "The two numbers beside the key are lit from behind and can not be seen when they are off: 3 and 1 on the left plate, 2 and 4 on the right plate."
    ],
    light=dict(colour=LWHITE, where="the two numbers; the maker's early picture shows 3 and 4 in red"),
    refs=[
        drawn("TOP", "outline, pocket line, hole"),
        ("B_JOG", "left plate in neutral light", [1080, 150, 1250, 290]),
        ("B_ALL", "both plates: gloss against the brushed metal"),
        ("FLAT", "numbers lit"),
        ("LAYERPIC", "maker's close picture"),
    ],
    build=["Rounded sheet with one round hole.", "Print it black on the back, leave the two numbers as windows."],
    unknown=["thickness"],
)
for s, x in (("left", 206.025), ("right", 396.975)):
    P.place(
        "layer_plate",
        f"layer_plate_{s}",
        drw(x, "TOP", "middle of the outline", 0.1),
        drw(112.06, "TOP", "middle of the outline", 0.1),
        H + 0.05 - 1.5,
        parent="cover",
    )

XFP = area(249.494, 283.16, 353.512, 304.768, tol=0.1, name="crossfader plate")
_cx, _cy = 301.503, 293.964
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "plate",
    dict(w=XFP.w, d=XFP.h, h=est(1.5, "metal sheet; its edge is not visible", 0.6)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(2.75, "TOP", "corners", 0.1),
        slot_w=drw(56.28, "TOP", "slot", 0.1),
        slot_d=drw(3.41, "TOP", "slot", 0.1),
        gap_all_round=drw(0.5, "TOP", "between the plate and the edge of its pocket", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="back of the plate",
        solids=[
            dict(
                xy=rr(0, 0, 104.018, 21.608, 2.75),
                holes=[rr(0, 0, 56.28, 3.41, 0.3, 2)] + [circ(x - _cx, 0, 5.6, 24) for x in (254.8, 268.7, 334.3, 348.2)],
                h=1.5,
            )
        ],
    ),
    material="metal sheet",
    colour="#1d1c1b",
    finish="brushed from left to right, black, a little smoother than the cover",
    detail=[
        "Held by four hex socket screws, two on each side of the slot.",
        "Three white lines cross it: left end, middle, right end.",
    ],
    refs=[
        drawn("TOP", "outline, slot"),
        ("B_FADER", "plate, slot, metal lever, screws, close", [560, 640, 2048, 1229]),
        ("D_MIX", "plate from the front"),
        ("HERO", "plate with its four screws"),
    ],
    build=["Rounded sheet with one slot and four screw holes.", "Print the three lines."],
    unknown=["thickness"],
)
P.place(
    "crossfader_plate",
    "crossfader_plate",
    drw(301.503, "TOP", "middle of the outline", 0.1),
    drw(293.964, "TOP", "middle of the outline", 0.1),
    H + 0.05 - 1.5,
    parent="cover",
)

# ---- strip search: silver frame, lamp bar, touch surface. Own x, y from the middle of the frame (64.3165, 26.889)
SX, SY = 64.3165, 26.889
_fw, _fd, _top, _edge, _pad = 100.10, 23.718, 0.5, -0.9, -1.75
_wl, _wr, _wb, _wf = 19.298 - SX, 109.331 - SX, 24.057 - SY, 34.213 - SY  # the window in the frame


def bar(a, b, turn, long):
    """one side of the frame seen from its end: a = outer edge, b = edge of the window (own coordinate), falling toward the window"""
    s = 1 if b > a else -1
    q = [[a, -3.0], [a, _top - 0.12], [a + s * 0.12, _top - 0.03], [a + s * 0.47, _top], [b, _edge], [b, -3.0]]
    return dict(
        pts=[[round(u, 3), v] for u, v in q], d=long, turn=turn, within=dict(box=[_fw, _fd, 6.0], r=1.82, at=[0, 0, -3.5])
    )


_lampcut = [
    [17.947 - 0.15 - SX, 17.85 - SY],
    [110.686 + 0.15 - SX, 17.85 - SY],
    [108.6 + 0.15 - SX, 21.2 - SY],
    [20.03 - 0.15 - SX, 21.2 - SY],
]
P.part(
    "strip_frame",
    "Silver frame of the strip search",
    "bezel",
    dict(
        w=drw(_fw, "TOP", "outer edge", 0.1),
        d=drw(_fd, "TOP", "outer edge", 0.1),
        h=photo(0.5, "B_LED", "top edge above the cover; five solved pictures give 0.30 to 0.55", 0.15),
    ),
    dims=dict(
        opening_w=drw(_fw, "TOP", "outer edge", 0.1),
        opening_d=drw(_fd, "TOP", "outer edge", 0.1),
        opening_corner_r=drw(1.82, "TOP", "corners", 0.1),
        window_w=drw(90.03, "TOP", "window", 0.1),
        window_d=drw(10.16, "TOP", "window", 0.1),
        window_corner_r=drw(0.6, "TOP", "window", 0.1),
        window_middle_behind_frame_middle=drw(
            -2.25, "TOP", "the window lies 2.25 mm nearer the player than the middle of the frame", 0.1
        ),
        window_edge_below_cover=photo(0.9, "B_LED", "front edge of the window, the same on B_STRIP", 0.15),
        lamp_opening_w=photo(93.0, "B_LED", "top edge", 0.4),
        lamp_opening_d=photo(3.35, "B_LED", "from two pictures; the drawing shows 3.01 for its lower edge", 0.3),
    ),
    look=dict(type="frame"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+B_LED+B_STRIP",
        tol=0.2,
        base="face of the top cover",
        solids=[
            bar(-_fw / 2, _wl, 0, _fd + 1),
            bar(_fw / 2, _wr, 0, _fd + 1),
            bar(-_fd / 2, _wb, 90, _fw + 1),
            bar(_fd / 2, _wf, 90, _fw + 1),
            dict(xy=[[round(a, 3), round(b, 3)] for a, b in _lampcut], h=5.0, at=[0, 0, -2.6], cut=True),
        ],
    ),
    material="zinc or aluminium casting (est)",
    colour="#c3c5c4",
    finish="satin silver metal, fine bead-blasted, bright line on every edge",
    detail=[
        "All four sides fall toward the window: the rear side is 8.6 mm wide and holds the lamp opening, the other three are 4.1 to 4.6 mm wide. They meet in mitred lines at the corners.",
        "The lamp opening is a long trapezoid with round corners, its walls are straight and about 1 mm deep.",
        "The window has straight walls down to the touch surface.",
    ],
    refs=[
        drawn("TOP", "outer edge, inner line, window, lamp opening"),
        ("B_STRIP", "left end of the right frame, very close", [200, 140, 700, 560]),
        ("B_LED", "left end of the left frame, very close", [810, 230, 1110, 440]),
        ("D_STRIP", "whole frame"),
        ("STRIPPIC", "maker's close picture"),
    ],
    build=[
        "Make four sloped bars and let them meet in the corners.",
        "Cut the lamp opening and the window.",
        "Break the edges by 0.1 mm so that they catch a light line.",
    ],
    unknown=["how it is held", "depth below the cover"],
)
P.part(
    "strip_lamps",
    "Lamp bar of the strip search",
    "lens",
    dict(
        w=drw(92.74, "TOP", "trapezoid, long side", 0.1),
        d=drw(3.01, "TOP", "trapezoid", 0.1),
        h=est(1.0, "thickness of the light guide is not visible", 0.5),
    ),
    dims=dict(
        short_side=drw(88.57, "TOP", "trapezoid, short side", 0.2),
        lamps=drw(15, "TOP", "windows", 0),
        window_w=drw(4.18, "TOP", "one window", 0.1),
        window_d=drw(1.67, "TOP", "one window", 0.1),
        pitch=drw(6.03, "TOP", "from window to window", 0.02),
        first_window_x=drw(-42.21, "TOP", "from the middle of the frame", 0.1),
    ),
    look=dict(type="led"),
    light=dict(colour=LRED, where="15 windows, one follows the place in the track"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.3,
        base="lower side of the bar",
        solids=[
            dict(
                xy=[[17.947 - SX, -1.505], [110.686 - SX, -1.505], [108.6 - SX, 1.505], [20.03 - SX, 1.505]],
                h=0.95,
                colour="#0c0c0d",
            )
        ]
        + [
            dict(box=[4.18, 1.67, 0.9], r=0.12, at=[round(22.108 - SX + 6.03 * i, 3), 0.04, 0.1], colour="#66727c")
            for i in range(15)
        ],
    ),
    material="black plastic with clear frosted windows",
    colour="#66727c",
    finish="satin; the windows are blue-grey when off and bright red when lit",
    detail=["15 windows, all with the same pitch.", "The review photographs show 10 and 14 of them lit at once."],
    refs=[
        drawn("TOP", "trapezoid and 15 windows"),
        ("B_LED", "windows lit red", [810, 230, 1800, 640]),
        ("B_STRIP", "windows off, blue-grey"),
        ("D_STRIP", "ten windows lit"),
    ],
    build=[
        "Black bar at the bottom of the lamp opening, parallel to the leaning side of the frame.",
        "Let 15 frosted windows into it.",
    ],
    unknown=["exact depth in the opening"],
)
P.part(
    "strip_pad",
    "Touch surface of the strip search",
    "strip",
    dict(
        w=drw(90.03, "TOP", "window of the frame", 0.1),
        d=drw(10.16, "TOP", "window of the frame", 0.1),
        h=est(1.0, "film sensor on a carrier", 0.5),
    ),
    dims=dict(
        corner_r=drw(0.6, "TOP", "window", 0.1),
        below_cover=photo(1.75, "B_LED", "foot of the window wall, two pictures give 1.72 and 1.85", 0.3),
    ),
    look=dict(type="touch_strip"),
    material="film sensor with a black cover",
    colour="#202123",
    finish="matt, very fine texture, shows dust and finger marks",
    detail=["Flat, nothing printed on it."],
    refs=[
        drawn("TOP", "window of the frame"),
        ("B_STRIP", "surface close: fine texture"),
        ("B_LED", "surface under the red lamps"),
        ("D_STRIP", "whole surface"),
    ],
    build=["Flat black strip at the bottom of the window."],
    unknown=["layers of the sensor"],
)
for s, x in (("left", SX), ("right", 538.674)):
    P.place(
        "strip_frame",
        f"strip_frame_{s}",
        drw(x, "TOP", "middle of the frame", 0.1),
        drw(SY, "TOP", "middle of the frame", 0.1),
        H,
        parent="cover",
    )
    P.place(
        "strip_lamps",
        f"strip_lamps_{s}",
        drw(x, "TOP", "middle of the frame", 0.1),
        drw(19.495, "TOP", "middle of the lamp bar", 0.1),
        photo(49.75 - 0.95 - 0.95, "B_STRIP", "foot of the wall at the rear side of the opening", 0.4),
        axis=(0, 0.161, 0.987),
        parent=f"strip_frame_{s}",
    )

# ------------------------------------------------------------------------------------------------------------------------- 3c. keys
RIM, INK, CAPW = (
    "#66717b",
    "#111112",
    "#e2e4e6",
)  # frosted rim when off, black printed field, white printed field (all read on B_NAV, B_STRIP, B_JOG)
KEYMAT = "clear frosted plastic, printed on top"
TACTW = "pushes on a tact switch with a 5 mm stem on the board (spare part 5000-SMTACT)"


def rect_key(w, d, r, fw, fd, fr, h, colour=INK, roll=0.5):
    """frosted body with a rounded top edge and a printed field with sharp corners on it"""
    return [
        dict(
            inset=[[0, -3.0], [0, h - roll * 0.95], [roll * 0.18, h - roll * 0.42], [roll * 0.5, h - roll * 0.12], [roll, h]],
            w=w,
            d=d,
            r=r,
            colour=RIM,
        ),
        dict(box=[fw, fd, 0.1], r=fr, at=[0, 0, h - 0.08], colour=colour),
    ]


def round_key(dia, field, h, colour=INK, roll=0.5, dome=0.0):
    R_, f = dia / 2, field / 2
    return [
        dict(
            rz=[
                [R_, -3.0],
                [R_, h - roll * 0.95],
                [R_ - roll * 0.18, h - roll * 0.42],
                [R_ - roll * 0.5, h - roll * 0.12],
                [R_ - roll, h],
                [0, h + dome],
            ],
            colour=RIM,
        ),
        dict(
            rz=[
                [f, h - 0.2],
                [f, h + 0.02],
                [f * 0.66, h + 0.02 + dome * 0.56],
                [f * 0.33, h + 0.02 + dome * 0.89],
                [0, h + 0.02 + dome],
            ],
            colour=colour,
        ),
    ]


PRESS = lambda: dict(kind="press", axis="z", travel_mm=est(0.3, "usual travel of a tact switch", 0.2))
OFFLOOK = "The rim and the letters are clear frosted plastic: blue-grey when off, they glow when lit. The field is flat black with sharp corners."


def key(
    id,
    name,
    size,
    dims,
    solids,
    look,
    detail,
    refs,
    h_src=("FR", "side view above the top face"),
    colour=RIM,
    light=LRED,
    where="rim and lettering",
    unknown=(),
):
    P.part(
        id,
        name,
        "button",
        size,
        look=dict(type="button", **look),
        dims=dims,
        profile=dict(
            kind="solids",
            c="drw",
            src="TOP+FR",
            tol=0.2,
            base="face of the panel; the body goes on below it to the switch",
            solids=solids,
        ),
        material=KEYMAT,
        colour=colour,
        finish="satin frosted rim, matt black print",
        detail=detail,
        light=dict(colour=light, where=where),
        motion=PRESS(),
        mount=TACTW,
        refs=refs,
        build=[
            "Frosted body with rounded top edge.",
            "Lay the printed field on it and leave the lettering open.",
            "Let it stand in an opening that is 0.35 to 0.55 mm wider on every side.",
        ],
        unknown=["wall and light guide inside", *unknown],
    )


SMALL = dict(
    w=drw(17.22, "TOP", "body", 0.1), d=drw(7.16, "TOP", "body", 0.1), h=drw(1.30, "FR", "side view above the top face", 0.15)
)
SMALLD = dict(
    corner_r=drw(0.82, "TOP", "body", 0.1),
    field_w=drw(15.58, "TOP", "printed field", 0.1),
    field_d=drw(5.53, "TOP", "printed field", 0.1),
    field_corner_r=drw(0.3, "TOP", "printed field", 0.1),
    edge_r=drw(0.5, "FR", "rounded top edge", 0.1),
)
key(
    "key_small",
    "Small rectangular key of a deck (loop and hot cue keys)",
    SMALL,
    dict(
        SMALLD,
        opening_w=drw(18.29, "TOP", "opening", 0.1),
        opening_d=drw(8.24, "TOP", "opening", 0.1),
        opening_corner_r=drw(1.4, "TOP", "opening", 0.1),
    ),
    rect_key(17.22, 7.16, 0.82, 15.58, 5.53, 0.3, 1.30),
    dict(style="rubber", unlit=True, corner_r=0.82, cap_color=RIM),
    [
        OFFLOOK,
        "32 of them, all the same body; only the lettering and the lamp under it differ: red for 1/2 X, 2 X, the arrows and DELETE, white for the others.",
    ],
    [
        drawn("TOP", "opening, body, top edge, field and lettering"),
        drawn("FR", "height above the top face"),
        ("B_STRIP", "four of them close, off", [0, 760, 1300, 1228]),
        ("B_LED", "one lit red, others off"),
        ("B_LOOP", "whole block of ten, off"),
        ("T_KEYS", "lit red and off side by side"),
        ("B_TR", "hot cue keys, off"),
    ],
)
key(
    "key_browse",
    "Rectangular key of the browser field",
    SMALL,
    dict(
        SMALLD,
        opening_w=drw(18.59, "TOP", "opening", 0.1),
        opening_d=drw(8.54, "TOP", "opening", 0.1),
        opening_corner_r=drw(1.5, "TOP", "opening", 0.1),
    ),
    rect_key(17.22, 7.16, 0.82, 15.58, 5.53, 0.3, 1.30),
    dict(style="rubber", unlit=True, corner_r=0.82, cap_color=RIM),
    [
        OFFLOOK,
        "Same body as the small keys of the decks, in an opening that is 0.15 mm wider on every side.",
        "Light: cold white.",
    ],
    [
        drawn("TOP", "opening, body, field and lettering"),
        ("B_NAV", "all eight, off", [670, 330, 1430, 760]),
        ("D_LIB", "lit cold white"),
        ("B_FXM", "LOAD keys lit"),
    ],
    light=LWHITE,
)
key(
    "key_transport",
    "Large rectangular key (SYNC, CUE, play)",
    dict(
        w=drw(26.78, "TOP", "body", 0.1),
        d=drw(16.70, "TOP", "body", 0.1),
        h=drw(1.46, "FR", "side view above the top face", 0.15),
    ),
    dict(
        corner_r=drw(1.2, "TOP", "body", 0.3),
        field_w=drw(24.72, "TOP", "printed field", 0.1),
        field_d=drw(14.67, "TOP", "printed field", 0.1),
        field_corner_r=drw(0.81, "TOP", "printed field", 0.1),
        edge_r=drw(0.55, "FR", "rounded top edge", 0.1),
        opening_w=drw(27.84, "TOP", "opening", 0.1),
        opening_d=drw(17.79, "TOP", "opening", 0.1),
        opening_corner_r=drw(2.0, "TOP", "opening", 0.1),
    ),
    rect_key(26.78, 16.70, 1.2, 24.72, 14.67, 0.81, 1.46, roll=0.55),
    dict(style="transport", corner_r=1.2, cap_color=RIM),
    [OFFLOOK, "SYNC and CUE light red, play lights white."],
    [
        drawn("TOP", "opening, body, field and lettering"),
        drawn("FR", "height above the top face"),
        ("B_TR", "all three of the left deck close, off"),
        ("B_ADJ", "CUE lit red, play off"),
        ("B_JOG", "all three", [1130, 760, 1590, 1060]),
        ("FLAT", "all lit"),
    ],
)
key(
    "key_bend",
    "Pitch bend key",
    dict(
        w=drw(11.66, "TOP", "body", 0.1), d=drw(7.64, "TOP", "body", 0.1), h=drw(1.31, "FR", "side view above the top face", 0.15)
    ),
    dict(
        corner_r=drw(0.81, "TOP", "body", 0.1),
        field_w=drw(10.05, "TOP", "printed field", 0.1),
        field_d=drw(6.03, "TOP", "printed field", 0.1),
        edge_r=drw(0.5, "FR", "rounded top edge", 0.1),
        opening_w=drw(12.76, "TOP", "opening", 0.1),
        opening_d=drw(8.74, "TOP", "opening", 0.1),
        opening_corner_r=drw(1.36, "TOP", "opening", 0.1),
    ),
    rect_key(11.66, 7.64, 0.81, 10.05, 6.03, 0.3, 1.31),
    dict(style="rubber", unlit=True, corner_r=0.81, cap_color=RIM),
    [OFFLOOK, "Lights red."],
    [
        drawn("TOP", "opening, body, field and sign"),
        ("B_JOG", "both keys of the left deck, off", [840, 1080, 1010, 1210]),
        ("HERO", "lit red"),
        ("ANGLE", "lit red, from the side"),
    ],
)
ROUND = dict(dia=drw(8.07, "TOP", "body", 0.1), h=drw(1.41, "FR", "side view above the top face", 0.15))
ROUNDD = dict(
    field_dia=drw(6.43, "TOP", "printed field", 0.1),
    top_dia=drw(7.03, "TOP", "end of the rounded edge", 0.1),
    edge_r=drw(0.52, "FR", "rounded top edge", 0.1),
    opening_dia=drw(8.74, "TOP", "opening", 0.1),
)
key(
    "key_round",
    "Small round key, black",
    ROUND,
    ROUNDD,
    round_key(8.07, 6.43, 1.41, roll=0.52),
    dict(style="rubber", unlit=True, cap_color=RIM),
    [
        "Blue-grey frosted rim, flat black field without a word on it; the word stands beside the key.",
        "Lights red: REVERSE, MASTER TEMPO, RANGE, SKIP, SET, SLIP, VIEW.",
    ],
    [
        drawn("TOP", "opening, body, field"),
        drawn("FR", "height above the top face"),
        ("B_RANGE", "RANGE lit red, two others off, close"),
        ("B_SKIP", "SKIP lit red"),
        ("B_ADJ", "SET and SLIP, off, close"),
        ("B_NAV", "VIEW, off", [320, 580, 440, 680]),
    ],
)
key(
    "key_cue",
    "Headphone cue key of a channel",
    ROUND,
    dict(ROUNDD, sign_w=drw(4.02, "TOP", "headphone sign", 0.1), sign_d=drw(3.56, "TOP", "headphone sign", 0.1)),
    round_key(8.07, 6.43, 1.41, roll=0.52),
    dict(style="rubber", unlit=True, cap_color=RIM, cap_icon="headphones"),
    ["Same body as the small round key; a headphone sign is left open in the black field.", "Lights red (maker's dark picture)."],
    [
        drawn("TOP", "opening, body, field and sign"),
        ("B_FADER", "two of them close, off"),
        ("B_EQ", "all four, off"),
        ("D_MIX", "in the dark"),
    ],
)
key(
    "key_round_white",
    "Small round key, white (effect sends A and B)",
    ROUND,
    ROUNDD,
    round_key(8.07, 6.43, 1.41, colour=CAPW, roll=0.52),
    dict(style="rect", cap_color=CAPW),
    ["The field is white with a grey letter; the frosted rim round it is blue-grey.", "Lights red when the send is on."],
    [
        drawn("TOP", "opening, body, field and letter"),
        ("B_NAV", "all ten, off", [200, 500, 1900, 960]),
        ("B_ROUTE", "send keys close, from the front left"),
        ("B_FXM", "master send B lit red"),
    ],
)
key(
    "key_dome",
    "Round key with a slightly domed top (TAP, SCRATCH)",
    dict(dia=drw(11.80, "TOP", "body", 0.1), h=drw(1.61, "FR", "highest point above the top face", 0.15)),
    dict(
        field_dia=drw(10.05, "TOP", "printed field", 0.1),
        top_dia=drw(10.85, "TOP", "end of the rounded edge", 0.1),
        edge_h=drw(1.46, "FR", "edge of the dome", 0.15),
        opening_dia=drw(13.07, "TOP", "opening", 0.1),
    ),
    round_key(11.80, 10.05, 1.46, roll=0.47, dome=0.15),
    dict(style="rubber", unlit=True, cap_color=RIM),
    [
        OFFLOOK.replace(" with sharp corners", ""),
        "TAP lights red. SCRATCH lights red on the maker's early picture and cold white on the picture of the production unit.",
    ],
    [
        drawn("TOP", "opening, body, field and lettering"),
        drawn("FR", "side view with the dome"),
        ("B_STRIP", "TAP, off, very close", [0, 560, 330, 800]),
        ("B_LOOP", "SCRATCH, off, close"),
        ("T_KEYS", "TAP lit red"),
        ("ANGLE", "SCRATCH lit cold white"),
    ],
)
BIG = dict(dia=drw(14.07, "TOP", "body", 0.1), h=drw(1.30, "FR", "side view above the top face", 0.15))
BIGD = dict(
    field_dia=drw(11.86, "TOP", "printed field", 0.1),
    top_dia=drw(12.66, "TOP", "end of the rounded edge", 0.1),
    edge_r=drw(0.7, "FR", "rounded top edge", 0.2),
)
key(
    "key_fx",
    "Large round key, white (FX A, FX B)",
    BIG,
    dict(BIGD, opening_dia=drw(14.87, "TOP", "opening", 0.1)),
    round_key(14.07, 11.86, 1.30, colour=CAPW, roll=0.7),
    dict(style="rect", cap_color=CAPW),
    ["White field with grey letters, blue-grey frosted rim.", "Glows red when the effect unit is on."],
    [
        drawn("TOP", "opening, body, field and lettering"),
        ("B_FXB", "FX B close, off"),
        ("D_FX", "FX B in the dark"),
        ("B_NAV", "FX A at the left edge"),
        ("HERO", "both keys, lit"),
    ],
)
key(
    "key_layer",
    "LAYER key",
    BIG,
    dict(BIGD, opening_dia=drw(15.07, "TOP", "hole in its plate", 0.1)),
    round_key(14.07, 11.86, 1.30, colour=CAPW, roll=0.7),
    dict(style="rect", cap_color=CAPW),
    [
        "Same body as FX A and FX B: white field with grey letters in a blue-grey frosted rim, in a hole that is 0.1 mm wider on every side.",
        "The maker's early picture shows a black field with white letters; every photograph of a production unit shows a white one.",
    ],
    [
        drawn("TOP", "hole, body, field and lettering"),
        ("B_JOG", "left key, off", [1100, 190, 1210, 260]),
        ("B_ALL", "both keys"),
        ("HERO", "both keys"),
        ("LAYERPIC", "maker's close picture, early unit"),
    ],
    light=LWHITE,
)


# ------------------------------------------------------------------------------------------------------------------------- 3d. knobs
def flutes(n, step, first, r, z, lean, d, half=(0.35, 1.35)):
    """n grooves round a knob: flat floor at radius r and height z, open to the outside, leaning with the flank"""
    L = []
    for k in range(n):
        a = rad(first + k * step)
        L.append(
            dict(
                pts=[[-half[0], 0], [half[0], 0], [half[1], 1.0], [-half[1], 1.0]],
                d=d,
                at=[round(r * sin(a), 3), round(-r * cos(a), 3), z],
                axis=[round(lean[0] * sin(a), 4), round(-lean[0] * cos(a), 4), lean[1]],
                cut=True,
            )
        )
    return L


def pointer(points, w):
    """white blade seen from the side, y negative = toward the rear (12 o'clock)"""
    return dict(pts=points, d=w, turn=90, colour="#eceded")


KB = "#19191a"
KNOBFIN = "satin black, fine texture, sides fluted"
P.part(
    "knob_channel",
    "Channel, booth and master knob with white pointer",
    "knob",
    dict(
        dia=drw(13.43, "FR", "skirt", 0.1), h=drw(18.05, "FR", "edge of the top above the panel; the pointer reaches 18.55", 0.15)
    ),
    dims=dict(
        body_dia_foot=drw(11.53, "FR", "above the skirt", 0.1),
        body_dia_top=drw(10.32, "FR", "below the top", 0.1),
        top_recess=drw(0.45, "FR", "the round top lies lower than its rim", 0.1),
        pointer_w=drw(1.0, "TOP", "white blade", 0.1),
        pointer_top=drw(18.55, "FR", "highest point", 0.15),
        flutes=drw(12, "TOP", "grooves on 13 steps, the pointer takes one", 0),
        flute_depth=drw(0.45, "TOP", "from the body to the floor of a groove", 0.15),
        opening_dia=drw(14.87, "TOP", "opening", 0.1),
    ),
    look=dict(type="knob", style="pointer", cap_color=KB, body_color=KB, pointer_color="#eceded"),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+TOP",
        tol=0.2,
        base="face of the panel",
        solids=[
            dict(
                rz=[
                    [6.715, -1.0],
                    [6.715, 0.0],
                    [6.675, 2.2],
                    [5.765, 4.54],
                    [5.185, 17.51],
                    [5.16, 17.58],
                    [4.41, 18.05],
                    [4.27, 18.05],
                    [3.75, 17.6],
                    [0, 17.6],
                ],
                colour=KB,
            )
        ]
        + flutes(12, 360 / 13, 360 / 13, 5.275, 11.535, (0.9975, 0.071), 13.96)
        + [
            pointer(
                [
                    [-6.95, 0.6],
                    [-6.3, 4.54],
                    [-5.68, 17.45],
                    [-4.6, 18.55],
                    [-4.3, 18.55],
                    [-3.75, 18.1],
                    [0.5, 18.1],
                    [0.5, 17.3],
                    [-3.6, 17.3],
                    [-4.4, 4.0],
                    [-5.6, 0.6],
                ],
                1.0,
            )
        ],
    ),
    material="hard plastic with a soft satin skin",
    colour=KB,
    finish=KNOBFIN,
    detail=[
        "Round skirt, cone shaped body with 12 grooves, sunk round top with a raised rim.",
        "The white pointer is a separate blade: it runs from the skirt up the side, over the rim and to the middle of the top.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(297, "TOP", "MIN and MAX ticks stand 31.5 degrees beside 6 o'clock", 3)),
    mount="pushed on the shaft of a rotary pot (spare part AL0-09-0044: flatted 6 mm shaft)",
    refs=[
        drawn("FR", "side view"),
        drawn("TOP", "grooves, pointer, opening"),
        ("B_EQ", "sixteen of them close", [300, 0, 1900, 900]),
        ("B_NAV", "BOOTH and MASTER knob from the front"),
        ("B_FADER", "from the side"),
        ("POT_RO", "the pot under it"),
    ],
    build=["Turn the outline.", "Cut 12 grooves with flat floors.", "Add the white blade."],
    unknown=["bore"],
)
P.part(
    "knob_fx",
    "Effect knob without a mark",
    "encoder",
    dict(dia=drw(11.94, "FR", "skirt", 0.1), h=drw(16.54, "FR", "edge of the top above the panel", 0.15)),
    dims=dict(
        body_dia_foot=drw(10.04, "FR", "above the skirt", 0.1),
        body_dia_top=drw(9.42, "FR", "below the top", 0.1),
        top_recess=drw(0.44, "FR", "the round top lies lower than its rim", 0.1),
        flutes=drw(11, "TOP", "grooves", 0),
        flute_depth=drw(0.4, "TOP", "groove", 0.15),
        opening_dia=drw(13.79, "TOP", "hole of the insert (FX PARAMETER) and of the panel (FX SELECT)", 0.1),
    ),
    look=dict(type="encoder", cap_color=KB, body_color=KB),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+TOP",
        tol=0.2,
        base="face of the panel",
        solids=[
            dict(
                rz=[
                    [5.97, -1.0],
                    [5.97, 0.0],
                    [5.935, 2.2],
                    [5.02, 4.55],
                    [4.71, 15.98],
                    [4.65, 16.08],
                    [3.94, 16.54],
                    [3.86, 16.54],
                    [3.45, 16.1],
                    [0, 16.1],
                ],
                colour=KB,
            )
        ]
        + flutes(11, 360 / 11, 3, 4.62, 10.45, (0.9995, 0.027), 12.4, (0.3, 1.25)),
    ),
    material="hard plastic with a soft satin skin",
    colour=KB,
    finish=KNOBFIN,
    detail=[
        "Like the channel knob but smaller, with 11 grooves and no pointer: it turns without an end.",
        "Press FX SELECT and FX PARAMETER to switch (control map).",
    ],
    motion=dict(kind="rotate", axis="z", endless=True),
    mount="pushed on the shaft of an encoder (est)",
    refs=[
        drawn("FR", "side view"),
        drawn("TOP", "grooves"),
        ("B_FXB", "FX PARAMETER and FX SELECT, close"),
        ("D_FX", "both from the front, one ring lamp lit"),
        ("B_JOG", "left pair", [780, 10, 960, 250]),
    ],
    build=["Turn the outline.", "Cut 11 grooves."],
    unknown=["bore", "whether it really clicks when it is pressed"],
)
P.part(
    "knob_scroll",
    "Large scroll knob",
    "encoder",
    dict(dia=drw(19.60, "FR", "skirt", 0.1), h=drw(18.06, "FR", "edge of the top above the panel", 0.15)),
    dims=dict(
        body_dia_foot=drw(16.58, "FR", "above the skirt", 0.1),
        body_dia_top=drw(14.74, "FR", "below the top", 0.1),
        top_recess=drw(0.46, "FR", "the round top lies lower than its rim", 0.1),
        flutes=drw(18, "TOP", "grooves", 0),
        flute_depth=drw(0.36, "TOP", "groove", 0.1),
        flute_w=drw(1.6, "TOP", "groove at its mouth", 0.2),
        opening_dia=drw(21.11, "TOP", "opening", 0.1),
    ),
    look=dict(type="encoder", cap_color=KB, body_color=KB),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+TOP",
        tol=0.2,
        base="face of the panel",
        solids=[
            dict(
                rz=[
                    [9.8, -1.0],
                    [9.8, 0.0],
                    [9.665, 2.17],
                    [8.29, 4.56],
                    [7.37, 17.5],
                    [6.56, 18.06],
                    [6.0, 18.06],
                    [5.47, 17.6],
                    [0, 17.6],
                ],
                colour=KB,
            )
        ]
        + flutes(18, 20, 0, 7.47, 11.05, (0.9975, 0.071), 14.2, (0.425, 1.7)),
    ),
    material="hard plastic with a soft satin skin",
    colour=KB,
    finish=KNOBFIN,
    detail=["18 shallow grooves, no mark: it turns without an end and can be pressed (manual)."],
    motion=dict(kind="rotate", axis="z", endless=True, press=True),
    mount="pushed on the shaft of an encoder (est)",
    refs=[
        drawn("FR", "side view"),
        drawn("TOP", "grooves, opening"),
        ("B_NAV", "from the front, close", [930, 150, 1180, 450]),
        ("D_LIB", "in the dark"),
    ],
    build=["Turn the outline.", "Cut 18 grooves."],
    unknown=["bore"],
)
P.part(
    "knob_front",
    "Knob of the front panel with white pointer",
    "knob",
    dict(
        dia=drw(11.94, "TOP", "skirt", 0.1),
        h=drw(14.98, "TOP", "edge of the top in front of the panel; the pointer reaches 15.39", 0.15),
    ),
    dims=dict(
        body_dia_foot=drw(10.04, "TOP", "above the skirt", 0.1),
        body_dia_top=drw(9.56, "TOP", "below the top", 0.1),
        pointer_w=drw(0.76, "FR", "white blade", 0.1),
        pointer_top=drw(15.39, "TOP", "highest point", 0.15),
        flutes=drw(10, "FR", "grooves on 11 steps, the pointer takes one", 0),
        hole_dia=drw(14.07, "FR", "ring hole in the panel", 0.1),
    ),
    look=dict(type="knob", style="pointer", cap_color=KB, body_color=KB, pointer_color="#eceded"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the front panel; own y runs down the wall",
        solids=[
            dict(
                rz=[
                    [5.97, -1.0],
                    [5.97, 0.0],
                    [5.9, 2.66],
                    [5.02, 4.94],
                    [4.78, 14.24],
                    [4.0, 14.98],
                    [3.6, 14.98],
                    [3.2, 14.6],
                    [0, 14.6],
                ],
                colour=KB,
            )
        ]
        + flutes(10, 360 / 11, 360 / 11, 4.6, 9.7, (0.9997, 0.026), 10.2, (0.3, 1.25))
        + [
            pointer(
                [
                    [-6.15, 0.6],
                    [-5.37, 4.94],
                    [-5.12, 14.3],
                    [-4.1, 15.39],
                    [-3.7, 15.39],
                    [-3.2, 15.0],
                    [0.5, 15.0],
                    [0.5, 14.3],
                    [-3.2, 14.3],
                    [-4.2, 4.5],
                    [-5.2, 0.6],
                ],
                0.76,
            )
        ],
    ),
    material="hard plastic with a soft satin skin",
    colour=KB,
    finish=KNOBFIN,
    detail=[
        "Shape of the effect knob, 1.6 mm shorter, with the white blade of the channel knob.",
        "It stands in a wide round hole; the metal bush of the pot is visible in the gap.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual range of a pot; MIN and MAX are printed below it", 20)),
    mount="pushed on the shaft of a rotary pot",
    refs=[
        drawn("TOP", "side view from above"),
        drawn("FR", "grooves, pointer, hole"),
        ("B_PRE", "BLEND and VOLUME close"),
        ("B_CURVE", "SLOPE close"),
        ("D_PHONES", "both headphone knobs"),
    ],
    build=["Turn the outline.", "Cut 10 grooves.", "Add the white blade."],
    unknown=["bore"],
)


# ------------------------------------------------------------------------------------------------------------- 3e. fader caps and slots
def ellipse(y0, z0, y1, z1, n=6):
    """hollow quarter curve from (y0, z0) at the foot to (y1, z1) at the flank"""
    return [
        [round(y0 - (y0 - y1) * sin(math.pi / 2 * i / n), 3), round(z1 - (z1 - z0) * cos(math.pi / 2 * i / n), 3)]
        for i in range(n + 1)
    ]


def both_sides(L):
    """the right half of an outline, from the foot to the top, with its mirror image"""
    return L + [[-a, b] for a, b in L[::-1]]


def blades(wide, y_in, g_in, zfoot, groove, line, colour="#eceded"):
    """a groove at both ends of the cap, over the edge and down the end face, with a white line in it. wide: half outline seen from the front"""
    top = wide[-1][1]
    out = []
    for s in (1, -1):
        face = [[a, b] for a, b in wide if b >= zfoot]
        ring = (
            lambda off, inner, deep: [[s * (a - off), b - (off if b > top - 0.4 else 0)] for a, b in face]
            + [[s * (inner), top - off], [s * inner, top - off - deep]]
            + [[s * (a - off - deep), b - (off + deep if b > top - 0.4 else 0)] for a, b in face[::-1]]
        )
        out.append(
            dict(
                pts=[
                    [s * (wide[0][0] + 1), zfoot],
                    [s * (wide[0][0] + 1), top + 1],
                    [s * (g_in), top + 1],
                    [s * (g_in), top - 0.35],
                ]
                + [[s * (a - 0.35), b - (0.35 if b > top - 0.4 else 0)] for a, b in face[::-1]],
                d=groove,
                cut=True,
            )
        )
        out.append(dict(pts=[[round(a, 3), round(b, 3)] for a, b in ring(0.12, y_in, 0.4)], d=line, colour=colour))
    return out


PW = [[10.05, 0.94], [10.05, 3.42], [9.915, 9.15], [9.8, 10.4], [9.55, 10.99]]
PN = (
    [[8.74, 0.94], [8.74, 3.42], [8.45, 3.66]]
    + ellipse(7.99, 3.76, 3.25, 8.33)
    + [[3.19, 9.16], [2.95, 10.0], [2.3, 10.68], [1.175, 10.99]]
)
CAPB = "#1a1a1b"
P.part(
    "cap_pitch",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.10, "TOP", "across the slot", 0.1),
            d=drw(17.48, "TOP", "along the slot", 0.1),
            h=drw(10.99, "FR", "top above the cover", 0.15),
            color=CAPB,
            line=True,
            line_color="#eceded",
        )
    ),
    dims=dict(
        foot_above_cover=drw(0.94, "FR", "lower edge", 0.1),
        ridge_d=drw(6.5, "TOP", "ridge between the two hollow flanks", 0.2),
        flank_starts_at=drw(3.76, "FR", "height of the lip", 0.15),
        top_w=drw(19.10, "FR", "top edge", 0.1),
        line_w=drw(1.0, "TOP", "white line", 0.1),
        line_len=drw(4.7, "TOP", "white line on the top, at both ends", 0.1),
        groove_w=drw(1.98, "TOP", "groove", 0.1),
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the top cover",
        solids=[dict(pts=both_sides(PW), d=20, within=dict(pts=both_sides(PN), d=30, turn=90), round=0.3)]
        + blades(PW, 9.55 - 4.7, 9.55 - 5.2, 3.6, 1.98, 1.0),
    ),
    material="hard plastic",
    colour=CAPB,
    finish="satin black with a soft shine on the hollow flanks",
    detail=[
        "Saddle shape: a narrow ridge across the slot and a hollow flank on both sides for the finger.",
        "A groove with a white line at both ends of the ridge, also down the end faces; the middle of the ridge is plain.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.5, "TOP", "first to last line of the scale", 0.5)),
    mount="pushed on the lever of the slide pot (spare part VRS10310013)",
    refs=[
        drawn("TOP", "plan with grooves and lines"),
        drawn("FR", "seen from the front"),
        ("B_PITCH", "left cap close, from the right", [200, 250, 1100, 1000]),
        ("T_CAP", "right cap from the front, close"),
        ("B_JOG", "left cap", [600, 780, 760, 910]),
        ("JOGPIC", "maker's close picture"),
        ("POT_PI", "the slide pot"),
    ],
    build=[
        "Pull the hollow side outline 20.1 mm wide and cut it with the front outline.",
        "Round all edges by 0.3 mm.",
        "Cut the two grooves and lay the white lines in.",
    ],
    unknown=["fit on the lever"],
)
CW = [[10.05, 1.76], [10.05, 2.6], [9.80, 15.7], [9.65, 16.5], [9.30, 17.06]]
CN = [[4.525, 1.76], [4.50, 2.6], [3.20, 15.0], [2.90, 16.2], [2.20, 16.85], [1.10, 17.06]]
P.part(
    "cap_mixer",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.10, "TOP", "across the slot", 0.1),
            d=drw(9.05, "TOP", "along the slot", 0.1),
            h=drw(17.06, "FR", "top above the cover", 0.15),
            color=CAPB,
            line=True,
            line_color="#eceded",
        )
    ),
    dims=dict(
        foot_above_cover=drw(1.76, "FR", "lower edge; 1.87 on the crossfader", 0.2),
        own_h=drw(15.3, "FR", "cap alone", 0.2),
        top_d=drw(2.2, "FR", "flat part of the top", 0.3),
        line_w=drw(1.0, "TOP", "white line", 0.1),
        line_len=drw(4.2, "TOP", "white line on the top, at both ends", 0.1),
        groove_w=drw(2.0, "TOP", "groove", 0.1),
        neck_d=drw(4.02, "FR", "neck below the cap", 0.2),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the top cover",
        solids=[dict(pts=both_sides(CW), d=20, within=dict(pts=both_sides(CN), d=30, turn=90), round=0.3)]
        + blades(CW, 9.30 - 4.2, 9.30 - 4.7, 2.6, 2.0, 1.0),
    ),
    material="hard plastic",
    colour=CAPB,
    finish="satin black",
    detail=[
        "Tall wedge with flat leaning sides and a rounded top.",
        "A groove with a white line at both ends of the top; the lines run down both end faces.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(45.2, "TOP", "first to last line of the scale", 0.3)),
    mount="pushed on the metal lever of the slide pot (spare part VRS50304524)",
    refs=[
        drawn("TOP", "plan with grooves and lines"),
        drawn("FR", "seen from the front"),
        ("B_FADER", "five of them close"),
        ("B_PRE", "from the front, low"),
        ("D_MIX", "from the front, high"),
        ("POT_CH", "the slide pot with its lever"),
    ],
    build=[
        "Pull the side outline 20.1 mm wide and cut it with the front outline.",
        "Round all edges by 0.3 mm.",
        "Cut the grooves, lay the white lines in.",
    ],
    unknown=["fit on the lever"],
)
FW = [[8.645, 1.34], [8.645, 2.2], [8.45, 11.2], [8.3, 11.9], [8.0, 12.40]]
FN = [[4.17, 1.34], [4.15, 2.2], [3.57, 9.95], [3.3, 11.2], [2.4, 12.1], [0.95, 12.40]]
P.part(
    "cap_fx",
    "FX MIX fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(17.29, "TOP", "across the slot", 0.1),
            d=drw(8.34, "TOP", "along the slot", 0.1),
            h=drw(12.40, "FR", "top above the panel", 0.15),
            color=CAPB,
            line=True,
            line_color="#eceded",
        )
    ),
    dims=dict(
        foot_above_cover=drw(1.34, "FR", "lower edge", 0.2),
        line_w=drw(1.0, "TOP", "white line", 0.1),
        line_len=drw(3.3, "TOP", "white line on the top, at both ends", 0.1),
        groove_w=drw(1.78, "TOP", "groove", 0.1),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the panel",
        solids=[dict(pts=both_sides(FW), d=20, within=dict(pts=both_sides(FN), d=30, turn=90), round=0.3)]
        + blades(FW, 8.0 - 3.3, 8.0 - 3.7, 2.2, 1.78, 1.0),
    ),
    material="hard plastic",
    colour=CAPB,
    finish="satin black",
    detail=["Smaller, lower copy of the channel fader cap."],
    motion=dict(kind="slide", axis="y", travel_mm=drw(30.3, "TOP", "MAX line to MIN line", 0.2)),
    mount="pushed on the metal lever of a short slide pot",
    refs=[
        drawn("TOP", "plan with grooves and lines"),
        drawn("FR", "seen from the front"),
        ("B_FXB", "right cap close"),
        ("D_FX", "right cap from the front"),
        ("B_JOG", "left cap", [990, 60, 1080, 150]),
    ],
    build=["Same steps as the channel fader cap."],
    unknown=["fit on the lever"],
)


# ---- what lies in the slots: dust lips. The slot ends were laid over B_RANGE, B_FADER, HERO and ANGLE: they sit on the edges within 0.2 mm
def lips(w, d, gap):
    """two strips of black fleece with a slit between them, just below the face"""
    s = (w + 1.2 - gap) / 2
    return [
        dict(box=[round(s, 3), d + 1.2, 0.6], at=[k * round((gap + s) / 2, 3), 0, 0.4], colour="#141415") for k in (-1, 1)
    ] + [dict(box=[w + 1.2, d + 1.2, 0.3], at=[0, 0, 0], colour="#060606")]


for _id, _nm, _w, _d, _what, _refs in (
    (
        "slot_pitch",
        "Dust lips under the pitch slot",
        2.52,
        110.54,
        "pitch fader",
        [
            drawn("TOP", "slot: both edges and the front end"),
            ("B_RANGE", "rear end of the right slot, very close: dark fleece in it", crop("B_RANGE", 581.4, 162, H, 12)),
            ("HERO", "both slots", crop("HERO", 21.6, 200, H, 60)),
        ],
    ),
    (
        "slot_mixer",
        "Dust lips under a channel fader slot and the crossfader slot",
        3.42,
        56.28,
        "channel faders and crossfader",
        [
            drawn("TOP", "slots: edges and front ends; whole crossfader slot"),
            (
                "B_FADER",
                "two channel slots and the crossfader slot, close: fleece with bright specks",
                crop("B_FADER", 321.6, 219, H, 14),
            ),
            ("ANGLE", "all five slots", crop("ANGLE", 301.5, 262, H, 70)),
        ],
    ),
    (
        "slot_fx",
        "Dust lips under an FX MIX slot",
        2.01,
        37.58,
        "FX MIX faders",
        [
            drawn("TOP", "slots: edges and front ends"),
            ("B_FXB", "right slot from the front"),
            ("HERO", "both slots", crop("HERO", 202, 66, H, 26)),
        ],
    ),
):
    P.part(
        _id,
        _nm,
        "fader_slot",
        dict(
            w=drw(_w, "TOP", "slot in the panel", 0.1),
            d=drw(
                _d,
                "TOP",
                "slot in the panel; its rear end is hidden under the cap in the drawing and was read on the photographs",
                0.4,
            ),
            h=est(1.0, "thin fleece on a carrier; thickness not visible", 0.5),
        ),
        dims=dict(
            slit=est(0.4, "the lips close round the lever", 0.3),
            below_face=photo(0.8, "B_FADER", "fleece lies a little below the face", 0.5),
        ),
        look=dict(type="slot"),
        profile=dict(kind="solids", c="drw", src="TOP", tol=0.3, base="lower side of the lips", solids=lips(_w, _d, 0.4)),
        material="black fleece or felt",
        colour="#141415",
        finish="matt, a few bright fibres",
        detail=[f"Closes the slot of the {_what}: from above only black fleece and a dark slit is visible, no board."],
        refs=_refs,
        build=["Two strips with a narrow slit under the slot."],
        unknown=["how the lips are held"],
    )
PITCHX, CHX = (21.61, 581.39), ((3, 241.20), (1, 281.40), (2, 321.60), (4, 361.80))
for s, x in zip(("left", "right"), PITCHX):
    P.place(
        "slot_pitch",
        f"slot_pitch_{s}",
        drw(x, "TOP", "slot", 0.1),
        photo(214.07, "B_RANGE", "middle between both ends", 0.3),
        H - 1.5 - 1.0,
        parent="cover",
    )
for n, x in CHX:
    P.place(
        "slot_mixer",
        f"slot_channel_{n}",
        drw(x, "TOP", "slot", 0.1),
        photo(244.22, "B_FADER", "middle between both ends", 0.3),
        H - 1.5 - 1.0,
        parent="cover",
    )
P.place(
    "slot_mixer",
    "slot_crossfader",
    drw(301.50, "TOP", "slot", 0.1),
    drw(293.965, "TOP", "slot", 0.1),
    H - 1.5 - 1.0,
    rot=90,
    parent="cover",
)
for s, x in (("left", 202.005), ("right", 400.995)):
    P.place(
        "slot_fx",
        f"slot_fx_{s}",
        drw(x, "TOP", "slot", 0.1),
        photo(66.89, "HERO", "middle between both ends", 0.4),
        H - 1.5 - 1.0,
        parent="fx_panel",
    )

# --------------------------------------------------------------------------------------------------------------------- 3f. jog wheel
JOGX, JOGY = (
    ("left", drw(122.108, "TOP", "circles of the jog", 0.05)),
    ("right", drw(480.892, "TOP", "circles of the jog", 0.05)),
), drw(175.878, "TOP", "circles of the jog", 0.05)
P.part(
    "jog_collar",
    "Gloss black collar round a jog wheel",
    "bezel",
    dict(dia=drw(161.74, "TOP", "outer edge", 0.1), h=drw(1.71, "FR", "side view above the top face", 0.15)),
    dims=dict(
        opening_dia=drw(163.01, "TOP", "hole in the cover", 0.1),
        top_outer_dia=drw(157.99, "TOP", "end of the slope", 0.1),
        hole_dia=drw(156.06, "TOP", "inner edge", 0.1),
        rim_h=drw(0.30, "FR", "upright edge below the slope", 0.1),
    ),
    look=dict(type="ring"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the top cover",
        solids=[dict(rz=[[80.87, -2.0], [80.87, 0.30], [78.995, 1.71], [78.03, 1.71], [78.03, -2.0], [80.87, -2.0]])],
    ),
    material="gloss plastic",
    colour="#0f1011",
    finish="mirror gloss black",
    detail=[
        "Stands still. Upright edge 0.3 mm, then a slope up to a narrow flat ring; the silver wheel turns inside it with a gap of 1.2 mm.",
        "A thin black gap of 0.6 mm runs between the collar and the cover.",
    ],
    refs=[
        drawn("TOP", "four circles: hole, outer edge, end of the slope, inner edge"),
        drawn("FR", "side view"),
        ("B_RANGE", "collar of the right jog very close", crop("B_RANGE", 553, 140, H, 16)),
        ("B_PITCH", "collar of the left jog from the side", crop("B_PITCH", 47, 205, H, 16)),
        ("ANGLE", "both collars"),
        ("JOGPIC", "maker's close picture"),
    ],
    build=["Turn the outline.", "Mirror gloss black."],
    unknown=["depth below the cover", "how it is fixed"],
)
_c, _s = 7.78 / 13.711, 11.29 / 13.711  # the cone of the rim: 7.78 in for 11.29 up
_mid, _dep = 10.42, 0.78  # middle of a groove along the cone, depth square to it
_gr, _gz = 76.84 - _c * _mid - _s * _dep, 2.86 + _s * _mid - _c * _dep
_grooves = [
    dict(
        inset=[[0.44, 0], [0.16, 0.30], [0.03, 0.62], [0.0, 0.78], [-0.45, 1.10], [-0.45, 4.0]],
        w=4.58,
        d=14.55,
        r=2.28,
        cut=True,
        at=[round(_gr * sin(rad(11.25 * k)), 3), round(-_gr * cos(rad(11.25 * k)), 3), round(_gz, 3)],
        axis=[round(_s * sin(rad(11.25 * k)), 5), round(-_s * cos(rad(11.25 * k)), 5), round(_c, 5)],
    )
    for k in range(32)
]
P.part(
    "jog_rim",
    "Silver rim of a jog wheel",
    "jog",
    dict(dia=drw(153.68, "TOP", "widest circle", 0.1), h=drw(14.55, "FR", "highest edge above the top face", 0.15)),
    dims=dict(
        top_outer_dia=drw(136.56, "FR", "end of the rounded top edge", 0.2),
        hole_dia=drw(132.76, "TOP", "inner edge of the flat ring", 0.1),
        cone_foot_h=drw(2.86, "FR", "lower end of the cone above the top face", 0.15),
        cone_top_dia=drw(138.12, "FR", "upper end of the cone", 0.2),
        cone_top_h=drw(14.15, "FR", "upper end of the cone above the top face", 0.15),
        cone_from_upright_deg=drw(34.6, "FR", "slope of the side", 0.5),
        grooves=drw(32, "TOP", "one every 11.25 degrees, the first at 12 o'clock", 0),
        groove_w=drw(4.58, "TOP", "at the mouth", 0.1),
        groove_floor_w=drw(3.70, "TOP", "floor", 0.1),
        groove_depth=drw(0.78, "FR", "square to the side: the top edge steps in from r 68.28 to r 67.33", 0.15),
        groove_end_r=drw(74.9, "TOP", "round lower end", 0.2),
        groove_edge_r=drw(0.45, "TOP", "rounded edges", 0.1),
    ),
    look=dict(type="jog_wheel", top_dia=128.34, color="#d5d6d5", plate_color="#dedddb", ring_color=RIM, finish="silver"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the top cover",
        solids=[
            dict(
                rz=[
                    [66.38, -2.0],
                    [76.84, -2.0],
                    [76.84, 2.86],
                    [69.06, 14.15],
                    [68.86, 14.36],
                    [68.6, 14.50],
                    [68.28, 14.55],
                    [66.38, 14.55],
                    [66.38, -2.0],
                ]
            )
        ]
        + _grooves,
    ),
    material="metal or metal-coated plastic (est)",
    colour="#d5d6d5",
    finish="satin silver with a very fine glitter, like painted metal",
    detail=[
        "A cone that leans 34.6 degrees inward, with a flat ring on top.",
        "32 shallow grooves are cut into the cone (they are not ribs: on two close pictures the outline steps inward at each of them). They are open at the top and end round 2 mm above the foot of the cone.",
        "It turns together with the plate.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True),
    mount="turns on a bearing in the middle; 3600 ticks a turn (maker's data)",
    refs=[
        drawn("TOP", "circles and the 32 grooves"),
        drawn("FR", "side view: cone, grooves, top edge"),
        ("B_PITCH", "side of the left rim, close", crop("B_PITCH", 52, 200, H + 6, 22)),
        ("B_RANGE", "side of the right rim, very close", crop("B_RANGE", 545, 140, H + 6, 22)),
        ("B_JOG", "whole left wheel", [900, 330, 1560, 860]),
        ("ANGLE", "both wheels, lit"),
        ("HERO", "both wheels"),
        ("JOGPIC", "maker's close picture"),
        ("D_JOGS", "left wheel in the dark"),
    ],
    build=[
        "Turn the cone.",
        "Cut 32 grooves 0.78 mm deep with a flat floor and one round end.",
        "Round the edges of the grooves by 0.45 mm.",
    ],
    unknown=["material under the silver", "weight"],
)
P.part(
    "jog_light",
    "Frosted light ring of a jog wheel",
    "ring",
    dict(dia=drw(132.76, "TOP", "outer edge", 0.1), h=drw(1.0, "FR", "from the flat ring of the rim to the plate", 0.2)),
    dims=dict(hole_dia=drw(128.34, "TOP", "inner edge", 0.1), slope_ends_at_dia=drw(130.02, "FR", "upper end of the slope", 0.2)),
    look=dict(type="ring"),
    light=dict(colour=LWHITE, where="whole ring; cold white on the production unit, red on the maker's early pictures"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="flat ring of the rim",
        solids=[dict(rz=[[66.36, -1.0], [66.36, 0.15], [65.01, 1.0], [64.19, 1.0], [64.19, -1.0], [66.36, -1.0]])],
    ),
    material="clear frosted plastic",
    colour=RIM,
    finish="satin, blue-grey when it is off",
    detail=["A narrow sloped ring between the silver rim and the metal plate."],
    refs=[
        drawn("TOP", "two circles"),
        drawn("FR", "slope at the top of the wheel"),
        ("B_PITCH", "ring off, blue-grey", crop("B_PITCH", 60, 200, H + 15, 14)),
        ("ANGLE", "ring of both wheels"),
        ("D_JOGS", "ring lit in the dark"),
    ],
    build=["Turn the outline."],
    unknown=["number of lamps under it"],
)
P.part(
    "jog_plate",
    "Spun metal plate of a jog wheel",
    "plate",
    dict(dia=drw(128.34, "TOP", "edge of the plate", 0.1), h=est(1.5, "metal disc; its edge is not visible", 0.5)),
    dims=dict(
        top_above_cover=drw(15.55, "FR", "flat top of the wheel", 0.2),
        sign_dia=drw(39.20, "TOP", "printed 45 adapter sign", 0.1),
        sign_dot_dia=drw(6.38, "TOP", "dot in its middle", 0.1),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="lower side of the plate",
        solids=[dict(cyl=[128.34, 1.5], bevel=0.1, metal=True, colour="#dedddb")],
    ),
    material="aluminium",
    colour="#dedddb",
    finish="turned in fine circles: bright cones of light run out from the middle",
    detail=[
        "Flat, level with the light ring. It feels the touch of the hand.",
        "A black 45 rpm adapter sign is printed in the middle.",
    ],
    refs=[
        drawn("TOP", "edge of the plate, sign"),
        ("B_JOG", "left plate with its light cones", [960, 330, 1500, 700]),
        ("B_ALL", "both plates"),
        ("ANGLE", "both plates"),
        ("ORTHO", "from straight above"),
    ],
    build=["Flat disc.", "Give it a circular brushed surface that reflects in cones.", "Print the sign."],
    unknown=["thickness"],
)
for s, x in JOGX:
    P.place("jog_collar", f"jog_collar_{s}", x, JOGY, H, parent="cover")
    P.place("jog_light", f"jog_light_{s}", x, JOGY, drw(64.30, "FR", "flat ring of the rim", 0.15), parent=f"deck_{s}.jog")
    P.place(
        "jog_plate", f"jog_plate_{s}", x, JOGY, drw(65.30 - 1.5, "FR", "top at 65.30 above the desk", 0.2), parent=f"deck_{s}.jog"
    )

# ------------------------------------------------------------------------------------------------------------------------- 3g. lamps
CLEAR, REDOFF = "#8f8a88", "#7d2b2b"  # lamps when they are off, read on B_EQ
P.part(
    "level_meter",
    "Level meter",
    "led",
    dict(w=drw(4.52, "TOP", "opening", 0.1), d=drw(67.74, "TOP", "opening", 0.1), h=est(0.8, "bar in the opening", 0.4)),
    dims=dict(
        opening_w=drw(4.52, "TOP", "opening", 0.1),
        opening_d=drw(67.74, "TOP", "opening", 0.1),
        opening_corner_r=drw(0.2, "TOP", "opening", 0.1),
        windows=drw(11, "TOP", "lamps", 0),
        window_w=drw(2.01, "TOP", "lamp", 0.1),
        window_d=drw(4.92, "TOP", "lamp", 0.1),
        pitch=drw(6.03, "TOP", "from lamp to lamp", 0.02),
        first_window_y=drw(113.85, "TOP", "middle of the rear lamp", 0.1),
        below_cover=photo(0.8, "B_EQ", "bar lies below the cover", 0.4),
    ),
    look=dict(type="led_meter", segments=11, colors=["#ffffff", "#ffffff"] + ["#ff2f3a"] * 9),
    light=dict(colour=LRED, where="nine red lamps from the player's side; the two rear ones are clear and light white (est)"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="lower side of the bar",
        solids=[dict(box=[4.52, 67.74, 0.6], r=0.2, at=[0, 0, 0], colour="#2f2c2b")]
        + [
            dict(box=[2.01, 4.92, 0.5], r=0.31, at=[0, round(-30.15 + 6.03 * i, 3), 0.25], colour=CLEAR if i < 2 else REDOFF)
            for i in range(11)
        ],
    ),
    material="grey plastic bar with clear and red windows",
    colour="#2f2c2b",
    finish="satin; the windows are dull when they are off",
    detail=["11 lamps in each of the two meters, 6.03 mm apart: nine red ones, then two clear ones at the rear end."],
    refs=[
        drawn("TOP", "opening and 11 windows"),
        ("B_EQ", "rear half of both meters, off", crop("B_EQ", 301.5, 122, H, 20)),
        ("ANGLE", "two lamps of each meter lit red", crop("ANGLE", 301.5, 160, H, 30)),
        ("HERO", "both meters, off", crop("HERO", 301.5, 144, H, 40)),
        ("D_MIX", "lit"),
        ("FLAT", "maker's early picture, lit"),
    ],
    build=["Grey bar in the opening, 0.8 mm below the cover.", "Let 11 windows into it."],
    unknown=["colour of the two rear lamps when they are lit"],
)
P.part(
    "beat_lamp",
    "Beat lamp of the centre panel",
    "led",
    dict(w=drw(4.92, "TOP", "window", 0.1), d=drw(1.76, "TOP", "window", 0.1), h=est(0.1, "flush with the panel", 0.2)),
    dims=dict(
        opening_w=drw(4.92, "TOP", "window", 0.1),
        opening_d=drw(1.76, "TOP", "window", 0.1),
        pitch=drw(6.03, "TOP", "from lamp to lamp", 0.02),
    ),
    look=dict(type="lamp", color="#5b6270"),
    light=dict(colour=LRED, where="whole window; colour when lit not seen on a production unit (est)"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="face of the panel",
        solids=[dict(box=[4.90, 1.74, 1.0], r=0.15, at=[0, 0, -0.95], colour="#5b6270")],
    ),
    material="clear plastic window",
    colour="#5b6270",
    finish="satin, dark blue-grey when off",
    detail=["Eleven in a row under the LOAD keys, in the lower edge of the silver field."],
    refs=[
        drawn("TOP", "11 windows"),
        ("B_NAV", "all of them, off", crop("B_NAV", 301.5, 75.1, H, 36)),
        ("B_FXM", "the row at an angle"),
        ("HERO", "the row", crop("HERO", 301.5, 75.1, H, 36)),
    ],
    build=["Let the window into the panel, flush."],
    unknown=["colour when lit"],
)
P.part(
    "fx_ring_lamp",
    "Lamp of the ring round an FX PARAMETER knob",
    "led",
    dict(w=drw(1.26, "TOP", "window", 0.1), d=drw(3.02, "TOP", "window", 0.1), h=est(0.1, "flush with the panel", 0.2)),
    dims=dict(
        ring_r=drw(11.56, "TOP", "middle of the windows from the middle of the knob", 0.05),
        step_deg=drw(25.7, "TOP", "from lamp to lamp", 0.2),
    ),
    look=dict(type="lamp", color="#3b3d42"),
    light=dict(colour=LRED, where="whole window"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="face of the panel",
        solids=[dict(box=[1.25, 3.02, 1.0], r=0.1, at=[0, 0, -0.95], colour="#3b3d42")],
    ),
    material="window in the black print of the panel",
    colour="#3b3d42",
    finish="gloss like the panel, nearly invisible when off",
    detail=["Eleven round each knob, from 128.6 degrees left to 128.6 degrees right of 12 o'clock."],
    refs=[
        drawn("TOP", "11 windows round each knob"),
        ("D_FX", "one of them lit"),
        ("B_FXB", "ring off"),
        ("ANGLE", "rings of both knobs"),
    ],
    build=["Eleven windows on a circle, each one pointing to the middle."],
    unknown=["number of steps between two lamps"],
)
P.part(
    "usb_lamp",
    "USB lamp",
    "led",
    dict(dia=drw(2.41, "TOP", "round window", 0.1), h=est(0.1, "flush with the panel", 0.2)),
    look=dict(type="lamp", color="#dfe3e8"),
    light=dict(colour=LWHITE, where="whole window"),
    dims=dict(opening_dia=drw(2.41, "TOP", "window", 0.1)),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="face of the panel",
        solids=[dict(cyl=[2.39, 1.0], at=[0, 0, -0.95], colour="#dfe3e8")],
    ),
    material="clear plastic window",
    colour="#dfe3e8",
    finish="satin white",
    detail=["Small round window under the word USB, between the send keys."],
    refs=[drawn("TOP", "round window"), ("B_NAV", "off: white dot", crop("B_NAV", 301.55, 86.8, H, 8)), ("B_FXM", "lit")],
    build=["Let it into the panel, flush."],
    unknown=["colour when lit is read from one picture"],
)
P.part(
    "zero_lamp",
    "Lamp at 0 % of a pitch fader",
    "lens",
    dict(
        w=drw(5.13, "TOP", "lens", 0.1),
        d=drw(2.10, "TOP", "lens", 0.1),
        h=photo(0.3, "B_PITCH", "stands a little out of the cover", 0.3),
    ),
    dims=dict(
        opening_w=drw(5.62, "TOP", "opening", 0.1),
        opening_d=drw(2.59, "TOP", "opening", 0.1),
        corner_r=photo(0.35, "B_PITCH", "corners seen from above", 0.15),
    ),
    look=dict(type="lamp", color="#7d7477"),
    light=dict(colour=LWHITE, where="whole lens, when the fader stands at 0 %"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+B_PITCH",
        tol=0.3,
        base="face of the cover",
        solids=[dict(box=[5.13, 2.10, 2.3], r=0.35, bevel=0.1, at=[0, 0, -2.0], colour="#7d7477")],
    ),
    material="clear frosted plastic",
    colour="#7d7477",
    finish="satin, grey when off",
    detail=["Continues the thick white line of the scale; the figure 0% stands beside it."],
    refs=[
        drawn("TOP", "opening and lens"),
        ("B_PITCH", "left lens very close, off", crop("B_PITCH", 37.94, 214.07, H, 9)),
        ("ANGLE", "left lens lit white", crop("ANGLE", 37.94, 214.07, H, 12)),
    ],
    build=["Small block with rounded corners in an opening that is 0.25 mm wider on every side."],
)
P.part(
    "arrow_lamp",
    "Arrow lamp of a pitch fader",
    "lens",
    dict(
        w=drw(5.05, "TOP", "lens", 0.1),
        d=drw(4.38, "TOP", "lens", 0.1),
        h=photo(0.3, "B_PITCH", "stands a little out of the cover", 0.3),
    ),
    dims=dict(
        opening_side=drw(5.92, "TOP", "side of the triangular opening", 0.1),
        opening_height=drw(5.14, "TOP", "height of the triangular opening", 0.1),
    ),
    look=dict(type="lamp", color="#74797c"),
    light=dict(colour=LRED, where="whole lens: shows which way the fader has to go"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="face of the cover; the point of the triangle is at the rear",
        solids=[
            dict(xy=[[-2.96, 2.51], [2.96, 2.51], [0, -2.63]], h=0.12, at=[0, 0, -0.1], colour="#050505"),
            dict(xy=[[-2.525, 2.19], [2.525, 2.19], [0, -2.19]], h=2.3, at=[0, 0, -2.0], colour="#74797c"),
        ],
    ),
    material="clear frosted plastic",
    colour="#74797c",
    finish="satin, blue-grey when off",
    detail=["Two for each pitch fader: one points to the rear, one to the player."],
    refs=[
        drawn("TOP", "openings and lenses"),
        ("B_PITCH", "rear lens off, front lens lit red", crop("B_PITCH", 37.94, 214.07, H, 16)),
        ("HERO", "both lenses of the left deck, off", crop("HERO", 37.94, 214.07, H, 20)),
    ],
    build=["Triangle in a triangular opening that is 0.25 mm wider on every side."],
)

# --------------------------------------------------------------------------------------------------------------- 3h. switches and sockets
ALU = "#c9c7c3"


def tip(dia, h, x=0.0, y=0.0, foot=-1.4, edge=0.15):
    return [dict(rz=[[dia / 2, foot], [dia / 2, h - edge], [dia / 2 - edge, h], [0, h]], at=[x, y, 0], colour=ALU, metal=True)]


def fleece(w, d):
    r = min(w, d) / 2
    return [dict(box=[w, d, 0.3], r=round(r - 0.02, 3), at=[0, 0, -1.5], colour="#1b1b1c")]


SWD = [
    "The tip is a turned aluminium cylinder with a turned end that shines in two bright cones.",
    "Black fleece closes the slot round it.",
]
P.part(
    "switch_top",
    "Slide switch PC / LINE",
    "switch",
    dict(
        w=drw(10.55, "TOP", "slot", 0.1),
        d=drw(6.53, "TOP", "slot", 0.1),
        h=photo(3.6, "B_EQ", "end of the tip, met by two solved pictures (B_EQ and B_FADER); the drawing shows 1.5", 0.4),
    ),
    dims=dict(
        opening_w=drw(10.55, "TOP", "slot", 0.1),
        opening_d=drw(6.53, "TOP", "slot", 0.1),
        opening_corner_r=drw(3.26, "TOP", "slot ends are round", 0.05),
        tip_dia=drw(5.26, "TOP", "tip", 0.1),
        tip_from_middle=drw(1.6, "TOP", "tip stands at PC", 0.2),
    ),
    look=dict(type="switch", style="slide", cap_color=ALU),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+B_EQ",
        tol=0.3,
        base="face of the cover",
        solids=fleece(10.55, 6.53) + tip(5.26, 3.6, -1.6),
    ),
    material="aluminium tip on a small slide switch",
    colour=ALU,
    finish="turned aluminium",
    detail=SWD + ["Two positions, left PC, right LINE."],
    motion=dict(kind="slide", axis="x", travel_mm=est(3.2, "from one end of the slot to the other", 0.8)),
    refs=[
        drawn("TOP", "slot and tip"),
        ("B_EQ", "switches of channels 1 and 3, close", crop("B_EQ", 289, 200, H, 12)),
        ("B_FADER", "switches of channels 1 and 2, close", crop("B_FADER", 329, 200, H, 12)),
        ("ANGLE", "all four"),
    ],
    build=["Round-ended slot with black fleece in it.", "Aluminium cylinder with a 0.15 mm broken edge."],
    unknown=["travel"],
)
P.part(
    "switch_start",
    "Slide switch FADER START",
    "switch",
    dict(
        w=drw(7.54, "FR", "slot", 0.1),
        hgt=drw(10.05, "FR", "slot", 0.1),
        protrude=photo(4.4, "B_CURVE", "end of the tip, laid over the solved picture; the drawing shows 2.9", 0.5),
    ),
    dims=dict(
        tip_dia=drw(6.03, "FR", "tip", 0.1),
        tip_from_middle=drw(1.2, "FR", "drawn above the middle (ON); the photographs show it lower", 0.1),
    ),
    look=dict(type="switch", style="slide", cap_color=ALU),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+B_CURVE",
        tol=0.4,
        base="face of the front panel; own y runs down the wall",
        solids=fleece(7.54, 10.05) + tip(6.03, 4.4, 0, 1.0),
    ),
    material="aluminium tip on a small slide switch",
    colour=ALU,
    finish="turned aluminium",
    detail=SWD + ["Upright slot: ON at the top, OFF at the bottom. The tip is drawn here at OFF, as on the photographs."],
    motion=dict(kind="slide", axis="z", travel_mm=est(2.4, "from one end of the slot to the other", 0.6)),
    refs=[
        drawn("FR", "slot and tip"),
        drawn("TOP", "tip from above"),
        ("B_CURVE", "both, close", crop("B_CURVE", 128, 313, 21.8, 26)),
        ("FRONT", "both from the front", [330, 590, 520, 660]),
    ],
    build=["Round-ended upright slot with black fleece in it.", "Aluminium cylinder with a 0.15 mm broken edge."],
    unknown=["travel"],
)
P.part(
    "switch_slide",
    "Slide switch of the front and rear panel",
    "switch",
    dict(
        w=drw(11.56, "FR", "slot", 0.1),
        hgt=drw(7.54, "FR", "slot", 0.1),
        protrude=drw(2.92, "TOP", "end of the tip in front of the panel; B_PRE and B_IN give 2.2 to 2.9", 0.4),
    ),
    dims=dict(
        tip_dia=drw(6.03, "FR", "tip", 0.1),
        tip_from_middle=drw(1.95, "FR", "tip stands at the left end", 0.1),
        tip_edge=drw(0.5, "TOP", "bevel of the drawing; the photographs show about 0.2", 0.3),
    ),
    look=dict(type="switch", style="slide", cap_color=ALU),
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+TOP",
        tol=0.3,
        base="face of the panel",
        solids=fleece(11.56, 7.54) + tip(6.03, 2.92, -1.95, 0, edge=0.2),
    ),
    material="aluminium tip on a small slide switch",
    colour=ALU,
    finish="turned aluminium",
    detail=SWD
    + [
        "Nine of them: four with the three positions L, I, R (which side of the crossfader a channel belongs to), SPLIT CUE, and four on the rear."
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(3.9, "from one end of the slot to the other", 0.6)),
    refs=[
        drawn("FR", "slots and tips of the front"),
        drawn("RE", "slots and tips of the rear"),
        drawn("TOP", "tips from above"),
        ("B_PRE", "SPLIT CUE, close"),
        ("B_CURVE", "switches of channels 3 and 1, close"),
        ("B_IN", "two rear switches, close"),
        ("REAR", "all four of the rear"),
    ],
    build=["Round-ended slot with black fleece in it.", "Aluminium cylinder."],
    unknown=["travel"],
)
# the sign in the drawing: a bar and an open ring, both with round ends. Own x to the player's left as you look at the rear, own y down
_pr, _pw, _pc, _pa = (
    3.64,
    1.13,
    0.08,
    38.0,
)  # ring: middle radius, line width, middle below the middle of the key, half of the gap in degrees
_ring = [[_pr * sin(rad(t)) + 0, _pc - _pr * cos(rad(t))] for t in range(int(_pa), 361 - int(_pa), 6)]


def ribbon(L, w):
    """a line with round ends as a closed outline"""
    n = len(L)
    nor = []
    for i in range(n):
        p, q = L[max(0, i - 1)], L[min(n - 1, i + 1)]
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        nor.append((-(q[1] - p[1]) / d, (q[0] - p[0]) / d))
    one, two = [[a + u * w / 2, b + v * w / 2] for (a, b), (u, v) in zip(L, nor)], [
        [a - u * w / 2, b - v * w / 2] for (a, b), (u, v) in zip(L, nor)
    ]

    def end(c, start):
        a0 = math.atan2(start[1] - c[1], start[0] - c[0])
        return [[c[0] + w / 2 * cos(a0 - rad(30 * k)), c[1] + w / 2 * sin(a0 - rad(30 * k))] for k in range(1, 6)]

    return one + end(L[-1], one[-1]) + two[::-1] + end(L[0], two[0])


POWER_SIGN = [ribbon(_ring, _pw), ribbon([[0, -4.54], [0, 0.0]], 1.25)]
P.part(
    "power_key",
    "Power key",
    "button",
    dict(dia=drw(17.81, "RE", "outer ring", 0.1), h=drw(1.17, "TOP", "stands out of the rear panel", 0.1)),
    dims=dict(
        opening_dia=drw(18.09, "RE", "hole in the panel", 0.1),
        cap_dia=drw(15.12, "RE", "pressed part", 0.1),
        cap_gap=drw(0.13, "RE", "between cap and ring", 0.05),
        cap_top_dia=drw(14.37, "RE", "end of the rounded edge", 0.1),
        edge_r=drw(0.6, "TOP", "rounded edge of the ring", 0.1),
        sign_w=drw(8.55, "RE", "power sign", 0.1),
        sign_h=drw(7.77, "RE", "power sign", 0.1),
    ),
    look=dict(type="button", style="power", cap_color="#17191b"),
    light=dict(colour="#7fe9ff", where="ring and power sign, cold blue-white (B_BACK)"),
    profile=dict(
        kind="solids",
        c="drw",
        src="RE+TOP",
        tol=0.2,
        base="face of the rear panel",
        solids=[
            dict(
                rz=[[8.905, -3.0], [8.905, 0.57], [8.73, 0.99], [8.255, 1.17], [7.69, 1.17], [7.69, -3.0], [8.905, -3.0]],
                colour="#22262a",
            ),
            dict(rz=[[7.56, -3.0], [7.56, 0.85], [7.185, 1.17], [0, 1.17]], colour="#17191b"),
        ]
        + [
            dict(xy=[[round(a, 3), round(b, 3)] for a, b in L], h=0.03, at=[0, 0, 1.16], colour="#e4f6fb", glow=1.5)
            for L in POWER_SIGN
        ],
    ),
    material="plastic, light shines through the sign",
    colour="#17191b",
    finish="satin black",
    detail=["Round key in a fixed ring, both stand 1.2 mm out of the panel.", "The power sign lights cold blue-white."],
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "usual push switch", 1.0)),
    refs=[
        drawn("RE", "rings and sign"),
        drawn("TOP", "from above: how far it stands out"),
        ("B_BACK", "lit, from behind"),
        ("REAR", "straight from behind", [100, 600, 180, 680]),
        ("QS4", "close, beside the cable"),
    ],
    build=["Ring and key with rounded edges.", "Let the power sign glow."],
    unknown=["travel"],
)
P.part(
    "dc_socket",
    "12 V DC socket",
    "socket",
    dict(
        w=drw(9.05, "RE", "outside of the body", 0.1),
        hgt=drw(11.06, "RE", "outside of the body", 0.1),
        protrude=drw(0.5, "TOP", "stands out of the rear panel", 0.1),
    ),
    dims=dict(
        opening_w=drw(9.65, "RE", "hole in the panel", 0.1),
        hole_dia=drw(6.33, "RE", "round hole for the plug", 0.1),
        pin_dia=drw(2.21, "RE", "pin", 0.1),
        hole_above_middle=drw(1.0, "RE", "the hole stands 1 mm above the middle of the body", 0.1),
    ),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        c="drw",
        src="RE+TOP",
        tol=0.2,
        base="face of the rear panel; own y runs down the wall",
        solids=[
            dict(inset=[[0, -9.0], [0, 0.0], [0.15, 0.36], [0.5, 0.5]], w=9.05, d=11.06, r=0.5, colour="#121213"),
            dict(cyl=[6.33, 10], at=[0, -1.0, -8.0], cut=True),
            dict(cyl=[2.21, 8.0], at=[0, -1.0, -8.5], colour="#b9b6b0", metal=True),
        ],
    ),
    material="black plastic, steel pin",
    colour="#121213",
    finish="satin",
    detail=["Barrel socket, centre plus."],
    refs=[
        drawn("RE", "body, hole and pin"),
        drawn("TOP", "from above"),
        ("REAR", "straight from behind", [160, 600, 230, 680]),
        ("QS4", "with the plug, close"),
    ],
    build=["Black block with a round hole and a pin."],
    unknown=["diameter of the plug is not in the manual"],
)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(
        w=drw(12.11, "RE", "outside of the body", 0.1),
        hgt=drw(10.85, "RE", "outside of the body", 0.1),
        protrude=drw(0.5, "TOP", "stands out of the rear panel", 0.1),
    ),
    dims=dict(
        opening_w=drw(12.71, "RE", "hole in the panel", 0.1),
        mouth_w=drw(9.30, "RE", "mouth", 0.1),
        mouth_h=drw(8.69, "RE", "mouth", 0.1),
        mouth_corner_r=drw(1.09, "RE", "upper corners of the mouth", 0.2),
        tongue_w=drw(5.93, "RE", "tongue", 0.1),
        tongue_h=drw(3.72, "RE", "tongue", 0.1),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    profile=dict(
        kind="solids",
        c="drw",
        src="RE+TOP",
        tol=0.2,
        base="face of the rear panel; own y runs down the wall",
        solids=[
            dict(inset=[[0, -9.0], [0, 0.0], [0.15, 0.36], [0.5, 0.5]], w=12.11, d=10.85, r=0.6, colour="#c4c2bd", metal=True),
            dict(
                xy=[[-4.65, 4.345], [4.65, 4.345], [4.65, -2.8], [3.1, -4.345], [-3.1, -4.345], [-4.65, -2.8]],
                h=10,
                at=[0, 0, -8.0],
                cut=True,
            ),
            dict(box=[5.93, 3.72, 7.5], at=[0, 0, -8.5], colour="#e6e4df"),
        ],
    ),
    material="steel shell, white plastic tongue",
    colour="#c4c2bd",
    finish="bright metal",
    detail=["Usual square USB socket; the two bevelled corners are at the top."],
    refs=[
        drawn("RE", "body, mouth and tongue"),
        drawn("TOP", "from above"),
        ("REAR", "straight from behind", [200, 600, 280, 680]),
        ("QS4", "with the plug, close"),
        ("B_BACK", "from behind"),
    ],
    build=["Metal shell, mouth with two bevelled corners, tongue."],
)
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(
        dia=drw(16.18, "RE", "round body", 0.1),
        protrude=est(0.1, "flush with the panel: nothing stands out in the drawing from above", 0.4),
    ),
    dims=dict(
        opening_dia=drw(17.09, "RE", "hole in the panel", 0.1),
        pin_dia=drw(2.41, "RE", "pins", 0.1),
        pin_r=drw(4.52, "RE", "pins from the middle", 0.1),
        wall=est(1.0, "metal tube of an XLR plug fits inside", 0.3),
        depth=est(14, "usual depth of a male XLR socket", 3),
    ),
    look=dict(type="socket", style="xlr_m"),
    profile=dict(
        kind="solids",
        c="drw",
        src="RE",
        tol=0.3,
        base="face of the rear panel; own y runs down the wall",
        solids=[dict(rz=[[8.09, -14.0], [8.09, 0.1], [7.1, 0.1], [7.1, -13.0], [0, -13.0]], colour="#101011")]
        + [
            dict(rz=[[1.2, -13.5], [1.2, -2.3], [0.9, -1.7], [0, -1.5]], at=[a, b, 0], colour="#d9d2be", metal=True)
            for a, b in ((0, -4.52), (0, 4.52), (4.52, 0))
        ],
    ),
    material="black plastic, three metal pins",
    colour="#101011",
    finish="satin",
    detail=[
        "Round, with three pins; the third pin points to the player's right as you look at the rear.",
        "Held by two cross-recess screws, left and right of it.",
    ],
    refs=[
        drawn("RE", "hole, body and pins"),
        ("REAR", "both, straight from behind", [290, 590, 520, 690]),
        ("XLRPIC", "maker's close picture"),
        ("QS4", "one of them, close"),
        ("B_BACK", "from behind"),
        ("D_REAR", "from the side"),
    ],
    build=["Black cup 14 mm deep with three pins."],
    unknown=["depth"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=drw(8.34, "RE", "gold ring", 0.1), protrude=drw(8.04, "TOP", "stands out of the rear panel", 0.1)),
    dims=dict(
        opening_dia=drw(8.8, "RE", "hole in the panel", 0.5),
        collar_dia=drw(9.55, "RE", "dark ring round the foot", 0.1),
        insert_dia=drw(6.33, "RE", "coloured insert", 0.1),
        hole_dia=drw(4.02, "RE", "hole", 0.1),
        edge_r=drw(1.0, "TOP", "rounded front edge", 0.1),
    ),
    look=dict(type="socket", style="rca"),
    profile=dict(
        kind="solids",
        c="drw",
        src="RE+TOP",
        tol=0.2,
        base="face of the rear panel",
        solids=[
            dict(
                rz=[[4.17, -1.5], [4.17, 7.04], [3.88, 7.75], [3.17, 8.04], [3.165, 7.6], [3.165, -1.0], [4.17, -1.5]],
                colour="#c9a557",
                metal=True,
            ),
            dict(rz=[[3.16, -1.0], [3.16, 7.7], [2.01, 7.7], [2.01, 1.0], [0, 1.0]], colour="#d8263a"),
        ],
    ),
    material="gold-plated ring, plastic insert",
    colour="#c9a557",
    finish="polished gold; insert red for R and white for L",
    detail=["Twelve of them. The insert is red for the right and white for the left channel; both kinds have the same shape."],
    refs=[
        drawn("RE", "rings"),
        drawn("TOP", "from above: how far they stand out"),
        ("B_IN", "four of them close: gold, red and white"),
        ("REAR", "all twelve"),
        ("XLRPIC", "maker's close picture"),
        ("D_REAR", "from the side"),
    ],
    build=["Gold tube with rounded front edge.", "Insert in red or white with a 4 mm hole."],
)
_rcaw = json.loads(json.dumps(plain(P.parts["rca"]["profile"])))
_rcaw["solids"][1]["colour"] = "#efefec"
P.part(
    "rca_white",
    "RCA socket, left channel (white)",
    "socket",
    P.parts["rca"]["size"],
    dims=P.parts["rca"]["dims"],
    look=dict(type="socket", style="rca", insert="white"),
    profile=_rcaw,
    material="gold-plated ring, plastic insert",
    colour="#c9a557",
    finish="polished gold, white insert",
    same_as="rca",
    detail=["Same socket as the red one with a white insert."],
    refs=[drawn("RE", "rings"), ("B_IN", "white sockets close"), ("REAR", "all six")],
    build=["Same shape as the red one."],
)
P.parts["rca"]["name"], P.parts["rca"]["look"]["insert"] = "RCA socket, right channel (red)", "red"


def hexnut(across, h, z, chamfer=0.4):
    """hexagon with its upper and lower corners turned off"""
    r = across / 2 / cos(rad(30))
    return dict(
        xy=hexa(across, 30),
        h=h,
        at=[0, 0, z],
        within=dict(
            rz=[
                [0, z - 0.01],
                [r - chamfer, z - 0.01],
                [r, z + chamfer * 0.6],
                [r, z + h - chamfer * 0.6],
                [r - chamfer, z + h + 0.01],
                [0, z + h + 0.01],
            ]
        ),
    )


P.part(
    "jack_635",
    "6.35 mm jack socket with its nut",
    "socket",
    dict(
        dia=drw(15.83, "TOP", "toothed ring under the nut", 0.1),
        protrude=drw(8.39, "TOP", "end of the tube in front of the panel", 0.1),
    ),
    dims=dict(
        tube_dia=drw(11.17, "TOP", "threaded tube", 0.1),
        tube_end_dia=drw(9.66, "TOP", "end of the bevel", 0.1),
        hole_dia=drw(6.53, "FR", "hole", 0.1),
        nut_across_corners=drw(15.09, "TOP", "hexagon nut", 0.1),
        nut_h=drw(2.0, "TOP", "hexagon nut", 0.1),
        ring_h=drw(1.0, "TOP", "toothed ring", 0.1),
        notches=photo(8, "B_PRE", "notches in the edge of the ring: five are visible on half of it", 2),
    ),
    look=dict(type="socket", style="jack_635"),
    standard="jack-6.35mm-panel",
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+FR",
        tol=0.2,
        base="face of the panel",
        solids=[
            dict(rz=[[5.585, -8.0], [5.585, 7.64], [4.83, 8.39], [3.265, 8.39], [3.265, -7.0], [0, -7.0]], colour="#1a1a1b"),
            dict(rz=[[5.6, 0.0], [7.915, 0.25], [7.915, 1.25], [5.6, 1.25], [5.6, 0.0]], colour="#1c1c1d"),
        ]
        + [
            dict(
                box=[2.4, 1.2, 1.0],
                at=[round(7.9 * sin(rad(45 * k + 22.5)), 3), round(-7.9 * cos(rad(45 * k + 22.5)), 3), 0.4],
                turn=45 * k + 22.5,
                cut=True,
            )
            for k in range(8)
        ]
        + [dict(hexnut(13.07, 2.0, 1.25), colour="#1f1f20")],
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "Plastic tube with a plastic nut; the nut sits on a ring with notches in its edge.",
        "The same piece three times: headphones at the front, both microphones at the rear.",
    ],
    refs=[
        drawn("FR", "headphone socket from the front"),
        drawn("RE", "microphone sockets from behind"),
        drawn("TOP", "from above: ring, nut, tube"),
        ("B_PRE", "headphone socket close", crop("B_PRE", 429.6, 313, 21.9, 12)),
        ("B_IN", "microphone socket close", crop("B_IN", 191.96, 1.5, 19.85, 12)),
        ("D_PHONES", "headphone corner"),
    ],
    build=["Tube with a bevelled end and a 6.5 mm hole.", "Hexagon nut on a notched ring."],
    unknown=["exact shape of the ring under the nut"],
)
P.part(
    "jack_35",
    "3.5 mm jack socket",
    "socket",
    dict(dia=drw(7.33, "FR", "ring", 0.1), protrude=drw(0.50, "TOP", "stands out of the front panel", 0.1)),
    dims=dict(
        hole_dia=drw(3.62, "FR", "hole", 0.1),
        top_dia=drw(6.63, "TOP", "end of the rounded edge", 0.1),
        wall_dia=drw(7.04, "TOP", "width seen from above", 0.1),
    ),
    look=dict(type="socket", style="jack_35"),
    standard="jack-3.5mm-panel",
    profile=dict(
        kind="solids",
        c="drw",
        src="FR+TOP",
        tol=0.2,
        base="face of the front panel",
        solids=[
            dict(
                rz=[[3.55, -5.0], [3.55, 0.30], [3.32, 0.50], [2.2, 0.50], [1.81, 0.30], [1.81, -4.5], [0, -4.5]],
                colour="#161617",
            )
        ],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin black",
    detail=["Small round ring, nearly flush; no nut."],
    refs=[
        drawn("FR", "ring and hole"),
        drawn("TOP", "from above"),
        ("B_PRE", "close", crop("B_PRE", 452.75, 313, 21.9, 8)),
        ("D_PHONES", "headphone corner"),
    ],
    build=["Ring with a rounded edge and a 3.6 mm hole."],
)
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=drw(8.03, "RE", "knurled head", 0.1), protrude=drw(12.01, "TOP", "end of the head behind the panel", 0.1)),
    dims=dict(
        head_h=drw(4.02, "TOP", "knurled head", 0.1),
        slot_or_hole_dia=drw(3.0, "RE", "circle in the middle of the head", 0.1),
        collar_dia=drw(7.04, "TOP", "below the head", 0.1),
        washer_dia=drw(6.84, "TOP", "two flat washers 0.5 thick", 0.1),
        nut_across=drw(5.53, "TOP", "hexagon nut seen from above", 0.1),
        star_washer_dia=drw(7.5, "TOP", "toothed washer on the panel", 0.2),
        screw_dia=est(3.0, "circle in the middle of the head is the end of the screw", 0.4),
    ),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP+RE",
        tol=0.2,
        base="face of the rear panel",
        solids=[
            dict(cyl=[3.0, 12.9], at=[0, 0, -1.0], colour="#bdbbb5", metal=True),
            dict(
                rz=[[3.0, 0.0], [3.76, 0.1], [3.76, 0.35], [3.0, 1.0], [1.5, 1.0], [1.5, 0.0], [3.0, 0.0]],
                colour="#b5b3ad",
                metal=True,
            ),
            dict(hexnut(5.53, 1.95, 1.0, 0.3), colour="#c5c3bd", metal=True),
            dict(cyl=[6.84, 0.51], at=[0, 0, 3.42], colour="#c5c3bd", metal=True),
            dict(cyl=[6.84, 0.51], at=[0, 0, 4.22], colour="#c5c3bd", metal=True),
            dict(cyl=[6.55, 1.2], at=[0, 0, 4.78], colour="#b5b3ad", metal=True),
            dict(cyl=[7.04, 1.21], at=[0, 0, 5.98], colour="#c5c3bd", metal=True),
            dict(cyl=[6.03, 0.85], at=[0, 0, 7.17], colour="#c5c3bd", metal=True),
            dict(cyl=[7.8, 4.02], at=[0, 0, 7.99], bevel=0.2, colour="#cfcdc8", metal=True),
        ]
        + [
            dict(
                box=[0.42, 0.35, 3.7],
                at=[round(3.95 * sin(rad(9 * k)), 3), round(-3.95 * cos(rad(9 * k)), 3), 8.15],
                turn=9 * k,
                colour="#cfcdc8",
                metal=True,
            )
            for k in range(40)
        ],
    ),
    material="nickel-plated steel",
    colour="#cfcdc8",
    finish="bright metal, head with fine straight knurling",
    detail=["Screw with a toothed washer, a hexagon nut, two flat washers, a spring washer and a knurled thumb nut."],
    refs=[
        drawn("TOP", "from above: every washer"),
        drawn("RE", "head from behind"),
        ("B_IN", "close", crop("B_IN", 171.6, 1.5, 19.85, 12)),
        ("REAR", "from behind"),
        ("D_REAR", "from the side"),
    ],
    build=["Stack the washers on a 3 mm screw.", "Head with 40 straight ribs (number est)."],
    unknown=["number of ribs of the knurling"],
)

# ------------------------------------------------------------------------------------------------------- 4. controls: where they stand
LEFT, RIGHT = "deck_left", "deck_right"
RX = {
    21.61: 581.39
}  # the round keys of the outer column stand mirrored, every other key of a deck in the same order from left to right
HOLE = dict(
    key_small=(18.29, 8.24),
    key_browse=(18.59, 8.54),
    key_transport=(27.84, 17.79),
    key_bend=(12.76, 8.74),
    key_round=(8.74, 8.74),
    key_cue=(8.74, 8.74),
    key_round_white=(8.74, 8.74),
    key_dome=(13.07, 13.07),
    key_fx=(14.87, 14.87),
    key_layer=(15.07, 15.07),
)


def low(mm):
    """a control whose foot lies lower (or higher) than the face of the cover"""
    return dict(z_base=round(float(H) + mm, 2), base_z=mm)


def put(part, id, x, y, section, name, **kw):
    """a key: its place is the middle of its opening in the drawing"""
    return P.put(part, id, pick(T, x, y, *HOLE[part]), section, name, **kw)


# short name for the photographed settings of the caps
for s, dx, jog, sec in (("left", 0.0, JOGX[0][1], LEFT), ("right", 463.24, JOGX[1][1], RIGHT)):
    deck, page = f"deck_{s}", "quick start guide p.6"
    P.put("jog_rim", f"{deck}.jog", (jog, JOGY), sec, "Jog wheel", manual_ref=page)
    # strip search
    sx = 64.3165 if s == "left" else 538.674
    P.put(
        "strip_pad",
        f"{deck}.strip",
        (drw(sx, "TOP", "window of the frame", 0.1), drw(29.135, "TOP", "window of the frame", 0.1)),
        sec,
        "Strip search",
        label="STRIP SEARCH",
        manual_ref=page,
        **low(-2.75),
    )
    put(
        "key_dome", f"{deck}.tap", (131.66, 471.31)[s == "right"], 23.72, sec, "TAP (tempo by hand)", label="TAP", manual_ref=page
    )
    # loop keys
    for i, (n, name, lab, more) in enumerate(
        (
            ("half", "Half the loop length", "1/2 X", {}),
            ("double", "Double the loop length", "2 X", {}),
            ("loop_on", "Loop on / off", "ON/OFF", {}),
            ("shift_left", "Move the loop to the left", None, dict(cap_icon="arrow_left", group_label="LOOP SHIFT")),
            ("shift_right", "Move the loop to the right", None, dict(cap_icon="arrow_right", group_label="LOOP SHIFT")),
        )
    ):
        put(
            "key_small",
            f"{deck}.{n}",
            21.61 + 24.12 * i + dx,
            60.81,
            sec,
            name,
            manual_ref=page,
            **({"label": lab} if lab else {}),
            **more,
        )
    for i, (n, name, lab, sub) in enumerate(
        (
            ("loop_mode", "Loop mode: manual or auto", "MODE", None),
            ("loop_in", "Loop in, or automatic loop of 1 beat", "IN", "1"),
            ("loop_out", "Loop out, or automatic loop of 2 beats", "OUT", "2"),
            ("loop_select", "Select a loop, or automatic loop of 4 beats", "SELECT", "4"),
            ("reloop", "Reloop, or automatic loop of 8 beats", "RELOOP", "8"),
        )
    ):
        put(
            "key_small",
            f"{deck}.{n}",
            21.61 + 24.12 * i + dx,
            80.40,
            sec,
            name,
            label=lab,
            manual_ref=page,
            **({"sublabel": sub} if sub else {}),
        )
    ox = 21.61 if s == "left" else 581.39
    put(
        "key_round", f"{deck}.reverse", ox, 98.99, sec, "Reverse (with BLEEP)", label="REVERSE", sublabel="BLEEP", manual_ref=page
    )
    put("key_round", f"{deck}.master_tempo", ox, 118.59, sec, "Master tempo (key lock)", label="MASTER TEMPO", manual_ref=page)
    put("key_round", f"{deck}.range", ox, 138.19, sec, "Pitch range", label="RANGE", manual_ref=page)
    put(
        "key_dome",
        f"{deck}.scratch",
        (49.25, 553.75)[s == "right"],
        112.06,
        sec,
        "Scratch: the plate of the jog wheel feels the hand",
        label="SCRATCH",
        manual_ref=page,
    )
    lx = (206.02, 396.98)[s == "right"]
    put(
        "key_layer",
        f"{deck}.layer",
        lx,
        112.06,
        sec,
        "Layer: deck 1 or 3" if s == "left" else "Layer: deck 2 or 4",
        label="LAYER",
        manual_ref=page,
    )
    put("key_round", f"{deck}.skip", (190.45, 412.57)[s == "right"], 244.72, sec, "Skip", label="SKIP", manual_ref=page)
    put(
        "key_round",
        f"{deck}.grid_set",
        (190.95, 397.97)[s == "right"],
        289.95,
        sec,
        "Beat grid: set",
        label="SET",
        sublabel="CLEAR",
        group_label="BEAT GRID",
        manual_ref=page,
    )
    put(
        "key_round",
        f"{deck}.grid_slip",
        (205.02, 412.05)[s == "right"],
        289.95,
        sec,
        "Beat grid: slip",
        label="SLIP",
        sublabel="ADJUST",
        group_label="BEAT GRID",
        manual_ref=page,
    )
    # hot cues, transport, bend
    hx = (61.81, 420.55)[s == "right"]
    for i in range(6):
        put(
            "key_small",
            f"{deck}." + ("cue_delete" if i == 0 else f"cue_{i}"),
            hx + 24.12 * i,
            268.34,
            sec,
            "Delete a hot cue" if i == 0 else f"Hot cue {i}",
            label="DELETE" if i == 0 else str(i),
            group_label="HOT CUE",
            manual_ref=page,
        )
    tx = (88.24, 446.98)[s == "right"]
    for i, (n, name, lab) in enumerate((("sync", "Sync", "SYNC"), ("cue", "Cue", "CUE"), ("play", "Play / pause", None))):
        put(
            "key_transport",
            f"{deck}.{n}",
            tx + 33.87 * i,
            289.95,
            sec,
            name,
            manual_ref=page,
            **({"label": lab} if lab else {"cap_icon": "play and pause: triangle and two bars", "light": "#dfe9ff"}),
        )
    bx = (12.71, 572.44)[s == "right"]
    for i, (n, name, ic) in enumerate(
        (("bend_minus", "Pitch bend: slower", "minus"), ("bend_plus", "Pitch bend: faster", "plus"))
    ):
        put("key_bend", f"{deck}.{n}", bx + 17.79 * i, 289.85, sec, name, cap_icon=ic, group_label="PITCH BEND", manual_ref=page)
    # pitch fader: the cap stands at 0 %, as on both pictures of the production unit
    px_ = (21.61, 581.36)[s == "right"]
    P.put(
        "cap_pitch",
        f"{deck}.pitch",
        (
            drw(px_, "TOP", "slot", 0.1),
            photo(214.07, "HERO", "at 0 %, as on HERO and ANGLE; the drawing shows it at y 163.8", 0.6),
        ),
        sec,
        "Pitch fader",
        label="0%",
        manual_ref=page,
        slot=dict(x=round(px_, 2), y0=158.80, y1=269.34, w=2.52),
        scale=dict(
            x0=round(px_ - 13.36, 2),
            x1=round(px_ + 13.52, 2),
            y0=163.97,
            y1=264.44,
            note="every line is given under panels_and_prints",
        ),
    )
    # lamps beside it
    zx = (37.94, 565.06)[s == "right"]
    P.put(
        "zero_lamp",
        f"{deck}.lamp_zero",
        (drw(zx, "TOP", "lens", 0.1), drw(214.07, "TOP", "lens", 0.1)),
        sec,
        "Lamp: pitch fader stands at 0 %",
    )
    P.put(
        "arrow_lamp",
        f"{deck}.lamp_up",
        (drw(zx, "TOP", "lens", 0.1), drw(203.815, "TOP", "lens", 0.1)),
        sec,
        "Arrow lamp to the rear",
    )
    P.put(
        "arrow_lamp",
        f"{deck}.lamp_down",
        (drw(zx, "TOP", "lens", 0.1), drw(224.315, "TOP", "lens", 0.1)),
        sec,
        "Arrow lamp to the player",
        rot_deg=180,
    )
    # effect unit
    u, fx_, kx, mx = ("a", "fx_a", 167.33, 202.005) if s == "left" else ("b", "fx_b", 435.67, 400.995)
    P.put(
        "knob_fx",
        f"{fx_}.parameter",
        (drw(kx, "TOP", "ring of lamps", 0.1), drw(30.15, "TOP", "ring of lamps", 0.1)),
        fx_,
        "FX PARAMETER",
        label="FX PARAMETER",
        manual_ref=page,
    )
    P.put(
        "knob_fx",
        f"{fx_}.select",
        (drw(kx, "TOP", "hole of the knob", 0.1), drw(66.83, "TOP", "hole of the knob", 0.1)),
        fx_,
        "FX SELECT",
        label="FX SELECT",
        manual_ref=page,
    )
    put(
        "key_fx",
        f"{fx_}.on",
        (201.99, 400.97)[s == "right"],
        30.15,
        fx_,
        f"FX {u.upper()} on / off",
        label=f"FX {u.upper()}",
        manual_ref=page,
    )
    P.put(
        "cap_fx",
        f"{fx_}.mix",
        (
            drw(mx, "TOP", "slot", 0.1),
            photo(66.87, "HERO", "about the middle on HERO and ANGLE; the drawing shows it at y 51.76", 1.5),
        ),
        fx_,
        "FX MIX",
        label="FX MIX",
        manual_ref=page,
        slot=dict(x=mx, y0=48.10, y1=85.68, w=2.01),
        scale=dict(
            x0=round(mx - 11.1, 2), x1=round(mx + 11.1, 2), y0=51.90, y1=82.10, note="every line is given under panels_and_prints"
        ),
    )
    for k in range(11):
        a = 25.714 * (k - 5)
        P.put(
            "fx_ring_lamp",
            f"{fx_}.ring_{k + 1}",
            (
                drw(round(kx + 11.56 * sin(rad(a)), 3), "TOP", "window", 0.1),
                drw(round(30.15 - 11.56 * cos(rad(a)), 3), "TOP", "window", 0.1),
            ),
            fx_,
            f"Ring lamp {k + 1} of 11",
            rot_deg=round(a, 1),
        )
# browser
page = "quick start guide p.6"
for n, x, y, name, lab, sub in (
    ("back", 277.4, 28.3, "Browser: back", "BACK", "+TRACK#"),
    ("fwd", 325.6, 28.3, "Browser: forward", "FWD", "+ALBUM"),
    ("crates", 277.4, 46.9, "Browser: crates", "CRATES", "+SONG"),
    ("prepare", 301.5, 46.9, "Browser: prepare window", "PREPARE", "+ARTIST"),
    ("files", 325.6, 46.9, "Browser: files", "FILES", "+BPM"),
    ("load_a", 277.4, 65.8, "Load to deck A", "LOAD A", None),
    ("load_prepare", 301.5, 65.8, "Load to the prepare window", "LOAD PREPARE", None),
    ("load_b", 325.6, 65.8, "Load to deck B", "LOAD B", None),
):
    put("key_browse", f"browser.{n}", x, y, "browser", name, label=lab, manual_ref=page, **({"sublabel": sub} if sub else {}))
P.put(
    "knob_scroll",
    "browser.scroll",
    pick(T, 301.5, 24.62, 21.11, tol=2.5),
    "browser",
    "Scroll knob: turn through the list, press to choose",
    manual_ref=page,
)
put("key_round", "browser.view", 241.17, 57.79, "browser", "View", label="VIEW", manual_ref=page)
for i in range(11):
    P.put(
        "beat_lamp",
        f"browser.beat_{i + 1}",
        (drw(round(271.41 + 6.03 * i, 2), "TOP", "window", 0.1), drw(75.12, "TOP", "window", 0.1)),
        "browser",
        f"Beat lamp {i + 1} of 11",
    )
P.put(
    "usb_lamp",
    "browser.usb",
    (drw(301.55, "TOP", "window", 0.1), drw(86.80, "TOP", "window", 0.1)),
    "browser",
    "USB lamp",
    label="USB",
)
# mixer
for n, x, name, lab in (("booth", 241.2, "Booth / zone level", "BOOTH/ZONE"), ("master", 361.8, "Master level", "MASTER")):
    P.put("knob_channel", f"mixer.{n}", pick(T, x, 26.13, 14.87, tol=2.0), "mixer", name, label=lab, manual_ref=page)
for u, x in (("a", 354.77), ("b", 368.84)):
    put(
        "key_round_white",
        f"mixer.master_fx_{u}",
        x,
        47.24,
        "mixer",
        f"Send the master to effect {u.upper()}",
        label=u.upper(),
        group_label="FX",
        manual_ref=page,
    )
for n, x in CHX:
    c = f"mixer.ch{n}"
    for u, k in (("a", -7.04), ("b", 7.04)):
        put(
            "key_round_white",
            f"{c}_fx_{u}",
            x + k,
            86.43,
            "mixer",
            f"Channel {n}: send to effect {u.upper()}",
            label=u.upper(),
            group_label="FX",
            manual_ref=page,
        )
    for k, y, lab in (
        ("gain", 106.03, "GAIN"),
        ("treble", 131.2, "TREBLE"),
        ("middle", 156.3, "MIDDLE"),
        ("bass", 181.5, "BASS"),
    ):
        P.put(
            "knob_channel",
            f"{c}_{k}",
            pick(T, x, y, 14.87, tol=2.0),
            "mixer",
            f"Channel {n}: {lab.lower()}",
            label=lab,
            manual_ref=page,
        )
    put("key_cue", f"{c}_cue", x - 9.04, 200.0, "mixer", f"Channel {n}: headphones", manual_ref=page)
    P.put(
        "switch_top",
        f"{c}_source",
        pick(T, x + 9.05, 200.0, 10.55, 6.53),
        "mixer",
        f"Channel {n}: PC or LINE/{'MIC' if n in (3, 4) else 'PHONO'}",
        label="PC",
        sublabel="LINE",
        manual_ref=page,
    )
    P.put(
        "cap_mixer",
        f"{c}_fader",
        (
            drw(x, "TOP", "slot", 0.1),
            photo(242.7, "HERO", "where the caps stand on HERO and ANGLE; the drawing shows them at y 221.6", 1.0),
        ),
        "mixer",
        f"Channel {n}: fader",
        label=str(n),
        manual_ref=page,
        slot=dict(x=x, y0=216.08, y1=272.36, w=3.42),
        scale=dict(
            x0=round(x - 12.8, 2), x1=round(x + 12.35, 2), y0=221.8, y1=266.95, note="every line is given under panels_and_prints"
        ),
    )
P.put(
    "cap_mixer",
    "mixer.crossfader",
    (
        photo(299.5, "HERO", "where the cap stands on HERO and ANGLE; the drawing shows it at x 278.9", 0.6),
        drw(293.965, "TOP", "slot", 0.1),
    ),
    "mixer",
    "Crossfader",
    type="crossfader",
    rot_deg=90,
    manual_ref=page,
    cap=dict(
        w=drw(9.05, "TOP", "along the slot", 0.1),
        d=drw(20.10, "TOP", "across the slot", 0.1),
        h=drw(17.06, "FR", "top above the cover", 0.15),
        color=CAPB,
        line=True,
        line_color="#eceded",
    ),
    slot=dict(y=293.965, x0=273.36, x1=329.64, w=3.41),
    scale=dict(y0=282.96, y1=305.18, x0=278.6, x1=323.9, note="three lines, given under panels_and_prints"),
)
for n, x in (("left", 296.48), ("right", 306.53)):
    P.put(
        "level_meter",
        f"mixer.meter_{n}",
        (drw(x, "TOP", "opening", 0.1), drw(144.0, "TOP", "opening", 0.1)),
        "mixer",
        f"Master level meter, {n}",
        label="MASTER",
        **low(-1.6),
        leds=dict(
            count=11,
            pitch=6.03,
            y0=113.85,
            columns=[x],
            w=2.01,
            d=4.92,
            shape="rect",
            colors=["#ffffff"] * 2 + ["#ff2f3a"] * 9,
            note="lamp 1 is the rear one; the colour of the two rear lamps when lit is an estimate",
        ),
    )
# front
page = "quick start guide p.5"
for n, x in FSW:
    P.put(
        "switch_start",
        f"front.fader_start_{n}",
        (drw(x, "FR", "slot", 0.1), drw(21.81, "FR", "slot", 0.1)),
        "front",
        f"Fader start, {n}",
        face="front",
        label="FADER START",
        group_label=n.upper(),
        manual_ref=page,
    )
for n, x in ASG:
    P.put(
        "switch_slide",
        f"front.assign_{n}",
        (drw(x, "FR", "slot", 0.1), drw(20.35, "FR", "slot", 0.1)),
        "front",
        f"Crossfader side of channel {n}: left, off, right",
        face="front",
        label=str(n),
        manual_ref=page,
    )
P.put(
    "switch_slide",
    "front.split_cue",
    (drw(376.88, "FR", "slot", 0.1), drw(20.35, "FR", "slot", 0.1)),
    "front",
    "Split cue: cue left, programme right",
    face="front",
    label="SPLIT CUE",
    manual_ref=page,
)
for n, x, name in FKN:
    P.put(
        "knob_front",
        f"front.{n}",
        (drw(x, "FR", "hole", 0.1), drw(21.82, "FR", "hole", 0.1)),
        "front",
        name,
        face="front",
        label=n.upper(),
        protrude=drw(14.98, "TOP", "edge of the top in front of the panel", 0.15),
        manual_ref=page,
    )
P.put(
    "jack_635",
    "front.phones_635",
    (drw(429.64, "FR", "hole", 0.1), drw(21.86, "FR", "hole", 0.1)),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    group_label="HEADPHONES",
    manual_ref=page,
)
P.put(
    "jack_35",
    "front.phones_35",
    (drw(452.75, "FR", "hole", 0.1), drw(21.86, "FR", "hole", 0.1)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    group_label="HEADPHONES",
    manual_ref=page,
)
# rear
rz_ = lambda x, z, what="its outline": (drw(x, "RE", what, 0.1), drw(z, "RE", what, 0.1))
P.put(
    "power_key", "rear.power", rz_(578.88, 19.85), "rear", "Power", face="rear", label="POWER", cap_icon="power", manual_ref=page
)
P.put(
    "dc_socket",
    "rear.dc",
    rz_(562.80, 18.85),
    "rear",
    "Power input 12 V DC, 2 A",
    face="rear",
    label="12V DC, 2A",
    manual_ref=page,
)
P.put("usb_b", "rear.usb", rz_(546.72, 18.75), "rear", "USB to the computer", face="rear", label="USB", manual_ref=page)
for n, x in (("r", 519.08), ("l", 480.89)):
    P.put(
        "xlr_male",
        f"rear.master_xlr_{n}",
        rz_(x, 18.84),
        "rear",
        f"Master output, balanced, {'right' if n == 'r' else 'left'}",
        face="rear",
        label=n.upper(),
        group_label="BALANCED",
        manual_ref=page,
    )
for x, q, grp in RCA:
    P.put(
        "rca" if q == "R" else "rca_white",
        "rear."
        + {"MASTER": "master", "BOOTH/ZONE": "booth"}.get(grp, grp.lower().replace("channel ", "ch"))
        + f"_rca_{q.lower()}",
        rz_(x, 21.36),
        "rear",
        f"{grp.capitalize()}, {'right' if q == 'R' else 'left'}",
        face="rear",
        label=q,
        group_label=grp,
        manual_ref=page,
    )
for x, n, other in RSW:
    P.put(
        "switch_slide",
        f"rear.input_{n}",
        rz_(x, 18.34, "slot"),
        "rear",
        f"Channel {n}: LINE or {other}",
        face="rear",
        label="LINE",
        sublabel=other,
        manual_ref=page,
    )
for x, n in ((344.71, 4), (191.96, 3)):
    P.put(
        "jack_635", f"rear.mic_{n}", rz_(x, 19.85), "rear", f"Microphone, channel {n}", face="rear", label="MIC", manual_ref=page
    )
P.put(
    "ground_post",
    "rear.ground",
    rz_(171.60, 19.85),
    "rear",
    "Ground for turntables",
    face="rear",
    label="GROUND",
    manual_ref=page,
)

# -------------------------------------------------------------------------------------------------------------------- 5. printing
# Words, lines and signs: their boxes and outlines come from the maker's drawing; the drawing was laid over ANGLE, HERO, FRONT, REAR and MEDIA
# (work/words.json has the ink colour found on each picture). White is WHITE, the red words and lines are RED, the words on the silver field are dark.
PRINTS = {int(k): v for k, v in json.load(open(f"{RAW}/work/prints.json")).items()}
SIGNS = json.load(open(f"{RAW}/work/signs.json"))
DARK, LETTER, GREYL = (
    "#4e4d50",
    "#7b858d",
    "#8a8d92",
)  # ink on the silver field; letters of a dark key and of a white key when they are off
FONT = "narrow bold sans serif, capitals"


def thin(L, eps=0.02):
    q = [[round(float(a), 2), round(float(b), 2)] for a, b in simplify([tuple(p) for p in L], eps)]
    return q[:-1] if len(q) > 3 and q[0] == q[-1] else q


def keyhole(loops, eps=0.02):
    """an outline with holes as one closed line: every hole is joined to the outside by a cut without width"""
    L = sorted(
        (thin(q, eps) for q in loops if len(q) > 2),
        key=lambda q: -(max(p[0] for p in q) - min(p[0] for p in q)) * (max(p[1] for p in q) - min(p[1] for p in q)),
    )
    out = L[0]
    for q in L[1:]:
        i, j = min(((i, j) for i in range(len(out)) for j in range(len(q))), key=lambda t: math.dist(out[t[0]], q[t[1]]))
        out = out[: i + 1] + q[j:] + q[: j + 1] + out[i:]
    return out


def box_of(loops):
    X, Y = [p[0] for q in loops for p in q], [p[1] for q in loops for p in q]
    return [round(min(X), 2), round(min(Y), 2), round(max(X), 2), round(max(Y), 2)]


FACEKEY = {"top": "TOP", "front": "FR", "rear": "RE"}


def ink(i):
    """colour of a printed word or line of the top, by its place"""
    w = WORDS[i]
    x, y = (w["x0"] + w["x1"]) / 2, (w["y0"] + w["y1"]) / 2
    outer = 228 < x < 262 or 341 < x < 375  # channels 3 and 4
    if i in REDS or (outer and (i in MINMAX or i in THIN)):
        return RED
    return DARK if 223.2 < x < 379.9 and 12.2 < y < 78.0 else WHITE


REDS = {24, 25, 53, 54, 55, 138, 139, 302, 308, 342, 343, 344, 345}
MINMAX = {*range(149, 157), *range(172, 180), 201, 203, 204, 206, 207, 209, 210, 212, *range(219, 227)}
THIN = {*range(270, 274), *range(279, 283), *range(284, 292), *range(293, 301), *range(303, 307)}


def say(text, *ids, color=None, face=None, box=None, **kw):
    f = WORDS[ids[0]]["face"]
    P.text(text, box or word(*ids), FACEKEY[f], f, color=color or (ink(ids[0]) if f == "top" else WHITE), **kw)


def strokes(*ids, color=None, **kw):
    """straight printed bars: every loop of the drawing is one bar"""
    L, f = [q for i in ids for g in PRINTS[i] for q in g["loops"]], WORDS[ids[0]]["face"]
    wide = {}
    for q in L:
        x0, y0, x1, y1 = box_of([q])
        flat = x1 - x0 >= y1 - y0
        t = round(y1 - y0 if flat else x1 - x0, 2)
        k = next((v for v in wide if abs(v - t) < 0.06), t)
        wide.setdefault(k, []).append(
            [x0, round((y0 + y1) / 2, 3), x1, round((y0 + y1) / 2, 3)]
            if flat
            else [round((x0 + x1) / 2, 3), y0, round((x0 + x1) / 2, 3), y1]
        )
    for t, S in wide.items():
        S.sort(key=lambda s: (s[1], s[0]))
        r = [min(s[0] for s in S), min(s[1] for s in S), max(s[2] for s in S), max(s[3] for s in S)]
        r = [
            round(r[0] - (t / 2 if r[0] == r[2] else 0), 2),
            round(r[1] - (t / 2 if S[0][1] == S[0][3] else 0), 2),
            round(r[2] + (t / 2 if r[0] == r[2] else 0), 2),
            round(r[3] + (t / 2 if S[-1][1] == S[-1][3] else 0), 2),
        ]
        P.print(
            "printed_lines", r, FACEKEY[f], f, points=S, line_mm=t, color=color or (ink(ids[0]) if f == "top" else WHITE), **kw
        )


def bracket(i, legs, r=1.2, t=0.36, up=False, big=False, **kw):
    """a line with one or two bent ends. legs: L, R or LR; the line lies at the far side of the box, the legs come toward the words"""
    g = max((g for g in PRINTS[i]), key=lambda g: box_of(g["loops"])[2] - box_of(g["loops"])[0])
    x0, y0, x1, y1 = box_of(g["loops"])
    f = WORDS[i]["face"]
    line, foot = (y0 + t / 2, y1) if f == "top" else (y1 - t / 2, y0)
    s = 1 if f == "top" else -1
    pts = []
    if "L" in legs:
        pts += [[round(x0 + t / 2, 2), round(foot, 2)]] + [
            [round(x0 + t / 2 + r * (1 - cos(rad(a))), 2), round(line + s * r * (1 - sin(rad(a))), 2)] for a in (0, 30, 60, 90)
        ]
    else:
        pts += [[round(x0, 2), round(line, 2)]]
    if "R" in legs:
        pts += [
            [round(x1 - t / 2 - r * (1 - cos(rad(a))), 2), round(line + s * r * (1 - sin(rad(a))), 2)] for a in (90, 60, 30, 0)
        ] + [[round(x1 - t / 2, 2), round(foot, 2)]]
    else:
        pts += [[round(x1, 2), round(line, 2)]]
    P.print(
        "printed_path",
        [x0, y0, x1, y1],
        FACEKEY[f],
        f,
        points=pts,
        line_mm=t,
        corner_r=r,
        color=kw.pop("color", None) or (ink(i) if f == "top" else WHITE),
        **kw,
    )


def sign(what, i, color=None, **kw):
    """a printed sign with its true outline"""
    f = WORDS[i]["face"]
    P.print(
        "printed_icon",
        box_of([q for g in PRINTS[i] for q in g["loops"]]),
        FACEKEY[f],
        f,
        icon=what,
        outlines=[keyhole(g["loops"]) for g in PRINTS[i]],
        color=color or (ink(i) if f == "top" else WHITE),
        **kw,
    )


def ticked(text, i, **kw):
    """MIN or MAX: the word and the mark that leads to the knob"""
    G = [box_of(g["loops"]) + [g] for g in PRINTS[i]]
    k = min(G, key=lambda b: b[1])
    L = [b for b in G if b is not k]
    f, c = WORDS[i]["face"], ink(i)
    P.text(
        text,
        area(min(b[0] for b in L), min(b[1] for b in L), max(b[2] for b in L), max(b[3] for b in L), name=f"word {i}"),
        "TOP",
        f,
        color=c,
    )
    P.print(
        "printed_icon",
        k[:4],
        "TOP",
        f,
        icon=f"mark at the {text} end of the knob, {'thin' if text == 'MIN' else 'thick'}",
        outlines=[thin(k[4]["loops"][0])],
        color=c,
    )


# ---- top: words
P.print(
    "printed_box",
    [223.22, 12.16, 379.88, 78.02],
    "TOP",
    color=SILV,
    corner_r=5.56,
    note="silver field: metallic paint with fine glitter, printed on the gloss black panel",
)
for t, *ids in (
    ("STRIP SEARCH", 1, 2),
    ("STRIP SEARCH", 5, 6),
    ("BOOTH/ZONE", 23),
    ("+TRACK#", 24),
    ("+ALBUM", 25),
    ("MASTER", 26),
    ("VIEW", 28),
    ("LOOP CONTROL", 30, 31),
    ("FX PARAMETER", 32, 33),
    ("FX PARAMETER", 34, 35),
    ("LOOP CONTROL", 36, 37),
    ("VIEW", 39),
    ("+SONG", 53),
    ("+ARTIST", 54),
    ("+BPM", 55),
    ("FX", 56),
    ("MANUAL", 83),
    ("IN", 84),
    ("OUT", 85),
    ("SELECT", 86),
    ("RELOOP", 87),
    ("MANUAL", 88),
    ("IN", 89),
    ("OUT", 90),
    ("SELECT", 91),
    ("RELOOP", 92),
    ("FX SELECT", 93),
    ("FX SELECT", 94),
    ("AUTO LOOP", 109, 110),
    ("1", 111),
    ("2", 112),
    ("4", 113),
    ("8", 114),
    ("USB", 119),
    ("AUTO LOOP", 124, 125),
    ("1", 126),
    ("2", 127),
    ("4", 128),
    ("8", 129),
    ("FX MIX", 130, 131),
    ("FX MIX", 136, 137),
    ("BLEEP", 138),
    ("BLEEP", 139),
    ("REVERSE", 142),
    ("REVERSE", 143),
    ("MASTER", 168),
    ("MASTER", 169),
    ("TEMPO", 170),
    ("TEMPO", 171),
    ("RANGE", 184),
    ("RANGE", 193),
    ("DECK A", 185, 187),
    ("DECK B", 189, 191),
    ("−%", 198),
    ("−%", 199),
    ("+%", 311),
    ("+%", 332),
    ("0%", 264),
    ("0%", 265),
    ("MASTER", 218),
    ("SKIP", 278),
    ("SKIP", 283),
    ("SHIFT", 302),
    ("SHIFT", 308),
    ("HOT", 309),
    ("HOT", 310),
    ("CUE", 312),
    ("CUE", 324),
    ("PITCH BEND", 333, 334),
    ("PITCH BEND", 335, 336),
    ("CLEAR", 342),
    ("ADJUST", 343),
    ("CLEAR", 344),
    ("ADJUST", 345),
    ("SET", 346),
    ("SLIP", 347),
    ("SET", 348),
    ("SLIP", 349),
    ("BEAT GRID", 350, 351),
    ("BEAT GRID", 352, 353),
):
    say(t, *ids, font=FONT)
for ids, t in (
    (range(160, 164), "GAIN"),
    (range(180, 184), "TREBLE"),
    ((202, 205, 208, 211), "MIDDLE"),
    (range(228, 232), "BASS"),
    ((235, 237, 239, 241), "PC"),
    ((236, 238, 240, 242), "LINE"),
    ((248, 263), "MIC"),
    ((253, 258), "PHONO"),
):
    for i in ids:
        say(t, i, font=FONT)
for dx in (0.0, 463.24):  # the small LOOP SHIFT between the arrow keys stands in a gap of the bracket
    P.text("LOOP SHIFT", area(98.38 + dx, 51.79, 113.37 + dx, 54.16), "TOP", color=WHITE, font=FONT)
for x in (241.5, 281.7, 321.8, 361.95):  # not in the drawing, on every photograph of a production unit
    P.text(
        "FX",
        area(x - 1.45, 79.95, x + 1.45, 82.15, "B_NAV", 0.3, "photo", "FX between the send keys"),
        "B_NAV",
        color=WHITE,
        font=FONT,
        note="the manual drawing leaves this word out; read on the flattened picture B_NAV",
    )
# ---- top: marks, scales, lines
for i in (*range(149, 157), *range(172, 180), 201, 203, 204, 206, 207, 209, 210, 212, *range(219, 227)):
    ticked("MIN" if (WORDS[i]["x0"] - 232.0) % 40.2 < 6 else "MAX", i)
for i, t in ((18, "MIN"), (19, "MAX"), (20, "MIN"), (21, "MAX")):
    ticked(t, i)
for i in (51, 57):
    say("MAX", i, font=FONT)
for i in (101, 102):
    say("MIN", i, font=FONT)
for i in (*range(164, 168), *range(194, 198), *range(214, 218)):
    sign("mark at 12 o'clock of the knob in front of it", i, color=WHITE)
for i in (0, 4):
    sign("arrow to the left", i)
for i in (3, 7):
    sign("arrow to the right", i)
bracket(27, "L"), bracket(29, "R")
for i in (38, 50):
    bracket(i, "LR", t=0.53, r=1.2)
for x in (69.595, 532.84):
    P.print(
        "printed_line",
        [round(x - 0.265, 2), 49.79, round(x + 0.265, 2), 53.64],
        "TOP",
        points=[[x, 49.79], [x, 53.64]],
        line_mm=0.53,
        color=WHITE,
    )
strokes(58), strokes(59)
strokes(97, 98, 99, 100), strokes(105, 106, 107, 108), strokes(314, 315, 316, 317, 319), strokes(326, 327, 328, 329, 331)
strokes(140), strokes(141)
strokes(200), strokes(213)
for a, b, c in ((266, 274, 320), (267, 275, 321), (268, 276, 322), (269, 277, 323)):
    strokes(a, b, c, color=WHITE)
for k in range(4):
    strokes(270 + k, 279 + k, 284 + k, 288 + k, 293 + k, 297 + k, 303 + k)
strokes(339, color=WHITE, level=0.08, note="on the crossfader plate")
_fxs = [g for g in PRINTS[52] if len(g["loops"]) == 20][0]
PRINTS[1052], PRINTS[1053] = [dict(loops=[q for q in _fxs["loops"] if q[0][0] < 301])], [
    dict(loops=[q for q in _fxs["loops"] if q[0][0] > 301])
]
WORDS_ = dict(face="top", x0=190.9, x1=213.0, y0=51.5, y1=82.5)
for i, (a, b) in ((1052, (190.9, 213.0)), (1053, (389.9, 412.0))):
    WORDS.extend([None] * (i + 1 - len(WORDS)))
    WORDS[i] = dict(WORDS_, x0=a, x1=b)
    strokes(i, color=WHITE)
for i in (247, 251, 257, 262):
    strokes(i)
for i, n, c, d in ((244, 3, RED, 245), (249, 1, WHITE, 250), (254, 2, WHITE, 255), (259, 4, RED, 260)):
    q = word(i)
    P.print("printed_box", q.rect, "TOP", color=c, corner_r=1.0, note=f"field of channel {n}")
    say(str(n), d, color=WHITE if c == RED else "#1c1b1a", font=FONT)
# ---- top: signs on the jog plates, logo zones
for s, j in zip(("left", "right"), LEGENDS["jog"]):
    L = sorted(j["paths"], key=lambda q: -(max(p[0] for p in q) - min(p[0] for p in q)))
    P.print(
        "printed_icon",
        [round(j["x"] - 19.6, 2), round(j["y"] - 19.6, 2), round(j["x"] + 19.6, 2), round(j["y"] + 19.6, 2)],
        "TOP",
        icon="45 rpm record adapter with a dot in its middle",
        outlines=[keyhole(L, 0.03)],
        color="#17171a",
        level=15.57,
        note="printed on the metal plate; it turns with the wheel",
    )
    P.print(
        "printed_icon",
        [round(j["x"] - 3.19, 2), round(j["y"] - 3.19, 2), round(j["x"] + 3.19, 2), round(j["y"] + 3.19, 2)],
        "TOP",
        icon="dot in the middle of the sign",
        outlines=[circ(j["x"], j["y"], 6.38, 40)],
        color="#17171a",
        level=15.57,
    )
P.brand([211.7, 209.3, 221.4, 264.7], "TOP", "maker's name, turned: reads from the player to the rear, white")
P.brand(
    [214.0, 190.3, 221.5, 206.3],
    "TOP",
    "model name, turned: reads from the player to the rear, white, slanted letters 7.2 mm high",
)
P.brand([381.4, 190.7, 391.2, 246.1], "TOP", "maker's name, turned: reads from the rear to the player, white")
P.brand([381.3, 249.0, 388.8, 265.1], "TOP", "model name, turned: reads from the rear to the player, white")
P.brand([230.6, 66.6, 256.0, 74.0], "TOP", "software partner logo, dark on the silver field")
P.brand([347.5, 66.5, 370.1, 74.0], "TOP", "software partner logo, dark on the silver field, with a round sign")


# ---- the two hidden numbers of each LAYER plate
# ---- lettering of the keys: cut out of the printed field, so it shows the frosted plastic
def on_key(text, id, src="TOP", color=LETTER, **kw):
    c = next(q for q in P.items if q["id"] == id)
    P.text(text, legend(c["a"], c["b"]), src, color=color, on=id, font=FONT, **kw)


def sign_on(what, id, color=LETTER):
    c = next(q for q in P.items if q["id"] == id)
    q = min(LEGENDS["keys"], key=lambda q: math.hypot(q["x"] - float(c["a"]), q["y"] - float(c["b"])))
    P.print("printed_icon", q["box"], "TOP", icon=what, outlines=[thin(L) for L in SIGNS[q["id"]]], color=color, on=id)


for d in (LEFT, RIGHT):
    for n, t in (
        ("tap", "TAP"),
        ("half", "1/2 X"),
        ("double", "2 X"),
        ("loop_on", "ON/OFF"),
        ("loop_mode", "MODE"),
        ("scratch", "SCRATCH"),
        ("cue_delete", "DELETE"),
        ("cue_1", "1"),
        ("cue_2", "2"),
        ("cue_3", "3"),
        ("cue_4", "4"),
        ("cue_5", "5"),
        ("sync", "SYNC"),
        ("cue", "CUE"),
    ):
        on_key(t, f"{d}.{n}")
    on_key("LAYER", f"{d}.layer", color=GREYL)
    for n, t in (
        ("shift_left", "arrow to the left"),
        ("shift_right", "arrow to the right"),
        ("loop_in", "bar"),
        ("loop_out", "bar"),
        ("loop_select", "bar"),
        ("reloop", "bar"),
        ("play", "play / pause"),
        ("bend_minus", "minus"),
        ("bend_plus", "plus"),
    ):
        sign_on(t, f"{d}.{n}")
for u in "ab":
    on_key(f"FX {u.upper()}", f"fx_{u}.on", color=GREYL)
    on_key(u.upper(), f"mixer.master_fx_{u}", color=GREYL)
    for n, _ in CHX:
        on_key(u.upper(), f"mixer.ch{n}_fx_{u}", color=GREYL)
for n, _ in CHX:
    sign_on("headphones", f"mixer.ch{n}_cue")
for n, t in (
    ("back", "BACK"),
    ("fwd", "FWD"),
    ("crates", "CRATES"),
    ("prepare", "PREPARE"),
    ("files", "FILES"),
    ("load_a", "LOAD A"),
    ("load_b", "LOAD B"),
):
    on_key(t, f"browser.{n}")
P.text("LOAD", area(298.4, 63.51, 304.8, 65.55), "TOP", color=LETTER, on="browser.load_prepare", font=FONT)
P.text("PREPARE", area(296.14, 66.35, 307.07, 68.36), "TOP", color=LETTER, on="browser.load_prepare", font=FONT)

# ---- front
_g = lambda i: [box_of(g["loops"]) for g in PRINTS[i]]


def beside(i):
    """the word that stands in the same drawing group as its bracket"""
    L = sorted(_g(i), key=lambda b: b[0] - b[2])[1:]
    f = WORDS[i]["face"]
    return Shape(
        dict(
            x0=min(b[0] for b in L),
            y0=min(b[1] for b in L),
            x1=max(b[2] for b in L),
            y1=max(b[3] for b in L),
            x=0,
            y=0,
            w=max(b[2] for b in L) - min(b[0] for b in L),
            h=max(b[3] for b in L) - min(b[1] for b in L),
        ),
        FACEKEY[f],
        "drw",
        0.2,
        f"word in {i}",
    )


bracket(354, "L"), bracket(356, "R"), bracket(361, "L"), bracket(363, "R")
P.text("LEFT", area(112.93, 28.37, 118.05, 30.42, "FR", name="word LEFT"), "FR", "front", color=WHITE, font=FONT)
P.text("RIGHT", beside(356), "FR", "front", color=WHITE, font=FONT)
for t, *ids in (
    ("X-FADER", 355),
    ("DECK A", 357, 358),
    ("DECK B", 359, 360),
    ("HEADPHONES", 362),
    ("ON", 365),
    ("ON", 366),
    ("1", 368),
    ("2", 369),
    ("SPLIT CUE", 371),
    ("OFF", 375),
    ("OFF", 376),
    ("FADER START", 377),
    ("FADER START", 380),
    ("OFF", 395),
    ("ON", 396),
    ("MIN", 397),
    ("MAX", 398),
    ("SLOPE", 399),
    ("BLEND", 400),
    ("VOLUME", 401),
):
    say(t, *ids, font=FONT)
for i, t in ((367, "3"), (370, "4")):
    say(t, i, color=RED, font=FONT)
_lir = sorted(range(381, 393), key=lambda i: WORDS[i]["x0"])
for k, i in enumerate(_lir):
    say("LIR"[k % 3], i, color=RED if k // 3 in (0, 3) else WHITE, font=FONT)
sign("headphones", 374), sign("steep crossfader curve, with the mark of the knob", 378), sign(
    "soft crossfader curve, with the mark of the knob", 379
)
P.brand(word(364).rect, "FR", "maker's name", face="front")
P.brand(word(372, 373).rect, "FR", "software partner logo", face="front")


def marked(text, i, high=True):
    """a word with its knob mark on the front: the mark is the piece that reaches highest"""
    G = [box_of(g["loops"]) + [g] for g in PRINTS[i]]
    k = max(G, key=lambda b: b[3])
    L = [b for b in G if b is not k]
    P.text(
        text,
        area(min(b[0] for b in L), min(b[1] for b in L), max(b[2] for b in L), max(b[3] for b in L), "FR", name=f"word {i}"),
        "FR",
        "front",
        color=WHITE,
        font=FONT,
    )
    P.print(
        "printed_icon", k[:4], "FR", "front", icon="mark at the end of the knob", outlines=[thin(k[4]["loops"][0])], color=WHITE
    )


marked("CUE", 393), marked("PGM", 394)
# ---- rear
for i in (404, 406, 407, 410, 411, 413, 414, 416, 417, 419, 420, 422, 423, 426):
    b = max(_g(i), key=lambda b: b[2] - b[0])
    g = [p for k in PRINTS[i] for q in k["loops"] for p in q]
    side = "L" if min(p[0] for p in g if p[1] < b[1] + 0.3) < (b[0] + b[2]) / 2 else "R"
    bracket(i, side)
for t, *ids in (
    ("CHANNEL 3", 405),
    ("CHANNEL 1", 408, 409),
    ("CHANNEL 2", 412),
    ("CHANNEL 4", 415),
    ("BOOTH/ZONE", 418),
    ("MASTER", 421),
    ("OUTPUT", 424),
    ("BALANCED", 425),
    ("USB", 427),
    ("12V DC, 2A", 428),
    ("POWER", 429),
    ("GROUND", 433),
    ("MIC", 434),
    ("MIC", 435),
    ("LINE", 436),
    ("L", 437),
    ("R", 438),
    ("PHONO", 439),
    ("LINE", 440),
    ("L", 441),
    ("R", 442),
    ("PHONO", 443),
    ("LINE", 444),
    ("L", 445),
    ("R", 446),
    ("MIC", 447),
    ("MIC", 448),
    ("LINE", 449),
    ("L", 450),
    ("R", 451),
    ("L", 452),
    ("R", 453),
    ("L", 454),
    ("R", 455),
    ("L", 456),
    ("R", 457),
):
    say(t, *ids, font=FONT)
sign("ground", 403)
for i in (430, 431):
    P.print(
        "printed_line",
        word(i).rect,
        "RE",
        "rear",
        color=WHITE,
        line_mm=round(word(i).h, 2),
        points=[
            [WORDS[i]["x0"], round((WORDS[i]["y0"] + WORDS[i]["y1"]) / 2, 2)],
            [WORDS[i]["x1"], round((WORDS[i]["y0"] + WORDS[i]["y1"]) / 2, 2)],
        ],
        note="line of the ground sign",
    )
sign("polarity: centre plus", 432)
P.brand(word(402).rect, "RE", "maker's name", face="rear")

# ------------------------------------------------------------------------------------------------- 6. spare parts, checks, cameras, words
SHOPREC = [r for r in P.saved if "spare part" in str(r.get("shows")) and "bigcommerce" in r["url"]]


def spare_of(parts, number, shows, of=None):
    """every saved picture of a spare part: the parts shop shows the piece on its own"""
    hit = [r for r in SHOPREC if f"spare part {number}:" in r["shows"]]
    if not hit:
        raise SystemExit(f"no saved picture of spare part {number}")
    for r in {q["url"]: q for q in hit}.values():
        P.spare(parts, number, r["url"], r.get("found_on") or r.get("page") or r["url"], shows, of=of)


spare_of("cap_mixer", "PT11106163", "cap of the crossfader and the channel faders on its own")
spare_of("cap_pitch", "PT1110612401", "pitch fader cap on its own")
spare_of("knob_front", "PT0710621101", "knob of the front panel on its own")
spare_of("knob_scroll", "PT0710620801", "large scroll knob on its own")
spare_of("knob_channel", "PT1110613601", "knob for treble, middle, bass and master on its own")
spare_of("knob_fx", "PT1110613701", "FX PARAMETER knob on its own")
spare_of("strip_pad", "OTFSR5K", "sensor of the strip search on its own")
spare_of("jack_635", "AL4-02-0007", "6.35 mm jack socket on its own")
spare_of(
    ["switch_top", "switch_slide", "switch_start"],
    "PT11106178",
    "small slide knob for channel switches; the shop does not say for which of the slide switches",
)
spare_of("key_transport", "PT1110636201", "printed face of the CUE key on its own")
spare_of("key_transport", "PT0710624801", "CUE key on its own; its number begins like the NS7 parts", of="NS7")
spare_of("slot_pitch", "VRS10310013", "slide pot under the pitch slot")
spare_of("slot_mixer", "VRS50304524", "slide pot under a channel fader slot")

P.check("width", 603.0, 603, "SPEC", 0.3)
P.check("depth with knobs and sockets (drawing scaled to the published width)", 338.9, 340, "SPEC", 0.5)
P.check("height without the feet, up to the knob pointers", 68.35 - 4.02, 64, "SPEC", 0.8)
P.check("travel of a channel fader: first to last line of the scale", 45.2, 45, "DJW", 1.0)
P.check("travel of the pitch fader: first to last line of the scale", 100.5, 100, "DJW", 1.0)

for k, f, n in (
    ("ANGLE", "angle", None),
    ("HERO", "hero", None),
    ("FRONT", "front", None),
    ("REAR", "rear", None),
    ("MEDIA", "media", "early unit; the camera belongs to the picture with its lens curve taken out"),
    *(
        (k, "c-" + v, "close picture; the camera belongs to the picture with its lens curve taken out (k1, k2 in the file)")
        for k, v in CLOSE.items()
    ),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json", note=n)

P.gaps = [
    "Left and right end: no straight picture was found. The right wall is seen at an angle on ANGLE, MEDIA and B_ALL, the left wall on B_JOG; all four have a solved camera.",
    "Bottom: only two photographs of the rear right corner (quick start guide p.4) and the text of the service manual (21 screws). Places of 20 screws, vents and the label are not found; looked for on search pages, shops, forums and the pictures of used units.",
    "Inside: no picture was found. The service manual (47 pages, exploded view on its p.8 to 14) is behind a preview page that turns programs away; its link is kept.",
    "The front ends of all slots and both ends of the crossfader slot are in the drawing; the rear ends of the pitch, channel and FX MIX slots were read on solved close pictures.",
    "The colour of the lamps when they are lit differs between the maker's early pictures (jog ring and SCRATCH red) and the production unit (cold white). The packet follows the production unit.",
    "The thickness of every sheet and panel is an estimate: no edge is visible.",
]
P.brief = dict(
    summary="Wide, low DJ controller for two decks and four channels: a black brushed metal top in a silver sheet tray, two silver jog wheels with 32 finger grooves, frosted keys with black print, sixteen channel knobs, gloss black front and rear.",
    start_from="Nothing of another unit was taken over. The NS6II is its successor with other keys and pads: compare only the way the tray and the cover go together.",
    new_shapes=[
        "Tray bent from one sheet with side walls that stand 1.5 mm above the top and rubber-lined hand holds in their lower edges.",
        "Jog wheel of four pieces: gloss collar, silver cone with 32 cut grooves, frosted light ring, spun plate.",
        "Strip search: silver frame with four sloped sides and a sunk lamp bar.",
        "Saddle-shaped pitch cap and tall wedge caps with a white line in a groove at both ends.",
        "Fluted knobs with a separate white blade as pointer.",
        "Frosted keys: blue-grey rim and letters, flat black field.",
    ],
)
P.play = [
    "Jog wheel: with SCRATCH lit the plate scratches the track, otherwise the wheel bends the pitch. LAYER switches deck A between 1 and 3, deck B between 2 and 4.",
    "Strip search: touch a place to jump there in the track; the red lamps show how far the track has played.",
    "Loop keys: 1/2 X and 2 X change the length, ON/OFF, the arrows move the loop. MODE switches the four keys below between IN, OUT, SELECT, RELOOP and automatic loops of 1, 2, 4 and 8 beats.",
    "DELETE (held: SHIFT) and hot cues 1 to 5; SYNC, CUE, play / pause; SKIP with the jog wheel; SET and SLIP for the beat grid; TAP for the tempo.",
    "Pitch fader with RANGE (8, 16, 50 %), MASTER TEMPO and pitch bend − and +. The lamp at 0 % lights in the middle, the arrow lamps show which way to move the fader after a change of layer.",
    "FX SELECT chooses the effect (turn or press), FX PARAMETER with its ring of 11 lamps sets it, FX MIX sets the amount, FX A and FX B switch it on. The white A and B keys send a channel or the master to an effect.",
    "Browser: turn or press the scroll knob; BACK, FWD, CRATES, PREPARE and FILES move through the lists; LOAD A, LOAD PREPARE and LOAD B load the track; VIEW changes the view of the software.",
    "The row of 11 lamps under the LOAD keys compares the tempo of both decks: the white lamp in the middle means equal.",
    "Mixer: GAIN, TREBLE, MIDDLE, BASS, headphone key, PC / LINE switch and fader for each of the four channels; crossfader; BOOTH/ZONE and MASTER.",
    "Front: which side of the crossfader each channel belongs to (left, off, right), fader start, slope, headphone blend, split cue and volume. Rear: LINE / MIC and LINE / PHONO for each input.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
