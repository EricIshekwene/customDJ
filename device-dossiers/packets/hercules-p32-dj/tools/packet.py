"""Hercules P32 DJ packet.
Run:  /home/user/envs/measure/bin/python tools/packet.py        (from the packet folder; needs the private raw folder)

How it was measured: twelve photos were solved together (one camera each, heights free, scale from the published width), then every edge was
read on them. x and y agree between the photos of the shop unit within 0.1 mm. The right deck is the left deck moved, so each number stands once.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "hercules-p32-dj"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
MAN = "manual/rukovodstvo_polzovatelya_hercules_p32_dj.pdf"
P.source("M4", MAN, page=4, title="User manual p.4: size, weight, list of controls")
P.source("M5", MAN, page=5, title="User manual p.5: audio interface")
P.source("M9", MAN, page=9, title="User manual p.9: small drawings of the top, the rear and the right end with numbers")
P.source("M10", MAN, page=10, title="User manual p.10: sockets")
P.source("M6", MAN, page=6, title="User manual p.6: light show at the start, three pad colours")
BON = "bonedo review, studio photo of a shop unit: "
P.source("B07", "photo/bonedo_Hercules_P32-DJ_07.jpg", title=BON + "whole top from the front left above")
P.source("B08", "photo/googleapis_Hercules_P32-DJ_08.jpg", title=BON + "whole top from the front right above")
P.source("B09", "photo/bonedo_Hercules_P32-DJ_09.jpg", title=BON + "right deck: pads, mode and transport keys")
P.source("B10", "photo/googleapis_Hercules_P32-DJ_10.jpg", title=BON + "faders, crossfader, headphone keys")
P.source("B11", "photo/googleapis_Hercules_P32-DJ_11.jpg", title=BON + "right deck knobs, display window, load keys")
P.source("B12", "photo/bonedo_Hercules_P32-DJ_12.jpg", title=BON + "rear: sockets, knobs, display windows")
P.source("B13", "photo/bonedo_Hercules_P32-DJ_13.jpg", title=BON + "right end with the headphone socket")
P.source("B14", "photo/bonedo_Hercules_P32-DJ_14.jpg", title=BON + "front")
P.source("B33", "photo/bonedo_Hercules_P32-DJ_33.jpg", title=BON + "lights on")
P.source("B01", "photo/bonedo_Hercules_P32-DJ_01.jpg", title=BON + "box")
for k in ("B07", "B08", "B09", "B10", "B11", "B12", "B14"):
    P.source(k + "_LF", f"photo/lensfree_{k.lower()}.png", title=f"{k}, own copy without lens bend")
P.source(
    "HERO", "photo/pcdn_P32DJ.jpg", title="Maker picture from the front left, 2000 px (DJ TechTools news of 21 January 2016)"
)
P.source("HERO_LF", "photo/lensfree_hero.png", title="HERO, own copy without lens bend")
P.source("FLAT", "photo/pcdn_P32DJ_top.jpg", title="Maker picture straight from above, lights on, 3600 px")
P.source(
    "LEVEL",
    "photo/delamar_hercules_p32_dj_testbericht_side.jpg",
    title="Maker pictures: level right end and level rear with feet, 1920 px",
)
P.source("NTOP", "photo/delamar_hercules_p32_dj_testbericht_top.jpg", title="Maker picture of the top (delamar review)")
P.source(
    "OTOP",
    "photo/ocinside_hercules_p32_dj_hercules_dj_control_instinct_p8_2.jpg",
    title="ocinside review: whole unit from the front above, real photo",
)
P.source(
    "OEND",
    "photo/ocinside_hercules_p32_dj_hercules_dj_control_instinct_p8_10.jpg",
    title="ocinside review: right end, real photo",
)
P.source(
    "OREAR", "photo/ocinside_hercules_p32_dj_hercules_dj_control_instinct_p8_12.jpg", title="ocinside review: rear, real photo"
)
P.source(
    "OLIT",
    "photo/ocinside_hercules_p32_dj_hercules_dj_control_instinct_p8_24.jpg",
    title="ocinside review: top with the lights on, real photo",
)
P.source("TPADS", "photo/pcdn_p32-pads-close.jpg", title="DJ TechTools review: pads close up, real photo")
P.source("TMIX", "photo/pcdn_p32-mixing-section.jpg", title="DJ TechTools review: mixer close up, real photo")
P.source("TLOOP", "photo/pcdn_looping-section.jpg", title="DJ TechTools review: loop knob and display, real photo")
P.source("TALL", "photo/pcdn_hercules-p32-dj-controller.jpg", title="DJ TechTools review: whole unit from above, real photo")
P.source("FUT", "photo/futurecdn_9ada8bea3c43d1e84e0e294c1d1db0f6.jpg", title="MusicRadar review: from the front")
P.source("VDJ", "photo/virtualdj_layout.png", title="VirtualDJ manual: top with numbers")
P.source(
    "VDJTXT",
    url="https://virtualdj.com/manuals/hardware/hercules/p32/controls.html",
    title="VirtualDJ manual: what each control does",
    kind="page",
)
P.source(
    "NEWS",
    url="https://djtechtools.com/2016/01/21/namm-2016-hercules-p32-dj-controller-unveiled/",
    title="DJ TechTools, 21 January 2016: the P32 DJ is shown at NAMM 2016",
    kind="page",
)
P.source("REVIEW", url="https://www.bonedo.de/?p=506686", title="bonedo review with all studio photos", kind="page")

# ---- short ways to write a measured number -------------------------------------------------------------------------------
S5 = "B07+B08+B09+B10+B11"
YS = 1.0025  # the photos give a depth of 237.4; stretched to the published 238
top = lambda v, how=None, tol=0.2: photo(v, S5, how, tol)  # x, or a width: read on two to five solved photos
yy = lambda v, how=None, tol=0.3: photo(round(v * YS, 2), S5, how, tol)  # y on the top
up = lambda v, how="same mark in several solved photos", tol=0.25: photo(v, S5, how, tol)  # height above the top face
flat = lambda v, how=None, tol=0.3: photo(v, "FLAT", how, tol)
end = lambda v, how=None, tol=0.3: photo(v, "LEVEL", how, tol)  # level right end or level rear
WHITE, RED, INK, MILK, LIT_RED, LIT_BLUE = "#e7e3e0", "#c23c38", "#212223", "#bcc6ce", "#f62c28", "#3b6cff"
GREY = "#9a9da0"  # letters on the dark key prints, lights off

# ---- frame and body ------------------------------------------------------------------------------------------------------
W, D = pub(355, "M4", "35.5 cm; edge to edge of the top"), pub(238, "M4", "23.8 cm; edge to edge of the top")
FOOT = end(5.2, "desk to the bottom of the case, right end and rear", 0.4)
H = end(31.5, "desk to the top face, right end; the same wall on two solved photos", 0.4)
KNOB_TOP = up(16.0, "top of the white cap of all 19 knobs: mean of five photos", 0.3)
fw, fd = 355.0, 238.0
P.identity = dict(
    brand="Hercules",
    model="P32 DJ",
    maker="Guillemot Corporation S.A.",
    category="pad-controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2016, "NEWS", "first shown at NAMM, 21 January 2016; our list says 2015, no source for that was found"),
    status="discontinued (est)",
    naming='Show as "in the style of a 32-pad DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(10.5, "corner of the top seen from above", 0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(48, "M4", "4.8 cm, desk to the knob tops"), weight_kg=pub(1.4, "M4")),
    measured=dict(body_bottom_above_desk_mm=FOOT, overall_height_mm=H + KNOB_TOP),
    feet=dict(
        count=4,
        dia_mm=19.6,
        centres_mm=[[33.6, 32.5], [321.4, 32.5], [33.6, 205.6], [321.4, 205.6]],
        note="two level pictures; the rubber disc, under a flat round cone 28 mm wide",
    ),
    engine=dict(
        body_color="#242526",
        face_color="#242526",
        top_color="#2a2b2d",
        legend_color=WHITE,
        legend_dim_color=RED,
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    seams=[
        dict(
            y=207.0,
            x0=0,
            x1=355,
            note="front strip with the transport keys and the crossfader is a moulding of its own; the seam also runs down both end walls",
        )
    ],
)
P.materials = [
    dict(part="top face", material="ABS (est)", finish="matt, very fine grain", color="#2a2b2d", src="B11"),
    dict(
        part="fields round knobs and faders",
        material="ABS (est)",
        finish="coarser grain with bright specks, flush",
        color="#2c2d2e",
        src="B11",
    ),
    dict(part="walls", material="ABS (est)", finish="matt satin", color="#242526", src="B14"),
    dict(
        part="pads and key rims",
        material="milky silicone or plastic (est)",
        finish="satin, lets the light through",
        color=MILK,
        src="B09",
    ),
    dict(part="display window", material="clear plastic, dark behind", finish="high gloss", color="#0a0a0b", src="B12"),
]
P.specs = dict(
    power="USB bus",
    weight_kg=1.4,
    audio="16 bit / 48 kHz, 4 channels out",
    speakers="output 1-2, RCA pair, 5 dBu into 1 kohm, THD+N about -85 dB",
    headphones="output 3-4, 6.35 mm, 5 dBu into 32 ohm, THD+N about -75 dB",
    pads="2 x 16, lit in red, blue or purple",
    software="DJUCED 40",
    in_the_box=["unit", "USB cable A to B, 1 m", "quick start guide"],
)
P.io = [
    dict(panel="rear", what="speakers, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="right", what="headphones, 6.35 mm stereo jack", count=1),
]
P.check("depth: the photos are scaled by the width only", 237.4, 238, "M4", 0.5)
P.check("overall height, desk to the knob tops", 47.5, 48, "M4", 1.5)
P.check("width against depth on the straight maker picture (355 wide gives this depth)", 238.1, 238, "M4", 0.5)
P.check("32 pads counted", 32, 32, "M4", 0)

# ---- case pieces ---------------------------------------------------------------------------------------------------------
BH = 26.3  # height of the case, bottom to top face
c0, c1 = lambda x: round(x - fw / 2, 2), lambda y: round(y - fd / 2, 2)  # from the frame to the middle of the case
z = lambda below: round(BH + below, 2)  # height below the top face -> above the bottom of the case
NOTCH = [
    dict(cyl=[d, 9], at=[c0(x), c1(y), -1], cut=True)
    for x, y, d in [  # upright round wells that cut the edge between slope and bottom
        (126.0, 13.3, 5.6),
        (207.4, 13.3, 5.6),
        (31.0, 13.3, 5.6),
        (325.6, 13.3, 5.6),
        (125.9, 224.7, 5.6),
        (229.3, 224.7, 5.6),
        (344.8, 123.9, 6.2),
        (344.8, 209.9, 6.2),
        (10.2, 123.9, 6.2),
        (10.2, 209.9, 6.2),
    ]
]
LOW = [
    [16.0, 0],
    [14.6, 0.12],
    [13.4, 0.42],
    [12.2, 1.0],
    [2.28, z(-15.4)],
    [1.66, z(-14.66)],
    [1.2, z(-13.85)],
    [0.9, z(-12.96)],
    [0.76, z(-12.0)],
    [0.05, z(-0.4)],
    [0.35, z(0)],
]
ROUND = dict(
    inset=[[round(1.414 * i - 6.2, 2), h] for i, h in LOW], w=355, d=238, r=25
)  # keeps the upright corners round down to the bottom (radius about 11)
CASE = [dict(inset=LOW, w=355, d=238, r=10.5, within=ROUND), dict(box=[351.2, 234.2, 40], r=8.6, at=[0, 0, z(-6.5)], cut=True)]
REAR_CUT = dict(
    pts=[[c0(214.6), z(-4.7)], [c0(291.4), z(-4.7)], [c0(290.5), z(-21)], [c0(215.9), z(-21)]], d=16.6, at=[0, -119, 0], cut=True
)
END_CUT = dict(
    side=[[c1(13.7), z(-5.0)], [c1(57.1), z(-5.0)], [c1(55.2), z(-21)], [c1(15.9), z(-21)]], w=16.6, at=[177.5, 0, 0], cut=True
)
P.part(
    "bottom_case",
    "Case: walls and bottom",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        upper_wall_h=photo(14.4, "LEVEL+B14+B12", "nearly upright part of the wall, from the top down", 0.3),
        upper_wall_lean=end(0.8, "the wall leans in by this toward its lower edge", 0.2),
        lower_slope_run=end(12.6, "below that all four sides slope in by this until the bottom", 0.5),
        lower_slope_deg=end(47, "from the desk", 2),
        bottom_edge_r=end(1.5, "soft edge between slope and bottom", 0.6),
        wall_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        well_dia=photo(
            5.6, "LEVEL+B12+B14", "round upright wells in the front and rear, open where the slope meets the bottom", 0.5
        ),
        well_dia_ends=end(6.2, "the same at both ends", 0.5),
        bottom_corner_r=photo(11, "B12+B14", "the corners stay round down to the bottom", 3),
        seam_y=photo(207.0, "B09+B10+LEVEL", "black line across the top and down both end walls", 0.3),
        rear_recess_x0=photo(214.6, "B12+LEVEL", None, 0.5),
        rear_recess_x1=photo(291.4, "B12+LEVEL", None, 0.7),
        end_recess_y0=end(13.7, None, 0.5),
        end_recess_y1=end(57.1, None, 0.5),
        recess_top_below_face=end(4.8, "both socket fields", 0.3),
        recess_bottom_below_face=end(20.9, "here the field meets the slope", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="bottom of the case; x from the middle, y toward the player",
        c="photo",
        src="LEVEL+B12+B14",
        tol=0.4,
        solids=CASE + [REAR_CUT, END_CUT] + NOTCH,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#242526",
    finish="matt satin black",
    detail=[
        "The upper half of every wall is nearly upright; the lower half slopes in at about 47 degrees, so the case seems to float.",
        "The front strip (from y 207 to the front edge, with its part of both end walls) is a separate moulding: a fine black seam runs across the top and down both ends.",
        "Socket fields: at the rear (USB and speakers) and at the right end (headphones) a slanted-side opening is cut into the wall; a glossy black plate stands upright in it and meets the lower slope at its bottom edge.",
        "Round upright wells (for screws, est) open into the lower slope just above the bottom edge: two in the front, four in the rear, and at each end one in the middle and one beside the seam. The two of the left end are taken over from the right end.",
        "Maker and software lettering in white on all four walls: leave these zones blank.",
        "There is no socket on the left end and none in the front.",
    ],
    refs=[
        ("LEVEL", "level end and rear: outline of the walls, feet"),
        ("B12", "rear"),
        ("B13", "right end"),
        ("B14", "front"),
        ("HERO", "left end and front"),
        ("OREAR", "rear, second unit"),
        ("OEND", "right end, second unit"),
    ],
    build=[
        "Rounded box 355 x 238, corner radius 10.5.",
        "Upper wall 14.4 mm, then a 47 degree slope to a bottom that is 12.6 to 14 mm smaller on each side.",
        "Cut the two socket openings and the round holes.",
        "Cut the seam 0.3 mm wide at y 207.",
    ],
    unknown=["the whole underside: screws, vents, label", "wall thickness", "depth of the holes"],
)
P.part(
    "top_cover",
    "Top cover: printed top face",
    "plate",
    dict(
        w=top(350.4, "inside the groove that runs round the edge", 0.4),
        d=top(233.4, "inside the groove", 0.4),
        h=est(2.0, "usual wall of a moulded cover", 0.7),
    ),
    dims=dict(
        edge_groove_from_edge=top(2.3, "fine black line all round, 0.4 mm wide", 0.2),
        corner_r=top(8.4, None, 0.5),
        field_groove_w=top(0.35, "line round each field", 0.15),
        field_corner_r=top(4.6, None, 0.4),
        field_depth=up(-0.1, "the print and grain of the fields lie level with the face", 0.15),
        front_strip_y0=yy(206.5, "seam"),
        front_strip_height=up(0.19, "the front strip stands this much higher than the rest", 0.15),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2a2b2d",
    finish="matt with a very fine grain; the fields have a coarser grain with bright specks",
    detail=[
        "The face lies inside a narrow rim: 2.3 mm from the edge a fine black groove runs all round, also round the corners.",
        "Round every knob, the display and the faders lies a flush field with rounded corners and a fine dark line round it; its grain is coarser.",
        "Fields under the effect knobs end at the ON keys in a straight line.",
    ],
    refs=[
        ("B07", "whole top"),
        ("B08", "whole top"),
        ("B11", "fields, grain and lettering close up"),
        ("B10", "fader fields"),
        ("FLAT", "whole top from above"),
    ],
    build=[
        "Flat plate with one opening for each knob well, key and pad and three fader slots.",
        "Fine groove 0.4 mm wide round the edge.",
        "Fields from the printing list: groove 0.35 mm, coarser grain inside.",
        "Seam at y 207, front strip 0.2 mm higher.",
    ],
    unknown=["whether the fields are separate plates", "true thickness"],
)
P.part(
    "foot_cone",
    "Foot, round cone under the case",
    "foot",
    dict(dia=end(28.3, "at the case", 0.6), h=end(3.0, "bottom of the case to the rubber", 0.4)),
    dims=dict(low_dia=end(22.4, None, 0.6)),
    profile=dict(
        rz=[[0, 0], [10.8, 0], [11.2, 0.3], [14.15, 3.0], [0, 3.0]],
        c="photo",
        src="LEVEL",
        tol=0.4,
        base="lower side, on the rubber",
    ),
    look=dict(type="foot"),
    material="ABS (est)",
    colour="#1c1d1e",
    finish="matt",
    detail=["A flat round cone under each corner, with the rubber disc in its middle."],
    refs=[
        ("LEVEL", "both feet at the right end and at the rear"),
        ("B12", "feet from behind"),
        ("B14", "feet from the front"),
        ("B13", "feet at the right end"),
    ],
    build=["Flat cone, 28.3 mm wide at the case and 22.4 mm below, sides at about 45 degrees.", "Rubber disc below."],
    unknown=["whether it is one piece with the case", "what it looks like from below"],
)
P.part(
    "foot_rubber",
    "Rubber disc of the foot",
    "foot",
    dict(dia=photo(19.6, "LEVEL+B12+B14", "level picture; the two shop photos give 19.4 and 20.0", 0.4), h=end(2.2, None, 0.3)),
    look=dict(type="foot"),
    profile=dict(rz=[[0, 0], [9.4, 0], [9.8, 0.4], [9.8, 2.2], [0, 2.2]], c="photo", src="LEVEL", tol=0.3, base="desk"),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("LEVEL", "width and height"), ("B14", "black disc under the front"), ("B12", "black disc under the rear")],
    build=["Disc with a small bevel."],
    unknown=["whether it has a pattern below"],
)


def symbol(shapes, mid, foot):
    return [
        dict(xy=[[round(mid - a, 2), round(foot - c, 2)] for a, c in o], h=0.06, at=[0, 0, 1.19], colour=WHITE) for o in shapes
    ]  # flat white print; only its height is a drawing aid


def disc(a, c, r, h, col):
    return dict(rz=[[0, 0], [r, 0], [r, h], [0, h]], at=[a, c, 1.2], colour=col)


RZ, EZ, BACK = 31.5 - 12.85, 31.5 - 13.0, 8.2
b = 31.5 - 13.3
SPK = symbol([[[u, b - 2.65], [u + 3.2, b - 2.65], [u + 3.2, b + 2.65], [u, b + 2.65]] for u in (249.6, 253.75)], 253.1, RZ)
for u in (251.2, 255.35):
    a = round(253.1 - u, 2)
    SPK += [
        disc(a, round(RZ - b - 1.55, 2), 0.5, 0.08, "#0b0b0c"),
        disc(a, round(RZ - b - 1.55, 2), 0.3, 0.1, WHITE),
        disc(a, round(RZ - b + 0.75, 2), 1.05, 0.08, "#0b0b0c"),
        disc(a, round(RZ - b + 0.75, 2), 0.82, 0.1, WHITE),
        disc(a, round(RZ - b + 0.75, 2), 0.25, 0.12, "#0b0b0c"),
    ]
b = 31.5 - 13.95
t = round(b - 0.5, 2)
USB_SIGN = symbol(
    [
        [[237.3, t - 0.17], [242.4, t - 0.17], [242.4, t + 0.17], [237.3, t + 0.17]],
        [[237.5, t - 0.5], [237.5, t + 0.5], [236.5, t]],
        [[241.0, t], [240.0, t + 1.1], [239.0, t + 1.1], [239.0, t + 0.8], [239.85, t + 0.8], [240.6, t]],
        [[240.5, t], [239.5, t - 1.1], [238.6, t - 1.1], [238.6, t - 0.8], [239.35, t - 0.8], [240.1, t]],
        [[238.05, t - 1.4], [238.95, t - 1.4], [238.95, t - 0.5], [238.05, t - 0.5]],
    ],
    253.1,
    RZ,
) + [
    disc(round(253.1 - 242.2, 2), round(RZ - t, 2), 0.5, 0.06, WHITE),
    disc(round(253.1 - 239.0, 2), round(RZ - t - 0.95, 2), 0.48, 0.06, WHITE),
]
yc, zc = 34.2, 31.5 - 14.3
ph = [[yc + 3.7 * math.sin(math.radians(a)), zc + 0.5 + 3.7 * math.cos(math.radians(a))] for a in range(-90, 91, 10)] + [
    [yc + 3.0 * math.sin(math.radians(a)), zc + 0.5 + 3.0 * math.cos(math.radians(a))] for a in range(90, -91, -10)
]
PHONES = symbol(
    [
        ph,
        [[yc + 3.7, zc + 0.5], [yc + 3.7, zc - 2.4], [yc + 1.9, zc - 4.1], [yc + 1.5, zc - 4.1], [yc + 1.5, zc + 0.4]],
        [[yc - 3.7, zc + 0.5], [yc - 3.7, zc - 2.4], [yc - 1.9, zc - 4.1], [yc - 1.5, zc - 4.1], [yc - 1.5, zc + 0.4]],
    ],
    35.5,
    EZ,
)


def plate(id, name, w, h, solids, refs, dims, detail):
    P.part(
        id,
        name,
        "panel",
        dict(w=w, hgt=h, h=est(1.2, "thin glossy plate", 0.6)),
        dims=dims,
        profile=dict(
            kind="solids",
            c="photo",
            src="LEVEL+B12",
            tol=0.4,
            base="its back; x right, y down as you look at that wall",
            solids=solids,
        ),
        look=dict(type="panel"),
        material="gloss plastic",
        colour="#0b0b0c",
        finish="high gloss black; the shop unit has a clear protective film on it",
        detail=detail,
        refs=refs,
        build=["Upright plate set back in the slanted opening, sockets and white symbols on it."],
        unknown=["how deep it stands: judged from the slope it meets"],
    )


plate(
    "rear_panel",
    "Glossy socket plate, rear",
    photo(76.5, "B12+LEVEL", "at half height", 0.6),
    end(16.2, None, 0.4),
    [dict(xy=[[-38.8, -8.1], [38.8, -8.1], [37.4, 8.1], [-37.4, 8.1]], h=1.2)] + SPK + USB_SIGN,
    [("B12", "plate with its sockets"), ("LEVEL", "straight view"), ("OREAR", "second unit")],
    dict(
        set_back=photo(7.0, "B12+LEVEL", "the lower edge lies in the 47 degree slope, both pictures agree with this depth", 1.0),
        width_top=end(77.6, None, 0.5),
        width_bottom=end(74.8, None, 0.5),
    ),
    [
        "The opening gets narrower toward the bottom.",
        "White symbols, printed: two speakers and the USB sign. They are thin raised shapes here only because the plate stands 7 mm behind the wall.",
    ],
)
plate(
    "end_panel",
    "Glossy socket plate, right end",
    end(41.6, "at half height", 0.6),
    end(16.0, None, 0.4),
    [dict(xy=[[-21.7, -8.0], [21.7, -8.0], [19.7, 8.0], [-19.7, 8.0]], h=1.2)] + PHONES,
    [("B13", "plate with the socket"), ("LEVEL", "straight view"), ("OEND", "second unit")],
    dict(set_back=est(7.0, "as at the rear", 1.5), width_top=end(43.4, None, 0.5), width_bottom=end(39.3, None, 0.5)),
    ["One gold socket and a white headphones symbol."],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
KREF = [
    ("B11", "close up from above"),
    ("B12", "side outline from behind"),
    ("B14", "side outline from the front"),
    ("LEVEL", "level side outline"),
    ("B07", "height"),
    ("B08", "height"),
]
WHITE_CAP = "#f2f1ef"


def turnings(k, first=0):
    return [round(first + 360 / k * i, 1) for i in range(k)]


POT = [
    [0, -1.6],
    [7.5, -1.6],
    [7.5, -0.1],
    [7.25, 0.7],
    [6.7, 1.4],
    [6.2, 2.0],
    [6.0, 2.8],
    [5.1, 14.2],
    [4.9, 14.8],
    [4.5, 15.05],
    [0, 15.05],
]
P.part(
    "knob",
    "Rotary knob, white cap and pointer",
    "knob",
    dict(
        dia=photo(12.0, "B12+B14+LEVEL", "foot of the body above the skirt", 0.3),
        skirt_dia=photo(15.0, "B11+B12", None, 0.4),
        h=KNOB_TOP,
    ),
    dims=dict(
        opening_dia=photo(17.4, "B11+B12", "round well in the face", 0.2),
        top_dia=photo(10.1, "B12+LEVEL", "black body at the top", 0.3),
        cap_dia=top(8.05, "white disc", 0.15),
        cap_rise=photo(0.9, "B12+B14", "the disc stands above the black body", 0.2),
        pointer_w=photo(2.1, "B11+B12", "white bar", 0.2),
        pointer_foot_above_face=photo(1.9, "B12+B14", None, 0.4),
        pointer_proud=photo(0.9, "B11+B12", "stands out from the side", 0.25),
    ),
    look=dict(type="knob", style="knob_pointer smooth", cap_color=WHITE_CAP, body_color="#1c1d1e", pointer_color=WHITE_CAP),
    material="soft-touch plastic, white plastic insert (est)",
    colour="#1c1d1e",
    finish="matt black, white cap and pointer in one piece",
    profile=dict(
        kind="solids",
        base="top face; it goes down into the well",
        c="photo",
        src="B11+B12+B14+LEVEL",
        tol=0.3,
        solids=[
            dict(rz=POT),
            dict(rz=[[0, 14.9], [4.02, 14.9], [4.02, 15.6], [3.8, 15.9], [0, 16.0]], colour=WHITE_CAP),
            dict(
                pts=[[3.0, 14.9], [3.0, 15.9], [5.75, 15.9], [6.05, 15.5], [6.95, 1.9], [5.6, 1.9], [4.9, 14.9]],
                d=2.1,
                turn=-90,
                colour=WHITE_CAP,
            ),
        ],
    ),
    detail=[
        "Smooth, slightly conical body on a wide soft skirt that sits in the round well.",
        "The white insert is one piece: a disc on top, a bar out to the edge and down the whole side to the skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual for a pot; no scale is printed", 30)),
    mount="push fit on a pot shaft (est)",
    refs=KREF + [("TMIX", "knobs of the mixer")],
    build=[
        "Revolve the outline.",
        "White disc 8 mm wide, 0.9 mm high.",
        "White bar 2.1 mm wide from the disc over the edge and down the side.",
        "Round well 17.4 mm wide in the face, dark inside.",
    ],
    unknown=["shaft bore", "depth of the well"],
)
RIB = [
    dict(pts=[[5.0, 1.2], [8.05, 1.2], [7.2, 13.0], [6.9, 13.4], [5.0, 13.4]], d=1.2, turn=t, round=0.3) for t in turnings(6, 30)
]
P.part(
    "encoder_knob",
    "Push encoder knob, ribbed, white cap",
    "encoder",
    dict(dia=photo(17.5, "LEVEL+B12", "flange at the foot", 0.3), h=KNOB_TOP),
    dims=dict(
        opening_dia=photo(20.6, "B11+B12", "round well, just inside the printed ring", 0.4),
        body_foot_dia=photo(15.6, "LEVEL+B12", None, 0.3),
        top_dia=photo(13.4, "LEVEL+B12", "black body at the top", 0.3),
        cap_dia=top(10.1, "white disc", 0.15),
        cap_rise=photo(0.9, "B12", None, 0.2),
        rib_count=photo(6, "B11+B12+LEVEL", "counted, one every 60 degrees", 0),
        rib_w=photo(1.2, "LEVEL+B12", None, 0.3),
        rib_proud=photo(0.45, "B12+LEVEL", None, 0.2),
        rib_top_below_body_top=photo(1.6, "B12+LEVEL", None, 0.3),
    ),
    look=dict(type="encoder", style="ribbed no_pointer", cap_color=WHITE_CAP, body_color="#1c1d1e", ribs=6),
    material="soft-touch plastic, white plastic insert (est)",
    colour="#1c1d1e",
    finish="matt black, white cap",
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="B11+B12+LEVEL",
        tol=0.35,
        solids=[
            dict(
                rz=[
                    [0, -1.6],
                    [8.75, -1.6],
                    [8.75, 0.3],
                    [8.5, 0.8],
                    [8.0, 1.1],
                    [7.75, 1.7],
                    [6.75, 14.3],
                    [6.45, 14.85],
                    [6.1, 15.05],
                    [0, 15.05],
                ]
            ),
            dict(rz=[[0, 14.9], [5.05, 14.9], [5.05, 15.6], [4.8, 15.9], [0, 16.0]], colour=WHITE_CAP),
        ]
        + RIB,
    ),
    detail=[
        "Six slim upright ribs with round upper ends divide the side into six wide, almost flat fields; the fields run out in soft arcs on the flange.",
        "No pointer.",
    ],
    motion=dict(kind="rotate+press", axis="z", endless=True, travel_mm=est(0.5, "usual push encoder", 0.3)),
    mount="push fit on an encoder shaft (est)",
    refs=KREF + [("TLOOP", "loop knob close up")],
    build=["Revolve the outline.", "Add six ribs with round ends, 0.45 mm proud.", "White disc 10.1 mm wide, 0.9 mm high."],
    unknown=["shaft bore", "steps per turn"],
)


# ---- keys and pads -------------------------------------------------------------------------------------------------------
def rr(w, d, r, n=6):  # rounded outline; r = [rear left, rear right, front right, front left]
    r, L = r if isinstance(r, (list, tuple)) else [r] * 4, []
    for (sx, sy), q, a in zip(((-1, -1), (1, -1), (1, 1), (-1, 1)), r, (180, 270, 0, 90)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            L.append([round(sx * (w / 2 - q) + q * math.cos(t), 3), round(sy * (d / 2 - q) + q * math.sin(t), 3)])
    return L


def key(
    id,
    name,
    w,
    d,
    h,
    r,
    field,
    fr,
    refs,
    light=None,
    fill=INK,
    kind="button",
    style="framed",
    detail=(),
    extra=(),
    colour=MILK,
    gap=0.35,
    **kw,
):
    solids = [dict(inset=[[0, -1.2], [0, h - 0.8], [0.12, h - 0.35], [0.4, h - 0.08], [0.75, h]], w=float(w), d=float(d), r=r)]
    if field:
        solids.append(dict(xy=rr(float(field[0]), float(field[1]), fr), h=0.05, at=[0, 0, h], colour=fill))
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=up(h, "the letters printed on it, on all photos that show them", 0.2)),
        dims=dict(
            opening_w=round(float(w) + 2 * gap, 2),
            opening_d=round(float(d) + 2 * gap, 2),
            opening_corner_r=r + gap,
            corner_r=top(r, "corner seen from above", 0.5),
            gap=top(gap, "dark gap round it", 0.15),
            **(dict(print_w=field[0], print_d=field[1]) if field else {}),
        ),
        profile=dict(
            kind="solids", base="top face; the body goes on below", c="photo", src=S5, tol=0.3, solids=solids + list(extra)
        ),
        look=dict(
            dict(type="performance_pad" if kind == "pad" else "button", style=style, print_color=fill),
            **({"light": light} if light else {}),
        ),
        light=dict(colour=light, where="the milky rim and the letters shine through") if light else None,
        material="milky plastic with a printed top (est)" if colour != "#1f2021" else "plastic",
        colour=colour,
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber dome or tact switch", 0.3)),
        refs=refs,
        detail=list(detail),
        build=["Block with rounded corners and a soft top edge."]
        + (["Printed field on the top, letters left open."] if field else []),
        unknown=["travel", "depth below the face"],
        **kw,
    )


key(
    "pad",
    "Performance pad",
    top(24.35, "at the foot; the fit gives 24.37", 0.15),
    top(24.35, None, 0.25),
    3.2,
    4.6,
    None,
    0,
    [
        ("B09", "16 pads close up"),
        ("B07", "left deck"),
        ("B08", "right deck"),
        ("LEVEL", "side of the front row"),
        ("B14", "front row"),
        ("TPADS", "pads close up, lit"),
        ("B33", "red and blue pads lit"),
        ("OLIT", "all pads lit red"),
    ],
    light=LIT_RED,
    kind="pad",
    colour="#e4e9ee",
    style="plain pad_rgb",
    detail=[
        "All milky white, no print; lit red, blue or purple from below; the light is strongest in the middle and fades toward the edge.",
        "The upper edge is soft: 0.1 mm in at 2.5 mm height, then a round edge of about 0.7 mm. The level picture shows the pads a little higher than the ON keys.",
    ],
)
P.parts["pad"]["size"]["h"] = plain(
    photo(3.2, S5 + "+LEVEL", "edge at 2.5 mm fitted on 1600 edge points, top rounded above it", 0.4)
)
KK = [("B09", "close up"), ("B07", "left deck"), ("B08", "right deck"), ("FLAT", "from above, lit")]
key(
    "key_mode",
    "Pad mode key",
    top(10.6),
    top(23.9, None, 0.3),
    3.0,
    4.2,
    (top(7.4), top(20.8)),
    2.6,
    KK + [("B10", "close up"), ("HERO", "two keys lit blue"), ("OLIT", "SAMPLER lit blue")],
    light=LIT_BLUE,
    detail=["Letters stand on top of each other."],
)
key(
    "key_transport",
    "Transport key, dark field (play / pause)",
    top(24.2, None, 0.25),
    top(15.3, None, 0.3),
    2.6,
    4.4,
    (top(21.2), top(11.9)),
    2.6,
    KK + [("B14", "front side"), ("HERO", "lit"), ("OLIT", "CUE lit")],
    light="#ff4a22",
)
key(
    "key_transport_two",
    "Transport key, red upper part (SYNC, CUE)",
    top(24.2, None, 0.25),
    top(15.3, None, 0.3),
    2.6,
    4.4,
    (top(21.2), top(11.9)),
    2.6,
    KK + [("B14", "front side")],
    light=LIT_BLUE,
    extra=[dict(xy=rr(21.2, 3.8, [2.6, 2.6, 0.01, 0.01]), h=0.03, at=[0, -4.05, 2.645], colour=LIT_RED)],
    detail=["The rear third of the printed field is red and carries the second use."],
    same_as="key_transport",
)
key(
    "key_shift",
    "SHIFT key, all red",
    top(24.2, None, 0.25),
    top(15.3, None, 0.3),
    2.6,
    4.4,
    (top(21.2), top(11.9)),
    2.6,
    KK + [("B14", "front side")],
    light=LIT_RED,
    fill=LIT_RED,
    same_as="key_transport",
)
key(
    "key_cue",
    "Headphone cue key",
    top(24.0, None, 0.25),
    top(10.35, None, 0.25),
    3.05,
    4.0,
    (top(20.9), top(7.5)),
    2.5,
    [
        ("B10", "close up"),
        ("B07", "both keys"),
        ("B08", "both keys"),
        ("TMIX", "mixer"),
        ("OLIT", "both keys lit"),
        ("B33", "lit"),
    ],
    light="#ff3a24",
)
key(
    "key_volume",
    "Headphone volume key, black",
    top(24.0, None, 0.3),
    top(10.4, None, 0.3),
    2.95,
    4.2,
    None,
    0,
    [("B10", "close up"), ("B11", "mixer"), ("B07", "both keys"), ("B08", "both keys")],
    colour="#1f2021",
    style="plain",
    detail=["Solid black, white letters, no light."],
)
key(
    "key_rec",
    "REC key, red",
    top(15.9),
    top(23.9, None, 0.3),
    2.95,
    4.2,
    (top(12.7), top(20.6)),
    2.6,
    [("B11", "close up"), ("B07", "whole top"), ("B08", "whole top"), ("TMIX", "mixer")],
    light=LIT_RED,
    fill=LIT_RED,
    extra=[dict(rz=[[3.85, 2.98], [5.75, 2.98], [5.75, 3.03], [3.85, 3.03], [3.85, 2.98]], at=[0, 0, 0], colour="#cfc4c9")],
    detail=["An open ring in the red print shows the milky body: outer 11.4, inner 7.7 mm; REC stands inside it."],
)
key(
    "key_slip",
    "SLIP key",
    top(15.9),
    top(23.9, None, 0.3),
    2.95,
    4.2,
    (top(12.7), top(20.6)),
    2.6,
    [("B11", "close up"), ("B07", "whole top"), ("B08", "whole top"), ("TMIX", "mixer")],
    light=LIT_BLUE,
    same_as="key_rec",
)
P.part(
    "key_on",
    "Effect ON / MACRO key with its light strip",
    "button",
    dict(w=top(24.3), d=photo(12.2, "B11+FLAT", "key 8.6 plus strip 3.6", 0.3), h=up(2.85, "letters on all photos", 0.2)),
    dims=dict(
        opening_w=25.0,
        opening_d=12.8,
        opening_corner_r=4.7,
        key_d=photo(8.6, "B11+FLAT", None, 0.3),
        strip_d=photo(3.6, "B11+FLAT", None, 0.3),
        strip_h=est(1.6, "clearly lower than the key on the close-up", 0.7),
        front_corner_r=top(4.4, None, 0.5),
        rear_corner_r=top(0.5, "nearly sharp", 0.3),
        print_w=top(20.6),
        print_d=top(5.15),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="B11+B07+B08",
        tol=0.3,
        solids=[
            dict(xy=rr(23.9, 3.7, 0.3), h=2.8, at=[0, -4.25, -1.2]),
            dict(xy=rr(24.3, 8.6, [0.5, 0.5, 4.4, 4.4]), h=3.6, at=[0, 1.8, -1.2]),
            dict(xy=rr(23.5, 7.8, [0.4, 0.4, 4.0, 4.0]), h=0.45, at=[0, 1.8, 2.4]),
            dict(xy=rr(20.6, 5.15, [0.2, 0.2, 2.4, 2.4]), h=0.05, at=[0, 1.75, 2.85], colour=INK),
        ],
    ),
    look=dict(type="button", style="framed", print_color=INK, light="#ff5a1e"),
    light=dict(colour="#ff5a1e", where="rim, letters and the strip behind the key"),
    material="milky plastic with a printed top (est)",
    colour=MILK,
    finish="satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    detail=[
        "Behind the key, lower than it, a flat milky strip joins the knob field; on the three ON keys it carries a small red triangle that points to the key, on MACRO it is empty.",
        "The rear corners are square, the front corners round.",
    ],
    refs=[
        ("B11", "four keys close up"),
        ("B09", "front sides"),
        ("B07", "left deck"),
        ("B08", "right deck"),
        ("FLAT", "from above"),
    ],
    build=[
        "Key with square rear and round front corners.",
        "Lower strip 3.6 mm deep behind it.",
        "Dark print with the letters open.",
    ],
    unknown=["whether strip and key are one piece", "travel"],
)
P.part(
    "key_load",
    "LOAD key, black",
    "button",
    dict(w=top(24.7), d=top(12.9, None, 0.3), h=up(2.95, "letters on all photos", 0.2)),
    dims=dict(
        opening_w=25.3,
        opening_d=13.3,
        opening_corner_r=4.7,
        front_corner_r=top(4.4, None, 0.5),
        front_bevel=top(1.6, "soft slope along the front edge", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="B11+B12",
        tol=0.3,
        solids=[
            dict(xy=rr(24.7, 12.9, [0.4, 0.4, 4.4, 4.4]), h=3.5, at=[0, 0, -1.2]),
            dict(xy=rr(24.1, 12.0, [0.4, 0.4, 4.2, 4.2]), h=0.65, at=[0, -0.2, 2.3]),
        ],
    ),
    look=dict(type="button", style="plain", print_color="#1f2021"),
    material="plastic",
    colour="#1f2021",
    finish="matt",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    detail=[
        "It fills the front half of a rounded square; the rear half is a flush field with the letter A or B. Toward it the key ends in a sharp upright step."
    ],
    refs=[("B11", "both keys close up"), ("B12", "step seen from behind"), ("B07", "whole top"), ("B08", "whole top")],
    build=["Half of a rounded square, sharp at the rear, round in front.", "Soft slope along the front edge."],
    unknown=["travel"],
)

# ---- display and faders --------------------------------------------------------------------------------------------------
P.part(
    "loop_window",
    "Display window LOOP SIZE",
    "display",
    dict(
        w=top(24.4), d=top(36.6, None, 0.3), h=up(0.15, "its letters lie level with the face; the edge catches the light", 0.15)
    ),
    dims=dict(
        corner_r=top(4.6, "only the two corners away from the knob are round", 0.4),
        opening_w=24.7,
        opening_d=36.9,
        opening_corner_r=0.3,
        digit_h=flat(9.3, "seven-segment digit", 0.3),
        digit_w=flat(6.5, "with its slant", 0.4),
        digit_pitch=est(8.7, "only one digit is lit on every picture", 1.0),
        digit_slant_deg=flat(8, None, 2),
    ),
    profile=dict(
        kind="solids",
        base="face",
        c="photo",
        src="B11+FLAT",
        tol=0.3,
        solids=[dict(xy=rr(24.4, 36.6, [4.6, 0.3, 0.3, 4.6]), h=1.35, at=[0, 0, -1.2])],
    ),
    look=dict(type="display", style="seven_segment gloss", light="#ff8a1e"),
    light=dict(colour="#ff8a1e", where="two seven-segment digits behind the dark window"),
    material="clear plastic, black behind",
    colour="#0b0b0c",
    finish="high gloss",
    detail=[
        "Two digits. They show the loop size, the firmware number at the start.",
        "Drawn as on the right deck; on the left deck it is turned by 180 degrees.",
    ],
    refs=[
        ("B11", "right window close up"),
        ("B12", "gloss, seen from behind"),
        ("FLAT", "left window with a lit 4"),
        ("TLOOP", "window close up"),
        ("B33", "lit"),
    ],
    build=["Flat glass with two round and two sharp corners.", "Two orange seven-segment digits behind it."],
    unknown=["exact place of the left digit"],
)
P.part(
    "window_ledge",
    "Ledge between display and knob field",
    "strip",
    dict(w=top(2.4), d=top(36.4, None, 0.4), h=est(0.1, "glossy narrow strip, almost level", 0.3)),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin, one bright edge",
    refs=[("B11", "narrow strip beside the window"), ("FLAT", "same on the left deck"), ("B12", "seen from behind")],
    build=["Narrow strip along the straight side of the window."],
    unknown=["whether it belongs to the window"],
)
CAPN = [
    [-6.6, 1.0],
    [6.6, 1.0],
    [6.6, 2.4],
    [6.1, 3.1],
    [5.2, 4.1],
    [4.5, 5.2],
    [4.1, 6.4],
    [3.9, 7.6],
    [3.28, 14.2],
    [2.9, 14.6],
    [-2.9, 14.6],
    [-3.28, 14.2],
    [-3.9, 7.6],
    [-4.1, 6.4],
    [-4.5, 5.2],
    [-5.2, 4.1],
    [-6.1, 3.1],
    [-6.6, 2.4],
]
CAPW = [[-8.6, 1.0], [8.6, 1.0], [8.22, 13.7], [7.4, 14.6], [-7.4, 14.6], [-8.22, 13.7]]
XREF = "B07+B08+B10+B14"
P.part(
    "fader_cap",
    "Fader cap, black with a white band",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.2, XREF, "at the foot; 16.4 at the top", 0.2),
            d=photo(13.2, XREF, "at the foot", 0.2),
            h=photo(14.6, XREF, "top edge, met by two photos", 0.2),
            color="#1c1d1e",
            finish="matt",
            line=True,
            line_color=WHITE_CAP,
        )
    ),
    look=dict(type="channel_fader", cap_shape="fin"),
    dims=dict(
        top_w=photo(16.4, XREF, None, 0.2),
        top_d=photo(6.5, XREF, None, 0.2),
        band_w=photo(4.2, XREF, "white band", 0.15),
        foot_above_face=photo(1.0, XREF, "gap below the cap", 0.2),
        foot_edge_h=photo(1.4, XREF, "upright edge of the foot", 0.3),
        top_hollow=photo(0.4, "B10+B14", "the band is slightly hollow across", 0.2),
        stem_w=est(2.0, "fits the 2.3 mm slot", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="face of the panel",
        c="photo",
        src=XREF,
        tol=0.25,
        solids=[
            dict(side=CAPN, w=20, within=dict(pts=CAPW, d=20)),
            dict(
                pts=[[-8.66, 1.0], [8.66, 1.0], [8.28, 13.75], [7.45, 14.66], [-7.45, 14.66], [-8.28, 13.75]],
                d=4.2,
                colour=WHITE_CAP,
            ),
            dict(box=[2.0, 5, 5], at=[0, 0, -3.5]),
        ],
    ),
    material="ABS (est)",
    colour="#1c1d1e",
    finish="matt black, glossy white band",
    detail=[
        "Tall fin with a wide foot: from the foot the sides swing up in a hollow curve and then rise almost upright.",
        "The white band is an insert that runs over the top and down both ends. It is slightly hollow across, so its ends show two small horns.",
        "The crossfader has the same cap, turned by 90 degrees.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=photo(41.8, "B10+FLAT", "length of the scale", 0.3)),
    mount="push fit on a fader lever (est)",
    refs=[
        ("B10", "channel cap and crossfader cap close up"),
        ("B07", "three caps"),
        ("B08", "three caps"),
        ("B14", "crossfader cap from the front"),
        ("LEVEL", "side outlines"),
        ("B12", "long side"),
    ],
    build=[
        "Pull the side outline along the length, taper both ends by 0.4 mm.",
        "White band 4.2 mm wide over the top and both ends.",
        "Black stem into the slot.",
    ],
    unknown=["shape of the lever"],
)


# ---- sockets -------------------------------------------------------------------------------------------------------------
def sunk(L):
    return [
        dict(q, at=[(q.get("at") or [0, 0, 0])[0], (q.get("at") or [0, 0, 0])[1], round((q.get("at") or [0, 0, 0])[2] - 7.0, 2)])
        for q in L
    ]  # everything stands on the glossy plate, 7 mm behind the wall


WALLQ = dict(kind="solids", c="photo", src="LEVEL+B12+B13", tol=0.4, base="outer plane of the wall; the glossy plate lies at -7")
for id, name, col in (("rca_red", "RCA socket, red", "#d3324a"), ("rca_white", "RCA socket, white", "#f1f1ef")):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(8.5, "LEVEL+B12", "outer ring", 0.3),
            protrude=est(0, "the barrels end about level with the wall: they do not show on the photos from above", 1.0),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_len=est(6.8, "from the glossy plate to about the wall", 1.5),
            insert_dia=end(5.8, None, 0.3),
            bore_dia=end(3.2, "standard 3.2 mm pin", 0.3),
        ),
        profile=dict(
            **WALLQ,
            solids=sunk(
                [
                    dict(rz=[[1.6, 0], [3.0, 0], [3.0, 6.5], [1.6, 6.5], [1.6, 0]], colour=col),
                    dict(rz=[[3.0, 0], [4.25, 0], [4.25, 6.5], [4.0, 6.8], [3.0, 6.8], [3.0, 0]], colour="#d9dadb", metal=True),
                    dict(cyl=[3.2, 1.0], colour="#8a7430"),
                ]
            ),
        ),
        material="metal barrel, plastic insert",
        colour="#d9dadb",
        finish="bright barrel, glossy coloured insert",
        standard="rca_jack_pcb_single_kycon_klpx",
        refs=[("B12", "both sockets with the screw"), ("LEVEL", "straight view"), ("OREAR", "second unit"), ("M9", "number 8")],
        detail=["Speaker output 1-2. Black collar at the foot of each barrel, one screw between the two."],
        build=["Barrel 8.7 mm wide with a coloured insert, bore 3.2 mm."],
        unknown=["how far the barrel stands out"],
    )
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=end(5.0, None, 0.4), h=est(1.6, "round head", 0.6)),
    look=dict(type="screw"),
    profile=dict(
        **WALLQ,
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.4, 0.7], [1.6, 1.4], [0, 1.6]]),
            dict(box=[2.8, 0.6, 2], at=[0, 0, 0.8], turn=20, cut=True),
            dict(box=[0.6, 2.8, 2], at=[0, 0, 0.8], turn=20, cut=True),
        ],
    ),
    material="black steel",
    colour="#1a1a1b",
    finish="satin",
    refs=[("B12", "cross-head screw"), ("LEVEL", "straight view")],
    build=["Round head with a cross."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.2, "B12+LEVEL", "bright frame", 0.3),
        hgt=photo(10.9, "B12+LEVEL", "bright frame", 0.3),
        protrude=est(0, "it lies 7 mm behind the wall, about level with the glossy plate", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_inside_w=end(8.5, "dark opening", 0.4),
        opening_inside_h=end(7.8, "dark opening", 0.4),
        corner_cut=end(1.7, "both upper corners", 0.3),
        tongue_w=end(5.6, None, 0.4),
        tongue_h=end(3.2, None, 0.4),
    ),
    profile=dict(
        **WALLQ,
        solids=sunk(
            [
                dict(box=[12.2, 10.9, 0.4], r=0.3),
                dict(
                    xy=[[-4.25, 3.9], [4.25, 3.9], [4.25, -2.2], [2.55, -3.9], [-2.55, -3.9], [-4.25, -2.2]],
                    h=0.04,
                    at=[0, 0, 0.4],
                    colour="#111112",
                ),
                dict(box=[5.6, 3.2, 0.05], at=[0, 0.2, 0.42], colour="#2a2a2b"),
            ]
        ),
    ),
    material="steel shell, black tongue",
    colour="#c9c6bf",
    finish="bright shell, dark inside",
    standard="usb_b_receptacle",
    refs=[("B12", "socket close up"), ("LEVEL", "straight view"), ("OREAR", "second unit"), ("M9", "number 9")],
    build=["Shared USB-B socket with a bright frame, cut corners up."],
    unknown=["depth"],
)
P.part(
    "phones_jack",
    "Headphone socket 6.35 mm, gold",
    "socket",
    dict(
        dia=photo(9.4, "LEVEL+B13", "gold ring", 0.4),
        protrude=est(0, "a ring 1 mm high on the glossy plate, 7 mm behind the wall", 0.5),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bore_dia=end(6.2, "6.35 mm plug", 0.3), black_collar_dia=end(10.9, None, 0.4)),
    profile=dict(
        **WALLQ,
        solids=sunk(
            [
                dict(
                    rz=[[4.6, 0], [5.45, 0], [5.45, 0.3], [4.6, 0.3], [4.6, 0]],
                    colour="#050506",
                ),
                dict(rz=[[3.15, 0], [4.6, 0], [4.6, 0.7], [4.2, 1.0], [3.4, 1.0], [3.15, 0.7], [3.15, 0]]),
                dict(cyl=[6.3, 0.05], colour="#0a0806"),
            ]
        ),
    ),
    material="brass, gold plated (est)",
    colour="#d8b46a",
    finish="polished gold",
    standard="jack_6_35",
    refs=[
        ("B13", "socket on the right end"),
        ("LEVEL", "straight view"),
        ("OEND", "second unit"),
        ("M10", "headphones, output 3-4"),
    ],
    build=["Gold ring, bore 6.35 mm, narrow black collar."],
    unknown=["depth"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("bottom_case", "body", fw / 2, fd / 2, FOOT)
P.place("top_cover", "cover", fw / 2, fd / 2, H - 2.0)
for i, x in (("left", 31.6), ("right", 323.4)):
    for j, y in (("rear", 29.3), ("front", 208.7)):
        P.place(
            "foot_rubber",
            f"foot_{j}_{i}",
            photo(x, "B12+B14", "rim of the rubber disc on the desk, fitted in two photos", 0.5),
            photo(y, "B12+B14", "as x", 0.5),
            0,
            parent="body",
        )
        P.place(
            "foot_cone",
            f"foot_cone_{j}_{i}",
            photo(x, "B12+B14", "rim of the rubber disc on the desk, fitted in two photos", 0.5),
            photo(y, "B12+B14", "as x", 0.5),
            2.2,
            parent="body",
        )
P.place("rear_panel", "rear.panel", 253.1, BACK, RZ, face="rear")
P.place("end_panel", "right.panel", fw - BACK, 35.5, EZ, face="right")
P.place("rca_screw", "rear.rca_screw", photo(271.0, "LEVEL+B12", None, 0.4), BACK - 1.2, 31.5 - 12.95, face="rear")
rear = lambda part, id, x, h, name, **k: P.put(
    part, id, (photo(x, "LEVEL+B12", None, 0.4), end(round(31.5 + h, 2), None, 0.3)), "rear", name, face="rear", **k
)
rear("rca_red", "rear.speakers_r", 278.6, -13.4, "Speakers, right (output 2)", style="rca_red", manual_ref="8")
rear("rca_white", "rear.speakers_l", 263.8, -13.4, "Speakers, left (output 1)", style="rca_white", manual_ref="8")
rear("usb_b", "rear.usb", 228.2, -14.05, "USB", manual_ref="9")
P.put(
    "phones_jack",
    "right.headphones",
    (photo(45.6, "LEVEL+B13", None, 0.4), photo(31.5 - 13.7, "LEVEL+B13", None, 0.4)),
    "right",
    "Headphones (output 3-4)",
    face="right",
    manual_ref="10",
)

COL, DD = [22.95, 50.0, 77.02, 104.05], 227.95  # columns of the left deck; the right deck lies this far to the right
ROW = [109.6, 136.55, 163.5, 190.5]  # rows of pads and mode keys on the photos (before YS)
for s, dx, enc, filt, mode, turn, ldx, ref in (
    ("deck_left", 0.0, 22.95, 90.5, 129.3, 180, -1, "A"),
    ("deck_right", DD, 332.05, 264.5, 225.65, 0, 1, "B"),
):
    X = lambda x: top(round(x + dx, 2), None, 0.15)
    P.put(
        "encoder_knob",
        f"{s}.loop",
        (top(enc), yy(28.4)),
        s,
        "Loop size, push: loop on; with SHIFT tempo, push: reset",
        label="SIZE/ADJUST",
        sublabel="ACTIVE/RESET",
        group_label="LOOP/TEMPO",
        manual_ref="4",
    )
    P.put(
        "encoder_knob",
        f"{s}.filter",
        (top(filt), yy(28.35)),
        s,
        "Filter, push: on / off; with SHIFT move in the track",
        label="FILTER/MOVE",
        manual_ref="4",
    )
    P.put(
        "loop_window",
        f"{s}.display",
        (top(177.5 + ldx * 127.45), yy(28.4)),
        s,
        "Loop size",
        label="LOOP SIZE",
        rot_deg=(0 if ldx > 0 else 180),
        manual_ref="4",
    )
    P.place("window_ledge", f"{s}.window_ledge", top(177.5 + ldx * 140.85), yy(28.4), H - 0.02, parent=f"{s}.display")
    for i in range(4):
        P.put(
            "knob",
            f"{s}.fx{i + 1}" if i < 3 else f"{s}.dry_wet",
            (X(COL[i]), yy(65.6)),
            s,
            f"Effect {i + 1} amount" if i < 3 else "Dry / wet of all effects",
            label="DRY/WET" if i == 3 else "FX AMOUNT" if i == 1 else None,
            manual_ref="3",
        )
        P.put(
            "key_on",
            f"{s}.fx_on{i + 1}" if i < 3 else f"{s}.macro",
            (X(COL[i]), yy(84.0)),
            s,
            f"Effect {i + 1} on / off" if i < 3 else "Macro: one knob for several effects",
            cap_text="ON" if i < 3 else "MACRO",
            cap_text_mm=[4.7, 2.75] if i < 3 else [12.35, 2.75],
            cap_text_color=GREY,
            manual_ref="3",
        )
        for r in range(4):
            P.put(
                "pad",
                f"{s}.pad{r * 4 + i + 1}",
                (X(COL[i]), yy(ROW[r])),
                s,
                f"Pad {r * 4 + i + 1}",
                group_label="PERFORMANCE",
                photo_state="off",
                manual_ref="2",
            )
        P.put(
            ("key_shift", "key_transport_two", "key_transport_two", "key_transport")[i],
            f'{s}.{("shift", "sync", "cue", "play")[i]}',
            (X(COL[i]), yy(219.1)),
            s,
            ("Shift", "Sync, with SHIFT: tempo master", "Cue, with SHIFT: back to the start", "Play / pause")[i],
            **(
                dict(cap_icon="play_pause", cap_text_mm=[11.2, 5.1])
                if i == 3
                else dict(cap_text=("SHIFT", "SYNC", "CUE")[i], cap_text_mm=([15, 4.1], [13.3, 4.0], [9.95, 3.95])[i])
            ),
            **({"sublabel": "MASTER"} if i == 1 else {}),
            cap_text_color=GREY,
            manual_ref="1",
        )
    for r, (t, long) in enumerate((("HOT CUE", 15.5), ("LOOP", 9.7), ("SLICER", 15.0), ("SAMPLER", 17.7))):
        P.put(
            "key_mode",
            f'{s}.mode_{t.lower().replace(" ", "_")}',
            (top(mode), yy(ROW[r])),
            s,
            f"Pads: {t.lower()}",
            cap_text="\n".join(t.replace(" ", "")),
            cap_text_mm=[1.5, long],
            cap_text_color=GREY,
            manual_ref="7",
        )
for c, x, fx, fy, lx in (("a", 154.5, 154.45, 160.2, 150.5), ("b", 200.45, 200.3, 173.9, 204.4)):
    n = c.upper()
    P.put(
        "key_load",
        f"mixer.load_{c}",
        (top(lx), yy(27.75)),
        "mixer",
        f"Load on deck {n}",
        cap_text="LOAD",
        cap_text_mm=[9.15, 3.0],
        cap_text_color=WHITE,
        group_label=n,
        manual_ref="5",
    )
    for r, t in enumerate(("HIGH", "MID", "LOW")):
        P.put(
            "knob",
            f"mixer.{t.lower()}_{c}",
            (top(x), yy((51.15, 78.0, 104.85)[r])),
            "mixer",
            f"{t.title()}, deck {n}",
            label=t,
            manual_ref="6",
        )
    P.put(
        "key_volume",
        f'mixer.phones_{"down" if c == "a" else "up"}',
        (top(x), yy(124.7)),
        "mixer",
        "Headphone volume " + ("down" if c == "a" else "up"),
        cap_text="VOL " + ("-" if c == "a" else "+"),
        cap_text_mm=[9.4, 2.95],
        cap_text_color=WHITE,
        manual_ref="6",
    )
    P.put(
        "key_cue",
        f"mixer.cue_{c}",
        (top(x), yy(139.2)),
        "mixer",
        f"Hear deck {n} in the headphones",
        cap_icon="headphones",
        cap_text_mm=[4.45, 4.9],
        cap_text_color=GREY,
        manual_ref="6",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (top(fx), photo(round(fy * YS, 1), "B07+B08", "where it stands on the photos", 0.4)),
        "mixer",
        f"Volume, deck {n}",
        slot=dict(x=top(fx), y0=yy(156.9), y1=yy(199.0), w=top(2.3)),
        manual_ref="6",
    )
P.put(
    "encoder_knob",
    "mixer.browse",
    (top(177.55), yy(21.7)),
    "mixer",
    "Browse, push: open; with SHIFT main volume",
    label="BROWSE/MAIN",
    manual_ref="5",
)
P.put(
    "key_rec",
    "mixer.rec",
    (top(177.5), yy(51.3)),
    "mixer",
    "Record the mix",
    cap_text="REC",
    cap_text_mm=[6.1, 2.5],
    manual_ref="6",
)
P.put(
    "key_slip",
    "mixer.slip",
    (top(177.5), yy(78.2)),
    "mixer",
    "Slip mode",
    cap_text="SLIP",
    cap_text_mm=[7.7, 2.75],
    cap_text_color=GREY,
    manual_ref="6",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (top(177.4), yy(219.0)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=photo(13.2, XREF, None, 0.2),
        d=photo(17.2, XREF, None, 0.2),
        h=photo(14.6, XREF, None, 0.2),
        color="#1c1d1e",
        finish="matt",
        line=True,
        line_color=WHITE_CAP,
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=yy(218.55), x0=top(156.7), x1=top(198.7), w=top(2.3)),
    manual_ref="6",
)


# ---- printing ------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, color=WHITE, src=S5, **k):
    P.print(
        "printed_text",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        text=t,
        size_mm=round(k.pop("cap", y1 - y0), 2),
        color=color,
        **k,
    )


def lines(L, mm=0.4, color=WHITE, src=S5, **k):
    xs = [a for q in L for a in (q[0], q[2])]
    ys = [a for q in L for a in (q[1], q[3])]
    P.print(
        "printed_lines",
        [min(xs), min(ys), max(xs), max(ys)],
        src,
        points=[[round(v, 2) for v in q] for q in L],
        line_mm=mm,
        color=color,
        **k,
    )


def ring_line(
    x0, y0, x1, y1, r, mm, color, note
):  # closed line with its own radius at each corner: rear left, rear right, front right, front left
    q = [[round(a + (x0 + x1) / 2, 2), round(b + (y0 + y1) / 2, 2)] for a, b in rr(x1 - x0, y1 - y0, r)]
    P.print(
        "printed_path",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        S5,
        points=q + q[:1],
        line_mm=mm,
        color=color,
        note=note,
    )


def field(x0, y0, x1, y1, r=4.6, note="flush field with a coarser grain"):
    q = r if isinstance(r, list) else [r] * 4
    o = [[round(a + (x0 + x1) / 2, 2), round(b + (y0 + y1) / 2, 2)] for a, b in rr(x1 - x0, y1 - y0, q)]
    P.print(
        "printed_icon",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        S5,
        icon="field, no sign: " + note,
        outlines=[o],
        color="#2d2e30",
        corner_r=q,
    )
    ring_line(x0, y0, x1, y1, q, 0.35, "#121213", "fine dark groove round the field")


def shape(what, outlines, color, src=S5, **k):
    xs = [p[0] for o in outlines for p in o]
    ys = [p[1] for o in outlines for p in o]
    P.print(
        "printed_icon",
        [round(min(xs), 2), round(min(ys), 2), round(max(xs), 2), round(max(ys), 2)],
        src,
        icon=what,
        outlines=[[[round(a, 2), round(b, 2)] for a, b in o] for o in outlines],
        color=color,
        **k,
    )


def phones(x, y, w, h, color, **k):  # headphones sign: a band and two pads
    r, t, m = w / 2, 0.085 * w, y - h / 2 + w / 2
    arc = [[x + r * math.sin(math.radians(a)), m - r * math.cos(math.radians(a))] for a in range(-90, 91, 10)]
    inner = [
        [x + (r - 1.6 * t) * math.sin(math.radians(a)), m - (r - 1.6 * t) * math.cos(math.radians(a))]
        for a in range(90, -91, -10)
    ]
    pad = lambda q: [
        [x + q * r, m],
        [x + q * r, y + h / 2 - 0.22 * w],
        [x + q * (r - 0.1 * w), y + h / 2 - 0.06 * w],
        [x + q * 0.29 * w, y + h / 2],
        [x + q * 0.21 * w, y + h / 2],
        [x + q * 0.21 * w, m + 0.02 * w],
        [x + q * 0.3 * w, m + 0.02 * w],
        [x + q * 0.36 * w, m - 0.05 * w],
    ]
    shape("headphones", [arc + inner, pad(1), pad(-1)], color, **k)


# fields
for q in (-1, 1):
    m = lambda a: 177.5 + q * a
    bx = lambda a, b: sorted((m(a), m(b)))
    x0, x1 = bx(61.0, 113.2)
    field(x0, 10.0, x1, 46.8)  # filter
    x0, x1 = bx(142.3, 167.2)
    field(
        x0,
        10.2,
        x1,
        46.8,
        [4.6, 0.3, 0.3, 4.6] if q < 0 else [0.3, 4.6, 4.6, 0.3],
        note="knob field beside the display: the two corners on the display side are square",
    )
    x0, x1 = bx(14.6, 39.4)
    field(
        x0,
        9.75,
        x1,
        21.3,
        [4.6, 4.6, 0.3, 0.3],
        note="flush field A or B; its front corners are square, the LOAD key goes on from there",
    )
for x in COL + [c + DD for c in COL]:
    field(
        x - 12.35,
        53.35,
        x + 12.35,
        78.15,
        [4.6, 4.6, 0.3, 0.3],
        note="knob field; its front corners are square and end at the light strip",
    )
for x in (154.5, 200.45):
    for y in (51.35, 78.4, 105.3):
        field(x - 12.4, y - 12.4, x + 12.4, y + 12.4)
    field(x - 12.4, 152.45, x + 12.4, 204.0)
field(165.3, 9.7, 189.8, 34.3)
ring_line(2.3, 2.3, 352.7, 235.7, 8.4, 0.4, "#0b0b0c", "groove that parts the rim from the face")
lines([(0.4, 207.0, 354.6, 207.0)], 0.3, "#0b0b0c", note="seam of the front strip")
# words
for t, L in (
    ("LOOP/", [(28.05, 6.95, 35.5, 9.35), (310.1, 7.1, 317.55, 9.5)]),
    ("FILTER/", [(81.65, 6.6, 90.95, 8.95), (256.2, 6.65, 264.5, 8.85)]),
    ("ACTIVE/", [(12.15, 41.2, 23.55, 44.05), (321.0, 41.35, 332.5, 44.3)]),
    ("SIZE/", [(13.2, 14.1, 20.8, 16.9), (322.1, 14.0, 329.7, 16.85)]),
    ("LOOP SIZE", [(42.3, 13.2, 56.75, 15.8), (298.15, 13.1, 312.6, 15.75)]),
    ("FX AMOUNT", [(42.5, 50.05, 56.7, 52.1), (270.5, 50.2, 284.7, 52.2)]),
    ("DRY/WET", [(97.85, 49.9, 109.1, 52.2), (325.85, 50.4, 337.1, 52.65)]),
    ("PERFORMANCE", [(53.8, 93.9, 72.4, 95.95), (281.55, 94.15, 300.2, 96.2)]),
):
    for q in L:
        say(
            t,
            *q,
            **({"on": ("deck_left" if q[0] < 177 else "deck_right") + ".display", "level": 0.16} if t == "LOOP SIZE" else {}),
        )
for t, L in (
    ("TEMPO", [(36.4, 7.05, 44.65, 9.1), (318.15, 7.2, 326.6, 9.35)]),
    ("MOVE", [(91.8, 6.75, 98.35, 8.75), (266.2, 6.85, 272.8, 8.85)]),
    ("RESET", [(24.15, 41.2, 33.35, 43.8), (333.2, 41.35, 342.4, 43.95)]),
    ("ADJUST", [(21.4, 14.15, 32.6, 16.7), (330.3, 14.05, 341.5, 16.6)]),
):
    for q in L:
        say(
            t,
            *q,
            color=RED,
            **(
                dict(note="partly behind the knob on the photos: right end taken from the straight maker picture")
                if t == "ADJUST"
                else {}
            ),
        )
say("BROWSE/", 168.65, 6.1, 180.2, 8.35)
say("MAIN", 180.85, 6.4, 187.1, 8.2, RED)
say("A", 149.5, 14.3, 151.9, 17.15)
say("B", 203.5, 14.2, 205.6, 17.2)
for i, (t, a, b) in enumerate((("HIGH", 151.8, 157.55), ("MID", 152.5, 156.9), ("LOW", 152.2, 157.35))):
    for dx in (0, 45.95):
        say(t, a + dx, (60.65, 87.5, 114.55)[i], b + dx, (62.65, 89.5, 116.6)[i])
say("LOAD", 146.05, 26.55, 155.2, 29.55, level=2.95)
say("LOAD", 199.9, 26.7, 209.05, 29.7, level=2.95)
say("VOL -", 150.7, 123.8, 159.8, 126.7, level=2.95)
say("VOL +", 196.25, 123.85, 205.9, 126.75, level=2.95)
phones(177.65, 125.05, 7.35, 8.1, WHITE)
P.brand([172.7, 172.9, 182.8, 184.0], S5, "maker logo: a round sun-like sign")
P.brand([125.4, 214.0, 148.05, 224.6], S5, "maker name")
P.brand([212.55, 211.05, 228.6, 227.2], S5, "model sign in a square frame")
# rings
RL = "measured on the solved photos, both decks agree within 0.1 mm"
for x in (90.52, 264.48):
    P.print(
        "printed_arc",
        [x - 14.7, 13.8, x + 14.7, 43.2],
        S5,
        centre=[x, 28.5],
        r_outer=12.35,
        arcs=[dict(a0=200, a1=519, w0=0.55, w1=0.55)],
        color="#d9dbdc",
        note="closed inner edge of the filter ring, open in front; " + RL,
    )
    P.print(
        "printed_ticks",
        [x - 14.7, 13.8, x + 14.7, 43.2],
        S5,
        centre=[x, 28.5],
        r0=12.3,
        r1=14.7,
        marks=[[round((200.4 + 4.43 * i) % 360, 2), 0.78] for i in range(72)],
        color="#d9dbdc",
        note="72 teeth, one every 4.43 degrees, 0.78 mm wide with dark gaps of 0.35 mm",
    )
    P.print(
        "printed_arc_text",
        [x - 4.6, 40.6, x + 4.6, 43.3],
        S5,
        text="ON/OFF",
        centre=[x, 28.5],
        r_mm=13.55,
        from_deg=197,
        to_deg=163,
        size_mm=1.85,
        color=WHITE,
        reads="from outside",
    )
for x, s in ((22.97, 1), (332.03, 1)):
    P.print(
        "printed_arc",
        [x - 11.4, 17.25, x + 11.4, 40.05],
        S5,
        centre=[x, 28.65],
        r_outer=11.38,
        arcs=[dict(a0=0, a1=360, w0=0.78, w1=0.78)],
        color=RED,
        note="red ring; " + RL,
    )
    pt = lambda a, r: [x + r * math.sin(math.radians(a)), 28.65 - r * math.cos(math.radians(a))]
    shape(
        "arrow head on the ring, turning clockwise",
        [[pt(119, 10.8), pt(118.5, 12.7), pt(125, 12.1), pt(134, 11.1), pt(134, 10.8)]],
        RED,
    )
P.print(
    "printed_arc",
    [166.25, 10.45, 188.85, 33.05],
    S5,
    centre=[177.6, 21.75],
    r_outer=11.27,
    arcs=[dict(a0=0, a1=360, w0=0.67, w1=0.67)],
    color=WHITE,
    note="white ring round the browse knob",
)
# scales
for x in (154.5, 200.45):
    for i in range(9):
        y = 157.35 + 5.225 * i
        a = 10.15 if i % 4 == 0 else 7.2
        lines(
            [(x - a, y, x - 2.15, y), (x + 2.4, y, x + a + 0.1, y)],
            0.55,
            note="scale of the volume fader: first, middle and last line longer",
        )
xs = [156.85 + 5.22 * i for i in range(9)]
for i, x in enumerate(xs):
    a = i % 4 == 0
    lines(
        [(x, 210.0 if a else 212.6, x, 217.0), (x, 221.6, x, 228.7 if a else 226.1)],
        0.55,
        note="scale of the crossfader: first, middle and last line longer",
    )
# letters on the keys
for dx, a in ((0, 0), (DD, 0)):
    for i in range(3):
        c = COL[i] + dx
        say("ON", c - 2.35, 84.85, c + 2.35, 87.6, GREY, level=2.9)
        shape("triangle pointing to the key", [[(c - 1.5, 79.4), (c + 1.5, 79.4), (c, 81.0)]], RED, level=1.62)
    c = COL[3] + dx
    say("MACRO", c - 6.2, 84.95, c + 6.15, 87.7, GREY, level=2.9)
    c = COL[0] + dx
    say("SHIFT", c - 7.5, 219.65, c + 7.45, 223.75, "#b9a9aa", level=2.66)
    c = COL[1] + dx
    say("MASTER", c - 6.2, 214.3, c + 5.5, 216.6, "#b9a9aa", level=2.68)
    say("SYNC", c - 6.95, 219.55, c + 6.4, 223.55, GREY, level=2.66)
    c = COL[2] + dx
    say("CUE", c - 5.35, 219.65, c + 4.65, 223.6, GREY, level=2.66)
    shape(
        "back to the start: bar and triangle",
        [
            [(c - 2.35, 214.3), (c - 1.8, 214.3), (c - 1.8, 216.3), (c - 2.35, 216.3)],
            [(c - 1.4, 215.3), (c + 1.65, 214.3), (c + 1.65, 216.3)],
        ],
        "#b9a9aa",
        level=2.68,
    )
    c = COL[3] + dx
    shape(
        "play / pause: two bars and a triangle",
        [
            [(c - 6.15, 217.1), (c - 4.75, 217.1), (c - 4.75, 222.25), (c - 6.15, 222.25)],
            [(c - 4.0, 217.1), (c - 2.6, 217.1), (c - 2.6, 222.25), (c - 4.0, 222.25)],
            [(c - 1.7, 217.1), (c + 5.0, 219.65), (c - 1.7, 222.25)],
        ],
        GREY,
        level=2.66,
        text="play / pause",
    )
for x in (129.33, 225.6):
    for word, ys, h in (
        ("HOTCUE", (103.3, 105.75, 108.3, 111.8, 114.3, 116.8), 2.0),
        ("LOOP", (133.0, 135.5, 138.0, 140.65), 1.95),
        ("SLICER", (157.55, 160.1, 162.7, 165.3, 167.9, 170.5), 1.95),
        ("SAMPLER", (183.3, 185.9, 188.5, 191.1, 193.7, 196.3, 198.9), 1.95),
    ):
        for ch, y in zip(word, ys):
            w = 0.35 if ch == "I" else 1.8 if ch == "M" else 1.5
            say(
                ch,
                x - w / 2,
                y - h / 2,
                x + w / 2,
                y + h / 2,
                GREY,
                level=3.06,
                note=f"letter of the word {word}, the letters stand on top of each other",
            )
phones(154.33, 139.45, 4.45, 4.95, GREY, level=3.11)
phones(200.27, 139.35, 4.45, 4.95, GREY, level=3.11)
say("REC", 174.45, 50.25, 180.45, 52.65, "#d9b9bb", level=3.01)
say("SLIP", 173.6, 76.95, 181.3, 79.65, GREY, level=3.01)


# an example number on the left display
def seven(x, y, on, h=9.3, w=5.2, sl=0.14):  # x, y = middle of the digit
    a = lambda u, v: (x + u * w / 2 - v * h / 2 * sl, y + v * h / 2)
    seg = dict(
        a=((-0.8, -1), (0.8, -1)),
        b=((1, -0.9), (1, -0.1)),
        c=((1, 0.1), (1, 0.9)),
        d=((-0.8, 1), (0.8, 1)),
        e=((-1, 0.1), (-1, 0.9)),
        f=((-1, -0.9), (-1, -0.1)),
        g=((-0.8, 0), (0.8, 0)),
    )
    return [(*a(*seg[k][0]), *a(*seg[k][1])) for k in on]


for q, s in ((54.8, "deck_left"), (310.7, "deck_right")):
    lines(
        seven(q, 29.2, "bcfg"),
        0.95,
        "#ff8a1e",
        "FLAT",
        level=0.17,
        on=f"{s}.display",
        note="lit example: the number 4, seven-segment digit. Dark when the unit is off",
    )
# walls: heights above the desk
hz = lambda a, b: (round(31.5 + a, 2), round(31.5 + b, 2))


def side(face, x0, x1, a, b, src, what):
    lo, hi = hz(b, a)
    P.brand([x0, lo, x1, hi], src, what, face=face)


side("front", 142.2, 213.6, -2.8, -12.0, "B14", "model sign and model name")
side("front", 23.6, 33.4, -1.9, -12.0, "B14", "maker logo")
side("rear", 131.3, 202.6, -1.5, -11.7, "LEVEL+B12", "model sign and model name")
side("rear", 19.0, 47.8, -2.3, -10.6, "LEVEL+B12", "software logo")
side("rear", 326.9, 336.9, -1.7, -11.7, "LEVEL+B12", "maker logo")
side("right", 83.8, 155.1, -1.6, -11.3, "LEVEL+B13", "model sign and model name")
side("right", 210.2, 220.1, -1.7, -11.6, "LEVEL+B13", "maker logo")
side("left", 84.0, 149.5, -1.5, -11.5, "HERO", "model sign and model name")
side("left", 28.5, 38.5, -1.7, -11.7, "HERO", "maker logo")

# ---- proof and words -----------------------------------------------------------------------------------------------------
LENS = " The picture used is our own copy without lens bend; heights count from the desk."
for k, n in (
    ("B07", "whole top from the front left above."),
    ("B08", "whole top from the front right above."),
    ("B09", "right deck."),
    ("B10", "faders."),
    ("B11", "knobs of the right deck."),
    ("B12", "rear."),
    ("B14", "front."),
    ("HERO", "maker picture; its labels are pasted in and lie up to 1.9 mm off."),
):
    P.camera_file(k + "_LF", f"work/cam-{k.lower()}.json", note=n[0].upper() + n[1:] + LENS)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="The maker picture is put together from several shots: rows and labels are off by up to 1 mm against the shop unit, and high pieces lean outward. The places of this packet follow the shop unit.",
    )
P.gaps = [
    "Underside: no bottom picture found (searched makers, shops, reviews and second-hand listings in English, German, French and Japanese). Screws, vents, label and the feet from below are not known.",
    "Inside: no picture, no teardown, no exploded view, no service manual, no spare parts found.",
    "Left end: only seen at a slant on the maker picture HERO; it has lettering and no socket. No straight picture.",
    "How far the RCA barrels stand out and the height of the light strip behind the ON keys are estimates.",
    "Overall height: 47.5 mm measured against 48 published; the level maker picture shows the knobs about 1 mm higher in their wells than the shop unit.",
    "Colours were read from photos with studio light; no colour card.",
    "Year: our list says 2015; the first news found is of 21 January 2016.",
    "Not opened because the site refuses: Thomann, B&H, Adorama, zZounds, Equipboard, Juno, support.hercules.com.",
    "Travel of keys, pads and fader stems: not stated anywhere.",
]
P.brief = dict(
    summary="Flat black two-deck controller without jogs: two fields of 16 milky white pads, milky keys that glow round dark prints, 19 black knobs with white caps, a glossy loop display on each deck.",
    start_from="Pads and key family: see novation-launchpad-pro-mk3; controller case and faders: hercules-djcontrol-inpulse-300.",
    new_shapes=[
        "Case with upright upper walls and 47 degree lower slopes.",
        "Knob with a white insert: disc, bar and side pointer in one piece.",
        "Encoder knob with six slim ribs.",
        "Fin-shaped fader cap with a wide foot and a white band.",
        "ON key with a lower light strip behind it.",
        "LOAD key: front half of a rounded square, rear half a flush field.",
    ],
)
P.play = [
    "PLAY, CUE, SYNC, SHIFT: transport of each deck. SHIFT gives the second use printed in red.",
    "HOT CUE, LOOP, SLICER, SAMPLER: what the 16 pads do.",
    "LOOP / TEMPO knob: turn for the loop size, press to start the loop; with SHIFT the tempo.",
    "FILTER / MOVE knob: turn for the filter, press for on or off.",
    "Four FX knobs with ON keys below, DRY/WET with MACRO.",
    "BROWSE: find a track, LOAD puts it on deck A or B.",
    "REC records the mix, SLIP lets the track run on underneath.",
    "VOL - and VOL +: headphone volume. Headphones keys: hear that deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
