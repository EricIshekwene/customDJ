"""DJControl Inpulse 300 packet (the first version of 2018, not the MK2).
Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Order of the file: sources, frame and body, case pieces, knobs, keys, jog / faders / meter / lights, sockets, places, printing,
cameras and gaps. The right deck is the left deck moved by PITCH, so every deck number stands here once."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-djcontrol-inpulse-300"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
MAN, MIDI, SHEET = (
    "manual/DJControl_Inpulse_300_User_Manual_EN.pdf",
    "manual/DJControlInpulse300_MIDI_Commands_V_1_2.pdf",
    "manual/DJControl_Inpulse_300_ProductSheet_EN.pdf",
)
PR, CAT = "manual/PR_Communication_NewProducts_ES.pdf", "manual/HerculesCatalog2019.pdf"
P.source("TOP", MIDI, page=1, title="MIDI sheet p.1: line art of the whole top, true to scale", tag="drw", tol=0.3)
P.source("DECK", MAN, page=12, title="User manual p.12: line art of the left deck, true to scale", tag="drw", tol=0.2)
P.source("MIXER", MAN, page=11, title="User manual p.11: line art of the mixer, true to scale", tag="drw", tol=0.2)
P.source(
    "OUTLINE", MAN, page=2, title="User manual p.2: small line drawings of the top, the rear and the front", tag="drw", tol=1.5
)
P.source("M4", MAN, page=4, title="User manual p.4: size, weight, list of controls")
P.source("M5", MAN, page=5, title="User manual p.5: audio interface")
P.source("M9", MAN, page=9, title="User manual p.9: top, rear and front with numbers")
P.source("M10", MAN, page=10, title="User manual p.10: names of the numbers")
P.source("M13", MAN, page=13, title="User manual p.13: what the pads do in each mode")
P.source("RING", MIDI, page=58, title="MIDI sheet p.58: colours of the energy ring")
P.source("SPEC", SHEET, page=2, title="Product sheet p.2: size, jog 150 mm; close-ups of BEAT ALIGN, tempo match and browser")
P.source("SHEET", SHEET, page=1, title="Product sheet p.1: whole unit, maker picture")
P.source("NEWS", PR, page=1, title="Launch news of 27 September 2018 (Spanish)")
P.source("CLOSE", PR, page=2, title="Launch news p.2: close-ups of the tempo fader, the mixer keys with the meter, the jog edge")
P.source("CAT2", CAT, page=2, title="Catalogue 2019 p.2: tempo fader close up")
P.source("CAT3", CAT, page=3, title="Catalogue 2019 p.3: unit from behind")
P.source("FLAT", "sera_top-down-flat-xl.jpg", title="Serato hardware page: straight-on top view, studio photo, 1800 px")
P.source("FRONT", "sera_front-xl.jpg", title="Serato hardware page: level front view, studio photo, 1800 px")
P.source("REAR", "sera_back-xl.jpg", title="Serato hardware page: level rear view, studio photo, 1800 px")
P.source("ANGLE", "sera_top-left-angle-xl.jpg", title="Serato hardware page: from the front left, studio photo, 1800 px")
P.source(
    "RIGHT", "hercules_DJCInpulse300_3-4_right_2.jpg", title="Maker support page: from the front right, studio photo, 1279 px"
)
P.source("COVER", MAN, page=1, title="User manual p.1: from the front left above, studio photo")
P.source("ANGLE_LF", "lensfree_angle.png", title="Serato three-quarter photo, copy without lens bend and at true height")
P.source("RIGHT_LF", "lensfree_right.png", title="Maker three-quarter photo from the right, copy without lens bend")
P.source("COVER_LF", "lensfree_cover.png", page=1, title="Manual cover photo, copy without lens bend")
P.source("FLAT_LF", "lensfree_flat.png", title="Serato straight-on photo, copy without lens bend")
P.source("LEFT", "static-thomann_13625806_800.jpg", title="Thomann: straight left end, unit under a clear dust cover")
P.source("DUSTR", "static-thomann_13625816_800.jpg", title="Thomann: straight rear, unit under a clear dust cover")
P.source("DUSTF", "static-thomann_13625811_800.jpg", title="Thomann: straight front, unit under a clear dust cover")
P.source("VDJ", "virtualdj_layout.png", title="VirtualDJ manual: whole top with numbers")
P.source("VDJPADS", "virtualdj_Hotcues.png", title="VirtualDJ manual: pads and mode keys, HOT CUE lit")
P.source(
    "PAGE",
    url="https://support.hercules.com/en/product/djcontrolinpulse300-en/",
    title="Maker support page: size, weight, product numbers, manuals",
    kind="page",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/hercules-djcontrol-inpulse-300-test/",
    title="Review with 20 close-up photos: jog 140 mm, tempo fader just under 37 mm",
    kind="page",
)
P.source(
    "MK2BOTTOM",
    url="https://images.static-thomann.de/pics/bdb/_55/556736/17904032_800.jpg",
    title="The later MK2 from below: only a hint for the first version",
    kind="other_version",
)
for k, n, t in (
    ("B_TOP", "07", "whole top from above with the lights on, 2032 px"),
    ("B_BROWSE", "09", "browser knob with its ring, ASSISTANT key, LOAD keys and two knobs from above"),
    ("B_JACK", "14", "headphone socket and its dish"),
    ("B_DIN", "16", "extension socket and the corner of the socket panel"),
    ("B_FX", "19", "effect knobs and ON key from above"),
    ("B_PADS", "20", "pads, transport and loop keys lit, from above"),
    ("B_TEMPO", "21", "tempo fader cap in its well, arrow lights"),
    ("B_JOG", "22", "jog wheel and knobs of the left deck"),
    ("B_KEYS", "23", "keys, jog edge and grooves, BEAT ALIGN"),
    ("B_REAR", "55", "unit from behind and above: sockets, knobs, jogs, all lights off"),
):
    P.source(
        k,
        next(f for f in sorted(os.listdir(P.raw + "/photo")) if f.startswith(f"bonedo_{n}_")),
        title=f"bonedo review, studio photo of a retail unit: {t}",
    )
P.source("BEHIND", "lensfree_behind.png", title="bonedo review photo from behind, copy without lens bend")

WORDS = P.drawing("work/words.json", "FLAT")  # boxes of the printed words, read on the straight-on photo

# ---- short ways to write a measured number -------------------------------------------------------------------------------
art = lambda v, how=None, tol=0.2: drw(v, "DECK+FLAT", how, tol)  # left deck: line art and photo agree
mix = lambda v, how=None, tol=0.2: drw(v, "MIXER+FLAT", how, tol)  # mixer: line art and photo agree
pic = lambda v, how=None, tol=0.25: photo(v, "FLAT", how, tol)  # only on the straight-on photo
up = lambda v, how="edge matched on three solved photos", tol=0.25: photo(v, "ANGLE+COVER+RIGHT", how, tol)  # heights
rear = lambda v, how=None, tol=0.25: photo(v, "REAR", how, tol)
front = lambda v, how=None, tol=0.25: photo(v, "FRONT", how, tol)
level = lambda v, how, tol=0.2: photo(v, "FRONT+REAR", how, tol)  # both level photos
# The photographed unit hangs a little between its feet: in the middle of the rear wall the bottom edge lies 1.2 mm and the edge under the
# slope 0.9 mm lower than at the ends, in front both lie 0.25 mm lower. The case of this packet is straight. So a height read in the middle
# of a wall is lifted back before it is written: rz (x 140 to 345) and rz_out (x 45 to 85 and 375 to 415) at the rear, fz in front.
SAG = "read %.2f on the photo and lifted, because the unit hangs lower between its feet"
rz = lambda z: round(2.35 + (z - 1.12) * 0.987, 2)
rz_out = lambda z: round(z + 0.7, 2)
fz = lambda z: round(z + 0.25, 2)
rear_z = lambda z, tol=0.3: rear(rz(z), SAG % z, tol)
front_z = lambda z, tol=0.25: front(fz(z), SAG % z, tol)
WHITE, RED, INK = "#eceae6", "#d8484c", "#1b191a"  # printing, read off the straight-on photo
LIT_RED, LIT_GREEN, LIT_WHITE, OFF_RIM = "#ff4a45", "#21e4a0", "#d6e4fa", "#c6c9cf"

# ---- frame and body ------------------------------------------------------------------------------------------------------
# The published 480 x 286 mm is the foot of the walls. They lean in, so the top edge is 477.1 x 281.2 mm. Origin of all x and y:
# the rear left corner of that top edge.
W, D = drw(477.1, "TOP+FLAT", "outer top edge; the base is 480.1 wide", 0.3), drw(
    281.2, "TOP+FLAT", "outer top edge; the base is 286.0 deep", 0.3
)
FOOT = level(2.35, "desk to the bottom edge of the walls")
H = level(32.35, "desk to the flat top face; walls 30.0 high plus the feet")
PITCH = drw(
    295.6, "TOP+FLAT", "jogs, knobs, keys, pads and faders of the right deck all sit this far to the right of the left deck", 0.15
)
DX = float(PITCH)
KNOB_TOP = up(17.0, "browser knob, the tallest piece", 0.3)
P.identity = dict(
    brand="Hercules",
    model="DJControl Inpulse 300 (first version)",
    maker="Guillemot Corporation S.A.",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2018, "NEWS", "shown 27 September 2018, on sale 26 October 2018"),
    status="discontinued",
    product_numbers=["4780883", "4780889"],
    gtin="3362934745691",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    not_to_mix_up_with="DJControl Inpulse 300 MK2 (2022): other printing, low jogs, silver strip. Many shops show the MK2 under this name.",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=pic(
        1.5, "stand-in for the small cut at the front corners; the rear corners are cut at 45 degrees, see bottom_case", 1.0
    ),
    published=dict(
        width_mm=pub(480, "M4"),
        depth_mm=pub(286, "M4"),
        height_mm=pub(52, "M4", "also 52 on the product sheet; the photos give 49.4"),
        weight_kg=pub(1.8, "M4"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + KNOB_TOP,
        base_width_mm=drw(480.1, "TOP+REAR", None, 0.3),
        base_depth_mm=drw(286.0, "TOP+FLAT", None, 0.4),
        base_starts_at=[-1.48, -1.64],
        flat_top_face=dict(x=[2.47, 474.6], y=[2.45, 279.7], note="inside the chamfer that runs round the top"),
    ),
    feet=dict(
        count=6,
        dia_mm=10,
        centres_mm=[[8.8, 13.2], [231.7, 13.2], [468.8, 13.2], [8.8, 270.0], [239.4, 270.0], [468.8, 270.0]],
        note="four corner feet on the photos; the two middle ones only on the small line drawings",
    ),
    engine=dict(
        body_color="#1b1c22",
        face_color="#1b1c22",
        top_color="#2b2a2b",
        legend_color=WHITE,
        legend_dim_color="#b9b8b4",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 178.6], finish="fine matt grain"),
        dict(id="mixer", x=[178.6, 298.3], finish="fine matt grain"),
        dict(id="deck_right", x=[298.3, 477.1], finish="fine matt grain"),
    ],
    seams=[dict(x=178.6, y0=9, y1=271.5), dict(x=298.3, y0=9, y1=271.5)],
)
P.materials = [
    dict(
        part="top face",
        material="ABS (est)",
        finish="dark charcoal with a fine matt grain, like soft paint",
        color="#2b2a2b",
        src="FLAT",
    ),
    dict(part="walls", material="ABS (est)", finish="smooth satin, looks a little blue", color="#1b1c22", src="FRONT"),
    dict(part="jog rim", material="plastic", finish="high gloss black", color="#1a1712", src="ANGLE"),
    dict(
        part="keys and pads",
        material="translucent rubber or plastic with a dark printed top",
        finish="rim cloudy, print matt",
        color=OFF_RIM,
        src="FLAT",
    ),
]
P.specs = dict(
    power="USB bus power",
    audio="24 bit / 44.1 kHz, 4 channels out",
    master_out="5 dBu into 1 kohm, THD+N -80 dB",
    headphones="5 dBu into 32 ohm, THD+N -75 dB",
    weight_kg=1.8,
    jog="touch detection (capacitive), top plate",
    pads="8 per deck, 8 modes",
    software="DJUCED, Serato DJ Lite",
    in_the_box=["unit", "braided red and black USB cable", "warranty card"],
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what='extension port, 6-pin mini-DIN shape, "reserved"', count=1),
    dict(panel="front", what="headphones, 3.5 mm stereo mini jack", count=1),
]
P.check("base width, line art and level photos", 480.1, 480, "M4", 0.5)
P.check("base depth, line art and straight-on photo", 286.0, 286, "M4", 0.5)
P.check(
    "overall height, desk to the top of the browser knob: 49.4 on both level photos, where all sockets are perfectly round, so the photos are not squeezed; the printed 52 is rounded up or an early drawing (the MK2 measured 49.8 against the same 52)",
    H + KNOB_TOP,
    52,
    "M4",
    6,
)
P.check(
    "jog wheel: the maker gives 150 mm, which is the hole it stands in; the wheel itself is 138.8 at the panel",
    148.1,
    150,
    "SPEC",
    2,
)
P.check("jog wheel at the panel against the bonedo review (140 mm)", 138.8, 140, "BONEDO", 2)
P.check("length of the tempo scale against the bonedo review (just under 37 mm)", 36.5, 37, "BONEDO", 2)


# ---- case pieces ---------------------------------------------------------------------------------------------------------
def level_outline(
    z, x0, x1, y0, y1, centre, rear_cut, front_cut
):  # the case from above at one height; centre = y of the flat field under the mixer
    return dict(
        z=z,
        pts=[
            [x0 + rear_cut, y0],
            [x1 - rear_cut, y0],
            [x1, y0 + rear_cut],
            [x1, y1 - front_cut],
            [x1 - front_cut, y1],
            [298.2, y1],
            [293.2, centre],
            [183.8, centre],
            [178.8, y1],
            [x0 + front_cut, y1],
            [x0, y1 - front_cut],
            [x0, y0 + rear_cut],
        ],
    )


LEVELS = [
    level_outline(2.35, -1.5, 478.6, -1.64, 284.4, 283.4, 3.8, 4.5),
    level_outline(29.85, 0, 477.1, 0, 281.3, 280.42, 3.8, 1.6),
    level_outline(30.85, 1.0, 476.1, 0.95, 281.2, 280.31, 3.2, 1.5),
    level_outline(31.85, 1.98, 475.12, 1.95, 280.2, 280.2, 2.65, 1.2),
    level_outline(32.35, 2.47, 474.6, 2.45, 279.7, 279.65, 2.35, 1.0),
]
CUTS = [
    dict(xy=[[158.4, -5], [318.55, -5], [318.55, 9], [158.4, 9]], h=28.5, at=[0, 0, 1.35]),
    dict(rz=[[0, 0], [6.25, 0], [6.25, 2.4], [6.75, 3.0], [6.75, 9], [0, 9]], at=[278.1, 278.4, 20.8], axis=[0, 1, 0]),
]
P.part(
    "bottom_case",
    "Case shell: walls, chamfer and bottom",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        base_w=drw(480.1, "TOP+REAR", "foot of the walls", 0.3),
        base_d=drw(286.0, "TOP+FLAT", "foot of the walls", 0.4),
        wall_lean_ends=level(1.5, "how far the foot of the wall stands out past the top edge", 0.2),
        wall_lean_rear=pic(1.64, "as above", 0.25),
        wall_lean_front=pic(3.17, "as above, outer ends of the deck fronts", 0.3),
        chamfer_run_ends=pic(2.47, "flat slope round the top face"),
        chamfer_drop_ends=level(2.5, "lower edge of the slope"),
        chamfer_run_rear=pic(2.45),
        chamfer_drop_rear=rear(2.45),
        chamfer_run_front=pic(1.5),
        chamfer_drop_front=front(1.5),
        front_centre_x0=front(178.8, "here the left deck front ends in a sharp upright edge", 0.3),
        front_centre_x1=front(298.2, "here the right deck front begins, same edge", 0.3),
        front_centre_ramp_w=photo(
            5.0, "ANGLE+COVER+RIGHT+FRONT", "soft slope from that edge back to the flat centre, on both sides", 1.0
        ),
        front_centre_set_back_foot=photo(
            1.0,
            "ANGLE+FLAT",
            "the flat centre lies this far behind the deck fronts at the foot of the wall; 1.2 and 0.86 on the two photos",
            0.3,
        ),
        front_centre_set_back_top=photo(0.9, "FLAT", "the same at the top of the wall", 0.2),
        front_centre_chamfer=front(0.5, "the slope under the top edge is only this high in the centre", 0.15),
        front_centre_chamfer_run=pic(0.55, "and this deep, seen from above", 0.15),
        hollow_tip_x=photo(
            174.0, "ANGLE+COVER+RIGHT+FRONT", "inner end of the hollow in the left deck front; mirrored on the right", 1.5
        ),
        hollow_depth=est(1.0, "soft shading only, no edge that could be measured", 0.7),
        rear_corner_cut=pic(3.8, "both rear corners are cut at 45 degrees, full height", 0.3),
        front_corner_cut_top=pic(1.5, "front corners: a narrow facet at the top edge", 0.4),
        front_corner_cut_base=pic(4.5, "the same facet at the foot of the wall", 0.8),
        pocket_w=pic(472.2, "the flat face"),
        pocket_d=pic(277.2, "the flat face"),
        pocket_depth=est(
            4.5, "the shell is hollow; the pocket only has to be deeper than the tempo well and the light holes", 1.5
        ),
        wall_thickness=est(2.2, "usual wall of a moulded shell", 0.7),
    ),
    profile=dict(
        kind="outline_xz",
        what="the case seen from the front, pulled along the depth; the front and rear walls lean as in dims",
        pts=[[-1.5, 2.35], [478.6, 2.35], [477.1, 29.85], [474.6, 32.35], [2.47, 32.35], [0, 29.85]],
        side_yz=[[-1.64, 2.35], [284.37, 2.35], [281.2, 30.85], [279.7, 32.35], [2.45, 32.35], [0, 29.9]],
        side_what="the case seen from the left end: y from the rear edge, z above the desk; true for the deck fronts, not for the centre field",
        cuts=CUTS,
        cuts_what="taken out of the case, in the frame of the top (x, y) and above the desk (z): the opening of the rear socket panel and the dish of the headphone socket; their depths are estimates",
        levels=LEVELS,
        levels_what="outlines of the case from above (x, y in the frame of the top) at five heights above the desk; every outline has the same 12 points in the same order, so they can be lofted",
        front_hollow=dict(
            what="left deck front, seen from the front: x as on the top, z above the desk. Right deck: x becomes 477.1 - x",
            upper_edge_xz=[
                [12, 25.0],
                [25, 23.7],
                [40, 19.5],
                [55, 16.9],
                [70, 16.1],
                [85, 14.9],
                [100, 13.9],
                [115, 12.6],
                [130, 11.4],
                [145, 10.1],
                [160, 8.9],
                [174, 7.6],
            ],
            lower_edge_xz=[
                [40, 11.7],
                [55, 10.6],
                [70, 9.9],
                [85, 9.0],
                [100, 8.1],
                [115, 7.5],
                [130, 6.9],
                [145, 6.5],
                [160, 6.5],
                [174, 7.6],
            ],
            c="photo",
            src="ANGLE+COVER+RIGHT+FRONT",
            tol=0.7,
        ),
        c="photo",
        src="FRONT+REAR+FLAT",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1b1c22",
    finish="smooth satin black with a slight blue cast; the slope round the top catches the light",
    detail=[
        "The box is wider at the desk than at the top: every wall leans in. profile.levels gives its outline from above at five heights: loft them.",
        "A flat slope of about 2.5 x 2.5 mm runs round the top face; along the front it is only 1.5 mm.",
        "Both rear corners are cut at 45 degrees. The front corners have a narrow facet that grows wider toward the desk.",
        "The front wall is one moulding with a step: under the mixer (x 178.8 to 298.2) a flat field lies about 1 mm further back. Each deck front ends there in a sharp upright edge, then a soft slope 5 mm wide leads back to the flat field. No gap can be seen between them.",
        "Each deck front carries a long wedge-shaped hollow (profile.front_hollow, left side; mirror it on the right). It starts as a point beside the centre field and grows wider and softer toward the outer end. Above it the wall leans out, inside it the wall turns back toward the case and faces down a little, below it the wall leans out again. So it looks dark under light from above, and bright where it mirrors a white table.",
        "The photographed unit hangs between its feet: 1.2 mm lower in the middle of the rear wall, 0.25 mm in the middle of the front. The packet gives a straight case, and all heights on the walls are lifted to fit it.",
        "Maker lettering is printed on both ends, the rear and the front: leave these zones blank.",
    ],
    refs=[
        ("ANGLE", "left end, front walls and slope"),
        ("RIGHT", "right end and the hollow in the front walls"),
        ("FRONT", "front from corner to corner"),
        ("REAR", "rear from corner to corner"),
        ("LEFT", "straight left end"),
    ],
    build=[
        "Draw the front outline and pull it along the depth, then lean the front wall by 3.2 mm and the rear wall by 1.6 mm.",
        "Cut the rear corners at 45 degrees and put the growing facet on the front corners.",
        "Bevel the top edge: 2.5 mm at the ends and the rear, 1.5 mm in front.",
        "Set the centre of the front back by 1 mm with a soft slope 5 mm wide at both sides.",
        "Press the wedge-shaped hollow into both deck fronts: sharp near its inner tip, soft toward the outer end.",
        "Cut the pocket for the top face and the openings of the rear and front panels.",
    ],
    unknown=[
        "depth of the hollow in the deck fronts (about 1 mm by eye)",
        "wall thickness",
        "the whole underside: screws, vents, label and where the bottom is parted from the shell",
    ],
)
P.part(
    "top_cover",
    "Top cover: printed top face",
    "plate",
    dict(
        w=pic(472.2, "between the slopes"), d=pic(277.2, "between the slopes"), h=est(2.0, "usual wall of a moulded cover", 0.7)
    ),
    dims=dict(
        groove_x_left=pic(178.6),
        groove_x_right=pic(298.3),
        groove_w=pic(1.0, "dark line", 0.2),
        groove_y0=pic(9.0, None, 0.4),
        groove_y1=pic(271.5, None, 0.4),
        groove_depth=est(0.6, "narrow dark line on every photo", 0.3),
        tempo_well_w=art(20.2),
        tempo_well_d=art(63.9),
        tempo_well_corner_r=pic(0.8, None, 0.3),
        tempo_well_depth=photo(
            3.0, "ANGLE+COVER+RIGHT", "the lines printed on its floor lie this far down on three solved photos", 0.2
        ),
        jog_well_dia=art(148.1),
        jog_well_depth=est(6, "black all the way down on every picture", 3),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2b2a2b",
    finish="dark charcoal with a fine matt grain; white and red printing",
    detail=[
        "On the real unit the flat face and the slope round it look like one moulding: no seam shows between them. The packet parts them there so that the printed face is a flat plate.",
        "Two straight grooves part the mixer from the decks.",
        "Each tempo fader stands in a rectangular well 3 mm deep. Its floor is as grey as the face and carries the word TEMPO, the scale and the slot.",
        "Each jog stands in a round well with black walls.",
    ],
    refs=[
        ("FLAT", "the whole face from above"),
        ("TOP", "line art of the same"),
        ("CLOSE", "grain, tempo well and printing close up"),
        ("ANGLE", "grooves and wells at an angle"),
    ],
    build=[
        "Flat plate, set flush into the case.",
        "Cut one opening for every knob, key, pad and jog from assembly.json, and the fader slots.",
        "Sink the two tempo wells 3.0 mm with sharp corners and print their floor.",
        "Cut the two grooves.",
        "Fine grain in the normal map, roughness about 0.55.",
    ],
    unknown=["true thickness", "depth of the jog wells"],
)
PANEL_CUTS = [
    (306.3, rz(20.85), -1, dict(rz=[[0, 0], [5.15, 0], [5.15, 1.5], [6.6, 1.6], [7.1, 2.51], [7.1, 6], [0, 6]])),
    (220.45, rz(20.3), 0.5, dict(box=[16.2, 14.4, 5], r=0.8)),
    (220.45, rz(20.1), -1, dict(box=[9.6, 9.0, 5])),
    (255.95, rz(20.6), -1, dict(cyl=[8.8, 5])),
    (240.92, rz(20.6), -1, dict(cyl=[8.8, 5])),
]  # x, z, lowest point, shape: dish and hole of the extension port, sunk USB field, USB shell, two RCA holes
P.part(
    "rear_panel",
    "Rear socket panel",
    "panel",
    dict(
        w=rear(159.65, "at half height; 159.3 at the top, 160.1 at the bottom", 0.3),
        hgt=rear(27.0, "bottom edge of the wall to the black gap under the slope", 0.3),
        h=est(1.5, "thin plate or wall", 0.7),
    ),
    dims=dict(
        x0=rear(158.65, "at half height"),
        x1=rear(318.3, "at half height"),
        z0=rear(2.35, "level with the bottom edge of the wall beside it", 0.2),
        z1=rear(29.35, SAG % 28.45, 0.3),
        gap_sides=rear(0.45, "black upright line on both sides", 0.15),
        gap_top=rear(0.5, "black line between the panel and the slope", 0.2),
        top_edge_r=rear(0.4, "bright line along its top edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="its inner face; x right, y down from its middle, as seen from behind",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[dict(xy=[[-79.65, -13.5], [79.65, -13.5], [80.05, 13.5], [-80.05, 13.5]], h=1.5)]
        + [dict(q, at=[round(238.48 - x, 2), round(15.85 - z, 2), h], cut=True) for x, z, h, q in PANEL_CUTS],
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#1b1c22",
    finish="satin black like the wall",
    detail=[
        "A separate rectangle under the mixer, flush with the rear wall. It runs from the bottom edge of the wall up to the slope; a thin black gap parts it at the top and at both sides, not below.",
        "Its top edge is rounded and shows as a bright line. The two sides spread by about 0.4 mm toward the bottom.",
        "All sockets sit in it: extension port, RCA pair with a screw between them, USB.",
    ],
    refs=[
        ("REAR", "panel with its gap and all sockets"),
        ("DUSTR", "the same from a second photo"),
        ("CAT3", "unit from behind"),
    ],
    build=[
        "Flat plate, flush with the leaning rear wall, bottom edges level.",
        "Black gap 0.5 mm above it and 0.45 mm at both sides.",
        "Round its top edge 0.4 mm.",
        "Openings for the four sockets and the screw.",
    ],
    unknown=["how it is held"],
)
P.part(
    "foot",
    "Foot with rubber pad",
    "foot",
    dict(dia=level(10.0, "width at the case", 0.4), h=FOOT),
    dims=dict(low_dia=level(9.4, "width 0.8 mm above the desk", 0.4), pad_dia=level(7.2, "black pad below", 0.5)),
    profile=dict(
        kind="revolve",
        base="the desk",
        c="photo",
        src="FRONT+REAR",
        tol=0.4,
        rz=[[0, 0], [3.2, 0], [3.6, 0.4], [3.6, 0.75], [4.7, 0.8], [5.0, 2.35], [0, 2.35]],
    ),
    look=dict(type="foot"),
    material="plastic ring with a black rubber pad (est)",
    colour="#0d0d0e",
    finish="matt",
    detail=["A low round boss, 10 mm wide, with a smaller black pad under it."],
    refs=[
        ("FRONT", "two front feet"),
        ("REAR", "two rear feet"),
        ("LEFT", "feet at the left end"),
        ("OUTLINE", "three feet in the front and three in the rear drawing"),
    ],
    build=["Short cylinder 10 mm wide that narrows to 9.4 mm.", "Black pad 7.2 mm wide below, edge rounded 0.4 mm."],
    unknown=["shape seen from below"],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
# side outlines: [radius, height above the panel]; checked by drawing them over the three angled photos (fit within 0.3 mm);
# TALL also traced on the level rear photo, four knobs (within 0.15 mm)
TALL = [
    [7.6, -0.8],
    [7.75, 0],
    [7.65, 0.5],
    [7.15, 1.1],
    [6.4, 1.8],
    [5.9, 2.4],
    [5.75, 3.6],
    [4.98, 15.6],
    [4.75, 16.0],
    [4.5, 16.3],
    [4.15, 16.5],
]
GAIN = [[6.7, -0.8], [6.8, 0], [6.7, 0.5], [6.2, 1.1], [5.4, 1.8], [5.0, 2.4], [4.9, 3.4], [4.15, 13.8], [3.9, 14.2]]
FILT = [[8.0, -0.8], [8.0, 0], [7.9, 0.8], [7.6, 1.8], [7.45, 3.0], [6.95, 13.5], [6.65, 13.9]]
BROW = [[10.6, -0.8], [10.4, 1.0], [9.45, 15.4], [9.2, 16.3], [8.7, 16.8], [8.0, 17.0]]
FLUTES = "12 narrow flutes, one every 30 degrees; each ends in a small round dimple about 4 mm above the panel, so that the skirt below stays smooth."


def knob(id, name, rz, tol, body, hole, pointer, refs, detail=(), same_as=None, colour="#141311", cap="#363433", **kw):
    top = rz[-1][1]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=up(2 * next(r for r, z in rz if z >= 3), "body above the skirt", 0.4),
            skirt_dia=up(2 * rz[1][0], "skirt at the panel", 0.4),
            h=up(top, "three solved photos and both level photos", tol),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color=cap, body_color=colour, pointer_color=pointer, ribs=12),
        dims=dict(
            opening_dia=hole,
            top_dia=up(2 * rz[-1][0], "flat top", 0.3),
            pointer_w=level(1.95, "half-round bar on the front and rear photos; from above 1.7 mm of it look bright", 0.2),
            pointer_len=pic(4.0, "on the top; it runs on over the edge and down the side", 0.5),
            pointer_rises_above_cap=level(1.0, "GAIN and FILTER knobs, seen against the darker knob behind them", 0.2),
            pointer_proud_of_side=est(0.9, "on the angled photos the bar stands out behind the edge of the cap", 0.4),
            pointer_side_foot_above_panel=photo(1.6, "REAR", "foot of the bar on the skirt, six knobs", 0.3),
            flute_pitch_deg=drw(30, "MIXER+FLAT", "12 marks round the knob", 1),
            flute_w=photo(0.6, "REAR", None, 0.2),
            flute_foot_above_panel=photo(4.1, "REAR+ANGLE", "middle of the dimples", 0.3),
            dimple_dia=photo(0.7, "REAR", None, 0.2),
            top_edge_r=photo(0.8 if rz is TALL else 0.45, "FRONT+REAR", "rounded edge of the cap", 0.2),
        ),
        profile=dict(
            kind="revolve", rz=rz, base="top face; it goes 0.8 mm down into the hole", c="photo", src="ANGLE+COVER+RIGHT", tol=0.3
        ),
        material="plastic, soft satin",
        colour=f"{colour} sides (three angled photos), {cap} top (straight-on photo)",
        finish="satin black, darker flutes; " + {"#f2eee7": "white", "#ff442f": "red"}[pointer] + " pointer",
        detail=[FLUTES] + list(detail),
        motion=dict(kind="rotate", axis="z", range_deg=drw(280, "MIXER+FLAT", "end dots at 140 degrees to both sides", 4)),
        mount="push fit on a pot shaft (est)",
        refs=refs,
        build=[
            "Revolve the outline.",
            "Cut 12 round flutes that run out in a dimple.",
            f"Add the pointer, colour {pointer}: a half-round bar 2 mm wide that stands 1 mm proud, from the middle of the cap over the edge and down the side to 1.6 mm above the panel, square foot with rounded corners.",
            "Dark round hole in the cover, about 1 mm wider than the skirt all round.",
        ],
        unknown=["shaft bore"],
        same_as=same_as,
        **kw,
    )


knob(
    "knob",
    "Rotary knob, white pointer (FX, DRY/WET, HIGH, MID, LOW)",
    TALL,
    0.25,
    11.5,
    mix(17.57, "dark ring round the knob"),
    "#f2eee7",
    [
        ("ANGLE", "side outline of ten of them"),
        ("FLAT", "from above"),
        ("COVER", "side outline"),
        ("MIXER", "plan"),
        ("B_FX", "close up"),
    ],
)
knob(
    "knob_level",
    "Rotary knob, red pointer (MASTER, HEADPHONES)",
    TALL,
    0.25,
    11.5,
    mix(17.57, "dark ring round the knob"),
    "#ff442f",
    [("FLAT", "red pointer from above"), ("ANGLE", "side outline"), ("RIGHT", "both knobs from the right")],
    ["Same knob as the white one, only the pointer is red."],
    same_as="knob",
)
knob(
    "knob_gain",
    "GAIN knob (smaller and lower)",
    GAIN,
    0.3,
    9.8,
    mix(15.95, "dark ring round the knob", 0.3),
    "#f2eee7",
    [("FLAT", "from above, smaller than the EQ knobs"), ("ANGLE", "side outline"), ("RIGHT", "side outline")],
    ["Same family as the EQ knob, 1.7 mm narrower and 2.3 mm lower."],
    cap="#424042",
)
knob(
    "knob_filter",
    "FILTER knob (wide and flat)",
    FILT,
    0.3,
    14.9,
    mix(17.57, "dark ring round the knob"),
    "#f2eee7",
    [
        ("FLAT", "from above, the wide flat top"),
        ("ANGLE", "side outline"),
        ("COVER", "side outline"),
        ("MIXER", "plan with 12 marks"),
    ],
    ["Nearly a cylinder: the wide flat top has a thin bright rim."],
    cap="#2c2d33",
)
P.part(
    "browse_knob",
    "Browser knob (push encoder)",
    "encoder",
    dict(dia=up(20.8, "foot of the knob", 0.4), h=KNOB_TOP, ring_dia=mix(27.2, "lit ring round it")),
    look=dict(
        type="encoder", style="large lit_ring smooth no_pointer", cap_color="#39383d", body_color="#111110", light="#4866d0"
    ),
    dims=dict(top_dia=up(16.0, "flat top inside the round edge", 0.5), edge_dia=up(18.4, "top edge", 0.4)),
    profile=dict(kind="revolve", rz=BROW, base="top face", c="photo", src="ANGLE+COVER+RIGHT", tol=0.3),
    material="plastic, soft satin",
    colour="#111110 sides (three angled photos), #39383d top (straight-on and angled photos)",
    finish="satin black, smooth all round, no flutes and no pointer; flat top with a softly rounded edge",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    refs=[
        ("ANGLE", "the tallest piece, side outline"),
        ("FLAT", "from above with its lit ring"),
        ("SPEC", "close up with ring and assistant key"),
        ("RIGHT", "side outline"),
    ],
    build=["Revolve the outline.", "Stand it in the middle of the lit ring."],
    unknown=["detents per turn"],
)
P.part(
    "browse_ring",
    "Energy ring round the browser knob",
    "light",
    dict(dia=mix(27.2, "outside of the lit ring"), h=est(0.8, "thickness of a light guide", 0.4)),
    look=dict(type="lamp", style="ring", light="#4866d0", inner_dia=21.8),
    dims=dict(opening_dia=mix(27.2, "hole in the cover", 0.3), inner_dia=pic(21.8, "gap to the knob", 0.6)),
    light=dict(
        colour="#4866d0 on the photos, nearly white (#8db0fe) in the middle of the band; the maker lists blue, green, orange and red for the energy level",
        where="the whole ring glows and shines on the foot of the knob",
    ),
    material="translucent plastic",
    colour="#c6c9cf",
    finish="cloudy; when it is off it is expected to look light grey (no picture shows it off)",
    refs=[
        ("FLAT", "lit blue from above"),
        ("SPEC", "close up, lit blue"),
        ("ANGLE", "lit blue at an angle"),
        ("RING", "table of its colours"),
    ],
    build=["Flat ring 27.2 outside, 21.8 inside.", "Emission in one of four colours: blue, green, orange, red."],
    unknown=["how it looks when it is off"],
)

# ---- keys and pads -------------------------------------------------------------------------------------------------------
# A lit key is a cloudy body with sloped sides and a dark printed field on top. The rim round the field glows, and the letters too.
TACT = dict(kind="press", axis="z", travel_mm=est(0.5, "small switch or rubber dome under the key", 0.3))
OFF = f"Off, the rim is cool light grey ({OFF_RIM}) and the letters are dull grey; on, the rim glows and the letters light up. In bright studio light a red key looks pale: the rim about #ffb4b4, the deep red only at its foot."
GAP = lambda v: est(float(v) + 0.5, "a thin gap of about 0.25 mm all round, hardly to be seen on the photos", 0.3)


def key(
    id,
    name,
    w,
    d,
    h,
    field,
    light,
    refs,
    read=art,
    kind="button",
    style="framed",
    corner=0.8,
    same_as=None,
    off="",
    detail=(),
    build=(),
    unknown=(),
    look=None,
    material="cloudy plastic or rubber body with a dark printed top",
    finish="rim satin and cloudy, printed field smooth",
    colour=None,
):
    P.part(
        id,
        name,
        kind,
        dict(w=read(w), d=read(d), h=h, corner_r=pic(corner, None, 0.3)),
        dims=dict(
            opening_w=GAP(w),
            opening_d=GAP(d),
            opening_corner_r=est(corner + 0.2, "follows the key", 0.3),
            print_w=pic(field[0], "dark field on top"),
            print_d=pic(field[1], "dark field on top"),
            top_bevel=photo(
                0.5,
                "ANGLE+COVER+RIGHT",
                "the top is this much smaller than the foot on every side: sloped sides and a soft edge",
                0.25,
            ),
        ),
        look=dict(
            dict(type="performance_pad" if kind == "pad" else "button", style=style, print_color=INK),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        light=dict(colour=light, where="the rim round the dark field, the sides and the letters") if light else None,
        material=material,
        colour=colour or f"{OFF_RIM} rim when off, {INK} printed field",
        finish=finish,
        motion=TACT,
        refs=refs,
        detail=[OFF] * (style.startswith("framed")) + ([off] if off else []) + list(detail),
        build=[
            "Rounded box with softly bevelled edges and slightly sloped sides.",
            "Dark printed field on top, set in by the width of the rim.",
        ]
        + list(build)
        + ["Emission in the rim, sides and letters when lit."] * bool(light),
        unknown=list(unknown),
        same_as=same_as,
    )


ZK = lambda v, more="": up(
    v, "three solved photos: top edge, place of the dark field, and height of the side against the pads" + more
)
FRONTAL = "; the level front photo shows the same"
# signs on the keys: filled outlines in mm from the middle of the key, x to the right, y toward the player (traced on the straight-on photo, 0.15 mm)
bar = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
cup = [
    [0, -1.85],
    [0.57, -1.75],
    [1.1, -1.45],
    [1.45, -1.0],
    [1.7, -0.45],
    [1.75, 0.3],
    [1.73, 0.95],
    [1.6, 1.4],
    [1.2, 1.85],
    [0.95, 1.92],
    [0.75, 1.8],
    [0.7, 1.5],
    [0.7, 0.75],
    [0.86, 0.4],
    [1.3, 0.15],
    [1.37, -0.4],
    [1.2, -0.85],
    [0.78, -1.28],
    [0, -1.53],
]  # right half of the headphones
SIGN = dict(
    play_pause=[
        dict(outline=[[-4.55, -1.05], [-2.4, 0.1], [-4.55, 1.25]]),
        dict(outline=[[-0.4, -1.55], [-0.08, -1.4], [-1.02, 1.65], [-1.35, 1.5]]),
        dict(outline=bar(1.02, -1.1, 2.1, 1.55)),
        dict(outline=bar(2.78, -1.1, 3.82, 1.55)),
    ],
    headphones=[
        dict(outline=[[round(x - 0.22, 2), y] for x, y in cup]),
        dict(outline=[[round(-x - 0.22, 2), y] for x, y in cup]),
    ],
    list=[
        dict(outline=o)
        for y in (-2.39, -0.8, 0.8, 2.39)
        for o in (
            bar(-2.6, round(y - 0.4, 2), -1.87, round(y + 0.4, 2)),
            bar(-1.58, round(y - 0.35, 2), 2.55, round(y + 0.35, 2)),
        )
    ],
    beatmatch=json.load(open(f"{P.raw}/work/icons.json"))["beatmatch"],
)
key(
    "pad",
    "Performance pad",
    20.6,
    20.6,
    ZK(2.25, FRONTAL),
    (17.1, 16.8),
    LIT_RED,
    [
        ("FLAT", "eight pads from above, four of them lit"),
        ("CLOSE", "pads 2 and 8 close up"),
        ("ANGLE", "sides of the pads"),
        ("DECK", "plan"),
        ("VDJPADS", "pads straight on"),
    ],
    kind="pad",
    style="framed pad_rgb",
    look=dict(photo_color=LIT_RED, print_color="#333132"),
    material="cloudy silicone rubber with a dark printed top (est)",
    finish="rim soft and matt, printed square #333132 with a fine grain",
    colour=f"{OFF_RIM} rim when off, #333132 printed square",
    detail=[
        "The rim is 1.8 mm wide on all four sides and slopes outward to the panel.",
        "The number stands in the top left corner of the dark square: 4.6 high, 2.8 wide (the 1 only 1.8), about 1.7 from the left and the top edge of the square.",
    ],
)
key(
    "key_mode",
    "Pad mode key (HOT CUE, ROLL, SLICER, SAMPLER)",
    20.5,
    6.65,
    ZK(1.85),
    (17.7, 3.8),
    LIT_WHITE,
    [
        ("FLAT", "eight of them, HOT CUE lit"),
        ("DECK", "plan"),
        ("CLOSE", "ROLL and SLICER close up"),
        ("VDJPADS", "four in a row"),
    ],
)
key(
    "key_sync",
    "SYNC key",
    20.7,
    10.4,
    ZK(1.95),
    (17.8, 8.0),
    None,
    [("FLAT", "from above, off"), ("DECK", "plan"), ("ANGLE", "side")],
    off="It has a light (the MIDI sheet lists it), but it is off on every picture.",
    unknown=["colour of its light"],
)
key(
    "key_cue",
    "CUE key",
    20.7,
    12.9,
    ZK(1.95),
    (17.8, 10.4),
    LIT_RED,
    [("FLAT", "from above, lit"), ("DECK", "plan"), ("ANGLE", "side")],
    detail=["The letters glow orange (#ffb24a), the rim red."],
)
key(
    "key_play",
    "PLAY / PAUSE key",
    20.7,
    12.9,
    ZK(1.95, FRONTAL),
    (17.8, 10.4),
    LIT_GREEN,
    [("FLAT", "from above, lit green"), ("DECK", "plan"), ("ANGLE", "side"), ("RIGHT", "lit green")],
    same_as="key_cue",
    look=dict(sign_shapes=SIGN["play_pause"]),
    detail=["Same body as CUE; the light is green."],
)
key(
    "key_loop",
    "Loop IN / OUT key",
    11.7,
    6.5,
    ZK(1.5),
    (9.0, 3.8),
    LIT_RED,
    [("FLAT", "both keys, OUT lit"), ("DECK", "plan"), ("ANGLE", "side")],
)
key(
    "key_on",
    "Effect ON key",
    18.7,
    8.0,
    ZK(1.95),
    (15.8, 4.8),
    LIT_RED,
    [("FLAT", "from above, lit"), ("DECK", "plan"), ("COVER", "side"), ("B_FX", "close up")],
)
key(
    "key_phones",
    "Headphone cue key, deck 1 and 2",
    18.4,
    7.6,
    ZK(1.8),
    (15.9, 4.7),
    LIT_RED,
    [("FLAT", "both keys lit"), ("MIXER", "plan"), ("CLOSE", "both keys and MASTER")],
    read=mix,
    look=dict(sign_shapes=SIGN["headphones"]),
)
key(
    "key_master",
    "Headphone cue key, MASTER",
    18.4,
    7.6,
    ZK(1.8),
    (15.9, 4.7),
    None,
    [("FLAT", "from above, off"), ("MIXER", "plan"), ("CLOSE", "between the two lit keys")],
    read=mix,
    same_as="key_phones",
    off="Same body as the deck cue keys. It has a light that the hardware switches, but it is off on every picture.",
    unknown=["colour of its light"],
)
key(
    "key_guide",
    "BEATMATCH GUIDE key",
    18.5,
    7.9,
    ZK(2.0),
    (16.1, 4.6),
    LIT_WHITE,
    [("FLAT", "from above, lit white"), ("MIXER", "plan"), ("CLOSE", "close up in its white frame")],
    read=mix,
    look=dict(sign_shapes=SIGN["beatmatch"]),
    detail=["A printed white line frames it."],
)
key(
    "key_shift",
    "SHIFT key",
    20.8,
    6.9,
    ZK(1.7),
    (18.3, 4.4),
    None,
    [("FLAT", "white plate from above"), ("DECK", "plan"), ("ANGLE", "side"), ("RIGHT", "both SHIFT keys")],
    style="rubber plate",
    look=dict(cap_color="#e9e8e4", body_color="#1d1b1c", print_color="#e9e8e4"),
    material="black plastic with a white printed plate",
    colour="#1d1b1c body, #e9e8e4 plate",
    finish="black satin body, white smooth plate; not lit",
    detail=["The black body steps down round the white plate.", "Thin dark letters on the white plate."],
    build=["Step 0.5 mm down round the plate."],
)
key(
    "key_load",
    "LOAD key",
    18.8,
    7.7,
    ZK(1.65),
    (18.2, 6.8),
    None,
    [("FLAT", "both keys from above"), ("MIXER", "plan"), ("ANGLE", "side")],
    read=mix,
    style="rubber unlit",
    look=dict(cap_color="#1c1a1b", print_color="#1c1a1b"),
    material="black plastic",
    colour="#1c1a1b",
    finish="satin black all over, white printed word, not lit",
    detail=["Low flat key; a small step runs along its front edge."],
    build=["Small step along the front edge."],
)


def round_key(id, name, disc, h, light, refs, dia, read, same_as=None, detail=(), look=None):
    P.part(
        id,
        name,
        "button",
        dict(dia=read(dia), h=ZK(h)),
        dims=dict(
            opening_dia=GAP(dia),
            top_print_dia=pic(disc, "dark disc on top"),
            top_bevel=photo(0.5, "ANGLE+COVER+RIGHT", "soft round edge", 0.25),
        ),
        look=dict(type="button", style="round_icon", hole_dia=dia + 0.5, light=light, print_color=INK, **(look or {})),
        colour=f"{OFF_RIM} ring when off, {INK} disc",
        material="cloudy plastic body with a dark printed disc",
        finish="ring satin and cloudy, disc smooth",
        motion=TACT,
        refs=refs,
        light=dict(colour=light, where="ring round the dark disc, the sides and the letters"),
        detail=[OFF] + list(detail),
        build=[
            "Low cylinder with a softly rounded top edge.",
            "Dark printed disc on top.",
            "Emission in the ring and the letters when lit.",
        ],
        same_as=same_as,
    )


round_key(
    "key_vinyl",
    "VINYL key (round, lit white)",
    7.3,
    1.5,
    LIT_WHITE,
    [("FLAT", "from above, lit"), ("DECK", "plan"), ("ANGLE", "side")],
    10.2,
    art,
)
round_key(
    "key_slip",
    "SLIP and Q key (round, lit red)",
    7.3,
    1.5,
    LIT_RED,
    [("FLAT", "SLIP lit, Q off"), ("DECK", "plan"), ("ANGLE", "Q lit on the right deck")],
    10.2,
    art,
    same_as="key_vinyl",
    detail=["Same body as VINYL; the light is red and the letters glow orange."],
)
round_key(
    "key_assistant",
    "ASSISTANT key (round, lit white)",
    8.6,
    1.7,
    LIT_WHITE,
    [("FLAT", "from above, lit"), ("MIXER", "plan"), ("SPEC", "close up")],
    10.3,
    mix,
    detail=["The dark disc is wider than on the VINYL key, so the ring is thinner."],
    look=dict(sign_shapes=SIGN["list"]),
)

# ---- jog -----------------------------------------------------------------------------------------------------------------
RINGS = dict(
    top_ring=dict(inner_dia=115.1, outer_dia=117.1, color=WHITE),
    hub_ring=dict(inner_dia=46.6, outer_dia=52.9, color=WHITE),
    small_ring=dict(inner_dia=11.4, outer_dia=19.7, color=WHITE, notch=dict(tip_radius=8.65, w=2.95)),
)  # printed on the plate
RIM = [
    [70.9, -6.0],
    [70.9, -5.0],
    [69.8, -4.6],
    [69.5, -0.5],
    [69.4, 0],
    [61.4, 14.6],
    [61.2, 14.9],
]  # a straight cone; checked on three angled and both level photos
# One scoop of the rim: [radius, degrees clockwise from its start seen from above, height above the panel]. Radius and angle are the mean of all
# 13 scoops on the line art, checked on the straight-on photo. The height of the deep line was found by cutting the sight lines of both level photos
# with that drawn line (11 scoops, within 0.3 mm); the angled photo from the right shows the same line at the same place. The two sides lie on the cone.
SCOOP = dict(
    deep_line=[
        [61.7, 0.5, 14.6],
        [61.8, 2, 13.4],
        [61.93, 4, 11.8],
        [62.17, 6, 10.55],
        [62.6, 8, 9.25],
        [63.3, 10, 7.85],
        [64.2, 12, 6.4],
        [65.2, 14, 4.9],
        [66.4, 16, 3.35],
        [68.05, 18, 1.7],
        [69.4, 19.8, 0],
    ],
    start_side=[[61.4, 0.2, 14.6], [63.0, 1.5, 11.7], [65.0, 3.1, 8.0], [67.0, 4.6, 4.4], [69.4, 6.3, 0]],
    end_side=[[61.4, 13.3, 14.6], [63.0, 14.75, 11.7], [65.0, 16.5, 8.0], [67.0, 18.1, 4.4], [69.4, 19.9, 0]],
)
P.part(
    "jog_rim",
    "Jog wheel, scooped rim",
    "jog",
    dict(
        dia=photo(138.8, "ANGLE+COVER+RIGHT+FLAT", "at the panel, the widest place that can be seen", 0.4),
        top_dia=art(122.4, "thin bright edge at the top"),
        h=up(14.9, "top of the rim on two photos", 0.3),
        recess_dia=art(148.1, "hole in the cover"),
        hub_dia=art(52.9, "outside of the big white ring"),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped cone",
        top_finish="grooved",
        top_color="#373637",
        rim_color="#1a1712",
        hub_color="#141313",
        scallops=13,
        scallop_len_mm=30,
        **RINGS,
    ),
    dims=dict(
        opening_dia=art(148.1, "hole in the cover"),
        top_edge_radius=art(61.2, "thin bright chamfer"),
        flat_ring_inner_radius=art(58.9, "flat dark ring between the edge and the plate"),
        low_band_dia=drw(
            141.8,
            "DECK",
            "a plain band below the scoops, 1.4 mm wider all round; only on the line art. On the photos nothing of it shows, so it lies down in the black gap; the outline puts it 5 mm below the panel, which is a guess",
            0.3,
        ),
        scoop_count=drw(13, "DECK+FLAT", "counted", 0),
        scoop_pitch_deg=drw(27.69, "DECK+FLAT", "360 / 13", 0.1),
        scoop_depth=photo(
            1.85,
            "FRONT+REAR+DECK",
            "at half height: radius of the cone minus radius of the deep line; 0 at the top and at the foot",
            0.5,
        ),
        scoop_depth_square_to_cone=photo(1.6, "FRONT+REAR+DECK", "the same measured square to the surface", 0.45),
        gap_to_well=photo(4.65, "FLAT+ANGLE", "black gap all round, level with the panel", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=RIM,
        base="top face; the wheel goes on down into its well",
        c="photo",
        src="ANGLE+COVER+RIGHT",
        tol=0.4,
        scoops=dict(
            count=13,
            turn="clockwise seen from above on both decks",
            lines_what="[radius, degrees clockwise from the start of the scoop seen from above, height above the panel]. deep_line = the sharp bottom of the scoop, start_side and end_side = its two sides on the cone. At every height join start_side, deep_line and end_side with straight lines. The place of each wheel carries rot_deg, the turn it had on the straight-on photo; the notch of the plate points to the rear there",
            c="drw",
            src="DECK+FLAT+FRONT+REAR",
            tol=0.4,
            **SCOOP,
        ),
    ),
    material="plastic",
    colour="#1a1712",
    finish="high gloss black",
    detail=[
        "The rim is a straight cone: 138.8 mm wide at the panel and 122.4 at the top.",
        "13 scoops are cut into it, all turned the same way on both decks, so it looks like a turbine. Each scoop is a dent with two fields that meet in one sharp line (deep_line). Seen from the side that line runs dead straight from the foot up to the top edge, over 19 degrees of the wheel, and lies 1.85 mm inside the cone at half height.",
        "Between deep_line and end_side lies a long leaf-shaped field that turns softly into the cone; between start_side and deep_line lies a three-cornered field with a clearer edge. Between two scoops a strip of the plain cone about 16 mm wide is left.",
        "On every photo one of the two fields is bright and the other dark; the sharp line often shows as a thin light line.",
        "A thin bright chamfer closes the top, then a flat dark ring 2.3 mm wide, then the plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("ANGLE", "both rims from the front left"),
        ("RIGHT", "both rims from the front right"),
        ("CLOSE", "scoops close up"),
        ("FLAT", "from above"),
        ("DECK", "plan"),
    ],
    build=[
        "Revolve the outline.",
        "Draw the three lines of profile.scoops in space, 13 times, one every 27.69 degrees.",
        "Cut each scoop: a ruled surface from start_side to deep_line and another from deep_line to end_side.",
        "Keep deep_line sharp (0.1 mm round), start_side with a small round (0.3 mm), end_side soft (about 3 mm).",
        "Gloss black, roughness about 0.12.",
        "Put the plate on top.",
    ],
    unknown=["whether the two fields of a scoop are quite flat or a little hollow", "how far the wheel goes down into its well"],
)
P.part(
    "jog_plate",
    "Jog wheel, top plate",
    "jog",
    dict(dia=art(117.7, "edge of the plate"), h=est(0.4, "thin sheet on the rim", 0.3)),
    dims=dict(
        white_ring_dia=art(116.1, "centre line of the thin white ring"),
        white_ring_w=pic(1.0, None, 0.2),
        hub_ring_outer_radius=art(26.45),
        hub_ring_inner_radius=art(23.3),
        small_ring_outer_radius=art(9.85),
        small_ring_inner_radius=art(5.7),
        notch_w=pic(2.95, "a pointed notch in the small ring, toward the rear edge; width where it leaves the inner edge", 0.15),
        notch_tip_radius=pic(8.65, None, 0.15),
    ),
    look=dict(type="jog_plate", **RINGS),
    material="plastic or thin metal sheet",
    colour="#373637",
    finish="fine circular grooves like a record, bright fan highlights; the middle is smooth black; three white printed rings",
    detail=[
        "From the edge inward: thin white ring, wide grooved field, white ring 3.2 mm wide, smooth black field, white ring 4.2 mm wide with a pointed notch toward the rear (the position mark)."
    ],
    refs=[
        ("FLAT", "left and right plate from above"),
        ("CLOSE", "grooves close up"),
        ("DECK", "plan with the rings"),
        ("ANGLE", "plate at an angle"),
    ],
    build=[
        "Flat disc.",
        "Fine concentric grooves from radius 26.5 to 57.5 (normal map, anisotropic highlight).",
        "Three white printed rings; cut the notch into the small one.",
    ],
    unknown=["pitch of the grooves: too fine for the photos"],
)

# ---- faders and meter ----------------------------------------------------------------------------------------------------
wide_cap = [[-8.95, 1.15], [8.95, 1.15], [8.95, 3.9], [8.05, 13.65], [-8.05, 13.65], [-8.95, 3.9]]
slim_cap = [[-5.05, 1.15], [5.05, 1.15], [5.05, 3.9], [2.8, 13.65], [-2.8, 13.65], [-5.05, 3.9]]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=mix(17.9),
            d=mix(10.1),
            h=up(13.65, "flat top on three photos"),
            color="#343234",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="channel_fader", cap_shape="fin"),
    dims=dict(
        base_above_panel=up(1.15, "gap under the cap"),
        top_w=pic(16.1),
        top_d=pic(5.6),
        skirt_h=up(2.75, "straight part at the bottom", 0.5),
        line_w=pic(16.1, "over the whole top and down both ends"),
        line_d=pic(0.75, "white line", 0.15),
        line_h=est(0.1, "the line stands a little proud", 0.1),
        stem_along_slot=photo(3.2, "FRONT+FLAT", "flat black lever under the cap, its long side runs with the slot", 0.3),
        stem_across_slot=front(0.85, "its thin side, seen under both channel caps", 0.2),
    ),
    profile=dict(kind="two outlines", wide=wide_cap, narrow=slim_cap, c="photo", src="ANGLE+COVER+RIGHT", tol=0.3),
    material="plastic",
    colour="#343234 top (straight-on photo), #151413 sides (three angled photos)",
    finish="satin black, one white line across the top and down both ends",
    detail=[
        "Four sloped faces rise from a short straight skirt to a narrow flat top.",
        "A thin bright edge runs round the flat top.",
    ],
    motion=dict(kind="slide", travel_mm=mix(36.9, "distance between the two long scale lines")),
    refs=[
        ("ANGLE", "both sides of three caps"),
        ("FLAT", "from above"),
        ("CLOSE", "two channel caps close up"),
        ("MIXER", "plan"),
    ],
    build=[
        "Loft from the 17.9 x 10.1 base to the 16.1 x 5.6 top, with a straight skirt 2.75 mm high.",
        "White line 0.75 mm wide over the top and down both ends.",
        "Flat black lever 3.2 x 0.85 mm down into the slot.",
        "The crossfader uses the same cap turned by 90 degrees.",
    ],
    unknown=["stem under the cap"],
)
half = [
    [8.85, 1.1],
    [8.0, 1.65],
    [7.1, 2.3],
    [5.9, 3.4],
    [4.9, 4.8],
    [4.1, 6.4],
    [3.4, 8.3],
    [2.95, 10.1],
    [2.7, 10.7],
]  # half the saddle: [depth from the middle, height above the panel]
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=art(17.6, "at the lips"),
            d=art(17.7),
            h=up(
                10.7,
                "mean of 9.85 (left) and 11.5 (right): the two caps of the photographed unit are pressed on 1.65 mm differently",
                0.9,
            ),
            color="#343234",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="pitch_fader", cap_shape="saddle"),
    dims=dict(
        lip_above_panel=up(1.1, "mean of both caps", 0.9),
        top_w=pic(15.6, "flat top"),
        top_d=pic(5.4, "flat top"),
        line_w=pic(15.6, "over the whole top and down both ends"),
        line_d=pic(0.7, "white line", 0.15),
        line_h=est(0.1, "the line stands a little proud", 0.1),
        skirt_bottom=est(-2.0, "the dark skirt goes on down into the well", 1.0),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-8.8, -2.0], [8.8, -2.0], [8.8, 1.1], [7.8, 10.7], [-7.8, 10.7], [-8.8, 1.1]],
        narrow=[[-8.85, -2.0], [8.85, -2.0]] + half + [[-a, z] for a, z in half[::-1]],
        c="photo",
        src="ANGLE+COVER+RIGHT",
        tol=0.4,
    ),
    material="plastic",
    colour="#343234",
    finish="satin black, one white line across the top and down both ends",
    detail=[
        "Saddle: a narrow flat ridge in the middle, both sides swing down in a hollow curve to thin lips.",
        "The cap nearly fills the width of its well.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=art(36.5, "distance between the two end lines of the scale")),
    refs=[
        ("CLOSE", "saddle close up from the side"),
        ("CAT2", "close up"),
        ("SPEC", "from above"),
        ("FLAT", "both caps from above"),
        ("ANGLE", "side outline"),
    ],
    build=[
        "Pull the saddle outline across the width.",
        "Taper both ends to the front outline.",
        "Round the edges about 0.5 mm.",
        "White line 0.7 mm wide over the ridge and down both ends.",
    ],
    unknown=["how deep the skirt goes"],
)
P.part(
    "meter_window",
    "Level meter window",
    "lens",
    dict(w=mix(28.47), d=mix(48.07), h=up(0.05, "flush with the panel on three photos", 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=mix(29.0, "thin dark gap 0.25 mm all round"),
        opening_d=mix(48.6, "thin dark gap 0.25 mm all round"),
        corner_r=pic(1.2, None, 0.3),
        led_w=pic(1.8, None, 0.15),
        led_h=pic(5.6, "three blocks of 1.75 mm", 0.2),
        block_h=pic(1.75, None, 0.1),
        leds_below_window_top=est(0.6, "they lie behind the window", 0.4),
        separator_w=pic(0.5, "two thin white lines", 0.1),
    ),
    light=dict(colour="not known: off on every picture, where the bars look white", count=20),
    material="clear plastic, printed black from behind (est)",
    colour="#0b0a0c",
    finish="high gloss black",
    detail=[
        "Four columns of five lights: deck 1, master left, master right, deck 2. The mask splits each light into three small blocks.",
        'Two thin white lines part the master columns from the decks. "1", "MASTER" and "2" stand at the top in letters 1.1 mm high.',
    ],
    refs=[
        ("FLAT", "from above, off"),
        ("CLOSE", "close up, off"),
        ("MIXER", "plan"),
        ("RIGHT", "at an angle, bars dark on a light reflection"),
    ],
    build=[
        "Flat gloss black slab, flush with the panel.",
        "20 bars behind it, each split into three blocks.",
        "Print the two lines and the three words on it.",
    ],
    unknown=["colours of the lights when they are on"],
)


# ---- arrow lights --------------------------------------------------------------------------------------------------------
# outline_xy: corners of the opening seen from above, counted from the middle of its box: x to the right, y toward the player
def arrow(id, name, w, d, tip, refs, colour, where, detail, off="#7a9a98"):
    P.part(
        id,
        name,
        "led",
        dict(w=pic(w, "box round the opening", 0.3), d=pic(d, "box round the opening", 0.3), h=est(0.4, "thin lens", 0.3)),
        dims=dict(
            opening_corner_r=pic(0.4, "close-ups show rounded corners", 0.2),
            lens_below_panel=up(0.8, "the lit shape moves less than the panel edge between three photos", 0.3),
        ),
        look=dict(type="led", style="triangle", outline_xy=tip, light=colour),
        light=dict(colour=colour, where=where),
        material="cloudy plastic lens",
        colour=f"{off} when off",
        finish="smooth, cloudy",
        refs=refs,
        detail=detail,
        build=[
            "Cut the outline (look.outline_xy) through the cover, corners rounded 0.4 mm.",
            "Black walls. Set the lens 0.8 mm below the panel, it fills the opening.",
            "Emission when lit.",
        ],
    )


arrow(
    "align_led_left",
    "BEAT ALIGN arrow, left",
    7.8,
    7.3,
    [[-3.9, -3.65], [3.15, -0.9], [3.9, 3.65]],
    [
        ("FLAT", "lit on the left deck, off on the right"),
        ("SPEC", "both arrows lit"),
        ("CLOSE", "lit, close up"),
        ("DECK", "plan"),
    ],
    "#f07d72",
    "the whole triangle, red",
    ['A long thin triangle that points up and out along the jog: "turn this way".'],
    "#6d7f90",
)
arrow(
    "align_led_right",
    "BEAT ALIGN arrow, right",
    7.8,
    7.3,
    [[3.9, -3.65], [-3.15, -0.9], [-3.9, 3.65]],
    [
        ("FLAT", "off on the left deck, lit on the right"),
        ("SPEC", "both arrows lit"),
        ("CLOSE", "off, close up"),
        ("DECK", "plan"),
    ],
    "#f07d72",
    "the whole triangle, red",
    ["The left arrow mirrored."],
    "#6d7f90",
)
arrow(
    "tempo_led_minus",
    "Tempo arrow above the green light",
    2.2,
    4.65,
    [[-0.85, -2.325], [-1.1, 0.925], [1.1, 2.325]],
    [("FLAT", "off on the left deck, lit on the right"), ("CLOSE", "lit, close up"), ("SPEC", "lit"), ("DECK", "plan")],
    "#f07d72",
    "the whole triangle, red",
    ["Slim triangle that points to the minus end of the tempo fader."],
)
arrow(
    "tempo_led_plus",
    "Tempo arrow below the green light",
    2.2,
    4.65,
    [[-0.85, 2.325], [-1.1, -0.925], [1.1, -2.325]],
    [("FLAT", "lit on the left deck, off on the right"), ("CLOSE", "off, close up"), ("SPEC", "lit"), ("DECK", "plan")],
    "#f07d72",
    "the whole triangle, red",
    ["The upper arrow mirrored; it points to the plus end."],
)
P.part(
    "tempo_led_zero",
    "Green light at the middle of the tempo fader",
    "led",
    dict(w=pic(3.2, None, 0.2), d=pic(1.4, None, 0.2), h=est(0.4, "thin lens", 0.3)),
    dims=dict(
        opening_w=pic(3.2, None, 0.2),
        opening_d=pic(1.4, None, 0.2),
        opening_corner_r=pic(0.5, None, 0.2),
        lens_below_panel=up(0.8, "as the arrows beside it", 0.3),
    ),
    look=dict(type="led", style="bar", light=LIT_GREEN),
    light=dict(colour=LIT_GREEN, where="the whole bar"),
    material="cloudy plastic lens",
    colour="#8a6a72 when off",
    finish="smooth, cloudy",
    refs=[
        ("FLAT", "lit on both decks"),
        ("SPEC", "lit"),
        ("CLOSE", "off, close up"),
        ("M10", "green light for the original tempo"),
    ],
    build=["Small rounded bar 0.8 mm below the panel in a sharp-edged hole.", "Green emission when the tempo is at zero."],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------
# Shapes (profile.solids) in the piece's own axes: x right and y down as you look at that wall, z out of the wall, 0 = the wall.
# Everything across the wall is read off the level photos; every depth behind the wall is an estimate.
ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]
arc = lambda cx, cy, r, a0, a1, n=8: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]  # degrees from the right, clockwise
WALL = dict(kind="solids", base="the wall; negative heights lie behind it", c="photo", src="REAR", tol=0.25)
RCA_REFS = [
    ("REAR", "both sockets straight on"),
    ("DUSTR", "second photo"),
    ("FLAT", "how far they stick out"),
    ("B_REAR", "close up"),
    ("M9", "number 15"),
]
for id, name, colour in (("rca_white", "RCA socket, white, left", "#f2f4f2"), ("rca_red", "RCA socket, red, right", "#de3f3e")):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=rear(8.3, "metal barrel, circle fitted", 0.15),
            protrude=photo(6.0, "FLAT+REAR", "the barrels stick out behind the rear edge on the straight-on photo", 0.4),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            insert_dia=rear(5.9, "coloured ring", 0.2),
            pin_hole_dia=rear(3.4, None, 0.2),
            pitch=rear(15.03, "distance between the two", 0.15),
        ),
        profile=dict(
            **WALL,
            solids=[
                dict(
                    rz=[[3.0, -2], [4.15, -2], [4.15, 5.7], [3.85, 6.0], [3.25, 6.0], [3.0, 5.75], [3.0, -2]],
                    colour="#d5d8da",
                    metal=True,
                ),
                dict(rz=ring(1.7, 2.95, -2, 5.6), colour=colour),
                dict(cyl=[3.4, 0.5], at=[0, 0, -2], colour="#0b0101"),
            ],
        ),
        material="nickel barrel, plastic insert",
        colour="#d5d8da barrel, insert " + colour,
        finish="bright nickel, glossy insert",
        standard="rca_jack_pcb_single_kycon_klpx",
        refs=RCA_REFS,
        detail=[
            "The two sockets stand side by side with one screw between them. A dark line parts the barrel from the coloured insert."
        ],
        build=[
            "Bright barrel 8.3 mm wide, 6 mm out of the panel, edge rounded 0.3 mm.",
            "Coloured plastic ring 5.9 mm wide inside, dark pin hole 3.4 mm in the middle.",
        ],
    )
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=rear(4.45, "head, circle fitted", 0.15), h=photo(1.5, "FLAT+REAR", "seen from above between the barrels", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=rear(2.6, "cross recess, turned about 25 degrees on the photo", 0.3)),
    profile=dict(
        **WALL,
        solids=[
            dict(rz=[[0, 0], [2.22, 0], [2.22, 0.5], [1.95, 1.0], [1.2, 1.4], [0, 1.5]]),
            dict(box=[2.6, 0.55, 2], at=[0, 0, 0.7], turn=25, cut=True),
            dict(box=[0.55, 2.6, 2], at=[0, 0, 0.7], turn=25, cut=True),
        ],
    ),
    material="steel",
    colour="#2a2b2f",
    finish="black, slightly glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("REAR", "black cross-head screw"), ("DUSTR", "the same on a second photo"), ("B_REAR", "close up")],
    build=["Pan head with a cross recess."],
    unknown=["thread and length"],
)
usb_edge = lambda x, y0, y1, u, v: [
    [-x, y0 + v],
    [-x + u, y0],
    [x - u, y0],
    [x, y0 + v],
    [x, y1],
    [-x, y1],
]  # rectangle with its two upper corners cut
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(9.4, "outside of the shell"),
        hgt=rear(8.8, "outside of the shell"),
        recess=est(1.0, "the shell sits just behind the sunk field", 0.7),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inside_w=rear(8.7, "dark opening"),
        opening_inside_h=rear(7.9, "dark opening"),
        corner_cut_x=rear(1.8, "upper corners", 0.2),
        corner_cut_y=rear(1.6, "upper corners", 0.2),
        tongue_w=rear(5.6),
        tongue_h=rear(3.1),
        contact_w=rear(0.9, "four gold contacts, two above and two below the tongue", 0.2),
        contact_pitch=rear(2.4, None, 0.2),
        field_w=rear(16.2, "sunk rectangle round it, at the panel"),
        field_h=rear(14.4, "sunk rectangle round it, at the panel"),
        field_corner_r=rear(0.8, None, 0.3),
        field_floor_w=rear(15.6, "its floor; the sides are rounded", 0.3),
        field_floor_h=rear(13.4, "its floor", 0.3),
        field_depth=est(1.0, "its lower and side edge catch the light", 0.5),
    ),
    profile=dict(
        **WALL,
        solids=[
            dict(
                xy=usb_edge(4.7, -4.4, 4.4, 1.8, 1.6),
                holes=[usb_edge(4.35, -4.05, 4.05, 1.7, 1.5)],
                h=8,
                at=[0, 0, -9],
                colour="#a9abae",
                metal=True,
            ),
            dict(xy=usb_edge(4.6, -4.3, 4.3, 1.8, 1.6), h=0.5, at=[0, 0, -9.4], colour="#050506"),
            dict(box=[5.6, 3.1, 6.5], r=0.3, at=[0, 0, -9], colour="#17181c"),
        ]
        + [dict(box=[0.9, 0.3, 5.5], at=[x, y, -9], colour="#b58a3a", metal=True) for x in (-1.2, 1.2) for y in (-1.7, 1.7)],
    ),
    material="steel shell, black tongue, gold contacts",
    colour="#17181c",
    finish="dark inside, thin bright shell edge",
    standard="usb_b_receptacle",
    refs=[("REAR", "socket in its sunk field"), ("DUSTR", "second photo"), ("M9", "number 16"), ("CAT3", "from behind")],
    detail=[
        "The two upper corners of the shell are cut off, as usual for type B; the cut edges shine.",
        "It lies in a sunk rectangle 16.2 x 14.4 mm.",
    ],
    build=["Sink the rectangle into the panel.", "Put the shared USB-B socket in it, cut corners up."],
)
a0, r0 = math.degrees(math.asin(1.9 / 3.87)), 3.87  # insert of the round socket: a disc with three notches
DIN = (
    arc(-0.03, 0.1, r0, -77.6, a0)
    + [[2.6, 2.0]]
    + arc(-0.03, 0.1, r0, 47.2, 129.7)
    + [[-2.5, 2.0]]
    + arc(-0.03, 0.1, r0, 180 - a0, 259.3)
    + [[-0.75, -2.95], [0.8, -2.95]]
)
PINS = [[-1.95, -1.45], [1.97, -1.45], [-2.45, 0.45], [2.45, 0.45], [-1.0, 2.35], [0.95, 2.35]]
P.part(
    "addon_din",
    "Extension socket (6-pin mini-DIN shape)",
    "socket",
    dict(dia=rear(10.1, "metal ring, outside", 0.15), recess=est(1.0, "it lies at the bottom of a round dish", 0.7)),
    look=dict(type="socket", style="din"),
    dims=dict(
        ring_inner_dia=rear(9.2, "metal ring, inside", 0.2),
        ring_gap_w=rear(3.9, "the ring is open at the top", 0.3),
        insert_dia=rear(7.75, "black insert", 0.2),
        dish_dia=rear(14.2, "round dish in the panel", 0.2),
        pin_count=photo(6, "REAR", "counted", 0),
        pin_hole_dia=rear(0.8, None, 0.2),
        pin_places=PINS,
        key_w=rear(1.2, "square-cut key hole above the middle", 0.15),
        key_h=rear(2.1, None, 0.15),
        notch_count=photo(3, "REAR", "notches of the black insert: top, lower left and lower right", 0),
        top_notch_w=rear(1.55, None, 0.15),
    ),
    profile=dict(
        **WALL,
        solids=[
            dict(rz=ring(4.6, 5.05, -6, -1.0), colour="#d8d6cf", metal=True),
            dict(box=[3.9, 1.6, 8], at=[0.1, -4.7, -7], cut=True),
            dict(
                xy=DIN,
                holes=[arc(x, y, 0.4, 0, 330, 11) for x, y in PINS] + [[[-0.6, -1.95], [0.6, -1.95], [0.6, 0.15], [-0.6, 0.15]]],
                h=4.6,
                at=[0, 0, -6],
                colour="#26272c",
            ),
            dict(cyl=[9.9, 0.4], at=[0, 0, -6.4], colour="#050506"),
        ],
    ),
    material="steel ring, black insert",
    colour="#26272c",
    finish="dark satin insert, thin bright ring",
    refs=[("REAR", "straight on with six pin holes"), ("DUSTR", "second photo"), ("B_DIN", "close up"), ("M9", "number 18")],
    detail=[
        "Six pin holes in three pairs and one upright key hole near the top, like a 6-pin mini-DIN. pin_places: x right, y down from the middle, as seen from behind.",
        "The maker calls it a reserved port for its own accessories.",
    ],
    build=[
        "Dish the panel 14.2 mm wide.",
        "Metal ring 10.1 mm wide, open at the top, with a black insert: three notches, six pin holes, one key hole.",
    ],
    unknown=["depth of the dish"],
)
P.part(
    "lock_blank",
    "Grey plug beside the socket panel",
    "other",
    dict(w=rear(17.0, "head and tail together"), hgt=rear(5.5, "head"), h=est(0.5, "it throws a soft narrow shadow below", 0.3)),
    dims=dict(
        head_w=rear(8.9),
        head_h=rear(5.5),
        head_corner_r=rear(2.0, None, 0.3),
        tail_w=rear(8.1),
        tail_h=rear(2.55),
        tail_end_r=rear(1.2, None, 0.3),
    ),
    look=dict(type="label", style="blank"),
    profile=dict(
        **WALL,
        solids=[
            dict(
                xy=arc(-6.5, 0.75, 2, 90, 180)
                + arc(-6.5, -0.75, 2, 180, 270)
                + arc(-1.6, -0.75, 2, 270, 345)
                + [[0.4, -1.27]]
                + arc(7.3, -0.07, 1.2, 270, 450)
                + [[0.4, 1.27]]
                + arc(-1.6, 0.75, 2, 15, 90),
                h=0.5,
            )
        ],
    ),
    material="rubber or plastic (est)",
    colour="#4a4e57",
    finish="smooth matt grey, lighter than the wall, with a bright edge",
    refs=[
        ("REAR", "grey keyhole shape left of the socket panel, seen from above the right one"),
        ("DUSTR", "the same on a second photo"),
    ],
    detail=[
        "A keyhole shape lying on its side: a rounded head toward the higher x and a thin tail toward the lower x. It stands a little proud of the wall and no opening shows.",
        "It looks like a rubber plug with a pull tab over a security-lock slot; no manual names it.",
    ],
    build=["Flat plug 0.5 mm proud of the rear wall, head and tail as in dims."],
    unknown=["what lies behind it", "true height"],
)
P.part(
    "phones_jack",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=front(7.0, "bush", 0.3), recess=est(3.0, "the bush lies at the bottom of a deep dish", 1.5)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(
        dish_dia=front(13.5, "round dish in the panel", 0.2),
        dish_floor_dia=front(12.5, "black floor", 0.2),
        ring_dia=front(5.0, "bright ring", 0.2),
        hole_dia=front(3.8, None, 0.2),
    ),
    profile=dict(
        kind="solids",
        base="the front wall; negative heights lie behind it",
        c="photo",
        src="FRONT",
        tol=0.25,
        solids=[
            dict(rz=ring(2.5, 3.5, -5, -3.0)),
            dict(rz=ring(1.9, 2.5, -5, -2.7), colour="#b9c4cc", metal=True),
            dict(cyl=[3.8, 0.4], at=[0, 0, -5], colour="#030303"),
        ],
    ),
    material="black plastic bush, metal ring",
    colour="#0c0c0f",
    finish="black, thin bright ring",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("FRONT", "socket in its dish and the printed frame"),
        ("RIGHT", "the deep dish at an angle"),
        ("B_JACK", "close up"),
        ("M9", "number 17"),
    ],
    detail=[
        "The socket lies at the bottom of a round dish 13.5 mm wide with a rounded edge that catches the light, brightest below. The floor of the dish is black."
    ],
    build=[
        "Dish the front panel 13.5 mm wide, floor 12.5 mm.",
        "Black bush 7 mm wide with a thin bright ring and a 3.8 mm hole; two contacts can just be seen inside at the right.",
    ],
    unknown=["depth of the dish"],
)

# ==== places ==============================================================================================================
P.place("bottom_case", "body", float(W) / 2, float(D) / 2, 0)
P.place(
    "top_cover",
    "cover",
    float(W) / 2,
    float(D) / 2,
    H - 2.0,
    note="the flat face runs from x 2.47 to 474.6 and y 2.45 to 279.7, so its true middle is y 141.07",
)
P.place(
    "rear_panel",
    "rear.panel",
    rear(238.48),
    pic(0.61, "inner face at half height; its outer face lies in the plane of the wall", 0.3),
    rear(15.76, None, 0.3),
    face="rear",
    axis=(0, -27.5, 1.64),
    note="x, y, z is the middle of its inner face. It leans with the wall (3.4 degrees), and its outer face stands 0.05 mm proud, so that the two do not lie in one plane",
)
for side, x in (("left", 8.8), ("right", 468.8)):
    P.place("foot", f"foot_{side}_rear", level(x, None, 0.8), photo(13.2, "REAR+LEFT", None, 1), 0, parent="body")
    P.place("foot", f"foot_{side}_front", level(x, None, 0.8), photo(270.0, "FRONT+LEFT", None, 1), 0, parent="body")
P.place(
    "foot",
    "foot_middle_rear",
    drw(231.7, "OUTLINE", "small line drawing", 2),
    est(13.2, "in line with the corner feet", 3),
    0,
    parent="body",
    note="only on the line drawing of the manual; the level studio photos do not show it",
)
P.place(
    "foot",
    "foot_middle_front",
    drw(239.4, "OUTLINE", "small line drawing", 2),
    est(270.0, "in line with the corner feet", 3),
    0,
    parent="body",
    note="only on the line drawing of the manual; the level studio photos do not show it",
)

# ---- decks ---------------------------------------------------------------------------------------------------------------
PADX, JOG = (50.26, 76.22, 102.18, 128.10), (90.65, 110.32)
for n, dx in ((1, 0.0), (2, DX)):
    s = f"deck{n}"
    at = lambda x, y, how=None, tol=0.2: (art(x + dx, how, tol), art(y, how, tol))
    ref = lambda i: dict(manual_ref=str(i))
    P.put(
        "key_on",
        f"{s}.fx_on",
        at(44.87, 18.7),
        s,
        "Effect on / off, with SHIFT: choose the effect",
        cap_text="ON",
        cap_text_mm=[5.1, 2.6],
        sublabel="SELECT",
        photo_state="lit",
    )
    P.put("knob", f"{s}.fx", at(72.69, 18.77), s, "Effect amount", label="FX")
    P.put("knob", f"{s}.dry_wet", at(108.62, 18.77), s, "Dry / wet", label="DRY/WET")
    P.put("jog_rim", f"{s}.jog", at(*JOG), s, "Jog wheel, with SHIFT: search", rot_deg=(7.6, 14.1)[n - 1], **ref(14))
    P.place("jog_plate", f"{s}.jog_plate", JOG[0] + dx, JOG[1], H + 14.9 - 0.3, parent=f"{s}.jog")
    P.put(
        "key_vinyl",
        f"{s}.vinyl",
        at(28.4, 177.5, None, 0.4),
        s,
        "Vinyl (scratch) mode",
        cap_text="VINYL",
        cap_text_mm=[5.9, 2.2],
        photo_state="lit",
        **ref(4),
    )
    P.put(
        "key_slip",
        f"{s}.slip",
        at(153.1, 177.6),
        s,
        "Slip mode",
        cap_text="SLIP",
        cap_text_mm=[5.8, 2.5],
        photo_state="lit on deck 1",
    )
    P.put(
        "key_slip",
        f"{s}.quantize",
        at(165.0, 164.2),
        s,
        "Quantize",
        cap_text="Q",
        cap_text_mm=[2.0, 2.7],
        photo_state="lit on deck 2 in the angled photos",
    )
    P.put(
        "key_loop",
        f"{s}.loop_in",
        at(20.3, 190.1),
        s,
        "Loop in, held: loop of 4 beats",
        cap_text="IN",
        cap_text_mm=[2.6, 2.4],
        label="4BEAT",
        group_label="LOOP",
        photo_state="off",
        **ref(3),
    )
    P.put(
        "key_loop",
        f"{s}.loop_out",
        at(36.2, 190.1),
        s,
        "Loop out",
        cap_text="OUT",
        cap_text_mm=[5.5, 2.6],
        group_label="LOOP",
        photo_state="lit",
        **ref(3),
    )
    P.put(
        "key_shift",
        f"{s}.shift",
        at(24.3, 211.4),
        s,
        "Shift",
        cap_text="SHIFT",
        cap_text_mm=[9.5, 2.45],
        cap_text_color="#2a2829",
        **ref(1),
    )
    P.put(
        "key_sync",
        f"{s}.sync",
        at(24.28, 225.3),
        s,
        "Sync, with SHIFT: this deck leads the tempo",
        cap_text="SYNC",
        cap_text_mm=[7.4, 2.7],
        sublabel="MASTER",
        photo_state="off",
        **ref(1),
    )
    P.put(
        "key_cue",
        f"{s}.cue",
        at(24.28, 242.0),
        s,
        "Cue, with SHIFT: back to the start",
        cap_text="CUE",
        cap_text_mm=[5.6, 2.7],
        cap_text_color="#ffb24a",
        sublabel="|◄",
        photo_state="lit",
        **ref(1),
    )
    P.put(
        "key_play",
        f"{s}.play",
        at(24.28, 259.75, "mean of both decks on the photo; the drawing has 260.1", 0.4),
        s,
        "Play / pause",
        cap_icon="play_pause",
        cap_text_mm=[8.6, 3.5],
        photo_state="lit",
        **ref(1),
    )
    for i, (a, b, w, h) in enumerate(
        (
            ("HOT CUE", "TONEPLAY", 12, 2.7),
            ("ROLL", "FX", 7.1, 2.55),
            ("SLICER", "SLICERLOOP", 9.6, 2.55),
            ("SAMPLER", "BEATJUMP", 13, 2.55),
        )
    ):
        P.put(
            "key_mode",
            f'{s}.mode_{a.lower().replace(" ", "_")}',
            at(PADX[i], 211.4),
            s,
            f"{a.title()} mode, held: {b.lower()}",
            cap_text=a,
            cap_text_mm=[w, h],
            sublabel=b,
            photo_state="off" if i else "lit",
            **ref(2),
        )
    for i, (tw, tx) in enumerate(
        ((1.8, -5.6), (2.75, -5.4), (2.85, -5.1), (3.15, -5.6), (2.8, -5.0), (2.9, -5.4), (2.8, -5.15), (2.9, -5.75))
    ):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            at(PADX[i % 4], (230.31, 256.28)[i // 4]),
            s,
            f"Pad {i + 1}",
            cap_text=str(i + 1),
            cap_text_mm=[tw, 4.6],
            cap_text_at=[tx, -4.4],
            photo_state="lit" if i + 1 in ((1, 4, 5, 6), (2, 3, 5, 6))[n - 1] else "off",
            **ref(2),
        )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at(154.57, 240.2),
        s,
        "Tempo",
        label="TEMPO",
        slot=dict(x=art(154.55 + dx), y0=art(219.0), y1=art(261.3), w=art(3.27), z=-3.0),
        scale=dict(
            x0=146.3 + dx, x1=162.6 + dx, y0=221.9, y1=258.4, ticks=11, major_every=10, line_mm=0.25, major_line_mm=0.45, z=-3.0
        ),
        well=dict(rect=[144.47 + dx, 208.25, 164.67 + dx, 272.15], depth=3.0),
        **ref(5),
    )
    lens = dict(z_base=H - 0.8 - 0.4)
    P.put(
        "tempo_led_minus",
        f"{s}.tempo_led_minus",
        (pic(168.5 + dx), pic(235.45)),
        s,
        "Tempo guide, arrow to minus",
        photo_state="off" if n == 1 else "lit",
        **lens,
    )
    P.put("tempo_led_zero", f"{s}.tempo_led_zero", (pic(168.75 + dx), pic(240.1)), s, "Tempo at zero", photo_state="lit", **lens)
    P.put(
        "tempo_led_plus",
        f"{s}.tempo_led_plus",
        (pic(168.5 + dx), pic(244.75)),
        s,
        "Tempo guide, arrow to plus",
        photo_state="lit" if n == 1 else "off",
        **lens,
    )
    P.put(
        "align_led_left",
        f"{s}.align_led_left",
        (pic(71.85 + dx), pic(191.5)),
        s,
        "Beat align guide, turn forward",
        photo_state="lit" if n == 1 else "off",
        **lens,
    )
    P.put(
        "align_led_right",
        f"{s}.align_led_right",
        (pic(109.45 + dx), pic(191.5)),
        s,
        "Beat align guide, turn back",
        photo_state="off" if n == 1 else "lit",
        **lens,
    )

# ---- mixer ---------------------------------------------------------------------------------------------------------------
COL, ROW = (198.57, 238.51, 278.44), (29.71, 59.17, 88.63, 118.07, 147.5)
M = lambda x, y, how=None, tol=0.2: (mix(x, how, tol), mix(y, how, tol))
for c, x in ((1, COL[0]), (2, COL[2])):
    P.put(
        "key_load",
        f"mixer.load_{c}",
        M(x, 11.8),
        "mixer",
        f"Load on deck {c}",
        cap_text="LOAD",
        cap_text_mm=[11.1, 3.1],
        cap_text_color=WHITE,
        manual_ref="6",
    )
    P.put("knob_gain", f"mixer.gain_{c}", M(x, ROW[0]), "mixer", f"Gain, deck {c}", label="GAIN", manual_ref="7")
    for t, y in zip(("high", "mid", "low"), ROW[1:4]):
        P.put("knob", f"mixer.{t}_{c}", M(x, y), "mixer", f"{t.title()}, deck {c}", label=t.upper(), manual_ref="8")
    P.put("knob_filter", f"mixer.filter_{c}", M(x, ROW[4]), "mixer", f"Filter, deck {c}", label="FILTER", manual_ref="9")
    P.put(
        "key_phones",
        f"mixer.cue_{c}",
        M(x, 169.1),
        "mixer",
        f"Headphone cue, deck {c}",
        cap_icon="headphones",
        cap_text_mm=[3.7, 4.0],
        cap_text_color="#ffb24a",
        photo_state="lit",
        manual_ref="10",
    )
    fx = (198.3, 278.2)[c - 1]
    e = (185.0, 265.1)[c - 1]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (mix(fx), mix(211.55, "middle of the travel, where the caps stand on the three angled photos")),
        "mixer",
        f"Volume, deck {c}",
        slot=dict(x=mix(fx), y0=mix(190.4), y1=mix(232.9), w=mix(3.2)),
        scale=dict(x0=e, x1=e + 26.45, y0=193.1, y1=230.0, ticks=2, major_every=1, major_line_mm=0.45),
        manual_ref="11",
    )
P.put(
    "browse_ring",
    "mixer.energy_ring",
    M(COL[1], ROW[0]),
    "mixer",
    "Energy level of the suggested tracks",
    z_base=H - 0.8,
    photo_state="lit blue",
    manual_ref="6",
)
P.put("browse_knob", "mixer.browser", M(COL[1], ROW[0]), "mixer", "Browser, press to choose", label="BROWSER", manual_ref="6")
P.put(
    "key_assistant",
    "mixer.assistant",
    M(238.51, 55.56),
    "mixer",
    "Assistant: suggested tracks",
    cap_icon="list",
    cap_text_mm=[5.3, 5.8],
    photo_state="lit",
    manual_ref="6",
)
P.put("knob_level", "mixer.master", M(COL[1], ROW[3]), "mixer", "Master volume", label="MASTER", manual_ref="13")
P.put("knob_level", "mixer.headphones", M(COL[1], ROW[4]), "mixer", "Headphone volume", label="HEADPHONES", manual_ref="13")
P.put(
    "key_master",
    "mixer.cue_master",
    M(COL[1], 169.1),
    "mixer",
    "Headphone cue, master",
    cap_text="MASTER",
    cap_text_mm=[12.6, 2.4],
    photo_state="off",
    manual_ref="10",
)
P.put(
    "key_guide",
    "mixer.beatmatch_guide",
    M(238.45, 183.1),
    "mixer",
    "Beatmatch guide lights on / off",
    cap_icon="beatmatch: two rings and a hand",
    cap_text_mm=[6.5, 3.85],
    label="BEATMATCH GUIDE",
    photo_state="lit",
)
P.put(
    "meter_window",
    "mixer.meter",
    M(238.15, 217.24),
    "mixer",
    "Levels: deck 1, master left and right, deck 2",
    leds=dict(
        count=5,
        pitch=9.0,
        y0=199.3,
        columns=[228.0, 235.55, 240.6, 247.95],
        w=1.8,
        d=5.6,
        colors=["#e9e7e2"],
        shape="bar of three blocks 1.75 high",
    ),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    M(238.4, 256.4),
    "mixer",
    "Crossfader",
    cap=dict(
        w=mix(10.1),
        d=mix(17.9),
        h=up(13.6, "flat top on three photos"),
        color="#343234",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=mix(256.43), x0=mix(217.0), x1=mix(259.2), w=mix(2.95)),
    manual_ref="12",
)

# ---- rear and front wall (z from the desk) ---------------------------------------------------------------------------------
P.put(
    "addon_din",
    "rear.addon",
    (rear(306.25, None, 0.15), rear_z(20.95)),
    "rear",
    "Extension port, reserved",
    face="rear",
    label="ADD-ON",
    manual_ref="18",
)
P.put(
    "rca_red",
    "rear.master_r",
    (rear(255.95, None, 0.15), rear_z(20.6)),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    group_label="MASTER",
    style="rca_red",
    manual_ref="15",
)
P.put(
    "rca_white",
    "rear.master_l",
    (rear(240.92, None, 0.15), rear_z(20.6)),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    group_label="MASTER",
    style="rca_white",
    manual_ref="15",
)
P.put("usb_b", "rear.usb", (rear(220.45), rear_z(20.1)), "rear", "USB", face="rear", label="USB", manual_ref="16")
P.put("lock_blank", "rear.lock_blank", (rear(134.6), rear_z(18.1)), "rear", "Grey plug", face="rear")
P.place("rca_screw", "rear.rca_screw", rear(248.5), 0, rear_z(21.1), face="rear")
P.put("phones_jack", "front.headphones", (front(278.1), front_z(20.55)), "front", "Headphones", face="front", manual_ref="17")

# ==== printing ============================================================================================================
box = lambda pts: [
    round(min(p[0] for p in pts), 2),
    round(min(p[1] for p in pts), 2),
    round(max(p[0] for p in pts), 2),
    round(max(p[1] for p in pts), 2),
]


def say(t, x0, y0, x1, y1, src="FLAT", color=WHITE, **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=color, **k)


lifted = lambda x0, z0, x1, z1, lift=rz: [x0, lift(z0), x1, lift(z1)]  # a box on a wall, with the heights lifted as above


def line(pts, mm=0.45, color=WHITE, src="FLAT", **k):
    P.print(
        "printed_lines",
        box(pts),
        src,
        points=[[round(float(a), 2), round(float(b), 2)] for a, b in pts],
        line_mm=mm,
        color=color,
        **k,
    )


def spot(x, y, dia, color=WHITE, **k):
    P.print(
        "printed_dots",
        [x - dia / 2, y - dia / 2, x + dia / 2, y + dia / 2],
        "FLAT",
        points=[[round(x, 2), round(y, 2)]],
        dot_mm=dia,
        color=color,
        **k,
    )


def ring(cx, cy, arcs, color=WHITE, r_inner=None, r_outer=None, **k):  # angles from the rear edge, clockwise seen from above
    far = r_outer or r_inner + max(max(a["w0"], a["w1"]) for a in arcs)
    turn = lambda a: (cx + far * math.sin(math.radians(a)), cy - far * math.cos(math.radians(a)))
    P.print(
        "printed_arc",
        box([turn(q["a0"] + (q["a1"] - q["a0"]) * i / 24) for q in arcs for i in range(25)]),
        "FLAT",
        centre=[round(cx, 2), round(cy, 2)],
        arcs=arcs,
        color=color,
        **({"r_inner": r_inner} if r_inner else {"r_outer": r_outer}),
        **k,
    )


def arc(cx, cy, r, w, *spans, **k):
    ring(
        cx, cy, [dict(a0=a, a1=b, w0=w, w1=w) for a, b in spans], r_outer=round(r + w / 2, 2), **k
    )  # r is the middle of the line


def curved(
    word, cx, cy, tops, places, hgt, color=WHITE
):  # one entry for each letter: (letter, angle, radius of its middle, width); tops: 'in' or 'out'
    for c, a, r, w in places:
        h = 1.9 if c == "+" else hgt
        u, v = math.sin(math.radians(a)), math.cos(math.radians(a))
        x, y = cx + r * u, cy - r * v
        if c == "-":
            line([(x - w / 2 * v, y - w / 2 * u), (x + w / 2 * v, y + w / 2 * u)], 0.55, color, note=f"dash of the word {word}")
        else:
            P.print(
                "printed_text",
                [x - w / 2, y - h / 2, x + w / 2, y + h / 2],
                "FLAT",
                text=c,
                size_mm=hgt,
                color=color,
                rot_deg=round(a if tops == "out" else a - 180, 1),
                word=word,
            )


DOT = 0.7056  # pitch of the dot fields, 2 pt; fitted on the photo: 0.705


def field(x, y, cols, rows, src="FLAT", **k):
    P.print(
        "printed_pattern",
        [round(x - DOT / 2, 3), round(y - DOT / 2, 3), round(x + (cols - 0.5) * DOT, 3), round(y + (rows - 0.5) * DOT, 3)],
        src,
        step_mm=DOT,
        dot_mm=0.25,
        first_dot=[round(x, 2), y],
        columns=cols,
        rows=rows,
        shape="small dots in straight rows and columns",
        color=WHITE,
        **k,
    )  # x, y: middle of the first dot


def tag(t, x0, y0, x1, y1, w, h, **k):
    P.print(
        "printed_box",
        [round(x0, 2), y0, round(x1, 2), y1],
        "FLAT",
        text=t,
        text_mm=[w, h],
        text_color="#2a2829",
        color=WHITE,
        note="white field with thin dark letters: second use of the key above it with SHIFT",
        **k,
    )


def knob_scale(x, y):  # a thin ring with nine ticks; a dot ends the first, the middle and the last one
    arc(x, y, 10.2, 0.45, (-140, 140))
    P.print(
        "printed_dots",
        [x - 13.05, y - 13.05, x + 13.05, y + 13.05],
        "FLAT",
        centre=[round(x, 2), round(y, 2)],
        r_mm=12.4,
        dot_mm=1.3,
        angles_deg=[-140, 0, 140],
        end_dashes=dict(angles_deg=[-140 + 35 * i for i in range(9)], r0=10.2, r1=11.95, w=0.5),
        color=WHITE,
        note="angles from the rear edge, clockwise seen from above",
    )


def held(word, dash, x0, y0, x1, y1, dx):  # a bold dash, then the word: what the key does while it is held
    P.print(
        "printed_fill",
        [round(dash[0] + dx, 2), dash[1], round(dash[2] + dx, 2), dash[3]],
        "FLAT",
        color=WHITE,
        corner_r=0.05,
        note=f"dash in front of {word}: second use, key held",
    )
    say(word, round(x0 + dx, 2), y0, round(x1 + dx, 2), y1)


def both(word, id, dx):  # a word that stands on both decks: mean of the two readings
    a, b = WORDS[id + "_l"], WORDS[id + "_r"]
    x0, x1 = [(float(p) + float(q) - DX) / 2 for p, q in ((a.x0, b.x0), (a.x1, b.x1))]
    y0, y1 = [(float(p) + float(q)) / 2 for p, q in ((a.y0, b.y0), (a.y1, b.y1))]
    say(word, round(x0 + dx, 2), round(y0, 2), round(x1 + dx, 2), round(y1, 2))


# ---- both decks ----------------------------------------------------------------------------------------------------------
for n, dx in ((1, 0.0), (2, DX)):
    go = lambda *pts: [(x + dx, y) for x, y in pts]
    for x in (72.69, 108.62):
        knob_scale(x + dx, 18.77)
    say("FX", 70.5 + dx, 29.9, 75.2 + dx, 32.8)
    say("DRY/WET", 99.9 + dx, 29.95, 117.7 + dx, 32.95)
    line(
        go((34.2, 20.4), (34.2, 14.2), (35.0, 13.4), (55.3, 13.4), (56.1, 14.2), (56.1, 18.6), (59.3, 18.6)),
        0.5,
        note="frame over the ON key, joined to the arc round the FX knob; corners rounded 0.8",
    )
    arc(73.6 + dx, 18.75, 14.24, 0.5, (-90, 61))
    line(go((86.0, 11.75), (96.9, 11.75)), 0.5)
    arc(109.5 + dx, 19.1, 14.4, 0.5, (-60, 136))
    line(go((119.6, 29.25), (120.6, 30.65)), 0.5)
    line(go((95.9, 10.85), (96.7, 6.75), (97.6, 8.55), (95.9, 10.85)), 0.6, fill=True, note="small filled triangle")
    tag("SELECT", 35.8 + dx, 23.1, 54.3 + dx, 25.7, 9.3, 1.5)
    jx, jy = JOG[0] + dx, JOG[1]
    fan = lambda r, a0, a1, n: [
        (
            jx + 0.1 + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)),
            jy - 0.25 - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
        )
        for i in range(n + 1)
    ]
    edge = fan(78.5, -53.7, -26.35, 16) + fan(83.0, -31.2, -49.3, 10)
    line(
        edge + edge[:1],
        0.1,
        fill=True,
        note="white field between two arcs round the jog (r 78.5 and 83.0), both ends cut along straight lines: second use of the jog with SHIFT",
    )
    curved(
        "- SEARCH +",
        jx,
        jy,
        "out",
        [
            ("-", -48.25, 80.45, 1.1),
            ("S", -45.35, 80.87, 2.1),
            ("E", -43.5, 80.9, 2.0),
            ("A", -41.55, 80.9, 2.5),
            ("R", -39.55, 80.95, 2.25),
            ("C", -37.55, 80.95, 2.25),
            ("H", -35.55, 81.0, 2.15),
            ("+", -32.15, 81.0, 1.85),
        ],
        2.8,
        color="#2a2829",
    )
    arc(
        jx + 0.1,
        jy - 0.25,
        76.3,
        0.6,
        (-54.0, -26.1),
        arrow_heads="both ends, 1.7 mm long, 1.7 mm wide",
        note="thin double arrow under the field",
    )
    arc(jx - 0.05, jy + 0.2, 77.5, 0.5, (-162.4, -150.9), arrow_heads="upper left end, 1.5 mm long")
    arc(jx - 0.05, jy, 77.5, 0.5, (150.8, 162.1), arrow_heads="upper right end, 1.5 mm long")
    say("FWD +", 55.05 + dx, 183.65, 66.05 + dx, 186.55, rot_deg=24.5)
    say("REV -", 118.35 + dx, 183.15, 127.95 + dx, 186.05, rot_deg=-24.5)
    # BEAT ALIGN block
    for y in (186.9, 200.3):
        line(go((79.3, y), (103.0, y)), 0.3, RED)
    for row, rows, col, cols in (
        (0, 2, 0, 34),
        (7, 1, 0, 34),
        (8, 4, 0, 8),
        (8, 4, 28, 6),
        (12, 1, 0, 6),
        (12, 1, 28, 6),
        (13, 3, 0, 6),
        (13, 3, 26, 8),
        (16, 2, 0, 34),
    ):
        field(
            79.3 + col * DOT + dx,
            round(187.72 + row * DOT, 2),
            cols,
            rows,
            note="part of a field of 34 x 18 dots that leaves the words and the two combs free",
        )
    say("BEAT ALIGN", 79.2 + dx, 189.0, 102.5 + dx, 192.0)
    for y, tip, xs in ((195.6, 193.7, (85.4, 88.5, 91.6, 94.7, 97.8)), (196.4, 198.4, (84.1, 87.2, 90.3, 93.4, 96.5))):
        line(go((xs[0], tip), (xs[0], y), (xs[-1], y), (xs[-1], tip)), 0.45)
        for x in xs[1:-1]:
            line(go((x, tip), (x, y)), 0.35)
    # marks round the round keys, drawn like the ticks of a scope
    line(go((20.25, 170.0), (23.95, 174.3)), 0.4)
    spot(22.65 + dx, 170.1, 0.9)
    spot(20.95 + dx, 174.5, 0.9)
    line(go((20.95, 174.5), (22.15, 173.5)), 0.4)
    line(go((23.5, 173.5), (24.65, 172.3)), 0.4)
    line(go((31.55, 181.4), (34.25, 183.7), (35.45, 182.4)), 0.4)
    line(go((162.05, 168.45), (156.75, 174.35)), 0.4)
    line(go((168.35, 159.85), (171.75, 153.75)), 0.4)
    spot(168.75 + dx, 154.15, 0.9)
    line(go((168.75, 154.15), (170.35, 155.55)), 0.4)
    line(go((167.25, 155.45), (169.55, 156.55), (171.45, 158.15), (172.95, 160.25)), 0.4)
    line(go((165.95, 157.25), (168.05, 158.15), (169.85, 159.45), (171.35, 161.25)), 0.4)
    line(go((145.3, 177.8), (150.8, 185.1)), 0.4)
    line(go((149.4, 181.4), (136.8, 189.8)), 0.4)
    spot(135.8 + dx, 190.4, 1.0)
    line(go((145.0, 182.5), (146.2, 183.8)), 0.4)
    line(go((141.5, 183.3), (142.2, 184.9), (143.3, 186.4), (144.5, 187.6), (146.0, 188.7), (147.9, 189.6), (149.9, 190.3)), 0.4)
    line(go((137.5, 184.3), (139.9, 188.0)), 0.4)
    spot(142.3 + dx, 189.6, 0.9)
    line(go((142.3, 189.6), (141.5, 187.5)), 0.4)
    held("4BEAT", (15.1, 184.97, 17.2, 185.57), 17.43, 184.2, 25.65, 186.13, dx)
    both("LOOP", "loop", dx)
    for word, d0, d1, w0, w1 in (
        ("TONEPLAY", 40.95, 43.0, 43.26, 57.08),
        ("FX", 66.95, 69.05, 69.38, 72.5),
        ("SLICERLOOP", 92.6, 94.7, 95.0, 111.74),
        ("BEATJUMP", 118.66, 120.74, 121.1, 135.03),
    ):
        held(word, (d0, 216.63, d1, 217.29), w0, 215.9, w1, 217.9, dx)
    tag("MASTER", 15 + dx, 231.65, 33.5 + dx, 234.25, 10.3, 1.6)
    tag(
        "|◄",
        14.85 + dx,
        249.6,
        33.45 + dx,
        252.1,
        2.45,
        1.55,
        sign_shapes=[[[-1.22, -0.77], [-0.82, -0.77], [-0.82, 0.77], [-1.22, 0.77]], [[-0.55, 0], [1.22, -0.77], [1.22, 0.77]]],
    )
    # tempo fader: well, word and scale on its floor, dot and light column beside it
    P.print(
        "recess",
        [144.47 + dx, 208.25, 164.67 + dx, 272.15],
        "DECK+FLAT",
        depth_mm=3.0,
        corner_r=0.8,
        color="#262526",
        note="well of the tempo fader; its floor is as grey as the top face and carries the word TEMPO and the scale",
    )
    both("TEMPO", "tempo", dx)
    spot(142.65 + dx, 240.5, 1.4)
    line(go((167.7, 222.05), (170.35, 222.05)), 0.72, "#f45650", note="minus sign")
    line(go((167.6, 258.85), (170.3, 258.85)), 0.75, "#f45650", note="plus sign")
    line(go((168.95, 257.55), (168.95, 260.15)), 0.75, "#f45650", note="plus sign")
    for i, (up_rows, low_rows) in enumerate(
        ((12, 11), (13, 11), (14, 12), (15, 13), (18, 17))
    ):  # stair-shaped ends beside the arrow lights
        x = 167.5 + i * DOT + dx
        field(x, 223.3, 1, up_rows, note=f"column {i + 1} of 5 above the lights")
        field(x, round(256.95 - (low_rows - 1) * DOT, 2), 1, low_rows, note=f"column {i + 1} of 5 below the lights")
# deck numbers with the "shaking" lines that differ from side to side
# the digits are the largest letters of the panel: outlines traced on the photo, 0.1 mm
ONE = [
    [153.1, 22.67],
    [154.45, 22.67],
    [154.45, 32.3],
    [152.55, 32.3],
    [152.55, 25.65],
    [151.5, 26.25],
    [150.25, 26.65],
    [150.25, 25.18],
    [151.5, 24.5],
    [152.3, 23.8],
    [152.8, 23.0],
]
TWO = [
    [446.6, 24.9],
    [448.3, 25.05],
    [448.5, 24.25],
    [448.95, 23.8],
    [449.75, 23.6],
    [450.3, 23.7],
    [450.75, 24.15],
    [450.85, 25.0],
    [450.7, 25.55],
    [450.35, 26.15],
    [448.25, 28.2],
    [446.95, 29.65],
    [446.4, 30.8],
    [446.3, 31.8],
    [452.63, 31.8],
    [452.63, 29.98],
    [449.15, 29.98],
    [451.0, 28.0],
    [452.3, 26.45],
    [452.6, 25.45],
    [452.63, 24.5],
    [452.2, 23.35],
    [451.45, 22.55],
    [450.45, 22.2],
    [449.6, 22.1],
    [448.7, 22.17],
    [447.75, 22.55],
    [446.9, 23.4],
    [446.55, 24.4],
]
for t, o in (("1", ONE), ("2", TWO)):
    say(t, *box(o), outline=o, note="deck number")
arc(152.9, 27.6, 8.0, 0.5, (33, 146), (-146, -33))
arc(152.9, 27.6, 10.7, 0.35, (46, 90.5))
arc(152.9, 27.6, 11.77, 0.36, (72, 109))
arc(152.9, 27.6, 10.92, 0.36, (-57, -43))
arc(449.6, 27.0, 8.03, 0.5, (33, 146), (-146, -33))
arc(449.6, 27.0, 10.4, 0.36, (6, 50))
arc(449.6, 27.0, 11.65, 0.34, (34, 70))
arc(449.6, 27.0, 10.82, 0.38, (-102, -88))

# ---- mixer ---------------------------------------------------------------------------------------------------------------
for t in ("gain", "high", "mid", "low", "filter"):
    P.text(t.upper(), WORDS[t + "_l"], color=WHITE)
    P.text(t.upper(), WORDS[t + "_r"], color=WHITE)
for t, i in (("BROWSER", "browser"), ("BEATMATCH GUIDE", "guide")):
    P.text(t, WORDS[i], color=WHITE)
say("MASTER", 230.35, 128.42, 246.8, 131.35)
say("HEADPHONES", 224.73, 157.86, 252.23, 160.81)
for x in (COL[0], COL[2]):
    for y in ROW[:4]:
        knob_scale(x, y)
    piece = [(4, 24.5, 0.88, 0.97), (31, 57, 1.02, 1.22), (63.5, 95.5, 1.3, 1.74), (102, 140, 1.83, 2.32)]
    ring(
        x,
        ROW[4],
        [dict(a0=a, a1=b, w0=v, w1=w) for a, b, v, w in piece] + [dict(a0=-b, a1=-a, w0=w, w1=v) for a, b, v, w in piece],
        r_inner=10.17,
        note="eight solid white pieces with straight ends; they grow wider toward both ends of the scale (w0 at a0, w1 at a1)",
    )
for y in ROW[3:]:
    knob_scale(COL[1], y)
# frame of the browser field
for x, s in ((216.3, 1), (260.6, -1)):
    line([(x + 3.2 * s, 8.6), (x, 8.6), (x, 72.0)], 0.45)
    a = 13.0 if s == 1 else 0
    spot((213.3, 263.3)[s < 0], 12.3, 1.3)
    line([((213.3, 263.3)[s < 0], 12.3), ((215.2, 261.4)[s < 0], 12.3)], 0.4, note="pin of the dot")
line([(220.0, 8.4), (227.7, 8.4)], 0.4, RED)
line([(249.3, 8.4), (257.0, 8.4)], 0.4, RED)
line([(217.3, 67.6), (259.4, 67.6)], 0.45, RED)
field(
    217.65,
    13.5,
    60,
    75,
    keep_clear_mm=1.1,
    note="no dot stands nearer than 1.1 mm to a line, a letter or a sign in the field, to the lit ring (27.2 across) or to the assistant key (10.3 across)",
)
# energy scale round the lit ring, then the line that swings over to the assistant key
bx, by = COL[1], 29.54  # middle of the printed circles: 0.17 behind the middle of the knob
ring(
    bx,
    by,
    [
        dict(a0=-180, a1=-125, w0=0.45, w1=0.48),
        dict(a0=-125, a1=-90, w0=0.48, w1=0.72),
        dict(a0=-90, a1=-50, w0=0.72, w1=0.98),
        dict(a0=-50, a1=0, w0=0.98, w1=1.52),
        dict(a0=0, a1=40, w0=1.52, w1=2.26),
        dict(a0=40, a1=70, w0=2.26, w1=2.62),
        dict(a0=70, a1=84, w0=2.62, w1=2.62),
    ],
    r_inner=15.03,
    note="white band: a hair line at the bottom, 2.6 mm wide at its right end (w0 at a0, w1 at a1)",
)
spot(254.6, 29.5, 3.25, note="white disc that ends the band")
line(
    [(253.45, 29.28), (254.0, 29.28), (254.37, 28.45), (254.96, 30.33), (255.25, 29.53), (255.75, 29.53)],
    0.2,
    "#2a2829",
    note="pulse sign on the disc",
)
curved(
    "ENERGY",
    COL[1],
    ROW[0],
    "in",
    [
        ("E", 154.3, 15.95, 2.2),
        ("N", 144.2, 15.95, 2.45),
        ("E", 134.0, 15.95, 2.3),
        ("R", 124.0, 16.0, 2.6),
        ("G", 113.3, 16.0, 2.75),
        ("Y", 102.9, 16.05, 2.75),
    ],
    2.85,
)
arc(bx, by, 17.6, 0.47, (-180, -59), note="first half of the S-shaped line")
arc(bx, by, 16.77, 0.34, (-126.5, -91))
ax, ay = 238.51, 55.56
arc(
    ax,
    ay,
    8.43,
    0.46,
    (0, 93),
    note="second half of the S-shaped line: it leaves the energy circle and swings round the assistant key",
)
arc(ax, ay, 10.12, 0.28, (55, 92))
arc(ax, ay, 11.13, 0.45, (70, 108))
curved(
    "-ASSISTANT",
    ax,
    ay,
    "in",
    [
        ("-", 263.0, 10.15, 1.1),
        ("A", 248.0, 9.3, 2.6),
        ("S", 229.8, 9.05, 2.5),
        ("S", 211.2, 8.85, 2.45),
        ("I", 197.5, 8.75, 0.8),
        ("S", 184.3, 8.7, 2.45),
        ("T", 165.8, 8.7, 2.45),
        ("A", 149.2, 8.85, 2.5),
        ("N", 128.6, 8.95, 2.55),
        ("T", 110.0, 9.05, 2.45),
    ],
    3.0,
)
HAND = json.load(open(f"{P.raw}/work/icons.json"))["hand"][0]["outline"]
line(HAND + HAND[:1], 0.05, fill=True, note="pressing hand, solid white")
arc(230.1, 51.5, 1.28, 0.33, (-81, 8), (46, 143), note="two inner sound arcs round the finger tip")
arc(230.1, 51.5, 1.9, 0.33, (-81, 8), (46, 143), note="two outer sound arcs")
P.brand([223.1, 81.8, 254.3, 96.0], "FLAT", "maker logo under the browser field")
# frame of the headphone and guide field
for x, s in ((216.2, 1), (260.7, -1)):
    line([(x, 110.0), (x, 190.7), (x - 3.6 * s, 190.7)], 0.45)
    spot((219.2, 257.6)[s < 0], 175.0, 1.3)
    line([((219.2, 257.6)[s < 0], 175.0), ((217.4, 259.4)[s < 0], 175.0)], 0.4, note="pin of the dot")
line([(217.4, 178.0), (259.4, 178.0)], 0.45, RED)
field(217.55, 179.1, 15, 13, note="left of the guide key")
field(249.35, 179.1, 15, 13, note="right of the guide key")
field(217.55, 188.27, 2, 5, note="two columns run on beside the word")
field(258.52, 188.27, 2, 5, note="two columns run on beside the word")
P.print(
    "printed_frame",
    [228.65, 179.0, 248.3, 187.7],
    "FLAT",
    line_mm=0.75,
    corner_r=1.0,
    color=WHITE,
    note="white line round the guide key",
)
# words and lines on the meter window
for t, i in (("1", "vu1"), ("MASTER", "vum"), ("2", "vu2")):
    P.text(t, WORDS[i], color=WHITE, on="meter window")
for x in (233.2, 243.3):
    line([(x, 195.0), (x, 240.0)], 0.5, on="meter window")
# fader scales
for a in (190.9, 270.9):
    for y in (197.9, 202.3, 206.9, 211.5, 216.1, 220.7, 225.2):
        for x in (a, a + 11.8):
            line([(x, y), (x + 2.9, y)], 0.35, "#b9b8b4")
for x, y0, y1, w in [(x, 243.0, 269.3, 0.5) for x in (219.8, 238.3, 256.8)] + [
    (x, 247.2, 264.8, 0.3) for x in (224.4, 229.0, 233.6, 243.0, 247.5, 252.1)
]:
    line([(x, y0), (x, 254.6)], w)
    line([(x, 258.2), (x, y1)], w)
P.brand([187.0, 252.6, 210.4, 259.3], "FLAT", "software logo")
P.brand([266.8, 252.5, 290.3, 259.2], "FLAT", "model name in two lines of 3.0 mm capitals")
for x in (178.6, 298.3):
    P.print(
        "recess",
        [x - 0.5, 9.0, x + 0.5, 271.5],
        "FLAT",
        depth_mm=0.6,
        corner_r=0.4,
        color="#0a0a0b",
        note="groove between mixer and deck",
    )
for dx in (0.0, DX):
    P.print(
        "recess_ring",
        [16.6 + dx, 36.27, 164.7 + dx, 184.37],
        "DECK+FLAT",
        dia=148.1,
        inner_dia=138.8,
        color="#050505",
        finish="black well round the jog",
    )
P.extra["top_panel"] = dict(
    wells=[
        dict(rect=[round(144.47 + dx, 2), 208.25, round(164.67 + dx, 2), 272.15], r=0.8, depth_mm=3.0, color="#262526")
        for dx in (0.0, DX)
    ]
)

# ---- rear wall: x as on the top, z from the desk; every height as read on the photo, then lifted ------------------------------
wall = dict(src="REAR", face="rear")
line(
    [(158.4, 2.35), (158.4, 29.6), (318.55, 29.6), (318.55, 2.35)],
    0.45,
    src="REAR",
    face="rear",
    color="#050507",
    note="not printing: the black gap over the socket panel and at its two sides",
)
P.brand(lifted(303.6, 9.6, 316.7, 11.6), "REAR", "maker name in plain capitals before the word ADD-ON", face="rear")
say("ADD-ON", *lifted(295.9, 9.6, 303.0, 11.6), **wall)
say("(RESERVED)", *lifted(300.2, 6.9, 312.7, 8.9), **wall)
say("R", *lifted(255.1, 12.8, 257.1, 15.0), **wall)
say("L", *lifted(240.2, 12.8, 241.7, 15.0), **wall)
say("MASTER", *lifted(243.8, 9.5, 253.5, 11.5), **wall)
say("USB", *lifted(218.2, 9.2, 223.0, 11.2), **wall)
line(
    [(256.1, rz(12.6)), (256.1, rz(8.75)), (241.0, rz(8.75)), (241.0, rz(12.6))],
    0.6,
    src="REAR",
    face="rear",
    note="bracket that joins R and L",
)
P.brand(lifted(376.8, 10.0, 414.5, 21.0, rz_out), "REAR", "software logo", face="rear")
P.brand(lifted(47.6, 8.0, 85.3, 25.3, rz_out), "REAR", "maker logo", face="rear")
# ---- front wall and ends -------------------------------------------------------------------------------------------------
cx, r = 278.15, 8.55
turn = lambda a, z: (cx + r * math.cos(math.radians(a)), z + r * math.sin(math.radians(a)))
line(
    [turn(a, fz(21.75)) for a in range(0, 181, 15)] + [turn(a, fz(14.15)) for a in range(180, 361, 15)] + [turn(0, fz(21.75))],
    0.6,
    src="FRONT",
    face="front",
    shape="upright box with round ends",
    corner_r=r,
    note="white line round the headphone socket and its sign: x 269.3 to 287.0, z 5.55 to 30.85",
)
half = [
    [0, 13.05],
    [0.8, 12.93],
    [1.5, 12.6],
    [2.05, 12.05],
    [2.45, 11.4],
    [2.7, 10.7],
    [2.76, 9.9],
    [2.75, 9.0],
    [2.55, 8.1],
    [2.1, 7.55],
    [1.7, 7.25],
    [1.3, 7.15],
    [1.0, 7.2],
    [1.0, 9.55],
    [1.25, 9.65],
    [1.75, 9.93],
    [2.03, 10.15],
    [2.14, 10.5],
    [2.05, 11.0],
    [1.8, 11.5],
    [1.4, 11.98],
    [0.9, 12.35],
    [0.4, 12.55],
    [0, 12.6],
]  # right half of the headphones sign: x from its middle, z from the desk
line(
    [(278.11 + x, fz(z)) for x, z in half] + [(278.11 - x, fz(z)) for x, z in half[::-1]],
    0.05,
    src="FRONT",
    face="front",
    fill=True,
    icon="headphones",
    note="headphones sign, a filled outline",
)
P.brand(lifted(219.4, 9.4, 256.9, 26.3, fz), "FRONT", "maker logo", face="front")
P.brand([114.5, 6.0, 163.7, 28.2], "ANGLE+COVER", "maker logo", face="left")
P.brand([115.2, 5.7, 166.0, 28.3], "RIGHT", "maker logo", face="right")

# ==== cameras, gaps, brief ================================================================================================
LENS = " The picture is a copy without lens bend: for a pixel (x, y) of the copy take dx = (x - cx) / f, dy = (y - cy) / f, r2 = dx2 + dy2, s = 1 + k1 r2 + k2 r2 r2; the same point lies at centre + f (dx, dy) s on the original."
P.camera_file(
    "ANGLE_LF",
    "work/cam-angle.json",
    note="Heights count from the desk." + LENS + " The original is squeezed 5 percent in height (factor 0.949).",
)
P.camera_file("COVER_LF", "work/cam-cover.json", note="Heights count from the desk." + LENS)
P.camera_file("RIGHT_LF", "work/cam-right.json", note="Heights count from the desk." + LENS)
P.camera_file("BEHIND", "work/cam-behind.json", note="Heights count from the desk. A second unit, seen from behind." + LENS)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT_LF",
        "work/flat.json",
        note="The camera stood about 1.28 m above the unit, so a cap or key that stands high shows further out than its foot (a knob near the front edge up to 2 mm): that is what the moved pieces are, not wrong places. Printing on the top agrees within 0.15 mm.",
    )
P.gaps = [
    "No picture from the bottom was found for the first version, so the screws, vents and label there are not known. The later MK2 has been photographed from below (source MK2BOTTOM); that is only a hint.",
    "No inside picture, teardown or service manual was found.",
    "No straight picture of the right end was found; the maker photo from the front right shows it at an angle. The left end has a straight picture (source LEFT).",
    "Feet: the studio photos show the four corner feet. The small line drawings of the manual also show a middle foot in front and at the rear. Both are placed, the middle ones only from the drawing.",
    "Size: the maker prints 480 x 286 x 52 mm in every paper. The 480 x 290 x 55 mm of some shops is rounded and is not used. The height of 52 mm was not reached on any photo: 49.4 mm from the desk to the top of the browser knob.",
    "Tempo caps: on the photographed unit the right cap sits 1.65 mm higher than the left one. The packet gives the mean for both.",
    "Lights that are off on every picture, so their colour is not known: SYNC, headphone MASTER, level meter.",
    "Not measurable on the pictures, given as estimates: thickness of the walls and the cover, depth of the jog wells, of the dish round the headphone socket and of the sunk field round the USB socket, travel of the keys.",
    "The hollows in the two deck fronts: their edges are measured on four photos, their depth is only an estimate. The same goes for the hollow behind each ridge of the jog rim, which is read at the edge of the wheel only.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller for learners: matt charcoal box with leaning walls, two tall gloss black jog wheels with 13 twisted scoops, cloudy keys that glow round a dark field, and arrow lights that help to match the beat.",
    start_from="The DJControl Inpulse 300 MK2 dossier for the box and the deck layout. Do not copy its jogs, knob heights, colours or printing: they differ. Socket shapes: shared RCA, USB-B and 3.5 mm parts.",
    new_shapes=[
        "Tall jog: a gloss black cone with 13 curved ridges like a turbine (the lines are in profile.scoops), a grooved plate and white rings.",
        "Saddle-shaped tempo cap in a well 3 mm deep.",
        "Keys with a cloudy body, a glowing rim and a dark printed field.",
        "Triangular arrow lights sunk 0.8 mm into the top.",
        "Lit energy ring round a big smooth browser knob, with a white band that swings over to the assistant key.",
        "Front wall with a flat centre set back 1 mm and a long wedge-shaped hollow in each deck front.",
    ],
)
P.play = [
    "ON: effect on or off, with SHIFT chooses the effect. FX and DRY/WET: how the effect sounds.",
    "Jog: touch the top to scratch (VINYL lit), turn the rim to nudge; with SHIFT it searches through the track.",
    "VINYL: scratch mode. SLIP: the track runs on underneath. Q: quantize.",
    "IN and OUT set a loop; hold IN for a loop of 4 beats.",
    "SYNC, CUE, PLAY/PAUSE: transport. SHIFT gives the second use printed below a key.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do; hold the key for TONEPLAY, FX, SLICERLOOP, BEATJUMP.",
    "TEMPO: speed. The arrows beside it say which way to move it, the green light means the original speed.",
    "BEAT ALIGN arrows say which way to turn the jog. BEATMATCH GUIDE switches all arrows on or off.",
    "Browser knob: turn to move through the library, press to open. ASSISTANT suggests tracks; its energy level shows as the colour of the ring.",
    "LOAD puts the track on a deck. GAIN, HIGH, MID, LOW, FILTER and the volume fader work on one deck, the crossfader between the two.",
    "Headphone keys choose what is heard in the headphones; MASTER and HEADPHONES set the two volumes.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
