"""DN-MC6000MK2 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-mc6000mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, DS, SV = "manual/MC6000MK2_ENGLISH.pdf", "manual/download_131748_1.pdf", "service/DNMC6000.pdf"
P.source("DIM", M, page=36, title="Owner's manual p.36: DIMENSIONS drawing, top and front view with mm", tag="drw", tol=0.15)
P.source("REAR_D", M, page=30, title="Owner's manual p.30: front and rear panel drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=32, title="Owner's manual p.32: specifications")
P.source("CONN", M, page=10, title="Owner's manual p.10: connections")
P.source("CTRL", M, page=26, title="Owner's manual p.26 to 30: names and functions")
P.source("SHEET", DS, page=2, title="Maker data sheet p.2: the same dimension drawing and specifications", tag="drw", tol=0.3)
P.source(
    "EXPL",
    SV,
    page=1,
    title="DN-MC6000 (predecessor) exploded view: how the case, side covers, feet and key mats go together",
    tag="drw",
    tol=5,
)
P.source("PARTS", SV, page=2, title="DN-MC6000 (predecessor) parts list with numbers and screw sizes", tag="drw", tol=1)
P.source("FLAT", "sera_denon-mc6000-mk2-top-down-flat-xl.jpg", title="Serato hardware page, straight from above, 1800 px")
P.source("FRONT", "sera_denon-mc6000-mk2-front-xl.jpg", title="Serato hardware page, front straight on, 1800 px")
P.source("REAR", "sera_denon-mc6000-mk2-reverse-xl.jpg", title="Serato hardware page, rear straight on, 1800 px")
P.source(
    "ANGLE",
    "sera_denon-mc6000-mk2-top-down-angle-xl.jpg",
    title="Serato hardware page, three-quarter view with the left end, 1800 px",
)
P.source("KTOP", "korn_239517.jpg", title="Maker render from above, 1500 px")
P.source("KANGLE", "korn_239517_1.jpg", title="Maker render, three-quarter view, 1500 px")
P.source("KREAR", "korn_239517_3.jpg", title="Maker picture, rear straight on, 1500 px")
P.source("KEQ", "korn_239517_4.jpg", title="Maker close-up: EQ knobs, deck keys, jog")
P.source("KBROWSE", "korn_239517_5.jpg", title="Maker close-up: browse, filter, selectors, screws")
P.source("KEND", "korn_239517_6.jpg", title="Maker close-up: right end and right deck")
P.source("WALL", "inmusicbrands_MC6000MK2_WP_RetinaD.jpg", title="Maker wallpaper, high front view, 2880 px")
P.source("AFTOP", "mc6000mk2-5775277.jpg", title="Used unit, whole top, 2560 px")
P.source("AFR", "mc6000mk2-5775280.jpg", title="Used unit, right end close up, 2560 px")
P.source("AFL", "mc6000mk2-5775281.jpg", title="Used unit, left end close up, 2560 px")
P.source("DJF", "djworx_denon-mc6000mk2_1.jpg", title="Review photo: front wall with X FADER and channel switches")
P.source("DJM", "djworx_denon-mc6000mk2_12.jpg", title="Review photo: browse encoder, LOAD, BACK, FWD keys, EQ knobs")
P.source("DJK", "djworx_denon-mc6000mk2_13.jpg", title="Review photo: left deck keys lit")
P.source("DJX", "djworx_denon-mc6000mk2_16.jpg", title="Review photo: X-F LINK, meter switch, meters")
P.source("DJC", "djworx_denon-mc6000mk2_17.jpg", title="Review photo: front left corner, jack, LEVEL and PAN knobs, lit keys")
P.source("DJN", "djworx_denon-mc6000mk2_19.jpg", title="Review photo: PANEL, VIEW, AREA, LIST and X-F LINK")
P.source("DJR2", "djworx_denon-mc6000mk2_2.jpg", title="Review photo: rear wall, MIC and LINE half")
P.source("DJR3", "djworx_denon-mc6000mk2_3.jpg", title="Review photo: rear wall, power and USB half")
P.source("DJJ", "djworx_denon-mc6000mk2_23.jpg", title="Review photo: jog edge and transport keys")
P.source("DJP", "djworx_denon-mc6000mk2_21.jpg", title="Review photo: front right corner, pitch bend keys")
P.source("DJ28", "djworx_denon-mc6000mk2_28.jpg", title="Review photo: front wall, MIC2 EQ knobs, crossfader cap from the front")
P.source("DJ29", "djworx_denon-mc6000mk2_29.jpg", title="Review photo: front wall, headphone jack, LEVEL, PAN, screws")
P.source("DJ6", "djworx_denon-mc6000mk2_6.jpg", title="Review photo: whole unit from the front left, 2048 px")
P.source(
    "SCOVER",
    "bigcommerce_941404005120P__34818.1647960592.jpg",
    title="DN-MC6000 spare part 941404005120P: side cover on its own",
    tag="photo",
    tol=0.6,
)
P.source(
    "KNOBSP",
    "bigcommerce_knob-miclevel-phones-filter-denon-part-2__09506.1544686751.jpg",
    title="DN-MC6000 spare part: grey MIC LEVEL knob",
)
P.source(
    "EQSP",
    "bigcommerce_knob-eq-mid-low-etc-denon-part-2__48787.1544686701.jpg",
    title="DN-MC6000 spare part: front EQ knob with its wide skirt",
)
P.source(
    "CAPSP",
    "bigcommerce_fader-knob-for-pcdj-controller-denon-mc6000mk2-6__53348.1544686754.jpg",
    title="Spare part: fader cap of the MC6000MK2",
)
P.source(
    "KEYSP",
    "bigcommerce_button-play-cue-for-pcdj-controller-denon-mc6000mk2-3__73587.1544686747.jpg",
    title="Spare part: SYNC, CUE, PLAY, pitch bend, VINYL keys as one rubber piece",
)
P.source(
    "CUESP",
    "bigcommerce_button-cue2-for-pcdj-controller-denon-mc6000mk2-3__19047.1544686748.jpg",
    title="Spare part: two channel CUE keys",
)
P.source("IOSP", "bigcommerce_941639101270P__58212.1567176119.jpg", title="Spare part: board with all rear sockets")
P.source("FPSP", "bigcommerce_941639101280P__01142.1648742877.jpg", title="Spare part: front board with jack, pots, switches")
T, F, R = P.drawing("work/top.json", "DIM"), P.drawing("work/front.json", "DIM"), P.drawing("work/rear.json", "REAR_D")
d = lambda v, how, src="DIM", tol=0.15: drw(v, src, how, tol)
BLACK, KEYW, LEG = "#141415", "#c9c8c3", "#dcdcda"
RED, ORG, GRN = "#ff2432", "#ff8a14", "#8be81e"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(460.0, "DIM"), pub(255.0, "DIM")
H, FOOT = d(50.0, "top face, F2595: 2.0 feet + 48.0 case, both printed on the drawing", tol=0.1), pub(2.0, "DIM")
P.identity = dict(
    brand="Denon DJ",
    model="DN-MC6000MK2 (MC6000MK2)",
    maker="D&M Professional (inMusic since 2014)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=tp(2013, "DJ6", "year of the review of the new unit"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller and mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(3.0, "plan of the side cover, outer corners", tol=0.4),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(71.5, "DIM", "2.0 feet + 48.0 case + 21.5 knobs"),
        depth_with_sockets_and_knobs_mm=pub(283.7, "DIM", "11.0 behind and 17.7 in front of the case"),
        weight_kg=pub(4.3, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=F["F0"].z1,
        steel_case_x=[10.0, 450.0],
        side_cover_thickness=d(10.0, "joint lines F3757 and F3764"),
        middle_of_the_bottom_lower_by=d(0.5, "F0: z 1.5 between x 63 and 397, 2.0 outside"),
    ),
    feet=dict(
        count=4,
        dia_mm=15,
        centres_mm=[[32.5, 23], [427.5, 23], [32.5, 232], [427.5, 232]],
        note="x from the front and rear drawing (25 to 40 and 420 to 435 in both), y from the exploded view of the predecessor (+-5)",
    ),
    engine=dict(
        body_color="#151516",
        face_color="#171718",
        top_color="#1a1a1b",
        legend_color=LEG,
        legend_dim_color="#a9a9a9",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[10, 160.7], finish="satin black paint"),
        dict(
            id="mixer",
            x=[160.7, 299.3],
            finish="gloss black print on the same sheet, y 3.4 to 251.7, corners 1.5",
            color="#0c0c0d",
        ),
        dict(id="deck_right", x=[299.3, 450], finish="satin black paint"),
    ],
    seams=[dict(x=10.0), dict(x=450.0)],
)
P.materials = [
    dict(
        part="top plate and case",
        material="steel sheet",
        finish="satin black paint, very fine grain; mixer field gloss black",
        color="#1a1a1b",
        src="AFL",
    ),
    dict(part="side covers", material="cast metal (est)", finish="satin black paint", color="#1b1b1c", src="AFR"),
    dict(part="keys", material="translucent rubber", finish="white, black printed top", color=KEYW, src="AFR"),
]
P.specs = dict(
    power="DC 12 V 3 A adapter, 24 W",
    audio="USB 16 bit / 44.1 kHz, 2 stereo in and 2 stereo out (manual p.32)",
    weight_kg=4.3,
    channel_fader_mm=45,
    crossfader_mm=45,
    jog="touch disc, 105 mm class",
    meters="7 LEDs per side",
    software="Serato DJ Intro / Serato DJ",
)
P.io = [
    dict(panel="rear", what="LINE 1 to 4 in, RCA pairs (3 and 4 PHONO/LINE)", count=4),
    dict(panel="rear", what="MIC 1, XLR/6.35 mm combo", count=1),
    dict(panel="rear", what="MIC 2, 6.35 mm jack", count=1),
    dict(panel="rear", what="MASTER OUT, XLR pair", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="BOOTH, 6.35 mm jack pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="SIGNAL GND post", count=1),
    dict(panel="front", what="PHONES, 6.35 mm jack", count=1),
]
P.check("overall height: front drawing against the printed sizes", F["F0"].z1, 71.5, "DIM", 0.3)
P.check(
    "case depth: rear and front line of the top drawing against the printed size",
    T["F9119"].y1 - T["F8593"].y1 if T["F9119"].y1 > T["F8593"].y1 else T["F8593"].y1 - T["F9119"].y1,
    255.0,
    "DIM",
    0.5,
)
P.check(
    "front knobs stand out: front end of the LEVEL knob in the top drawing against the printed size",
    T["F590"].y1 - 255.0,
    17.7,
    "DIM",
    0.6,
)
P.check(
    "case width: outer visible edges in the Serato picture, laid flat on 257 printed dots of the top (its rounded edges fade, so it reads small)",
    457.35,
    460.0,
    "FLAT",
    0.8,
)
P.check(
    "rear drawing: overall height against the printed size (this drawing is a schematic one, the front drawing is used for heights)",
    R["F7"].z1,
    71.5,
    "DIM",
    0.8,
)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
TT = est(1.2, "usual steel sheet of such a case", 0.3)
SX = 10.0
P.part(
    "steel_case",
    "Steel case: tray with front and rear wall",
    "chassis",
    dict(w=d(440.0, "between the joint lines"), d=D, h=H - TT - 1.5),
    dims=dict(
        sheet=est(1.2, "usual steel sheet", 0.3),
        pocket_w=est(434, "open inside, under the top plate", 4),
        pocket_d=est(249, "open inside, under the top plate", 4),
        pocket_depth=est(14, "dark inside of the openings", 5),
        edge_r=photo(1.2, "DJ29", "folded front edge under the top plate", 0.5),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation; x from the left edge of the steel case, heights from the desk",
        pts=[[0, 2.0], [53, 2.0], [53.4, 1.5], [386.6, 1.5], [387, 2.0], [440, 2.0], [440, 48.8], [0, 48.8]],
        c="drw",
        src="DIM",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="steel sheet",
    colour="#171718",
    finish="satin black paint, fine grain",
    detail=[
        "The bottom is pressed 0.5 mm lower between x 63 and 397; in it three strips 16.5 mm wide stay at the upper level, their middles at x 92.5, 230 and 367.5 (front and rear drawing; how deep they run is not visible).",
        "All sockets, switches and front knobs come through holes of this tray.",
        "On the predecessor the tray has pressed ribs and six groups of vent slots in the bottom; no picture from below of the MK2 was found.",
    ],
    refs=[
        ("DIM", "front elevation"),
        ("DJ29", "front wall and its edge"),
        ("DJR3", "rear wall"),
        ("EXPL", "tray of the predecessor, piece 4"),
    ],
    build=[
        "Tray from folded sheet, open at the top.",
        "Punch the holes of the front and rear wall from assembly.json.",
        "Close it with the top plate.",
    ],
    unknown=["ribs, vent slots and screws in the bottom of the MK2", "sheet thickness"],
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=d(440.0, "joint lines F3757 to F3764"), d=D, h=TT),
    dims=dict(
        mixer_field_x0=photo(160.7, "FLAT", "edge of the gloss field", 0.3),
        mixer_field_x1=photo(299.3, "FLAT", "edge of the gloss field", 0.3),
        mixer_field_y0=photo(3.4, "FLAT", "edge of the gloss field", 0.3),
        mixer_field_y1=photo(251.7, "FLAT", "edge of the gloss field", 0.3),
        mixer_field_r=photo(1.5, "FLAT", "corner of the gloss field", 0.4),
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1a1a1b decks, #0c0c0d mixer",
    finish="satin black paint; the mixer field is gloss black",
    detail=[
        "One sheet over the whole steel case, held by 20 countersunk screws.",
        "White screen print.",
        "The CH ASSIGN fields (71.4 x 11.4 mm) and the ovals round the DECK keys are gloss black and lie a little lower than the paint.",
    ],
    refs=[
        ("DIM", "openings and print"),
        ("FLAT", "gloss and satin fields"),
        ("AFL", "left edge, joint to the side cover, screws"),
        ("EXPL", "piece 31"),
    ],
    build=[
        "Flat sheet, front and rear edge rounded 1 mm.",
        "Cut one opening for every control from assembly.json.",
        "Gloss field over the mixer.",
    ],
    unknown=["true thickness"],
)
SL = [(c, q) for c in (25.6, 50.2, 74.8) for q in (1, -1)]
rr = [[0, 0], [0.25, 7.1], [0.47, 8.0], [1.1, 9.0], [2.0, 9.7], [3.25, 10.0]]
HO = [(a, b) for a in (-116.3, 116.3) for b in (-15.5, 15.5)]
sl = [dict(box=[13.7, 36.0, 8], r=3.0, at=[q * (127.5 - c), 0, 3.0], cut=True) for c, q in SL]
P.part(
    "side_cover",
    "Side cover with six slots",
    "panel",
    dict(w=D, d=d(48.0, "F0 at both ends"), h=d(10.0, "joint line to the end")),
    dims=dict(
        slot_w=photo(13.7, "SCOVER", "mean of 6", 0.5),
        slot_h=photo(36.0, "SCOVER", "mean of 6", 0.7),
        slot_r=photo(3.0, "SCOVER", "corners", 0.7),
        slot_depth=photo(7.0, "SCOVER", "shift of the slot floor against its rim", 1.2),
        slot_centres_from_each_end=[photo(v, "SCOVER", "mean of both ends", 0.5) for v in (25.6, 50.2, 74.8)],
        hole_dia=photo(8.5, "SCOVER", "corner holes", 0.6),
        hole_from_end=photo(11.2, "SCOVER", "both ends", 0.4),
        hole_pitch_up=photo(31.0, "SCOVER", "upper to lower hole", 0.6),
        slot_screw_from_end=photo(74.8, "AFR", "in the innermost slot", 0.8),
        edge_r=d(3.0, "F0, upper outer edge", tol=0.4),
        top_falls=d(0.25, "z 50.0 at the joint, 49.75 where the rounding starts", tol=0.1),
    ),
    profile=dict(
        what="slab with rounded outer edges, slots and holes; heights from the joint outward",
        c="photo",
        src="SCOVER",
        tol=0.6,
        solids=[dict(inset=rr, w=255.0, d=48.0, r=0.6)] + sl + [dict(cyl=[8.5, 8], at=[a, b, 4.0], cut=True) for a, b in HO],
    ),
    look=dict(type="plate"),
    material="cast metal (est)",
    colour="#1b1b1c",
    finish="satin black paint, fine grain",
    detail=[
        "Three slots toward the front, three toward the rear, maker lettering between them.",
        "Four deep round holes in the corners; the screws sit at their bottom.",
        "A countersunk screw in the floor of the innermost slot of each group.",
        "The part on its own (SCOVER) is the predecessor's in silver; the photos AFR and AFL show the same piece in black on the MK2.",
    ],
    refs=[
        ("DIM", "thickness and upper edge"),
        ("AFR", "right end of an MK2"),
        ("AFL", "left end of an MK2"),
        ("SCOVER", "the piece on its own (predecessor)"),
        ("KEND", "right end close up"),
        ("EXPL", "piece 27"),
    ],
    build=[
        "Slab 255 x 48 x 10 mm.",
        "Round the outer edges 3 mm.",
        "Cut six slots and four holes.",
        "Leave the lettering blank.",
    ],
    unknown=["whether the slots go right through (the floor is seen in the photos)"],
)
P.part(
    "foot",
    "Rubber foot, round",
    "foot",
    dict(dia=d(15.0, "F0, x 25 to 40"), h=FOOT),
    dims=dict(total_thickness=d(3.0, "parts list 55: 15 mm x 3t", "PARTS", 0.3)),
    look=dict(type="foot"),
    material="foam rubber (PORON, parts list of the predecessor)",
    colour="#101010",
    finish="matt",
    refs=[("DIM", "width and height"), ("EXPL", "piece 55, four of them"), ("PARTS", "FOOT PORON black, 15 mm x 3t")],
    build=["Flat disc; 1 mm of it is let into the bottom."],
    unknown=["true y of the feet"],
)


def head(dia, h, cw, dome=0.0):  # screw head with a cross recess
    r = dia / 2
    return dict(
        what="head with a cross recess",
        c="photo",
        src="AFL",
        tol=0.4,
        solids=[
            dict(rz=[[0, -0.6], [r, -0.6], [r, max(0.05, h - dome)], [r * 0.6, h], [0, h]]),
            *[dict(box=[a, b, 1], at=[0, 0, h - 0.5], cut=True) for a, b in ((cw, 0.7), (0.7, cw))],
            dict(cyl=[cw * 0.45, 1], at=[0, 0, h - 0.5], cut=True),
        ],
    )


P.part(
    "top_screw",
    "Countersunk screw of the top plate",
    "screw",
    dict(dia=photo(6.0, "FLAT", "mean of 20 heads", 0.3), h=est(0.3, "nearly level with the plate", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.0, "AFL", "cross recess", 0.4)),
    profile=head(6.0, 0.3, 3.0, 0.15),
    material="steel",
    colour="#202022",
    finish="black",
    refs=[("FLAT", "20 heads"), ("AFL", "heads close up"), ("EXPL", "piece 61")],
    build=["Flat countersunk head with a cross recess."],
    unknown=["thread length on the MK2 (predecessor: 8 mm)"],
)
P.part(
    "wall_screw",
    "Screw of the front and rear wall",
    "screw",
    dict(
        dia=photo(5.6, "REAR", "mean of 25 heads", 0.3), h=d(1.2, "stand 0.5 to 1.4 mm out of the wall in the top view", tol=0.4)
    ),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.8, "DJR3", "cross recess", 0.4)),
    profile=head(5.6, 1.2, 2.8, 0.5),
    material="steel",
    colour="#1c1c1e",
    finish="black, slightly glossy",
    refs=[
        ("REAR", "heads on the rear wall"),
        ("DJR3", "heads close up"),
        ("DJ28", "heads on the front wall"),
        ("EXPL", "pieces 17, 61, 68 and 71"),
    ],
    build=["Low pan head with a cross recess."],
    unknown=["thread lengths"],
)
P.part(
    "cover_screw",
    "Screw of the side cover",
    "screw",
    dict(dia=photo(6.0, "SCOVER", "counterbore 8 mm, screw a little smaller", 1.0), h=est(1.5, "countersunk M3", 0.5)),
    look=dict(type="screw"),
    dims=dict(length=d(8.0, "parts list 70: 3 x 8", "PARTS", 0.3), thread_dia=d(3.0, "parts list 70: 3 x 8", "PARTS", 0.1)),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[("AFR", "screw in the slot"), ("EXPL", "piece 70, six on each side")],
    build=["Head deep in its hole."],
    unknown=["how deep the corner screws sit"],
)


# ---- knobs -----------------------------------------------------------------------------------------------------------------
def flutes(n, r, w, z0, z1, first=0, skip=True):
    return [
        dict(cyl=[w, z1 - z0], at=[r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)), z0], cut=True)
        for a in [first + i * 360 / n for i in range(n)]
        if not (skip and a % 360 == 0)
    ]


def pointer(w, r0, r1, z0, z1, top, colour="#efefed"):
    return (
        [
            dict(box=[w, r1 - r0, z1 - z0], at=[0, -(r0 + r1) / 2, z0], r=0.2, colour=colour),
            dict(box=[w, r0 + 0.1 - top, 0.5], at=[0, -(r0 + top) / 2, z1 - 0.5], r=0.2, colour=colour),
        ]
        if top < r0
        else [dict(box=[w, r1 - r0, z1 - z0], at=[0, -(r0 + r1) / 2, z0], r=0.2, colour=colour)]
    )


def knob(id, name, rz, n, fw, fr, ptr, colour, refs, dims, kind="knob", style="knob_pointer fluted", extra=(), **kw):
    prof = [[0, 0]] + rz if rz[0][0] else rz
    P.part(
        id,
        name,
        kind,
        dict(
            dia=d(2 * rz[1][0], "widest circle in plan"),
            h=d(max([rz[-1][1]] + [p[4] for p in ptr]), "top of the side outline", tol=0.2),
        ),
        look=dict(type=kind, style=style, cap_color=kw.pop("cap", colour), body_color=colour, ribs=n),
        dims=dims,
        profile=dict(
            kind="revolve",
            rz=prof,
            base=kw.pop("base", "top face; the plate gap below the skirt is closed"),
            c="drw",
            src="DIM",
            tol=0.2,
            solids=[dict(rz=prof)]
            + (flutes(n, fr, fw, *kw.pop("fz")) if n else [])
            + [q for a in ptr for q in pointer(*a)]
            + list(extra),
        ),
        material=kw.pop("material", "soft-touch plastic (est)"),
        colour=colour,
        finish=kw.pop("finish", "matt"),
        refs=refs,
        **kw,
    )


rot = lambda a=300: dict(kind="rotate", axis="z", range_deg=d(a, "first and last printed dot", tol=4))
SK = [[6.8, 0], [6.8, 1.09], [6.75, 1.09], [6.75, 2.59], [5.5, 2.59], [5.27, 19.2], [4.86, 20.2], [3.5, 20.9], [0, 21.1]]
KD = dict(
    skirt_dia=d(13.6, "F7479"),
    body_dia_bottom=d(11.0, "F7470"),
    body_dia_top=d(10.54, "F7417"),
    skirt_h=d(2.59, "step of the side outline"),
    flute_count=d(11, "every 30 degrees, none under the pointer", tol=0),
    flute_w=d(1.0, "F7458"),
    flute_depth=d(0.4, "F7458"),
    pointer_w=d(1.0, "F7428 to F7429"),
    pointer_rises_above_cap=d(0.4, "21.5 against 21.1"),
    pointer_inner_r=d(1.8, "F6202"),
)
Kd = dict(
    detail=[
        "11 shallow flutes at 30 degree steps; the pointer stands where the twelfth would be.",
        "White pointer rib from near the middle of the top over the edge down to the skirt.",
    ],
    build=["Revolve the profile.", "Cut the flutes.", "Add the pointer rib."],
    unknown=["shaft bore"],
    motion=rot(),
    mount="push fit on a D shaft (spare pots and encoders show it)",
)
knob(
    "knob",
    "Rotary knob, black (FX, EQ)",
    SK,
    12,
    1.1,
    5.72,
    [(1.0, 4.9, 6.0, 2.6, 21.5, 1.8)],
    "#1b1b1d",
    [
        ("DIM", "side outline and plan"),
        ("KEQ", "EQ knobs close up"),
        ("DJM", "EQ knobs, real photo"),
        ("KNOBSP", "the same shape in grey as a spare"),
    ],
    KD,
    fz=(2.59, 20.2),
    **Kd,
)
knob(
    "knob_grey",
    "Rotary knob, grey (MIC and BOOTH level)",
    SK,
    12,
    1.1,
    5.72,
    [(1.0, 4.9, 6.0, 2.6, 21.5, 1.8)],
    "#55565a",
    [
        ("DIM", "side outline and plan"),
        ("AFR", "BOOTH knob close up"),
        ("AFL", "MIC knobs close up"),
        ("KNOBSP", "the spare part"),
    ],
    KD,
    fz=(2.59, 20.2),
    **Kd,
)
MK = [
    [8.3, 0],
    [8.3, 1.09],
    [8.25, 1.09],
    [8.25, 2.59],
    [7.0, 2.59],
    [6.75, 13.1],
    [5.75, 19.5],
    [5.2, 20.5],
    [3.5, 21.0],
    [0, 21.1],
]
knob(
    "knob_master",
    "MASTER LEVEL knob",
    MK,
    12,
    1.7,
    7.05,
    [(1.2, 5.2, 7.8, 2.6, 21.5, 2.2)],
    "#19191b",
    [("DIM", "side outline and plan, F6177"), ("AFR", "knob close up"), ("DJR3", "knob from behind")],
    dict(
        skirt_dia=d(16.6, "F6177"),
        body_dia_bottom=d(14.0, "F6139"),
        body_dia_top=d(11.4, "F6085"),
        skirt_h=d(2.59, "step of the side outline"),
        flute_count=d(11, "every 30 degrees, none under the pointer", tol=0),
        flute_w=d(1.4, "F6144"),
        flute_depth=d(0.6, "F6144"),
        pointer_w=d(1.2, "F6115 to F6116"),
    ),
    fz=(2.59, 20.0),
    **Kd,
)
FK = [[7.0, 0], [7.0, 1.09], [6.95, 3.09], [5.9, 3.09], [5.47, 4.3], [5.05, 17.6], [4.7, 18.75], [4.0, 19.5], [0, 19.58]]
knob(
    "knob_filter",
    "FILTER knob",
    FK,
    12,
    1.2,
    5.65,
    [(1.0, 4.4, 5.95, 3.1, 20.1, 0.4)],
    "#1b1b1d",
    [("DIM", "side outline and plan, F7616"), ("KBROWSE", "both knobs close up"), ("DJM", "knobs behind the browse knob")],
    dict(
        skirt_dia=d(14.0, "F7616"),
        body_dia_bottom=d(10.94, "F7607"),
        body_dia_top=d(10.1, "F7494"),
        skirt_h=d(3.09, "step of the side outline"),
        flute_count=d(11, "every 30 degrees, none under the pointer", tol=0),
        flute_w=d(1.15, "F7494 to F7496"),
        flute_depth=d(0.42, "F7494"),
        pointer_w=d(1.0, "F7618"),
    ),
    fz=(4.3, 18.7),
    **Kd,
)
LK = [[7.0, 0], [7.0, 1.2], [6.95, 4.1], [5.9, 4.1], [5.47, 5.0], [4.8, 16.6], [4.4, 17.2], [3.5, 17.5], [0, 17.5]]
knob(
    "knob_level",
    "Channel LEVEL knob, black with a white cap",
    LK,
    12,
    1.2,
    5.65,
    [(1.0, 4.4, 5.9, 4.1, 17.7, 0.4)],
    "#1b1b1d",
    [
        ("DIM", "plan F3724 on the top; side outline of the same knob on the front wall"),
        ("AFL", "channel knobs close up"),
        ("DJC", "the front pair"),
        ("KBROWSE", "four of them, white caps"),
    ],
    dict(
        skirt_dia=d(14.0, "F3724"),
        cap_dia=d(7.0, "inner circle in plan"),
        body_dia_bottom=d(10.94, "F3718"),
        body_dia_top=d(9.6, "side outline"),
        skirt_h=d(4.1, "step of the side outline"),
        flute_count=d(11, "every 30 degrees", tol=0),
        pointer_w=d(1.0, "F3723"),
    ),
    fz=(5.0, 17.0),
    cap="#f2f2f0",
    extra=[dict(cyl=[7.6, 0.35], at=[0, 0, 17.35], bevel=0.15, colour="#f2f2f0")],
    finish="black body, white cap",
    **Kd,
)
BK = [
    [7.0, 0],
    [7.0, 1.09],
    [6.97, 1.09],
    [6.95, 3.1],
    [6.47, 13.1],
    [6.2, 13.7],
    [5.5, 14.1],
    [5.0, 14.1],
    [4.3, 13.8],
    [0, 13.6],
]
enc = [
    dict(cyl=[1.25, 10.6], at=[6.95 * math.sin(math.radians(a)), -6.95 * math.cos(math.radians(a)), 3.1], cut=True)
    for a in range(10, 360, 20)
]


def encoder(id, name, hole, refs, **kw):
    P.part(
        id,
        name,
        "encoder",
        dict(dia=d(14.0, "F5787"), h=d(14.1, "top of the side outline", tol=0.2)),
        look=dict(type="encoder", style="encoder_small fluted", cap_color="#19191b", ribs=18),
        dims=dict(
            opening_dia=hole,
            rib_count=d(18, "every 20 degrees", tol=0),
            rib_w=d(1.1, "F5798"),
            groove_depth=d(0.28, "F5661"),
            top_dia=d(12.9, "F5766"),
            dish_dia=d(10.0, "F5642"),
        ),
        profile=dict(
            kind="revolve", rz=[[0, 0]] + BK, base="top face", c="drw", src="DIM", tol=0.2, solids=[dict(rz=[[0, 0]] + BK)] + enc
        ),
        material="plastic",
        colour="#19191b",
        finish="satin black, dished top, no pointer",
        detail=["18 ribs from 3.1 mm up to the rounded top edge."],
        motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual encoder travel", 0.3)),
        refs=refs,
        build=["Revolve the profile.", "Cut 18 grooves between the ribs."],
        unknown=["detents per turn"],
        **kw,
    )


encoder(
    "encoder_beats",
    "BEATS encoder knob",
    d(16.0, "F9120"),
    [("DIM", "plan and side outline"), ("DJR3", "from behind"), ("KTOP", "from above")],
)
encoder(
    "encoder_browse",
    "Browse encoder knob",
    d(18.3, "F8594"),
    [("DIM", "plan and side outline"), ("KBROWSE", "close up, ring lit"), ("DJM", "close up, real photo")],
)
P.part(
    "browse_ring",
    "Light ring round the browse knob",
    "ring",
    dict(dia=d(18.04, "F1955"), h=photo(0.5, "DJM", "the ring lies nearly level with the plate", 0.4)),
    dims=dict(inner_dia=d(14.2, "just outside the knob", tol=0.3)),
    profile=dict(
        kind="ring",
        rz=[[7.1, -1.0], [9.0, -1.0], [9.0, 0.2], [8.7, 0.5], [7.4, 0.5], [7.1, 0.2], [7.1, -1.0]],
        base="top face",
        c="photo",
        src="DJM",
        tol=0.4,
    ),
    look=dict(type="ring"),
    light=dict(colour=GRN, where="the whole ring glows"),
    material="translucent plastic",
    colour="#d8dcd0",
    finish="matt",
    detail=["Lit bright yellow-green; off it is milky white."],
    refs=[("DIM", "circle F1955"), ("DJM", "lit ring"), ("KBROWSE", "lit ring"), ("EXPL", "piece 24, jacket ring")],
    build=["Flat ring round the encoder, let into the plate."],
    unknown=["depth below the plate"],
)
sel = (
    [dict(rz=[[0, 0], [6.08, 0], [6.08, 1.09], [5.82, 8.85], [5.5, 13.0], [5.14, 18.1], [4.6, 19.2], [3.6, 19.6], [0, 19.6]])]
    + [dict(cyl=[17.0, 16], at=[q * 11.0, -8, 14.4], axis=[0, 1, 0], cut=True) for q in (1, -1)]
    + [dict(box=[8, 16, 8], at=[q * 6.55, 0, 14.4], cut=True) for q in (1, -1)]
    + [dict(box=[1.0, 2.6, 0.3], at=[0, -3.2, 19.4], r=0.3, colour="#efefed")]
)


def selector(id, name, stops, refs):
    P.part(
        id,
        name,
        "knob",
        dict(dia=d(12.3, "base circle in plan"), h=d(19.6, "top of the side outline", tol=0.4)),
        look=dict(type="knob", style="selector grip", cap_color="#111112", body_color="#111112"),
        dims=dict(
            base_dia_at_the_plate=d(12.16, "F132: 6.08 from the axis", "REAR_D", 0.2),
            dia_at_9_mm=d(11.64, "F132", "REAR_D", 0.2),
            grip_len_at_top=d(10.0, "F105 and F142: two turned knobs together", "REAR_D", 0.4),
            grip_w=d(5.1, "F105 and F142: two turned knobs together", "REAR_D", 0.4),
            grip_starts_at=d(6.2, "F1493", "REAR_D", 0.3),
            mark_len=photo(2.6, "AFR", "white mark on the top edge", 0.5),
        ),
        profile=dict(
            what="round foot whose two sides are scooped to a grip; heights from the top face",
            c="drw",
            src="REAR_D",
            tol=0.4,
            solids=sel,
        ),
        material="plastic",
        colour="#111112",
        finish="satin black, smooth, slightly glossy",
        detail=[
            "Both sides are hollowed out in a round scoop from 6 mm up; what is left is a grip about 5 mm thick.",
            "Short white mark at the pointer end of the top.",
        ],
        motion=dict(kind="rotate", axis="z", steps=stops, step_deg=d(30, "printed marks at -45, -15, 15 and 45 degrees", tol=1)),
        refs=refs,
        build=["Revolve the foot.", "Cut a round scoop into both sides.", "White mark on the top edge."],
        unknown=["how round the top edge is"],
    )


selector(
    "selector",
    "Input selector and booth ASSIGN knob",
    "2 (CH1, CH2), 4 (CH3, CH4), 5 (ASSIGN)",
    [
        ("DIM", "plan"),
        ("REAR_D", "side outlines of four of them"),
        ("AFR", "ASSIGN knob close up"),
        ("KBROWSE", "input selectors close up"),
        ("DJR3", "from behind"),
    ],
)
FE = [[8.35, 0], [8.35, 3.35], [7.85, 3.9], [5.25, 4.7], [5.0, 13.4], [4.6, 14.5], [3.0, 15.1], [0, 15.2]]
P.part(
    "knob_front",
    "Front knob with a wide skirt (EQ, MIC ECHO, X FADER)",
    "knob",
    dict(dia=F["F870"].w, protrude=d(15.2, "top view, side outline of the front knobs", tol=0.2)),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#161618", body_color="#161618", ribs=12),
    dims=dict(
        skirt_dia=F["F870"].w,
        skirt_h=d(3.35, "side outline"),
        body_dia_bottom=d(10.5, "side outline"),
        body_dia_top=d(10.0, "side outline"),
        flute_count=d(11, "plan", tol=0),
        pointer_w=d(1.0, "plan"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0]] + FE,
        base="front wall",
        c="drw",
        src="DIM",
        tol=0.2,
        solids=[dict(rz=[[0, 0]] + FE)]
        + flutes(12, 5.45, 1.1, 4.7, 14.6)
        + [
            dict(box=[1.0, 1.4, 10.0], at=[0, -4.7, 4.6], r=0.2, colour="#efefed"),
            dict(box=[1.0, 4.0, 0.5], at=[0, -3.2, 14.9], r=0.2, colour="#efefed"),
            dict(box=[1.0, 2.6, 0.3], at=[0, -6.9, 3.35], r=0.1, colour="#efefed"),
        ],
    ),
    material="soft-touch plastic (est)",
    colour="#161618",
    finish="matt body, skirt with a bright bevelled rim",
    detail=["White pointer on the body and a second white mark on the skirt in line with it.", "11 flutes."],
    motion=dict(kind="rotate", axis="y", range_deg=d(300, "first and last dot", tol=4)),
    refs=[
        ("DIM", "plan on the front view, side outline on the top view"),
        ("DJ28", "four of them, real photo"),
        ("EQSP", "the spare part"),
        ("DJF", "X FADER knob"),
    ],
    build=["Revolve the profile.", "Cut the flutes.", "Pointer rib and skirt mark."],
    unknown=["shaft bore"],
)
LF = [[7.0, 0], [7.0, 1.2], [6.95, 4.1], [5.9, 4.1], [5.47, 5.0], [4.8, 16.6], [4.4, 17.2], [3.5, 17.5], [0, 17.5]]
for _i, _n, _c in (
    ("knob_front_level", "Front knob LEVEL, grey with a white cap", "#4a4b4f"),
    ("knob_front_pan", "Front knob PAN, black with a white cap", "#1b1b1d"),
):
    P.part(
        _i,
        _n,
        "knob",
        dict(dia=F["F1834"].w, protrude=pub(17.7, "DIM")),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#f2f2f0", body_color=_c, ribs=12),
        dims=dict(
            skirt_h=d(4.1, "top view, side outline"),
            body_dia_bottom=d(10.94, "plan"),
            body_dia_top=d(9.6, "side outline"),
            cap_dia=d(7.0, "plan"),
        ),
        profile=dict(
            kind="revolve",
            rz=[[0, 0]] + LF,
            base="front wall",
            c="drw",
            src="DIM",
            tol=0.2,
            solids=[dict(rz=[[0, 0]] + LF)]
            + flutes(12, 5.65, 1.2, 5.0, 17.0)
            + pointer(1.0, 4.4, 5.9, 4.1, 17.7, 0.4)
            + [dict(cyl=[7.6, 0.35], at=[0, 0, 17.35], bevel=0.15, colour="#f2f2f0")],
        ),
        material="soft-touch plastic (est)",
        colour=_c,
        finish="matt body, white cap",
        motion=dict(kind="rotate", axis="y", range_deg=d(300, "first and last dot", tol=4)),
        refs=[
            ("DIM", "plan and side outline; the longest front part, 17.7 mm"),
            ("DJ29", "both knobs from the front"),
            ("DJC", "both knobs at an angle"),
        ],
        build=["The same piece as the channel LEVEL knob, on the front wall."],
        same_as="knob_level",
        unknown=["shaft bore"],
    )

# ---- keys ------------------------------------------------------------------------------------------------------------------
OFF = "Off, the key is milky white translucent rubber; the printed top stays black and its lettering looks white-grey."
RUB = "translucent white rubber, black printed top"


def key(
    id,
    name,
    w,
    dd,
    h,
    ow,
    od,
    pw=None,
    pd=None,
    light=None,
    refs=(),
    r=0.6,
    colour=KEYW,
    detail=(),
    hs="DIM",
    htol=0.2,
    pr=0.6,
    finish="matt top, translucent sides",
    material=RUB,
    solids=(),
    unknown=("height of the collar inside the opening",),
    dims=None,
    **kw,
):
    s = [dict(inset=[[0, -1.0], [0, h - 0.5], [0.15, h - 0.15], [0.5, h]], w=w, d=dd, r=r, colour=colour)]
    if pw:
        s.append(dict(box=[pw, pd, 0.06], at=[0, 0, h - 0.03], r=pr, colour="#121213"))
    P.part(
        id,
        name,
        "button",
        dict(
            w=d(w, "inner outline in plan"),
            d=d(dd, "inner outline in plan"),
            h=(
                d(h, "top edge in the front view", hs, htol)
                if hs != "photo"
                else photo(
                    h,
                    "ANGLE",
                    "sweep on two solved photos, set by the FX ON, CUE and PLAY keys that the front view shows as 2.0",
                    htol,
                )
            ),
            corner_r=d(r, "plan", tol=0.3),
        ),
        dims=dict(
            opening_w=d(ow, "outer outline in plan"),
            opening_d=d(od, "outer outline in plan"),
            opening_corner_r=d(kw.pop("orr", 1.1), "outer outline in plan", tol=0.3),
            top_bevel=est(0.4, "soft edge in the close-ups", 0.2),
            **(dict(print_w=d(pw, "filled field in plan"), print_d=d(pd, "filled field in plan")) if pw else {}),
            **(dims or {}),
        ),
        profile=dict(
            what="rounded box with a soft top edge; heights from the top face, 1 mm of it below",
            c="drw",
            src="DIM",
            tol=0.2,
            solids=s + list(solids),
        ),
        look=dict(
            dict(type="button", style="framed" if pw else "rubber", hole=dict(w=ow, d=od)),
            **({"light": light} if light else {"cap_color": colour}),
        ),
        light=(
            dict(colour=light, where="sides, rim and lettering glow; the printed top stays dark" if pw else "the whole key glows")
            if light
            else None
        ),
        colour=colour,
        finish=finish,
        material=material,
        detail=list(detail) + ([OFF] if light and pw else []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a contact pad", 0.4)),
        refs=refs,
        build=[
            "Rounded box with a soft top edge.",
            "Black printed field on top." if pw else "No printed field.",
            "Opening in the plate 0.6 mm larger all round.",
        ],
        unknown=list(unknown),
        **kw,
    )


kr = lambda *a: [("DIM", "plan and front view"), *a]
key(
    "key_fx_on",
    "FX ON key",
    17,
    7,
    2.0,
    18.2,
    8.2,
    15,
    5.1,
    RED,
    kr(("KBROWSE", "the same key at the filters"), ("DJK", "lit row"), ("AFL", "off")),
)
key(
    "key_assign_framed",
    "CH ASSIGN 3 / 4, MIC ON, DUCKING, ECHO ON key",
    7,
    7,
    1.6,
    8.2,
    8.2,
    5.1,
    5.1,
    RED,
    kr(("AFL", "off, close up"), ("DJK", "lit"), ("KEQ", "lit")),
    hs="photo",
    htol=0.4,
)
key(
    "key_assign_plain",
    "CH ASSIGN 1 / 2 key",
    7,
    7,
    1.6,
    8.2,
    8.2,
    None,
    None,
    GRN,
    kr(("AFL", "off, close up"), ("KEQ", "lit green"), ("DJK", "key 2 lit")),
    hs="photo",
    htol=0.4,
    detail=["No black field: the figure is printed straight on the milky key."],
)
key(
    "key_loop",
    "IN, OUT, AUTO LOOP key",
    20,
    7,
    2.0,
    21.2,
    8.2,
    18.1,
    5.1,
    RED,
    kr(("KEQ", "IN and OUT lit"), ("DJK", "lit row"), ("AFL", "off")),
    hs="photo",
    htol=0.4,
)
key(
    "key_hotcue",
    "HOT CUE key",
    20,
    9,
    2.0,
    21.2,
    10.2,
    18.1,
    7.1,
    ORG,
    kr(("KEQ", "four of them lit"), ("DJK", "lit row"), ("AFL", "off")),
    hs="photo",
    htol=0.4,
)
key(
    "key_shift",
    "SHIFT key",
    20,
    7,
    2.0,
    21.2,
    8.2,
    None,
    None,
    None,
    kr(("DJK", "close up"), ("AFL", "close up"), ("KEQ", "close up")),
    hs="photo",
    htol=0.4,
    colour="#cfcabf",
    material="milky white rubber",
    detail=["Lettering printed dark on the white key; no light."],
)
key(
    "key_cue_framed",
    "Channel CUE key 3 / 4",
    15,
    7,
    2.0,
    16.2,
    8.2,
    13.1,
    5.1,
    RED,
    kr(("CUESP", "the spare part"), ("KEQ", "lit")),
    hs="photo",
    htol=0.4,
)
key(
    "key_cue_plain",
    "Channel CUE key 1 / 2",
    15,
    7,
    2.0,
    16.2,
    8.2,
    None,
    None,
    GRN,
    kr(("CUESP", "the spare part"), ("KEQ", "lit")),
    hs="photo",
    htol=0.4,
    detail=["Lettering printed dark on the milky key."],
)
key(
    "key_xflink",
    "X-F LINK key",
    15,
    7,
    1.8,
    16.2,
    8.2,
    None,
    None,
    None,
    kr(("DJN", "close up"), ("DJX", "close up")),
    hs="photo",
    htol=0.4,
    colour="#161617",
    material="black rubber",
    finish="satin black",
)
key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    21,
    14,
    2.0,
    22.2,
    15.2,
    19.1,
    12.1,
    None,
    kr(("DJJ", "lit keys close up"), ("KEYSP", "the spare part"), ("AFR", "off, close up")),
    detail=[
        "PLAY/PAUSE sign, 12.3 x 3.2 mm in all: solid triangle 3.7 x 2.7, slanting stroke 0.6 wide and 3.2 high, two bars 1.2 x 2.7 with a gap of 0.9.",
        "CUE lettering 13.0 x 2.7 mm.",
    ],
)
key(
    "key_sync",
    "SYNC key",
    17,
    8,
    2.0,
    18.2,
    9.2,
    15.1,
    6.1,
    ORG,
    kr(("DJC", "lit"), ("KEYSP", "the spare part"), ("AFL", "off")),
    r=4.0,
    pr=3.0,
    orr=4.6,
)


def poly(pts):
    return [[round(a, 2), round(b, 2)] for a, b in pts]


def arcpts(cx, cy, r, a0, a1, n=12):
    return [
        (cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


def dshape(xf, xr, r, y=0.0):  # flat side at xf, round side at xr (right when xr > xf), half height r
    s = 1 if xr > xf else -1
    c = xr - s * r
    return poly(
        [(xf, -r), (c, -r)]
        + [(c + s * r * math.sin(math.radians(a)), -r * math.cos(math.radians(a))) for a in range(15, 180, 15)]
        + [(c, r), (xf, r)]
    )


grow = lambda P0, g: poly([(x + (g if x > 0 else -g), y + (g if y > 0 else -g)) for x, y in P0])


def dkey(id, name, xf, xr, r, h, gap, refs, colour="#161617", **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=d(abs(xr - xf), "plan"),
            d=d(2 * r, "plan"),
            h=photo(
                h,
                "ANGLE",
                "sweep on two solved photos, set by the FX ON, CUE and PLAY keys that the front view shows as 2.0",
                0.4,
            ),
        ),
        dims=dict(
            opening_outline_grows_by=d(gap, "outer outline in plan"),
            flat_side="left" if xr > xf else "right",
            round_r=d(r, "plan"),
        ),
        profile=dict(
            what="D-shaped key: one flat side, one round side; a dark film shows its opening",
            c="drw",
            src="DIM",
            tol=0.2,
            solids=[
                dict(xy=grow(dshape(xf, xr, r), gap), h=0.04, colour="#030303"),
                dict(xy=dshape(xf, xr, r), h=h - 0.3),
                dict(xy=grow(dshape(xf, xr, r), -0.3), h=0.3, at=[0, 0, h - 0.3]),
            ],
        ),
        look=dict(type="button", style="rubber", cap_color=colour),
        material="black rubber",
        colour=colour,
        finish="satin black",
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a contact pad", 0.4)),
        refs=refs,
        build=["Extrude the D outline.", "Soft top edge.", "Cut the same outline 0.6 mm larger into the plate."],
        unknown=["depth of the opening"],
        **kw,
    )


dkey("key_minus", "Loop – key", 3.75, -3.75, 3.5, 1.5, 0.5, kr(("DJK", "both keys"), ("AFR", "+ key close up")))
dkey("key_plus", "Loop + key", -3.75, 3.75, 3.5, 1.5, 0.5, kr(("DJK", "both keys"), ("AFR", "+ key close up")))
P.part(
    "pitch_bend_well",
    "Oval sunk frame of the PITCH BEND keys",
    "bezel",
    dict(
        w=d(27.2, "outer oval in plan", tol=0.3),
        d=d(14.3, "outer oval in plan", tol=0.3),
        h=est(0.1, "level with the plate", 0.1),
    ),
    dims=dict(
        inner_w=d(24.0, "inner oval", tol=0.6),
        inner_d=d(11.2, "inner oval", tol=0.6),
        depth=photo(1.5, "AFR", "sloping rim, dark floor", 0.7),
    ),
    profile=dict(
        what="printed-looking gloss oval with a dark floor",
        c="photo",
        src="AFR",
        tol=0.5,
        solids=[dict(box=[27.2, 14.3, 0.1], r=7.1, colour="#1d1d1f"), dict(box=[24.0, 11.2, 0.12], r=5.6, colour="#050505")],
    ),
    look=dict(type="bezel"),
    material="pressed into the plate or a black frame (not clear)",
    colour="#1d1d1f",
    finish="gloss",
    refs=kr(("AFR", "well with both keys"), ("DJP", "well and keys")),
    build=["Oval well about 1.5 mm deep with a sloping rim.", "Both keys stand in it."],
    unknown=["true depth of the well"],
)
dkey("key_bend_minus", "PITCH BEND – key", 4.0, -4.0, 4.5, 1.0, 0.3, kr(("AFR", "close up"), ("KEYSP", "the spare part")))
dkey("key_bend_plus", "PITCH BEND + key", -4.0, 4.0, 4.5, 1.0, 0.3, kr(("AFR", "close up"), ("KEYSP", "the spare part")))


# the four keys round the browse knob: a corner key with a round bite; local axes from the middle of its box (208..226, 73..88.5)
def bite(sx, sy, g):  # g: grows outward; the arc has its middle at the browse knob
    x0, x1, y0, y1, ra = 208.0 - g, 226.0 + g, 73.0 - g, 88.5 + g, 15.5 - g
    a = math.degrees(math.asin((230 - x1) / ra))
    b = math.degrees(math.asin((92.5 - y1) / ra))
    pts = (
        [(x0, y0), (x1, y0)]
        + [
            (230 - ra * math.sin(math.radians(t)), 92.5 - ra * math.cos(math.radians(t)))
            for t in [a + (90 - b - a) * i / 14 for i in range(15)]
        ]
        + [(x0, y1)]
    )
    q = [((x - 217.0) * sx, (y - 80.75) * sy) for x, y in pts]
    return poly(q if sx * sy > 0 else q[::-1])


for i, n, sx, sy in (
    ("load_l", "LOAD ◄ key", 1, 1),
    ("load_r", "LOAD ► key", -1, 1),
    ("back", "BACK key", 1, -1),
    ("fwd", "FWD key", -1, -1),
):
    P.part(
        "key_" + i,
        n + ", corner key round the browse knob",
        "button",
        dict(
            w=d(18.0, "plan"),
            d=d(15.5, "plan"),
            h=photo(
                1.8,
                "ANGLE",
                "sweep on two solved photos, set by the FX ON, CUE and PLAY keys that the front view shows as 2.0",
                0.4,
            ),
        ),
        dims=dict(
            bite_r=d(15.5, "arc round the browse knob, F2357"),
            opening_bite_r=d(14.9, "F8874"),
            opening_outline_grows_by=d(0.6, "outer outline in plan"),
        ),
        profile=dict(
            what="corner key with a round bite; a dark film shows its opening",
            c="drw",
            src="DIM",
            tol=0.2,
            solids=[
                dict(xy=bite(sx, sy, 0.6), h=0.04, colour="#030303"),
                dict(xy=bite(sx, sy, 0), h=1.5),
                dict(xy=bite(sx, sy, -0.3), h=0.3, at=[0, 0, 1.5]),
            ],
        ),
        look=dict(type="button", style="rubber", cap_color="#161617"),
        material="black rubber",
        colour="#161617",
        finish="satin black",
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a contact pad", 0.4)),
        refs=kr(("DJM", "all four close up"), ("KBROWSE", "three of them close up")),
        build=["Extrude the outline.", "Soft top edge.", "Cut the outline 0.6 mm larger into the plate."],
        unknown=["depth of the opening"],
    )


def round_key(
    id, name, dia, hole, h, colour, light, disc, refs, dome=0.5, hsrc="ANGLE", htol=0.4, detail=(), dcol="#141415", **kw
):
    r = dia / 2
    dish = [[0, -1.0], [r, -1.0], [r, h - 0.5], [r - 0.3, h - 0.1], [r - 0.7, h]]
    top = dish + (
        [[r - 1.2, h - 0.1], [r / 2, h - dome * 0.8], [0, h - dome]] if dome > 0 else [[r / 2, h - dome * 0.8], [0, h - dome]]
    )
    s = [dict(rz=top, colour=colour)]
    if disc:
        s.append(
            dict(
                rz=(
                    [
                        [0, h - dome - 0.2],
                        [0, h - dome + 0.06],
                        [disc / 4, h - dome * 0.85 + 0.06],
                        [disc / 2, h - dome * 0.15 + 0.08],
                        [disc / 2, h - dome * 0.15 - 0.2],
                    ]
                    if dome > 0
                    else [
                        [0, h - 0.3],
                        [disc / 2, h - 0.3],
                        [disc / 2, h + 0.06],
                        [disc / 4, h - dome * 0.8 + 0.06],
                        [0, h - dome + 0.06],
                    ]
                ),
                colour=dcol,
            )
        )
    P.part(
        id,
        name,
        "button",
        dict(
            dia=d(dia, "plan"),
            h=photo(
                h, hsrc, "sweep on two solved photos, set by the FX ON, CUE and PLAY keys that the front view shows as 2.0", htol
            ),
        ),
        dims=dict(
            opening_dia=d(hole, "outer circle in plan"),
            **(dict(top_print_dia=d(disc, "filled circle in plan")) if disc else {}),
            dish=photo(dome, "AFR" if dia < 8 else "AFL", "hollow top, read by eye", 0.3),
        ),
        profile=dict(
            kind="revolve",
            rz=[[p[0], p[1]] for p in top],
            base="top face; 1 mm of it below",
            c="drw",
            src="DIM",
            tol=0.3,
            solids=s,
        ),
        look=dict(
            dict(type="button", style="round_icon" if disc else "rubber", hole_dia=hole),
            **({"light": light} if light else {"cap_color": colour}),
        ),
        light=(
            dict(colour=light, where="side and rim glow; the printed disc stays dark" if disc else "the whole key glows")
            if light
            else None
        ),
        colour=colour,
        material=kw.pop("material", "translucent white rubber"),
        finish="satin",
        detail=list(detail) + ([OFF] if light and disc else []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber key on a contact pad", 0.4)),
        refs=refs,
        build=["Low cylinder with a soft rim and a hollow top."] + (["Black printed disc in the hollow."] if disc else []),
        unknown=["height of the collar inside the opening"],
        **kw,
    )


round_key("key_tap", "TAP key", 10, 11.2, 2.0, KEYW, RED, 8.56, kr(("KBROWSE", "lit"), ("AFL", "off")))
round_key(
    "key_deck_plain",
    "DECK 1 / 2 key",
    10,
    11.14,
    1.3,
    KEYW,
    GRN,
    None,
    kr(("DJK", "lit"), ("KEQ", "lit"), ("AFL", "off")),
    detail=["The figure is printed dark on the milky key."],
)
round_key(
    "key_deck_framed",
    "DECK 3 / 4 key",
    10,
    11.14,
    1.3,
    KEYW,
    RED,
    8.2,
    kr(("KEQ", "lit"), ("AFL", "off, hollow top"), ("DJK", "off")),
)
round_key(
    "key_small",
    "CENSOR, KEY LOCK and VINYL key",
    7,
    8.2,
    2.0,
    KEYW,
    RED,
    5.33,
    kr(
        ("AFR", "CENSOR and VINYL close up"),
        ("DJP", "VINYL lit"),
        ("AFL", "KEY LOCK close up"),
        ("KEYSP", "VINYL on the spare part"),
    ),
    hsrc="DJP",
)
round_key(
    "key_black",
    "SAMPLE switch, PANEL, VIEW, AREA, LIST key",
    7,
    8.2,
    1.5,
    "#161617",
    None,
    None,
    kr(("DJN", "four of them close up"), ("AFR", "SAMPLE key close up")),
    dome=-0.4,
    material="black rubber",
    detail=["Slightly domed top."],
)
P.part(
    "led_small",
    "Small round LED window SAMPLE",
    "led",
    dict(dia=d(2.1, "F: circle in plan"), h=est(0.1, "level with the plate", 0.1)),
    dims=dict(opening_dia=d(2.25, "outer circle in plan")),
    look=dict(type="led", light=GRN),
    light=dict(colour="green", count=1),
    material="clear LED behind a hole",
    colour="#2a1512",
    finish="gloss",
    refs=[("DIM", "two circles"), ("DJK", "left deck"), ("KEQ", "SAMPLE lit green")],
    build=["Hole in the plate, small emissive disc in it."],
    unknown=["how deep the LED sits"],
)
P.part(
    "led_link",
    "Small round LED window AUDIO / VIDEO",
    "led",
    dict(dia=d(2.1, "F: circle in plan"), h=est(0.1, "level with the plate", 0.1)),
    dims=dict(opening_dia=d(2.25, "outer circle in plan")),
    look=dict(type="led", light="#ff5a2a"),
    light=dict(colour="#ff5a2a", count=1),
    material="clear LED behind a hole",
    colour="#2a1512",
    finish="gloss",
    refs=[("DIM", "two circles"), ("DJN", "AUDIO lit, VIDEO off"), ("ANGLE", "AUDIO lit orange")],
    build=["Hole in the plate, small emissive disc in it."],
    unknown=["how deep the LED sits"],
)
P.part(
    "deck_oval",
    "Gloss oval round the two DECK keys",
    "bezel",
    dict(
        w=d(13.3, "F9044: outer oval"), d=d(28.3, "F9044 to F9091: outer oval"), h=est(0.06, "gloss print or shallow recess", 0.1)
    ),
    dims=dict(line_w=d(0.13, "double line of the oval", tol=0.1)),
    profile=dict(
        what="flat oval ring field with two key openings",
        c="drw",
        src="DIM",
        tol=0.2,
        solids=[
            dict(
                xy=poly(
                    [(x, y - 7.5) for x, y in arcpts(0, 0, 6.65, -90, 90)]
                    + [(x, y + 7.5) for x, y in arcpts(0, 0, 6.65, 90, 270)]
                ),
                holes=[poly(arcpts(0, q, 5.57, 0, 352, 44)) for q in (-7.5, 7.5)],
                h=0.06,
            )
        ],
    ),
    look=dict(type="bezel"),
    material="gloss black print",
    colour="#09090a",
    finish="gloss, fine groove round it",
    refs=kr(("DJK", "oval close up"), ("AFL", "oval at an angle")),
    build=["Oval with two round openings, gloss, a fine dark groove round it."],
    unknown=["whether it is sunk by some tenths of a millimetre"],
)
P.part(
    "assign_field",
    "Gloss field round the CH ASSIGN keys",
    "bezel",
    dict(w=d(71.4, "F8692 frame"), d=d(11.4, "F8692 frame"), h=est(0.06, "gloss print", 0.1)),
    dims=dict(corner_r=d(2.6, "F8692 frame", tol=0.4)),
    profile=dict(
        what="flat rounded field with four key openings",
        c="drw",
        src="DIM",
        tol=0.2,
        solids=[
            dict(
                xy=poly(
                    [(x + 33.1, y - 3.1) for x, y in arcpts(0, 0, 2.6, 0, 90, 5)]
                    + [(x + 33.1, y + 3.1) for x, y in arcpts(0, 0, 2.6, 90, 180, 5)]
                    + [(x - 33.1, y + 3.1) for x, y in arcpts(0, 0, 2.6, 180, 270, 5)]
                    + [(x - 33.1, y - 3.1) for x, y in arcpts(0, 0, 2.6, 270, 360, 5)]
                ),
                holes=[[[c - 4.1, -4.1], [c + 4.1, -4.1], [c + 4.1, 4.1], [c - 4.1, 4.1]] for c in (-30, -10, 10, 30)],
                h=0.06,
            )
        ],
    ),
    look=dict(type="bezel"),
    material="gloss black print",
    colour="#09090a",
    finish="gloss",
    refs=kr(("AFL", "gloss field at an angle"), ("DJK", "field close up")),
    build=["Rounded field with four openings, gloss black."],
    unknown=["whether it is sunk by some tenths of a millimetre"],
)

# ---- jog wheel -------------------------------------------------------------------------------------------------------------
JR = [
    [53.5, 0],
    [53.5, 2.0],
    [55.15, 2.0],
    [55.15, 2.4],
    [53.65, 5.0],
    [51.61, 5.0],
    [51.61, 5.3],
    [51.45, 5.82],
    [47.38, 12.11],
    [46.71, 12.6],
    [46.1, 13.52],
    [46.08, 14.12],
    [45.8, 14.54],
    [45.44, 14.88],
    [44.96, 15.0],
    [42.65, 15.0],
    [42.65, 14.4],
    [0, 14.4],
]


def wall(r):  # height of the leaning wall at a radius
    q = [p for p in JR if p[1] >= 5.3 and p[0] >= 44.9]
    for a, b in zip(q, q[1:]):
        if b[0] <= r <= a[0]:
            return a[1] + (b[1] - a[1]) * (a[0] - r) / max(1e-6, a[0] - b[0])
    return 15.0 if r < 45 else 5.3


WV = [
    (45.98, 17.0),
    (46.6, 24),
    (46.87, 28.4),
    (47.4, 39),
    (47.92, 50),
    (48.3, 51.5),
    (49.22, 51.8),
    (49.78, 50),
    (50.5, 46.9),
    (50.9, 45.3),
    (51.05, 45.9),
    (50.78, 50.1),
    (50.1, 56),
    (49.15, 62.9),
    (48.2, 64.6),
    (47.17, 62.2),
    (46.5, 55),
    (46.18, 50.3),
    (45.98, 34),
    (45.98, 17.0),
]


def onwall(r, a, out=0.05):
    q = math.radians(a)
    return [round((r + out) * math.sin(q), 2), round(-(r + out) * math.cos(q), 2), round(wall(r) + out, 2)]


waves = [dict(path=[onwall(r, a + 45 * k) for r, a in WV], dia=0.45, colour="#2b2b2d") for k in range(8)]
dim = [
    dict(
        ball=3.0,
        at=[
            (48.76 + 1.0) * math.sin(math.radians(a + 45 * k)),
            -(48.76 + 1.0) * math.cos(math.radians(a + 45 * k)),
            wall(48.76) + 0.65,
        ],
        cut=True,
    )
    for k in range(8)
    for a in (30.1, 40.1)
]
P.part(
    "jog_rim",
    "Jog wheel, rim with waves and dimples",
    "jog",
    dict(
        dia=d(110.3, "plan: outer circle of the wheel"),
        top_dia=d(90.0, "front view: flat top edge", tol=0.3),
        h=d(15.0, "front view"),
        recess_dia=d(111.1, "plan: opening"),
        hub_dia=d(85.3, "plan: metal disc"),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact metal",
        top_finish="metal",
        top_color="#b8b8b6",
        rim_color="#121213",
        hub_color="#b8b8b6",
    ),
    dims=dict(
        opening_dia=d(111.1, "outer circle in plan"),
        flange_h=d(2.4, "front view"),
        step_dia=d(107.3, "plan"),
        lip_dia=d(103.2, "front view, foot of the leaning wall"),
        wall_foot_h=d(5.3, "front view"),
        wall_top_dia=d(94.8, "front view, 12.1 mm up"),
        wave_count=d(8, "plan, every 45 degrees", tol=0),
        dimple_count=d(16, "plan, eight pairs, 10 degrees apart", tol=0),
        dimple_dia=d(3.4, "plan: 1.98 mm along the lean, 3.5 across", tol=0.3),
        dimple_centre_r=d(48.76, "plan"),
        first_dimple_deg=d(30.1, "plan, clockwise from the rear", tol=0.3),
        disc_dia=d(85.3, "plan"),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0]] + JR,
        base="top face",
        c="drw",
        src="DIM",
        tol=0.2,
        solids=[dict(rz=[[0, 0]] + JR)] + dim + waves,
    ),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=[
        "Flat flange below, then a leaning wall with eight long wave-shaped grooves and eight pairs of round dimples.",
        "The waves run round the wheel and overlap like scales.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the metal disc is the touch plate"),
    refs=[
        ("DIM", "front view with waves and dimples, plan"),
        ("DJJ", "edge close up"),
        ("AFR", "edge close up, 2560 px"),
        ("KEQ", "edge close up"),
        ("EXPL", "piece 3-1"),
    ],
    build=[
        "Revolve the profile.",
        "Groove along each of the eight wave outlines.",
        "Press the 16 dimples.",
        "Lay the metal disc into the top.",
    ],
    unknown=["depth of the grooves"],
)
P.part(
    "jog_disc",
    "Jog wheel, metal disc",
    "jog",
    dict(dia=d(85.3, "plan"), h=photo(0.6, "AFR", "thin plate let into the rim", 0.3)),
    dims=dict(dish=photo(0.0, "KEQ", "looks flat", 0.4)),
    look=dict(type="jog_plate"),
    material="brushed aluminium",
    colour="#b8b8b6",
    finish="spun metal, circular hairlines, bright fan highlights",
    refs=[
        ("DIM", "circle in plan"),
        ("KEQ", "surface close up"),
        ("DJJ", "surface with reflections"),
        ("EXPL", "jog wheel ass'y"),
    ],
    build=["Flat disc with circular anisotropic finish.", "No print."],
    unknown=["thickness"],
)

# ---- faders ----------------------------------------------------------------------------------------------------------------
WI = [[-10, 1.4], [10, 1.4], [9.52, 15.72], [9.31, 16.2], [8.82, 16.4], [-8.82, 16.4], [-9.31, 16.2], [-9.52, 15.72]]
NA = [[-4.5, 1.4], [4.5, 1.4], [2.82, 15.78], [2.59, 16.22], [2.13, 16.4], [-2.13, 16.4], [-2.59, 16.22], [-2.82, 15.78]]
big = lambda q, g: [[round(x + (g if x > 0 else -g), 2), round(z + (g if z > 8 else 0), 2)] for x, z in q]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(20.0, "plan"),
            d=d(9.0, "plan"),
            h=d(16.4, "front view"),
            color="#17181a",
            finish="satin",
            line=True,
            line_color="#f0f0ee",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=d(1.4, "front view"),
        top_w=d(19.0, "front view, F665"),
        side_top_d=d(5.6, "front view of the crossfader, F643"),
        line_w=d(1.0, "plan and front view"),
    ),
    profile=dict(
        kind="two outlines",
        wide=WI,
        narrow=NA,
        c="drw",
        src="DIM",
        tol=0.15,
        solids=[
            dict(pts=WI, d=9.2, within=dict(side=NA, w=24)),
            dict(pts=big(WI, 0.08), d=1.0, colour="#f0f0ee"),
            dict(box=[6.5, 1.2, 1.4], at=[0, 0, 0], colour="#0a0a0a"),
        ],
    ),
    material="plastic",
    colour="#17181a",
    finish="satin black with a white core",
    detail=[
        "Wedge: 9.0 mm deep at the foot, 5.6 mm at the top.",
        "The white line is a 1 mm core that shows on the top, on both ends and nowhere on the long faces.",
    ],
    motion=dict(kind="slide", travel_mm=pub(45, "SHEET")),
    refs=[
        ("DIM", "plan, front view and, at the crossfader, side view"),
        ("CAPSP", "the spare part"),
        ("DJ28", "crossfader cap from the front"),
        ("DJX", "channel caps"),
    ],
    build=["Loft from the foot to the top.", "White core 1 mm thick in the middle.", "Round the edges 0.6 mm."],
    unknown=["stem under the cap"],
)
PW = [
    [-7.5, 1.4],
    [7.5, 1.4],
    [7.95, 2.91],
    [7.83, 6.49],
    [7.57, 13.52],
    [7.07, 14.0],
    [-7.07, 14.0],
    [-7.57, 13.52],
    [-7.83, 6.49],
    [-7.95, 2.91],
]
PN = [
    [-6.0, 1.4],
    [6.0, 1.4],
    [6.25, 2.2],
    [5.6, 3.6],
    [4.7, 5.6],
    [4.2, 7.8],
    [4.0, 10.5],
    [4.0, 13.5],
    [3.6, 14.0],
    [-3.6, 14.0],
    [-4.0, 13.5],
    [-4.0, 10.5],
    [-4.2, 7.8],
    [-4.7, 5.6],
    [-5.6, 3.6],
    [-6.25, 2.2],
]
P.part(
    "pitch_cap",
    "PITCH slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(16.0, "plan, F4401"),
            d=d(12.5, "plan, F4418"),
            h=d(14.0, "front view"),
            color="#17181a",
            finish="satin",
            line=True,
            line_color="#f0f0ee",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=d(1.4, "front view"),
        top_w=d(14.15, "front view, F1983"),
        top_d=photo(8.0, "AFR", "flat top against the white line of 0.9 mm", 0.8),
        line_w=d(0.9, "plan, F4399 to F4400"),
    ),
    profile=dict(
        kind="two outlines",
        wide=PW,
        narrow=PN,
        c="drw",
        src="DIM",
        tol=0.3,
        solids=[
            dict(pts=PW, d=12.6, within=dict(side=PN, w=20)),
            dict(pts=big(PW, 0.08), d=0.9, colour="#f0f0ee"),
            dict(box=[5, 1.2, 1.4], at=[0, 0, 0], colour="#0a0a0a"),
        ],
    ),
    material="plastic",
    colour="#17181a",
    finish="satin black, white line",
    detail=[
        "Block with hollow front and rear faces that run out to a wide foot.",
        "White line 0.9 mm wide over the top and down both ends, in a shallow groove.",
    ],
    motion=dict(kind="slide", travel_mm=d(60, "first to last scale line", tol=0.3)),
    refs=[
        ("DIM", "plan and front view"),
        ("AFR", "right cap close up"),
        ("AFL", "left cap close up"),
        ("KEND", "cap at an angle"),
        ("EXPL", "piece 14"),
    ],
    build=["Extrude the side outline over the width.", "Trim both ends to the front outline.", "White line."],
    unknown=["side outline in mm: read by eye from the photos (est +-0.8)"],
)
P.part(
    "meter_window",
    "Level meter bar",
    "lens",
    dict(w=d(3.2, "F: bar in plan"), d=d(43.5, "bar in plan"), h=est(0.1, "level with the plate", 0.1)),
    dims=dict(opening_w=d(3.2, "bar in plan", tol=0.2), opening_d=d(43.5, "bar in plan", tol=0.2), led_count=pub(7, "SHEET")),
    look=dict(type="led_meter", style="gloss window"),
    light=dict(colour="green (bottom five), orange, red PEAK at the rear end", count=7),
    material="smoked film or lens",
    colour="#0a0f08",
    finish="gloss",
    refs=[("DIM", "both bars and their scale"), ("DJX", "lit bars"), ("WALL", "lit bars from the front")],
    build=["Rounded slit with a dark window.", "Seven emissive fields one after the other without a gap."],
    unknown=["exact border between the LED fields"],
)


def slide(id, name, w, hh, ww, wh, refs, steps, src="DIM", kindof="front wall", **kw):
    P.part(
        id,
        name,
        "switch",
        dict(
            w=d(w, "outer frame", src, 0.2),
            hgt=d(hh, "outer frame", src, 0.2),
            protrude=kw.pop("prot", est(0.3, "frame nearly level with the wall", 0.2)),
        ),
        look=dict(type="switch", style="slide"),
        dims=dict(
            window_w=d(ww, "inner window", src, 0.2),
            window_h=d(wh, "inner window", src, 0.2),
            lever_w=d(3.0, "hatched lever", src, 0.3),
            window_depth=photo(1.5, "DJF", "the lever lies behind the wall", 0.7),
        ),
        profile=dict(
            what="flat frame, dark window, ribbed lever in it",
            c="drw",
            src=src,
            tol=0.3,
            solids=[
                dict(box=[w, hh, 0.15], r=0.5, colour="#101011"),
                dict(box=[ww, wh, 0.18], r=0.1, colour="#020202"),
                dict(box=[3.0, wh - 0.3, 0.3], at=[-(ww - 3.0) / 2 + 0.1, 0, 0], colour="#2c2c2e"),
            ]
            + [
                dict(box=[0.25, wh - 0.5, 0.36], at=[-(ww - 3.0) / 2 + 0.1 + q, 0, 0], colour="#454547")
                for q in (-1.0, -0.4, 0.2, 0.8)
            ],
        ),
        material="black plastic",
        colour="#101011",
        finish="satin",
        motion=dict(kind="slide", steps=steps),
        refs=refs,
        build=["Window in the wall, black frame behind it.", "Ribbed lever inside, a little below the wall."],
        unknown=["depth of the lever"],
        **kw,
    )


slide(
    "switch_2pos",
    "Slide switch, two places (SPLIT CUE, PHONO/LINE, STEREO/MONO)",
    10,
    6,
    5.5,
    4,
    [("DIM", "front view"), ("REAR_D", "rear view"), ("DJ29", "SPLIT CUE"), ("DJR2", "PHONO/LINE")],
    2,
)
slide(
    "switch_3pos",
    "Slide switch, three places (channel L THRU R, USB AUDIO)",
    12,
    6,
    7.5,
    4,
    [("DIM", "front view"), ("REAR_D", "rear view"), ("DJF", "four of them"), ("DJR3", "USB AUDIO")],
    3,
)
P.part(
    "switch_meter",
    "Meter source slide switch",
    "switch",
    dict(w=d(9.0, "window in plan"), d=d(4.0, "window in plan"), h=est(0.25, "lever a little below the plate", 0.3)),
    dims=dict(opening_w=d(9.0, "window in plan"), opening_d=d(4.0, "window in plan"), lever_w=d(3.0, "lever in plan")),
    look=dict(type="switch", style="slide"),
    profile=dict(
        what="dark window with a small lever",
        c="drw",
        src="DIM",
        tol=0.3,
        solids=[
            dict(box=[8.9, 3.9, 1.0], at=[0, 0, -1.6], colour="#030303"),
            dict(box=[3.0, 3.0, 0.85], at=[2.6, 0, -0.6], r=0.2, colour="#232325"),
        ],
    ),
    material="black plastic",
    colour="#232325",
    finish="satin",
    motion=dict(kind="slide", steps=3),
    refs=kr(("DJX", "switch close up"), ("KTOP", "from above")),
    build=["Window in the plate, lever in it."],
    unknown=["height of the lever"],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------
rd = lambda v, how, tol=0.2: drw(v, "REAR_D", how, tol)


def hexa(r):
    return poly([(r * math.sin(math.radians(a)), r * math.cos(math.radians(a))) for a in range(0, 360, 60)])


P.part(
    "jack_635",
    "6.35 mm jack with nut and washer",
    "socket",
    dict(dia=d(18.0, "washer, F2530"), protrude=d(8.0, "top view, rear jacks", tol=0.3)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        nut_across_flats=d(14.0, "hexagon in the front view", tol=0.4),
        barrel_dia=d(9.0, "F1937"),
        bush_dia=d(12.0, "F2523"),
        hole_dia=d(6.4, "F1939"),
        washer_h=est(0.8, "usual washer", 0.3),
        nut_h=photo(2.5, "DJR3", "nut against the barrel", 0.7),
    ),
    profile=dict(
        what="washer, nut, barrel with a hole",
        c="drw",
        src="DIM",
        tol=0.4,
        solids=[
            dict(cyl=[18.0, 0.8], bevel=0.2, metal=True, colour="#c9c9c6"),
            dict(xy=hexa(8.0), h=1.8, at=[0, 0, 0.8], metal=True, colour="#c9c9c6"),
            dict(cyl=[10.4, 4.2], at=[0, 0, 2.6], colour="#0c0c0d"),
            dict(cyl=[9.0, 7.6], at=[0, 0, 0.4], bevel=0.4, metal=True, colour="#d2d2cf"),
            dict(cyl=[6.4, 9], at=[0, 0, 1.0], cut=True),
            dict(cyl=[6.6, 0.3], at=[0, 0, 1.0], colour="#050505"),
        ],
    ),
    material="nickel-plated barrel, steel nut and washer",
    colour="#c9c9c6",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[("DIM", "circles and hexagon, front view"), ("DJ29", "PHONES jack"), ("DJR3", "BOOTH jacks"), ("DJR2", "MIC 2 jack")],
    build=["Washer, hexagon nut, threaded barrel, dark hole."],
    unknown=["thread pitch"],
)
P.part(
    "xlr_male",
    "XLR output, male",
    "socket",
    dict(dia=rd(24.0, "F2305"), protrude=d(2.0, "top view: flange", tol=0.8)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        inner_dia=rd(19.0, "inner circle", 0.6),
        pin_dia=rd(2.7, "three circles"),
        pin_circle_r=rd(4.0, "pins 4.0 mm from the middle"),
    ),
    profile=dict(
        what="round black shell, dark inside, three gold pins",
        c="drw",
        src="REAR_D",
        tol=0.5,
        solids=[
            dict(rz=[[0, 0], [12, 0], [12, 1.4], [11.5, 2.0], [9.6, 2.0], [9.4, 0.2], [0, 0.2]]),
            dict(cyl=[18.6, 0.05], at=[0, 0, 0.2], colour="#020202"),
        ]
        + [
            dict(cyl=[2.4, 1.6], at=[x, y, 0.2], bevel=0.4, metal=True, colour="#d8b45a")
            for x, y in ((-4.0, 0), (4.0, 0), (0, 4.0))
        ],
    ),
    material="black plastic shell, gold-plated pins",
    colour="#121213",
    finish="satin",
    standard="xlr3-male-panel",
    refs=[("REAR_D", "circles and pins"), ("DJR3", "both sockets"), ("IOSP", "on the board")],
    build=["Black round shell with a deep bowl.", "Three pins inside."],
    unknown=["depth of the bowl"],
)
P.part(
    "combo",
    "MIC 1 combo socket (XLR and 6.35 mm)",
    "socket",
    dict(dia=rd(24.0, "F2323"), protrude=d(6.0, "top view", tol=0.5)),
    look=dict(type="socket", style="combo"),
    dims=dict(ring_dia=rd(23.5, "F3120")),
    profile=dict(
        what="round black collar, face with a cross-shaped opening",
        c="drw",
        src="REAR_D",
        tol=0.6,
        solids=[
            dict(rz=[[0, 0], [12, 0], [12, 1.0], [11.75, 5.4], [11.2, 6.0], [9.6, 6.0], [9.4, 4.0], [0, 4.0]]),
            dict(cyl=[6.6, 0.05], at=[0, 0, 4.0], colour="#030303"),
        ]
        + [
            dict(cyl=[3.4, 0.06], at=[4.2 * math.sin(math.radians(a)), -4.2 * math.cos(math.radians(a)), 4.0], colour="#030303")
            for a in (90, 180, 270)
        ]
        + [dict(box=[5, 1.6, 0.6], at=[0, -10.6, 5.6], metal=True, colour="#9a9a98")],
    ),
    material="black plastic",
    colour="#141415",
    finish="satin",
    standard="xlr-combo-panel",
    refs=[("REAR_D", "circles, cross and latch"), ("DJR2", "close up"), ("IOSP", "on the board")],
    detail=["The socket maker's name is moulded into its face: leave it blank."],
    build=["Collar 6 mm out of the wall.", "Recessed face with a clover-shaped opening and the latch above."],
    unknown=["depth of the face"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=rd(10.5, "F2307"), protrude=d(6.8, "top view", tol=0.3)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(bush_dia=rd(10.0, "F2599"), barrel_dia=rd(8.3, "F2597"), insert_dia=rd(6.0, "F2593")),
    profile=dict(
        what="bush, metal barrel, coloured insert",
        c="drw",
        src="REAR_D",
        tol=0.3,
        solids=[
            dict(cyl=[10.5, 1.4], bevel=0.3, colour="#141415"),
            dict(cyl=[8.3, 5.4], at=[0, 0, 1.4], bevel=0.2, metal=True, colour="#d0d0cd"),
            dict(cyl=[6.6, 0.12], at=[0, 0, 6.76], colour="#e9e9e6"),
            dict(cyl=[3.2, 0.15], at=[0, 0, 6.76], colour="#050505"),
        ],
    ),
    material="nickel barrel, plastic insert",
    colour="L white, R red",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("REAR_D", "four circles"), ("DJR2", "all pairs"), ("IOSP", "on the board")],
    detail=["The insert is white for L and red for R."],
    build=["Black bush, metal barrel, coloured ring, pin hole."],
    unknown=["depth of the pin hole"],
)
P.part(
    "rca_red",
    "RCA socket, red",
    "socket",
    dict(dia=rd(10.5, "F2308"), protrude=d(6.8, "top view", tol=0.3)),
    look=dict(type="socket", style="rca_red"),
    dims=dict(bush_dia=rd(10.0, "F2600"), barrel_dia=rd(8.3, "F2598"), insert_dia=rd(6.0, "F2596")),
    profile=dict(
        what="bush, metal barrel, coloured insert",
        c="drw",
        src="REAR_D",
        tol=0.3,
        solids=[
            dict(cyl=[10.5, 1.4], bevel=0.3, colour="#141415"),
            dict(cyl=[8.3, 5.4], at=[0, 0, 1.4], bevel=0.2, metal=True, colour="#d0d0cd"),
            dict(cyl=[6.6, 0.12], at=[0, 0, 6.76], colour="#d61f3a"),
            dict(cyl=[3.2, 0.15], at=[0, 0, 6.76], colour="#050505"),
        ],
    ),
    material="nickel barrel, plastic insert",
    colour="#d61f3a insert",
    finish="nickel",
    standard="rca-panel-jack",
    same_as="rca",
    refs=[("REAR_D", "four circles"), ("DJR2", "all pairs"), ("IOSP", "on the board")],
    build=["As the white one with a red insert."],
    unknown=["depth of the pin hole"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rd(12.5, "outer frame", 0.3), hgt=rd(11.0, "outer frame", 0.3), protrude=est(0.3, "nearly level with the wall", 0.3)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(shell_w=est(8.5, "USB-B standard opening", 0.3), shell_h=est(7.8, "USB-B standard opening", 0.3)),
    profile=dict(
        what="metal frame, dark opening, tongue",
        c="drw",
        src="REAR_D",
        tol=0.4,
        solids=[
            dict(box=[12.5, 11.0, 0.3], r=0.3, metal=True, colour="#bdbdb9"),
            dict(
                xy=poly([(-4.4, 4.0), (4.4, 4.0), (4.4, -2.0), (2.6, -4.0), (-2.6, -4.0), (-4.4, -2.0)]), h=0.34, colour="#070707"
            ),
            dict(box=[5.6, 3.2, 0.4], colour="#d9d6cf"),
        ],
    ),
    material="steel shell, light tongue",
    colour="#bdbdb9",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REAR_D", "frame, shell, tongue"), ("DJR3", "close up"), ("REAR", "straight on")],
    build=["Use the shared USB-B socket."],
    unknown=["set-back"],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=rd(9.2, "block", 0.3), hgt=rd(11.3, "block", 0.3), protrude=est(0.3, "nearly level with the wall", 0.3)),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(hole_dia=rd(6.0, "F2732"), pin_dia=rd(3.0, "inner circle, the pin itself is thinner", 0.5)),
    profile=dict(
        what="black block, round hole, pin",
        c="drw",
        src="REAR_D",
        tol=0.4,
        solids=[
            dict(box=[9.2, 11.3, 0.3], r=0.3),
            dict(cyl=[6.0, 0.34], at=[0, -1.0, 0], colour="#020202"),
            dict(cyl=[2.0, 0.45], at=[0, -1.0, 0], metal=True, colour="#c9c4b6"),
        ],
    ),
    material="black plastic",
    colour="#161617",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("REAR_D", "block and circles"), ("DJR3", "close up")],
    build=["Black block with a round hole and a metal pin."],
    unknown=["size of the pin"],
)
P.part(
    "power_key",
    "Power key with its frame",
    "switch",
    dict(w=rd(21.5, "frame", 0.4), hgt=rd(18.0, "frame", 0.4), protrude=d(7.0, "top view: key out", tol=0.6)),
    look=dict(type="switch", style="power"),
    dims=dict(
        key_w=rd(17.0, "key", 0.3),
        key_h=rd(13.0, "key", 0.3),
        key_r=rd(1.5, "key corners", 0.5),
        frame_protrude=d(3.5, "top view: frame", tol=0.5),
    ),
    profile=dict(
        what="bevelled frame, block key",
        c="drw",
        src="REAR_D",
        tol=0.5,
        solids=[
            dict(inset=[[0, 0], [0.3, 1.0], [1.4, 3.5]], w=21.5, d=18.0, r=0.8),
            dict(box=[17.6, 13.6, 4], at=[0, 0, 0.5], r=1.6, cut=True),
            dict(box=[17.0, 13.0, 6.5], at=[0, 0, 0.5], r=1.5, bevel=0.6, colour="#1c1c1e"),
        ],
    ),
    material="black plastic",
    colour="#121213",
    finish="satin; the frame is a little glossy",
    motion=dict(kind="push and lock", axis="y", travel_mm=d(3.5, "key out 7 mm, frame 3.5 mm", tol=1)),
    refs=[("REAR_D", "frame and key"), ("DJR3", "close up"), ("REAR", "straight on"), ("PARTS", "POWER KNOB and KNOB PROTECTOR")],
    build=["Frame with sloping sides (knob protector).", "Block key in it."],
    unknown=["how far the key goes in"],
)
P.part(
    "cable_clamp",
    "White cable clamp",
    "other",
    dict(w=rd(8.3, "plan of the clamp", 0.4), hgt=rd(17.5, "height of the clamp", 0.5), protrude=d(4.7, "top view", tol=0.6)),
    look=dict(type="other"),
    dims=dict(
        screw_from_top=photo(3.7, "REAR", "screw centre under the round top", 0.4),
        hook_h=photo(6.0, "DJR3", "lower part that stands out", 1.0),
    ),
    profile=dict(
        what="flat tongue with a round top, a hook below",
        c="photo",
        src="DJR3",
        tol=0.8,
        solids=[
            dict(xy=poly([(x, y - 4.6) for x, y in arcpts(0, 0, 4.15, -90, 90)] + [(4.15, 8.75), (-4.15, 8.75)]), h=1.0),
            dict(cyl=[5.4, 8.3], at=[-4.15, 5.6, 2.0], axis=[1, 0, 0]),
            dict(cyl=[3.4, 9], at=[-4.5, 5.6, 2.0], axis=[1, 0, 0], cut=True),
        ],
    ),
    material="nylon",
    colour="#e6e3dc",
    finish="satin white",
    refs=[("REAR_D", "outline"), ("DJR3", "close up"), ("REAR", "straight on"), ("PARTS", "CABLE CLAMP PC-1S")],
    build=["Tongue with a round top, screwed on.", "Open loop below for the cord of the adapter."],
    unknown=["exact shape of the hook"],
)
P.part(
    "lock_slot",
    "Kensington security slot",
    "socket",
    dict(w=rd(3.2, "rounded slot", 0.2), hgt=rd(7.2, "rounded slot", 0.2), recess=est(4, "usual depth", 1.5)),
    look=dict(type="socket", style="kensington"),
    profile=dict(what="dark slot", c="drw", src="REAR_D", tol=0.2, solids=[dict(box=[3.2, 7.2, 0.05], r=0.8, colour="#020202")]),
    material="opening in the wall",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_D", "slot"), ("DJR3", "slot"), ("REAR", "slot")],
    build=["Rounded slot through the wall."],
)
P.part(
    "wall_dimple",
    "Small round press mark beside the lock slot",
    "other",
    dict(dia=rd(3.0, "two circles", 0.2), h=est(0.1, "pressed mark or closed hole", 0.3)),
    look=dict(type="other"),
    material="part of the wall",
    colour="#0b0b0c",
    finish="dark ring",
    refs=[("REAR_D", "two circles"), ("DJR3", "both marks"), ("REAR", "both marks")],
    build=["Shallow round mark."],
    unknown=["whether it is a hole or a press mark"],
)
P.part(
    "ground_post",
    "SIGNAL GND post",
    "terminal",
    dict(dia=rd(8.0, "F811"), protrude=pub(11.0, "DIM")),
    look=dict(type="terminal", style="ground"),
    dims=dict(slot_w=rd(1.0, "screwdriver slot", 0.3)),
    profile=dict(
        what="knurled thumb screw with a slot",
        c="drw",
        src="REAR_D",
        tol=0.5,
        solids=[
            dict(cyl=[5.0, 4.0]),
            dict(cyl=[8.0, 7.0], at=[0, 0, 4.0], bevel=0.5),
            dict(box=[9, 1.0, 2], at=[0, 0, 10.0], cut=True),
        ],
    ),
    material="nickel-plated brass",
    colour="#c6c2b8",
    finish="bright metal, knurled side",
    refs=[
        ("REAR_D", "circle with slot"),
        ("DJR2", "close up"),
        ("DIM", "deepest part at the rear, 11.0 mm"),
        ("PARTS", "ground pin"),
    ],
    build=["Short stem, knurled head with a slot."],
    unknown=["height of the head"],
)

# ---- placement: case -------------------------------------------------------------------------------------------------------
P.place("steel_case", "body", 230.0, 127.5, 0)
P.place("top_plate", "cover", 230.0, 127.5, H - TT)
P.place("side_cover", "end_left", 10.0, 127.5, 26.0, face="left")
P.place("side_cover", "end_right", 450.0, 127.5, 26.0, face="right")
for n, x, y in (("lrear", 32.5, 23), ("rrear", 427.5, 23), ("lfront", 32.5, 232), ("rfront", 427.5, 232)):
    P.place(
        "foot",
        f"foot_{n}",
        d(x, "front view"),
        drw(y, "EXPL", "feet of the predecessor against the corners of its tray", 5),
        0,
        parent="body",
    )
TS = [
    (13.6, 5.3),
    (13.4, 82.2),
    (13.6, 170.7),
    (13.6, 250.5),
    (446.1, 4.8),
    (446.2, 98.6),
    (446.4, 170.2),
    (446.4, 249.9),
    (132.6, 5.1),
    (327.3, 4.9),
    (130.4, 250.5),
    (329.5, 249.9),
    (155.1, 134.5),
    (304.7, 134.5),
    (183.4, 27.2),
    (276.4, 27.2),
    (183.4, 160.4),
    (276.4, 160.4),
    (202.9, 92.7),
    (257.0, 92.7),
]
for i, (x, y) in enumerate(TS):
    P.place(
        "top_screw",
        f"top_screw_{i + 1}",
        photo(x, "FLAT", "middle of the head", 0.3),
        photo(y, "FLAT", "middle of the head", 0.3),
        H,
        parent="cover",
        face="top",
    )
FS = [
    (20.6, 6.4),
    (113.9, 6.0),
    (213.4, 6.1),
    (312.9, 5.8),
    (386.3, 5.9),
    (438.4, 5.9),
    (130.3, 39.5),
    (329.5, 39.6),
    (68.1, 15.6),
    (388.9, 15.3),
]
for i, (x, z) in enumerate(FS):
    P.place(
        "wall_screw",
        f"front_screw_{i + 1}",
        photo(x, "FRONT", "front laid flat on 98 printed dots", 0.3),
        D,
        photo(z, "FRONT", "front laid flat on 98 printed dots", 0.3),
        parent="body",
        face="front",
    )
RS = [
    (425.1, 16.0),
    (427.4, 6.6),
    (327.5, 40.1),
    (336.1, 6.1),
    (343.4, 15.8),
    (329.1, 15.9),
    (372.5, 25.9),
    (263.6, 6.0),
    (252.4, 36.5),
    (233.4, 11.4),
    (225.9, 36.5),
    (207.1, 11.5),
    (171.6, 24.5),
    (163.6, 6.2),
    (142.2, 24.5),
    (131.9, 40.1),
    (110.7, 24.5),
    (79.1, 24.6),
    (63.7, 5.9),
    (42.1, 5.7),
    (38.4, 37.4),
    (18.7, 13.6),
]
for i, (x, z) in enumerate(RS):
    P.place(
        "wall_screw",
        f"rear_screw_{i + 1}",
        photo(x, "REAR", "rear laid flat on its lettering; the same on a second picture", 0.3),
        0,
        photo(z, "REAR", "rear laid flat on its lettering; the same on a second picture", 0.3),
        parent="body",
        face="rear",
    )
P.place(
    "wall_screw",
    "clamp_screw",
    photo(408.0, "REAR", "rear laid flat", 0.3),
    -1.0,
    photo(40.9, "REAR", "rear laid flat", 0.3),
    parent="rear.clamp",
    face="rear",
)
for s, x, q, fc in (("left", 10.0, -1, "left"), ("right", 450.0, 1, "right")):
    for i, (a, b) in enumerate(HO):
        P.place("cover_screw", f"end_{s}_screw_{i + 1}", x + q * 4.0, 127.5 + a, 26.0 + b, parent=f"end_{s}", face=fc)
    for i, a in enumerate((-52.7, 52.7)):
        P.place(
            "cover_screw",
            f"end_{s}_screw_{i + 5}",
            x + q * 3.0,
            photo(127.5 + a, "AFR", "in the innermost slot", 0.8),
            photo(26.0, "SCOVER", "the parts photo puts it 0 to 2 mm above the middle", 1.5),
            parent=f"end_{s}",
            face=fc,
        )

# ---- placement: decks -----------------------------------------------------------------------------------------------------
pt = lambda x, y: (d(x, "plan"), d(y, "plan"))


def ring(cx, cy, Q=T, r0=7.5, r1=10.6, inv=False):  # printed dots round a knob
    return sorted(
        {
            (round(f["x"], 2), round(f["y"], 2), round(f["w"], 2))
            for f in Q.F.values()
            if f["kind"] == "circle"
            and 0.6 < f["w"] < 1.4
            and r0 < math.hypot(f["x"] - cx, f["y"] - cy) < r1
            and f.get("fill") not in (None, "#ffffff")
        }
    )


def dotring(cx, cy, src="DIM", face="top", Q=T, r0=7.5, r1=10.6):
    q = ring(cx, cy, Q, r0, r1)
    for size in sorted({w for *_, w in q}):
        L = [[x, y] for x, y, w in q if w == size]
        P.print(
            "printed_dots",
            [min(a for a, _ in L) - 0.4, min(b for _, b in L) - 0.4, max(a for a, _ in L) + 0.4, max(b for _, b in L) + 0.4],
            src,
            face=face,
            points=L,
            dot_mm=size,
            color=LEG,
        )
    return len(q)


sc = lambda n, r=9.0, c=True: dict(dots=n, r_mm=r, centre_mark=c)


def say(t, x0, y0, x1, y1, src="DIM", face="top", color=LEG, **kw):
    P.text(t, [x0, y0, x1, y1], src, face=face, color=color, **kw)


def band(x0, y0, x1, y1, src="DIM", face="top", **kw):
    kw.setdefault("corner_r", 0.5)
    P.print(
        "printed_line",
        [x0, y0, x1, y1],
        src,
        face=face,
        color=LEG,
        line_mm=round(min(x1 - x0, abs(y1 - y0)), 2),
        note="white field behind dark letters",
        **kw,
    )


def tag(t, x0, y0, x1, y1, box, **kw):
    band(*box, **kw)
    say(t, x0, y0, x1, y1, color="#121213", **kw)


def line(*p, w=0.4, src="DIM", face="top", **kw):
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in p) - w / 2,
            min(min(q[1], q[3]) for q in p) - w / 2,
            max(max(q[0], q[2]) for q in p) + w / 2,
            max(max(q[1], q[3]) for q in p) + w / 2,
        ],
        src,
        face=face,
        points=[list(q) for q in p],
        line_mm=w,
        color=LEG,
        **kw,
    )


def frame(x0, y0, x1, y1, r=1.9, w=0.4, src="DIM", face="top", **kw):
    P.print("printed_frame", [x0, y0, x1, y1], src, face=face, line_mm=w, corner_r=r, color=LEG, **kw)


for s, dx, n1, n3, fx in (("deck_left", 0.0, 1, 3, "FX1"), ("deck_right", 260.0, 2, 4, "FX2")):
    X = lambda v: round(v + dx, 2)
    L = lambda *b: (X(b[0]), b[1], X(b[2]), b[3])
    for i, x in enumerate((55, 85, 115)):
        P.put(
            "knob",
            f"{s}.fx{i + 1}",
            pt(X(x), 30.5),
            s,
            f"{fx} parameter {i + 1}",
            label=["MIN", "MAX"][0],
            scale=sc(9),
            manual_ref="FX",
        )
        P.put("key_fx_on", f"{s}.fx{i + 1}_on", pt(X(x), 46.0), s, f"{fx} effect {i + 1} on", cap_text="ON", manual_ref="FX")
        dotring(X(x), 30.5)
        say("MIN", *L(x - 8.7, 37.59, x - 4.08, 39.56))
        say("MAX", *L(x + 4.08, 37.59, x + 9.37, 39.56))
        say("ON", *L(x - 3.1, 44.87, x + 3.1, 47.12), on=f"{s}.fx{i + 1}_on")
    P.put("encoder_beats", f"{s}.beats", pt(X(145), 30.5), s, f"{fx} beats", label="BEATS", sublabel="V.FX SEL.")
    say("BEATS", *L(138.78, 40.61, 151.81, 42.87))
    tag("V.FX SEL.", *L(136.58, 44.3, 153.95, 46.56), L(135.48, 43.59, 155.02, 47.09))
    for i, (x, t, p) in enumerate(((55, "3", "framed"), (75, "1", "plain"), (95, "2", "plain"), (115, "4", "framed"))):
        P.put(f"key_assign_{p}", f"{s}.assign_{t}", pt(X(x), 61.0), s, f"{fx} to channel {t}", cap_text=t)
        say(
            t,
            *L(x - (0.6 if t == "1" else 1.6), 59.87, x + (0.6 if t == "1" else 1.6), 62.12),
            on=f"{s}.assign_{t}",
            color=LEG if p == "framed" else "#2a2a2b",
        )
    P.place("assign_field", f"{s}.assign_field", X(85), 60.9, H, parent="cover")
    say("CH", *L(122.18, 58.11, 127.2, 60.36))
    say("ASSIGN", *L(122.17, 61.49, 136.44, 63.75))
    P.put("key_tap", f"{s}.tap", pt(X(145), 59.5), s, f"{fx} tap tempo", cap_text="TAP")
    say("TAP", *L(140.9, 58.4, 149.1, 60.65), on=f"{s}.tap")
    frame(*L(43.03, 13.96, 157.02, 69.06), title=fx)
    line(L(43.0, 18.5, 157.0, 18.5), w=0.35)
    say(fx, *(L(96.0, 15.05, 104.06, 17.58) if dx == 0 else (355.5, 15.05, 364.5, 17.58)))
    for i, x, t in (("loop_in", 55, "IN"), ("loop_out", 85, "OUT"), ("auto_loop", 130, "AUTO LOOP")):
        P.put(
            "key_loop",
            f"{s}.{i}",
            pt(X(x), 76.0),
            s,
            t.capitalize() + (" point" if len(t) < 4 else ""),
            cap_text=t,
            sublabel="ROLL" if i == "auto_loop" else None,
        )
    say("IN", *L(52.7, 74.87, 57.3, 77.12), on=f"{s}.loop_in")
    say("OUT", *L(80.4, 74.87, 89.7, 77.12), on=f"{s}.loop_out")
    say("AUTO", *L(125.0, 73.9, 135.1, 75.85), on=f"{s}.auto_loop")
    say("LOOP", *L(125.0, 76.2, 135.1, 78.15), on=f"{s}.auto_loop")
    tag("ROLL", *L(125.13, 82.02, 134.88, 84.28), L(124.24, 81.34, 135.74, 84.84))
    P.put("key_minus", f"{s}.loop_minus", pt(X(108.25), 76.0), s, "Loop shorter", cap_text="−")
    P.put("key_plus", f"{s}.loop_plus", pt(X(151.75), 76.0), s, "Loop longer", cap_text="+")
    say("−", *L(107.37, 75.67, 110.12, 76.29), on=f"{s}.loop_minus")
    say("+", *L(150.0, 74.76, 152.76, 77.23), on=f"{s}.loop_plus")
    line(L(112.6, 75.96, 119.4, 75.96), L(140.7, 75.96, 147.4, 75.96), w=0.35)
    for i, x in enumerate((55, 85, 115, 145)):
        P.put("key_hotcue", f"{s}.hot_cue_{i + 1}", pt(X(x), 91.5), s, f"Hot cue {i + 1}", cap_text=str(i + 1))
        say(str(i + 1), *L(x - (0.6 if i == 0 else 1.7), 90.4, x + (0.6 if i == 0 else 1.7), 92.65), on=f"{s}.hot_cue_{i + 1}")
    line(
        L(65.6, 91.5, 74.4, 91.5),
        L(95.6, 91.5, 104.4, 91.5),
        L(125.6, 91.5, 134.4, 91.5),
        L(145.0, 96.6, 145.0, 101.4),
        L(117.7, 105.5, 140.9, 105.5),
        w=0.35,
    )
    P.put("key_deck_plain", f"{s}.deck_{n1}", pt(X(55), 107.0), s, f"Deck {n1}", cap_text=str(n1))
    P.put("key_deck_framed", f"{s}.deck_{n3}", pt(X(55), 122.0), s, f"Deck {n3}", cap_text=str(n3), label="DECK")
    P.place("deck_oval", f"{s}.deck_oval", X(55), 114.5, H, parent="cover")
    say(str(n1), *L(54.4 if n1 == 1 else 53.4, 105.87, 55.6 if n1 == 1 else 56.6, 108.12), on=f"{s}.deck_{n1}", color="#2a2a2b")
    say(str(n3), *L(53.4, 120.87, 56.6, 123.12), on=f"{s}.deck_{n3}")
    say("DECK", *L(50.3, 130.02, 60.54, 132.28))
    P.put("key_shift", f"{s}.shift", pt(X(85), 107.0), s, "Shift", cap_text="SHIFT", sublabel="DELETE")
    say("SHIFT", *L(78.0, 105.73, 92.0, 107.98), on=f"{s}.shift", color="#2a2a2b")
    say("DELETE", *L(77.55, 112.6, 92.73, 114.86))
    P.put("key_black", f"{s}.sample", pt(X(145), 105.5), s, "Hot cue / sample", label="SAMPLE")
    P.put("led_small", f"{s}.sample_led", pt(X(115), 107.9), s, "Sample mode", light=GRN)
    say("HOT CUE", *L(117.96, 102.02, 133.91, 104.28))
    say("SAMPLE", *L(118.07, 106.63, 133.79, 108.89))
    P.put("key_small", f"{s}.censor", pt(X(145), 123.6), s, "Censor", label="CENSOR", sublabel="SLIP")
    say("CENSOR", *L(137.36, 115.69, 152.92, 117.94))
    tag("SLIP", *L(140.94, 129.77, 149.33, 132.03), L(139.99, 129.16, 149.99, 132.66))
    P.put("jog_rim", f"{s}.jog", pt(X(100), 173.5), s, "Jog wheel")
    P.place("jog_disc", f"{s}.jog_disc", X(100), 173.5, float(H) + 14.4, parent=f"{s}.jog")
    P.put("key_small", f"{s}.vinyl", pt(X(145), 222.5), s, "Vinyl mode", label="VINYL")
    say("VINYL", *L(150.48, 221.47, 159.46, 223.72))
    P.put("key_sync", f"{s}.sync", pt(X(55), 240.5), s, "Sync", cap_text="SYNC", sublabel="OFF")
    say("SYNC", *L(49.0, 239.4, 61.0, 241.65), on=f"{s}.sync")
    tag("OFF", *L(51.27, 247.4, 58.68, 249.65), L(48.83, 246.76, 61.08, 250.26))
    P.put("key_transport", f"{s}.cue", pt(X(87), 240.5), s, "Cue", cap_text="CUE", light=RED)
    say("CUE", *L(80.48, 239.18, 93.46, 241.86), on=f"{s}.cue")
    P.put("key_transport", f"{s}.play", pt(X(113), 240.5), s, "Play / pause", cap_icon="play_pause", light=GRN)
    P.place("pitch_bend_well", f"{s}.bend_well", X(145), 240.5, H, parent="cover")
    P.put("key_bend_minus", f"{s}.bend_minus", pt(X(138.7), 240.5), s, "Pitch bend down", cap_text="−", label="PITCH BEND")
    P.put("key_bend_plus", f"{s}.bend_plus", pt(X(151.3), 240.5), s, "Pitch bend up", cap_text="+", label="PITCH BEND")
    say("PITCH BEND", *L(133.68, 229.48, 156.35, 231.74))
    say("−", *L(137.35, 240.17, 140.11, 240.79), on=f"{s}.bend_minus")
    say("+", *L(149.96, 239.26, 152.72, 241.73), on=f"{s}.bend_plus")
    for a, b, o in ((135.06, 142.99, -1), (147.01, 154.94, 1)):
        band(*L(a, 249.19, b, 252.69))
        m = (a + b) / 2
        P.print(
            "printed_icon",
            list(L(m - 2.3, 249.86, m + 2.3, 252.01)),
            "DIM",
            icon="double arrow",
            outlines=[[[X(m + o * q), 249.86], [X(m + o * (q + 2.3)), 250.93], [X(m + o * q), 252.01]] for q in (-2.3, 0)],
            color="#121213",
        )
    # pitch strip and KEY LOCK stand near the outer edge
    px = 26.5 if dx == 0 else 433.5
    ms = lambda v: round(px + (v - 26.5), 2)
    P.put("key_small", f"{s}.key_lock", pt(px, 155.5), s, "Key lock", cap_icon="note", label="KEY LOCK", sublabel="RANGE")
    say("KEY LOCK", ms(17.29), 147.68, ms(35.8), 149.94)
    tag("RANGE", ms(19.79), 161.93, ms(33.3), 164.19, (ms(18.88), 161.3, ms(34.2), 164.79))
    P.print(
        "printed_icon",
        [ms(24.9), 153.04, ms(28.89), 157.73],
        "DIM",
        icon="musical note",
        outlines=[
            [
                [round(ms(26.0) + 1.1 * math.cos(math.radians(t)), 2), round(156.8 + 0.85 * math.sin(math.radians(t)), 2)]
                for t in range(0, 360, 30)
            ],
            [[ms(26.65), 153.04], [ms(27.1), 153.04], [ms(27.1), 156.8], [ms(26.65), 156.8]],
            [[ms(27.1), 153.04], [ms(28.6), 154.6], [ms(28.89), 155.9], [ms(28.2), 155.0], [ms(27.1), 154.4]],
        ],
        color=LEG,
        on=f"{s}.key_lock",
    )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        pt(px, 209.0),
        s,
        "Pitch slider",
        slot=dict(x=px, y0=175.2, y1=243.0, w=3.5),
        scale=dict(x0=ms(16.5), x1=ms(36.5), y0=179.0, y1=239.0, ticks=11, major_every=5),
    )
    ox = lambda v: v if dx == 0 else round(460 - v, 2)
    sg = (lambda a, b: (a, b)) if dx == 0 else (lambda a, b: (ox(b), ox(a)))
    a, b = sg(37.74, 39.84)
    say("−", a, 176.45, b, 176.84)
    a, b = sg(37.83, 39.74)
    say("0", a, 207.98, b, 210.2)
    a, b = sg(37.39, 39.91)
    say("+", a, 240.44, b, 242.76)

# ---- placement: MIC strip (left) and MASTER / BOOTH strip (right) ------------------------------------------------------------
frame(13.99, 13.97, 38.99, 144.19)
tag("MIC", 22.29, 15.05, 31.18, 17.58, (13.97, 13.96, 38.99, 18.76))
for y, n in ((43.5, 1), (70.5, 2)):
    P.put("knob_grey", f"mic.level_{n}", pt(26.5, y), "mic", f"Microphone {n} level", label=f"MIC{n} LEVEL", scale=sc(9))
    dotring(26.5, y)
    say("-16", 18.08, y + 6.9, 22.59, y + 8.87)
    say("-60", 30.01, y + 6.9, 35.06, y + 8.87)
say("MIC1", 22.74, 53.15, 30.14, 55.4)
say("LEVEL", 20.44, 56.32, 32.65, 58.58)
say("MIC2", 21.99, 80.14, 31.04, 82.4)
say("LEVEL", 20.44, 83.32, 32.65, 85.58)
for y, i, t in ((93.5, "on", "MIC ON"), (133.5, "echo", "ECHO ON")):
    for x, n in ((20, 1), (33, 2)):
        P.put(
            "key_assign_framed",
            f"mic.{i}_{n}",
            pt(x, y),
            "mic",
            f"{t.capitalize()}, microphone {n}",
            cap_text=str(n),
            label=t,
            light="#ff2432",
        )
        say(str(n), x - (0.6 if n == 1 else 1.6), y - 1.12, x + (0.6 if n == 1 else 1.6), y + 1.12, on=f"mic.{i}_{n}")
say("MIC ON", 20.34, 99.17, 32.75, 101.42)
say("ECHO ON", 18.36, 139.09, 34.73, 141.34)
P.put("key_assign_framed", "mic.ducking", pt(26.5, 113.5), "mic", "Ducking", label="DUCKING", sublabel="POST")
say("DUCKING", 18.35, 105.5, 34.74, 107.75)
tag("POST", 21.42, 119.75, 31.66, 122.01, (20.8, 119.09, 32.29, 122.59))
frame(420.97, 13.97, 445.97, 129.22)
tag("MASTER", 424.71, 15.05, 442.63, 17.58, (420.95, 13.96, 445.97, 18.76))
tag("BOOTH", 426.45, 67.72, 440.72, 70.26, (421.07, 66.49, 445.84, 71.49))
P.put("knob_master", "master.level", pt(433.5, 44.0), "master", "Master level", label="LEVEL", scale=sc(9, 10.5))
dotring(433.5, 44.0, r1=11.5)
say("-∞", 424.52, 52.4, 429.2, 53.95)
say("0", 439.12, 52.22, 441.17, 54.19)
say("LEVEL", 427.4, 54.8, 439.6, 57.05)
P.put("knob_grey", "booth.level", pt(433.5, 84.0), "booth", "Booth level", label="LEVEL", scale=sc(9))
dotring(433.5, 84.0)
say("-∞", 424.41, 91.4, 429.08, 92.98)
say("0", 438.86, 91.01, 440.9, 92.98)
say("LEVEL", 427.4, 93.8, 439.6, 96.05)
P.put("selector", "booth.assign", pt(433.5, 114.0), "booth", "Booth source", label="ASSIGN")
say("ASSIGN", 426.3, 121.96, 440.6, 124.2)
for t, *b in (
    ("CH3", 421.7, 107.0, 426.3, 109.0),
    ("CH1", 426.1, 103.7, 429.8, 105.7),
    ("CH2", 431.1, 102.2, 435.9, 104.2),
    ("CH4", 436.9, 103.7, 441.5, 105.7),
    ("MAS.", 439.4, 107.0, 445.05, 109.09),
):
    say(t, *b)
line(
    (427.4, 110.4, 428.3, 110.9),
    (429.4, 107.2, 430.4, 108.7),
    (433.5, 105.0, 433.5, 107.3),
    (437.5, 107.2, 436.6, 108.7),
    (440.0, 110.4, 438.9, 111.0),
    w=0.45,
)

# ---- placement: mixer -----------------------------------------------------------------------------------------------------
for c, x, st, pl in ((3, 172, 4, "framed"), (1, 195, 2, "plain"), (2, 265, 2, "plain"), (4, 288, 4, "framed")):
    P.put("selector", f"mixer.input_{c}", pt(x, 30.5), "mixer", f"Input, channel {c}", label=f"CH{c}", steps=st)
    say(
        f"CH{c}",
        *{
            3: (166.13, 38.74, 177.6, 41.41),
            1: (190.4, 38.74, 199.41, 41.4),
            2: (259.26, 38.74, 270.71, 41.41),
            4: (282.22, 38.74, 293.75, 41.41),
        }[c],
    )
    P.put("knob_level", f"mixer.level_{c}", pt(x, 52.5), "mixer", f"Level, channel {c}", label="LEVEL", scale=sc(9))
    dotring(x, 52.5)
    say("-∞", x - 8.95, 59.25, x - 4.28, 60.82)
    say("+20", x + 4.16, 58.85, x + 9.17, 60.83)
    say("LEVEL", x - 5.91, 61.88, x + 6.3, 64.14)
    for i, y, t in (("hi", 78.5, "HI"), ("mid", 106.5, "MID"), ("low", 134.5, "LOW")):
        P.put("knob", f"mixer.{i}_{c}", pt(x, y), "mixer", f"{t}, channel {c}", label=t, scale=sc(11))
        dotring(x, y)
        v = 0.19 if i == "low" else 0
        say("-∞", x - 8.95 + v, y + 7.0 - (0.18 if v else 0), x - 4.28 + v, y + 8.6 - (0.18 if v else 0))
        say(
            "+6" if v else "+10",
            x + (4.82 if v else 4.63),
            y + 6.62 - (0.18 if v else 0),
            x + (8.17 if v else 9.09),
            y + 8.6 - (0.18 if v else 0),
        )
    say("HI", x - 1.65, 87.23, x + 1.54, 89.47)
    say("MID", x - 3.02, 115.31, x + 3.31, 117.57)
    say("LOW", x - 3.31, 143.36, x + 4.2, 145.61)
    P.put(f"key_cue_{pl}", f"mixer.cue_{c}", pt(x, 152.0), "mixer", f"Headphones cue, channel {c}", cap_text="CUE")
    say("CUE", x - 4.56, 150.81, x + 4.55, 153.07, on=f"mixer.cue_{c}", color=LEG if pl == "framed" else "#2a2a2b")
for t, *b in (
    ("LN1", 166.5, 18.32, 170.44, 20.3),
    ("LN2", 172.75, 18.32, 177.17, 20.3),
    ("LN1", 188.97, 18.32, 192.91, 20.3),
    ("PC", 196.21, 18.32, 199.16, 20.3),
    ("LN2", 259.48, 18.32, 263.89, 20.3),
    ("PC", 267.11, 18.32, 270.05, 20.3),
    ("LN1", 282.48, 18.32, 286.42, 20.3),
    ("LN2", 288.48, 18.32, 292.89, 20.3),
    ("LN3", 162.53, 21.33, 166.95, 23.31),
    ("PC", 177.99, 21.33, 180.94, 23.31),
    ("LN4", 278.89, 21.33, 283.33, 23.31),
    ("PC", 294.02, 21.33, 296.97, 23.31),
):
    say(t, *b)
for x in (172, 288):
    line(
        (x - 5.95, 24.55, x - 4.5, 26.0),
        (x - 2.1, 22.2, x - 1.6, 24.4),
        (x + 2.1, 22.2, x + 1.6, 24.4),
        (x + 5.95, 24.55, x + 4.5, 26.0),
        w=0.45,
    )
for x in (195, 265):
    line((x - 2.1, 22.2, x - 1.6, 24.4), (x + 2.1, 22.2, x + 1.6, 24.4), w=0.45)
for x in (183.57, 276.4):
    line(
        *[(x - 0.46, round(31.38 + 1.75 * i, 2), x + 0.46, round(31.38 + 1.75 * i, 2)) for i in range(72)],
        w=0.5,
        note="row of short strokes between two channels",
    )
P.brand([200.49, 9.54, 259.49, 13.98], "DIM", "maker name")
P.brand([203.68, 21.24, 255.91, 24.15], "DIM", "model name")
P.brand([218.5, 219.6, 241.8, 225.4], "DIM", "partner software logo")
frame(206.0, 33.65, 253.93, 69.59)
for x, n in ((217.5, 1), (242.5, 2)):
    P.put("knob_filter", f"mixer.filter_{n}", pt(x, 47.0), "mixer", f'Filter {("CH1/CH3", "CH2/CH4")[n - 1]}', scale=sc(9))
    dotring(x, 47.0)
    P.put("key_fx_on", f"mixer.filter_on_{n}", pt(x, 63.0), "mixer", f"Filter {n} on", cap_text="ON")
    say("ON", x - 3.38, 61.77, x + 2.81, 64.03, on=f"mixer.filter_on_{n}")
for i, x, y, t, b in (
    ("load_l", 217.0, 80.75, "LOAD", (210.4, 74.6, 222.4, 76.85)),
    ("load_r", 243.0, 80.75, "LOAD", (237.6, 74.6, 249.6, 76.85)),
    ("back", 217.0, 104.25, "BACK", (210.0, 108.0, 222.6, 110.25)),
    ("fwd", 243.0, 104.25, "FWD", (240.6, 108.0, 249.9, 110.25)),
):
    P.put(
        "key_" + i,
        f"mixer.{i}",
        pt(x, y),
        "mixer",
        {"load_l": "Load to the left deck", "load_r": "Load to the right deck", "back": "Back", "fwd": "Forward"}[i],
        cap_text=t,
    )
    say(t, *b, on=f"mixer.{i}")
for x0, x1, o, i in ((209.91, 213.24, -1, "load_l"), (246.67, 250.0, 1, "load_r")):
    P.print(
        "printed_icon",
        [x0, 78.37, x1, 80.63],
        "DIM",
        icon="arrow",
        outline=[[x0 if o > 0 else x1, 78.37], [x1 if o > 0 else x0, 79.5], [x0 if o > 0 else x1, 80.63]],
        color=LEG,
        on=f"mixer.{i}",
    )
P.place("browse_ring", "mixer.browse_ring", 230.0, 92.5, float(H) - 1.0, parent="cover")
P.put("encoder_browse", "mixer.browse", pt(230.0, 92.5), "mixer", "Browse, press to select", ring_light=GRN)
for x, t, b in (
    (211.25, "PANEL", (205.51, 216.94)),
    (223.75, "VIEW", (219.37, 228.16)),
    (236.25, "AREA", (231.18, 241.83)),
    (248.75, "LIST", (245.09, 253.33)),
):
    P.put("key_black", f"mixer.{t.lower()}", pt(x, 122.0), "mixer", t.capitalize(), label=t)
    say(t, b[0], 128.19, b[1], 130.45)
frame(206.0, 132.58, 254.0, 149.7)
P.put("key_xflink", "mixer.xf_link", pt(230.0, 139.0), "mixer", "Crossfader link", cap_text="X-F LINK", sublabel="V.TRANS NEXT")
say("X-F LINK", 223.4, 137.9, 236.6, 140.15, on="mixer.xf_link")
tag("V.TRANS NEXT", 218.12, 145.54, 241.96, 147.8, (217.23, 144.84, 242.82, 148.34))
P.put("led_link", "mixer.led_audio", pt(217.5, 139.0), "mixer", "Crossfader link: audio", label="AUDIO", light="#ff5a2a")
P.put("led_link", "mixer.led_video", pt(242.5, 139.0), "mixer", "Crossfader link: video", label="VIDEO", light="#ff5a2a")
say("AUDIO", 207.32, 138.01, 215.55, 140.26)
say("VIDEO", 244.42, 138.01, 253.05, 140.26)
line((218.7, 139.0, 221.9, 139.0), (238.1, 139.0, 241.3, 139.0), w=0.35)
P.put("switch_meter", "mixer.meter_source", pt(230.0, 158.5), "mixer", "Meter source", label="CH3/4")
say("CH3/4", 224.26, 151.46, 235.48, 153.43)
say("CH1/2", 211.45, 153.78, 221.28, 155.76)
say("MASTER", 238.82, 153.73, 250.84, 155.76)
P.print(
    "printed_dots",
    [225.6, 154.5, 234.4, 155.3],
    "DIM",
    points=[[226.0, 154.9], [230.0, 154.9], [234.0, 154.9]],
    dot_mm=0.7,
    color=LEG,
)
line(
    (222.1, 154.9, 225.1, 154.9),
    (234.9, 154.9, 237.9, 154.9),
    (230.0, 162.0, 230.0, 167.0),
    (224.2, 167.0, 235.8, 167.0),
    (223.2, 167.8, 223.2, 168.9),
    (236.8, 167.8, 236.8, 168.9),
    w=0.4,
    note="bracket from the switch to both meters",
)
for x, n in ((223.0, "l"), (237.0, "r")):
    P.put(
        "meter_window",
        f"mixer.meter_{n}",
        pt(x, 192.55),
        "mixer",
        f'Level meter, {"left" if n == "l" else "right"}',
        leds=dict(
            count=7,
            pitch=6.21,
            y0=173.9,
            columns=[x],
            w=3.0,
            d=6.1,
            colors=["#ff2a2a", "#ff8a14", GRN, GRN, GRN, GRN, GRN],
            shape="rect",
        ),
    )
for t, x0, y0, x1, y1 in (
    ("PEAK", 227.22, 173.77, 232.78, 175.46),
    ("+10", 227.97, 179.61, 232.03, 181.31),
    ("+6", 228.39, 185.65, 231.61, 187.34),
    ("0", 229.12, 191.67, 230.87, 193.36),
    ("-6", 228.35, 197.65, 231.65, 199.34),
    ("-10", 227.87, 203.65, 232.12, 205.34),
    ("-20", 227.31, 209.65, 232.69, 211.34),
    ("dB", 228.31, 213.13, 231.68, 214.82),
):
    say(t, x0, y0, x1, y1)
for x, c in ((175, 3), (205, 1), (255, 2), (285, 4)):
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        pt(x, 192.5),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=float(x), y0=166.0, y1=219.0, w=3.5),
        scale=dict(x0=x - 12.9, x1=x + 12.9, y0=170.0, y1=215.0, ticks=11, major_every=10),
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    pt(230.0, 240.5),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=240.5, x0=203.5, x1=256.5, w=3.5),
    scale=dict(x0=207.5, x1=252.5, y0=229.2, y1=251.2, ticks=11, major_every=5),
)

# ---- placement: front wall ------------------------------------------------------------------------------------------------
fp = lambda x, z: (d(x, "front view"), d(z, "front view"))
fs = lambda t, *b, **k: say(t, *b, face="front", **k)


def fdots(x, z, r0=8.0, r1=11.5):
    return dotring(x, z, "DIM", "front", F, r0, r1)


P.put("jack_635", "front.phones", fp(29.0, 17.75), "front", "Headphones", face="front", label="PHONES")
fs("PHONES", 21.09, 30.19, 36.69, 32.45)
for x, i, t, b in ((54.5, "level", "LEVEL", (48.4, 60.62)), (81.5, "pan", "PAN", (77.93, 85.07))):
    P.put(f"knob_front_{i}", f"front.{i}", fp(x, 17.5), "front", f"Headphones {i}", face="front", label=t)
    fs(t, b[0], 30.19, b[1], 32.45)
    fdots(x, 17.5, 7.6)
fs("-∞", 47.02, 7.42, 51.69, 9.0)
fs("+10", 57.75, 7.22, 61.66, 9.2)
fs("CUE", 72.14, 7.22, 78.52, 9.2)
fs("MASTER", 84.46, 7.22, 94.59, 9.2)
P.put("switch_2pos", "front.split_cue", fp(102.0, 16.0), "front", "Split cue", face="front", label="SPLIT CUE")
fs("SPLIT CUE", 93.9, 30.19, 109.06, 32.45)
fs("OFF", 94.62, 21.94, 101.03, 23.91)
fs("ON", 103.45, 21.94, 107.79, 23.91)
P.print(
    "printed_dots", [97.3, 20.1, 106.7, 21.1], "DIM", face="front", points=[[97.9, 20.6], [105.8, 20.6]], dot_mm=0.75, color=LEG
)


def bracket(x0, x1):
    P.print(
        "printed_path",
        [x0, 32.0, x1, 34.2],
        "DIM",
        face="front",
        points=[[x0, 32.0], [x0, 33.4], [x0 + 0.6, 34.0], [x1 - 0.6, 34.0], [x1, 33.4], [x1, 32.0]],
        line_mm=0.4,
        color=LEG,
    )


bracket(19.4, 111.2)
bracket(117.2, 182.2)
bracket(194.2, 259.2)
fs("MONITOR", 57.12, 35.86, 76.67, 38.12)
fs("MIC1 EQ", 140.61, 35.86, 157.44, 38.12)
fs("MIC2 EQ", 217.35, 35.86, 235.78, 38.12)
for m, xs in ((1, (125, 150, 175)), (2, (202, 227, 252))):
    for x, t, q in zip(xs, ("LOW", "MID", "HI"), ((-3.77, 3.74), (-3.18, 3.15), (-1.61, 1.58))):
        P.put("knob_front", f"front.mic{m}_{t.lower()}", fp(x, 17.5), "front", f"Microphone {m}, {t}", face="front", label=t)
        fs(t, x + q[0], 30.19, x + q[1], 32.44)
        fdots(x, 17.5)
        fs("-15", x - 7.57, 7.22, x - 3.65, 9.2)
        fs("+15", x + 3.46, 7.22, x + 7.34, 9.2)
P.put("knob_front", "front.mic_echo", fp(279.0, 17.5), "front", "Microphone echo", face="front", label="MIC ECHO")
fs("MIC", 275.29, 33.58, 282.66, 35.83)
fs("ECHO", 272.96, 30.19, 285.01, 32.44)
fdots(279, 17.5)
fs("MIN", 269.69, 7.22, 274.32, 9.2)
fs("MAX", 283.59, 7.22, 288.89, 9.2)
P.put("knob_front", "front.xfader_curve", fp(340.5, 17.5), "front", "Crossfader curve", face="front", label="X FADER")
fs("X FADER", 330.93, 30.19, 350.01, 32.45)
fdots(340.5, 17.5)
P.print(
    "printed_path",
    [330.99, 7.3, 335.73, 9.19],
    "DIM",
    face="front",
    points=[[331.0, 7.4], [335.7, 9.1]],
    line_mm=0.35,
    color=LEG,
    note="curve sign: two crossing lines",
)
P.print(
    "printed_path", [330.99, 7.3, 335.73, 9.19], "DIM", face="front", points=[[331.0, 9.1], [335.7, 7.4]], line_mm=0.35, color=LEG
)
P.print(
    "printed_path",
    [345.0, 7.24, 349.0, 9.2],
    "DIM",
    face="front",
    points=[[345.4, 7.24], [345.4, 9.0], [348.5, 9.0], [348.5, 7.24]],
    line_mm=0.35,
    color=LEG,
    note="curve sign: step",
)
for x, c, b in (
    (304.47, 3, (299.26, 309.62)),
    (321.47, 1, (317.04, 325.19)),
    (359.47, 2, (354.22, 364.56)),
    (376.47, 4, (371.3, 381.71)),
):
    P.put(
        "switch_3pos", f"front.assign_{c}", fp(x, 16.0), "front", f"Crossfader assign, channel {c}", face="front", label=f"CH{c}"
    )
    fs(f"CH{c}", b[0], 8.95, b[1], 11.21)
    fs("THRU", x - 3.21, 22.4, x + 3.2, 24.65)
    fs("L", x - 7.11, 20.8, x - 5.3, 22.77)
    fs("R", x + 5.5, 20.8, x + 7.55, 22.77)
    P.print(
        "printed_dots",
        [x - 4.4, 20.6, x + 4.4, 21.6],
        "DIM",
        face="front",
        points=[[round(x - 3.95, 2), 21.1], [x, 21.1], [round(x + 3.95, 2), 21.1]],
        dot_mm=0.75,
        color=LEG,
    )
P.brand([388.67, 23.3, 445.03, 27.55], "DIM", "maker name", face="front")

# ---- placement: rear wall -------------------------------------------------------------------------------------------------
rp = lambda x, z, how="rear view": (rd(x, how), rd(z, how))
rs = lambda t, *b, **k: say(t, *b, src="REAR_D", face="rear", **k)
rput = lambda p, i, x, z, n, **k: P.put(p, "rear." + i, rp(x, z), "rear", n, face="rear", **k)
rput("lock_slot", "lock", 433.4, 37.9, "Kensington security slot")
P.place("wall_dimple", "rear.dimple_1", rd(437.26, "F: circle"), 0, rd(30.69, "F: circle"), face="rear")
P.place("wall_dimple", "rear.dimple_2", rd(429.66, "F: circle"), 0, rd(30.69, "F: circle"), face="rear")
P.place("cable_clamp", "rear.clamp", rd(408.0, "outline", 0.3), 0, rd(36.0, "outline", 0.4), face="rear")
rput("dc_in", "dc_in", 412.96, 16.5, "Power in, 12 V", label="DC IN")
rput("power_key", "power", 394.0, 17.5, "Power", label="ON")
rput("usb_b", "usb", 372.8, 16.4, "USB")
rput("switch_3pos", "usb_audio", 356.1, 16.0, "USB audio", label="USB AUDIO")
rput("jack_635", "booth_r", 316.48, 17.75, "Booth out, right", label="R")
rput("jack_635", "booth_l", 297.49, 17.75, "Booth out, left", label="L")
rput("xlr_male", "master_r", 243.0, 24.0, "Master out, balanced, right", label="R")
rput("xlr_male", "master_l", 216.5, 24.0, "Master out, balanced, left", label="L")
rput("switch_2pos", "stereo_mono", 194.9, 16.0, "Stereo / mono", label="STEREO")
rput("rca_red", "rca_r", 179.01, 17.5, "Master out, unbalanced, right", label="R")
rput("rca", "rca_l", 165.02, 17.5, "Master out, unbalanced, left", label="L")
rput("ground_post", "ground", 165.02, 38.99, "Signal ground", label="SIGNAL GND")
for x, n in ((149.52, 4), (118.03, 3), (86.53, 2), (72.54, 1)):
    rput("rca", f"line{n}_l", x, 31.49, f"Line {n} in, left", label="L")
    rput("rca_red", f"line{n}_r", x, 17.5, f"Line {n} in, right", label="R")
rput("switch_2pos", "phono_4", 133.5, 16.0, "Phono / line, channel 4", label="PHONO")
rput("switch_2pos", "phono_3", 102.0, 16.0, "Phono / line, channel 3", label="PHONO")
rput("jack_635", "mic_2", 54.54, 17.75, "Microphone 2 in")
rput("combo", "mic_1", 29.05, 26.0, "Microphone 1 in")
for x0, x1, L in (
    (335.35, 380.41, [("USB", 357.46, 365.37)]),
    (279.61, 334.41, [("BOOTH", 300.19, 314.11)]),
    (172.6, 278.64, [("MASTER OUT", 216.37, 242.3)]),
    (65.97, 157.3, [("LINE4", 136.82, 146.69), ("LINE3", 104.48, 114.33), ("LINE2", 81.68, 91.49), ("LINE1", 68.1, 77.43)]),
    (13.95, 65.04, [("MIC", 53.5, 60.11), ("2", 49.0, 50.7), ("MIC", 28.5, 35.1), ("1", 24.4, 25.5)]),
):
    band(x0, 42.41, x1, 46.91, src="REAR_D", face="rear", corner_r=3.9)
    for t, a, b in L:
        num = t in "12"
        if num:
            P.print(
                "printed_line",
                [(a + b) / 2 - 2.3, 42.95, (a + b) / 2 + 2.3, 46.4],
                "REAR_D",
                face="rear",
                color="#121213",
                line_mm=3.45,
                corner_r=0.3,
                note="dark square behind the number",
            )
        rs(t, a, 43.2, b, 46.1, color=LEG if num else "#121213")
P.print("printed_icon", [348.9, 43.5, 355.8, 46.2], "REAR_D", face="rear", icon="usb sign", color="#121213")
for n in (125.85, 93.65, 79.47, 43.36):
    line((n, 42.91, n, 46.37), w=0.35, src="REAR_D", face="rear")
for x0, x1 in ((335.35, 380.41), (279.61, 334.41), (65.97, 157.3), (13.95, 65.04)):
    P.print(
        "printed_path",
        [x0, 5.0, x1, 42.4],
        "REAR_D",
        face="rear",
        points=[[x0, 42.4], [x0, 6.8], [x0 + 1.8, 5.0], [x1 - 1.8, 5.0], [x1, 6.8], [x1, 42.4]],
        line_mm=0.45,
        color=LEG,
    )
P.print(
    "printed_path",
    [158.2, 5.0, 278.64, 42.4],
    "REAR_D",
    face="rear",
    points=[
        [172.8, 42.4],
        [172.8, 31.8],
        [158.2, 31.8],
        [158.2, 6.8],
        [160.0, 5.0],
        [276.84, 5.0],
        [278.64, 6.8],
        [278.64, 42.4],
    ],
    line_mm=0.45,
    color=LEG,
    note="steps round the SIGNAL GND post",
)
line(
    (125.85, 5.0, 125.85, 42.4),
    (93.65, 5.0, 93.65, 42.4),
    (79.47, 5.0, 79.47, 42.4),
    (43.36, 5.0, 43.36, 42.4),
    w=0.45,
    src="REAR_D",
    face="rear",
)
for t, *b in (
    ("SIGNAL GND", 158.4, 44.52, 171.56, 46.92),
    ("OFF", 384.59, 44.56, 390.3, 46.75),
    ("ON", 394.99, 44.56, 399.5, 46.63),
    ("LN3/4", 358.42, 35.21, 365.8, 37.34),
    ("THRU TO PC", 353.89, 32.39, 370.53, 34.52),
    ("USB AUDIO OUT", 337.15, 27.63, 359.34, 29.76),
    ("REC OUT / MIC", 337.63, 22.46, 351.81, 24.61),
    ("CH3/4", 353.2, 22.46, 359.09, 24.59),
    ("USB AUDIO", 348.11, 8.67, 363.48, 10.81),
    ("DC12V ONLY", 408.31, 23.64, 426.18, 25.93),
    ("DC IN", 408.49, 6.66, 417.58, 9.32),
    ("(BALANCED)", 297.85, 38.33, 316.15, 40.76),
    ("(BALANCED)", 229.31, 38.33, 244.37, 40.76),
    ("(UNBALANCED)", 162.9, 28.52, 180.88, 30.95),
    ("STEREO", 195.43, 22.59, 203.31, 24.71),
    ("MONO", 187.77, 22.59, 193.63, 24.71),
    ("LINE", 126.9, 22.5, 131.12, 24.51),
    ("PHONO", 132.7, 22.45, 138.12, 24.56),
    ("LINE", 95.41, 22.5, 99.62, 24.51),
    ("PHONO", 101.21, 22.45, 106.63, 24.56),
):
    rs(t, *b)
for t, a, z in (
    ("L", 76.09, 38.64),
    ("L", 90.17, 38.64),
    ("L", 122.44, 38.64),
    ("L", 153.87, 38.64),
    ("L", 215.75, 38.59),
    ("R", 246.66, 38.55),
    ("L", 296.95, 28.81),
    ("R", 315.47, 28.81),
    ("L", 164.17, 24.68),
    ("R", 178.2, 24.64),
    ("R", 75.95, 8.17),
    ("R", 90.03, 8.17),
    ("R", 122.3, 8.17),
    ("R", 153.72, 8.17),
):
    w = 1.2 if t == "L" else 1.48
    rs(t, a, z, a + w, z + 2.22)
    m = a + w / 2
    frame(m - 1.6, z - 0.45, m + 1.6, z + 2.67, r=0.6, w=0.25, src="REAR_D", face="rear")
for x0, x1, z, ls in (
    (257.2, 264.7, 29.4, (("1:GND", 34.02), ("2:HOT", 31.98), ("3:COLD", 29.95))),
    (30.7, 38.2, 6.4, (("1:GND", 11.02), ("2:HOT", 8.98), ("3:COLD", 6.95))),
    (301.2, 312.6, 29.4, (("TIP:HOT", 34.03), ("RING:COLD", 32.0), ("SLEEVE:GND", 29.96))),
    (48.7, 60.1, 29.4, (("TIP:HOT", 34.03), ("RING:COLD", 32.0), ("SLEEVE:GND", 29.96))),
):
    frame(x0, z, x1, z + 6.5, r=1.0, w=0.25, src="REAR_D", face="rear")
    for t, q in ls:
        rs(t, x1 - 0.7 - 1.03 * len(t), q, x1 - 0.75, q + 1.28)
P.print(
    "printed_dots",
    [98.9, 20.6, 197.9, 21.4],
    "REAR_D",
    face="rear",
    points=[[130.85, 20.98], [136.09, 20.98], [192.27, 20.98], [197.51, 20.98], [99.36, 20.98], [104.6, 20.98]],
    dot_mm=0.75,
    color=LEG,
)
P.print(
    "printed_dots",
    [351.5, 20.6, 360.7, 21.4],
    "REAR_D",
    face="rear",
    points=[[351.9, 21.01], [356.11, 21.01], [360.29, 21.01]],
    dot_mm=0.75,
    color=LEG,
)
P.print(
    "printed_path",
    [361.0, 21.5, 362.3, 32.0],
    "REAR_D",
    face="rear",
    points=[[362.1, 31.9], [362.1, 22.6], [360.8, 22.6], [360.8, 21.6]],
    line_mm=0.4,
    color=LEG,
)
P.print(
    "printed_path",
    [336.9, 25.2, 359.6, 26.7],
    "REAR_D",
    face="rear",
    points=[[336.9, 25.2], [336.9, 26.6], [359.6, 26.6], [359.6, 25.2]],
    line_mm=0.4,
    color=LEG,
)
line(
    (394.3, 28.4, 394.3, 42.4),
    (427.6, 18.3, 427.6, 26.5),
    (427.6, 8.8, 427.6, 12.2),
    (407.0, 6.5, 407.0, 26.5),
    w=0.45,
    src="REAR_D",
    face="rear",
)
P.print(
    "printed_icon",
    [407.55, 3.0, 418.24, 6.39],
    "REAR_D",
    face="rear",
    icon="plug polarity: minus outside, plus inside",
    color=LEG,
)
P.print("printed_icon", [162.71, 32.51, 167.74, 35.03], "REAR_D", face="rear", icon="ground sign", color=LEG)
P.print("printed_icon", [390.6, 44.6, 393.2, 46.75], "REAR_D", face="rear", icon="key out sign", color=LEG)
P.print("printed_icon", [400.0, 44.6, 402.0, 45.6], "REAR_D", face="rear", icon="key in sign", color=LEG)
P.brand([440.6, 35.1, 445.0, 41.4], "REAR_D", "lock sign with the K of the lock maker", face="rear")
for t, *b in (("ON", 406.6 + 0, 3.87, 411.5, 6.12), ("OFF", 416.7, 3.87, 424.0, 6.12)):
    say(t, *b)
P.print(
    "printed_path",
    [394.0, 2.6, 401.8, 5.8],
    "DIM",
    points=[[394.2, 2.6], [394.2, 5.6], [401.8, 5.6]],
    line_mm=0.4,
    color=LEG,
    note="points to the power key at the rear",
)
P.print("printed_icon", [403.2, 4.8, 406.0, 6.1], "DIM", icon="key in sign", color=LEG)
P.print("printed_icon", [413.4, 3.9, 416.2, 6.1], "DIM", icon="key out sign", color=LEG)
for s, fc in (("left", "left"), ("right", "right")):
    P.brand([84.5, 19.5, 170.5, 29.5], "AFR" if s == "right" else "AFL", f"maker name on the {s} end cover", face=fc)

# ---- spare parts ----------------------------------------------------------------------------------------------------------
BC, SHOP = (
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
    "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-mc6000-mk2-spare-parts-dn-mc6000-mk2/",
)
import json as _j

_src = {
    os.path.basename(str(e["file"])): e
    for e in _j.load(open(os.path.join(P.raw if hasattr(P, "raw") else f"/home/user/raw/{ID}", "sources.json")))
    if e.get("kind") == "photo"
}


def spare(parts, number, part_of_name, shows, of=None):
    e = next(v for k, v in _src.items() if part_of_name in k)
    P.spare(parts, number, e["url"], e["page"] or SHOP, shows, of=of)


spare(
    ["key_transport", "key_sync", "key_bend_minus", "key_bend_plus"],
    "941411102970P",
    "button-play-cue",
    "the lower keys of a deck in one rubber piece",
)
spare(["key_cue_framed", "key_cue_plain"], "941411102990P", "button-cue2", "two channel CUE keys in one rubber piece")
spare("fader_cap", "941412101160P", "fader-knob-for-pcdj", "the cap on its own")
spare("fader_cap", "941412101220P", "941412101220P", "the crossfader under the cap: housing, slot and lever")
spare("pitch_cap", "941674004620P", "1237144", "the slide pot under the pitch cap")
spare(
    ["encoder_beats", "encoder_browse"], "941667100150P", "encoder-for-digital", "the encoder under the knob: D shaft and thread"
)
spare(["rca", "rca_red", "xlr_male", "combo"], "941639101270P", "941639101270P", "the board that carries all rear sockets")
spare(
    ["knob_front", "knob_front_level", "knob_front_pan", "jack_635"],
    "941639101280P",
    "941639101280P",
    "the board behind the front wall",
)
spare("side_cover", "941404005120P", "941404005120P", "the side cover in silver", of="DN-MC6000")
spare("knob_grey", "412510031005P", "knob-miclevel", "grey knob with 11 flutes and a white pointer", of="DN-MC6000")
spare("knob_front", "00D9587045709", "knob-eq-mid", "the front EQ knob with its wide skirt", of="DN-MC6000")

P.gaps = [
    "The two angled photos bend a little toward their edges (lens): controls agree with the cameras to 0.1 to 0.3 mm, but near the right front corner the photo DJ6 is up to 2.6 mm off. Outline and ends of the case are therefore taken from the drawing and the spare-part photo, not from these cameras.",
    "Height of the rubber keys behind the front row: +-0.4 mm.",
    "Bottom: no picture of the underside of this unit was found (searched: shops, Audiofanzine, Yahoo Auctions, the second-hand shops of fetch.py, reviews). Feet: x and size from the front drawing, y from the exploded view of the DN-MC6000; vent slots, ribs, rating plate and bottom screws of the MK2 are not known.",
    "Inside: no teardown photo; only pictures of the spare boards and the exploded view of the predecessor.",
    "Left and right: no straight-on picture; both ends are read from two real photos at an angle (2560 px) and from the side cover of the predecessor as a spare part.",
    "The thickness of the sheet, the depth of key openings, slide switches and sockets are not visible and tagged as estimates.",
    "The seven fields of a level meter have no visible borders in the drawing; their pitch is the bar divided by seven.",
    "Side outline of the PITCH cap: read by eye from photos, no drawing shows it.",
]
P.brief = dict(
    summary="Black steel four-channel controller with two 110 mm jog wheels, white rubber keys that glow red, orange and green, a gloss mixer field and heavy side covers with six slots each.",
    start_from="Its predecessor DN-MC6000 (the same layout family, side covers and knobs); otherwise the DDJ-SB3 packet for the way controls are described.",
    new_shapes=[
        "Jog rim with eight scale-like waves and eight pairs of dimples.",
        "Side cover with six slots and four deep holes.",
        "Selector knob: round foot, two scoops, thin grip.",
        "Four corner keys with a round bite round the browse knob.",
        "Sandwich fader cap with a white core.",
    ],
)
P.play = [
    "PLAY/PAUSE and CUE: transport of the deck; SYNC locks the tempo.",
    "DECK 1/3 and 2/4: switch a side between two decks.",
    "FX knobs with ON: effect amount and on/off; BEATS: length; TAP: tempo; CH ASSIGN: which channels get the effect.",
    "IN, OUT, AUTO LOOP, - and +: loops. HOT CUE 1 to 4: cue points or samples.",
    "Jog: scratch on the metal disc with VINYL on, bend on the rim.",
    "PITCH: tempo of the deck; PITCH BEND: short push or brake; KEY LOCK keeps the key.",
    "Input selector, LEVEL, HI, MID, LOW, CUE and fader: per channel. Filters: per side.",
    "Browse knob: turn and press; LOAD puts the track on a deck.",
    "X FADER on the front: curve; L THRU R: side of each channel.",
    "MASTER, BOOTH, MIC knobs: levels; DUCKING lowers the music while someone speaks.",
]
raw = f"/home/user/raw/{ID}/"
if os.path.exists(raw + "work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note=os.environ.get("FLATNOTE", ""))
for k, f in (("ANGLE", "angle"), ("KANGLE", "kangle"), ("WALL", "wall"), ("AFR", "afr"), ("AFL", "afl"), ("DJ6", "dj6")):
    if os.path.exists(raw + f"work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
