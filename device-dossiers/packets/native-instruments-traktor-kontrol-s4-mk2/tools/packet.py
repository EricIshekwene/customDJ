"""Traktor Kontrol S4 MK2 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)
How the numbers were made: the maker's manual prints the top at 1:1 (300 dpi), so x and y come from there; heights come from three maker renders whose
cameras were solved together (cover, front, top) and from the front and rear drawings; the ends, the underside and all finishes come from real units.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-s4-mk2"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
MAN = "manual/traktor_kontrol_s4_mk2_manual_english.pdf"

# ---- 1. sources -----------------------------------------------------------------------------------------------------------------------
P.source("COVER", MAN, page=1, title="Manual cover: maker render, three-quarter view, 1240 px", tag="photo", tol=0.2)
P.source("M17", MAN, page=17, title="Manual p.17: whole top, artwork true to scale", tag="drw", tol=0.25)
P.source("M97", MAN, page=97, title="Manual p.97: left deck, artwork true to scale", tag="drw", tol=0.2)
P.source("M100", MAN, page=100, title="Manual p.100: jog wheel, artwork", tag="drw", tol=0.2)
P.source("M101", MAN, page=101, title="Manual p.101: effect unit 2 at 1:1, 300 dpi", tag="drw", tol=0.1)
P.source("M131", MAN, page=131, title="Manual p.131: mixer, artwork true to scale", tag="drw", tol=0.15)
P.source("M152", MAN, page=152, title="Manual p.152: rear panel drawing", tag="drw", tol=0.3)
P.source("M153", MAN, page=153, title="Manual p.153: rear panel close-up, power and USB", tag="drw", tol=0.2)
P.source("M155", MAN, page=155, title="Manual p.155: rear panel close-up, inputs", tag="drw", tol=0.2)
P.source("M156", MAN, page=156, title="Manual p.156: rear panel close-up, outputs", tag="drw", tol=0.2)
P.source(
    "M157", MAN, page=157, title="Manual p.157: front panel drawing with the side outlines of knobs and caps", tag="drw", tol=0.15
)
P.source("M158", MAN, page=158, title="Manual p.158: left deck and half the mixer at 1:1, 300 dpi", tag="drw", tol=0.1)
P.source("M205", MAN, page=205, title="Manual p.205: sockets and electrical data")
P.source("M208", MAN, page=208, title="Manual p.208: dimensions and weight")
P.source(
    "HWP", "photo/virtualdj_hwp_ni_nikontrols4mk2.png", title="Maker render from straight above, 800 px", tag="photo", tol=0.4
)
P.source(
    "FRONTR", "photo/virtualdj_front.png", title="Maker render from the front (shared with the MK1 case)", tag="photo", tol=0.3
)
P.source("B07", "photo/bonedo_NI_S4-MKII_07.jpg", title="Test unit from the front and above, 2087 px", tag="photo", tol=0.4)
P.source(
    "B08", "photo/bonedo_NI_S4-MKII_08.jpg", title="Test unit, three-quarter view from the left, 2087 px", tag="photo", tol=0.3
)
P.source(
    "B09", "photo/bonedo_NI_S4-MKII_09.jpg", title="Test unit, three-quarter view from the right, 2087 px", tag="photo", tol=0.3
)
P.source(
    "B10",
    "photo/bonedo_NI_S4-MKII_10.jpg",
    title="Test unit, rear wall, outputs and phono inputs, 2087 px",
    tag="photo",
    tol=0.35,
)
P.source("B11", "photo/bonedo_NI_S4-MKII_11.jpg", title="Test unit, rear wall, inputs and MIDI, 2087 px", tag="photo", tol=0.35)
P.source(
    "B12", "photo/bonedo_NI_S4-MKII_12.jpg", title="Test unit, rear wall, MIDI, USB and power, 2087 px", tag="photo", tol=0.35
)
P.source("B13", "photo/bonedo_NI_S4-MKII_13.jpg", title="Test unit, front wall, 2087 px", tag="photo", tol=0.35)
P.source("B14", "photo/bonedo_NI_S4-MKII_14.jpg", title="Test unit, front wall close up", tag="photo", tol=0.4)
P.source("B15", "photo/bonedo_NI_S4-MKII_15.jpg", title="Test unit, crossfader cap close up", tag="photo", tol=0.3)
P.source("B16", "photo/bonedo_NI_S4-MKII_16.jpg", title="Test unit, left deck keys close up", tag="photo", tol=0.3)
P.source(
    "B17", "photo/bonedo_NI_S4-MKII_17.jpg", title="Test unit, tempo cap, FLUX and RESET keys close up", tag="photo", tol=0.3
)
P.source("B18", "photo/bonedo_NI_S4-MKII_18.jpg", title="Test unit, channel fader caps close up", tag="photo", tol=0.3)
P.source(
    "B19", "photo/bonedo_NI_S4-MKII_19.jpg", title="Test unit, right half of the mixer, CUE and LOAD keys", tag="photo", tol=0.3
)
P.source("B20", "photo/bonedo_NI_S4-MKII_20.jpg", title="Test unit, right jog wheel close up", tag="photo", tol=0.3)
P.source(
    "B21",
    "photo/bonedo_NI_S4-MKII_21.jpg",
    title="Test unit, browse encoder, EQ knobs and round keys close up",
    tag="photo",
    tol=0.3,
)
P.source("B22", "photo/bonedo_NI_S4-MKII_22.jpg", title="Test unit, gain encoders and the step of the top", tag="photo", tol=0.3)
P.source(
    "B23",
    "photo/bonedo_NI_S4-MKII_23.jpg",
    title="Test unit, rear right corner: effect knob, MODE and DECK D keys, step, rim",
    tag="photo",
    tol=0.3,
)
P.source("B24", "photo/bonedo_NI_S4-MKII_24.jpg", title="Test unit, right deck keys and display window", tag="photo", tol=0.3)
P.source("B25", "photo/bonedo_NI_S4-MKII_25.jpg", title="Test unit, FILTER knobs, CUE keys and deck window", tag="photo", tol=0.3)
P.source(
    "LEFT",
    "photo/yimg_i-img1200x900-17918854303736vqqcvr207257.jpg",
    title="Used unit, left end seen straight on",
    tag="photo",
    tol=0.6,
)
P.source(
    "RIGHT",
    "photo/yimg_i-img1200x900-17918852352471yhth2n159007.jpg",
    title="Used unit, right end seen straight on",
    tag="photo",
    tol=0.6,
)
P.source("BOTTOM", "photo/yimg_i-img899x600-179548285982865xytbb565.jpg", title="Used unit, underside", tag="photo", tol=1.0)
P.source(
    "REARP",
    "photo/yimg_i-img1200x900-17918851853849qimwhj62465.jpg",
    title="Used unit, rear wall seen straight on",
    tag="photo",
    tol=0.6,
)

# ---- 2. body --------------------------------------------------------------------------------------------------------------------------
W = pub(500, "M208")
D = drw(321.4, "M17", "outline of the top; the manual's 338 mm counts the rear sockets and the front knobs", 0.4)
FOOT = photo(2.77, "LEFT+BOTTOM", "lowest ridge of the underside above the desk; the feet stand on a band 0.9 mm higher", 0.3)
STEP = photo(4.91, "COVER", "height of the raised strip above the deck plates, three renders solved together", 0.15)
ZD = FOOT + photo(43.3, "LEFT+M157", "lowest ridge of the underside to the deck plate", 0.3)
FXZ = ZD + STEP
SY0, SY1 = photo(48.2, "COVER", "upper edge of the step", 0.2), photo(53.1, "COVER", "foot of the step", 0.2)
CASE_B = FOOT  # level of the case bottom above the desk
P.slope(
    [(0, FXZ), (SY0, FXZ), (SY1, ZD), (D, ZD)],
    "COVER",
    note="the effect strip at the rear is a raised bar: level at 51.0 mm, a slanted face from y 48.2 down to y 53.1, then the level deck and mixer plates at 46.1 mm",
)
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S4 MK2",
    maker="Native Instruments GmbH",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2013, "B07", "test of October 2013"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
BODY, TOPC, GLOSS = "#161617", "#232324", "#0b0b0c"
P.body(
    W,
    D,
    FXZ,
    FOOT,
    corner_r=est(0.6, "corners look sharp from above on every picture", 0.4),
    published=dict(
        width_mm=pub(500, "M208"),
        depth_mm=pub(338, "M208", "with rear sockets and front knobs"),
        height_mm=pub(72.2, "M208", "desk to knob tops"),
        weight_kg=pub(3.4, "M208"),
    ),
    measured=dict(
        case_bottom_above_desk_mm=FOOT,
        deck_plate_above_desk_mm=ZD,
        raised_strip_above_deck_mm=STEP,
        step_upper_edge_y_mm=SY0,
        step_foot_y_mm=SY1,
        overall_height_mm=FXZ + photo(21.1, "COVER", "pointer rib of the effect knobs above the strip", 0.2),
    ),
    feet=dict(count=6, shape="square", centres_mm=None),
    engine=dict(
        body_color=BODY,
        face_color=BODY,
        top_color=TOPC,
        legend_color="#d6d7d8",
        legend_dim_color="#9aa0a4",
        top_roughness=0.38,
        top_metalness=0.35,
        modules=[
            dict(id="deck_left", x=[0, 153], color=TOPC),
            dict(id="mixer", x=[153, 347], color=GLOSS),
            dict(id="deck_right", x=[347, 500], color=TOPC),
        ],
    ),
    seams=[
        dict(x=drw(153.0, "M158", "gap between deck plate and mixer", 0.2)),
        dict(x=drw(347.0, "M131", "gap between mixer and deck plate", 0.2)),
    ],
)
P.specs = dict(
    power="15 V DC, 1200 mA, or USB bus with dimmed lights",
    weight_kg=3.4,
    audio="4 in, 4 out",
    jog="touch sensitive aluminium top",
)
P.check("overall height: feet + case + effect knob", P.bodyd["measured"]["overall_height_mm"]["v"], 72.2, "M208", 1.5)

# ---- 3. shapes shared by the whole Traktor family of 2013 -----------------------------------------------------------------------------------
BLACK, GREY, KEY, INK = "#19191a", "#a9abad", "#dfe7ec", "#2c2c2e"
WHITE, ORANGE, CYAN, DIM = "#d6d7d8", "#e8622a", "#38b6cc", "#9aa0a4"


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


def up(L, dz):
    return [[r, round(z + dz, 2)] for r, z in L]


# side outline of the pot knob: front drawing p.157, moved up by the 1.57 mm that the three solved renders show; heights from the panel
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
        dia=drw(15.24, "M157", "skirt of the knobs in the front view", 0.15),
        h=photo(20.56, "COVER", "top face above its panel, three renders solved together", 0.16),
        top_dia=drw(8.33, "M157", "flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        body_dia_bottom=drw(11.9, "M157", "at 5.7 mm", 0.15),
        body_dia_top=drw(10.9, "M157", "at 19.8 mm", 0.15),
        gap_under_skirt=photo(0.4, "COVER", "skirt underside above the panel", 0.2),
        pointer_top=photo(21.1, "COVER", "top of the white rib", 0.2),
        pointer_w=drw(1.0, "M158", "white rib", 0.1),
        flute_count=drw(12, "M131", "grooves on the drawn knobs; counted again on the test unit", 0),
        ring_print_outer_dia=drw(17.5, "M131", "printed ring round the knob", 0.15),
    ),
    profile=dict(
        kind="turned, 12 grooves, white rib",
        c="drw",
        src="M157+COVER",
        tol=0.2,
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
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M131", "ends of the printed ring", 6)),
    mount="push fit on the shaft",
    refs=[("M157", "side outline"), ("M131", "plan of every knob"), ("B21", "HI and MID knobs close up"), ("COVER", "heights")],
    build=["Revolve the outline.", "Cut 12 round grooves 30 degrees apart.", "Add the white rib that bends over the edge."],
    unknown=["shaft bore", "detent in the middle"],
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
        dia=drw(15.1, "M131", "skirt", 0.2),
        h=photo(15.75, "COVER", "top above the raised strip", 0.3),
        ring_dia=drw(17.6, "M131", "printed ring", 0.15),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color=BLACK, ribs=12),
    dims=dict(
        gap_under_skirt=photo(1.7, "COVER", "skirt underside above the strip", 0.3),
        body_dia_bottom=photo(11.9, "COVER", "same body as the pot knob", 0.3),
        flute_count=photo(12, "B22", "counted", 0),
        dish_dia=photo(9.4, "B22", "raised rim of the dished top", 0.4),
        dish_depth=est(0.5, "shallow bowl on the close-up", 0.3),
    ),
    profile=dict(
        kind="turned, 12 grooves, dished top",
        c="photo",
        src="COVER+B22",
        tol=0.3,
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
    refs=[("B22", "three gain encoders close up"), ("M131", "plan"), ("COVER", "height")],
    build=["Revolve the outline.", "Cut 12 round grooves.", "Shallow bowl in the top."],
    unknown=["detents per turn"],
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
for id, name, col, src in (
    ("encoder_loop", "Loop encoder knob (MOVE, SIZE)", BLACK, "B24"),
    ("encoder_browse", "BROWSE encoder knob", GREY, "B21"),
):
    P.part(
        id,
        name,
        "encoder",
        dict(
            dia=photo(18.88, "COVER", "skirt", 0.2),
            h=drw(
                15.95,
                "M157",
                "11.08 mm above the strip level in the front view, plus the step; the solved cover gives the same",
                0.15,
            ),
            ring_dia=drw(
                23.0 if id == "encoder_loop" else 21.26,
                "M158" if id == "encoder_loop" else "M131",
                "printed ring, outer edge",
                0.15,
            ),
        ),
        look=dict(
            type="encoder",
            style="large encoder_large fluted" + (" grey" if col == GREY else ""),
            cap_color=col,
            body_color=col,
            ribs=16,
        ),
        dims=dict(
            gap_under_skirt=photo(2.15, "COVER", "skirt underside above the panel", 0.2),
            skirt_top=photo(3.9, "COVER", "upper edge of the straight skirt", 0.2),
            body_dia_bottom=photo(15.66, "COVER", "at 6.7 mm", 0.2),
            body_dia_top=photo(15.04, "COVER", "at 15.2 mm", 0.2),
            flute_count=drw(16, "M158", "grooves on the drawn knob; counted again on the cover", 0),
            dish_dia=drw(12.4, "M158", "edge of the dished top", 0.3),
            dish_floor_dia=drw(7.2, "M158", "flat floor", 0.3),
            dish_depth=est(0.6, "shallow bowl on the close-ups", 0.3),
        ),
        profile=dict(
            kind="turned, 16 grooves, dished top",
            c="photo",
            src="COVER+M157",
            tol=0.2,
            base="the panel it stands on",
            solids=[dict(rz=ENC)]
            + flutes(16, 7.83, 6.9, 7.52, 15.4, 2.0, 0.4, 0)
            + [dict(cyl=[6.0, 3.0], colour="#b9bcbf", metal=True)],
        ),
        material="plastic with a soft-touch feel",
        colour=col,
        finish="satin black, no pointer" if col == BLACK else "satin light grey, no pointer",
        detail=[
            "16 round grooves; their lower ends are round.",
            "It stands clear of the panel, the bright metal shaft of the encoder shows under the skirt.",
        ],
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
        refs=[
            ("COVER", "heights and skirt"),
            ("M158" if col == BLACK else "M131", "plan"),
            (src, "close up"),
            ("M157", "side view"),
        ],
        build=["Revolve the outline.", "Cut 16 round grooves 22.5 degrees apart.", "Shallow bowl in the top."],
        unknown=["detents per turn"],
        same_as=None if id == "encoder_loop" else "encoder_loop (other colour)",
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
RIBF = [[1.0, 15.7], [1.0, 16.1], [6.4, 16.1], [7.0, 15.85], [7.4, 15.4], [7.47, 14.9], [7.0, 14.9]]
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(
        dia=photo(18.88, "COVER", "skirt", 0.2),
        h=photo(15.9, "COVER", "flat top above the mixer plate", 0.2),
        top_dia=drw(12.5, "M158", "flat top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted grey", cap_color=GREY, body_color=GREY, ribs=16),
    dims=dict(
        gap_under_skirt=photo(1.5, "COVER", "skirt underside above the panel", 0.2),
        skirt_top=photo(3.2, "COVER", "upper edge of the straight skirt", 0.2),
        body_dia_bottom=photo(15.24, "COVER", "at 6.6 mm", 0.3),
        body_dia_top=photo(14.64, "COVER", "at 15.15 mm", 0.3),
        pointer_w=drw(1.15, "M158", "white mark", 0.1),
        pointer_len=drw(2.95, "M158", "white mark, from r 6.0 to r 8.9 in the drawing", 0.3),
        flute_count=drw(16, "M158", "grooves on the drawn knob", 0),
        ring_print_outer_dia=drw(21.6, "M158", "printed ring", 0.1),
    ),
    profile=dict(
        kind="turned, 16 grooves, white mark",
        c="photo",
        src="COVER+M158",
        tol=0.25,
        base="the panel it stands on",
        solids=[dict(rz=FIL)]
        + flutes(16, 7.6, 6.8, 7.32, 15.3, 2.0, 0.4, 0)
        + [dict(pts=RIBF, d=1.15, turn=270, colour="#f4f4f4"), dict(cyl=[8.0, 2.4], colour="#0c0c0d")],
    ),
    material="plastic with a soft-touch feel",
    colour=GREY,
    finish="satin light grey, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=drw(314, "M158", "ends of the printed ring", 4)),
    mount="push fit on the shaft",
    refs=[("M158", "plan at 1:1"), ("COVER", "height and skirt"), ("B21", "same family beside it")],
    build=["Revolve the outline.", "Cut 16 round grooves.", "White mark on the top edge."],
    unknown=["shaft bore", "middle detent"],
)
# ---- caps ---------------------------------------------------------------------------------------------------------------------------------------
CAP_X = [
    [-10.1, 1.5],
    [-9.85, 14.4],
    [-9.55, 15.05],
    [-8.9, 15.3],
    [8.9, 15.3],
    [9.55, 15.05],
    [9.85, 14.4],
    [10.1, 1.5],
]  # seen along the short side
CAP_Y = [
    [-4.25, 1.5],
    [-2.75, 14.3],
    [-2.35, 15.0],
    [-1.7, 15.3],
    [1.7, 15.3],
    [2.35, 15.0],
    [2.75, 14.3],
    [4.25, 1.5],
]  # seen from the end
grown = lambda L, g: [[round(x + (g if x > 0 else -g), 2), round(z + (g if z > 5 else 0), 2)] for x, z in L]
CAPS = dict(
    kind="wedge with a white line across the top and down both ends",
    c="photo",
    src="COVER+M157",
    tol=0.25,
    base="the plate the fader sits in",
    solids=[
        dict(pts=CAP_X, d=20, within=dict(pts=CAP_Y, d=40, turn=90)),
        dict(pts=grown(CAP_X, 0.05), d=1.0, colour="#f2f2f2"),
        dict(box=[5.0, 1.2, 1.6], at=[0, 0, 0], colour="#0c0c0d"),
    ],
)
for id, name, typ, rot in (
    ("fader_cap", "Channel fader cap", "channel_fader", None),
    ("cross_cap", "Crossfader cap", "crossfader", 90),
):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(20.2, "COVER", "long side at the foot", 0.2),
                d=photo(8.5, "COVER", "short side at the foot", 0.2),
                h=drw(
                    15.3,
                    "M157",
                    "10.38 mm above the strip level in the front view, plus the step; the solved front render gives 15.29",
                    0.15,
                ),
                color="#121213",
                line=True,
                line_color="#f2f2f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            top_w=photo(19.6, "COVER", "long side at the top", 0.2),
            top_d=photo(5.1, "COVER", "short side at the top, before the rounding", 0.3),
            edge_r=photo(0.8, "B15", "rounded top edges", 0.2),
            foot_above_plate=photo(1.5, "COVER", "gap under the cap", 0.2),
            line_w=drw(1.0, "M158", "white line", 0.1),
        ),
        profile=CAPS,
        material="ABS",
        colour="#121213",
        finish="fine matt texture, white line",
        detail=["Same cap for the four channel faders and, turned a quarter, for the crossfader."],
        motion=dict(
            kind="slide",
            axis="y" if typ == "channel_fader" else "x",
            travel_mm=(
                drw(45.3, "M158", "first to last line of the scale", 0.3)
                if typ == "channel_fader"
                else drw(42.4, "M158", "first to last line of the scale, both sides of the middle", 0.4)
            ),
        ),
        mount="push fit on the fader stem",
        refs=[
            ("M157", "height"),
            ("COVER", "all outlines"),
            ("B18" if id == "fader_cap" else "B15", "close up"),
            ("M158", "plan"),
        ],
        build=[
            "Loft from the foot to the top outline.",
            "Round the top edges 0.8 mm.",
            "White line 1 mm wide over the top and down both ends.",
        ],
        unknown=["stem under the cap"],
        same_as=None if id == "fader_cap" else "fader_cap (turned a quarter)",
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
            w=drw(17.0, "M158", "across", 0.15),
            d=drw(16.1, "M158", "along the slot", 0.15),
            h=photo(11.9, "LEFT+B17", "top of the ridge above the deck plate; the front drawing shows it 3.4 mm too high", 0.3),
            color="#151516",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        foot_above_plate=photo(0.7, "LEFT", "gap under the cap", 0.3),
        ridge_d=photo(5.2, "LEFT", "flat ridge", 0.3),
        line_w=drw(1.2, "M158", "white line", 0.1),
    ),
    profile=dict(
        kind="saddle",
        c="photo",
        src="LEFT+M158",
        tol=0.4,
        base="the deck plate",
        solids=[
            dict(pts=TEMPO, d=17.0, turn=90, round=0.3),
            dict(box=[17.06, 1.2, 0.3], at=[0, 0, 11.63], colour="#f2f2f2"),
            dict(box=[0.06, 1.5, 11.0], at=[-8.5, 0, 0.8], colour="#f2f2f2"),
            dict(box=[0.06, 1.5, 11.0], at=[8.5, 0, 0.8], colour="#f2f2f2"),
            dict(box=[8.0, 1.1, 1.0], colour="#0c0c0d"),
        ],
    ),
    material="ABS",
    colour="#151516",
    finish="satin black, white line across the ridge and down both ends",
    motion=dict(kind="slide", axis="y", travel_mm=drw(56.5, "M158", "first to last line of the scale", 0.3)),
    mount="push fit on the fader stem",
    refs=[("B17", "close up"), ("LEFT", "side outline"), ("M158", "plan"), ("M157", "width")],
    build=["Extrude the saddle outline 17 mm.", "White line 1.2 mm wide over the ridge and down both ends."],
    unknown=["stem under the cap"],
)
# ---- keys -----------------------------------------------------------------------------------------------------------------------------------------
OFFW = "Unlit it is milky white with dark printed words; lit, the whole key glows and the words stay dark."
KH = photo(2.1, "COVER", "top of the key above its plate", 0.2)
KI = [[0, 0], [0, 1.35], [0.12, 1.75], [0.4, 2.0], [0.8, 2.1]]  # side of every milky key: [how far the side moves in, height]


def key(id, name, w, d, ow, od, src, refs, corner=1.3, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=w, d=d, h=KH, corner_r=photo(corner, "B25" if "B25" in P.src else "B24", "corner of the key seen from above", 0.3)
        ),
        look=dict(type="button", style="rect lit_full", cap_color=KEY),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=drw(1.0, src, "corner of the opening", 0.2),
            top_edge_r=photo(0.8, "B16", "soft top edge", 0.3),
        ),
        profile=dict(kind="slab with a soft top edge", c="photo", src="COVER+B16", tol=0.2, base="its plate", inset=KI),
        material="translucent silicone or plastic with a printed top",
        colour=KEY,
        finish="silky matt, milky",
        light=kw.pop("light", dict(colour=KEY, where="the whole key", off="milky white")),
        detail=[OFFW] + kw.pop("detail", []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key over a tact switch", 0.3)),
        refs=refs,
        build=["Rounded slab with a soft top edge.", "Print the word dark on top.", "Emission through the whole body."],
        unknown=["how deep the key goes under the plate"],
        **kw,
    )


key(
    "key_transport",
    "Large key (1 to 4, SHIFT, SYNC, CUE, PLAY)",
    drw(18.41, "M158", "key", 0.1),
    drw(14.87, "M158", "key", 0.1),
    drw(19.14, "M158", "opening", 0.1),
    drw(15.58, "M158", "opening", 0.1),
    "M158",
    [("M158", "plan at 1:1"), ("B24", "close up"), ("B16", "from the front")],
)
key(
    "key_loop",
    "Wide key (loop IN and OUT, remix slots)",
    drw(18.42, "M158", "key", 0.1),
    drw(10.04, "M158", "key", 0.1),
    drw(19.13, "M158", "opening", 0.1),
    drw(10.78, "M158", "opening", 0.1),
    "M158",
    [("M158", "plan at 1:1"), ("B24", "close up"), ("B16", "from the front")],
)
key(
    "key_cue",
    "Headphone CUE key",
    drw(19.05, "M158", "key", 0.1),
    drw(11.02, "M158", "key", 0.1),
    drw(19.75, "M158", "as the gap of the other keys", 0.2),
    drw(11.75, "M158", "as the gap of the other keys", 0.2),
    "M158",
    [("M158", "plan at 1:1"), ("B25", "close up"), ("COVER", "height")],
)


def round_key(id, name, dia, face, h, src, refs, outer=None, silver=None, detail=(), same_as=None):
    """black collar with a milky face; outer: a second black ring round the collar; silver: a printed bright ring round that"""
    r, f, t = float(dia) / 2, float(face) / 2, float(h)
    solids = [
        dict(rz=[[r, -1.0], [r, t - 1.0], [r - 0.35, t - 0.5], [r - 0.9, t - 0.3], [f, t - 0.3], [f, -1.0], [r, -1.0]]),
        dict(rz=[[f, -1.0], [f, t - 0.15], [f - 0.4, t], [0, t + 0.05]], colour=KEY),
    ]
    dims = dict(
        opening_dia=photo(2 * r + 0.3, "B23", "thin dark gap round the collar", 0.2),
        face_dia=face,
        collar_h=photo(t - 0.3, "B23", "black collar", 0.3),
        shoulder_r=photo(0.8, "B23", "round shoulder of the collar", 0.3),
    )
    size = dict(dia=dia, h=h)
    if outer:
        o = float(outer) / 2
        solids.append(
            dict(rz=[[r + 0.35, -0.5], [o, -0.5], [o, 0.6], [o - 0.3, 1.0], [o - 0.7, 1.1], [r + 0.35, 0.9], [r + 0.35, -0.5]])
        )
        dims.update(
            ring_dia=outer,
            ring_h=photo(1.1, "B23", "second ring round the collar", 0.4),
            opening_dia=photo(float(outer) - 0.2, "B23", "hole under the second ring", 0.4),
        )
        size["dia"] = outer
    if silver:
        dims.update(printed_ring_dia=silver)
    P.part(
        id,
        name,
        "button",
        size,
        look=dict(type="button", style="round_icon", light="#e8f0f4", hole_dia=round(2 * r + 0.3, 2), cap_color=KEY),
        dims=dims,
        profile=dict(kind="black collar with a milky face", c="photo", src="B23+B21", tol=0.3, base="its plate", solids=solids),
        material="black plastic collar, milky translucent face",
        colour="#151516",
        finish="collar satin, face silky matt",
        light=dict(colour="#e8f0f4", where="only the face", off="milky white"),
        detail=list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "key over a tact switch", 0.3)),
        refs=refs,
        build=["Black collar with a rounded shoulder.", "Milky face let into it, slightly domed.", "Only the face glows."]
        + (["Second black ring round it."] if outer else []),
        unknown=["how deep it goes under the plate"],
        same_as=same_as,
    )


RH = photo(1.8, "B17+B23", "top of the face above the plate", 0.4)
round_key(
    "key_round",
    "Round key",
    drw(8.53, "M158", "black collar", 0.1),
    drw(6.16, "M158", "milky face", 0.1),
    RH,
    "M158",
    [
        ("M158", "plan at 1:1"),
        ("B17", "FLUX and RESET close up"),
        ("B23", "effect key close up"),
        ("B21", "three keys from above"),
    ],
)
round_key(
    "key_mode",
    "MODE key",
    drw(8.54, "M101", "black collar", 0.1),
    drw(6.43, "M101", "milky face", 0.1),
    RH,
    "M101",
    [("M101", "plan at 1:1"), ("B23", "close up")],
    detail=["Three dark bars are printed on the face."],
    same_as="key_round with a sign",
)
round_key(
    "key_deck",
    "DECK key",
    drw(8.53, "M97", "black collar", 0.2),
    drw(6.16, "M97", "milky face", 0.2),
    RH,
    "M97",
    [("M97", "plan"), ("B23", "close up"), ("B20", "DECK D from the front")],
    outer=drw(10.9, "M97", "second black ring", 0.25),
    detail=["A second black ring stands round the collar."],
)
round_key(
    "key_load",
    "LOAD key",
    drw(8.53, "M97", "black collar", 0.2),
    drw(6.16, "M97", "milky face", 0.2),
    RH,
    "M97",
    [("M97", "plan"), ("B20", "LOAD from the front"), ("B19", "close up")],
    outer=drw(10.9, "M97", "second black ring", 0.25),
    silver=drw(13.0, "M97", "outer edge of the printed light ring", 0.25),
    detail=[
        "A second black ring stands round the collar, a printed light grey ring lies round that.",
        "A dark triangle points down on the face.",
    ],
)
# ---- jog wheel ------------------------------------------------------------------------------------------------------------------------------------
JX, JY = {"left": drw(76.57, "M158", "centre", 0.1), "right": drw(423.44, "M17", "centre", 0.2)}, drw(
    125.18, "M97", "centre", 0.15
)
JT = photo(
    17.6,
    "B07+B08+B09",
    "top of the aluminium plate above the deck plate; three solved photos 17.4, single photos 17.5 to 17.8",
    0.3,
)
RINGO = [[59.6, 0], [63.08, 0], [63.0, 0.25], [60.25, 3.0], [59.6, 3.0], [59.6, 0]]
P.part(
    "jog_ring",
    "Jog wheel, silver ring on the deck plate",
    "ring",
    dict(dia=drw(126.17, "M158", "outer edge", 0.1), h=photo(3.0, "B20", "upper edge of the ring", 0.4)),
    look=dict(type="ring"),
    dims=dict(
        top_dia=photo(120.3, "B20", "upper, inner edge", 0.5),
        opening_dia=drw(125.8, "M158", "hole in the plate, hidden under the ring", 0.6),
    ),
    profile=dict(
        kind="low cone: it leans 45 degrees up to the wheel", c="photo", src="M158+B20", tol=0.4, base="deck plate", rz=RINGO
    ),
    material="aluminium",
    colour="#c9d3da",
    finish="satin silver, hairlines round the ring",
    refs=[("M158", "both edges at 1:1"), ("B20", "ring close up"), ("B17", "ring close up")],
    build=["Revolve the low cone.", "Satin metal with hairlines round the ring."],
)
RIM = [
    [0, 3.4],
    [58.5, 3.4],
    [59.3, 3.6],
    [59.3, 4.0],
    [58.1, 5.95],
    [56.0, 8.3],
    [54.2, 10.7],
    [52.4, 12.9],
    [50.5, 15.1],
    [48.75, 17.0],
    [48.15, 17.5],
    [47.5, 17.5],
    [47.0, 17.1],
    [46.9, 15.6],
    [0, 15.6],
]
P.part(
    "jog_rim",
    "Jog wheel, ribbed rim",
    "jog",
    dict(
        dia=photo(118.6, "B07+B08", "widest edge", 0.4),
        top_dia=photo(94.5, "COVER", "upper edge round the plate", 0.6),
        h=photo(17.5, "B07+B08+B09", "upper edge above the deck plate", 0.3),
    ),
    look=dict(
        type="jog_wheel", style="scalloped metal", top_finish="metal", top_color="#8f8c90", rim_color="#1a1a1b", scallops=28
    ),
    dims=dict(
        field_count=photo(28, "B20", "finger fields", 2), gap_under_rim=photo(0.4, "B20", "dark gap between ring and rim", 0.2)
    ),
    profile=dict(kind="cone with finger fields", c="photo", src="B07+B08+B20", tol=0.4, base="deck plate", rz=RIM),
    material="plastic with a rubbery finish",
    colour="#1a1a1b",
    finish="fine matt black",
    refs=[("B20", "rim close up"), ("COVER", "whole wheel"), ("M100", "plan")],
    build=["Revolve the outline.", "Finger fields round the slope, each with raised ribs."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
)
P.part(
    "jog_plate",
    "Jog wheel, aluminium plate",
    "jog",
    dict(
        dia=photo(93.04, "B07+B08+B09", "outer edge of the bright bevel", 0.4),
        h=photo(2.0, "B20", "from the floor of the rim to the top", 0.5),
    ),
    look=dict(type="jog_plate"),
    dims=dict(top_dia=drw(91.48, "M97", "flat face", 0.2), bevel=photo(0.8, "B20", "bright polished edge", 0.3)),
    profile=dict(
        kind="disc with a polished bevel",
        c="photo",
        src="B20+M97",
        tol=0.4,
        base="15.6 mm above the deck plate",
        rz=[[0, 0], [46.52, 0], [46.52, 1.2], [45.74, 2.0], [0, 2.0]],
    ),
    material="aluminium",
    colour="#8f8c90",
    finish="spun metal, circular hairlines, bright bevel",
    detail=["Touch sensitive.", "The white sign in the middle is the maker's TRAKTOR logo: a blank zone of 31 mm."],
    refs=[("B20", "plate close up"), ("M97", "plan")],
    build=["Flat disc with a polished 0.8 mm bevel.", "Circular brushed texture (anisotropic)."],
    motion=dict(kind="rotate and touch", axis="z", range_deg=None),
)
# ---- windows and lights ---------------------------------------------------------------------------------------------------------------------------
P.part(
    "display",
    "Deck display window",
    "display",
    dict(
        w=drw(100.9, "M158", "window", 0.1),
        d=drw(14.81, "M158", "window", 0.1),
        h=est(0.05, "lies flush in the plate on the close-up", 0.2),
        corner_r=drw(0.8, "M158", "corner", 0.2),
    ),
    look=dict(type="display", style="segment", accent="#f39223"),
    dims=dict(
        opening_w=drw(101.4, "M158", "opening", 0.1),
        opening_d=drw(15.4, "M158", "opening", 0.1),
        opening_corner_r=drw(1.0, "M158", "corner", 0.2),
    ),
    material="smoked acrylic",
    colour="#101013",
    finish="gloss",
    light=dict(colour="orange and white words, blue DECK A or B, orange 7-segment figures", where="behind the window"),
    detail=[
        "Fixed lit words: ON AIR (in a box), REMIX (in a box), DECK A or B, DECK C or D, KEYLOCK, MASTER.",
        "Two orange 7-segment figures at the right end.",
    ],
    refs=[("M158", "window and words at 1:1"), ("B24", "window switched off")],
    build=["Gloss slab flush with the plate.", "Words behind it, dark when off."],
    unknown=["thickness"],
)
for id, name, w, d, col, refs, kw in (
    (
        "led_deck",
        "Channel letter window",
        drw(12.9, "M158", "window", 0.1),
        drw(2.4, "M158", "window", 0.1),
        "#e4ecf0",
        [("M158", "plan at 1:1"), ("B25", "close up")],
        dict(light=dict(colour="white, or blue when the channel plays a deck in focus", where="whole bar", off="milky white")),
    ),
    (
        "led_icon",
        "Status sign (SNAP, MASTER, QUANT)",
        drw(4.0, "M131", "sign", 0.3),
        drw(3.56, "M131", "sign", 0.2),
        "#e4ecf0",
        [("M131", "plan"), ("B21", "close up")],
        dict(light=dict(colour="orange", where="the sign", off="white outline")),
    ),
    (
        "led_arrow",
        "Fader pick-up arrow",
        drw(3.0, "M158", "arrow", 0.1),
        drw(3.1, "M158", "arrow", 0.1),
        "#5fd0ea",
        [("M158", "plan at 1:1"), ("COVER", "place")],
        dict(light=dict(colour="blue", where="the arrow", off="dark, hardly visible")),
    ),
):
    P.part(
        id,
        name,
        "led",
        dict(w=w, d=d, h=est(0.03, "lit window in the gloss plate, flush", 0.1)),
        look=dict(type="led", light=col),
        profile=(
            dict(kind="arrow", c="drw", src="M158", tol=0.1, base="mixer plate", xy=[[-1.5, 0], [1.5, -1.55], [1.5, 1.55]])
            if id == "led_arrow"
            else None
        ),
        material="clear window in the printed acrylic plate",
        colour=col,
        finish="gloss, flush with the plate",
        refs=refs,
        build=["Emissive window flush with the mixer plate."],
        **kw,
    )
for id, name, n, pitch, w, d, src in (
    ("meter_channel", "Channel level meter, 7 lights", 7, 6.5, 1.35, 5.05, "M158"),
    ("meter_main", "Main level meter, 5 lights", 5, 5.0, 1.3, 4.05, "M131"),
):
    P.part(
        id,
        name,
        "led",
        dict(
            w=drw(w, src, "one bar", 0.1),
            d=drw((n - 1) * pitch + d, src, "whole row", 0.15),
            h=est(0.03, "lit windows in the gloss plate, flush", 0.1),
        ),
        look=dict(type="led_meter", style="gloss window"),
        dims=dict(
            led_d=drw(d, src, "one bar", 0.1),
            led_pitch=drw(pitch, src, "from bar to bar", 0.05),
            leds_below_window_top=est(-0.02, "seen through the plate, flush", 0.1),
        ),
        light=dict(
            colour="blue, the two rear ones orange" if n == 7 else "blue, the rear one orange (CLIP)",
            count=n,
            off="pale grey bars",
        ),
        material="clear windows in the printed acrylic plate",
        colour="#b9c0c4",
        finish="gloss, flush with the plate",
        refs=[(src, "plan"), ("B22" if n == 5 else "COVER", "close up")],
        build=[f"{n} emissive bars {pitch} mm apart, flush with the mixer plate."],
    )

# ---- 4. case pieces: shell, tray, end panels, six let-in plates ------------------------------------------------------------------------------
CX, CY = float(W) / 2, float(D) / 2
zd, zf = float(ZD), float(FXZ)
SPL = ZD - photo(35.3, "LEFT+B10+B14", "joint between shell and tray, below the deck plate", 0.35)
sp = float(SPL)
yz = lambda L: [[round(y - CY, 2), round(z, 2)] for y, z in L]
arc = lambda cy, cz, r, a0, a1, n=6: [
    (cy + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
SHELL = yz(
    [(0, sp + 0.12), (0, sp + 35.8), (0.3, sp + 35.8), (0.3, sp + 37.2)]
    + arc(3.0, sp + 37.2, 3.0, 180, 90)
    + [(float(SY0), zf), (float(SY1), zd)]
    + arc(318.0, zd - 3.4, 3.4, 90, 0)
    + [(321.4, sp + 31.7), (321.1, sp + 31.7), (321.1, sp + 30.9), (321.4, sp + 30.9), (321.4, sp + 0.12)]
)
END = [(3.1, 2.0), (48.6, 1.9), (52.2, -3.8), (318.5, -3.5), (318.5, -35.2), (302.8, -38.8), (18.4, -38.6), (2.7, -35.0)]
END_Z = [(y, zd + z) for y, z in END]
TP = photo(
    2.0,
    "B22+B25",
    "ghost letters at the edge of the clear mixer plates: the print looks 1.1 mm lower than the surface, so the clear plate is 1.7 to 2.5 mm thick",
    0.4,
)
EIN = photo(2.3, "LEFT+RIGHT", "from the outer edge to the face of the end panel", 0.5)
ETH = est(2.0, "a let-in cover like the top plates", 1.0)
PT = float(TP)
PLATES = {  # x0, x1, y0, y1, level of the top face above the desk
    "plate_fx_left": (0.7, 152.3, 13.0, 48.2, FXZ),
    "plate_gain": (153.6, 346.9, 13.0, 48.2, FXZ),
    "plate_fx_right": (347.7, 499.3, 13.0, 48.2, FXZ),
    "plate_deck_left": (0.7, 152.3, 53.3, 308.6, ZD),
    "plate_mixer": (153.2, 347.0, 53.5, 309.4, ZD),
    "plate_deck_right": (347.7, 499.3, 53.3, 308.6, ZD),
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
# places on the rear wall: x from the left as seen from above, height above the joint
RCA_X, RCA_H = {"out_2": 407.4, "out_1": 390.4, "in_4": 264.6, "in_3": 247.6, "in_2": 167.4, "in_1": 150.4}, 13.75
JACK_X, JACK_H = {"main_out_2": 368.0, "main_out_1": 350.1, "mic": 204.4, "footswitch": 128.0}, 12.1
RKNOB_X, RKNOB_H = {"volume": 331.0, "gain": 223.55}, 12.05
SW_X, SW_H = {"booth_main": 308.78, "line_phono_b": 283.65, "line_phono_a": 183.6}, 13.25
DIN_X, DIN_H = {"midi_out": 101.3, "midi_in": 79.7}, 16.25
FK_X, FK_H = {"cue_mix": 368.0, "cue_vol": 394.0, "mic_vol": 445.9}, 11.3
rz_ = lambda h: SPL + photo(h, "B10+B11+B12", "above the joint of shell and tray, flattened photos", 0.35)
fz_ = lambda h: SPL + photo(h, "B13+B14", "above the joint of shell and tray, flattened photos", 0.35)
rx_ = lambda x: photo(x, "B10+B11+B12+M152", "three photos solved together, tied to the rear drawing", 0.35)
fx_ = lambda x: photo(x, "B13+B14+M157", "two photos solved together, tied to the front drawing", 0.35)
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
    [hole(x, sp + RCA_H, 13.96, 3.0, True) for x in RCA_X.values()]
    + [hole(x, sp + JACK_H, 10.1, 6.0, True) for x in JACK_X.values()]
    + [hole(x, sp + RKNOB_H, 14.77, 5.0, True) for x in RKNOB_X.values()]
)
CUTS += [hole(x, sp + DIN_H, 17.8, 3.0, True) for x in DIN_X.values()] + [
    slab(x, sp + SW_H, 8.6, 3.8, 3.0, True) for x in SW_X.values()
]
CUTS += [
    slab(429.95, sp + 30.95, 7.9, 3.9, 8.0, True),
    slab(54.25, sp + 11.35, 12.7, 11.3, 3.0, True),
    slab(38.55, sp + 11.3, 9.5, 11.6, 3.0, True),
    hole(22.9, sp + 11.3, 15.3, 4.0, True),
]
CUTS += [hole(x, sp + FK_H, 16.6, 10.0, False) for x in FK_X.values()] + [hole(332.2, sp + FK_H, 15.0, 3.0, False)]
P.part(
    "bottom_case",
    "Case shell: walls, rim, step and the bed of the top plates",
    "chassis",
    dict(w=W, d=D, h=FXZ - SPL),
    look=dict(type="chassis"),
    dims=dict(
        joint_above_desk=SPL,
        rear_rim_d=photo(13.0, "B23+B08", "raised rim between the rear edge and the top plates, same level as they", 0.3),
        front_rim_d=photo(12.4, "B07+B15", "level rim in front of the deck plates, up to the round front edge", 0.4),
        rear_edge_r=photo(3.0, "LEFT+B10", "round upper edge at the rear", 0.5),
        front_edge_r=photo(3.4, "LEFT+B15", "round upper edge at the front", 0.4),
        rear_groove_above_joint=photo(35.8, "B10+B11", "lower edge of the groove under the round edge, 1.4 high, 0.3 deep", 0.35),
        front_groove_above_joint=photo(
            30.9, "B13+B14", "lower edge of the groove under the round edge, 0.8 high, 0.3 deep", 0.35
        ),
        pocket_depth=TP,
        end_recess_depth=EIN + ETH,
        wall=est(2.5, "usual wall of a moulded case this size", 0.8),
    ),
    profile=dict(
        kind="end outline pulled along the width, with the cut-outs",
        c="photo",
        src="LEFT+B10+B14+B08",
        tol=0.5,
        base="desk",
        solids=[dict(pts=SHELL, d=float(W), turn=90)] + CUTS,
    ),
    material="ABS",
    colour=BODY,
    finish="fine matt texture; the round upper edges are a little smoother",
    detail=[
        "One moulding: rear wall, front wall, raised rear rim, step and front rim. In the real unit it is hollow; the solid block here only closes the view under the plates.",
        "A groove 0.3 mm deep runs along the rear and the front wall under the round upper edge.",
        "Both ends have a wide recess for the end panel; its frame is about 3 mm wide.",
        "The slanted step between the raised strip and the deck level belongs to this piece, matt black.",
        "Six let-in plates fill the top, flush with the rims; the gaps between them are 0.5 mm.",
    ],
    refs=[
        ("LEFT", "end outline, groove, joint and recess"),
        ("B10", "rear wall"),
        ("B14", "front wall"),
        ("B08", "step and rims"),
        ("M17", "outline from above"),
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
            (0.1, -35.7),
            (1.6, -38.2),
            (20.0, -43.3),
            (24.0, -42.4),
            (53.3, -42.4),
            (53.4, -43.3),
            (57.6, -42.4),
            (263.0, -42.4),
            (266.0, -43.3),
            (267.2, -43.3),
            (267.4, -42.4),
            (298.3, -42.4),
            (300.4, -43.3),
            (320.8, -38.25),
            (321.35, -35.7),
        )
    ]
    + [(321.4, sp - 0.12)]
)
SCREWS = [
    (473.5, 19.5),
    (441.6, 18.4),
    (379.7, 19.3),
    (256.0, 15.8),
    (158.8, 19.1),
    (13.3, 15.9),
    (474.8, 96.6),
    (308.3, 118.5),
    (192.1, 118.7),
    (487.2, 184.9),
    (360.8, 184.8),
    (146.5, 184.8),
    (13.2, 184.9),
    (308.1, 210.6),
    (191.8, 210.6),
    (407.2, 255.6),
    (93.1, 255.6),
    (480.4, 307.8),
    (310.3, 302.8),
    (190.0, 302.8),
    (19.8, 307.7),
]
WELL = est(9.0, "deep screw wells, their floor is dark on every picture", 4)
FEET = [(x, y) for y in (36.6, 284.5) for x in (49.6, 250.0, 450.4)]
P.part(
    "bottom_tray",
    "Bottom tray",
    "chassis",
    dict(w=W, d=D, h=SPL - FOOT),
    look=dict(type="chassis"),
    dims=dict(
        plane_above_desk=ZD - photo(42.4, "LEFT+BOTTOM", "flat underside", 0.3),
        ridge_h=photo(0.9, "LEFT+BOTTOM", "four raised edges across the whole width", 0.3),
        screw_well_dia=photo(7.6, "BOTTOM", "21 round wells, one of them (474.8, 96.6) smaller", 0.6),
        screw_well_depth=WELL,
        rear_bevel_deg=est(16, "slope of the outline between y 1.6 and y 20", 3),
    ),
    profile=dict(
        kind="end outline pulled along the width, with screw wells and end recesses",
        c="photo",
        src="LEFT+BOTTOM",
        tol=0.5,
        base="desk",
        solids=[dict(pts=TRAY, d=float(W), turn=90), endcut(-1), endcut(1)]
        + [
            dict(
                cyl=[5.6 if y == 96.6 else 7.6, 20],
                at=[round(x - CX, 2), round(y - CY, 2), round(zd - 42.4 + float(WELL) - 20, 2)],
                cut=True,
            )
            for x, y in SCREWS
        ],
    ),
    material="ABS",
    colour="#18181a",
    finish="fine matt texture",
    detail=[
        "A tray of its own, its joint with the shell runs round the whole unit 10.8 mm above the desk.",
        "Seen from the end the underside rises 18 mm before the front and rear edge like the bottom of a boat.",
        "Four sharp edges 0.9 mm high run across the whole width at y 20, 53.4, 266 and 300.4: the bands between them carry the feet.",
        "21 screw wells, a black rating label, a round black seal sticker.",
    ],
    refs=[("BOTTOM", "whole underside"), ("LEFT", "outline from the end"), ("RIGHT", "outline from the end")],
    build=["Pull the end outline 500 mm along the width.", "Sink 21 wells.", "Cut both end recesses together with the shell."],
    unknown=["depth of the wells", "wall thickness"],
)
EMID = [sum(p[k] for p in ((3.1, 2.0), (318.5, -38.8))) / 2 for k in (0, 1)]
for side, name, src in (("left", "Left", "LEFT"), ("right", "Right", "RIGHT")):
    sgn = 1 if side == "left" else -1
    P.part(
        f"end_panel_{side}",
        f"{name} end panel",
        "panel",
        dict(w=photo(315.6, src, "long side", 1.0), d=photo(40.4, src, "highest place, at the raised strip", 0.8), h=ETH),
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
            "Sunk about 2.3 mm behind the frame of the case, it covers the joint of shell and tray.",
            "The maker's sign is pressed into it: a blank zone.",
        ],
        refs=[
            (src, "whole end, straight on"),
            ("LEFT" if side == "right" else "RIGHT", "the other end, mirrored"),
            ("B08" if side == "left" else "B09", "end seen from above"),
        ],
        build=["Flat plate with the outline, 0.2 mm smaller than its recess.", "Leave the pressed sign out."],
        unknown=["thickness", "how it is held"],
        same_as=None if side == "left" else "end_panel_left (mirrored)",
    )
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=photo(30.2, "BOTTOM+M152", "square", 0.4),
        d=photo(30.2, "BOTTOM", "square", 0.5),
        h=ZD - photo(42.4, "LEFT+BOTTOM", "flat underside", 0.3),
    ),
    look=dict(type="foot"),
    dims=dict(
        hole_dia=photo(6.0, "BOTTOM", "hole for the screw in the middle", 0.8),
        corner_r=photo(1.0, "BOTTOM", "corner", 0.5),
        edge_r=est(0.4, "soft lower edge", 0.3),
    ),
    profile=dict(
        kind="square block with a hole",
        c="photo",
        src="BOTTOM",
        tol=0.5,
        base="underside of the tray",
        solids=[
            dict(inset=[[0, 0], [0, float(ZD) - 42.4 - 0.4], [0.4, float(ZD) - 42.4]], w=30.2, d=30.2, r=1.0),
            dict(cyl=[6.0, 9], at=[0, 0, 0.8], cut=True),
        ],
    ),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("BOTTOM", "six square feet"), ("M152", "side view from behind"), ("M157", "side view from the front")],
    build=["Square block 30.2 mm, soft lower edge.", "Hole with a screw in the middle."],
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
        refs=[("BOTTOM", "place"), ("LEFT", "underside edge of the same unit family")],
        build=["Pan head with a cross recess."],
        unknown=["drive and thread"],
        standard="screw_pan_phillips_iso7045",
    )
P.part(
    "rating_label",
    "Rating label under the unit",
    "label",
    dict(w=photo(98.0, "BOTTOM", "label", 1.0), d=photo(46.8, "BOTTOM", "label", 1.0), h=est(0.15, "film", 0.1)),
    look=dict(type="label"),
    dims=dict(
        sticker_1_w=photo(42.7, "BOTTOM", "white serial sticker on it", 0.8),
        sticker_1_d=photo(16.4, "BOTTOM", "white serial sticker on it", 0.8),
        sticker_2_w=photo(42.7, "BOTTOM", "second white sticker on it", 0.8),
        sticker_2_d=photo(12.9, "BOTTOM", "second white sticker on it", 0.8),
    ),
    profile=dict(
        kind="film with two white stickers",
        c="photo",
        src="BOTTOM",
        tol=1.0,
        base="underside",
        solids=[
            dict(box=[98.0, 46.8, 0.15], r=2.0),
            dict(box=[42.7, 16.4, 0.1], at=[-25.65, 12.0, 0.15], colour="#e9e9e6"),
            dict(box=[42.7, 12.9, 0.1], at=[-25.25, -4.15, 0.15], colour="#e9e9e6"),
        ],
    ),
    material="printed film",
    colour="#101011",
    finish="satin",
    detail=[
        "Black with white small print and test marks: the maker's words are a blank zone.",
        "Two white stickers with bar code and serial number lie on its left half as seen from below.",
    ],
    refs=[("BOTTOM", "label in place"), ("LEFT", "same unit family")],
    build=["Black film with two white rectangles; no lettering."],
    unknown=["exact small print"],
)
P.part(
    "seal_sticker",
    "Round black sticker",
    "label",
    dict(dia=photo(17.2, "BOTTOM", "sticker", 0.8), h=est(0.15, "film", 0.1)),
    look=dict(type="label"),
    material="printed film",
    colour="#0c0c0d",
    finish="satin, small white print",
    refs=[("BOTTOM", "sticker in place"), ("RIGHT", "same unit family")],
    build=["Thin black disc."],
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
            "The level lights, the arrows and the channel windows are clear places in this print.",
        ],
    ),
}

# ---- 5. pieces of the rear and the front wall -------------------------------------------------------------------------------------------------
RB = "B10+B11+B12"
metal = lambda c="#c9cacb": dict(colour=c, metal=True)
P.part(
    "rca",
    "Phono socket (RCA)",
    "socket",
    dict(
        dia=photo(8.0, "B11", "bright barrel", 0.3),
        protrude=photo(6.2, "B11", "front edge of the barrel in front of the wall, three sockets 5.2 to 7.1", 0.8),
    ),
    look=dict(type="socket", style="rca"),
    dims=dict(
        recess_dia=photo(13.96, RB, "flat black ring round it, flush with the wall, thin dark gap", 0.2),
        insert_dia=photo(5.9, "B11", "coloured insert", 0.3),
        hole_dia=photo(3.2, "B11", "hole for the pin", 0.3),
        base_ring_dia=photo(8.7, "B11", "dark gap round the barrel", 0.3),
    ),
    profile=dict(
        kind="turned: coloured insert in a bright barrel on a black ring",
        c="photo",
        src="B11",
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
    refs=[("B11", "four sockets close up"), ("B12", "input A"), ("M156", "drawing of the outputs")],
    build=["Black ring flush in the wall, dark gap.", "Bright barrel with the coloured insert."],
    standard="rca_jack_pcb_single_kycon_klpx",
)
P.part(
    "jack_rear",
    "6.35 mm socket in the rear wall",
    "socket",
    dict(dia=photo(8.6, "B11", "black nose of the socket", 0.3), protrude=est(0.4, "nose stands about flush with the wall", 0.8)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(
        recess_dia=photo(10.1, RB, "round hole in the wall", 0.2),
        hole_dia=photo(6.6, "B11", "hole for the plug", 0.2),
        lip_w=photo(1.0, "B11", "round lip", 0.2),
    ),
    profile=dict(
        kind="turned nose with a round lip",
        c="photo",
        src="B11",
        tol=0.5,
        base="wall",
        rz=[[3.3, -5.5], [4.3, -5.5], [4.3, -0.1], [4.0, 0.3], [3.7, 0.4], [3.4, 0.2], [3.3, -0.2], [3.3, -5.5]],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin, bright line on the lip",
    refs=[("B11", "both main outputs"), ("B12", "MIC and FOOTSWITCH"), ("M156", "drawing")],
    build=["Hole in the wall, black nose inside, dark hole."],
    standard="jack_6_35_enclosed_switchcraft_hidjax",
)
KR = [[0, 0], [7.1, 0], [7.05, 1.4], [6.9, 2.4], [6.45, 4.7], [6.3, 5.1], [0, 5.1]]
P.part(
    "rear_knob",
    "Rear knob (VOLUME, GAIN)",
    "knob",
    dict(
        dia=photo(14.1, "B11", "foot of the knob, 0.3 mm from the edge of the hole", 0.3),
        protrude=photo(5.1, "B11+B12", "face in front of the wall", 0.8),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=18),
    dims=dict(
        recess_dia=photo(14.77, RB, "round hole in the wall", 0.2),
        face_dia=photo(12.6, "B11+B12", "front face", 0.2),
        flute_count=photo(18, "B11", "notches round the face", 1),
        pointer_w=photo(1.65, "B11", "white mark", 0.2),
        pointer_len=photo(7.4, "B11", "from the edge to 1 mm behind the middle", 0.4),
    ),
    profile=dict(
        kind="turned, 18 shallow grooves, white mark bent over the edge",
        c="photo",
        src="B11+B12",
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
    refs=[("B11", "VOLUME close up"), ("B12", "GAIN close up"), ("M155", "drawing")],
    build=[
        "Revolve the outline, cut 18 shallow grooves.",
        "White mark from 1 mm behind the middle to the edge and down the side.",
    ],
    unknown=["range"],
)
P.part(
    "slide_switch",
    "Slide switch (BOOTH/MAIN, LINE/PHONO)",
    "switch",
    dict(
        w=photo(8.6, "B11+B12", "window", 0.3),
        hgt=photo(3.8, "B11+B12", "window", 0.3),
        protrude=est(1.0, "slider stands a little in front of the wall", 0.7),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        slider_w=photo(4.6, "B11", "ribbed slider", 0.3),
        slider_ribs=photo(5, "B11", "counted", 0),
        travel_mm=photo(4.0, "B11", "window less slider", 0.4),
    ),
    profile=dict(
        kind="ribbed slider in a window",
        c="photo",
        src="B11",
        tol=0.5,
        base="wall",
        solids=[dict(box=[8.6, 3.8, 0.4], at=[0, 0, -2.8], colour="#060607"), dict(box=[4.6, 3.7, 3.4], at=[2.0, 0, -2.6])]
        + [dict(box=[0.45, 3.7, 0.4], at=[2.0 + 0.9 * i, 0, 0.7], colour="#262628") for i in (-2, -1, 0, 1, 2)],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=["Drawn with the slider at the right as seen from behind; as delivered the test unit stands at MAIN, LINE, LINE."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.0, "B11", "window less slider", 0.4)),
    refs=[("B11", "two switches close up"), ("B12", "switch of input A"), ("M155", "drawing")],
    build=["Window in the wall, ribbed slider in one half of it."],
    standard="slide_switch_small",
)
P.part(
    "midi_socket",
    "MIDI socket",
    "socket",
    dict(
        dia=photo(17.8, RB, "outer edge of the black ring", 0.4),
        protrude=photo(1.0, "B12", "the ring slopes a little out of the wall", 0.6),
    ),
    look=dict(type="socket", style="din midi"),
    dims=dict(
        inner_dia=photo(12.8, "B12", "round field with the five holes", 0.4),
        pin_circle_dia=photo(8.6, "B12", "five holes", 0.6),
        notch_w=photo(2.0, "B12", "key notch at the top", 0.4),
        recess=photo(1.5, "B12", "field behind the ring", 0.8),
    ),
    profile=dict(
        kind="turned ring, field with five holes",
        c="photo",
        src="B12",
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
    refs=[("B12", "both sockets close up"), ("M155", "drawing")],
    build=["Ring that slopes to the wall, sunk field with five holes and a notch at the top."],
    standard="din_5_pcb_lumberg_0105_05",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.3, RB, "metal shell", 0.3),
        hgt=photo(10.9, RB, "metal shell", 0.3),
        protrude=est(0.1, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inner_w=photo(9.0, "B12", "hole in the shell", 0.4), opening_inner_h=photo(8.0, "B12", "hole in the shell", 0.4)
    ),
    profile=dict(
        kind="metal shell with an orange insert",
        c="photo",
        src="B12",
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
    refs=[("B12", "socket with its orange insert"), ("M153", "drawing")],
    build=["Metal shell flush with the wall, both upper corners cut, orange tongue inside."],
    standard="usb_b_receptacle",
)
P.part(
    "dc_in",
    "Power socket 15 V",
    "socket",
    dict(
        w=photo(9.0, RB, "black body in its window 9.5 wide", 0.3),
        hgt=photo(11.1, RB, "black body in its window 11.6 high", 0.3),
        protrude=est(0.0, "flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=photo(6.3, "B12", "round hole", 0.3),
        hole_above_middle=photo(1.0, "B12", "the hole sits above the middle", 0.3),
        pin_dia=photo(1.8, "B12", "bright pin", 0.4),
    ),
    profile=dict(
        kind="black block with a round hole and a pin",
        c="photo",
        src="B12",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[9.0, 11.1, 2.9], at=[0, 0, -2.9]),
            dict(cyl=[6.3, 5], at=[0, -1.0, -2.5], cut=True),
            dict(cyl=[1.8, 2.0], at=[0, -1.0, -2.6], **metal()),
        ],
    ),
    material="black plastic, bright pin",
    colour="#101011",
    finish="satin",
    refs=[("B12", "socket close up"), ("M153", "drawing")],
    build=["Black block flush in the wall, round hole with a pin."],
    standard="dc_jack_pcb_5_5x2_1",
)
P.part(
    "power_key",
    "ON/OFF button",
    "button",
    dict(
        dia=photo(11.4, "B12", "cap, 4 mm in front of the wall", 0.3),
        protrude=photo(5.7, "B12", "flat face in front of the wall", 0.8),
    ),
    look=dict(type="button", style="round"),
    dims=dict(
        recess_dia=photo(15.3, RB, "outer edge of the collar", 0.3),
        collar_h=photo(1.2, "B12", "raised collar with a sloping outside", 0.6),
        collar_inner_dia=photo(12.0, "B12", "dark gap round the cap", 0.4),
        face_dia=photo(9.2, "B12", "flat face", 0.3),
    ),
    profile=dict(
        kind="cap with a round edge in a raised collar",
        c="photo",
        src="B12",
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
    refs=[("B12", "button close up"), ("M153", "drawing")],
    build=["Raised collar with a sloping outside.", "Cap with a rounded edge and a flat face."],
    unknown=["travel"],
)
P.part(
    "ground_screw",
    "GND thumb screw",
    "terminal",
    dict(dia=photo(10.0, "B11", "head", 0.3), protrude=photo(5.9, "B11", "front edge of the head", 0.8)),
    look=dict(type="terminal", style="ground"),
    dims=dict(foot_dia=photo(11.1, "B11", "wider foot at the wall", 0.4), knurl_count=est(48, "fine knurl, not countable", 12)),
    profile=dict(
        kind="turned, knurled head",
        c="photo",
        src="B11",
        tol=0.5,
        base="wall",
        rz=[[0, 0], [5.55, 0], [5.55, 1.0], [5.0, 1.2], [5.0, 5.5], [4.6, 5.9], [0, 6.1]],
    ),
    material="nickel plated brass",
    colour="#cfccc4",
    finish="bright nickel, straight fine knurl on the side",
    refs=[("B11", "close up"), ("REARP", "used unit"), ("M156", "drawing")],
    build=["Revolve the outline, fine straight knurl on the side."],
    unknown=["thread"],
    standard="ground_terminal_knurled_din464_m4",
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.9, RB, "opening", 0.3), hgt=photo(3.9, RB, "opening", 0.3), recess=est(8, "usual depth behind such a slot", 3)
    ),
    look=dict(type="socket", style="kensington"),
    dims=dict(
        inner_w=photo(6.8, "B11", "slot behind the bevelled edge", 0.4),
        inner_h=photo(2.9, "B11", "slot behind the bevelled edge", 0.4),
    ),
    profile=dict(
        kind="bevelled frame round a slot",
        c="photo",
        src="B11",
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
    refs=[("B11", "slot close up"), ("M156", "drawing")],
    build=["Slot with a small bevel round it, black inside."],
    standard="kensington_slot",
)
P.part(
    "phones_jack",
    "PHONES socket with its nut",
    "socket",
    dict(
        dia=photo(14.4, "B14", "hex nut over its corners, 12.8 across the flats", 0.3),
        protrude=photo(2.0, "B14", "nut and thread in front of the wall", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35 hex_nut"),
    dims=dict(
        nut_across_flats=photo(12.8, "B14", "two flats stand upright, corners up and down", 0.2),
        thread_dia=photo(10.0, "B14", "bright thread ring", 0.3),
        hole_dia=photo(6.6, "B14", "hole for the plug", 0.2),
        recess_dia=photo(16.6, "B13+B14", "round groove in the wall", 0.2),
        recess=est(0.5, "the nut sits in a flat round field", 0.4),
    ),
    profile=dict(
        kind="hexagon nut, thread ring and hole",
        c="photo",
        src="B14",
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
    refs=[("B14", "close up"), ("M157", "drawing"), ("B13", "front wall")],
    build=["Hexagon nut with corners up and down, thread ring, dark hole."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
)
FKN = [[0, -7.0], [5.3, -7.0], [5.3, -6.2], [5.2, -5.9], [5.05, 1.2], [4.85, 1.5], [0, 1.5]]
P.part(
    "front_knob",
    "Front knob that pops out (CUE MIX, CUE VOL, MIC VOL)",
    "knob",
    dict(
        dia=photo(10.1, "B14+B07", "face", 0.2),
        protrude=photo(1.5, "B07", "face in front of the wall when pushed in; 9.2 when popped out", 0.5),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=BLACK, body_color=BLACK, ribs=12),
    dims=dict(
        protrude_out=photo(9.2, "B07", "popped out, as CUE VOL on the test photos", 0.4),
        length=photo(8.7, "B07+B08", "whole knob, seen popped out", 0.6),
        foot_dia=photo(10.6, "B07", "rear end of the knob", 0.4),
        flute_count=photo(12, "B14", "notches round the face", 0),
        pointer_w=photo(1.9, "B14", "white mark", 0.15),
        pointer_len=photo(5.9, "B14", "from the edge to 0.8 mm behind the middle", 0.3),
    ),
    profile=dict(
        kind="turned, 12 grooves, white mark bent over the edge",
        c="photo",
        src="B07+B14",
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
    detail=[
        "Push-push pot: pushed in it stands 1.5 mm out of the wall, popped out 9.2 mm.",
        "On the test photos CUE VOL is out, CUE MIX and MIC VOL are in.",
    ],
    motion=dict(
        kind="rotate, and push to pop out",
        axis="y",
        range_deg=est(300, "usual for a pot", 20),
        travel_mm=photo(7.7, "B07", "in to out", 0.6),
    ),
    mount="push fit on a 6 mm shaft with a flat",
    refs=[("B14", "three knobs close up"), ("B07", "one popped out, from above"), ("M157", "drawing")],
    build=["Revolve the outline, cut 12 grooves.", "White mark over the face and the whole side."],
    unknown=["range"],
)
P.part(
    "front_ring",
    "Ring round a front knob",
    "ring",
    dict(dia=photo(16.1, "B14", "flat ring, dark groove outside it to 16.6", 0.2), h=est(0.2, "flush with the wall", 0.2)),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(12.3, "B14", "well for the knob", 0.15),
        groove_dia=photo(16.6, "B13+B14", "outer edge of the dark groove", 0.15),
    ),
    profile=dict(
        kind="flat ring",
        c="photo",
        src="B14",
        tol=0.2,
        base="0.1 mm under the wall face",
        rz=[[6.15, -8], [8.05, -8], [8.05, 0.1], [6.3, 0.1], [6.15, -0.05], [6.15, -8]],
    ),
    material="black plastic",
    colour="#18181a",
    finish="matt, flush with the brushed wall",
    refs=[("B14", "close up"), ("B07", "from above")],
    build=["Flat ring in a hole, dark groove 0.25 mm round it, well 12.3 mm."],
)

# ---- 6. where everything stands: top ----------------------------------------------------------------------------------------------------------
M = lambda v, src="M158", how="centre in the 1:1 artwork", tol=0.1: drw(v, src, how, tol)
R1 = 313.45  # the right deck repeats the left deck at this distance (keys, encoders, display)
CH = {"C": 0.0, "A": 38.6, "B": 115.78, "D": 154.35}  # channel strips, from strip C
JX = {"left": M(76.57, tol=0.1), "right": M(423.44, "M17", tol=0.2)}
JY = M(125.18, "M97", tol=0.15)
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
    note="x is the back of the panel; its face lies 2.3 mm inside the edge",
)
P.place(
    "end_panel_right",
    "end_right",
    W - EIN - ETH,
    EMID[0],
    ZD + EMID[1],
    parent="case",
    face="right",
    note="x is the back of the panel; its face lies 2.3 mm inside the edge",
)
under = lambda v, tol=0.6: photo(v, "BOTTOM", "centre on the flattened underside", tol)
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
P.place("rating_label", "rating_label", under(250.7), under(81.6), ZD - 42.4, parent="tray", face="bottom")
P.place("seal_sticker", "seal_sticker", under(25.2), under(97.5), ZD - 42.4, parent="tray", face="bottom")

FXC = "#fa9a2c"  # lit orange of the maker's artwork
for u, dx, name in (("fx1", -343.69, "FX 1"), ("fx2", 0.0, "FX 2")):
    s_, t_ = ("M101", 0.1) if u == "fx2" else ("M101+M17", 0.2)
    for i, (kx, bx) in enumerate(((361.65, 374.07), (395.05, 407.49), (428.46, 440.90), (461.87, 474.31))):
        what = "DRY/WET" if i == 0 else str(i)
        P.put(
            "knob_small",
            f"{u}.knob_{'drywet' if i == 0 else i}",
            (M(kx + dx, s_, tol=t_), M(28.5, s_, tol=t_)),
            u,
            f"{name} {'dry/wet amount' if i == 0 else 'knob ' + what}",
            label=what,
            light=None,
        )
        P.put(
            "key_round",
            f"{u}.key_{'on' if i == 0 else i}",
            (M(bx + dx, s_, tol=t_), M(41.8, s_, tol=t_)),
            u,
            f"{name} {'on' if i == 0 else 'button ' + what}",
            light=FXC,
        )
    P.put(
        "key_mode",
        f"{u}.mode",
        (M(486.33 if u == "fx2" else 142.55, s_, tol=t_), M(25.2, s_, tol=t_)),
        u,
        f"{name} mode, group or single",
        label="MODE",
        cap_icon="three bars",
        light=FXC,
    )
for s, dx, d1, d2 in (("deck_left", 0.0, "C", "A"), ("deck_right", R1, "D", "B")):
    left = s == "deck_left"
    s_, t_ = ("M158", 0.1) if left else ("M158+M17", 0.2)
    at = lambda x, y: (M(x + dx, s_, tol=t_), M(y, s_, tol=t_))
    P.place("jog_ring", f"{s}.jog_ring", JX["left" if left else "right"], JY, ZD, parent=f"plate_{s}")
    P.put("jog_rim", f"{s}.jog", (JX["left" if left else "right"], JY), s, "Jog wheel: scratch on top, nudge at the rim")
    P.place("jog_plate", f"{s}.jog_plate", JX["left" if left else "right"], JY, ZD + 15.6, parent=f"{s}.jog")
    P.put(
        "key_deck",
        f"{s}.deck",
        (
            M(13.54 if left else 486.35, "M97" if left else "M17", tol=0.15 if left else 0.25),
            M(65.86, "M97" if left else "M17", tol=0.15 if left else 0.25),
        ),
        s,
        f"Deck {d1}: switches the side to the second deck",
        label=f"DECK {d1}",
    )
    P.put(
        "key_load",
        f"{s}.load",
        (
            M(142.44 if left else 357.41, "M97" if left else "M17", tol=0.15 if left else 0.25),
            M(65.86, "M97" if left else "M17", tol=0.15 if left else 0.25),
        ),
        s,
        "Load the chosen track",
        label="LOAD",
        cap_icon="triangle down",
    )
    ox = 0.0 if left else 459.15
    P.put(
        "key_round",
        f"{s}.flux",
        (M(14.65 + ox, s_, tol=t_), M(201.01, s_, tol=t_)),
        s,
        "Flux mode",
        label="FLUX",
        cap_icon="turn back",
        light=FXC,
    )
    P.put(
        "key_round", f"{s}.reset", (M(26.21 + ox, s_, tol=t_), M(201.02, s_, tol=t_)), s, "Tempo reset", label="RESET", light=FXC
    )
    P.put(
        "display",
        f"{s}.display",
        at(93.23, 201.08),
        s,
        "Deck status and loop length",
        text_color="#f39223",
        window=[100.9, 14.81],
    )
    P.put("encoder_loop", f"{s}.loop_move", at(54.18, 221.3), s, "Loop move, press: loop active", label="MOVE", sublabel="ACTIVE")
    P.put("encoder_loop", f"{s}.loop_size", at(132.32, 221.3), s, "Loop size, press: set loop", label="SIZE", sublabel="SET")
    P.put("key_loop", f"{s}.loop_in", at(80.12, 221.28), s, "Loop in", cap_text="IN", light="#35e05a", group_label="LOOP")
    P.put("key_loop", f"{s}.loop_out", at(106.18, 221.28), s, "Loop out", cap_text="OUT", light="#35e05a", group_label="LOOP")
    for i, x in enumerate((54.11, 80.09, 106.27, 132.15)):
        P.put(
            "key_loop",
            f"{s}.remix_{i + 1}",
            at(x, 246.22),
            s,
            f"Remix slot {i + 1}",
            cap_text="►",
            light=FXC,
            group_label="REMIX SLOTS",
        )
    for i, x in enumerate((54.25, 80.24, 106.43, 132.30)):
        P.put("key_transport", f"{s}.cue_{i + 1}", at(x, 266.62), s, f"Hot cue {i + 1}", cap_text=str(i + 1), light="#3f8cff")
    for i, (n, x, t, c, sub) in enumerate(
        (
            ("shift", 54.11, "Shift", "#f4f7f8", None),
            ("sync", 80.12, "Sync, with SHIFT: master", FXC, "MASTER"),
            ("cue", 106.27, "Cue, with SHIFT: to the start", "#3f8cff", "|◄"),
            ("play", 132.16, "Play and pause, with SHIFT: keylock", "#35e05a", "KEYLOCK"),
        )
    ):
        P.put(
            "key_transport", f"{s}.{n}", at(x, 291.43), s, t, cap_text=n.upper(), light=c, sublabel=sub, group_label="TRANSPORT"
        )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (M(20.6 if left else 479.5, "M158" if left else "M17", tol=0.15 if left else 0.25), M(258.75, s_, tol=t_)),
        s,
        "Tempo fader",
        label="TEMPO",
        slot=dict(
            x=M(19.95 if left else 479.3, "M158" if left else "M17", "slot in the artwork", 0.15 if left else 0.25),
            y0=M(226.2, s_),
            y1=M(291.8, s_),
            w=M(1.1, s_),
        ),
    )
for ch, dx in CH.items():
    low, s_ = ch.lower(), "M131" if ch in "BD" else "M158"
    g = lambda x, y, src=s_, t=0.12: (M(x + dx, src, tol=t), M(y, src, tol=t))
    P.put("encoder_gain", f"mixer.gain_{low}", g(172.8, 26.89, "M131"), "mixer", f"Gain, channel {ch}", label="GAIN")
    for i, x in enumerate((163.17, 182.47)):
        P.put(
            "key_round",
            f"mixer.fx{i + 1}_{low}",
            g(x, 41.71, "M131"),
            "mixer",
            f"Send channel {ch} to FX {i + 1}",
            cap_text=str(i + 1),
            group_label="FX",
            light=FXC,
        )
    for n, y in (("hi", 69.18), ("mid", 99.21), ("low", 129.25)):
        P.put("knob_small", f"mixer.{n}_{low}", g(173.21, y, "M131"), "mixer", f"{n.upper()}, channel {ch}", label=n.upper())
    P.put("knob_filter", f"mixer.filter_{low}", g(173.17, 159.15), "mixer", f"Filter, channel {ch}", label="FILTER")
    P.put("key_cue", f"mixer.cue_{low}", g(173.17, 185.0), "mixer", f"Headphone cue, channel {ch}", cap_text="CUE", light=FXC)
    P.put("led_deck", f"mixer.deck_{low}", g(173.35, 201.0), "mixer", f"Channel {ch} lamp", label=ch)
    P.put(
        "fader_cap",
        f"mixer.fader_{low}",
        g(172.95, 216.95),
        "mixer",
        f"Channel fader {ch}",
        slot=dict(x=M(172.8 + dx, s_, "slot in the artwork"), y0=M(214.7, s_), y1=M(265.7, s_), w=M(1.85, s_)),
    )
    mx = {"C": 188.0, "A": 226.65, "B": 273.45, "D": 312.05}[ch]
    P.put(
        "meter_channel",
        f"mixer.meter_{low}",
        (M(mx, s_, tol=0.15), M(240.18, s_, tol=0.15)),
        "mixer",
        f"Channel level {ch}",
        leds=dict(
            columns=[mx],
            count=7,
            pitch=6.5,
            y0=220.68,
            w=1.35,
            d=5.05,
            colors=["#f7941e", "#f7941e"] + ["#17aeea"] * 5,
            shape="rect",
        ),
    )
    ax = {"C": 184.9, "A": 223.45, "B": 270.7, "D": 309.3}[ch]
    P.put(
        "led_arrow",
        f"mixer.catch_up_{low}",
        (M(ax, s_, tol=0.2), M(272.45, s_, tol=0.2)),
        "mixer",
        f"Channel {ch}: move the fader up to catch the value",
        rot_deg=0,
        light="#17aeea",
    )
    P.put(
        "led_arrow",
        f"mixer.catch_down_{low}",
        (M(ax + 5.95, s_, tol=0.2), M(272.45, s_, tol=0.2)),
        "mixer",
        f"Channel {ch}: move the fader down to catch the value",
        rot_deg=180,
        light="#17aeea",
    )
P.put(
    "knob_small",
    "mixer.main_level",
    (M(249.99, "M131"), M(28.56, "M131")),
    "mixer",
    "Main output level",
    label="MAIN",
    sublabel="LEVEL",
)
for n, x in (("l", 232.5), ("r", 267.6)):
    P.put(
        "meter_main",
        f"mixer.main_meter_{n}",
        (M(x, "M131", tol=0.15), M(30.3, "M131", tol=0.15)),
        "mixer",
        f"Main level, {'left' if n == 'l' else 'right'}",
        label="CLIP",
        leds=dict(columns=[x], count=5, pitch=5.0, y0=20.33, w=1.3, d=4.05, colors=["#f7941e"] + ["#17aeea"] * 4, shape="rect"),
    )
P.put(
    "encoder_browse",
    "mixer.browse",
    (M(250.38, "M131"), M(69.13, "M131")),
    "mixer",
    "Browse, press to open a folder",
    label="BROWSE",
)
for n, x, ix, w_ in (("snap", 236.52, 236.9, 3.9), ("master", 249.95, 250.4, 4.5), ("quant", 263.50, 264.0, 4.1)):
    P.put(
        "key_round",
        f"mixer.{n}",
        (M(x, "M131"), M(104.8, "M131")),
        "mixer",
        {"snap": "Snap", "master": "Tempo master clock", "quant": "Quantise"}[n],
        label=n.upper(),
        light=FXC,
    )
    P.put(
        "led_icon",
        f"mixer.sign_{ {'snap': 'warning', 'master': 'usb', 'quant': 'phones'}[n]}",
        (M(ix, "M131", tol=0.2), M(89.5, "M131", tol=0.2)),
        "mixer",
        {"snap": "Warning lamp", "master": "USB lamp", "quant": "Headphone lamp"}[n],
        icon={"snap": "triangle with !", "master": "usb trident", "quant": "headphones"}[n],
    )
P.put(
    "knob_small",
    "recorder.dry_wet",
    (M(250.40, "M131"), M(129.25, "M131")),
    "loop_recorder",
    "Loop recorder dry/wet",
    label="DRY/WET",
    group_label="LOOP RECORDER",
)
for n, x, y, t, ic, c in (
    ("size", 241.42, 150.2, "Loop recorder size", "►◄", "#17aeea"),
    ("undo", 259.42, 150.2, "Loop recorder undo, redo", "×", "#17aeea"),
    ("rec", 241.42, 168.2, "Loop recorder record", "●", "#ff3b30"),
    ("play", 259.42, 168.2, "Loop recorder play", "►", "#35e05a"),
):
    P.put("key_round", f"recorder.{n}", (M(x), M(y)), "loop_recorder", t, label=n.upper(), cap_icon=ic, light=c)
P.put(
    "key_round",
    "mixer.preview",
    (M(250.38), M(184.97)),
    "mixer",
    "Preview player",
    label="PREVIEW",
    cap_icon="headphones",
    light="#17aeea",
)
P.put(
    "cross_cap",
    "mixer.crossfader",
    (M(250.03), M(297.06)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=M(297.2), x0=M(225.0), x1=M(275.0, "M131"), w=M(1.8)),
)

# ---- 7. where everything stands: rear and front -------------------------------------------------------------------------------------------------
RK = dict(face="rear")
for n, ch in (("out_2", 2), ("out_1", 1), ("in_4", 4), ("in_3", 3), ("in_2", 2), ("in_1", 1)):
    kind = "Main out" if n.startswith("out") else f"Input channel {'B' if ch > 2 else 'A'}"
    P.put(
        "rca",
        f"rear.rca_{n}",
        (rx_(RCA_X[n]), rz_(RCA_H)),
        "rear",
        f"{kind}, phono {ch}",
        label=str(ch),
        style="rca_red" if ch in (2, 4) else "rca_white",
        group_label="MAIN OUT" if n.startswith("out") else f"INPUT CHANNEL {'B' if ch > 2 else 'A'}",
        **RK,
    )
for n, lab, t in (
    ("main_out_2", "2", "Main out 2, 6.35 mm"),
    ("main_out_1", "1", "Main out 1, 6.35 mm"),
    ("mic", "MIC", "Microphone, 6.35 mm"),
    ("footswitch", "FOOTSWITCH", "Footswitch, 6.35 mm"),
):
    P.put("jack_rear", f"rear.{n}", (rx_(JACK_X[n]), rz_(JACK_H)), "rear", t, label=lab, **RK)
P.put("rear_knob", "rear.volume", (rx_(RKNOB_X["volume"]), rz_(RKNOB_H)), "rear", "Main out volume", label="VOLUME", **RK)
P.put("rear_knob", "rear.gain", (rx_(RKNOB_X["gain"]), rz_(RKNOB_H)), "rear", "Microphone gain", label="GAIN", **RK)
for n, a, b in (("booth_main", "BOOTH", "MAIN"), ("line_phono_b", "LINE", "PHONO"), ("line_phono_a", "LINE", "PHONO")):
    P.put(
        "slide_switch",
        f"rear.{n}",
        (rx_(SW_X[n]), rz_(SW_H)),
        "rear",
        f"{a.title()} or {b.title()}",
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
P.put("kensington", "rear.lock", (rx_(429.95), rz_(30.95)), "rear", "Security slot", **RK)
P.put("ground_screw", "rear.ground", (rx_(429.8), rz_(14.0)), "rear", "Ground screw for turntables", label="GND", **RK)
P.put("usb_b", "rear.usb", (rx_(54.25), rz_(11.35)), "rear", "USB to the computer", label="USB", **RK)
P.put("dc_in", "rear.dc", (rx_(38.55), rz_(11.3)), "rear", "Power supply 15 V", label="15V 1.2A", **RK)
P.put("power_key", "rear.power", (rx_(22.9), rz_(11.3)), "rear", "On and off", label="ON/OFF", **RK)
P.put("phones_jack", "front.phones", (fx_(332.2), fz_(FK_H)), "front", "Headphones, 6.35 mm", face="front", label="PHONES")
for n, lab, t in (
    ("cue_mix", "CUE MIX", "Cue mix"),
    ("cue_vol", "CUE VOL", "Cue volume"),
    ("mic_vol", "MIC VOL", "Microphone volume"),
):
    P.put("front_knob", f"front.{n}", (fx_(FK_X[n]), fz_(FK_H)), "front", t, face="front", label=lab)
    P.place("front_ring", f"front.{n}_ring", fx_(FK_X[n]), D - 0.1, fz_(FK_H), parent="case", face="front")

# ---- 8. printing -----------------------------------------------------------------------------------------------------------------------------------
UP = 0.02  # the print lies on (deck plates) or under (clear mixer plates) the surface; 0.02 only keeps it visible in a simple build
box_ = lambda r, src, tol, name="ink": Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    "drw",
    tol,
    name,
)
side_ = lambda x, y: "under the clear plate" if 153.0 < x < 347.3 else "on the plate"


def line(x0, y0, x1, y1, src, color, wide=None, **kw):
    """a straight printed line, or a filled bar when wide is None"""
    if wide is not None:
        h = wide / 2
        x0, y0, x1, y1 = (x0 - h, y0, x1 + h, y1) if x0 == x1 else (x0, y0 - h, x1, y1 + h)
    P.print("printed_line", [x0, y0, x1, y1], src, color=color, level=kw.pop("level", UP), side=side_((x0 + x1) / 2, y0), **kw)


def strokes(xs, ys, wide, src, color, **kw):
    """equal parallel ticks: xs = (x0, x1) with a list of y, or a list of x with ys = (y0, y1)"""
    if isinstance(ys, list):
        P.print(
            "printed_lines",
            [xs[0], min(ys) - wide / 2, xs[1], max(ys) + wide / 2],
            src,
            points=[[xs[0], y, xs[1], y] for y in ys],
            x=list(xs),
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
            [min(xs) - wide / 2, ys[0], max(xs) + wide / 2, ys[1]],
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


def frame(x0, y0, x1, y1, src, color, r=1.0, top=None, bottom=None, wide=0.4, level=UP, **kw):
    """printed frame with round corners; top and bottom: the pieces of these sides that are printed, [[from, to], ...] (the words stand in the gaps)"""
    n = 6
    bow = lambda cx, cy, a0: [
        [round(cx + r * math.sin(math.radians(a0 + 90 * i / n)), 3), round(cy - r * math.cos(math.radians(a0 + 90 * i / n)), 3)]
        for i in range(n + 1)
    ]
    up_, down = top or [[x0, x1]], bottom or [[x0, x1]]
    left_ = [[up_[0][1], y0]] + bow(x0 + r, y0 + r, 0)[::-1] if False else None
    path = lambda pts: P.print(
        "printed_line",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        points=pts,
        line_mm=wide,
        color=color,
        level=level,
        side=side_((x0 + x1) / 2, y0),
        part_of="frame",
        **kw,
    )
    L = [[up_[0][1], y0]] + bow(x0 + r, y0 + r, 270)[::-1] + bow(x0 + r, y1 - r, 180)[::-1] + [[down[0][1], y1]]
    R = [[up_[-1][0], y0]] + bow(x1 - r, y0 + r, 0) + bow(x1 - r, y1 - r, 90) + [[down[-1][0], y1]]
    if len(up_) == 1 and len(down) == 1:
        path(L[1:-1] + [[x0 + r, y1]] + bow(x1 - r, y1 - r, 90)[::-1] + bow(x1 - r, y0 + r, 0)[::-1] + [L[1]])
        return
    if len(up_) == 1:
        path(L[1:][::-1] + R[1:])
    elif len(down) == 1:
        path(L[:-1] + R[::-1][1:])
    else:
        path(L)
        path(R)
    for a, b in (up_[1:-1] if len(up_) > 2 else []):
        path([[a, y0], [b, y0]])
    for a, b in (down[1:-1] if len(down) > 2 else []):
        path([[a, y1], [b, y1]])


def ring(x, y, r0, r1, src, color, arcs=((0, 360),), **kw):
    P.print(
        "printed_arc",
        [x - r1, y - r1, x + r1, y + r1],
        src,
        centre=[x, y],
        r_outer=r1,
        r_inner=r0,
        line_mm=round(r1 - r0, 2),
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        level=UP,
        side=side_(x, y),
        **kw,
    )


# words
KEY_OF = {}
for it in P.items:
    if it["face"] == "top" and P.parts[it["part"]]["kind"] == "button":
        KEY_OF[it["id"]] = (float(it["a"]), float(it["b"]))
near = lambda x, y: min(KEY_OF, key=lambda k: math.hypot(KEY_OF[k][0] - x, KEY_OF[k][1] - y))
for w in json.load(open(f"{RAW}/work/words.json")):
    r = w["rect"]
    if w["text"] in "-+" and w.get("deck") == "right":
        r = [466.7, 226.34, 468.5, 226.76] if w["text"] == "-" else [466.5, 289.79, 468.71, 291.73]
    c = {"#3a3a3c": INK, "#d6d7d8": WHITE, "#e8622a": ORANGE, "#38b6cc": CYAN, "#9aa0a4": DIM}[w["color"]]
    x, y = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    kw = dict(on=near(x, y)) if w.get("cap") else dict(level=UP, side=side_(x, y))
    if w["text"] in ("SNAP", "MASTER", "QUANT") and 230 < x < 270:
        kw["lit"] = "the word itself lights up orange when the function is on"
    P.text(w["text"], box_(r, w["src"], w["tol"]), color=c, **kw)
for s, dx in (("deck_left", 0.0), ("deck_right", R1)):
    left = s == "deck_left"
    src = "M158" if left else "M158+M17"
    k = f"{s}.shift"
    P.print(
        "printed_box",
        [47.52 + dx, 287.8, 60.78 + dx, 295.15],
        src,
        color="#0c0c0d",
        corner_r=0.4,
        on=k,
        note="black field round the white word",
    )
    P.text("SHIFT", box_([48.7 + dx, 289.6, 59.7 + dx, 293.35], src, 0.15), color="#f4f4f4", on=k)
    lv = 0.07  # in the display window
    dsp = dict(level=lv, on_window=f"{s}.display", lit="only seen when lit; dark grey when off")
    n1, n2 = ("DECK A", "DECK C") if left else ("DECK B", "DECK D")
    P.print("printed_box", [46.39 + dx, 195.58, 61.68 + dx, 200.11], src, color="#f39223", corner_r=0.2, **dsp)
    P.text("ON AIR", box_([49.2 + dx, 196.5, 58.9 + dx, 199.2], src, 0.15), color="#101013", **dict(dsp, level=lv + 0.01))
    frame(46.6 + dx, 202.2, 61.48 + dx, 206.36, src, "#f39223", r=0.3, level=lv, on_window=f"{s}.display")
    P.text("REMIX", box_([49.6 + dx, 203.0, 58.5 + dx, 205.6], src, 0.2), color="#f39223", **dsp)
    P.text(n1, box_([75.12 + dx, 196.5, 84.85 + dx, 199.16], src, 0.12), color="#3f9fe0", **dsp)
    P.text(n2, box_([75.17 + dx, 202.97, 85.0 + dx, 205.61], src, 0.15), color="#e8ecee", **dsp)
    P.text("KEYLOCK", box_([100.24 + dx, 196.5, 112.34 + dx, 199.16], src, 0.12), color="#f39223", **dsp)
    P.text("MASTER", box_([100.4 + dx, 203.0, 111.2 + dx, 205.6], src, 0.25), color="#f39223", **dsp)
    for n, x0 in (("left", 124.3), ("right", 131.98)):
        P.print(
            "printed_text",
            [x0 + dx, 196.5, x0 + 5.61 + dx, 205.68],
            src,
            text="8",
            size_mm=9.18,
            text_size=12.8,
            color="#f39223",
            what=f"{n} 7-segment figure, leans 6 degrees to the right, strokes 0.75 mm, decimal point at its lower right",
            **dsp,
        )
    # frames of the deck
    frame(
        68.55 + dx, 214.0, 117.65 + dx, 228.6, src, WHITE, top=[[68.55 + dx, 87.4 + dx], [98.2 + dx, 117.65 + dx]], title="LOOP"
    )
    frame(
        42.65 + dx,
        238.95,
        143.7 + dx,
        253.55,
        src,
        ORANGE,
        top=[[42.65 + dx, 81.3 + dx], [105.3 + dx, 143.7 + dx]],
        title="REMIX SLOTS",
    )
    frame(
        42.65 + dx,
        281.8,
        143.7 + dx,
        302.3,
        src,
        WHITE,
        top=[[42.65 + dx, 82.0 + dx], [104.2 + dx, 143.7 + dx]],
        bottom=[[42.65 + dx, 72.5 + dx], [87.8 + dx, 103.1 + dx], [109.6 + dx, 124.1 + dx], [139.9 + dx, 143.7 + dx]],
        title="TRANSPORT",
    )
    for x, dot in ((50.34, False), (59.0, True), (127.3, False), (137.4, True)):
        ring(x + dx, 235.28, 0.75, 1.15, src, WHITE)
        if dot:
            P.print(
                "printed_dots",
                [x + dx - 0.45, 234.83, x + dx + 0.45, 235.73],
                src,
                points=[[x + dx, 235.28]],
                dot_mm=0.9,
                color=WHITE,
                level=UP,
                side="on the plate",
            )
    for x in (54.15, 132.38):
        ring(x + dx, 221.25, 10.98, 11.52, src, WHITE)
    # tempo field: the right deck is the mirror image
    q = (lambda x: x) if left else (lambda x: round(499.95 - x, 2))
    n_ = 6
    bow = lambda cx, cy, a0, r=1.2: [
        [cx + r * math.sin(math.radians(a0 + 90 * i / n_)), cy - r * math.cos(math.radians(a0 + 90 * i / n_))]
        for i in range(n_ + 1)
    ]
    A = (
        [[14.7, 217.3]]
        + bow(12.1, 218.5, 270)[::-1]
        + bow(12.1, 300.9, 180)[::-1]
        + [[28.55, 302.1]]
        + bow(28.55, 300.9, 90)[::-1]
        + [[29.75, 289.7]]
    )
    B = [[26.1, 217.3]] + bow(28.55, 218.5, 0) + [[29.75, 227.4]]
    for pts in (A, B, [[29.75, 230.1], [29.75, 287.3]]):
        pts = [[round(q(x), 2), round(y, 2)] for x, y in pts]
        P.print(
            "printed_line",
            [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
            src,
            points=pts,
            line_mm=0.4,
            color=WHITE,
            level=UP,
            side="on the plate",
            part_of="tempo frame",
        )
    a, b = sorted((q(30.0), q(35.1)))
    strokes((a, b), [230.45, 258.6, 286.95], 0.7, src, WHITE)
    a, b = sorted((q(30.0), q(33.0)))
    strokes((a, b), [round(230.45 + 3.139 * i, 2) for i in range(1, 18) if i != 9], 0.35, src, WHITE)
    # rings round the keys
    ox = 0.0 if left else 459.15
    ring(14.65 + ox, 201.01, 4.6, 5.33, src, ORANGE)
for u, dx, src in (("fx1", -343.69, "M101+M17"), ("fx2", 0.0, "M101")):
    for x in (361.65, 395.05, 428.46, 461.87):
        ring(x + dx, 28.5, 8.23, 8.77, src, ORANGE, ((4.7, 156.1), (203.5, 356.0)))
for ch, dx in CH.items():
    src = "M131"
    ring(172.8 + dx, 26.89, 8.3, 8.84, src, WHITE)
    for y in (69.18, 99.21, 129.25):
        ring(173.21 + dx, y, 8.22, 8.74, src, WHITE, ((5.0, 155.9), (203.3, 356.1)))
    ring(173.17 + dx, 159.15, 10.28, 10.77, "M158+M131", ORANGE, ((4.8, 156.2), (202.8, 356.5)))
    s_ = "M158" if ch in "CA" else "M131"
    # letter frame: the letter stands in the gap of the upper side
    frame(164.1 + dx, 197.3, 182.7 + dx, 204.6, s_, DIM, top=[[164.1 + dx, 170.2 + dx], [175.9 + dx, 182.7 + dx]], title=ch)
    ys = [round(217.2 + 3.2355 * i, 2) for i in range(1, 14)]
    for a, b in ((161.1, 165.6), (179.7, 184.2)):
        strokes((a + dx, b + dx), ys, 0.35, s_, WHITE)
    for a, b in ((161.1, 170.6), (174.8, 184.2)):
        strokes((a + dx, b + dx), [217.2, 262.6], 0.75, s_, WHITE)
    for x in (170.4, 175.0):
        line(x + dx, 216.85, x + dx, 262.95, s_, WHITE, 0.35)
    for i, x in enumerate((163.17, 182.47)):
        n = (("162.56", "163.59"), ("181.69", "183.35"))[i]
        P.text(
            str(i + 1),
            box_([float(n[0]) + dx, 40.23, float(n[1]) + dx, 43.37], "M131", 0.12),
            color="#101011",
            on=f"mixer.fx{i + 1}_{ch.lower()}",
        )
ring(249.99, 28.56, 8.22, 8.74, "M131", DIM, ((0, 156.5), (203.2, 360)))
ring(250.40, 129.25, 8.22, 8.74, "M131", CYAN, ((5.0, 156.0), (203.0, 356.0)))
ring(250.38, 69.13, 10.12, 10.66, "M131", DIM)
for x in (194.45, 306.1):
    line(x, 53.6, x, 202.0, "M131", DIM, 0.45)
for x in (194.15, 305.6):
    line(x, 13.6, x, 48.0, "M131", DIM, 0.45)
for x in (230.9, 269.95):
    line(x, 53.6, x, 84.9, "M131", CYAN, 0.45)
    line(x, 113.1, x, 176.9, "M131", CYAN, 0.45)
for x in (236.95, 250.45, 263.95):
    line(x, 97.3, x, 99.7, "M131", DIM, 0.35)
# crossfader field
for m in (lambda x: x, lambda x: round(500.1 - x, 2)):
    a, b = sorted((m(228.5), m(229.3)))
    line(a, 285.6, b, 295.1, "M158", WHITE)
    line(a, 299.3, b, 305.6, "M158", WHITE)
    strokes([m(round(231.5 + 2.65 * i, 2)) for i in range(7)], (290.0, 294.7), 0.35, "M158", WHITE)
    strokes([m(round(231.5 + 2.65 * i, 2)) for i in range(7)], (299.7, 303.1), 0.35, "M158", WHITE)
    a, b = sorted((m(215.8), m(218.9)))
    P.print(
        "printed_text",
        [a, 295.7, b, 298.8],
        "M158",
        text="◄" if m(1) == 1 else "►",
        size_mm=3.1,
        color=DIM,
        level=UP,
        side="under the clear plate",
        icon="arrow",
    )
line(229.3, 294.9, 270.8, 294.9, "M158", WHITE, 0.4)
line(229.3, 299.5, 270.8, 299.5, "M158", WHITE, 0.4)
line(250.1, 285.6, 250.1, 287.0, "M158", WHITE, 0.35)
# signs on the round keys
for u, x in (("fx1", 142.55), ("fx2", 486.33)):
    for y in (23.93, 25.23, 26.52):
        P.print(
            "printed_box",
            [x - 1.92, y - 0.37, x + 1.92, y + 0.37],
            "M101",
            color="#101011",
            corner_r=0.05,
            on=f"{u}.mode",
            part_of="three bars",
        )
SIGN = lambda k, pts, src, w=0.72: P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    points=pts,
    line_mm=w,
    color=INK,
    on=k,
    part_of="sign on the key",
)
for s, x in (("deck_left", 14.65), ("deck_right", 473.8)):
    d = x - 14.65
    arch = [[14.765 + 0.81 * math.cos(math.radians(a)), 200.335 - 0.81 * math.sin(math.radians(a))] for a in range(180, -1, -20)]
    SIGN(f"{s}.flux", [[round(p[0] + d, 2), round(p[1], 2)] for p in [[13.955, 202.9]] + arch + [[15.575, 201.6]]], "M158")
    P.print(
        "printed_text",
        [15.2 + d, 201.45, 16.65 + d, 202.95],
        "M158",
        text="◤",
        size_mm=1.5,
        color=INK,
        on=f"{s}.flux",
        part_of="arrow head of the turn-back sign",
    )
for s, r in (("deck_left", [141.15, 64.97, 143.7, 67.34]), ("deck_right", [356.12, 64.77, 358.7, 67.14])):
    P.print(
        "printed_text",
        r,
        "M97" if s == "deck_left" else "M17",
        text="▼",
        size_mm=2.37,
        color=INK,
        on=f"{s}.load",
        icon="triangle down",
    )
P.print(
    "printed_text",
    [239.79, 149.0, 241.29, 151.4],
    "M158",
    text="►",
    size_mm=2.4,
    color=INK,
    on="recorder.size",
    icon="two triangles, tip to tip",
)
P.print(
    "printed_text",
    [241.68, 149.0, 243.18, 151.4],
    "M158",
    text="◄",
    size_mm=2.4,
    color=INK,
    on="recorder.size",
    icon="two triangles, tip to tip",
)
SIGN("recorder.undo", [[258.33, 149.0], [260.68, 151.42]], "M158", 0.75)
SIGN("recorder.undo", [[258.33, 151.42], [260.68, 149.0]], "M158", 0.75)
P.print(
    "printed_dots", [240.02, 166.8, 242.92, 169.7], "M158", points=[[241.47, 168.25]], dot_mm=2.9, color=INK, on="recorder.rec"
)
P.print("printed_text", [258.55, 166.9, 261.2, 169.6], "M158", text="►", size_mm=2.7, color=INK, on="recorder.play", icon="play")
arch = [
    [round(250.47 + 1.68 * math.cos(math.radians(a)), 2), round(185.0 - 1.68 * math.sin(math.radians(a)), 2)]
    for a in range(190, -11, -20)
]
SIGN("mixer.preview", arch, "M158", 0.5)
for x0, x1 in ((248.56, 249.62), (251.32, 252.38)):
    P.print(
        "printed_box", [x0, 184.85, x1, 186.45], "M158", color=INK, corner_r=0.3, on="mixer.preview", part_of="headphones sign"
    )
# maker signs on the top: blank zones
P.brand([7.0, 2.0, 97.0, 11.0], "HWP", "TRAKTOR KONTROL S4 lettering on the rear rim", level=UP)
P.brand([482.8, 2.0, 494.2, 10.8], "HWP", "maker's sign on the rear rim", level=UP)
for s, x in (("deck_left", 76.57), ("deck_right", 423.44)):
    P.brand([x - 15.5, 109.7, x + 15.5, 140.7], "M97", "round logo in the middle of the jog plate", on=f"{s}.jog")
# rear wall: x from the left as seen from above, heights above the desk
WW = json.load(open(f"{RAW}/work/wallwords.json"))
wall = lambda r: [r[0], round(r[1] + sp, 2), r[2], round(r[3] + sp, 2)]
for k, r in WW["rear"].items():
    t = k.split("@")[0]
    P.text(
        {"15V 1.2A": "15V⎓1.2A"}.get(t, t),
        Shape(
            dict(
                x0=r[0],
                y0=r[1] + sp,
                x1=r[2],
                y1=r[3] + sp,
                x=(r[0] + r[2]) / 2,
                y=(r[1] + r[3]) / 2 + sp,
                w=r[2] - r[0],
                h=r[3] - r[1],
            ),
            "B10+B11+B12",
            "photo",
            0.35,
            "ink",
        ),
        face="rear",
        color="#e9eaea",
    )
for n, r in WW["lines"].items():
    r = (
        [r[0], (r[1] + r[3]) / 2 - 0.2, r[2], (r[1] + r[3]) / 2 + 0.2]
        if n[0] == "U"
        else [(r[0] + r[2]) / 2 - 0.2, r[1], (r[0] + r[2]) / 2 + 0.2, r[3]]
    )
    P.print("printed_line", [round(v, 2) for v in wall(r)], "B10+B11+B12", face="rear", color="#e9eaea")


def wall_frame(x0, x1, gap, title):
    """thin frame with the title in a gap of its upper side; r 1 mm"""
    z0, z1, r = sp + 2.79, sp + 33.45, 1.0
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
        "B10+B11+B12",
        face="rear",
        points=pts,
        line_mm=0.4,
        color="#e9eaea",
        title=title,
        part_of="frame",
    )


wall_frame(500 - 203.8, 500 - 83.8, (348.9, 363.3), "MAIN OUT")
wall_frame(500 - 261.85, 500 - 205.15, (254.8, 280.6), "INPUT CHANNEL B")
wall_frame(500 - 359.0, 500 - 305.0, (155.7, 181.6), "INPUT CHANNEL A")
wall_frame(500 - 432.4, 500 - 387.1, (86.1, 95.4), "MIDI")
P.brand([500 - 54.6, sp + 2.5, 500 - 11.4, sp + 33.7], "B11", "large maker's sign, white", face="rear")
for k, r in WW["front"].items():
    if k == "headphones":
        P.print("printed_icon", [round(v, 2) for v in wall(r)], "B14", face="front", icon="headphones", color="#e9eaea")
    else:
        P.text(
            k,
            Shape(
                dict(
                    x0=r[0],
                    y0=r[1] + sp,
                    x1=r[2],
                    y1=r[3] + sp,
                    x=(r[0] + r[2]) / 2,
                    y=(r[1] + r[3]) / 2 + sp,
                    w=r[2] - r[0],
                    h=r[3] - r[1],
                ),
                "B14",
                "photo",
                0.35,
                "ink",
            ),
            face="front",
            color="#e9eaea",
        )
P.brand([12.0, sp + 4.3, 167.0, sp + 27.2], "B13", "large TRAKTOR lettering with its sign, white", face="front")
P.brand([20.0, zd - 32.0, 50.0, zd - 14.0], "LEFT", "maker's sign pressed into the end panel", face="left", pressed_mm=0.5)
P.brand([20.0, zd - 32.0, 50.0, zd - 14.0], "RIGHT", "maker's sign pressed into the end panel", face="right", pressed_mm=0.5)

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
for id, (x0, x1, y0, y1, top) in PLATES.items():
    mx, my, holes, n = (x0 + x1) / 2, (y0 + y1) / 2, [], 0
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
            w=photo(x1 - x0, "B08+B09", "plate between its gaps, solved photos", 0.3),
            d=photo(y1 - y0, "B08+B09", "plate between its gaps, solved photos", 0.3),
            h=TP if gloss else est(2.0, "let in flush beside the clear plates, so probably as thick", 0.8),
        ),
        look=dict(type="plate"),
        dims=dict(
            gap_w=photo(0.5, "B22+B25", "dark gap to its neighbours", 0.2),
            corner_r=photo(0.5, "B23", "corner", 0.3),
            openings=drw(len(holes), "M158", "openings cut from the places of the controls", 0),
        ),
        profile=dict(
            kind="flat plate with its openings",
            c="photo",
            src="M158+M131+M101+B08",
            tol=0.25,
            base="bed in the shell",
            xy=rbox(0, 0, x1 - x0, y1 - y0, 0.5),
            holes=holes,
        ),
        material=mat,
        colour=col,
        finish=fin,
        detail=det,
        refs=[
            (
                ("B22", "gain plate, its edge and the step")
                if id == "plate_gain"
                else (
                    ("B25", "mixer plate and its gap to the deck plate")
                    if gloss
                    else ("B23", "effect plate, step and rim") if "fx" in id else ("B24", "deck plate close up")
                )
            ),
            (
                "M131" if gloss else "M101" if "fx" in id else "M158" if id.endswith("left") else "M17",
                "outline, openings and print",
            ),
            ("B08" if not id.endswith("right") else "B09", "plate in the unit"),
        ],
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
        photo(mx, "B08+B09", "middle between its gaps", 0.2),
        photo(my, "B08+B09", "middle between its gaps", 0.2),
        top - (TP if gloss else 2.0),
        parent="case",
    )

# ---- 10. the rest ----------------------------------------------------------------------------------------------------------------------------------
P.materials = [
    dict(
        part="shell",
        material="black, brushed on the walls and rims (plastic inside, seen on the teardown pictures)",
        finish="hairlines run along the width on the front wall, the rear wall and both rims",
        color=BODY,
        src="B10+B14",
    ),
    dict(
        part="deck and effect plates",
        material="brushed black sheet",
        finish="hairlines run left to right",
        color=TOPC,
        src="B23+B24",
    ),
    dict(
        part="mixer and gain plate",
        material="clear acrylic, printed black from below",
        finish="high gloss",
        color=GLOSS,
        src="B22+B25",
    ),
    dict(part="jog plate", material="aluminium", finish="spun, circular hairlines", color="#8f8c90", src="B20"),
    dict(part="keys", material="milky translucent plastic", finish="silky matt", color=KEY, src="B24"),
]
P.io = [
    dict(panel="rear", what="MAIN OUT, phono pair", count=1),
    dict(panel="rear", what="MAIN OUT, 6.35 mm TRS", count=2),
    dict(panel="rear", what="INPUT CHANNEL A and B, phono pair each, LINE or PHONO", count=2),
    dict(panel="rear", what="MIC in, 6.35 mm", count=1),
    dict(panel="rear", what="FOOTSWITCH, 6.35 mm", count=1),
    dict(panel="rear", what="MIDI in and out, 5-pin DIN", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC 15 V, 1.2 A", count=1),
    dict(panel="rear", what="GND screw", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo", count=1),
]
P.check(
    "width of the artwork against the published width",
    drw(499.9, "M17", "outline at the scale that the key pitch of the 1:1 pages gives", 0.6),
    500,
    "M208",
    0.5,
)
P.check(
    "depth with the rear sockets (6 mm) and the pushed-in front knobs (1.5 mm); the maker's 338 mm must be measured over more (cable room or popped-out knobs), see gaps",
    float(D) + 6.2 + 9.2,
    338,
    "M208",
    1.0,
)
P.gaps = [
    "Depth: the case itself is 321.4 mm deep on the artwork and on three solved photos; the maker writes 338 mm. Rear sockets (6.2) and popped-out front knobs (9.2) bring it to 336.8.",
    "Inside: the DJ TechTools repair pictures show the boards, the faders and the jog bearings; nothing inside was measured, because it does not show from outside.",
    "Thickness of the six top plates: only the clear ones could be judged (1.7 to 2.5 mm) from the letters that seem to lie deeper; the brushed ones are taken as equal.",
    "Depth of the 21 screw wells and the drive of the screws are not measured; the teardown shows black pan-head screws in two lengths.",
    "The maker's lettering and signs (rear rim, jog plates, rear wall, front wall, both ends, underside) are blank zones on purpose.",
]
P.brief = dict(
    summary="Four-channel, two-deck controller of 2013 in black: brushed deck plates, a gloss mixer plate, a raised strip for the effects at the rear, aluminium jog plates in silver rings, milky keys that light up in colour.",
    start_from="No finished sibling. The knobs, caps, keys, jog wheel and wall pieces here are shared with the S4 MK1, S2 MK1, S2 MK2, S5 and S8.",
    new_shapes=[
        "A shell with a raised rear strip: a slanted step 4.9 mm high runs across the whole width at y 48 to 53.",
        "Tray with four sharp edges and six square feet; the unit seems to float.",
        "Pot knobs with a flared skirt, 12 round grooves and a white rib that bends over the top edge.",
        "Jog wheel: silver cone ring, black cone rim with ribbed finger fields, spun aluminium plate.",
        "Saddle-shaped tempo cap, wedge-shaped caps with a white line for the channel faders and the crossfader.",
    ],
)
P.play = [
    "FX units: DRY/WET and three knobs, a key under each; MODE changes between group and single mode.",
    "FX 1 and 2 in each channel strip send the channel to an effect unit.",
    "GAIN, HI, MID, LOW, FILTER, CUE and the channel fader: one set per channel, order C A B D from the left.",
    "BROWSE turns through the library; LOAD puts the track on the deck. DECK C and DECK D switch a side to its second deck.",
    "Loop: MOVE and SIZE encoders, IN and OUT keys. Remix slots: four keys, four pads 1 to 4.",
    "SHIFT, SYNC, CUE, PLAY: transport; the grey words under the frame are the functions with SHIFT.",
    "FLUX keeps the track running behind a loop or scratch; RESET puts the tempo back to 0.",
    "Loop recorder in the middle: DRY/WET, SIZE, UNDO, REC, PLAY.",
]
for key, file, note in (
    ("COVER", "work/cam-cover.json", "maker render"),
    ("B07", "work/cam-b07.json", "real unit"),
    ("B08", "work/cam-b08.json", "real unit"),
    ("B09", "work/cam-b09.json", "real unit"),
):
    if os.path.exists(f"{RAW}/{file}"):
        P.camera_file(key, file, note=note)
if os.path.exists(f"{RAW}/work/flat-hwp.json"):
    P.flat_file("HWP", "work/flat-hwp.json", note="maker render from straight above")

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
