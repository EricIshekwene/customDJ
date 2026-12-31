"""Traktor Kontrol S4 MK1 packet (2010). Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)
How the numbers were made: the maker's manual shows the top, the rear and the front as artwork true to scale, x and y come from there; heights come from
five close-ups of a real test unit whose cameras were solved together (lens distortion included), the ends and the underside from straight photos of used
units, shapes and finishes from close-ups. The maker states 500 x 322 x 52 mm."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-s4-mk1"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
P.saved = [r for r in P.saved if not str(r.get("shows") or "").startswith("NOT THIS UNIT")]  # MK2 units that were sold as "S4"
MAN = "manual/Traktor_Kontrol_S4_Manual_English.pdf"

# ---- 1. sources -----------------------------------------------------------------------------------------------------------------------
for key, page, title, tag, tol in (
    ("MCOV", 1, "Manual cover: maker render, three-quarter view", "photo", 0.4),
    ("M18", 18, "Manual p.18: whole top, artwork true to scale", "drw", 0.4),
    ("M75", 75, "Manual p.75: left deck, artwork true to scale", "drw", 0.25),
    ("M79", 79, "Manual p.79: effect unit close up, words and keys", "drw", 0.15),
    ("M84", 84, "Manual p.84: deck display close up", "drw", 0.15),
    ("M91", 91, "Manual p.91: display figures and LOAD key close up", "drw", 0.15),
    ("M94", 94, "Manual p.94: OFFSET keys and tempo fader close up", "drw", 0.15),
    ("M96", 96, "Manual p.96: loop encoders and keys close up", "drw", 0.15),
    ("M102", 102, "Manual p.102: hot cue keys close up", "drw", 0.15),
    ("M106", 106, "Manual p.106: CUE and PLAY keys close up", "drw", 0.15),
    ("M107", 107, "Manual p.107: SYNC key close up", "drw", 0.15),
    ("M108", 108, "Manual p.108: SHIFT key close up", "drw", 0.15),
    ("M109", 109, "Manual p.109: mixer, artwork true to scale", "drw", 0.25),
    ("M110", 110, "Manual p.110: main level and its lamps close up", "drw", 0.15),
    ("M113", 113, "Manual p.113: gain and FX send keys close up", "drw", 0.15),
    ("M114", 114, "Manual p.114: EQ and FILTER knobs close up", "drw", 0.15),
    ("M115", 115, "Manual p.115: CUE key close up", "drw", 0.15),
    ("M118", 118, "Manual p.118: SNAP, MASTER, QUANT close up", "drw", 0.15),
    ("M121", 121, "Manual p.121: BROWSE encoder and BROWSE key close up", "drw", 0.15),
    ("M122", 122, "Manual p.122: effect unit, artwork true to scale, 3.7 px per mm", "drw", 0.15),
    ("M125", 125, "Manual p.125: loop recorder close up", "drw", 0.15),
    ("M133", 133, "Manual p.133: rear panel, left part, MIDI and FOOTSWITCH", "drw", 0.25),
    ("M134", 134, "Manual p.134: rear panel, MAIN OUT and INPUT CHANNEL D", "drw", 0.25),
    ("M135", 135, "Manual p.135: rear panel, INPUT CHANNEL C", "drw", 0.25),
    ("M136", 136, "Manual p.136: rear panel, power and USB; front panel with side outlines of knobs and caps", "drw", 0.25),
    ("M138", 138, "Manual p.138: left deck and half the mixer, artwork true to scale, 2.9 px per mm", "drw", 0.15),
    ("M178", 178, "Manual p.178: connection drawing, rear view with the outlines of the knobs above it", "drw", 0.25),
    ("M191", 191, "Manual p.191: rear panel, security slot and ground terminal", "drw", 0.3),
    ("M195", 195, "Manual p.195: sockets", None, None),
    ("M197", 197, "Manual p.197: power supply data and depth of the unit", None, None),
    ("M198", 198, "Manual p.198: height, width and weight", None, None),
):
    P.source(key, MAN, page=page, title=title, tag=tag, tol=tol)
for key, file, title, tol in (
    ("EQ", "photo/bonedo_EQ_Sektion_mit_Filter_Traktor_Kontrol_S4_01.jpg", "Test unit, mixer from above right, 2796 px", 0.2),
    (
        "FXP",
        "photo/bonedo_effektsektion_Traktor_Kontrol_S4.jpg",
        "Test unit, rear left corner: FX 1 row, step, DECK C, LOAD, 2744 px",
        0.2,
    ),
    (
        "JW",
        "photo/googleapis_Jogwheel__Traktor_Kontrol_S4.jpg",
        "Test unit, left deck with the jog wheel from the front left, 1591 px",
        0.2,
    ),
    ("TC", "photo/bonedo_Transcueloompler_Traktor_Kontrol_S4_01.jpg", "Test unit, left deck keys and tempo fader, 2794 px", 0.2),
    ("BK", "photo/googleapis_Backpanel_Traktor_Kontrol_S4.jpg", "Test unit, whole unit from behind and above, 2400 px", 0.3),
    ("BR", "photo/bonedo_Browserencoder_Traktor_Kontrol_S4.jpg", "Test unit, BROWSE encoder close up", 0.3),
    ("LR", "photo/googleapis_Looprecorder_Traktor_Kontrol_S4.jpg", "Test unit, loop recorder and browse panel from above", 0.3),
    ("SA", "photo/googleapis_Samples_Traktor_Kontrol_S4.jpg", "Test unit, sample and loop keys close up, off", 0.3),
    ("FA", "photo/bonedo_Fadersektion_Traktor_Kontrol_S4_01.jpg", "Test unit, channel faders and crossfader close up", 0.3),
    ("DI", "photo/bonedo_Display_Traktor_Kontrol_S4_01.jpg", "Test unit, deck display and keys lit", 0.3),
    ("PF", "photo/bonedo_Pitchfader_Traktor_Kontrol_S4.jpg", "Test unit, tempo fader and OFFSET keys close up", 0.3),
    ("DS", "photo/bonedo_Deckswitch_Traktor_Kontrol_S4.jpg", "Test unit, step, rail and DECK C key close up", 0.3),
    ("VO", "photo/bonedo_Vorhoere_Traktor_Kontrol_S4.jpg", "Test unit, front wall, PHONES and knobs popped out", 0.4),
    ("VV", "photo/bonedo_vorhoere-versenkt_Traktor_Kontrol_S4.jpg", "Test unit, front wall, knobs pushed in", 0.4),
    ("OU", "photo/googleapis_Outputs_Traktor_Kontrol_S4.jpg", "Test unit, rear wall, lock, ground, MAIN OUT", 0.35),
    ("INP", "photo/googleapis_Inputs_Traktor_Kontrol_S4.jpg", "Test unit, rear wall, INPUT CHANNEL D and C", 0.35),
    ("SIZE", "photo/bonedo_Vergleich_VMS4_Groesse.jpg", "Test unit, whole front straight on", 0.5),
    ("END_L", "photo/yimg_i-img1200x847-17866197910523bclsxl34.jpg", "Used unit, left end straight on at desk height", 0.6),
    (
        "END_L2",
        "photo/yimg_i-img899x600-17847997873842ing9ar33.jpg",
        "Second used unit, left end straight on at desk height",
        0.6,
    ),
    ("END_R", "photo/yimg_i-img1200x847-17866197651708ernfhm35.jpg", "Used unit, right end straight on at desk height", 0.6),
    (
        "END_R2",
        "photo/yimg_i-img899x600-1784799776602593prak6358.jpg",
        "Second used unit, right end straight on at desk height",
        0.6,
    ),
    ("UNDER", "photo/yimg_i-img1200x1200-17817613750026drh03t35.jpg", "Used unit, whole underside, square to the camera", 0.6),
    (
        "UNDER2",
        "photo/yimg_i-img1200x1200-17832363992012dyvo9j35.jpg",
        "Second used unit, whole underside, square to the camera",
        0.6,
    ),
    ("LABEL", "photo/yimg_i-img1200x1200-17817613752997kk2yqh35.jpg", "Used unit, rating label and stickers close up", 0.6),
    ("TOPW", "photo/yimg_i-img1200x1200-17817613639716g1b6fq6338.jpg", "Used unit, whole top straight from above", 0.5),
    (
        "TOPL",
        "photo/yimg_i-img1200x1200-1781761364308289olc76338.jpg",
        "Used unit, left two thirds of the top straight from above",
        0.3,
    ),
    (
        "TOPR",
        "photo/yimg_i-img1200x1200-17817613646124btarp26338.jpg",
        "Used unit, right two thirds of the top straight from above",
        0.3,
    ),
    ("REARP", "photo/yimg_i-img1200x847-17866198277398oqklgm1083.jpg", "Used unit, whole rear straight on", 0.6),
    ("FRONTP", "photo/yimg_i-img1200x846-17866197371882hgbzpt37.jpg", "Used unit, whole front straight on", 0.6),
    ("LIT", "photo/pcdn_KontrolS4_buttons.jpg", "Review unit, right deck straight from above, switched on", 0.5),
    ("LIT2", "photo/pcdn_KontrolS4_bright.jpg", "Review unit, whole unit from above, lights at full strength", 0.8),
    ("CAPS", "photo/pcdn_KontrolS4_thumb2.jpg", "Review unit, fader caps close up", 0.4),
    ("POPUP", "photo/pcdn_KontrolS4_front.jpg", "Review unit, front knobs in their wells", 0.4),
    ("REAR21", "photo/pcdn_KontrolS4_back21.jpg", "Review unit, INPUT CHANNEL D straight on", 0.4),
    (
        "CORNER",
        "photo/marktplaats_650e2b94-db1a-46c3-a1fe-724938b1fd1e.jpg",
        "Used unit, rear left corner from above: rim fields, brushed plates, FX 1",
        0.4,
    ),
    ("SCREWS", "photo/pcdn_screw-collection-640x303.jpg", "Repair guide: the case screws laid out, two kinds", 0.6),
    ("INSIDE", "photo/pcdn_kontrol-s4-back-off-640x303.jpg", "Repair guide: bottom off, circuit boards from below", 1.0),
    (
        "W_IN_D",
        "photo/djworx_native-instruments-kontrol-s4_6466818859_o.jpg",
        "Studio photo, rear wall straight on: INPUT CHANNEL D, 5184 px",
        0.1,
    ),
    (
        "W_IN_C",
        "photo/djworx_native-instruments-kontrol-s4_6466817375_o.jpg",
        "Studio photo, rear wall straight on: MIC, INPUT CHANNEL C, FOOTSWITCH, MIDI, 5184 px",
        0.1,
    ),
    (
        "W_POWER",
        "photo/djworx_native-instruments-kontrol-s4_6466814485_o.jpg",
        "Studio photo, rear wall straight on: MIDI IN, USB, DC, ON/OFF, 5184 px",
        0.1,
    ),
    (
        "W_OUT",
        "photo/djworx_native-instruments-kontrol-s4_6460368921_o.jpg",
        "Studio photo, rear wall straight on: MAIN OUT, 5184 px",
        0.1,
    ),
    (
        "W_FRONT",
        "photo/djworx_native-instruments-kontrol-s4_6460354517_o.jpg",
        "Studio photo, front wall straight on: PHONES and knobs, 5184 px",
        0.1,
    ),
    (
        "W_SIDE",
        "photo/djworx_native-instruments-kontrol-s4_6460352189_o.jpg",
        "Studio photo along the rear wall: how far the sockets stand out",
        0.3,
    ),
    (
        "C_JOG",
        "photo/djworx_native-instruments-kontrol-s4_6466812361_o.jpg",
        "Studio photo, jog wheel from the front, low, 36 px per mm",
        0.2,
    ),
    (
        "C_JOG2",
        "photo/djworx_native-instruments-kontrol-s4_6460367019_o.jpg",
        "Studio photo, left jog wheel from the left side",
        0.2,
    ),
    (
        "C_JOG3",
        "photo/djworx_native-instruments-kontrol-s4_6459372085_o.jpg",
        "Studio photo, left jog wheel from the front left",
        0.2,
    ),
    (
        "C_KNOB",
        "photo/djworx_native-instruments-kontrol-s4_6460361799_o.jpg",
        "Studio photo, title print and effect knob 1 from above",
        0.1,
    ),
    (
        "C_KNOB2",
        "photo/djworx_native-instruments-kontrol-s4_6460364259_o.jpg",
        "Studio photo along the FX 1 row, knob in profile",
        0.1,
    ),
    (
        "C_BKEY",
        "photo/djworx_native-instruments-kontrol-s4_6460358769_o.jpg",
        "Studio photo, BROWSE key lit blue, 105 px per mm",
        0.05,
    ),
    (
        "C_REC",
        "photo/djworx_native-instruments-kontrol-s4_6460356691_o.jpg",
        "Studio photo, loop recorder panel from above, 55 px per mm",
        0.1,
    ),
    (
        "C_BROWSE",
        "photo/djworx_native-instruments-kontrol-s4_6459381697_o.jpg",
        "Studio photo, BROWSE encoder, SNAP, MASTER, QUANT",
        0.1,
    ),
    (
        "C_BROWSE2",
        "photo/djworx_native-instruments-kontrol-s4_6459374687_o.jpg",
        "Studio photo, SNAP, MASTER, QUANT lit orange",
        0.1,
    ),
    (
        "C_EQ",
        "photo/djworx_native-instruments-kontrol-s4_6459380247_o.jpg",
        "Studio photo, mixer strip C: MID, LOW, FILTER, CUE",
        0.1,
    ),
    (
        "C_FILTER",
        "photo/djworx_native-instruments-kontrol-s4_6459379055_o.jpg",
        "Studio photo, FILTER knob alone, 100 px per mm",
        0.05,
    ),
    (
        "C_CAP",
        "photo/djworx_native-instruments-kontrol-s4_6459378085_o.jpg",
        "Studio photo, channel fader cap close up, 60 px per mm",
        0.1,
    ),
    (
        "C_LOOP",
        "photo/djworx_native-instruments-kontrol-s4_6459377055_o.jpg",
        "Studio photo, loop IN and OUT keys, 90 px per mm",
        0.05,
    ),
    (
        "C_REC2",
        "photo/djworx_native-instruments-kontrol-s4_6459375807_o.jpg",
        "Studio photo, loop recorder panel from the front right",
        0.1,
    ),
    ("C_DECKD", "photo/djworx_native-instruments-kontrol-s4_6459373181_o.jpg", "Studio photo, DECK D key, 130 px per mm", 0.05),
    (
        "C_SIZE",
        "photo/djworx_native-instruments-kontrol-s4_6459371001_o.jpg",
        "Studio photo, SIZE encoder and display figures lit",
        0.1,
    ),
    ("C_KEYS", "photo/djworx_native-instruments-kontrol-s4_6459369613_o.jpg", "Studio photo, loop, sample and hot cue keys", 0.1),
    (
        "C_DISP",
        "photo/djworx_native-instruments-kontrol-s4_6459368135_o.jpg",
        "Studio photo, display strip straight on, 42 px per mm",
        0.1,
    ),
    ("C_TEMPO", "photo/djworx_native-instruments-kontrol-s4_6459366927_o.jpg", "Studio photo, tempo fader, 60 px per mm", 0.1),
    ("C_KEYS2", "photo/djworx_native-instruments-kontrol-s4_6459365479_o.jpg", "Studio photo, key field from the front", 0.1),
    ("C_SYNC", "photo/djworx_native-instruments-kontrol-s4_6459364149_o.jpg", "Studio photo, SYNC key, 81 px per mm", 0.05),
    (
        "C_PLAY",
        "photo/djworx_native-instruments-kontrol-s4_6459363067_o.jpg",
        "Studio photo, CUE and PLAY keys, 85 px per mm",
        0.05,
    ),
    (
        "C_LOW",
        "photo/djworx_native-instruments-kontrol-s4_6459361535_o.jpg",
        "Studio photo, keys from the front left, low: height above the plate",
        0.1,
    ),
    (
        "C_MIX",
        "photo/djworx_native-instruments-kontrol-s4_6459360579_o.jpg",
        "Studio photo, whole mixer from the front left above, lamps on",
        0.3,
    ),
    (
        "C_DECK",
        "photo/djworx_native-instruments-kontrol-s4_6459358691_o.jpg",
        "Studio photo, whole left deck and left mixer strips, lamps on",
        0.3,
    ),
    (
        "C_WHOLE",
        "photo/djworx_native-instruments-kontrol-s4_6459357253_o.jpg",
        "Studio photo, whole unit from the front above, lamps on",
        0.4,
    ),
):
    P.source(key, file, title=title, tag="photo", tol=tol)

# ---- 2. body --------------------------------------------------------------------------------------------------------------------------
W = pub(500, "M198", "Width: 50cm")
D = pub(322, "M197", "Depth: 32.2cm")
FXZ = pub(52.0, "M198", "Height: 5.2cm = desk to the raised strip at the rear, without the knobs", 0.8)
STEP = photo(5.08, "EQ+FXP+JW+TC+BK", "height of the raised strip above the deck plates, five photos solved together", 0.12)
ZD = FXZ - STEP
FOOT = ZD - photo(43.3, "END_L+UNDER", "deck plate to the lowest ridge of the underside", 0.4)
SY0, SY1 = photo(49.2, "FXP+BK", "upper edge of the step", 0.15), photo(53.25, "FXP+BK", "foot of the step", 0.15)
P.slope(
    [(0, FXZ), (SY0, FXZ), (SY1, ZD), (D, ZD)],
    "FXP+BK",
    note="the effect strip at the rear is a raised bar: level at 52.0 mm, a slanted face from y 49.2 down to y 53.25, then the level deck and mixer plates at 46.9 mm",
)
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S4 (MK1)",
    maker="Native Instruments GmbH",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2010, "C_WHOLE", "launch pictures of 2010; tests of February 2011"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
BODY, TOPC, GLOSS = "#161617", "#1f1e20", "#0b0b0c"
P.body(
    W,
    D,
    FXZ,
    FOOT,
    corner_r=est(0.6, "corners look sharp from above on every picture", 0.4),
    published=dict(
        width_mm=pub(500, "M198"),
        depth_mm=pub(322, "M197"),
        height_mm=pub(52, "M198", "desk to the raised strip, without knobs"),
        weight_kg=pub(3.4, "M198"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=FOOT,
        deck_plate_above_desk_mm=ZD,
        raised_strip_above_deck_mm=STEP,
        step_upper_edge_y_mm=SY0,
        step_foot_y_mm=SY1,
        overall_height_mm=FXZ + photo(21.1, "FXP+JW", "pointer rib of the effect knobs above the strip", 0.3),
    ),
    feet=dict(count=6, shape="square", centres_mm=None),
    engine=dict(
        body_color=BODY,
        face_color=BODY,
        top_color=TOPC,
        legend_color="#e2e3e4",
        legend_dim_color="#9aa0a4",
        top_roughness=0.36,
        top_metalness=0.35,
        modules=[
            dict(id="deck_left", x=[0, 153], color=TOPC),
            dict(id="mixer", x=[153, 347], color=GLOSS),
            dict(id="deck_right", x=[347, 500], color=TOPC),
        ],
    ),
    seams=[
        dict(x=photo(152.95, "EQ+FXP", "gap between deck plate and mixer", 0.2)),
        dict(x=photo(347.0, "BK", "gap between mixer and deck plate", 0.3)),
    ],
)
P.specs = dict(
    power="9 V DC, 1200 mA (label on the unit: 9-20 V), or USB bus with dimmed lights",
    weight_kg=3.4,
    audio="4 in, 4 out",
    jog="touch sensitive plastic top",
)

# ---- 3. shapes: knobs --------------------------------------------------------------------------------------------------------------------
BLACK, KEY, FACE, INK = "#19191a", "#1b1b1c", "#c9d6de", "#2c2c2e"
WHITE, ORANGE, CYAN, DIM = "#e2e3e4", "#d8452a", "#7f93a3", "#9aa0a4"


def flutes(n, r0, z0, r1, z1, dia, depth, first=0.0):
    """n round grooves down the side of a knob; r0 at height z0 to r1 at height z1 is the leaning side they are cut into"""
    out, a0, a1 = [], r0 + dia / 2 - depth, r1 + dia / 2 - depth
    for i in range(n):
        a = math.radians(first + 360 * i / n)
        u, v = math.sin(a), -math.cos(a)
        out.append(
            dict(
                cyl=[dia, round(math.hypot(z1 - z0, a1 - a0), 2)],
                at=[round(u * a0, 3), round(v * a0, 3), z0],
                axis=[round(u * (a1 - a0), 4), round(v * (a1 - a0), 4), round(z1 - z0, 3)],
                cut=True,
            )
        )
    return out


# side outline of the pot knob: laid over the test photos of this unit with their solved cameras, the edges agree within 0.3 mm
KN = [
    [6.6, 0.4],
    [7.45, 0.4],
    [7.62, 1.0],
    [7.62, 2.89],
    [7.6, 3.24],
    [6.98, 4.12],
    [6.27, 5.0],
    [5.95, 5.7],
    [5.86, 6.76],
    [5.8, 8.52],
    [5.77, 10.27],
    [5.71, 11.67],
    [5.63, 13.79],
    [5.59, 15.55],
    [5.53, 17.31],
    [5.46, 19.07],
    [5.44, 19.77],
    [5.03, 20.13],
    [4.17, 20.56],
]
RIB = [
    [0.35, 20.3],
    [0.35, 21.1],
    [4.9, 21.1],
    [5.45, 20.95],
    [5.8, 20.5],
    [5.9, 19.8],
    [6.32, 6.3],
    [6.55, 5.2],
    [6.0, 5.2],
    [5.0, 20.0],
]  # white rib over the edge, seen from the side
P.part(
    "knob_small",
    "Potentiometer knob (EQ, effects, MAIN, DRY/WET)",
    "knob",
    dict(
        dia=photo(15.24, "FXP+JW", "skirt", 0.2),
        h=photo(20.56, "FXP+JW", "top face above its panel", 0.3),
        top_dia=photo(8.33, "FXP", "flat top", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        body_dia_bottom=photo(11.9, "FXP+JW", "at 5.7 mm", 0.3),
        body_dia_top=photo(10.9, "FXP+JW", "at 19.8 mm", 0.3),
        gap_under_skirt=photo(0.4, "FXP", "skirt underside above the panel", 0.3),
        pointer_top=photo(21.1, "FXP", "top of the white rib", 0.3),
        pointer_w=photo(1.0, "C_KNOB", "white rib", 0.1),
        flute_count=photo(12, "C_KNOB", "grooves, counted", 0),
        ring_print_outer_dia=photo(17.96, "EQ+FXP", "printed ring round the knob", 0.15),
    ),
    profile=dict(
        kind="turned, 12 grooves, white rib",
        c="photo",
        src="FXP+JW",
        tol=0.3,
        base="the panel it stands on",
        solids=[dict(rz=KN)]
        + flutes(12, 5.95, 5.9, 5.44, 19.8, 1.9, 0.4, 15)
        + [dict(pts=RIB, d=1.0, turn=270, colour="#f2f2f2"), dict(cyl=[7.0, 1.2], at=[0, 0, 0], colour="#0c0c0d")],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white pointer",
    detail=[
        "12 shallow round grooves from 5.9 mm up to the top edge.",
        "The white rib runs from the middle of the top over the edge and down the side to the skirt.",
        "The skirt stands 0.4 mm above the panel.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M109", "ends of the printed ring", 6)),
    mount="push fit on the shaft",
    refs=[
        ("C_KNOB", "effect knob 1 from above, 60 px per mm"),
        ("C_KNOB2", "the same knob in profile"),
        ("EQ", "EQ knobs"),
        ("M109", "plan of every knob"),
    ],
    build=["Revolve the outline.", "Cut 12 round grooves 30 degrees apart.", "Add the white rib that bends over the edge."],
    unknown=["shaft bore"],
    same_as="knob_small of the S4 MK2 (outline proved on photos of this unit)",
)
GAIN = [
    [6.6, 1.7],
    [7.45, 1.7],
    [7.62, 2.2],
    [7.62, 3.6],
    [7.4, 4.1],
    [6.6, 5.0],
    [6.05, 5.7],
    [5.92, 6.4],
    [5.6, 14.6],
    [5.3, 15.3],
    [4.7, 15.75],
    [4.2, 15.75],
    [3.6, 15.5],
    [2.6, 15.3],
    [0.0, 15.25],
]
P.part(
    "encoder_gain",
    "GAIN encoder knob",
    "encoder",
    dict(
        dia=photo(15.24, "FXP", "skirt", 0.3),
        h=photo(15.75, "FXP+BK", "top above the raised strip", 0.4),
        ring_dia=photo(17.96, "EQ+FXP", "printed ring", 0.15),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color=BLACK, ribs=12),
    dims=dict(
        gap_under_skirt=photo(1.7, "FXP", "skirt underside above the strip, bright shaft in the gap", 0.4),
        body_dia_bottom=photo(11.9, "FXP", "same body as the pot knob", 0.3),
        flute_count=photo(12, "FXP", "counted", 0),
        dish_dia=photo(9.4, "FXP", "raised rim of the dished top", 0.4),
        dish_depth=est(0.5, "shallow bowl on the close-up", 0.3),
    ),
    profile=dict(
        kind="turned, 12 grooves, dished top",
        c="photo",
        src="FXP+BK",
        tol=0.4,
        base="the panel it stands on",
        solids=[dict(rz=GAIN)]
        + flutes(12, 5.95, 6.2, 5.5, 15.0, 1.9, 0.4, 15)
        + [dict(cyl=[6.0, 2.4], colour="#b9bcbf", metal=True)],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, no pointer",
    detail=["Endless turning, with a push."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    refs=[
        ("FXP", "two gain encoders close up"),
        ("BR", "gain encoders behind the rail"),
        ("M113", "plan"),
        ("BK", "height, seen from behind"),
    ],
    build=["Revolve the outline.", "Cut 12 round grooves.", "Shallow bowl in the top."],
    unknown=["detents per turn"],
    same_as="encoder_gain of the S4 MK2",
)
ENC = [
    [8.2, 2.15],
    [9.2, 2.15],
    [9.44, 2.5],
    [9.44, 3.9],
    [9.15, 4.5],
    [8.35, 5.6],
    [7.95, 6.3],
    [7.83, 6.7],
    [7.52, 15.2],
    [7.1, 15.65],
    [6.42, 15.95],
    [6.1, 15.9],
    [4.9, 15.55],
    [3.6, 15.35],
    [0.0, 15.35],
]
for id, name, src in (
    ("encoder_loop", "Loop encoder knob (MOVE, SIZE)", "C_SIZE"),
    ("encoder_browse", "BROWSE encoder knob", "C_BROWSE"),
):
    loop = id == "encoder_loop"
    P.part(
        id,
        name,
        "encoder",
        dict(
            dia=photo(18.84, "EQ+TC", "skirt", 0.2),
            h=photo(15.7, "EQ+TC", "highest edge above the panel", 0.4),
            ring_dia=photo(22.1 if loop else 22.0, "TC" if loop else "EQ", "printed ring, outer edge", 0.15),
        ),
        look=dict(type="encoder", style="large encoder_large fluted", cap_color=BLACK, body_color=BLACK, ribs=16),
        dims=dict(
            gap_under_skirt=photo(2.1, "EQ+TC", "skirt underside above the panel", 0.3),
            skirt_top=photo(3.7, "EQ+TC", "upper edge of the straight skirt", 0.3),
            body_dia_bottom=photo(15.8, "EQ+TC", "at 6.5 mm", 0.3),
            body_dia_top=photo(15.1, "EQ+TC", "at 15.2 mm", 0.3),
            flute_count=photo(16, src, "grooves, counted", 0),
            dish_dia=photo(12.4, src, "edge of the dished top", 0.4),
            dish_floor_dia=photo(7.2, src, "flat floor", 0.5),
            dish_depth=est(0.6, "shallow bowl on the close-ups", 0.3),
        ),
        profile=dict(
            kind="turned, 16 grooves, dished top",
            c="photo",
            src="EQ+TC",
            tol=0.3,
            base="the panel it stands on",
            solids=[dict(rz=ENC)]
            + flutes(16, 7.83, 6.9, 7.52, 15.4, 2.0, 0.4, 0)
            + [dict(cyl=[6.0, 3.0], colour="#b9bcbf", metal=True)],
        ),
        material="plastic with a soft-touch feel",
        colour=BLACK,
        finish="satin black, no pointer",
        detail=[
            "16 round grooves; their lower ends are round.",
            "It stands clear of the panel, the bright metal shaft of the encoder shows under the skirt.",
        ],
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
        refs=[
            (src, "close up"),
            ("TC" if loop else "BR", "in its place"),
            ("M96" if loop else "M121", "plan"),
            ("END_L" if loop else "EQ", "side view, bright shaft under the skirt"),
        ],
        build=["Revolve the outline.", "Cut 16 round grooves 22.5 degrees apart.", "Shallow bowl in the top."],
        unknown=["detents per turn"],
        same_as=None if loop else "encoder_loop",
    )
FIL = [
    [8.2, 1.5],
    [9.2, 1.5],
    [9.44, 1.7],
    [9.44, 3.2],
    [9.2, 3.8],
    [8.4, 5.0],
    [7.8, 6.0],
    [7.62, 6.6],
    [7.32, 15.15],
    [6.95, 15.6],
    [6.27, 15.9],
]
RIBF = [[1.0, 15.7], [1.0, 16.1], [6.4, 16.1], [7.0, 15.85], [7.4, 15.4], [8.0, 6.3], [8.3, 5.3], [7.5, 5.3], [7.0, 14.9]]
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(
        dia=photo(18.9, "EQ", "skirt", 0.2),
        h=photo(15.9, "EQ", "flat top above the mixer plate", 0.4),
        top_dia=photo(12.5, "EQ", "flat top", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=16),
    dims=dict(
        gap_under_skirt=photo(1.5, "EQ", "skirt underside above the panel", 0.3),
        skirt_top=photo(3.2, "EQ", "upper edge of the straight skirt", 0.3),
        body_dia_bottom=photo(15.24, "EQ", "at 6.6 mm", 0.3),
        body_dia_top=photo(14.64, "EQ", "at 15.15 mm", 0.3),
        pointer_w=photo(1.15, "C_FILTER", "white rib", 0.1),
        flute_count=photo(16, "C_FILTER", "grooves, counted", 0),
        ring_print_outer_dia=photo(22.0, "EQ", "printed ring", 0.1),
    ),
    profile=dict(
        kind="turned, 16 grooves, white rib",
        c="photo",
        src="EQ+C_FILTER",
        tol=0.3,
        base="the panel it stands on",
        solids=[dict(rz=FIL)]
        + flutes(16, 7.6, 6.8, 7.32, 15.3, 2.0, 0.4, 0)
        + [dict(pts=RIBF, d=1.15, turn=270, colour="#f4f4f4"), dict(cyl=[8.0, 2.4], colour="#0c0c0d")],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white pointer over the top and down the side",
    motion=dict(kind="rotate", axis="z", range_deg=drw(314, "M114", "ends of the printed ring", 6)),
    mount="push fit on the shaft",
    refs=[
        ("C_FILTER", "the knob alone, 100 px per mm"),
        ("EQ", "four FILTER knobs"),
        ("C_EQ", "strip C with its FILTER knob"),
        ("M114", "plan"),
    ],
    build=["Revolve the outline.", "Cut 16 round grooves.", "White rib over the edge and down the side."],
    unknown=["shaft bore"],
)
# ---- caps ---------------------------------------------------------------------------------------------------------------------------------------
CAP_X = [
    [-9.87, 1.3],
    [-9.62, 14.2],
    [-9.3, 15.0],
    [-8.6, 15.4],
    [8.6, 15.4],
    [9.3, 15.0],
    [9.62, 14.2],
    [9.87, 1.3],
]  # seen along the short side
CAP_Y = [
    [-5.58, 1.3],
    [-3.75, 14.2],
    [-3.3, 15.0],
    [-2.6, 15.4],
    [2.6, 15.4],
    [3.3, 15.0],
    [3.75, 14.2],
    [5.58, 1.3],
]  # seen from the end
grown = lambda L, g: [[round(x + (g if x > 0 else -g), 2), round(z + (g if z > 5 else 0), 2)] for x, z in L]
CAPS = dict(
    kind="wedge with a white line across the top and down both ends",
    c="photo",
    src="FA+EQ+TC",
    tol=0.3,
    base="the plate the fader sits in",
    solids=[
        dict(pts=CAP_X, d=20, within=dict(pts=CAP_Y, d=40, turn=90)),
        dict(pts=grown(CAP_X, 0.05), d=1.0, colour="#f2f2f2"),
        dict(box=[5.0, 1.2, 1.4], at=[0, 0, 0], colour="#0c0c0d"),
    ],
)
for id, name, typ in (("fader_cap", "Channel fader cap", "channel_fader"), ("cross_cap", "Crossfader cap", "crossfader")):
    chan = id == "fader_cap"
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(19.74, "FA+EQ", "long side at the foot", 0.3),
                d=photo(11.16, "FA+EQ", "short side at the foot", 0.3),
                h=photo(15.4, "FA+EQ+M136", "top above the mixer plate; the front drawing gives 15.3", 0.3),
                color="#121213",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            top_w=photo(18.96, "FA+EQ", "long side at the top", 0.3),
            top_d=photo(7.26, "FA+EQ", "short side at the top", 0.3),
            edge_r=photo(0.9, "C_CAP", "rounded top edges", 0.2),
            foot_above_plate=photo(1.3, "FA", "gap under the cap", 0.3),
            line_w=photo(1.0, "C_CAP", "white line in a shallow groove", 0.1),
        ),
        profile=CAPS,
        material="ABS",
        colour="#121213",
        finish="fine matt texture, white line",
        detail=[
            "Same cap for the four channel faders and, turned a quarter, for the crossfader.",
            "The white line lies in a shallow groove over the top and down both ends.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if chan else "x",
            travel_mm=(
                drw(45.0, "M138", "first to last line of the scale", 0.4)
                if chan
                else drw(42.0, "M138", "first to last line of the scale", 0.4)
            ),
        ),
        mount="push fit on the fader stem",
        refs=[
            ("C_CAP" if chan else "CAPS", "close up"),
            ("FA", "all caps in place"),
            ("M136", "height in the front view"),
            ("M138", "plan"),
        ],
        build=[
            "Loft from the foot to the top outline.",
            "Round the top edges 0.9 mm.",
            "White line 1 mm wide over the top and down both ends.",
        ],
        unknown=["stem under the cap"],
        same_as=None if chan else "fader_cap (turned a quarter)",
    )
TEMPO = [
    [-8.04, 0.7],
    [-8.04, 1.8],
    [-7.1, 2.4],
    [-5.5, 3.8],
    [-4.35, 6.3],
    [-3.5, 8.6],
    [-3.05, 11.1],
    [-2.6, 11.9],
    [2.6, 11.9],
    [3.05, 11.1],
    [3.5, 8.6],
    [4.35, 6.3],
    [5.5, 3.8],
    [7.1, 2.4],
    [8.04, 1.8],
    [8.04, 0.7],
]
P.part(
    "tempo_cap",
    "TEMPO fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(16.9, "M94", "across", 0.3),
            d=photo(16.1, "END_L+PF", "along the slot", 0.3),
            h=photo(11.9, "END_L+PF", "top of the ridge above the deck plate", 0.4),
            color="#151516",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        foot_above_plate=photo(0.7, "END_L", "gap under the cap", 0.3),
        ridge_d=photo(5.2, "END_L", "flat ridge", 0.3),
        line_w=photo(1.2, "C_TEMPO", "white line", 0.1),
    ),
    profile=dict(
        kind="saddle",
        c="photo",
        src="END_L+PF",
        tol=0.4,
        base="the deck plate",
        solids=[
            dict(pts=TEMPO, d=16.9, turn=90, round=0.3),
            dict(box=[16.96, 1.2, 0.3], at=[0, 0, 11.63], colour="#f2f2f2"),
            dict(box=[0.06, 1.5, 11.0], at=[-8.45, 0, 0.8], colour="#f2f2f2"),
            dict(box=[0.06, 1.5, 11.0], at=[8.45, 0, 0.8], colour="#f2f2f2"),
            dict(box=[8.0, 1.1, 1.0], colour="#0c0c0d"),
        ],
    ),
    material="ABS",
    colour="#151516",
    finish="satin black, white line across the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=drw(56.5, "M94+M138", "first to last long line of the scale", 0.4)),
    mount="push fit on the fader stem",
    refs=[("C_TEMPO", "close up, 60 px per mm"), ("PF", "the right one"), ("END_L", "side outline"), ("M94", "plan")],
    build=["Extrude the saddle outline 16.9 mm.", "White line 1.2 mm wide over the ridge and down both ends."],
    unknown=["stem under the cap"],
)
# ---- keys -----------------------------------------------------------------------------------------------------------------------------------------
KH = photo(2.2, "EQ+FXP+JW+TC+BK", "top of the key above the deck plate, five photos solved together", 0.12)
KI = [[0, 0], [0, 0.6], [0.3, 1.95], [0.5, 2.15], [0.8, 2.2]]  # side of the black keys: [how far the side moves in, height]


def key(id, name, w, d, h, src, refs, side, bar=None, colour=KEY, opening=(18.83, 15.7), **kw):
    """key with a printed word; bar = (width, depth, how far its middle lies in front of the middle of the key)"""
    solids = [dict(inset=side, w=float(w), d=float(d), r=1.2)]
    dims = dict(
        opening_w=drw(opening[0], src, "opening", 0.1),
        opening_d=drw(opening[1], src, "opening", 0.1),
        opening_corner_r=photo(1.2, "C_LOOP", "corner of the opening", 0.3),
        top_edge_r=photo(0.4, "C_LOOP", "soft top edge", 0.2),
        side_slope=photo(0.35, "C_LOOP+TC", "how much smaller the top face is on every side", 0.15),
    )
    if bar:
        solids.append(dict(box=[bar[0], bar[1], 0.12], at=[0, bar[2], float(h) - 0.1], colour="#3f4650"))
        dims.update(
            light_bar_w=drw(bar[0], src, "light bar", 0.1),
            light_bar_d=drw(bar[1], src, "light bar", 0.1),
            light_bar_before_middle=drw(bar[2], src, "middle of the bar in front of the middle of the key", 0.15),
        )
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h, corner_r=photo(1.2, "C_LOOP", "corner of the key seen from above", 0.3)),
        look=dict(type="button", style="rect" + (" lit_bar" if bar else " lit_full"), cap_color=colour),
        dims=dims,
        profile=dict(
            kind="slab with leaning sides and a soft top edge" + (", light bar let in" if bar else ""),
            c="photo",
            src="C_LOOP+C_LOW+TC",
            tol=0.2,
            base="its plate",
            solids=solids,
        ),
        colour=colour,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        refs=refs,
        unknown=["how deep the key goes under the plate"],
        **kw,
    )


BLK = dict(
    material="black plastic, translucent light bar",
    finish="fine matt texture, light grey print",
    detail=[
        "Unlit, the light bar is slate grey-blue and hardly stands out; lit, only the bar glows.",
        "The sides lean in a little towards the top face; a thin gap runs round the key.",
    ],
    build=[
        "Slab with leaning sides and a soft top edge.",
        "Let the light bar in flush with the top face.",
        "Print the word light grey; only the bar emits light.",
    ],
)
key(
    "key_transport",
    "Large key (1 to 4, SHIFT, SYNC, CUE, PLAY)",
    drw(18.58, "M138", "key", 0.1),
    drw(15.24, "M138", "key", 0.1),
    KH,
    "M138",
    [
        ("C_SYNC", "SYNC key, 81 px per mm"),
        ("C_PLAY", "CUE and PLAY keys"),
        ("C_KEYS2", "key field from the front"),
        ("M138", "plan"),
    ],
    KI,
    (14.55, 1.45, 4.95),
    light=dict(colour="blue on 1 to 4 and CUE, green on PLAY, white-orange on SYNC", where="only the bar", off="slate grey-blue"),
    **BLK,
)
key(
    "key_loop",
    "Wide key (loop IN and OUT, samples)",
    drw(18.6, "M138", "key", 0.1),
    drw(10.55, "M138", "key; IN and OUT 10.4, samples 10.7 in the artwork", 0.2),
    KH,
    "M138",
    [("C_LOOP", "IN and OUT keys, 90 px per mm"), ("C_KEYS", "loop and sample keys"), ("SA", "off"), ("M138", "plan")],
    KI,
    (14.55, 1.45, 2.65),
    opening=(18.83, 10.88),
    light=dict(colour="green on IN and OUT, orange-red on the samples", where="only the bar", off="slate grey-blue"),
    **BLK,
)
key(
    "key_cue",
    "Headphone CUE key",
    drw(18.45, "M115", "key", 0.1),
    drw(10.43, "M115", "key", 0.1),
    photo(2.0, "EQ+FXP", "top of the key above the gloss plate", 0.2),
    "M115",
    [("C_EQ", "CUE key of strip C"), ("EQ", "four CUE keys"), ("LR", "off, from above"), ("M115", "plan")],
    [[0, 0], [0, 1.3], [0.12, 1.65], [0.4, 1.9], [0.8, 2.0]],
    colour=FACE,
    opening=(18.6, 10.6),
    light=dict(colour="#dfeaf2", where="the whole key", off="milky, bluish white"),
    material="translucent plastic with a printed top",
    finish="silky matt, milky",
    detail=["Unlit it is milky blue-white with dark printed letters; lit, the whole key glows."],
    build=["Rounded slab with a soft top edge.", "Print the word dark on top.", "Emission through the whole body."],
)


def round_key(id, name, dia, face, h, src, refs, outer=None, detail=(), same_as=None):
    """black collar with a milky face; outer: a second black ring round the collar"""
    r, f, t = float(dia) / 2, float(face) / 2, float(h)
    solids = [
        dict(rz=[[r, -1.0], [r, t - 1.0], [r - 0.35, t - 0.5], [r - 0.9, t - 0.3], [f, t - 0.3], [f, -1.0], [r, -1.0]]),
        dict(rz=[[f, -1.0], [f, t - 0.15], [f - 0.4, t], [0, t + 0.05]], colour=FACE),
    ]
    dims = dict(
        opening_dia=photo(2 * r + 0.3, "C_REC", "thin dark gap round the collar", 0.2),
        face_dia=face,
        collar_h=photo(t - 0.3, "C_REC2", "black collar", 0.3),
        shoulder_r=photo(0.8, "C_REC2", "round shoulder of the collar", 0.3),
    )
    size = dict(dia=dia, h=h)
    if outer:
        o = float(outer) / 2
        solids.append(
            dict(rz=[[r + 0.35, -0.5], [o, -0.5], [o, 0.6], [o - 0.3, 1.0], [o - 0.7, 1.1], [r + 0.35, 0.9], [r + 0.35, -0.5]])
        )
        dims.update(
            ring_dia=outer,
            ring_h=photo(1.1, "DS", "second ring round the collar", 0.4),
            opening_dia=photo(float(outer) - 0.2, "C_DECKD", "hole under the second ring", 0.4),
        )
        size["dia"] = outer
    P.part(
        id,
        name,
        "button",
        size,
        look=dict(type="button", style="round_icon", light="#e8f0f4", hole_dia=round(2 * r + 0.3, 2), cap_color=FACE),
        dims=dims,
        profile=dict(
            kind="black collar with a milky face", c="photo", src="C_REC+C_REC2", tol=0.3, base="its plate", solids=solids
        ),
        material="black plastic collar, milky translucent face",
        colour="#151516",
        finish="collar satin, face silky matt",
        light=dict(colour="#e8f0f4", where="only the face", off="milky, bluish white"),
        detail=list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "key over a tact switch", 0.3)),
        refs=refs,
        build=["Black collar with a rounded shoulder.", "Milky face let into it, slightly domed.", "Only the face glows."]
        + (["Second black ring round it."] if outer else []),
        unknown=["how deep it goes under the plate"],
        same_as=same_as,
    )


RH = photo(1.8, "C_REC2+DS", "top of the face above the plate", 0.4)
round_key(
    "key_round",
    "Round key",
    drw(8.55, "M122", "black collar", 0.1),
    drw(6.15, "M122", "milky face", 0.1),
    RH,
    "M122",
    [
        ("C_BKEY", "BROWSE key, 105 px per mm"),
        ("C_REC", "four keys from above"),
        ("C_REC2", "height above the plate"),
        ("M122", "plan"),
    ],
)
round_key(
    "key_mode",
    "MODE key",
    drw(8.55, "M122", "black collar", 0.1),
    drw(6.4, "M122", "milky face", 0.1),
    RH,
    "M122",
    [("M122", "plan"), ("FXP", "close up"), ("CORNER", "from above")],
    detail=["Three dark bars are printed on the face."],
    same_as="key_round with a sign",
)
for id, name, refs in (
    ("key_deck", "DECK key", [("C_DECKD", "DECK D key, 130 px per mm"), ("DS", "DECK C from the side"), ("M75", "plan")]),
    ("key_load", "LOAD key", [("FXP", "LOAD with its ring"), ("CORNER", "from above"), ("M91", "plan")]),
):
    round_key(
        id,
        name,
        drw(8.55, "M75", "black collar", 0.2),
        drw(6.15, "M75", "milky face", 0.2),
        RH,
        "M75",
        refs,
        outer=photo(10.9, "C_DECKD", "second black ring", 0.3),
        detail=["A second black ring stands round the collar, with a dark gap between."],
        same_as=None if id == "key_deck" else "key_deck",
    )
# ---- jog wheel ------------------------------------------------------------------------------------------------------------------------------------
JX, JY = {"left": photo(76.5, "FXP+JW+TC+BK", "centre", 0.15), "right": photo(423.5, "BK+M18", "centre", 0.25)}, photo(
    125.8, "FXP+JW+TC+BK", "centre", 0.2
)
RINGO = [[59.4, 0], [61.97, 0], [61.97, 1.2], [61.6, 1.9], [60.6, 2.5], [59.4, 2.5], [59.4, 0]]
P.part(
    "jog_ring",
    "Jog wheel, base ring on the deck plate",
    "ring",
    dict(dia=photo(123.94, "FXP+JW+TC", "outer edge", 0.3), h=photo(2.5, "FXP+JW", "upper edge above the deck plate", 0.3)),
    look=dict(type="ring"),
    dims=dict(
        top_dia=photo(121.2, "FXP+JW", "upper edge", 0.5),
        opening_dia=photo(123.4, "FXP", "hole in the plate, hidden under the ring", 0.8),
    ),
    profile=dict(kind="low ring with a round shoulder", c="photo", src="FXP+JW", tol=0.4, base="deck plate", rz=RINGO),
    material="ABS",
    colour="#141415",
    finish="matt black, fine sparkling texture",
    refs=[("C_JOG3", "ring close up"), ("FXP", "ring from behind"), ("JW", "ring from the front left")],
    build=["Revolve the low ring.", "Fine matt texture."],
)
RIM = [
    [0, 2.7],
    [58.6, 2.7],
    [59.4, 2.9],
    [59.65, 3.4],
    [59.3, 4.2],
    [49.6, 16.5],
    [49.0, 17.1],
    [48.3, 17.5],
    [47.6, 17.6],
    [47.1, 17.3],
    [46.8, 16.8],
    [46.8, 15.6],
    [0, 15.6],
]
P.part(
    "jog_rim",
    "Jog wheel, ribbed rim",
    "jog",
    dict(
        dia=photo(119.3, "FXP+JW+TC", "widest edge", 0.4),
        top_dia=photo(94.8, "FXP+JW+TC", "upper edge round the plate", 0.6),
        h=photo(17.6, "FXP+JW+TC", "upper edge above the deck plate", 0.3),
    ),
    look=dict(type="jog_wheel", style="scalloped", top_finish="plastic", top_color="#141416", rim_color="#1a1a1b", scallops=28),
    dims=dict(
        field_count=photo(28, "CORNER+C_JOG2", "finger fields", 2),
        gap_under_rim=photo(0.4, "FXP", "dark gap between ring and rim", 0.2),
    ),
    profile=dict(kind="cone with finger fields", c="photo", src="FXP+JW+TC", tol=0.4, base="deck plate", rz=RIM),
    material="plastic with a rubbery finish",
    colour="#1a1a1b",
    finish="fine matt black, the round upper edge a little glossier",
    refs=[
        ("C_JOG2", "rim fields close up"),
        ("C_JOG3", "rim from the front left"),
        ("CORNER", "rim fields from above"),
        ("M75", "plan"),
    ],
    build=["Revolve the outline.", "Finger fields round the slope, each a flat pocket with fine ribs."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
P.part(
    "jog_plate",
    "Jog wheel, plastic touch plate",
    "jog",
    dict(dia=photo(92.4, "FXP+JW+TC", "outer edge", 0.5), h=photo(1.8, "C_JOG", "from the floor of the rim to the top", 0.6)),
    look=dict(type="jog_plate"),
    dims=dict(
        top_above_deck=photo(17.4, "FXP+JW+TC", "top face above the deck plate", 0.3),
        edge_r=photo(0.4, "C_JOG", "soft edge", 0.2),
    ),
    profile=dict(
        kind="disc with a soft edge",
        c="photo",
        src="C_JOG+JW",
        tol=0.4,
        base="15.6 mm above the deck plate",
        rz=[[0, 0], [46.2, 0], [46.2, 1.5], [45.9, 1.8], [0, 1.8]],
    ),
    material="black plastic",
    colour="#141416",
    finish="satin black with very fine concentric grooves that catch the light",
    detail=["Touch sensitive.", "The white sign in the middle is the maker's TRAKTOR logo: a blank zone of 43 mm."],
    refs=[("C_JOG", "plate from the front"), ("C_JOG3", "grooves in the light"), ("CORNER", "from above"), ("M75", "plan")],
    build=["Flat disc with a soft edge.", "Very fine concentric grooves (anisotropic)."],
    motion=dict(kind="rotate and touch", axis="z", range_deg=None),
)
# ---- windows and lights ---------------------------------------------------------------------------------------------------------------------------
P.part(
    "display",
    "Deck display window",
    "display",
    dict(
        w=drw(100.6, "M84+M138", "window", 0.2),
        d=drw(15.1, "M84+M138", "window", 0.2),
        h=est(0.05, "lies flush in the plate on the close-up", 0.2),
        corner_r=drw(0.8, "M138", "corner", 0.3),
    ),
    look=dict(type="display", style="segment", accent="#ff4a2a"),
    dims=dict(
        opening_w=drw(101.0, "M138", "opening", 0.2),
        opening_d=drw(15.5, "M138", "opening", 0.2),
        opening_corner_r=drw(1.0, "M138", "corner", 0.3),
        glass_thickness=photo(
            2.0, "EQ+FXP+JW+TC", "the words lie 1.35 mm deeper than the surface when seen through the window", 0.3
        ),
    ),
    material="smoked acrylic",
    colour="#0c0c0e",
    finish="high gloss, black",
    light=dict(colour="ON AIR and SAMPLES red, DECK A or B blue, digits orange-red", where="behind the window"),
    detail=[
        "Fixed words: ON AIR (in a filled box), SAMPLES (in a frame), DECK A or B, DECK C or D, KEYLOCK, MASTER; when off they are white to grey.",
        "Two 7-segment figures at the right end; off, their field looks greenish grey.",
    ],
    refs=[("C_DISP", "whole window straight on, 42 px per mm"), ("SA", "figures switched off"), ("DI", "lit"), ("M84", "plan")],
    build=["Gloss slab flush with the plate.", "Words 1.35 mm under the surface."],
)
P.part(
    "led_deck",
    "Channel lamp",
    "led",
    dict(
        w=drw(17.5, "M138", "bar", 0.15),
        d=drw(2.13, "M138", "bar", 0.15),
        h=est(0.03, "lit window in the gloss plate, flush", 0.1),
    ),
    look=dict(type="led", light="#2f7dff"),
    material="clear window in the printed acrylic plate",
    colour="#aab4bc",
    finish="gloss, flush with the plate",
    light=dict(colour="blue", where="whole bar and the letter beside it", off="pale grey"),
    refs=[("M138", "plan"), ("C_MIX", "lit"), ("TC", "off")],
    build=["Emissive window flush with the mixer plate."],
)
P.part(
    "led_icon",
    "Status sign (warning, USB, headphones)",
    "led",
    dict(
        w=drw(4.0, "M118", "sign", 0.2), d=drw(3.5, "M118", "sign", 0.15), h=est(0.03, "lit sign in the gloss plate, flush", 0.1)
    ),
    look=dict(type="led", light="#ff6a3c"),
    material="clear window in the printed acrylic plate",
    colour="#c9ced2",
    finish="gloss, flush with the plate",
    light=dict(colour="orange", where="the sign", off="pale grey"),
    refs=[("M118", "plan"), ("C_BROWSE", "off"), ("C_BROWSE2", "beside the lit keys")],
    build=["Emissive sign flush with the mixer plate."],
)
P.part(
    "led_arrow",
    "Fader pick-up arrow",
    "led",
    dict(
        w=drw(2.8, "M138", "arrow", 0.1),
        d=drw(2.7, "M138", "arrow", 0.1),
        h=est(0.03, "lit window in the gloss plate, flush", 0.1),
    ),
    look=dict(type="led", light="#2f7dff"),
    profile=dict(kind="arrow", c="drw", src="M138", tol=0.1, base="mixer plate", xy=[[-1.4, 0], [1.4, -1.35], [1.4, 1.35]]),
    material="clear window in the printed acrylic plate",
    colour="#aab4bc",
    finish="gloss, flush with the plate",
    light=dict(colour="blue", where="the arrow", off="pale grey"),
    refs=[("M138", "plan"), ("C_CAP", "lit"), ("TC", "off")],
    build=["Emissive window flush with the mixer plate."],
)
for id, name, n, pitch, w, d, src, more in (
    (
        "meter_channel",
        "Channel level meter, 7 lights",
        7,
        6.515,
        1.35,
        5.07,
        "M138",
        [("C_CAP", "lights beside a fader"), ("TC", "off")],
    ),
    ("meter_main", "Main level meter, 5 lights", 5, 5.025, 1.3, 4.05, "M110", [("BR", "beside the MAIN knob"), ("EQ", "off")]),
):
    P.part(
        id,
        name,
        "led",
        dict(
            w=drw(w, src, "one bar", 0.1),
            d=drw(round((n - 1) * pitch + d, 2), src, "whole row", 0.15),
            h=est(0.03, "lit windows in the gloss plate, flush", 0.1),
        ),
        look=dict(type="led_meter", style="gloss window"),
        dims=dict(
            led_d=drw(d, src, "one bar", 0.1),
            led_pitch=drw(pitch, src, "from bar to bar", 0.03),
            leds_below_window_top=photo(-1.0, "EQ+TC", "print under the clear plate", 0.3),
        ),
        light=dict(
            colour="blue, the two rear ones red" if n == 7 else "blue, the rear one red (CLIP)", count=n, off="pale grey bars"
        ),
        material="clear windows in the printed acrylic plate",
        colour="#aab4bc",
        finish="gloss, flush with the plate",
        refs=[(src, "plan")] + more,
        build=[f"{n} emissive bars {pitch} mm apart, flush with the mixer plate."],
    )

# ---- 4. case pieces: shell, tray, end panels, six let-in plates ------------------------------------------------------------------------------
CX, CY = float(W) / 2, float(D) / 2
zd, zf = float(ZD), float(FXZ)
SPL = photo(11.85, "BK+INP+OU+VV", "joint between shell and tray above the desk", 0.3)
sp = float(SPL)
yz = lambda L: [[round(y - CY, 2), round(z, 2)] for y, z in L]
arc = lambda cy, cz, r, a0, a1, n=6: [
    (cy + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
SHELL = yz(
    [(0, sp + 0.12), (0, 47.6), (0.3, 47.6), (0.3, 48.5)]
    + arc(3.0, zf - 3.0, 3.0, 180, 90)
    + [(float(SY0), zf), (float(SY1), zd)]
    + arc(322 - 3.4, zd - 3.4, 3.4, 90, 0)
    + [(322, 43.3), (321.7, 43.3), (321.7, 42.5), (322, 42.5), (322, sp + 0.12)]
)
END = [(3.2, 1.0), (49.4, 1.0), (53.0, -2.4), (318.9, -2.4), (318.9, -35.2), (303.0, -38.8), (18.4, -38.6), (3.0, -35.0)]
END = [(3.2, 2.3), (49.0, 2.2), (52.6, -2.9), (318.9, -2.7), (318.9, -35.2), (303.0, -38.8), (18.4, -38.6), (3.0, -35.0)]
END_Z = [(y, zd + z) for y, z in END]
TP = photo(1.6, "EQ+FXP+JW+TC", "the letters look 1.08 mm deeper than the surface: clear plate 1.6 mm thick", 0.3)
EIN = photo(2.5, "END_L+BK", "from the outer edge to the face of the end panel", 0.5)
ETH = est(2.0, "a let-in cover like the top plates", 1.0)
PT = float(TP)
PLATES = {  # x0, x1, y0, y1, level of the top face above the desk
    "plate_fx_left": (0.7, 152.7, 13.9, 48.9, FXZ),
    "plate_gain": (153.2, 346.7, 13.9, 48.9, FXZ),
    "plate_fx_right": (347.3, 499.3, 13.9, 48.9, FXZ),
    "plate_deck_left": (0.7, 152.7, 53.4, 310.6, ZD),
    "plate_mixer": (153.2, 346.7, 53.4, 310.6, ZD),
    "plate_deck_right": (347.3, 499.3, 53.4, 310.6, ZD),
}
hole = lambda x, z, dia, depth, rear: dict(
    cyl=[round(dia, 2), depth + 0.2],
    at=[round(x - CX, 2), round(-CY - 0.2 if rear else CY + 0.2, 2), round(z, 2)],
    axis=[0, 1 if rear else -1, 0],
    cut=True,
)
slab = lambda x, z, w, h, depth, rear: dict(
    box=[round(w, 2), 2 * depth, round(h, 2)], at=[round(x - CX, 2), round(-CY if rear else CY, 2), round(z - h / 2, 2)], cut=True
)
endcut = lambda side: dict(pts=yz(END_Z), d=2 * (float(EIN) + float(ETH)), turn=90, at=[side * CX, 0, 0], cut=True)
# places on the walls: x from the left as seen from above, height above the desk
RCA_X, RCA_H = {"out_2": 407.2, "out_1": 390.2, "in_4": 264.3, "in_3": 247.3, "in_2": 167.2, "in_1": 150.3}, 25.6
JACK_X, JACK_H = {"main_out_2": 367.7, "main_out_1": 349.8, "mic": 204.2, "footswitch": 127.8}, 24.1
RKNOB_X, RKNOB_H = {"gain_d": 330.7, "gain_mic": 223.2}, 24.1
SW_X, SW_H = {"thru_usb": 308.5, "line_phono_d": 283.4, "line_phono_c": 183.6}, 25.3
DIN_X, DIN_H = {"midi_out": 101.2, "midi_in": 79.6}, 28.0
FK_X, FK_H = {"cue_mix": 367.8, "cue_vol": 393.8, "mic_vol": 445.7}, 23.3
OTH = dict(usb=(54.0, 23.2), dc=(38.4, 23.2), power=(23.0, 23.2), lock=(430.0, 42.8), ground=(430.0, 25.8), phones=(332.0, 23.3))
rz_ = lambda h: photo(h, "BK+INP+OU", "above the desk, flattened photos", 0.35)
fz_ = lambda h: photo(h, "VO+VV", "above the desk, flattened photos", 0.35)
rx_ = lambda x: photo(x, "INP+OU+M134", "rear photos with the rear drawing", 0.4)
fx_ = lambda x: photo(x, "VO+VV+M136", "front photos with the front drawing", 0.4)
CUTS = [endcut(-1), endcut(1)]
for x0, x1, y0, y1, top in PLATES.values():
    CUTS.append(
        dict(
            box=[round(x1 - x0 + 0.3, 2), round(y1 - y0 + 0.3, 2), 20],
            r=0.6,
            at=[round((x0 + x1) / 2 - CX, 2), round((y0 + y1) / 2 - CY, 2), round(float(top) - PT, 2)],
            cut=True,
        )
    )
CUTS += (
    [hole(x, RCA_H, 13.96, 3.0, True) for x in RCA_X.values()]
    + [hole(x, JACK_H, 10.1, 6.0, True) for x in JACK_X.values()]
    + [hole(x, RKNOB_H, 14.77, 5.0, True) for x in RKNOB_X.values()]
)
CUTS += [hole(x, DIN_H, 17.8, 3.0, True) for x in DIN_X.values()] + [slab(x, SW_H, 8.6, 3.8, 3.0, True) for x in SW_X.values()]
CUTS += [
    slab(*OTH["lock"], 7.9, 3.9, 8.0, True),
    slab(*OTH["usb"], 12.7, 11.3, 3.0, True),
    slab(*OTH["dc"], 9.5, 11.6, 3.0, True),
    hole(*OTH["power"], 15.3, 4.0, True),
]
CUTS += [hole(x, FK_H, 16.6, 10.0, False) for x in FK_X.values()] + [hole(OTH["phones"][0], FK_H, 15.0, 3.0, False)]
P.part(
    "bottom_case",
    "Case shell: walls, rim, step and the bed of the top plates",
    "chassis",
    dict(w=W, d=D, h=FXZ - SPL),
    look=dict(type="chassis"),
    dims=dict(
        joint_above_desk=SPL,
        rear_rim_d=photo(13.8, "FXP+BK", "raised rim between the rear edge and the top plates, same level as they", 0.3),
        front_rim_d=photo(11.2, "TC", "level rim in front of the deck plates, up to the front edge", 0.5),
        rear_edge_r=photo(3.0, "END_L+BK", "round upper edge at the rear", 0.5),
        front_edge_r=photo(3.4, "END_L+TC", "round upper edge at the front", 0.5),
        rear_groove_above_desk=photo(47.6, "BK+INP", "lower edge of the groove under the round edge, 0.9 high, 0.3 deep", 0.35),
        front_groove_above_desk=photo(42.5, "VO+VV", "lower edge of the groove under the round edge, 0.8 high, 0.3 deep", 0.35),
        pocket_depth=TP,
        end_recess_depth=EIN + ETH,
        wall=est(2.5, "usual wall of a moulded case this size", 0.8),
    ),
    profile=dict(
        kind="end outline pulled along the width, with the cut-outs",
        c="photo",
        src="END_L+BK+VV+FXP",
        tol=0.5,
        base="desk",
        solids=[dict(pts=SHELL, d=float(W), turn=90)] + CUTS,
    ),
    material="ABS",
    colour=BODY,
    finish="fine matt texture; rear wall, front wall and rims show hairlines along the width",
    detail=[
        "One moulding: rear wall, front wall, raised rear rim, step and front rim. In the real unit it is hollow; the solid block here only closes the view under the plates.",
        "A groove 0.3 mm deep runs along the rear and the front wall under the round upper edge.",
        "Both ends have a wide recess for the end panel; its frame is about 3 mm wide.",
        "The slanted step between the raised strip and the deck level belongs to this piece, matt black.",
        "Six let-in plates fill the top, flush with the rims; the gaps between them are 0.5 mm.",
    ],
    refs=[
        ("END_L", "end outline, joint and recess"),
        ("BK", "rear wall and stepped top"),
        ("VV", "front wall"),
        ("DS", "step and rail close up"),
        ("M18", "outline from above"),
    ],
    build=[
        "Pull the end outline 500 mm along the width.",
        "Cut the beds of the six plates, the end recesses and the wall openings.",
        "Shell it to about 2.5 mm if the inside will be seen.",
        "Break every sharp edge 0.3 mm.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
TRAY = yz(
    [(0, sp - 0.12)]
    + [
        (y, zd + z)
        for y, z in (
            (0.1, -35.9),
            (1.9, -38.3),
            (20.4, -43.3),
            (24.4, -42.4),
            (53.4, -42.4),
            (53.5, -43.3),
            (57.8, -42.4),
            (263.6, -42.4),
            (266.6, -43.3),
            (267.8, -43.3),
            (268.0, -42.4),
            (299.0, -42.4),
            (301.0, -43.3),
            (320.3, -38.7),
            (321.9, -36.4),
        )
    ]
    + [(322, sp - 0.12)]
)
SCREWS = [
    (473.8, 19.0),
    (441.6, 18.6),
    (379.0, 19.5),
    (255.4, 17.0),
    (158.4, 19.6),
    (12.7, 16.1),
    (475.1, 97.1),
    (25.2, 97.3),
    (307.9, 119.3),
    (192.2, 119.4),
    (486.9, 185.6),
    (360.4, 185.5),
    (147.1, 185.4),
    (13.2, 185.7),
    (308.0, 211.3),
    (192.3, 211.4),
    (93.6, 256.8),
    (480.0, 308.8),
    (309.9, 303.7),
    (190.0, 303.6),
    (20.0, 308.6),
]
WELL = est(9.0, "deep screw wells, their floor is dark on every picture", 4)
FEET = [(450.3, 37.0), (250.0, 37.1), (49.2, 36.9), (450.0, 286.2), (250.0, 285.4), (49.7, 285.7)]
FH = zd - 42.4
P.part(
    "bottom_tray",
    "Bottom tray",
    "chassis",
    dict(w=W, d=D, h=SPL - FOOT),
    look=dict(type="chassis"),
    dims=dict(
        plane_above_desk=ZD - photo(42.4, "END_L+UNDER", "flat underside", 0.4),
        ridge_h=photo(0.9, "END_L+UNDER", "four raised edges across the whole width", 0.4),
        screw_well_dia=photo(7.6, "UNDER", "21 round wells", 0.6),
        screw_well_depth=WELL,
        rear_bevel_deg=photo(15, "END_L", "slope of the outline between y 2 and y 20", 3),
    ),
    profile=dict(
        kind="end outline pulled along the width, with screw wells and end recesses",
        c="photo",
        src="END_L+UNDER+UNDER2",
        tol=0.5,
        base="desk",
        solids=[dict(pts=TRAY, d=float(W), turn=90), endcut(-1), endcut(1)]
        + [
            dict(cyl=[7.6, 20], at=[round(x - CX, 2), round(y - CY, 2), round(FH + float(WELL) - 20, 2)], cut=True)
            for x, y in SCREWS
        ],
    ),
    material="ABS",
    colour="#18181a",
    finish="fine matt texture",
    detail=[
        "A tray of its own, its joint with the shell runs round the whole unit 11.8 mm above the desk.",
        "Seen from the end the underside rises before the front and rear edge like the bottom of a boat.",
        "Four sharp edges 0.9 mm high run across the whole width at y 20, 53.5, 267 and 301: the bands between them carry the feet.",
        "21 screw wells, a black rating label with two white stickers; the maker's sign is pressed into the middle.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("UNDER2", "second unit"),
        ("END_L", "outline from the end"),
        ("END_R", "outline from the other end"),
    ],
    build=["Pull the end outline 500 mm along the width.", "Sink 21 wells.", "Cut both end recesses together with the shell."],
    unknown=["depth of the wells", "wall thickness"],
)
EMID = [(3.0 + 318.9) / 2, (2.3 - 38.8) / 2]
for side, name, src in (("left", "Left", "END_L"), ("right", "Right", "END_R")):
    sgn = 1 if side == "left" else -1
    P.part(
        f"end_panel_{side}",
        f"{name} end panel",
        "panel",
        dict(w=photo(315.4, src, "long side", 1.0), d=photo(40.6, src, "highest place, at the raised strip", 0.8), h=ETH),
        look=dict(type="panel"),
        dims=dict(face_inside_edge=EIN, gap_w=photo(0.4, src, "dark gap to the frame", 0.2)),
        profile=dict(
            kind="flat panel with the outline of the case end",
            c="photo",
            src=src,
            tol=0.8,
            base="floor of the recess",
            xy=[[round(sgn * (y - EMID[0]) * 0.9985, 2), round(-(z - EMID[1]) * 0.99, 2)] for y, z in END],
        ),
        material="ABS",
        colour="#1b1b1d",
        finish="fine matt, smoother than the frame",
        detail=[
            "Sunk about 2.5 mm behind the frame of the case, it covers the joint of shell and tray.",
            "Plain: no sign and no print.",
        ],
        refs=[
            (src, "whole end, straight on"),
            (src + "2", "second unit, straight on"),
            ("JW" if side == "left" else "END_L", "end wall from above" if side == "left" else "the other end, mirrored"),
        ],
        build=["Flat plate with the outline, 0.2 mm smaller than its recess."],
        unknown=["thickness", "how it is held"],
        same_as=None if side == "left" else "end_panel_left (mirrored)",
    )
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=photo(30.5, "UNDER+UNDER2", "square", 0.4),
        d=photo(30.5, "UNDER+UNDER2", "square", 0.4),
        h=ZD - photo(42.4, "END_L+UNDER", "flat underside", 0.4),
    ),
    look=dict(type="foot"),
    dims=dict(
        hole_dia=photo(6.0, "UNDER", "hole for the screw in the middle", 0.8),
        corner_r=photo(1.0, "UNDER", "corner", 0.5),
        edge_r=est(0.4, "soft lower edge", 0.3),
    ),
    profile=dict(
        kind="square block with a hole",
        c="photo",
        src="UNDER",
        tol=0.5,
        base="underside of the tray",
        solids=[
            dict(inset=[[0, 0], [0, round(FH - 0.4, 2)], [0.4, round(FH, 2)]], w=30.5, d=30.5, r=1.0),
            dict(cyl=[6.0, 9], at=[0, 0, 0.8], cut=True),
        ],
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("UNDER", "six square feet"), ("UNDER2", "second unit"), ("SIZE", "seen from the front")],
    build=["Square block 30.5 mm, soft lower edge.", "Hole with a screw in the middle."],
    unknown=["whether the foot is glued as well"],
)
for id, name, head, h, note in (
    ("foot_screw", "Screw in the foot", 5.2, 1.6, "fills most of the 6 mm hole"),
    ("case_screw", "Case screw", 5.6, 2.0, "usual head for a 7.6 mm well"),
):
    P.part(
        id,
        name,
        "screw",
        dict(dia=est(head, note, 0.8), h=est(h, "usual for this head", 0.4)),
        look=dict(type="screw"),
        profile=dict(
            kind="pan head",
            c="est",
            src="standard",
            tol=0.8,
            base="under the head",
            rz=[[0, 0], [head / 2, 0], [head / 2, 0.6 * h], [head / 2 - 0.5, 0.92 * h], [head / 2 - 1.3, h], [0, h]],
        ),
        material="steel",
        colour="#1c1c1e" if id == "case_screw" else "#3a3a3c",
        finish="black",
        detail=["Cross recess.", "Deep in its well, hardly visible."],
        refs=[("UNDER", "place"), ("SCREWS", "the screws laid out: two kinds")],
        build=["Pan head with a cross recess."],
        unknown=["thread"],
        standard="screw_pan_phillips_iso7045",
    )
P.part(
    "rating_label",
    "Rating label under the unit",
    "label",
    dict(w=photo(94.4, "UNDER+LABEL", "label", 1.0), d=photo(29.5, "UNDER+LABEL", "label", 1.0), h=est(0.15, "film", 0.1)),
    look=dict(type="label"),
    profile=dict(
        kind="film", c="photo", src="UNDER+LABEL", tol=1.0, base="underside", solids=[dict(box=[94.4, 29.5, 0.15], r=2.0)]
    ),
    material="printed film",
    colour="#101011",
    finish="satin",
    detail=["Black with white small print and test marks: the maker's words are a blank zone."],
    refs=[("LABEL", "label and stickers close up"), ("UNDER", "label in place")],
    build=["Black film; no lettering."],
    unknown=["exact small print"],
)
for id, name, w, d in (
    ("sticker_1", "White serial number sticker, rear", 50.4, 15.0),
    ("sticker_2", "White serial number sticker, front", 48.5, 15.0),
):
    P.part(
        id,
        name,
        "label",
        dict(w=photo(w, "UNDER+LABEL", "sticker", 1.0), d=photo(d, "UNDER+LABEL", "sticker", 1.0), h=est(0.1, "paper", 0.05)),
        look=dict(type="label"),
        material="printed paper",
        colour="#e9e9e6",
        finish="matt white",
        detail=["Bar code and serial number: left blank."],
        refs=[("LABEL", "close up"), ("UNDER", "in place")],
        build=["Thin white rectangle; no lettering."],
    )
PL_TXT = {
    "deck": (
        "aluminium look sheet, brushed",
        TOPC,
        "brushed black, hairlines run left to right, satin",
        ["Brushed hairlines run along the width.", "Print on the surface."],
    ),
    "gloss": (
        "clear acrylic, printed from below",
        GLOSS,
        "high gloss, looks black",
        [
            "Clear plate, printed on its underside: black ground, letters and lines let the light through or are printed in colour.",
            "At a slant the print looks 1.1 mm lower than the surface.",
            "The level lights, the arrows and the channel lamps are clear places in this print.",
        ],
    ),
}

# ---- 5. pieces of the rear and the front wall -------------------------------------------------------------------------------------------------
metal = lambda c="#c9cacb": dict(colour=c, metal=True)
P.part(
    "rca",
    "Phono socket (RCA)",
    "socket",
    dict(
        dia=photo(8.0, "W_OUT", "bright barrel", 0.3),
        protrude=photo(6.2, "W_SIDE", "front edge of the barrel in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="rca"),
    dims=dict(
        recess_dia=photo(13.96, "W_OUT", "flat black ring round it, flush with the wall, thin dark gap", 0.3),
        insert_dia=photo(5.9, "W_OUT", "coloured insert", 0.3),
        hole_dia=photo(3.2, "W_OUT", "hole for the pin", 0.3),
        base_ring_dia=photo(8.7, "W_OUT", "dark gap round the barrel", 0.3),
    ),
    profile=dict(
        kind="turned: coloured insert in a bright barrel on a black ring",
        c="photo",
        src="W_OUT+W_SIDE",
        tol=0.5,
        base="wall",
        solids=[
            dict(rz=[[0, 0], [2.95, 0], [2.95, 5.9], [1.6, 5.9], [1.6, 0.5], [0, 0.5]]),
            dict(rz=[[2.95, 0], [4.0, 0], [4.0, 5.9], [3.75, 6.2], [3.1, 6.2], [2.95, 6.0], [2.95, 0]], **metal("#d6d3cb")),
            dict(rz=[[4.35, -3.0], [6.85, -3.0], [6.85, -0.1], [4.35, -0.1], [4.35, -3.0]], colour="#111112"),
            dict(rz=[[0, -3.0], [4.35, -3.0], [4.35, -2.0], [0, -2.0]], colour="#050505"),
        ],
    ),
    material="nickel plated barrel, plastic insert",
    colour="insert red #c4202a (channels 2 and 4) or white #e8e8e4 (channels 1 and 3)",
    finish="barrel bright nickel, insert satin",
    refs=[
        ("W_OUT", "two sockets close up, 64 px per mm"),
        ("W_IN_D", "inputs 4 and 3"),
        ("W_SIDE", "how far they stand out"),
        ("M134", "drawing"),
    ],
    build=["Black ring flush in the wall, dark gap.", "Bright barrel with the coloured insert."],
    standard="rca_jack_pcb_single_kycon_klpx",
)
P.part(
    "jack_rear",
    "6.35 mm socket in the rear wall",
    "socket",
    dict(
        dia=photo(8.6, "W_OUT", "black nose of the socket", 0.3), protrude=est(0.4, "nose stands about flush with the wall", 0.8)
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        recess_dia=photo(10.1, "W_OUT", "round hole in the wall", 0.3),
        hole_dia=photo(6.6, "W_OUT", "hole for the plug", 0.2),
        lip_w=photo(1.0, "W_OUT", "round lip", 0.2),
    ),
    profile=dict(
        kind="turned nose with a round lip",
        c="photo",
        src="W_OUT",
        tol=0.5,
        base="wall",
        rz=[[3.3, -5.5], [4.3, -5.5], [4.3, -0.1], [4.0, 0.3], [3.7, 0.4], [3.4, 0.2], [3.3, -0.2], [3.3, -5.5]],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin, bright line on the lip",
    refs=[("W_OUT", "both main outputs"), ("W_IN_C", "MIC and FOOTSWITCH"), ("M134", "drawing")],
    build=["Hole in the wall, black nose inside, dark hole."],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
)
KR = [[0, 0], [7.1, 0], [7.05, 1.4], [6.9, 2.4], [6.45, 4.7], [6.3, 5.1], [0, 5.1]]
P.part(
    "rear_knob",
    "Rear GAIN knob",
    "knob",
    dict(
        dia=photo(14.1, "W_IN_D", "foot of the knob, 0.3 mm from the edge of the hole", 0.3),
        protrude=photo(5.1, "INP+OU", "face in front of the wall", 0.8),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=18),
    dims=dict(
        recess_dia=photo(14.77, "W_IN_D", "round hole in the wall", 0.3),
        face_dia=photo(12.6, "W_IN_D", "front face", 0.3),
        flute_count=photo(18, "W_IN_D", "notches round the face", 1),
        pointer_w=photo(1.65, "W_IN_D", "white mark", 0.2),
        pointer_len=photo(7.4, "W_IN_D", "from the edge to 1 mm behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 18 shallow grooves, white mark bent over the edge",
        c="photo",
        src="W_IN_D+INP",
        tol=0.5,
        base="wall",
        solids=[dict(rz=KR)]
        + flutes(18, 7.0, 0.6, 6.3, 5.2, 1.6, 0.3, 10)
        + [
            dict(box=[1.65, 7.3, 0.06], at=[0, -2.65, 5.08], colour="#f2f2f2"),
            dict(pts=[[6.2, 5.14], [6.36, 5.14], [7.14, 1.4], [6.9, 1.4]], d=1.65, turn=270, colour="#f2f2f2"),
        ],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white mark",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual for a pot", 20)),
    refs=[("W_IN_D", "both GAIN knobs straight on"), ("INP", "from above"), ("M134", "drawing")],
    build=[
        "Revolve the outline, cut 18 shallow grooves.",
        "White mark from 1 mm behind the middle to the edge and down the side.",
    ],
    unknown=["range"],
)
P.part(
    "slide_switch",
    "Slide switch (THRU/USB, LINE/PHONO)",
    "switch",
    dict(
        w=photo(8.6, "W_IN_D", "window", 0.3),
        hgt=photo(3.8, "W_IN_D", "window", 0.3),
        protrude=est(1.0, "slider stands a little in front of the wall", 0.7),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slider_w=photo(4.6, "W_IN_D", "ribbed slider", 0.3),
        slider_ribs=photo(5, "W_IN_D", "counted", 1),
        travel_mm=photo(4.0, "W_IN_D", "window less slider", 0.4),
    ),
    profile=dict(
        kind="ribbed slider in a window",
        c="photo",
        src="W_IN_D",
        tol=0.5,
        base="wall",
        solids=[dict(box=[8.6, 3.8, 0.4], at=[0, 0, -2.8], colour="#060607"), dict(box=[4.6, 3.7, 3.4], at=[2.0, 0, -2.6])]
        + [dict(box=[0.45, 3.7, 0.4], at=[2.0 + 0.9 * i, 0, 0.7], colour="#262628") for i in (-2, -1, 0, 1, 2)],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=["Drawn with the slider at the right as seen from behind."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.0, "W_IN_D", "window less slider", 0.4)),
    refs=[("W_IN_D", "two switches close up"), ("W_IN_C", "switch of input C"), ("M134", "drawing")],
    build=["Window in the wall, ribbed slider in one half of it."],
    standard="slide_switch_small",
)
P.part(
    "midi_socket",
    "MIDI socket",
    "socket",
    dict(
        dia=photo(17.8, "W_IN_C", "outer edge of the black ring", 0.4),
        protrude=photo(1.0, "BK", "the ring slopes a little out of the wall", 0.6),
    ),
    look=dict(type="socket", style="din midi"),
    dims=dict(
        inner_dia=photo(12.8, "W_POWER", "round field with the five holes", 0.4),
        pin_circle_dia=photo(8.6, "W_POWER", "five holes", 0.6),
        notch_w=photo(2.0, "W_POWER", "key notch at the top", 0.4),
        recess=photo(1.5, "W_POWER", "field behind the ring", 0.8),
    ),
    profile=dict(
        kind="turned ring, field with five holes",
        c="photo",
        src="W_IN_C+W_POWER",
        tol=0.6,
        base="wall",
        solids=[
            dict(rz=[[6.4, -3.0], [8.85, -3.0], [8.85, 0.1], [7.4, 1.0], [6.7, 1.0], [6.4, 0.7], [6.4, -3.0]]),
            dict(cyl=[12.8, 1.6], at=[0, 0, -3.0], colour="#1d1d1f"),
            dict(box=[2.0, 2.0, 1.6], at=[0, -5.2, -1.6], colour="#060607"),
        ]
        + [
            dict(
                cyl=[1.5, 0.12],
                at=[round(4.3 * math.sin(math.radians(a)), 2), round(-4.3 * math.cos(math.radians(a)), 2), -1.42],
                colour="#030303",
            )
            for a in (90, 135, 180, 225, 270)
        ],
    ),
    material="black plastic, metal contacts in the holes",
    colour="#141415",
    finish="satin",
    refs=[("W_IN_C", "both sockets close up"), ("W_POWER", "MIDI IN, 50 px per mm"), ("M133", "drawing")],
    build=["Ring that slopes to the wall, sunk field with five holes and a notch at the top."],
    standard="din_5_pcb_lumberg_0105_05",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.3, "W_POWER", "metal shell", 0.3),
        hgt=photo(10.9, "W_POWER", "metal shell", 0.3),
        protrude=est(0.1, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inner_w=photo(9.0, "W_POWER", "hole in the shell", 0.4),
        opening_inner_h=photo(8.0, "W_POWER", "hole in the shell", 0.4),
    ),
    profile=dict(
        kind="metal shell with an orange insert",
        c="photo",
        src="W_POWER",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[12.3, 10.9, 2.6], at=[0, 0, -2.5], **metal("#cfc8ba")),
            dict(
                xy=[[-4.5, 4.0], [4.5, 4.0], [4.5, -2.0], [2.8, -4.0], [-2.8, -4.0], [-4.5, -2.0]], h=6, at=[0, 0, -1.9], cut=True
            ),
            dict(box=[8.8, 7.8, 0.3], at=[0, 0, -1.9], colour="#a8380c"),
            dict(box=[5.6, 2.9, 1.8], at=[0, 0.2, -1.9], colour="#ef6a1a"),
        ],
    ),
    material="tin plated steel shell, orange plastic insert",
    colour="#cfc8ba shell, #ef6a1a insert",
    finish="shell bright, insert satin",
    refs=[("W_POWER", "socket with its orange insert"), ("BK", "in its place"), ("M136", "drawing")],
    build=["Metal shell flush with the wall, both upper corners cut, orange tongue inside."],
    standard="usb_b_receptacle",
)
P.part(
    "dc_in",
    "Power socket 9-20 V",
    "socket",
    dict(
        w=photo(9.0, "W_POWER", "black body in its window", 0.3),
        hgt=photo(11.1, "W_POWER", "black body in its window", 0.3),
        protrude=est(0.0, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=photo(6.4, "W_POWER+M136", "round hole", 0.3),
        hole_above_middle=photo(1.0, "W_POWER", "the hole sits above the middle", 0.3),
        pin_dia=photo(1.8, "W_POWER", "bright pin", 0.4),
    ),
    profile=dict(
        kind="black block with a round hole and a pin",
        c="photo",
        src="W_POWER",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[9.0, 11.1, 2.9], at=[0, 0, -2.9]),
            dict(cyl=[6.4, 5], at=[0, -1.0, -2.5], cut=True),
            dict(cyl=[1.8, 2.0], at=[0, -1.0, -2.6], **metal()),
        ],
    ),
    material="black plastic, bright pin",
    colour="#101011",
    finish="satin",
    refs=[("W_POWER", "socket close up"), ("M136", "drawing")],
    build=["Black block flush in the wall, round hole with a pin."],
    standard="dc_jack_pcb_5_5x2_1",
)
P.part(
    "power_key",
    "ON/OFF button",
    "button",
    dict(dia=photo(11.4, "W_POWER", "cap", 0.3), protrude=photo(5.7, "BK+END_L", "flat face in front of the wall", 0.8)),
    look=dict(type="button", style="round"),
    dims=dict(
        recess_dia=photo(15.3, "W_POWER", "outer edge of the collar", 0.3),
        collar_h=photo(1.2, "BK", "raised collar with a sloping outside", 0.6),
        collar_inner_dia=photo(12.0, "W_POWER", "dark gap round the cap", 0.4),
        face_dia=photo(9.2, "W_POWER", "flat face", 0.3),
    ),
    profile=dict(
        kind="cap with a round edge in a raised collar",
        c="photo",
        src="W_POWER+BK",
        tol=0.5,
        base="wall",
        solids=[
            dict(rz=[[0, -1], [5.7, -1], [5.7, 4.0], [5.45, 4.9], [4.9, 5.5], [4.6, 5.7], [0, 5.7]]),
            dict(rz=[[6.0, -3], [7.6, -3], [7.6, 0.1], [6.8, 1.2], [6.2, 1.2], [6.0, 0.9], [6.0, -3]], colour="#1c1c1e"),
        ],
    ),
    material="black plastic",
    colour="#18181a",
    finish="satin",
    motion=dict(kind="press, stays in", axis="y", travel_mm=est(2.5, "usual for a latching button", 1)),
    refs=[("W_POWER", "button straight on"), ("END_L", "button in profile"), ("M136", "drawing")],
    build=["Raised collar with a sloping outside.", "Cap with a rounded edge and a flat face."],
    unknown=["travel"],
)
P.part(
    "ground_screw",
    "Ground thumb screw",
    "terminal",
    dict(dia=photo(10.0, "OU", "head", 0.4), protrude=photo(5.9, "W_SIDE", "front edge of the head", 0.8)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        foot_dia=photo(11.3, "OU+M191", "wider foot at the wall", 0.4), knurl_count=est(48, "fine knurl, not countable", 12)
    ),
    profile=dict(
        kind="turned, knurled head",
        c="photo",
        src="OU+W_SIDE",
        tol=0.5,
        base="wall",
        rz=[[0, 0], [5.65, 0], [5.65, 1.0], [5.0, 1.2], [5.0, 5.5], [4.6, 5.9], [0, 6.1]],
    ),
    material="nickel plated brass",
    colour="#cfccc4",
    finish="bright nickel, straight fine knurl on the side",
    refs=[("OU", "close up"), ("W_SIDE", "in profile"), ("M191", "drawing")],
    build=["Revolve the outline, fine straight knurl on the side."],
    unknown=["thread"],
    standard="ground_terminal_knurled_din464_m4",
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.9, "OU", "opening", 0.3),
        hgt=photo(3.9, "OU", "opening", 0.3),
        recess=est(8, "usual depth behind such a slot", 3),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        inner_w=photo(6.8, "OU", "slot behind the bevelled edge", 0.4),
        inner_h=photo(2.9, "OU", "slot behind the bevelled edge", 0.4),
    ),
    profile=dict(
        kind="bevelled frame round a slot",
        c="photo",
        src="OU",
        tol=0.4,
        base="wall",
        solids=[
            dict(
                xy=[[-3.95, -1.95], [3.95, -1.95], [3.95, 1.95], [-3.95, 1.95]],
                holes=[[[-3.4, -1.45], [3.4, -1.45], [3.4, 1.45], [-3.4, 1.45]]],
                h=0.8,
                at=[0, 0, -1.0],
            ),
            dict(box=[7.9, 3.9, 0.3], at=[0, 0, -7.8], colour="#020202"),
        ],
    ),
    material="opening in the shell",
    colour="#101011",
    finish="black",
    refs=[("OU", "slot close up"), ("M191", "drawing")],
    build=["Slot with a small bevel round it, black inside."],
    standard="kensington_slot",
)
P.part(
    "phones_jack",
    "PHONES socket with its nut",
    "socket",
    dict(
        dia=photo(14.4, "W_FRONT", "hex nut over its corners, 12.8 across the flats", 0.3),
        protrude=photo(2.0, "VO", "nut and thread in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35 hex_nut"),
    dims=dict(
        nut_across_flats=photo(12.8, "W_FRONT", "nut", 0.3),
        thread_dia=photo(10.0, "W_FRONT", "bright thread ring", 0.3),
        hole_dia=photo(6.6, "W_FRONT", "hole for the plug", 0.2),
        recess_dia=photo(16.6, "W_FRONT", "round groove in the wall", 0.3),
        recess=est(0.5, "the nut sits in a flat round field", 0.4),
    ),
    profile=dict(
        kind="hexagon nut, thread ring and hole",
        c="photo",
        src="W_FRONT+VO",
        tol=0.4,
        base="wall",
        solids=[
            dict(
                xy=[
                    [round(7.2 * math.sin(math.radians(60 * i)), 2), round(-7.2 * math.cos(math.radians(60 * i)), 2)]
                    for i in range(6)
                ],
                h=1.5,
            ),
            dict(rz=[[3.3, 0], [5.0, 0], [5.0, 2.0], [4.4, 2.0], [3.6, 1.7], [3.3, 1.2], [3.3, 0]], **metal("#d9d5cb")),
            dict(cyl=[6.6, 0.1], at=[0, 0, 1.55], colour="#030303"),
        ],
    ),
    material="nickel plated steel nut",
    colour="#d2cdc2",
    finish="bright nickel",
    refs=[("W_FRONT", "straight on, 35 px per mm"), ("VO", "from above"), ("M136", "drawing")],
    build=["Hexagon nut, thread ring, dark hole."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
)
FKN = [[0, -7.0], [5.3, -7.0], [5.3, -6.2], [5.2, -5.9], [5.05, 1.2], [4.85, 1.5], [0, 1.5]]
P.part(
    "front_knob",
    "Front knob that pops out (CUE MIX, CUE VOL, MIC VOL)",
    "knob",
    dict(
        dia=photo(10.2, "W_FRONT+VO", "face", 0.3),
        protrude=photo(1.5, "VV", "face in front of the wall when pushed in; about 9.5 when popped out", 0.6),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        protrude_out=photo(9.5, "VO+M136", "popped out", 0.7),
        foot_dia=photo(10.6, "VO", "rear end of the knob", 0.4),
        flute_count=photo(12, "W_FRONT", "notches round the face", 0),
        pointer_w=photo(1.9, "W_FRONT", "white mark", 0.2),
        pointer_len=photo(5.9, "W_FRONT", "from the edge to 0.8 mm behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 12 grooves, white mark bent over the edge",
        c="photo",
        src="VO+W_FRONT",
        tol=0.4,
        base="wall",
        solids=[dict(rz=FKN)]
        + flutes(12, 5.2, -5.5, 4.95, 1.6, 1.7, 0.35, 15)
        + [
            dict(box=[1.9, 5.85, 0.06], at=[0, -2.1, 1.48], colour="#f2f2f2"),
            dict(box=[1.9, 0.12, 8.0], at=[0, -5.05, -6.5], colour="#f2f2f2"),
        ],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white mark over the face and the whole side",
    detail=["Push-push pot: pushed in it stands 1.5 mm out of the wall, popped out about 9.5 mm.", "Drawn pushed in."],
    motion=dict(
        kind="rotate, and push to pop out",
        axis="y",
        range_deg=est(300, "usual for a pot", 20),
        travel_mm=photo(8.0, "VO+VV", "in to out", 0.8),
    ),
    mount="push fit on a 6 mm shaft with a flat",
    refs=[("W_FRONT", "straight on, 35 px per mm"), ("VO", "popped out"), ("VV", "pushed in"), ("M136", "drawing")],
    build=["Revolve the outline, cut 12 grooves.", "White mark over the face and the whole side."],
    unknown=["range"],
)
P.part(
    "front_ring",
    "Ring round a front knob",
    "ring",
    dict(dia=photo(16.1, "W_FRONT", "flat ring, dark groove outside it to 16.6", 0.3), h=est(0.2, "flush with the wall", 0.2)),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(12.3, "W_FRONT", "well for the knob", 0.3),
        groove_dia=photo(16.6, "W_FRONT", "outer edge of the dark groove", 0.3),
    ),
    profile=dict(
        kind="flat ring",
        c="photo",
        src="W_FRONT",
        tol=0.3,
        base="0.1 mm under the wall face",
        rz=[[6.15, -8], [8.05, -8], [8.05, 0.1], [6.3, 0.1], [6.15, -0.05], [6.15, -8]],
    ),
    material="black plastic",
    colour="#18181a",
    finish="matt, flush with the wall",
    refs=[("W_FRONT", "close up"), ("VV", "from above")],
    build=["Flat ring in a hole, dark groove 0.25 mm round it, well 12.3 mm."],
)

# ---- 6. where everything stands: top ----------------------------------------------------------------------------------------------------------
M = lambda v, src="M138", how="centre in the artwork", tol=0.15: drw(v, src, how, tol)
N = lambda v, src="EQ+FXP+JW+TC", how="centre, artwork corrected with solved photos", tol=0.15: photo(v, src, how, tol)
KY = lambda y: round(y + 0.10 + 0.0021 * y, 2)  # knobs of the real unit stand a little nearer to the player than in the artwork
R1, RF = (
    313.23,
    343.95,
)  # the right deck repeats the left deck at this distance (keys, encoders, display); effect unit 2 repeats unit 1
CH = {"C": 0.0, "A": 38.59, "B": 115.79, "D": 154.36}  # channel strips, from strip C at x 172.84
P.place("bottom_tray", "tray", CX, CY, 0, note="its outline counts from the desk")
P.place("bottom_case", "case", CX, CY, 0, parent="tray", note="its outline counts from the desk; its lowest edge is the joint")
P.place(
    "end_panel_left",
    "end_left",
    EIN + ETH,
    EMID[0],
    ZD + EMID[1],
    parent="case",
    face="left",
    note="x is the back of the panel; its face lies 2.5 mm inside the edge",
)
P.place(
    "end_panel_right",
    "end_right",
    W - EIN - ETH,
    EMID[0],
    ZD + EMID[1],
    parent="case",
    face="right",
    note="x is the back of the panel; its face lies 2.5 mm inside the edge",
)
under = lambda v, tol=0.6: photo(v, "UNDER+UNDER2", "centre, two photos of the underside solved together", tol)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", under(x), under(y), ZD - 42.4, parent="tray", face="bottom")
    P.place(
        "foot_screw",
        f"foot_screw_{i + 1}",
        under(x),
        under(y),
        est(2.6, "head inside the hole of the foot", 1.0),
        parent=f"foot_{i + 1}",
        face="bottom",
    )
for i, (x, y) in enumerate(SCREWS):
    P.place("case_screw", f"case_screw_{i + 1}", under(x), under(y), ZD - 42.4 + WELL, parent="tray", face="bottom")
P.place("rating_label", "rating_label", under(404.2, 1.5), under(246.8, 1.5), ZD - 42.4, parent="tray", face="bottom")
P.place("sticker_1", "sticker_1", under(400.9, 1.5), under(207.5, 1.5), ZD - 42.4, parent="tray", face="bottom")
P.place("sticker_2", "sticker_2", under(396.5, 1.5), under(223.0, 1.5), ZD - 42.4, parent="tray", face="bottom")

FXC, BLUE, GRN, RED = "#ff7a4a", "#2f7dff", "#2fd06a", "#ff4a2a"  # lit colours, seen on the studio photos
for u, dx, name in (("fx1", 0.0, "FX 1"), ("fx2", RF, "FX 2")):
    t_ = 0.15 if u == "fx1" else 0.25
    s_ = "M122" if u == "fx1" else "M122+M18"
    for i, (kx, bx) in enumerate(((18.05, 30.45), (51.45, 63.83), (84.82, 97.20), (118.19, 130.58))):
        what = "DRY/WET" if i == 0 else str(i)
        P.put(
            "knob_small",
            f"{u}.knob_{'drywet' if i == 0 else i}",
            (N(kx + dx, "FXP+" + s_, tol=t_), N(KY(28.83), "FXP+" + s_, tol=t_)),
            u,
            f"{name} {'dry/wet amount' if i == 0 else 'knob ' + what}",
            label=what,
            light=None,
        )
        P.put(
            "key_round",
            f"{u}.key_{'on' if i == 0 else i}",
            (M(bx + dx, s_, tol=t_), M(42.06, s_, tol=t_)),
            u,
            f"{name} {'on' if i == 0 else 'button ' + what}",
            light=FXC,
            **(dict(cap_icon="power sign") if i == 0 else {}),
        )
    P.put(
        "key_mode",
        f"{u}.mode",
        (M(142.57 + dx, s_, tol=t_), M(25.49, s_, tol=t_)),
        u,
        f"{name} mode, group or single",
        label="MODE",
        cap_icon="three bars",
        light=FXC,
    )
for s, dx, d1, d2 in (("deck_left", 0.0, "C", "A"), ("deck_right", R1, "D", "B")):
    left = s == "deck_left"
    s_, t_ = ("M138", 0.15) if left else ("M138+M18", 0.25)
    at = lambda x, y: (M(x + dx, s_, tol=t_), M(y, s_, tol=t_))
    mir = (lambda x: x) if left else (lambda x: round(500 - x, 2))
    P.place("jog_ring", f"{s}.jog_ring", JX["left" if left else "right"], JY, ZD, parent=f"plate_{s}")
    P.put("jog_rim", f"{s}.jog", (JX["left" if left else "right"], JY), s, "Jog wheel: scratch on top, nudge at the rim")
    P.place("jog_plate", f"{s}.jog_plate", JX["left" if left else "right"], JY, ZD + 15.6, parent=f"{s}.jog")
    P.put(
        "key_deck",
        f"{s}.deck",
        (M(mir(13.66), "M75" if left else "M18", tol=t_ + 0.05), M(66.25, "M75" if left else "M18", tol=t_ + 0.05)),
        s,
        f"Deck {d1}: switches the side to the second deck",
        label=f"DECK {d1}",
    )
    P.put(
        "key_load",
        f"{s}.load",
        (M(mir(142.66), "M91" if left else "M18", tol=t_ + 0.05), M(66.28, "M91" if left else "M18", tol=t_ + 0.05)),
        s,
        "Load the chosen track",
        label="LOAD",
    )
    for n, x, t in (("down", 14.70, "slower"), ("up", 26.22, "faster")):
        xx = x if left else round(500 - (14.70 + 26.22) + x, 2)
        P.put(
            "key_round",
            f"{s}.offset_{n}",
            (M(xx, "M94" if left else "M94+M18", tol=t_), M(201.76, "M94" if left else "M94+M18", tol=t_)),
            s,
            f"Tempo offset {n}, {t}",
            label="OFFSET",
            cap_icon="triangle " + n,
            light=FXC,
        )
    P.put(
        "display", f"{s}.display", at(93.3, 201.75), s, "Deck status and loop length", text_color="#ff4a2a", window=[100.6, 15.1]
    )
    P.put(
        "encoder_loop",
        f"{s}.loop_move",
        (N(54.43 + dx, "TC+" + s_, tol=t_), N(KY(221.53), "TC+" + s_, tol=t_)),
        s,
        "Loop move, press: loop active",
        label="MOVE",
        sublabel="ACTIVE",
    )
    P.put(
        "encoder_loop",
        f"{s}.loop_size",
        (N(132.41 + dx, "TC+" + s_, tol=t_), N(KY(221.52), "TC+" + s_, tol=t_)),
        s,
        "Loop size, press: set loop",
        label="SIZE",
        sublabel="SET",
    )
    P.put("key_loop", f"{s}.loop_in", at(80.33, 222.15), s, "Loop in", cap_text="IN", light=GRN, group_label="LOOP")
    P.put("key_loop", f"{s}.loop_out", at(106.49, 222.15), s, "Loop out", cap_text="OUT", light=GRN, group_label="LOOP")
    for i, x in enumerate((54.53, 80.34, 106.50, 132.30)):
        P.put(
            "key_loop",
            f"{s}.sample_{i + 1}",
            at(x, 247.19),
            s,
            f"Sample slot {i + 1}",
            cap_text="►",
            light=FXC,
            group_label="SAMPLES",
        )
        P.put("key_transport", f"{s}.cue_{i + 1}", at(x, 267.76), s, f"Hot cue {i + 1}", cap_text=str(i + 1), light=BLUE)
    for n, x, t, c, sub in (
        ("shift", 54.55, "Shift", "#f4f7f8", None),
        ("sync", 80.34, "Sync, with SHIFT: master", FXC, "MASTER"),
        ("cue", 106.50, "Cue, with SHIFT: to the start", BLUE, "|◄"),
        ("play", 132.31, "Play and pause, with SHIFT: keylock", GRN, "KEYLOCK"),
    ):
        P.put("key_transport", f"{s}.{n}", at(x, 292.5), s, t, cap_text=n.upper(), light=c, sublabel=sub)
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (M(mir(20.4), "M94" if left else "M94+M18", tol=t_ + 0.05), M(259.7, "M94" if left else "M94+M18", tol=t_ + 0.05)),
        s,
        "Tempo fader",
        label="TEMPO",
        slot=dict(x=M(mir(20.4), s_, "slot in the artwork", t_), y0=M(228.4, s_), y1=M(290.98, s_), w=M(2.06, s_)),
    )
for ch, dx in CH.items():
    low, s_ = ch.lower(), "M109" if ch in "BD" else "M138"
    x0 = 172.84 + dx
    g = lambda x, y, src=s_, t=0.15: (M(x + dx, src, tol=t), M(y, src, tol=t))
    P.put(
        "encoder_gain",
        f"mixer.gain_{low}",
        (N(x0, "FXP+EQ+M113"), N(KY(27.28), "FXP+EQ+M113")),
        "mixer",
        f"Gain, channel {ch}",
        label="GAIN",
    )
    for i, x in enumerate((163.19, 182.49)):
        P.put(
            "key_round",
            f"mixer.fx{i + 1}_{low}",
            g(x, 42.18, "M113"),
            "mixer",
            f"Send channel {ch} to FX {i + 1}",
            cap_text=str(i + 1),
            group_label="FX",
            light=FXC,
        )
    for n, y in (("hi", 69.65), ("mid", 99.57), ("low", 129.5)):
        P.put(
            "knob_small",
            f"mixer.{n}_{low}",
            (N(x0, "EQ+M114"), N(KY(y), "EQ+M114")),
            "mixer",
            f"{n.upper()}, channel {ch}",
            label=n.upper(),
        )
    P.put(
        "knob_filter",
        f"mixer.filter_{low}",
        (N(x0, "EQ+M114"), N(KY(159.62), "EQ+M114")),
        "mixer",
        f"Filter, channel {ch}",
        label="FILTER",
    )
    P.put(
        "key_cue",
        f"mixer.cue_{low}",
        g(172.84, 185.77, "M115"),
        "mixer",
        f"Headphone cue, channel {ch}",
        cap_text="CUE",
        light="#dfeaf2",
    )
    P.put("led_deck", f"mixer.deck_{low}", g(172.86, 201.78), "mixer", f"Channel {ch} lamp", label=ch)
    P.put(
        "fader_cap",
        f"mixer.fader_{low}",
        g(172.79, 240.7),
        "mixer",
        f"Channel fader {ch}",
        slot=dict(x=M(172.79 + dx, s_, "slot in the artwork"), y0=M(215.1, s_), y1=M(266.4, s_), w=M(2.0, s_)),
    )
    mx = {"C": 187.85, "A": 226.44, "B": 273.65, "D": 312.19}[ch]
    P.put(
        "meter_channel",
        f"mixer.meter_{low}",
        (M(mx, s_), M(240.92, s_)),
        "mixer",
        f"Channel level {ch}",
        leds=dict(columns=[mx], count=7, pitch=6.515, y0=221.37, w=1.35, d=5.07, colors=[RED, RED] + [BLUE] * 5, shape="rect"),
    )
    ax, bx = {"C": (185.00, 190.72), "A": (223.56, 229.26), "B": (270.86, 276.33), "D": (309.44, 315.02)}[ch]
    P.put(
        "led_arrow",
        f"mixer.catch_up_{low}",
        (M(ax, s_), M(273.3, s_)),
        "mixer",
        f"Channel {ch}: move the fader up to catch the value",
        rot_deg=0,
        light=BLUE,
    )
    P.put(
        "led_arrow",
        f"mixer.catch_down_{low}",
        (M(bx, s_), M(273.3, s_)),
        "mixer",
        f"Channel {ch}: move the fader down to catch the value",
        rot_deg=180,
        light=BLUE,
    )
P.put(
    "knob_small",
    "mixer.main_level",
    (N(250.0, "EQ+BR+M110"), N(28.96, "EQ+BR+M110")),
    "mixer",
    "Main output level",
    label="MAIN",
    sublabel="LEVEL",
)
for n, x in (("l", 232.56), ("r", 267.49)):
    P.put(
        "meter_main",
        f"mixer.main_meter_{n}",
        (M(x, "M110"), M(30.65, "M110")),
        "mixer",
        f"Main level, {'left' if n == 'l' else 'right'}",
        label="CLIP",
        leds=dict(columns=[x], count=5, pitch=5.025, y0=20.6, w=1.3, d=4.05, colors=[RED] + [BLUE] * 4, shape="rect"),
    )
P.put(
    "encoder_browse",
    "mixer.browse",
    (N(250.02, "EQ+M121"), N(KY(69.67), "EQ+M121")),
    "mixer",
    "Browse, press to open a folder; with SHIFT it steers the preview player",
    label="BROWSE",
)
for n, x, w_ in (("snap", 236.52, "warning"), ("master", 249.97, "usb"), ("quant", 263.53, "phones")):
    P.put(
        "key_round",
        f"mixer.{n}",
        (M(x, "M118"), M(105.55, "M118")),
        "mixer",
        {"snap": "Snap", "master": "Tempo master clock", "quant": "Quantise"}[n],
        label=n.upper(),
        light=FXC,
    )
    P.put(
        "led_icon",
        f"mixer.sign_{w_}",
        (M(x, "M118", tol=0.2), M(90.05, "M118", tol=0.2)),
        "mixer",
        {"snap": "Warning lamp", "master": "USB lamp", "quant": "Headphone lamp"}[n],
        icon={"snap": "triangle with !", "master": "usb trident", "quant": "headphones"}[n],
    )
P.put(
    "knob_small",
    "recorder.dry_wet",
    (N(250.03, "EQ+LR+M125"), N(KY(129.53), "EQ+LR+M125")),
    "loop_recorder",
    "Loop recorder dry/wet",
    label="DRY/WET",
    group_label="LOOP RECORDER",
)
for n, x, y, t, ic, c in (
    ("size", 241.02, 150.96, "Loop recorder size", "►◄", BLUE),
    ("undo", 259.04, 150.96, "Loop recorder undo, redo", "×", BLUE),
    ("rec", 241.01, 169.02, "Loop recorder record", "●", RED),
    ("play", 259.04, 169.01, "Loop recorder play", "►", GRN),
):
    P.put("key_round", f"recorder.{n}", (M(x, "M125"), M(y, "M125")), "loop_recorder", t, label=n.upper(), cap_icon=ic, light=c)
P.put(
    "key_round",
    "mixer.browse_key",
    (M(250.0, "M121"), M(185.74, "M121")),
    "mixer",
    "Browse mode, opens the large browser",
    label="BROWSE",
    cap_icon="magnifier",
    light=BLUE,
)
P.put(
    "cross_cap",
    "mixer.crossfader",
    (M(250.03), M(298.15)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=M(298.15), x0=M(226.0), x1=M(274.1), w=M(2.1)),
)

# ---- 7. where everything stands: rear and front -------------------------------------------------------------------------------------------------
RK = dict(face="rear")
for n, ch in (("out_2", 2), ("out_1", 1), ("in_4", 4), ("in_3", 3), ("in_2", 2), ("in_1", 1)):
    kind = "Main out" if n.startswith("out") else f"Input channel {'D' if ch > 2 else 'C'}"
    P.put(
        "rca",
        f"rear.rca_{n}",
        (rx_(RCA_X[n]), rz_(RCA_H)),
        "rear",
        f"{kind}, phono {ch}",
        label=str(ch),
        style="rca_red" if ch in (2, 4) else "rca_white",
        group_label="MAIN OUT" if n.startswith("out") else f"INPUT CHANNEL {'D' if ch > 2 else 'C'}",
        **RK,
    )
for n, lab, t in (
    ("main_out_2", "2", "Main out 2, 6.35 mm"),
    ("main_out_1", "1", "Main out 1, 6.35 mm"),
    ("mic", "MIC", "Microphone, 6.35 mm"),
    ("footswitch", "FOOTSWITCH", "Footswitch, 6.35 mm"),
):
    P.put("jack_rear", f"rear.{n}", (rx_(JACK_X[n]), rz_(JACK_H)), "rear", t, label=lab, **RK)
P.put("rear_knob", "rear.gain_d", (rx_(RKNOB_X["gain_d"]), rz_(RKNOB_H)), "rear", "Input gain, channel D", label="GAIN", **RK)
P.put("rear_knob", "rear.gain_mic", (rx_(RKNOB_X["gain_mic"]), rz_(RKNOB_H)), "rear", "Microphone gain", label="GAIN", **RK)
for n, a, b in (("thru_usb", "THRU", "USB"), ("line_phono_d", "LINE", "PHONO"), ("line_phono_c", "LINE", "PHONO")):
    P.put(
        "slide_switch",
        f"rear.{n}",
        (rx_(SW_X[n]), rz_(SW_H)),
        "rear",
        f"{a.title()} or {b if b == 'USB' else b.title()}",
        label=a,
        sublabel=b,
        positions=[a, b],
        **RK,
    )
P.put(
    "midi_socket",
    "rear.midi_out",
    (rx_(DIN_X["midi_out"]), rz_(DIN_H)),
    "rear",
    "MIDI out",
    label="OUT",
    group_label="MIDI",
    **RK,
)
P.put("midi_socket", "rear.midi_in", (rx_(DIN_X["midi_in"]), rz_(DIN_H)), "rear", "MIDI in", label="IN", group_label="MIDI", **RK)
P.put("kensington", "rear.lock", (rx_(OTH["lock"][0]), rz_(OTH["lock"][1])), "rear", "Security slot", **RK)
P.put("ground_screw", "rear.ground", (rx_(OTH["ground"][0]), rz_(OTH["ground"][1])), "rear", "Ground screw for turntables", **RK)
P.put(
    "usb_b",
    "rear.usb",
    (rx_(OTH["usb"][0]), rz_(OTH["usb"][1])),
    "rear",
    "USB to the computer",
    label="USB",
    group_label="POWER",
    **RK,
)
P.put(
    "dc_in",
    "rear.dc",
    (rx_(OTH["dc"][0]), rz_(OTH["dc"][1])),
    "rear",
    "Power supply 9 to 20 V",
    label="9-20 V DC",
    group_label="POWER",
    **RK,
)
P.put(
    "power_key",
    "rear.power",
    (rx_(OTH["power"][0]), rz_(OTH["power"][1])),
    "rear",
    "On and off",
    label="ON/OFF",
    group_label="POWER",
    **RK,
)
P.put(
    "phones_jack",
    "front.phones",
    (fx_(OTH["phones"][0]), fz_(FK_H)),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    label="PHONES",
)
for n, lab, t in (
    ("cue_mix", "CUE MIX", "Cue mix"),
    ("cue_vol", "CUE VOL", "Cue volume"),
    ("mic_vol", "MIC VOL", "Microphone volume"),
):
    P.put("front_knob", f"front.{n}", (fx_(FK_X[n]), fz_(FK_H)), "front", t, face="front", label=lab)
    P.place("front_ring", f"front.{n}_ring", fx_(FK_X[n]), D - 0.1, fz_(FK_H), parent="case", face="front")

# ---- 8. printing -----------------------------------------------------------------------------------------------------------------------------------
UP = 0.02  # the print lies on (deck plates) or under (clear mixer plates) the surface; 0.02 only keeps it visible in a simple build
box_ = lambda r, src, tol, tag="drw", name="ink": Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    tag,
    tol,
    name,
)
side_ = lambda x, y: "under the clear plate" if 153.0 < x < 347.0 else "on the plate"


def line(x0, y0, x1, y1, src, color, wide=None, **kw):
    """a straight printed line, or a filled bar when wide is None"""
    if wide is not None:
        h = wide / 2
        x0, y0, x1, y1 = (x0 - h, y0, x1 + h, y1) if x0 == x1 else (x0, y0 - h, x1, y1 + h)
    P.print(
        "printed_line",
        [round(v, 2) for v in (x0, y0, x1, y1)],
        src,
        color=color,
        level=kw.pop("level", UP),
        side=side_((x0 + x1) / 2, y0),
        **kw,
    )


def strokes(xs, ys, wide, src, color, **kw):
    """equal parallel ticks: xs = (x0, x1) with a list of y, or a list of x with ys = (y0, y1)"""
    if isinstance(ys, list):
        P.print(
            "printed_lines",
            [round(v, 2) for v in (xs[0], min(ys) - wide / 2, xs[1], max(ys) + wide / 2)],
            src,
            points=[[round(xs[0], 2), y, round(xs[1], 2), y] for y in ys],
            x=[round(v, 2) for v in xs],
            y_list=ys,
            line_mm=wide,
            color=color,
            level=UP,
            side=side_(xs[0], ys[0]),
            **kw,
        )
    else:
        P.print(
            "printed_lines",
            [round(v, 2) for v in (min(xs) - wide / 2, ys[0], max(xs) + wide / 2, ys[1])],
            src,
            points=[[x, ys[0], x, ys[1]] for x in xs],
            x=xs,
            y=list(ys),
            line_mm=wide,
            color=color,
            level=UP,
            side=side_(xs[0], ys[0]),
            **kw,
        )


def ring(x, y, r0, r1, src, color, arcs=((0, 360),), **kw):
    P.print(
        "printed_arc",
        [round(v, 2) for v in (x - r1, y - r1, x + r1, y + r1)],
        src,
        centre=[round(x, 2), round(y, 2)],
        r_outer=r1,
        r_inner=r0,
        line_mm=round(r1 - r0, 2),
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        level=UP,
        side=side_(x, y),
        **kw,
    )


def dot(x, y, d, src, color, **kw):
    P.print(
        "printed_dots",
        [round(v, 2) for v in (x - d / 2, y - d / 2, x + d / 2, y + d / 2)],
        src,
        points=[[round(x, 2), round(y, 2)]],
        dot_mm=d,
        color=color,
        **(kw or dict(level=UP, side=side_(x, y))),
    )


# the slate fields
SLATE, SLATE2 = "#3a4450", "#2c343d"
for left in (True, False):
    q = (lambda a, b: (a, b)) if left else (lambda a, b: (round(500 - b, 2), round(500 - a, 2)))
    s_ = "TC+M75" if left else "TC+M18"
    a, b = q(9.2, 38.6)
    P.print(
        "printed_box",
        [a, 194.2, b, 309.2],
        s_,
        color=SLATE,
        corner_r=0.6,
        level=0.01,
        side="on the plate",
        what="tempo field, slate blue-grey",
    )
    a, b = q(11.0, 29.7)
    P.print(
        "printed_box",
        [a, 223.1, b, 297.5],
        s_,
        color="#17191c",
        corner_r=0.4,
        level=0.015,
        side="on the plate",
        what="dark run of the tempo cap",
    )
P.print(
    "printed_box",
    [230.67, 56.97, 269.38, 87.0],
    "M121+EQ",
    color=SLATE2,
    corner_r=0.6,
    level=0.01,
    side="under the clear plate",
    what="browse field",
)
P.print(
    "printed_box",
    [230.67, 112.04, 269.32, 179.23],
    "M125+LR",
    color=SLATE2,
    corner_r=0.6,
    level=0.01,
    side="under the clear plate",
    what="loop recorder field",
)
# words
CAPW = {"FX 1": DIM, "FX 2": DIM, "SAMPLES": ORANGE, "SHIFT": DIM}
for w in json.load(open(f"{RAW}/work/words.json")):
    r, t = w["rect"], w["text"]
    x, y = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    kw = dict(on=w["on"]) if w.get("on") else dict(level=UP, side=side_(x, y))
    if t in ("ring", "ringdot"):
        ring(x, y, round((r[2] - r[0]) / 2 - 0.36, 2), round((r[2] - r[0]) / 2, 2), w["src"], WHITE)
        if t == "ringdot":
            dot(x, y, 1.0, w["src"], WHITE)
        continue
    if t == "|<":
        P.print(
            "printed_icon",
            r,
            w["src"],
            icon="to the start: a bar and a triangle that points left",
            outlines=[
                [[r[0], r[1]], [r[0] + 0.55, r[1]], [r[0] + 0.55, r[3]], [r[0], r[3]]],
                [[r[0] + 0.75, y], [r[2], r[1]], [r[2], r[3]]],
            ],
            color=WHITE,
            **kw,
        )
        P.text("|◄", box_(r, w["src"], w["tol"]), color=WHITE, **dict(kw, same_as_icon=True)) if False else None
        continue
    if t in "[]" and len(t) == 1:
        a, b = (r[0], r[2]) if t == "[" else (r[2], r[0])
        P.print(
            "printed_line",
            r,
            w["src"],
            points=[[b, r[1]], [a, r[1]], [a, r[3]], [b, r[3]]],
            line_mm=0.4,
            color=WHITE,
            part_of="bracket round 0%",
            **kw,
        )
        continue
    c = "#101011" if w.get("on", "").startswith("mixer.cue") else CAPW.get(t, WHITE)
    P.text(t, box_(r, w["src"], w["tol"]), color=c, **kw)
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    left = s == "deck_left"
    src = "M84" if left else "M84+M18"
    lv = -0.9  # in the display window, under the clear plate
    dsp = dict(level=lv, on_window=f"{s}.display")
    n1, n2 = ("DECK A", "DECK C") if left else ("DECK B", "DECK D")
    P.print(
        "printed_box",
        [round(46.5 + dx, 2), 196.34, round(61.84 + dx, 2), 200.93],
        src,
        color="#e8eaec",
        corner_r=0.3,
        lit="red",
        **dsp,
    )
    P.text("ON AIR", box_([49.5 + dx, 197.34, 58.55 + dx, 199.9], src, 0.15), color="#0c0c0e", **dict(dsp, level=lv + 0.01))
    P.print(
        "printed_frame",
        [round(46.58 + dx, 2), 202.86, round(61.93 + dx, 2), 207.4],
        src,
        line_mm=0.35,
        corner_r=0.3,
        color="#e8eaec",
        lit="red",
        **dsp,
    )
    P.text("SAMPLES", box_([48.04 + dx, 203.75, 60.53 + dx, 206.45], src, 0.15), color="#e8eaec", lit="red", **dsp)
    P.text(n1, box_([75.37 + dx, 197.24, 85.08 + dx, 200.0], src, 0.15), color="#e8eaec", lit="blue", **dsp)
    P.text(n2, box_([75.30 + dx, 203.74, 85.07 + dx, 206.45], src, 0.15), color="#e8eaec", lit="white", **dsp)
    P.text("KEYLOCK", box_([100.41 + dx, 197.25, 112.46 + dx, 199.97], src, 0.15), color="#e8eaec", lit="white", **dsp)
    P.text("MASTER", box_([100.80 + dx, 203.75, 111.48 + dx, 206.45], src, 0.15), color="#e8eaec", lit="red", **dsp)
    for n, x0 in (("left", 124.7), ("right", 132.13)):
        P.print(
            "printed_text",
            [round(x0 + dx, 2), 197.21, round(x0 + 5.57 + dx, 2), 206.49],
            "M84" if left else "M84+M18",
            text="8",
            size_mm=9.28,
            text_size=12.9,
            color="#6b706a",
            what=f"{n} 7-segment figure, strokes 0.78 mm",
            lit="orange-red",
            **dsp,
        )
    # rings and frames of the deck
    P.print(
        "printed_frame",
        [round(42.6 + dx, 2), 239.2, round(143.9 + dx, 2), 255.4],
        "TC+M138" if left else "TC+M18",
        line_mm=0.6,
        corner_r=1.0,
        color=ORANGE,
        level=UP,
        side="on the plate",
        title="SAMPLES",
    )
    for x in (54.43, 132.41):
        ring(x + dx, KY(221.52), 10.1, 11.1, "TC" if left else "TC+M18", WHITE)
    # tempo scale: the right deck is the mirror image
    q = (lambda x: x) if left else (lambda x: round(500 - x, 2))
    a, b = sorted((q(30.9), q(31.9)))
    P.print(
        "printed_box",
        [a, 228.4, b, 291.0],
        "TC+M94",
        color=WHITE,
        corner_r=0.0,
        level=UP,
        side="on the plate",
        what="line of the tempo scale",
    )
    a, b = sorted((q(31.9), q(37.1)))
    strokes((a, b), [231.6, 259.9, 288.5], 0.8, "TC+M94", WHITE)
    a, b = sorted((q(31.9), q(35.0)))
    strokes((a, b), [round(231.6 + 4.742 * i, 2) for i in range(1, 12) if i != 6], 0.5, "TC+M94", WHITE)
ARCS = ((3.2, 156.5), (202.8, 357.0))
for u, dx in (("fx1", 0.0), ("fx2", RF)):
    for x in (18.05, 51.45, 84.82, 118.19):
        ring(x + dx, KY(28.83), 8.08, 8.98, "FXP+M122", WHITE, ARCS)
for ch, dx in CH.items():
    x0 = 172.84 + dx
    ring(x0, KY(27.28), 8.08, 8.98, "FXP+EQ", WHITE)
    for y in (69.65, 99.57, 129.5):
        ring(x0, KY(y), 8.08, 8.98, "EQ", WHITE, ARCS)
    ring(x0, KY(159.62), 10.15, 11.0, "EQ", WHITE, ARCS)
    s_ = "M138" if ch in "CA" else "M109"
    L_ = {"C": (186.52, 189.31), "A": (224.97, 227.89), "B": (271.83, 274.74), "D": (310.49, 313.38)}[ch]
    P.text(
        ch,
        box_([L_[0], 199.3, L_[1], 204.28], s_, 0.15),
        color="#aab4bc",
        level=UP,
        side="under the clear plate",
        lit="blue together with the bar",
    )
    X = 172.79 + dx
    ys = [224.57, 231.11, 237.63, 244.12, 250.66, 257.18]
    strokes((X - 11.57, X - 8.31), ys, 0.65, s_, WHITE)
    strokes((X + 8.15, X + 11.44), ys, 0.65, s_, WHITE)
    strokes((X - 11.56, X - 3.97), [218.4, 263.47], 1.05, s_, WHITE)
    strokes((X + 4.0, X + 11.42), [218.4, 263.47], 1.05, s_, WHITE)
    for x in (X - 2.35, X + 2.2):
        line(x, 217.9, x, 264.0, s_, WHITE, 0.5)
    for s, x1, y1 in ((-1, X - 3.97, 218.4), (1, X + 4.0, 218.4), (-1, X - 3.97, 263.47), (1, X + 4.0, 263.47)):
        (
            P.print(
                "printed_line",
                [min(x1, X + s * 2.3), y1 - 0.5, max(x1, X + s * 2.3), y1 + 0.5],
                s_,
                color=WHITE,
                level=UP,
                side="under the clear plate",
                what="end bar runs into the upright line",
            )
            if False
            else None
        )
    for i, x in enumerate((163.19, 182.49)):
        r = (162.55, 163.75) if i == 0 else (181.55, 183.35)
        P.text(
            str(i + 1), box_([r[0] + dx, 40.6, r[1] + dx, 43.7], "M113", 0.2), color="#101011", on=f"mixer.fx{i + 1}_{ch.lower()}"
        )
ring(250.0, 28.96, 8.08, 8.98, "EQ+M110", WHITE, ((0, 156.8), (202.5, 360)))
ring(250.03, KY(129.53), 8.08, 8.98, "EQ+M125", WHITE, ((2.8, 156.5), (202.2, 356.8)))
ring(250.02, KY(69.67), 10.12, 11.02, "EQ+M121", WHITE)
for x in (192.1, 307.9):
    line(x, 54.2, x, 202.0, "M109+EQ", DIM, 0.4)
    line(x, 14.6, x, 48.2, "M109+FXP", DIM, 0.4)
for x in (236.51, 249.96, 263.5):
    line(x, 97.88, x, 100.43, "M118", DIM, 0.4)
# lamp signs of the browse field
ring(262.77, 59.76, 0.79, 1.15, "M121", WHITE)
dot(262.77, 59.76, 1.0, "M121", WHITE)
P.print(
    "printed_icon", [265.02, 58.59, 267.54, 60.85], "M121", icon="headphones", color=WHITE, level=UP, side="under the clear plate"
)
# crossfader field
for x in (229.04, 271.02):
    line(x, 286.6, x, 294.0, "M138", WHITE, 1.04)
    line(x, 301.6, x, 306.85, "M138", WHITE, 1.04)
strokes([234.29, 239.55, 244.8, 255.3, 260.53, 265.77], (292.44, 294.99), 0.7, "M138", WHITE)
strokes([234.29, 239.55, 244.8, 255.3, 260.53, 265.77], (301.6, 303.98), 0.7, "M138", WHITE)
line(229.0, 295.87, 271.0, 295.87, "M138", WHITE, 0.7)
line(229.0, 300.56, 271.0, 300.56, "M138", WHITE, 0.7)
line(250.02, 286.6, 250.02, 287.87, "M138", WHITE, 1.03)
for a, b, tip in ((216.18, 219.10, 216.18), (280.89, 283.77, 283.77)):
    P.print(
        "printed_icon",
        [a, 296.8, b, 299.5],
        "M138",
        icon="arrow",
        outline=[[tip, 298.15], [a + b - tip, 296.8], [a + b - tip, 299.5]],
        color=WHITE,
        level=UP,
        side="under the clear plate",
    )
# signs on the round keys
SIGN = lambda k, pts, src, w=0.6: P.print(
    "printed_line",
    [round(v, 2) for v in (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))],
    src,
    points=[[round(a, 2), round(b, 2)] for a, b in pts],
    line_mm=w,
    color=INK,
    on=k,
    part_of="sign on the key",
)
TRI = lambda k, pts, src: P.print(
    "printed_icon",
    [round(v, 2) for v in (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))],
    src,
    icon="triangle",
    outline=[[round(a, 2), round(b, 2)] for a, b in pts],
    color=INK,
    on=k,
    part_of="sign on the key",
)
turn = lambda cx, cy, r, a0, a1, n=12: [
    [cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n))]
    for i in range(n + 1)
]
for u, dx in (("fx1", 0.0), ("fx2", RF)):
    for y in (24.19, 25.49, 26.79):
        P.print(
            "printed_box",
            [round(142.57 + dx - 1.9, 2), round(y - 0.37, 2), round(142.57 + dx + 1.9, 2), round(y + 0.37, 2)],
            "M122+CORNER",
            color=INK,
            corner_r=0.05,
            on=f"{u}.mode",
            part_of="three bars",
        )
    x = 30.45 + dx
    SIGN(f"{u}.key_on", turn(x, 42.2, 1.6, 35, 325), "M122+FXP", 0.55)
    SIGN(f"{u}.key_on", [[x, 40.1], [x, 42.0]], "M122+FXP", 0.55)
for s, o in (("deck_left", 0.0), ("deck_right", 500 - 40.92)):
    for n, x, d in (("down", 14.70 + o, 1), ("up", 26.22 + o, -1)):
        TRI(f"{s}.offset_{n}", [[x - 1.3, 201.76 - d * 0.95], [x + 1.3, 201.76 - d * 0.95], [x, 201.76 + d * 1.15]], "M94+PF")
TRI("recorder.size", [[239.45, 149.75], [240.95, 150.96], [239.45, 152.17]], "M125+C_REC")
TRI("recorder.size", [[242.59, 149.75], [241.09, 150.96], [242.59, 152.17]], "M125+C_REC")
SIGN("recorder.undo", [[258.0, 149.9], [260.1, 152.0]], "M125+C_REC", 0.65)
SIGN("recorder.undo", [[258.0, 152.0], [260.1, 149.9]], "M125+C_REC", 0.65)
P.print(
    "printed_dots",
    [239.61, 167.62, 242.41, 170.42],
    "M125+C_REC",
    points=[[241.01, 169.02]],
    dot_mm=2.8,
    color=INK,
    on="recorder.rec",
)
TRI("recorder.play", [[258.1, 167.7], [260.4, 169.01], [258.1, 170.3]], "M125+C_REC")
SIGN("mixer.browse_key", turn(249.75, 185.45, 1.2, 0, 360, 16), "M121+C_BKEY", 0.5)
SIGN("mixer.browse_key", [[250.65, 186.35], [251.7, 187.4]], "M121+C_BKEY", 0.7)
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    for i, x in enumerate((52.9, 78.8, 105.1, 131.1)):
        P.print(
            "printed_icon",
            [round(x + dx, 2), 243.9, round(x + 2.55 + dx, 2), 247.5],
            "TC",
            icon="play triangle",
            outline=[[round(x + dx, 2), 243.9], [round(x + 2.55 + dx, 2), 245.7], [round(x + dx, 2), 247.5]],
            color=WHITE,
            on=f"{s}.sample_{i + 1}",
        )
# maker signs on the top: blank zones
P.brand([8.0, 4.0, 97.0, 11.5], "FXP+TOPL", "sign and TRAKTOR KONTROL S4 lettering on the rear rim, white", level=UP)
P.brand([483.3, 3.4, 494.2, 11.7], "TOPR+M18", "maker's sign on the rear rim, white", level=UP)
for s, x in (("deck_left", 76.5), ("deck_right", 423.5)):
    P.brand([x - 21.7, 104.1, x + 21.7, 147.5], "FXP+JW+M75", "round logo in the middle of the jog plate, white", on=f"{s}.jog")
# rear wall: x from the left as seen from above, heights above the desk
WW = json.load(open(f"{RAW}/work/wallwords.json"))
wbox = lambda r, src, tol=0.35: Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    "drw",
    tol,
    "ink",
)
RW_ = {
    "MAIN OUT": "MAIN OUT",
    "mo_2a": "2",
    "mo_1a": "1",
    "mo_2b": "2",
    "mo_1b": "1",
    "GAIN_D": "GAIN",
    "THRU": "THRU",
    "USB_D": "USB",
    "LINE_D": "LINE",
    "PHONO_D": "PHONO",
    "d_4": "4",
    "d_IN": "IN",
    "d_3": "3",
    "GAIN_M": "GAIN",
    "MIC": "MIC",
    "LINE_C": "LINE",
    "PHONO_C": "PHONO",
    "c_2": "2",
    "c_IN": "IN",
    "c_1": "1",
    "POWER": "POWER",
    "USB_P": "USB",
    "DC": "9-20 V DC",
    "ONOFF": "ON/OFF",
    "FOOTSWITCH": "FOOTSWITCH",
    "OUT": "OUT",
    "IN_midi": "IN",
}
for k, r in WW["rear"].items():
    src = (
        "M134"
        if k[:2] in ("mo", "d_") or k.endswith("_D") or k in ("MAIN OUT", "THRU", "GAIN_M", "MIC")
        else (
            "M135"
            if k.endswith("_C") or k[:2] == "c_"
            else "M136" if k in ("POWER", "USB_P", "DC", "ONOFF", "p_line") else "M133"
        )
    )
    if k in RW_:
        P.text(RW_[k], wbox(r, src), face="rear", color="#e9eaea")
    else:
        P.print("printed_line", [round(v, 2) for v in r], src, face="rear", color="#e9eaea")
P.text("MIDI", wbox([85.47, 43.15, 95.5, 45.85], "M133"), face="rear", color="#e9eaea")
P.text("INPUT CHANNEL D", wbox([257.2, 43.15, 279.4, 45.85], "INP"), face="rear", color="#e9eaea")
P.text("INPUT CHANNEL C", wbox([155.9, 43.1, 178.3, 45.7], "INP"), face="rear", color="#e9eaea")
P.print("printed_line", [143.3, 35.45, 192.6, 35.95], "INP", face="rear", color="#e9eaea")


def wall_frame(x0, x1, gap, title):
    """thin frame with the title in a gap of its upper side; r 1 mm"""
    z0, z1, r = 14.9, 45.6, 1.0
    bow = lambda cx, cz, a0: [
        [round(cx + r * math.sin(math.radians(a0 + 15 * i)), 2), round(cz + r * math.cos(math.radians(a0 + 15 * i)), 2)]
        for i in range(7)
    ]
    pts = (
        [[gap[1], round(z1, 2)]]
        + bow(x1 - r, z1 - r, 0)
        + bow(x1 - r, z0 + r, 90)
        + bow(x0 + r, z0 + r, 180)
        + bow(x0 + r, z1 - r, 270)
        + [[gap[0], round(z1, 2)]]
    )
    P.print(
        "printed_line",
        [round(v, 2) for v in (x0, z0, x1, z1)],
        "M134+BK",
        face="rear",
        points=pts,
        line_mm=0.45,
        color="#e9eaea",
        title=title,
        part_of="frame",
    )


wall_frame(341.92, 416.26, (371.0, 385.6), "MAIN OUT")
wall_frame(196.47, 340.70, (256.0, 280.4), "INPUT CHANNEL D")
wall_frame(140.84, 195.04, (155.2, 178.8), "INPUT CHANNEL C")
wall_frame(67.39, 113.37, (84.6, 96.4), "MIDI")
P.brand([445.4, 14.4, 488.6, 45.7], "BK", "large maker's sign, white", face="rear")
for k, r in WW["front"].items():
    if k == "icon":
        P.print("printed_icon", [round(v, 2) for v in r], "M136", face="front", icon="headphones", color="#e9eaea")
    else:
        P.text(k, wbox(r, "M136"), face="front", color="#e9eaea")
P.brand([12.0, 15.6, 167.0, 38.6], "VV+FRONTP", "large TRAKTOR lettering with its sign, white", face="front")

# ---- 9. the six let-in plates, with an opening for every control that stands in them -----------------------------------------------------------------
circ = lambda x, y, d, n: [
    [round(x + d / 2 * math.sin(2 * math.pi * i / n), 2), round(y - d / 2 * math.cos(2 * math.pi * i / n), 2)] for i in range(n)
]


def rbox(x, y, w, d, r):
    r = min(r, w / 2 - 0.01, d / 2 - 0.01)
    out = []
    for cx, cy, a0 in (
        (x + w / 2 - r, y - d / 2 + r, 0),
        (x + w / 2 - r, y + d / 2 - r, 90),
        (x - w / 2 + r, y + d / 2 - r, 180),
        (x - w / 2 + r, y - d / 2 + r, 270),
    ):
        out += [
            [round(cx + r * math.sin(math.radians(a0 + 22.5 * i)), 2), round(cy - r * math.cos(math.radians(a0 + 22.5 * i)), 2)]
            for i in range(5)
        ]
    return out


NAMES = dict(
    plate_fx_left="Effect plate, left",
    plate_gain="Gain plate",
    plate_fx_right="Effect plate, right",
    plate_deck_left="Deck plate, left",
    plate_mixer="Mixer plate",
    plate_deck_right="Deck plate, right",
)
PREF = dict(
    plate_fx_left=[("FXP", "plate, its edges and the step"), ("M122", "openings and print"), ("CORNER", "from above")],
    plate_gain=[("BR", "plate, its edge and the rail"), ("M109", "openings and print"), ("BK", "from behind")],
    plate_fx_right=[("BK", "from behind"), ("M18", "openings and print"), ("TOPR", "from above")],
    plate_deck_left=[("TC", "plate close up"), ("M75", "openings and print"), ("TOPL", "from above")],
    plate_mixer=[("EQ", "plate and its gap to the deck plate"), ("M109", "openings and print"), ("FA", "gloss plate from low")],
    plate_deck_right=[("PF", "plate close up"), ("M18", "openings and print"), ("TOPR", "from above")],
)
for id, (x0, x1, y0, y1, top) in PLATES.items():
    mx, my, holes = (x0 + x1) / 2, (y0 + y1) / 2, []
    for it in P.items:
        a, b = (
            (it["a"], it["b"])
            if it["face"] == "top"
            else (
                (it["x"], it["y"])
                if it["face"] is None and P.parts[it["part"]]["kind"] == "ring" and it["points"] is None
                else (None, None)
            )
        )
        if a is None or not (x0 < a < x1 and y0 < b < y1):
            continue
        q, kw = P.parts[it["part"]]["dims"], it["kw"] if "kw" in it else {}
        if kw.get("slot"):
            t = kw["slot"]
            holes.append(
                rbox((t["x0"] + t["x1"]) / 2 - mx, t["y"] - my, t["x1"] - t["x0"], t["w"], 0.3)
                if "x0" in t
                else rbox(t["x"] - mx, (t["y0"] + t["y1"]) / 2 - my, t["w"], t["y1"] - t["y0"], 0.3)
            )
        elif "opening_dia" in q:
            holes.append(circ(float(a) - mx, float(b) - my, float(q["opening_dia"]), 96 if q["opening_dia"] > 50 else 32))
        elif "opening_w" in q:
            holes.append(
                rbox(float(a) - mx, float(b) - my, float(q["opening_w"]), float(q["opening_d"]), float(q["opening_corner_r"]))
            )
    gloss = id in ("plate_mixer", "plate_gain")
    mat, col, fin, det = PL_TXT["gloss" if gloss else "deck"]
    P.part(
        id,
        NAMES[id],
        "plate",
        dict(
            w=photo(x1 - x0, "FXP+EQ+BK", "plate between its gaps, solved photos", 0.4),
            d=photo(y1 - y0, "FXP+EQ+TC", "plate between its gaps, solved photos", 0.4),
            h=TP if gloss else est(1.6, "let in flush beside the clear plates, so probably as thick", 0.8),
        ),
        look=dict(type="plate"),
        dims=dict(
            gap_w=photo(0.5, "FXP+TC", "dark gap to its neighbours", 0.2),
            corner_r=photo(0.5, "FXP", "corner", 0.3),
            openings=drw(len(holes), "M18", "openings cut from the places of the controls", 0),
        ),
        profile=dict(
            kind="flat plate with its openings",
            c="photo",
            src="FXP+EQ+TC+BK+M18",
            tol=0.3,
            base="bed in the shell",
            xy=rbox(0, 0, x1 - x0, y1 - y0, 0.5),
            holes=holes,
        ),
        material=mat,
        colour=col,
        finish=fin,
        detail=det,
        refs=PREF[id],
        build=[
            "Flat plate with the outline.",
            "Cut the openings listed in the profile.",
            (
                "Printed ground, lines and words on its underside, clear windows for the lights."
                if gloss
                else "Brushed hairlines along the width, print on top."
            ),
        ],
        unknown=["exact thickness", "how it is fixed (probably glued)"],
    )
    P.place(
        id,
        id,
        photo(mx, "FXP+EQ+BK", "middle between its gaps", 0.2),
        photo(my, "FXP+EQ+TC", "middle between its gaps", 0.3),
        top - (TP if gloss else 1.6),
        parent="case",
    )

# ---- 10. the rest ----------------------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(
        part="shell",
        material="black plastic, brushed look on the walls and rims",
        finish="hairlines run along the width on the front wall, the rear wall and both rims",
        color=BODY,
        src="W_OUT+W_FRONT",
    ),
    dict(
        part="deck and effect plates",
        material="brushed black sheet",
        finish="hairlines run left to right",
        color=TOPC,
        src="C_DECKD+CORNER",
    ),
    dict(
        part="mixer and gain plate",
        material="clear acrylic, printed black from below",
        finish="high gloss",
        color=GLOSS,
        src="EQ+FA",
    ),
    dict(part="jog plate", material="black plastic", finish="satin, very fine concentric grooves", color="#141416", src="C_JOG3"),
    dict(part="keys", material="black plastic with a slate light bar", finish="fine matt", color=KEY, src="C_SYNC+C_LOOP"),
    dict(
        part="round keys and CUE keys",
        material="milky translucent plastic, bluish white",
        finish="silky matt",
        color=FACE,
        src="C_BKEY+LR",
    ),
]
P.io = [
    dict(panel="rear", what="MAIN OUT, phono pair", count=1),
    dict(panel="rear", what="MAIN OUT, 6.35 mm TRS", count=2),
    dict(panel="rear", what="INPUT CHANNEL C and D, phono pair each, LINE or PHONO", count=2),
    dict(panel="rear", what="MIC in, 6.35 mm", count=1),
    dict(panel="rear", what="FOOTSWITCH, 6.35 mm TRS", count=1),
    dict(panel="rear", what="MIDI in and out, 5-pin DIN", count=2),
    dict(panel="rear", what="USB 2.0 type B", count=1),
    dict(panel="rear", what="DC 9 to 20 V", count=1),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo", count=1),
]
P.check(
    "width: outer edge to outer edge on the solved photo from behind",
    photo(500.1, "BK+TC", "right edge of the deck plate rim", 0.5),
    500,
    "M198",
    0.5,
)
P.check(
    "depth: rear wall to front wall on two solved photos of the underside",
    photo(322.0, "UNDER+UNDER2", "rear and front edge", 0.5),
    322,
    "M197",
    0.5,
)
P.check(
    "height: desk to raised strip on two straight photos of the ends",
    photo(51.4, "END_L+END_R", "raised strip above the desk, 51.2 to 51.45 at the scale of the depth", 0.6),
    52,
    "M198",
    1.5,
)
P.gaps = [
    "Height: the maker writes 5.2 cm; two end photos give 51.2 to 51.45 mm. The maker's number is used, the half millimetre lies in the gap under the case.",
    "Inside: a repair guide shows the boards, the faders and the headphone board (cited in images.json); nothing inside was measured, because it does not show from outside.",
    "Thickness of the six top plates: only the clear ones could be judged (1.6 mm) from the letters that seem to lie deeper; the brushed ones are taken as equal.",
    "Depth of the 21 screw wells and the drive of the screws are not measured; the teardown shows black pan-head screws in two kinds.",
    "The maker's lettering and signs (rear rim, jog plates, rear wall, front wall, underside) are blank zones on purpose.",
]
P.brief = dict(
    summary="Four-channel, two-deck controller of 2010 in black: brushed deck plates, a gloss mixer plate, a raised strip for the effects at the rear, black jog wheels with a printed round logo, black keys with a slate light bar, milky round keys.",
    start_from="No finished sibling. Case, knobs, caps and wall pieces are shared with the S4 MK2 and the S2 MK1; the plates, keys, jog tops, prints and colours are its own.",
    new_shapes=[
        "A shell with a raised rear strip: a slanted step 5.1 mm high runs across the whole width at y 49 to 53.",
        "Tray with four sharp edges and six square feet; the unit seems to float.",
        "Pot knobs with a flared skirt, 12 round grooves and a white rib that bends over the top edge.",
        "Jog wheel: low textured base ring, black cone rim with ribbed finger fields, flat plastic plate with fine grooves.",
        "Black keys with leaning sides, a printed word and a light bar let into the top face.",
        "Saddle-shaped tempo cap, wedge-shaped caps with a white line for the channel faders and the crossfader.",
    ],
)
P.play = [
    "FX units: DRY/WET and three knobs, a key under each; MODE changes between group and single mode.",
    "FX 1 and 2 in each channel strip send the channel to an effect unit.",
    "GAIN, HI, MID, LOW, FILTER, CUE and the channel fader: one set per channel, order C A B D from the left.",
    "BROWSE turns through the library; LOAD puts the track on the deck. DECK C and DECK D switch a side to its second deck.",
    "Loop: MOVE and SIZE encoders, IN and OUT keys. Sample keys: four slots, or hot cues 5 to 8. Keys 1 to 4: hot cues.",
    "SHIFT, SYNC, CUE, PLAY: transport; the words under the keys are the functions with SHIFT.",
    "OFFSET keys shift the middle of the tempo fader.",
    "Loop recorder in the middle: DRY/WET, SIZE, UNDO, REC, PLAY.",
]
for key, file, note in (
    ("BK", "work/cam-bk.json", "test unit, whole, from behind"),
    ("TC", "work/cam-tc.json", "test unit, left deck"),
    ("EQ", "work/cam-eq.json", "test unit, mixer"),
    ("FXP", "work/cam-fx.json", "test unit, rear left corner"),
    ("JW", "work/cam-jw.json", "test unit, left deck from the front left"),
):
    if os.path.exists(f"{RAW}/{file}"):
        P.camera_file(key, file, note=note)
if os.path.exists(f"{RAW}/work/flat-top.json"):
    P.flat_file("TOPW", "work/flat-top.json", note="used unit straight from above")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
