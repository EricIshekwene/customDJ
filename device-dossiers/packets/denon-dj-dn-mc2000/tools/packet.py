"""Denon DJ DN-MC2000 packet. Run:  python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/denon-dj-dn-mc2000")
P = Packet("denon-dj-dn-mc2000", raw=RAW, kit=KIT)
M, Q = "manual/MC2000EM_ENG_CD-ROM_IM_v00.pdf", "manual/MC2000EM_QuickSetupGuide_IM_v00.pdf"
P.source("M23", M, page=23, title="Owner's manual p.23: top view drawing, left deck and mixer", tag="drw", tol=0.1)
P.source("M26f", M, page=26, title="Owner's manual p.26: front view drawing", tag="drw", tol=0.15)
P.source("M26r", M, page=26, title="Owner's manual p.26: rear view drawing", tag="drw", tol=0.15)
P.source("M24", M, page=24, title="Owner's manual p.24 and 25: what the controls do")
P.source("M27", M, page=27, title="Owner's manual p.27: specifications (no size, no weight)")
P.source("QSG", Q, page=2, title="Quick setup guide p.2: top view drawing of the whole unit", tag="drw", tol=0.15)
P.source("LIT", "manual/mc2000_lit.pdf", page=1, title="Maker leaflet (no size, no weight)")
P.source(
    "SIZE",
    url="https://fr.audiofanzine.com/controleur-dj-usb/denon-dj/dn-mc2000/",
    title="Audiofanzine product record: 400 x 240 x 50 mm, 2.7 kg",
    kind="page",
    tag="tp",
    tol=0.5,
)
P.source(
    "FLAT",
    "sera_denon-dj-mc2000-top-down-flat-xl.jpg",
    title="Serato hardware page: straight-on top view, 1800 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "ANGLE",
    "sera_denon-dj-mc2000-top-down-angle-xl.jpg",
    title="Serato hardware page: three-quarter view, 1800 px",
    tag="photo",
    tol=0.4,
)
P.source("REVERSE", "sera_denon-dj-mc2000-reverse-xl.jpg", title="Serato hardware page: rear side, 1800 px", tag="photo", tol=0.3)
P.source(
    "HERO",
    "sera_denon-dj-mc2000-hero-shot-xl.jpg",
    title="Serato hardware page: high front view with lit keys",
    tag="photo",
    tol=0.5,
)
P.source(
    "HIGH",
    "digitaldjtips_denon-mc2000-6.jpg",
    title="Digital DJ Tips review: high front view with lit keys, 2678 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "LIT_KEYS",
    "digitaldjtips_denon-mc2000-4.jpg",
    title="Digital DJ Tips review: lit CUE and PLAY keys close up",
    tag="photo",
    tol=0.4,
)
P.source("CAPS", "digitaldjtips_denon-mc2000-3.jpg", title="Digital DJ Tips review: faders close up", tag="photo", tol=0.4)
P.source(
    "FRONT",
    "co_er_photo_183058.jpg",
    title="Expert Reviews: review unit, front side at desk level, 3158 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAR", "co_er_photo_183061.jpg", title="Expert Reviews: review unit, rear side at desk level, 2983 px", tag="photo", tol=0.3
)
P.source(
    "TOPOFF", "co_er_photo_183064.jpg", title="Expert Reviews: review unit from straight above, keys unlit", tag="photo", tol=0.5
)
P.source(
    "B3Q", "bonedo_DENON_DJ-MC2000_4.jpg", title="Bonedo test: review unit, three-quarter view, 4029 px", tag="photo", tol=0.4
)
P.source(
    "BFRONT",
    "bonedo_DENON_MC2000_4_Frontpanel-2048x1204.jpg",
    title="Bonedo test: review unit, front from slightly above",
    tag="photo",
    tol=0.4,
)
P.source(
    "BREAR",
    "bonedo_DENON_MC2000_3_Backpanel-2048x1205.jpg",
    title="Bonedo test: review unit, rear from slightly above",
    tag="photo",
    tol=0.4,
)
P.source(
    "BLEFT",
    "bonedo_DENON_MC2000_14_Seite_links-1365x2048.jpg",
    title="Bonedo test: review unit, left half from above",
    tag="photo",
    tol=0.4,
)
P.source(
    "BRIGHT",
    "bonedo_DENON_MC2000_15_Seite_rechts-1383x2048.jpg",
    title="Bonedo test: review unit, right half from above",
    tag="photo",
    tol=0.4,
)
P.source(
    "BKNOBS",
    "bonedo_DENON_MC2000_8_Navigation-2048x1205.jpg",
    title="Bonedo test: mixer knobs, encoder and round keys close up",
    tag="photo",
    tol=0.4,
)
P.source(
    "BKEY",
    "googleapis_DENON_MC2000_21_Keylock-2048x1205.jpg",
    title="Bonedo test: KEY LOCK key, pitch cap, jog side and screw close up",
    tag="photo",
    tol=0.4,
)
P.source(
    "BJOG",
    "googleapis_DENON_MC2000_9_Jogwheel-2048x1205.jpg",
    title="Bonedo test: jog, lit keys, frame corner and front jack",
    tag="photo",
    tol=0.4,
)
P.source(
    "BFAD",
    "bonedo_DENON_MC2000_11_Faders-2048x1205.jpg",
    title="Bonedo test: fader caps, slots and scales close up",
    tag="photo",
    tol=0.4,
)
P.source(
    "UNDER",
    "marktplaats_ae78f400-fb59-49f0-bd12-e19d3aafe525.jpg",
    title="Used unit: whole underside, 1600 px",
    tag="photo",
    tol=1.0,
)
P.source(
    "LABEL",
    "marktplaats_bd4f83ce-84fa-4c33-9eda-d27f0f45a7c6.jpg",
    title="Used unit: rating label on the underside",
    tag="photo",
    tol=1.0,
)
P.source("ENDR", "marktplaats_73ef45d8-bb0d-4f9c-958a-da7e79f49c7a.jpg", title="Used unit: right end", tag="photo", tol=0.6)
P.source("ENDL", "marktplaats_88f6d88a-f68d-4fb8-97df-bf2b93d6bd50.jpg", title="Used unit: left end", tag="photo", tol=0.6)
P.source("UFRONT", "marktplaats_3a329d2b-4d4a-45c6-ac05-b8270c615e8d.jpg", title="Used unit: front", tag="photo", tol=0.6)
P.source(
    "OFFKNOBS",
    "djworx_mini-innofader-denon-mc2000_2.jpg",
    title="DJWORX crossfader swap: all knobs, caps and faceplate screws laid out",
    tag="photo",
    tol=0.5,
)
P.source(
    "OPEN",
    "djworx_mini-innofader-denon-mc2000_6.jpg",
    title="DJWORX crossfader swap: faceplate off, subframe, screw posts and jog rings",
    tag="photo",
    tol=0.5,
)
P.source(
    "CARRIER",
    "djworx_mini-innofader-denon-mc2000_3.jpg",
    title="DJWORX crossfader swap: fader on its metal carrier plate",
    tag="photo",
    tol=0.5,
)
P.source(
    "RULER",
    "djworx_mini-innofader-denon-mc2000_10.jpg",
    title="DJWORX crossfader swap: steel ruler beside the crossfader cap",
    tag="photo",
    tol=0.3,
)
T, G = P.drawing("work/top.json", "M23"), P.drawing("work/q.json", "QSG")
F, R = P.drawing("work/front.json", "M26f"), P.drawing("work/rear.json", "M26r")
D1 = lambda v, how="", tol=0.1: drw(v, "M23", how, tol)
DF = lambda v, how="", tol=0.15: drw(v, "M26f", how, tol)
DR = lambda v, how="", tol=0.15: drw(v, "M26r", how, tol)
mir = lambda half: [[-x, z] for x, z in half] + [[x, z] for x, z in reversed(half)]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, RIM, FOOT = (
    tp(400, "SIZE", "width; the drawings are scaled to it", 0.5),
    D1(240.0, "case outline, with the width at 400", 0.3),
    DF(50.0, "desk to the top edge of the frame", 0.2),
    DF(2.0, "foot", 0.15),
)
SINK = photo(
    1.0,
    "BFRONT+BREAR",
    "the faceplate lies below the rim of the frame: 0.95 and 1.11 mm on two photos, fitted together with the camera",
    0.2,
)
H = RIM - SINK
# The front drawing puts the faceplate level with the rim (z 50). On the unit the plate and all that stands on it lie 1.0 mm lower: knob tops read
# 1.0 mm lower than drawn on three solved photos (BFRONT 1.1, HERO 1.0, BREAR 0.85), the jog ring 0.9. So heights above the plate are as drawn.
DZ = lambda v, how="", tol=0.2: DF(v, how, tol)
LIFT = 0.0


def lift(solids):
    for q in solids:
        q["at"] = [*q.get("at", [0, 0, 0])[:2], round(q.get("at", [0, 0, 0])[2] + LIFT, 3)]
    return solids


liftz = lambda pts: [[a, round(b + LIFT, 3) if b > -0.5 else b] for a, b in pts]
DX = D1(220.0, "every deck control repeats at +220.0", 0.15)
P.identity = dict(
    brand="Denon DJ",
    model="DN-MC2000",
    maker="D&M Holdings, Denon DJ",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2012, "M23", "manual and rating label 2012"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black top, silver frame"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=D1(10.0, "frame corner", 0.3),
    published=dict(
        width_mm=tp(400, "SIZE", "shop and magazine record, the maker prints no size"),
        depth_mm=tp(240, "SIZE"),
        height_mm=tp(50, "SIZE", "case with feet, without knobs"),
        weight_kg=tp(2.7, "SIZE"),
    ),
    measured=dict(
        frame_rim_above_desk_mm=RIM,
        overall_height_mm=DF(71.25, "desk to the top of the MASTER LEVEL pointer as drawn") - SINK,
        frame_bottom_above_desk_mm=DF(22.0, "lower edge of the silver frame"),
        rear_parts_reach_mm=D1(10.55, "AUX and MIC LEVEL knobs behind the rear edge"),
        front_parts_reach_mm=photo(6.3, "HERO", "PHONES jack in front of the front edge", 0.5),
    ),
    feet=dict(
        count=4,
        dia_mm=15.0,
        centres_mm=[[46.5, 17.0], [353.5, 17.0], [46.5, 223.3], [353.5, 223.3]],
        note="round, flat rubber feet, one near each corner",
    ),
    engine=dict(
        body_color="#b9babb",
        face_color="#a9aaab",
        top_color="#141415",
        legend_color="#ececec",
        legend_dim_color="#dcdcdc",
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.38,
        body_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="frame",
        material="moulded plastic (est)",
        finish="silver paint with a fine metallic grain",
        color="#b9babb",
        src="BKEY",
    ),
    dict(part="faceplate", material="steel (est)", finish="satin black, white print", color="#141415", src="BKNOBS"),
    dict(part="lower chassis", material="folded steel sheet", finish="fine matt black powder coat", color="#17171a", src="UNDER"),
]
P.specs = dict(
    power="USB bus, DC 5 V 500 mA",
    audio="16 bit / 48 kHz",
    weight_kg=2.7,
    jog="touch top",
    channel_fader_mm=45,
    crossfader_mm=45,
    software="Serato DJ Intro",
)
P.io = [
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="AUX IN, RCA pair with LEVEL and MONITOR LEVEL", count=1),
    dict(panel="rear", what="MIC in, 6.35 mm TRS jack with LEVEL", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
]
P.check("depth: drawing scaled to the published width", D, 240, "SIZE", 0.5)
P.check("height of the case with feet: front drawing at the same scale", RIM, 50, "SIZE", 0.5)
P.check("width against depth on the Serato straight-on picture (1600 x 958 px)", 400 * 958 / 1600, 240, "FLAT", 1.0)
P.check(
    "height of the crossfader cap itself: steel ruler on a photo against the front drawing (z 50.91 to 64.91)",
    14.2,
    14.0,
    "RULER",
    3,
)
P.check(
    "channel fader: length of the printed scale in the drawing, y 153.01 to 198.0, against the published travel",
    T["F1819"].y - T["F1810"].y,
    45,
    "M27",
    2,
)

# ---- case ----------------------------------------------------------------------------------------------------------------
IN = D1(4.7, "faceplate edge from the case edge, all four sides", 0.15)
PANEL_IN = photo(
    2.1,
    "BREAR+BFRONT",
    "rear wall 2.2 mm behind the frame edge, front wall about 1.6 (washer face 0.6): both fitted together with the camera",
    0.6,
)
P.part(
    "frame",
    "Silver frame round the top",
    "chassis",
    dict(w=W, d=D, h=RIM - DF(22.0, "lower edge")),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=D1(10.0, "outer corner", 0.3),
        rim_step_1=D1(1.45, "first line on the rim"),
        rim_step_2=D1(3.96, "second line on the rim: from here it drops to the faceplate"),
        wall=IN,
        wall_draft_per_side=DF(0.45, "x 0.0 at z 22, 0.45 at z 49"),
        rear_opening_x0=DR(20.0, "left edge of the cut-out", 0.4),
        rear_opening_x1=DR(380.0, "right edge of the cut-out", 0.4),
        rear_opening_top_z=DR(39.0, "upper edge of the cut-out", 0.4),
        rear_opening_corner_r=DR(3.8, "upper corners", 0.5),
        lower_edge_bevel=DF(1.0, "line at z 23.0"),
    ),
    profile=dict(
        kind="frame",
        what="ring that leans in by 0.45 mm on its way up, top edge rounded about 1 mm; heights from the lower edge of the frame; the rear wall is cut out for the black connector panel",
        base="lower edge of the frame, 22.0 mm above the desk",
        c="drw",
        src="M26f",
        tol=0.2,
        solids=[
            dict(inset=[[0.5, 0], [0, 1.0], [0.45, 27.0], [0.8, 27.7], [1.45, 28.0]], w=400, d=240, r=10),
            dict(inset=[[0.74, -1], [0.74, 27.0], [0, 28.0], [0, 30]], w=392.08, d=232.08, r=6.5, cut=True),
            dict(box=[360, 12, 14.2], at=[0, -118, -1.0], cut=True),
            dict(box=[352.4, 12, 18.0], at=[0, -118, -1.0], cut=True),
            dict(cyl=[7.6, 12], at=[-176.2, -124, 13.2], axis=[0, 1, 0], cut=True),
            dict(cyl=[7.6, 12], at=[176.2, -124, 13.2], axis=[0, 1, 0], cut=True),
        ],
    ),
    material="moulded plastic (est)",
    colour="#b9babb",
    finish="silver paint with a fine metallic grain, slightly bright top edge",
    detail=[
        "Broad silver band, 28 mm high, all round.",
        "The black faceplate lies inside it; a fine dark gap runs round the plate.",
        "At the rear the band is cut out from x 20 to x 380 up to z 39; the black connector panel shows there.",
    ],
    refs=[
        ("M26f", "front view: band and draft"),
        ("M26r", "rear view: cut-out"),
        ("M23", "rim lines and corners"),
        ("BJOG", "front left corner close up"),
        ("B3Q", "left end and front"),
        ("OPEN", "frame with the faceplate off"),
    ],
    build=["Rounded ring 400 x 240, 28 high, with the draft and a soft top edge.", "Cut the rear opening."],
    unknown=["how thick the frame is below the faceplate", "how it is held to the chassis"],
)
P.part(
    "faceplate",
    "Black faceplate",
    "plate",
    dict(w=W - IN * 2, d=D - IN * 2, h=est(1.2, "usual steel plate", 0.4)),
    look=dict(type="plate"),
    dims=dict(corner_r=D1(5.75, "F317", 0.2)),
    material="steel (est)",
    colour="#141415",
    finish="satin black paint, white screen print",
    detail=[
        "One flat plate for both decks and the mixer, held by 14 black countersunk cross-head screws.",
        "Its face lies 1.0 mm below the rim of the frame; the inner edge of the rim is bevelled down to it.",
    ],
    refs=[
        ("M23", "outline and openings"),
        ("QSG", "openings of the right half"),
        ("FLAT", "print and screws"),
        ("OPEN", "the unit with the plate taken off"),
    ],
    build=["Flat plate with one opening for every control in assembly.json.", "Countersink the 14 screw places."],
    unknown=["true thickness"],
)
P.part(
    "subframe",
    "Black subframe under the faceplate",
    "panel",
    dict(w=est(388, "fills the frame", 2), d=est(228, "fills the frame", 2), h=est(2.0, "usual moulded wall", 0.7)),
    look=dict(type="plate"),
    material="moulded plastic (est)",
    colour="#0b0b0c",
    finish="matt black",
    detail=[
        "Seen only through the gaps round the keys and through the slots.",
        "With the faceplate off it shows screw posts with brass inserts, key frames and the ring round each jog.",
    ],
    refs=[("OPEN", "faceplate off")],
    build=["Plain black floor 6 mm below the faceplate, so that no light shows through the gaps."],
    unknown=["everything that the photo does not show"],
)
SHELL = [[-188.5, 22.0], [-179.2, 2.9], [-178.4, 2.0], [178.4, 2.0], [179.2, 2.9], [188.5, 22.0]]
P.part(
    "lower_chassis",
    "Black steel chassis below the frame",
    "chassis",
    dict(w=DF(377.0, "width at the frame: 11.5 to 388.5"), d=D - PANEL_IN * 2, h=DF(20.0, "z 2.0 to 22.0")),
    look=dict(type="chassis"),
    dims=dict(
        bottom_w=DF(357.6, "flat underside"),
        end_slope_run=DF(10.1, "each end leans in"),
        end_slope_rise=DF(20.0, "over this height"),
        sheet=est(1.0, "usual sheet", 0.3),
        wall_behind_frame_edge=PANEL_IN,
    ),
    profile=dict(
        kind="outline_xz",
        what="front outline, pulled along the depth; heights above the desk",
        pts=[[x + 188.5, z] for x, z in SHELL],
        c="drw",
        src="M26f",
        tol=0.2,
    ),
    material="steel sheet",
    colour="#17171a",
    finish="fine matt black powder coat",
    detail=[
        "Both ends lean in towards the desk, so the unit seems to float.",
        "Folded from one sheet: bottom, front and rear are one piece, the leaning ends are flaps.",
    ],
    refs=[
        ("M26f", "outline"),
        ("FRONT", "lower panel with a screw at each end"),
        ("UNDER", "underside and folded ends"),
        ("B3Q", "left end"),
    ],
    build=["Prism from the outline.", "The bottom pattern is the piece underside."],
    unknown=["sheet thickness"],
)
ARC = [
    [3.8 * math.cos(math.radians(a)), 3.8 * math.sin(math.radians(a))] for a in range(0, 91, 10)
]  # upper corners of the cut-out, seen in the drawing
PANEL = [[180, 8.5], [-180, 8.5]] + [[-176.2 - c, -4.7 - t] for c, t in ARC] + [[176.2 + c, -4.7 - t] for c, t in reversed(ARC)]
P.part(
    "rear_panel",
    "Black connector panel",
    "panel",
    dict(w=DR(360.0, "x 20 to 380", 0.4), hgt=DR(17.0, "z 22 to 39", 0.4), protrude=est(1.0, "usual sheet", 0.4)),
    look=dict(type="plate"),
    dims=dict(corner_r=DR(3.8, "upper corners", 0.5)),
    profile=dict(
        what="sheet seen from behind: x from its middle, y down from its middle, height = out of the wall",
        c="drw",
        src="M26r",
        tol=0.4,
        solids=[dict(xy=PANEL, h=1.0)],
    ),
    material="steel sheet",
    colour="#17171a",
    finish="fine matt black powder coat, white print",
    detail=[
        "Its face lies about 2 mm behind the edge of the frame.",
        "Runs on into the rear wall of the chassis without a joint: sockets sit between z 5 and z 36.",
    ],
    refs=[("M26r", "panel outline"), ("REAR", "the panel straight on"), ("BREAR", "panel from slightly above")],
    build=["Flat sheet in the cut-out of the frame, level with the rear wall of the chassis."],
    unknown=["exact step to the frame"],
)

# underside: photo laid flat on the four corners of the flat bottom; the left and right halves are averaged (+-1 mm)
WELLS = [
    (32.2, 12.0),
    (367.8, 12.0),
    (151.0, 25.6),
    (249.0, 25.6),
    (32.0, 84.2),
    (368.0, 84.2),
    (32.4, 152.3),
    (367.6, 152.3),
    (152.3, 142.4),
    (247.7, 142.4),
    (32.4, 213.8),
    (367.6, 213.8),
    (150.6, 213.9),
    (249.4, 213.9),
]
CONES = [(170.2, 94.7), (66.5, 94.7)]
HOLES = [(335.2, 35.7, 4.2), (335.2, 204.7, 4.2), (43.1, 120.3, 4.2), (127.5, 6.6, 2.8), (71.6, 6.6, 2.8)]
bx, by = lambda x: x - 200.0, lambda y: y - 120.0
UD = lambda v, how, tol=1.0: photo(v, "UNDER", how, tol)


def dish(x, y, r0, r1, dp):
    return dict(
        rz=[
            [0, -0.5],
            [r0 + 0.35, -0.5],
            [r0, 0],
            [r0 * 0.72 + r1 * 0.28, dp * 0.3],
            [r0 * 0.4 + r1 * 0.6, dp * 0.8],
            [r1, dp],
            [0, dp],
        ],
        at=[bx(x), by(y), 0],
        cut=True,
    )


bar = lambda x, y, w, d: dict(
    inset=[[0, -0.5], [0, 0], [0.9, 0.8]], w=w, d=d, r=min(w, d) / 2 - 0.01, at=[bx(x), by(y), 0], cut=True
)
UNDER_PRINT = [
    f"{w}: x {a} to {c}, y {b} to {d}"
    for w, a, b, c, d in (
        ("rating label with the maker name and the model number: leave blank", 231.5, 95.0, 269.5, 114.5),
        ("approval signs", 238.0, 81.5, 264.5, 92.0),
        ("serial number label, white, with a bar code", 225.0, 115.5, 280.5, 125.5),
        ("MADE IN CHINA / FABRIQUE EN CHINE", 221.5, 126.5, 282.0, 131.0),
        ("letter strip, white label, two rows", 122.5, 119.5, 175.5, 130.0),
        ("year label, white", 124.0, 106.0, 149.5, 115.5),
        ("approval text, four lines", 259.0, 218.5, 327.5, 235.0),
        ("CAUTION box between two warning triangles, two lines of text below", 165.0, 213.0, 230.0, 236.0),
        ("waste bin sign", 122.0, 215.0, 135.0, 235.0),
        ("approval sign", 103.5, 224.0, 117.5, 235.0),
        ("approval sign and number", 72.0, 225.5, 98.5, 235.0),
    )
]
P.part(
    "underside",
    "Underside with pressed pattern",
    "panel",
    dict(
        w=DF(357.0, "flat part between the folds"),
        d=D - PANEL_IN * 2 - est(1.0, "fold radius", 0.5),
        h=est(5.0, "depth of the pressed cones", 2),
    ),
    look=dict(type="plate"),
    dims=dict(
        screw_well_dia=UD(17, "rim of the 14 dished wells"),
        screw_well_floor_dia=UD(8.5, "flat floor round the screw head"),
        screw_well_depth=est(2.5, "shading of the dish", 1),
        cone_dia=UD(30, "two larger dishes with a screw in the middle"),
        cone_depth=est(4, "shading of the dish", 2),
        rib_w=UD(19, "five pressed bars"),
        rib_depth=est(0.8, "narrow highlight along the edge", 0.4),
        rib_x=[UD(95, "pressed bar"), UD(200, "pressed bar"), UD(305, "pressed bar")],
        rib_x_y0=UD(32.3, "rear end"),
        rib_x_y1=UD(208.3, "front end"),
        rib_y=[UD(65.8, "pressed bar"), UD(174.5, "pressed bar")],
        rib_y_x0=UD(60, "left end"),
        rib_y_x1=UD(340, "right end"),
        small_hole_dia=UD(4.2, "three round holes", 0.6),
    ),
    profile=dict(
        what="plate with pressed wells, seen from above; height 0 = the lowest face, 2.0 mm above the desk",
        c="photo",
        src="UNDER",
        tol=1.0,
        solids=[dict(inset=[[0, 0], [0, 5.0]], w=357, d=234.8, r=1)]
        + [dish(x, y, 8.5, 4.3, 2.5) for x, y in WELLS]
        + [dish(x, y, 15.0, 4.5, 4.0) for x, y in CONES]
        + [bar(x, 120.3, 19, 176) for x in (95, 200, 305)]
        + [bar(200, y, 280, 19) for y in (65.8, 174.5)]
        + [dict(cyl=[d, 4.5], at=[bx(x), by(y), -0.5], cut=True) for x, y, d in HOLES],
    ),
    material="steel sheet",
    colour="#17171a",
    finish="fine matt black powder coat, white print",
    detail=[
        "Three pressed bars front to rear and two across, all with round ends, make a lattice.",
        "14 screws stand in round dished wells; two larger dishes near the middle and at the left hold a screw each.",
        "White print: the zones are listed under printed, x and y as on the top, +-1 mm; every maker name stays blank.",
    ],
    printed=["All print is white (#e9e9e7); x and y as on the top."] + UNDER_PRINT,
    refs=[("UNDER", "whole underside"), ("LABEL", "print close up")],
    build=["Plate with cut dishes and bars.", "White print in the zones listed under printed."],
    unknown=["whether the bars are pressed in or out; the shading fits both, they are built pressed in", "depth of the dishes"],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=DF(15.0, "x 39.0 to 54.0", 0.4), h=FOOT),
    look=dict(type="foot"),
    profile=dict(kind="revolve", rz=[[7.1, 0], [7.5, 0.4], [7.5, 2.0]], base="desk", c="drw", src="M26f", tol=0.2),
    material="rubber",
    colour="#101011",
    finish="matt",
    detail=["Flat round pad glued on; a ring about 17 mm wide shows round it in the sheet."],
    refs=[("M26f", "width and height"), ("UNDER", "four round feet"), ("FRONT", "feet from the front")],
    build=["Low cylinder with a small bevel."],
)
cross = lambda s, d, z: [
    dict(box=[s, 0.75, d], at=[0, 0, z - d + 0.01], turn=45, cut=True),
    dict(box=[0.75, s, d], at=[0, 0, z - d + 0.01], turn=45, cut=True),
]
P.part(
    "plate_screw",
    "Faceplate screw, countersunk",
    "screw",
    dict(
        dia=photo(4.6, "FLAT", "mean of 14 heads, alike within 0.1", 0.2), h=est(0.3, "head stands a hair below the plate", 0.2)
    ),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(5.5, "FLAT", "countersink: bright ring round the head", 0.2),
        cross_w=photo(2.6, "FLAT", "cross recess", 0.3),
        thread_dia=est(3.0, "usual size for this head", 0.3),
    ),
    profile=dict(
        what="low head in its countersink",
        c="photo",
        src="FLAT",
        tol=0.3,
        base="0.3 mm below the face of the plate",
        solids=[
            dict(rz=[[2.75, -0.1], [2.75, 0.28], [2.65, 0.3], [2.3, 0.05], [2.3, -0.1], [2.75, -0.1]]),
            dict(rz=[[0, -0.1], [2.3, -0.1], [2.3, 0.12], [2.0, 0.25], [0, 0.28]]),
        ]
        + cross(2.6, 0.25, 0.28),
    ),
    material="steel",
    colour="#1b1b1c",
    finish="black oxide, satin",
    refs=[
        ("FLAT", "14 heads from above"),
        ("BKEY", "one head close up"),
        ("BFAD", "one head close up"),
        ("OFFKNOBS", "screws taken out"),
    ],
    build=["Countersunk head with a cross recess, just below the plate."],
    unknown=["thread length"],
)
P.part(
    "case_screw",
    "Screw in the underside",
    "screw",
    dict(dia=UD(7.0, "head width, mean of 14"), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=UD(3.6, "cross recess", 0.6)),
    profile=dict(
        what="pan head with a cross recess",
        c="photo",
        src="UNDER",
        tol=1.0,
        solids=[dict(rz=[[3.5, 0], [3.5, 0.5], [3.0, 1.3], [1.8, 1.75], [0, 1.8]])] + cross(3.6, 1.1, 1.8),
    ),
    material="steel",
    colour="#141415",
    finish="black, slightly glossy",
    refs=[("UNDER", "14 screws in dished wells, two in cones"), ("LABEL", "one head close up")],
    build=["Pan head with a cross recess on the floor of its well."],
    unknown=["thread length"],
)
P.part(
    "wall_screw",
    "Screw in the front and rear wall",
    "screw",
    dict(dia=photo(5.4, "FRONT", "head width, both ends", 0.4), h=est(1.5, "usual low pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.0, "REAR", "cross recess", 0.4)),
    profile=dict(
        what="pan head with a cross recess",
        c="photo",
        src="FRONT",
        tol=0.4,
        solids=[dict(rz=[[2.7, 0], [2.7, 0.4], [2.3, 1.1], [1.4, 1.45], [0, 1.5]])] + cross(3.0, 0.9, 1.5),
    ),
    material="steel",
    colour="#141415",
    finish="black, slightly glossy",
    refs=[("FRONT", "one at each end of the lower panel"), ("REAR", "seven on the rear wall"), ("BFRONT", "left one close up")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def fluted(rz, n, r, wd, dp, z0, z1, ptr, white="#f2f2f0", first=0, extra=()):
    s = [dict(rz=rz)] + [
        dict(box=[wd, 2 * dp, z1 - z0], at=[r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)), z0], turn=a, cut=True)
        for a in [first + i * 360 / n for i in range(n)]
    ]
    return s + [dict(q, colour=white) for q in ptr] + list(extra)


SHAFT = [dict(cyl=[6.0, 4.0], at=[0, 0, -1.0], colour="#2a2a2b")]  # shaft of the pot in the gap under the skirt, est
KREF = [
    ("M26f", "side profile"),
    ("M23", "plan with flutes and pointer"),
    ("OFFKNOBS", "all knobs taken off and laid out"),
    ("BKNOBS", "knobs close up"),
]
KM = dict(kind="rotate", axis="z", range_deg=D1(300, "end dots at 150 degrees either side", 3))
RZ_FX = [[6.8, 0.6], [6.75, 2.1], [5.48, 2.1], [5.25, 18.73], [5.2, 19.08], [4.85, 19.75], [4.07, 20.18], [0, 20.6]]
PT_FX = [
    dict(box=[1.0, 4.15, 0.55], at=[0, -3.5, 20.42]),
    dict(pts=[[-0.5, 2.1], [0.5, 2.1], [0.5, 20.9], [-0.5, 20.9]], d=0.9, at=[0, -5.05, 0]),
]


def small(id, name, colour, refs, detail):
    P.part(
        id,
        name,
        "knob",
        dict(dia=DF(10.96, "body at the skirt", 0.15), skirt_dia=DF(13.6, "skirt", 0.1), h=DZ(20.97, "top of the pointer")),
        look=dict(type="knob", style="knob_pointer fluted", cap_color=colour, body_color=colour, ribs=12),
        dims=dict(
            gap_under_skirt=DZ(0.6, "skirt starts above the plate", 0.15),
            skirt_h=DF(1.5, "step at 2.1"),
            body_dia_top=DF(10.5, "at 18.7"),
            body_top=DZ(20.6, "without the pointer"),
            pointer_w=D1(1.0, "two lines"),
            pointer_inner_radius=D1(2.3, "inner end"),
            flute_count=D1(12, "shapes counted", 0),
            flute_pitch_deg=D1(30, "first one under the pointer", 0.2),
            flute_w=D1(1.0, "10.5 degrees wide"),
            flute_depth=D1(0.4, "radius 5.5 to 5.1"),
        ),
        profile=dict(
            what="turned body with 12 flutes and a raised pointer; heights above the faceplate",
            base="top face; the skirt starts 0.6 mm above it",
            c="drw",
            src="M26f",
            tol=0.2,
            solids=SHAFT + lift(fluted(RZ_FX, 12, 5.5, 1.02, 0.4, 2.1, 18.7, PT_FX)),
        ),
        material="soft-touch plastic (est)",
        colour=colour + ", pointer #f2f2f0",
        finish="satin, softly rounded top",
        detail=detail,
        motion=KM,
        mount="push fit on the shaft of a pot",
        refs=refs,
        build=[
            "Revolve the profile.",
            "Cut 12 straight flutes at 30 degree steps from the skirt to the edge of the top.",
            "White pointer rib from the middle of the top, over the edge and down to the skirt.",
        ],
        unknown=["shaft bore", "draft of the flutes"],
    )


small(
    "knob",
    "FX and EQ knob",
    "#1c1c1d",
    KREF + [("BFRONT", "side with the white pointer"), ("BJOG", "on the unit")],
    ["Black. The white pointer is a raised rib that runs from the top down the whole side."],
)
small(
    "phones_knob",
    "PHONES knob, grey",
    "#6c6d6f",
    [
        ("M26f", "side profile"),
        ("M23", "plan"),
        ("BKEY", "grey knob close up"),
        ("OFFKNOBS", "the grey knob taken off"),
        ("B3Q", "white pointer on the side"),
    ],
    ["Same shape as the FX and EQ knob, but in grey."],
)
RZ_LV = [[7.0, 0.6], [6.89, 3.51], [6.59, 3.8], [5.5, 3.8], [5.43, 5.1], [5.2, 10.82], [4.99, 16.12], [4.72, 16.56], [0, 16.6]]
P.part(
    "level_knob",
    "Channel LEVEL knob, grey with a white cap",
    "knob",
    dict(dia=DF(11.0, "body", 0.15), skirt_dia=DF(14.0, "skirt", 0.1), h=DZ(17.3, "top of the pointer", 0.2)),
    look=dict(type="knob", style="knob_pointer fluted grey", cap_color="#f4f4f2", body_color="#6c6d6f", ribs=12),
    dims=dict(
        gap_under_skirt=DZ(0.6, "skirt starts above the plate", 0.15),
        skirt_h=DF(3.2, "step at 3.8"),
        body_dia_top=DF(10.0, "at 16.1"),
        body_top=DZ(16.6, "grey body"),
        cap_dia_bottom=DF(7.0, "white cap"),
        cap_dia_top=DF(6.0, "white cap"),
        cap_top=DZ(17.1, "white cap"),
        pointer_w=D1(1.0, "two lines"),
        flute_count=D1(12, "shapes counted", 0),
        flute_w=D1(1.28, "13.4 degrees wide"),
        flute_depth=D1(0.75, "radius 5.5 to 4.75"),
    ),
    profile=dict(
        what="turned body with 12 flutes, white cap and white pointer; heights above the faceplate",
        base="top face; the skirt starts 0.6 mm above it",
        c="drw",
        src="M26f",
        tol=0.2,
        solids=SHAFT
        + lift(
            fluted(
                RZ_LV,
                12,
                5.5,
                1.2,
                0.72,
                4.6,
                16.7,
                [
                    dict(rz=[[3.5, 16.5], [3.5, 16.6], [3.0, 17.1], [0, 17.1]]),
                    dict(box=[1.0, 2.3, 0.8], at=[0, -4.05, 16.4], bevel=0.15),
                    dict(pts=[[-0.5, 3.8], [0.5, 3.8], [0.5, 16.9], [-0.5, 16.9]], d=1.0, at=[0, -5.0, 0]),
                ],
            )
        ),
    ),
    material="plastic",
    colour="#6c6d6f, cap and pointer #f4f4f2",
    finish="satin",
    detail=["High grey skirt, grey fluted body, white round cap with a white line down one side."],
    motion=KM,
    mount="push fit on the shaft of a pot",
    refs=KREF + [("BLEFT", "from above"), ("REAR", "the knob from behind")],
    build=["Revolve the body, cut 12 flutes.", "White cap 0.5 mm high and the white rib."],
    unknown=["shaft bore"],
)
RZ_PAN = [[7.0, 0.6], [6.94, 2.6], [5.5, 2.6], [5.43, 5.1], [5.2, 10.82], [5.0, 16.4], [4.8, 18.3], [4.3, 18.95], [0, 19.1]]
P.part(
    "pan_knob",
    "MONITOR PAN knob",
    "knob",
    dict(dia=DF(11.0, "body", 0.15), skirt_dia=DF(14.0, "skirt", 0.1), h=DZ(19.6, "top of the pointer", 0.5)),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1c1c1d", body_color="#1c1c1d", ribs=12),
    dims=dict(
        gap_under_skirt=DZ(0.6, "skirt starts above the plate", 0.15),
        skirt_h=DF(2.0, "step at 2.6"),
        body_top=DZ(19.1, "partly hidden in the drawing", 0.5),
        pointer_w=D1(1.0, "two lines"),
        flute_count=D1(12, "shapes counted", 0),
        flute_w=D1(1.28, "13.4 degrees wide"),
        flute_depth=D1(0.75, "radius 5.5 to 4.75"),
    ),
    profile=dict(
        what="turned body with 12 flutes and a white pointer; heights above the faceplate",
        base="top face; the skirt starts 0.6 mm above it",
        c="drw",
        src="M26f",
        tol=0.4,
        solids=SHAFT
        + lift(
            fluted(
                RZ_PAN,
                12,
                5.5,
                1.2,
                0.72,
                4.0,
                18.0,
                [
                    dict(box=[1.0, 5.2, 0.7], at=[0, -2.9, 18.9]),
                    dict(pts=[[-0.5, 2.6], [0.5, 2.6], [0.5, 19.5], [-0.5, 19.5]], d=1.0, at=[0, -5.0, 0]),
                ],
            )
        ),
    ),
    material="plastic",
    colour="#1c1c1d, pointer #f2f2f0",
    finish="satin",
    detail=["The pointer is notched down at the rear edge of the top on the photo from the front."],
    motion=KM,
    mount="push fit on the shaft of a pot",
    refs=KREF + [("BFRONT", "black knob behind the grey one"), ("ENDL", "side view")],
    build=["Revolve the profile, cut 12 flutes, add the white rib."],
    unknown=["shaft bore", "exact top edge: the PHONES knob stands before it in the front drawing"],
)
RZ_MA = [
    [8.3, 0.6],
    [8.25, 2.1],
    [7.0, 2.1],
    [6.51, 12.6],
    [6.36, 14.77],
    [6.13, 16.55],
    [5.67, 19.03],
    [5.1, 19.96],
    [4.51, 20.19],
    [0, 20.6],
]
P.part(
    "master_knob",
    "MASTER LEVEL knob",
    "knob",
    dict(dia=DF(14.0, "body at the skirt", 0.15), skirt_dia=DF(16.6, "skirt", 0.1), h=DZ(21.25, "top of the pointer")),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1c1c1d", body_color="#1c1c1d", ribs=12),
    dims=dict(
        gap_under_skirt=DZ(0.6, "skirt starts above the plate", 0.15),
        skirt_h=DF(1.5, "step at 2.1"),
        body_dia_mid=DF(13.0, "at 12.6"),
        body_dia_top=DF(11.3, "at 19.0"),
        body_top=DZ(20.6, "without the pointer"),
        pointer_w=drw(1.2, "QSG", "two lines", 0.1),
        flute_count=drw(12, "QSG", "shapes counted", 0),
        flute_w=drw(1.55, "QSG", "13 to 15 degrees wide", 0.15),
        flute_depth=drw(0.5, "QSG", "radius 7.0 to 6.55 below, 5.72 to 5.09 above", 0.1),
    ),
    profile=dict(
        what="turned body with 12 flutes and a white pointer; heights above the faceplate",
        base="top face; the skirt starts 0.6 mm above it",
        c="drw",
        src="M26f",
        tol=0.2,
        solids=SHAFT
        + lift(
            [dict(rz=RZ_MA)]
            + [
                dict(
                    box=[1.55, 2.4, 19.0],
                    at=[7.35 * math.sin(math.radians(a)), -7.35 * math.cos(math.radians(a)), 2.1],
                    axis=[-math.sin(math.radians(a)) * 0.06, math.cos(math.radians(a)) * 0.06, 1],
                    turn=a,
                    cut=True,
                )
                for a in range(0, 360, 30)
            ]
            + [
                dict(box=[1.2, 4.2, 0.75], at=[0, -4.0, 20.4], colour="#f2f2f0"),
                dict(pts=[[-0.6, 2.1], [0.6, 2.1], [0.6, 20.9], [-0.6, 20.9]], d=1.5, at=[0, -5.75, 0], colour="#f2f2f0"),
                dict(pts=[[-0.6, 2.1], [0.6, 2.1], [0.6, 14.5], [-0.6, 14.5]], d=0.7, at=[0, -6.4, 0], colour="#f2f2f0"),
            ]
        ),
    ),
    material="plastic",
    colour="#1c1c1d, pointer #f2f2f0",
    finish="satin, top slightly domed",
    detail=["The largest knob; its side leans in more towards the top."],
    motion=KM,
    mount="push fit on the shaft of a pot",
    refs=[
        ("M26f", "side profile at the right end"),
        ("QSG", "plan"),
        ("ENDR", "close view from the right end"),
        ("OFFKNOBS", "taken off"),
    ],
    build=["Revolve the profile, cut 12 flutes that follow the lean of the side, add the white rib."],
    unknown=["shaft bore"],
)
RZ_EN = [
    [7.0, -1.6],
    [6.92, 1.4],
    [6.86, 2.0],
    [6.33, 12.05],
    [5.82, 12.83],
    [5.46, 12.9],
    [4.95, 12.9],
    [4.7, 12.6],
    [2.5, 12.3],
    [0, 12.25],
]
P.part(
    "encoder_knob",
    "BEATS and SEL encoder knob",
    "encoder",
    dict(dia=DF(13.8, "body", 0.1), h=DZ(12.9, "top rim")),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#161617", ribs=18),
    dims=dict(
        opening_dia=D1(16.0, "inner ring round the knob"),
        opening_rim_dia=D1(17.0, "outer ring"),
        top_rim_dia=DF(10.9, "flat rim"),
        dish_dia=D1(9.9, "edge of the dish"),
        dish_depth=est(0.65, "soft shade in the dish", 0.3),
        groove_count=D1(18, "shapes counted", 0),
        groove_pitch_deg=D1(20, "first one at the rear", 0.2),
        groove_w=D1(0.95, "8.2 degrees wide"),
        groove_depth=D1(0.5, "radius 6.87 to 6.36"),
    ),
    profile=dict(
        what="turned body with 18 grooves and a dished top; heights above the faceplate",
        base="top face",
        c="drw",
        src="M26f",
        tol=0.2,
        solids=lift(
            [dict(rz=RZ_EN)]
            + [
                dict(
                    box=[0.95, 1.0, 11.4],
                    at=[6.75 * math.sin(math.radians(a)), -6.75 * math.cos(math.radians(a)), 1.4],
                    axis=[-math.sin(math.radians(a)) * 0.05, math.cos(math.radians(a)) * 0.05, 1],
                    turn=a,
                    cut=True,
                )
                for a in range(0, 360, 20)
            ]
        ),
    ),
    material="plastic",
    colour="#161617",
    finish="satin black, no pointer",
    detail=[
        "18 straight grooves with flat lands between them; each groove ends in a small round just above the plate.",
        "The knob stands in a round opening with a fine ring of shade round it.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual tact travel", 0.3)),
    refs=[
        ("M26f", "side profile"),
        ("M23", "plan with grooves and rings"),
        ("BKNOBS", "SEL knob close up"),
        ("OFFKNOBS", "taken off"),
    ],
    build=["Revolve the profile with its dished top.", "Cut 18 grooves.", "Round opening in the plate."],
    unknown=["detents per turn"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
GREY, PRINT = "#b4b7bd", "#101011"
KEYUP = 0.5  # keys stand higher than the front drawing shows (1.5): visible front faces of 29 keys on the BFRONT photo give 1.8 to 2.0, the same faces laid over


# the Blender build 1.9 to 2.0; lit keys on the HERO photo read more (2.6) because the light spreads
def up(solids):
    for q in lift(solids):
        q["at"] = [q["at"][0], q["at"][1], round(q["at"][2] + KEYUP, 3)]
    return solids


def key(id, name, w, d, ow, od, light, colour, refs, top=PRINT, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=D1(w, "key"),
            d=D1(d, "key"),
            h=photo(
                2.0,
                "BFRONT",
                "top above the faceplate: height of the visible front face, 29 keys; the front drawing shows 1.5",
                0.4,
            ),
            corner_r=D1(0.9, "key corner", 0.2),
        ),
        dims=dict(
            opening_w=D1(ow, "opening"),
            opening_d=D1(od, "opening"),
            opening_corner_r=D1(1.1, "opening"),
            print_w=D1(w - 1.5, "dark top print"),
            print_d=D1(d - 1.5, "dark top print"),
            print_corner_r=D1(0.5, "dark top print"),
            top_bevel=DF(0.48, "bevelled edge, 0.48 high"),
        ),
        look=dict(type="button", style="framed", light=light),
        profile=dict(
            what="rounded block with a bevelled top edge; heights above the faceplate",
            base="top face",
            c="drw",
            src="M26f",
            tol=0.4,
            solids=up(
                [
                    dict(inset=[[0, -2.0], [0, 1.02], [0.42, 1.5]], w=w, d=d, r=0.9, colour=GREY),
                    dict(inset=[[0, 1.48], [0, 1.53]], w=w - 1.5, d=d - 1.5, r=0.5, colour=top),
                ]
            ),
        ),
        material="translucent plastic with a printed top",
        colour=colour,
        finish="satin, light edge 0.75 mm wide all round",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=refs,
        light=dict(colour=light, where="edge all round and the letters; the dark print stays dark"),
        build=[
            "Rounded block with a small bevel.",
            "Dark print 0.75 mm in from the edge.",
            "Opening in the plate 0.6 mm larger on every side.",
        ],
        detail=["Off, the edge is a cool light grey (about #b4b7bd)."] + kw.pop("detail", []),
        **kw,
    )


KB = [("M23", "plan: opening, key and print"), ("M26f", "height"), ("FLAT", "lit, from above"), ("BJOG", "close up")]
SM = (17.03, 7.53, 18.2, 8.7)
key(
    "key_blue",
    "Key with blue light (FX ON, LOOP IN and OUT)",
    *SM,
    "#2f7bff",
    "light grey edge, black top",
    KB + [("HIGH", "lit blue")],
)
key(
    "key_red",
    "Key with red light (HOT CUE 1 to 4, AUTO/EXIT)",
    *SM,
    "#ff2a35",
    "light grey edge, black top",
    KB + [("HIGH", "lit red")],
)
key(
    "key_cue_mon",
    "CUE key of a channel",
    *SM,
    "#ff2a35",
    "light grey edge, black top with red letters",
    KB + [("BFAD", "the same key type close up")],
)
key("key_sync", "SYNC key", *SM, "#ff9a1c", "light grey edge, black top with amber letters", KB + [("BFAD", "unlit, close up")])
key(
    "key_shift",
    "SHIFT key",
    *SM,
    "#ffffff",
    "light grey edge, white top with black letters",
    [("M23", "plan"), ("BJOG", "white key close up"), ("BLEFT", "from above")],
    top="#e4eaf0",
    detail=["The only key with a white top; the letters are black."],
)
key(
    "key_cue",
    "CUE key",
    21.03,
    13.03,
    22.2,
    14.2,
    "#ff2a35",
    "light grey edge, black top with red letters",
    KB + [("LIT_KEYS", "lit, close up")],
)
key(
    "key_play",
    "PLAY/PAUSE key",
    21.03,
    13.03,
    22.2,
    14.2,
    "#3ddc4a",
    "light grey edge, black top with a green sign",
    KB + [("LIT_KEYS", "lit, close up")],
)


def rkey(
    id,
    name,
    dia,
    hole,
    refs,
    solids,
    light=None,
    colour="#121213",
    dims=None,
    h=1.5,
    detail=(),
    style="rubber round",
    unknown=(),
    build=(),
):
    P.part(
        id,
        name,
        "button",
        dict(dia=D1(dia, "key"), h=est(h + KEYUP, "as drawn (1.5) plus the 0.5 that the square keys show on the photo", 0.4)),
        dims=dict(opening_dia=D1(hole, "opening"), **(dims or {})),
        look=dict(dict(type="button", style=style, hole_dia=hole), **({"light": light} if light else {})),
        profile=dict(
            what="round key; heights above the faceplate", base="top face", c="drw", src="M26f", tol=0.4, solids=up(solids)
        ),
        material="translucent plastic with a printed top" if light else "black plastic",
        colour=colour,
        finish="satin",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        light=dict(colour=light, where="ring round the dark top") if light else None,
        refs=refs,
        detail=list(detail),
        build=list(build) or ["Low round key with a soft top edge in a round opening."],
        unknown=list(unknown),
    )


SIGN = lambda minus: [dict(box=[2.75, 0.62, 0.05], at=[0, 0, 1.5], colour="#f2f2f0")] + (
    [] if minus else [dict(box=[0.62, 2.5, 0.05], at=[0, 0, 1.5], colour="#f2f2f0")]
)
dome = lambda r: dict(rz=[[r, -1.5], [r, 0.75], [r - 0.3, 1.2], [r - 0.9, 1.45], [0, 1.52]])
RR = [("M23", "plan: opening and key"), ("BKNOBS", "close up"), ("BLEFT", "from above")]
rkey(
    "key_minus",
    "Round key with a minus sign",
    8.0,
    8.7,
    RR + [("BJOG", "pitch bend keys close up")],
    [dome(4.0)] + SIGN(True),
    dims=dict(sign_w=D1(2.75, "minus"), sign_line=D1(0.62, "line width")),
    detail=["Black with a white minus."],
)
rkey(
    "key_plus",
    "Round key with a plus sign",
    8.0,
    8.7,
    RR + [("BJOG", "pitch bend keys close up")],
    [dome(4.0)] + SIGN(False),
    dims=dict(sign_w=D1(2.76, "plus"), sign_d=D1(2.48, "plus"), sign_line=D1(0.62, "line width")),
    detail=["Black with a white plus."],
)
rkey(
    "key_round",
    "Small black round key (BACK, FWD, BROWSE 1 and 2, SAMPLE MODE)",
    7.06,
    8.7,
    RR,
    [dome(3.53)],
    detail=["Plain black, no light, top slightly domed."],
)
rkey(
    "key_load",
    "LOAD key, larger black round key",
    9.53,
    11.2,
    RR,
    [dict(rz=[[5.01, -1.5], [5.01, 0.7], [4.76, 0.76], [4.76, 1.1], [4.5, 1.4], [3.9, 1.5], [0, 1.52]])],
    dims=dict(flange_dia=DF(10.02, "step 0.74 below the top")),
    detail=["Plain black, no light."],
)
NOTE = [
    [-0.52, 0.98],
    [-0.98, 0.62],
    [-1.32, 0.75],
    [-1.42, 1.15],
    [-1.12, 1.52],
    [-0.6, 1.5],
    [-0.24, 1.1],
    [-0.02, -1.35],
    [0.75, -1.05],
    [1.12, -0.45],
    [1.02, 0.3],
    [1.38, -0.4],
    [1.12, -1.35],
    [0.25, -1.95],
    [-0.18, -2.05],
]
rkey(
    "key_lock",
    "KEY LOCK key with a note",
    8.0,
    8.7,
    [("M23", "plan with the note"), ("BKEY", "close up, lit"), ("BRIGHT", "from above")],
    [
        dict(rz=[[4.0, -1.5], [4.0, 1.0], [3.62, 1.5], [0, 1.5]], colour=GREY),
        dict(rz=[[3.27, 1.48], [3.27, 1.53], [0, 1.53]], colour=PRINT),
        dict(xy=NOTE, h=0.03, at=[0, 0, 1.53], colour="#c9b2ac"),
    ],
    light="#ff7a5a",
    colour="light grey edge, black disc with a note",
    dims=dict(print_dia=D1(6.53, "black disc"), note_h=D1(3.75, "note sign", 0.2)),
    style="round_icon",
    detail=["Lit it shows a warm red ring and note."],
)
rkey(
    "key_vinyl",
    "VINYL MODE key",
    7.06,
    8.7,
    [("M23", "plan with the black disc"), ("BFAD", "unlit, close up"), ("BJOG", "close up"), ("FLAT", "lit amber")],
    [
        dict(rz=[[3.53, -1.5], [3.53, 1.0], [3.2, 1.5], [0, 1.5]], colour=GREY),
        dict(rz=[[2.82, 1.48], [2.82, 1.53], [0, 1.53]], colour=PRINT),
    ],
    light="#ff9a1c",
    colour="light grey edge, black disc",
    dims=dict(print_dia=D1(5.65, "black disc")),
    style="round_icon",
    detail=["Lit it shows an amber ring."],
)
P.part(
    "led",
    "Round indicator lamp",
    "led",
    dict(dia=D1(2.3, "opening", 0.1), h=est(0.1, "about level with the plate", 0.15)),
    look=dict(type="led", color="#ff9a1c"),
    dims=dict(opening_dia=D1(2.3, "opening", 0.1), lens_dia=D1(2.0, "lens", 0.1)),
    profile=dict(
        kind="revolve", rz=[[1.0, -1.0], [1.0, 0.05], [0.7, 0.1], [0, 0.12]], base="top face", c="drw", src="M23", tol=0.2
    ),
    material="clear plastic",
    colour="#3a3a3c, smoky when off",
    finish="gloss",
    light=dict(colour="#ff9a1c", where="whole lens"),
    refs=[("M23", "three circles"), ("BRIGHT", "lamp beside SAMPLE MODE"), ("BLEFT", "unlit")],
    build=["Small lens in a 2.3 mm hole."],
    unknown=["light colour: no photo shows it lit; amber is an assumption"],
)

# ---- jog -----------------------------------------------------------------------------------------------------------------
RZ_J = [
    [51.6, 4.81],
    [51.6, 5.09],
    [51.44, 5.33],
    [50.78, 6.35],
    [50.4, 6.8],
    [49.75, 7.9],
    [47.95, 10.7],
    [46.2, 12.8],
    [45.8, 14.05],
    [45.33, 14.4],
    [44.95, 14.51],
]


def zj(r):
    for (a, b), (c, d) in zip(RZ_J[1:], RZ_J[2:]):
        if c <= r <= a:
            return b + (d - b) * (a - r) / (a - c)
    return 14.51 if r < 45 else 5.09


pol = lambda a, r: [round(r * math.cos(math.radians(a)), 3), round(r * math.sin(math.radians(a)), 3), round(zj(r), 3)]
FLAME = [
    (23.3, 46.7),
    (35.5, 47.1),
    (45.0, 47.9),
    (46.4, 48.3),
    (47.2, 48.8),
    (46.7, 49.2),
    (45.0, 49.8),
    (41.9, 50.4),
    (45.0, 50.35),
    (49.0, 50.1),
    (53.3, 49.75),
    (57.8, 49.0),
    (59.3, 48.4),
    (59.4, 48.0),
    (57.1, 47.2),
    (51.0, 46.6),
    (45.2, 46.3),
]
NX, NZ = 0.841, 0.541
dimple = lambda a: dict(
    ball=4.24,
    at=[
        (48.76 + 1.12 * NX) * math.cos(math.radians(a)),
        (48.76 + 1.12 * NX) * math.sin(math.radians(a)),
        9.47 + 1.12 * NZ - 2.12,
    ],
    cut=True,
)
P.part(
    "jog_base",
    "Fixed ring round the jog",
    "ring",
    dict(dia=DF(110.5, "outer edge at the plate"), h=DZ(4.8, "inner edge")),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=D1(111.1, "hole in the faceplate"),
        top_outer_dia=DF(110.3, "2.48 above the faceplate"),
        top_inner_dia=DF(105.0, "4.8 above the faceplate"),
        wall_h=DZ(2.48, "upright side"),
        slope_h=DF(2.3, "2.48 to 4.8"),
    ),
    profile=dict(
        kind="revolve",
        rz=liftz(
            [
                [51.9, -1.0],
                [55.25, -1.0],
                [55.25, 0],
                [55.16, 2.48],
                [53.65, 4.5],
                [53.1, 4.75],
                [52.5, 4.8],
                [51.9, 4.7],
                [51.9, -1.0],
            ]
        ),
        base="top face",
        c="drw",
        src="M26f",
        tol=0.2,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "Low black collar with a sloping top; the wheel turns inside it above a dark gap.",
        "It belongs to the subframe and stays on the unit when the faceplate comes off.",
    ],
    refs=[
        ("M26f", "side outline"),
        ("M23", "plan"),
        ("BKEY", "collar and gap close up"),
        ("OPEN", "collar with the faceplate off"),
    ],
    build=["Revolve the ring."],
    unknown=["depth of the gap"],
)
P.part(
    "jog_rim",
    "Jog wheel",
    "jog",
    dict(
        dia=DF(103.2, "lower edge"),
        top_dia=DF(89.9, "flat top"),
        h=DZ(14.51, "top above the faceplate"),
        recess_dia=D1(111.1, "hole in the faceplate"),
        hub_dia=D1(81.0, "black plate"),
    ),
    look=dict(
        type="jog_wheel", style="jog_compact", top_finish="matte", top_color="#1a1a1b", rim_color="#1d1d1e", hub_color="#161617"
    ),
    dims=dict(
        wheel_bottom=DZ(4.81, "lower edge above the faceplate"),
        dimple_count=D1(16, "eight pairs", 0),
        dimple_first_deg=D1(25, "from +x toward the player; then 35, 70, 80 and so on", 0.3),
        dimple_pair_deg=D1(10, "between the two of a pair", 0.3),
        dimple_pitch_deg=D1(45, "pair to pair", 0.3),
        dimple_radius=D1(48.76, "centre"),
        dimple_dia=D1(3.6, "4.0 degrees wide, 1.9 mm in plan on the slope", 0.3),
        dimple_depth=est(1.0, "shade in the close-up", 0.4),
        dimple_centre_z=DZ(9.47, "above the faceplate"),
        flame_count=D1(8, "counted", 0),
        flame_pitch_deg=D1(45, "pitch", 0.3),
        flame_groove_w=est(0.5, "fine crease in the close-up", 0.25),
        flame_groove_depth=est(0.3, "fine crease in the close-up", 0.2),
        flame_outline_deg_r=[list(p) for p in FLAME],
    ),
    profile=dict(
        what="turned wheel with 16 round dimples and 8 flame-shaped creases; heights above the faceplate",
        base="top face",
        c="drw",
        src="M26f",
        tol=0.2,
        solids=lift(
            [dict(rz=[[0, 4.81]] + RZ_J + [[42.9, 14.51], [42.75, 14.1], [0, 14.1]])]
            + [dimple(a + 45 * k) for k in range(8) for a in (25, 35)]
            + [dict(path=[pol(a + 45 * k, r) for a, r in FLAME + FLAME[:1]], dia=0.6, cut=True) for k in range(8)]
        ),
    ),
    material="plastic",
    colour="#1d1d1e",
    finish="satin black, fine grain",
    detail=[
        "Sloping side with pairs of round dimples and a curved flame line between the pairs.",
        "The top edge is a narrow satin ring 1.3 mm wide round the silver ring.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.3, "touch top", 0.3)),
    refs=[
        ("M26f", "side outline and dimples"),
        ("M23", "plan with dimples and flame lines"),
        ("BKEY", "side close up"),
        ("BJOG", "whole wheel"),
        ("ENDR", "wheel from the end"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 16 round dimples on the slope.",
        "Cut eight flame lines as fine creases (points are degrees from +x toward the player and radius).",
        "Let the plate into the top.",
    ],
    unknown=["depth of dimples and creases"],
)
P.part(
    "jog_plate",
    "Jog top: silver ring with a black disc",
    "jog",
    dict(dia=D1(85.5, "outer edge of the silver ring"), h=est(0.4, "thin plate let into the top", 0.2)),
    look=dict(type="jog_plate"),
    dims=dict(
        silver_ring_inner_dia=D1(81.0, "edge of the black disc"),
        ring_groove_dias=[D1(84.24, "fine line"), D1(83.3, "fine line"), D1(82.37, "fine line")],
    ),
    profile=dict(
        what="flat disc; heights from its underside",
        c="drw",
        src="M23",
        tol=0.2,
        solids=[
            dict(rz=[[42.75, 0], [42.75, 0.36], [42.6, 0.4], [40.5, 0.4], [40.5, 0], [42.75, 0]], colour="#c9cacb", metal=True),
            dict(rz=[[0, 0], [40.5, 0], [40.5, 0.38], [0, 0.38]], colour="#1a1a1b"),
        ],
    ),
    material="aluminium ring, printed or coated black disc (est)",
    colour="#1a1a1b disc, #c9cacb ring",
    finish="disc: matt black with a very fine grain; ring: bright, turned, with fine circular lines",
    refs=[("M23", "circles"), ("BKEY", "ring and disc close up"), ("BRIGHT", "from above")],
    build=["Black disc 81 mm wide with a fine grain.", "Bright ring 2.25 mm wide with three fine circular lines."],
)

# ---- faders --------------------------------------------------------------------------------------------------------------
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F678"].w,
            d=T["F678"].h,
            h=DZ(13.5, "top above the faceplate"),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=DZ(0.91, "lower edge"),
        top_w=DF(14.65, "just below the top corner"),
        top_corner_r=DF(0.5, "upper corner"),
        top_d=D1(7.6, "between the two step lines of the plan less the lean", 0.8),
        foot_step_z=[DZ(1.76, "line on the side"), DZ(2.69, "line on the side"), DZ(6.0, "line on the side")],
        line_w=D1(0.9, "white line"),
        plan_line_1=D1(0.86, "line from the rear edge"),
        plan_line_2=D1(11.62, "line from the rear edge"),
    ),
    profile=dict(
        kind="two outlines",
        wide=mir(liftz([[7.75, 0.91], [7.33, 13.02], [6.85, 13.5]])),
        narrow=mir(liftz([[6.23, 0.91], [6.23, 1.76], [5.4, 2.69], [4.6, 6.0], [4.1, 12.9], [3.5, 13.5]])),
        c="drw",
        src="M26f",
        tol=0.4,
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white line across the top and down both ends",
    detail=[
        "Broad cap with a foot that flares out to the front and the rear.",
        "White line runs left to right over the top and down both short ends.",
    ],
    motion=dict(
        kind="slide", axis="y", travel_mm=drw(60, "QSG", "first to last scale line 60.0; a test gives a 60 mm slider", 1)
    ),
    refs=[
        ("M26f", "front elevation"),
        ("M23", "plan"),
        ("BKEY", "cap close up: line, flare and end"),
        ("B3Q", "side of the cap"),
        ("ENDR", "cap from the end"),
    ],
    build=["Body that both outlines share.", "White inlay 0.9 mm wide."],
    unknown=["exact side outline: only photos show it (est from BKEY)", "fork that holds the lever"],
)
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F681"].w,
            d=T["F681"].h,
            h=DZ(14.91, "top above the faceplate"),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=DZ(0.91, "lower edge"),
        top_w=DF(18.04, "long side at the top"),
        top_d=DF(5.3, "short side at the top"),
        line_w=D1(1.0, "two lines, 1.0 apart"),
        side_break_z=DZ(13.56, "short side breaks to the top"),
    ),
    profile=dict(
        kind="two outlines",
        wide=mir(liftz([[10.17, 0.91], [9.2, 13.9], [8.6, 14.6], [8.2, 14.91]])),
        narrow=mir(liftz([[5.5, 0.91], [4.14, 13.56], [3.4, 14.5], [2.65, 14.91]])),
        c="drw",
        src="M26f",
        tol=0.2,
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white line over the top and down both ends",
    detail=["Wedge with a flat top; the white line is a thin inlay that runs over the top and down both short ends."],
    motion=dict(kind="slide", axis="y", travel_mm=pub(45, "M27", "channel fader and crossfader 45 mm")),
    refs=[
        ("M26f", "both elevations: channel cap and crossfader cap"),
        ("M23", "plan"),
        ("BFAD", "three caps close up"),
        ("RULER", "crossfader cap beside a steel ruler"),
        ("CARRIER", "the fader under it"),
    ],
    build=["Body that both outlines share.", "White inlay 1.0 mm wide."],
    unknown=["fork that holds the lever"],
)

# ---- rear and front parts ------------------------------------------------------------------------------------------------
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=DR(10.9, "flange"), protrude=D1(3.55, "end of the barrel behind the rear edge")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        barrel_dia=DR(8.3, "barrel"),
        barrel_end_dia=DR(6.3, "chamfered end"),
        pin_hole_dia=DR(3.5, "hole"),
        pitch=DR(14.0, "R to L"),
        barrel_straight=D1(2.55, "before the chamfer"),
    ),
    profile=dict(
        what="barrel with a chamfered end; heights out of the wall, counted from the rear or front edge of the frame",
        c="drw",
        src="M26r",
        tol=0.2,
        solids=[
            dict(
                rz=[
                    [5.45, -2.1],
                    [5.45, -1.5],
                    [4.6, -1.1],
                    [4.15, -1.1],
                    [4.15, 2.55],
                    [3.15, 3.55],
                    [1.75, 3.5],
                    [1.75, -1.0],
                    [0, -1.0],
                ],
                metal=True,
                colour="#c8c8c6",
            ),
            dict(rz=[[1.75, 0.2], [2.95, 3.6], [1.9, 3.65], [1.75, 0.2]], colour="#d8d8d4"),
        ],
    ),
    material="nickel barrel, plastic insert",
    detail=[
        "Barrel and flange are bright nickel; only the ring inside the barrel is red (R) or white (L).",
        "The flange has one narrow slot at its upper side, about 45 degrees toward the screw between the pair (BREAR photo).",
    ],
    colour="nickel; insert red on R, white on L",
    finish="bright nickel",
    standard="rca-panel-jack",
    refs=[
        ("M26r", "four circles"),
        ("M23", "plan: stands 3.55 mm out"),
        ("REAR", "red and white inserts"),
        ("BREAR", "sockets at an angle"),
    ],
    build=["Flange, barrel, coloured insert, dark hole."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=DR(13.3, "cut-out in the panel", 0.3),
        hgt=DR(11.6, "cut-out in the panel", 0.3),
        recess=est(1.0, "the socket sits just inside the wall", 0.7),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(shell_w=est(12.0, "standard part", 0.2), shell_h=est(10.9, "standard part", 0.2)),
    material="steel shell, light insert",
    colour="#d9d9d4",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M26r", "cut-out and socket"), ("REAR", "straight on"), ("BREAR", "at an angle")],
    build=["Use the shared USB-B socket in a rectangular cut-out."],
)
JEND = 6.3  # end of the bush outside the frame edge: 6.5 and 6.4 (front, two photos), 6.0 (rear photo)


def JACK(wall):
    return [
        dict(
            rz=[[4.0, -wall], [9.0, -wall], [9.0, 0.7 - wall], [8.8, 0.9 - wall], [4.0, 0.9 - wall]], metal=True, colour="#c4c5c4"
        ),
        dict(
            xy=[[8.05 * math.cos(math.radians(a)), 8.05 * math.sin(math.radians(a))] for a in range(0, 360, 60)],
            h=2.0,
            at=[0, 0, 0.9 - wall],
            metal=True,
            colour="#cfd0cf",
        ),
        dict(
            rz=[
                [3.3, -1.0],
                [6.0, -1.0],
                [6.0, 4.4 - wall],
                [5.7, 4.6 - wall],
                [5.2, 4.8 - wall],
                [5.2, JEND - 0.3],
                [4.5, JEND],
                [3.3, JEND],
                [3.3, -1.0],
            ],
            colour="#0f0f10",
        ),
        dict(
            rz=[[3.3, 3.0], [4.45, 3.0], [4.45, JEND + 0.05], [3.7, JEND + 0.05], [3.3, JEND - 0.3], [3.3, 3.0]],
            metal=True,
            colour="#d5d6d5",
        ),
        dict(cyl=[6.6, 0.5], at=[0, 0, -1.0], colour="#050505"),
    ]


def jack(id, name, src, refs, hole, wall):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=drw(18.0, src, "washer", 0.15),
            protrude=photo(
                JEND,
                "HERO" if wall < 2 else "BREAR",
                "end of the bush outside the frame edge, read in the solved photo: 6.5 and 6.4 at the front, 6.0 at the rear; the plan drawing shows 4.6",
                0.5,
            ),
        ),
        look=dict(type="socket", style="jack_6_35 hex"),
        dims=dict(
            nut_af=drw(14.0, src, "hexagon nut across the flats", 0.4),
            collar_dia=drw(12.0, src, "black collar next to the nut", 0.1),
            bush_dia=drw(10.4, src, "bush in front of the collar", 0.1),
            bush_end_dia=drw(9.0, src, "end of the bush", 0.1),
            hole_dia=drw(hole, src, "hole", 0.2),
            bush_bevel=D1(0.3, "bevel at the end"),
            collar_end=est(4.6 - wall, "top of the collar outside the frame edge, from the HERO photo", 0.7),
            washer_h=est(0.9, "usual washer", 0.3),
            nut_h=est(2.0, "visible side of the nut on the HERO photo", 0.6),
            wall_behind_frame_edge=PANEL_IN,
        ),
        profile=dict(
            what="washer, hexagon nut and bush; heights out of the wall, counted from the rear or front edge of the frame",
            c="drw",
            src=src,
            tol=0.3,
            solids=JACK(wall),
        ),
        material="nickel washer and nut, black bush with a bright inner ring",
        colour="#c4c5c4 metal, #0f0f10 bush",
        finish="bright nickel",
        standard="jack-6.35-panel",
        refs=refs,
        build=["Washer, hexagon nut, black threaded bush, bright inner ring, dark hole."],
        unknown=["turn of the nut: it differs from unit to unit"],
    )


jack(
    "mic_jack",
    "6.35 mm MIC jack",
    "M26r",
    [
        ("M26r", "five circles and the nut"),
        ("M23", "plan: 4.6 mm outside the frame; the photos show more"),
        ("REAR", "straight on"),
        ("BREAR", "at an angle"),
    ],
    7.4,
    2.1,
)
jack(
    "phones_jack",
    "6.35 mm PHONES jack",
    "M26f",
    [
        ("M26f", "circles and the nut"),
        ("M23", "plan: 4.6 mm outside the frame; the photos show more"),
        ("FRONT", "straight on"),
        ("BJOG", "close up"),
    ],
    7.4,
    1.7,
)
P.part(
    "rear_knob",
    "AUX LEVEL and MIC LEVEL knob",
    "knob",
    dict(dia=DR(10.4, "knob"), protrude=D1(10.55, "end behind the rear edge")),
    look=dict(type="knob", style="knob_pointer smooth", body_color="#151516", cap_color="#151516"),
    dims=dict(
        end_dia=D1(7.5, "flat end"),
        end_edge_r=D1(1.0, "rounded edge"),
        body_end_dia=D1(9.5, "before the rounded edge"),
        pointer_w=D1(1.2, "white line"),
        pointer_len=photo(3.3, "REAR", "white line on the end face", 0.4),
    ),
    profile=dict(
        what="knob with a rounded end and a white line; heights out of the wall, counted from the rear or front edge of the frame",
        c="drw",
        src="M23",
        tol=0.2,
        solids=[
            dict(cyl=[6.0, 4.0], at=[0, 0, -2.1], colour="#2a2a2b"),
            dict(rz=[[5.2, 0.0], [4.75, 9.55], [4.45, 10.25], [3.75, 10.55], [0, 10.55]]),
            dict(box=[1.2, 3.6, 0.1], at=[0, -2.6, 10.52], colour="#f2f2f0"),
            dict(pts=[[-0.6, 9.0], [0.6, 9.0], [0.6, 10.4], [-0.6, 10.4]], d=0.5, at=[0, -4.45, 0], colour="#f2f2f0"),
        ],
    ),
    material="plastic",
    colour="#151516, line #f2f2f0",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=DR(270, "end dots", 10)),
    refs=[("M26r", "circle and dots"), ("M23", "plan: stands 10.55 mm out"), ("REAR", "straight on"), ("BREAR", "at an angle")],
    build=["Slightly tapered round knob with a rounded end.", "White line from the middle to the edge."],
    unknown=["fine ribs along its side: the plan shows close lines, no photo shows them clearly"],
)
P.part(
    "trim_knob",
    "AUX MONITOR LEVEL knob, small",
    "knob",
    dict(dia=DR(7.0, "knob"), protrude=D1(3.35, "end behind the rear edge")),
    look=dict(type="knob", style="smooth no_pointer", body_color="#121213", cap_color="#121213"),
    dims=dict(end_dia=DR(6.2, "end face"), slot_w=est(0.8, "dark line across the end on the photo", 0.4)),
    profile=dict(
        what="low black button; heights out of the wall, counted from the rear or front edge of the frame",
        c="drw",
        src="M23",
        tol=0.2,
        solids=[dict(rz=[[3.5, -2.1], [3.4, 2.4], [2.9, 2.95], [2.5, 3.35], [0, 3.35]])],
    ),
    material="plastic",
    colour="#121213",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=DR(240, "end dots", 10)),
    refs=[("M26r", "two circles and dots"), ("M23", "plan: stands 3.35 mm out"), ("REAR", "straight on")],
    build=["Low round button with a bevelled end."],
    unknown=["pointer: none is seen"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=photo(7.2, "REAR", "slot", 0.3),
        hgt=photo(3.2, "REAR", "slot", 0.3),
        recess=est(4, "usual depth of the standard slot", 1.5),
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the panel",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M26r", "slot below two small circles"), ("REAR", "straight on")],
    build=["Rounded slot cut into the wall."],
)
P.part(
    "rivet",
    "Small rivet above the security slot",
    "screw",
    dict(dia=DR(3.0, "circle"), h=est(0.8, "round shade on the photo", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="revolve", rz=[[1.5, 0], [1.35, 0.4], [0.8, 0.75], [0, 0.8]], base="rear wall", c="drw", src="M26r", tol=0.2
    ),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("M26r", "two circles 12.5 mm apart"), ("REAR", "two round heads")],
    build=["Low round head."],
    unknown=["whether it is a rivet head or the end of a stud"],
)

# ---- places: case --------------------------------------------------------------------------------------------------------
P.place("lower_chassis", "chassis", 200, 120, 0)
P.place("frame", "body", 200, 120, DF(22.0, "lower edge"))
P.place("faceplate", "cover", 200, 120, H - est(1.2, "plate thickness", 0.4))
P.place("subframe", "subframe", 200, 120, est(41.8, "6 mm below the plate", 2), parent="body")
P.place("rear_panel", "rear_panel", 200, PANEL_IN + 1.0, DR(30.5, "middle of z 22 to 39", 0.4), face="rear", parent="chassis")
P.place("underside", "bottom", 200, 120, FOOT, parent="chassis")
for n, x, y in (("lrear", 46.5, 17.0), ("rrear", 353.5, 17.0), ("lfront", 46.5, 223.3), ("rfront", 353.5, 223.3)):
    P.place("foot", f"foot_{n}", DF(x, "foot", 0.3), UD(y, "centre"), 0, parent="bottom")
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        UD(x, "centre of the well"),
        UD(y, "centre of the well"),
        est(4.5, "floor of the well", 1),
        parent="bottom",
        face="bottom",
    )
for i, (x, y) in enumerate(CONES):
    P.place(
        "case_screw",
        f"cone_screw_{i + 1}",
        UD(x, "centre of the dish"),
        UD(y, "centre of the dish"),
        est(6.0, "floor of the dish", 2),
        parent="bottom",
        face="bottom",
    )
SCREWS = [
    (10, 10),
    (151, 10),
    (10, 78),
    (10, 151),
    (10, 230),
    (145, 120),
    (151, 230),
    (390, 10),
    (249, 10),
    (390, 84.8),
    (390, 151),
    (390, 230),
    (255, 120),
    (249, 230),
]
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        photo(x, "FLAT", "head centre, picture corrected on 18 drawn openings", 0.2),
        photo(y, "FLAT", "head centre, picture corrected on 18 drawn openings", 0.2),
        est(48.63, "head level with the plate", 0.2),
        parent="cover",
        face="top",
    )
FY, RY = D - PANEL_IN, PANEL_IN
for s, x in (("l", 18.2), ("r", 381.8)):
    P.place(
        "wall_screw",
        f"front_screw_{s}",
        photo(x, "HERO", "three solved photos: 18.3, 17.9, 18.3 and 382.3, 382.3, 380.9", 0.5),
        FY,
        photo(17.2, "FRONT", "mean of both ends", 0.4),
        face="front",
        parent="chassis",
    )
for n, x, z in (("l", 18.4, 17.0), ("r", 381.4, 17.1), ("usb", 180.8, 17.5), ("master", 160.9, 25.0), ("aux", 92.0, 25.0)):
    P.place(
        "wall_screw",
        f"rear_screw_{n}",
        photo(x, "BREAR", "read on the wall plane, set by ten drawn marks", 0.4),
        RY,
        photo(z, "BREAR", "mean of the straight photo and the plane fit", 0.6),
        face="rear",
        parent="chassis",
    )
for s, x in (("l", 355.0), ("r", 367.5)):
    P.place("rivet", f"rivet_{s}", DR(x, "circle"), RY, DR(28.0, "circle"), face="rear", parent="chassis")

# ---- places: decks -------------------------------------------------------------------------------------------------------
X = lambda x, dx: D1(x, "centre") + (DX if dx else 0)
Y = lambda y: D1(y, "centre")
for s, dx, n in (("deck_left", 0, 1), ("deck_right", 220, 2)):
    m = lambda q: dict(manual_ref=f"top {q}")
    dots3 = dict(dots=3, r_mm=9.0, dot_mm=0.8)
    for i, x in enumerate((45, 75, 105)):
        P.put("knob", f"{s}.fx_knob_{i + 1}", (X(x, dx), Y(18.5)), s, f"FX{n} amount {i + 1}", scale=dots3, **m(1))
        P.put("key_blue", f"{s}.fx_on_{i + 1}", (X(x, dx), Y(36.5)), s, f"FX{n} on/off {i + 1}", **m(3))
    P.put(
        "encoder_knob",
        f"{s}.beats",
        (X(135, dx), Y(18.5)),
        s,
        "Beats select, sample volume",
        label="BEATS",
        sublabel="SAMPLE VOL.",
        **m(2),
    )
    P.put("key_blue", f"{s}.loop_in", (X(45, dx), Y(56.5)), s, "Loop in", label="IN", **m(5))
    P.put("key_blue", f"{s}.loop_out", (X(75, dx), Y(56.5)), s, "Loop out", label="OUT", **m(5))
    P.put("key_minus", f"{s}.loop_minus", (X(100, dx), Y(56.5)), s, "Loop size down", **m(4))
    P.put("key_red", f"{s}.loop_auto", (X(120, dx), Y(56.5)), s, "Auto loop / exit", label="AUTO/EXIT", **m(4))
    P.put("key_plus", f"{s}.loop_plus", (X(140, dx), Y(56.5)), s, "Loop size up", **m(4))
    for i, x in enumerate((45, 75, 105, 135)):
        P.put("key_red", f"{s}.hot_cue_{i + 1}", (X(x, dx), Y(76.5)), s, f"Hot cue {i + 1}", label=str(i + 1), **m(7))
    P.put("key_round", f"{s}.sample_mode", (X(135, dx), Y(96.5)), s, "Sample mode", label="SAMPLE MODE", **m(9))
    P.put("led", f"{s}.sample_led", (X(123, dx), Y(96.5)), s, "Sample mode lamp", label="ON", **m(9))
    P.put(
        "key_lock",
        f"{s}.key_lock",
        (D1(17.0 if not dx else 383.0, "centre"), Y(137.5)),
        s,
        "Key lock",
        label="KEY LOCK",
        sublabel="PITCH RANGE",
        **m(10),
    )
    P.put("jog_rim", f"{s}.jog", (X(90, dx), Y(155)), s, "Jog wheel", **m(11))
    P.place("jog_base", f"{s}.jog_base", X(90, dx), Y(155), H - 1.0, parent="cover")
    P.place("jog_plate", f"{s}.jog_plate", X(90, dx), Y(155), H + DZ(14.1, "let into the wheel"), parent=f"{s}.jog")
    px = 17.0 if not dx else 383.0
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (D1(px, "slot centre"), Y(193.99)),
        s,
        "Pitch slider",
        slot=dict(x=D1(px, "slot"), y0=D1(160.0, "slot"), y1=D1(228.0, "slot"), w=D1(3.5, "slot")),
        scale=dict(x0=px - 9.5, x1=px + 9.5, y0=164.03, y1=224.05, ticks=11, major_every=5),
        **m(12),
    )
    P.put("key_sync", f"{s}.sync", (X(45, dx), Y(222.5)), s, "Sync", cap_text="SYNC", sublabel="OFF", **m(13))
    P.put("key_cue", f"{s}.cue", (X(77, dx), Y(222.5)), s, "Cue", cap_text="CUE", **m(14))
    P.put("key_play", f"{s}.play", (X(103, dx), Y(222.5)), s, "Play / pause", **m(15))
    P.put("key_vinyl", f"{s}.vinyl", (X(135, dx), Y(202.5)), s, "Vinyl mode", label=["VINYL", "MODE"], **m(16))
    P.put("key_minus", f"{s}.bend_minus", (X(128.5, dx), Y(222.5)), s, "Pitch bend down", **m(17))
    P.put("key_plus", f"{s}.bend_plus", (X(141.5, dx), Y(222.5)), s, "Pitch bend up", **m(17))
# ---- places: mixer -------------------------------------------------------------------------------------------------------
P.put(
    "pan_knob",
    "mixer.monitor_pan",
    (D1(17.0, "centre"), Y(60.5)),
    "mixer",
    "Headphone mix between cue and master",
    label="PAN",
    scale=dict(dots=9, r_mm=9.0, dot_mm=0.8),
    manual_ref="top 6",
)
P.put(
    "phones_knob",
    "mixer.phones",
    (D1(17.0, "centre"), Y(91.5)),
    "mixer",
    "Headphone level",
    label="PHONES",
    scale=dict(dots=9, r_mm=9.0, dot_mm=0.8),
    manual_ref="top 8",
)
P.put(
    "master_knob",
    "mixer.master",
    (drw(383.0, "QSG", "centre", 0.15), drw(61.5, "QSG", "centre", 0.15)),
    "mixer",
    "Master level",
    label="LEVEL",
    scale=dict(dots=9, r_mm=10.5, dot_mm=0.8),
    manual_ref="top 18",
)
for c, x, lx, fx in ((1, 163, 185, 174.0), (2, 237, 215, 226.0)):
    P.put(
        "level_knob",
        f"mixer.level_{c}",
        (D1(x, "centre"), Y(18.5)),
        "mixer",
        f"Channel {c} level",
        label="LEVEL",
        scale=dict(dots=3, r_mm=9.0, dot_mm=0.8),
        manual_ref="top 20",
    )
    for i, y, t in (("hi", 46.5, "HI"), ("mid", 74.5, "MID"), ("low", 102.5, "LOW")):
        P.put(
            "knob",
            f"mixer.{i}_{c}",
            (D1(x, "centre"), Y(y)),
            "mixer",
            f"{t}, channel {c}",
            label=t,
            scale=dict(dots=3, r_mm=9.0, dot_mm=0.8),
            manual_ref="top 22",
        )
    P.put(
        "key_cue_mon",
        f"mixer.cue_{c}",
        (D1(x, "centre"), Y(124.5)),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_text="CUE",
        manual_ref="top 28",
    )
    P.put(
        "key_load",
        f"mixer.load_{c}",
        (D1(lx, "centre"), Y(41.0)),
        "mixer",
        f'Load to deck {"AB"[c - 1]}',
        label="AB"[c - 1],
        manual_ref="top 21",
    )
    P.put(
        "key_round",
        f'mixer.{("back", "fwd")[c - 1]}',
        (D1(lx, "centre"), Y(77.0)),
        "mixer",
        ("Back", "Forward")[c - 1],
        label=("BACK", "FWD")[c - 1],
        manual_ref="top 24",
    )
    P.put(
        "key_round",
        f"mixer.browse_{c}",
        (D1(lx, "centre"), Y(102.5)),
        "mixer",
        f"Browse {c}",
        label=f"BROWSE {c}",
        manual_ref=f"top {24 + c}",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (D1(fx, "slot centre"), Y(175.5)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=D1(fx, "slot"), y0=D1(149.0, "slot"), y1=D1(202.0, "slot"), w=D1(3.5, "slot")),
        scale=dict(x0=fx - 12.93, x1=fx + 12.9, y0=153.01, y1=198.0, ticks=11, major_every=10),
        manual_ref="top 18",
    )
P.put(
    "encoder_knob",
    "mixer.select",
    (D1(200, "centre"), Y(60.5)),
    "mixer",
    "Select, press to open",
    label="SEL.",
    manual_ref="top 23",
)
P.put("led", "mixer.lock_led", (D1(200, "centre"), Y(109.5)), "mixer", "Shift lock lamp", label="LOCK", manual_ref="top 27")
P.put(
    "key_shift",
    "mixer.shift",
    (D1(200, "centre"), Y(124.5)),
    "mixer",
    "Shift",
    cap_text="SHIFT",
    label="+MONITOR CUE",
    sublabel="DELETE",
    manual_ref="top 27",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (D1(200, "centre"), D1(223.5, "slot centre")),
    "mixer",
    "Crossfader",
    cap=dict(
        w=T["F692"].w,
        d=T["F692"].h,
        h=DZ(14.91, "top above the faceplate"),
        color="#141415",
        finish="satin",
        line=True,
        line_color="#f2f2f0",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=D1(223.5, "slot"), x0=D1(173.5, "slot"), x1=D1(226.5, "slot"), w=D1(3.5, "slot")),
    scale=dict(x0=177.86, x1=222.12, y0=211.8, y1=233.8, ticks=11, major_every=5),
    manual_ref="top 19",
)
# ---- places: rear and front ----------------------------------------------------------------------------------------------
rr = lambda q: dict(face="rear", manual_ref=f"rear {q}")
P.put("kensington", "rear.lock", (DR(360.0, "slot", 0.3), DR(22.2, "slot", 0.3)), "rear", "Kensington security slot", **rr(1))
P.put("usb_b", "rear.usb", (DR(190.0, "cut-out", 0.3), DR(17.1, "cut-out", 0.3)), "rear", "USB", label="USB", **rr(2))
for i, x, q in (("master_r", 168, 3), ("master_l", 154, 3), ("aux_r", 99, 5), ("aux_l", 85, 5)):
    P.put(
        "rca",
        f"rear.{i}",
        (DR(x, "centre"), DR(17.9, "centre")),
        "rear",
        f'{"Master out" if q == 3 else "Aux in"}, {"right" if i[-1] == "r" else "left"}',
        label=i[-1].upper(),
        style="rca_red" if i[-1] == "r" else "rca_white",
        **rr(q),
    )
P.put(
    "trim_knob",
    "rear.aux_monitor",
    (DR(137, "centre"), DR(17.9, "centre")),
    "rear",
    "Aux monitor level",
    label=["MONITOR", "LEVEL"],
    **rr(4),
)
P.put(
    "rear_knob",
    "rear.aux_level",
    (DR(119.0, "centre of its dots"), DR(17.9, "centre")),
    "rear",
    "Aux level",
    label="LEVEL",
    **rr(4),
)
P.put("rear_knob", "rear.mic_level", (DR(63, "centre"), DR(17.9, "centre")), "rear", "Microphone level", label="LEVEL", **rr(6))
P.put("mic_jack", "rear.mic", (DR(42, "centre"), DR(18.15, "centre")), "rear", "Microphone in", label="MIC", **rr(7))
P.put(
    "phones_jack",
    "front.phones",
    (DF(42, "centre", 0.3), DF(12.31, "centre")),
    "front",
    "Headphones",
    face="front",
    label="PHONES",
    manual_ref="front 1",
)

# ---- printing: top -------------------------------------------------------------------------------------------------------
WHITE, INK = "#f0f0ee", "#141415"


def say(t, x0, y0, x1, y1, src="M23", **k):
    P.print(
        "printed_text",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        text=t,
        size_mm=round(y1 - y0, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def box(t, x0, y0, x1, y1, src="M23", full=True, **k):
    P.print(
        "printed_box" if full else "printed_frame",
        [round(x0, 2), y0, round(x1, 2), y1],
        src,
        color=WHITE,
        corner_r=0.55,
        **(dict(text=t, text_color=INK) if full else dict(line_mm=0.35)),
        **k,
    )


def path(pts, src="M23", w=0.35, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_path",
        [round(min(xs), 2), min(ys), round(max(xs), 2), max(ys)],
        src,
        points=[[round(a, 2), b] for a, b in pts],
        line_mm=w,
        color=WHITE,
        **k,
    )


hook = lambda x, y, sx, sy, r=1.8, h=3.0: [
    [x, y + sy * h],
    [x, y + sy * r],
    [x + sx * r * 0.13, y + sy * r * 0.5],
    [x + sx * r * 0.5, y + sy * r * 0.13],
    [x + sx * r, y],
]
LEFT = [
    ("BEATS", 128.63, 28.77, 141.65, 31.03),
    ("LOOP", 85.1, 46.74, 94.92, 48.99),
    ("IN", 43.41, 62.47, 46.57, 64.73),
    ("OUT", 71.42, 62.47, 78.62, 64.73),
    ("AUTO/EXIT", 109.69, 62.45, 130.3, 64.72),
    ("HOT CUE", 71.8, 66.75, 87.75, 69.0),
    ("SAMPLE", 90.52, 66.69, 106.24, 68.95),
    ("1", 44.55, 82.47, 45.45, 84.73),
    ("2", 73.81, 82.48, 76.14, 84.73),
    ("3", 103.8, 82.47, 106.14, 84.73),
    ("4", 133.76, 82.47, 136.19, 84.73),
    ("ON", 120.6, 91.11, 125.56, 93.36),
    ("SAMPLE MODE", 123.48, 103.36, 146.34, 105.62),
    ("VINYL", 140.99, 199.61, 151.75, 201.86),
    ("MODE", 141.1, 203.11, 151.62, 205.36),
    ("PITCH BEND", 123.78, 214.14, 146.44, 216.4),
]
for dx in (0.0, 220.0):
    sr = "QSG" if dx else "M23"
    a = lambda t, x0, y0, x1, y1, **k: say(t, x0 + dx, y0, x1 + dx, y1, sr, **k)
    for q in LEFT:
        a(*q)
    box("SAMPLE VOL.", 123.42 + dx, 32.05, 146.44 + dx, 35.55, sr)
    box("OFF", 40.66 + dx, 228.71, 49.19 + dx, 231.84, sr)
    box("◄◄", 124.15 + dx, 228.71, 132.68 + dx, 231.84, sr)
    box("►►", 137.21 + dx, 228.71, 145.73 + dx, 231.84, sr)
    box("", 89.12 + dx, 66.06, 107.6 + dx, 69.56, sr, False)
    box("", 122.12 + dx, 102.73, 147.59 + dx, 106.23, sr, False)
    path(hook(34 + dx, 47.87, 1, 1) + [[82.11 + dx, 47.87]], sr)
    path(hook(146 + dx, 47.87, -1, 1) + [[97.57 + dx, 47.87]], sr)
    path(hook(34 + dx, 67.91, 1, 1) + [[68.83 + dx, 67.91]], sr)
    path(hook(146 + dx, 67.91, -1, 1) + [[110.75 + dx, 67.91]], sr)
    for x0, x1, y in ((104.33, 109.2, 56.5), (130.85, 135.65, 56.5), (124.15, 130.6, 96.5)):
        P.print("printed_line", [round(x0 + dx, 2), y - 0.17, round(x1 + dx, 2), y + 0.18], sr, color=WHITE, line_mm=0.35)
    say("SYNC", 39.91 + dx, 221.41, 50.02 + dx, 223.66, sr, on=f'{"deck_right" if dx else "deck_left"}.sync', color="#e8b27a")
    say("CUE", 70.61 + dx, 221.24, 83.59 + dx, 223.92, sr, on=f'{"deck_right" if dx else "deck_left"}.cue', color="#d98a8a")
    px, l0, r0 = (17.0, 7.5, 20.11) if not dx else (383.0, 373.49, 386.09)
    for k in range(11):
        y, t = 164.03 + 6.0 * k if k != 5 else 194.0, 0.5 if k == 5 else 0.175
        for x in (l0, r0):
            P.print(
                "printed_line", [x, round(y - t, 2), round(x + 6.4, 2), round(y + t, 2)], sr, color=WHITE, line_mm=round(2 * t, 2)
            )
say("FX1", 20.78, 25.15, 28.43, 27.41)
say("FX2", 371.3, 25.15, 379.4, 27.41, "QSG")
path([[33.85, 9.36], [32.65, 9.36], [31.4, 9.8], [30.85, 11.1], [30.85, 40.4], [31.4, 41.7], [32.65, 42.16], [33.85, 42.16]])
path(
    [[366.0, 9.36], [367.2, 9.36], [368.45, 9.8], [369.0, 11.1], [369.0, 40.4], [368.45, 41.7], [367.2, 42.16], [366.0, 42.16]],
    "QSG",
)
for q in (
    ("MONITOR", 10.7, 46.74, 23.43, 48.99),
    ("CUE", 7.35, 68.45, 13.73, 70.42),
    ("MASTER", 18.15, 68.45, 28.28, 70.42),
    ("PAN", 13.44, 71.91, 20.59, 74.17),
    ("MIN", 7.11, 99.41, 12.66, 101.38),
    ("MAX", 20.3, 99.41, 27.38, 101.38),
    ("PHONES", 10.55, 102.9, 23.07, 105.15),
    ("KEY LOCK", 7.69, 129.39, 26.2, 131.64),
    ("−", 26.92, 161.61, 29.42, 162.18),
    ("0", 27.39, 192.85, 29.3, 195.07),
    ("+", 26.91, 224.99, 29.42, 227.3),
):
    say(*q)
for q in (
    ("MASTER", 376.92, 46.84, 388.95, 49.1),
    ("MIN", 372.87, 70.2, 378.42, 72.18),
    ("MAX", 386.77, 70.2, 393.84, 72.17),
    ("LEVEL", 377.98, 73.57, 388.16, 75.82),
    ("KEY LOCK", 373.75, 129.39, 392.27, 131.65),
    ("−", 370.54, 161.61, 373.07, 162.18),
    ("0", 370.69, 192.85, 372.6, 195.07),
    ("+", 370.57, 224.99, 373.09, 227.31),
):
    say(*q, "QSG")
box("PITCH RANGE", 6.41, 143.16, 27.68, 146.66)
box("PITCH RANGE", 372.36, 143.16, 393.63, 146.66, "QSG")
path(hook(7.0, 47.87, 1, 1) + [[10.0, 47.87]])
path(hook(27.0, 47.87, -1, 1) + [[24.1, 47.87]])
path(hook(373.0, 47.87, 1, 1) + [[376.0, 47.87]], "QSG")
path(hook(393.0, 47.87, -1, 1) + [[390.0, 47.87]], "QSG")
path(hook(7.0, 108.31, 1, -1) + list(reversed(hook(27.0, 108.31, -1, -1))))
path(hook(373.0, 78.53, 1, -1) + list(reversed(hook(393.0, 78.53, -1, -1))), "QSG")
for q in (
    ("LEVEL", 157.13, 28.64, 169.34, 30.9),
    ("HI", 161.29, 56.69, 164.48, 58.94),
    ("MID", 159.74, 84.72, 166.07, 86.97),
    ("LOW", 159.39, 112.72, 166.9, 114.98),
):
    say(*q)
    say(q[0], q[1] + 74, q[2], q[3] + 74, q[4], "QSG")
for q in (
    ("BROWSE", 192.32, 26.81, 207.95, 29.06),
    ("A", 183.6, 31.36, 186.11, 33.61),
    ("LOAD", 195.2, 31.36, 205.27, 33.61),
    ("B", 213.68, 31.36, 216.0, 33.61),
    ("SEL.", 196.23, 70.88, 204.52, 73.15),
    ("BACK", 179.57, 83.14, 189.96, 85.4),
    ("FWD", 211.22, 83.14, 218.89, 85.4),
    ("LOCK", 195.2, 104.36, 205.08, 106.6),
    ("BROWSE 1", 176.31, 108.55, 193.88, 110.8),
    ("BROWSE 2", 206.06, 108.55, 225.28, 110.81),
    ("+MONITOR CUE", 185.96, 116.15, 214.04, 118.41),
    ("DELETE", 192.49, 130.62, 207.67, 132.88),
):
    say(*q)
path(hook(178, 27.98, 1, 1) + [[191.0, 27.98]])
path(hook(222, 27.98, -1, 1) + [[209.0, 27.98]])
path(hook(178, 91.07, 1, -1) + list(reversed(hook(222, 91.07, -1, -1))))
for x0, x1 in ((188.65, 192.35), (207.73, 211.44)):
    P.print("printed_line", [x0, 32.39, x1, 32.74], "M23", color=WHITE, line_mm=0.35)
P.print("printed_line", [199.83, 110.7, 200.18, 115.34], "M23", color=WHITE, line_mm=0.35)
say("CUE", 159.34, 123.41, 166.63, 125.66, on="mixer.cue_1", color="#d98a8a")
say("CUE", 233.34, 123.41, 240.63, 125.66, "QSG", on="mixer.cue_2", color="#d98a8a")
say("SHIFT", 194.43, 123.41, 205.53, 125.66, on="mixer.shift", color=INK)
for dx, o in ((0.0, "deck_left"), (220.0, "deck_right")):
    P.print(
        "printed_icon",
        [round(96.83 + dx, 2), 220.95, round(109.11 + dx, 2), 224.23],
        "QSG" if dx else "M23",
        icon="play / pause",
        on=f"{o}.play",
        color="#9fd8a4",
        outlines=[
            [[round(x + dx, 2), y] for x, y in q]
            for q in (
                [[96.83, 221.21], [101.1, 222.55], [96.83, 223.88]],
                [[103.75, 220.95], [104.1, 220.95], [102.4, 224.23], [102.05, 224.23]],
                [[105.89, 221.21], [107.19, 221.21], [107.19, 223.88], [105.89, 223.88]],
                [[107.81, 221.21], [109.11, 221.21], [109.11, 223.88], [107.81, 223.88]],
            )
        ],
    )


def ring(cx, cy, r, angs, src="M23"):
    P.print(
        "printed_dots",
        [round(cx - r, 2), round(cy - r, 2), round(cx + r, 2), round(cy + r, 2)],
        src,
        points=[[round(cx + r * math.sin(math.radians(t)), 2), round(cy - r * math.cos(math.radians(t)), 2)] for t in angs],
        dot_mm=0.8,
        color=WHITE,
    )


for x, y, s in [(x + d, 18.5, "QSG" if d else "M23") for d in (0, 220) for x in (45, 75, 105)] + [
    (x, y, "M23" if x < 200 else "QSG") for x in (163, 237) for y in (18.5, 46.5, 74.5, 102.5)
]:
    ring(x, y, 9.0, (-150, 0, 150), s)
ring(17, 60.5, 9.0, range(-120, 121, 30))
ring(17, 91.5, 9.0, range(-120, 121, 30))
ring(383, 61.5, 10.5, range(-120, 121, 30), "QSG")
for fx in (174.0, 226.0):
    for k in range(11):
        y, t = (153.01, 157.49, 162.0, 166.51, 171.0, 175.51, 180.02, 184.5, 189.02, 193.53, 198.0)[k], (
            0.385 if k in (0, 10) else 0.19
        )
        for x in (fx - 12.93, fx + 4.48):
            P.print(
                "printed_line",
                [round(x, 2), round(y - t, 2), round(x + 8.42, 2), round(y + t, 2)],
                "M23" if fx < 200 or x < 222 else "QSG",
                color=WHITE,
                line_mm=round(2 * t, 2),
            )
for k in range(11):
    x, t = 177.86 + 4.428 * k if k not in (0, 10) else (177.86, 222.12)[k // 10], 0.39 if k in (0, 5, 10) else 0.17
    for y0, y1 in ((211.79, 220.79), (226.3, 233.8)):
        P.print("printed_line", [round(x - t, 2), y0, round(x + t, 2), y1], "M23", color=WHITE, line_mm=round(2 * t, 2))
P.brand([174.0, 16.3, 226.2, 20.5], "M23", "maker name over the browse section")
P.brand([176.3, 137.0, 222.9, 141.3], "M23", "model name")
P.brand([187.5, 203.0, 212.2, 209.2], "M23", "software partner logo above the crossfader")
# ---- printing: rear ------------------------------------------------------------------------------------------------------
for t, tx0, tx1, x0, x1 in (
    ("MIC", 46.73, 53.95, 23.0, 77.0),
    ("AUX IN", 105.16, 112.72, 77.0, 146.0),
    ("MASTER OUT", 148.88, 173.2, 146.0, 176.0),
    ("USB", 180.71, 199.2, 176.0, 201.0),
):
    P.print("printed_frame", [x0, 5.4, x1, 35.9], "M26r", face="rear", color=WHITE, line_mm=0.45, corner_r=1.5)
    P.print(
        "printed_box",
        [x0 + 0.3, 31.4, x1 - 0.3, 35.9],
        "M26r",
        face="rear",
        text=t,
        text_color=INK,
        color=WHITE,
        corner_r=1.0,
        text_size_mm=2.9,
    )
for t, x0, z0, x1, z1 in (
    ("R", 166.53, 24.94, 169.53, 27.94),
    ("L", 152.59, 24.94, 155.59, 27.94),
    ("R", 97.73, 24.94, 100.73, 27.94),
    ("L", 83.79, 24.94, 86.79, 27.94),
):
    P.print("printed_frame", [x0, z0, x1, z1], "M26r", face="rear", color=WHITE, line_mm=0.25, corner_r=0.5)
    say(t, (x0 + x1) / 2 - 0.7, z0 + 0.42, (x0 + x1) / 2 + 0.7, z1 - 0.37, "M26r", face="rear")
P.print("printed_frame", [23.77, 24.18, 34.17, 30.23], "M26r", face="rear", color=WHITE, line_mm=0.25, corner_r=0.5)
for t, x0, z0, x1, z1 in (
    ("MONITOR", 129.07, 28.0, 144.64, 30.51),
    ("LEVEL", 131.49, 24.5, 142.13, 27.01),
    ("LEVEL", 113.6, 27.41, 124.23, 29.92),
    ("LEVEL", 57.61, 27.41, 68.25, 29.92),
    ("TIP:HOT", 26.69, 28.45, 33.57, 29.63),
    ("RING:COLD", 24.84, 26.57, 33.57, 27.76),
    ("SLEEVE:GND", 24.42, 24.7, 33.59, 25.88),
    ("−∞", 65.66, 10.27, 70.4, 11.84),
    ("MAX", 54.54, 10.21, 60.6, 11.9),
    ("−∞", 121.62, 10.27, 126.3, 11.84),
    ("10", 113.3, 10.21, 115.95, 11.9),
    ("−∞", 138.42, 11.86, 143.1, 13.44),
    ("0", 133.3, 11.8, 135.1, 13.5),
):
    say(t, x0, z0, x1, z1, "M26r", face="rear")


def rdots(pts):
    P.print(
        "printed_dots",
        [min(p[0] for p in pts) - 0.4, min(p[1] for p in pts) - 0.4, max(p[0] for p in pts) + 0.4, max(p[1] for p in pts) + 0.4],
        "M26r",
        face="rear",
        points=[list(p) for p in pts],
        dot_mm=0.8,
        color=WHITE,
    )


for c in (63.0, 119.0):
    rdots(
        [
            (c - 7.5, 17.91),
            (c - 6.5, 14.16),
            (c - 6.5, 21.66),
            (c - 3.75, 24.4),
            (c, 25.4),
            (c + 3.75, 24.4),
            (c + 6.5, 21.66),
            (c + 6.5, 14.16),
            (c + 7.5, 17.91),
        ]
    )
rdots(
    [
        (131.5, 17.9),
        (132.24, 15.15),
        (132.24, 20.65),
        (134.25, 22.66),
        (137.0, 23.4),
        (139.75, 22.66),
        (141.76, 20.65),
        (141.76, 15.15),
        (142.5, 17.9),
    ]
)
P.print("printed_icon", [357.8, 8.6, 362.2, 14.8], "M26r", face="rear", icon="padlock (draw a plain one)", color=WHITE)
P.print("printed_icon", [189.6, 32.1, 196.5, 35.3], "M26r", face="rear", icon="USB sign, dark on the white bar", color=INK)
P.brand([206.5, 17.0, 347.5, 28.5], "M26r", "maker name, large", face="rear")
# ---- printing: front and underside ---------------------------------------------------------------------------------------
say("PHONES", 34.2, 25.4, 49.8, 27.9, "M26f", face="front", color="#e6e6e6")
P.brand([150.5, 31.8, 249.8, 40.2], "M26f", "maker name, white on silver", face="front")

# ---- pieces on their own -------------------------------------------------------------------------------------------------
BC, SHOP = (
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
    "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-mc2000-spare-parts-mc2000/",
)
P.spare(
    "fader_cap",
    "941674004630P",
    BC + "381046/112251/yhst-15436568105612_2267_947613__33163.1544686781.jpg",
    SHOP,
    "the slide pot under the channel fader cap: lever and slot",
)
P.spare(
    "fader_cap",
    "941674005060P",
    BC + "381047/112252/yhst-15436568105612_2267_534404__21906.1544686781.jpg",
    SHOP,
    "the slide pot under the crossfader cap",
)
P.spare(
    "knob",
    "941671004550P",
    BC + "381023/112232/rotary-vr-dnsc6000-7__30035.1544686773.jpg",
    SHOP,
    "rotary pot under the FX knobs: shaft",
)
P.spare(
    "level_knob",
    "941671100470P",
    BC + "381036/112243/vr-20k-a-rd901f20125fa20k00dj8-l-12-5-denon-mc2000-6__72198.1544686777.jpg",
    SHOP,
    "rotary pot 20 k, shaft 12.5 mm long",
)
P.spare(
    "master_knob",
    "941671100460P",
    BC + "381035/112242/vr-20ka-2-rd902f20125fa20k0cdj8-l-12-5-denon-mc2000-6__49782.1544686777.jpg",
    SHOP,
    "double rotary pot 20 k, shaft 12.5 mm long (which knob it belongs to is not said)",
)
P.spare(
    "phones_knob",
    "941671100450P",
    BC + "381034/112241/vr-20ka-2-rd902f2016mwa20k0cdj8-l-16-denon-mc2000-2__47215.1544686777.jpg",
    SHOP,
    "double rotary pot 20 k, shaft 16 mm long (which knob it belongs to is not said)",
)
P.spare(
    "key_cue",
    "941411102000P",
    BC + "380861/112175/button-for-dj-controller-denon-mc2000-45__07935.1544686742.jpg",
    SHOP,
    "button for the MC2000",
)
P.spare(
    "rca",
    "941643102290P",
    BC + "380983/112218/2p-rca-jack-rj-1078b-10-0320a-denon-mc2000-2__40167.1544686765.jpg",
    SHOP,
    "double RCA jack RJ-1078B",
)
P.gaps = [
    "The maker prints no size and no weight; 400 x 240 x 50 mm and 2.7 kg come from a product record. The manual drawings fit these numbers to 0.1 mm.",
    "No service manual could be opened (the archives ask for a login or refuse), so sheet thickness, screw lengths and the inside are not known.",
    "The underside is read off one hand-held photo of a used unit (+-1 mm); the depth of its pressed dishes and bars is an estimate.",
    "The Serato and Digital DJ Tips pictures show an early print (AUTO, +CUE, SAMPLE MODE without a frame). The manual, the Bonedo review unit and the used unit show AUTO/EXIT, +MONITOR CUE and framed SAMPLE MODE; the packet follows these.",
    "Side outline of the pitch cap: no drawing shows it, only photos.",
    "Colour of the two small lamps (SAMPLE MODE, LOCK): no photo shows them lit.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller: black steel top in a broad silver frame, small black jogs with a silver ring, keys with a light grey edge.",
    start_from="The DDJ-SB3 build for the way keys, slots and scales are made; everything else is new.",
    new_shapes=[
        "Silver frame 28 mm high with a black chassis below it whose ends lean in.",
        "Jog wheel with a sloping side, 16 round dimples and eight flame-shaped creases.",
        "Fluted knobs in three sizes with a raised white rib; LEVEL knobs grey with a white cap.",
        "Keys of light grey translucent plastic with a dark printed top.",
        "Pitch cap with a flared foot, wedge-shaped fader caps.",
    ],
)
P.play = [
    "FX 1 to 3 knobs: amount of each effect; the blue keys below switch them.",
    "BEATS: turn for effect beats, press to tap; with SHIFT it sets the sample volume.",
    "LOOP: IN and OUT set a loop, AUTO/EXIT with minus and plus sets its length.",
    "HOT CUE 1 to 4: set and play cue points; SAMPLE MODE turns them into sample keys.",
    "Jog: scratch with VINYL MODE on, otherwise bend the pitch.",
    "PITCH slider, KEY LOCK, PITCH BEND minus and plus, SYNC, CUE, PLAY/PAUSE.",
    "Mixer: LEVEL, HI, MID, LOW, headphone CUE, channel faders, crossfader, MASTER LEVEL, MONITOR PAN and PHONES level.",
    "Browse: LOAD A and B, SEL encoder, BACK, FWD, BROWSE 1 and 2; SHIFT for second uses.",
]
for k, n in (("FLAT", "flat"),):
    if os.path.exists(f"{RAW}/work/{n}.json"):
        P.flat_file(k, f"work/{n}.json", "layout laid over the straight-on picture")
for k, n in (("ANGLE", "angle"), ("HIGH", "high"), ("HERO", "hero"), ("B3Q", "b3q"), ("BFRONT", "bfront"), ("BREAR", "brear")):
    if os.path.exists(f"{RAW}/work/cam-{n}.json"):
        P.camera_file(k, f"work/cam-{n}.json")
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
