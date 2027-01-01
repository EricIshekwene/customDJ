"""DN-MC3000 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-mc3000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M, S = "manual/MC3000EM_ENG_IM_v00.pdf", "service/DNMC3000.pdf"
given = P.source


def source(key, file=None, **kw):
    """file: any part of the name in the raw folder that only one file has"""
    hit = [r["file"] for r in P.saved if file and file in r["file"]]
    if file and len(hit) != 1:
        raise SystemExit(f"source {key}: {file} fits {len(hit)} files")
    return given(key, hit[0] if hit else None, **kw)


P.source = source
P.source("DIM", M, page=40, title="Manual p.40: the maker's dimension drawing, top view", tag="drw", tol=0.1)
P.source("DIMF", M, page=40, title="Manual p.40: the maker's dimension drawing, front view", tag="drw", tol=0.1)
P.source("M35F", M, page=35, title="Manual p.35: front view drawing", tag="drw", tol=0.2)
P.source("M35R", M, page=35, title="Manual p.35: rear view drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=37, title="Manual p.37: specifications")
P.source("SIGNAL", M, page=39, title="Manual p.39: signal chart")
P.source("USE", M, page=24, title="Manual p.24 to 34: what each control does")
P.source("SHEET", "manual/mc3000_datasheet.pdf", title="Maker's data sheet: 105 mm jog, 60 mm pitch slider, 45 mm faders, 3.0 kg")
P.source("EXPL", S, page=1, title="Maker's exploded view", tag="drw", tol=5)
P.source("LIST", S, page=3, title="Maker's parts list (pages 3 and 4)", tag="drw", tol=0.3)
P.source("FLAT", "virtualdj_hwp_denon_mc3000.png", title="Maker picture straight from above, 723 px wide", tag="photo", tol=0.6)
P.source("HERO", "bonedo_Teaser", title="Review photo of the whole unit, 3008 px")
P.source("HERO2", "digitaldjtips_Denon-MC30001.jpg", title="Maker picture, three-quarter view, 1204 px")
P.source("HERO3", "futurecdn_e49c", title="Maker picture, three-quarter view, 860 px")
P.source("REARP", "bonedo_Backpanel", title="Review photo, the whole rear wall")
P.source("REAR1", "bonedo_BP_Closeup1", title="Review photo, rear sockets close up")
P.source("REAR2", "bonedo_BP_Closeup2", title="Review photo, switch, adaptor socket, cable clamp and USB close up")
P.source("AUTOLOOP", "bonedo_Autoloop", title="Review photo, loop and cue keys close up")
P.source("CUEP", "bonedo_Cuepoints", title="Review photo, CUE keys close up")
P.source("DECKCHG", "bonedo_DeckChg", title="Review photo, left column close up")
P.source("EFXP", "bonedo_EFX", title="Review photo, effect knobs and keys")
P.source("JOGP", "bonedo_Jogwheel", title="Review photo, right jog, mixer keys and faders")
P.source("SAMPP", "bonedo_Sampler", title="Review photo, SAMP key and lamp")
P.source("SHIFTP", "bonedo_Shift", title="Review photo, SHIFT key")
P.source("VEFX", "bonedo_VEFX", title="Review photo, V-EFX. knob")
P.source("VTRANS", "bonedo_Vtrans", title="Review photo, V-TRANS. knob")
P.source("ENDL", "025moajn4200", title="Used unit, left end at desk level")
P.source("ENDR", "052hxcrmb35", title="Used unit, right end at desk level")
P.source("TOPU", "360785jqmmvk364", title="Used unit from above, laid flat", tag="photo", tol=1.0)
P.source("FRONTU", "095138ylmd364", title="Used unit, front wall")
P.source("REARU", "209pknu1135", title="Used unit, rear wall")
P.source("ANGLEU", "360528fifgz6364", title="Used unit, three-quarter view")
P.source("UNDER", "181106", title="Used unit, the whole underside, laid flat", tag="photo", tol=0.8)
P.source("WHITE", "181039", title="White and silver edition from above")
P.source("PHONESP", "denon-mc3000-review-phones", title="Review photo, headphone jack in the front wall")
P.source("LTMP", "review-line-to-master", title="Review photo, MASTER and LINE TO MASTER knobs")
P.source("MIXP", "review-mixer", title="Review photo, mixer")
P.source("NAVP", "review-library", title="Review photo, navigation keys and SEL. knob")
P.source("KNOBL", "knob-eq-mid", title="Spare part 412510031005P: the large knob on its own")
P.source("KNOBG", "knob-miclevel", title="Spare part 941412005100P: the grey knob on its own")
P.source("KNOBW", "knob-level-front", title="Spare part 9587045709: the knob with the white top on its own")
P.source("CAPSHOP", "knob-fader-channel", title="Spare part 9587013401: the fader cap on its own")
P.source("JOGSHOP", "jog-wheel-assy", title="Spare part 941412004120P: the jog wheel on its own")
P.source("JACKSHOP", "jack-heaphone", title="Spare part 9587060904: the 6.35 mm jack on its own")
P.source("USBSHOP", "jack-usb", title="Spare part 941643004210P: the USB socket on its own")
P.source("EARS", "RM3000", title="Rack ears RM3000, screwed to the ends")
T, F, F5, R = (
    P.drawing("work/top.json", "DIM"),
    P.drawing("work/front.json", "DIMF"),
    P.drawing("work/front35.json", "M35F"),
    P.drawing("work/rear.json", "M35R"),
)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(400.0, "DIM", "written in the drawing"),
    pub(255.0, "DIM", "written in the drawing"),
    pub(50.0, "DIMF", "written in the drawing: desk to top face"),
)
FOOT = drw(2.0, "DIMF", "lower edge of the body", 0.1)
SHEET = drw(1.6, "DIMF", "line at z 48.4 and at y 1.63 and 253.39: bend of the sheet", 0.1)
DX, CH, COL, KN = 219.97, 73.99, 369.0, 219.97  # right deck, right channel, right column: the same pieces again
P.identity = dict(
    brand="Denon DJ",
    model="DN-MC3000",
    maker="D&M Holdings, Denon DJ (now inMusic)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2011, "SPEC", "manual and announcement 2011", 1),
    status="discontinued",
    naming='Show as "in the style of a 2-deck DJ controller"; never as the maker\'s product.',
    colours=["black", "white and silver edition"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(0.3, "DIM", "square corners of folded sheet", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(71.6, "DIMF", "50.0 to the top face and 21.6 more to the knob tops"),
        depth_over_jacks_mm=pub(271.0, "DIM", "8.0 mm more at the rear and at the front"),
        weight_kg=pub(3.0, "SPEC"),
    ),
    measured=dict(overall_height_mm=drw(71.78, "DIMF", "pointer of the FX knobs", 0.15), body_bottom_above_desk_mm=FOOT),
    feet=dict(count=4, dia_mm=15, centres_mm=[[22.5, 22.0], [377.5, 22.0], [22.5, 233.0], [377.5, 233.0]]),
    engine=dict(
        body_color="#19191a",
        face_color="#19191a",
        top_color="#1b1b1c",
        legend_color="#e4e4e2",
        top_roughness=0.55,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="top sheet with front and rear wall",
        material="folded steel sheet",
        finish="matt black powder coat, very fine grain",
        color="#1b1b1c",
        src="HERO",
    ),
    dict(
        part="base sheet with both ends",
        material="folded steel sheet",
        finish="matt black powder coat",
        color="#19191a",
        src="UNDER",
    ),
    dict(part="jog rim", material="black plastic, soft touch", finish="satin", color="#1a1a1b", src="JOGP"),
]
P.specs = dict(
    power="AC adaptor DC 12 V 2 A supplied, 16 W",
    weight_kg=3.0,
    fader_travel_mm=45,
    crossfader_travel_mm=45,
    pitch_travel_mm=60,
    software="Virtual DJ LE, Traktor ready",
    rack_ears="RM3000 sold separately, screwed to the two free holes in each end",
)
P.io = [
    dict(panel="rear", what="MIC in, 6.35 mm balanced jack", count=1),
    dict(panel="rear", what="LINE 1 in, RCA pair", count=1),
    dict(panel="rear", what="LINE 2 in, RCA pair", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair, unbalanced", count=1),
    dict(panel="rear", what="MASTER OUT, 6.35 mm balanced jacks L and R", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="POWER push switch", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="Kensington slot", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
]
P.check("depth of the drawing, scaled on its width", 254.98, 255.0, "DIM", 0.2)
P.check("overall height, desk to knob pointer", 71.78, 71.6, "DIMF", 0.5)
P.check("top face above the desk in the front drawing", 50.0, 50.0, "DIMF", 0.3)
P.check("channel fader travel: slot 53.0 less the 8 mm the lever needs", 53.0 - 8.0, 45.0, "SPEC", 2)
P.check("jog diameter over the printed 105 mm of the data sheet: the ledge circle", T["F2372"].w, 105.0, "SHEET", 0.5)

# ---- 3. case pieces --------------------------------------------------------------------------------------------------------
w, d, h = float(W), float(D), float(H)
BEND = [(1.6 - 1.6 * math.cos(math.radians(a)), h - 1.6 + 1.6 * math.sin(math.radians(a))) for a in range(0, 91, 15)]
SIDE = [
    [0, 3.4],
    *[[round(y, 2), round(z, 2)] for y, z in BEND],
    *[[round(d - y, 2), round(z, 2)] for y, z in BEND[::-1]],
    [d, 3.4],
    [d - 1.4, 2.0],
    [1.4, 2.0],
]
P.part(
    "case_walls",
    "Case walls: front and rear wall with their bends, and the two ends",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        sheet=SHEET,
        bend_r=SHEET,
        pocket_w=W + est(2.0, "the top sheet runs over the whole width, so the pocket is open at both ends", 0.1),
        pocket_d=D - SHEET * 2,
        pocket_depth=SHEET,
        bottom_opening_w=W - SHEET * 2,
        bottom_opening_d=D - SHEET * 2,
    ),
    profile=dict(
        kind="outline_side",
        what="the case from its end: y from the rear, z above the desk",
        side=SIDE,
        c="drw",
        src="DIMF",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="folded steel sheet",
    colour="#19191a",
    finish="matt black powder coat, very fine grain",
    detail=[
        "Two folded sheets make the case: the top sheet carries the front and the rear wall in one piece, the base sheet carries both ends.",
        "The top edge at the front and the rear is a round bend of about 1.6 mm; at the two ends the top sheet lies on the end walls with a sharp edge and a hairline joint.",
        "All four walls are flat. Each end has four screws near its top edge and two free threaded holes about 4 mm wide for rack ears.",
        "The holes for sockets are punched; the walls carry white print at the rear and the word PHONES at the front.",
    ],
    refs=[
        ("DIMF", "front outline and height"),
        ("ENDL", "left end"),
        ("ENDR", "right end"),
        ("REAR2", "bend at the rear edge"),
        ("EXPL", "pieces 4 and 25: top sheet and base sheet"),
    ],
    build=[
        "Pull the side outline along the width.",
        "Open it from below for the base (bottom_opening_w, bottom_opening_d).",
        "Let the top sheet in at the top (pocket).",
        "Hairline joint where the end walls meet the top, front and rear.",
    ],
    unknown=["true sheet thickness of the base", "folds hidden inside"],
)
P.part(
    "top_sheet",
    "Top panel sheet",
    "plate",
    dict(w=W, d=D - SHEET * 2, h=SHEET),
    look=dict(type="plate"),
    dims=dict(seam_y0=drw(1.63, "DIM", "start of the bend"), seam_y1=drw(253.39, "DIM", "end of the bend")),
    material="steel sheet",
    colour="#1b1b1c",
    finish="matt black powder coat, white and red print",
    detail=[
        "In truth one piece with the front and rear wall: hide the seam at y 1.6 and 253.4.",
        "Every key stands in a square-cut opening 0.5 mm wider all round.",
    ],
    refs=[("DIM", "outline and every opening"), ("HERO", "finish"), ("FLAT", "print"), ("EXPL", "piece 4")],
    build=[
        "Flat sheet, one opening for every control from assembly.json.",
        "Join it smoothly to the bends of the front and rear wall.",
    ],
)
hole2 = lambda x, y, a, b: [[x - a / 2, y - b / 2], [x + a / 2, y - b / 2], [x + a / 2, y + b / 2], [x - a / 2, y + b / 2]]
bar = lambda x0, y0, x1, y1: [[v[0] - w / 2, v[1] - d / 2] for v in strip(x0, y0, x1, y1)]


def strip(x0, y0, x1, y1):
    """a bar with round ends"""
    r = min(x1 - x0, y1 - y0) / 2
    out = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [
            [round(cx + r * math.cos(math.radians(a0 + a)), 2), round(cy + r * math.sin(math.radians(a0 + a)), 2)]
            for a in range(0, 91, 15)
        ]
    return out


DENTS = [(295, 63), (237, 63), (58, 30), (252, 129), (149, 129), (370, 209), (29, 209)]
VENTS = [(x, y, 2.0, 13.0) for y in (24.5, 230) for x in (260, 268, 277, 285, 293, 107, 116, 124, 132, 140)] + [
    (x, y, 12.0, 2.0) for x in (383, 17) for y in (111, 119, 127, 135, 143.5)
]
circle = lambda x, y, r, n=32: [
    [round(x + r * math.cos(2 * math.pi * i / n), 2), round(y + r * math.sin(2 * math.pi * i / n), 2)] for i in range(n)
]
off = lambda L: [[round(a - w / 2, 2), round(b - d / 2, 2)] for a, b in L]
BASEW, BASED = w - 3.4, d - 3.4
P.part(
    "base_sheet",
    "Base sheet",
    "panel",
    dict(w=W - SHEET * 2, d=D - SHEET * 2, h=est(3.2, "from the pressed bands up to the bottom of the screw dents", 0.8)),
    dims=dict(
        sheet=est(1.2, "usual sheet for the base of a unit of this weight", 0.4),
        band_w=photo(19, "UNDER", "pressed bands", 1.0),
        band_drop=drw(0.5, "DIMF", "line at z 1.5 between the feet", 0.1),
        dent_dia=photo(18, "UNDER", "round dents round the screws", 1.0),
        dent_depth=est(1.5, "shallow shade in the photo", 0.8),
        vent_slot=[photo(2.0, "UNDER", "width of a vent slot", 0.5), photo(13, "UNDER", "length of a vent slot", 0.8)],
        vent_count=photo(30, "UNDER", "six groups of five slots", 0),
    ),
    profile=dict(
        what="flat sheet with vent slots, five pressed bands and seven screw dents; heights from the lowest point of the bands",
        c="photo",
        src="UNDER",
        tol=1.0,
        solids=[
            dict(
                xy=hole2(0, 0, BASEW, BASED),
                holes=[off(hole2(*v)) for v in VENTS] + [off(circle(x, y, 9.0)) for x, y in DENTS],
                h=1.2,
                at=[0, 0, 0.5],
            )
        ]
        + [
            dict(xy=bar(*b), h=0.6)
            for b in (
                (25, 80, 375, 99),
                (25, 155, 375, 174),
                (330.5, 50, 349.5, 204),
                (190.5, 50, 209.5, 204),
                (48.5, 50, 67.5, 204),
            )
        ]
        + [
            dict(rz=[[0, 2.0], [6, 2.0], [9.1, 0.5], [9.1, 1.7], [6.5, 3.2], [0, 3.2]], at=[x - w / 2, y - d / 2, 0])
            for x, y in DENTS
        ],
    ),
    look=dict(type="plate"),
    material="folded steel sheet",
    colour="#19191a",
    finish="matt black powder coat",
    detail=[
        "Vents: six groups of five slots: two groups near the rear edge, two near the front edge (slots run front to back), one at each end (slots run left to right).",
        "Five bands about 19 mm wide with round ends are pressed out by 0.5 mm: two along the width (y 80 to 99 and 155 to 174), three across (x 58, 200, 340).",
        "Seven screws (3 x 8 mm) sit in round dents.",
        "White print between the bands: caution box at x 173 to 237, y 18 to 41; recycling mark x 153 to 164; approval marks and Canadian text x 82 to 149, y 58 to 76; rating plate x 233 to 303, y 180 to 218; a label for Japan x 266 to 323, y 115 to 142 on Japanese units only. Leave the maker lettering blank.",
        "In truth one piece with both end walls.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("DIMF", "lower line at z 1.5 between the feet"),
        ("EXPL", "piece 25, base, with its screws and feet"),
    ],
    build=[
        "Flat sheet, 30 slots cut through.",
        "Raise the five bands.",
        "Press the seven dents.",
        "Fold up both ends (see case_walls).",
    ],
    unknown=["sheet thickness", "depth of the dents"],
)
P.part(
    "foot",
    "Foam foot",
    "foot",
    dict(dia=drw(15.0, "LIST", "42: FOOT PORON BLACK, dia 15 x 3t", 0.2), h=FOOT),
    dims=dict(full_thickness=drw(3.0, "LIST", "3t; the front drawing shows 2.0 of it, so 1 mm is pressed or sunk", 0.3)),
    look=dict(type="foot"),
    material="microcellular foam (Poron), self-adhesive",
    colour="#0f0f10",
    finish="matt",
    refs=[("LIST", "piece 42, four of them"), ("DIMF", "width and height"), ("UNDER", "four round feet")],
    build=["Flat disc with a sharp edge."],
)
CROSS = lambda s, top, deep=0.8: [
    dict(box=[s, s * 0.24, 3], at=[0, 0, top - deep], cut=True),
    dict(box=[s * 0.24, s, 3], at=[0, 0, top - deep], cut=True),
]
P.part(
    "screw_flat",
    "Countersunk screw of the top panel",
    "screw",
    dict(dia=drw(5.0, "LIST", "47: head dia 5, L 8", 0.3), h=est(1.6, "countersunk head as deep as the sheet", 0.4)),
    dims=dict(
        dish_dia=photo(7.0, "JOGP", "the sheet dips toward the head; outer edge of the dark ring", 0.8),
        length=drw(8, "LIST", "L 8", 0.2),
    ),
    profile=dict(
        what="flat head",
        rz=[[0, 0], [1.4, 0], [2.4, 1.2], [2.5, 1.6], [0, 1.6]],
        c="est",
        src="LIST",
        tol=0.3,
        solids=[dict(rz=[[0, 0], [1.4, 0], [2.4, 1.2], [2.5, 1.6], [0, 1.6]])] + CROSS(2.8, 1.6),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#121213",
    finish="black, slightly glossy",
    detail=[
        "Fourteen of them: ten in the top face, two in the front wall, two in the rear wall.",
        "The sheet is dished round each head, so the head lies flush.",
    ],
    refs=[
        ("LIST", "piece 47, 14 pieces"),
        ("JOGP", "one beside the jog"),
        ("DECKCHG", "one at the left edge, in the gap of the printed frame"),
        ("TOPU", "all ten of the top"),
    ],
    build=["Dish the sheet 7 mm wide, head flush, cross recess."],
    unknown=["how deep the dish is"],
)
P.part(
    "screw_case",
    "Pan head screw of the walls and ends, 2.6 x 8 mm",
    "screw",
    dict(dia=photo(5.0, "ENDL", "head width on the straight photo of the left end", 0.4), h=est(1.8, "usual pan head", 0.4)),
    dims=dict(thread_dia=drw(2.6, "LIST", "58: BTB 2.6 x 8", 0.1), length=drw(8, "LIST", "58: BTB 2.6 x 8", 0.2)),
    profile=dict(
        what="low round head",
        rz=[[0, 0], [2.5, 0], [2.4, 0.8], [1.8, 1.5], [0.9, 1.8], [0, 1.8]],
        c="est",
        src="ENDL",
        tol=0.4,
        solids=[dict(rz=[[0, 0], [2.5, 0], [2.4, 0.8], [1.8, 1.5], [0.9, 1.8], [0, 1.8]])] + CROSS(2.6, 1.8, 0.9),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[
        ("LIST", "piece 58, 20 pieces"),
        ("ENDL", "four across the left end"),
        ("REARP", "along the lower edge of the rear wall"),
    ],
    build=["Low round head with a cross recess."],
)
P.part(
    "screw_base",
    "Pan head screw of the base and the sockets, 3 x 8 mm",
    "screw",
    dict(dia=photo(5.6, "UNDER", "head width", 0.6), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(thread_dia=drw(3.0, "LIST", "52: PTB 3 x 8", 0.1), length=drw(8, "LIST", "52: PTB 3 x 8", 0.2)),
    profile=dict(
        what="low round head",
        rz=[[0, 0], [2.8, 0], [2.7, 0.9], [2.0, 1.7], [1.0, 2.0], [0, 2.0]],
        c="est",
        src="UNDER",
        tol=0.4,
        solids=[dict(rz=[[0, 0], [2.8, 0], [2.7, 0.9], [2.0, 1.7], [1.0, 2.0], [0, 2.0]])] + CROSS(3.0, 2.0, 1.0),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[("LIST", "piece 52"), ("UNDER", "seven in the base"), ("REAR2", "beside the switch and the clamp")],
    build=["Low round head with a cross recess."],
    unknown=["which of the rear screws are 3 mm and which 2.6 mm"],
)

# ---- 4. knobs --------------------------------------------------------------------------------------------------------------
STRIP = "#e9e6dc"


def flutes(n, r, dia, z0, z1, first=0.0):
    return [
        dict(
            cyl=[dia, z1 - z0],
            at=[
                round(r * math.sin(math.radians(first + 360 * i / n)), 3),
                round(-r * math.cos(math.radians(first + 360 * i / n)), 3),
                z0,
            ],
            cut=True,
        )
        for i in range(n)
    ]


def pointer(wide, r_low, z0, r_top, z1, inner, rise):
    """white rib: up the side and over the top, toward the rear edge"""
    lean = r_low - r_top
    return [
        dict(
            side=[
                [-r_low - 0.12, z0],
                [-r_top - 0.12, z1 - 1.2],
                [-r_top + 0.9, z1 + rise],
                [-inner, z1 + rise],
                [-inner, z1 - 0.4],
                [-r_top + 1.2, z1 - 2.0],
                [-r_low + 1.2, z0],
            ],
            w=wide,
            colour=STRIP,
        )
    ]


def knob(id, name, rz, flute, point, colour, finish, refs, number, qty, size, dims, detail, build, unknown=(), extra=(), **look):
    P.part(
        id,
        name,
        look.pop("kind", "knob"),
        size,
        look=dict(dict(type="knob", style="knob_pointer fluted", cap_color=colour, body_color=colour, ribs=12), **look),
        dims=dims,
        profile=dict(
            kind="revolve",
            rz=rz,
            base="top face",
            c="drw",
            src="M35F",
            tol=0.2,
            solids=[dict(rz=rz)] + flute + point + list(extra),
        ),
        material="plastic with a rubber-like skin",
        colour=colour,
        finish=finish,
        maker_part=number,
        detail=detail,
        motion=dict(
            kind="rotate", axis="z", range_deg=drw(300, "DIM", "the words MIN and MAX stand at 150 degrees to each side", 5)
        ),
        mount="push fit on a 6 mm D shaft (spare potentiometers of the same maker show it)",
        refs=refs,
        build=build,
        unknown=list(unknown) + ["shaft bore"],
    )


RZ = [[0, 1.1], [6.81, 1.1], [6.76, 2.6], [5.5, 2.75], [5.24, 19.5], [4.6, 20.5], [4.2, 20.95], [0, 21.2]]
for id, name, colour, number, qty, extra_ref in (
    ("knob_black", "Fluted knob, black (FX, HI, MID, LOW)", "#1c1c1e", "412510032008P", 14, ("EFXP", "four FX knobs close up")),
    (
        "knob_grey",
        "Fluted knob, grey (MIC, PHONES, LINE TO MASTER, FILTER)",
        "#5b5c5f",
        "941412005100P",
        5,
        ("DECKCHG", "PHONES knob close up"),
    ),
):
    knob(
        id,
        name,
        RZ,
        flutes(12, 5.85, 1.7, 3.2, 20.2, 15),
        pointer(1.04, 5.5, 2.7, 5.0, 21.2, 2.5, 0.55),
        colour,
        "satin, white pointer rib",
        [
            ("M35F", "side profile"),
            ("DIM", "plan with flange, flutes and pointer"),
            extra_ref,
            ("KNOBG", "the same shape as a spare part"),
        ],
        number,
        qty,
        dict(
            dia=drw(11.0, "M35F", "body at the foot", 0.2),
            skirt_dia=T["F4431"].w,
            h=drw(21.2, "M35F", "top of the cap; the pointer rises to 21.78", 0.15),
            top_dia=drw(9.0, "DIM", "F4430 flat top", 0.1),
        ),
        dict(
            underside_above_panel=drw(1.1, "M35F", "lower edge of the flange"),
            flange_top=drw(2.6, "M35F", "upper edge of the flange"),
            pointer_w=drw(1.04, "DIM", "width of the rib"),
            pointer_len=drw(4.2, "DIM", "from the edge to 2.5 mm from the centre", 0.3),
            pointer_rises_above_cap=drw(0.58, "M35F", "21.78 to 21.2"),
            flute_count=drw(12, "DIM", "counted", 0),
            flute_w=est(1.7, "read by eye on the plan", 0.4),
            flute_depth=drw(0.45, "DIM", "between the outer and the inner edge", 0.15),
        ),
        [
            "Twelve flutes from the flange to the top edge.",
            "White rib from the flange up the side, over the edge and 2.7 mm onto the top.",
        ],
        ["Revolve the profile.", "Cut 12 round flutes at 30 degrees.", "Add the white rib."],
    )
RZW = [[0, 0.4], [7.0, 0.4], [6.9, 3.1], [6.6, 3.4], [5.4, 3.6], [5.3, 6.0], [4.75, 15.0], [4.45, 16.1], [3.9, 16.6], [0, 16.6]]
knob(
    "knob_white_top",
    "Fluted knob with a white top (LEVEL)",
    RZW,
    flutes(12, 5.7, 1.7, 3.8, 15.2, 15),
    pointer(1.0, 5.4, 3.5, 4.75, 16.6, 0.0, 0.15),
    "#1c1c1e",
    "satin black body, white disc on top, white pointer",
    [
        ("REARP", "side by side with the taller knobs"),
        ("M35F", "side profile, drawn too tall"),
        ("DIM", "plan"),
        ("KNOBW", "the spare part itself"),
        ("REAR2", "from behind"),
    ],
    "00D9587045709",
    2,
    dict(
        dia=photo(10.7, "REARP", "body at the foot against the flange", 0.4),
        skirt_dia=drw(14.0, "M35F", "flange", 0.1),
        h=photo(
            16.6,
            "HERO+REARP",
            "HERO 16.1 to 16.5, rear photo 17.2 beside the 21.2 mm knobs; the manual draws it 21.2, which no photo shows",
            0.7,
        ),
        top_dia=photo(9.3, "REARP", "body at the upper edge", 0.4),
    ),
    dict(
        underside_above_panel=photo(0.4, "HERO+REARP", "flange top 3.4 less the 3.0 mm flange", 0.5),
        flange_top=photo(3.4, "HERO", "flange edge laid flat; the manual draws 4.3", 0.4),
        white_disc_dia=photo(7.7, "HERO", "white disc laid flat", 0.3),
        pointer_w=drw(1.0, "DIM", "width of the line"),
        flute_count=drw(12, "DIM", "counted", 0),
    ),
    [
        "White insert fills the top.",
        "The white line runs from the flange to the disc.",
        "It ends about 4.6 mm lower than the other knobs beside it.",
        "The flange is 3 mm high, twice as high as on the other knobs.",
    ],
    ["Revolve the profile.", "Cut 12 flutes.", "White disc on top and white line."],
    extra=[dict(cyl=[7.7, 0.15], at=[0, 0, 16.55], colour="#f1f1ef")],
    cap_color="#f1f1ef",
)
RZM = [
    [0, 1.1],
    [8.3, 1.1],
    [8.24, 2.6],
    [6.9, 3.4],
    [6.47, 13.5],
    [6.32, 15.5],
    [6.04, 17.5],
    [5.66, 19.5],
    [5.03, 20.5],
    [4.5, 21.0],
    [0, 21.2],
]
knob(
    "knob_master",
    "Large fluted knob (MASTER)",
    RZM,
    flutes(12, 7.2, 2.0, 3.8, 20.0, 15),
    pointer(1.1, 6.95, 2.8, 5.3, 21.2, 2.6, 0.5),
    "#1c1c1e",
    "satin black, white pointer rib",
    [("M35F", "side profile"), ("DIM", "plan"), ("KNOBL", "the spare part itself"), ("LTMP", "on the unit")],
    "412510031005P",
    1,
    dict(
        dia=drw(13.8, "M35F", "body at the foot", 0.2),
        skirt_dia=drw(16.6, "DIM", "flange", 0.1),
        h=drw(21.2, "M35F", "top of the cap; the pointer rises to 21.8", 0.15),
        top_dia=drw(9.1, "DIM", "flat top", 0.2),
    ),
    dict(
        underside_above_panel=drw(1.1, "M35F", "lower edge of the flange"),
        flange_top=drw(2.6, "M35F", "upper edge of the flange"),
        pointer_w=drw(1.1, "DIM", "width of the rib"),
        pointer_len=drw(3.6, "DIM", "from the edge inward", 0.4),
        flute_count=drw(12, "DIM", "counted", 0),
    ),
    ["The body leans in from 13.8 to 10 mm and ends in a soft shoulder.", "Twelve flutes, white rib over the edge."],
    ["Revolve the profile.", "Cut 12 flutes.", "Add the rib."],
)
RZP = [[0, 1.1], [6.94, 1.1], [6.85, 2.8], [5.9, 3.1], [5.5, 14.0], [5.1, 17.8], [4.4, 19.3], [3.55, 19.7], [0, 19.7]]
P.part(
    "knob_pan",
    "Small fluted knob with a wide pointer (PAN)",
    "knob",
    dict(
        dia=photo(11.8, "ENDL", "body at the foot", 0.4),
        skirt_dia=T["F1215"].w,
        h=photo(19.7, "ENDL", "beside the two grey knobs of 21.2 mm on the straight photo of the left end", 0.5),
        top_dia=drw(7.1, "DIM", "flat top", 0.1),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#19191b", body_color="#19191b", ribs=12),
    dims=dict(
        underside_above_panel=est(1.1, "as on the other knobs", 0.3),
        flange_top=photo(2.9, "ENDL", "upper edge of the flange", 0.3),
        pointer_w=drw(1.0, "DIM", "width of the line"),
        pointer_len=drw(5.9, "DIM", "from the edge to the centre", 0.2),
        flute_count=drw(12, "DIM", "counted", 0),
    ),
    profile=dict(
        kind="revolve",
        rz=RZP,
        base="top face",
        c="photo",
        src="ENDL",
        tol=0.5,
        solids=[dict(rz=RZP)] + flutes(12, 6.2, 1.5, 3.4, 17.5, 15) + pointer(1.0, 5.9, 3.1, 4.4, 19.7, 0.0, 0.1),
    ),
    material="ABS plastic",
    colour="#19191b",
    finish="satin black, white line",
    maker_part="00D9587012907",
    detail=[
        "Twelve flutes; the white line runs from the centre over the edge and down the side.",
        "The rear drawing shows this knob up to 0.9 mm wider near its top than the photo; the photo is used.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=drw(300, "DIM", "as on the other knobs", 5), detent="click in the middle (est)"
    ),
    mount="push fit on a 6 mm D shaft",
    refs=[
        ("ENDL", "side view beside the grey knobs"),
        ("DIM", "plan"),
        ("LTMP", "from above"),
        ("DECKCHG", "part of it at the upper edge"),
    ],
    build=["Revolve the profile.", "Cut 12 flutes.", "White line."],
    unknown=["shaft bore"],
)
RZS = [[0, 2.2], [6.97, 2.2], [6.33, 12.5], [6.0, 13.2], [5.4, 13.5], [0, 13.5]]
P.part(
    "sel_knob",
    "SEL. encoder knob, turn and push",
    "encoder",
    dict(
        dia=drw(14.0, "M35F", "foot of the knob", 0.1),
        h=drw(13.5, "M35F", "top above the top face", 0.15),
        top_dia=drw(10.9, "DIM", "circle of the flat top", 0.2),
        ring_dia=T["F2343"].w,
    ),
    dims=dict(
        opening_dia=T["F2343"].w,
        underside_above_panel=drw(2.2, "M35F", "the knob hovers above the panel", 0.15),
        notch_count=drw(20, "DIM", "counted", 1),
        notch_w=est(1.2, "read by eye on the plan", 0.3),
        notch_depth=drw(0.7, "DIM", "between the two outer circles", 0.2),
        shaft_dia=est(6.0, "usual encoder shaft", 0.5),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#1a1a1b", ribs=20),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3, 0], [3, 2.2]] + RZS[1:],
        base="top face",
        c="drw",
        src="M35F",
        tol=0.2,
        solids=[dict(cyl=[6, 3])] + [dict(rz=RZS)] + flutes(20, 7.0, 1.2, 1.5, 12.0),
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, no pointer",
    maker_part="941412003130P",
    detail=["Twenty narrow notches round the side.", "It stands in a round hole 16 mm wide; a dark gap runs round it."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("M35F", "side profile"), ("DIM", "plan"), ("NAVP", "on the unit"), ("HERO", "at an angle")],
    build=["Revolve the profile.", "Cut 20 notches.", "Hole of 16 mm in the sheet."],
    unknown=["detents per turn"],
)

# ---- 5. keys ---------------------------------------------------------------------------------------------------------------
# heights above the top face: read on the solved photos (zoom sweeps), not from the drawing, which draws every key 2.0 high
KH = dict(
    big=1.9,
    cue=1.9,
    shift=2.2,
    deck=1.3,
    fx_on=1.3,
    chg=2.4,
    ch_cue=2.2,
    transport=2.3,
    sync=2.3,
    round=2.0,
    vinyl=1.0,
    brown=1.5,
    nav_round=1.2,
    black=1.8,
    nav=2.0,
    bend=1.0,
    cf=2.3,
)
LIT_OFF = "#c3ccd3"


def high(k, tol=0.3):
    return photo(
        KH[k],
        "HERO",
        "key print laid flat at this height on the solved photo; the manual draws "
        + ("it 1.0 high" if k == "bend" else "the keys 2.0 high"),
        tol,
    )


def key(id, name, inner, outer, k, refs, colour=LIT_OFF, light=None, r=None, legend="black print", **kw):
    a, b = T[outer], T[inner]
    hh = KH[k]
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=high(k), corner_r=r if r is not None else drw(0.5, "DIM", f"{inner}.r", 0.2)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=drw(1.0, "DIM", f"{outer}.r", 0.2),
            top_edge_r=est(0.5, "read by eye on the close-ups", 0.2),
        ),
        profile=dict(
            what="rounded block, sides upright, top edge rounded",
            inset=[[0, 0], [0, hh - 0.5], [0.15, hh - 0.15], [0.5, hh]],
            c="photo",
            src="HERO",
            tol=0.3,
        ),
        look=dict(
            type="button",
            style=kw.pop("style", "rubber backlit"),
            hole=dict(w=plain(a.w), d=plain(a.h)),
            **({"light": light} if light else {}),
        ),
        material=kw.pop("material", "translucent silicone rubber"),
        colour=colour,
        finish=f"soft matt, {legend}",
        light=(
            dict(colour=light, where="the whole key glows from inside, brighter at its edges; the print stays black")
            if light
            else None
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a contact or tact switch", 0.4)),
        detail=(
            [f"Off, the key is a pale blue-grey ({colour}) and looks milky; on, it takes the colour of its light."]
            if light
            else []
        )
        + kw.pop("detail", []),
        refs=refs,
        build=["Rounded block with a soft top edge.", "Opening in the sheet 0.5 mm wider all round."] + kw.pop("build", []),
        **kw,
    )


AMBER, RED, GREEN = "#ff9d1e", "#ff2d3c", "#a8e020"
key(
    "key_efx",
    "EFX.1 to EFX.4 key",
    "F6499",
    "F6500",
    "big",
    [("DIM", "plan"), ("EFXP", "close up"), ("FLAT", "lit amber and green")],
    light=AMBER,
    maker_part="941411101640P",
)
key(
    "key_ducking",
    "DUCKING key",
    "F6501",
    "F6502",
    "big",
    [("DIM", "plan"), ("FLAT", "lit green"), ("HERO2", "at an angle")],
    light=GREEN,
    maker_part="941411101630P",
)
key(
    "key_loop",
    "LOOP IN, LOOP OUT and AUTO LOOP key",
    "F4098",
    "F4100",
    "big",
    [("DIM", "plan"), ("AUTOLOOP", "AUTO LOOP close up, lit red"), ("FLAT", "lit")],
    light=AMBER,
)
key(
    "key_cue_n",
    "CUE 1 to CUE 4 key",
    "F4092",
    "F4094",
    "cue",
    [("DIM", "plan"), ("CUEP", "close up"), ("AUTOLOOP", "two of them lit red")],
    light=AMBER,
)
key(
    "key_shift",
    "SHIFT key",
    "F2346",
    "F4101",
    "shift",
    [("DIM", "plan"), ("SHIFTP", "close up"), ("JOGP", "at an angle")],
    colour="#e9e3d6",
    material="silicone rubber",
    style="rubber",
    detail=["Cream white and never lit."],
)
key(
    "key_deck",
    "Deck C and deck D key of the mixer",
    "F5371",
    "F5370",
    "deck",
    [("DIM", "plan"), ("FLAT", "lit red"), ("MIXP", "on the unit")],
    light=RED,
)
key(
    "key_deck_chg",
    "DECK CHG. key (A, B, C, D)",
    "F6272",
    "F6270",
    "chg",
    [("DIM", "plan"), ("DECKCHG", "close up"), ("FLAT", "lit")],
    light=AMBER,
    maker_part="941411101600P, 941411101610P",
)
key(
    "key_ch_cue",
    "Channel CUE key",
    "F5357",
    "F1211",
    "ch_cue",
    [("DIM", "plan"), ("JOGP", "at an angle"), ("FLAT", "lit amber")],
    light=AMBER,
    maker_part="941411101620P",
)
key(
    "key_fx_on",
    "FX ON 1 and 2 key",
    "F5345",
    "F1214",
    "fx_on",
    [("DIM", "plan"), ("FLAT", "lit"), ("MIXP", "on the unit")],
    light=AMBER,
)
key(
    "key_transport",
    "CUE key of the deck",
    "F4118",
    "F4119",
    "transport",
    [("DIM", "plan"), ("FLAT", "lit red"), ("HERO", "at an angle")],
    light=RED,
    maker_part="941411101590P",
)
key(
    "key_play",
    "PLAY/PAUSE key",
    "F4118",
    "F4119",
    "transport",
    [("DIM", "plan"), ("FLAT", "lit green"), ("HERO", "at an angle")],
    light=GREEN,
    maker_part="941411101590P",
)
key(
    "key_cf_mode",
    "CF MODE key",
    "F5356",
    "F1210",
    "cf",
    [("DIM", "plan"), ("JOGP", "at an angle"), ("NAVP", "on the unit")],
    colour="#161617",
    material="silicone rubber",
    legend="white print",
    style="rubber",
)
key(
    "key_sync",
    "SYNC key",
    "F4115",
    "F4114",
    "sync",
    [("DIM", "plan"), ("FLAT", "lit amber"), ("HERO", "at an angle")],
    light=AMBER,
    r=drw(4.0, "DIM", "half round ends", 0.1),
    maker_part="941411101650P",
)


def round_key(id, name, dia, hole, k, refs, colour, light=None, **kw):
    hh, r = KH[k], float(dia) / 2
    rz = [[0, 0], [r, 0], [r, hh - 0.4], [r - 0.12, hh - 0.12], [r - 0.4, hh], [0, hh]]
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=high(k)),
        dims=dict(opening_dia=hole, top_edge_r=est(0.4, "read by eye on the close-ups", 0.2)),
        profile=dict(kind="revolve", rz=rz, base="top face", c="photo", src="HERO", tol=0.3),
        look=dict(type="button", style="rubber round", hole_dia=plain(hole), **({"light": light} if light else {})),
        material=kw.pop("material", "translucent silicone rubber" if light else "silicone rubber"),
        colour=colour,
        finish="soft matt" + (", black print" if light else ", no print"),
        light=dict(colour=light, where="the whole key glows from inside; the print stays black") if light else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key", 0.4)),
        refs=refs,
        build=["Low cylinder with a soft top edge.", "Round opening 0.5 mm wider all round."],
        **kw,
    )


round_key(
    "key_round_lit",
    "KEY LOCK key",
    T["F2287"].w,
    T["F2347"].w,
    "round",
    [("DIM", "plan"), ("DECKCHG", "KEY LOCK close up"), ("FLAT", "lit amber")],
    LIT_OFF,
    AMBER,
)
round_key(
    "key_round_vinyl",
    "VINYL MODE key",
    T["F2287"].w,
    T["F2347"].w,
    "vinyl",
    [("DIM", "plan"), ("JOGP", "beside the jog"), ("FLAT", "lit amber")],
    LIT_OFF,
    AMBER,
)
round_key(
    "key_round_brown",
    "SAMP. and CUE 5-8 key",
    T["F2319"].w,
    T["F4134"].w,
    "brown",
    [("DIM", "plan"), ("SAMPP", "SAMP. key close up"), ("JOGP", "CUE 5-8 key")],
    "#55484a",
    detail=["Warm grey-brown rubber, never lit; the lamp beside it lights."],
)
round_key(
    "key_nav_round",
    "BROWSE, SAMPLE, EFX and RECORD key",
    T["F2290"].w,
    T["F5355"].w,
    "nav_round",
    [("DIM", "plan"), ("JOGP", "four of them"), ("NAVP", "on the unit")],
    "#55484a",
    detail=["Warm grey-brown rubber, never lit."],
)


def around(o, k, cx, cy):
    """opening round a key as the maker draws it (o), or the key's outline (k) stretched to the size of that opening; seen from (cx, cy)"""
    if "pts" in T[o].d:
        pts = [[float(p[0]), float(p[1])] for p in T[o].pts]
    else:
        fx, fy = float(T[o].w) / float(T[k].w), float(T[o].h) / float(T[k].h)
        pts = [
            [float(T[o].x) + (float(p[0]) - float(T[k].x)) * fx, float(T[o].y) + (float(p[1]) - float(T[k].y)) * fy]
            for p in T[k].pts
        ]
    pts = simplify([[round(x - cx, 2), round(y - cy, 2)] for x, y in pts], 0.05)
    return pts[:-1] if pts[0] == pts[-1] else pts


def shaped(id, name, inner, outer, k, refs, cx, cy, **kw):
    """a rubber key with its own outline, drawn round its middle"""
    a, b, hh = T[outer], T[inner], KH[k]
    pts = simplify([[round(float(p[0]) - cx, 2), round(float(p[1]) - cy, 2)] for p in b.pts], 0.04)
    pts = pts[:-1] if pts[0] == pts[-1] else pts
    small = [[round(p[0] * (1 - 0.7 / float(b.w)), 2), round(p[1] * (1 - 0.7 / float(b.h)), 2)] for p in pts]
    P.part(
        id,
        name,
        "button",
        dict(w=b.w, d=b.h, h=high(k)),
        dims=dict(opening_w=a.w, opening_d=a.h, top_edge_r=est(0.4, "read by eye on the close-ups", 0.2)),
        profile=dict(
            what="outline seen from above, pulled up; the opening in the sheet has the same shape 0.5 mm further out (look.opening_xy; opening_w and opening_d are only its overall size)",
            c="drw",
            src="DIM",
            tol=0.15,
            solids=([dict(xy=pts, h=2.0, at=[0, 0, -2.0])] if k == "bend" else [])
            + [dict(xy=pts, h=round(hh - 0.3, 2)), dict(xy=small, h=0.3, at=[0, 0, round(hh - 0.3, 2)])],
        ),
        look=dict(type="button", style="rubber", cap_color="#161617", opening_xy=around(outer, inner, cx, cy)),
        material="silicone rubber",
        colour="#161617",
        finish="soft matt black, white print",
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key", 0.4)),
        refs=refs,
        build=["Pull the outline up, soften the top edge.", "Cut the opening with the same outline, 0.5 mm larger all round."],
        **kw,
    )


mid = lambda f: (float(T[f].x), float(T[f].y))
NAV = [("DIM", "plan"), ("NAVP", "on the unit"), ("JOGP", "BACK and FWD at an angle")]
for id, name, i, o in (
    ("key_load_l", "LOAD A/C key", "F5360", "F2369"),
    ("key_load_r", "LOAD B/D key", "F5364", "F5363"),
    ("key_back", "BACK key", "F5362", "F5361"),
    ("key_fwd", "FWD key", "F5366", "F5365"),
):
    shaped(
        id, name, i, o, "nav", NAV, *mid(i), detail=["A block with one corner cut away in a quarter circle round the SEL. knob."]
    )
DREF = [("DIM", "plan"), ("AUTOLOOP", "both keys close up")]
shaped("key_minus", "- key beside AUTO LOOP", "F4102", "F4104", "black", DREF, *mid("F4102"), detail=["Half round on the left."])
shaped("key_plus", "+ key beside AUTO LOOP", "F4105", "F4107", "black", DREF, *mid("F4105"), detail=["Half round on the right."])
BREF = [("DIM", "plan"), ("JOGP", "PITCH BEND keys at an angle")]
shaped(
    "key_bend_minus",
    "PITCH BEND - key",
    "F4082",
    "F4108",
    "bend",
    BREF,
    *mid("F4082"),
    detail=["Half round on the left; stands in the oval dish."],
)
shaped(
    "key_bend_plus",
    "PITCH BEND + key",
    "F4109",
    "F4111",
    "bend",
    BREF,
    *mid("F4109"),
    detail=["Half round on the right; stands in the oval dish."],
)

# ---- 6. jogs, faders, meter, lamps, switch ---------------------------------------------------------------------------------
JX, JY = mid("F2348")
RING = [
    [0, 0],
    [55.2, 0],
    [55.16, 2.4],
    [53.6, 5.0],
    [51.6, 5.3],
    [51.45, 5.7],
    [50.2, 7.7],
    [49.9, 8.2],
    [48.6, 9.2],
    [46.3, 13.2],
    [45.65, 14.7],
    [45.5, 15.2],
    [45.2, 15.4],
    [43.2, 15.4],
    [43.0, 15.0],
    [0, 15.0],
]
CORE = [[0, 0.1], [49.3, 5.6], [49.1, 8.0], [47.9, 9.1], [45.7, 13.0], [45.0, 14.7], [44.5, 14.9], [0, 14.9]]
Q = lambda i, back=False: [list(p[:2]) for p in (T[i].pts[::-1] if back else T[i].pts)]
LEAF = (
    Q("F3335")
    + Q("F3396")
    + Q("F3602", True)
    + Q("F3393")
    + Q("F3344")
    + Q("F3343")
    + Q("F3341")
    + Q("F3340")
    + Q("F3599", True)
    + Q("F3337")
    + [[87.81, 122.66]]
)
LEAF = simplify([[round(float(a) - JX, 2), round(float(b) - JY, 2)] for a, b in LEAF], 0.06)
spin = lambda L, a: [[round(x * math.cos(a) - y * math.sin(a), 2), round(x * math.sin(a) + y * math.cos(a), 2)] for x, y in L]
DIMP = [-7.85, -17.76]
balls = [
    dict(
        ball=5.07,
        at=[round(50.25 * math.sin(math.radians(a + 45 * k)), 3), round(-50.25 * math.cos(math.radians(a + 45 * k)), 3), 7.55],
        cut=True,
    )
    for k in range(8)
    for a in DIMP
]
P.part(
    "jog_rim",
    "Jog wheel: rim with finger relief",
    "jog",
    dict(
        dia=drw(110.4, "DIMF", "outer edge at the foot", 0.2),
        top_dia=drw(90.4, "DIMF", "top edge", 0.3),
        h=drw(15.4, "DIMF", "top edge above the top face", 0.15),
    ),
    dims=dict(
        opening_dia=T["F2348"].w,
        foot_ring_h=drw(5.0, "DIMF", "height of the outer ring", 0.1),
        ledge_outer_dia=T["F2374"].w,
        ledge_inner_dia=T["F2321"].w,
        plate_edge_dia=T["F2324"].w,
        leaf_count=drw(8, "DIM", "counted", 0),
        leaf_depth=est(0.5, "thin dark edge on the close-ups", 0.3),
        dimple_count=drw(16, "DIM", "eight pairs", 0),
        dimple_dia=drw(3.5, "DIM", "long axis of the drawn ellipse", 0.15),
        dimple_depth=est(0.7, "soft shade on the close-ups", 0.3),
        dimple_first_deg=[
            drw(-7.85, "DIM", "from the rear edge, clockwise", 0.3),
            drw(-17.76, "DIM", "the second of the pair", 0.3),
        ],
    ),
    profile=dict(
        kind="revolve",
        rz=RING,
        base="top face",
        c="drw",
        src="DIMF",
        tol=0.2,
        solids=[dict(rz=RING)]
        + [dict(xy=spin(LEAF, math.radians(45 * k)), h=12, at=[0, 0, 6.2], cut=True) for k in range(8)]
        + [dict(rz=CORE)]
        + balls,
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact",
        top_finish="dark metal",
        top_color="#2b2a29",
        rim_color="#1a1a1b",
        hub_color="#2b2a29",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin; the outer ring at the foot is a little glossier",
    maker_part="941412004120P",
    detail=[
        "A low outer ring (110.4 mm wide, 5 mm high) with a sloping edge, then a narrow ledge, then the wheel wall that leans in to 90.4 mm at the top.",
        "The wall carries eight curved leaf shapes, each with its tail over the head of the next, sunk about half a millimetre.",
        "Between them eight pairs of round dimples 3.5 mm wide.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the metal plate feels touch (vinyl mode)"),
    refs=[
        ("DIMF", "side profile"),
        ("DIM", "plan with leaves and dimples"),
        ("JOGP", "at an angle"),
        ("JOGSHOP", "the spare part itself"),
        ("ENDL", "side view"),
    ],
    build=[
        "Revolve the profile.",
        "Sink the leaf outline (profile.solids, the xy shape) eight times at 45 degrees.",
        "Press the 16 dimples.",
        "Lay the plate and the white ring into the top.",
    ],
    unknown=["whether the outer ring turns with the wheel", "true depth of the leaves and dimples", "weight"],
)
P.part(
    "jog_plate",
    "Jog wheel: touch plate with the white ring",
    "jog",
    dict(
        dia=drw(86.0, "DIM", "inside the top edge, F2329 and half a millimetre", 0.6),
        h=est(0.5, "thin plate let into the rim", 0.3),
    ),
    dims=dict(
        white_ring_outer=T["F2293"].w,
        white_ring_inner=T["F2294"].w,
        plate_level_above_panel=drw(15.0, "DIMF", "thick line below the top edge", 0.3),
    ),
    profile=dict(
        what="flat disc, the white ring printed or let in flush",
        c="drw",
        src="DIM",
        tol=0.3,
        solids=[
            dict(cyl=[86.0, 0.4]),
            dict(cyl=[84.98, 0.45], colour="#efefef"),
            dict(cyl=[80.98, 0.5], colour="#2e2d2c", metal=True),
        ],
    ),
    look=dict(type="jog_plate"),
    material="metal sheet (est)",
    colour="#2e2d2c",
    finish="dark, fine sand-like grain, slightly metallic; pure white ring 2 mm wide",
    detail=["No print in the middle.", "The white ring is not lit."],
    refs=[("DIM", "white ring, inner and outer edge"), ("JOGSHOP", "plate and ring close up"), ("JOGP", "at an angle")],
    build=["Flat disc.", "White ring 81.0 to 85.0 mm wide, flush."],
    unknown=["plate material and thickness"],
)
CAPW = [[-10.25, 1.4], [10.25, 1.4], [10.0, 14.6], [9.4, 15.4], [-9.4, 15.4], [-10.0, 14.6]]
CAPN = [[-5.49, 1.4], [5.49, 1.4], [4.3, 12.8], [4.0, 14.6], [3.2, 15.4], [-3.2, 15.4], [-4.0, 14.6], [-4.3, 12.8]]


def cap(id, name, wide, narrow, sw, sd, hh, line, refs, number, look, detail, travel):
    body = dict(side=narrow, w=sw - 0.02, within=dict(pts=wide, d=sd + 2))
    lift = [[round(x * 1.006 + (0.05 if x > 0 else -0.05), 2), round(z + 0.06, 2) if z > 5 else z] for x, z in wide]
    white = dict(
        side=[[-line / 2, 1.5], [line / 2, 1.5], [line / 2, hh + 1], [-line / 2, hh + 1]], w=sw + 2, within=dict(pts=lift, d=sd)
    )
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=drw(sw, "DIM", "plan, long side", 0.15),
                d=drw(sd, "DIM", "plan, short side", 0.15),
                h=drw(hh, "DIMF", "top of the cap above the top face", 0.25),
                color="#1a1a1c",
                line=True,
                line_color="#efefef",
            )
        ),
        dims=dict(
            underside_above_panel=drw(1.4, "DIMF", "lower edge of the cap"),
            top_w=drw(2 * abs(wide[3][0]), "DIMF", "long side at the top", 0.3),
            top_d=drw(2 * abs(narrow[4][0]) if len(narrow) > 6 else sd - 2, "DIMF", "short side at the top", 0.4),
            line_w=drw(line, "DIM", "white line", 0.15),
        ),
        profile=dict(
            kind="two outlines",
            what="long side seen from the front (pts), short side seen from the end (side); heights from the top face",
            wide=wide,
            narrow=narrow,
            c="drw",
            src="DIMF",
            tol=0.25,
            solids=[body, dict(white, colour="#efefef")],
        ),
        look=dict(type=look),
        material="plastic with a soft skin",
        colour="#1a1a1c",
        finish="satin black, white line over the top and down both short sides",
        maker_part=number,
        detail=detail,
        motion=dict(kind="slide", travel_mm=travel),
        mount="push fit on a flat metal lever 4 mm wide (spare faders show it)",
        refs=refs,
        build=["Body that both outlines share.", "White line let into the top, flush."],
    )


cap(
    "fader_cap",
    "Fader cap (both channels and the crossfader)",
    CAPW,
    CAPN,
    20.5,
    11.0,
    15.4,
    1.0,
    [
        ("DIMF", "side profile of the crossfader cap"),
        ("DIM", "plan"),
        ("CAPSHOP", "the spare part itself"),
        ("JOGP", "at an angle"),
    ],
    "00D9587013401",
    "channel_fader",
    [
        "All four sides lean in a little, the long ones more.",
        "The white line runs over the middle of the top and down both short sides.",
    ],
    pub(45, "SPEC"),
)
PW = [[-8.0, 1.4], [8.0, 1.4], [7.6, 13.2], [7.0, 14.0], [-7.0, 14.0], [-7.6, 13.2]]
PN = [
    [-6.5, 1.4],
    [6.5, 1.4],
    [5.2, 6.0],
    [4.2, 12.0],
    [4.0, 13.4],
    [3.4, 14.0],
    [-3.4, 14.0],
    [-4.0, 13.4],
    [-4.2, 12.0],
    [-5.2, 6.0],
]
cap(
    "pitch_cap",
    "Pitch slider cap",
    PW,
    PN,
    16.0,
    13.0,
    14.0,
    0.9,
    [("DIMF", "front outline"), ("DIM", "plan"), ("ENDL", "side view, wider at the foot"), ("HERO", "at an angle")],
    "941412005080P",
    "pitch_fader",
    [
        "Seen from the end the cap is wide at the foot (13 mm) and curves in to about 8 mm at the top.",
        "White line over the middle.",
    ],
    pub(60, "SHEET"),
)
P.part(
    "meter_lens",
    "Level meter lens",
    "lens",
    dict(w=drw(3.1, "DIM", "bar", 0.1), d=drw(43.4, "DIM", "bar", 0.1), h=est(0.3, "lies almost flush in its slit", 0.3)),
    dims=dict(
        opening_w=drw(3.2, "DIM", "slit in the sheet", 0.2),
        opening_d=drw(43.5, "DIM", "slit in the sheet", 0.2),
        leds_below_window_top=est(0.2, "light close under the lens", 0.2),
        fine_ribs=photo(43, "JOGP", "about one rib per millimetre across the bar", 6),
    ),
    look=dict(type="led_meter", style="ribbed window"),
    light=dict(colour="red, amber, amber, green, green, green, green from the rear", count=7),
    material="clear plastic, ribbed across",
    colour="#4a4b4d",
    finish="grey when off, fine ribs across",
    refs=[
        ("DIM", "two bars with fine lines across"),
        ("JOGP", "off, close up"),
        ("FLAT", "lit"),
        ("LIST", "piece 22, two lenses"),
    ],
    build=["Thin bar in a slit, ribs 1 mm apart.", "Seven light fields behind it."],
    unknown=["how the seven fields are split behind the lens"],
)
P.part(
    "lamp",
    "Small round lamp",
    "led",
    dict(dia=drw(2.3, "DIM", "hole", 0.1), h=est(0.2, "the lens ends just inside its hole", 0.3)),
    dims=dict(opening_dia=drw(2.4, "DIM", "hole", 0.15), lens_dia=drw(1.6, "DIM", "inner circle", 0.15)),
    look=dict(type="led", style="round"),
    light=dict(colour="#ff3b30", where="whole lens"),
    material="clear plastic",
    colour="#3a3a3c",
    finish="dark when off",
    refs=[
        ("DIM", "two circles"),
        ("SAMPP", "lamp beside the SAMP. key"),
        ("LIST", "piece 19, six lenses"),
        ("FLAT", "red at SAMP. and CUE 5-8, yellow at AUDIO, green-yellow at VIDEO"),
    ],
    build=["Hole of 2.3 mm with a small lens in it."],
)
P.part(
    "slide_switch",
    "DECK / MASTER slide switch",
    "switch",
    dict(w=T["F5376"].w, d=T["F5376"].h, h=photo(0.4, "JOGP", "frame round the switch", 0.3)),
    dims=dict(
        opening_w=est(12.5, "just inside the frame", 0.4),
        opening_d=est(7.5, "just inside the frame", 0.4),
        slot_w=T["F1213"].w,
        slot_d=T["F1213"].h,
        knob_w=drw(3.9, "DIM", "dark half of the slot", 0.2),
        knob_d=drw(2.7, "DIM", "dark half of the slot", 0.2),
        travel=drw(4.0, "DIM", "half of the slot", 0.3),
        slot_depth=est(2.0, "dark in every photo", 1),
    ),
    profile=dict(
        what="frame with a slit, the ribbed slider at the right (MASTER)",
        c="drw",
        src="DIM",
        tol=0.3,
        solids=[
            dict(xy=hole2(0, 0, 13.0, 8.0), holes=[hole2(0, 0, 8.0, 4.0)], h=0.4),
            dict(box=[8.2, 4.2, 0.4], at=[0, 0, -2.0], colour="#0a0a0a"),
        ]
        + [dict(box=[0.45, 2.7, 1.9], at=[0.35 + 0.8 * i, 0, -1.7], colour="#2a2a2c") for i in range(5)]
        + [dict(box=[3.7, 2.7, 1.6], at=[1.95, 0, -1.7], colour="#19191a")],
    ),
    look=dict(type="switch", style="slide_switch"),
    material="black plastic",
    colour="#19191a",
    finish="satin, ribbed slider",
    motion=dict(kind="slide", travel_mm=drw(4.0, "DIM", "half of the slot", 0.3), positions=["DECK", "MASTER"]),
    refs=[("DIM", "frame, slot and slider"), ("JOGP", "close up"), ("MIXP", "on the unit")],
    build=["Flat frame with a slit 8 x 4 mm.", "Ribbed slider, 3.9 mm wide, a little below the frame."],
    unknown=["depth of the slider below the frame"],
)
P.part(
    "bend_dish",
    "Oval dish under the PITCH BEND keys",
    "other",
    dict(w=T["F4112"].w, d=T["F4112"].h, h=est(0.6, "thin moulded dish", 0.3)),
    dims=dict(
        opening_w=T["F4112"].w,
        opening_d=T["F4112"].h,
        opening_corner_r=drw(6.9, "DIM", "half round ends", 0.1),
        dish_depth=photo(1.3, "HERO", "print-free plate laid flat below the face", 0.4),
        rim_groove=photo(0.7, "HERO", "dark line round the plate", 0.3),
        edge_w=drw(0.7, "DIM", "between the two outlines", 0.15),
    ),
    profile=dict(
        what="oval plate, set below the top face; the opening in the sheet is look.opening_xy",
        c="drw",
        src="DIM",
        tol=0.2,
        solids=[
            dict(
                xy=[[x - 134.8, y - 240.5] for x, y in strip(121.35, 233.55, 148.25, 247.45)],
                holes=[around("F4108", "F4082", 134.8, 240.5), around("F4111", "F4109", 134.8, 240.5)],
                h=0.6,
            ),
            dict(box=[25.0, 11.0, 0.3], at=[0, 0, -1.5], colour="#050505"),
        ],
    ),
    look=dict(type="trim", opening_xy=[[x - 134.8, y - 240.5] for x, y in strip(121.35, 233.55, 148.25, 247.45)]),
    material="black plastic (est)",
    colour="#141415",
    finish="satin black",
    refs=[("DIM", "two oval outlines round both keys"), ("JOGP", "dish and keys at an angle")],
    build=["Oval opening in the sheet, floor about 1.3 mm lower with an opening for each key; both keys stand in it."],
    unknown=["whether the dish is pressed into the sheet or a plate of its own"],
)

# ---- 7. sockets and wall pieces --------------------------------------------------------------------------------------------
HEX = [[round(8.08 * math.cos(math.radians(60 * i)), 2), round(8.08 * math.sin(math.radians(60 * i)), 2)] for i in range(6)]
P.part(
    "jack_635",
    "6.35 mm jack with washer and nut",
    "socket",
    dict(dia=R["F2808"].w, protrude=pub(8.0, "DIM", "8.0 written at the rear and at the front")),
    dims=dict(
        washer_dia=R["F2808"].w,
        nut_across_corners=drw(16.2, "M35R", "hexagon", 0.2),
        nut_across_flats=drw(14.0, "M35R", "hexagon", 0.2),
        bush_dia=R["F2807"].w,
        ring_dia=R["F2794"].w,
        hole_dia=R["F2789"].w,
        washer_h=est(0.8, "usual washer", 0.3),
        nut_h=est(2.5, "usual nut", 0.5),
    ),
    profile=dict(
        what="washer, nut, threaded bush, metal ring at the end, hole; heights from the wall",
        c="drw",
        src="M35R",
        tol=0.3,
        solids=[
            dict(cyl=[18.0, 0.8], colour="#b9b9b6", metal=True),
            dict(xy=HEX, h=2.5, at=[0, 0, 0.8], colour="#c4c4c1", metal=True),
            dict(cyl=[12.0, 7.4], colour="#151516"),
            dict(cyl=[10.5, 8.0], colour="#cfcfcc", metal=True),
            dict(cyl=[8.4, 8.05], colour="#101011"),
            dict(cyl=[6.4, 14], at=[0, 0, 0.9], cut=True),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="black threaded bush, nickel washer, nut and ring",
    colour="#151516",
    finish="bright nickel parts, black bush",
    standard="jack-6.35-panel",
    maker_part="00D9587060904",
    refs=[
        ("M35R", "washer, nut, bush and hole"),
        ("REAR2", "close up"),
        ("PHONESP", "the front jack"),
        ("JACKSHOP", "the spare part itself"),
    ],
    build=["Washer, hexagon nut, threaded bush, bright ring at its end, dark hole."],
    unknown=["thread pitch"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=R["F1406"].w, protrude=drw(6.8, "DIM", "above the rear edge in the top view", 0.2)),
    dims=dict(
        bush_dia=R["F1406"].w,
        barrel_dia=R["F1341"].w,
        insert_dia=R["F1343"].w,
        hole_dia=R["F1260"].w,
        bush_h=est(0.8, "low collar on the close-up", 0.4),
    ),
    profile=dict(
        what="collar, metal barrel, coloured insert, pin hole; heights from the wall",
        c="drw",
        src="M35R",
        tol=0.3,
        solids=[
            dict(cyl=[10.5, 0.8]),
            dict(cyl=[8.3, 6.8], colour="#c9c9c6", metal=True),
            dict(cyl=[7.0, 6.85], colour="#e8e8e4"),
            dict(cyl=[3.6, 10], at=[0, 0, 1.0], cut=True),
        ],
    ),
    look=dict(type="socket", style="rca_white"),
    material="nickel barrel, plastic insert",
    colour="white L, red R",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("M35R", "four circles"), ("REAR1", "close up"), ("REARP", "on the wall")],
    build=["Collar, metal barrel, coloured insert ring, dark pin hole."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["F2920"].w, hgt=R["F2920"].h, protrude=est(0.4, "the shell ends just outside the wall", 0.4)),
    dims=dict(tongue_w=est(5.7, "standard socket", 0.4), tongue_h=est(3.2, "standard socket", 0.4)),
    profile=dict(
        what="metal shell with two cut corners at the top of the opening",
        c="drw",
        src="M35R",
        tol=0.3,
        solids=[
            dict(xy=hole2(0, 0, 12.5, 11.0), h=0.4, colour="#c9c9c6", metal=True),
            dict(xy=[[-4.3, 3.9], [-4.3, -2.2], [-2.6, -4.0], [2.6, -4.0], [4.3, -2.2], [4.3, 3.9]], h=0.42, colour="#0d0d0e"),
            dict(box=[5.7, 3.2, 0.44], colour="#e9e7e0"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, white tongue",
    colour="#c9c9c6",
    finish="nickel",
    standard="usb-b-receptacle",
    maker_part="941643004210P",
    refs=[("M35R", "shell and tongue"), ("REAR2", "close up"), ("USBSHOP", "the spare part itself")],
    build=["Use the shared USB-B socket; white tongue, cut corners up."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=R["F2918"].w, hgt=R["F2918"].h, protrude=est(0.3, "almost flush on the close-up", 0.3)),
    dims=dict(hole_dia=R["F1269"].w, pin_dia=drw(2.0, "M35R", "inner circle", 0.3)),
    profile=dict(
        what="black block with a round hole and a bright pin",
        c="drw",
        src="M35R",
        tol=0.3,
        solids=[
            dict(xy=hole2(0, 0, 9.2, 11.3), holes=[circle(0, -1.0, 3.0)], h=0.3),
            dict(xy=hole2(0, 0, 9.2, 11.3), h=0.3, at=[0, 0, -4.0], colour="#060606"),
            dict(cyl=[2.0, 3.6], at=[0, -1.0, -3.9], colour="#d8c58a", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#131314",
    finish="satin black",
    refs=[("M35R", "frame, hole and pin"), ("REAR2", "close up"), ("REARP", "on the wall")],
    build=["Black block flush in the wall, round hole a little above its middle, pin in it."],
)
P.part(
    "power_switch",
    "POWER push switch with its frame",
    "switch",
    dict(
        w=R["F2919"].w, hgt=R["F2919"].h, protrude=photo(5.0, "REAR2", "button in the OFF position, against the frame width", 1.2)
    ),
    dims=dict(
        button_w=drw(17.0, "M35R", "outer line of the button", 0.3),
        button_h=drw(13.0, "M35R", "outer line of the button", 0.3),
        frame_h=photo(2.2, "REAR2", "the side ribs stand out", 0.6),
        rib_w=drw(2.0, "M35R", "ribs left and right of the button", 0.3),
    ),
    profile=dict(
        what="frame with a rib at each side and the button in it",
        c="drw",
        src="M35R",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [0.4, 1.2]], w=23.0, d=18.0, r=0.7),
            dict(box=[2.0, 17.4, 2.2], r=0.8, bevel=0.5, at=[-10.3, 0, 0]),
            dict(box=[2.0, 17.4, 2.2], r=0.8, bevel=0.5, at=[10.3, 0, 0]),
            dict(box=[23.0, 1.8, 2.2], r=0.8, bevel=0.5, at=[0, -8.0, 0]),
            dict(box=[17.0, 13.0, 5.0], r=0.8, bevel=0.5, at=[0, 0, 0], colour="#101011"),
        ],
    ),
    look=dict(type="switch", style="push_power"),
    material="black ABS",
    colour="#151516",
    finish="satin black, glossy edges",
    maker_part="00D9410057301",
    motion=dict(kind="push, stays in", axis="y", travel_mm=est(3.0, "usual push switch", 1.0)),
    refs=[("M35R", "frame and button"), ("REAR2", "close up"), ("LIST", "pieces 10 and 11: power knob and knob protector")],
    build=["Frame 23 x 18 mm with a raised guard at both sides and above.", "Button 17 x 13 mm, stands further out when OFF."],
    unknown=["how far the button moves"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=R["F1408"].w, hgt=R["F1408"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    profile=dict(
        what="dark slot",
        c="drw",
        src="M35R",
        tol=0.2,
        solids=[dict(xy=[[x, y] for x, y in strip(-3.58, -1.58, 3.58, 1.58)], h=0.05)],
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the sheet",
    colour="#030303",
    finish="dark",
    standard="kensington-slot",
    refs=[("M35R", "slot"), ("REARP", "slot with two small holes above")],
    build=["Slot 7.2 x 3.2 mm with round ends cut into the wall."],
)
P.part(
    "wall_hole",
    "Small free hole in a wall",
    "other",
    dict(dia=photo(3.6, "ENDL", "mean of the holes in both ends", 0.5), h=est(0.05, "only an opening", 0.05)),
    look=dict(type="trim"),
    material="opening in the sheet, threaded nut behind it",
    colour="#030303",
    finish="dark",
    refs=[
        ("ENDL", "two in the left end"),
        ("ENDR", "two in the right end"),
        ("EARS", "the rack ears that use them"),
        ("REARP", "two above the security slot"),
    ],
    build=["Round opening through the sheet; the thread behind it is hidden."],
)
P.part(
    "cable_clamp",
    "Cable clamp for the adaptor lead",
    "other",
    dict(
        w=drw(8.4, "M35R", "strap", 0.2),
        hgt=drw(17.4, "M35R", "z 20.3 to 37.7", 0.2),
        protrude=photo(7.5, "REAR2", "the loop against its width", 1.2),
    ),
    dims=dict(
        strap_t=est(1.4, "seen at the edge", 0.4),
        loop_outer_dia=drw(7.2, "M35R", "z 20.3 to 27.5", 0.3),
        loop_inner_dia=est(4.8, "seen at an angle", 0.8),
        screw_hole_z=photo(33.0, "REARP", "centre of the screw", 0.4),
    ),
    profile=dict(
        what="flat strap with a round top end and a loop below it; heights from the wall, y down",
        c="photo",
        src="REAR2",
        tol=0.8,
        solids=[
            dict(
                xy=[
                    [-4.2, 5.0],
                    *[
                        [round(4.2 * math.cos(math.radians(a)), 2), round(-4.5 + 4.2 * math.sin(math.radians(a)), 2)]
                        for a in range(180, 361, 20)
                    ],
                    [4.2, 5.0],
                ],
                h=1.4,
            ),
            dict(cyl=[7.4, 8.4], at=[-4.2, 5.0, 3.7], axis=[1, 0, 0]),
            dict(cyl=[4.8, 12], at=[-6, 5.0, 3.7], axis=[1, 0, 0], cut=True),
        ],
    ),
    look=dict(type="bracket"),
    material="nylon",
    colour="#d9d8d0",
    finish="translucent white",
    maker_part="PC-1S",
    refs=[("REAR2", "close up"), ("M35R", "outline"), ("LIST", "piece 20: cable clamp PC-1S")],
    build=["Flat strap with a round end and a screw, closed loop below it, axis left to right."],
)
P.part(
    "screw_usb",
    "Screw above the USB socket, M2 x 5",
    "screw",
    dict(dia=photo(4.0, "REAR2", "head against the socket width", 0.5), h=est(0.8, "flat head", 0.4)),
    dims=dict(thread_dia=drw(2.0, "LIST", "56: M2 x 5", 0.1), length=drw(5.0, "LIST", "56: M2 x 5", 0.2)),
    profile=dict(
        what="low head",
        rz=[[0, 0], [2.0, 0], [1.8, 0.6], [1.2, 0.8], [0, 0.8]],
        c="est",
        src="REAR2",
        tol=0.3,
        solids=[dict(rz=[[0, 0], [2.0, 0], [1.8, 0.6], [1.2, 0.8], [0, 0.8]])] + CROSS(2.0, 0.8, 0.5),
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[("REAR2", "above the USB socket"), ("LIST", "piece 56")],
    build=["Low head with a cross recess."],
)

# ---- 8. places: case -------------------------------------------------------------------------------------------------------
P.place("case_walls", "body", w / 2, d / 2, 0)
P.place("top_sheet", "top_sheet", w / 2, d / 2, H - SHEET)
P.place("base_sheet", "base", w / 2, d / 2, drw(1.5, "DIMF", "lowest line between the feet", 0.1), parent="body")
for n, x, y in (("rl", 22.5, 22.0), ("rr", 377.5, 22.0), ("fl", 22.5, 233.0), ("fr", 377.5, 233.0)):
    P.place(
        "foot",
        f"foot_{n}",
        drw(x, "DIMF", "foot in the front view", 0.2),
        photo(y, "UNDER", "centre of the foot", 0.8),
        0,
        parent="base",
    )
for i, (x, y) in enumerate(
    [(5, 6), (5, 90), (5, 169), (5, 249.5), (395, 6), (395, 90), (395, 169), (395, 249.5), (139.5, 128.5), (260.5, 128.5)]
):
    P.place(
        "screw_flat",
        f"top_screw_{i + 1}",
        photo(x, "TOPU", "used unit laid flat", 0.8),
        photo(y, "TOPU", "used unit laid flat", 0.8),
        h - 1.58,
        face="top",
        parent="top_sheet",
    )
for i, x in enumerate((120, 280)):
    P.place(
        "screw_flat",
        f"front_flat_{i + 1}",
        photo(x, "FRONTU", "laid flat", 0.6),
        d - 1.58,
        photo(44, "FRONTU", "laid flat", 0.6),
        face="front",
        parent="body",
    )
for i, x in enumerate((265.5, 134.5)):
    P.place(
        "screw_flat",
        f"rear_flat_{i + 1}",
        photo(x, "REARP", "laid flat", 0.6),
        1.58,
        photo(44, "REARP", "laid flat", 0.6),
        face="rear",
        parent="body",
    )
for i, x in enumerate((7, 103.5, 200, 297, 393)):
    P.place(
        "screw_case",
        f"front_screw_{i + 1}",
        photo(x, "FRONTU", "laid flat", 0.6),
        D,
        photo(7, "FRONTU", "laid flat", 0.5),
        face="front",
        parent="body",
    )
for i, x in enumerate((393, 301, 200, 98.5, 7)):
    P.place(
        "screw_case",
        f"rear_screw_{i + 1}",
        photo(x, "REARP", "laid flat", 0.6),
        0,
        photo(7, "REARP", "laid flat", 0.5),
        face="rear",
        parent="body",
    )
for i, (x, z) in enumerate([(278.5, 18), (251.5, 17.7), (80, 22), (53, 22), (32.5, 13), (230.5, 13)]):
    P.place(
        "screw_base",
        f"rear_inner_screw_{i + 1}",
        photo(x, "REARP", "laid flat", 0.6),
        0,
        photo(z, "REARP", "laid flat", 0.5),
        face="rear",
        parent="body",
    )
P.place(
    "screw_usb",
    "rear_usb_screw",
    photo(155, "REARP", "laid flat", 0.5),
    0,
    photo(23.5, "REARP", "laid flat", 0.5),
    face="rear",
    parent="body",
)
P.place(
    "cable_clamp",
    "rear_cable_clamp",
    drw(230.4, "M35R", "middle of the strap", 0.2),
    0,
    drw(29.0, "M35R", "middle of the strap", 0.2),
    face="rear",
    parent="body",
)
P.place(
    "screw_case",
    "rear_clamp_screw",
    photo(230.5, "REARP", "laid flat", 0.5),
    -1.4,
    photo(33, "REARP", "laid flat", 0.5),
    face="rear",
    parent="rear_cable_clamp",
    note="M3 x 6, piece 55; it holds the clamp",
)
for side, x in (("left", 0.0), ("right", w)):
    for i, y in enumerate((12.8, 91, 169, 242.7)):
        P.place(
            "screw_case",
            f"{side}_screw_{i + 1}",
            x,
            drw(y, "DIM", "bump at the edge of the plan", 0.4),
            photo(40, "ENDL", "laid flat", 0.5),
            face=side,
            parent="body",
        )
    for i, y in enumerate((67.3, 187.5)):
        P.place(
            "wall_hole",
            f"{side}_ear_hole_{i + 1}",
            x,
            photo(y, "ENDL", "laid flat, both ends agree", 0.7),
            photo(22, "ENDL", "laid flat", 0.6),
            face=side,
            parent="body",
        )
for i, x in enumerate((382.0, 369.5)):
    P.place(
        "wall_hole",
        f"rear_lock_hole_{i + 1}",
        photo(x, "REARP", "laid flat", 0.5),
        0,
        photo(21, "REARP", "laid flat", 0.5),
        face="rear",
        parent="body",
    )
for i, (x, y) in enumerate(DENTS):
    P.place(
        "screw_base",
        f"base_screw_{i + 1}",
        photo(x, "UNDER", "laid flat", 0.8),
        photo(y, "UNDER", "laid flat", 0.8),
        est(3.4, "on the floor of its dent", 0.8),
        face="bottom",
        parent="base",
    )

# ---- 9. places: controls ---------------------------------------------------------------------------------------------------
WHITE, BLACK, REDP = "#e4e4e2", "#161617", "#d5302f"


def at(f, dx=0.0, dy=0.0):
    return (T[f].x + dx, T[f].y + dy) if dx or dy else T[f]


for s, dx, fx, cx, a, c in (("deck_left", 0.0, "FX1", 0.0, "A", "C"), ("deck_right", DX, "FX2", COL, "B", "D")):
    for i, x in enumerate((45, 75, 105, 135)):
        q = drw(x + (KN if dx else 0) + 0.06, "DIM", "centre of the plan circle", 0.1)
        P.put(
            "knob_black",
            f"{s}.fx_knob_{i + 1}",
            (q, drw(30.55, "DIM", "centre of the plan circle", 0.1)),
            s,
            f"{fx} effect {i + 1} amount",
            manual_ref="p.24 to 34: FX",
        )
        f = ("F6499", "F6497", "F6495", "F6493")[i]
        P.put(
            "key_efx",
            f"{s}.efx_{i + 1}",
            at(f, dx),
            s,
            f"{fx} effect {i + 1} on, or sample {i + 1}",
            cap_text=f"EFX.{i + 1}",
            sublabel=f"SAMP.{i + 1}",
            light=AMBER if not dx else GREEN,
        )
    P.put(
        "lamp",
        f"{s}.samp_lamp",
        (drw(120.5 + dx, "DIM", "two circles", 0.1), drw(63.0, "DIM", "two circles", 0.1)),
        s,
        "SAMP. lamp",
    )
    P.put("key_round_brown", f"{s}.samp", at("F2319", dx), s, "Keys EFX.1 to 4 play samples", label="SAMP.")
    P.put("key_loop", f"{s}.loop_in", at("F4098", dx), s, "Loop in", cap_text="LOOP IN")
    P.put("key_loop", f"{s}.loop_out", at("F4095", dx), s, "Loop out", cap_text="LOOP OUT")
    P.put("key_minus", f"{s}.loop_minus", at("F4102", dx), s, "Auto loop shorter", cap_text="-")
    P.put("key_loop", f"{s}.auto_loop", at("F2344", dx), s, "Auto loop", cap_text="AUTO LOOP", light=RED)
    P.put("key_plus", f"{s}.loop_plus", at("F4105", dx), s, "Auto loop longer", cap_text="+")
    for i, f in enumerate(("F4092", "F4089", "F4086", "F2349")):
        P.put(
            "key_cue_n",
            f"{s}.cue_{i + 1}",
            at(f, dx),
            s,
            f"Cue point {i + 1} or {i + 5}",
            cap_text=f"CUE {i + 1}",
            sublabel=f"CUE {i + 5}",
        )
    P.put(
        "lamp",
        f"{s}.cue58_lamp",
        (drw(120.5 + dx, "DIM", "two circles", 0.1), drw(109.5, "DIM", "two circles", 0.1)),
        s,
        "CUE 5-8 lamp",
    )
    P.put("key_round_brown", f"{s}.cue58", at("F2320", dx), s, "Keys CUE 1 to 4 become CUE 5 to 8", label="CUE 5-8")
    P.put("key_shift", f"{s}.shift", at("F2346", dx), s, "Shift", cap_text="SHIFT", sublabel="DELETE")
    P.put("jog_rim", f"{s}.jog", at("F2348", dx), s, "Jog wheel")
    P.place("jog_plate", f"{s}.jog_plate", T["F2348"].x + dx, T["F2348"].y, h + 14.95, parent=f"{s}.jog")
    P.put("key_round_vinyl", f"{s}.vinyl", at("F2288", dx), s, "Vinyl mode", label="VINYL MODE")
    P.place(
        "bend_dish",
        f"{s}.bend_dish",
        drw(134.8 + dx, "DIM", "middle of the oval", 0.1),
        drw(240.5, "DIM", "middle of the oval", 0.1),
        h - 1.9,
        parent="top_sheet",
    )
    P.put(
        "key_bend_minus", f"{s}.bend_minus", at("F4082", dx), s, "Pitch bend slower, or search back", cap_text="-", sublabel="◄◄"
    )
    P.put(
        "key_bend_plus", f"{s}.bend_plus", at("F4109", dx), s, "Pitch bend faster, or search forward", cap_text="+", sublabel="►►"
    )
    P.put("key_sync", f"{s}.sync", at("F4115", dx), s, "Sync", cap_text="SYNC", sublabel="MASTER")
    P.put("key_transport", f"{s}.cue", at("F4118", dx), s, "Cue", cap_text="CUE", light=RED)
    P.put("key_play", f"{s}.play", at("F4116", dx), s, "Play / pause", cap_icon="play_pause")
    P.put("key_deck_chg", f"{s}.deck_{a.lower()}", at("F6272", cx), s, f"Control deck {a}", cap_text=a, light=AMBER)
    P.put("key_deck_chg", f"{s}.deck_{c.lower()}", at("F6275", cx), s, f"Control deck {c}", cap_text=c, light=RED)
    P.put("key_round_lit", f"{s}.key_lock", at("F2287", cx), s, "Key lock", cap_text="♪", label="KEY LOCK")
    sx = float(T["F1203"].x) if dx else 15.55
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (drw(sx, "DIM", "middle of the slot", 0.1), drw(208.95, "DIM", "cap in the middle", 0.1)),
        s,
        "Pitch slider",
        slot=dict(x=round(sx, 2), y0=175.0, y1=242.99, w=3.5),
    )
P.put(
    "knob_grey",
    "mic.level",
    (drw(15.57, "DIM", "plan circle", 0.1), drw(30.55, "DIM", "plan circle", 0.1)),
    "mic",
    "Microphone level",
    label="LEVEL",
)
P.put("key_ducking", "mic.ducking", T["F6501"], "mic", "Ducking", cap_text="DUCKING")
P.put("knob_pan", "monitor.pan", T["F1215"], "monitor", "Headphones: cue or master", label="PAN")
P.put("knob_grey", "monitor.phones", T["F4681"], "monitor", "Headphones level", label="PHONES")
P.put(
    "knob_master",
    "master.level",
    (drw(384.5, "DIM", "plan circle", 0.1), drw(30.5, "DIM", "plan circle", 0.1)),
    "master",
    "Master level",
    label="LEVEL",
)
P.put(
    "knob_pan",
    "line_to_master.pan",
    (drw(384.5, "DIM", "plan circle", 0.1), drw(76.0, "DIM", "plan circle", 0.1)),
    "line_to_master",
    "Line 1 or line 2 to the master",
    label="PAN",
)
P.put(
    "knob_grey",
    "line_to_master.level",
    (drw(384.5, "DIM", "plan circle", 0.1), drw(101.0, "DIM", "plan circle", 0.1)),
    "line_to_master",
    "Line to master level",
    label="LEVEL",
)
for c, dx, slot, f in ((1, 0.0, "F1209", "F5357"), (2, CH, "F1208", "F5359")):
    x = 163.05 + dx
    P.put(
        "knob_white_top",
        f"mixer.level_{c}",
        (drw(x, "DIM", "plan circle", 0.1), drw(17.03, "DIM", "plan circle", 0.1)),
        "mixer",
        f"Channel {c} level",
        label="LEVEL",
    )
    for n, y in (("hi", 44.94), ("mid", 72.93), ("low", 100.93)):
        P.put(
            "knob_black",
            f"mixer.{n}_{c}",
            (drw(x, "DIM", "plan circle", 0.1), drw(y, "DIM", "plan circle", 0.1)),
            "mixer",
            f"{n.upper()}, channel {c}",
            label=n.upper(),
        )
    P.put(
        "knob_grey",
        f"mixer.filter_{c}",
        (drw(x, "DIM", "plan circle", 0.1), drw(128.92, "DIM", "plan circle", 0.1)),
        "mixer",
        f"Filter, channel {c}",
        label="FILTER",
    )
    P.put("key_ch_cue", f"mixer.cue_{c}", T[f], "mixer", f"Headphones cue, channel {c}", cap_text="CUE")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (T[slot].x, drw(191.98, "DIM", "cap in the middle", 0.1)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=plain(T[slot].x), y0=165.5, y1=218.49, w=3.5),
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(200.05, "DIM", "cap in the middle", 0.1), T["F1204"].y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=plain(T["F1204"].y), x0=173.54, x1=226.54, w=3.5),
)
P.put("key_deck", "mixer.deck_c", T["F5371"], "mixer", "Channel 1 plays deck C", cap_text="C")
P.put("key_deck", "mixer.deck_d", T["F5372"], "mixer", "Channel 2 plays deck D", cap_text="D")
for f, i, n, col in (
    ("F5345", "1_1", "1", AMBER),
    ("F5347", "2_1", "2", GREEN),
    ("F5349", "1_2", "1", AMBER),
    ("F5351", "2_2", "2", GREEN),
):
    P.put("key_fx_on", f"mixer.fx_on_{i}", T[f], "mixer", f"FX {n} on, channel {i[-1]}", cap_text=n, light=col)
P.put("slide_switch", "mixer.meter_switch", T["F5376"], "mixer", "Meter shows deck or master", label="DECK", sublabel="MASTER")
for n, x in (("ac", 194.05), ("bd", 206.05)):
    P.put(
        "meter_lens",
        f"mixer.meter_{n}",
        (drw(x, "DIM", "bar", 0.1), drw(192.0, "DIM", "bar", 0.1)),
        "mixer",
        f"Level meter {n.upper()[0]}/{n.upper()[1]}",
        leds=dict(
            count=7,
            pitch=6.0,
            y0=174.0,
            columns=[x],
            w=2.7,
            d=5.4,
            colors=["#ff3b30", "#ffb020", "#ffb020", "#c8e020", "#c8e020", "#c8e020", "#c8e020"],
            shape="rect",
        ),
    )
P.put("sel_knob", "browse.sel", T["F2343"], "browse", "Select a track, push to go on", label="SEL.")
P.put("key_load_l", "browse.load_ac", T["F5360"], "browse", "Load to deck A or C", cap_text="LOAD A/C")
P.put("key_load_r", "browse.load_bd", T["F5364"], "browse", "Load to deck B or D", cap_text="LOAD B/D")
P.put("key_back", "browse.back", T["F5362"], "browse", "Back", cap_text="BACK")
P.put("key_fwd", "browse.fwd", T["F5366"], "browse", "Forward", cap_text="FWD")
for f, n in (("F2290", "BROWSE"), ("F2289", "SAMPLE"), ("F2292", "EFX"), ("F2291", "RECORD")):
    P.put("key_nav_round", f"browse.{n.lower()}", T[f], "browse", f"{n.title()} window", label=n)
P.put("key_cf_mode", "browse.cf_mode", T["F5356"], "browse", "Crossfader moves audio or video", cap_text="CF MODE")
P.put(
    "lamp",
    "browse.audio_lamp",
    (drw(187.5, "DIM", "two circles", 0.1), drw(129.0, "DIM", "two circles", 0.1)),
    "browse",
    "AUDIO lamp",
    label="AUDIO",
    light="#ffb020",
)
P.put(
    "lamp",
    "browse.video_lamp",
    (drw(212.5, "DIM", "two circles", 0.1), drw(129.0, "DIM", "two circles", 0.1)),
    "browse",
    "VIDEO lamp",
    label="VIDEO",
    light="#d8f020",
)

P.put("jack_635", "rear.mic", R["F2808"], "rear", "Microphone in", face="rear", label="MIC")
P.put("jack_635", "rear.master_jack_l", R["F2851"], "rear", "Master out, left, balanced", face="rear", label="L")
P.put("jack_635", "rear.master_jack_r", R["F2894"], "rear", "Master out, right, balanced", face="rear", label="R")
for f, i, n in (
    ("F2977", "line1_l", "Line 1 in, left"),
    ("F2978", "line1_r", "Line 1 in, right"),
    ("F2948", "line2_l", "Line 2 in, left"),
    ("F2949", "line2_r", "Line 2 in, right"),
    ("F1406", "master_l", "Master out, left"),
    ("F1407", "master_r", "Master out, right"),
):
    P.put(
        "rca", f"rear.{i}", R[f], "rear", n, face="rear", label=i[-1].upper(), style="rca_white" if i.endswith("l") else "rca_red"
    )
P.put("usb_b", "rear.usb", R["F2920"], "rear", "USB", face="rear", label="USB")
P.put("power_switch", "rear.power", R["F2919"], "rear", "Power on, off", face="rear", label="POWER")
P.put("dc_in", "rear.dc_in", R["F2918"], "rear", "DC IN 12 V", face="rear", label="DC IN")
P.put("kensington", "rear.lock", R["F1408"], "rear", "Kensington security slot", face="rear")
P.put(
    "jack_635",
    "front.phones",
    (drw(19.0, "DIMF", "middle of the jack", 0.2), drw(15.75, "DIMF", "middle of the jack", 0.2)),
    "front",
    "Headphones",
    face="front",
    label="PHONES",
)

# ---- 10. print on the top --------------------------------------------------------------------------------------------------
r2 = lambda L: [round(float(v), 2) for v in L]


def say(text, x0, y0, x1, y1, dxs=(0.0,), color=WHITE, on=None, texts=None, **kw):
    """a word: the box round its letters is read from the dimension drawing; repeated at the shifts dxs"""
    q = T.box(x0, y0, x1, y1)
    for i, dx in enumerate(dxs):
        more = dict(kw, **({"on": on[i] if isinstance(on, (list, tuple)) else on} if on else {}))
        P.text(
            (texts or {}).get(i, text),
            [round(float(q.x0) + dx, 2), round(float(q.y0), 2), round(float(q.x1) + dx, 2), round(float(q.y1), 2)],
            "DIM",
            color=color,
            **more,
        )


def frame(f, dx=0.0, line=0.85, r=1.64, **kw):
    q = T[f]
    P.print("printed_frame", [q.x0 + dx, q.y0, q.x1 + dx, q.y1], "DIM", line_mm=line, corner_r=r, color=WHITE, **kw)


def lines(pts, wide, **kw):
    a = [v for p in pts for v in (p[0], p[2])]
    b = [v for p in pts for v in (p[1], p[3])]
    P.print(
        "printed_lines",
        [min(a) - wide / 2, min(b) - wide / 2, max(a) + wide / 2, max(b) + wide / 2],
        "DIM",
        points=[r2(p) for p in pts],
        line_mm=wide,
        color=WHITE,
        **kw,
    )


def ring_of_dots(x, y, r=9.0, dot=0.8, big=None):
    pts = [
        [round(x + r * math.sin(math.radians(a)), 2), round(y - r * math.cos(math.radians(a)), 2)] for a in range(-120, 121, 30)
    ]
    if big:
        P.print(
            "printed_dots",
            [x - big / 2, y - r - big / 2, x + big / 2, y - r + big / 2],
            "DIM",
            points=[pts[4]],
            dot_mm=big,
            color=WHITE,
        )
        pts = pts[:4] + pts[5:]
    P.print(
        "printed_dots",
        [x - r - dot / 2, y - r - dot / 2, x + r + dot / 2, y + r / 2 + dot / 2],
        "DIM",
        points=pts,
        dot_mm=dot,
        color=WHITE,
    )


D2, C2, K2 = (0.0, DX), (0.0, CH), (0.0, COL)
P.brand([33.5, 3.5, 92.3, 8.0], "DIM", "maker logo at the rear left")
P.brand([32.9, 209.7, 44.7, 225.2], "DIM", "software partner logo, left deck")
P.brand([32.5, 226.2, 57.9, 232.5], "DIM", "software partner logo, left deck")
for t, i, a, b in (
    ("M", 392, 104.72, 111.45),
    ("C", 393, 112.28, 118.22),
    ("3", 394, 119.22, 125.14),
    ("0", 396, 126.13, 132.05),
    ("0", 398, 132.92, 138.84),
    ("0", 400, 139.71, 145.63),
):
    P.text(t, [a, 4.53, b, 7.96], "DIM", color=REDP if t == "C" else WHITE, note="model name MC3000: wide letters, the C is red")
# column at the left edge
P.print(
    "printed_box",
    [3.15, 11.06, 27.91, 16.0],
    "DIM",
    color=WHITE,
    corner_r=1.64,
    note="white field with black letters, the head of the frame",
)
frame("F996")
say("MIC", 9, 11.5, 21, 15.8, color=BLACK)
say("-∞", 5.5, 37.4, 11.2, 40.4)
say("10", 20, 37, 23.5, 40)
say("LEVEL", 9, 40.2, 22, 43)
say("DUCKING", 8, 48.5, 23, 51.8, color=BLACK, on="mic.ducking")
P.print(
    "printed_box",
    [3.15, 59.56, 27.91, 64.6],
    "DIM",
    color=WHITE,
    corner_r=1.64,
    note="white field with black letters, the head of the frame",
)
P.print(
    "printed_path",
    [3.15, 59.56, 27.91, 115.11],
    "DIM",
    color=WHITE,
    line_mm=0.85,
    points=[[3.58, 93.0], [3.58, 113.2], [4.9, 114.7], [26.2, 114.7], [27.5, 113.2], [27.5, 61.2]],
    note="frame of the MONITOR field; its left line stops at y 87 and goes on at y 93 because a screw sits there",
)
P.print("printed_line", [3.15, 61, 4.0, 87.0], "DIM", color=WHITE, line_mm=0.85, points=[[3.58, 61.2], [3.58, 87.0]])
say("MONITOR", 5.5, 60, 25.5, 63.7, color=BLACK)
say("CUE", 4.5, 83.5, 11.5, 86.5)
say("MASTER", 16.5, 83.5, 27.3, 86.5)
say("PAN", 11, 86.7, 19.5, 90)
say("-∞", 5.5, 107.5, 11.3, 110.2)
say("+10", 19.3, 107, 24, 110)
say("PHONES", 8, 110.3, 23, 113.5)
frame("F1176")
frame("F1175")
say("A", 12.5, 122, 18.5, 126.5, K2, BLACK, ["deck_left.deck_a", "deck_right.deck_b"], {1: "B"})
say("C", 12.5, 136, 18.5, 140.5, K2, BLACK, ["deck_left.deck_c", "deck_right.deck_d"], {1: "D"})
say("DECK CHG.", 6, 129.7, 25, 132.8, K2)
for i, s in enumerate(("deck_left", "deck_right")):
    n = [[17.0, 152.8], [17.3, 154.0], [18.4, 154.9], [18.0, 156.0], [18.7, 155.2], [18.5, 154.3], [17.2, 153.3]]
    P.print(
        "printed_icon",
        [13.7 + COL * i, 152.7, 18.0 + COL * i, 157.4],
        "DIM",
        icon="eighth note",
        color=BLACK,
        on=f"{s}.key_lock",
        outlines=[
            [[round(x + COL * i, 2), y] for x, y in q]
            for q in (
                [
                    [15.35, 152.7],
                    [15.85, 152.7],
                    [15.95, 153.6],
                    [17.3, 154.7],
                    [17.4, 155.3],
                    [16.7, 156.0],
                    [16.9, 155.3],
                    [15.9, 154.4],
                    [15.85, 156.6],
                    [15.4, 156.6],
                ],
                [[13.7, 156.8], [14.1, 156.3], [15.0, 156.1], [15.7, 156.3], [15.4, 156.9], [14.6, 157.3], [13.9, 157.3]],
            )
        ],
    )
say("KEY LOCK", 7, 160, 24, 163.2, K2)
for dx, cx in ((0.0, 0.0), (COL, 1.0)):
    x0 = float(T["F641"].x0) if not cx else float(T["F684"].x0)
    lines(
        [
            [x0 + a, 178.96 + 6.0 * i, x0 + b, 178.96 + 6.0 * i]
            for i in range(11)
            if i != 5
            for a, b in ((0, 6.53), (13.02, 19.55))
        ],
        0.35,
    )
    lines([[x0 + a, 208.96, x0 + b, 208.96] for a, b in ((0, 6.53), (13.02, 19.55))], 0.95)
PX = float(T.box(370, 206.5, 374.2, 211).x) - float(T.box(26, 206.5, 29.5, 211).x)
say("−", 26, 176.5, 29.5, 178.4, (0.0, PX))
say("0", 26, 206.5, 29.5, 211, (0.0, PX))
say("+", 26, 238.8, 29.5, 242.5, (0.0, PX))
# decks
for i, (dx, f) in enumerate(((0.0, "F998"), (DX, "F1090"))):
    frame(f)
    P.print(
        "printed_line",
        [33.6 + dx, 15.45, 146.3 + dx, 16.25],
        "DIM",
        color=WHITE,
        line_mm=0.8,
        points=[[round(33.6 + dx, 2), 15.85], [round(146.3 + dx, 2), 15.85]],
    )
    for x in (45.0, 75.0, 105.0, 135.0):
        ring_of_dots(x + dx, 30.5)
    for g in ("F790", "F817", "F816", "F815", "F737", "F968", "F969", "F970", "F972", "F971"):
        frame(g, dx, line=0.8, r=0.55)
    for y in (62.98, 109.45):
        P.print(
            "printed_line",
            [122.0 + dx, y - 0.42, 131.0 + dx, y + 0.42],
            "DIM",
            color=WHITE,
            line_mm=0.85,
            points=[[round(121.9 + dx, 2), y], [round(130.9 + dx, 2), y]],
        )
    for a, b in ((103.5, 108.5), (129.9, 134.6)):
        P.print(
            "printed_line",
            [a + dx, 75.1, b + dx, 75.95],
            "DIM",
            color=WHITE,
            line_mm=0.85,
            points=[[round(a + dx, 2), 75.52], [round(b + dx, 2), 75.52]],
        )
    s = ("deck_left", "deck_right")[i]
    for t, x0, x1 in (("◄◄", 123.45, 133.23), ("►►", 136.74, 146.53)):
        P.print("printed_box", [x0 + dx, 248.99, x1 + dx, 252.12], "DIM", color=WHITE, corner_r=0.55, text=t, text_color=BLACK)
        k = -1 if t == "◄◄" else 1
        m = (x0 + x1) / 2 + dx
        P.print(
            "printed_icon",
            [m - 2.5, 249.5, m + 2.5, 251.7],
            "DIM",
            icon="two arrows",
            color=BLACK,
            outlines=[[[round(m + k * v, 2), y] for v, y in ((a, 249.5), (a + 2.5, 250.6), (a, 251.7))] for a in (-2.5, 0.1)],
        )
    P.print(
        "printed_box",
        [37.85 + dx, 246.93, 52.13 + dx, 250.06],
        "DIM",
        color=WHITE,
        corner_r=0.45,
        note="white field with black letters",
    )
    P.print(
        "printed_icon",
        [97.0 + dx, 239.4, 109.4 + dx, 242.2],
        "DIM",
        icon="play / pause",
        color=BLACK,
        on=f"{s}.play",
        outlines=[
            [[round(x + dx, 2), y] for x, y in q]
            for q in (
                [[97.0, 239.4], [101.2, 240.8], [97.0, 242.2]],
                [[104.0, 238.8], [104.7, 239.1], [102.8, 242.9], [102.0, 242.6]],
                [[106.0, 239.4], [107.4, 239.4], [107.4, 242.1], [106.0, 242.1]],
                [[108.0, 239.4], [109.3, 239.4], [109.3, 242.1], [108.0, 242.1]],
            )
        ],
    )
both = lambda k: [f"deck_left.{k}", f"deck_right.{k}"]
say("FX1", 84, 11.6, 95, 15.3)
P.text("FX2", T.box(303, 11.6, 316, 15.3), color=WHITE)
say("V-TRANS.", 127, 17, 144, 20.4, color=REDP)
P.text("V-EFX.", T.box(349, 17, 362, 20.4), color=REDP)
for i, x in enumerate((45, 75, 105, 135)):
    say("MIN", x - 9.6, 37.2, x - 4, 40, D2)
    say("MAX", x + 3.2, 37.2, x + 9.5, 40, D2)
    say(f"EFX.{i + 1}", x - 6.8, 44.9, x + 7.2, 48.2, D2, BLACK, both(f"efx_{i + 1}"))
    say(f"SAMP.{i + 1}", x - 8.0, 53.9, x + 8.1, 56.8, D2)
say("SAMP.", 98, 61.5, 112, 64.5, D2)
say("LOOP", 40, 72.5, 53, 75.4, D2, BLACK, both("loop_in"))
say("IN", 43, 75.8, 50, 78.7, D2, BLACK, both("loop_in"))
say("LOOP", 69, 72.5, 82, 75.4, D2, BLACK, both("loop_out"))
say("OUT", 70, 75.8, 81, 78.7, D2, BLACK, both("loop_out"))
say("AUTO", 112, 72.3, 126, 75.4, D2, BLACK, both("auto_loop"))
say("LOOP", 112, 75.7, 126, 78.7, D2, BLACK, both("auto_loop"))
say("−", 96.5, 74.8, 101, 76.4, D2, WHITE, both("loop_minus"))
say("+", 137.2, 73.8, 141.5, 77.2, D2, WHITE, both("loop_plus"))
for i, x in enumerate((46.5, 75.5, 104.5, 133.5)):
    say(f"CUE {i + 1}", x - 8, 88.5, x + 8, 91.6, D2, BLACK, both(f"cue_{i + 1}"))
    say(f"CUE {i + 5}", x - 8, 97.8, x + 8, 100.6, D2)
say("CUE 5-8", 95.5, 108.1, 114, 110.9, D2)
say("SHIFT", 39, 108, 54, 111, D2, BLACK, both("shift"))
say("DELETE", 39, 114.7, 54.5, 117.8, D2)
say("VINYL", 130, 212, 140, 214.9, D2)
say("MODE", 130, 215, 140, 217.6, D2)
say("PITCH BEND", 123.5, 229, 146.5, 232.2, D2)
say("−", 127, 240, 131, 241.5, D2, WHITE, both("bend_minus"))
say("+", 139.5, 239, 143, 242.3, D2, WHITE, both("bend_plus"))
say("SYNC", 38, 239, 52, 242.2, D2, BLACK, both("sync"))
say("MASTER", 38.2, 247.1, 51.9, 249.9, D2, BLACK)
say("CUE", 70, 239, 84.2, 242.6, D2, BLACK, both("cue"))
# mixer
lines([[151.0, 6.5, 151.0, 249.2], [249.0, 6.5, 249.0, 249.2], [200.0, 14.8, 200.0, 61.2]], 0.85)
lines([[199.9, 161.6, 199.9, 169.5]], 0.85)
for t, x, k in (("USB", 155.0, 0), ("POWER", 184.5, 0)):
    P.print(
        "printed_icon",
        [x - 0.75, 2.75, x + 0.75, 4.05],
        "DIM",
        icon="arrow to the rear edge",
        color=WHITE,
        outline=[[x, 2.75], [x + 0.75, 4.05], [x - 0.75, 4.05]],
    )
say("USB", 151.6, 4.5, 159, 7)
say("POWER", 178.5, 4.5, 191, 7)
say("ON", 194.2, 4.5, 199.3, 7)
say("OFF", 202.9, 4.5, 210, 7)
P.print(
    "printed_icon",
    [191.7, 5.75, 194.3, 6.75],
    "DIM",
    icon="button pressed in",
    color=WHITE,
    outline=[[191.7, 6.5], [192.1, 6.5], [192.1, 5.75], [193.9, 5.75], [193.9, 6.5], [194.3, 6.5], [194.3, 6.75], [191.7, 6.75]],
)
P.print(
    "printed_icon",
    [200.2, 4.85, 202.8, 6.75],
    "DIM",
    icon="button standing out",
    color=WHITE,
    outline=[[200.2, 6.5], [200.6, 6.5], [200.6, 4.85], [202.4, 4.85], [202.4, 6.5], [202.8, 6.5], [202.8, 6.75], [200.2, 6.75]],
)
for dx, c in ((0.0, 1), (CH, 2)):
    x = 163.0 + dx
    P.print(
        "printed_arc",
        [x - 7.74, 9.28, x + 7.84, 24.86],
        "DIM",
        centre=[round(x + 0.05, 2), 17.07],
        r_outer=7.79,
        arcs=[dict(a0=0, a1=180, w0=0.86, w1=0.86), dict(a0=180, a1=360, w0=0.86, w1=0.86)],
        color=WHITE,
        note="full white ring under the LEVEL knob, 13.9 to 15.6 mm wide",
    )
    ring_of_dots(x, 17.0)
    for y in (44.94, 72.93, 100.93, 128.92):
        ring_of_dots(x, y, big=1.2)
    lines(
        [
            [(157.50 if s < 0 else 173.18) + (dx and 59.99), y, (166.68 if s < 0 else 182.41) + (dx and 59.99), y]
            for s in (-1, 1)
            for y in (173.95, 178.46, 182.97, 187.45, 191.96, 196.47, 200.96, 205.47, 209.98)
        ],
        0.39,
    )
    lines(
        [
            [(157.50 if s < 0 else 173.18) + (dx and 59.99), y, (166.68 if s < 0 else 182.41) + (dx and 59.99), y]
            for s in (-1, 1)
            for y in (169.47, 214.45)
        ],
        0.77,
    )
for y, t in ((24.2, "LEVEL"), (51.9, "HI"), (79.9, "MID"), (107.9, "LOW")):
    say("MIN", 153.5, y, 159.5, y + 2.6, C2)
    say("MAX", 166.5, y, 172.6, y + 2.6, C2)
    say(t, 156, y + 2.6, 170, y + 5.6, C2)
say("LOW", 152, 136.0, 159, 138.5, C2)
say("HIGH", 167, 136.0, 174.5, 138.5, C2)
say("FILTER", 155.8, 138.9, 170.5, 142, C2)
chans = lambda k: [f"mixer.{k}_1", f"mixer.{k}_2"]
say("CUE", 158, 148.5, 168, 151.7, C2, BLACK, chans("cue"))
say("DECK", 178, 18, 194.5, 21, (0.0, 27.12))
say("A/C", 180, 21.6, 193, 24.9)
P.text("B/D", T.box(207, 21.6, 220, 24.9), color=WHITE)
P.text("C", T.box(183.5, 28.5, 189.5, 32.7), color=BLACK, on="mixer.deck_c")
P.text("D", T.box(210.5, 28.5, 216.5, 32.7), color=BLACK, on="mixer.deck_d")
for x, t, k in ((180, "1", "1_1"), (193, "2", "2_1"), (207, "1", "1_2"), (220, "2", "2_2")):
    P.text(t, T.box(x - 2.5, 45, x + 2.7, 48.2), color=BLACK, on=f"mixer.fx_on_{k}")
P.text("FX ON", T.box(180, 52, 193, 55), color=WHITE)
P.text("FX ON", T.box(207, 52, 220, 55), color=WHITE)
frame("F1130")
lines(
    [
        [182.2, 110.0, 182.2, 109.1],
        [182.2, 109.1, 192.8, 109.1],
        [192.8, 109.1, 192.8, 110.0],
        [194.7, 110.0, 194.7, 109.1],
        [194.7, 109.1, 205.3, 109.1],
        [205.3, 109.1, 205.3, 110.0],
        [207.2, 110.0, 207.2, 109.1],
        [207.2, 109.1, 217.8, 109.1],
        [217.8, 109.1, 217.8, 110.0],
    ],
    0.8,
    note="three brackets that join two keys each",
)
lines([[188.8, 128.95, 191.7, 128.95], [208.4, 128.95, 211.3, 128.95]], 0.4)
for t, *b in (
    ("SEL.", 195.5, 93.5, 205, 96.2),
    ("MIXER", 183, 105.3, 191.8, 108),
    ("VIDEO", 196, 105.3, 204.2, 108),
    ("SCRATCH", 206.5, 105.3, 218.5, 108),
    ("BROWSE", 176, 120.2, 186, 123),
    ("SAMPLE", 188.7, 120.2, 198.9, 123),
    ("EFX", 203.3, 120.2, 209.2, 123),
    ("RECORD", 213.8, 120.2, 223.8, 123),
    ("AUDIO", 175.9, 127.6, 184.9, 130.4),
    ("VIDEO", 214.9, 127.6, 224.3, 130.4),
    ("DECK", 187, 157.4, 197.7, 160.2),
    ("MASTER", 202, 157.4, 216, 160.2),
    ("A/C", 189.8, 165, 198, 167.8),
    ("B/D", 202, 165, 210, 167.8),
    ("PEAK", 197, 173, 203, 175.2),
    ("+10", 197.5, 178.9, 202.3, 181),
    ("+6", 197.7, 184.9, 202.3, 187),
    ("0", 198.6, 190.9, 201.3, 193),
    ("−6", 197.7, 196.9, 202.3, 199),
    ("−10", 197.2, 202.9, 202.3, 205),
    ("−20", 196.6, 208.9, 202.7, 211),
    ("dB", 197.7, 212.4, 202.3, 214.5),
):
    P.text(t, T.box(*b), color=WHITE)
for t, k, *b in (
    ("LOAD", "load_ac", 179, 66, 192.3, 69),
    ("LOAD", "load_bd", 208, 66, 221, 69),
    ("BACK", "back", 179, 99, 192.5, 102.2),
    ("FWD", "fwd", 210.5, 99, 221, 102.2),
    ("CF MODE", "cf_mode", 193.3, 127.4, 207, 130.6),
):
    P.text(t, T.box(*b), color=WHITE, on=f"browse.{k}")
P.text(
    "A/C",
    T.box(179, 69.4, 188.8, 72.2),
    color=WHITE,
    on="browse.load_ac",
    note="the C stands black in a small white field with round corners",
)
P.text(
    "B/D",
    T.box(211, 69.4, 220.8, 72.2),
    color=WHITE,
    on="browse.load_bd",
    note="the D stands black in a small white field with round corners",
)
P.print(
    "printed_dots", [195.6, 155.75, 204.2, 156.55], "DIM", points=[[195.97, 156.15], [203.78, 156.15]], dot_mm=0.75, color=WHITE
)
lines(
    [[177.84 + 4.425 * i, y0, 177.84 + 4.425 * i, y1] for i in range(11) for y0, y1 in ((228.53, 237.19), (243.69, 252.37))], 0.34
)
# column at the right edge
P.print(
    "printed_box",
    [372.0, 11.06, 396.93, 16.0],
    "DIM",
    color=WHITE,
    corner_r=1.64,
    note="white field with black letters, the head of the frame",
)
frame("F1140")
P.text("MASTER", T.box(374.5, 11.6, 394, 15.6), color=BLACK)
ring = [
    [round(384.5 + 10.5 * math.sin(math.radians(a)), 2), round(30.5 - 10.5 * math.cos(math.radians(a)), 2)]
    for a in range(-120, 121, 30)
]
P.print("printed_dots", [373.6, 19.6, 395.4, 36.2], "DIM", points=ring, dot_mm=0.8, color=WHITE)
P.text("-∞", T.box(375, 38.4, 380.8, 41.2), color=WHITE)
P.text("0", T.box(389.5, 38.4, 393, 41.2), color=WHITE)
P.text("LEVEL", T.box(378, 42.2, 391, 45.3), color=WHITE)
P.print(
    "printed_icon",
    [371.55, 51.0, 397.2, 64.8],
    "DIM",
    icon="white field with a roof: the head of LINE TO MASTER",
    color=WHITE,
    outline=[[371.8, 58.0], [384.4, 51.1], [396.9, 58.0], [397.15, 58.5], [397.15, 64.8], [371.55, 64.8], [371.55, 58.5]],
)
P.print(
    "printed_path",
    [371.99, 64.8, 397.2, 115.3],
    "DIM",
    color=WHITE,
    line_mm=0.85,
    points=[
        [396.75, 87.0],
        [396.75, 64.8],
        [372.0, 64.8],
        [372.0, 113.2],
        [373.4, 114.9],
        [395.3, 114.9],
        [396.75, 113.2],
        [396.75, 93.0],
    ],
    note="frame of LINE TO MASTER; its right line stops at y 87 and goes on at y 93 because a screw sits there",
)
P.text("LINE TO", T.box(375, 57.0, 394, 60.2), color=BLACK)
P.text("MASTER", T.box(374, 60.3, 395, 63.4), color=BLACK)
P.text("LINE 1", T.box(372.8, 83.2, 382, 86), color=WHITE)
P.text("LINE 2", T.box(387, 83.2, 396.3, 86), color=WHITE)
P.text("PAN", T.box(379, 86.5, 390, 89.5), color=WHITE)
P.text("-∞", T.box(374.3, 107.3, 380.5, 110), color=WHITE)
P.text("0", T.box(389, 107.3, 392.5, 110), color=WHITE)
P.text("LEVEL", T.box(378, 110.6, 391, 113.5), color=WHITE)
for x, y, big in ((15.5, 30.5, None), (15.5, 76.0, None), (15.5, 101.0, None), (384.45, 76.0, 1.2), (384.45, 101.0, None)):
    ring_of_dots(x, y, big=big)

# ---- 11. print on the walls ------------------------------------------------------------------------------------------------
P.brand([130, 20.5, 270, 31.6], "DIMF", "maker logo, 140 mm wide", face="front")
P.text("PHONES", [11.2, 26.7, 26.8, 29.1], "M35F", face="front", color=WHITE)
P.brand([247, 28, 387, 39], "REARP", "maker logo, 140 mm wide", face="rear")


def wall(kind, rect, **kw):
    P.print(kind, r2(rect), "M35R", face="rear", color=kw.pop("color", WHITE), **kw)


def word(text, x0, z0, x1, z1, color=WHITE, **kw):
    P.text(text, [x0, z0, x1, z1], "M35R", face="rear", color=color, **kw)


for x0, x1 in ((4.9, 32.7), (33.3, 74.7), (75.3, 141.7), (142.3, 168.0)):
    wall("printed_box", [x0, 41.52, x1, 46.45], corner_r=2.0, note="white field, only its two upper corners are round")
word("MIC", 16.0, 42.6, 22.6, 45.2, BLACK)
word("LINE 1", 38.3, 42.6, 50.2, 45.2, BLACK, note="the 1 stands white in a small black field")
word("LINE 2", 58.4, 42.6, 70.2, 45.2, BLACK, note="the 2 stands white in a small black field")
wall("printed_line", [53.85, 42.4, 54.15, 45.7], color=BLACK, line_mm=0.3, points=[[54.0, 42.4], [54.0, 45.7]])
word("MASTER OUT", 98.0, 42.6, 121.3, 45.2, BLACK)
word("USB", 155.2, 42.6, 162.6, 45.2, BLACK)
wall(
    "printed_icon",
    [147.4, 42.34, 154.3, 45.93],
    color=BLACK,
    icon="USB fork (draw a plain one)",
    outlines=[
        [[154.2, 43.6], [154.2, 44.7], [153.1, 44.7], [153.1, 43.6]],
        [[153.2, 44.0], [153.2, 44.3], [148.4, 44.3], [148.4, 44.0]],
        [[148.6, 43.6], [148.6, 44.7], [147.4, 44.15]],
    ],
)
for pts in (
    [[5.0, 9.3], [5.0, 40.4]],
    [[9.2, 4.2], [30.2, 4.2], [33.0, 7.0], [33.0, 40.5]],
    [[33.0, 7.0], [35.8, 4.2], [72.2, 4.2], [75.0, 7.0], [75.0, 40.5]],
    [[54.0, 4.2], [54.0, 40.4]],
    [[75.0, 7.0], [77.8, 4.2], [139.2, 4.2], [142.0, 7.0], [142.0, 40.5]],
    [[142.0, 7.0], [144.8, 4.2], [165.2, 4.2], [168.0, 7.0], [168.0, 40.5]],
    [[202.05, 10.5], [202.05, 45.6]],
    [[224.6, 4.1], [224.6, 45.6]],
):
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    wall(
        "printed_path" if len(pts) > 2 else "printed_line",
        [min(xs) - 0.18, min(zs) - 0.18, max(xs) + 0.18, max(zs) + 0.18],
        points=pts,
        line_mm=0.36,
    )
for x0, x1 in ((13.67, 24.62), (116.36, 127.31)):
    wall("printed_frame", [x0, 27.95, x1, 34.39], line_mm=0.35, corner_r=0.3)
    for t, z in (("TIP:HOT", 32.55), ("RING:COLD", 30.5), ("SLEEVE:GND", 28.4)):
        n = dict(zip(("TIP:HOT", "RING:COLD", "SLEEVE:GND"), (7.4, 9.5, 10.1)))[t]
        word(t, round(x1 - 0.4 - n, 2), z, round(x1 - 0.4, 2), round(z + 1.35, 2))
word("(BALANCED)", 113.7, 36.7, 129.3, 39.2)
word("(UNBALANCED)", 79.0, 36.7, 97.2, 39.2)
word("L", 110.8, 26.6, 112.2, 28.6)
word("R", 131.4, 26.6, 133.0, 28.6)
for x in (95.6, 68.7, 39.4):
    word("L", x - 0.7, 28.5, x + 0.7, 30.5)
    word("R", x - 0.8, 14.1, x + 0.8, 16.2)
word("POWER", 178.0, 42.2, 191.3, 45.0)
word("ON", 186.3, 26.6, 190.2, 28.6)
word("OFF", 175.3, 26.6, 180.8, 28.6)
wall(
    "printed_icon",
    [191.0, 26.7, 194.1, 27.8],
    icon="button pressed in",
    outline=[
        [191.0, 26.7],
        [194.1, 26.7],
        [194.1, 26.95],
        [193.6, 26.95],
        [193.6, 27.8],
        [191.5, 27.8],
        [191.5, 26.95],
        [191.0, 26.95],
    ],
)
wall(
    "printed_icon",
    [181.6, 26.7, 184.7, 28.8],
    icon="button standing out",
    outline=[
        [181.6, 26.7],
        [184.7, 26.7],
        [184.7, 26.95],
        [184.2, 26.95],
        [184.2, 28.8],
        [182.1, 28.8],
        [182.1, 26.95],
        [181.6, 26.95],
    ],
)
word("DC IN", 208.8, 42.2, 218.2, 45.0)
word("DC12V 1.3A", 205.8, 26.6, 221.6, 28.7)
word("ONLY", 209.9, 23.3, 217.3, 25.4)
wall(
    "printed_icon",
    [208.9, 30.7, 218.2, 33.5],
    icon="polarity of the plug: minus outside, plus inside",
    line_mm=0.2,
    outlines=[
        [[218.2, 32.1], [216.8, 33.5], [215.4, 32.1], [216.8, 30.7]],
        [[211.7, 32.1], [210.3, 33.5], [208.9, 32.1], [210.3, 30.7]],
        [[214.5, 32.1], [213.5, 33.1], [212.5, 32.1], [213.5, 31.1]],
    ],
)
wall(
    "printed_icon",
    [362.87, 12.25, 367.21, 18.46],
    icon="padlock (draw a plain one)",
    outlines=[
        [[362.9, 12.3], [367.2, 12.3], [367.2, 15.6], [362.9, 15.6]],
        [
            [363.6, 15.6],
            [364.2, 15.6],
            [364.2, 17.2],
            [365.0, 17.9],
            [365.9, 17.2],
            [365.9, 15.6],
            [366.5, 15.6],
            [366.5, 17.4],
            [365.0, 18.46],
            [363.6, 17.4],
        ],
    ],
)

# ---- 12. spare parts -------------------------------------------------------------------------------------------------------
PAGE = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-mc3000-spare-parts-dn-mc3000/"
SHOP = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for part, number, picture, shows, of in (
    (
        "knob_master",
        "412510031005P",
        "380581/112116/knob-eq-mid-low-etc-denon-part-2__48787.1544686701.jpg",
        "the large knob, white rib over the edge",
        None,
    ),
    (
        "knob_grey",
        "941412005100P",
        "380894/112192/knob-miclevel-phones-filter-denon-part-2__09506.1544686751.jpg",
        "the grey knob",
        None,
    ),
    (
        "knob_white_top",
        "9587045709",
        "381068/112261/knob-level-front-panel-mic-mid-low-high-denon-part-3__24764.1544686785.jpg",
        "the knob with the white top",
        None,
    ),
    (
        "fader_cap",
        "9587013401",
        "381064/112258/knob-fader-channel-cross-denon-part-6__03606.1544686784.jpg",
        "the fader cap",
        None,
    ),
    (
        ["jog_rim", "jog_plate"],
        "941412004120P",
        "380891/112189/jog-wheel-assy-denon-mc3000-mc6000-2__79870.1544686750.jpg",
        "wheel and plate, the same as on the DN-MC6000 and DN-SC2000",
        None,
    ),
    (
        "jack_635",
        "9587060904",
        "381072/112264/jack-heaphone-jk305-denon-part-2__58100.1544686787.jpg",
        "the jack without washer and nut",
        None,
    ),
    ("usb_b", "941643004210P", "380973/112214/jack-usb-jk200-denon-part-2__00206.1544686763.jpg", "the USB socket", None),
    (
        "power_switch",
        "941661002570S",
        "380998/112222/power-switch-dnmc6000-denon-dnmc6000-3__06583.1544686768.jpg",
        "the switch behind the button",
        None,
    ),
    (
        "pitch_cap",
        "941674004620P",
        "381045/112250/yhst-15436568105612_2267_1237144__81146.1544686780.jpg",
        "the pitch slider under the cap, with its flat lever",
        None,
    ),
):
    P.spare(part, number, SHOP + picture, PAGE, shows, of)

# ---- 13. proof and words ---------------------------------------------------------------------------------------------------
for key_, path in (("HERO", "work/cam-hero-d.json"), ("HERO2", "work/cam-hero2-d.json"), ("HERO3", "work/cam-hero3-d.json")):
    if os.path.exists(f"{P.raw}/{path}"):
        P.camera_file(key_, path)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="the maker's picture is only 723 px wide (0.55 mm a pixel)")
P.gaps = [
    "Inside picture: not found (maker's exploded view and parts list only).",
    "Sheet thickness of the base, wall folds and everything inside: not visible, estimates.",
    "The data sheet gives 460 mm as width in one line and 15.7 inches (400 mm) in the next; the dimension drawing says 400.0.",
    "Whether the low outer ring of the jog turns with the wheel: not seen in any source.",
    "Depth of the leaf shapes and dimples of the jog, of the dish round the flat screws and of the PITCH BEND dish: estimates from shade.",
    "Print on the underside: places and contents are in the detail of base_sheet; the kit has no print layer for the bottom.",
    "Heights of the rubber keys: the manual draws them 2.0 mm high (PITCH BEND 1.0); the photo (lens corrected, about 0.3 mm sure) shows 1.0 to 2.4 mm, the photo is used.",
    "LEVEL knobs: the manual draws them as high as the others (21.2 mm); two photos show them 16.1 to 17.2 mm high, 16.6 is used.",
    "The SEL. knob and the four keys round it touch only as rectangles: each key is cut away in a quarter circle and leaves the round hole free.",
    "The parts list counts eight LEVEL knobs (piece 15); the photos show two. The list is taken as an error or as stock for sister units.",
]
P.brief = dict(
    summary="A flat 400 x 255 x 50 mm black steel box with two 110 mm jog wheels, a two-channel mixer in the middle and milky rubber keys that glow amber, red or green.",
    start_from="Same maker family as DN-MC6000 and DN-MC2000 (jog wheel, fader caps and grey knobs share part numbers).",
    new_shapes=[
        "Jog rim with eight leaf-shaped reliefs and eight pairs of dimples",
        "Four navigation keys cut round a circle",
        "D-shaped rubber keys in an oval dish",
        "White field with a roof (LINE TO MASTER)",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops the deck. CUE: back to the cue point.",
    "DECK CHG. A/C and B/D: each side controls one of two decks; the keys change colour.",
    "Jog: scratch in VINYL MODE, otherwise bends the pitch. SHIFT and jog: search.",
    "SAMP.: EFX.1 to 4 play samples while the lamp is on. CUE 5-8: CUE 1 to 4 become 5 to 8.",
    "LINE TO MASTER: sends LINE 1 and 2 straight to the master, without the computer.",
    "DECK/MASTER switch: what the level meter shows.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
