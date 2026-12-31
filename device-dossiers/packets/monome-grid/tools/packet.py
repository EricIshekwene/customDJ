"""monome grid "one" packet (16 x 8 keys, the 2023 edition, sold on monome.org in December 2026).

Run:  MEASURE_KIT=<kit folder> python3 -I tools/packet.py [out folder]      (needs the private raw folder; see sources.json)

How it was measured. The maker publishes 10.2 x 5.4 x 0.5 in and nothing else, so everything was read from photographs:
  - five sharp photos of one used unit of the 2021 edition (top, both halves, left end, bottom), lens and camera solved from the
    512 opening edges, scale from the key pitch of 0.6 in = 15.24 mm (17 pitches = 10.2 in, 9 pitches = 5.4 in);
  - the maker's own pictures: 2023 edition on a desk (MAKER), 2021 edition on a white table (LAUNCH), the sister unit zero on a
    white stand (ZERO), the circuit board of the 2021 redesign (BOARD).
The case of 2021 is the case of today: the maker calls the boards "mechanically compatible" (III), and the 2023 picture gives the
same outline, openings and wall.
x runs right from the left end, y from the rear edge toward the player, z up from the desk. The USB-C socket is in the left end,
near the rear edge; key 1,1 is at the rear left."""

import hashlib, json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "monome-grid"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
SHOP = "used unit of the 2021 edition"
P.source(
    "ONE",
    "page/monome_index.html",
    title="Maker's shop page: one, sixteen by eight keys, 10.2 x 5.4 x 0.5 in, 1.6 lbs, warm white light, USB-C",
    kind="page",
)
P.source("EDITIONS", "page/monome_editions.html", title="Maker's list of all grid editions since 2006", kind="page")
P.source("GRIDDOC", "page/monome_grid.html", title="Maker's grid page", kind="page")
P.source(
    "III",
    "page/monome_iii.html",
    title="Maker's iii page: opening the case, golden pushbutton, spacers, start patterns, which editions fit",
    kind="page",
)
P.source(
    "CARE",
    "page/monome_care.html",
    title="Maker's care page: silicone keypads, conductive rubber, star shaped copper pattern",
    kind="page",
)
P.source(
    "CDM", "page/cdm_index.html", title="CDM, June 2021: the maker describes the redesigned keypad, case and light", kind="page"
)
P.source(
    "DISQUIET",
    "page/disquiet_gallery-grid-refinement.html",
    title="Disquiet, February 2021: the maker's board photo and words about the redesign",
    kind="page",
)
P.source(
    "TWENTY",
    "page/monome_twenty.html",
    title="Maker's look back at twenty years, with pictures of moulds, cases and the zero of 2023",
    kind="page",
)
P.source(
    "MG",
    "page/modulargrid_20640.html",
    title="Catalogue page of the 2015 edition: 10.2 x 5.4 x 0.6 in, two-tone aluminium",
    kind="page",
)
P.source("GSDOC", "page/monome_gs.html", title="Maker's page: taking a grayscale 64 apart", kind="page")
P.source("WALNUT12", "page/monome_2012.html", title="Maker's page: taking a 2012 walnut 256 apart", kind="page")
P.source("SERIES", "page/monome_series.html", title="Maker's page: taking a series 256 (walnut, 2007 to 2010) apart", kind="page")
P.source("DOC40H", "page/monome_40h.html", title="Maker's page: taking a 40h apart", kind="page")
P.source("KITDOC", "page/monome_gridkit.html", title="Maker's page: building the grid kit of 2014", kind="page")
S_ = "photo/shopify_"
P.source("TOP", S_ + "cd9ead3fe302a93bf3c56eb2d572ffb2.jpg", title=f"Photo from above, whole top, {SHOP}", tag="photo", tol=0.1)
P.source("TOPL", S_ + "IMG_6579.jpg", title=f"Photo from above, left half, sharp, {SHOP}", tag="photo", tol=0.05)
P.source("TOPR", S_ + "IMG_6580.jpg", title=f"Photo from above, right half, sharp, {SHOP}", tag="photo", tol=0.05)
P.source("END", S_ + "IMG_6581.jpg", title=f"Photo of the left end with the USB-C slot, sharp, {SHOP}", tag="photo", tol=0.15)
P.source("BOTTOM", S_ + "IMG_6582.jpg", title=f"Photo of the whole bottom, {SHOP}", tag="photo", tol=0.15)
P.source(
    "MAKER",
    "photo/monome_both.jpg",
    title="Maker picture of June 2023, 2,400 px: one (in front) and zero on a desk, rear wall and right end",
    tag="photo",
    tol=0.3,
)
P.source(
    "LAUNCH",
    "photo/nnnnnnnn_210517.jpg",
    title="Maker picture of May 2021, 3,120 px: 2021 edition on a white table, front wall and left end",
    tag="photo",
    tol=0.2,
)
P.source(
    "ZERO",
    "photo/monome_2306-zero.jpg",
    title="Maker picture of June 2023: sister unit zero lit on a white stand, low angle",
    tag="photo",
    tol=0.3,
)
P.source(
    "BOARD",
    "photo/nnnnnnnn_210127.jpg",
    title="Maker picture of January 2021, 3,120 px: circuit board of the redesigned grid, close up",
    tag="photo",
    tol=0.15,
)
P.source(
    "PRESS",
    "photo/cdm_grid-atrium-scaled.jpg",
    title="Maker picture of 2021, 2,560 px: whole top at an angle, neutral white light",
)
P.source("NOW_TOP", "photo/reverb_khjzn6gjj1jku1eoymi2.jpg", title="Photo of a 2023 one, lit, whole top")
P.source("NOW_GLOW", "photo/reverb_qghl9yrahrqvrtvltc1r.jpg", title="Photo of a 2023 one, lit, left part of the top")
P.source(
    "NOW_END", "photo/reverb_qtu0gthl5cqmdtyw6j7o.jpg", title="Photo of a 2023 one from the left end with a USB-C plug in it"
)
P.source("NOW_RIGHT", "photo/reverb_a9ef2ixpmrlcbzihp5bi.jpg", title="Photo of a 2023 one from the right end")
P.source("NOW_OFF", "photo/reverb_qapoikqp4eyivqyv7msh.jpg", title="Photo of a 2023 one, not lit, left part of the top")
P.source("MINT22", "photo/reverb_tkebyatxt9ajllzjesz1.jpg", title="Photo of a mint 2022 unit, not lit, whole top, 1,600 px")
P.source("KIT_ALL", "photo/monome_gridkit-grid-kit01.jpg", title="Maker picture: all pieces of the 2014 kit")
P.source("KIT_PADS", "photo/monome_gridkit-grid-kit08.jpg", title="Maker picture: keypads of the 2014 kit from below")
P.source("KIT_BACK", "photo/monome_gridkit-grid-kit12.jpg", title="Maker picture: acrylic back, screws and feet of the 2014 kit")
P.source("CAT15", "photo/modulargrid_20640.fw.jpg", title="Catalogue picture straight from above, 2015 edition")
P.source(
    "KEYPAD12",
    "photo/monome_tech-hardware-disassembly-2012dis12.jpg",
    title="Maker picture: keypad lifted off the board, 2012 edition",
)


def straightened(key, of, file, what):
    """a copy of a phone photo with the lens distortion taken out: the camera fits this copy, not the file on the web"""
    P.source(
        key,
        next(q["private_file"] for k, q in P.src.items() if k == of),
        title=what + " (own copy, lens distortion taken out)",
        tag="photo",
        note="the link shows the photo as it is on the web; the solved camera belongs to the copy without lens distortion, which is kept in the private raw folder",
    )
    path = f"{RAW}/{file}"
    if os.path.exists(path):
        P.src[key].update(private_file=file, sha256=hashlib.sha256(open(path, "rb").read()).hexdigest())


straightened("TOP_S", "TOP", "work/straight-top.jpg", "Whole top")
straightened("TOPL_S", "TOPL", "work/straight-top-left-half.jpg", "Left half of the top")
straightened("TOPR_S", "TOPR", "work/straight-top-right-half.jpg", "Right half of the top")
straightened("END_S", "END", "work/straight-left-end.jpg", "Left end")
straightened("BOTTOM_S", "BOTTOM", "work/straight-bottom.jpg", "Bottom")
straightened("FLAT", "TOPL", "work/flat-top.jpg", "Whole top laid flat from the photos of its left and right half, 10 px per mm")

# ---- where a place of the device lies in the untouched photos (for the crops) ----------------------------------------------------
CAMS = json.load(open(f"{RAW}/work/photo-cameras.json"))["cams"]


def px(key, x, y, z):
    c = CAMS[key]
    v = [x - 129.54, y - 68.58, 1.4 - z] if key == "BOTTOM" else [x - 129.54, 68.58 - y, z - 12.3]
    q = [sum(a * b for a, b in zip(r, v)) + t for r, t in zip(c["R"], c["t"])]
    u, w = q[0] / q[2], q[1] / q[2]
    r2 = u * u + w * w
    d = 1 + c["k"][0] * r2 + c["k"][1] * r2 * r2
    return c["f"] * u * d + c["c"][0], c["f"] * w * d + c["c"][1]


def crop(key, x0, y0, x1, y1, z0=12.3, z1=14.2, pad=12):
    q = [px(key, x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    w, h = CAMS[key]["frame"]
    return [
        max(0, min(a for a, _ in q) - pad),
        max(0, min(b for _, b in q) - pad),
        min(w, max(a for a, _ in q) + pad),
        min(h, max(b for _, b in q) + pad),
    ]


# ---- the numbers ----------------------------------------------------------------------------------------------------------------
W = pub(259.08, "ONE", "10.2 in; 17 key pitches; the photos give 259.28 (2021) and 258.5 (2023)", 0.3)
D = pub(137.16, "ONE", "5.4 in; 9 key pitches; the photos give 137.21 (2021) and 137.14 (2023)", 0.3)
hw, hd = float(W) / 2, float(D) / 2
T3 = "TOP+TOPL+TOPR"
PITCH = photo(15.24, T3, "key centre to key centre, both ways: 0.6 in; 17 and 9 of them give the published width and depth", 0.02)
H = photo(
    12.3,
    "ZERO+LAUNCH+MAKER",
    "desk to the top face: edge of the dark band under the zero on its white stand 12.28 to 12.34 under three light assumptions; the launch picture gives 12.0 to 12.5, the desk picture 12.3 +- 0.8",
    0.3,
)
CASE_H = photo(10.9, "END+ZERO", "top face to the flat lower rim: 11.0 on the end photo, 10.86 on the zero picture", 0.25)
FOOT = photo(1.4, "ZERO+END", "desk to the rim: 12.3 less the 10.9 high case; the feet fill it", 0.35)
WALL = photo(9.1, "END+LAUNCH+MAKER", "upright part of the walls: 9.15, 8.9 and 9.1", 0.2)
RUN = photo(1.96, "BOTTOM", "sloping band round the rim, seen from below", 0.1)
RISE = photo(1.8, "END+BOTTOM", "case height less the upright wall: the band leans about 45 degrees", 0.3)
RIM_W = photo(1.15, "BOTTOM", "flat bright rim round the bottom plate", 0.1)
POCKET_W, POCKET_D = photo(252.86, "BOTTOM", "inner edge of the rim", 0.15), photo(
    130.94, "BOTTOM", "inner edge of the rim", 0.15
)
CORNER = photo(5.0, "TOP+BOTTOM", "four upright corners, circle fitted", 0.1)
OPEN = photo(10.24, "TOPL+TOPR+LAUNCH", "opening edge to opening edge, 128 openings", 0.08)
OPEN_R = photo(1.05, "TOPL+TOPR", "corner of the openings", 0.1)
KEY = photo(9.54, "TOPL+TOPR+END", "wall to wall of the key", 0.1)
KEY_R = photo(0.95, "TOPL+TOPR", "corner of the key seen from above", 0.1)
KEY_H = photo(
    1.9,
    "END+LAUNCH+MAKER",
    "key top above the plate: 2.05 on the end photo and 1.85 on the launch picture (2021), 1.77 on the maker picture of 2023",
    0.2,
)
KEY_EDGE = photo(0.4, "END+LAUNCH", "round upper edge of the key", 0.15)
SHEET = est(1.6, "the underside of the top is hidden; the gaps are dark from about this depth on", 0.6)
PLATE_W, PLATE_D = photo(252.3, "BOTTOM", "pocket less a gap of 0.3 on both sides", 0.3), photo(
    130.3, "BOTTOM", "pocket less a gap of 0.3 on both sides", 0.3
)
PLATE_H = est(2.8, "only its lower face can be seen; a plate that carries six screws and lies level with the rim", 1.5)
SLOT_Y, SLOT_Z = photo(22.64, "END", "middle of the slot from the rear edge", 0.2), photo(
    5.86, "END+ZERO", "middle of the slot 6.44 below the top face", 0.35
)
SLOT_W, SLOT_H, SLOT_R = (
    photo(9.2, "END", "slot, along the wall", 0.2),
    photo(3.4, "END", "slot, height", 0.2),
    photo(1.2, "END", "corner of the slot", 0.3),
)
FOOT_DIA = photo(17.6, "BOTTOM", "outer edge of the four feet", 0.2)
FX = [photo(v, "BOTTOM", "middle of the foot", 0.2) for v in (13.9, 245.18)]
FY = [photo(v, "BOTTOM", "middle of the foot", 0.2) for v in (13.9, 123.26)]
HEAD, HOLE = photo(3.75, "BOTTOM", "screw head, six of them", 0.1), photo(4.75, "BOTTOM", "dark ring round the head", 0.1)
SX = [
    photo(v, "BOTTOM", f"middle of the screw: {t}; seen within 0.25", 0.25)
    for v, t in (
        (22.86, "between key columns 1 and 2"),
        (129.54, "middle of the unit"),
        (236.22, "between key columns 15 and 16"),
    )
]
SY = [
    photo(v, "BOTTOM", f"middle of the screw: {t}; seen within 0.25", 0.25)
    for v, t in ((22.86, "between key rows 1 and 2"), (114.30, "between key rows 7 and 8"))
]
PLATE, WALLC, KEYC, BLACK, RUBBER = "#c8cbca", "#c4c6c4", "#bcbebc", "#1b1b19", "#21211d"
WARM = "#ffe9bd"


def ring(w, d, r, cx=0.0, cy=0.0, n=8):
    """a rounded rectangle as a list of points, x right, y toward the player"""
    out = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([round(cx + sx * (w / 2 - r) + r * math.cos(a), 3), round(cy + sy * (d / 2 - r) + r * math.sin(a), 3)])
    return out


def disc(dia, cx, cy, n=24):
    return [
        [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
        for i in range(n)
    ]


KX = [hw + (i - 7.5) * float(PITCH) for i in range(16)]  # 15.24, 30.48 ... 243.84
KY = [hd + (j - 3.5) * float(PITCH) for j in range(8)]  # 15.24 ... 121.92

# ---- body -----------------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="monome",
    model='grid "one" (128 keys, edition of 2023)',
    maker="monome",
    category="pad controller",
    also_called=["one", "grid 128", "monome 128", "one twenty eight"],
    edition="sold now (maker's shop page, updated 18 December 2026): one, introduced in 2023, warm white light, board marking monome/grid-one/230412",
    decks=0,
    mixer_channels=0,
    year_released=pub(2023, "EDITIONS", '"2023 grids: introduced zero (16x16) and one (8x16)"'),
    status="current",
    colours=["natural aluminium"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=CORNER,
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(12.7, "ONE", "0.5 in: that is the case with the keys, without the feet (measured 12.8)", 1.3),
        weight_kg=pub(0.73, "ONE", "1.6 lbs", 0.03),
    ),
    measured=dict(
        key_tops_above_desk_mm=photo(14.2, "ZERO+END+LAUNCH", "12.3 + 1.9", 0.35),
        rim_above_desk_mm=FOOT,
        wall_ends_above_desk_mm=photo(3.2, "END+ZERO", "lower end of the upright wall", 0.35),
        case_height_mm=CASE_H,
        key_pitch_mm=PITCH,
    ),
    feet=dict(count=4, dia_mm=17.6, diameter_mm=17.6, centres_mm=[[float(x), float(y)] for x in FX for y in FY]),
    engine=dict(
        body_color=WALLC,
        face_color=PLATE,
        top_color=PLATE,
        legend_color=PLATE,
        top_roughness=0.38,
        top_metalness=0.9,
        body_roughness=0.42,
        body_metalness=0.9,
        edge_round_mm=0.25,
    ),
    note="One milled piece: no seam between the top face and the four walls. Front, rear and right wall are plain; nothing is printed or engraved anywhere on the unit.",
)
P.materials = [
    dict(
        part="case: top face and walls",
        material="aluminium, milled from one piece",
        finish="natural silver, fine brush lines along the width on the top face, satin walls, edges broken 0.25 mm",
        color=PLATE,
        src="PRESS",
        c="photo",
    ),
    dict(
        part="keys",
        material="silicone, milky and translucent (CARE: silicone keypads)",
        finish="fine matt, soft; looks blue-grey beside the bright plate when not lit",
        color=KEYC,
        src="LAUNCH",
        c="photo",
    ),
    dict(
        part="bottom plate",
        material="acrylic (est: the kit of 2014 has an acrylic back)",
        finish="black, satin",
        color=BLACK,
        src="BOTTOM",
        c="photo",
    ),
    dict(part="feet", material="rubber, stuck on (est)", finish="black, matt", color=RUBBER, src="BOTTOM", c="photo"),
    dict(
        part="screws",
        material="steel, blackened (est)",
        finish="black, cross recess, thin grey edge",
        color="#0a0a09",
        src="BOTTOM",
        c="photo",
    ),
    dict(
        part="USB-C socket",
        material="steel shell, black plastic tongue",
        finish="bright metal",
        color="#b9bbbd",
        src="END",
        c="photo",
    ),
]
P.specs = dict(
    keys=pub(128, "ONE", "sixteen by eight"),
    brightness_steps=pub(16, "EDITIONS", "16-step variable brightness", 0),
    light="warm white, one LED under every key, lit apart from the key press (ONE: decoupled warm white light)",
    connection="USB-C, power over USB (EDITIONS: bus powered)",
    processor="RP2040 (EDITIONS)",
    weight_kg=pub(0.73, "ONE", "1.6 lbs", 0.03),
    price="700 US dollars (ONE, December 2026)",
)
P.io = [dict(panel="left", what="USB type C", count=1)]
P.check("width: photos of the 2021 edition, key pitch as the ruler", 259.28, 259.08, "ONE", 0.5)
P.check("depth: photos of the 2021 edition, key pitch as the ruler", 137.21, 137.16, "ONE", 0.5)
P.check("width: maker picture of the 2023 edition", 258.5, 259.08, "ONE", 0.5)
P.check("depth: maker picture of the 2023 edition", 137.14, 137.16, "ONE", 0.5)
P.check("height without the feet: case 10.9 + keys 1.9 against 0.5 in", 12.8, 12.7, "ONE", 3)

# ---- pieces ---------------------------------------------------------------------------------------------------------------------
h_, run, rise = float(CASE_H), float(RUN), float(RISE)
HOLES = [ring(float(OPEN), float(OPEN), float(OPEN_R), x - hw, y - hd, 4) for y in KY for x in KX]
P.part(
    "case",
    "Case: top face and four walls",
    "chassis",
    dict(w=W, d=D, h=CASE_H),
    dims=dict(
        corner_r=CORNER,
        wall_h=WALL,
        lower_bevel_run=RUN,
        lower_bevel_rise=RISE,
        rim_w=RIM_W,
        rim_corner_inner_r=photo(2.75, "BOTTOM", "inner corner of the rim", 0.3),
        bottom_opening_w=POCKET_W,
        bottom_opening_d=POCKET_D,
        wall_thickness=photo(3.11, "BOTTOM", "outline less the pocket, halved: 1.96 + 1.15", 0.15),
        top_sheet_thickness=SHEET,
        top_edge_r=photo(0.28, "END+LAUNCH", "bright broken edge between top face and walls", 0.08),
        key_opening_w=OPEN,
        key_opening_d=OPEN,
        key_opening_corner_r=OPEN_R,
        key_opening_edge_r=photo(0.25, "TOPL+TOPR", "bright line round every opening", 0.1),
        key_pitch=PITCH,
        web_between_openings=photo(5.0, T3, "pitch less opening", 0.1),
        outer_key_centre_from_edge=photo(15.24, T3, "first key centre to the outer edge on all four sides, one pitch", 0.1),
        usb_slot_w=SLOT_W,
        usb_slot_h=SLOT_H,
        usb_slot_corner_r=SLOT_R,
        usb_slot_y=SLOT_Y,
        usb_slot_below_top_face=photo(6.44, "END", "middle of the slot below the top face", 0.15),
        brush_line_length=photo(1.7, "TOPL+TOPR", "streaks along the width: brightness is still half alike after 0.8", 0.5),
        brush_line_width=photo(0.15, "TOPL+TOPR", "across the lines brightness changes after 0.09", 0.05),
    ),
    profile=dict(
        kind="solids",
        what="hollow case: walls with the sloping band at the foot, open below, slot for the USB-C socket in the left end, top sheet with 128 openings; the last solid is the top sheet, in reality it is one piece with the walls",
        base="flat lower rim, 1.4 mm above the desk",
        c="photo",
        src="END+BOTTOM+TOPL+TOPR",
        tol=0.25,
        solids=[
            dict(
                inset=[[run, 0], [0, rise], [0, h_ - 1.38], [0.02, h_ - 1.34], [0.02, h_ - 0.4]],
                w=float(W),
                d=float(D),
                r=float(CORNER),
            ),
            dict(inset=[[0, -0.01], [0, h_ + 1]], w=float(POCKET_W), d=float(POCKET_D), r=2.75, cut=True),
            dict(
                inset=[[0, 0], [0, 6]],
                w=float(SLOT_W),
                d=float(SLOT_H),
                r=float(SLOT_R),
                at=[-125.0, round(float(SLOT_Y) - hd, 2), 4.46],
                axis=[-1, 0, 0],
                cut=True,
            ),
            dict(
                xy=ring(float(W), float(D), float(CORNER)),
                holes=HOLES,
                h=float(SHEET),
                at=[0, 0, round(h_ - float(SHEET), 2)],
                round=0.25,
            ),
        ],
    ),
    look=dict(type="chassis"),
    material="aluminium, milled from one piece (no seam in any photo; CDM: the enclosure was optimised for less material and machine time)",
    colour=PLATE,
    finish="natural silver aluminium; fine brush lines along the width on the top face, satin walls",
    detail=[
        "Top face: 128 square openings in 8 rows of 16, all the same, no other hole, no screw, no printing.",
        "Brush lines run along the width: short overlapping streaks, each about 1.7 mm long and 0.15 mm wide, light and dark by 6 to 7 % round the mean; the whole face shifts in brightness with the angle of view.",
        "Upright walls for 9.1 mm, then a flat sloping band (1.96 in, 1.8 down, about 45 degrees), then a flat rim 1.15 wide that surrounds the bottom plate. The band lies in the shade, so the case seems to float.",
        "The walls are a little warmer and darker than the top face in most light; the edge between them is a thin bright line.",
        "Left end: one rounded slot for the USB-C socket, 22.64 from the rear edge, no word or sign beside it. The other three walls are plain.",
    ],
    refs=[
        ("PRESS", "whole top, brush lines, colour of the metal"),
        ("LAUNCH", "front wall and left end, sharp", crop("LAUNCH", 0, 0, 259.08, 137.16, 1.4, 14.2)),
        ("MAKER", "edition of 2023: rear wall and right end", crop("MAKER", 0, 0, 259.08, 137.16, 1.4, 14.2)),
        ("TOPL", "openings and brush lines close up", crop("TOPL", 30, 30, 75, 62)),
        ("END", "left end: wall, sloping band, slot", crop("END", 0, 0, 6, 137.16, 1.4, 14.2)),
        ("BOTTOM", "rim, sloping band and pocket from below", crop("BOTTOM", 0, 0, 259.08, 137.16, 1.4, 1.4)),
        ("ZERO", "sister unit: wall, sloping band in the shade, gap to the ground"),
        ("CDM", "maker about the new case"),
    ],
    build=[
        "Rounded box 259.08 x 137.16 x 10.9 with 5 mm corners; draw the foot of the wall in by 1.96 over the lowest 1.8 mm.",
        "Hollow it from below with a pocket 252.86 x 130.94 (corners 2.75), leave a 1.6 mm top.",
        "Cut 128 openings 10.24 x 10.24 with 1.05 mm corners, pitch 15.24, first centre 15.24 from the left and rear edge.",
        "Break every upper edge, also of the openings, by 0.25 mm. Leave the slot edges sharp.",
        "Cut the USB slot 9.2 x 3.4 (corners 1.2) through the left end.",
        "Material: metal, base colour #c8cbca, roughness about 0.38, stretched along the width (anisotropic), with a fine streak texture as given in dims.",
    ],
    unknown=[
        "thickness of the top sheet (1.6 is an estimate)",
        "ribs or posts inside",
        "whether the metal is clear anodised or bare",
    ],
)
ks = float(KEY)
P.part(
    "key",
    "Key",
    "pad",
    dict(w=KEY, d=KEY, h=KEY_H, corner_r=KEY_R),
    dims=dict(
        opening_w=OPEN,
        opening_d=OPEN,
        opening_corner_r=OPEN_R,
        gap_to_plate=photo(0.35, "TOPL+TOPR+LAUNCH", "dark gap on every side", 0.08),
        top_edge_r=KEY_EDGE,
        pitch=PITCH,
        depth_below_top_face=est(
            2.2, "goes on into the hidden sheet of the keypad; only the part above the plate can be seen", 1.0
        ),
    ),
    profile=dict(
        kind="solids",
        what="rounded square key, upright sides, round upper edge, flat top; starts 2.2 mm below the top face, inside the opening",
        base="top face of the case",
        c="photo",
        src="END+LAUNCH+TOPL",
        tol=0.2,
        solids=[
            dict(
                inset=[[0, -2.2], [0, 1.5], [0.03, 1.65], [0.12, 1.78], [0.25, 1.87], [0.4, 1.9]],
                w=ks,
                d=ks,
                r=float(KEY_R),
                colour=KEYC,
            )
        ],
    ),
    look=dict(type="performance_pad", style="pad_rgb", cap_color=KEYC, photo_color=KEYC, light=WARM, hole=dict(w=10.24, d=10.24)),
    material="silicone, milky, translucent; part of a keypad sheet",
    colour=KEYC,
    finish="fine matt, soft; no letter or sign on any key",
    light=dict(
        colour=WARM,
        off=KEYC,
        where="the whole key glows from one small LED under its middle: brightest in the middle, softer toward the edges, a thin glow in the gap; the neighbours catch a little on the near side",
        steps=16,
        measured="photos of a 2023 one in the dark: full light #fefef8 in the middle, #fff3a0 to #fbfbb5 further out, #e7d690 at the edge; half light #f8c87f to #fdd183; lowest steps #d7c9af to #cbc1ad",
    ),
    motion=dict(kind="press", axis="z", note="travel not found; the maker calls the press snappy and easy (EDITIONS)"),
    mount="all keys stand on silicone sheets that lie between the top face and the circuit board",
    detail=[
        "All 128 keys are the same: square, flat top, upright sides, round upper edge of about 0.4 mm, corners 0.95 mm seen from above.",
        "Not lit they look blue-grey (#838987 to #8a9394) beside the bright plate and nearly white on their own; light from the side goes about 1 mm into the material, so the edges look brighter than the middle.",
        "The gap to the metal is even, 0.35 mm, and black.",
        "Black conductive rubber sits under each key (CARE); it can not be seen from outside.",
    ],
    refs=[
        ("LAUNCH", "three rows of keys at an angle: height, round upper edge, gap", crop("LAUNCH", 70, 70, 130, 130)),
        ("END", "keys from the left end, nearly level", crop("END", 0, 40, 60, 100)),
        ("TOPL", "corners and gap from above", crop("TOPL", 30, 30, 75, 62)),
        ("MAKER", "edition of 2023: lit and dark keys", crop("MAKER", 100, 10, 200, 60)),
        ("NOW_GLOW", "edition of 2023: glow in several steps"),
        ("NOW_OFF", "edition of 2023: colour when off"),
        ("CARE", "material of the keypad and how a key press is read"),
    ],
    build=[
        "Rounded square 9.54 with 0.95 mm corners, 1.9 above the top face, round the upper edge 0.4 mm; let it go 2.2 mm down into the opening.",
        "Material: milky silicone, base #bcbebc, roughness about 0.55, some subsurface scattering (radius about 1 mm).",
        "Light: a small area light or emitting disc of 1.5 mm in the middle, 3 mm below the top; 16 strengths; colour #ffe9bd.",
    ],
    unknown=["press travel", "shape below the top face", "whether the keypad is one sheet or several"],
)
po = ring(float(PLATE_W), float(PLATE_D), 2.4)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(w=PLATE_W, d=PLATE_D, h=PLATE_H, corner_r=photo(2.4, "BOTTOM", "corner of the black field", 0.5)),
    dims=dict(
        screw_hole_dia=HOLE,
        gap_to_rim=photo(0.3, "BOTTOM", "fine line between plate and rim", 0.15),
        bright_edge_w=photo(
            0.45, "BOTTOM", "lighter strip along the edge of the plate: a small bevel or the gap catching light", 0.15
        ),
        level_with_rim=photo(0.05, "BOTTOM", "lower face against the rim, plus = deeper inside", 0.1),
        screw_pitch_x=photo(106.68, "BOTTOM", "7 key pitches", 0.25),
        screw_pitch_y=photo(91.44, "BOTTOM", "6 key pitches", 0.25),
    ),
    profile=dict(
        kind="solids",
        what="flat plate with six holes",
        base="lower face, level with the rim of the case",
        c="photo",
        src="BOTTOM",
        tol=0.3,
        solids=[dict(xy=po, holes=[disc(float(HOLE), float(x) - hw, float(y) - hd) for x in SX for y in SY], h=float(PLATE_H))],
    ),
    look=dict(type="plate"),
    material="acrylic (est, as in the kit of 2014)",
    colour=BLACK,
    finish="black, satin; soft reflections, light dust shows",
    detail=[
        "Let into the case from below, level with the flat rim, a gap of about 0.3 mm all round.",
        "Six screws in two rows of three; the outer four stand half a key pitch inside the outer key centres.",
        "No printing, sticker, serial number or engraving in the photo.",
    ],
    refs=[
        ("BOTTOM", "whole plate, screws, feet", crop("BOTTOM", 0, 0, 259.08, 137.16, 1.4, 1.4)),
        ("KIT_BACK", "older kit of 2014 with an acrylic back, six screws and four feet"),
        ("III", "the unit is opened by the screws in the bottom"),
    ],
    build=[
        "Flat plate 252.3 x 130.3 with 2.4 mm corners, six holes 4.75.",
        "Break the lower edge 0.2 mm.",
        "Material: black, roughness about 0.3, no metal.",
    ],
    unknown=[
        "thickness",
        "acrylic or another plastic",
        "whether the holes are stepped inside",
        "which long edge of the photo is the rear (the plate is symmetrical)",
    ],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=FOOT_DIA, h=FOOT),
    dims=dict(
        lower_edge_dia=photo(17.25, "BOTTOM", "bright ring where the side begins", 0.2),
        side_h=photo(1.0, "BOTTOM+END", "upright side", 0.3),
        dome_h=photo(0.4, "BOTTOM", "the lower face is slightly domed: the reflection moves across it", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2, 0.02], [4, 0.086], [6, 0.194], [7.5, 0.303], [8.62, 0.4], [8.8, 1.4], [0, 1.4]],
        base="desk",
        c="photo",
        src="BOTTOM+ZERO",
        tol=0.35,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour=RUBBER,
    finish="black, matt",
    mount="stuck on the bottom plate (est)",
    detail=[
        "Low round disc, slightly domed below, one near every corner.",
        "From the side only a dark gap of 1.4 mm shows; the feet stand 5 mm behind the walls.",
    ],
    refs=[
        ("BOTTOM", "foot near a corner", crop("BOTTOM", 0, 0, 30, 30, 1.4, 1.4)),
        ("ZERO", "gap between case and ground on the sister unit"),
        ("KIT_BACK", "the same kind of feet on the kit of 2014"),
    ],
    build=["Turn the outline."],
    unknown=["rubber type"],
)
P.part(
    "screw",
    "Screw of the bottom plate",
    "screw",
    dict(dia=HEAD, h=est(1.0, "the head lies level with the plate, its thickness is hidden", 0.4)),
    dims=dict(
        cross_w=photo(2.55, "BOTTOM", "arms of the cross, tip to tip", 0.2),
        cross_arm=photo(0.75, "BOTTOM", "width of an arm", 0.2),
        ring_w=photo(0.5, "BOTTOM", "dark ring between head and plate", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="flat head with a cross recess; the shank is left out, it can not be seen",
        base="upper side of the head",
        c="photo",
        src="BOTTOM",
        tol=0.2,
        solids=[
            dict(rz=[[0, 0], [1.875, 0], [1.875, 0.85], [1.72, 1.0], [0, 1.0]]),
            dict(box=[2.55, 0.75, 1.0], at=[0, 0, 0.3], cut=True),
            dict(box=[0.75, 2.55, 1.0], at=[0, 0, 0.3], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel, blackened (est)",
    colour="#0a0a09",
    finish="satin black, thin grey edge",
    detail=[
        "Cross recess (Phillips type).",
        "Head level with the plate, in a hole 1 mm wider than the head, so a black ring shows round it.",
    ],
    refs=[
        ("BOTTOM", "screw between key columns 1 and 2", crop("BOTTOM", 18, 18, 28, 28, 1.4, 1.4)),
        ("III", "screws come out from below, spacers sit behind them"),
        ("KIT_BACK", "screws of the kit of 2014 at the same six places"),
    ],
    build=["Turn the head, cut the cross 0.7 mm deep.", "Point it down; the head ends level with the plate."],
    unknown=[
        "thread and length (the head of 3.75 fits none of the usual tables for M2.5 pan heads, which begin at 5.0)",
        "depth of the recess",
    ],
)
C_ = "std:usb_c_receptacle"
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=tp(8.94, C_, "shell of the usual receptacle; fits the slot of 9.2 x 3.4", 0.05),
        hgt=tp(3.16, C_, "shell of the usual receptacle", 0.05),
    ),
    dims=dict(
        slot_w=SLOT_W,
        slot_h=SLOT_H,
        mouth_w=tp(8.34, C_, "opening of the shell", 0.02),
        mouth_h=tp(2.56, C_, "opening of the shell", 0.02),
        shell_wall=tp(0.3, C_, "sheet of the shell", 0.02),
        tongue_w=tp(6.7, C_, "tongue", 0.05),
        tongue_h=tp(0.7, C_, "tongue", 0.05),
        behind_wall=est(
            0.5,
            "the photo shows the upper lip of the shell as a bright line just inside the slot, its depth can not be read",
            0.5,
        ),
    ),
    profile=dict(
        kind="solids",
        what="rounded metal shell with a black tongue; its height runs out of the wall",
        base="front edge of the shell",
        c="3p",
        src=C_,
        tol=0.1,
        solids=[
            dict(inset=[[0, -6], [0, 0]], w=8.94, d=3.16, r=1.57, colour="#b9bbbd", metal=True),
            dict(inset=[[0, -4.8], [0, 0.2]], w=8.34, d=2.56, r=1.27, cut=True),
            dict(box=[8.2, 2.4, 0.1], at=[0, 0, -4.79], colour="#0a0a0a"),
            dict(box=[6.7, 0.7, 4.4], at=[0, 0, -4.75], colour="#111112", bevel=0.2),
        ],
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black plastic tongue",
    colour="#b9bbbd",
    finish="bright metal, black inside",
    standard="usb_c_receptacle",
    mount="on the circuit board, its lower side (est: the slot lies below the board)",
    detail=[
        "Lies lengthwise in the left end, 22.64 from the rear edge, a little behind the wall.",
        "The slot leaves 0.13 mm round the shell; from outside it looks black with one thin bright line at the top.",
    ],
    refs=[
        ("END", "slot and shell", crop("END", 0, 14, 1, 31, 3, 9)),
        ("NOW_END", "edition of 2023 with a plug in the same place"),
        dict(
            source="std",
            url="https://raw.githubusercontent.com/roc-ops/Portrayal/HEAD/spec/schemas/standards.yaml",
            shows="size of a USB-C receptacle",
        ),
    ],
    build=["Use the standard receptacle, front edge 0.5 mm behind the outer face of the wall."],
    unknown=["maker of the socket", "how far behind the wall"],
)
P.part(
    "circuit_board",
    "Circuit board",
    "other",
    dict(
        w=est(
            246.0,
            "one edge measured 8.7 +- 1 beyond the outer key centre on the board photo; the same margin taken on all sides",
            3,
        ),
        d=est(124.1, "same margin of 8.7 beyond the outer key centres", 3),
        h=est(1.6, "usual board thickness", 0.2),
    ),
    dims=dict(
        margin_beyond_key_centre=photo(8.7, "BOARD", "one edge, out of focus", 1.0),
        contact_field=photo(9.0, "BOARD", "field of one key, square", 0.15),
        contact_dia=photo(2.25, "BOARD", "octagon, across the flats, four for each key", 0.1),
        contact_pitch=photo(6.72, "BOARD", "contact centre to contact centre in one key", 0.1),
        contact_split=photo(0.3, "BOARD", "diagonal gap that splits each contact in two halves", 0.1),
        diagonal_strip_w=photo(1.7, "BOARD", "black strip across the field, carries the LED", 0.2),
        led_pad=photo(0.8, "BOARD", "two square pads", 0.1),
        led_pad_pitch=photo(1.5, "BOARD", "pad centre to pad centre, 45 degrees to the edges", 0.15),
        hole_dia=photo(2.2, "BOARD", "longest reading across a hole between the keys that is seen at an angle", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="flat board; pads and parts are given in words",
        base="lower side",
        c="est",
        src="BOARD",
        tol=3,
        solids=[dict(xy=ring(246.0, 124.1, 1.0), h=1.6)],
    ),
    look=dict(type="other"),
    material="glass fibre board (est)",
    colour="#121315",
    finish="black solder mask, gold contacts",
    detail=[
        "Hidden inside: seen only when the unit is opened. Photo of the 2021 board; the board of 2023 (marking monome/grid-one/230412) was not found in any picture.",
        "Under every key a square field of 9.0 mm: four gold octagons at the corners, each split by a diagonal gap; between them a grey-blue field cut by a black diagonal strip with the two pads of the LED in the middle.",
        "Holes through the board lie half way between keys, for example between columns 4 and 5 and rows of the photo's lower part; groups of small plated holes lie between the columns.",
        "A gold pushbutton sits near the USB socket and the date stands in a corner (III).",
    ],
    refs=[
        ("BOARD", "contacts, LED pads, holes, one edge"),
        ("DISQUIET", "small copy of the same photo with the maker's words"),
        ("III", "gold pushbutton near the USB port, date in the corner"),
        ("KIT_ALL", "board of the 2014 kit for comparison (older)"),
    ],
    build=[
        "Only for an exploded view: black board, one contact field under each key, one LED of about 1.6 x 0.8 mm turned 45 degrees in the middle of each field."
    ],
    unknown=[
        "outline and thickness",
        "places of the holes in the whole board",
        "chips, connector and pushbutton: places and sizes",
        "LED type and height",
    ],
)

# ---- places ---------------------------------------------------------------------------------------------------------------------
rim = float(FOOT)
P.place("case", "case", hw, hd, FOOT, note="z = lower rim of the case; the top face is at 12.3")
P.place("bottom_plate", "bottom_plate", hw, hd, photo(1.4, "BOTTOM+ZERO", "level with the rim", 0.35), parent="case")
P.place(
    "circuit_board",
    "circuit_board",
    hw,
    hd,
    est(7.5, "the USB shell hangs under it: slot middle 5.86 + half a shell 1.58", 0.5),
    parent="case",
    note="hidden",
)
for i, x in enumerate(FX):
    for j, y in enumerate(FY):
        P.place("foot", f"foot_{'left right'.split()[i]}_{'rear front'.split()[j]}", x, y, 0, parent="bottom_plate")
for i, x in enumerate(SX):
    for j, y in enumerate(SY):
        P.place(
            "screw",
            f"screw_{'left middle right'.split()[i]}_{'rear front'.split()[j]}",
            x,
            y,
            round(rim + 1.0, 2),
            face="bottom",
            parent="bottom_plate",
        )
for j, y in enumerate(KY):
    for i, x in enumerate(KX):
        P.put(
            "key",
            f"key.x{i + 1}y{j + 1}",
            (
                photo(round(x, 2), T3, "0.6 in lattice, middle key pair on the middle of the unit", 0.05),
                photo(round(y, 2), T3, "0.6 in lattice", 0.05),
            ),
            "grid",
            f"Key {i + 1},{j + 1}",
        )
P.put("usb_c", "left.usb", (SLOT_Y, SLOT_Z), "left", "USB-C", face="left", face_x=0.5)

# ---- proof and words ------------------------------------------------------------------------------------------------------------
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="Both sharp photos of the top were laid flat through their solved cameras (plate at 12.3, key tops at 14.2 above the desk).",
)
for key, f, name in (
    ("LAUNCH", "launch", "Photo: 2021 edition, front wall and left end (maker)"),
    ("MAKER", "maker", "Photo: 2023 edition, rear wall and right end (maker)"),
    ("END_S", "left-end", "Photo: left end"),
    ("TOP_S", "top", "Photo: whole top"),
    ("TOPL_S", "top-left-half", "Photo: left half of the top"),
    ("TOPR_S", "top-right-half", "Photo: right half of the top"),
    ("BOTTOM_S", "bottom", "Photo: bottom"),
):
    P.camera_file(key, f"work/cam-photo-{f}.json", name=name)

P.gaps = [
    "Edition: this packet is the one of 2023, on sale in December 2026. Its case was measured on photos of the 2021 edition, because no sharp photo from below or of the ends exists for 2023. The maker says the boards of both fit the same case, and the maker picture of 2023 gives the same outline (258.5 x 137.14), openings and wall (9.1).",
    "Size in the catalogue (240 x 125 x 15 mm) is wrong: the maker gives 10.2 x 5.4 x 0.5 in = 259.08 x 137.16 x 12.7, and the photos agree within 0.2 %. The 0.6 in found at dealers belongs to the 2015 edition.",
    "Height above the desk: no straight picture of a side was found. 12.3 was read from the edge of the dark band under the sister unit zero (same case height) and checked on two more maker pictures; +- 0.3. The height of the feet (1.4 +- 0.35) follows from it.",
    "Key height: 1.85 to 2.05 on the 2021 edition, 1.77 on the maker picture of 2023. 1.9 is used for both.",
    "Straight pictures of the front, the rear and the right end were not found, only angled ones. They show plain walls.",
    "Inside: no picture of an opened unit of 2021, 2022 or 2023 was found, only the maker's close-up of the 2021 board. Not found: thickness of the top sheet and the bottom plate, keypad below the plate, outline of the board, size and place of the spacers and the gold pushbutton, chips, LED type. The numbers for hidden pieces are estimates with their reason. For the older editions the maker shows all pieces (see editions).",
    "Press travel of the keys: not found.",
    "Thread of the bottom screws: not found; head 3.75 mm measured.",
    "USB-C socket: how far its front edge lies behind the wall could not be read (0.5 is an estimate); its size is that of the usual receptacle.",
    "Bottom photo: it does not show which long edge is the rear. Plate, screws and feet are symmetrical, so nothing changes.",
    "Printing: no logo, word or serial number was seen on any side of the aluminium editions. The walnut series of 2007 to 2010 has a burned brand on the bottom.",
    "Search: the web search tool answered 'too many requests' each time. The makers' forum llllllll.co sent no answer; reverb.com, ebay, perfectcircuit.com, picclick, equipboard and moma.org turn the tool away. Their links are kept in images.json and were not opened with another tool.",
]
P.brief = dict(
    summary="A flat slab of brushed natural aluminium, 259 x 137 mm and only 12.3 mm above the desk, with 16 x 8 square milky silicone keys that glow warm white from inside; one USB-C slot in the left end, a black plate below, nothing printed.",
    start_from="Nothing to take over: seven simple pieces. The keys are like the lit pads of other packets, but they stand 1.9 mm proud of a metal plate with an even 0.35 mm gap.",
    new_shapes=[
        "One-piece metal case with 128 openings and a 45 degree band at the foot that makes it float.",
        "Milky key lit from one small LED: brightest in the middle, 16 steps, thin glow in the gap.",
        "Brushed metal with short streaks along the width.",
    ],
)
P.play = [
    "Every key sends its column and row when pressed and when let go; the lights are set by the connected program or by a script in the unit, not by the key (ONE: decoupled).",
    "Each key light has 16 steps from off to full (EDITIONS).",
    "Hold key 1,1 (rear left) while plugging in: changes between serial mode and iii mode (III).",
    "At power-up a light pattern runs over the keys: particles like an explosion in serial mode, plasma like waves in iii mode (III).",
]
P.extra = dict(
    editions=[
        dict(
            name="one",
            years="2023 to now",
            this_packet=True,
            facts="16 x 8, warm white light, RP2040, USB-C, board monome/grid-one/230412; sister zero 16 x 16, 10.2 x 10.2 x 0.5 in, 2.8 lbs",
            src="ONE+EDITIONS",
        ),
        dict(
            name="grid 2022",
            years="2022",
            facts="as 2021 with the RP2040, board monome/grid/220914; clear white light instead of warm white",
            differs=["light colour: neutral white"],
            src="EDITIONS",
        ),
        dict(
            name="grid 2021",
            years="2021",
            facts="completely reworked: this case, keypad and USB-C; clear white light, 16 steps",
            differs=["light colour: neutral white", "another processor"],
            src="EDITIONS+CDM",
        ),
        dict(
            name="grid 2015",
            years="2015 to 2020",
            facts="128 only, two-tone aluminium in two parts, 10.2 x 5.4 x 0.6 in, warm white light, mini-USB",
            differs=[
                "two aluminium parts in two tones",
                "2.5 mm thicker by the catalogue",
                "mini-USB",
                "keys look level with the plate",
            ],
            src="EDITIONS+MG",
        ),
        dict(
            name="grid kit 2014",
            years="2014",
            facts="aluminium top plate, acrylic bottom plate, open sides, 8 keypads of 4 x 4, 6 hex spacers, 15 screws, 4 stick-on feet, mini-USB",
            differs=["no walls: plate, board and back stand as open layers"],
            src="KITDOC",
        ),
        dict(
            name="walnut 2013",
            years="2013",
            facts="128 only, thin walnut case, new single board, 16 steps, mini-USB moved slightly",
            differs=["walnut case", "aluminium plate on top, its edge visible", "mini-USB"],
            src="EDITIONS",
        ),
        dict(
            name="walnut 2012",
            years="2012",
            facts="64, 128, 256; case milled from solid walnut, half as high as 2011, edge of the aluminium plate visible, yellow-orange LEDs with 16 steps, tilt sensor, mini-USB in the end, hex screws in the middle of round feet",
            differs=["walnut case", "yellow-orange light", "tilt sensor"],
            src="EDITIONS+WALNUT12",
        ),
        dict(
            name="walnut 2011",
            years="2011",
            facts="case milled from solid walnut, plate let into the wood, orange LEDs with 4 steps, standard USB plug",
            differs=["higher walnut case with the plate inside its frame", "orange light"],
            src="EDITIONS",
        ),
        dict(
            name="mk kit",
            years="2010",
            facts="modular kit, 8 x 8, 8 x 16 or 16 x 16, key size of the 40h",
            differs=["no case"],
            src="EDITIONS",
        ),
        dict(
            name="grayscale 64 and 128",
            years="2010 to 2012",
            facts="black silicone over a steel case, framed aluminium plate, white LEDs without steps, tilt sensor, USB powered, square USB opening in the wall, screws in the middle of the feet, sunk label field below",
            differs=["black silicone skin over steel round the plate", "white light, on or off only", "tilt sensor"],
            src="EDITIONS+GSDOC",
        ),
        dict(
            name="series 64, 128, 256",
            years="2007 to 2010",
            facts="mitred walnut frame, plate let in, orange LEDs without steps, rubber strip and burned brand below; 128 and 256 with a 9 V supply (2.1 mm plug) and a square USB socket in a sunk aluminium panel",
            differs=["walnut frame with mitred corners", "orange light", "9 V socket"],
            src="EDITIONS+SERIES",
        ),
        dict(
            name="40h",
            years="2006 to 2007",
            facts="8 x 8, larger keys, green LEDs, black silicone case, edge of the aluminium plate visible",
            differs=["64 larger keys", "black silicone case", "green light"],
            src="EDITIONS+DOC40H",
        ),
    ],
    inside=[
        dict(
            piece="keypad",
            known="silicone sheets with a conductive black rubber part under each key, made by a keyboard company in Massachusetts for the 2021 redesign (CDM, CARE)",
            size="not found",
        ),
        dict(piece="spacers", known="loose spacers sit behind the bottom screws and must go back first (III)", size="not found"),
        dict(
            piece="pushbutton",
            known="gold, near the USB port, starts the loader when held while plugging in (III)",
            size="not found",
        ),
        dict(
            piece="LEDs",
            known="one small LED under the middle of each key, turned 45 degrees; two pads 0.8 x 0.8, 1.5 apart (BOARD)",
            size="about 1.6 x 0.8 by its pads",
        ),
        dict(piece="processor", known="RP2040 (EDITIONS)", size="not measured"),
    ],
    levels_above_desk=dict(desk=0, rim_and_bottom_plate=1.4, wall_starts=3.2, usb_slot_middle=5.86, top_face=12.3, key_tops=14.2),
)

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
