"""Ecler NUO 4.0 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/ecler-nuo-4-0/ (or RAW=...). MEASURE_KIT names the kit folder.

Frame: x from the left edge, y from the rear edge toward the player, z from the desk; h from the top plate.
Places come from the vector drawing in the user manual (page 13), scaled on the published 320 x 370 mm: all 255 printed dots of the
drawing lie within 0.17 mm (median 0.05) on the maker's straight picture. Heights come from three close photos of a used unit whose
cameras were solved on 127 to 168 of those dots (0.13 to 0.15 mm). Parts that this mixer shares with the later NUO4.0F and with the
WARM2 (knobs, sockets, mains module) were measured on large straight pictures of those units; each number says so."""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "ecler-nuo-4-0"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ================================================================================================================ 1. SOURCES
MAN = "manual/download_189407.pdf"
P.source(
    "DRAW",
    MAN,
    page=13,
    title="User manual p.13: vector drawing of the top, true to scale, with the list of controls",
    tag="drw",
    tol=0.2,
)
P.source("RDRAW", MAN, page=13, title="User manual p.13: vector drawing of the rear, same scale", tag="drw", tol=0.3)
P.source("FUNC", MAN, page=12, title="User manual p.12: list of all controls and sockets by number")
P.source("CLOSE", MAN, page=8, title="User manual p.8: large drawing of one channel")
P.source(
    "INSTALL",
    MAN,
    page=5,
    title="User manual p.5: installation, 37 cm deep and 32 cm wide, optional metal side panels for a rack",
)
P.source("SPEC", MAN, page=50, title="User manual p.50: connectors, supply, size 370 x 320 x 80 mm and weight")
P.source("BOARDS", MAN, page=51, title="User manual p.51: outlines of the three circuit boards with their jumpers (inside)")
P.source("BLOCK", MAN, page=52, title="User manual p.52: block diagram")
P.source(
    "SHEET",
    "manual/download_189400.pdf",
    page=2,
    title="Data sheet: 370 x 320 x 80 mm, 4.8 kg, 60 mm faders, 45 mm crossfader, undisturbed drawings of the top and the rear",
)
P.source("FLYER", "manual/208882_broschure.pdf", page=1, title="Brochure of the NUO 4.0")
P.source(
    "FDIM",
    "manual/622613_ecler_nuo4.0f_data_sheet.pdf",
    page=4,
    title="Data sheet of the later sister model NUO4.0F p.4: dimension drawing with numbers (320, 370, 79.4, 5, 18.9), side and bottom view",
    tag="drw",
    tol=0.4,
)

AF = "audiofanzine_ecler-nuo-4-0-"
P.source("MKTOP", AF + "83026.jpg", title="Maker picture, straight top view, switched off", tag="photo", tol=0.2)
P.source("UTOP", AF + "6980958.jpg", title="Used unit almost straight from above, 3072 x 4080 px", tag="photo", tol=0.2)
P.source("UFL", AF + "6980959.jpg", title="Used unit from the front left, 3072 x 4080 px", tag="photo", tol=0.3)
P.source("UFR", AF + "6980960.jpg", title="Used unit from the front right, 3072 x 4080 px", tag="photo", tol=0.3)
P.source("UTOP2", AF + "6783901.jpg", title="Another used unit from above", tag="photo", tol=0.4)
DJ = "djworx_review-ecler-nuo4-0-mixer-"
P.source("RLIT", DJ + "03.jpg", title="Review photo from the front right, switched on", tag="photo", tol=1.0)
P.source("RKNOB", DJ + "09.jpg", title="Review photo, small knob from the front", tag="photo", tol=0.4)
P.source("RKNOB2", DJ + "04.jpg", title="Review photo, two small knobs from the side", tag="photo", tol=0.4)
P.source("RKNOBTOP", DJ + "10.jpg", title="Review photo, top of a small knob", tag="photo", tol=0.4)
P.source("RCAP", DJ + "07.jpg", title="Review photo, low view along the front edge: fader caps", tag="photo", tol=0.5)
P.source("RFX", DJ + "13.jpg", title="Review photo, FX knobs and FX PFL key on the bare aluminium field", tag="photo", tol=0.3)
P.source("ROUT", DJ + "15.jpg", title="Review photo of the rear, outputs", tag="photo", tol=0.5)
P.source("RIN", DJ + "16.jpg", title="Review photo of the rear, inputs", tag="photo", tol=0.5)
P.source("RDARK", DJ + "19.jpg", title="Review photo in the dark, meters lit", tag="photo", tol=1.0)
P.source("SV1", "sonovente_13099-1.jpg", title="Shop photo from the front: front wall", tag="photo", tol=1.0)
P.source("SV2", "sonovente_13099-2.jpg", title="Shop photo, front and right wall", tag="photo", tol=1.5)
P.source("SV3", "sonovente_13099-3.jpg", title="Shop photo, right wall with screws and holes", tag="photo", tol=1.5)
P.source(
    "T226",
    "thomann_20326226.jpg",
    title="Sister model NUO4.0F, straight rear view, 3000 px: the same case, knobs, sockets and mains module",
    tag="photo",
    tol=0.2,
)
P.source("T236", "thomann_20326236.jpg", title="Sister model NUO4.0F, high front view", tag="photo", tol=0.5)
P.source("T261", "thomann_20326261.jpg", title="Sister model NUO4.0F, high rear view", tag="photo", tol=0.5)
P.source(
    "W2END",
    url="https://cdn.shopify.com/s/files/1/0687/4667/4285/files/ecler-dj-warm2-product-5.png?v=1792526054",
    title="Ecler WARM2, maker's straight rear view: the same sockets, screws and mains module, measured there from close",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "W2REAR",
    url="https://images.static-thomann.de/pics/bdb/_53/535164/17304824_800.jpg",
    title="Ecler WARM2, high view from the rear: how far the same sockets stand out",
    kind="photo",
    tag="photo",
    tol=0.5,
)
P.source(
    "W4DIM",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/specs/571453_ecler_warm4_data_sheet.pdf",
    page=5,
    title="Ecler WARM4 data sheet: dimension drawing with the same ground screw from the side",
    kind="drawing",
)
# sizes of standard parts, copied from the shared list standard-parts.json (each entry names the maker's sheet)
P.source(
    "S_RCA",
    url="https://www.sameskydevices.com/product/resource/rcj-22.pdf",
    title="Same Sky RCJ-22: stacked pair of RCA sockets, 14 mm apart",
    kind="part sheet",
)
P.source(
    "S_XLR",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=19,
    title="Neutrik guide: XLR chassis sockets, A series",
    kind="part sheet",
)
P.source(
    "S_IEC",
    url="https://qualtekusa.com/wp-content/uploads/specsheets/723w-bel.pdf",
    title="Qualtek 723W: mains inlet with switch and fuse drawer, snap-in, 30.5 x 50 mm",
    kind="part sheet",
)
P.source(
    "S_CSK",
    url="https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO7046.svg",
    title="ISO 7046 countersunk screw with cross recess: M3 head 5.5 x 1.65 mm",
    kind="part sheet",
)

# =================================================================================================================== 2. BODY
W, D = pub(320.0, "SPEC", "also drawn on the sister's dimension drawing"), pub(
    370.0, "SPEC", "also drawn on the sister's dimension drawing"
)
FOOT = drw(5.0, "FDIM", "sister model with the same case; the feet of this unit are not seen on any picture", 0.5)
CASE = drw(79.4, "FDIM", "sister model; 77.5 to 79 read on two rear photos of this unit; published as 80", 0.8)
H = (
    Num(84.4, "drw", "FDIM", 0.8, "foot 5.0 + case 79.4; the published 80 mm is the case, rounded")
    if False
    else drw(84.4, "FDIM", "foot 5.0 + case 79.4; the published 80 mm is the case without feet, rounded", 0.8)
)
ZR = 7.5  # the lower edge of the rear drawing lies 2.5 mm above the underside of the case, which lies 5.0 above the desk
P.identity = dict(
    brand="Ecler",
    model="NUO 4.0",
    maker="Ecler Laboratorio de electro-acustica S.A. (later NEEC Audio Barcelona S.L.)",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=photo(2008, "ROUT", "the rating label of the tested unit says Apr. 08; the review is from February 2009", 0),
    status="discontinued",
    colours=["black with two bare aluminium fields"],
    naming="printed on the unit as nuo 4.0; also written NUO4.0 and NUO40. Not the older NUO4 (2005), not the NUO 2.0 (two channels), not the later NUO4.0F (filters)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.0, "MKTOP+UFR", "corner of the plate", 0.5),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(80.0, "SPEC", "case without feet and knobs"), weight_kg=pub(4.8, "SPEC")
    ),
    measured=dict(
        overall_height_mm=drw(103.3, "FDIM", "plate 84.4 + knobs 18.9", 1.0),
        overall_depth_mm=drw(381.0, "W4DIM", "front edge to the end of the ground screws", 1.0),
        case_height_mm=CASE,
    ),
    feet=dict(count=4, dia_mm=20.6, centres_mm=[[25, 39.2], [295, 39.2], [25, 331], [295, 331]]),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#19191b",
        top_color="#141416",
        legend_color="#e6e7ea",
        top_roughness=0.38,
        top_metalness=0.7,
        top_plate_mm=1.6,
        top_plate_color="#141416",
        top_plate_metal=True,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="aluminium, black anodised",
        finish="fine brushed lines from left to right; white lettering",
        color="#141416",
        src="RFX",
    ),
    dict(
        part="two fields of the top plate",
        material="the same plate, left bare",
        finish="brushed from left to right, silver; black lettering",
        color="#d2d3d6",
        src="RFX",
    ),
    dict(part="case", material="steel sheet", finish="black powder paint, fine grain, satin", color="#1c1c1e", src="SV3"),
    dict(
        part="knobs",
        material="plastic with a soft matt touch",
        finish="black; the four GAIN knobs are chrome coloured",
        color="#17171a",
        src="UFL",
    ),
]
P.specs = dict(
    channels="4, each PHONO or LINE; channels 3 and 4 also MICRO",
    tone="HI +10/-30 dB, MID +10/-25 dB, LOW +10/-30 dB, OFF position",
    gain="+-15 dB",
    faders="60 mm, VCA",
    crossfader="45 mm, VCA, can be exchanged for the ETERNAL inductive one",
    phantom="+18 V, 5 mA on MICRO",
    supply="90-264 V AC, 47-63 Hz, 38 VA, fuse T 0.5 A 5 x 20 mm",
    weight_kg=pub(4.8, "SPEC"),
)
P.io = [
    dict(panel="top", what="XLR / 6.35 mm combo socket, microphone for channel 4", count=1),
    dict(panel="top", what="RCA pair REC OUT", count=1),
    dict(panel="top", what="headphones 6.35 mm", count=1),
    dict(panel="top", what="headphones 3.5 mm", count=1),
    dict(panel="rear", what="RCA pairs (22 sockets): PHONO 1-4, LINE 1-4, FX SEND, FX RETURN, MASTER, BOOTH", count=12),
    dict(panel="rear", what="XLR male, balanced: MASTER L/R, BOOTH L/R", count=4),
    dict(panel="rear", what="XLR female, microphone for channel 3", count=1),
    dict(panel="rear", what="ground screw", count=2),
    dict(panel="rear", what="mains inlet with switch and fuse", count=1),
]
P.check("depth of the drawn plate when its width is scaled to 320 mm", 369.99, 370.0, "SPEC", 0.5)
P.check("height of the case: sister drawing against the published round number", 79.4, 80.0, "SPEC", 1.0)
P.check("distance of the two RCA sockets of a pair (Same Sky sheet)", 14.0, 14.0, "S_RCA", 1.0)
P.check("mains module: drawn width against the part sheet", 30.0, 30.5, "S_IEC", 2.0)
P.check("way of the channel fader: slot 70 mm less the lever, printed 0 to 10 = 60 mm", 60.0, 60.0, "SHEET", 0.5)

# ================================================================================================== 3. SHAPES AND THE CASE
# Every shape is written in the words of SHAPES.md. In a piece that points out of a wall, x runs to the right as seen from
# outside, y runs down and the height runs outward.
r3 = lambda v: round(float(v), 3)


def bend(r, top, n=5):
    """a rounded upper edge as steps for `inset`: [how far the side moves in, height]"""
    return [
        [r3(r * (1 - math.cos(math.radians(90 * i / n)))), r3(top - r + r * math.sin(math.radians(90 * i / n)))]
        for i in range(n + 1)
    ]


def arc(r, a0, a1, n=12):
    """points on a circle; degrees from up (a wall) or from the rear edge (the top), clockwise seen from outside"""
    return [
        [r3(r * math.sin(math.radians(a0 + (a1 - a0) * i / n))), r3(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def band(r0, r1, a0, a1, n=12):
    """a curved strip between two radii"""
    return arc(r1, a0, a1, n) + arc(r0, a1, a0, n)


def teeth(r, count, depth):
    """a round outline with V grooves that meet at the rim"""
    return [
        [r3((r - depth * (i % 2)) * math.sin(math.pi * i / count)), r3(-(r - depth * (i % 2)) * math.cos(math.pi * i / count))]
        for i in range(2 * count)
    ]


def cross(top, wide, arm, depth):
    """a cross recess as two wedges that are cut away"""
    q = [[-wide / 2, top + 0.02], [wide / 2, top + 0.02], [0.45 * wide / 2, top - depth], [-0.45 * wide / 2, top - depth]]
    return [dict(pts=[[r3(a), r3(b)] for a, b in q], d=arm, turn=turn, cut=True) for turn in (0, 90)]


def sink(z, wide, through, up=1, at=(0, 0)):
    """a 90 degree countersink with its through hole, open toward z (up=1: seen from above)"""
    return dict(
        rz=[[0.01, 0], [wide / 2 + 0.02, 0], [through / 2, (wide - through) / 2 + 0.02], [through / 2, 4.0], [0.01, 4.0]],
        at=[at[0], at[1], z],
        axis=[0, 0, -up],
        cut=True,
    )


XM = 160.0
SCREWS = [(x, y) for y in (6.5, 185.0, 363.5) for x in (6.5, 160.0, 313.5)]
SCREWS_BOTTOM = [(x, y) for y in (6.5, 363.6) for x in (60.0, 260.0)]
SCREWS_SIDE = [(4.8, 74.6), (124.1, 74.6), (244.4, 74.6), (363.5, 74.6)]
HOLES_SIDE = [(58.0, 50.0), (58.0, 12.6), (309.4, 50.0), (309.4, 12.6)]
S0, S1, T = 0.6, 319.4, 1.1  # outer faces of the two side walls, thickness of the sheet
half = [[S0, 82.2], [S0, 7.6], [S0 + 0.2, 6.6], [S0 + 0.76, 5.76], [S0 + 1.6, 5.2], [S0 + 2.6, 5.0]]
inner = [[S0 + 2.6, 5.0 + T], [S0 + T + 0.44, 6.54], [S0 + T, 7.6], [S0 + T, 81.1], [S0 + 12.4, 81.1], [S0 + 12.4, 82.2]]
flip = lambda L: [[r3(320 - x), z] for x, z in reversed(L)]
SHELL = half + flip(half) + flip(inner) + inner
side_y = lambda y: r3(y - 185.0)
P.part(
    "outer_shell",
    "Outer shell: bottom and both side walls bent from one sheet",
    "chassis",
    dict(
        w=photo(
            318.8,
            "T226",
            "outer faces of the side walls, sister model with the same case; the strips stand 0.3 to 0.6 mm inside the plate",
            0.6,
        ),
        d=est(369.4, "a little shorter than the plate, whose edge hides it from above", 0.8),
        h=drw(77.2, "FDIM", "z 5.0 to 82.2, up to the thin gap under the plate", 0.6),
    ),
    dims=dict(
        sheet_t=photo(1.1, "T226+RIN", "dark strip beside the rear panel, 1.0 to 1.5", 0.3),
        lower_corner_outer_r=photo(2.6, "T226", "lower corners seen from behind", 0.5),
        gap_to_plate=photo(0.6, "T226", "dark line under the plate", 0.3),
        top_flange_w=est(12.4, "the plate screws stand 6 mm inside the wall, so the flange must be wider there; not seen", 4),
        side_hole_dia=drw(4.0, "FDIM", "four plain holes in each side wall for the optional rack side panels", 0.6),
        side_hole_y_rear=photo(58.0, "SV2+SV3", "57.2 to 58.6, two shop photos solved together; sister drawing 64.7", 2.0),
        side_hole_y_front=photo(309.4, "SV2+SV3", "same; sister drawing 305.2", 2.0),
        side_hole_z_high=photo(50.0, "SV2+SV3", "48.9 and 51.1 above the desk; sister drawing 60", 2.0),
        side_hole_z_low=photo(12.6, "SV2+SV3", "12.0 and 13.2 above the desk; sister drawing 19", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[r3(x - XM), z] for x, z in SHELL], d=369.4)]
        + [sink(5.0 - 0.02, 6.1, 3.2, up=-1, at=(r3(x - XM), side_y(y))) for x, y in SCREWS_BOTTOM]
        + [dict(cyl=[4.0, 8.0], at=[s * 163.0, side_y(y), z], axis=[-s, 0, 0], cut=True) for s in (-1, 1) for y, z in HOLES_SIDE]
        + [
            dict(
                rz=[[0.01, 0], [3.1, 0], [1.6, 1.5], [1.6, 6.0], [0.01, 6.0]],
                at=[s * 159.43, side_y(y), z],
                axis=[-s, 0, 0],
                cut=True,
            )
            for s in (-1, 1)
            for y, z in SCREWS_SIDE
        ],
        base="desk; x from the middle of the unit",
        c="photo",
        src="T226+FDIM",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="steel sheet 1.1 mm",
    colour="#1c1c1e",
    finish="black powder paint, fine grain, satin; under studio light it reads dark grey (#55585b)",
    detail=[
        "C-shaped tray, open at the front and the rear, where the two end panels stand inside it.",
        "Each side wall has four countersunk screws in one line 9.8 mm under the plate and four open holes, two at the rear and two at the front, for the optional rack side panels.",
        "The holes stand elsewhere than on the drawing of the later NUO4.0F; the packet follows the photos of this unit.",
    ],
    refs=[
        ("SV3", "right wall with screws and holes"),
        ("SV2", "right wall"),
        ("RIN", "edge beside the rear panel"),
        ("T226", "outline from behind, sister model"),
        ("FDIM", "side and bottom view, sister model"),
        ("INSTALL", "rack side panels"),
    ],
    build=[
        "Extrude the outline along y over 369.4 mm.",
        "Cut four countersinks in the bottom, four countersinks and four holes in each side wall.",
    ],
    unknown=[
        "shape of the flange under the plate",
        "left wall: no picture; taken as the mirror image of the right one",
        "bottom: no picture of this unit; screws and feet from the sister drawing",
    ],
)
FOLD = [
    [-157.2, 38.0],
    [-157.2, -37.0],
    [-145.3, -37.0],
    [-145.3, -38.8],
    [145.3, -38.8],
    [145.3, -37.0],
    [157.2, -37.0],
    [157.2, 38.0],
]
for side, key, more, ref in (
    (
        "front",
        "front",
        "A plain wall: no socket, no word, no screw.",
        [("SV1", "the whole front wall"), ("SV2", "from the right"), ("RLIT", "from below"), ("T236", "sister model, same wall")],
    ),
    (
        "rear",
        "rear",
        "Holes for 22 RCA collars, five XLR sockets, two ground posts and the mains module; see cut_outs in dossier.json.",
        [("RDRAW", "holes and print"), ("ROUT", "outputs"), ("RIN", "inputs"), ("T226", "sister model, straight")],
    ),
):
    P.part(
        f"{side}_panel",
        f"{side.capitalize()} panel",
        "panel",
        dict(
            w=photo(315.6, "T226", "inside the two walls, x 2.2 to 317.8, sister model", 0.8),
            hgt=photo(75.1, "T226", "z 6.5 to 81.6; same as measured on the WARM2", 0.6),
            h=est(1.3, "same sheet as the shell; its edge is folded inward and not seen", 0.3),
        ),
        dims=dict(
            edge_r=photo(1.4, "T226", "soft bend all round, a lighter band 1 mm wide", 0.5),
            corner_notch_w=photo(1.8, "T226", "relief cut in the lower corners", 0.5),
            corner_notch_h=photo(1.7, "T226", "same", 0.5),
            gap_to_shell=photo(0.5, "T226", "dark line at both sides and below", 0.3),
            gap_to_plate=photo(1.2, "T226", "dark line under the plate", 0.4),
            flange_depth=est(12.0, "the plate and bottom screws, 6.5 mm from the ends, go into the folded edges", 4),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, 0]] + bend(1.4, 12.0), w=315.6, d=75.1, r=0.4, at=[0, 0, -10.7]),
                dict(box=[313.0, 72.5, 10.9], at=[0, 0, -10.9], cut=True),
            ]
            + [dict(box=[3.6, 3.4, 20], at=[sx * 157.8, sy * 37.55, -15], cut=True) for sx in (-1, 1) for sy in (1, -1)]
            + [
                dict(
                    xy=FOLD,
                    holes=[[[-156.0, -36.2], [156.0, -36.2], [156.0, 36.2], [-156.0, 36.2]]],
                    h=6.0,
                    at=[0, 0, -10.7],
                    colour="#0c0c0d",
                )
            ],
            base="inner face of the sheet; the folded edges reach 10.7 mm further into the case",
            c="photo",
            src="T226",
            tol=0.6,
        ),
        look=dict(type="panel"),
        material="steel sheet",
        colour="#19191b",
        finish="black powder paint, fine grain, satin" + ("; white screen print" if side == "rear" else ""),
        detail=["Flat pan with four edges folded inward; it stands inside the shell with a thin dark line round it.", more],
        printed="nothing" if side == "front" else "white words and lines, see rear_panel.prints in dossier.json",
        refs=ref,
        build=[
            "Pan with edge_r on its four edges.",
            "Cut the corner notches" + (" and the holes." if side == "rear" else "."),
            "Fine paint grain as a bump map.",
        ],
        unknown=["thickness and depth of the folded edges"],
    )
P.part(
    "top_cover",
    "Top cover plate",
    "plate",
    dict(
        w=photo(319.4, "MKTOP+T226", "318.6 on the maker's picture, 319.4 on the sister's rear picture; published 320", 0.6),
        d=photo(369.6, "MKTOP", "369.0 to 369.7 on the maker's picture; published 370", 0.6),
        h=photo(1.6, "T226", "edge seen from behind, 1.5 to 1.6", 0.2),
    ),
    dims=dict(
        corner_r=photo(1.0, "MKTOP+UFR", "corners", 0.5),
        countersink_dia=photo(6.7, "MKTOP", "ring round every screw", 0.3),
        edge_break=photo(0.3, "SV2", "bright line along the front edge", 0.2),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#141416",
    finish="black anodised, brushed from left to right; two fields are left bare (silver)",
    detail=[
        "One flat plate on top of the case: its edge is seen all round as a thin line.",
        "The two bare fields lie level with the black: no step can be felt or seen; they are printed_fill in top_panel.prints.",
        "Every opening is listed in assembly.json.",
    ],
    printed="white on black, black on the bare fields, red number 4.0 (left blank as a brand zone)",
    refs=[
        ("MKTOP", "whole plate"),
        ("UTOP", "whole plate, used unit"),
        ("RFX", "brushed black and bare field from close"),
        ("DRAW", "openings and print"),
    ],
    build=[
        "Plate with rounded corners.",
        "Cut the openings and the nine 90 degree countersinks.",
        "Anisotropic metal, brushing along x; mask between black and bare aluminium.",
    ],
    unknown=["shaft holes under the knobs: their size is an estimate"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(20.6, "FDIM", "circle in the bottom view of the sister model", 0.5), h=FOOT),
    dims=dict(edge_r=est(0.8, "as on the WARM2 of the same maker", 0.5)),
    profile=dict(
        kind="revolve", rz=[[9.5, 0], [10.05, 0.25], [10.3, 0.8], [10.3, 5.0]], base="desk", c="drw", src="FDIM", tol=0.5
    ),
    look=dict(type="foot"),
    material="black rubber",
    colour="#2a2b2e",
    finish="matt",
    detail=["Plain disc.", "Not seen on any picture of this unit; the sister model with the same case has it."],
    refs=[("FDIM", "bottom and side view, sister model"), ("T226", "the rear feet just seen, sister model")],
    build=["Revolve the outline."],
    unknown=["screw or hole in its middle"],
)
CSK = [[1.5, 0], [2.6, 1.35], [2.75, 1.45], [2.75, 1.65]]
P.part(
    "screw_plate",
    "Countersunk screw M3, cross recess, black",
    "screw",
    dict(dia=drw(5.5, "DRAW", "head; the same as ISO 7046 M3", 0.2), h=est(1.65, "std:screw_countersunk_phillips_iso7046", 0.1)),
    dims=dict(
        recess_w=drw(3.5, "DRAW", "across the cross", 0.3),
        recess_arm_w=drw(0.6, "DRAW", "width of an arm", 0.2),
        recess_depth=est(1.5, "usual depth of a PH1 recess", 0.4),
        below_surface=photo(0.6, "MKTOP", "head 5.5 in a 90 degree countersink that is 6.7 wide at the surface", 0.3),
        opening_dia=photo(6.7, "MKTOP", "hole in the top plate at its surface, 3.2 mm through", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=CSK,
        solids=[dict(rz=CSK)] + cross(1.65, 3.5, 0.7, 1.5),
        base="lower end of the cone",
        c="drw",
        src="DRAW+S_CSK",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#121315",
    finish="black zinc, satin",
    detail=[
        "Nine hold the plate, four each side wall, four the bottom.",
        "Sunk about half a millimetre: a ring shows round the head.",
        "The cross points in a different direction on every screw.",
    ],
    standard="screw_countersunk_phillips_iso7046",
    refs=[
        ("MKTOP", "all nine"),
        ("UFR", "rear left corner"),
        ("SV3", "in the side wall"),
        ("DRAW", "size"),
        ("S_CSK", "standard sizes"),
    ],
    build=["Revolve the cone.", "Cut the cross recess.", "Give every screw another turn."],
    unknown=["length of the thread"],
)
PAN = [[2.3, 0], [2.3, 1.05], [1.75, 1.5], [1.0, 1.8], [0.0, 1.9]]
P.part(
    "screw_rear",
    "Pan head screw of the rear sockets, cross recess, black",
    "screw",
    dict(
        dia=photo(4.6, "T226+W2END", "4.6 on both sister models; drawn 5.5", 0.3),
        h=est(1.9, "std:screw_pan_phillips_iso7045, M2.5", 0.3),
    ),
    dims=dict(
        recess_w=photo(2.7, "T226+W2END", "across the cross", 0.3),
        recess_arm_w=photo(0.8, "T226+W2END", "width of an arm", 0.2),
        recess_depth=est(1.3, "usual depth of a PH1 recess", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=PAN,
        solids=[dict(rz=PAN)] + cross(1.9, 2.7, 0.8, 1.3),
        base="face of the panel",
        c="est",
        src=None,
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141517",
    finish="black, glossy",
    detail=["Twelve hold the RCA blocks, ten the five XLR sockets."],
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("ROUT", "beside the outputs"),
        ("RIN", "beside the inputs"),
        ("T226", "straight and from close, sister model"),
        ("RDRAW", "places"),
    ],
    build=["Revolve the domed head.", "Cut the cross recess."],
)

# ================================================================================================================ 4. THE KNOBS
RZ_L = [
    [9.6, 0.0],
    [9.6, 0.5],
    [10.0, 0.6],
    [10.0, 2.9],
    [9.8, 3.5],
    [9.25, 4.8],
    [8.95, 9.0],
    [8.35, 17.3],
    [8.0, 18.2],
    [7.3, 18.75],
    [6.6, 18.9],
]
RZ_S = [
    [7.1, 0.0],
    [7.1, 0.5],
    [7.5, 0.6],
    [7.5, 2.9],
    [7.3, 3.6],
    [6.75, 4.8],
    [6.5, 9.0],
    [5.95, 17.3],
    [5.6, 18.2],
    [5.0, 18.75],
    [4.4, 18.9],
]
KN = dict(
    l=dict(
        rz=RZ_L,
        n=30,
        fw=0.82,
        z0=8.4,
        disc=5.85,
        word="Large knob",
        what="HI, MID, LOW of all channels, MASTER, BOOTH",
        col="#17171a",
        ptr="#d8262f",
        pw=1.4,
        z1=7.0,
    ),
    s=dict(
        rz=RZ_S,
        n=24,
        fw=0.72,
        z0=8.5,
        disc=4.0,
        word="Small knob",
        what="FX SEND, FX RETURN, BAL, FADER SHAPE, XFADER SHAPE, SELECT, LEVEL",
        col="#17171a",
        ptr="#ece6da",
        pw=1.3,
        z1=6.9,
    ),
    g=dict(
        rz=RZ_S,
        n=24,
        fw=0.72,
        z0=8.5,
        disc=4.0,
        word="Small knob, chrome coloured",
        what="the four GAIN controls",
        col="#c9ccd2",
        ptr="#c8202c",
        pw=1.2,
        z1=6.9,
    ),
)


def knob_shape(k):
    """body turned; grooves cut along the leaning side, with a soft lower end, running over the rim to the flat disc; raised pointer toward the rear"""
    rz, zt = k["rz"], 18.9
    (ra, za), (rb, zb) = rz[6], rz[7]
    slope = (ra - rb) / (zb - za)
    rad = lambda z: ra - slope * (z - za)
    n = math.hypot(slope, 1)
    out = [dict(rz=rz, metal=k is KN["g"]) if k is KN["g"] else dict(rz=rz)]
    z0, deep, rim = k["z0"], 0.73, k["disc"] + 0.2
    cut = [
        [r3(rad(z0) + 0.05), z0],
        [r3(rad(z0 + 0.4) - 0.4), r3(z0 + 0.4)],
        [r3(rad(z0 + 1.2) - deep), r3(z0 + 1.2)],
        [r3(rad(16.6) - deep - 0.1), 16.6],
        [rim, 18.3],
        [rim, 19.4],
        [12.0, 19.4],
        [12.0, z0],
    ]
    for i in range(1, k["n"]):  # place 0 is taken by the pointer
        out.append(dict(pts=cut, d=k["fw"], turn=r3(360 * i / k["n"] - 90), cut=True))
    p = 0.55
    out.append(
        dict(
            side=[
                [r3(-(rad(k["z1"]) - 1)), k["z1"]],
                [r3(-(rad(k["z1"]) + 0.15)), k["z1"]],
                [r3(-(rad(k["z1"] + 0.5) + p)), k["z1"] + 0.5],
                [r3(-(rad(17.3) + p)), 17.3],
                [r3(-(rad(17.3) + 0.35)), 18.3],
                [r3(-(rad(17.3) - 0.3)), 18.8],
                [r3(-(k["disc"] + 0.3)), 18.8],
                [r3(-(k["disc"] + 0.3)), 17.0],
            ],
            w=k["pw"],
            round=0.25,
            colour=k["ptr"],
        )
    )
    return out


for t, k in KN.items():
    big, dia = t == "l", 2 * max(p[0] for p in k["rz"])
    P.part(
        f"knob_{t}",
        k["word"],
        "knob",
        dict(
            dia=drw(dia, "DRAW", "outer circle; the same on three solved photos", 0.2),
            h=drw(
                18.9,
                "FDIM",
                "number on the sister's drawing; 18.5 to 19.2 on its rear photo and 18.9 +- 0.5 on the photos of this unit",
                0.4,
            ),
            top_dia=photo(2 * k["disc"], "UFL+UFR", "flat grey disc inside the ends of the grooves", 0.4),
        ),
        dims=dict(
            skirt_h=photo(3.0, "T226", "smooth straight foot below the shoulder", 0.4),
            body_dia_low=photo(2 * k["rz"][5][0], "T226", "above the shoulder, outline from behind", 0.3),
            body_dia_high=photo(2 * k["rz"][7][0], "T226", "below the rounded upper edge", 0.3),
            flutes=k["n"] - 1,
            flute_pitch_deg=photo(
                360 / k["n"],
                "UFL+UFR+UTOP",
                "rims unrolled on seven knobs: one groove every "
                + ("12 degrees" if big else "15 degrees")
                + ", the pointer takes one place",
                0.5,
            ),
            flute_w=photo(
                k["fw"], "UFL+T226", "grooves with a round bottom; at the rim groove and tooth are about equally wide", 0.2
            ),
            flute_depth=photo(0.73, "UFL+UFR", "seen at the rim", 0.3),
            flute_z0=photo(
                k["z0"],
                "UFL+UFR",
                "lower ends of the grooves, 8.0 to 8.9 on three knobs; 8.7 to 10.2 on the sister's rear photo: they end in a soft wave",
                0.8,
            ),
            pointer_w=photo(k["pw"], "UFL+UFR", "raised bar", 0.2),
            pointer_z0=photo(
                k["z1"], "UFL", "its lower end, a little below the grooves; two knobs with the pointer to the front", 0.7
            ),
            pointer_proud=photo(0.55, "UFR", "stands out of the side", 0.3),
            ring_of_dots_r=12.1 if big else 9.05,
            opening_dia=est(7.0, "plain hole for a 6 mm shaft, hidden under the knob", 1.0),
        ),
        profile=dict(
            kind="revolve",
            rz=k["rz"],
            solids=knob_shape(k),
            base="face of the top plate; the pointer looks to the rear",
            c="photo",
            src="T226+UFL",
            tol=0.3,
        ),
        look=dict(type="knob", style="fluted cone with pointer", cap_color=k["col"], body_color=k["col"], pointer_color=k["ptr"]),
        material="plastic" + (", metallised" if t == "g" else ", soft matt touch"),
        colour=k["col"],
        finish=(
            "mirror-like silver (chrome look), flat disc satin"
            if t == "g"
            else "matt black, soft; flat disc on top slightly greyer (#3a3b3d) with a fine grain"
        ),
        detail=[
            f"Used for {k['what']}.",
            "Slim cone: smooth foot with a soft shoulder, fluted above it, flat disc on top inside a rounded edge.",
            f"{k['n'] - 1} grooves with a soft lower end, open over the rim up to the flat disc, so the rim looks like a small cogwheel from above; the raised {'red' if t != 's' else 'white'} pointer runs over the upper edge.",
        ]
        + (["The body is the same as that of the small black knob."] if t == "g" else []),
        printed="nothing; the pointer is a coloured insert",
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=drw(300, "DRAW", "printed scale -120 to +120 degrees and the two end words at about +-150", 10),
        ),
        mount="pushed on the shaft of a potentiometer",
        refs=dict(
            l=[
                ("UFL", "LOW of channel 1", [150, 1200, 520, 1640]),
                ("UFR", "MASTER", [2560, 1280, 2800, 1510]),
                ("MKTOP", "straight from above"),
                ("T226", "outline from behind"),
                ("DRAW", "circles"),
            ],
            s=[
                ("UFL", "FX SEND of channels 1 and 2", [300, 1660, 560, 2000]),
                ("RKNOB", "from the front"),
                ("RKNOBTOP", "top"),
                ("RFX", "two of them from close"),
                ("T226", "outline from behind"),
            ],
            g=[
                ("UFR", "channels 1 to 3", [1090, 570, 1520, 850]),
                ("T226", "straight from behind"),
                ("MKTOP", "from above"),
                ("SV3", "all four"),
            ],
        )[t],
        build=[
            "Revolve the outline.",
            "Cut the grooves along the leaning side and over the rim to the disc, soft lower ends.",
            "Set the pointer in the free place and let it stand out 0.55 mm.",
            "Turn knob and pointer together.",
        ],
        unknown=["bore and shaft"],
    )

# ================================================================================== 5. FADER CAPS, TOGGLES, KEYS, LIGHTS, SOCKETS ON TOP
CAPH = 15.9
CAP_END = [
    [-6.1, 1.6],
    [-6.1, 2.2],
    [-3.75, 14.6],
    [-3.3, 15.5],
    [-2.3, CAPH],
    [2.3, CAPH],
    [3.3, 15.5],
    [3.75, 14.6],
    [6.1, 2.2],
    [6.1, 1.6],
]
CAP_FRONT = [
    [-10.0, 1.6],
    [-10.0, 2.2],
    [-9.35, 14.6],
    [-9.0, 15.5],
    [-8.7, CAPH],
    [8.7, CAPH],
    [9.0, 15.5],
    [9.35, 14.6],
    [10.0, 2.2],
    [10.0, 1.6],
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.0, "DRAW", "outline seen from above", 0.2),
            d=drw(12.2, "DRAW", "outline seen from above", 0.2),
            h=photo(
                CAPH,
                "UTOP+UFL+UFR",
                "model fitted to six caps on three solved photos; 14 to 15 on the sister's drawing, 16.4 on its rear photo",
                0.8,
            ),
            color="#1b1b1d",
            finish="matt",
            line=True,
            line_color="#e9e6dd",
        )
    ),
    dims=dict(
        starts_above_plate=photo(1.6, "RCAP+UFL", "thin gap under the cap", 0.6),
        top_w=drw(17.84, "DRAW", "upper edge", 0.3),
        top_d=drw(7.5, "DRAW", "between the outer edges of the two bevels; 6.5 at the flat top on the photos", 0.4),
        groove_w=drw(0.91, "DRAW", "groove with the line", 0.15),
        line_w=photo(1.1, "UTOP", "white line on the crossfader", 0.2),
        slot_w=drw(3.0, "DRAW", "slot", 0.1),
        stem_w=est(3.0, "metal or plastic lever inside, only a dark spot is seen", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=CAP_FRONT, d=12.2, within=dict(pts=CAP_END, d=24, turn=90)),
            dict(box=[24, 0.95, 20], at=[0, 0, 0], cut=True),
            dict(pts=[[r3(x * 0.985), r3(1.6 + (z - 1.6) * 0.98)] for x, z in CAP_FRONT], d=0.97, colour="#e9e6dd"),
            dict(box=[3.6, 1.2, 14.0], at=[0, 0, -8.0], colour="#2a2a2c"),
        ],
        base="face of the top plate",
        c="photo",
        src="DRAW+UFL",
        tol=0.5,
    ),
    look=dict(type="channel_fader"),
    material="black plastic with a white line laid into it",
    colour="#1b1b1d",
    finish="matt with bright, worn upper edges",
    detail=[
        "Five equal caps: four channel faders and, turned by 90 degrees, the crossfader.",
        "Both long sides lean inward to a flat top with two bevelled edges; the short ends are almost upright.",
        "A white line in a narrow groove runs across the top and down both ends; on the used unit it is worn grey-brown on the channel faders.",
        "The white line stands on the printed scale: at 0 it lies on y 320, at 10 on y 260. The manual draws the caps 2.6 mm further back.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=pub(60, "SHEET", "channel faders; the crossfader moves 45 mm along x")),
    mount="pushed on the lever of the fader; pulled off to change the crossfader (manual)",
    refs=[
        ("UTOP", "three caps and the crossfader", [380, 2570, 1500, 3080]),
        ("UFL", "channels 1 and 2", [360, 2780, 1410, 3230]),
        ("UFR", "channel 4 and crossfader"),
        ("RCAP", "low along the front edge"),
        ("DRAW", "outline from above"),
    ],
    build=[
        "Pull up the front outline and keep what also lies in the end outline.",
        "Cut the narrow groove and lay the white line in it.",
        "Dark lever below it.",
    ],
    unknown=["lever inside"],
)
LV = dict(L=11.9, p=5.2)


def lever(px, deg, r=2.45):
    a = math.radians(deg)
    return [
        dict(
            rz=[[0.9 * r, 0], [0.97 * r, 6], [r, LV["L"] - 0.15], [r - 0.15, LV["L"]]],
            at=[px, 0, -LV["p"]],
            axis=[r3(math.sin(a)), 0, r3(math.cos(a))],
            metal=True,
        ),
        dict(rz=[[3.0, -9.0], [3.0, -4.0], [2.7, -3.6], [2.3, -3.6]], colour="#0b0b0c"),
    ]


for key, name, w, px, deg, pos, det in (
    (
        "toggle_2",
        "Input toggle, two positions",
        10.5,
        0.3,
        24.0,
        [-8, 24],
        ["Two positions: left = PHONO, nearly upright; right = LINE, leaning."],
    ),
    (
        "toggle_3",
        "Toggle, three positions",
        14.0,
        0.0,
        0.0,
        [-34, 0, 34],
        [
            "Three positions: left, upright in the middle, right.",
            "Used for the inputs of channels 3 and 4 (PHONO, LINE, MICRO) and for A / OFF / B of all channels.",
        ],
    ),
):
    P.part(
        key,
        name,
        "switch",
        dict(
            dia=drw(5.05, "DRAW", "round end of the lever; 4.9 on the photos", 0.2),
            h=photo(
                dict(toggle_2=5.7, toggle_3=6.7)[key],
                "UFR+UFL+T226",
                "middle of the end above the plate in the position drawn; 6.4 on the sister's rear photo",
                0.5,
            ),
        ),
        dims=dict(
            opening_w=drw(w, "DRAW", "slot with round ends, along x", 0.2),
            opening_d=drw(6.5, "DRAW", "same, along y", 0.2),
            opening_corner_r=3.24,
            length_from_pivot=photo(LV["L"], "UFL+UFR", "worked out from the ends of eight levers", 1.0),
            pivot_below_plate=photo(LV["p"], "UFL+UFR", "same", 1.0),
            pivot_x=photo(px, "UFR", "from the middle of the slot", 0.6),
            tilt_deg=photo(max(pos), "UFL+UFR", "to the right", 4),
            lean_height=(
                photo(4.7, "UFL", "middle of the end when it leans far over", 0.4)
                if key == "toggle_3"
                else photo(6.6, "UFR", "middle of the end in the position PHONO", 0.5)
            ),
        ),
        profile=dict(
            kind="solids",
            solids=lever(px, deg),
            base=f"upper face of the plate, middle of the slot; drawn {'in the position LINE, 24 degrees to the right' if key == 'toggle_2' else 'upright in the middle'}; for the other positions turn it about the pivot {LV['p']} below the plate",
            c="photo",
            src="UFL+UFR",
            tol=0.4,
        ),
        look=dict(type="switch", style="toggle", cap_color="#cfd2d6"),
        material="metal, nickel plated",
        colour="#cfd2d6",
        finish="polished side, flat end with fine turning rings",
        detail=det
        + ["The lever comes out of a deep dark slot; no nut on the plate. A round black step is just seen at its foot."],
        motion=dict(
            kind="toggle",
            axis="y",
            positions=len(pos),
            tilt_deg=pos,
            sign="positive = the end moves to the right",
            pivot="pivot_x from the middle of the slot, pivot_below_plate under the upper face",
        ),
        refs=[
            ("UFR", "input toggles", [1150, 540, 1560, 710]),
            ("UFL", "A / OFF / B of channels 1 and 2", [350, 1940, 1060, 2160]),
            ("MKTOP", "all of them from above"),
            ("DRAW", "slots"),
        ],
        build=[
            "Round lever with a flat end.",
            "Slot with full round ends in the plate, black inside.",
            "Turn it about the pivot.",
        ],
        unknown=["switch body under the plate"],
    )
P.part(
    "send_toggle",
    "PRE/POST toggle",
    "switch",
    dict(
        dia=drw(2.25, "DRAW", "round tip", 0.2),
        h=est(1.5, "on the used unit the tip lies about level with the plate; sight lines to it give 0 to 3", 1.5),
    ),
    dims=dict(
        opening_w=drw(3.25, "DRAW", "slot with round ends, along x", 0.15),
        opening_d=drw(8.0, "DRAW", "same, along y", 0.2),
        opening_corner_r=1.6,
        tip_offset_y=drw(2.55, "DRAW", "tip toward the rear = PRE, toward the player = POST", 0.4),
        tilt_deg=est(20, "from the offset of the tip and a pivot about 5.5 below the plate", 6),
        pivot_below_plate=est(5.5, "not seen", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.0, 0], [1.12, 6.4], [0.95, 7.1], [0.5, 7.4]],
                at=[0, 0, -5.5],
                axis=[0, r3(-math.sin(math.radians(20))), r3(math.cos(math.radians(20)))],
                metal=True,
            )
        ],
        base="upper face of the plate, middle of the slot; drawn in the position PRE; for POST turn it to the other side",
        c="drw",
        src="DRAW",
        tol=0.8,
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9ccd0"),
    material="metal, nickel plated",
    colour="#c9ccd0",
    finish="polished, domed tip",
    detail=[
        "Moves along y: rear = PRE, front = POST.",
        "Tiny lever deep in its slot: from above one sees a bright dot in a dark slit.",
    ],
    motion=dict(
        kind="toggle",
        axis="x",
        positions=2,
        tilt_deg=[20, -20],
        sign="positive = the end moves to the rear",
        pivot="middle of the slot, pivot_below_plate under the upper face",
    ),
    refs=[("UFL", "channels 1 and 2", [195, 1880, 260, 1990]), ("MKTOP", "from above"), ("DRAW", "slot and lever")],
    build=["Small lever with a domed tip, tilted.", "Slot with full round ends in the plate."],
    unknown=["exact height of the tip"],
)
P.part(
    "pfl_key",
    "Round key with a light window",
    "button",
    dict(
        dia=photo(9.85, "UFL+UFR", "silver disc; drawn 9.9", 0.2),
        h=photo(3.0, "UFL+UFR", "released; model laid over PFL 1 and REVERSE", 0.6),
    ),
    dims=dict(
        opening_dia=drw(11.0, "DRAW", "hole in the plate", 0.15),
        top_edge_r=photo(0.4, "UFL", "rounded edge", 0.2),
        h_latched=est(1.0, "pressed in; measured on the same key of the WARM2", 0.5),
        window_mid_r=photo(3.58, "UFR+W2END", "middle of the curved window, toward the rear edge", 0.3),
        flat_dia=drw(8.83, "DRAW", "inner circle: flat inside the rounded edge", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[9.85, 6.0], at=[0, 0, -3.0], round=0.4),
            dict(xy=band(3.0, 4.16, -37.5, 37.5), h=1.0, at=[0, 0, 2.7], cut=True),
        ],
        base="upper face of the plate, key released",
        c="photo",
        src="UFL+UFR",
        tol=0.4,
    ),
    look=dict(type="button", style="round metal", cap_color="#c8c9cb", light="#ff9a2a"),
    material="plastic with a metal finish or aluminium",
    colour="#c8c9cb",
    finish="satin silver, flat top",
    detail=[
        "Used for PFL (four), FX PFL, L+R and REVERSE.",
        "Push in and it stays lower and lights; push again and it comes back.",
        "The light is a curved window near the rear edge: piece pfl_window. Lit it looks orange in the dark and pale yellow in daylight.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(2.0, "as on the WARM2", 0.6), latching=True),
    refs=[
        ("UFL", "PFL 1", [320, 1650, 480, 1760]),
        ("UFR", "REVERSE", [1490, 2710, 1590, 2820]),
        ("RFX", "FX PFL from close"),
        ("RDARK", "lit"),
        ("DRAW", "circles"),
    ],
    build=["Cylinder with top_edge_r.", "Cut the curved window (see pfl_window)."],
    unknown=["metal or plated plastic"],
)
P.part(
    "pfl_window",
    "Light window of the round key",
    "lens",
    dict(
        w=drw(4.8, "DRAW", "from tip to tip; 4.5 on the same key of the WARM2", 0.4),
        d=photo(1.16, "UFR", "width of the curved slot", 0.25),
        h=est(0.3, "only its face is seen", 0.2),
    ),
    dims=dict(
        r_inner=photo(3.0, "UFR+W2END", "from the axis of the key", 0.3),
        r_outer=photo(4.16, "UFR+W2END", "from the axis of the key", 0.3),
        half_angle_deg=photo(37.5, "UFR", "to each side of the rear direction", 4),
    ),
    profile=dict(
        kind="outline",
        xy=[[a, r3(b + 3.5)] for a, b in band(3.02, 4.14, -37.2, 37.2)],
        h=0.3,
        base="floor of its slot; the point is 3.5 mm behind the axis of the key",
        c="photo",
        src="UFR",
        tol=0.3,
    ),
    look=dict(type="lens"),
    light=dict(colour="#ff9a2a", where="whole window", off="dark (#1d1b1a)"),
    material="clear plastic, tinted",
    colour="#1d1b1a",
    finish="level with the face of the key",
    refs=[("UFR", "off", [1490, 2710, 1590, 2820]), ("RFX", "off, from close"), ("RDARK", "lit"), ("RLIT", "lit")],
    build=["Curved slot about the axis of the key, half_angle_deg to each side.", "Emission when the key is latched."],
)
P.part(
    "cut_in",
    "CUT IN adjuster, sunk",
    "knob",
    dict(
        dia=photo(5.8, "UFL+UFR", "round top seen in its hole; drawn as circles of 6.5 and 5.25", 0.4),
        h=photo(1.2, "UFL+UFR", "sight lines from two sides meet here", 0.6),
    ),
    dims=dict(
        opening_dia=drw(7.5, "DRAW", "hole in the plate; 7.8 on the photos", 0.3),
        notch_w=drw(0.8, "DRAW", "pointer notch at the edge", 0.2),
        notch_len=drw(1.6, "DRAW", "same", 0.3),
        below_plate=est(6.0, "not seen", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[2.9, -6.0], [2.9, 0.9], [2.65, 1.2]]), dict(box=[0.8, 1.6, 1.0], at=[0, -2.1, 0.8], cut=True)],
        base="face of the top plate; its notch looks to the rear",
        c="photo",
        src="UFL+UFR",
        tol=0.5,
    ),
    look=dict(type="knob", style="trimmer", cap_color="#1a1a1b"),
    material="black plastic",
    colour="#1a1a1b",
    finish="matt",
    detail=[
        "A small black shaft that ends about level with the plate in a dark hole; turned with the fingertip or a screwdriver."
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=drw(300, "DRAW", "ring of ten small dots and the words XF OFF at the right end", 15)
    ),
    refs=[
        ("UFL", "from the front left", [2780, 2530, 2920, 2650]),
        ("UFR", "from the front right", [1400, 2870, 1510, 2970]),
        ("MKTOP", "from above"),
        ("DRAW", "circles and notch"),
    ],
    build=["Shaft in a 7.5 mm hole, small pointer notch."],
    unknown=["length below the plate"],
)
P.part(
    "power_led",
    "Power light",
    "led",
    dict(dia=drw(3.2, "DRAW", "circle", 0.15), h=photo(0.6, "UFR+UTOP", "flat dome just above the plate", 0.4)),
    dims=dict(opening_dia=drw(3.3, "DRAW", "hole, filled by the light", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[1.6, -2.0], [1.6, 0.1], [1.35, 0.42], [0.8, 0.57], [0.0, 0.6]],
        base="face of the plate",
        c="photo",
        src="UFR",
        tol=0.4,
    ),
    look=dict(type="lamp", light="#7ee23a"),
    light=dict(
        colour="#7ee23a",
        where="whole light",
        off="grey-violet, see-through (#7d7985)",
        conf="est: never seen lit; green on the WARM2 of the same maker",
    ),
    material="clear LED or light guide",
    colour="#7d7985",
    finish="clear, smooth",
    refs=[("UTOP", "off", [2500, 680, 2550, 720]), ("UFR", "off", [2700, 1250, 2770, 1290]), ("MKTOP", "off")],
    build=["Flat dome in a 3.3 mm hole."],
    unknown=["its colour when it is on"],
)
LIME, RED = "#dcec3c", "#ff4a3c"
P.part(
    "meter_bar",
    "Light bar of a level meter",
    "led",
    dict(
        w=photo(1.6, "UTOP+MKTOP", "milky bar seen in the slot", 0.25),
        d=drw(66.2, "DRAW", "length seen", 0.3),
        h=est(2.0, "only its upper face is seen", 1),
    ),
    dims=dict(
        opening_w=drw(1.8, "DRAW", "slot in the plate", 0.15),
        opening_d=drw(66.4, "DRAW", "same, y 65.8 to 132.2", 0.2),
        opening_corner_r=est(0.2, "small corner radius", 0.2),
        below_plate=photo(0.6, "UTOP+UFR", "upper face of the bar below the plate, by its shadow line", 0.4),
        segment_pitch=drw(5.5, "DRAW", "numbers beside the bar", 0.05),
    ),
    look=dict(type="led_meter", style="light bar"),
    light=dict(colour=LIME, where="12 segments, a faint line between them", off="milky grey (#4b484c)"),
    material="milky plastic",
    colour="#4b484c",
    finish="matt",
    detail=[
        "Twelve segments, each 5.5 mm long, centred on its printed number (+10 to -38).",
        "Read segment by segment on a photo in the dark: +10, 7, 4, 2 and 0 are red, -2 and below yellow-green. The -2 segment looks in between.",
    ],
    refs=[("RDARK", "lit"), ("RLIT", "lit"), ("UTOP", "off, from close", [2050, 660, 2260, 800]), ("MKTOP", "off")],
    build=["Slot in the plate, bar 0.6 mm below the surface.", "Twelve emission zones, colours in leds.colors (rear to front)."],
)
RT = [[4.03, 0], [4.03, 4.7], [3.75, 5.0], [3.1, 5.0], [3.1, 0.8]]
P.part(
    "rca_shell_top",
    "RCA socket REC OUT, nickel sleeve",
    "socket",
    dict(
        dia=drw(8.06, "DRAW", "drawn 8.25; the same socket measures 8.06 on the WARM2", 0.25),
        h=photo(
            5.0,
            "UFL+UFR",
            "bright rim above the plate, model laid over the left one on two photos; 5.5 on the sister's rear photo",
            0.5,
        ),
    ),
    dims=dict(
        opening_dia=drw(10.5, "DRAW", "hole in the plate", 0.2),
        sleeve_inner_dia=photo(6.2, "UFR", "where the insulator begins", 0.3),
        hole_dia=drw(3.4, "DRAW", "hole for the plug pin", 0.3),
        pair_pitch=drw(14.0, "DRAW", "L to R", 0.1),
    ),
    profile=dict(kind="revolve", rz=RT, base="face of the top plate", c="photo", src="UFR", tol=0.4),
    look=dict(type="socket", style="rca_white"),
    material="brass, nickel plated",
    colour="#cfd2d6",
    finish="bright nickel",
    detail=["White insulator = L, red = R.", "The side of the sleeve mirrors the black plate, so mostly its bright rim is seen."],
    standard="rca_jack_pcb_stacked_pair_rcj22",
    refs=[
        ("UFR", "both", [2740, 1010, 2960, 1160]),
        ("UTOP", "both", [2420, 430, 2620, 550]),
        ("MKTOP", "from above"),
        ("DRAW", "circles"),
        ("S_RCA", "standard sizes"),
    ],
    build=["Revolve the sleeve.", "Put collar and insulator in."],
    unknown=["exact make"],
)
P.part(
    "combo",
    "XLR / 6.35 mm combo socket for the microphone",
    "socket",
    dict(
        dia=photo(23.4, "MKTOP+UTOP", "outer collar, 23.0 to 23.5; drawn 24.0", 0.4),
        h=photo(3.5, "UFR+UFL", "collar above the plate, model laid over two photos; 3.8 on the sister's rear photo", 0.5),
    ),
    dims=dict(
        bore_dia=drw(19.93, "DRAW", "dark ring gap, outside", 0.3),
        insert_dia=drw(15.0, "DRAW", "round insert; 15.5 on the photos", 0.4),
        jack_hole_dia=photo(6.6, "UFR", "middle hole", 0.4),
        side_hole_r=drw(1.15, "DRAW", "three lobes: left, front and rear", 0.3),
        latch_w=photo(
            10.6,
            "UTOP+UFL+UFR",
            "PUSH plate along y; one shape fitted to three solved photos, 10.5 on the maker's picture, drawn 9.2",
            0.5,
        ),
        latch_len=photo(5.9, "UTOP+UFL+UFR", "along x, 246.3 to 252.2; drawn 245.6 to 250.4", 0.5),
        latch_top=photo(8.8, "UTOP+UFL+UFR", "middle of its face above the plate", 0.9),
        latch_tilt_deg=photo(14, "UTOP+UFL+UFR", "it rises to the right", 8),
        gap_depth=est(12.0, "room for the plug; not seen", 4),
        opening_dia=est(23.2, "hidden under the collar", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [9.97, -12.0],
                    [11.2, -12.0],
                    [11.2, 0],
                    [11.7, 0],
                    [11.7, 3.0],
                    [11.3, 3.5],
                    [10.4, 3.5],
                    [9.97, 3.1],
                    [9.97, -12.0],
                ]
            ),
            dict(cyl=[21.0, 1.0], at=[0, 0, -12.5], colour="#070708"),
            dict(cyl=[15.2, 14.9], at=[0, 0, -12.0], colour="#2a2b2e"),
            dict(cyl=[6.6, 12.0], at=[0, 0, -8.0], cut=True, colour="#050506"),
            dict(cyl=[2.3, 12.0], at=[-3.45, 0, -8.0], cut=True, colour="#050506"),
            dict(cyl=[2.3, 12.0], at=[0, -3.45, -8.0], cut=True, colour="#050506"),
            dict(cyl=[2.3, 12.0], at=[0, 3.45, -8.0], cut=True, colour="#050506"),
            dict(
                pts=[[10.1, -3.0], [10.7, -3.0], [10.9, 3.6], [12.4, 8.0], [12.0, 8.6], [10.3, 3.9]],
                d=4.2,
                colour="#c9cacb",
                metal=True,
            ),
            dict(
                pts=[[11.35, 7.35], [17.25, 8.82], [17.25, 9.55], [11.35, 8.07]],
                d=10.6,
                within=dict(
                    xy=[
                        [11.35, -3.6],
                        [11.9, -5.1],
                        [14.3, -5.3],
                        [16.4, -4.3],
                        [17.25, 0],
                        [16.4, 4.3],
                        [14.3, 5.3],
                        [11.9, 5.1],
                        [11.35, 3.6],
                    ],
                    h=14.0,
                ),
                colour="#d8d8d4",
                metal=True,
            ),
            dict(box=[0.7, 1.0, 6.0], at=[9.3, -4.4, -2.0], colour="#c9cacb", metal=True),
            dict(box=[0.7, 1.0, 6.0], at=[9.3, 4.4, -2.0], colour="#c9cacb", metal=True),
        ],
        base="face of the top plate; the PUSH plate points to the right",
        c="photo",
        src="DRAW+UFR",
        tol=0.5,
    ),
    look=dict(type="socket", style="combo"),
    material="black plastic, nickel plated release plate",
    colour="#1a1b1d",
    finish="satin black; insert a little greyer; bright plate with PUSH pressed into it, read from the right",
    detail=[
        "Microphone for channel 4; the printed line leads from the word MICRO to it.",
        "Middle hole with three lobes; two short bright springs show beside the plate at the edge of the collar.",
        "The PUSH plate stands free, about 5 mm above the collar, on a bent neck; press it to release a plug.",
    ],
    standard="combo_neutrik_ncj6fi_ncj10fi",
    refs=[
        ("UFR", "from the front right", [2370, 870, 2620, 1060]),
        ("UTOP", "from above", [2050, 390, 2290, 580]),
        ("MKTOP", "from above"),
        ("DRAW", "circles and plate"),
    ],
    build=["Collar ring, dark gap, insert with its four holes.", "PUSH plate at the right."],
    unknown=["depth of the gap", "make"],
)
hexa = lambda af: [
    [r3(af / math.sqrt(3) * math.cos(math.radians(60 * i))), r3(af / math.sqrt(3) * math.sin(math.radians(60 * i)))]
    for i in range(6)
]
P.part(
    "jack_6_35",
    "6.35 mm headphone socket with nut",
    "socket",
    dict(
        dia=photo(9.0, "UTOP+UFR", "bright end of the threaded sleeve; drawn 9.5", 0.4),
        h=photo(
            8.0, "UTOP+UFR", "its rim: sight lines from two photos meet at 8.3; the shop photos show the long black neck too", 1.0
        ),
    ),
    dims=dict(
        nut_af=photo(13.3, "UTOP+UFR", "13.0 on the photos, 13.65 drawn", 0.5),
        nut_h=photo(2.4, "SV2+UFR", "bright hexagon", 0.6),
        washer_dia=drw(16.5, "DRAW", "thin dark washer under the nut, hardly seen on the photos", 0.4),
        hole_dia=drw(6.4, "DRAW", "bore", 0.2),
        opening_dia=est(10.0, "hidden under the washer", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[5.0, 0], [8.25, 0], [8.25, 0.4], [5.0, 0.4], [5.0, 0]], colour="#141416"),
            dict(
                xy=hexa(13.3),
                holes=[arc(4.6, 0, 345, 23)],
                h=2.4,
                at=[0, 0, 0.4],
                within=dict(rz=[[7.9, 0], [7.9, 2.0], [6.6, 2.8]]),
                metal=True,
            ),
            dict(rz=[[3.2, -10.0], [4.6, -10.0], [4.6, 6.8], [3.2, 6.8], [3.2, -10.0]], colour="#17181a"),
            dict(rz=[[3.2, 6.7], [4.5, 6.7], [4.5, 7.6], [4.1, 8.0], [3.4, 8.0], [3.2, 7.7], [3.2, 6.7]], metal=True),
            dict(cyl=[6.6, 0.5], at=[0, 0, -10.4], colour="#050506"),
        ],
        base="face of the top plate",
        c="photo",
        src="UTOP+SV2",
        tol=0.7,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="black plastic sleeve with a bright metal end, metal nut",
    colour="#cfd1d4",
    finish="polished nut and rim, black thread between them",
    detail=[
        "The sleeve stands about 8 mm out of the plate: a black thread with a bright ring at its end.",
        "On the used unit it sits 1.5 mm nearer to the player than drawn.",
    ],
    refs=[
        ("UTOP", "from above"),
        ("UFR", "from the front right", [1660, 3230, 1830, 3400]),
        ("SV2", "from the front: sleeve and nut"),
        ("SV3", "from the right"),
        ("DRAW", "circles and hexagon"),
    ],
    build=["Washer, hexagon nut, sleeve, bright ring.", "Dark bore."],
    unknown=["make"],
)
P.part(
    "jack_3_5",
    "3.5 mm headphone socket",
    "socket",
    dict(
        dia=drw(5.5, "DRAW", "black nose; the hole round it is 7.5", 0.2),
        h=est(0.2, "about level with the plate, a dark ring round it", 0.5),
    ),
    dims=dict(hole_dia=photo(3.6, "UFR", "bore", 0.4), opening_dia=drw(7.5, "DRAW", "hole in the plate", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.8, -10.0], [2.75, -10.0], [2.75, 0.0], [2.55, 0.2], [2.1, 0.2], [1.8, -0.1], [1.8, -10.0]]),
            dict(cyl=[3.8, 0.4], at=[0, 0, -10.3], colour="#050506"),
        ],
        base="face of the top plate",
        c="drw",
        src="DRAW",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic",
    colour="#17181a",
    finish="satin; bright springs just seen in the bore",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("UFR", "from the front right", [1780, 3100, 1880, 3200]),
        ("SV3", "from the right"),
        ("MKTOP", "from above"),
        ("DRAW", "circles"),
    ],
    build=["Black nose in a 7.5 mm hole."],
    unknown=["height against the plate"],
)

# ==================================================================================================== 6. SOCKETS AND MAINS PARTS OF THE REAR
# The same sockets as on the WARM2 and the NUO4.0F: measured there from close, places from the rear drawing of this unit.
REAR_REFS = [
    ("ROUT", "on this mixer, outputs"),
    ("RIN", "on this mixer, inputs"),
    ("T226", "sister model NUO4.0F, straight from behind"),
    ("W2END", "WARM2, from close"),
    ("RDRAW", "place and outline"),
]
RCA_RZ = [[4.03, 0], [4.03, 5.9], [3.75, 6.2], [3.1, 6.2], [3.1, 0.8]]
for key, col, fin, where in (
    ("nickel", "#cfd2d6", "bright nickel", "LINE, FX, BOOTH and MASTER sockets"),
    ("gold", "#d3a24c", "gold plated", "the four PHONO sockets"),
):
    P.part(
        f"rca_shell_{key}",
        f"RCA socket, {key} sleeve",
        "socket",
        dict(
            dia=photo(8.06, "W2END", "sleeve; 7.98 in the drawing, 8.3 on the Same Sky sheet", 0.2),
            protrude=photo(
                6.2, "W2REAR+W2END", "end of the sleeve in front of the rear panel; WARM4 drawing 5.8 to the wood", 0.4
            ),
        ),
        dims=dict(
            sleeve_inner_dia=photo(6.2, "W2END", "where the coloured insulator begins", 0.2),
            sleeve_end_bevel=photo(0.3, "W2END", "bright edge", 0.15),
            hole_dia=photo(3.4, "W2END", "hole in the insulator for the plug pin", 0.2),
            pair_pitch=drw(14.0, "RDRAW", "white above red; the same on the Same Sky sheet", 0.1),
        ),
        profile=dict(kind="revolve", rz=RCA_RZ, base="face of the rear panel", c="photo", src="W2END+W2REAR", tol=0.3),
        look=dict(type="socket", style="rca_white"),
        material="brass, plated",
        colour=col,
        finish=fin,
        detail=[
            f"Used for {where}.",
            "Stands in the black collar of the block (piece rca_collar) and holds the coloured insulator.",
        ],
        standard="rca_jack_pcb_stacked_pair_rcj22",
        refs=REAR_REFS,
        build=["Revolve the outline: a sleeve, open to 0.8 mm above the panel.", "Put the insulator in."],
        unknown=["exact make"],
    )
P.part(
    "rca_collar",
    "Black collar round an RCA sleeve",
    "other",
    dict(
        dia=photo(10.1, "W2END", "in the 10.3 mm hole of the panel; 10.2 on the Same Sky sheet", 0.2),
        h=est(1.5, "collar of 1.4 on the sheet (std:rca_jack_pcb_stacked_pair_rcj22), its face 0.2 in front of the panel", 0.4),
    ),
    dims=dict(above_panel=photo(0.2, "W2END+W2REAR", "almost level", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[5.05, 0], [5.05, 1.4], [4.95, 1.5]],
        base="1.3 mm behind the face of the rear panel",
        c="photo",
        src="W2END",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="ABS plastic",
    colour="#17181a",
    finish="matt black",
    detail=[
        "Two collars, one above the other, belong to one moulded block behind the panel (16 x 27.4 mm on the Same Sky sheet); one black screw at its right holds it."
    ],
    standard="rca_jack_pcb_stacked_pair_rcj22",
    refs=REAR_REFS,
    build=["Disc with a small bevel; the sleeve comes out of its middle."],
)
for key, col in (("white", "#f3f3f0"), ("red", "#e23a22")):
    P.part(
        f"rca_insulator_{key}",
        f"RCA insulator, {key}",
        "other",
        dict(dia=photo(6.1, "W2END", "coloured ring", 0.2), h=est(5.0, "fills the sleeve behind its end", 1)),
        profile=dict(
            kind="revolve",
            rz=[[3.05, 0], [3.05, 5.0], [1.7, 5.0], [1.7, 0.4]],
            base="floor of the sleeve, 0.9 in front of the panel",
            c="est",
            src=None,
            tol=0.5,
        ),
        dims=dict(
            hole_dia=photo(3.4, "W2END", "for the plug pin", 0.2),
            sunk=est(0.3, "a little behind the end of the sleeve, by eye", 0.3),
            contact_dia=est(3.2, "spring contact inside, not seen well", 0.3),
        ),
        look=dict(type="ring"),
        material="PBT plastic",
        colour=col,
        finish="satin",
        detail=["White is the upper socket (L), red the lower one (R)."],
        refs=REAR_REFS,
        build=["Ring inside the sleeve, dark hole with a metal spring in it."],
    )
XLR = [[10.76, -12.7], [10.76, 1.1], [10.46, 1.4], [8.45, 1.4], [8.45, -12.6]]
P.part(
    "xlr_male",
    "XLR male socket",
    "socket",
    dict(
        dia=photo(21.5, "W2END", "black collar, 21.5 on two WARM2 units; 22.0 on the Neutrik drawing", 0.2),
        protrude=photo(1.4, "W2REAR+S_XLR", "collar 2.7 mm high behind a 1.3 mm panel", 0.4),
    ),
    dims=dict(
        recess_dia=photo(23.0, "W2END", "hole in the panel", 0.3),
        cavity_dia=photo(16.9, "W2END", "inside", 0.3),
        cavity_depth=est(14.0, "room for the 15 mm plug nose; not on the sheet", 3),
        latch_strip_w=photo(
            5.4,
            "W2END",
            "spring strip in the upper edge of the cavity, 36 degrees of the circle; gold there, not seen lit on this mixer",
            0.3,
        ),
        latch_strip_t=photo(0.6, "W2END", "from 8.3 to 8.95 from the axis", 0.2),
        key_groove_w=photo(2.7, "W2END", "pointed groove in the inner edge at the upper right, 47 degrees from the top", 0.4),
        key_groove_depth=photo(1.0, "W2END", "same", 0.3),
        screw_offset=photo(
            9.9,
            "W2END+S_XLR",
            "screws at the upper left and lower right, 19.8 x 19.8 mm apart; drawn 22.5 x 20.5, which is wrong",
            0.2,
        ),
        scallop_r=photo(4.0, "W2END", "two hollows in the collar, round the middle of each screw; they reach 0.75 into it", 0.2),
        pin_dia=photo(2.4, "S_XLR+W2END", "three pins", 0.2),
        pin_circle_r=photo(4.05, "S_XLR+W2END", "two pins above (left and right), one below", 0.2),
    ),
    profile=dict(
        kind="solids",
        rz=XLR,
        solids=[dict(rz=XLR)]
        + [dict(cyl=[8.0, 6.0], at=[s * 9.9, s * 9.9, -2.0], cut=True) for s in (-1, 1)]
        + [
            dict(
                xy=[arc(8.3, 37.5, 38, 1)[0], arc(9.55, 47, 48, 1)[0], arc(8.3, 56, 57, 1)[0]], h=14.0, at=[0, 0, -12.0], cut=True
            ),
            dict(xy=band(8.2, 9.0, -17.5, 19.5), h=14.0, at=[0, 0, -12.0], cut=True),
        ]
        + [dict(xy=band(8.35, 8.95, -17, 19), h=12.9, at=[0, 0, -12.0], colour="#2b2b2d", metal=True)],
        base="face of the rear panel; below zero = the cavity, which reaches into the case (its depth is an estimate); x to the right seen from behind, y down",
        c="photo",
        src="W2END+S_XLR",
        tol=0.3,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, bright pins",
    colour="#17181a",
    finish="satin black collar; the inside is black",
    detail=[
        "Two hollows in the collar make room for the two screw heads.",
        "A spring strip lies at the top of the cavity (gold on the WARM2, dark on the photos of this mixer), a key groove at its upper right.",
        "R is on the left seen from behind.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=REAR_REFS,
    build=["Revolve the collar.", "Cut the two scallops and the cavity.", "Add the pins and the latch strip."],
    unknown=["depth of the cavity"],
)
P.part(
    "xlr_pin",
    "Pin of the XLR socket",
    "other",
    dict(dia=photo(2.4, "S_XLR+W2END", "pin", 0.2), h=est(12.0, "from the floor of the cavity to just behind the collar", 3)),
    dims=dict(tip_r=est(0.8, "rounded tip", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[1.2, 0], [1.2, 11.2], [1.0, 11.65], [0.6, 11.93], [0.0, 12.0]],
        base="floor of the cavity",
        c="est",
        src=None,
        tol=0.5,
    ),
    look=dict(type="pin"),
    material="brass, nickel or silver plated (bright white tips on the photos of this mixer; gold on the WARM2)",
    colour="#cfd0d0",
    finish="polished",
    refs=REAR_REFS,
    build=["Cylinder with a round tip."],
)
GND_RZ = [
    [4.0, 0],
    [4.0, 7.6],
    [5.8, 7.6],
    [6.07, 7.85],
    [6.07, 9.6],
    [5.85, 10.5],
    [5.4, 11.25],
    [4.85, 11.75],
    [4.3, 11.95],
    [0.0, 12.0],
]
P.part(
    "ground_screw",
    "Ground screw (GND)",
    "terminal",
    dict(
        dia=photo(12.15, "MKTOP+W2END", "head; 11.9 on the maker's top picture, 12.0 drawn", 0.3),
        protrude=photo(
            12.0,
            "MKTOP+W4DIM",
            "flat end in front of the rear panel: 12.2 worked out from the maker's top picture, 12.0 in the WARM4 drawing",
            0.5,
        ),
    ),
    dims=dict(
        head_thickness=photo(4.4, "MKTOP", "seen from above beyond the rear edge", 0.4),
        neck_dia=photo(7.9, "MKTOP", "7.8 there, 8.1 in the WARM4 drawing", 0.3),
        face_dia=photo(8.6, "RIN", "satin flat face inside the round bright edge", 0.8),
        edge_r=photo(1.8, "MKTOP+RIN", "strongly rounded front edge", 0.5),
    ),
    profile=dict(kind="revolve", rz=GND_RZ, base="face of the rear panel", c="photo", src="MKTOP+RIN", tol=0.4),
    look=dict(type="terminal", style="ground"),
    material="brass, nickel plated",
    colour="#c8cacd",
    finish="polished round edge and neck, satin flat end",
    detail=[
        "Mushroom-shaped thumb nut on a post; unscrew it to clamp the ground wires of the turntables.",
        "Smooth on this mixer: no knurl is seen on any picture (the WARM2 and WARM4 have a knurled one of the same size).",
    ],
    refs=[
        ("RIN", "both, from close"),
        ("MKTOP", "both from above, beyond the rear edge", [185, 35, 235, 75]),
        ("RDRAW", "circles"),
        ("W4DIM", "side view of the same size"),
    ],
    build=["Revolve the outline."],
    unknown=["thread inside"],
)
# Mains input: every place is counted from the middle of its frame, x to the right as seen from behind, y down, height outward.
MOUTH = (
    [[-12.6, -5.55]]
    + [[round(-9.6 + 3.0 * a, 3), round(-5.55 + 3.0 * b, 3)] for a, b in arc(1, -90, 0, 5)][1:]
    + [[round(9.6 + 3.0 * a, 3), round(-5.55 + 3.0 * b, 3)] for a, b in arc(1, 0, 90, 5)]
    + [[12.6, 3.45], [7.5, 8.55], [-7.5, 8.55], [-12.6, 3.45]]
)
P.part(
    "mains_module",
    "Mains module: frame with inlet",
    "socket",
    dict(
        w=photo(30.5, "W2END", "frame; the same on the Qualtek sheet", 0.4),
        hgt=photo(50.4, "W2END", "frame; 50.0 on the Qualtek sheet", 0.4),
        protrude=photo(3.0, "W2REAR+S_IEC", "frame in front of the panel", 0.4),
    ),
    dims=dict(
        corner_r=photo(2.8, "W2END", "corners of the frame", 0.4),
        inlet_w=photo(25.2, "W2END+S_IEC", "mouth", 0.4),
        inlet_h=photo(17.1, "W2END+S_IEC", "mouth", 0.4),
        inlet_below_middle=photo(14.4, "W2END", "middle of the mouth below the middle of the frame", 0.3),
        inlet_corner_cut=photo(5.1, "W2END+S_IEC", "45 degree cuts of the two lower corners", 0.4),
        inlet_upper_corner_r=photo(3.0, "W2END+S_IEC", "upper corners", 0.5),
        inlet_depth=est(
            17.0,
            "std:iec_c14_switch_fuse_snap_in; the tips of the blades, 5 and 2 mm behind the face, are where this puts them on W2REAR",
            1,
        ),
        switch_bezel_w=photo(20.6, "W2END", "raised frame of the switch; the dark line round it is 21.1 wide", 0.3),
        switch_bezel_h=photo(14.6, "W2END", "same; the dark line round it is 15.1 high", 0.3),
        switch_above_middle=photo(14.8, "W2END", "middle of the switch above the middle of the frame", 0.3),
        switch_opening_w=photo(16.2, "W2END", "opening for the rocker", 0.3),
        switch_opening_h=photo(11.2, "W2END", "same", 0.3),
        body_w=est(27.2, "0.15 smaller on each side than the 27.5 mm cut-out for this class", 0.4),
        body_h=est(46.2, "0.15 smaller on each side than the 46.5 mm cut-out for this class", 0.4),
        body_depth=est(28.0, "room for the switch and the solder tags; behind the panel and not seen", 8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0]] + bend(0.6, 3.0), w=30.5, d=50.4, r=2.8),
            dict(box=[27.2, 46.2, 28.5], r=3.0, at=[0, 0, -28.0]),
            dict(xy=MOUTH, h=20.0, at=[0, 14.4, -14.0], cut=True),
            dict(box=[21.1, 15.1, 3.0], r=0.5, at=[0, -14.8, 1.0], cut=True),
            dict(inset=[[0, 0]] + bend(0.3, 2.05), w=20.6, d=14.6, r=0.4, at=[0, -14.8, 0.95]),
            dict(box=[16.2, 11.2, 9.0], r=0.3, at=[0, -14.8, -5.0], cut=True),
            dict(box=[25.1, 8.75, 4.2], r=0.6, at=[0, -0.55, -0.2], cut=True),
            dict(box=[4.4, 4.0, 4.3], at=[0, 4.6, -0.3], cut=True),
        ],
        base="face of the rear panel; below zero = the body behind it (estimate)",
        c="photo",
        src="W2END+S_IEC",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec"),
    material="black thermoplastic",
    colour="#1d1e20",
    finish="fine satin texture",
    detail=[
        "One block from top to bottom: rocker switch in its own raised frame, fuse drawer, inlet.",
        "Snapped into the panel; no screws.",
    ],
    standard="iec_c14_switch_fuse_snap_in",
    refs=REAR_REFS,
    build=[
        "Frame with rounded corners and a body behind it.",
        "Cut the inlet mouth, 17 mm deep.",
        "Cut the line round the switch, add its frame, cut the opening for the rocker.",
        "Cut the seat of the drawer and of its finger tab.",
        "Place rocker, drawer and blades.",
    ],
    unknown=["make"],
)
# The rocker is one rigid body with a hollow face (part of a circle). Drawn off: the O side, on the left, lies flush.
RO, RX0 = 20.0, -7.0  # radius of the face, and where it touches the level of the module
face_z = lambda x: RO - math.sqrt(RO**2 - (x - RX0) ** 2)
ROCK = [
    [round(RX0 + RO * math.sin(math.radians(a)), 2), round(RO - RO * math.cos(math.radians(a)), 2)]
    for a in (-2.6, 0, 4, 8, 12, 16, 20, 24, 28, 31.5, 34.6)
]
BAR = [round(-0.3 + 0.45 * i, 2) for i in range(7)]
P.part(
    "mains_rocker",
    "Rocker of the mains switch",
    "switch",
    dict(
        w=photo(
            15.9, "W2END+W2REAR", "along x; its face is seen from x -7.9 to the ridge at 4.4, the end wall from there to 6.8", 0.3
        ),
        hgt=photo(10.9, "W2END", "upright", 0.2),
        h=photo(3.5, "W2REAR", "ridge in front of the module, read on both edges of the lit unit from above", 0.4),
    ),
    dims=dict(
        face_r=photo(20.0, "W2REAR", "hollow face: twelve points on its upper edge lie on one circle within 0.1", 3),
        ridge_x=photo(4.4, "W2END+W2REAR", "right of the middle of the opening", 0.4),
        end_wall_foot_x=photo(6.8, "W2END+W2REAR", "where the end wall goes into the opening; it stands square to the face", 0.3),
        turn_deg=photo(32.0, "W2REAR+W2END", "between off and on, from both marks and the ridge in the two positions", 3),
        pivot_behind_face=photo(
            4.4, "W2REAR+W2END", "axis of the turn, upright, behind the face of the module, in the middle of the opening", 1.0
        ),
        mark_o_dia=photo(3.45, "W2END", "white ring, outside", 0.15),
        mark_o_inner_dia=photo(2.1, "W2END", "white ring, inside", 0.15),
        mark_o_x=photo(-4.97, "W2END", "middle of the ring, left of the middle of the opening", 0.15),
        mark_bar_len=photo(2.9, "W2END+W2REAR", "white bar, lies along x, measured along the slope", 0.2),
        mark_bar_w=photo(0.65, "W2END", "same", 0.15),
        mark_bar_x=photo(1.05, "W2END", "middle of the bar, right of the middle of the opening", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=[[-7.95, -4.0]] + ROCK + [[6.8, 0.0], [7.95, -1.65], [7.95, -4.0]], d=10.9),
            dict(
                rz=[[1.05, -0.2], [1.725, -0.2], [1.725, 0.1], [1.05, 0.1], [1.05, -0.2]],
                at=[-4.97, 0.1, 0.1],
                axis=[-0.1015, 0, 0.9948],
                colour="#e4e5e7",
            ),
            dict(
                pts=[[x, round(face_z(x) - 0.2, 3)] for x in BAR] + [[x, round(face_z(x) + 0.03, 3)] for x in BAR[::-1]],
                d=0.65,
                at=[0, 0.28, 0],
                colour="#e4e5e7",
            ),
        ],
        base="face of the module; the point is the middle of the opening; drawn off, with the O side pressed in",
        c="photo",
        src="W2REAR+W2END",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#232427",
    finish="satin; white O (left) and bar (right)",
    printed="O on the left, bar on the right, white (#e4e5e7)",
    motion=dict(
        kind="toggle",
        axis="y",
        positions=2,
        turn_deg=32,
        note="turns about pivot_behind_face; on = the mirror image, the bar side flush and the O side out, as on the lit unit in W2REAR",
    ),
    refs=REAR_REFS,
    build=[
        "Outline with a hollow face, pulled 10.9 mm along the height of the unit.",
        "White ring and bar on the face.",
        "O side flush = off, as in the maker's picture of the WARM2; turn it 32 degrees for on.",
    ],
)
FUSE = [
    q
    for x in (-6.5, 6.5)
    for q in (
        dict(box=[3.85, 4.75, 0.4], r=0.6, at=[x, 1.0, -0.2]),
        dict(box=[3.45, 4.35, 2.0], r=0.42, at=[x, 1.0, -0.5], cut=True),
    )
]
P.part(
    "fuse_drawer",
    "Fuse drawer",
    "other",
    dict(
        w=photo(24.7, "W2END", "along x", 0.3),
        hgt=photo(8.4, "W2END", "without the finger tab", 0.3),
        h=est(0.2, "almost level with the frame, only its relief stands out", 0.2),
    ),
    dims=dict(
        gap=photo(0.2, "W2END", "dark line round it", 0.1),
        tab_w=photo(4.0, "W2END", "finger tab at the lower edge, down to the mouth of the inlet", 0.3),
        tab_len=photo(1.9, "W2END", "same", 0.3),
        relief_h=est(0.2, "raised lines catch the light on their upper side", 0.15),
        relief_box_w=photo(3.85, "W2END", "two rounded outlines, 13.0 mm apart, 1.0 below the middle", 0.15),
        relief_box_h=photo(4.75, "W2END", "same", 0.15),
        lettering_h=photo(1.7, "W2END", "raised line of words, upside down, 21.8 mm long, 1.8 to 3.5 above the middle", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=FUSE
        + [
            dict(box=[24.7, 8.4, 2.9], r=0.5, at=[0, 0, -2.9]),
            dict(box=[4.0, 3.0, 2.9], at=[0, 4.6, -2.9]),
            dict(box=[9.2, 0.2, 0.4], at=[0, -0.2, -0.2]),
            dict(box=[9.2, 0.2, 0.4], at=[0, 2.45, -0.2]),
        ],
        base="face of the module; the lettering is left out",
        c="photo",
        src="W2END",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="black plastic",
    colour="#1f2023",
    finish="satin, with raised lettering in the same black",
    printed="raised, upside down: USE ONLY WITH 250V FUSE; below it the outline of a fuse: two rounded boxes joined by two lines",
    detail=["Holds the T 0.5 A 5 x 20 mm fuse."],
    refs=REAR_REFS,
    build=[
        "Drawer front with a finger tab, 0.2 mm gap round it.",
        "Raise the outline of the fuse and the line of words by 0.2 mm.",
    ],
)
for key, word_, long_ in (("mains_blade", "Line and neutral blade", 12.0), ("mains_blade_earth", "Earth blade", 15.0)):
    P.part(
        key,
        f"{word_} of the mains inlet",
        "other",
        dict(
            w=tp(
                2.0,
                "std:iec_c14_switch_fuse_snap_in",
                "thickness of the blade; its narrowed tip reads 0.9 on the maker's rear picture of the WARM2",
                0.3,
            ),
            hgt=tp(4.0, "std:iec_c14_switch_fuse_snap_in", "width of the blade, it stands upright", 0.3),
            h=pub(long_, "std:iec_c14_switch_fuse_snap_in", "above the floor of the mouth", 0.5),
        ),
        dims=dict(
            spacing=pub(14.0, "S_IEC", "line to neutral"),
            earth_offset=photo(4.0, "W2END+S_IEC", "earth blade below the other two", 0.4),
            tip_taper=tp(0.5, "std:iec_c14_switch_fuse_snap_in", "narrower on every side over the last millimetre", 0.2),
        ),
        profile=dict(
            kind="inset",
            inset=[[0, 0], [0, long_ - 1], [0.5, long_]],
            w=2.0,
            d=4.0,
            r=0.15,
            base="floor of the mouth",
            c="3p",
            src="std:iec_c14_switch_fuse_snap_in",
            tol=0.3,
        ),
        look=dict(type="pin"),
        material="brass, nickel plated",
        colour="#c8cacd",
        finish="bright",
        refs=REAR_REFS,
        build=["Upright blade, tip narrowed by 0.5 mm over the last millimetre."],
    )
P.part(
    "xlr_female",
    "XLR female socket, microphone",
    "socket",
    dict(
        dia=drw(
            24.0, "RDRAW", "round front plate of the socket behind the panel; its raised collar is 22 wide on the photo", 0.5
        ),
        protrude=photo(1.4, "RIN", "collar in front of the panel, by eye like the male sockets", 0.6),
    ),
    dims=dict(
        gap_outer_dia=drw(20.0, "RDRAW", "ring gap for the plug", 0.3),
        insert_dia=drw(15.0, "RDRAW", "round insert", 0.3),
        latch_w=drw(8.5, "RDRAW", "grey release tab", 0.2),
        latch_hgt=drw(3.8, "RDRAW", "same, seen from behind", 0.3),
        latch_protrude=photo(
            7.0,
            "MKTOP+RIN",
            "seen beyond the rear edge on the maker's top picture; 7.4 with the RCA sleeves and the mains module as a ruler",
            1.0,
        ),
        pin_hole_r=drw(4.0, "RDRAW", "two holes above, one below", 0.2),
        keyway_w=drw(3.0, "RDRAW", "groove at the lower edge", 0.2),
        depth=est(12.0, "not seen", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[10.0, -12.0], [11.0, -12.0], [11.0, 1.1], [10.7, 1.4], [10.0, 1.4], [10.0, -12.0]]),
            dict(box=[3.0, 2.4, 14.0], at=[0, 10.8, -12.2], cut=True),
            dict(cyl=[21.0, 0.6], at=[0, 0, -12.5], colour="#070708"),
            dict(cyl=[15.0, 12.6], at=[0, 0, -12.0], colour="#c9cacc", metal=True),
            dict(
                xy=[[-4.0, -2.52], [4.0, -2.52], [5.8, -1.75], [6.5, 0]]
                + arc(6.5, 90, 270, 14)[1:-1]
                + [[-6.5, 0], [-5.8, -1.75]],
                h=1.0,
                at=[0, 0, -0.1],
                colour="#111214",
            ),
            dict(cyl=[2.4, 3.0], at=[-4.0, 0, -0.5], cut=True, colour="#000000"),
            dict(cyl=[2.4, 3.0], at=[4.0, 0, -0.5], cut=True, colour="#000000"),
            dict(cyl=[2.4, 3.0], at=[0, 4.0, -0.5], cut=True, colour="#000000"),
            dict(box=[8.5, 3.8, 7.0], r=0.4, at=[0, -12.6, 0], round=0.3, colour="#8d8f91"),
            dict(box=[4.6, 2.2, 5.5], at=[0, -14.5, 0.2], colour="#9b9d9f"),
        ],
        base="face of the rear panel; x to the right seen from behind, y down",
        c="drw",
        src="RDRAW+RIN",
        tol=0.5,
    ),
    look=dict(type="socket", style="xlr_female"),
    material="black plastic, metal earth ring, grey release tab",
    colour="#17181a",
    finish="satin black; the insert shows a wide bright rim round a black field with three holes",
    detail=[
        "Bright metal rim, wider above, round a black field of the shape of a flattened circle.",
        "Grey tab above it: press it to release the plug.",
    ],
    standard="xlr_female_pcb_neutrik_a",
    refs=[
        ("RIN", "from close", [110, 135, 180, 200]),
        ("RDRAW", "outline"),
        ("MKTOP", "the tab seen beyond the rear edge"),
        ("S_XLR", "the same class of socket"),
    ],
    build=["Collar ring, gap, bright insert with a black field and three holes.", "Release tab above."],
    unknown=["depth", "exact height of the tab"],
)
P.part(
    "rating_label",
    "Rating label on the rear",
    "label",
    dict(
        w=drw(14.0, "RDRAW", "between the printed corner marks; stands upright", 0.6),
        hgt=drw(31.0, "RDRAW", "same", 0.8),
        h=est(0.1, "paper or foil sticker", 0.05),
    ),
    look=dict(type="label"),
    material="white foil",
    colour="#f2f3f4",
    finish="matt, black print",
    printed="turned by 90 degrees, reads upward: bar code, Serial No. and number (leave the digits out), month and year (Apr. 08 on the tested unit); its other half is not seen",
    detail=[
        "Stuck over the four printed corner marks, above the crossed-out bin.",
        "Only its right third is seen on a picture; the marks give its size.",
    ],
    refs=[("ROUT", "its right part", [0, 105, 30, 200]), ("RDRAW", "corner marks"), ("T226", "sister model: other labels")],
    build=["Thin plate with its own texture."],
    unknown=["print on its left part"],
)

# =================================================================================================================== 7. PLACES
P.place("outer_shell", "case.shell", 160.0, 185.0, 0.0, note="z 0: the heights of its outline count from the desk")
P.place(
    "front_panel",
    "case.front",
    160.0,
    est(368.2, "face level with the edge of the shell, 0.5 behind the plate edge", 0.6),
    photo(44.05, "T226", "z 6.5 to 81.6", 0.5),
    face="front",
    note="z is its centre; the point lies on its inner face",
)
Y_REAR = 0.0
P.place(
    "rear_panel",
    "case.rear",
    160.0,
    photo(
        Y_REAR + 1.3,
        "MKTOP",
        "face 0.35 behind the visible edge of the plate, worked out from the sleeves, the mains module and the rocker seen beyond it",
        0.6,
    ),
    photo(44.05, "T226", "z 6.5 to 81.6", 0.5),
    face="rear",
    note="z is its centre; the point lies on its inner face",
)
P.place("top_cover", "case.top", 160.0, 185.0, H - 1.6)
for i, x in enumerate((25.0, 295.0)):
    for j, y in enumerate((39.2, 331.0)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            drw(x, "FDIM", "sister model", 1.5),
            drw(y, "FDIM", "sister model", 1.5),
            0.0,
            parent="case.shell",
        )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "screw_plate",
        f"screw_top_{i + 1}",
        drw(x, "DRAW", "the left ones read 0.5 further right on the maker's picture", 0.6),
        drw(y, "DRAW", tol=0.4),
        H - 0.6 - 1.65,
        rot=[12, 40, 75, 20, 63, 8, 33, 0, 51][i],
        face="top",
        parent="case.top",
        note="head 0.6 below the surface",
    )
for i, (x, y) in enumerate(SCREWS_BOTTOM):
    P.place(
        "screw_plate",
        f"screw_bottom_{i + 1}",
        drw(x, "FDIM", "sister model", 1.5),
        drw(y, "FDIM", "sister model", 1.5),
        FOOT + 0.3 + 1.65,
        rot=[30, 70, 15, 50][i],
        face="bottom",
        parent="case.shell",
    )
for f, x in (("left", S0), ("right", S1)):
    for i, (y, z) in enumerate(SCREWS_SIDE):
        P.place(
            "screw_plate",
            f"screw_{f}_{i + 1}",
            photo(x + (1.85 if f == "left" else -1.85), "SV3", "head 0.2 below the face", 0.4),
            photo(y, "SV3", "two shop photos solved together" if f == "right" else "mirror image of the right wall", 2.0),
            photo(z, "SV3", "73.5 to 75; sister drawing 75.2", 1.5),
            rot=17 * i + (9 if f == "left" else 0),
            face=f,
            parent="case.shell",
        )

CH = {1: 35.0, 2: 85.0, 3: 135.0, 4: 185.0}
tp_ = lambda v, how=None, tol=0.15: drw(v, "DRAW", how, tol)
WHITE, BLACK = "#e6e7ea", "#1a1a1c"
silver = lambda x, y: 211 < x < 309.5 and 55 < y < 236.5


def knob(t, id, x, y, section, name, label, lo, hi, middle=None, **kw):
    """a knob and its ring of nine dots, 30 degrees apart, from -120 to +120; the top one is a word on GAIN and BAL"""
    r, d = (12.1, 1.5) if t == "l" else (9.05, 1.0)
    ang = [a for a in range(-120, 121, 30) if a or not middle]
    P.put(
        f"knob_{t}",
        id,
        (tp_(x), tp_(y)),
        section,
        name,
        label=label,
        scale=dict(
            dots=len(ang),
            r_mm=r,
            dot_mm=d,
            from_deg=-120,
            to_deg=120,
            step_deg=30,
            low=lo,
            high=hi,
            middle=middle,
            note="printed as printed_dots",
        ),
        ring_dia=2 * r,
        **kw,
    )
    P.print(
        "printed_dots",
        [x - r, y - r, x + r, y + r],
        "DRAW",
        centre=[x, y],
        r_mm=r,
        dot_mm=d,
        angles_deg=ang,
        points=[[r3(x + r * math.sin(math.radians(a))), r3(y - r * math.cos(math.radians(a)))] for a in ang],
        color=BLACK if silver(x, y) else WHITE,
        note="angles clockwise from the rear edge",
    )


def key(id, x, y, section, name, label, ref):
    P.put("pfl_key", id, (tp_(x), tp_(y)), section, name, side_label=label, manual_ref=ref)
    P.place(
        "pfl_window",
        id + "_window",
        tp_(x),
        photo(y - 3.5, "UFR", tol=0.4),
        H + 3.0 - 0.28,
        parent=id,
        note="curved about the axis of the key; moves with it",
    )


METER = ["+10", "+7", "+4", "+2", "0", "-2", "-4", "-7", "-10", "-20", "-30", "-38"]
Y0 = 68.7


def meter(id, x, section, name, label, ref):
    P.put(
        "meter_bar",
        id,
        (tp_(x), tp_(99.0)),
        section,
        name,
        label=label,
        z_base=float(H) - 0.6 - 2.0,
        raise_mm=-0.6,
        orientation="vertical",
        manual_ref=ref,
        leds=dict(
            columns=[x],
            count=12,
            w=1.6,
            d=5.5,
            pitch=5.5,
            y0=Y0,
            shape="rect",
            colors=[RED] * 5 + [LIME] * 7,
            off_color="#4b484c",
            values=METER,
            note="first segment is the rear one (+10)",
        ),
    )


# the fields of bare aluminium first: everything else is printed on them
for r in ([211.2, 55.2, 259.2, 236.2], [261.2, 55.2, 309.2, 236.2]):
    P.print(
        "printed_fill",
        r,
        "DRAW",
        corner_r=3.0,
        color="#d2d3d6",
        metal=True,
        title="field of bare brushed aluminium, level with the black",
    )
P.print(
    "printed_fill", [219.3, 57.8, 251.0, 140.1], "DRAW", corner_r=3.0, color="#141416", title="black field round the MIX meter"
)

for n, x in CH.items():
    s, nm = f"ch{n}", f"channel {n}"
    if n < 3:
        P.put(
            "toggle_2",
            f"{s}.input",
            (tp_(x), tp_(42.0)),
            s,
            f"Input selector, {nm}",
            label=str(n),
            side_labels=["PHONO", "LINE"],
            position=1,
            tilt_deg=24.0,
            tilt_to="right (LINE)",
            manual_ref="1",
        )
    else:
        P.put(
            "toggle_3",
            f"{s}.input",
            (tp_(x), tp_(42.0)),
            s,
            f"Input selector, {nm}",
            label=str(n),
            side_labels=["PHONO", "LINE", "MICRO"],
            position=1,
            tilt_deg=0.0,
            manual_ref="1",
        )
    meter(f"{s}.meter", x - 19.76, s, f"PFL level, {nm}", "dB", "2")
    knob("g", f"{s}.gain", x, 63.0, s, f"GAIN, {nm}", "GAIN", "-15", "+15", middle="0", manual_ref="3")
    knob("l", f"{s}.hi", x, 93.0, s, f"HI, {nm}", "HI", "OFF", "+10", manual_ref="4")
    knob("l", f"{s}.mid", x, 125.0, s, f"MID, {nm}", "MID", "OFF", "+10", manual_ref="5")
    knob("l", f"{s}.low", x, 157.0, s, f"LOW, {nm}", "LOW", "OFF", "+10", manual_ref="6")
    key(f"{s}.pfl", x, 185.0, s, f"PFL, {nm}", "PFL", "7")
    knob("s", f"{s}.send", x, 207.0, s, f"FX SEND, {nm}", "FX SEND", "0", "10", manual_ref="8")
    P.put(
        "send_toggle",
        f"{s}.send_mode",
        (tp_(x - 16.8), tp_(207.0)),
        s,
        f"PRE/POST switch of the FX send, {nm}",
        label="PRE",
        sublabel="POST",
        position=0,
        tilt_deg=20.0,
        tilt_to="rear (PRE)",
        manual_ref="9",
    )
    P.put(
        "toggle_3",
        f"{s}.assign",
        (tp_(x), tp_(229.0)),
        s,
        f"Crossfader side, {nm}",
        label="OFF",
        side_labels=["A", "OFF", "B"],
        position=1,
        tilt_deg=0.0,
        manual_ref="10",
    )
    P.put(
        "fader_cap",
        f"{s}.fader",
        (tp_(x), photo(290.0, "MKTOP", "drawn in the middle of its way, white line on 5", 0.3)),
        s,
        f"Fader, {nm}",
        label=str(n),
        slot=dict(x=x, y0=255.0, y1=325.0, w=3.0),
        travel_mm=60,
        manual_ref="11",
    )
P.put(
    "fader_cap",
    "crossfader",
    (photo(110.0, "MKTOP", "drawn in the middle of its way", 0.3), tp_(350.0)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=350.0, x0=82.5, x1=137.5, w=3.0),
    side_labels=["A", "B"],
    travel_mm=45,
    manual_ref="12",
)

P.put(
    "combo", "top.micro_4", (tp_(235.0), tp_(40.0)), "microphone", "Microphone input of channel 4", label="MICRO", manual_ref="13"
)
meter("mix.meter_l", 224.0, "mix", "MIX level, left", "L", "14")
meter("mix.meter_r", 246.0, "mix", "MIX level, right", "R", "14")
knob("s", "fx.return", 235, 157, "fx", "FX RETURN", "FX RETURN", "0", "10", manual_ref="15")
key("fx.pfl", 235, 185, "fx", "FX PFL", "FX PFL", "16")
knob("s", "fx.send", 235, 207, "fx", "FX SEND, master", "FX SEND", "0", "10", manual_ref="17")
knob("s", "faders.shape", 235, 254, "faders", "Curve of the channel faders", "FADER SHAPE", "slope", "steep", manual_ref="18")
knob("s", "faders.xshape", 235, 284, "faders", "Curve of the crossfader", "XFADER SHAPE", "mix", "cut", manual_ref="19")
key("faders.reverse", 235, 308, "faders", "REVERSE: swaps the ends of the crossfader", "REVERSE", "20")
P.put(
    "cut_in",
    "faders.cut_in",
    (tp_(235.0), tp_(330.0)),
    "faders",
    "CUT IN: dead way at the ends of the crossfader",
    label="CUT IN",
    manual_ref="21",
)
CA = [a for a in range(-150, 151, 30) if a != 150]
P.print(
    "printed_dots",
    [229.8, 324.8, 240.2, 335.2],
    "DRAW",
    centre=[235.0, 330.0],
    r_mm=5.0,
    dot_mm=0.5,
    angles_deg=CA,
    points=[[r3(235 + 5 * math.sin(math.radians(a))), r3(330 - 5 * math.cos(math.radians(a)))] for a in CA],
    color=WHITE,
    note="ten small dots; the place of the eleventh is taken by XF OFF",
)
for ch, x, col in (("l", 278.36, "white"), ("r", 292.36, "red")):
    P.put(
        "rca_shell_top",
        f"top.rec_{ch}",
        (tp_(x), tp_(40.0)),
        "rec",
        f"REC OUT {ch.upper()}",
        label=ch.upper(),
        group_label="REC OUT",
        style="rca",
        insulator=col,
        manual_ref="22",
    )
    P.place("rca_collar", f"top.rec_{ch}.collar", tp_(x), tp_(40.0), H - 1.3, face="top", parent=f"top.rec_{ch}")
    P.place(f"rca_insulator_{col}", f"top.rec_{ch}.insulator", tp_(x), tp_(40.0), H - 0.3, face="top", parent=f"top.rec_{ch}")
P.put("power_led", "master.on", (tp_(285.0), tp_(70.0)), "master", "Power light", label="ON", manual_ref="23")
knob("l", "master.master", 285, 93, "master", "MASTER level", "MASTER", "0", "10", manual_ref="24")
knob("l", "master.booth", 285, 125, "master", "BOOTH level", "BOOTH", "0", "10", manual_ref="25")
knob("s", "master.bal", 285, 157, "master", "Balance", "BAL", "L", "R", middle="C", manual_ref="26")
key("master.mono", 285, 185, "master", "L+R: mono", "L+R", "27")
knob("s", "phones.select", 285, 254, "phones", "Headphone source, PFL to MIX", "SELECT", "PFL", "MIX", manual_ref="28")
knob("s", "phones.level", 285, 284, "phones", "Headphone level", "LEVEL", "0", "10", manual_ref="29")
P.put("jack_3_5", "phones.jack_3_5", (tp_(285.0), tp_(330.0)), "phones", "Headphones 3.5 mm", manual_ref="30")
P.put(
    "jack_6_35",
    "phones.jack_6_35",
    (tp_(285.1), tp_(350.0, "the used unit has it 1.5 nearer to the player", 1.0)),
    "phones",
    "Headphones 6.35 mm",
    manual_ref="30",
)

# rear: x as on the top (small x is on the right as seen from behind), z = drawn height + 7.5
YR = Y_REAR
rp = lambda x, y: (drw(x, "RDRAW", "same frame as the top", 0.3), drw(round(y + ZR, 2), "RDRAW+T226", "drawn height + 7.5", 0.6))
RCA = [
    ("in1_phono", 14.42, "gold", "INPUT 1 PHONO", "PHONO"),
    ("in1_line", 28.41, "nickel", "INPUT 1 LINE", "LINE"),
    ("in2_phono", 42.4, "gold", "INPUT 2 PHONO", "PHONO"),
    ("in2_line", 56.4, "nickel", "INPUT 2 LINE", "LINE"),
    ("in3_phono", 70.41, "gold", "INPUT 3 PHONO", "PHONO"),
    ("in3_line", 84.4, "nickel", "INPUT 3 LINE", "LINE"),
    ("in4_phono", 131.39, "gold", "INPUT 4 PHONO", "PHONO"),
    ("in4_line", 145.39, "nickel", "INPUT 4 LINE", "LINE"),
    ("master", 219.44, "nickel", "MASTER output, unbalanced", "MASTER"),
    ("fx_send", 233.45, "nickel", "FX SEND", "SEND"),
    ("fx_return", 247.45, "nickel", "FX RETURN", "RETURN"),
    ("booth", 219.44, "nickel", "BOOTH output, unbalanced", "BOOTH"),
]
for id, x, plating, name, lab in RCA:
    for ch, y, col in (("l", 27.24, "white"), ("r", 13.24, "red")):
        at = rp(x, y + (32.0 if id == "booth" else 0.0))
        P.put(
            f"rca_shell_{plating}",
            f"rear.{id}_{ch}",
            at,
            "rear",
            f"{name} {ch.upper()}",
            face="rear",
            face_y=YR,
            style="rca",
            insulator=col,
            group_label=lab,
        )
        P.place("rca_collar", f"rear.{id}_{ch}.collar", at[0], YR + 1.3, at[1], face="rear", parent=f"rear.{id}_{ch}")
        P.place(
            f"rca_insulator_{col}",
            f"rear.{id}_{ch}.insulator",
            at[0],
            photo(YR - 6.2 + 0.3 + 5.0, "W2REAR+W2END", tol=0.6),
            at[1],
            face="rear",
            parent=f"rear.{id}_{ch}",
        )
for n, (x, y) in enumerate(
    [(v, 20.23) for v in (7.43, 21.41, 35.41, 49.4, 63.41, 77.39, 124.4, 138.38, 212.45, 226.4, 240.4)] + [(212.45, 52.24)]
):
    P.place(
        "screw_rear",
        f"screw_rca_{n + 1}",
        rp(x, y)[0],
        YR,
        rp(x, y)[1],
        rot=[5, 50, 22, 80, 35, 12, 66, 28, 58, 41, 73, 17][n],
        face="rear",
        parent="case.rear",
    )
XLR_AT = [
    ("booth_l", 169.45, 51.23, "BOOTH output, balanced, left", "L", "BOOTH"),
    ("booth_r", 195.45, 51.23, "BOOTH output, balanced, right", "R", "BOOTH"),
    ("master_l", 169.43, 19.25, "MASTER output, balanced, left", "L", "MASTER"),
    ("master_r", 195.41, 19.25, "MASTER output, balanced, right", "R", "MASTER"),
]
for id, x, y, name, lab, grp in XLR_AT:
    at = rp(x, y)
    P.put("xlr_male", f"rear.{id}_xlr", at, "rear", name, face="rear", face_y=YR, label=lab, group_label=grp)
    for i, (dx, dz) in enumerate(((4.03, 0.4), (-4.03, 0.4), (0.0, -4.05))):
        P.place(
            "xlr_pin",
            f"rear.{id}_xlr.pin{i + 1}",
            photo(x + dx, "T226+S_XLR", tol=0.4),
            est(YR + 12.1, "tips just behind the rim of the collar", 3),
            photo(y + ZR + dz, "T226+S_XLR", tol=0.6),
            face="rear",
            parent=f"rear.{id}_xlr",
        )
P.put(
    "xlr_female",
    "rear.micro_3",
    rp(107.98, 19.23),
    "rear",
    "Microphone input of channel 3",
    face="rear",
    face_y=YR,
    label="MICRO",
    group_label="INPUT 3",
)
for id, x, y in [(a[0], a[1], a[2]) for a in XLR_AT] + [("micro_3", 107.98, 19.23)]:
    for q, s in (("a", 1), ("b", -1)):
        P.place(
            "screw_rear",
            f"screw_{id}_{q}",
            photo(x + 9.9 * s, "T226+S_XLR", "19.8 x 19.8 mm apart; the manual draws them up to 2.6 mm off", 0.6),
            YR,
            photo(y + ZR + 9.9 * s, "T226+S_XLR", tol=0.7),
            rot=18 if s > 0 else 47,
            face="rear",
            parent="case.rear",
        )
for n, x in ((1, 42.47), (2, 131.47)):
    P.put(
        "ground_screw",
        f"rear.ground_{n}",
        rp(x, 44.74),
        "rear",
        "Ground screw for turntables",
        face="rear",
        face_y=YR,
        label="GND",
    )
XM_R, ZM = 298.5, 27.73 + ZR
P.put(
    "mains_module",
    "rear.mains",
    (drw(XM_R, "RDRAW", tol=0.5), drw(ZM, "RDRAW+T226", tol=0.7)),
    "rear",
    "Mains input with switch and fuse",
    face="rear",
    face_y=YR,
    label="MAINS INPUT",
)
P.place(
    "mains_rocker",
    "rear.mains.rocker",
    photo(XM_R, "T226", tol=0.6),
    YR - 3.0,
    photo(ZM + 14.8, "T226+W2END", tol=0.7),
    face="rear",
    parent="rear.mains",
    note="off: the half with the O pressed in; place = middle of its opening",
)
P.place(
    "fuse_drawer",
    "rear.mains.fuse",
    photo(XM_R, "T226", tol=0.6),
    YR - 3.0,
    photo(ZM + 0.55, "T226+W2END", tol=0.7),
    face="rear",
    parent="rear.mains",
)
for n, part, dx, dz in (
    ("line", "mains_blade", 7.0, -12.0),
    ("neutral", "mains_blade", -7.0, -12.0),
    ("earth", "mains_blade_earth", 0.0, -16.0),
):
    P.place(
        part,
        f"rear.mains.{n}",
        photo(XM_R + dx, "T226+S_IEC", tol=0.6),
        est(YR - 3.0 + 17.0, "floor of the 17 mm deep mouth", 1.5),
        photo(ZM + dz, "T226+S_IEC", tol=0.8),
        face="rear",
        parent="rear.mains",
    )
P.place(
    "rating_label",
    "rear.rating_label",
    drw(269.0, "RDRAW", "between the corner marks; stuck by hand", 1.0),
    Y_REAR,
    drw(36.2 + ZR, "RDRAW", "same", 1.0),
    face="rear",
    parent="case.rear",
)

# holes in the rear panel, the side walls, the bottom and the mains module; the openings of the top plate stand in assembly.json
HOLES = []


def hole(cut_from, face, what, depth=None, **at):
    HOLES.append(plain(dict(cut_from=cut_from, face=face, what=what, **at, depth_mm=depth)))


num = lambda v: float(v["v"] if isinstance(v, dict) else v)
for it in [i for i in P.items if i["id"].startswith("rear.") and i["part"].startswith("rca_shell")]:
    hole(
        "case.rear",
        "rear",
        it["id"],
        x=float(it["a"]),
        y=YR,
        z=float(it["b"]),
        dia=drw(10.5, "RDRAW", "outer circle, round the 10.1 mm collar", 0.3),
    )
for id, x, y, *_ in XLR_AT + [("micro_3", 107.98, 19.23)]:
    hole(
        "case.rear",
        "rear",
        f"rear.{id}",
        x=x,
        y=YR,
        z=round(y + ZR, 2),
        dia=(
            drw(24.0, "RDRAW", "outer circle; 23.0 on the WARM2", 0.6)
            if id != "micro_3"
            else photo(23.0, "RIN", "dark ring round the collar", 0.8)
        ),
    )
for n, x in ((1, 42.47), (2, 131.47)):
    hole(
        "case.rear",
        "rear",
        f"rear.ground_{n}",
        x=x,
        y=YR,
        z=round(44.74 + ZR, 2),
        dia=est(4.5, "clear hole for an M4 post, hidden behind the nut", 1),
    )
hole(
    "case.rear",
    "rear",
    "rear.mains",
    x=XM_R,
    y=YR,
    z=round(ZM, 2),
    w=pub(27.5, "S_IEC", "cut-out for this class of module", 0.2),
    hgt=pub(46.5, "S_IEC", "same", 0.2),
    corner_r=3.5,
)
for f, x in (("left", 0.6), ("right", 319.4)):
    for y, z in HOLES_SIDE:
        hole("case.shell", f, "hole for the optional rack side panel", x=x, y=y, z=z, dia=drw(4.0, "FDIM", "sister drawing", 0.6))
for i, (x, y) in enumerate(SCREWS):
    hole(
        "case.top",
        "top",
        f"screw_top_{i + 1}",
        x=x,
        y=y,
        z=float(H),
        dia=photo(6.7, "MKTOP", "90 degree countersink at the surface, 3.2 mm through", 0.3),
    )
for q in HOLES:
    if q["cut_from"] != "case.rear":
        continue
    at = [round(-(num(q["x"]) - 160.0), 2), round(44.05 - num(q["z"]), 2)]
    cut = (
        dict(box=[num(q["w"]), num(q["hgt"]), 6.0], r=q["corner_r"], at=at + [-2.0], cut=True)
        if "w" in q
        else dict(cyl=[num(q["dia"]), 6.0], at=at + [-2.0], cut=True)
    )
    P.parts["rear_panel"]["profile"]["solids"].append(cut)


# ================================================================================================================= 8. PRINTING
def word(text, r, src="DRAW", face="top", **kw):
    mid = ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
    kw.setdefault(
        "color", BLACK if face == "top" and silver(*mid) and not (219 < mid[0] < 251 and 57.8 < mid[1] < 140.1) else WHITE
    )
    P.text(text, [round(v, 2) for v in r], src=src, face=face, **kw)


# one channel as drawn; the other three stand 50, 100 and 150 mm further right (checked on the drawing within 0.05 mm)
CHANNEL = [
    ("0", 34.6, 52.7, 35.8, 54.5),
    ("GAIN", 44.6, 52.9, 52.8, 55.4),
    ("-15", 27.7, 71.2, 31.2, 73.0),
    ("dB", 33.8, 72.1, 36.6, 74.0),
    ("+15", 39.1, 71.2, 43.2, 73.0),
    ("HI", 44.7, 80.6, 47.6, 83.1),
    ("OFF", 26.3, 103.3, 30.6, 105.1),
    ("dB", 33.8, 104.2, 36.6, 106.1),
    ("+10", 40.2, 103.3, 44.3, 105.2),
    ("MID", 44.7, 112.6, 51.2, 115.1),
    ("OFF", 26.3, 135.3, 30.6, 137.1),
    ("dB", 33.8, 136.2, 36.6, 138.1),
    ("+10", 40.2, 135.3, 44.3, 137.1),
    ("LOW", 44.7, 144.5, 52.4, 147.1),
    ("OFF", 26.3, 167.3, 30.6, 169.1),
    ("dB", 33.8, 168.2, 36.6, 170.1),
    ("+10", 40.2, 167.3, 44.3, 169.1),
    ("PFL", 44.7, 177.0, 49.9, 179.5),
    ("FX", 44.7, 196.9, 48.5, 199.4),
    ("SEND", 44.5, 200.3, 53.1, 202.9),
    ("PRE", 16.2, 199.7, 20.2, 201.5),
    ("POST", 15.3, 212.2, 21.1, 214.0),
    ("0", 28.9, 215.2, 30.1, 217.0),
    ("10", 39.5, 215.2, 41.9, 217.0),
    ("A", 24.3, 227.9, 26.3, 229.9),
    ("B", 44.2, 228.0, 45.5, 230.0),
    ("OFF", 32.8, 234.2, 37.6, 236.3),
]
SCALE = [
    ("10", 1.1),
    ("7", 0.5),
    ("4", 0.6),
    ("2", 0.5),
    ("0", 0.55),
    ("2", 0.5),
    ("4", 0.6),
    ("7", 0.5),
    ("10", 1.1),
    ("20", 1.15),
    ("30", 1.15),
    ("38", 1.15),
]


def scale(x):
    """the twelve numbers beside a meter with + above and - below"""
    P.print(
        "printed_lines",
        [x - 0.7, 63.4, x + 0.7, 64.8],
        "DRAW",
        points=[[x - 0.7, 64.1, x + 0.7, 64.1], [x, 63.4, x, 64.8]],
        color=WHITE,
        line_mm=0.35,
        title="plus sign",
    )
    for i, (t, h_) in enumerate(SCALE):
        y = Y0 + 5.5 * i + 0.05
        word(t, [x - h_, y - 0.75, x + h_, y + 0.75])
    P.print("printed_line", [x - 0.65, 133.65, x + 0.65, 134.0], "DRAW", color=WHITE, line_mm=0.35, title="minus sign")


for n in range(4):
    dx = 50.0 * n
    for t, a, b, c, d in CHANNEL:
        word(t, [a + dx, b, c + dx, d])
    scale(10.2 + dx)
    word("dB", [14.2 + dx, 133.8, 16.7 + dx, 135.5])
    for a, b in ((34.7, 60.9), (137.1, 255.0)):
        P.print("printed_line", [10.0 + dx, a, 10.4 + dx, b], "DRAW", color=WHITE, line_mm=0.4)
    word("PHONO", [[18.1, 68.1, 116.4, 166.4][n], 38.9, [27.9, 77.9, 126.2, 176.2][n], 41.0])
    if n < 2:
        word("LINE", [42.5 + dx, 39.0, 48.0 + dx, 41.0])
    else:
        word("LINE", [32.4 + dx, 34.7, 38.0 + dx, 36.7])
        word("MICRO", [44.2 + dx, 38.9, 53.1 + dx, 41.0])
for n, (a, b) in enumerate(((10.4, 11.9), (60.3, 63.6), (110.2, 113.6), (160.4, 163.9))):
    word(
        str(n + 1),
        [a, 27.3, b, 32.3],
        italic=True,
        bold=True,
        note="squared, leaning digits; 1 and 4 measured on the drawing, 2 and 3 on the maker's picture",
    )
for n, (a, b) in enumerate(((34.7, 35.7), (84.0, 86.2), (134.1, 136.4), (183.8, 186.1))):
    word(str(n + 1), [a, 328.3, b, 331.6], italic=True, bold=True)
word("PROFESSIONAL AUDIO CONTROLLER", [107.0, 11.2, 159.3, 13.5], italic=True)
P.print(
    "printed_line", [205.1, 39.85, 221.2, 40.15], "DRAW", color=WHITE, line_mm=0.27, title="line from MICRO to the combo socket"
)
for x in (260.0, 310.0):
    P.print("printed_line", [x, 243.9, x + 0.4, 350.0], "DRAW", color=WHITE, line_mm=0.4)
# scale lines of the faders: 10, 5 and 0 thick, the two between them thin
for y, thick in ((260.0, True), (275.0, False), (290.0, True), (305.0, False), (320.0, True)):
    for n in range(4):
        x, e = 35.0 + 50 * n, 0 if thick else 2.0
        l0, l1 = x - 22.3 + e, x + 22.3 - e
        i0, i1 = x - (3.8 if thick and y != 320 else 5.8), x + (4.2 if thick and y != 320 else 6.2)
        if not thick:
            l0, l1 = (x - 20.3 if n == 0 else x - 22.3), (x + 20.7 if n == 3 else x + 22.7)
            l0, l1 = (14.7 if n == 0 else x - 22.3), (205.7 if n == 3 else x + 22.7)
            l0 = l0 if n == 0 else x - 22.3
        k = 0.2 if thick else 0.13
        # measured pieces: thick 12.7-31.2 and 39.2-57.7, thin 14.7-29.2 and 41.2-57.7, then 62.7-79.2
        L = (
            ([12.7 + 50 * n, 31.2 + 50 * n], [39.2 + 50 * n, 57.7 + 50 * n])
            if thick
            else ([14.7 if n == 0 else 12.7 + 50 * n, 29.2 + 50 * n], [41.2 + 50 * n, 205.7 if n == 3 else 57.7 + 50 * n])
        )
        for a, b in L:
            P.print("printed_line", [a, y - k, b, y + k], "DRAW", color=WHITE, line_mm=2 * k)
for i in range(5):
    dx = 50 * i
    word("10", [9.0 + dx, 259.1, 11.4 + dx, 260.9])
    word("5", [9.7 + dx, 289.1, 10.8 + dx, 290.9])
    word("0", [9.6 + dx, 319.1, 10.8 + dx, 320.9])
for t, *r in (
    ("L", 223.7, 61.4, 225.1, 63.9),
    ("MIX", 232.2, 61.4, 238.6, 63.9),
    ("R", 245.6, 61.4, 247.4, 63.9),
    ("dB", 223.2, 133.8, 225.7, 135.5),
    ("dB", 245.2, 133.8, 247.7, 135.5),
    ("FX", 244.7, 146.9, 248.5, 149.3),
    ("RETURN", 244.7, 150.4, 257.5, 152.9),
    ("0", 228.9, 165.2, 230.1, 167.0),
    ("10", 239.5, 165.2, 241.9, 167.0),
    ("FX PFL", 244.7, 177.0, 255.0, 179.5),
    ("FX", 244.7, 196.9, 248.5, 199.4),
    ("SEND", 244.5, 200.3, 253.1, 202.9),
    ("0", 228.9, 215.2, 230.1, 217.0),
    ("10", 239.5, 215.2, 241.9, 217.0),
    ("FADER", 244.7, 243.9, 255.3, 246.3),
    ("SHAPE", 244.5, 247.3, 254.9, 249.9),
    ("XFADER", 244.6, 273.9, 257.8, 276.3),
    ("SHAPE", 244.5, 277.3, 254.9, 279.9),
    ("REVERSE", 244.7, 300.0, 258.4, 302.6),
    ("CUT IN", 244.6, 323.8, 255.4, 326.3),
    ("XF OFF", 237.6, 334.4, 245.6, 336.2),
    ("REC OUT", 278.2, 30.0, 292.4, 32.5),
    ("L", 277.9, 47.4, 278.9, 49.2),
    ("R", 291.8, 47.4, 293.1, 49.2),
    ("ON", 282.7, 63.9, 287.6, 66.4),
    ("MASTER", 294.7, 80.5, 308.0, 83.1),
    ("0", 278.2, 103.3, 279.4, 105.1),
    ("10", 290.0, 103.3, 292.5, 105.2),
    ("BOOTH", 294.7, 112.5, 306.2, 115.1),
    ("0", 278.2, 135.3, 279.4, 137.1),
    ("10", 290.0, 135.3, 292.5, 137.1),
    ("C", 284.5, 146.7, 285.9, 148.5),
    ("BAL", 294.7, 146.9, 300.8, 149.3),
    ("L", 279.1, 165.2, 280.1, 167.0),
    ("R", 290.6, 165.2, 291.9, 167.0),
    ("L+R", 294.7, 177.0, 300.2, 179.5),
    ("SELECT", 294.6, 243.8, 305.9, 246.4),
    ("PFL", 278.6, 262.2, 282.3, 264.0),
    ("MIX", 287.7, 262.2, 292.3, 264.0),
    ("LEVEL", 294.7, 273.9, 304.1, 276.3),
    ("0", 278.9, 292.2, 280.2, 294.0),
    ("10", 289.5, 292.2, 292.0, 294.0),
    ("A", 66.7, 348.0, 70.7, 352.0),
    ("B", 150.0, 348.0, 152.6, 352.0),
    ("suitable for", 160.5, 344.7, 177.2, 347.1),
):
    word(t, r, **(dict(italic=True) if t == "suitable for" else {}))
scale(229.7)
scale(241.2)
for a, b in ((293.0, 301.0), (315.0, 323.2)):
    P.print(
        "printed_line",
        [235.1, a, 235.35, b],
        "DRAW",
        color=WHITE,
        line_mm=0.25,
        title="thin line between XFADER SHAPE, REVERSE and CUT IN",
    )
# the small signs: their true outlines from the drawing
RAWTOP = json.load(open(f"{P.raw}/work/top.json"))["features"]


def sign(x0, y0, x1, y1, icon):
    done, out = set(), []
    for f in RAWTOP:
        k = tuple(round(f[a], 1) for a in ("x0", "y0", "x1", "y1"))
        if (
            f["fill"]
            and f.get("pts")
            and f["x0"] >= x0
            and f["y0"] >= y0
            and f["x1"] <= x1
            and f["y1"] <= y1
            and k not in done
            and max(f["w"], f["h"]) > 1.5
        ):
            done.add(k)
            out.append([[round(a, 2), round(b, 2)] for a, b in f["pts"]])
    p = [q for o in out for q in o]
    P.print(
        "printed_icon",
        [min(a for a, _ in p), min(b for _, b in p), max(a for a, _ in p), max(b for _, b in p)],
        "DRAW",
        icon=icon,
        outlines=out,
        color=WHITE,
    )


sign(225.4, 262.1, 230.6, 264.2, "flat rising line: soft fader curve")
sign(240.0, 262.0, 245.2, 264.2, "steep rise with a round corner: fast fader curve")
sign(225.2, 292.1, 230.5, 294.2, "two crossing slopes: mixing curve")
sign(240.0, 292.0, 245.4, 294.2, "bracket with steep sides: cut curve")
sign(280.5, 314.0, 290.0, 323.8, "headphones")
for x, y in SCREWS:
    P.print(
        "recess",
        [x - 3.35, y - 3.35, x + 3.35, y + 3.35],
        "MKTOP",
        corner_r=3.35,
        depth_mm=0.6,
        note="countersunk screw hole, 6.7 mm wide at the surface",
    )
P.brand([24.0, 6.8, 100.8, 23.0], "MKTOP+DRAW", "nuo 4.0 word: red swoosh, white letters 11 mm high, red number")
P.brand([10.0, 346.3, 56.7, 353.7], "DRAW", "maker logo with two square signs, white")
P.brand([160.3, 348.1, 193.2, 355.3], "DRAW", "ETERNAL inductive fade logo of the crossfader, white with a red letter")
P.brand([277.6, 199.4, 292.8, 214.6], "DRAW", "hand-written signature, black")

RW = dict(face="rear", src="RDRAW")
rword = lambda t, a, b, c, d: word(t, [a, round(b + ZR, 2), c, round(d + ZR, 2)], "RDRAW", "rear")
for t, *r in (
    ("PHONO", 9.4, 2.9, 19.2, 5.0),
    ("LINE", 25.7, 3.0, 31.3, 5.0),
    ("PHONO", 37.4, 2.9, 47.2, 5.0),
    ("LINE", 53.7, 3.0, 59.3, 5.0),
    ("PHONO", 65.4, 2.9, 75.2, 5.0),
    ("LINE", 81.7, 3.0, 87.2, 5.0),
    ("MICRO", 103.4, 2.9, 112.3, 5.0),
    ("PHONO", 126.4, 2.9, 136.2, 5.0),
    ("LINE", 142.7, 3.0, 148.3, 5.0),
    ("L", 168.8, 3.0, 169.9, 5.0),
    ("MASTER", 177.0, 2.9, 187.7, 5.0),
    ("R", 194.6, 3.0, 196.1, 5.0),
    ("MASTER", 214.0, 2.9, 224.8, 5.0),
    ("SEND", 229.9, 2.9, 236.9, 5.0),
    ("RETURN", 242.2, 2.9, 252.5, 5.0),
    ("R", 5.5, 12.2, 6.9, 14.2),
    ("L", 5.7, 26.2, 6.9, 28.2),
    ("INPUT 1", 15.3, 33.9, 27.5, 36.5),
    ("INPUT 2", 43.1, 33.9, 55.7, 36.5),
    ("INPUT 3", 87.6, 33.9, 100.1, 36.5),
    ("INPUT 4", 132.0, 33.9, 144.8, 36.5),
    ("OUTPUTS", 181.8, 33.9, 197.0, 36.5),
    ("FX", 238.5, 34.0, 242.3, 36.5),
    ("R", 226.9, 44.2, 228.3, 46.2),
    ("L", 226.9, 58.2, 228.0, 60.2),
    ("PIN 3 = COLD", 231.6, 47.2, 249.0, 49.3),
    ("PIN 2 = HOT", 233.1, 51.2, 249.0, 53.3),
    ("PIN 1 = GND", 232.9, 55.3, 249.0, 57.3),
    ("GND", 39.4, 50.7, 45.3, 52.8),
    ("GND", 128.4, 50.7, 134.3, 52.8),
    ("L", 168.8, 67.5, 169.9, 69.5),
    ("BOOTH", 177.7, 67.5, 187.0, 69.5),
    ("R", 194.6, 67.5, 196.1, 69.5),
    ("BOOTH", 214.7, 67.5, 224.0, 69.5),
    ("FUSE: T 0.5A 5x20", 286.9, 54.2, 310.3, 56.3),
    ("MAINS INPUT", 287.5, 58.2, 309.5, 60.8),
):
    rword(t, *r)
for x, parts_ in (
    (254.35, ((2.97, 70.74),)),
    (152.33, ((2.97, 70.74),)),
    (226.35, ((2.97, 17.47), (22.99, 38.74))),
    (124.33, ((2.97, 17.47), (22.99, 38.74))),
    (63.33, ((2.97, 17.47), (22.99, 38.74))),
    (35.33, ((2.97, 17.47), (22.99, 38.74))),
):
    for a, b in parts_:
        P.print("printed_line", [x - 0.2, a + ZR, x + 0.2, b + ZR], "RDRAW", face="rear", color=WHITE, line_mm=0.4)
for x, sx in ((262.0, 1), (275.9, -1)):
    for z, sz in ((20.75, 1), (51.65, -1)):
        P.print(
            "printed_lines",
            [min(x, x + 1.1 * sx), min(z, z + 1.1 * sz) + ZR, max(x, x + 1.1 * sx), max(z, z + 1.1 * sz) + ZR],
            "RDRAW",
            face="rear",
            points=[[x + 1.1 * sx, z + ZR, x, z + ZR], [x, z + ZR, x, z + 1.1 * sz + ZR]],
            color=WHITE,
            line_mm=0.2,
            title="corner mark for the rating label",
        )
BIN = [
    f
    for f in json.load(open(f"{P.raw}/work/rear.json"))["features"]
    if f["fill"] and f.get("pts") and f["x0"] > 262.9 and f["x1"] < 274.9 and f["y0"] > 7.4 and f["y1"] < 19.4
]
inside = lambda f: any(
    g is not f and g["w"] < 3 and g["x0"] < f["x0"] and g["x1"] > f["x1"] and g["y0"] < f["y0"] and g["y1"] > f["y1"] for g in BIN
)
P.print(
    "printed_icon",
    [263.1, 7.6 + ZR, 274.6, 19.2 + ZR],
    "RDRAW",
    face="rear",
    icon="crossed-out wheeled bin (WEEE)",
    outlines=[[[round(a, 2), round(b + ZR, 2)] for a, b in f["pts"]] for f in BIN if not inside(f)],
    color=WHITE,
)
P.print("printed_fill", [263.9, 3.0 + ZR, 273.9, 5.5 + ZR], "RDRAW", face="rear", color=WHITE, title="bar under the bin")
P.brand([78.8, 56.5 + ZR, 145.2, 67.5 + ZR], "RDRAW", "nuo 4.0 word, all white", face="rear")
P.brand([9.38, 59.06 + ZR, 62.71, 67.46 + ZR], "RDRAW", "maker logo with two square signs", face="rear")
P.print(
    "printed_pattern",
    [262.6, 29.5 + ZR, 270.5, 50.6 + ZR],
    "ROUT",
    face="rear",
    on="rating_label",
    title="bar code, lines lie across the label, black on white",
    color="#141414",
)

# ==================================================================================================================== 9. PROOF
for f in ("flat",):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.flat_file(
            "MKTOP",
            f"work/{f}.json",
            note="Knobs are read from their printed ring of dots; toggles, keys and meters from their openings.",
        )
for src, f, name in (
    ("UTOP", "a58", "Used unit from above"),
    ("UFL", "a59", "Used unit from the front left"),
    ("UFR", "a60", "Used unit from the front right"),
):
    P.camera_file(
        src,
        f"work/cam-{f}.json",
        name,
        "Solved on the printed dots of the plate; every fifth dot was kept out as a test. Toggles, faders and pointers stand in other positions on this unit than in the packet.",
    )

P.gaps = [
    "Size: published as 370 x 320 x 80 mm, depth first. 80 mm is the case, rounded; with feet the plate stands 84.4 mm above the desk. That number comes from the dimension drawing of the later NUO4.0F, which has the same case; two rear photos of this unit give 77.5 to 79 mm for the case.",
    "Year: listed as 2010, but the rating label of the tested unit says April 2008 and the review is from February 2009. The packet gives 2008.",
    "Underside: no picture was found. Four feet and four screws are taken from the bottom drawing of the NUO4.0F. Reverb has two listings with photos, but its site turns the tool away; the links are kept.",
    "Left side: no picture. It is taken as the mirror image of the right wall.",
    "Side holes and side screws: read on two small shop photos, 2 mm uncertain. They stand 7 to 10 mm away from the drawing of the NUO4.0F, so that drawing was not used for them.",
    "Rear: no straight picture of this unit. Places come from the manual's vector drawing; its lower edge was put 2.5 mm above the underside of the case with the straight picture of the NUO4.0F and two angled photos (0.6 mm uncertain).",
    "Sockets, screws and mains module of the rear were measured on the WARM2 and checked by eye on this mixer and the NUO4.0F: the same parts; only the ground screws are smooth here and the XLR pins bright white. Pins, depths and everything behind the panels are estimates or sheet values.",
    "XLR screws: the manual draws them up to 2.6 mm off; the packet uses 19.8 x 19.8 mm as on the NUO4.0F picture.",
    "Fader caps: height 15.9 mm fitted on photos, 0.8 mm uncertain (14 to 15 mm on the sister's drawing). The manual draws them 2.6 mm behind their printed 0; the packet puts the white line on the scale as on the photos.",
    "Tip of the PRE/POST levers: its height is an estimate.",
    "Power light: never seen lit; green is an estimate.",
    "6.35 mm socket: on the used unit it sits 1.5 mm nearer to the player than drawn; the packet keeps the drawn place.",
    "Inside: no photo or service manual found; only the outlines of three circuit boards in the manual (page 51).",
    "Knobs on the used unit stand up to 0.8 mm off their axis (loose fit).",
    "Not placed: optional rack side panels and the ETERNAL crossfader; no picture found of either on this mixer.",
]
P.brief = dict(
    summary="Four-channel analogue DJ mixer: a flat black brushed plate with two bare aluminium fields on the right, slim fluted cone knobs in two sizes with red or white pointers, chrome GAIN knobs, five black fader caps with a white line, light bars as meters.",
    start_from="ecler-warm2: same maker, same construction (steel tray, two end panels, flat plate), same sockets, keys, toggles, screws and mains module.",
    new_shapes=[
        "Fluted cone knob in two sizes with a raised coloured pointer, one version chrome coloured.",
        "Fader cap with leaning sides, bevelled flat top and a white line that runs down both ends.",
        "Two silver fields: the plate itself without its black, not a second plate.",
        "Combo socket in the top with a PUSH plate at its right.",
        "Headphone socket with a long black neck, bright rim and hexagon nut.",
        "Female XLR with a bright rim and a grey tab.",
    ],
)
P.play = [
    "Input toggle: PHONO left, LINE right; on channels 3 and 4 LINE in the middle and MICRO right.",
    "PFL keys latch and light; the channel meters show the level before the fader.",
    "A / OFF / B puts the channel on a side of the crossfader.",
    "REVERSE swaps the two sides of the crossfader; CUT IN sets how far it moves before a channel opens.",
    "FADER SHAPE and XFADER SHAPE change the curves.",
    "SELECT blends PFL and MIX in the headphones.",
]
P.extra = dict(
    cut_outs=HOLES,
    sister_models=[
        dict(what="NUO4.0F (2025): same case, knobs, sockets; other layout with filters", src="FDIM"),
        dict(what="WARM2: same sockets, keys, toggles, mains module", src="W2END"),
    ],
    inside=dict(note="three circuit boards: main, rear and booth, outlines on page 51 of the manual", src="BOARDS"),
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
