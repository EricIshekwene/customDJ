"""Traktor Kontrol S2 MK2 (2013) packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)
How the numbers were made: two maker renders from straight above (3.2 px per mm) give x and y of all printing; four real units (straight-on photos) agree within 0.3 mm.
The case, the knobs, the caps, the sockets and the whole rear and front lettering proved to be those of the first S2 (2011): its places were laid on the MK2's own pictures
and fall within 0.1 mm on top and within 0.15 mm on the rear and front wall. What is new was measured on MK2 pictures only: jog wheels, FLUX and REMIX, all keys,
the printing and colours of the top, the power words and the underside label. Numbers with the source SIB were taken over from the packet of the first S2.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-s2-mk2"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
MAN = "manual/rukovodstvo_polzovatelya_native_instruments_traktor_kontrol_s2_mk2.pdf"
YA = lambda s: f"photo/yimg_i-img{s}.jpg"

# ---- 1. sources -----------------------------------------------------------------------------------------------------------------------
for key, page, title, tag, tol in (
    ("COVER", 1, "Manual cover: maker render, three-quarter view, 1240 px", "photo", 0.2),
    ("M17", 17, "Manual p.17: whole top with rear sockets and front knobs, artwork true to scale", "drw", 0.2),
    ("M39", 39, "Manual p.39: tempo fader and FLUX key", "drw", 0.3),
    ("M54", 54, "Manual p.54: effect strip, artwork 11.8 px per mm", "drw", 0.15),
    ("M71", 71, "Manual p.71: PHONES and CUE knobs", "drw", 0.3),
    ("M89", 89, "Manual p.89: left deck, artwork true to scale, 6.15 px per mm", "drw", 0.2),
    ("M94", 94, "Manual p.94: whole rear elevation", "drw", 0.3),
    ("M95", 95, "Manual p.95: rear, MIC and OUTPUTS fields", "drw", 0.2),
    ("M96", 96, "Manual p.96: rear, POWER field", "drw", 0.2),
    ("M97", 97, "Manual p.97: right half of the front elevation with the side outlines of knobs, caps and jog", "drw", 0.2),
    ("M100", 100, "Manual p.100: jog wheel and FLUX key from above", "drw", 0.3),
    ("M118", 118, "Manual p.118: mixer, 8.9 px per mm", "drw", 0.3),
    ("M122", 122, "Manual p.122: channel faders and level meters", "drw", 0.3),
    ("M124", 124, "Manual p.124: the three warning lights", "drw", 0.3),
    ("M168", 168, "Manual p.168: sockets and working conditions", None, None),
    ("M169", 169, "Manual p.169: quick reference, what every control does", None, None),
):
    P.source(key, MAN, page=page, title=title, tag=tag, tol=tol)
for key, file, title, tag, tol in (
    ("KA", "photo/korn_238190.jpg", "Maker render: whole top straight on, keys lit, 1424 px", "drw", 0.15),
    ("KB", "photo/korn_238190_1.jpg", "Maker render: whole top straight on, keys not lit, 1500 px", "drw", 0.15),
    (
        "BACKV",
        "photo/djworx_NI_Traktor_Kontrol_S2_MK2_Controller_Backview.png",
        "Maker render: whole rear straight on, 2048 px",
        "drw",
        0.4,
    ),
    (
        "FRONTV",
        "photo/djworx_NI_Traktor_Kontrol_S2_MK2_Controller_Frontview.png",
        "Maker render: whole front straight on, 2048 px",
        "drw",
        0.4,
    ),
    ("LAUNCH", "photo/pcdn_NI_Traktor_Kontrol_S2_MK2.jpg", "Maker's launch picture, lights on", "photo", 0.4),
    (
        "MAC1",
        "photo/pcdn_NI_Traktor_Kontrol_S2_MK2_Macro_01.jpg",
        "Maker's launch photo of a real unit: left deck, keys lit",
        "photo",
        0.4,
    ),
    (
        "MAC2",
        "photo/pcdn_NI_Traktor_Kontrol_S2_MK2_Macro_02.jpg",
        "Maker's launch photo of a real unit: front right corner, keys lit",
        "photo",
        0.4,
    ),
    (
        "MAC3",
        "photo/pcdn_NI_Traktor_Kontrol_S2_MK2_Macro_03.jpg",
        "Maker's launch photo of a real unit: from above and in front, keys and meters lit",
        "photo",
        0.4,
    ),
    (
        "HERO",
        "photo/bonedo_Native_Instruments_Traktor_Kontrol_S2_MK2_1.jpg",
        "Real unit, three-quarter view from the front left, 3239 px",
        "photo",
        0.3,
    ),
    ("D1", "photo/djworx_s2-mk2_1.jpg", "Test unit, three-quarter view", "photo", 0.4),
    ("D2", "photo/djworx_s2-mk2_2.jpg", "Test unit, rear left corner with the effect knobs", "photo", 0.4),
    ("D4", "photo/djworx_s2-mk2_4.jpg", "Test unit, rear: MIC and OUTPUTS fields, 12 px per mm", "photo", 0.15),
    ("D5", "photo/djworx_s2-mk2_5.jpg", "Test unit, rear: lock slot, POWER field and corner, 13 px per mm", "photo", 0.15),
    ("D6", "photo/djworx_s2-mk2_6.jpg", "Test unit, mixer knobs at a low angle", "photo", 0.3),
    ("D7", "photo/djworx_s2-mk2_7.jpg", "Test unit, effect unit 2", "photo", 0.3),
    ("D8", "photo/djworx_s2-mk2_8.jpg", "Test unit, front, PHONES to MIC ENGAGE and corner", "photo", 0.2),
    ("D9", "photo/djworx_s2-mk2_9.jpg", "Test unit, faders and mixer from the front", "photo", 0.4),
    ("D13", "photo/djworx_s2-mk2_13.jpg", "Test unit, left jog wheel at a low angle", "photo", 0.3),
    ("D14", "photo/djworx_s2-mk2_14.jpg", "Test unit, lit keys close up", "photo", 0.3),
    ("SV3", "photo/sonovente_40486-3.jpg", "Real unit from the right and the front, right end", "photo", 0.6),
    ("DECKL", YA("900x1200-17967729318285qibc2o34"), "Used unit, left deck straight on", "photo", 0.3),
    ("DECKR", YA("900x1200-17967729316818dwengy35"), "Used unit, right deck straight on", "photo", 0.3),
    ("MIXR", YA("900x1200-17967729317950fmwbs9580"), "Used unit, mixer straight on", "photo", 0.3),
    ("TOPT", YA("1200x900-17937031338248ypxix335"), "Used unit, whole top", "photo", 0.4),
    ("TOPON", YA("900x1200-17871039655754uquk9x14905"), "Used unit, whole top, keys lit", "photo", 0.4),
    ("TOPOFF", YA("900x1200-17871039655944g7zgdj14905"), "Used unit, whole top, keys not lit", "photo", 0.4),
    ("MIXK", YA("1200x900-17944705695031xvrfx735"), "Used unit, mixer knobs close up", "photo", 0.4),
    (
        "FXC",
        YA("1200x1200-17957263819353245mr2rc29"),
        "Used unit, rear left corner, one knob off: bare shaft, end frame",
        "photo",
        0.4,
    ),
    ("LFRONT", YA("1200x900-17944705696460kfa2xq35"), "Used unit, front left corner", "photo", 0.4),
    ("FRONTR", YA("1200x900-179447056957144i1ruf35"), "Used unit, front right part", "photo", 0.4),
    ("LEND", YA("1200x900-17944705697228mz5tvk35"), "Used unit, left end", "photo", 0.5),
    ("REND", YA("1200x900-179447056993755pyltj35"), "Used unit, right end", "photo", 0.5),
    ("FRONTP", YA("1200x900-17871039656110e101sy14905"), "Used unit, whole front", "photo", 0.5),
    ("REARP", YA("1200x900-17871039656446qsq6kw14905"), "Used unit, whole rear", "photo", 0.5),
    ("BOTTOM", YA("1200x900-17871039656767nupnix14905"), "Used unit, whole underside straight on", "photo", 0.8),
    ("BOTTOM2", YA("1200x900-17944705700086e2nf6l35"), "Second used unit, whole underside", "photo", 0.8),
    ("LABEL", YA("1200x900-178710396569179b5hhl14905"), "Used unit, rating label, foot and screw well close up", "photo", 0.4),
):
    P.source(key, file, title=title, tag=tag, tol=tol)
P.source(
    "DJTT",
    url="https://djtechtools.com/2013/10/22/review-traktor-kontrol-s4-mk2-and-s2-mk2/",
    title="Test report by DJ TechTools: 17.2 x 12.1 x 2.6 in, 5.7 lb (2.6 kg)",
    kind="page",
)
P.source(
    "SIB",
    url="https://docs.native-instruments.com/pdf-guides/TRAKTOR_KONTROL_S2_MK1_Manuals.zip",
    title="Packet of the first Traktor Kontrol S2 (2011) and its manual: same case, knobs, caps and sockets, proved on MK2 pictures",
    kind="manual",
    tag="photo",
    tol=0.3,
)

# ---- 2. body --------------------------------------------------------------------------------------------------------------------------
W = tp(438, "SIB", "43.8 cm in the test reports of the first S2, whose case it shares; 17.2 in (437 mm) in the test of the MK2")
D = drw(
    289.9,
    "M17+KA+SIB",
    "outline of the top at the scale of the 438 mm; the two renders give 290.2 to 290.9; the published 307 mm count sockets and popped-out knobs",
    0.8,
)
FOOT = drw(2.5, "SIB+LEND", "lowest ridge of the underside above the desk", 1.0)
ZD = drw(
    46.62,
    "SIB+D5+D8",
    "deck face above the desk, from the first S2 with the same case; the wall heights agree on the MK2 photos",
    1.0,
)
zd = float(ZD)
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S2 MK2",
    maker="Native Instruments GmbH",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2013, "DJTT", "test of October 2013"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
BODY, TOPC, GLOSS = "#19191b", "#29292b", "#0a0a0c"
P.body(
    W,
    D,
    ZD,
    FOOT,
    corner_r=est(0.6, "corners look sharp from above on every picture", 0.4),
    published=dict(
        width_mm=tp(436.9, "DJTT", "17.2 in"),
        depth_mm=tp(307.3, "DJTT", "12.1 in, with sockets and popped-out front knobs"),
        height_mm=tp(66.0, "DJTT", "2.6 in, with feet and knobs"),
        weight_kg=tp(2.6, "DJTT", "5.7 lb"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=FOOT,
        deck_plate_above_desk_mm=ZD,
        overall_height_mm=ZD + photo(21.1, "SIB+D4", "white rib of the knobs above the deck", 0.3),
    ),
    feet=dict(count=4, shape="square", centres_mm=[[43.6, 36.4], [394.4, 36.4], [43.6, 253.6], [394.4, 253.6]]),
    engine=dict(
        body_color=BODY,
        face_color=BODY,
        top_color=TOPC,
        legend_color="#e8eaec",
        legend_dim_color="#8d9095",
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
    power="15 V DC, 1.2 A, or the USB bus with dimmed lights",
    weight_kg=tp(2.6, "DJTT"),
    audio="2 out, 1 microphone in",
    jog="touch sensitive aluminium plate",
)
P.check("overall width", W, 436.9, "DJTT", 0.5)
P.check("depth from the phono sockets (5.0 mm) to the popped-out front knobs (9.2 mm)", float(D) + 14.2, 307.3, "DJTT", 1.5)
P.check("overall height with feet and knobs", ZD + 20.56, 66.0, "DJTT", 2.5)
P.check(
    "width to depth of the maker's artwork (manual p.17)",
    drw(1.5005, "M17", "outline of the top in pixels", 0.006),
    438 / 289.9,
    "SIB",
    1.0,
)

# ---- 3. knobs, caps, keys, jog wheel ----------------------------------------------------------------------------------------------------
BLACK, KEY, INK, DKEY = "#19191a", "#e4e8ee", "#26262a", "#e3e3d8"
WHITE, LEG, ORANGE, CYAN, DIM = "#eceef0", "#eceef0", "#e8632c", "#62c4dc", "#94979b"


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


# the pot knob, the GAIN and the loop encoder are the parts of the first S2; proved on the MK2 photos (overlays of D4, D13 and HERO)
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
    ("knob_small", "Potentiometer knob (EQ, effects, MAIN LEVEL)", "#f2f2f2", "MIXK", "white"),
    ("knob_remix", "REMIX knob", "#e2602c", "MIXK", "orange"),
):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=photo(14.9, "D4+M17", "skirt", 0.3),
            h=photo(20.56, "COVER+D5", "top face above its panel", 0.3),
            top_dia=photo(8.5, "COVER+D4", "flat top", 0.3),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
        dims=dict(
            body_dia_bottom=photo(11.8, "D4", "at 5.7 mm", 0.3),
            body_dia_top=photo(10.6, "D4+COVER", "shoulder at 19.6 mm", 0.3),
            gap_under_skirt=photo(0.4, "D6", "skirt underside above the panel", 0.3),
            pointer_top=photo(21.1, "D6", "top of the rib", 0.3),
            pointer_w=photo(1.0, "MIXK", "rib", 0.15),
            flute_count=photo(12, "D6", "grooves", 0),
            ring_print_outer_dia=drw(18.0, "M54+M17", "printed ring round the knob", 0.1),
        ),
        profile=dict(
            kind=f"turned, 12 grooves, {note} rib",
            c="photo",
            src="D4+D5+COVER",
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
            range_deg=drw(300, "M54", "ends of the printed ring", 6),
            detent="middle position, on every knob whose ring has a small notch at the rear",
        ),
        mount="push fit on a black plastic shaft with a slit",
        refs=[
            ("D6", "knobs at a low angle"),
            ("D5", "side outline on the effect strip"),
            (src2, "from straight above"),
            ("FXC", "knob in the hand, bare shafts"),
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
        dia=photo(15.0, "D4+M17", "skirt", 0.3),
        h=photo(15.6, "D4+COVER", "top above the mixer plate", 0.6),
        ring_dia=drw(17.9, "KB", "printed ring", 0.15),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color=BLACK, ribs=12),
    dims=dict(
        gap_under_skirt=photo(1.7, "D6", "skirt underside above the plate, the bright shaft shows", 0.5),
        body_dia_bottom=photo(11.7, "D4", "at 6 mm", 0.3),
        body_dia_top=photo(11.0, "D4", "at 15 mm", 0.3),
        flute_count=photo(12, "MIXK", "counted", 0),
        dish_dia=photo(8.8, "D4", "raised rim of the dished top", 0.4),
        dish_depth=est(0.5, "shallow bowl on the close-up", 0.3),
    ),
    profile=dict(
        kind="turned, 12 grooves, dished top",
        c="photo",
        src="D4+MIXK",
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
        ("MIXK", "both GAIN knobs from straight above"),
        ("D4", "outline over the rear edge"),
        ("D13", "GAIN knob and its ring at a low angle"),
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
        dia=photo(18.9, "D8+COVER", "skirt", 0.2),
        h=drw(15.6, "M97", "top above the deck in the front elevation; photos give 15.0 to 15.9", 0.5),
        ring_dia=drw(22.05, "M17+M89", "printed ring, outer edge; 21.9 round BROWSE", 0.15),
    ),
    look=dict(type="encoder", style="large encoder_large fluted", cap_color=BLACK, body_color=BLACK, ribs=16),
    dims=dict(
        gap_under_skirt=photo(2.15, "D8", "skirt underside above the panel", 0.4),
        skirt_top=photo(3.9, "D8", "upper edge of the straight skirt", 0.4),
        body_dia_bottom=photo(15.6, "D8", "at 6.5 mm", 0.3),
        body_dia_top=photo(14.9, "D8", "at 15.2 mm", 0.3),
        shaft_dia=photo(6.0, "D8", "bright shaft under the skirt", 0.3),
        flute_count=drw(16, "KB+M17", "grooves, counted by their rhythm round the knob", 0),
        dish_dia=photo(12.4, "DECKL", "edge of the dished top", 0.4),
        dish_depth=est(0.6, "shallow bowl on the close-ups", 0.3),
    ),
    profile=dict(
        kind="turned, 16 grooves, dished top",
        c="photo",
        src="D8+M97",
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
        ("DECKL", "both loop encoders from above"),
        ("LFRONT", "loop encoder from the side"),
        ("D8", "side outline over the front edge"),
        ("M97", "side view"),
        ("MIXK", "BROWSE close up"),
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
    src="MIXR+HERO+FRONTR",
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
                w=photo(20.0, "MIXR+HERO", "long side at the foot", 0.2),
                d=photo(11.1, "MIXR+FRONTR", "short side at the foot", 0.3),
                h=drw(14.9, "M97", "top above the plate in the front elevation; B018 gives the same", 0.3),
                color="#111113",
                line=True,
                line_color="#e9edf2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            top_w=photo(18.85, "MIXR", "long side at the top", 0.2),
            top_d=photo(8.4, "MIXR", "short side at the top, where the rounding begins", 0.3),
            top_flat_d=photo(5.8, "FRONTR", "flat part of the top", 0.5),
            edge_r=photo(1.5, "FRONTR+SIB", "round long top edges; the short ones are sharp", 0.4),
            foot_above_plate=photo(1.3, "MIXR", "gap under the cap", 0.3),
            line_w=photo(1.16, "MIXR", "white line", 0.1),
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
            ("MIXR", "all three caps from above"),
            ("FRONTR", "caps seen from the front"),
            ("M97", "height"),
            ("LFRONT", "cap from the side"),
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
            w=photo(17.0, "DECKL+M17", "across", 0.4),
            d=photo(16.0, "LFRONT+LEND", "along the slot", 0.4),
            h=photo(14.7, "LFRONT+M97", "top of the ridge above the deck plate", 0.4),
            color="#141415",
            line=True,
            line_color="#e9edf2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        foot_above_plate=photo(1.1, "LFRONT", "gap under the cap", 0.4),
        ridge_d=photo(7.1, "LFRONT", "flat ridge", 0.3),
        line_w=photo(1.28, "LFRONT", "white line", 0.15),
    ),
    profile=dict(
        kind="saddle: hollow front and rear faces, flared feet",
        c="photo",
        src="LFRONT+LEND",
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
        ("DECKL", "from straight above"),
        ("LFRONT", "side outline"),
        ("LEND", "side outline on a used unit"),
        ("M97", "height"),
        ("DECKR", "cap at the right deck"),
    ],
    build=["Extrude the saddle outline 17 mm.", "White line 1.28 mm wide over the ridge and down both ends."],
    unknown=["socket under the cap"],
)
# ---- keys -----------------------------------------------------------------------------------------------------------------------------------------
KH = photo(
    2.1,
    "D1+MAC3+LEND",
    "top of the key above the deck plate: height sweep on two solved photos, 1.8 to 2.2 from the printed words",
    0.3,
)
KI = [[0, 0], [0, 1.35], [0.12, 1.75], [0.4, 2.0], [0.8, 2.1]]  # side of every milky key: [how far the side moves in, height]


def key(id, name, w, d, ow, od, src, refs, light, detail, corner=0.9, h=KH, inset=KI, **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h, corner_r=photo(corner, "DECKL+KB", "corner of the key seen from above", 0.3)),
        look=dict(type="button", style="rect lit_full", cap_color=DKEY),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=photo(1.1, "DECKL", "corner of the opening", 0.3),
            top_edge_r=photo(0.6, "D14+HERO", "round top edge", 0.3),
        ),
        profile=dict(kind="slab with a round top edge", c="photo", src="D1+MAC3+MAC1", tol=0.3, base="its plate", inset=inset),
        material="translucent milky plastic, silicone-like",
        colour=DKEY,
        finish="silky matt, milky; dark printed word",
        light=light,
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        refs=refs,
        build=[
            "Rounded slab with a round top edge.",
            "Print the dark word on top.",
            "Emission through the whole body: top and sides glow.",
        ],
        unknown=["how deep the key goes under the plate"],
        **kw,
    )


key(
    "key_transport",
    "Large key (1 to 4, SHIFT, SYNC, CUE, PLAY)",
    drw(18.6, "KB+DECKL", "key", 0.3),
    drw(15.4, "KB+DECKL", "key", 0.3),
    photo(19.03, "SIB+DECKL", "opening", 0.2),
    photo(16.06, "SIB+DECKL", "opening", 0.2),
    "KB",
    [
        ("KB", "plan"),
        ("DECKL", "from straight above, not lit"),
        ("D14", "lit keys close up"),
        ("MAC1", "sides glow as well"),
        ("HERO", "key sides"),
    ],
    dict(
        colour="any colour: SHIFT white, SYNC orange, CUE blue, PLAY green, 1 to 4 by the kind of cue point or sample",
        where="the whole key, top and sides",
        off="milky grey-white, slightly green-yellow",
    ),
    [
        "Full-face milky key; the dark word stays dark when it is lit.",
        "SHIFT carries a black box with a clear word: the light shines through the letters.",
    ],
)
key(
    "key_loop",
    "Loop key (IN, OUT)",
    drw(18.6, "KB+DECKL", "key", 0.3),
    drw(10.4, "KB+DECKL", "key", 0.3),
    photo(18.96, "SIB+DECKL", "opening", 0.2),
    photo(11.06, "SIB+DECKL", "opening", 0.2),
    "KB",
    [("KB", "plan"), ("DECKL", "from straight above, not lit"), ("D13", "key at a low angle"), ("MAC1", "lit green")],
    dict(colour="green", where="the whole key, top and sides", off="milky grey-white"),
    ["Full-face milky key with a dark word."],
)
key(
    "key_cue",
    "Headphone CUE key",
    drw(18.55, "KB+MIXR", "key", 0.2),
    drw(10.4, "KB+MIXR", "key", 0.2),
    photo(19.2, "MIXR+SIB", "opening", 0.3),
    photo(11.15, "MIXR+SIB", "opening", 0.3),
    "KB",
    [("KB", "plan"), ("MIXR", "not lit"), ("D9", "at a low angle"), ("KA", "lit")],
    dict(colour="#ffa040", where="the whole key", off="milky white"),
    ["Same milky plastic as the deck keys; lit it glows orange-white and the word stays dark."],
)
RH = photo(
    1.3, "D4+M97+D5", "top of the face above the plate; 1.06 on B027, 1.1 in the front elevation, 1.6 on the cover render", 0.4
)
rr, rf, rt = 4.12, 3.45, float(RH)
P.part(
    "key_round",
    "Round key (effects, FX assign, REMIX ON, LOAD, FLUX)",
    "button",
    dict(dia=photo(8.24, "D7+MIXK", "black collar", 0.15), h=RH),
    look=dict(type="button", style="round_icon", light="#ffa040", hole_dia=9.5, cap_color=KEY),
    dims=dict(
        opening_dia=drw(9.5, "M17+M54", "hole in the plate, a dark gap shows round the collar", 0.15),
        face_dia=photo(6.9, "D7+DECKL+MIXK", "milky face, 13 keys measured", 0.3),
        collar_h=photo(rt - 0.25, "LFRONT", "black collar", 0.4),
        shoulder_r=photo(0.5, "D13", "round shoulder of the collar", 0.3),
    ),
    profile=dict(
        kind="black collar with a milky face",
        c="photo",
        src="D7+DECKL+MIXK",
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
        "The first key of each effect unit carries the dark power sign, the FX assign keys dark figures 1 and 2, the REMIX ON and LOAD keys dark letters A and B, the FLUX keys a dark bent arrow; the others are blank."
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "key over a tact switch", 0.3)),
    refs=[
        ("D7", "four effect keys from straight above"),
        ("MIXK", "FX assign and REMIX ON keys close up"),
        ("DECKL", "FLUX key from above"),
        ("D13", "effect and mixer keys at a low angle"),
        ("M54", "plan"),
    ],
    build=["Black collar with a small round shoulder.", "Milky face let into it, nearly flat.", "Only the face glows."],
    unknown=["how deep it goes under the plate"],
)
# ---- jog wheel ------------------------------------------------------------------------------------------------------------------------------------
JX, JY = {
    "left": photo(76.1, "D1+LAUNCH+M17", "centre: circles fitted on 7 solved photos", 0.3),
    "right": photo(362.1, "D1+LAUNCH+DECKR", "centre: circles fitted on 7 solved photos", 0.3),
}, photo(120.7, "D1+LAUNCH+M17", "centre: circles fitted on 7 solved photos", 0.3)
JT = photo(
    17.6,
    "D1+D13+LAUNCH",
    "top of the aluminium plate above the deck plate: circles fitted on solved photos give 17.4 for the edge, 17.9 for the sign",
    0.3,
)
RINGO = [[59.7, 0], [63.08, 0], [63.0, 0.25], [60.3, 2.9], [59.7, 2.9], [59.7, 0]]
P.part(
    "jog_ring",
    "Jog wheel, silver ring on the deck plate",
    "ring",
    dict(
        dia=photo(126.17, "D1+LAUNCH+DECKR", "outer edge: 126.3 fitted on 7 solved photos, 125.9 in the artwork", 0.4),
        h=photo(2.9, "D13+D1", "upper inner edge above the deck plate", 0.5),
    ),
    look=dict(type="ring"),
    dims=dict(
        top_dia=photo(120.6, "D13+M100", "upper, inner edge", 0.6),
        opening_dia=est(124.5, "hole in the plate, hidden under the ring", 1.5),
    ),
    profile=dict(kind="low cone: it leans up to the wheel", c="photo", src="D13+D1", tol=0.4, base="deck plate", rz=RINGO),
    material="aluminium, or plastic with a metal coat",
    colour="#c3cbd1",
    finish="satin silver",
    refs=[("D13", "ring at a low angle"), ("DECKR", "ring from straight above"), ("M100", "plan"), ("MAC1", "ring close up")],
    build=["Revolve the low cone.", "Satin metal."],
    unknown=["whether it is solid metal"],
)
RIM = [[0, 2.7], [59.0, 2.7], [59.5, 3.0], [59.5, 3.5], [47.75, 16.9], [47.3, 17.4], [46.95, 17.3], [46.9, 15.6], [0, 15.6]]
P.part(
    "jog_rim",
    "Jog wheel, rubber rim",
    "jog",
    dict(
        dia=photo(119.0, "D1+D13", "widest edge", 0.6),
        top_dia=photo(94.6, "D1+D13", "upper edge round the plate", 0.5),
        h=photo(17.4, "D1+D13", "upper edge above the deck plate", 0.4),
    ),
    look=dict(
        type="jog_wheel", style="scalloped rubber", top_finish="metal", top_color="#9b9b9d", rim_color="#1c1c1d", scallops=20
    ),
    dims=dict(
        field_count=drw(20, "M100+DECKR", "finger fields, 18 degrees apart, one at the rear, one in front", 0),
        ribs_per_field=photo(9, "D13", "upright ribs in each field", 1),
        gap_to_ring=photo(0.6, "D13", "dark gap between ring and rim", 0.3),
    ),
    profile=dict(kind="cone with finger fields", c="photo", src="D1+D13+DECKR", tol=0.4, base="deck plate", rz=RIM),
    material="rubber",
    colour="#1c1c1d",
    finish="matt black",
    refs=[("D13", "rim at a low angle"), ("DECKR", "rim from straight above"), ("HERO", "whole wheel"), ("M100", "plan")],
    build=["Revolve the outline.", "20 sunk finger fields round the slope, each with about 9 upright ribs and round corners."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
P.part(
    "jog_plate",
    "Jog wheel, aluminium plate",
    "jog",
    dict(
        dia=photo(93.0, "D1+D13", "outer edge of the bright bevel", 0.5),
        h=photo(2.0, "D13", "from the floor of the rim to the top", 0.6),
    ),
    look=dict(type="jog_plate"),
    dims=dict(
        top_dia=photo(91.6, "D13+DECKR", "flat face", 0.5),
        bevel=photo(0.7, "D13", "bright polished edge", 0.3),
        logo_dia=photo(36.9, "D1+LAUNCH+TOPOFF", "outer edge of the white sign on 7 solved photos (the artwork draws 35.1)", 0.4),
    ),
    profile=dict(
        kind="disc with a polished bevel",
        c="photo",
        src="D13+DECKR",
        tol=0.4,
        base="15.6 mm above the deck plate",
        rz=[[0, 0], [46.5, 0], [46.5, 1.3], [45.8, 2.0], [0, 2.0]],
    ),
    material="aluminium",
    colour="#a5a6a8",
    finish="spun metal: circular hairlines with bright fans of light, polished bevel",
    detail=[
        "Touch sensitive: the plate moves a very small way down when it is pressed.",
        "The white sign in the middle is the maker's TRAKTOR logo: a blank zone of 37 mm; the middle of the sign shows bare metal.",
    ],
    refs=[("D13", "plate at a low angle"), ("DECKR", "plate from straight above"), ("MAC1", "plate close up"), ("M100", "plan")],
    build=["Flat disc with a polished 0.7 mm bevel.", "Circular brushed texture (anisotropic)."],
    motion=dict(
        kind="rotate and press", axis="z", range_deg=None, travel_mm=est(0.3, "the manual calls the movement very tiny", 0.3)
    ),
)
# ---- lights ---------------------------------------------------------------------------------------------------------------------------------------
P.part(
    "led_alert",
    "Warning sign light: triangle with !",
    "led",
    dict(
        w=drw(4.3, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        d=drw(3.95, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        h=est(0.03, "clear sign in the printed plate, flush", 0.1),
    ),
    look=dict(type="led", light="#e4ecf0"),
    light=dict(colour="orange-red when lit", where="the sign", off="white sign"),
    material="clear sign in the printed acrylic plate",
    colour="#e4e6ea",
    finish="gloss, flush with the plate",
    refs=[("M124", "plan and shape"), ("MIXR", "signs switched off"), ("D9", "signs lit"), ("MAC3", "signs lit")],
    profile=dict(
        kind="flat sign, its true outline",
        c="drw",
        src="M124",
        tol=0.15,
        solids=[
            {
                "xy": [
                    [-0.09, 0.81],
                    [-0.23, 0.95],
                    [-0.23, 1.02],
                    [-0.12, 1.19],
                    [0.02, 1.19],
                    [0.12, 1.12],
                    [0.16, 0.95],
                    [0.02, 0.81],
                ],
                "h": 0.03,
            },
            {
                "xy": [
                    [-0.23, -0.46],
                    [-0.26, 0.21],
                    [-0.19, 0.35],
                    [-0.19, 0.53],
                    [-0.12, 0.6],
                    [0.09, 0.6],
                    [0.16, 0.49],
                    [0.16, -0.21],
                    [0.23, -0.42],
                ],
                "h": 0.03,
            },
            {
                "xy": [
                    [-0.12, -1.96],
                    [-0.26, -1.82],
                    [-0.3, -1.68],
                    [-1.18, -0.18],
                    [-1.25, 0.04],
                    [-1.81, 0.95],
                    [-2.02, 1.44],
                    [-2.12, 1.54],
                    [-2.12, 1.93],
                    [2.05, 1.93],
                    [2.12, 1.82],
                    [2.12, 1.65],
                    [1.11, -0.14],
                    [1.04, -0.35],
                    [0.93, -0.46],
                    [0.86, -0.67],
                    [0.61, -1.02],
                    [0.54, -1.23],
                    [0.44, -1.33],
                    [0.26, -1.75],
                    [0.09, -1.96],
                ],
                "h": 0.03,
                "holes": [
                    [
                        [-0.09, -1.23],
                        [0.12, -1.16],
                        [0.65, -0.11],
                        [0.75, 0.0],
                        [0.96, 0.46],
                        [1.53, 1.4],
                        [1.53, 1.51],
                        [1.46, 1.58],
                        [-1.49, 1.58],
                        [-1.56, 1.51],
                        [-1.53, 1.3],
                        [-1.42, 1.19],
                        [-0.93, 0.21],
                        [-0.82, 0.11],
                        [-0.79, -0.04],
                    ]
                ],
            },
        ],
    ),
    build=["Emissive sign flush with the mixer plate; the outline is in the profile."],
)
P.part(
    "led_usb",
    "USB sign light",
    "led",
    dict(
        w=drw(5.05, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        d=drw(4.0, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        h=est(0.03, "clear sign in the printed plate, flush", 0.1),
    ),
    look=dict(type="led", light="#e4ecf0"),
    light=dict(colour="orange-red when lit", where="the sign", off="white sign"),
    material="clear sign in the printed acrylic plate",
    colour="#e4e6ea",
    finish="gloss, flush with the plate",
    refs=[("M124", "plan and shape"), ("MIXR", "signs switched off"), ("D9", "signs lit"), ("MAC3", "signs lit")],
    profile=dict(
        kind="flat sign, its true outline",
        c="drw",
        src="M124",
        tol=0.15,
        solids=[
            {
                "xy": [
                    [-2.53, -0.14],
                    [-2.56, 0.07],
                    [-2.49, 0.14],
                    [-1.09, 0.14],
                    [-0.88, 0.39],
                    [-0.85, 0.56],
                    [-0.53, 1.05],
                    [-0.07, 1.51],
                    [0.31, 1.68],
                    [0.56, 1.68],
                    [0.73, 1.96],
                    [1.54, 1.96],
                    [1.58, 1.12],
                    [0.73, 1.09],
                    [0.7, 1.26],
                    [0.59, 1.37],
                    [0.52, 1.37],
                    [0.17, 1.19],
                    [-0.25, 0.77],
                    [-0.53, 0.25],
                    [-0.42, 0.14],
                    [1.51, 0.14],
                    [1.58, 0.21],
                    [1.61, 0.42],
                    [1.72, 0.46],
                    [2.38, 0.07],
                    [2.35, -0.14],
                    [1.72, -0.53],
                    [1.61, -0.49],
                    [1.58, -0.28],
                    [1.51, -0.21],
                    [1.33, -0.18],
                    [-1.2, -0.18],
                    [-1.37, -0.25],
                    [-1.37, -0.46],
                    [-1.16, -0.84],
                    [-0.88, -1.12],
                    [-0.64, -1.26],
                    [-0.32, -1.37],
                    [0.28, -1.4],
                    [0.59, -1.12],
                    [1.01, -1.16],
                    [1.22, -1.47],
                    [1.22, -1.65],
                    [1.15, -1.79],
                    [0.91, -2.0],
                    [0.63, -2.0],
                    [0.28, -1.72],
                    [-0.64, -1.68],
                    [-0.85, -1.54],
                    [-0.95, -1.54],
                    [-1.48, -1.05],
                    [-1.76, -0.56],
                    [-1.79, -0.39],
                    [-1.97, -0.21],
                    [-2.42, -0.21],
                ],
                "h": 0.03,
            }
        ],
    ),
    build=["Emissive sign flush with the mixer plate; the outline is in the profile."],
)
P.part(
    "led_mic",
    "Microphone sign light",
    "led",
    dict(
        w=drw(3.75, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        d=drw(3.8, "M124", "sign as drawn, scaled by the distance of the three signs", 0.15),
        h=est(0.03, "clear sign in the printed plate, flush", 0.1),
    ),
    look=dict(type="led", light="#e4ecf0"),
    light=dict(colour="orange-red when lit", where="the sign", off="white sign"),
    material="clear sign in the printed acrylic plate",
    colour="#e4e6ea",
    finish="gloss, flush with the plate",
    refs=[("M124", "plan and shape"), ("MIXR", "signs switched off"), ("D9", "signs lit"), ("MAC3", "signs lit")],
    profile=dict(
        kind="flat sign, its true outline",
        c="drw",
        src="M124",
        tol=0.15,
        solids=[
            {
                "xy": [
                    [0.52, 0.21],
                    [-0.28, -0.6],
                    [-0.49, -0.6],
                    [-1.86, 1.12],
                    [-1.93, 1.26],
                    [-1.93, 1.75],
                    [-1.83, 1.82],
                    [-1.37, 1.79],
                    [-0.11, 0.74],
                    [0.35, 0.42],
                ],
                "h": 0.03,
            },
            {
                "xy": [
                    [0.66, -1.96],
                    [0.24, -1.82],
                    [-0.07, -1.51],
                    [-0.04, -1.3],
                    [-0.21, -1.16],
                    [-0.21, -0.84],
                    [0.56, -0.04],
                    [0.73, 0.07],
                    [0.87, 0.07],
                    [1.01, -0.04],
                    [1.05, -0.18],
                    [1.26, -0.07],
                    [1.61, -0.35],
                    [1.75, -0.63],
                    [1.79, -0.98],
                    [1.75, -1.26],
                    [1.47, -1.68],
                    [1.22, -1.86],
                    [0.87, -1.96],
                ],
                "h": 0.03,
            },
        ],
    ),
    build=["Emissive sign flush with the mixer plate; the outline is in the profile."],
)
P.part(
    "meter_channel",
    "Level meter, 5 lights",
    "led",
    dict(
        w=drw(1.33, "M17+KB", "one bar", 0.1),
        d=drw(33.18, "M17+KB", "whole row", 0.2),
        h=est(0.03, "lit windows in the gloss plate, flush", 0.1),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        led_d=drw(5.02, "M17+KB", "one bar", 0.1),
        led_pitch=drw(7.04, "M17+KB", "from bar to bar", 0.05),
        leds_below_window_top=est(-0.02, "seen through the plate, flush", 0.1),
    ),
    light=dict(colour="blue, the rear one orange (clipping)", count=5, off="pale lilac-grey bars"),
    material="clear windows in the printed acrylic plate",
    colour="#a9a9b8",
    finish="gloss, flush with the plate",
    refs=[("M118", "meter lit"), ("KB", "plan"), ("MIXR", "meter switched off"), ("MAC3", "meter lit blue")],
    build=["5 emissive bars 7.04 mm apart, flush with the mixer plate."],
)

# ---- 4. case pieces: upper shell, bottom tray, three let-in plates ----------------------------------------------------------------------------
CX, CY = float(W) / 2, float(D) / 2
SPL = drw(
    10.9, "M94+M97+LEND", "joint between the upper shell and the tray above the desk (10.8 at the rear, 11.0 at the front)", 0.3
)
sp = float(SPL)
yz = lambda L: [[round(y - CY, 2), round(z, 2)] for y, z in L]
bend = lambda cy, cz, a, b, a0, a1, n=7: [
    (cy + a * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + b * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
WALL_R, WALL_F, ROOF = (
    photo(2.7, "LEND+SIB", "rear wall, seen at its end", 0.4),
    photo(2.5, "LEND+REND", "front wall, seen at its end", 0.4),
    photo(3.5, "LEND+REND", "from the deck face to the lower edge of the top at the end", 0.5),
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
    1.5,
    "FXC+LEND+REND",
    "from the outer edge to the end wall, read from the dark step inside the frame on three solved photos: 1.2 to 2.1; the first S2 has 5.3 here",
    0.6,
)
TP = photo(
    2.73,
    "MIXK+TOPOFF+KB",
    "the words of the mixer look 1.15 mm deeper than the surface: clear acrylic of 2.7 mm printed from below",
    0.3,
)
TD = photo(1.0, "LEND+REND+LFRONT", "edge of the deck plate at the end of the unit", 0.3)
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
RW = "D4+D5"
rx_ = lambda v: photo(v, RW, "flattened photos tied to the rear elevation; two real units agree within 0.05 mm", 0.15)
rz_ = lambda v: photo(v, RW, "flattened photos tied to the rear elevation", 0.25)
fx_ = lambda v: photo(v, "D8+M97", "flattened photo tied to the front elevation", 0.2)
fz_ = lambda v: photo(v, "D8+M97", "flattened photo tied to the front elevation", 0.3)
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
        rear_rim_d=drw(12.5, "M17+KB", "strip between the rear edge and the plates, level with them", 0.2),
        front_rim_d=drw(10.5, "M17+KB", "strip in front of the plates, up to the round front edge", 0.3),
        rear_edge_r=photo(3.4, "LEND+D5", "round upper edge at the rear: 4.2 deep, 2.9 high", 0.6),
        front_edge_r=photo(3.2, "LEND+LFRONT", "round upper edge at the front: 4.2 deep, 2.5 high", 0.6),
        groove_z=photo(42.72, "D4+D5+LEND", "middle of the fine groove under the round rear edge, 0.55 high, 0.3 deep", 0.3),
        front_groove_z=drw(42.9, "M97", "middle of the groove under the round front edge, 1 mm high", 0.4),
        plate_bed_depth=TD,
        mixer_bed_depth=TP,
    ),
    profile=dict(
        kind="end outline pulled along the width, with the beds of the plates, the slots and the wall openings",
        c="photo",
        src="LEND+REND+M94+M97",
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
        ("LEND", "end frame, round edges, joint"),
        ("LFRONT", "front edge, front wall and end frame close up"),
        ("BACKV", "whole rear wall"),
        ("M97", "front elevation"),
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
        plane_above_desk=ZD - photo(42.8, "LEND+BOTTOM", "flat underside below the deck face", 0.4),
        end_wall_sunk=SUNK,
        end_wall_thickness=ET,
        end_wall_h=photo(36.1, "LEND+REND", "visible height of the sunk end wall in its frame", 0.6),
        end_wall_d=photo(284.7, "LEND+REND", "visible length of the sunk end wall", 0.6),
        floor=photo(3.2, "LEND+REND", "tray floor, seen at its end", 0.6),
        fold_h=photo(1.3, "LEND+LABEL", "two raised folds across the whole width at y 53.6 and 236.6", 0.3),
        screw_well_dia=photo(7.6, "BOTTOM+BOTTOM2", "12 round wells", 0.6),
        screw_well_depth=WELL,
        edge_bevel_deg=photo(15, "LEND+REND", "the underside rises to the front and the rear edge", 3),
    ),
    profile=dict(
        kind="end outline pulled along the width, two sunk end walls, screw wells",
        c="photo",
        src="LEND+REND+BOTTOM",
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
        "The tray slides between the front and the rear wall of the shell and carries both end walls; these stand only 1.5 mm behind the edge, so each end looks like a flat panel in a thin frame.",
        "The maker's sign is pressed into the middle of each end wall (y 126 to 163, 11 to 34 mm above the desk): a blank zone.",
        "Seen from the end the underside rises before the front and the rear edge like the bottom of a boat.",
        "Two raised folds run across the whole width at y 53.6 and 236.6, two low steps at y 21 and 269: the bands between them carry the feet.",
        "12 screw wells; a round warranty sticker covers the one in the middle of the left side.",
        "The maker's sign is pressed into the middle: a blank zone.",
    ],
    refs=[
        ("BOTTOM", "whole underside"),
        ("BOTTOM2", "all screw places marked"),
        ("LEND", "outline from the end"),
        ("REND", "outline from the end"),
        ("LABEL", "folds, foot and screw well close up"),
    ],
    build=[
        "Pull the end outline 438 mm along the width.",
        "Set the two end walls 1.5 mm behind the ends.",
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
        w=photo(30.5, "BOTTOM+M94", "along the width", 0.4),
        d=photo(31.0, "BOTTOM", "front to rear", 0.6),
        h=photo(3.8, "LEND+M94", "from the flat underside to the desk", 0.8),
    ),
    look=dict(type="foot"),
    dims=dict(
        hole_dia=photo(5.6, "BOTTOM+LABEL", "hole for the screw in the middle", 0.5),
        corner_r=photo(0.6, "LABEL", "corner", 0.4),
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
        ("LABEL", "foot with its screw close up"),
        ("BOTTOM2", "whole underside, 4000 px"),
        ("M94", "side view from behind"),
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
        refs=[("LABEL", "screw in its well" if id == "case_screw" else "hole of the foot"), ("BOTTOM", "places")],
        build=["Pan head with a cross recess."],
        unknown=["thread"],
        standard="screw_pan_phillips_iso7045",
    )
P.part(
    "rating_label",
    "Rating label under the unit",
    "label",
    dict(w=photo(97.8, "BOTTOM+LABEL", "label", 1.0), d=photo(46.6, "BOTTOM+LABEL", "label", 1.0), h=est(0.15, "film", 0.1)),
    look=dict(type="label"),
    material="printed film",
    colour="#0d0d0e",
    finish="gloss black, white small print",
    detail=["Maker's words, small print and test marks: a blank zone."],
    refs=[("LABEL", "label close up"), ("BOTTOM", "label in place"), ("BOTTOM2", "label on a second unit")],
    build=["Black film; no lettering."],
)
for id, name, w, d in (
    ("sticker_a", "White sticker, hardware serial", 41.9, 16.4),
    ("sticker_b", "White sticker, device number", 40.9, 12.0),
):
    P.part(
        id,
        name,
        "label",
        dict(w=photo(w, "LABEL+BOTTOM", "sticker", 0.8), d=photo(d, "LABEL+BOTTOM", "sticker", 0.8), h=est(0.1, "paper", 0.05)),
        look=dict(type="label"),
        material="paper",
        colour="#e6e6e3",
        finish="matt white, black bar code and number, round corners",
        refs=[("LABEL", "sticker close up"), ("BOTTOM", "sticker in place")],
        build=["Thin white rectangle; leave the numbers out."],
    )
P.part(
    "sticker_warranty",
    "Round warranty sticker over a screw well",
    "label",
    dict(dia=photo(17.0, "BOTTOM", "round sticker", 0.8), h=est(0.1, "film", 0.05)),
    look=dict(type="label"),
    material="printed film",
    colour="#121213",
    finish="satin black, three lines of white small print (warranty void if damaged or removed)",
    refs=[("BOTTOM", "sticker in place"), ("BOTTOM2", "sticker on a second unit")],
    build=["Thin black disc over the screw well at (11, 159.1)."],
)

# ---- 5. pieces of the rear and the front wall -------------------------------------------------------------------------------------------------
metal = lambda c="#c9cacb": dict(colour=c, metal=True)
P.part(
    "rca",
    "Phono socket (RCA)",
    "socket",
    dict(
        dia=photo(8.34, "D4", "bright barrel", 0.3),
        protrude=drw(5.0, "M17", "front edge of the barrel behind the wall, seen from above", 0.5),
    ),
    look=dict(type="socket", style="rca"),
    dims=dict(
        recess_dia=photo(13.26, "D4+D5", "flat black ring round it, flush with the wall, thin dark gap", 0.2),
        insert_dia=photo(6.0, "D4+D5", "coloured insert", 0.4),
        hole_dia=photo(3.2, "D4+D5", "hole for the pin", 0.4),
    ),
    profile=dict(
        kind="turned: coloured insert in a bright barrel on a black ring",
        c="photo",
        src="D4+M17",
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
    refs=[("D4", "both sockets close up"), ("BACKV", "both sockets straight on"), ("M95", "drawing"), ("M17", "from above")],
    build=["Black ring flush in the wall, dark gap.", "Bright barrel with the coloured insert."],
    standard="rca_jack_pcb_single_kycon_klpx",
)
P.part(
    "jack_rear",
    "6.35 mm socket in the rear wall (MAIN, MIC)",
    "socket",
    dict(dia=photo(9.0, "D4", "black nose of the socket", 0.3), protrude=est(0.3, "nose stands about flush with the wall", 0.6)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        recess_dia=photo(9.68, "D4+D5", "round hole in the wall", 0.2), hole_dia=photo(6.9, "D4", "hole for the plug", 0.2)
    ),
    profile=dict(
        kind="turned nose with a round lip",
        c="photo",
        src="D4",
        tol=0.5,
        base="wall",
        rz=[[3.45, -5.5], [4.5, -5.5], [4.5, -0.1], [4.2, 0.2], [3.9, 0.3], [3.55, 0.15], [3.45, -0.2], [3.45, -5.5]],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin, bright line on the lip",
    refs=[("D4", "both main outputs"), ("BACKV", "three sockets straight on"), ("M95", "drawing")],
    build=["Hole in the wall, black nose inside, dark hole."],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
)
KR = [[0, 0], [7.0, 0], [6.95, 1.2], [6.8, 2.0], [6.5, 3.0], [6.35, 3.2], [0, 3.2]]
P.part(
    "rear_knob",
    "Rear knob (LEVEL, GAIN)",
    "knob",
    dict(
        dia=photo(14.0, "D4", "foot of the knob, a thin dark gap to the hole", 0.3),
        protrude=drw(3.2, "M17", "face behind the wall, seen from above", 0.6),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=18),
    dims=dict(
        recess_dia=photo(14.45, "D4", "round hole in the wall", 0.2),
        face_dia=photo(12.7, "D4", "front face", 0.4),
        flute_count=photo(18, "D4", "notches round the face", 0),
        pointer_w=photo(1.6, "D4", "white mark", 0.2),
        pointer_len=photo(7.4, "D4", "from the edge to just behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 18 shallow grooves, white mark bent over the edge",
        c="photo",
        src="D4+M17",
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
    refs=[("D4", "GAIN close up"), ("BACKV", "both straight on"), ("M95", "drawing")],
    build=["Revolve the outline, cut 18 shallow grooves.", "White mark from the middle to the edge and down the side."],
    unknown=["range"],
)
P.part(
    "slide_switch",
    "Slide switch BOOTH/MAIN",
    "switch",
    dict(
        w=photo(9.25, "D4+D5", "window", 0.2),
        hgt=photo(4.1, "D4+D5", "window", 0.2),
        protrude=drw(1.0, "M17", "slider behind the wall, seen from above", 0.5),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slider_w=photo(4.9, "D4+D5", "ribbed slider", 0.4),
        slider_ribs=photo(5, "D4+D5", "counted", 1),
        travel_mm=photo(4.2, "D4+D5", "window less slider", 0.5),
    ),
    profile=dict(
        kind="ribbed slider in a window",
        c="photo",
        src="D4+D5+M95",
        tol=0.5,
        base="wall",
        solids=[dict(box=[9.25, 4.1, 0.4], at=[0, 0, -2.8], colour="#060607"), dict(box=[4.9, 3.9, 3.3], at=[2.1, 0, -2.6])]
        + [dict(box=[0.45, 3.9, 0.4], at=[2.1 + 0.95 * i, 0, 0.6], colour="#262628") for i in (-2, -1, 0, 1, 2)],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=["Drawn with the slider at MAIN (right as seen from behind) as on the test unit; the render shows it at BOOTH."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.2, "D4+D5", "window less slider", 0.5)),
    refs=[("D4", "switch at MAIN"), ("BACKV", "switch at BOOTH"), ("M95", "drawing")],
    build=["Window in the wall, ribbed slider in one half of it."],
    standard="slide_switch_small",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(11.63, "D5+D4", "metal shell", 0.2),
        hgt=photo(10.57, "D5+D4", "metal shell", 0.2),
        protrude=est(0.1, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inner_w=photo(8.6, "D5", "hole in the shell", 0.4),
        opening_inner_h=photo(7.8, "D5", "hole in the shell", 0.4),
        window_w=photo(12.82, "D5", "hole in the wall", 0.2),
    ),
    profile=dict(
        kind="metal shell with an orange insert",
        c="photo",
        src="D5",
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
    refs=[("D5", "socket with its orange insert"), ("BACKV", "socket straight on"), ("M96", "drawing")],
    build=["Metal shell flush with the wall, both upper corners cut, orange tongue inside."],
    standard="usb_b_receptacle",
)
P.part(
    "dc_in",
    "Power socket 15 V",
    "socket",
    dict(
        w=photo(9.6, "D5+D4", "black body in its window 10.06 wide", 0.3),
        hgt=photo(11.4, "D5+D4", "black body in its window 11.92 high", 0.3),
        protrude=est(0.0, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=photo(6.26, "D5", "round hole", 0.2),
        hole_above_middle=photo(1.1, "D5", "the hole sits above the middle", 0.3),
        pin_dia=photo(2.0, "D4+D5", "bright pin", 0.4),
    ),
    profile=dict(
        kind="black block with a round hole and a pin",
        c="photo",
        src="D5",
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
    refs=[("D5", "socket close up"), ("BACKV", "socket straight on"), ("M96", "drawing")],
    build=["Black block flush in the wall, round hole with a pin."],
    standard="dc_jack_pcb_5_5x2_1",
)
P.part(
    "power_key",
    "ON/OFF button",
    "button",
    dict(dia=photo(11.4, "D5+M17", "cap", 0.4), protrude=drw(4.8, "M17", "flat face behind the wall, seen from above", 0.6)),
    look=dict(type="button", style="round"),
    dims=dict(
        recess_dia=photo(14.76, "D5+D4", "outer edge of the collar", 0.2),
        collar_h=drw(2.5, "M17", "raised collar with a sloping outside", 0.5),
        collar_inner_dia=photo(11.92, "D5", "dark gap round the cap", 0.2),
        face_dia=photo(8.7, "D5", "flat face", 0.3),
    ),
    profile=dict(
        kind="cap with a round edge in a raised collar",
        c="photo",
        src="D5+M17",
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
    refs=[("D5", "button close up"), ("BACKV", "button straight on"), ("M96", "drawing"), ("M17", "from above")],
    build=["Raised collar with a sloping outside.", "Cap with a rounded edge and a flat face."],
    unknown=["travel"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.4, "D5+D4", "opening", 0.3),
        hgt=photo(4.2, "D5+D4", "opening", 0.3),
        recess=est(8, "usual depth behind such a slot", 3),
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        inner_w=photo(6.6, "D5", "slot behind the bevelled edge", 0.4),
        inner_h=photo(3.2, "D5", "slot behind the bevelled edge", 0.4),
    ),
    profile=dict(
        kind="bevelled frame round a slot",
        c="photo",
        src="D5",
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
    refs=[("D5", "slot close up"), ("BACKV", "slot straight on"), ("M94", "drawing")],
    build=["Slot with a small bevel round it, black inside."],
    standard="kensington_slot",
)
P.part(
    "phones_jack",
    "PHONES socket with its nut",
    "socket",
    dict(
        dia=photo(14.7, "D8", "hex nut over its corners, 12.73 across the flats", 0.3),
        protrude=drw(1.7, "M17", "nut and thread in front of the wall, seen from above", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35 hex_nut"),
    dims=dict(
        nut_across_flats=photo(12.73, "D8", "two flats stand upright, corners up and down", 0.2),
        thread_dia=photo(8.76, "D8", "bright thread ring", 0.3),
        hole_dia=photo(6.9, "D8", "hole for the plug", 0.2),
        recess_dia=photo(15.96, "D8", "round field in the wall", 0.2),
        recess=est(0.5, "the nut sits in a flat round field", 0.4),
    ),
    profile=dict(
        kind="hexagon nut, thread ring and hole",
        c="photo",
        src="D8+M17",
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
    refs=[("D8", "close up"), ("M97", "drawing"), ("FRONTR", "used unit"), ("M17", "from above")],
    build=["Hexagon nut with corners up and down, thread ring, dark hole."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
)
FKN = [[0, -7.0], [5.3, -7.0], [5.3, -6.2], [5.2, -5.9], [5.05, 0.9], [4.85, 1.2], [0, 1.2]]
P.part(
    "front_knob",
    "Front knob that pops out (CUE VOL, CUE MIX)",
    "knob",
    dict(
        dia=photo(10.1, "D8+M17", "face", 0.3),
        protrude=photo(1.2, "D8+FRONTR", "face in front of the wall when pushed in; 9.2 when popped out", 0.6),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        protrude_out=drw(9.2, "M17", "popped out, seen from above", 0.4),
        foot_dia=drw(10.4, "M17", "knob from above", 0.4),
        flute_count=photo(12, "D8", "notches round the face", 0),
        pointer_w=photo(1.9, "D8", "white mark", 0.2),
        pointer_len=photo(5.9, "D8", "from the edge to just behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 12 grooves, white mark bent over the edge",
        c="photo",
        src="D8+M17",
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
    refs=[("D8", "both knobs close up"), ("FRONTR", "used unit"), ("M17", "both popped out, from above"), ("M97", "drawing")],
    build=["Revolve the outline, cut 12 grooves.", "White mark over the face and the whole side."],
    unknown=["range"],
)
P.part(
    "front_ring",
    "Ring round a front knob",
    "ring",
    dict(dia=photo(15.8, "D8", "flat ring, dark groove outside it to 16.55", 0.2), h=est(0.2, "flush with the wall", 0.2)),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(12.66, "D8", "well for the knob", 0.2),
        groove_dia=photo(16.55, "D8", "outer edge of the dark groove", 0.15),
    ),
    profile=dict(
        kind="flat ring",
        c="photo",
        src="D8",
        tol=0.2,
        base="0.1 mm under the wall face",
        rz=[[6.33, -8], [7.9, -8], [7.9, 0.1], [6.48, 0.1], [6.33, -0.05], [6.33, -8]],
    ),
    material="black plastic",
    colour="#18181a",
    finish="matt, flush with the brushed wall",
    refs=[("D8", "close up"), ("FRONTR", "used unit"), ("M97", "drawing")],
    build=["Flat ring in a hole, dark groove round it, well 12.7 mm."],
)
P.part(
    "key_mic",
    "MIC ENGAGE key",
    "button",
    dict(
        dia=photo(8.3, "D8", "round key", 0.2),
        protrude=photo(0.6, "D8+M17", "about flush: not seen from above in the manual", 0.6),
    ),
    look=dict(type="button", style="round", cap_color="#1a1a1c"),
    dims=dict(
        recess_dia=photo(11.6, "D8", "outer edge of the ring", 0.2), gap_dia=photo(8.86, "D8", "dark gap round the key", 0.2)
    ),
    profile=dict(
        kind="small round key in a flat ring",
        c="photo",
        src="D8",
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
    refs=[("D8", "close up"), ("FRONTR", "used unit"), ("M97", "drawing")],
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
under = lambda v, tol=0.6: photo(v, "BOTTOM+BOTTOM2", "centre on the flattened underside", tol)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", under(x), under(y), photo(3.8, "LEND", "flat underside", 0.4), parent="tray", face="bottom")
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
        note="hidden under the round warranty sticker" if i == 4 else None,
    )
FL = photo(3.8, "LEND", "flat underside", 0.4)
P.place("rating_label", "rating_label", under(107.2, 1.2), under(81.1, 1.2), FL, parent="tray", face="bottom")
P.place(
    "sticker_a",
    "sticker_a",
    under(82.3, 1.2),
    under(67.6, 1.2),
    photo(3.65, "LEND", "on the label", 0.4),
    parent="rating_label",
    face="bottom",
)
P.place(
    "sticker_b",
    "sticker_b",
    under(82.5, 1.2),
    under(84.8, 1.2),
    photo(3.65, "LEND", "on the label", 0.4),
    parent="rating_label",
    face="bottom",
)
P.place("sticker_warranty", "sticker_warranty", under(10.5, 1.2), under(158.0, 1.2), FL, parent="tray", face="bottom")

LIT = "#ff7a3a"  # round keys
GREEN, BLUE, SYNCC = "#35f060", "#6f86ff", "#ff7a3a"
for u, dx, name in (("fx1", 0.0, "FX 1"), ("fx2", R2, "FX 2")):
    s_, t_ = ("M54+M17", 0.1) if u == "fx1" else ("M17", 0.12)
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
    s_, t_ = ("KB+M17", 0.1) if left else ("M17", 0.12)
    jx = JX["left" if left else "right"]
    P.place("jog_ring", f"{s}.jog_ring", jx, JY, ZD, parent=f"plate_{s}")
    P.put("jog_rim", f"{s}.jog", (jx, JY), s, "Jog wheel: scratch on the plate, nudge at the rim")
    P.place("jog_plate", f"{s}.jog_plate", jx, JY, ZD + 15.6, parent=f"{s}.jog")
    P.put(
        "key_round",
        f"{s}.flux",
        at_(19.5 if left else 418.5, 178.9, "KB+DECKL" if left else "KB+DECKR", 0.15),
        s,
        "Flux mode, with SHIFT: tempo reset",
        label="FLUX",
        cap_icon="bent arrow",
        light="#ff4a2a",
    )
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
            f"Hot cue {i + 1}, or remix slot {i + 1}",
            cap_text=str(i + 1),
            light=BLUE,
            group_label="CUE | REMIX SLOTS",
        )
    for (n, t, c, sub), x in zip(
        (
            ("shift", "Shift", "#e8edf2", None),
            ("sync", "Sync, with SHIFT: tempo master", SYNCC, "MASTER"),
            ("cue", "Cue, with SHIFT: to the start", BLUE, "|◄"),
            ("play", "Play and pause, with SHIFT: keylock", GREEN, "KEYLOCK"),
        ),
        X4,
    ):
        P.put(
            "key_transport",
            f"{s}.{n}",
            at_(x, 260.38, s_, t_),
            s,
            t,
            cap_text=n.upper(),
            light=c,
            sublabel=sub,
            group_label="TRANSPORT",
        )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at_(19.45 if left else 418.55, 228.0, "M17+D1", 0.6),
        s,
        "Tempo fader",
        label="TEMPO",
        slot=dict(
            x=drw(19.45 if left else 418.55, "M89+KB", "slot", 0.12),
            y0=photo(196.2, "KB", "rear end of the bare slot", 0.15),
            y1=photo(258.5, "KB", "front end of the bare slot", 0.15),
            w=drw(2.5, "M89+DECKL", "slot", 0.12),
        ),
    )
for ch, x, fx, fy in (("a", 179.25, (169.67, 188.95), 185.5), ("b", 258.62, (249.0, 268.35), 183.2)):
    CHN = ch.upper()
    P.put(
        "encoder_gain",
        f"mixer.gain_{ch}",
        at_(x + 0.02, 27.35, "KB+M17"),
        "mixer",
        f"Gain, with a push: filter, channel {CHN}",
        label="GAIN | FILTER",
    )
    for i in range(2):
        P.put(
            "key_round",
            f"mixer.fx{i + 1}_{ch}",
            at_(fx[i], 42.2, "KB+M17"),
            "mixer",
            f"Send channel {CHN} to FX {i + 1}",
            cap_text=str(i + 1),
            group_label="FX",
            light=LIT,
        )
    for n, y in (("hi", 71.65), ("mid", 101.65), ("low", 131.55)):
        P.put("knob_small", f"mixer.{n}_{ch}", at_(x, y, "KB+M17"), "mixer", f"{n.upper()}, channel {CHN}", label=n.upper())
    P.put(
        "key_cue",
        f"mixer.cue_{ch}",
        at_(x + 0.05, 160.35, "KB+M17"),
        "mixer",
        f"Headphone cue, channel {CHN}",
        cap_text="CUE",
        light=LIT,
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        (drw(x + 0.05, "M17", "slot", 0.12), photo(fy, "D1", "where the cap stands on the photographed unit", 0.8)),
        "mixer",
        f"Channel fader {CHN}",
        slot=dict(
            x=photo(179.3 if ch == "a" else 258.65, "KB+MIXR", "bare slot", 0.1),
            y0=photo(179.3, "KB+MIXR", "rear end of the bare slot", 0.15),
            y1=photo(232.3, "KB+MIXR", "front end of the bare slot", 0.15),
            w=photo(2.5, "KB+MIXR", "bare slot", 0.12),
        ),
    )
    mx = 211.9 if ch == "a" else 226.0
    P.put(
        "meter_channel",
        f"mixer.meter_{ch}",
        at_(mx, 205.98, "M17+KB"),
        "mixer",
        f"Level, channel {CHN}",
        label=CHN,
        leds=dict(
            columns=[mx], count=5, pitch=7.04, y0=191.9, w=1.33, d=5.02, colors=["#ff7a2a"] + ["#3a62ff"] * 4, shape="rect"
        ),
    )
P.put(
    "knob_small", "mixer.main_level", at_(218.95, 29.05, "KB+M17"), "mixer", "Main output level", label="MAIN", sublabel="LEVEL"
)
P.put("knob_remix", "mixer.remix", at_(219.05, 71.75, "KB+M17"), "mixer", "Level of the remix decks", label="REMIX")
for n, x in (("a", 209.37), ("b", 228.7)):
    P.put(
        "key_round",
        f"mixer.remix_on_{n}",
        at_(x, 88.05, "KB+M17"),
        "mixer",
        f"Remix mode of the keys 1 to 4, deck {n.upper()}",
        cap_text=n.upper(),
        light=LIT,
        group_label="ON",
    )
    P.put(
        "key_round",
        f"mixer.load_{n}",
        at_(x + 0.05, 143.95, "KB+M17"),
        "mixer",
        f"Load the chosen track, deck {n.upper()}",
        cap_text=n.upper(),
        light=LIT,
        group_label="LOAD",
    )
P.put("encoder_loop", "mixer.browse", at_(219.03, 125.8, "KB+M17"), "mixer", "Browse, press to open a folder", label="BROWSE")
for n, x, w_, ic, t in (
    ("alert", 209.45, 4.3, "triangle with !", "Warning light"),
    ("usb", 219.05, 5.2, "usb trident", "USB light"),
    ("mic", 228.7, 3.8, "microphone", "Microphone light"),
):
    P.put(f"led_{n}", f"mixer.sign_{n}", at_(x, 160.1, "M17+KB", 0.2), "mixer", t, icon=ic, w=w_)
P.put(
    "cross_cap",
    "mixer.crossfader",
    (photo(218.5, "D1", "where the cap stands on the photographed unit", 0.8), drw(257.0, "M17+KB", "slot", 0.12)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=photo(257.0, "KB+MIXR", "bare slot", 0.12),
        x0=photo(194.6, "KB+MIXR", "left end of the bare slot", 0.15),
        x1=photo(243.5, "KB+MIXR", "right end of the bare slot", 0.15),
        w=photo(2.5, "KB+MIXR", "bare slot", 0.12),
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
    "dc_in", "rear.dc", (rx_(DC[0]), rz_(DC[1])), "rear", "Power supply 15 V, 1.2 A", label="15V⎓1.2A", group_label="POWER", **RK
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


# effect units
def poly(pts, wide, src, color, **kw):
    """open printed line"""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        r2((min(xs), min(ys), max(xs), max(ys))),
        src,
        points=[r2(p) for p in pts],
        line_mm=wide,
        color=color,
        level=UP,
        side=side_((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2),
        **kw,
    )


def corner(cx, cy, r, a0, a1, n=6):
    return [
        (cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


NOTCH = ((5.0, 157.0), (204.0, 356.0))  # ring with a small gap at the rear and an open front
for u, src in (("fx1", "KB+M54"), ("fx2", "KB+DECKR")):
    kx = (23.32, 56.73, 90.04, 123.47) if u == "fx1" else (308.96, 342.40, 375.77, 409.15)
    for x in kx:
        ring(x, 28.9, 8.2, 8.78, src, ORANGE, NOTCH)
    for t, r in zip(
        ("DRY/WET", "1", "2", "3"),
        (
            ((16.95, 40.4, 29.5, 43.2), (56.15, 40.5, 57.05, 43.4), (89.35, 40.4, 90.9, 43.5), (122.75, 40.4, 124.25, 43.6))
            if u == "fx1"
            else (
                (302.85, 40.5, 315.15, 43.25),
                (342.05, 40.55, 342.95, 43.4),
                (375.25, 40.4, 376.85, 43.5),
                (408.75, 40.45, 410.4, 43.6),
            )
        ),
    ):
        word(t, r, src, ORANGE, tol=0.2)
    word(
        "FX 1" if u == "fx1" else "FX 2",
        (136.2, 25.9, 147.05, 31.45) if u == "fx1" else (422.55, 25.95, 434.15, 31.4),
        src,
        ORANGE,
        tol=0.2,
    )
# decks
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    left = s == "deck_left"
    src = "KB+DECKL" if left else "KB+DECKR"
    L = lambda r: (r[0] + dx, r[1], r[2] + dx, r[3])
    q = (lambda x: x) if left else (lambda x: round(438.0 - x, 2))
    pair = lambda a, b: tuple(sorted((q(a), q(b))))
    fx = 19.58 if left else 418.55
    word("FLUX", (15.8, 168.7, 22.9, 171.75) if left else (415.3, 168.95, 422.3, 172.0), src, ORANGE, tol=0.2)
    ring(fx, 179.0, 5.1, 5.6, src, ORANGE)
    ox = 0.0 if left else 399.73  # the bent arrow is not mirrored
    P.print(
        "printed_line",
        r2((18.05 + ox, 176.85, 20.6 + ox, 181.05)),
        src,
        points=[r2((18.3 + ox, 180.95))] + [r2(p) for p in corner(19.3 + ox, 178.1, 1.0, -90, 90, 8)] + [r2((20.3 + ox, 180.4))],
        line_mm=0.5,
        color=INK,
        on=f"{s}.flux",
        part_of="bent arrow",
    )
    P.print(
        "printed_icon",
        r2((19.85 + ox, 179.95, 20.9 + ox, 180.75)),
        src,
        icon="arrow head",
        color=INK,
        on=f"{s}.flux",
        outlines=[[r2((19.9 + ox, 180.05)), r2((20.85 + ox, 180.05)), r2((20.38 + ox, 180.75))]],
        part_of="bent arrow",
    )
    # tempo field: a frame whose inner side carries the scale
    word("TEMPO", (14.15, 187.6, 24.4, 190.65) if left else (413.6, 187.6, 423.85, 190.65), src, LEG, tol=0.2)
    TF = dict(wide=0.48, src=src, color=LEG, part_of="tempo frame")
    poly(
        [
            (q(x), y)
            for x, y in [(13.55, 190.4), (10.88, 190.4)]
            + corner(10.88, 191.4, 1.0, 0, -90)
            + [(9.88, 270.05)]
            + corner(10.88, 270.05, 1.0, -90, -180)
            + [(27.75, 271.05)]
            + corner(27.75, 270.05, 1.0, 180, 90)
            + [(28.75, 258.5)]
        ],
        **TF,
    )
    poly([(q(x), y) for x, y in [(25.3, 190.4), (27.75, 190.4)] + corner(27.75, 191.4, 1.0, 0, 90) + [(28.75, 196.2)]], **TF)
    a, b = pair(28.5, 29.0)
    bar(a, 198.75, b, 256.25, src, LEG, part_of="tempo scale")
    strokes(pair(28.5, 34.15), [199.2, 227.45, 255.75], 0.9, src, LEG, part_of="tempo scale")
    strokes(
        pair(28.5, 32.0), [round(199.2 + 3.142 * i, 2) for i in range(1, 18) if i != 9], 0.45, src, LEG, part_of="tempo scale"
    )
    a, b = pair(30.4, 32.15)
    bar(a, 195.0, b, 195.45, src, LEG, part_of="minus sign")
    a, b = pair(30.2, 32.3)
    bar(a, 259.35, b, 259.8, src, LEG, part_of="plus sign")
    m = (a + b) / 2
    bar(m - 0.22, 258.55, m + 0.22, 260.6, src, LEG, part_of="plus sign")
    # loop field
    for x in (54.5, 132.42) if left else (305.51, 383.46):
        ring(x, 207.9, 11.12, 11.62, src, LEG)
    word("LOOP", L((89.65, 197.75, 97.4, 200.75)), src, LEG, tol=0.2)

    def open_frame(x0, y0, x1, y1, gap, color, name, bottom=()):
        """frame with round corners, a gap for its title in the rear line and gaps for words in the front line"""
        r, F_ = 1.0, dict(wide=0.48, src=src, color=color, part_of=name)
        low = [(x0 + r, y1)] if not bottom else []
        lf = [(gap[0], y0), (x0 + r, y0)] + corner(x0 + r, y0 + r, r, 0, -90) + corner(x0 + r, y1 - r, r, -90, -180)
        rt = [(gap[1], y0), (x1 - r, y0)] + corner(x1 - r, y0 + r, r, 0, 90) + corner(x1 - r, y1 - r, r, 90, 180)
        if not bottom:
            poly([(a + dx, b) for a, b in lf + rt[::-1]], **F_)
        else:
            poly([(a + dx, b) for a, b in lf + [(bottom[0][0], y1)]], **F_)
            for (_, a), (b, _) in zip(bottom[:-1], bottom[1:]):
                poly([(a + dx, y1), (b + dx, y1)], **F_)
            poly([(a + dx, b) for a, b in rt + [(bottom[-1][1], y1)]], **F_)

    open_frame(69.1, 200.45, 118.0, 215.35, (87.7, 98.7), LEG, "loop frame")
    for t, r in (
        ("MOVE", (43.2, 221.05, 48.5, 223.1)),
        ("ACTIVE", (61.65, 221.05, 68.25, 223.1)),
        ("SIZE", (121.05, 221.05, 125.2, 223.1)),
        ("SET", (140.35, 221.05, 143.7, 223.1)),
    ):
        word(t, L(r), src, LEG, tol=0.2)
    for x, dot in ((50.78, False), (59.38, True), (127.48, False), (138.1, True)):
        ring(x + dx, 222.1, 0.83, 1.2, src, LEG, part_of="turn sign" if not dot else "push sign")
        if dot:
            P.print(
                "printed_dots",
                r2((x + dx - 0.4, 221.7, x + dx + 0.4, 222.5)),
                src,
                points=[r2((x + dx, 222.1))],
                dot_mm=0.8,
                color=LEG,
                level=UP,
                side="on the plate",
                part_of="push sign",
            )
    # cue and remix slots
    word("CUE", L((79.55, 222.65, 85.35, 225.65)), src, LEG, tol=0.2)
    bar(86.3 + dx, 222.7, 86.75 + dx, 225.55, src, LEG, part_of="dividing line in the title")
    word("REMIX SLOTS", L((87.8, 222.65, 107.4, 225.6)), src, ORANGE, tol=0.2)
    open_frame(43.1, 225.5, 143.95, 245.1, (78.2, 108.8), ORANGE, "cue frame")
    # transport
    word("TRANSPORT", L((84.3, 247.5, 102.75, 250.65)), src, LEG, tol=0.2)
    open_frame(
        43.05,
        250.4,
        143.95,
        271.3,
        (82.3, 104.55),
        LEG,
        "transport frame",
        bottom=((73.0, 88.1), (103.35, 109.8), (124.4, 140.5)),
    )
    word("MASTER", L((74.7, 269.95, 86.25, 272.75)), src, DIM, tol=0.2)
    word("KEYLOCK", L((125.95, 270.0, 139.0, 272.7)), src, DIM, tol=0.2)
    word("|◄", L((105.0, 270.2, 108.05, 272.45)), src, DIM, tol=0.2)
    # words on the keys
    P.print(
        "printed_box",
        r2((47.4 + dx, 256.8, 60.6 + dx, 264.05)),
        src,
        color="#1c1c1e",
        corner_r=0.4,
        on=f"{s}.shift",
        part_of="black box round SHIFT",
    )
    for k, t, r in (
        ("cue_1", "1", (53.2, 233.65, 54.45, 237.3)),
        ("cue_2", "2", (78.9, 233.65, 80.85, 237.35)),
        ("cue_3", "3", (105.1, 233.65, 107.0, 237.35)),
        ("cue_4", "4", (131.15, 233.65, 133.3, 237.3)),
        ("shift", "SHIFT", (48.45, 258.55, 59.45, 262.25)),
        ("sync", "SYNC", (75.15, 258.6, 84.8, 262.25)),
        ("cue", "CUE", (102.45, 258.6, 109.75, 262.3)),
        ("play", "PLAY", (127.8, 258.6, 136.7, 262.25)),
        ("loop_in", "IN", (78.6, 206.4, 81.7, 209.7)),
        ("loop_out", "OUT", (102.8, 206.4, 109.2, 209.75)),
    ):
        word(t, L(r), src, "#d9d9d2" if t == "SHIFT" else INK, tol=0.25, on=f"{s}.{k}")
# mixer
BL = "KB+MIXR"
for ch, d in (("a", 0.0), ("b", 79.35)):
    x = 179.27 + d
    word("GAIN", (170.45 + d, 14.35, 176.95 + d, 16.9), BL, WHITE, tol=0.2)
    bar(177.8 + d, 14.35, 178.2 + d, 16.85, BL, WHITE, part_of="dividing line in the title")
    word("FILTER", (179.4 + d, 14.35, 188.25 + d, 16.9), BL, "#a9abae", tol=0.2)
    ring(x, 27.35, 8.42, 8.97, BL, WHITE)
    word("FX", (177.6 + d, 41.05, 180.75 + d, 43.6), BL, ORANGE, tol=0.2)
    for n, y, r in (
        ("HI", 71.65, (177.95, 83.3, 180.6, 85.95)),
        ("MID", 101.65, (176.7, 113.45, 181.8, 116.15)),
        ("LOW", 131.55, (176.3, 143.5, 182.15, 146.3)),
    ):
        ring(x, y, 8.25, 8.8, BL, WHITE, NOTCH)
        word(n, (r[0] + d, r[1], r[2] + d, r[3]), BL, WHITE, tol=0.2)
        ys = y + 9.75
        bar(172.65 + d, ys - 0.22, 174.4 + d, ys + 0.22, BL, WHITE, part_of="minus sign")
        bar(184.0 + d, ys - 0.22, 185.75 + d, ys + 0.22, BL, WHITE, part_of="plus sign")
        bar(184.66 + d, ys - 0.87, 185.1 + d, ys + 0.87, BL, WHITE, part_of="plus sign")
    word("CUE", (175.75 + d, 158.7, 182.9 + d, 162.3), BL, INK, tol=0.3, on=f"mixer.cue_{ch}")
    # fader scale: two rails, thick first and last lines, 13 thin ticks between
    for rail, a, b, c, e in ((177.2, 167.65, 177.4, 167.7, 172.3), (181.42, 181.2, 190.9, 186.2, 190.8)):
        bar(rail + d - 0.2, 183.1, rail + d + 0.2, 229.3, BL, WHITE, part_of="fader scale")
        strokes((a + d, b + d), [183.55, 228.85], 0.9, BL, WHITE, part_of="fader scale")
        strokes((c + d, e + d), [round(183.55 + 3.236 * i, 2) for i in range(1, 14)], 0.45, BL, WHITE, part_of="fader scale")
word("MAIN", (215.5, 14.45, 222.45, 16.85), BL, CYAN, tol=0.2)
ring(218.95, 29.05, 8.25, 8.8, BL, CYAN, ((0, 157.0), (203.0, 360)))
word("LEVEL", (214.75, 41.0, 222.75, 43.7), BL, CYAN, tol=0.2)
word("REMIX", (214.5, 55.25, 223.2, 58.1), BL, ORANGE, tol=0.2)
ring(219.05, 71.75, 8.25, 8.8, BL, ORANGE, NOTCH)
word("ON", (217.25, 86.75, 220.75, 89.45), BL, ORANGE, tol=0.2)
for x in (201.1, 236.8):
    bar(x - 0.3, 55.2, x + 0.3, 92.5, BL, ORANGE, part_of="line beside the remix field")
    bar(x - 0.3, 107.25, x + 0.3, 148.9, BL, CYAN, part_of="line beside the browse field")
word("BROWSE", (213.2, 107.05, 224.65, 109.9), BL, CYAN, tol=0.2)
ring(219.03, 125.8, 10.1, 10.65, BL, CYAN)
word("LOAD", (215.7, 142.6, 222.5, 145.4), BL, CYAN, tol=0.2)
for k, t, r in (
    ("mixer.fx1_a", "1", (168.94, 40.55, 169.9, 43.6)),
    ("mixer.fx2_a", "2", (188.05, 40.5, 189.8, 43.6)),
    ("mixer.fx1_b", "1", (248.6, 40.55, 249.6, 43.6)),
    ("mixer.fx2_b", "2", (267.8, 40.5, 269.5, 43.6)),
    ("mixer.remix_on_a", "A", (208.55, 86.3, 210.35, 89.25)),
    ("mixer.remix_on_b", "B", (227.8, 86.3, 229.6, 89.3)),
    ("mixer.load_a", "A", (208.55, 142.38, 210.35, 145.4)),
    ("mixer.load_b", "B", (227.85, 142.38, 229.65, 145.42)),
):
    word(t, r, "KB+MIXK", INK, tol=0.2, on=k)
word("LEVEL", (214.45, 183.05, 223.3, 186.05), BL, WHITE, tol=0.2)
for t, y0, y1, x0, x1 in (
    ("+6", 191.05, 193.05, 217.65, 220.3),
    ("+3", 198.15, 200.1, 217.65, 220.3),
    ("0", 205.15, 207.15, 218.35, 219.45),
    ("-6", 212.25, 214.25, 218.05, 220.0),
    ("-15", 219.3, 221.3, 217.4, 220.5),
):
    word(t, (x0, y0, x1, y1), BL, WHITE, tol=0.2)
word("A", (210.85, 226.05, 212.85, 229.3), BL, WHITE, tol=0.2)
word("B", (225.0, 226.1, 226.95, 229.3), BL, WHITE, tol=0.2)
# crossfader scale: two rails, thick ends, long middle, 14 short ticks
for y, a, b, c, e in ((254.95, 245.6, 255.15, 250.2, 254.9), (259.6, 259.4, 269.05, 259.6, 264.4)):
    bar(197.45, y - 0.22, 240.5, y + 0.22, BL, WHITE, part_of="crossfader scale")
    strokes([197.9, 240.05], (a, b), 0.9, BL, WHITE, part_of="crossfader scale")
    strokes([round(197.9 + 2.634 * i, 2) for i in range(1, 16) if i != 8], (c, e), 0.45, BL, WHITE, part_of="crossfader scale")
bar(218.75, 245.3, 219.2, 254.9, BL, WHITE, part_of="crossfader scale")
bar(218.75, 259.6, 219.2, 268.6, BL, WHITE, part_of="crossfader scale")
# maker signs on the top: blank zones
P.brand([5.9, 3.2, 106.3, 10.9], "D2+KB", "TRAKTOR KONTROL S2 lettering with its sign on the rear strip", level=UP)
P.brand([421.0, 3.0, 431.2, 10.2], "KB+TOPT", "maker's sign on the rear strip", level=UP)
for s in ("left", "right"):
    x = float(JX[s])
    P.brand(
        [x - 18.45, float(JY) - 18.45, x + 18.45, float(JY) + 18.45],
        "M89+DECKR",
        "round white logo in the middle of the jog plate",
        on=f"deck_{s}.jog",
        level=float(JT) + 0.02,
    )
for f_ in ("left", "right"):
    P.brand([126.0, 11.0, 163.5, 34.0], "LEND+REND", "maker's sign pressed into the end wall", face=f_, level=-1.48)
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
    ("15V", 40.8, 33.42, 45.7, 36.02),
    ("1.2A", 30.05, 33.45, 35.8, 36.07),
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
    icon="padlock with a small K cut out",
    color=WHW,
    outlines=[
        [
            [77.72, 41.09],
            [78.05, 40.71],
            [78.09, 40.44],
            [78.07, 40.05],
            [77.76, 39.66],
            [77.66, 39.64],
            [77.56, 40.0],
            [77.63, 40.13],
            [77.63, 40.41],
            [77.56, 40.61],
            [77.45, 40.72],
            [77.3, 40.76],
            [77.15, 40.75],
            [77.03, 40.67],
            [76.85, 40.47],
            [76.82, 40.04],
            [76.89, 39.99],
            [77.56, 40.0],
            [77.66, 39.64],
            [77.59, 39.55],
            [77.59, 38.24],
            [77.71, 38.12],
            [77.81, 38.15],
            [77.87, 38.24],
            [77.85, 38.51],
            [77.9, 38.77],
            [77.84, 39.59],
            [77.76, 39.66],
            [78.07, 40.05],
            [78.13, 39.99],
            [78.29, 39.97],
            [78.38, 39.89],
            [78.38, 37.91],
            [78.18, 37.8],
            [76.34, 37.78],
            [76.17, 37.82],
            [76.03, 38.05],
            [75.98, 38.37],
            [76.07, 38.67],
            [76.07, 39.91],
            [76.14, 39.97],
            [76.3, 39.98],
            [76.61, 39.65],
            [76.56, 39.59],
            [76.56, 39.43],
            [76.93, 38.95],
            [76.95, 38.87],
            [76.63, 38.46],
            [76.57, 38.3],
            [76.58, 38.2],
            [76.68, 38.13],
            [76.8, 38.17],
            [77.33, 38.87],
            [77.29, 38.99],
            [77.0, 39.38],
            [76.71, 39.66],
            [76.61, 39.65],
            [76.3, 39.98],
            [76.37, 40.04],
            [76.37, 40.32],
            [76.48, 40.64],
            [76.66, 40.91],
            [76.89, 41.1],
            [77.34, 41.21],
            [77.53, 41.18],
        ]
    ],
)
P.brand([391.0, 13.5, 428.0, 40.3], "D4+D5", "large maker's sign, white", face="rear")
# direct current sign between 15V and 1.2A: a full line over three dashes
P.print("printed_line", [36.45, 34.75, 40.1, 35.15], "D5", face="rear", color=WHW, note="direct current sign, full line")
for x in (36.82, 38.28, 39.72):
    P.print("printed_line", r2((x - 0.4, 34.1, x + 0.4, 34.48)), "D5", face="rear", color=WHW, note="direct current sign, dash")
# front wall
for t, x0, x1 in (
    ("PHONES", 265.74, 275.44),
    ("CUE VOL", 300.12, 310.31),
    ("CUE MIX", 325.98, 336.18),
    ("MIC ENGAGE", 375.7, 391.18),
):
    P.text(t, box_((x0, 36.3, x1, 38.94), "D8+M97", 0.2, "photo"), face="front", color=WHW)
P.print(
    "printed_icon",
    [316.24, 35.97, 320.07, 39.44],
    "D8",
    face="front",
    icon="headphones",
    color=WHW,
    outlines=[
        [
            [316.83, 38.95],
            [316.59, 38.64],
            [316.35, 38.08],
            [316.27, 37.79],
            [316.24, 37.02],
            [316.33, 36.43],
            [316.43, 36.26],
            [316.66, 36.21],
            [316.96, 35.98],
            [317.2, 36.06],
            [317.29, 36.26],
            [317.26, 37.65],
            [317.16, 37.8],
            [317.04, 37.85],
            [316.92, 37.83],
            [316.72, 37.69],
            [316.67, 37.7],
            [316.67, 37.79],
            [316.87, 38.19],
            [317.31, 38.6],
            [317.7, 38.8],
            [317.95, 38.86],
            [318.43, 38.83],
            [318.72, 38.73],
            [319.29, 38.29],
            [319.54, 37.91],
            [319.54, 37.71],
            [319.32, 37.84],
            [319.21, 37.84],
            [319.07, 37.74],
            [319.01, 37.6],
            [319.01, 36.37],
            [319.11, 36.06],
            [319.25, 35.97],
            [319.39, 35.97],
            [319.63, 36.2],
            [319.82, 36.21],
            [319.92, 36.27],
            [320.0, 36.47],
            [320.07, 37.04],
            [320.04, 37.72],
            [319.93, 38.09],
            [319.58, 38.79],
            [319.28, 39.07],
            [318.74, 39.36],
            [318.1, 39.44],
            [317.47, 39.34],
        ]
    ],
)
P.brand([11.9, 15.7, 34.1, 38.6], "LFRONT+FRONTP", "round TRAKTOR sign, white", face="front")
P.brand([40.8, 17.9, 178.8, 36.2], "LFRONT+FRONTP", "large TRAKTOR lettering, white", face="front")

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
    knob_small=7.4, knob_remix=7.4, encoder_gain=9.0, encoder_loop=9.0
)  # bare holes round the shafts, from the first S2; one bare shaft is seen on FXC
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
            w=photo(round(x1 - x0, 2), "KB", "plate between its gaps", 0.3),
            d=photo(round(y1 - y0, 2), "KB", "plate between its gaps", 0.3),
            h=th,
        ),
        look=dict(type="plate"),
        dims=dict(
            gap_w=photo(0.35, "KB+MIXR", "dark gap to its neighbours", 0.15),
            corner_r=est(0.3, "corners look sharp on every picture", 0.3),
            openings=drw(len(holes), "M17", "openings cut from the places of the controls", 0),
        ),
        profile=dict(
            kind="flat plate with its openings",
            c="photo",
            src="M17+KB",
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
                "Clear plate, printed on its underside: black ground, white, orange and light blue letters and lines; at a slant the print lies lower than the surface.",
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
                ("MIXR", "mixer plate, its gap to the deck plates and the slots"),
                ("KB", "all openings with the knobs taken off"),
                ("LFRONT", "mirror finish at a low angle"),
            ]
            if gloss
            else [
                ("D7" if id.endswith("left") else "DECKR", "plate close up"),
                ("KB", "all openings with the knobs taken off"),
                ("M17", "outline and print"),
                (
                    "LFRONT" if id.endswith("left") else "DECKR",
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
        photo(mx, "KB", "middle between its gaps", 0.2),
        photo(my, "KB", "middle between its gaps", 0.2),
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
        src="D5+D8",
    ),
    dict(part="deck plates", material="brushed dark sheet", finish="hairlines run left to right", color=TOPC, src="DECKL+FXC"),
    dict(
        part="mixer plate", material="clear acrylic, printed black from below", finish="high gloss", color=GLOSS, src="MIXR+MIXK"
    ),
    dict(
        part="jog plate", material="aluminium", finish="spun, circular hairlines, polished edge", color="#a5a6a8", src="D13+DECKR"
    ),
    dict(part="jog ring", material="aluminium or metal coated plastic", finish="satin silver", color="#c3cbd1", src="D13"),
    dict(part="jog rim", material="rubber", finish="matt", color="#1c1c1d", src="D13"),
    dict(
        part="deck keys and CUE keys",
        material="milky translucent plastic",
        finish="silky matt, dark print, lit through the whole body",
        color=DKEY,
        src="DECKL+D14",
    ),
    dict(part="round keys", material="milky translucent face in a black collar", finish="silky matt", color=KEY, src="MIXK+D13"),
]
P.io = [
    dict(panel="rear", what="MIC in, mono 6.35 mm, with GAIN knob", count=1, src="M168"),
    dict(panel="rear", what="MAIN OUT, phono pair, level by BOOTH/MAIN switch and LEVEL knob", count=1, src="M168"),
    dict(panel="rear", what="MAIN OUT, 6.35 mm TRS", count=2, src="M168"),
    dict(panel="rear", what="USB 2.0 type B", count=1, src="M168"),
    dict(panel="rear", what="DC 15 V, 1.2 A", count=1, src="D4+D5"),
    dict(panel="rear", what="security slot", count=1, src="M168"),
    dict(panel="front", what="PHONES, 6.35 mm stereo", count=1, src="M168"),
]
P.gaps = [
    "Size: the manual states none. The 438 x 308 x 52 mm of the list are not confirmed: the only published size found (DJ TechTools, 17.2 x 12.1 x 2.6 in = 437 x 307 x 66 mm) counts sockets, popped-out front knobs, knobs and feet. The case itself is 438 x 289.9 mm and 44.1 mm high without feet, the deck face lies 46.6 mm above the desk.",
    "Height above the desk: taken over from the first S2 with the same case; the feet may be up to 1 mm off. Heights on the walls agree with the first S2 within 0.15 mm on three sharp photos.",
    "Taken over from the first S2 (source SIB) because the MK2 pictures show the same part but do not reach further: bare slots, bare holes round the shafts, wall thickness, screw wells.",
    "The manual's drawings show the phono sockets 1 and 2 and the words CUE VOL and CUE MIX the other way round; every real unit and the maker's renders agree with this packet.",
    "Key colours change with the software: the lights named here are the usual ones.",
    "Inside: no picture of the inside of the MK2 was found and nothing inside is needed from outside.",
    "Depth of the 12 screw wells and the sockets under the knobs and caps are not measured.",
    "The maker's lettering and signs (rear strip, jog plates, rear wall, front wall, underside) are blank zones on purpose.",
]
P.brief = dict(
    summary="Two-channel controller of 2013 in black: brushed deck plates, one gloss mixer plate, two jogs with a spun aluminium plate, ribbed rubber rim and silver ring, milky keys that glow all over in many colours, white frames and scales, orange effect and remix printing, light blue main and browse printing.",
    start_from="native-instruments-traktor-kontrol-s2-mk1: same case, walls, sockets, knobs, encoders, fader caps and places. Different: end walls (1.5 instead of 5.3 mm behind the ends), jogs, all deck keys, FLUX for RESET, REMIX for SAMPLES, the whole top printing and its colours, the power words, the label below.",
    new_shapes=[
        "Case: a cap of top, front and rear wall over a tray whose end walls stand 1.5 mm behind the ends, so each end looks like a flat panel in a thin frame.",
        "Jog: silver cone ring on the deck, rubber rim with 20 sunk ribbed finger fields, spun aluminium plate with a polished edge.",
        "Milky keys 2.1 mm high with a round top edge, lit through top and sides.",
        "Fader caps with leaning long sides, round long top edges and a white line over the top and both ends; saddle-shaped tempo caps.",
    ],
)
P.play = [
    "FX units: DRY/WET and knobs 1 to 3, a key beside each; the first key switches the unit or its mode.",
    "FX keys 1 and 2 in each channel send the channel to an effect unit.",
    "GAIN | FILTER, HI, MID, LOW, CUE and the channel fader: one set for channel A and one for channel B; MAIN LEVEL sets the main output.",
    "REMIX sets the level of the remix decks; the ON keys A and B switch the keys 1 to 4 to remix slots.",
    "BROWSE turns through the library, a push opens a folder; LOAD A and B put the track on the deck.",
    "Loop: MOVE and SIZE encoders (push: ACTIVE and SET), IN and OUT keys.",
    "Keys 1 to 4: cue points, stored loops or remix slots; SHIFT with a key deletes.",
    "SHIFT, SYNC, CUE, PLAY: transport; the grey words below are the functions with SHIFT (MASTER, back to the start, KEYLOCK).",
    "FLUX: after a scratch or a loop the track goes on where it would have been; SHIFT with FLUX resets the tempo.",
    "Front knobs CUE VOL and CUE MIX pop out when pushed; MIC ENGAGE switches the microphone on.",
]
for key in (
    "FXC",
    "HERO",
    "D1",
    "D13",
    "SV3",
    "TOPT",
    "TOPOFF",
    "DECKL",
    "DECKR",
    "MIXR",
    "LEND",
    "REND",
    "LFRONT",
    "FRONTR",
    "COVER",
    "LAUNCH",
    "MAC1",
    "MAC2",
    "MAC3",
    "FRONTP",
    "REARP",
):
    if os.path.exists(f"{RAW}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json", note="maker render" if key in ("COVER", "LAUNCH") else "real unit")
if os.path.exists(f"{RAW}/work/flat-top.json"):
    P.flat_file("KB", "work/flat-top.json", note="maker render from straight above")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
