"""Denon DJ DN-X1700 packet: every piece, its place and its print, written from the maker's own drawings and from photos.

    MEASURE_KIT=<kit folder> python tools/packet.py [output folder]

It needs the private raw folder /home/user/raw/denon-dj-dn-x1700/ (fetch.py) with
  work/top23c.json, side23c.json   manual p.23, top and side view (vector drawings, joined with tools/chain.py)
  work/rear9c.json                 manual p.9, rear view
and tools/words.json (every printed word with the box round its letters, read off the same drawings).
Places on the top: x from the left edge, y from the rear edge. Heights of pieces on the top count from the top face.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-x1700"
HERE = os.path.dirname(os.path.abspath(__file__))
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
OM, DS, SM = "manual/DN-X1700_ownersmanual_english.pdf", "manual/dnx1700-datasheet.pdf", "service/DNX1700.pdf"
for k, n, t, tol in (
    ("M5", 5, "front view with names", 0.6),
    ("M7", 7, "top view with names", 0.3),
    ("M8", 8, "what every control does", 0.5),
    ("M9", 9, "rear view, to scale", 0.3),
    ("M10", 10, "the pages of the screen", 0.5),
    ("M23", 23, "specifications, top view and side view with dimensions, to scale", 0.3),
):
    P.source(k, OM, page=n, title=f"Owner's manual p.{n}: {t}", tag="drw", tol=tol)
for n, t in (
    (1, "pictures of the whole mixer and of the effect strip"),
    (2, "left half of the top view, crossfader unit, front corner"),
    (3, "right half of the top view"),
    (4, "specifications and rear view"),
):
    P.source(f"D{n}", DS, page=n, title=f"Data sheet p.{n}: {t}")
for n, t in (
    (32, "exploded view 1: case, feet, rubbers, rear panel, labels"),
    (33, "exploded view 2: top panel, fader panel, knobs, rings, keys, lenses"),
    (34, "parts list 1"),
    (35, "parts list 2"),
    (36, "parts list 3: screws"),
    (37, "packing: what is in the box"),
):
    P.source(f"SV{n}", SM, page=n, title=f"Service manual p.{n}: {t}", tag="drw", tol=0.8)
for n, t in (
    (5, "parts list of the top boards: key switches 5 mm high, rotary switches with 6 positions, slide switches"),
    (7, "parts list of the top boards: pots, encoders, headphones jack"),
    (10, "parts list of the main board: USB and MIDI sockets"),
    (24, "parts list of the input board: RCA sockets"),
    (25, "parts list of the input board: RCA sockets, digital sockets, mini jacks, 6.3 mm jacks"),
    (31, "parts list of the output board: XLR, combo, RCA and 6.3 mm jacks"),
):
    P.source(f"SV{n:02d}", SM, page=n, title=f"Service manual p.{n}: {t}", tag="pub", tol=0.5)
GC = "https://www.guitarcenter.com/Denon-DJ/DN-X1700-4-Channel-Digital-DJ-Mixer.gc"
for n, t in enumerate(
    "whole top, lit|whole rear|from the front right, turned|front from above, dark|rear with a USB stick|board with RCA blocks|screen and master meter|front edge with the torque hole|board|transformer|faders|"
    "effect strips|channels 2 to 4|from the front left on red|front from above, blue|headphone board|fader field from the left|between two players|screen: utility menu|screen: USB assign|screen: main page|"
    "screen: channel page|screen: main page 2".split("|")
):
    P.source(
        f"GC{n:02d}", f"620770000000000-{n:02d}-2000x2000.webp", title=f"Maker studio picture {n}: {t}", tag="photo", tol=0.5
    )
for k, f, t in (
    ("BT", "bonedo_Hochkant_clean-2048x1229.jpg", "Review photo: straight from above, switched off"),
    ("BA", "bonedo_Schraeg_vorn.jpg", "Review photo: whole mixer from the front left"),
    ("BR", "bonedo_Backpanel_ganz_01-2048x1234.jpg", "Review photo: whole rear, straight on"),
    ("BD", "bonedo_Backpanel_digital_01-2048x1234.jpg", "Review photo: digital sockets"),
    ("BE1", "bonedo_EFX_1-2048x1234.jpg", "Review photo: effect strips, keys"),
    ("BE2", "bonedo_EFX_2-1745x2048.jpg", "Review photo: effect strips, front right corner"),
    ("BF", "bonedo_Fader_Kontour-2048x1234.jpg", "Review photo: contour knobs, left end"),
    ("BL", "bonedo_Lord_Fader-2048x1234.jpg", "Review photo: fader field and front edge"),
    ("AFT", "denon-dj-dn-x1700-6797395.jpg", "Owner photo: straight from above"),
    ("AFR", "denon-dj-dn-x1700-6797396.jpg", "Owner photo: whole rear"),
    ("AFB", "denon-dj-dn-x1700-6797397.jpg", "Owner photo: the whole underside"),
    ("AFU", "denon-dj-dn-x1700-5677675.jpg", "Owner photo: between two players"),
    ("LMT", "8d8b_IMG_8159.webp", "Shop photo of a used US unit: top"),
    ("LMR", "8d8b_IMG_8158.webp", "Shop photo of a used US unit: rear with the safety label"),
    ("EDF", "be4cf0a2c8c0ab277fbb4d3b7227c9e27b6dc00e.jpg", "Owner photo: front wall and caps from the front right"),
    ("DJR", "djresource_denon-x1700.jpg", "Press pictures: whole mixer and rear"),
):
    P.source(k, f, title=t, tag="photo", tol=0.6)
SPARE = dict(
    top_panel=("402310060206P", "top-panel-for-dj-mixer-3__28217.1544686682.jpg", "the top panel on its own"),
    fader_panel=("401310046009P", "fader-panel-dnx1700-3__41991.1544686682.jpg", "the fader panel on its own"),
    ch_fader=("674010002008S", "ch-fader-rs60k11k-04-b103-dnx1700-3__61261.1544686717.jpg", "the channel fader unit"),
    flex=("00D2115658002", "flex-fader-dnx1500s-denon-dnx600-7__96061.1544686677.webp", "the FLEX FADER crossfader unit"),
    lens=("423510016006P", "lens-led-denon-dnx1700-dnx600-2__04996.1544687011.jpg", "the round LED lens"),
    pot=("671010020007S", "rk09l1140a2u-6__69701.1544686716.jpg", "the rotary pot under the knobs with its shaft"),
    knob_l=("412510031005P", "knob-eq-mid-low-etc-denon-part-2__48787.1544686701.jpg", "the black knob with its white pointer"),
    knob_sel=("412510035106P", "knob-for-dj-mixer-7__87090.1544686702.jpg", "the source selector knob"),
    button=("411510074108P", "button-dnx1700-3__89798.1544686698.webp", "the square key with its spring frame"),
    button_cue=("411510075101P", "411510075101P__68425.1654009368.jpg", "the CUE key with its spring frame"),
    button_sel=(
        "411510073006P",
        "button-for-dj-mixer-denon-dnx1600-10__80370.1544686698.jpg",
        "the black CD/PHONO key with its spring frame",
    ),
    cap_x=("412510034004P", "use-up-knob-fader-dnx1700-3__57087.1544686701.jpg", "the crossfader cap"),
    cap_ch=("412510039009P", "knob-fader-ch-dnx1700-6__95834.1544686703.jpg", "the channel fader cap"),
    board=("8U-310012", "8U-310012__18450.1568915684.webp", "the main circuit board"),
)


def shop(parts, key):
    """the spare part picture of a parts shop as one more reference, and the maker's part number"""
    number, file, shows = SPARE[key]
    rec = next(r for r in P.saved if r["file"].endswith(file))
    P.spare(parts, number, rec["url"], rec.get("page") or rec["url"], shows)


T, RE = P.drawing("work/top23c.json", "M23"), P.drawing("work/rear9c.json", "M9")

# ---- small tools -----------------------------------------------------------------------------------------------------------------
top = lambda v, how="top view", tol=0.3: drw(v, "M23", how, tol)
side = lambda v, how="side view", tol=0.3: drw(v, "M23", how, tol)
rear = lambda v, how="rear view", tol=0.3: drw(v, "M9", how, tol)
iso = lambda v, how="exploded view", tol=0.8: drw(v, "SV32", how, tol)
r3 = lambda v: round(float(v), 3)


def circle(cx, cy, dia, n=48):
    return [
        [r3(cx + dia / 2 * math.cos(2 * math.pi * i / n)), r3(cy + dia / 2 * math.sin(2 * math.pi * i / n))] for i in range(n)
    ]


def rr(x0, y0, x1, y1, r=0.5, n=6):
    """a rounded rectangle; r may be a list of four radii: (x1 y1), (x0 y1), (x0 y0), (x1 y0)"""
    q = [r] * 4 if not isinstance(r, (list, tuple)) else list(r)
    out = []
    for (cx, sx, cy, sy, a0), k in zip(((x1, -1, y1, -1, 0), (x0, 1, y1, -1, 90), (x0, 1, y0, 1, 180), (x1, -1, y0, 1, 270)), q):
        if k < 0.02:
            out.append([r3(cx), r3(cy)])
            continue
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([r3(cx + sx * k + k * math.cos(a)), r3(cy + sy * k + k * math.sin(a))])
    return out


def ring(outer, inner, z0, z1, chamfer=0.0):
    """closed lathe outline of a ring with a hole, radii in mm"""
    return (
        [[inner, z0], [outer, z0], [outer, z1 - chamfer], [outer - chamfer, z1], [inner, z1], [inner, z0]]
        if chamfer
        else [[inner, z0], [outer, z0], [outer, z1], [inner, z1], [inner, z0]]
    )


def moved(points, dx, dy, flip=False):
    """an outline in the piece's own axes; flip: a piece on the rear wall (own x to the right as seen from behind, own y down)"""
    return [[r3(dx - x), r3(dy - y)] if flip else [r3(x - dx), r3(y - dy)] for x, y in points]


def drawn(D, i, eps=0.03):
    q = [list(p) for p in D[i].pts]
    q = simplify(q, eps)
    return q[:-1] if math.dist(q[0], q[-1]) < 0.02 else q


def C(x, y, dia, D=T, tol=0.25):
    """the drawn circle of this size at this place"""
    L = [
        f
        for f in D.F.values()
        if abs(f["w"] - dia) < tol and abs(f["h"] - dia) < tol and math.hypot(f["x"] - x, f["y"] - y) < 0.4
    ]
    if not L:
        raise SystemExit(f"no circle of {dia} at {x},{y}")
    return D[min(L, key=lambda f: abs(f["w"] - dia) + math.hypot(f["x"] - x, f["y"] - y))["id"]]


# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W, D = T["C1383"].w, T["C1383"].h
FOOT = side(
    2.2,
    "feet in the side view with the published sizes: 88.0 + 2.2 = 90.2, published 90, and 112.2 with the knobs, published 112. Loose the sheets are 3.1 mm thick (exploded view and front view): they give way under 7.6 kg",
    0.4,
)
H = rear(88.0, "underside of the case to the top face", 0.3) + FOOT
FX, FY = float(W), float(D)
PLATE = side(2.0, "edge of the top panel", 0.2)
SKIN = est(1.0, "steel sheet of this size; the bare edge round the rear panel is about 1 mm wide on the photos", 0.2)
CX = [44.4 + 42.5 * i for i in range(4)]  # left edge of each channel strip; a strip is 42.5 wide
WHITE, DARK, RED, REDSIGN = "#dfe0e8", "#17171b", "#a2565b", "#c32525"
P.identity = dict(
    brand="Denon DJ",
    model="DN-X1700",
    maker="D&M Professional",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2010, "BT", "review of November 2010; announced in 2009 (data sheet)"),
    status="discontinued",
    colours=["black"],
    name_in_the_box="DN-X1700 professional 4 channel digital DJ mixer with USB",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(2.0, "corner of the top panel", 0.2),
    published=dict(
        width_mm=pub(320, "D4"),
        depth_mm=pub(357, "D4"),
        height_mm=pub(90, "D4"),
        weight_kg=pub(7.6, "D4"),
        height_over_knobs_mm=pub(112, "M23"),
        depth_over_the_plugs_mm=pub(379, "M23"),
    ),
    measured=dict(
        case_width_mm=rear(316.0),
        case_depth_mm=side(352.6),
        case_height_mm=rear(86.0),
        top_panel_thickness_mm=PLATE,
        highest_point_above_desk_mm=side(112.2, "knob pointer"),
    ),
    feet=dict(count=4, dia_mm=20, centres_mm=[[30, 32.4], [290, 32.4], [30, 322.5], [290, 322.5]]),
    engine=dict(
        body_color="#38363b",
        face_color="#38363b",
        top_color="#16151a",
        legend_color=WHITE,
        top_roughness=0.35,
        top_metalness=0.15,
    ),
)
P.check("overall width", 320.0, 320, "D4", 0.5)
P.check("overall depth of the top panel", float(D), 357, "D4", 0.5)
P.check("height without knobs", float(H), 90, "D4", 1.0)
P.check("height over the knobs (side view)", 90.2 + 22.0, 112, "M23", 0.5)
P.check("depth with the short pins on the PHONO sockets (side view)", 355.05 + 1.95 + 22.7, 379, "M23", 0.5)
P.materials = [
    dict(
        part="top panel",
        material="metal sheet 2 mm, painted (est aluminium)",
        finish="black with fine glitter, semi-gloss, prints on it",
        color="#16151a",
        src="GC12",
    ),
    dict(
        part="case", material="steel sheet 1 mm, bent", finish="dark grey paint with a fine texture", color="#38363b", src="GC07"
    ),
    dict(part="rear panel", material="metal sheet, painted", finish="black, matt, white print", color="#0f0e0a", src="BR"),
    dict(
        part="knobs",
        material="plastic with a soft matt skin",
        finish="black or grey with a white pointer",
        color="#2c2a2d",
        src="BE2",
    ),
    dict(part="rings and keys", material="translucent plastic, lit from below", finish="matt", color="#5e6a78", src="BT"),
]
P.specs = dict(
    weight_kg=pub(7.6, "D4"),
    power="AC 120 V 60 Hz (USA, Canada) or AC 230 V 50 Hz (Europe), 43 W in the manual, 36 W in the data sheet",
    screen="3.5 inch colour LCD (parts list: COM35T3829)",
    channel_fader=pub(60, "M23", "travel of the channel fader, mm"),
    crossfader=pub(45, "M23", "travel of the FLEX FADER, mm, its drag is set through the hole in the front wall"),
    meters="4 channel meters with 16 steps (-40 to +10 dB and peak), two master meters with 24 steps (-50 to +16 dB and peak)",
)
P.io = [
    dict(panel="rear", what="RCA pairs LINE 1 to 4, PHONO and CD each", count=8),
    dict(panel="rear", what="RCA digital in", count=4),
    dict(panel="rear", what="RCA digital out", count=1),
    dict(panel="rear", what="RCA pairs REC OUT and MASTER OUT", count=2),
    dict(panel="rear", what="XLR master out", count=2),
    dict(panel="rear", what="6.3 mm jacks: BOOTH OUT 2, EFX SEND 2, EFX RETURN 2, MIC 2", count=7),
    dict(panel="rear", what="XLR/jack combo MIC 1", count=1),
    dict(panel="rear", what="3.5 mm FADER start jacks", count=4),
    dict(panel="rear", what="5-pin DIN MIDI OUT", count=1),
    dict(panel="rear", what="USB B (computer) and USB A (stick)", count=2),
    dict(panel="rear", what="mains inlet IEC C14, power push switch, SIGNAL GND terminal", count=3),
    dict(panel="top", what="6.3 mm headphones jack", count=1),
]

# ---- 3. openings of the top panel (used by the panel, by its paint and by the inner sheet) ------------------------------------------
STEP = 42.5
EQ = [(67 + STEP * i, y) for i in range(4) for y in (87.5, 120.5, 153.5)]
SELECT = [(58.5 + STEP * i, 39.5) for i in range(4)]
VOL_RINGS = [(280, 19), (250, 315.5), (297, 315.5)] + EQ
KNOB_L_PLAIN = [(280, 74.5), (25.5, 104), (25.5, 137), (233, 285.5), (280, 285.5)]
KNOB_M_AT = (
    [(16.5, 39.5), (16.5, 66)] + [(76.5 + STEP * i, 61.5) for i in range(4)] + [(25.5, 183.5), (25.5, 282.5), (25.5, 307.5)]
)
KNOB_S_AT = [(233, 17.5), (16.5, 233.5), (34.5, 233.5)]
JOGS = [(241.5, 252.5), (288.5, 252.5)]
# square keys: control id -> (opening, key) in the drawing
SQUARE = dict(
    mic1_onoff=("C254", "C255"),
    mic2_onoff=("C252", "C253"),
    ducking=("C256", "C257"),
    ch1_midi=("C94", "C95"),
    ch2_midi=("C311", "C312"),
    ch3_midi=("C346", "C347"),
    ch4_midi=("C363", "C364"),
    master_efx1=("C279", "C278"),
    master_efx2=("C281", "C280"),
    utility=("C273", "C272"),
    midi_clk=("C275", "C274"),
    usb_assign=("C277", "C276"),
    mic_efx1=("C258", "C259"),
    mic_efx2=("C260", "C261"),
    ch1_efx1=("C262", "C263"),
    ch1_efx2=("C264", "C265"),
    ch2_efx1=("C324", "C325"),
    ch2_efx2=("C326", "C327"),
    ch3_efx1=("C342", "C343"),
    ch3_efx2=("C340", "C341"),
    ch4_efx1=("C376", "C377"),
    ch4_efx2=("C378", "C379"),
    fader_start_ch=("C62", "C63"),
    fader_start_cross=("C79", "C81"),
    split_cue=("C80", "C82"),
    efx1_cue=("C285", "C286"),
    efx2_cue=("C287", "C288"),
)
LINE_KEY = [
    ("C118", "C120", "C121"),
    ("C231", "C232", None),
    ("C234", "C235", "C236"),
    ("C237", "C238", None),
]  # sunk frame, opening, key
CUE_KEY = [("C104", "C105"), ("C314", "C315"), ("C351", "C352"), ("C366", "C367")]
SLIDES = [("C102", "C106", "C112"), ("C313", "C316", "C318"), ("C353", "C354", "C355"), ("C365", "C368", "C370")]
BEATS = dict(
    efx1_beat_left=("C41", "C152"),
    efx1_beat_right=("C150", "C151"),
    efx2_beat_left=("C40", "C284"),
    efx2_beat_right=("C282", "C283"),
)
ROUND = dict(
    efx1_tap=(241.5, 214.5, 14.0),
    efx2_tap=(288.5, 214.5, 14.0),
    efx1_time=(228.5, 234.5, 9.0),
    efx2_time=(275.5, 234.5, 9.0),
    efx1_param_on=(254.5, 285.5, 9.0),
    efx2_param_on=(301.5, 285.5, 9.0),
    efx1_on=(233, 337.5, 16.6),
    efx2_on=(280, 337.5, 16.6),
    phones=(25.5, 336.5, 11.2),
)
LEDS = dict(
    sigpk_led=(13.5, 23.0, "SIG/PK", "#e8a23a", "green with a signal, orange, red at the peak"),
    limiter_led=(254.7, 17.5, "LIMITER", "#58c43c", "green when the limiter is on, red while it works"),
    usb_ch_led=(294.8, 93.5, "CH", "#8fd0f0", "light blue"),
    usb_master_led=(304.3, 93.5, "MASTER", "#8fd0f0", "light blue"),
    **{f"ch{i+1}_cd_led": (52.5 + STEP * i, 20.5, "CD", "#7fdc6a", "green") for i in range(4)},
    **{f"ch{i+1}_phono_led": (64.5 + STEP * i, 20.5, "PHONO", "#f0643a", "orange-red") for i in range(4)},
    **{f"ch{i+1}_usb_led": (80.0 + STEP * i, 39.5, f"{2*i+1}/{2*i+2}", "#8fd0f0", "light blue") for i in range(4)},
)
BLIND = [(48.7, 199.5), (212.8, 199.5)]
TOP_SCREWS = [
    (262, 9),
    (43, 20.5),
    (9.5, 86.5),
    (310, 66),
    (130.7, 206.6),
    (9.5, 298.5),
    (41.5, 298.5),
    (9.5, 347.5),
    (41.5, 347.5),
    (220, 347.5),
    (310, 347.5),
]
FADER_SCREWS = [(52.7, 230.5), (208.8, 230.5), (52.7, 342.5), (208.8, 342.5)]
CH_METER = [rr(46.19 + STEP * i, 78.0, 49.80 + STEP * i, 163.01, 0.3, 3) for i in range(4)]
MASTER_METER = [rr(223.19, 29.49, 226.80, 114.50, 0.3, 3), rr(239.19, 29.49, 242.80, 114.50, 0.3, 3)]
LCD_OPEN, FADER_OPEN = drawn(T, "C153"), drawn(T, "C52")
plain_holes = (
    [circle(x, y, 20.2, 64) for x, y in VOL_RINGS]
    + [circle(x, y, 17.2, 64) for x, y in SELECT]
    + [circle(x, y, 18.2, 64) for x, y in JOGS]
    + [circle(x, y, 9.0) for x, y in KNOB_L_PLAIN + KNOB_M_AT]
    + [circle(x, y, 8.7) for x, y in KNOB_S_AT]
    + [drawn(T, a) for a, _ in SQUARE.values()]
    + [drawn(T, a) for a, _ in CUE_KEY]
    + [drawn(T, a) for a, _ in BEATS.values()]
    + [circle(x, y, d) for x, y, d in ROUND.values()]
    + [circle(q[0], q[1], 3.0, 24) for q in LEDS.values()]
    + [circle(x, y, 3.0, 24) for x, y in BLIND]
    + CH_METER
    + MASTER_METER
    + [LCD_OPEN, FADER_OPEN]
)
through = (
    plain_holes
    + [drawn(T, b) for _, b, _ in LINE_KEY]
    + [drawn(T, b) for _, b, _ in SLIDES]
    + [circle(x, y, 3.0, 24) for x, y in TOP_SCREWS]
)
upper = (
    plain_holes
    + [drawn(T, a) for a, _, _ in LINE_KEY]
    + [drawn(T, a) for a, _, _ in SLIDES]
    + [circle(x, y, 6.2, 32) for x, y in TOP_SCREWS]
)
SUNK = photo(
    0.8, "BT", "depth of the pressed frames round the CD/PHONO keys and the slide switches, from their edges on the photo", 0.4
)


def bounds(q):
    return min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)


def holes_in(area, among):
    a = bounds(area)
    return [
        q
        for q in among
        if bounds(q)[0] > a[0] + 0.02 and bounds(q)[1] > a[1] + 0.02 and bounds(q)[2] < a[2] - 0.02 and bounds(q)[3] < a[3] - 0.02
    ]


def notch(poly, cx, cy, r):
    """an outline with the round bite of a screw taken out where it crosses the edge"""
    dense = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        n = max(1, int(math.dist(a, b) / 0.1))
        dense += [[a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n] for i in range(n)]
    out = [math.hypot(p[0] - cx, p[1] - cy) > r for p in dense]
    if all(out):
        return poly
    k = next(i for i in range(len(dense)) if out[i - 1] and not out[i])  # first point inside
    m = next(i for i in range(len(dense)) if not out[(k + i - 1) % len(dense)] and out[(k + i) % len(dense)])
    keep = [dense[(k + m + i) % len(dense)] for i in range(len(dense) - m)]
    a0, a1 = (math.atan2(q[1] - cy, q[0] - cx) for q in (keep[-1], keep[0]))
    mid = (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))
    ways = []
    for turn in (0, -2 * math.pi, 2 * math.pi):
        d = a1 + turn - a0
        if abs(d) < 2 * math.pi:
            arc = [[cx + r * math.cos(a0 + d * i / 24), cy + r * math.sin(a0 + d * i / 24)] for i in range(1, 24)]
            ways.append((math.dist(arc[11], mid), arc))
    return simplify(keep + min(ways, key=lambda w: w[0])[1] + [keep[0]], 0.02)[:-1]


# the red effect field: its outline as drawn (F0) runs up both sides of the black line between the two strips to the lower edge of the screen;
# the screen opening is joined to that line, so that the field is one outline without a hole there
xl, xr, y0, y1 = 218.98, 311.06, 121.82, 350.71
lx0, ly0, lx1, ly1 = bounds(LCD_OPEN)
arc = lambda cx, cy, a0, a1, r=4.0: [
    [r3(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 8))), r3(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / 8)))]
    for i in range(9)
]
FIELD = (
    arc(264.02 - 4, y1 - 4, 0, 90)
    + arc(xl + 4, y1 - 4, 90, 180)
    + arc(xl + 4, y0 + 4, 180, 270)
    + arc(xr - 4, y0 + 4, 270, 360)
    + arc(xr - 4, y1 - 4, 0, 90)
    + arc(266.02 + 4, y1 - 4, 90, 180)
    + [[266.02, ly1]]
    + arc(lx1 - 1.5, ly1 - 1.5, 90, 0, 1.5)
    + arc(lx1 - 1.5, ly0 + 1.5, 0, -90, 1.5)
    + arc(lx0 + 1.5, ly0 + 1.5, 270, 180, 1.5)
    + arc(lx0 + 1.5, ly1 - 1.5, 180, 90, 1.5)
    + [[264.02, ly1]]
)
FIELD = notch(notch(FIELD, 220, 347.5, 3.1), 310, 347.5, 3.1)
RED_BOXES = {"EFX INS": "F6", "MIC EFX INS": "F5", "EFX SEND 1": "F4", "EFX SEND 2": "F3", "EFX SEND 3": "F2", "EFX SEND 4": "F1"}
CUE_BOXES, BARS = ["F8165", "F8190"], ["F7931", "F6383"]
MIDI_BOX = [rr(49.5 + STEP * i, 56.1, 62.5 + STEP * i, 72.2, 0.8) for i in range(4)]
TAGS = ["F6756", "F6836", "F6859", "F6384"]
SIGNS = {
    "F7017": "power in",
    "F7018": "power out",
    "F8096": "USB sign beside USB A",
    "F6977": "USB sign of USB ASSIGN",
    "F8152": "spanner beside UTILITY",
}
USB_SIGN = drawn(T, "F6832", 0.02)

# ---- 4. pieces of the case -------------------------------------------------------------------------------------------------------
own = lambda q: moved(q, FX / 2, FY / 2)  # top panel: its own middle
layer = lambda q, holes, z, h, c: dict(xy=own(q), holes=[own(o) for o in holes], h=h, at=[0, 0, z], colour=c)
panel_edge = drawn(T, "C1383")
paint = [layer(FIELD, holes_in(FIELD, [q for q in upper if q is not LCD_OPEN and bounds(q)[1] > 190]), 2.0, 0.03, RED)]
paint += [layer(drawn(T, i), holes_in(drawn(T, i), upper), 2.0, 0.03, RED) for i in RED_BOXES.values()]
paint += [layer(q, holes_in(q, upper), 2.0, 0.03, WHITE) for q in MIDI_BOX]
paint += [layer(drawn(T, i), holes_in(drawn(T, i), upper), 2.03, 0.02, WHITE) for i in CUE_BOXES]
paint += [layer(drawn(T, i), [], 2.03, 0.02, WHITE) for i in BARS]
paint += [layer(drawn(T, i, 0.02), [], 2.0, 0.03, WHITE) for i in TAGS + list(SIGNS)]
paint += [layer([[x + STEP * i, y] for x, y in USB_SIGN], [], 2.0, 0.03, WHITE) for i in range(4)]
P.part(
    "top_panel",
    "Top panel",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(corner_r=top(2.0, "corner", 0.2), sunk_frames_depth=SUNK, screw_hole_dia=top(6.2, "countersink", 0.2)),
    profile=dict(
        kind="flat layers with openings; the thin last layers are the red and white printed fields",
        c="drw",
        src="M23",
        tol=0.3,
        base="underside of the panel, 88.2 mm above the desk",
        solids=[layer(panel_edge, through, 0, 1.2, "#16151a"), layer(panel_edge, upper, 1.2, 0.8, "#16151a")] + paint,
    ),
    material="metal sheet, painted (aluminium, est)",
    colour="#16151a",
    finish="semi-gloss black with fine glitter that turns blue-violet in bright light; knobs mirror in it. The red effect fields are a metallic red-brown with small flakes",
    detail=[
        "Overhangs the case: 2 mm on the left and right, 2.4 mm at the rear, 2 mm at the front.",
        "Frames round the CD/PHONO keys (14 x 14) and round the A-THRU-B switches (20 x 12) are pressed in by about 0.8 mm and painted like the panel.",
        "Red fields: one large field round the screen and both effect strips, split below the screen by a 2 mm black line; one box round EFX INS, one round MIC EFX INS and one round each EFX SEND pair.",
        "Two empty 3 mm holes beside the CUE keys of channels 1 and 4.",
        "Eleven black countersunk screws, flush.",
    ],
    refs=[
        ("M23", "outline, openings and all print, to scale"),
        ("BT", "whole panel, switched off"),
        ("GC00", "whole panel, lit"),
        ("GC12", "glitter in the paint"),
        ("BE2", "red field, corner and edge"),
        ("SV33", "item 36 in the exploded view"),
    ],
    build=[
        "Pull up the outline 320 x 357 with corner radius 2 by 1.2 mm with all openings, then a second layer of 0.8 mm with the wider openings of the sunk frames.",
        "Lay the red and white fields on it as a film of 0.03 mm.",
        "Use a clear coat over a black base with fine metallic flakes; the red uses larger flakes.",
        "Print words, dots and lines from dossier.json, all in " + WHITE + ".",
    ],
    unknown=["metal and exact thickness of the paint", "depth of the pressed frames is read off a photo"],
)
shop("top_panel", "top_panel")
FCX, FCY = T["C52"].x, T["C52"].y
SLOT_X = [67 + STEP * i for i in range(4)]
CH_SLOT = lambda i: rr(65.19 + STEP * i, 239.0, 68.81 + STEP * i, 306.05, 0.3, 3)
X_SLOT = rr(102.74, 334.70, 158.76, 338.32, 0.3, 3)
fp = lambda q: moved(q, FCX, FCY)
FP_EDGE = rr(47.89, 225.65, 213.6, 347.37, 1.8)
P.part(
    "fader_panel",
    "Fader panel",
    "plate",
    dict(w=T["C55"].w, d=T["C55"].h, h=est(2.0, "lies flush in the opening of the 2 mm top panel on the same inner sheet", 0.4)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(1.8, "corner", 0.3),
        channel_slot_w=top(3.62, "slot C22", 0.2),
        channel_slot_l=top(67.05, "slot", 0.3),
        crossfader_slot_w=top(3.62, "slot", 0.2),
        crossfader_slot_l=top(56.02, "slot", 0.3),
    ),
    profile=dict(
        kind="flat plate with five slots and four screw holes",
        c="drw",
        src="M23",
        tol=0.3,
        base="underside of the plate",
        solids=[
            dict(
                xy=fp(FP_EDGE),
                holes=[fp(CH_SLOT(i)) for i in range(4)] + [fp(X_SLOT)] + [fp(circle(x, y, 7.0, 32)) for x, y in FADER_SCREWS],
                h=1.2,
                at=[0, 0, 0.8],
                colour="#18171d",
            ),
            dict(
                xy=fp(FP_EDGE),
                holes=[fp(CH_SLOT(i)) for i in range(4)] + [fp(X_SLOT)] + [fp(circle(x, y, 3.4, 24)) for x, y in FADER_SCREWS],
                h=0.8,
                colour="#18171d",
            ),
        ],
    ),
    material="metal sheet, painted",
    colour="#18171d",
    finish="the same black glitter paint as the top panel",
    detail=[
        "Can be taken off alone: four screws in its corners, then the faders can be changed.",
        "Dark gap of about 0.15 mm all round.",
        "Carries the fader scales, the model name, A and B.",
    ],
    refs=[
        ("M23", "outline, slots, scales"),
        ("BL", "close-up"),
        ("GC10", "close-up, lit"),
        ("GC16", "from the left"),
        ("SV33", "item 47"),
    ],
    build=[
        "Pull up the rounded outline, cut the four channel slots, the crossfader slot and four countersunk screw holes.",
        "Set it flush into the 166 x 122 opening of the top panel.",
    ],
    unknown=["thickness"],
)
shop("fader_panel", "fader_panel")

CY = (2.42 + 355.05) / 2  # middle of the case in plan
LEFT_COLS, LEFT_ROWS = [155.5 + 6 * i for i in range(12)], [15.05, 35.05, 55.05]
RIGHT_COLS, RIGHT_ROWS = [44.5 + 6 * i for i in range(15)], [55.05]


def wall(y0, y1, z0, z1, cols, rows, sw=3.0, sh=15.04):
    """an end wall cut into upright strips at the middle of every slot column: [y, z] outlines, y from the middle of the case"""
    r, quarter = sw / 2, [math.radians(15 * i) for i in range(7)]

    def half(yc, s):
        q = []
        for zc in sorted(rows):
            lo, hi = zc - sh / 2, zc + sh / 2
            q += [[yc + s * r * math.sin(a), lo + r - r * math.cos(a)] for a in quarter] + [
                [yc + s * r * math.sin(a), hi - r + r * math.cos(a)] for a in reversed(quarter)
            ]
        return q

    e, out = [y0] + list(cols) + [y1], []
    for a, b in zip(e, e[1:]):
        q = (
            [[a, z0]]
            + (half(a, 1) if a in cols else [])
            + [[a, z1], [b, z1]]
            + (half(b, -1)[::-1] if b in cols else [])
            + [[b, z0]]
        )
        out.append([[r3(y - CY), r3(z)] for y, z in q])
    return out


stadium = lambda x, y, w, h: rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, min(w, h) / 2 - 0.001, 5)
FLOOR_VENTS = [stadium(60 + 20 * i, 237.8 + 6 * k, 15, 3) for i in range(5) for k in range(19)] + [
    stadium(x, 164.3 + 6 * k, 15, 3) for x in (228.1, 248.1) for k in range(15)
]
PAN = (102.0, 183.0, 94.0, 82.0)  # pressed field in the floor: middle x, y, width, depth
cs = lambda q: moved(q, 160, CY)
bend = lambda s: [
    [s * 1.2 - s * 1.2 * math.cos(math.radians(a)), 1.2 - 1.2 * math.sin(math.radians(a))] for a in range(0, 91, 15)
] + [[s * 1.2 - s * 0.2 * math.cos(math.radians(a)), 1.2 - 0.2 * math.sin(math.radians(a))] for a in range(90, -1, -30)]
shift = lambda q, dx: [[r3(x + dx), r3(z)] for x, z in q]
CASE, RAW = "#38363b", "#c9c8c4"
case_solids = [
    dict(
        inset=[[0, 0], [0, 1.0], [2.4, 3.5]],
        w=PAN[2] + 0.8,
        d=PAN[3] + 0.8,
        r=6.4,
        at=[PAN[0] - 160, r3(PAN[1] - CY), 0],
        colour=CASE,
    ),
    dict(inset=[[0, -0.1], [0, 0], [2.6, 2.5]], w=PAN[2], d=PAN[3], r=6.0, at=[PAN[0] - 160, r3(PAN[1] - CY), 0], cut=True),
    dict(box=[316, 1.0, 84.8], at=[0, r3(355.05 - 0.5 - CY), 1.2], colour=CASE),
    dict(cyl=[7.0, 4], at=[153.3 - 160, r3(357 - CY), 74.9], axis=[0, -1, 0], cut=True, colour=CASE),
    dict(pts=shift(bend(-1), r3(355.05 - CY)), d=313.6, turn=90, colour=CASE),
    dict(pts=shift(bend(1), -158), d=350.9, at=[0, r3((2.42 + 353.3) / 2 - CY), 0], colour=CASE),
    dict(pts=shift(bend(-1), 158), d=350.9, at=[0, r3((2.42 + 353.3) / 2 - CY), 0], colour=CASE),
    dict(
        xy=cs(rr(3.2, 2.42, 316.8, 353.85, 0)),
        holes=[cs(q) for q in FLOOR_VENTS] + [cs(rr(PAN[0] - 47.2, PAN[1] - 41.2, PAN[0] + 47.2, PAN[1] + 41.2, 6.2))],
        h=1.0,
        colour=CASE,
    ),
]
case_solids += [
    dict(pts=q, d=1.0, at=[-157.5, 0, 0], turn=90, colour=CASE) for q in wall(2.42, 353.55, 1.2, 86, LEFT_COLS, LEFT_ROWS)
]
case_solids += [
    dict(pts=q, d=1.0, at=[157.5, 0, 0], turn=90, colour=CASE) for q in wall(2.42, 353.55, 1.2, 86, RIGHT_COLS, RIGHT_ROWS)
]
case_solids += [dict(box=[1.0, 0.05, 85], at=[s * 157.5, r3(2.40 - CY), 1.0], colour=RAW) for s in (-1, 1)] + [
    dict(box=[316, 0.05, 1.0], at=[0, r3(2.40 - CY), 0], colour=RAW)
]
P.part(
    "case",
    "Bottom case (floor, front wall and both ends in one bent sheet)",
    "chassis",
    dict(
        w=rear(316.0, "outer width of the case"),
        d=side(352.63, "front wall to rear edge"),
        h=rear(86.0, "underside to upper edge"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet=SKIN,
        end_vent_w=side(3.0, "slot"),
        end_vent_h=side(15.04, "slot"),
        end_vent_pitch=side(6.0, "slot pitch"),
        left_vent_columns=12,
        left_vent_rows=3,
        right_vent_columns=15,
        right_vent_rows=1,
        floor_vent_l=iso(15.0, "floor slot"),
        floor_vent_w=iso(3.0, "floor slot"),
        pressed_field_w=iso(94, "field with the four rubbers"),
        pressed_field_d=iso(82, "field with the four rubbers"),
        pressed_field_depth=iso(2.5, "field with the four rubbers"),
        bend_r=est(1.2, "bend of a 1 mm sheet, looks sharp on the photos", 0.5),
        torque_hole_dia=est(7.0, "a screwdriver goes through; the rubber cap over it is 9.9", 1.5),
    ),
    profile=dict(
        kind="bent sheet",
        c="drw",
        src="M23+M9+SV32+AFB",
        tol=0.8,
        base="underside of the floor, 2.2 mm above the desk",
        solids=case_solids,
    ),
    material="steel sheet 1 mm, bent, painted",
    colour=CASE,
    finish="dark grey, fine textured satin paint; bare light grey metal on the cut edge round the rear panel",
    detail=[
        "Front wall and ends are folded up from the floor. The upright corners at the front are open seams, about 0.5 mm wide, with a small round relief hole at the bottom.",
        "Left end: 12 x 3 upright slots 3 x 15. Right end: 15 x 1 slots of the same size.",
        "Floor: 5 columns of 19 slots at the front left, 2 columns of 15 slots on the right, 15 x 3 mm, 6 mm apart, columns 20 mm apart.",
        "Floor: a field of 94 x 82 mm is pressed in by 2.5 mm; four plastic pegs with rubber rings stand in it.",
        "Front wall: a hole at x 153.3, 75 mm above the case bottom, for the screwdriver that sets the drag of the crossfader, closed by a black rubber cap.",
    ],
    refs=[
        ("M23", "side view, right end with its slots and screws"),
        ("M9", "width and height"),
        ("SV32", "item 4, floor and left end"),
        ("BA", "front wall and left end"),
        ("AFB", "the whole floor"),
        ("GC07", "paint and the open hole in the front wall"),
        ("EDF", "front wall from the right"),
    ],
    build=[
        "Bend the sheet: floor 316 x 352.6, walls 86 high, 1 mm thick, outer bends about 1.2 mm.",
        "Leave a 0.5 mm seam between the front wall and each end.",
        "Cut the slots, press the field in the floor.",
        "Texture: very fine orange-peel bump, roughness about 0.6.",
    ],
    unknown=[
        "the number of slot rows at the front left (19) follows from the pitch and from the end of the slot field on a dark photo; the last ones can not be counted one by one",
        "sheet thickness is estimated",
    ],
)
P.part(
    "inner_sheet",
    "Inner top sheet under the top panel",
    "plate",
    dict(w=est(313.4, "inside the end walls", 1), d=est(350, "inside the case", 2), h=est(1.0, "same sheet as the case", 0.3)),
    look=dict(type="plate"),
    profile=dict(
        kind="flat sheet with rough openings",
        c="est",
        src="SV33",
        tol=2.0,
        base="underside, 87.2 mm above the desk",
        solids=[
            dict(
                xy=rr(-156.7, -175.0, 156.7, 175.0, 0),
                holes=[moved(rr(62.5 + STEP * i, 235, 71.5 + STEP * i, 310, 0.5), 160, CY) for i in range(4)]
                + [
                    moved(rr(99, 331.5, 162.5, 341.5, 0.5), 160, CY),
                    moved(rr(228, 128, 302, 186, 0.5), 160, CY),
                    moved(circle(25.5, 336.5, 14), 160, CY),
                ]
                + [
                    moved(rr(x0 - 1, y0 - 1, x1 + 1, y1 + 1, 0.5), 160, CY)
                    for x0, y0, x1, y1 in (bounds(drawn(T, b)) for _, b, _ in SLIDES)
                ],
                h=1.0,
                colour="#131214",
            )
        ],
    ),
    material="steel sheet",
    colour="#131214",
    finish="dark, only seen as black at the bottom of the gaps round keys and in the slots",
    detail=[
        "The maker calls it the top chassis (exploded view 2, item 35). All circuit boards of the top hang on it.",
        "Only its height matters for the look: it closes the openings 2 mm below the surface.",
    ],
    refs=[("SV33", "item 35, top chassis"), ("BL", "fader slots look black inside"), ("BE1", "gaps round the keys look black")],
    build=[
        "Flat dark sheet right under the top panel, open under the faders, the screen, the headphones jack and the slide switches."
    ],
    unknown=["its real openings: the exploded view shows them only small"],
)
rp = lambda q: moved(q, 160, 43.5, True)
LINE_X = [193.0, 179.0, 164.8, 150.8, 136.6, 122.6, 108.4, 94.4]  # LINE4 PHONO, CD, LINE3 PHONO, CD ...
RCA = [(x, z) for x in LINE_X for z in (58.5, 44.5)] + [
    (227.5, 58.5),
    (213.5, 58.5),
    (227.5, 44.5),
    (213.5, 44.5),
    (242, 44.5),
    (191.5, 28.1),
    (191.5, 14.1),
    (177.5, 28.1),
    (177.5, 14.1),
]
JACKS = dict(
    booth_r=(108.4, 20.1),
    booth_l=(87.2, 20.1),
    send_r=(66.2, 20.1),
    send_l=(45.0, 20.1),
    return_r=(76.7, 50.5),
    return_l=(55.5, 50.5),
    mic2=(22.5, 21.1),
)
MINI = dict(fader2=(272, 59.5), fader1=(257, 59.5), fader4=(272, 44.5), fader3=(257, 44.5))
REAR_VENTS = [
    (a, b)
    for a, b in (
        (83.5, 98.5),
        (102.5, 117.5),
        (121.5, 136.5),
        (154, 165),
        (168, 179),
        (193, 208),
        (212, 227),
        (231, 246),
        (250, 265),
        (279, 290),
        (293, 304),
    )
]
rear_holes = (
    [circle(x, z, 10.8, 32) for x, z in RCA]
    + [circle(x, z, 7.4, 32) for x, z in MINI.values()]
    + [circle(x, z, 9.8, 32) for x, z in JACKS.values()]
    + [circle(x, 20.1, 22.1, 48) for x in (156, 132)]
    + [
        circle(25.5, 47.5, 23.6, 48),
        circle(234, 17.6, 17.1, 40),
        circle(143.7, 76, 5.4, 24),
        rr(267.0, 9.0, 276.0, 17.6, 0.3),
        rr(247.8, 8.79, 261.2, 14.8, 0.5),
        rr(289.5, 12, 310.5, 42, 0.5),
        rr(284.0, 47.7, 310.0, 62.3, 0.5),
    ]
    + [rr(a, z0, b, z0 + 2.5, 1.249, 5) for a, b in REAR_VENTS for z0 in (75.25, 79.75)]
)
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=rear(314.0, "between the case edges"),
        hgt=rear(85.0, "between the case edges"),
        h=side(0.8, "rear panel in the side view", 0.2),
    ),
    look=dict(type="panel"),
    dims=dict(
        vent_h=rear(2.5, "slot"),
        vent_pitch_z=rear(4.5, "slot rows"),
        rca_hole=rear(10.8, "hole"),
        xlr_hole=rear(22.0, "hole"),
        jack_hole=est(9.8, "the washer hides it", 1.0),
    ),
    profile=dict(
        kind="flat panel with openings",
        c="drw",
        src="M9",
        tol=0.3,
        base="inner face, 2.42 mm behind the rear edge of the top panel",
        solids=[dict(xy=rp(rr(3, 1, 317, 86, 0.3)), holes=[rp(q) for q in rear_holes], h=0.8, colour="#0f0e0a")],
    ),
    material="metal sheet, painted",
    colour="#0f0e0a",
    finish="matt black, white print, white title bars with black letters",
    detail=[
        "Fixed with small screws round the edge and between the sockets; each screw sits in a small ring of bare metal.",
        "Two rows of flat slots with round ends along the upper edge.",
        "The bare cut edge of the case shows as a light line of about 1 mm round it.",
    ],
    refs=[
        ("M9", "to scale, every socket and word"),
        ("BR", "whole panel straight on"),
        ("GC01", "whole panel, studio"),
        ("AFR", "owner photo"),
        ("BD", "close-up"),
        ("SV32", "item 5"),
    ],
    build=["Pull up the outline 314 x 85 by 0.8 mm with all openings.", "Print frames, bars and words from the rear print list."],
    unknown=["metal"],
)
P.part(
    "foot",
    "Foot sheet",
    "foot",
    dict(dia=side(20.0, "foot in the side view", 0.2), h=FOOT),
    look=dict(type="foot"),
    dims=dict(loose_thickness=iso(3.1, "side of the disc in the exploded view; 3.12 in the front view", 0.3)),
    profile=dict(
        kind="flat disc", c="drw", src="M23", tol=0.4, base="desk", rz=[[0, 0], [9.6, 0], [10, 0.3], [10, 2.2], [0, 2.2]]
    ),
    material="rubber or felt sheet, self-adhesive",
    colour="#4a4946",
    finish="matt grey, collects dust",
    maker_part="407010011004P",
    refs=[
        ("M23", "side view, two of the four"),
        ("SV32", "item 7, four pieces"),
        ("AFB", "all four on a used unit, worn"),
        ("SV34", "part number"),
    ],
    build=["Flat disc, edge slightly rounded, glued on the floor."],
    unknown=[
        "stuck on by hand: on the photographed unit the rear feet sit about 4 mm nearer to the rear edge than in the drawing"
    ],
)
P.part(
    "protector_rubber",
    "Protector rubber in the pressed field",
    "foot",
    dict(
        dia=drw(12.9, "M5", "seen under the front edge", 0.3),
        h=iso(
            4.7,
            "from the floor of the pressed field down to the desk; loose it is 5.05 mm high in the exploded view and reaches 2.7 mm below the case in the front view",
            0.5,
        ),
    ),
    look=dict(type="foot"),
    profile=dict(kind="ring", c="drw", src="SV32", tol=0.8, base="its lower end, on the desk", rz=ring(6.45, 3.0, 0, 4.7, 0.3)),
    material="rubber",
    colour="#232222",
    finish="matt dark grey",
    maker_part="419010014006P",
    refs=[
        ("SV32", "item 8, four pieces"),
        ("M5", "one of them under the front edge"),
        ("AFB", "used unit: all four are lost, round marks of glue show two of the places"),
        ("SV34", "part number"),
    ],
    build=["Ring of 12.9 mm with a 6 mm hole for the white peg, glued into the pressed field. Carries the mains transformer."],
    dims=dict(hole_dia=iso(6.0, "inner ellipse in the exploded view", 0.5)),
)
P.part(
    "peg",
    "White plastic peg through the floor",
    "other",
    dict(
        dia=photo(4.2, "AFB", "width of the white tip", 0.4),
        h=photo(3.9, "AFB", "from the pressed field to its tip, solved camera", 0.6),
    ),
    look=dict(type="peg"),
    profile=dict(
        kind="round peg with a rounded tip",
        c="photo",
        src="AFB",
        tol=0.8,
        base="its lower tip",
        rz=[[0, 0], [1.3, 0.1], [1.9, 0.6], [2.1, 1.4], [2.1, 3.9], [0, 3.9]],
    ),
    material="nylon",
    colour="#e4e4de",
    finish="matt white",
    detail=[
        "Nylon end of a screw that holds the mains transformer; it comes through the pressed field and ends about 1 mm above the desk, inside the rubber."
    ],
    refs=[("AFB", "four white tips"), ("SV32", "light peg in the middle of each rubber")],
    build=["Short round peg with a rounded tip, inside each protector rubber."],
)
SCREW = lambda r, h, slot, col: [
    dict(
        rz=[
            [0, -0.5],
            [r, -0.5],
            [r, round(h * 0.62, 2)],
            [round(r * 0.72, 2), round(h * 0.86, 2)],
            [round(r * 0.4, 2), h],
            [0, h],
        ],
        colour=col,
    ),
    dict(box=[slot, 0.75, 2], at=[0, 0, round(h - 0.9, 2)], cut=True, colour=col),
    dict(box=[0.75, slot, 2], at=[0, 0, round(h - 0.9, 2)], cut=True, colour=col),
]
P.part(
    "screw_case",
    "Case screw M3 with round head",
    "screw",
    dict(dia=side(6.2, "screw head in the side view", 0.2), h=side(1.87, "head height", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross=rear(3.4, "cross recess", 0.3)),
    profile=dict(kind="pan head with a cross", c="drw", src="M23", tol=0.2, base="wall", solids=SCREW(3.1, 1.87, 3.4, "#201f20")),
    material="steel, black",
    colour="#201f20",
    finish="black to dark nickel, semi-gloss",
    standard="screw_pan_phillips_iso7045",
    maker_part="S06 (3 x 5), S04 (4 x 6)",
    refs=[
        ("BA", "on the left end and the front wall"),
        ("BE2", "close-up at the front right"),
        ("SV36", "screw list"),
        ("M23", "side view"),
    ],
    build=["Turn the head profile, cut the cross."],
)
P.part(
    "screw_rear",
    "Rear panel screw, large",
    "screw",
    dict(dia=rear(6.3, "head", 0.2), h=side(1.83, "head height", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross=rear(3.4, "cross recess", 0.3), bare_ring_dia=photo(7.4, "BR", "ring of bare metal round the head", 0.4)),
    profile=dict(
        kind="pan head with a cross in a thin bright ring",
        c="drw",
        src="M9",
        tol=0.2,
        base="panel",
        solids=SCREW(3.15, 1.83, 3.4, "#201f20") + [dict(rz=ring(3.7, 3.0, -0.02, 0.04), colour="#8f8d88", metal=True)],
    ),
    material="steel, black",
    colour="#201f20",
    finish="black to dark nickel, semi-gloss",
    standard="screw_pan_phillips_iso7045",
    maker_part="S06 (3 x 5 black)",
    refs=[("M9", "places and size"), ("BR", "bare ring round each screw"), ("BD", "close-up"), ("SV36", "screw list")],
    build=["As the case screw, 6.3 mm, with a thin bright ring under it."],
)
P.part(
    "screw_rear_small",
    "Rear panel screw, small",
    "screw",
    dict(dia=rear(5.5, "head", 0.2), h=est(1.6, "head of a 2.6 mm screw of the same kind", 0.3)),
    look=dict(type="screw"),
    dims=dict(cross=rear(3.2, "cross recess", 0.3)),
    profile=dict(kind="pan head with a cross", c="drw", src="M9", tol=0.3, base="panel", solids=SCREW(2.75, 1.6, 3.2, "#201f20")),
    material="steel, black",
    colour="#201f20",
    finish="black, semi-gloss",
    maker_part="S05 (2.6 x 5 black)",
    refs=[("M9", "places and size"), ("BR", "between the sockets"), ("SV36", "nine pieces")],
    build=["As the case screw, 5.5 mm."],
)
P.part(
    "screw_top",
    "Top panel screw, countersunk",
    "screw",
    dict(dia=top(5.2, "head", 0.2), h=est(1.0, "flush head in a 6.2 mm countersink", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(2.6, "cross of a 2.6 mm screw", 0.4), countersink_dia=top(6.2, "outer circle", 0.2)),
    profile=dict(
        kind="flat head with a cross",
        c="drw",
        src="M23",
        tol=0.3,
        base="0.1 mm below the top face",
        solids=[
            dict(rz=[[0, -1.0], [1.2, -1.0], [2.6, -0.2], [2.6, 0], [0, 0]], colour="#141314"),
            dict(box=[2.6, 0.55, 2], at=[0, 0, -0.6], cut=True),
            dict(box=[0.55, 2.6, 2], at=[0, 0, -0.6], cut=True),
        ],
    ),
    material="steel, black",
    colour="#141314",
    finish="black, semi-gloss",
    maker_part="S07 (2.6 x 6)",
    refs=[("M23", "eleven places"), ("BE2", "front right corner"), ("BT", "all of them"), ("SV36", "screw list")],
    build=["Flat head level with the panel in a slightly wider countersink."],
)
P.part(
    "screw_fader_panel",
    "Fader panel screw, countersunk",
    "screw",
    dict(dia=top(6.0, "head", 0.2), h=est(1.0, "flush head in a 7 mm countersink", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross=est(3.2, "cross of a 3 mm screw", 0.4), countersink_dia=top(7.0, "outer circle", 0.2)),
    profile=dict(
        kind="flat head with a cross",
        c="drw",
        src="M23",
        tol=0.3,
        base="0.1 mm below the top face",
        solids=[
            dict(rz=[[0, -1.0], [1.5, -1.0], [3.0, -0.2], [3.0, 0], [0, 0]], colour="#2c2b2d"),
            dict(box=[3.2, 0.65, 2], at=[0, 0, -0.6], cut=True),
            dict(box=[0.65, 3.2, 2], at=[0, 0, -0.6], cut=True),
        ],
    ),
    material="steel, dark nickel",
    colour="#2c2b2d",
    finish="dark nickel, a little brighter than the top panel screws",
    maker_part="S08 (3 x 6)",
    refs=[("M23", "four places"), ("BL", "close-up"), ("GC10", "close-up, lit"), ("SV36", "screw list")],
    build=["Flat head level with the fader panel."],
)
P.part(
    "rubber_cap",
    "Rubber cap over the crossfader torque hole",
    "other",
    dict(dia=drw(9.9, "M5", "cap in the front view", 0.3), h=side(3.0, "cap in the side view", 0.4)),
    look=dict(type="cap"),
    dims=dict(flat_dia=drw(4.0, "M5", "inner circle", 0.4)),
    profile=dict(
        kind="domed plug",
        c="drw",
        src="M5",
        tol=0.4,
        base="front wall",
        rz=[[0, 0], [4.95, 0], [4.95, 0.9], [4.6, 1.8], [3.7, 2.5], [2.6, 2.9], [2.0, 3.0], [0, 3.0]],
    ),
    material="rubber",
    colour="#151416",
    finish="matt black",
    maker_part="413510014003P",
    refs=[
        ("M5", "front view"),
        ("BA", "on the front wall"),
        ("BL", "from above"),
        ("GC07", "the open hole with a screwdriver"),
        ("SV33", "CAP"),
    ],
    build=["Turn the dome, stand it out of the front wall. Pull it out to turn the torque screw of the FLEX FADER."],
)
P.part(
    "board_support",
    "Push-in board support on the right end",
    "other",
    dict(dia=side(9.6, "round head in the side view", 0.3), h=est(1.0, "flat snap head", 0.6)),
    look=dict(type="cap"),
    profile=dict(
        kind="flat round head",
        c="drw",
        src="M23",
        tol=0.4,
        base="end wall",
        rz=[[0, 0], [4.8, 0], [4.8, 0.6], [4.2, 1.0], [0, 1.0]],
    ),
    material="nylon",
    colour="#1c1b1d",
    finish="matt black (est)",
    refs=[("M23", "side view, right end"), ("SV32", "item 14, PWB support")],
    build=["Flat disc on the right end."],
    unknown=["colour and height: no photo of the right end was found"],
)
for i, name, colour, metal, refs in (
    (
        "locating_pin_front",
        "Locating pin in an oval hole, front wall",
        "#29282b",
        False,
        [("M5", "front view, two pieces"), ("BE2", "close-up at the front right corner"), ("BA", "both on the front wall")],
    ),
    (
        "locating_pin_rear",
        "Locating pin in an oval hole, rear edge",
        "#b4b0a4",
        True,
        [("M9", "rear view, two pieces"), ("BR", "both, bare metal"), ("AFR", "both, bare metal")],
    ),
):
    P.part(
        i,
        name,
        "other",
        dict(
            w=drw(3.1, "M5", "oval hole", 0.3),
            hgt=drw(4.1, "M5", "oval hole", 0.3),
            h=est(0.3, "a pressed dowel that ends just above the sheet", 0.3),
        ),
        look=dict(type="mark"),
        dims=dict(pin_dia=photo(2.6, "BE2", "round pin in the hole", 0.4)),
        profile=dict(
            kind="dark oval hole with a round pin in it",
            c="drw",
            src="M5",
            tol=0.4,
            base="wall",
            solids=[
                dict(xy=stadium(0, 0, 3.1, 4.1), h=0.04, colour="#0a0a0a"),
                dict(rz=[[0, 0], [1.3, 0], [1.3, 0.15], [1.1, 0.3], [0, 0.3]], colour=colour, metal=metal),
            ],
        ),
        material="steel" + (", bare" if metal else ", painted with the case"),
        colour=colour,
        finish="bare light metal" if metal else "as the wall",
        refs=refs,
        build=["Dark oval hole 3.1 x 4.1 mm.", "Round pin of 2.6 mm in it, 0.3 mm proud."],
        unknown=["height of the pin"],
    )
P.part(
    "slot_mark",
    "Small slot with a bent tab inside",
    "other",
    dict(w=side(2.0, "lanced slot", 0.3), hgt=photo(3.6, "AFB", "length of the slot", 0.5), h=est(0.05, "dark opening", 0.05)),
    look=dict(type="mark"),
    profile=dict(kind="flat mark", c="drw", src="M23", tol=0.4, base="wall", xy=rr(-1, -1.8, 1, 1.8, 0.3)),
    material="opening",
    colour="#050505",
    finish="dark opening",
    refs=[("M23", "right end"), ("SV32", "floor and left end"), ("BA", "left end, above the slots"), ("AFB", "floor")],
    build=["Small dark slot in the sheet."],
)
P.part(
    "tab",
    "Bare metal tab of the inner frame",
    "other",
    dict(w=photo(1.9, "AFB", "tab", 0.4), hgt=photo(3.6, "AFB", "tab", 0.5), h=est(0.5, "bent sheet lying on the floor", 0.3)),
    look=dict(type="mark"),
    profile=dict(kind="flat tab", c="photo", src="AFB", tol=0.5, base="floor", xy=rr(-0.95, -1.8, 0.95, 1.8, 0.4)),
    material="zinc plated steel",
    colour="#c9cac6",
    finish="bare light metal",
    refs=[("AFB", "two light tabs near the rear edge"), ("SV32", "floor")],
    build=["Small light tab that comes through a slot."],
)
P.part(
    "round_sheet",
    "Round sheet glued on the floor",
    "label",
    dict(dia=iso(30.0, "item 9", 0.6), h=est(0.2, "thin self-adhesive sheet", 0.1)),
    look=dict(type="label"),
    profile=dict(
        kind="flat disc", c="drw", src="SV32", tol=0.6, base="floor", rz=[[0, 0], [15, 0], [15, 0.15], [14.9, 0.2], [0, 0.2]]
    ),
    material="plastic film",
    colour="#2f2d32",
    finish="as dark as the floor, a little smoother; its edge shines",
    detail=["Covers the head of the earth screw. No print was seen on it."],
    refs=[("SV32", "item 9, SHEET, one piece"), ("AFB", "its rear edge shines"), ("SV34", "item 9")],
    build=["Thin dark disc on the floor."],
    unknown=["colour of a clean piece", "thickness"],
)
P.part(
    "floor_stud",
    "Pressed-in stud, seen from below",
    "other",
    dict(dia=photo(3.6, "AFB", "round mark", 0.6), h=est(0.1, "flush with the floor", 0.1)),
    look=dict(type="mark"),
    profile=dict(
        kind="flat round mark with a dent",
        c="photo",
        src="AFB",
        tol=0.6,
        base="floor",
        rz=[[0, 0], [1.8, 0], [1.8, 0.08], [1.5, 0.12], [0.6, 0.02], [0, 0.02]],
    ),
    material="steel, painted over",
    colour="#55545a",
    finish="as the floor, edge a little brighter",
    detail=["Heads of the board stand-offs that are pressed into the floor."],
    refs=[("AFB", "fourteen round marks"), ("SV32", "nine of the stand-offs inside, at the same places")],
    build=["Small round mark in the floor."],
)
P.part(
    "caution_label",
    "Caution label, left end",
    "label",
    dict(
        w=photo(77.0, "BA", "left end laid straight", 1.0),
        hgt=photo(46.2, "BA", "left end laid straight", 1.0),
        h=est(0.1, "sticker", 0.05),
    ),
    look=dict(type="label"),
    profile=dict(kind="flat sticker", c="photo", src="BA", tol=1.0, base="end wall", xy=rr(-38.5, -23.1, 38.5, 23.1, 0.8)),
    material="printed film",
    colour="#1b1b1d",
    finish="black with white print and a thin light border",
    printed=dict(
        text=[
            "WARNING : SHOCK HAZARD - DO NOT OPEN.",
            "AVIS : RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR.",
            "CAUTION : SHOCK HAZARD. DO NOT REMOVE SCREWS.",
            "ATTENTION : RISQUE DE CHOC ELECTRIQUE. NE PAS ENLEVER LES VIS.",
            "three lines in Japanese",
        ],
        sign="white triangle with a bolt in a frame of its own at the right",
        colour="#e8e8e8",
        places="left_panel.prints in dossier.json",
    ),
    refs=[("BA", "readable on the left end"), ("SV32", "item 89")],
    build=["Flat black sticker behind the slots of the left end, white words in four languages, white warning triangle."],
    unknown=["the three Japanese lines are too small to read: drawn as fine bars"],
)
P.part(
    "rating_label",
    "Rating plate, left end",
    "label",
    dict(
        w=photo(65.4, "BA", "left end laid straight", 1.0),
        hgt=photo(36.2, "BA", "left end laid straight", 1.0),
        h=est(0.1, "sticker", 0.05),
    ),
    look=dict(type="label"),
    profile=dict(kind="flat sticker", c="photo", src="BA", tol=1.0, base="end wall", xy=rr(-32.7, -18.1, 32.7, 18.1, 0.5)),
    material="printed film",
    colour="#d9d9da",
    finish="white with grey print",
    printed=dict(
        text=["CE", "SERIAL NO."],
        note="maker name (leave blank), CE sign, crossed-out bin, frame with the serial number, small address lines; lower part a grey pattern",
        colour="#4a4a4c",
    ),
    refs=[("BA", "readable on the left end"), ("SV32", "item 90")],
    build=["Flat white sticker near the rear edge of the left end. Leave the maker name blank."],
    unknown=[
        "small print: only its lines are placed",
        "the exploded view draws it smaller (45.5 x 28.8 mm), the photographed European unit has the size given here",
    ],
)
for i, name, w, h, what in (
    (
        "us_label",
        "Safety mark, USA and Canada",
        20.1,
        20.3,
        "label 91, safety mark on the rear panel between MIDI OUT and REC OUT; matt silver-grey with white letters",
    ),
    ("fcc_label", "FCC notice, USA and Canada", 34.2, 45.5, "label 92, left end of US units"),
    ("strip_label", "Strip label, USA and Canada", 17.3, 2.7, "label 93, left end of US units"),
):
    P.part(
        i,
        name,
        "label",
        dict(
            w=photo(w, "LMR", "laid straight on the frames beside it", 0.4) if i == "us_label" else iso(w, "label"),
            hgt=photo(h, "LMR", "laid straight on the frames beside it", 0.4) if i == "us_label" else iso(h, "label"),
            h=est(0.1, "sticker", 0.05),
        ),
        look=dict(type="label"),
        profile=dict(
            kind="flat sticker",
            c="photo" if i == "us_label" else "drw",
            src="LMR" if i == "us_label" else "SV32",
            tol=0.8,
            base="wall",
            xy=rr(-w / 2, -h / 2, w / 2, h / 2, 0.4),
        ),
        material="printed film",
        colour=dict(us_label="#55555a", fcc_label="#1b1b1d", strip_label="#d9d9da")[i],
        finish="printed",
        detail=[what + "; not on European units"],
        refs=[("SV32", what), ("SV34", "parts list, versions E2 and E3")]
        + ([("LMR", "on a used US unit")] if i == "us_label" else []),
        build=["Flat sticker, only for the US version."],
        unknown=(
            [
                "leave the mark of the test house blank; the exploded view draws the label 11.4 x 17.1 mm, the photographed US unit has 20.1 x 20.3 mm"
            ]
            if i == "us_label"
            else [
                "print: no picture of the left end of a US unit was found",
                "exact place: read off the exploded view, where labels hang on lines of free length",
            ]
        ),
    )

# ---- 5. knobs, rings, keys, lights, screen, faders ---------------------------------------------------------------------------------
INK = "#e6e7ea"  # white pointers, inlays and lines
polar = lambda r, deg, z: [r3(r * math.sin(math.radians(deg))), r3(-r * math.cos(math.radians(deg))), z]


def flutes(line, dia, colour, n=12):
    """n grooves pulled along the side of a turned body; line = [radius of the middle of the groove, height]"""
    return [dict(path=[polar(r, 360 * k / n, z) for r, z in line], dia=dia, cut=True, colour=colour) for k in range(n)]


def pointer(line, inner, wide, colour=INK):
    """a raised rib that runs up the side and over the top edge, at the rear of the knob"""
    return dict(pts=[[-r, z] for r, z in line] + [[-r, z] for r, z in inner], d=wide, turn=90, colour=colour)


turn_300 = dict(
    kind="rotate",
    axis="z",
    range_deg=est(270, "the printed end marks stand at -120 and +120 degrees, the stop lies a little behind them", 40),
    positions="pointer to the rear = middle",
)
PUSH = lambda mm=0.5: dict(kind="press", axis="z", travel_mm=est(mm, "tact switch under the key", 0.3))
soft = "plastic with a soft matt skin"
BLACK_L, GREY_M = "#2c2a2d", "#66656b"
P.part(
    "knob_l",
    "Large knob, black, white pointer (KNOB L)",
    "knob",
    dict(dia=C(280, 74.5, 16.58).w, h=side(22.0, "pointer top")),
    look=dict(type="knob", style="rubber", cap_color=BLACK_L, pointer_color=INK),
    dims=dict(
        skirt_dia=C(280, 74.5, 16.58).w,
        skirt_from=side(1.18, "gap under the skirt"),
        skirt_to=side(2.79, "skirt"),
        body_dia_low=side(14.04, "body above the skirt"),
        body_dia_top=side(11.16, "body below the top edge"),
        body_h=side(21.39, "middle of the top"),
        flute_w=top(1.51, "groove"),
        flute_pitch_deg=top(30, "groove", 1),
        pointer_w=top(1.2, "white rib", 0.1),
        pointer_r_in=top(2.3, "inner end of the rib"),
        pointer_r_out=top(7.84, "outer end of the rib"),
    ),
    profile=dict(
        kind="turned body with 12 grooves, a flat skirt and a raised white rib",
        c="drw",
        src="M23",
        tol=0.25,
        base="top face",
        solids=[
            dict(
                rz=[
                    [0, 2.6],
                    [7.02, 2.6],
                    [6.81, 6.4],
                    [6.6, 9.8],
                    [6.6, 13.39],
                    [6.39, 15],
                    [6.22, 16.61],
                    [6.0, 18.22],
                    [5.58, 19.83],
                    [5.58, 20.22],
                    [5.41, 20.6],
                    [4.98, 20.6],
                    [4.6, 21.02],
                    [3.46, 21.16],
                    [2.31, 21.29],
                    [1.15, 21.37],
                    [0, 21.39],
                ],
                colour=BLACK_L,
            )
        ]
        + flutes([[7.17, 2.4], [6.75, 13.4], [6.2, 18.2], [5.9, 20], [5.87, 21.4]], 1.51, BLACK_L)
        + [
            dict(rz=[[0, 1.18], [8.3, 1.18], [8.3, 2.6], [8.1, 2.79], [0, 2.79]], colour=BLACK_L),
            dict(cyl=[6.0, 3.2], at=[0, 0, -2], colour="#b9b8b4", metal=True),
            pointer(
                [[7.8, 2.78], [7.42, 13.4], [7.02, 17.3], [6.62, 20], [6.04, 21.23], [4.81, 21.82], [3.41, 21.99], [2.42, 22.0]],
                [[2.3, 21.1], [4.9, 20.3], [5.4, 19.6], [5.9, 2.78]],
                1.2,
            ),
        ],
    ),
    material=soft,
    colour=BLACK_L,
    finish="matt black, dust shows on it; pointer smooth white",
    detail=[
        "Twelve grooves, 30 degrees apart; the white pointer rib fills the one at the rear.",
        "The rib starts at the skirt, runs up the side and over the top edge and ends 2.3 mm from the middle.",
        "1.2 mm of the metal shaft and its nut can be seen under the skirt.",
    ],
    motion=turn_300,
    mount="push fit on the 6 mm shaft of a small pot",
    refs=[
        ("M23", "seen from above and from the side, to scale"),
        ("BE2", "close-up of four of them"),
        ("GC02", "in front of the blue background"),
        ("GC12", "a row of them"),
        ("SV33", "item KNOB L"),
    ],
    build=[
        "Turn the body.",
        "Cut twelve round grooves along the side.",
        "Add the thin skirt.",
        "Add the white rib over the rear groove, 0.6 mm higher than the top.",
    ],
)
shop("knob_l", "knob_l")
P.spare(
    "knob_l",
    SPARE["pot"][0],
    next(r["url"] for r in P.saved if r["file"].endswith(SPARE["pot"][1])),
    next(r.get("page") or r["url"] for r in P.saved if r["file"].endswith(SPARE["pot"][1])),
    SPARE["pot"][2],
)
P.part(
    "knob_m",
    "Middle knob, grey, white pointer (KNOB M)",
    "knob",
    dict(dia=C(16.5, 39.5, 13.6).w, h=side(21.61, "pointer top")),
    look=dict(type="knob", style="grey", cap_color=GREY_M, pointer_color=INK),
    dims=dict(
        skirt_dia=C(16.5, 39.5, 13.6).w,
        skirt_from=side(1.18, "gap under the skirt"),
        skirt_to=side(2.79, "skirt"),
        body_dia_low=side(11.24, "body above the skirt"),
        body_dia_top=side(10.48, "body below the top edge"),
        body_h=side(21.23, "middle of the top"),
        flute_w=top(1.0, "groove"),
        flute_pitch_deg=top(30, "groove", 1),
        pointer_w=top(0.83, "white rib", 0.1),
        pointer_r_in=top(1.9, "inner end of the rib"),
        pointer_r_out=side(6.04, "outer end of the rib"),
    ),
    profile=dict(
        kind="turned body with 12 grooves, a flat skirt and a raised white rib",
        c="drw",
        src="M23",
        tol=0.25,
        base="top face",
        solids=[
            dict(
                rz=[
                    [0, 2.6],
                    [5.62, 2.6],
                    [5.41, 8.4],
                    [5.41, 13.8],
                    [5.24, 19.4],
                    [5.24, 20.0],
                    [4.81, 20.42],
                    [4.43, 20.8],
                    [3.3, 20.92],
                    [2.25, 21.07],
                    [1.19, 21.17],
                    [0, 21.23],
                ],
                colour=GREY_M,
            )
        ]
        + flutes([[5.62, 2.4], [5.45, 8.4], [5.4, 19.4], [5.4, 21.3]], 1.0, GREY_M)
        + [
            dict(rz=[[0, 1.18], [6.8, 1.18], [6.8, 2.6], [6.6, 2.79], [0, 2.79]], colour=GREY_M),
            dict(cyl=[6.0, 3.2], at=[0, 0, -2], colour="#b9b8b4", metal=True),
            pointer(
                [
                    [6.04, 2.79],
                    [5.83, 19.4],
                    [5.83, 19.83],
                    [5.41, 20.59],
                    [4.65, 21.23],
                    [3.04, 21.39],
                    [2.23, 21.61],
                    [2.01, 21.61],
                ],
                [[1.9, 20.9], [4.4, 20.4], [4.9, 19.8], [4.9, 2.79]],
                0.83,
            ),
        ],
    ),
    material=soft,
    colour=GREY_M,
    finish="matt mid grey; pointer smooth white",
    detail=["As the large knob, slimmer and grey: TRIM, channel LEVEL, MIC LEVEL, PAN and phones LEVEL."],
    motion=turn_300,
    mount="push fit on the 6 mm shaft of a small pot",
    maker_part="412510032015P",
    refs=[
        ("M23", "seen from above and from the side, to scale"),
        ("GC12", "four channel LEVEL knobs"),
        ("BF", "PAN and LEVEL close up"),
        ("GC16", "from the left"),
        ("SV33", "item KNOB M"),
    ],
    build=["Turn the body.", "Cut twelve round grooves of 1 mm.", "Add the skirt and the white rib."],
)
BLACK_S = "#232225"
P.part(
    "knob_s",
    "Small knob, black, white bar on top (KNOB S)",
    "knob",
    dict(dia=C(233, 17.5, 11.6).w, h=side(13.2, "top of the dome")),
    look=dict(type="knob", style="rubber", cap_color=BLACK_S, pointer_color=INK),
    dims=dict(
        skirt_dia=C(233, 17.5, 11.6).w,
        skirt_from=side(1.18, "gap under the skirt"),
        skirt_to=side(1.97, "skirt"),
        body_dia_low=side(9.9, "body above the skirt"),
        body_dia_top=side(8.9, "body at 12.2 mm"),
        flute_w=top(1.0, "groove"),
        flute_pitch_deg=top(30, "groove", 1),
        pointer_w=top(0.81, "white bar", 0.1),
        pointer_r_in=top(1.5, "white bar"),
        pointer_r_out=top(4.0, "white bar"),
    ),
    profile=dict(
        kind="turned body with 12 grooves and a flat skirt; the white bar lies in the top",
        c="drw",
        src="M23",
        tol=0.25,
        base="top face",
        solids=[dict(rz=[[0, 1.8], [4.96, 1.8], [4.7, 7], [4.45, 12.2], [4.15, 12.8], [2.5, 13.1], [0, 13.2]], colour=BLACK_S)]
        + flutes([[4.82, 1.6], [4.6, 7], [4.34, 12.4], [4.2, 13.4]], 1.0, BLACK_S)
        + [
            dict(rz=[[0, 1.18], [5.8, 1.18], [5.8, 1.8], [5.65, 1.97], [0, 1.97]], colour=BLACK_S),
            dict(cyl=[6.0, 3.2], at=[0, 0, -2], colour="#b9b8b4", metal=True),
            dict(box=[0.81, 2.5, 0.35], r=0.38, at=[0, -2.75, 12.8], colour=INK),
        ],
    ),
    material=soft,
    colour=BLACK_S,
    finish="matt black; bar smooth white",
    detail=["Only on BAL and on the two CONTOUR knobs."],
    motion=turn_300,
    mount="push fit on the 6 mm shaft of a small pot",
    maker_part="412510036000P",
    refs=[
        ("M23", "seen from above and from the side"),
        ("BF", "the two CONTOUR knobs close up"),
        ("GC06", "BAL beside the master meter"),
        ("SV33", "item KNOB S"),
    ],
    build=[
        "Turn the body.",
        "Cut twelve grooves.",
        "Add the skirt.",
        "Lay a white bar 0.8 x 2.5 mm into the top, from 1.5 to 4 mm from the middle.",
    ],
)
BAR = [
    [5.96, 5.96],
    [5.82, 6.24],
    [5.42, 6.8],
    [5.05, 7.39],
    [4.7, 7.98],
    [4.39, 8.59],
    [4.1, 9.22],
    [3.84, 9.86],
    [3.61, 10.51],
    [3.41, 11.17],
    [3.24, 11.84],
    [3.1, 12.51],
    [2.99, 13.19],
    [2.91, 13.88],
    [2.58, 18.84],
    [2.32, 19.27],
    [1.87, 19.54],
]
P.part(
    "knob_sel",
    "Source selector knob with a grip bar (KNOB SEL)",
    "knob",
    dict(dia=C(58.5, 39.5, 12.2).w, h=side(19.69, "top of the bar")),
    look=dict(type="rotary_switch", style="rubber", cap_color=BLACK_L, pointer_color=INK),
    dims=dict(
        foot_dia=side(12.22, "foot"),
        bar_w_top=side(5.16, "bar near its top"),
        bar_w_mid=side(6.2, "bar at 12.5 mm"),
        bar_l=side(11.2, "bar from front to rear at 18 mm"),
        pointer_w=top(1.15, "white inlay", 0.1),
        pointer_l=top(3.24, "white inlay", 0.15),
        pointer_r=top(3.05, "middle of the inlay", 0.15),
        step_deg=top(30, "angle between two sources", 1),
    ),
    profile=dict(
        kind="turned foot that narrows to a bar with hollow sides",
        c="drw",
        src="M23",
        tol=0.25,
        base="top face",
        solids=[
            dict(
                rz=[
                    [0, 1.6],
                    [5.9, 1.6],
                    [6.0, 2.0],
                    [5.96, 5.96],
                    [5.78, 12],
                    [5.6, 18.2],
                    [5.4, 18.8],
                    [5.0, 19.02],
                    [3.3, 19.45],
                    [1.6, 19.72],
                    [0, 19.82],
                ],
                within=dict(pts=[[6.6, 1.0]] + BAR + [[0, 19.69]] + [[-x, z] for x, z in reversed(BAR)] + [[-6.6, 1.0]], d=14),
                colour=BLACK_L,
            ),
            dict(box=[1.15, 3.24, 0.35], r=0.57, at=[0, -3.05, 19.2], colour=INK),
        ],
    ),
    material=soft,
    colour=BLACK_L,
    finish="matt black; inlay smooth white",
    detail=[
        "The bar runs from front to rear when the pointer looks to the rear; its two long sides are hollow.",
        "The white inlay on the top marks the chosen source.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        steps="six positions 30 degrees apart: LN1 -60, LN2 -30, LN3 0, LN4 +30, the digital input +60, USB +90 degrees",
        range_deg=top(150, "first to last printed mark round the knob", 2),
    ),
    refs=[
        ("M23", "seen from above and from the side"),
        ("GC12", "channels 2 to 4"),
        ("BT", "from above"),
        ("SV33", "item KNOB SEL"),
        ("SV05", "rotary switch 6-1: six positions"),
    ],
    build=["Turn the foot.", "Keep only what lies in the bar outline.", "Lay a white stadium 1.15 x 3.24 mm into the top."],
)
shop("knob_sel", "knob_sel")
P.part(
    "knob_jog",
    "Push encoder knob EFX SELECT (KNOB JOG)",
    "encoder",
    dict(
        dia=(
            C(241.5, 252.5, 14.0, tol=0.3).w
            if any(abs(f["w"] - 14.0) < 0.3 and math.hypot(f["x"] - 241.5, f["y"] - 252.5) < 0.4 for f in T.F.values())
            else side(14.0, "knob in the side view")
        ),
        h=side(9.0, "top"),
    ),
    look=dict(type="encoder", style="rubber no_pointer", cap_color=BLACK_L),
    dims=dict(
        top_dia=side(12.6, "flat top"),
        dish_dia=top(9.99, "circle on the top"),
        dish_depth=est(1.5, "shadow in the dish on the photos", 0.6),
        flute_w=top(1.51, "groove"),
        flute_pitch_deg=top(30, "groove", 1),
    ),
    profile=dict(
        kind="turned body with 12 grooves and a dished top",
        c="drw",
        src="M23",
        tol=0.3,
        base="top face",
        solids=[
            dict(
                rz=[
                    [0, 0.2],
                    [7.0, 0.2],
                    [6.8, 8.2],
                    [6.65, 8.65],
                    [6.3, 9.0],
                    [5.0, 9.0],
                    [4.2, 8.4],
                    [3, 7.9],
                    [1.5, 7.6],
                    [0, 7.5],
                ],
                colour=BLACK_L,
            )
        ]
        + flutes([[7.355, 0], [7.355, 9.3]], 1.51, BLACK_L),
    ),
    material=soft,
    colour=BLACK_L,
    finish="matt black",
    detail=["No pointer. The top is hollow for a finger tip. Turn it to choose an effect, push it to enter."],
    motion=dict(
        kind="rotate and press", axis="z", range_deg="endless", travel_mm=est(0.5, "push switch of a small encoder", 0.3)
    ),
    maker_part="412510037102P",
    refs=[("M23", "seen from above and from the side"), ("BE1", "both of them"), ("GC11", "lit"), ("SV33", "item KNOB JOG")],
    build=["Turn the body with a hollow top.", "Cut twelve grooves of 1.5 mm."],
    unknown=["depth of the hollow"],
)
OFF_RING = "#5e6a78"
lens = "translucent plastic, printed dull blue-grey from the inside or tinted"
for i, name, dia, rz, n, refs, light in (
    (
        "ring_vol",
        "Light ring round a large knob (LENS RING VOL)",
        20.0,
        [[4.5, -1.5], [10.0, -1.5], [10.0, 0.05], [8.7, 0.6], [4.5, 0.6], [4.5, -1.5]],
        "424510015105P",
        [
            ("M23", "seen from above and from the side"),
            ("GC12", "lit red round the tone knobs"),
            ("BE2", "off, round DRY/WET"),
            ("SV33", "item LENS RING VOL"),
        ],
        "round the tone knobs orange-red for a line or digital source, blue for a USB source; EFX 1 red, EFX 2 green round DRY/WET",
    ),
    (
        "ring_sel",
        "Light ring round a source selector (LENS RING SEL)",
        16.9,
        [
            [4.5, -1.5],
            [8.45, -1.5],
            [8.45, 0],
            [7.5, 0.45],
            [6.88, 0.6],
            [6.7, 1.2],
            [6.45, 1.6],
            [6.05, 1.95],
            [5.6, 1.95],
            [4.5, 1.7],
            [4.5, -1.5],
        ],
        "424510014102P",
        [
            ("M23", "seen from above and from the side"),
            ("GC12", "lit round the four selectors"),
            ("BT", "off"),
            ("SV33", "item LENS RING SEL"),
        ],
        "red for a line or digital source, blue for USB",
    ),
    (
        "ring_jog",
        "Light ring round the EFX SELECT knob (LENS RING JOG)",
        18.0,
        [[4.5, -1.5], [9.0, -1.5], [9.0, 0.05], [7.7, 0.6], [4.5, 0.6], [4.5, -1.5]],
        "424510016108P",
        [
            ("M23", "seen from above and from the side"),
            ("GC11", "lit red and green"),
            ("BE1", "off"),
            ("SV33", "item LENS RING JOG"),
        ],
        "EFX 1 red, EFX 2 green",
    ),
):
    x, y = dict(ring_vol=(280, 19), ring_sel=(58.5, 39.5), ring_jog=(241.5, 252.5))[i]
    P.part(
        i,
        name,
        "lens",
        dict(dia=C(x, y, dia, tol=0.3).w, h=side(max(q[1] for q in rz), "height above the panel")),
        look=dict(type="lamp", style="ring"),
        dims=dict(
            opening_dia=top(dia + 0.2, "opening in the panel", 0.3), flat_dia=side(2 * rz[3][0], "upper edge of the slope")
        ),
        profile=dict(kind="turned ring with a hole for the shaft", c="drw", src="M23", tol=0.25, base="top face", rz=rz),
        material=lens,
        colour=OFF_RING,
        finish="matt, milky; dull blue-grey when it is off",
        light=dict(colour="#ff4a26", where="the whole ring glows evenly", when=light),
        maker_part=n,
        refs=refs,
        build=[
            "Turn the ring with its sloping edge.",
            "Put a light under it: the ring itself glows, the panel round it stays dark.",
        ],
        unknown=["inner diameter: hidden under the knob"],
    )
KEY_IN = [[0, -1.9], [0, 1.4], [0.35, 1.95], [1.2, 2.2]]
KEY_WHITE, KEY_BLACK = "#e3e3e6", "#1d1d1d"


def key_part(
    id,
    name,
    w,
    d,
    h,
    colour,
    refs,
    light=None,
    r=0.5,
    opening=None,
    solids=None,
    src=None,
    detail=(),
    number=None,
    unknown=(),
    kind="button",
    style="white",
    **kw,
):
    steps = [[a, z if z < 0 else r3(z * float(h) / 2.2)] for a, z in KEY_IN]
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=est(r, "drawn as a small round corner", 0.2)),
        look=dict(type="button", style=style, cap_color=colour),
        dims=dict(
            opening_w=opening[0],
            opening_d=opening[1],
            opening_corner_r=top(1.0, "corner of the opening", 0.2),
            edge=side(0.8, "the edge is rounded over this height", 0.3),
        ),
        profile=dict(
            kind="rounded key with a softly arched top",
            c="drw",
            src=src or "M23",
            tol=0.3,
            base="top face",
            solids=solids or [dict(inset=steps, w=float(w), d=float(d), r=r, colour=colour)],
        ),
        material="plastic, translucent" if light else "plastic",
        colour=colour,
        finish="matt",
        detail=list(detail),
        light=light,
        motion=PUSH(),
        maker_part=number,
        refs=refs,
        unknown=list(unknown),
        **dict(
            dict(
                build=[
                    "Rounded box with a soft top edge, 0.6 mm smaller all round than its opening.",
                    "Let it reach 1.9 mm below the panel.",
                ]
            ),
            **kw,
        ),
    )
    return id


sq = lambda k: (top(T[k].w, "key"), top(T[k].h, "key"))
hole_of = lambda k: (top(T[k].w, "opening"), top(T[k].h, "opening"))
side_h = side(2.2, "top of the square keys")
RED_LIGHT = "#ff4a26"
key_part(
    "key_white",
    "Square key, white (BUTTON)",
    *sq("C255"),
    side_h,
    KEY_WHITE,
    [("M23", "plan and side view"), ("BE1", "white square keys"), ("GC12", "EFX SEND keys, one lit"), ("SV33", "item BUTTON")],
    dict(
        colour=RED_LIGHT,
        where="the whole key glows",
        when="on: EFX 1 keys orange-red, EFX 2 keys yellow-green; the keys with one job (ON/OFF, DUCKING, FADER START, SPLIT CUE, START/STOP, UTILITY) orange-red",
    ),
    opening=hole_of("C254"),
)
shop("key_white", "button")
key_part(
    "key_black",
    "Square key, black (MIDI and USB ASSIGN)",
    *sq("C95"),
    side_h,
    KEY_BLACK,
    [
        ("M23", "plan"),
        ("BT", "four MIDI keys and USB ASSIGN"),
        ("GC12", "MIDI keys in their white boxes"),
        ("SV33", "item BUTTON, black version"),
    ],
    opening=hole_of("C94"),
    number="411510074016P",
    style="black",
)
key_part(
    "key_efx_cue",
    "Square key EFX CUE",
    *sq("C286"),
    side_h,
    KEY_WHITE,
    [("M23", "plan"), ("BE1", "both keys in their white boxes"), ("GC11", "lit"), ("SV33", "item BUTTON, third version")],
    dict(colour=RED_LIGHT, where="the whole key glows", when="the effect is sent to the headphones"),
    opening=hole_of("C285"),
    number="411510074009P",
)
key_part(
    "key_line",
    "Square key CD/PHONO, black (BUTTON SEL)",
    *sq("C121"),
    photo(2.2, "GC12", "about as high as the other keys", 0.6),
    KEY_BLACK,
    [("M23", "plan"), ("GC12", "three of them in their sunk frames"), ("BT", "from above"), ("SV33", "item BUTTON SEL")],
    opening=hole_of("C120"),
    style="black",
    detail=["Stands in a frame of 14 x 14 mm that is pressed into the panel."],
)
shop("key_line", "button_sel")
key_part(
    "key_cue",
    "CUE key of a channel (BUTTON CUE)",
    *sq("C105"),
    side_h,
    "#e0dfe5",
    [("M23", "plan and side view"), ("GC10", "CUE keys above the faders"), ("BL", "off"), ("SV33", "item BUTTON CUE")],
    dict(colour=RED_LIGHT, where="the whole key glows, the word stays dark", when="the channel is in the headphones"),
    opening=hole_of("C104"),
    detail=["The word CUE is printed on it in black."],
)
shop("key_cue", "button_cue")


def two_steps(outline, k, colour, z0, z1, z2):
    """a key from its drawn outline: upright wall to z1, then a slightly smaller layer to z2"""
    s = T[k]
    q = moved(drawn(T, k), s.x, s.y)
    small = [[r3(x * (float(s.w) - 0.8) / float(s.w)), r3(y * (float(s.h) - 0.8) / float(s.h))] for x, y in q]
    return [dict(xy=q, h=r3(z1 - z0), at=[0, 0, z0], colour=colour), dict(xy=small, h=r3(z2 - z1), at=[0, 0, z1], colour=colour)]


BEAT_H = side(2.35, "top of the BEAT keys")
for i, k, o, word in (("key_beat_left", "C152", "C41", "left"), ("key_beat_right", "C151", "C150", "right")):
    tri = moved(drawn(T, "F8218" if word == "left" else "F8219", 0.01), T[k].x, T[k].y)
    key_part(
        i,
        f"BEAT key, {word}, black",
        *sq(k),
        BEAT_H,
        KEY_BLACK,
        [
            ("M23", "plan and side view"),
            ("BE1", "all four"),
            ("GC11", "black beside the lit keys"),
            ("SV33", "part of the rubber key sheet"),
        ],
        opening=hole_of(o),
        number="411510082000P (one rubber sheet: BEAT, TAP, TIME, ON/OFF)",
        style="black",
        solids=two_steps(None, k, KEY_BLACK, -1.9, 1.9, 2.35) + [dict(xy=tri, h=0.03, at=[0, 0, 2.35], colour=INK)],
        detail=[f"The outer end is half round, a white triangle points {word}.", "No light."],
        build=["Pull up the drawn outline, make the top edge soft.", "Print the white triangle on it."],
    )
ROUND_OFF, TAP_OFF = "#abb1bc", "#c8ccd7"


def round_key(id, name, dia, h, hole, colour, rz, refs, light, number=None, detail=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        look=dict(type="button", style="white" if light else "black", cap_color=colour),
        dims=dict(opening_dia=hole, **kw),
        profile=dict(
            kind="turned key with a soft edge", c="drw", src="M23", tol=0.25, base="top face", solids=[dict(rz=rz, colour=colour)]
        ),
        material="translucent silicone rubber" if light else "silicone rubber",
        colour=colour,
        finish="matt, milky" if light else "matt",
        detail=list(detail),
        light=light,
        motion=PUSH(),
        maker_part=number,
        refs=refs,
        build=["Turn the outline.", "Let it reach 1.9 mm below the panel."],
    )


SHEET_NO = "411510082000P (one rubber sheet: BEAT, TAP, TIME, ON/OFF)"
round_key(
    "key_tap",
    "TAP key",
    C(241.5, 214.5, 12.17, tol=0.8).w,
    side(2.78, "top"),
    top(14.0, "opening"),
    TAP_OFF,
    [[0, -1.9], [6.45, -1.9], [6.45, 0.8], [6.0, 2.37], [5.4, 2.66], [0, 2.78]],
    [("M23", "plan and side view"), ("BE1", "both, off"), ("GC11", "lit"), ("SV33", "part of the rubber key sheet")],
    dict(colour="#7dff9a", where="the key flashes with the beat", when="green"),
    SHEET_NO,
    ["The word TAP is printed on it in black."],
    foot_dia=side(12.9, "foot in the side view"),
)
SMALL_RZ = [[0, -1.9], [3.93, -1.9], [3.93, 1.3], [3.65, 1.95], [2.9, 2.2], [1.5, 2.32], [0, 2.35]]
round_key(
    "key_time",
    "TIME key, small, round, black",
    C(228.5, 234.5, 7.87).w,
    side(2.35, "top"),
    top(9.0, "opening"),
    KEY_BLACK,
    SMALL_RZ,
    [
        ("M23", "plan and side view"),
        ("BE1", "both"),
        ("GC11", "black beside the lit keys"),
        ("SV33", "part of the rubber key sheet"),
    ],
    None,
    SHEET_NO,
    ["No light."],
)
round_key(
    "key_param_on",
    "ON/OFF key of the parameter, small, round",
    C(228.5, 234.5, 7.87).w,
    side(2.35, "top"),
    top(9.0, "opening"),
    ROUND_OFF,
    SMALL_RZ,
    [("M23", "plan and side view"), ("BE1", "off"), ("BE2", "off, beside PARAMETERS"), ("SV33", "part of the rubber key sheet")],
    dict(colour="#58e06a", where="the key glows", when="green when the parameter is on"),
    SHEET_NO,
)
round_key(
    "key_onoff",
    "Large round key, effect ON/OFF (BUTTON ON OFF)",
    C(233, 337.5, 14.84).w,
    side(2.35, "top"),
    top(16.6, "opening"),
    "#f2f0ec",
    [[0, -1.9], [7.53, -1.9], [7.53, 0.6], [7.1, 1.8], [6.4, 2.2], [4, 2.33], [0, 2.35]],
    [("M23", "plan and side view"), ("BE2", "both, off"), ("GC11", "one lit"), ("SV33", "item BUTTON ON OFF")],
    dict(colour="#7dff9a", where="the whole key glows brightly", when="green when the effect is on"),
    "411510077008P",
    foot_dia=side(15.06, "foot in the side view"),
)
ST = T["C112"]
P.part(
    "slide_knob",
    "Slide switch knob, A-THRU-B",
    "switch",
    dict(w=top(ST.w, "knob"), d=top(ST.h, "knob"), h=est(3.6, "from the switch up to just below the panel", 0.8)),
    look=dict(type="switch", style="slide", cap_color="#1b1b1d"),
    dims=dict(
        opening_w=hole_of("C106")[0],
        opening_d=hole_of("C106")[1],
        line_w=top(1.0, "white line"),
        line_l=top(4.5, "white line"),
        step=photo(3.2, "BT", "from THRU to A or B", 0.4),
        below_panel=photo(0.4, "BL", "its top lies a little below the panel", 0.5),
    ),
    profile=dict(
        kind="small block with a white line in a groove",
        c="drw",
        src="M23",
        tol=0.4,
        base="0.4 mm above the inner sheet, 4 mm below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 3.35], [0.25, 3.6]], w=float(ST.w), d=float(ST.h), r=0.5, colour="#1b1b1d"),
            dict(box=[1.0, 4.5, 1], at=[0, 0, 3.3], cut=True, colour="#1b1b1d"),
            dict(box=[1.0, 4.5, 0.2], at=[0, 0, 3.3], colour=INK),
        ],
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="matt black",
    detail=["Sits in a sunk frame of 20 x 12 mm; the row of vertical ribs seen from above are its edges."],
    motion=dict(kind="slide", axis="x", steps="A, THRU, B", travel_mm=photo(6.4, "BT", "A to B", 0.8)),
    maker_part="412510033001P",
    refs=[("M23", "plan"), ("BL", "four of them"), ("GC10", "lit scene"), ("SV33", "item KNOB SLIDE")],
    build=["Small block with a soft top edge.", "Cut a groove 1 x 4.5 mm and fill it white, 0.1 mm below the top."],
    unknown=["height: no side view shows it"],
)
P.part(
    "led_lens",
    "Round light lens (LENS LED)",
    "led",
    dict(dia=top(2.8, "inner circle", 0.2), h=est(0.3, "a flat dome just above the panel", 0.2)),
    look=dict(type="led", style="round"),
    dims=dict(opening_dia=top(3.0, "opening", 0.2)),
    profile=dict(
        kind="small dome",
        c="drw",
        src="M23",
        tol=0.2,
        base="top face",
        solids=[dict(rz=[[0, -2], [1.4, -2], [1.4, 0.05], [1.1, 0.24], [0.5, 0.3], [0, 0.3]], colour="#a9adb4")],
    ),
    material="translucent plastic",
    colour="#a9adb4",
    finish="milky, light grey when it is off",
    light=dict(
        colour="#f0643a",
        where="the whole dome",
        when="CD green, PHONO orange-red, USB light blue, SIG/PK green, orange and red, LIMITER green and red",
    ),
    refs=[("M23", "sixteen places"), ("GC12", "CD and PHONO lights"), ("BT", "off"), ("SV33", "item LENS LED")],
    build=["Small dome in a 3 mm hole. Give each place its own light colour (dossier.json, light)."],
)
shop("led_lens", "lens")
METER_LENS = dict(
    meter_channel=[
        "Smooth clear bar. At every step a fine bright groove, about 0.4 mm wide, runs across it; a fainter bright line runs along its middle. The steps touch each other, no dark gap between them (GC12)."
    ],
    meter_master=[
        "Clear bar with fine grooves across its whole top, 0.5 mm apart, seven for every step. The two grooves over the joint of two steps look black, about 0.2 mm wide each, with a bright line between them (GC06)."
    ],
)
METER_BUILD = dict(
    meter_channel="Cut a shallow groove across the bar at every step and give it a brighter glow.",
    meter_master="Give the top grooves 0.5 mm apart: a normal map is enough; draw the two dark ones at every step.",
)
RAMP = lambda reds, oranges, greens, a, b, c: [a] * reds + [b] * oranges + [c] * greens
for i, name, k, count, pitch, colours, number, refs in (
    (
        "meter_channel",
        "Channel meter (INDICATOR CH)",
        "C91",
        16,
        5.255,
        RAMP(1, 6, 9, "#e6535d", "#f1cc30", "#d5de45"),
        "423510018002P",
        [("M23", "windows and scale"), ("GC12", "lit"), ("BT", "off"), ("SV33", "item INDICATOR CH")],
    ),
    (
        "meter_master",
        "Master meter bar (LENS MAS)",
        "C171",
        24,
        3.509,
        RAMP(1, 9, 14, "#e94452", "#ea7330", "#aac226"),
        "423510020104P",
        [("M23", "windows and scale"), ("GC06", "lit, close up"), ("BT", "off"), ("SV33", "item LENS MAS")],
    ),
):
    q, o = T[k], T["C90" if k == "C91" else "C170"]
    P.part(
        i,
        name,
        "lens",
        dict(w=top(q.w, "light bar"), d=top(q.h, "light bar"), h=est(0.1, "almost flush with the panel", 0.3)),
        look=dict(type="led_meter", style="window", off_color="#3b3b3b"),
        dims=dict(
            opening_w=top(o.w, "opening"),
            opening_d=top(o.h, "opening"),
            segments=count,
            segment_pitch=top(pitch, "scale beside the bar", 0.05),
            leds_below_window_top=est(0.4, "lit from below", 0.3),
        ),
        profile=dict(
            kind="flat bar",
            c="drw",
            src="M23",
            tol=0.3,
            base="top face",
            solids=[dict(box=[float(q.w), float(q.h), 1.5], at=[0, 0, -1.4], colour="#3b3b3b", alpha=0.55)],
        ),
        material="translucent plastic, smoky",
        colour="#3b3b3b",
        finish="satin, dark grey when it is off",
        light=dict(
            colour=", ".join(dict.fromkeys(colours)), where=f"{count} steps", when="green, then orange or amber, red at the peak"
        ),
        maker_part=number,
        refs=refs,
        detail=METER_LENS[i],
        build=[
            "Narrow dark bar, almost level with the panel, with a thin black gap all round.",
            f"{count} light cells below it, {pitch} mm apart, the one nearest the rear is red.",
            METER_BUILD[i],
        ],
        unknown=["exact height against the panel"],
    )
LX, LY = T["C153"].x, T["C153"].y
SX, SY = T["C301"].x, T["C301"].y
P.part(
    "screen_window",
    "Screen window (WINDOW LCD)",
    "lens",
    dict(
        w=top(float(T["C153"].w) - 0.3, "opening less a small gap"),
        d=top(float(T["C153"].h) - 0.3, "opening less a small gap"),
        h=est(1.5, "usual acrylic sheet", 0.4),
    ),
    look=dict(type="display", style="lcd", screen=dict(w=71.4, d=56.0)),
    dims=dict(
        opening_w=top(T["C153"].w, "opening"),
        opening_d=top(T["C153"].h, "opening"),
        corner_r=top(1.5, "corner", 0.3),
        pane_w=top(T["C301"].w, "clear pane"),
        pane_d=top(T["C301"].h, "clear pane"),
        below_panel=photo(0.5, "BE1", "the panel edge throws a thin shadow on it", 0.4),
    ),
    profile=dict(
        kind="flat pane, black print on its back leaves the clear field",
        c="drw",
        src="M23",
        tol=0.3,
        base="2 mm below the top face",
        solids=[
            dict(
                xy=rr(
                    -float(T["C153"].w) / 2 + 0.15,
                    -float(T["C153"].h) / 2 + 0.15,
                    float(T["C153"].w) / 2 - 0.15,
                    float(T["C153"].h) / 2 - 0.15,
                    1.4,
                ),
                holes=[
                    rr(
                        SX - LX - float(T["C301"].w) / 2,
                        SY - LY - float(T["C301"].h) / 2,
                        SX - LX + float(T["C301"].w) / 2,
                        SY - LY + float(T["C301"].h) / 2,
                        0.3,
                    )
                ],
                h=1.5,
                colour="#0b0b0b",
            ),
            dict(
                xy=rr(
                    SX - LX - float(T["C301"].w) / 2,
                    SY - LY - float(T["C301"].h) / 2,
                    SX - LX + float(T["C301"].w) / 2,
                    SY - LY + float(T["C301"].h) / 2,
                    0.3,
                ),
                h=1.5,
                colour="#101214",
                alpha=0.25,
            ),
        ],
    ),
    material="acrylic, back printed",
    colour="#0b0b0b",
    finish="gloss, mirrors the room",
    maker_part="416510026005P",
    refs=[
        ("M23", "opening and clear field"),
        ("BE1", "off, with reflections"),
        ("GC06", "lit"),
        ("GC20", "main page"),
        ("SV33", "item WINDOW LCD"),
    ],
    build=["Gloss black pane, 0.5 mm below the panel.", "Clear field 71.4 x 56 mm over the screen."],
    unknown=["thickness"],
)
P.part(
    "lcd",
    "Colour screen, 3.5 inch",
    "display",
    dict(
        w=est(76.9, "usual outline of a 3.5 inch panel, hidden under the black print", 2),
        d=est(63.9, "usual outline of a 3.5 inch panel, hidden under the black print", 2),
        h=est(3.2, "usual panel thickness", 0.6),
    ),
    look=dict(type="display", style="lcd"),
    dims=dict(
        diagonal_inch=pub(3.5, "SV35"),
        picture_w=est(70.1, "active area of a 3.5 inch 4:3 screen", 0.8),
        picture_d=est(52.6, "active area of a 3.5 inch 4:3 screen", 0.8),
    ),
    profile=dict(
        kind="flat module with the picture field on top",
        c="est",
        src="M23",
        tol=1.0,
        base="its underside",
        solids=[dict(box=[76.9, 63.9, 3.1], colour="#0d0d0e"), dict(box=[70.1, 52.6, 0.1], at=[0, 0, 3.1], colour="#23282b")],
    ),
    material="TFT screen",
    colour="#23282b",
    finish="dark grey-green when it is off",
    light=dict(colour="#dfe6ee", where="the picture field", when="pages: see the pictures GC06, GC18 to GC22 and manual p.10"),
    maker_part="173010004006S (COM35T3829)",
    refs=[
        ("SV35", "parts list: LCD COM35T3829"),
        ("GC20", "main page"),
        ("GC21", "channel page"),
        ("GC18", "utility menu"),
        ("M10", "all pages explained"),
    ],
    build=["Dark module 0 to 0.3 mm under the window.", "For a lit view draw the main page after GC20 as an emissive picture."],
    unknown=["outer size of the module"],
)
CAP_SIDE = [[-4.15, 1.6], [-2.9, 16.1], [-2.6, 16.5], [-2.2, 16.6], [2.2, 16.6], [2.6, 16.5], [2.9, 16.1], [4.15, 1.6]]


def fader_cap(id, name, wide, deep, number_key, refs, across):
    w = float(wide)
    front = [[-w / 2, 1.6], [-w / 2 + 0.25, 8], [-w / 2 + 0.7, 14.8], [-w / 2 + 1.3, 16.1], [-w / 2 + 2.2, 16.6]]
    front = [[r3(x), z] for x, z in front] + [[r3(-x), z] for x, z in reversed(front)]
    line = [[r3(x * (w - 0.7) / w), r3(1.6 + (z - 1.6) * 14.2 / 15.0)] for x, z in front]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(w=wide, d=deep, h=side(16.6, "top of the cap"), color="#1c1b1d", finish="satin", line=True, line_color=INK)
        ),
        look=dict(type="crossfader" if across else "channel_fader"),
        dims=dict(
            starts_above_panel=side(1.6, "lower edge of the cap"),
            top_w=side(w - 1.85, "upper edge"),
            top_d=side(5.8, "upper edge"),
            groove_w=top(1.0, "between the two plates"),
            line_below_top=photo(0.8, "GC16", "white strip between the plates", 0.3),
            stem_w=side(5.0, "metal stem"),
            stem_t=est(1.2, "sheet metal lever of this fader kind", 0.4),
            slot_w=top(3.62, "slot"),
        ),
        profile=dict(
            kind="two leaning black plates with a white strip between them",
            c="drw",
            src="M23",
            tol=0.3,
            base="top face",
            solids=[
                dict(pts=front, d=8.3, within=dict(pts=CAP_SIDE, d=24, turn=90), colour="#1c1b1d"),
                dict(box=[24, 1.0, 20], at=[0, 0, 0], cut=True, colour="#1c1b1d"),
                dict(pts=line, d=1.02, colour=INK),
                dict(box=[1.2, 5.0, 5.2], at=[0, 0, -3.0], colour="#b9b8b4", metal=True),
            ],
        ),
        material="plastic",
        colour="#1c1b1d",
        finish="satin black with a very fine grain, white strip smooth",
        detail=[
            "Both long sides lean inwards, the ends are a little arched.",
            "The white strip runs over the top and down both ends.",
        ],
        refs=refs,
        motion=dict(kind="slide", axis="x" if across else "y", travel_mm=pub(45 if across else 60, "M23", "travel")),
        mount="pushed on the lever of the fader",
        build=[
            "Pull up the front outline and keep what also lies in the side outline.",
            "Cut a slot of 1 mm through the middle and put a white strip in, 0.8 mm below the top.",
            "Metal lever under it.",
        ],
        unknown=["thickness of the lever"],
    )


capw = top(21.84, "cap", 0.2)
fader_cap(
    "cap_channel",
    "Channel fader cap",
    capw,
    top(8.3, "cap: both plates and the strip", 0.2),
    "cap_ch",
    [("M23", "plan and side view"), ("GC10", "close-up"), ("GC16", "from the left"), ("BL", "off"), ("SV33", "item CH KNOB")],
    False,
)
shop("cap_channel", "cap_ch")
fader_cap(
    "cap_cross",
    "Crossfader cap",
    top(21.85, "cap", 0.2),
    top(8.3, "cap: both plates and the strip", 0.2),
    "cap_x",
    [("M23", "plan and side view"), ("GC10", "close-up"), ("EDF", "from the front"), ("BL", "off"), ("SV33", "item KNOB FADER")],
    True,
)
shop("cap_cross", "cap_x")
P.part(
    "phones_jack",
    "Headphones jack 6.3 mm",
    "socket",
    dict(dia=C(25.5, 336.5, 10.4).w, h=est(0.1, "its ring lies just below the panel", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        opening_dia=C(25.5, 336.5, 11.2).w,
        bush_outer_dia=C(25.5, 336.5, 7.03).w,
        hole_dia=C(25.5, 336.5, 6.43).w,
        below_panel=est(0.3, "no shadow line seen on the photos", 0.5),
    ),
    profile=dict(
        kind="black ring with a gold bush",
        c="drw",
        src="M23",
        tol=0.3,
        base="top face",
        solids=[
            dict(rz=ring(5.2, 3.5, -12, -0.3, 0.4), colour="#151515"),
            dict(rz=ring(3.52, 3.21, -12, -0.2, 0.1), colour="#d3b061", metal=True),
            dict(cyl=[7.2, 0.5], at=[0, 0, -12.4], colour="#050505"),
        ],
    ),
    material="plastic with a gold plated bush",
    colour="#151515",
    finish="matt black, gold ring",
    refs=[("M23", "four circles"), ("BF", "beside the contour knobs"), ("GC16", "from the left"), ("BT", "gold ring from above")],
    build=["Black ring in the 11.2 mm opening, gold ring inside, dark hole."],
    unknown=["height against the panel"],
)

# ---- 6. pieces of the rear ---------------------------------------------------------------------------------------------------------
# every piece stands on the outer face of the rear panel (y 1.62); its own x runs to the right and its own y down as seen from behind
RY = 1.62
NICKEL, GOLD, SOFTBLACK = "#b8b5ab", "#c9a45f", "#17181a"
proud = lambda y, how, tol=0.2: side(
    round(RY + y, 2),
    f"{how}: ends {y:g} mm behind the rear edge of the top panel, the rear panel lies 1.62 mm in front of that edge",
    tol,
)
wallpts = lambda k, cx, cz, eps=0.02: moved(drawn(RE, k, eps), cx, cz, True)
hexagon = lambda af, deg=0: [
    [r3(af / math.sqrt(3) * math.cos(math.radians(60 * i + deg))), r3(af / math.sqrt(3) * math.sin(math.radians(60 * i + deg)))]
    for i in range(6)
]


def rca(id, name, insert, rim, base, refs, number, detail, word):
    P.part(
        id,
        name,
        "socket",
        dict(dia=rear(8.3, "barrel", 0.2), protrude=proud(5.4, "barrel in the side view")),
        look=dict(type="socket", style=id if id in ("rca_white", "rca_red") else "rca", cap_color=insert),
        dims=dict(
            barrel_inner_dia=rear(7.0, "circle", 0.2),
            base_ring_dia=rear(10.2, "circle", 0.2),
            panel_hole_dia=rear(10.8, "circle", 0.2),
            hole_dia=rear(3.5, "circle", 0.2),
            chamfer=side(0.5, "front edge of the barrel", 0.1),
            insert_below_front=photo(0.4, "BD", "the insert lies a little inside the rim", 0.3),
        ),
        profile=dict(
            kind="polished barrel with a coloured insert, in a base ring",
            c="drw",
            src="M9",
            tol=0.25,
            base="outer face of the rear panel",
            solids=[
                dict(
                    rz=[[1.75, 0.4], [3.5, 0.4], [3.5, 6.55], [2.7, 6.62], [2.1, 6.45], [1.75, 6.05], [1.75, 0.4]], colour=insert
                ),
                dict(
                    rz=[[3.5, -2], [4.15, -2], [4.15, 6.52], [3.65, 7.02], [3.6, 7.02], [3.5, 6.8], [3.5, -2]],
                    colour=rim,
                    metal=True,
                ),
                dict(cyl=[3.6, 0.4], at=[0, 0, 0.2], colour="#0a0a0a"),
            ]
            + base,
        ),
        material="metal barrel, plated and polished; plastic insert",
        colour=insert,
        finish=f"barrel mirror-bright {word}: the black panel and its white digits are mirrored in it; insert satin",
        detail=detail,
        maker_part=number,
        refs=refs,
        build=[
            "Barrel 8.3 mm, 7 mm out of the panel, front edge broken by 0.5 mm.",
            "Coloured insert 7 mm with a 3.5 mm hole, 0.4 mm inside the rim.",
            "Base ring 10.2 mm in the 10.8 mm hole of the panel.",
        ],
        unknown=["height of the base ring, about level with the panel"],
    )


black_base = [dict(rz=ring(5.1, 4.55, -1, 0.25), colour="#141414"), dict(rz=ring(4.55, 4.15, -1, 0.4), colour=GOLD, metal=True)]
line_note = [
    "The upper row is the left channel with a white insert, the lower row the right channel with a red insert.",
    "Gold plated barrel; at its foot a thin gold ring on a black base.",
]
rca(
    "rca_white",
    "RCA socket, white insert (left)",
    "#e0d8c4",
    GOLD,
    black_base,
    [
        ("M9", "eight LINE sockets, REC OUT, MASTER OUT"),
        ("BR", "CD, REC and MASTER sockets"),
        ("GC01", "studio picture"),
        ("AFR", "all of them, without caps"),
        ("SV25", "part list"),
    ],
    "00D2048540012 (one block of 4)",
    line_note,
    "gold",
)
rca(
    "rca_red",
    "RCA socket, red insert (right)",
    "#b92e24",
    GOLD,
    black_base,
    [
        ("M9", "eight LINE sockets, REC OUT, MASTER OUT"),
        ("BR", "CD, REC and MASTER sockets"),
        ("GC01", "studio picture"),
        ("AFR", "all of them, without caps"),
        ("SV25", "part list"),
    ],
    "00D2048540012 (one block of 4)",
    line_note,
    "gold",
)
rca(
    "rca_digital_in",
    "RCA socket DIGITAL IN, orange insert",
    "#f08a34",
    NICKEL,
    [
        dict(
            rz=[[4.15, -1.2], [5.1, -1.2], [5.1, 0.2], [4.95, 0.3], [4.75, 0.2], [4.35, -0.7], [4.15, -0.7], [4.15, -1.2]],
            colour=NICKEL,
            metal=True,
        )
    ],
    [("M9", "four sockets"), ("BD", "close-up of all four"), ("BR", "straight on"), ("SV25", "one block of four")],
    "643010032005S (YKC21-4481V, one block of 4)",
    ["Nickel barrel in a hollow, bowl-shaped nickel ring."],
    "nickel",
)
rca(
    "rca_digital_out",
    "RCA socket DIGITAL OUT, orange insert",
    "#ee7d1c",
    NICKEL,
    [
        dict(rz=ring(5.0, 4.45, -1, 0.3), colour="#141414"),
        dict(rz=ring(4.45, 4.15, -1, 0.45), colour="#a5764d", metal=True),
        dict(rz=ring(5.3, 5.0, -0.4, 0.05), colour="#a5764d", metal=True),
    ],
    [("M9", "one socket"), ("BD", "close-up"), ("BR", "straight on"), ("SV25", "1P PIN JACK (OR, NI)")],
    "00D2048593001",
    ["Nickel barrel, black base with a thin copper-coloured ring on both sides (the earth spring)."],
    "nickel",
)
CAP0 = round(RY + 2.4, 2)
P.part(
    "phono_cap",
    "Short pin on a PHONO socket",
    "other",
    dict(dia=side(12.0, "skirt", 0.2), h=side(20.3, "from its open end to its tip", 0.3)),
    look=dict(type="cap"),
    dims=dict(
        starts_above_panel=side(CAP0, "open end"),
        end_above_panel=side(24.3, "tip"),
        neck_dia=side(8.4, "neck", 0.2),
        ring_dia=side(10.4, "grip ring", 0.2),
        tip_dia=side(6.4, "tip", 0.2),
        bore_dia=est(8.5, "slides over the 8.3 mm barrel of the socket", 0.2),
    ),
    profile=dict(
        kind="stepped turned cap, open toward the panel",
        c="drw",
        src="M23",
        tol=0.25,
        base="its open end, 4 mm out of the rear panel",
        rz=[
            [4.25, 0],
            [6.0, 0],
            [6.0, 10.43],
            [5.6, 11.4],
            [4.2, 11.4],
            [4.2, 15.43],
            [5.2, 15.43],
            [5.2, 17.0],
            [4.2, 17.0],
            [4.2, 18.44],
            [3.2, 18.44],
            [3.2, 20.0],
            [2.9, 20.3],
            [0, 20.3],
            [0, 3.6],
            [4.25, 3.6],
            [4.25, 0],
        ],
    ),
    material="black plastic, metal pin inside",
    colour="#232526",
    finish="satin black",
    maker_part="00D2090325007",
    detail=[
        "Eight pieces come with the unit, one on every PHONO socket; it mutes the open input. The published depth of 379 mm is measured over them.",
        "Pull it off to connect a turntable. That is why it is marked as not shown: the sockets under it stay usable.",
    ],
    refs=[
        ("M23", "side view"),
        ("BR", "on all eight PHONO sockets"),
        ("GC01", "studio picture"),
        ("SV36", "SHORT PIN, eight pieces"),
    ],
    build=["Turn the stepped outline, hollow from below."],
    unknown=["bore"],
)
P.part(
    "mini_jack",
    "3.5 mm FADER start jack",
    "socket",
    dict(dia=rear(7.0, "collar", 0.2), protrude=proud(0.5, "collar in the side view")),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=rear(3.6, "circle", 0.2), panel_hole_dia=rear(7.2, "circle", 0.2), chamfer=side(0.3, "front edge", 0.1)),
    profile=dict(
        kind="round black collar with a funnel",
        c="drw",
        src="M9",
        tol=0.2,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[1.8, -6], [3.5, -6], [3.5, 1.82], [3.2, 2.12], [2.6, 2.12], [2.3, 1.5], [1.8, 1.2], [1.8, -6]],
                colour="#111213",
            ),
            dict(cyl=[3.7, 0.4], at=[0, 0, -6.2], colour="#050505"),
        ],
    ),
    material="plastic",
    colour="#111213",
    finish="glossy black",
    maker_part="00D2048729008 (one block of 2)",
    refs=[("M9", "four jacks"), ("BD", "close-up of two"), ("BR", "straight on"), ("SV25", "2P MINI JACK")],
    build=["Turn the collar with its funnel, dark hole."],
)
P.part(
    "jack_rear",
    "6.3 mm jack with nut and washer",
    "socket",
    dict(dia=rear(14.0, "washer", 0.2), protrude=proud(5.0, "bush in the side view")),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_across_flats=rear(12.0, "hexagon", 0.2),
        nut_corners=rear(13.86, "hexagon", 0.2),
        nut_top=proud(1.25, "nut in the side view"),
        washer_h=est(0.5, "thin washer under the nut", 0.2),
        bush_dia=rear(9.0, "circle", 0.2),
        chamfer=side(0.5, "front edge of the bush", 0.1),
        opening_front=rear(7.0, "circle", 0.2),
        hole_dia=rear(6.4, "circle", 0.2),
    ),
    profile=dict(
        kind="washer, hexagon nut and threaded bush",
        c="drw",
        src="M9",
        tol=0.25,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[3.2, -6], [4.5, -6], [4.5, 6.12], [4.0, 6.62], [3.5, 6.62], [3.2, 6.2], [3.2, -6]],
                colour="#bdb9ad",
                metal=True,
            ),
            dict(rz=ring(7.0, 4.5, 0, 0.5), colour="#a8a396", metal=True),
            dict(xy=hexagon(12.0), holes=[circle(0, 0, 9.0, 32)], h=2.12, at=[0, 0, 0.5], colour="#bdb9ad", metal=True),
            dict(xy=hexagon(11.5), holes=[circle(0, 0, 9.0, 32)], h=0.25, at=[0, 0, 2.62], colour="#bdb9ad", metal=True),
            dict(cyl=[6.5, 0.4], at=[0, 0, -6.2], colour="#050505"),
        ],
    ),
    material="metal, nickel plated",
    colour="#bdb9ad",
    finish="bright nickel with fine turning marks; dark hole",
    standard="6.35 mm jack, bush M9",
    maker_part="643010055008S (JY-6308_02-550)",
    detail=[
        "Seven pieces: BOOTH OUT L and R, EFX SEND L and R, EFX RETURN L/MONO and R, MIC 2.",
        "Every nut stands at another angle.",
    ],
    refs=[
        ("M9", "seven jacks"),
        ("AFR", "nut and bush of MIC 2 close up"),
        ("BR", "straight on"),
        ("GC01", "studio picture"),
        ("SV31", "part list"),
    ],
    build=[
        "Washer 14 mm, hexagon nut 12 mm across flats, bush 9 mm with a broken front edge.",
        "Turn each nut to its own angle (assembly.json).",
    ],
    unknown=["thickness of the washer"],
)
P.part(
    "combo",
    "XLR and jack combo MIC 1",
    "socket",
    dict(dia=rear(23.5, "flange", 0.3), protrude=proud(4.5, "front edge in the side view")),
    look=dict(type="socket", style="combo"),
    dims=dict(
        rim_h=proud(3.3, "straight part of the flange"),
        front_dia=rear(21.1, "circle", 0.2),
        groove_dia=rear(19.5, "circle", 0.2),
        insert_dia=rear(15.6, "circle", 0.2),
        opening_w=rear(7.75, "opening with three lobes"),
        opening_h=rear(9.0, "opening with three lobes"),
        tab_w=rear(6.0, "metal tab", 0.1),
        tab_h=rear(10.0, "metal tab", 0.1),
        tab_out=photo(5.0, "AFR", "the tab stands about level with the front edge", 1.0),
    ),
    profile=dict(
        kind="round black socket with a deep ring groove, a middle insert and a metal release tab",
        c="drw",
        src="M9",
        tol=0.4,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[9.75, -1], [11.75, -1], [11.75, 4.92], [10.55, 6.12], [9.95, 6.12], [9.75, 5.9], [9.75, -1]],
                colour="#111112",
            ),
            dict(rz=[[0, -10], [9.8, -10], [9.8, -9.4], [0, -9.4]], colour="#060606"),
            dict(xy=circle(0, 0, 15.6, 64), holes=[wallpts("C168", 25.5, 47.5)], h=14.4, at=[0, 0, -9.4], colour="#1c1d1e"),
            dict(cyl=[1.3, 2.0], at=[3.1, 0, 1.0], colour=GOLD, metal=True),
            dict(inset=[[0, 0], [0, 4.6], [0.5, 5.0]], w=6.0, d=10.0, r=2.2, at=[-13.5, 0, 0], colour="#c8c4b8", metal=True),
        ],
    ),
    material="black plastic, nickel plated tab",
    colour="#111112",
    finish="satin black, tab satin nickel",
    standard="Neutrik NCJ6FI-H",
    maker_part="00MYJ01004770",
    detail=[
        "Takes an XLR plug or a 6.3 mm plug.",
        "The three XLR holes run into the jack hole, so the opening has three lobes; gold contacts shine in it.",
        "The tab carries the raised word PUSH and the socket maker's sign: leave the sign blank.",
    ],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("SV31", "NCJ6FI-H XLR&HONE JACK")],
    build=[
        "Turn the outer ring.",
        "Set the 15.6 mm insert into it with a ring groove of 2 mm round it.",
        "Cut the three-lobed opening.",
        "Add the metal tab at the left edge as seen from behind.",
    ],
    unknown=["depth of the ring groove", "exact front of the insert"],
)
XLR_PINS = [(4.0, 0), (-4.0, 0), (0, 4.0)]
P.part(
    "xlr_out",
    "XLR socket MASTER OUT, male",
    "socket",
    dict(dia=rear(22.0, "ring", 0.2), protrude=proud(0.2, "ring in the side view")),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=photo(16.4, "AFR", "dark opening; the drawing has a second circle of 19.3 for the step inside", 0.4),
        pin_dia=rear(2.0, "pins", 0.2),
        pin_circle_r=rear(4.0, "pins", 0.1),
        bore_depth=est(12.0, "usual depth of this socket", 2),
        key_w=photo(1.6, "AFR", "key notch at the upper right", 0.5),
    ),
    profile=dict(
        kind="flat black ring with a deep bore and three pins",
        c="drw",
        src="M9",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[8.2, -12], [11.0, -12], [11.0, 1.55], [10.75, 1.82], [8.4, 1.82], [8.2, 1.6], [8.2, -12]], colour="#26272a"
            ),
            dict(cyl=[16.6, 0.5], at=[0, 0, -12.4], colour="#0e0e0f"),
            dict(box=[1.6, 1.4, 11.0], at=[5.3, -5.3, -12], turn=45, colour="#26272a"),
        ]
        + [
            dict(rz=[[0, -12], [1.0, -12], [1.0, -0.9], [0.7, -0.35], [0, -0.1]], at=[x, y, 0], colour="#dcb868", metal=True)
            for x, y in XLR_PINS
        ]
        + [dict(box=[1.6, 0.5, 9.0], at=[0, 7.7, -12], colour="#c9c2b0", metal=True)],
    ),
    material="black plastic, gold plated pins",
    colour="#26272a",
    finish="satin black",
    standard="Neutrik NC3MAH",
    maker_part="644010087206S",
    detail=[
        "Pins left, right and below the middle, with round tips.",
        "A small bright earth contact stands at the bottom of the bore.",
    ],
    refs=[("M9", "both"), ("AFR", "close-up of both"), ("BR", "straight on"), ("SV31", "NC3MAH")],
    build=[
        "Turn the ring and its bore.",
        "Three pins of 2 mm on a circle of 4 mm radius.",
        "Key rib at the upper right, 45 degrees.",
    ],
    unknown=["how deep the pins sit"],
)
P.part(
    "din",
    "5-pin DIN socket MIDI OUT",
    "socket",
    dict(
        dia=rear(17.0, "ring", 0.2),
        protrude=photo(0.3, "AFR+BR", "the bright ring lies level with the panel, solved cameras", 0.6),
    ),
    look=dict(type="socket", style="din"),
    dims=dict(
        inner_dia=rear(13.9, "circle", 0.2),
        insert_dia=rear(11.8, "insert", 0.2),
        pin_circle_r=rear(3.5, "openings", 0.2),
        opening_w=est(1.6, "drawn as slots with a round middle", 0.4),
        insert_front=photo(0.0, "AFR+BR", "level with the panel: read as +1.7 and as -1.2 mm on two units", 1.5),
    ),
    profile=dict(
        kind="thin bright ring, black sleeve, round insert with five openings",
        c="drw",
        src="M9",
        tol=0.4,
        base="outer face of the rear panel",
        solids=[
            dict(
                xy=wallpts("C87", 234, 17.6),
                holes=[circle(x, y, 1.7, 16) for x, y in ((3.5, 0), (2.5, 2.5), (0, 3.5), (-2.5, 2.5), (-3.5, 0))],
                h=9.0,
                at=[0, 0, -9],
                colour="#1c1d1e",
            ),
            dict(rz=ring(8.5, 7.9, -1.0, 0.3, 0.15), colour="#c2c1bc", metal=True),
            dict(rz=ring(7.9, 6.95, -9.0, -0.3), colour="#161617"),
            dict(cyl=[14.2, 0.5], at=[0, 0, -9.4], colour="#050505"),
        ]
        + [
            dict(box=[0.7, 2.6, 0.06], at=[r3(x * 1.0), r3(y * 1.0), 0.0], turn=t, colour="#050505")
            for x, y, t in ((3.5, 0, 70), (2.5, 2.5, 35), (0, 3.5, 0), (-2.5, 2.5, -35), (-3.5, 0, -70))
        ],
    ),
    material="black plastic, nickel plated ring",
    colour="#1c1d1e",
    finish="satin black, ring bright",
    standard="DIN 41524, 5 pins at 180 degrees",
    maker_part="643010070205S (YKF51-5061V)",
    detail=["The notch of the insert is at the top, the five openings lie in a half circle below."],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("SV10", "part list")],
    build=[
        "Bright ring 17 mm, 0.6 mm wide.",
        "Black sleeve, then the insert with a gap of 1 mm round it.",
        "Five openings: a round hole with a slot through it, pointing to the middle.",
    ],
    unknown=["exact height of the insert"],
)
P.part(
    "usb_b",
    "USB B socket",
    "socket",
    dict(
        w=rear(11.4, "shield", 0.2),
        d=rear(10.0, "shield, height on the wall", 0.2),
        hgt=rear(10.0, "shield", 0.2),
        protrude=est(0.05, "level with the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        hole_w=rear(9.45, "opening", 0.2),
        hole_h=rear(7.8, "opening", 0.2),
        tongue_w=rear(5.0, "tongue", 0.2),
        tongue_h=rear(3.0, "tongue", 0.2),
        front_below_panel=photo(0.4, "AFR", "solved camera: the bright front lies just inside the hole", 0.4),
        depth=est(9.0, "usual depth of a USB B socket", 1),
    ),
    profile=dict(
        kind="bright metal shell with a keyed opening and a tongue",
        c="drw",
        src="M9",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(
                xy=rr(-5.7, -5.0, 5.7, 5.0, 0.6),
                holes=[wallpts("C98", 271.5, 13.3)],
                h=9.0,
                at=[0, 0, -9.0],
                colour="#cfcdc4",
                metal=True,
            ),
            dict(box=[10.6, 9.0, 0.4], at=[0, 0, -9.3], colour="#080808"),
            dict(box=[5.0, 3.0, 7.6], r=0.2, at=[0, 0, -9.0], colour="#303032"),
        ],
    ),
    material="tin plated steel, black plastic",
    colour="#cfcdc4",
    finish="bright metal",
    standard="USB 2.0 type B",
    maker_part="00D2051381006 (socket), 00D2051295105 (flange)",
    detail=[
        "The two cut corners of the opening are at the top.",
        "Small spring tongues at the left and right edge of the opening.",
    ],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("SV10", "part list")],
    build=["Metal shell with the keyed opening, dark floor, grey-black tongue in the middle."],
    unknown=["depth"],
)
P.part(
    "usb_a",
    "USB A socket",
    "socket",
    dict(
        w=rear(13.4, "opening of the panel", 0.2),
        d=rear(6.0, "opening of the panel", 0.2),
        hgt=rear(6.0, "opening of the panel", 0.2),
        protrude=est(0.05, "behind the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        hole_w=rear(12.5, "opening", 0.2),
        hole_h=rear(5.1, "opening", 0.2),
        tongue_w=rear(11.0, "tongue", 0.2),
        tongue_h=rear(2.0, "tongue", 0.2),
        front_below_panel=photo(0.8, "AFR", "solved camera: the shell sits just behind the panel", 0.5),
    ),
    profile=dict(
        kind="metal shell behind a panel opening, tongue in its upper half",
        c="drw",
        src="M9",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(
                xy=rr(-6.7, -3.0, 6.7, 3.0, 0.3),
                holes=[rr(-6.25, -2.5, 6.25, 2.62, 0.2)],
                h=12.0,
                at=[0, 0, -12.8],
                colour="#b9b6aa",
                metal=True,
            ),
            dict(box=[13.0, 5.6, 0.4], at=[0, 0, -13.1], colour="#080808"),
            dict(box=[11.0, 2.0, 11.4], at=[0, -0.9, -12.8], colour="#1b1b1c"),
        ]
        + [dict(box=[1.6, 0.35, 5.0], at=[x, 2.3, -6.5], colour="#c9c6bb", metal=True) for x in (-2.6, 2.6)],
    ),
    material="nickel plated steel, black plastic",
    colour="#b9b6aa",
    finish="bright metal in a dark opening",
    standard="USB 2.0 type A",
    maker_part="see service manual p.10",
    detail=["The tongue lies in the upper half; two spring contacts of the shell shine at the bottom."],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("GC04", "with a USB stick in it")],
    build=["Panel opening, metal shell 0.8 mm behind the face, black tongue in the upper half, two springs at the bottom."],
    unknown=["depth"],
)
P.part(
    "inlet",
    "Mains inlet AC IN (IEC C14)",
    "socket",
    dict(
        w=rear(23.0, "flange", 0.2),
        d=rear(32.0, "flange, height on the wall", 0.2),
        hgt=rear(32.0, "flange", 0.2),
        protrude=proud(1.39, "flange in the side view"),
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        hole_w=rear(16.0, "opening", 0.2),
        hole_h=rear(24.0, "opening", 0.2),
        pin_w=rear(4.0, "pin", 0.1),
        pin_t=rear(2.0, "pin", 0.1),
        hole_depth=est(15.5, "usual depth of a C14 inlet", 1),
        corner_cut=rear(4.8, "cut corners of the opening", 0.1),
    ),
    profile=dict(
        kind="flange with a keyed opening standing on its side, three flat pins",
        c="drw",
        src="M9",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(xy=rr(-11.5, -16, 11.5, 16, 1.0), holes=[wallpts("C74", 300, 27)], h=3.01, colour="#1b1c1e"),
            dict(xy=rr(-9.4, -13.6, 9.4, 13.6, 1.0), holes=[wallpts("C74", 300, 27)], h=12.5, at=[0, 0, -12.5], colour="#1b1c1e"),
            dict(box=[18, 26, 0.5], at=[0, 0, -12.9], colour="#0b0b0c"),
        ]
        + [
            dict(box=[4.0, 2.0, 13.0], r=0.3, at=[300 - x, 27 - z, -12.5], colour="#cbc7bb", metal=True)
            for x, z in ((302, 34), (298, 27), (302, 20))
        ],
    ),
    material="black plastic, nickel plated pins",
    colour="#1b1c1e",
    finish="satin black",
    standard="IEC 60320 C14, 10 A",
    maker_part="00MYJ04002450 (M1910-D)",
    detail=[
        "Stands upright, the two cut corners of the opening point to the middle of the unit; the earth pin is the middle one."
    ],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("SV34", "item 1, 3P AC INLET")],
    build=["Flange 23 x 32 mm, 3 mm out of the panel.", "Keyed opening 16 x 24 mm, 15.5 mm deep.", "Three flat pins 4 x 2 mm."],
    unknown=["depth and length of the pins"],
)
P.part(
    "power_key",
    "POWER push switch with its frame",
    "switch",
    dict(
        w=rear(29.0, "flange", 0.2),
        d=rear(17.6, "flange, height on the wall", 0.2),
        hgt=rear(17.6, "flange", 0.2),
        protrude=proud(6.6, "key in the side view"),
    ),
    look=dict(type="switch", style="push", cap_color="#151617"),
    dims=dict(
        flange_out=proud(0.3, "flange"),
        frame_w=side(20.6, "frame in the top view", 0.2),
        frame_out=proud(6.4, "frame"),
        hole_w=rear(17.6, "opening of the frame", 0.2),
        hole_h=rear(14.6, "opening of the frame", 0.2),
        key_w=rear(15.3, "key", 0.2),
        key_h=rear(12.3, "key", 0.2),
    ),
    profile=dict(
        kind="flat flange, high frame with round corners, flat key in it",
        c="drw",
        src="M9",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(box=[29.0, 17.6, 1.92], r=0.6, bevel=0.2, colour="#17181a"),
            dict(inset=[[0, 1.9], [0, 7.7], [0.3, 8.0]], w=20.6, d=17.6, r=2.0, colour="#17181a"),
            dict(inset=[[0.5, 0.5], [0.5, 7.4], [0, 8.2]], w=17.6, d=14.6, r=0.6, cut=True, colour="#0c0c0d"),
            dict(inset=[[0, 0.4], [0, 7.6], [0.45, 8.2]], w=15.3, d=12.3, r=0.8, colour="#151617"),
        ],
    ),
    material="plastic",
    colour="#17181a",
    finish="key matt black, frame satin black",
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(3.0, "usual latching mains push switch", 1.5),
        positions="ON stands about 2 mm deeper than OFF (est)",
    ),
    maker_part="00D1131987004 (POWER KNOB)",
    detail=["Stands above the mains inlet at the left edge as seen from behind."],
    refs=[("M9", "outline"), ("AFR", "close-up"), ("BR", "straight on"), ("SV34", "item 18, POWER KNOB, and item 12, its guide")],
    build=[
        "Flange 29 x 17.6 mm, 1.9 mm high.",
        "Frame 20.6 mm wide, 8 mm out of the panel, with a chamfered opening.",
        "Flat key 15.3 x 12.3 mm, about level with the frame.",
    ],
    unknown=["how deep the key sits when it is on"],
)
P.part(
    "ground_post",
    "Ground post SIGNAL GND",
    "terminal",
    dict(dia=rear(10.39, "corners of the hexagon", 0.2), protrude=proud(11.43, "front of the hexagon")),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        washer_dia=side(10.0, "washer", 0.2),
        washer_h=side(1.0, "washer", 0.2),
        collar_dia=side(9.0, "collar", 0.2),
        hex_across_flats=rear(9.0, "hexagon", 0.2),
        hex_from=side(3.43, "lower end of the hexagon", 0.2),
        chamfer=side(0.4, "front edge", 0.1),
        bore_dia=rear(6.5, "circle", 0.2),
        screw_dia=rear(5.5, "circle", 0.2),
        cross=rear(4.5, "cross recess", 0.3),
    ),
    profile=dict(
        kind="gold washer, collar and hexagon sleeve with a cross-head screw in it",
        c="drw",
        src="M23+M9",
        tol=0.25,
        base="outer face of the rear panel",
        solids=[
            dict(xy=hexagon(9.0, 30), holes=[circle(0, 0, 6.5, 32)], h=9.22, at=[0, 0, 3.43], colour="#c39a52", metal=True),
            dict(xy=hexagon(8.4, 30), holes=[circle(0, 0, 6.5, 32)], h=0.4, at=[0, 0, 12.65], colour="#c39a52", metal=True),
            dict(cyl=[10.0, 1.03], colour="#c39a52", metal=True),
            dict(cyl=[9.0, 2.45], at=[0, 0, 1.0], colour="#c39a52", metal=True),
            dict(
                rz=[[0, 3.4], [3.24, 3.4], [3.24, 9.0], [2.75, 9.0], [2.75, 11.9], [2.3, 12.4], [0, 12.6]],
                colour="#d3aa5a",
                metal=True,
            ),
            dict(box=[4.5, 0.9, 3], at=[0, 0, 11.3], cut=True, turn=20, colour="#8a6c34"),
            dict(box=[0.9, 4.5, 3], at=[0, 0, 11.3], cut=True, turn=20, colour="#8a6c34"),
        ],
    ),
    material="brass, gold plated",
    colour="#c39a52",
    finish="polished gold, a little worn",
    standard="M3 tapping screw inside",
    maker_part="00MYL03010300",
    detail=["Clamp for the earth wires of turntables: turn the hexagon or the screw."],
    refs=[
        ("M9", "from behind"),
        ("M23", "from the side"),
        ("AFR", "close-up"),
        ("BR", "straight on"),
        ("SV34", "item 6, GLD GND TERMINAL"),
    ],
    build=[
        "Washer, collar and hexagon in line, 13 mm out of the panel.",
        "Bore of 6.5 mm with a cross-head screw, about 0.5 mm below the front.",
    ],
    unknown=["how deep the screw sits"],
)

# ---- 7. places ---------------------------------------------------------------------------------------------------------------------
Z = lambda v, src="M9", how="height above the case bottom in the drawing + foot", tol=0.3: drw(
    round(float(v) + float(FOOT), 2), src, how, tol
)
UNDER = round(float(H) - 2.0, 2)  # underside of the top panel
P.place("case", "case", 160, round(CY, 3), FOOT)
P.place("inner_sheet", "case.inner_sheet", 160, round(CY, 3), round(UNDER - 1.0, 2), parent="case")
P.place("top_panel", "top_panel", 160, 178.5, UNDER, parent="case")
P.place(
    "fader_panel",
    "fader_panel",
    top(round(FCX, 2), "middle of the opening", 0.2),
    top(round(FCY, 2), "middle of the opening", 0.2),
    UNDER,
    parent="top_panel",
)
P.place(
    "rear_panel",
    "rear_panel",
    160,
    2.42,
    Z(43.5),
    face="rear",
    parent="case",
    note="base = its inner face; the outer face lies at y 1.62",
)
for n, (x, y) in enumerate(((30, 32.4), (290, 32.4), (30, 322.5), (290, 322.5)), 1):
    P.place(
        "foot",
        f"case.foot_{n}",
        drw(x, "M5", "front view", 0.4),
        side(y, "side view", 0.4),
        0,
        parent="case",
        note=(
            "on the photographed used unit the rear pair sits 3 mm nearer to the rear edge: glued on by hand" if y < 100 else None
        ),
    )
for n, (x, y) in enumerate(((66, 156), (136, 156), (66, 211), (136, 211)), 1):
    P.place(
        "protector_rubber",
        f"case.rubber_{n}",
        iso(x, "place of the transformer screw in the exploded view", 1.0),
        iso(y, "place of the transformer screw in the exploded view", 1.0),
        0,
        parent="case",
    )
    P.place(
        "peg",
        f"case.peg_{n}",
        iso(x, "as the rubber", 1.0),
        iso(y, "as the rubber", 1.0),
        round(float(FOOT) - 1.35, 2),
        parent="case",
    )
fl = lambda v, how="floor laid straight with a solved camera, compared with the exploded view", tol=1.5: photo(v, "AFB", how, tol)
STUDS = [
    (207, 93.5),
    (46.5, 126.5),
    (46.5, 139.5),
    (15, 145.5),
    (196, 126),
    (196, 139),
    (167, 175),
    (167, 254.5),
    (27, 252),
    (293.8, 94),
    (257.4, 126.4),
    (296.6, 187.6),
    (296.6, 258.6),
    (166.6, 341.6),
]
for n, (x, y) in enumerate(STUDS, 1):
    P.place("floor_stud", f"case.stud_{n}", fl(x), fl(y), FOOT, face="bottom", parent="case")
P.place("round_sheet", "case.round_sheet", fl(286.5), fl(149.5), FOOT, face="bottom", parent="case")
for n, (x, y) in enumerate(((77.5, 9.3), (219, 9.3)), 1):
    P.place("tab", f"case.tab_{n}", fl(x, tol=1.0), fl(y, tol=1.0), FOOT, face="bottom", parent="case")
for n, (x, y) in enumerate(((40, 145.8), (189.3, 145.6)), 1):
    P.place("slot_mark", f"case.floor_slot_{n}", fl(x), fl(y), FOOT, face="bottom", parent="case")
for n, x in enumerate((25.5, 118.0, 202.0, 294.5), 1):
    P.place(
        "screw_case",
        f"case.screw_floor_{n}",
        drw(x, "M9", "screw heads under the rear edge", 0.3),
        side(7.4, "screw heads under the rear edge", 0.3),
        FOOT,
        face="bottom",
        parent="case",
    )
# right end: side view. left end: exploded view, compared with the review photo laid straight
for n, (y, z) in enumerate(
    ((31.42, 74.0), (176.4, 74.0), (321.57, 74.0), (145.35, 57.46), (301.53, 57.46), (145.35, 20.41), (301.53, 20.41)), 1
):
    P.place(
        "screw_case",
        f"case.screw_right_{n}",
        318,
        side(y, "side view", 0.2),
        Z(z, "M23", tol=0.2),
        face="right",
        parent="case",
        rot=(17 * n) % 90,
    )
for n, (y, z) in enumerate(((87.0, 74.0), (176.4, 74.0), (321.6, 74.0), (52.8, 69.3)), 1):
    P.place(
        "screw_case",
        f"case.screw_left_{n}",
        2,
        iso(y, "left wall of the exploded view laid flat", 1.0),
        Z(z, "SV32", tol=0.8),
        face="left",
        parent="case",
        rot=(23 * n) % 90,
    )
P.place(
    "board_support",
    "case.board_support",
    318,
    side(215.45, "side view", 0.2),
    Z(34.02, "M23", tol=0.2),
    face="right",
    parent="case",
)
P.place(
    "slot_mark",
    "case.left_slot",
    2,
    iso(221.2, "left wall of the exploded view laid flat; photo 221.5", 1.0),
    Z(68.2, "SV32", tol=1.0),
    face="left",
    parent="case",
)
for n, (x, z) in enumerate(((9.04, 40.06), (60.0, 74.0), (260.0, 74.0), (310.94, 40.06)), 1):
    P.place(
        "screw_case",
        f"case.screw_front_{n}",
        drw(x, "M5", "front view", 0.3),
        355.05,
        Z(z, "M5"),
        face="front",
        parent="case",
        rot=(29 * n) % 90,
    )
P.place(
    "rubber_cap", "case.torque_cap", drw(153.27, "M5", "front view", 0.3), 355.05, Z(74.86, "M5"), face="front", parent="case"
)
for n, x in enumerate((9.05, 310.94), 1):
    P.place(
        "locating_pin_front",
        f"case.pin_front_{n}",
        drw(x, "M5", "front view", 0.4),
        355.05,
        photo(60.0, "BA", "solved camera; the front view draws it at 54.3", 0.8),
        face="front",
        parent="case",
    )
    P.place(
        "locating_pin_rear",
        f"rear.pin_{n}",
        rear(9 if n == 1 else 311, "rear view", 0.3),
        RY,
        Z(71),
        face="rear",
        parent="rear_panel",
    )
REAR_L = [
    (311, 78),
    (272, 78),
    (186, 78),
    (25.5, 78),
    (9, 78),
    (46.5, 67),
    (272, 52),
    (257, 52),
    (235, 51.5),
    (220.5, 51.5),
    (186, 51.5),
    (157.8, 51.5),
    (129.6, 51.5),
    (101.4, 51.5),
    (14, 57.5),
    (37, 37.5),
    (234, 30.1),
    (165.9, 30),
    (141.9, 30),
    (271.5, 21.3),
    (184.5, 21.1),
    (284, 12.1),
    (146.1, 10.2),
    (122.1, 10.2),
]
REAR_S = [(186, 67), (157.8, 67), (129.6, 67), (101.4, 67), (70.5, 60), (203.4, 29.6), (102.2, 29.6), (60, 29.6), (32, 29.1)]
for n, (x, z) in enumerate(REAR_L, 1):
    P.place(
        "screw_rear",
        f"rear.screw_{n}",
        rear(x, "rear view", 0.2),
        RY,
        Z(z, tol=0.2),
        face="rear",
        parent="rear_panel",
        rot=(37 * n) % 90,
    )
for n, (x, z) in enumerate(REAR_S, 1):
    P.place(
        "screw_rear_small",
        f"rear.small_screw_{n}",
        rear(x, "rear view", 0.2),
        RY,
        Z(z, tol=0.2),
        face="rear",
        parent="rear_panel",
        rot=(31 * n) % 90,
    )
for n, (x, y) in enumerate(TOP_SCREWS, 1):
    P.place(
        "screw_top",
        f"top.screw_{n}",
        top(x, "top view", 0.2),
        top(y, "top view", 0.2),
        round(float(H) - 0.1, 2),
        parent="top_panel",
        face="top",
        rot=(41 * n) % 90,
    )
for n, (x, y) in enumerate(FADER_SCREWS, 1):
    P.place(
        "screw_fader_panel",
        f"fader_panel.screw_{n}",
        top(x, "top view", 0.2),
        top(y, "top view", 0.2),
        round(float(H) - 0.1, 2),
        parent="fader_panel",
        face="top",
        rot=(19 * n) % 90,
    )
P.place(
    "rating_label",
    "left.rating_label",
    2,
    photo(40.2, "BA", "left end laid straight", 1.0),
    photo(24.1, "BA", "left end laid straight", 1.0),
    face="left",
    parent="case",
)
P.place(
    "caution_label",
    "left.caution_label",
    2,
    photo(114.0, "BA", "left end laid straight", 1.0),
    photo(30.1, "BA", "left end laid straight", 1.0),
    face="left",
    parent="case",
)
US = "only on units for the USA and Canada; the packet shows the European unit"
P.place(
    "us_label",
    "us.safety_mark",
    photo(212.2, "LMR", "between the frames of MIDI OUT and REC OUT", 0.4),
    RY,
    photo(17.7, "LMR", "between the frames of MIDI OUT and REC OUT", 0.4),
    face="rear",
    parent="rear_panel",
    shown=False,
    note=US,
)
P.place(
    "fcc_label",
    "us.fcc_label",
    2,
    est(247, "on its line in the exploded view, clear of the slots", 8),
    est(59, "on its line in the exploded view, clear of the slots", 8),
    face="left",
    parent="case",
    shown=False,
    note=US,
)
P.place(
    "strip_label",
    "us.strip_label",
    2,
    est(43.3, "3 mm above the rating plate, level with its rear edge in the exploded view", 8),
    est(42.8, "3 mm above the rating plate in the exploded view", 8),
    face="left",
    parent="case",
    shown=False,
    note=US,
)

# ---- 8. controls of the top ----------------------------------------------------------------------------------------------------------
at = lambda k: (top(T[k].x, k, 0.2), top(T[k].y, k, 0.2))
xy = lambda x, y, how="centre of the drawn circles": (top(x, how, 0.2), top(y, how, 0.2))
MIC, MAS, SCR, MON, FAD = "Microphones", "Master", "Screen", "Monitor", "Faders"
CH = lambda i: f"Channel {i + 1}"
FX_ = lambda i: f"Effect strip {i}"


def knob(part, id, x, y, section, name, label, **kw):
    P.put(part, id, xy(x, y), section, name, label=label, manual_ref=kw.pop("ref", None) or "p.8", **kw)


def ringed(part, id, x, y, section, name, label, lit, ring_part="ring_vol", **kw):
    knob(part, id, x, y, section, name, label, **kw)
    P.put(ring_part, id + "_ring", xy(x, y), section, f"Light ring round {name}", light=lit)


def key(part, id, section, name, label, lit=None, **kw):
    kw.update(light=lit) if lit else None
    P.put(part, id, at(SQUARE[id][1]), section, name, label=label, manual_ref="p.8", **kw)


RED1, GREEN2, BLUE = "#ff4a26", "#b9e54a", "#4aa8ff"
# microphones
for n, y in ((1, 39.5), (2, 66)):
    knob("knob_m", f"mic{n}_trim", 16.5, y, MIC, f"MIC{n} TRIM", "TRIM", value_range="-60 to -20 dB")
    key("key_white", f"mic{n}_onoff", MIC, f"MIC{n} on/off", "ON/OFF", RED1)
key("key_white", "ducking", MIC, "Ducking: music goes down while you speak", "DUCKING", RED1)
knob("knob_l", "mic_hi", 25.5, 104, MIC, "MIC HI", "HI", value_range="-15 to +15 dB")
knob("knob_l", "mic_low", 25.5, 137, MIC, "MIC LOW", "LOW", value_range="-15 to +15 dB")
key("key_white", "mic_efx1", MIC, "Effect 1 on the microphones", "1", RED1, sublabel="MIC EFX INS")
key("key_white", "mic_efx2", MIC, "Effect 2 on the microphones", "2", GREEN2, sublabel="MIC EFX INS")
knob("knob_m", "mic_level", 25.5, 183.5, MIC, "MIC LEVEL", "MIC LEVEL", value_range="-inf to +10 dB")
# channels
METER = (
    lambda n: ["#e6535d"] + ["#f1cc30"] * (6 if n == 16 else 9) + ["#d5de45" if n == 16 else "#aac226"] * (9 if n == 16 else 14)
)
WORDS = json.load(open(f"{HERE}/words.json"))
mid_y = lambda i: (WORDS["top"][i][2] + WORDS["top"][i][4]) / 2
ch0, chn = mid_y(207), mid_y(291)
for i in range(4):
    s, x0 = CH(i), STEP * i
    ringed(
        "knob_sel",
        f"ch{i+1}_source",
        58.5 + x0,
        39.5,
        s,
        f"Source of channel {i+1}: LN1 to LN4, D{i+1}, USB {2*i+1}/{2*i+2}",
        "SOURCE SEL",
        "red for a line or digital source, blue for USB (#ff4a26 / #4aa8ff)",
        "ring_sel",
        steps=6,
    )
    P.put(
        "key_line",
        f"ch{i+1}_cd_phono",
        at(LINE_KEY[i][2] or LINE_KEY[i][1]),
        s,
        f"LINE{i+1} input: CD or PHONO",
        label=f"LINE{i+1}",
        manual_ref="p.8",
    )
    key("key_black", f"ch{i+1}_midi", s, f"MIDI layer of channel {i+1}", "MIDI")
    knob("knob_m", f"ch{i+1}_level", 76.5 + x0, 61.5, s, f"Input LEVEL of channel {i+1}", "LEVEL", value_range="-inf to +20 dB")
    for band, y, rng in (("hi", 87.5, "-inf to +10 dB"), ("mid", 120.5, "-inf to +10 dB"), ("low", 153.5, "-inf to +6 dB")):
        ringed(
            "knob_l",
            f"ch{i+1}_{band}",
            67 + x0,
            y,
            s,
            f"{band.upper()} of channel {i+1}",
            band.upper(),
            "orange-red for a line or digital source, blue for USB (#ff5a26 / #4aa8ff)",
            value_range=rng,
        )
    key("key_white", f"ch{i+1}_efx1", s, f"Send channel {i+1} to effect 1", "1", RED1, sublabel="EFX SEND")
    key("key_white", f"ch{i+1}_efx2", s, f"Send channel {i+1} to effect 2", "2", GREEN2, sublabel="EFX SEND")
    P.put("key_cue", f"ch{i+1}_cue", at(CUE_KEY[i][1]), s, f"CUE of channel {i+1}", label="CUE", light=RED1, manual_ref="p.8")
    P.put(
        "slide_knob",
        f"ch{i+1}_assign",
        (top(67 + x0, "drawn in the middle position", 0.2), top(214.5, "slide switch", 0.2)),
        s,
        f"Crossfader side of channel {i+1}: A, THRU, B",
        z_base=round(float(H) - 4.0, 2),
        slot=dict(y=214.5, x0=round(60.24 + x0, 2), x1=round(73.76 + x0, 2), w=8.0),
        label="THRU",
        positions=["A", "THRU", "B"],
        manual_ref="p.8",
    )
    P.put(
        "cap_channel",
        f"ch{i+1}_fader",
        (top(67 + x0, "slot and cap", 0.2), top(272.51, "cap, drawn in the middle of its way", 0.2)),
        s,
        f"Fader of channel {i+1}",
        slot=dict(x=67 + x0, y0=239.0, y1=306.05, w=3.62),
        travel_mm=60,
        manual_ref="p.8",
    )
    P.put(
        "meter_channel",
        f"ch{i+1}_meter",
        xy(48.0 + x0, 120.5, "window"),
        s,
        f"Level meter of channel {i+1}",
        value_range="-40 to +10 dB, PK",
        leds=dict(
            columns=[48.0 + x0], y0=round(ch0, 2), count=16, pitch=round((chn - ch0) / 15, 3), w=2.6, d=4.9, colors=METER(16)
        ),
    )
# lights
for i, (x, y, word, code, when) in LEDS.items():
    s = CH(int(i[2]) - 1) if i.startswith("ch") else MIC if i.startswith("sig") else MAS
    P.put("led_lens", i, xy(x, y), s, f"{word} light", label=word, light=code, when=when)
# master
key("key_white", "utility", MAS, "UTILITY menu, LOCK", "UTILITY", RED1)
key("key_white", "midi_clk", MAS, "MIDI clock START/STOP", "MIDI CLK", RED1, sublabel="START/STOP")
key("key_black", "usb_assign", MAS, "USB ASSIGN: USB A / USB B", "USB ASSIGN")
knob("knob_s", "balance", 233, 17.5, MAS, "Balance of the master output", "BAL")
ringed("knob_l", "master_level", 280, 19, MAS, "MASTER LEVEL", "MASTER LEVEL", "orange-red (#ff5a26)", value_range="-inf to 0")
knob("knob_l", "booth_level", 280, 74.5, MAS, "BOOTH LEVEL", "BOOTH LEVEL", value_range="-inf to 0")
key("key_white", "master_efx1", MAS, "Effect 1 on the master", "1", RED1, sublabel="EFX INS")
key("key_white", "master_efx2", MAS, "Effect 2 on the master", "2", GREEN2, sublabel="EFX INS")
for side_, x, word in (("l", 225.0, "L/CUE"), ("r", 241.0, "R/PGM")):
    P.put(
        "meter_master",
        f"master_meter_{side_}",
        xy(x, 72.0, "window"),
        MAS,
        f"Master meter {word}",
        label=word,
        value_range="-50 to +16 dB, PEAK",
        leds=dict(columns=[x], y0=round(35.133 - 3.493, 2), count=24, pitch=3.493, w=2.8, d=2.85, colors=METER(24)),
    )
# screen
P.put("screen_window", "screen_window", at("C153"), SCR, "Window over the screen", z_base=round(float(H) - 2.0, 2))
P.place(
    "lcd",
    "screen",
    top(round(SX, 2), "middle of the clear field", 0.5),
    top(round(SY, 2), "middle of the clear field", 0.5),
    round(float(H) - 2.0 - 3.2 - 0.1, 2),
    parent="top_panel",
)
# effect strips
for n, dx in ((1, 0.0), (2, 47.0)):
    s, lit = FX_(n), RED1 if n == 1 else "#58e06a"
    P.put(
        "key_beat_left",
        f"efx{n}_beat_left",
        at(BEATS[f"efx{n}_beat_left"][1]),
        s,
        f"Effect {n}: beat shorter",
        label="BEAT",
        manual_ref="p.8",
    )
    P.put(
        "key_beat_right",
        f"efx{n}_beat_right",
        at(BEATS[f"efx{n}_beat_right"][1]),
        s,
        f"Effect {n}: beat longer",
        label="BEAT",
        manual_ref="p.8",
    )
    P.put(
        "key_tap",
        f"efx{n}_tap",
        xy(*ROUND[f"efx{n}_tap"][:2]),
        s,
        f"Effect {n}: TAP, long press AUTO / INPUT BPM",
        label="TAP",
        light="#7dff9a",
        manual_ref="p.8",
    )
    P.put(
        "key_time", f"efx{n}_time", xy(*ROUND[f"efx{n}_time"][:2]), s, f"Effect {n}: TIME, BACK", label="TIME", manual_ref="p.8"
    )
    P.put(
        "key_efx_cue",
        f"efx{n}_cue",
        at(SQUARE[f"efx{n}_cue"][1]),
        s,
        f"Effect {n}: CUE",
        label="CUE",
        light=RED1,
        manual_ref="p.8",
    )
    ringed(
        "knob_jog",
        f"efx{n}_select",
        241.5 + dx,
        252.5,
        s,
        f"Effect {n}: EFX SELECT, push to enter",
        "EFX SELECT",
        "red (#ff4a26)" if n == 1 else "green (#58e06a)",
        "ring_jog",
    )
    knob("knob_l", f"efx{n}_parameters", 233 + dx, 285.5, s, f"Effect {n}: PARAMETERS", "PARAMETERS", value_range="MIN to MAX")
    P.put(
        "key_param_on",
        f"efx{n}_param_on",
        xy(*ROUND[f"efx{n}_param_on"][:2]),
        s,
        f"Effect {n}: parameter ON/OFF",
        label="ON/OFF",
        light="#58e06a",
        manual_ref="p.8",
    )
    ringed(
        "knob_l",
        f"efx{n}_dry_wet",
        250 + dx,
        315.5,
        s,
        f"Effect {n}: DRY/WET",
        "DRY",
        "red (#ff4a26)" if n == 1 else "green (#58e06a)",
        sublabel="WET",
    )
    P.put(
        "key_onoff",
        f"efx{n}_on",
        xy(*ROUND[f"efx{n}_on"][:2]),
        s,
        f"Effect {n}: ON/OFF",
        label="ON/OFF",
        light="#7dff9a",
        manual_ref="p.8",
    )
# faders and monitor
key("key_white", "fader_start_ch", FAD, "Fader start of the channel faders", "CH", RED1, sublabel="FADER START")
key("key_white", "fader_start_cross", FAD, "Fader start of the crossfader", "CROSS", RED1, sublabel="FADER START")
knob("knob_s", "contour_ch", 16.5, 233.5, FAD, "Curve of the channel faders", "CONTOUR")
knob("knob_s", "contour_cross", 34.5, 233.5, FAD, "Curve of the crossfader", "CONTOUR")
P.put(
    "cap_cross",
    "crossfader",
    (top(130.75, "cap, drawn in the middle of its way", 0.2), top(336.51, "slot and cap", 0.2)),
    FAD,
    "Crossfader (FLEX FADER)",
    rot_deg=90,
    slot=dict(y=336.51, x0=102.74, x1=158.76, w=3.62),
    travel_mm=45,
    manual_ref="p.8",
)
key("key_white", "split_cue", MON, "SPLIT CUE", "SPLIT CUE", RED1)
knob("knob_m", "monitor_pan", 25.5, 282.5, MON, "Monitor PAN between CUE and MASTER", "PAN")
knob("knob_m", "phones_level", 25.5, 307.5, MON, "Headphones LEVEL", "LEVEL", value_range="-inf to 0")
P.put("phones_jack", "phones", xy(25.5, 336.5), MON, "Headphones jack 6.3 mm", label="PHONES", manual_ref="p.8")

# ---- 9. sockets of the rear ----------------------------------------------------------------------------------------------------------
IN, OUT_, DIG, USB_, PWR = "Inputs", "Outputs", "Digital", "USB and MIDI", "Power"


def socket(part, id, x, z, section, name, label=None, rot=None, **kw):
    P.put(
        part,
        "rear." + id,
        (rear(x, "rear view", 0.2), Z(z, tol=0.2)),
        section,
        name,
        face="rear",
        face_y=RY,
        label=label,
        manual_ref="p.9",
        **dict(kw, **({"rot_deg": rot} if rot else {})),
    )


for k, x in enumerate(LINE_X):
    n, kind = 4 - k // 2, "PHONO" if k % 2 == 0 else "CD"
    socket("rca_white", f"line{n}_{kind.lower()}_l", x, 58.5, IN, f"LINE {n} {kind}, left", kind)
    socket("rca_red", f"line{n}_{kind.lower()}_r", x, 44.5, IN, f"LINE {n} {kind}, right", kind)
    if kind == "PHONO":
        for ch, z in (("l", 58.5), ("r", 44.5)):
            P.place(
                "phono_cap",
                f"rear.phono_cap_{n}{ch}",
                rear(x, "rear view", 0.2),
                round(RY - CAP0, 2),
                Z(z, tol=0.2),
                face="rear",
                parent=f"rear.line{n}_phono_{ch}",
                shown=False,
                note="comes with the unit and sits on this socket when it is new; left off here so that the socket can be used",
            )
for n, x, z in ((2, 227.5, 58.5), (1, 213.5, 58.5), (4, 227.5, 44.5), (3, 213.5, 44.5)):
    socket("rca_digital_in", f"digital_in_{n}", x, z, DIG, f"DIGITAL IN {n} (S/PDIF)", "DIGITAL IN")
socket("rca_digital_out", "digital_out", 242, 44.5, DIG, "DIGITAL OUT (S/PDIF, 44.1, 48 or 96 kHz)", "DIGITAL OUT")
for id, x, name in (("rec", 191.5, "REC OUT"), ("master", 177.5, "MASTER OUT")):
    socket("rca_white", f"{id}_l", x, 28.1, OUT_, f"{name}, left (RCA)", name)
    socket("rca_red", f"{id}_r", x, 14.1, OUT_, f"{name}, right (RCA)", name)
socket("xlr_out", "master_xlr_r", 156, 20.1, OUT_, "MASTER OUT right, balanced (XLR)", "MASTER OUT")
socket("xlr_out", "master_xlr_l", 132, 20.1, OUT_, "MASTER OUT left, balanced (XLR)", "MASTER OUT")
TURN = dict(booth_r=8, booth_l=30, send_r=5, send_l=48, return_r=30, return_l=32, mic2=52)
for id, name, label in (
    ("booth_r", "BOOTH OUT right, balanced", "BOOTH OUT"),
    ("booth_l", "BOOTH OUT left, balanced", "BOOTH OUT"),
    ("send_r", "EFX SEND right", "EFX SEND"),
    ("send_l", "EFX SEND left", "EFX SEND"),
    ("return_r", "EFX RETURN right", "EFX RETURN"),
    ("return_l", "EFX RETURN left / mono", "L/MONO"),
    ("mic2", "MIC 2", "MIC"),
):
    socket("jack_rear", id, *JACKS[id], IN if id in ("return_r", "return_l", "mic2") else OUT_, name, label, rot=TURN[id])
socket("combo", "mic1", 25.5, 47.5, IN, "MIC 1 (XLR or 6.3 mm)", "MIC")
for n in (2, 1, 4, 3):
    socket("mini_jack", f"fader_start_{n}", *MINI[f"fader{n}"], DIG, f"FADER start {n} (3.5 mm)", "FADER")
socket("din", "midi_out", 234, 17.6, USB_, "MIDI OUT", "MIDI OUT")
socket("usb_b", "usb_b", 271.5, 13.3, USB_, "USB B: computer", "USB B")
socket("usb_a", "usb_a", 254.5, 11.8, USB_, "USB A: stick for updates", "USB A")
socket("inlet", "ac_in", 300, 27, PWR, "AC IN", "AC IN")
socket("power_key", "power", 297, 55, PWR, "POWER ON/OFF", "POWER", sublabel="ON/OFF")
socket("ground_post", "ground", 143.7, 76, IN, "SIGNAL GND: earth of turntables", "SIGNAL GND")

# ---- 10. printing ----------------------------------------------------------------------------------------------------------------------
# every word stands in the box of its own letters as drawn; "level" lifts the print above the red and white films of the top panel
LV = 0.05
TOPF, REARF = "wide square sans with round corners, like Handel Gothic; capitals", "Helvetica or Arial, bold"
for word, x0, y0, x1, y1, colour, *more in WORDS["top"]:
    code = {"#17171b": DARK, "#8d4a4c": RED}.get(colour, WHITE)
    if more:
        P.text(word, [x0, y0, x1, y1], "M23", color=DARK, on=more[0]["on"], font=TOPF)
    else:
        P.text(word, [x0, y0, x1, y1], "M23", color=code, level=LV, font=TOPF)
ln = next(q for q in WORDS["top"] if q[0] == "LN2")  # the letters in the white boxes are as large as the free ones
for word, x0, y0, x1, y1 in WORDS["tags"]:
    cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, ln[3] - ln[1], ln[4] - ln[2]
    P.text(
        word,
        [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
        "M23",
        color=DARK,
        level=LV,
        font=TOPF,
        note="dark letters cut out of a white box",
    )
# model name in plain letters, X in red; maker's name and partner marks stay blank
for word, x0, x1, code in (("DN", 96.497, 115.003, WHITE), ("X", 122.46, 131.158, REDSIGN), ("1700", 132.531, 164.987, WHITE)):
    P.text(word, [x0, 314.44, x1, 319.49], "M23", color=code, level=LV, font=TOPF, note="part of the model name DN-X1700")
P.print("printed_line", [116.782, 317.154, 121.161, 318.042], "M23", color=WHITE, level=LV, note="hyphen of the model name")
P.brand([4.6, 9.2, 36.5, 16.2], "M23", "maker's name, white capitals 7 mm high")
P.brand([58.655, 324.779, 75.048, 333.599], "M23", "MIDI mark in a frame, white")
P.brand([181.577, 327.743, 207.296, 330.639], "M23", "stylised name of the crossfader (FLEX FADER), white")
# dots round the knobs: nine on 270 degrees less the ends, 30 degrees apart; the middle one is larger where the knob has a middle position
SCALE = [-120, -90, -60, -30, 0, 30, 60, 90, 120]
big_mid = set(EQ) | {
    (25.5, 104),
    (25.5, 137),
    (233, 17.5),
    (16.5, 233.5),
    (34.5, 233.5),
    (25.5, 282.5),
    (233, 285.5),
    (280, 285.5),
}


def dots_round(x, y, r):
    mid = (x, y) in big_mid
    a = [q for q in SCALE if q or not mid]
    P.print(
        "printed_dots",
        [r3(x - r - 0.4), r3(y - r - 0.4), r3(x + r + 0.4), r3(y + r / 2 + 0.4)],
        "M23",
        centre=[x, y],
        r_mm=r,
        angles_deg=a,
        points=[[r3(x + r * math.sin(math.radians(q))), r3(y - r * math.cos(math.radians(q)))] for q in a],
        dot_mm=0.8,
        color=WHITE,
        level=LV,
    )
    if mid:
        P.print(
            "printed_dots",
            [r3(x - 0.6), r3(y - r - 0.8), r3(x + 0.6), r3(y - r + 0.4)],
            "M23",
            points=[[x, r3(y - r - 0.2)]],
            dot_mm=1.2,
            color=WHITE,
            level=LV,
            note="larger dot: middle position",
        )


for pts, r in ((VOL_RINGS, 12.0), (KNOB_L_PLAIN, 10.5), (KNOB_M_AT, 9.0), (KNOB_S_AT, 7.8)):
    for x, y in pts:
        dots_round(x, y, r)
MDOT = [
    35.133,
    38.621,
    42.112,
    45.61,
    49.103,
    52.594,
    56.087,
    59.585,
    63.076,
    66.564,
    70.06,
    73.555,
    77.041,
    80.539,
    84.03,
    87.526,
    91.014,
    94.512,
    98.005,
    101.501,
    104.991,
    108.485,
    111.978,
]
P.print(
    "printed_dots",
    [228.3, 34.8, 237.7, 112.3],
    "M23",
    points=[[x, y] for x in (228.644, 237.403) for y in MDOT],
    dot_mm=0.6,
    color=WHITE,
    level=LV,
    note="scale of the master meters",
)
P.print(
    "printed_dots",
    [236.1, 204.7, 284.1, 205.8],
    "M23",
    points=[[236.583, 205.248], [283.592, 205.248]],
    dot_mm=0.93,
    color=WHITE,
    level=LV,
    note="round mark before LOCK: short press",
)
P.print(
    "printed_dots",
    [252.2, 102.6, 253.2, 103.6],
    "M23",
    points=[[252.673, 103.107]],
    dot_mm=0.94,
    color=WHITE,
    level=LV,
    note="round mark before UTILITY: short press",
)


def bend(x0, y0, x1, y1, r, first="x", n=6):
    """a corner of radius r from (x0, y0) to (x1, y1), leaving along x or y"""
    out = []
    for i in range(n + 1):
        t = math.pi / 2 * i / n
        u, v = (math.sin(t), 1 - math.cos(t)) if first == "x" else (1 - math.cos(t), math.sin(t))
        out.append([r3(x0 + (x1 - x0) * u), r3(y0 + (y1 - y0) * v)])
    return out


def stroke(points, mm=0.337, src="M23", color=WHITE, **kw):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_path" if len(points) > 2 else "printed_line",
        [r3(min(xs) - mm / 2), r3(min(ys) - mm / 2), r3(max(xs) + mm / 2), r3(max(ys) + mm / 2)],
        src,
        points=[[r3(a), r3(b)] for a, b in points],
        line_mm=mm,
        color=color,
        **dict(dict(level=LV), **kw),
    )


# brackets that tie controls together
stroke(
    [[10.579, 23.009], [7.44, 23.009]]
    + bend(7.44, 23.009, 3.441, 27.009, 4)
    + bend(3.441, 63.012, 6.44, 66.012, 3, "y")
    + [[6.22, 66.012]][:0],
    note="bracket from SIG/PK to both TRIM knobs",
)
stroke([[3.441, 36.509]] + bend(3.441, 36.509, 6.22, 39.509, 3, "y"), note="branch of that bracket")
for x0, x1, s in ((17.23, 7.69, 1), (33.72, 42.0, -1)):
    stroke([[x0, 203.451], [x1 + s * 4, 203.451]] + bend(x1 + s * 4, 203.451, x1, 207.44, 4), note="bracket beside FADER")
for x0, x1, s in ((15.03, 7.69, 1), (34.67, 42.0, -1)):
    stroke([[x0, 255.62], [x1 + s * 4, 255.62]] + bend(x1 + s * 4, 255.62, x1, 259.62, 4), note="bracket beside MONITOR")
for i in range(4):
    x = 45.01 + STEP * i
    q = [[x + 4.99, 39.51]] + bend(x + 4.0, 39.51, x, 43.51, 4)
    if i == 2:  # the panel screw at (130.7, 206.6) interrupts this one
        stroke(q + [[x, 203.61]], note=f"bracket of channel {i+1}, upper part")
        stroke([[x, 209.65], [x, 220.97]], note=f"bracket of channel {i+1}, lower part")
    else:
        stroke(q + [[x, 220.97]], note=f"bracket of channel {i+1}")
for x0, x1 in ((50.758, 69.144), (93.26, 111.649), (135.763, 154.157), (178.273, 196.662)):
    P.print(
        "printed_frame",
        [x0, 9.086, x1, 14.42],
        "M23",
        line_mm=0.337,
        corner_r=1.0,
        color=WHITE,
        level=LV,
        title="frame round LINE 1 to 4",
    )
P.print(
    "printed_lines",
    [67.7, 39.0, 196.6, 39.4],
    "M23",
    points=[
        [67.756, 39.226, 69.502, 39.226],
        [110.443, 39.226, 111.51, 39.226],
        [152.85, 39.226, 154.02, 39.226],
        [195.448, 39.226, 196.52, 39.226],
    ],
    line_mm=0.337,
    color=WHITE,
    level=LV,
    note="short dash from the selector to the USB sign",
)
ABL = [
    [56.853, 63.409, 70.605, 76.959],
    [99.359, 105.91, 113.11, 119.467],
    [141.866, 148.415, 155.612, 161.979],
    [184.374, 190.912, 198.115, 204.472],
]
P.print(
    "printed_lines",
    [56.8, 206.2, 204.5, 206.6],
    "M23",
    points=[[r3(q[a]), 206.403, r3(q[a + 1]), 206.403] for q in ABL for a in (0, 2)],
    line_mm=0.337,
    color=WHITE,
    level=LV,
    note="lines from A to B above the slide switches",
)
P.print(
    "printed_dots",
    [63.4, 205.8, 198.2, 207.0],
    "M23",
    points=[[x, 206.408] for x in (64.009, 70.006, 106.509, 112.51, 149.014, 155.015, 191.516, 197.518)],
    dot_mm=1.2,
    color=WHITE,
    level=LV,
)
for dx in (0.0, 47.01):
    stroke(
        [[223.51 + dx, 199.71], [222.82 + dx, 199.71]]
        + bend(222.82 + dx, 199.71, 220.82 + dx, 201.7, 2)
        + [[220.82 + dx, 231.9]]
        + bend(220.82 + dx, 231.9, 223.46 + dx, 234.54, 2.6, "y")
        + [[224.52 + dx, 234.54]],
        note="bracket from BEAT to TIME",
    )
    stroke(
        [[256.49 + dx, 254.25], [258.49 + dx, 254.25], [258.49 + dx, 256.25], [258.05 + dx, 255.58]], note="arrow behind ENTER"
    )
stroke([[271.66, 242.22], [269.66, 242.22], [269.66, 240.22], [270.09, 240.89]], note="arrow before BACK")
P.print(
    "printed_frame",
    [288.589, 90.437, 310.56, 120.293],
    "M23",
    line_mm=0.337,
    corner_r=1.5,
    color=WHITE,
    level=LV,
    title="frame round USB ASSIGN",
)
stroke([[295.78, 102.92], [294.79, 101.92], [294.79, 99.61]], note="line from the key to CH")
stroke([[303.29, 102.92], [304.27, 101.92], [304.27, 99.61]], note="line from the key to MASTER")
P.print(
    "printed_icon",
    [294.11, 98.56, 304.95, 100.07],
    "M23",
    icon="two arrow heads",
    outlines=[[[295.426, 100.07], [294.782, 98.56], [294.112, 100.07]], [[303.636, 100.07], [304.273, 98.56], [304.945, 100.07]]],
    color=WHITE,
    level=LV,
)
# signs over the contour knobs
stroke(drawn(T, "C19", 0.02), note="curve sign: channel fader, slow cut")
stroke(drawn(T, "C18", 0.02), note="curve sign: channel fader, fast cut")
stroke([[32.47, 243.87], [28.46, 241.96], [27.73, 241.96]], note="crossfader curve sign, first line")
stroke([[32.47, 241.96], [31.74, 241.96], [27.73, 243.87]], note="crossfader curve sign, second line")
P.print(
    "printed_lines",
    [36.9, 241.9, 41.0, 244.0],
    "M23",
    points=[[37.02, 242.10, 40.88, 242.10], [37.46, 242.10, 37.30, 243.92], [40.43, 242.10, 40.60, 243.92]],
    line_mm=0.337,
    color=WHITE,
    level=LV,
    note="crossfader curve sign: steep",
)
# marks round the source selectors: a line of 0.41 mm to each name
MARKS = [
    [
        [49.04, 33.73, 50.62, 34.65],
        [53.37, 30.36, 53.98, 31.30],
        [58.55, 29.06, 58.55, 30.07],
        [63.76, 30.28, 63.12, 31.30],
        [67.45, 34.20, 66.48, 34.65],
    ]
]
ends = lambda k: [r3(v) for v in (*T[k].pts[0], *T[k].pts[-1])]
MARKS += [
    [ends(k) for k in q]
    for q in (
        ("C1944", "C1946", "C1945", "C1942", "C1943"),
        ("C1949", "C1951", "C1950", "C1947", "C1948"),
        ("C1954", "C1956", "C1955", "C1952", "C1953"),
    )
]
P.print(
    "printed_lines",
    [49.0, 28.9, 196.0, 34.9],
    "M23",
    points=[q for m in MARKS for q in m],
    line_mm=0.411,
    color=WHITE,
    level=LV,
    note="lines from each selector to LN1, LN2, LN3, LN4 and D1 to D4",
)
CDP = [
    [55.142, 61.929, 66.935, 70.734],
    [97.644, 104.427, 109.447, 113.239],
    [140.152, 146.934, 151.948, 155.744],
    [182.66, 189.439, 194.455, 198.247],
]
P.print(
    "printed_lines",
    [55.0, 20.1, 198.3, 20.6],
    "M23",
    points=[[q[a], 20.352, q[a + 1], 20.352] for q in CDP for a in (0, 2)],
    line_mm=0.411,
    color=WHITE,
    level=LV,
    note="lines from the CD light to the PHONO light to the key",
)
stroke([[266.28, 19.09], [257.41, 19.09], [256.28, 18.36]], 0.411, note="line from LIMITER to its light")
# scales of the faders
FY_ = [248.4, 254.391, 260.387, 266.391, 272.379, 278.381, 284.389, 290.385, 296.379]
for a, b in (
    (53.748, 64.238),
    (69.838, 80.328),
    (96.214, 106.708),
    (112.301, 122.796),
    (138.681, 149.173),
    (154.766, 165.258),
    (181.149, 191.639),
    (197.232, 207.724),
):
    P.print(
        "printed_lines",
        [a, 248.2, b, 296.6],
        "M23",
        points=[[a, y, b, y] for y in FY_],
        line_mm=0.35,
        color=WHITE,
        level=LV,
        note="fader scale 9 to 1; the cap hides the middle line in the drawing",
    )
    for y0, y1 in ((242.222, 242.927), (302.203, 302.902)):
        P.print("printed_line", [a, y0, b, y1], "M23", color=WHITE, level=LV, note="thick end line of the fader scale, 10 and 0")
XF = [108.405, 112.841, 117.282, 121.713, 126.152, 130.583, 135.022, 139.455, 143.894, 148.33, 152.766]
P.print(
    "printed_lines",
    [108.2, 324.829, 152.95, 345.547],
    "M23",
    points=[[x, y0, x, y1] for x in XF for y0, y1 in ((324.829, 333.552), (339.424, 345.547))],
    line_mm=0.35,
    color=WHITE,
    level=LV,
    note="crossfader scale, eleven lines behind and before the slot",
)

# rear: x as on the top, z above the desk
RW, F2 = "#f1f1f1", float(FOOT)
up = lambda q: [[r3(x), r3(z + F2)] for x, z in q]


def outline(k, eps=0.02):
    return up(drawn(RE, k, eps))


def filled(k, color=RW, icon="title bar", **kw):
    q = outline(k)
    P.print("printed_icon", [r3(v) for v in bounds(q)], "M9", face="rear", icon=icon, outline=q, color=color, **kw)


def framed(k, mm=0.59, closed=True, **kw):
    q = up(drawn(RE, k, 0.02))
    q = q + q[:1] if closed else q
    b = bounds(q)
    P.print(
        "printed_path",
        [r3(b[0] - mm / 2), r3(b[1] - mm / 2), r3(b[2] + mm / 2), r3(b[3] + mm / 2)],
        "M9",
        face="rear",
        points=q,
        line_mm=mm,
        color=RW,
        **kw,
    )


def upright(x, z0, z1, mm=0.59, color=RW, **kw):
    P.print("printed_line", [r3(x - mm / 2), r3(z0 + F2), r3(x + mm / 2), r3(z1 + F2)], "M9", face="rear", color=color, **kw)


for title, bars_, frames in (
    ("FADER", ["F1664"], ["F1665"]),
    ("DIGITAL OUT and DIGITAL IN", ["F1659"], ["C223"]),
    ("LINE 4 to 1", ["F2001", "F1999", "F1997", "F2002"], ["F2003"]),
    ("EFX RETURN", ["F1994"], ["F1995"]),
    ("MIC", ["F1661"], ["F2118"]),
    ("USB B and USB A", ["F1985"], ["F1986"]),
    ("MIDI OUT", ["F1668"], ["F1669"]),
    ("REC OUT", ["F1671"], ["F1672"]),
    ("MASTER OUT", ["F1674"], ["F1675"]),
    ("BOOTH OUT", ["F1988"], ["F1989"]),
    ("EFX SEND", ["F1991"], ["F1992"]),
):
    for k in bars_:
        filled(k, note=f"white bar for {title}")
        framed(k, note=f"edge of the bar for {title}")
    for k in frames:
        framed(k, note=f"frame of {title}")
BLACK = "#0f0e0a"
for x in (171.88, 143.68, 115.48):
    upright(x, 69.57, 74.27, color=BLACK, note="gap between two LINE bars")
    upright(x, 38.97, 67.97, note="line between two channels")
upright(234.6, 69.57, 74.27, color=BLACK, note="gap between DIGITAL OUT and DIGITAL IN")
upright(263.96, 2.98, 7.28, 0.49, BLACK, note="gap between USB B and USB A")
for n, k in ((4, "F2122"), (3, "F2129"), (2, "F2135"), (1, "F2141")):
    filled(k, BLACK, icon=f"black box for the number {n}")
    s_ = RE[k]
    cx, cz, w = (s_.x0 + s_.x1) / 2, (s_.y0 + s_.y1) / 2, 0.8 if n == 1 else 1.5
    P.text(
        str(n),
        [r3(cx - w / 2), r3(cz - 1.15 + F2), r3(cx + w / 2), r3(cz + 1.15 + F2)],
        "M9",
        face="rear",
        color=RW,
        font=REARF,
        note="number of the channel in a black box",
    )
for k, mm in (("F1841", 0.59), ("F1931", 0.49), ("F2242", 0.49), ("F1973", 0.49), ("F2209", 0.51), ("F1907", 0.51)):
    framed(k, mm, note="small frame round a note")
filled("F2153", icon="white field under CAUTION")
filled("F2154", BLACK, icon="black field for the word CAUTION")
for k, icon in (("F2150", "white triangle with an exclamation mark"), ("F2152", "white triangle with a bolt")):
    filled(k, icon=icon)
filled("F2151", BLACK, icon="bolt in its triangle")
filled("F2149", BLACK, icon="exclamation mark in its triangle")
filled("F2147", icon="earth sign beside SIGNAL GND")
filled("F1974", icon="USB sign over USB A")
framed("C227", closed=False, note="sign for alternating current before AC IN")
for word, x0, z0, x1, z1, colour in WORDS["rear"]:
    P.text(word, [x0, r3(z0 + F2), x1, r3(z1 + F2)], "M9", face="rear", color=BLACK if colour == "#111111" else RW, font=REARF)

# left end: the two stickers, laid straight on the review photo (European unit); y from the rear edge, z above the desk
LF = lambda words, y0, z0, y1, z1, color, **kw: P.text(
    words, [y0, z0, y1, z1], "BA", face="left", color=color, font="Helvetica, bold", **kw
)
LABEL_W, LABEL_B = "#e6e6e6", "#3c3c3e"
P.print(
    "printed_box", [7.5, 6.0, 72.9, 42.2], "BA", face="left", corner_r=0.5, color="#d9d9da", note="ground of the rating plate"
)
P.print(
    "printed_box", [75.5, 7.0, 152.5, 53.2], "BA", face="left", corner_r=0.8, color="#1b1b1d", note="ground of the caution label"
)
GREY = "#9b9b9d"


def lline(points, mm, color, note=None):
    xs, zs = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_line" if len(points) == 2 else "printed_path",
        [r3(min(xs) - mm / 2), r3(min(zs) - mm / 2), r3(max(xs) + mm / 2), r3(max(zs) + mm / 2)],
        "BA",
        face="left",
        points=points,
        line_mm=mm,
        color=color,
        note=note,
    )


def lframe(y0, z0, y1, z1, mm, color, r=0.0, note=None):
    P.print("printed_frame", [y0, z0, y1, z1], "BA", face="left", line_mm=mm, corner_r=r, color=color, note=note)


# rating plate
P.brand([10.8, 36.4, 30.8, 40.5], "BA", "maker's name on the rating plate", face="left")
P.brand([45.3, 36.6, 56.6, 39.8], "BA", "small test mark with the digits R20", face="left")
P.brand([64.0, 35.0, 69.0, 40.5], "BA", "crossed-out waste bin: usual sign, take it from the standard", face="left")
LF("CE", 37.0, 36.4, 45.3, 40.7, LABEL_B, note="CE sign, letters from two circles")
P.print("printed_box", [63.8, 32.4, 68.8, 33.4], "BA", face="left", corner_r=0.05, color=LABEL_B, note="bar under the waste bin")
LF("MODEL NO./MODELE NO. DN-X1700", 10.7, 33.0, 59.5, 34.9, LABEL_B)
lframe(11.2, 26.2, 60.8, 32.0, 0.25, LABEL_B, note="field for the mains data")
for w, a, b in (("~ 230V", 16.0, 25.4), ("50Hz", 35.4, 39.5), ("43W", 50.3, 55.8)):
    LF(w, a, 28.1, b, 30.1, LABEL_B)
lframe(18.2, 21.5, 60.8, 26.2, 0.25, LABEL_B, note="field for the serial number")
LF("0000000000", 26.0, 22.2, 54.5, 25.4, "#77777a", note="made-up number: the real one differs on every unit")
LF("NO.", 11.0, 21.5, 13.7, 23.1, LABEL_B)
lline([[61.2, 22.4], [70.0, 22.4]], 0.5, LABEL_B, "a line of very small letters")
LF("D&M Holdings Inc.", 11.2, 17.4, 39.5, 19.8, LABEL_B)
lline([[44.0, 18.6], [70.0, 18.6]], 1.2, "#8a8a8c", "a line of small letters that can not be read")
lline([[7.7, 16.7], [72.6, 16.7]], 0.2, LABEL_B, "line across the plate")
for z in (13.6, 9.7):
    for k in range(13):
        LF(
            str((k + (1 if z > 10 else 14)) % 10),
            r3(17.0 + 4.55 * (k - 1) if k else 12.0),
            r3(z - 1.0),
            r3(18.2 + 4.55 * (k - 1) if k else 13.4),
            r3(z + 1.0),
            "#b4b4b8",
            note="two rows of pale numbers to be punched; not readable one by one",
        )
# caution label
for a, b, c, d in ((76.2, 37.6, 150.9, 50.7), (76.2, 22.4, 134.9, 36.1), (135.8, 22.4, 150.9, 36.1), (76.2, 7.8, 150.9, 21.0)):
    lframe(a, b, c, d, 0.3, GREY, 1.6, "thin frame on the caution label")
for w, a, b, c, d in (
    ("WARNING", 78.7, 44.5, 93.7, 48.6),
    (": SHOCK HAZARD - DO NOT OPEN.", 94.8, 44.5, 137.0, 47.5),
    ("AVIS", 78.3, 39.2, 85.8, 43.5),
    (": RISQUE DE CHOC \u00c9LECTRIQUE - NE PAS OUVRIR.", 86.8, 39.3, 148.7, 42.6),
    ("CAUTION", 78.3, 31.1, 90.3, 34.2),
    (": SHOCK HAZARD. DO NOT REMOVE SCREWS.", 91.5, 31.2, 133.3, 33.6),
    ("ATTENTION", 78.3, 26.5, 93.3, 29.6),
    (": RISQUE DE CHOC ELECTRIQUE.", 94.6, 26.5, 123.7, 28.9),
    ("NE PAS ENLEVER LES VIS.", 96.2, 23.6, 119.5, 25.7),
):
    LF(w, a, b, c, d, LABEL_W)
P.print(
    "printed_icon",
    [137.0, 24.2, 149.7, 35.0],
    "BA",
    face="left",
    icon="white triangle",
    outline=[[137.0, 24.2], [149.7, 24.2], [143.6, 35.0]],
    color=LABEL_W,
)
P.print(
    "printed_icon",
    [141.2, 25.3, 145.0, 33.0],
    "BA",
    face="left",
    icon="bolt in the triangle",
    outline=[[143.4, 33.0], [141.2, 29.2], [143.2, 29.0], [142.3, 25.3], [145.0, 29.9], [143.2, 30.0], [144.3, 33.0]],
    color="#1b1b1d",
)
for a, c, z, mm in ((78.0, 91.0, 17.9, 2.6), (93.7, 147.0, 17.6, 1.6), (78.3, 144.0, 14.3, 1.6), (78.3, 136.0, 10.9, 1.6)):
    P.print(
        "printed_lines",
        [a, r3(z - mm / 2), c, r3(z + mm / 2)],
        "BA",
        face="left",
        points=[[r3(y), z, r3(min(y + 0.75 * mm, c)), z] for y in [a + mm * k for k in range(int((c - a) / mm))]],
        line_mm=round(0.6 * mm, 2),
        color="#a9a9ab",
        note="a line of Japanese safety text, too small to read: shown as a row of short bars",
    )

# ---- 11. proof, gaps, brief ----------------------------------------------------------------------------------------------------------------
CAMS = [
    ("BT", "bt", "Review photo: straight from above"),
    ("BA", "ba", "Review photo: from the front left"),
    ("BR", "br", "Review photo: rear, straight on"),
    ("AFR", "afr", "Owner photo: rear, close and wide"),
    ("AFB", "afb", "Owner photo: underside and rear"),
    ("GC02", "gc02", "Maker studio picture 2: from the front right"),
]
for key_, name, title in CAMS:
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(key_, f"work/cam-{name}.json", name=title)
P.gaps = [
    "No right picture and no left picture straight on was found on any site (looked for in shops, reviews, forums, used offers and video stills). The left end is read off an angled review photo laid straight with a solved camera (0.7 mm); the right end comes from the maker's side view alone, so the colour of the push-in board support there is not known.",
    "Height of the feet: the side view draws them 2.2 mm high, the exploded view and the front view 3.1 mm. 2.2 mm is used because it gives the published 90 mm and 112 mm; loose sheets are thicker and give way under the 7.6 kg.",
    "Underside: one owner photo at a flat angle, laid straight to about 1.5 mm. The front end of the left slot field is dark on it, so the number of rows (19) is worked out from the pitch. The unit on that photo has lost the four rubbers under the transformer.",
    "Heights that no picture shows exactly: base rings of the RCA sockets, thickness of the washers, depth of the pressed frames round the CD/PHONO keys, tops of the meters, lights and slide knobs. They carry estimates with a reason.",
    "Sockets are drawn from the outside in the maker's views; how deep their inside goes is estimated from the kind of socket.",
    "The rating plate and the caution label are those of the European unit. The labels of the unit for the USA and Canada are listed with their size and left off.",
    "Lit colours are read off the maker's studio pictures; brightness is not measured. The screen pages are described by pictures only.",
    "The font files are not known; every word has the box of its own letters.",
    "The spare parts shop also shows the inside: main board, fader units, pots and cables. They are not modelled, only what can be seen from outside.",
]
P.brief = dict(
    summary="A four-channel DJ mixer, 320 x 357 mm, 88 mm high without its feet: one dark grey sheet case, a black glitter top panel that stands out 2 mm all round, a separate fader panel, a tilted-looking but flat colour screen window, two effect strips on a metallic red field at the right, 36 knobs with white ribs, 16 of them with a light ring, and a full rear with gold RCA, XLR, 6.3 mm, USB and MIDI sockets.",
    start_from="The Denon DJ DN-X1600 is the smaller sister (same knobs, keys, rings, faders, sockets and screws). Screws, RCA, XLR, 6.3 mm, combo, DIN, USB, IEC and 3.5 mm sockets can come from standard-parts.json; put them on the measured places and sizes.",
    new_shapes=[
        "Knobs with twelve round grooves and a raised white rib that runs over the top edge (large, middle), a small one with a white bar in its top.",
        "Selector knob whose round foot turns into a grip bar with hollow sides, with a white inlay, in a sloping light ring.",
        "Fader caps out of two leaning black plates with a white strip between them.",
        "BEAT keys: one end straight, the other half round, with a triangle.",
        "Top panel with pressed frames round the CD/PHONO keys and the A-THRU-B switches, red metallic fields printed on it.",
        "Rear ground post: gold hexagon sleeve with a screw inside.",
        "Black stepped caps on the PHONO sockets (supplied, listed as not shown).",
    ],
)
P.play = [
    "SOURCE SEL: chooses LINE 1 to 4, the digital input or USB for each channel; its ring is red for a line and blue for USB.",
    "CD/PHONO key: sets the line input of the channel to line level or to a turntable; the green or orange light shows it.",
    "LEVEL, HI, MID, LOW: input level and tone of the channel, shown on the meter beside them.",
    "EFX SEND 1 and 2: send the channel to one of the two effect strips. EFX INS does the same for the master, MIC EFX INS for the microphones.",
    "CUE: channel to the headphones. SPLIT CUE, PAN and LEVEL set the headphones.",
    "A-THRU-B: side of the crossfader for the channel. CONTOUR: curve of the faders. FADER START: faders start the players over the 3.5 mm sockets.",
    "Effect strips: EFX SELECT picks the effect, BEAT and TAP set its time, PARAMETERS and DRY/WET its sound, ON/OFF switches it.",
    "MIDI: turns the channel strip into a MIDI controller. USB ASSIGN: which USB pair feeds the channel or the master.",
    "UTILITY: menu on the screen; a long press locks the controls. MIDI CLK START/STOP: starts the clock on MIDI OUT.",
    "DUCKING: lowers the music while somebody speaks. LIMITER light: the master limiter works.",
    "Hole in the front wall: a screwdriver sets how heavy the crossfader moves.",
]
P.extra = dict(
    print_fonts=dict(top=TOPF, rear=REARF),
    parts_list_counts={
        "KNOB L": 20,
        "KNOB M": 9,
        "KNOB S": 3,
        "KNOB SEL": 4,
        "KNOB JOG": 2,
        "LENS RING VOL": 15,
        "LENS RING SEL": 4,
        "LENS RING JOG": 2,
        "LENS LED": 16,
        "BUTTON": 20,
        "BUTTON black": 5,
        "BUTTON EFX CUE": 2,
        "BUTTON CUE": 4,
        "BUTTON SEL": 4,
        "BUTTON ON OFF": 2,
        "RUBBER KEY": 2,
        "SLIDE KNOB": 4,
        "SHORT PIN": 8,
        "FOOT SHEET": 4,
        "PROTECTOR RUBBER": 4,
        "screw 2.6 x 6 countersunk": 11,
        "screw 3 x 6 countersunk": 4,
        "source": "service manual p.34 to 36",
    },
    box_contents=[
        "DN-X1700",
        "USB cable A to B",
        "mains cable",
        "manual on paper and on CD-ROM",
        "eight short pins on the PHONO sockets",
        "warranty card (USA)",
    ],
)
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
