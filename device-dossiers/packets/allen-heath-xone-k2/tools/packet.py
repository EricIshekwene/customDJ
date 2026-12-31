"""Allen & Heath Xone:K2 packet. Run in the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-k2/ (work/topj.json = pieces and work/topk.json = printing of the guide's top drawing,
work/rearj.json and work/frontj.json = its rear and front drawing, work/ticks.json = the marks round the knobs, work/cam-*.json = solved photos).
"""

import os, sys, json, math

KIT = os.environ.get(
    "MEASURE_KIT",
    (
        "/home/user/kit-allen-heath-xone-k2"
        if os.path.exists("/home/user/kit-allen-heath-xone-k2/kit.py")
        else "/home/user/measure-kit"
    ),
)
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-k2"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
G, AH, DJ, YI = "manual/XoneK2_UG_AP8509_3.pdf", "allen-heath_Xone_K2_", "djtechtools_", "yimg_i-img"
P.source("G9", G, page=9, title="User guide p.9: top view drawing, 18,000 paths, true to 0.07 %", tag="drw", tol=0.1)
P.source("G10", G, page=10, title="User guide p.10: front and rear wall drawings, true to 0.1 %", tag="drw", tol=0.1)
P.source("G5", G, page=5, title="User guide p.5: list of features (52 controls, plastic base, steel front panel)")
P.source("G29", G, page=29, title="User guide p.29: specifications, sizes, weights")
P.source("G11", G, page=11, title="User guide p.11: setup mode, what the lower encoders and keys do")
P.source("G3", G, page=3, title="User guide p.3: what is in the box")
P.source("HERO", AH + "3Quarter_2800-scaled.jpg", title="Maker photo from the front right, 2560 px", tag="photo", tol=0.15)
P.source(
    "REAR", AH + "Back_2800-scaled.jpg", title="Maker photo straight on the rear, 2560 px, 16.4 px per mm", tag="photo", tol=0.12
)
P.source(
    "SIDE",
    AH + "Side_Profile_2800-scaled.jpg",
    title="Maker photo straight on the right end, 2560 px, 6.2 px per mm",
    tag="photo",
    tol=0.2,
)
P.source(
    "TOP", DJ + "ProductDetails-31.jpg", title="Maker photo straight on the top, keys off, 1200 px high", tag="photo", tol=0.4
)
P.source("CORNER", DJ + "ProductDetails.jpg", title="Maker photo, front left corner close up")
P.source("JACK", DJ + "k2headphones.jpg", title="Show unit, front wall close up with the headphone socket")
P.source("ENDUP", DJ + "k2side.jpg", title="Show unit, rear right corner close up with inlay, nut and pots")
P.source("XLINK", DJ + "k2xlink.jpg", title="Show unit, rear wall close up")
P.source("AMBER", DJ + "k2layers.jpg", title="Show unit, keys lit amber, LAYER key off")
P.source("CAPS", DJ + "k2-faders-buttons-closeup.jpg", title="Fader caps, slots, scales and keys close up", tag="photo", tol=0.15)
P.source("BLACK", DJ + "XoneK2_ThreeQ_on_black.jpg", title="Maker photo on black, every key lit, light fader caps")
P.source("BAGTOP", DJ + "XoneK2_with_softcase_web.jpg", title="Unit standing on its carry case, flash photo")
P.source("SPECS", DJ + "K2-specs.jpg", title="Maker table of sizes, unit and carry case")
U = lambda k, n, t, **kw: P.source(k, YI + n, title="Used unit: " + t, **kw)
U("U_LIT", "1200x1200-17974213604434ayczec34.jpg", "whole top, keys orange and red")
U("U_LEFT", "1200x1200-17974213604746luhzyr34.jpg", "left end with its inlay", tag="photo", tol=0.4)
U("U_GREEN", "1200x1200-17974213605000bi0r9l34.jpg", "knob rows, keys green and orange")
U("U_RED", "1200x1200-17974213605256tadzjq34.jpg", "key field, keys red, faders without caps")
U("U_KNOBS", "1200x1200-17974213605504rrgjdb34.jpg", "knob rows from above")
U("U_LEVER", "1200x1200-17974213605739iruyky34.jpg", "fader levers without caps, slots, panel screws", tag="photo", tol=0.4)
U("U_KEYS", "1200x1200-17974213605982metou034.jpg", "key field close up", tag="photo", tol=0.3)
U("U_BOTTOM", "1200x1200-17974213606231yugwfc34.jpg", "underside, rear half", tag="photo", tol=2)
U("U_REAR", "1200x1200-17974213606517ixls7o34.jpg", "rear wall from above, RJ45 contacts")
U("U_FRONT", "1200x1200-17974213606808kwmtxu34.jpg", "front wall with the headphone socket", tag="photo", tol=0.4)
U("U_REAR2", "1074x1200-1785136348840750giqfir8.jpg", "rear wall straight on")
U("U_TOP", "675x1200-1785136348840722bjaybs8.jpg", "whole top")
U("U_UPPER", "675x1200-1785136348840734prv9sz8.jpg", "upper half with the dot pattern")
U("U_LOWER", "675x1200-1785136348840742yshxja8.jpg", "lower half with caps and keys")
U("U_SIDE", "675x1200-1785136348840758lrr4oq8.jpg", "end wall with inlay and foot")
U("U_BAG", "1200x791-17917549141657is2irw191816.jpg", "carry case, disc, RJ45 lead, USB lead")
P.source(
    "K1G16",
    url="https://www.allen-heath.com/content/uploads/2023/06/XoneK1_UG_AP9694_2.pdf",
    page=16,
    title="Guide of the sister unit Xone:K1 p.16: 54 mm high, same case and knobs",
    kind="manual",
)
T, TP, RR, FR = (
    P.drawing("work/topj.json", "G9"),
    P.drawing("work/topk.json", "G9"),
    P.drawing("work/rearj.json", "G10"),
    P.drawing("work/frontj.json", "G10"),
)
ph = lambda v, src, how, tol=0.2: photo(v, src, how, tol)
dr = lambda v, src, how, tol=0.1: drw(v, src, how, tol)
f2 = lambda v: round(float(v), 2)
TICKS = json.load(open(f"{RAW}/work/ticks.json"))
COL, POT_Y, KEY_Y, GRID_Y = (
    (22.51, 52.51, 82.51, 112.51),
    (58.5, 97.49, 136.49),
    (77.5, 116.5, 155.5),
    (265.25, 281.25, 297.24, 313.25),
)

# ---- 1. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(135, "G29"), pub(358, "G29")
STEP = ph(0.4, "REAR+SIDE+HERO", "steel panel stands proud of the plastic rim; three photos solved together", 0.1)
FOOT = ph(5.0, "REAR+SIDE", "desk to the lower edge of the case, 5.1 to 5.3 read; the K1 guide draws 5.0", 0.25)
HC = drw(33.05, "G10", "case wall: 33.03 on the rear drawing", 0.15)  # underside to rim
RIM, H = float(FOOT) + float(HC), ph(
    float(FOOT) + float(HC) + float(STEP), "REAR+SIDE+HERO", "foot + case wall + step of the panel", 0.25
)
ZE = ph(16.2, "REAR+SIDE+HERO", "top of the encoder knobs above the panel, 16.22 +- 0.11 in the joint solution", 0.15)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:K2",
    maker="Allen & Heath Ltd",
    category="controller",
    decks=None,
    mixer_channels=4,
    year_released=pub(2012, "G29", "shown in September 2011, sold from spring 2012"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a compact 4-channel MIDI controller with sound card"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(T["S331"].r, "G9", "case outline S331", 0.1),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(30, "G29", "the bare plastic case, rounded: 33.0 on the maker's own drawing; no knobs, no feet"),
        weight_kg=pub(1.0, "G29"),
    ),
    measured=dict(
        case_rim_above_desk_mm=ph(RIM, "REAR+SIDE", "panel face minus the step", 0.25),
        underside_above_desk_mm=FOOT,
        overall_height_mm=ph(
            float(H) + float(ZE),
            "REAR+SIDE+HERO",
            "desk to the top of the encoder knobs; the K1 guide states 54 for the same case and knobs",
            0.3,
        ),
        height_without_feet_mm=ph(
            float(HC) + float(STEP) + float(ZE), "REAR+SIDE+HERO", "case plus knobs, no feet: this is the 50 mm of the shops", 0.3
        ),
        depth_with_sockets_mm=ph(363.3, "REAR+G9", "phono barrels stand 5.2 to 5.6 out of the rear edge", 0.4),
        wall_lean_deg=drw(1.99, "G10", "every wall leans in 1.11 mm over 32 mm toward the desk", 0.1),
        wall_draft_mm=drw(1.11, "G10", "S2 against S122", 0.1),
    ),
    feet=dict(count=4, dia_mm=19.7, centres_mm=[[20.1, 21.0], [114.9, 21.0], [20.1, 336.7], [114.9, 336.7]]),
    engine=dict(
        body_color="#1f1f23",
        face_color="#1f1f23",
        top_color="#131112",
        legend_color="#e9e9ea",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material='plastic (guide: "light plastic base")',
        finish="fine satin texture on the walls",
        color="#1f1f23",
        src="REAR",
    ),
    dict(
        part="top_panel",
        material='steel (guide: "steel front panel")',
        finish="matt black coat with a fine grain, white print, gloss black dots",
        color="#131112",
        src="CAPS",
    ),
    dict(part="side_inlay", material="aluminium", finish="brushed lengthwise, clear", color="#b4b4bc", src="SIDE"),
    dict(part="key", material="milky white translucent plastic", finish="satin", color="#e6e6e4", src="TOP"),
]
P.specs = dict(
    power="USB bus, or X:LINK from a second unit",
    interface="USB, class compliant MIDI and audio",
    audio="4 out channels, 16 bit, 44.1 or 48 kHz",
    controls="52: 6 push encoders, 12 pots, 12 pot keys, 16 matrix keys, 4 faders, 2 large keys; 4 light windows",
    layers="3 latching layers: red, amber, green",
    weight_kg=1.0,
    packed_with="carry case that also is a stand (170 x 70 x 392 mm, 0.4 kg), USB lead, RJ45 lead, resource disc",
    packed_size_mm="185 x 78 x 426, 1.5 kg",
)
P.io = [
    dict(panel="rear", what="audio out, phono (RCA) pair, R red and L white", count=1),
    dict(panel="rear", what="X:LINK in, RJ45", count=1),
    dict(panel="rear", what="X:LINK out, RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="headphones, 3.5 mm stereo jack", count=1),
]
P.check("depth of the top drawing at the published width, before the 0.07 % was taken out", 358.25, 358, "G29", 0.3)
P.check(
    "case height: rear photo (panel face down to the lower edge) against the drawing plus the step", 33.64, 33.45, "REAR+G10", 1
)
P.check(
    "height of case and knobs without feet against the 50 mm of the shops",
    float(HC) + float(STEP) + float(ZE),
    50,
    "SPECS+REAR",
    1.2,
)
P.check("overall height against the 54 mm of the sister unit (same case, same knobs)", float(H) + float(ZE), 54, "K1G16", 1.5)
P.check("rear photo: scale across against scale upright on 18 letters and holes (px per mm)", 16.42, 16.49, "REAR", 0.6)
P.check("knob skirt on the rear photo against the drawn circle", 16.0, T["S52"].dia, "G9", 0.6)

# ---- 2. case pieces --------------------------------------------------------------------------------------------------------
CX, CY, hc = float(W) / 2, float(D) / 2, float(HC)
LEAN = math.radians(1.99)
XW = CX - 1.155  # x of the leaning end wall at the underside
INLAY = [
    (330.6, 0),
    (315.8, 8.3),
    (314.2, 9.0),
    (312.6, 9.45),
    (310.2, 9.6),
    (113.5, 9.5),
    (111.7, 9.87),
    (110.15, 10.5),
    (108.6, 11.3),
    (98.64, 17.2),
    (97.1, 18.06),
    (95.6, 18.7),
    (93.3, 19.2),
    (90.2, 19.3),
    (34.9, 19.42),
    (32.5, 18.9),
    (30.9, 18.15),
    (29.3, 17.1),
    (27.76, 15.5),
    (26.96, 14.35),
    (25.87, 11.4),
    (25.75, 8.0),
    (25.72, 0),
]


def grow(pts, e):
    """outline moved outward by e mm, open side (the lower edge) left where it is"""
    out = []
    for i, (y, z) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        dy, dz = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dy, dz) or 1
        ny, nz = dz / n, -dy / n
        ny, nz = (ny, nz) if (nz > 0 or abs(nz) < 1e-6 and (ny > 0) == (y > 200)) else (-ny, -nz)
        out.append([round(y + e * ny - CY, 2), round(z + e * nz if z > 0 else 0, 2)])
    return [[out[0][0], -3]] + out + [[out[-1][0], -3]]


BAND, DEEP, SHEET = 1.6, 1.3, 1.0  # sloping band, step from the wall to the metal, sheet thickness
tip = lambda s, e, deep: dict(
    pts=grow(INLAY, e),
    d=round(2 * deep, 3),
    turn=90,
    axis=[s * round(math.sin(LEAN), 5), 0, round(math.cos(LEAN), 5)],
    at=[s * XW, 0, 0],
    cut=True,
)
recess = lambda s: [tip(s, BAND * (1 - k / 5), DEEP * (k + 0.5) / 5) for k in range(5)] + [tip(s, 0.08, DEEP + SHEET)]
bore = lambda x, z, dia, deep=8: dict(cyl=[dia, deep], at=[f2(x) - CX, -CY + deep - 1, z], axis=[0, -1, 0], cut=True)
gate = lambda x0, x1, z0, z1, deep=12: dict(
    box=[f2(x1 - x0), f2(z1 - z0), deep],
    at=[f2((x0 + x1) / 2) - CX, -CY + deep - 1, f2((z0 + z1) / 2)],
    axis=[0, -1, 0],
    cut=True,
)
SINK = ph(DEEP, "U_BOTTOM+ENDUP", "step from the wall down to the metal; 1.65 at the lower edge of the used unit", 0.4)
P.part(
    "case",
    "Plastic case",
    "chassis",
    dict(w=W, d=D, h=HC),
    dims=dict(
        pocket_w=T["S332"].w,
        pocket_d=T["S332"].h,
        pocket_corner_r=T["S332"].r,
        pocket_depth=est(1.1, "panel 1.5 mm thick, 0.4 of it above the rim", 0.5),
        rim_w=dr(2.0, "G9", "S331 to S332"),
        lean_mm=dr(1.11, "G10", "each wall, from the rim to 1 mm above the underside"),
        bottom_edge_r=dr(1.0, "G10", "round between wall and underside", 0.3),
        rim_edge_r=ph(0.6, "REAR+HERO", "bright line along the rim", 0.3),
        inlay_recess_deep=SINK,
        inlay_band_w=ph(BAND, "SIDE", "dark sloping band round the metal", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 5.0 mm above the desk",
        c="drw",
        src="G9+G10",
        tol=0.2,
        solids=[
            dict(
                inset=[[2.1, 0], [1.42, 0.3], [1.12, 1.0], [0.03, hc - 0.7], [0.2, hc - 0.2], [0.7, hc]], w=135.0, d=358.0, r=20.0
            ),
            dict(box=[131.0, 354.0, 5], r=18.0, at=[0, 0, hc - 1.1], cut=True),
        ]
        + recess(1)
        + recess(-1)
        + [
            bore(106.0, 16.21, 11.0),
            bore(92.0, 16.21, 11.0),
            bore(99.0, 9.21, 5.3),
            gate(62.5, 78.7, 10.91, 23.12),
            gate(42.5, 58.7, 10.91, 23.12),
            gate(22.8, 35.4, 11.51, 22.52),
            dict(cyl=[7.0, 8], at=[f2(67.5 - CX), CY - 7, 20.12], axis=[0, 1, 0], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#1f1f23",
    finish="fine satin texture, the same on all walls and on the underside",
    detail=[
        "One tub with leaning walls: 135.0 x 358.0 at the rim, 132.8 x 355.8 just above the desk side; plan corners 20 mm round at the rim, 18.9 at the bottom.",
        "A flat rim 2 mm wide runs round the steel panel; between them is a dark gap of 0.5 mm.",
        "Each end wall has a shallow recess along its lower edge for the brushed metal inlay; its border is a dark sloping band 1.6 mm wide. The recess is open at the underside.",
        "All words and signs on the front and rear wall are sunk into the plastic (about 0.3 mm), same colour, no paint.",
    ],
    refs=[
        ("G9", "outline from above"),
        ("G10", "rear and front outline with the lean of the walls, every opening"),
        ("REAR", "rear wall, lower corners, feet"),
        ("SIDE", "right end with the recess"),
        ("HERO", "front wall and front corners"),
        ("U_BOTTOM", "underside, rear half: flat, no screw heads in sight"),
    ],
    build=[
        "Build the leaning tub from the solids.",
        "Cut the pocket for the steel panel.",
        "Cut the two recesses with their sloping band.",
        "Cut the openings of the rear wall and the headphone hole.",
        "Press the words into the walls 0.3 mm deep.",
    ],
    unknown=["wall thickness and the inside", "front half of the underside (no picture)", "depth of the sunk letters"],
)
P.part(
    "top_panel",
    "Steel top panel (cover)",
    "plate",
    dict(w=T["S330"].w, d=T["S330"].h, h=est(1.5, "usual sheet for a steel front panel; 0.4 of it stands above the rim", 0.5)),
    dims=dict(corner_r=dr(17.5, "G9", "S330"), gap_to_case=dr(0.5, "G9", "S330 to S332"), proud_of_rim=STEP),
    look=dict(type="plate"),
    material="steel",
    colour="#131112",
    finish="matt black coat with a fine grain; white print; pattern of gloss black dots",
    detail=[
        "Held by eight black countersunk Torx screws.",
        "The eight fader screws and four slots lie in the middle field, which has no dots.",
        "The dots are gloss black on matt black: they look lighter or darker than the panel, depending on the light.",
    ],
    refs=[
        ("G9", "outline and every opening"),
        ("TOP", "straight on, keys off"),
        ("CAPS", "grain, dots and print close up"),
        ("REAR", "edge of the plate above the rim"),
        ("U_TOP", "used unit"),
    ],
    build=[
        "Flat plate, 17.5 mm corners, edge broken 0.2 mm.",
        "Cut one opening for every key, light window, knob nut and fader slot from assembly.json.",
        "Print from dossier.json: the gloss black dots first, the white print over them.",
    ],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(19.7, "REAR+SIDE+U_BOTTOM", "19.8 +- 0.4 on three photos; the K1 guide draws 19.71", 0.3), h=FOOT),
    dims=dict(edge_r=ph(1.0, "REAR", "lower edge", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[8.86, 0], [9.35, 0.15], [9.7, 0.5], [9.86, 0.96], [9.95, 5.0]],
        base="desk",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[
        ("REAR", "both rear feet"),
        ("U_BOTTOM", "two rear feet from below: flat round discs"),
        ("SIDE", "front and rear foot from the end"),
        ("U_FRONT", "two front feet"),
    ],
    build=["Turn the outline."],
    unknown=["how it is fixed"],
)
IY0, IY1, IH = 25.72, 330.6, 19.42
IYC, IZC = (IY0 + IY1) / 2, IH / 2
P.part(
    "side_inlay",
    "Brushed metal inlay of the end wall",
    "panel",
    dict(
        w=ph(IY1 - IY0, "SIDE", "length along the lower edge", 0.4),
        hgt=ph(IH, "SIDE", "height at the rear end", 0.2),
        protrude=est(SHEET, "usual sheet for a trim piece", 0.4),
    ),
    dims=dict(
        low_part_height=ph(9.55, "SIDE", "front part", 0.15),
        slope_y0=ph(98.6, "SIDE", "top of the slope", 0.5),
        slope_y1=ph(108.6, "SIDE", "foot of the slope", 0.5),
        front_tip_y=ph(330.6, "SIDE", "pointed end at the lower edge", 0.5),
        rear_y=ph(25.72, "SIDE", "straight rear edge", 0.3),
        rear_corner_r=ph(9, "SIDE", "upper rear corner", 0.6),
        slope_deg=ph(30, "SIDE", "both slopes", 1.5),
    ),
    profile=dict(
        kind="outline_xy",
        xy=[[round(IYC - y, 2), round(IZC - z, 2)] for y, z in INLAY],
        base="back of the sheet; x runs to the rear, y down",
        c="photo",
        src="SIDE",
        tol=0.2,
    ),
    look=dict(type="label", style="brushed metal"),
    material="aluminium",
    colour="#b4b4bc",
    finish="brushed along its length, clear coat, black print",
    detail=[
        "Low at the front (9.5 mm), high at the rear (19.4 mm), with a 30 degree slope between y 98.6 and 108.6.",
        "The front end runs out to a point at the lower edge, 30 degrees.",
        "Its lower edge is level with the underside of the case.",
        "The left end wall has the mirror image: the high part is at the rear there too.",
        "The black mark and name on the high part are the maker's: leave that zone blank.",
    ],
    refs=[
        ("SIDE", "right end straight on"),
        ("ENDUP", "grain, band and recess close up"),
        ("U_LEFT", "left end: mirror image"),
        ("U_SIDE", "full length on a used unit"),
    ],
    build=[
        "Sheet from the outline, edges broken 0.1 mm.",
        "Fine lengthwise brush lines, anisotropic highlight.",
        "Lay it into the recess, parallel to the leaning wall; mirror it for the left end.",
    ],
    unknown=["true thickness", "how it is fixed (glued, most likely)"],
)
P.part(
    "panel_screw",
    "Countersunk panel screw",
    "screw",
    dict(dia=T["S103"].dia, h=est(0.05, "flush with the panel", 0.15)),
    dims=dict(
        countersink_dia=T["S102"].dia, recess="six-lobe (Torx)", recess_dia=ph(2.6, "TOP+U_LEVER", "star across its tips", 0.4)
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="drw",
        src="G9",
        tol=0.1,
        solids=[dict(rz=[[1.5, -2.0], [2.65, -0.35], [2.65, 0.02], [2.5, 0.05]])]
        + [dict(box=[2.6, 0.75, 1.4], at=[0, 0, -1.2], turn=a, cut=True) for a in (0, 60, 120)],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1c",
    finish="black oxide, satin; grey where worn",
    refs=[
        ("G9", "eight heads with their countersinks"),
        ("TOP", "eight black heads"),
        ("U_LEVER", "six-lobe recess close up"),
        ("CORNER", "one head beside the LAYER key"),
    ],
    build=["Countersunk head level with the panel, six-lobe recess 1.2 mm deep."],
    unknown=["thread and length"],
)

# ---- 3. knobs --------------------------------------------------------------------------------------------------------------
ENC = [
    (0, 4.3),
    (0.14, 4.75),
    (0.35, 5.15),
    (0.56, 5.35),
    (0.76, 5.47),
    (0.96, 5.55),
    (1.17, 5.60),
    (1.8, 5.64),
    (3.0, 5.69),
    (5.0, 5.77),
    (7.0, 5.87),
    (9.4, 5.99),
    (9.75, 6.25),
    (10.0, 6.56),
    (10.4, 6.88),
    (10.8, 7.29),
    (11.2, 7.63),
    (11.6, 7.80),
    (12.0, 7.88),
    (12.7, 7.93),
    (13.5, 7.98),
    (14.15, 8.0),
]
ERZ = [[7.2, f2(ZE) - 14.15]] + [[r, f2(ZE - z)] for z, r in reversed(ENC)] + [[3.4, f2(ZE) - 0.15], [0, f2(ZE) - 0.2]]
POT = [
    (1.1, 8.0),
    (2.5, 7.95),
    (3.2, 7.8),
    (3.8, 7.57),
    (4.45, 6.95),
    (5.1, 6.2),
    (5.6, 6.02),
    (12.8, 5.75),
    (13.1, 5.72),
    (13.4, 5.65),
    (13.65, 5.55),
    (13.9, 5.45),
    (14.15, 5.3),
    (14.4, 5.1),
    (14.7, 4.3),
    (14.95, 2.6),
    (15.1, 0),
]
PRZ = [[7.2, 1.1]] + [[r, z] for z, r in POT]
groove = lambda top, low, r: [
    dict(cyl=[1.0, f2(top - low) + 2], at=[f2(r * math.sin(math.radians(a))), f2(-r * math.cos(math.radians(a))), low], cut=True)
    for a in (30, 90, 150, 210, 270, 330)
]
KNOB = dict(
    material="black plastic with a soft satin skin",
    colour="#1f1f21",
    finish="satin; the grooves and the lower edge catch the light",
)
P.part(
    "encoder_knob",
    "Push encoder knob, flat top",
    "encoder",
    dict(dia=ph(12.0, "REAR", "cap at its foot; the drawing shows 11.99", 0.1), skirt_dia=T["S52"].dia, h=ZE),
    dims=dict(
        underside_above_panel=ph(2.05, "REAR+SIDE", "lower edge of the skirt", 0.15),
        cap_top_dia=ph(10.4, "REAR", "below the round edge", 0.15),
        flat_top_dia=ph(8.6, "REAR", "where the edge begins to round", 0.3),
        skirt_top_above_panel=ph(6.8, "REAR", "corner between cap and skirt", 0.2),
        groove_w=ph(1.0, "REAR+U_KNOBS", "six grooves", 0.25),
        groove_len=ph(6.9, "REAR", "from the top edge down, round lower end", 0.4),
        groove_deep=ph(0.4, "REAR", "shadow in the groove", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the panel] and six grooves",
        rz=ERZ,
        base="panel face; the knob starts 2.05 above it",
        c="photo",
        src="REAR",
        tol=0.12,
        solids=[dict(rz=ERZ)] + groove(f2(ZE), f2(ZE) - 6.9, 5.85),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#1f1f21", body_color="#1f1f21", ribs=6),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, travel_mm=est(0.5, "usual push switch of an encoder", 0.3)),
    detail=[
        "Flat top with a shallow dish, no line: that is how it differs from the pot knob.",
        "Same skirt and same six grooves as the pot knob, 1.1 mm higher.",
        "Stands higher than the pot knob above the panel: the silver nut can be seen below the skirt.",
    ],
    mount="pushed onto the shaft of the encoder",
    refs=[
        ("REAR", "four knobs from behind, side outline"),
        ("G9", "three circles: 16.0, 12.3, 12.0"),
        ("JACK", "two knobs close up"),
        ("U_KNOBS", "four knobs from above"),
        ("CORNER", "two knobs at an angle"),
        ("SIDE", "height against the pots"),
    ],
    build=["Turn the outline.", "Cut six grooves, 60 degrees apart.", "Dish the top 0.2 mm."],
    unknown=["maker part number", "depth of the dish"],
    **KNOB,
)
P.part(
    "encoder_nut",
    "Hex nut of the encoder with its dark bush",
    "other",
    dict(
        w=ph(11.0, "REAR+G10", "across the flats; the rear drawing shows 11.0", 0.15),
        d=ph(11.0, "REAR+G10", "across the flats", 0.15),
        h=ph(1.45, "REAR", "top of the nut above the panel", 0.1),
    ),
    dims=dict(
        bush_dia=ph(8.2, "REAR", "dark neck between nut and knob", 0.4), across_corners=ph(12.7, "REAR", "11.0 / cos 30", 0.2)
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="REAR",
        tol=0.15,
        solids=[
            dict(
                xy=[
                    [f2(6.351 * math.cos(math.radians(a))), f2(6.351 * math.sin(math.radians(a)))]
                    for a in (0, 60, 120, 180, 240, 300)
                ],
                h=1.45,
                metal=True,
                colour="#c9ccca",
            ),
            dict(cyl=[8.2, 1.0], at=[0, 0, 1.4], colour="#141416"),
        ],
    ),
    look=dict(type="nut"),
    material="steel, bright zinc",
    colour="#c9ccca",
    finish="bright, slightly rounded upper edges",
    detail=["Seen from low angles below the encoder skirts; the skirt covers it from above."],
    refs=[
        ("REAR", "four nuts from behind"),
        ("JACK", "nut under a lower encoder"),
        ("ENDUP", "nut close up"),
        ("G10", "four nuts, 11 mm wide"),
    ],
    build=["Hexagon 11 mm across flats, 1.45 high, corners chamfered.", "Dark neck 8.2 mm on it."],
    unknown=["thread (M7 or M9 bush is usual)"],
)
LINE = lambda: [
    dict(box=[1.0, 7.2, 12.0], at=[0, -4.4, 4.0], within=[dict(rz=[[r + 0.04, z + 0.03] for r, z in PRZ])], colour="#efefec")
]
P.part(
    "pot_knob",
    "Rotary knob with white line, domed top",
    "knob",
    dict(
        dia=ph(11.75, "SIDE+REAR", "cap in the middle; the drawing shows 12.0 at the foot", 0.15),
        skirt_dia=T["S130"].dia,
        h=ph(15.1, "SIDE", "top of the dome above the panel, 15.16 +- 0.26 in the joint solution", 0.25),
    ),
    dims=dict(
        underside_above_panel=ph(1.1, "SIDE", "lower edge of the skirt", 0.2),
        skirt_top_above_panel=ph(5.4, "SIDE", "corner between cap and skirt", 0.2),
        line_w=ph(1.0, "HERO+U_KNOBS", "white line", 0.15),
        line_len_in_plan=T["S123"].h,
        line_r0=dr(1.93, "G9", "S123: starts 1.9 from the middle and ends 8.8 out", 0.1),
        groove_w=ph(1.0, "U_KNOBS", "six grooves", 0.25),
        groove_len=ph(6.9, "SIDE", "as on the encoder knob", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the panel], six grooves and the white line",
        rz=PRZ,
        base="panel face; the knob starts 1.1 above it",
        c="photo",
        src="SIDE",
        tol=0.2,
        solids=[dict(rz=PRZ)] + groove(15.1, 8.2, 5.85) + LINE(),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1f1f21", body_color="#1f1f21", ribs=6),
    motion=dict(kind="rotate", axis="z", range_deg=dr(300, "G9", "end marks at 210 and 150 degrees", 5)),
    detail=[
        "Low dome instead of the flat top of the encoder knob.",
        "White line 1.0 mm wide: from near the middle of the dome over the edge, down the side and out over the shoulder of the skirt.",
        "Six grooves like the encoder knob; the line lies in the middle between two of them.",
        "End stops: turns from the mark at 210 degrees to the mark at 150 degrees.",
    ],
    mount="pushed onto the shaft of the pot",
    refs=[
        ("SIDE", "twelve knobs from the end, outline"),
        ("HERO", "white lines at many angles"),
        ("G9", "circles 16.0, 12.3, 12.0 and the line"),
        ("U_KNOBS", "twelve knobs from above"),
        ("ENDUP", "three knobs close up"),
    ],
    build=[
        "Turn the outline.",
        "Cut six grooves at 30, 90, 150 ... degrees from the line.",
        "Lay the white line on the surface.",
    ],
    unknown=["maker part number"],
    **KNOB,
)
P.part(
    "pot_nut",
    "Black nut of the pot",
    "other",
    dict(dia=ph(11.5, "SIDE+REAR", "dark ring below the skirt", 0.6), h=ph(1.0, "SIDE", "fills the gap below the skirt", 0.3)),
    look=dict(type="nut"),
    material="steel or plastic, black",
    colour="#121214",
    finish="satin black",
    detail=[
        "Hardly seen: the skirt of the pot knob covers it, only a dark line shows from the side.",
        'The guide calls this way of building "nutted pots": every pot is held to the steel panel by its nut.',
    ],
    refs=[
        ("SIDE", "dark gap below the pot skirts"),
        ("ENDUP", "pots at a low angle"),
        ("G5", '"nutted pots" in the list of features'),
    ],
    build=["Black ring below the knob."],
    unknown=["shape: a hexagon is likely, only its shadow can be seen"],
)

# ---- 4. keys, windows, faders ----------------------------------------------------------------------------------------------
KH = ph(0.65, "SIDE+G10", "raised field above the panel; the rear drawing shows the key 1.05 above the rim", 0.2)
LIT = dict(
    colour="red #ff0a1e, amber #ff6a04 or green #7ee800",
    where="the whole key glows, rim and raised field alike; two or three LEDs below it leave slightly brighter spots",
)
MILK = dict(
    material="milky white translucent plastic",
    colour="#e6e6e4",
    finish="satin",
    light=LIT,
    look=dict(type="button", style="rect lit_full", light="#ff0a1e", cap_color="#e6e6e4"),
)


def key(id, name, o, f, a, b, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=T[f].w, d=T[f].h, h=KH, corner_r=T[f].r),
        dims=dict(
            opening_w=T[o].w,
            opening_d=T[o].h,
            opening_corner_r=T[o].r,
            flange_above_panel=ph(0, "U_KEYS+SIDE", "flat rim about level with the panel", 0.25),
            field_w=T[a].w,
            field_d=T[a].h,
            field_corner_r=T[a].r,
            field_edge=dr(0.1, "G9", f"{a} to {b}: small rounding of the upper edge"),
        ),
        profile=dict(
            kind="solids",
            base="panel face",
            c="drw",
            src="G9",
            tol=0.12,
            solids=[
                dict(inset=[[0, -1.3], [0, -0.12], [0.12, 0]], w=f2(T[f].w), d=f2(T[f].h), r=f2(T[f].r)),
                dict(inset=[[0, -0.1], [0, f2(KH) - 0.1], [0.1, f2(KH)]], w=f2(T[a].w), d=f2(T[a].h), r=f2(T[a].r)),
            ],
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3)),
        refs=refs,
        build=[
            "Flat milky rim 1 mm wide, level with the panel.",
            "Raised field on it with nearly upright sides.",
            "Even glow with slightly brighter spots over the LEDs.",
        ],
        unknown=["how far it sinks when pressed"],
        **MILK,
        **kw,
    )


key(
    "key",
    "Key, small (pot keys and matrix A to P)",
    "S497",
    "S496",
    "S499",
    "S498",
    [
        ("G9", "opening, rim, raised field"),
        ("U_KEYS", "sixteen keys close up: rim and field"),
        ("CORNER", "keys A to P, off"),
        ("AMBER", "keys lit amber"),
        ("U_GREEN", "keys lit green and orange"),
        ("U_RED", "keys lit red"),
        ("SIDE", "height above the panel"),
    ],
    detail=[
        "The same piece 28 times: 12 under the pots, 16 in the matrix.",
        "No print on the key itself; the letters A to P are on the panel above it.",
        "New keys are cool white; with the years they turn cream or yellow, each one differently (#c4c196 to #cbba71 on a used unit).",
    ],
)
key(
    "key_large",
    "Key, large (LAYER and SHIFT)",
    "S567",
    "S566",
    "S569",
    "S568",
    [
        ("G9", "opening, rim, raised field"),
        ("U_KEYS", "both keys close up"),
        ("CORNER", "both keys, off"),
        ("HERO", "LAYER lit red, SHIFT off"),
    ],
    detail=["Same build as the small key, 18.0 mm square.", "The words LAYER and SHIFT stand on the panel, not on the key."],
)
P.part(
    "encoder_window",
    "Light window below an encoder",
    "light",
    dict(w=T["S82"].w, d=T["S82"].h, h=ph(0.3, "SIDE", "field about flush to 0.6 above the panel", 0.4), corner_r=T["S82"].r),
    dims=dict(
        opening_w=T["S79"].w,
        opening_d=T["S79"].h,
        opening_corner_r=T["S79"].r,
        field_w=T["S81"].w,
        field_d=T["S81"].h,
        field_corner_r=T["S81"].r,
        field_top_w=T["S80"].w,
        field_top_d=T["S80"].h,
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="drw",
        src="G9",
        tol=0.12,
        solids=[
            dict(inset=[[0, -1.3], [0, -0.12], [0.12, 0]], w=f2(T["S82"].w), d=f2(T["S82"].h), r=f2(T["S82"].r)),
            dict(inset=[[0, -0.1], [0, 0.1], [0.18, 0.3]], w=f2(T["S81"].w), d=f2(T["S81"].h), r=f2(T["S81"].r)),
        ],
    ),
    look=dict(type="led", style="window", light="#ff0a1e", cap_color="#dcdcd8"),
    material="milky white translucent plastic",
    colour="#dcdcd8",
    finish="satin",
    light=LIT,
    detail=["Looks like a small key but can not be pressed: it shows the state of the switch in the encoder above it."],
    refs=[
        ("G9", "four outlines, the same steps as the keys"),
        ("U_KNOBS", "four windows close up"),
        ("HERO", "lit green, amber and off"),
        ("ENDUP", "window at a low angle"),
    ],
    build=["Same build as the keys, 12.4 x 6.4."],
    unknown=["exact height"],
)
CAPSIDE = [
    (0, 6.1),
    (2.4, 6.1),
    (2.9, 6.55),
    (3.46, 6.7),
    (4.0, 6.85),
    (5.66, 8.1),
    (6.2, 8.35),
    (6.77, 9.1),
    (7.3, 9.7),
    (7.9, 9.95),
    (8.4, 10.0),
    (9.0, 10.0),
    (9.5, 9.8),
    (10.05, 9.3),
    (10.5, 8.6),
    (11.0, 7.9),
    (11.4, 7.15),
    (11.76, 6.4),
    (12.04, 5.65),
    (12.36, 4.9),
    (12.64, 4.2),
    (12.88, 3.45),
    (13.0, 2.7),
    (12.7, 2.0),
    (11.94, 1.25),
    (11.13, 0.5),
    (10.6, 0),
]
CAPO = [[-y, z] for y, z in reversed(CAPSIDE)] + [[y, z] for y, z in CAPSIDE[1:]]
CW, CZ = 10.96, 1.9
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["S346"].w,
            d=dr(26.0, "G9", "S346 to S418"),
            h=ph(11.9, "SIDE", "top of the two humps above the panel", 0.2),
            color="#1b1a1e",
            finish="satin",
            line=True,
            line_color="#efefec",
        )
    ),
    dims=dict(
        underside_above_panel=ph(CZ, "SIDE", "lower edge of the cap", 0.2),
        body_h=ph(10.0, "SIDE", "lower edge to the top of the humps", 0.15),
        valley_h=ph(6.1, "SIDE", "finger dip in the middle, above the lower edge", 0.2),
        line_w=ph(0.9, "CAPS", "white line across the dip and down both sides; the drawing shows 0.99", 0.1),
        tip_h=ph(2.7, "SIDE", "pointed ends, above the lower edge", 0.2),
        step_1=dr(2.9, "G9", "first ridge line from the middle"),
        step_2=dr(5.7, "G9", "second ridge line"),
    ),
    profile=dict(
        kind="solids",
        what="side outline [along the travel, height above the panel] pulled across the width, plus the white line",
        side_outline=[[y, f2(z + CZ)] for y, z in CAPO],
        base="panel face; the cap starts 1.9 above it",
        c="photo",
        src="SIDE+CAPS",
        tol=0.15,
        solids=[
            dict(pts=[[y, f2(z + CZ)] for y, z in CAPO], d=CW, turn=90, round=0.25),
            dict(box=[CW + 0.06, 0.9, 6.13], at=[0, 0, CZ], colour="#efefec"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="black plastic",
    colour="#1b1a1e",
    finish="satin, soft highlights on both humps",
    motion=dict(kind="slide", axis="y", travel_mm=dr(60, "G9", "scale from 180.4 to 240.4", 0.3)),
    detail=[
        "Saddle shape: a flat dip in the middle for the finger, two steps on each inner slope, a hump at each end, then a concave run down to a pointed tip.",
        "Both ends are the same.",
        "White line 0.9 mm wide across the dip; it runs down both long sides to the lower edge.",
        "Early units were photographed with light grey caps too; the sold ones are black.",
    ],
    mount="pushed onto the T-shaped steel lever",
    refs=[
        ("SIDE", "four caps from the end, outline"),
        ("CAPS", "three caps close up"),
        ("G9", "plan with all ridge lines"),
        ("HERO", "four caps at an angle"),
        ("U_LOWER", "used unit"),
        ("BLACK", "light caps on an early unit"),
    ],
    build=[
        "Pull the side outline 10.96 mm across.",
        "Break the edges 0.25 mm.",
        "Lay the white line over the dip and both sides.",
    ],
    unknown=["maker part number", "inside of the cap"],
)
P.part(
    "fader_lever",
    "Steel lever of the fader",
    "lever",
    dict(
        w=ph(1.2, "U_LEVER", "sheet thickness, across the travel", 0.3),
        d=ph(19.0, "U_LEVER", "upper bar, along the travel", 1.0),
        h=est(5.5, "ends inside the cap, just below its dip", 1.0),
    ),
    dims=dict(stem_d=ph(4.8, "SIDE", "neck between slot and cap", 0.3), bar_h=ph(2.0, "U_LEVER", "upper bar", 0.6)),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="U_LEVER+SIDE",
        tol=0.6,
        solids=[dict(box=[1.2, 4.8, 6.5], at=[0, 0, -3.0]), dict(box=[1.2, 19.0, 2.0], at=[0, 0, 3.5])],
    ),
    look=dict(type="lever"),
    material="steel",
    colour="#b9bcbc",
    finish="bright, bare",
    detail=[
        "T-shaped flat lever; the cap hides the bar, only the 4.8 mm neck shows between cap and slot.",
        "Moves with the cap.",
    ],
    refs=[("U_LEVER", "four levers without caps"), ("U_RED", "the same from the side"), ("SIDE", "neck below each cap")],
    build=["Flat T, 1.2 mm thick."],
    unknown=["depth below the panel"],
)
P.part(
    "fader_screw",
    "Fader screw",
    "screw",
    dict(dia=T["S287"].dia, h=est(0.05, "sits level with the panel or a little below", 0.3)),
    dims=dict(hole_dia=T["S286"].dia, recess="cross"),
    profile=dict(
        kind="solids",
        base="panel face",
        c="drw",
        src="G9",
        tol=0.1,
        solids=[
            dict(cyl=[4.49, 0.05], at=[0, 0, -0.35], colour="#050506"),
            dict(cyl=[3.5, 0.5], at=[0, 0, -0.55], bevel=0.2),
            dict(box=[1.9, 0.5, 0.6], at=[0, 0, -0.5], cut=True),
            dict(box=[0.5, 1.9, 0.6], at=[0, 0, -0.5], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1c",
    finish="black, satin",
    refs=[
        ("G9", "eight heads in their holes"),
        ("CAPS", "cross recess close up"),
        ("AMBER", "one screw beside a key"),
        ("U_LEVER", "empty holes on a used unit"),
    ],
    build=["Small dark head with a cross recess in a 4.5 mm hole, at both ends of every slot."],
    unknown=["thread (M3 is usual for slide faders)"],
)

# ---- 5. sockets, screw and labels ------------------------------------------------------------------------------------------
WALL = lambda z: f2(1.11 * (hc - (z - 5.0)) / 32.06)  # how far the leaning wall is behind the rim at height z above the desk
P.part(
    "rca",
    "Phono (RCA) socket",
    "socket",
    dict(
        dia=RR["S106"].dia,
        protrude=ph(5.1, "REAR+G9", "barrel stands 5.2 to 5.6 out of the rear edge; the wall lies 0.6 further in", 0.3),
    ),
    dims=dict(
        hole_dia=RR["S109"].dia,
        collar_dia=RR["S106"].dia,
        barrel_dia=RR["S110"].dia,
        insert_dia=ph(5.9, "REAR", "coloured ring", 0.2),
        bore_dia=ph(3.2, "REAR+G10", "S107", 0.15),
        collar_out=ph(0.5, "XLINK", "black collar, about level with the wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="wall face",
        c="drw",
        src="G10+REAR",
        tol=0.25,
        solids=[
            dict(cyl=[10.0, 3.5], at=[0, 0, -3.0], bevel=0.3, colour="#101012"),
            dict(rz=[[3.0, 5.7], [4.15, 5.7], [4.15, -2], [3.0, -2], [3.0, 5.7]], colour="#c6c3bc", metal=True),
            dict(rz=[[1.6, 5.2], [2.95, 5.2], [2.95, -2], [1.6, -2], [1.6, 5.2]], colour="#ca2c26"),
            dict(cyl=[3.2, 0.3], at=[0, 0, -2], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="rca"),
    material="nickel-plated barrel, plastic insert and collar",
    colour="#c6c3bc",
    finish="bright barrel; insert red #ca2c26 (R) or cream white #f7eed6 (L)",
    detail=[
        "Black round collar 10 mm in an 11 mm hole of the wall.",
        "Bright barrel 8.3 mm, coloured insert inside it.",
        "R (red) is on the left as you look at the rear, L (white) beside it.",
    ],
    standard="rca-phono-jack",
    refs=[
        ("REAR", "both sockets straight on"),
        ("G10", "all circles"),
        ("XLINK", "close up from the side"),
        ("U_REAR2", "used unit"),
    ],
    build=["Shared phono socket; one with red, one with cream insert."],
    unknown=["how far the insert sits inside the barrel"],
)
P.part(
    "rj45",
    "X:LINK socket, RJ45",
    "socket",
    dict(w=RR["S121"].w, hgt=RR["S121"].h, protrude=ph(0.3, "REAR+XLINK", "metal frame about level with the wall", 0.4)),
    dims=dict(
        opening_mouth_w=RR["S127"].w,
        mouth_h=RR["S127"].h,
        latch_w=dr(6.4, "G10", "S156 to S157"),
        hole_w=RR["S120"].w,
        hole_h=RR["S120"].h,
        contacts=8,
    ),
    profile=dict(
        kind="solids",
        base="wall face",
        c="drw",
        src="G10",
        tol=0.2,
        solids=[
            dict(box=[15.2, 11.6, 6], at=[0, 0, -5.7], colour="#c3c5c4", metal=True),
            dict(box=[12.0, 7.0, 6], at=[0, 0.5, -4.0], cut=True),
            dict(box=[6.4, 3.2, 6], at=[0, -4.2, -4.0], cut=True),
            dict(box=[12.4, 10.2, 0.3], at=[0, 0, -4.2], colour="#0b0b0c"),
        ]
        + [dict(box=[0.45, 1.8, 0.2], at=[f2(-3.57 + 1.02 * i), 3.6, -3.9], colour="#c9a54a", metal=True) for i in range(8)],
    ),
    look=dict(type="socket", style="rj45"),
    material="tinned steel shield, black plastic inside, gold contacts",
    colour="#c3c5c4",
    finish="bright shield",
    detail=["Latch side up, eight contacts at the bottom.", "The shield fills the wall opening with a gap of 0.5 mm."],
    standard="rj45-receptacle",
    refs=[
        ("REAR", "both sockets straight on"),
        ("G10", "shield, mouth and contacts"),
        ("U_REAR", "contacts from above"),
        ("XLINK", "close up"),
    ],
    build=["Shared RJ45 socket with metal shield."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=RR["S114"].w, hgt=RR["S114"].h, protrude=ph(0.3, "REAR+XLINK", "metal frame about level with the wall", 0.4)),
    dims=dict(
        mouth_w=RR["S115"].w,
        mouth_h=RR["S115"].h,
        tongue_w=RR["S117"].w,
        tongue_h=RR["S117"].h,
        hole_w=RR["S116"].w,
        hole_h=RR["S116"].h,
    ),
    profile=dict(
        kind="solids",
        base="wall face",
        c="drw",
        src="G10",
        tol=0.2,
        solids=[
            dict(box=[12.0, 10.8, 6], at=[0, 0, -5.7], colour="#c3c5c4", metal=True),
            dict(box=[8.5, 8.0, 6], r=1.2, at=[0, 0, -4.5], cut=True),
            dict(box=[8.5, 8.0, 0.3], at=[0, 0, -4.7], colour="#0b0b0c"),
            dict(box=[5.6, 3.0, 3.6], at=[0, 0, -4.4], colour="#0e0e10"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="tinned steel shell, black tongue",
    colour="#c3c5c4",
    finish="bright shell",
    standard="usb-b-receptacle",
    refs=[("REAR", "straight on"), ("G10", "shell, mouth and tongue"), ("XLINK", "close up"), ("U_REAR2", "used unit")],
    build=["Shared USB type B socket, bevelled corners up."],
    unknown=["depth"],
)
P.part(
    "rear_screw",
    "Screw between the phono sockets",
    "screw",
    dict(
        dia=ph(4.3, "REAR", "pan head; the drawing shows its 5.3 mm washer face", 0.2),
        h=ph(1.0, "REAR+XLINK", "stands out of the wall", 0.4),
    ),
    dims=dict(washer_dia=RR["S37"].dia, recess="six-lobe (Torx)", recess_dia=ph(2.2, "REAR", "star across its tips", 0.3)),
    profile=dict(
        kind="solids",
        base="wall face",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[dict(cyl=[5.3, 0.1], at=[0, 0, -0.2], colour="#0e0e10"), dict(cyl=[4.3, 1.1], at=[0, 0, -0.1], bevel=0.45)]
        + [dict(box=[2.2, 0.65, 1.2], at=[0, 0, 0.3], turn=a, cut=True) for a in (0, 60, 120)],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#2a2a2c",
    finish="dark, worn bright at the edges",
    detail=["Holds the block of the two phono sockets; it is no ground post."],
    refs=[("REAR", "straight on"), ("G10", "place and circle"), ("XLINK", "from the side"), ("U_REAR", "used unit")],
    build=["Low pan head with a six-lobe recess."],
    unknown=["thread and length"],
)
P.part(
    "phones_jack",
    "Headphone socket, 3.5 mm",
    "socket",
    dict(dia=FR["S57"].dia, protrude=ph(0.2, "JACK+U_FRONT", "bright ring about level with the floor of the sunk mark", 0.4)),
    dims=dict(ring_dia=FR["S57"].dia, hole_in_wall_dia=FR["S56"].dia, bore_dia=FR["S58"].dia),
    profile=dict(
        kind="solids",
        base="wall face",
        c="drw",
        src="G10",
        tol=0.3,
        solids=[
            dict(rz=[[1.755, 0.2], [2.8, 0.2], [3.0, 0], [3.0, -5], [1.755, -5], [1.755, 0.2]], colour="#b9bbb9", metal=True),
            dict(cyl=[3.6, 0.3], at=[0, 0, -5], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="nickel-plated bush",
    colour="#b9bbb9",
    finish="bright ring, dark bore",
    detail=["Lies in the middle of the sunk mark on the front wall."],
    standard="jack-3-5mm-receptacle",
    refs=[
        ("JACK", "close up straight on"),
        ("G10", "three circles and the sunk mark"),
        ("HERO", "front wall at an angle"),
        ("U_FRONT", "used unit"),
    ],
    build=["Shared 3.5 mm socket with a bright ring."],
    unknown=["how deep it sits"],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=ph(30, "U_BOTTOM", "white print on a dark label", 2), hgt=ph(9, "U_BOTTOM", "", 1.5), protrude=est(0.1, "film", 0.05)),
    look=dict(type="label"),
    material="printed film",
    colour="#d8d8d4",
    finish="satin",
    detail=[
        "Bar code and serial number: do not copy the number, use neutral text.",
        "Small round and square factory stickers lie beside it on the unit that was photographed; other units may have none.",
    ],
    refs=[("U_BOTTOM", "label and stickers"), ("REAR", "the underside is not seen here; nothing sticks out below")],
    build=["Thin rectangle with neutral lines."],
    unknown=["the front half of the underside"],
)

# ---- 6. places -------------------------------------------------------------------------------------------------------------
P.place("case", "body", CX, CY, 5.0)
P.place("top_panel", "cover", CX, CY, f2(H) - 1.5, parent="body")
for i, (x, y) in enumerate(((20.1, 21.0), (114.9, 21.0), (20.1, 336.7), (114.9, 336.7))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        ph(x, "U_BOTTOM+REAR", "centre of the disc", 0.5),
        ph(y, "SIDE+U_BOTTOM", "centre of the disc", 0.5),
        0,
        parent="body",
    )
XI = CX + XW + IZC * math.tan(LEAN) - DEEP - SHEET
for s, n in ((1, "right"), (-1, "left")):
    P.place(
        "side_inlay",
        f"inlay_{n}",
        ph(CX + s * (XI - CX), "SIDE+ENDUP", "sheet 1.0 thick on the floor of the recess", 0.4),
        ph(IYC, "SIDE", "middle of its length", 0.3),
        5.0 + IZC,
        parent="body",
        axis=(s * math.cos(LEAN), 0, -math.sin(LEAN)),
        mirror=s < 0 or None,
        note="lies parallel to the leaning wall",
    )
for i, k in enumerate(("S103", "S107", "S321", "S325", "S444", "S448", "S593", "S597")):
    P.place("panel_screw", f"panel_screw_{i + 1}", T[k].x, T[k].y, f2(H), parent="cover", face="top")
FS = [("S287", "S470"), ("S290", "S473"), ("S295", "S478"), ("S298", "S481")]
ENCS, POTS = [("S52", 1), ("S54", 2), ("S56", 3), ("S58", 4)], [
    ["S130", "S132", "S138", "S140"],
    ["S187", "S189", "S193", "S195"],
    ["S242", "S244", "S246", "S248"],
]
WIN = ["S79", "S86", "S87", "S94"]
PK = [["S157", "S160", "S164", "S168"], ["S209", "S212", "S216", "S220"], ["S261", "S264", "S268", "S272"]]
MK = [
    ["S496", "S500", "S506", "S511"],
    ["S512", "S516", "S522", "S527"],
    ["S528", "S532", "S538", "S543"],
    ["S544", "S548", "S554", "S559"],
]
SLOT = [("S336", "S432"), ("S337", "S433"), ("S338", "S434"), ("S339", "S435")]
for i in range(4):
    n = i + 1
    e = T[ENCS[i][0]]
    P.put("encoder_knob", f"encoder_{n}", e, "channels", f"Encoder {n}, turn and push", manual_ref="p.9, 1")
    P.place("encoder_nut", f"encoder_nut_{n}", e.x, e.y, f2(H), parent=f"encoder_{n}")
    P.put("encoder_window", f"window_{n}", T[WIN[i]], "channels", f"Light window of encoder {n}", manual_ref="p.9, 1")
    for j in range(3):
        q = T[POTS[j][i]]
        P.put("pot_knob", f"pot_{j + 1}_{n}", q, "channels", f"Pot, row {j + 1}, channel {n}", manual_ref="p.9, 2")
        P.place("pot_nut", f"pot_nut_{j + 1}_{n}", q.x, q.y, f2(H), parent=f"pot_{j + 1}_{n}")
        P.put("key", f"key_{j + 1}_{n}", T[PK[j][i]], "channels", f"Pot key, row {j + 1}, channel {n}", manual_ref="p.9, 3")
    a, b = T[SLOT[i][0]], T[SLOT[i][1]]
    P.put(
        "fader_cap",
        f"fader_{n}",
        (a.x, dr(210.5, "G9", "middle of the travel, as drawn")),
        "faders",
        f"Fader {n}",
        slot=dict(x=a.x, y0=a.y0, y1=b.y1, w=a.w),
        scale=dict(
            x0=f2(10.96 + 29.99 * i),
            x1=f2(15.6 + 29.99 * i),
            y0=180.43,
            y1=240.42,
            ticks=13,
            major_every=12,
            line_mm=0.33,
            major_line_mm=0.77,
        ),
        manual_ref="p.9, 4",
    )
    P.place("fader_lever", f"fader_lever_{n}", a.x, dr(210.5, "G9", "below its cap"), f2(H), parent=f"fader_{n}")
    for k, m in zip(FS[i], ("rear", "front")):
        P.place("fader_screw", f"fader_screw_{n}_{m}", T[k].x, T[k].y, f2(H), parent="cover", face="top")
    for j in range(4):
        L = "ABCDEFGHIJKLMNOP"[4 * j + i]
        P.put("key", f"grid_{j + 1}_{n}", T[MK[j][i]], "grid", f"Matrix key {L}", label=L, manual_ref="p.9, 5")
for k, n, name in (("S571", 5, "Lower left encoder, turn and push"), ("S575", 6, "Lower right encoder, turn and push; setup")):
    P.put("encoder_knob", f"encoder_{n}", T[k], "lower", name, manual_ref="p.9, 1; p.11")
    P.place("encoder_nut", f"encoder_nut_{n}", T[k].x, T[k].y, f2(H), parent=f"encoder_{n}")
P.put("key_large", "layer", T["S566"], "lower", "Layer", label="LAYER", manual_ref="p.9, 6; p.12")
P.put("key_large", "shift", T["S579"], "lower", "Shift; leaves setup", label="SHIFT", sublabel="EXIT SETUP", manual_ref="p.11")
up = lambda s: s.z + 5.0  # the end drawings count from the underside of the case
for part, id, s, name, lab, kw in (
    ("rca", "rear.audio_out_r", RR["S106"], "Audio out, right", "R", dict(style="rca_red")),
    ("rca", "rear.audio_out_l", RR["S100"], "Audio out, left", "L", dict(style="rca_white")),
    ("rj45", "rear.xlink_in", RR["S124"], "X:LINK in", "IN", {}),
    ("rj45", "rear.xlink_out", RR["S120"], "X:LINK out", "OUT", {}),
    ("usb_b", "rear.usb", RR["S114"], "USB", "USB", {}),
):
    P.put(part, id, (s.x, up(s)), "rear", name, face="rear", label=lab, face_y=WALL(float(up(s))), manual_ref="p.10", **kw)
P.place("rear_screw", "rear_screw", RR["S37"].x, WALL(14.2), up(RR["S37"]), face="rear", parent="body")
P.put(
    "phones_jack",
    "front.phones",
    (dr(67.5, "G10", "S57"), dr(25.12, "G10", "S57, 20.12 above the underside")),
    "front",
    "Headphones",
    face="front",
    face_y=f2(D) - WALL(25.1),
    manual_ref="p.10",
)
P.place(
    "serial_label",
    "serial_label",
    ph(74.5, "U_BOTTOM", "middle of the label", 2),
    ph(18.5, "U_BOTTOM", "middle of the label", 2),
    5.0,
    face="bottom",
    parent="body",
)

# ---- 7. printing -----------------------------------------------------------------------------------------------------------
WHITE, GLOSS = "#e9e9ea", "#050506"
# gloss black dots: rows and columns read on the rectified maker photo
OFF = {0.0: 2.9, 3.5: 2.4, 6.75: 2.08, 10.05: 1.75, 13.0: 1.76}
dots, holes = {d: [] for d in OFF.values()}, [(x, y, 9.2, 5.7) for x in COL for y in KEY_Y + GRID_Y] + [
    (x, 42.4, 6.4, 3.4) for x in COL
] + [(x, 334.75, 9.2, 9.2) for x in (COL[0], COL[3])]


def dot(c, off, y, limit=(12.3, 122.7)):
    x = COL[c] + off
    d = OFF[abs(off)]
    if limit[0] <= x <= limit[1] and not any(abs(x - a) < w - d / 2 and abs(y - b) < h - d / 2 for a, b, w, h in holes):
        dots[d].append([f2(x), f2(y)])


side = [s * o for o in OFF for s in ((1, -1) if o else (1,))]
for k in range(42):
    [dot(c, o, 21.3 + 3.546 * k, (15.5, 119.5) if k in (0, 41) else (12.3, 122.7)) for c in range(4) for o in side]
for k in range(19):
    [dot(c, o, 256.4 + 3.556 * k, (15.5, 119.5) if k == 0 else (12.3, 122.7)) for c in range(4) for o in side]
y = 256.4 + 3.556 * 19
[dot(0, o, y) for o in side if o >= -10.05]
[dot(3, o, y) for o in side if o <= 10.05]
for k in range(20, 25):
    [dot(c, o, 256.4 + 3.556 * k) for c in (0, 3) for o in (-10.05, 10.05)]
[dot(c, o, 256.4 + 3.556 * 25) for c in (0, 3) for o in (0.0, 3.5, -3.5, 6.75, -6.75)]
for d, L in dots.items():
    P.print(
        "printed_dots",
        [min(q[0] for q in L) - d / 2, min(q[1] for q in L) - d / 2, max(q[0] for q in L) + d / 2, max(q[1] for q in L) + d / 2],
        "TOP+CAPS",
        points=L,
        dot_mm=d,
        color=GLOSS,
        finish="gloss black on matt black",
        conf="photo",
        tol_mm=0.3,
        note="the openings of keys and windows cut into some of them",
    )
for i, k in enumerate(("S424", "S426", "S428")):
    x = f2(TP[k].x)
    P.print(
        "printed_line",
        [x - 0.17, 20.33, x + 0.17, 318.89],
        "G9",
        points=[[x, 20.33], [x, 318.89]],
        line_mm=0.33,
        color=WHITE,
        note="thin line between two channels",
    )
for id, L in TICKS.items():
    S = [q[:4] for q in L] + (
        [[COL[int(id[-1]) - 1], 37.94, COL[int(id[-1]) - 1], 38.45]]
        if id in ("encoder_1", "encoder_2", "encoder_3", "encoder_4")
        else []
    )
    xs, ys = [v for q in S for v in (q[0], q[2])], [v for q in S for v in (q[1], q[3])]
    P.print(
        "printed_lines",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        "G9",
        points=S,
        line_mm=0.35,
        color=WHITE,
        note=f"{len(S)} marks round {id}, every 30 degrees, square ends",
    )
for i in range(4):
    x0, x1 = f2(10.96 + 29.99 * i), f2(15.6 + 29.99 * i)
    P.print(
        "printed_lines",
        [x0, 185.27, x1, 235.59],
        "G9",
        points=[[x0, f2(185.43 + 5 * k), x1, f2(185.43 + 5 * k)] for k in range(11)],
        line_mm=0.33,
        color=WHITE,
        note=f"scale of fader {i + 1}",
    )
    P.print(
        "printed_lines",
        [x0, 180.04, x1, 240.81],
        "G9",
        points=[[x0, 180.43, x1, 180.43], [x0, 240.42, x1, 240.42]],
        line_mm=0.77,
        color=WHITE,
        note=f"thick end lines of fader {i + 1}",
    )
    for j in range(4):
        k = GRID_Y[j]
        P.text(
            "ABCDEFGHIJKLMNOP"[4 * j + i],
            TP.box(COL[i] - 2.2, k - 9.5, COL[i] + 2.2, k - 6.3),
            color=WHITE,
            font="humanist sans, capitals",
        )


def words(text, x0, y0, x1, y1, cap=None, face="top", file=TP, src="G9", **kw):
    b = file.box(x0, y0, x1, y1)
    h = cap or b.h
    P.print(
        "printed_text",
        b.rect,
        src,
        face=face,
        text=text,
        size_mm=h,
        text_size=round(float(h) / 0.716, 2),
        **dict(dict(color=WHITE, font="humanist sans, capitals"), **kw),
    )


words("(MIDI CH)", 17, 253.4, 28, 255.8, 1.65)
words("(LATCH LAYERS)", 43.5, 253.4, 61.3, 255.8, 1.65)
words("LAYER", 17.8, 322.0, 27.2, 324.8)
words("SHIFT", 108, 322.0, 117, 324.8)
words("POWER ON SETUP", 72.6, 322.2, 92.6, 324.6, 1.66)
words("\u25c4\u25ba SCROLL", 76.2, 345.7, 88.8, 347.9, 1.66)
words("\u25bc SEL", 79.9, 348.2, 86.5, 350.3, 1.65)
words("EXIT SETUP", 106.2, 345.2, 119, 347.3, 1.65)
P.brand([15.34, 8.01, 60.22, 15.66], "G9", "name badge: framed model name with the product mark")
P.brand([75.0, 8.9, 119.7, 14.7], "G9", "maker name")
SUNK = dict(
    color="#17171a", relief="sunk into the plastic, about 0.3 mm (est), same colour as the wall", font="humanist sans, capitals"
)


def wall(text, x0, z0, x1, z1):
    b = RR.box(x0, z0, x1, z1)
    P.print(
        "printed_text",
        [f2(b.x0), f2(b.z0 + 5), f2(b.x1), f2(b.z1 + 5)],
        "G10",
        face="rear",
        text=text,
        size_mm=2.2,
        text_size=3.07,
        **SUNK,
    )


wall("AUDIO", 95.2, 24.8, 102.8, 27.3)
wall("OUT", 96.6, 21.6, 101.5, 24.0)
wall("R", 105, 6.8, 106.7, 9.2)
wall("L", 91.3, 6.9, 92.7, 9.3)
wall("IN", 69.6, 7.0, 71.8, 9.4)
wall("OUT", 48.3, 6.9, 53.1, 9.4)
wall("USB", 27.1, 25.0, 31.8, 27.4)
P.brand([49.51, 30.0, 70.6, 33.73], "G10", "sunk X:LINK mark above the two sockets", face="rear")
P.brand([56.94, 14.85, 77.44, 34.14], "G10", "sunk product mark round the headphone socket", face="front")
P.print("printed_icon", [63.79, 8.32, 71.54, 13.35], "G10", face="front", icon="headphones", line_mm=0.6, **SUNK)
for f in ("right", "left"):
    P.brand([37.7, 8.0, 100.2, 20.9], "SIDE", "black product mark and name printed on the metal inlay", face=f)

# ---- 8. proof and words ----------------------------------------------------------------------------------------------------
LENS = "The camera belongs to a copy of the photo without lens bend: place in the photo = c + f (x s, u y s) with s = 1 + k1 (x2 + y2), x and y = place in the copy minus its centre_px, divided by f; %s."
for k in ("hero", "rear", "side"):
    f = f"{RAW}/work/cam-{k}.json"
    if os.path.exists(f):
        q = json.load(open(f))["lens"]
        P.camera_file(
            k.upper(),
            f"work/cam-{k}.json",
            note=LENS % f"k1 {q['k1']}, u {q['upright']}, the copy starts at pixel {q['crop']} of the photo",
        )
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
P.gaps = [
    "Inside: no open picture of the opened unit, its boards or its switches was found; wall thickness, board and screw lengths stay unknown.",
    "Bottom: one photo of the rear half only (feet, serial label, flat underside); the front half is taken as flat with two more feet.",
    "Spare parts: no shop page of a single knob or fader cap could be opened; part numbers were seen only in search results and are not confirmed for this unit.",
    "The maker's blank overlay template (1:1 cut drawing) lies behind a bot check: link in images.json.",
]
P.brief = dict(
    summary="Slim black controller of a hand's width: steel top with 18 satin knobs, 30 milky keys that glow red, amber or green, 4 windows and 4 faders, in a plastic tub with leaning walls and a brushed metal inlay along each end.",
    start_from="Case, panel, foot, knobs, keys, windows, caps, screws and RJ45 socket are the same pieces as on the Xone:K1 (packet allen-heath-xone-k1); the K2 adds the phono sockets, the headphone socket, the inlays with print and the printing for setup.",
    new_shapes=[
        "Saddle-shaped fader cap from its side outline.",
        "Knob with six short grooves over a round-shouldered skirt, flat top (encoder) or dome with a white line (pot).",
        "Two-step milky key.",
        "Recess with a sloping band for the metal inlay.",
    ],
)
P.play = [
    "ENCODERS: turn without end stops and push; the window below shows the state of the switch.",
    "POTS: turn 300 degrees between the end marks.",
    "KEYS: every key and window can glow red, amber or green.",
    "FADERS: slide 60 mm; 0 at the player's end, 127 at the rear end.",
    "LAYER: steps through the layers red, amber, green when latching layers are on.",
    "LOWER RIGHT ENCODER held while USB is plugged in: setup mode, keys A to P flash red three times; SHIFT (EXIT SETUP) leaves it.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
