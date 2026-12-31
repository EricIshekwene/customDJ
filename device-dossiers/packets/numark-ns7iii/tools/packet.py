"""Numark NS7III packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Order: sources, body, helpers, control pieces, platter, case pieces, front and rear pieces, display bar, places, printing, spares, checks.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit

ID = "numark-ns7iii"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos, rad = math.sin, math.cos, math.radians

# ---- sources -------------------------------------------------------------------------------------------------------------
M, Q = "manual/NS7IIIUserGuide-v1.1.pdf", "manual/NS7III-Quickstart-Guide-v1.1.pdf"
P.source(
    "TOPD",
    M,
    page=6,
    title="User guide p.6: top view drawing (left deck and mixer whole, right deck cut off at x 514)",
    tag="drw",
    tol=0.2,
    note="the page is pressed 0.2 % in one direction; corrected on 180 drawn circles",
)
P.source("FRD", M, page=21, title="User guide p.21: front view drawing", tag="drw", tol=0.2)
P.source("RRD", M, page=22, title="User guide p.22: rear view drawing with the display bar", tag="drw", tol=0.2)
P.source("M119", M, page=119, title="User guide p.119: specifications")
P.source("M3", M, page=3, title="User guide p.3: how the platter goes together")
P.source("M4", M, page=4, title="User guide p.4: how the display bar is put on the two brackets")
P.source("M7", M, page=7, title="User guide p.7: general and mixer controls")
P.source("M8", M, page=8, title="User guide p.8: playback and cue controls")
P.source("M9", M, page=9, title="User guide p.9: pads and pad mode keys")
P.source("M12", M, page=12, title="User guide p.12: track and pitch controls")
P.source("M13", M, page=13, title="User guide p.13: BPM meter and browse keys")
P.source("M14", M, page=14, title="User guide p.14: effect controls")
P.source("M15", M, page=15, title="User guide p.15: what the three screens can show")
P.source("M23", M, page=23, title="User guide p.23: rear panel list, second part")
for k, f, t in (
    (
        "SANG",
        "sera_numark-ns7-mk3-top-down-angle-xl.jpg",
        "Serato hardware page, real unit from the front left and above, 1800 px",
    ),
    ("WANG", "numark_NS7_III_angle_web_1200x750.jpg", "Maker picture, the same view with pads and lamps lit, 1200 px"),
    ("FLAT", "sera_numark-ns7-mk3-top-down-flat-xl.jpg", "Serato hardware page, straight from above, 1800 px (render)"),
    (
        "ORTHO",
        "numark_NS7III_ortho_10x8_media2_Capacitive_touch.jpg",
        "Maker picture, mixer straight from above, 2161 px (render)",
    ),
    ("DISPO", "numark_NS7III_ortho_10x8_media2_Display.jpg", "Maker picture, display bar straight on, 1945 px (render)"),
    (
        "HERO",
        "sera_numark-ns7-mk3-hero-shot-xl.jpg",
        "Serato hardware page, unit from above and slightly from the front, 1800 px (render)",
    ),
    ("RIGHTA", "numark_NS7III_angle_1200x750_web.png", "Maker picture from the front right and above, 1200 px (render)"),
    ("FRONTA", "numark_NS7III-Front_angle_.jpg", "Maker picture from the front, 1200 px (render)"),
    ("PLAT", "numark_NS7III_Platter_shot.jpg", "Maker picture, right platter close up, 934 px (render)"),
    ("CASE", "numark_NS7III_case.jpg", "Maker picture, unit in a flight case from the left"),
    ("DET1", "numark_NS7III_detail1.jpg", "Maker close-up of a real unit: right deck, display behind"),
    ("DET2", "numark_NS7III_detail2.png", "Maker close-up of a real unit: pads, mode keys, platter rim"),
    ("DET3", "numark_NS7III_detail3.png", "Maker close-up of a real unit: display bar from the right end, FX knobs, mixer"),
    ("VDJB", "virtualdj_back.png", "VirtualDJ manual, rear sockets of the NS7III"),
    ("VDJF", "virtualdj_front.png", "VirtualDJ manual, front wall of the NS7III"),
    ("N2RCA", "numark_NS7II_RCA_weblg.jpg", "NS7II close-up: rear sockets of the left half, bracket"),
    ("N2HOT", "numark_NS7_hotcues_weblg.jpg", "NS7II close-up straight from above: hot cue keys, meters, screws, 5.37 px per mm"),
    ("N2PAD", "numark_NS7_padsangle_weblg.jpg", "NS7II close-up: pads, mode keys, pitch fader"),
    ("N2MIX", "numark_NS7II_mixerdetail_weblg.jpg", "NS7II close-up: channel fader caps and slots"),
    ("N2KNOB", "numark_NS7II_knobs_weblg.jpg", "NS7II close-up: mixer knobs, toggles, headphone keys"),
    ("N2XF", "numark_NS7II_crossfader_weblg.jpg", "NS7II close-up: crossfader cap from the side"),
    ("N2EQ", "numark_NS7_eqandfx_weblg.jpg", "NS7II close-up: mixer knobs, FX knobs with lamp rings"),
    ("N2PLAT", "numark_NS7II_platter_weblg.jpg", "NS7II close-up: platter rim, vinyl, adapter and spindle"),
    ("N2DET", "numark_NS7-II_Detail2_WebLG.jpg", "NS7II close-up from the front: platter from the side, fader caps"),
    ("N2FRONT", "sera_numark-ns7-mk2-front-xl.jpg", "NS7II straight from the front, 1800 px, 2.1 px per mm"),
    ("N2REAR", "sera_numark-ns7-mk2-reverse-xl.jpg", "NS7II straight from behind, 1800 px, 2.1 px per mm"),
    ("N2FLAT", "sera_numark-ns7-mk2-top-down-flat-xl.jpg", "NS7II straight from above, 1800 px, lamps off"),
    ("N2BLEEP", "numark_300x240_Bleep.jpg", "NS7II close-up: BLEEP/REVERSE lever"),
    ("N2TIME", "numark_300x240_StartStop.jpg", "NS7II close-up: START TIME and STOP TIME knobs"),
    ("N2PITCH", "numark_300x240_PitchFader.jpg", "NS7II close-up: pitch fader cap and lamps"),
    ("N2BEND", "numark_300x240_PitchBend.jpg", "NS7II close-up: pitch bend keys"),
    ("N2BROWSE", "numark_300x240_SongNavControls.jpg", "NS7II close-up: scroll knob and browse keys"),
    ("N2MFX", "numark_300x240_MasterFX.jpg", "NS7II close-up: MASTER FX keys"),
    ("N2BPM", "numark_300x240_BPM2.jpg", "NS7II close-up: BPM meter"),
    ("N2FILT", "numark_300x240_Filter.jpg", "NS7II close-up: FILTER knob"),
    ("N2ROLL", "numark_300x240_FilterRoll.jpg", "NS7II close-up: FILTER ROLL key"),
    ("DISPF", "numark_NS7II_Display_Ortho_1200x750.jpg", "NS7II Display (the same bar as an accessory), straight on"),
    ("DISPR", "numark_NS7II_Display_rear_1200x750.jpg", "NS7II Display (the same bar as an accessory), straight from behind"),
    ("DISPA", "numark_NS7II_Display_angle_gray_1200x750.jpg", "NS7II Display on a greyed NS7II, from the front left"),
    ("DASHA", "numark_dashboard_angle_3000x1875_web.jpg", "Numark Dashboard (the same bar on a stand), angle, 3000 px"),
    ("DASHL", "numark_dashboard_side_left_3000x1875_web.jpg", "Numark Dashboard (the same bar on a stand), end outline, 3000 px"),
    ("DASHR", "numark_dashboard_rear_3000x1875_web.jpg", "Numark Dashboard (the same bar on a stand), rear at an angle, 3000 px"),
    (
        "DASHO",
        "numark_dashboard_rear_ortho_3000x1875_web.jpg",
        "Numark Dashboard (the same bar on a stand), rear straight on, 3000 px",
    ),
    (
        "DASH2",
        "numark_dashboard_detail2_3000x1875_web.jpg",
        "Numark Dashboard (the same bar), right screen and view key, 3000 px",
    ),
    (
        "DASH3",
        "numark_dashboard_detail3_3000x1875_web.jpg",
        "Numark Dashboard (the same bar), joints between the glass panels, 3000 px",
    ),
    ("B6875", "bonedo_numark_ns7_III_IMG_6875.jpg", "Test report of bonedo.de, real unit: back of the display bar straight on"),
    (
        "B6876",
        "bonedo_numark_ns7_III_IMG_6876.jpg",
        "Test report of bonedo.de, real unit: whole unit from above, display bar and platters taken off",
    ),
    ("B6877", "bonedo_numark_ns7_III_IMG_6877.jpg", "Test report of bonedo.de, real unit: platter without vinyl from above"),
    ("B6879", "bonedo_numark_ns7_III_IMG_6879.jpg", "Test report of bonedo.de, real unit: motor well at an angle"),
    (
        "B6882",
        "bonedo_numark_ns7_III_IMG_6882.jpg",
        "Test report of bonedo.de, real unit: whole unit from above with the display bar",
    ),
    (
        "B6884",
        "bonedo_numark_ns7_III_IMG_6884.jpg",
        "Test report of bonedo.de, real unit: underside, display bar and its bracket arms",
    ),
    (
        "B6914",
        "bonedo_numark_ns7_III_IMG_6914.jpg",
        "Test report of bonedo.de, real unit: left deck and left end of the display bar",
    ),
    ("B6927", "bonedo_numark_ns7_III_IMG_6927.jpg", "Test report of bonedo.de, real unit: left end of the display bar"),
    (
        "B6932",
        "bonedo_numark_ns7_III_IMG_6932.jpg",
        "Test report of bonedo.de, real unit: left screen and lip of the display bar",
    ),
    ("B6941", "bonedo_numark_ns7_III_IMG_6941.jpg", "Test report of bonedo.de, real unit: front wall, left third, and pads"),
    ("B6942", "bonedo_numark_ns7_III_IMG_6942.jpg", "Test report of bonedo.de, real unit: front wall, middle third"),
    ("B6943", "bonedo_numark_ns7_III_IMG_6943.jpg", "Test report of bonedo.de, real unit: front wall, right third"),
    ("B6944", "bonedo_numark_ns7_III_IMG_6944.jpg", "Test report of bonedo.de, real unit: rear wall, left third"),
    ("B6945", "bonedo_numark_ns7_III_IMG_6945.jpg", "Test report of bonedo.de, real unit: rear wall, right third"),
    ("DDTH", "digitaldjtips_NS7III-hero.jpg", "Digital DJ Tips, unit from above and slightly from the front, 1206 px (render)"),
    ("PLATSP", "bigcommerce_platter-4__95461.1544686538.webp", "spare part shop: platter of the NS7II"),
    ("MOTSP", "bigcommerce_motor-assy-2__04014.1544686537.jpg", "spare part shop: motor of the NS7II with its disc"),
    ("FANSP", "bigcommerce_dc-fan-40x40x20mm-12v-400mm-2__72077.1544683812.jpg", "spare part shop: DC fan 40 x 40 x 20 mm"),
    ("MIXSP", "bigcommerce_panel-mixer-printing-2__44646.1544686539.jpg", "spare part shop: printed mixer plate of the NS7II"),
):
    P.source(k, f, title=t)
P.source(
    "NS7IIDISP",
    url="https://www.numark.com/product/ns7ii-display",
    title="Maker page of the NS7II Display: 21 x 2.36 x 4.75 in, 1.70 lb, adapter 12 V 2 A pin positive",
    kind="page",
)
P.source(
    "NS7IIPAGE",
    url="https://www.numark.com/product/ns7ii",
    title="Maker page of the NS7II, the same case without the bar",
    kind="page",
)
T, F, R = P.drawing("work/top.json", "TOPD"), P.drawing("work/front.json", "FRD"), P.drawing("work/rear.json", "RRD")

# ---- small helpers -------------------------------------------------------------------------------------------------------
d = lambda v, how=None, tol=0.2: drw(v, "TOPD", how, tol)  # read on the top drawing
f = lambda v, how=None, tol=0.2: drw(v, "FRD", how, tol)  # read on the front drawing
r = lambda v, how=None, tol=0.2: drw(v, "RRD", how, tol)  # read on the rear drawing


def S(x, y, w, h=None, dr=T, limit=0.6):
    """the drawn shape that lies nearest to this place and size: every place below is taken from it, not from the hint"""
    h = w if h is None else h
    q = min(dr.F.values(), key=lambda q: abs(q["x"] - x) + abs(q["y"] - y) + abs(q["w"] - w) + abs(q["h"] - h))
    off = abs(q["x"] - x) + abs(q["y"] - y) + abs(q["w"] - w) + abs(q["h"] - h)
    if off > limit:
        raise SystemExit(f'no drawn shape at {x}, {y}, {w} x {h}; the nearest is {q["id"]}, {off:.2f} mm away')
    return dr[q["id"]]


def rr(w, dd, rr_=0.5, n=4, x=0.0, y=0.0):
    """a rounded rectangle as a list of points"""
    q = max(0.01, min(rr_, w / 2 - 0.01, dd / 2 - 0.01))
    L = []
    for cx, cy, a in (
        (w / 2 - q, dd / 2 - q, 0),
        (-w / 2 + q, dd / 2 - q, 90),
        (-w / 2 + q, -dd / 2 + q, 180),
        (w / 2 - q, -dd / 2 + q, 270),
    ):
        L += [
            [round(x + cx + q * cos(rad(a + 90 * i / n)), 3), round(y + cy + q * sin(rad(a + 90 * i / n)), 3)]
            for i in range(n + 1)
        ]
    return L


circle = lambda dia, n=48, x=0.0, y=0.0: [
    [round(x + dia / 2 * cos(2 * math.pi * i / n), 3), round(y + dia / 2 * sin(2 * math.pi * i / n), 3)] for i in range(n)
]
flip = lambda L: [[-x, y] for x, y in L]
polar = lambda R_, a: [
    round(R_ * sin(rad(a)), 3),
    round(-R_ * cos(rad(a)), 3),
]  # a counts from the rear edge, clockwise seen from above
W = pub(755, "M119", "29.7 in", 1.3)
D = d(379.60, "case edge to case edge")
H = f(71.94, "top face above the desk")
FOOT = f(4.79, "underside of the case above the desk")
Wf, Df, Hf = float(W), float(D), float(H)
mx = lambda x: Wf - x  # the right deck stands mirrored
MIRROR = "mirror of the left deck; the manual drawing is cut off at x 514, checked on the straight-on picture"
RIM = f(72.64, "upper edge of the case pan above the desk")
CUT = {"left": [], "mixer": [], "right": []}  # every opening of the three top plates, filled while pieces are placed
FCUT, RCUT = [], []  # the same for the lower front and rear panels: x, z, outline


def cut(x, y, outline):
    side = "left" if x < 289 else "right" if x > 466 else "mixer"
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
WHITE, RED, DIM = "#e6e6e6", "#e0262d", "#cfd0d2"
DECK, MIXC, KNOBC, KEYC, GREY = "#17181a", "#17181a", "#0d0d0e", "#131315", "#b9babb"
N2 = "Numark NS7II"

# ---- body ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Numark",
    model="NS7III",
    maker="inMusic / Numark",
    category="controller",
    decks=4,
    mixer_channels=4,
    motorized_platters=2,
    screens=3,
    year_released=2015,
    status="discontinued",
    naming='Show as "in the style of a motorized 4-channel DJ controller with a display bar"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.5, "the end walls and the front panel meet in a plain edge", 0.4),
    published=dict(
        width_mm=pub(755, "M119", "29.7 in; without display bar parts sticking out: the bar is narrower than the case"),
        depth_mm=pub(
            463,
            "M119",
            '18.2 in "fully assembled": front edge of the case to the rear wall of the display bar, front knobs not counted',
        ),
        height_mm=pub(121, "M119", "4.8 in: desk to the rear top edge of the display bar"),
        weight_kg=pub(14.3, "M119", "31.6 lb"),
    ),
    measured=dict(
        case_pan_edge_above_desk_mm=RIM,
        body_bottom_above_desk_mm=FOOT,
        underside_middle_above_desk_mm=f(17.24, "the case is raised between x 290.6 and 464.1"),
        underside_ends_above_desk_mm=f(29.45, "and again at both ends, outside x 46 and 709"),
        spindle_top_above_desk_mm=f(106.9, "round tip of the spindle"),
        display_top_above_desk_mm=photo(121.92, "B6882+B6914", "rear top edge of the display bar in use", 0.8),
        depth_with_display_mm=photo(462.3, "B6882+DASHL", "case front edge to the rear wall of the display bar", 2),
        depth_with_front_knobs_mm=photo(475.9, "B6882+FRD", "front knobs reach y 393.2", 2),
        end_wall_bottom_mm=f(52.73, "the end wall is straight from here up; below it the sheet runs inwards at 45 degrees"),
    ),
    feet=dict(
        count=8,
        dia_mm=24.9,
        centres_mm=[[x, y] for x in (115.1, 246.0, 509.0, 639.9) for y in (33.0, 337.0)],
        note="four across, two rows, seen on a photograph of the underside",
    ),
    engine=dict(
        body_color="#121213",
        face_color=MIXC,
        top_color=DECK,
        legend_color=WHITE,
        legend_dim_color=DIM,
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[1.2, 287.6], finish="fine matt black", color=DECK),
        dict(id="mixer", x=[290.3, 464.7], finish="fine matt black", color=MIXC),
        dict(id="deck_right", x=[467.4, 753.8], finish="fine matt black", color=DECK),
    ],
    seams=[dict(x=288.95), dict(x=466.05)],
)
P.materials = [
    dict(part="deck plates", material="sheet metal, folded", finish="fine matt powder coat", color=DECK, src="DET2"),
    dict(
        part="mixer plate",
        material="sheet metal, folded",
        finish="fine matt powder coat, the same as the decks (maker renders show gloss)",
        color=MIXC,
        src="B6876",
    ),
    dict(part="case pan", material="sheet metal, one bent piece", finish="fine matt black", color="#121213", src="FRONTA"),
    dict(
        part="lower front and rear panel",
        material="sheet metal",
        finish="fine matt black, the same as the decks",
        color=MIXC,
        src="B6943",
    ),
    dict(
        part="platter",
        material="aluminium",
        finish="spun, circular hairlines, polished lower edge",
        color="#c9cacc",
        src="N2PLAT",
    ),
    dict(part="keys", material="silicone rubber with a printed or clear symbol", finish="matt", color=KEYC, src="N2HOT"),
    dict(
        part="knobs",
        material="plastic with a soft matt coat",
        finish="matt black, spun silver or black cap",
        color=KNOBC,
        src="N2KNOB",
    ),
    dict(part="display front", material="three glossy black acrylic panels", finish="mirror gloss", color="#08080a", src="DASH2"),
]
P.specs = dict(
    power="100-240 V AC 50/60 Hz, 125 W, IEC inlet",
    display_power="12 V DC 2 A from the DC OUT of the case, pin positive",
    screens="three colour LCD, 95 x 55 mm visible",
    platters="two motorized 7 inch platters with real vinyl",
    pads="16, velocity sensitive, RGB",
    pitch_range="8, 16, 50 percent",
    weight_kg=14.3,
    software="Serato DJ",
)
P.io = [
    dict(panel="front", what="MIC1 in, combo XLR / 6.35 mm", count=1),
    dict(panel="front", what="headphones, 6.35 mm and 3.5 mm jack", count=2),
    dict(panel="rear", what="MIC2 in, combo XLR / 6.35 mm", count=1),
    dict(panel="rear", what="LINE/PHONO and LINE in, RCA pair", count=4),
    dict(panel="rear", what="MASTER out balanced, XLR male", count=2),
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="BOOTH out, RCA pair", count=1),
    dict(panel="rear", what="USB type B (to the display unit)", count=1),
    dict(panel="rear", what="DC OUT 12 V 2 A (to the display unit)", count=1),
    dict(panel="rear", what="phono ground post", count=1),
    dict(panel="rear", what="IEC C14 mains inlet and power key", count=1),
    dict(panel="display rear", what='DC IN, USB A "NS7", USB A "USB IN", USB B "TO PC", power key', count=1),
]

# ---- frames of the keys --------------------------------------------------------------------------------------------------
FRAMES = {}


def frame(id, name, cutw, cutd, w, dd, ow, od, refs, rc=0.55, rf=0.41, extra=()):
    """a separate plastic ring that sits in the cut-out of the plate, 0.14 mm proud"""
    FRAMES[id] = rr(float(cutw), float(cutd), float(rc))
    P.part(
        id,
        name,
        "bezel",
        dict(w=w, d=dd, h=HIDDEN + 0.14, corner_r=d(rf)),
        dims=dict(
            opening_w=cutw,
            opening_d=cutd,
            opening_corner_r=d(rc),
            inner_w=ow,
            inner_d=od,
            proud=f(0.14, "step beside the keys", 0.08),
            edge_round=f(0.14, None, 0.08),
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
        finish="fine matt, the same black as the deck",
        refs=refs,
        build=[
            "Rounded ring, upper outer edge rounded 0.14 mm.",
            "Drop it into the cut-out of the plate: 0.3 mm dark gap all round.",
        ],
        unknown=["depth below the plate"],
        detail=list(extra),
    )


def frame_round(id, name, cutdia, dia, inner, refs, extra=()):
    FRAMES[id] = circle(float(cutdia))
    P.part(
        id,
        name,
        "bezel",
        dict(dia=dia, h=HIDDEN + 0.14),
        dims=dict(
            opening_dia=cutdia, inner_dia=inner, proud=f(0.14, "step beside the keys", 0.08), edge_round=f(0.14, None, 0.08)
        ),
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
        finish="fine matt, the same black as the deck",
        refs=refs,
        build=[
            "Turn the ring, upper outer edge rounded 0.14 mm.",
            "Drop it into the round cut-out of the plate: 0.3 mm dark gap all round.",
        ],
        unknown=["depth below the plate"],
        detail=list(extra),
    )


frame(
    "frame_key",
    "Key frame, small (FX, HOT CUE, PARAMETER, PITCH BEND)",
    d(19.93),
    d(11.96),
    d(19.33),
    d(11.36),
    d(16.85),
    d(8.88),
    [
        ("TOPD", "four nested outlines round each key"),
        ("N2HOT", "frame, gap and key straight from above"),
        ("DET1", "frames of the HOT CUE keys"),
    ],
)
frame(
    "frame_mode",
    "Key frame, pad mode keys",
    d(23.91),
    d(11.96),
    d(23.31),
    d(11.36),
    d(20.75),
    d(8.79),
    [("TOPD", "nested outlines"), ("DET2", "five frames close up"), ("N2PLAT", "two frames at the platter")],
)
frame(
    "frame_sync",
    "Key frame, SYNC",
    d(33.87),
    d(11.96),
    d(33.27),
    d(11.36),
    d(30.80),
    d(8.88),
    [("TOPD", "nested outlines"), ("DET1", "SYNC key in its frame")],
)
frame(
    "frame_transport",
    "Key frame, CUE and PLAY",
    d(34.00),
    d(27.02),
    d(33.41),
    d(26.43),
    d(30.80),
    d(23.82),
    [("TOPD", "nested outlines"), ("DET1", "CUE key in its frame"), ("DET2", "CUE key at the left")],
)
frame_round(
    "frame_tap",
    "Key frame, TAP and touch key",
    d(15.64),
    d(15.0),
    d(12.96),
    [("TOPD", "nested circles"), ("N2BLEEP", "TAP key in its ring"), ("N2ROLL", "touch key in its ring")],
)
frame_round(
    "frame_small",
    "Key frame, ADJUST and SLIP",
    d(11.66),
    d(11.03),
    d(8.78),
    [("TOPD", "nested circles"), ("N2BLEEP", "two small round keys in their rings")],
)
frame_round(
    "frame_dot",
    "Key frame, SLIP MODE and RANGE",
    d(11.66),
    d(10.88),
    d(8.63),
    [("TOPD", "nested circles"), ("N2BLEEP", "SLIP MODE key in its ring")],
)
frame_round(
    "frame_shift",
    "Key frame, SHIFT",
    d(23.31),
    d(22.60),
    d(20.43),
    [("TOPD", "nested circles"), ("DET1", "SHIFT key in its ring"), ("SANG", "both SHIFT keys")],
)
LAYER = {
    "a": ("C318", "C319", "C320", "C316", "C317"),
    "b": ("C313", "C314", "C315", "C311", "C312"),
}  # cut-out, frame, opening, key, top
poly = lambda i, eps=0.05: [
    [round(a, 2), round(b, 2)] for a, b in simplify([[p[0] - float(T[i].x), p[1] - float(T[i].y)] for p in T[i].pts], eps)
]
for s, n in (("a", "point to the right"), ("b", "point to the left")):
    c0, c1, c2, c3, c4 = (T[i] for i in LAYER[s])
    FRAMES["frame_layer_" + s] = poly(LAYER[s][0])
    P.part(
        "frame_layer_" + s,
        f"Key frame, deck layer key, {n}",
        "bezel",
        dict(w=c1.w, d=c1.h, h=HIDDEN + 0.14),
        dims=dict(opening_w=c0.w, opening_d=c0.h, inner_w=c2.w, inner_d=c2.h, proud=f(0.14, None, 0.08)),
        profile=dict(
            kind="solids",
            base="its lowest point, 2.0 mm below the top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            opening_in_plate=dict(xy=poly(LAYER[s][0])),
            solids=[dict(xy=poly(LAYER[s][1]), holes=[poly(LAYER[s][2])], h=2.14)],
        ),
        look=dict(type="bezel"),
        material="plastic",
        colour=DECK,
        finish="fine matt, the same black as the deck",
        refs=[
            ("TOPD", "five nested outlines, one side follows the platter"),
            ("DET2", "frame round the key 4"),
            ("DET1", "frame round the key 2"),
        ],
        build=[
            "Pull the outline up 2.14 mm, cut the inner outline through.",
            "Round the upper outer edge 0.14 mm.",
            "The long side bows in to follow the platter ring.",
        ],
        unknown=["depth below the plate"],
    )

# ---- keys ----------------------------------------------------------------------------------------------------------------
KH = f(1.80, "top of the FX, HOT CUE, mode, SYNC, CUE and PLAY keys above the top face", 0.15)
RUB = "silicone rubber, black, clear symbol lit from below"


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
    dims = dict(top_w=topw, top_d=topd, edge_run=f(round(e, 2), "from the side to the flat top", 0.1))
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
            src="FRD",
            tol=0.2,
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
        light=dict(colour=light, where="only the symbol glows; off, the symbol is dark grey, hardly seen") if light else None,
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
    where="only the symbol glows; off, it is dark grey",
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
            edge_run=f(round(e, 2), None, 0.1),
            **(dict(opening_dia=own_hole) if own_hole else dict(frame_opening_dia=hole)),
            **(dict(dome=f(dome, "the top is domed", 0.1)) if dome else {}),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="FRD",
            tol=0.2,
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


SMALL = dict(w=d(15.94), dd=d(7.97), h=KH, topw=d(14.95), topd=d(6.97), hole=(d(16.85), d(8.88)))
key(
    "key_fx",
    "FX 1, FX 2, FX 3 and BEAT key",
    **SMALL,
    refs=[
        ("TOPD", "four keys under the lamp rings"),
        ("FRD", "height"),
        ("SANG", "red letters on black keys"),
        ("DET3", "keys from the rear right"),
    ],
    detail=["Letters FX 1, FX 2, FX 3, BEAT stand in the rubber and glow red."],
)
key(
    "key_hotcue",
    "HOT CUE key 1 to 5",
    **SMALL,
    refs=[("TOPD", "five keys in a column"), ("N2HOT", "five keys straight from above"), ("DET1", "keys at an angle")],
    detail=["Figures 1 to 5 glow red."],
)
key(
    "key_bend",
    "PITCH BEND key",
    **SMALL,
    refs=[("TOPD", "two keys at the front corner"), ("N2BEND", "pair close up"), ("SANG", "both pairs")],
    detail=["Minus on the left key, plus on the right key, red."],
)
key(
    "key_param",
    "PARAMETER key",
    **SMALL,
    colour=GREY,
    light="#d8262c",
    material="silicone rubber, light grey, printed symbol",
    refs=[("TOPD", "two keys beside the pads"), ("N2PAD", "grey keys with arrows"), ("SANG", "grey keys on both decks")],
    detail=["Light grey rubber, arrow to the right on the rear key, arrow to the left on the front key."],
)
key(
    "key_mode",
    "Pad mode key",
    d(19.93),
    d(7.97),
    KH,
    d(18.93),
    d(6.98),
    (d(20.75), d(8.79)),
    colour=GREY,
    light="#d8262c",
    material="silicone rubber, light grey, printed letters lit from below",
    number="RU111069102 (NS7II list)",
    refs=[("TOPD", "five keys above the pads"), ("DET2", "five grey keys close up"), ("N2PLAT", "side of the keys")],
    detail=[
        "Light grey rubber on the real unit; letters CUES, AUTO/ROLL, LOOP, SAMPLER, SLICER.",
        "Maker renders show black keys with CUE, ROLL, LOOP, SAMPLE, PAD FX in colour: a later graphic, not on the photographed units or in the manual.",
    ],
)
key(
    "key_sync",
    "SYNC key",
    d(29.89),
    d(7.97),
    KH,
    d(28.89),
    d(6.97),
    (d(30.80), d(8.88)),
    refs=[("TOPD", "key above CUE"), ("DET1", "red SYNC on black"), ("SANG", "both SYNC keys")],
    detail=["Red letters SYNC."],
)
key(
    "key_cue",
    "CUE key",
    d(29.89),
    d(22.91),
    KH,
    d(28.89),
    d(21.92),
    (d(30.80), d(23.82)),
    refs=[("TOPD", "large key"), ("DET1", "key close up"), ("DET2", "key at the left edge")],
    detail=["Red letters CUE."],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    d(29.89),
    d(22.92),
    KH,
    d(28.89),
    d(21.92),
    (d(30.80), d(23.82)),
    light="#f2f2f2",
    refs=[("TOPD", "large key at the front"), ("DET1", "key at the left edge"), ("SANG", "both keys lit white")],
    detail=["White symbol: triangle and two bars."],
)
for s, i, n in (
    ("a", "key_layer_a", "Deck layer key, point to the right (3 on the left deck, 2 on the right deck)"),
    ("b", "key_layer_b", "Deck layer key, point to the left (1 on the left deck, 4 on the right deck)"),
):
    c2, c3, c4 = (T[q] for q in LAYER[s][2:])
    P.part(
        i,
        n,
        "button",
        dict(w=c3.w, d=c3.h, h=KH),
        look=dict(
            type="button", style="rubber unlit pentagon", cap_color=KEYC, light=RED, hole=dict(w=plain(c2.w), d=plain(c2.h))
        ),
        dims=dict(top_w=c4.w, top_d=c4.h, edge_run=f(0.5, None, 0.1), frame_opening_w=c2.w, frame_opening_d=c2.h),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[
                dict(xy=poly(LAYER[s][3]), h=round(BELOW + 1.3, 2), at=[0, 0, -BELOW]),
                dict(
                    xy=[
                        [round((a[0] + b[0]) / 2, 2), round((a[1] + b[1]) / 2, 2)]
                        for a, b in ((p, [p[0] * 0.958, p[1] * 0.958]) for p in poly(LAYER[s][3]))
                    ],
                    h=0.35,
                    at=[0, 0, 1.3],
                ),
                dict(xy=poly(LAYER[s][4]), h=0.15, at=[0, 0, 1.65]),
            ],
        ),
        material=RUB,
        colour=KEYC,
        finish="matt",
        light=dict(colour=RED, where="the figure and its square glow; the deck in use lights blue white, the other one red"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber dome under the key", 0.4)),
        refs=[
            ("TOPD", "pentagon that follows the platter"),
            ("DET2", "key 4 close up"),
            ("DET1", "key 2 close up"),
            ("N2HOT", "key 2 straight from above"),
        ],
        build=["Pull the pentagon up, step the upper edge in 0.5 mm and round it.", "Print the square with the figure on top."],
        detail=["One long side bows in with the platter ring."],
    )
rkey(
    "key_tap",
    "TAP key",
    d(11.76),
    f(1.96, "middle of the domed top", 0.15),
    d(10.82),
    d(12.96),
    [("TOPD", "round key"), ("RRD", "domed top, z 72.6 to 73.9"), ("N2BLEEP", "key close up")],
    dome=0.17,
    detail=["Red letters TAP."],
)
rkey(
    "key_touch",
    "TOUCH key (left deck), FILTER ROLL key (right deck)",
    d(11.69),
    f(1.96, "as the TAP key", 0.15),
    d(10.82),
    d(12.96),
    [("TOPD", "round key with a hand"), ("N2ROLL", "right deck key close up"), ("SANG", "both keys")],
    dome=0.17,
    detail=["Left deck: hand with a T. Right deck: FX and a hand. Red."],
)
rkey(
    "key_adjust",
    "Beat grid ADJUST and SLIP key",
    d(7.99),
    KH,
    d(6.99),
    d(8.78),
    [("TOPD", "two round keys with a dot"), ("N2BLEEP", "keys close up"), ("SANG", "keys on the right deck")],
    detail=["A round lens 2.99 mm wide in the middle glows red."],
    where="a 3 mm dot in the middle glows; off, it is dull red",
)
rkey(
    "key_slipmode",
    "SLIP MODE and RANGE key",
    d(7.97),
    KH,
    d(6.98),
    d(8.63),
    [("TOPD", "two round keys with a dot"), ("N2BLEEP", "SLIP MODE key close up"), ("SANG", "keys on the right deck")],
    detail=["A round lens 2.99 mm wide in the middle glows red."],
    where="a 3 mm dot in the middle glows; off, it is dull red",
)
rkey(
    "key_shift",
    "SHIFT key",
    d(19.23),
    KH,
    d(18.23),
    d(20.43),
    [("TOPD", "large round key"), ("DET1", "key close up"), ("SANG", "both keys, red ring and word")],
    detail=["Red ring 12.8 mm wide and the word SHIFT inside it."],
    where="ring and word glow red",
)
key(
    "key_browse",
    "Browse key (BACK, FWD, CRATES, PREPARE, FILES, LOAD A, LOAD PREPARE, LOAD B)",
    d(15.94),
    d(7.97),
    f(1.79, None, 0.15),
    d(14.94),
    d(6.97),
    (d(16.94), d(8.97)),
    own_hole=(d(16.94), d(8.97)),
    refs=[("TOPD", "eight keys"), ("N2BROWSE", "keys close up"), ("ORTHO", "keys straight from above")],
    detail=["No frame: the key stands straight in the plate.", "Red letters."],
)
rkey(
    "key_panel",
    "PANEL / VIEW key",
    d(7.97),
    f(1.53, "small mixer keys", 0.2),
    d(6.97),
    d(8.87),
    [("TOPD", "round key"), ("N2BROWSE", "key at the left edge"), ("ORTHO", "key straight from above")],
    own_hole=d(8.87),
    detail=["No frame. Red dot of light in the middle."],
    where="the middle glows red",
)
rkey(
    "key_fxab",
    "FX assign key A or B (channels and MASTER FX)",
    d(8.16),
    f(1.53, "small mixer keys", 0.2),
    d(6.99),
    d(8.97),
    [("TOPD", "ten round keys"), ("N2MFX", "pair close up"), ("N2EQ", "pairs above the GAIN knobs")],
    own_hole=d(8.97),
    detail=["No frame. Red letter A or B."],
)
rkey(
    "key_pfl",
    "Headphone cue key",
    d(7.97),
    f(1.53, "small mixer keys", 0.2),
    d(6.97),
    d(8.87),
    [("TOPD", "four round keys with a headphone"), ("N2KNOB", "keys close up"), ("ORTHO", "keys straight from above")],
    own_hole=d(8.87),
    detail=["No frame. Red headphone symbol 3.85 x 3.71 mm."],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=d(27.99), d=d(28.0), h=f(2.99, "flat top of the pads", 0.15), corner_r=d(0.6)),
    look=dict(type="performance_pad", style="pad_rgb", cap_color="#19191b"),
    dims=dict(
        opening_w=est(28.6, "0.3 mm of play all round; the drawing shows no gap", 0.4),
        opening_d=est(28.6, "0.3 mm of play all round; the drawing shows no gap", 0.4),
        light_body_h=f(1.0, "edge between the light body and the dark top", 0.3),
        side_top_w=f(27.41, "at 2.0 mm", 0.2),
        top_w=d(25.42),
        top_d=d(25.42),
        top_edge_r=f(1.0, None, 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(inset=[[0, -BELOW], [0, 1.0]], w=27.99, d=28.0, r=0.6, colour="#4a6af0", glow=0.6),
            dict(
                inset=[[0.12, 1.0], [0.29, 2.0], [0.45, 2.5], [0.8, 2.85], [1.28, 2.99]], w=27.99, d=28.0, r=0.6, colour="#19191b"
            ),
        ],
    ),
    material="two rubbers in one mould: clear body, dark top",
    colour="#19191b top, clear body",
    finish="matt, fine grain",
    light=dict(colour="#4a6af0", where="only the clear lower edge glows, any colour (RGB); off, it is milky grey"),
    motion=dict(kind="press, velocity sensitive", axis="z", travel_mm=est(1.0, "force sensor under the pad", 0.5)),
    refs=[("DET2", "pads close up, coloured lower edge"), ("TOPD", "plan"), ("N2PAD", "pads from the side")],
    build=[
        "Clear body up to 1.0 mm, dark top above it.",
        "Lean the dark sides in 0.3 mm, round the top edge 1 mm.",
        "Emission only on the clear body.",
    ],
    detail=["The dark top hides the light, so a bright line shows only at the foot of the pad."],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
KNOBH = dict(
    eq=est(16.3, "first guess, set by the height sweep below", 1.0),
    level=est(16.8, "first guess, set by the height sweep below", 1.0),
    filter=est(16.8, "first guess, set by the height sweep below", 1.0),
)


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
    dict(dia=f(10.0, "body above the skirt"), skirt_dia=f(11.96, "foot"), h=f(17.17, "flat top")),
    look=dict(type="encoder", style="fluted lit_ring", cap_color="#c6c8ca", body_color=KNOBC, ribs=11, light=RED),
    dims=dict(
        skirt_top_dia=f(11.80, "at 2.96 mm"),
        body_foot_dia=f(10.0, "at 5.16 mm"),
        body_top_dia=f(9.40, "at 16.4 mm"),
        top_dia=f(7.86, "inside the chamfer"),
        cap_dia=d(7.0, "spun disc"),
        flute_count=d(11, "grooves counted", 0),
        flute_w=d(1.45, "at the top"),
        flute_depth=d(0.32, "at the top", 0.15),
        first_flute_deg=d(19.3, "from the rear edge, clockwise", 2),
        ring_hole_dia=d(13.67),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(rz=[[0, -BELOW], [5.98, -BELOW], [5.98, 0], [5.90, 2.96], [5.0, 5.16], [4.70, 16.4], [3.93, 17.17], [0, 17.17]])
        ]
        + flutes(A11, 5.3, 17.6, 4.70, 0.32, 1.45)
        + [dict(cyl=[7.0, 0.12], at=[0, 0, 17.13], colour="#c6c8ca", metal=True, bevel=0.05)],
    ),
    material=SOFT + ", spun disc on top",
    colour=f"{KNOBC} body, #c6c8ca cap",
    finish="matt black, silver spun cap, no pointer",
    motion=dict(kind="rotate without end, touch sensitive", axis="z", range_deg=None),
    maker_part="TWPT15106169 (BEAT, NS7III list)",
    refs=[
        ("FRD", "whole side outline"),
        ("TOPD", "eleven grooves"),
        ("N2EQ", "four knobs with lamp rings"),
        ("DET3", "row of knobs from the rear right"),
    ],
    build=["Revolve the outline.", "Cut 11 grooves that fade out toward the foot.", "Lay the spun silver disc on top."],
    detail=["The silver cap is what the finger touches in Touch Mode.", "No pointer: the lamp ring shows the value."],
)
A10 = [round(360 / 11 * k, 2) for k in range(1, 11)]
P.part(
    "knob_time",
    "START TIME, STOP TIME and front knob",
    "knob",
    dict(dia=f(9.9, "body above the skirt"), skirt_dia=f(12.0, "foot"), h=f(14.71, "flat top")),
    look=dict(type="knob", style="fluted pointer", cap_color=KNOBC, body_color=KNOBC, ribs=11),
    dims=dict(
        skirt_h=f(2.46),
        body_foot_dia=f(10.2, "at 4.66 mm"),
        body_top_dia=f(9.5, "at 14.16 mm"),
        top_dia=f(8.4, "inside the chamfer"),
        top_dish_dia=d(6.7),
        pointer_w=d(0.75),
        pointer_reach=d(6.2, "from the axis, at the foot"),
        pointer_rises_above_cap=f(0.40),
        flute_count=d(10, "grooves counted, the pointer takes the place of the eleventh", 0),
        flute_w=d(1.4, "at the top"),
        flute_depth=d(0.3, None, 0.15),
    ),
    profile=dict(
        kind="solids",
        base="top face, or the front panel",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(
                rz=[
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
        ]
        + flutes(A10, 4.8, 15.1, 4.75, 0.3, 1.4)
        + [pointer(15.11, 0.75, [[4.35, 15.11], [4.95, 14.55], [5.32, 4.66], [6.2, 2.5]])],
    ),
    material=SOFT,
    colour=f"{KNOBC} body, #f0f0f0 pointer",
    finish="matt black, white pointer",
    maker_part="PT0710621101 (NS7II list)",
    motion=TURN(),
    refs=[
        ("FRD", "side outline"),
        ("TOPD", "plan with grooves and pointer"),
        ("N2TIME", "both knobs close up"),
        ("DET1", "both knobs of the right deck"),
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
    dict(dia=d(11.4, "body above the skirt"), skirt_dia=d(13.37), h=he),
    look=dict(type="knob", style="fluted pointer", cap_color="#c6c8ca", body_color=KNOBC, ribs=13),
    dims=dict(
        opening_dia=d(14.94),
        top_dia=d(8.78, "inside the chamfer"),
        cap_dia=d(7.84, "spun disc"),
        cap_inner_dia=d(7.64),
        pointer_w=d(1.0),
        pointer_reach=d(7.0, "from the axis, at the foot"),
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
        solids=[dict(rz=[[0, -BELOW], [6.68, -BELOW], [6.68, 1.6], [5.72, 3.9], [5.2, round(z - 0.75, 2)], [4.39, z], [0, z]])]
        + flutes(A12, 4.1, z + 0.4, 5.2, 0.5, 1.4)
        + [
            dict(cyl=[7.84, 0.12], at=[0, 0, round(z - 0.04, 2)], colour="#c6c8ca", metal=True, bevel=0.05),
            pointer(z + 0.35, 1.0, [[4.5, z + 0.35], [5.4, z - 0.3], [5.95, 3.9], [7.0, 1.7]]),
        ],
    ),
    material=SOFT + ", spun disc on top",
    colour=f"{KNOBC} body, #c6c8ca cap, #f0f0f0 pointer",
    finish="matt black, silver spun cap, white pointer",
    maker_part="TWPT11106502 (NS7II list)",
    motion=TURN(),
    refs=[
        ("TOPD", "plan with grooves, cap and pointer"),
        ("N2KNOB", "rows of knobs close up"),
        ("N2EQ", "knobs from the right"),
        ("ORTHO", "knobs straight from above"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 12 grooves at 27.7 degree steps, none at the pointer.",
        "Spun silver disc on top; white rib from the middle over the edge and down to the foot.",
    ],
    detail=["The silver cap is touch sensitive (TREBLE, MID, BASS)."],
    unknown=["the side outline is not drawn in the manual: heights come from angled pictures"],
)
for i, name, col, num, refs in (
    (
        "knob_level",
        "BOOTH and MASTER knob",
        "#3b3c3e",
        "TWPT1110649802 (NS7II list)",
        [
            ("TOPD", "plan with lobes and pointer"),
            ("N2BROWSE", "BOOTH knob at the edge"),
            ("ORTHO", "both knobs straight from above"),
            ("DET3", "knob from behind"),
        ],
    ),
    (
        "knob_filter",
        "Channel FILTER knob",
        "#c6c8ca",
        "TWPT1110649801 (NS7II list)",
        [
            ("TOPD", "plan with lobes and pointer"),
            ("N2FILT", "knob close up"),
            ("N2KNOB", "four knobs in a row"),
            ("DET1", "knobs behind the platter"),
        ],
    ),
):
    hk = KNOBH[i[5:]]
    z = float(hk)
    P.part(
        i,
        name,
        "knob",
        dict(dia=d(17.3, "body with its lobes"), skirt_dia=d(17.91), h=hk),
        look=dict(type="knob", style="fluted pointer", cap_color=col, body_color=KNOBC, ribs=11),
        dims=dict(
            opening_dia=d(19.63),
            top_dia=d(15.03, "inside the chamfer"),
            cap_dia=d(13.38, "spun disc"),
            cap_inner_dia=d(12.98),
            pointer_w=d(1.49),
            pointer_len=d(9.95),
            pointer_reach=d(9.1, "from the axis, at the foot"),
            flute_count=d(10, "grooves counted, the pointer takes the place of the eleventh", 0),
            flute_w=d(1.75, "12.2 degrees wide"),
            flute_depth=d(0.4, None, 0.15),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="TOPD",
            tol=0.3,
            solids=[dict(rz=[[0, -BELOW], [8.95, -BELOW], [8.95, 1.0], [8.65, 1.5], [8.2, round(z - 0.8, 2)], [7.52, z], [0, z]])]
            + flutes(A10, 1.5, z + 0.4, 8.2, 0.4, 1.75, grow=0.3)
            + [
                dict(cyl=[13.38, 0.12], at=[0, 0, round(z - 0.04, 2)], colour=col, metal=True, bevel=0.05),
                pointer(z + 0.35, 1.49, [[7.6, z + 0.35], [8.4, z - 0.4], [8.9, 1.5], [9.1, 1.0]]),
            ],
        ),
        material=SOFT + ", spun disc on top",
        colour=f"{KNOBC} body, {col} cap, #f0f0f0 pointer",
        finish="matt black, " + ("dark grey" if col == "#3b3c3e" else "silver") + " spun cap, white pointer",
        maker_part=num,
        motion=TURN(),
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut 10 wide shallow grooves at 32.7 degree steps, none at the pointer.",
            "Spun disc on top; white rib 1.49 mm wide from 1 mm short of the middle over the edge and down to the foot.",
        ],
        unknown=["the side outline is not drawn in the manual: heights come from angled pictures"],
    )
A18 = [round(1.4 + 20 * k, 2) for k in range(18)]
P.part(
    "knob_scroll",
    "Scroll knob (browse encoder)",
    "encoder",
    dict(dia=f(16.4, "body above the skirt"), skirt_dia=f(19.2, "foot"), h=f(18.78, "upper rim")),
    look=dict(type="encoder", style="large fluted", cap_color="#c6c8ca", body_color=KNOBC, ribs=18),
    dims=dict(
        opening_dia=d(20.92),
        skirt_top_dia=f(18.9, "at 3.3 mm"),
        body_foot_dia=f(16.4, "at 5.5 mm"),
        body_top_dia=f(14.6, "at 18.26 mm"),
        top_dia=f(13.1, "inside the chamfer"),
        dish_dia=d(11.97),
        dish_floor_dia=d(10.79),
        dish_depth=est(0.4, "the top is dished, two circles are drawn", 0.3),
        flute_count=d(18, "grooves counted", 0),
        flute_w=d(1.45, "at the top"),
        flute_depth=d(0.6, None, 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(
                rz=[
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
        ]
        + flutes(A18, 5.6, 19.2, 7.3, 0.6, 1.45, grow=0.35)
        + [dict(cyl=[10.7, 0.14], at=[0, 0, 18.34], colour="#c6c8ca", metal=True, bevel=0.05)],
    ),
    material=SOFT + ", spun disc on top",
    colour=f"{KNOBC} body, #c6c8ca cap",
    finish="matt black, silver spun cap in the dished top, no pointer",
    maker_part="PT11106530 (NS7II list)",
    motion=dict(
        kind="rotate without end, and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)
    ),
    refs=[
        ("B6876", "silver cap of a real unit"),
        ("FRD", "side outline behind the crossfader"),
        ("TOPD", "eighteen grooves"),
        ("N2BROWSE", "knob close up"),
        ("DET3", "knob from behind"),
    ],
    build=["Revolve the outline with the dished top.", "Cut 18 grooves at 20 degree steps."],
)

RINGA = [round(-135 + 27 * k, 1) for k in range(11)]
FXR = dict(rise=est(0.0, "the disc looks level with the plate", 0.3))
P.part(
    "fx_ring",
    "Lamp ring disc round an FX knob",
    "ring",
    dict(dia=d(31.48), h=est(1.5, "thin moulded disc, edge not visible", 0.7)),
    look=dict(type="ring", style="fx_led_ring"),
    dims=dict(
        opening_dia=d(32.08),
        hole_dia=d(13.67),
        slot_count=d(11, "slots counted", 0),
        slot_w=d(1.9),
        slot_len=d(4.8),
        slot_radius=d(12.2, "to the middle of a slot"),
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
                xy=circle(31.48, 72),
                holes=[circle(13.67)]
                + [
                    [
                        [
                            round(p[0] * cos(rad(a)) - p[1] * sin(rad(a)) + polar(12.2, a)[0], 3),
                            round(p[0] * sin(rad(a)) + p[1] * cos(rad(a)) + polar(12.2, a)[1], 3),
                        ]
                        for p in rr(1.9, 4.8, 0.45, 3)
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
        ("TOPD", "four discs with eleven slots each"),
        ("N2EQ", "discs close up, slots lit red"),
        ("DET3", "discs at a low angle"),
        ("PLAT", "discs above the platter"),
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
    dict(dia=d(29.2, "outer ends of the slots"), h=est(1.4, "fills the slots, flush with the disc", 0.7)),
    look=dict(type="led", style="fx_led_ring", light=RED),
    dims=dict(
        window_w=d(1.7, "slot less 0.1 mm each side"), window_len=d(4.6, "slot less 0.1 mm each side"), count=d(11, None, 0)
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(xy=rr(1.7, 4.6, 0.4, 3), h=1.4, at=polar(12.2, a) + [0], turn=a, colour=RED, glow=1.0) for a in RINGA]
        + [dict(rz=[[9.7, 0], [14.7, 0], [14.7, 0.3], [9.7, 0.3], [9.7, 0]], colour="#d8dade", alpha=0.6)],
    ),
    material="clear plastic",
    colour="#d8dade clear",
    finish="clear, frosted windows",
    light=dict(colour=RED, where="eleven windows, red; off, they are milky grey"),
    maker_part="PT11106479 (NS7II list)",
    refs=[("TOPD", "eleven slots"), ("N2EQ", "lit slots"), ("SANG", "eight rings lit red")],
    build=["Eleven small windows on a clear ring under the disc, flush with it."],
)

# ---- faders --------------------------------------------------------------------------------------------------------------
CW = f(19.74, "long side of the cap")
CH = f(17.26, "top of the channel fader cap above the top face")
NARROW = [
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
WIDE = [[-9.87, 2.35], [9.87, 2.35], [9.75, 16.7], [9.2, 17.26], [-9.2, 17.26], [-9.75, 16.7]]
P.part(
    "cap_fader",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(cap=dict(w=CW, d=f(8.97, "foot"), h=CH, color="#0f0f10", finish="satin", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader", shape="fin"),
    dims=dict(
        underside_above_panel=f(2.35, "channel fader; 1.70 on the crossfader"),
        top_d=f(2.38, "flat top"),
        shoulder_d=f(6.32, "at 15.5 mm"),
        top_w=f(19.5),
        line_w=d(1.0),
        notch_w=d(2.0),
        notch_len=d(5.1, "at both ends of the top"),
    ),
    profile=dict(
        kind="solids",
        base="top face; the cap floats 2.35 mm above it",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(pts=WIDE, d=9.2, within=dict(pts=NARROW, d=30, turn=90)),
            dict(box=[5.1, 2.0, 1.2], at=[7.4, 0, 16.86], cut=True),
            dict(box=[5.1, 2.0, 1.2], at=[-7.4, 0, 16.86], cut=True),
        ]
        + [dict(box=[4.9, 1.0, 0.35], at=[s * 7.3, 0, 16.83], colour="#f0f0f0") for s in (1, -1)]
        + [
            dict(
                pts=[[s * 9.7, 2.6], [s * 9.95, 2.6], [s * 9.83, 16.8], [s * 9.6, 17.1], [s * 9.5, 17.1]], d=1.0, colour="#f0f0f0"
            )
            for s in (1, -1)
        ],
    ),
    material="plastic",
    colour="#0f0f10 cap, #f0f0f0 lines",
    finish="satin black, white lines",
    maker_part="PT11106163 (NS7II list)",
    motion=dict(kind="slide", travel_mm=d(44.7, "first to last scale line, channel fader")),
    refs=[
        ("FRD", "front outline and, turned on the crossfader, side outline"),
        ("TOPD", "plan"),
        ("N2XF", "cap from the side and the end"),
        ("N2MIX", "caps from above"),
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
    dict(w=f(1.2), d=est(4.0, "usual lever of a slide pot; the slot hides it", 1.5), h=f(9.56, "ends inside the cap, z 81.5")),
    look=dict(type="lever"),
    dims=dict(below_top_face=est(2.0, "goes down into the slot", 1)),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 4.0, 11.56], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("FRD", "thin tongue under each cap"), ("N2MIX", "gap between cap and plate")],
    build=["Flat metal tongue from the slot into the cap."],
)
P.part(
    "lever_cross",
    "Crossfader lever",
    "lever",
    dict(w=est(1.2, "as the channel fader lever", 0.5), d=f(3.9), h=f(8.96, "ends inside the cap, z 80.9")),
    look=dict(type="lever"),
    dims=dict(below_top_face=est(2.0, "goes down into the slot", 1)),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 3.9, 10.96], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("FRD", "tongue under the crossfader cap"), ("N2XF", "cap from the side")],
    build=["Flat metal tongue from the slot into the cap."],
)
SADDLE = [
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
PWIDE = [[-9.97, 1.69], [9.97, 1.69], [9.93, 4.24], [9.84, 9.8], [9.47, 11.65], [-9.47, 11.65], [-9.84, 9.8], [-9.93, 4.24]]
P.part(
    "cap_pitch",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f(19.93),
            d=d(17.33),
            h=f(11.65, "ridge above the top face"),
            color="#0f0f10",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    look=dict(type="pitch_fader", shape="saddle"),
    dims=dict(
        underside_above_panel=f(1.69),
        foot_h=f(1.9, "upright edge at the front and rear"),
        ridge_d=f(2.34, "flat ridge"),
        line_w=d(1.0),
        notch_w=d(1.96),
        line_len=d(4.6, "at both ends of the ridge"),
    ),
    profile=dict(
        kind="solids",
        base="top face; the cap floats 1.7 mm above it",
        c="drw",
        src="RRD",
        tol=0.2,
        solids=[
            dict(pts=PWIDE, d=17.33, within=dict(pts=SADDLE, d=30, turn=90)),
            dict(box=[4.8, 1.96, 0.8], at=[7.5, 0, 11.35], cut=True),
            dict(box=[4.8, 1.96, 0.8], at=[-7.5, 0, 11.35], cut=True),
        ]
        + [dict(box=[4.6, 1.0, 0.3], at=[s * 7.35, 0, 11.32], colour="#f0f0f0") for s in (1, -1)],
    ),
    material="plastic",
    colour="#0f0f10 cap, #f0f0f0 lines",
    finish="satin black, white lines",
    maker_part="PT1110612401 (NS7II list)",
    motion=dict(kind="slide", travel_mm=d(99.5, "first to last scale line")),
    refs=[
        ("RRD", "side outline at both ends of the unit"),
        ("TOPD", "plan"),
        ("N2PITCH", "cap close up"),
        ("PLAT", "cap at the right edge"),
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
    dims=dict(slot_w=d(2.79, "the slot it moves in")),
    profile=dict(kind="solids", base="top face", solids=[dict(box=[1.2, 4.0, 8.0], at=[0, 0, -2.0])]),
    material="steel",
    colour="#9b9da1",
    finish="bare metal",
    refs=[("TOPD", "slot"), ("N2PITCH", "cap and slot")],
    build=["Flat metal tongue from the slot into the cap."],
)
PY0 = T["C236"].y0
PY1 = d(301.2, "as far beyond the last scale line as the other end; the cap hides it in the drawing", 0.8)
P.part(
    "frame_pitch",
    "Pitch fader slot frame",
    "bezel",
    dict(w=d(5.11), d=PY1 - PY0 - 0.67, h=HIDDEN + 0.14, corner_r=d(0.4)),
    dims=dict(opening_w=d(5.78), opening_d=PY1 - PY0, slot_w=d(2.79), slot_len=PY1 - PY0 - 3.0, proud=f(0.14, None, 0.08)),
    profile=dict(
        kind="solids",
        base="its lowest point, 2.0 mm below the top face",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(inset=[[0, 0], [0, 2.0], [0.14, 2.14]], w=5.11, d=round(float(PY1 - PY0) - 0.67, 2), r=0.4),
            dict(box=[2.79, round(float(PY1 - PY0) - 3.0, 2), 4], at=[0, 0, -1], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    refs=[
        ("TOPD", "three nested outlines round the slot"),
        ("N2PITCH", "slot close up"),
        ("FLAT", "whole slot on the right deck"),
    ],
    build=["Long narrow frame with the slot cut through.", "Drop it into the cut-out of the plate."],
    unknown=["front end: the cap covers it in the drawing"],
)

# ---- lamps, meters, strip search ----------------------------------------------------------------------------------------
UP = poly("F3044")
GLOW = lambda c, where: dict(colour=c, where=where)
P.part(
    "lens_arrow",
    "Take over lamp, arrow",
    "lens",
    dict(w=d(6.93, "inside the cut-out"), d=d(6.05, "inside the cut-out"), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="triangle", light=RED),
    dims=dict(opening_w=T["F3044"].w, opening_d=T["F3044"].h, window_w=d(5.0), window_h=d(4.33)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        opening_in_plate=dict(xy=UP),
        solids=[
            dict(xy=[[round(a * 0.91, 2), round(b * 0.90, 2)] for a, b in UP], h=1.1, colour="#1b1011"),
            dict(xy=[[0, -2.7], [2.45, 1.55], [-2.45, 1.55]], h=0.12, at=[0, 0.5, 1.09], colour=RED, glow=1.0),
        ],
    ),
    material="clear red plastic",
    colour="#1b1011 when off",
    finish="gloss",
    light=GLOW(RED, "the inner triangle"),
    refs=[("TOPD", "nested triangles beside the pitch scale"), ("N2PITCH", "arrows and bar"), ("PLAT", "both arrows lit")],
    build=["Small triangular lens, flush with the plate, glowing inner triangle."],
)
P.part(
    "lens_zero",
    "Pitch 0 % lamp",
    "lens",
    dict(w=d(7.4, "inside the cut-out"), d=d(4.1, "inside the cut-out"), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="rect", light="#f4f6ff"),
    dims=dict(opening_w=T["C238"].w, opening_d=T["C238"].h, opening_corner_r=d(0.6), window_w=d(5.0), window_h=d(2.0)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(box=[7.4, 4.1, 1.1], r=0.4, colour="#141416"),
            dict(box=[5.0, 2.0, 0.12], at=[0, 0, 1.09], colour="#f4f6ff", glow=1.0),
        ],
    ),
    material="clear plastic",
    colour="#141416 when off",
    finish="gloss",
    light=GLOW("#f4f6ff", "the inner bar, white"),
    refs=[("TOPD", "nested bars at the middle of the pitch scale"), ("N2PITCH", "bar close up"), ("PLAT", "bar lit white")],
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
        look=dict(type="led_meter", style="gloss window", leds=dict(count=n, pitch=pitch, w=lw, d=ld)),
        dims=dict(
            opening_w=w,
            opening_d=dd,
            window_w=w - 1.11,
            window_d=dd - 1.11,
            proud=f(0.33, "step above the plate", 0.15),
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
        light=GLOW(colours[-1], "rectangular windows; off, they are hardly seen"),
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
    d(4.98),
    d(67.65),
    11,
    1.94,
    4.83,
    5.98,
    "y",
    [
        ("TOPD", "four channel meters and two master meters"),
        ("N2HOT", "three meters straight from above"),
        ("N2KNOB", "meters between the knobs"),
        ("ORTHO", "all six"),
    ],
    LEV,
)
meter(
    "meter_bpm",
    "BPM meter",
    d(67.65),
    d(4.98),
    11,
    4.83,
    1.94,
    5.98,
    "x",
    [("TOPD", "eleven windows"), ("N2BPM", "meter close up"), ("ORTHO", "meter with its white middle lamp")],
    [RED] * 5 + ["#f4f6ff"] + [RED] * 5,
)
P.part(
    "lens_usb",
    "USB lamp",
    "lens",
    dict(w=d(5.08), d=d(2.07), h=est(1.2, "flush with the plate", 0.5)),
    look=dict(type="led", style="rect", light=RED),
    dims=dict(opening_w=d(5.78), opening_d=d(2.69), window_w=d(5.0), window_h=d(2.0)),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(box=[5.08, 2.07, 1.2], r=0.2, colour=RED, glow=0.9)],
    ),
    material="clear plastic",
    colour=RED,
    finish="gloss",
    light=GLOW(RED, "whole lens"),
    refs=[("TOPD", "small window above the word USB"), ("ORTHO", "lamp straight from above")],
    build=["Small lens flush with the plate."],
)
TRD = est(3.5, "first guess, set by the height sweep below", 1.0)
td = float(TRD)
LIP = 0.68
SL = math.degrees(math.atan2(td + LIP, 23.9 - 15.36))
P.part(
    "strip_tray",
    "STRIP SEARCH tray",
    "panel",
    dict(w=d(98.9, "cut-out less the gap"), d=d(23.2, "cut-out less the gap"), h=TRD + LIP + 1.0),
    look=dict(type="panel"),
    dims=dict(
        opening_w=d(99.23),
        opening_d=d(23.51),
        opening_corner_r=d(1.8),
        proud=f(LIP, "step above the plate", 0.15),
        depth_below_top_face=TRD,
        floor_w=d(89.2),
        floor_d=d(10.0),
        rear_slope_run=d(8.54),
        front_slope_run=d(4.06),
        end_slope_run=d(4.6),
        lip_w=d(0.3, "flat edge round the opening", 0.15),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(box=[98.9, 23.2, 1.0], r=1.6)]
        + [
            dict(
                pts=[[s * 49.45, 0], [s * 49.45, td + LIP + 1], [s * 49.16, td + LIP + 1], [s * 44.6, 1.0], [s * 44.6, 0]], d=23.2
            )
            for s in (-1, 1)
        ]
        + [
            dict(pts=[[-11.6, 0], [-11.6, td + LIP + 1], [-11.3, td + LIP + 1], [-2.76, 1.0], [-2.76, 0]], d=98.9, turn=90),
            dict(pts=[[11.6, 0], [11.6, td + LIP + 1], [11.3, td + LIP + 1], [7.24, 1.0], [7.24, 0]], d=98.9, turn=90),
        ],
    ),
    material="plastic",
    colour="#101012",
    finish="satin black",
    refs=[
        ("TOPD", "cut-out, lip, slopes and floor"),
        ("DET1", "tray at an angle, right deck"),
        ("SANG", "both trays"),
        ("N2FLAT", "trays straight from above"),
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
    dict(w=d(89.2), d=d(10.0), h=est(0.2, "thin foil on the floor of the tray", 0.1)),
    look=dict(type="touch_strip", leds=dict(count=15)),
    material="plastic foil over a ribbon sensor",
    colour="#0b0b0c",
    finish="smooth, a little glossy",
    maker_part="OTFSR5K (NS7II list)",
    refs=[("TOPD", "floor of the tray"), ("DET1", "smooth strip in the tray")],
    build=["Thin smooth strip on the floor of the tray."],
    motion=dict(kind="touch, slide a finger", axis="x", travel_mm=d(89.2)),
)
LEDY = 19.37
P.part(
    "strip_lamps",
    "STRIP SEARCH lamp window",
    "lens",
    dict(w=d(94.6, "long side"), d=d(3.9, "measured along the slope", 0.3), h=est(0.35, "thin window on the slope", 0.2)),
    look=dict(type="led", style="row", light=RED),
    dims=dict(short_side_w=d(90.2), led_w=d(4.04), led_d=d(1.56), led_pitch=d(5.98), led_count=d(15, "lamps counted", 0)),
    profile=dict(
        kind="solids",
        base="the rear slope of the tray",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(xy=[[-47.3, -1.95], [47.3, -1.95], [45.1, 1.95], [-45.1, 1.95]], h=0.3, colour="#170b0c")]
        + [dict(box=[4.04, 1.56, 0.06], at=[round(-41.86 + 5.98 * i, 2), 0, 0.29], colour=RED, glow=1.0) for i in range(15)],
    ),
    material="dark clear plastic",
    colour="#170b0c when off",
    finish="gloss",
    light=GLOW(RED, "fifteen bars show the place in the track"),
    refs=[("TOPD", "row of fifteen windows"), ("DET1", "lamps lit up to the needle place"), ("SANG", "both rows lit")],
    build=["Long flat window on the rear slope of the tray, fifteen lamps in it."],
)

# ---- BLEEP / REVERSE lever, input switches ----------------------------------------------------------------------------------
frame(
    "frame_bleep",
    "BLEEP / REVERSE frame",
    d(20.55),
    d(31.01),
    d(19.85),
    d(30.3),
    d(17.5),
    d(26.7),
    [("TOPD", "nested outlines"), ("N2BLEEP", "frame and lever close up"), ("SANG", "right deck")],
    rc=0.55,
    rf=0.4,
)
PV = est(-18.1, "the front and rear face of the drawn lever point to an axis 18 mm below the top face", 2.0)
DR = est(13.9, "the drum meets the front face of the lever 4 to 5 mm below the top face", 1.5)
drum = [[round(13.9 * sin(rad(a)), 2), round(-18.1 + 13.9 * cos(rad(a)), 2)] for a in range(-42, 43, 6)] + [
    [6.0, -14.0],
    [-6.0, -14.0],
]
P.part(
    "lever_bleep",
    "BLEEP / REVERSE lever",
    "lever",
    dict(w=d(15.57, "drum"), d=d(18.8, "visible part of the drum"), h=r(8.96, "front edge of the end face above the top face")),
    look=dict(type="paddle_lever", style="rocker drum"),
    dims=dict(
        paddle_top_w=d(12.0, "between the rounded ends"),
        paddle_w=d(14.9, "foot of the lever"),
        paddle_thickness=d(3.75, "end face, seen from above and from behind", 0.3),
        lean_deg=d(25.4, "the end face drops 1.6 mm over 3.37 mm to the rear", 3),
        drum_r=DR,
        axis_below_top_face=-PV,
        drum_arc_deg=d(85, "the drum shows 18.8 mm", 6),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD",
        tol=0.5,
        solids=[
            dict(pts=drum, d=15.57, turn=90),
            dict(
                pts=[[-14.1, 7.6], [-13.7, 8.2], [-11.2, 9.0], [-10.4, 8.7], [-9.9, 7.9], [-3.4, -5.0], [-8.2, -5.6]],
                d=14.6,
                turn=90,
                within=dict(
                    pts=[[-7.45, -6], [7.45, -6], [7.0, 2.0], [6.7, 7.2], [6.0, 9.2], [-6.0, 9.2], [-6.7, 7.2], [-7.0, 2.0]], d=60
                ),
                round=0.4,
            ),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="matt black",
    maker_part="PT1110613001 (NS7II list)",
    motion=dict(
        kind="tilt to both sides of the middle: BLEEP (rear, springs back) and REVERSE (front, stays)",
        axis="x",
        range_deg=est(40, "usual throw of a three position rocker", 15),
    ),
    refs=[
        ("TOPD", "plan of drum and lever"),
        ("RRD", "lever from behind, 8.96 mm high"),
        ("N2BLEEP", "lever in its frame"),
        ("SANG", "right deck"),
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
    dict(w=d(12.45), d=d(6.48), h=est(1.6, "thin frame let into the plate", 0.8), corner_r=d(3.2)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=d(12.55),
        opening_d=d(6.58),
        opening_corner_r=d(3.28),
        inner_w=d(11.15),
        inner_d=d(5.18),
        floor_below_top_face=est(1.0, "dark floor under the bat", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(xy=rr(12.45, 6.48, 3.2, 8), holes=[rr(11.15, 5.18, 2.55, 8)], h=1.6),
            dict(xy=rr(11.3, 5.3, 2.6, 8), h=0.6, colour="#050505"),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[("TOPD", "two nested outlines"), ("N2KNOB", "four switches close up")],
    build=["Oval frame with an oval well."],
)
P.part(
    "toggle_input",
    "Input switch PC / MIC2 / LINE",
    "switch",
    dict(w=d(4.08), d=d(4.08), h=f(5.44, "end of the bat above the top face")),
    look=dict(type="switch", style="toggle", position=0.5),
    dims=dict(travel=d(6.5, "three places 3.3 mm apart"), bat_dia=d(4.08)),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[dict(rz=[[0, -1.0], [1.6, -1.0], [1.75, 2.0], [2.04, 4.6], [1.75, 5.25], [1.1, 5.44], [0, 5.44]])],
    ),
    material="plastic, light metal look",
    colour="#c9cacc",
    finish="satin silver",
    maker_part="SWSSR-23F14-11K (NS7II list, the switch)",
    motion=dict(kind="slide, three places", axis="x", travel_mm=d(6.5)),
    refs=[("TOPD", "three places drawn"), ("N2KNOB", "silver bats close up"), ("SANG", "four switches")],
    build=["Small round silver bat, a little thicker at its end."],
    standard="slide-switch-3-position",
)

# ---- platter -------------------------------------------------------------------------------------------------------------
AX, AY = S(152.34, 165.88, 206.73).x, S(152.34, 165.88, 206.73).y
P.part(
    "platter_ring",
    "Ring round the platter",
    "bezel",
    dict(dia=d(206.0), h=HIDDEN + 0.14),
    look=dict(type="bezel"),
    dims=dict(
        opening_dia=d(206.73), inner_dia=d(199.49), top_outer_dia=d(205.41), top_inner_dia=d(200.15), proud=f(0.14, None, 0.08)
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, 2.0 mm below the top face",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=[[99.75, 0], [103.0, 0], [103.0, 1.9], [102.7, 2.14], [100.08, 2.14], [99.75, 1.85], [99.75, 0]])],
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black, mirrors the slots of the platter",
    refs=[
        ("TOPD", "five circles outside the platter"),
        ("N2PLAT", "black gloss ring close up"),
        ("PLAT", "ring with reflections"),
    ],
    build=["Flat ring 3.25 mm wide, edges rounded, in the round cut-out of the deck plate."],
    unknown=["depth below the plate"],
)
CO = [[98.42, 0.4], [98.42, 0.9], [97.4, 1.8], [87.15, 14.58]]  # the cone of the rim: radius, height above the top face
nx, nz = 12.78 / math.hypot(12.78, 10.25), 10.25 / math.hypot(12.78, 10.25)
SLOTS = [round(360 / 52 * k, 3) for k in range(52)]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=d(196.85), h=f(14.58, "top above the top face")),
    look=dict(type="platter", style="platter", platter_color="#c9cacc"),
    dims=dict(
        cone_foot_dia=f(194.8, "at 1.8 mm"),
        cone_top_dia=d(174.3),
        slot_count=d(52, "slots counted", 0),
        slot_pitch_deg=d(6.923, "360 / 52", 0.02),
        first_slot_deg=d(0, "a slot points straight to the rear", 0.5),
        slot_w=d(2.0),
        slot_from_h=f(2.56),
        slot_to_h=f(12.56),
        slot_radius=d(92.8, "middle of the slot seen from above"),
        slot_depth=est(3.0, "dark inside, depth not visible", 1.5),
        underside_above_top_face=est(0.4, "dark gap under the rim", 0.4),
        finger_hole_dia=photo(20, "B6877", "two round holes to lift the platter", 2),
        finger_hole_radius=photo(64, "B6877", "middle of the holes from the axis", 3),
        plate_thick=est(4.2, "the inside is not visible", 2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(rz=[[3.3, 10.4], [83.0, 10.4], [92.0, 0.4]] + CO + [[3.3, 14.58], [3.3, 10.4]]),
            dict(rz=[[24, 4.3], [44, 4.3], [44, 10.6], [24, 10.6], [24, 4.3]]),
        ]
        + [dict(cyl=[20.0, 30], at=[0, s * 64, -2], cut=True) for s in (1, -1)]
        + [
            dict(
                box=[2.0, 12.8, 6.0],
                r=0.98,
                at=polar(92.78 - 3 * nx, a) + [round(7.56 - 3 * nz, 3)],
                axis=[round(nx * sin(rad(a)), 5), round(-nx * cos(rad(a)), 5), round(nz, 5)],
                cut=True,
            )
            for a in SLOTS
        ],
    ),
    material="aluminium, turned and slotted",
    colour="#c9cacc",
    finish="spun aluminium with circular hairlines, bright edges",
    maker_part="MT110446905 (NS7II list)",
    motion=dict(kind="rotate, motorized 33 1/3 and 45 rpm", axis="z", range_deg=None),
    refs=[
        ("FRD", "side outline with every slot"),
        ("TOPD", "52 slots"),
        ("N2PLAT", "rim and slots close up"),
        ("DET2", "rim close up"),
        ("B6877", "platter without vinyl: silver rim, black field, two holes"),
    ],
    build=[
        "Turn the cone.",
        "Cut 52 rounded slots, 2 mm wide, 3 mm deep, at right angles to the cone.",
        "Black inside the slots.",
        "Two finger holes 20 mm wide go through; the top inside the rim is covered by the grooved black field.",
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
    dict(dia=f(164.4), h=f(0.49)),
    look=dict(type="platter", style="slipmat"),
    material="felt",
    colour="#2a2a2b",
    finish="matt charcoal felt with a silver print, wholly covered by the vinyl",
    maker_part="NM1105102 (NS7II list)",
    refs=[
        ("FRD", "thin line between platter and vinyl"),
        ("M3", "how the platter goes together"),
        ("N2PLAT", "dark gap under the vinyl"),
    ],
    build=["Thin felt disc on the platter."],
)
P.part(
    "vinyl",
    "Control vinyl, 7 inch",
    "platter",
    dict(dia=f(173.4), h=f(1.99)),
    look=dict(type="platter", style="vinyl", cap_color="#0c0c0d"),
    dims=dict(
        edge_r=f(0.8),
        label_dia=d(79.57),
        track_from_dia=photo(173, "FLAT", "grooves run to the edge", 2),
        step_dia=photo(117, "PLAT", "the grooves end here, inside it the surface is smooth with four fine lines", 3),
        lines_dia=photo(115, "PLAT", "four fine circles between 98 and 115", 4),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, 15.37 mm above the top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[dict(rz=[[0, 0], [86.0, 0], [86.5, 0.25], [86.7, 0.8], [86.7, 1.2], [86.5, 1.75], [86.0, 1.99], [0, 1.99]])],
    ),
    material="pressed vinyl",
    colour="#0c0c0d",
    finish="gloss with fine circular grooves, one bright wedge of light on each side",
    maker_part="TWMT1104419601 (kit, NS7 I II III)",
    motion=dict(kind="turns with the platter, slips under the hand", axis="z", range_deg=None),
    refs=[("FRD", "side outline"), ("PLAT", "grooves and smooth inner zone"), ("DET1", "vinyl on the right deck")],
    build=[
        "Disc 2 mm thick with a rounded edge.",
        "Fine circular grooves outside 117 mm (bump), smooth inside, four fine lines.",
        "Label in the middle.",
    ],
)
P.part(
    "vinyl_label",
    "Vinyl label",
    "label",
    dict(dia=d(79.57), h=est(0.08, "printed paper pressed into the vinyl", 0.05)),
    look=dict(type="label"),
    material="printed paper",
    colour="#3a3a3c",
    finish="matt dark grey",
    refs=[
        ("TOPD", "circle round the adapter"),
        ("DET1", "grey label with a white strip"),
        ("DET2", "white strip with the product mark"),
    ],
    build=[
        "Thin grey disc.",
        "White strip from the adapter to the edge, about 10 mm wide, at the right: leave the product mark on it blank.",
    ],
)
SW = {}
A0 = lambda ids: sum(([[p[0] - 152.35, p[1] - 165.84] for p in T[i].pts] for i in ids), [])
raw195 = A0(["F195"])
raw192 = A0(["F192"])
j1 = min(range(len(raw195)), key=lambda i: math.hypot(raw195[i][0] - 5.33, raw195[i][1] + 4.74))
j2 = min(range(len(raw195)), key=lambda i: math.hypot(raw195[i][0] + 0.72, raw195[i][1] + 6.94))
hole_a = raw195[: j1 + 1]
hole_b = raw195[j2:]
hole_b = hole_b[: min(range(len(hole_b)), key=lambda i: math.hypot(hole_b[i][0] + 6.71, hole_b[i][1] + 1.92)) + 1]
near_ = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
hole_c = raw192[:]
for i in ("F196", "F193", "F194"):
    L = A0([i])
    hole_c += L if near_(L[0], hole_c[-1]) < near_(L[-1], hole_c[-1]) else L[::-1]
hole_c += [[-1.73, 6.75]] + [q for q in reversed(A0(["F199"]))]
HOLES3 = [[[round(a, 2), round(b, 2)] for a, b in simplify(q, 0.05)] for q in (hole_a, hole_b, hole_c)]
P.part(
    "adapter_45",
    "45 rpm adapter",
    "platter",
    dict(dia=d(41.84), h=f(3.9, "top 93.2 above the desk")),
    look=dict(type="ep_adaptor"),
    dims=dict(
        flat_top_dia=d(35.16),
        web_h=photo(3.0, "N2PLAT", "the three arms lie a little lower than the ring", 0.6),
        hole_count=d(3, "comma shaped openings", 0),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, on the vinyl",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=[[0, 0], [20.92, 0], [20.92, 0.9], [20.6, 2.0], [19.8, 3.0], [18.7, 3.65], [17.58, 3.9], [0, 3.9]])]
        + [dict(xy=q, h=6, at=[0, 0, -1], cut=True) for q in HOLES3],
    ),
    material="cast metal, polished",
    colour="#d2d4d5",
    finish="bright satin chrome",
    maker_part="TWMT1104419601 (kit, NS7 I II III)",
    refs=[
        ("TOPD", "ring with three comma shaped openings"),
        ("FRD", "quarter round edge"),
        ("N2PLAT", "adapter close up"),
        ("DET1", "adapter on the right deck"),
    ],
    build=[
        "Low disc with a quarter round edge.",
        "Cut the three comma shaped openings through; the grey label shows in them.",
        "Round all edges.",
    ],
)
P.part(
    "adapter_hub",
    "Hub of the 45 rpm adapter",
    "platter",
    dict(dia=f(13.94), h=f(6.7, "from the adapter to the dome, 99.9 above the desk")),
    look=dict(type="spindle"),
    dims=dict(
        top_dia=f(12.7, "at 98.9 above the desk"),
        top_flat_dia=d(12.01),
        bore_dia=d(6.1, "the spindle passes through"),
        screw_hole_h=photo(3.6, "N2PLAT", "middle of the side hole above the adapter", 0.6),
        screw_hole_dia=photo(3.2, "N2PLAT", "dark hole in the side", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point, on the adapter",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(rz=[[3.02, 0], [6.97, 0], [6.35, 5.7], [6.0, 6.4], [5.6, 6.7], [3.02, 6.7], [3.02, 0]]),
            dict(cyl=[3.3, 6], at=[0, 3.2, 3.6], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="nickel plated steel",
    colour="#b9b8b0",
    finish="turned, bright nickel",
    refs=[
        ("FRD", "cone under the spindle tip"),
        ("TOPD", "two circles, screw toward the player"),
        ("N2PLAT", "cone with the screw hole"),
    ],
    build=["Turned cone with a bore for the spindle.", "Side hole for the set screw, toward the player."],
)
P.part(
    "adapter_screw",
    "Set screw of the adapter",
    "screw",
    dict(dia=photo(3.0, "N2PLAT", "fills the side hole", 0.4), h=est(4.0, "usual M3 set screw", 1)),
    look=dict(type="screw", style="set_screw hex"),
    dims=dict(socket_af=est(1.5, "hex socket of an M3 set screw", 0.3)),
    profile=dict(
        kind="solids", base="inside the hub", solids=[dict(cyl=[3.0, 2.6]), dict(cyl=[1.7, 1.2], at=[0, 0, 1.6], cut=True)]
    ),
    material="steel",
    colour="#1a1a1b",
    finish="black oxide",
    refs=[("N2PLAT", "dark screw in the side of the hub"), ("M3", "step 4: tighten the screw with the allen wrench")],
    build=["Set screw with a hex socket, sunk in the side of the hub."],
)
P.part(
    "spindle",
    "Spindle",
    "platter",
    dict(dia=d(5.98), h=f(34.96, "from the plate to the round tip, 106.9 above the desk")),
    look=dict(type="spindle"),
    dims=dict(
        visible_h=f(7.0, "above the hub"), tip_r=f(2.99, "half round tip"), notch=est(0.8, "flat for the set screw, hidden", 0.5)
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(
                rz=[[0, 0], [2.99, 0], [2.99, 31.97]]
                + [[round(2.99 * cos(rad(a)), 3), round(31.97 + 2.99 * sin(rad(a)), 3)] for a in range(15, 91, 15)]
            )
        ],
    ),
    material="steel",
    colour="#c4c6c9",
    finish="polished",
    refs=[("FRD", "tip above the hub"), ("N2PLAT", "polished tip close up"), ("M3", "notch in the spindle")],
    build=["Round pin with a half round tip."],
)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
SHEET = f(1.2, "thickness of the pan, both outlines drawn")
OUT, INN = [[p[0], p[1]] for p in F["C57"].pts], [[p[0], p[1]] for p in R["C75"].pts]
out_ = simplify(OUT, 0.05)
inn_ = simplify(INN, 0.05)
pan = [q for q in out_ if q[1] < 72.7]
pan = pan[pan.index(next(q for q in pan if q[0] > 754.9)) :]  # from the right rim round the outside to the left rim
pan = [[x, z] for x, z in pan if not (1.1 < x < 1.3 and z < 72)]
inner_up = sorted([q for q in inn_], key=lambda q: 0)  # as drawn: right to left along the inside
inner_up = inner_up if inner_up[0][0] < inner_up[-1][0] else inner_up[::-1]
PAN = [[round(x - Wf / 2, 2), round(z, 2)] for x, z in pan + [[1.2, 72.64]] + inner_up + [[753.8, 72.64]]]
comb = (
    lambda y0, pitch, n, w, z0, z1: [
        [y0 - w / 2 - 2, z0],
        [y0 + pitch * (n - 1) + w / 2 + 2, z0],
        [y0 + pitch * (n - 1) + w / 2 + 2, z0 + 2],
    ]
    + [
        p
        for k in reversed(range(n))
        for p in (
            [y0 + pitch * k + w / 2, z0 + 2],
            [y0 + pitch * k + w / 2, z1],
            [y0 + pitch * k - w / 2, z1],
            [y0 + pitch * k - w / 2, z0 + 2],
        )
    ]
    + [[y0 - w / 2 - 2, z0 + 2]]
)  # many slots with one cutter: teeth on a spine that lies below the sheet
rake = (
    lambda x0, x1, xs, y0, pitch, n, w: [[xs, y0 - 3], [xs, y0 + pitch * (n - 1) + 3], [x1, y0 + pitch * (n - 1) + 3]]
    + [
        p
        for k in reversed(range(n))
        for p in (
            [x1, y0 + pitch * k + w / 2],
            [x0, y0 + pitch * k + w / 2],
            [x0, y0 + pitch * k - w / 2],
            [x1, y0 + pitch * k - w / 2],
        )
    ]
    + [[x1, y0 - 3]]
)
mid_ = lambda L: [[round(a - Df / 2, 3), round(b, 3)] for a, b in L]
UNDER_LOW = [
    (100.9, 5.3),
    (265.3, 5.6),
    (209.7, 40.0),
    (88.4, 51.6),
    (111.9, 121.3),
    (199.7, 201.6),
    (239.0, 311.9),
    (155.6, 320.3),
    (105.0, 366.9),
    (267.2, 367.5),
]
UNDER_LOW += [(round(755 - x, 1), y) for x, y in UNDER_LOW]
UNDER_MID = [
    (297.5, 5.9),
    (458.0, 6.0),
    (303.4, 77.8),
    (451.6, 77.8),
    (298.4, 205.6),
    (456.9, 205.6),
    (377.8, 305.0),
    (298.4, 367.8),
    (456.9, 367.5),
]
VENTS = [
    dict(pts=mid_(comb(182.8, 6.82, 18, 2.0, 0.2, 7.5)), d=60.95, turn=90, at=[round(x - Wf / 2, 2), 0, 0], cut=True)
    for x in (151.72, 603.28)
]
VENTS += [
    dict(pts=mid_(comb(y0, 7.45, n, 2.0, 11.0, 20.0)), d=w, turn=90, at=[round(x - Wf / 2, 2), 0, 0], cut=True)
    for x, w in ((343.12, 61.25), (412.35, 61.5))
    for y0, n in ((55.0, 10), (143.75, 6))
]
VENTS += [
    dict(
        xy=[[round(s * (x - Wf / 2), 3), round(y - Df / 2, 3)] for x, y in rake(279.5, 291.5, 295.0, 35.4, 7.38, 42, 2.0)][::s],
        h=14.0,
        at=[0, 0, 0.3],
        cut=True,
    )
    for s in (1, -1)
]
VENTS += [
    dict(cyl=[5.96, 3.0], at=[round(x - Wf / 2, 2), round(y - Df / 2, 2), z], cut=True)
    for L, z in ((UNDER_LOW, 4.0), (UNDER_MID, 16.4))
    for x, y in L
]
P.part(
    "case_pan",
    "Case pan (bottom and both ends in one bent sheet)",
    "chassis",
    dict(w=W, d=D, h=RIM),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SHEET,
        end_wall_top_z=RIM,
        end_wall_bottom_z=f(52.73),
        underside_z=FOOT,
        middle_underside_z=f(17.24),
        end_underside_z=f(29.45),
        bend_r_outer=f(2.6, "between end wall and slope", 0.4),
        slope_deg=f(45, None, 1),
        rim_proud_front=d(1.3, "the edge stands 1.3 mm in front of the panels", 0.2),
        rim_proud_rear=d(1.35, "the edge stands 1.35 mm behind the panels", 0.2),
        vent_slot_w=photo(2.0, "B6884", None, 0.4),
        vent_pitch_slope=photo(7.38, "B6884", "42 slots on each inner slope", 0.1),
        vent_pitch_belly=photo(6.82, "B6884", "18 slots under each platter", 0.1),
        vent_pitch_middle=photo(7.45, "B6884", "2 x 16 slots", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="the bent sheet seen from the front, pulled along the whole depth; heights count from the desk",
        c="drw",
        src="FRD+RRD",
        tol=0.2,
        outline_outer=[[round(x, 2), round(z, 2)] for x, z in pan],
        solids=[dict(pts=PAN, d=Df)] + VENTS,
    ),
    material="sheet steel or aluminium (est), powder coated",
    colour="#121213",
    finish="fine matt black",
    refs=[
        ("FRD", "outer outline from the front"),
        ("RRD", "outer and inner outline from behind"),
        ("FRONTA", "edge of the pan round the front panel"),
        ("CASE", "left end and slope"),
        ("RIGHTA", "right end"),
        ("B6884", "underside with vents, feet, screws and labels"),
    ],
    build=[
        "Bend one sheet along the drawn outline: upright end wall, 45 degree slope, step, 45 degree slope, belly, raised middle, and the same mirrored.",
        "Leave front and rear open; the lower panels and the folded top plates close them, 1.3 mm behind the edge.",
        "Break the edges 0.3 mm.",
    ],
    detail=[
        "Unlike the NS7II there are no silver end cheeks: the whole pan is black.",
        "Two bellies under the platters hold the motors.",
        "Vents: 18 long slots in each belly, 42 short ones on each inner slope, 2 x 16 in the raised middle.",
    ],
    unknown=["exact places of the vents: one photograph, about 2 mm"],
)
YF, YR = d(378.3, "face of the front panels"), d(1.35, "face of the rear panels")
FB, FI = 2.7, 1.5  # outer and inner radius of the folded edge
bend = lambda y0, s: [
    [y0 + s * q, z]
    for q, z in [[0, 0], [0, 19.14 - FB]]
    + [[-FB + FB * cos(rad(a)), 19.14 - FB + FB * sin(rad(a))] for a in range(15, 91, 15)]
    + [[-FB - 0.02, 19.14 - 1.2]]
    + [[-FB + FI * cos(rad(a)), 19.14 - FB + FI * sin(rad(a))] for a in range(90, -1, -15)]
    + [[-1.2, 0]]
]


def plate(id, name, x0, x1, side, colour, finish, refs, screws, number=None, **kw):
    """a folded sheet: flat top with every opening, front and rear edge folded down to z 52.8"""
    xc, yc, w = (x0 + x1) / 2, (float(YF) + float(YR)) / 2, x1 - x0
    dep = float(YF) - float(YR)
    top = [[-w / 2, -dep / 2 + FB], [w / 2, -dep / 2 + FB], [w / 2, dep / 2 - FB], [-w / 2, dep / 2 - FB]]
    holes = [[[round(a - xc, 2), round(b - yc, 2)] for a, b in q] for q in CUT[side]]
    sol = [dict(pts=[[round(a, 3), round(b, 3)] for a, b in bend(s * dep / 2, s)], d=round(w, 2), turn=90) for s in (1, -1)]
    sol += [
        dict(cyl=[5.96, 6], at=[round(x - xc, 2), round(s * dep / 2 - 3, 2), round(61.5 - 52.8, 2)], axis=[0, 1, 0], cut=True)
        for x, s in screws
    ]
    P.part(
        id,
        name,
        "plate",
        dict(w=d(round(w, 2)), d=YF - YR, h=H - f(52.8, "lower edge of the folded front")),
        look=dict(type="plate"),
        dims=dict(
            sheet=est(1.2, "as the case pan", 0.4),
            fold_r_outer=d(FB, "the bend line lies 2.7 mm behind the face", 0.3),
            flange_bottom_z=f(52.8),
            opening_count=d(len(holes), "openings counted, screw holes included", 0),
        ),
        profile=dict(
            kind="solids",
            base="its lowest point, 52.8 mm above the desk",
            c="drw",
            src="TOPD+FRD",
            tol=0.2,
            solids=sol + [dict(xy=top, holes=holes, h=1.2, at=[0, 0, 17.94])],
        ),
        material="sheet steel or aluminium (est), coated",
        colour=colour,
        finish=finish,
        refs=refs,
        maker_part=number,
        build=[
            "Flat sheet with every opening of the list, front and rear edge folded down 19 mm with a 2.7 mm outer radius.",
            "Countersink each screw hole 5.96 mm wide at 90 degrees.",
            "All printing of the top face lies on this sheet.",
        ],
        **kw,
    )
    P.place(id, "case." + id, d(round(xc, 2)), (YF + YR) / 2, f(52.8, "lower edge of the fold"), parent="case.pan")


P.part(
    "seam_strip",
    "Strip between two top plates",
    "strip",
    dict(w=f(1.75, "x 288.1 to 289.9"), d=D - d(3.0), h=f(21.6, "z 50.8 to 72.4")),
    look=dict(type="strip"),
    dims=dict(gap_w=d(2.73, "between the two plates"), proud=f(0.45, "above the plates", 0.1)),
    material="metal or plastic strip (est), black",
    colour="#0e0e0f",
    finish="satin black",
    refs=[
        ("FRD", "upright strip between the folded plates"),
        ("TOPD", "double lines at x 288 and 466"),
        ("DET1", "joint between mixer and right deck"),
        ("N2XF", "joint at the front edge"),
    ],
    build=["Upright strip that fills the joint, 0.45 mm proud, with a dark gap of 0.5 mm on both sides."],
    unknown=["how it is held"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=f(24.9), h=FOOT),
    look=dict(type="foot"),
    dims=dict(visible_h=f(3.98, "rubber below the case"), rows_y=photo(33, "B6884", "and 337", 2)),
    profile=dict(
        kind="solids",
        base="desk",
        c="drw",
        src="FRD",
        tol=0.4,
        solids=[dict(rz=[[0, 0], [11.6, 0], [12.45, 0.8], [12.45, 4.79], [0, 4.79]])],
    ),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    maker_part="RU1330701 (NS7II list)",
    refs=[
        ("B6884", "eight feet on a real unit, two rows of four"),
        ("FRD", "width and height of four feet"),
        ("N2FRONT", "four feet across the front"),
    ],
    build=["Flat round rubber disc with a rounded lower edge."],
    unknown=["whether there is a screw in the middle"],
)

# screws: head, hidden shaft, socket
SCREW = "steel, black oxide"
P.part(
    "screw_case",
    "Case screw, countersunk with hex socket",
    "screw",
    dict(dia=d(5.1, "head"), h=est(5.0, "SC0305FIBI in the NS7II list is 3 x 5 mm", 1)),
    look=dict(type="screw", style="countersunk hex"),
    dims=dict(
        opening_dia=d(5.96, "countersink in the sheet"),
        socket_af=photo(2.0, "N2HOT", "dark hex in the head", 0.3),
        socket_depth=est(1.2, "usual depth", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="5.0 mm below the surface it is flush with",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [1.5, 0], [1.5, 3.4], [2.55, 4.7], [2.55, 4.9], [0, 4.9]]),
            dict(
                xy=[[round(1.15 * cos(rad(60 * i)), 3), round(1.15 * sin(rad(60 * i)), 3)] for i in range(6)],
                h=2.0,
                at=[0, 0, 3.7],
                cut=True,
            ),
            dict(rz=[[2.98, 3.85], [2.98, 5.0], [2.6, 4.62], [1.85, 3.85], [2.98, 3.85]], colour="#0c0c0d"),
        ],
    ),
    material=SCREW,
    colour="#19191b",
    finish="satin black",
    standard="screw-m3-countersunk-hex",
    maker_part="SC0305FIBI (NS7II list)",
    refs=[
        ("TOPD", "two circles at every place"),
        ("N2HOT", "hex socket straight from above"),
        ("DET2", "screws beside the pads"),
        ("N2PLAT", "screw beside the platter"),
    ],
    build=["Countersunk head, flush, with a hex socket.", "The dark ring round it is the countersink of the sheet."],
    detail=["Maker renders show a cross slot; the photographed units have a hex socket."],
)
P.part(
    "screw_wall",
    "Small round head screw on the front and rear wall",
    "screw",
    dict(dia=f(5.46, "head"), h=d(1.9, "head stands proud")),
    look=dict(type="screw", style="pan head cross"),
    dims=dict(cross_w=photo(2.6, "N2FRONT", "cross slot", 0.4)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [2.73, 0], [2.73, 0.7], [2.3, 1.4], [1.5, 1.8], [0, 1.9]]),
            dict(box=[2.6, 0.6, 1.2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.6, 2.6, 1.2], at=[0, 0, 1.0], cut=True),
        ],
    ),
    material=SCREW,
    colour="#1a1a1b",
    finish="satin black",
    refs=[
        ("FRD", "small round heads between the knobs"),
        ("B6941", "three heads between the knobs"),
        ("B6945", "heads beside the sockets"),
        ("TOPD", "heads stand 1.9 mm proud of the panel"),
    ],
    build=["Low round head with a cross slot."],
)
P.part(
    "screw_socket",
    "Countersunk cross screw of a socket",
    "screw",
    dict(dia=photo(5.4, "N2RCA", "head", 0.5), h=est(1.0, "head let into the flange", 0.5)),
    look=dict(type="screw", style="countersunk cross"),
    dims=dict(cross_w=photo(2.8, "N2RCA", "cross slot", 0.4)),
    profile=dict(
        kind="solids",
        base="the flange",
        c="photo",
        src="N2RCA",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.7, 0.5], [2.3, 0.8], [0, 1.0]]),
            dict(box=[2.8, 0.6, 1], at=[0, 0, 0.45], cut=True),
            dict(box=[0.6, 2.8, 1], at=[0, 0, 0.45], cut=True),
        ],
    ),
    material=SCREW,
    colour="#1a1a1b",
    finish="satin black",
    refs=[("N2RCA", "screws of the RCA plates and the MIC2 socket"), ("N2REAR", "all socket screws")],
    build=["Flat head with a cross slot."],
)
P.part(
    "screw_ground",
    "Mains earth screw",
    "screw",
    dict(dia=photo(5.4, "B6944", "head", 0.6), h=est(2.2, "usual pan head", 0.6)),
    look=dict(type="screw", style="pan head hex"),
    dims=dict(socket_af=photo(2.5, "B6944", "hex socket", 0.5)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="N2REAR",
        tol=0.5,
        solids=[
            dict(rz=[[0, 0], [2.7, 0], [2.7, 0.9], [2.2, 1.9], [0, 2.2]]),
            dict(
                xy=[[round(1.45 * cos(rad(60 * i)), 3), round(1.45 * sin(rad(60 * i)), 3)] for i in range(6)],
                h=2.0,
                at=[0, 0, 1.0],
                cut=True,
            ),
        ],
    ),
    material="steel, zinc plated",
    colour="#b8babd",
    finish="bright",
    refs=[
        ("N2REAR", "one silver screw beside the mains inlet"),
        ("RRD", "earth sign at this place"),
        ("B6944", "bright screw with a hex socket"),
    ],
    build=["Round head with a hex socket, bright silver."],
)

# ---- motor well under the platter ----------------------------------------------------------------------------------------------
W76 = lambda v, how=None, tol=0.8: photo(v, "B6876", how, tol)
P.part(
    "platter_field",
    "Grooved black field of the platter",
    "platter",
    dict(
        dia=photo(168, "B6877", "black field inside the silver rim, against the rim", 3),
        h=est(0.3, "coat or thin sheet, flush with the silver rim", 0.2),
    ),
    look=dict(type="platter", style="platter"),
    dims=dict(
        groove_count=photo(8, "B6877", "fine rings counted", 1),
        groove_from_dia=photo(108, "B6877", None, 5),
        groove_to_dia=photo(160, "B6877", None, 5),
        finger_hole_dia=photo(20, "B6877", "two round holes to lift the platter", 2),
        finger_hole_radius=photo(64, "B6877", "middle of the holes from the axis", 3),
        centre_hole_dia=photo(6.5, "B6877", None, 0.8),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="photo",
        src="B6877",
        tol=1,
        solids=[dict(xy=circle(168, 96), holes=[circle(6.5, 24)] + [circle(20, 32, 0, s * 64) for s in (1, -1)], h=0.2)]
        + [
            dict(rz=[[a, 0.18], [a + 5.2, 0.18], [a + 5.2, 0.3], [a, 0.3], [a, 0.18]], colour="#131314")
            for a in (54 + 6.5 * k for k in range(4))
        ],
    ),
    material="black coat on the aluminium, or a thin rubber sheet",
    colour="#101011",
    finish="matt black with fine concentric grooves",
    refs=[("B6877", "platter taken off, from above"), ("PLATSP", "spare platter from above")],
    build=["Thin black disc inside the silver rim, fine grooves, two finger holes and the centre hole through platter and disc."],
    detail=["Only seen when vinyl and slipmat are taken off."],
)
P.part(
    "motor_plate",
    "Floor of the platter well",
    "panel",
    dict(dia=W76(184.7, "edge of the floor, lifted to its own height"), h=est(1.5, "thin moulded or pressed plate", 0.7)),
    look=dict(type="panel"),
    dims=dict(
        top_above_desk=W76(66, "from the shift against the axis", 2),
        motor_hole_dia=W76(96),
        step_ring_dia=W76(117.7, "pressed ring round the motor"),
        vent_hole_dia=W76(4, None, 0.5),
        vent_hole_pitch=W76(9.0, None, 0.4),
        vent_hole_count=W76(38, "four fields counted", 0),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="photo",
        src="B6876",
        tol=1,
        solids=[
            dict(
                xy=circle(184.7, 96),
                holes=[circle(96, 64)]
                + [
                    circle(4, 16, x, y)
                    for x, y in [(-74.5 + 9 * i, -18 + 9 * k) for i in (0, 1) for k in range(5)]
                    + [(64.3 + 9 * i, -18 + 9 * k) for i in (0, 1) for k in range(5)]
                    + [(-18.3 + 9 * i, -74.4 + 9 * k) for i in (0, 1, 3, 4) for k in (0, 1)]
                    + [(-18.3 + 9 * i, 64.3 + 9 * k) for i in range(5) for k in (0, 1)]
                ],
                h=1.5,
            ),
            dict(rz=[[57.6, 1.45], [59.8, 1.45], [59.4, 2.1], [58.0, 2.1], [57.6, 1.45]]),
        ],
    ),
    material="plastic or coated sheet",
    colour="#1a1b1d",
    finish="fine matt black",
    refs=[("B6876", "both wells from above, platters taken off"), ("B6879", "well at an angle")],
    build=[
        "Round plate with the hole for the motor and four fields of 4 mm holes: 2 x 5 at the left, right and front, 2 x 4 at the rear with one case screw between.",
        "Pressed ring round the motor hole.",
    ],
    detail=["Hidden when the platter is on."],
    unknown=["wall between this floor and the deck plate"],
)
P.part(
    "motor_disc",
    "Motor disc",
    "platter",
    dict(dia=W76(92.0, "lifted to its own height"), h=est(9, "down to the hole in the floor", 3)),
    look=dict(type="platter", style="platter"),
    dims=dict(
        top_above_desk=W76(76.1, "from the shift against the axis", 1.5),
        cup_dia=W76(36, "dished middle"),
        pin_hole_radius=W76(23.8, "two holes that take the pins of the platter"),
        pin_hole_dia=W76(4.0, None, 0.6),
        cone_dia=photo(11, "B6879", "foot of the spindle", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="its lowest point",
        c="photo",
        src="B6876+B6879",
        tol=1.5,
        solids=[
            dict(rz=[[3.0, 3], [12, 3], [18, 8.6], [44.5, 9], [46, 7.5], [46, 0], [3.0, 0], [3.0, 3]]),
            dict(cyl=[4, 6], at=[-21.2, 10.5, 5], cut=True, colour="#111112"),
            dict(cyl=[4, 6], at=[21.2, -10.5, 5], cut=True, colour="#111112"),
            dict(rz=[[2.99, 3], [5.6, 3], [5.2, 14], [2.99, 14], [2.99, 3]], colour="#c4c6c9"),
            dict(rz=[[5.7, 3], [10.5, 3], [10.5, 3.6], [5.7, 3.6], [5.7, 3]], colour="#d9c24a"),
        ],
    ),
    material="steel or aluminium, polished",
    colour="#d8dadc",
    finish="mirror chrome",
    refs=[
        ("B6879", "motor disc with the spindle at an angle"),
        ("B6876", "both discs from above"),
        ("MOTSP", "motor with its disc as a spare part"),
    ],
    build=[
        "Turned disc with a dished cup in the middle, yellow washer and spindle foot in the cup, two holes for the pins of the platter."
    ],
    detail=["Hidden when the platter is on."],
    unknown=["motor below the floor"],
)
P.part(
    "screw_motor",
    "Motor screw with washer",
    "screw",
    dict(dia=W76(10, "washer", 0.8), h=est(3.2, "washer and pan head", 0.8)),
    look=dict(type="screw", style="pan head cross"),
    dims=dict(head_dia=W76(6.0, None, 0.8)),
    profile=dict(
        kind="solids",
        base="the floor of the well",
        c="photo",
        src="B6876",
        tol=0.8,
        solids=[
            dict(cyl=[10, 0.9]),
            dict(rz=[[0, 0.9], [3.0, 0.9], [2.8, 2.3], [2.0, 3.0], [0, 3.2]]),
            dict(box=[3.4, 0.7, 1.4], at=[0, 0, 2.2], cut=True),
            dict(box=[0.7, 3.4, 1.4], at=[0, 0, 2.2], cut=True),
        ],
    ),
    material="steel, zinc plated",
    colour="#d4d6d8",
    finish="bright",
    refs=[("B6876", "six on each floor"), ("B6879", "two close up")],
    build=["Round washer with a pan head cross screw."],
)
P.part(
    "screw_motor_small",
    "Motor screw with toothed washer",
    "screw",
    dict(dia=W76(7.0, None, 0.8), h=est(4.0, "lock washer and pan head", 1.0)),
    look=dict(type="screw", style="pan head cross"),
    dims=dict(head_dia=W76(5.4, None, 0.8)),
    profile=dict(
        kind="solids",
        base="the floor of the well",
        c="photo",
        src="B6876",
        tol=0.8,
        solids=[dict(cyl=[7, 0.8], colour="#a9abad"), dict(rz=[[0, 0.8], [2.7, 0.8], [2.7, 2.8], [2.0, 3.7], [0, 4.0]])],
    ),
    material="steel, zinc plated",
    colour="#d4d6d8",
    finish="bright",
    refs=[("B6876", "four on each floor"), ("B6879", "one close up")],
    build=["Toothed washer with a pan head screw."],
)

# ---- lower front and rear panel ------------------------------------------------------------------------------------------------
PINX = {round(x, 2): z for x, z in inn_}
LOW = [[x, z] for x, z in inn_ if z <= 50.81]
LOW = LOW if LOW[0][0] < LOW[-1][0] else LOW[::-1]
LOWER = [[1.95, 50.8]] + [[max(1.95, min(753.05, x)), z + 0.1] for x, z in LOW] + [[753.05, 50.8]]
PZ = 28.4


def wall(id, name, side, holes, refs, **kw):
    s = 1 if side == "front" else -1
    q = lambda x, z: [round(s * (x - Wf / 2), 3), round(PZ - z, 3)]
    P.part(
        id,
        name,
        "panel",
        dict(w=d(751.1), d=f(44.7, "z 6.1 to 50.8"), h=est(1.2, "sheet as thick as the case pan", 0.4)),
        look=dict(type="panel"),
        dims=dict(
            top_edge_z=f(50.8),
            face_behind_rim=d(1.3 if s > 0 else 1.35),
            opening_count=drw(len(holes), "FRD" if s > 0 else "RRD", "openings counted", 0),
        ),
        profile=dict(
            kind="solids",
            base="its inner side; outline seen against the wall, y counts down from z 28.4",
            c="drw",
            src="FRD" if s > 0 else "RRD",
            tol=0.3,
            solids=[
                dict(
                    xy=[q(x, z) for x, z in (LOWER if s < 0 else LOWER[::-1])],
                    holes=[[q(x + a, z + b) for a, b in o] for x, z, o in holes],
                    h=1.2,
                )
            ],
        ),
        material="sheet metal (est), coated",
        colour=DECK,
        finish="fine matt black, as the decks",
        refs=refs,
        build=[
            "Flat sheet that fills the front or rear opening of the case pan below the folded top plates.",
            "Cut every opening of the list.",
            "Print the words on it.",
        ],
        **kw,
    )


# ---- sockets -------------------------------------------------------------------------------------------------------------------
TREF = [[round(a - 95.05, 2), round(b - 30.39, 2)] for a, b in simplify(F["C216"].pts, 0.06)]
P.part(
    "jack_combo",
    "Combo socket, XLR and 6.35 mm (MIC1, MIC2)",
    "socket",
    dict(dia=f(24.31), protrude=d(5.8, "stands out to y 384.1")),
    look=dict(type="socket", style="combo_xlr"),
    dims=dict(
        ring_dia=f(23.61),
        well_dia=f(15.64),
        core_dia=f(14.65),
        jack_hole_dia=f(8.4, "middle of the trefoil"),
        pin_hole_dia=f(3.4, "three round ends of the trefoil", 0.3),
        key_w=r(7.2, "flat key at the lower rim", 0.4),
        core_below_rim=photo(1.0, "N2RCA", "the core lies a little inside the ring", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[
            dict(rz=[[7.82, 0.2], [12.15, 0.2], [12.15, 4.7], [11.8, 5.4], [11.2, 5.8], [8.3, 5.8], [7.82, 5.3], [7.82, 0.2]]),
            dict(cyl=[14.65, 4.6], at=[0, 0, 0.2], bevel=0.2),
            dict(xy=[[x, -z] for x, z in TREF], h=6, at=[0, 0, 1.4], cut=True),
            dict(cyl=[12.0, 0.25], at=[0, 0, 1.2], colour="#020202"),
        ]
        + [dict(cyl=[1.8, 1.2], at=[x, y, 1.4], colour="#d8b24a", metal=True) for x, y in ((-4.0, 0), (4.0, 0), (0, -3.6))],
    ),
    material="black plastic, gold plated contacts",
    colour="#0f0f10",
    finish="satin black",
    standard="neutrik-combo-xlr-6.35",
    refs=[
        ("FRD", "four circles and the trefoil"),
        ("RRD", "the same socket at MIC2"),
        ("N2RCA", "MIC2 close up"),
        ("B6941", "MIC1 on the front of a real unit"),
    ],
    build=["Thick round ring 5.8 mm out of the wall.", "Core with the trefoil opening, three gold contacts deep inside."],
    unknown=["depth inside the wall"],
)
P.part(
    "jack_635",
    "Headphone socket 6.35 mm with hex nut",
    "socket",
    dict(dia=f(11.07, "bush"), protrude=photo(3.6, "B6943", "bush in front of the nut", 0.8)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        ring_dia=f(9.57),
        hole_dia=f(6.47),
        nut_af=photo(14.0, "B6943", "hex nut round the bush, across the flats", 0.8),
        nut_h=photo(2.0, "B6943", None, 0.6),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="FRD",
        tol=0.3,
        solids=[
            dict(
                xy=[[round(8.08 * cos(rad(60 * k + 30)), 3), round(8.08 * sin(rad(60 * k + 30)), 3)] for k in range(6)],
                holes=[circle(10.6, 32)],
                h=2.0,
            ),
            dict(rz=[[3.24, 0.2], [5.53, 0.2], [5.53, 3.2], [5.0, 3.6], [3.24, 3.6], [3.24, 0.2]]),
            dict(cyl=[6.6, 0.2], at=[0, 0, 0.2], colour="#020202"),
        ],
    ),
    material="black plastic nut and bush",
    colour="#141415",
    finish="satin black",
    standard="jack-6.35-panel",
    maker_part="with PCB headphone assy (NS7II list)",
    refs=[("FRD", "three circles"), ("B6943", "socket with its hex nut"), ("VDJF", "both headphone sockets")],
    build=["Black hex nut flat on the wall, black threaded bush through it, dark hole."],
)
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=f(7.47, "opening in the panel"), protrude=est(0.6, "nearly flush", 0.5)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(bush_dia=f(6.97), end_dia=f(6.58), ring_dia=f(3.99), hole_dia=f(3.59)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(rz=[[1.8, -1], [3.48, -1], [3.48, 0.3], [3.29, 0.6], [2.0, 0.6], [1.8, 0.4], [1.8, -1]]),
            dict(cyl=[3.7, 0.2], at=[0, 0, -1], colour="#020202"),
        ],
    ),
    material="plastic bush, metal ring",
    colour="#141415",
    finish="satin black",
    standard="jack-3.5-panel",
    refs=[("FRD", "five circles"), ("B6943", "socket beside the headphone sign"), ("VDJF", "both headphone sockets")],
    build=["Short round bush in a 7.5 mm hole, dark hole 3.6 mm."],
)
P.part(
    "well_front",
    "Frame of a front switch",
    "bezel",
    dict(w=f(11.46), d=f(7.47), h=est(1.6, "thin frame let into the wall", 0.8), corner_r=f(3.76)),
    look=dict(type="bezel"),
    dims=dict(inner_w=f(9.95), inner_d=f(5.98)),
    profile=dict(
        kind="solids",
        base="its inner side",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(xy=rr(11.3, 7.3, 3.6, 8), holes=[rr(9.95, 5.98, 2.95, 8)], h=1.6),
            dict(xy=rr(10.1, 6.1, 3.0, 8), h=0.5, colour="#040404"),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="satin black",
    refs=[
        ("FRD", "two nested outlines"),
        ("B6942", "four assign switches on a real unit"),
        ("B6943", "SPLIT CUE switch on a real unit"),
    ],
    build=["Oval frame with an oval well."],
)
for i, n, places, t in (
    ("switch_front", "Front switch OFF / ON (MIC1, SPLIT CUE)", 2, 4.0),
    ("switch_assign", "Crossfader assign switch A / OFF / B", 3, 5.0),
):
    P.part(
        i,
        n,
        "switch",
        dict(dia=f(4.6, "width of the drawn track less its play", 0.4), protrude=d(3.5, "end of the bat at y 381.8", 0.5)),
        look=dict(type="switch", style="toggle"),
        dims=dict(travel=f(t, "length of the drawn track less the bat", 0.4)),
        profile=dict(
            kind="solids",
            base="the wall",
            c="drw",
            src="FRD",
            tol=0.4,
            solids=[dict(rz=[[0, -1.0], [1.7, -1.0], [1.8, 1.6], [2.3, 2.6], [2.0, 3.3], [1.2, 3.5], [0, 3.5]])],
        ),
        material="plastic, light metal look",
        colour="#c9cacc",
        finish="satin silver",
        motion=dict(kind=f'slide, {"two" if places == 2 else "three"} places', axis="x", travel_mm=f(t, None, 0.4)),
        refs=[
            ("FRD", "track of the bat"),
            ("B6942", "silver bats"),
            ("B6943", "silver bat close up"),
            ("N2FRONT", "switches from the front"),
        ],
        build=["Small round silver bat, a little thicker at its end."],
        standard=f"slide-switch-{places}-position",
    )
for i, n, ins in (("rca_red", "Phono socket, right (red)", "#c4202a"), ("rca_white", "Phono socket, left (white)", "#e8e8e4")):
    P.part(
        i,
        n,
        "socket",
        dict(dia=r(11.76, "black foot"), protrude=photo(9.3, "N2RCA", "length of the barrel against its width", 1.0)),
        look=dict(type="socket", style=i),
        dims=dict(
            foot_inner_dia=r(10.96),
            barrel_dia=r(8.27),
            insert_dia=r(7.27),
            insert_ring_dia=r(4.98),
            pin_hole_dia=r(3.99),
            pitch=r(14.94, "between two columns and 13.95 between L and R"),
        ),
        profile=dict(
            kind="solids",
            base="the wall",
            c="drw",
            src="RRD",
            tol=0.2,
            solids=[
                dict(rz=[[1.99, 0.5], [3.6, 0.5], [3.6, 8.6], [2.6, 8.6], [1.99, 7.6], [1.99, 0.5]]),
                dict(
                    rz=[
                        [3.63, 0.3],
                        [5.88, 0.3],
                        [5.88, 0.9],
                        [5.48, 1.3],
                        [4.13, 1.3],
                        [4.13, 9.0],
                        [3.95, 9.3],
                        [3.63, 9.3],
                        [3.63, 0.3],
                    ],
                    colour="#d9b65a",
                    metal=True,
                ),
                dict(rz=[[4.2, 0.2], [5.9, 0.2], [5.9, 1.0], [5.5, 1.4], [4.2, 1.4], [4.2, 0.2]], colour="#0f0f10"),
                dict(cyl=[4.1, 0.3], at=[0, 0, 0.4], colour="#030303"),
            ],
        ),
        material="gold plated barrel, plastic insert, black foot",
        colour=ins,
        finish="bright gold, matt insert",
        standard="rca-panel-jack",
        refs=[
            ("RRD", "six circles"),
            ("N2RCA", "eight sockets close up"),
            ("B6884", "sockets of a real unit"),
            ("VDJB", "all sockets"),
        ],
        build=["Black foot ring on the wall, gold barrel, coloured insert, dark pin hole."],
        detail=["A white bar is printed between the upper and lower socket."],
    )
P.part(
    "xlr_male",
    "XLR output socket, male",
    "socket",
    dict(dia=r(23.22), protrude=photo(2.5, "B6945", "ring in front of the wall", 1.0)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        ring_dia=r(21.92),
        pin_circle_dia=r(16.44, "inner wall of the socket"),
        pin_dia=r(2.39),
        pin_pitch=r(8.97, "between the two lower pins"),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[
            dict(rz=[[8.22, 0.1], [11.61, 0.1], [11.61, 1.6], [10.96, 2.5], [9.5, 2.5], [9.5, 2.2], [8.22, 2.2], [8.22, 0.1]]),
            dict(rz=[[8.22, 0.1], [9.4, 0.1], [9.4, 2.45], [8.22, 2.45], [8.22, 0.1]], colour="#b4b6b9", metal=True),
            dict(cyl=[16.5, 0.2], colour="#040404"),
        ]
        + [
            dict(cyl=[2.39, 2.0], at=[x, y, 0.1], bevel=0.5, colour="#d8b24a", metal=True)
            for x, y in ((-4.48, 0), (4.48, 0), (0, -4.48))
        ],
    ),
    material="black flange, metal shell, gold pins",
    colour="#0f0f10",
    finish="satin black",
    standard="xlr-3-male-panel",
    refs=[
        ("RRD", "three circles and three pins"),
        ("B6945", "both sockets on a real unit"),
        ("N2REAR", "both sockets from behind"),
    ],
    build=["Round flange, metal ring inside it, dark well with three gold pins."],
    unknown=["depth inside the wall"],
)
ear = lambda s: [
    [round(s * 19.93 + 4.95 * cos(rad(a)), 3), round(-0.0 + 4.95 * sin(rad(a)), 3)]
    for a in (range(-58, 59, 12) if s > 0 else range(122, 239, 12))
]
IEC = (
    ear(1)
    + [[13.2, 10.9], [11.6, 11.2], [-11.6, 11.2], [-13.2, 10.9]]
    + ear(-1)
    + [[-13.2, -10.9], [-11.6, -11.2], [11.6, -11.2], [13.2, -10.9]]
)
IECIN = [[-11.97, -4.0], [-7.4, -8.23], [7.4, -8.23], [11.97, -4.0], [11.97, 6.9], [10.6, 8.23], [-10.6, 8.23], [-11.97, 6.9]]
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(w=r(49.75, "flange with its ears"), hgt=r(22.4), protrude=photo(3.6, "B6944", "collar in front of the wall", 1.0)),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        opening_w=r(23.93),
        opening_h=r(16.46),
        collar_w=r(29.9),
        screw_pitch=r(39.85),
        screw_hole_dia=r(3.58),
        pin_w=r(2.0),
        pin_h=r(3.99),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.4,
        solids=[
            dict(xy=[[x, -y] for x, y in IEC], h=2.0),
            dict(xy=rr(29.9, 22.4, 4.0), h=3.6),
            dict(xy=[[x, -y] for x, y in IECIN], h=6, at=[0, 0, 0.6], cut=True),
            dict(cyl=[6.28, 3], at=[19.93, 0, 1.4], cut=True),
            dict(cyl=[6.28, 3], at=[-19.93, 0, 1.4], cut=True),
        ]
        + [
            dict(box=[2.0, 3.99, 2.4], at=[x, y, 0.6], colour="#c9cbce", metal=True)
            for x, y in ((-6.97, -2.23), (6.97, -2.23), (0, 2.25))
        ],
    ),
    material="black plastic",
    colour="#101011",
    finish="satin black",
    standard="iec-c14-inlet",
    refs=[("RRD", "flange, collar, opening and pins"), ("B6944", "inlet on a real unit"), ("N2REAR", "inlet from behind")],
    build=["Flange with two ears, raised collar, opening with the two lower corners cut off, three flat pins."],
)
P.part(
    "key_power",
    "POWER key, rear wall",
    "button",
    dict(dia=r(15.26, "white key"), protrude=photo(3.0, "B6944", "key in front of the wall", 1.0)),
    look=dict(type="button", style="power round", cap_color="#e9eaea"),
    dims=dict(ring_dia=r(17.83), opening_dia_wall=r(17.15), top_dia=r(14.25), sign_h=r(9.3), sign_line=r(1.36)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.3,
        solids=[
            dict(rz=[[7.75, -0.5], [8.91, -0.5], [8.91, 0.9], [8.57, 1.3], [7.75, 1.3], [7.75, -0.5]], colour="#121213"),
            dict(rz=[[0, -0.5], [7.63, -0.5], [7.63, 2.2], [7.12, 2.9], [6.6, 3.0], [0, 3.0]]),
        ],
    ),
    material="plastic",
    colour="#e9eaea",
    finish="satin white, grey sign",
    maker_part="switch, power push single row (NS7II list)",
    motion=dict(kind="press, latches", axis="y", travel_mm=est(3, "usual latching mains switch", 1)),
    refs=[("RRD", "five circles and the power sign"), ("B6944", "key on a real unit"), ("B6884", "key from below")],
    build=["Black ring, white round key with a rounded edge.", "Print the power sign on it, line 1.36 mm."],
)
for i, n, col, sign in (("key_power_bar", "POWER key of the display bar", "#e9eaea", 6.9),):
    P.part(
        i,
        n,
        "button",
        dict(dia=r(11.36), protrude=photo(1.5, "B6875", "key in front of its wall", 0.8)),
        look=dict(type="button", style="power round", cap_color=col),
        dims=dict(ring_dia=r(12.21), top_dia=r(10.36), sign_h=r(sign, None, 0.4)),
        profile=dict(
            kind="solids",
            base="the wall",
            c="drw",
            src="RRD",
            tol=0.3,
            solids=[
                dict(rz=[[5.75, -0.3], [6.1, -0.3], [6.1, 0.3], [5.75, 0.3], [5.75, -0.3]], colour="#0b0b0c"),
                dict(rz=[[0, -0.3], [5.68, -0.3], [5.68, 1.0], [5.18, 1.5], [0, 1.5]]),
            ],
        ),
        material="plastic",
        colour=col,
        finish="satin white, grey sign",
        motion=dict(kind="press", axis="y", travel_mm=est(0.5, "tact switch under the key", 0.4)),
        refs=[("RRD", "three circles and the power sign"), ("B6875", "key close up"), ("DISPR", "key from behind")],
        build=["White round key in a dark ring, grey power sign on it."],
    )
usb_b = lambda: [
    dict(box=[12.55, 11.36, 0.8], r=0.7, colour="#c3c5c8", metal=True),
    dict(box=[11.56, 10.36, 0.5], at=[0, 0, 0.5], cut=True),
    dict(box=[11.4, 10.2, 0.3], at=[0, 0, 0.1], colour="#b9bbbe", metal=True),
    dict(
        xy=[[-4.61, -3.88], [4.61, -3.88], [4.61, 2.2], [2.9, 3.88], [-2.9, 3.88], [-4.61, 2.2]],
        h=0.35,
        at=[0, 0, 0.15],
        colour="#f07a1e",
    ),
    dict(
        xy=[[-3.6, -3.0], [3.6, -3.0], [3.6, 2.0], [2.5, 3.0], [-2.5, 3.0], [-3.6, 2.0]], h=0.1, at=[0, 0, 0.45], colour="#2a1406"
    ),
    dict(box=[5.58, 3.18, 0.4], at=[0, 0, 0.3], colour="#f07a1e"),
]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r(12.95), hgt=r(11.75), protrude=est(0.8, "nearly flush", 0.5)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(shell_w=r(12.55), shell_h=r(11.36), mouth_w=r(9.22), mouth_h=r(7.76), tongue_w=r(5.58), tongue_h=r(3.18)),
    profile=dict(kind="solids", base="the wall", c="drw", src="RRD", tol=0.2, solids=usb_b()),
    material="metal shell, orange plastic",
    colour="#c3c5c8",
    finish="bright shell, orange inside",
    standard="usb-b-receptacle",
    refs=[("RRD", "six nested outlines"), ("N2RCA", "orange socket close up"), ("B6875", "the same socket on the display box")],
    build=["Metal shell, orange mouth with two cut corners, orange tongue."],
)
P.part(
    "usb_a",
    "USB type A socket (USB IN, NS7)",
    "socket",
    dict(w=r(15.0), hgt=r(7.65), protrude=est(0.6, "nearly flush", 0.4)),
    look=dict(type="socket", style="usb_a"),
    dims=dict(mouth_w=r(12.45), mouth_h=r(5.1), tongue_w=r(10.5), tongue_h=r(1.2)),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.2,
        solids=[
            dict(box=[15.0, 7.65, 0.3], r=1.3, colour="#0a0a0b"),
            dict(box=[14.6, 4.0, 0.6], colour="#c3c5c8", metal=True),
            dict(box=[11.2, 7.3, 0.6], colour="#c3c5c8", metal=True),
            dict(box=[12.45, 5.1, 0.7], colour="#c3c5c8", metal=True),
            dict(box=[11.9, 4.5, 0.15], at=[0, 0, 0.62], colour="#050505"),
            dict(box=[10.5, 1.5, 0.12], at=[0, -0.6, 0.7], colour="#17171a"),
        ],
    ),
    material="metal shell, black plastic",
    colour="#c3c5c8",
    finish="bright shell, black inside",
    standard="usb-a-receptacle",
    refs=[("RRD", "nested outlines"), ("B6875", "both sockets close up"), ("DISPR", "both sockets from behind")],
    build=["Metal shell with a spring tab on each side, black tongue in the upper half."],
)
P.part(
    "jack_dc",
    "DC socket (DC OUT on the case, DC IN on the display box)",
    "socket",
    dict(w=r(9.4, "mean of 9.27 and 9.52"), hgt=r(11.4, "mean of 11.26 and 11.51"), protrude=est(0.5, "nearly flush", 0.4)),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(
        hole_dia=r(6.28),
        pin_dia=r(2.19),
        hole_offset=r(1.0, "the hole lies off the middle: below it on the case, above it on the display box"),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.2,
        solids=[
            dict(box=[9.27, 11.26, 0.5], r=0.4),
            dict(cyl=[6.28, 2], at=[0, 1.0, -1.2], cut=True),
            dict(cyl=[6.4, 0.2], at=[0, 1.0, -1.2], colour="#030303"),
            dict(cyl=[2.19, 1.4], at=[0, 1.0, -1.1], colour="#c9cbce", metal=True),
        ],
    ),
    material="black plastic, metal pin",
    colour="#0c0c0d",
    finish="satin black",
    standard="dc-barrel-5.5x2.1",
    refs=[("RRD", "both sockets"), ("B6875", "DC IN close up"), ("VDJB", "DC OUT")],
    build=["Flat black body, round hole with a pin."],
)
P.part(
    "switch_line",
    "LINE / PHONO switch",
    "switch",
    dict(w=r(4.98), hgt=r(8.47), protrude=photo(2.2, "N2RCA", "ribbed slider in front of the wall", 0.8)),
    look=dict(type="switch", style="slide", position=0),
    dims=dict(
        slider_w=r(3.99),
        slider_h=r(3.99),
        slider_offset=r(1.43, "drawn in the lower place, PHONO"),
        rib_count=photo(4, "N2RCA", "ribs on the slider", 1),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.2,
        solids=[
            dict(box=[4.98, 8.47, 0.2], at=[0, 0, -0.9], colour="#030303"),
            dict(xy=rr(5.3, 8.8, 0.2), holes=[rr(4.98, 8.47, 0.1)], h=1.0, at=[0, 0, -0.9]),
        ]
        + [dict(box=[3.99, 3.99, 2.3], at=[0, 1.43, -0.8])]
        + [dict(box=[4.4, 0.45, 0.8], at=[0, 1.43 + 0.95 * k, 1.4]) for k in (-1.5, -0.5, 0.5, 1.5)],
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="matt black",
    motion=dict(kind="slide, two places", axis="z", travel_mm=r(2.86)),
    refs=[("RRD", "window and slider"), ("N2RCA", "both switches close up"), ("B6884", "switches on a real unit")],
    build=["Upright window with a ribbed black slider in its lower half."],
    standard="slide-switch-2-position",
)
P.part(
    "switch_torque",
    "MOTOR TORQUE switch",
    "switch",
    dict(w=r(9.46), hgt=r(4.98), protrude=photo(2.2, "N2RCA", "ribbed slider in front of the wall", 0.8)),
    look=dict(type="switch", style="slide", position=0),
    dims=dict(slider_w=r(4.98), slider_h=r(3.99), slider_offset=r(2.0, "drawn in the LOW place")),
    profile=dict(
        kind="solids",
        base="the wall",
        c="drw",
        src="RRD",
        tol=0.2,
        solids=[
            dict(box=[9.46, 4.98, 0.2], at=[0, 0, -0.9], colour="#030303"),
            dict(xy=rr(9.8, 5.3, 0.2), holes=[rr(9.46, 4.98, 0.1)], h=1.0, at=[0, 0, -0.9]),
            dict(box=[4.98, 3.99, 2.3], at=[-2.0, 0, -0.8]),
        ]
        + [dict(box=[0.5, 4.2, 0.8], at=[-2.0 + 1.2 * k, 0, 1.4]) for k in (-1.5, -0.5, 0.5, 1.5)],
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="matt black",
    motion=dict(kind="slide, two places: LOW, HIGH", axis="x", travel_mm=r(4.0)),
    refs=[("RRD", "window and slider"), ("N2RCA", "switch close up")],
    build=["Lying window with a ribbed black slider at its LOW end."],
    standard="slide-switch-2-position",
)
P.part(
    "ground_post",
    "Phono ground post",
    "terminal",
    dict(dia=r(7.96), protrude=photo(12.5, "N2RCA", "length against the width of the nut", 2)),
    look=dict(type="terminal", style="ground post"),
    dims=dict(
        thread_dia=r(2.98),
        nut_len=photo(5.5, "N2RCA", None, 1),
        star_washer_dia=photo(8.6, "N2RCA", None, 1),
        foot_dia=photo(6.0, "N2RCA", "black foot at the wall", 1),
    ),
    profile=dict(
        kind="solids",
        base="the wall",
        c="photo",
        src="N2RCA",
        tol=1,
        solids=[
            dict(cyl=[2.98, 12.3], colour="#c2c4c7", metal=True),
            dict(cyl=[6.0, 4.0], colour="#101011"),
            dict(cyl=[8.6, 0.7], at=[0, 0, 4.6], colour="#b9bbbe", metal=True),
            dict(
                rz=[[1.4, 5.6], [3.6, 5.6], [3.98, 6.0], [3.98, 10.6], [3.5, 11.1], [1.4, 11.1], [1.4, 5.6]],
                colour="#d0d2d4",
                metal=True,
            ),
        ]
        + [
            dict(
                box=[0.5, 0.5, 4.2],
                at=[round(3.98 * cos(rad(15 * k)), 3), round(3.98 * sin(rad(15 * k)), 3), 6.2],
                turn=15 * k,
                colour="#d0d2d4",
                metal=True,
            )
            for k in range(24)
        ],
    ),
    material="nickel plated brass",
    colour="#d0d2d4",
    finish="bright nickel, knurled",
    standard="phono-ground-terminal",
    refs=[("RRD", "knurled nut from behind"), ("N2RCA", "post, nut and star washer close up")],
    build=["Black foot, threaded pin, star washer, knurled nut."],
)
P.part(
    "fan",
    "Fan, 40 x 40 x 20 mm",
    "other",
    dict(
        w=est(40, "spare part list: DC fan 40 x 40 x 20 mm, 12 V", 0.5),
        d=est(40, "spare part list: DC fan 40 x 40 x 20 mm, 12 V", 0.5),
        h=est(20, "spare part list: DC fan 40 x 40 x 20 mm, 12 V", 0.5),
    ),
    look=dict(type="fan"),
    dims=dict(screw_pitch=photo(32, "N2REAR", "four screws round the grille", 1)),
    profile=dict(
        kind="solids",
        base="its outer side",
        solids=[dict(box=[40, 40, 20], r=3), dict(cyl=[38, 24], at=[0, 0, -2], cut=True), dict(cyl=[20, 15], at=[0, 0, 3])]
        + [
            dict(
                box=[15, 7, 1.2],
                at=[round(13 * cos(rad(51.4 * k)), 2), round(13 * sin(rad(51.4 * k)), 2), 12],
                turn=round(51.4 * k, 1),
            )
            for k in range(7)
        ],
    ),
    material="plastic",
    colour="#0a0a0b",
    finish="matt black",
    refs=[("FANSP", "spare fan"), ("RRD", "grille in front of it")],
    build=["Square frame with a round opening, hub and seven blades, just behind the slots of the rear panel."],
)

# ---- display bar ---------------------------------------------------------------------------------------------------------------
Y0, Z0, TH = (
    photo(-72.9, "B6882+DDTH+B6914", "mean of three solved pictures (-76.8 to -70.5); with it the published depth comes out", 3),
    photo(
        121.92,
        "B6882+B6914",
        "121.2 and 122.9; with it the lower lip lies flat on the top plate and the published height comes out",
        0.8,
    ),
    photo(30.0, "B6882+DDTH", "30.07 fitted; the front wall of the socket box is then upright", 0.5),
)
BX0, BW, BL = 120.1, 514.8, 92.49
P.plane(
    "screen",
    (BX0, float(Y0), float(Z0)),
    30.0,
    (BW, BL),
    "B6882+DDTH+TOPD",
    "the face of the display bar: glass panels, screens, VIEW keys",
    tol=1.0,
)
on_face = lambda u, v: (
    float(Y0) + u * cos(rad(30)) - v * sin(rad(30)),
    float(Z0) - u * sin(rad(30)) - v * cos(rad(30)),
)  # (along the face, into the bar) -> y, z of the unit
SKIN = [
    (0.58, 2.30),
    (0.83, 1.35),
    (1.73, 0.36),
    (3.03, 0.02),
    (75.78, 0.02),
    (81.27, 0.26),
    (82.15, 0.93),
    (83.49, 2.90),
    (84.19, 3.14),
    (92.49, 1.71),
    (93.13, 2.49),
    (92.83, 3.13),
    (92.69, 4.20),
    (89.48, 6.05),
    (87.31, 8.62),
    (87.42, 9.33),
    (91.59, 16.60),
    (91.75, 17.73),
    (90.79, 18.54),
    (84.18, 22.18),
    (8.49, 21.56),
    (2.63, 21.78),
    (0.98, 21.17),
    (0, 19.56),
]
BY, BZ = -36.0, 60.0  # own origin of the bar pieces: y -36, z 60 of the unit
own = lambda L: [[round(on_face(u, v)[0] - BY, 3), round(on_face(u, v)[1] - BZ, 3)] for u, v in L]
xb = lambda x: round(x - 377.5, 3)
rim = lambda q: [[2.2, 0.9], [80.4, 0.9], [80.4, 3.6], [2.2, 3.6]]


def uvbox(u0, u1, v0, v1):
    return own([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


HOUSE = [q for q in SKIN]
P.part(
    "bar_housing",
    "Display bar, housing",
    "chassis",
    dict(
        w=d(508.8, "between the end caps"),
        d=photo(92.0, "DASHL", "depth of the leaning bar in plan", 1),
        h=photo(62.0, "DASHL", "height of the leaning bar", 1),
    ),
    look=dict(type="case"),
    dims=dict(
        face_len=d(92.49, "rear upper edge to the tip of the lip"),
        thick=photo(22.2, "DASHL", "face to back", 0.5),
        glass_recess_from=d(4.9, "along the face"),
        glass_recess_to=d(80.3, "along the face"),
        groove_from=photo(81.3, "DASHL", None, 0.6),
        lip_from=photo(84.2, "DASHL", None, 0.6),
        lean_deg=TH,
    ),
    profile=dict(
        kind="solids",
        base="60 mm above the desk; y counts from -36 of the unit",
        c="photo",
        src="DASHL+TOPD",
        tol=0.5,
        section=dict(along_the_face_and_into_the_bar=[[a, b] for a, b in HOUSE]),
        solids=[
            dict(pts=own(HOUSE), d=508.8, turn=90),
            dict(pts=uvbox(4.9, 80.3, -3, 2.4), d=508.2, turn=90, cut=True),
            dict(pts=uvbox(10, 74, -3, 9), d=500, turn=90, cut=True),
        ],
    ),
    material="aluminium extrusion (est), powder coated",
    colour="#17181a",
    finish="fine matt black",
    refs=[
        ("DASHL", "end outline of the same bar"),
        ("B6932", "lip and groove in front of the glass"),
        ("B6875", "back of the bar"),
        ("DISPR", "the same bar from behind"),
    ],
    build=[
        "Pull the outline along x.",
        "Cut the shallow bed for the three glass panels.",
        "The rear lower corner is cut back so that the bar hooks over the rear edge of the case.",
    ],
    detail=["Maker mark on the rear upper wall: blank zone."],
    unknown=["whether the housing is one extrusion or a folded sheet"],
)
P.part(
    "bar_end",
    "Display bar, end cap",
    "panel",
    dict(w=d(3.0, "thin line across the ends of the bar", 0.4), d=photo(92.0, "DASHL", None, 1), h=photo(62.0, "DASHL", None, 1)),
    look=dict(type="case"),
    dims=dict(proud=photo(0.2, "DASHL", "its edge stands a little proud", 0.2)),
    profile=dict(
        kind="solids",
        base="60 mm above the desk; y counts from -36 of the unit",
        c="photo",
        src="DASHL",
        tol=0.5,
        solids=[dict(pts=own(HOUSE), d=3.0, turn=90)],
    ),
    material="plastic or sheet metal",
    colour="#1b1c1e",
    finish="fine matt black",
    refs=[("DASHL", "outline"), ("DET3", "right end of the bar"), ("B6914", "left end of the bar on a real unit")],
    build=["Flat cap with the outline of the bar, 3 mm thick, one at each end."],
)
KU = 42.13
hole_v = lambda x, dia, n=48: [[round(a + x, 3), round(b + KU - 42.625, 3)] for a, b in circle(dia, n)]
for i, n, w, keyx in (
    ("glass_side", "Glass panel, left and right", 164.64, -64.88),
    ("glass_middle", "Glass panel, middle", 174.36, None),
):
    scr = 4.61 if keyx else 0
    P.part(
        i,
        n,
        "lens",
        dict(w=d(w), d=d(74.73), h=est(2.0, "acrylic sheet, edge not visible", 0.8), corner_r=d(0.54)),
        look=dict(type="panel", style="gloss"),
        dims=dict(window_w=d(99.92), window_d=d(58.84), gap_to_next=d(2.25), **(dict(key_opening_dia=d(16.44)) if keyx else {})),
        profile=dict(
            kind="solids",
            base="bed of the housing",
            c="drw",
            src="TOPD",
            tol=0.2,
            solids=[
                dict(
                    xy=rr(w, 74.73, 0.54),
                    holes=[rr(99.7, 58.6, 0.2, 2, scr, -0.49)] + ([hole_v(keyx, 16.44)] if keyx else []),
                    h=2.0,
                )
            ],
        ),
        material="black acrylic",
        colour="#0b0c0e",
        finish="gloss, mirrors the room",
        refs=[
            ("TOPD", "three panels drawn face on"),
            ("DASH3", "joint between two panels"),
            ("DASH2", "right panel close up"),
            ("DISPF", "whole bar straight on"),
        ],
        build=[
            "Flat gloss sheet with the window" + (" and the round opening of the VIEW key." if keyx else "."),
            "Bed it flush with the housing; a dark joint of 2.25 mm to the next panel.",
        ],
        detail=(
            ["The right panel is the mirror image of the left one."]
            if keyx
            else ["Small maker mark below the window: blank zone."]
        ),
    )
P.part(
    "screen_bezel",
    "Screen frame, bevelled",
    "bezel",
    dict(w=d(99.92), d=d(58.84), h=photo(1.8, "DASH2", "the bevel leads down to the screen", 0.6)),
    look=dict(type="bezel"),
    dims=dict(window_w=d(94.69), window_d=d(53.66), bevel_w=d(2.6)),
    profile=dict(
        kind="solids",
        base="the screen",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[
            dict(
                pts=[[s * 49.8, 0], [s * 49.8, 1.8], [s * 47.35, 0.1], [s * 47.35, 0]],
                d=58.6,
                within=dict(pts=[[-29.3, 0], [29.3, 0], [29.3, 1.9], [-29.3, 1.9]], d=200, turn=90),
            )
            for s in (1, -1)
        ]
        + [dict(pts=[[s * 29.3, 0], [s * 29.3, 1.8], [s * 26.85, 0.1], [s * 26.85, 0]], d=99.6, turn=90) for s in (1, -1)],
    ),
    material="plastic or milled edge of the acrylic",
    colour="#5b5a5f",
    finish="satin mid grey, catches the light",
    refs=[("TOPD", "two nested rectangles"), ("DASH2", "bevel close up"), ("B6932", "bevel on a real unit")],
    build=["Four bevelled strips that lead 1.8 mm down from the glass to the screen, mitred corners."],
)
P.part(
    "lcd",
    "Colour screen",
    "display",
    dict(w=d(94.69), d=d(53.66), h=est(1.5, "module behind the frame", 0.8)),
    look=dict(type="display", style="lcd"),
    dims=dict(diagonal=d(108.8, "4.3 inch", 0.6)),
    material="LCD",
    colour="#1b2238",
    finish="gloss",
    light=dict(colour="#8fa2d8", where="whole screen"),
    refs=[
        ("DASH2", "right screen: track, wave form, effects"),
        ("DASH3", "middle and left screen"),
        ("M15", "what the screens can show"),
        ("B6932", "screen on a real unit"),
    ],
    build=[
        "Flat screen 1.8 mm below the glass.",
        "Show a neutral picture: track name, two wave forms, time, BPM ring; no maker mark.",
    ],
)
P.part(
    "view_ring",
    "Ring round a VIEW key",
    "bezel",
    dict(dia=d(15.72), h=est(2.0, "as thick as the glass", 0.8)),
    look=dict(type="bezel"),
    dims=dict(inner_dia=d(12.95)),
    profile=dict(
        kind="solids",
        base="bed of the housing",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=[[6.48, 0], [7.86, 0], [7.86, 1.95], [7.6, 2.1], [6.6, 2.1], [6.48, 1.95], [6.48, 0]])],
    ),
    material="plastic",
    colour="#141516",
    finish="satin black",
    refs=[("TOPD", "nested circles"), ("DASH2", "ring round the key"), ("B6927", "key on a real unit")],
    build=["Turned ring flush with the glass, 0.36 mm gap outside."],
)
P.part(
    "key_view",
    "VIEW key",
    "button",
    dict(dia=d(11.69), h=photo(0.6, "DASH2", "key against the glass", 0.4)),
    look=dict(type="button", style="round_icon", cap_color="#101112"),
    dims=dict(top_dia=d(10.75), frame_opening_dia=d(12.95)),
    profile=dict(
        kind="solids",
        base="the glass",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(rz=[[0, -1.8], [5.84, -1.8], [5.84, 0.2], [5.38, 0.6], [0, 0.6]])],
    ),
    material="plastic",
    colour="#101112",
    finish="satin black",
    motion=dict(kind="press", axis="square to the face", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("TOPD", "nested circles"), ("DASH2", "key close up"), ("DET1", "left key on a real unit")],
    build=["Low round key with a narrow bevel."],
)
# socket box: section in the mounted place (y, z), from the rear drawing and the straight photo of the box
BOXS = [
    (-12.4, 62.0),
    (-10.5, 60.5),
    (-5.3, 60.45),
    (-5.3, 27.8),
    (-6.3, 26.8),
    (-18.6, 27.25),
    (-21.4, 28.3),
    (-23.6, 30.4),
    (-41.4, 73.2),
    (-43.2, 76.6),
    (-44.8, 78.6),
    (-69.9, 92.9),
    (-72.0, 95.0),
    (-72.35, 97.3),
    (-66.0, 94.6),
]
box_ = [[round(y - BY, 3), round(z - 26.8, 3)] for y, z in BOXS]
FRONTB = [
    [xb(295.2), 1.0],
    [xb(296.8), 0],
    [xb(458.0), 0],
    [xb(459.6), 1.0],
    [xb(460.1), 3.6],
    [xb(462.84), 66.0],
    [xb(461.6), 70.6],
    [xb(293.0), 70.6],
    [xb(291.86), 66.0],
    [xb(294.6), 3.6],
]
SY = lambda zd: (
    -42.06 + (100.62 - zd) * 17.67 / 45.86,
    72.73 - (100.62 - zd) * 42.32 / 45.86,
)  # a height on the socket face of the rear drawing -> y, z of the unit
P.part(
    "socket_box",
    "Socket box on the back of the display bar",
    "chassis",
    dict(
        w=r(171.0, "x 291.9 to 462.8 at the top, 295.2 to 459.6 at the bottom"),
        d=photo(67.1, "B6875+RRD", "section worked out from the drawing and the photo", 2),
        h=photo(70.5, "B6875+RRD", None, 2),
    ),
    look=dict(type="case"),
    dims=dict(
        socket_face_lean_deg=photo(22.7, "B6875+RRD", "its lower edge comes forward", 2),
        underside_z=photo(26.8, "B6875+RRD", None, 1.5),
        bracket_opening_w=r(43.7),
        bracket_opening_d=photo(4.6, "B6875+RRD", None, 1),
        front_wall_y=photo(-5.3, "B6875+RRD", None, 2),
    ),
    profile=dict(
        kind="solids",
        base="26.8 mm above the desk; y counts from -36 of the unit",
        c="photo",
        src="B6875+RRD",
        tol=1.5,
        solids=[dict(pts=FRONTB, d=120, within=dict(pts=box_, d=300, turn=90))]
        + [dict(box=[43.7, 5.6, 30], at=[xb(x), round(-11.6 - BY, 2), -1.0], cut=True) for x in (323.85, 430.95)],
    ),
    material="plastic (est)",
    colour="#1a1b1d",
    finish="fine matt black, softly rounded edges",
    refs=[
        ("B6875", "back straight on, real unit"),
        ("RRD", "outline and folds"),
        ("B6884", "box from below on the case"),
        ("DISPR", "the same box from behind"),
    ],
    build=[
        "Body shared by the front outline and the side section.",
        "Round the outer edges 1 to 2 mm.",
        "Two openings in the level underside take the bracket arms.",
    ],
    detail=[
        "Upper face runs along the back of the bar, then a fold, then the socket face leaning 22.7 degrees, then the level underside.",
        "Five thin ribs stand in each opening.",
    ],
    unknown=["inner walls"],
)
P.part(
    "cable_clip",
    "Cable clip of the display box",
    "other",
    dict(w=r(13.5), hgt=r(22.0, "plate and hook"), protrude=photo(8.0, "B6875+B6884", "the hook holds two cables", 2)),
    look=dict(type="bracket"),
    dims=dict(plate_h=r(10.1, "upper part with the screw"), hook_h=r(11.7)),
    profile=dict(
        kind="solids",
        base="the socket face; the middle of plate and hook",
        c="photo",
        src="B6875",
        tol=1,
        solids=[
            dict(box=[13.5, 21.5, 1.2]),
            dict(
                pts=[
                    [0, 1.0],
                    [0.6, 5.6],
                    [2.2, 7.6],
                    [4.4, 8.0],
                    [7.8, 7.4],
                    [10.6, 5.2],
                    [10.9, 3.2],
                    [9.6, 3.0],
                    [9.0, 4.4],
                    [7.2, 6.2],
                    [4.4, 6.7],
                    [2.9, 6.4],
                    [1.9, 5.0],
                    [1.2, 1.0],
                ],
                d=13.5,
                turn=90,
            ),
        ],
    ),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    refs=[("RRD", "plate and hook"), ("B6875", "clip straight on"), ("B6884", "clip with two cables")],
    build=["Flat plate held by one cross screw, below it a hook that is open at the bottom."],
)
ARM = [
    (169.6, 13.0),
    (169.6, 15.5),
    (2.0, 15.5),
    (-3.2, 16.2),
    (-7.0, 18.7),
    (-9.2, 22.4),
    (-9.7, 26.5),
    (-9.7, 60.4),
    (-12.2, 60.4),
    (-12.2, 26.0),
    (-11.5, 21.0),
    (-8.6, 16.6),
    (-3.8, 13.7),
    (1.5, 13.0),
]
CORN = lambda u, v, r_, su, sv: [
    [
        round(u + su * (r_ - r_ * math.sin(rad(a))), 3) if False else round(u - su * r_ + su * r_ * cos(rad(a)), 3),
        round(v - sv * r_ + sv * r_ * sin(rad(a)), 3),
    ]
    for a in range(0, 91, 15)
]
ARMF = (
    CORN(19.85, 47.4, 8, 1, 1) + CORN(-19.85, 47.4, 8, -1, 1)[::-1] + [[-19.85, -1], [19.85, -1]]
)  # from behind: both upper corners
ARMU = (
    [[19.85, -20], [19.85, 161.6]] + CORN(19.85, 169.6, 8, 1, 1)[1:] + CORN(-19.85, 169.6, 8, -1, 1)[::-1] + [[-19.85, -20]]
)  # from above: both front corners
P.part(
    "bracket_arm",
    "Bracket arm that carries the display bar",
    "hinge",
    dict(
        w=r(39.7),
        d=photo(181.8, "B6884", "from the front end to the rear face", 2.5),
        h=photo(47.4, "N2REAR+B6884", "from its lower face to its top", 1.5),
    ),
    look=dict(type="bracket"),
    dims=dict(
        sheet=photo(2.5, "B6876", "upper edge seen from above", 0.8),
        bend_r_outer=photo(13, "B6884", "large round bend behind the case", 3),
        corner_r=photo(8, "N2REAR", "both upper and both front corners", 1),
        lower_face_z=r(13.0),
        top_z=photo(60.4, "N2REAR", None, 1),
        rear_face_y=photo(-12.2, "B6876", "camera height 702 mm", 1),
        front_end_y=photo(169.6, "B6884", None, 2),
        screw_y=photo(26, "B6884", "and 132", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="13 mm above the desk; y counts from the rear edge of the case",
        c="photo",
        src="B6884+N2REAR+RRD",
        tol=1.5,
        solids=[dict(pts=[[y, round(z - 13.0, 2)] for y, z in ARM], d=39.7, turn=90, within=dict(pts=ARMF, d=400))],
    ),
    material="steel sheet, powder coated",
    colour="#1c1d1f",
    finish="fine matt black",
    refs=[
        ("B6884", "both arms from below on a real unit"),
        ("N2REAR", "both arms from behind"),
        ("B6876", "upper ends behind the case, display taken off"),
        ("RRD", "arms and thumb screws"),
    ],
    build=[
        "Strip 39.7 mm wide, bent up behind the case with a 13 mm outer radius, all four corners rounded 8 mm.",
        "Two holes for the thumb screws.",
        "Slide its upper end into the opening of the socket box.",
    ],
    detail=["The manual draws the lower part only 19.4 mm wide; the photographed units have one width all along."],
)
P.part(
    "thumb_screw",
    "Thumb screw of the bracket arms",
    "screw",
    dict(dia=f(14.93, "knurled head"), h=f(10.9, "z 6.3 to 17.2")),
    look=dict(type="screw", style="thumb screw knurled"),
    dims=dict(head_h=f(4.99), collar_dia=f(8.97), collar_h=f(1.0), shaft_dia=f(5.38)),
    profile=dict(
        kind="solids",
        base="the underside of the case, head below",
        c="drw",
        src="FRD",
        tol=0.2,
        solids=[
            dict(cyl=[5.38, 5.0]),
            dict(cyl=[8.97, 1.1], at=[0, 0, 4.9]),
            dict(rz=[[0, 5.93], [7.1, 5.93], [7.46, 6.3], [7.46, 10.5], [7.0, 10.92], [0, 10.92]]),
        ]
        + [
            dict(box=[0.5, 0.5, 4.0], at=[round(7.45 * cos(rad(10 * k)), 3), round(7.45 * sin(rad(10 * k)), 3), 6.4], turn=10 * k)
            for k in range(36)
        ],
    ),
    material="brass, nickel plated",
    colour="#a8a596",
    finish="satin nickel, knurled",
    refs=[("FRD", "two thumb screws from the front"), ("B6884", "four on a real unit"), ("N2REAR", "heads under the arms")],
    build=["Knurled round head, thin collar, shaft through the arm into the case."],
)
P.part(
    "label_rating",
    "Rating label, underside",
    "label",
    dict(w=photo(128.5, "B6884", None, 2), d=photo(52, "B6884", None, 2), h=est(0.1, "printed foil", 0.05)),
    look=dict(type="label"),
    material="printed foil",
    colour="#e6e5df",
    finish="satin white, black print",
    refs=[("B6884", "label on a real unit"), ("B6884", "position on the raised middle")],
    build=[
        "Thin white rectangle on the raised middle of the underside.",
        "Leave marks and maker name blank; grey lines stand for the small print.",
    ],
)
P.part(
    "label_serial",
    "Serial number label, underside",
    "label",
    dict(w=photo(69.7, "B6884", None, 2), d=photo(15.7, "B6884", None, 1), h=est(0.1, "printed foil", 0.05)),
    look=dict(type="label"),
    material="printed foil",
    colour="#e6e5df",
    finish="satin white, black bars",
    refs=[("B6884", "bar code on a real unit"), ("B6884", "position in front of the vents")],
    build=["Thin white strip with black bars; no real number."],
)

# ---- where everything stands -----------------------------------------------------------------------------------------------
# lower panels of the front and rear wall
SCREW_F = [(49.9, 43.7), (298.0, 43.9), (457.3, 43.9), (706.4, 44.9)]
SCREW_R = [(705.6, 43.7), (457.7, 44.2), (299.3, 44.2), (49.6, 44.4), (84.8, 46.1), (84.6, 12.4)]
FOLD_F = [32.2, 160.3, 280.4, 298.0, 457.3, 475.3, 595.7, 723.9]
FOLD_R = [723.0, 595.4, 476.0, 457.9, 299.0, 281.3, 160.8, 32.2]
FRONT_KNOBS = (
    ("gain", "MIC1 GAIN", 122.94),
    ("bass", "MIC1 BASS", 147.84),
    ("treble", "MIC1 TREBLE", 172.71),
    ("contour", "XFADER CONTOUR", 377.5),
    ("blend", "CUE / PGM BLEND", 572.80),
    ("volume", "Headphone VOLUME", 607.84),
)
ASSIGN = ((3, 327.68), (1, 355.08), (2, 399.91), (4, 427.31))
FH = (
    [(x, 30.39, circle(13.95, 40)) for _, _, x in FRONT_KNOBS]
    + [(95.05, 30.39, circle(22.0)), (634.05, 30.39, circle(11.6, 32)), (653.47, 30.39, circle(7.47, 32))]
    + [(x, 29.40, rr(11.46, 7.47, 3.7, 8)) for x in (199.66, 590.21)]
    + [(x, 28.90, rr(11.46, 7.47, 3.7, 8)) for _, x in ASSIGN]
    + [(x, z, circle(5.96, 24)) for x, z in SCREW_F]
)
RCAX = (
    ("booth", "BOOTH OUT", 166.28),
    ("master", "MASTER OUT", 181.23),
    ("in3", "Input 3", 512.50),
    ("in1", "Input 1", 527.44),
    ("in2", "Input 2", 566.30),
    ("in4", "Input 4", 581.25),
)
RH = [
    (83.56, 28.48, circle(17.15, 40)),
    (122.44, 27.1, rr(27.0, 20.0, 2.0)),
    (202.15, 30.86, circle(20.0)),
    (229.05, 30.86, circle(20.0)),
    (490.58, 37.65, rr(12.95, 11.75, 0.3, 2)),
    (490.58, 20.42, rr(9.4, 11.4, 0.4, 2)),
    (540.89, 36.89, rr(5.3, 8.8, 0.2, 2)),
    (552.84, 36.89, rr(5.3, 8.8, 0.2, 2)),
    (602.66, 28.37, circle(22.0)),
    (625.58, 38.18, rr(9.8, 5.3, 0.2, 2)),
    (625.83, 20.92, circle(5.0, 24)),
]
RH += [(x, z, circle(8.4, 32)) for _, _, x in RCAX for z in (22.89, 36.84)] + [(x, z, circle(5.96, 24)) for x, z in SCREW_R]
RH += [
    (0, 0, simplify([[p[0], p[1]] for p in R[i].pts], 0.05))
    for i in ("C350", "C351", "C352", "C353", "C355", "C356", "C357", "C358", "C359")
]
wall(
    "panel_front",
    "Lower front panel",
    "front",
    FH,
    [
        ("FRD", "front wall, openings and words"),
        ("B6941", "left third of the front of a real unit"),
        ("B6942", "middle third"),
        ("B6943", "right third"),
        ("FRONTA", "edge of the pan round the panel"),
        ("N2FRONT", "the same wall of the NS7II"),
    ],
)
wall(
    "panel_rear",
    "Lower rear panel",
    "rear",
    RH,
    [
        ("RRD", "rear wall, openings and words"),
        ("B6944", "left third of the rear of a real unit"),
        ("B6945", "right third of the rear"),
        ("N2REAR", "the same wall of the NS7II"),
    ],
)

P.place("case_pan", "case.pan", W / 2, D / 2, 0.0, note="heights of its outline count from the desk")
P.place("panel_front", "case.panel_front", W / 2, YF - 1.2, PZ, face="front", parent="case.pan")
P.place("panel_rear", "case.panel_rear", W / 2, YR + 1.2, PZ, face="rear", parent="case.pan")

# ---- the two decks -----------------------------------------------------------------------------------------------------------
ORANGE = "#e0502c"
say = lambda t, x0, y0, x1, y1, src="TOPD", color=WHITE, face="top", **kw: P.text(
    t,
    [round(v, 2) for v in (x0, y0, x1, y1)],
    src,
    face=face,
    color=color,
    **({} if kw.get("on") or face != "top" else dict(level=0.02)),
    **kw,
)
bar = lambda x0, y0, x1, y1, src="TOPD", color=WHITE, face="top", **kw: P.print(
    "printed_line",
    [round(v, 2) for v in (x0, y0, x1, y1)],
    src,
    face=face,
    color=color,
    line_mm=round(min(abs(x1 - x0), abs(y1 - y0)), 2),
    **({} if kw.get("on") or face != "top" else dict(level=0.02)),
    **kw,
)
path = lambda pts, w, src="TOPD", color=WHITE, face="top", **kw: P.print(
    "printed_path",
    [
        round(min(p[0] for p in pts), 2),
        round(min(p[1] for p in pts), 2),
        round(max(p[0] for p in pts), 2),
        round(max(p[1] for p in pts), 2),
    ],
    src,
    face=face,
    color=color,
    line_mm=w,
    points=[[round(a, 2), round(b, 2)] for a, b in pts],
    **({} if kw.get("on") or face != "top" else dict(level=0.02)),
    **kw,
)


def inked(dr, b):
    """the filled dark shapes of the drawing inside a box: letters and signs"""
    return [
        q
        for q in dr.F.values()
        if q.get("fill") in ("#030404", "#030505")
        and q.get("stroke") is None
        and q["x0"] >= b[0]
        and q["y0"] >= b[1]
        and q["x1"] <= b[2]
        and q["y1"] <= b[3]
    ]


def box_of(dr, b):
    q = inked(dr, b)
    if not q:
        raise SystemExit(f"nothing is printed in {b}")
    return [min(a["x0"] for a in q), min(a["y0"] for a in q), max(a["x1"] for a in q), max(a["y1"] for a in q)]


def sign(what, b, dr=T, src="TOPD", color=WHITE, face="top", dx=0.0, flipx=False, **kw):
    """a drawn sign: every filled outline inside the box, as it is drawn"""
    q = inked(dr, b)
    if not q:
        raise SystemExit(f"no sign {what} in {b}")
    mid = (b[0] + b[2]) / 2
    m = lambda x: round((2 * mid - x if flipx else x) + dx, 2)
    L = [[[m(p[0]), round(p[1], 2)] for p in simplify([[p[0], p[1]] for p in a["pts"]], 0.03)] for a in q]
    r_ = [
        min(p[0] for o in L for p in o),
        min(p[1] for o in L for p in o),
        max(p[0] for o in L for p in o),
        max(p[1] for o in L for p in o),
    ]
    P.print(
        "printed_icon",
        r_,
        src,
        face=face,
        icon=what,
        color=color,
        outlines=L,
        **({} if kw.get("on") or face != "top" else dict(level=0.02)),
        **kw,
    )


def deck(s):
    left = s == "l"
    sec = "deck_left" if left else "deck_right"
    side = "left" if left else "right"
    word = "Left deck" if left else "Right deck"
    X = (lambda v: d(v)) if left else (lambda v: drw(round(755 - v, 2), "TOPD", MIRROR, 0.4))
    Yv = lambda v: d(v)
    at = lambda x, y: (X(x), Yv(y))
    sh = lambda x: 0.0 if left else 755 - 2 * x  # a word that belongs to a control at x moves with it, its letters stay in order
    n = lambda k: f"{sec}.{k}"

    def keyed(part, fr, id, x, y, name, label=None, **kw):
        cut(X(x), y, FRAMES[fr])
        P.place(fr, n("frame_" + id), X(x), Yv(y), float(H) - 2.0, parent="case." + sec)
        P.put(part, n(id), at(x, y), sec, f"{word}: {name}", **(dict(label=label) if label else {}), **kw)

    # effects
    fx = (("fx1", "FX 1"), ("fx2", "FX 2"), ("fx3", "FX 3"), ("beat", "BEAT"))
    fx = fx if left else fx[::-1]
    for (i, t), x in zip(fx, (156.82, 192.19, 227.56, 262.93)):
        xx = float(X(x))
        cut(xx, 27.90, circle(32.08, 72))
        P.place("fx_ring", n(i + "_ring"), X(x), d(27.90), float(H) - 1.5, parent="case." + sec)
        P.place(
            "fx_lens",
            n(i + "_lamps"),
            X(x),
            d(27.90),
            float(H) - 1.5,
            parent=n(i + "_ring"),
            note="eleven red windows in the slots of the ring",
        )
        P.put(
            "knob_fx",
            n(i + "_knob"),
            at(x, 27.90),
            sec,
            f"{word}: {t} encoder",
            manual_ref="mixer 29" if i == "beat" else "mixer 26 to 28",
        )
        keyed("key_fx", "frame_key", i, x, 52.83, t + " key", label=t)
        b = box_of(
            T,
            {
                "fx1": (149, 48, 164.5, 57.5),
                "fx2": (184.5, 48, 200, 57.5),
                "fx3": (220, 48, 235, 57.5),
                "beat": (255, 48, 271, 57.5),
            }[i],
        )
        c0 = {"fx1": 156.82, "fx2": 192.19, "fx3": 227.56, "beat": 262.93}[i]
        say(t, b[0] - c0 + xx, b[1], b[2] - c0 + xx, b[3], color=RED, on=n(i))
    say("MODE", 274.06 + sh(277.6), 51.64, 281.15 + sh(277.6), 53.99, color=ORANGE)
    # hot cues
    for k, y in enumerate((169.38, 188.81, 208.23, 227.64, 247.07), 1):
        keyed("key_hotcue", "frame_key", f"hotcue_{k}", 269.92, y, f"HOT CUE {k}", label=str(k))
        b = box_of(T, (262.5, y - 3.4, 277.3, y + 3.4))
        say(str(k), b[0] + sh(269.92), b[1], b[2] + sh(269.92), b[3], color=RED, on=n(f"hotcue_{k}"))
    say("HOT CUE", 264.49 + sh(269.92), 159.96, 275.34 + sh(269.92), 162.31)
    # parameter keys
    for i, y, b in (("param_up", 299.15, (53, 295, 64, 303)), ("param_down", 318.58, (53, 314.5, 64, 322.8))):
        keyed("key_param", "frame_key", i, 58.69, y, "PARAMETER 1 " + ("▶" if i == "param_up" else "◀"))
        sign("arrow", b, color="#2a2a2c", dx=sh(58.69), on=n(i))
    px = 0.0 if left else 755 - (47.94 + 69.44)
    say("PARAMETER 1", 47.94 + px, 307.69, 65.17 + px, 310.0)
    say("(2)", 66.31 + px, 307.37, 69.44 + px, 310.5, color=ORANGE)
    mir = lambda pts: pts if left else [[755 - a, b] for a, b in pts]
    path(mir([[69.96, 299.15], [71.53, 299.15], [71.53, 318.57], [69.96, 318.57]]), 0.36)
    path(mir([[71.54, 309.11], [83.98, 309.11]]), 0.36)
    path(mir([[85.55, 294.41], [83.98, 294.41], [83.98, 357.67], [85.55, 357.67]]), 0.36)
    # pitch bend
    for i, x, t in (("bend_minus", 26.31 if left else 48.72, "−"), ("bend_plus", 48.72 if left else 26.31, "+")):
        keyed("key_bend", "frame_key", i, x, 353.04, "PITCH BEND " + t, label=t)
        xx = float(X(x))
        say(t, xx - 1.75, 351.48 if t == "+" else 352.90, xx + 1.75, 354.99 if t == "+" else 353.58, color=RED, on=n(i))
    say("PITCH", 29.97 + sh(37.55), 343.77, 37.31 + sh(37.55), 346.12)
    say("BEND", 38.55 + sh(37.55), 343.81, 45.13 + sh(37.55), 346.09)
    # pad modes
    modes = (("cues", "CUES"), ("autoroll", "AUTO/ROLL"), ("loop", "LOOP"), ("sampler", "SAMPLER"), ("slicer", "SLICER"))
    mx5 = (97.04, 124.69, 152.34, 179.99, 207.64)
    for k, (i, t) in enumerate(modes):
        x = mx5[k] if left else 755 - mx5[4 - k]
        b = box_of(T, (mx5[k] - 9.4, 275, mx5[k] + 9.4, 282))
        cut(x, 278.46, FRAMES["frame_mode"])
        g = (lambda v: d(v)) if left else (lambda v: drw(round(v, 2), "TOPD", MIRROR, 0.4))
        P.place("frame_mode", n("frame_mode_" + i), g(x), d(278.46), float(H) - 2.0, parent="case." + sec)
        P.put("key_mode", n("mode_" + i), (g(x), d(278.46)), sec, f"{word}: pad mode {t}", label=t)
        say(t, b[0] - mx5[k] + x, b[1], b[2] - mx5[k] + x, b[3], color="#c9242b", on=n("mode_" + i))
    say("PAD MODE", 145.84 + sh(152.34), 286.26, 158.84 + sh(152.34), 288.58)
    # transport
    keyed("key_sync", "frame_sync", "sync", 262.93, 278.46, "SYNC", label="SYNC")
    say("SYNC", 256.93 + sh(262.93), 276.17, 268.93 + sh(262.93), 280.36, color=RED, on=n("sync"))
    say("SYNC OFF", 256.70 + sh(262.93), 285.55, 269.19 + sh(262.93), 287.90, color=ORANGE)
    keyed("key_cue", "frame_transport", "cue", 262.93, 308.25, "CUE", label="CUE")
    say("CUE", 257.26 + sh(262.93), 305.31, 268.61 + sh(262.93), 310.79, color=RED, on=n("cue"))
    keyed("key_play", "frame_transport", "play", 262.93, 345.51, "PLAY / PAUSE", cap_icon="play_pause")
    sign("play / pause", (255, 340, 271, 351), color="#f2f2f2", dx=sh(262.93), on=n("play"))
    say("STUTTER", 257.14 + sh(262.93), 360.04, 268.75 + sh(262.93), 362.39, color=ORANGE)
    # pads
    for k in range(8):
        x, y = (100.78, 135.17, 169.75, 204.12)[k % 4], (308.85, 343.23)[k // 4]
        cut(X(x), y, rr(28.6, 28.6, 0.7))
        P.put(
            "pad",
            n(f"pad_{k + 1 if left else (4 - k % 4) + 4 * (k // 4)}"),
            at(x, y),
            sec,
            f"{word}: pad {k + 1 if left else (4 - k % 4) + 4 * (k // 4)}",
        )
    # beat grid, tap, slip, range, touch, shift
    keyed("key_tap", "frame_tap", "tap", 26.31, 60.33, "TAP", label="TAP")
    say("TAP", 23.33 + sh(26.31), 58.89, 29.18 + sh(26.31), 61.76, color=RED, on=n("tap"))
    g = 0.0 if left else 695.8 - 45.24
    for i, x, t in (("grid_adjust", 45.24, "ADJUST"), ("grid_slip", 59.19, "SLIP")):
        xx = round(x + g, 2)
        xt = (
            d(xx)
            if left
            else drw(xx, "TOPD", "as the left deck, ADJUST stays at the left; checked on the picture from above", 0.4)
        )
        cut(xx, 60.30, FRAMES["frame_small"])
        P.place("frame_small", n("frame_" + i), xt, d(60.30), float(H) - 2.0, parent="case." + sec)
        P.put("key_adjust", n(i), (xt, d(60.30)), sec, f"{word}: BEAT GRID {t}", label=t)
        P.print(
            "printed_dots",
            [round(xx - 1.5, 2), 58.80, round(xx + 1.5, 2), 61.80],
            "TOPD",
            points=[[xx, 60.30]],
            dot_mm=2.99,
            color=RED,
            on=n(i),
        )
    say("BEAT GRID", 45.78 + g, 47.19, 58.72 + g, 49.54)
    path([[39.4 + g, 50.0], [39.4 + g, 48.4], [44.9 + g, 48.4]], 0.45)
    path([[59.6 + g, 48.4], [65.0 + g, 48.4], [65.0 + g, 50.0]], 0.45)
    say("ADJUST", 40.36 + g, 51.07, 50.10 + g, 53.42)
    say("SLIP", 56.39 + g, 51.07, 61.98 + g, 53.42)
    say("SET", 42.88 + g, 67.09, 47.64 + g, 69.44, color=ORANGE)
    say("CLEAR", 55.21 + g, 67.09, 63.25 + g, 69.44, color=ORANGE)
    for i, y, t in (("slip_mode", 137.05, "SLIP MODE"), ("range", 162.95, "RANGE")):
        keyed("key_slipmode", "frame_dot", i, 26.31, y, t, label=t)
        xx = float(X(26.31))
        P.print(
            "printed_dots",
            [round(xx - 1.5, 2), y - 1.5, round(xx + 1.5, 2), y + 1.5],
            "TOPD",
            points=[[round(xx, 2), y]],
            dot_mm=2.99,
            color=RED,
            on=n(i),
        )
    e = sh(26.31)
    say("REVERSE", 20.61 + e, 115.74, 31.84 + e, 118.08)
    say("BLEEP", 22.53 + e, 79.52, 30.18 + e, 81.81)
    say("SLIP", 23.59 + e, 124.95, 29.18 + e, 127.30)
    say("MODE", 22.83 + e, 127.76, 30.01 + e, 130.11)
    say("MOTOR", 21.93 + e, 143.96, 30.84 + e, 146.31, color=ORANGE)
    say("OFF", 24.21 + e, 146.77, 28.49 + e, 149.12, color=ORANGE)
    say("RANGE", 22.17 + e, 153.65, 30.48 + e, 156.0)
    say("MASTER", 21.16 + e, 169.80, 31.61 + e, 172.15, color=ORANGE)
    say("TEMPO", 21.86 + e, 172.61, 30.66 + e, 174.96, color=ORANGE)
    e = sh(274.39)
    if left:
        keyed("key_touch", "frame_tap", "touch", 274.39, 138.0, "TOUCH", label="TOUCH")
        sign("hand with a T", (270.4, 134.4, 278.2, 142.0), color=RED, on=n("touch"))
        say("TOUCH", 269.97, 126.75, 278.65, 129.09)
        say("TOUCH LOCK", 266.19, 146.79, 282.64, 149.13, color=ORANGE)
    else:
        keyed("key_touch", "frame_tap", "filter_roll", 274.39, 138.0, "FILTER ROLL", label="FILTER ROLL")
        say("FILTER ROLL", 480.61 - 8.75, 126.75, 480.61 + 8.75, 129.09)
        say("FILTER FX", 480.61 - 6.9, 146.79, 480.61 + 6.9, 149.13, color=ORANGE)
        say("FX", 480.61 - 1.6, 134.9, 480.61 + 1.6, 137.2, color=RED, on=n("filter_roll"))
    keyed("key_shift", "frame_shift", "shift", 262.93, 94.64, "SHIFT", label="SHIFT")
    say("SHIFT", 258.35 + sh(262.93), 93.27, 267.23 + sh(262.93), 96.14, color=RED, on=n("shift"))
    xx = float(X(262.93))
    P.print(
        "printed_arc",
        [round(xx - 6.4, 2), 88.24, round(xx + 6.4, 2), 101.04],
        "TOPD",
        centre=[round(xx, 2), 94.64],
        r_outer=6.4,
        w_centre=0.45,
        w_ends=0.45,
        arcs=[dict(a0=-180, a1=180)],
        color=RED,
        on=n("shift"),
    )
    # start and stop time
    for i, x, y, t in (("start_time", 80.07, 73.25, "START TIME"), ("stop_time", 61.18, 91.65, "STOP TIME")):
        cut(X(x), y, FRAMES["frame_time"])
        P.place("frame_time", n("frame_" + i), X(x), d(y), float(H) - 2.0, parent="case." + sec)
        P.put("knob_time", n(i), at(x, y), sec, f"{word}: {t}", label=t)
    e = sh(80.07)
    say("START TIME", 72.5 + e, 61.5, 87.66 + e, 63.85)
    say("+", 88.74 + e, 75.55, 90.84 + e, 77.65)
    bar(69.3 + e, 76.45, 71.3 + e, 76.85)
    e = sh(61.18)
    say("STOP TIME", 54.29 + e, 79.98, 68.02 + e, 82.33)
    say("+", 69.76 + e, 94.0, 71.86 + e, 96.11)
    bar(50.3 + e, 94.9, 52.3 + e, 95.3)
    # strip search
    cut(X(67.66), 26.66, rr(99.23, 23.51, 1.8))
    P.place("strip_tray", n("strip_tray"), X(67.66), d(26.66), float(H) - td - 1.0, parent="case." + sec)
    P.put(
        "touch_strip",
        n("strip"),
        (X(67.66), d(28.90)),
        sec,
        f"{word}: STRIP SEARCH",
        label="STRIP SEARCH",
        z_base=round(float(H) - td, 2),
    )
    P.put(
        "strip_lamps",
        n("strip_lamps"),
        (X(67.66), d(LEDY)),
        sec,
        f"{word}: STRIP SEARCH lamps",
        z_base=round(float(H) + LIP - (LEDY - 15.36) * math.tan(rad(SL)), 2),
        tilt_deg=round(SL, 1),
    )
    say("STRIP SEARCH", 58.36 + sh(67.66), 11.08, 77.0 + sh(67.66), 13.43)
    sign("triangle to the left", (54.5, 10.5, 57.8, 14), dx=sh(67.66))
    sign("triangle to the right", (77.4, 10.5, 81.0, 14), dx=sh(67.66))
    # bleep lever
    cut(X(26.25), 98.83, FRAMES["frame_bleep"])
    P.place("frame_bleep", n("frame_bleep"), X(26.25), d(98.83), float(H) - 2.0, parent="case." + sec)
    P.put("lever_bleep", n("bleep"), at(26.25, 98.83), sec, f"{word}: BLEEP / REVERSE lever", label="BLEEP", sublabel="REVERSE")
    # deck layer keys
    for s2, num_l, num_r in (("a", 3, 2), ("b", 1, 4)):
        q = s2 if left else ("b" if s2 == "a" else "a")  # the mirrored place takes the mirrored key
        c0, c1, c3 = T[LAYER[q][0]], T[LAYER[q][1]], T[LAYER[q][3]]
        no = {"a": 3, "b": 1}[q] if left else {"a": 4, "b": 2}[q]
        xs = [float(c.x) if left else 755 - float(c.x) for c in (c0, c1, c3)]
        shape = q if left else ("b" if q == "a" else "a")
        g = (lambda v: d(round(v, 2))) if left else (lambda v: drw(round(v, 2), "TOPD", MIRROR, 0.4))
        cut(xs[0], c0.y, FRAMES["frame_layer_" + shape])
        P.place(
            "frame_layer_" + shape,
            n(f"frame_layer_{no}"),
            g(xs[1]),
            d(round(float(c1.y), 2)),
            float(H) - 2.0,
            parent="case." + sec,
        )
        P.put(
            "key_layer_" + shape,
            n(f"layer_{no}"),
            (g(xs[2]), d(round(float(c3.y), 2))),
            sec,
            f"{word}: deck layer {no}",
            label=str(no),
        )
        b = box_of(T, (64, 238, 80, 254)) if q == "a" else box_of(T, (224, 238, 241, 254))
        mid = (b[0] + b[2]) / 2 if left else 755 - (b[0] + b[2]) / 2
        wd = 1.03 if no == 1 else 1.95
        say(str(no), mid - wd, b[1], mid + wd, b[3], color="#dfe6ff" if no in (1, 2) else RED, on=n(f"layer_{no}"))
    # pitch
    cy = (float(PY0) + float(PY1)) / 2
    cut(X(26.30), cy, rr(5.78, float(PY1 - PY0), 0.5))
    P.place("frame_pitch", n("frame_pitch"), X(26.30), d(round(cy, 2)), float(H) - 2.0, parent="case." + sec)
    xx = float(X(26.30))
    py = 295.95
    P.put(
        "cap_pitch",
        n("pitch"),
        (X(26.30), d(py)),
        sec,
        f"{word}: pitch fader",
        slot=dict(x=round(xx, 2), y0=round(float(PY0) + 1.5, 2), y1=round(float(PY1) - 1.5, 2), w=2.79),
        label="PITCH",
    )
    P.place("lever_pitch", n("pitch_lever"), X(26.30), d(py), H, parent=n("pitch"))
    for k in range(21):
        y = round(195.35 + (294.82 - 195.35) / 18 * k, 2)
        if k > 18:
            break
        big = k in (0, 9, 18)
        h2, a, b2 = (0.35, 13.22, 39.40) if big else (0.135, 14.68, 38.13)
        for x0, x1 in ((a, 23.42 if big else 23.61), (29.2, b2)):
            if k == 18 and x0 > 20:
                continue
            if k == 18:
                x1 = 39.4
            u = sorted((x0, x1)) if left else sorted((755 - x0, 755 - x1))
            bar(u[0], y - h2, u[1], y + h2)
    for t, x0, y0, x1, y1 in (
        ("−%", 35.22, 192.47, 39.39, 194.3),
        ("0%", 49.04, 243.78, 53.87, 246.39),
        ("+%", 35.22, 295.88, 39.39, 297.7),
    ):
        say(t, *((x0, y0, x1, y1) if left else (755 - x1, y0, 755 - x0, y1)))
    a0 = T["F3044"]
    cut(X(a0.x), a0.y, UP)
    P.put(
        "lens_arrow",
        n("takeover_up"),
        (X(round(float(a0.x), 2)), d(round(float(a0.y), 2))),
        sec,
        f"{word}: soft takeover lamp, move the fader to the rear",
        z_base=round(float(H) - 1.2, 2),
    )
    ya = 2 * 245.09 - float(a0.y)
    cut(X(a0.x), ya, [[a, -b] for a, b in UP])
    P.put(
        "lens_arrow",
        n("takeover_down"),
        (X(round(float(a0.x), 2)), d(round(ya, 2))),
        sec,
        f"{word}: soft takeover lamp, move the fader to the front",
        z_base=round(float(H) - 1.2, 2),
        rot_deg=180,
    )
    c0 = T["C238"]
    cut(X(c0.x), c0.y, rr(float(c0.w), float(c0.h), 0.6))
    P.put(
        "lens_zero",
        n("pitch_zero"),
        (X(round(float(c0.x), 2)), d(round(float(c0.y), 2))),
        sec,
        f"{word}: pitch 0 % lamp",
        z_base=round(float(H) - 1.2, 2),
    )
    # platter group
    x = float(AX) if left else 755 - float(AX)
    y = float(AY)
    xa = AX if left else drw(round(x, 2), "TOPD", MIRROR, 0.4)
    up = lambda h: round(float(H) + h, 2)
    cut(x, y, circle(206.73, 144))
    P.place("platter_ring", n("platter_ring"), xa, AY, up(-2.0), parent="case." + sec)
    P.put("platter", n("platter"), (xa, AY), sec, f"{word}: motorized platter")
    for part_, h, note in (
        ("motor_plate", 64.5, "floor of the well, hidden under the platter"),
        ("motor_disc", 67.1, "hidden under the platter"),
    ):
        P.place(part_, n(part_), xa, AY, h, parent="case." + sec, note=note)
    P.place("platter_field", n("platter_field"), xa, AY, up(14.58), parent=n("platter"))
    P.place("slipmat", n("slipmat"), xa, AY, up(14.88), parent=n("platter"))
    P.place("vinyl", n("vinyl"), xa, AY, up(15.37), parent=n("platter"))
    P.place("vinyl_label", n("vinyl_label"), xa, AY, up(17.36), parent=n("vinyl"))
    P.place("adapter_45", n("adapter"), xa, AY, 89.3, parent=n("platter"))
    P.place("adapter_hub", n("adapter_hub"), xa, AY, 93.2, parent=n("adapter"))
    P.place("spindle", n("spindle"), xa, AY, H, parent=n("motor_disc"))
    P.place(
        "adapter_screw",
        n("adapter_screw"),
        xa,
        round(y + 3.1, 2),
        96.8,
        parent=n("adapter_hub"),
        axis=(0, 1, 0),
        note="set screw in the side of the hub, toward the player",
    )
    for j, (a, b) in enumerate(((111.7, 96.0), (191.6, 95.8), (71.0, 165.0), (231.0, 165.2), (111.6, 234.0), (191.5, 234.0)), 1):
        P.place(
            "screw_motor",
            n(f"motor_screw_{j}"),
            photo(round(a + x - float(AX), 2), "B6876", None, 1.0),
            photo(b, "B6876", None, 1.0),
            66.0,
            face="top",
            parent=n("motor_plate"),
        )
    for j, (a, b) in enumerate(((102.3, 115.6), (200.4, 115.8), (102.0, 213.5), (200.0, 213.5)), 1):
        P.place(
            "screw_motor_small",
            n(f"motor_screw_small_{j}"),
            photo(round(a + x - float(AX), 2), "B6876", None, 1.0),
            photo(b, "B6876", None, 1.0),
            66.0,
            face="top",
            parent=n("motor_plate"),
        )
    P.place(
        "screw_case",
        n("well_screw"),
        photo(round(151.8 + x - float(AX), 2), "B6876", None, 1.0),
        photo(95.6, "B6876", None, 1.0),
        61.0,
        face="top",
        parent=n("motor_plate"),
        note="the one case screw in the floor of the well",
    )
    # screws of the plate
    for j, (a, b) in enumerate(
        (
            (96.4, 68.8),
            (208.5, 68.8),
            (257.1, 125.6),
            (251.4, 218.4),
            (208.5, 262.9),
            (96.4, 262.9),
            (52.8, 216.8),
            (47.1, 123.7),
            (278.9, 83.1),
            (278.9, 262.9),
            (8.7, 111.4),
            (8.7, 266.6),
            (78.7, 325.8),
            (226.1, 325.8),
        ),
        1,
    ):
        cut(X(a), b, circle(5.96, 24))
        P.place("screw_case", n(f"screw_{j}"), X(a), d(b), H - 5.0, face="top", parent="case." + sec)


frame_round(
    "frame_time",
    "Ring round START TIME and STOP TIME",
    d(16.64),
    d(15.97),
    d(13.57),
    [("TOPD", "nested circles"), ("N2TIME", "both knobs close up"), ("DET1", "both knobs of the right deck")],
)
deck("l")
deck("r")

# ---- mixer ---------------------------------------------------------------------------------------------------------------------
for i, x, t in (("booth", 314.74, "BOOTH"), ("master", 440.33, "MASTER")):
    cut(x, 33.78, circle(19.63))
    P.put("knob_level", "mixer." + i, (d(x), d(33.78)), "mixer", t + " level", label=t)
for t, *b in (("BOOTH", 310.60, 45.55, 318.84, 47.90), ("MASTER", 435.12, 45.54, 445.58, 47.89)):
    say(t, *b)


def tick(i, dx=0.0, dy=0.0, dr=T, src="TOPD", face="top"):
    """one drawn stroke, moved to another control"""
    o = [[round(q[0] + dx, 2), round(q[1] + dy, 2)] for q in simplify([[q[0], q[1]] for q in dr[i].pts], 0.03)]
    P.print(
        "printed_icon",
        [min(q[0] for q in o), min(q[1] for q in o), max(q[0] for q in o), max(q[1] for q in o)],
        src,
        face=face,
        icon="end mark",
        color=WHITE,
        outlines=[o],
        **(dict(level=0.02) if face == "top" else {}),
    )


for x in (314.74, 440.33):
    e = x - 314.74
    say("MIN", 304.45 + e, 43.84, 307.82 + e, 45.44)
    say("MAX", 322.02 + e, 43.85, 326.02 + e, 45.44)
    tick("F8379", e)
    tick("F8380", e)
boxed = lambda no, x0, y0, x1, y1, digit, w, src="TOPD", face="top", color=WHITE: (
    P.print(
        "printed_frame",
        [round(v, 2) for v in (x0 + w / 2, y0 + w / 2, x1 - w / 2, y1 - w / 2)],
        src,
        face=face,
        color=color,
        line_mm=w,
        corner_r=round(0.13 * (x1 - x0), 2),
        **(dict(level=0.02) if face == "top" else {}),
    ),
    say(str(no), *digit, src=src, face=face, color=color),
)  # a figure in a rounded frame
cut(377.51, 22.41, circle(20.92))
P.put("knob_scroll", "mixer.scroll", (d(377.51), d(22.41)), "mixer", "Scroll knob, push to load")
for i, x, y, t, box_ in (
    ("back", 349.15, 22.42, "BACK", (344.92, 21.0, 353.15, 23.87)),
    ("fwd", 405.95, 22.42, "FWD", (402.61, 21.04, 409.19, 23.83)),
    ("crates", 349.15, 42.84, "CRATES", (343.21, 41.42, 354.86, 44.29)),
    ("prepare", 377.59, 42.84, "PREPARE", (370.89, 41.52, 384.04, 44.19)),
    ("files", 405.95, 42.84, "FILES", (401.91, 41.42, 409.88, 44.29)),
    ("load_a", 349.15, 63.26, "LOAD A", (343.67, 61.85, 354.57, 64.72)),
    ("load_prepare", 377.59, 63.26, "LOAD PREPARE", None),
    ("load_b", 405.95, 63.26, "LOAD B", (400.52, 61.85, 411.28, 64.72)),
):
    cut(x, y, rr(16.94, 8.97, 0.5))
    P.put("key_browse", "mixer." + i, (d(x), d(y)), "mixer", t + " key", label=t)
    if box_:
        say(t, *box_, color=RED, on="mixer." + i)
    else:
        say("LOAD", 373.90, 60.35, 381.17, 63.09, color=RED, on="mixer." + i)
        say("PREPARE", 370.98, 63.55, 384.12, 66.21, color=RED, on="mixer." + i)
for t, *b in (
    ("+KEY", 345.3, 27.98, 353.0, 30.01),
    ("+ALBUM", 401.01, 27.98, 410.70, 30.04),
    ("+SONG", 345.15, 48.28, 353.0, 50.37),
    ("+ARTIST", 372.59, 48.28, 382.43, 50.37),
    ("+BPM", 402.58, 48.34, 409.31, 50.37),
    ("VIEW", 320.39, 55.79, 327.03, 58.07),
):
    say(t, *b, color=ORANGE)
say("VIEW", 374.18, 34.63, 380.81, 36.91)
path([[341.2, 37.4], [341.2, 35.75], [373.2, 35.75]], 0.4)
path([[381.8, 35.75], [413.9, 35.75], [413.9, 37.4]], 0.4)
cut(314.7, 57.0, circle(8.87))
P.put("key_panel", "mixer.panel", (d(314.7), d(57.0)), "mixer", "PANEL / VIEW key", label="PANEL", sublabel="VIEW")
say("PANEL", 301.04, 55.79, 309.06, 58.07)
P.print("printed_dots", [313.2, 55.5, 316.2, 58.5], "TOPD", points=[[314.7, 57.0]], dot_mm=2.99, color=RED, on="mixer.panel")
for i, x, t, b in (("fx_a", 433.4, "A", (432.22, 55.20, 434.55, 58.37)), ("fx_b", 447.4, "B", (446.42, 55.20, 448.37, 58.37))):
    cut(x, 56.8, circle(8.97))
    P.put("key_fxab", "mixer.master_" + i, (d(x), d(56.8)), "mixer", "MASTER FX " + t, label=t)
    say(t, *b, color=RED, on="mixer.master_" + i)
say("MASTER FX", 433.15, 62.60, 447.59, 64.95)
cut(377.51, 78.20, rr(67.65, 4.98, 0.4))
P.put(
    "meter_bpm",
    "mixer.bpm_meter",
    (d(377.51), d(78.20)),
    "mixer",
    "BPM meter",
    z_base=round(float(H) - 0.97, 2),
    label="BPM METER",
)
say("BPM METER", 369.92, 72.08, 385.22, 74.36)
for i, x in (("l", 372.52), ("r", 382.52)):
    cut(x, 145.45, rr(4.98, 67.65, 0.4))
    P.put(
        "meter_channel",
        "mixer.master_meter_" + i,
        (d(x), d(145.45)),
        "mixer",
        f'Master level meter, {"left" if i == "l" else "right"}',
        z_base=round(float(H) - 0.97, 2),
    )
say("MASTER", 372.36, 180.53, 382.81, 182.87)
cut(378.0, 187.8, rr(5.78, 2.69, 0.3))
P.put("lens_usb", "mixer.usb_lamp", (d(377.95), d(187.8)), "mixer", "USB lamp", label="USB", z_base=round(float(H) - 1.2, 2))
say("USB", 375.04, 190.22, 380.04, 192.56)
FADE = {}
for c, x, mxp in ((3, 314.74, 301.28), (1, 356.58, 343.13), (2, 398.40, 411.88), (4, 440.28, 453.73)):
    e = x - 314.74
    n = f"mixer.ch{c}_"
    for i, dx, t, b in (("fx_a", -7.0, "A", (306.56, 93.08, 308.89, 96.25)), ("fx_b", 7.0, "B", (320.70, 93.08, 322.65, 96.25))):
        cut(x + dx, 94.6, circle(8.97))
        P.put("key_fxab", n + i, (d(round(x + dx, 2)), d(94.6)), "mixer", f"Channel {c}: FX assign {t}", label=t)
        say(t, b[0] + e, b[1], b[2] + e, b[3], color=RED, on=n + i)
    say("FX", 313.37 + e, 99.08, 316.28 + e, 101.37)
    for i, y, t, b in (
        ("gain", 113.1, "GAIN", (311.78, 122.74, 317.63, 125.09)),
        ("treble", 138.0, "TREBLE", (310.05, 147.18, 319.34, 149.47)),
        ("mid", 162.9, "MID", (312.44, 172.12, 317.10, 174.41)),
        ("bass", 187.8, "BASS", (311.46, 197.0, 318.03, 199.34)),
    ):
        cut(x, y, circle(14.94))
        P.put("knob_eq", n + i, (d(x), d(y)), "mixer", f"Channel {c}: {t}", label=t)
        say(t, b[0] + e, b[1], b[2] + e, b[3])
        k = {"gain": 119.29, "treble": 143.69, "mid": 168.60, "bass": 193.51}[i]
        say("MIN", 306.08 + e, k + 1.3, 309.46 + e, k + 2.9)
        say("MAX", 320.27 + e, k + 1.3, 324.27 + e, k + 2.9)
        tick("F8796", e, k - 119.29)
        tick("F8797", e, k - 119.29)
        if i != "gain":
            bar(314.38 + e, k - 14.83 if i == "treble" else k - 14.83, 315.09 + e, k - 12.41)
    cut(x, 215.2, circle(19.63))
    P.put("knob_filter", n + "filter", (d(x), d(215.2)), "mixer", f"Channel {c}: FILTER", label="FILTER")
    say("FILTER", 310.80 + e, 226.93, 318.81 + e, 229.22)
    bar(314.30 + e, 203.11, 315.19 + e, 206.19)
    say("LOW", 304.12 + e, 225.20, 307.83 + e, 226.77)
    say("HI", 321.99 + e, 225.18, 323.62 + e, 226.77)
    tick("F8430", e)
    tick("F8431", e)
    cut(x - 9.96, 237.1, circle(8.87))
    P.put("key_pfl", n + "cue", (d(round(x - 9.96, 2)), d(237.1)), "mixer", f"Channel {c}: headphone cue")
    sign("headphones", (302.5, 235, 307.2, 239.3), color=RED, dx=e, on=n + "cue")
    cut(x + 9.97, 237.1, rr(12.55, 6.58, 3.28, 8))
    P.place("toggle_well", n + "input_well", d(round(x + 9.97, 2)), d(237.1), float(H) - 1.45, parent="case.mixer")
    P.put("toggle_input", n + "input", (d(round(x + 9.97, 2)), d(237.1)), "mixer", f"Channel {c}: input PC / MIC2 / LINE")
    for t, *b in (
        ("PC", 318.32, 241.44, 320.57, 243.14),
        ("MIC2", 322.41, 241.44, 327.02, 243.14),
        ("LINE", 328.77, 241.47, 332.63, 243.12),
    ):
        say(t, b[0] + e, b[1], b[2] + e, b[3])
    cut(mxp, 162.40, rr(4.98, 67.65, 0.4))
    P.put(
        "meter_channel", n + "meter", (d(mxp), d(162.40)), "mixer", f"Channel {c}: level meter", z_base=round(float(H) - 0.97, 2)
    )
    boxed(
        c,
        mxp - 1.995,
        123.28,
        mxp + 1.995,
        127.26,
        (mxp - (0.35 if c == 1 else 0.73), 124.13, mxp + (0.35 if c == 1 else 0.73), 126.41),
        0.29,
    )
    boxed(
        c,
        x - 3.755,
        245.91,
        x + 3.755,
        253.41,
        (x - (0.7 if c == 1 else 1.38), 247.51, x + (0.7 if c == 1 else 1.38), 251.81),
        0.53,
    )
    for y, h2 in (
        (260.73, 0.355),
        (265.7, 0.175),
        (270.67, 0.355),
        (275.64, 0.175),
        (280.61, 0.175),
        (285.58, 0.175),
        (290.55, 0.175),
        (295.52, 0.175),
        (300.49, 0.175),
        (305.46, 0.355),
    ):
        for x0, x1 in ((302.29, 313.05), (316.44, 327.21)):
            bar(x0 + e, y - h2, x1 + e, y + h2)
    cut(x, 283.2, rr(3.3, 56.0, 0.4))
    FADE[c] = x
    P.put(
        "cap_fader",
        n + "fader",
        (d(x), d(260.7)),
        "mixer",
        f"Channel {c}: volume fader",
        slot=dict(x=x, y0=255.2, y1=311.2, w=3.3),
    )
    P.place("lever_channel", n + "fader_lever", d(x), d(260.7), H, parent=n + "fader")
cut(378.7, 349.8, rr(50.6, 3.4, 0.4))
P.put(
    "cap_fader",
    "mixer.crossfader",
    (d(399.3), d(349.8)),
    "mixer",
    "Crossfader",
    type="crossfader",
    rot_deg=90,
    slot=dict(y=349.8, x0=353.4, x1=404.0, w=3.4),
)
P.place("lever_cross", "mixer.crossfader_lever", d(399.3), d(349.8), H, parent="mixer.crossfader")
for x0, x1 in ((355.43, 355.95), (376.90, 378.11), (399.07, 399.59)):
    bar(x0, 338.68, x1, 348.01)
    bar(x0, 351.40, x1, 360.72)
for j, (a, b) in enumerate(
    ((298.4, 83.1), (456.8, 83.1), (377.7, 106.5), (377.7, 206.2), (298.4, 263.0), (456.8, 263.0), (377.7, 317.9)), 1
):
    cut(a, b, circle(5.96, 24))
    P.place("screw_case", f"mixer.screw_{j}", d(a), d(b), H - 5.0, face="top", parent="case.mixer")
folds = lambda x0, x1: [(x, 1) for x in FOLD_F if x0 < x < x1] + [(x, -1) for x in FOLD_R if x0 < x < x1]
plate(
    "deck_left",
    "Top plate, left deck",
    1.2,
    287.6,
    "left",
    DECK,
    "fine matt powder coat, a little grain",
    [
        ("TOPD", "outline and every opening"),
        ("B6876", "left deck from above, real unit"),
        ("N2HOT", "surface close up"),
        ("FRD", "fold at the front"),
    ],
    folds(0, 288),
)
plate(
    "mixer",
    "Top plate, mixer",
    290.3,
    464.7,
    "mixer",
    MIXC,
    "fine matt powder coat, the same as the decks",
    [
        ("TOPD", "outline and every opening"),
        ("B6876", "mixer from above, real unit"),
        ("MIXSP", "the printed plate as a spare part"),
        ("FRD", "fold at the front"),
    ],
    folds(289, 466),
)
plate(
    "deck_right",
    "Top plate, right deck",
    467.4,
    753.8,
    "right",
    DECK,
    "fine matt powder coat, a little grain",
    [
        ("FLAT", "whole right deck from above"),
        ("B6876", "right deck from above, real unit"),
        ("DET1", "right deck at an angle"),
        ("TOPD", "mirrored left deck; cut off at x 514"),
    ],
    folds(467, 755),
)
for i, x in (("left", 288.95), ("right", 466.05)):
    P.place("seam_strip", "case.seam_" + i, f(x), D / 2, 50.8, parent="case.pan")
for j, x in enumerate(FOLD_F, 1):
    P.place("screw_case", f"case.screw_front_{j}", f(x), YF - 5.0, 61.55, face="front", parent="case.pan")
for j, x in enumerate(FOLD_R, 1):
    P.place("screw_case", f"case.screw_rear_{j}", r(x), YR + 5.0, 61.4, face="rear", parent="case.pan")
for j, (x, z) in enumerate(SCREW_F, 1):
    P.place("screw_case", f"case.screw_front_low_{j}", f(x), YF - 5.0, f(z), face="front", parent="case.panel_front")
for j, (x, z) in enumerate(SCREW_R, 1):
    P.place("screw_case", f"case.screw_rear_low_{j}", r(x), YR + 5.0, r(z), face="rear", parent="case.panel_rear")

# ---- front wall ------------------------------------------------------------------------------------------------------------------
FY = round(float(YF), 2)
fsay = lambda t, *b, **kw: say(t, *b, src="FRD", face="front", **kw)
P.put("jack_combo", "front.mic1", (f(95.05), f(30.39)), "front", "MIC1 INPUT", face="front", face_y=FY, label="MIC1")
for i, t, x in FRONT_KNOBS:
    P.put("knob_time", "front." + i, (f(x), f(30.39)), "front", t, face="front", face_y=FY)
P.put("jack_635", "front.phones_635", (f(634.05), f(30.39)), "front", "Headphones 6.35 mm", face="front", face_y=FY)
P.put("jack_35", "front.phones_35", (f(653.47), f(30.39)), "front", "Headphones 3.5 mm", face="front", face_y=FY)
for i, t, x, on_ in (("mic1_switch", "MIC1 OFF / ON", 199.66, 0), ("split_cue", "SPLIT CUE OFF / ON", 590.21, 0)):
    P.place("well_front", f"front.{i}_frame", f(x), YF - 1.45, f(29.40), face="front", parent="case.panel_front")
    P.put("switch_front", "front." + i, (f(round(x - 2.0, 2)), f(29.40)), "front", t, face="front", face_y=FY)
for c, x in ASSIGN:
    P.place("well_front", f"front.assign_{c}_frame", f(x), YF - 1.45, f(28.90), face="front", parent="case.panel_front")
    P.put(
        "switch_assign",
        f"front.assign_{c}",
        (f(x), f(28.90)),
        "front",
        f"Crossfader assign, channel {c}: A / OFF / B",
        face="front",
        face_y=FY,
    )
    for t, a, b in (("A", -5.0, -3.5), ("OFF", -1.93, 1.92), ("B", 3.56, 4.81)):
        fsay(t, x + a, 33.66, x + b, 35.74)
    boxed(c, x - 1.76, 37.40, x + 1.67, 40.82, (x - 0.55, 38.1, x + 0.5, 40.1), 0.3, src="FRD", face="front")
for t, *b in (
    ("MIC1", 88.25, 44.0, 93.91, 46.09),
    ("INPUT", 95.15, 44.0, 101.97, 46.06),
    ("GAIN", 120.36, 39.54, 125.56, 41.63),
    ("BASS", 144.98, 39.54, 150.81, 41.63),
    ("TREBLE", 168.63, 39.57, 176.88, 41.60),
    ("MIC1", 196.81, 39.54, 202.46, 41.63),
    ("OFF", 194.32, 34.01, 198.12, 36.09),
    ("ON", 201.72, 34.01, 204.64, 36.09),
    ("BLEND", 569.25, 39.57, 576.33, 41.60),
    ("VOLUME", 602.91, 39.54, 612.27, 41.63),
    ("SPLIT CUE", 584.39, 39.54, 595.97, 41.63),
    ("OFF", 584.83, 34.55, 588.62, 36.63),
    ("ON", 592.23, 34.55, 595.15, 36.63),
    ("XFADER CONTOUR", 367.18, 38.5, 387.77, 40.59),
):
    fsay(t, *b)
for x in (122.94, 147.84, 172.71, 607.84):
    e = x - 122.94
    fsay("MIN", 115.20 + e, 22.35, 118.16 + e, 23.75)
    fsay("MAX", 128.04 + e, 22.35, 131.54 + e, 23.75)
    tick("F2903", e, 0, F, "FRD", "front")
    tick("F2904", e, 0, F, "FRD", "front")
fsay("CUE", 565.02, 22.33, 567.75, 23.64)
fsay("PGM", 577.80, 22.33, 580.84, 23.64)
tick("F2912", 0, 0, F, "FRD", "front")
tick("F2913", 0, 0, F, "FRD", "front")
for x in (147.84, 172.75, 572.77):
    bar(x - 0.35, 36.41, x + 0.35, 38.82, src="FRD", face="front")
sign("headphones", (643.3, 34.2, 649.2, 39.8), dr=F, src="FRD", face="front")
sign("slow curve", (367.9, 22.2, 374.8, 25.3), dr=F, src="FRD", face="front")
sign("sharp curve", (380.1, 22.2, 387.1, 25.3), dr=F, src="FRD", face="front")
P.brand([345, 57, 415, 67], "FRD", "maker name on the fold of the mixer plate", face="front")
P.brand([217, 25, 244, 35], "FRD", "model name", face="front")
P.brand([517, 27, 552, 35], "FRD", "mark of the software maker", face="front")
for j, (x, z, src_) in enumerate(
    (
        (135.4, 30.39, "B6941"),
        (160.3, 30.39, "B6941"),
        (185.2, 30.39, "B6941"),
        (390.0, 30.39, "B6942"),
        (559.8, 30.39, "B6943"),
        (619.8, 30.39, "B6943"),
    ),
    1,
):
    P.place(
        "screw_wall",
        f"front.screw_{j}",
        photo(x, src_, "cross head beside the knobs", 1.0),
        YF,
        f(z),
        face="front",
        parent="case.panel_front",
    )
for j, (x, z) in enumerate(((85.5, 42.4), (104.6, 18.4)), 1):
    P.place(
        "screw_wall",
        f"front.mic1_screw_{j}",
        photo(x, "B6941", "cross head at the socket", 1.0),
        YF,
        photo(z, "B6941", None, 1.0),
        face="front",
        parent="case.panel_front",
    )

# ---- rear wall ---------------------------------------------------------------------------------------------------------------------
RY = round(float(YR), 2)
rsay = lambda t, *b, **kw: say(t, *b, src="RRD", face="rear", **kw)
back = lambda part, id, x, z, name, **kw: P.put(part, "rear." + id, (r(x), r(z)), "rear", name, face="rear", face_y=RY, **kw)
back("key_power", "power", 83.56, 28.48, "POWER key", label="POWER")
back("iec_inlet", "mains", 122.44, 27.1, "Mains inlet")
for i, t, x in RCAX:
    back("rca_red", i + "_r", x, 22.89, t + ", right")
    back("rca_white", i + "_l", x, 36.84, t + ", left")
    P.print("printed_fill", [round(x - 2.0, 2), 26.65, round(x + 2.0, 2), 33.07], "RRD", face="rear", color=WHITE, corner_r=0.1)
back("xlr_male", "xlr_l", 202.15, 30.86, "Balanced output LEFT", label="LEFT")
back("xlr_male", "xlr_r", 229.05, 30.86, "Balanced output RIGHT", label="RIGHT")
back("usb_b", "usb", 490.58, 37.65, "USB to the display bar", label="USB")
back("jack_dc", "dc_out", 490.58, 20.42, "DC OUT to the display bar", label="DC OUT")
back("switch_line", "line_1", 540.89, 36.89, "LINE / PHONO, input 1", label="LINE", sublabel="PHONO")
back("switch_line", "line_2", 552.84, 36.89, "LINE / PHONO, input 2", label="LINE", sublabel="PHONO")
back("jack_combo", "mic2", 602.66, 28.37, "MIC2 INPUT", label="MIC2")
back("switch_torque", "torque", 625.58, 38.18, "MOTOR TORQUE LOW / HIGH", label="MOTOR TORQUE")
back("ground_post", "ground", 625.83, 20.92, "Phono ground post")
for i, L_ in (
    ("fan", [(262.9 + a, 30.5 + b) for a in (-16, 16) for b in (-16, 16)]),
    ("xlr_r", [(239.2, 40.6), (219.3, 21.0)]),
    ("xlr_l", [(212.3, 40.6), (192.4, 21.0)]),
    ("rca_out", [(173.8, 29.86)]),
    ("rca_in_1", [(519.9, 29.86)]),
    ("rca_in_2", [(573.8, 29.86)]),
    ("mic2", [(613.0, 40.4), (592.9, 16.9)]),
    ("dc", [(500.5, 20.6), (480.3, 20.6)]),
):
    for j, (x, z) in enumerate(L_, 1):
        P.place(
            "screw_wall",
            f"rear.{i}_screw_{j}",
            photo(round(x, 2), "B6944" if x < 300 else "B6945", "cross head, wall laid flat", 0.7),
            YR,
            photo(round(z, 2), "B6944" if x < 300 else "B6945", None, 0.7),
            face="rear",
            parent="case.panel_rear",
        )
for j, x in enumerate((142.37, 102.51), 1):
    P.place("screw_socket", f"rear.mains_screw_{j}", r(x), YR - 1.4, r(27.1), face="rear", parent="rear.mains")
P.place(
    "screw_ground",
    "rear.earth_screw",
    photo(143.4, "B6944", None, 0.8),
    YR,
    photo(16.4, "B6944", None, 0.8),
    face="rear",
    parent="case.panel_rear",
)
P.place(
    "fan",
    "rear.fan",
    r(262.9),
    YR + 1.35,
    r(30.5),
    face="front",
    parent="case.panel_rear",
    note="its outer side lies behind the slots, it blows out to the rear",
)
for t, *b in (
    ("POWER", 79.48, 38.46, 87.55, 40.55),
    ("AC IN 100V-240V ~", 110.97, 42.86, 134.2, 44.95),
    ("50-60Hz 125W", 113.69, 39.7, 131.49, 41.78),
    ("BOOTH", 162.6, 44.6, 169.93, 46.69),
    ("MASTER", 176.49, 44.6, 185.78, 46.69),
    ("BALANCED OUTPUT", 204.67, 44.6, 226.4, 46.69),
    ("LEFT", 199.56, 15.74, 204.56, 17.77),
    ("RIGHT", 225.61, 15.71, 232.31, 17.79),
    ("USB", 488.3, 44.6, 492.75, 46.69),
    ("DC OUT", 487.4, 12.18, 493.67, 13.74),
    ("12V", 484.71, 10.11, 487.9, 11.4),
    ("2A", 494.0, 10.11, 496.23, 11.4),
    ("LINE", 538.77, 42.18, 542.93, 43.96),
    ("LINE", 550.72, 42.18, 554.88, 43.96),
    ("PHONO", 537.48, 29.77, 544.2, 31.59),
    ("PHONO", 549.43, 29.77, 556.15, 31.59),
    ("MIC2 INPUT", 595.84, 44.6, 609.4, 46.69),
    ("MOTOR TORQUE", 616.67, 44.48, 634.31, 46.69),
    ("LOW", 627.82, 41.7, 632.67, 43.79),
    ("HIGH", 618.18, 41.7, 623.49, 43.78),
    ("PHONO", 621.66, 29.14, 629.33, 31.22),
    ("GND", 623.27, 26.32, 627.78, 28.41),
):
    rsay(t, *b)
for x in (158.4, 189.1, 504.6, 535.3, 558.4, 589.1):
    rsay("L", x - 0.6, 35.69, x + 0.6, 37.72)
    rsay("R", x - 0.75, 21.86, x + 0.75, 23.89)
for c, x in ((3, 512.47), (1, 527.41), (2, 566.29), (4, 581.24)):
    boxed(c, x - 2, 44.63, x + 2, 48.62, (x - 0.6, 45.5, x + 0.6, 47.7), 0.33, src="RRD", face="rear")
for q in (
    [[204.0, 45.7], [190.6, 45.7], [190.6, 44.3]],
    [[227.0, 45.7], [240.5, 45.7], [240.5, 44.3]],
    [[563.3, 46.6], [552.9, 46.6], [552.9, 45.0]],
    [[530.5, 46.6], [541.0, 46.6], [541.0, 45.0]],
):
    path(q, 0.4, src="RRD", face="rear")
sign("polarity: pin positive", (485.7, 7.2, 495.8, 9.7), dr=R, src="RRD", face="rear")
sign("earth", (146.0, 12.3, 153.0, 18.9), dr=R, src="RRD", face="rear")
sign("earth", (630.4, 17.4, 637.4, 23.9), dr=R, src="RRD", face="rear")
P.brand([335, 30, 457, 43], "RRD", "maker name on the lower rear panel", face="rear")

# ---- display bar -------------------------------------------------------------------------------------------------------------------


class Sockets:
    """the leaning face of the socket box: u from its right end as you look at the unit from behind, v down the face"""

    lean, size, what, x = 22.7, (171.0, 45.86), "the socket face on the back of the display bar, seen from behind", 463.0
    a, b = 17.67 / 45.86, 42.32 / 45.86

    def spot(s, u, v, h=0.0):
        return s.x - u, SY(100.62)[0] + v * s.a - h * s.b, SY(100.62)[1] - v * s.b - h * s.a

    def uv(s, x, y, h=0.0):
        return s.x - x, (y - SY(100.62)[0] + h * s.b) / s.a

    def frame(s):
        return dict(
            what=s.what,
            origin_mm=[round(v, 2) for v in s.spot(0, 0)],
            u_axis=[-1, 0, 0],
            v_axis=[0, round(s.a, 5), round(-s.b, 5)],
            normal=[0, round(-s.b, 5), round(-s.a, 5)],
            tilt_deg=s.lean,
            size_uv_mm=list(s.size),
        )


P.planes["sockets"] = Sockets()
P.leans["sockets"] = dict(P.planes["sockets"].frame(), c="photo", src="B6875+RRD", tol=1.5)
P.place(
    "bar_housing",
    "display.housing",
    W / 2,
    Y0 + 36.9,
    Z0 - 61.92,
    note="hangs on the two bracket arms; its lip lies on the top plate",
)
for i, x in (("left", 121.6), ("right", 633.4)):
    P.place("bar_end", "display.end_" + i, d(x), Y0 + 36.9, Z0 - 61.92, parent="display.housing")
for i, part_, u, mi in (
    ("left", "glass_side", 85.66, None),
    ("middle", "glass_middle", 257.65, None),
    ("right", "glass_side", 429.14, True),
):
    P.place(part_, "display.glass_" + i, None, None, -2.0, on="screen", uv=(d(u), d(42.62)), parent="display.housing", mirror=mi)
for i, u in (("left", 90.26), ("middle", 257.64), ("right", 424.54)):
    P.place("screen_bezel", f"display.bezel_{i}", None, None, -1.9, on="screen", uv=(d(u), d(42.13)), parent=f"display.glass_{i}")
    P.put(
        "lcd", f"display.screen_{i}", None, "display", f"{i.capitalize()} screen", on="screen", uv=(d(u), d(42.13)), h_seat=-3.4
    )
for i, u, tx in (("left", 20.77, 30.9), ("right", 494.03, 477.26)):
    P.place(
        "view_ring", f"display.view_ring_{i}", None, None, -2.0, on="screen", uv=(d(u), d(42.13)), parent=f"display.glass_{i}"
    )
    P.put(
        "key_view",
        f"display.view_{i}",
        None,
        "display",
        f"VIEW key, {i}",
        on="screen",
        uv=(d(u), d(42.13)),
        h_seat=0.0,
        label="VIEW",
    )
    P.text("VIEW", None, "TOPD", on="screen", uv=[tx, 40.94, round(tx + 6.64, 2), 43.23], color=WHITE)
P.brand(None, "TOPD", "maker name on the middle glass panel", on="screen", uv=[239.6, 73.0, 275.7, 78.5])
P.place("socket_box", "display.socket_box", W / 2, -36.0, 26.8, parent="display.housing")
hang = lambda part, id, x, zd, name, **kw: P.put(
    part,
    "display." + id,
    (r(x), photo(round(SY(zd)[1], 2), "B6875+RRD", "height on the leaning face, from the rear drawing", 1.5)),
    "display_rear",
    name,
    face="rear",
    face_y=round(SY(zd)[0], 2),
    tilt_deg=22.7,
    **kw,
)
hang("usb_b", "usb_to_pc", 327.18, 90.0, "USB TO PC")
hang("usb_a", "usb_in", 360.56, 88.42, "USB IN")
hang("usb_a", "usb_ns7", 385.97, 88.42, "USB to the case")
hang("jack_dc", "dc_in", 413.62, 89.88, "DC IN", rot_deg=180)
hang("key_power_bar", "power", 448.99, 89.88, "POWER key of the display bar")
aim_ = (0, -Sockets.b, -Sockets.a)
seat = lambda part, id, x, zd, h=0.0, **kw: P.place(
    part,
    "display." + id,
    r(x),
    photo(round(SY(zd)[0] - h * Sockets.b, 2), "B6875+RRD", None, 1.5),
    photo(round(SY(zd)[1] - h * Sockets.a, 2), "B6875+RRD", None, 1.5),
    axis=aim_,
    parent="display.socket_box",
    **kw,
)
seat("cable_clip", "cable_clip", 431.45, 84.2)
for j, x in enumerate((398.8, 373.3, 313.5), 1):
    seat("screw_wall", f"box_screw_{j}", x, 89.5)
seat("screw_wall", "clip_screw", 431.57, 89.48, 1.2)


def bsay(t, x0, z0, x1, z1, **kw):
    """a word on the socket face; z as in the rear drawing"""
    uv = [round(463.0 - x1, 2), round(100.62 - z1, 2), round(463.0 - x0, 2), round(100.62 - z0, 2)]
    P.text(
        t,
        [round(x0, 2), round(SY(z0)[1], 2), round(x1, 2), round(SY(z1)[1], 2)],
        "RRD",
        face="rear",
        on="sockets",
        uv=uv,
        color=WHITE,
        **kw,
    )


for t, *b in (
    ("TO", 327.5, 80.38, 330.62, 82.73),
    ("PC", 323.11, 80.38, 326.25, 82.73),
    ("USB", 359.91, 80.38, 364.99, 82.73),
    ("IN", 356.29, 80.41, 358.65, 82.69),
    ("NS7", 383.42, 80.38, 388.43, 82.73),
    ("DC IN", 411.39, 81.3, 415.92, 82.87),
    ("12V", 416.1, 79.23, 419.29, 80.53),
    ("2A", 407.77, 79.23, 410.0, 80.53),
    ("POWER", 445.87, 81.3, 452.0, 82.87),
):
    bsay(t, *b)
rear_ = lambda u, x, h=0.0: (
    photo(round(on_face(u, 21.9 + h)[0], 2), "B6875", None, 1.5),
    photo(round(on_face(u, 21.9 + h)[1], 2), "B6875", None, 1.5),
)
for j, (x, u) in enumerate(
    ((288.1, 11.2), (466.5, 11.2), (289.4, 81.5), (465.0, 81.5), (138.2, 11.2), (616.7, 11.2), (138.2, 81.5), (616.7, 81.5)), 1
):
    y_, z_ = rear_(u, x, -5.0)
    P.place(
        "screw_case",
        f"display.back_screw_{j}",
        photo(x, "B6875", "back of the bar straight on", 1.0),
        y_,
        z_,
        axis=(0, -0.5, -0.86603),
        parent="display.housing",
    )
for i, x in (("left", 323.85), ("right", 430.95)):
    P.place(
        "bracket_arm",
        "display.arm_" + i,
        r(x),
        0.0,
        13.0,
        parent="case.pan",
        note="fixed under the raised middle of the case, goes up into the socket box",
    )
    for j, y in enumerate((26.0, 132.0), 1):
        P.place(
            "thumb_screw",
            f"display.thumb_{i}_{j}",
            r(x),
            photo(y, "B6884", None, 1.5),
            17.24,
            face="bottom",
            parent="display.arm_" + i,
        )

# ---- underside -----------------------------------------------------------------------------------------------------------------------
U = lambda v, tol=2.0: photo(round(v, 2), "B6884", None, tol)
for j, (x, y) in enumerate([(x, y) for x in (115.1, 246.0, 509.0, 639.9) for y in (33.0, 337.0)], 1):
    P.place("foot", f"case.foot_{j}", U(x), U(y), 0.0, parent="case.pan")
for j, (x, y) in enumerate(UNDER_LOW, 1):
    P.place("screw_case", f"case.screw_belly_{j}", U(x), U(y), FOOT + 5.0, face="bottom", parent="case.pan")
for j, (x, y) in enumerate(UNDER_MID, 1):
    P.place("screw_case", f"case.screw_middle_{j}", U(x), U(y), 22.24, face="bottom", parent="case.pan")
P.place("label_rating", "case.label_rating", U(377.05), U(261.0), 17.24, face="bottom", parent="case.pan")
P.place("label_serial", "case.label_serial", U(378.6), U(220.9), 17.24, face="bottom", parent="case.pan")

# ---- spare part pictures, checks, words ----------------------------------------------------------------------------------------------
BC, SHOP = (
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
    "https://instrumentalparts.com/shop-by-brand/numark-dj-equipment-parts/",
)
P.check("depth: case front edge to the rear wall of the display bar", 379.6 + 82.7, 463, "TOPD+B6882+DASHL", 1.0)
P.check("height: desk to the rear top edge of the display bar", 121.92, 121, "B6882+B6914+DASHL", 1.0)
P.check("screw pitch of the mains inlet against the usual 40 mm", 39.85, 40.0, "RRD", 1.0)
P.check("control vinyl against 7 inch (175 mm)", 173.4, 175, "FRD", 1.5)
P.check("screen diagonal against 4.3 inch", 108.84, 109.2, "TOPD", 1.0)
P.gaps = [
    "Published size: 463 mm deep and 121 mm high count the unit with the display bar on it. 463 mm = front edge of the case (y 379.6) to the rear wall of the bar (y -82.7); the front knobs stand 13.6 mm further out and are not counted. 121 mm (4.8 in) = desk to the rear top edge of the bar. The case alone is 379.6 mm deep and 71.94 mm high at the top plates.",
    "The bar has some play on its two bracket arms: three pictures give its rear top edge at y -76.8, -76.8 and -70.5. The place used here (y -72.9, z 121.92, 30.0 degrees) lets its lower lip lie flat on the top plate and gives the published size.",
    "The user guide draws the bar standing up at 52.7 degrees in the rear view; every picture of a unit in use shows 30 degrees.",
    "Maker pictures (renders) show a gloss mixer plate, long rubber strips behind the lamp rings and other pad mode words. The photographed units have a matt mixer plate and no strips: the photographs are followed.",
    "The right deck is cut off in the manual drawing. It is the mirrored left deck; words and the ADJUST / SLIP pair keep their reading order. Checked on pictures from above.",
    "Side outline of the GAIN, TREBLE, MID, BASS, BOOTH, MASTER and FILTER knobs is not drawn: heights come from angled pictures.",
    "The front end of the pitch slot is hidden by the cap in the drawing.",
    "Underside: one photograph; places of vents, screws, feet and labels are good to about 2 mm. Pixel size of the small print on the labels is too low to read.",
    "Not found: underside of the platter, wall between the motor floor and the deck plate, inner build of the display bar.",
]
P.brief = dict(
    summary="Motorized four-deck controller: black bent sheet case, two 7 inch platters with vinyl, four-channel mixer and a leaning display bar with three screens on two bracket arms.",
    start_from="The NS7II packet: same case, decks, mixer and platters, without the display bar.",
    new_shapes=[
        "Display bar: folded housing with three gloss panels, bevelled screen frames and a lip that lies on the top plates.",
        "Socket box with a leaning socket face on the back of the bar, carried by two bent bracket arms.",
        "Platter with 52 slots in a cone, slipmat, vinyl, 45 rpm adapter with three comma shaped openings, hub and spindle.",
        "Bent case pan with two bellies, a raised middle and vents.",
        "Lamp ring discs round the eight FX knobs.",
    ],
)
P.play = [
    "FX 1 to 3 and BEAT: turn for effect amount and time, touch the silver cap in Touch Mode; the keys below switch the effect.",
    "STRIP SEARCH: touch to jump in the track; fifteen lamps show the place.",
    "START TIME, STOP TIME: how long the platter takes to start and stop.",
    "BLEEP / REVERSE: rear springs back, front stays.",
    "Deck keys 1 / 3 and 2 / 4: choose the deck layer.",
    "Pitch fader with 0 % lamp, take over arrows and RANGE key; PITCH BEND keys nudge.",
    "Mode keys choose what the eight pads do; PARAMETER keys change their setting.",
    "Platter: driven by a motor, the vinyl slips under the hand.",
    "Mixer: GAIN, TREBLE, MID, BASS, FILTER, fader for each of four channels, input switch PC / MIC2 / LINE; crossfader with assign switches on the front.",
    "Scroll knob, BACK, FWD, CRATES, PREPARE, FILES, LOAD: browse and load.",
    "VIEW keys: change what the three screens show.",
]
for k, f_ in (("B6882", "6882"), ("DDTH", "hero"), ("B6876", "6876"), ("B6914", "6914"), ("B6941", "6941"), ("B6945", "6945")):
    P.camera_file(k, f"work/cam-{f_}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
