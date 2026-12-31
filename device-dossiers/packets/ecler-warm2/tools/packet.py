"""Ecler WARM2 packet. Run from the packet folder: python3 tools/packet.py
Needs the private raw folder $RAW_ROOT/ecler-warm2/ (or RAW=...). MEASURE_KIT names the kit folder.

Frame: x from the outer face of the left wooden side, y from the rear end of the wooden sides, z from the desk; h from the top plate.
Places come from the maker's CAD drawing in the user manual (page 13, a picture inside the pdf, 0.46 mm per pixel, scaled on
185 and 372 mm) and were proved on three real units: 217 of 231 printed dots of the top lie within 0.18 mm (median 0.05) on the
maker's straight top picture, the 22 dots of the front within 0.08 mm. Heights come from photos with solved cameras."""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "ecler-warm2"
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)

# ================================================================================================================ 1. SOURCES
MAN = "manual/535164.pdf"
P.source(
    "DRAW",
    MAN,
    page=13,
    title="User manual p.13: CAD drawing of the rear, the top and the front, true to scale",
    tag="drw",
    tol=0.4,
)
P.source("COVER", MAN, page=1, title="User manual p.1: three-quarter photo of the unit")
P.source("FUNC", MAN, page=9, title="User manual p.9: numbered drawing and list of all controls and sockets")
P.source(
    "BOARDS", MAN, page=19, title="User manual p.19: outlines of the input and output circuit boards with their jumpers (inside)"
)
P.source("SPEC", MAN, page=22, title="User manual p.22: connectors, meter, supply, size and weight")
P.source(
    "W4DIM",
    "manual/571453_ecler_warm4_data_sheet.pdf",
    page=5,
    title="Data sheet of the sister model WARM4 p.5: dimension drawing with numbers, side view with feet and wooden side",
    tag="drw",
    tol=0.3,
)
P.source(
    "NEWMAN",
    url="https://www.ecler.com/images/downloads/user-manuals/Ecler_WARM2_User_Manual_EN.pdf",
    page=19,
    title="Later user manual p.19: mechanical diagram with the numbers 100, 81.00, 185.00, 399.1 and 372.00 mm",
    kind="manual",
    note="host not reachable from here: the numbers were read with a page reader",
)

P.source(
    "MKTOP",
    "shopify_ecler-dj-warm2-product-home.png",
    title="Maker picture, straight top view, 2000 px, switched off",
    tag="photo",
    tol=0.2,
)
P.source(
    "MKHERO",
    "shopify_ecler-dj-warm2-product-4.png",
    title="Maker picture, three-quarter view from the front right, 2500 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "MKENDS",
    "shopify_ecler-dj-warm2-product-5.png",
    title="Maker picture, straight front view (above) and straight rear view (below), 2000 px",
    tag="photo",
    tol=0.2,
)
P.source("STOP", "shopify_ecler-warm2-crop.jpg", title="Shop photo, straight top view, 1800 px", tag="photo", tol=0.25)
P.source(
    "SCLOSE",
    "shopify_ecler-rotarymixer-5.jpg",
    title="Shop photo, close view of the rear half of the top, 11 px per mm",
    tag="photo",
    tol=0.2,
)
P.source(
    "SHERO", "shopify_ecler-rotarymixer-2.jpg", title="Shop photo, three-quarter view from the front left", tag="photo", tol=0.4
)
P.source("SHIGH", "shopify_ecler-rotarymixer-6.jpg", title="Shop photo, high view from the front", tag="photo", tol=0.4)
P.source("SALT", "shopify_ecler-alt-1a.jpg", title="Shop photo from above, turned, switched on", tag="photo", tol=0.3)
P.source("SREAR", "shopify_ecler-rotarymixer-3.jpg", title="Shop photo, straight rear view", tag="photo", tol=0.3)
P.source("SFRONT", "shopify_ecler-rotarymixer-4.jpg", title="Shop photo, straight front view", tag="photo", tol=0.3)
TH = "static-thomann_"
P.source(
    "T64",
    TH + "17304764_800.jpg",
    title="Thomann photo, three-quarter view from the front right, switched on",
    tag="photo",
    tol=0.5,
)
P.source(
    "T99",
    TH + "17304799_800.jpg",
    title="Thomann photo, three-quarter view from the front left, switched on",
    tag="photo",
    tol=0.5,
)
P.source("T29", TH + "17304829_800.jpg", title="Thomann photo, high view from the front, switched on", tag="photo", tol=0.5)
P.source("T24", TH + "17304824_800.jpg", title="Thomann photo, high view from the rear, switched on", tag="photo", tol=0.5)
P.source("T79", TH + "17304779_800.jpg", title="Thomann photo, straight top view, switched on", tag="photo", tol=0.6)
P.source("T80", TH + "17304780_800.jpg", title="Thomann photo, straight rear view", tag="photo", tol=0.4)
P.source("T94", TH + "17304794_800.jpg", title="Thomann photo, straight front view", tag="photo", tol=0.4)
P.source("T81", TH + "17304781_800.jpg", title="Thomann photo, straight view of the right side", tag="photo", tol=0.6)
P.source("T74", TH + "17304774_800.jpg", title="Thomann photo, straight view of the bottom", tag="photo", tol=0.6)
P.source("T69", TH + "17304769_800.jpg", title="Thomann photo, contents of the box: mixer, mains cable, four black RCA covers")
P.source("T04", TH + "17304804_800.jpg", title="Thomann photo, close view of the left half of the top", tag="photo", tol=0.3)
P.source(
    "T09", TH + "17304809_800.jpg", title="Thomann photo, low close view of the knobs and their skirts", tag="photo", tol=0.3
)
P.source(
    "T14",
    TH + "17304814_800.jpg",
    title="Thomann photo, close view of the isolator, the channel knobs and the lit meters",
    tag="photo",
    tol=0.3,
)
P.source("T39", TH + "17304839_800.jpg", title="Thomann photo, close view of the right channel strip", tag="photo", tol=0.3)
P.source("W4TOP", TH + "18739894_800.jpg", title="Sister model WARM4, straight top view: one 12-segment meter lit up to amber")
P.source("W4REAR", TH + "18739893_800.jpg", title="Sister model WARM4, straight rear view: same sockets")
P.source("W4SIDE", TH + "18739891_800.jpg", title="Sister model WARM4, straight side view: same wooden side and screws")
P.source("W4KEY", TH + "18739936_800.jpg", title="Sister model WARM4, large view of the lit latching keys and small knobs")
P.source("W4PFL", TH + "18739921_800.jpg", title="Sister model WARM4, close view of the PFL keys, lit")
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
    title="Neutrik guide: XLR male chassis socket, A series",
    kind="part sheet",
)
P.source(
    "S_IEC",
    url="https://qualtekusa.com/wp-content/uploads/specsheets/723w-bel.pdf",
    title="Qualtek 723W: mains inlet with switch and fuse drawer, snap-in, 30.5 x 50 mm",
    kind="part sheet",
)
P.source(
    "S_POT",
    url="https://dtsheet.com/doc/1389015/27mm-size-metal-shaft-type-rk271-series810kb",
    title="Alps RK271 (Blue Velvet) potentiometer: 6 mm metal shaft",
    kind="part sheet",
)
P.source(
    "S_JACK",
    url="https://www.sameskydevices.com/product/resource/sj1-353xng.pdf",
    title="Same Sky SJ1-353: 3.5 mm socket with a plain round nose",
    kind="part sheet",
)
P.source(
    "S_CSK",
    url="https://raw.githubusercontent.com/shaise/FreeCAD_FastenersWB/master/Icons/ISO7046.svg",
    title="ISO 7046 countersunk screw with cross recess: M3 head 5.5 x 1.65 mm, recess 3.2 mm",
    kind="part sheet",
)
P.source(
    "S_PAN",
    url="https://images.static-thomann.de/pics/bdb/_26/263166/7279567_800.jpg",
    title="ISO 7045 pan head screw with cross recess, black",
    kind="part sheet",
)
P.source(
    "S_GND",
    url="https://support.allen-heath.com/hc/article_attachments/4403375000849",
    title="Allen & Heath spare parts: two kinds of turntable ground screw",
    kind="part sheet",
)


# =================================================================================================================== 2. BODY
W, D = pub(185.0, "NEWMAN", "over both wooden sides"), pub(372.0, "NEWMAN", "length of the wooden sides")
H = drw(84.5, "DRAW", "foot 4.4 + wooden side 81.0 - step of 0.9 from the wood to the plate; photos read 84.5 to 85.5", 0.7)
FOOT = photo(4.9, "T94", "desk to the underside of the case; drawn 4.4 to the wood", 0.3)
Y_FRONT = photo(371.1, "MKHERO", "face of the front panel", 0.4)
Y_REAR = photo(1.2, "T74", "face of the rear panel", 0.4)
P.identity = dict(
    brand="Ecler",
    model="WARM2",
    maker="NEEC Audio Barcelona S.L.",
    category="mixer",
    decks=0,
    mixer_channels=3,
    year_released=pub(2022, "SPEC", "first manual dated 22 December 2021, launch news December 2021, on sale in spring 2022"),
    status="current",
    colours=["black with beech sides"],
    naming="printed on the unit as WARM2; shops also write WARM 2",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(1.0, "MKTOP", "corner of the plate and of the wood seen from above", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(399.1, "NEWMAN", "end of the ground screw to the end of the front knobs"),
        height_mm=pub(100.0, "SPEC", "desk to the tops of the knobs, rounded"),
        weight_kg=pub(3.6, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=photo(101.25, "MKHERO", "plate 84.5 + small and middle knobs 16.75", 0.8),
        wooden_side_height_mm=photo(80.1, "T81", "real boards; the drawing says 81.0", 0.4),
        wooden_side_length_mm=photo(371.0, "STOP", "real boards; the drawing says 372.0", 0.6),
        case_width_without_wood_mm=photo(165.3, "MKENDS", "outer faces of the black shell; drawn 166.05", 0.5),
    ),
    feet=dict(count=4, dia_mm=20.0, centres_mm=[[32.5, 38], [152.5, 38], [32.5, 332], [152.5, 332]]),
    engine=dict(
        body_color="#262a2e",
        face_color="#1b1c1f",
        top_color="#17181a",
        legend_color="#d9dadc",
        top_roughness=0.38,
        top_metalness=0.7,
        top_plate_mm=1.6,
        top_plate_color="#17181a",
        top_plate_metal=True,
        cheeks=dict(thickness_mm=9.5, color="#dcae85", overlap_mm=9.5),
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="aluminium, black anodised",
        finish="fine brushed lines from left to right, silver-white lettering made by selective anodising (level with the plate, no paint relief)",
        color="#17181a",
        src="SCLOSE",
    ),
    dict(
        part="wooden sides",
        material="solid beech",
        finish="sanded, matt clear oil or lacquer, short dark flecks along the length; maker's own pictures show a darker brown lot (#b0743f)",
        color="#dcae85",
        src="T81",
    ),
    dict(
        part="front and rear panel",
        material="steel sheet",
        finish="coarse black powder paint with a satin gloss (orange peel, grain about 0.6 mm)",
        color="#1b1c1f",
        src="MKENDS",
    ),
    dict(part="outer shell", material="steel sheet", finish="fine matt black powder paint", color="#262a2e", src="T74"),
    dict(
        part="knobs",
        material="aluminium turned from solid",
        finish="black anodised, glossy on the skirt; top face bare, turned to a sunburst",
        color="#0c0c0e",
        src="T09",
    ),
]
P.specs = dict(
    channels="2 full channels and a third channel (line or microphone)",
    isolator="3 bands, 24 dB per octave, 300 Hz and 4 kHz, -inf to +12 dB",
    tone="BASS, MID, HIGH, 12 dB per octave, 200 Hz and 6.8 kHz",
    meters="12 segments, -30 to +20 dBV, one for PFL and a stereo pair for MIX",
    potentiometers="Alps Blue Velvet",
    supply="90-264 V AC, 47-63 Hz, 30 VA, fuse T 0.5 A 5 x 20 mm",
    phantom="18 V, 5 mA on MICRO",
    weight_kg=pub(3.6, "SPEC"),
)
P.io = [
    dict(panel="rear", what="XLR male, balanced HOUSE output", count=2),
    dict(
        panel="rear", what="RCA pairs (18 sockets): BOOTH, HOUSE, FX RETURN, FX SEND, REC, LINE 1 to 3, PHONO 1 and 2", count=10
    ),
    dict(panel="rear", what="6.35 mm TRS microphone input", count=1),
    dict(panel="rear", what="ground screw", count=1),
    dict(panel="rear", what="mains inlet with switch and fuse", count=1),
    dict(panel="front", what="6.35 mm headphone socket", count=1),
    dict(panel="front", what="3.5 mm headphone socket", count=1),
]
P.check("width over both wooden sides (shop photo, scale from the printed dots only)", 185.7, 185.0, "NEWMAN", 1.0)
P.check("length of the wooden sides (same photo)", 371.0, 372.0, "NEWMAN", 1.0)
P.check("height of the wooden sides (three straight photos)", 80.1, 81.0, "NEWMAN", 1.5)
P.check("end of the ground screw to the end of the front knobs", 387.85 + 10.55, 399.1, "NEWMAN", 1.0)
P.check("desk to the tops of the knobs (published as a round number)", 101.25, 100.0, "SPEC", 1.5)
P.check("distance of the two RCA sockets of a pair (Same Sky sheet)", 14.0, 14.0, "S_RCA", 1.0)

# ======================================================================================================== 3. PIECES OF THE CASE
SHELL = [
    [9.85, 82.2],
    [9.85, 7.5],
    [10.05, 6.5],
    [10.61, 5.66],
    [11.45, 5.1],
    [12.45, 4.9],
    [172.55, 4.9],
    [173.55, 5.1],
    [174.39, 5.66],
    [174.95, 6.5],
    [175.15, 7.5],
    [175.15, 82.2],
    [171.45, 82.2],
    [171.45, 81.1],
    [174.05, 81.1],
    [174.05, 7.5],
    [173.61, 6.44],
    [172.55, 6.0],
    [12.45, 6.0],
    [11.39, 6.44],
    [10.95, 7.5],
    [10.95, 81.1],
    [13.55, 81.1],
    [13.55, 82.2],
]


# Every shape below is written in the words of SHAPES.md. In a piece that points out of a wall, x runs to the right as seen from
# outside, y runs down and the height runs outward.
def bend(r, top, n=5):
    """a rounded upper edge as steps for `inset`: [how far the side moves in, height]"""
    return [
        [round(r * (1 - math.cos(math.radians(90 * i / n))), 3), round(top - r + r * math.sin(math.radians(90 * i / n)), 3)]
        for i in range(n + 1)
    ]


def arc(r, a0, a1, n=12):
    """points on a circle; degrees from up (a wall) or from the rear edge (the top), clockwise seen from outside"""
    return [
        [
            round(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def band(r0, r1, a0, a1, n=12):
    """a curved strip between two radii"""
    return arc(r1, a0, a1, n) + arc(r0, a1, a0, n)


def teeth(r, count, depth):
    """a round outline with V grooves that meet at the rim"""
    return [
        [
            round((r - depth * (i % 2)) * math.sin(math.pi * i / count), 3),
            round(-(r - depth * (i % 2)) * math.cos(math.pi * i / count), 3),
        ]
        for i in range(2 * count)
    ]


def cross(top, wide, arm, depth):
    """a cross recess as two wedges that are cut away"""
    q = [[-wide / 2, top + 0.02], [wide / 2, top + 0.02], [0.45 * wide / 2, top - depth], [-0.45 * wide / 2, top - depth]]
    return [dict(pts=[[round(a, 3), round(b, 3)] for a, b in q], d=arm, turn=turn, cut=True) for turn in (0, 90)]


def sink(z, wide, through, up=1, at=(0, 0)):
    """a 90 degree countersink with its through hole, open toward z (up=1: seen from above)"""
    return dict(
        rz=[[0.01, 0], [wide / 2 + 0.02, 0], [through / 2, (wide - through) / 2 + 0.02], [through / 2, 4.0], [0.01, 4.0]],
        at=[at[0], at[1], z],
        axis=[0, 0, -up],
        cut=True,
    )


SCREWS = [(x, y) for y in (7.5, 120.0, 232.5, 364.5) for x in (17.5, 167.5)]
SCREWS_BOTTOM = [(32.3, 7.0), (153.0, 6.8), (32.0, 364.7), (153.2, 364.6)]
P.part(
    "outer_shell",
    "Outer shell: bottom and both side walls bent from one sheet",
    "chassis",
    dict(
        w=photo(
            165.3,
            "MKENDS",
            "outer faces, x 9.85 to 175.15; 164.4 to 165.5 read at eight heights from the front and the rear, 166.05 in the drawing",
            0.5,
        ),
        d=photo(370.0, "T74", "y 1.0 to 371.0", 0.8),
        h=photo(77.3, "MKENDS", "z 4.9 to 82.2", 0.5),
    ),
    dims=dict(
        sheet_t=photo(
            1.1, "MKENDS", "bright bare edge 0.9 to 1.0 seen from the front and the rear, plus the paint on both faces", 0.2
        ),
        gap_to_wood=photo(0.35, "MKENDS", "narrow dark line between the wall and the wood, 0.1 to 0.7", 0.3),
        lower_corner_outer_r=photo(2.6, "MKENDS", "lower corners seen from the front", 0.4),
        gap_to_plate=photo(
            0.8,
            "MKENDS",
            "dark gap between the upper edge of the wall and the plate; the wood shows through it at the corners",
            0.3,
        ),
        top_flange_w=photo(3.7, "MKENDS", "its bright end is seen at all four corners: from the wall to x 13.55 and 171.45", 0.3),
        screw_tab_w=est(
            14.0,
            "the two middle plate screws on each side stand 7.65 mm inside the wall, so the flange must be wider there; not seen",
            4,
        ),
        screw_tab_len=est(20.0, "same", 8),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[round(x - 92.5, 2), z] for x, z in SHELL], d=370.0)]
        + [dict(box=[10.4, 20.0, 1.1], at=[s * 73.8, y - 186.0, 81.1]) for s in (-1, 1) for y in (120.0, 232.5)]
        + [sink(4.9 - 0.02, 6.1, 3.2, up=-1, at=(round(x - 92.5, 2), round(y - 186.0, 2))) for x, y in SCREWS_BOTTOM],
        base="desk; x from the middle of the unit",
        c="photo",
        src="MKENDS",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="steel sheet 1.1 mm",
    colour="#262a2e",
    finish="fine matt black powder paint; the cut front and rear edges look brighter, worn at the corners",
    detail=[
        "C-shaped tray, open at the front and the rear, where the two end panels stand inside it.",
        "The wooden sides hide the side walls; only the bottom and the thin front and rear edges are seen.",
        "Four countersunk screws in the bottom, near the ends, hold the flanges of the end panels.",
    ],
    refs=[("MKENDS", "the bare edge round the front panel", [1507, 795, 1710, 911]), ("T74", "the bottom"), ("DRAW", "outline")],
    build=[
        "Extrude the outline along y from 1.0 to 371.0.",
        "Add the four tabs under the middle plate screws.",
        "Cut four countersunk holes in the bottom for screw_plate.",
    ],
    unknown=["shape of the flange between its two ends", "vents: none is seen on any side"],
)
# the folded edge behind the slits, x from the middle of the panel, seen from the front; y down
FOLD = [
    [-81.17, 38.0],
    [-81.17, -37.0],
    [-78.52, -37.0],
    [-78.52, -38.8],
    [79.18, -38.8],
    [79.18, -37.0],
    [81.83, -37.0],
    [81.83, 38.0],
]
for side, face_y, key, more in (
    (
        "front",
        Y_FRONT,
        "front",
        "holes: 11.5 mm for the 6.35 mm socket, 7.7 mm for the 3.5 mm socket, two shaft holes, one countersunk screw",
    ),
    (
        "rear",
        Y_REAR,
        "rear",
        "holes: 10.3 mm for each RCA collar and the microphone socket, 23 mm for each XLR collar, 27.5 x 46.5 mm for the mains module",
    ),
):
    P.part(
        f"{side}_panel",
        f"{side.capitalize()} panel",
        "panel",
        dict(
            w=photo(161.85, "MKENDS", "x 11.25 to 173.1", 0.6),
            hgt=photo(
                75.1, "MKENDS+SREAR+SFRONT", "z 6.5 to 81.6; 74.8 to 75.3 read on the front and the rear of two units", 0.4
            ),
            h=est(1.3, "same sheet as the shell; its own edge is folded inward and not seen", 0.3),
        ),
        dims=dict(
            corner_r=0.4,
            edge_r=photo(1.4, "MKHERO", "soft bend all round, where the sheet turns inward", 0.4),
            corner_notch_w=photo(1.8, "MKENDS", "relief cut in the two lower corners", 0.4),
            corner_notch_w_top=photo(
                2.4, "MKENDS", "relief cut in the two upper corners, where the flange of the shell passes", 0.4
            ),
            corner_notch_h=photo(1.7, "MKENDS", "all four", 0.4),
            gap_to_shell=photo(0.45, "MKENDS+SREAR", "dark line below and at both sides, 0.35 to 0.7", 0.25),
            gap_to_plate=photo(1.2, "MKENDS+SREAR", "dark line between the panel and the top plate, 1.0 to 1.3", 0.3),
            flange_depth=est(12.0, "the plate and bottom screws, 7 mm from the ends, go into the folded flanges", 4),
            fold_touches_shell_at=est(
                6.0,
                "behind the face of the panel: from there on the folded edge fills the slit, because the screws pull it against the shell and no light comes through the slits on any picture; its real shape is not seen",
                3,
            ),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, 0]] + bend(1.4, 12.0), w=161.85, d=75.1, r=0.4, at=[0, 0, -10.7]),
                dict(box=[159.25, 72.5, 10.9], at=[0, 0, -10.9], cut=True),
            ]
            + [
                dict(box=[2 * a, 3.4, 20], at=[sx * 80.925, sy * 37.55, -15], cut=True)
                for sx in (-1, 1)
                for sy, a in ((1, 1.8), (-1, 2.4))
            ]
            + [
                dict(
                    xy=[[x if side == "front" else -x, y] for x, y in FOLD],
                    holes=[[[-79.6, -36.2], [79.6, -36.2], [79.6, 36.2], [-79.6, 36.2]]],
                    h=6.0,
                    at=[0, 0, -10.7],
                    colour="#0c0c0d",
                )
            ],
            base="inner face of the sheet; the folded edges reach 10.7 mm further into the case; the holes are cut from the list cut_outs",
            c="photo",
            src="MKENDS",
            tol=0.4,
        ),
        look=dict(type="panel"),
        material="steel sheet",
        colour="#1b1c1f",
        finish="coarse black powder paint, satin gloss, grain about 0.6 mm; white screen print",
        detail=[
            "Flat pan with four edges folded inward; it stands inside the shell, level with its edge within 0.3 mm.",
            "The slits round it (0.45 mm to the shell, about 1.2 mm to the top plate) are black: the folded edges behind them stop the light.",
            "The soft bends catch the light: a bright band 1 mm high along the upper and the lower edge.",
            more,
            "Every hole with its place and size: dossier.json, cut_outs; the same holes are cut in the profile.",
        ],
        printed="see front_panel.prints and rear_panel.prints in dossier.json",
        refs=[
            ("MKENDS", "straight view"),
            ("S" + side.upper(), "straight view of another unit"),
            ("T94" if side == "front" else "T80", "straight view of a third unit"),
            ("DRAW", "holes and print"),
        ],
        build=[
            "Pan with edge_r on its four edges and flanges of flange_depth.",
            "Cut the corner notches and the holes.",
            "Coarse paint as a bump map (0.6 mm grain, 0.05 mm deep).",
            "Print as a decal.",
        ],
        unknown=["thickness, depth of the folded flanges"],
    )
P.part(
    "top_cover",
    "Top cover plate",
    "plate",
    dict(
        w=photo(164.0, "MKENDS+MKTOP+STOP", "x 10.5 to 174.5; 163.75 to 164.7 read on four pictures, 163.3 in the drawing", 0.6),
        d=photo(369.5, "STOP", "y 1.25 to 370.75", 0.6),
        h=photo(1.6, "SREAR+T80+MKENDS", "rear edge 1.6 and 1.65 on two units, front edge 1.4 on a third", 0.2),
    ),
    dims=dict(
        corner_r=photo(1.0, "MKTOP", "corners", 0.5),
        edge_break=photo(0.3, "MKENDS", "small bevel at the front corners", 0.2),
        countersink_dia=photo(6.5, "SCLOSE", "eight screw holes at the surface", 0.3),
        gap_to_wood=photo(
            1.0, "MKTOP+MKHERO", "black line along both sides; it can be 0.2 on one side and 1.5 on the other", 0.5
        ),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#17181a",
    finish="black anodised, brushed from left to right; under studio light it reads #2a2a2d, lettering #d9dadc",
    detail=[
        "One flat plate on top of the case, not let in: its edge is seen from the front as a dark strip.",
        "Every opening is listed in assembly.json; the countersunk screw holes are the recess prints of the top.",
        "Very slight bow seen on the maker's unit (under 0.3 mm).",
    ],
    printed="selective anodising (the maker's words): lettering is flat metal-white, not raised",
    refs=[
        ("MKTOP", "whole plate"),
        ("STOP", "whole plate, other unit"),
        ("SCLOSE", "brushed finish, print and screws from close"),
        ("DRAW", "openings and print"),
    ],
    build=[
        "Plate with rounded corners.",
        "Cut the openings and the 90 degree countersinks.",
        "Anisotropic black metal, brushing along x.",
        "Print as a mask between black and bare aluminium.",
    ],
    unknown=["shaft holes under the knobs: their size is an estimate"],
)
P.part(
    "wooden_side",
    "Wooden side",
    "panel",
    dict(
        w=pub(372.0, "NEWMAN", "length; real boards measure 371.0 +- 0.6"),
        hgt=photo(
            80.1,
            "T81+SREAR+T80+MKENDS",
            "78.3 to 80.9 on eight board ends of three units, 80.1 on the straight side photo; drawn and published 81.0",
            0.9,
        ),
        h=photo(
            9.5,
            "MKENDS+STOP",
            "thickness; 9.0 to 9.9 read on eight places; 10.0 in the drawing, which leaves no room for the case",
            0.4,
        ),
    ),
    dims=dict(
        corner_r=photo(1.0, "T81", "corners seen from the side", 0.4),
        edge_r=photo(1.2, "MKENDS", "long edges, rounded by sanding", 0.4),
        counterbore_dia=photo(
            8.2, "SHERO+T81+W4SIDE", "circles laid on three holes of the solved photo; 7.9 to 8.4 on the two straight ones", 0.3
        ),
        counterbore_depth=est(6.6, "the rim of the screw head lies 5.0 mm deep; plus the height of that rim", 1),
        through_hole_dia=est(4.5, "clear hole for an M4 screw, hidden under its head", 0.5),
        hole_y_rear=photo(
            66.0, "SHERO+T81+W4SIDE", "240 mm apart and equally far from both ends of the board on all three pictures", 0.5
        ),
        hole_y_front=photo(306.0, "SHERO+T81+W4SIDE", "same", 0.5),
        hole_z_low=photo(19.2, "SHERO+T81", "from the desk: 19.0 and 19.4", 0.4),
        hole_z_high=photo(60.2, "SHERO+T81", "from the desk: 60.1 and 60.5", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[i, round(1.2 - (z - 8.3), 3)] for i, z in bend(1.2, 9.5)[::-1]] + bend(1.2, 9.5), w=372.0, d=80.1, r=1.0)
        ]
        + [
            q
            for x in (-120.0, 120.0)
            for z in (19.2, 60.2)
            for q in (
                dict(cyl=[8.2, 8.0], at=[x, round(44.65 - z, 2), 2.9], cut=True),
                dict(cyl=[4.5, 12.0], at=[x, round(44.65 - z, 2), -1.0], cut=True),
            )
        ],
        base="inner face; x along the board, y down",
        c="photo",
        src="SHERO+T81",
        tol=0.4,
    ),
    look=dict(type="panel", style="wood"),
    material="solid beech",
    colour="#dcae85",
    finish="fine sanded, matt clear coat; grain along the length with 2 to 6 mm long dark flecks (#b5804f); end grain at the front and rear ends",
    detail=[
        "The same board on both sides, turned by half a turn: its holes are symmetric from front to rear.",
        "The maker's logo is burnt or engraved into the outer face, dark brown (#4a2f1e): zone y 90 to 281, z 30 to 60, kept as a blank brand zone.",
        "Stands 0.2 mm above the plate and 0.3 mm below the case (4.6 to 84.7 mm above the desk).",
        "Colour differs from unit to unit: light beech in shops (#dcae85), reddish brown in the maker's pictures (#b0743f).",
    ],
    refs=[
        ("T81", "straight side view"),
        ("SHERO", "left side with three of its holes"),
        ("MKHERO", "side, counterbores and end grain"),
        ("W4SIDE", "the same board on the WARM4"),
        ("W4DIM", "dimension drawing with 81 and 372"),
    ],
    build=[
        "Box with edge_r on all long edges.",
        "Four counterbores with a through hole.",
        "Beech wood shader: flecks along y, end grain on the two short faces.",
        "Leave the engraving out (brand zone).",
    ],
    unknown=["depth of the engraving"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(20.0, "T74", "circle fitted on all four, spread 0.06", 0.2), h=FOOT),
    dims=dict(edge_r=photo(0.8, "T94", "rounded lower edge; the part that touches the desk is 18.5 mm wide", 0.4)),
    profile=dict(
        kind="revolve", rz=[[9.2, 0], [9.75, 0.25], [10.0, 0.8], [10.0, 4.9]], base="desk", c="photo", src="T94+T74", tol=0.3
    ),
    look=dict(type="foot"),
    material="black rubber",
    colour="#33363c",
    finish="matt, dusty dark grey against the black case",
    detail=["Plain disc without a screw or hole."],
    refs=[("T74", "all four from below"), ("T94", "height and rounded edge"), ("DRAW", "20 mm wide, 4.4 mm to the wood")],
    build=["Revolve the outline."],
    unknown=["glued or pushed in: not seen"],
)
CSK = [[1.5, 0], [2.6, 1.35], [2.75, 1.45], [2.75, 1.65]]
P.part(
    "screw_plate",
    "Countersunk screw M3, cross recess, black",
    "screw",
    dict(
        dia=photo(5.5, "SCLOSE", "head in a 6.5 mm countersink; the same as ISO 7046 M3", 0.3),
        h=est(1.65, "std:screw_countersunk_phillips_iso7046", 0.1),
    ),
    dims=dict(
        recess_w=photo(3.2, "SHIGH+MKENDS", "across the cross", 0.3),
        recess_arm_w=photo(0.75, "MKENDS", "width of an arm", 0.2),
        recess_depth=est(1.5, "usual depth of a PH1 recess", 0.4),
        below_surface=photo(0.5, "SCLOSE+MKENDS", "head 5.5 in a 90 degree countersink that is 6.5 wide at the surface", 0.3),
        opening_dia=photo(6.5, "SCLOSE", "hole in the top plate at its surface: a 90 degree countersink, 3.2 mm through", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=CSK,
        solids=[dict(rz=CSK)] + cross(1.65, 3.2, 0.75, 1.5),
        base="lower end of the cone",
        c="photo",
        src="MKENDS+S_CSK",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#101113",
    finish="black zinc, satin",
    detail=[
        "Sunk about half a millimetre, so a black ring shows round the head.",
        "The cross points in a different direction on every screw.",
    ],
    standard="screw_countersunk_phillips_iso7046",
    refs=[
        ("SCLOSE", "from close", [668, 1511, 792, 1622]),
        ("SHIGH", "front corner", [1272, 1060, 1330, 1098]),
        ("MKENDS", "the one in the front panel", [740, 653, 836, 747]),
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
        dia=photo(4.6, "MKENDS", "circle fitted on ten screws, spread 0.05; drawn 5.2", 0.2),
        h=est(1.9, "std:screw_pan_phillips_iso7045, M2.5 head 4.7 to 5.0 wide is 2.0 high", 0.3),
    ),
    dims=dict(
        recess_w=photo(2.7, "MKENDS", "across the cross, median of fourteen heads", 0.2),
        recess_arm_w=photo(0.8, "MKENDS", "width of an arm; its walls run out in round corners", 0.2),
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
    finish="black, glossy: a small bright spot on the dome",
    detail=["Ten hold the RCA blocks, four hold the two XLR sockets."],
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("MKENDS", "beside the BOOTH sockets", [751, 1250, 832, 1321]),
        ("SREAR", "all fourteen"),
        ("S_PAN", "the same head form"),
    ],
    build=["Revolve the domed head.", "Cut the cross recess."],
)
PAN_SIDE = [[3.6, 0], [3.6, 1.6], [2.7, 2.15], [1.4, 2.5], [0.0, 2.6]]
P.part(
    "screw_side",
    "Screw of the wooden sides, cross recess, black",
    "screw",
    dict(
        dia=photo(7.2, "T81", "black head in the 8.2 mm hole", 0.4), h=est(2.6, "usual pan head of this width (M3.5 to M4)", 0.5)
    ),
    dims=dict(
        rim_below_wood=photo(
            5.0,
            "SHERO+T81",
            "rim of the head below the face of the wood: 5.0 to 5.5 in three holes of the solved photo, 3.5 to 4.9 from the shift on the straight one",
            0.7,
        ),
        recess_w=est(4.0, "PH2 recess", 0.6),
        recess_arm_w=est(1.1, "PH2 recess", 0.3),
        recess_depth=est(1.9, "PH2 recess", 0.4),
    ),
    profile=dict(
        kind="solids",
        rz=PAN_SIDE,
        solids=[dict(rz=PAN_SIDE)] + cross(2.6, 4.0, 1.1, 1.9),
        base="seat in the counterbore",
        c="est",
        src=None,
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#101113",
    finish="black, glossy",
    detail=[
        "Sits deep in the counterbore, its dome about 4 mm below the face of the wood; from an angle one mostly sees the bare wall of the hole."
    ],
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("MKHERO", "front pair on the right side", [1322, 947, 1377, 1037]),
        ("T81", "all four of the right side"),
        ("W4SIDE", "the same on the WARM4"),
    ],
    build=["Revolve the head.", "Cut the cross recess."],
    unknown=["thread and length"],
)

# ================================================================================================================ 4. THE KNOBS
P_S = [
    [2.85, 0],
    [2.85, 1.75],
    [8.06, 1.75],
    [8.36, 2.05],
    [8.36, 3.9],
    [6.0, 4.75],
    [6.0, 6.35],
    [6.42, 6.75],
    [6.42, 15.95],
    [5.95, 16.75],
]
P_M = [
    [2.85, 0],
    [2.85, 1.75],
    [10.5, 1.75],
    [10.8, 2.05],
    [10.8, 3.9],
    [7.3, 4.75],
    [7.3, 6.35],
    [7.9, 6.75],
    [7.9, 15.95],
    [7.4, 16.75],
]
P_L = [
    [2.85, 0],
    [2.85, 1.05],
    [15.49, 1.05],
    [15.79, 1.35],
    [15.79, 3.2],
    [10.65, 4.05],
    [10.65, 5.65],
    [11.87, 6.05],
    [11.87, 15.25],
    [11.35, 16.05],
]
KNOB = dict(
    s=dict(
        units=("1.9", "1.6", 0.3),
        rz=P_S,
        dia=16.72,
        cap=12.84,
        neck=12.0,
        disc=11.8,
        h=16.75,
        gap=1.75,
        flutes=35,
        groove=0.45,
        notch=(1.75, 0.65),
        tri=(1.85, 1.9),
        apex=8.15,
        dots=9.89,
        dot=1.17,
        word="Small knob",
    ),
    m=dict(
        units=("2.2", "2.85", 0.45),
        rz=P_M,
        dia=21.6,
        cap=15.8,
        neck=14.6,
        disc=14.6,
        h=16.75,
        gap=1.75,
        flutes=42,
        groove=0.48,
        notch=(2.5, 0.8),
        tri=(2.35, 2.3),
        apex=10.45,
        dots=13.20,
        dot=1.75,
        word="Middle knob",
    ),
    l=dict(
        units=("4.3", "3.4", 0.55),
        rz=P_L,
        dia=31.58,
        cap=23.74,
        neck=21.3,
        disc=22.6,
        h=16.05,
        gap=1.05,
        flutes=64,
        groove=0.5,
        notch=(3.9, 0.9),
        tri=(3.6, 3.2),
        apex=14.9,
        dots=18.29,
        dot=2.37,
        word="Large knob",
    ),
)
USE = dict(
    s="TRIM, FX SEND, all four knobs of channel 3, headphone VOLUME and SOURCE",
    m="HIGH, MID and BASS of channels 1 and 2, HOUSE, BOOTH",
    l="isolator BASS, MID, HIGH and the channel volumes 1 and 2",
)
CROP = dict(
    s=[
        ("SCLOSE", "TRIM of channel 3 from close", [1025, 649, 1247, 938]),
        ("MKHERO", "FX SEND of channel 2", [1449, 414, 1563, 561]),
        ("T39", "flutes, notch and triangle", [210, 358, 322, 503]),
    ],
    m=[
        ("SCLOSE", "HIGH of channel 2 from close", [1330, 393, 1600, 692]),
        ("MKHERO", "HIGH of channel 2", [1764, 207, 1899, 351]),
        ("T39", "flutes, notch and triangle", [606, 145, 726, 275]),
    ],
    l=[
        ("MKHERO", "isolator MID", [991, 437, 1188, 622]),
        ("T14", "isolator MID and channel 1", [363, 109, 496, 237]),
        ("T09", "side of the skirt", [473, 200, 578, 307]),
    ],
)


def knob_shape(k):
    """skirt and neck turned; cap with V grooves inside its own outline; white triangle lying on the cone of the skirt"""
    rz, cap, disc, top = k["rz"], k["cap"] / 2, k["disc"] / 2, k["h"]
    low, z0 = rz[6], rz[7][1]  # top of the neck, lower end of the straight cap
    slope = (cap - disc) / (top - rz[8][1])
    skirt = rz[:7] + [[low[0] - 0.3, low[1] + 0.4]]
    outline = [
        [low[0] - 0.02, low[1]],
        [cap + 0.05, z0 + 0.05 * (z0 - low[1]) / (cap - low[0])],
        [cap + 0.05, round(top - (cap + 0.05 - disc) / slope, 3)],
        [disc, top],
    ]
    (r1, z1), (r2, z2) = rz[4], rz[5]  # the cone of the skirt
    n = math.hypot(r1 - r2, z1 - z2)
    out, down, foot = (r1 - r2) / n, (z1 - z2) / n, k["apex"] - k["tri"][1]
    return [
        dict(rz=skirt),
        dict(
            xy=teeth(cap, k["flutes"], k["groove"]),
            h=round(top - low[1], 3),
            at=[0, 0, low[1]],
            within=dict(rz=[[round(a, 3), round(b, 3)] for a, b in outline]),
        ),
        dict(
            box=[k["notch"][1], 2 * k["notch"][0], 1.0],
            r=round(k["notch"][1] / 2 - 0.02, 3),
            at=[0, round(-disc, 3), round(top - 0.4, 3)],
            cut=True,
        ),
        dict(
            pts=[[-k["tri"][0] / 2, 0], [k["tri"][0] / 2, 0], [0, round(k["tri"][1] / out, 3)]],
            d=0.1,
            at=[0, round(-foot, 3), round(z1 + (foot - r1) * (z2 - z1) / (r2 - r1), 3)],
            axis=[0, round(-out, 4), round(down, 4)],
            colour="#eceded",
        ),
    ]


for t, k in KNOB.items():
    P.part(
        f"knob_{t}",
        f"{k['word']} with skirt",
        "knob",
        dict(
            dia=photo(k["dia"], "SCLOSE+T09", "outer rim of the skirt", 0.2),
            h=photo(k["h"], "SCLOSE+T09", "top face above the panel, solved cameras on two units", 0.3),
            top_dia=photo(k["disc"], "MKTOP", "bright top face", 0.25),
        ),
        dims=dict(
            cap_dia=photo(k["cap"], "T14+T94", "fluted part", 0.2),
            neck_dia=photo(k["neck"], "T09", "smooth neck between the flutes and the skirt", 0.4),
            gap_under_skirt=photo(k["gap"], "T94+T81", "light seen under the skirt", 0.3),
            shaft_dia=photo(5.7, "T94", "seen in the gap; 6.0 on the Alps sheet", 0.4),
            flutes=k["flutes"],
            flute_depth=photo(
                k["groove"],
                "SCLOSE+T14",
                "as deep as the bevel is wide: the grooves start at the edge of the bright disc and meet at the outer rim, so the bevel shows a ring of small triangles",
                0.12,
            ),
            flute_pitch=photo(
                round(math.pi * k["cap"] / k["flutes"], 2), "T09+T14", "outline of the cap divided by the number of grooves", 0.05
            ),
            flute_z0=photo(k["gap"] + 5.0, "T09", "lower end of the flutes above the panel", 0.4),
            notch_w=photo(
                k["notch"][1],
                "STOP+SCLOSE+T39+T14",
                "black slot at the edge of the top face, above the triangle, full width at half darkness",
                0.15,
            ),
            notch_len=photo(
                k["notch"][0],
                "STOP+SCLOSE+T39+T14",
                f"from the rim of the bright disc inward: {k['units'][0]} on the shop's unit, {k['units'][1]} on Thomann's; the middle is given",
                k["units"][2],
            ),
            notch_depth=est(0.4, "a grey band as wide as half the slot is seen on one of its walls (SCLOSE)", 0.3),
            triangle_base=photo(k["tri"][0], "MKTOP", "white triangle on the skirt, base toward the cap", 0.2),
            triangle_len=photo(k["tri"][1], "MKTOP+STOP", "same, point outward", 0.3),
            triangle_tip_r=photo(k["apex"], "MKTOP", "from the axis to the point of the triangle", 0.3),
            opening_dia=est(7.0, "plain hole for the 6 mm shaft, hidden under the skirt", 1.0),
        ),
        profile=dict(
            kind="revolve",
            rz=k["rz"],
            solids=knob_shape(k),
            base="face of the panel (the shaft is drawn up to the skirt); rz is the outline, solids the full shape with grooves and triangle, pointing to the rear (on the front panel: up)",
            c="photo",
            src="SCLOSE+T09+T94",
            tol=0.25,
        ),
        look=dict(type="knob", style="alu fluted skirt", cap_color="#c9cacd", body_color="#0c0c0e"),
        material="aluminium, turned from solid (the manual says so); no visible screw",
        colour="#0c0c0e",
        finish="black anodised: skirt glossy, neck smooth, cap finely fluted; the top face is bare metal (piece knob_"
        + t
        + "_face)",
        detail=[
            f"Used for {USE[t]}.",
            "All three sizes share one side outline: rim of 2 mm, cone up to a smooth neck, fluted cap with a 0.8 mm bevel on top.",
            f"{k['flutes']} V grooves that meet at the rim, a zigzag outline, the same all round; they run out into the bevel.",
            "A white triangle on the skirt and a black round-ended notch in the top face turn with the knob. The notch is missing on the maker's own pictures.",
        ],
        printed="white triangle on the skirt, point outward",
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "DRAW", "first to last dot of the scale", 3)),
        mount="pushed on the 6 mm shaft of an Alps potentiometer",
        refs=CROP[t] + [("S_POT", "the potentiometer under it")],
        build=[
            "Revolve the outline.",
            "Cut the grooves from flute_z0 up through the bevel.",
            "Add the triangle as print and the notch as a 0.4 mm deep cut, black inside.",
            "Turn cap and triangle together.",
        ],
        unknown=["bore and fixing"],
    )
    P.part(
        f"knob_{t}_face",
        f"Bare top face of the {k['word'].lower()} (same block of metal, own entry because of its finish)",
        "other",
        dict(
            dia=photo(k["disc"], "MKTOP", "bright disc", 0.25),
            h=est(0.1, "the bare face has no height of its own; 0.1 keeps it apart from the black body", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[k["disc"], 0.1]),
                dict(
                    box=[k["notch"][1], 2 * k["notch"][0], 1.0],
                    r=round(k["notch"][1] / 2 - 0.02, 3),
                    at=[0, round(-k["disc"] / 2, 3), -0.5],
                    cut=True,
                ),
            ],
            base="0.05 below the top of the knob; the notch points where the triangle points and shows the black body under it",
            c="photo",
            src="STOP+SCLOSE+T39+T14",
            tol=0.2,
        ),
        look=dict(type="disc"),
        material="bare aluminium",
        colour="#c9cacd",
        finish="spun metal: fine turned rings give a sunburst of light and dark wedges that stays with the light, not with the knob",
        refs=[("MKTOP", "straight from above"), ("T14", "from close"), ("SCLOSE", "sunburst from close")],
        build=[
            "Flat disc with an anisotropic material, tangent along the circle.",
            "Cut the black notch (notch_w x notch_len of the knob) at its edge.",
        ],
    )

# ============================================================================================== 5. KEYS, TOGGLES, LIGHTS ON TOP
P.part(
    "pfl_key",
    "PFL latching key",
    "button",
    dict(
        dia=photo(9.8, "MKTOP+STOP", "silver disc, six keys on two units 9.66 to 9.84", 0.15),
        h=photo(3.0, "MKHERO+SHIGH", "released; latched keys stand 1.0 high (0.8 to 1.04 on the lit unit)", 0.25),
    ),
    dims=dict(
        opening_dia=photo(11.0, "T04+STOP", "hole in the plate", 0.2),
        top_edge_r=photo(0.4, "W4KEY", "rounded edge", 0.2),
        h_latched=photo(1.0, "T04+T39", "pressed in and lit", 0.2),
        window_mid_r=photo(3.58, "MKTOP+STOP", "middle of the curved light window, toward the rear edge of the key", 0.1),
        below_plate=est(3.0, "the key goes on below the plate; seen only as a dark ring in the gap", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[9.8, 6.0], at=[0, 0, -3.0], round=0.4),
            dict(xy=band(3.0, 4.16, -37.5, 37.5), h=1.0, at=[0, 0, 2.7], cut=True),
        ],
        base="upper face of the plate, key released",
        c="photo",
        src="MKTOP+W4KEY",
        tol=0.2,
    ),
    look=dict(type="button", style="round metal", cap_color="#c4c6ca", light="#ff9a12"),
    material="plastic with a metal finish or turned aluminium",
    colour="#c4c6ca",
    finish="satin silver, flat top, bright rim 0.4 mm wide",
    detail=[
        "Push in and it stays 2 mm lower and lights; push again and it comes back.",
        "The light is a narrow curved window along the rear edge: piece pfl_window.",
        "Every key is lit in the Thomann photos, none in the maker's and the shop's.",
    ],
    motion=dict(
        kind="press", axis="z", travel_mm=photo(2.0, "SHIGH+T04", "released height minus latched height", 0.3), latching=True
    ),
    refs=[
        ("MKTOP", "released, straight from above", [704, 954, 780, 1032]),
        ("W4KEY", "the same key from close on the WARM4, lit"),
        ("MKHERO", "released", [1528, 452, 1605, 511]),
        ("SHIGH", "released", [1077, 627, 1142, 676]),
        ("T04", "latched and lit", [343, 352, 411, 413]),
    ],
    build=["Cylinder with top_edge_r.", "Cut the curved window (see pfl_window).", "Place it at h or h_latched."],
    unknown=["metal or plated plastic"],
)
P.part(
    "pfl_window",
    "Light window of the PFL key",
    "lens",
    dict(
        w=photo(4.5, "MKTOP+STOP", "from tip to tip", 0.2),
        d=photo(1.16, "MKTOP+STOP", "width of the curved slot, six keys 1.06 to 1.29", 0.12),
        h=est(0.3, "only its face is seen", 0.2),
    ),
    dims=dict(
        r_inner=photo(3.0, "MKTOP+STOP", "inner edge, from the axis of the key", 0.1),
        r_outer=photo(4.16, "MKTOP+STOP", "outer edge, from the axis of the key", 0.1),
        half_angle_deg=photo(37.5, "MKTOP+STOP", "to each side of the rear direction, round ends included", 1.5),
    ),
    profile=dict(
        kind="outline",
        xy=[[a, round(b + 3.5, 3)] for a, b in band(3.02, 4.14, -37.2, 37.2)],
        base="floor of its slot; the point is 3.5 mm behind the axis of the key",
        c="photo",
        src="MKTOP+STOP",
        tol=0.12,
    ),
    look=dict(type="lens"),
    light=dict(colour="#ff9a12", where="whole window", off="almost black (#151518)"),
    material="clear plastic, tinted",
    colour="#151518",
    finish="level with the face of the key",
    refs=[("MKTOP", "off, straight from above", [704, 954, 780, 1032]), ("W4KEY", "lit"), ("W4PFL", "lit")],
    build=[
        "Curved slot: arc about the axis of the key from r_inner to r_outer, half_angle_deg to each side, round ends.",
        "Emission #ff9a12 when the key is latched.",
    ],
)
P.part(
    "input_toggle",
    "Input toggle",
    "switch",
    dict(
        dia=photo(4.65, "MKTOP+STOP", "flat end of the lever, six readings 4.58 to 4.82", 0.2),
        h=photo(
            4.65,
            "SCLOSE+T24",
            "middle of the end above the plate when it stands almost upright; the high edge of the tilted lever comes to the same",
            0.3,
        ),
    ),
    dims=dict(
        opening_w=photo(10.35, "SCLOSE", "slot with round ends, along x", 0.2),
        opening_d=photo(6.8, "SCLOSE", "same, along y", 0.2),
        opening_corner_r=photo(3.39, "SCLOSE", "full round ends", 0.1),
        taper_per_mm=photo(0.1, "SCLOSE", "the lever gets 0.1 mm thinner for each mm down: 4.2 at the plate", 0.05),
        tilt_line_deg=photo(26.0, "SCLOSE+T24", "position LINE, to the right; model laid over five levers", 3),
        tilt_other_deg=photo(-2.0, "T24+SALT", "position PH or MIC: almost upright", 4),
        end_x_line=photo(3.6, "SCLOSE+STOP", "middle of the end, right of the middle of the slot, at 3.65 above the plate", 0.4),
        end_x_other=photo(-1.9, "T24+MKTOP", "middle of the end, left of the middle of the slot, at 4.6 above the plate", 0.4),
        pivot_x=photo(-1.5, "SCLOSE+T24", "worked out from the two positions: from the middle of the slot", 0.6),
        pivot_below_plate=photo(6.9, "SCLOSE+T24", "worked out from the two positions: below the upper face of the plate", 1.0),
        length_from_pivot=photo(11.6, "SCLOSE+T24", "pivot to the flat end", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.74, 0], [2.09, 6.9], [2.31, 11.35], [2.2, 11.6]],
                at=[-1.5, 0, -6.9],
                axis=[round(math.sin(math.radians(26)), 4), 0, round(math.cos(math.radians(26)), 4)],
            )
        ],
        base="upper face of the plate, middle of the slot; drawn in the position LINE, 26 degrees to the right; for the other position turn it about the pivot at x -1.5, 6.9 below the plate",
        c="photo",
        src="SCLOSE+T24",
        tol=0.3,
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9ccd0"),
    material="steel, polished nickel or chrome",
    colour="#c9ccd0",
    finish="mirror; flat end with a sharp edge",
    detail=[
        "Two positions: right = LINE, left = PH (channels 1 and 2) or MIC (channel 3). The left one is nearly upright, the right one leans far over.",
        "The lever comes out of a deep dark slot; there is no nut or collar on the plate, and the switch body cannot be seen.",
        "The profile shows it in the position LINE. Turn it about the pivot to tilt_other_deg for the other position.",
    ],
    motion=dict(
        kind="toggle",
        axis="y",
        positions=2,
        tilt_deg=[-2, 26],
        sign="positive = the end moves to the right",
        pivot="pivot_x from the middle of the slot, pivot_below_plate under the upper face",
    ),
    mount="toggle switch on the circuit board (est)",
    refs=[
        ("SCLOSE", "channel 1, set to LINE, from close", [248, 747, 407, 900]),
        ("SCLOSE", "channel 2, set to LINE", [986, 295, 1119, 420]),
        ("MKHERO", "channel 2, set to PH", [1917, 191, 1994, 254]),
        ("SALT", "all three from above"),
        ("T24", "channel 1 upright, the others leaning"),
    ],
    build=[
        "Cone from 4.2 to 4.65 mm with a flat end.",
        "Slot 10.35 x 6.8 with full round ends in the plate, black inside.",
        "Turn it about the pivot.",
    ],
    unknown=["shape of the switch under the plate"],
)
P.part(
    "send_toggle",
    "PRE/POST toggle",
    "switch",
    dict(dia=photo(2.5, "T39+T14", "round lever", 0.3), h=photo(3.3, "T39+T64+T29", "top of the tip; its centre is at 3.0", 0.4)),
    dims=dict(
        opening_w=photo(3.4, "MKTOP+T39", "slot with round ends, along x", 0.2),
        opening_d=photo(7.95, "MKTOP+T39", "same, along y", 0.3),
        opening_corner_r=photo(1.69, "MKTOP", "full round ends", 0.1),
        tip_offset_y=photo(1.9, "T39+MKTOP+STOP", "tip toward the rear = PRE, toward the player = POST", 0.3),
        tilt_deg=est(12.5, "std:toggle_mini_6mm, throw to each side", 3),
        pivot_below_plate=est(5.6, "worked out from the offset of the tip and the usual 12.5 degrees", 2),
        tip_flat_dia=photo(1.2, "T39", "flat on the domed tip", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[1.25, 0], [1.25, 8.2], [1.0, 8.7], [0.6, 8.9]],
                at=[0, 0, -5.6],
                axis=[0, round(-math.sin(math.radians(12.5)), 4), round(math.cos(math.radians(12.5)), 4)],
            )
        ],
        base="upper face of the plate, middle of the slot; drawn in the position PRE, 12.5 degrees to the rear; for POST turn it about the pivot 5.6 below the plate (estimate)",
        c="photo",
        src="T39",
        tol=0.4,
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9ccd0"),
    material="steel, chrome",
    colour="#c9ccd0",
    finish="polished, domed tip",
    detail=[
        "Moves along y: rear = PRE, front = POST.",
        "The right edge of its slot shows a thin bright line: bare metal where the plate is cut.",
    ],
    motion=dict(
        kind="toggle",
        axis="x",
        positions=2,
        tilt_deg=[12.5, -12.5],
        sign="positive = the end moves to the rear",
        pivot="middle of the slot, pivot_below_plate under the upper face",
    ),
    standard="toggle_mini_6mm",
    refs=[
        ("T39", "channel 2", [286, 476, 358, 533]),
        ("T09", "channel 1", [268, 278, 312, 319]),
        ("MKHERO", "channel 2", [1544, 523, 1617, 581]),
    ],
    build=["Small lever with a domed tip, tilted.", "Slot 3.4 x 7.95 with full round ends in the plate."],
    unknown=["length below the plate"],
)
P.part(
    "power_led",
    "Power light: round clear lens",
    "led",
    dict(
        dia=photo(3.95, "MKTOP+STOP+SALT", "3.95, 3.7 and 3.8 on three pictures", 0.25),
        h=photo(1.0, "T24+T29+SHIGH", "dome above the plate", 0.4),
    ),
    dims=dict(
        opening_dia=photo(4.1, "MKTOP", "hole in the plate, filled by the lens", 0.3),
        core_dia=photo(2.8, "MKTOP", "grey middle inside a bright rim when it is off", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[1.97, -1.6], [1.97, 0], [1.93, 0.35], [1.6, 0.72], [0.9, 0.95], [0.0, 1.0]],
        base="face of the plate; below zero it fills its hole",
        c="photo",
        src="T24+T29",
        tol=0.4,
    ),
    look=dict(type="lamp", light="#8fef1a"),
    light=dict(
        colour="#8fef1a",
        where="whole lens, yellow-green in the middle (#d8ff30), greener at the rim",
        off="grey, see-through middle (#6a6a6c) with a light rim (#b0b0b2)",
    ),
    material="clear plastic lens (light guide) over a green LED on the board (est)",
    colour="#6a6a6c",
    finish="clear, polished",
    refs=[
        ("SALT", "lit, from above", [995, 395, 1043, 443]),
        ("T24", "lit", [202, 416, 233, 446]),
        ("T29", "lit", [199, 38, 228, 64]),
        ("MKTOP", "off", [978, 146, 1014, 187]),
    ],
    build=["Flat dome in a 4.1 mm hole.", "Glass-like material; emission #8fef1a when the unit is on."],
    unknown=["whether it is a light guide or a clear LED"],
)
GREEN, AMBER, RED = "#a8f01e", "#ffc400", "#ff3a20"
P.part(
    "meter_bar",
    "Light bar of a level meter",
    "led",
    dict(
        w=photo(1.45, "T14+MKTOP", "milky bar seen in the slot", 0.25),
        d=photo(66.3, "MKTOP", "length seen", 0.5),
        h=est(2.0, "only its upper face is seen; the real light bar is deeper", 1),
    ),
    dims=dict(
        opening_w=photo(2.1, "SCLOSE+MKTOP", "slot in the plate; drawn 2.3", 0.2),
        opening_d=photo(66.7, "MKTOP", "same, y 291.9 to 358.6", 0.4),
        opening_corner_r=photo(0.3, "T14", "small corner radius", 0.2),
        below_plate=photo(0.6, "T14+T29", "upper face of the bar below the plate", 0.25),
        segment_pitch=drw(5.47, "DRAW", "numbers beside the bar", 0.05),
        leds_below_window_top=0.05,
    ),
    look=dict(type="led_meter", style="light bar"),
    light=dict(colour=GREEN, where="12 segments without visible gaps", off="milky dark grey (#303338)"),
    material="milky plastic",
    colour="#303338",
    finish="matt",
    detail=[
        "Twelve segments, each 5.47 mm long, centred on its printed number; no gap is seen between them when they are off.",
        "Colours seen lit on this model: green from -30 up. On the same bar of the WARM4 the seven lower segments are green, the next three amber, and the two upper ones look red.",
    ],
    refs=[
        ("T14", "lit green, from close", [64, 199, 392, 384]),
        ("MKTOP", "unlit, straight from above", [870, 1530, 1129, 1952]),
        ("W4TOP", "WARM4: amber and red segments", [165, 125, 195, 215]),
        ("SPEC", "12 segments, -30 to +20 dBV"),
    ],
    build=[
        "Slot in the plate, bar 0.6 mm below the surface.",
        "Twelve emission zones, colours as listed in leds.colors (rear to front).",
    ],
    unknown=["colour of the five upper segments on the WARM2 itself"],
)

# ==================================================================================================== 6. SOCKETS AND MAINS PARTS
RCA_RZ = [[4.03, 0], [4.03, 5.9], [3.75, 6.2], [3.1, 6.2], [3.1, 0.8]]
for key, col, fin, where in (
    ("nickel", "#cfd2d6", "bright nickel", "all LINE, FX, BOOTH, HOUSE and REC sockets"),
    ("gold", "#d3a24c", "gold plated", "the four PHONO sockets"),
):
    P.part(
        f"rca_shell_{key}",
        f"RCA socket, {key} sleeve",
        "socket",
        dict(
            dia=photo(8.06, "MKENDS", "sleeve; 7.98 in the drawing, 8.3 on the Same Sky sheet", 0.2),
            protrude=photo(6.2, "T24+SREAR", "end of the sleeve in front of the rear panel; WARM4 drawing 5.8 to the wood", 0.4),
        ),
        dims=dict(
            sleeve_inner_dia=photo(6.2, "MKENDS", "where the coloured insulator begins", 0.2),
            sleeve_end_bevel=photo(0.3, "MKENDS", "bright edge", 0.15),
            hole_dia=photo(3.4, "MKENDS", "hole in the insulator for the plug pin", 0.2),
            pair_pitch=drw(14.0, "DRAW", "white above red; the same on the Same Sky sheet", 0.1),
        ),
        profile=dict(kind="revolve", rz=RCA_RZ, base="face of the rear panel", c="photo", src="MKENDS+T24", tol=0.3),
        look=dict(type="socket", style="rca_white"),
        material="brass, plated",
        colour=col,
        finish=fin,
        detail=[
            f"Used for {where}.",
            "Stands in the black collar of the block (piece rca_collar) and holds the coloured insulator.",
        ],
        standard="rca_jack_pcb_stacked_pair_rcj22",
        refs=[
            (
                "MKENDS",
                "BOOTH pair" if key == "nickel" else "PHONO pair of input 2",
                [675, 1160, 809, 1419] if key == "nickel" else [934, 1413, 1068, 1634],
            ),
            ("SREAR", "other unit"),
            ("T24", "from above"),
            ("S_RCA", "standard sizes"),
        ],
        build=["Revolve the outline: a sleeve, open to 0.8 mm above the panel.", "Put the insulator in."],
        unknown=["exact make"],
    )
P.part(
    "rca_collar",
    "Black collar round an RCA sleeve",
    "other",
    dict(
        dia=photo(10.1, "MKENDS", "in the 10.3 mm hole of the panel; 10.2 on the Same Sky sheet", 0.2),
        h=est(1.5, "collar of 1.4 on the sheet (std:rca_jack_pcb_stacked_pair_rcj22), its face 0.2 in front of the panel", 0.4),
    ),
    dims=dict(above_panel=photo(0.2, "MKENDS+T24", "almost level", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[5.05, 0], [5.05, 1.4], [4.95, 1.5]],
        base="1.3 mm behind the face of the rear panel",
        c="photo",
        src="MKENDS",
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
    refs=[("MKENDS", "round every socket", [675, 1160, 809, 1419]), ("SREAR", "other unit"), ("S_RCA", "standard sizes")],
    build=["Disc with a small bevel; the sleeve comes out of its middle."],
)
for key, col in (("white", "#f3f3f0"), ("red", "#e23a22")):
    P.part(
        f"rca_insulator_{key}",
        f"RCA insulator, {key}",
        "other",
        dict(dia=photo(6.1, "MKENDS", "coloured ring", 0.2), h=est(5.0, "fills the sleeve behind its end", 1)),
        profile=dict(
            kind="revolve",
            rz=[[3.05, 0], [3.05, 5.0], [1.7, 5.0], [1.7, 0.4]],
            base="floor of the sleeve, 0.9 in front of the panel",
            c="est",
            src=None,
            tol=0.5,
        ),
        dims=dict(
            hole_dia=photo(3.4, "MKENDS", "for the plug pin", 0.2),
            sunk=est(0.3, "a little behind the end of the sleeve, by eye", 0.3),
            contact_dia=est(3.2, "spring contact inside, not seen well", 0.3),
        ),
        look=dict(type="ring"),
        material="PBT plastic",
        colour=col,
        finish="satin",
        detail=["White is the upper socket (L), red the lower one (R)."],
        refs=[("MKENDS", "both colours", [675, 1160, 809, 1419]), ("SREAR", "other unit"), ("S_RCA", "standard part")],
        build=["Ring inside the sleeve, dark hole with a metal spring in it."],
    )
XLR = [[10.76, -12.7], [10.76, 1.1], [10.46, 1.4], [8.45, 1.4], [8.45, -12.6]]
P.part(
    "xlr_male",
    "XLR male socket",
    "socket",
    dict(
        dia=photo(21.5, "MKENDS+SREAR", "black collar, 21.5 on both units; 22.0 on the Neutrik drawing", 0.2),
        protrude=photo(1.4, "T24+S_XLR", "collar 2.7 mm high behind a 1.3 mm panel", 0.4),
    ),
    dims=dict(
        recess_dia=photo(23.0, "SREAR", "hole in the panel", 0.3),
        cavity_dia=photo(16.9, "MKENDS", "inside", 0.3),
        cavity_depth=est(14.0, "room for the 15 mm plug nose; not on the sheet", 3),
        latch_strip_w=photo(5.4, "MKENDS", "gold spring strip in the upper edge of the cavity, 36 degrees of the circle", 0.3),
        latch_strip_t=photo(0.6, "MKENDS", "from 8.3 to 8.95 from the axis", 0.2),
        key_groove_w=photo(2.7, "MKENDS", "pointed groove in the inner edge at the upper right, 47 degrees from the top", 0.4),
        key_groove_depth=photo(1.0, "MKENDS", "same", 0.3),
        screw_offset=photo(
            9.9,
            "MKENDS+S_XLR",
            "screws at the upper left and lower right, 19.8 x 19.8 mm apart; the CAD drawing shows 22.5 x 20.5, which is wrong",
            0.2,
        ),
        scallop_r=photo(4.0, "MKENDS", "two hollows in the collar, round the middle of each screw; they reach 0.75 into it", 0.2),
        pin_dia=photo(2.4, "S_XLR+SREAR", "three gold pins", 0.2),
        pin_circle_r=photo(4.05, "S_XLR+SREAR", "two pins above (left and right), one below", 0.2),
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
        + [dict(xy=band(8.35, 8.95, -17, 19), h=12.9, at=[0, 0, -12.0], colour="#f2dcae", metal=True)],
        base="face of the rear panel; below zero = the cavity, which reaches into the case (its depth is an estimate); x to the right seen from behind, y down",
        c="photo",
        src="MKENDS+S_XLR",
        tol=0.3,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="black plastic, gold plated pins",
    colour="#17181a",
    finish="satin black collar; the inside is black",
    detail=[
        "Two hollows in the collar make room for the two screw heads.",
        "A gold spring strip shows at the top of the cavity, a pointed key groove at its upper right.",
        "R is on the left seen from behind.",
        "It has play in its hole: on the maker's unit both sit 0.5 mm lower than drawn, on the shop's unit exactly as drawn.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=[
        ("MKENDS", "both from close", [812, 1181, 1219, 1411]),
        ("SREAR", "other unit"),
        ("W4REAR", "four of them on the WARM4"),
        ("S_XLR", "drawing"),
    ],
    build=["Revolve the collar.", "Cut the two scallops and the cavity.", "Add the pins and the latch strip."],
    unknown=["depth of the cavity"],
)
P.part(
    "xlr_pin",
    "Pin of the XLR socket",
    "other",
    dict(
        dia=photo(2.4, "S_XLR+SREAR", "gold pin", 0.2), h=est(12.0, "from the floor of the cavity to just behind the collar", 3)
    ),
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
    material="brass, gold plated",
    colour="#d9b060",
    finish="polished",
    refs=[("MKENDS", "three in each socket", [812, 1181, 1219, 1411]), ("S_XLR", "places of the pins")],
    build=["Cylinder with a round tip."],
)
P.part(
    "ground_screw",
    "Ground screw (GND)",
    "terminal",
    dict(
        dia=photo(12.15, "MKENDS+SREAR", "outer edge of the knurled head, corrected for its height", 0.25),
        protrude=photo(11.75, "W4DIM+MKENDS", "flat end in front of the rear panel; 12.0 in the WARM4 drawing", 0.4),
    ),
    dims=dict(
        head_thickness=drw(4.6, "W4DIM", "side view", 0.3),
        neck_dia=drw(8.1, "W4DIM", "side view", 0.3),
        face_dia=photo(9.4, "MKENDS+SREAR", "flat front face inside the bright bevel", 0.3),
        dimple_dia=photo(1.5, "MKENDS", "small turned point in the centre", 0.4),
        knurl_pitch=est(0.8, "fine straight knurl, about 48 teeth, by eye", 0.2),
    ),
    profile=dict(
        kind="solids",
        rz=[[4.05, 0], [4.05, 7.15], [5.7, 7.15], [6.07, 7.5], [6.07, 10.7], [4.7, 11.75]],
        solids=[
            dict(rz=[[4.05, 0], [4.05, 7.4]]),
            dict(
                xy=teeth(6.07, 48, 0.3),
                h=4.6,
                at=[0, 0, 7.15],
                within=dict(rz=[[5.72, 7.15], [6.12, 7.53], [6.12, 10.66], [4.7, 11.75]]),
            ),
            dict(rz=[[0.05, 11.3], [0.75, 11.8]], cut=True),
        ],
        base="face of the rear panel",
        c="photo",
        src="W4DIM+MKENDS",
        tol=0.4,
    ),
    look=dict(type="terminal", style="ground"),
    material="brass, nickel plated",
    colour="#c8cacd",
    finish="polished bevel, knurled rim, flat end that mirrors the dark surroundings",
    detail=["Thumb nut on a post; unscrew it to clamp the ground wires of the turntables."],
    standard="ground_terminal_knurled_din464_m4",
    refs=[
        ("MKENDS", "straight from behind", [1215, 1389, 1364, 1529]),
        ("T24", "from above", [268, 531, 312, 566]),
        ("W4DIM", "side view with sizes"),
        ("S_GND", "the same kind of screw"),
    ],
    build=["Revolve the outline.", "Knurl the rim."],
)
P.part(
    "jack_6_35",
    "6.35 mm socket: bright ring",
    "socket",
    dict(dia=photo(8.9, "MKENDS+SFRONT", "bright ring", 0.2), protrude=photo(1.3, "T94+SFRONT", "0.9 and 1.7 on two units", 0.5)),
    dims=dict(
        hole_dia=photo(6.48, "MKENDS", "front 6.46, rear 6.49", 0.1),
        recess_dia=photo(11.5, "SFRONT", "hole in the front panel; 10.3 on the rear", 0.4),
        bevel=photo(0.9, "MKENDS", "wide polished cone from the hole outward", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.24, 0.1], [4.45, 0.1], [4.45, 0.9], [4.1, 1.3], [3.24, 1.0], [3.24, 0.1]],
        base="face of the panel; a closed outline: a ring with an open middle",
        c="photo",
        src="MKENDS+T94",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="brass, nickel plated",
    colour="#d2d4d7",
    finish="polished",
    detail=[
        "Once on the front (headphones) and once on the rear (MICRO).",
        "No nut: the ring is part of the socket and stands in a plain hole.",
    ],
    refs=[
        ("MKENDS", "front, from close", [839, 624, 965, 740]),
        ("MKENDS", "rear, MICRO", [1215, 1516, 1357, 1633]),
        ("MKHERO", "from the side", [575, 1006, 716, 1157]),
        ("FUNC", "numbers 16 and 29"),
    ],
    build=["Revolve the ring with its cone.", "Its middle stays open: the bore of piece jack_body shows."],
    unknown=["make"],
)
P.part(
    "jack_body",
    "6.35 mm socket: black body with the bore",
    "other",
    dict(
        dia=photo(10.6, "MKENDS", "black collar round the bright ring", 0.3),
        h=est(12.2, "only its front end and the first millimetres of the bore are seen; the real body is longer", 3),
    ),
    dims=dict(
        bore_dia=photo(6.48, "MKENDS", "same as the hole of the ring", 0.1),
        above_panel=photo(0.1, "MKENDS+T94", "almost level with the panel", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[5.3, 0], [5.3, 12.2], [3.24, 12.2], [3.24, 0.1]],
        base="12.1 mm behind the face of the panel",
        c="est",
        src=None,
        tol=1.0,
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#101113",
    finish="satin; the bore is dark, a bright contact spring can just be seen in it",
    refs=[
        ("MKENDS", "front, from close", [839, 624, 965, 740]),
        ("MKENDS", "rear, MICRO", [1215, 1516, 1357, 1633]),
        ("SFRONT", "other unit"),
    ],
    build=["Revolve the tube.", "Dark bore."],
)
P.part(
    "jack_3_5",
    "3.5 mm socket",
    "socket",
    dict(
        dia=photo(6.9, "MKENDS", "black nose; 7.1 with its bevel", 0.2),
        protrude=photo(1.0, "T94+SFRONT", "between level and 1.5 mm", 0.6),
    ),
    dims=dict(
        hole_dia=photo(3.6, "MKENDS", "3.58 on the Same Sky sheet", 0.2),
        hole_bevel_dia=photo(4.4, "MKENDS", "lighter ring round the hole", 0.3),
        recess_dia=photo(7.7, "MKENDS", "hole in the panel", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.45, -12.1], [3.45, 0.8], [3.25, 1.0], [2.2, 1.0], [1.8, 0.6], [1.8, -12.0]],
        base="face of the front panel; below zero = the hole",
        c="photo",
        src="MKENDS",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic",
    colour="#242527",
    finish="satin",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("MKENDS", "from close", [960, 632, 1071, 732]),
        ("MKHERO", "from the side", [575, 1006, 716, 1157]),
        ("S_JACK", "the same class of socket"),
    ],
    build=["Revolve the nose.", "Metal contacts just seen in the hole."],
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
        w=photo(30.5, "SREAR+MKENDS+T80", "frame; the same on the Qualtek sheet", 0.4),
        hgt=photo(50.4, "SREAR+MKENDS+T80", "frame; 50.0 on the Qualtek sheet", 0.4),
        protrude=photo(3.0, "T24+S_IEC", "frame in front of the panel", 0.4),
    ),
    dims=dict(
        corner_r=photo(2.8, "MKENDS", "corners of the frame", 0.4),
        inlet_w=photo(25.2, "MKENDS+S_IEC", "mouth", 0.4),
        inlet_h=photo(17.1, "MKENDS+S_IEC", "mouth", 0.4),
        inlet_below_middle=photo(14.4, "MKENDS+SREAR", "middle of the mouth below the middle of the frame", 0.3),
        inlet_corner_cut=photo(5.1, "MKENDS+S_IEC", "45 degree cuts of the two lower corners", 0.4),
        inlet_upper_corner_r=photo(3.0, "MKENDS+S_IEC", "upper corners", 0.5),
        inlet_depth=est(
            17.0,
            "std:iec_c14_switch_fuse_snap_in; the tips of the blades, 5 and 2 mm behind the face, are where this puts them on T24",
            1,
        ),
        switch_bezel_w=photo(20.6, "MKENDS", "raised frame of the switch; the dark line round it is 21.1 wide", 0.3),
        switch_bezel_h=photo(14.6, "MKENDS", "same; the dark line round it is 15.1 high", 0.3),
        switch_above_middle=photo(14.8, "MKENDS+SREAR", "middle of the switch above the middle of the frame", 0.3),
        switch_opening_w=photo(16.2, "MKENDS", "opening for the rocker", 0.3),
        switch_opening_h=photo(11.2, "MKENDS", "same", 0.3),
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
        src="MKENDS+S_IEC",
        tol=0.4,
    ),
    look=dict(type="socket", style="iec"),
    material="black thermoplastic",
    colour="#1d1e20",
    finish="fine satin texture",
    detail=[
        "One block from top to bottom: rocker switch in its own raised frame, fuse drawer, inlet.",
        "Snapped into the panel; no screws.",
        "It has play in its cut-out: its middle is 29.1, 29.4 and 30.0 mm from the left end (seen from behind) and 35.2, 35.7 and 33.9 mm above the desk on three units.",
    ],
    standard="iec_c14_switch_fuse_snap_in",
    refs=[
        ("MKENDS", "straight from behind", [401, 1265, 665, 1673]),
        ("SREAR", "other unit"),
        ("T24", "from above", [61, 495, 138, 575]),
        ("S_IEC", "the same class of module"),
    ],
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
            15.9, "MKENDS+T24", "along x; its face is seen from x -7.9 to the ridge at 4.4, the end wall from there to 6.8", 0.3
        ),
        hgt=photo(10.9, "MKENDS", "upright", 0.2),
        h=photo(3.5, "T24", "ridge in front of the module, read on both edges of the lit unit from above", 0.4),
    ),
    dims=dict(
        face_r=photo(20.0, "T24", "hollow face: twelve points on its upper edge lie on one circle within 0.1", 3),
        ridge_x=photo(4.4, "MKENDS+T24", "right of the middle of the opening", 0.4),
        end_wall_foot_x=photo(6.8, "MKENDS+T24", "where the end wall goes into the opening; it stands square to the face", 0.3),
        turn_deg=photo(32.0, "T24+MKENDS", "between off and on, from both marks and the ridge in the two positions", 3),
        pivot_behind_face=photo(
            4.4, "T24+MKENDS", "axis of the turn, upright, behind the face of the module, in the middle of the opening", 1.0
        ),
        mark_o_dia=photo(3.45, "MKENDS", "white ring, outside", 0.15),
        mark_o_inner_dia=photo(2.1, "MKENDS", "white ring, inside", 0.15),
        mark_o_x=photo(-4.97, "MKENDS", "middle of the ring, left of the middle of the opening", 0.15),
        mark_bar_len=photo(2.9, "MKENDS+T24", "white bar, lies along x, measured along the slope", 0.2),
        mark_bar_w=photo(0.65, "MKENDS", "same", 0.15),
        mark_bar_x=photo(1.05, "MKENDS", "middle of the bar, right of the middle of the opening", 0.2),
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
        src="T24+MKENDS",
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
        note="turns about pivot_behind_face; on = the mirror image, the bar side flush and the O side out, as on the lit unit in T24",
    ),
    refs=[
        ("MKENDS", "off, straight from behind", [439, 1280, 634, 1427]),
        ("T24", "on, from above: the hollow face and the ridge", [66, 506, 122, 545]),
        ("SREAR", "other unit"),
        ("FUNC", "number 33"),
    ],
    build=[
        "Outline with a hollow face, pulled 10.9 mm along the height of the unit.",
        "White ring and bar on the face.",
        "O side flush = off, as in the maker's picture; turn it 32 degrees for on.",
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
        w=photo(24.7, "MKENDS", "along x", 0.3),
        hgt=photo(8.4, "MKENDS", "without the finger tab", 0.3),
        h=est(0.2, "almost level with the frame, only its relief stands out", 0.2),
    ),
    dims=dict(
        gap=photo(0.2, "MKENDS", "dark line round it", 0.1),
        tab_w=photo(4.0, "MKENDS", "finger tab at the lower edge, down to the mouth of the inlet", 0.3),
        tab_len=photo(1.9, "MKENDS", "same", 0.3),
        relief_h=est(0.2, "raised lines catch the light on their upper side", 0.15),
        relief_box_w=photo(3.85, "MKENDS", "two rounded outlines, 13.0 mm apart, 1.0 below the middle", 0.15),
        relief_box_h=photo(4.75, "MKENDS", "same", 0.15),
        lettering_h=photo(1.7, "MKENDS", "raised line of words, upside down, 21.8 mm long, 1.8 to 3.5 above the middle", 0.2),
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
        src="MKENDS",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="black plastic",
    colour="#1f2023",
    finish="satin, with raised lettering in the same black",
    printed="raised, upside down: USE ONLY WITH 250V FUSE; below it the outline of a fuse: two rounded boxes joined by two lines",
    detail=["Holds the T 0.5 A 5 x 20 mm fuse."],
    refs=[("MKENDS", "from close", [424, 1414, 650, 1524]), ("SREAR", "other unit"), ("S_IEC", "the same class of module")],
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
                "thickness of the blade; its narrowed tip reads 0.9 on the maker's rear picture",
                0.3,
            ),
            hgt=tp(4.0, "std:iec_c14_switch_fuse_snap_in", "width of the blade, it stands upright", 0.3),
            h=pub(long_, "std:iec_c14_switch_fuse_snap_in", "above the floor of the mouth", 0.5),
        ),
        dims=dict(
            spacing=pub(14.0, "S_IEC", "line to neutral"),
            earth_offset=photo(4.0, "MKENDS+S_IEC", "earth blade below the other two", 0.4),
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
        refs=[("MKENDS", "three blades in the dark mouth", [420, 1515, 640, 1650]), ("S_IEC", "sizes")],
        build=["Upright blade, tip narrowed by 0.5 mm over the last millimetre."],
    )

# ================================================================================================================== 7. LABELS
P.part(
    "rating_label",
    "Rating label on the rear",
    "label",
    dict(
        w=photo(31.6, "SREAR", "white sticker", 0.3),
        hgt=photo(14.0, "SREAR+T80", "same", 0.3),
        h=est(0.1, "paper or foil sticker", 0.05),
    ),
    dims=dict(corner_r=photo(1.2, "SREAR", "only the lower left corner is round (seen from behind)", 0.4)),
    profile=dict(
        kind="outline",
        xy=[[-15.8, -7.0], [15.8, -7.0], [15.8, 7.0], [-14.6, 7.0], [-15.2, 6.84], [-15.64, 6.4], [-15.8, 5.8]],
        h=0.1,
        base="face of the rear panel",
        c="photo",
        src="SREAR",
        tol=0.3,
    ),
    look=dict(type="label"),
    material="white foil",
    colour="#f4f5f5",
    finish="matt, black print",
    printed="WARM2 (centre, bold, 1.3 high); 100-240V~ 50-60Hz and 30W (1.5 high); bar code 21.8 x 4.6; Serial No. and the number of the unit (leave the digits out)",
    detail=[
        "Stuck by hand over the four printed corner marks; missing on the maker's pictures.",
        "Its place moves by 1 mm or more from unit to unit.",
    ],
    refs=[("SREAR", "from close"), ("T80", "other unit")],
    build=["Thin plate with its own texture."],
)
P.part(
    "ce_label",
    "CE label on the bottom",
    "label",
    dict(
        w=photo(31.7, "T74", "white sticker", 0.5), hgt=photo(14.0, "T74", "same", 0.5), h=est(0.1, "paper or foil sticker", 0.05)
    ),
    look=dict(type="label"),
    material="white foil",
    colour="#f4f5f5",
    finish="matt, black print",
    printed="line 1: the maker's company name, 25 x 1.5 mm, bold; line 2: its street and town, 25 x 1.4 mm; CE mark 7.6 x 5.2 mm at the lower left",
    detail=["Near the rear edge, under the mains module."],
    refs=[("T74", "the only picture of the bottom"), ("W4REAR", "the WARM4 carries the same kind of label on its rear")],
    build=["Thin plate with its own texture."],
)

# =================================================================================================================== 8. PLACES
XM = float(W) / 2
RX = lambda x_rear: round(185.0 - x_rear, 2)  # from the view from behind to the frame of the top
P.place(
    "outer_shell",
    "case.shell",
    photo(92.5, "MKENDS", "x 9.85 to 175.15", 0.5),
    186.0,
    0.0,
    note="z 0: the heights of its outline count from the desk",
)
P.place(
    "front_panel",
    "case.front",
    photo(92.17, "MKENDS", "x 11.25 to 173.1", 0.6),
    Y_FRONT - 1.3,
    photo(44.05, "MKENDS+SFRONT", "z 6.5 to 81.6", 0.4),
    face="front",
    note="z is its centre; the point lies on its inner face",
)
P.place(
    "rear_panel",
    "case.rear",
    photo(92.17, "MKENDS", "x 11.25 to 173.1", 0.6),
    Y_REAR + 1.3,
    photo(44.05, "MKENDS+SREAR", "z 6.5 to 81.6", 0.4),
    face="rear",
    note="z is its centre; the point lies on its inner face",
)
P.place(
    "top_cover",
    "case.top",
    photo(92.5, "MKENDS+STOP", "x 10.5 to 174.5", 0.5),
    photo(186.0, "STOP", "y 1.25 to 370.75", 0.5),
    H - 1.6,
)
P.place(
    "wooden_side",
    "case.wood_left",
    9.5,
    186.0,
    photo(44.65, "T94+MKENDS", "z 4.6 to 84.7", 0.4),
    face="left",
    note="z is its centre; the point lies on its inner face, x 9.5",
)
P.place(
    "wooden_side",
    "case.wood_right",
    175.5,
    186.0,
    photo(44.65, "T94+MKENDS", "z 4.6 to 84.7", 0.4),
    face="right",
    note="z is its centre; the point lies on its inner face, x 175.5",
)
for i, x in enumerate((32.5, 152.5)):
    for j, y in enumerate((38.0, 332.0)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            drw(x, "DRAW", "photo within 1.2 mm", 0.8),
            drw(y, "DRAW", "photo within 0.8 mm", 0.8),
            0.0,
            parent="case.shell",
        )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "screw_plate",
        f"screw_top_{i + 1}",
        drw(x, "DRAW", tol=0.3),
        drw(y, "DRAW", tol=0.3),
        H - 0.5 - 1.65,
        rot=[12, 40, 75, 20, 63, 8, 33, 0][i],
        face="top",
        parent="case.top",
        note="head 0.5 below the surface",
    )
for i, (x, y) in enumerate(SCREWS_BOTTOM):
    P.place(
        "screw_plate",
        f"screw_bottom_{i + 1}",
        photo(x, "T74", tol=0.6),
        photo(y, "T74", tol=0.6),
        FOOT + 0.3 + 1.65,
        rot=[30, 70, 15, 50][i],
        face="bottom",
        parent="case.shell",
        note="head about 0.3 below the surface of the bottom",
    )
P.place(
    "screw_plate",
    "screw_front",
    drw(64.45, "DRAW", "photos 64.6", 0.3),
    Y_FRONT - 0.3 - 1.65,
    drw(29.7, "DRAW", "photos 29.6", 0.3),
    rot=8,
    face="front",
    parent="case.front",
    note="between the left edge and the headphone sockets",
)
for i, (xr, z) in enumerate(
    (
        (64.4, 60.1),
        (137.0, 60.1),
        (153.4, 60.1),
        (167.4, 60.1),
        (64.5, 28.1),
        (84.9, 28.1),
        (98.9, 28.1),
        (119.9, 28.1),
        (153.4, 28.1),
        (167.4, 28.1),
    )
):
    P.place(
        "screw_rear",
        f"screw_rca_{i + 1}",
        drw(RX(xr), "DRAW", "photos within 0.6", 0.5),
        Y_REAR,
        drw(z, "DRAW", "photos within 0.7", 0.6),
        rot=[5, 50, 22, 80, 35, 12, 66, 28, 58, 41][i],
        face="rear",
        parent="case.rear",
    )
for n, xr in (("r", 80.6), ("l", 106.8)):
    for q, s in (("a", 1), ("b", -1)):
        P.place(
            "screw_rear",
            f"screw_xlr_{n}_{q}",
            photo(RX(xr - 9.9 * s), "MKENDS+S_XLR", "19.8 x 19.8 mm apart", 0.4),
            Y_REAR,
            photo(59.2 + 9.9 * s, "MKENDS+S_XLR", tol=0.4),
            rot=18 if s > 0 else 47,
            face="rear",
            parent="case.rear",
        )
for sx, face in ((9.5, "left"), (175.5, "right")):
    for i, y in enumerate((66.0, 306.0)):
        for j, z in enumerate((19.2, 60.2)):
            P.place(
                "screw_side",
                f"screw_{face}_{'rf'[i]}{'ut'[j]}",
                est(
                    sx + (2.9 if face == "right" else -2.9),
                    "seat of the head at the floor of the counterbore, 6.6 below the outer face",
                    1.0,
                ),
                photo(y, "SHERO+T81", tol=0.5),
                photo(z, "SHERO+T81", tol=0.4),
                rot=25 * (i * 2 + j),
                face=face,
                parent=f"case.wood_{face}",
            )

DOTS = list(range(-150, 151, 30))
LINEY = {}


def knob(t, id, x, y, section, name, label, lo, hi, face="top", src="DRAW", **kw):
    """a knob, its bare top face and its ring of eleven dots"""
    k = KNOB[t]
    P.put(
        f"knob_{t}",
        id,
        (drw(x, src, "printed ring; proved on three units", 0.2), drw(y, src, "printed ring; proved on three units", 0.2)),
        section,
        name,
        face=face,
        label=label,
        scale=dict(
            dots=11,
            r_mm=k["dots"],
            dot_mm=k["dot"],
            from_deg=-150,
            to_deg=150,
            step_deg=30,
            low=lo,
            high=hi,
            note="printed as printed_dots",
        ),
        ring_dia=round(2 * k["dots"], 2),
        **kw,
    )
    face_at = dict(top=(x, y, H + k["h"] - 0.05), front=(x, Y_FRONT + k["h"] - 0.05, y))[face]
    P.place(f"knob_{t}_face", id + ".face", *face_at, face=face, parent=id, note="turns with the knob")
    P.print(
        "printed_dots",
        [x - k["dots"], y - k["dots"], x + k["dots"], y + k["dots"]],
        src,
        face=face,
        centre=[x, y],
        r_mm=k["dots"],
        dot_mm=k["dot"] if face == "top" else 1.2,
        angles_deg=DOTS,
        color="#d9dadc",
        note="angles clockwise from the rear edge (top) or from straight up (front)",
    )


for n, x in ((1, 44.5), (2, 140.5)):
    c, s = f"ch{n}", f"ch{n}"
    nm = f"channel {n}"
    P.put(
        "input_toggle",
        f"{c}.input",
        (photo(x - 0.2, "SCLOSE+DRAW", tol=0.3), photo(42.7, "SCLOSE+DRAW", tol=0.3)),
        s,
        f"Input selector, {nm}",
        label=str(n),
        side_labels=["PH", "LINE"],
        position=1,
        tilt_deg=26.0,
        tilt_to="right (LINE)",
        manual_ref="2",
    )
    knob("s", f"{c}.trim", x, 64.0, s, f"TRIM, {nm}", "TRIM", "-15", "+15", manual_ref="3")
    knob("m", f"{c}.high", x, 94.0, s, f"HIGH, {nm}", "HIGH", "OFF", "+10", manual_ref="4")
    knob("m", f"{c}.mid", x, 126.0, s, f"MID, {nm}", "MID", "OFF", "+10", manual_ref="5")
    knob("m", f"{c}.bass", x, 158.0, s, f"BASS, {nm}", "BASS", "OFF", "+10", manual_ref="6")
    P.put(
        "pfl_key",
        f"{c}.pfl",
        (drw(x, "DRAW", tol=0.3), photo(183.75, "MKTOP+STOP", "six keys on two units 183.6 to 183.95; drawn 184.0", 0.25)),
        s,
        f"PFL, {nm}",
        side_label="PFL",
        manual_ref="7",
    )
    P.place(
        "pfl_window",
        f"{c}.pfl_window",
        drw(x, "DRAW", tol=0.3),
        photo(180.25, "MKTOP+STOP", tol=0.3),
        H + 3.0 - 0.28,
        parent=f"{c}.pfl",
        note="curved about the axis of the key; moves with it",
    )
    P.put(
        "send_toggle",
        f"{c}.send_mode",
        (photo(27.45 if n == 1 else 157.45, "MKTOP+T39", tol=0.3), photo(203.85, "MKTOP+T39", tol=0.3)),
        s,
        f"PRE/POST switch of the FX send, {nm}",
        label="PRE",
        sublabel="POST",
        position=0,
        tilt_deg=12.5,
        tilt_to="rear (PRE)",
        manual_ref="8",
    )
    knob("s", f"{c}.send", x, 204.0, s, f"FX SEND, {nm}", "SEND FX", "0", "10", manual_ref="9")
c = "ch3"
P.put(
    "input_toggle",
    "ch3.input",
    (photo(92.3, "SCLOSE+DRAW", tol=0.3), photo(72.7, "SCLOSE+DRAW", tol=0.3)),
    c,
    "Input selector, channel 3",
    label="3",
    side_labels=["MIC", "LINE"],
    position=1,
    tilt_deg=26.0,
    tilt_to="right (LINE)",
    manual_ref="2",
)
knob("s", "ch3.trim", 92.5, 94.0, c, "TRIM, channel 3", "TRIM", "-20", "+20", manual_ref="3")
knob("s", "ch3.high", 92.5, 126.0, c, "HIGH, channel 3", "HIGH", "-15", "+15", manual_ref="4")
knob("s", "ch3.bass", 92.5, 158.0, c, "BASS, channel 3", "BASS", "-15", "+15", manual_ref="6")
P.put(
    "pfl_key",
    "ch3.pfl",
    (drw(92.5, "DRAW", tol=0.3), photo(183.75, "MKTOP+STOP", "six keys on two units 183.6 to 183.95; drawn 184.0", 0.25)),
    c,
    "PFL, channel 3",
    side_label="PFL",
    manual_ref="7",
)
P.place(
    "pfl_window",
    "ch3.pfl_window",
    drw(92.5, "DRAW", tol=0.3),
    photo(180.25, "MKTOP+STOP", tol=0.3),
    H + 3.0 - 0.28,
    parent="ch3.pfl",
    note="curved about the axis of the key; moves with it",
)
knob("s", "ch3.volume", 92.5, 204.0, c, "Volume of channel 3", "CHANNEL 3", "0", "10", manual_ref="13")
knob("m", "master.house", 74.5, 47.5, "master", "HOUSE volume", "HOUSE", "0", "10", manual_ref="14")
knob("m", "master.booth", 110.5, 47.5, "master", "BOOTH volume", "BOOTH", "0", "10", manual_ref="15")
P.put(
    "power_led",
    "master.power_led",
    (drw(92.5, "DRAW", tol=0.3), photo(28.9, "MKTOP+T24", tol=0.3)),
    "master",
    "Power light",
    label="ON",
    manual_ref="1",
)
for n, x in (("bass", 33.5), ("mid", 92.5), ("high", 151.5)):
    knob("l", f"isolator.{n}", x, 262.0, "isolator", f"Isolator {n.upper()}", n.upper(), "-∞", "+12dB", manual_ref="12")
knob("l", "ch1.volume", 39.0, 324.0, "ch1", "Volume of channel 1", "CHANNEL 1", None, None, manual_ref="10")
knob("l", "ch2.volume", 146.0, 324.0, "ch2", "Volume of channel 2", "CHANNEL 2", None, None, manual_ref="10")
SEG = [RED] * 2 + [AMBER] * 3 + [GREEN] * 7
for n, x, name, lab in (
    ("pfl", 79.5, "PFL level", "PFL"),
    ("mix_l", 95.55, "MIX level, left", "L"),
    ("mix_r", 105.45, "MIX level, right", "R"),
):
    P.put(
        "meter_bar",
        f"meter.{n}",
        (drw(x, "DRAW", "photos within 0.35", 0.35), photo(325.25, "MKTOP", "slot y 291.9 to 358.6", 0.4)),
        "meters",
        name,
        label=lab,
        z_base=float(H) - 0.6 - 2.0,
        raise_mm=-0.6,
        orientation="vertical",
        manual_ref="11",
        leds=dict(
            columns=[x],
            count=12,
            w=1.45,
            d=5.47,
            pitch=5.47,
            y0=295.2,
            shape="rect",
            colors=SEG,
            off_color="#303338",
            values=["+20", "+14", "+8", "+4", "+2", "0", "-2", "-4", "-8", "-14", "-20", "-30"],
            note="first segment is the rear one (+20)",
        ),
    )

knob(
    "s",
    "front.volume",
    116.45,
    35.2,
    "front",
    "Headphone volume",
    "VOLUME",
    "0",
    "10",
    face="front",
    face_y=float(Y_FRONT),
    protrude=16.75,
    manual_ref="17",
)
knob(
    "s",
    "front.source",
    144.45,
    35.2,
    "front",
    "Headphone source, PFL to MIX",
    "SOURCE",
    "PFL",
    "MIX",
    face="front",
    face_y=float(Y_FRONT),
    protrude=16.75,
    manual_ref="18",
)
P.put(
    "jack_6_35",
    "front.phones_6_35",
    (drw(79.45, "DRAW", "photos within 0.3", 0.3), drw(32.2, "DRAW", "photos within 0.5", 0.4)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    face_y=float(Y_FRONT),
    manual_ref="16",
)
P.place(
    "jack_body",
    "front.phones_6_35.body",
    drw(79.45, "DRAW", tol=0.3),
    float(Y_FRONT) - 12.1,
    drw(32.2, "DRAW", tol=0.4),
    face="front",
    parent="front.phones_6_35",
)
P.put(
    "jack_3_5",
    "front.phones_3_5",
    (drw(94.4, "DRAW", "photos within 0.2", 0.3), drw(31.7, "DRAW", "photos within 0.4", 0.4)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    face_y=float(Y_FRONT),
    manual_ref="16",
)

YR = float(Y_REAR)
for id, xr, z, shell, name, lab, ref in (
    ("booth", 57.4, 67.14, "nickel", "BOOTH output", "BOOTH", "19"),
    ("house", 129.9, 67.14, "nickel", "HOUSE output, unbalanced", "HOUSE", "21"),
    ("fx_return", 146.4, 67.14, "nickel", "FX RETURN", "RETURN", "22"),
    ("fx_send", 160.4, 67.14, "nickel", "FX SEND", "SEND", "23"),
    ("rec", 57.4, 35.14, "nickel", "REC output", "REC", "24"),
    ("line2", 77.9, 35.14, "nickel", "LINE 2", "LINE", "25"),
    ("phono2", 91.9, 35.14, "gold", "PHONO 2", "PHONO", "26"),
    ("line3", 112.9, 35.14, "nickel", "LINE 3", "LINE", "27"),
    ("line1", 146.4, 35.14, "nickel", "LINE 1", "LINE", "30"),
    ("phono1", 160.4, 35.14, "gold", "PHONO 1", "PHONO", "31"),
):
    for ch, dz, col in (("l", 0.0, "white"), ("r", -14.0, "red")):
        at = (drw(RX(xr), "DRAW", "photos within 0.6", 0.5), drw(z + dz, "DRAW", "photos within 0.6", 0.5))
        P.put(
            f"rca_shell_{shell}",
            f"rear.{id}_{ch}",
            at,
            "rear",
            f"{name} {ch.upper()}",
            face="rear",
            face_y=YR,
            style=f"rca_{col}",
            group_label=lab,
            manual_ref=ref,
        )
        P.place("rca_collar", f"rear.{id}_{ch}.collar", at[0], YR + 1.3, at[1], face="rear", parent=f"rear.{id}_{ch}")
        P.place(
            f"rca_insulator_{col}",
            f"rear.{id}_{ch}.insulator",
            at[0],
            photo(YR - 6.2 + 0.3 + 5.0, "T24+MKENDS", tol=0.6),
            at[1],
            face="rear",
            parent=f"rear.{id}_{ch}",
        )
for ch, xr in (("r", 80.6), ("l", 106.8)):
    P.put(
        "xlr_male",
        f"rear.xlr_{ch}",
        (drw(RX(xr), "DRAW", "photos within 0.4", 0.4), drw(59.2, "DRAW", "photos within 0.4", 0.4)),
        "rear",
        f"HOUSE output, balanced, {ch.upper()}",
        face="rear",
        face_y=YR,
        label=ch.upper(),
        group_label="HOUSE",
        manual_ref="20",
    )
    for i, (dx, dz) in enumerate(((-4.03, 0.4), (4.03, 0.4), (0.0, -4.05))):
        P.place(
            "xlr_pin",
            f"rear.xlr_{ch}.pin{i + 1}",
            photo(RX(xr + dx), "MKENDS+S_XLR", tol=0.4),
            est(YR + 12.1, "tips just behind the rim of the collar", 3),
            photo(59.2 + dz, "MKENDS+S_XLR", tol=0.4),
            face="rear",
            parent=f"rear.xlr_{ch}",
        )
P.put(
    "ground_screw",
    "rear.ground",
    (drw(RX(129.9), "DRAW", "photos within 0.7", 0.5), drw(37.1, "DRAW", "photos within 0.4", 0.4)),
    "rear",
    "Ground screw for turntables",
    face="rear",
    face_y=YR,
    label="GND",
    manual_ref="28",
)
P.put(
    "jack_6_35",
    "rear.micro",
    (drw(RX(129.9), "DRAW", "photos within 0.3", 0.4), drw(21.1, "DRAW", "photos within 0.3", 0.4)),
    "rear",
    "Microphone input",
    face="rear",
    face_y=YR,
    label="MICRO",
    manual_ref="29",
)
P.place(
    "jack_body",
    "rear.micro.body",
    drw(RX(129.9), "DRAW", tol=0.4),
    YR + 12.1,
    drw(21.1, "DRAW", tol=0.4),
    face="rear",
    parent="rear.micro",
)
XM_R, ZM = 29.5, 35.1  # middle of the mains module: from the left end seen from behind, and above the desk
P.put(
    "mains_module",
    "rear.mains",
    (
        photo(
            RX(XM_R),
            "MKENDS+SREAR+T80",
            "29.1, 29.4 and 30.0 from the end on three units, frame fitted on the sockets and screws; drawn 30.7",
            0.6,
        ),
        photo(ZM, "MKENDS+SREAR+T80", "35.2, 35.7 and 33.9 on three units; drawn 35.7", 0.7),
    ),
    "rear",
    "Mains input with switch and fuse",
    face="rear",
    face_y=YR,
    label="MAINS INPUT",
    manual_ref="32",
)
P.place(
    "mains_rocker",
    "rear.mains.rocker",
    photo(RX(XM_R), "MKENDS", tol=0.6),
    YR - 3.0,
    photo(ZM + 14.8, "MKENDS", tol=0.7),
    face="rear",
    parent="rear.mains",
    note="off: the half with the O pressed in; place = middle of its opening",
)
P.place(
    "fuse_drawer",
    "rear.mains.fuse",
    photo(RX(XM_R), "MKENDS", tol=0.6),
    YR - 3.0,
    photo(ZM + 0.55, "MKENDS", tol=0.7),
    face="rear",
    parent="rear.mains",
)
for n, part, dx, dz in (
    ("line", "mains_blade", -7.0, -12.0),
    ("neutral", "mains_blade", 7.0, -12.0),
    ("earth", "mains_blade_earth", 0.0, -16.0),
):
    P.place(
        part,
        f"rear.mains.{n}",
        photo(RX(XM_R + dx), "MKENDS+S_IEC", tol=0.6),
        est(YR - 3.0 + 17.0, "floor of the 17 mm deep mouth", 1.5),
        photo(ZM + dz, "MKENDS+S_IEC", tol=0.8),
        face="rear",
        parent="rear.mains",
    )
P.place(
    "rating_label",
    "rear.rating_label",
    photo(RX(30.3), "SREAR", "stuck by hand", 1.0),
    Y_REAR,
    photo(73.3, "SREAR", "stuck by hand", 1.5),
    face="rear",
    parent="case.rear",
)
P.place(
    "ce_label",
    "bottom.ce_label",
    photo(RX(32.0), "T74", "stuck by hand", 1.0),
    photo(19.3, "T74", "stuck by hand", 1.0),
    FOOT,
    face="bottom",
    parent="case.shell",
    note="its long side lies along x; readable from below with the rear edge up",
)

# Every hole in the walls, the bottom, the wooden sides and the mains module, and the countersinks of the top plate.
# The openings of the top plate for knobs, keys, levers and meters stand in assembly.json.
HOLES = []


def hole(cut_from, face, what, depth=None, **at):
    HOLES.append(plain(dict(cut_from=cut_from, face=face, what=what, **at, depth_mm=depth)))


for id, x, z, dia in (
    ("front.phones_6_35", 79.45, 32.2, photo(11.5, "SFRONT", "dark ring round the socket", 0.4)),
    ("front.phones_3_5", 94.4, 31.7, photo(7.7, "MKENDS", "dark ring round the nose", 0.3)),
    ("front.volume", 116.45, 35.2, est(7.0, "plain hole for the 6 mm shaft, hidden under the skirt", 1.0)),
    ("front.source", 144.45, 35.2, est(7.0, "plain hole for the 6 mm shaft, hidden under the skirt", 1.0)),
    ("screw_front", 64.45, 29.7, photo(6.1, "MKENDS", "90 degree countersink at the surface, 3.2 mm through", 0.4)),
):
    hole("case.front", "front", id, x=x, y=float(Y_FRONT), z=z, dia=dia)
for it in [i for i in P.items if i["id"].startswith("rear.") and i["part"].startswith("rca_shell")] + [
    i for i in P.items if i["id"] == "rear.micro"
]:
    hole(
        "case.rear",
        "rear",
        it["id"],
        x=float(it["a"]),
        y=YR,
        z=float(it["b"]),
        dia=photo(10.3, "MKENDS+DRAW", "round the 10.1 mm collar", 0.3),
    )
for ch, xr in (("r", 80.6), ("l", 106.8)):
    hole(
        "case.rear", "rear", f"rear.xlr_{ch}", x=RX(xr), y=YR, z=59.2, dia=photo(23.0, "SREAR", "dark ring round the collar", 0.3)
    )
hole(
    "case.rear",
    "rear",
    "rear.ground",
    x=RX(129.9),
    y=YR,
    z=37.1,
    dia=est(4.5, "clear hole for an M4 post, hidden behind the nut", 1),
)
hole(
    "case.rear",
    "rear",
    "rear.mains",
    x=RX(XM_R),
    y=YR,
    z=ZM,
    w=pub(27.5, "S_IEC", "cut-out for this class of module", 0.2),
    hgt=pub(46.5, "S_IEC", "cut-out for this class of module", 0.2),
    corner_r=3.5,
)
hole(
    "rear.mains",
    "rear",
    "mouth of the inlet",
    depth=est(17.0, "std:iec_c14_switch_fuse_snap_in", 1),
    x=RX(XM_R),
    y=YR - 3.0,
    z=round(ZM - 14.4, 2),
    w=photo(25.2, "MKENDS+S_IEC", tol=0.4),
    hgt=photo(17.1, "MKENDS+S_IEC", tol=0.4),
    corner_r=3.0,
    lower_corner_cut=photo(5.1, "MKENDS+S_IEC", "45 degrees", 0.4),
)
hole(
    "rear.mains",
    "rear",
    "opening for the rocker",
    depth=est(8.0, "not seen", 3),
    x=RX(XM_R),
    y=YR - 3.0,
    z=round(ZM + 14.8, 2),
    w=photo(16.2, "MKENDS", tol=0.3),
    hgt=photo(11.2, "MKENDS", tol=0.3),
    corner_r=0.3,
)
for face, x in (("left", 0.0), ("right", 185.0)):
    for y in (66.0, 306.0):
        for z in (19.2, 60.2):
            hole(
                f"case.wood_{face}",
                face,
                "counterbore for a screw of the wooden side",
                depth=est(
                    6.6, "rim of the head 5.0 mm deep plus the height of that rim; a 4.5 mm hole goes on through the board", 1
                ),
                x=x,
                y=y,
                z=z,
                dia=photo(8.2, "SHERO+T81+W4SIDE", tol=0.3),
            )
for i, (x, y) in enumerate(SCREWS):
    hole(
        "case.top",
        "top",
        f"screw_top_{i + 1}",
        x=x,
        y=y,
        z=float(H),
        dia=photo(6.5, "SCLOSE", "90 degree countersink at the surface, 3.2 mm through", 0.3),
    )
for i, (x, y) in enumerate(SCREWS_BOTTOM):
    hole(
        "case.shell",
        "bottom",
        f"screw_bottom_{i + 1}",
        x=x,
        y=y,
        z=float(FOOT),
        dia=est(6.1, "as the one in the front panel: 90 degree countersink at the surface, 3.2 mm through", 0.5),
    )

# the same holes, cut into the shape of the two end panels: x right as seen from outside, y down, both from the middle of the panel
num = lambda v: float(v["v"] if isinstance(v, dict) else v)
for q in HOLES:
    if q["cut_from"] not in ("case.front", "case.rear"):
        continue
    side = 1 if q["cut_from"] == "case.front" else -1
    at = [round(side * (num(q["x"]) - 92.17), 2), round(44.05 - num(q["z"]), 2)]
    if "w" in q:
        cut = dict(box=[num(q["w"]), num(q["hgt"]), 6.0], r=q["corner_r"], at=at + [-2.0], cut=True)
    elif q["what"] == "screw_front":
        cut = sink(1.3 + 0.02, 6.1, 3.2, at=at)
    else:
        cut = dict(cyl=[num(q["dia"]), 6.0], at=at + [-2.0], cut=True)
    P.parts["front_panel" if side == 1 else "rear_panel"]["profile"]["solids"].append(cut)


# ================================================================================================================= 9. PRINTING
class Box:
    """the box round the letters of a printed word, in mm"""

    def __init__(s, r, src, tol):
        s.rect, s.src = [round(v, 2) for v in r], src
        s.h = photo(r[3] - r[1], src, "letter height", tol)


def word(text, r, src="STOP", face="top", **kw):
    kw.setdefault("color", "#d9dadc")
    P.text(text, Box(r, src, 0.2), face=face, **kw)


for t, *r in (
    # channel numbers, input words
    ("1", 43.2, 32.0, 45.2, 36.9),
    ("2", 139.1, 31.8, 142.4, 37.0),
    ("3", 90.9, 61.7, 94.3, 66.9),
    ("PH", 33.6, 42.0, 37.8, 44.3),
    ("LINE", 51.6, 41.9, 58.2, 44.4),
    ("PH", 129.6, 41.9, 133.8, 44.2),
    ("LINE", 147.7, 41.9, 154.2, 44.4),
    ("MIC", 79.8, 71.7, 85.5, 74.2),
    ("LINE", 99.6, 71.8, 106.3, 74.2),
    ("ON", 90.4, 32.3, 95.0, 34.8),
    # master
    ("0", 64.7, 58.0, 66.1, 60.0),
    ("10", 83.0, 58.0, 85.5, 59.9),
    ("HOUSE", 69.2, 61.5, 79.9, 64.0),
    ("0", 100.8, 58.0, 102.2, 60.0),
    ("10", 118.9, 58.1, 121.6, 60.0),
    ("BOOTH", 105.2, 61.6, 116.2, 64.1),
    # channel 1
    ("-15", 34.7, 71.8, 38.1, 73.6),
    ("+15", 50.9, 71.6, 54.8, 73.5),
    ("TRIM", 40.9, 74.6, 48.5, 77.0),
    ("OFF", 31.7, 104.5, 36.2, 106.5),
    ("+10", 52.9, 104.5, 56.9, 106.4),
    ("HIGH", 40.7, 107.2, 48.3, 109.6),
    ("OFF", 31.7, 136.5, 36.3, 138.5),
    ("+10", 52.9, 136.5, 56.9, 138.4),
    ("MID", 41.7, 139.1, 47.5, 141.5),
    ("OFF", 31.7, 168.5, 36.3, 170.5),
    ("+10", 53.0, 168.5, 57.0, 170.4),
    ("BASS", 40.4, 171.1, 48.7, 173.6),
    ("PFL", 52.0, 182.6, 57.5, 185.0),
    ("PRE", 25.0, 196.5, 30.2, 198.7),
    ("POST", 23.9, 209.5, 31.2, 211.7),
    ("0", 37.0, 211.8, 38.5, 213.7),
    ("10", 51.0, 211.6, 53.5, 213.5),
    ("SEND FX", 38.1, 216.1, 51.2, 218.6),
    # channel 2
    ("-15", 130.7, 71.8, 134.2, 73.6),
    ("+15", 147.0, 71.6, 150.9, 73.5),
    ("TRIM", 137.0, 74.6, 144.6, 76.9),
    ("OFF", 127.8, 104.4, 132.2, 106.4),
    ("+10", 148.9, 104.6, 153.0, 106.5),
    ("HIGH", 136.7, 107.1, 144.4, 109.5),
    ("OFF", 127.8, 136.4, 132.4, 138.4),
    ("+10", 149.0, 136.6, 153.0, 138.5),
    ("MID", 137.8, 139.1, 143.6, 141.5),
    ("OFF", 127.8, 168.4, 132.4, 170.4),
    ("+10", 149.0, 168.5, 153.0, 170.5),
    ("BASS", 136.5, 171.0, 144.8, 173.6),
    ("PFL", 148.0, 182.6, 153.5, 185.1),
    ("PRE", 155.0, 196.5, 160.4, 198.7),
    ("POST", 153.9, 209.5, 161.3, 211.8),
    ("0", 133.0, 211.7, 134.6, 213.6),
    ("10", 146.9, 211.6, 149.5, 213.5),
    ("SEND FX", 134.1, 216.1, 147.3, 218.5),
    # channel 3
    ("-20", 82.8, 101.5, 86.4, 103.6),
    ("+20", 98.9, 101.5, 102.9, 103.5),
    ("TRIM", 89.0, 105.5, 96.5, 107.8),
    ("-15", 83.0, 133.7, 86.4, 135.5),
    ("+15", 99.0, 133.6, 102.9, 135.5),
    ("HIGH", 88.8, 137.5, 96.5, 140.0),
    ("-15", 83.0, 165.7, 86.4, 167.5),
    ("+15", 99.0, 165.6, 102.9, 167.6),
    ("BASS", 88.5, 169.5, 96.8, 172.0),
    ("PFL", 100.0, 182.5, 105.6, 185.0),
    ("0", 85.1, 211.7, 86.5, 213.6),
    ("10", 98.9, 211.5, 101.6, 213.5),
    ("CHANNEL 3", 83.8, 216.0, 101.5, 218.5),
    # isolator
    ("ISOLATOR", 83.2, 229.3, 102.2, 232.3),
    ("0dB", 31.0, 238.1, 35.9, 240.4),
    ("0dB", 90.0, 238.0, 95.2, 240.3),
    ("0dB", 149.0, 238.1, 154.2, 240.4),
    ("300Hz", 59.1, 238.6, 66.9, 240.8),
    ("4000Hz", 117.2, 238.6, 126.7, 240.7),
    ("-∞", 17.1, 277.0, 22.3, 279.0),
    ("-∞", 76.1, 276.9, 81.3, 278.9),
    ("-∞", 135.1, 277.0, 140.3, 278.9),
    ("+12dB", 45.0, 277.0, 52.1, 278.9),
    ("+12dB", 104.0, 276.9, 111.2, 278.9),
    ("+12dB", 162.9, 277.1, 170.1, 279.1),
    ("BASS", 29.0, 280.1, 38.2, 282.9),
    ("MID", 89.5, 280.2, 95.9, 282.8),
    ("HIGH", 147.3, 280.3, 155.8, 283.0),
    # meters and channel volumes
    ("PFL", 76.5, 287.6, 82.6, 290.3),
    ("L", 92.9, 287.9, 94.5, 290.3),
    ("MIX", 97.4, 287.7, 103.4, 290.2),
    ("R", 106.4, 287.9, 108.5, 290.2),
    ("CHANNEL 1", 28.7, 298.3, 49.6, 301.3),
    ("CHANNEL 2", 135.3, 298.3, 156.8, 301.4),
):
    word(t, r)
for t, yc, a, b in (
    ("+20", 295.2, 72.9, 76.7),
    ("+14", 300.7, 72.9, 76.5),
    ("+8", 306.15, 73.6, 76.0),
    ("+4", 311.65, 73.6, 75.9),
    ("+2", 317.15, 73.5, 76.0),
    ("0", 322.7, 73.9, 75.4),
    ("-2", 328.15, 73.5, 75.75),
    ("-4", 333.65, 73.5, 75.6),
    ("-8", 339.05, 73.5, 75.75),
    ("-14", 344.5, 72.85, 76.25),
    ("-20", 349.85, 72.75, 76.3),
    ("-30", 355.4, 72.75, 76.3),
    ("dB", 360.85, 73.2, 76.2),
):
    for dx in (0.0, 16.05, 35.78):
        word(t, [a + dx, yc - 0.93, b + dx, yc + 0.93])
LINE = dict(color="#d9dadc", line_mm=0.6)
for y, a, b in ((224.85, 14.2, 171.0), (285.3, 14.1, 170.8)):
    P.print("printed_line", [a, y - 0.3, b, y + 0.3], "STOP", **LINE)
for x, a, b in ((68.5, 69.8, 217.9), (116.5, 69.8, 217.9), (67.5, 288.1, 361.8), (117.45, 288.1, 361.8)):
    P.print("printed_line", [x - 0.3, a, x + 0.3, b], "STOP", **LINE)
# the four curves of the isolator: flat, round the bend, then a straight slope down to the scale
CURVE = [
    [51.5, 239.36],
    [52.5, 239.49],
    [53.5, 239.68],
    [54.5, 240.0],
    [55.5, 240.46],
    [56.5, 241.08],
    [57.16, 241.5],
    [57.95, 242.25],
    [58.66, 243.0],
    [59.14, 243.75],
    [59.64, 244.5],
    [59.98, 245.25],
    [60.3, 246.0],
    [60.53, 246.75],
    [60.72, 247.5],
]
for name, start, end, shift, mirror in (
    ("low pass of BASS", [36.7, 239.37], [66.25, 279.0], 0.0, False),
    ("high pass of MID", [89.05, 239.3], [60.1, 279.0], 126.25, True),
    ("low pass of MID", [95.9, 239.27], [125.15, 279.0], 59.05, False),
    ("high pass of HIGH", [147.8, 239.35], [119.15, 279.0], 185.3, True),
):
    pts = [start] + [[round(shift - x if mirror else shift + x, 2), y] for x, y in CURVE] + [end]
    P.print(
        "printed_lines", [min(p[0] for p in pts), 239.0, max(p[0] for p in pts), 279.0], "STOP", points=pts, title=name, **LINE
    )
for x, y in SCREWS:
    P.print(
        "recess",
        [x - 3.25, y - 3.25, x + 3.25, y + 3.25],
        "SCLOSE",
        corner_r=3.25,
        depth_mm=0.5,
        note="countersunk screw hole, 6.5 mm wide at the surface",
    )
P.brand([25.0, 7.3, 82.4, 19.1], "MKTOP", "WARM word with two round icons and a small line of words under it")
P.brand([91.0, 7.0, 161.4, 18.2], "MKTOP", "maker logo with two icons")
P.brand([23.4, 355.3, 36.0, 367.7], "MKTOP", "hand-written signature")

# front
for t, *r in (
    ("VOLUME", 109.78, 48.05, 123.03, 50.5),
    ("SOURCE", 138.23, 48.0, 151.23, 50.45),
    ("0", 109.0, 25.1, 110.4, 27.1),
    ("10", 123.2, 25.1, 126.0, 27.1),
    ("PFL", 133.7, 25.1, 138.7, 27.15),
    ("MIX", 151.1, 25.1, 155.9, 27.15),
):
    word(t, r, "MKENDS", "front")
P.print(
    "printed_line",
    [86.75, 32.1, 89.0, 32.55],
    "MKENDS",
    face="front",
    color="#d9dadc",
    line_mm=0.45,
    title="dash between the two sockets",
)
IC = dict(face="front", color="#d9dadc", title="headphone pictogram")
P.print(
    "printed_arc",
    [84.5, 41.4, 90.75, 45.3],
    "MKENDS",
    centre=[87.63, 42.2],
    r_outer=3.12,
    arcs=[dict(a0=-104, a1=104, w0=0.5, w1=0.5)],
    **IC,
)
for r in ([84.62, 38.75, 85.9, 41.05], [85.6, 38.0, 86.9, 41.8], [89.4, 38.75, 90.7, 41.05], [88.45, 38.0, 89.75, 41.8]):
    P.print("printed_fill", r, "MKENDS", corner_r=0.55, **IC)
P.brand([22.2, 62.5, 78.0, 71.7], "MKENDS", "maker logo with two icons", face="front")
P.brand([130.6, 65.2, 162.1, 71.7], "MKENDS", "model name WARM2, letters 6.3 mm high", face="front")

# rear: measured from the view from behind, turned into the frame of the top; every word has the same place on three units within 0.05 mm
rr = lambda a, z0, b, z1: [RX(b), z0, RX(a), z1]
for t, *r in (
    ("MAINS INPUT", 19.41, 61.98, 40.61, 64.48),
    ("BOOTH", 53.12, 73.81, 62.07, 75.86),
    ("L", 48.6, 66.12, 49.85, 67.92),
    ("R", 48.39, 52.17, 49.94, 54.07),
    ("R", 80.21, 72.56, 81.76, 74.51),
    ("HOUSE", 85.22, 73.3, 94.12, 75.3),
    ("OUTPUTS", 96.01, 76.28, 111.56, 78.83),
    ("L", 106.17, 72.62, 107.42, 74.52),
    ("HOUSE", 125.51, 73.72, 134.41, 75.72),
    ("FX", 152.16, 76.28, 156.01, 78.68),
    ("RETURN", 140.88, 73.71, 151.28, 75.71),
    ("SEND", 157.17, 73.6, 164.17, 75.7),
    ("L", 167.48, 66.04, 168.78, 67.89),
    ("R", 167.62, 52.05, 169.17, 53.95),
    ("INPUT 2", 78.58, 41.72, 91.08, 44.22),
    ("INPUT 3", 113.84, 41.73, 126.29, 44.28),
    ("INPUT 1", 147.32, 41.74, 159.22, 44.24),
    ("REC", 54.71, 12.07, 59.86, 14.07),
    ("LINE", 75.08, 12.12, 80.63, 14.07),
    ("PHONO", 87.21, 12.02, 96.56, 14.07),
    ("LINE", 110.09, 12.1, 115.59, 14.05),
    ("MICRO", 125.7, 12.07, 134.3, 14.12),
    ("LINE", 143.57, 12.12, 149.07, 14.02),
    ("PHONO", 155.67, 12.12, 165.02, 14.12),
    ("L", 167.66, 34.07, 168.86, 36.02),
    ("R", 167.79, 19.96, 169.34, 21.86),
    ("GND", 126.89, 28.98, 132.59, 30.98),
):
    word(t, rr(*r), "MKENDS+SREAR+T80", "rear")
P.text(
    "FUSE: T 0.5A 5x20",
    Box(rr(47.03, 24.14, 49.08, 46.54), "MKENDS+DRAW", 0.2),
    face="rear",
    color="#d9dadc",
    rotate=90,
    letter_mm=2.05,
    note="reads upward, turned 90 degrees",
)
for x, a, b in ((67.35, 12.06, 44.42), (102.41, 12.05, 44.41), (137.39, 12.06, 44.4), (139.95, 47.76, 76.4)):
    P.print("printed_line", rr(x - 0.3, a, x + 0.3, b), "MKENDS+DRAW", face="rear", **LINE)
for x, sx in ((14.66, 1), (45.54, -1)):
    for z, sz in ((65.63, 1), (78.9, -1)):
        pts = [[RX(x + 1.1 * sx), z], [RX(x), z], [RX(x), z + 1.1 * sz]]
        P.print(
            "printed_lines",
            [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
            "MKENDS+DRAW",
            face="rear",
            points=pts,
            color="#d9dadc",
            line_mm=0.4,
            title="corner mark for the rating label",
        )
INK = dict(color="#141414", on="rating_label")
for t, *r in (
    ("100-240V~ 50-60Hz", 15.5, 74.7, 36.4, 76.2),
    ("30W", 39.9, 74.75, 44.4, 76.2),
    ("Serial No.", 15.7, 67.1, 21.0, 68.4),
):
    word(t, rr(*r), "SREAR", "rear", **INK)
P.brand(rr(25.5, 77.2, 33.2, 78.5), "SREAR", "model name on the rating label, bold", face="rear")
P.print("printed_pattern", rr(19.3, 69.1, 41.1, 73.7), "SREAR", face="rear", title="bar code, black on white", color="#141414")
for f in ("left", "right"):
    P.brand([90.0, 30.0, 281.0, 60.0], "T81+MKHERO", "maker logo with two icons, engraved and dark brown", face=f)

# ==================================================================================================================== 10. PROOF
P.flat_file(
    "MKTOP",
    "work/flat.json",
    note="Knobs are read from their printed ring of eleven dots, keys and light from their round edge, toggles and meters from the edges of their opening.",
)
for src, name in (
    ("SHERO", "Shop photo from the front left"),
    ("SHIGH", "Shop photo from the front, high"),
    ("T29", "Thomann photo from the front, high"),
    ("T24", "Thomann photo from the rear"),
    ("T39", "Thomann close photo of the right channel"),
):
    lit = " In this photo the PFL keys are latched, 2 mm lower than drawn." if src[0] == "T" else ""
    P.camera_file(
        src,
        f"work/cam-{src}.json",
        name,
        "Fitted on printed dots of the plate. Test: other dots and the middles of the knob tops, which proves the heights (0.1 mm on the dots, 0.3 mm on the knob tops)."
        + lit,
    )

P.gaps = [
    "Size: the manual prints 400 x 185 x 100 mm 'without wooden sides', but the later drawing gives 185.00 mm over the wood and 372.00 mm for the wood; 399.1 is the depth from the ground screw to the front knobs and 100 the height to the knob tops. The case without wood is about 165.3 mm wide (drawn 166.05).",
    "The wooden sides are smaller than drawn on every real unit: 78.3 to 80.9 mm high (80.1 in the middle) instead of 81.0 and about 371 mm long instead of 372. The packet uses 80.1 for the height and the published 372 for the length.",
    "Inside: no inside or teardown photo and no service manual was found. Only the outlines of the two circuit boards are printed in the manual (page 19). Shaft holes, sheet flanges and light bar depth are estimates.",
    "Left side: no straight picture; it is seen at an angle in two photos and carries the same board as the right side.",
    "Meter colours: on this model only green segments were seen lit. Amber and red are taken from the same 12-segment bar on the sister WARM4; the manual only speaks of a red zone.",
    "Units differ: the end panels sit up to 0.9 mm sideways and 1.1 mm up or down against the case, the front sockets and shafts up to 0.9 mm lower than their print, the slots of the meters 0.35 mm, the print 0.3 mm. The packet gives the drawn places. The knobs are pushed on by hand: on the shop's unit HOUSE, FX SEND 1 and isolator BASS stand 0.7 to 0.9 mm higher and CHANNEL 2 0.5 mm lower than the rest; the packet gives the middle height of two units.",
    "Drawing errors found: the XLR screws are 19.8 x 19.8 mm apart (drawn 22.5 x 20.5), the rear screw heads are 4.6 mm wide (drawn 5.2), the foot is 4.9 mm high (drawn 4.4 to the wood).",
    "PFL keys: 3.0 mm high when released and 1.0 mm when latched; seen in both states on different units.",
    "Maker's pictures show an early unit: darker wood, no black notch in the knob tops, no rating label. Shop units of 2022 and later have all three.",
    "Year: first manual 22 December 2021 and launch news December 2021; a list that says 2018 looks wrong.",
    "The maker's three-quarter picture (MKHERO) is not a true view: it is squeezed by about 5 % in height and also bent, up to 17 px (4 mm) at its lower left corner. No camera model fits all of it, so it is used for shapes and finish only, not as a camera. A squeezed camera fitted to its rear two thirds is in maker_picture; the knob tops come out at 16.5, 16.8 and 16.35 mm with it, within 0.3 mm of the shop units.",
    "Not placed: mains cable and four black RCA covers that come in the box; the pictures are in images.json.",
    "Five pictures of blog.thedjhookup.com and one of galaxus.com are kept as links only: their addresses answer with a web page or 404.",
]
P.brief = dict(
    summary="Small analogue rotary mixer: a flat black brushed plate with 21 fluted aluminium knobs in three sizes, three silver PFL keys and three thin light bars, between two light beech boards.",
    start_from="No measured twin. Nearest: any rotary mixer with skirted aluminium knobs; the sister model WARM4 uses the same knobs, keys, toggles, light bars, sockets and wooden sides (340 mm wide).",
    new_shapes=[
        "Skirted aluminium knob in three sizes: glossy skirt, smooth neck, V-fluted cap, spun top with a black notch, white triangle on the skirt.",
        "Silver latching key with a crescent light window.",
        "Light bar: twelve segments without gaps in a 2.1 mm slot, 0.6 mm below the plate.",
        "Beech board with counterbored screws and an engraved zone.",
        "Steel tray with coarse painted end panels that stand inside it with a thin dark gap.",
    ],
)
P.play = [
    "Input toggle: LINE to the right, PH or MIC to the left.",
    "PFL: press to latch, the key sits 2 mm lower and its window lights orange.",
    "PRE/POST: the send leaves before or after the channel volume.",
    "Isolator: three large knobs cut or boost low, middle and high of the whole mix.",
    "Meters: PFL on the left, MIX left and right beside it.",
    "Front: VOLUME for the headphones, SOURCE blends PFL and MIX.",
]
P.extra = dict(
    cut_outs=HOLES,
    maker_picture=dict(
        source="MKHERO",
        frame_px=[2500, 1500],
        what="squeezed by about 5 % in height, cropped and slightly bent, so a plain camera does not fit it",
        valid="this matrix fits y below 230 and the right side within 1 px (0.2 mm); it drifts to 5 px at channel 1 and to 17 px (4 mm) at the front left corner",
        matrix=[
            [2214.65, -3321.58, -496.777, 1463810.0],
            [879.223, 1118.03, -3376.81, 306288.0],
            [-0.619583, -0.693663, -0.367354, 962.224],
        ],
        matrix_use="[u*w, v*w, w] = matrix x [x, y, z, 1]: x and y as in assembly.json, z from the desk, u and v in pixels from the upper left corner",
        camera_mm=[496.4, 703.9, 453.0],
        height_stretch=0.9477,
        fit_px=dict(top_dots=0.52, front_dots=0.74),
        knob_tops_mm=dict(knob_s=16.54, knob_m=16.76, knob_l=16.35),
    ),
    accessories=[
        dict(what="mains cable, black", src="T69"),
        dict(what="four black plastic covers for unused RCA phono inputs", src="T69"),
        dict(what="clear dust cover (sold apart)", src="images.json"),
    ],
    variants=[
        dict(what="wood: light beech (shops) or reddish brown (maker's pictures)"),
        dict(what="black notch in the knob tops: on shop units, not in the maker's pictures"),
    ],
    inside=dict(
        note="two circuit boards behind the front and rear panel, outlines and jumpers on page 19 of the manual", src="BOARDS"
    ),
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
