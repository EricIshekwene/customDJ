"""Numark NS7II packet. Run:  /home/user/envs/measure/bin/python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

Order: sources, body, helpers, key frames, keys, knobs, faders, lamps, levers, platter, case pieces, front pieces, rear pieces, screws, places, printing, spares, checks.
Plan and wall sizes come from the drawings of this unit's own user guide (1:1 CAD lines, scale from the published width of 762 mm).
Heights of the pieces on the top are not in that guide; they are read from the front and rear drawing of the NS7III guide, whose key layout
lies on this one with 0.12 mm and is printed 0.376 % smaller, and are proven on pictures of this unit (see references.json)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-ns7ii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
sin, cos, rad = math.sin, math.cos, math.radians

# ---- sources -------------------------------------------------------------------------------------------------------------
M, Q3 = "manual/NS7II-User_Guide-v1.3.pdf", "manual/NS7IIIUserGuide-v1.1.pdf"
P.source(
    "TOPD",
    M,
    page=5,
    title="User guide p.5: top view drawing, both decks and mixer",
    tag="drw",
    tol=0.2,
    note="vector lines; scale from the published width 762 mm; circles are round within 0.1 %",
)
P.source("FRD", M, page=13, title="User guide p.13: front view drawing", tag="drw", tol=0.2)
P.source("RRD", M, page=14, title="User guide p.14: rear view drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=63, title="User guide p.63: specifications")
P.source("M3", M, page=3, title="User guide p.3: how the platter goes together")
P.source("M4", M, page=4, title="User guide p.4: connections")
P.source("M6", M, page=6, title="User guide p.6: list of the controls")
P.source(
    "N3F",
    Q3,
    page=21,
    title="NS7III user guide p.21: front view drawing with keys, knobs, faders and platters from the side",
    tag="drw",
    tol=0.25,
    note="sister unit with the same key layout (350 outlines agree within 0.12 mm); its scale is brought to this unit with the factor 1.00376",
)
P.source(
    "N3R",
    Q3,
    page=22,
    title="NS7III user guide p.22: rear view drawing with knobs, levers and pitch cap from the side",
    tag="drw",
    tol=0.25,
)
PHOTOS = (
    ("FLAT", "sera_numark-ns7-mk2-top-down-flat-xl.jpg", "Real unit straight from above, lamps off, 1800 px, 2.1 px per mm"),
    ("FRONT", "sera_numark-ns7-mk2-front-xl.jpg", "Real unit straight from the front, 1800 px, 2.1 px per mm"),
    (
        "REAR",
        "sera_numark-ns7-mk2-reverse-xl.jpg",
        "Real unit straight from behind, 1800 px, 2.1 px per mm (with the brackets of the laptop stand)",
    ),
    ("HERO", "sera_numark-ns7-mk2-hero-shot-xl.jpg", "Real unit from the front and above, lamps off"),
    ("ANGLE", "numark_NS7-II_Angle_WebLG.jpg", "Maker picture from the front right, right end cheek, keys lit"),
    ("FANGLE", "numark_NS7II_FrontAngle_weblg.jpg", "Maker picture from the front and above, both end cheeks, pads lit"),
    ("ORTHO", "numark_NS7II_ortho_web_lg.jpg", "Maker picture straight from above, lamps lit"),
    ("REARW", "numark_NS7II_rear_web_lg.jpg", "Maker picture straight from behind"),
    ("FRONTW", "numark_NS7II_front_web_lg.jpg", "Maker picture straight from the front"),
    (
        "PADS",
        "numark_NS7_padsangle_weblg.jpg",
        "Maker close-up: pads lit, mode keys, PARAMETER, SYNC, CUE, PLAY, front knobs from above",
    ),
    ("KNOBS", "numark_NS7II_knobs_weblg.jpg", "Maker close-up: mixer knobs, meters, headphone keys, input switches"),
    ("PLAT", "numark_NS7II_platter_weblg.jpg", "Maker close-up: platter rim, vinyl, adapter, spindle, mode keys, deck key 4"),
    ("MIXD", "numark_NS7II_mixerdetail_weblg.jpg", "Maker close-up: channel fader caps, scale lines, slots"),
    ("XF", "numark_NS7II_crossfader_weblg.jpg", "Maker close-up: crossfader cap from the side, channel caps from behind"),
    (
        "EQFX",
        "numark_NS7_eqandfx_weblg.jpg",
        "Maker close-up: mixer knobs, FX knobs with lamp rings, SHIFT, FILTER ROLL, meters lit",
    ),
    ("RCA", "numark_NS7II_RCA_weblg.jpg", "Maker close-up: rear sockets of the left half as seen from behind"),
    ("DET2", "numark_NS7-II_Detail2_WebLG.jpg", "Maker close-up: platter from the side with vinyl, adapter and spindle"),
    (
        "HOT",
        "numark_NS7_hotcues_weblg.jpg",
        "Maker close-up straight from above: HOT CUE keys, deck key 2, meters, screws, 5.4 px per mm",
    ),
    ("SBLEEP", "numark_300x240_Bleep.jpg", "Maker detail: BLEEP / REVERSE lever"),
    ("STIME", "numark_300x240_StartStop.jpg", "Maker detail: START TIME and STOP TIME knobs"),
    ("SPITCH", "numark_300x240_PitchFader.jpg", "Maker detail: pitch fader cap, scale and lamps"),
    ("SBEND", "numark_300x240_PitchBend.jpg", "Maker detail: PITCH BEND keys"),
    ("SBROWSE", "numark_300x240_SongNavControls.jpg", "Maker detail: scroll knob and browse keys"),
    ("SMFX", "numark_300x240_MasterFX.jpg", "Maker detail: MASTER FX keys"),
    ("SBPM", "numark_300x240_BPM2.jpg", "Maker detail: BPM meter"),
    ("SFILT", "numark_300x240_Filter.jpg", "Maker detail: FILTER knob"),
    ("SROLL", "numark_300x240_FilterRoll.jpg", "Maker detail: FILTER ROLL key"),
    (
        "METAL",
        "numark_300x240_Metal.jpg",
        "Maker detail: front left corner from below: end cheek, screws, vent slots in the tray",
    ),
    ("RGB", "numark_300x240_RGB.jpg", "Maker detail: pad with coloured edge"),
    ("DJ11", "djworx_numark-ns7II_11.jpg", "Review close-up: rear, half with MOTOR TORQUE, MIC2, RCA, USB; FX knobs from behind"),
    ("DJ12", "djworx_numark-ns7II_12.jpg", "Review close-up: rear, half with fan, XLR, RCA, IEC, POWER"),
    ("DJ9", "djworx_numark-ns7II_9.jpg", "Review close-up: front, left part with MIC1"),
    ("DJ7", "djworx_numark-ns7II_7.jpg", "Review close-up: front, right part with headphone sockets"),
    ("DJ30", "djworx_numark-ns7II_30.jpg", "Review close-up: one mixer knob straight from above"),
    (
        "DJ45",
        "djworx_numark-ns7II_45.jpg",
        "Review close-up: middle of the platter from the side: adapter, hub, set screw, spindle",
    ),
    ("DJ4", "djworx_numark-ns7II_4.jpg", "Review close-up: mixer from the front, low"),
    ("DJ39", "djworx_numark-ns7II_39.jpg", "Review close-up: strip search with lamps in use"),
    ("DJ5", "djworx_numark-ns7II_5.jpg", "Review: crossfader module on its black plate, taken out"),
    ("BON6", "bonedo_Numark_NS7_II_06-2048x1234.jpg", "Review close-up: rear, half with MOTOR TORQUE, MIC2, RCA"),
    ("BON7", "bonedo_Numark_NS7_II_07-2048x1234.jpg", "Review close-up: rear, half with fan, XLR, IEC, POWER"),
    ("BON9", "bonedo_Numark_NS7_II_09-2048x1234.jpg", "Review close-up: front, left part"),
    ("BON10", "bonedo_Numark_NS7_II_10-2048x1234.jpg", "Review close-up: front, middle: switches, contour knob, screws, seams"),
    ("BON11", "bonedo_Numark_NS7_II_11-2048x1234.jpg", "Review close-up: front, right part with both headphone sockets and feet"),
    (
        "BON15",
        "bonedo_Numark_NS7_II_15-2048x1234.jpg",
        "Review close-up: mixer front: faders, switches, FILTER knobs, crossfader",
    ),
    ("BON17", "bonedo_Numark_NS7_II_17-2048x1234.jpg", "Review: right deck from the front, high"),
    ("BON20", "bonedo_Numark_NS7_II_20-2048x1234.jpg", "Review close-up: right deck rear: FX knobs, keys, SHIFT, touch strip"),
    (
        "BON21",
        "bonedo_Numark_NS7_II_21-2048x1234.jpg",
        "Review close-up: right deck: pitch fader, lamps, deck key 4, end cheek edge",
    ),
    ("BON22", "bonedo_Numark_NS7_II_22-2048x1234.jpg", "Review close-up: left platter, label, adapter, BLEEP lever"),
    ("PEND", "pcdn_build-quality-ns7.jpg", "Review: unit on its side: left end cheek with raised lettering and screws"),
    ("WEIGH", "pcdn_numark-ns7-2-weight.jpg", "Review: unit on a scale from the front: raised middle of the tray"),
    ("STRIP", "pcdn_strip-search.jpg", "Review close-up: touch strip: frame, slopes, fifteen lamps"),
    ("GRID", "pcdn_beatgrid-adjust.jpg", "Review close-up: TAP, BEAT GRID keys, START TIME knob"),
    ("USED", "audiofanzine_numark-ns7-ii-5976931.jpg", "Used unit from the rear left and above, 4032 px"),
    (
        "PLATE",
        "bigcommerce_panel-mixer-printing-2__44646.1544686539.jpg",
        "Spare part MT1130012602: mixer top plate alone, all openings and printing",
    ),
    (
        "PADMAT",
        "bigcommerce_pad-assembly-8-mpc-style-pads-2__03240.1544686556.webp",
        "Spare part RU1110687: eight pads in one mat",
    ),
    ("PLATTER", "bigcommerce_platter-4__95461.1544686538.webp", "Spare part MT110446905: platter from above without the vinyl"),
    (
        "KIT45",
        "bigcommerce_ns7ii-vinyl-accessory-kit-2__73163.1544686559.jpg",
        "Spare part TWMT1104419601: vinyl, label, adapter, spindle, wrench",
    ),
    ("SLIP", "bigcommerce_slipmat-2__79353.1544686577.jpg", "Spare part NM1105102: slipmat"),
    (
        "BLEEPS",
        "bigcommerce_yhst-15436568105612_2269_137521140__57326.1544683869.jpg",
        "Spare part PT1110613001: BLEEP / REVERSE lever alone",
    ),
    (
        "LAMPR",
        "bigcommerce_lamp-circular-for-8-fx-knobs-at-top-of-unit-3__73246.1544686552.jpg",
        "Spare part PT11106479: clear lamp ring of the FX knobs",
    ),
    ("FOOTS", "bigcommerce_yhst-15436568105612_2269_179597425__34457.1544686493.jpg", "Spare part RU1330701: rubber foot"),
    ("CAPF", "bigcommerce_PT11106163__28116.1651762357.webp", "Spare part PT11106163: channel fader and crossfader cap"),
    ("CAPP", "bigcommerce_yhst-15436568105612_2269_103204088__35185.1544683868.jpg", "Spare part PT1110612401: pitch fader cap"),
)
for k_, f_, t_ in PHOTOS:
    P.source(k_, f_, title=t_)
P.source("PAGE", url="https://www.numark.com/product/ns7ii", title="Maker page of the NS7II", kind="page")
P.source(
    "IEC",
    url="https://catalogue.schurter.com/en/datasheet/typ_6100-3.pdf",
    title="IEC C14 screw-on inlet, usual sizes: flange 48 x 23, screws 40 apart",
    kind="page",
)
T, F, R = P.drawing("work/top_shapes.json", "TOPD"), P.drawing("work/front5.json", "FRD"), P.drawing("work/rear5.json", "RRD")

# ---- small helpers -------------------------------------------------------------------------------------------------------
K3 = 1.00376
d = lambda v, how=None, tol=0.2: drw(v, "TOPD", how, tol)  # read on this unit's top drawing
f = lambda v, how=None, tol=0.2: drw(v, "FRD", how, tol)  # read on its front drawing
r = lambda v, how=None, tol=0.2: drw(v, "RRD", how, tol)  # read on its rear drawing
SIS = "NS7III front drawing brought to this scale; the same piece"
n3 = lambda v, how=None, tol=0.25: drw(round(v * K3, 2), "N3F", f"{how}; {SIS}" if how else SIS, tol)
n3r = lambda v, how=None, tol=0.25: drw(
    round(v * K3, 2),
    "N3R",
    (
        f"{how}; NS7III rear drawing brought to this scale; the same piece"
        if how
        else "NS7III rear drawing brought to this scale; the same piece"
    ),
    tol,
)
GRID = {}
for q_ in T.F.values():
    GRID.setdefault((int(q_["x"] // 4), int(q_["y"] // 4)), []).append(q_)


def S(x, y, w, h=None, limit=0.6):
    """the drawn shape that lies nearest to this place and size: every place below is taken from it, not from the hint"""
    h = w if h is None else h
    a, b = int(x // 4), int(y // 4)
    near = [q for i in (-1, 0, 1) for j in (-1, 0, 1) for q in GRID.get((a + i, b + j), [])]
    off = lambda q: abs(q["x"] - x) + abs(q["y"] - y) + abs(q["w"] - w) + abs(q["h"] - h)
    q = min(near, key=off) if near else None
    if q is None or off(q) > limit:
        raise SystemExit(
            f'no drawn shape at {x}, {y}, {w} x {h}; the nearest is {q and q["id"]}, {off(q) if q else 0:.2f} mm away'
        )
    return T[q["id"]]


def rr(w, dd, rr_=0.5, n=4, x=0.0, y=0.0):
    """a rounded rectangle as a list of points"""
    w, dd = float(w), float(dd)
    q = max(0.01, min(float(rr_), w / 2 - 0.01, dd / 2 - 0.01))
    L = []
    for cx, cy, a in (
        (w / 2 - q, dd / 2 - q, 0),
        (-w / 2 + q, dd / 2 - q, 90),
        (-w / 2 + q, -dd / 2 + q, 180),
        (w / 2 - q, -dd / 2 + q, 270),
    ):
        L += [
            [round(float(x) + cx + q * cos(rad(a + 90 * i / n)), 3), round(float(y) + cy + q * sin(rad(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return L


circle = lambda dia, n=48, x=0.0, y=0.0: [
    [
        round(float(x) + float(dia) / 2 * cos(2 * math.pi * i / n), 3),
        round(float(y) + float(dia) / 2 * sin(2 * math.pi * i / n), 3),
    ]
    for i in range(n)
]
polar = lambda R_, a: [
    round(R_ * sin(rad(a)), 3),
    round(-R_ * cos(rad(a)), 3),
]  # a counts from the rear edge, clockwise seen from above
W = pub(762, "SPEC", "30 in; end cheek to end cheek, gives the scale of the drawings", 0.5)
D = d(385.28, "end cheek to end cheek, without knobs and sockets")
H = f(71.47, "top face of the plates above the desk")
FOOT = f(5.2, "underside of the tray above the desk: rubber feet, fitted on the straight front and rear picture", 0.3)
Wf, Df, Hf = float(W), float(D), float(H)
mx = lambda x: Wf - x
YF, YR = d(383.0, "face of the lower front panel"), d(2.27, "face of the lower rear panel")
YFF, YRF = d(381.65, "face of the folded front edge of the top plates"), d(3.61, "face of the folded rear edge of the top plates")
CUT = {"left": [], "mixer": [], "right": []}  # every opening of the three top plates, filled while pieces are placed
FCUT, RCUT = [], []  # the same for the lower front and rear panel: outlines in x, z


def cut(x, y, outline):
    side = "left" if float(x) < 292 else "right" if float(x) > 470 else "mixer"
    CUT[side].append([[round(float(x) + a, 3), round(float(y) + b, 3)] for a, b in outline])


def ringpart(outer, inner, h, chamfer=0.14, proud=0.14):
    """a turned frame let into the plate: outer dia, inner dia, whole height; its upper outer edge is rounded"""
    return [
        [inner / 2, 0],
        [outer / 2, 0],
        [outer / 2, h - proud],
        [outer / 2 - 0.05, h - 0.05],
        [outer / 2 - chamfer, h],
        [inner / 2, h],
        [inner / 2, 0],
    ]


HIDDEN = est(2.0, "depth below the top face, not visible", 1.0)
BELOW = 1.2  # keys and knobs go on below the top face so that no gap shows light
WHITE, RED, DIM, UNLIT = "#e6e6e6", "#e0262d", "#cfd0d2", "#5f7d92"
DECK, MIXC, KNOBC, KEYC, GREY, SILVER = "#1c1d1f", "#0a0a0b", "#0d0d0e", "#101012", "#c3c5c7", "#b9bbbd"

# ---- body ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Numark",
    model="NS7II",
    maker="inMusic / Numark",
    category="controller",
    decks=4,
    mixer_channels=4,
    motorized_platters=2,
    year_released=2013,
    status="discontinued",
    naming='Show as "in the style of a motorized 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black with silver end cheeks and tray"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(3.0, "outer corners of the end cheeks", 0.3),
    published=dict(
        width_mm=pub(762, "SPEC", "30 in"),
        depth_mm=pub(405, "SPEC", "15.9 in; from the tip of the front knobs to the end of the rear ground post, see checks"),
        height_mm=pub(
            107, "SPEC", '4.2 in = 106.7 mm; "with assembled and mounted platters", from the desk to the tip of the spindle'
        ),
        weight_kg=pub(15.3, "SPEC", "33.7 lb"),
    ),
    measured=dict(
        tray_bottom_above_desk_mm=FOOT,
        underside_middle_above_desk_mm=f(17.71, "the tray is raised between x 293.9 and 468.1"),
        cheek_bottom_above_desk_mm=f(28.24, "lower edge of the cheek arms"),
        cheek_top_above_desk_mm=f(72.17, "upper edge of the end cheeks, 0.7 mm above the plates"),
        end_wall_bottom_mm=f(50.12, "the end wall of the cheek is upright from here up"),
        spindle_top_above_desk_mm=H + n3(34.96, "tip of the spindle above the top face"),
        overall_depth_mm=d(405.4, "front knob pointer y 396.6 to ground post y -8.8"),
    ),
    feet=dict(
        count=8,
        dia_mm=38.3,
        centres_mm=[[x, y] for x in (116.2, 247.4, 514.6, 645.8) for y in (22, 360)],
        note="four across are seen in the straight front and rear picture; the row in depth is fitted to +-7 mm",
    ),
    engine=dict(
        body_color=SILVER,
        face_color=MIXC,
        top_color=DECK,
        legend_color=WHITE,
        legend_dim_color=DIM,
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[3.25, 290.74], finish="fine matt charcoal", color=DECK),
        dict(id="mixer", x=[293.49, 468.51], finish="gloss black", color=MIXC),
        dict(id="deck_right", x=[471.26, 758.75], finish="fine matt charcoal", color=DECK),
    ],
    seams=[dict(x=292.1), dict(x=469.9)],
)
P.materials = [
    dict(part="deck plates", material="sheet metal, folded", finish="fine matt powder coat, charcoal", color=DECK, src="HOT"),
    dict(part="mixer plate", material="sheet metal, folded", finish="high gloss black, mirrors the caps", color=MIXC, src="XF"),
    dict(part="tray and end cheeks", material="sheet metal", finish="fine satin silver", color=SILVER, src="METAL"),
    dict(part="lower front and rear panel", material="sheet metal", finish="satin to gloss black", color=MIXC, src="DJ12"),
    dict(part="platter", material="aluminium", finish="spun, circular hairlines, polished edges", color="#c9cacc", src="PLAT"),
    dict(part="keys", material="silicone rubber with a printed or clear symbol", finish="matt", color=KEYC, src="HOT"),
    dict(
        part="knobs",
        material="plastic with a soft matt coat",
        finish="matt black, spun silver or black cap",
        color=KNOBC,
        src="KNOBS",
    ),
]
P.specs = dict(
    power="100-240 V AC 50/60 Hz, 125 W, IEC inlet",
    platters="two motorized platters with 7 inch vinyl",
    pads="16, velocity sensitive, RGB",
    weight_kg=15.3,
    software="Serato DJ",
)
P.io = [
    dict(panel="front", what="MIC1 in, combo XLR / 6.35 mm", count=1),
    dict(panel="front", what="headphones, 6.35 mm and 3.5 mm jack", count=2),
    dict(panel="rear", what="MIC2 in, combo XLR / 6.35 mm", count=1),
    dict(panel="rear", what="LINE/PHONO and LINE in, RCA pair", count=4),
    dict(panel="rear", what="BALANCED OUTPUT, XLR male", count=2),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="phono ground post", count=1),
    dict(panel="rear", what="IEC C14 mains inlet and power key", count=1),
]

# ---- frames of the keys --------------------------------------------------------------------------------------------------
FRAMES, FH = {}, HIDDEN + 0.14
PROUD = n3(0.14, "step beside the keys", 0.08)


def frame(id, name, cutw, cutd, w, dd, ow, od, refs, rc=0.6, rf=0.41, extra=()):
    """a separate plastic ring that sits in the cut-out of the plate, 0.14 mm proud"""
    FRAMES[id] = rr(cutw, cutd, rc)
    P.part(
        id,
        name,
        "bezel",
        dict(w=w, d=dd, h=FH, corner_r=d(rf)),
        dims=dict(
            opening_w=cutw,
            opening_d=cutd,
            opening_corner_r=d(rc),
            inner_w=ow,
            inner_d=od,
            proud=PROUD,
            edge_round=n3(0.14, None, 0.08),
        ),
        profile=dict(
            kind="solids",
            base="its lowest point, 2.0 mm below the top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[
                dict(inset=[[0, 0], [0, 2.0], [0.05, 2.09], [0.14, 2.14]], w=float(w), d=float(dd), r=rf),
                dict(box=[float(ow), float(od), 4], at=[0, 0, -1], r=0.3, cut=True),
            ],
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour=DECK,
        finish="fine matt, the same charcoal as the deck",
        refs=refs,
        build=[
            "Rounded ring, upper outer edge rounded 0.14 mm.",
            "Drop it into the cut-out of the plate: 0.3 mm dark gap all round.",
        ],
        unknown=["depth below the plate"],
        detail=list(extra),
    )


def frame_round(id, name, cutdia, dia, inner, refs, extra=()):
    FRAMES[id] = circle(cutdia)
    P.part(
        id,
        name,
        "bezel",
        dict(dia=dia, h=FH),
        dims=dict(opening_dia=cutdia, inner_dia=inner, proud=PROUD, edge_round=n3(0.14, None, 0.08)),
        profile=dict(
            kind="solids",
            base="its lowest point, 2.0 mm below the top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[dict(rz=[[round(a, 3), round(b, 3)] for a, b in ringpart(float(dia), float(inner), 2.14)])],
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour=DECK,
        finish="fine matt, the same charcoal as the deck",
        refs=refs,
        build=[
            "Turn the ring, upper outer edge rounded 0.14 mm.",
            "Drop it into the round cut-out of the plate: 0.35 mm dark gap all round.",
        ],
        unknown=["depth below the plate"],
        detail=list(extra),
    )


frame(
    "frame_key",
    "Key frame, small (FX, HOT CUE, PARAMETER, PITCH BEND)",
    d(20.0),
    d(12.0),
    d(19.40),
    d(11.40),
    d(17.09),
    d(9.09),
    [
        ("TOPD", "nested outlines round each key"),
        ("HOT", "frame, gap and key straight from above"),
        ("BON21", "frames of the PARAMETER keys"),
    ],
)
frame(
    "frame_mode",
    "Key frame, pad mode keys",
    d(24.0),
    d(12.0),
    d(23.29),
    d(11.28),
    d(20.82),
    d(8.82),
    [("TOPD", "nested outlines"), ("PLAT", "two frames at the platter"), ("PADS", "five frames")],
)
frame(
    "frame_sync",
    "Key frame, SYNC",
    d(34.0),
    d(12.0),
    d(33.40, "gap as round the other frames"),
    d(11.40),
    d(30.91),
    d(8.91),
    [("TOPD", "nested outlines"), ("PADS", "SYNC key in its frame")],
)
frame(
    "frame_transport",
    "Key frame, CUE and PLAY",
    d(34.13),
    d(27.11),
    d(33.42),
    d(26.40),
    d(30.92, "gap as round SYNC"),
    d(23.92, "gap as round SYNC"),
    [("TOPD", "nested outlines"), ("PADS", "CUE and PLAY keys in their frames")],
)
frame_round(
    "frame_tap",
    "Key frame, TAP and touch key",
    d(15.70),
    d(14.94),
    d(12.80),
    [("TOPD", "nested circles"), ("GRID", "TAP key in its ring"), ("SROLL", "touch key in its ring")],
)
frame_round(
    "frame_small",
    "Key frame, ADJUST, SLIP, SLIP MODE and RANGE",
    d(11.70),
    d(10.93),
    d(8.82),
    [("TOPD", "nested circles"), ("GRID", "two small round keys in their rings")],
)
frame_round(
    "frame_shift",
    "Key frame, SHIFT",
    d(23.40),
    d(22.69),
    d(20.50),
    [("TOPD", "nested circles"), ("BON20", "SHIFT key in its ring"), ("EQFX", "SHIFT key lit")],
)
frame_round(
    "frame_time",
    "Ring round the START TIME and STOP TIME knob",
    d(16.70),
    d(15.92),
    d(13.81),
    [
        ("TOPD", "three circles round each knob"),
        ("STIME", "ring at the foot of the knobs"),
        ("DJ39", "both knobs on the right deck"),
    ],
)
poly = lambda q, eps=0.05, s=1.0, flip=1: [
    [round(flip * a * s, 2), round(b * s, 2)] for a, b in simplify([[p[0] - float(q.x), p[1] - float(q.y)] for p in q.pts], eps)
]
L1 = dict(
    cut=S(235.39, 249.09, 27.99, 27.96),
    frame=S(235.39, 249.08, 27.39, 27.37),
    key=S(235.39, 249.08, 23.99, 23.97),
    top=S(235.39, 249.08, 22.99, 22.97),
)
LAY = {}
for s_, fl_, n_ in (("a", -1, "point to the right"), ("b", 1, "point to the left")):
    q_ = LAY[s_] = dict(
        cut=poly(L1["cut"], 0.05, 1, fl_),
        frame=poly(L1["frame"], 0.05, 1, fl_),
        hole=poly(L1["key"], 0.05, 24.98 / 23.99, fl_),
        key=poly(L1["key"], 0.05, 1, fl_),
        top=poly(L1["top"], 0.05, 1, fl_),
    )
    FRAMES["frame_layer_" + s_] = q_["cut"]
    P.part(
        "frame_layer_" + s_,
        f"Key frame, deck layer key, {n_}",
        "bezel",
        dict(w=L1["frame"].w, d=L1["frame"].h, h=FH),
        dims=dict(
            inner_w=d(24.98, "as the NS7III drawing, 1.0 mm wider than the key"),
            inner_d=d(24.96),
            cut_out_w=L1["cut"].w,
            cut_out_d=L1["cut"].h,
            proud=PROUD,
        ),
        profile=dict(
            kind="solids",
            base="its lowest point, 2.0 mm below the top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            opening_outline=dict(xy=q_["cut"]),
            solids=[dict(xy=q_["frame"], holes=[q_["hole"]], h=2.14)],
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour=DECK,
        finish="fine matt, the same charcoal as the deck",
        refs=[
            ("TOPD", "nested outlines, one side follows the platter"),
            ("PLAT", "frame round the key 4"),
            ("HOT", "frame round the key 2"),
        ],
        build=[
            "Pull the outline up 2.14 mm, cut the inner outline through.",
            "Round the upper outer edge 0.14 mm.",
            "Cut the plate with opening_outline: it is not a rectangle.",
            "The long side bows in to follow the platter ring.",
        ],
        unknown=["depth below the plate"],
    )

# ---- keys ----------------------------------------------------------------------------------------------------------------
KH = n3(1.80, "top of the FX, HOT CUE, mode, SYNC, CUE and PLAY keys above the top face", 0.2)
RUB = "silicone rubber, black, clear symbol lit from below"
OFFSYM = "only the symbol glows; off, the symbol is blue grey (#5f7d92)"


def key(
    id,
    name,
    w,
    dd,
    h,
    topw,
    topd,
    hole,
    refs,
    colour=KEYC,
    light=RED,
    own_hole=None,
    style="rubber unlit",
    material=RUB,
    finish="matt",
    rk=0.5,
    number=None,
    detail=(),
    press=0.6,
    **kw,
):
    """hole: the opening it moves in (of its frame); own_hole: the same when it stands straight in the plate"""
    e = float(w - topw) / 2
    dims = dict(top_w=topw, top_d=topd, edge_run=d(round(e, 2), "from the side to the flat top", 0.1))
    dims.update(
        dict(opening_w=own_hole[0], opening_d=own_hole[1], opening_corner_r=d(0.5))
        if own_hole
        else dict(frame_opening_w=hole[0], frame_opening_d=hole[1])
    )
    q = own_hole or hole
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=dd, h=h, corner_r=d(rk)),
        look=dict(type="button", style=style, cap_color=colour, hole=dict(w=plain(q[0]), d=plain(q[1])), light=light),
        dims=dims,
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="N3F",
            tol=0.25,
            solids=[
                dict(
                    inset=[
                        [0, -BELOW],
                        [0, round(float(h) - e, 2)],
                        [round(0.15 * e, 2), round(float(h) - 0.55 * e, 2)],
                        [round(0.5 * e, 2), round(float(h) - 0.15 * e, 2)],
                        [round(e, 2), float(h)],
                    ],
                    w=float(w),
                    d=float(dd),
                    r=rk,
                )
            ],
        ),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=OFFSYM) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=est(press, "rubber dome or tact switch under the key", 0.4)),
        refs=refs,
        build=["Rounded box, upper edge rounded.", "Print the symbol on the flat top at the height of the key."],
        maker_part=number,
        detail=list(detail),
        **kw,
    )


def rkey(
    id,
    name,
    dia,
    h,
    topdia,
    hole,
    refs,
    colour=KEYC,
    light=RED,
    own_hole=None,
    style="round_icon rubber",
    dome=0.0,
    material=RUB,
    finish="matt",
    number=None,
    detail=(),
    where=OFFSYM,
    **kw,
):
    e = float(dia - topdia) / 2
    z = float(h) - dome
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        look=dict(type="button", style=style, cap_color=colour, hole_dia=plain(own_hole or hole), light=light),
        dims=dict(
            top_dia=topdia,
            edge_run=d(round(e, 2), None, 0.1),
            **(dict(opening_dia=own_hole) if own_hole else dict(frame_opening_dia=hole)),
            **(dict(dome=n3(dome, "the top is domed", 0.1)) if dome else {}),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="N3F",
            tol=0.25,
            solids=[
                dict(
                    rz=[
                        [0, -BELOW],
                        [float(dia) / 2, -BELOW],
                        [float(dia) / 2, round(z - e, 2)],
                        [round(float(dia) / 2 - 0.15 * e, 2), round(z - 0.55 * e, 2)],
                        [round(float(dia) / 2 - 0.5 * e, 2), round(z - 0.15 * e, 2)],
                        [round(float(topdia) / 2, 2), round(z, 2)],
                    ]
                    + ([[round(float(topdia) / 4, 2), round(z + 0.75 * dome, 2)]] if dome else [])
                    + [[0, float(h)]]
                )
            ],
        ),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber dome or tact switch under the key", 0.4)),
        refs=refs,
        build=["Low turned key, upper edge rounded" + (", top slightly domed." if dome else "."), "Print the symbol on top."],
        maker_part=number,
        detail=list(detail),
        **kw,
    )


SMALL = dict(w=d(16.0), dd=d(8.0), h=KH, topw=d(15.0), topd=d(7.0), hole=(d(17.09), d(9.09)))
GREYRUB = "silicone rubber, light grey, printed letters"
key(
    "key_fx",
    "FX 1, FX 2, FX 3 and BEAT key",
    **SMALL,
    colour=GREY,
    material=GREYRUB,
    number="RU111068303 (FX 1, FX 2), RU111068304 (FX 3, BEAT)",
    refs=[
        ("TOPD", "four keys under the lamp rings"),
        ("BON20", "light grey keys with red letters"),
        ("EQFX", "keys from the right"),
    ],
    detail=["Light grey rubber; red letters FX 1, FX 2, FX 3, BEAT that glow red."],
)
key(
    "key_hotcue",
    "HOT CUE key 1 to 5",
    **SMALL,
    number="RU111068401",
    refs=[("TOPD", "five keys in a column"), ("HOT", "five keys straight from above"), ("BON17", "keys at an angle, off")],
    detail=["Figures 1 to 5 glow red."],
)
key(
    "key_bend",
    "PITCH BEND key",
    **SMALL,
    number="RU111061701",
    refs=[("TOPD", "two keys at the front corner"), ("SBEND", "pair close up"), ("PADS", "pair on the right deck")],
    detail=["Minus on the left key, plus on the right key, red."],
)
key(
    "key_param",
    "PARAMETER key",
    **SMALL,
    colour=GREY,
    light="#d8262c",
    material=GREYRUB,
    number="RU111061630, RU111061629",
    refs=[("TOPD", "two keys beside the pads"), ("BON21", "grey keys with dark arrows"), ("PADS", "keys on the right deck")],
    detail=["Light grey rubber, dark arrow to the right on the rear key, dark arrow to the left on the front key."],
)
key(
    "key_mode",
    "Pad mode key",
    d(20.0),
    d(8.0),
    KH,
    d(19.0),
    d(7.0),
    (d(20.82), d(8.82)),
    colour=GREY,
    light="#d8262c",
    material=GREYRUB + " that light up",
    number="RU111069102",
    refs=[("TOPD", "five keys above the pads"), ("PADS", "five grey keys, LOOP lit green"), ("PLAT", "side of the keys")],
    detail=[
        "Light grey rubber; dark letters CUES, AUTO/ROLL, LOOP, SAMPLER, SLICER.",
        "The key in use lights in the colour of its mode (blue, green, violet, red).",
    ],
)
key(
    "key_sync",
    "SYNC key",
    d(30.0),
    d(8.0),
    KH,
    d(29.0),
    d(7.0),
    (d(30.91), d(8.91)),
    number="RU111069301",
    refs=[("TOPD", "key above CUE"), ("PADS", "red SYNC on black"), ("BON17", "both rows, off")],
    detail=["Red letters SYNC."],
)
key(
    "key_cue",
    "CUE key",
    d(30.0),
    d(23.0),
    KH,
    d(29.0),
    d(22.0),
    (d(30.92), d(23.92)),
    number="RU111061504, RU111061501",
    refs=[("TOPD", "large key"), ("PADS", "key lit red"), ("BON17", "key off")],
    detail=["Red letters CUE."],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    d(30.0),
    d(23.0),
    KH,
    d(29.0),
    d(22.0),
    (d(30.92), d(23.92)),
    light="#f2f2f2",
    number="RU111061505, RU111061502",
    refs=[("TOPD", "large key at the front"), ("PADS", "key lit white"), ("BON17", "key off")],
    detail=["White symbol: triangle and two bars."],
)
for s_, i_, n_ in (
    ("a", "key_layer_a", "Deck layer key, point to the right (3 on the left deck, 2 on the right deck)"),
    ("b", "key_layer_b", "Deck layer key, point to the left (1 on the left deck, 4 on the right deck)"),
):
    q_ = LAY[s_]
    P.part(
        i_,
        n_,
        "button",
        dict(w=L1["key"].w, d=L1["key"].h, h=KH),
        look=dict(type="button", style="rubber unlit pentagon", cap_color=KEYC, light=RED, hole=dict(w=24.98, d=24.96)),
        dims=dict(
            top_w=L1["top"].w, top_d=L1["top"].h, edge_run=d(0.5, None, 0.1), frame_opening_w=d(24.98), frame_opening_d=d(24.96)
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[
                dict(xy=q_["key"], h=round(BELOW + 1.3, 2), at=[0, 0, -BELOW]),
                dict(xy=[[round(a * 0.979, 2), round(b * 0.979, 2)] for a, b in q_["key"]], h=0.35, at=[0, 0, 1.3]),
                dict(xy=q_["top"], h=round(float(KH) - 1.65, 2), at=[0, 0, 1.65]),
            ],
        ),
        material=RUB,
        colour=KEYC,
        finish="matt",
        light=dict(
            colour=RED,
            where="the figure and its square glow; the deck in use lights blue white, the other one red; off, they are blue grey",
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber dome under the key", 0.4)),
        refs=[
            ("TOPD", "pentagon that follows the platter"),
            ("PLAT", "key 4 close up"),
            ("HOT", "key 2 straight from above"),
            ("PADS", "keys 2 and 4"),
        ],
        build=["Pull the pentagon up, step the upper edge in 0.5 mm and round it.", "Print the square with the figure on top."],
        detail=["One long side bows in with the platter ring."],
        maker_part="RU111068503, RU111068501, RU111068502, RU111068504",
    )
rkey(
    "key_tap",
    "TAP key",
    d(11.80),
    n3(1.96, "middle of the domed top", 0.2),
    d(10.86),
    d(12.80),
    [("TOPD", "round key"), ("GRID", "key close up"), ("DJ39", "key on the right deck")],
    dome=0.17,
    number="RU111069401",
    detail=["Red letters TAP."],
)
rkey(
    "key_touch",
    "TOUCH key (left deck), FILTER ROLL key (right deck)",
    d(11.80),
    n3(1.96, "as the TAP key", 0.2),
    d(10.86),
    d(12.80),
    [("TOPD", "round key with a hand"), ("SROLL", "right deck key close up"), ("EQFX", "FILTER ROLL lit")],
    dome=0.17,
    number="PT1110619645 (FILTER ROLL)",
    detail=["Left deck: a hand with a T. Right deck: FX and a hand. Red."],
)
rkey(
    "key_dot",
    "Beat grid ADJUST and SLIP, SLIP MODE and RANGE key",
    d(8.02),
    KH,
    d(7.02),
    d(8.82),
    [
        ("TOPD", "four round keys with a dot on each deck"),
        ("GRID", "ADJUST and SLIP close up, lit red"),
        ("SBLEEP", "SLIP MODE beside the lever"),
    ],
    number="PT1110628405 (beat grid), PT1110631603 (SLIP MODE, RANGE)",
    detail=["A round lens 3.0 mm wide in the middle glows red."],
    where="a 3 mm dot in the middle glows red; off, it is dull",
)
rkey(
    "key_shift",
    "SHIFT key",
    d(19.52),
    KH,
    d(18.30),
    d(20.50),
    [("TOPD", "large round key"), ("BON20", "light grey key with a red ring"), ("EQFX", "key lit")],
    colour=GREY,
    material=GREYRUB,
    number="RU111069202",
    detail=["Light grey rubber with a red ring 12.8 mm wide and the word SHIFT inside it."],
    where="ring and word glow red",
)
key(
    "key_browse",
    "Browse key (BACK, FWD, CRATES, PREPARE, FILES, LOAD A, LOAD PREPARE, LOAD B)",
    d(16.0),
    d(8.0),
    n3(1.79, None, 0.2),
    d(15.0),
    d(7.0),
    (d(17.0), d(9.0)),
    own_hole=(d(17.0), d(9.0)),
    number="RU111063001",
    refs=[("TOPD", "eight keys"), ("SBROWSE", "keys close up"), ("PLATE", "their openings in the bare plate")],
    detail=["No frame: the key stands straight in the gloss plate."],
)
rkey(
    "key_panel",
    "PANEL / VIEW key",
    d(8.00),
    n3(1.53, "small mixer keys", 0.25),
    d(7.00),
    d(8.90),
    [("TOPD", "round key"), ("SBROWSE", "key at the left edge")],
    own_hole=d(8.90),
    number="PT1110631603",
    detail=["No frame. Red dot of light in the middle."],
    where="the middle glows red",
)
rkey(
    "key_fxab",
    "FX assign key A or B (channels and MASTER FX)",
    d(8.02),
    n3(1.53, "small mixer keys", 0.25),
    d(7.02),
    d(9.00),
    [("TOPD", "ten round keys"), ("SMFX", "pair close up"), ("EQFX", "pairs above the GAIN knobs")],
    own_hole=d(9.00),
    number="PT1110628407",
    detail=["No frame. Letter A or B glows red."],
)
rkey(
    "key_pfl",
    "Headphone cue key",
    d(8.00),
    n3(1.53, "small mixer keys", 0.25),
    d(7.00),
    d(8.90),
    [("TOPD", "four round keys with a headphone"), ("KNOBS", "keys close up"), ("BON15", "keys off")],
    own_hole=d(8.90),
    number="PT1110631615",
    detail=["No frame. Red headphone symbol 3.9 x 3.7 mm."],
)
PADC = "#5b5f60"
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=d(28.0), d=d(28.0), h=n3(2.99, "flat top of the pads", 0.2), corner_r=d(0.5)),
    look=dict(type="performance_pad", style="pad_rgb", cap_color=PADC),
    dims=dict(
        opening_w=est(28.6, "0.3 mm of play all round; the drawing shows no gap", 0.4),
        opening_d=est(28.6, "0.3 mm of play all round; the drawing shows no gap", 0.4),
        light_body_h=n3(1.0, "edge between the light body and the grey top", 0.3),
        side_top_w=d(27.55, "second outline"),
        top_w=d(25.51),
        top_d=d(25.51),
        top_edge_r=n3(1.0, None, 0.25),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(inset=[[0, -BELOW], [0, 1.0]], w=28.0, d=28.0, r=0.6, colour="#4a6af0", glow=0.6),
            dict(inset=[[0.05, 1.0], [0.22, 2.0], [0.45, 2.5], [0.8, 2.85], [1.25, 3.0]], w=28.0, d=28.0, r=0.6, colour=PADC),
        ],
    ),
    material="two rubbers in one mould: clear body, grey top",
    colour=f"{PADC} top, clear body",
    finish="matt, fine grain",
    light=dict(colour="#4a6af0", where="only the clear lower edge glows, any colour (RGB); off, it is milky blue grey"),
    motion=dict(kind="press, velocity sensitive", axis="z", travel_mm=est(1.0, "force sensor under the pad", 0.5)),
    maker_part="RU1110687",
    refs=[
        ("PADS", "pads close up, coloured lower edge"),
        ("TOPD", "plan, three nested outlines"),
        ("PADMAT", "eight pads in one mat"),
        ("RGB", "glowing edge close up"),
        ("BON17", "grey tops, lamps off"),
    ],
    build=[
        "Clear body up to 1.0 mm, grey top above it.",
        "Lean the grey sides in 0.2 mm, round the top edge 1 mm.",
        "Emission only on the clear body.",
    ],
    detail=[
        "The grey top hides the light, so a bright line shows only at the foot of the pad.",
        "All eight pads of a deck hang together under the plate.",
    ],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
KNOBH = dict(
    eq=est(16.4, "first guess, set by the height sweep", 1.0),
    level=est(16.9, "first guess, set by the height sweep", 1.0),
    filter=est(16.9, "first guess, set by the height sweep", 1.0),
)
s3 = lambda L: [
    [round(a * K3, 2), round(b * K3, 2) if b > -1 else b] for a, b in L
]  # an outline read on the NS7III drawing, brought to this scale


def flutes(angles, z0, z1, rtop, depth, wide, grow=0.4, deep=2.0):
    """grooves that get wider and deeper toward the top of the knob"""
    m = rtop - depth + deep / 2
    return [
        dict(inset=[[grow, 0], [0, round(z1 - z0, 2)]], w=wide, d=deep, r=0.25, at=polar(m, a) + [z0], turn=round(a, 2), cut=True)
        for a in angles
    ]


def pointer(z, w, side=()):
    """white rib from the middle of the top over the edge and down the side; side: [radius, height] from the top to the foot"""
    out = [[0, z], *side]
    back = [[max(0, a - 0.35), b - 0.35] for a, b in reversed(side)] + [[0, z - 0.5]]
    return dict(pts=[[round(a, 2), round(b, 2)] for a, b in out + back + [[0, z]]], d=w, turn=-90, colour="#f0f0f0")


SOFT = "plastic with a soft matt coat"
TURN = lambda deg=300, how="end marks MIN and MAX at 210 and 150 degrees": dict(kind="rotate", axis="z", range_deg=d(deg, how, 5))
A11 = [round(19.3 + 360 / 11 * k, 2) for k in range(11)]
P.part(
    "knob_fx",
    "FX 1, FX 2, FX 3 and BEAT encoder knob",
    "encoder",
    dict(dia=d(10.07, "body above the skirt"), skirt_dia=d(12.0, "foot"), h=n3(17.17, "flat top")),
    look=dict(type="encoder", style="fluted lit_ring", cap_color="#c6c8ca", body_color=KNOBC, ribs=11, light=RED),
    dims=dict(
        skirt_top_dia=d(11.82, "at 3 mm"),
        body_top_dia=n3(9.40, "at 16.5 mm"),
        top_dia=d(7.90, "inside the chamfer"),
        cap_dia=d(7.03, "spun disc"),
        flute_count=d(11, "grooves counted", 0),
        flute_w=d(1.45, "at the top"),
        flute_depth=d(0.32, "at the top", 0.15),
        first_flute_deg=d(19.3, "from the rear edge, clockwise", 2),
        ring_hole_dia=d(13.72),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(
                rz=s3(
                    [[0, -BELOW], [5.98, -BELOW], [5.98, 0], [5.90, 2.96], [5.0, 5.16], [4.70, 16.4], [3.93, 17.17], [0, 17.17]]
                )
            )
        ]
        + flutes(A11, 5.3, 17.7, 4.72, 0.32, 1.45)
        + [dict(cyl=[7.03, 0.12], at=[0, 0, 17.19], colour="#c6c8ca", metal=True, bevel=0.05)],
    ),
    material=SOFT + ", spun disc on top",
    colour=f"{KNOBC} body, #c6c8ca cap",
    finish="matt black, silver spun cap, no pointer",
    motion=dict(kind="rotate without end, touch sensitive", axis="z", range_deg=None),
    maker_part="TWPT11106504",
    refs=[
        ("TOPD", "plan with eleven grooves"),
        ("N3F", "whole side outline, same knob on the NS7III"),
        ("EQFX", "four knobs with lamp rings"),
        ("BON20", "knobs from the front"),
    ],
    build=["Revolve the outline.", "Cut 11 grooves that fade out toward the foot.", "Lay the spun silver disc on top."],
    detail=["The silver cap is what the finger touches in Touch Mode.", "No pointer: the lamp ring shows the value."],
)
A10 = [round(360 / 11 * k, 2) for k in range(1, 11)]
P.part(
    "knob_time",
    "START TIME, STOP TIME and front knob",
    "knob",
    dict(dia=n3(9.9, "body above the skirt"), skirt_dia=n3(12.0, "foot"), h=n3(14.71, "flat top")),
    look=dict(type="knob", style="fluted pointer", cap_color=KNOBC, body_color=KNOBC, ribs=11),
    dims=dict(
        skirt_h=n3(2.46),
        body_foot_dia=n3(10.2, "at 4.7 mm"),
        body_top_dia=n3(9.5, "at 14.2 mm"),
        top_dia=n3(8.4, "inside the chamfer"),
        top_dish_dia=d(6.7),
        pointer_w=d(0.75),
        pointer_reach=d(6.2, "from the axis, at the foot"),
        pointer_rises_above_cap=n3(0.40),
        flute_count=d(10, "grooves counted, the pointer takes the place of the eleventh", 0),
        flute_w=d(1.4, "at the top"),
        flute_depth=d(0.3, None, 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face; on the front wall the knob sits 1.47 mm deeper",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(
                rz=s3(
                    [
                        [0, -BELOW],
                        [6.0, -BELOW],
                        [6.0, 2.46],
                        [5.1, 4.66],
                        [4.75, 14.16],
                        [4.2, 14.71],
                        [3.35, 14.71],
                        [3.25, 14.61],
                        [0, 14.61],
                    ]
                )
            )
        ]
        + flutes(A10, 4.8, 15.1, 4.77, 0.3, 1.4)
        + [pointer(15.17, 0.75, s3([[4.35, 15.11], [4.95, 14.55], [5.32, 4.66], [6.2, 2.5]]))],
    ),
    material=SOFT,
    colour=f"{KNOBC} body, #f0f0f0 pointer",
    finish="matt black, white pointer",
    maker_part="PT0710621101",
    motion=TURN(),
    refs=[
        ("TOPD", "plan of the two TIME knobs; the front knobs from the side"),
        ("N3F", "side outline, same knob on the NS7III"),
        ("STIME", "both knobs close up"),
        ("BON10", "front knob straight on"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 10 grooves at 32.7 degree steps, none at the pointer.",
        "White rib 0.75 mm wide from the middle over the edge and down to the foot.",
    ],
)
A12 = [round(360 / 13 * k, 2) for k in range(1, 13)]
he = KNOBH["eq"]
z = float(he)
P.part(
    "knob_eq",
    "GAIN, TREBLE, MID and BASS knob",
    "knob",
    dict(dia=d(11.44, "body above the skirt"), skirt_dia=d(13.42), h=he),
    look=dict(type="knob", style="fluted pointer", cap_color="#c6c8ca", body_color=KNOBC, ribs=13),
    dims=dict(
        opening_dia=d(15.0),
        top_dia=d(8.81, "inside the chamfer"),
        cap_dia=d(7.87, "spun disc"),
        cap_inner_dia=d(7.67),
        pointer_w=d(1.0),
        pointer_reach=d(7.03, "from the axis, at the foot"),
        flute_count=d(12, "grooves counted, the pointer takes the place of the thirteenth", 0),
        flute_w=d(1.4, "at the top"),
        flute_depth=d(0.5, None, 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(rz=[[0, -BELOW], [6.71, -BELOW], [6.71, 1.6], [5.74, 3.9], [5.22, round(z - 0.75, 2)], [4.4, z], [0, z]])]
        + flutes(A12, 4.1, z + 0.4, 5.22, 0.5, 1.4)
        + [
            dict(cyl=[7.87, 0.12], at=[0, 0, round(z - 0.04, 2)], colour="#c6c8ca", metal=True, bevel=0.05),
            pointer(z + 0.35, 1.0, [[4.5, z + 0.35], [5.4, z - 0.3], [5.95, 3.9], [7.03, 1.7]]),
        ],
    ),
    material=SOFT + ", spun disc on top",
    colour=f"{KNOBC} body, #c6c8ca cap, #f0f0f0 pointer",
    finish="matt black, silver spun cap, white pointer",
    maker_part="TWPT11106502",
    motion=TURN(),
    refs=[
        ("TOPD", "plan with grooves, cap and pointer"),
        ("KNOBS", "rows of knobs close up"),
        ("EQFX", "knobs from the right"),
        ("DJ30", "one knob straight from above"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 12 grooves at 27.7 degree steps, none at the pointer.",
        "Spun silver disc on top; white rib from the middle over the edge and down to the foot.",
    ],
    detail=["The silver cap is touch sensitive (TREBLE, MID, BASS)."],
    unknown=["the side outline is not drawn in any manual: heights come from angled pictures"],
)
for i, name, col, num, refs in (
    (
        "knob_level",
        "BOOTH and MASTER knob",
        "#101012",
        "TWPT1110649802",
        [
            ("TOPD", "plan with lobes and pointer"),
            ("SBROWSE", "BOOTH knob at the edge"),
            ("ORTHO", "both knobs straight from above"),
        ],
    ),
    (
        "knob_filter",
        "Channel FILTER knob",
        "#c6c8ca",
        "TWPT1110649801",
        [
            ("TOPD", "plan with lobes and pointer"),
            ("SFILT", "knob close up"),
            ("KNOBS", "four knobs in a row"),
            ("BON15", "four knobs from the front"),
        ],
    ),
):
    hk = KNOBH[i[5:]]
    z = float(hk)
    P.part(
        i,
        name,
        "knob",
        dict(dia=d(17.36, "body with its lobes"), skirt_dia=d(17.98), h=hk),
        look=dict(type="knob", style="fluted pointer", cap_color=col, body_color=KNOBC, ribs=11),
        dims=dict(
            opening_dia=d(19.70),
            top_dia=d(15.09, "inside the chamfer"),
            cap_dia=d(13.43, "spun disc"),
            cap_inner_dia=d(13.03),
            pointer_w=d(1.5),
            pointer_len=d(9.99),
            pointer_reach=d(9.13, "from the axis, at the foot"),
            flute_count=d(10, "grooves counted, the pointer takes the place of the eleventh", 0),
            flute_w=d(1.76, "12.2 degrees wide"),
            flute_depth=d(0.4, None, 0.15),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="TOPD",
            tol=0.3,
            solids=[
                dict(rz=[[0, -BELOW], [8.99, -BELOW], [8.99, 1.0], [8.68, 1.5], [8.23, round(z - 0.8, 2)], [7.55, z], [0, z]])
            ]
            + flutes(A10, 1.5, z + 0.4, 8.23, 0.4, 1.76, grow=0.3)
            + [
                dict(cyl=[13.43, 0.12], at=[0, 0, round(z - 0.04, 2)], colour=col, metal=col != "#101012", bevel=0.05),
                pointer(z + 0.35, 1.5, [[7.63, z + 0.35], [8.43, z - 0.4], [8.93, 1.5], [9.13, 1.0]]),
            ],
        ),
        material=SOFT + ", spun disc on top",
        colour=f"{KNOBC} body, {col} cap, #f0f0f0 pointer",
        finish="matt black, " + ("black" if col == "#101012" else "silver") + " spun cap, white pointer",
        maker_part=num,
        motion=TURN(),
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut 10 wide shallow grooves at 32.7 degree steps, none at the pointer.",
            "Spun disc on top; white rib 1.5 mm wide from 1 mm short of the middle over the edge and down to the foot.",
        ],
        unknown=["the side outline is not drawn in any manual: heights come from angled pictures"],
    )
A18 = [round(1.4 + 20 * k, 2) for k in range(18)]
P.part(
    "knob_scroll",
    "Scroll knob (browse encoder)",
    "encoder",
    dict(dia=d(16.55, "body above the skirt"), skirt_dia=d(19.27, "foot"), h=n3(18.78, "upper rim")),
    look=dict(type="encoder", style="large fluted", cap_color="#121214", body_color=KNOBC, ribs=18),
    dims=dict(
        opening_dia=d(21.0),
        skirt_top_dia=n3(18.9, "at 3.3 mm"),
        body_top_dia=n3(14.6, "at 18.3 mm"),
        top_dia=d(13.17, "inside the chamfer"),
        dish_dia=d(12.02),
        dish_floor_dia=d(10.97),
        dish_depth=est(0.4, "the top is dished, two circles are drawn", 0.3),
        flute_count=d(18, "grooves counted", 0),
        flute_w=d(1.45, "at the top"),
        flute_depth=d(0.6, None, 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(
                rz=s3(
                    [
                        [0, -BELOW],
                        [9.6, -BELOW],
                        [9.6, 0],
                        [9.45, 3.3],
                        [8.2, 5.5],
                        [7.3, 18.26],
                        [6.55, 18.78],
                        [5.98, 18.78],
                        [5.4, 18.38],
                        [0, 18.38],
                    ]
                )
            )
        ]
        + flutes(A18, 5.6, 19.3, 7.33, 0.6, 1.45, grow=0.35),
    ),
    material=SOFT,
    colour=KNOBC,
    finish="matt black, no pointer",
    maker_part="PT0710620801, PT11106530",
    motion=dict(
        kind="rotate without end, and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)
    ),
    refs=[
        ("TOPD", "plan with eighteen grooves"),
        ("N3F", "side outline, same knob on the NS7III"),
        ("SBROWSE", "knob close up"),
        ("DJ4", "knob behind the mixer"),
    ],
    build=["Revolve the outline with the dished top.", "Cut 18 grooves at 20 degree steps."],
)

RINGA = [round(-135 + 27 * k, 1) for k in range(11)]
P.part(
    "fx_ring",
    "Lamp ring disc round an FX knob",
    "ring",
    dict(dia=d(31.54), h=est(1.5, "thin moulded disc, edge not visible", 0.7)),
    look=dict(type="ring", style="fx_led_ring"),
    dims=dict(
        opening_dia=d(32.20),
        hole_dia=d(13.72),
        slot_count=d(11, "slots counted", 0),
        slot_w=d(1.91),
        slot_len=d(4.82),
        slot_radius=d(12.25, "to the middle of a slot"),
        slot_from_deg=d(-135, None, 1),
        slot_to_deg=d(135, None, 1),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(
                xy=circle(31.54, 72),
                holes=[circle(13.72)]
                + [
                    [
                        [
                            round(p[0] * cos(rad(a)) - p[1] * sin(rad(a)) + polar(12.25, a)[0], 3),
                            round(p[0] * sin(rad(a)) + p[1] * cos(rad(a)) + polar(12.25, a)[1], 3),
                        ]
                        for p in rr(1.91, 4.82, 0.45, 3)
                    ]
                    for a in RINGA
                ],
                h=1.5,
            )
        ],
    ),
    material="plastic",
    colour="#121214",
    finish="satin black",
    refs=[
        ("TOPD", "eight discs with eleven slots each"),
        ("EQFX", "discs close up, slots lit red"),
        ("BON20", "discs with lamps off: milky blue grey slots"),
    ],
    build=[
        "Flat disc 1.5 mm thick, hole for the knob, eleven radial slots at 27 degree steps, open at the front.",
        "Drop it into the round cut-out: 0.3 mm dark gap.",
    ],
    unknown=["thickness"],
)
P.part(
    "fx_lens",
    "Light part under the lamp ring, one lamp in each slot",
    "lens",
    dict(dia=d(29.3, "outer ends of the slots"), h=est(1.4, "fills the slots, flush with the disc", 0.7)),
    look=dict(type="led", style="fx_led_ring", light=RED),
    dims=dict(
        window_w=d(1.71, "slot less 0.1 mm each side"), window_len=d(4.62, "slot less 0.1 mm each side"), count=d(11, None, 0)
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(xy=rr(1.71, 4.62, 0.4, 3), h=1.4, at=polar(12.25, a) + [0], turn=a, colour=RED, glow=1.0) for a in RINGA]
        + [dict(rz=[[9.7, 0], [14.7, 0], [14.7, 0.3], [9.7, 0.3], [9.7, 0]], colour="#d8dade", alpha=0.6)],
    ),
    material="clear plastic",
    colour="#d8dade clear",
    finish="clear, frosted windows",
    light=dict(colour=RED, where="eleven windows, red; off, they are milky blue grey"),
    maker_part="PT11106479",
    refs=[("TOPD", "eleven slots"), ("EQFX", "lit slots"), ("LAMPR", "the clear part alone")],
    build=["Eleven small windows on a clear ring under the disc, flush with it."],
)

# ---- faders --------------------------------------------------------------------------------------------------------------
CW = d(19.81, "long side of the cap")
CH = n3(17.26, "top of the channel fader cap above the top face")
NARROW = s3(
    [
        [-4.48, 2.35],
        [4.48, 2.35],
        [3.16, 15.5],
        [2.7, 16.55],
        [1.95, 17.1],
        [1.19, 17.26],
        [-1.19, 17.26],
        [-1.95, 17.1],
        [-2.7, 16.55],
        [-3.16, 15.5],
    ]
)
WIDE = s3([[-9.87, 2.35], [9.87, 2.35], [9.75, 16.7], [9.2, 17.26], [-9.2, 17.26], [-9.75, 16.7]])
P.part(
    "cap_fader",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(cap=dict(w=CW, d=d(9.0, "foot"), h=CH, color="#0f0f10", finish="satin", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader", shape="fin"),
    dims=dict(
        underside_above_panel=n3(2.35, "channel fader; 1.70 on the crossfader"),
        top_d=n3(2.38, "flat top"),
        shoulder_d=n3(6.32, "at 15.6 mm"),
        top_w=n3(19.5),
        line_w=d(1.0),
        notch_w=d(2.0),
        notch_len=d(5.1, "at both ends of the top"),
    ),
    profile=dict(
        kind="solids",
        base="top face; the cap floats 2.36 mm above it",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(pts=WIDE, d=9.2, within=dict(pts=NARROW, d=30, turn=90)),
            dict(box=[5.1, 2.0, 1.2], at=[7.4, 0, 16.92], cut=True),
            dict(box=[5.1, 2.0, 1.2], at=[-7.4, 0, 16.92], cut=True),
        ]
        + [dict(box=[4.9, 1.0, 0.35], at=[s * 7.3, 0, 16.89], colour="#f0f0f0") for s in (1, -1)]
        + [
            dict(
                pts=s3([[s * 9.7, 2.6], [s * 9.95, 2.6], [s * 9.83, 16.8], [s * 9.6, 17.1], [s * 9.5, 17.1]]),
                d=1.0,
                colour="#f0f0f0",
            )
            for s in (1, -1)
        ],
    ),
    material="plastic",
    colour="#0f0f10 cap, #f0f0f0 lines",
    finish="satin black, white lines",
    maker_part="PT11106163",
    motion=dict(kind="slide", travel_mm=d(45.0, "first to last scale line, channel fader")),
    refs=[
        ("TOPD", "plan of all five caps"),
        ("N3F", "front and side outline, same cap on the NS7III"),
        ("XF", "cap from the side and the end"),
        ("MIXD", "caps from above"),
        ("CAPF", "the cap alone"),
    ],
    build=[
        "Body shared by the two outlines.",
        "Cut the two shallow notches in the top, 5.1 mm long from each end.",
        "White line 1 mm wide in the notches and down both ends.",
    ],
    detail=["The same cap is used on all four channel faders and, turned 90 degrees, on the crossfader."],
)
P.part(
    "lever_channel",
    "Channel fader lever",
    "lever",
    dict(w=n3(1.2), d=est(4.0, "usual lever of a slide pot; the slot hides it", 1.5), h=n3(9.56, "ends inside the cap")),
    look=dict(type="lever"),
    dims=dict(below_top_face=est(2.0, "goes down into the slot", 1)),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 4.0, 11.6], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("N3F", "thin tongue under each cap"), ("MIXD", "gap between cap and plate")],
    build=["Flat metal tongue from the slot into the cap."],
)
P.part(
    "lever_cross",
    "Crossfader lever",
    "lever",
    dict(w=est(1.2, "as the channel fader lever", 0.5), d=n3(3.9), h=n3(8.96, "ends inside the cap")),
    look=dict(type="lever"),
    dims=dict(below_top_face=est(2.0, "goes down into the slot", 1)),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 3.9, 11.0], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("N3F", "tongue under the crossfader cap"), ("XF", "cap from the side"), ("DJ5", "module taken out")],
    build=["Flat metal tongue from the slot into the cap."],
    detail=[
        "The crossfader is a module that comes out after the mixer plate is off; its own black plate lies hidden under the mixer plate."
    ],
)
SADDLE = s3(
    [
        [-8.66, 1.69],
        [8.66, 1.69],
        [8.66, 3.6],
        [8.0, 4.3],
        [6.6, 5.2],
        [5.2, 6.5],
        [4.1, 7.9],
        [3.23, 9.0],
        [1.9, 11.0],
        [1.17, 11.6],
        [-1.17, 11.6],
        [-1.9, 11.0],
        [-3.23, 9.0],
        [-4.1, 7.9],
        [-5.2, 6.5],
        [-6.6, 5.2],
        [-8.0, 4.3],
        [-8.66, 3.6],
    ]
)
PWIDE = s3([[-9.97, 1.69], [9.97, 1.69], [9.93, 4.24], [9.84, 9.8], [9.47, 11.65], [-9.47, 11.65], [-9.84, 9.8], [-9.93, 4.24]])
P.part(
    "cap_pitch",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=n3(19.93),
            d=d(17.39),
            h=n3(11.65, "ridge above the top face"),
            color="#0f0f10",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader", shape="saddle"),
    dims=dict(
        underside_above_panel=n3(1.69),
        foot_h=n3(1.9, "upright edge at the front and rear"),
        ridge_d=n3(2.34, "flat ridge"),
        line_w=d(1.0),
        notch_w=d(1.97),
        line_len=d(4.6, "at both ends of the ridge"),
    ),
    profile=dict(
        kind="solids",
        base="top face; the cap floats 1.7 mm above it",
        c="drw",
        src="N3R",
        tol=0.25,
        solids=[
            dict(pts=PWIDE, d=17.39, within=dict(pts=SADDLE, d=30, turn=90)),
            dict(box=[4.8, 1.97, 0.8], at=[7.5, 0, 11.39], cut=True),
            dict(box=[4.8, 1.97, 0.8], at=[-7.5, 0, 11.39], cut=True),
        ]
        + [dict(box=[4.6, 1.0, 0.3], at=[s * 7.35, 0, 11.36], colour="#f0f0f0") for s in (1, -1)],
    ),
    material="plastic",
    colour="#0f0f10 cap, #f0f0f0 lines",
    finish="satin black, white lines",
    maker_part="PT1110612401",
    motion=dict(kind="slide", travel_mm=d(99.9, "first to last scale line")),
    refs=[
        ("TOPD", "plan"),
        ("N3R", "side outline at both ends of the unit, same cap on the NS7III"),
        ("SPITCH", "cap close up"),
        ("CAPP", "the cap alone"),
    ],
    build=["Body shared by the two outlines: a saddle with a ridge across.", "Two notches in the ridge with white lines."],
)
P.part(
    "lever_pitch",
    "Pitch fader lever",
    "lever",
    dict(
        w=est(1.2, "usual lever of a slide pot", 0.5),
        d=est(4.0, "usual lever of a slide pot", 1.5),
        h=est(6.0, "ends inside the cap", 2),
    ),
    look=dict(type="lever"),
    dims=dict(slot_w=d(2.84, "the slot it moves in")),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 4.0, 8.0], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("TOPD", "slot"), ("SPITCH", "cap and slot")],
    build=["Flat metal tongue from the slot into the cap."],
)
PY0, PY1 = d(192.39, "rear end of the cut-out"), d(
    303.8, "as far beyond the last scale line as the other end; the cap hides it in the drawing", 0.8
)
P.part(
    "frame_pitch",
    "Pitch fader slot frame",
    "bezel",
    dict(w=d(5.02), d=PY1 - PY0 - 0.67, h=FH, corner_r=d(0.4)),
    dims=dict(opening_w=d(5.80), opening_d=PY1 - PY0, slot_w=d(2.84), slot_len=PY1 - PY0 - 3.0, proud=PROUD),
    profile=dict(
        kind="solids",
        base="its lowest point, 2.0 mm below the top face",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(inset=[[0, 0], [0, 2.0], [0.14, 2.14]], w=5.02, d=round(float(PY1 - PY0) - 0.67, 2), r=0.4),
            dict(box=[2.84, round(float(PY1 - PY0) - 3.0, 2), 4], at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    refs=[("TOPD", "three nested outlines round the slot"), ("SPITCH", "slot close up"), ("FLAT", "whole slot on both decks")],
    build=["Long narrow frame with the slot cut through.", "Drop it into the cut-out of the plate."],
    unknown=["front end: the cap covers it in the drawing"],
)

# ---- lamps, meters, strip search ----------------------------------------------------------------------------------------
UPS = S(46.21, 237.44, 7.62, 6.73)
UP = poly(UPS)
GLOW = lambda c, where: dict(colour=c, where=where)
P.part(
    "lens_arrow",
    "Take over lamp, arrow",
    "lens",
    dict(w=d(6.97, "inside the cut-out"), d=d(6.07, "inside the cut-out"), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="triangle", light=RED),
    dims=dict(opening_w=UPS.w, opening_d=UPS.h, window_w=d(4.95), window_h=d(4.29)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        opening_outline=dict(xy=UP),
        solids=[
            dict(xy=[[round(a * 0.91, 2), round(b * 0.90, 2)] for a, b in UP], h=1.1, colour=UNLIT),
            dict(xy=[[0, -2.65], [2.47, 1.64], [-2.47, 1.64]], h=0.12, at=[0, 0.4, 1.09], colour=RED, glow=1.0),
        ],
    ),
    material="clear plastic",
    colour=f"{UNLIT} when off",
    finish="gloss",
    light=GLOW(RED, "the inner triangle; off, blue grey"),
    refs=[("TOPD", "nested triangles beside the pitch scale"), ("SPITCH", "arrows and bar"), ("BON21", "arrows, off")],
    build=["Small triangular lens, flush with the plate, glowing inner triangle."],
)
P.part(
    "lens_zero",
    "Pitch 0 % lamp",
    "lens",
    dict(w=d(7.44, "inside the cut-out"), d=d(4.13, "inside the cut-out"), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="rect", light="#f4f6ff"),
    dims=dict(opening_w=d(8.03), opening_d=d(4.72), opening_corner_r=d(0.6), window_w=d(5.02), window_h=d(2.01)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(box=[7.44, 4.13, 1.1], r=0.4, colour=UNLIT),
            dict(box=[5.02, 2.01, 0.12], at=[0, 0, 1.09], colour="#f4f6ff", glow=1.0),
        ],
    ),
    material="clear plastic",
    colour=f"{UNLIT} when off",
    finish="gloss",
    light=GLOW("#f4f6ff", "the inner bar, white; off, blue grey"),
    refs=[("TOPD", "nested bars at the middle of the pitch scale"), ("SPITCH", "bar close up"), ("BON21", "bar, off")],
    build=["Small rectangular lens, flush with the plate, glowing inner bar."],
)


def meter(id, name, w, dd, n, lw, ld, pitch, along, refs, colours):
    """a dark window with a row of lamps behind it"""
    k0 = -(n - 1) / 2 * pitch
    P.part(
        id,
        name,
        "lens",
        dict(w=w, d=dd, h=est(1.3, "lies in the cut-out, 0.33 mm proud", 0.5)),
        look=dict(type="led_meter", style="gloss window"),
        dims=dict(
            opening_w=w,
            opening_d=dd,
            window_w=w - 1.11,
            window_d=dd - 1.11,
            proud=n3(0.33, "step above the plate", 0.15),
            led_w=d(lw),
            led_d=d(ld),
            led_pitch=d(pitch),
            led_count=d(n, "windows counted", 0),
        ),
        profile=dict(
            kind="solids",
            base="its lowest point, 0.97 mm below the top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[dict(inset=[[0.1, 0], [0.1, 1.2], [0.3, 1.3]], w=float(w), d=float(dd), r=0.4, colour="#0c0c0d")]
            + [
                dict(
                    box=[lw, ld, 0.05],
                    at=[0, round(k0 + pitch * i, 2), 1.29] if along == "y" else [round(k0 + pitch * i, 2), 0, 1.29],
                    colour=colours[i],
                    glow=1.0,
                )
                for i in range(n)
            ],
        ),
        material="dark clear plastic",
        colour="#0c0c0d",
        finish="gloss",
        light=GLOW(colours[-1], "rectangular windows; off, they are grey blue"),
        refs=refs,
        build=[
            "Dark strip in the cut-out of the plate, 0.33 mm proud.",
            f"{n} lamps {lw} x {ld} mm at {pitch} mm pitch just under its surface.",
        ],
    )


LEV = ["#e9ecff"] * 2 + [RED] * 9
meter(
    "meter_channel",
    "Channel and master level meter",
    d(5.0),
    d(67.86),
    11,
    1.95,
    4.85,
    6.0,
    "y",
    [
        ("TOPD", "four channel meters and two master meters"),
        ("HOT", "three meters straight from above"),
        ("KNOBS", "meters between the knobs"),
        ("ORTHO", "all six"),
    ],
    LEV,
)
meter(
    "meter_bpm",
    "BPM meter",
    d(67.91),
    d(5.0),
    11,
    4.85,
    1.95,
    6.0,
    "x",
    [("TOPD", "eleven windows"), ("SBPM", "meter close up"), ("ORTHO", "meter with its white middle lamp")],
    [RED] * 5 + ["#f4f6ff"] + [RED] * 5,
)
P.part(
    "lens_usb",
    "USB lamp",
    "lens",
    dict(w=d(5.1), d=d(2.08), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="rect", light=RED),
    dims=dict(opening_w=d(5.80), opening_d=d(2.70), window_w=d(5.02), window_h=d(2.01)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(box=[5.1, 2.08, 1.2], r=0.2, colour=RED, glow=0.9)],
    ),
    material="clear plastic",
    colour=RED,
    finish="gloss",
    light=GLOW(RED, "whole lens"),
    refs=[("TOPD", "small window above the word USB"), ("ORTHO", "lamp straight from above")],
    build=["Small lens flush with the plate."],
)
TRD = est(3.5, "first guess, set by the height sweep", 1.0)
td = float(TRD)
LIP = 0.68
P.part(
    "strip_tray",
    "STRIP SEARCH tray",
    "panel",
    dict(w=d(99.27, "cut-out less the gap"), d=d(23.29, "cut-out less the gap"), h=TRD + LIP + 1.0),
    look=dict(type="panel"),
    dims=dict(
        opening_w=d(99.61),
        opening_d=d(23.59),
        opening_corner_r=d(1.8),
        proud=n3(LIP, "step above the plate", 0.15),
        depth_below_top_face=TRD,
        floor_w=d(89.54),
        floor_d=d(10.04),
        rear_slope_run=d(8.57),
        front_slope_run=d(4.08),
        end_slope_run=d(4.62),
        lip_w=d(0.3, "flat edge round the opening", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(box=[99.27, 23.29, 1.0], r=1.6)]
        + [
            dict(
                pts=[[s * 49.63, 0], [s * 49.63, td + LIP + 1], [s * 49.34, td + LIP + 1], [s * 44.77, 1.0], [s * 44.77, 0]],
                d=23.29,
            )
            for s in (-1, 1)
        ]
        + [
            dict(pts=[[-11.64, 0], [-11.64, td + LIP + 1], [-11.34, td + LIP + 1], [-2.77, 1.0], [-2.77, 0]], d=99.27, turn=90),
            dict(pts=[[11.64, 0], [11.64, td + LIP + 1], [11.34, td + LIP + 1], [7.27, 1.0], [7.27, 0]], d=99.27, turn=90),
        ],
    ),
    material="plastic",
    colour="#101012",
    finish="satin black",
    refs=[
        ("TOPD", "cut-out, lip, slopes and floor"),
        ("STRIP", "tray close up"),
        ("BON20", "tray at an angle, right deck"),
        ("FLAT", "trays straight from above"),
    ],
    build=[
        "Shallow tray: flat floor, four sloping sides (long one at the rear), lip 0.68 mm proud.",
        "Drop it into the cut-out.",
    ],
    unknown=["wall thickness below the plate"],
)
P.part(
    "touch_strip",
    "STRIP SEARCH touch strip",
    "strip",
    dict(w=d(89.54), d=d(10.04), h=est(0.2, "thin foil on the floor of the tray", 0.1)),
    look=dict(type="touch_strip", leds=dict(count=15)),
    material="plastic foil over a ribbon sensor",
    colour="#0b0b0c",
    finish="smooth, a little glossy",
    maker_part="OTFSR5K",
    refs=[("TOPD", "floor of the tray"), ("STRIP", "smooth strip in the tray")],
    build=["Thin smooth strip on the floor of the tray."],
    motion=dict(kind="touch, slide a finger", axis="x", travel_mm=d(89.54)),
)
P.part(
    "strip_lamps",
    "STRIP SEARCH lamp window",
    "lens",
    dict(w=d(94.96, "long side"), d=d(3.9, "measured along the slope", 0.3), h=est(0.35, "thin window on the slope", 0.2)),
    look=dict(type="led", style="row", light=RED),
    dims=dict(short_side_w=d(90.5), led_w=d(4.06), led_d=d(1.57), led_pitch=d(6.0), led_count=d(15, "lamps counted", 0)),
    profile=dict(
        kind="solids",
        base="the rear slope of the tray",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(xy=[[-47.48, -1.95], [47.48, -1.95], [45.27, 1.95], [-45.27, 1.95]], h=0.3, colour="#170b0c")]
        + [dict(box=[4.06, 1.57, 0.06], at=[round(-42.02 + 6.003 * i, 2), 0, 0.29], colour=RED, glow=1.0) for i in range(15)],
    ),
    material="dark clear plastic",
    colour="#170b0c when off",
    finish="gloss",
    light=GLOW(RED, "fifteen bars show the place in the track"),
    refs=[("TOPD", "row of fifteen windows"), ("DJ39", "lamps lit up to the needle place"), ("STRIP", "row of lamps close up")],
    build=["Long flat window on the rear slope of the tray, fifteen lamps in it."],
)

# ---- BLEEP / REVERSE lever, input switches ----------------------------------------------------------------------------------
frame(
    "frame_bleep",
    "BLEEP / REVERSE frame",
    d(20.63),
    d(31.13),
    d(19.93),
    d(30.41),
    d(17.57),
    d(26.78),
    [("TOPD", "nested outlines"), ("SBLEEP", "frame and lever close up"), ("BON22", "left deck")],
    rc=0.55,
    rf=0.4,
)
PV = est(-18.2, "the front and rear face of the drawn lever point to an axis 18 mm below the top face", 2.0)
DR = est(13.95, "the drum meets the front face of the lever 4 to 5 mm below the top face", 1.5)
drum = [[round(13.95 * sin(rad(a)), 2), round(-18.17 + 13.95 * cos(rad(a)), 2)] for a in range(-42, 43, 6)] + [
    [6.0, -14.0],
    [-6.0, -14.0],
]
P.part(
    "lever_bleep",
    "BLEEP / REVERSE lever",
    "lever",
    dict(
        w=d(15.63, "drum"), d=d(18.87, "visible part of the drum"), h=n3r(8.96, "front edge of the end face above the top face")
    ),
    look=dict(type="paddle_lever", style="rocker drum"),
    dims=dict(
        paddle_top_w=d(12.0, "between the rounded ends"),
        paddle_w=d(14.96, "foot of the lever"),
        paddle_thickness=d(3.76, "end face, seen from above and from behind", 0.3),
        lean_deg=d(25.4, "the end face drops 1.6 mm over 3.37 mm to the rear", 3),
        drum_r=DR,
        axis_below_top_face=-PV,
        drum_arc_deg=d(85, "the drum shows 18.9 mm", 6),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD",
        tol=0.5,
        solids=[
            dict(pts=drum, d=15.63, turn=90),
            dict(
                pts=s3([[-14.1, 7.6], [-13.7, 8.2], [-11.2, 9.0], [-10.4, 8.7], [-9.9, 7.9]]) + [[-3.4, -5.0], [-8.2, -5.6]],
                d=14.66,
                turn=90,
                within=dict(
                    pts=[[-7.48, -6], [7.48, -6], [7.03, 2.0], [6.73, 7.2], [6.0, 9.2], [-6.0, 9.2], [-6.73, 7.2], [-7.03, 2.0]],
                    d=60,
                ),
                round=0.4,
            ),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="matt black",
    maker_part="PT1110613001",
    motion=dict(
        kind="tilt to both sides of the middle: BLEEP (rear, springs back) and REVERSE (front, stays)",
        axis="x",
        range_deg=est(40, "usual throw of a three position rocker", 15),
    ),
    refs=[
        ("TOPD", "plan of drum and lever"),
        ("N3R", "lever from behind, 8.96 mm high, same lever on the NS7III"),
        ("SBLEEP", "lever in its frame"),
        ("BLEEPS", "the lever alone"),
    ],
    build=[
        "Drum: sector of a cylinder lying across the opening.",
        "Flat lever 3.75 mm thick rising from the rear part of the drum, leaning 25 degrees to the rear, all edges rounded.",
    ],
    detail=["Drawn and placed in the middle position."],
    unknown=["radius and axis of the drum are worked out from the drawn faces"],
)
P.part(
    "toggle_well",
    "Input switch frame",
    "bezel",
    dict(w=d(12.50), d=d(6.50), h=est(1.6, "thin frame let into the plate", 0.8), corner_r=d(3.21)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=d(12.60),
        opening_d=d(6.60),
        opening_corner_r=d(3.29),
        inner_w=d(11.19),
        inner_d=d(5.20),
        floor_below_top_face=est(1.0, "dark floor under the bat", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(xy=rr(12.5, 6.5, 3.21, 8), holes=[rr(11.19, 5.2, 2.56, 8)], h=1.6),
            dict(xy=rr(11.35, 5.35, 2.6, 8), h=0.6, colour="#050505"),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[("TOPD", "two nested outlines"), ("KNOBS", "four switches close up"), ("BON15", "switches from the front")],
    build=["Oval frame with an oval well."],
)
P.part(
    "toggle_input",
    "Input switch PC / MIC / LINE",
    "switch",
    dict(w=d(4.10), d=d(4.10), h=n3(5.44, "end of the bat above the top face")),
    look=dict(type="switch", style="toggle", position=0.5),
    dims=dict(travel=d(6.5, "three places 3.3 mm apart"), bat_dia=d(4.10)),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.3,
        solids=[dict(rz=s3([[0, -1.0], [1.6, -1.0], [1.75, 2.0], [2.04, 4.6], [1.75, 5.25], [1.1, 5.44], [0, 5.44]]))],
    ),
    material="plastic, light metal look",
    colour="#c9cacc",
    finish="satin silver",
    maker_part="SWSSR-23F14-11K (the switch)",
    motion=dict(kind="slide, three places", axis="x", travel_mm=d(6.5)),
    refs=[("TOPD", "three places drawn"), ("KNOBS", "silver bats close up"), ("BON15", "four switches")],
    build=["Small round silver bat, a little thicker at its end."],
    standard="slide_switch_small",
)

# ---- platter -------------------------------------------------------------------------------------------------------------
AX, AY = S(154.98, 168.66, 207.53).x, S(154.98, 168.66, 207.53).y
P.part(
    "platter_ring",
    "Ring round the platter",
    "bezel",
    dict(dia=d(206.79, "cut-out less the gap"), h=FH),
    look=dict(type="bezel"),
    dims=dict(opening_dia=d(207.53), inner_dia=d(200.25), top_outer_dia=d(206.20), top_inner_dia=d(200.92), proud=PROUD),
    profile=dict(
        kind="solids",
        base="its lowest point, 2.0 mm below the top face",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=[[100.13, 0], [103.4, 0], [103.4, 1.9], [103.1, 2.14], [100.46, 2.14], [100.13, 1.85], [100.13, 0]])],
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black, mirrors the slots of the platter",
    refs=[("TOPD", "five circles outside the platter"), ("PLAT", "black gloss ring close up"), ("DET2", "ring beside the pads")],
    build=["Flat ring 3.27 mm wide, edges rounded, in the round cut-out of the deck plate."],
    unknown=["depth below the plate"],
)
CO = [[98.80, 0.4], [98.80, 0.9], [97.77, 1.81], [87.49, 14.63]]  # the cone of the rim: radius, height above the top face
nx, nz = 12.82 / math.hypot(12.82, 10.28), 10.28 / math.hypot(12.82, 10.28)
SLOTS = [round(360 / 52 * k, 3) for k in range(52)]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=d(197.61), h=n3(14.58, "top above the top face")),
    look=dict(type="platter", style="platter", platter_color="#c9cacc"),
    dims=dict(
        cone_foot_dia=n3(194.8, "at 1.8 mm"),
        cone_top_dia=d(174.97),
        slot_count=d(52, "slots counted", 0),
        slot_pitch_deg=d(6.923, "360 / 52", 0.02),
        first_slot_deg=d(0, "a slot points straight to the rear", 0.5),
        slot_w=d(2.0),
        slot_from_h=n3(2.56),
        slot_to_h=n3(12.56),
        slot_radius=d(93.15, "middle of the slot seen from above"),
        slot_depth=est(3.0, "dark inside, depth not visible", 1.5),
        underside_above_top_face=est(0.4, "dark gap under the rim", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[dict(rz=[[0, 0.4]] + CO + [[0, 14.63]])]
        + [
            dict(
                box=[2.0, 12.85, 6.0],
                r=0.98,
                at=polar(93.13 - 3 * nx, a) + [round(7.59 - 3 * nz, 3)],
                axis=[round(nx * sin(rad(a)), 5), round(-nx * cos(rad(a)), 5), round(nz, 5)],
                cut=True,
            )
            for a in SLOTS
        ],
    ),
    material="aluminium, turned and slotted",
    colour="#c9cacc",
    finish="spun aluminium with circular hairlines, bright edges",
    maker_part="MT110446905",
    motion=dict(kind="rotate, motorized 33 1/3 and 45 rpm", axis="z", range_deg=None),
    refs=[
        ("TOPD", "52 slots, edge circles"),
        ("N3F", "side outline with every slot, same platter on the NS7III"),
        ("PLAT", "rim and slots close up"),
        ("PLATTER", "the platter without the vinyl"),
    ],
    build=[
        "Turn the cone.",
        "Cut 52 rounded slots, 2 mm wide, 3 mm deep, at right angles to the cone.",
        "Black inside the slots.",
    ],
    detail=[
        "Pins under the platter fit holes in the motor (user guide p.3).",
        "The spare part picture shows the top: flat plate with a raised middle.",
    ],
    unknown=["depth of the slots", "underside"],
)
P.part(
    "slipmat",
    "Slipmat",
    "platter",
    dict(dia=n3(164.4), h=n3(0.49)),
    look=dict(type="platter", style="slipmat"),
    material="felt",
    colour="#2a2a2b",
    finish="matt charcoal felt with a silver print, wholly covered by the vinyl",
    maker_part="NM1105102",
    refs=[
        ("N3F", "thin line between platter and vinyl"),
        ("M3", "how the platter goes together"),
        ("SLIP", "the slipmat alone"),
        ("PLAT", "dark gap under the vinyl"),
    ],
    build=["Thin felt disc on the platter."],
    detail=["The spare part picture shows a hole for the spindle in the middle; leave the maker mark on it blank."],
)
P.part(
    "vinyl",
    "Control vinyl, 7 inch",
    "platter",
    dict(dia=n3(173.4), h=n3(1.99)),
    look=dict(type="platter", style="vinyl", cap_color="#0c0c0d"),
    dims=dict(
        edge_r=n3(0.8),
        label_dia=photo(83.6, "PLAT", "edge of the printed label, height corrected", 1.0),
        track_from_dia=photo(173, "FLAT", "grooves run to the edge", 2),
        step_dia=photo(112, "PLAT", "the grooves end here, inside it the surface is smooth with fine double lines", 3),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, 15.43 mm above the top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[dict(rz=s3([[0, 0], [86.0, 0], [86.5, 0.25], [86.7, 0.8], [86.7, 1.2], [86.5, 1.75], [86.0, 1.99], [0, 1.99]]))],
    ),
    material="pressed vinyl",
    colour="#0c0c0d",
    finish="gloss with fine circular grooves, one bright wedge of light on each side",
    maker_part="TWMT1104419601 (kit)",
    motion=dict(kind="turns with the platter, slips under the hand", axis="z", range_deg=None),
    refs=[
        ("N3F", "side outline"),
        ("PLAT", "grooves and smooth inner zone"),
        ("KIT45", "the vinyl alone"),
        ("BON22", "vinyl on the left platter"),
    ],
    build=[
        "Disc 2 mm thick with a rounded edge.",
        "Fine circular grooves outside 112 mm (bump), smooth inside, fine double lines.",
        "Label in the middle.",
    ],
)
P.part(
    "vinyl_label",
    "Vinyl label",
    "label",
    dict(
        dia=photo(83.6, "PLAT", "printed edge, height corrected", 1.0), h=est(0.08, "printed paper pressed into the vinyl", 0.05)
    ),
    look=dict(type="label"),
    dims=dict(
        ring_outer_dia=photo(80.8, "PLAT", "white ring", 1.0),
        ring_inner_dia=photo(78.0, "PLAT", "white ring", 1.0),
        bar_w=photo(4.85, "PLAT", "white bar from the adapter to the ring", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="the vinyl",
        c="photo",
        src="PLAT",
        tol=0.6,
        solids=[
            dict(cyl=[83.6, 0.06]),
            dict(rz=[[39.0, 0.05], [40.4, 0.05], [40.4, 0.08], [39.0, 0.08], [39.0, 0.05]], colour="#e4e5e6"),
            dict(box=[19.2, 4.85, 0.03], at=[30.0, 0, 0.05], colour="#e4e5e6"),
        ],
    ),
    material="printed paper",
    colour="#565658 print, #e4e5e6 ring and bar",
    finish="matt dark grey",
    refs=[
        ("PLAT", "label with ring and bar"),
        ("BON22", "label on the left platter"),
        ("KIT45", "label straight from above"),
        ("DET2", "label at a low angle"),
    ],
    build=[
        "Thin grey disc, white ring near its edge, white bar from the adapter to the ring.",
        "Opposite the bar the maker and product marks are printed: leave them blank.",
    ],
)
HOLES3 = []
OPN = json.load(open(P.raw + "/work/adapter_opening.json"))
OPN = OPN if isinstance(OPN, list) else OPN.get("outline") or OPN.get("pts")
for a_ in (0, 120, 240):
    HOLES3.append(
        [[round(p[0] * cos(rad(a_)) - p[1] * sin(rad(a_)), 2), round(p[0] * sin(rad(a_)) + p[1] * cos(rad(a_)), 2)] for p in OPN]
    )
P.part(
    "adapter_45",
    "45 rpm adapter",
    "platter",
    dict(dia=d(42.01), h=n3(3.9, "its flat top above the vinyl")),
    look=dict(type="ep_adaptor"),
    dims=dict(
        flat_top_dia=d(35.29),
        web_h=photo(3.0, "PLAT", "the three arms lie a little lower than the ring", 0.6),
        hole_count=d(3, "comma shaped openings", 0),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, on the vinyl",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=s3([[0, 0], [20.92, 0], [20.92, 0.9], [20.6, 2.0], [19.8, 3.0], [18.7, 3.65], [17.58, 3.9], [0, 3.9]]))]
        + [dict(xy=q, h=6, at=[0, 0, -1], cut=True) for q in HOLES3],
    ),
    material="cast metal, polished",
    colour="#d2d4d5",
    finish="bright satin chrome",
    maker_part="TWMT1104419601 (kit)",
    refs=[
        ("TOPD", "ring with three comma shaped openings"),
        ("N3F", "quarter round edge"),
        ("PLAT", "adapter close up"),
        ("KIT45", "adapter alone"),
    ],
    build=[
        "Low disc with a quarter round edge.",
        "Cut the three comma shaped openings through; the grey label shows in them.",
        "Round all edges.",
    ],
    detail=["It turns freely: its openings lie differently on every picture."],
)
P.part(
    "adapter_hub",
    "Hub of the 45 rpm adapter",
    "platter",
    dict(dia=n3(13.94), h=n3(6.7, "from the adapter to the dome")),
    look=dict(type="spindle"),
    dims=dict(
        top_dia=n3(12.7, "1 mm below the dome"),
        top_flat_dia=d(12.05),
        bore_dia=d(6.1, "the spindle passes through"),
        screw_hole_h=photo(3.6, "PLAT", "middle of the side hole above the adapter", 0.6),
        screw_hole_dia=photo(3.2, "PLAT", "dark hole in the side", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, on the adapter",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(rz=s3([[3.02, 0], [6.97, 0], [6.35, 5.7], [6.0, 6.4], [5.6, 6.7], [3.02, 6.7], [3.02, 0]])),
            dict(cyl=[3.3, 6], at=[0, 3.2, 3.6], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="nickel plated steel",
    colour="#b9b8b0",
    finish="turned, bright nickel",
    refs=[
        ("N3F", "cone under the spindle tip"),
        ("TOPD", "two circles, screw toward the player"),
        ("DJ45", "cone with the screw hole"),
    ],
    build=["Turned cone with a bore for the spindle.", "Side hole for the set screw, toward the player."],
)
P.part(
    "adapter_screw",
    "Set screw of the adapter",
    "screw",
    dict(dia=photo(3.0, "DJ45", "fills the side hole", 0.4), h=est(4.0, "usual M3 set screw", 1)),
    look=dict(type="screw", style="set_screw hex"),
    dims=dict(socket_af=est(1.5, "hex socket of an M3 set screw", 0.3)),
    profile=dict(
        kind="solids", base="inside the hub", solids=[dict(cyl=[3.0, 2.6]), dict(cyl=[1.7, 1.2], at=[0, 0, 1.6], cut=True)]
    ),
    material="steel",
    colour="#1a1a1b",
    finish="black oxide",
    refs=[("DJ45", "dark screw in the side of the hub"), ("M3", "step 4: tighten the screw with the allen wrench")],
    build=["Set screw with a hex socket, sunk in the side of the hub."],
)
P.part(
    "spindle",
    "Spindle",
    "platter",
    dict(dia=d(6.0), h=n3(34.96, "from the top face to the round tip")),
    look=dict(type="spindle"),
    dims=dict(
        visible_h=n3(7.0, "above the hub"), tip_r=d(3.0, "half round tip"), notch=est(0.8, "flat for the set screw, hidden", 0.5)
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="N3F",
        tol=0.25,
        solids=[
            dict(
                rz=[[0, 0], [3.0, 0], [3.0, 32.09]]
                + [[round(3.0 * cos(rad(a)), 3), round(32.09 + 3.0 * sin(rad(a)), 3)] for a in range(15, 91, 15)]
            )
        ],
    ),
    material="steel",
    colour="#c4c6c9",
    finish="polished",
    refs=[("N3F", "tip above the hub"), ("DJ45", "polished tip close up"), ("M3", "notch in the spindle")],
    build=["Round pin with a half round tip."],
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
YM = (YF + YR) / 2
ZB = 28.24  # middle of the panels in depth; lowest point of the end cheek
ARM = [
    [3.0, 49.64],
    [23.23, 29.41],
    [24.4, 28.6],
    [26.07, 28.24],
    [49.31, 28.24],
    [50.73, 28.83],
    [51.31, 30.24],
    [50.73, 31.66],
    [10.77, 71.58],
    [10.0, 72.06],
    [9.36, 72.17],
    [3.0, 72.17],
]
CHEEK_W = 51.31
SF, SR = [(9.9, 57.3), (29.5, 38.3)], [(9.9, 57.0), (29.5, 37.8)]  # screws of the arms, front and rear: x, z
SE = [(12.5, 62.2), (121.9, 62.2), (263.6, 62.2)]  # screws of the end wall: y, z
cx_, cy_ = CHEEK_W / 2, Df / 2
half = lambda r_, x0, y0, n=6: [
    [round(x0 + r_ - r_ * cos(rad(a)), 3), round(y0 + r_ - r_ * sin(rad(a)), 3)] for a in [90 * i / n for i in range(n + 1)]
]  # rounded corner from the side to the rear edge
cor = half(3.0, 0, 0)
inn = half(0.5, 3.0, 2.99)
top_ = cor + [[8, 0], [8, 2.99]] + inn[::-1]
plan_c = [[round(a - cx_, 3), round(b - cy_, 3)] for a, b in top_ + [[a, round(Df - b, 3)] for a, b in reversed(top_)]]
sol = [dict(xy=plan_c, h=round(72.17 - 50.12, 2), at=[0, 0, round(50.12 - ZB, 2)])]
sol += [
    dict(pts=[[round(a - cx_, 2), round(b - ZB, 2)] for a, b in ARM], d=2.99, at=[0, s * round(cy_ - 1.495, 3), 0])
    for s in (1, -1)
]
sol += [
    dict(cyl=[5.96, 8], at=[round(x - cx_, 2), round(s * (cy_ - 4), 2), round(z_ - ZB, 2)], axis=[0, s, 0], cut=True)
    for s, L in ((1, SF), (-1, SR))
    for x, z_ in L
]
sol += [
    dict(cyl=[5.96, 8], at=[round(4 - cx_, 2), round(y - cy_, 2), round(z_ - ZB, 2)], axis=[-1, 0, 0], cut=True) for y, z_ in SE
]
P.part(
    "end_cheek",
    "End cheek with its two arms",
    "chassis",
    dict(w=f(CHEEK_W, "the arms reach this far under the deck"), d=D, h=f(72.17 - ZB, "z 28.24 to 72.17")),
    look=dict(type="chassis"),
    dims=dict(
        wall=f(2.75, "end wall 2.51 in the front view, 3.0 in the top view", 0.3),
        arm_thickness=d(2.99),
        top_z=f(72.17),
        end_wall_bottom_z=f(50.12),
        arm_bottom_z=f(ZB),
        corner_r_plan=d(3.0),
        arm_slope_deg=f(45, None, 1),
        rim_above_top_plates=f(0.70),
        arm_front_of_panel=d(2.27, "the arm stands 2.27 mm in front of the lower panels", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, 28.24 mm above the desk; own x runs from the outer face inward",
        c="drw",
        src="FRD+TOPD",
        tol=0.25,
        outline_arm=[[round(a, 2), round(b, 2)] for a, b in ARM],
        solids=sol,
    ),
    material="cast or bent aluminium (est), one piece",
    colour=SILVER,
    finish="satin silver, fine even grain",
    maker_part="MT1104416601",
    refs=[
        ("FRD", "arm from the front"),
        ("TOPD", "end wall and arms in plan"),
        ("PEND", "left end face with raised lettering"),
        ("FANGLE", "both cheeks"),
        ("METAL", "left front corner from below"),
    ],
    build=[
        "C shaped piece: upright end wall over the whole depth, one arm at the front and one at the rear, open below.",
        "Cut the arms at 45 degrees as drawn, round their lower inner end with r 2 mm.",
        "Countersink two screw holes in each arm and three in the end wall.",
        "Break all edges 0.3 mm.",
    ],
    detail=[
        "The unit has two of them, the right one mirrored.",
        "The raised lettering of the maker on the end wall is left blank.",
    ],
    unknown=["the right end wall was not found on a picture: it is the mirror image of the left one"],
)
OUTL = [
    [3.2, 69.8],
    [3.2, 52.2],
    [25.2, 30.22],
    [48.0, 30.22],
    [50.0, 29.95],
    [51.1, 29.35],
    [52.24, 28.46],
    [74.79, 5.92],
    [75.6, 5.4],
    [76.53, 5.2],
    [277.84, 5.2],
    [278.7, 5.4],
    [279.57, 5.92],
    [289.61, 15.95],
    [290.7, 16.9],
    [292.2, 17.5],
    [293.86, 17.71],
]
OUTL += [[round(Wf - a, 2), b] for a, b in reversed(OUTL)]


def lifted(L, t):
    """the same line moved by t to its upper side"""
    out = []
    for i, p in enumerate(L):
        n = []
        for a, b in [(L[j], L[j + 1]) for j in (i - 1, i) if 0 <= j < len(L) - 1]:
            q = math.hypot(b[0] - a[0], b[1] - a[1])
            n.append((-(b[1] - a[1]) / q, (b[0] - a[0]) / q))
        m = [sum(v[k] for v in n) / len(n) for k in (0, 1)]
        q = m[0] ** 2 + m[1] ** 2
        out.append([round(p[0] + t * m[0] / q, 2), round(p[1] + t * m[1] / q, 2)])
    return out


INNL = lifted(OUTL, 1.0)
P.part(
    "case_tray",
    "Case tray (bottom, one bent sheet)",
    "chassis",
    dict(
        w=f(round(Wf - 6.4, 2), "between the end cheeks", 0.6),
        d=YF - YR,
        h=f(round(69.8 - 5.2, 2), "up to the hidden upper edge", 1.5),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet=f(1.0, "inner line 1.0 mm above the outer one"),
        underside_z=FOOT,
        middle_underside_z=f(17.71),
        end_step_z=f(30.22),
        slope_deg=f(45, None, 1),
        bend_r_large=f(6.0, "four bends", 0.5),
        bend_r_small=f(2.45, "at the bellies", 0.4),
        belly_from_x=f(76.53),
        belly_to_x=f(277.84),
        middle_from_x=f(293.86),
        middle_to_x=f(468.1),
    ),
    profile=dict(
        kind="solids",
        what="the bent sheet seen from the front, pulled along the depth between the panels; heights count from the desk",
        c="drw",
        src="FRD+RRD",
        tol=0.25,
        outline_outer=OUTL,
        solids=[dict(pts=[[round(a - Wf / 2, 2), round(b - 5.2, 2)] for a, b in OUTL + INNL[::-1]], d=round(float(YF - YR), 2))],
        base="its underside, 5.2 mm above the desk",
    ),
    material="sheet aluminium (est)",
    colour=SILVER,
    finish="satin silver, as the end cheeks",
    refs=[
        ("FRD", "outline from the front, both lines of the sheet"),
        ("RRD", "the same from behind"),
        ("FRONT", "silver bottom under the black panel"),
        ("METAL", "slope with vent slots at the left front corner"),
        ("WEIGH", "raised middle"),
    ],
    build=[
        "Bend one sheet along the drawn outline: step under the end cheek, 45 degree slope, belly, raised middle, and the same mirrored.",
        "Two bellies under the platters hold the motors.",
        "Cut the vent slots listed in detail.",
    ],
    detail=["A row of short slots runs along the depth in the upper half of both outer slopes (x 52 to 75)."],
    unknown=["underside: labels, vents, screws", "the wall hidden inside the end cheeks"],
)

# front and rear lower panel: own x to the right and own y down as you look at the wall, own z outward
BOT = [p for p in INNL if 51.0 < p[0] < Wf - 51.0]
PANEL = (
    [[32.1, 50.27], [729.9, 50.27], [round(Wf - BOT[0][0], 2), round(82.37 - BOT[0][0], 2)]]
    + BOT[::-1]
    + [[BOT[0][0], round(82.37 - BOT[0][0], 2)]]
)
ZP = 28.0  # height of the own zero of both panels


def wallpanel(id, name, holes, rear, refs, number, **kw):
    m_ = -1 if rear else 1
    P.part(
        id,
        name,
        "panel",
        dict(w=f(697.8, "upper edge"), d=f(44.07, "z 6.2 to 50.27"), h=f(1.0, "sheet", 0.3)),
        look=dict(type="panel"),
        dims=dict(
            sheet=f(1.0, "as the tray", 0.3),
            top_z=f(50.27),
            bottom_z=f(6.2),
            middle_bottom_z=f(18.71),
            opening_count=f(len(holes), "openings counted", 0),
        ),
        profile=dict(
            kind="solids",
            base="its inner face; own zero at x 381, z 28.0; own x to the right and own y down as you look at it",
            c="drw",
            src="RRD" if rear else "FRD",
            tol=0.2,
            solids=[
                dict(
                    xy=[[round(m_ * (a - Wf / 2), 2), round(ZP - b, 2)] for a, b in PANEL],
                    holes=[[[round(m_ * (a - Wf / 2), 2), round(ZP - b, 2)] for a, b in q] for q in holes],
                    h=1.0,
                )
            ],
        ),
        material="sheet steel or aluminium (est), coated",
        colour="#131314",
        finish="fine matt black",
        refs=refs,
        maker_part=number,
        build=[
            "Flat sheet, outline along the inside of the tray, ends cut at 45 degrees along the arms of the end cheeks.",
            "Cut every opening of the list.",
            "All printing of this side lies on it.",
        ],
        **kw,
    )


P.part(
    "inner_edge",
    "Black set-back strip between lower panel and top plates",
    "strip",
    dict(w=f(697.0), d=est(1.0, "sheet", 0.5), h=f(1.99, "z 50.27 to 52.26")),
    look=dict(type="strip"),
    dims=dict(set_back=est(1.4, "dark line between the two panels, depth not visible", 0.8)),
    material="sheet steel, coated (est)",
    colour="#0a0a0b",
    finish="matt black",
    refs=[
        ("FRD", "four lines between the two panels"),
        ("FRONT", "dark line along the whole front"),
        ("BON10", "the joint close up"),
    ],
    build=["Thin black strip behind the joint, so that no light shows through."],
    unknown=["depth behind the panels"],
)
FB, FI, ZF, SH = 2.7, 1.5, 52.26, 1.2  # outer and inner radius of the folded edge, its lower edge, the sheet
YCP, DP = (float(YFF) + float(YRF)) / 2, float(YFF) - float(YRF)
HP = round(Hf - ZF, 2)
bend = lambda y0, s: [[y0 + s * (-FB + FB * cos(rad(a))), HP - FB + FB * sin(rad(a))] for a in range(0, 91, 15)] + [
    [y0 + s * (-FB + FI * cos(rad(a))), HP - FB + FI * sin(rad(a))] for a in range(90, -1, -15)
]


def plate(id, name, x0, x1, colour, finish, refs, screws, number, **kw):
    """a folded sheet: flat top with every opening, front and rear edge folded down to z 52.26"""
    xc, w = (x0 + x1) / 2, x1 - x0
    side = id[6:]
    holes = [[[round(a - xc, 2), round(b - YCP, 2)] for a, b in q] for q in CUT[side]]
    end = lambda x, z_: (
        max(x, 82.5 - z_) if x < 100 else min(x, Wf - 82.5 + z_) if x > 600 else x
    )  # the folded ends run along the arms of the end cheeks
    fl = [[end(x0, ZF), ZF], [end(x1, ZF), ZF], [end(x1, Hf - FB), Hf - FB], [end(x0, Hf - FB), Hf - FB]]
    a_, b_ = end(x0, Hf - FB), end(x1, Hf - FB)
    sol = [
        dict(pts=[[round(a - xc, 2), round(b - ZF, 2)] for a, b in fl], d=SH, at=[0, round(s * (DP - SH) / 2, 3), 0])
        for s in (1, -1)
    ]
    sol += [
        dict(
            pts=[[round(-a, 3), round(b, 3)] for a, b in bend(s * DP / 2, s)],
            d=round(b_ - a_, 2),
            turn=90,
            at=[round((a_ + b_) / 2 - xc, 2), 0, 0],
        )
        for s in (1, -1)
    ]
    sol += [
        dict(cyl=[5.96, 5], at=[round(x - xc, 2), round(s * (DP / 2 - 3), 2), round(z_ - ZF, 2)], axis=[0, s, 0], cut=True)
        for x, z_, s in screws
    ]
    top = rr(w, DP - 2 * FB, 0.5)
    P.part(
        id,
        name,
        "plate",
        dict(w=d(round(w, 2)), d=YFF - YRF, h=H - f(ZF, "lower edge of the folded front")),
        look=dict(type="plate"),
        dims=dict(
            sheet=est(1.2, "usual sheet of such a plate; the tray is 1.0", 0.4),
            fold_r_outer=d(FB, "the bend line lies 2.7 mm behind the face", 0.3),
            flange_bottom_z=f(ZF),
            opening_count=d(len(holes), "openings counted, screw holes included", 0),
        ),
        profile=dict(
            kind="solids",
            base="its lowest point, 52.26 mm above the desk",
            c="drw",
            src="TOPD+FRD",
            tol=0.2,
            solids=sol + [dict(xy=top, holes=holes, h=SH, at=[0, 0, round(HP - SH, 2)])],
        ),
        material="sheet steel or aluminium (est), coated",
        colour=colour,
        finish=finish,
        refs=refs,
        maker_part=number,
        build=[
            "Flat sheet with every opening of the list, front and rear edge folded down 19.2 mm with a 2.7 mm outer radius.",
            "Cut the outer ends of the folds at 45 degrees, along the arms of the end cheek.",
            "Countersink each screw hole 5.96 mm wide at 90 degrees.",
            "All printing of the top face lies on this sheet.",
        ],
        **kw,
    )
    P.place(id, "case." + id, d(round(xc, 2)), (YFF + YRF) / 2, f(ZF, "lower edge of the fold"), parent="case.tray")


P.part(
    "seam_strip",
    "Strip between two top plates",
    "strip",
    dict(w=d(1.72, "x 291.25 to 292.97"), d=d(378.34, "y 3.47 to 381.81"), h=f(20.9, "z 50.27 to just under the top face", 0.5)),
    look=dict(type="strip"),
    dims=dict(gap_w=d(2.75, "between the two plates")),
    material="metal or plastic strip (est), black",
    colour="#0e0e0f",
    finish="satin black",
    refs=[
        ("FRD", "upright strip between the folded plates"),
        ("TOPD", "double lines at x 292 and 470"),
        ("BON10", "joint at the front edge"),
        ("HOT", "joint beside the mixer"),
    ],
    build=[
        "Upright strip that fills the joint, with a dark gap of 0.5 mm on both sides.",
        "Round its front and rear upper corner as the plates are rounded.",
    ],
    unknown=["how it is held"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(38.3, "FRONT", "four feet seen from the front", 0.6), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        base="desk",
        c="photo",
        src="FRONT",
        tol=0.6,
        solids=[dict(rz=[[0, 0], [18.2, 0], [19.15, 0.9], [19.15, 5.2], [0, 5.2]])],
    ),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    maker_part="RU1330701",
    refs=[
        ("FRONT", "four feet across the front"),
        ("REAR", "four feet from behind"),
        ("BON11", "feet from the front right"),
        ("FOOTS", "the foot alone"),
    ],
    build=["Flat round rubber disc with a rounded lower edge."],
    unknown=["exact rows in depth", "whether there is a screw in the middle"],
)

# ---- screws --------------------------------------------------------------------------------------------------------------
SCREW = "steel, black oxide"
HEX = lambda af, z0, h: dict(
    xy=[[round(af / 1.732 * cos(rad(60 * i)), 3), round(af / 1.732 * sin(rad(60 * i)), 3)] for i in range(6)],
    h=h,
    at=[0, 0, z0],
    cut=True,
)
P.part(
    "screw_case",
    "Case screw, countersunk with hex socket",
    "screw",
    dict(dia=d(5.12, "head"), h=est(5.0, "the part list names it SC0305FIBI: 3 x 5 mm", 1)),
    look=dict(type="screw", style="countersunk hex"),
    dims=dict(
        opening_dia=d(5.98, "countersink in the sheet"),
        socket_af=photo(2.0, "HOT", "dark hex in the head", 0.3),
        socket_depth=est(1.2, "usual depth", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="5.0 mm below the surface it is flush with",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [1.5, 0], [1.5, 3.4], [2.56, 4.7], [2.56, 4.9], [0, 4.9]]),
            HEX(2.0, 3.7, 2.0),
            dict(rz=[[2.99, 3.85], [2.99, 5.0], [2.6, 4.62], [1.85, 3.85], [2.99, 3.85]], colour="#0c0c0d"),
        ],
    ),
    material=SCREW,
    colour="#19191b",
    finish="satin black",
    maker_part="SC0305FIBI",
    refs=[
        ("TOPD", "two circles at every place"),
        ("HOT", "hex socket straight from above"),
        ("BON10", "screws of the front face"),
    ],
    build=["Countersunk head, flush, with a hex socket.", "The dark ring round it is the countersink of the sheet."],
    detail=["Some maker renders show a cross slot; the photographed units have a hex socket."],
)
P.part(
    "screw_wall",
    "Small round head screw on the front and rear wall",
    "screw",
    dict(dia=f(5.6, "head", 0.3), h=d(0.6, "head stands proud", 0.3)),
    look=dict(type="screw", style="pan head cross"),
    dims=dict(cross_w=photo(2.8, "BON10", "cross slot", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [2.8, 0], [2.8, 0.2], [2.2, 0.5], [0, 0.6]]),
            dict(box=[2.8, 0.6, 1.2], at=[0, 0, 0.15], cut=True),
            dict(box=[0.6, 2.8, 1.2], at=[0, 0, 0.15], cut=True),
        ],
    ),
    material=SCREW,
    colour="#1a1a1b",
    finish="satin black",
    refs=[
        ("FRD", "small round heads between the knobs"),
        ("BON10", "heads close to the contour knob"),
        ("FRONT", "all of them straight on"),
    ],
    build=["Low round head with a cross slot."],
)
P.part(
    "screw_socket",
    "Cross screw of a socket",
    "screw",
    dict(dia=photo(5.9, "REAR", "head", 0.4), h=est(1.0, "low head on the panel", 0.5)),
    look=dict(type="screw", style="countersunk cross"),
    dims=dict(cross_w=photo(2.9, "REAR", "cross slot", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.95, 0], [2.95, 0.3], [2.3, 0.8], [0, 1.0]]),
            dict(box=[2.9, 0.65, 1], at=[0, 0, 0.45], cut=True),
            dict(box=[0.65, 2.9, 1], at=[0, 0, 0.45], cut=True),
        ],
    ),
    material=SCREW,
    colour="#1a1a1b",
    finish="satin black, shines grey in the light",
    refs=[
        ("REAR", "all socket screws straight on"),
        ("RCA", "screws of the RCA plates"),
        ("BON6", "screws of MIC2 and the RCA plates"),
        ("FRONT", "two screws of MIC1"),
    ],
    build=["Low round head with a cross slot."],
)
P.part(
    "screw_fan",
    "Fan screw",
    "screw",
    dict(dia=r(5.3, "head"), h=d(0.9, "domed head stands proud", 0.3)),
    look=dict(type="screw", style="pan head cross"),
    dims=dict(cross_w=photo(2.8, "BON7", "cross slot", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[
            dict(rz=[[0, 0], [2.65, 0], [2.6, 0.35], [1.9, 0.75], [0, 0.9]]),
            dict(box=[2.8, 0.6, 1.2], at=[0, 0, 0.35], cut=True),
            dict(box=[0.6, 2.8, 1.2], at=[0, 0, 0.35], cut=True),
        ],
    ),
    material=SCREW,
    colour="#1a1a1b",
    finish="satin black",
    refs=[("RRD", "four heads round the fan slots"), ("BON7", "fan grille close up")],
    build=["Domed head with a cross slot."],
)

# ---- pieces on the front and rear wall: own x to the right and own y down as you look at the wall, own z outward from its face -----------------
CB = lambda x, y, dia, h, z0: dict(cyl=[dia, h], at=[x, y, z0], cut=True)
COMBO = (
    [
        dict(rz=[[9.05, -9.0], [11.87, -9.0], [11.87, 3.4], [10.7, 4.55], [9.4, 4.55], [9.05, 4.2], [9.05, -9.0]]),
        dict(rz=[[0, -9.0], [9.1, -9.0], [9.1, -8.5], [0, -8.5], [0, -9.0]], colour="#050505"),
        dict(rz=[[0, -8.6], [7.86, -8.6], [7.86, 1.6], [7.36, 2.1], [0, 2.1], [0, -8.6]], colour="#3a3b3d"),
        CB(0, 0, 6.6, 9.5, -7),
    ]
    + [CB(a, b, 2.8, 9.5, -7) for a, b in ((-4.1, 0), (4.1, 0), (0, 4.2))]
    + [dict(box=[7.0, 2.4, 14], at=[0, -10.0, -7.0], cut=True)]
)
P.part(
    "socket_combo",
    "Microphone socket, XLR and 6.35 mm in one",
    "socket",
    dict(dia=f(23.73), h=d(4.55, "collar stands proud of the panel", 0.3)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        opening_dia=f(24.03),
        collar_inner_dia=f(18.1),
        insert_dia=f(15.72),
        insert_face_dia=f(14.72),
        jack_bore=f(6.6, "middle hole"),
        contact_holes=f(3, None, 0),
        contact_hole_dia=f(2.8),
        contact_hole_r=f(4.15, "from the middle", 0.3),
        chamfer_from=d(3.4, None, 0.3),
        notch_w=f(7.0, "notch of the collar for the release key", 0.4),
        depth_inside=est(9.0, "dark inside", 3),
    ),
    profile=dict(kind="solids", base="the wall face", c="drw", src="FRD", tol=0.25, solids=COMBO),
    material="black plastic, gold plated contacts",
    colour="#17181a",
    finish="satin black, the collar shines grey",
    standard="combo_neutrik_ncj6fa",
    refs=[("FRD", "MIC1 from the front"), ("RRD", "MIC2 from behind"), ("BON9", "MIC1 close up"), ("BON6", "MIC2 close up")],
    build=[
        "Ring collar with a chamfered edge, notch at the top.",
        "Round insert in the middle with the jack bore and three round contact holes at its sides and bottom.",
        "Dark inside.",
    ],
    detail=["MIC2 on the rear is mounted turned by 180 degrees: its notch and the single contact hole point the other way."],
    unknown=["depth of the insert"],
)
P.part(
    "socket_xlr_out",
    "Balanced output, XLR male",
    "socket",
    dict(dia=r(23.73), h=d(0.35, "edge of the shell in front of the panel", 0.3)),
    look=dict(type="socket", style="xlr_m"),
    dims=dict(
        opening_dia=r(24.03),
        shell_inner_dia=photo(19.9, "BON7", "edge of the dark cup, as drawn", 0.5),
        pin_count=r(3, None, 0),
        pin_dia=photo(2.4, "BON7", "gold pins", 0.3),
        pin_r=r(4.45, "from the middle", 0.3),
        key_w=photo(5.6, "REAR", "light notch at the bottom", 0.6),
        depth_inside=est(12.0, "usual depth of a chassis plug", 2),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[
            dict(
                rz=[[8.0, -12], [11.87, -12], [11.87, 0], [11.5, 0.35], [9.95, 0.35], [8.6, -1.2], [8.0, -1.2], [8.0, -12]],
                colour="#2a2b2d",
            ),
            dict(rz=[[0, -12.5], [8.1, -12.5], [8.1, -12], [0, -12], [0, -12.5]], colour="#060606"),
        ]
        + [
            dict(rz=[[0, 0], [1.2, 0], [1.2, 9.4], [0.7, 10.2], [0, 10.4]], at=[a, b, -12.0], colour="#d9b25f", metal=True)
            for a, b in ((-4.45, 0), (4.45, 0), (0, -4.3))
        ],
    ),
    material="black shell, gold plated pins",
    colour="#17181a",
    finish="satin black shell that shines grey, gold pins",
    standard="xlr_male_d_neutrik_nc3md_s",
    refs=[
        ("RRD", "two sockets drawn with three pins"),
        ("REAR", "both from straight behind"),
        ("BON7", "both close up"),
        ("RCA", "one at an angle"),
    ],
    build=["Ring shell, dark cup, three gold pins: two at the sides, one above."],
    detail=["The drawing shows the single pin below; on the photographed units it is above."],
    unknown=["depth of the cup"],
)
P.part(
    "socket_rca",
    "Phono socket (RCA)",
    "socket",
    dict(dia=r(8.31, "gold sleeve"), h=d(6.55, "sleeve stands proud of the panel", 0.3)),
    look=dict(type="socket", style="rca"),
    dims=dict(
        panel_opening_dia=r(12.02),
        ring_outer_dia=r(6.81, "coloured ring inside the sleeve"),
        bore_dia=r(3.41),
        base_dia=r(9.4, "dark shoulder in the opening", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.25,
        solids=[
            dict(
                rz=[[3.6, -2.0], [4.155, -2.0], [4.155, 6.3], [3.95, 6.55], [3.6, 6.55], [3.6, -2.0]],
                colour="#d9b25f",
                metal=True,
            ),
            dict(rz=[[1.705, -2.0], [3.6, -2.0], [3.6, 5.9], [1.705, 5.9], [1.705, -2.0]], colour="#f0f0f0"),
            dict(rz=[[0, -2.4], [6.01, -2.4], [6.01, -1.0], [0, -1.0], [0, -2.4]], colour="#08080a"),
        ],
    ),
    material="gold plated sleeve, white or red plastic ring",
    colour="#d9b25f sleeve; #f0f0f0 (L) or #d02028 (R) ring",
    finish="bright gold",
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    refs=[("RRD", "twelve sockets"), ("RCA", "sockets at an angle"), ("BON6", "inputs close up"), ("BON7", "outputs close up")],
    build=[
        "Turned gold sleeve through a larger round opening; dark behind it.",
        "Coloured plastic ring inside: white for the upper socket (L), red for the lower one (R).",
    ],
)
P.part(
    "rca_bridge",
    "White plastic between two phono sockets",
    "strip",
    dict(w=r(4.0), d=r(6.2, "z 25.9 to 32.1"), h=est(0.3, "flush in the panel", 0.3)),
    look=dict(type="strip"),
    material="white plastic",
    colour="#eceded",
    finish="matt white",
    refs=[("RRD", "upright strip in each pair"), ("RCA", "white strips"), ("BON6", "white strips of the inputs")],
    build=["Flat white strip that joins the two round openings of a pair."],
)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=r(13.02), d=r(11.70), h=est(0.4, "metal edge just in front of the panel", 0.4), corner_r=r(0.3)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=r(13.02),
        opening_d=r(11.70),
        inner_w=r(9.26),
        inner_h=r(7.70),
        tongue_w=r(5.6),
        tongue_h=r(3.0),
        chamfer=r(1.6, "two upper corners of the opening"),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.25,
        solids=[
            dict(box=[13.02, 11.7, 8.4], r=0.3, at=[0, 0, -8.0], colour="#c9cbcd", metal=True),
            dict(
                xy=[[-4.63, 3.85], [4.63, 3.85], [4.63, -2.25], [3.03, -3.85], [-3.03, -3.85], [-4.63, -2.25]],
                h=9,
                at=[0, 0, -7.0],
                cut=True,
            ),
            dict(
                xy=[[-4.6, 3.8], [4.6, 3.8], [4.6, -2.2], [3.0, -3.8], [-3.0, -3.8], [-4.6, -2.2]],
                h=0.4,
                at=[0, 0, -7.0],
                colour="#7a2a10",
            ),
            dict(box=[5.6, 3.0, 6.0], at=[0, -0.6, -7.0], colour="#f0a030"),
        ],
    ),
    material="nickel plated steel shell, orange plastic",
    colour="#c9cbcd shell, #f0a030 tongue",
    finish="bright",
    standard="usb_b_receptacle",
    refs=[
        ("RRD", "three nested outlines"),
        ("REAR", "orange inside"),
        ("BON6", "socket at the edge"),
        ("DJ11", "socket from behind"),
    ],
    build=["Metal frame, opening with two cut upper corners, orange tongue inside."],
)
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(
        w=photo(50.0, "REAR", "flange with its two ears", 0.6), d=r(20.4, "z 16.3 to 36.7"), h=d(4.05, "collar stands proud", 0.3)
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        collar_w=r(28.05),
        collar_h=r(20.4),
        collar_wall=r(0.93),
        flange_h=d(2.05, None, 0.3),
        ear_r=photo(4.6, "REAR", "round ends of the flange", 0.6),
        screw_pitch=photo(40.5, "REAR", "between the two screws", 0.5),
        pin_w=r(1.68),
        pin_h=r(6.24),
        corner_cut=r(6.2, "two lower corners", 0.4),
        opening_w=photo(29.0, "REAR", "hidden cut in the panel", 1.5),
        depth_inside=est(12.0, "dark inside", 3),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[
            dict(
                xy=[
                    [-14.8, -11.0],
                    [14.8, -11.0],
                    [23.6, -3.9],
                    [24.75, -2.1],
                    [25.0, 0],
                    [24.75, 2.1],
                    [23.6, 3.9],
                    [14.8, 11.0],
                    [-14.8, 11.0],
                    [-23.6, 3.9],
                    [-24.75, 2.1],
                    [-25.0, 0],
                    [-24.75, -2.1],
                    [-23.6, -3.9],
                ],
                h=2.05,
            ),
            dict(
                xy=[
                    [-14.02, 4.05],
                    [-14.02, -7.2],
                    [-13.0, -9.4],
                    [-10.8, -10.2],
                    [10.8, -10.2],
                    [13.0, -9.4],
                    [14.02, -7.2],
                    [14.02, 4.05],
                    [7.82, 10.2],
                    [-7.82, 10.2],
                ],
                h=4.05,
            ),
            dict(
                xy=[
                    [-13.09, 3.65],
                    [-13.09, -7.0],
                    [-12.3, -8.6],
                    [-10.6, -9.27],
                    [10.6, -9.27],
                    [12.3, -8.6],
                    [13.09, -7.0],
                    [13.09, 3.65],
                    [7.4, 9.27],
                    [-7.4, 9.27],
                ],
                h=20,
                at=[0, 0, -12.0],
                cut=True,
            ),
            dict(
                xy=[[-13.09, 3.65], [-13.09, -9.2], [13.09, -9.2], [13.09, 3.65], [7.4, 9.27], [-7.4, 9.27]],
                h=0.5,
                at=[0, 0, -12.0],
                colour="#060606",
            ),
        ]
        + [
            dict(box=[1.68, 6.24, 11.5], at=[a, b, -12.0], colour="#d8c27a", metal=True)
            for a, b in ((-7.75, -3.7), (7.75, -3.7), (0, 2.82))
        ],
    ),
    material="black plastic, brass pins",
    colour="#17181a",
    finish="satin black, shines grey",
    standard="iec_c14_schurter_6100_3",
    refs=[
        ("RRD", "collar and pins"),
        ("REAR", "whole inlet with flange and screws"),
        ("BON7", "inlet close up"),
        ("DJ12", "inlet from behind"),
    ],
    build=[
        "Flat flange with a rounded ear at each end.",
        "Collar with rounded upper and cut lower corners.",
        "Three flat pins in a dark opening: two at the sides above, earth pin in the middle below.",
    ],
    unknown=["depth inside"],
)
P.part(
    "power_key",
    "POWER key",
    "button",
    dict(dia=r(15.44, "cap"), h=d(0.17, "face stands just proud of the panel", 0.2)),
    look=dict(type="button", style="round power", cap_color="#dfe0e1"),
    dims=dict(
        opening_dia=r(17.93), sign_dia=photo(7.1, "REAR", "power sign", 0.4), sign_bar=photo(7.1, "REAR", "upright bar", 0.4)
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.25,
        solids=[dict(rz=[[0, -6], [7.72, -6], [7.72, 0], [7.5, 0.17], [0, 0.17]])],
    ),
    material="brushed metal cap",
    colour="#dfe0e1",
    finish="brushed silver, black power sign",
    maker_part="PT11106151",
    motion=dict(kind="press, locks", axis="y", travel_mm=est(3.0, "usual mains push switch", 1)),
    refs=[("RRD", "ring and cap"), ("REAR", "cap straight from behind"), ("BON7", "cap close up")],
    build=["Flat round silver cap in a round opening with a 1.2 mm dark gap.", "Black sign: open circle with an upright bar."],
)
P.part(
    "fan",
    "Fan behind the grille",
    "panel",
    dict(
        w=pub(40, "M4", "type name OTD04064030G in the part list: 40 mm fan", 1),
        d=pub(40, "M4", "type name OTD04064030G in the part list: 40 mm fan", 1),
        h=est(20.0, "usual depth of this size", 5),
    ),
    look=dict(type="panel"),
    dims=dict(screw_pitch=r(32.0, "between the screws")),
    profile=dict(
        kind="solids",
        base="its face behind the panel",
        solids=[
            dict(box=[40, 40, 20], r=2.0, at=[0, 0, -20.0]),
            dict(cyl=[37.5, 30], at=[0, 0, -25.0], cut=True),
            dict(cyl=[22, 18], at=[0, 0, -19.0]),
            dict(cyl=[38, 1.0], at=[0, 0, -20.0], colour="#050505"),
        ],
    ),
    material="black plastic",
    colour="#0a0a0b",
    finish="satin black",
    maker_part="OTD04064030G",
    refs=[("RRD", "grille and four screws"), ("BON7", "fan seen through the slots"), ("RCA", "grille at an angle")],
    build=["Square frame with a round hub, hardly seen behind the slots of the panel."],
    unknown=["number and shape of the blades"],
)
SL = "#17181a"
P.part(
    "switch_line",
    "LINE / PHONO switch",
    "switch",
    dict(w=r(4.0), d=r(4.5), h=d(1.56, "slider stands proud", 0.3)),
    look=dict(type="switch", style="slide ribbed", position=0.0),
    dims=dict(opening_w=r(5.0), opening_d=r(9.5), travel=r(5.0)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[dict(box=[4.0, 4.5, 5.56], r=0.2, at=[0, 0, -4.0])]
        + [dict(box=[5, 0.45, 0.8], at=[0, y_, 1.1], cut=True) for y_ in (-1.35, -0.45, 0.45, 1.35)],
    ),
    material="plastic",
    colour=SL,
    finish="satin black, ribbed",
    standard="slide_switch_small",
    motion=dict(kind="slide, two places", axis="z", travel_mm=r(5.0)),
    refs=[("RRD", "two switches"), ("BON6", "switches close up"), ("REAR", "both from straight behind")],
    build=["Small black slider with ribs across, in an upright slot."],
    detail=["Drawn at the upper end (LINE)."],
)
P.part(
    "switch_torque",
    "MOTOR TORQUE switch",
    "switch",
    dict(w=r(4.42), d=r(4.5), h=d(2.1, "slider stands proud", 0.3)),
    look=dict(type="switch", style="slide ribbed", position=0.0),
    dims=dict(opening_w=r(9.6), opening_d=r(5.0), travel=r(5.0)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[dict(box=[4.42, 4.5, 6.1], r=0.2, at=[0, 0, -4.0])]
        + [dict(box=[0.45, 5, 0.8], at=[x_, 0, 1.6], cut=True) for x_ in (-1.35, -0.45, 0.45, 1.35)],
    ),
    material="plastic",
    colour="#5b6266",
    finish="dark grey, ribbed",
    maker_part="SWSBH22B-10K",
    standard="slide_switch_small",
    motion=dict(kind="slide, two places", axis="x", travel_mm=r(5.0)),
    refs=[("RRD", "opening and slider"), ("BON6", "switch close up"), ("REAR", "switch from straight behind")],
    build=["Small grey slider with ribs, in a level slot."],
    detail=["Drawn at LOW, the left end seen from behind."],
)
P.part(
    "ground_post",
    "PHONO GND post",
    "socket",
    dict(dia=d(8.0, "knurled nut", 0.3), h=d(11.1, "end of the thread", 0.3)),
    look=dict(type="socket", style="ground knurled"),
    dims=dict(
        thread_dia=r(3.2),
        nut_from=d(6.5, None, 0.3),
        nut_to=d(10.6, None, 0.3),
        collar_dia=d(6.0, None, 0.3),
        washer_dia=d(7.0, None, 0.3),
        toothed_washer_dia=photo(9.6, "REAR", "bright toothed ring behind the nut", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.8, 0],
                    [4.8, 0.6],
                    [3.5, 0.8],
                    [1.6, 0.8],
                    [1.6, 4.6],
                    [3.5, 4.6],
                    [3.5, 5.8],
                    [3.0, 5.8],
                    [3.0, 6.5],
                    [3.8, 6.5],
                    [4.0, 6.8],
                    [4.0, 10.3],
                    [3.8, 10.6],
                    [1.6, 10.6],
                    [1.6, 10.9],
                    [1.4, 11.1],
                    [0, 11.1],
                ]
            )
        ],
    ),
    material="nickel plated steel",
    colour="#c9c3b5",
    finish="bright nickel, knurled nut",
    refs=[
        ("TOPD", "post seen from above behind the case"),
        ("RRD", "thread"),
        ("BON6", "post close up"),
        ("REAR", "post from straight behind"),
    ],
    build=["Threaded pin with a toothed washer on the panel, a flat washer, a collar and a knurled nut near its end."],
)
P.part(
    "earth_stud",
    "Mains earth screw",
    "screw",
    dict(dia=photo(6.0, "REAR", "head", 0.5), h=est(2.6, "usual height of this head", 0.8)),
    look=dict(type="screw", style="button hex"),
    dims=dict(socket_af=photo(2.4, "BON7", "socket in the head", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="photo",
        src="REAR",
        tol=0.5,
        solids=[dict(rz=[[0, 0], [3.0, 0], [3.0, 1.2], [2.4, 2.2], [1.6, 2.6], [0, 2.6]]), HEX(2.4, 1.2, 2.0)],
    ),
    material="steel, zinc plated",
    colour="#c4c6c8",
    finish="bright",
    refs=[("REAR", "one bright screw beside the inlet"), ("BON7", "the same close up"), ("RRD", "earth sign beside it")],
    build=["Bright screw head with a socket, beside the earth sign."],
)
P.part(
    "switch_mic",
    "MIC1 and SPLIT CUE switch",
    "switch",
    dict(w=f(6.70), d=f(6.70), h=d(2.0, "end of the bat", 0.3)),
    look=dict(type="switch", style="toggle", position=0.0),
    dims=dict(opening_w=f(11.52), opening_d=f(7.50), opening_corner_r=f(3.74), travel=f(3.76, "two places")),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[dict(rz=[[0, -3], [3.35, -3], [3.35, 1.5], [2.85, 2.0], [0, 2.0]])],
    ),
    material="plastic, light metal look",
    colour="#d4d5d6",
    finish="satin silver white",
    motion=dict(kind="slide, two places", axis="x", travel_mm=f(3.76)),
    standard="slide_switch_small",
    refs=[("FRD", "two switches"), ("FRONT", "silver bats straight on"), ("BON9", "MIC1 switch"), ("BON11", "SPLIT CUE switch")],
    build=["Round silver bat in an oval opening."],
    detail=["Drawn at the left end (OFF)."],
)
LOBE = lambda gx, gy: [[round(a, 2), round(b, 2)] for a, b in rr(gx, gy, gy / 2 - 0.02, 8)]
P.part(
    "switch_assign",
    "Crossfader assign switch A / OFF / B",
    "switch",
    dict(w=f(6.3, "as the MIC1 bat", 0.4), d=f(6.3, "as the MIC1 bat", 0.4), h=d(2.0, "end of the bat", 0.3)),
    look=dict(type="switch", style="toggle", position=0.5),
    dims=dict(
        opening_w=f(13.2),
        opening_d=f(7.3),
        opening_corner_r=f(3.64),
        inner_w=f(11.6, "three lobes"),
        inner_h=f(5.9),
        travel=f(6.4, "three places 3.2 mm apart"),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[dict(rz=[[0, -3], [3.15, -3], [3.15, 1.5], [2.7, 2.0], [0, 2.0]])],
    ),
    material="plastic, light metal look",
    colour="#d4d5d6",
    finish="satin silver white",
    maker_part="SWSSR-23F14-11K (the switch)",
    motion=dict(kind="slide, three places", axis="x", travel_mm=f(6.4)),
    standard="slide_switch_small",
    refs=[("FRD", "four oval openings"), ("FRONT", "silver bats straight on"), ("BON10", "two of them close up")],
    build=["Round silver bat in an oval opening with a dark three-lobed inner edge."],
    detail=["Drawn in the middle (OFF)."],
)
hexa = [[round(8.66 * cos(rad(60 * i)), 2), round(8.66 * sin(rad(60 * i)), 2)] for i in range(6)]
P.part(
    "jack_635",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=f(16.1, "washer"), h=d(6.6, "end of the thread", 0.3)),
    look=dict(type="socket", style="jack_6_35 nut"),
    dims=dict(
        nut_af=f(15.0),
        nut_h=d(1.45, None, 0.3),
        thread_dia=f(11.12),
        bore_dia=f(6.8, "two circles 6.5 and 7.1", 0.3),
        opening_dia=est(11.5, "hidden under the washer", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[
            dict(rz=[[5.0, 0], [8.05, 0], [8.05, 0.35], [5.0, 0.35], [5.0, 0]]),
            dict(xy=hexa, h=1.1, at=[0, 0, 0.35]),
            dict(rz=[[0, -9], [5.56, -9], [5.56, 5.9], [4.9, 6.6], [3.4, 6.6], [3.4, -8.5], [0, -8.5]]),
        ],
    ),
    material="black plastic thread, black nut and washer",
    colour="#17181a",
    finish="satin black, shines grey",
    standard="jack_6_35_thread_rean_nrj6hf",
    refs=[("FRD", "washer, nut, thread and bore"), ("BON11", "socket close up"), ("DJ7", "both sockets")],
    build=["Flat washer, hex nut, thread end with a chamfer, dark bore."],
)
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=f(6.3, "ring"), h=est(0.2, "level with the panel", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=f(7.5), bore_dia=f(3.85)),
    profile=dict(
        kind="solids",
        base="the wall face",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[dict(rz=[[0, -9], [3.15, -9], [3.15, 0], [2.95, 0.2], [1.925, 0.2], [1.925, -8.5], [0, -8.5]])],
    ),
    material="black plastic",
    colour="#17181a",
    finish="satin black, shines grey",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[("FRD", "two circles"), ("BON11", "socket close up"), ("DJ7", "both sockets")],
    build=["Plain ring flush with the panel, dark bore."],
)

# ==== places ==============================================================================================================
P.place("case_tray", "case.tray", d(Wf / 2), YM, FOOT)
P.place("end_cheek", "case.cheek_left", f(CHEEK_W / 2), D / 2, f(ZB), parent="case.tray")
P.place(
    "end_cheek",
    "case.cheek_right",
    f(Wf - CHEEK_W / 2),
    D / 2,
    f(ZB),
    parent="case.tray",
    mirror=True,
    note="mirror image of the left one; its end face was not found on a picture",
)
P.place("seam_strip", "case.seam_left", d(292.11), d(192.64), f(50.27), parent="case.tray")
P.place("seam_strip", "case.seam_right", d(469.89), d(192.64), f(50.27), parent="case.tray")
P.place("inner_edge", "case.inner_edge_front", d(Wf / 2), YF - 1.9, f(50.27), parent="case.tray")
P.place("inner_edge", "case.inner_edge_rear", d(Wf / 2), YR + 1.9, f(50.27), parent="case.tray")
for i, (x, y) in enumerate(
    ((116.2, 22), (116.2, 360), (247.4, 22), (247.4, 360), (515.5, 22), (515.5, 360), (645.8, 22), (645.8, 360)), 1
):
    P.place(
        "foot",
        f"case.foot{i}",
        photo(x, "FRONT", "middle of the foot from the front and from behind", 1.0),
        photo(y, "WEIGH", "rows read from the size of the feet at the front and rear edge", 7.0),
        0.0,
        parent="case.tray",
    )
RIM = lambda s, x, z_: ("case.cheek_left", x) if s == "l" else ("case.cheek_right", Wf - x)


def screw_front(
    id, x, z_, y=None, parent="case.tray", part="screw_case", deep=5.0, how="centre of the head on the straight front picture"
):
    P.place(
        part,
        id,
        photo(x, "FRONT", how, 0.4),
        (YF if y is None else y) - deep,
        photo(z_, "FRONT", how, 0.4),
        face="front",
        parent=parent,
    )


def screw_rear(
    id, x, z_, y=None, parent="case.tray", part="screw_case", deep=5.0, how="centre of the head on the straight rear picture"
):
    P.place(
        part,
        id,
        photo(x, "REAR", how, 0.4),
        (YR if y is None else y) + deep,
        photo(z_, "REAR", how, 0.4),
        face="rear",
        parent=parent,
    )


for s, n in (("l", "left"), ("r", "right")):
    for i, (x, z_) in enumerate(SF if s == "l" else [(Wf - 752.3, 57.6), (Wf - 733.1, 38.5)], 1):
        screw_front(f"case.screw_cheek_{n}_front{i}", RIM(s, x, z_)[1], z_, D, RIM(s, x, z_)[0])
    for i, (x, z_) in enumerate(SR, 1):
        screw_rear(f"case.screw_cheek_{n}_rear{i}", RIM(s, x, z_)[1], z_, 0.0, RIM(s, x, z_)[0])
    for i, (y, z_) in enumerate(SE, 1):
        P.place(
            "screw_case",
            f"case.screw_cheek_{n}_end{i}",
            d(5.0 if s == "l" else Wf - 5.0, "flush with the end wall"),
            photo(y, "PEND", "solved picture of the left end", 1.5) if s == "l" else est(y, "as the left end, mirrored", 3),
            photo(z_, "PEND", "solved picture of the left end", 1.0) if s == "l" else est(z_, "as the left end, mirrored", 3),
            face=n,
            parent=RIM(s, 0, 0)[0],
        )

SECT = dict(l="deck_left", r="deck_right", m="mixer", f="front", b="rear")
NAME = dict(l="left deck", r="right deck")


def framed(frame_, id, at, **kw):
    """the frame of a key: 2.0 mm of it lie below the top face"""
    P.place(
        frame_,
        id + ".frame",
        at.x,
        at.y,
        H - 2.0,
        parent=kw.get("parent")
        or ("case.cover_left" if float(at.x) < 292 else "case.cover_right" if float(at.x) > 470 else "case.cover_mixer"),
        rot=kw.get("rot"),
    )
    cut(at.x, at.y, FRAMES[frame_])


def one(part, id, at, name, sect=None, frame_=None, **kw):
    """one key: its frame, its opening in the plate, the key itself"""
    if frame_:
        framed(frame_, id, at)
    return P.put(part, id, at, SECT[sect or id[0]], name, **kw)


SM = lambda x, y: S(x, y, 16.0, 8.0)
for s in "lr":
    L_ = s == "l"
    n = NAME[s]
    X = (lambda x: x) if L_ else mx  # plan place on the other deck
    for i, (a, w) in enumerate((("fx1", "FX 1"), ("fx2", "FX 2"), ("fx3", "FX 3"), ("beat", "BEAT"))):
        x = (159.47, 195.0, 230.5, 266.05)[i] if L_ else (495.9, 531.4, 566.9, 602.5)[i]
        q = S(x, 30.24, 32.20, 32.18)
        P.place("fx_ring", f"{s}.{a}_ring", q.x, q.y, H - 1.5, parent="case.cover_left" if L_ else "case.cover_right")
        P.place("fx_lens", f"{s}.{a}_lamps", q.x, q.y, H - 1.5, parent=f"{s}.{a}_ring")
        cut(q.x, q.y, circle(32.20, 72))
        P.put(
            "knob_fx",
            f"{s}.{a}_knob",
            q,
            SECT[s],
            f"{w} knob, {n}",
            label=w,
            leds=dict(count=11, ring_radius_mm=12.25, from_deg=-135, to_deg=135),
        )
        one("key_fx", f"{s}.{a}", SM(x + 0.07, 55.28), f"{w} key, {n}", frame_="frame_key", label=w, cap_text=w)
    one("key_tap", f"{s}.tap", S(X(28.45), 62.72, 11.80), f"TAP key, {n}", frame_="frame_tap", label="TAP", cap_text="TAP")
    one(
        "key_dot",
        f"{s}.grid_adjust",
        S(47.46 if L_ else 700.5, 62.73, 8.02),
        f"BEAT GRID ADJUST key, {n}",
        frame_="frame_small",
        label="ADJUST",
        sublabel="SET",
        group_label="BEAT GRID",
    )
    one(
        "key_dot",
        f"{s}.grid_slip",
        S(61.53 if L_ else 714.54, 62.72, 8.02),
        f"BEAT GRID SLIP key, {n}",
        frame_="frame_small",
        label="SLIP",
        sublabel="CLEAR",
        group_label="BEAT GRID",
    )
    for a, w, x, y in (("start_time", "START TIME", 82.46, 75.72), ("stop_time", "STOP TIME", 63.43, 94.04)):
        q = S(x if L_ else 679.36 if a == "start_time" else 698.42, y, 16.70, 16.69, 1.2)
        framed("frame_time", f"{s}.{a}", q)
        P.put("knob_time", f"{s}.{a}", q, SECT[s], f"{w} knob, {n}", label=w)
    q = S(28.39 if L_ else 733.57, 101.39, 19.93, 30.41)
    framed("frame_bleep", f"{s}.bleep", q)
    P.put("lever_bleep", f"{s}.bleep", q, SECT[s], f"BLEEP / REVERSE lever, {n}", label="BLEEP", sublabel="REVERSE")
    one(
        "key_dot",
        f"{s}.slip_mode",
        S(X(28.41), 139.64, 8.02),
        f"SLIP MODE key, {n}",
        frame_="frame_small",
        label="SLIP MODE",
        sublabel="MOTOR OFF",
    )
    one(
        "key_dot",
        f"{s}.range",
        S(X(28.41), 165.60, 8.02),
        f"RANGE key, {n}",
        frame_="frame_small",
        label="RANGE",
        sublabel="MASTER TEMPO",
    )
    one(
        "key_shift",
        f"{s}.shift",
        S(X(265.99), 97.20, 19.52),
        f"SHIFT key, {n}",
        frame_="frame_shift",
        label="SHIFT",
        cap_text="SHIFT",
    )
    if L_:
        one(
            "key_touch",
            "l.touch",
            S(277.44, 140.68, 11.80),
            "TOUCH key, left deck",
            frame_="frame_tap",
            label="TOUCH",
            sublabel="TOUCH LOCK",
            manual_ref="touch: platter senses the hand",
        )
    else:
        one(
            "key_touch",
            "r.filter_roll",
            S(484.6, 140.7, 11.80),
            "FILTER ROLL key, right deck",
            frame_="frame_tap",
            label="FILTER ROLL",
            sublabel="FILTER FX",
        )
    for i, y in enumerate((172.14, 191.66, 210.99, 230.51, 250.05), 1):
        one(
            "key_hotcue",
            f"{s}.hotcue{i}",
            SM(X(273.0), y),
            f"HOT CUE key {i}, {n}",
            frame_="frame_key",
            label=str(i),
            group_label="HOT CUE",
            cap_text=str(i),
        )
    one(
        "key_sync",
        f"{s}.sync",
        S(X(265.99), 281.57, 30.0, 8.0),
        f"SYNC key, {n}",
        frame_="frame_sync",
        label="SYNC",
        sublabel="SYNC OFF",
        cap_text="SYNC",
    )
    one(
        "key_cue",
        f"{s}.cue",
        S(X(265.99), 311.44, 30.0, 23.0),
        f"CUE key, {n}",
        frame_="frame_transport",
        label="CUE",
        cap_text="CUE",
    )
    one(
        "key_play",
        f"{s}.play",
        S(X(265.99), 348.64, 30.0, 23.0),
        f"PLAY / PAUSE key, {n}",
        frame_="frame_transport",
        sublabel="STUTTER",
    )
    for i, (a, w) in enumerate(
        (("cues", "CUES"), ("auto", "AUTO/ROLL"), ("loop", "LOOP"), ("sampler", "SAMPLER"), ("slicer", "SLICER"))
    ):
        x = (99.47, 127.19, 154.99, 182.72, 210.55)[i] if L_ else (551.35, 579.09, 606.86, 634.63, 662.41)[i]
        one(
            "key_mode",
            f"{s}.mode_{a}",
            S(x, 281.57, 20.0, 8.0, 0.8),
            f"Pad mode key {w}, {n}",
            frame_="frame_mode",
            label=w,
            group_label="PAD MODE",
            cap_text=w,
        )
    for i, y in enumerate((302.33, 321.83), 1):
        one(
            "key_param",
            f"{s}.param{i}",
            SM(60.87 if L_ else 701.03, y + (0 if L_ else 0.11)),
            f'PARAMETER key, arrow to the {"right" if i == 1 else "left"}, {n}',
            frame_="frame_key",
            label="PARAMETER 1",
        )
    for a, w, x in (("bend_minus", "-", 28.67 if L_ else 710.8), ("bend_plus", "+", 51.16 if L_ else 733.3)):
        one(
            "key_bend",
            f"{s}.{a}",
            S(x, 356.47 if L_ else 356.2, 16.0, 8.0, 1.2),
            f'PITCH BEND {"minus" if w == "-" else "plus"}, {n}',
            frame_="frame_key",
            group_label="PITCH BEND",
        )
    # deck layer keys: 3 and 1 on the left deck, 2 and 4 on the right deck
    for num, side, x in ((("3", "a", 74.45), ("1", "b", 235.39)) if L_ else (("2", "a", 526.53), ("4", "b", 687.48))):
        q = S(x, 249.09, 23.99, 23.97)
        fr_ = "frame_layer_" + side
        framed(fr_, f"{s}.layer{num}", q)
        P.put("key_layer_" + side, f"{s}.layer{num}", q, SECT[s], f"Deck key {num}, {n}", label=num, cap_text=num)
    for r_, y in enumerate((312.05, 346.41)):
        for c_ in range(4):
            q = S((103.22, 137.68, 172.02, 206.48)[c_] if L_ else (555.18, 589.64, 623.98, 658.44)[c_], y, 28.0, 28.0, 1.6)
            P.put("pad", f"{s}.pad{4 * r_ + c_ + 1}", q, SECT[s], f"Pad {4 * r_ + c_ + 1}, {n}", style="pad_rgb")
            cut(q.x, q.y, rr(28.6, 28.6, 0.7))
    q = S(X(69.97), 29.0, 99.61, 23.59)
    P.place("strip_tray", f"{s}.strip_tray", q.x, q.y, H - TRD - 1.0, parent="case.cover_left" if L_ else "case.cover_right")
    cut(q.x, q.y, rr(99.61, 23.59, 1.8))
    P.put(
        "touch_strip",
        f"{s}.strip",
        (q.x, q.y + 2.25),
        SECT[s],
        f"STRIP SEARCH touch strip, {n}",
        label="STRIP SEARCH",
        z_base=H - TRD,
        leds=dict(count=15, along="x", x0=round(float(q.x) - 42.02, 2), x1=round(float(q.x) + 42.02, 2), y=19.7),
    )
    lean = math.degrees(math.atan2(td + LIP, 8.57))
    up_ = [0, sin(rad(lean)), cos(rad(lean))]
    P.place("strip_lamps", f"{s}.strip_lamps", q.x, q.y - 9.2, H - (td - LIP) / 2 + 0.05, axis=up_, parent=f"{s}.strip_tray")
    x, y0 = d(X(28.45)), PY0
    P.place(
        "frame_pitch", f"{s}.pitch_frame", x, (PY0 + PY1) / 2, H - 2.0, parent="case.cover_left" if L_ else "case.cover_right"
    )
    cut(x, (PY0 + PY1) / 2, rr(5.80, float(PY1 - PY0), 0.5))
    P.put(
        "cap_pitch",
        f"{s}.pitch",
        (x, d(297.95, "drawn at the last scale line")),
        SECT[s],
        f"Pitch fader, {n}",
        slot=dict(x=float(x), y0=float(PY0) + 1.5, y1=float(PY1) - 1.5, w=2.84),
        group_label="+%",
        scale=dict(ticks=19, y0=198.25, y1=297.95),
        label="0%",
    )
    P.place("lever_pitch", f"{s}.pitch_lever", x, d(297.95), H, parent=f"{s}.pitch")
    for a, y, turn in (("up", 237.44, None), ("down", 258.74, 180)):
        q = S(46.21 if L_ else 715.8, y, 7.62, 6.73, 1.2)
        P.put(
            "lens_arrow",
            f"{s}.takeover_{a}",
            (q.x, q.y),
            SECT[s],
            f'Take over lamp, arrow to the {"rear" if a == "up" else "front"}, {n}',
            z_base=H - 1.2,
            rot_deg=turn,
        )
        cut(q.x, q.y, UP if not turn else [[-a_, -b_] for a_, b_ in UP])
    q = S(46.20 if L_ else 715.8, 248.10, 8.03, 4.72, 1.2)
    P.put("lens_zero", f"{s}.pitch_zero", (q.x, q.y), SECT[s], f"Pitch 0 % lamp, {n}", label="0%", z_base=H - 1.2)
    cut(q.x, q.y, rr(8.03, 4.72, 0.6))
    # platter
    ax = d(X(float(AX)), "middle of the platter")
    ay = d(168.62, "middle of the platter")
    P.place("platter_ring", f"{s}.platter_ring", ax, ay, H - 2.0, parent="case.cover_left" if L_ else "case.cover_right")
    cut(ax, ay, circle(207.53, 180))
    P.place("platter", f"{s}.platter", ax, ay, H, parent=f"{s}.platter_ring")
    P.place("slipmat", f"{s}.slipmat", ax, ay, H + n3(14.58), parent=f"{s}.platter")
    P.place("vinyl", f"{s}.vinyl", ax, ay, H + n3(15.37), parent=f"{s}.slipmat")
    P.place("vinyl_label", f"{s}.vinyl_label", ax, ay, H + n3(17.36), parent=f"{s}.vinyl")
    P.place("adapter_45", f"{s}.adapter", ax, ay, H + n3(17.42), parent=f"{s}.vinyl")
    P.place("adapter_hub", f"{s}.adapter_hub", ax, ay, H + n3(21.26), parent=f"{s}.adapter")
    P.place("spindle", f"{s}.spindle", ax, ay, H, parent=f"{s}.platter")
    P.place("adapter_screw", f"{s}.adapter_screw", ax, ay + 3.3, H + n3(21.26) + 3.6, axis=(0, 1, 0), parent=f"{s}.adapter_hub")
    P.control_of(
        [
            f"{s}.{q_}"
            for q_ in ("platter", "slipmat", "vinyl", "vinyl_label", "adapter", "adapter_hub", "adapter_screw", "spindle")
        ],
        f"{s}.jog",
        (ax, ay),
        SECT[s],
        f"Motorized platter, {n}",
        "platter",
        dia=d(197.61),
        h=n3(34.96, "tip of the spindle"),
        vinyl_dia=n3(173.4),
        style="motorized platter with a 7 inch vinyl",
    )

# mixer
q = S(381.0, 24.75, 21.0)
P.put("knob_scroll", "m.scroll", q, "mixer", "Scroll knob (browse, push to load)")
cut(q.x, q.y, circle(21.0))
for a, w, x, y, sub in (
    ("back", "BACK", 352.55, 24.74, "+TRACK#"),
    ("fwd", "FWD", 409.58, 24.74, "+ALBUM"),
    ("crates", "CRATES", 352.55, 45.20, "+SONG"),
    ("prepare", "PREPARE", 381.12, 45.20, "+ARTIST"),
    ("files", "FILES", 409.58, 45.20, "+BPM"),
    ("load_a", "LOAD A", 352.55, 65.72, None),
    ("load_prepare", "LOAD PREPARE", 381.12, 65.72, None),
    ("load_b", "LOAD B", 409.58, 65.72, None),
):
    q = SM(x, y)
    P.put("key_browse", f"m.{a}", q, "mixer", f"{w} key", label=w, sublabel=sub, cap_text=w)
    cut(q.x, q.y, rr(17.0, 9.0, 0.5))
q = S(317.68, 59.03, 8.0, limit=1.0)
P.put("key_panel", "m.panel", q, "mixer", "PANEL / VIEW key", label="PANEL", sublabel="VIEW")
cut(q.x, q.y, circle(8.90))
for a, w, x in (("booth", "BOOTH", 317.99), ("master", "MASTER", 443.95)):
    q = S(x, 36.24, 19.70, limit=1.2)
    P.put("knob_level", f"m.{a}", q, "mixer", f"{w} level knob", label=w)
    cut(q.x, q.y, circle(19.70))
for a, w, x in (("a", "A", 436.95), ("b", "B", 451.69)):
    q = S(x, 59.25, 8.02, limit=1.0)
    P.put("key_fxab", f"m.master_fx_{a}", q, "mixer", f"MASTER FX {w} key", label=w, group_label="MASTER FX", cap_text=w)
    cut(q.x, q.y, circle(9.0))
CHX = {"3": 317.99, "1": 360.0, "2": 402.0, "4": 444.0}
for ch, x in CHX.items():
    for a, w, dx in (("a", "A", -7.0), ("b", "B", 7.74)):
        q = S(x + dx, 97.20, 8.02, limit=1.4)
        P.put("key_fxab", f"m.ch{ch}_fx_{a}", q, "mixer", f"FX {w} key, channel {ch}", label=w, group_label="FX", cap_text=w)
        cut(q.x, q.y, circle(9.0))
    for a, w, y in (("gain", "GAIN", 115.75), ("treble", "TREBLE", 139.56), ("mid", "MID", 165.82), ("bass", "BASS", 190.84)):
        q = S(x, y, 15.0, limit=1.4)
        P.put("knob_eq", f"m.ch{ch}_{a}", q, "mixer", f"{w} knob, channel {ch}", label=w)
        cut(q.x, q.y, circle(15.0))
    q = S(x, 218.1, 19.70, limit=1.6)
    P.put("knob_filter", f"m.ch{ch}_filter", q, "mixer", f"FILTER knob, channel {ch}", label="FILTER")
    cut(q.x, q.y, circle(19.70))
    q = S(x - 10.05, 240.10, 8.0, limit=1.2)
    P.put("key_pfl", f"m.ch{ch}_pfl", q, "mixer", f"Headphone cue key, channel {ch}", cap_icon="headphones")
    cut(q.x, q.y, circle(8.90))
    q = S(x + 9.95, 240.10, 12.6, 6.6, limit=1.0)
    P.put("toggle_input", f"m.ch{ch}_input", (q.x, q.y), "mixer", f"Input switch PC / MIC / LINE, channel {ch}")
    P.place("toggle_well", f"m.ch{ch}_input_well", q.x, q.y, H - 1.6, parent="case.cover_mixer")
    cut(q.x, q.y, rr(12.6, 6.6, 3.29, 8))
    q = S({"3": 304.49, "1": 346.37, "2": 415.45, "4": 457.52}[ch], 165.15, 5.0, 67.86)
    P.put(
        "meter_channel",
        f"m.ch{ch}_meter",
        q,
        "mixer",
        f"Level meter, channel {ch}",
        label=ch,
        z_base=H - 0.97,
        leds=dict(count=11),
    )
    cut(q.x, q.y, rr(5.0, 67.86, 0.2))
    xs = S(x, 263.74, 18.73, 2.37, limit=1.2).x
    P.put(
        "cap_fader",
        f"m.ch{ch}_fader",
        (xs, d(263.74, "drawn at the first scale line")),
        "mixer",
        f"Channel fader {ch}",
        label=ch,
        slot=dict(x=float(xs), y0=258.24, y1=314.2, w=3.40),
        scale=dict(ticks=10, y0=263.7, y1=308.65),
    )
    cut(xs, 286.22, rr(3.40, 55.96, 0.3))
    P.place("lever_channel", f"m.ch{ch}_fader_lever", xs, d(263.74), H, parent=f"m.ch{ch}_fader")
for a, x, w in (("left", 375.99, "left"), ("right", 386.01, "right")):
    q = S(x, 148.16, 5.0, 67.86)
    P.put(
        "meter_channel",
        f"m.master_meter_{a}",
        q,
        "mixer",
        f"MASTER level meter, {w}",
        label="MASTER",
        z_base=H - 0.97,
        leds=dict(count=11),
    )
    cut(q.x, q.y, rr(5.0, 67.86, 0.2))
q = S(381.0, 80.71, 67.91, 5.0)
P.put("meter_bpm", "m.bpm_meter", q, "mixer", "BPM meter", label="BPM METER", z_base=H - 0.97, leds=dict(count=11))
cut(q.x, q.y, rr(67.91, 5.0, 0.2))
P.put("lens_usb", "m.usb_lamp", (d(381.0), d(190.63)), "mixer", "USB lamp", label="USB", z_base=H - 1.2)
cut(381.0, 190.63, rr(5.80, 2.70, 0.2))
P.put(
    "cap_fader",
    "m.crossfader",
    (d(402.9, "drawn at the right end"), d(353.02)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="vertical",
    rot_deg=90,
    slot=dict(y=353.02, x0=356.8, x1=405.2, w=3.40),
    z_base=H - 0.65,
)
cut(381.0, 353.02, rr(48.4, 3.40, 0.3))
P.place("lever_cross", "m.crossfader_lever", d(402.9), d(353.02), H, parent="m.crossfader", rot=90)

# screws of the top plates
TOPS = [
    (11.3, 115.7),
    (98.9, 71.3),
    (211.7, 71.3),
    (282.3, 85.8),
    (49.9, 128.4),
    (260.3, 128.5),
    (55.8, 221.6),
    (254.6, 221.5),
    (11.5, 271.0),
    (99.0, 266.1),
    (211.5, 266.0),
    (282.2, 266.1),
    (81.0, 328.8),
    (229.2, 328.8),
    (301.8, 85.9),
    (381.2, 109.2),
    (460.3, 85.3),
    (381.0, 209.1),
    (301.9, 265.9),
    (460.2, 266.0),
    (380.8, 320.7),
    (480.1, 85.8),
    (550.7, 71.4),
    (662.9, 71.3),
    (750.2, 115.6),
    (501.9, 128.5),
    (711.6, 128.4),
    (507.3, 221.4),
    (705.5, 221.2),
    (479.7, 266.0),
    (550.1, 265.9),
    (662.4, 265.7),
    (749.5, 270.8),
    (532.4, 328.7),
    (680.0, 328.6),
]
for i, (x, y) in enumerate(TOPS, 1):
    side = "left" if x < 292 else "right" if x > 470 else "mixer"
    P.place(
        "screw_case",
        f"case.screw_top{i}",
        photo(x, "FLAT", "middle of the head on the straight picture", 0.4),
        photo(y, "FLAT", "middle of the head on the straight picture", 0.4),
        H - 5.0,
        face="top",
        parent="case.cover_" + side,
    )
    cut(x, y, circle(5.98, 24))

# ---- front wall ----------------------------------------------------------------------------------------------------------
KNF = -1.47  # the front knobs sit deeper: only 13.6 mm stand out


def wall(part, id, x, z_, name, sect, hole=None, on="FRD", at=0.0, **kw):
    """a piece on the front or rear wall; hole: its opening in the panel as an outline round (x, z)"""
    v = f if sect == "f" else r
    if hole:
        (FCUT if sect == "f" else RCUT).append([[round(x + a, 3), round(z_ + b, 3)] for a, b in hole])
    y = (YF + at) if sect == "f" else (YR - at)
    return P.put(part, id, (v(x), v(z_)), SECT[sect], name, face="front" if sect == "f" else "rear", face_y=y, **kw)


wall("socket_combo", "f.mic1", 96.98, 29.93, "MIC1 input", "f", circle(24.03), label="MIC1 INPUT")
for a, w, x in (("mic1_gain", "GAIN", 125.16), ("mic1_bass", "BASS", 150.05), ("mic1_treble", "TREBLE", 175.17)):
    wall("knob_time", "f." + a, x, 29.58, f"MIC1 {w} knob", "f", circle(14.68), at=KNF, label=w)
wall("switch_mic", "f.mic1_switch", 200.36, 28.74, "MIC1 switch OFF / ON", "f", label="MIC1")
FCUT.append(rr(11.52, 7.50, 3.74, 8, 202.24, 28.74))
for ch, x in (("3", 331.0), ("1", 358.4), ("2", 403.6), ("4", 431.0)):
    wall(
        "switch_assign",
        f"f.assign{ch}",
        x,
        28.4,
        f"Crossfader assign switch, channel {ch}",
        "f",
        rr(13.2, 7.3, 3.64, 8),
        label=ch,
        sublabel="A OFF B",
    )
wall("knob_time", "f.xfader_contour", 381.0, 29.70, "XFADER CONTOUR knob", "f", circle(13.95), at=KNF, label="XFADER CONTOUR")
wall("knob_time", "f.cue_blend", 577.26, 29.70, "Cue BLEND knob", "f", circle(13.95), at=KNF, label="BLEND")
wall("switch_mic", "f.split_cue", 592.93, 28.74, "SPLIT CUE switch", "f", label="SPLIT CUE")
FCUT.append(rr(11.52, 7.50, 3.74, 8, 594.81, 28.74))
wall("knob_time", "f.cue_volume", 612.30, 29.70, "Cue VOLUME knob", "f", circle(13.95), at=KNF, label="VOLUME")
wall("jack_635", "f.phones_635", 638.80, 29.88, "Headphone socket 6.35 mm", "f", circle(11.5))
wall("jack_35", "f.phones_35", 658.40, 29.74, "Headphone socket 3.5 mm", "f", circle(7.5))
for i, (x, z_) in enumerate(((87.2, 41.6), (106.8, 18.4)), 1):
    screw_front(f"f.mic1_screw{i}", x, z_, part="screw_socket", deep=0.0, parent="case.panel_front")
for i, (x, z_) in enumerate(((137.9, 30.0), (162.9, 30.0), (187.95, 30.0), (393.5, 30.0), (564.6, 30.0), (624.6, 30.0)), 1):
    screw_front(f"f.screw_small{i}", x, z_, part="screw_wall", deep=0.0, parent="case.panel_front")
FLF = [(33.2, 61.3), (161.7, 61.1), (282.8, 60.9), (300.7, 60.9), (460.9, 60.8), (479.1, 60.7), (600.1, 61.1), (729.3, 61.2)]
FLR = [(32.9, 60.4), (161.9, 60.8), (283.2, 60.9), (300.9, 60.9), (460.8, 60.7), (478.8, 60.5), (599.7, 60.8), (728.7, 60.8)]
SIDE = lambda x: "left" if x < 292 else "right" if x > 470 else "mixer"
for i, (x, z_) in enumerate(FLF, 1):
    screw_front(f"case.screw_fold_front{i}", x, z_, YFF, "case.cover_" + SIDE(x))
for i, (x, z_) in enumerate(FLR, 1):
    screw_rear(f"case.screw_fold_rear{i}", x, z_, YRF, "case.cover_" + SIDE(x))
for i, (x, z_) in enumerate(((51.1, 43.3), (300.8, 43.2), (460.9, 43.2), (711.3, 43.6)), 1):
    screw_front(f"case.screw_panel_front{i}", x, z_, parent="case.panel_front")
    FCUT.append(circle(5.98, 24, x, z_))
for i, (x, z_) in enumerate(((50.8, 43.1), (301.1, 42.8), (460.7, 42.7), (711.1, 43.3)), 1):
    screw_rear(f"case.screw_panel_rear{i}", x, z_, parent="case.panel_rear")
    RCUT.append(circle(5.98, 24, x, z_))

# ---- rear wall -----------------------------------------------------------------------------------------------------------
wall("power_key", "b.power", 85.55, 27.82, "POWER key", "b", circle(17.93), label="POWER", cap_icon="power")
for i, (x, z_) in enumerate(((85.9, 45.1), (86.0, 11.2)), 1):
    screw_rear(f"b.power_screw{i}", x, z_, parent="case.panel_rear")
    RCUT.append(circle(5.98, 24, x, z_))
wall(
    "iec_inlet",
    "b.mains",
    124.64,
    26.5,
    "Mains inlet AC IN",
    "b",
    rr(29.0, 21.4, 1.5),
    label="AC IN 100V-240V",
    sublabel="50-60Hz 125W",
)
for i, (x, z_) in enumerate(((103.2, 26.7), (143.7, 26.7)), 1):
    screw_rear(f"b.mains_screw{i}", x, z_, y=float(YR) - 2.05, part="screw_socket", deep=0.0, parent="b.mains")
P.place(
    "earth_stud",
    "b.earth_stud",
    photo(144.9, "REAR", "middle of the bright head", 0.4),
    YR,
    photo(15.2, "REAR", "middle of the bright head", 0.4),
    face="rear",
    parent="case.panel_rear",
)
RCAS = [
    ("booth", "BOOTH", 168.83, 36.09, 21.89),
    ("master", "MASTER", 184.07, 36.09, 21.89),
    ("in3", "3", 516.53, 36.38, 22.18),
    ("in1", "1", 531.7, 36.38, 22.18),
    ("in2", "2", 570.5, 36.38, 22.18),
    ("in4", "4", 585.7, 36.38, 22.18),
]
for a, w, x, zl, zr in RCAS:
    nm = f"{w} output" if a in ("booth", "master") else f"Channel {w} input"
    wall("socket_rca", f"b.{a}_l", x, zl, f"{nm}, left", "b", circle(12.02), label=w, sublabel="L", style="rca_white")
    wall("socket_rca", f"b.{a}_r", x, zr, f"{nm}, right", "b", circle(12.02), label=w, sublabel="R", style="rca_red")
    P.place(
        "rca_bridge", f"b.{a}_bridge", r(x), YR + 0.28, r(round((zl + zr) / 2 - 0.1, 2)), face="rear", parent="case.panel_rear"
    )
for i, (x, z_) in enumerate(((175.9, 29.1), (524.4, 29.1), (578.5, 29.3)), 1):
    screw_rear(f"b.rca_screw{i}", x, z_, part="screw_socket", deep=0.0, parent="case.panel_rear")
for a, w, x, sc in (
    ("left", "LEFT", 204.71, ((214.3, 40.1), (194.7, 19.9))),
    ("right", "RIGHT", 231.80, ((241.3, 40.3), (221.6, 20.0))),
):
    wall(
        "socket_xlr_out",
        f"b.xlr_{a}",
        x,
        30.11,
        f"BALANCED OUTPUT {w}",
        "b",
        circle(24.03),
        label=w,
        group_label="BALANCED OUTPUT",
    )
    for i, (x_, z_) in enumerate(sc, 1):
        screw_rear(f"b.xlr_{a}_screw{i}", x_, z_, part="screw_socket", deep=0.0, parent="case.panel_rear")
FANX, FANZ = 265.81, 29.87


def arcslot(r0, r1, a0, a1, n=14):
    pt = lambda q, a: [round(FANX + q * cos(rad(a)), 3), round(FANZ + q * sin(rad(a)), 3)]
    return [pt(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [pt(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)]


for r0, r1 in ((11.27, 12.3), (14.27, 15.3), (17.27, 18.3)):
    for a0, a1 in ((-84, 22), (35, 145), (158, 264)):
        RCUT.append(arcslot(r0, r1, a0, a1))
P.place("fan", "b.fan", r(FANX), YR + 1.2, r(FANZ), face="rear", parent="case.panel_rear")
for i, (x, z_) in enumerate(((249.95, 13.8), (249.95, 45.8), (282.0, 13.8), (282.0, 45.8)), 1):
    P.place("screw_fan", f"b.fan_screw{i}", r(x), YR, r(z_), face="rear", parent="case.panel_rear")
wall("usb_b", "b.usb", 494.59, 37.0, "USB socket", "b", rr(13.02, 11.70, 0.3), label="USB")
for a, x, w in (("a", 545.1, "1 and 3"), ("b", 557.2, "2 and 4")):
    wall("switch_line", f"b.line_phono_{a}", x, 38.9, f"LINE / PHONO switch for inputs {w}", "b", label="LINE", sublabel="PHONO")
    RCUT.append(rr(5.0, 9.5, 0.2, 4, x, 36.55))
wall("switch_torque", "b.motor_torque", 632.63, 37.5, "MOTOR TORQUE switch", "b", label="MOTOR TORQUE", sublabel="LOW")
RCUT.append(rr(9.6, 5.0, 0.2, 4, 630.4, 37.5))
wall("socket_combo", "b.mic2", 607.38, 27.68, "MIC2 input", "b", circle(24.03), label="MIC2 INPUT", rot_deg=180)
for i, (x, z_) in enumerate(((617.5, 39.3), (597.6, 16.1)), 1):
    screw_rear(f"b.mic2_screw{i}", x, z_, part="screw_socket", deep=0.0, parent="case.panel_rear")
wall("ground_post", "b.phono_gnd", 630.36, 20.24, "PHONO GND post", "b", circle(3.4, 16), label="PHONO GND")

# ---- the two wall panels and the three top plates, with every opening collected above ---------------------------------------------
wallpanel(
    "panel_front",
    "Lower front panel",
    FCUT,
    False,
    [
        ("FRD", "outline and openings"),
        ("FRONT", "whole front straight on"),
        ("BON9", "left part"),
        ("BON10", "middle"),
        ("BON11", "right part"),
    ],
    "MT112048902, MT1120410001",
)
wallpanel(
    "panel_rear",
    "Lower rear panel",
    RCUT,
    True,
    [
        ("RRD", "outline and openings"),
        ("REAR", "whole rear straight on"),
        ("BON6", "half with the inputs"),
        ("BON7", "half with the mains inlet"),
    ],
    "MT112049002, MT1120410101",
)
P.place("panel_front", "case.panel_front", f(Wf / 2), YF - 1.0, f(ZP), face="front", parent="case.tray")
P.place("panel_rear", "case.panel_rear", r(Wf / 2), YR + 1.0, r(ZP), face="rear", parent="case.tray")
fold = lambda side: [(x, z_, 1) for x, z_ in FLF if SIDE(x) == side] + [(x, z_, -1) for x, z_ in FLR if SIDE(x) == side]
plate(
    "cover_left",
    "Top cover plate, left deck",
    3.25,
    290.74,
    DECK,
    "fine matt charcoal",
    [
        ("TOPD", "outline and every opening"),
        ("FLAT", "plate straight from above"),
        ("FRD", "folded edge from the front"),
        ("HERO", "whole unit"),
    ],
    fold("left"),
    "MT1130012201",
)
plate(
    "cover_mixer",
    "Top cover plate, mixer",
    293.49,
    468.51,
    MIXC,
    "gloss black, mirrors the lamps",
    [
        ("TOPD", "outline and every opening"),
        ("PLATE", "the bare plate with all openings and printing"),
        ("KNOBS", "gloss surface close up"),
        ("FLAT", "plate straight from above"),
    ],
    fold("mixer"),
    "MT1130012602",
)
plate(
    "cover_right",
    "Top cover plate, right deck",
    471.26,
    758.75,
    DECK,
    "fine matt charcoal",
    [
        ("TOPD", "outline and every opening"),
        ("BON17", "right deck"),
        ("FLAT", "plate straight from above"),
        ("FRD", "folded edge from the front"),
    ],
    fold("right"),
    "MT1130012301",
)

# ==== printing ============================================================================================================
WORDS = json.load(open(P.raw + "/work/words_top.json"))  # boxes round every printed word of the top drawing
OFF = {
    30: (-0.52, 0.12),
    118: (-0.86, 0.3),
    129: (-0.65, 0.2),
    153: (-0.5, 0),
    225: (-0.55, 0.2),
    21: (0.52, -0.29),
    27: (0.46, 0.14),
    4: (0.52, 0),
    14: (0.49, 0),
    15: (0.51, 0),
    16: (0.49, 0.1),
    5: (0.62, 0),
    123: (-0.84, 0.24),
    130: (-0.75, 0.2),
    157: (-0.77, 0),
    292: (-0.72, 0),
    293: (-0.55, 0),
    26: (-0.53, -0.14),
    192: (-0.97, 0),
    54: (-0.49, -0.18),
    74: (-0.54, -0.2),
    104: (-1.08, 0),
    113: (-0.57, -0.2),
    126: (-1.13, 0.2),
    124: (0.51, -0.38),
    95: (0.44, -0.38),
    136: (-0.34, 0),
    120: (-0.28, -0.2),
    107: (-0.33, 0.26),
    106: (0, 0.31),
    108: (-0.18, 0.22),
    109: (0.19, 0.2),
    89: (0.47, -0.3),
    154: (-0.31, 0.15),
    156: (0.34, 0.13),
}
OFF.update({i: (0, 1.2) for i in range(96, 104)})  # the real MIN and MAX of TREBLE stand 1.2 mm lower than drawn


def wbox(i, part=None):
    """the box of a word of the drawing, moved to its place on the real unit; part = [x0, y0, x1, y1] for one word out of several"""
    b, o = part or WORDS[i]["b"], OFF.get(i, (0, 0))
    return [round(b[0] + o[0], 2), round(b[1] + o[1], 2), round(b[2] + o[0], 2), round(b[3] + o[1], 2)]


def word(i, text, part=None, color=None, **kw):
    P.text(text, wbox(i, part), "TOPD", color=color or (WHITE if WORDS[i]["c"] == "#231f20" else RED), **kw)


def seen(text, box, color=WHITE, src="FLAT", **kw):
    P.text(text, box, src, color=color, **kw)  # a word that the drawing hides, read on a picture


def outlines(i, part=None, eps=0.03, longest=None):
    """the true shapes of a sign inside the box of a word"""
    b = part or WORDS[i]["b"]
    o = OFF.get(i, (0, 0))
    L = []
    for q in T.inside(b[0] - 0.05, b[1] - 0.05, b[2] + 0.05, b[3] + 0.05):
        if q.get("fill") in ("#231f20", "#ef4035") and q.get("pts") and not str(q["id"]).startswith("L"):
            L.append([[round(a + o[0], 2), round(c + o[1], 2)] for a, c in simplify(q["pts"], eps)])
    if not L:
        raise SystemExit(f"no sign in word {i}")
    return L


def sign(i, what, color=None, part=None, **kw):
    P.print(
        "printed_icon",
        wbox(i, part),
        "TOPD",
        icon=what,
        outlines=outlines(i, part),
        color=color or (WHITE if WORDS[i]["c"] == "#231f20" else RED),
        **kw,
    )


def frame_no(i, digit, color=WHITE, on=None, line=0.55):
    """a figure in a rounded frame"""
    b = wbox(i)
    w_ = b[2] - b[0]
    line = {4: 0.28, 7.5: 0.53, 10.15: 0.7}[min((4, 7.5, 10.15), key=lambda v: abs(v - w_))]
    P.print(
        "printed_frame",
        [round(b[0] + line / 2, 2), round(b[1] + line / 2, 2), round(b[2] - line / 2, 2), round(b[3] - line / 2, 2)],
        "TOPD",
        line_mm=line,
        corner_r=round(0.16 * w_, 2),
        color=color,
        **(dict(on=on) if on else {}),
    )
    g = [
        q
        for q in T.inside(b[0] - 1.2, b[1] - 1, b[2] + 1.2, b[3] + 1)
        if q.get("fill") == "#231f20"
        and 0.2 * w_ < q["w"] < 0.6 * w_
        and 0.45 * w_ < q["h"] < 0.8 * w_
        and not str(q["id"]).startswith("L")
    ]
    o = OFF.get(i, (0, 0))
    G = [
        min(q["x0"] for q in g) + o[0],
        min(q["y0"] for q in g) + o[1],
        max(q["x1"] for q in g) + o[0],
        max(q["y1"] for q in g) + o[1],
    ]
    P.text(digit, [round(v, 2) for v in G], "TOPD", color=color, **(dict(on=on) if on else {}))


DARK = "#3b3d40"  # dark letters on the light grey keys
bar = lambda rect, src="TOPD", **kw: P.print(
    "printed_line",
    [round(float(v), 2) for v in rect],
    src,
    line_mm=round(min(rect[2] - rect[0], rect[3] - rect[1]), 2),
    color=kw.pop("color", WHITE),
    **kw,
)
poly_ = lambda i, part=None, what="bracket line", **kw: P.print(
    "printed_icon", wbox(i, part), "TOPD", icon=what, outlines=outlines(i, part), color=WHITE, **kw
)
# --- both decks
for s in "lr":
    L_ = s == "l"
    k = lambda a, b: a if L_ else b
    i = k(0, 1)
    b = WORDS[i]["b"]
    sign(i, "arrow to the left", part=[b[0], b[1], b[0] + 2.55, b[3]])
    sign(i, "arrow to the right", part=[b[2] - 2.55, b[1], b[2], b[3]])
    word(i, "STRIP SEARCH", [b[0] + 3.5, b[1] + 0.15, b[2] - 3.6, b[3] - 0.1])
    i = k(13, 12)
    b = WORDS[i]["b"]
    G = [
        q
        for q in T.inside(b[0] - 0.05, b[1] - 0.05, b[2] + 0.05, b[3] + 0.05)
        if q.get("fill") == "#231f20" and 2.0 < q["h"] < 2.6 and q["w"] < 2.2
    ]
    word(i, "BEAT GRID", [min(q["x0"] for q in G), min(q["y0"] for q in G), max(q["x1"] for q in G), max(q["y1"] for q in G)])
    for q in T.inside(b[0] - 0.05, b[1] - 0.05, b[2] + 0.05, b[3] + 0.05):
        if q.get("fill") == "#231f20" and q["w"] > 3 and not str(q["id"]).startswith("L"):
            P.print(
                "printed_icon",
                [q["x0"], q["y0"], q["x1"], q["y1"]],
                "TOPD",
                icon="bracket line",
                outlines=[simplify(q["pts"], 0.03)],
                color=WHITE,
            )
    word(k(30, 35), "TAP", color=RED, on=f"{s}.tap")
    seen("ADJUST", k([40.2, 53.2, 53.0, 55.6], [694.6, 53.3, 707.2, 55.7]))
    seen("SLIP", k([58.7, 53.2, 64.5, 55.6], [711.3, 53.3, 717.2, 55.7]))
    seen("SET", k([44.0, 69.7, 49.3, 72.1], [697.5, 69.8, 702.9, 72.2]), RED)
    seen("CLEAR", k([56.5, 69.7, 65.3, 72.1], [710.0, 69.8, 718.6, 72.2]), RED)
    for j, id in ((k(31, 33), "grid_adjust"), (k(32, 34), "grid_slip"), (k(91, 94), "slip_mode"), (k(116, 117), "range")):
        b = WORDS[j]["b"]
        P.print(
            "printed_dots",
            wbox(j),
            "TOPD",
            points=[[round((b[0] + b[2]) / 2, 2), round((b[1] + b[3]) / 2, 2)]],
            dot_mm=3.0,
            color=RED,
            on=f"{s}.{id}",
        )
    word(k(36, 42), "START TIME")
    word(k(52, 53), "STOP TIME")
    q0 = k((75.5, 86.6, 82.6), (672.4, 683.5, 82.6))
    q1 = k((56.5, 67.5, 101.3), (691.5, 702.5, 101.3))
    for x0, x1, y in (q0, q1):
        seen("-/", [x0, y, x0 + 3.3, y + 2.2])
        seen("\\+", [x1, y, x1 + 3.9, y + 2.2])
    word(k(51, 54), "BLEEP")
    word(k(73, 74), "REVERSE")
    seen("SLIP", k([25.8, 127.6, 31.5, 130.0], [730.6, 127.6, 736.3, 130.0]))
    seen("MODE", k([24.8, 130.5, 32.5, 132.9], [729.7, 130.5, 737.4, 132.9]))
    b = WORDS[k(95, 104)]["b"]
    m_ = (b[1] + b[3]) / 2
    word(k(95, 104), "MOTOR")
    word(k(105, 111), "OFF")
    word(k(112, 113), "RANGE")
    word(k(124, 126), "MASTER")
    word(k(125, 127), "TEMPO")
    for j, a, t_ in zip(k((17, 18, 19, 20), (22, 23, 24, 25)), ("fx1", "fx2", "fx3", "beat"), ("FX 1", "FX 2", "FX 3", "BEAT")):
        word(j, t_, color=RED, on=f"{s}.{a}")
    word(k(21, 26), "MODE")
    i = k(55, 56)
    b = WORDS[i]["b"]
    c0 = [round((b[0] + b[2]) / 2, 2), round((b[1] + b[3]) / 2, 2)]
    P.print(
        "printed_arc",
        wbox(i),
        "TOPD",
        centre=c0,
        r_outer=6.42,
        arcs=[dict(a0=0, a1=360, w0=0.7, w1=0.7)],
        color=RED,
        on=f"{s}.shift",
    )
    word(i, "SHIFT", [c0[0] - 4.46, 95.69, c0[0] + 4.46, 98.57], color=RED, on=f"{s}.shift")
    if L_:
        sign(92, "hand that touches, with a T", color=RED, on="l.touch")
        seen("TOUCH", [273.3, 129.9, 282.3, 132.2])
        seen("TOUCH LOCK", [268.9, 149.5, 285.0, 151.9], RED)
    else:
        sign(93, "letters FX and a hand", color=RED, on="r.filter_roll")
        seen("FILTER ROLL", [475.2, 129.7, 493.2, 132.3])
        word(110, "FILTER FX")
    word(k(114, 115), "HOT CUE")
    for n_, j in enumerate(k((118, 129, 143, 153, 185), (123, 130, 144, 157, 190)), 1):
        word(j, str(n_), color=RED, on=f"{s}.hotcue{n_}")
    word(k(132, 133), "-%")
    word(k(261, 268), "+%")
    word(k(180, 181), "0%")
    for j in k(
        (134, 140, 142, 147, 148, 150, 158, 160, 166, 182, 195, 196, 198, 208, 218, 236, 242, 251, 257, 258),
        (139, 141, 145, 146, 149, 152, 159, 165, 179, 193, 194, 197, 207, 213, 219, 237, 250, 252, 259, 260),
    ):
        bar(wbox(j))
    for j, num in k(((183, "3"), (184, "1")), ((191, "2"), (192, "4"))):
        frame_no(j, num, RED, f"{s}.layer{num}")
    for j, a, t_ in zip(
        k((220, 221, 222, 223, 224), (231, 232, 233, 234, 235)),
        ("cues", "auto", "loop", "sampler", "slicer"),
        ("CUES", "AUTO/ROLL", "LOOP", "SAMPLER", "SLICER"),
    ):
        word(j, t_, color=DARK, on=f"{s}.mode_{a}")
    if L_:
        poly_(243, [89.09, 288.98, 147.75, 290.73])
        poly_(244, [162.18, 288.98, 220.83, 290.73])
        seen("PAD MODE", [148.45, 289.38, 161.50, 291.70], src="TOPD")
        poly_(269, what="bracket of the pads and PARAMETER keys")
        bar([86.1, 297.6, 86.45, 361.2])
        bar([86.1, 297.25, 88.0, 297.6])
        bar([86.1, 361.05, 88.0, 361.4])
        seen("PARAMETER 1", [50.16, 310.9, 67.4, 313.2], src="TOPD")
        word(281, "[2]")
    else:
        poly_(249, [541.05, 288.98, 599.7, 290.73])
        poly_(249, [614.13, 288.98, 672.79, 290.73])
        seen("PAD MODE", [600.4, 289.38, 613.45, 291.70], src="TOPD")
        poly_(267, [687.97, 302.14, 689.73, 321.98], "bracket of the PARAMETER keys")
        bar([675.66, 312.13, 688.14, 312.49])
        bar([675.95, 297.6, 676.3, 361.0])
        bar([674.4, 297.25, 676.3, 297.6])
        bar([674.4, 360.9, 676.3, 361.25])
        seen("PARAMETER 1", [692.0, 310.9, 708.9, 313.2], src="PADS")
        seen("[2]", [709.9, 310.6, 713.2, 313.7], RED, src="PADS")
    for j, a, t_ in k(
        ((262, "param1", "triangle to the right"), (285, "param2", "triangle to the left")),
        ((None, "param1", "triangle to the right"), (None, "param2", "triangle to the left")),
    ):
        if j:
            sign(j, t_, color=DARK, on=f"{s}.{a}")
        else:
            q_ = T["F28261" if a == "param1" else "F28262"]
            P.print("printed_icon", q_.rect, "TOPD", icon=t_, outlines=[q_.pts], color=DARK, on=f"{s}.{a}")
    if L_:
        P.brand(wbox(283), "TOPD", "product mark")
        P.brand([714.6, 317.6, 747.4, 325.2], "TOPD", "partner mark")
    word(k(294, 296), "PITCH")
    word(k(295, 297), "BEND")
    sign(k(300, 301), "minus", color=RED, on=f"{s}.bend_minus")
    sign(k(298, 299), "plus", color=RED, on=f"{s}.bend_plus")
    word(k(225, 230), "SYNC", color=RED, on=f"{s}.sync")
    word(k(274, 279), "CUE", color=RED, on=f"{s}.cue")
    sign(k(290, 292), "play triangle", color="#f4f4f4", on=f"{s}.play")
    sign(k(291, 293), "two pause bars", color="#f4f4f4", on=f"{s}.play")
    seen("SYNC OFF", k([259.1, 289.0, 272.7, 291.6], [489.5, 289.0, 503.0, 291.6]), RED)
    seen("STUTTER", k([259.2, 363.6, 271.9, 366.2], [489.8, 363.6, 502.2, 366.2]), RED)
# --- mixer
for i, t_, id in (
    (2, "BACK", "back"),
    (3, "FWD", "fwd"),
    (8, "CRATES", "crates"),
    (9, "PREPARE", "prepare"),
    (10, "FILES", "files"),
):
    word(i, t_, color=RED, on=f"m.{id}")
for i, t_ in ((4, "+TRACK#"), (5, "+ALBUM"), (14, "+SONG"), (15, "+ARTIST"), (16, "+BPM"), (27, "VIEW")):
    word(i, t_)
b = WORDS[6]["b"]
G = [
    q
    for q in T.inside(b[0] - 0.05, b[1] - 0.05, b[2] + 0.05, b[3] + 0.05)
    if q.get("fill") == "#231f20" and not str(q["id"]).startswith("L")
]
g = [q for q in G if q["w"] < 5]
word(6, "VIEW", [min(q["x0"] for q in g), min(q["y0"] for q in g), max(q["x1"] for q in g), max(q["y1"] for q in g)])
for q in G:
    if q["w"] > 5:
        P.print(
            "printed_icon",
            [q["x0"], q["y0"], q["x1"], q["y1"]],
            "TOPD",
            icon="bracket line",
            outlines=[simplify(q["pts"], 0.03)],
            color=WHITE,
        )
seen("PANEL", [304.0, 58.4, 312.5, 61.0])
for i, w, id in (
    (37, "LOAD", "load_a"),
    (38, "A", "load_a"),
    (39, "LOAD", "load_prepare"),
    (43, "PREPARE", "load_prepare"),
    (40, "LOAD", "load_b"),
    (41, "B", "load_b"),
):
    word(i, w, color=RED, on=f"m.{id}")
word(45, "BPM")
word(46, "METER")
word(44, "MASTER FX")
word(28, "A", color=RED, on="m.master_fx_a")
word(29, "B", color=RED, on="m.master_fx_b")
word(128, "MASTER")
word(131, "USB")
for ch, a, b_, fx in (("3", 59, 60, 69), ("1", 61, 62, 70), ("2", 63, 64, 71), ("4", 65, 66, 72)):
    word(a, "A", color=RED, on=f"m.ch{ch}_fx_a")
    word(b_, "B", color=RED, on=f"m.ch{ch}_fx_b")
    word(fx, "FX")


def minmax(cx, cy, i, small=True, texts=("MIN", "MAX"), parts=None, top_tick=True):
    """the end marks of a knob: thin tick with the first word at the left, thick tick with the second word at the right, as drawn"""
    o = OFF.get(i, (0, 0))
    R0 = 6.2 if small else 7.9
    for q in T.inside(cx - 11.6, cy + R0 - 0.3, cx + 11.6, cy + 13.2):
        if (
            q.get("fill") == "#231f20"
            and not str(q["id"]).startswith("L")
            and q.get("pts")
            and 1.2 < q["w"] < 3.2
            and q["h"] > 2.0
            and abs(q["x"] - cx) > 2.8
            and q["y0"] < cy + R0 + (0.9 if small else 1.4)
        ):
            P.print(
                "printed_icon",
                [round(q["x0"] + o[0], 2), round(q["y0"] + o[1], 2), round(q["x1"] + o[0], 2), round(q["y1"] + o[1], 2)],
                "TOPD",
                icon="end tick",
                outlines=[[[round(u + o[0], 2), round(v + o[1], 2)] for u, v in simplify(q["pts"], 0.03)]],
                color=WHITE,
            )
    for t_, (x0, x1) in zip(texts, parts or ((cx - 8.68, cx - 5.30), (cx + 5.80, cx + 9.57))):
        y0 = cy + (7.47 if small else 10.02) + o[1]
        P.text(t_, [round(x0 + o[0], 2), round(y0, 2), round(x1 + o[0], 2), round(y0 + 1.61, 2)], "TOPD", color=WHITE)
    if top_tick:
        P.print(
            "printed_line",
            None,
            "KNOBS",
            points=[[round(cx, 2), round(cy - R0 - 2.6, 2)], [round(cx, 2), round(cy - R0 - 1.0, 2)]],
            line_mm=0.6,
            color=WHITE,
        )


for (ch, x), g, tr, w_ in zip(CHX.items(), (75, 77, 79, 81), (96, 98, 100, 102), range(4)):
    cx = {"3": 317.99, "1": 360.29, "2": 402.13, "4": 443.75}[ch]
    minmax(cx, 115.75, g, top_tick=False)
    minmax(cx, 139.56, tr)
    minmax(cx, 165.82, 0 if False else (119, 120, 121, 122)[w_])
    minmax(cx, 190.84, (135, 136, 137, 138)[w_])
    word((84, 86, 87, 89)[w_], "GAIN")
    word((106, 107, 108, 109)[w_], "TREBLE")
    j = (119, 120, 121, 122)[w_]
    x0 = WORDS[j]["b"][0]
    word(j, "MID", [x0 + 6.38, 174.91, x0 + 11.05, 177.20])
    j = (135, 136, 137, 138)[w_]
    x0 = WORDS[j]["b"][0]
    word(j, "BASS", [x0 + 5.40, 199.89, x0 + 11.98, 202.21])
    j = (151, 154, 155, 156)[w_]
    x0 = WORDS[j]["b"][0]
    minmax(x0 + 10.61, 218.1, j, False, ("LOW", "HI"), ((x0, x0 + 3.73), (x0 + 17.94, x0 + 19.58)))
    word(j, "FILTER", [x0 + 6.71, 229.88, x0 + 14.75, 232.18])
    frame_no((83, 85, 88, 90)[w_], ch)
    frame_no((186, 187, 188, 189)[w_], ch)
    sign((161, 162, 163, 164)[w_], "headphones", color=RED, on=f"m.ch{ch}_pfl")
    for j, t_ in zip(((167, 168, 169), (170, 171, 172), (173, 174, 175), (176, 177, 178))[w_], ("PC", "MIC2", "LINE")):
        word(j, t_)
for i, t_, cx in ((7, "BOOTH", 317.99), (11, "MASTER", 443.95)):
    minmax(cx, 36.24, i, False, ("MIN", "MAX"), ((cx - 10.33, cx - 6.94), (cx + 6.9, cx + 11.33)), top_tick=False)
word(7, "BOOTH", [313.83, 47.95, 322.04, 50.31])
word(11, "MASTER", [438.84, 47.95, 449.33, 50.30])
for j in (
    list(range(199, 207))
    + list(range(209, 213))
    + list(range(214, 218))
    + list(range(226, 230))
    + list(range(238, 242))
    + list(range(245, 249))
    + list(range(253, 257))
    + list(range(263, 267))
    + list(range(270, 274))
    + list(range(275, 279))
):
    bar(wbox(j))
bar([359.75, 341.8, 360.27, 364.2], "FLAT")
bar(wbox(288))
bar([401.95, 341.8, 402.47, 364.2], "FLAT")
P.brand(wbox(286), "TOPD", "maker mark")


# --- front and rear wall: the boxes are x, z of the drawn letters
def wtext(dw, src, face, text, box, **kw):
    q = dw.box(box[0] - 0.12, box[1] - 0.12, box[2] + 0.12, box[3] + 0.12)
    P.text(text, [q.x0, q.y0, q.x1, q.y1], src, face=face, color=WHITE, **kw)


def wicon(dw, src, face, what, box, **kw):
    L = [
        simplify(q["pts"], 0.03)
        for q in dw.inside(box[0] - 0.12, box[1] - 0.12, box[2] + 0.12, box[3] + 0.12)
        if q.get("fill") == "#231f20" and q.get("pts")
    ]
    P.print(
        "printed_icon",
        list(box),
        src,
        face=face,
        icon=what,
        outlines=[[[round(a, 2), round(b, 2)] for a, b in q] for q in L],
        color=WHITE,
        **kw,
    )


def wframe(dw, src, face, digit, x0, z0, **kw):
    """a figure in a rounded 4.0 mm frame"""
    P.print(
        "printed_frame",
        [round(x0 + 0.14, 2), round(z0 + 0.14, 2), round(x0 + 3.87, 2), round(z0 + 3.86, 2)],
        src,
        face=face,
        line_mm=0.28,
        corner_r=0.6,
        color=WHITE,
    )
    g = [q for q in dw.inside(x0 + 0.5, z0 + 0.5, x0 + 3.5, z0 + 3.5) if q.get("fill") == "#231f20"]
    P.text(
        digit,
        [min(q["x0"] for q in g), min(q["y0"] for q in g), max(q["x1"] for q in g), max(q["y1"] for q in g)],
        src,
        face=face,
        color=WHITE,
    )


FT = lambda t_, *b, **k: wtext(F, "FRD", "front", t_, b, **k)
RT = lambda t_, *b, **k: wtext(R, "RRD", "rear", t_, b, **k)
FT("MIC1 INPUT", 90.27, 43.42, 104.05, 45.51)
for t_, x0, x1 in (
    ("GAIN", 122.54, 127.77),
    ("BASS", 147.29, 153.15),
    ("TREBLE", 171.06, 179.35),
    ("MIC1", 199.38, 205.07),
    ("BLEND", 573.75, 580.86),
    ("SPLIT CUE", 588.97, 600.60),
    ("VOLUME", 607.58, 616.99),
):
    FT(t_, x0, 38.94, x1, 41.04)
FT("XFADER CONTOUR", 370.63, 37.89, 391.33, 39.98)
for x0, x1, x2, x3, cx in (
    (117.36, 122.00, 128.19, 133.78, 125.16),
    (142.22, 146.89, 153.08, 158.64, 150.05),
    (167.26, 172.01, 178.20, 183.68, 175.17),
    (604.39, 609.30, 615.18, 620.81, 612.30),
):
    for lo, hi, t_, a in ((x0, x1, "MIN", 0), (x2, x3, "MAX", 1)):
        g = [q for q in F.inside(lo - 0.1, 21.1, hi + 0.1, 24.1) if q.get("fill") == "#231f20" and q.get("pts")]
        tick = max(g, key=lambda q: q["h"])
        P.print(
            "printed_icon",
            [tick["x0"], tick["y0"], tick["x1"], tick["y1"]],
            "FRD",
            face="front",
            icon="end tick",
            outlines=[[[round(u, 2), round(v, 2)] for u, v in simplify(tick["pts"], 0.03)]],
            color=WHITE,
        )
        g = [q for q in g if q is not tick]
        P.text(
            t_,
            [min(q["x0"] for q in g), min(q["y0"] for q in g), max(q["x1"] for q in g), max(q["y1"] for q in g)],
            "FRD",
            face="front",
            color=WHITE,
        )
for x0, x1, t_ in ((569.50, 574.40, "CUE"), (580.22, 585.39, "PGM")):
    g = [q for q in F.inside(x0 - 0.1, 21.5, x1 + 0.1, 24.5) if q.get("fill") == "#231f20" and q.get("pts")]
    tick = max(g, key=lambda q: q["h"])
    P.print(
        "printed_icon",
        [tick["x0"], tick["y0"], tick["x1"], tick["y1"]],
        "FRD",
        face="front",
        icon="end tick",
        outlines=[[[round(u, 2), round(v, 2)] for u, v in simplify(tick["pts"], 0.03)]],
        color=WHITE,
    )
    g = [q for q in g if q is not tick]
    P.text(
        t_,
        [min(q["x0"] for q in g), min(q["y0"] for q in g), max(q["x1"] for q in g), max(q["y1"] for q in g)],
        "FRD",
        face="front",
        color=WHITE,
    )
wicon(F, "FRD", "front", "middle tick", (576.93, 35.79, 577.64, 38.22))
for x in (150.05, 175.17):
    P.print("printed_line", None, "FRONT", face="front", points=[[x, 36.6], [x, 37.9]], line_mm=0.7, color=WHITE)
FT("OFF", 196.88, 33.38, 200.70, 35.47)
FT("ON", 204.32, 33.38, 207.25, 35.47)
FT("OFF", 589.40, 33.92, 593.22, 36.02)
FT("ON", 596.85, 33.92, 599.78, 36.02)
for ch, x0, a0, o0, b0 in (
    ("3", 328.88, 325.90, 328.98, 334.51),
    ("1", 356.42, 353.44, 356.52, 362.05),
    ("2", 401.49, 398.50, 401.59, 407.12),
    ("4", 429.02, 426.04, 429.13, 434.66),
):
    wframe(F, "FRD", "front", ch, x0, 36.50)
    FT("A", a0, 33.06, a0 + 1.5, 35.10)
    FT("OFF", o0, 33.03, o0 + 3.88, 35.13)
    FT("B", b0, 33.06, b0 + 1.26, 35.10)
wicon(F, "FRD", "front", "end tick and slow crossfader curve", (371.57, 21.75, 378.05, 24.36))
wicon(F, "FRD", "front", "end tick and sharp crossfader curve", (383.87, 21.75, 390.41, 24.36))
wicon(F, "FRD", "front", "headphones", (648.46, 33.87, 653.81, 38.87))
P.brand([216.2, 25.2, 237.3, 34.3], "FRD", "product mark", face="front")
P.brand([521.2, 26.0, 555.7, 35.1], "FRD", "partner mark", face="front")
P.brand([347.9, 55.5, 414.1, 66.5], "FRD", "maker mark", face="front")
RT("POWER", 81.45, 37.84, 89.56, 39.94)
RT("AC IN 100V-240V", 114.14, 42.26, 134.69, 44.35)
RT("50-60Hz 125W", 115.45, 39.08, 133.34, 41.18)
wicon(R, "RRD", "rear", "earth sign", (149.15, 11.93, 154.50, 17.84))
wicon(R, "RRD", "rear", "earth sign", (636.02, 17.05, 641.38, 22.96))
RT("BOOTH", 165.00, 44.01, 172.37, 46.10)
RT("MASTER", 178.96, 44.01, 188.29, 46.10)
RT("LEFT", 202.16, 15.03, 207.17, 17.07)
RT("RIGHT", 228.34, 15.00, 235.07, 17.09)
for x in (160.15, 191.01, 508.15, 562.23, 593.09):
    RT("L", x, 35.06, x + 1.01, 37.10)
    RT("R", x + 0.04, 21.18, x + 1.37, 23.22)
P.text("L", [539.35, 35.06, 540.37, 37.10], "REAR", face="rear", color=WHITE)
P.text("R", [539.4, 21.18, 540.73, 23.22], "REAR", face="rear", color=WHITE)  # printed on the real unit, missing in the drawing
g = [q for q in R.inside(192.8, 43.4, 243.8, 46.2) if q.get("fill") == "#231f20"]
lin = [q for q in g if q["w"] > 8]
let = [q for q in g if q["w"] <= 3]
P.text(
    "BALANCED OUTPUT",
    [min(q["x0"] for q in let), min(q["y0"] for q in let), max(q["x1"] for q in let), max(q["y1"] for q in let)],
    "RRD",
    face="rear",
    color=WHITE,
)
for q in lin:
    P.print(
        "printed_icon",
        [q["x0"], q["y0"], q["x1"], q["y1"]],
        "RRD",
        face="rear",
        icon="bracket line",
        outlines=[[[round(a, 2), round(b, 2)] for a, b in simplify(q["pts"], 0.03)]],
        color=WHITE,
    )
for ch, x0 in (("3", 514.67), ("1", 529.69), ("2", 568.77), ("4", 583.79)):
    wframe(R, "RRD", "rear", ch, x0, 44.04)
for a, b in ((534.0, 545.6), (556.9, 568.4)):
    for q in R.inside(a, 44.0, b, 47.0):
        if q.get("fill") == "#231f20" and q["w"] > 8:
            P.print(
                "printed_icon",
                [q["x0"], q["y0"], q["x1"], q["y1"]],
                "RRD",
                face="rear",
                icon="bracket line",
                outlines=[[[round(u, 2), round(v, 2)] for u, v in simplify(q["pts"], 0.03)]],
                color=WHITE,
            )
for x0, p0 in ((543.11, 541.81), (555.12, 553.83)):
    RT("LINE", x0, 41.58, x0 + 4.18, 43.36)
    RT("PHONO", p0, 29.11, p0 + 6.75, 30.95)
RT("USB", 492.38, 44.01, 496.86, 46.10)
RT("MIC2 INPUT", 600.48, 44.01, 614.11, 46.10)
RT("MOTOR TORQUE", 621.42, 43.89, 639.15, 46.10)
RT("HIGH", 622.94, 41.10, 628.26, 43.19)
RT("LOW", 632.62, 41.09, 637.50, 43.19)
RT("PHONO", 626.43, 28.48, 634.14, 30.58)
RT("GND", 628.05, 25.66, 632.58, 27.75)
P.print(
    "printed_arc",
    [82.0, 24.27, 89.1, 31.37],
    "REAR",
    face="rear",
    centre=[85.55, 27.82],
    r_outer=3.55,
    arcs=[dict(a0=32, a1=328, w0=0.75, w1=0.75)],
    color="#1a1a1b",
    on="b.power",
)
P.print("printed_line", [85.05, 27.9, 86.05, 32.6], "REAR", face="rear", line_mm=1.0, color="#1a1a1b", on="b.power")
P.brand([347.6, 55.3, 414.6, 66.8], "REAR", "maker mark", face="rear")
P.brand([154.1, 55.1, 230.6, 66.8], "PEND", "raised lettering of the maker", face="left")

# ==== spare part pictures, checks, words ============================================================================================
SPARES = {
    "PT11106163": "cap_fader",
    "TWMT1104419601": ["vinyl", "vinyl_label", "adapter_45", "adapter_hub", "spindle"],
    "PT1110612401": "cap_pitch",
    "PT0710621101": "knob_time",
    "OTFSR5K": "touch_strip",
    "TWPT11106504": "knob_fx",
    "TWPC13C02101": "lever_cross",
    "PT0710620801": "knob_scroll",
    "PT11106530": "knob_scroll",
    "TWPT1110649801": "knob_filter",
    "TWPT11106502": "knob_eq",
    "TWPT1110649802": "knob_level",
    "NM1105102": "slipmat",
    "PT1110631615": "key_pfl",
    "RU111069102": "key_mode",
    "MT110446905": "platter",
    "RU1330701": "foot",
    "RU111068303": "key_fx",
    "PT1110631603": ["key_dot", "key_panel"],
    "RU111063001": "key_browse",
    "SWSSR-23F14-11K": ["toggle_input", "switch_assign"],
    "RU111069401": "key_tap",
    "RU111061505": "key_play",
    "RU111061502": "key_play",
    "PT1110628407": "key_fxab",
    "RU111061701": "key_bend",
    "MT113006001": "lever_cross",
    "RU1110687": "pad",
    "RU111061504": "key_cue",
    "RU111061501": "key_cue",
    "PT11106479": "fx_lens",
    "MT1130012602": "cover_mixer",
    "SC0305FIBI": "screw_case",
    "PT11106151": "power_key",
    "PT1110613001": "lever_bleep",
    "SW8216-B2C01": "power_key",
    "SWSKV-23D21": "switch_mic",
    "VRS50304524": "lever_channel",
    "VRS10310013": "lever_pitch",
}
KEEP = ("MT113006001", "SW8216-B2C01", "SWSKV-23D21", "VRS50304524", "VRS10310013", "TWPC13C02101")
for q in json.load(open(P.raw + "/sources.json")):
    t_ = q.get("shows") or ""
    if t_.startswith("spare ") and ":" in t_ and t_[6:].split(":")[0] in SPARES and q.get("page"):
        num_ = t_[6:].split(":")[0]
        for part_ in [SPARES[num_]] if isinstance(SPARES[num_], str) else SPARES[num_]:
            P.parts[part_]["references"].append(
                dict(
                    source="spare part",
                    url=q["url"],
                    found_on=q["page"],
                    shows=f"spare part {num_}: " + t_.split(":", 1)[1].strip(),
                )
            )
        for part_ in [SPARES[num_]] if isinstance(SPARES[num_], str) else SPARES[num_]:
            have_ = [n_ for n_ in (P.parts[part_]["maker_part_no"] or "").split(", ") if n_]
            if num_ not in KEEP and not any(num_ in n_ for n_ in have_):
                P.parts[part_]["maker_part_no"] = ", ".join(have_ + [num_])
P.check("width, end cheek to end cheek, against 30 in (sets the scale)", Wf, 762, "SPEC", 0.1)
P.check("overall depth, pointer of the front knobs to the end of the ground post", 383.0 + 13.6 - (2.27 - 11.1), 405, "SPEC", 0.3)
P.check("overall height, desk to the tip of the spindle", Hf + 34.96 * K3, 107, "SPEC", 0.6)
P.check("distance of the two mains inlet screws against IEC C14", 143.7 - 103.2, 40, "IEC", 1.5)
P.check("platter from the front drawing of the NS7III against this top drawing", 2 * 98.42 * K3, 197.61, "N3F", 0.3)
P.check("pitch scale of the NS7III drawing brought to this scale against this drawing", 99.5 * K3, 297.95 - 198.25, "TOPD", 0.4)
P.gaps = [
    "No bottom picture: the underside was looked for in shops, reviews and used listings and not found for this unit: labels, vents and screws below are not described; the feet are placed from the front and rear picture, their rows in depth within 7 mm.",
    "The right end wall was not found on a picture; it is built as the mirror image of the left one.",
    "The heights of keys, pads, faders, FX, TIME and scroll knobs, lever and platter come from the front and rear drawing of the NS7III, which has the same keys, knobs and platter (part numbers of one accessory kit cover all three NS7).",
    "The side outline of the GAIN/TREBLE/MID/BASS, FILTER, BOOTH and MASTER knobs is not drawn anywhere; their heights come from pictures.",
    "Thickness of the sheets of the top plates and depth of the slots in the platter are estimates.",
    "The laptop stand with its two brackets on the rear is an accessory and is left out.",
    "The drawing of the user guide differs from the real unit in small prints: XLR pins, MIC2, the plus and minus signs of the TIME knobs and the letters L and R beside input 1; the real unit is followed.",
]
P.brief = dict(
    summary="Four-channel, four-deck-layer controller with two motorized 7 inch platters: matt charcoal deck plates, gloss black mixer plate, satin silver end cheeks and a bent silver bottom tray, light grey and black rubber keys that glow red, sixteen RGB pads.",
    start_from="The three folded top plates with their openings (top drawing), then the silver end cheeks and the tray (front drawing).",
    watch=[
        "The unit narrows downward in 45 degree steps: end cheek arm, slope, step, slope, belly.",
        "Keys FX, SHIFT, pad mode and PARAMETER are light grey, all other keys black.",
        "The mixer plate is gloss, the deck plates are matt.",
        "The platter rim is a cone with 52 slots; the vinyl covers its top.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport. With MOTOR on, the platter turns at 33 1/3 or 45 rpm and the vinyl follows; hold it to scratch.",
    "START TIME and STOP TIME: how fast the platter starts and stops.",
    "Keys 1 to 4: choose the deck layer of a side.",
    "CUES, AUTO/ROLL, LOOP, SAMPLER, SLICER choose what the eight pads do; PARAMETER moves its settings.",
    "STRIP SEARCH: slide a finger to move through the track.",
    "BLEEP plays backward while held, REVERSE until it is put back.",
    "FX 1 to 3 and BEAT: turn or touch the knob, press the key below it.",
    "The silver caps of TREBLE, MID, BASS and FILTER react to touch.",
    "FILTER ROLL: filter knob with a loop roll.",
    "Headphones: BLEND mixes cue and program, SPLIT CUE puts them on two sides.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
