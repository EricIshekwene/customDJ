"""Zomo MC-1000 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "zomo-mc-1000"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/Manual-Zomo-Midi-Controller-MC-1000-English.pdf"

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
P.source("M9", MAN, page=9, title="Manual p.9: top view and right end drawings (raster)", tag="drw", tol=0.3)
P.source("M10", MAN, page=10, title="Manual p.10 to 13: what every control is, numbers 1 to 43")
P.source("SPEC", MAN, page=41, title="Manual p.41: specifications, 320 x 130 x 86 mm with knobs, 1.8 kg")
P.source("ZOMO", "page/zomo_zomo-midi-mc-1000.html", title="Maker's product page: 320 x 130 x 66.5 mm, 1.80 kg, metal case")
P.source(
    "RC", "page/recordcase_zomo-midi-mc-1000.html", title="Recordcase (the maker's own shop, Germany): size, weight, metal case"
)
P.source("SVP", "page/sonovente_zomo-mc-1000-p29771.html", title="Sonovente shop page: size and features")
P.source(
    "GJ",
    "page/gearjunkies_zomo-mc-1000-dj-controller-gearjunkies-review.html",
    title="Gearjunkies review: metal case, rubber knobs, plastic keys",
)
P.source(
    "DDTP",
    "page/digitaldjtips_review-video-zomo-mc-1000-dj-midi-controller.html",
    title="Digital DJ Tips review: metal case, rubber feet, latching shift",
)
P.source("FLAT", "zomo_zomo_mc_1000_top_view.webp", title="Maker picture, straight-on top view, 1092 px", tag="photo", tol=0.4)
P.source("ANGL", "zomo_zomo_mc_1000_side_angle_left.webp", title="Maker picture, three-quarter view with the right end")
P.source("ANGR", "zomo_zomo_mc_1000_side_angle_right.webp", title="Maker picture, three-quarter view with the left end")
P.source("DET1", "zomo_zomo_mc_1000_detail_view_1.webp", title="Maker picture, left end close, with the extra mounting plate")
P.source("FRONTV", "zomo_zomo_mc_1000_front_view.webp", title="Maker picture, high front view")
P.source(
    "DJW1",
    "djworx_zomo-mc-1000-midi-controller_6947300190_o.jpg",
    title="DJWORX photo, production unit from the front left, lights on, 5184 px",
)
P.source("DJW2", "djworx_zomo-mc-1000-midi-controller_7093367221_o.jpg", title="DJWORX photo, right end with cables, 5184 px")
P.source("DDT1", "digitaldjtips_zomo-mc1000-review-profile.jpg", title="Digital DJ Tips photo, close three-quarter view, 2592 px")
P.source("DDT2", "digitaldjtips_1000-review-connectors.jpg", title="Digital DJ Tips photo, right end with every socket, 2470 px")
P.source("DDT3", "digitaldjtips_zomo-mc1000-review.jpg", title="Digital DJ Tips photo, whole unit, 2592 px")
P.source("SV1", "sonovente_29771-1.jpg", title="Sonovente photo, front from above, unit off")
P.source("SV2", "sonovente_29771-2.jpg", title="Sonovente photo, rear from above, unit off")
P.source("SV3", "sonovente_29771-3.jpg", title="Sonovente photo, front and left end, unit off")
P.source("SV4", "sonovente_29771-4.jpg", title="Sonovente photo, front and right end, unit off")
P.source("SVE", "sonovente_29771_4_abf2e2.jpg", title="Sonovente photo, right end straight on")
T = P.drawing("work/top.json", "FLAT")
flat = lambda v, how="maker's straight-on picture, body box = 320 x 130 mm", tol=0.4: photo(v, "FLAT", how, tol)
prod = lambda v, how="production unit, photo laid flat at 8 px per mm", tol=0.5: photo(v, "DJW1", how, tol)
end = lambda v, how="right end drawing, 0.2073 mm per px", tol=0.3: drw(v, "M9", how, tol)

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D, H = pub(320, "SPEC"), pub(130, "SPEC"), pub(66.5, "ZOMO", "height without the knobs")
FOOT = photo(
    3.1,
    "SV3",
    "gap under the case: lower corners on the solved photo lie 2.7 to 3.1 mm above the desk (maker picture 3.1 to 3.8); 66.5 published less 63.4 drawn gives 3.1",
    0.5,
)
SEAM = photo(
    13.2,
    "ANGL",
    "from the top face down to the joint of lid and lower case, front wall on the solved picture; 13.3 on the Sonovente photo",
    0.4,
)  # depth of the lid lips
SHEET = photo(1.5, "DDT2", "edge of the steel sheet at the right end", 0.4)
P.identity = dict(
    brand="Zomo",
    model="MC-1000",
    maker="Zomo / Recordcase, Germany",
    category="controller",
    decks=2,
    mixer_channels=0,
    year_released=tp(2010, "DDTP", "first tests; the maker's manual is of 2011"),
    status="discontinued",
    colours=["black"],
    naming="Sold as Zomo MC-1000 MIDI controller. Four virtual decks A to D on two sides.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.8, "DDT2", "bend of the sheet at the long top edges; the four upright corners are sharp", 0.4),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, height_with_knobs_mm=pub(86, "SPEC"), weight_kg=pub(1.8, "SPEC")),
    feet=dict(
        count=4,
        dia_mm=None,
        centres_mm=None,
        note="wide, thin rubber feet (Digital DJ Tips); no picture of the underside was found, so size and places are estimates",
    ),
    engine=dict(
        body_color="#161617",
        face_color="#17171a",
        top_color="#19191b",
        legend_color="#d6d6d4",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="lid and lower case",
        material="folded steel sheet, about 1.5 mm",
        finish="black powder coat, fine matt grain",
        color="#18181a",
        src="GJ",
    ),
    dict(
        part="middle panel",
        material="black gloss layer (print or foil) on the lid",
        finish="smooth gloss, mirrors the levers",
        color="#0a0a0b",
        src="DDT1",
    ),
    dict(
        part="knobs",
        material="black rubber on a white plastic skirt",
        finish="rubber matt, skirt satin",
        color="#101012",
        src="GJ",
    ),
    dict(part="keys", material="milky clear plastic", finish="satin, neutral light grey when off", color="#b9babd", src="SV1"),
]
P.specs = dict(
    power="USB bus, DC 5 V, 300 mA",
    weight_kg=1.8,
    software="Traktor LE 2 in the box",
    audio="4 stereo outputs, 1 USB port",
    midi="class compliant",
)
P.io = [
    dict(panel="right", what="USB type B", count=1),
    dict(panel="right", what="line outputs A, B, C, D, RCA pairs", count=4),
    dict(panel="right", what="slide switch for the MIDI channel C / C1 / C2", count=1),
    dict(panel="left", what="security slot", count=1),
]
P.check("depth against width in the maker's top drawing (320 wide)", 129.82, 130, "SPEC", 0.5)
P.check("height with knobs: drawn metal 63.4 + drawn knob 19.4 + feet 3.1", 85.9, 86, "SPEC", 1.0)
P.check("height without knobs: 86 less the drawn knob of 19.4", 86 - 19.4, 66.5, "ZOMO", 0.5)

# ---- 3. measured numbers that the pieces share ---------------------------------------------------------------------------
h_, d_ = float(H), float(D)
HS, HL, HN = (
    end(19.3, "small knob: panel line to the pointer"),
    end(19.4, "large knob: panel line to its top"),
    end(17.85, "NAV knob: panel line to its top"),
)
KEYH = end(1.4, "key above the panel line; the lettering on the solved DJWORX photo comes out at 0.6 to 1.4 mm", 0.4)
PADH = end(14.1, "paddle: panel line to its top")
ROOF = end(25.63, "panel line to the roof of the recess")  # below the top face
REC0, REC1 = 12.0, 118.2
CUT0, CUT1, CUTZ = (
    9.2,
    120.2,
    42.0,
)  # opening in the end plate, a little wider than the recess behind it  # recess, y rear to front
DR = photo(
    33.4,
    "ANGL+DDT2",
    "how deep the socket plate lies behind the right end: 33.5 to 34.5 from the OUTPUT line and the lower corner in the maker picture, 29.4 +- 1.7 from the connector photo alone",
    1.2,
)
RX = 320 - float(DR)

BLACK, RUB, WHITE = "#17171a", "#101012", "#ecebe6"


def grooves(n, r0, r1, z0, z1, dia, sink, first=0.0):
    """n round grooves that lean with the side of a knob: r0 at z0, r1 at z1 (radius of the rubber), cut sink deep"""
    out, lean = [], (r0 - r1) / (z1 - z0)
    for i in range(n):
        a = math.radians(first + 360 * i / n)
        c, s = math.sin(a), -math.cos(a)
        r = r0 + dia / 2 - sink
        k = math.hypot(1, lean)
        out.append(dict(cyl=[dia, z1 - z0 + 3], at=[c * r, s * r, z0], axis=[-c * lean / k, -s * lean / k, 1 / k], cut=True))
    return out


SK = [[0, 0.3], [8.0, 0.3], [8.15, 0.6], [8.15, 1.5], [7.9, 1.8], [6.6, 3.0], [0, 3.0]]
SB = [[0, 2.8], [6.4, 2.8], [5.6, 18.1], [5.35, 18.7], [5.1, 18.9], [0, 18.9]]
LK = [[0, 0.5], [9.5, 0.5], [9.68, 0.8], [9.68, 1.9], [9.4, 2.2], [8.2, 3.6], [0, 3.6]]
LB = [[0, 3.4], [8.0, 3.4], [7.15, 18.7], [6.9, 19.2], [6.6, 19.4], [5.8, 19.35], [4.0, 18.7], [2.0, 18.4], [0, 18.3]]
NB = [[0, 0], [9.2, 0], [8.6, 16.2], [0, 16.2]]
NC = [[0, 16.0], [8.55, 16.0], [8.5, 16.3], [7.15, 17.85], [0, 17.85]]

# ---- 4. pieces: case -----------------------------------------------------------------------------------------------------
zs = h_ - float(SEAM)  # height of the joint above the desk
f_, t_ = float(FOOT), float(SHEET)
rec_w = REC1 - REC0
rec_y = (REC0 + REC1) / 2 - d_ / 2
P.part(
    "lower_case",
    "Lower case: front wall, rear wall and bottom, folded from one sheet",
    "chassis",
    dict(w=W, d=D, h=H - FOOT - SEAM),
    dims=dict(
        wall_t=SHEET,
        recess_y0=end(REC0, "opening at the right end, rear edge"),
        recess_y1=end(REC1, "opening, front edge"),
        recess_deep=DR,
        recess_roof_below_top_face=ROOF,
        joint_below_top_face=SEAM,
    ),
    profile=dict(
        what="open box, cut away below at the right end; heights from its own underside",
        c="photo",
        src="SVE",
        tol=0.5,
        solids=[
            dict(box=[float(W) - 0.1, d_, zs - f_], r=0.2),
            dict(box=[float(W) - 2 * t_, d_ - 2 * t_, 90], at=[0, 0, t_], cut=True),
            dict(
                box=[float(DR) + 5, rec_w, h_ - float(ROOF) - f_ + 5],
                at=[float(W) / 2 - float(DR) / 2 + 2.5, rec_y, -5],
                cut=True,
            ),
        ],
    ),
    look=dict(type="chassis"),
    material="steel sheet, folded",
    colour=BLACK,
    finish="black powder coat, fine matt grain",
    refs=[
        ("SV1", "front wall"),
        ("SV2", "rear wall: plain, no sockets, no words"),
        ("SVE", "right end straight on"),
        ("DDT2", "sheet edges and the open recess"),
    ],
    detail=[
        "Front and rear walls are plain sheets; the front one carries a large white maker mark (blank zone).",
        "The right end is open below: the sockets lie at the back of a recess without a floor, so cables drop out to the right and the unit still stands flat.",
        "Small square notches at both ends of the joint, where the sheets are folded.",
    ],
    build=[
        "Fold one sheet: rear wall, bottom, front wall.",
        "Cut the recess through the bottom at the right end.",
        "Leave a fine dark gap at the joint to the lid.",
    ],
    unknown=["screws of the bottom plate", "how the bottom is folded: no picture of the underside"],
)
P.part(
    "top_cover",
    "Lid, top face",
    "plate",
    dict(w=W, d=D, h=SHEET),
    look=dict(type="plate"),
    material="steel sheet, folded",
    colour="#19191b",
    finish="black powder coat, fine matt grain, light grey screen print",
    refs=[
        ("FLAT", "outline, openings, printing"),
        ("M9", "drawing with every opening"),
        ("DDT1", "grain and bend at the front edge"),
    ],
    detail=[
        "Folded down at the front and rear only (piece lid_lip); at both ends it ends in a plain sheet edge.",
        "Six black countersunk screws: four corners, two at the ends of the middle panel.",
    ],
    build=[
        "Flat sheet with one opening for every control.",
        "Bend radius about 0.8 mm along the front and rear edge.",
        "Print the grey woven band and all words on it.",
    ],
)
P.part(
    "lid_lip",
    "Lid, folded-down edge",
    "panel",
    dict(w=W, d=SHEET, h=SEAM - SHEET),
    look=dict(type="plate"),
    material="steel sheet, one piece with the lid",
    colour="#19191b",
    finish="black powder coat, fine matt grain",
    profile=dict(
        what="flat strip",
        c="photo",
        src="SVE",
        tol=0.4,
        solids=[dict(box=[float(W), t_, float(SEAM) - t_ - 0.25], at=[0, 0, 0.25])],
    ),
    refs=[("SV1", "front edge with four screws"), ("SV2", "rear edge with four screws"), ("SVE", "its height at the end")],
    detail=["A 0.2 to 0.3 mm dark joint runs below it along the whole front and rear."],
    build=["Strip under the front and rear edge of the lid, flush with the wall below."],
)
ENDY = d_ - 2 * t_ - 0.6
arch = [
    [-ENDY / 2, 0],
    [CUT0 - d_ / 2, 0],
    [CUT0 - d_ / 2, CUTZ - f_],
    [CUT1 - d_ / 2, CUTZ - f_],
    [CUT1 - d_ / 2, 0],
    [ENDY / 2, 0],
    [ENDY / 2, h_ - t_ - f_ - 0.2],
    [-ENDY / 2, h_ - t_ - f_ - 0.2],
]
plate_dims = dict(thickness=SHEET)
cut_dims = dict(
    cut_y0=photo(CUT0, "ANGL", "opening, rear edge", 0.5),
    cut_y1=photo(CUT1, "ANGL", "opening, front edge; 120.2 on the connector photo too", 0.4),
    cut_top_z=photo(CUTZ, "ANGL", "upper edge of the opening above the desk", 0.4),
)
P.part(
    "end_right",
    "Right end plate with the cut-out for the cables",
    "panel",
    dict(w=SHEET, d=D - SHEET * 2 - 0.6, h=H - FOOT - SHEET - 0.2),
    dims=dict(plate_dims, **cut_dims),
    profile=dict(
        what="flat sheet seen from the end, y from its middle toward the player",
        c="drw",
        src="M9",
        tol=0.4,
        solids=[dict(pts=[[a, b] for a, b in arch], d=t_, turn=90)],
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour=BLACK,
    finish="black powder coat, fine matt grain",
    refs=[
        ("M9", "outline of plate and cut-out"),
        ("DDT2", "close photo"),
        ("SVE", "straight on"),
        ("DJW2", "sheet let in between the lips"),
    ],
    detail=[
        "Stands between the front and rear wall and under the lid; its edge is flush with theirs.",
        "Two countersunk screws near the top, a threaded hole beside each, one more threaded hole low in each leg: they hold the mounting plates PMK-1 and PMK-2.",
    ],
    build=[
        "Sheet with a rectangular cut-out, open below.",
        "Folded back at the cut-out: these flanges are the side walls of the recess (piece recess_side).",
    ],
)
P.part(
    "end_left",
    "Left end plate",
    "panel",
    dict(w=SHEET, d=D - SHEET * 2 - 0.6, h=H - FOOT - SHEET - 0.2),
    dims=plate_dims,
    profile=dict(what="flat sheet", c="photo", src="SV3", tol=0.5, solids=[dict(box=[t_, ENDY, h_ - t_ - f_ - 0.2])]),
    look=dict(type="plate"),
    material="steel sheet",
    colour=BLACK,
    finish="black powder coat, fine matt grain",
    refs=[("SV3", "whole left end, production unit"), ("ANGR", "left end with the extra mounting plate on it")],
    detail=[
        "Closed plate with the same two screws and threaded holes as the right end, and a security slot with a white padlock sign."
    ],
    build=["Flat sheet, slot cut through."],
)
P.part(
    "socket_plate",
    "Socket plate at the back of the recess",
    "panel",
    dict(w=SHEET, d=end(rec_w, "width of the recess"), h=H - ROOF - FOOT),
    look=dict(type="plate"),
    profile=dict(what="flat sheet", c="drw", src="M9", tol=0.5, solids=[dict(box=[t_, rec_w, h_ - float(ROOF) - f_])]),
    dims=dict(behind_right_end=DR),
    material="steel sheet",
    colour="#141416",
    finish="black powder coat, fine matt grain, light grey print",
    refs=[("DDT2", "whole plate with sockets and words"), ("M9", "places of the sockets"), ("DJW2", "sockets close")],
    detail=["Carries the sockets, the switch, two pan screws between the RCA sockets and one black screw over the USB socket."],
    build=["Upright sheet across the recess."],
)
P.part(
    "recess_roof",
    "Roof of the recess",
    "panel",
    dict(w=DR, d=end(rec_w, "width of the recess"), h=SHEET),
    look=dict(type="plate"),
    profile=dict(what="flat sheet", c="photo", src="DDT2", tol=1.0, solids=[dict(box=[float(DR), rec_w, t_])]),
    material="steel sheet",
    colour="#141416",
    finish="black powder coat",
    refs=[("DDT2", "roof with the cable clip and two round screw heads"), ("M9", "its height")],
    detail=["Two round-head screws stick out below, beside the clip and near the rear."],
    build=["Sheet over the recess."],
)
P.part(
    "recess_side",
    "Side wall of the recess",
    "panel",
    dict(w=DR, d=SHEET, h=H - ROOF - FOOT),
    look=dict(type="plate"),
    profile=dict(
        what="flat sheet", c="photo", src="DDT2", tol=1.0, solids=[dict(box=[float(DR) - t_, t_, h_ - float(ROOF) - f_])]
    ),
    material="steel sheet",
    colour="#141416",
    finish="black powder coat",
    refs=[("DDT2", "both side walls"), ("DJW2", "front one")],
    build=["One at the front and one at the rear of the recess."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=est(20, "called wide and slim in the Digital DJ Tips test; not seen in any picture", 6), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("DDTP", "words: wide rubber feet"), ("DDT2", "dark pieces under the socket plate, and the gap over the shiny desk")],
    build=["Low cylinder."],
    unknown=["size, shape and places: no picture of the underside"],
)
cross = lambda z, w=2.6: [dict(box=[w, 0.55, 2], at=[0, 0, z], cut=True), dict(box=[0.55, w, 2], at=[0, 0, z], cut=True)]
P.part(
    "screw_lid",
    "Lid screw, countersunk, cross recess",
    "screw",
    dict(dia=T["s1"].w, h=est(0.15, "flush with the lid; only its rim shows", 0.15)),
    dims=dict(cross_w=photo(2.7, "DDT1", "cross recess", 0.4)),
    profile=dict(
        what="flat head",
        c="photo",
        src="DJW1",
        tol=0.3,
        solids=[dict(rz=[[0, -1.2], [1.6, -1.2], [2.75, 0], [2.6, 0.12], [0, 0.15]])] + cross(-0.9),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0e0e0f",
    finish="black oxide, slight shine",
    refs=[("FLAT", "size and place"), ("DJW1", "corner screw close"), ("DDT1", "front edge screws")],
    build=["Lathe, then cut the cross."],
)
P.part(
    "screw_side",
    "Case screw, countersunk, cross recess, front, rear and ends",
    "screw",
    dict(dia=photo(5.7, "DDT2", "head on the solved photo, 5.6 and 5.9", 0.3), h=est(0.2, "flush", 0.2)),
    dims=dict(cross_w=photo(2.7, "DDT2", "cross recess", 0.4)),
    profile=dict(
        what="flat head",
        c="photo",
        src="DDT2",
        tol=0.4,
        solids=[dict(rz=[[0, -1.2], [1.6, -1.2], [2.95, 0], [2.8, 0.15], [0, 0.2]])] + cross(-0.8),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0e0e0f",
    finish="black oxide, slight shine",
    refs=[("DDT2", "two at the right end"), ("SV1", "four in the front edge"), ("SV2", "four in the rear edge")],
    build=["Lathe, then cut the cross."],
)
P.part(
    "screw_rca",
    "Screw between the RCA sockets, pan head",
    "screw",
    dict(dia=photo(6.6, "DDT2", "head on the solved photo", 0.4), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(cross_w=photo(3.0, "DDT2", "cross recess", 0.4)),
    profile=dict(
        what="pan head",
        c="photo",
        src="DDT2",
        tol=0.5,
        solids=[dict(rz=[[0, 0], [3.3, 0], [3.3, 1.1], [2.6, 1.8], [1.4, 2.0], [0, 2.0]])] + cross(1.0, 3.0),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0b0b0c",
    finish="shiny black",
    refs=[("DDT2", "both"), ("DJW2", "one of them close")],
    build=["Lathe, then cut the cross."],
)
P.part(
    "threaded_hole",
    "Threaded hole for the mounting plates",
    "screw",
    dict(dia=photo(3.35, "DDT2", "hole on the solved photo", 0.3), h=est(0.05, "flush ring so that the hole shows", 0.05)),
    look=dict(type="screw"),
    profile=dict(what="dark hole", c="photo", src="DDT2", tol=0.5, solids=[dict(cyl=[3.35, 0.05])]),
    material="pressed-in steel thread, black",
    colour="#020203",
    finish="dark hole with a soft dent round it",
    refs=[("DDT2", "four at the right end"), ("SV3", "four at the left end"), ("DJW2", "three of them close")],
    build=["Hole 4 mm deep; a soft round dent 5.5 mm wide leads into it."],
    unknown=["thread size (M4 est)"],
)
P.part(
    "cable_clip",
    "Strain relief clip for the USB cable",
    "cable",
    dict(
        w=photo(9.5, "DJW2", "width of the strip", 1.5),
        d=photo(14, "DDT2", "strip and loop", 1.5),
        h=photo(6.5, "DDT2", "loop under the roof", 1.0),
    ),
    dims=dict(strip_t=photo(1.2, "DDT2", "strip", 0.3)),
    profile=dict(
        what="nylon P-clip hanging from the roof: loop toward the rear, open strip screwed on",
        c="photo",
        src="DDT2",
        tol=1.0,
        solids=[
            dict(
                pts=[[3.1 * math.cos(math.radians(a)) + 3.5, 3.2 + 3.1 * math.sin(math.radians(a))] for a in range(-200, 91, 15)]
                + [[-7, 6.3], [-7, 5.1], [3.3, 5.1]]
                + [[2.0 * math.cos(math.radians(a)) + 3.5, 3.2 + 2.0 * math.sin(math.radians(a))] for a in range(75, -201, -15)],
                d=9.5,
                turn=90,
            ),
        ],
    ),
    look=dict(type="cable"),
    material="milky clear nylon",
    colour="#c9cbc8",
    finish="satin, see-through at the edge",
    refs=[("DDT2", "side view"), ("DJW2", "from below"), ("M9", "number 43 in the drawing")],
    build=["Bend a 1.2 mm strip to a P."],
    mount="one round-head screw into the roof",
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(
        w=photo(7.0, "SV3", "slot in the left end", 0.5),
        hgt=photo(2.9, "SV3", "slot in the left end", 0.5),
        recess=est(4, "usual slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the end plate",
    colour="#030303",
    finish="dark",
    refs=[("SV3", "slot, two small holes and padlock sign"), ("DET1", "the same close, with the mounting plate round it")],
    detail=["White padlock sign with a K above it, two small round holes above left and right."],
    build=["Cut through the sheet."],
)

P.part(
    "lock_hole",
    "Small round hole beside the security slot",
    "screw",
    dict(dia=photo(2.4, "SV3", "left end laid flat", 0.5), h=est(0.05, "flush disc so that the hole shows", 0.05)),
    look=dict(type="screw"),
    profile=dict(what="dark hole", c="photo", src="SV3", tol=0.5, solids=[dict(cyl=[2.4, 0.05])]),
    material="hole in the end plate",
    colour="#020203",
    finish="dark",
    refs=[("SV3", "two, left and right above the slot"), ("DET1", "the same close"), ("ANGR", "both")],
    build=["Hole through the sheet."],
)
P.part(
    "screw_roof",
    "Round-head screw in the roof of the recess",
    "screw",
    dict(dia=photo(5.6, "DDT2", "heads under the roof", 0.8), h=est(1.8, "usual round head", 0.5)),
    look=dict(type="screw"),
    profile=dict(what="round head", c="photo", src="DDT2", tol=0.8, rz=[[0, 0], [2.8, 0], [2.6, 0.8], [1.8, 1.5], [0, 1.8]]),
    material="steel, black",
    colour="#0b0b0c",
    finish="shiny black",
    refs=[("DDT2", "three: one holds the cable clip"), ("DJW2", "one beside the clip")],
    build=["Lathe."],
)

# ---- 5. pieces: controls -------------------------------------------------------------------------------------------------
turn = dict(kind="rotate", axis="z", range_deg=drw(300, "M9", "eleven marks from -150 to 150 degrees", 5))
P.part(
    "knob_small",
    "Effect and filter knob",
    "knob",
    dict(dia=end(12.8, "rubber body at its foot"), skirt_dia=T["fxkl1"].w, h=HS, top_dia=end(10.2, "flat top")),
    dims=dict(
        opening_dia=flat(17.4, "dark hole round the skirt", 0.5),
        pointer_w=photo(1.35, "DDT1", "white bar", 0.2),
        pointer_len=photo(5.2, "DDT1", "from the rim to the middle", 0.4),
        pointer_rises_above_cap=end(0.4, "pointer over the top"),
        groove_count=photo(12, "FLAT+DJW1", "one every 30 degrees, one of them under the pointer", 0),
        groove_w=photo(1.3, "DJW2", "groove", 0.25),
        groove_deep=est(0.5, "seen at the rim", 0.2),
    ),
    profile=dict(
        what="white skirt, black rubber body with grooves, white pointer; heights from the top face",
        c="drw",
        src="M9",
        tol=0.25,
        solids=[dict(rz=SB, colour=RUB)]
        + grooves(12, 6.4, 5.6, 4.6, 18.1, 1.4, 0.5)
        + [
            dict(rz=SK, colour=WHITE),
            dict(box=[1.35, 5.4, 0.7], at=[0, -2.9, 18.6], colour="#f4f4f2"),
            dict(box=[1.35, 0.7, 2.4], at=[0, -5.25, 16.6], colour="#f4f4f2"),
        ],
    ),
    look=dict(type="knob", style="knob_pointer fluted white ring", cap_color=RUB, body_color="#0f0f10", ring_color=WHITE),
    material="black rubber on a white plastic skirt",
    colour=RUB,
    finish="rubber matt, skirt satin",
    motion=turn,
    mount="push fit on a pot shaft",
    refs=[("M9", "side view and plan"), ("DJW1", "close, lit"), ("DDT1", "pointer and skirt"), ("DJW2", "grooves from the side")],
    detail=[
        "The rubber leans in slightly to the top; the grooves are round, stop 1.5 mm above the skirt and run out at the rim.",
        "The white pointer lies on the top and turns down over the rim.",
    ],
    build=["Turn skirt and body as two pieces.", "Cut the grooves.", "Lay the pointer on the top."],
    unknown=["shaft"],
)
P.part(
    "knob_large",
    "LOOP and FX SELECT knob",
    "encoder",
    dict(dia=end(16.0, "rubber body at its foot"), skirt_dia=T["loopl"].w, h=HL, top_dia=end(13.2, "rim of the top")),
    dims=dict(
        opening_dia=flat(20.4, "dark hole round the skirt", 0.5),
        dish_deep=photo(1.1, "DJW1", "dished top", 0.4),
        groove_count=photo(14, "DJW1", "side of the knob laid flat: one every 25 to 26 degrees", 1),
        groove_w=photo(1.3, "DJW1", "groove", 0.25),
        groove_deep=est(0.5, "seen at the rim", 0.2),
    ),
    profile=dict(
        what="white skirt, black rubber body with grooves, dished top; heights from the top face",
        c="drw",
        src="M9",
        tol=0.25,
        solids=[dict(rz=LB, colour=RUB)] + grooves(14, 8.0, 7.15, 5.2, 18.7, 1.5, 0.5) + [dict(rz=LK, colour=WHITE)],
    ),
    look=dict(type="encoder", style="large fluted no_pointer white ring", cap_color=RUB, body_color="#0f0f10", ring_color=WHITE),
    material="black rubber on a white plastic skirt",
    colour=RUB,
    finish="rubber matt, skirt satin",
    motion=dict(kind="rotate", axis="z", range_deg=360, press=True, note="endless encoder with a push switch"),
    refs=[("M9", "side view and plan"), ("DJW1", "close"), ("DDT1", "dished top and skirt"), ("M10", "endless, with push")],
    detail=["No pointer. The top is dished like a shallow bowl with a soft rim."],
    build=["Turn skirt and body as two pieces.", "Cut the grooves."],
)
P.part(
    "nav_knob",
    "NAV knob",
    "encoder",
    dict(dia=end(18.4, "black body at its foot"), h=HN, top_dia=end(14.3, "flat top")),
    dims=dict(
        opening_dia=flat(20.5, "inner edge of the light ring", 0.6),
        groove_count=photo(12, "SV1+DDT1", "from the places of the bright spots at the foot: one every 30 degrees", 2),
        chamfer_h=end(1.65, "slope at the top"),
    ),
    profile=dict(
        what="black plastic with grooves and a shiny turned top; heights from the lid",
        c="drw",
        src="M9",
        tol=0.3,
        solids=[dict(rz=NB, colour="#0d0d0f"), dict(rz=NC, colour="#232326")] + grooves(12, 9.2, 8.6, 1.6, 16.2, 1.9, 0.5),
    ),
    look=dict(type="encoder", style="large fluted", cap_color="#1b1b1e", body_color="#0d0d0f"),
    material="plastic",
    colour="#0d0d0f",
    finish="gloss black, top face turned with fine rings that shine like a fan",
    motion=dict(kind="rotate", axis="z", range_deg=360, press=True, note="endless encoder with a push switch"),
    refs=[("M9", "side view and plan"), ("DDT1", "close"), ("DJW1", "shiny top"), ("GJ", "plastic, not rubber")],
    detail=["The grooves cut into the sloped edge of the top, so its rim is scalloped."],
    build=["Turn the body, cut the grooves, turn the top with a radial shine."],
)
P.part(
    "nav_ring",
    "NAV light ring",
    "ring",
    dict(dia=T["navring"].w, h=photo(0.3, "SV3+ANGL", "its top lies 0.5 to 0.6 mm above the lid on two solved pictures", 0.3)),
    dims=dict(inner_dia=flat(20.5, "inner edge", 0.6)),
    profile=dict(
        what="flat ring",
        c="photo",
        src="FLAT",
        tol=0.4,
        rz=[[10.1, 0], [12.58, 0], [12.58, 0.2], [12.4, 0.3], [10.2, 0.3], [10.1, 0.2], [10.1, 0]],
    ),
    look=dict(type="ring"),
    material="milky clear plastic",
    colour="#cfdcda",
    finish="satin",
    light=dict(colour="#e6f1ff", where="the whole ring glows white with a blue rim", off="pale grey-green"),
    refs=[("FLAT", "size"), ("DJW1", "lit"), ("DDT1", "off")],
    build=["Flat ring round the knob."],
)
PX0, PX1, PY0, PY1 = 142.7, 177.5, 60.5, 106.2
P.part(
    "nav_plate",
    "Raised plate under the NAV knob",
    "panel",
    dict(w=flat(PX1 - PX0, tol=0.5), d=flat(PY1 - PY0, tol=0.5), h=photo(0.8, "DDT1", "edge seen from the side", 0.4)),
    dims=dict(corner_r=flat(17.4, tol=0.5), opening_dia=flat(25.3, "seat of the light ring", 0.4)),
    profile=dict(
        what="stadium with a sloped edge and a hole for the light ring",
        c="photo",
        src="FLAT",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0, 0.3], [0.9, 0.8]], w=PX1 - PX0, d=PY1 - PY0, r=17.39),
            dict(cyl=[25.2, 5], at=[0, 77.9 - (PY0 + PY1) / 2, 0.3], cut=True),
        ],
    ),
    look=dict(type="plate", style="raised"),
    material="ABS (est)",
    colour="#141416",
    finish="satin black",
    refs=[("FLAT", "outline"), ("DDT1", "raised edge"), ("DJW1", "whole plate with NAV")],
    detail=["Long oval, round at both ends, with a sloped edge all round."],
    build=["Stadium, 0.8 mm high, sloped edge."],
)
P.part(
    "mid_panel",
    "Gloss middle panel",
    "panel",
    dict(
        w=flat(84.6, tol=0.5),
        d=flat(71.8, tol=0.5),
        h=est(0.12, "printed or thin foil: no step is seen in the close photo", 0.12),
    ),
    dims=dict(corner_r=flat(5.5, tol=0.6)),
    profile=dict(what="thin rounded sheet", c="photo", src="FLAT", tol=0.5, solids=[dict(box=[84.6, 71.8, 0.12], r=5.5)]),
    look=dict(type="plate"),
    material="gloss print or foil",
    colour="#0a0a0b",
    finish="high gloss black with a fine grey outline",
    refs=[("FLAT", "outline"), ("DDT1", "mirrors the levers"), ("DJW1", "outline and words")],
    detail=["Its fine outline is grey, about 0.3 mm."],
    build=["Rounded rectangle on the lid, mirror-like."],
)
P.part(
    "bezel_lever",
    "Lever frame",
    "bezel",
    dict(
        w=prod(21.35, "outer edge of the frame, camera solved"),
        d=prod(22.4, "outer edge of the frame, camera solved: 23.2 and 21.5", 0.8),
        h=photo(0.8, "DDT1", "frame over the lid", 0.3),
    ),
    dims=dict(opening_w=prod(16.4, "inner edge"), opening_d=prod(18.0, "inner edge", 0.6), corner_r=prod(2.6, "outer corner")),
    profile=dict(
        what="frame with a sunk black well",
        c="photo",
        src="DJW1",
        tol=0.6,
        solids=[
            dict(inset=[[0, 0], [0, 0.4], [0.5, 0.8]], w=21.35, d=22.4, r=2.6),
            dict(box=[16.4, 18.0, 4], r=1.8, at=[0, 0, -2.5], cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("DJW1", "all four"), ("DDT1", "pitch frame close"), ("M9", "plan")],
    build=["Rounded frame, open in the middle."],
)
P.part(
    "well_lever",
    "Black well under a lever",
    "other",
    dict(w=prod(16.9), d=prod(18.4, tol=0.8), h=est(1.0, "closed by the switch body, only black is seen", 1.0)),
    look=dict(type="other"),
    profile=dict(what="flat black floor", c="est", src="DDT1", tol=1.0, solids=[dict(box=[16.9, 18.4, 1.0], r=1.8)]),
    material="switch body, plastic",
    colour="#050506",
    finish="matt black",
    refs=[("DDT1", "dark floor round the lever"), ("DJW1", "sloped floor under the deck lever")],
    build=["Dark floor 6 mm below the lid."],
    unknown=["real depth"],
)
LEV = [dict(pts=[[-5.6, -5.5], [5.6, -5.5], [5.2, 13.4], [4.6, 14.1], [-4.6, 14.1], [-5.2, 13.4]], d=9)]
LEVW = [dict(side=[[-3.5, -5.5], [3.5, -5.5], [2.75, 13.4], [2.1, 14.1], [-2.1, 14.1], [-2.75, 13.4]], w=20)]
lever = lambda lean: [
    dict(LEV[0], round=0.5, within=LEVW[0]),
    dict(cyl=[15.6, 15.4], axis=[1, 0, 0], at=[-7.7, 0, -10.1], colour="#1c1c1e"),
]
P.part(
    "lever",
    "Lever cap: pitch and deck switch",
    "lever",
    dict(
        w=photo(
            11.0, "DJW1+ANGL", "width of the paddle at the lid: edges of both deck levers fitted in two solved pictures", 0.6
        ),
        d=end(6.8, "thickness at the lid"),
        h=PADH,
    ),
    dims=dict(
        top_w=photo(10.4, "DJW1+ANGL", "width at the top", 0.6),
        top_d=end(5.4, "thickness at the top"),
        drum_dia=est(
            15.6,
            "smooth round drum that the paddle stands on; only its top is seen in the well, 2.3 mm below the lid, and the paddle turns about a line 10 mm below the lid",
            2.5,
        ),
        drum_w=photo(15.4, "DJW1", "drum in the well", 1.0),
        drum_top_below_lid=photo(2.3, "DJW1", "top of the drum", 1.0),
    ),
    profile=dict(
        what="flat paddle, a little narrower at the top; heights from the lid", c="drw", src="M9", tol=0.5, solids=lever(0)
    ),
    look=dict(type="paddle_lever", cap=dict(color="#111113")),
    material="plastic",
    colour="#111113",
    finish="satin black, soft edges",
    motion=dict(
        kind="tilt",
        axis="x",
        range_deg=photo(
            32,
            "DJW1+ANGL",
            "the deck levers lean 15.3 and 16.2 degrees to the rear, edges fitted in two solved pictures; the other side taken as equal",
            6,
        ),
    ),
    refs=[
        ("M9", "side view, both positions"),
        ("DJW1", "all four"),
        ("DDT1", "pitch lever close"),
        ("DJW2", "end view of the pitch lever"),
    ],
    detail=[
        "Pitch: springs back to the middle from both sides. Deck switch: stays in one of two places, leaning to the rear (A, B) or to the player (C, D)."
    ],
    build=["Tapered paddle with soft edges on a smooth round drum that turns in the well."],
)
OFFK = "Off: neutral light grey, a little see-through, dark lettering inside. Lit: the whole key glows."


def key(id, name, w, d, ow, od, light, refs, h=KEYH, **kw):
    a, b = float(w), float(d)
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=h, corner_r=photo(1.2, "DDT1", "upright corners", 0.3)),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=photo(1.5, "DDT1", "hole in the lid", 0.4),
            chamfer=photo(1.4, "DDT1", "wide slope round the top", 0.4),
        ),
        profile=dict(
            kind="inset",
            what="rounded box with a wide sloped edge; heights from the lid",
            c="photo",
            src="DDT1",
            tol=0.4,
            inset=[[0, -1.0], [0, float(h) - 0.75], [0.15, float(h) - 0.6], [1.35, float(h)]],
        ),
        look=dict(type="button", style="lit_full rect", light=light, cap_color="#b9babd"),
        material="milky clear plastic",
        colour="#b9babd",
        finish="satin",
        light=dict(colour=light, where="the whole key", off="#b9babd"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        detail=[OFFK, "A wide slope runs round the flat top; the end faces look a little darker."],
        refs=refs,
        build=["Rounded box with a 1.4 mm sloped edge.", "Lettering dark, printed on the top."],
        **kw,
    )


key(
    "key_on",
    "ON key",
    T["onl1"].w,
    T["onl1"].h,
    drw(22.5, "M9", "opening", 0.4),
    drw(11.1, "M9", "opening", 0.4),
    "#7d80ff",
    [("FLAT", "plan"), ("DDT1", "off and lit, close"), ("DJW1", "lit"), ("M9", "opening")],
)
key(
    "key_sync",
    "SYNC key",
    T["cuel1"].w,
    T["cuel1"].h,
    drw(22.6, "M9", "opening", 0.4),
    drw(11.2, "M9", "opening", 0.4),
    "#a6e010",
    [("FLAT", "plan"), ("DDT1", "off, close"), ("DJW1", "lit"), ("M9", "opening")],
)
key(
    "key_cue",
    "CUE key",
    T["cuel1"].w,
    T["cuel1"].h,
    drw(22.6, "M9", "opening", 0.4),
    drw(11.2, "M9", "opening", 0.4),
    "#f8b010",
    [("FLAT", "plan"), ("DDT1", "off, close"), ("DJW1", "lit"), ("M9", "opening")],
)
P.part(
    "play_cap",
    "PLAY / PAUSE key",
    "button",
    dict(
        dia=T["playcapl"].w,
        h=photo(
            1.6,
            "DJW1",
            "height at which the sign and the top disc stand over the middle of the ring, both decks: 1.4 to 1.8",
            0.4,
        ),
    ),
    dims=dict(opening_dia=flat(31.9, "hole in the lid", 0.4), chamfer=photo(1.1, "DDT1", "polished slope", 0.3)),
    profile=dict(
        kind="revolve",
        what="flat disc with a polished slope; heights from the lid",
        c="photo",
        src="DDT1",
        tol=0.5,
        rz=[[0, -1], [12.93, -1], [12.93, 0.6], [12.85, 0.7], [11.8, 1.6], [0, 1.6]],
    ),
    look=dict(type="button", style="transport metal_bezel", light="#ff3b3b", cap_color="#151517"),
    material="plastic with a turned metal-look top",
    colour="#151517",
    finish="black, fine turned rings that shine like a fan, polished edge",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("DDT1", "very close"), ("DJW1", "both, lit"), ("FLAT", "plan"), ("M9", "plan")],
    detail=["The key itself does not light; only the ring round it does.", "Silver-grey play and pause sign in the middle."],
    build=["Low cylinder with a 45 degree polished edge.", "Radial anisotropic shine on the top."],
)
P.part(
    "play_ring",
    "PLAY light ring",
    "ring",
    dict(dia=T["playl"].w, h=photo(0.4, "DDT1", "nearly flush with the lid", 0.3)),
    dims=dict(inner_dia=flat(26.6, "inner edge, a dark gap to the key", 0.6)),
    profile=dict(
        what="flat ring",
        c="photo",
        src="FLAT",
        tol=0.4,
        rz=[[13.3, -1], [15.76, -1], [15.76, 0.2], [15.5, 0.4], [13.4, 0.4], [13.3, 0.3], [13.3, -1]],
    ),
    look=dict(type="ring"),
    material="milky clear plastic",
    colour="#c3cad2",
    finish="satin",
    light=dict(colour="#ff4a4a", where="the whole ring glows red", off="pale blue-grey"),
    refs=[("FLAT", "size; the early unit glows green"), ("DDT1", "lit red, close"), ("DJW1", "both lit red"), ("SV1", "off")],
    build=["Flat ring round the key."],
)
for bid, bname, lens, lit, words in (
    ("button_load", "LOAD button", "#b9691c", "#f08a1a", "LOAD glows orange; off the lens is dull amber-brown."),
    (
        "button_round",
        "VIEW, IN/OUT and SHIFT button",
        "#8f9290",
        "#dff0d8",
        "VIEW, IN/OUT and SHIFT glow greenish white; off the lens is grey.",
    ),
):
    P.part(
        bid,
        bname + ", round, with a light in the middle",
        "button",
        dict(
            dia=T["loadl"].w,
            h=photo(1.6, "DDT1", "domed ring over the panel; the lens stands 1.1 mm up on the solved DJWORX photo", 0.4),
        ),
        dims=dict(opening_dia=drw(10.97, "M9", "hole in the panel", 0.3), lens_dia=drw(3.9, "M9", "inner circle", 0.4)),
        profile=dict(
            what="domed black ring, dished to a round lens; heights from the lid",
            c="photo",
            src="DDT1",
            tol=0.5,
            solids=[
                dict(rz=[[0, -1], [4.75, -1], [4.75, 0.6], [4.4, 1.2], [3.6, 1.6], [2.7, 1.5], [1.95, 1.05], [0, 1.05]]),
                dict(cyl=[3.9, 0.12], at=[0, 0, 1.0], colour=lens),
            ],
        ),
        look=dict(type="button", style="round rubber", light=lit, cap_color="#111113"),
        material="plastic",
        colour="#111113",
        finish="satin black",
        light=None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=[("M9", "plan"), ("DJW1", "LOAD, VIEW and SHIFT close"), ("DDT1", "from the side"), ("FLAT", "place")],
        detail=["Only the lens in the middle glows.", words],
        build=["Domed ring with a small lens sunk in the middle."],
    )
for wid, wname, wcol in (
    ("window_lit", "Deck window, lit (A, B)", "#2f8fe8"),
    ("window_off", "Deck window, off (C, D)", "#8d9196"),
):
    P.part(
        wid,
        wname,
        "lens",
        dict(w=flat(5.1, tol=0.4), d=flat(3.1, tol=0.4), h=est(0.05, "flush", 0.05)),
        look=dict(type="led_meter", style="gloss window", leds=dict(count=1)),
        profile=dict(
            what="flush window", c="photo", src="FLAT", tol=0.4, solids=[dict(box=[5.1, 3.1, 0.2], at=[0, 0, 0], r=0.3)]
        ),
        material="clear window in the gloss panel",
        colour=wcol,
        finish="gloss",
        refs=[("DJW1", "A and B lit blue"), ("FLAT", "place"), ("M9", "place")],
        detail=[
            "The deck that is chosen glows blue behind a dark letter, the other one is a grey window: the same piece in two states.",
            "A over C at the left lever, B over D at the right lever.",
        ],
        build=["Flush coloured window with a dark letter."],
    )

# ---- 6. pieces: sockets --------------------------------------------------------------------------------------------------
rca = lambda c: [
    dict(rz=[[0, 0], [5.0, 0], [5.0, 1.0], [0, 1.0]], colour="#0c0c0d"),
    dict(rz=[[3.4, 1], [4.0, 1], [4.0, 4.4], [3.8, 4.7], [3.4, 4.7], [3.4, 1]], colour="#c7c2b3", metal=True),
    dict(rz=[[1.8, 1], [3.4, 1], [3.4, 4.5], [1.8, 4.5], [1.8, 1]], colour=c),
    dict(cyl=[3.6, 2], at=[0, 0, 0.6], colour="#1a0608"),
]
for n, c in (("white", "#eceaf0"), ("red", "#c21a2c")):
    P.part(
        f"rca_{n}",
        f"RCA socket, {n}",
        "socket",
        dict(
            dia=end(10.05, "outer circle"),
            protrude=photo(4.7, "DDT2", "how far the rims stand off their places on the plate, six sockets: 4.0 to 5.3", 1.0),
        ),
        look=dict(type="socket", style=f"rca_{n}"),
        dims=dict(barrel_dia=end(8.0, "ring"), hole_dia=end(4.0, "inner circle")),
        profile=dict(
            what="black bush, nickel barrel, coloured core; heights from the plate", c="drw", src="M9", tol=0.5, solids=rca(c)
        ),
        standard="rca-phono-socket",
        material="nickel-plated steel, plastic core",
        colour="#c7c2b3",
        finish="polished nickel",
        refs=[("DDT2", "all eight"), ("M9", "places and circles"), ("DJW2", "four of them close")],
        build=["Bush, barrel, core and hole."],
    )
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=end(12.1, "metal shell"),
        hgt=end(11.2, "metal shell"),
        protrude=est(0.4, "shell edge just stands out of the plate", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel-plated steel, white core",
    colour="#b9bab8",
    finish="polished",
    profile=dict(
        what="metal frame with a white core",
        c="drw",
        src="M9",
        tol=0.4,
        solids=[
            dict(box=[12.1, 11.2, 0.4], r=0.2, colour="#b9bab8", metal=True),
            dict(pts=[[-4.2, 0], [4.2, 0], [4.2, 0.1], [-4.2, 0.1]], d=7.6, at=[0, 0, 0.36], colour="#060607"),
            dict(box=[5.6, 3.1, 0.3], at=[0, 0, 0.4], colour="#efefec"),
        ],
    ),
    refs=[("DDT2", "straight view"), ("M9", "place and size")],
    build=["Shell, dark opening, white tongue."],
)
P.part(
    "midi_switch",
    "MIDI channel slide switch C / C1 / C2",
    "switch",
    dict(w=end(7.26, "slot"), hgt=end(3.5, "slot"), protrude=est(0.3, "the slider ends inside the plate", 0.5)),
    look=dict(type="switch", style="slide", position=0.5),
    dims=dict(slider_w=photo(3.0, "DDT2", "ribbed slider", 0.5)),
    profile=dict(
        what="slot with a ribbed slider",
        c="drw",
        src="M9",
        tol=0.4,
        solids=[
            dict(box=[7.26, 3.5, 0.05], colour="#020202"),
            dict(box=[3.0, 3.1, 0.3], colour="#17171a"),
            dict(box=[0.35, 3.1, 0.55], at=[-0.9, 0, 0], colour="#17171a"),
            dict(box=[0.35, 3.1, 0.55], colour="#17171a"),
            dict(box=[0.35, 3.1, 0.55], at=[0.9, 0, 0], colour="#17171a"),
        ],
    ),
    material="plastic",
    colour="#17171a",
    finish="matt black",
    motion=dict(kind="slide", travel_mm=est(4.0, "slot less slider", 0.7)),
    refs=[("DDT2", "slot with words"), ("M9", "place"), ("M10", "three channels")],
    detail=["Three places: C left, C1 middle, C2 right."],
    build=["Slot 7.3 x 3.5 mm with a ribbed slider."],
)

# ---- 7. places: case -----------------------------------------------------------------------------------------------------
w2, d2 = float(W) / 2, d_ / 2
P.place("lower_case", "body", w2, d2, f_)
P.place("top_cover", "cover", w2, d2, h_ - t_)
P.place("lid_lip", "lid_front", w2, d_ - t_ / 2, zs, parent="cover")
P.place("lid_lip", "lid_rear", w2, t_ / 2, zs, parent="cover")
P.place("end_right", "end_right", 320 - t_ / 2, d2, f_, parent="body")
P.place("end_left", "end_left", t_ / 2, d2, f_, parent="body")
P.place("socket_plate", "socket_plate", RX - t_ / 2, (REC0 + REC1) / 2, f_, parent="body")
P.place("recess_roof", "recess_roof", RX + float(DR) / 2 - t_ / 2, (REC0 + REC1) / 2, h_ - float(ROOF), parent="body")
P.place("recess_side", "recess_side_rear", RX + float(DR) / 2 - t_ / 2, REC0 - t_ / 2, f_, parent="body")
P.place("recess_side", "recess_side_front", RX + float(DR) / 2 - t_ / 2, REC1 + t_ / 2, f_, parent="body")
for n, x, y in (("rl", 25, 20), ("rr", 262, 20), ("fl", 25, 110), ("fr", 262, 110)):
    P.place("foot", f"foot_{n}", est(x, "usual place, not seen", 15), est(y, "usual place, not seen", 10), 0, parent="body")
P.place("mid_panel", "mid_panel", flat(160.2), flat(41.9), h_, parent="cover")
P.place("nav_plate", "nav_plate", flat(160.1), flat((PY0 + PY1) / 2), h_, parent="cover")
NAV = (flat(160.05), flat(77.9))
P.place("nav_ring", "nav_ring", *NAV, h_ + 0.3, parent="nav_plate")
for i, s in enumerate(("s1", "s2", "s3", "s4", "s5", "s6")):
    P.place("screw_lid", f"lid_screw_{i + 1}", T[s].x, T[s].y, h_, parent="cover", face="top")
SCF = [photo(v, "ANGL+SV3", "front edge of the lid, mean of two solved pictures", 1.0) for v in (41.8, 109.9, 215.3, 282.8)]
for i, x in enumerate(SCF):
    P.place("screw_side", f"front_screw_{i + 1}", x, d_, h_ - 8.3, parent="cover", face="front")
SCR = [photo(v, "SV2", "rear edge of the lid", 1.5) for v in (34.7, 111.2, 210.4, 285.8)]
for i, x in enumerate(SCR):
    P.place("screw_side", f"rear_screw_{i + 1}", x, 0, h_ - 8.3, parent="cover", face="rear")
ENDH = dict(screw_y0=15.7, screw_y1=114.1, hole_y0=24.45, hole_y1=105.35, z=58.3, low_y0=3.6, low_y1=125.2, low_z=7.5)
for s, x in (("right", 320.0), ("left", 0.0)):
    for i, y in enumerate((ENDH["screw_y0"], ENDH["screw_y1"])):
        P.place(
            "screw_side",
            f"{s}_screw_{i + 1}",
            x,
            photo(y, "ANGL+SV3", "right end on the maker picture; the left end is the same on the Sonovente photo", 0.5),
            ENDH["z"],
            parent=f"end_{s}",
            face=s,
        )
    for i, y in enumerate((ENDH["hole_y0"], ENDH["hole_y1"])):
        P.place(
            "threaded_hole",
            f"{s}_thread_top_{i + 1}",
            x,
            photo(y, "ANGL+SV3", "right end on the maker picture; the left end is the same on the Sonovente photo", 0.5),
            ENDH["z"],
            parent=f"end_{s}",
            face=s,
        )
    for i, y in enumerate((ENDH["low_y0"], ENDH["low_y1"])):
        P.place(
            "threaded_hole",
            f"{s}_thread_low_{i + 1}",
            x,
            photo(y, "ANGL+SV3", "right end on the maker picture; the left end is the same on the Sonovente photo", 0.5),
            ENDH["low_z"],
            parent=f"end_{s}",
            face=s,
        )
for n, y, z in (("rear", 18.45, 19.9), ("front", 31.3, 20.3)):
    P.place(
        "lock_hole",
        f"lock_hole_{n}",
        0,
        photo(y, "SV3", "left end laid flat", 0.6),
        photo(z, "SV3", "left end laid flat", 0.6),
        parent="end_left",
        face="left",
    )
zt = lambda yy: h_ - (yy - 19.39)  # height of a mark of the end drawing (mm below the knob tops) above the desk
ry = lambda xf: 130 - xf
for i, xf in enumerate((70.5, 98.4)):
    P.place(
        "screw_rca",
        f"rca_screw_{i + 1}",
        RX,
        end(ry(xf), "middle of four RCA sockets"),
        photo(23.6, "DDT2", "between the rows", 0.6),
        parent="socket_plate",
        face="right",
    )
P.place(
    "screw_side",
    "usb_screw",
    RX,
    photo(98.5, "DDT2", "over the USB socket", 0.6),
    photo(24.3, "DDT2", "over the USB socket", 0.6),
    parent="socket_plate",
    face="right",
)
for n, y in (("a", 90.5), ("b", 34.5)):
    P.place(
        "screw_roof",
        f"roof_screw_{n}",
        320 - 14,
        photo(y, "DDT2", "under the roof", 2.5),
        h_ - float(ROOF),
        parent="recess_roof",
        axis=(0, 0, -1),
    )
P.place(
    "screw_roof",
    "clip_screw",
    320 - 14,
    photo(107.5, "DDT2", "through the strip of the clip", 2.0),
    h_ - float(ROOF) - 2.7,
    parent="cable_clip",
    axis=(0, 0, -1),
)
P.place(
    "cable_clip", "cable_clip", 320 - 12, photo(ry(35.5), "M9", "number 43", 1.5), h_ - float(ROOF) - 6.4, parent="recess_roof"
)

# ---- 8. places: controls -------------------------------------------------------------------------------------------------
KX = {"deck_left": (20.55, 47.55, 74.5, 101.6), "deck_right": (218.3, 245.3, 272.4, 299.35)}
OX = {"deck_left": (21.0, 48.2, 75.1, 102.0), "deck_right": (218.2, 245.2, 272.3, 299.2)}
CX = {"deck_left": (60.6, 93.65, 126.95), "deck_right": (233.3, 266.25, 299.4)}
LX = {"deck_left": (52.55, 78.4, 104.6), "deck_right": (215.4, 241.45, 267.4)}
PL = {"deck_left": (24.8, 105.75), "deck_right": (197.3, 105.9)}
PB = {"deck_left": (20.45, 69.1), "deck_right": (299.4, 69.1)}
DL = {"deck_left": (136.75, 18.45), "deck_right": (183.1, 18.45)}
RB = {"deck_left": 136.7, "deck_right": 183.35}
for s in ("deck_left", "deck_right"):
    q = "left" if s == "deck_left" else "right"
    n0 = 0 if s == "deck_left" else 20
    for i in range(4):
        P.put(
            "knob_small",
            f"{s}.fx{i + 1}",
            (flat(KX[s][i]), flat(22.7)),
            s,
            f"Effect knob {i + 1}, {q}",
            sublabel=str(i + 1),
            scale=dict(ticks=11, r_mm=9.4),
            manual_ref="p.10 effect knobs",
        )
        P.put(
            "key_on",
            f"{s}.on{i + 1}",
            (flat(OX[s][i]), flat(45.1)),
            s,
            f"Effect on {i + 1}, {q}",
            cap_text="ON",
            manual_ref="p.10 effect keys",
        )
    P.put("knob_large", f"{s}.loop", (flat(LX[s][0]), flat(69.3)), s, f"Loop encoder, {q}", sublabel="LOOP", manual_ref="p.11")
    P.put(
        "knob_large",
        f"{s}.fx_select",
        (flat(LX[s][1]), flat(69.25)),
        s,
        f"Effect select encoder, {q}",
        sublabel="FX SELECT",
        manual_ref="p.11",
    )
    P.put(
        "knob_small", f"{s}.filter", (flat(LX[s][2]), flat(69.45)), s, f"Filter knob, {q}", sublabel="FILTER", manual_ref="p.11"
    )
    P.put("play_cap", f"{s}.play", (flat(PL[s][0]), flat(PL[s][1])), s, f"Play / pause, {q}", light="#ff3b3b", manual_ref="p.11")
    P.place("play_ring", f"{s}.play_ring", PL[s][0], PL[s][1], h_, parent="cover")
    P.put(
        "key_sync",
        f"{s}.sync",
        (flat(CX[s][0] + 0.15), flat(95.0)),
        s,
        f"Sync, {q}",
        cap_text="SYNC",
        light="#a6e010",
        manual_ref="p.11",
    )
    for i in range(3):
        P.put(
            "key_cue",
            f"{s}.cue{i + 1}",
            (flat(CX[s][i]), flat(115.7)),
            s,
            f"Cue {i + 1}, {q}",
            cap_text=str(i + 1),
            group_label="CUE",
            manual_ref="p.11",
        )
    P.put(
        "lever",
        f"{s}.pitch",
        (flat(PB[s][0]), end(68.8, "middle of the paddle", 0.5)),
        s,
        f"Pitch bend lever, {q}",
        side_label="PITCH",
        manual_ref="p.11",
    )
    P.put(
        "lever",
        f"{s}.deck",
        (
            photo({"deck_left": 136.45, "deck_right": 182.8}[s], "DJW1+ANGL", "middle of the paddle", 0.5),
            photo(16.05, "DJW1+ANGL", "middle of the paddle at the level of the lid, leaning to the rear", 0.6),
        ),
        "mixer",
        f"Deck switch, {q}",
        tilt_deg=-16,
        manual_ref="p.12",
    )
    for nm, xy in (("pitch", PB[s]), ("deck", DL[s])):
        P.place("bezel_lever", f"{s}.{nm}_frame", prod(xy[0]), prod(xy[1], tol=0.8), h_, parent="cover")
        P.place("well_lever", f"{s}.{nm}_well", prod(xy[0]), prod(xy[1], tol=0.8), h_ - 7, parent="cover")
    P.put(
        "button_load",
        f"{s}.load",
        (flat(RB[s]), flat(40.75)),
        "mixer",
        f"Load, {q}",
        label="LOAD",
        light="#f08a1a",
        manual_ref="p.12",
    )
P.put(
    "button_round", "mixer.view", (flat(136.75), flat(61.1)), "mixer", "View", sublabel="VIEW", light="#dff0d8", manual_ref="p.12"
)
P.put(
    "button_round",
    "mixer.in_out",
    (flat(183.35), flat(61.1)),
    "mixer",
    "In / out",
    sublabel="IN/OUT",
    light="#dff0d8",
    manual_ref="p.12",
)
P.put(
    "button_round",
    "mixer.shift",
    (flat(160.0), flat(116.2)),
    "mixer",
    "Shift, stays on until pressed again",
    sublabel="SHIFT",
    light="#dff0d8",
    manual_ref="p.12",
)
P.put("nav_knob", "mixer.nav", NAV, "mixer", "Browse encoder", sublabel="NAV", z_base=h_, manual_ref="p.12")
for n, x, y in (("a", 122.8, 15.9), ("c", 122.8, 21.7), ("b", 197.2, 15.9), ("d", 197.2, 21.7)):
    P.put(
        "window_lit" if n in "ab" else "window_off",
        f"mixer.deck_{n}",
        (flat(x), flat(y)),
        "mixer",
        f"Light for deck {n.upper()}",
        cap_text=n.upper(),
        light="#2f8fe8" if n in "ab" else None,
    )
for i, (xf, n) in enumerate(((63.5, "d"), (77.44, "c"), (91.38, "b"), (105.36, "a"))):
    for c, yy, w in (("white", 55.42, "l"), ("red", 69.36, "r")):
        P.put(
            f"rca_{c}",
            f"right.out_{n}_{w}",
            (end(ry(xf)), end(zt(yy))),
            "right",
            f"Output {n.upper()}, {'left' if w == 'l' else 'right'}",
            face="right",
            face_x=RX,
            label=w.upper() if n == "d" else None,
            manual_ref="p.13",
        )
P.put(
    "usb_b", "right.usb", (end(ry(31.5)), end(zt(70.0))), "right", "USB", face="right", face_x=RX, label="USB", manual_ref="p.13"
)
P.put(
    "midi_switch",
    "right.midi_channel",
    (end(ry(46.96)), end(zt(70.8))),
    "right",
    "MIDI channel C / C1 / C2",
    face="right",
    face_x=RX,
    manual_ref="p.13",
)
P.put(
    "lock_slot",
    "left.lock",
    (photo(26.1, "SV3", "left end laid flat", 0.6), photo(14.3, "SV3", "left end laid flat", 0.6)),
    "left",
    "Security slot",
    face="left",
)

# ---- 9. printing ---------------------------------------------------------------------------------------------------------
GREY = "#cfcfcd"
P.print(
    "printed_fill", [3.3, 56.0, 316.6, 86.2], "DJW1", what="band of the woven look, its mean grey", color="#38393b", corner_r=3.5
)
P.print(
    "printed_pattern",
    [3.3, 56.0, 316.6, 86.2],
    "DJW1",
    what="woven carbon look: small dark squares in staggered rows on grey, like a chess board; one step is 1.375 mm both ways and the next row is shifted by half",
    color="#5b5c5e",
    dark_color="#19191b",
    step_mm=1.375,
    row_step_mm=0.688,
    cell_mm=0.6,
    corner_r=3.5,
)
P.print("printed_frame", [117.9, 6.0, 202.5, 77.8], "FLAT", color="#5a5a5c", line_mm=0.3, corner_r=5.5, level=0.12)
line = lambda pts, src="FLAT", mm=0.35, **kw: P.print(
    "printed_path" if len(pts) > 2 else "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    points=[list(p) for p in pts],
    line_mm=mm,
    color=GREY,
    **kw,
)
for x0, x1, a, b, t0, t1, y in ((20.6, 101.9, 54.1, 68.5, 56.0, 66.5, 7.05), (218.4, 299.4, 251.6, 266.0, 253.8, 264.1, 7.2)):
    line([(x0, y + 3.5), (x0, y + 1.3), (x0 + 0.4, y + 0.4), (x0 + 1.3, y), (a, y)])
    line([(b, y), (x1 - 1.3, y), (x1 - 0.4, y + 0.4), (x1, y + 1.3), (x1, y + 3.5)])
    P.text("EFFECT", [t0, y - 1.55, t1, y + 1.55], "FLAT", color=GREY)
for s in KX:
    for i, x in enumerate(KX[s]):
        c = (x, 22.7)
        P.print(
            "printed_ticks",
            [round(x - 10.4, 2), 12.3, round(x + 10.4, 2), 31.8],
            "FLAT",
            what="eleven knob marks from -150 to 150 degrees",
            color=GREY,
            centre=[x, 22.7],
            r0=8.9,
            r1=10.4,
            marks=[[a, 0.4] for a in range(-150, 151, 30)],
        )
        P.text(str(i + 1), [x - 0.95, 34.8, x + 0.95, 37.7], "FLAT", color=GREY)
        P.text("ON", [OX[s][i] - 2.1, 41.9, OX[s][i] + 1.9, 44.8], "DJW1", color="#3a3a42", on=f"{s}.on{i + 1}")
for x in (LX["deck_left"][2], LX["deck_right"][2]):
    P.print(
        "printed_ticks",
        [round(x - 8, 2), 73.0, round(x + 0.6, 2), 78.4],
        "DJW1",
        what="two short marks that just show beside the skirt of the filter knob",
        color=GREY,
        centre=[x, 69.45],
        r0=8.2,
        r1=9.0,
        marks=[[-122, 0.35], [177, 0.35]],
    )
for t, x0, x1 in (
    ("LOOP", 48.1, 55.4),
    ("FX SELECT", 71.2, 86.3),
    ("FILTER", 100.2, 109.7),
    ("LOOP", 210.8, 218.3),
    ("FX SELECT", 233.9, 249.1),
    ("FILTER", 263.0, 272.4),
):
    P.text(t, [x0, 80.0, x1, 83.0], "DJW1", color=GREY)
P.text("PITCH", [32.5, 67.5, 41.0, 70.6], "FLAT", color=GREY)
P.text("PITCH", [279.1, 67.5, 287.6, 70.6], "FLAT", color=GREY)
for x0, x1, xs in ((4.5, 8.8, 6.55), (311.5, 315.6, 313.5)):
    P.text("OFF", [x0, 67.8, x1, 70.3], "FLAT", color=GREY)
    P.text("−", [xs - 0.8, 64.0, xs + 0.8, 64.5], "DJW1", color=GREY, note="toward the rear = slower")
    P.text("+", [xs - 0.8, 72.8, xs + 0.8, 74.4], "DJW1", color=GREY)
PAN = dict(color=GREY, level=0.12)
P.print("printed_frame", [151.3, 37.6, 168.5, 45.7], "DJW1", line_mm=0.35, corner_r=1.4, what="frame round LOAD", **PAN)
P.text("LOAD", [156.0, 40.2, 163.9, 43.2], "DJW1", **PAN)
pline = lambda pts, src="DJW1": line(pts, src, level=0.12)
pline([(145.0, 41.7), (151.3, 41.7)])
pline([(168.5, 41.7), (174.8, 41.7)])
for x in (136.75, 183.2):
    pline([(x, 30.3), (x, 33.7)])
P.print("printed_frame", [151.4, 48.9, 168.6, 57.0], "DJW1", line_mm=0.35, corner_r=1.4, what="frame round BROWSE", **PAN)
P.text("BROWSE", [153.7, 51.4, 166.3, 54.4], "DJW1", **PAN)
pline([(151.4, 52.95), (138.1, 52.95), (137.2, 53.3), (136.9, 54.6)])
pline([(168.6, 52.95), (182.0, 52.95), (182.9, 53.3), (183.2, 54.6)])
P.text("VIEW", [133.0, 69.6, 141.0, 72.8], "DJW1", **PAN)
P.text("IN/OUT", [177.8, 69.6, 188.6, 72.8], "DJW1", **PAN)
P.text("NAV", [157.4, 96.6, 164.0, 100.0], "DJW1", color=GREY, level=0.8)
P.text("SHIFT", [156.0, 124.0, 164.3, 127.2], "DJW1", color=GREY)
for n, x, y in (("A", 122.8, 15.9), ("C", 122.8, 21.7), ("B", 197.2, 15.9), ("D", 197.2, 21.7)):
    P.text(n, [x - 0.6, y - 0.9, x + 0.6, y + 0.9], "DJW1", color="#1a2230", level=0.3)
P.brand([151.5, 14.4, 168.5, 23.2], "DJW1", "MIDI mark in a frame", level=0.12)
P.brand([83.3, 92.4, 122.3, 100.0], "DJW1", "maker logo, white, about 39 mm wide")
P.text("MIDI CONTROLLER", [251.5, 97.4, 277.0, 100.7], "FLAT", color=GREY)
P.text("MC-1000", [283.0, 95.8, 311.0, 100.8], "DJW1", color=GREY, weight="bold", what="model name in wide square letters")
for s, x0, x1, a, b, t0, t1 in (
    ("deck_left", 60.6, 127.0, 88.5, 99.0, 91.1, 96.6),
    ("deck_right", 233.4, 299.5, 261.3, 271.9, 263.9, 269.5),
):
    line([(x0, 122.0), (x0, 124.3), (x0 + 0.4, 125.1), (x0 + 1.3, 125.5), (a, 125.5)])
    line([(b, 125.5), (x1 - 1.3, 125.5), (x1 - 0.4, 125.1), (x1, 124.3), (x1, 122.0)])
    P.text("CUE", [t0, 123.9, t1, 127.0], "FLAT", color=GREY)
    P.text("SYNC", [CX[s][0] - 3.9, 92.5, CX[s][0] + 3.9, 95.7], "DJW1", color="#33362a", on=f"{s}.sync")
    for i in range(3):
        P.text(str(i + 1), [CX[s][i] - 0.8, 113.6, CX[s][i] + 0.8, 116.8], "DJW1", color="#3a3126", on=f"{s}.cue{i + 1}")
    x, y = PL[s]
    P.print(
        "printed_icon",
        [x - 5.4, y - 1.7, x + 4.9, y + 1.7],
        "DJW1",
        icon="play_pause",
        color="#d4d4d6",
        what="play triangle, slash, two bars",
        on=f"{s}.play",
        outlines=[
            [[round(x + a, 2), round(y + b, 2)] for a, b in q]
            for q in (
                ((-5.4, -1.7), (-1.4, 0), (-5.4, 1.7)),
                ((0.35, -1.7), (0.8, -1.7), (-0.6, 1.7), (-1.05, 1.7)),
                ((1.4, -1.6), (2.8, -1.6), (2.8, 1.6), (1.4, 1.6)),
                ((3.5, -1.6), (4.9, -1.6), (4.9, 1.6), (3.5, 1.6)),
            )
        ],
    )
P.brand([96.0, 20.6, 221.5, 44.7], "ANGL", "large maker logo, white, front wall laid flat", face="front")
for t, y0, z0, y1, z1 in (
    ("USB", 96.8, 6.3, 101.0, 8.6),
    ("C", 86.4, 10.0, 87.5, 12.2),
    ("C1", 82.3, 18.0, 84.6, 20.1),
    ("C2", 78.2, 10.0, 80.7, 12.3),
    ("L", 74.1, 28.9, 75.1, 31.2),
    ("R", 73.9, 15.35, 75.1, 17.6),
    ("D", 66.7, 8.3, 67.95, 10.65),
    ("C", 53.4, 8.6, 54.55, 10.8),
    ("B", 39.8, 8.6, 41.05, 10.85),
    ("A", 26.1, 8.8, 27.55, 10.9),
    ("OUTPUT", 43.1, 6.65, 51.3, 8.85),
):
    P.text(
        t,
        [y0, z0, y1, z1],
        "DDT2",
        face="right",
        color=GREY,
        level=-float(DR),
        note=f"on the socket plate, {float(DR)} mm behind the end",
    )
for y0, y1, what in ((52.1, 67.35, "left half of the OUTPUT bracket"), (26.8, 42.2, "right half of the OUTPUT bracket")):
    up_ = y1 if y1 > 60 else y0
    P.print(
        "printed_path",
        [y0, 7.6, y1, 8.3],
        "DDT2",
        face="right",
        color=GREY,
        line_mm=0.35,
        points=[[y1 if up_ == y0 else y0, 7.65], [up_, 7.65], [up_, 8.4]],
        level=-float(DR),
        what=what,
    )
P.print("printed_icon", [24.0, 25.2, 28.5, 30.2], "SV3", face="left", icon="lock", color="#e4e4e4", what="padlock with a K")

# ---- 10. proof and words -------------------------------------------------------------------------------------------------
P.flat_file("FLAT", "work/flat-cam.json", note="layout over the maker's straight-on picture")
for k, q in (("angl", "ANGL"), ("angr", "ANGR"), ("sv3", "SV3"), ("frv", "FRONTV")):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(q, f"work/cam-{k}.json")
P.gaps = [
    "The maker's angled pictures (ANGL, ANGR) show the unit with mounting plates screwed to both ends (an accessory, sold as PMK-1 and PMK-2): the plates and their feet stick out past the case there. The packet is the bare unit without them.",
    "The size 320 x 370 x 105 mm of the device list is wrong for the bare unit: the maker's manual says 320 x 130 x 86 mm with knobs, the maker's page 320 x 130 x 66.5 mm without them.",
    "No picture of the bottom (underside) was found: feet, bottom screws and the fold of the bottom are estimates.",
    "No picture of the inside and no service manual or exploded view was found.",
    "Units differ: the maker's own pictures show an early unit (OUT and IN in place of VIEW and IN/OUT, no BROWSE box, no NAV word, no MIDI mark, green play ring, green C and D windows, plus and minus the other way round). This packet follows the sold unit in the photos and in the manual drawing.",
    "Places come from the maker's straight-on picture (0.3 to 0.4 mm); the manual drawing is off by up to 1.5 mm for the lower rows and was used for heights and openings only.",
    "Looked for photos of a used unit, the underside and the inside with fetch.py used and search (Thomann, Recordcase, HiFi Shark, Marktplaats, Hard Off, Flickr, archive.org, iFixit and others) and with web searches in German, English and French: none beyond the pictures listed here.",
    "The photo with the paddles seen from the side (DJW1) and the photo of the sockets (DDT2) were solved with an own camera with lens distortion (left-out marks off by 0.44 mm on average for DJW1); these cameras are not in cameras.json. The close-up detail_view_1 could not be solved and gave no numbers.",
    "Refused to scripts: zzounds, tonecontrol.eu, equipboard, bhphotovideo, manualslib, musicstore.de, ebay.de, thomann (links kept in images.json where useful).",
]
P.brief = dict(
    summary="Long, flat, black steel box with two mirrored decks: tall rubber knobs on white skirts, milky lit keys, large turned play keys with red rings, four paddles, and all sockets in a recess at the right end.",
    start_from="No sibling measured. Allen & Heath Xone:K2 and NI Kontrol X1 packets share small keys and tall knobs, not shapes.",
    new_shapes=[
        "Fluted rubber knob on a white flared skirt, two sizes",
        "Paddle lever in a square frame",
        "Recess without a floor at the right end",
        "Oval raised plate with a light ring round the NAV knob",
    ],
)
P.play = [
    "PLAY: starts and stops the deck; the ring glows red.",
    "Deck levers: left picks deck A or C, right picks deck B or D; the window beside it glows.",
    "Pitch lever: hold it to the rear or the front to slow down or speed up; it springs back.",
    "SHIFT stays on after one press.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
