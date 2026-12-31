"""Traktor Kontrol S2 MK1 (2011) packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)
How the numbers were made: the maker's own artwork (straight from above, 2.3 to 8.3 px per mm) gives x and y; the same words and keys were then looked up on
four real units (straight-on photos, 8 to 23 px per mm) and lie there within 0.1 mm. Heights come from the manual's rear and front elevations, the solved cover
render and real photos; the ends, the underside and all finishes come from real units."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-s2-mk1"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
MAN = "manual/TRAKTOR_KONTROL_S2_MK1_Manuals.zip.zip"  # the English manual lies in this zip
IFX = lambda s: f"photo/ifixit_{s}.full.jpg"

# ---- 1. sources -----------------------------------------------------------------------------------------------------------------------
for key, page, title, tag, tol in (
    ("COVER", 1, "Manual cover: maker render, three-quarter view, 1240 px", "photo", 0.2),
    ("M17", 17, "Manual p.17: whole top with rear sockets and front knobs, artwork true to scale", "drw", 0.15),
    ("M67", 67, "Manual p.67: left deck, artwork true to scale", "drw", 0.2),
    ("M70", 70, "Manual p.70: mixer with its lights as in use", "drw", 0.3),
    ("M72", 72, "Manual p.72: rear elevation, 1.78 px per mm, enlarged fields on p.73 and 74", "drw", 0.3),
    ("M73", 73, "Manual p.73: rear, MIC and OUTPUTS fields", "drw", 0.2),
    ("M74", 74, "Manual p.74: rear, POWER field", "drw", 0.2),
    (
        "M75",
        75,
        "Manual p.75: right half of the front elevation with the side outlines of knobs, caps and jog, 2.83 px per mm",
        "drw",
        0.2,
    ),
    ("M77", 77, "Manual p.77: a knob and an encoder with their rings", "drw", 0.3),
    ("M78", 78, "Manual p.78: jog wheel from above", "drw", 0.3),
    ("M80", 80, "Manual p.80: slide switch and phono sockets", "drw", 0.3),
    ("M104", 104, "Manual p.104: the three warning lights", "drw", 0.3),
    ("M107", 107, "Manual p.107: effect unit, straight on", "drw", 0.2),
    ("M143", 143, "Manual p.143: whole front elevation", "drw", 0.4),
    ("M148", 148, "Manual p.148: sockets and working conditions", None, None),
):
    P.source(key, MAN, page=page, title=title, tag=tag, tol=tol)
for key, file, title, tag, tol in (
    (
        "ACUE",
        "photo/pcdn_CuesNLoops.png",
        "Maker artwork: loop, cue and transport keys of the left deck, straight on, 8.3 px per mm",
        "drw",
        0.1,
    ),
    ("AFX", "photo/pcdn_FXstrip.png", "Maker artwork: effect strip, straight on, 8.2 px per mm", "drw", 0.1),
    ("ADECK", "photo/virtualdj_Deck.png", "Maker artwork: left deck, straight on", "drw", 0.15),
    ("AMIX", "photo/virtualdj_Mixer.png", "Maker artwork: mixer, straight on", "drw", 0.15),
    ("ABRO", "photo/virtualdj_Browser.png", "Maker artwork: browser field, straight on", "drw", 0.15),
    ("ATOP", "photo/digitaldjtips_Traktor-S21.jpg", "Maker artwork: whole top without labels, 1204 px", "photo", 0.4),
    ("AFRONT", "photo/virtualdj_front.png", "Maker artwork: whole front, straight on", "drw", 0.4),
    ("AREAR", "photo/virtualdj_rear.png", "Maker artwork: whole rear, straight on", "drw", 0.4),
    (
        "HERO",
        "photo/bonedo_Teaser_NI_TraktorKontrolS2_006FIN-2048x1229.jpg",
        "Test unit, three-quarter view from the left, lights on",
        "photo",
        0.3,
    ),
    (
        "INTRO",
        "photo/googleapis_Intro_NI_TraktorKontrolS2_010FIN-2048x1229.jpg",
        "Test unit from the front and above",
        "photo",
        0.3,
    ),
    ("B010", "photo/bonedo_Intro_NI_TraktorKontrolS2_010FIN.jpg", "Test unit from the front and above, 3956 px", "photo", 0.3),
    (
        "B011",
        "photo/bonedo_TraktorSchriftzug_1_NI_TraktorKontrolS2_011FIN.jpg",
        "Test unit, front left part, 4483 px",
        "photo",
        0.3,
    ),
    (
        "TOPD",
        "photo/bonedo_Oberflaeche_NI_TraktorKontrolS2_013FIN-2048x1229.jpg",
        "Test unit from straight above, 2048 px",
        "photo",
        0.2,
    ),
    ("B013", "photo/bonedo_Oberflaeche_NI_TraktorKontrolS2_013FIN.jpg", "Test unit from straight above, 3561 px", "photo", 0.2),
    (
        "B014",
        "photo/bonedo_FX1_NI_TraktorKontrolS2_014FIN.jpg",
        "Test unit, effect unit 1 from straight above, 16 px per mm",
        "photo",
        0.15,
    ),
    (
        "B016",
        "photo/bonedo_Cue_Samples_NI_TraktorKontrolS2_016FIN.jpg",
        "Test unit, tempo fader, loop, cue and transport keys from straight above, 21 px per mm",
        "photo",
        0.15,
    ),
    (
        "B018",
        "photo/bonedo_Lordfader_NI_TraktorKontrolS2_018FIN.jpg",
        "Test unit, channel faders and crossfader from above",
        "photo",
        0.2,
    ),
    (
        "B020",
        "photo/bonedo_Sampler-Regler_NI_TraktorKontrolS2_020FIN.jpg",
        "Test unit, upper half of the mixer from straight above, 23 px per mm",
        "photo",
        0.15,
    ),
    (
        "B023",
        "photo/bonedo_Jogwheel_2_NI_TraktorKontrolS2_023FIN.jpg",
        "Test unit, right jog from straight above, 19 px per mm",
        "photo",
        0.2,
    ),
    ("B025", "photo/bonedo_Backpanel_NI_TraktorKontrolS2_025FIN.jpg", "Test unit, whole rear, 3747 px", "photo", 0.3),
    ("B026", "photo/bonedo_USB_NI_TraktorKontrolS2_026FIN.jpg", "Test unit, rear, lock slot and POWER field", "photo", 0.2),
    ("B027", "photo/bonedo_Output_NI_TraktorKontrolS2_027FIN.jpg", "Test unit, rear, OUTPUTS field", "photo", 0.2),
    ("B028", "photo/bonedo_Mic_NI_TraktorKontrolS2_028FIN.jpg", "Test unit, rear, MIC field", "photo", 0.2),
    (
        "B029",
        "photo/bonedo_NI-Logo_NI_TraktorKontrolS2_029FIN.jpg",
        "Test unit, rear corner with the side outlines of the effect knobs",
        "photo",
        0.3,
    ),
    ("B031", "photo/bonedo_Phones_NI_TraktorKontrolS2_031FIN.jpg", "Test unit, front, PHONES to MIC ENGAGE", "photo", 0.2),
    ("B035", "photo/bonedo_Fazit_NI_TraktorKontrolS2_035FIN.jpg", "Test unit, mixer knobs at a low angle, 4628 px", "photo", 0.3),
    (
        "B036",
        "photo/bonedo_Jogwheel_1_NI_TraktorKontrolS2_036FIN.jpg",
        "Test unit, left jog at a low angle, 4692 px",
        "photo",
        0.3,
    ),
    (
        "B038",
        "photo/bonedo_TraktorSchriftzug_2_NI_TraktorKontrolS2_038FIN.jpg",
        "Test unit, front left corner at a low angle, 4252 px",
        "photo",
        0.3,
    ),
    (
        "REARX",
        "photo/digitaldjtips_DS-PC-KONTROLS2_back.jpg",
        "Studio photo of a real unit, whole rear straight on, 9.4 px per mm",
        "photo",
        0.15,
    ),
    ("LEFT", "photo/yimg_i-img1200x900-17971353235032eehfyz36.jpg", "Used unit, left end", "photo", 0.5),
    ("RIGHT", "photo/yimg_i-img1200x900-17971353235254w3psdx605.jpg", "Used unit, right end", "photo", 0.5),
    ("FRONTP", "photo/yimg_i-img1200x900-17971353235042pxfk4834.jpg", "Used unit, whole front", "photo", 0.5),
    ("REARP", "photo/yimg_i-img1200x900-17971353234294bjfoso36.jpg", "Used unit, whole rear", "photo", 0.5),
    ("BOTTOM", "photo/yimg_i-img1200x900-17971353234923ynnqvm35.jpg", "Used unit, whole underside", "photo", 0.6),
    (
        "FCLOSE",
        "photo/yimg_i-img1200x486-17967179641788a2fik736.jpg",
        "Used unit, right half of the front, close, with the ends of the fader caps",
        "photo",
        0.4,
    ),
    ("TOPA", "photo/yimg_i-img1200x900-179671780816364ajc5035.jpg", "Used unit from above", "photo", 0.4),
    ("TOPB", "photo/yimg_i-img1200x900-17971359190621qdsfzg34.jpg", "Used unit from above and in front", "photo", 0.4),
    ("TOPC", "photo/ebayimg_s-l1600_b7b356.jpg", "Used unit from above", "photo", 0.4),
    (
        "AF2",
        "photo/audiofanzine_native-instruments-traktor-kontrol-s2-7017398.jpg",
        "Used unit, right half from above, lights off",
        "photo",
        0.4,
    ),
    ("LIT", "photo/reverb_m0eqpeol7fjyda3jjixy.jpg", "Used unit with its keys lit", "photo", 0.8),
    (
        "LAUNCH1",
        "photo/pcdn_NI-TRAKTOR_KONTROL_S2_Makro_01.jpg",
        "Maker's launch photo of a real unit, front right part, lights on",
        "photo",
        0.5,
    ),
    (
        "LAUNCH5",
        "photo/pcdn_NI-TRAKTOR_KONTROL_S2_Makro_05.jpg",
        "Maker's launch photo of a real unit, mixer from the front right, lights on",
        "photo",
        0.5,
    ),
    ("IFTOP", IFX("VPYE2MQ6iNJ61422"), "Teardown: whole top with knobs, caps and jog plates taken off, 4000 px", "photo", 0.2),
    ("IFTOP2", IFX("TFHKIPntkHl12yXh"), "Teardown: whole top with knobs and caps taken off, 4000 px", "photo", 0.2),
    ("IFCAP", IFX("MHJEuuOmvVbZqRAn"), "Teardown: channel fader cap in the hand, bare slot", "photo", 0.4),
    ("IFLEVER", IFX("eTHRYQfErCXMKDSD"), "Teardown: whole top, fader caps off, bare levers", "photo", 0.3),
    ("IFKNOB", IFX("vQibgDyjQRobJyqg"), "Teardown: EQ knob in the hand", "photo", 0.5),
    ("IFJOG", IFX("CnxTMHNyAUjEGNU4"), "Teardown: jog in the hand, plate, rim and lower ring from the side", "photo", 0.5),
    ("IFJOGIN", IFX("mX5iQgIRUqRYO3Ph"), "Teardown: jog plate taken off, inside of the jog", "photo", 0.5),
    ("IFBOT", IFX("2coMhkmKKyEHPHhJ"), "Teardown: whole underside, the 12 screws marked, 4000 px", "photo", 0.5),
    ("IFBOT2", IFX("VtaLZnknqAYdJ5ZS"), "Teardown: whole underside, screws out and laid beside it", "photo", 0.5),
    ("IFFOOT", IFX("g3mSjjjnxgjHuCM2"), "Teardown: underside close up, a foot with its screw, a screw well, folds", "photo", 0.4),
    ("IFLABEL", IFX("NVEmBBQTv1FZdHZS"), "Teardown: type label close up", "photo", 0.4),
    ("IFTRAY", IFX("JaWgpIwIIs4oELav"), "Teardown: bottom tray half off, its edge", "photo", 0.5),
    ("IFTRAY2", IFX("Y2x2SAvMdD2A6HoZ"), "Teardown: bottom tray being slid on", "photo", 0.5),
    ("IFIN", IFX("ZxO5FvxAMQv5NNAm"), "Teardown: inside from below, tray off", "photo", 1.0),
    ("IFREAR", IFX("rgWkalfSVGOmthP4"), "Teardown: rear wall close up, GAIN, MIC, LEVEL, switch, phono", "photo", 0.4),
):
    P.source(key, file, title=title, tag=tag, tol=tol)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/native-instruments-traktor-kontrol-s2/",
    title="Test report by bonedo: width 43.8 cm, depth 29.2 cm, height 4.4 cm, 2.7 kg",
    kind="page",
)
P.source(
    "JUNO",
    url="https://www.juno.co.uk/junodaily/2011/10/03/native-instruments-traktor-kontrol-s2-review",
    title="Test report by Juno Daily, 3 October 2011: 43.8 x 29.2 x 4.4 cm, 2.7 kg",
    kind="page",
)
P.source(
    "DJTT",
    url="https://djtechtools.com/2011/10/18/review-native-instruments-traktor-kontrol-s2",
    title="Test report by DJ TechTools, 18 October 2011: 43.8 x 29.2 x 4.4 cm, 2.7 kg",
    kind="page",
)

# ---- 2. body --------------------------------------------------------------------------------------------------------------------------
W = tp(438, "BONEDO", "43.8 cm in three test reports")
D = drw(
    289.9,
    "M17",
    "outline of the top at the scale of the 438 mm; the test reports say 292 mm, which counts the headphone nut",
    0.4,
)
FOOT = drw(2.5, "M72+M75+LEFT", "lowest ridge of the underside above the desk", 1.0)
ZD = drw(
    46.62,
    "M72+M75+COVER",
    "deck face above the desk: feet 2.5 mm below the case, case 44.1 mm; one sharp rear photo would put it 1.2 to 1.9 mm higher, a second photo 0.2 to 0.7 mm lower",
    1.0,
)
zd = float(ZD)
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S2 (first version, 2011)",
    maker="Native Instruments GmbH",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2011, "JUNO", "test of October 2011"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
BODY, TOPC, GLOSS, FIELD = "#19191b", "#2a292c", "#09090b", "#2b3240"
P.body(
    W,
    D,
    ZD,
    FOOT,
    corner_r=est(0.6, "corners look sharp from above on every picture", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=tp(292, "BONEDO", "three test reports"),
        height_mm=tp(44, "BONEDO", "three test reports; this is the case without feet and knobs"),
        weight_kg=tp(2.7, "BONEDO", "three test reports"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=FOOT,
        deck_plate_above_desk_mm=ZD,
        overall_height_mm=ZD + photo(20.56, "COVER+HERO", "white rib of the knobs above the deck", 0.3),
    ),
    feet=dict(count=4, shape="square", centres_mm=[[43.6, 36.4], [394.4, 36.4], [43.6, 253.6], [394.4, 253.6]]),
    engine=dict(
        body_color=BODY,
        face_color=BODY,
        top_color=TOPC,
        legend_color="#b9bcc1",
        legend_dim_color="#414754",
        top_roughness=0.36,
        top_metalness=0.35,
        modules=[
            dict(id="deck_left", x=[0, 152.5], color=TOPC),
            dict(id="mixer", x=[152.5, 285.4], color=GLOSS),
            dict(id="deck_right", x=[285.4, 438], color=TOPC),
        ],
    ),
    seams=[
        dict(x=drw(152.5, "M17", "gap between deck plate and mixer", 0.2)),
        dict(x=drw(285.4, "M17", "gap between mixer and deck plate", 0.2)),
        dict(y=drw(12.65, "M17", "gap behind the three plates", 0.2)),
        dict(y=drw(279.3, "M17", "gap in front of the three plates", 0.3)),
    ],
)
P.specs = dict(
    power="9 to 20 V DC, or the USB bus with dimmed lights",
    weight_kg=tp(2.7, "BONEDO"),
    audio="24 bit, 96 kHz, 2 in, 4 out",
    jog="touch sensitive plate",
)
P.check("height of the case without feet", ZD - FOOT, 44, "BONEDO", 0.5)
P.check("depth with the headphone nut in front of the wall (1.7 mm)", float(D) + 1.7, 292, "BONEDO", 0.5)
P.check(
    "width to depth of the maker's artwork against the published sizes",
    drw(1.5109, "M17", "outline of the top in pixels", 0.004),
    438 / 292,
    "BONEDO",
    1.0,
)

# ---- 3. knobs, caps, keys, jog wheel ----------------------------------------------------------------------------------------------------
BLACK, KEY, INK, KEYB = "#19191a", "#d9dee4", "#26262a", "#1b1b1d"
WHITE, LEG, ORANGE, DIM, BAR = "#c3c9d0", "#b9bcc1", "#cf4a2a", "#414754", "#4a5164"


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


# the pot knob, the GAIN and the loop encoder are the same parts as on the S4 MK2 (outlines in its manual); proved here on B027 and B029: body, shoulder and top fall within 0.3 mm
KN = [
    [6.6, 0.4],
    [7.3, 0.4],
    [7.45, 0.9],
    [7.4, 2.6],
    [7.25, 3.4],
    [6.75, 4.2],
    [6.2, 5.0],
    [5.92, 5.7],
    [5.84, 6.8],
    [5.77, 10.3],
    [5.63, 13.8],
    [5.53, 17.3],
    [5.42, 19.2],
    [5.3, 19.6],
    [4.95, 20.1],
    [4.25, 20.56],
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
]  # the rib over the edge, seen from the side
for id, name, rib, src2, note in (
    ("knob_small", "Potentiometer knob (EQ, effects, MAIN LEVEL)", "#f2f2f2", "B020", "white"),
    ("knob_samples", "SAMPLES knob", "#d8532c", "B020", "orange"),
):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(14.9, "B027+M17", "skirt", 0.3),
            h=photo(20.56, "COVER+B029", "top face above its panel", 0.3),
            top_dia=photo(8.5, "COVER+B027", "flat top", 0.3),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
        dims=dict(
            body_dia_bottom=photo(11.8, "B027", "at 5.7 mm", 0.3),
            body_dia_top=photo(10.6, "B027+COVER", "shoulder at 19.6 mm", 0.3),
            gap_under_skirt=photo(0.4, "B035", "skirt underside above the panel", 0.3),
            pointer_top=photo(21.1, "B035", "top of the rib", 0.3),
            pointer_w=photo(1.0, "B020", "rib", 0.15),
            flute_count=photo(12, "B035", "grooves", 0),
            ring_print_outer_dia=drw(18.0, "AFX+M17", "printed ring round the knob", 0.1),
        ),
        profile=dict(
            kind=f"turned, 12 grooves, {note} rib",
            c="photo",
            src="B027+B029+COVER",
            tol=0.3,
            base="the panel it stands on",
            solids=[dict(rz=KN)]
            + flutes(12, 5.95, 5.9, 5.42, 19.6, 1.9, 0.4, 15)
            + [dict(pts=RIB, d=1.0, turn=270, colour=rib), dict(cyl=[7.0, 1.2], at=[0, 0, 0], colour="#0c0c0d")],
        ),
        material="plastic with a soft-touch feel",
        colour=BLACK,
        finish=f"satin black, {note} pointer",
        detail=[
            "12 shallow round grooves from 5.9 mm up to the top edge.",
            f"The {note} rib runs from the middle of the top over the edge and down the side to the skirt.",
            "The skirt stands 0.4 mm above the panel and mirrors in the gloss mixer plate.",
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=drw(300, "AFX", "ends of the printed ring", 6),
            detent="middle position, on every knob whose ring has a small notch at the rear",
        ),
        mount="push fit on a black plastic shaft with a slit",
        refs=[
            ("B035", "knobs at a low angle"),
            ("B029", "side outline on the effect strip"),
            (src2, "from straight above"),
            ("IFKNOB", "knob in the hand, bare shafts"),
            ("COVER", "heights"),
        ],
        build=["Revolve the outline.", "Cut 12 round grooves 30 degrees apart.", f"Add the {note} rib that bends over the edge."],
        unknown=["shaft bore"],
        same_as=None if id == "knob_small" else "knob_small (orange rib)",
    )
GAIN = [
    [6.6, 1.7],
    [7.35, 1.7],
    [7.5, 2.2],
    [7.45, 3.6],
    [7.2, 4.2],
    [6.5, 5.0],
    [6.0, 5.7],
    [5.88, 6.4],
    [5.6, 14.6],
    [5.3, 15.2],
    [4.7, 15.6],
    [4.3, 15.6],
    [3.6, 15.35],
    [2.6, 15.15],
    [0.0, 15.1],
]
P.part(
    "encoder_gain",
    "GAIN encoder knob",
    "encoder",
    dict(
        dia=photo(15.0, "B027+M17", "skirt", 0.3),
        h=photo(15.6, "B027+COVER", "top above the mixer plate", 0.6),
        ring_dia=drw(17.9, "AMIX", "printed ring", 0.15),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color=BLACK, ribs=12),
    dims=dict(
        gap_under_skirt=photo(1.7, "B035", "skirt underside above the plate, the bright shaft shows", 0.5),
        body_dia_bottom=photo(11.7, "B027", "at 6 mm", 0.3),
        body_dia_top=photo(11.0, "B027", "at 15 mm", 0.3),
        flute_count=photo(12, "B020", "counted", 0),
        dish_dia=photo(8.8, "B027", "raised rim of the dished top", 0.4),
        dish_depth=est(0.5, "shallow bowl on the close-up", 0.3),
    ),
    profile=dict(
        kind="turned, 12 grooves, dished top",
        c="photo",
        src="B027+B020",
        tol=0.4,
        base="the panel it stands on",
        solids=[dict(rz=GAIN)]
        + flutes(12, 5.92, 6.2, 5.5, 14.9, 1.9, 0.4, 15)
        + [dict(cyl=[6.0, 2.4], colour="#b9bcbf", metal=True)],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, no pointer",
    detail=["Endless turning in steps, with a push."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    mount="push fit on a bright metal shaft",
    refs=[
        ("B020", "both GAIN knobs from straight above"),
        ("B027", "outline over the rear edge"),
        ("B036", "GAIN knob and its ring at a low angle"),
        ("COVER", "height"),
    ],
    build=["Revolve the outline.", "Cut 12 round grooves.", "Shallow bowl in the top."],
    unknown=["detents per turn"],
)
ENC = [
    [8.2, 2.15],
    [9.2, 2.15],
    [9.44, 2.5],
    [9.4, 3.9],
    [9.15, 4.5],
    [8.35, 5.6],
    [7.95, 6.3],
    [7.83, 6.7],
    [7.5, 15.2],
    [7.1, 15.65],
    [6.42, 15.95],
    [6.1, 15.9],
    [4.9, 15.55],
    [3.6, 15.35],
    [0.0, 15.35],
]
P.part(
    "encoder_loop",
    "Large encoder knob (MOVE, SIZE, BROWSE)",
    "encoder",
    dict(
        dia=photo(18.9, "B031+COVER", "skirt", 0.2),
        h=drw(15.6, "M75", "top above the deck in the front elevation; photos give 15.0 to 15.9", 0.5),
        ring_dia=drw(22.05, "M17+ADECK", "printed ring, outer edge; 21.9 round BROWSE", 0.15),
    ),
    look=dict(type="encoder", style="large encoder_large fluted", cap_color=BLACK, body_color=BLACK, ribs=16),
    dims=dict(
        gap_under_skirt=photo(2.15, "B031", "skirt underside above the panel", 0.4),
        skirt_top=photo(3.9, "B031", "upper edge of the straight skirt", 0.4),
        body_dia_bottom=photo(15.6, "B031", "at 6.5 mm", 0.3),
        body_dia_top=photo(14.9, "B031", "at 15.2 mm", 0.3),
        shaft_dia=photo(6.0, "B031", "bright shaft under the skirt", 0.3),
        flute_count=drw(16, "ABRO+M17", "grooves, counted by their rhythm round the knob", 0),
        dish_dia=photo(12.4, "B016", "edge of the dished top", 0.4),
        dish_depth=est(0.6, "shallow bowl on the close-ups", 0.3),
    ),
    profile=dict(
        kind="turned, 16 grooves, dished top",
        c="photo",
        src="B031+M75",
        tol=0.35,
        base="the panel it stands on",
        solids=[dict(rz=ENC)]
        + flutes(16, 7.83, 6.9, 7.5, 15.4, 2.0, 0.4, 0)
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
    mount="push fit on a bright metal shaft",
    refs=[
        ("B016", "both loop encoders from above"),
        ("B038", "loop encoder from the side"),
        ("B031", "side outline over the front edge"),
        ("M75", "side view"),
        ("B020", "BROWSE close up"),
    ],
    build=["Revolve the outline.", "Cut 16 round grooves 22.5 degrees apart.", "Shallow bowl in the top."],
    unknown=["detents per turn"],
)
# ---- caps ---------------------------------------------------------------------------------------------------------------------------------------
CAP_X = [[-10.0, 1.3], [-9.45, 14.6], [-9.35, 14.9], [9.35, 14.9], [9.45, 14.6], [10.0, 1.3]]  # seen along the short side
CAP_Y = [
    [-5.55, 1.3],
    [-4.3, 12.9],
    [-4.05, 13.9],
    [-3.5, 14.6],
    [-2.9, 14.9],
    [2.9, 14.9],
    [3.5, 14.6],
    [4.05, 13.9],
    [4.3, 12.9],
    [5.55, 1.3],
]  # seen from the end
grown = lambda L, g: [[round(x + (g if x > 0 else -g), 2), round(z + (g if z > 5 else 0), 2)] for x, z in L]
CAPS = dict(
    kind="block with leaning sides, round long top edges and a white line across the top and down both ends",
    c="photo",
    src="B018+B010+FCLOSE",
    tol=0.3,
    base="the plate the fader sits in",
    solids=[
        dict(pts=CAP_X, d=20, within=dict(pts=CAP_Y, d=40, turn=90)),
        dict(pts=grown(CAP_X, 0.05), d=1.16, colour="#e9edf2"),
        dict(box=[5.0, 1.2, 1.6], at=[0, 0, 0], colour="#0c0c0d"),
    ],
)
for id, name, typ in (("fader_cap", "Channel fader cap", "channel_fader"), ("cross_cap", "Crossfader cap", "crossfader")):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(20.0, "B018+B010", "long side at the foot", 0.2),
                d=photo(11.1, "B018+FCLOSE", "short side at the foot", 0.3),
                h=drw(14.9, "M75", "top above the plate in the front elevation; B018 gives the same", 0.3),
                color="#111113",
                line=True,
                line_color="#e9edf2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            top_w=photo(18.85, "B018", "long side at the top", 0.2),
            top_d=photo(8.4, "B018", "short side at the top, where the rounding begins", 0.3),
            top_flat_d=photo(5.8, "FCLOSE", "flat part of the top", 0.5),
            edge_r=photo(1.5, "FCLOSE+IFCAP", "round long top edges; the short ones are sharp", 0.4),
            foot_above_plate=photo(1.3, "B018", "gap under the cap", 0.3),
            line_w=photo(1.16, "B018", "white line", 0.1),
        ),
        profile=CAPS,
        material="ABS",
        colour="#111113",
        finish="glossy black, white line",
        detail=[
            "Same cap for both channel faders and, turned a quarter, for the crossfader.",
            "The white line runs along the middle of the top and down both short ends to the foot.",
        ],
        motion=dict(
            kind="slide",
            axis="y" if typ == "channel_fader" else "x",
            travel_mm=(
                drw(45.0, "M17", "first to last line of the scale", 0.3)
                if typ == "channel_fader"
                else drw(42.0, "M17", "first to last line of the scale", 0.4)
            ),
        ),
        mount="push fit on the flat metal lever of the fader",
        refs=[
            ("B018", "all three caps from above"),
            ("IFCAP", "cap in the hand"),
            ("FCLOSE", "caps seen from the front"),
            ("M75", "height"),
            ("B038", "cap from the side"),
        ],
        build=[
            "Loft from the foot to the top outline.",
            "Round the two long top edges 1.5 mm, leave the short ones sharp.",
            "White line 1.16 mm wide over the top and down both ends.",
        ],
        unknown=["socket under the cap"],
        same_as=None if id == "fader_cap" else "fader_cap (turned a quarter)",
    )
TEMPO = [
    [-8.0, 1.1],
    [-8.0, 2.6],
    [-7.0, 3.5],
    [-5.75, 4.4],
    [-4.8, 6.1],
    [-4.28, 8.4],
    [-4.0, 10.9],
    [-3.75, 13.6],
    [-3.55, 14.7],
    [3.55, 14.7],
    [3.75, 13.6],
    [4.0, 10.9],
    [4.28, 8.4],
    [4.8, 6.1],
    [5.75, 4.4],
    [7.0, 3.5],
    [8.0, 2.6],
    [8.0, 1.1],
]
P.part(
    "tempo_cap",
    "TEMPO fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.0, "B016+M17", "across", 0.4),
            d=photo(16.0, "B011+LEFT", "along the slot", 0.4),
            h=photo(14.7, "B011+M75", "top of the ridge above the deck plate", 0.4),
            color="#141415",
            line=True,
            line_color="#e9edf2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        foot_above_plate=photo(1.1, "B011", "gap under the cap", 0.4),
        ridge_d=photo(7.1, "B011", "flat ridge", 0.3),
        line_w=photo(1.28, "B011", "white line", 0.15),
    ),
    profile=dict(
        kind="saddle: hollow front and rear faces, flared feet",
        c="photo",
        src="B011+LEFT",
        tol=0.4,
        base="the deck plate",
        solids=[
            dict(pts=TEMPO, d=17.0, turn=90, round=0.3),
            dict(box=[17.06, 1.28, 0.3], at=[0, 0, 14.43], colour="#e9edf2"),
            dict(box=[0.06, 1.28, 13.0], at=[-8.5, 0, 1.4], colour="#e9edf2"),
            dict(box=[0.06, 1.28, 13.0], at=[8.5, 0, 1.4], colour="#e9edf2"),
            dict(box=[8.0, 1.1, 1.3], colour="#0c0c0d"),
        ],
    ),
    material="ABS",
    colour="#141415",
    finish="satin black, glossy on the hollow faces, white line across the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=drw(56.6, "M17", "first to last line of the scale", 0.3)),
    mount="push fit on the flat metal lever of the fader",
    refs=[
        ("B016", "from straight above"),
        ("B011", "side outline"),
        ("LEFT", "side outline on a used unit"),
        ("M75", "height"),
        ("AF2", "cap at the right deck"),
    ],
    build=["Extrude the saddle outline 17 mm.", "White line 1.28 mm wide over the ridge and down both ends."],
    unknown=["socket under the cap"],
)
# ---- keys -----------------------------------------------------------------------------------------------------------------------------------------
KH = photo(2.15, "COVER+B011", "top of the key above the deck plate", 0.15)
KI = [[0, 0], [0, 1.65], [0.12, 1.95], [0.4, 2.15]]  # side of every black key: [how far the side moves in, height]


def key(id, name, w, d, ow, od, src, refs, colour, finish, light, detail, corner=0.9, h=KH, inset=KI, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=w, d=d, h=h, corner_r=photo(corner, "B016" if colour == KEYB else "B018", "corner of the key seen from above", 0.3)
        ),
        look=dict(type="button", style="rect" + (" lit_full" if colour == KEY else " bar"), cap_color=colour),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=drw(1.1, src, "corner of the opening", 0.3),
            top_edge_r=photo(0.4, "B038", "small round top edge", 0.2),
        ),
        profile=dict(kind="slab with a small round top edge", c="photo", src="B016+B038", tol=0.2, base="its plate", inset=inset),
        material="plastic with a soft-touch top" if colour == KEYB else "translucent plastic with a printed top",
        colour=colour,
        finish=finish,
        light=light,
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        refs=refs,
        build=[
            "Rounded slab with a small round top edge.",
            "Print the word on top.",
            "A flat window for the light bar, flush in the top." if colour == KEYB else "Emission through the whole body.",
        ],
        unknown=["how deep the key goes under the plate"],
        **kw,
    )


BARL = "a bar 14.6 x 1.45 mm flush in the top near the player's edge lights up; the word itself stays white"
key(
    "key_transport",
    "Large key (1 to 4, SHIFT, SYNC, CUE, PLAY)",
    drw(18.07, "ACUE", "key", 0.1),
    drw(14.89, "ACUE", "key", 0.1),
    drw(19.03, "ACUE", "opening", 0.1),
    drw(16.06, "ACUE", "opening", 0.1),
    "ACUE",
    [
        ("ACUE", "plan"),
        ("B016", "from straight above"),
        ("B038", "sides of the keys at a low angle"),
        ("AF2", "right deck, lights off"),
    ],
    KEYB,
    "satin black",
    dict(colour="green, blue or yellow: see the places", where=BARL, off="slate grey bar"),
    ["White word in the middle, light bar below it."],
)
key(
    "key_loop",
    "Loop key (IN, OUT)",
    drw(18.01, "ACUE", "key", 0.1),
    drw(10.03, "ACUE", "key", 0.1),
    drw(18.96, "ACUE", "opening", 0.1),
    drw(11.06, "ACUE", "opening", 0.1),
    "ACUE",
    [("ACUE", "plan"), ("B016", "from straight above"), ("B038", "sides of the keys at a low angle")],
    KEYB,
    "satin black",
    dict(colour="green", where=BARL, off="slate grey bar"),
    ["White word, light bar below it."],
)
CH_ = photo(2.1, "B018+B036", "top of the key above the mixer plate", 0.4)
key(
    "key_cue",
    "Headphone CUE key",
    drw(18.55, "AMIX", "key", 0.15),
    drw(10.49, "AMIX", "key", 0.15),
    photo(19.2, "B018", "opening", 0.3),
    photo(11.15, "B018", "opening", 0.3),
    "AMIX",
    [("AMIX", "plan"), ("B036", "key at a low angle"), ("AF2", "key switched off"), ("B018", "from above")],
    KEY,
    "silky matt, milky",
    dict(colour="#ffa040", where="the whole key", off="milky white"),
    ["Unlit it is milky white with a dark printed word; lit, the whole key glows orange and the word stays dark."],
    h=CH_,
    inset=[[0, 0], [0, 1.5], [0.15, 1.9], [0.45, 2.1]],
)
RH = photo(
    1.3,
    "B027+M75+B029",
    "top of the face above the plate; 1.06 on B027, 1.1 in the front elevation, 1.6 on the cover render",
    0.4,
)
rr, rf, rt = 4.12, 3.45, float(RH)
P.part(
    "key_round",
    "Round key (effects, FX assign, samples, LOAD, RESET)",
    "button",
    dict(dia=photo(8.24, "B014+B020", "black collar", 0.15), h=RH),
    look=dict(type="button", style="round_icon", light="#ffa040", hole_dia=9.5, cap_color=KEY),
    dims=dict(
        opening_dia=drw(9.5, "M17+AFX", "hole in the plate, a dark gap shows round the collar", 0.15),
        face_dia=photo(6.9, "B014+B016+B020", "milky face, 13 keys measured", 0.3),
        collar_h=photo(rt - 0.25, "B038", "black collar", 0.4),
        shoulder_r=photo(0.5, "B036", "round shoulder of the collar", 0.3),
    ),
    profile=dict(
        kind="black collar with a milky face",
        c="photo",
        src="B014+B016+B020",
        tol=0.3,
        base="its plate",
        solids=[
            dict(
                rz=[
                    [rr, -1.5],
                    [rr, rt - 0.75],
                    [rr - 0.2, rt - 0.4],
                    [rr - 0.5, rt - 0.25],
                    [rf, rt - 0.25],
                    [rf, -1.5],
                    [rr, -1.5],
                ]
            ),
            dict(rz=[[rf, -1.5], [rf, rt - 0.15], [rf - 0.35, rt], [0, rt + 0.03]], colour=KEY),
        ],
    ),
    material="black plastic collar, milky translucent face",
    colour="#151516",
    finish="collar satin, face silky matt",
    light=dict(colour="orange", where="only the face", off="milky white"),
    detail=[
        "The first key of each effect unit carries the dark power sign, the FX assign keys dark figures 1 and 2, the sample and LOAD keys dark letters A and B; the others are blank."
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "key over a tact switch", 0.3)),
    refs=[
        ("B014", "four effect keys from straight above"),
        ("B020", "FX assign and sample keys from straight above"),
        ("B016", "RESET key close up"),
        ("B036", "effect and mixer keys at a low angle"),
        ("AFX", "plan"),
    ],
    build=["Black collar with a small round shoulder.", "Milky face let into it, nearly flat.", "Only the face glows."],
    unknown=["how deep it goes under the plate"],
)
# ---- jog wheel ------------------------------------------------------------------------------------------------------------------------------------
JX, JY = {"left": drw(76.1, "M17+ADECK", "centre", 0.1), "right": drw(361.9, "M17", "centre", 0.15)}, drw(
    120.5, "M17+ADECK", "centre", 0.1
)
RINGO = [[60.9, 0], [62.94, 0], [62.9, 0.6], [62.5, 1.3], [61.9, 1.75], [61.3, 1.9], [60.9, 1.75], [60.9, 0]]
P.part(
    "jog_ring",
    "Jog wheel, black ring on the deck plate",
    "ring",
    dict(dia=drw(125.88, "ADECK+M17", "outer edge", 0.15), h=photo(1.9, "B036", "ring above the deck plate", 0.6)),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(121.8, "B023", "inner edge, a dark gap follows", 0.6),
        opening_dia=est(124.5, "hole in the plate, hidden under the ring", 1.5),
    ),
    profile=dict(kind="ring with a round outer shoulder", c="photo", src="B036+B023", tol=0.5, base="deck plate", rz=RINGO),
    material="plastic",
    colour="#1b1b1c",
    finish="fine matt texture, black",
    refs=[
        ("B036", "ring at a low angle"),
        ("B023", "ring from straight above"),
        ("M78", "plan"),
        ("IF1", "ring of the cover from inside") if "IF1" in P.src else ("IFTOP", "ring with the plate taken off"),
    ],
    build=["Revolve the low ring with its round outer shoulder."],
)
RIM = [[0, 2.7], [59.4, 2.7], [59.9, 3.0], [59.9, 3.5], [47.75, 17.3], [47.3, 17.75], [46.95, 17.6], [46.9, 15.9], [0, 15.9]]
P.part(
    "jog_rim",
    "Jog wheel, rubber rim",
    "jog",
    dict(
        dia=photo(119.8, "COVER+B023", "widest edge", 0.4),
        top_dia=photo(94.6, "COVER+B023", "upper edge round the plate", 0.4),
        h=drw(17.7, "M75+COVER", "upper edge above the deck plate", 0.3),
    ),
    look=dict(
        type="jog_wheel", style="scalloped rubber", top_finish="black", top_color="#161617", rim_color="#1c1c1d", scallops=20
    ),
    dims=dict(
        field_count=photo(20, "B023", "finger fields, counted on the unrolled rim", 0),
        gap_to_ring=photo(1.0, "B023", "dark gap between ring and rim", 0.3),
    ),
    profile=dict(kind="cone with finger fields", c="photo", src="COVER+B036+B023", tol=0.4, base="deck plate", rz=RIM),
    material="rubber",
    colour="#1c1c1d",
    finish="matt black",
    refs=[("B036", "rim at a low angle"), ("B023", "rim from straight above"), ("IFJOG", "jog in the hand"), ("M78", "plan")],
    build=["Revolve the outline.", "20 sunk finger fields round the slope, each with upright ribs."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
P.part(
    "jog_plate",
    "Jog wheel, black grooved plate",
    "jog",
    dict(
        dia=photo(93.3, "COVER+B023", "edge of the plate", 0.3),
        h=photo(1.25, "COVER", "from the floor of the rim to the top", 0.5),
    ),
    look=dict(type="jog_plate"),
    dims=dict(
        label_dia=drw(43.3, "M17+ADECK", "smooth middle field", 0.2),
        groove_pitch=photo(0.62, "B023", "fine rings like on a record", 0.15),
    ),
    profile=dict(
        kind="flat disc with fine rings",
        c="photo",
        src="B023+B036",
        tol=0.3,
        base="15.9 mm above the deck plate",
        rz=[[0, 0], [46.65, 0], [46.65, 1.0], [46.4, 1.25], [0, 1.25]],
    ),
    material="plastic",
    colour="#161617",
    finish="high gloss black; fine turned rings from the edge to the smooth middle field, like on a record",
    detail=[
        "Touch sensitive: the plate moves a very small way down when it is pressed.",
        "The white sign in the middle is the maker's TRAKTOR logo: a blank zone of 36 mm.",
        "On the other side six clips hold it in the rim.",
    ],
    refs=[
        ("B023", "plate from straight above"),
        ("B036", "plate at a low angle"),
        ("IFJOGIN", "plate taken off, its clips"),
        ("M78", "plan"),
    ],
    build=[
        "Flat disc with a small bevel.",
        "Fine circular rings 0.6 mm apart from the edge to r 21.6.",
        "Smooth gloss field in the middle.",
    ],
    motion=dict(
        kind="rotate and press", axis="z", range_deg=None, travel_mm=est(0.3, "the manual calls the movement very tiny", 0.3)
    ),
)
# ---- lights ---------------------------------------------------------------------------------------------------------------------------------------
P.part(
    "led_icon",
    "Warning sign light (alert, USB, microphone)",
    "led",
    dict(
        w=drw(4.6, "M17+AMIX", "sign, 3.8 to 5.2 wide", 0.6),
        d=drw(4.2, "M17+AMIX", "sign", 0.2),
        h=est(0.03, "clear sign in the printed plate, flush", 0.1),
    ),
    look=dict(type="led", light="#e4ecf0"),
    light=dict(colour="white, the alert sign red", where="the sign", off="pale grey sign"),
    material="clear sign in the printed acrylic plate",
    colour="#b9c0c8",
    finish="gloss, flush with the plate",
    refs=[("M104", "plan"), ("B020", "place"), ("AF2", "signs switched off"), ("TOPC", "USB sign lit")],
    build=["Emissive sign flush with the mixer plate."],
    unknown=["colour of the alert sign when lit"],
)
P.part(
    "meter_channel",
    "Level meter, 5 lights",
    "led",
    dict(
        w=drw(1.33, "M17+AMIX", "one bar", 0.1),
        d=drw(33.18, "M17+AMIX", "whole row", 0.2),
        h=est(0.03, "lit windows in the gloss plate, flush", 0.1),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        led_d=drw(5.02, "M17+AMIX", "one bar", 0.1),
        led_pitch=drw(7.04, "M17+AMIX", "from bar to bar", 0.05),
        leds_below_window_top=est(-0.02, "seen through the plate, flush", 0.1),
    ),
    light=dict(colour="blue, the rear one orange (clipping)", count=5, off="pale grey bars"),
    material="clear windows in the printed acrylic plate",
    colour="#7c8690",
    finish="gloss, flush with the plate",
    refs=[("M70", "meter lit"), ("AMIX", "plan"), ("AF2", "meter switched off"), ("B018", "close up")],
    build=["5 emissive bars 7.04 mm apart, flush with the mixer plate."],
)

# ---- 4. case pieces: upper shell, bottom tray, three let-in plates ----------------------------------------------------------------------------
CX, CY = float(W) / 2, float(D) / 2
SPL = drw(
    10.9, "M72+M75+LEFT", "joint between the upper shell and the tray above the desk (10.8 at the rear, 11.0 at the front)", 0.3
)
sp = float(SPL)
yz = lambda L: [[round(y - CY, 2), round(z, 2)] for y, z in L]
bend = lambda cy, cz, a, b, a0, a1, n=7: [
    (cy + a * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + b * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
WALL_R, WALL_F, ROOF = (
    photo(2.7, "LEFT+IFTRAY2", "rear wall, seen at its end", 0.4),
    photo(2.5, "LEFT+RIGHT", "front wall, seen at its end", 0.4),
    photo(3.5, "LEFT+RIGHT", "from the deck face to the lower edge of the top at the end", 0.5),
)
wr, wf, zi = float(WALL_R), 289.9 - float(WALL_F), zd - float(ROOF)
SHELL = yz(  # seen from the end: a cap with a front and a rear wall, open at both ends and below
    [(0, sp + 0.35), (0, 42.45), (0.3, 42.45), (0.3, 43.0), (0, 43.0), (0, 43.7)]
    + bend(4.2, 43.72, 4.2, 2.9, 180, 90)
    + bend(285.7, 44.12, 4.2, 2.5, 90, 0)
    + [
        (289.9, 43.4),
        (289.6, 43.4),
        (289.6, 42.4),
        (289.9, 42.4),
        (289.9, sp + 0.35),
        (289.6, sp + 0.12),
        (wf, sp + 0.12),
        (wf, zi - 1.0),
        (wf - 1.0, zi),
        (wr + 1.0, zi),
        (wr, zi - 1.0),
        (wr, sp + 0.12),
        (0.3, sp + 0.12),
    ]
)
SUNK = photo(
    5.3, "LEFT+RIGHT", "from the outer edge to the end wall: 5.9 near the top, 4.8 near the bottom, so it leans 2.7 degrees", 0.7
)
TP = photo(
    2.73,
    "B020+TOPA+IFTOP",
    "the words of the mixer look 1.15 mm deeper than the surface: clear acrylic of 2.7 mm printed from below",
    0.3,
)
TD = photo(1.0, "LEFT+RIGHT+B038", "edge of the deck plate at the end of the unit", 0.3)
PLATES = {  # x0, x1, y0, y1, thickness
    "plate_deck_left": (0.0, 152.3, 12.8, 279.1, TD),
    "plate_mixer": (152.75, 285.15, 12.8, 279.1, TP),
    "plate_deck_right": (285.6, 438.0, 12.8, 279.1, TD),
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
# places on the walls: x from the left as seen from above, z above the desk
RCA_X, RCA_Z = {"rca_2": 159.85, "rca_1": 144.92}, 23.15
JACK_X, JACK_Z = {"main_2": 121.84, "main_1": 103.66, "mic": 234.46}, {"main_2": 21.66, "main_1": 21.66, "mic": 21.74}
RKN = {"level": (203.64, 21.64), "gain": (257.12, 21.68)}
SW, LOCK, USB, DC, PWR = (181.52, 22.65), (77.2, 21.7), (53.02, 20.75), (37.97, 20.54), (22.8, 20.26)
PH, CV, CM, MICK = (270.77, 23.04), (305.41, 23.1), (331.3, 23.05), (383.55, 20.5)
RW = "REARX+B026+B027+B028"
rx_ = lambda v: photo(v, RW, "flattened photos tied to the rear elevation; two real units agree within 0.05 mm", 0.15)
rz_ = lambda v: photo(v, RW, "flattened photos tied to the rear elevation", 0.25)
fx_ = lambda v: photo(v, "B031+M75", "flattened photo tied to the front elevation", 0.2)
fz_ = lambda v: photo(v, "B031+M75", "flattened photo tied to the front elevation", 0.3)
CUTS = []
for x0, x1, y0, y1, th in PLATES.values():
    a, b = (x0 - 1.0 if x0 == 0 else x0 - 0.15), (x1 + 1.0 if x1 == 438.0 else x1 + 0.15)
    CUTS.append(
        dict(
            box=[round(b - a, 2), round(y1 - y0 + 0.3, 2), 20],
            at=[round((a + b) / 2 - CX, 2), round((y0 + y1) / 2 - CY, 2), round(zd - float(th), 2)],
            cut=True,
        )
    )
for x, y0, y1 in (
    (19.45, 196.2, 258.5),
    (418.55, 196.2, 258.5),
    (179.3, 179.3, 232.3),
    (258.65, 179.3, 232.3),
):  # the fader slots go through the roof as well
    CUTS.append(dict(box=[2.7, y1 - y0 + 0.2, 20], at=[round(x - CX, 2), round((y0 + y1) / 2 - CY, 2), 38.0], cut=True))
CUTS.append(dict(box=[49.1, 2.7, 20], at=[round(219.05 - CX, 2), round(257.0 - CY, 2), 38.0], cut=True))
CUTS += (
    [hole(x, RCA_Z, 13.4, 3.0, True) for x in RCA_X.values()]
    + [hole(x, JACK_Z[k], 9.8, 6.0, True) for k, x in JACK_X.items()]
    + [hole(x, z, 14.6, 4.0, True) for x, z in RKN.values()]
)
CUTS += [
    slab(*SW, 9.25, 4.1, 3.0, True),
    slab(*LOCK, 7.4, 4.2, 6.0, True),
    slab(*USB, 12.8, 11.4, 6.0, True),
    slab(*DC, 10.06, 11.92, 6.0, True),
    hole(*PWR, 14.9, 5.0, True),
]
CUTS += [hole(*CV, 16.5, 9.0, False), hole(*CM, 16.5, 9.0, False), hole(*PH, 15.9, 1.2, False), hole(*MICK, 11.6, 6.0, False)]
P.part(
    "bottom_case",
    "Upper shell: top, front wall and rear wall in one piece",
    "chassis",
    dict(w=W, d=D, h=ZD - SPL),
    look=dict(type="chassis"),
    dims=dict(
        joint_above_desk=SPL,
        rear_wall=WALL_R,
        front_wall=WALL_F,
        roof_at_ends=ROOF,
        rear_rim_d=drw(12.5, "M17+IFTOP", "strip between the rear edge and the plates, level with them", 0.2),
        front_rim_d=drw(10.5, "M17+IFTOP", "strip in front of the plates, up to the round front edge", 0.3),
        rear_edge_r=photo(3.4, "LEFT+B029", "round upper edge at the rear: 4.2 deep, 2.9 high", 0.6),
        front_edge_r=photo(3.2, "LEFT+B038", "round upper edge at the front: 4.2 deep, 2.5 high", 0.6),
        groove_z=photo(42.72, "REARX+LEFT", "middle of the fine groove under the round rear edge, 0.55 high, 0.3 deep", 0.3),
        front_groove_z=drw(42.9, "M75", "middle of the groove under the round front edge, 1 mm high", 0.4),
        plate_bed_depth=TD,
        mixer_bed_depth=TP,
    ),
    profile=dict(
        kind="end outline pulled along the width, with the beds of the plates, the slots and the wall openings",
        c="photo",
        src="LEFT+RIGHT+M72+M75",
        tol=0.5,
        base="desk",
        solids=[dict(pts=SHELL, d=float(W), turn=90)] + CUTS,
    ),
    material="ABS",
    colour=BODY,
    finish="satin black with fine hairlines along the width on the walls, the rear strip and the front strip",
    detail=[
        "It has no side walls: at both ends one sees its cut edge as a frame round the sunk end wall of the bottom tray.",
        "A fine groove runs along the rear and the front wall just under the round upper edge.",
        "Three let-in plates fill the top, flush with the rear and the front strip; the gaps between them are about 0.3 mm.",
        "The deck plates run out to the ends, their 1 mm edge shows there.",
    ],
    refs=[
        ("LEFT", "end frame, round edges, joint"),
        ("B038", "front edge, front wall and end frame close up"),
        ("REARX", "whole rear wall"),
        ("M75", "front elevation"),
        ("IFTRAY2", "shell with the tray slid off: only a front and a rear wall"),
        ("M17", "outline from above"),
    ],
    build=[
        "Pull the end outline 438 mm along the width.",
        "Cut the beds of the three plates, the fader slots and the wall openings.",
        "Break every sharp edge 0.3 mm.",
        "Fine hairlines along the width.",
    ],
    unknown=["ribs and screw posts inside"],
)
TRAY = [
    (0.05, sp - 0.12),
    (0.8, 9.1),
    (2.4, 8.0),
    (11.0, 5.6),
    (19.3, 3.0),
    (21.0, 3.0),
    (21.15, 3.8),
    (53.45, 3.8),
    (53.6, 2.5),
    (57.4, 3.8),
    (232.8, 3.8),
    (236.6, 2.5),
    (236.75, 3.8),
    (268.85, 3.8),
    (269.0, 3.0),
    (271.2, 3.0),
    (280.0, 5.7),
    (287.8, 7.8),
    (289.2, 9.1),
    (289.85, sp - 0.12),
]
INNER = [(287.4, sp - 0.12), (279.0, 8.9), (273.5, 7.7), (272.0, 7.1), (18.0, 7.1), (16.5, 7.7), (11.0, 8.9), (2.7, sp - 0.12)]
ENDW = [
    (2.8, 10.6),
    (11.0, 8.7),
    (16.5, 7.5),
    (18.0, 6.9),
    (272.0, 6.9),
    (273.5, 7.5),
    (279.0, 8.7),
    (287.3, 10.6),
    (287.3, zi - 1.1),
    (286.3, zi - 0.1),
    (3.8, zi - 0.1),
    (2.8, zi - 1.1),
]
ET = est(2.5, "wall as thick as the front wall of the shell", 0.8)
SCREWS = [
    (11.0, 14.4),
    (134.0, 13.5),
    (272.0, 17.0),
    (427.8, 14.6),
    (11.0, 159.1),
    (427.5, 159.2),
    (144.1, 137.0),
    (294.2, 137.0),
    (9.8, 274.9),
    (174.0, 271.6),
    (429.4, 275.5),
    (271.5, 255.0),
]
FEET = [(43.6, 36.4), (394.4, 36.4), (43.6, 253.6), (394.4, 253.6)]
WELL = est(9.0, "deep screw wells, their floor is dark on every picture", 4)
FLOOR = [q for q in TRAY if q[1] < 9.5]


def low(y):
    """height of the underside above the desk at y"""
    for (y0, z0), (y1, z1) in zip(FLOOR[:-1], FLOOR[1:]):
        if y0 <= y <= y1:
            return z0 + (z1 - z0) * (y - y0) / max(y1 - y0, 1e-6)
    return FLOOR[0][1]


endw = lambda s: dict(pts=yz(ENDW), d=float(ET), turn=90, at=[round(s * (CX - float(SUNK) - float(ET) / 2), 2), 0, 0])
P.part(
    "bottom_tray",
    "Bottom tray with both end walls",
    "chassis",
    dict(w=W, d=D, h=SPL - FOOT),
    look=dict(type="chassis"),
    dims=dict(
        plane_above_desk=ZD - photo(42.8, "LEFT+BOTTOM", "flat underside below the deck face", 0.4),
        end_wall_sunk=SUNK,
        end_wall_thickness=ET,
        end_wall_h=photo(36.1, "LEFT+RIGHT", "visible height of the sunk end wall in its frame", 0.6),
        end_wall_d=photo(284.7, "LEFT+RIGHT", "visible length of the sunk end wall", 0.6),
        floor=photo(3.2, "LEFT+RIGHT", "tray floor, seen at its end", 0.6),
        fold_h=photo(1.3, "LEFT+IFFOOT", "two raised folds across the whole width at y 53.6 and 236.6", 0.3),
        screw_well_dia=photo(7.6, "BOTTOM+IFBOT", "12 round wells", 0.6),
        screw_well_depth=WELL,
        edge_bevel_deg=photo(15, "LEFT+RIGHT", "the underside rises to the front and the rear edge", 3),
    ),
    profile=dict(
        kind="end outline pulled along the width, two sunk end walls, screw wells",
        c="photo",
        src="LEFT+RIGHT+BOTTOM",
        tol=0.5,
        base="desk",
        solids=[dict(pts=yz(TRAY + INNER), d=float(W), turn=90), endw(-1), endw(1)]
        + [dict(cyl=[10.6, 10.5], at=[round(x - CX, 2), round(y - CY, 2), round(low(y) + 0.8, 2)]) for x, y in SCREWS]
        + [
            dict(cyl=[7.6, 20], at=[round(x - CX, 2), round(y - CY, 2), round(low(y) + 9.0 - 20, 2)], cut=True) for x, y in SCREWS
        ],
    ),
    material="ABS",
    colour="#1a1a1c",
    finish="fine matt texture",
    detail=[
        "The tray slides between the front and the rear wall of the shell and carries both end walls; these stand 5.3 mm behind the edge, so each end looks like a shallow frame.",
        "Seen from the end the underside rises before the front and the rear edge like the bottom of a boat.",
        "Two raised folds run across the whole width at y 53.6 and 236.6, two low steps at y 21 and 269: the bands between them carry the feet.",
        "12 screw wells; the one at (271.5, 255) hides under the rating label.",
        "The maker's sign is pressed into the middle: a blank zone.",
    ],
    refs=[
        ("BOTTOM", "whole underside"),
        ("IFBOT", "all screw places marked"),
        ("LEFT", "outline from the end"),
        ("RIGHT", "outline from the end"),
        ("IFTRAY", "tray half off"),
        ("IFFOOT", "folds, foot and screw well close up"),
    ],
    build=[
        "Pull the end outline 438 mm along the width.",
        "Set the two end walls 5.3 mm behind the ends.",
        "Sink 12 wells.",
        "Fine texture.",
    ],
    unknown=["depth of the wells", "ribs inside"],
)
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=photo(30.5, "BOTTOM+M72", "along the width", 0.4),
        d=photo(31.0, "BOTTOM", "front to rear", 0.6),
        h=photo(3.8, "LEFT+M72", "from the flat underside to the desk", 0.8),
    ),
    look=dict(type="foot"),
    dims=dict(
        hole_dia=photo(5.6, "BOTTOM+IFFOOT", "hole for the screw in the middle", 0.5),
        corner_r=photo(0.6, "IFFOOT", "corner", 0.4),
        edge_r=est(0.3, "soft lower edge", 0.2),
    ),
    profile=dict(
        kind="square block with a hole",
        c="photo",
        src="BOTTOM",
        tol=0.5,
        base="underside of the tray",
        solids=[dict(inset=[[0, 0], [0, 3.5], [0.3, 3.8]], w=30.5, d=31.0, r=0.6), dict(cyl=[5.6, 9], at=[0, 0, 0.8], cut=True)],
    ),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[
        ("BOTTOM", "four square feet"),
        ("IFFOOT", "foot with its screw close up"),
        ("IFBOT", "whole underside, 4000 px"),
        ("M72", "side view from behind"),
    ],
    build=["Square block, soft lower edge.", "Hole with a screw in the middle."],
    unknown=["whether the foot is glued as well"],
)
for id, name, head, h, note in (
    ("foot_screw", "Screw in the foot", 4.8, 1.6, "fills most of the 5.6 mm hole"),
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
        detail=[
            "Cross recess.",
            "Self-tapping, about 12 to 15 mm long." if id == "case_screw" else "Deep in its hole, hardly visible.",
        ],
        refs=[
            (
                "IFBOT2" if id == "case_screw" else "IFFOOT",
                "the screws laid beside the unit" if id == "case_screw" else "screw in its foot",
            ),
            ("BOTTOM", "places"),
        ],
        build=["Pan head with a cross recess."],
        unknown=["thread"],
        standard="screw_pan_phillips_iso7045",
    )
P.part(
    "rating_label",
    "Rating label under the unit",
    "label",
    dict(w=photo(96.3, "BOTTOM+IFLABEL", "label", 0.8), d=photo(32.0, "BOTTOM+IFLABEL", "label", 0.8), h=est(0.15, "film", 0.1)),
    look=dict(type="label"),
    material="printed film",
    colour="#0d0d0e",
    finish="satin black, white small print",
    detail=["Maker's words, small print and four test marks: a blank zone.", "It covers the twelfth case screw."],
    refs=[("IFLABEL", "label close up"), ("BOTTOM", "label in place")],
    build=["Black film; no lettering."],
    unknown=["exact small print"],
)
for id, name, w, d in (
    ("sticker_a", "White sticker, upper", 50.7, 16.4),
    ("sticker_b", "White sticker with bar code", 40.3, 16.0),
):
    P.part(
        id,
        name,
        "label",
        dict(w=photo(w, "BOTTOM+IFBOT", "sticker", 0.8), d=photo(d, "BOTTOM+IFBOT", "sticker", 0.8), h=est(0.1, "paper", 0.05)),
        look=dict(type="label"),
        material="paper",
        colour="#e6e6e3",
        finish="matt white" + (", black bar code and number" if id == "sticker_b" else ", blank on the photos"),
        refs=[("IFBOT", "sticker in place"), ("BOTTOM", "sticker in place on another unit")],
        build=["Thin white rectangle; leave the numbers out."],
    )

# ---- 5. pieces of the rear and the front wall -------------------------------------------------------------------------------------------------
metal = lambda c="#c9cacb": dict(colour=c, metal=True)
P.part(
    "rca",
    "Phono socket (RCA)",
    "socket",
    dict(
        dia=photo(8.34, "B027", "bright barrel", 0.3),
        protrude=drw(5.0, "M17", "front edge of the barrel behind the wall, seen from above", 0.5),
    ),
    look=dict(type="socket", style="rca"),
    dims=dict(
        recess_dia=photo(13.26, "B027+REARX", "flat black ring round it, flush with the wall, thin dark gap", 0.2),
        insert_dia=photo(6.0, "REARX", "coloured insert", 0.4),
        hole_dia=photo(3.2, "REARX", "hole for the pin", 0.4),
    ),
    profile=dict(
        kind="turned: coloured insert in a bright barrel on a black ring",
        c="photo",
        src="B027+M17",
        tol=0.5,
        base="wall",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 4.7], [1.6, 4.7], [1.6, 0.5], [0, 0.5]]),
            dict(rz=[[3.0, 0], [4.17, 0], [4.17, 4.7], [3.9, 5.0], [3.15, 5.0], [3.0, 4.8], [3.0, 0]], **metal("#d6d3cb")),
            dict(rz=[[4.4, -3.0], [6.55, -3.0], [6.55, -0.1], [4.4, -0.1], [4.4, -3.0]], colour="#111112"),
            dict(rz=[[0, -3.0], [4.4, -3.0], [4.4, -2.0], [0, -2.0]], colour="#050505"),
        ],
    ),
    material="nickel plated barrel, plastic insert",
    colour="insert red #c4202a (socket 2) or white #e8e8e4 (socket 1)",
    finish="barrel bright nickel, insert satin",
    refs=[("B027", "both sockets close up"), ("REARX", "both sockets straight on"), ("M73", "drawing"), ("M17", "from above")],
    build=["Black ring flush in the wall, dark gap.", "Bright barrel with the coloured insert."],
    standard="rca_jack_pcb_single_kycon_klpx",
)
P.part(
    "jack_rear",
    "6.35 mm socket in the rear wall (MAIN, MIC)",
    "socket",
    dict(
        dia=photo(9.0, "B027+B028", "black nose of the socket", 0.3),
        protrude=est(0.3, "nose stands about flush with the wall", 0.6),
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        recess_dia=photo(9.68, "B027+REARX", "round hole in the wall", 0.2),
        hole_dia=photo(6.9, "B027+B028", "hole for the plug", 0.2),
    ),
    profile=dict(
        kind="turned nose with a round lip",
        c="photo",
        src="B027+B028",
        tol=0.5,
        base="wall",
        rz=[[3.45, -5.5], [4.5, -5.5], [4.5, -0.1], [4.2, 0.2], [3.9, 0.3], [3.55, 0.15], [3.45, -0.2], [3.45, -5.5]],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin, bright line on the lip",
    refs=[
        ("B027", "both main outputs"),
        ("B028", "MIC socket close up"),
        ("REARX", "three sockets straight on"),
        ("M73", "drawing"),
    ],
    build=["Hole in the wall, black nose inside, dark hole."],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
)
KR = [[0, 0], [7.0, 0], [6.95, 1.2], [6.8, 2.0], [6.5, 3.0], [6.35, 3.2], [0, 3.2]]
P.part(
    "rear_knob",
    "Rear knob (LEVEL, GAIN)",
    "knob",
    dict(
        dia=photo(14.0, "B028+B027", "foot of the knob, a thin dark gap to the hole", 0.3),
        protrude=drw(3.2, "M17", "face behind the wall, seen from above", 0.6),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=18),
    dims=dict(
        recess_dia=photo(14.45, "B027+B028", "round hole in the wall", 0.2),
        face_dia=photo(12.7, "B028", "front face", 0.4),
        flute_count=photo(18, "B028", "notches round the face", 0),
        pointer_w=photo(1.6, "B028", "white mark", 0.2),
        pointer_len=photo(7.4, "B028", "from the edge to just behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 18 shallow grooves, white mark bent over the edge",
        c="photo",
        src="B028+M17",
        tol=0.5,
        base="wall",
        solids=[dict(rz=KR)]
        + flutes(18, 7.0, 0.4, 6.4, 3.3, 1.6, 0.3, 10)
        + [
            dict(box=[1.6, 7.3, 0.06], at=[0, -2.65, 3.18], colour="#e9edf2"),
            dict(pts=[[6.25, 3.24], [6.41, 3.24], [7.04, 1.2], [6.8, 1.2]], d=1.6, turn=270, colour="#e9edf2"),
        ],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white mark",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual for a pot", 20)),
    refs=[
        ("B028", "GAIN close up"),
        ("B027", "LEVEL"),
        ("REARX", "both straight on"),
        ("IFREAR", "both knobs from above"),
        ("M73", "drawing"),
    ],
    build=["Revolve the outline, cut 18 shallow grooves.", "White mark from the middle to the edge and down the side."],
    unknown=["range"],
)
P.part(
    "slide_switch",
    "Slide switch BOOTH/MAIN",
    "switch",
    dict(
        w=photo(9.25, "B027+REARX", "window", 0.2),
        hgt=photo(4.1, "B027+REARX", "window", 0.2),
        protrude=drw(1.0, "M17", "slider behind the wall, seen from above", 0.5),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slider_w=photo(4.9, "REARX", "ribbed slider", 0.4),
        slider_ribs=photo(5, "REARX", "counted", 1),
        travel_mm=photo(4.2, "REARX+B027", "window less slider", 0.5),
    ),
    profile=dict(
        kind="ribbed slider in a window",
        c="photo",
        src="REARX+M80",
        tol=0.5,
        base="wall",
        solids=[dict(box=[9.25, 4.1, 0.4], at=[0, 0, -2.8], colour="#060607"), dict(box=[4.9, 3.9, 3.3], at=[-2.1, 0, -2.6])]
        + [dict(box=[0.45, 3.9, 0.4], at=[-2.1 + 0.95 * i, 0, 0.6], colour="#262628") for i in (-2, -1, 0, 1, 2)],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=["Drawn with the slider at BOOTH (left as seen from behind) as on the test unit; the studio photo shows it at MAIN."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.2, "REARX+B027", "window less slider", 0.5)),
    refs=[("B027", "switch at BOOTH"), ("REARX", "switch at MAIN"), ("M80", "drawing")],
    build=["Window in the wall, ribbed slider in one half of it."],
    standard="slide_switch_small",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(11.63, "B026+REARX", "metal shell", 0.2),
        hgt=photo(10.57, "B026+REARX", "metal shell", 0.2),
        protrude=est(0.1, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inner_w=photo(8.6, "B026", "hole in the shell", 0.4),
        opening_inner_h=photo(7.8, "B026", "hole in the shell", 0.4),
        window_w=photo(12.82, "B026", "hole in the wall", 0.2),
    ),
    profile=dict(
        kind="metal shell with an orange insert",
        c="photo",
        src="B026",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[11.63, 10.57, 2.6], at=[0, 0, -2.5], **metal("#cfc8ba")),
            dict(
                xy=[[-4.3, 3.9], [4.3, 3.9], [4.3, -2.0], [2.7, -3.9], [-2.7, -3.9], [-4.3, -2.0]], h=6, at=[0, 0, -1.9], cut=True
            ),
            dict(box=[8.4, 7.6, 0.3], at=[0, 0, -1.9], colour="#a8380c"),
            dict(box=[5.6, 2.9, 1.8], at=[0, 0.2, -1.9], colour="#ef6a1a"),
        ],
    ),
    material="tin plated steel shell, orange plastic insert",
    colour="#cfc8ba shell, #ef6a1a insert",
    finish="shell bright, insert satin",
    refs=[("B026", "socket with its orange insert"), ("REARX", "socket straight on"), ("M74", "drawing")],
    build=["Metal shell flush with the wall, both upper corners cut, orange tongue inside."],
    standard="usb_b_receptacle",
)
P.part(
    "dc_in",
    "Power socket 9 to 20 V",
    "socket",
    dict(
        w=photo(9.6, "B026+REARX", "black body in its window 10.06 wide", 0.3),
        hgt=photo(11.4, "B026+REARX", "black body in its window 11.92 high", 0.3),
        protrude=est(0.0, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=photo(6.26, "B026", "round hole", 0.2),
        hole_above_middle=photo(1.1, "B026", "the hole sits above the middle", 0.3),
        pin_dia=photo(2.0, "REARX+B026", "bright pin", 0.4),
    ),
    profile=dict(
        kind="black block with a round hole and a pin",
        c="photo",
        src="B026",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[9.6, 11.4, 2.9], at=[0, 0, -2.9]),
            dict(cyl=[6.26, 5], at=[-0.22, -1.1, -2.5], cut=True),
            dict(cyl=[2.0, 2.0], at=[-0.22, -1.1, -2.6], **metal()),
        ],
    ),
    material="black plastic, bright pin",
    colour="#101011",
    finish="satin",
    refs=[("B026", "socket close up"), ("REARX", "socket straight on"), ("M74", "drawing")],
    build=["Black block flush in the wall, round hole with a pin."],
    standard="dc_jack_pcb_5_5x2_1",
)
P.part(
    "power_key",
    "ON/OFF button",
    "button",
    dict(dia=photo(11.4, "B026+M17", "cap", 0.4), protrude=drw(4.8, "M17", "flat face behind the wall, seen from above", 0.6)),
    look=dict(type="button", style="round"),
    dims=dict(
        recess_dia=photo(14.76, "B026+REARX", "outer edge of the collar", 0.2),
        collar_h=drw(2.5, "M17", "raised collar with a sloping outside", 0.5),
        collar_inner_dia=photo(11.92, "B026", "dark gap round the cap", 0.2),
        face_dia=photo(8.7, "B026", "flat face", 0.3),
    ),
    profile=dict(
        kind="cap with a round edge in a raised collar",
        c="photo",
        src="B026+M17",
        tol=0.5,
        base="wall",
        solids=[
            dict(rz=[[0, -1], [5.7, -1], [5.7, 3.2], [5.4, 4.1], [4.8, 4.65], [4.35, 4.8], [0, 4.8]]),
            dict(
                rz=[[5.96, -3], [7.38, -3], [7.38, 0.1], [6.9, 1.6], [6.4, 2.4], [6.1, 2.5], [5.96, 2.2], [5.96, -3]],
                colour="#1c1c1e",
            ),
        ],
    ),
    material="black plastic",
    colour="#18181a",
    finish="satin",
    motion=dict(kind="press, stays in", axis="y", travel_mm=est(2.5, "usual for a latching button", 1)),
    refs=[("B026", "button close up"), ("REARX", "button straight on"), ("M74", "drawing"), ("M17", "from above")],
    build=["Raised collar with a sloping outside.", "Cap with a rounded edge and a flat face."],
    unknown=["travel"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.4, "B026+REARX", "opening", 0.3),
        hgt=photo(4.2, "B026+REARX", "opening", 0.3),
        recess=est(8, "usual depth behind such a slot", 3),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        inner_w=photo(6.6, "B026", "slot behind the bevelled edge", 0.4),
        inner_h=photo(3.2, "B026", "slot behind the bevelled edge", 0.4),
    ),
    profile=dict(
        kind="bevelled frame round a slot",
        c="photo",
        src="B026",
        tol=0.4,
        base="wall",
        solids=[
            dict(
                xy=[[-3.7, -2.1], [3.7, -2.1], [3.7, 2.1], [-3.7, 2.1]],
                holes=[[[-3.3, -1.6], [3.3, -1.6], [3.3, 1.6], [-3.3, 1.6]]],
                h=0.8,
                at=[0, 0, -1.0],
            ),
            dict(box=[7.4, 4.2, 0.3], at=[0, 0, -7.8], colour="#020202"),
        ],
    ),
    material="opening in the shell",
    colour="#101011",
    finish="black",
    refs=[("B026", "slot close up"), ("REARX", "slot straight on"), ("M72", "drawing")],
    build=["Slot with a small bevel round it, black inside."],
    standard="kensington_slot",
)
P.part(
    "phones_jack",
    "PHONES socket with its nut",
    "socket",
    dict(
        dia=photo(14.7, "B031", "hex nut over its corners, 12.73 across the flats", 0.3),
        protrude=drw(1.7, "M17", "nut and thread in front of the wall, seen from above", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35 hex_nut"),
    dims=dict(
        nut_across_flats=photo(12.73, "B031", "two flats stand upright, corners up and down", 0.2),
        thread_dia=photo(8.76, "B031", "bright thread ring", 0.3),
        hole_dia=photo(6.9, "B031", "hole for the plug", 0.2),
        recess_dia=photo(15.96, "B031", "round field in the wall", 0.2),
        recess=est(0.5, "the nut sits in a flat round field", 0.4),
    ),
    profile=dict(
        kind="hexagon nut, thread ring and hole",
        c="photo",
        src="B031+M17",
        tol=0.4,
        base="wall",
        solids=[
            dict(
                xy=[
                    [round(7.35 * math.sin(math.radians(60 * i)), 2), round(-7.35 * math.cos(math.radians(60 * i)), 2)]
                    for i in range(6)
                ],
                h=1.3,
            ),
            dict(rz=[[3.45, 0], [4.38, 0], [4.38, 1.7], [4.0, 1.7], [3.6, 1.5], [3.45, 1.1], [3.45, 0]], **metal("#d9d5cb")),
            dict(cyl=[6.9, 0.1], at=[0, 0, 1.35], colour="#030303"),
        ],
    ),
    material="nickel plated steel nut",
    colour="#d2cdc2",
    finish="bright nickel",
    refs=[("B031", "close up"), ("M75", "drawing"), ("FCLOSE", "used unit"), ("M17", "from above")],
    build=["Hexagon nut with corners up and down, thread ring, dark hole."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
)
FKN = [[0, -7.0], [5.3, -7.0], [5.3, -6.2], [5.2, -5.9], [5.05, 0.9], [4.85, 1.2], [0, 1.2]]
P.part(
    "front_knob",
    "Front knob that pops out (CUE VOL, CUE MIX)",
    "knob",
    dict(
        dia=photo(10.1, "B031+M17", "face", 0.3),
        protrude=photo(1.2, "B031+FCLOSE", "face in front of the wall when pushed in; 9.2 when popped out", 0.6),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        protrude_out=drw(9.2, "M17", "popped out, seen from above", 0.4),
        foot_dia=drw(10.4, "M17", "knob from above", 0.4),
        flute_count=photo(12, "B031", "notches round the face", 0),
        pointer_w=photo(1.9, "B031", "white mark", 0.2),
        pointer_len=photo(5.9, "B031", "from the edge to just behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 12 grooves, white mark bent over the edge",
        c="photo",
        src="B031+M17",
        tol=0.4,
        base="wall",
        solids=[dict(rz=FKN)]
        + flutes(12, 5.2, -5.5, 4.95, 1.3, 1.7, 0.35, 15)
        + [
            dict(box=[1.9, 5.85, 0.06], at=[0, -2.1, 1.18], colour="#e9edf2"),
            dict(box=[1.9, 0.12, 7.7], at=[0, -5.05, -6.5], colour="#e9edf2"),
        ],
    ),
    material="plastic with a soft-touch feel",
    colour=BLACK,
    finish="satin black, white mark over the face and the whole side",
    detail=[
        "Push-push pot: pushed in it stands about flush in its ring, popped out 9.2 mm (the manual: retractable by pushing softly)."
    ],
    motion=dict(
        kind="rotate, and push to pop out",
        axis="y",
        range_deg=est(300, "usual for a pot", 20),
        travel_mm=drw(8.0, "M17", "in to out", 0.8),
    ),
    mount="push fit on the shaft",
    refs=[("B031", "both knobs close up"), ("FCLOSE", "used unit"), ("M17", "both popped out, from above"), ("M75", "drawing")],
    build=["Revolve the outline, cut 12 grooves.", "White mark over the face and the whole side."],
    unknown=["range"],
)
P.part(
    "front_ring",
    "Ring round a front knob",
    "ring",
    dict(dia=photo(15.8, "B031", "flat ring, dark groove outside it to 16.55", 0.2), h=est(0.2, "flush with the wall", 0.2)),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(12.66, "B031", "well for the knob", 0.2),
        groove_dia=photo(16.55, "B031", "outer edge of the dark groove", 0.15),
    ),
    profile=dict(
        kind="flat ring",
        c="photo",
        src="B031",
        tol=0.2,
        base="0.1 mm under the wall face",
        rz=[[6.33, -8], [7.9, -8], [7.9, 0.1], [6.48, 0.1], [6.33, -0.05], [6.33, -8]],
    ),
    material="black plastic",
    colour="#18181a",
    finish="matt, flush with the brushed wall",
    refs=[("B031", "close up"), ("FCLOSE", "used unit"), ("M75", "drawing")],
    build=["Flat ring in a hole, dark groove round it, well 12.7 mm."],
)
P.part(
    "key_mic",
    "MIC ENGAGE key",
    "button",
    dict(
        dia=photo(8.3, "B031", "round key", 0.2),
        protrude=photo(0.6, "B031+M17", "about flush: not seen from above in the manual", 0.6),
    ),
    look=dict(type="button", style="round", cap_color="#1a1a1c"),
    dims=dict(
        recess_dia=photo(11.6, "B031", "outer edge of the ring", 0.2), gap_dia=photo(8.86, "B031", "dark gap round the key", 0.2)
    ),
    profile=dict(
        kind="small round key in a flat ring",
        c="photo",
        src="B031",
        tol=0.4,
        base="wall",
        solids=[
            dict(rz=[[0, -2], [4.15, -2], [4.15, 0.3], [3.85, 0.6], [0, 0.6]]),
            dict(rz=[[4.43, -3], [5.8, -3], [5.8, 0.05], [5.5, 0.15], [4.55, 0.15], [4.43, 0.0], [4.43, -3]], colour="#1c1c1e"),
        ],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin",
    light=dict(colour="none seen", where="no light on any picture"),
    motion=dict(kind="press, stays in", axis="y", travel_mm=est(1.5, "usual for a small latching key", 1)),
    refs=[("B031", "close up"), ("FCLOSE", "used unit"), ("M75", "drawing")],
    build=["Flat ring flush in the wall.", "Round key with a small round edge."],
    unknown=["travel"],
)

# ---- 6. where everything stands: top ----------------------------------------------------------------------------------------------------------
at_ = lambda x, y, src, tol=0.1: (
    drw(x, src, "centre in the maker's artwork, found again on real units", tol),
    drw(y, src, "centre in the maker's artwork, found again on real units", tol),
)
R1 = 251.15  # the right deck repeats the left deck at this distance (keys, encoders)
R2 = 285.68  # and effect unit 2 repeats effect unit 1
P.place("bottom_tray", "tray", CX, CY, 0, note="its outline counts from the desk")
P.place("bottom_case", "case", CX, CY, 0, parent="tray", note="its outline counts from the desk")
under = lambda v, tol=0.6: photo(v, "BOTTOM+IFBOT", "centre on the flattened underside", tol)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", under(x), under(y), photo(3.8, "LEFT", "flat underside", 0.4), parent="tray", face="bottom")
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
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        under(x),
        under(y),
        est(round(low(y) + 8.9, 2), "on the floor of its well", 4),
        parent="tray",
        face="bottom",
        note="hidden under the rating label" if i == 11 else None,
    )
P.place(
    "rating_label",
    "rating_label",
    under(255.25),
    under(255.1),
    photo(3.8, "LEFT", "flat underside", 0.4),
    parent="tray",
    face="bottom",
)
P.place(
    "sticker_a", "sticker_a", under(328.85), under(246.7), photo(3.8, "LEFT", "flat underside", 0.4), parent="tray", face="bottom"
)
P.place(
    "sticker_b", "sticker_b", under(323.95), under(262.4), photo(3.8, "LEFT", "flat underside", 0.4), parent="tray", face="bottom"
)

LIT = "#ff9a3c"  # round keys and headphone CUE
GREEN, BLUE, YELLOW = "#45e070", "#2f8fff", "#f2d23a"
for u, dx, name in (("fx1", 0.0, "FX 1"), ("fx2", R2, "FX 2")):
    s_, t_ = ("AFX+M17", 0.1) if u == "fx1" else ("M17", 0.12)
    kx = (23.32, 56.73, 90.04, 123.47) if u == "fx1" else (308.96, 342.40, 375.77, 409.15)
    bx = (35.8, 69.2, 102.6, 136.0) if u == "fx1" else (321.49, 354.93, 388.39, 421.76)
    for i in range(4):
        what = "DRY/WET" if i == 0 else str(i)
        P.put(
            "knob_small",
            f"{u}.knob_{'drywet' if i == 0 else i}",
            at_(kx[i], 28.9, s_, t_),
            u,
            f"{name} {'dry/wet amount' if i == 0 else 'knob ' + what}",
            label=what,
        )
        P.put(
            "key_round",
            f"{u}.key_{'on' if i == 0 else i}",
            at_(bx[i], 42.35, s_, t_),
            u,
            f"{name} {'on, off and mode' if i == 0 else 'button ' + what}",
            light=LIT,
            **(dict(cap_icon="power sign") if i == 0 else {}),
        )
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    left = s == "deck_left"
    s_, t_ = ("ACUE+M17", 0.1) if left else ("M17", 0.12)
    jx = JX["left" if left else "right"]
    P.place("jog_ring", f"{s}.jog_ring", jx, JY, ZD, parent=f"plate_{s}")
    P.put("jog_rim", f"{s}.jog", (jx, JY), s, "Jog wheel: scratch on the plate, nudge at the rim")
    P.place("jog_plate", f"{s}.jog_plate", jx, JY, ZD + 15.9, parent=f"{s}.jog")
    P.put("key_round", f"{s}.reset", at_(19.45 if left else 418.51, 178.86, "M17"), s, "Tempo reset", label="RESET", light=LIT)
    X4 = (54.39, 80.44, 106.44, 132.48) if left else (305.57, 331.50, 357.62, 383.75)
    P.put(
        "encoder_loop",
        f"{s}.loop_move",
        at_(54.5 if left else 305.51, 207.9, s_, t_),
        s,
        "Loop move, press: loop on and off",
        label="MOVE",
        sublabel="ACTIVE",
    )
    P.put(
        "encoder_loop",
        f"{s}.loop_size",
        at_(132.42 if left else 383.46, 207.9, s_, t_),
        s,
        "Loop size, press: set the loop",
        label="SIZE",
        sublabel="SET",
    )
    P.put("key_loop", f"{s}.loop_in", at_(X4[1], 208.1, s_, t_), s, "Loop in", cap_text="IN", light=GREEN, group_label="LOOP")
    P.put("key_loop", f"{s}.loop_out", at_(X4[2], 208.1, s_, t_), s, "Loop out", cap_text="OUT", light=GREEN, group_label="LOOP")
    for i, x in enumerate(X4):
        P.put(
            "key_transport",
            f"{s}.cue_{i + 1}",
            at_(x, 235.39, s_, t_),
            s,
            f"Hot cue {i + 1}, or sample {i + 1}",
            cap_text=str(i + 1),
            light=BLUE,
            group_label="CUE SAMPLES",
        )
    for (n, t, c, sub), x in zip(
        (
            ("shift", "Shift", "#e8edf2", None),
            ("sync", "Sync, with SHIFT: tempo master", YELLOW, "MASTER"),
            ("cue", "Cue, with SHIFT: to the start", BLUE, "|◄"),
            ("play", "Play and pause, with SHIFT: keylock", GREEN, "KEYLOCK"),
        ),
        X4,
    ):
        P.put("key_transport", f"{s}.{n}", at_(x, 260.38, s_, t_), s, t, cap_text=n.upper(), light=c, sublabel=sub)
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at_(19.45 if left else 418.55, 227.5, "M17", 0.15),
        s,
        "Tempo fader",
        label="TEMPO",
        slot=dict(
            x=drw(19.45 if left else 418.55, "ADECK+IFTOP", "slot", 0.12),
            y0=photo(196.2, "IFTOP+IFTOP2", "rear end of the bare slot", 0.15),
            y1=photo(258.5, "IFTOP+IFTOP2", "front end of the bare slot", 0.15),
            w=drw(2.5, "ADECK+B016", "slot", 0.12),
        ),
    )
for ch, x, fx, fy in (("a", 179.25, (169.67, 188.95), 215.1), ("b", 258.62, (249.0, 268.35), 183.2)):
    CHN = ch.upper()
    P.put("encoder_gain", f"mixer.gain_{ch}", at_(x + 0.02, 27.35, "AMIX+M17"), "mixer", f"Gain, channel {CHN}", label="GAIN")
    for i in range(2):
        P.put(
            "key_round",
            f"mixer.fx{i + 1}_{ch}",
            at_(fx[i], 42.2, "AMIX+M17"),
            "mixer",
            f"Send channel {CHN} to FX {i + 1}",
            cap_text=str(i + 1),
            group_label="FX",
            light=LIT,
        )
    for n, y in (("hi", 71.65), ("mid", 101.65), ("low", 131.55)):
        P.put("knob_small", f"mixer.{n}_{ch}", at_(x, y, "AMIX+M17"), "mixer", f"{n.upper()}, channel {CHN}", label=n.upper())
    P.put(
        "key_cue",
        f"mixer.cue_{ch}",
        at_(x + 0.05, 160.35, "AMIX+M17"),
        "mixer",
        f"Headphone cue, channel {CHN}",
        cap_text="CUE",
        light=LIT,
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        (drw(x + 0.05, "M17", "slot", 0.12), photo(fy, "ATOP", "as on the maker's artwork", 0.8)),
        "mixer",
        f"Channel fader {CHN}",
        slot=dict(
            x=photo(179.3 if ch == "a" else 258.65, "IFTOP+B018", "bare slot", 0.1),
            y0=photo(179.3, "IFTOP+B018", "rear end of the bare slot", 0.15),
            y1=photo(232.3, "IFTOP+B018", "front end of the bare slot", 0.15),
            w=photo(2.5, "IFTOP+B018", "bare slot", 0.12),
        ),
    )
    mx = 211.9 if ch == "a" else 226.0
    P.put(
        "meter_channel",
        f"mixer.meter_{ch}",
        at_(mx, 205.98, "M17+AMIX"),
        "mixer",
        f"Level, channel {CHN}",
        label=CHN,
        leds=dict(
            columns=[mx], count=5, pitch=7.04, y0=189.39, w=1.33, d=5.02, colors=["#ff8a2a"] + ["#2fb4f0"] * 4, shape="rect"
        ),
    )
P.put(
    "knob_small", "mixer.main_level", at_(218.95, 29.05, "AMIX+M17"), "mixer", "Main output level", label="MAIN", sublabel="LEVEL"
)
P.put("knob_samples", "mixer.samples", at_(219.05, 71.75, "AMIX+M17"), "mixer", "Level of the sample decks", label="SAMPLES")
for n, x in (("a", 209.37), ("b", 228.7)):
    P.put(
        "key_round",
        f"mixer.samples_on_{n}",
        at_(x, 88.05, "AMIX+M17"),
        "mixer",
        f"Samples on, deck {n.upper()}",
        cap_text=n.upper(),
        light=LIT,
        group_label="ON",
    )
    P.put(
        "key_round",
        f"mixer.load_{n}",
        at_(x + 0.05, 143.95, "ABRO+M17"),
        "mixer",
        f"Load the chosen track, deck {n.upper()}",
        cap_text=n.upper(),
        light=LIT,
        group_label="LOAD",
    )
P.put("encoder_loop", "mixer.browse", at_(219.03, 125.8, "ABRO+M17"), "mixer", "Browse, press to open a folder", label="BROWSE")
for n, x, w_, ic, t in (
    ("alert", 209.45, 4.3, "triangle with !", "Warning light"),
    ("usb", 219.05, 5.2, "usb trident", "USB light"),
    ("mic", 228.7, 3.8, "microphone", "Microphone light"),
):
    P.put("led_icon", f"mixer.sign_{n}", at_(x, 160.1, "M17+AMIX", 0.2), "mixer", t, icon=ic, w=w_)
P.put(
    "cross_cap",
    "mixer.crossfader",
    (photo(230.0, "ATOP", "as on the maker's artwork", 0.8), drw(257.0, "M17+IFTOP", "slot", 0.12)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=photo(257.0, "IFTOP+B018", "bare slot", 0.12),
        x0=photo(194.6, "IFTOP+B018", "left end of the bare slot", 0.15),
        x1=photo(243.5, "IFTOP+B018", "right end of the bare slot", 0.15),
        w=photo(2.5, "IFTOP+B018", "bare slot", 0.12),
    ),
)

# ---- 7. where everything stands: rear and front -------------------------------------------------------------------------------------------------
RK, FK = dict(face="rear"), dict(face="front")
for n, ch in (("rca_2", 2), ("rca_1", 1)):
    P.put(
        "rca",
        f"rear.{n}",
        (rx_(RCA_X[n]), rz_(RCA_Z)),
        "rear",
        f"Main out, phono {ch}",
        label=str(ch),
        style="rca_red" if ch == 2 else "rca_white",
        group_label="OUTPUTS",
        **RK,
    )
for n, lab, t in (
    ("main_2", "2", "Main out 2, 6.35 mm"),
    ("main_1", "1", "Main out 1, 6.35 mm"),
    ("mic", "MIC", "Microphone, 6.35 mm"),
):
    P.put(
        "jack_rear",
        f"rear.{n}",
        (rx_(JACK_X[n]), rz_(JACK_Z[n])),
        "rear",
        t,
        label=lab,
        **(dict(group_label="MAIN") if n != "mic" else {}),
        **RK,
    )
P.put(
    "rear_knob",
    "rear.level",
    (rx_(RKN["level"][0]), rz_(RKN["level"][1])),
    "rear",
    "Booth level of the phono outputs",
    label="LEVEL",
    **RK,
)
P.put("rear_knob", "rear.gain", (rx_(RKN["gain"][0]), rz_(RKN["gain"][1])), "rear", "Microphone gain", label="GAIN", **RK)
P.put(
    "slide_switch",
    "rear.booth_main",
    (rx_(SW[0]), rz_(SW[1])),
    "rear",
    "Phono outputs carry Booth or Main",
    label="BOOTH",
    sublabel="MAIN",
    positions=["BOOTH", "MAIN"],
    **RK,
)
P.put("kensington", "rear.lock", (rx_(LOCK[0]), rz_(LOCK[1])), "rear", "Security slot", **RK)
P.put("usb_b", "rear.usb", (rx_(USB[0]), rz_(USB[1])), "rear", "USB to the computer", label="USB", group_label="POWER", **RK)
P.put(
    "dc_in", "rear.dc", (rx_(DC[0]), rz_(DC[1])), "rear", "Power supply 9 to 20 V", label="9-20 V DC", group_label="POWER", **RK
)
P.put("power_key", "rear.power", (rx_(PWR[0]), rz_(PWR[1])), "rear", "On and off", label="ON/OFF", group_label="POWER", **RK)
P.put("phones_jack", "front.phones", (fx_(PH[0]), fz_(PH[1])), "front", "Headphones, 6.35 mm", label="PHONES", **FK)
for n, lab, t, (x, z) in (
    ("cue_vol", "CUE VOL", "Headphone volume", CV),
    ("cue_mix", "CUE MIX", "Headphone mix of cue and main", CM),
):
    P.put("front_knob", f"front.{n}", (fx_(x), fz_(z)), "front", t, label=lab, **FK)
    P.place("front_ring", f"front.{n}_ring", fx_(x), D - 0.1, fz_(z), parent="case", face="front")
P.put("key_mic", "front.mic_engage", (fx_(MICK[0]), fz_(MICK[1])), "front", "Microphone on and off", label="MIC ENGAGE", **FK)

# ---- 8. printing -----------------------------------------------------------------------------------------------------------------------------------
UP = (
    0.02  # the print lies on (deck plates) or under (clear mixer plate) the surface; 0.02 only keeps it visible in a simple build
)
FIELDM = "#2a3a47"  # slate field of the mixer, seen through the clear plate
RAIL = "#8d96a6"  # fader scales
box_ = lambda r, src, tol, tag="drw": Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    tag,
    tol,
    "ink",
)
side_ = lambda x, y: "under the clear plate" if 152.7 < x < 285.2 and 12.8 < y < 279.1 else "on the plate"
r2 = lambda L: [round(v, 2) for v in L]


def bar(x0, y0, x1, y1, src, color, **kw):
    """a filled straight bar"""
    P.print(
        "printed_line", r2((x0, y0, x1, y1)), src, color=color, level=kw.pop("level", UP), side=side_((x0 + x1) / 2, y0), **kw
    )


def strokes(xs, ys, wide, src, color, **kw):
    """equal parallel ticks: xs = (x0, x1) with a list of y, or a list of x with ys = (y0, y1)"""
    if isinstance(ys, list):
        P.print(
            "printed_lines",
            r2((xs[0], min(ys) - wide / 2, xs[1], max(ys) + wide / 2)),
            src,
            points=[r2((xs[0], y, xs[1], y)) for y in ys],
            line_mm=wide,
            color=color,
            level=UP,
            side=side_(xs[0], ys[0]),
            **kw,
        )
    else:
        P.print(
            "printed_lines",
            r2((min(xs) - wide / 2, ys[0], max(xs) + wide / 2, ys[1])),
            src,
            points=[r2((x, ys[0], x, ys[1])) for x in xs],
            line_mm=wide,
            color=color,
            level=UP,
            side=side_(xs[0], ys[0]),
            **kw,
        )


def frame(x0, y0, x1, y1, src, color, r=1.2, wide=0.55, **kw):
    """closed printed line with round corners; x0..y1 are the middle of the line"""
    n = 6
    bow = lambda cx, cy, a0: [
        r2((cx + r * math.sin(math.radians(a0 + 90 * i / n)), cy - r * math.cos(math.radians(a0 + 90 * i / n))))
        for i in range(n + 1)
    ]
    pts = bow(x1 - r, y0 + r, 0) + bow(x1 - r, y1 - r, 90) + bow(x0 + r, y1 - r, 180) + bow(x0 + r, y0 + r, 270)
    P.print(
        "printed_line",
        r2((x0, y0, x1, y1)),
        src,
        points=pts + [pts[0]],
        line_mm=wide,
        corner_r=r,
        color=color,
        level=UP,
        side=side_((x0 + x1) / 2, y0),
        part_of="frame",
        **kw,
    )


def ring(x, y, r0, r1, src, color, arcs=((0, 360),), **kw):
    P.print(
        "printed_arc",
        r2((x - r1, y - r1, x + r1, y + r1)),
        src,
        centre=r2((x, y)),
        r_outer=r1,
        r_inner=r0,
        line_mm=round(r1 - r0, 2),
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        level=UP,
        side=side_(x, y),
        **kw,
    )


def word(t, r, src, color, tol=0.12, **kw):
    P.text(t, box_(r2(r), src, tol), color=color, **(kw or dict(level=UP, side=side_((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))))


# fields first, the words lie on them
for s in ("deck_left", "deck_right"):
    q = (lambda a, b: (a, b)) if s == "deck_left" else (lambda a, b: (438.0 - b, 438.0 - a))
    for a, b, y0, y1, what in (
        (8.1, 37.6, 172.4, 190.8, "rear part"),
        (8.1, 10.3, 190.8, 263.9, "outer side"),
        (28.5, 37.6, 190.8, 263.9, "side with the scale"),
        (8.1, 37.6, 263.9, 275.4, "front part"),
    ):
        x0, x1 = q(a, b)
        P.print(
            "printed_box",
            r2((x0, y0, x1, y1)),
            "M17+B016",
            color=FIELD,
            corner_r=0.01,
            level=UP,
            side="on the plate",
            part_of="tempo field",
            note=f"{what} of one slate field 29.5 x 103 with round outer corners (r 0.8); its middle, 18.2 x 73.1 round the slot, stays bare metal look",
        )
P.print(
    "printed_box",
    [201.47, 50.3, 236.62, 102.1],
    "M17+B020",
    color=FIELDM,
    corner_r=1.0,
    level=UP,
    side="under the clear plate",
    part_of="browser field",
)
P.print(
    "printed_box",
    [201.47, 102.5, 236.62, 153.0],
    "M17+B020",
    color=FIELDM,
    corner_r=1.0,
    level=UP,
    side="under the clear plate",
    part_of="browser field",
    note="a dark line 0.4 mm wide at y 102.3 divides the field; only the four outer corners are round",
)
# effect units
for u, dx, src in (("fx1", 0.0, "AFX+M17"), ("fx2", R2, "M17")):
    kx = (23.32, 56.73, 90.04, 123.47) if u == "fx1" else (308.96, 342.40, 375.77, 409.15)
    for x in kx:
        ring(x, 28.9, 8.42, 9.0, src, LEG, ((3.0, 155.5), (204.5, 357.0)))
    for t, r in zip(
        ("DRY/WET", "1", "2", "3"),
        (
            (
                (17.15, 40.89, 29.4, 43.55),
                (56.69, 40.6, 57.23, 43.7),
                (89.81, 40.57, 91.06, 43.77),
                (123.31, 40.53, 124.46, 43.78),
            )
            if u == "fx1"
            else (
                (302.76, 40.91, 315.11, 43.54),
                (342.06, 40.64, 342.83, 43.75),
                (375.16, 40.58, 376.63, 43.79),
                (408.81, 40.58, 410.13, 43.73),
            )
        ),
    ):
        word(t, r, src, LEG)
    word("FX 1" if u == "fx1" else "FX 2", (138.86, 26.4, 149.3, 31.8) if u == "fx1" else (423.06, 26.24, 433.62, 31.6), src, DIM)
    bx = 35.8 if u == "fx1" else 321.49
    P.print(
        "printed_arc",
        r2((bx - 1.75, 40.6, bx + 1.75, 44.1)),
        "B014",
        centre=[bx, 42.35],
        r_outer=1.75,
        r_inner=1.3,
        line_mm=0.45,
        arcs=[dict(a0=38, a1=322, w0=0.45, w1=0.45)],
        color=INK,
        on=f"{u}.key_on",
        part_of="power sign",
    )
    P.print("printed_line", r2((bx - 0.24, 40.45, bx + 0.24, 42.3)), "B014", color=INK, on=f"{u}.key_on", part_of="power sign")
# decks
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    left = s == "deck_left"
    src = "ACUE+M17" if left else "M17+IFTOP"
    L = lambda r: (r[0] + dx, r[1], r[2] + dx, r[3])
    q = (lambda x: x) if left else (lambda x: round(438.0 - x, 2))
    word("RESET", (15.21, 184.7, 23.8, 187.6) if left else (414.23, 184.68, 422.52, 187.52), "ADECK+M17", LEG)
    word("TEMPO", (14.8, 270.2, 24.8, 273.2) if left else (413.51, 269.9, 423.53, 272.73), "ADECK+M17", LEG)
    a, b = sorted((q(30.0), q(30.6)))
    bar(a, 198.68, b, 256.32, "M17+B016", LEG, part_of="tempo scale")
    a, b = sorted((q(30.3), q(35.85)))
    strokes((a, b), [199.2, 227.5, 255.8], 1.04, "M17+B016", LEG, part_of="tempo scale")
    a, b = sorted((q(30.3), q(33.7)))
    strokes((a, b), [round(199.2 + 4.717 * i, 2) for i in range(1, 12) if i != 6], 0.5, "M17+B016", LEG, part_of="tempo scale")
    for x in (54.5, 132.42) if left else (305.51, 383.46):
        ring(x, 207.9, 10.42, 11.02, src, WHITE)
    word("LOOP", L((89.65, 197.47, 97.5, 200.4)), src, LEG)
    word("CUE", L((82.22, 219.86, 88.0, 223.05)), src, LEG)
    word("SAMPLES", L((91.08, 219.86, 104.72, 223.05)), src, ORANGE)
    word("MOVE", L((43.24, 221.0, 48.4, 223.05)), src, LEG)
    word("ACTIVE", L((62.12, 221.0, 68.6, 223.05)), src, LEG)
    word("SIZE", L((121.15, 221.0, 125.23, 223.05)), src, LEG)
    word("SET", L((140.4, 221.0, 143.75, 223.05)), src, LEG)
    for x, dot in ((50.8, False), (59.35, True), (127.6, False), (137.8, True)):
        ring(x + dx, 222.05, 0.8, 1.15, src, LEG, part_of="turn sign" if not dot else "push sign")
        if dot:
            P.print(
                "printed_dots",
                r2((x + dx - 0.45, 221.6, x + dx + 0.45, 222.5)),
                src,
                points=[r2((x + dx, 222.05))],
                dot_mm=0.9,
                color=LEG,
                level=UP,
                side="on the plate",
                part_of="push sign",
            )
    frame(43.1 + dx, 225.4, 144.07 + dx, 244.8, src, ORANGE)
    word("MASTER", L((74.37, 269.72, 86.12, 272.6)), src, DIM)
    word("KEYLOCK", L((126.02, 269.72, 139.02, 272.6)), src, DIM)
    word("|◄", L((104.82, 270.15, 108.18, 272.47)), src, DIM)
    W4 = dict(
        cue_1=("1", (53.36, 232.49, 54.67, 236.33)),
        cue_2=("2", (79.26, 232.46, 81.24, 236.4)),
        cue_3=("3", (105.27, 232.43, 107.43, 236.4)),
        cue_4=("4", (131.36, 232.5, 133.45, 236.28)),
        shift=("SHIFT", (48.73, 257.71, 59.66, 261.44)),
        sync=("SYNC", (75.2, 257.72, 85.13, 261.43)),
        cue=("CUE", (102.7, 257.72, 109.92, 261.45)),
        play=("PLAY", (127.91, 257.74, 137.06, 261.4)),
        loop_in=("IN", (78.77, 204.74, 81.89, 207.7)),
        loop_out=("OUT", (103.15, 204.65, 109.25, 207.75)),
    )
    lit = dict(shift="white", sync="yellow", cue="blue", play="green", loop_in="green", loop_out="green")
    X4 = dict(
        zip(("cue_1", "cue_2", "cue_3", "cue_4", "shift", "sync", "cue", "play"), (54.39, 80.44, 106.44, 132.48) * 2),
        loop_in=80.44,
        loop_out=106.44,
    )
    for k, (t, r) in W4.items():
        word(t, L(r), src, "#a4abb8" if t == "SHIFT" else "#eef0f2", on=f"{s}.{k}")
        y0, y1 = (
            (239.6, 241.12)
            if k in ("cue_1", "cue_2", "cue_3", "cue_4")
            else (209.98, 211.48) if k.startswith("loop") else (264.7, 266.12)
        )
        P.print(
            "printed_box",
            r2((X4[k] - 7.3 + dx, y0, X4[k] + 7.3 + dx, y1)),
            src,
            color=BAR,
            corner_r=0.15,
            on=f"{s}.{k}",
            part_of="light bar",
            lit=lit.get(k, "blue (cue point), green (loop) or by the sample") + "; slate grey when off",
        )
# mixer
for ch, x in (("a", 179.27), ("b", 258.64)):
    d = x - 179.27
    src = "AMIX+M17"
    word("GAIN", (176.1 + (0 if ch == "a" else 79.35), 14.92, 182.6 + (0 if ch == "a" else 79.35), 17.6), "AMIX+B020", WHITE)
    ring(x, 27.35, 8.4, 8.95, src, WHITE)
    word("FX", (177.75, 41.05, 180.6, 43.65) if ch == "a" else (256.98, 41.05, 260.07, 43.62), src, WHITE)
    for n, y, r in (
        ("HI", 71.65, (178.0, 82.3, 180.6, 84.88)),
        ("MID", 101.65, (176.74, 112.48, 181.8, 115.27)),
        ("LOW", 131.55, (176.3, 142.4, 182.2, 145.15)),
    ):
        ring(x, y, 8.4, 8.97, src, WHITE, ((3.0, 155.5), (204.5, 357.0)))
        word(n, (r[0] + d, r[1], r[2] + d, r[3]), src, WHITE)
    word("CUE", (175.62 + d, 158.5, 182.8 + d, 162.3), src, INK, on=f"mixer.cue_{ch}")
    # fader scale: two rails, thick first and last lines, thin ticks between
    for rail, a, b, c, e in ((176.84, 167.87, 176.84, 167.87, 171.02), (181.8, 181.8, 190.88, 187.5, 190.88)):
        bar(rail + d - 0.285, 183.0, rail + d + 0.285, 229.05, src, RAIL, part_of="fader scale")
        strokes((a + d, b + d), [183.54, 228.53], 1.05, src, RAIL, part_of="fader scale")
        strokes((c + d, e + d), [189.82, 196.28, 202.82, 209.31, 215.84, 222.31], 0.57, src, RAIL, part_of="fader scale")
word("MAIN", (215.6, 14.9, 222.46, 17.5), "AMIX+B020", WHITE)
ring(218.95, 29.05, 8.4, 8.97, "AMIX+M17", WHITE, ((0, 155.5), (204.5, 360)))
word("LEVEL", (215.05, 41.1, 222.6, 43.7), "AMIX+M17", WHITE)
word("SAMPLES", (212.9, 55.44, 225.1, 58.0), "AMIX+IFTOP", "#e06a1e")
ring(219.05, 71.75, 8.4, 8.97, "AMIX+M17", "#e06a1e", ((0, 155.5), (204.5, 360)))
word("ON", (217.24, 86.8, 220.8, 89.57), "M17", "#e06a1e")
word("BROWSE", (213.1, 106.88, 224.35, 109.35), "AMIX+IFTOP", WHITE)
ring(219.03, 125.8, 10.38, 10.94, "ABRO+M17", WHITE)
word("LOAD", (215.74, 142.55, 222.2, 145.38), "ABRO+M17", WHITE)
for k, t, r in (
    ("mixer.fx1_a", "1", (169.05, 40.65, 170.1, 43.8)),
    ("mixer.fx2_a", "2", (188.1, 40.65, 189.8, 43.8)),
    ("mixer.fx1_b", "1", (248.4, 40.65, 249.45, 43.8)),
    ("mixer.fx2_b", "2", (267.45, 40.65, 269.15, 43.8)),
    ("mixer.samples_on_a", "A", (208.5, 86.35, 210.3, 89.65)),
    ("mixer.samples_on_b", "B", (227.85, 86.35, 229.65, 89.65)),
    ("mixer.load_a", "A", (208.6, 142.25, 210.4, 145.55)),
    ("mixer.load_b", "B", (227.85, 142.25, 229.65, 145.55)),
):
    word(t, r, "M17+B020", INK, tol=0.2, on=k)
word("LEVEL", (214.6, 182.75, 223.2, 185.8), "AMIX+M17", WHITE)
for i, (t, x0, x1) in enumerate(
    (("0", 218.38, 219.45), ("-1", 218.18, 219.85), ("-3", 218.1, 219.92), ("-7", 218.0, 219.88), ("-15", 217.45, 220.5))
):
    word(t, (x0, 190.8 + 7.04 * i, x1, 192.82 + 7.04 * i), "AMIX+M17", WHITE, tol=0.15)
word("A", (210.92, 225.75, 212.9, 229.0), "AMIX+M17", WHITE)
word("B", (225.03, 225.7, 227.05, 229.0), "AMIX+M17", WHITE)
# crossfader scale
XF = "M17+B018"
for y, a, b in ((254.4, 245.1, 254.69), (259.6, 259.32, 268.75)):
    bar(197.53, y - 0.285, 240.57, y + 0.285, XF, RAIL, part_of="crossfader scale")
    strokes([198.06, 240.05], (a, b), 1.05, XF, RAIL, part_of="crossfader scale")
strokes([203.32, 208.57, 213.83, 224.33, 229.59, 234.84], (251.0, 254.2), 0.55, XF, RAIL, part_of="crossfader scale")
strokes([203.32, 208.57, 213.83, 224.33, 229.59, 234.84], (259.8, 263.1), 0.55, XF, RAIL, part_of="crossfader scale")
bar(218.55, 245.2, 219.6, 248.9, XF, RAIL, part_of="crossfader scale")
bar(218.55, 265.3, 219.6, 268.7, XF, RAIL, part_of="crossfader scale")
# maker signs on the top: blank zones
P.brand([5.9, 3.2, 106.3, 10.9], "B014", "TRAKTOR KONTROL S2 lettering with its sign on the rear strip", level=UP)
P.brand([421.0, 3.0, 431.2, 10.2], "IFTOP+IFTOP2", "maker's sign on the rear strip", level=UP)
for s in ("left", "right"):
    x = float(JX[s])
    P.brand(
        [x - 18.0, 102.5, x + 18.0, 138.5],
        "M17+B023",
        "round white logo in the middle of the jog plate",
        on=f"deck_{s}.jog",
        level=17.17,
    )
# rear wall: x from the left as seen from above, heights above the desk
WHW = "#e3e6ea"
RWORDS = (
    ("GAIN", 254.09, 33.64, 259.78, 36.27),
    ("MIC", 232.08, 33.6, 236.58, 36.23),
    ("OUTPUTS", 145.88, 38.56, 158.14, 41.22),
    ("LEVEL", 199.9, 33.52, 207.13, 36.15),
    ("BOOTH", 185.56, 33.52, 193.6, 36.16),
    ("MAIN", 170.98, 33.53, 177.08, 36.12),
    ("2", 159.14, 33.47, 160.39, 36.11),
    ("1", 144.43, 33.48, 145.22, 36.09),
    ("2", 121.31, 33.47, 122.54, 36.12),
    ("MAIN", 109.62, 33.5, 115.76, 36.11),
    ("1", 103.22, 33.51, 103.98, 36.1),
    ("MIC", 244.58, 38.7, 249.09, 41.34),
    ("POWER", 33.42, 38.99, 42.38, 41.67),
    ("USB", 51.01, 33.44, 55.79, 36.09),
    ("9-20 V DC", 31.76, 33.42, 44.01, 36.09),
    ("ON/OFF", 18.21, 33.41, 27.41, 36.09),
)
for t, x0, z0, x1, z1 in RWORDS:
    P.text(t, box_((x0, z0, x1, z1), RW, 0.15, "photo"), face="rear", color=WHW)
for n, r in (
    ("underline MIC", (227.06, 31.78, 266.4)),
    ("underline OUTPUTS", (137.2, 31.67, 211.4)),
    ("underline MAIN", (98.05, 31.64, 127.15)),
    ("underline POWER", (15.35, 31.61, 60.3)),
):
    P.print("printed_line", r2((r[0], r[1] - 0.15, r[2], r[1] + 0.15)), RW, face="rear", color=WHW, note=n)
for x in (185.72, 176.93):
    P.print(
        "printed_line",
        r2((x - 0.15, 25.8, x + 0.15, 30.3)),
        RW,
        face="rear",
        color=WHW,
        note="line from the word down to the switch",
    )


def wall_frame(x0, z0, x1, z1, gap, title):
    """thin frame with the title in a gap of its upper side; r 1 mm"""
    r = 1.0
    bow = lambda cx, cz, a0: [
        r2((cx + r * math.sin(math.radians(a0 + 15 * i)), cz + r * math.cos(math.radians(a0 + 15 * i)))) for i in range(7)
    ]
    pts = (
        [r2((gap[1], z1))]
        + bow(x1 - r, z1 - r, 0)
        + bow(x1 - r, z0 + r, 90)
        + bow(x0 + r, z0 + r, 180)
        + bow(x0 + r, z1 - r, 270)
        + [r2((gap[0], z1))]
    )
    P.print(
        "printed_line",
        r2((x0, z0, x1, z1)),
        RW,
        face="rear",
        points=pts,
        line_mm=0.38,
        corner_r=r,
        color=WHW,
        title=title,
        part_of="frame",
    )


wall_frame(223.94, 13.55, 269.73, 41.18, (243.3, 250.4), "MIC")
wall_frame(95.14, 13.43, 215.72, 41.08, (141.7, 160.8), "OUTPUTS")
wall_frame(67.61, 13.39, 86.65, 41.09, (74.5, 80.2), "padlock sign")
P.print(
    "printed_icon",
    [75.98, 37.78, 78.38, 41.21],
    RW,
    face="rear",
    icon="padlock",
    color=WHW,
    outlines=[
        [[75.98, 37.78], [78.38, 37.78], [78.38, 39.75], [75.98, 39.75]],
        [
            [76.35, 39.75],
            [76.35, 40.5],
            [76.6, 40.95],
            [77.18, 41.21],
            [77.76, 40.95],
            [78.01, 40.5],
            [78.01, 39.75],
            [77.6, 39.75],
            [77.6, 40.45],
            [77.18, 40.8],
            [76.76, 40.45],
            [76.76, 39.75],
        ],
    ],
)
P.brand([391.0, 13.5, 428.0, 40.3], "REARX+B029", "large maker's sign, white", face="rear")
# front wall
for t, x0, x1 in (
    ("PHONES", 265.74, 275.44),
    ("CUE VOL", 300.12, 310.31),
    ("CUE MIX", 325.98, 336.18),
    ("MIC ENGAGE", 375.7, 391.18),
):
    P.text(t, box_((x0, 36.3, x1, 38.94), "B031+M75", 0.2, "photo"), face="front", color=WHW)
P.print("printed_icon", [316.24, 35.97, 320.07, 39.44], "B031", face="front", icon="headphones", color=WHW)
P.brand([11.9, 15.7, 34.1, 38.6], "B011+FRONTP", "round TRAKTOR sign, white", face="front")
P.brand([40.8, 17.9, 178.8, 36.2], "B011+FRONTP", "large TRAKTOR lettering, white", face="front")

# ---- 9. the three let-in plates, with an opening for every control that stands in them -----------------------------------------------------------------
circ = lambda x, y, d, n: [
    r2((x + d / 2 * math.sin(2 * math.pi * i / n), y - d / 2 * math.cos(2 * math.pi * i / n))) for i in range(n)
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
            r2((cx + r * math.sin(math.radians(a0 + 22.5 * i)), cy - r * math.cos(math.radians(a0 + 22.5 * i)))) for i in range(5)
        ]
    return out


SHAFT = dict(
    knob_small=7.4, knob_samples=7.4, encoder_gain=9.0, encoder_loop=9.0
)  # bare holes round the shafts, seen on the teardown photos
NAMES = dict(plate_deck_left="Deck plate, left", plate_mixer="Mixer plate", plate_deck_right="Deck plate, right")
for id, (x0, x1, y0, y1, th) in PLATES.items():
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
                rbox((t["x0"] + t["x1"]) / 2 - mx, t["y"] - my, t["x1"] - t["x0"], t["w"], 1.24)
                if "x0" in t
                else rbox(
                    t["x"] - mx, (t["y0"] + t["y1"]) / 2 - my, t["w"], t["y1"] - t["y0"], 1.24 if id == "plate_mixer" else 0.3
                )
            )
        elif "opening_dia" in q:
            holes.append(circ(float(a) - mx, float(b) - my, float(q["opening_dia"]), 96 if q["opening_dia"] > 50 else 32))
        elif "opening_w" in q:
            holes.append(
                rbox(float(a) - mx, float(b) - my, float(q["opening_w"]), float(q["opening_d"]), float(q["opening_corner_r"]))
            )
        elif it["part"] in SHAFT:
            holes.append(circ(float(a) - mx, float(b) - my, SHAFT[it["part"]], 32))
    gloss = id == "plate_mixer"
    P.part(
        id,
        NAMES[id],
        "plate",
        dict(
            w=photo(round(x1 - x0, 2), "IFTOP+IFTOP2", "plate between its gaps", 0.3),
            d=photo(round(y1 - y0, 2), "IFTOP+IFTOP2", "plate between its gaps", 0.3),
            h=th,
        ),
        look=dict(type="plate"),
        dims=dict(
            gap_w=photo(0.35, "IFTOP+B018", "dark gap to its neighbours", 0.15),
            corner_r=est(0.3, "corners look sharp on every picture", 0.3),
            openings=drw(len(holes), "M17", "openings cut from the places of the controls", 0),
        ),
        profile=dict(
            kind="flat plate with its openings",
            c="photo",
            src="M17+IFTOP+IFTOP2",
            tol=0.2,
            base="bed in the shell",
            xy=rbox(0, 0, x1 - x0, y1 - y0, 0.3),
            holes=holes,
        ),
        material="clear acrylic, printed from below" if gloss else "thin sheet with a brushed metal look",
        colour=GLOSS if gloss else TOPC,
        finish="high gloss, looks black" if gloss else "brushed dark grey, hairlines run left to right, satin",
        detail=(
            [
                "Clear plate, printed on its underside: black ground, letters, lines and slate field; at a slant the print looks 1.15 mm lower than the surface.",
                "The level lights and the three signs are clear places in this print.",
                "Knobs and caps mirror in it.",
            ]
            if gloss
            else [
                "Brushed hairlines run along the width.",
                "Print on the surface.",
                "The plate runs out to the end of the unit: its 1 mm edge shows there.",
            ]
        ),
        refs=(
            [
                ("B018", "mixer plate, its gap to the deck plates and the slots"),
                ("IFTOP", "all openings with the knobs taken off"),
                ("AMIX", "print"),
                ("B038", "mirror finish at a low angle"),
            ]
            if gloss
            else [
                ("B014" if id.endswith("left") else "B023", "plate close up"),
                ("IFTOP", "all openings with the knobs taken off"),
                ("M17", "outline and print"),
                (
                    "B038" if id.endswith("left") else "AF2",
                    "plate at a low angle" if id.endswith("left") else "right plate on a used unit",
                ),
            ]
        ),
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
        same_as="plate_deck_left (same openings, moved; the tempo field is mirrored)" if id == "plate_deck_right" else None,
    )
    P.place(
        id,
        id,
        photo(mx, "IFTOP+IFTOP2", "middle between its gaps", 0.2),
        photo(my, "IFTOP+IFTOP2", "middle between its gaps", 0.2),
        ZD - th,
        parent="case",
    )

# ---- 10. the rest ----------------------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(
        part="upper shell",
        material="black plastic with brushed hairlines",
        finish="satin, hairlines along the width on the walls and both strips",
        color=BODY,
        src="B038+REARX",
    ),
    dict(part="deck plates", material="brushed dark sheet", finish="hairlines run left to right", color=TOPC, src="B014+B016"),
    dict(
        part="mixer plate", material="clear acrylic, printed black from below", finish="high gloss", color=GLOSS, src="B018+B020"
    ),
    dict(
        part="jog plate", material="black plastic", finish="high gloss with fine turned rings", color="#161617", src="B023+B036"
    ),
    dict(part="jog rim", material="rubber", finish="matt", color="#1c1c1d", src="B036"),
    dict(part="deck keys", material="black plastic with a light bar", finish="satin", color=KEYB, src="B016"),
    dict(part="round keys and CUE keys", material="milky translucent plastic", finish="silky matt", color=KEY, src="B020+B036"),
]
P.io = [
    dict(panel="rear", what="MIC in, mono 6.35 mm, with GAIN knob", count=1, src="M148"),
    dict(panel="rear", what="MAIN OUT, phono pair, level by BOOTH/MAIN switch and LEVEL knob", count=1, src="M148"),
    dict(panel="rear", what="MAIN OUT, 6.35 mm TRS", count=2, src="M148"),
    dict(panel="rear", what="USB 2.0 type B", count=1, src="M148"),
    dict(panel="rear", what="DC 9 to 20 V", count=1, src="REARX"),
    dict(panel="rear", what="security slot", count=1, src="M148"),
    dict(panel="front", what="PHONES, 6.35 mm stereo", count=1, src="M148"),
]
P.gaps = [
    "Size: the manual states none; the 438 x 292 x 44 mm come from three test reports of 2011. The artwork and the photos make the case itself 289.9 mm deep and 44.1 mm high (without feet).",
    "Height above the desk: the drawings put the case 2.5 mm above the desk, one sharp rear photo 1 to 2 mm more, one mirror picture 0.2 to 0.7 mm less. All heights are exact against each other; only the feet may be up to 1 mm off.",
    "Inside: teardown photos show the boards, the jog bearings and the wiring; nothing inside was measured, because it does not show from outside.",
    "Depth of the 12 screw wells and the socket under the knobs and caps are not measured.",
    "The maker's lettering and signs (rear strip, jog plates, rear wall, front wall, underside) are blank zones on purpose.",
]
P.brief = dict(
    summary="Two-channel controller of 2011 in black: brushed deck plates, one gloss mixer plate, two rubber-rimmed jogs with a grooved gloss plate, black keys with light bars, slate printed fields and an orange frame round the cue keys.",
    start_from="native-instruments-traktor-kontrol-s4-mk2: same pot knobs, encoders, wall sockets and rear and front knobs. Not shared: the fader caps, the tempo cap, the jogs, the black keys and the case.",
    new_shapes=[
        "Case: a cap of top, front and rear wall over a tray with sunk end walls, so each end looks like a shallow frame.",
        "Jog: cone rubber rim with 20 sunk ribbed finger fields, grooved gloss plate, low round ring on the deck.",
        "Black keys with a small round top edge and a flush light bar.",
        "Fader caps with leaning long sides, round long top edges and a white line over the top and both ends; saddle-shaped tempo caps.",
    ],
)
P.play = [
    "FX units: DRY/WET and knobs 1 to 3, a key beside each; the first key (power sign) switches the unit or its mode.",
    "FX keys 1 and 2 in each channel send the channel to an effect unit.",
    "GAIN, HI, MID, LOW, CUE and the channel fader: one set for channel A and one for channel B; MAIN LEVEL sets the main output.",
    "SAMPLES sets the level of the sample decks; the ON keys A and B switch them for each side.",
    "BROWSE turns through the library, a push opens a folder; LOAD A and B put the track on the deck.",
    "Loop: MOVE and SIZE encoders (push: ACTIVE and SET), IN and OUT keys.",
    "Keys 1 to 4: cue points (blue), stored loops (green) or samples; SHIFT with a key deletes.",
    "SHIFT, SYNC, CUE, PLAY: transport; the grey words below are the functions with SHIFT (MASTER, back to the start, KEYLOCK).",
    "RESET puts the tempo back; the tempo fader has no notch in the middle in the manual's text.",
    "Front knobs CUE VOL and CUE MIX pop out when pushed; MIC ENGAGE switches the microphone on.",
]
for key, file, note in (
    ("COVER", "work/cam-cover.json", "maker render"),
    ("HERO", "work/cam-hero.json", "real unit"),
    ("INTRO", "work/cam-photo-intro.json", "real unit"),
    ("TOPD", "work/cam-photo-top-d.json", "real unit"),
    ("TOPA", "work/cam-photo-top-a.json", "real unit"),
    ("TOPB", "work/cam-photo-top-b.json", "real unit"),
    ("TOPC", "work/cam-photo-top-c.json", "real unit"),
    ("FRONTP", "work/cam-photo-front.json", "real unit"),
    ("REARP", "work/cam-photo-rear.json", "real unit"),
    ("LEFT", "work/cam-photo-left.json", "real unit"),
    ("RIGHT", "work/cam-photo-right.json", "real unit"),
):
    if os.path.exists(f"{RAW}/{file}"):
        P.camera_file(key, file, note=note)
if os.path.exists(f"{RAW}/work/flat-top.json"):
    P.flat_file("ATOP", "work/flat-top.json", note="maker artwork from straight above")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
