"""Roland DJ-202 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "roland-dj-202"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M = "manual/DJ-202_eng01_W.pdf"
P.source("MTOP", M, page=4, title="Owner's manual p.4: drawing of the whole top", tag="drw", tol=0.3)
P.source("MDECK", M, page=5, title="Owner's manual p.5: large drawing of the left deck", tag="drw", tol=0.15)
P.source("MMIX", M, page=7, title="Owner's manual p.7: large drawing of the mixer", tag="drw", tol=0.15)
P.source("MREAR", M, page=8, title="Owner's manual p.8: rear and front drawings", tag="drw", tol=0.2)
P.source("SPEC", M, page=17, title="Owner's manual p.17: main specifications")
P.source("FLAT", "roland_dj-202_t_gal.jpg", title="Maker render, straight from above, 1680 px", tag="photo", tol=0.4)
P.source(
    "SFLAT",
    "sera_roland-dj-202-top-down-flat-xl.jpg",
    title="Serato hardware page, straight from above, 1800 px",
    tag="photo",
    tol=0.5,
)
P.source("REAR", "pcdn_roland-dj-202-back.jpg", title="Maker render, rear straight on, 2067 px", tag="photo", tol=0.3)
P.source("FRONT", "roland_dj-202_f_gal.jpg", title="Maker render, front straight on, 1680 px", tag="photo", tol=0.4)
P.source("DL", "roland_dj-202_dl_gal.jpg", title="Maker render, three-quarter view, turned to the left")
P.source("DR", "roland_dj-202_dr_gal.jpg", title="Maker render, three-quarter view, turned to the right")
P.source("SANG", "sera_roland-dj-202-top-down-angle-xl.jpg", title="Serato hardware page, three-quarter view, 1800 px")
P.source("SHERO", "sera_roland-dj-202-hero-shot-xl.jpg", title="Serato hardware page, view from the front, 1800 px")
for i, t in (
    (1, "front right corner, end wall, pads"),
    (2, "platter with its scoops"),
    (3, "pads, CUE and PLAY, PARAM"),
    (4, "sequencer keys, meter, fader caps"),
):
    P.source(f"PART{i}", f"roland_dj-202_parts_{i}_gal.jpg", title=f"Maker close-up: {t}, 1573 px")
for i, t in (
    (2, "whole unit from the right front"),
    (3, "mixer knobs"),
    (4, "sequencer keys, meter, crossfader"),
    (5, "knobs and FILTER field close up"),
    (6, "right platter"),
    (7, "whole unit from behind"),
    (8, "USB and MIDI OUT close up"),
    (9, "MASTER OUT, MIC IN, MIC SENS close up"),
    (10, "front left corner, PHONES, grip"),
    (11, "tempo slider and LOAD"),
    (12, "FX 1 row and VINYL"),
    (13, "platter scoops, DECK 3, KEY LOCK"),
    (14, "FX 2 row, platter print"),
    (15, "pads and mode keys"),
    (17, "fader caps from the front"),
    (18, "all mixer knobs"),
    (19, "FILTER field and SEQUENCER keys"),
):
    P.source(f"B{i:02d}", f"bonedo_{i:02d}_Roland_DJ-202.jpg", title=f"Real photo, bonedo test: {t}, 2032 px")
P.source(
    "UNDER",
    "imageflux_2026_09_10_13_46_03.jpg",
    title="Used unit, the whole underside at a slight angle, 1280 px",
    tag="photo",
    tol=1.5,
)
P.source("UNDER2", "imageflux_IMG_1792832702294.jpg", title="Used unit, rear wall and part of the underside")
P.source("CABLE", "imageflux_2026_09_10_13_46_34.jpg", title="Used unit, its USB cable")
P.source("PAPERS", "imageflux_IMG_1792832727938.jpg", title="Used unit, papers and cable from the box")
P.source(
    "ENDR",
    "marktplaats_7aee281c-2ffb-4b16-8924-ab6cc391150e.jpg",
    title="Used unit standing up, right end wall with its lettering",
)
P.source("CORNER", "marktplaats_a9ade47d-43b8-40f3-b4ec-2850f6554ea3.jpg", title="Used unit, front left corner")
P.source("REARC", "marktplaats_c1c3f6ed-6134-4577-928f-808221672349.jpg", title="Used unit, rear corner with the sockets")
T, F, R = P.drawing("work/top.json", "MDECK"), P.drawing("work/front.json", "MREAR"), P.drawing("work/rear.json", "MREAR")
DX = 292.96  # right deck = left deck moved by this; constant on the drawing of the whole top

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(478.0, "SPEC"), drw(288.7, "MTOP", "outer outline; confirmed on the straight maker render to 0.4 mm", 0.4)
H, FOOT = drw(41.86, "MREAR", "outer outline plus the feet", 0.3), drw(2.0, "MREAR", "foot below the case line", 0.3)
h, w2, d2 = 41.86, 239.0, 144.35
SOL = "three solved pictures, "
KNOB_H = photo(KNH := 19.5, "DL+DR+SANG", SOL + "19.0, 19.55 and 19.48; the rear render agrees after perspective", 0.4)
P.identity = dict(
    brand="Roland",
    model="DJ-202",
    maker="Roland Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2017, "SPEC", "manual (c) 2017"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.5, "corners look sharp on every picture", 0.3),
    published=dict(
        width_mm=pub(478, "SPEC"),
        depth_mm=pub(297, "SPEC", "includes the sockets at the rear"),
        height_mm=pub(62, "SPEC", "desk to the knob tops"),
        weight_kg=pub(2.1, "SPEC"),
    ),
    measured=dict(
        case_height_mm=drw(39.86, "MREAR", "case without feet", 0.25),
        end_wall_lean_mm=drw(1.1, "MREAR", "each end wall leans in by this much from z 21.9 to the top", 0.15),
        end_cut_away=dict(
            run_mm=drw(23.43, "MREAR", "outline", 0.3),
            rise_mm=drw(19.9, "MREAR", "outline", 0.3),
            note="both ends are cut away below: straight from (23.43, 2.0) to (0, 21.9)",
        ),
        grip=dict(
            y0=photo(102, "UNDER", "where the notch starts at the bottom", 2),
            y1=photo(122.5, "UNDER", "where its ceiling starts", 2),
            ceiling_z=drw(22, "MREAR", "front drawing", 0.3),
            reach_bottom=drw(43.1, "MREAR", "front drawing", 0.3),
            reach_top=drw(20.4, "MREAR", "front drawing", 0.3),
            note="carrying grip: the front half of each end is hollowed out from below up to z 22",
        ),
    ),
    feet=dict(
        count=6,
        w_mm=30.1,
        d_mm=14.6,
        centres_mm=[[79.8, 23.2], [239.5, 34.8], [398.2, 23.2], [79.8, 256.5], [239.5, 256.5], [398.2, 256.5]],
        note="six long rubber feet with round ends",
    ),
    engine=dict(
        body_color="#19191b",
        face_color="#19191b",
        top_color="#19191b",
        legend_color="#ececec",
        legend_dim_color="#8d8d90",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 179.3], finish="satin black, fine grain"),
        dict(id="mixer", x=[179.3, 298.9], finish="same face, divided by printed lines"),
        dict(id="deck_right", x=[298.9, 478.0], finish="satin black, fine grain"),
    ],
)
P.materials = [
    dict(part="shell", material="ABS (est)", finish="satin black with a very fine sparkling grain", color="#19191b", src="B05"),
    dict(part="bottom plate", material="ABS (est)", finish="fine matt texture", color="#1d1d1f", src="UNDER"),
    dict(
        part="platter side",
        material="plastic, metallic paint",
        finish="dark grey, fine metal flake",
        color="#3b3b40",
        src="PART2",
    ),
    dict(
        part="platter top", material="thin metal plate", finish="spun, circular hairlines, dark grey", color="#4a4a4c", src="B06"
    ),
]
P.specs = dict(
    power="USB bus, 500 mA",
    audio="48 kHz",
    weight_kg=2.1,
    jog="touch top",
    pads="16, two rows of four on each deck",
    software="Serato DJ Intro / DJ Lite",
    sequencer="built-in drum sounds, pattern sequencer",
)
P.io = [
    dict(panel="rear", what="USB type B (PC)", count=1),
    dict(panel="rear", what="MIDI OUT, 5-pin DIN", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="MIC IN, 6.35 mm jack", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
]
P.check("depth with the sockets: RCA 6.0 behind, PHONES ring 1.07 in front", 295.8, 297, "SPEC", 0.6)
P.check("height, desk to knob tip", 41.86 + KNH, 62, "SPEC", 2.5)
P.check("knob tip above the panel, picture DL against picture SANG", 19.0, 19.48, "SANG", 3)
P.check("case height without feet: drawing against the straight rear render", 39.86, 39.7, "REAR", 1)
P.check("width divided by depth of the case, drawing against the straight top render", 478 / 288.7, 1.6571, "FLAT", 0.5)
P.check("distance of the two platters: drawing of the whole top against the straight top render", 292.96, 293.1, "FLAT", 0.3)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
WALL, TOPT = est(2.4, "the joint line of the bottom plate runs 2.1 to 2.7 mm inside the outer edge", 0.6), est(
    2.0, "usual wall of a moulded top", 0.7
)
JIN = 2.4
ti = lambda z: 1.1 * (z - 21.9) / (h - 21.9)
OUT = [[-w2 + 23.43, 2.0], [w2 - 23.43, 2.0], [w2, 21.9], [w2 - ti(h - 2), h - 2], [-w2 + ti(h - 2), h - 2], [-w2, 21.9]]
notch = lambda q: dict(
    pts=[[q * (w2 + 2), 22.0], [q * (w2 - 20.4), 22.0], [q * (w2 - 43.1), 2.0], [q * (w2 - 43.1), -3], [q * (w2 + 2), -3]],
    d=d2 + 2 - (122.5 - d2),
    at=[0, (122.5 + 2 * d2 + 2) / 2 - d2, 0],
    cut=True,
)
P.part(
    "shell",
    "Shell: walls and rim",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        wall=WALL,
        end_lean=drw(1.1, "MREAR", "per end", 0.15),
        cut_run=drw(23.43, "MREAR", "outline", 0.3),
        cut_rise=drw(19.9, "MREAR", "outline", 0.3),
        front_step_z=drw(21.9, "MREAR", "line across the front wall", 0.2),
        front_seam_h=drw(0.85, "MREAR", "two lines across the front wall", 0.2),
        front_step_depth=est(0.3, "almost flush on the close-up of the front left corner, only a dark seam is seen", 0.3),
        top_edge_r=est(0.4, "sharp edge with a thin highlight", 0.2),
    ),
    profile=dict(
        what="outline seen from the front, heights from the desk; both grips cut out from below; open below",
        c="drw",
        src="MREAR",
        tol=0.3,
        solids=[
            dict(pts=OUT, d=2 * d2),
            dict(box=[2 * w2 - 2 * JIN, 2 * d2 - 2 * JIN, 60], at=[0, 0, -5], cut=True),
            notch(1),
            notch(-1),
            dict(box=[2 * w2 + 4, 0.6, 24], at=[0, d2, -2.95], cut=True),
            dict(box=[2 * w2 + 4, 3.0, 0.85], at=[0, d2, 21.05], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#19191b",
    finish="satin black, fine grain, the same as the top",
    detail=[
        "One moulding with the top face: no seam between them on any picture. It is split here only so that the top can carry its openings.",
        "Rear wall is one flat face from top to bottom.",
        "Front wall: 19.8 mm high upper face, then a dark seam 0.85 mm high, then a lower face almost level with the upper one, which ends in the slopes of the two grips.",
        "Each end wall leans in 1.1 mm toward the top; under z 21.9 the end is cut away at 40 degrees.",
        "Maker lettering stands on front, rear and both ends: leave those zones blank.",
    ],
    refs=[
        ("MREAR", "rear and front outline"),
        ("REAR", "rear wall"),
        ("FRONT", "front wall with its step"),
        ("PART1", "front right corner and end wall"),
        ("B10", "front left corner and grip"),
        ("ENDR", "right end wall"),
        ("UNDER", "joint line of the bottom plate"),
    ],
    build=[
        "Extrude the outline along the depth.",
        "Cut the inside away, 2.4 mm walls.",
        "Cut the two grips from below, y 122.5 to the front.",
        "Set the lower front face 0.3 mm back and cut the seam.",
        "Round the top edges 0.4 mm.",
        "Join with the top face.",
    ],
    unknown=["true wall thickness", "depth of the step in the front wall"],
)
P.part(
    "top_face",
    "Top face (one moulding with the shell)",
    "plate",
    dict(w=W - 2.2, d=D, h=TOPT),
    dims=dict(
        edge_r=est(0.4, "sharp edge with a thin highlight", 0.2),
        jog_opening_dia=photo(154.8, "DL+DR+SANG", "outer edge of the silver ring", 0.5),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#19191b",
    finish="satin black, very fine sparkling grain",
    detail=[
        "One flat face; the three parts are only divided by printed lines.",
        "A satin silver ring lies round each platter: a thin level lip, radius 76.6 to 77.4 mm, then a bevel that falls 2.4 mm into the recess to radius 73.5 mm. A piece of its own.",
        "Behind FILTER and the SEQUENCER keys lie two or three slightly glossy grey fields, printed.",
    ],
    refs=[
        ("MTOP", "whole top"),
        ("MDECK", "openings and print of the deck"),
        ("MMIX", "openings and print of the mixer"),
        ("FLAT", "colours"),
        ("B05", "grain and grey field close up"),
    ],
    build=[
        "Flat plate, one opening for each control from assembly.json.",
        "Print from the list of prints.",
        "Join with the shell.",
    ],
    unknown=["true thickness"],
)

WELLS = [
    (443.1, 13.3),
    (229.4, 14.5),
    (33.4, 24.8),
    (384.1, 81.9),
    (165.7, 82.0),
    (303.2, 162.3),
    (176.6, 162.4),
    (384.8, 277.2),
    (303.3, 275.9),
    (175.3, 276.3),
    (92.9, 277.1),
]
FEET = [
    ("rear_left", 79.8, 23.2),
    ("rear_middle", 239.5, 34.8),
    ("rear_right", 398.2, 23.2),
    ("front_left", 79.8, 256.5),
    ("front_middle", 239.5, 256.5),
    ("front_right", 398.2, 256.5),
]
LX = lambda x: x - w2
LY = lambda y: y - d2
a = JIN + 0.1
zs = lambda e: 2 + 19.9 * (1 - e / 23.43)
wide = lambda k, top: [
    [-w2 + a + k, zs(a) + k * 0.35],
    [-w2 + 23.43 + k * 0.35, 2 + k],
    [w2 - 23.43 - k * 0.35, 2 + k],
    [w2 - a - k, zs(a) + k * 0.35],
    [w2 - a - k, top],
    [-w2 + a + k, top],
]
slim = lambda k, top: [
    [-w2 + a + k, 22 + k],
    [-w2 + 20.4 + k, 22 + k],
    [-w2 + 43.1 + k * 0.5, 2 + k],
    [w2 - 43.1 - k * 0.5, 2 + k],
    [w2 - 20.4 - k, 22 + k],
    [w2 - a - k, 22 + k],
    [w2 - a - k, top],
    [-w2 + a + k, top],
]
run = lambda y0, y1: dict(d=y1 - y0, at=[0, (y0 + y1) / 2 - d2, 0])
ED = 2 * d2 - a


def rib(cx, y0, y1):
    q = -1 if cx < 0 else 1
    return dict(pts=[[cx - 0.98, 22.1], [cx + 0.98, 22.1], [cx + 0.98 * q, 20.95], [cx + 0.6 * q, 20.95]], **run(y0, y1))


RIBS = [rib(q * (w2 - e), y0, y1) for q in (-1, 1) for e in (7.4, 11.8, 16.3) for y0, y1 in ((123.5, 156.0), (169.0, 225.5))]
plate = [
    dict(pts=wide(0, 24.6), **run(102, 122.5)),
    dict(
        side=[[102 - d2, 2.0], [122.5 - d2, 22.0], [123.5 - d2, 22.0], [123.5 - d2, -2], [101 - d2, -2], [101 - d2, 1.0]],
        w=520,
        cut=True,
    ),
    dict(pts=wide(0, 24.6), **run(a, 102)),
    dict(pts=slim(0, 24.6), **run(101.9, ED)),
    dict(pts=wide(2.4, 40), **run(a + 2.4, 98.5), cut=True),
    dict(pts=slim(2.4, 40), **run(a + 2.4, ED - 2.4), cut=True),
]
plate += (
    [dict(cyl=[14.5, 8.0], at=[LX(x), LY(y), 3.0]) for x, y in WELLS]
    + [dict(box=[34.3, 18.8, 0.6], r=9.3, at=[LX(x), LY(y), 1.5]) for _, x, y in FEET]
    + RIBS
)
plate += (
    [dict(cyl=[11.0, 9.0], at=[LX(x), LY(y), 0], cut=True) for x, y in WELLS]
    + [dict(box=[30.7, 15.2, 2.6], r=7.5, at=[LX(x), LY(y), -0.6], cut=True) for _, x, y in FEET]
    + [dict(box=[123, 48, 1], at=[LX(239.5), LY(123), 1.3], cut=True)]
    + [dict(cyl=[7.0, 1.6], at=[LX(x), LY(143.9), 1.0], cut=True) for x in (351.2, 127.5)]
)
plate += [
    dict(cyl=[7.4, 1.6], at=[q * (w2 - e), LY(y), 21.4], cut=True) for q in (-1, 1) for e, y in ((10.6, 162.5), (10.3, 277.5))
]
P.part(
    "bottom_plate",
    "Bottom plate with the two carrying grips",
    "panel",
    dict(w=W - 5.0, d=D - 5.0, h=drw(22.6, "MREAR", "from the flat underside to the top of its rim", 1.0)),
    dims=dict(
        joint_inset=photo(2.4, "UNDER", "joint line inside the outer edge, 2.1 to 2.7", 0.6),
        thickness=est(2.4, "usual wall of a moulded case", 0.7),
        screw_well_dia=photo(11.0, "UNDER", "mean of 11", 0.8),
        screw_well_depth=est(7.0, "a dark hole with a cross head at its bottom", 3),
        foot_frame_w=photo(34.3, "UNDER", "raised frame round each foot", 1),
        foot_frame_d=photo(18.8, "UNDER", "raised frame round each foot", 1),
        foot_frame_h=drw(0.5, "MREAR", "front drawing", 0.2),
        grip_y0=photo(102, "UNDER", "foot of the 45 degree face", 2),
        grip_y1=photo(122.5, "UNDER", "where the ceiling starts", 2),
        grip_ceiling_z=drw(22, "MREAR", "front drawing", 0.3),
        grip_reach_top=drw(20.4, "MREAR", "front drawing", 0.3),
        grip_reach_bottom=drw(43.1, "MREAR", "front drawing", 0.3),
        rib_h=drw(1.05, "MREAR", "three teeth at the left end of the front drawing", 0.2),
        rib_w=drw(1.95, "MREAR", "the same", 0.2),
        rib_from_end=[drw(e, "MREAR", "centre of the tooth", 0.3) for e in (7.4, 11.8, 16.3)],
        rib_y0=photo(123.5, "UNDER", "both ends", 2),
        rib_y1=photo(225.5, "UNDER", "both ends", 2),
        label_field_w=photo(123, "UNDER", "smooth field", 2),
        label_field_d=photo(48, "UNDER", "smooth field", 2),
        label_field_depth=est(0.3, "only a change of gloss is seen", 0.3),
    ),
    profile=dict(
        what="heights from the desk; the plate with its sloping ends, grips, ribs, wells and foot frames",
        c="photo",
        src="UNDER",
        tol=1.5,
        solids=plate,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="fine matt texture; the label field is smoother",
    detail=[
        "Carrying grips: at both ends the front half is hollowed out from below. A 45 degree face climbs from y 102 (underside) to y 122.5; from there a level ceiling at z 22 runs to the front, 20.4 mm wide at the top, with a sloping inner wall down to 43.1 mm from the end.",
        "On each ceiling three saw-tooth ribs run along the depth, broken by a screw at y 162.5; a second screw sits near the front.",
        "Eleven round screw wells, six long feet in raised frames, two small round marks.",
        "Rating label field in the middle, x 178 to 301, y 99 to 147, and a small white sticker at its rear edge: leave blank, no maker lettering.",
        "Vents: none.",
    ],
    refs=[
        ("UNDER", "whole underside"),
        ("UNDER2", "rear half of the underside"),
        ("MREAR", "front outline with ribs, feet and grip"),
        ("B10", "grip from the front left"),
        ("PART1", "grip at the front right corner"),
    ],
    build=[
        "Two prisms along the depth: the wide outline for the rear, the slim one from y 122.5 to the front.",
        "Join them by the 45 degree face.",
        "Hollow it out from above, 2.4 mm.",
        "Add bosses, cut the wells, raise the foot frames and the ribs.",
    ],
    unknown=["depth of the wells", "ribs on the inside"],
)
P.part(
    "foot",
    "Rubber foot, long with round ends",
    "foot",
    dict(w=drw(30.1, "MREAR", "front and rear drawing", 0.4), d=photo(14.6, "UNDER", "mean of six", 0.8), h=FOOT),
    dims=dict(end_r=photo(7.3, "UNDER", "half circles", 0.5), sole_bevel=est(0.3, "edge looks sharp", 0.2)),
    profile=dict(what="heights from the desk", c="drw", src="MREAR", tol=0.4, inset=[[0.3, 0], [0, 0.3], [0, 2.0]]),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt; the sole has a fine cross hatch",
    detail=["Stadium shape.", "Sits in a raised frame 34.3 x 18.8 mm."],
    refs=[("UNDER", "six feet"), ("MREAR", "width and height"), ("REAR", "seen from behind"), ("FRONT", "seen from the front")],
    build=["Stadium 30.1 x 14.6 mm, 2 mm high, small bevel at the sole."],
)
P.parts["foot"]["size"]["corner_r"] = photo(7.2, "UNDER", "half circles", 0.5)
P.part(
    "case_screw",
    "Case screw, cross head",
    "screw",
    dict(dia=est(6.0, "fills about half of the 11 mm well", 1), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.2, "usual for this head", 0.6)),
    material="steel",
    colour="#2a2a2c",
    finish="black",
    refs=[("UNDER", "eleven in wells, four on the grip ceilings"), ("UNDER2", "heads in their wells")],
    build=["Pan head with a cross recess."],
    unknown=["thread", "exact head width"],
)
RH = 2.6  # ring piece: its underside is this far below the panel
P.part(
    "jog_ring",
    "Silver ring round the platter, sloping inward",
    "panel",
    dict(
        dia=photo(154.8, "DL+DR+SANG", "outer edge of the bright lip", 0.5),
        h=photo(RH, "DL+DR+SANG", "from the panel to the lower edge of the bevel, 2.4, plus a thin edge", 0.6),
    ),
    dims=dict(
        inner_dia=drw(146.98, "MDECK", "inner circle: lower edge of the bevel", 0.2),
        bevel_outer_dia=drw(153.18, "MDECK", "outer circle: upper edge of the bevel", 0.2),
        bevel_drop=photo(2.4, "DL+DR+SANG", "the bright band falls into the recess", 0.6),
        lip_w=photo(0.8, "DL+DR+SANG", "thin level lip outside the bevel", 0.3),
    ),
    profile=dict(
        what="ring with a bevel that falls inward; heights from its underside, 2.6 mm below the panel",
        c="photo",
        src="DL+DR+SANG",
        tol=0.5,
        rz=[[73.49, 0], [73.49, 0.2], [76.59, 2.3], [76.75, 2.6], [77.4, 2.6], [77.4, 0], [73.49, 0]],
    ),
    look=dict(type="ring"),
    material="painted or metal-look plastic",
    colour="#b9babd",
    finish="satin silver; bright on one side in every picture, so it is smooth and reflecting",
    detail=[
        "A cone, not a flat ring: it falls toward the platter at about 34 degrees.",
        "Inside it a narrow black gap, then the foot of the platter.",
    ],
    refs=[
        ("MDECK", "two circles"),
        ("SANG", "slope"),
        ("B12", "ring at the rear of the left platter"),
        ("B06", "ring round the right platter"),
        ("FLAT", "from above"),
    ],
    build=["Revolve the outline: lip, then bevel.", "Set it into the round opening, lip level with the panel."],
    unknown=["whether it is one piece with the recess"],
)

# ---- controls: knobs ---------------------------------------------------------------------------------------------------------
KR = [
    [2.85, 0],
    [2.85, 0.9],
    [7.25, 0.9],
    [7.25, 1.75],
    [6.95, 2.15],
    [6.25, 3.2],
    [6.2, 3.3],
    [5.45, KNH - 0.75],
    [5.3, KNH - 0.35],
    [4.8, KNH - 0.05],
    [0, KNH],
]
FL = 24
flutes = lambda: [
    dict(
        cyl=[1.0, KNH - 3.7],
        at=[6.42 * math.sin(math.radians(q)), -6.42 * math.cos(math.radians(q)), 3.0],
        axis=[-0.047 * math.sin(math.radians(q)), 0.047 * math.cos(math.radians(q)), 1],
        cut=True,
    )
    for q in [360 / FL * (i + 0.5) for i in range(FL)]
]
kdims = lambda: dict(
    collar_dia=photo(5.7, "REAR", "shaft under the skirt", 0.4),
    skirt_underside_above_panel=photo(0.9, "REAR", "gap under the skirt", 0.2),
    skirt_dia=drw(14.5, "MMIX", "circle", 0.15),
    skirt_h=photo(1.0, "REAR", "edge of the skirt", 0.2),
    body_dia_bottom=photo(12.4, "REAR", "above the flare", 0.3),
    body_dia_top=drw(10.7, "MMIX", "inner circle", 0.15),
    top_chamfer=photo(0.7, "REAR", "shoulder", 0.2),
    flute_count=drw(FL, "MMIX", "ribs counted on the drawing", 2),
    knob_above_panel=KNOB_H,
)


def knob(id, name, kind, pointer):
    S = [dict(rz=KR, colour="#0e0e0f")] + flutes()
    if pointer:
        S += [
            dict(box=[0.95, 0.9, KNH - 2.6], at=[0, -5.95, 2.4], axis=[0, 0.05, 1], colour="#f2f2f2"),
            dict(box=[0.84, 5.9, 0.25], at=[0, -2.75, KNH - 0.12], colour="#f2f2f2"),
        ]
    P.part(
        id,
        name,
        kind,
        dict(dia=drw(10.7, "MMIX", "top of the knob", 0.15), skirt_dia=drw(14.5, "MMIX", "circle", 0.15), h=KNOB_H),
        look=dict(
            type=kind,
            style="knob_pointer fluted" if pointer else "encoder fluted",
            cap_color="#111113",
            body_color="#0e0e0f",
            ribs=FL,
        ),
        dims=dict(
            kdims(),
            **(
                dict(
                    pointer_w=drw(0.84, "MMIX", "white bar", 0.1),
                    pointer_len=drw(5.9, "MMIX", "from the centre to the edge", 0.15),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(what="turned body with flutes, heights from the panel", c="photo", src="REAR", tol=0.3, solids=S),
        material="plastic",
        colour="#0e0e0f",
        finish="gloss black ribs, satin spun top",
        detail=[
            "Slim tall body on a thin round skirt; the skirt floats 0.9 mm over the panel.",
            "Fine ribs all round from the skirt to the shoulder.",
        ]
        + (
            ["White pointer: a bar on the top from the centre to the edge, then down the whole side to the skirt."]
            if pointer
            else ["No pointer."]
        ),
        motion=dict(
            kind="rotate" if pointer else "rotate and push",
            axis="z",
            range_deg=drw(300, "MMIX", "open part of the printed arcs", 5) if pointer else None,
        ),
        mount="push fit on a 6 mm shaft (est)",
        refs=[("REAR", "side outline"), ("MMIX", "plan"), ("B05", "close up"), ("B18", "all mixer knobs")],
        build=["Revolve the profile.", f"Cut {FL} flutes."] + (["Add the white bar over top and side."] if pointer else []),
        unknown=["shaft"],
    )


knob("knob", "Rotary knob with white pointer", "knob", True)
knob("browse_knob", "Browse encoder knob", "encoder", False)

# ---- controls: keys ----------------------------------------------------------------------------------------------------------
GREEN, RED, AMBER = "#2fe08c", "#ff2f3c", "#f39a1e"
OFF = "Off, the body is milky grey, slightly see-through (about #9fa5a4); the printed top stays black. The colour comes only from the light."
KEYH = photo(1.9, "DL+DR+SANG", SOL + "medians of all wide keys 2.16, 1.96, 1.76", 0.3)
KEYN = photo(1.95, "DL+DR+SANG", SOL + "medians 2.4, 2.0, 1.95", 0.3)
KEYM = photo(2.05, "DL+DR+SANG", SOL + "mode keys", 0.3)
PADH = photo(2.1, "DL+DR+SANG", SOL + "pads", 0.3)
BIGH = photo(2.0, "FRONT", "CUE and PLAY: level with the pads on the front render, not solved on their own", 0.4)


def key(
    id,
    name,
    body,
    top,
    opening,
    height,
    light,
    refs,
    kind="button",
    style="framed",
    src="MDECK",
    bevel=0.35,
    r=0.6,
    open_r=1.0,
    frame=None,
    **kw,
):
    bw, bd = body
    tw, td = top
    ow, od = opening
    hh = float(height)
    S = [
        dict(
            inset=[[-0.25, -2.2], [-0.05, 0], [0, hh - bevel], [bevel, hh]],
            w=bw,
            d=bd,
            r=r,
            colour="#a7adab",
            glow=0.25 if light else 0,
        ),
        dict(box=[tw, td, 0.06], r=0.15, at=[0, 0, hh - 0.01], colour="#101011"),
    ]
    P.part(
        id,
        name,
        kind,
        dict(
            w=drw(bw, src, "outer line of the key", 0.2),
            d=drw(bd, src, "outer line of the key", 0.2),
            h=height,
            corner_r=drw(r, src, "corner of the key", 0.3),
        ),
        dims=dict(
            opening_w=drw(ow, src, "opening", 0.2),
            opening_d=drw(od, src, "opening", 0.2),
            opening_corner_r=drw(open_r, src, "opening", 0.3),
            printed_top_w=drw(tw, src, "grey field", 0.1),
            printed_top_d=drw(td, src, "grey field", 0.1),
            top_bevel=photo(bevel, "B15", "rounded upper edge", 0.2),
        ),
        look=dict(type="performance_pad" if kind == "pad" else "button", style=style, hole=dict(w=ow, d=od), light=light),
        profile=dict(what="key body with a printed top, heights from the panel", c="drw", src=src, tol=0.3, solids=S),
        light=dict(colour=light, where="the milky body glows all round; the printed top stays dark"),
        material="milky translucent plastic with a printed black top",
        colour="#a7adab body, #101011 top",
        finish="body satin, top " + ("soft matt" if kind == "pad" else "satin"),
        detail=[OFF, "The sides lean out a little toward the bottom."] + kw.pop("detail", []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4 if kind != "pad" else 0.7, "switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with leaning sides.", "Black field on the top, sharp edges.", "Cut the opening in the top face."],
        unknown=["depth below the panel"],
        **kw,
    )


key(
    "key_wide",
    "Wide key (FX, LOAD, CUE, SHIFT, SYNC)",
    (20.4, 5.45),
    (19.08, 4.12),
    (21.6, 6.58),
    KEYH,
    GREEN,
    [("MDECK", "plan"), ("MMIX", "plan"), ("REAR", "height"), ("B12", "FX keys close up"), ("B05", "CUE keys close up")],
    detail=["FX 1 to FX 3 and TAP light red, all others light green."],
)
key(
    "key_narrow",
    "Narrow key (KEY LOCK, PARAM, SEQUENCER)",
    (11.46, 5.45),
    (10.2, 4.16),
    (12.46, 6.6),
    KEYN,
    GREEN,
    [("MDECK", "plan"), ("MMIX", "plan"), ("B19", "SEQUENCER keys close up"), ("B13", "KEY LOCK close up")],
)
key(
    "key_mode",
    "Pad mode key",
    (20.8, 5.84),
    (18.52, 3.56),
    (21.95, 6.95),
    KEYM,
    GREEN,
    [("MDECK", "plan"), ("B15", "four keys close up"), ("PART3", "lit keys")],
    bevel=0.45,
)
key(
    "pad",
    "Performance pad",
    (20.83, 20.77),
    (18.52, 18.5),
    (21.95, 21.93),
    PADH,
    GREEN,
    [("MDECK", "plan"), ("FRONT", "height"), ("B15", "pads close up"), ("PART3", "lit pads")],
    kind="pad",
    style="framed pad_rgb",
    bevel=0.45,
    r=1.0,
    open_r=1.2,
)


def big(id, name, lit, icon, refs):
    hh = float(BIGH)
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(21.1, "MDECK", "inner line of the key", 0.2),
            d=drw(16.0, "MDECK", "inner line of the key", 0.2),
            h=BIGH,
            corner_r=est(0.5, "sharp corners on the close-ups", 0.3),
        ),
        dims=dict(
            opening_w=drw(23.0, "MDECK", "opening", 0.4),
            opening_d=drw(18.0, "MDECK", "opening", 0.4),
            opening_corner_r=drw(1.2, "MDECK", "opening", 0.3),
            top_bevel=photo(0.5, "B15", "bright edge line", 0.2),
        ),
        look=dict(type="button", style="transport", light=lit, hole=dict(w=23.0, d=18.0)),
        profile=dict(
            what="heights from the panel",
            c="drw",
            src="MDECK",
            tol=0.3,
            solids=[dict(inset=[[-0.4, -2.2], [-0.1, 0], [0, hh - 0.5], [0.5, hh]], w=21.1, d=16.0, r=0.5, colour="#131314")]
            + icon(hh),
        ),
        light=dict(colour=lit, where="only the sign on the cap glows"),
        material="gloss plastic, a spun pattern under the clear face",
        colour="#131314",
        finish="gloss black; light draws an X of fans from the centre, like spun metal",
        detail=[
            "The fans of light come from very fine circular lines round the centre of the cap: use an anisotropic shader.",
            "Off, the sign is dull and brownish (CUE) or pale (PLAY).",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a 0.5 mm bevel.", "Anisotropic face, circular grain.", "Glowing sign."],
        unknown=["depth below the panel"],
    )


tri = lambda x0, x1, y0, y1, hh, c, g: dict(xy=[[x0, y0], [x1, (y0 + y1) / 2], [x0, y1]], h=0.05, at=[0, 0, hh], colour=c, glow=g)
big(
    "key_play",
    "PLAY/PAUSE key",
    GREEN,
    lambda hh: [
        tri(15.5 - 21.85, 19.4 - 21.85, 258.95 - 260.48, 262.0 - 260.48, hh, GREEN, 1.0),
        dict(xy=[[-1.55, 1.6], [-0.55, 1.6], [1.1, -1.65], [0.1, -1.65]], h=0.05, at=[0, 0, hh], colour=GREEN, glow=1.0),
        dict(box=[1.1, 3.4, 0.05], at=[3.4, 0, hh], r=0.3, colour=GREEN, glow=1.0),
        dict(box=[1.05, 3.4, 0.05], at=[5.8, 0, hh], r=0.3, colour=GREEN, glow=1.0),
    ],
    [("MDECK", "plan and sign"), ("B15", "close up"), ("PART3", "lit"), ("B10", "height")],
)
big(
    "key_cue",
    "CUE key",
    AMBER,
    lambda hh: [
        dict(box=[6.4, 3.0, 0.04], r=0.4, at=[0, 4.35, hh], colour="#e9e9e9"),
        tri(1.7, -1.3, 3.25, 5.45, hh + 0.04, "#131314", 0),
        dict(box=[0.35, 2.2, 0.04], at=[-1.9, 4.35, hh + 0.04], colour="#131314"),
    ],
    [("MDECK", "plan and sign"), ("B15", "close up"), ("PART3", "lit")],
)


def rnd(id, name, dia, top, ring, light, refs, note, hh, hn):
    P.part(
        id,
        name,
        "button",
        dict(dia=drw(dia, "MDECK", "outer line of the key", 0.3), h=photo(hh, "DL+DR+SANG", SOL + hn, 0.3)),
        dims=dict(opening_dia=drw(ring, "MDECK", "outer line", 0.3), printed_top_dia=drw(top, "MDECK", "grey field", 0.1)),
        look=dict(type="button", style="round_icon", light=light, hole_dia=ring),
        profile=dict(
            what="heights from the panel",
            c="drw",
            src="MDECK",
            tol=0.3,
            solids=[
                dict(
                    rz=[[0, -2.2], [dia / 2 + 0.1, -2.2], [dia / 2, hh - 0.45], [dia / 2 - 0.45, hh], [0, hh]],
                    colour="#a7adab",
                    glow=0.25,
                ),
                dict(cyl=[top, 0.06], at=[0, 0, hh - 0.01], colour="#101011"),
            ],
        ),
        light=dict(colour=light, where="milky rim"),
        material="milky translucent plastic with a printed black top",
        colour="#a7adab body, #101011 top",
        finish="satin",
        detail=[OFF, note],
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "switch under the key", 0.3)),
        refs=refs,
        build=["Low cylinder with a rounded upper edge.", "Black disc on the top."],
        unknown=["depth below the panel"],
    )


rnd(
    "key_vinyl",
    "VINYL key",
    10.0,
    8.94,
    10.9,
    GREEN,
    [("MDECK", "plan"), ("B12", "close up"), ("FLAT", "lit")],
    "Stands in a plain round opening.",
    1.05,
    "left one 0.86 to 1.1",
)
rnd(
    "key_deck",
    "DECK 3 / DECK 4 key",
    10.0,
    8.97,
    10.9,
    RED,
    [("MDECK", "plan"), ("B13", "close up"), ("PART3", "lit")],
    "Stands in a shallow black dish 15.5 mm wide that is part of the top.",
    1.3,
    "left and right",
)
# ---- controls: platter -------------------------------------------------------------------------------------------------------
J0, J1, JT, JS = -0.2, 14.5, 14.8, 1.65  # foot, end of the leaning side, top edge, depth of a scoop
RF, RT = 73.05, 63.95  # radius of the side at its foot and at its upper end
JH = photo(JT, "DL+DR+SANG", SOL + "top edge and signs of the plate, 14.3 to 15.4", 0.4)
rs = lambda z: RF + (RT - RF) * (z - J0) / (J1 - J0)  # radius of the leaning side at height z
P.part(
    "jog_rim",
    "Platter: leaning side with 20 finger scoops",
    "jog",
    dict(
        dia=drw(146.2, "MDECK", "foot of the side", 0.6), top_dia=drw(127.4, "MDECK", "bright edge line round the top", 0.2), h=JH
    ),
    look=dict(
        type="jog_wheel",
        style="jog scalloped",
        top_finish="metal",
        top_color="#48484a",
        rim_color="#3b3b40",
        hub_color="#c9c9cb",
        scallops=20,
    ),
    dims=dict(
        opening_dia=photo(154.8, "DL+DR+SANG", "round opening in the top, filled by the silver ring", 0.5),
        plate_dia=photo(121.0, "DL+DR+SANG", "dark groove round the plate; the drawing has a line at 122.5", 0.8),
        rim_flat_w=photo(3.0, "DL+DR+SANG", "flat between groove and edge", 0.4),
        side_lean_deg=photo(31.8, "DL+DR+SANG", "from upright, inward", 1.5),
        scoop_top_z=photo(12.6, "DL+DR+SANG", "upper end of a scoop", 0.5),
        scoop_count=drw(20, "MDECK", "counted, 18 degrees apart", 0),
        first_scoop_deg=drw(0, "MDECK", "one scoop points straight to the rear", 0.5),
        scoop_half_angle_bottom=drw(7.3, "MDECK", "at the foot", 0.3),
        scoop_half_angle_top=drw(5.3, "MDECK", "at the top", 0.4),
        scoop_top_radius=drw(64.8, "MDECK", "upper end in plan", 0.3),
        scoop_floor_foot_radius=drw(71.65, "MDECK", "foot of the scoop floor in plan", 0.3),
        scoop_depth=drw(JS, "MDECK", "foot of the floor against the foot of the ribs", 0.4),
        scoop_edge_bevel=drw(1.5, "MDECK", "double line at both sides of a scoop", 0.4),
        foot_above_panel=photo(J0, "SANG", "foot of the side at the level of the panel", 0.5),
    ),
    profile=dict(
        what="turned body with 20 scoops, heights from the panel; the real side outline: straight, leaning in",
        c="photo",
        src="DL+DR+SANG",
        tol=0.5,
        solids=None,
    ),
    material="plastic with metallic paint",
    colour="#3b3b40",
    finish="dark grey metallic paint with a fine flake",
    detail=[
        "Low platter: the side is one straight cone that leans in from the foot to the top edge, with a sharp thin bright edge at the top, then a flat 3 mm wide and the metal plate.",
        "Twenty scoops, open at the foot: flat floor parallel to the side, wide at the foot, narrower at the top, with small rounded upper corners and slanting side faces.",
        "The foot ends at the level of the panel, inside the recess; round it a black gap and the silver bevel that falls toward it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("MDECK", "plan with 20 scoops"),
        ("REAR", "side outline from behind"),
        ("FRONT", "side outline from the front"),
        ("B13", "scoops close up"),
        ("PART2", "side close up"),
        ("PART1", "side at desk height"),
        ("B06", "whole platter"),
    ],
    build=[
        "Revolve the cone.",
        "Cut one scoop: a wedge with a flat floor and 45 degree sides, then repeat it every 18 degrees.",
        "Drop the plate into the top.",
    ],
    unknown=["inside and bearing", "how far the foot goes below the panel"],
)


def scoop(i):
    q = 18.0 * i
    t = math.radians(q)
    lean = math.atan2(RF - RT, J1 - J0)
    L = 15.0
    wb, wt = RF * math.sin(math.radians(7.3)), 65.2 * math.sin(math.radians(5.3))
    zt = 12.6  # half widths at foot and top; height of the upper end
    ln = (zt - J0) / math.cos(lean)
    lo = -2.0
    k = (wt - wb) / ln
    out = lambda w0, w1, top: [[-w0 + k * 0, lo], [w0, lo], [w1, top - 0.9], [w1 - 0.9, top], [-w1 + 0.9, top], [-w1, top - 0.9]]
    # local frame: height runs up the cone, the outline is seen from outside; three steps make the slanting side faces
    r0 = RF * math.cos(math.radians(7.3)) + (RF * (1 - math.cos(math.radians(7.3)))) * 0.5
    ax = [-math.sin(lean) * math.sin(t), math.sin(lean) * math.cos(t), math.cos(lean)]
    S = []
    for n, dep in enumerate((0.0, 0.55, 1.1)):
        inn = JS - 0.0 - dep
        e = [1.35, 0.7, 0.1][n]
        d0 = 6.0
        mid = r0 - inn + d0 / 2
        S.append(
            dict(pts=out(wb - e, wt - e, ln - e), d=d0, at=[mid * math.sin(t), -mid * math.cos(t), J0], axis=ax, turn=q, cut=True)
        )
    return S


P.parts["jog_rim"]["profile"]["solids"] = [
    dict(
        rz=[
            [60.6, 2],
            [60.6, -3],
            [72.3, -3],
            [72.3, J0 - 0.3],
            [RF, J0 - 0.3],
            [RF, J0],
            [RT, J1],
            [63.85, JT - 0.08],
            [63.6, JT],
            [60.6, JT],
            [60.6, 2],
        ]
    )
] + [q for i in range(20) for q in scoop(i)]
P.part(
    "jog_plate",
    "Platter: metal top plate",
    "jog",
    dict(dia=photo(121.0, "DL+DR+SANG", "to the dark groove", 0.8), h=est(1.0, "only its upper face is seen", 0.5)),
    dims=dict(
        groove_w=est(0.3, "thin dark line round the plate", 0.2),
        above_rim=est(0.1, "level with the rim on the close-ups", 0.3),
        bars=drw(36, "MDECK", "ring of bars", 1),
    ),
    look=dict(type="jog_plate"),
    profile=dict(
        what="flat disc", c="photo", src="DL+DR+SANG", tol=0.4, rz=[[0, 0], [60.35, 0], [60.35, 0.85], [60.2, 1.0], [0, 1.0]]
    ),
    material="metal",
    colour="#48484a",
    finish="spun, circular hairlines: light draws two bright fans; dark grey print with bare metal signs",
    detail=[
        "Bare metal signs in the middle, from outside: 36 bars; a thin ring in six pieces whose ends turn inward; a thick ring in six pieces; a small ring in six pieces; a disc 6.8 mm wide.",
        "All signs are bright metal, the same spun grain.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("MDECK", "signs in the middle"), ("B06", "whole plate"), ("PART2", "fans of light"), ("B14", "signs close up")],
    build=["Flat disc with a circular anisotropic finish.", "Signs as bare metal with a mask."],
    unknown=["thickness"],
)

# ---- controls: sliders, meter ------------------------------------------------------------------------------------------------
TH, CH = 12.7, 15.8
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(16.71, "MDECK", "outline", 0.15),
            d=drw(19.31, "MDECK", "outline", 0.15),
            h=photo(TH, "DL+DR+SANG", SOL + "12.75, 13.75, 12.25", 0.6),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#efefef",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=photo(0.7, "REAR", "gap under the cap", 0.3),
        ridge_y0=drw(5.9, "MDECK", "rear edge of the ridge from the rear end of the cap", 0.2),
        ridge_y1=drw(13.4, "MDECK", "front edge of the ridge", 0.2),
        line_d=drw(0.79, "MDECK", "white line", 0.1),
        line_w=drw(15.98, "MDECK", "white line", 0.2),
        top_w=photo(15.4, "REAR", "seen from behind", 0.4),
    ),
    profile=dict(
        what="block with a high ridge across; the parts before and behind are scooped down to low lips; heights from the panel",
        c="photo",
        src="DL+DR+SANG",
        tol=0.6,
        solids=[
            dict(
                side=[
                    [-9.65, 0.7],
                    [9.65, 0.7],
                    [9.65, 2.8],
                    [9.4, 3.0],
                    [8.3, 3.3],
                    [7.2, 3.95],
                    [6.2, 5.1],
                    [5.3, 6.8],
                    [4.6, 8.8],
                    [4.1, 10.8],
                    [3.75, TH - 0.3],
                    [3.45, TH],
                    [-3.45, TH],
                    [-3.75, TH - 0.3],
                    [-4.1, 10.8],
                    [-4.6, 8.8],
                    [-5.3, 6.8],
                    [-6.2, 5.1],
                    [-7.2, 3.95],
                    [-8.3, 3.3],
                    [-9.4, 3.0],
                    [-9.65, 2.8],
                ],
                w=16.71,
                within=dict(
                    pts=[[-8.36, 0.7], [8.36, 0.7], [8.3, 2.2], [7.75, 4.0], [7.7, TH], [-7.7, TH], [-7.75, 4.0], [-8.3, 2.2]],
                    d=30,
                ),
            ),
            dict(box=[15.5, 0.79, 0.12], at=[0, 0, TH - 0.04], colour="#efefef"),
            *[dict(box=[0.12, 0.79, TH - 4.0], at=[q * 7.72, 0, 4.0], colour="#efefef") for q in (-1, 1)],
            dict(box=[2.4, 6, 2.6], at=[0, 0, -1.9], colour="#2a2a2c"),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white line across the ridge",
    detail=[
        "Saddle shape: high ridge across the middle, sides hollowed down to thin lips.",
        "White line over the whole width of the ridge and down both end faces.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(44.8, "MDECK", "scale, 11 lines", 0.3)),
    refs=[("MDECK", "plan"), ("REAR", "seen from behind"), ("B11", "close up"), ("B12", "from the front")],
    build=["Extrude the saddle outline over the width.", "Taper the ends.", "White line."],
    unknown=["exact curve of the hollow"],
)
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(19.9, "MMIX", "outline", 0.15),
            d=drw(8.6, "MMIX", "outline", 0.15),
            h=photo(CH, "DL+DR+SANG", SOL + "five readings, 14.75 to 16.75", 0.7),
            color="#121213",
            finish="satin",
            line=True,
            line_color="#efefef",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=est(0.7, "as the tempo cap", 0.3),
        top_w=drw(18.3, "MMIX", "inner lines", 0.3),
        top_d=drw(4.8, "MMIX", "inner lines", 0.3),
        line_d=drw(0.9, "MMIX", "white line", 0.15),
    ),
    profile=dict(
        kind="two outlines",
        what="tall wedge, heights from the panel",
        c="photo",
        src="DL+DR+SANG",
        tol=0.6,
        solids=[
            dict(
                pts=[[-9.95, 0.7], [9.95, 0.7], [9.17, CH - 0.25], [8.95, CH], [-8.95, CH], [-9.17, CH - 0.25]],
                d=8.6,
                within=dict(side=[[-4.3, 0.7], [4.3, 0.7], [2.43, CH - 0.25], [2.2, CH], [-2.2, CH], [-2.43, CH - 0.25]], w=30),
            ),
            dict(box=[18.0, 0.95, 0.12], at=[0, 0, CH - 0.04], colour="#efefef"),
            *[
                dict(box=[0.12, 0.95, CH - 1.2], at=[q * 9.9, 0, 0.8], axis=[-q * 0.0517, 0, 1], colour="#efefef")
                for q in (-1, 1)
            ],
            dict(box=[2.4, 6, 2.6], at=[0, 0, -1.9], colour="#2a2a2c"),
        ],
    ),
    material="plastic",
    colour="#121213",
    finish="satin black, white line along the top and down both ends",
    detail=[
        "Tall wedge with a flat top 18.3 x 4.8 mm; the long faces lean straight out to 8.6 mm at the foot.",
        "White line along the middle of the top and down both narrow ends to the foot.",
    ],
    motion=dict(kind="slide", travel_mm=drw(44.9, "MMIX", "scale, 11 lines", 0.3)),
    refs=[
        ("MMIX", "plan of three caps"),
        ("REAR", "seen from behind"),
        ("B17", "two caps from the front"),
        ("B04", "three caps from above"),
        ("PART4", "side view"),
    ],
    build=["Loft from the base to the top.", "Round the long top edges.", "White line along the top and down the ends."],
    unknown=["stem"],
)
P.part(
    "meter_lens",
    "MASTER level window",
    "lens",
    dict(
        w=drw(26.27, "MMIX", "black field", 0.15),
        d=drw(44.46, "MMIX", "black field", 0.15),
        h=est(0.6, "level with the panel", 0.5),
    ),
    dims=dict(
        corner_r=est(0.5, "drawn small", 0.3),
        opening_w=est(26.3, "the window fills it", 0.5),
        opening_d=est(44.5, "the window fills it", 0.5),
        led_w=drw(1.75, "MMIX", "24 white squares", 0.15),
        led_d=drw(1.75, "MMIX", "24 white squares", 0.15),
        led_pitch_in_pair=drw(2.28, "MMIX", "measured", 0.1),
        pair_pitch=drw(5.98, "MMIX", "measured", 0.1),
        column_gap=drw(6.94, "MMIX", "measured", 0.1),
    ),
    look=dict(type="led_meter", style="gloss window"),
    light=dict(colour="red, amber, green from the rear", count=24),
    material="smoked acrylic",
    colour="#070708",
    finish="gloss, the unlit lamps shine through a little",
    refs=[("MMIX", "window and 24 lamps"), ("PART4", "lit"), ("B17", "unlit")],
    build=["Black gloss plate, level with the top.", "Lamps behind it."],
    unknown=["thickness"],
)

# ---- sockets -----------------------------------------------------------------------------------------------------------------
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=drw(10.0, "MREAR", "outer circle", 0.2), protrude=drw(6.0, "MTOP", "stands out behind the case", 0.4)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        pin_hole_dia=photo(3.4, "REAR", "dark hole", 0.3),
        pitch=drw(14.9, "MREAR", "two sockets", 0.15),
        root_dia=est(7.5, "thinner behind the front ring on the close-up", 0.8),
    ),
    profile=dict(
        what="turned body, heights from the wall",
        c="drw",
        src="MTOP",
        tol=0.4,
        solids=[
            dict(cyl=[8.3, 5.9], metal=True, colour="#c8c8c8"),
            dict(cyl=[10.0, 1.6], at=[0, 0, 4.4], metal=True, colour="#d2d2d2"),
            dict(cyl=[7.6, 0.15], at=[0, 0, 5.9], colour="#eeeeea"),
            dict(cyl=[3.4, 5], at=[0, 0, 2.0], cut=True),
        ],
    ),
    material="nickel plated barrel, coloured insert",
    colour="#c8c8c8 barrel, white L, red R",
    finish="bright metal",
    standard="rca-panel-jack",
    refs=[("MREAR", "two circles"), ("B09", "close up"), ("MTOP", "how far it stands out")],
    build=["Use the shared RCA socket.", "Red insert for R, white for L."],
)
P.part(
    "rca_red",
    "RCA socket, red",
    "socket",
    dict(dia=drw(10.0, "MREAR", "outer circle", 0.2), protrude=drw(6.0, "MTOP", "stands out behind the case", 0.4)),
    look=dict(type="socket", style="rca_red"),
    profile=dict(
        what="as rca",
        c="drw",
        src="MTOP",
        tol=0.4,
        solids=[
            dict(cyl=[8.3, 5.9], metal=True, colour="#c8c8c8"),
            dict(cyl=[10.0, 1.6], at=[0, 0, 4.4], metal=True, colour="#d2d2d2"),
            dict(cyl=[7.6, 0.15], at=[0, 0, 5.9], colour="#d8261e"),
            dict(cyl=[3.4, 5], at=[0, 0, 2.0], cut=True),
        ],
    ),
    material="nickel plated barrel, coloured insert",
    colour="#d8261e insert, #c8c8c8 barrel",
    finish="bright metal",
    standard="rca-panel-jack",
    same_as="rca",
    refs=[("B09", "close up"), ("REAR", "colours")],
    build=["As rca with a red insert."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=drw(13.25, "MREAR", "outer frame", 0.2),
        hgt=drw(11.58, "MREAR", "outer frame", 0.2),
        recess=est(0.6, "just inside the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        shell_w=drw(11.86, "MREAR", "inner frame", 0.2),
        shell_h=drw(10.58, "MREAR", "inner frame", 0.2),
        tongue_w=drw(5.6, "MREAR", "inner block", 0.3),
        tongue_h=drw(3.2, "MREAR", "inner block", 0.3),
    ),
    material="steel shell, black tongue",
    colour="#a9a9a9",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("MREAR", "frame, shell, tongue"), ("B08", "close up")],
    build=["Use the shared USB-B socket in a square opening of the wall."],
)
P.part(
    "midi_out",
    "MIDI OUT socket, 5-pin DIN",
    "socket",
    dict(dia=drw(17.6, "MREAR", "outer circle", 0.2), recess=est(0.5, "level with the wall", 0.5)),
    look=dict(type="socket", style="din_5"),
    dims=dict(insert_dia=drw(14.0, "MREAR", "second circle", 0.4), key_w=drw(2.0, "MREAR", "notch at the top", 0.3)),
    material="black plastic, metal contacts",
    colour="#0e0e0f",
    finish="satin",
    standard="din-5-receptacle",
    refs=[("MREAR", "circles, five contacts, notch at the top"), ("B08", "close up")],
    build=["Use the shared 5-pin DIN socket, notch at the top."],
)
P.part(
    "mic_jack",
    "6.35 mm jack, MIC IN and PHONES",
    "socket",
    dict(dia=drw(11.6, "MREAR", "outer circle", 0.2), protrude=drw(1.1, "MTOP", "ring stands out", 0.3)),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(hole_dia=photo(6.4, "REAR", "dark hole", 0.4), ring_inner_dia=drw(8.6, "MREAR", "third circle", 0.3)),
    profile=dict(
        what="flat ring with a sunk cone, heights from the wall",
        c="drw",
        src="MREAR",
        tol=0.3,
        solids=[dict(rz=[[0, -2], [5.8, -2], [5.8, 0.7], [5.4, 1.1], [4.3, 1.1], [3.3, 0.1], [3.3, -1.5], [0, -1.5]])],
    ),
    material="black plastic",
    colour="#101011",
    finish="satin",
    standard="jack-6.35-panel",
    refs=[("MREAR", "four circles"), ("B09", "close up"), ("B10", "PHONES at the front")],
    build=["Black round nut 1.1 mm high with a sloping inner edge.", "Dark hole."],
)
P.part(
    "mic_knob",
    "MIC SENS knob",
    "knob",
    dict(dia=drw(6.0, "MREAR", "inner circle", 0.2), protrude=photo(5.2, "FLAT", "stands out behind the case", 0.6)),
    look=dict(type="knob", style="smooth", body_color="#111112"),
    dims=dict(
        opening_dia=drw(8.0, "MREAR", "outer circle: a round opening in the wall", 0.2),
        notch_w=photo(0.5, "REAR", "pointer notch", 0.2),
    ),
    profile=dict(
        what="small cylinder with a pointer notch, heights from the wall",
        c="photo",
        src="FLAT",
        tol=0.6,
        solids=[dict(cyl=[6.0, 5.2], bevel=0.3), dict(box=[0.5, 3.0, 0.6], at=[0, 1.5, 4.8], cut=True)],
    ),
    material="plastic",
    colour="#111112",
    finish="satin black, no white mark",
    motion=dict(kind="rotate", axis="y", range_deg=est(280, "dots at MIN and MAX", 30)),
    refs=[("MREAR", "two circles"), ("B09", "close up"), ("REARC", "from the side")],
    build=["Small cylinder with a notch in its end."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(
        w=drw(3.9, "MREAR", "outline", 0.2),
        hgt=drw(7.7, "MREAR", "outline", 0.2),
        recess=est(4, "usual depth of the standard slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("MREAR", "slot"), ("REAR", "slot beside the lock sign"), ("B09", "close up")],
    build=["Upright slot with round ends cut into the wall."],
)
P.part(
    "deck_dish",
    "Black dish round the DECK key",
    "panel",
    dict(dia=drw(15.5, "MDECK", "outer circle", 0.2), h=est(1.0, "a shallow dish, seen at an angle only", 0.6)),
    dims=dict(key_hole_dia=drw(10.9, "MDECK", "inner circle", 0.3), opening_dia=drw(15.5, "MDECK", "outer circle", 0.2)),
    profile=dict(
        what="cone ring, falls from the edge to the key",
        c="drw",
        src="MDECK",
        tol=0.3,
        rz=[[5.6, 0], [7.75, 0], [7.75, 1.0], [7.6, 1.0], [5.6, 0.25], [5.6, 0]],
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#121213",
    finish="satin black, shines on one side",
    refs=[("MDECK", "circles"), ("B13", "close up"), ("PART2", "close up of the right one")],
    build=["Dish the top 15.5 mm wide, about 1 mm deep."],
    unknown=["true depth"],
)
P.part(
    "usb_cable",
    "USB cable A to B",
    "other",
    dict(dia=est(4.5, "usual for this cable", 1), h=est(1500, "coil on the photo, not measured", 500)),
    look=dict(type="cable"),
    profile=dict(
        what="straight tube only", kind="tube", path=[[0, 0, 2.3], [0, 300, 2.3], [150, 300, 2.3], [150, 0, 2.3]], dia=4.5
    ),
    material="PVC",
    colour="#111111",
    finish="satin black",
    refs=[("CABLE", "the cable"), ("PAPERS", "cable with the papers")],
    build=["Soft tube with a USB A and a USB B plug."],
    unknown=["length"],
)

# ---- places: case ------------------------------------------------------------------------------------------------------------
P.place("shell", "body", w2, d2, 0)
P.place("top_face", "top", w2, d2, h - 2.0, parent="body")
P.place("bottom_plate", "bottom", w2, d2, 0, parent="body")
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        photo(x, "UNDER", "centre of the foot", 1.5),
        photo(y, "UNDER", "centre of the foot", 1.5),
        0,
        parent="bottom",
    )
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"screw_{i + 1}",
        photo(x, "UNDER", "centre of the well", 1.5),
        photo(y, "UNDER", "centre of the well", 1.5),
        est(9.0, "at the bottom of the well", 3),
        parent="bottom",
        face="bottom",
    )
for i, (x, y) in enumerate(((10.6, 162.5), (10.3, 277.5), (467.4, 162.5), (467.7, 277.5))):
    P.place(
        "case_screw",
        f"grip_screw_{i + 1}",
        photo(x, "UNDER", "centre of the screw", 1.5),
        photo(y, "UNDER", "centre of the screw", 1.5),
        est(22.8, "let into the ceiling of the grip", 0.8),
        parent="bottom",
        face="bottom",
    )
P.place("usb_cable", "usb_cable", 520, 40, 0, shown=False, note="supplied with the unit")

# ---- places: decks -----------------------------------------------------------------------------------------------------------
XF, YP = (53.70, 79.60, 105.52, 131.40), (233.04, 258.97)
at = lambda x, y, src="MDECK": (drw(x, src, "centre", 0.15), drw(y, src, "centre", 0.15))
for s, dx, n in (("deck_left", 0.0, 3), ("deck_right", DX, 4)):
    m = lambda q: dict(manual_ref=f"deck {q}")
    fx = "FX 1" if dx == 0 else "FX 2"
    A = lambda x, y: at(x + dx, y)
    P.put("knob", f"{s}.fx_level", A(21.8, 35.71), s, f"{fx} level", label="LEVEL", sublabel="BEATS", **m(13))
    for i, x in enumerate(XF):
        P.put(
            "key_wide",
            f'{s}.fx_{("1", "2", "3", "tap")[i]}',
            A(x, 35.72),
            s,
            f"{fx} " + ("effect 1", "effect 2", "effect 3", "tap tempo")[i],
            label=("1", "2", "3", "TAP")[i],
            sublabel="FX MODE" if i == 3 else "FX SELECT",
            group_label=fx,
            light=RED,
            **m(13),
        )
    P.put("key_vinyl", f"{s}.vinyl", A(21.82, 63.62), s, "Vinyl mode", label="VINYL", sublabel="SLIP", **m(2))
    P.put("jog_rim", f"{s}.jog", A(92.55, 123.45), s, "Jog dial", **m(1))
    P.place(
        "jog_plate",
        f"{s}.jog_plate",
        drw(92.55 + dx, "MDECK", "centre", 0.15),
        drw(123.45, "MDECK", "centre", 0.15),
        h + JT - 0.9,
        parent=f"{s}.jog",
    )
    P.place(
        "jog_ring",
        f"{s}.jog_ring",
        drw(92.55 + dx, "MDECK", "centre", 0.15),
        drw(123.45, "MDECK", "centre", 0.15),
        h - RH,
        parent="top",
    )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        A(163.34, 38.65),
        s,
        "Tempo slider",
        slot=dict(x=163.34 + dx, y0=11.47, y1=65.94, w=3.15),
        scale=dict(x0=152.67 + dx, x1=174.01 + dx, y0=16.26, y1=61.1, ticks=11, major_every=5),
        **m(12),
    )
    P.put("key_wide", f"{s}.shift", A(21.8, 183.23), s, "Shift", label="SHIFT", **m(3))
    P.put("key_wide", f"{s}.sync", A(21.8, 205.15), s, "Sync", label="SYNC", sublabel="SYNC OFF", **m(4))
    P.put("key_deck", f"{s}.deck", A(163.36, 183.25), s, f"Deck {n}", label=f"DECK {n}", **m(11))
    P.place(
        "deck_dish",
        f"{s}.deck_dish",
        drw(163.4 + dx, "MDECK", "centre", 0.15),
        drw(183.2, "MDECK", "centre", 0.15),
        h - 1.0,
        parent="top",
    )
    P.put("key_narrow", f"{s}.key_lock", A(163.32, 205.15), s, "Key lock", label="KEY LOCK", sublabel="RANGE", **m(10))
    for i, (a_, b_) in enumerate((("HOT CUE", "CUE LOOP"), ("LOOP", "ROLL"), ("SEQUENCER", "PATTERN"), ("SAMPLER", "SLICER"))):
        P.put(
            "key_mode",
            f'{s}.mode_{a_.lower().replace(" ", "_")}',
            A(XF[i], 212.12),
            s,
            f"Pad mode {a_.title()}",
            label=a_,
            sublabel=b_,
            **m(7),
        )
    for i in range(8):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            A(XF[i % 4], YP[i // 4]),
            s,
            f"Pad {i + 1}",
            label=(None, None, None, None, "IN", "OUT", "EXIT", "ON/OFF")[i],
            **m(8),
        )
    P.put("key_cue", f"{s}.cue", A(21.82, 231.58), s, "Cue", cap_text="CUE", **m(5))
    P.put(
        "key_play",
        f"{s}.play",
        A(21.82, 260.48),
        s,
        "Play / pause",
        cap_icon="play_pause",
        label="PLAY/PAUSE",
        sublabel="STUTTER",
        **m(6),
    )
    P.put("key_narrow", f"{s}.param_minus", A(163.32, 237.05), s, "Parameter minus", label="PARAM", **m(9))
    P.put("key_narrow", f"{s}.param_plus", A(163.32, 255.0), s, "Parameter plus", sublabel="PARAM 2", **m(9))
# ---- places: mixer -----------------------------------------------------------------------------------------------------------
C = lambda x, y: at(x, y, "MMIX")
XC = (199.18, 278.88)
KY = dict(trim=38.68, hi=64.65, mid=90.53, low=116.45, filter=144.35)
for c, x in enumerate(XC):
    P.put(
        "key_wide", f"mixer.load_{c + 1}", C(x, 16.77), "mixer", f"Load, deck {c + 1}", label="LOAD", sublabel=("BPM", "SONG")[c]
    )
    for i, y in KY.items():
        P.put(
            "knob",
            f"mixer.{i}_{c + 1}",
            C(x, y),
            "mixer",
            f"{i.upper()}, channel {c + 1}",
            label=i.upper(),
            manual_ref="mixer " + dict(trim="1", filter="3").get(i, "2"),
        )
    P.put(
        "key_wide",
        f"mixer.cue_{c + 1}",
        C(x, 172.25),
        "mixer",
        f"Headphone cue, channel {c + 1}",
        label="CUE",
        sublabel="TAP",
        manual_ref="mixer 4",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c + 1}",
        C(x, 217.12),
        "mixer",
        f"Channel fader {c + 1}",
        slot=dict(x=x, y0=189.86, y1=244.37, w=3.1),
        scale=dict(x0=x - 10.7, x1=x + 10.7, y0=194.65, y1=239.53, ticks=11, major_every=10),
        manual_ref="mixer 5",
    )
P.put("browse_knob", "mixer.browse", C(239.03, 20.77), "mixer", "Browse; press to open, with SHIFT back", sublabel="BACK")
for i, y, t, q in (
    ("master_level", 51.63, "MASTER LEVEL", 7),
    ("mixing", 77.57, "MIXING", 8),
    ("phones_level", 103.46, "PHONES LEVEL", 9),
    ("sampler_level", 131.42, "SAMPLER LEVEL", 10),
):
    P.put("knob", f"mixer.{i}", C(239.05, y), "mixer", t.capitalize(), label=t, manual_ref=f"mixer {q}")
P.put("key_wide", "mixer.cue_sampler", C(239.03, 157.32), "mixer", "Headphone cue, sampler", label="CUE", manual_ref="mixer 11")
P.put(
    "key_narrow",
    "mixer.seq_sync",
    C(229.05, 183.22),
    "mixer",
    "Sequencer sync",
    label="SYNC",
    sublabel="OFF",
    group_label="SEQUENCER",
    manual_ref="mixer 13",
)
P.put(
    "key_narrow",
    "mixer.seq_start",
    C(248.98, 183.22),
    "mixer",
    "Sequencer start / stop",
    label="START/STOP",
    sublabel="TAP",
    group_label="SEQUENCER",
    manual_ref="mixer 13",
)
P.put(
    "meter_lens",
    "mixer.master_meter",
    C(239.02, 222.09),
    "mixer",
    "Master level",
    label="MASTER",
    leds=dict(
        count=6,
        pitch=5.98,
        y0=207.2,
        columns=[235.6, 242.55],
        w=1.75,
        d=4.03,
        colors=["#ff2b2b", "#ff8a1f", "#ff8a1f", "#46f08a", "#46f08a", "#46f08a"],
        shape="two squares 1.75 mm, 0.5 mm apart",
        lamp_centres_y=[206.1, 208.4, 212.1, 214.4, 218.05, 220.35, 224.1, 226.35, 230.05, 232.3, 236.05, 238.3],
    ),
    manual_ref="mixer 12",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    C(239.05, 268.95),
    "mixer",
    "Crossfader",
    cap=dict(w=19.9, d=8.6, h=CH, color="#121213", finish="satin", line=True, line_color="#efefef"),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=268.95, x0=214.28, x1=263.77, w=3.16),
    scale=dict(x0=216.6, x1=261.46, y0=258.27, y1=279.63, ticks=11, major_every=10),
    manual_ref="mixer 6",
)
# ---- places: rear and front --------------------------------------------------------------------------------------------------
Z = lambda x, z: (drw(x, "MREAR", "centre", 0.2), drw(z, "MREAR", "centre", 0.3))
P.put("lock_slot", "rear.lock", Z(20.0, 27.0), "rear", "Security slot", face="rear")
P.put(
    "mic_knob",
    "rear.mic_sens",
    Z(65.6, 14.25),
    "rear",
    "Microphone sensitivity",
    face="rear",
    label="MIC SENS",
    manual_ref="rear 5",
)
P.put("mic_jack", "rear.mic", Z(85.54, 14.27), "rear", "Microphone in", face="rear", label="MIC IN", manual_ref="rear 4")
P.put(
    "rca",
    "rear.master_l",
    Z(108.0, 14.24),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    group_label="MASTER OUT",
    manual_ref="rear 3",
)
P.put(
    "rca_red",
    "rear.master_r",
    Z(122.92, 14.24),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    group_label="MASTER OUT",
    manual_ref="rear 3",
)
P.put("midi_out", "rear.midi", Z(308.72, 26.0), "rear", "MIDI out", face="rear", label="MIDI OUT", manual_ref="rear 2")
P.put("usb_b", "rear.usb", Z(338.6, 21.71), "rear", "USB to the computer", face="rear", label="PC", manual_ref="rear 1")
P.put("mic_jack", "front.phones", Z(67.75, 12.87), "front", "Headphones", face="front", label="PHONES", manual_ref="front 1")
# ---- printing: whole top -----------------------------------------------------------------------------------------------------
WH, DK, GY = "#ececec", "#18181a", "#3a3a3c"


def say(t, x0, y0, x1, y1, dx=0.0, color=WH, **k):
    P.text(t, T.box(x0 + dx, y0, x1 + dx, y1), color=color, **k)


def word(t, x0, y0, x1, y1, src="MMIX"):
    P.print(
        "printed_text",
        [round(x0, 2), y0, round(x1, 2), y1],
        src,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=WH,
        note="the thin letter I is not in the read drawing: its place follows from the letter beside it, 0.2 mm",
    )


def line(p, dx=0.0, src="MDECK", mm=0.45, **k):
    p = [[round(x + dx, 2), y] for x, y in p]
    X, Y = [q[0] for q in p], [q[1] for q in p]
    P.print(
        "printed_line" if len(p) == 2 else "printed_path",
        [min(X), min(Y), max(X), max(Y)],
        src,
        points=p,
        line_mm=mm,
        color=WH,
        **k,
    )


def field(x0, y0, x1, y1, dx=0.0, src="MDECK", color=WH, r=1.3, **k):
    P.print("printed_box", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], src, color=color, corner_r=r, **k)


def frame(x0, y0, x1, y1, dx=0.0, r=1.3, **k):
    P.print("printed_frame", [round(x0 + dx, 2), y0, round(x1 + dx, 2), y1], "MDECK", color=WH, line_mm=0.45, corner_r=r, **k)


def arc(x, y, a, src="MMIX", ro=8.92, w=0.45, **k):
    P.print(
        "printed_arc",
        [round(x - ro, 2), round(y - ro, 2), round(x + ro, 2), round(y + ro, 2)],
        src,
        centre=[round(x, 2), y],
        r_outer=ro,
        w_centre=w,
        w_ends=w,
        color=WH,
        arcs=[dict(a0=p, a1=q) for p, q in a],
        **k,
    )


# grey fields first: everything else lies on them
GF = "three fields of a slightly glossy dark grey print"
for x in XC:
    field(
        round(x - 12.4, 2),
        133.6,
        round(x + 12.4, 2),
        160.2,
        src="B19+FLAT",
        color=GY,
        r=1.0,
        note="field behind FILTER, read off the photos, edges to 1 mm: " + GF,
    )
field(219.2, 167.75, 259.1, 194.65, src="MMIX", color=GY, r=1.0, note="field behind SEQUENCER: " + GF)
for x in (179.33, 298.9):
    line([[x, 5.6], [x, 283.4]], src="MMIX", mm=0.53)
for x in (219.18, 259.02):
    line([[x, 5.6], [x, 165.7]], src="MMIX", mm=0.53)
    line([[x, 196.9], [x, 250.1]], src="MMIX", mm=0.53)
for x0, x1, y in ((181.3, 217.2, 29.55), (261.0, 296.85, 29.55), (221.2, 257.05, 38.4), (221.2, 257.05, 119.5)):
    line([[x0, y], [x1, y]], src="MMIX")
for dx in (0.0, DX):
    # white fields and frames
    for i in (0, 1, 2):
        field(XF[i] - 12.02, 31.16, XF[i] + 12.02, 43.26, dx)
    frame(119.5, 31.16, 143.42, 43.26, dx)
    field(15.91, 47.52, 27.73, 50.41, dx, r=0)
    line(
        [[14.92, 63.6]]
        + [
            [round(21.75 + 6.83 * math.sin(math.radians(q)), 2), round(63.6 - 6.83 * math.cos(math.radians(q)), 2)]
            for q in range(-80, 81, 10)
        ]
        + [
            [28.57, 63.6],
            [28.57, 72.35],
            [28.2, 73.2],
            [27.4, 73.56],
            [16.1, 73.56],
            [15.3, 73.2],
            [14.92, 72.35],
            [14.92, 63.6],
        ],
        dx,
        note="frame whose upper end is a half circle round the key",
    )
    field(9.81, 178.7, 33.78, 187.75, dx)
    field(9.81, 200.65, 33.78, 212.64, dx)
    field(155.77, 200.65, 170.8, 212.64, dx)
    field(155.77, 230.53, 170.8, 264.42, dx)
    field(8.86, 250.11, 34.67, 274.11, dx, r=1.8)
    for i in (0, 1, 3):
        frame(XF[i] - 12.1, 207.49, XF[i] + 12.1, 219.75, dx)
    field(XF[2] - 12.14, 207.49, XF[2] + 12.14, 219.75, dx)
    # lines
    line([[143.42, 25.45], [9.5, 25.45], [9.5, 35.95], [12.6, 35.95]], dx)
    line([[31.6, 35.95], [40.75, 35.95]], dx)
    line([[143.7, 246.1], [154.9, 246.1]], dx)
    arc(21.8 + dx, 35.71, [(-149, 149)], src="MDECK")
    # words
    say("FX 1" if dx == 0 else "FX 2", 88, 20.8, 97.6, 24.6, dx)
    for i, t in enumerate(("1", "2", "3")):
        say(t, XF[i] - 2, 27.9, XF[i] + 2, 30.4, dx)
        say("FX SELECT", XF[i] - 7.6, 40.0, XF[i] + 7.6, 42.6, dx, DK)
    say("TAP", 128, 27.9, 135, 30.4, dx)
    say("FX MODE", 124.6, 40.0, 138.4, 42.55, dx)
    say("LEVEL", 17.3, 44.3, 26.5, 46.7, dx)
    say("BEATS", 17.3, 47.7, 26.4, 50.2, dx, DK)
    say("VINYL", 17, 53.2, 26.8, 55.7, dx)
    say("SLIP", 18.5, 70.5, 25.2, 72.95, dx)
    say("SHIFT", 17.6, 175.3, 26.2, 177.9, dx)
    say("SYNC", 17.6, 197.3, 26.2, 199.9, dx)
    say("SYNC OFF", 14.9, 209.4, 28.8, 212.1, dx, DK)
    say("DECK 3" if dx == 0 else "DECK 4", 158, 172.3, 168.8, 174.85, dx)
    say("KEY LOCK", 156.2, 197.3, 170.4, 199.9, dx)
    say("RANGE", 158.2, 209.4, 168.5, 212.1, dx, DK)
    for t, x0, x1 in (("HOT CUE", 47.4, 60.0), ("LOOP", 75.6, 83.7), ("SEQUENCER", 97.0, 114.0), ("SAMPLER", 124.8, 138.2)):
        say(t, x0, 204.1, x1, 206.95, dx)
    for t, x0, x1, c in (
        ("CUE LOOP", 46.5, 61.0, WH),
        ("ROLL", 76.0, 83.4, WH),
        ("PATTERN", 99.1, 111.9, DK),
        ("SLICER", 126.6, 136.3, WH),
    ):
        say(t, x0, 216.4, x1, 219.15, dx, c)
    say("PARAM", 157.9, 227.2, 168.6, 229.7, dx)
    say("PARAM 2", 156.8, 261.2, 169.9, 263.8, dx, DK)
    say("PLAY/PAUSE", 12.9, 246.8, 30.7, 249.3, dx)
    say("STUTTER", 15.5, 270.6, 28.2, 273.2, dx, DK)
    word("IN", 62.13 + dx, 271.21, 64.47 + dx, 273.11, "MDECK")
    for t, x0, x1 in (("OUT", 84.5, 90.9), ("EXIT", 110.4, 116.8), ("ON/OFF", 131.1, 142.7)):
        say(t, x0, 270.9, x1, 273.4, dx)
    for t, *b in (
        ("−", 172.0, 236.9, 174.4, 237.55),
        ("+", 172.0, 253.9, 174.4, 256.2),
        ("−", 149.4, 16.1, 151.7, 16.75),
        ("0", 150.0, 37.7, 151.6, 39.75),
        ("+", 149.4, 60.1, 151.8, 62.4),
    ):
        P.print(
            "printed_text",
            [round(b[0] + dx, 2), b[1], round(b[2] + dx, 2), b[3]],
            "MDECK",
            text=t,
            size_mm=round(b[3] - b[1], 2) if t != "−" else 0.5,
            color=WH,
        )
    # SEARCH: white field that follows the ring
    cx, cy = 92.55 + dx, 123.45
    pt = lambda r, q: [round(cx + r * math.sin(math.radians(q)), 2), round(cy - r * math.cos(math.radians(q)), 2)]
    poly = [pt(78.5, 162.9 - (162.9 - 136.9) * i / 12) for i in range(13)] + [
        pt(82.45, 139.7 + (159.9 - 139.7) * i / 12) for i in range(13)
    ]
    P.print(
        "printed_icon",
        [min(q[0] for q in poly), min(q[1] for q in poly), max(q[0] for q in poly), max(q[1] for q in poly)],
        "MDECK",
        icon="curved white field",
        outline=poly,
        color=WH,
    )
    P.print(
        "printed_arc_text",
        [round(127.6 + dx, 2), 189.2, round(138.1 + dx, 2), 196.2],
        "MDECK",
        text="SEARCH",
        centre=[round(cx, 2), cy],
        r_mm=81.4,
        from_deg=154.6,
        to_deg=145.2,
        size_mm=1.9,
        reads="from outside",
        color=DK,
    )
    for t, r, q in (("+", 80.5, 158.4), ("−", 80.5, 141.5)):
        x, y = pt(r, q)
        P.print(
            "printed_text",
            (
                [round(x - 1.05, 2), round(y - 1.05, 2), round(x + 1.05, 2), round(y + 1.05, 2)]
                if t == "+"
                else [round(x - 1.0, 2), round(y - 0.3, 2), round(x + 1.0, 2), round(y + 0.3, 2)]
            ),
            "MDECK",
            text=t,
            size_mm=2.1 if t == "+" else 0.5,
            color=DK,
            turn_deg=-30,
        )
    # signs of the metal plate, bare metal: level = height of the plate
    LV = JT + 0.1
    circ = lambda r: [round(cx - r, 2), round(cy - r, 2), round(cx + r, 2), round(cy + r, 2)]
    ME = "#d3d3d6"
    pol = lambda r, q: [round(cx + r * math.sin(math.radians(q)), 2), round(cy - r * math.cos(math.radians(q)), 2)]
    P.print(
        "printed_icon",
        circ(22.7),
        "MDECK",
        icon="36 bars",
        outlines=[
            [
                pol(16.9, 10 * i - 3.2),
                pol(22.7, 10 * i - 3.2),
                pol(22.7, 10 * i),
                pol(22.7, 10 * i + 3.2),
                pol(16.9, 10 * i + 3.2),
            ]
            for i in range(36)
        ],
        color=ME,
        level=LV,
        note="36 bars of bare metal",
    )
    six = lambda half: [dict(a0=round(60 * i + half, 1), a1=round(60 * i + 60 - half, 1)) for i in range(6)]
    P.print(
        "printed_arc",
        circ(15.1),
        "MDECK",
        centre=[round(cx, 2), cy],
        r_outer=15.1,
        w_centre=0.42,
        w_ends=0.42,
        arcs=six(1.9),
        color=ME,
        level=LV,
        note="thin ring in six pieces",
    )
    P.print(
        "printed_lines",
        circ(14.9),
        "FLAT",
        points=[
            [
                round(cx + r0 * math.sin(t) + o * math.cos(t), 2),
                round(cy - r0 * math.cos(t) + o * math.sin(t), 2),
                round(cx + r1 * math.sin(t) + o * math.cos(t), 2),
                round(cy - r1 * math.cos(t) + o * math.sin(t), 2),
            ]
            for i in range(6)
            for t in [math.radians(60 * i)]
            for o in (-0.5, 0.5)
            for r0, r1 in [(12.1, 14.9)]
        ],
        line_mm=0.42,
        color=ME,
        level=LV,
        note="both ends of each thin piece turn inward",
    )
    P.print(
        "printed_arc",
        circ(10.88),
        "MDECK",
        centre=[round(cx, 2), cy],
        r_outer=10.88,
        w_centre=1.2,
        w_ends=1.2,
        arcs=six(6.5),
        color=ME,
        level=LV,
        note="thick ring in six pieces, square ends; gaps about 1.2 mm (the preview draws round ends, so the angles stop short)",
    )
    P.print(
        "printed_arc",
        circ(4.87),
        "MDECK",
        centre=[round(cx, 2), cy],
        r_outer=4.87,
        w_centre=0.5,
        w_ends=0.5,
        arcs=six(10.8),
        color=ME,
        level=LV,
        note="small ring in six pieces",
    )
    P.print(
        "printed_icon",
        circ(3.42),
        "MDECK",
        icon="disc",
        outline=[pol(3.42, 10 * i) for i in range(36)],
        color=ME,
        level=LV,
        note="bright spun disc in the middle",
    )
# mixer
for c, x in enumerate(XC):
    field(x - 12.0, 12.27, x + 12.0, 24.26, src="MMIX")
    field(x - 12.0, 167.76, x + 12.0, 179.76, src="MMIX")
    say("LOAD", x - 4.4, 9.0, x + 4.4, 11.4)
    say(("BPM", "SONG")[c], x - 4.6, 21.1, x + 4.6, 23.7, color=DK)
    say("CUE", x - 3.4, 164.4, x + 3.4, 166.95)
    say("TAP", x - 3.4, 176.5, x + 3.4, 179.1, color=DK)
    P.print(
        "printed_dots",
        [round(x - 4.9, 2), 45.7, round(x + 4.9, 2), 47.0],
        "MMIX",
        points=[[round(x - 4.35, 2), 46.45], [round(x + 4.35, 2), 46.45]],
        dot_mm=1.05,
        color=WH,
    )
    for i in ("hi", "mid", "low", "filter"):
        arc(x, KY[i], [(-149, -3), (3, 149)])
    say("TRIM", x - 3.7, 49.9, x + 3.7, 52.35)
    word("HI", x - 1.19, 76.15, x + 1.19, 78.04)
    for i, y, w in (("MID", 101.8, 3.1), ("LOW", 127.7, 3.4)):
        say(i, x - w, y, x + w, y + 2.5)
    say("FILTER", x - 4.5, 155.5, x + 4.5, 158.0)
    say("LOW", x - 10.0, 152.9, x - 4.2, 155.15)
    word("HI", x + 4.48, 153.24, x + 6.5, 154.87)
    for t, y in (("+9", 47.3), ("+6", 73.2), ("+6", 99.15), ("+6", 125.0)):
        say("−∞", x - 9.3, y + 0.1, x - 4.0, y + 2.1)
        say(t, x + 4.2, y - 0.1, x + 7.8, y + 2.2)
    P.print("printed_text", [round(x - 1.4, 2), 183.7, round(x + 1.4, 2), 187.75], "MMIX", text=str(c + 1), size_mm=4.0, color=WH)
    P.print("printed_text", [round(x - 2.0, 2), 266.9, round(x + 2.0, 2), 270.95], "MMIX", text="AB"[c], size_mm=4.0, color=WH)
arc(239.03, 20.77, [(0, 360)])
field(227.04, 31.31, 251.0, 34.16, src="MMIX", r=0)
say("BACK", 234.8, 31.45, 243.2, 34.05, color=DK)
arc(239.05, 51.63, [(-149, 149)])
arc(239.05, 77.57, [(-149, -3), (3, 149)])
arc(239.05, 103.46, [(-149, 149)])
arc(239.05, 131.42, [(-149, 149)])
for y, t, a_, b_ in (
    (60.5, "MASTER LEVEL", 228.6, 249.6),
    (112.35, "PHONES LEVEL", 228.7, 249.6),
    (140.25, "SAMPLER LEVEL", 227.9, 250.3),
):
    say("−∞", 229.6, y + 0.1, 235.0, y + 2.1)
    say("0", 243.0, y - 0.1, 244.9, y + 2.0)
    say(t, a_, y + 2.4, b_, y + 5.0)
say("CUE", 229.7, 86.2, 235.0, 88.4)
say("MASTER", 243.1, 86.2, 253.6, 88.4)
say("MIXING", 233.5, 88.8, 244.6, 91.3)
field(227.04, 152.76, 251.0, 161.87, src="MMIX")
say("CUE", 235.8, 149.5, 242.2, 151.9)
say("SEQUENCER", 230.5, 169.4, 247.6, 172.25)
field(221.53, 178.7, 236.61, 190.81, src="MMIX")
field(241.44, 178.7, 256.52, 190.81, src="MMIX")
say("SYNC", 225.0, 175.3, 233.0, 177.9)
say("START/STOP", 240.1, 175.3, 258.0, 177.95)
say("OFF", 226.4, 187.6, 231.8, 190.05, color=GY)
say("TAP", 246.2, 187.6, 251.8, 190.05, color=GY)
say("MASTER", 233.2, 196.6, 245.0, 199.2)
P.brand([6.45, 5.37, 71.1, 15.21], "MDECK", "maker logo")
P.brand([398.0, 6.0, 441.0, 17.5], "FLAT", "software partner logo")
P.brand([426.0, 279.8, 472.5, 285.6], "FLAT", "product name in the maker's own lettering")


# ---- printing: rear, front, ends ---------------------------------------------------------------------------------------------
def wall(t, x0, z0, x1, z1, face="rear", src="MREAR"):
    P.print("printed_text", [x0, z0, x1, z1], src, face=face, text=t, size_mm=round(z1 - z0, 2), color=WH)


for t, *b in (
    ("PC", 337.1, 33.35, 340.1, 35.3),
    ("MASTER OUT", 106.4, 33.35, 124.3, 35.3),
    ("MIC IN", 71.3, 33.35, 79.8, 35.3),
    ("MIC SENS", 59.26, 29.35, 71.95, 31.3),
    ("R", 121.68, 29.35, 122.96, 31.3),
    ("L", 107.82, 29.35, 108.71, 31.3),
    ("MIN", 70.6, 19.05, 74.5, 20.6),
    ("MAX", 55.7, 19.05, 61.3, 20.6),
    ("MIDI OUT", 302.15, 12.3, 315.06, 14.3),
):
    wall(t, *b)
for x0, x1 in ((328.6, 348.7), (103.1, 127.8), (58.6, 93.0)):
    P.print("printed_line", [x0, 32.0, x1, 32.4], "MREAR", face="rear", points=[[x0, 32.2], [x1, 32.2]], line_mm=0.4, color=WH)
P.print(
    "printed_dots",
    [61.7, 19.3, 69.6, 20.4],
    "REAR",
    face="rear",
    points=[[62.3, 19.85], [68.9, 19.85]],
    dot_mm=0.95,
    color=WH,
    note="one beside MIN, one beside MAX",
)
P.print("printed_icon", [335.5, 11.35, 341.85, 13.91], "MREAR", face="rear", icon="USB fork", color=WH)
P.print("printed_icon", [29.86, 24.6, 33.15, 29.5], "MREAR", face="rear", icon="padlock with a K-shaped cut", color=WH)
P.brand([396.86, 16.97, 451.1, 29.95], "MREAR", "software partner logo", face="rear")
P.brand([200.19, 16.19, 277.81, 28.05], "MREAR", "maker logo", face="rear")
wall("PHONES", 75.68, 11.69, 86.6, 13.64, "front")
P.brand([27.02, 25.78, 104.64, 37.69], "MREAR", "maker logo", face="front")
P.brand([398.0, 24.5, 452.5, 37.6], "FRONT", "software partner logo", face="front")
for f in ("left", "right"):
    P.brand([190, 25.5, 268, 37.5], "ENDR", "maker logo toward the front, read by eye to 5 mm", face=f)
    P.brand([14, 24.5, 70, 37.5], "ENDR", "software partner logo toward the rear, read by eye to 5 mm", face=f)

# ---- proof and words ---------------------------------------------------------------------------------------------------------
for k, f in (("FLAT", "flat"),):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.flat_file(k, f"work/{f}.json", note="maker render straight from above")
for k, f in (("DL", "cam-dl"), ("DR", "cam-dr"), ("SANG", "cam-sang")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Heights above the panel (knobs, keys, pads, platters, caps) come from three maker renders with solved cameras, not from a side view with a scale: no straight picture of an end was found. The three agree to 0.3 to 0.7 mm. CUE and PLAY are taken as level with the pads.",
    "Inside: no picture and no exploded view. Service notes are listed on two parts and manual sites, which turn our tool away (links kept). Wall thickness, bosses and ribs inside are estimates.",
    "Underside: one photo of the whole underside at a slight angle; the camera was solved on the case outline, places are good to about 1.5 to 2 mm. Depth of the screw wells and head size of the screws are estimates.",
    "End walls: only seen at an angle. The lettering zones there are read by eye, 5 mm.",
    "Step between the upper and lower front face: a dark seam is drawn, its depth is an estimate.",
    "The manual text also names a DC IN jack and a combo type microphone socket. No drawing or photo of the DJ-202 shows either; the unit has a plain 6.35 mm jack and no DC socket, so they are left out.",
    "The maker has more documents (Startup Guide, other languages) behind a licence page with an agree button: not opened. The English owner's manual was taken from its direct link in the search result.",
    "Two of the listed picture addresses give the very same file as another one, one shows a different unit (marked, not used) and one shows only software.",
    "Spare parts: no shop with single pieces of this unit was found.",
    "Yahoo Auctions, Thomann and other shops: looked for pictures until the agreed limit or the bot check; links kept.",
]
P.brief = dict(
    summary="A slim black two-channel DJ controller with two very large low platters, light green lit keys and a small sequencer block in the middle.",
    start_from="The DDJ-SB3 packet has the same layout of sections; no piece is shared. Compare platter, knob, keys and fader caps with the DJ-505 and DJ-707M when those packets are ready.",
    new_shapes=[
        "Low platter with a straight leaning side and 20 trapezoid finger scoops",
        "Carrying grips cut out of both front ends from below, with saw-tooth ribs",
        "Milky key bodies with a printed black top",
        "Gloss CUE and PLAY keys with a spun light pattern",
        "Slim ribbed knob on a floating round skirt",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops the deck; with SHIFT it plays from the cue point.",
    "CUE: sets and recalls the cue point; with SHIFT back to the start.",
    "Platter top: scratch when VINYL is lit, otherwise pitch bend; edge: pitch bend; with SHIFT: fast search.",
    "HOT CUE, LOOP, SEQUENCER, SAMPLER: choose what the eight pads do; with SHIFT the second name under the key.",
    "SEQUENCER START/STOP and SYNC in the mixer: run the drum pattern and tie its tempo to the software.",
    "DECK 3 and DECK 4 switch each side to its second deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
