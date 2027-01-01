"""Reloop PTB-2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
How it was measured: eight 3000 px shop photos of one real unit, solved together (0.3 to 0.7 px); each side then laid flat at 20 px per mm.
Scale: the published width of 105 mm is the width of the top plate. x from the left edge, y from the rear edge of the plate, z above the desk.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-ptb-2", raw=os.environ.get("RAW", "/home/user/raw/reloop-ptb-2"), kit=KIT)
for k, n, t in (
    ("TOP", 903, "straight from above, unit switched on"),
    ("FRONT", 898, "front, straight on"),
    ("REAR", 896, "rear, straight on"),
    ("BOT", 910, "underside, straight from below"),
    ("Q4", 904, "three-quarter view, front left"),
    ("Q9", 909, "three-quarter view, front right"),
    ("TR", 911, "top and rear, from behind and above"),
    ("TF", 916, "top and front, from the front and above"),
    ("SET", 897, "front right from above, with the cables of the box"),
    ("CLOSE", 923, "close view across the panel"),
):
    P.source(k, f"photo/thomann_21015{n}.jpg", title=f"Shop photo of a real unit, 3000 px: {t}", tag="photo", tol=0.15)
for k, n, t in (
    ("B_BT", "Bluetooth", "panel in the dark, lights on"),
    ("B_CUE", "Preview_Taste", "close-up of cue key, knobs, crossfader"),
    ("B_SW", "PHPL_Switch", "close-up of the rear"),
    ("B_CF", "CF_Reverse", "close-up of the front"),
    ("B_PW", "versenkter_Einschaltknopf", "close-up of the power key"),
):
    P.source(k, f"photo/bonedo_Reloop_PTB2_Test_Review_{n}.jpg", title=f"Test photo of a real unit: {t}")
P.source("BOX", "photo/bonedo_Reloop_PTB2_Test_Review_Lieferumfang.jpg", title="Test photo of a real unit: what is in the box")
P.source("AB2", "photo/reloop_244081_Reloop_AB2.jpg", title="Maker photo, left side straight on", tag="photo", tol=0.3)
P.source("TP", "photo/reloop_244081_Reloop_TP.jpg", title='Maker picture from above (early print, "PTB-2" and an older logo)')
P.source("BA", "photo/reloop_244081_Reloop_BA.jpg", title="Maker picture, rear")
P.source("FR", "photo/reloop_244081_Reloop_FR.jpg", title="Maker picture, front")
P.source("PAGE", url="https://www.reloop.com/reloop-ptb-2", title="Maker product page: features and specifications", kind="page")
P.source(
    "MAN",
    "manual/Reloop-244081_Reloop_IM.pdf",
    page=1,
    title="Instruction manual: what each control does, connections",
    kind="page",
)
P.source(
    "NEWS",
    url="https://www.bonedo.de/artikel/namm-2026-reloop-ptb-2-ist-ein-mobiler-dvs-dj-mixer-im-kompaktformat/",
    title="bonedo, NAMM 2026 news",
    kind="page",
)


def m(x, how, tol=0.1, src="TOP"):
    return photo(x, src, how, tol)


def f(x, how, tol=0.12):
    return photo(x, "FRONT", how, tol)


def r(x, how, tol=0.12):
    return photo(x, "REAR", how, tol)


def v(x, src, how, tol=0.3):
    return photo(x, src, how, tol)


def mirror(a):
    return [[round(-x, 3), z] for x, z in a] + [[x, z] for x, z in reversed(a)]


def circ(cx, cy, dia, n=40):
    return [
        [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
        for i in range(n)
    ]


def rrect(cx, cy, w, d, rad, n=8):
    out = []
    for sx, sy, a in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            out.append(
                [round(cx + sx * (w / 2 - rad) + rad * math.cos(t), 3), round(cy + sy * (d / 2 - rad) + rad * math.sin(t), 3)]
            )
    return out


BLACK, FIELD, INK, LINE, KNOB = "#15161c", "#1d1c21", "#e4e8ec", "#2d2d35", "#121215"

# ---- body ----------------------------------------------------------------------------------------------------------------
W = pub(105, "PAGE", "the top plate; it sets the scale of all readings")
D = photo(182.05, "TOP", "the top plate, rear to front edge; all eight photos fitted together", 0.3)
FOOT = photo(3.6, "FRONT+REAR", "end of the domed foot to the floor of the case", 0.25)
H = photo(43.6, "FRONT+REAR+AB2", "desk to top face: 40.0 to the under side of the case, 3.6 foot", 0.3)
T = photo(1.6, "AB2+FRONT", "edge of the plate", 0.2)
CX0, CX1 = f(2.6, "side wall of the case", 0.1), f(102.6, "side wall of the case", 0.1)
CY0, CY1 = v(1.86, "REAR+TR", "rear wall, flat to 0.02 mm in the fit", 0.1), v(
    179.98, "FRONT+TF", "front wall, flat to 0.02 mm in the fit", 0.1
)
CW, CD, CH = CX1 - CX0, CY1 - CY0, H - T - FOOT
cw, cd, ch, xc, yc = float(CW), float(CD), float(CH), (float(CX0) + float(CX1)) / 2, (float(CY0) + float(CY1)) / 2
P.identity = dict(
    brand="Reloop",
    model="PTB-2",
    maker="Reloop (Global Distribution GmbH & Co. KG)",
    category="mixer",
    mixer_channels=2,
    year_released=pub(2026, "NEWS", "shown at NAMM, January 2026"),
    status="current",
    naming='Show as "in the style of a small 2-channel portablist mixer"; never as the maker\'s product. The retail unit is printed PTB2, papers and label say PTB-2.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m(3.0, "corners of the top plate", 0.3),
    published=dict(
        width_mm=pub(105, "PAGE"),
        depth_mm=pub(200, "PAGE", "over the earth post at the rear and the knobs at the front; the plate itself is 182 deep"),
        height_mm=pub(60, "PAGE", "desk to the top of knobs and fader cap"),
        weight_kg=pub(0.7, "PAGE"),
    ),
    measured=dict(
        overall_depth_mm=v(201.1, "TOP", "end of the earth post (y -9.2) to end of the front knobs (y 191.9)", 0.6),
        overall_height_mm=v(58.2, "FRONT+REAR+AB2", "desk to the crown of the FILTER knobs", 0.5),
        case_x0_mm=CX0,
        case_x1_mm=CX1,
        rear_wall_y_mm=CY0,
        front_wall_y_mm=CY1,
        case_bottom_above_desk_mm=FOOT,
    ),
    feet=dict(count=4, dia_mm=13.7),
    engine=dict(
        body_color="#131419",
        face_color="#131419",
        top_color=BLACK,
        legend_color=INK,
        legend_dim_color=LINE,
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="sheet metal, about 1.6 mm",
        finish="black powder coat with very fine silver and blue sparkle; a smooth matt black field without sparkle at the crossfader",
        color=BLACK,
        src="TOP",
    ),
    dict(
        part="case",
        material="sheet metal, about 1 mm (est)",
        finish="black powder coat, fine orange-peel grain, semi-matt",
        color="#131419",
        src="B_SW",
    ),
    dict(part="knobs", material="black plastic", finish="satin sides, crown with a leather-like grain", color=KNOB, src="B_CUE"),
    dict(part="sockets, earth post", material="nickel-plated metal", finish="bright", color="#c4c2be", src="B_SW"),
]
P.specs = dict(
    power="USB-C, 5 V DC, 500 mA (label and manual; the page says 400 mA)",
    power_consumption="2.2 W",
    weight_kg=0.7,
    crossfader="45 mm, contactless-ready slot for an Innofader (page)",
    headphone_socket="3.5 mm on the unit and in the manual; the page's data list says 6.3 mm, which is wrong",
    sizes_published="105 x 200 x 60 mm = width x depth x height, sockets and knobs included",
)
P.io = [
    dict(panel="rear", what="CH A and CH B phono/line in, RCA pair each", count=2),
    dict(panel="rear", what="MAIN out, RCA pair", count=1),
    dict(panel="rear", what="AUX IN, 3.5 mm", count=1),
    dict(panel="rear", what="REC OUT, 3.5 mm", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="rear", what="USB-C, power", count=1),
    dict(panel="rear", what="USB-C, computer or phone", count=1),
    dict(panel="rear", what="power key", count=1),
    dict(panel="rear", what="LI / USB-DVS / PH slide switch", count=1),
    dict(panel="front", what="headphones, 3.5 mm", count=1),
    dict(panel="left", what="slot for a cable lock", count=1),
]
P.check("overall depth, earth post to front knobs", 201.1, 200, "PAGE")
P.check("overall height, desk to knob crown", 58.2, 60, "PAGE")
P.check("crossfader scale, first to last line, against the 45 mm crossfader", 45.35, 45, "PAGE")
P.check(
    "RCA sockets, upper to lower row, against the usual 14.0 block", 14.02, 14, "std:rca_jack_pcb_2x2_switchcraft_pjras2x2s01"
)
P.check("height of the case, desk level side photo of the maker against the solved shop photos", 40.1, 40.0, "AB2")

# ---- case ----------------------------------------------------------------------------------------------------------------
yy = lambda y: round(y - yc, 3)
zz = lambda z: round(z - float(FOOT), 3)
SLOTS = [round(96.5 + 8.17 * i, 2) for i in range(8)]
SZ0, SZ1, SW = 9.8, 26.7, 2.3
SHELL = [
    dict(inset=[[0.7, 0], [0.2, 0.2], [0, 0.7], [0, ch]], w=cw, d=cd, r=0.15, colour="#131419"),
    dict(box=[cw - 2, cd + 6, 80], at=[0, 0, 1.0], cut=True),
]
for y in SLOTS:
    SHELL += [dict(box=[cw + 10, SW, SZ1 - SZ0 - SW], at=[0, yy(y), zz(SZ0 + SW / 2)], cut=True)] + [
        dict(cyl=[SW, cw + 10], axis=[1, 0, 0], at=[-(cw + 10) / 2, yy(y), zz(z)], cut=True) for z in (SZ0 + SW / 2, SZ1 - SW / 2)
    ]
SHELL += [dict(box=[4, 3.3, 7.5], r=0.8, at=[-cw / 2, yy(31.6), zz(13.8)], cut=True)] + [
    dict(cyl=[3.2, 4], at=[x - xc, yy(161.8), -1], cut=True) for x in (30.1, 75.3)
]
P.part(
    "case",
    "Case: floor and two side walls, one folded sheet",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=f(1.0, "edge of the side walls beside the front panel", 0.2),
        floor_bend_r=f(0.7, "lower corners seen from the front", 0.3),
        slot_w=v(SW, "AB2+SET", "vent slot", 0.2),
        slot_h=v(16.9, "AB2+SET", "vent slot, round ends", 0.5),
        slot_pitch=v(8.17, "AB2", "eight slots", 0.05),
        lock_slot_d=v(3.3, "AB2+Q4", "slot for a cable lock, left side only", 0.2),
        lock_slot_h=v(7.5, "AB2+Q4", "the same", 0.3),
        bottom_hole_dia=v(3.2, "BOT", "two round holes in the floor", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=SHELL,
        c="photo",
        src="FRONT+REAR+AB2+SET+BOT",
        tol=0.3,
        base="under side of the case; x and y from its middle",
    ),
    look=dict(type="chassis"),
    material="sheet metal, about 1 mm",
    colour="#131419",
    finish="black powder coat, fine grain",
    detail=[
        "An open channel: floor and both sides are one sheet; the front and rear wall are separate folded panels set between the sides.",
        "Eight upright vent slots with round ends low in the front half of each side.",
        "Two 3.2 mm holes in the floor near the front feet, purpose unknown.",
        "The corners of the floor are cut back about 1 mm at the front and rear edge.",
    ],
    refs=[
        ("AB2", "left side straight on"),
        ("SET", "right side"),
        ("BOT", "floor"),
        ("FRONT", "edges of the sheet round the front panel"),
    ],
    build=["Fold a U from 1 mm sheet, outer bend 0.7.", "Cut the slots, the lock slot (left) and the two floor holes."],
    unknown=["sheet thickness inside", "what the two floor holes are for"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=T),
    dims=dict(
        overhang_side=CX0,
        overhang_rear=CY0,
        overhang_front=D - CY1,
        slot_x0=m(26.1, "crossfader slot"),
        slot_x1=m(78.8, "crossfader slot"),
        edge_r=f(0.6, "upper edge, soft from the powder coat", 0.3),
    ),
    look=dict(type="plate"),
    material="sheet metal, about 1.6 mm",
    colour=BLACK,
    finish="black powder coat with fine sparkle, printed white",
    detail=[
        "Flat plate that overhangs the case on all four sides.",
        "Round the crossfader a smooth matt field with slanted shoulders has no sparkle; one dark grey hairline with the same shoulders runs across the rear end.",
        "Six Phillips screws sit in shallow pressed dimples.",
    ],
    refs=[("TOP", "straight from above"), ("Q9", "edge and corner"), ("B_CUE", "coat and print")],
    build=["Plate with 3 mm corners.", "Cut all openings (opening_* of each piece and the fader slot).", "Print the artwork."],
)

PZ0, PZ1, PX0, PX1 = 4.7, 41.9, 3.9, 101.3
pw, ph, pzc = PX1 - PX0, PZ1 - PZ0, (PZ0 + PZ1) / 2


def wall(side, holes):
    fl = (lambda x: x - xc) if side == "front" else (lambda x: xc - x)
    H_ = [(circ(fl(x), pzc - z, a) if b is None else rrect(fl(x), pzc - z, a, b, rad)) for x, z, a, b, rad in holes]
    e = [
        [-pw / 2, -ph / 2],
        [pw / 2, -ph / 2],
        [pw / 2, ph / 2 - 1.5],
        [pw / 2 - 1.2, ph / 2],
        [-pw / 2 + 1.2, ph / 2],
        [-pw / 2, ph / 2 - 1.5],
    ]
    return (
        [dict(xy=e, h=1.0, holes=H_, colour="#131419")]
        + [dict(box=[1.0, ph, 14], at=[s * (pw / 2 - 0.5), 0, -14], colour="#131419") for s in (-1, 1)]
        + [
            dict(box=[pw, 1.0, 6], at=[0, -ph / 2 + 0.5, -6], colour="#131419"),
            dict(box=[pw - 2.4, 1.0, 6], at=[0, ph / 2 - 0.5, -6], colour="#131419"),
            dict(
                side=[[ph / 2 + 0.3, 1.3]]
                + [
                    [
                        round(ph / 2 - 1.2 + 1.2 * math.sin(math.radians(15 * i)), 3),
                        round(-0.2 + 1.2 * math.cos(math.radians(15 * i)), 3),
                    ]
                    for i in range(7)
                ]
                + [[ph / 2 + 0.3, -0.2]],
                w=pw + 2,
                cut=True,
            ),
        ]
    )


RCAS = [(68.75, "ch_b", "CH B"), (27.7, "ch_a", "CH A"), (13.7, "main", "MAIN")]
FH = [
    (17.95, 16.45, 7.0, None, 0),
    (88.3, 16.45, 7.0, None, 0),
    (32.46, 12.35, 6.1, None, 0),
    (47.5, 12.9, 7.1, 4.2, 0.25),
    (64.6, 12.9, 7.1, 4.2, 0.25),
]
RH = [(x, z, 11.2, None, 0) for x in (68.71, 27.36, 13.37) for z in (30.3, 16.28)] + [
    (91.45, 27.7, 11.5, None, 0),
    (93.79, 11.27, 9.86, 3.75, 1.85),
    (81.71, 11.27, 9.86, 3.75, 1.85),
    (54.6, 32.6, 6.2, None, 0),
    (40.43, 32.6, 6.2, None, 0),
    (48.5, 12.8, 8.2, 3.6, 0.3),
    (47.94, 22.9, 4.2, None, 0),
]
for id, n, h, s, rf in (
    (
        "front_panel",
        "Front panel",
        FH,
        "FRONT",
        [("FRONT", "straight on"), ("TF", "from above"), ("B_CF", "coat and lower edge")],
    ),
    ("rear_panel", "Rear panel", RH, "REAR", [("REAR", "straight on"), ("TR", "from above"), ("B_SW", "coat and sockets")]),
):
    P.part(
        id,
        n,
        "panel",
        dict(
            w=photo(pw, s, "between the side walls", 0.3),
            d=est(1.0, "same sheet as the case", 0.3),
            h=photo(ph, s, "lower edge 4.7 above the desk, upper edge under the plate", 0.3),
        ),
        dims=dict(
            lower_edge_above_desk=v(4.7, "FRONT+REAR", "dark line above the floor sheet, straight on", 0.2),
            lower_bend_r=v(1.2, "TF+Q4+Q9", "seen from above the wall ends 1.3 mm higher: its lower end is bent back", 0.4),
        ),
        profile=dict(
            kind="solids", solids=wall(id[:5].strip("_"), h), c="photo", src=s, tol=0.15, base="inner face of the sheet"
        ),
        look=dict(type="plate"),
        material="sheet metal, about 1 mm",
        colour="#131419",
        finish="black powder coat, fine grain, printed white",
        detail=[
            "Folded back at both ends inside the side walls; the ends are held by the side screws.",
            "Lower corners notched about 1.2 x 1.5 mm.",
            "The lower end is bent back over the floor; below it the 1 mm edge of the floor sheet shows.",
        ],
        refs=rf,
        build=["Sheet with all holes, ends folded back 14 mm (depth of the fold is a guess)."],
        unknown=["depth of the folded ends"],
    )


def star(top, deep):  # Phillips recess: two crossed arms with straight ends and a deeper middle
    return [dict(box=[3.4, 1.15, 9], at=[0, 0, round(top - 0.65 * deep, 3)], turn=a, cut=True) for a in (0, 90)] + [
        dict(cyl=[2.0, 9], at=[0, 0, round(top - deep, 3)], cut=True)
    ]


SC = "#17171b"
P.part(
    "screw_top",
    "Screw of the top plate in its dimple",
    "screw",
    dict(dia=m(5.4, "head", 0.15), h=est(1.98, "usual M3 head; the hidden part is a guess", 0.4)),
    dims=dict(
        top_over_plate=v(0.25, "TF+TR", "the head stands a trace above the plate", 0.25),
        opening_dia=m(7.1, "pressed dimple round the head", 0.3),
        cross_w=m(3.4, "tip to tip", 0.3),
    ),
    standard="screw_countersunk_phillips_iso7046",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[2.72, -0.55], [3.1, -0.3], [3.5, -0.06], [3.6, 0], [3.6, -1.6], [2.72, -1.6], [2.72, -0.55]], colour=BLACK),
            dict(
                rz=[[0, -1.7], [1.5, -1.7], [2.6, -0.5], [2.7, -0.3], [2.72, 0.02], [2.55, 0.22], [0, 0.28]],
                colour=SC,
                metal=True,
            ),
        ]
        + star(0.28, 1.5),
        base="top face",
        c="photo",
        src="TOP",
        tol=0.25,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    detail=["Phillips head a trace above the plate, in a shallow round dimple whose rim catches the light."],
    refs=[("TOP", "six screws"), ("B_CUE", "close, at an angle")],
    build=["Cone ring in the colour of the plate, screw head inside, Phillips recess."],
    unknown=["true depth of the dimple"],
)
P.part(
    "screw_side",
    "Flush screw of the sides and the floor",
    "screw",
    dict(dia=v(5.3, "AB2+SET", "head", 0.2), h=est(1.5, "usual M3 countersunk head", 0.3)),
    standard="screw_countersunk_phillips_iso7046",
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.5, -1.5], [2.6, -0.1], [2.65, 0.05], [2.6, 0.12], [0, 0.15]], colour=SC, metal=True)]
        + star(0.15, 1.2),
        base="wall",
        c="photo",
        src="AB2",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    refs=[("AB2", "seven on the left side"), ("SET", "seven on the right side"), ("BOT", "two in the floor")],
    build=["Countersunk head, flush, Phillips recess."],
)
P.part(
    "screw_rear",
    "Pan-head screw between the RCA sockets",
    "screw",
    dict(dia=r(5.6, "head", 0.15), protrude=v(2.0, "TR+B_SW", "dome of the head", 0.5)),
    standard="screw_pan_phillips_iso7045",
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.75, 0], [2.8, 0.5], [2.75, 1.0], [2.4, 1.55], [1.6, 1.9], [0, 2.0]], colour=SC, metal=True)]
        + star(2.0, 1.4),
        base="rear wall",
        c="photo",
        src="REAR+TR",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    refs=[("REAR", "two screws"), ("B_SW", "close, at an angle")],
    build=["Domed head, Phillips recess."],
)
P.part(
    "foot",
    "Domed rubber foot",
    "foot",
    dict(dia=v(13.7, "BOT+FRONT", "round body", 0.3), h=FOOT),
    dims=dict(dome_h=f(1.4, "curved end", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3, 0.15], [5, 0.6], [6.3, 1.3], [6.85, 1.7], [6.85, 3.6], [0, 3.6]],
        base="desk",
        c="photo",
        src="FRONT+BOT",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101013",
    finish="matt",
    detail=["Glued on; short cylinder with a domed face."],
    refs=[("BOT", "four feet"), ("FRONT", "side view"), ("REAR", "side view")],
    build=["Turn the outline."],
)
P.part(
    "type_label",
    "Type label",
    "label",
    dict(w=v(70.3, "BOT", "silver label", 0.4), d=v(37.3, "BOT", "silver label", 0.4), h=est(0.12, "foil", 0.06)),
    dims=dict(corner_r=v(1.5, "BOT", "corners", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(0, 0, 70.3, 37.3, 1.5), h=0.12, colour="#b9bcc6")]
        + [
            dict(box=b, at=[x, y, -0.02], colour="#1a1a1c")
            for b, x, y in (
                ([66.6, 0.25, 0.03], 0, -17.2),
                ([66.6, 0.25, 0.03], 0, 17.2),
                ([0.25, 34.4, 0.03], -33.2, 0),
                ([0.25, 34.4, 0.03], 33.2, 0),
                ([66.6, 0.25, 0.03], 0, -5.4),
                ([66.6, 0.25, 0.03], 0, -2.6),
                ([0.25, 11.8, 0.03], 2.6, -11.3),
                ([0.25, 19.8, 0.03], -2.6, 7.3),
                ([0.25, 19.8, 0.03], 11.8, 7.3),
            )
        ],
        base="under side of the case",
        c="photo",
        src="BOT",
        tol=0.4,
    ),
    look=dict(type="label"),
    material="silver foil, black print",
    colour="#b9bcc6",
    finish="satin",
    detail=[
        "Boxes with maker address, name, voltage, FCC and IC numbers, approval signs, importers and serial number. Do not copy: leave the boxes blank or fill them with neutral lines."
    ],
    refs=[("BOT", "straight from below; the shop has covered the serial number")],
    build=["Rounded foil with thin black boxes, no logos."],
)

# ---- knobs, keys, fader --------------------------------------------------------------------------------------------------
KS = [
    [6.1, 0.3],
    [6.25, 0.6],
    [6.25, 2.2],
    [5.95, 2.8],
    [5.7, 3.2],
    [5.35, 3.6],
    [5.17, 3.75],
    [5.15, 4.2],
    [5.05, 13.2],
    [4.85, 13.9],
    [4.4, 14.2],
    [3.5, 14.4],
    [2, 14.5],
    [0, 14.55],
]
KF = [
    [8.0, 0.3],
    [8.15, 0.5],
    [8.15, 2.7],
    [8.05, 3.3],
    [7.4, 3.75],
    [6.8, 4.3],
    [6.15, 4.85],
    [6.0, 5.1],
    [5.88, 12.8],
    [5.7, 13.6],
    [5.2, 14.1],
    [4.3, 14.4],
    [2, 14.6],
    [0, 14.65],
]


def flutes(grip, z0):  # seven round-bottomed grooves, 45 degrees apart; the pointer stands in the eighth place
    a = grip - 0.7 + 1.35
    return [
        dict(
            rz=[[0, z0], [0.7, z0 + 0.15], [1.1, z0 + 0.55], [1.35, z0 + 1.2], [1.35, 20], [0, 20]],
            at=[round(a * math.sin(math.radians(45 * i)), 3), round(-a * math.cos(math.radians(45 * i)), 3), 0],
            cut=True,
        )
        for i in range(1, 8)
    ]


def ptr(top, side, z0):
    return dict(
        pts=[
            [1.6, top - 0.4],
            [1.6, top + 0.1],
            [3.5, top - 0.02],
            [side - 0.75, top - 0.25],
            [side - 0.15, top - 0.75],
            [side + 0.12, top - 1.6],
            [side + 0.2, z0 + 0.3],
            [side + 0.1, z0],
            [side - 0.5, z0],
            [side - 0.6, top - 1.5],
        ],
        d=0.95,
        turn=-90,
        round=0.12,
        colour="#eef0f3",
    )


P.part(
    "knob_small",
    "Rotary knob",
    "knob",
    dict(
        dia=v(12.5, "FRONT+REAR+AB2", "round shoulder at the foot", 0.2),
        h=v(14.55, "FRONT+REAR+AB2", "crown over the plate", 0.3),
        top_dia=v(10.1, "REAR+TOP", "grip at the top", 0.2),
    ),
    dims=dict(
        grip_dia_low=v(10.3, "REAR+FRONT", "grip above the shoulder", 0.2),
        shoulder_h=v(3.7, "REAR+AB2", "top of the shoulder", 0.2),
        flutes=v(7, "REAR+FRONT", "45 degrees apart, measured on two knobs each; the pointer takes the eighth place", 0),
        flute_w=v(2.35, "REAR", "width", 0.2),
        flute_z0=v(6.0, "REAR", "round lower end", 0.2),
        flute_depth=v(0.7, "TOP", "scallops in the outline of the crown, 4.75 to 4.2 at the edge", 0.25),
        pointer_w=m(0.95, "white line", 0.1),
        pointer_from=m(1.6, "inner end, from the axis", 0.4),
        gap_below=v(0.3, "AB2", "gap over the plate", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0.3]] + KS, colour=KNOB)] + flutes(5.12, 6.0) + [ptr(14.55, 5.08, 3.8)],
        c="photo",
        src="REAR+FRONT+AB2",
        tol=0.2,
        base="top face",
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=KNOB, body_color=KNOB, ribs=8),
    material="black plastic",
    colour=KNOB,
    finish="satin sides, crown with a leather-like grain",
    detail=[
        "Seven shallow grooves cut through the edge of the crown, so its outline is scalloped.",
        "The white line is a raised inlay: it starts beside the middle, crosses the crown and runs down to the shoulder.",
        "Used nine times.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(280, "the printed ring runs from -134 to +134 degrees", 15)),
    mount="push fit on the shaft",
    refs=[
        ("REAR", "side view of both GAIN knobs"),
        ("AB2", "side view, level camera"),
        ("TOP", "from above"),
        ("B_CUE", "close, at an angle"),
    ],
    build=["Turn the outline.", "Cut seven grooves.", "Set in the white line."],
    unknown=["shaft"],
)
P.part(
    "knob_filter",
    "FILTER knob",
    "knob",
    dict(
        dia=v(16.3, "FRONT+AB2", "flange", 0.2),
        h=v(14.65, "FRONT+AB2", "crown over the plate", 0.3),
        top_dia=v(11.6, "FRONT+TOP", "grip at the top", 0.2),
    ),
    dims=dict(
        grip_dia_low=f(12.0, "grip above the cone", 0.2),
        flange_h=f(3.3, "upright rim", 0.25),
        cone_top=f(4.9, "end of the cone", 0.2),
        flutes=f(7, "45 degrees apart, measured on both knobs; the pointer takes the eighth place", 0),
        flute_w=f(2.6, "width", 0.2),
        flute_z0=f(6.1, "round lower end", 0.2),
        pointer_w=m(0.95, "white line", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0.3]] + KF, colour=KNOB)] + flutes(5.92, 6.1) + [ptr(14.65, 5.9, 4.7)],
        c="photo",
        src="FRONT+AB2",
        tol=0.2,
        base="top face",
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color=KNOB, body_color=KNOB, ribs=8),
    material="black plastic",
    colour=KNOB,
    finish="satin, crown with a leather-like grain",
    detail=["Larger sister of the other knobs with a wide foot: upright rim, then a cone.", "White inlay as on the small knob."],
    motion=dict(
        kind="rotate", axis="z", range_deg=est(280, "the printed ring runs from -136 to +136 degrees", 15), detent="middle (est)"
    ),
    mount="push fit on the shaft",
    refs=[("FRONT", "side view of both"), ("AB2", "side view, level camera"), ("B_CUE", "close, at an angle")],
    build=["Turn the outline.", "Cut seven grooves.", "Set in the white line."],
)
RG = [[round(3.45 - 0.23 * i, 2), 11.8 if i % 2 else 11.88] for i in range(15)]
P.part(
    "knob_front",
    "Slim knob of the front",
    "knob",
    dict(dia=v(8.5, "TOP+FRONT", "plain cylinder", 0.25), h=v(11.9, "TOP", "end over the front wall", 0.25)),
    dims=dict(
        end_bevel=v(0.6, "TOP", "edge of the end face", 0.2),
        pointer_w=f(1.2, "white bar on the end face", 0.1),
        pointer_l=f(2.3, "white bar on the end face", 0.15),
        gap=est(0.5, "gap to the wall, hardly seen", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0.5], [4.25, 0.5], [4.2, 11.0], [3.95, 11.55], [3.5, 11.9]] + RG + [[0, 11.8]], colour="#111114"),
            dict(box=[1.2, 2.3, 0.5], at=[0, -2.95, 11.45], colour="#eef0f3"),
        ],
        base="front wall",
        c="photo",
        src="TOP+FRONT",
        tol=0.25,
    ),
    look=dict(type="knob", style="knob_pointer", cap_color="#111114", body_color="#111114"),
    material="black plastic or anodised aluminium",
    colour="#111114",
    finish="satin side; end face with fine turned rings that make a light cross",
    detail=["Turned rings on the end face, short white bar at its edge."],
    motion=dict(kind="rotate", axis="y", range_deg=est(280, "printed ring from -135 to +135 degrees", 15)),
    refs=[("FRONT", "end faces"), ("TOP", "length and diameter"), ("B_CF", "close, at an angle")],
    build=["Turn the cylinder with fine rings on its end.", "White bar flush in the end face."],
)
CAPN = [
    [4.0, 1.5],
    [3.95, 2.2],
    [3.65, 4],
    [3.35, 6],
    [2.97, 8],
    [2.65, 10],
    [2.28, 12],
    [2.0, 13.6],
    [1.88, 14.1],
    [1.5, 14.45],
    [1.2, 14.5],
]
CAPN = [[x, round(z - 1.5, 2)] for x, z in CAPN]
CAPL = [[10.15, 0], [9.0, 12.0], [8.75, 12.8], [8.45, 13.0]]
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f(8.0, "lower edge, narrow side", 0.15),
            d=v(20.3, "TOP+AB2", "lower edge, long side", 0.4),
            h=f(14.5, "top over the plate", 0.2),
            color="#17171a",
            finish="matt, fine grain",
            line=True,
            line_color="#dfe3ea",
        )
    ),
    dims=dict(
        underside_above_panel=f(1.5, "gap below the cap", 0.1),
        top_w=f(3.9, "narrow side at the top", 0.15),
        top_l=v(17.6, "AB2+TOP", "long side at the top", 0.5),
        groove_w=f(1.05, "groove with the white line", 0.06),
        groove_depth=f(0.65, "white line lies below the top", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=mirror(CAPN), d=20.3, within=dict(pts=mirror(CAPL), d=30, turn=90), round=0.25, colour="#17171a"),
            dict(box=[1.05, 30, 5], at=[0, 0, 12.35], cut=True),
            dict(
                pts=[[-10.18, 0.1], [-9.03, 12.0], [-9.0, 12.4], [9.0, 12.4], [9.03, 12.0], [10.18, 0.1]],
                d=1.05,
                turn=90,
                colour="#dfe3ea",
            ),
        ],
        base="lower edge of the cap",
        c="photo",
        src="FRONT+AB2",
        tol=0.2,
    ),
    look=dict(type="crossfader"),
    material="black plastic",
    colour="#17171a",
    finish="matt, fine grain; the edges shine",
    detail=[
        "Steep wedge with slightly hollow long sides, 8.0 mm wide below and 3.9 mm above.",
        "A groove 1 mm wide runs over the top; a white line lies in it and runs down both ends.",
    ],
    motion=dict(kind="slide", travel_mm=pub(45, "PAGE")),
    refs=[("FRONT", "narrow side straight on"), ("AB2", "long side"), ("B_CUE", "close, at an angle"), ("B_CF", "grain")],
    build=["Body both outlines share.", "Cut the groove, lay the white line in."],
    unknown=["how it holds the stem"],
)
P.part(
    "crossfader_stem",
    "Crossfader stem",
    "lever",
    dict(
        w=f(3.9, "metal lug below the cap", 0.15),
        d=v(1.2, "AB2", "thin side below the cap", 0.2),
        h=est(6, "only 1.5 mm shows", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[3.9, 1.2, 6], colour="#8f8a80", metal=True)],
        base="4 mm below the plate",
        c="photo",
        src="FRONT",
        tol=0.2,
    ),
    look=dict(type="lever"),
    material="steel",
    colour="#8f8a80",
    finish="bright, a little worn",
    refs=[("FRONT", "below the cap"), ("AB2", "thin side")],
    build=["Flat metal strip."],
)
P.part(
    "crossfader_dust_lips",
    "Dust lips under the crossfader slot",
    "fader_slot",
    dict(w=est(56, "a little longer than the slot", 3), d=est(8, "hidden edge", 3), h=est(1.0, "hidden thickness", 0.5)),
    dims=dict(
        opening_w=m(52.7, "crossfader slot in the plate, x 26.1 to 78.8", 0.15),
        opening_d=m(3.6, "crossfader slot in the plate, y 159.9 to 163.5", 0.12),
        below_top_face=v(1.8, "B_CUE+CLOSE", "foam lies just under the plate", 0.5),
        slit_w=v(0.3, "B_CUE", "line between the two lips", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[56, 3.85, 1.0], at=[0, s * 2.0, -2.8], colour="#1c1c1e") for s in (-1, 1)]
        + [dict(box=[56, 8, 0.4], at=[0, 0, -3.4], colour="#050506")],
        base="top face",
        c="photo",
        src="B_CUE",
        tol=0.5,
    ),
    look=dict(type="slot"),
    material="black foam",
    colour="#1c1c1e",
    finish="rough, dull",
    detail=["Two foam strips that meet in the middle of the slot; the stem parts them."],
    refs=[("B_CUE", "foam and slit in the slot"), ("TOP", "slot from above")],
    build=["Two strips with a fine slit."],
    unknown=["the fader below"],
)
P.part(
    "key_bt",
    "Lit Bluetooth pairing key",
    "button",
    dict(
        w=m(8.9, "milky key", 0.2),
        d=m(8.8, "milky key", 0.2),
        h=v(2.2, "TOP+TF+REAR", "top over the plate: 2.0 from two views from above, 2.4 from behind", 0.25),
    ),
    dims=dict(
        opening_w=m(9.6, "opening with glow", 0.2),
        opening_d=m(9.4, "opening with glow", 0.2),
        field=m(6.0, "dark field on top", 0.1),
        corner_r=m(1.6, "corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.5], [0, 1.7], [0.12, 2.0], [0.4, 2.18]], w=8.9, d=8.8, r=1.7, colour="#c9d6ff", glow=0.8),
            dict(box=[6.0, 6.0, 0.03], r=0.8, at=[0, 0, 2.17], colour="#17161f"),
        ],
        base="top face",
        c="photo",
        src="TOP+SET",
        tol=0.2,
    ),
    look=dict(type="button", style="framed", cap_color="#d5dcf2", hole=dict(w=9.6, d=9.4)),
    light=dict(colour="#5b6cff", where="the milky sides and frame; off it is milky white"),
    material="milky plastic, dark printed top",
    colour="#d5dcf2, dark field #17161f",
    finish="satin",
    detail=[
        "White tooth sign on the dark field (a joke on Bluetooth).",
        "Lit: white-blue frame with a strong blue rim. Unlit: milky white.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[("TOP", "from above, lit"), ("SET", "unlit, at an angle"), ("B_BT", "lit in the dark")],
    build=["Milky block with soft edges.", "Dark field 6 x 6 with the tooth sign."],
)
P.part(
    "key_cue",
    "Latching cue key",
    "button",
    dict(
        w=m(7.0, "black key", 0.15),
        d=m(7.1, "black key", 0.15),
        h=v(1.95, "TOP+TF", "raised place (CH A), headphone sign in two views", 0.25),
    ),
    dims=dict(
        opening_w=m(8.4, "opening", 0.12),
        opening_d=m(8.4, "opening", 0.12),
        opening_corner_r=m(0.8, "opening", 0.2),
        pressed_h=v(0.2, "B_CUE", "pressed in: about level with the plate", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -3], [0, 1.65], [0.12, 1.85], [0.35, 1.95]], w=7.0, d=7.1, r=0.4, colour="#131316")],
        base="top face",
        c="photo",
        src="TOP+SET",
        tol=0.2,
    ),
    look=dict(type="button", style="latching", cap_color="#131316", hole=dict(w=8.4, d=8.4)),
    material="black plastic",
    colour="#131316",
    finish="top with a leather-like grain, white headphone sign",
    motion=dict(kind="push and lock", axis="z", travel_mm=est(1.8, "raised to level", 0.6), positions=["A (out)", "B (in)"]),
    detail=["Out = channel A, in = channel B in the headphones."],
    refs=[("B_CUE", "pressed in, close"), ("SET", "raised, at an angle"), ("TOP", "from above")],
    build=["Block with soft edges and the headphone sign."],
)
P.part(
    "meter_strip",
    "Window of a level meter",
    "strip",
    dict(w=m(4.95, "window", 0.12), d=m(60.8, "window", 0.15), h=est(1.0, "hidden thickness", 0.5)),
    dims=dict(
        opening_w=m(4.95, "window", 0.12),
        opening_d=m(60.8, "window", 0.15),
        opening_corner_r=m(1.0, "corners", 0.3),
        below_top_face=v(0.1, "TOP+TF+TR", "about level with the plate: the lights show 0.65 of their sides", 0.25),
        edge_slope_w=m(0.5, "dark sloped edge all round", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -1.6], [0, -0.7], [0.5, -0.1]], w=4.7, d=60.5, r=1.0, colour="#08080a")],
        base="top face",
        c="photo",
        src="TOP+TF",
        tol=0.25,
    ),
    look=dict(type="strip"),
    material="black plastic",
    colour="#0f0f12",
    finish="satin",
    refs=[("TOP", "window"), ("SET", "at an angle")],
    build=["Black strip with sloped edges that fills the opening."],
)
for k, c, g in (("red", "#8a2f3e", "#e8203f"), ("yellow", "#8d8b52", "#ffd800"), ("green", "#4d7d6e", "#1fe070")):
    P.part(
        f"led_{k}",
        f"Level light, {k}",
        "led",
        dict(
            w=m(1.9, "block", 0.1),
            d=m(4.9, "block", 0.1),
            h=v(0.65, "TOP+TF+TR", "top over the plate, from three views; 1.0 from behind", 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(box=[1.9, 4.9, 1.25], at=[0, 0, -0.6], bevel=0.08, colour=g, glow=0.8)],
            base="top face",
            c="photo",
            src="TOP+REAR",
            tol=0.15,
        ),
        look=dict(type="led", colour=g),
        light=dict(colour=g, off_colour=c, where="the whole block"),
        material="tinted plastic",
        colour=c,
        finish="satin, milky",
        detail=["A rectangular block that stands up through the window."],
        refs=[("TOP", "lit"), ("SET", "unlit"), ("B_CUE", "unlit green, close")],
        build=["Plain block."],
    )

# ---- sockets and wall parts (heights count from the wall) ------------------------------------------------------------------
for k, c, n in (("white", "#f0f0ee", "left"), ("red", "#c91f2c", "right")):
    P.part(
        f"rca_{k}",
        f"RCA socket, {k} ({n})",
        "socket",
        dict(dia=r(8.05, "rolled front rim", 0.12), protrude=v(7.5, "TOP", "front rim over the rear wall", 0.2)),
        dims=dict(
            barrel_dia=v(7.7, "TOP+TR", "barrel", 0.2),
            insert_dia=r(5.95, "coloured ring", 0.1),
            hole_dia=r(3.6, "contact hole", 0.15),
            wall_hole_dia=r(11.2, "hole in the wall; the black block shows inside it", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[12.5, 0.8], at=[0, 0, -1.6], colour="#0c0c0e"),
                dict(cyl=[9.4, 1.3], at=[0, 0, -0.9], bevel=0.2, colour="#121215"),
                dict(
                    rz=[
                        [0, 0.3],
                        [3.85, 0.3],
                        [3.85, 5.9],
                        [4.02, 6.35],
                        [4.02, 6.9],
                        [3.8, 7.3],
                        [3.4, 7.5],
                        [2.98, 7.4],
                        [2.98, 2.0],
                        [0, 2.0],
                    ],
                    colour="#c4c2be",
                    metal=True,
                ),
                dict(rz=[[1.8, 1.8], [2.98, 1.8], [2.98, 7.2], [2.5, 7.15], [1.8, 6.6], [1.8, 1.8]], colour=c),
                dict(cyl=[3.6, 0.3], at=[0, 0, 1.9], colour="#0a0a0b"),
            ],
            base="rear wall",
            c="photo",
            src="REAR+TOP+TR",
            tol=0.2,
        ),
        look=dict(type="socket", style="rca"),
        material="nickel-plated metal, plastic insert",
        colour=c,
        finish="bright shell, glossy insert",
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
        detail=[
            "Bright shell with a thicker rolled front rim; the black block behind it fills most of the round hole and leaves a dark gap below."
        ],
        refs=[("REAR", "straight on"), ("TR", "length and rim"), ("B_SW", "close, at an angle")],
        build=["Turn the shell, set in the coloured ring.", "Black block in the hole of the wall."],
    )
P.part(
    "jack_35",
    "3.5 mm jack socket",
    "socket",
    dict(
        dia=v(5.0, "REAR+FRONT", "round black nose", 0.3), recess=v(0.4, "TR+TF", "nose lies a little behind the wall face", 0.5)
    ),
    dims=dict(wall_hole_dia=v(6.15, "REAR+FRONT", "round hole in the wall", 0.1), bore=r(3.6, "plug hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.8, 0.5], at=[0, 0, -9], colour="#030304"),
            dict(rz=[[1.8, -2], [2.5, -2], [2.5, -0.55], [2.35, -0.4], [1.95, -0.4], [1.8, -0.55], [1.8, -2]], colour="#17171a"),
        ],
        base="wall",
        c="photo",
        src="REAR+FRONT",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic",
    colour="#17171a",
    finish="satin",
    standard="jack_3_5mm",
    detail=["The nose does not sit exactly in the middle of the hole: 0.4 mm higher or lower on this unit."],
    refs=[("REAR", "AUX IN and REC OUT"), ("FRONT", "headphones"), ("TR", "at an angle"), ("B_SW", "close")],
    build=["Black tube just behind the wall, dark floor."],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=r(9.0, "metal shell", 0.12), hgt=r(3.15, "metal shell", 0.12)),
    dims=dict(
        wall_opening_w=r(9.86, "slot in the wall", 0.1),
        wall_opening_h=r(3.75, "slot in the wall", 0.1),
        shell_behind_wall=v(0.6, "TR+B_SW", "shell ends a little behind the wall face", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.4, 4.3, 0.5], r=2.1, at=[0, 0, -6], colour="#060607"),
            dict(box=[9.0, 3.15, 5], r=1.57, at=[0, 0, -5.6], colour="#b5b1a8", metal=True),
            dict(box=[8.4, 2.55, 6], r=1.27, at=[0, 0, -5.2], cut=True),
            dict(box=[6.7, 0.7, 4.0], r=0.1, at=[0, 0, -5.2], colour="#1b1f2a"),
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.2,
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#b5b1a8",
    finish="bright",
    standard="usb-c-receptacle",
    refs=[("REAR", "both straight on"), ("B_SW", "close")],
    build=["Oval steel shell with a flat tongue, in a slightly larger slot."],
)
P.part(
    "power_key",
    "Power key with chrome ring",
    "button",
    dict(dia=r(13.85, "chrome ring", 0.12), h=v(1.4, "TR", "inner edge of the ring over the wall", 0.3)),
    dims=dict(
        ring_inner_dia=r(10.0, "inner edge", 0.12),
        cap_dia=r(9.0, "red cap", 0.15),
        cap_below_wall=v(0.5, "TR+B_PW", "face of the cap when it is pressed in (ON)", 0.7),
        rim_h=v(0.4, "TR", "outer edge of the ring", 0.25),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [5.0, -3],
                    [6.6, -0.05],
                    [6.92, 0],
                    [6.92, 0.35],
                    [6.75, 0.45],
                    [5.15, 1.35],
                    [5.0, 1.4],
                    [4.85, 1.25],
                    [4.8, -3],
                    [5.0, -3],
                ],
                colour="#cfcbc6",
                metal=True,
            ),
            dict(rz=[[0, -3], [4.5, -3], [4.5, -0.75], [4.3, -0.55], [0, -0.5]], colour="#b80f22"),
        ],
        base="rear wall",
        c="photo",
        src="REAR+TR",
        tol=0.3,
    ),
    look=dict(type="button", style="latching", cap_color="#b80f22"),
    material="chrome-plated ring, red cap",
    colour="#b80f22",
    finish="mirror ring with a wide slope; cap satin like red anodised metal",
    motion=dict(kind="push and lock", axis="y", travel_mm=est(2, "usual latching key", 1), positions=["ON (in)", "OFF (out)"]),
    detail=[
        "The cap lies deep inside the ring, so it cannot be hit by chance.",
        "Its light, if any, is not shown in any picture.",
    ],
    refs=[("REAR", "straight on"), ("TR", "ring and depth"), ("B_PW", "close"), ("B_SW", "at an angle")],
    build=["Turn the sloped ring.", "Red cap inside, below the ring."],
    unknown=["how far the cap comes out when OFF"],
)
TEETH = [
    [
        round((4.03 if i % 4 in (1, 2) else 3.8) * math.cos(math.radians(2.5 * i)), 3),
        round((4.03 if i % 4 in (1, 2) else 3.8) * math.sin(math.radians(2.5 * i)), 3),
    ]
    for i in range(144)
]
HEX = [
    [round(5.6 / math.sqrt(3) * math.cos(math.radians(60 * i)), 3), round(5.6 / math.sqrt(3) * math.sin(math.radians(60 * i)), 3)]
    for i in range(6)
]
P.part(
    "gnd_post",
    "Earth post with knurled nut",
    "terminal",
    dict(dia=r(8.05, "over the teeth", 0.12), protrude=v(11.05, "TOP", "end over the rear wall", 0.25)),
    dims=dict(
        knurl_from=v(6.5, "TOP", "start of the teeth", 0.2),
        neck_dia=v(6.5, "TOP", "smooth neck", 0.2),
        washers_from=v(3.1, "TOP+TR", "two thin washers", 0.4),
        washer_dia=v(7.7, "TR", "washers", 0.3),
        hex_across_flats=v(5.6, "TR", "nut at the wall", 0.5),
        stud_dia=r(2.5, "end of the stud", 0.15),
        teeth=est(36, "counted on half of the nut only", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.2, 0.6], colour="#b9b6b0", metal=True),
            dict(xy=HEX, h=2.5, at=[0, 0, 0.6], colour="#a9a59d", metal=True),
            dict(cyl=[7.7, 0.7], at=[0, 0, 3.1], bevel=0.15, colour="#c4c4c4", metal=True),
            dict(cyl=[7.5, 0.8], at=[0, 0, 3.9], bevel=0.15, colour="#c4c4c4", metal=True),
            dict(cyl=[6.5, 1.8], at=[0, 0, 4.7], colour="#b5b0a6", metal=True),
            dict(xy=TEETH, h=4.55, at=[0, 0, 6.5], colour="#a8a49b", metal=True, holes=[circ(0, 0, 3.8, 24)]),
            dict(
                rz=[[0, 6.5], [1.9, 6.5], [1.9, 10.7], [1.3, 10.7], [1.2, 10.9], [0.7, 11.1], [0, 11.15]],
                colour="#cfccc6",
                metal=True,
            ),
        ],
        base="rear wall",
        c="photo",
        src="TOP+REAR+TR",
        tol=0.3,
    ),
    look=dict(type="terminal", style="ground_post"),
    material="nickel-plated metal",
    colour="#a8a49b",
    finish="bright, warm grey; end face with fine turned rings",
    detail=[
        "From the wall: washer, hexagon nut, two washers, smooth neck, knurled nut; the round end of the stud shows in its middle."
    ],
    motion=dict(kind="screw", axis="out of the wall", range_deg=None),
    refs=[("REAR", "end face"), ("TOP", "length and teeth"), ("TR", "all steps"), ("B_SW", "close")],
    build=["Stack the washers and nuts on the stud.", "Teeth round the outer nut."],
)
P.part(
    "switch_front",
    "Slide switch of the front",
    "switch",
    dict(
        w=f(7.1, "opening in the wall", 0.1),
        hgt=f(4.2, "opening in the wall", 0.1),
        protrude=v(3.3, "TF", "end of the lever over the wall", 0.3),
    ),
    dims=dict(
        lever_w=f(3.25, "lever", 0.12),
        lever_h=f(3.1, "lever", 0.15),
        ribs=v(3, "TF", "points of the ribbed end", 0),
        rib_l=v(1.3, "TF", "ribbed part", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[7.6, 4.6, 0.5], at=[0, 0, -2.6], colour="#6f6a5c", metal=True),
            dict(box=[3.6, 3.1, 0.4], at=[0, 0.1, -2.2], colour="#0b0b0c"),
            dict(box=[3.1, 3.1, 4.2], at=[-1.5, -0.45, -2.2], colour="#141416"),
        ]
        + [
            dict(
                pts=[
                    [-1.55 + 1.033 * i, 1.9],
                    [-0.52 + 1.033 * i, 1.9],
                    [-0.65 + 1.033 * i, 2.6],
                    [-1.035 + 1.033 * i, 3.3],
                    [-1.42 + 1.033 * i, 2.6],
                ],
                d=3.1,
                at=[-1.5, -0.45, 0],
                colour="#19191c",
            )
            for i in range(3)
        ],
        base="front wall",
        c="photo",
        src="FRONT+TF",
        tol=0.25,
    ),
    look=dict(type="switch", style="slide_2way", positions=2, body_color="#141416"),
    material="black plastic lever in a small steel frame",
    colour="#141416",
    finish="satin",
    motion=dict(kind="slide left and right", travel_mm=est(3, "room beside the lever", 0.5)),
    detail=[
        "Drawn with the lever at its left stop, as in the photos.",
        "Bare steel frame and a red-brown board show beside and below the lever.",
    ],
    refs=[("FRONT", "straight on"), ("TF", "length"), ("B_CF", "close, one at each stop"), ("BOT", "ribbed ends from below")],
    build=["Dark opening with a steel frame behind it.", "Black lever with a pointed, ribbed end."],
)
P.part(
    "switch_rear",
    "Three-way slide switch of the rear",
    "switch",
    dict(
        w=r(8.2, "opening in the wall", 0.1),
        hgt=r(3.6, "opening in the wall", 0.1),
        protrude=v(4.1, "TR", "end of the lever over the wall", 0.5),
    ),
    dims=dict(
        lever_w=r(3.05, "lever", 0.12), lever_h=r(3.3, "lever", 0.15), grid=r(3, "three by three small squares on the end", 0)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.8, 4.2, 0.5], at=[0, 0, -2.6], colour="#5d5644", metal=True),
            dict(box=[4.0, 2.7, 0.4], at=[1.2, -0.3, -2.2], colour="#0b0b0c"),
            dict(box=[3.05, 3.3, 5.9], at=[-2.3, 0, -2.2], colour="#141416"),
        ]
        + [
            dict(box=[0.75, 0.8, 0.4], at=[-2.3 + 0.95 * i, 1.02 * j, 3.7], colour="#1c1c1f")
            for i in (-1, 0, 1)
            for j in (-1, 0, 1)
        ],
        base="rear wall",
        c="photo",
        src="REAR+TR",
        tol=0.3,
    ),
    look=dict(type="switch", style="slide_3way", positions=3, body_color="#141416"),
    material="black plastic lever",
    colour="#141416",
    finish="satin",
    motion=dict(
        kind="slide left and right",
        positions=["LI", "USB/DVS", "PH"],
        travel_mm=est(4.6, "room beside the lever, two steps", 0.6),
    ),
    detail=[
        "Drawn at LI, as in the photos: the left end seen from behind.",
        "The end of the lever is a grid of nine small squares.",
    ],
    refs=[("REAR", "straight on"), ("B_SW", "close, lever at LI"), ("TR", "length")],
    build=["Dark opening, lever with a grid of nine squares."],
)
P.part(
    "cable_usb",
    "USB-C cable, white (in the box)",
    "cable",
    dict(w=est(60, "coiled for the picture", 30), d=est(60, "coiled for the picture", 30), h=est(8, "coiled for the picture", 4)),
    dims=dict(
        cable_dia=est(3.6, "compared with the plugs on the photo", 0.6), plug_w=est(8.3, "metal part of every USB-C plug", 0.2)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                path=[
                    [
                        round(28 * math.cos(math.radians(15 * i)), 2),
                        round(28 * math.sin(math.radians(15 * i)), 2),
                        round(2 + i * 0.06, 2),
                    ]
                    for i in range(47)
                ],
                dia=3.6,
                colour="#ececf0",
            ),
            dict(box=[11, 24, 6], r=2, at=[28, 14, 1], colour="#f0f0f4"),
            dict(box=[8.3, 7, 2.5], r=1.2, at=[28, 29, 2.8], colour="#b5b1a8", metal=True),
        ],
        base="desk",
        c="photo",
        src="SET",
        tol=10,
    ),
    look=dict(type="cable"),
    material="white plastic",
    colour="#ececf0",
    finish="satin",
    detail=["USB-C on both ends. Two of them lie in the box on two sets of photos; the maker lists one."],
    refs=[("SET", "beside the mixer"), ("BOX", "contents of the box")],
    build=["Loose piece, only for a picture with accessories."],
    unknown=["length"],
)

# ---- placement -----------------------------------------------------------------------------------------------------------
P.place(
    "case",
    "case",
    photo(xc, "FRONT", "middle of the case", 0.1),
    photo(round(yc, 2), "FRONT+REAR", "middle of the case", 0.1),
    FOOT,
)
P.place("top_cover", "cover", float(W) / 2, float(D) / 2, H - T, parent="case")
P.place(
    "front_panel",
    "front_panel",
    photo(xc, "FRONT", "between the sides", 0.2),
    CY1 - 1.0,
    photo(pzc, "FRONT", "middle of the panel", 0.3),
    face="front",
    parent="case",
)
P.place(
    "rear_panel",
    "rear_panel",
    photo(xc, "REAR", "between the sides", 0.2),
    CY0 + 1.0,
    photo(pzc, "REAR", "middle of the panel", 0.3),
    face="rear",
    parent="case",
)
for i, (x, y) in enumerate(((88.0, 18.8), (15.7, 19.8), (87.7, 163.9), (16.3, 163.9)), 1):
    P.place("foot", f"foot_{i}", v(x, "BOT", "middle of the foot", 0.4), v(y, "BOT", "middle of the foot", 0.4), 0, parent="case")
P.place("type_label", "type_label", v(55.35, "BOT", "middle", 0.4), v(45.75, "BOT", "middle", 0.4), FOOT - 0.12, parent="case")
for i, (x, y) in enumerate(((10.1, 22.3), (94.95, 22.2), (10.2, 94.1), (94.95, 94.0), (10.3, 172.2), (94.9, 172.4)), 1):
    P.place(
        "screw_top",
        f"cover_screw_{i}",
        m(x, "middle of the head", 0.2),
        m(y, "middle of the head", 0.2),
        H,
        face="top",
        parent="cover",
    )
SIDE = [(7.6, 34.5), (7.7, 13.6), (27.9, 32.1), (100.6, 32.1), (159.8, 32.2), (174.2, 34.6), (174.2, 13.5)]
for face, x, s in (("left", CX0, "AB2+Q4"), ("right", CX1, "SET+Q9")):
    for i, (y, z) in enumerate(SIDE, 1):
        P.place(
            "screw_side",
            f"{face}_screw_{i}",
            x,
            v(y, s, "middle of the head", 0.4),
            v(z, s, "middle of the head", 0.4),
            face=face,
            parent="case",
        )
for i, y in enumerate((7.7, 173.9), 1):
    P.place(
        "screw_side",
        f"bottom_screw_{i}",
        v(52.75, "BOT", "middle of the head", 0.3),
        v(y, "BOT", "middle of the head", 0.3),
        FOOT,
        axis=(0, 0, -1),
        parent="case",
    )
for i, (x, z) in enumerate(((61.6, 23.4), (20.6, 23.6)), 1):
    P.place(
        "screw_rear",
        f"rear_screw_{i}",
        r(x, "middle of the head", 0.15),
        CY0,
        r(z, "middle of the head", 0.15),
        face="rear",
        parent="rear_panel",
    )

KN = [
    ("gain_a", 21.63, 36.97, "Gain, channel A", "GAIN", "1"),
    ("treble_a", 21.55, 63.13, "Treble, channel A", "TREBLE", "2"),
    ("bass_a", 21.49, 89.33, "Bass, channel A", "BASS", "3"),
    ("gain_b", 83.12, 36.97, "Gain, channel B", "GAIN", "1"),
    ("treble_b", 83.05, 63.17, "Treble, channel B", "TREBLE", "2"),
    ("bass_b", 83.0, 89.41, "Bass, channel B", "BASS", "3"),
    ("bt_aux", 52.3, 54.58, "Bluetooth and aux volume", "BT/AUX", "5"),
    ("main", 52.23, 80.79, "Main volume", "MAIN", "6"),
    ("cue_mix", 52.15, 105.49, "Headphones mix", "CUE MIX", "7"),
    ("filter_a", 21.39, 115.47, "Filter, channel A", "FILTER", "4"),
    ("filter_b", 82.89, 115.61, "Filter, channel B", "FILTER", "4"),
]
for id, x, y, n, l, q in KN:
    P.put(
        "knob_filter" if "filter" in id else "knob_small",
        f"mixer.{id}",
        (m(x, "middle of the printed ring", 0.15), m(y, "middle of the printed ring", 0.15)),
        "mixer",
        n,
        label=l,
        manual_ref=q,
    )
P.put(
    "key_bt",
    "mixer.bt_pairing",
    (m(52.55, "middle of the key", 0.12), m(31.5, "middle of the key", 0.12)),
    "mixer",
    "Bluetooth pairing",
    cap_icon="tooth",
    manual_ref="10",
)
P.put(
    "key_cue",
    "mixer.cue_select",
    (m(52.4, "middle of the key", 0.15), m(122.0, "middle of the key", 0.15)),
    "mixer",
    "Headphones cue: channel A or B",
    cap_icon="headphones",
    manual_ref="11",
)
LY = [round(30.4 + 10.15 * i, 2) for i in range(6)]
for s, x, xw in (("a", 37.1, 37.25), ("b", 67.45, 67.6)):
    P.place(
        "meter_strip",
        f"meter_strip_{s}",
        m(xw, "middle of the window", 0.12),
        m(55.7, "middle of the window", 0.12),
        H,
        face="top",
        parent="cover",
    )
    for i, y in enumerate(LY):
        P.place(
            "led_" + ("red", "yellow", "yellow", "green", "green", "green")[i],
            f"led_{s}_{i + 1}",
            m(x, "middle of the block", 0.1),
            m(y, "middle of the block", 0.1),
            H,
            parent=f"meter_strip_{s}",
        )
    P.control_of(
        [f"meter_strip_{s}"] + [f"led_{s}_{i}" for i in range(1, 7)],
        f"mixer.meter_{s}",
        (m(xw, "middle of the window", 0.12), m(55.7, "middle of the window", 0.12)),
        "mixer",
        f'Level meter, {"left" if s == "a" else "right"} column',
        "led_meter",
        c="photo",
        src="TOP",
        tol=0.12,
        w=4.95,
        d=60.8,
        leds=dict(
            count=6,
            columns_x=[x],
            y0=30.4,
            pitch_mm=10.15,
            w=1.9,
            d=4.9,
            colors=["#e8203f", "#ffd800", "#ffd800", "#1fe070", "#1fe070", "#1fe070"],
        ),
        manual_ref="9",
    )
P.place(
    "crossfader_dust_lips",
    "crossfader_dust_lips",
    m(52.45, "middle of the slot", 0.1),
    m(161.7, "middle of the slot", 0.1),
    H,
    parent="cover",
)
P.place(
    "crossfader_stem",
    "crossfader_stem",
    m(51.05, "as the cap", 0.15),
    m(161.7, "middle of the slot", 0.2),
    H - 4,
    parent="crossfader_dust_lips",
)
P.place(
    "crossfader_cap",
    "crossfader_cap",
    f(51.05, "middle of the cap on the photo; middle of the scale is 51.9", 0.15),
    m(162.0, "middle of the cap", 0.4),
    H + 1.5,
    parent="crossfader_stem",
)
P.control_of(
    ["crossfader_cap", "crossfader_stem", "crossfader_dust_lips"],
    "mixer.crossfader",
    (f(51.05, "middle of the cap", 0.15), m(162.0, "middle of the cap", 0.4)),
    "mixer",
    "Crossfader",
    "crossfader",
    c="photo",
    src="FRONT+TOP",
    tol=0.2,
    orientation="horizontal",
    cap=dict(w=8.0, d=20.3, h=14.5, color="#17171a", line=True, line_color="#dfe3ea"),
    slot=dict(y=161.7, x0=26.1, x1=78.8, w=3.6),
    travel_mm=45,
    manual_ref="8",
)
for id, x, n, l, q in (
    ("cue_volume", 17.95, "Headphones volume", "CUE VOL", "22"),
    ("cf_curve", 88.3, "Crossfader curve", "CF CURVE", "23"),
):
    P.put(
        "knob_front",
        f"front.{id}",
        (
            v(x, "FRONT+TOP", "axis of the knob; the printed ring sits 0.7 mm further left", 0.3),
            f(16.4, "axis of the knob", 0.25),
        ),
        "front",
        n,
        face="front",
        face_y=CY1,
        label=l,
        manual_ref=q,
    )
P.put(
    "jack_35",
    "front.phones",
    (f(32.6, "middle of the hole", 0.25), f(12.5, "middle of the hole", 0.25)),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    face_y=CY1,
    manual_ref="24",
)
for id, x, n, l, q, pos in (
    ("cf_reverse", 47.5, "Crossfader reverse", "CF REVERSE", "25", ["OFF", "ON"]),
    ("source", 64.6, "Source of the USB socket", "SOURCE", "26", ["computer", "phone"]),
):
    P.put(
        "switch_front",
        f"front.{id}",
        (f(x, "middle of the opening", 0.1), f(12.9, "middle of the opening", 0.1)),
        "front",
        n,
        face="front",
        face_y=CY1,
        label=l,
        positions_text=pos,
        shown_at=pos[0],
        manual_ref=q,
    )
for x, id, l in RCAS:
    for k, z, c in (("l", 30.6, "white"), ("r", 16.6, "red")):
        P.put(
            f"rca_{c}",
            f"rear.{id}_{k}",
            (r(x, "middle of the shell", 0.25), r(z, "middle of the shell", 0.25)),
            "rear",
            f'{l} {"out" if id == "main" else "in"}, {"left" if k == "l" else "right"}',
            face="rear",
            face_y=CY0,
            label=l,
            manual_ref={"ch_a": "15", "ch_b": "16", "main": "17"}[id],
        )
for id, x, n, l, q in (("aux", 54.6, "Aux in, 3.5 mm", "AUX IN", "20"), ("rec", 40.45, "Rec out, 3.5 mm", "REC OUT", "21")):
    P.put(
        "jack_35",
        f"rear.{id}",
        (r(x, "middle of the nose", 0.15), r(32.3, "middle of the nose", 0.3)),
        "rear",
        n,
        face="rear",
        face_y=CY0,
        label=l,
        manual_ref=q,
    )
P.put(
    "gnd_post",
    "rear.gnd",
    (r(47.95, "axis", 0.2), r(22.9, "axis", 0.2)),
    "rear",
    "Earth post",
    face="rear",
    face_y=CY0,
    manual_ref="19",
)
P.put(
    "power_key",
    "rear.power",
    (r(91.45, "middle of the ring", 0.15), r(27.7, "middle of the ring", 0.15)),
    "rear",
    "Power",
    face="rear",
    face_y=CY0,
    label="ON/OFF",
    manual_ref="12",
)
for id, x, n, q in (("usb_power", 93.8, "USB-C, power", "13"), ("usb_host", 81.7, "USB-C, computer or phone", "14")):
    P.put(
        "usb_c",
        f"rear.{id}",
        (r(x, "middle of the slot", 0.12), r(11.3, "middle of the slot", 0.12)),
        "rear",
        n,
        face="rear",
        face_y=CY0,
        manual_ref=q,
    )
P.put(
    "switch_rear",
    "rear.line_phono",
    (r(48.5, "middle of the opening", 0.12), r(12.8, "middle of the opening", 0.12)),
    "rear",
    "Input type: line, USB/DVS or phono",
    face="rear",
    face_y=CY0,
    positions_text=["LI", "USB/DVS (LINE SOURCE)", "PH"],
    shown_at="LI",
    manual_ref="18",
)
P.place("cable_usb", "cable_usb_1", 180, 60, 0, shown=False, note="loose, in the box")
P.place("cable_usb", "cable_usb_2", 180, 140, 0, shown=False, note="loose, in the box")

# ---- printing: places read at half brightness on the flat photos -------------------------------------------------------------
READS = {
    "top": [
        ("CHANNEL A", [15.1, 14.7, 28.2, 17.0]),
        ("CHANNEL B", [76.4, 14.6, 89.85, 16.95]),
        ("GAIN", [18.85, 23.85, 24.4, 26.2]),
        ("GAIN", [80.3, 23.9, 85.9, 26.2]),
        ("TREBLE", [17.05, 50.0, 25.95, 52.3]),
        ("TREBLE", [78.6, 50.05, 87.45, 52.4]),
        ("BASS", [18.4, 76.25, 24.6, 78.55]),
        ("BASS", [79.85, 76.3, 86.05, 78.65]),
        ("FILTER", [17.6, 102.15, 25.3, 104.5]),
        ("FILTER", [79.15, 102.25, 86.75, 104.6]),
        ("BT/AUX", [47.85, 41.6, 56.7, 44.0]),
        ("MAIN", [49.2, 67.95, 55.4, 70.3]),
        ("CUE MIX", [47.2, 94.15, 57.05, 96.5]),
        ("CUE", [45.6, 112.55, 49.75, 114.75]),
        ("MAIN", [54.1, 112.7, 59.7, 114.8]),
        ("LPF", [13.7, 124.95, 18.0, 127.25]),
        ("HPF", [24.45, 124.95, 29.0, 127.25]),
        ("LPF", [75.15, 125.1, 79.55, 127.35]),
        ("HPF", [85.95, 125.1, 90.45, 127.4]),
        ("A", [43.6, 122.2, 44.9, 124.05]),
        ("B", [59.25, 122.25, 60.4, 124.05]),
        ("PTB2", [40.1, 133.05, 63.9, 139.8]),
        ("COMPACT DVS MIXER", [35.05, 141.45, 69.0, 144.05]),
        ("DVS ENABLED", [82.7, 163.25, 99.8, 164.7]),
        ("-", [16.95, 43.55, 17.8, 43.8]),
        ("+", [25.2, 43.2, 26.2, 44.2]),
        ("-", [16.45, 70.25, 17.45, 70.6]),
        ("+", [25.45, 69.9, 26.0, 70.95]),
        ("-", [16.4, 96.5, 17.3, 96.8]),
        ("+", [25.3, 96.1, 25.9, 97.25]),
        ("-", [78.45, 43.55, 79.3, 43.85]),
        ("+", [86.65, 43.25, 87.65, 44.25]),
        ("-", [77.95, 70.3, 78.9, 70.65]),
        ("+", [86.9, 69.95, 87.6, 71.05]),
        ("-", [77.9, 96.6, 78.85, 96.9]),
        ("+", [86.9, 96.15, 87.5, 97.3]),
        ("-", [47.55, 61.15, 48.45, 61.4]),
        ("+", [56.05, 60.8, 56.85, 61.85]),
        ("-", [47.75, 87.45, 48.45, 87.7]),
        ("+", [55.8, 87.05, 56.7, 88.05]),
    ],
    "front": [
        ("CUE VOL", [12.05, 25.25, 22.05, 27.65]),
        ("CF CURVE", [81.75, 25.35, 93.3, 27.8]),
        ("CF REVERSE", [41.65, 16.65, 52.95, 18.55]),
        ("SOURCE", [60.75, 16.6, 68.15, 18.6]),
        ("OFF", [39.95, 12.25, 43.35, 14.1]),
        ("ON", [51.4, 12.25, 54.0, 14.15]),
        ("PTB2", [40.25, 25.35, 64.3, 32.2]),
        ("-", [13.3, 10.3, 14.2, 10.55]),
        ("+", [19.95, 9.95, 21.1, 11.0]),
    ],
    "rear": [
        ("AUX IN", [51.35, 26.75, 57.6, 28.6]),
        ("REC OUT", [36.5, 26.8, 44.35, 28.65]),
        ("ON/OFF", [88.2, 17.45, 95.55, 19.35]),
        ("LI", [54.2, 11.55, 55.9, 13.35]),
        ("PH", [40.28, 11.6, 42.86, 13.45]),
        ("USB/DVS (LINE SOURCE)", [36.1, 7.25, 60.25, 9.4]),
        ("PHONO/LINE INPUTS", [35.35, 37.8, 60.4, 39.8]),
    ],
    "bars": [("CH B", [66.0, 37.7, 71.2, 39.9]), ("CH A", [24.6, 37.75, 29.75, 39.9]), ("MAIN", [10.05, 37.75, 16.1, 40.0])],
}
SIGNS = {
    "hp_front": {
        "outlines": [
            [
                [31.07, 20.28],
                [30.52, 19.73],
                [30.21, 18.96],
                [30.28, 18.06],
                [30.41, 17.54],
                [30.67, 16.97],
                [30.88, 16.72],
                [31.14, 16.61],
                [31.33, 16.62],
                [31.54, 16.84],
                [31.53, 17.97],
                [31.39, 18.17],
                [31.31, 18.16],
                [31.16, 18.29],
                [30.79, 18.24],
                [30.71, 18.42],
                [30.72, 19.11],
                [30.91, 19.48],
                [31.28, 19.84],
                [31.64, 20.03],
                [32.36, 20.11],
                [32.91, 19.96],
                [33.18, 19.79],
                [33.44, 19.52],
                [33.73, 18.66],
                [33.69, 18.33],
                [33.57, 18.21],
                [33.41, 18.29],
                [33.02, 18.23],
                [32.81, 17.86],
                [32.87, 17.71],
                [32.81, 17.59],
                [32.81, 17.04],
                [32.92, 16.77],
                [33.19, 16.61],
                [33.53, 16.72],
                [33.94, 17.44],
                [34.14, 18.29],
                [34.14, 18.96],
                [33.88, 19.63],
                [33.17, 20.33],
                [32.96, 20.44],
                [32.74, 20.44],
                [32.53, 20.58],
                [31.94, 20.59],
            ]
        ]
    },
    "laptop": {
        "outlines": [
            [
                [56.77, 14.67],
                [56.73, 14.19],
                [56.81, 14.06],
                [56.89, 14.14],
                [56.91, 14.43],
                [57.09, 14.56],
                [57.96, 14.51],
                [58.24, 14.61],
                [59.58, 14.54],
                [59.66, 14.46],
                [59.71, 14.06],
                [59.64, 12.77],
                [59.56, 12.69],
                [58.86, 12.64],
                [56.97, 12.71],
                [56.89, 12.79],
                [56.98, 13.92],
                [56.89, 14.14],
                [56.81, 14.06],
                [56.81, 13.69],
                [56.71, 13.09],
                [56.84, 12.57],
                [56.56, 12.01],
                [56.53, 11.77],
                [56.74, 11.71],
                [57.28, 11.74],
                [57.52, 11.67],
                [58.47, 11.67],
                [58.56, 11.76],
                [58.66, 11.89],
                [58.28, 11.81],
                [57.84, 11.91],
                [57.96, 12.11],
                [58.66, 12.11],
                [58.74, 12.03],
                [58.66, 11.89],
                [58.56, 11.76],
                [59.14, 11.68],
                [59.96, 11.71],
                [60.03, 11.77],
                [59.99, 11.96],
                [59.69, 12.44],
                [59.79, 12.59],
                [59.84, 13.44],
                [59.77, 14.68],
                [56.99, 14.74],
            ]
        ]
    },
    "bolt": {
        "outlines": [
            [
                [69.56, 14.14],
                [69.27, 14.08],
                [68.82, 13.23],
                [68.86, 13.16],
                [69.04, 13.18],
                [69.11, 13.11],
                [69.11, 12.94],
                [68.83, 12.32],
                [69.48, 12.98],
                [69.53, 13.18],
                [69.47, 13.29],
                [69.64, 13.28],
                [69.73, 13.37],
                [69.68, 13.48],
                [69.46, 13.57],
                [69.62, 14.04],
            ]
        ]
    },
    "phone": {
        "outlines": [
            [
                [70.86, 14.64],
                [70.76, 14.16],
                [70.91, 14.08],
                [71.12, 14.34],
                [72.21, 14.31],
                [72.34, 14.22],
                [72.28, 13.83],
                [72.36, 13.61],
                [72.36, 12.44],
                [72.27, 12.11],
                [71.19, 12.04],
                [70.96, 12.18],
                [70.99, 13.66],
                [70.91, 14.08],
                [70.76, 14.16],
                [70.81, 11.84],
                [70.88, 11.72],
                [71.24, 11.66],
                [72.26, 11.66],
                [72.44, 11.79],
                [72.49, 12.29],
                [72.49, 14.01],
                [72.39, 14.56],
                [72.23, 14.68],
            ]
        ]
    },
    "x": {
        "outlines": [
            [
                [83.08, 10.98],
                [83.07, 10.78],
                [83.28, 10.79],
                [83.51, 10.66],
                [83.67, 10.36],
                [83.59, 10.12],
                [83.32, 9.83],
                [83.22, 9.57],
                [83.29, 9.51],
                [83.61, 9.56],
                [83.81, 9.92],
                [83.91, 9.96],
                [84.22, 9.57],
                [84.52, 9.52],
                [84.38, 9.87],
                [84.14, 10.14],
                [84.09, 10.41],
                [84.28, 10.69],
                [84.67, 10.72],
                [84.68, 10.97],
                [84.28, 11.03],
                [84.12, 10.98],
                [84.09, 10.86],
                [83.97, 10.82],
                [83.98, 10.61],
                [83.51, 11.04],
            ]
        ]
    },
    "table": {
        "outlines": [
            [
                [90.11, 11.01],
                [90.07, 10.82],
                [90.39, 10.53],
                [90.07, 9.63],
                [90.12, 9.52],
                [90.39, 9.54],
                [90.81, 10.63],
                [90.94, 10.76],
                [91.19, 10.78],
                [91.71, 10.76],
                [91.91, 10.66],
                [92.17, 9.83],
                [92.38, 9.52],
                [92.53, 9.53],
                [92.54, 9.76],
                [92.39, 10.19],
                [92.26, 10.28],
                [92.21, 10.99],
                [90.71, 11.09],
            ]
        ]
    },
    "plug": {
        "outlines": [
            [
                [96.24, 7.46],
                [96.18, 7.07],
                [95.29, 7.06],
                [95.08, 6.62],
                [94.83, 6.37],
                [94.16, 6.06],
                [92.74, 6.06],
                [92.61, 6.19],
                [92.57, 6.49],
                [92.04, 6.43],
                [91.51, 6.61],
                [91.57, 6.93],
                [92.46, 6.97],
                [92.54, 7.17],
                [92.51, 7.41],
                [92.38, 7.54],
                [91.64, 7.66],
                [91.48, 7.81],
                [91.52, 7.93],
                [91.69, 8.09],
                [92.53, 8.21],
                [92.62, 8.48],
                [92.79, 8.59],
                [94.11, 8.59],
                [94.91, 8.19],
                [95.32, 7.56],
                [96.19, 7.52],
            ]
        ]
    },
    "laptop_r": {
        "outlines": [
            [[82.01, 6.24], [82.19, 5.96], [82.14, 5.68], [82.01, 5.74]],
            [
                [82.97, 8.63],
                [83.31, 8.69],
                [83.53, 8.59],
                [83.61, 8.72],
                [83.74, 8.64],
                [85.81, 8.69],
                [85.93, 8.63],
                [86.04, 8.46],
                [85.96, 6.42],
                [84.84, 5.93],
                [84.76, 6.01],
                [84.27, 6.04],
                [84.04, 5.89],
                [84.11, 5.79],
                [84.76, 5.79],
                [84.84, 5.93],
                [85.96, 6.42],
                [86.18, 6.03],
                [86.23, 5.72],
                [86.16, 5.66],
                [82.71, 5.68],
                [82.66, 5.81],
                [82.91, 6.39],
                [82.86, 7.21],
                [82.94, 7.47],
                [82.91, 7.91],
                [83.02, 8.07],
                [83.03, 8.07],
                [83.11, 6.72],
                [83.17, 6.66],
                [83.78, 6.61],
                [85.79, 6.73],
                [85.91, 7.24],
                [85.91, 7.96],
                [85.77, 8.39],
                [85.61, 8.46],
                [85.34, 8.46],
                [85.24, 8.38],
                [84.91, 8.46],
                [84.14, 8.41],
                [84.04, 8.48],
                [83.54, 8.51],
                [83.16, 8.38],
                [83.03, 8.07],
                [83.02, 8.07],
                [82.92, 8.22],
            ],
        ]
    },
    "slash_r": {
        "outlines": [
            [
                [80.31, 8.03],
                [80.78, 7.18],
                [80.73, 7.07],
                [80.44, 6.94],
                [80.54, 6.54],
                [80.73, 6.23],
                [80.69, 6.13],
                [80.31, 6.44],
            ],
            [
                [80.96, 8.67],
                [81.13, 8.57],
                [81.39, 8.01],
                [81.39, 7.84],
                [81.63, 7.48],
                [81.59, 7.29],
                [82.19, 5.96],
                [82.14, 5.68],
                [81.97, 5.82],
                [81.21, 7.54],
                [81.04, 8.18],
                [80.91, 8.39],
            ],
        ]
    },
    "bolt_r": {
        "outlines": [
            [
                [79.74, 8.29],
                [80.06, 8.29],
                [80.28, 8.13],
                [80.41, 7.77],
                [80.78, 7.18],
                [80.73, 7.07],
                [80.44, 6.94],
                [80.59, 6.39],
                [80.73, 6.23],
                [80.69, 6.13],
                [80.07, 6.72],
                [79.57, 7.42],
                [79.79, 7.72],
                [79.66, 8.14],
            ]
        ]
    },
    "phone_r": {
        "outlines": [
            [
                [78.76, 8.64],
                [78.89, 8.51],
                [78.92, 8.06],
                [78.84, 7.69],
                [78.94, 6.04],
                [78.82, 5.92],
                [78.84, 5.76],
                [78.56, 5.66],
                [77.39, 5.66],
                [77.26, 5.76],
                [77.16, 6.14],
                [77.37, 6.21],
                [77.47, 6.11],
                [77.93, 6.06],
                [78.64, 6.13],
                [78.66, 8.11],
                [78.58, 8.19],
                [77.49, 8.26],
                [77.41, 8.18],
                [77.39, 7.59],
                [77.31, 7.32],
                [77.38, 7.23],
                [77.37, 6.21],
                [77.16, 6.14],
                [77.21, 8.56],
                [77.37, 8.68],
            ]
        ]
    },
    "key_in": {
        "outlines": [
            [
                [99.09, 17.86],
                [99.04, 17.56],
                [98.93, 17.67],
                [98.81, 17.56],
                [96.89, 17.51],
                [96.76, 17.79],
                [96.82, 17.98],
                [97.09, 18.03],
                [97.16, 18.32],
                [98.09, 18.24],
                [98.34, 18.32],
                [98.44, 18.24],
                [98.74, 18.24],
                [98.81, 18.07],
                [99.02, 17.98],
            ]
        ]
    },
    "key_out": {
        "outlines": [
            [
                [86.68, 18.93],
                [86.69, 18.06],
                [86.94, 17.91],
                [86.99, 17.59],
                [86.93, 17.52],
                [84.89, 17.46],
                [84.72, 17.53],
                [84.66, 17.89],
                [84.84, 18.02],
                [84.96, 18.24],
                [84.91, 18.51],
                [84.98, 18.93],
                [85.14, 18.99],
                [86.61, 18.99],
            ]
        ]
    },
    "gnd": {
        "outlines": [
            [
                [46.96, 16.11],
                [47.09, 16.24],
                [47.57, 16.16],
                [47.91, 16.19],
                [48.02, 15.94],
                [47.97, 15.87],
                [47.57, 15.87],
                [47.41, 15.96],
                [47.04, 15.91],
            ],
            [
                [45.96, 16.71],
                [46.04, 16.79],
                [46.79, 16.84],
                [48.86, 16.82],
                [48.98, 16.77],
                [48.99, 16.56],
                [48.91, 16.48],
                [46.97, 16.47],
                [46.89, 16.53],
                [46.19, 16.46],
                [46.01, 16.54],
            ],
            [
                [50.02, 17.26],
                [49.81, 17.11],
                [49.11, 17.06],
                [46.21, 17.08],
                [46.11, 17.16],
                [45.84, 17.11],
                [45.73, 17.19],
                [45.09, 17.11],
                [45.02, 17.38],
                [45.09, 17.44],
                [46.17, 17.36],
                [47.11, 17.42],
                [47.26, 17.59],
                [47.31, 18.19],
                [47.59, 18.19],
                [47.59, 17.64],
                [47.74, 17.44],
                [48.02, 17.36],
                [49.89, 17.42],
            ],
        ]
    },
    "key_up": {
        "outlines": [
            [
                [45.03, 120.12],
                [44.53, 119.97],
                [44.34, 120.11],
                [43.52, 120.07],
                [43.46, 120.14],
                [43.46, 120.76],
                [43.39, 120.98],
                [43.16, 121.16],
                [43.17, 121.52],
                [45.32, 121.53],
                [45.34, 121.16],
                [45.09, 121.01],
            ]
        ]
    },
    "key_down": {
        "outlines": [
            [
                [61.04, 121.34],
                [60.97, 121.17],
                [60.71, 121.02],
                [60.61, 120.81],
                [59.14, 120.81],
                [58.77, 121.22],
                [58.73, 121.54],
                [59.44, 121.64],
                [60.69, 121.54],
                [60.91, 121.59],
                [61.03, 121.52],
            ]
        ]
    },
    "hp_top": {
        "outlines": [
            [
                [53.03, 120.37],
                [52.66, 120.21],
                [52.08, 120.12],
                [51.34, 120.21],
                [50.82, 120.52],
                [50.37, 120.92],
                [50.06, 121.59],
                [49.98, 122.21],
                [50.26, 123.36],
                [50.47, 123.78],
                [50.82, 124.18],
                [51.21, 124.19],
                [51.43, 123.98],
                [51.44, 122.94],
                [51.23, 122.52],
                [50.66, 122.43],
                [50.59, 122.31],
                [50.59, 121.74],
                [50.84, 121.24],
                [51.27, 120.86],
                [51.94, 120.69],
                [52.41, 120.69],
                [53.03, 120.96],
                [53.46, 121.54],
                [53.56, 121.94],
                [53.51, 122.36],
                [53.41, 122.46],
                [53.21, 122.38],
                [52.94, 122.41],
                [52.71, 122.64],
                [52.67, 123.23],
                [52.71, 123.81],
                [52.92, 124.08],
                [53.26, 124.09],
                [53.53, 123.88],
                [53.94, 122.81],
                [53.99, 121.74],
                [53.84, 121.24],
                [53.63, 120.93],
            ]
        ]
    },
    "tooth": {
        "outlines": [
            [
                [51.14, 29.51],
                [50.81, 29.79],
                [50.76, 30.46],
                [51.06, 31.39],
                [51.06, 32.86],
                [51.16, 33.26],
                [51.27, 33.43],
                [51.44, 33.36],
                [51.74, 32.19],
                [51.97, 31.86],
                [52.21, 31.79],
                [52.51, 32.09],
                [52.76, 33.26],
                [52.87, 33.43],
                [52.96, 33.44],
                [53.14, 33.21],
                [53.24, 32.56],
                [53.24, 31.49],
                [53.59, 30.46],
                [53.59, 29.94],
                [53.38, 29.62],
                [53.11, 29.51],
                [52.31, 29.66],
                [51.56, 29.51],
            ]
        ]
    },
}


def bar(x0, y0, x1, y1, face="top", src="TOP", **k):
    P.print(
        "printed_line", [x0, y0, x1, y1], src, face=face, line_mm=round(min(x1 - x0, y1 - y0), 2), color=k.pop("color", INK), **k
    )


def sign(n, icon, face, src, **k):
    s = SIGNS[n]
    a = [p for o in s["outlines"] for p in o]
    xs, ys = [p[0] for p in a], [p[1] for p in a]
    P.print(
        "printed_icon",
        [min(xs), min(ys), max(xs), max(ys)],
        src,
        face=face,
        icon=icon,
        outlines=s["outlines"],
        color=k.pop("color", INK),
        **k,
    )


FLD = [
    [0, 139.8],
    [15.3, 139.8],
    [24.1, 148.1],
    [81.6, 148.0],
    [90.1, 139.4],
    [105, 139.4],
    [105, 179.05],
    [104.1, 181.15],
    [102, 182.05],
    [3, 182.05],
    [0.9, 181.15],
    [0, 179.05],
]
P.print(
    "printed_icon",
    [0, 139.4, 105, 182.05],
    "TOP",
    icon="smooth matt black field without sparkle",
    outline=FLD,
    color=FIELD,
    note="a change of the coat, not a colour: drawn first, everything else lies on it",
)
P.print(
    "printed_path",
    [0.3, 11.0, 104.7, 16.75],
    "TOP",
    points=[[0.3, 11.25], [30.1, 11.15], [35.3, 16.65], [70.2, 16.55], [75.2, 11.1], [104.7, 10.95]],
    line_mm=0.35,
    color=LINE,
    note="dark grey hairline",
)
for t, b in READS["top"]:
    P.text(t, b, "TOP", color=INK, font="condensed sans" if t not in ("PTB2", "COMPACT DVS MIXER") else "heavy sans")
for id, x, y, *_ in KN:
    if "filter" in id:
        P.print(
            "printed_arc",
            [x - 9.93, y - 9.93, x + 9.93, y + 7.2],
            "TOP",
            centre=[x, y],
            r_outer=9.93,
            arcs=[dict(a0=6, a1=136, w0=0.74, w1=0.38), dict(a0=224, a1=354, w0=0.38, w1=0.74)],
            color=INK,
        )
    else:
        g = 7 if any(k in id for k in ("treble", "bass", "cue_mix")) else 0
        P.print(
            "printed_arc",
            [x - 7.73, y - 7.73, x + 7.73, y + 5.4],
            "TOP",
            centre=[x, y],
            r_outer=7.73,
            arcs=[dict(a0=g, a1=134, w0=0.32, w1=0.32), dict(a0=226, a1=360 - g, w0=0.32, w1=0.32)],
            color=INK,
        )
for x, w, a, b, c, d in (
    (29.2, 0.82, 149.8, 159.0, 164.55, 173.7),
    (36.75, 0.42, 152.75, 159.0, 164.6, 170.85),
    (44.3, 0.42, 152.75, 159.0, 164.65, 170.85),
    (51.9, 0.58, 149.95, 159.0, 164.6, 173.75),
    (59.4, 0.42, 152.8, 159.05, 164.65, 170.9),
    (67.0, 0.45, 152.8, 159.1, 164.65, 170.9),
    (74.6, 0.82, 149.95, 159.1, 164.75, 173.8),
):
    bar(x - w / 2, a, x + w / 2, b)
    bar(x - w / 2, c, x + w / 2, d)
sign("key_up", "key standing out", "top", "TOP")
sign("key_down", "key pressed in", "top", "TOP")
sign("hp_top", "headphones", "top", "TOP", on="mixer.cue_select", level=1.96)
sign("tooth", "tooth", "top", "TOP", on="mixer.bt_pairing", level=2.21)
P.brand([40.55, 7.25, 64.35, 11.2], "TOP", "maker name in a rounded frame")
P.brand([81.85, 152.75, 100.6, 162.2], "TOP", "name of the partner software in a rounded frame")
LF, LR = -round(float(D) - float(CY1), 2), -round(
    float(CY0), 2
)  # the walls stand back from the edge of the top plate, as measured (CY0, CY1)
for t, b in READS["front"]:
    P.text(t, b, "FRONT", face="front", level=LF, color=INK, font="condensed sans" if t != "PTB2" else "heavy sans")
for x, z in ((17.16, 16.44), (87.66, 16.44)):
    P.print(
        "printed_arc",
        [x - 5.52, z - 3.9, x + 5.52, z + 5.52],
        "FRONT",
        face="front",
        level=LF,
        centre=[x, z],
        r_outer=5.52,
        arcs=[dict(a0=0, a1=135, w0=0.42, w1=0.42), dict(a0=225, a1=360, w0=0.42, w1=0.42)],
        color=INK,
    )
for n, i in (
    ("hp_front", "headphones"),
    ("laptop", "laptop"),
    ("bolt", "lightning"),
    ("phone", "phone"),
    ("x", "slow crossfade curve, two crossing lines"),
    ("table", "sharp crossfade curve, flat top"),
):
    sign(n, i, "front", "FRONT", level=LF)
P.brand([40.2, 33.3, 64.2, 37.35], "FRONT", "maker name in a rounded frame", face="front", level=LF)
P.print("printed_frame", [32.7, 37.15, 63.1, 40.55], "REAR", face="rear", level=LR, line_mm=0.35, corner_r=0, color=INK)
for (x0, z0, x1, z1), (t, b) in zip(
    ((63.05, 37.1, 74.15, 40.55), (21.7, 37.15, 32.75, 40.55), (7.6, 37.15, 18.65, 40.6)), READS["bars"]
):
    P.print(
        "printed_box",
        [x0, z0, x1, z1],
        "REAR",
        face="rear",
        level=LR,
        color=INK,
        corner_r=0,
        note=f"white field; the word {t} is left open and shows the black wall",
    )
    P.text(t, b, "REAR", face="rear", level=LR, color="#131419", font="condensed sans")
for t, b in READS["rear"]:
    P.text(t, b, "REAR", face="rear", level=LR, color=INK, font="condensed sans")
for x0, z0, x1, z1 in ((53.0, 12.2, 53.68, 12.85), (43.28, 12.2, 43.95, 12.9), (48.15, 9.8, 48.9, 10.45)):
    P.print(
        "printed_box",
        [x0, z0, x1, z1],
        "REAR",
        face="rear",
        level=LR,
        color=INK,
        corner_r=0,
        note="position dot of the slide switch",
    )
for n, i in (
    ("plug", "mains plug"),
    ("laptop_r", "laptop"),
    ("slash_r", "slash"),
    ("bolt_r", "lightning"),
    ("phone_r", "phone"),
    ("key_in", "key pressed in"),
    ("key_out", "key standing out"),
    ("gnd", "earth"),
):
    sign(n, i, "rear", "REAR", level=LR)
P.brand([76.9, 37.05, 98.05, 40.65], "REAR", "maker name in a rounded frame", face="rear", level=LR)

# ---- proof and words -----------------------------------------------------------------------------------------------------
for k, q in (
    ("TOP", "top"),
    ("Q4", "a4"),
    ("Q9", "a9"),
    ("TR", "ab"),
    ("TF", "af"),
    ("SET", "c7"),
    ("FRONT", "front"),
    ("REAR", "rear"),
):
    P.camera_file(k, f"work/cam-{q}.json")
P.gaps = [
    "Scale: only the published width of 105 mm; the 45 mm crossfader scale measures 45.35, so all sizes may be up to 0.8 % too large.",
    "Overall height measures 58.2 mm against 60 published, the overall depth 201.1 against 200: the published figures look rounded. Nothing on the unit reaches 60 in any picture.",
    "No inside picture could be opened. The FCC files 2AR5R-PTB-2 hold inside photos (fccid.io), but that page shows a bot check to our tool; the links are kept. Hidden thicknesses, the fader, boards and fixings are estimates.",
    "No picture of a used unit exists yet: looked with fetch.py used and search, Yahoo Auctions Japan, reverb (links only), and shops in Germany, UK, France, USA, Japan. Real photos come from one shop and one test magazine.",
    "Right side: only at an angle (Thomann 897 and 909), no straight view; screws and slots were laid flat from there and match the left side.",
    "Depth of the 3.5 mm noses and of the red power cap: seen at an angle only, up to 0.7 mm uncertain.",
    "What the two 3.2 mm holes in the floor are for is not known; the serial number on the label is covered by the shop.",
    'The maker\'s own pictures show an early print ("PTB-2", a newer logo style, other letters); this packet follows the retail unit ("PTB2").',
    "The maker's page gives a 6.3 mm headphone socket in its data list and 400 mA; the manual, the label and the photos show 3.5 mm and 500 mA.",
    "Walls that stand back under the plate: the print of the front wall lies at y 179.98 and that of the rear wall at y 1.86, not at the edge of the plate.",
    "Number of teeth of the earth nut: estimated from half of it.",
    "The box also holds a black RCA pair cable (seen on two sets of photos, not listed by the maker); it is not modelled.",
]
P.brief = dict(
    summary="Very small two-channel battle mixer in black sheet metal: a 105 x 182 plate that overhangs a narrower open-ended box, eleven fluted knobs, two columns of six light blocks, one lit tooth key, one steep crossfader cap, two slim knobs on the front.",
    start_from="The Reloop RMX-10 BT packet: same kind of plate over a folded case, same pointer knobs with seven grooves and a line, same RCA sockets.",
    new_shapes=[
        "Knob with grooves cut through the crown edge and a raised white inlay",
        "FILTER knob with a wide foot",
        "Steep crossfader cap with a grooved white line",
        "Recessed red power key in a sloped chrome ring",
        "Light blocks that stand up through a slot",
    ],
)
P.play = [
    "GAIN, TREBLE, BASS per channel; FILTER: left low-pass, right high-pass, off in the middle.",
    "BT/AUX: level of the Bluetooth or AUX IN player. MAIN: output level.",
    "Tooth key: Bluetooth pairing.",
    "Headphone key: out = channel A, in = channel B; CUE MIX blends cue and main; CUE VOL on the front.",
    "Crossfader: CF CURVE from slow blend to sharp cut, CF REVERSE swaps the sides.",
    "Rear switch: LI line players, PH turntables, USB/DVS for time-code with software.",
    "SOURCE on the front: computer, or phone with charging, on the USB-C socket.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
