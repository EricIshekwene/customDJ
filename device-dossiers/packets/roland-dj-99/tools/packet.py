"""Roland DJ-99 packet: two-channel battle mixer. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/roland-dj-99/ (pictures, work/*.json).

Where the numbers come from
  TOP      the maker's straight picture of the top, laid flat on the published width of 224.0; two copies agree within 0.05 mm
  FRONT, REAR   the maker's straight pictures of both walls, laid flat the same way
  A1, A2   the maker's two angled pictures, cameras solved together: heights, front wall, how far the sockets stand out
  B_...    a tester's photos of a real unit (2,520 px): shapes of knobs, caps, keys, sockets; colours
  E_R, E_L straight photos of both ends of a used unit: end screws, terminal
  U_...    photos from below: feet, screws, label
There is no drawing: the owner's manual lies behind a licence agreement and was not opened.
Heights h count from the top face (z 87.5 above the desk); z counts from the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "roland-dj-99"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
PG = "https://www.roland.com/global/products/dj-99/"
P.source("SPEC", url=PG + "specifications/", title="Maker's page: specifications", kind="page")
P.source("PAGE", url=PG, title="Maker's page: description and pictures", kind="page")
P.source(
    "LAUNCH",
    url="https://djtechtools.com/2016/09/09/roland-dj-99-serato-battle-mixer/",
    title="Launch article of 9 September 2016",
    kind="page",
)
P.source("TEST", url="https://www.bonedo.de/artikel/roland-dj-99-test/", title="Test of a real unit (German)", kind="page")
photo_ = lambda key, file, title, tol=0.4: P.source(key, file, title=title, tag="photo", tol=tol)
photo_("TOP", "gear4music_preview.jpg", "Maker picture straight from above, 1,200 px", 0.25)
photo_("TOP2", "roland_dj-99_top_gal.jpg", "Maker gallery picture straight from above, 1,050 px", 0.3)
photo_("FRONT", "gear4music_preview_6c6736.jpg", "Maker picture straight from the front, 1,200 px", 0.3)
photo_("REAR", "gear4music_preview_d9098f.jpg", "Maker picture straight from behind, 1,200 px", 0.3)
photo_("A1", "gear4music_preview_13c8a3.jpg", "Maker picture, three-quarter view, 1,200 px", 0.8)
photo_("A2", "gear4music_preview_1a02e4.jpg", "Maker picture from the front and above, 1,200 px", 0.8)
photo_("B_HERO", "bonedo_06_Roland_DJ-99.jpg", "Tester's photo of a real unit: whole unit from the front left", 0.8)
photo_("B_XF", "bonedo_07_Roland_DJ-99.jpg", "Tester's photo: crossfader and front edge", 0.6)
photo_("B_HALF", "bonedo_08_Roland_DJ-99.jpg", "Tester's photo: front half of the top straight from above", 0.4)
photo_("B_KNOB", "bonedo_10_Roland_DJ-99.jpg", "Tester's photo: MASTER and BOOTH knobs", 0.6)
photo_("B_MID", "bonedo_11_Roland_DJ-99.jpg", "Tester's photo: level lights, PFL switch, EQ knobs", 0.6)
photo_("B_KEY", "bonedo_13_Roland_DJ-99.jpg", "Tester's photo: CH2 REVERSE key and CH2 CURVE", 0.6)
photo_("B_FRONT", "googleapis_02_Roland_DJ-99.jpg", "Tester's photo: front straight on", 0.4)
photo_("B_REAR", "googleapis_04_Roland_DJ-99.jpg", "Tester's photo: rear straight on", 0.4)
photo_("B_TOP", "googleapis_05_Roland_DJ-99.jpg", "Tester's photo: whole top", 0.6)
photo_("B_SOCK", "googleapis_15_Roland_DJ-99.jpg", "Tester's photo: right half of the rear panel close up", 0.3)
photo_("B_BOX", "googleapis_01_Roland_DJ-99.jpg", "Tester's photo: what is in the box", 2)
photo_("E_R", "yimg_i-img1200x846-17942926244849d5v7dj34.jpg", "Used unit: right end straight on", 0.8)
photo_("E_L", "yimg_i-img1200x847-17942926499834cxul6236.jpg", "Used unit: left end straight on", 0.8)
photo_("U_1", "imageflux_IMG_20240921_151304.jpg", "Used unit: underside straight from below", 0.8)
photo_(
    "U_2", "yimg_i-img900x1200-178764423402536lbcsi130690.jpg", "Used unit: underside straight from below, readable label", 0.8
)
photo_("U_3", "yimg_i-img1200x900-17888897654880ng26yf787.jpg", "Used unit: underside and one end", 1.0)
photo_("R_L", "yimg_i-img1200x847-17942926499998vkytec36.jpg", "Used unit: left half of the rear panel close up", 0.6)
photo_("R_C", "yimg_i-img1200x900-17888897653219zidnbo787.jpg", "Used unit: rocker, AC inlet and MASTER sockets close up", 0.6)
photo_("LIT", "yimg_i-img1200x900-17888897653972s98clx787.jpg", "Used unit: rear half of the top, lights on", 1.0)

# ---- helpers ---------------------------------------------------------------------------------------------------------------
W, D = pub(224.0, "SPEC", "overall width = width of the top plate"), photo(
    298.4, "TOP", "height of the plate at the scale of its published width; the two pictures give 298.6 and 298.2", 0.4
)
H = photo(
    87.5,
    "FRONT",
    "case 84.3 below the top face plus the feet; the feet follow from the published height of 104 and the 16.5 of the knobs",
    0.8,
)
FOOT = est(
    3.2,
    "104.0 published minus 16.5 (highest piece above the top face) minus 84.3 (top face to case bottom); the solved cameras gave up to 4.7",
    1.0,
)
FY, RY, X0, X1 = 295.6, 2.8, 3.4, 220.5
FYn = photo(FY, "A1+A2", "front wall found where both solved cameras agree on its printing", 0.4)
RYn = est(
    RY,
    "taken as far inside the plate as the front wall; the end photos give 292 to 294 for the length of the case, which fits",
    1.0,
)
top = lambda v, how, tol=0.25: photo(v, "TOP", how, tol)
rear = lambda v, how, tol=0.3: photo(v, "REAR", how, tol)
sock = lambda v, how, tol=0.3: photo(v, "B_SOCK", how, tol)
front = lambda v, how, tol=0.3: photo(v, "FRONT", how, tol)
ang = lambda v, how, tol=0.8: photo(v, "A1+A2", how, tol)
knob = lambda v, how, tol=0.4: photo(v, "B_KNOB", how, tol)

PLATE, OLIVE, INK, ORANGE, TAUPE, BLACK = "#e6e4df", "#86836a", "#40434a", "#f0683a", "#57564d", "#17181a"
NICKEL = "#c3c4c6"


def pol(r, deg):
    """a point round a centre: degrees from the rear edge, clockwise seen from above"""
    a = math.radians(deg)
    return round(r * math.sin(a), 3), round(-r * math.cos(a), 3)


def arc(cx, cy, r, a0, a1, n=6):
    """points on a circle, degrees counted from +x toward +y"""
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    w, d = w / 2 - r, d / 2 - r
    return (
        arc(cx + w, cy + d, r, 0, 90, n)
        + arc(cx - w, cy + d, r, 90, 180, n)
        + arc(cx - w, cy - d, r, 180, 270, n)
        + arc(cx + w, cy - d, r, 270, 360, n)
    )


def hexa(corners, first=0):
    return [
        [
            round(corners / 2 * math.cos(math.radians(60 * i + first)), 3),
            round(corners / 2 * math.sin(math.radians(60 * i + first)), 3),
        ]
        for i in range(6)
    ]


def grooves(angles, dia, r0, h0, r1, h1, foot, end):
    """round grooves in a leaning side: the cutter's axis runs from radius r0 at height h0 to r1 at h1; round end at foot"""
    k, out = (r1 - r0) / (h1 - h0), []
    for a in angles:
        b = foot + dia / 2
        r = r0 + k * (b - h0)
        out.append(dict(ball=dia, at=[*pol(r, a), round(foot, 3)], cut=True))
        out.append(
            dict(
                cyl=[dia, round((end - b) * math.hypot(1, k) + 1.0, 3)],
                at=[*pol(r, a), round(b, 3)],
                axis=[*pol(k, a), 1.0],
                cut=True,
            )
        )
    return out


def cross(length, width, z, depth, turn=0):
    return [
        dict(box=[a, b, depth + 1.0], at=[0, 0, round(z - depth, 3)], turn=turn, cut=True)
        for a, b in ((length, width), (width, length))
    ]


mirror_pts = lambda L: [list(q) for q in L] + [[-x, z] for x, z in L[::-1]]

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Roland",
    model="DJ-99",
    maker="Roland Corporation",
    category="mixer",
    mixer_channels=2,
    layout="two-channel scratch mixer without a computer interface, with sockets for an outside DVS box",
    year_released=tp(2016, "LAUNCH", "launch news of 9 September 2016; the label below shows 201609"),
    status="discontinued",
    colours=["off-white top, olive case"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(4.2, "round corners of the plate", 0.6),
    published=dict(
        width_mm=pub(224.0, "SPEC"),
        depth_mm=pub(306.0, "SPEC", "with the ground terminals"),
        height_mm=pub(104.0, "SPEC", "with the knobs"),
        weight_kg=pub(3.3, "SPEC"),
    ),
    measured=dict(
        depth_plate_to_terminals=photo(305.7, "E_L", "298.4 plate plus 7.3 for the terminals behind it", 1.0),
        height_to_pointer=est(104.0, "set to the published height, see feet", 1.0),
        case_bottom_below_top_face=ang(84.3, "both solved cameras", 0.4),
        plate_overhang_side=front(3.4, "plate 224.0, case 217.1"),
        plate_overhang_front=ang(2.8, "plate edge 298.4, wall 295.6", 0.4),
        front_sockets_beyond_plate=ang(4.1, "tips of the 6.35 mm sockets at y 302.5", 1.0),
    ),
    feet=dict(count=4, dia_mm=15.0, centres_mm=[[29, 27.4], [195, 27.4], [29, 271], [195, 271]]),
    engine=dict(
        body_color=OLIVE,
        face_color=PLATE,
        top_color=PLATE,
        legend_color=INK,
        legend_dim_color=ORANGE,
        top_roughness=0.38,
        top_metalness=0.0,
        body_roughness=0.55,
        top_plate_mm=1.7,
        top_plate_color=PLATE,
    ),
    size_note="224 x 306 x 104 of the batch list are the maker's own numbers. 306 fits plate plus rear terminals; the front sockets stand about 4 mm further out and seem not to be counted. The inch figures on the maker's page do not all match its millimetres.",
)
P.materials = [
    dict(
        part="top plate",
        material="painted sheet steel, 1.7 mm (est)",
        finish="off-white, smooth, half gloss: the photos show clear soft reflections",
        color=PLATE,
        src="B_XF",
    ),
    dict(
        part="case",
        material="painted sheet steel (est)",
        finish="olive grey, very fine texture, satin",
        color=OLIVE,
        src="B_SOCK",
    ),
    dict(
        part="printing",
        material="screen print",
        finish="dark blue-grey, half gloss, on the plate slightly glossier than the paint",
        color=INK,
        src="B_XF",
    ),
    dict(part="printing, second colour", material="screen print", finish="orange", color=ORANGE, src="B_KEY"),
]
P.specs = dict(
    power="AC 100 to 240 V, 50/60 Hz, 22 W; fuse T315mAL 250V in the inlet (printed on the rear)",
    weight_kg=3.3,
    inputs="per channel: CD (RCA), LN/PH (RCA, line or phono by switch), DVS RETURN (RCA); 1 MIC (6.35 mm)",
    outputs="MASTER (2 x 6.35 mm), BOOTH (RCA), DVS SEND per channel (RCA), PHONES (6.35 mm and 3.5 mm)",
    src="SPEC",
)
P.io = [
    dict(panel="rear", what="RCA pairs: BOOTH, and per channel DVS SEND, DVS RETURN, CD, LN/PH", count=9),
    dict(panel="rear", what="MASTER L and R, 6.35 mm", count=2),
    dict(panel="rear", what="ground terminal", count=2),
    dict(panel="rear", what="LN / PH slide switch", count=2),
    dict(panel="rear", what="AC inlet with fuse drawer", count=1),
    dict(panel="rear", what="power rocker", count=1),
    dict(panel="front", what="MIC 6.35 mm", count=1),
    dict(panel="front", what="PHONES 6.35 mm and 3.5 mm", count=2),
    dict(panel="front", what="CUE / MIX / MASTER slide switch", count=1),
]
P.check("depth: front edge of the plate to the tips of the ground terminals", 305.7, 306.0, "SPEC", 0.6)
P.check("width of the plate at the vertical scale of the front picture (5.05 against 5.06 px per mm)", 223.6, 224.0, "SPEC", 0.6)
P.check(
    "height to the pointer of the knobs from two solved cameras alone (87.5 to 89.0 plus 16.5, middle)", 104.8, 104.0, "SPEC", 1.2
)

# ---- 3. pieces of the case ---------------------------------------------------------------------------------------------------
CX, CY = (X0 + X1) / 2, (FY + RY) / 2
CW, CD, CH = round(X1 - X0, 2), round(FY - RY, 2), 82.6  # z 3.2 to 85.8
SX = lambda x: round(float(x) - CX, 3)
SY = lambda y: round(float(y) - CY, 3)
SZ = lambda z: round(float(z) - 3.2, 3)
T_ = 1.0
WALL_SCREWS = (41.1, 182.9)
SIDE_Y = (37.5, 149.2, 260.4)
walls = [([SX(x), SY(FY), SZ(74.6)], [0, 1, 0]) for x in WALL_SCREWS] + [
    ([SX(x), SY(RY), SZ(74.6)], [0, -1, 0]) for x in WALL_SCREWS
]
walls += [([SX(X1), SY(y), SZ(74.6)], [1, 0, 0]) for y in SIDE_Y] + [([SX(X0), SY(y), SZ(74.6)], [-1, 0, 0]) for y in SIDE_Y]
back = lambda at, ax, q: [round(a + b * q, 3) for a, b in zip(at, ax)]
dish = [[0, -1.0], [4.9, -1.0], [5.2, -0.85], [5.75, -0.2], [6.2, 0.0], [6.2, 1.0], [0, 1.0]]
wallcut = lambda x, z, w, h, y: dict(box=[w, 8, h], at=[SX(x), SY(y), SZ(z - h / 2)], cut=True)
holes = [
    wallcut(143.9, 33.4, 9, 9, RY),
    wallcut(143.9, 15.0, 9, 9, RY),
    wallcut(178.9, 28.1, 27.5, 28.5, RY),
    wallcut(206.95, 28.2, 12.5, 18.5, RY),
]
holes += [wallcut(x, 22.95, 5.1, 10.0, RY) for x in (65.4, 14.9)]
holes += [
    dict(cyl=[9.0, 8], at=[SX(x), SY(FY) - 4, SZ(z)], axis=[0, 1, 0], cut=True) for x, z in ((41.2, 28.1), (182.7, 28.1))
] + [dict(cyl=[6.0, 8], at=[SX(200.9), SY(FY) - 4, SZ(28.7)], axis=[0, 1, 0], cut=True)]
holes += [dict(box=[10.4, 6.4, 8], r=3.19, at=[SX(149.6), SY(FY) - 4, SZ(28.85)], axis=[0, 1, 0], cut=True)]
P.part(
    "case",
    "Case: olive sheet metal tray",
    "chassis",
    dict(
        w=front(CW, "x 3.4 to 220.5"),
        d=est(CD, "front wall 295.6 (measured), rear wall 2.8 (est)", 1.0),
        h=photo(CH, "FRONT", "z 3.2 to 85.8, up to the underside of the plate", 0.5),
    ),
    look=dict(type="chassis"),
    dims=dict(
        thickness=est(T_, "cut edges are not visible; usual for a case of this size", 0.3),
        lower_bend_r=front(1.2, "light band along the lower edge of front and rear", 0.4),
        dish_dia=front(12.4, "pressed round dish at each wall screw, outer edge (11.7 to 12.5)", 0.6),
        dish_floor_dia=ang(10.2, "flat floor of the dish", 0.5),
        dish_depth=est(1.0, "shadow of the dish in the angled pictures; not measured directly", 0.4),
        notch_w=sock(11.8, "opening under the plate edge above each front and rear screw", 0.4),
        notch_hgt=sock(1.4, "the same", 0.3),
        wall_screw_below_top=photo(12.9, "A1+A2", "12.3 to 13.4 on front, rear and both ends", 0.7),
    ),
    profile=dict(
        kind="tray",
        c="photo",
        src="FRONT",
        tol=0.5,
        base="lower edge of the case, 3.2 above the desk; x and y from the middle of the case",
        solids=[
            dict(inset=[[1.2, 0], [0.75, 0.09], [0.35, 0.35], [0.09, 0.75], [0, 1.2], [0, CH]], w=CW, d=CD, r=1.0),
            dict(box=[CW - 2 * T_, CD - 2 * T_, 90], at=[0, 0, T_], cut=True),
            *[dict(cyl=[14.0, 2.4], at=back(at, ax, -2.9), axis=ax) for at, ax in walls],
            *[dict(rz=dish, at=at, axis=ax, cut=True) for at, ax in walls],
            *[dict(box=[11.8, 6.0, 3.0], at=[SX(x), SY(y), SZ(84.4)], cut=True) for x in WALL_SCREWS for y in (FY, RY)],
            *holes,
            *[
                dict(box=[14.0, 0.8, 6.0], at=[SX(x), SY(y), SZ(79.6)], colour="#c9cacb", metal=True)
                for x in WALL_SCREWS
                for y in (FY - 1.5, RY + 1.5)
            ],
        ],
    ),
    material="sheet steel (est), painted",
    colour=OLIVE,
    finish="olive grey, satin, very fine texture",
    detail=[
        "Ten screws hold it to the plate: two in front, two at the rear, three at each end, each in a round pressed dish.",
        "Above each front and rear screw a flat notch shows bare bright metal under the plate.",
        "The lower edges are bent round.",
        "No vents, no seams on the visible faces.",
    ],
    refs=[
        ("FRONT", "front wall, lower bend, dishes"),
        ("B_SOCK", "notch, dish and paint"),
        ("A2", "front dishes from above"),
        ("E_R", "right end"),
        ("U_1", "bottom"),
    ],
    build=[
        "Make the tray with round lower edges, wall 1.0.",
        "Press ten round dishes, cut four notches under the plate, put a bright strip 1.5 behind each.",
        "Cut the socket and switch openings in front and rear.",
    ],
    unknown=["sheet thickness", "how the corners are joined (no seam visible)", "inside of the unit"],
)
P.part(
    "top_plate",
    "Top cover plate",
    "plate",
    dict(w=W, d=D, h=front(1.7, "8.7 px at 5.06 px per mm along the front edge", 0.3)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=top(4.2, "round corners", 0.6),
        edge_r=est(0.5, "upper edge is rounded: a soft light line in A2 and in the tester's photos", 0.3),
        slot_end_r=top(1.45, "both ends of all three fader slots are full half circles"),
        screw_sink_dia=top(6.1, "countersinks of the six top screws"),
    ),
    profile=dict(
        kind="plate",
        c="photo",
        src="TOP",
        tol=0.3,
        base="underside of the plate, 85.8 above the desk",
        inset=[[0, 0], [0, 1.2], [0.15, 1.55], [0.5, 1.7]],
    ),
    material="sheet steel (est), painted",
    colour=PLATE,
    finish="off-white, half gloss",
    detail=[
        "One single plate from edge to edge: there are no separate fader plates. All three fader slots are cut into it and their cut edges are painted white.",
        "The slot ends are half circles (r 1.45).",
        "The print keeps about 0.3 away from the edge of the crossfader slot.",
    ],
    refs=[
        ("TOP", "outline, openings and print"),
        ("B_HALF", "front half at 8 px per mm"),
        ("B_XF", "cut edges of the slots and gloss"),
        ("A2", "front edge"),
    ],
    build=[
        "Cut the outline with r 4.2 corners, 1.7 thick, upper edge rounded 0.5.",
        "Cut 12 knob holes 17.6, 3 small holes 7.6, 13 light holes, 5 key openings, 3 switch slots and 3 fader slots with round ends.",
        "Countersink six screw holes.",
        "Then print.",
    ],
    unknown=["brackets below the plate that take the wall screws"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=photo(15.0, "U_1+FRONT", "14.5 in the straight pictures, 15.5 to 16.5 from below", 0.9), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", c="photo", src="FRONT", tol=0.8, base="the desk", rz=[[6.9, 0], [7.35, 0.35], [7.5, 0.8], [7.5, 3.2]]
    ),
    material="rubber",
    colour="#17181a",
    finish="matt black",
    refs=[
        ("U_1", "places and size from below"),
        ("U_3", "the same, seen at an angle"),
        ("FRONT", "both front feet under the case"),
    ],
    build=["Short cylinder with a rounded sole."],
    unknown=["glued or screwed: no screw is visible"],
)


def screw(id, name, dia, h, rz, c_len, c_w, src, refs, how, tol=0.2, dims=None, colour="#8d8c86", unknown=(), **kw):
    P.part(
        id,
        name,
        "screw",
        dict(dia=photo(dia, src, how, tol), h=h),
        look=dict(type="screw", style="cross"),
        dims=dict(
            cross_w=photo(c_len, src, "length of the cross", 0.4),
            cross_arm_w=photo(c_w, src, "width of its arms", 0.2),
            **(dims or {}),
        ),
        profile=dict(
            kind="revolve",
            c="photo",
            src=src,
            tol=0.3,
            base="the seat of the head",
            rz=rz,
            solids=[dict(rz=rz, metal=True)] + cross(c_len, c_w, rz[-1][1], 0.9, 20),
        ),
        material="steel, dark nickel plated (est)",
        colour=colour,
        finish="dark bright metal",
        refs=refs,
        build=["Turn the head, cut the cross 0.9 deep."],
        unknown=["thread size and length (hidden)", *unknown],
        **kw,
    )


screw(
    "screw_top",
    "Countersunk screw of the top plate",
    6.0,
    est(1.2, "flush head in a countersink; its seat is hidden", 0.4),
    [[0, 0], [1.6, 0], [2.95, 1.1], [3.0, 1.2], [0, 1.2]],
    3.4,
    0.9,
    "TOP",
    [("TOP", "all six"), ("B_XF", "front left and front right"), ("B_MID", "one beside CF REVERSE")],
    "flat head",
    dims=dict(opening_dia=top(6.1, "countersink at the surface")),
)
screw(
    "screw_wall",
    "Pan head screw with a collar, in a dish",
    6.7,
    est(2.2, "domed head on a flat collar, not seen from the side", 0.6),
    [[0, 0], [3.35, 0], [3.35, 0.6], [2.75, 0.7], [2.65, 1.3], [2.1, 1.9], [1.2, 2.15], [0, 2.2]],
    3.3,
    0.9,
    "A2",
    [
        ("A2", "both in front"),
        ("B_SOCK", "one at the rear"),
        ("E_R", "three at the right end"),
        ("E_L", "three at the left end"),
        ("B_XF", "front and right end close up"),
    ],
    "dark collar",
    0.4,
    dims=dict(head_dia=ang(5.3, "domed part", 0.4)),
)
screw(
    "screw_panel",
    "Small pan head screw",
    5.05,
    ang(1.5, "highlight on the head lies 1.4 in front of the wall", 0.5),
    [[0, 0], [2.52, 0], [2.52, 0.4], [2.2, 1.0], [1.4, 1.4], [0, 1.5]],
    3.0,
    0.85,
    "B_SOCK",
    [
        ("B_SOCK", "beside the RCA sockets"),
        ("FRONT", "beside the CUE / MIX / MASTER switch"),
        ("A2", "the same from above"),
        ("U_2", "two on the bottom"),
    ],
    "round head at 17.4 px per mm",
    0.2,
)

# ---- 4. knobs ------------------------------------------------------------------------------------------------------------------
KH, PH = 16.1, 16.5
STEM = [[6.75, 1.7], [6.55, 2.6], [6.2, 8.0], [5.9, 15.6], [5.65, KH]]
P.part(
    "knob",
    "Rotary knob, the same for all twelve",
    "knob",
    dict(
        dia=knob(16.0, "base ring inside its 17.6 hole", 0.3),
        h=photo(PH, "B_MID+B_KNOB", "top of the orange pointer; six readings between 14.9 and 17.4", 0.8),
    ),
    look=dict(type="knob", style="knob_pointer", cap_color=TAUPE, body_color=TAUPE),
    dims=dict(
        opening_dia=top(17.62, "hole in the plate, twelve holes within 0.05"),
        cap_h=photo(KH, "B_MID", "flat top", 0.8),
        cap_dia=knob(11.5, "flat top across the ribs", 0.4),
        stem_foot_dia=knob(13.5, "above the ring", 0.4),
        ring_top_h=est(1.5, "the ring stands a little above the plate in the close-ups; not measured", 0.6),
        pointer_w=knob(1.28, "orange bar", 0.2),
        pointer_len=knob(5.4, "from the edge almost to the middle", 0.4),
        pointer_rises=est(0.4, "it stands above the flat top; shadow line only", 0.2),
        flute_pitch_deg=knob(22.5, "groove ends seen every 22.5 degrees: 16 places, 15 grooves and the pointer", 1.5),
        flute_w=knob(1.5, "groove at its lower end", 0.3),
        flute_foot_h=est(2.4, "round lower ends just above the ring", 0.6),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="B_KNOB",
        tol=0.5,
        base="the top face",
        rz=[[7.7, -2.5], [8.0, -2.3], [8.0, 0.9], [7.75, 1.35], [7.2, 1.5], *STEM],
        solids=[
            dict(rz=[[0, 1.0], [6.75, 1.0], *STEM, [0, KH]]),
            *grooves([22.5 * i for i in range(1, 16)], 1.5, 7.15, 2.6, 6.3, 15.6, 2.4, KH + 1),
            dict(rz=[[0, -2.5], [7.7, -2.5], [8.0, -2.3], [8.0, 0.9], [7.75, 1.35], [7.2, 1.5], [6.7, 1.7], [0, 1.7]]),
            dict(cyl=[17.5, 0.3], at=[0, 0, -5.0], colour="#050505"),
            dict(
                pts=[
                    [-0.45, KH - 0.6],
                    [-0.45, PH - 0.1],
                    [-0.6, PH],
                    [-5.4, PH],
                    [-5.95, PH - 0.35],
                    [-6.85, 2.0],
                    [-5.8, 2.0],
                    [-5.0, KH - 0.8],
                ],
                d=1.28,
                turn=90,
                colour="#f0843f",
                round=0.15,
            ),
        ],
    ),
    material="plastic",
    colour=f"{TAUPE}; pointer #f0843f",
    finish="taupe grey, satin with a fine grain on the flat top; orange raised pointer",
    detail=[
        "15 round grooves with round lower ends; the 16th place carries the orange pointer, which runs over the edge and down to the ring.",
        "The rim of the flat top is scalloped by the grooves.",
        "A wide smooth ring at the foot stands in the hole with a dark gap of 0.8 all round.",
        "The black disc 5 mm below the plate only stands for the dark inside; it is no real piece.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=top(300, "end ticks at 150 degrees left and right of the rear edge", 2)),
    mount="pushed on the shaft of a rotary control (hidden)",
    refs=[
        ("B_KNOB", "shape, grooves and pointer"),
        ("B_MID", "eight more, with the pointer from the side"),
        ("TOP", "plan of all twelve"),
        ("E_R", "side outline"),
    ],
    build=[
        "Turn the ring and the leaning stem.",
        "Cut 15 round grooves, cutter 1.5, every 22.5 degrees, none under the pointer.",
        "Add the orange pointer with its leg down the side.",
    ],
    unknown=["bore for the shaft", "exact height of the ring"],
)
MH = 4.6
P.part(
    "knob_mini",
    "Small black knob of the curve controls",
    "knob",
    dict(dia=photo(6.4, "B_KEY", "foot inside its 7.6 hole", 0.4), h=photo(MH, "B_KEY", "flat top; readings 3.5 to 5.1", 0.9)),
    look=dict(type="knob", style="knob_small_slot", cap_color="#1b1c1f", body_color="#141517"),
    dims=dict(
        opening_dia=top(7.58, "hole in the plate"),
        cap_dia=photo(5.8, "B_KEY", "flat top", 0.3),
        slot_w=photo(1.1, "B_KEY", "slot in the top", 0.2),
        slot_len=photo(4.4, "B_KEY", "from the rim over the middle", 0.4),
        slot_depth=est(1.0, "dark inside", 0.4),
        flute_count=est(18, "fine grooves, about seven visible on the front half", 3),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="B_KEY",
        tol=0.5,
        base="the top face",
        rz=[[3.2, -4.0], [3.2, 0.5], [2.95, MH - 0.3], [2.75, MH]],
        solids=[
            dict(rz=[[0, -4.0], [3.2, -4.0], [3.2, 0.5], [2.95, MH - 0.3], [2.75, MH], [0, MH]]),
            *[dict(cyl=[0.5, 12], at=[*pol(3.3, 20 * i), -5], cut=True) for i in range(18)],
            dict(box=[1.1, 4.4, 2.0], at=[0, -0.8, MH - 1.0], cut=True),
            dict(cyl=[7.5, 0.3], at=[0, 0, -5.0], colour="#050505"),
        ],
    ),
    material="plastic",
    colour="#17181b",
    finish="black, satin",
    detail=[
        "A slot runs from the rim over the middle: it shows the setting and takes a screwdriver.",
        "Fine grooves round the side.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=est(300, "usual range; three dots at 0, 150 and 210 degrees round CF CURVE", 20)
    ),
    refs=[("B_KEY", "CH2 CURVE close up"), ("B_MID", "CF CURVE close up"), ("TOP", "plan of all three")],
    build=["Turn the body, cut 18 fine grooves and the slot."],
    unknown=["exact number of grooves"],
)

# ---- 5. switches, keys, faders, lights --------------------------------------------------------------------------------------------
LX, LZ = -2.25, 4.6


def pin_switch(id, name, positions, dx, note, src, refs, w, d, h, base):
    P.part(
        id,
        name,
        "switch",
        dict(w=w, d=d, h=h) if base == "the top face" else dict(w=w, hgt=d, protrude=h),
        look=dict(
            type="switch",
            style="slide",
            shape="slide",
            positions=positions,
            slider=dict(w=5.0, d=5.0, x=dx),
            frame=dict(w=plain(w), d=plain(d)),
        ),
        dims=dict(
            pin_dia=photo(4.95, src, "round metal pin", 0.25),
            pin_chamfer=photo(0.35, "B_MID", "polished edge round the flat end", 0.15),
            slot_end_r=photo(3.2, src, "half round ends of the opening", 0.15),
            shutter_depth=est(2.6, "black inside right below the plate", 0.8),
            **(
                dict(opening_w=w, opening_d=d, opening_corner_r=top(3.19, "half round ends", 0.1))
                if base == "the top face"
                else {}
            ),
        ),
        profile=dict(
            kind="lever",
            c="photo",
            src=src,
            tol=0.5,
            base=base,
            solids=[
                dict(
                    rz=[[0, -2.6], [2.48, -2.6], [2.48, float(h) - 0.35], [2.13, float(h)], [0, float(h)]],
                    at=[dx, 0, 0],
                    metal=True,
                    colour="#d4d6da",
                ),
                dict(box=[13.0, 8.4, 0.4], r=2.0, at=[0, 0, -3.0], colour="#060606"),
            ],
        ),
        material="turned aluminium pin (est), black slide behind the opening",
        colour="#d4d6da",
        finish="bright metal, end face turned with fine rings",
        detail=[note, "Round pin with a narrow polished chamfer, matt side."],
        motion=dict(
            kind="slide", axis="x", travel_mm=est(4.5, "opening 10.2 long minus the 5.0 pin and a small gap at each end", 0.6)
        ),
        refs=refs,
        build=["Cut a stadium-shaped opening.", "Bright round pin with a 0.35 chamfer, black behind it."],
        unknown=["switch body behind the plate"],
    )


pin_switch(
    "switch_3",
    "Input selector with a round pin, three positions",
    3,
    LX,
    "Three positions: PH/LN left, DVS in the middle, CD right. Shown at PH/LN.",
    "TOP",
    [("TOP", "both"), ("B_MID", "the same pin at the PFL switch"), ("B_HERO", "from the side")],
    top(10.15, "opening"),
    top(6.39, "opening"),
    photo(LZ, "A1+B_MID", "4.1 to 6.8 on B_MID; the same pin at the front stands 4.4 out", 1.2),
    "the top face",
)
pin_switch(
    "switch_2",
    "PFL / MASTER switch with a round pin, two positions",
    2,
    -LX,
    "Two positions: PFL left, MASTER right. Shown at MASTER.",
    "TOP",
    [("B_MID", "close-up"), ("TOP", "plan"), ("A2", "from the front")],
    top(10.15, "opening"),
    top(6.39, "opening"),
    photo(LZ, "A1+B_MID", "4.1 to 6.8 on B_MID; the same pin at the front stands 4.4 out", 1.2),
    "the top face",
)
pin_switch(
    "switch_front",
    "CUE / MIX / MASTER switch in the front wall",
    3,
    -2.6,
    "Three positions: CUE left, MIX in the middle, MASTER right. Shown at CUE.",
    "FRONT",
    [("FRONT", "straight on"), ("A2", "the pin from above"), ("A1", "the pin from the side")],
    front(10.4, "opening, x 144.4 to 154.7"),
    front(6.4, "opening, z 25.6 to 32.1"),
    ang(4.4, "end of the pin at y 300.0", 0.6),
    "the front wall",
)

ARCH = [[-3.7, 4.0], [-3.55, 4.35], [-2.8, 4.65], [-1.5, 4.92], [0, 5.0]]
for id, name, lit in (("key", "REVERSE or CUE key with a red light", "#ff2a1a"),):
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(15.6, "TOP+B_KEY", "key inside its opening", 0.3),
            d=photo(7.4, "TOP+B_KEY", "key inside its opening", 0.3),
            h=ang(5.0, "crest of the arched top", 0.7),
        ),
        look=dict(type="button", style="rect", light=lit, cap_color=BLACK),
        dims=dict(
            opening_w=top(16.48, "opening"),
            opening_d=top(8.39, "opening"),
            opening_corner_r=est(0.4, "nearly sharp corners", 0.2),
            edge_h=ang(4.2, "long front and rear edges", 0.7),
            light_dia=photo(2.0, "TOP", "round light below the surface", 0.3),
            light_x=top(-4.8, "light left of the middle"),
        ),
        profile=dict(
            kind="key",
            c="photo",
            src="B_KEY",
            tol=0.5,
            base="the top face",
            solids=[
                dict(
                    side=[[-3.7, -4.0], *[list(q) for q in ARCH], *[[-y, z] for y, z in ARCH[-2::-1]], [3.7, -4.0]],
                    w=15.6,
                    round=0.25,
                ),
                dict(cyl=[2.0, 0.08], at=[-4.8, 0, 4.95], colour="#5a5d66", alpha=0.6),
                dict(box=[16.4, 8.3, 0.3], at=[0, 0, -5.0], colour="#050505"),
            ],
        ),
        material="smoked plastic (est)",
        colour=BLACK,
        finish="black, high gloss",
        light=dict(
            colour=lit,
            where="round dot, 2.0 wide, 4.8 left of the middle",
            off=photo(0, "TOP", "a faint grey dot under the gloss when it is off", 0),
        ),
        detail=[
            "The top is arched from front to rear and straight from left to right.",
            "Lit photos show a small red dot at the left.",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "a push key, not measured", 0.7)),
        refs=[("B_KEY", "shape and gloss"), ("TOP", "places and light dot"), ("LIT", "the red dot lit"), ("A2", "height")],
        build=["Pull the arched end outline 15.6 long, edges 0.25.", "Put the light dot just below the gloss."],
        unknown=["does it latch"],
    )

CAP_W = [[-10.3, 2.3], [-10.3, 2.9], [-9.95, 16.75], [-9.8, 16.9]]
CAP_D = [[-4.9, 2.3], [-4.85, 2.7], [-3.75, 13.5], [-3.35, 15.5], [-2.6, 16.6], [-1.6, 16.9]]
inner = lambda L, q: [[x + q, z - q] for x, z in L]
P.part(
    "fader_cap",
    "Fader cap, the same on both channel faders and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=ang(20.6, "long side at the foot", 0.5),
            d=ang(9.8, "short side at the foot", 0.5),
            h=ang(16.9, "top of the cap, gap below it included (16.6 to 17.6)", 0.8),
            color=TAUPE,
            finish="satin taupe",
            shape="flat",
            line=True,
            line_color="#ef5a36",
        )
    ),
    look=dict(type="channel_fader", style="channel_fader", shape="slot"),
    dims=dict(
        foot_h=ang(2.3, "lower edge above the plate (1.6 to 2.7)", 0.6),
        top_w=ang(19.9, "long side near the top", 0.5),
        top_d=ang(6.6, "short side where the round top begins", 0.6),
        top_edge_r=est(2.0, "round shoulders along both long sides, seen on the crossfader close-up", 0.6),
        line_w=photo(1.0, "TOP+B_XF", "orange line, slightly sunk", 0.2),
        stem_w=ang(3.6, "dark lever seen under the cap", 0.6),
    ),
    profile=dict(
        kind="cap",
        c="photo",
        src="B_XF",
        tol=0.5,
        base="the top face",
        wide=mirror_pts(CAP_W),
        narrow=mirror_pts(CAP_D),
        solids=[
            dict(pts=mirror_pts(CAP_W), d=14, within=dict(pts=mirror_pts(CAP_D), d=40, turn=90), round=0.3),
            dict(box=[24, 1.0, 20], at=[0, 0, 2.0], cut=True),
            dict(pts=mirror_pts(inner(CAP_W, 0.2)), d=1.02, colour="#ef5a36"),
            dict(box=[3.6, 1.2, 12.0], at=[0, 0, -6.0], colour="#101010"),
        ],
    ),
    material="plastic, two colours",
    colour=f"{TAUPE}; line #ef5a36",
    finish="satin taupe grey with a fine grain; orange line",
    detail=[
        "The orange line runs along the long way over the top and down both short sides.",
        "All four sides lean inward; the long sides end in round shoulders.",
        "On the channel faders the long side runs from left to right. On the crossfader it points toward the player, across its slot.",
    ],
    motion=dict(kind="slide", travel_mm=top(45.3, "11 scale lines, 4.53 apart", 0.4)),
    mount="pushed on the lever of the fader (hidden); the maker names Innofader mini for the crossfader",
    refs=[
        ("B_XF", "crossfader cap close up"),
        ("A2", "all three, heights"),
        ("A1", "all three from the side"),
        ("TOP", "plan"),
        ("B_HALF", "plan of a real unit"),
        ("E_R", "side outline"),
    ],
    build=[
        "Draw it with the long side along x: pull the front outline, keep what the side outline shares.",
        "Cut a 1.0 groove along the long way and fill it with the orange line, 0.2 lower.",
        "For the crossfader turn the same piece by 90 degrees.",
    ],
    unknown=["lever inside the cap"],
)
P.part(
    "slot_strip",
    "Dark strip under a fader slot",
    "strip",
    dict(
        w=est(9.0, "wider than the slot; its edges are hidden", 3),
        d=est(62.0, "longer than the slot; its ends are hidden", 5),
        h=est(0.6, "not seen", 0.4),
    ),
    look=dict(type="strip"),
    dims=dict(below_top=est(2.6, "the white cut edge of the plate shows, black starts right below it", 0.8)),
    profile=dict(kind="strip", c="photo", src="B_XF", tol=0.6, base="its underside", solids=[dict(xy=rr(9, 62, 0.5), h=0.6)]),
    material="dust cover or dark inside",
    colour="#0a0a0a",
    finish="matt black",
    refs=[("B_XF", "crossfader slot"), ("B_HALF", "all three slots")],
    build=["Flat black strip under the plate."],
    unknown=["whether it is a cover or just the dark inside"],
)
LEDC = dict(red=("#7a1414", "#ff2a1a"), yellow=("#8f8a22", "#ffd21a"), green=("#6fae86", "#38e06a"))
for c, (off, on) in LEDC.items():
    P.part(
        f"led_{c}",
        f"Round {c} light of the level indicator" + (" and POWER" if c == "red" else ""),
        "led",
        dict(
            dia=photo(3.0, "B_MID", "round LED in a 3.55 hole, dark crescent at one side", 0.2),
            h=est(0.9, "dome stands a little above the plate in the close-up", 0.4),
        ),
        look=dict(type="led", style="round", light=on),
        dims=dict(opening_dia=top(3.55, "hole in the plate; 3.48 at POWER", 0.15)),
        profile=dict(
            kind="dome",
            c="photo",
            src="B_MID",
            tol=0.4,
            base="the top face",
            rz=[[1.5, -3.0], [1.5, -0.6], [1.3, 0.15], [0.75, 0.75], [0, 0.9]],
        ),
        material="tinted clear plastic LED",
        colour=off,
        finish=f"glossy dome, tinted {c}, seen here unlit",
        light=dict(colour=on, where="the whole dome"),
        refs=[("B_MID", "ten of twelve, unlit"), ("TOP", "places"), ("LIT", "POWER lit")],
        build=["Dome of a 3 mm LED, foot below the plate."],
        unknown=["colour of the lit yellow and green lights: only POWER was seen lit"],
    )


# ---- 6. sockets ----------------------------------------------------------------------------------------------------------------
# on a wall: x to the right as you look at it, y down, z out of the wall
def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=rear(11.5, "black flange, 16 discs"),
            protrude=photo(7.0, "TOP+E_L", "seen just behind the plate edge from above; about 8 in the end photo", 1.2),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_dia=sock(8.6, "metal barrel at its front end"),
            step_dia=sock(9.6, "black collar at the foot of the barrel", 0.5),
            insert_dia=sock(6.1, "coloured insert"),
            hole_dia=sock(3.45, "centre hole"),
            flange_h=est(1.2, "thickness of the black flange, not seen from the side", 0.5),
            rim_r=sock(0.6, "round front edge of the barrel", 0.2),
        ),
        profile=dict(
            kind="socket",
            c="photo",
            src="B_SOCK",
            tol=0.4,
            base="the rear wall",
            solids=[
                dict(
                    rz=[[1.72, 1.4], [3.05, 1.4], [3.05, 6.3], [2.7, 6.55], [1.9, 6.5], [1.72, 6.3], [1.72, 1.4]], colour=colour
                ),  # first: the Blender check tints the first solid red or white
                dict(
                    rz=[[0, 0], [5.75, 0], [5.75, 1.0], [5.55, 1.2], [4.8, 1.2], [4.8, 2.4], [4.6, 2.6], [0, 2.6]],
                    colour="#141516",
                ),
                dict(
                    rz=[
                        [0, 1.0],
                        [4.3, 1.0],
                        [4.3, 6.4],
                        [4.1, 6.82],
                        [3.7, 7.0],
                        [3.25, 6.75],
                        [3.05, 6.2],
                        [3.05, 1.4],
                        [0, 1.4],
                    ],
                    metal=True,
                    colour=NICKEL,
                ),
                dict(rz=[[1.62, 1.4], [1.74, 1.4], [1.74, 6.0], [1.62, 6.0], [1.62, 1.4]], colour="#0d0d0d"),
                dict(cyl=[3.4, 0.3], at=[0, 0, 1.4], colour="#0d0d0d"),
            ],
        ),
        material="black plastic flange, nickel plated barrel, plastic insert",
        colour=f"{colour}; barrel {NICKEL}; flange #141516",
        finish="bright metal, glossy insert",
        refs=[
            ("B_SOCK", "sixteen of eighteen, close up"),
            ("REAR", "straight on"),
            ("R_L", "from the left"),
            ("B_REAR", "a real unit"),
        ],
        build=[
            "Black flange disc with a collar.",
            "Metal barrel with a round front edge.",
            "Coloured ring insert, 0.5 inside the mouth.",
        ],
        unknown=["how far it stands out: only seen from above and from the end"],
    )


rca("rca_white", "RCA socket, white (left)", "#efeeea")
rca("rca_red", "RCA socket, red (right)", "#d8382c")
P.part(
    "jack_rear",
    "MASTER socket, 6.35 mm",
    "socket",
    dict(
        dia=sock(14.4, "nut across its corners"),
        protrude=est(
            5.0,
            "hidden below the plate edge from above, so less than 9; the threaded end stands well above the nut in the close-up",
            1.8,
        ),
    ),
    look=dict(type="socket", style="jack_6_35_nickel_hex"),
    dims=dict(
        washer_dia=sock(14.0, "round washer or the turned edge of the nut", 0.4),
        nut_flats=sock(12.5, "across the flats", 0.5),
        sleeve_dia=rear(9.7, "threaded sleeve"),
        hole_dia=rear(7.2, "opening"),
        washer_h=est(0.6, "flat washer, not seen from the side", 0.3),
        nut_h=est(2.4, "usual height of such a nut", 0.6),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="B_SOCK",
        tol=0.4,
        base="the rear wall",
        solids=[
            dict(cyl=[14.0, 0.6], bevel=0.1, metal=True, colour=NICKEL),
            dict(
                xy=hexa(14.4, 10),
                h=2.4,
                at=[0, 0, 0.6],
                metal=True,
                colour="#d2d3d4",
                within=dict(rz=[[0, 0.5], [7.25, 0.5], [7.25, 2.1], [6.2, 3.0], [0, 3.0]]),
            ),
            dict(cyl=[9.2, 30], at=[0, 0, -15], cut=True),
            dict(
                rz=[[3.6, -10], [4.7, -10], [4.7, 4.6], [4.4, 5.0], [4.0, 5.0], [3.6, 4.5], [3.6, -10]],
                metal=True,
                colour="#dcdddd",
            ),
            dict(cyl=[7.2, 0.3], at=[0, 0, -9.8], colour="#0c0d0d"),
        ],
    ),
    material="nickel plated metal",
    colour=NICKEL,
    finish="bright metal",
    refs=[("B_SOCK", "both, close up"), ("R_C", "one from the left"), ("REAR", "straight on")],
    build=["Washer, chamfered hexagon nut, bright sleeve, dark hole."],
    unknown=["heights of nut and sleeve"],
)
P.part(
    "jack_front",
    "MIC or PHONES socket, 6.35 mm",
    "socket",
    dict(dia=ang(15.9, "round washer", 0.4), protrude=ang(6.9, "end faces at y 301.6 and 303.4", 1.0)),
    look=dict(type="socket", style="jack_6_35_black_hex"),
    dims=dict(
        nut_corners=ang(15.7, "across the corners", 0.4),
        nut_flats=ang(13.6, "across the flats", 0.4),
        thread_dia=ang(11.8, "black threaded body", 0.4),
        nose_dia=ang(9.3, "black end", 0.3),
        ring_dia=ang(8.7, "bright cone", 0.3),
        hole_dia=ang(6.35, "opening", 0.25),
        washer_h=est(0.6, "flat washer", 0.3),
        nut_h=est(2.3, "read off the angled picture, not solved", 0.6),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="A2",
        tol=0.5,
        base="the front wall",
        solids=[
            dict(cyl=[15.9, 0.6], bevel=0.1, metal=True, colour="#c9cac8"),
            dict(xy=hexa(15.7, 30), h=2.3, at=[0, 0, 0.6], metal=True, colour="#bdb9b0"),
            dict(cyl=[8.7, 30], at=[0, 0, -15], cut=True),
            dict(
                rz=[[4.3, 1.0], [5.9, 1.0], [5.9, 3.6], [5.6, 4.0], [4.65, 4.3], [4.65, 6.6], [4.4, 6.9], [4.3, 6.9], [4.3, 1.0]],
                colour="#141416",
            ),
            dict(
                rz=[[3.18, 4.7], [4.36, 4.7], [4.36, 6.88], [4.2, 6.88], [3.18, 5.7], [3.18, 4.7]], metal=True, colour="#e3e3e0"
            ),
            dict(rz=[[3.2, -10], [4.32, -10], [4.32, 4.75], [3.2, 4.75], [3.2, -10]], colour="#121213"),
            dict(cyl=[6.3, 0.3], at=[0, 0, -9.8], colour="#0b0b0b"),
        ],
    ),
    material="black plastic body, nickel plated nut, washer and mouth",
    colour="#141416; metal #c9cac8",
    finish="satin black, bright metal",
    refs=[("A2", "both from above"), ("A1", "both from the side"), ("FRONT", "straight on"), ("B_XF", "MIC on a real unit")],
    build=[
        "Round washer, plain hexagon nut, stepped black body, bright cone in its mouth.",
        "One corner of the nut points up at MIC; at PHONES a flat lies on top.",
    ],
    unknown=["depth of the opening"],
)
P.part(
    "jack_mini",
    "PHONES socket, 3.5 mm",
    "socket",
    dict(dia=ang(7.6, "black body", 0.3), protrude=ang(2.4, "face at y 297.5 to 298.1", 0.6)),
    look=dict(type="socket", style="jack_3_5_black"),
    dims=dict(hole_dia=ang(3.6, "opening", 0.3), edge=ang(0.5, "round edge of the face", 0.2)),
    profile=dict(
        kind="socket",
        c="photo",
        src="A2",
        tol=0.4,
        base="the front wall",
        solids=[
            dict(
                rz=[
                    [0, -8],
                    [3.0, -8],
                    [3.0, 0],
                    [3.8, 0],
                    [3.8, 1.7],
                    [3.55, 2.2],
                    [3.1, 2.4],
                    [1.8, 2.4],
                    [1.8, -7.6],
                    [0, -7.6],
                ],
                colour="#1c1d20",
            )
        ],
    ),
    material="plastic",
    colour="#1c1d20",
    finish="satin black",
    refs=[("A2", "from above"), ("A1", "from the side"), ("FRONT", "straight on")],
    build=["Short round body with a rounded edge and a 3.6 hole."],
)
P.part(
    "gnd_terminal",
    "Ground terminal",
    "terminal",
    dict(dia=sock(8.3, "knurled nut"), protrude=photo(10.1, "E_L+TOP", "9.5 to 10.6 behind the rear wall", 1.0)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        inner_ring_dia=sock(4.1, "ring in the end face"),
        chamfer=sock(0.7, "polished edge", 0.3),
        neck_from=photo(2.0, "E_L", "dark gap between the wall and the nut", 0.8),
        neck_to=photo(4.3, "E_L", "the same", 0.8),
    ),
    profile=dict(
        kind="revolve",
        c="photo",
        src="B_SOCK",
        tol=0.5,
        base="the rear wall",
        rz=[[3.6, 0], [3.6, 2.0], [2.3, 2.0], [2.3, 4.3], [4.0, 4.3], [4.15, 4.6], [4.15, 9.4], [3.45, 10.1]],
        solids=[
            dict(rz=[[0, 0], [3.6, 0], [3.6, 2.0], [2.3, 2.0], [2.3, 4.6], [0, 4.6]], metal=True, colour="#b9babb"),
            dict(
                xy=[
                    [
                        round((4.15 if i % 2 else 3.98) * math.cos(math.pi * i / 40), 3),
                        round((4.15 if i % 2 else 3.98) * math.sin(math.pi * i / 40), 3),
                    ]
                    for i in range(80)
                ],
                h=5.0,
                at=[0, 0, 4.4],
                metal=True,
                colour="#d6d7d7",
            ),
            dict(rz=[[0, 9.35], [4.1, 9.35], [3.45, 10.1], [2.05, 10.1], [2.0, 9.95], [0, 9.95]], metal=True, colour="#dedfdf"),
        ],
    ),
    material="nickel plated metal",
    colour="#d6d7d7",
    finish="bright metal, fine knurl on the side, polished chamfer",
    motion=dict(kind="rotate", axis="out", range_deg=est(720, "a nut on a thread", 360)),
    refs=[
        ("B_SOCK", "both, close up"),
        ("E_L", "from the end: neck and head"),
        ("TOP", "behind the plate edge"),
        ("REAR", "straight on"),
    ],
    build=["Foot, thin neck, knurled head with a chamfer and a small round in its end."],
    unknown=["number of the knurls (40 taken)", "exact shape of the neck"],
)
P.part(
    "switch_lnph",
    "LN / PH slide switch",
    "switch",
    dict(
        w=rear(5.1, "opening"),
        hgt=rear(10.0, "opening"),
        protrude=photo(4.0, "E_L", "black lever seen behind the rear wall", 1.2),
    ),
    look=dict(
        type="switch", style="slide", shape="slide", positions=2, slider=dict(w=4.2, d=5.5, y=-1.9), frame=dict(w=5.1, d=10.0)
    ),
    dims=dict(
        lever_w=sock(4.2, "ribbed lever"),
        lever_hgt=sock(5.5, "ribbed lever", 0.4),
        rib_count=sock(4, "cross ribs", 1),
        rib_depth=est(0.4, "shadow lines only", 0.2),
    ),
    profile=dict(
        kind="lever",
        c="photo",
        src="B_SOCK",
        tol=0.5,
        base="the rear wall",
        solids=[
            dict(box=[7.5, 12.5, 0.4], at=[0, 0, -2.4], colour="#070707"),
            dict(box=[4.2, 5.5, 6.2], at=[0, -1.9, -2.2], bevel=0.4, colour="#232426"),
            *[dict(box=[5.0, 0.45, 2.0], at=[0, round(-1.9 + q, 2), 3.6], cut=True) for q in (-1.65, -0.55, 0.55, 1.65)],
        ],
    ),
    material="plastic",
    colour="#232426",
    finish="satin black",
    detail=["Up: LN, down: PH. Shown at LN.", "Four grooves run across the lever."],
    motion=dict(kind="slide", axis="y", travel_mm=rear(3.8, "lever 5.5 in a 10.0 opening, seen at both ends", 0.7)),
    refs=[("B_SOCK", "both, one up and one down"), ("REAR", "straight on")],
    build=["Upright opening, black inside.", "Lever block with four cross grooves."],
    unknown=["how far the lever stands out"],
)
P.part(
    "rocker",
    "Power rocker switch",
    "switch",
    dict(
        w=rear(15.0, "frame"),
        hgt=rear(21.0, "frame"),
        protrude=photo(5.0, "E_R", "tip of the rocker behind the rear wall, seen from the end", 1.5),
    ),
    look=dict(type="switch", style="rocker", shape="rocker", positions=2),
    dims=dict(
        rocker_w=rear(10.6, "rocker"),
        rocker_hgt=rear(15.7, "rocker"),
        frame_h=est(1.8, "not seen from the side", 0.6),
        mark_hgt=rear(2.9, "white upright line on the upper half"),
        mark_w=rear(0.8, "the same", 0.2),
    ),
    profile=dict(
        kind="rocker",
        c="photo",
        src="REAR",
        tol=0.4,
        base="the rear wall",
        solids=[
            dict(box=[15.0, 21.0, 1.8], r=0.6, bevel=0.4, colour="#1c1d21"),
            dict(box=[10.8, 15.9, 8.0], at=[0, 0, -4.0], cut=True),
            dict(
                side=[[-7.8, -4.0], [-7.8, 1.0], [-0.5, 2.4], [7.2, 5.0], [7.8, 4.7], [7.8, -4.0]],
                w=10.6,
                round=0.2,
                colour="#24252a",
            ),
            dict(side=[[-3.05, 1.8], [-3.05, 1.97], [-0.5, 2.46], [-0.15, 2.58], [-0.15, 2.2]], w=0.8, colour="#f2f2f2"),
        ],
    ),
    material="plastic",
    colour="#1c1d21",
    finish="satin black",
    detail=["ON is above, OFF below. Shown pressed at its upper half.", "A white upright line marks ON."],
    motion=dict(kind="press", axis="z", travel_mm=est(4.0, "rocker, not measured", 1.5)),
    refs=[("REAR", "straight on"), ("R_C", "close-up"), ("R_L", "close-up"), ("E_R", "from the end")],
    build=["Frame with a window, rocker with two leaning halves."],
    unknown=["angle of the rocker"],
)
P.part(
    "ac_inlet",
    "AC inlet with fuse drawer",
    "socket",
    dict(
        w=rear(30.8, "flange"),
        hgt=rear(33.0, "flange"),
        protrude=est(3.0, "thickness of the flange, not seen from the side", 1.0),
    ),
    look=dict(type="socket", style="iec_c14_fused"),
    dims=dict(
        corner_r=rear(3.0, "round corners of the flange", 0.5),
        mouth_w=rear(24.8, "opening"),
        mouth_hgt=rear(16.4, "opening"),
        mouth_corner_cut=rear(5.0, "two slanted upper corners", 0.5),
        drawer_w=rear(24.6, "fuse drawer"),
        drawer_hgt=rear(9.4, "its lower part"),
        pin_w=rear(1.3, "bright end of a blade", 0.3),
        pin_hgt=rear(2.7, "the same", 0.4),
        pin_spacing=rear(14.1, "left and right blade"),
        depth=est(16.0, "dark room behind the opening, not measured", 3),
    ),
    profile=dict(
        kind="socket",
        c="photo",
        src="REAR",
        tol=0.4,
        base="the rear wall",
        solids=[
            dict(box=[30.8, 33.0, 3.0], r=3.0, bevel=0.7, colour="#1d1e22"),
            dict(box=[27.0, 28.0, 16.5], at=[0, 0, -16.4], colour="#17181b"),
            dict(
                xy=[[-12.4, 2.7], [-12.4, -8.3], [-7.4, -13.7], [7.4, -13.7], [12.4, -8.3], [12.4, 2.7]],
                h=20,
                at=[0, 0, -15.0],
                cut=True,
            ),
            dict(
                xy=[[-12.4, 4.7], [-5.0, 4.7], [-5.0, 2.95], [5.0, 2.95], [5.0, 4.7], [12.4, 4.7], [12.4, 13.8], [-12.4, 13.8]],
                holes=[
                    [[-12.1, 5.0], [-4.7, 5.0], [-4.7, 3.2], [4.7, 3.2], [4.7, 5.0], [12.1, 5.0], [12.1, 13.5], [-12.1, 13.5]]
                ],
                h=2.0,
                at=[0, 0, 2.6],
                cut=True,
            ),
            *[
                dict(box=[1.3, 2.7, 12.0], at=[x, y, -15.0], metal=True, colour="#d9dadb")
                for x, y in ((-7.1, -3.9), (7.0, -3.9), (0, -8.0))
            ],
        ],
    ),
    standard="IEC 60320 C14 with fuse drawer",
    material="plastic, nickel plated blades",
    colour="#1d1e22",
    finish="satin black, fine grain",
    detail=["A shallow joint shows the fuse drawer below the opening; a fuse sign and small raised letters are moulded on it."],
    refs=[("REAR", "straight on"), ("R_C", "close-up"), ("R_L", "close-up")],
    build=[
        "Flange with round corners.",
        "Mains opening with two slanted upper corners and three blades.",
        "Joint line of the drawer 0.4 deep.",
    ],
    unknown=["thickness of the flange", "length of the blades"],
)

# ---- 7. places -------------------------------------------------------------------------------------------------------------------
P.place(
    "case",
    "body",
    front(CX, "middle of the case"),
    est(CY, "middle between front wall and rear wall", 0.6),
    FOOT,
    note="x and y = middle of the case; the outlines of this piece count from there",
)
P.place("top_plate", "cover", W / 2, D / 2, H - 1.7, parent="body")
for y, q in ((271.0, "front"), (27.4, "rear")):
    for x, s in ((29.0, "left"), (195.0, "right")):
        P.place(
            "foot",
            f"foot_{q}_{s}",
            photo(x, "U_1+FRONT", "28 from below, 29 to 30 in the straight pictures", 1.2),
            photo(y, "U_1", "underside laid flat on the case outline", 1.0),
            0.0,
            parent="body",
        )
SCREWS = [(16.98, 16.82), (207.02, 16.8), (90.32, 152.6), (133.64, 152.56), (16.83, 281.29), (207.01, 281.22)]
for i, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "screw_top",
        f"screw_top_{i}",
        top(x, "middle of the head"),
        top(y, "middle of the head"),
        H - 1.2,
        parent="cover",
        face="top",
    )
for x, s in zip(WALL_SCREWS, ("left", "right")):
    P.place(
        "screw_wall",
        f"screw_front_{s}",
        front(x, "middle of the head"),
        FYn - 1.0,
        front(74.6, "middle of the head", 0.7),
        parent="body",
        face="front",
    )
    P.place(
        "screw_wall",
        f"screw_rear_{s}",
        rear(x, "middle of the head"),
        RYn + 1.0,
        rear(74.6, "middle of the head", 0.7),
        parent="body",
        face="rear",
    )
for i, y in enumerate(SIDE_Y, 1):
    P.place(
        "screw_wall",
        f"screw_right_{i}",
        X1 - 1.0,
        photo(y, "E_R+E_L", "both end photos, 0.6 to 1.2 apart", 1.0),
        photo(74.6, "E_R+E_L", "12.4 to 13.4 below the top face", 0.8),
        parent="body",
        face="right",
    )
    P.place(
        "screw_wall",
        f"screw_left_{i}",
        X0 + 1.0,
        photo(y, "E_R+E_L", "both end photos, 0.6 to 1.2 apart", 1.0),
        photo(74.6, "E_R+E_L", "12.4 to 13.4 below the top face", 0.8),
        parent="body",
        face="left",
    )
for id, x, z in (
    ("rear_edge", 215.0, 54.6),
    ("booth_1", 126.3, 22.9),
    ("booth_2", 112.2, 22.9),
    ("ch2_dvs", 90.7, 53.4),
    ("ch2_in", 90.6, 22.8),
    ("ch1_dvs", 39.9, 53.4),
    ("ch1_in", 39.9, 22.8),
):
    P.place(
        "screw_panel",
        f"screw_panel_{id}",
        rear(x, "middle of the head"),
        RYn,
        rear(z, "middle of the head"),
        parent="body",
        face="rear",
    )
for id, x in (("left", 134.2), ("right", 164.3)):
    P.place(
        "screw_panel",
        f"screw_switch_{id}",
        front(x, "middle of the head"),
        FYn,
        front(28.8, "middle of the head"),
        parent="body",
        face="front",
    )
for i, (x, y) in enumerate(((152.8, 93.0), (189.5, 193.3)), 1):
    P.place(
        "screw_panel",
        f"screw_bottom_{i}",
        photo(x, "U_1", "underside laid flat", 1.0),
        photo(y, "U_1", "underside laid flat", 1.0),
        FOOT,
        parent="body",
        axis=(0, 0, -1),
        note="points down, out of the bottom",
    )

A_ = 0.2  # the snapped x values lie 0.2 too far left: the mirrored pairs centre on 111.8
KNOBS = [  # id, x, y, name, label, group
    ("mic.level", 28.48, 49.94, "MIC LEVEL", "LEVEL", "MIC", "mic"),
    ("phones.level", 28.36, 95.18, "PHONES LEVEL", "LEVEL", "PHONES", "phones"),
    ("master.level", 195.59, 49.92, "MASTER LEVEL", "LEVEL", "MASTER", "master"),
    ("booth.level", 195.63, 95.18, "BOOTH LEVEL", "LEVEL", "BOOTH", "booth"),
    ("mixer.trim_1", 68.69, 49.86, "TRIM, channel 1", "TRIM", None, "mixer"),
    ("mixer.hi_1", 68.69, 76.06, "HI, channel 1", "HI", None, "mixer"),
    ("mixer.mid_1", 68.70, 102.28, "MID, channel 1", "MID", None, "mixer"),
    ("mixer.low_1", 68.68, 128.40, "LOW, channel 1", "LOW", None, "mixer"),
    ("mixer.trim_2", 155.29, 49.83, "TRIM, channel 2", "TRIM", None, "mixer"),
    ("mixer.hi_2", 155.35, 76.03, "HI, channel 2", "HI", None, "mixer"),
    ("mixer.mid_2", 155.39, 102.26, "MID, channel 2", "MID", None, "mixer"),
    ("mixer.low_2", 155.38, 128.39, "LOW, channel 2", "LOW", None, "mixer"),
]
PRINT_C = {  # middle of each printed scale: the print of this unit lies up to 0.5 beside the holes
    "mic.level": (28.56, 49.75),
    "phones.level": (28.6, 95.08),
    "master.level": (196.05, 49.5),
    "booth.level": (196.1, 94.85),
    "mixer.trim_1": (69.07, 50.1),
    "mixer.hi_1": (69.11, 76.35),
    "mixer.mid_1": (69.17, 102.6),
    "mixer.low_1": (69.17, 128.8),
    "mixer.trim_2": (155.82, 50.0),
    "mixer.hi_2": (155.84, 76.25),
    "mixer.mid_2": (155.92, 102.5),
    "mixer.low_2": (155.95, 128.73),
}
for id, x, y, name, label, group, section in KNOBS:
    level, eq = label == "LEVEL", label in ("HI", "MID", "LOW")
    P.put(
        "knob",
        id,
        (top(x, "middle of the hole", 0.15), top(y, "middle of the hole", 0.15)),
        section,
        name,
        label=label,
        group_label=group,
        angle_deg=0,
        scale=dict(sweep_deg=300, r_mm=11.65, step_deg=30, half_steps=level, centre_block=eq),
    )
    cx, cy = PRINT_C[id]
    marks = [[a, 0.5] for a in range(-150, 151, 30) if a or not eq]
    P.print(
        "printed_ticks",
        [round(cx - 11.65, 2), round(cy - 11.65, 2), round(cx + 11.65, 2), round(cy + 10.1, 2)],
        "TOP",
        centre=[cx, cy],
        r0=8.9,
        r1=11.65,
        marks=marks,
        color=INK,
        note="long ticks; the inner ends reach to the edge of the hole",
    )
    if level:
        P.print(
            "printed_ticks",
            [round(cx - 10.3, 2), round(cy - 10.3, 2), round(cx + 10.3, 2), round(cy + 8, 2)],
            "TOP",
            centre=[cx, cy],
            r0=9.0,
            r1=10.3,
            marks=[[a, 0.45] for a in range(-135, 136, 30)],
            color=INK,
            note="short ticks between them",
        )
    if eq:
        P.print(
            "printed_fill",
            [round(cx - 0.77, 2), round(cy - 11.68, 2), round(cx + 0.77, 2), round(cy - 9.0, 2)],
            "TOP",
            color=INK,
            corner_r=0.02,
            note="block at the middle position",
        )
for id, x, y, name, label in (
    ("mixer.ch1_curve", 28.37, 128.45, "Curve of channel fader 1", "CH1 CURVE"),
    ("mixer.cf_curve", 111.98, 128.39, "Curve of the crossfader", "CF CURVE"),
    ("mixer.ch2_curve", 195.69, 128.39, "Curve of channel fader 2", "CH2 CURVE"),
):
    P.put(
        "knob_mini",
        id,
        (top(x, "middle of the hole", 0.15), top(y, "middle of the hole", 0.15)),
        "mixer",
        name,
        label=label,
        angle_deg=0,
    )
P.put(
    "switch_3",
    "mixer.input_1",
    (top(68.74, "middle of the opening"), top(29.81, "middle of the opening")),
    "mixer",
    "Input selector, channel 1: PH/LN, DVS, CD",
    label="DVS",
    position=0,
)
P.put(
    "switch_3",
    "mixer.input_2",
    (top(155.34, "middle of the opening"), top(29.79, "middle of the opening")),
    "mixer",
    "Input selector, channel 2: PH/LN, DVS, CD",
    label="DVS",
    position=0,
)
P.put(
    "switch_2",
    "mixer.meter_source",
    (top(112.14, "middle of the opening"), top(47.87, "middle of the opening")),
    "mixer",
    "Level indicator shows PFL or MASTER",
    label="PFL",
    position=1,
)
for id, x, y, name, label in (
    ("mixer.reverse_1", 28.39, 152.57, "Reverse of channel fader 1", "CH1 REVERSE"),
    ("mixer.cue_1", 68.65, 152.55, "Headphones CUE, channel 1", "CUE"),
    ("mixer.cf_reverse", 112.0, 152.68, "Reverse of the crossfader", "CF REVERSE"),
    ("mixer.cue_2", 155.42, 152.63, "Headphones CUE, channel 2", "CUE"),
    ("mixer.reverse_2", 195.76, 152.57, "Reverse of channel fader 2", "CH2 REVERSE"),
):
    P.put(
        "key",
        id,
        (top(x, "middle of the opening", 0.15), top(y, "middle of the opening", 0.15)),
        "mixer",
        name,
        label=label,
        corner_r=0.4,
        hole=dict(w=16.48, d=8.39),
    )
# the lines are printed one by one below, so no ticks= here: a scale with ticks would be drawn over them
FA = dict(line_mm=0.4, major_line_mm=0.95, lines=11, major_every=5)
for i, x, y in ((1, 68.64, 209.05), (2, 155.33, 209.09)):
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{i}",
        (
            top(x, "middle of the slot", 0.15),
            ang(231.9, "cap at its front end, middle of the orange line brought down to the plate", 0.7),
        ),
        "mixer",
        f"Channel fader {i}",
        label=str(i),
        slot=dict(x=x, y0=round(y - 28.67, 2), y1=round(y + 28.67, 2), w=2.9),
        orientation="vertical",
        h=16.9,
        travel_mm=45.3,
        function="channel volume",
        scale=dict(FA, x0=round(x - 10.85, 2), x1=round(x + 11.8, 2), y0=186.2, y1=231.5),
    )
    P.place("slot_strip", f"slot_strip_{i}", x, y, H - 2.9, parent="cover")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (top(112.05, "middle of the slot"), top(271.37, "middle of the slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    style="crossfader",
    orientation="horizontal",
    slot=dict(y=271.37, x0=83.57, x1=140.53, w=2.77),
    cap=dict(w=9.8, d=20.6, h=16.9, color=TAUPE, finish="satin taupe", shape="flat", line=True, line_color="#ef5a36"),
    h=16.9,
    travel_mm=45.0,
    mechanism="Innofader mini, contact-free (named on the sticker and by the maker)",
    note="the long side of the cap points toward the player, across the slot; the orange line too",
)
P.place("slot_strip", "slot_strip_x", 112.05, 271.37, H - 2.9, rot=90, parent="cover")
METER = [
    ("CLIP", 65.93, "red"),
    ("+6", 75.02, "yellow"),
    ("+3", 84.10, "green"),
    ("0", 93.18, "green"),
    ("-3", 102.22, "green"),
    ("-6", 111.30, "green"),
]
rows = {"l": [], "r": []}
for label, y, c in METER:
    for s, x in (("l", 104.94), ("r", 119.03)):
        rows[s].append(
            P.place(
                f"led_{c}",
                f"meter_{s}_{label}",
                top(x, "middle of the hole", 0.15),
                top(y, "middle of the hole", 0.15),
                H,
                parent="cover",
            )
            or f"meter_{s}_{label}"
        )
for s, x in (("l", 104.94), ("r", 119.03)):
    P.control_of(
        rows[s],
        f"mixer.level_{s}",
        (x, 88.62),
        "mixer",
        f"Level indicator {s.upper()}",
        "led_meter",
        src="TOP",
        c="photo",
        tol=0.15,
        w=3.55,
        d=48.9,
        h=0.9,
        style="round_leds",
        label=s.upper(),
        leds=dict(
            count=6,
            dia=3.0,
            pitch=9.07,
            y0=65.93,
            columns=[x],
            shape="round",
            colors=[LEDC[c][1] for _, _, c in METER],
            off_colors=[LEDC[c][0] for _, _, c in METER],
            lit=0,
            scale_db=["CLIP", 6, 3, 0, -3, -6],
        ),
    )
P.put(
    "led_red",
    "mixer.power_light",
    (top(112.0, "middle of the hole", 0.15), top(29.72, "middle of the hole", 0.15)),
    "mixer",
    "POWER light",
    label="POWER",
)

RX = dict(face="rear", face_y=RY)
P.put(
    "rocker",
    "rear.power",
    (rear(206.95, "middle of the frame"), rear(28.2, "middle of the frame")),
    "rear",
    "Power on / off",
    label="POWER",
    **RX,
)
P.put(
    "ac_inlet",
    "rear.ac_in",
    (rear(179.0, "middle of the flange"), rear(28.1, "middle of the flange")),
    "rear",
    "AC inlet with fuse",
    label="AC IN",
    **RX,
)
P.put(
    "jack_rear",
    "rear.master_l",
    (rear(143.9, "middle of the nut"), rear(33.4, "middle of the nut")),
    "rear",
    "MASTER L, 6.35 mm",
    label="L",
    group_label="MASTER",
    **RX,
)
P.put(
    "jack_rear",
    "rear.master_r",
    (rear(143.9, "middle of the nut"), rear(15.0, "middle of the nut")),
    "rear",
    "MASTER R, 6.35 mm",
    label="R",
    group_label="MASTER",
    **RX,
)
RCA = [("booth", 119.3, 30.1, 16.0, "BOOTH")]
for n, a, b in ((2, 97.85, 83.7), (1, 47.05, 32.95)):
    RCA += [
        (f"ch{n}_dvs_send", a, 60.35, 46.15, "SEND"),
        (f"ch{n}_dvs_return", b, 60.35, 46.15, "RETURN"),
        (f"ch{n}_cd", a, 30.05, 15.9, "CD"),
        (f"ch{n}_ln_ph", b, 30.05, 15.9, "LN/PH"),
    ]
for id, x, zl, zr, label in RCA:
    P.put(
        "rca_white",
        f"rear.{id}_l",
        (rear(x, "middle of the flange"), rear(zl, "middle of the flange")),
        "rear",
        f"{id.replace('_', ' ').upper()} L",
        label="L",
        group_label=label,
        **RX,
    )
    P.put(
        "rca_red",
        f"rear.{id}_r",
        (rear(x, "middle of the flange"), rear(zr, "middle of the flange")),
        "rear",
        f"{id.replace('_', ' ').upper()} R",
        label="R",
        group_label=label,
        **RX,
    )
for n, x, sx in ((2, 65.5, 65.45), (1, 14.5, 14.95)):
    P.put(
        "gnd_terminal",
        f"rear.gnd_{n}",
        (rear(x, "middle of the end face, moved in by its perspective", 0.6), rear(46.1, "middle of the end face", 0.5)),
        "rear",
        f"Ground terminal, channel {n}",
        label="GND",
        **RX,
    )
    P.put(
        "switch_lnph",
        f"rear.ln_ph_{n}",
        (rear(sx, "middle of the opening"), rear(22.95, "middle of the opening")),
        "rear",
        f"LN / PH switch, channel {n}",
        label="LN",
        position=0,
        **RX,
    )
FX = dict(face="front", face_y=FY)
P.put(
    "jack_front",
    "front.mic",
    (front(41.2, "middle of the washer"), front(28.1, "middle of the washer", 0.5)),
    "front",
    "MIC, 6.35 mm",
    label="MIC",
    **FX,
)
P.put(
    "switch_front",
    "front.cue_mix",
    (front(149.6, "middle of the opening"), front(28.85, "middle of the opening")),
    "front",
    "Headphones source: CUE, MIX, MASTER",
    label="MIX",
    position=0,
    **FX,
)
P.put(
    "jack_front",
    "front.phones_6_35",
    (front(182.7, "middle of the washer"), front(28.1, "middle of the washer", 0.5)),
    "front",
    "PHONES, 6.35 mm",
    label="PHONES",
    **FX,
)
P.put(
    "jack_mini",
    "front.phones_3_5",
    (front(200.9, "middle of the face"), front(28.7, "middle of the face", 0.5)),
    "front",
    "PHONES, 3.5 mm",
    label="PHONES",
    **FX,
)

# ---- 8. printing on the top ----------------------------------------------------------------------------------------------------------
fill = lambda rect, src="TOP", color=INK, **kw: P.print("printed_fill", rect, src, **{**dict(color=color, corner_r=0.02), **kw})
line = lambda pts, wide, src="TOP", color=INK, **kw: P.print(
    "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    src,
    points=pts,
    line_mm=wide,
    color=color,
    **kw,
)
MIN = "\u2212"
for t, *b in (
    ("DVS", 66.57, 22.74, 71.89, 24.8),
    ("DVS", 153.36, 22.65, 158.61, 24.67),
    ("PH/LN", 53.32, 28.52, 62.07, 30.55),
    ("PH/LN", 140.12, 28.39, 148.84, 30.43),
    ("CD", 76.43, 28.5, 80.09, 30.55),
    ("CD", 163.27, 28.36, 166.88, 30.42),
    ("TRIM", 65.77, 35.5, 72.34, 37.54),
    ("TRIM", 152.59, 35.38, 159.07, 37.37),
    ("0", 61.35, 60.1, 62.55, 61.75),
    ("0", 148.03, 60.04, 149.18, 61.66),
    ("10", 75.71, 60.16, 77.91, 61.81),
    ("10", 162.5, 60.02, 164.66, 61.63),
    ("HI", 67.56, 61.05, 70.16, 63.07),
    ("HI", 154.35, 60.95, 156.9, 62.94),
    ("CUT", 57.29, 85.64, 62.09, 87.57),
    ("CUT", 143.88, 85.63, 148.68, 87.57),
    ("BOOST", 75.96, 85.61, 84.25, 87.58),
    ("BOOST", 162.53, 85.61, 170.86, 87.58),
    ("MID", 66.3, 87.55, 71.61, 89.6),
    ("MID", 152.9, 87.45, 158.2, 89.47),
    ("CUT", 57.4, 111.96, 62.25, 113.9),
    ("CUT", 144.0, 111.98, 148.84, 113.9),
    ("BOOST", 76.04, 111.95, 84.4, 113.9),
    ("BOOST", 162.64, 111.95, 171.01, 113.91),
    ("LOW", 66.05, 113.6, 72.44, 115.7),
    ("LOW", 152.84, 113.5, 159.15, 115.53),
    ("CUT", 57.53, 138.09, 62.35, 140.03),
    ("CUT", 144.12, 138.08, 148.94, 140.03),
    ("BOOST", 76.17, 138.08, 84.53, 140.03),
    ("BOOST", 162.78, 138.07, 171.12, 140.02),
    ("POWER", 107.38, 22.71, 117.12, 24.75),
    ("PFL", 100.96, 46.52, 105.27, 48.6),
    ("MASTER", 119.74, 46.48, 130.83, 48.57),
    ("L", 104.79, 59.84, 106.05, 61.9),
    ("R", 118.74, 59.76, 120.22, 61.82),
    ("CLIP", 110.31, 64.67, 114.65, 66.34),
    ("+6", 111.19, 73.74, 113.88, 75.38),
    ("+3", 111.19, 82.85, 113.82, 84.51),
    ("0", 111.91, 91.94, 113.08, 93.56),
    (MIN + "3", 111.22, 100.98, 113.87, 102.64),
    (MIN + "6", 111.19, 110.08, 113.97, 111.72),
    ("CH1 CURVE", 21.12, 120.44, 36.18, 122.55),
    ("CH2 CURVE", 188.56, 120.38, 203.34, 122.45),
    ("CF CURVE", 106.63, 138.71, 118.25, 140.63),
    ("0", 20.68, 59.75, 21.83, 61.39),
    ("LEVEL", 25.06, 60.15, 32.04, 61.98),
    ("10", 35.14, 59.68, 37.31, 61.3),
    ("0", 20.74, 105.1, 21.92, 106.72),
    ("LEVEL", 25.16, 105.5, 32.17, 107.35),
    ("10", 35.31, 105.08, 37.43, 106.71),
    ("0", 188.2, 59.5, 189.38, 61.08),
    ("LEVEL", 192.55, 59.91, 199.35, 61.72),
    ("10", 202.75, 59.42, 204.88, 61.0),
    ("0", 188.36, 104.92, 189.53, 106.51),
    ("LEVEL", 192.7, 105.31, 199.5, 107.18),
    ("10", 202.9, 104.88, 205.0, 106.45),
):
    P.text(t, b, "TOP", color=INK)

for rect in (
    [11.87, 29.18, 45.17, 32.73],
    [179.07, 28.99, 212.37, 32.54],
    [12.15, 74.51, 45.45, 78.06],
    [179.48, 74.35, 212.78, 77.9],
    [52.28, 174.57, 85.68, 178.16],
    [139.11, 174.47, 172.51, 178.06],
):
    fill(rect, note="dark title bar")
for t, *b in (
    ("MIC", 25.6, 30.05, 31.45, 32.1),
    ("MASTER", 188.88, 29.83, 201.19, 32.02),
    ("PHONES", 22.45, 75.45, 34.49, 77.45),
    ("BOOTH", 190.37, 75.25, 200.95, 77.4),
    ("1", 68.45, 175.2, 69.5, 177.3),
    ("2", 154.8, 175.1, 156.25, 177.3),
):
    P.text(t, b, "TOP", color=ORANGE)
for x, y in ((28.46, 145.42), (68.81, 145.33), (112.15, 145.32), (155.52, 145.2), (195.89, 145.17)):
    fill(
        [round(x - 11.07, 2), round(y - 1.51, 2), round(x + 11.07, 2), round(y + 1.51, 2)],
        color=ORANGE,
        note="orange label bar behind a key",
    )
for t, *b in (
    ("CH1 REVERSE", 20.18, 144.4, 37.93, 146.35),
    ("CUE", 66.8, 144.36, 71.93, 146.31),
    ("CF REVERSE", 104.95, 144.36, 120.39, 146.28),
    ("CUE", 153.5, 144.2, 158.6, 146.15),
    ("CH2 REVERSE", 187.55, 144.17, 205.14, 146.12),
):
    P.text(t, b, "TOP", color="#3a3338")

fill([48.6, 14.9, 49.15, 139.8], note="divider, left"), fill([175.76, 14.8, 176.31, 139.6], note="divider, right")
fill([12.07, 114.95, 45.38, 115.45], note="line above CH1 CURVE"), fill(
    [179.47, 114.87, 212.71, 115.37], note="line above CH2 CURVE"
)
for y0, y1, cuts in (
    (158.47, 160.66, (88.4, 159.4)),
    (161.53, 163.67, (52.8, 88.4, 123.92, 159.45, 195.05)),
    (164.56, 166.68, (112.0,)),
    (167.6, 169.69, (64.75, 112.0, 159.4)),
):
    x = 12.0
    for c in (*cuts, 212.85):
        fill([round(x, 2), y0, c, y1], note="stripe; the gaps are 1.0 wide")
        x = c + 1.0
for i, x0 in ((1, 57.74), (2, 144.59)):
    for k in range(11):
        y, t = 186.24 - 0.06 * (i - 1) + 4.53 * k, 0.95 if k % 5 == 0 else 0.42
        for a, b in ((0, 8.8), (13.82, 22.6)):
            fill([round(x0 + a, 2), round(y - t / 2, 2), round(x0 + b, 2), round(y + t / 2, 2)], note="fader scale")

NINE = [
    [52.14, 262.0],
    [52.26, 259.4],
    [52.64, 258.06],
    [53.4, 257.05],
    [54.76, 256.19],
    [56.26, 255.81],
    [82.0, 255.75],
    [83.6, 255.95],
    [85.39, 256.44],
    [87.64, 257.69],
    [89.26, 259.31],
    [90.0, 260.8],
    [90.26, 262.4],
    [90.26, 269.75],
    [85.0, 269.75],
]
NINE += [
    [round(85.0 + 1.68 * math.cos(math.radians(a)), 2), round(271.37 + 1.68 * math.sin(math.radians(a)), 2)]
    for a in range(-90, -271, -20)
]
NINE += [
    [85.0, 273.0],
    [90.26, 273.0],
    [90.26, 280.31],
    [89.76, 281.94],
    [89.14, 283.06],
    [88.01, 284.44],
    [86.26, 285.81],
    [84.14, 286.94],
    [82.01, 287.5],
    [52.94, 287.5],
    [53.04, 279.4],
    [79.0, 279.38],
    [80.26, 278.94],
    [80.95, 278.2],
    [81.25, 277.1],
    [81.0, 276.0],
    [80.4, 275.3],
    [79.39, 274.85],
    [55.0, 274.81],
    [53.51, 274.31],
    [52.6, 273.2],
    [52.2, 271.6],
]
EYE = [
    [63.4, 262.94],
    [79.2, 262.94],
    [80.26, 263.31],
    [80.95, 264.0],
    [81.26, 265.25],
    [80.9, 266.5],
    [80.2, 267.2],
    [79.2, 267.5],
    [63.4, 267.5],
    [62.14, 266.94],
    [61.55, 266.1],
    [61.38, 265.2],
    [61.89, 263.81],
]


def keyhole(outer, hole):
    """one outline with a hole: a cut of no width joins them"""
    i, j = min(((i, j) for i in range(len(outer)) for j in range(len(hole))), key=lambda q: math.dist(outer[q[0]], hole[q[1]]))
    return outer[: i + 1] + hole[j:] + hole[: j + 1] + outer[i:]


mirror_y = lambda L: [[x, round(2 * 271.37 - y, 2)] for x, y in L]
shift = lambda L, dx, dy=0.0: [[round(x + dx, 2), round(y + dy, 2)] for x, y in L]
# the crossfader slot cuts the figures: 0 is drawn as an upper and a lower half, both 9 keep their notch
Q0 = [
    [93.64, 269.75],
    [93.64, 262.4],
    [94.0, 260.8],
    [94.51, 259.56],
    [95.5, 258.2],
    [97.0, 257.2],
    [99.0, 256.25],
    [101.39, 255.78],
]
Q1 = [[102.76, 269.75], [102.76, 267.4], [103.26, 265.94], [104.14, 264.94], [105.3, 264.1], [107.0, 263.6]]
flip = lambda L: [[round(224.76 - x, 2), y] for x, y in L[::-1]]
UPPER = Q0 + flip(Q0) + flip(Q1)[::-1] + Q1[::-1]
NINE2 = [[135.01, 262.0]] + shift(NINE[1:12], 82.87, -0.06) + [[173.13, 262.4], [173.13, 280.25]]
NINE2 += [
    [172.63, 281.88],
    [172.0, 283.0],
    [170.88, 284.38],
    [169.13, 285.75],
    [167.0, 286.88],
    [164.88, 287.44],
    [135.7, 287.44],
    [135.88, 279.34],
    [161.87, 279.32],
    [163.13, 278.88],
    [163.82, 278.14],
    [164.12, 277.04],
    [163.87, 275.94],
    [163.27, 275.24],
    [162.26, 274.79],
    [137.8, 274.75],
    [136.4, 274.25],
    [135.7, 273.3],
    [135.6, 273.0],
]
NINE2 += (
    [[139.08, 273.0]]
    + [
        [round(139.08 + 1.68 * math.cos(math.radians(a)), 2), round(271.37 + 1.68 * math.sin(math.radians(a)), 2)]
        for a in range(90, -91, -20)
    ]
    + [[139.08, 269.75], [135.01, 269.75]]
)
P.print(
    "printed_icon",
    [52.1, 255.7, 173.2, 287.5],
    "TOP",
    icon="909 in wide square figures",
    outlines=[keyhole(NINE, EYE), UPPER, mirror_y(UPPER), keyhole(NINE2, shift(EYE, 82.87, -0.1))],
    color=INK,
    note="three figures, 31.8 high; the crossfader slot runs through them; the white inner field of the 0 lies under the cap",
)
sign = lambda what, box, lines: P.print("printed_lines", box, "B_MID", points=lines, line_mm=0.28, color=INK, note=what)
sign(
    "CF CURVE sign at the rear dot: both sides full, crossing under a bar",
    [111.4, 119.75, 113.6, 121.5],
    [[111.4, 119.9, 113.6, 119.9], [111.6, 121.45, 112.65, 119.9], [113.4, 121.45, 112.35, 119.9]],
)
sign(
    "CF CURVE sign at the left dot: soft curves that cross",
    [106.4, 134.17, 108.3, 135.92],
    [
        [106.4, 134.25, 106.95, 134.5],
        [106.95, 134.5, 107.35, 134.95],
        [107.35, 134.95, 108.2, 135.9],
        [108.3, 134.25, 107.75, 134.5],
        [107.75, 134.5, 107.35, 134.95],
        [107.35, 134.95, 106.5, 135.9],
    ],
)
sign(
    "CF CURVE sign at the right dot: sharp cut, two legs under a bar",
    [116.6, 134.14, 118.7, 135.91],
    [[116.6, 134.28, 118.7, 134.28], [117.35, 134.28, 116.85, 135.9], [117.95, 134.28, 118.45, 135.9]],
)
P.print(
    "printed_dots",
    [109.4, 122.5, 115.7, 133.4],
    "TOP",
    points=[[112.5, 122.98], [109.95, 132.85], [115.12, 132.84]],
    dot_mm=1.0,
    color=INK,
    note="three settings of CF CURVE",
)
P.brand([6.3, 4.6, 51.8, 11.7], "TOP", "maker logo in orange, rear left corner", color=ORANGE)
P.brand(
    [180.2, 258.75, 204.4, 271.95], "TOP", "sticker of the crossfader's maker: black and white field 24.2 x 13.2", color="#17181a"
)

# ---- 9. printing on the front and the rear ---------------------------------------------------------------------------------------------
F_, R_ = dict(src="FRONT", face="front", color=INK), dict(src="REAR", face="rear", color="#3b3d3a")
for t, *b in (
    ("MIC", 38.48, 38.48, 43.59, 40.57),
    ("MIX", 146.5, 33.94, 151.71, 35.97),
    ("CUE", 141.64, 21.95, 146.85, 24.07),
    ("MASTER", 151.34, 21.96, 162.64, 24.04),
    ("PHONES", 176.84, 38.49, 187.96, 40.57),
    ("DJ Mixer", 102.67, 43.07, 120.71, 46.62),
    ("DJ-99", 118.03, 50.7, 160.87, 57.79),
):
    P.text(t, b, **F_, **({"note": "wide square letters, the same style as 909"} if t == "DJ-99" else {}))
P.print(
    "printed_line",
    [191.3, 28.55, 196.9, 28.85],
    "FRONT",
    face="front",
    points=[[191.3, 28.7], [196.9, 28.7]],
    line_mm=0.3,
    color=INK,
    note="joins both PHONES sockets",
)


def figures(x0, x1, z0, z1):
    """the 909 of the top, whole, on a wall: x and z linear"""
    k, m = (x1 - x0) / (173.13 - 52.14), (z1 - z0) / (287.5 - 255.75)
    put = lambda L: [[round(x0 + (x - 52.14) * k, 2), round(z1 - (y - 255.75) * m, 2)] for x, y in L]
    nine = [q for q in NINE if not (83 < q[0] < 90.2 and 269.5 < q[1] < 273.2)]
    zero = Q0[1:] + flip(Q0[1:])
    zero = zero + mirror_y(zero)[::-1]
    eye = Q1[1:] + flip(Q1[1:])
    eye = eye + mirror_y(eye)[::-1]
    return [put(keyhole(nine, EYE)), put(keyhole(zero, eye)), put(keyhole(shift(nine, 82.87), shift(EYE, 82.87)))]


P.print(
    "printed_icon",
    [86.5, 62.05, 136.93, 75.35],
    "FRONT",
    face="front",
    icon="909 in wide square figures",
    outlines=figures(86.5, 136.93, 62.05, 75.35),
    color=INK,
    note="the same figures as on the top, 13.3 high",
)
P.print(
    "printed_icon",
    [89.1, 70.75, 139.43, 84.0],
    "REAR",
    face="rear",
    icon="909 in wide square figures",
    outlines=[[[round(89.1 + 139.43 - x, 2), z] for x, z in L] for L in figures(89.1, 139.43, 70.75, 84.0)],
    color=INK,
    note="the same figures; written to be read from behind",
)
P.brand([62.5, 50.26, 113.0, 58.03], "FRONT", "maker logo", face="front", color=INK), P.brand(
    [158.77, 55.5, 209.2, 62.97], "REAR", "maker logo", face="rear", color=INK
)
for t, *b in (
    ("DJ-99", 111.21, 55.68, 153.94, 62.75),
    ("POWER", 202.49, 42.42, 212.48, 44.56),
    ("ON", 205.87, 39.73, 209.46, 41.62),
    ("OFF", 205.31, 13.89, 209.73, 15.76),
    ("AC IN", 175.44, 47.5, 182.79, 49.66),
    ("100-240V~50/60Hz;22W", 161.36, 7.9, 196.99, 10.2),
    ("T315mAL 250V", 168.54, 4.9, 190.04, 6.95),
    ("OUTPUT", 128.21, 47.02, 139.64, 49.18),
    ("MASTER", 138.44, 42.05, 149.82, 44.16),
    ("BOOTH", 114.99, 42.38, 124.76, 44.52),
    ("L", 152.35, 33.01, 153.36, 34.76),
    ("R", 152.16, 14.85, 153.43, 16.56),
    ("L", 128.82, 29.13, 129.75, 30.9),
    ("R", 128.76, 14.94, 129.99, 16.69),
    ("DVS", 88.68, 65.5, 94.2, 67.55),
    ("DVS", 38.01, 65.6, 43.33, 67.7),
    ("SEND", 94.63, 37.25, 101.91, 39.35),
    ("RETURN", 78.34, 37.25, 89.22, 39.37),
    ("SEND", 43.98, 37.45, 51.15, 39.49),
    ("RETURN", 27.73, 37.46, 38.48, 39.54),
    ("CD", 96.33, 6.05, 100.0, 8.1),
    ("LN/PH", 79.53, 6.07, 88.34, 8.16),
    ("CD", 45.71, 6.3, 49.37, 8.35),
    ("LN/PH", 29.02, 6.32, 37.8, 8.42),
    ("GND", 62.78, 51.77, 68.91, 53.89),
    ("GND", 12.25, 51.98, 18.37, 54.1),
    ("LN", 63.4, 30.1, 66.9, 32.13),
    ("PH", 63.4, 13.7, 66.95, 15.65),
    ("LN", 12.9, 30.38, 16.4, 32.4),
    ("PH", 12.95, 13.97, 16.5, 15.97),
    *[
        (s, x, z, x + (1.05 if s == "L" else 1.3), z + 1.8)
        for x, zs in ((73.9, (59.6, 45.4, 29.15, 15.0)), (23.3, (59.7, 45.6, 29.35, 15.2)))
        for s, z in zip("LRLR", zs)
    ],
):
    P.text(t, b, **R_)
rl = lambda pts, wide=0.35, **kw: P.print(
    "printed_path" if len(pts) > 2 else "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
    "REAR",
    face="rear",
    points=pts,
    line_mm=wide,
    color="#3b3d3a",
    **kw,
)
rl([[109.2, 46.0], [158.7, 46.0]], note="line under OUTPUT")


def frame(x0, z0, x1, z1, r=1.9):
    a = (
        arc(x1 - r, z1 - r, r, 0, 90, 4)
        + arc(x0 + r, z1 - r, r, 90, 180, 4)
        + arc(x0 + r, z0 + r, r, 180, 270, 4)
        + arc(x1 - r, z0 + r, r, 270, 360, 4)
    )
    rl(a + a[:1], note="frame round one block of sockets; neighbours share their sides, only the round corners differ")


for x0, x1 in ((56.55, 108.4), (4.45, 56.55)):
    frame(x0, 36.45, x1, 69.0), frame(x0, 5.2, x1, 36.45)
for rect, t, b in (
    ([60.0, 34.45, 70.0, 38.45], "CH 2", [61.75, 35.3, 68.25, 37.6]),
    ([8.0, 34.75, 18.0, 38.7], "CH 1", [10.0, 35.6, 16.4, 37.8]),
):
    P.print("printed_fill", rect, "REAR", face="rear", color="#3c4340", corner_r=0.05, note="dark label on the middle line")
    P.text(t, b, "REAR", face="rear", color="#c9c7ae")
for dx in (0.0, -50.4):
    rl(
        [[round(62.7 + dx, 2), 31.4], [round(61.3 + dx, 2), 31.4], [round(61.3 + dx, 2), 25.35], [round(62.55 + dx, 2), 25.35]],
        0.3,
        note="bracket from LN to the upper half of the switch",
    )
    rl(
        [[round(62.55 + dx, 2), 20.85], [round(61.3 + dx, 2), 20.85], [round(61.3 + dx, 2), 14.8], [round(62.8 + dx, 2), 14.8]],
        0.3,
        note="bracket from PH to the lower half of the switch",
    )

# ---- 10. cameras ----------------------------------------------------------------------------------------------------------------------
for key, name in (
    ("A1", "cam-A1"),
    ("A2", "cam-A2"),
    ("B_HERO", "cam-B6"),
    ("B_KNOB", "cam-B10"),
    ("B_MID", "cam-B11"),
    ("B_KEY", "cam-B13"),
    ("FRONT", "cam-F"),
):
    if os.path.exists(f"{P.raw}/work/{name}.json"):
        P.camera_file(key, f"work/{name}.json")
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", "the layout laid over the maker's straight picture")

# ---- 11. what is missing, how to use it ------------------------------------------------------------------------------------------------------
P.gaps = [
    "The black strips under the fader slots are estimates in size: only what shows through the 2.9 wide slots can be seen.",
    "Owner's manual: it lies behind the maker's software licence agreement, so it was not opened. There is no drawing in this packet; the places come from pictures laid flat on the published width of 224.0 mm.",
    "Inside: no picture, no service manual, no exploded view and no list of spare parts was found. Everything below the plate is unknown.",
    "Height: published 104. Two solved cameras gave the case 84.3 below the top face, but the foot could not be fixed better than 3.2 to 4.7. Foot 3.2 and top face 87.5 are set so that the knobs end at 104; both +-1.",
    "Depth: published 306. Plate 298.4 plus the ground terminals (7.3) fits; the front sockets stand about 4 mm beyond the plate and seem not to be counted.",
    "Rear wall 2.8 inside the plate edge is an estimate (+-1); all rear sockets move with it. How far RCA sockets, MASTER sockets, slide levers and AC inlet stand out is read from few pixels or estimated.",
    "Heights that are estimates or weak: ring at the foot of the knobs, small knobs (3.5 to 5.1), switch pins, domes of the lights, dishes of the wall screws, sheet thickness of the case.",
    "There are no separate fader plates on this mixer: the three slots are cut into the one top plate. The crossfader cap points toward the player, across its slot.",
    "Underside: two small screws, four round feet, a printed block with warnings and approvals (about x 47 to 95 and 100 to 174, y 13 to 87), a serial sticker, a date sticker (201609), a barcode sticker and a round green sticker. Stickers and approval signs are left out.",
    "Colour of the lit yellow and green lights was not seen: the photos with the power on show only POWER and the red dots of the keys lit.",
    "An early press picture of the rear shows other artwork (909 beside the logo). The final units look as described here.",
    "The printing of the photographed unit lies up to 0.5 mm beside its holes; the measured places are kept.",
    "Sites that turned the tool away (links kept, nothing worked around): large music shops with a bot check, auction sites, one manual library.",
]
P.brief = dict(
    summary="Two-channel scratch mixer: off-white steel top on an olive sheet metal case, twelve taupe knobs with orange pointers, five black arched keys, two channel faders, one crossfader across a huge dark 909.",
    start_from="The DJM-S3 packet is the closest in layout (three fader slots, wall screws in dishes, RCA row). No size may be taken from it.",
    new_shapes=[
        "Knob: ring in a hole, leaning stem with 15 round grooves, orange pointer with a leg down the side.",
        "Key: arched from front to rear, high gloss, red dot at the left.",
        "Fader cap: leaning block with round shoulders and an orange line along the long way.",
        "Slide switches with a round bright pin.",
        "Case: one olive tray with ten pressed screw dishes and four bright notches under the plate.",
    ],
)
P.play = [
    "Input selector per channel: PH/LN, DVS or CD. DVS SEND feeds an outside interface, DVS RETURN brings its signal back.",
    "LN / PH on the rear chooses line or phono for the LN/PH sockets.",
    "TRIM sets the input level; HI, MID and LOW cut or boost, the block marks the middle.",
    "PFL / MASTER chooses what the two columns of lights show.",
    "CUE sends a channel to the headphones; the switch in front chooses CUE, MIX or MASTER.",
    "CH1, CF and CH2 REVERSE swap the direction of a fader; a red dot lights while it is on.",
    "CF CURVE: soft, full or sharp cut; CH1 and CH2 CURVE shape the channel faders.",
]
P.extra = dict(in_the_box=["power cord", "printed manual", "three short-circuit plugs for RCA sockets (metal, not modelled)"])
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
