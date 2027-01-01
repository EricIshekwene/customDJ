"""Denon DJ DN-X1600 packet: every piece, its place and its print, written from the maker's own drawings and from photos.

    MEASURE_KIT=<kit folder> python tools/packet.py [output folder]

It needs the private raw folder /home/user/raw/denon-dj-dn-x1600/ (fetch.py) with
  work/top29c.json, side29c.json   manual p.29, top and side view (vector drawings, joined with tools/chain.py)
  work/rear10c.json                manual p.10, rear view
  work/x17/work/top23c.json        the same view of the sister unit DN-X1700, manual p.23: shapes of the rubber keys
and tools/words.json (every printed word with the box round its letters, read off the same drawings).
Places on the top: x from the left edge, y from the rear edge. Heights of pieces on the top count from the top face.
The sister unit DN-X1700 shares the case, knobs, keys, caps and sockets: front view and side view of the case are the same drawing.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-x1600"
HERE = os.path.dirname(os.path.abspath(__file__))
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
OMZ, DS, SM = (
    "https://cdn.inmusicbrands.com/denondj/legacy/dnx1600/dnx1600-ownersmanual.zip",
    "manual/dnx1600-datasheet.pdf",
    "service/DNX1700.pdf",
)
for k, n, t, tol in (
    ("M6", 6, "front view, and top view with names", 0.4),
    ("M8", 8, "top view with numbers for every control", 0.3),
    ("M9", 9, "what the controls do", 0.5),
    ("M10", 10, "display, and rear view to scale", 0.3),
    ("M29", 29, "specifications, top view and side view with dimensions, to scale", 0.3),
):
    P.source(k, url=OMZ, page=n, title=f"Owner's manual, English, p.{n} of the PDF in the zip: {t}", tag="drw", tol=tol)
P.source(
    "D1",
    DS,
    page=1,
    title="Data sheet (new product, preliminary, February 2010): features, specifications, pictures of the top and the rear",
)
P.source(
    "X23",
    url="https://cdn.inmusicbrands.com/denondj/legacy/dnx1700/dnx1700-ownersmanual.zip",
    page=23,
    title="Owner's manual of the sister unit DN-X1700, English, p.23: top view and side view, to scale; same knobs, keys and case",
    tag="drw",
    tol=0.3,
)
for n, t in (
    (32, "exploded view 1: case, feet, rubbers, rear panel, labels"),
    (33, "exploded view 2: top panel, fader panel, knobs, rings, keys, lenses"),
    (34, "parts list 1"),
    (35, "parts list 2"),
    (36, "parts list 3: screws"),
):
    P.source(f"SV{n}", SM, page=n, title=f"Service manual of the sister unit DN-X1700, p.{n}: {t}", tag="drw", tol=0.8)
for k, f, t in (
    ("TP", "djresource_denon-dn-x1600.jpg", "Maker studio picture: straight from above, lit (965 x 1077 px)"),
    ("MP", "audiofanzine_denon-dj-dn-x1600-98411.jpg", "Maker studio picture: from the front left, lit"),
    ("SR", "sonovente_24117_2.jpg", "Maker studio picture: rear, straight on"),
    ("AT", "audiofanzine_denon-dj-dn-x1600-4265126.jpg", "Owner photo: from above, switched off (2058 x 2560 px)"),
    ("AL", "audiofanzine_denon-dj-dn-x1600-5602312.jpg", "Owner photo: from above, switched on"),
    ("AR", "audiofanzine_denon-dj-dn-x1600-5545778.jpg", "Owner photo: whole rear, without the short pins"),
    ("SP", "bigcommerce_top-panel-dnx1600-2__29455.1544686683.jpg", "Shop photo of a spare part: the bare top panel"),
    ("BP", "bonedo_Produktfoto_Denon_DN-X1600-2048x1205.jpg", "Review photo: whole mixer from the front right"),
    ("BR", "bonedo_Backpanel_total_Denon_DN-X1600-2048x1205.jpg", "Review photo: rear and top from behind"),
    ("BE", "bonedo_Effekt_Sektion_Denon_X1600_-2048x1205.jpg", "Review photo: effect field, front right corner"),
    ("BI", "bonedo_Input_Matrix_Denon_DN-X1600-2048x1205.jpg", "Review photo: source selector and CD/PHONO key"),
    ("BM", "bonedo_Mastersektion_Denon_X1600_-2048x1204.jpg", "Review photo: master level, balance, meters, rear right corner"),
    (
        "BK",
        "bonedo_MIDI_SEKTION_KNOBS_Denon_DN-X1600_-2048x1205.jpg",
        "Review photo: PARAM knobs, slide switch, screen window off",
    ),
    ("BB", "bonedo_MIID_SEKTION_Buttons_Denon_DN-X1600-2048x1205.jpg", "Review photo: FUNC and PAGE keys"),
    ("BG", "bonedo_MIDI_Page_Denon_DN-X1600-2048x1205.jpg", "Review photo: MIDI PAGE key, front edge"),
    ("BD", "bonedo_Display_Denon_DN-X1600-2048x1205.jpg", "Review photo: display lit"),
    ("BF", "bonedo_Fadersektion_Denon_DN-X1600.jpg", "Review photo: fader panel and front edge"),
    ("BX", "bonedo_Crossfader_Denon_DN-X1600-2048x1205.jpg", "Review photo: crossfader and front edge"),
    ("BQ", "bonedo_EQ-Sektion_Denon_DN-X1600-2048x1205.jpg", "Review photo: tone knobs of all channels"),
    ("BW", "bonedo_Ducking_Denon_DN-X1600-2048x1205.jpg", "Review photo: microphone section, source selector 1"),
    ("BO", "bonedo_Mikrofon-EQS_Denon_DN-X1600-2048x1205.jpg", "Review photo: microphone tone knobs, channel meter"),
    ("BS", "bonedo_Faderstart_Denon_DN-X1600-2048x1205.jpg", "Review photo: FADER jacks, DIGITAL OUT"),
    ("BN", "bonedo_Inputs_Denon_DN-X1600-2048x1205.jpg", "Review photo: LINE, REC, MASTER and BOOTH sockets"),
    ("BU", "bonedo_USB_Denon_DN-X1600-2048x1205.jpg", "Review photo: mains, power key, USB and MIDI sockets"),
    ("B1", "bonedo_Mike1_Denon_DN-X1600_01-2048x1205.jpg", "Review photo: EFX SEND and MIC 2 jacks"),
    ("B2", "bonedo_mike2_Denon_DN-X1600.jpg", "Review photo: MIC 1 socket, screws, clear button"),
    ("SX", "bigcommerce_use-up-knob-fader-dnx1700-3__57087.1544686701.jpg", "Shop photo: the crossfader cap alone"),
    ("SC", "bigcommerce_knob-fader-ch-dnx1700-6__95834.1544686703.jpg", "Shop photo: the channel fader cap alone"),
    ("EC", "enginedj_6f67294fcbd493f87f5dd05df0e41a88479dbb0e.jpg", "Forum photo: two channel fader caps with broken levers"),
    ("EF", "enginedj_acbc4bd8d29582b5fea8dc64abc7b6fb30627991.jpg", "Forum photo: a channel fader unit on its board"),
):
    P.source(k, f, title=t, tag="photo", tol=0.6)
SPARE = dict(
    top_panel=("402310098102P", "top-panel-dnx1600-2__29455.1544686683.jpg", "the bare top panel of the DN-X1600"),
    ch_fader=("674010003001S", "volume-for-dj-mixer-6__86089.1544686718.jpg", "the channel fader unit"),
    flex=("2115658002", "flex-fader-dnx1500s-denon-dnx600-7__96061.1544686677.jpg", "the FLEX FADER crossfader unit"),
    button=("411510074108P", "button-dnx1700-3__89798.1544686698.jpg", "the square key with its spring frame"),
    button_cue=("411510075101P", "411510075101P__68425.1654009368.jpg", "the CUE key with its spring frame"),
    cap_x=("412510034004P", "use-up-knob-fader-dnx1700-3__57087.1544686701.jpg", "the crossfader cap"),
    cap_ch=("412510039009P", "knob-fader-ch-dnx1700-6__95834.1544686703.jpg", "the channel fader cap"),
)


def shop(parts, key):
    """the spare part picture of a parts shop as one more reference, and the maker's part number"""
    number, file, shows = SPARE[key]
    rec = next(r for r in P.saved if r["file"].endswith(file))
    P.spare(
        parts,
        number,
        rec["url"],
        rec.get("page") or "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-x1600-spare-parts-dnx-1600/",
        shows,
    )


T, RE = P.drawing("work/top29c.json", "M29"), P.drawing("work/rear10c.json", "M10")
X17 = P.drawing("work/x17/work/top23c.json", "X23")  # the sister's top view: here the rubber keys are drawn in their real size

# what the DN-X1600's own pictures show of each piece
PICS = {
    "case": [("BP", "right end and front wall"), ("MP", "front wall and left end, dark"), ("BE", "front right corner, paint")],
    "inner_sheet": [("BK", "gaps and slots look black inside")],
    "rear_panel": [("BR", "whole panel"), ("SR", "whole panel, studio, straight on"), ("AR", "whole panel without short pins")],
    "foot": [("M6", "front view, two of the four")],
    "screw_case": [("BE", "two at the front right corner"), ("BP", "all on the right end and the front wall")],
    "screw_rear": [("B2", "two close up at the upper corner"), ("BR", "all of them")],
    "screw_rear_small": [("B2", "two beside the MIC 1 socket"), ("BS", "between the FADER jacks")],
    "screw_top": [("BM", "two of them close up"), ("BK", "one beside PARAM 4"), ("SP", "the empty holes")],
    "screw_fader_panel": [("BK", "close-up"), ("BF", "one corner")],
    "rubber_cap": [("BX", "from above"), ("BP", "on the front wall")],
    "board_support": [("BP", "bright white on the right end")],
    "locating_pin_front": [("BE", "beside the front right corner"), ("M6", "front view, two pieces")],
    "clear_button": [("B2", "close-up"), ("BR", "both, at the upper corners")],
    "slot_mark": [("BP", "right end")],
    "lance_slot": [("BP", "right end, between two screws")],
    "knob_l": [
        ("BM", "MASTER LEVEL and BOOTH LEVEL close up"),
        ("BE", "PARAMETERS and DRY/WET close up"),
        ("BQ", "twelve of them"),
    ],
    "knob_m": [("BW", "both TRIM knobs close up"), ("BQ", "four LEVEL knobs")],
    "knob_s": [("BM", "BAL close up"), ("AT", "both CONTOUR knobs")],
    "knob_sel": [("BI", "close-up, no ring round its foot"), ("BR", "from behind"), ("AT", "from above")],
    "knob_jog": [
        ("BE", "EFX SELECT with its ring, PARAM 2 to 4 without"),
        ("BK", "four PARAM knobs close up"),
        ("AT", "from above"),
    ],
    "ring_vol": [("BM", "round MASTER LEVEL, off"), ("BE", "round DRY/WET, off"), ("AL", "lit red"), ("TP", "lit red")],
    "ring_jog": [("BE", "off"), ("AL", "lit red"), ("TP", "lit red")],
    "key_white": [("BB", "FUNC keys"), ("BM", "EFX INS"), ("BW", "microphone keys"), ("TP", "some lit pink-red, some white")],
    "key_line": [("BI", "in its sunk frame"), ("AT", "four of them")],
    "key_cue": [("BK", "two of them, off"), ("AL", "lit"), ("TP", "lit")],
    "key_beat_left": [("BE", "off"), ("TP", "from above")],
    "key_beat_right": [("BE", "off"), ("TP", "from above")],
    "key_tap": [("BE", "off, pale blue-grey"), ("AL", "lit green"), ("TP", "from above")],
    "key_time": [("BE", "black, no light"), ("TP", "from above")],
    "key_param_on": [("BE", "off, pale blue-grey"), ("TP", "from above")],
    "key_onoff": [("BE", "off, white"), ("AL", "lit pale green"), ("TP", "lit pale green")],
    "slide_knob": [("BK", "close-up"), ("AT", "four of them")],
    "led_lens": [("BI", "CD and PHONO lights close up, off"), ("BM", "CH and MASTER lights, off")],
    "meter_channel": [("BO", "close-up, off"), ("TP", "lit"), ("BW", "upper end")],
    "meter_master": [("BM", "close-up, off"), ("TP", "lit")],
    "cap_channel": [
        ("SC", "end and top close up, white strip"),
        ("BF", "all four"),
        ("EC", "two loose ones"),
        ("AT", "from above"),
    ],
    "cap_cross": [("SX", "end and top close up, white strip"), ("BX", "close-up"), ("BF", "from the front left")],
    "phones_jack": [("AT", "from above"), ("BP", "from the front")],
    "rca_white": [("BN", "close-up"), ("BR", "from behind"), ("AR", "all of them without short pins")],
    "rca_red": [("BN", "close-up"), ("BR", "from behind"), ("AR", "all of them without short pins")],
    "rca_digital_out": [("BS", "close-up"), ("BU", "from the side")],
    "phono_cap": [("BN", "on all six PHONO sockets"), ("BR", "from behind")],
    "mini_jack": [("BS", "all four"), ("BU", "two of them")],
    "jack_rear": [("B1", "three close up"), ("BR", "all seven")],
    "xlr_out": [("BN", "both"), ("BR", "both")],
    "din": [("BU", "close-up"), ("BR", "from behind")],
    "usb_b": [("BU", "close-up"), ("BR", "from behind")],
    "usb_a": [("BU", "close-up"), ("BR", "from behind")],
    "inlet": [("BU", "close-up"), ("BR", "from behind")],
    "power_key": [("BU", "close-up"), ("BR", "from behind")],
    "ground_post": [("BN", "from the side"), ("BR", "from behind")],
}
_part = P.part


def part(id, *a, refs=(), **kw):
    return _part(id, *a, refs=list(refs) + PICS.get(id, []), **kw)


P.part = part

# ---- small tools -----------------------------------------------------------------------------------------------------------------
top = lambda v, how="top view", tol=0.3: drw(v, "M29", how, tol)
side = lambda v, how="side view", tol=0.3: drw(v, "M29", how, tol)
rear = lambda v, how="rear view", tol=0.3: drw(v, "M10", how, tol)
iso = lambda v, how="exploded view", tol=0.8: drw(v, "SV32", f"{how}; drawn for the sister DN-X1700, same case", tol)
real = lambda v, how, tol=0.3: drw(
    v,
    "X23",
    f"{how}; the DN-X1600 manual draws this piece smaller than it is, the bare top panel (SP) has the opening of the sister unit",
    tol,
)
sis = lambda v, how, tol=0.5: est(v, f"{how}; measured on a photo of the sister DN-X1700, the same part", tol)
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


def near(x, y, w, h=None, D=T, tol=0.15):
    """the id of the drawn outline of this size at this place"""
    h = h or w
    L = [
        f
        for f in D.F.values()
        if abs(f["w"] - w) < tol and abs(f["h"] - h) < tol and math.hypot(f["x"] - x, f["y"] - y) < 0.6 and len(f["pts"]) > 4
    ]
    if not L:
        raise SystemExit(f"nothing of {w} x {h} at {x},{y}")
    return min(L, key=lambda f: abs(f["w"] - w) + abs(f["h"] - h) + math.hypot(f["x"] - x, f["y"] - y))["id"]


# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W, D = top(320.0, "length line 320 in the top view", 0.3), top(357.0, "length line 357 in the top view", 0.3)
FOOT = drw(
    3.1,
    "M6",
    "feet in the front view. 88.0 + 3.1 = 91.1, published 91; 110.0 + 3.1 = 113.1 with the knobs, published 113. The side view draws them only 2.2 mm high, and the sister unit with the same case is published as 90 and 112",
    0.5,
)
H = rear(88.0, "underside of the case to the top face", 0.3) + FOOT
FX, FY = float(W), float(D)
PLATE = side(2.0, "edge of the top panel", 0.2)
SKIN = est(1.0, "steel sheet of this size; the bare edge round the rear panel is about 1 mm wide on the photos", 0.2)
CX = [45.0 + 42.5 * i for i in range(4)]  # white line at the left of each channel strip; a strip is 42.5 wide
WHITE, DARK, BEIGE, REDSIGN = "#dfe0e8", "#17171b", "#b3a68f", "#c32525"
P.identity = dict(
    brand="Denon DJ",
    model="DN-X1600",
    maker="D&M Professional",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(
        2010,
        "D1",
        "the data sheet of February 2010 still calls it a new product, preliminary; the manual and the device list say 2009",
    ),
    status="discontinued",
    colours=["black"],
    name_in_the_box="DN-X1600 professional 4 channel digital DJ mixer",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(2.0, "corner of the top panel", 0.2),
    published=dict(
        width_mm=pub(320, "M29"),
        depth_mm=pub(357, "M29"),
        height_mm=pub(91, "M29"),
        weight_kg=pub(6.2, "M29"),
        height_over_knobs_mm=pub(113, "M29"),
        depth_over_the_sockets_mm=pub(369, "M29"),
    ),
    measured=dict(
        case_width_mm=rear(316.0),
        case_depth_mm=side(352.6),
        case_height_mm=rear(86.0),
        top_panel_thickness_mm=PLATE,
        highest_point_above_desk_mm=side(113.1, "knob pointer 110.0 above the case bottom, and the foot"),
    ),
    feet=dict(count=4, dia_mm=20, centres_mm=[[30, 32.4], [290, 32.4], [30, 322.5], [290, 322.5]]),
    engine=dict(
        body_color="#3a3a3d",
        face_color="#3a3a3d",
        top_color="#16151a",
        legend_color=WHITE,
        top_roughness=0.35,
        top_metalness=0.15,
    ),
)
P.check("overall width", 320.0, 320, "M29", 0.5)
P.check("overall depth of the top panel", 357.0, 357, "M29", 0.5)
P.check("height without knobs", float(H), 91, "M29", 1.0)
P.check("height over the knobs (side view)", 110.0 + float(FOOT), 113, "M29", 0.5)
P.check("depth over the ground post (side view)", 357.0 + 11.45, 369, "M29", 0.5)
P.materials = [
    dict(
        part="top panel",
        material="metal sheet 2 mm, painted (est aluminium)",
        finish="black with fine glitter, semi-gloss, prints on it",
        color="#16151a",
        src="BI",
    ),
    dict(
        part="printed fields",
        material="metallic ink",
        finish="champagne grey with coarse glitter; light beige in studio light, brown-grey in dim light",
        color=BEIGE,
        src="BE",
    ),
    dict(part="case", material="steel sheet 1 mm, bent", finish="dark grey paint with a fine texture", color="#3a3a3d", src="BP"),
    dict(part="rear panel", material="metal sheet, painted", finish="black, matt, white print", color="#0f0e0a", src="BR"),
    dict(
        part="knobs",
        material="plastic with a soft matt skin",
        finish="black or grey with a white pointer",
        color="#2c2a2d",
        src="BE",
    ),
    dict(part="rings and keys", material="translucent plastic, lit from below", finish="matt", color="#7c8798", src="BM"),
]
P.specs = dict(
    weight_kg=pub(6.2, "M29"),
    power="AC 120 V 60 Hz (USA, Canada) or AC 230 V 50 Hz (Europe), 34 W",
    screen="large fluorescent display (FL tube) with dot letters, digits and signs in white, red and orange",
    channel_fader=pub(60, "M29", "travel of the channel fader, mm"),
    crossfader=pub(45, "M29", "travel of the FLEX FADER, mm, its drag is set through the hole in the front wall"),
    meters="4 channel meters and 2 for CUE/MASTER, each with 16 steps: peak and +10 to -40 dB",
)
P.io = [
    dict(panel="rear", what="RCA pairs LINE 2 to 4: PHONO and CD each; LINE 1: CD1 and CD2", count=8),
    dict(panel="rear", what="RCA digital out", count=1),
    dict(panel="rear", what="RCA pairs REC OUT and MASTER OUT", count=2),
    dict(panel="rear", what="XLR master out", count=2),
    dict(panel="rear", what="6.3 mm jacks: BOOTH OUT 2, EFX SEND 2, EFX RETURN 2, MIC 2", count=7),
    dict(panel="rear", what="XLR MIC 1", count=1),
    dict(panel="rear", what="3.5 mm FADER start jacks", count=4),
    dict(panel="rear", what="5-pin DIN MIDI OUT", count=1),
    dict(panel="rear", what="USB B (computer) and USB A (stick)", count=2),
    dict(panel="rear", what="mains inlet IEC C14, power push switch, SIGNAL GND terminal", count=3),
    dict(panel="top", what="6.3 mm headphones jack", count=1),
]

# ---- 3. openings of the top panel (used by the panel, by its paint and by the inner sheet) ------------------------------------------
STEP = 42.5
EQ = [(67 + STEP * i, y) for i in range(4) for y in (87.5, 120.5, 153.5)]
PARAM_Y = [137.3, 163.3, 189.2, 215.2]
SELECT = [(58.5 + STEP * i, 39.5) for i in range(4)]
VOL_RINGS = [(280, 19), (297, 327.5)]
KNOB_L_PLAIN = [(280, 74.5), (25.5, 106.5), (25.5, 139.5), (263, 296.5)] + EQ
KNOB_M_AT = [(16.5, 39.5), (16.5, 66)] + [(77 + STEP * i, 61.5) for i in range(4)] + [(25.5, 183.5), (25.5, 283.5), (25.5, 307.5)]
KNOB_S_AT = [(233, 17.5), (16.5, 233.5), (34.5, 233.5)]
JOG_AT = (280, 267.5)
PARAMS = [(233, y) for y in PARAM_Y]
HOLE = {
    k: photo(v, "SP", f"round opening under {w}, white spot on the bare panel laid straight (rms 0.5 mm over 42 openings)", 0.4)
    for k, v, w in (
        ("l", 12.6, "the large knobs without a ring"),
        ("m", 10.5, "the middle knobs"),
        ("s", 8.3, "the small knobs"),
        ("sel", 9.5, "the source selectors"),
        ("param", 10.7, "the PARAM knobs"),
    )
}
# square keys: control id -> place in the drawing; all are 8.2 mm keys in 9.4 mm openings
KEY_AT = dict(
    mic1_onoff=(34.51, 38.73),
    mic2_onoff=(34.51, 65.27),
    ducking=(34.51, 87.0),
    mic_efx=(25.67, 161.54),
    ch1_midi=(54.87, 66.0),
    ch2_midi=(97.33, 66.0),
    ch3_midi=(139.87, 66.0),
    ch4_midi=(182.37, 66.0),
    ch1_efx=(67.08, 177.97),
    ch2_efx=(109.78, 177.97),
    ch3_efx=(152.23, 177.97),
    ch4_efx=(194.69, 177.97),
    master_efx=(280.27, 43.87),
    utility=(260.34, 100.7),
    midi_clk=(279.87, 100.7),
    fader_start_ch=(16.51, 214.48),
    fader_start_cross=(34.54, 214.48),
    split_cue=(34.53, 265.46),
    efx_cue=(293.1, 249.41),
    func1=(232.88, 249.26),
    func2=(232.88, 270.21),
    func3=(232.88, 291.16),
    func4=(232.88, 312.12),
    midi_page=(232.88, 337.62),
)
# seen on two photos (AT with a solved camera, TP): these keys and their openings stand a little beside the drawn place
KEY_OFF = dict(
    mic1_onoff=(0.6, 1.0), mic2_onoff=(0.6, 0.9), ducking=(0.6, 0.3), fader_start_cross=(0.6, 0.0), split_cue=(0.7, -1.2)
)
SQUARE = {k: (near(x, y, 9.41), near(x, y, 8.21)) for k, (x, y) in KEY_AT.items()}
LINE_AT = [(79.1, 18.06), (121.8, 18.06), (164.4, 18.06), (206.7, 18.06)]
LINE_KEY = [(near(x, y, 14.02), near(x, y, 9.21), near(x, y, 8.0, tol=0.3)) for x, y in LINE_AT]  # sunk frame, opening, key
CUE_AT = [(67.07 + STEP * i + d, 199.38) for i, d in enumerate((0, 0.12, 0.05, 0.0))]
CUE_KEY = [(near(x, y, 19.03, 9.41), near(x, y, 18.03, 8.21)) for x, y in CUE_AT]
SLIDES = [
    (near(x, 214.4, 20.03, 12.02), near(x, 214.4, 13.52, 8.01), near(x, 214.4, 5.01, 6.01)) for x in (67.07, 109.7, 152.2, 194.6)
]
moved_to = lambda k, x, y: [[r3(a - float(X17[k].x) + x), r3(b - float(X17[k].y) + y)] for a, b in drawn(X17, k)]
BEAT_AT = dict(beat_left=(267.25, 214.5), beat_right=(292.75, 214.5))
BEAT_OPEN = dict(beat_left=moved_to("C41", *BEAT_AT["beat_left"]), beat_right=moved_to("C150", *BEAT_AT["beat_right"]))
ROUND = dict(
    tap=(280, 229.5, 14.0),
    time=(267, 249.5, 9.0),
    param_on=(297, 296.5, 9.0),
    efx_on=(263, 335.5, 16.6),
    phones=(25.5, 336.5, 11.2),
)
LEDS = dict(
    sigpk_led=(13.5, 23.0, "SIG/PK", "#e8a23a", "green with a signal, orange, red at the peak"),
    usb_ch_led=(294.8, 93.3, "CH", "#3f7dff", "blue"),
    usb_master_led=(304.3, 93.3, "MASTER", "#3f7dff", "blue"),
    **{
        f"ch{i+1}_{'cd1' if i == 0 else 'cd'}_led": (52.5 + STEP * i, 20.5, "CD1" if i == 0 else "CD", "#7dfc6a", "green")
        for i in range(4)
    },
    **{
        f"ch{i+1}_{'cd2' if i == 0 else 'phono'}_led": (
            64.5 + STEP * i,
            20.5,
            "CD2" if i == 0 else "PHONO",
            "#f0643a",
            "orange-red",
        )
        for i in range(4)
    },
)
TOP_SCREWS = [
    (43.2, 9.3),
    (262, 9.4),
    (9.5, 86.5),
    (310, 66.3),
    (130.5, 206.8),
    (218.3, 215.3),
    (310, 215.3),
    (9.5, 196.3),
    (9.5, 298.3),
    (41.3, 298.3),
    (9.5, 347.3),
    (41.3, 347.3),
    (218.3, 347.5),
    (310, 347.5),
]
FADER_SCREWS = [(52.7, 230.5), (208.8, 230.5), (52.7, 342.5), (208.8, 342.5)]
METER_X = [48.4 + STEP * i for i in range(4)]
CH_METER = [rr(x - 1.81, 78.2, x + 1.81, 162.78, 0.3, 3) for x in METER_X]
MASTER_METER = [rr(x - 1.8, 29.49, x + 1.8, 114.63, 0.3, 3) for x in (225.0, 241.0)]
LCD_OPEN, FADER_OPEN = drawn(T, "F7044"), rr(47.75, 225.5, 213.75, 347.5, 2.0)
plain_holes = (
    [circle(x, y, 20.2, 64) for x, y in VOL_RINGS]
    + [circle(*JOG_AT, 18.2, 64)]
    + [circle(x, y, float(HOLE["sel"])) for x, y in SELECT]
    + [circle(x, y, float(HOLE["l"])) for x, y in KNOB_L_PLAIN]
    + [circle(x, y, float(HOLE["m"])) for x, y in KNOB_M_AT]
    + [circle(x, y, float(HOLE["s"])) for x, y in KNOB_S_AT]
    + [circle(x, y, float(HOLE["param"])) for x, y in PARAMS]
    + [
        [[r3(x + KEY_OFF.get(k, (0, 0))[0]), r3(y + KEY_OFF.get(k, (0, 0))[1])] for x, y in drawn(T, a)]
        for k, (a, _) in SQUARE.items()
    ]
    + [drawn(T, a) for a, _ in CUE_KEY]
    + list(BEAT_OPEN.values())
    + [circle(x, y, d) for x, y, d in ROUND.values()]
    + [circle(q[0], q[1], 3.0, 24) for q in LEDS.values()]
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
    + [circle(x, y, 6.4, 32) for x, y in TOP_SCREWS]
)
SUNK = photo(
    0.8, "BI", "depth of the pressed frames round the CD/PHONO keys and the slide switches, from their bright edges", 0.4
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


# printed fields of the champagne grey ink. The effect field is cut by the two panel screws at its right edge
FIELD = notch(notch(drawn(T, "C1425"), 310, 215.3, 3.4), 310, 347.5, 3.4)
SCREEN_FIELD, TITLE_FIELD = drawn(T, "C1424"), drawn(T, "F7041")
INS_BOX = lambda cx, cy: rr(cx - 13.0, cy - 8.86, cx + 13.0, cy + 8.86, 0.6)
EFX_BOXES = [INS_BOX(280.0, 46.15), INS_BOX(25.51, 163.65)] + [INS_BOX(x, 180.15) for x in (67.0, 109.71, 152.16, 194.61)]
MIDI_FRAME, MIDI_INSIDE, PAGE_FIELD, PAGE_INSIDE = (
    drawn(T, "F1902"),
    drawn(T, "F1901"),
    drawn(T, "F186", 0.02),
    drawn(T, "F1906", 0.02),
)
CUE_BOX = drawn(T, "F1909")
MIDI_BOX = [
    (drawn(T, a), drawn(T, b)) for a, b in (("F3270", "F3269"), ("F3293", "F3292"), ("F3316", "F3315"), ("F3339", "F3338"))
]
TAGS = ["F2188", "F2261", "F2276", "F1925"]
PLATES = ["F3190", "F3179", "F3178", "F3151", "F3160"]
SIGNS = {
    "F2393": "power key pushed in, before ON",
    "F2394": "power key out, before OFF",
    "F2934": "spanner beside UTILITY",
    "F2360": "USB sign of USB ASSIGN",
    "F2878": "USB sign beside USB A/B",
    **{k: "USB sign of the source selector" for k in ("F3121", "F3125", "F3137", "F3143", "F3131", "F3133", "F3130", "F3142")},
}


# ---- 4. pieces of the case -------------------------------------------------------------------------------------------------------
own = lambda q: moved(q, FX / 2, FY / 2)  # top panel: its own middle
layer = lambda q, holes, z, h, c: dict(xy=own(q), holes=[own(o) for o in holes], h=h, at=[0, 0, z], colour=c)
panel_edge = rr(0, 0, FX, FY, 2.0)
ink = lambda q, c, more=(), z=2.0: layer(q, holes_in(q, upper) + list(more), z, 0.03, c)
paint = [ink(q, BEIGE) for q in (FIELD, SCREEN_FIELD, TITLE_FIELD, *EFX_BOXES)]
paint += [layer(MIDI_FRAME, [MIDI_INSIDE], 2.0, 0.03, BEIGE), layer(PAGE_FIELD, [PAGE_INSIDE], 2.0, 0.03, BEIGE)]
paint += [ink(CUE_BOX, "#16151a", z=2.03)]
paint += [layer(a, [b], 2.0, 0.03, WHITE) for a, b in MIDI_BOX]
paint += [layer(drawn(T, i, 0.02), [], 2.0, 0.03, WHITE) for i in TAGS + PLATES + list(SIGNS)]
P.part(
    "top_panel",
    "Top panel",
    "plate",
    dict(w=W, d=D, h=PLATE),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(2.0, "corner", 0.2),
        sunk_frames_depth=SUNK,
        screw_hole_dia=photo(6.4, "SP", "dark ring of the countersink on the bare panel", 0.5),
        knob_openings_large=HOLE["l"],
        knob_openings_middle=HOLE["m"],
        knob_openings_small=HOLE["s"],
        selector_openings=HOLE["sel"],
        param_openings=HOLE["param"],
    ),
    profile=dict(
        kind="flat layers with openings; the thin last layers are the champagne grey and white printed fields",
        c="drw",
        src="M29",
        tol=0.3,
        base="underside of the panel, 89.1 mm above the desk",
        solids=[layer(panel_edge, through, 0, 1.2, "#16151a"), layer(panel_edge, upper, 1.2, 0.8, "#16151a")] + paint,
    ),
    material="metal sheet, painted (aluminium, est)",
    colour="#16151a",
    finish="semi-gloss black with fine glitter in many colours; knobs mirror in it. The champagne fields are a metallic ink with coarse glitter: light beige under studio light, brown-grey with a flash",
    detail=[
        "Overhangs the case: 2 mm on the left and right, 2.4 mm at the rear, 2 mm at the front.",
        "Frames round the CD/PHONO keys (14 x 14) and round the A-THRU-B switches (20 x 12) are pressed in by about 0.8 mm and painted like the panel.",
        "Champagne fields: one round the screen, a title bar EFX and the large effect field below it, 1.3 and 1.4 mm of black between them; one box each round EFX INS, MIC EFX INS and the four EFX SEND keys; a 0.7 mm frame round the MIDI column with a solid head; a frame round the MIDI PAGE key that a line ties to the effect field.",
        "White print: frames of the four MIDI keys, plates PAGE 1 to 4 and PAGE, plates LN1 to LN4.",
        "Fourteen black countersunk screws, flush; two of them bite into the right edge of the effect field.",
    ],
    refs=[
        ("M29", "outline, openings and all print, to scale"),
        ("M8", "the same top view, larger"),
        ("TP", "whole panel, lit"),
        ("AT", "whole panel, switched off, sharp"),
        ("SP", "the bare panel: size of every opening"),
        ("BI", "glitter in the paint"),
        ("BE", "effect field, corner and edge"),
        ("SV33", "item 36 in the exploded view of the sister unit"),
    ],
    build=[
        "Pull up the outline 320 x 357 with corner radius 2 by 1.2 mm with all openings, then a second layer of 0.8 mm with the wider openings of the sunk frames.",
        "Lay the champagne and white fields on it as a film of 0.03 mm.",
        "Use a clear coat over a black base with fine metallic flakes; the champagne ink uses larger flakes.",
        "Print words, dots and lines from dossier.json: white on black, black on the champagne and white fields.",
    ],
    unknown=["metal and exact thickness of the paint", "depth of the pressed frames is read off a photo"],
)
shop("top_panel", "top_panel")

FCX, FCY = 130.75, 286.5
SLOT_X = [67 + STEP * i for i in range(4)]
CH_SLOT = lambda i: rr(65.38 + STEP * i, 238.8, 69.0 + STEP * i, 305.9, 0.3, 3)
X_SLOT = rr(102.9, 334.3, 158.8, 337.95, 0.3, 3)
fp = lambda q: moved(q, FCX, FCY)
FP_EDGE = rr(47.89, 225.65, 213.6, 347.37, 1.8)
P.part(
    "fader_panel",
    "Fader panel",
    "plate",
    dict(
        w=top(165.7, "outline of the plate"),
        d=top(121.7, "outline of the plate"),
        h=est(2.0, "lies flush in the opening of the 2 mm top panel on the same inner sheet", 0.4),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(1.8, "corner", 0.3),
        channel_slot_w=top(3.62, "slot", 0.2),
        channel_slot_l=top(67.1, "slot", 0.3),
        crossfader_slot_w=top(3.62, "slot", 0.2),
        crossfader_slot_l=top(55.9, "slot", 0.3),
    ),
    profile=dict(
        kind="flat plate with five slots and four screw holes",
        c="drw",
        src="M29",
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
        ("M29", "outline, slots, scales"),
        ("BF", "whole panel"),
        ("BX", "crossfader slot and scale"),
        ("AT", "from above, off"),
        ("SV33", "item 47"),
    ],
    build=[
        "Pull up the rounded outline, cut the four channel slots, the crossfader slot and four countersunk screw holes.",
        "Set it flush into the 166 x 122 opening of the top panel.",
    ],
    unknown=["thickness"],
)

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
        src="M29+M10+SV32",
        tol=0.8,
        base="underside of the floor, 3.1 mm above the desk",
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
        "Front wall: a hole at x 153.3, 75 mm above the case bottom (front view), for the screwdriver that sets the drag of the crossfader, closed by a black rubber cap.",
    ],
    refs=[
        ("M29", "side view, right end with its slots and screws"),
        ("M10", "width and height"),
        ("SV32", "item 4, floor and left end"),
    ],
    build=[
        "Bend the sheet: floor 316 x 352.6, walls 86 high, 1 mm thick, outer bends about 1.2 mm.",
        "Leave a 0.5 mm seam between the front wall and each end.",
        "Cut the slots, press the field in the floor.",
        "Texture: very fine orange-peel bump, roughness about 0.6.",
    ],
    unknown=[
        "no picture shows the floor of a DN-X1600: slots, pressed field and pegs are those of the sister unit DN-X1700, whose case has the same front view and the same end",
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
        base="underside, 88.1 mm above the desk",
        solids=[
            dict(
                xy=rr(-156.7, -175.0, 156.7, 175.0, 0),
                holes=[moved(rr(62.5 + STEP * i, 235, 71.5 + STEP * i, 310, 0.5), 160, CY) for i in range(4)]
                + [
                    moved(rr(99, 331.5, 162.5, 341.5, 0.5), 160, CY),
                    moved(rr(250, 125, 310, 199, 0.5), 160, CY),
                    moved(circle(25.5, 336.5, 14), 160, CY),
                ]
                + [
                    moved(rr(x0 - 1, y0 - 1, x1 + 1, y1 + 1, 0.5), 160, CY)
                    for x0, y0, x1, y1 in (bounds(drawn(T, b)) for _, b, _ in SLIDES)
                ],
                h=1.0,
                colour="#131214",
            )
        ]
        + [dict(box=[206, 176, 0.5], at=[r3(143 - 160), r3(264 - CY), -16], colour="#0c0c0d")]
        + [dict(box=[18, 12, 0.5], at=[r3(float(T[b].x) - 160), r3(214.4 - CY), -9], colour="#0c0c0d") for _, b, _ in SLIDES],
    ),
    material="steel sheet",
    colour="#131214",
    finish="dark, only seen as black at the bottom of the gaps round keys and in the slots",
    detail=[
        "The maker calls it the top chassis (exploded view 2, item 35). All circuit boards of the top hang on it.",
        "The thin dark plates 9 and 16 mm below (one large, four small) stand for the tops of the switches and fader units, so that no light comes up through the slots (depth est).",
        "Only its height matters for the look: it closes the openings 2 mm below the surface.",
    ],
    refs=[("SV33", "item 35, top chassis")],
    build=[
        "Flat dark sheet right under the top panel, open under the faders, the screen, the headphones jack and the slide switches."
    ],
    unknown=["its real openings: the exploded view shows them only small"],
)
rp = lambda q: moved(q, 160, 43.5, True)
LINE_X = [
    (192.88, 4, "PHONO"),
    (178.94, 4, "CD"),
    (164.93, 3, "PHONO"),
    (150.98, 3, "CD"),
    (136.80, 2, "PHONO"),
    (122.85, 2, "CD"),
    (108.59, 1, "CD2"),
    (94.64, 1, "CD1"),
]
ROW1, ROW2, DIGOUT, XLRS = (59.05, 45.10), (28.80, 14.85), (213.30, 45.25), [(156.28, 20.98), (132.25, 20.98)]
MIC1, DINP, USBA, USBB, INLET, POWER, GNDP = (
    (23.18, 48.16),
    (233.62, 18.47),
    (253.93, 12.83),
    (270.83, 14.05),
    (298.96, 27.95),
    (295.74, 55.62),
    (143.74, 76.60),
)
RCA = [(x, z) for x, _, _ in LINE_X for z in ROW1] + [DIGOUT] + [(x, z) for x in (191.24, 177.31) for z in ROW2]
JACKS = dict(
    booth_r=(108.50, 14.93),
    booth_l=(88.57, 14.93),
    send_r=(63.72, 14.93),
    send_l=(43.79, 14.93),
    return_r=(76.15, 45.17),
    return_l=(56.22, 45.17),
    mic2=(17.44, 17.83),
)
MINI = dict(fader2=(243.05, 60.16), fader1=(228.21, 60.16), fader4=(243.05, 45.05), fader3=(228.21, 45.05))
REAR_VENTS = [
    (x - w / 2, x + w / 2)
    for w, L in ((14.90, (91.55, 110.42, 129.29, 200.31, 219.18, 238.06, 256.93)), (10.93, (159.59, 173.49, 283.75, 297.65)))
    for x in L
]
hole_box = lambda c, w, h, r: rr(c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2, r)
rear_holes = (
    [circle(x, z, 10.8, 32) for x, z in RCA]
    + [circle(x, z, 7.4, 32) for x, z in MINI.values()]
    + [circle(x, z, 11.4, 32) for x, z in JACKS.values()]
    + [circle(*c, 22.1, 48) for c in XLRS]
    + [
        circle(*MIC1, 23.0, 48),
        circle(*DINP, 17.1, 40),
        circle(*GNDP, 5.4, 24),
        hole_box(USBB, 11.5, 10.1, 0.3),
        hole_box((253.93, 12.89), 13.42, 6.01, 0.5),
        hole_box(INLET, 21.0, 30.0, 0.5),
        hole_box(POWER, 26.0, 14.6, 0.5),
    ]
    + [rr(a, z - 1.24, b, z + 1.24, 1.239, 5) for a, b in REAR_VENTS for z in (76.96, 81.43)]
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
        vent_pitch_z=rear(4.47, "slot rows"),
        rca_hole=rear(10.8, "hole"),
        xlr_hole=rear(22.0, "hole"),
        jack_hole=est(11.4, "the washer hides it", 1.0),
    ),
    profile=dict(
        kind="flat panel with openings",
        c="drw",
        src="M10",
        tol=0.3,
        base="inner face, 2.42 mm behind the rear edge of the top panel",
        solids=[dict(xy=rp(rr(3, 1, 317, 86, 0.3)), holes=[rp(q) for q in rear_holes], h=0.8, colour="#0f0e0a")],
    ),
    material="metal sheet, painted",
    colour="#0f0e0a",
    finish="matt black, white print, white title bars with black letters",
    detail=[
        "Fixed with small screws round the edge and between the sockets.",
        "Two rows of flat slots with round ends along the upper edge.",
        "The bare cut edge of the case shows as a light line of about 1 mm round it.",
    ],
    refs=[("M10", "to scale, every socket and word"), ("SV32", "item 5")],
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
        kind="flat disc", c="drw", src="M29", tol=0.4, base="desk", rz=[[0, 0], [9.6, 0], [10, 0.3], [10, 3.1], [0, 3.1]]
    ),
    material="rubber or felt sheet, self-adhesive",
    colour="#4a4946",
    finish="matt grey, collects dust",
    maker_part="407010011004P",
    refs=[("M29", "side view, two of the four"), ("SV32", "item 7, four pieces"), ("SV34", "part number")],
    build=["Flat disc, edge slightly rounded, glued on the floor."],
    unknown=["stuck on by hand: they may sit some mm off the drawn place"],
)
P.part(
    "protector_rubber",
    "Protector rubber in the pressed field",
    "foot",
    dict(
        dia=drw(12.9, "M6", "seen under the front edge", 0.3),
        h=iso(
            5.05,
            "height of the ring; it stands 0.55 mm above the desk in the pressed field, the front view shows it 2.7 mm below the case",
            0.5,
        ),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="ring", c="drw", src="SV32", tol=0.8, base="its lower end, 0.55 mm above the desk", rz=ring(6.45, 3.0, 0, 5.05, 0.3)
    ),
    material="rubber",
    colour="#232222",
    finish="matt dark grey",
    maker_part="419010014006P",
    refs=[("SV32", "item 8, four pieces"), ("M6", "one of them under the front edge"), ("SV34", "part number")],
    build=["Ring of 12.9 mm with a 6 mm hole for the white peg, glued into the pressed field. Carries the mains transformer."],
    dims=dict(hole_dia=iso(6.0, "inner ellipse in the exploded view", 0.5)),
)
P.part(
    "peg",
    "White plastic peg through the floor",
    "other",
    dict(dia=sis(4.2, "width of the white tip", 0.4), h=sis(3.9, "from the pressed field to its tip, solved camera", 0.6)),
    look=dict(type="peg"),
    profile=dict(
        kind="round peg with a rounded tip",
        c="est",
        src="SV32",
        tol=0.8,
        base="its lower tip",
        rz=[[0, 0], [1.3, 0.1], [1.9, 0.6], [2.1, 1.4], [2.1, 3.9], [0, 3.9]],
    ),
    material="nylon",
    colour="#e4e4de",
    finish="matt white",
    detail=[
        "Nylon end of a screw that holds the mains transformer; it comes through the pressed field and ends about 1.8 mm above the desk, inside the rubber."
    ],
    refs=[("SV32", "light peg in the middle of each rubber")],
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
    profile=dict(kind="pan head with a cross", c="drw", src="M29", tol=0.2, base="wall", solids=SCREW(3.1, 1.87, 3.4, "#201f20")),
    material="steel, black",
    colour="#201f20",
    finish="black to dark nickel, semi-gloss, bright scratches in the cross",
    standard="screw_pan_phillips_iso7045",
    maker_part="S06 (3 x 5), S04 (4 x 6)",
    refs=[("SV36", "screw list"), ("M29", "side view")],
    build=["Turn the head profile, cut the cross."],
)
P.part(
    "screw_rear",
    "Rear panel screw, large",
    "screw",
    dict(dia=rear(6.3, "head", 0.2), h=side(1.83, "head height", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross=rear(3.4, "cross recess", 0.3), bare_ring_dia=sis(7.4, "ring of bare metal round the head", 0.4)),
    profile=dict(
        kind="pan head with a cross in a thin bright ring",
        c="drw",
        src="M10",
        tol=0.2,
        base="panel",
        solids=SCREW(3.15, 1.83, 3.4, "#201f20") + [dict(rz=ring(3.7, 3.0, -0.02, 0.04), colour="#8f8d88", metal=True)],
    ),
    material="steel, black",
    colour="#201f20",
    finish="black to dark nickel, semi-gloss, bright scratches in the cross",
    standard="screw_pan_phillips_iso7045",
    maker_part="S06 (3 x 5 black)",
    refs=[("M10", "places and size"), ("SV36", "screw list")],
    build=["As the case screw, 6.3 mm, with a thin bright ring under it."],
)
P.part(
    "screw_rear_small",
    "Rear panel screw, small",
    "screw",
    dict(dia=rear(5.5, "head", 0.2), h=est(1.6, "head of a 2.6 mm screw of the same kind", 0.3)),
    look=dict(type="screw"),
    dims=dict(cross=rear(3.2, "cross recess", 0.3)),
    profile=dict(
        kind="pan head with a cross", c="drw", src="M10", tol=0.3, base="panel", solids=SCREW(2.75, 1.6, 3.2, "#201f20")
    ),
    material="steel, black",
    colour="#201f20",
    finish="black, semi-gloss",
    maker_part="S05 (2.6 x 5 black)",
    refs=[("M10", "places and size"), ("SV36", "nine pieces")],
    build=["As the case screw, 5.5 mm."],
)
P.part(
    "screw_top",
    "Top panel screw, countersunk",
    "screw",
    dict(
        dia=est(5.2, "drawn head of the same screw in the sister unit (manual p.23)", 0.3),
        h=est(1.0, "flush head in a countersink", 0.4),
    ),
    look=dict(type="screw"),
    dims=dict(
        cross=est(2.6, "cross of a 2.6 mm screw", 0.4), countersink_dia=photo(6.4, "SP", "dark ring on the bare panel", 0.5)
    ),
    profile=dict(
        kind="flat head with a cross",
        c="drw",
        src="M29",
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
    refs=[("BE", "two at the right edge of the effect field"), ("SV36", "screw list")],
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
        src="M29",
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
    refs=[("M29", "four places"), ("SV36", "screw list")],
    build=["Flat head level with the fader panel."],
)
P.part(
    "rubber_cap",
    "Rubber cap over the crossfader torque hole",
    "other",
    dict(dia=drw(9.9, "M6", "cap in the front view", 0.3), h=side(3.0, "cap in the side view", 0.4)),
    look=dict(type="cap"),
    dims=dict(flat_dia=drw(4.0, "M6", "inner circle", 0.4)),
    profile=dict(
        kind="domed plug",
        c="drw",
        src="M6",
        tol=0.4,
        base="front wall",
        rz=[[0, 0], [4.95, 0], [4.95, 0.9], [4.6, 1.8], [3.7, 2.5], [2.6, 2.9], [2.0, 3.0], [0, 3.0]],
    ),
    material="rubber",
    colour="#151416",
    finish="matt black",
    maker_part="413510014003P",
    refs=[("M6", "front view"), ("SV33", "CAP")],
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
        src="M29",
        tol=0.4,
        base="end wall",
        rz=[[0, 0], [4.8, 0], [4.8, 0.6], [4.2, 1.0], [0, 1.0]],
    ),
    material="nylon",
    colour="#e4e4de",
    finish="white, bright on the black wall",
    refs=[("M29", "side view, right end"), ("SV32", "item 14, PWB support")],
    build=["Flat disc on the right end."],
    unknown=["height"],
)
for i, name, colour, metal, refs in (
    ("locating_pin_front", "Locating pin in an oval hole, front wall", "#29282b", False, [("M6", "front view, two pieces")]),
):
    P.part(
        i,
        name,
        "other",
        dict(
            w=drw(3.1, "M6", "oval hole", 0.3),
            hgt=drw(4.1, "M6", "oval hole", 0.3),
            h=est(0.3, "a pressed dowel that ends just above the sheet", 0.3),
        ),
        look=dict(type="mark"),
        dims=dict(pin_dia=sis(2.6, "round pin in the hole", 0.4)),
        profile=dict(
            kind="dark oval hole with a round pin in it",
            c="drw",
            src="M6",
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
    dict(w=side(2.0, "lanced slot", 0.3), hgt=sis(3.6, "length of the slot", 0.5), h=est(0.05, "dark opening", 0.05)),
    look=dict(type="mark"),
    profile=dict(kind="flat mark", c="drw", src="M29", tol=0.4, base="wall", xy=rr(-1, -1.8, 1, 1.8, 0.3)),
    material="opening",
    colour="#050505",
    finish="dark opening",
    refs=[("M29", "right end"), ("SV32", "floor and left end")],
    build=["Small dark slot in the sheet."],
)
P.part(
    "tab",
    "Bare metal tab of the inner frame",
    "other",
    dict(w=sis(1.9, "tab", 0.4), hgt=sis(3.6, "tab", 0.5), h=est(0.5, "bent sheet lying on the floor", 0.3)),
    look=dict(type="mark"),
    profile=dict(kind="flat tab", c="est", src="SV32", tol=0.5, base="floor", xy=rr(-0.95, -1.8, 0.95, 1.8, 0.4)),
    material="zinc plated steel",
    colour="#c9cac6",
    finish="bare light metal",
    refs=[("SV32", "floor")],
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
    refs=[("SV32", "item 9, SHEET, one piece"), ("SV34", "item 9")],
    build=["Thin dark disc on the floor."],
    unknown=["colour of a clean piece", "thickness"],
)
P.part(
    "floor_stud",
    "Pressed-in stud, seen from below",
    "other",
    dict(dia=sis(3.6, "round mark", 0.6), h=est(0.1, "flush with the floor", 0.1)),
    look=dict(type="mark"),
    profile=dict(
        kind="flat round mark with a dent",
        c="est",
        src="SV32",
        tol=0.6,
        base="floor",
        rz=[[0, 0], [1.8, 0], [1.8, 0.08], [1.5, 0.12], [0.6, 0.02], [0, 0.02]],
    ),
    material="steel, painted over",
    colour="#55545a",
    finish="as the floor, edge a little brighter",
    detail=["Heads of the board stand-offs that are pressed into the floor."],
    refs=[("SV32", "nine of the stand-offs inside, at the same places")],
    build=["Small round mark in the floor."],
)

P.part(
    "clear_button",
    "Clear plastic button at a rear upper corner",
    "other",
    dict(
        dia=rear(4.0, "round spot in the rear view", 0.4),
        h=photo(1.0, "B2", "low rounded head beside the screw head of 1.8 mm", 0.6),
    ),
    look=dict(type="cap"),
    profile=dict(
        kind="low clear dome",
        c="photo",
        src="B2",
        tol=0.5,
        base="outer face of the rear panel",
        rz=[[0, 0], [2.0, 0], [2.0, 0.5], [1.6, 0.85], [0.8, 1.0], [0, 1.0]],
    ),
    material="clear nylon",
    colour="#d9dadb",
    finish="clear to milky, a white glint from behind",
    refs=[("M10", "rear view, two places")],
    build=["Low clear dome under each upper corner screw."],
    unknown=["what it holds: most likely the head of a plastic rivet"],
)
P.part(
    "lance_slot",
    "Flat slot in the right end",
    "other",
    dict(w=side(6.2, "slot", 0.2), hgt=side(2.04, "slot", 0.2), h=est(0.05, "dark opening", 0.05)),
    look=dict(type="mark"),
    profile=dict(kind="flat mark", c="drw", src="M29", tol=0.3, base="wall", xy=rr(-3.1, -1.02, 3.1, 1.02, 0.3)),
    material="opening",
    colour="#050505",
    finish="dark opening",
    refs=[("M29", "side view, two places"), ("BP", "between two screws, twice")],
    build=["Small dark slot in the sheet."],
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
        src="M29",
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
    refs=[("M29", "seen from above and from the side, to scale"), ("SV33", "item KNOB L")],
    build=[
        "Turn the body.",
        "Cut twelve round grooves along the side.",
        "Add the thin skirt.",
        "Add the white rib over the rear groove, 0.6 mm higher than the top.",
    ],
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
        src="M29",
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
    refs=[("M29", "seen from above and from the side, to scale"), ("SV33", "item KNOB M")],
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
        src="M29",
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
    refs=[("M29", "seen from above and from the side"), ("SV33", "item KNOB S")],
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
        src="M29",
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
        steps="six positions 30 degrees apart: LN1 -60, LN2 -30, LN3 0, LN4 +30, USB 1/2 to 7/8 +60, USB P1 to P4 +90 degrees",
        range_deg=top(150, "first to last printed mark round the knob", 2),
    ),
    refs=[("M29", "seen from above and from the side"), ("SV33", "item KNOB SEL")],
    build=["Turn the foot.", "Keep only what lies in the bar outline.", "Lay a white stadium 1.15 x 3.24 mm into the top."],
)
P.part(
    "knob_jog",
    "Encoder knob without pointer: EFX SELECT and PARAM 1 to 4 (KNOB JOG)",
    "encoder",
    dict(dia=real(14.0, "knob"), h=side(9.0, "top")),
    look=dict(type="encoder", style="rubber no_pointer", cap_color=BLACK_L),
    dims=dict(
        top_dia=side(12.6, "flat top"),
        dish_dia=real(9.99, "circle on the top"),
        dish_depth=est(1.5, "shadow in the dish on the photos", 0.6),
        flute_w=top(1.51, "groove"),
        flute_pitch_deg=top(30, "groove", 1),
    ),
    profile=dict(
        kind="turned body with 12 grooves and a dished top",
        c="drw",
        src="M29",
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
    detail=[
        "No pointer. The top is hollow for a finger tip. EFX SELECT: turn it to choose an effect, push it to enter. The four PARAM knobs have no light ring; their shaft opening is 10.7 mm wide under the knob."
    ],
    motion=dict(
        kind="rotate and press", axis="z", range_deg="endless", travel_mm=est(0.5, "push switch of a small encoder", 0.3)
    ),
    maker_part="412510037102P",
    refs=[("M29", "seen from above and from the side"), ("SV33", "item KNOB JOG")],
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
        [("M29", "seen from above and from the side"), ("SV33", "item LENS RING VOL")],
        "red while the unit is on: round MASTER LEVEL and DRY/WET",
    ),
    (
        "ring_jog",
        "Light ring round the EFX SELECT knob (LENS RING JOG)",
        18.0,
        [[4.5, -1.5], [9.0, -1.5], [9.0, 0.05], [7.7, 0.6], [4.5, 0.6], [4.5, -1.5]],
        "424510016108P",
        [("M29", "seen from above and from the side"), ("SV33", "item LENS RING JOG")],
        "red while the unit is on",
    ),
):
    x, y = dict(ring_vol=(280, 19), ring_jog=(280, 267.5))[i]
    P.part(
        i,
        name,
        "lens",
        dict(
            dia=C(x, y, dia, tol=0.3).w if i == "ring_vol" else real(18.0, "ring"),
            h=side(max(q[1] for q in rz), "height above the panel"),
        ),
        look=dict(type="lamp", style="ring"),
        dims=dict(
            opening_dia=top(dia + 0.2, "opening in the panel", 0.3), flat_dia=side(2 * rz[3][0], "upper edge of the slope")
        ),
        profile=dict(kind="turned ring with a hole for the shaft", c="drw", src="M29", tol=0.25, base="top face", rz=rz),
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
            src=src or "M29",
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
side_h = photo(1.4, "BE", "zoom sweep in the solved picture of the effect field; the side view draws 2.2", 0.5)
RED_LIGHT = "#ff4a26"
key_part(
    "key_white",
    "Square key, white (BUTTON)",
    *sq(SQUARE["func1"][1]),
    side_h,
    KEY_WHITE,
    [("M29", "plan and side view"), ("SV33", "item BUTTON")],
    dict(colour=RED_LIGHT, where="the whole key glows", when="on: orange-red; the MIDI keys glow blue"),
    opening=hole_of(SQUARE["func1"][0]),
)
shop("key_white", "button")
key_part(
    "key_line",
    "Square key CD/PHONO, black (BUTTON SEL)",
    *sq(LINE_KEY[0][2]),
    photo(0.7, "BI", "its top stands a little above the panel, the sunk frame lies below", 0.6),
    KEY_BLACK,
    [("M29", "plan"), ("SV33", "item BUTTON SEL")],
    opening=hole_of(LINE_KEY[0][1]),
    style="black",
    detail=["Stands in a frame of 14 x 14 mm that is pressed into the panel."],
)
key_part(
    "key_cue",
    "CUE key of a channel (BUTTON CUE)",
    *sq(CUE_KEY[0][1]),
    side_h,
    "#e0dfe5",
    [("M29", "plan and side view"), ("SV33", "item BUTTON CUE")],
    dict(colour=RED_LIGHT, where="the whole key glows, the word stays dark", when="the channel is in the headphones"),
    opening=hole_of(CUE_KEY[0][0]),
    detail=["The word CUE is printed on it in black."],
)
shop("key_cue", "button_cue")


def two_steps(outline, k, colour, z0, z1, z2):
    """a key from its drawn outline: upright wall to z1, then a slightly smaller layer to z2"""
    s = X17[k]
    q = moved(drawn(X17, k), s.x, s.y)
    small = [[r3(x * (float(s.w) - 0.8) / float(s.w)), r3(y * (float(s.h) - 0.8) / float(s.h))] for x, y in q]
    return [dict(xy=q, h=r3(z1 - z0), at=[0, 0, z0], colour=colour), dict(xy=small, h=r3(z2 - z1), at=[0, 0, z1], colour=colour)]


BEAT_H = est(1.6, "same rubber sheet as TAP, TIME and ON/OFF; the side view draws 2.35", 0.6)
for i, k, o, word in (("key_beat_left", "C152", "C41", "left"), ("key_beat_right", "C151", "C150", "right")):
    tri = moved(drawn(X17, "F8218" if word == "left" else "F8219", 0.01), X17[k].x, X17[k].y)
    key_part(
        i,
        f"BEAT key, {word}, black",
        real(X17[k].w, "key"),
        real(X17[k].h, "key"),
        BEAT_H,
        KEY_BLACK,
        [("M29", "plan and side view"), ("SV33", "part of the rubber key sheet")],
        opening=(real(X17[o].w, "opening"), real(X17[o].h, "opening")),
        number="411510082000P (one rubber sheet: BEAT, TAP, TIME, ON/OFF)",
        style="black",
        solids=two_steps(None, k, KEY_BLACK, -1.9, 1.2, 1.6) + [dict(xy=tri, h=0.03, at=[0, 0, 1.6], colour=INK)],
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
            kind="turned key with a soft edge",
            c="drw",
            src="M29",
            tol=0.25,
            base="top face",
            solids=[dict(rz=[[a, z if z < 0 else r3(z * float(h) / rz[-1][1])] for a, z in rz], colour=colour)],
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
    real(12.17, "key"),
    photo(2.0, "BE", "zoom sweep in the solved picture of the effect field; the side view draws 2.78", 0.5),
    real(14.0, "opening"),
    TAP_OFF,
    [[0, -1.9], [6.45, -1.9], [6.45, 0.8], [6.0, 2.37], [5.4, 2.66], [0, 2.78]],
    [("M29", "plan and side view"), ("SV33", "part of the rubber key sheet")],
    dict(colour="#7dff9a", where="the key flashes with the beat", when="green"),
    SHEET_NO,
    ["The word TAP is printed on it in black."],
    foot_dia=side(12.9, "foot in the side view"),
)
SMALL_RZ = [[0, -1.9], [3.93, -1.9], [3.93, 1.3], [3.65, 1.95], [2.9, 2.2], [1.5, 2.32], [0, 2.35]]
round_key(
    "key_time",
    "TIME key, small, round, black",
    real(7.87, "key"),
    photo(1.6, "BE", "zoom sweep in the solved picture of the effect field; the side view draws 2.35", 0.5),
    real(9.0, "opening"),
    KEY_BLACK,
    SMALL_RZ,
    [("M29", "plan and side view"), ("SV33", "part of the rubber key sheet")],
    None,
    SHEET_NO,
    ["No light."],
)
round_key(
    "key_param_on",
    "ON/OFF key of the parameter, small, round",
    real(7.87, "key"),
    photo(1.6, "BE", "zoom sweep in the solved picture of the effect field; the side view draws 2.35", 0.5),
    real(9.0, "opening"),
    ROUND_OFF,
    SMALL_RZ,
    [("M29", "plan and side view"), ("SV33", "part of the rubber key sheet")],
    dict(colour="#58e06a", where="the key glows", when="green when the parameter is on"),
    SHEET_NO,
)
round_key(
    "key_onoff",
    "Large round key, effect ON/OFF (BUTTON ON OFF)",
    real(14.84, "key"),
    photo(1.4, "BE", "zoom sweep in the solved picture of the effect field; the side view draws 2.35", 0.5),
    real(16.6, "opening"),
    "#f2f0ec",
    [[0, -1.9], [7.53, -1.9], [7.53, 0.6], [7.1, 1.8], [6.4, 2.2], [4, 2.33], [0, 2.35]],
    [("M29", "plan and side view"), ("SV33", "item BUTTON ON OFF")],
    dict(colour="#7dff9a", where="the whole key glows brightly", when="green when the effect is on"),
    "411510077008P",
    foot_dia=side(15.06, "foot in the side view"),
)
ST = T[SLIDES[0][2]]
P.part(
    "slide_knob",
    "Slide switch knob, A-THRU-B",
    "switch",
    dict(w=top(ST.w, "knob"), d=top(ST.h, "knob"), h=est(3.6, "from the switch up to just below the panel", 0.8)),
    look=dict(type="switch", style="slide", cap_color="#1b1b1d"),
    dims=dict(
        opening_w=hole_of(SLIDES[0][1])[0],
        opening_d=hole_of(SLIDES[0][1])[1],
        line_w=top(1.0, "white line"),
        line_l=top(4.5, "white line"),
        step=sis(3.2, "from THRU to A or B", 0.4),
        below_panel=sis(0.4, "its top lies a little below the panel", 0.5),
    ),
    profile=dict(
        kind="small block with a white line in a groove",
        c="drw",
        src="M29",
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
    motion=dict(kind="slide", axis="x", steps="A, THRU, B", travel_mm=sis(6.4, "A to B", 0.8)),
    maker_part="412510033001P",
    refs=[("M29", "plan"), ("SV33", "item KNOB SLIDE")],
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
        src="M29",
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
        when="CD green, PHONO orange-red, USB ASSIGN lights blue, SIG/PK green, orange and red",
    ),
    refs=[("M29", "every place"), ("SV33", "item LENS LED")],
    build=["Small dome in a 3 mm hole. Give each place its own light colour (dossier.json, light)."],
)

METER_LENS = ["Smooth smoky bar. At every step a fine bright groove runs across it, the steps touch each other."]
RAMP = ["#e6535d"] + ["#ef9445"] * 6 + ["#a9b92f"] * 9
for i, name, x, y, w, d, pitch, box_, where in (
    (
        "meter_channel",
        "Channel meter (INDICATOR CH)",
        METER_X[0],
        120.49,
        2.81,
        83.76,
        5.293,
        CH_METER[0],
        "beside the tone knobs",
    ),
    ("meter_master", "Master meter bar", 225.0, 72.06, 2.81, 84.33, 5.291, MASTER_METER[0], "two bars at the rear"),
):
    b = bounds(box_)
    P.part(
        i,
        name,
        "lens",
        dict(w=top(w, "light bar"), d=top(d, "light bar"), h=est(0.1, "almost flush with the panel", 0.3)),
        look=dict(type="led_meter", style="window", off_color="#3b3b3b"),
        dims=dict(
            opening_w=top(b[2] - b[0], "opening"),
            opening_d=top(b[3] - b[1], "opening"),
            segments=16,
            segment_pitch=top(pitch, "scale beside the bar", 0.05),
            leds_below_window_top=est(0.4, "lit from below", 0.3),
        ),
        profile=dict(
            kind="flat bar",
            c="drw",
            src="M29",
            tol=0.3,
            base="top face",
            solids=[dict(box=[w, d, 1.5], at=[0, 0, -1.4], colour="#3b3b3b", alpha=0.55)],
        ),
        material="translucent plastic, smoky",
        colour="#3b3b3b",
        finish="satin, dark grey when it is off",
        light=dict(
            colour=", ".join(dict.fromkeys(RAMP)),
            where="16 steps",
            when="yellow-green to -1 dB, orange from 0 to +10 dB, red at the peak",
        ),
        refs=[("M29", "windows and scale"), ("M8", "the same, larger")],
        detail=METER_LENS + [where],
        build=[
            "Narrow dark bar, almost level with the panel, with a thin black gap all round.",
            f"16 light cells below it, {pitch} mm apart, the one nearest the rear is red.",
            "Cut a shallow groove across the bar at every step and give it a brighter glow.",
        ],
        unknown=["exact height against the panel"],
    )
LX, LY = 279.9, 162.0
P.part(
    "screen_window",
    "Screen window",
    "lens",
    dict(
        w=top(57.92, "opening less a small gap"), d=top(72.21, "opening less a small gap"), h=est(1.5, "usual acrylic sheet", 0.4)
    ),
    look=dict(type="display", style="lcd", screen=dict(w=42.96, d=62.88)),
    dims=dict(
        opening_w=top(58.22, "opening"),
        opening_d=top(72.51, "opening"),
        corner_r=top(1.5, "corner", 0.4),
        picture_w=top(42.96, "field of the letters and signs", 0.5),
        picture_d=top(62.88, "field of the letters and signs", 0.5),
        below_panel=photo(0.5, "BK", "the panel edge throws a thin shadow on it", 0.4),
    ),
    profile=dict(
        kind="flat smoky pane",
        c="drw",
        src="M29",
        tol=0.3,
        base="2 mm below the top face",
        solids=[dict(xy=rr(-28.96, -36.1, 28.96, 36.1, 1.4), h=1.5, colour="#170c0d", alpha=0.6)],
    ),
    material="tinted acrylic",
    colour="#170c0d",
    finish="gloss, dark brown-red when it is off, mirrors the room",
    refs=[
        ("M29", "opening"),
        ("M10", "display with every sign named"),
        ("BD", "lit, close up"),
        ("BK", "edge, off"),
        ("AT", "off: brown-red glow"),
        ("TP", "lit"),
    ],
    build=["Gloss smoky pane, 0.5 mm below the panel, let the light of the display shine through."],
    unknown=["thickness"],
)
P.part(
    "display_tube",
    "Fluorescent display behind the window",
    "display",
    dict(
        w=est(54.0, "fills the window, its edge is hidden by the dark pane", 4),
        d=est(70.0, "fills the window, its edge is hidden by the dark pane", 4),
        h=est(3.0, "only its glass front counts for the look", 1.5),
    ),
    look=dict(type="display", style="lcd"),
    dims=dict(
        picture_w=top(42.96, "field of the letters and signs", 0.5), picture_d=top(62.88, "field of the letters and signs", 0.5)
    ),
    profile=dict(
        kind="flat glass module with the picture field on top",
        c="est",
        src="M10",
        tol=2.0,
        base="its underside",
        solids=[
            dict(box=[54.0, 70.0, 2.9], colour="#0d0b0b"),
            dict(box=[42.96, 62.88, 0.1], at=[0, -0.25, 2.9], colour="#1c1213"),
        ],
    ),
    material="glass (vacuum fluorescent display)",
    colour="#1c1213",
    finish="dark, letters pale blue-white, signs red and orange when it is on",
    light=dict(
        colour="#dff3ff",
        where="dot letters and digits; signs red #ff3a2a and orange #ff9a2a",
        when="effect name, BPM, beat and time; see pictures BD and TP and manual p.10",
    ),
    refs=[("M10", "all signs with their names"), ("BD", "lit, close up"), ("TP", "lit"), ("AL", "lit"), ("D1", "FL display")],
    build=[
        "Dark module 0 to 0.1 mm under the window.",
        "For a lit view draw the page after BD as an emissive picture: rows top to bottom are EXT, USB B, MIDI; the effect name; AUTO; the BPM in big digits; Bt and beat; the beat bar in red; the time; MIDI PAGE in orange.",
    ],
    unknown=["outer size and thickness of the module"],
)

CAP_SIDE = [[-4.15, 1.6], [-2.9, 16.1], [-2.6, 16.5], [-2.2, 16.6], [2.2, 16.6], [2.6, 16.5], [2.9, 16.1], [4.15, 1.6]]


def fader_cap(id, name, wide, deep, number_key, refs, across):
    w = float(wide)
    front = [[-w / 2, 1.6], [-w / 2 + 0.25, 8], [-w / 2 + 0.7, 14.8], [-w / 2 + 1.3, 16.1], [-w / 2 + 2.2, 16.6]]
    front = [[r3(x), z] for x, z in front] + [[r3(-x), z] for x, z in reversed(front)]
    line = [[r3(x * (w - 0.4) / w), r3(2.1 + (z - 1.6) * 14.3 / 15.0)] for x, z in front]
    groove = lambda e, z0, z1: [[-0.6 - e, z0], [-0.7 - e, z1], [0.7 + e, z1], [0.6 + e, z0]]
    cs = "SX" if across else "SC"
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=wide, d=deep, h=side(16.6, "top of the cap"), color="#1c1b1d", finish="satin", line=True, line_color="#f3f2ee"
            )
        ),
        look=dict(type="crossfader" if across else "channel_fader"),
        dims=dict(
            starts_above_panel=side(1.6, "lower edge of the cap"),
            top_w=side(w - 1.85, "upper edge"),
            top_d=side(5.8, "upper edge"),
            line_w_top=photo(
                1.4,
                cs,
                "white strip at the upper edge, as a share of the cap depth there; both loose caps give 1.32 and 1.42",
                0.2,
            ),
            line_w_bottom=photo(1.2, cs, "white strip at the lower edge, as a share of the cap depth 8.3; 1.17 to 1.2", 0.2),
            line_below_top=photo(0.2, cs, "the strip lies almost level with the plates", 0.2),
            line_ends_above_cap_edge=photo(0.5, cs, "lower end of the strip above the lower edge of the plates", 0.3),
            line_run_down=photo(14.3, cs, "from the top down both ends, nearly to the lower edge", 0.4),
            stem_w=side(5.0, "metal stem"),
            stem_t=est(1.2, "sheet metal lever of this fader kind", 0.4),
            slot_w=top(3.62, "slot"),
        ),
        profile=dict(
            kind="two leaning black plates with a white strip between them",
            c="drw",
            src="M29",
            tol=0.3,
            base="top face",
            solids=[
                dict(pts=front, d=8.3, within=dict(pts=CAP_SIDE, d=24, turn=90), colour="#1c1b1d"),
                dict(pts=groove(0, 0, 17), d=24, turn=90, cut=True, colour="#1c1b1d"),
                dict(pts=line, d=4, within=dict(pts=groove(0.01, 0, 17), d=24, turn=90), colour="#f3f2ee"),
                dict(box=[1.2, 5.0, 5.2], at=[0, 0, -3.0], colour="#b9b8b4", metal=True),
            ],
        ),
        material="plastic",
        colour="#1c1b1d",
        finish="satin black with a very fine grain, white strip smooth",
        detail=[
            "Both long sides lean inwards, the ends are a little arched.",
            "A clear white strip, 1.4 mm wide on top and 1.2 mm at the lower edge, runs over the whole top and down both short sides to 0.5 mm above the lower edge.",
        ],
        refs=refs,
        motion=dict(kind="slide", axis="x" if across else "y", travel_mm=pub(45 if across else 60, "M29", "travel")),
        mount="pushed on the lever of the fader",
        build=[
            "Pull up the front outline and keep what also lies in the side outline.",
            "Cut a slot through the middle, 1.2 mm wide at the lower edge and 1.4 mm on top, and put a white strip in that fills it, 0.2 mm below the plates.",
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
    [("M29", "plan and side view"), ("SV33", "item CH KNOB")],
    False,
)
shop("cap_channel", "cap_ch")
fader_cap(
    "cap_cross",
    "Crossfader cap",
    top(21.85, "cap", 0.2),
    top(8.3, "cap: both plates and the strip", 0.2),
    "cap_x",
    [("M29", "plan and side view"), ("SV33", "item KNOB FADER")],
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
        src="M29",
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
    refs=[("M29", "four circles")],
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
        dict(
            dia=side(8.3, "barrel in the side view; the rear view shows only its front ring of 7.3 mm", 0.2),
            protrude=proud(5.4, "barrel in the side view"),
        ),
        look=dict(type="socket", style=id if id in ("rca_white", "rca_red") else "rca", cap_color=insert),
        dims=dict(
            barrel_inner_dia=rear(7.0, "circle", 0.2),
            base_ring_dia=rear(10.2, "circle", 0.2),
            panel_hole_dia=rear(10.8, "circle", 0.2),
            hole_dia=rear(3.5, "circle", 0.2),
            chamfer=side(0.5, "front edge of the barrel", 0.1),
            insert_below_front=sis(0.4, "the insert lies a little inside the rim", 0.3),
        ),
        profile=dict(
            kind="polished barrel with a coloured insert, in a base ring",
            c="drw",
            src="M10",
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


black_base = [dict(rz=ring(5.1, 4.55, -1, 0.25), colour="#141414"), dict(rz=ring(4.55, 4.15, -1, 0.4), colour=NICKEL, metal=True)]
line_note = [
    "The upper row is the left channel with a white insert, the lower row the right channel with a red insert.",
    "Nickel plated barrel that mirrors the black panel; at its foot a thin bright ring on a black base.",
]
rca(
    "rca_white",
    "RCA socket, white insert (left)",
    "#e0d8c4",
    NICKEL,
    black_base,
    [("M10", "eight LINE sockets, REC OUT, MASTER OUT")],
    "00D2048540012 (one block of 4)",
    line_note,
    "nickel",
)
rca(
    "rca_red",
    "RCA socket, red insert (right)",
    "#b92e24",
    NICKEL,
    black_base,
    [("M10", "eight LINE sockets, REC OUT, MASTER OUT")],
    "00D2048540012 (one block of 4)",
    line_note,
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
    [("M10", "one socket")],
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
        src="M29",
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
        "Six pieces come with the unit, one on every PHONO socket (LINE 2 to 4); it mutes the open input. The published depth of 369 mm is measured without them.",
        "Pull it off to connect a turntable. That is why it is marked as not shown: the sockets under it stay usable.",
    ],
    refs=[("M29", "side view"), ("SV36", "SHORT PIN, eight pieces on the sister unit")],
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
        src="M10",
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
    refs=[("M10", "four jacks")],
    build=["Turn the collar with its funnel, dark hole."],
)
JACK_OUT = 7.5
P.part(
    "jack_rear",
    "6.3 mm jack with nut and washer",
    "socket",
    dict(
        dia=photo(16.6, "BR", "washer in the solved picture, seven times; the rear view draws it 15.3", 0.5),
        protrude=photo(JACK_OUT, "BR", "front ring in the solved picture; the side view of the sister unit has 7.05", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_across_flats=rear(13.1, "hexagon", 0.2),
        nut_corners=rear(15.12, "hexagon", 0.2),
        nut_top=side(2.87, "nut in the side view", 0.4),
        washer_h=est(0.5, "thin washer under the nut", 0.2),
        tube_dia=rear(10.48, "circle", 0.2),
        front_ring_dia=rear(9.2, "bright ring in the end of the tube", 0.6),
        opening_front=rear(7.64, "circle", 0.2),
        hole_dia=rear(6.99, "circle", 0.2),
    ),
    profile=dict(
        kind="washer, hexagon nut and a smooth tube with a bright ring in its end",
        c="drw",
        src="M10",
        tol=0.4,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[4.6, -6], [5.24, -6], [5.24, JACK_OUT - 0.5], [4.9, JACK_OUT - 0.1], [4.6, JACK_OUT - 0.1], [4.6, -6]],
                colour="#35353a",
            ),
            dict(
                rz=[
                    [3.5, -6],
                    [4.6, -6],
                    [4.6, JACK_OUT],
                    [4.3, JACK_OUT],
                    [3.82, JACK_OUT - 0.4],
                    [3.5, JACK_OUT - 0.9],
                    [3.5, -6],
                ],
                colour="#c9c5bb",
                metal=True,
            ),
            dict(rz=ring(8.3, 5.24, 0, 0.5), colour="#a8a396", metal=True),
            dict(xy=hexagon(13.1), holes=[circle(0, 0, 10.48, 32)], h=2.12, at=[0, 0, 0.5], colour="#bdb9ad", metal=True),
            dict(xy=hexagon(12.6), holes=[circle(0, 0, 10.48, 32)], h=0.25, at=[0, 0, 2.62], colour="#bdb9ad", metal=True),
            dict(cyl=[7.2, 0.4], at=[0, 0, -6.2], colour="#050505"),
        ],
    ),
    material="metal, nickel plated; black outer skin on the tube",
    colour="#bdb9ad",
    finish="nut and washer bright nickel, upper face of the nut rough; tube dark and glossy, its front ring polished",
    standard="6.35 mm jack",
    detail=[
        "Seven pieces: BOOTH OUT L and R, EFX SEND L and R, EFX RETURN L/MONO and R, MIC 2.",
        "Every nut stands at another angle.",
        "Not the jack of the sister unit DN-X1700: nut and tube are 9 percent wider in the rear view, the washer is wider too, and the tube is dark and smooth.",
    ],
    refs=[("M10", "seven jacks, every circle"), ("BN", "BOOTH OUT and EFX RETURN")],
    build=[
        "Washer 16.6 mm, hexagon nut 13.1 mm across flats, tube 10.5 mm.",
        "Dark skin round the tube, bright ring in its end, dark hole.",
        "Turn each nut to its own angle (assembly.json).",
    ],
    unknown=["thickness of the washer"],
)
# MIC1 XLR
XLR_HOLES = [(4.0, 0), (0, 4.28), (0, -4.28)]
P.part(
    "xlr_in",
    "XLR socket MIC 1, female",
    "socket",
    dict(
        dia=rear(23.2, "outer ring 23.0 x 23.3", 0.3),
        protrude=photo(1.2, "BR", "front edge of the ring in the solved picture: close to the panel", 0.8),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        front_dia=rear(21.4, "circle", 0.2),
        groove_dia=rear(20.56, "circle", 0.2),
        insert_dia=rear(17.12, "circle", 0.2),
        insert_flat_dia=rear(14.99, "circle: flat top of the insert", 0.2),
        pin_hole_dia=rear(2.76, "three openings", 0.2),
        pin_hole_chamfer_dia=rear(3.22, "three openings", 0.2),
        tab_w=rear(4.8, "metal tab", 0.2),
        tab_h=rear(10.7, "metal tab", 0.2),
        tab_out=photo(5.0, "BR", "its middle in the solved picture lies 5.7 mm out", 1.0),
    ),
    profile=dict(
        kind="round black ring, ring groove, insert with three holes, metal release tab at its left",
        c="drw",
        src="M10",
        tol=0.4,
        base="outer face of the rear panel",
        solids=[
            dict(
                rz=[[10.28, -1], [11.6, -1], [11.6, 0.6], [10.7, 1.2], [10.4, 1.2], [10.28, 1.0], [10.28, -1]], colour="#1b1b1c"
            ),
            dict(rz=[[0, -10], [10.4, -10], [10.4, -9.4], [0, -9.4]], colour="#060606"),
            dict(rz=ring(10.4, 10.28, -9.5, -0.9), colour="#0a0a0a"),
            dict(rz=[[0, -9.4], [8.56, -9.4], [8.56, 0.2], [8.3, 0.7], [7.5, 1.0], [0, 1.0]], colour="#232324"),
        ]
        + [dict(cyl=[2.76, 9.0], at=[x, y, -7.5], cut=True, colour="#0a0a0a") for x, y in XLR_HOLES]
        + [dict(rz=ring(1.36, 0.8, -7.4, -0.8), at=[x, y, 0], colour=GOLD, metal=True) for x, y in XLR_HOLES]
        + [
            dict(box=[1.4, 1.6, 12.0], at=[6.9, -6.9, -12.0], turn=45, colour="#1b1b1c"),
            dict(box=[2.6, 3.4, 0.5], at=[-10.9, 0, 3.4], colour="#c8c4b8", metal=True),
            dict(inset=[[0, 3.6], [0, 4.6], [0.5, 5.0]], w=4.8, d=10.7, r=1.9, at=[-13.95, 0, 0], colour="#c8c4b8", metal=True),
        ],
    ),
    material="black plastic, nickel plated tab",
    colour="#1b1b1c",
    finish="ring satin, insert fine-grained matt, tab polished nickel",
    standard="XLR 3-pole female, 1 GND, 2 HOT, 3 COLD",
    detail=[
        "Three round holes with gold contacts: right, above and below the middle.",
        "The tab carries the raised word PUSH and the socket maker's sign, the insert the maker's name: leave names and signs blank.",
    ],
    refs=[("M10", "outline, every circle"), ("B2", "close-up"), ("BR", "from behind"), ("AR", "from behind")],
    build=[
        "Turn the outer ring.",
        "Set the 17.1 mm insert into it with a ring groove of 1.7 mm round it.",
        "Three holes of 2.8 mm with gold sleeves inside.",
        "Add the metal tab at the left edge as seen from behind.",
    ],
    unknown=["depth of the ring groove", "how far ring and tab stand out: no side view shows this socket"],
)
XLR_PINS = [(4.0, 0), (-4.0, 0), (0, 4.0)]
P.part(
    "xlr_out",
    "XLR socket MASTER OUT, male",
    "socket",
    dict(dia=rear(22.0, "ring", 0.2), protrude=proud(0.2, "ring in the side view")),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=sis(16.4, "dark opening; the drawing has a second circle of 19.3 for the step inside", 0.4),
        pin_dia=rear(2.0, "pins", 0.2),
        pin_circle_r=rear(4.0, "pins", 0.1),
        bore_depth=est(12.0, "usual depth of this socket", 2),
        key_w=sis(1.6, "key notch at the upper right", 0.5),
    ),
    profile=dict(
        kind="flat black ring with a deep bore and three pins",
        c="drw",
        src="M10",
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
    refs=[("M10", "both")],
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
    dict(dia=rear(17.0, "ring", 0.2), protrude=sis(0.3, "the bright ring lies level with the panel, solved cameras", 0.6)),
    look=dict(type="socket", style="din"),
    dims=dict(
        inner_dia=rear(13.9, "circle", 0.2),
        insert_dia=rear(11.8, "insert", 0.2),
        pin_circle_r=rear(3.5, "openings", 0.2),
        opening_w=est(1.6, "drawn as slots with a round middle", 0.4),
        insert_front=sis(0.0, "level with the panel: read as +1.7 and as -1.2 mm on two units", 1.5),
    ),
    profile=dict(
        kind="thin bright ring, black sleeve, round insert with five openings",
        c="drw",
        src="M10",
        tol=0.4,
        base="outer face of the rear panel",
        solids=[
            dict(
                xy=wallpts("C85", 233.62, 18.47),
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
    refs=[("M10", "outline")],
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
        front_below_panel=sis(0.4, "solved camera: the bright front lies just inside the hole", 0.4),
        depth=est(9.0, "usual depth of a USB B socket", 1),
    ),
    profile=dict(
        kind="bright metal shell with a keyed opening and a tongue",
        c="drw",
        src="M10",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(
                xy=rr(-5.7, -5.0, 5.7, 5.0, 0.6),
                holes=[wallpts("C157", 270.83, 14.05)],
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
    refs=[("M10", "outline")],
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
        front_below_panel=sis(0.8, "solved camera: the shell sits just behind the panel", 0.5),
    ),
    profile=dict(
        kind="metal shell behind a panel opening, tongue in its upper half",
        c="drw",
        src="M10",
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
    refs=[("M10", "outline")],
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
        src="M10",
        tol=0.3,
        base="outer face of the rear panel",
        solids=[
            dict(xy=rr(-11.5, -16, 11.5, 16, 1.0), holes=[wallpts("C64", 298.96, 27.95)], h=3.01, colour="#1b1c1e"),
            dict(
                xy=rr(-9.4, -13.6, 9.4, 13.6, 1.0),
                holes=[wallpts("C64", 298.96, 27.95)],
                h=12.5,
                at=[0, 0, -12.5],
                colour="#1b1c1e",
            ),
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
    refs=[("M10", "outline"), ("SV34", "item 1, 3P AC INLET")],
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
        src="M10",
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
    refs=[("M10", "outline"), ("SV34", "item 18, POWER KNOB, and item 12, its guide")],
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
        src="M29+M10",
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
    refs=[("M10", "from behind"), ("M29", "from the side"), ("SV34", "item 6, GLD GND TERMINAL")],
    build=[
        "Washer, collar and hexagon in line, 13 mm out of the panel.",
        "Bore of 6.5 mm with a cross-head screw, about 0.5 mm below the front.",
    ],
    unknown=["how deep the screw sits"],
)


# ---- 7. places ---------------------------------------------------------------------------------------------------------------------
Z = lambda v, src="M10", how="height above the case bottom in the drawing + foot", tol=0.3: drw(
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
    P.place("foot", f"case.foot_{n}", drw(x, "M6", "front view", 0.4), side(y, "side view", 0.4), 0, parent="case")
for n, (x, y) in enumerate(((66, 156), (136, 156), (66, 211), (136, 211)), 1):
    P.place(
        "protector_rubber",
        f"case.rubber_{n}",
        iso(x, "place of the transformer screw in the exploded view", 1.0),
        iso(y, "place of the transformer screw in the exploded view", 1.0),
        0.55,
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
fl = lambda v, how="floor laid straight with a solved camera, compared with the exploded view", tol=1.5: sis(v, how, tol)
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
        drw(x, "M10", "screw heads under the rear edge", 0.3),
        side(7.4, "screw heads under the rear edge", 0.3),
        FOOT,
        face="bottom",
        parent="case",
    )
# right end: side view. left end: exploded view, compared with the review photo laid straight
for n, (y, z) in enumerate(
    (
        (31.42, 74.0),
        (159.2, 74.0),
        (243.8, 74.0),
        (321.57, 74.0),
        (145.35, 57.46),
        (301.53, 57.46),
        (145.35, 20.41),
        (301.53, 20.41),
    ),
    1,
):
    P.place(
        "screw_case",
        f"case.screw_right_{n}",
        318,
        (
            photo(
                y, "BP", "solved camera; the side view draws one screw at 176.4 there, the photo shows two and none at 176.4", 1.0
            )
            if y in (159.2, 243.8)
            else side(y, "side view", 0.2)
        ),
        Z(z, "M29", tol=0.2),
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
    Z(34.02, "M29", tol=0.2),
    face="right",
    parent="case",
)
P.place(
    "slot_mark",
    "case.left_slot",
    2,
    iso(221.2, "left wall of the exploded view laid flat", 1.0),
    Z(68.2, "SV32", tol=1.0),
    face="left",
    parent="case",
)
for n, (x, z) in enumerate(((9.04, 40.06), (60.0, 74.0), (170.0, 74.0), (260.0, 74.0), (310.94, 40.06)), 1):
    P.place(
        "screw_case",
        f"case.screw_front_{n}",
        (
            photo(x, "BP", "solved camera, beside the rubber cap; the front view does not draw it", 1.0)
            if x == 170.0
            else drw(x, "M6", "front view", 0.3)
        ),
        355.05,
        Z(z, "M6"),
        face="front",
        parent="case",
        rot=(29 * n) % 90,
    )
P.place(
    "rubber_cap", "case.torque_cap", drw(153.27, "M6", "front view", 0.3), 355.05, Z(74.86, "M6"), face="front", parent="case"
)
for n, x in enumerate((9.05, 310.94), 1):
    P.place(
        "locating_pin_front",
        f"case.pin_front_{n}",
        drw(x, "M6", "front view", 0.4),
        355.05,
        photo(59.7, "BP", "solved camera; the front view draws it at 57.4", 1.0),
        face="front",
        parent="case",
    )
REAR_L = [(11.68, 58.12), (34.71, 38.09), (122.36, 11.10), (142.18, 30.93), (146.39, 11.10), (166.21, 30.93), (270.83, 22.06)]
REAR_S = [
    (10.08, 78.54),
    (15.70, 30.77),
    (26.46, 78.54),
    (70.49, 60.49),
    (76.17, 13.01),
    (101.75, 52.05),
    (129.87, 52.05),
    (158.0, 52.05),
    (184.42, 21.85),
    (185.77, 52.17),
    (185.94, 78.54),
    (203.30, 30.37),
    (206.22, 51.96),
    (228.02, 52.58),
    (242.97, 52.58),
    (233.54, 30.77),
    (271.27, 78.54),
    (283.29, 13.04),
    (310.13, 78.54),
]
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
for n, y in enumerate((41.43, 311.54), 1):
    P.place(
        "slot_mark", f"case.right_slot_{n}", 318, side(y, "side view", 0.2), Z(67.98, "M29", tol=0.2), face="right", parent="case"
    )
for n, y in enumerate((147.27, 303.45), 1):
    P.place(
        "lance_slot",
        f"case.right_lance_{n}",
        318,
        side(y, "side view", 0.2),
        Z(39.03, "M29", tol=0.2),
        face="right",
        parent="case",
    )
for n, x in enumerate((10.1, 310.07), 1):
    P.place("clear_button", f"rear.clear_button_{n}", rear(x, "rear view", 0.3), RY, Z(71.5), face="rear", parent="rear_panel")

# lines printed on the top, by their number in the drawing
STROKES_WHITE = dict(
    C398="bracket",
    C422="bracket",
    C392="bracket",
    C391="bracket",
    C394="bracket",
    C393="bracket",
    C395="line of channel 1",
    C399="line of channel 2",
    C402="line of channel 3",
    C405="line of channel 4",
    C420="line from USB ASSIGN to CH",
    C421="line from USB ASSIGN to MASTER",
    C416="curve sign",
    C415="curve sign",
    C413="curve sign",
    C423="curve sign",
    C411="curve sign",
    C412="curve sign",
)
STROKES_DARK = dict(
    C386="bracket from BEAT to TIME",
    C387="bracket from BEAT to TIME",
    C388="arrow before BACK",
    C390="arrow after ENTER",
    C389="line from PARAMETERS to ON/OFF",
)
REAR_FRAMES = [
    ("FADER", ["F214"], ["F216"]),
    ("DIGITAL OUT", ["F211"], ["F213"]),
    ("LINE 4 to 1", ["F512", "F506", "F508", "F510"], ["F513"]),
    ("EFX RETURN", ["F503"], ["F505"]),
    ("MIC", ["F209"], ["F628"]),
    ("USB B and USB A", ["F494"], ["F496"]),
    ("MIDI OUT", ["F217"], ["F219"]),
    ("REC OUT", ["F220"], ["F222"]),
    ("MASTER OUT", ["F223"], ["F225"]),
    ("BOOTH OUT", ["F497"], ["F499"]),
    ("EFX SEND", ["F500"], ["F502"]),
]
NOTE_FRAMES = ["F483", "F441", "F752", "F417", "F719", "F351"]

# ---- 8. controls of the top ----------------------------------------------------------------------------------------------------------
at = lambda k: (top(T[k].x, k, 0.2), top(T[k].y, k, 0.2))
xy = lambda x, y, how="centre of the drawn circles": (top(x, how, 0.2), top(y, how, 0.2))
MIC, MAS, SCR, MON, FAD, FX, MID = "Microphones", "Master", "Screen", "Monitor", "Faders", "Effects", "MIDI"
CH = lambda i: f"Channel {i + 1}"


def knob(part, id, x, y, section, name, label, **kw):
    P.put(part, id, xy(x, y), section, name, label=label, manual_ref=kw.pop("ref", None) or "p.8", **kw)


def ringed(part, id, x, y, section, name, label, lit, ring_part="ring_vol", **kw):
    knob(part, id, x, y, section, name, label, **kw)
    P.put(ring_part, id + "_ring", xy(x, y), section, f"Light ring round {name}", light=lit)


def key(part, id, section, name, label, lit=None, **kw):
    kw.update(light=lit) if lit else None
    q, (dx, dy) = T[SQUARE[id][1]], KEY_OFF.get(id, (0, 0))
    place = (
        (
            photo(
                r3(q.x + dx), "AT", "solved camera, agrees with TP; the drawing has it %.1f mm beside" % math.hypot(dx, dy), 0.4
            ),
            photo(r3(q.y + dy), "AT", "solved camera, agrees with TP", 0.4),
        )
        if id in KEY_OFF
        else at(SQUARE[id][1])
    )
    P.put(part, id, place, section, name, label=label, manual_ref="p.8", **kw)


RED1, GREEN2, BLUE, PALE = "#ff4a26", "#7dff5a", "#4a7dff", "#9dffb4"
# microphones
for n, y in ((1, 39.5), (2, 66)):
    knob("knob_m", f"mic{n}_trim", 16.5, y, MIC, f"MIC{n} TRIM", "TRIM", value_range="-60 to -20 dB")
    key("key_white", f"mic{n}_onoff", MIC, f"MIC{n} on/off", "ON/OFF", RED1)
key("key_white", "ducking", MIC, "Ducking: music goes down while you speak", "DUCKING", RED1)
knob("knob_l", "mic_hi", 25.5, 106.5, MIC, "MIC HI", "HI", value_range="-15 to +15 dB")
knob("knob_l", "mic_low", 25.5, 139.5, MIC, "MIC LOW", "LOW", value_range="-15 to +15 dB")
key("key_white", "mic_efx", MIC, "Effect on the microphones", "MIC EFX INS", RED1)
knob("knob_m", "mic_level", 25.5, 183.5, MIC, "MIC LEVEL", "MIC LEVEL", value_range="-inf to +10 dB")
# channels
WORDS = json.load(open(f"{HERE}/words.json"))
for i in range(4):
    s, x0 = CH(i), STEP * i
    knob(
        "knob_sel",
        f"ch{i+1}_source",
        58.5 + x0,
        39.5,
        s,
        f"Source of channel {i+1}: LN1 to LN4, USB {2*i+1}/{2*i+2}, USB P{i+1}",
        "SOURCE SEL",
        steps=6,
    )
    P.put(
        "key_line",
        f"ch{i+1}_cd_phono",
        at(LINE_KEY[i][2]),
        s,
        f"LINE{i+1} input: " + ("CD1 or CD2" if i == 0 else "CD or PHONO"),
        label=f"LINE{i+1}",
        manual_ref="p.8",
    )
    key("key_white", f"ch{i+1}_midi", s, f"MIDI layer of channel {i+1}", "MIDI", BLUE)
    knob("knob_m", f"ch{i+1}_level", 77 + x0, 61.5, s, f"Input LEVEL of channel {i+1}", "LEVEL", value_range="-inf to +20 dB")
    for band, y, rng in (("hi", 87.5, "-inf to +10 dB"), ("mid", 120.5, "-inf to +10 dB"), ("low", 153.5, "-inf to +6 dB")):
        knob("knob_l", f"ch{i+1}_{band}", 67 + x0, y, s, f"{band.upper()} of channel {i+1}", band.upper(), value_range=rng)
    key("key_white", f"ch{i+1}_efx", s, f"Send channel {i+1} to the effect", "EFX SEND", RED1)
    P.put("key_cue", f"ch{i+1}_cue", at(CUE_KEY[i][1]), s, f"CUE of channel {i+1}", label="CUE", light=RED1, manual_ref="p.8")
    sx = float(T[SLIDES[i][1]].x)
    P.put(
        "slide_knob",
        f"ch{i+1}_assign",
        (top(sx, "drawn in the middle position", 0.2), top(214.4, "slide switch", 0.2)),
        s,
        f"Crossfader side of channel {i+1}: A, THRU, B",
        z_base=round(float(H) - 4.0, 2),
        slot=dict(y=214.4, x0=round(sx - 6.76, 2), x1=round(sx + 6.76, 2), w=8.0),
        label="THRU",
        positions=["A", "THRU", "B"],
        manual_ref="p.8",
    )
    P.put(
        "cap_channel",
        f"ch{i+1}_fader",
        (top(67.19 + x0, "slot and cap", 0.2), top(272.3, "cap, drawn in the middle of its way", 0.2)),
        s,
        f"Fader of channel {i+1}",
        slot=dict(x=67.19 + x0, y0=238.8, y1=305.9, w=3.62),
        travel_mm=60,
        manual_ref="p.8",
    )
    P.put(
        "meter_channel",
        f"ch{i+1}_meter",
        xy(METER_X[i], 120.49, "window"),
        s,
        f"Level meter of channel {i+1}",
        value_range="-40 to +10 dB, PK",
        leds=dict(columns=[METER_X[i]], y0=80.95, count=16, pitch=5.293, w=2.6, d=4.9, colors=RAMP),
    )
# lights
for i, (x, y, word, code, when) in LEDS.items():
    s = CH(int(i[2]) - 1) if i.startswith("ch") else MIC if i.startswith("sig") else MAS
    P.put("led_lens", i, xy(x, y), s, f"{word} light", label=word, light=code, when=when)
# master
key("key_white", "utility", MAS, "UTILITY menu; long press USB A / USB B", "UTILITY", RED1, sublabel="USB A/USB B")
key("key_white", "midi_clk", MAS, "MIDI clock; long press V-LINK", "MIDI CLK", RED1)
knob("knob_s", "balance", 233, 17.5, MAS, "Balance of the master output", "BAL")
ringed("knob_l", "master_level", 280, 19, MAS, "MASTER LEVEL", "MASTER LEVEL", RED1, value_range="-inf to 0")
knob("knob_l", "booth_level", 280, 74.5, MAS, "BOOTH LEVEL", "BOOTH LEVEL", value_range="-inf to 0")
key("key_white", "master_efx", MAS, "Effect on the master", "EFX INS", RED1)
for side_, x, word in (("l", 225.0, "L/CUE"), ("r", 241.0, "R/PGM")):
    P.put(
        "meter_master",
        f"master_meter_{side_}",
        xy(x, 72.06, "window"),
        MAS,
        f"Master meter {word}",
        label=word,
        value_range="-40 to +10 dB, PEAK",
        leds=dict(columns=[x], y0=32.46, count=16, pitch=5.291, w=2.6, d=4.9, colors=RAMP),
    )
# MIDI column
for n, y in enumerate(PARAM_Y, 1):
    P.put(
        "knob_jog",
        f"param{n}",
        (
            top(233, "column of the MIDI keys", 0.3),
            photo(y, "TP", "layout laid over the studio picture; the bare panel gives the same opening", 0.4),
        ),
        MID,
        f"MIDI PARAM {n}",
        label=f"PARAM {n}",
        manual_ref="p.8",
    )
for n in (1, 2, 3, 4):
    key("key_white", f"func{n}", MID, f"MIDI FUNC {n}; with MIDI PAGE: page {n}", f"FUNC {n}", RED1, sublabel=f"PAGE {n}")
key("key_white", "midi_page", MID, "MIDI: the effect field becomes a MIDI controller; PAGE", "MIDI", BLUE, sublabel="PAGE")
# screen
P.put("screen_window", "screen_window", xy(LX, LY, "opening"), SCR, "Window over the display", z_base=round(float(H) - 2.0, 2))
P.place(
    "display_tube",
    "screen",
    top(LX, "middle of the window", 1.0),
    top(LY, "middle of the window", 1.0),
    round(float(H) - 2.0 - 3.1, 2),
    parent="top_panel",
)
# effects
P.put("key_beat_left", "beat_left", xy(*BEAT_AT["beat_left"], "key"), FX, "Beat shorter", label="BEAT", manual_ref="p.8")
P.put("key_beat_right", "beat_right", xy(*BEAT_AT["beat_right"], "key"), FX, "Beat longer", label="BEAT", manual_ref="p.8")
P.put(
    "key_tap",
    "tap",
    xy(*ROUND["tap"][:2]),
    FX,
    "TAP; short press LOCK, long press AUTO / INPUT BPM",
    label="TAP",
    light=GREEN2,
    manual_ref="p.8",
)
P.put("key_time", "time", xy(*ROUND["time"][:2]), FX, "TIME, BACK", label="TIME", sublabel="BACK", manual_ref="p.8")
key("key_white", "efx_cue", FX, "Effect to the headphones: CUE", "CUE", RED1)
ringed("knob_jog", "efx_select", *JOG_AT, FX, "EFX SELECT, push to enter", "EFX SELECT", RED1, "ring_jog")
knob("knob_l", "parameters", 263, 296.5, FX, "PARAMETERS", "PARAMETERS", value_range="MIN to MAX")
P.put(
    "key_param_on", "param_on", xy(*ROUND["param_on"][:2]), FX, "Parameter ON/OFF", label="ON/OFF", light=GREEN2, manual_ref="p.8"
)
ringed("knob_l", "dry_wet", 297, 327.5, FX, "DRY/WET", "DRY", RED1, sublabel="WET")
P.put("key_onoff", "efx_on", xy(*ROUND["efx_on"][:2]), FX, "Effect ON/OFF", label="ON/OFF", light=PALE, manual_ref="p.8")
# faders and monitor
key("key_white", "fader_start_ch", FAD, "Fader start of the channel faders", "CH", RED1, sublabel="FADER START")
key("key_white", "fader_start_cross", FAD, "Fader start of the crossfader", "CROSS", RED1, sublabel="FADER START")
knob("knob_s", "contour_ch", 16.5, 233.5, FAD, "Curve of the channel faders", "CONTOUR")
knob("knob_s", "contour_cross", 34.5, 233.5, FAD, "Curve of the crossfader", "CONTOUR")
P.put(
    "cap_cross",
    "crossfader",
    (top(130.95, "cap, drawn in the middle of its way", 0.2), top(336.13, "slot and cap", 0.2)),
    FAD,
    "Crossfader (FLEX FADER)",
    rot_deg=90,
    slot=dict(y=336.13, x0=102.9, x1=158.8, w=3.62),
    travel_mm=45,
    manual_ref="p.8",
)
key("key_white", "split_cue", MON, "SPLIT CUE", "SPLIT CUE", RED1)
knob("knob_m", "monitor_pan", 25.5, 283.5, MON, "Monitor PAN between CUE and MASTER", "PAN")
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
        manual_ref="p.10",
        **dict(kw, **({"rot_deg": rot} if rot else {})),
    )


for x, n, kind in LINE_X:
    k = kind.lower()
    socket("rca_white", f"line{n}_{k}_l", x, ROW1[0], IN, f"LINE {n} {kind}, left", kind)
    socket("rca_red", f"line{n}_{k}_r", x, ROW1[1], IN, f"LINE {n} {kind}, right", kind)
    if kind == "PHONO":
        for ch, z in (("l", ROW1[0]), ("r", ROW1[1])):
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
socket("rca_digital_out", "digital_out", *DIGOUT, DIG, "DIGITAL OUT (S/PDIF, 44.1, 48 or 96 kHz)", "DIGITAL OUT")
for id, x, name in (("rec", 191.24, "REC OUT"), ("master", 177.31, "MASTER OUT")):
    socket("rca_white", f"{id}_l", x, ROW2[0], OUT_, f"{name}, left (RCA)", name)
    socket("rca_red", f"{id}_r", x, ROW2[1], OUT_, f"{name}, right (RCA)", name)
socket("xlr_out", "master_xlr_r", *XLRS[0], OUT_, "MASTER OUT right, balanced (XLR)", "MASTER OUT")
socket("xlr_out", "master_xlr_l", *XLRS[1], OUT_, "MASTER OUT left, balanced (XLR)", "MASTER OUT")
TURN = dict(booth_r=25, booth_l=12, send_r=4, send_l=14, return_r=20, return_l=8, mic2=30)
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
socket("xlr_in", "mic1", *MIC1, IN, "MIC 1 (XLR)", "MIC")
for n in (2, 1, 4, 3):
    socket("mini_jack", f"fader_start_{n}", *MINI[f"fader{n}"], DIG, f"FADER start {n} (3.5 mm)", "FADER")
socket("din", "midi_out", *DINP, USB_, "MIDI OUT", "MIDI OUT")
socket("usb_b", "usb_b", *USBB, USB_, "USB B: computer", "USB B")
socket("usb_a", "usb_a", *USBA, USB_, "USB A: stick for updates and settings", "USB A")
socket("inlet", "ac_in", *INLET, PWR, "AC IN", "AC IN")
socket("power_key", "power", *POWER, PWR, "POWER ON/OFF", "POWER", sublabel="ON/OFF")
socket("ground_post", "ground", *GNDP, IN, "SIGNAL GND: earth of turntables", "SIGNAL GND")

# ---- 10. printing ----------------------------------------------------------------------------------------------------------------------
# every word stands in the box of its own letters as drawn; "level" lifts the print above the champagne and white films of the top panel
LV = 0.05
TOPF, REARF = "wide square sans with round corners, like Handel Gothic; capitals", "Helvetica or Arial, bold"
for word, x0, y0, x1, y1, colour, *more in WORDS["top"]:
    if more:
        P.text(word, [x0, y0, x1, y1], "M29", color=DARK, on=more[0]["on"], font=TOPF)
    else:
        P.text(word, [x0, y0, x1, y1], "M29", color=DARK if colour == "#17171b" else WHITE, level=LV, font=TOPF)
P.text(
    "TAP",
    [274.85, 228.55, 285.15, 230.65],
    "X23",
    color=DARK,
    on="tap",
    font=TOPF,
    note="printed on the key; letters as on the sister unit, same key",
)
ln = next(q for q in WORDS["top"] if q[0] == "LN2")  # the letters in the white boxes are as large as the free ones
for word, x0, y0, x1, y1 in WORDS["tags"]:
    cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, ln[3] - ln[1], ln[4] - ln[2]
    P.text(
        word,
        [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)],
        "M29",
        color=DARK,
        level=LV,
        font=TOPF,
        note="dark letters cut out of a white box",
    )
# model name in plain letters, X in red; maker's name and partner marks stay blank
for word, x0, x1, code in (("DN", 96.62, 115.14, WHITE), ("X", 122.53, 131.23, REDSIGN), ("1600", 132.68, 165.16, WHITE)):
    P.text(word, [x0, 314.35, x1, 319.5], "M29", color=code, level=LV, font=TOPF, note="part of the model name DN-X1600")
P.print("printed_line", [116.92, 317.05, 121.30, 317.95], "M29", color=WHITE, level=LV, note="hyphen of the model name")
P.brand([4.6, 9.2, 36.5, 16.3], "M29", "maker's name, white capitals 7 mm high")
P.brand([58.7, 324.7, 75.2, 333.6], "M29", "MIDI mark in a frame, white")
P.brand([181.7, 327.6, 207.6, 330.6], "M29", "stylised name of the crossfader (FLEX FADER), white")
P.brand([271.4, 107.3, 288.6, 110.3], "M29", "V-LINK mark: dark letters cut out of a white slanted box")
P.brand(
    [305.8, 217.2, 316.2, 237.6],
    "AT",
    "light grey sticker of the DVS software maker (sign and three small words), stuck beside TAP on most units; the studio picture is without it",
)
# dots round the knobs: nine on 270 degrees less the ends, 30 degrees apart; the middle one is larger where the knob has a middle position
SCALE = [-120, -90, -60, -30, 0, 30, 60, 90, 120]
big_mid = set(EQ) | {(25.5, 106.5), (25.5, 139.5), (233, 17.5), (16.5, 233.5), (34.5, 233.5), (25.5, 283.5), (263, 296.5)}
on_field = lambda x, y: x > 248 and y > 206


def dots_round(x, y, r):
    mid, code = (x, y) in big_mid, DARK if on_field(x, y) else WHITE
    a = [q for q in SCALE if q or not mid]
    P.print(
        "printed_dots",
        [r3(x - r - 0.4), r3(y - r - 0.4), r3(x + r + 0.4), r3(y + r / 2 + 0.4)],
        "M29",
        centre=[x, y],
        r_mm=r,
        angles_deg=a,
        points=[[r3(x + r * math.sin(math.radians(q))), r3(y - r * math.cos(math.radians(q)))] for q in a],
        dot_mm=0.8,
        color=code,
        level=LV,
    )
    if mid:
        P.print(
            "printed_dots",
            [r3(x - 0.6), r3(y - r - 0.8), r3(x + 0.6), r3(y - r + 0.4)],
            "M29",
            points=[[x, r3(y - r - 0.2)]],
            dot_mm=1.2,
            color=code,
            level=LV,
            note="larger dot: middle position",
        )


for pts, r in ((VOL_RINGS, 12.0), (KNOB_L_PLAIN, 10.5), (KNOB_M_AT, 9.0), (KNOB_S_AT, 7.8)):
    for x, y in pts:
        dots_round(x, y, r)
MDOT = [r3(37.75 + 5.291 * k) for k in range(15)]
P.print(
    "printed_dots",
    [228.2, 37.3, 237.8, 112.3],
    "M29",
    points=[[x, y] for x in (228.63, 237.38) for y in MDOT],
    dot_mm=0.8,
    color=WHITE,
    level=LV,
    note="scale of the master meters",
)
for x, y, code, what in ((252.65, 93.3, WHITE, "UTILITY"), (272.08, 93.3, WHITE, "MIDI CLK"), (275.07, 220.15, DARK, "LOCK")):
    P.print(
        "printed_dots",
        [r3(x - 0.47), r3(y - 0.47), r3(x + 0.47), r3(y + 0.47)],
        "M29",
        points=[[x, y]],
        dot_mm=0.94,
        color=code,
        level=LV,
        note=f"round mark before {what}: short press",
    )


def stroke(points, mm=0.35, src="M29", color=WHITE, **kw):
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


def open_line(k, eps=0.02):
    q = simplify([list(p) for p in T[k].pts], eps)
    return q


for k, what in STROKES_WHITE.items():
    stroke(open_line(k), note=what)
for k, what in STROKES_DARK.items():
    stroke(open_line(k), color=DARK, note=what)
for i in range(4):
    x = 59.96 + STEP * i
    P.print(
        "printed_frame",
        [r3(x - 9.19), 9.08, r3(x + 9.19), 14.42],
        "M29",
        line_mm=0.35,
        corner_r=1.0,
        color=WHITE,
        level=LV,
        title=f"frame round LINE{i+1}",
    )
ends = lambda k: [r3(v) for v in (*T[k].pts[0], *T[k].pts[-1])]
MARKS = [
    "C410",
    "C409",
    "C408",
    "C406",
    "C407",
    "C417",
    "C431",
    "C429",
    "C428",
    "C426",
    "C427",
    "C430",
    "C436",
    "C434",
    "C433",
    "C432",
    "C443",
    "C435",
    "C442",
    "C440",
    "C439",
    "C437",
    "C438",
    "C441",
]
P.print(
    "printed_lines",
    [50.0, 29.1, 197.1, 39.7],
    "M29",
    points=[ends(k) for k in MARKS],
    line_mm=0.35,
    color=WHITE,
    level=LV,
    note="six lines from each selector to LN1, LN2, LN3, LN4 and the two USB signs; the knob hides their inner ends",
)
ABL = [
    [56.86, 63.41, 70.61, 76.97],
    [99.48, 106.03, 113.23, 119.59],
    [141.93, 148.49, 155.68, 162.04],
    [184.37, 190.92, 198.12, 204.48],
]
P.print(
    "printed_lines",
    [56.8, 206.1, 204.6, 206.6],
    "M29",
    points=[[q[a], 206.37, q[a + 1], 206.37] for q in ABL for a in (0, 2)],
    line_mm=0.35,
    color=WHITE,
    level=LV,
    note="lines from A to B above the slide switches",
)
P.print(
    "printed_dots",
    [63.4, 205.8, 198.2, 207.0],
    "M29",
    points=[[x, 206.37] for x in (64.0, 70.0, 106.6, 112.6, 149.1, 155.1, 191.5, 197.5)],
    dot_mm=1.2,
    color=WHITE,
    level=LV,
)
CDP = [
    [55.15, 61.93, 66.94, 70.74],
    [97.88, 104.66, 109.67, 113.47],
    [140.43, 147.22, 152.23, 156.03],
    [182.79, 189.57, 194.58, 198.38],
]
P.print(
    "printed_lines",
    [55.0, 20.3, 198.5, 20.7],
    "M29",
    points=[[q[a], 20.5, q[a + 1], 20.5] for q in CDP for a in (0, 2)],
    line_mm=0.35,
    color=WHITE,
    level=LV,
    note="lines from the CD light to the PHONO light to the key",
)
for k in ("F2408", "F2410"):
    q = drawn(T, k, 0.01)
    P.print(
        "printed_icon", [r3(v) for v in bounds(q)], "M29", icon="arrow head beside USB ASSIGN", outline=q, color=WHITE, level=LV
    )
# scales of the faders
FY_ = [r3(248.43 + 6.0 * k) for k in range(9)]
for i in range(4):
    for a, b in ((53.84, 64.34), (69.94, 80.44)):
        a, b = r3(a + STEP * i), r3(b + STEP * i)
        P.print(
            "printed_lines",
            [a, 248.2, b, 296.7],
            "M29",
            points=[[a, y, b, y] for y in FY_],
            line_mm=0.35,
            color=WHITE,
            level=LV,
            note="fader scale 9 to 1; the cap hides the middle line in the drawing",
        )
        for y0, y1 in ((242.08, 242.78), (302.08, 302.78)):
            P.print(
                "printed_line", [a, y0, b, y1], "M29", color=WHITE, level=LV, note="thick end line of the fader scale, 10 and 0"
            )
XF = [r3(108.71 + 4.44 * k) for k in range(11)]
P.print(
    "printed_lines",
    [108.5, 324.74, 153.3, 345.47],
    "M29",
    points=[[x, y0, x, y1] for x in XF for y0, y1 in ((324.74, 333.47), (339.35, 345.47))],
    line_mm=0.35,
    color=WHITE,
    level=LV,
    note="crossfader scale, eleven lines behind and before the slot",
)

# rear: x as on the top, z above the desk
RW, F2, BLACK = "#f1f1f1", float(FOOT), "#0f0e0a"
up = lambda q: [[r3(x), r3(z + F2)] for x, z in q]


def filled(k, color=RW, icon="title bar", **kw):
    q = up(drawn(RE, k, 0.02))
    P.print("printed_icon", [r3(v) for v in bounds(q)], "M10", face="rear", icon=icon, outline=q, color=color, **kw)


def framed(k, mm=0.59, closed=True, **kw):
    q = up(drawn(RE, k, 0.02))
    q = q + q[:1] if closed else q
    b = bounds(q)
    P.print(
        "printed_path",
        [r3(b[0] - mm / 2), r3(b[1] - mm / 2), r3(b[2] + mm / 2), r3(b[3] + mm / 2)],
        "M10",
        face="rear",
        points=q,
        line_mm=mm,
        color=RW,
        **kw,
    )


def upright(x, z0, z1, mm=0.59, color=RW, **kw):
    P.print("printed_line", [r3(x - mm / 2), r3(z0 + F2), r3(x + mm / 2), r3(z1 + F2)], "M10", face="rear", color=color, **kw)


for title, bars_, frames in REAR_FRAMES:
    for k in bars_:
        filled(k, note=f"white bar for {title}")
    for k in frames:
        framed(k, note=f"frame of {title}")
for x in (171.84, 143.83, 115.82):
    upright(x, 69.9, 74.6, color=BLACK, note="gap between two LINE bars")
    upright(x, 38.1, 68.3, note="line between two channels")
upright(263.30, 2.24, 6.64, 0.49, BLACK, note="gap between USB B and USB A")
for n, k in ((1, "F651"), (2, "F645"), (3, "F639"), (4, "F632")):
    filled(k, BLACK, icon=f"black box for the number {n}")
    s_ = RE[k]
    cx, cz, w = (s_.x0 + s_.x1) / 2, (s_.y0 + s_.y1) / 2, 0.8 if n == 1 else 1.6
    P.text(
        str(n),
        [r3(cx - w / 2), r3(cz - 1.2 + F2), r3(cx + w / 2), r3(cz + 1.2 + F2)],
        "M10",
        face="rear",
        color=RW,
        font=REARF,
        note="number of the channel in a black box",
    )
for k in NOTE_FRAMES:
    framed(k, 0.5, note="small frame round a note")
filled("F663", icon="white field under CAUTION")
filled("F664", BLACK, icon="black field for the word CAUTION")
for k, icon in (("F660", "white triangle with an exclamation mark"), ("F662", "white triangle with a bolt")):
    filled(k, icon=icon)
filled("F661", BLACK, icon="bolt in its triangle")
filled("F659", BLACK, icon="exclamation mark in its triangle")
filled("F484", icon="USB sign over USB A")
filled("F657", icon="earth sign beside SIGNAL GND")
framed("C209", closed=False, note="sign for alternating current before AC IN")
for word, x0, z0, x1, z1, colour in WORDS["rear"]:
    P.text(word, [x0, r3(z0 + F2), x1, r3(z1 + F2)], "M10", face="rear", color=BLACK if colour == "#111111" else RW, font=REARF)


# ---- 11. proof, gaps, brief ----------------------------------------------------------------------------------------------------------------
CAMS = [
    ("AT", "at", "Owner photo: from above"),
    ("AL", "al", "Owner photo: from above, switched on"),
    ("BP", "bp", "Review photo: from the front right"),
    ("BE", "be", "Review photo: effect field, close up"),
    ("BR", "br", "Review photo: rear and top from behind"),
    ("AR", "ar", "Owner photo: whole rear"),
    ("MP", "mp", "Maker studio picture: from the front left"),
    ("SR", "sr", "Maker studio picture: rear"),
]
for key_, name, title in CAMS:
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(
            key_,
            f"work/cam-{name}.json",
            name=title,
            note="solved on the printed words of the drawing, found in the picture by matching"
            + ("" if name in ("br", "be") else ", and some screws or knob tops read by eye"),
        )
if os.path.exists(f"{P.raw}/work/flat-tp.json"):
    P.flat_file("TP", "work/flat-tp.json", note="layout laid over the maker's studio picture from straight above")
P.gaps = [
    "No bottom picture: looked for the underside of a DN-X1600 in shops, reviews, forums, used offers and the maker's files, none was found. Floor slots, pressed field, rubbers, pegs, floor screws and studs are those of the sister unit DN-X1700 (exploded view and an owner photo in its packet); front view and right end of both cases are the same drawing.",
    "Left end: only the maker's studio picture from the front left shows it, dark. The slots can be seen; the stickers (rating plate, caution label) can not be read or measured and are left out. The sister unit has a white rating plate of 65 x 36 mm near the rear edge and a black caution label of 77 x 46 mm beside it.",
    "Right end: the maker's side view and one review photo at a flat angle.",
    "Service manual and exploded view of the DN-X1600 were not found on any site; part numbers come from a parts shop and from the service manual of the sister unit.",
    "Height of the feet: the front view draws 3.1 mm, the side view 2.2 mm. 3.1 mm is used because it gives the published 91 mm and 113 mm.",
    "The top view of the manual draws the keys of the effect field, the PARAM knobs and EFX SELECT smaller than they are; their real sizes come from the bare top panel (shop photo laid straight, 0.5 mm) and from the sister unit's top view.",
    "How far MIC 1 and the 6.3 mm jacks stand out is read off photos; the side view of the manual still shows the sockets of the sister unit there.",
    "Heights that no picture shows exactly: base rings of the RCA sockets, washers, depth of the pressed frames round the CD/PHONO keys, tops of the meters, lights and slide knobs. They carry estimates with a reason.",
    "Lit colours are read off the maker's studio pictures and one owner photo; brightness is not measured.",
    "Heights of the keys: the side view (drawn for the sister unit) has them 2.2 to 2.8 mm high, the solved close-up of the effect field shows 1.4 to 2 mm. The photo is used, 0.5 mm.",
    "The font files are not known; every word has the box of its own letters.",
]
P.brief = dict(
    summary="A four-channel DJ mixer, 320 x 357 mm, 88 mm high without its feet: one dark grey sheet case, a black glitter top panel that stands out 2 mm all round, a separate fader panel, a champagne-grey field at the right with an upright smoky display window and one effect strip, a column of MIDI knobs and keys, 34 knobs, two light rings round knobs of the effect and master level and one round EFX SELECT, and a full rear with nickel RCA, XLR, 6.3 mm, USB and MIDI sockets.",
    start_from="The Denon DJ DN-X1700 is the larger sister: case, feet, screws, knobs, square keys, CUE keys, fader caps, slide switches, RCA, XLR out, DIN, USB, mains inlet, power key and ground post are the same pieces; take them from its packet or model. New here: MIC 1 socket, 6.3 mm jacks, display window, meters, clear buttons, top panel print.",
    new_shapes=[
        "Knobs with twelve round grooves and a raised white rib that runs over the top edge (large, middle), a small one with a white bar in its top, and a low one without pointer (EFX SELECT and four PARAM knobs).",
        "Selector knob whose round foot turns into a grip bar with hollow sides, with a white inlay; no light ring under it.",
        "Fader caps out of two leaning black plates with a white strip between them.",
        "BEAT keys: one end straight, the other half round, with a triangle.",
        "Top panel with pressed frames round the CD/PHONO keys and the A-THRU-B switches, champagne metallic fields printed on it.",
        "6.3 mm jacks with a long dark tube and a bright front ring; female XLR with a metal PUSH tab.",
        "Rear ground post: gold hexagon sleeve with a screw inside.",
        "Black stepped caps on the six PHONO sockets (supplied, listed as not shown).",
    ],
)
P.play = [
    "SOURCE SEL: chooses LINE 1 to 4 or one of two USB sources for each channel.",
    "CD/PHONO key: sets the line input of the channel to line level or to a turntable (LINE 1: CD1 or CD2); the green or orange light shows it.",
    "LEVEL, HI, MID, LOW: input level and tone of the channel, shown on the meter beside them.",
    "EFX SEND: sends the channel to the effect. EFX INS does the same for the master, MIC EFX INS for the microphones.",
    "CUE: channel to the headphones. SPLIT CUE, PAN and LEVEL set the headphones.",
    "A-THRU-B: side of the crossfader for the channel. CONTOUR: curve of the faders. FADER START: faders start the players over the 3.5 mm sockets.",
    "Effect field: EFX SELECT picks the effect, BEAT and TAP set its time, PARAMETERS and DRY/WET its sound, ON/OFF switches it.",
    "MIDI column: PARAM 1 to 4 and FUNC 1 to 4 send MIDI; the MIDI keys turn the effect field or a channel strip into a MIDI controller.",
    "UTILITY: menu on the display; a long press changes USB A and USB B. MIDI CLK: clock on MIDI OUT.",
    "DUCKING: lowers the music while somebody speaks.",
    "Hole in the front wall: a screwdriver sets how heavy the crossfader moves.",
]
P.extra = dict(
    print_fonts=dict(top=TOPF, rear=REARF),
    box_contents=[
        "DN-X1600",
        "USB cable A to B",
        "mains cable",
        "manual on paper and on CD-ROM",
        "six short pins on the PHONO sockets",
    ],
)
if __name__ == "__main__":
    sys.exit(0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)) else 1)
