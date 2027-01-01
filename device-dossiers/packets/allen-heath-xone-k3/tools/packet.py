"""Allen & Heath Xone:K3 packet. Run in the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-k3/ (work/cam-*.json and work/flat.json = solved photos).
Places were read on photos that were laid flat at 20 px per mm (top, rear, front, both ends, underside); the frame is the published 135 x 358.
"""

import os, sys, json, math

KIT = os.environ.get(
    "MEASURE_KIT",
    (
        "/home/user/kit-allen-heath-xone-k3"
        if os.path.exists("/home/user/kit-allen-heath-xone-k3/kit.py")
        else "/home/user/measure-kit"
    ),
)
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-k3"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
AH, TH, EN, AF = "allen-heath_Xone-K3-", "thomann_207813", "energyson_xone-k3", "audiofanzine_allen-heath-xone-k3-"
UG, TS = "manual/Allen_Heath_Xone_K3_User_Guide.pdf", "manual/RS5652_XoneK3-Technical-Specifications.pdf"
S = P.source
S(
    "DIM",
    "allen-heath_39744783050897.png",
    title="Maker dimension drawing: 134.40 x 357.40, R19.8, 33.00, 49.50, 1.00, 85 degrees, 19.00",
    tag="drw",
    tol=0.1,
)
S("GUIDE", UG, title="User guide: controls, setup, connections, specifications")
S("SPEC", TS, title="Maker technical data sheet RS5652: sizes, weights, controls")
S("TTOP", "thomann_20781431.jpg", title="Shop photo straight on the top, keys lit, 7444 px, 20 px per mm", tag="photo", tol=0.1)
S("TOP", EN + "_80e4a0.jpg", title="Maker photo straight on the top, 4000 px, 10.4 px per mm", tag="photo", tol=0.15)
S("REAR", EN + ".jpg", title="Maker photo straight on the rear wall, 3156 px, 22.5 px per mm", tag="photo", tol=0.1)
S("FRONT", EN + "_e4e5a5.jpg", title="Maker photo straight on the front wall, 3173 px, 22.6 px per mm", tag="photo", tol=0.15)
S("LEFT", EN + "_933159.jpg", title="Maker photo straight on the left end, 5198 px, 14.4 px per mm", tag="photo", tol=0.2)
S("RIGHT", EN + "_7f7bc5.jpg", title="Maker photo straight on the right end, 5179 px", tag="photo", tol=0.2)
S("ANGLE", EN + "_3c871a.jpg", title="Maker photo, three-quarter view from the front left, 2869 px")
S("TFRONT", "thomann_20781421.jpg", title="Shop photo, front end close up, 3000 px", tag="photo", tol=0.25)
S("TBACK", "thomann_20781422.jpg", title="Shop photo, rear end close up, 3000 px", tag="photo", tol=0.25)
S("TBOTTOM", "thomann_20781392.jpg", title="Shop photo straight on the underside, 3000 px", tag="photo", tol=0.25)
S("TREAR", "thomann_20781371.jpg", title="Shop photo straight on the rear, 3000 px", tag="photo", tol=0.2)
S("TOFF", "thomann_20781397.jpg", title="Shop photo, switched off, with its cable, 3000 px")
S("TLOW", "thomann_20781398.jpg", title="Shop photo, low from the right, 3000 px")
S("A372", "thomann_20781372.jpg", title="Shop photo from the front left, 3000 px")
S("A373", "thomann_20781373.jpg", title="Shop photo from the front right, 3000 px")
S("A383", "thomann_20781383.jpg", title="Shop photo from the rear and above, 5842 px")
S("U_TOP", AF + "6658246.jpg", title="Used unit: whole top, switched off")
S("U_REAR", AF + "6658247.jpg", title="Used unit: rear left corner close up")
S("U_CAPS", AF + "6658248.jpg", title="Used unit: fader caps, keys and SHIFT close up, switched off")
S("U_END", AF + "6658249.jpg", title="Used unit: end wall with its finger recess")
S("U_BOTTOM", AF + "6658250.jpg", title="Used unit: whole underside")
S("U_TABLE", AF + "6830650.jpg", title="Used unit: whole top on a white table")
S("STAGE", EN + "_060120.jpg", title="Unit on a stage from behind, X:LINK lead plugged in")
S(
    "PAGE",
    url="https://www.allen-heath.com/hardware/xone-series/xonek3/",
    title='Maker product page: "die cast chassis with steel front panel", "nutted" pots',
    kind="page",
)
S("SHOP", url="https://www.thomann.co.uk/allen_heath_xone_k3.htm", title="Shop page: sizes and weight", kind="page")
ph = lambda v, src, how="", tol=0.15: photo(v, src, how, tol)
dr = lambda v, src="DIM", how="", tol=0.1: drw(v, src, how, tol)
f2 = lambda v: round(float(v), 2)
rad = math.radians


def smooth(pts, step=0.6):
    """a soft curve through points that were read by eye (Catmull-Rom), so that the piece has no visible facets"""
    q, out = [pts[0]] + list(pts) + [pts[-1]], []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        n = max(1, round(math.dist(b, c) / step))
        for k in range(n):
            t = k / n
            out.append(
                [
                    round(
                        0.5
                        * (
                            2 * b[i]
                            + (c[i] - a[i]) * t
                            + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t
                            + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t**3
                        ),
                        3,
                    )
                    for i in (0, 1)
                ]
            )
    return out + [list(pts[-1])]


COL = [ph(v, "TTOP", "from the printed ring round the pots; equal steps of 30.05", 0.1) for v in (22.41, 52.47, 82.51, 112.57)]
POT_Y = [ph(v, "TTOP", "centre of the printed ring", 0.1) for v in (58.55, 97.59, 136.58)]
KEY_Y = [ph(v, "TTOP", "middle of the opening", 0.15) for v in (77.35, 116.5, 155.45)]
GRID_Y = [ph(v, "TTOP", "middle of the opening", 0.15) for v in (265.37, 281.4, 297.45, 313.55)]
ENC_Y, WIN_Y, BIG_Y = (
    ph(30.44, "TTOP", "centre of the printed marks", 0.1),
    ph(42.4, "TTOP", "middle of the opening", 0.15),
    ph(335.1, "TTOP", "middle of the opening", 0.15),
)

# ---- 1. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(135, "SPEC", "the drawing has 134.40; seen from above 134.5 to 134.8"), pub(
    358, "SPEC", "the drawing has 357.40; seen from above 357.4 to 358.0"
)
FOOT, RIM = dr(1.0, "DIM", "foot; 1.3 to 1.4 read on the front and rear photo", 0.3), dr(
    33.0, "DIM", "desk to the upper edge of the case; 32.97 on the rear photo"
)
STEP = ph(0.3, "REAR+FRONT", "dark edge of the steel panel above the silver rim: .34 at the rear, .12 to .25 at the front", 0.12)
H = ph(float(RIM) + float(STEP), "DIM+REAR", "desk to the face of the steel panel: rim plus the step", 0.15)
ZE = ph(16.2, "DIM+REAR", "49.50 less the panel face; 49.54 solved on the rear photo", 0.15)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:K3",
    maker="Allen & Heath Ltd",
    category="controller",
    decks=None,
    mixer_channels=4,
    year_released=pub(2025, "PAGE"),
    status="current",
    colours=["black panel in a silver-grey case"],
    naming='Show as "in the style of a compact 4-channel MIDI controller"; never as the maker\'s product.',
)
FEET = [(22.8, 20.7), (112.2, 20.7), (22.8, 335.5), (112.2, 335.5)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=dr(19.8, "DIM", "corner seen from above"),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(49.5, "SPEC", "desk to the top of the encoder knobs"), weight_kg=pub(1.25, "SPEC")
    ),
    measured=dict(
        case_rim_above_desk_mm=RIM,
        underside_above_desk_mm=FOOT,
        width_on_the_drawing_mm=dr(134.4),
        depth_on_the_drawing_mm=dr(357.4),
        overall_height_mm=ph(49.54, "REAR", "camera solved, desk to knob top", 0.15),
        wall_lean_deg=dr(
            5.0, "DIM", "front, left and right wall lean in toward the desk (85 degrees); the rear wall is upright", 0.5
        ),
    ),
    feet=dict(count=4, dia_mm=20.3, centres_mm=[list(q) for q in FEET]),
    engine=dict(
        body_color="#a9b3b4",
        face_color="#a9b3b4",
        top_color="#17181b",
        legend_color="#f2f2f2",
        top_roughness=0.7,
        top_metalness=0.0,
        body_roughness=0.5,
        body_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="bottom_case",
        material='die-cast metal (maker page: "die cast chassis")',
        finish="silver-grey metallic paint with a coarse grain",
        color="#a9b3b4",
        src="LEFT",
    ),
    dict(
        part="top_cover",
        material='steel (maker page: "steel front panel")',
        finish="matt black coat with a fine grain, white print",
        color="#17181b",
        src="TTOP",
    ),
    dict(
        part="key_rgb",
        material="milky translucent plastic with a black printed top",
        finish="satin",
        color="#8d959c",
        src="U_CAPS",
    ),
    dict(part="encoder_knob", material="black plastic with a soft skin", finish="satin", color="#1c1e22", src="TBACK"),
]
P.specs = dict(
    power="USB bus, 5 V, 450 mA; more units through X:LINK",
    interface="USB-C (USB 2.0), class compliant MIDI",
    controls="52: 6 push encoders, 12 pots with 270 degrees, 4 faders of 60 mm, 30 keys",
    lights="34 RGB lights, 16 colours: 30 keys and 4 windows",
    audio="none: no sound card, no phono and no headphone socket, unlike the Xone:K2",
    weight_kg=1.25,
    packed_with="USB-C lead of 1 m, card with a QR code, safety booklet",
    packed_size_mm="190 x 445 x 85, 1.6 kg",
)
P.io = [
    dict(panel="rear", what="X:LINK in, RJ45", count=1),
    dict(panel="rear", what="X:LINK out, RJ45", count=1),
    dict(panel="rear", what="USB-C", count=1),
]
P.check("width: the maker drawing against the published size", 134.4, 135, "DIM", 0.6)
P.check("depth: the maker drawing against the published size", 357.4, 358, "DIM", 0.6)
P.check("overall height: rim, step and encoder knob against the published height", float(H) + float(ZE), 49.5, "SPEC", 0.5)
P.check("overall height solved on the rear photo", 49.54, 49.5, "REAR", 0.5)
P.check("width of the case on the rear photo against the drawing", 134.3, 134.4, "REAR+DIM", 0.5)
P.check("distance of the feet along the unit: underside photo against the drawing", 335.5 - 20.7, 314.8, "TBOTTOM+DIM", 0.5)
P.check("distance of the feet across the unit: underside photo against the drawing", 112.2 - 22.8, 89.4, "TBOTTOM+DIM", 0.5)

# ---- 2. case pieces --------------------------------------------------------------------------------------------------------
CX, CY, F, HC = float(W) / 2, float(D) / 2, float(FOOT), f2(float(RIM) - float(FOOT))
LEAN = f2(HC * math.tan(rad(5)))
RECESS = [[0, -2]] + smooth(
    [[0, 0], [0.15, 3], [0.4, 5], [1.0, 9], [1.8, 11.5], [3.5, 14.3], [6.0, 16.6], [9.0, 17.95], [12.0, 18.2]], 1.2
)
gate = lambda x, z, w, h, r=0.3, deep=14: dict(
    box=[w, h, deep], r=r, at=[f2(x - CX), f2(-CY + deep - 1), f2(z - F)], axis=[0, -1, 0], cut=True
)
P.part(
    "bottom_case",
    "Die-cast case",
    "chassis",
    dict(
        w=dr(134.4, "DIM", "the published 135 is rounded; 134.3 on the rear photo", 0.3),
        d=dr(357.4, "DIM", "the published 358 is rounded", 0.4),
        h=HC,
    ),
    dims=dict(
        pocket_w=ph(130.7, "TTOP", "inner edge of the rim"),
        pocket_d=ph(353.6, "TTOP", "inner edge of the rim"),
        pocket_corner_r=ph(17.7, "TTOP", "", 0.4),
        pocket_depth=est(1.2, "panel 1.5 mm thick, 0.3 of it above the rim", 0.5),
        rim_w=ph(1.9, "DIM+TTOP", "case outline less the pocket; 2.0 to 2.3 read on the photos", 0.3),
        lean_mm=dr(LEAN, "DIM", "left, right and front wall at 85 degrees over 32 mm", 0.3),
        bottom_edge_r=ph(1.0, "REAR+LEFT", "round between wall and underside", 0.4),
        rim_edge_r=ph(0.4, "TTOP", "bright line along the rim", 0.2),
        recess_top_above_desk=dr(19.0, "DIM", "19.0 to 19.4 on the photo", 0.3),
        recess_y0=ph(28.5, "LEFT+RIGHT", "at the underside", 0.3),
        recess_y1=ph(328.9, "LEFT+RIGHT", "at the underside", 0.3),
        recess_inner_x=ph(20.7, "TBOTTOM", "inner wall of the recess, left; right is its mirror image", 0.5),
        recess_fillet_r=ph(11, "LEFT+TBOTTOM", "round from the inner wall to the ceiling", 1.5),
        tray_w=ph(85, "TBOTTOM", "sunk field of the underside", 0.8),
        tray_d=ph(299.5, "TBOTTOM", "", 0.8),
        tray_corner_r=ph(17.5, "TBOTTOM", "", 1),
        tray_deep=est(1.5, "shadow of its sloping edge; no picture shows the depth", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 1.0 mm above the desk",
        c="drw",
        src="DIM+LEFT+REAR+TBOTTOM",
        tol=0.4,
        solids=[
            dict(
                inset=[[LEAN + 1.0, 0], [LEAN + 0.3, 0.3], [LEAN - 0.05, 1.0], [0, HC]],
                w=134.4,
                d=f2(357.4 + LEAN),
                r=19.8,
                at=[0, f2(-LEAN / 2), 0],
                within=dict(
                    inset=[[0.9, 0], [0.25, 0.3], [0, 1.0], [0, HC - 0.4], [0.12, HC - 0.12], [0.4, HC]], w=134.4, d=357.4, r=19.8
                ),
            ),
            dict(box=[130.7, 353.6, 5], r=17.7, at=[0, 0, HC - 1.2], cut=True),
            dict(box=[125.0, 348.0, 8], r=15, at=[0, 0, HC - 8], cut=True),
        ]
        + [dict(inset=RECESS, w=2 * 20.7, d=300.4, r=18.0, at=[s * 67.2, f2(178.7 - CY), 0], cut=True) for s in (-1, 1)]
        + [dict(inset=[[-1.0, -0.6], [0, 0], [2.4, 1.5]], w=85.0, d=299.5, r=17.5, at=[0, f2(179.25 - CY), 0], cut=True)]
        + [
            gate(77.1, 16.75, 17.3, 12.9),
            gate(57.15, 16.75, 17.3, 12.9),
            gate(32.8, 17.2, 9.9, 3.9, 1.95),
            dict(cyl=[4.8, 14], at=[f2(32.83 - CX), -CY + 13, 10.75], axis=[0, -1, 0], cut=True),
            dict(box=[124.8, 347.8, 0.2], r=14.9, at=[0, 0, HC - 7.99], colour="#08080a"),
        ],
    ),
    look=dict(type="chassis"),
    material="die-cast metal, painted",
    colour="#a9b3b4",
    finish="silver-grey metallic paint with a coarse grain, the same on all walls and on the underside",
    detail=[
        "One shell of cast metal: 134.4 x 357.4 at the rim (the published 135 x 358 is rounded; the piece stands in the middle of that frame); front, left and right wall lean in 5 degrees toward the desk, the rear wall stands upright.",
        "A flat rim about 2.1 mm wide runs round the steel panel; between them is a dark gap of 0.3 to 0.5 mm.",
        "Each end wall has a long finger recess, open at the underside: 19 mm high, its ceiling rounds down into an upright inner wall 20.7 mm in from the edge. Left and right are mirror images.",
        "Underside: sunk field with a sloping edge between the two recesses; four rubber feet stand on the corners outside it.",
        "The product mark is sunk into the front wall (about 0.3 mm, estimated) in the same colour: leave that zone blank.",
        "No screw heads are in sight on the walls or on the underside.",
    ],
    refs=[
        ("DIM", "outline, lean, heights and feet with figures"),
        ("LEFT", "left end with the recess"),
        ("RIGHT", "right end"),
        ("REAR", "rear wall with every opening"),
        ("FRONT", "front wall"),
        ("TBOTTOM", "underside straight on"),
        ("U_BOTTOM", "underside of a used unit"),
        ("U_END", "recess of a used unit"),
    ],
    build=[
        "Leaning shell from the solids; the rear wall stays upright.",
        "Cut the pocket for the steel panel.",
        "Cut the two finger recesses with their round ceiling.",
        "Cut the openings of the rear wall.",
        "Sink the field of the underside.",
        "Paint: coarse metallic grain, visible at 0.3 mm size.",
    ],
    unknown=[
        "wall thickness and the inside",
        "depth of the sunk field and of the sunk mark",
        "where the case is screwed together (most likely under the panel)",
    ],
)
P.part(
    "top_cover",
    "Steel top panel (cover)",
    "plate",
    dict(
        w=ph(130.1, "TTOP", "edge to edge", 0.2),
        d=ph(352.5, "TTOP", "edge to edge", 0.3),
        h=est(1.5, "usual sheet for a steel front panel; 0.3 of it stands above the rim", 0.5),
    ),
    dims=dict(
        corner_r=ph(17.4, "TTOP", "", 0.3),
        gap_to_case=ph(0.4, "TTOP", "", 0.2),
        proud_of_rim=STEP,
        edge_r=ph(0.3, "TTOP", "bright line along the edge", 0.2),
    ),
    look=dict(type="plate"),
    material="steel",
    colour="#17181b",
    finish="matt black coat with a fine grain, white print",
    detail=[
        "Held by eight black countersunk Torx screws.",
        "Eight smaller Torx screws at the ends of the four slots hold the faders.",
        "Inside each slot two soft dark lips (dust seal) meet in the middle; they lie a little below the panel.",
        "Matt coat with a grain of about 0.3 mm; soft bluish sheen under studio light.",
    ],
    refs=[
        ("TTOP", "outline, openings and print at 20 px per mm"),
        ("TOP", "the same on the maker photo"),
        ("REAR", "edge of the plate above the rim"),
        ("U_TOP", "used unit"),
        ("TFRONT", "grain and print close up"),
    ],
    build=[
        "Flat plate, 17.4 mm corners, upper edge rounded 0.3 mm.",
        "Cut one opening for every key, window and fader slot from assembly.json.",
        "Print from dossier.json in white.",
    ],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=ph(20.3, "TBOTTOM", "20.2 to 20.5 from below, 19.9 on the rear photo; the drawing has a circle of 20.75", 0.4), h=FOOT
    ),
    dims=dict(edge_r=ph(0.3, "REAR", "lower edge", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[9.8, 0], [10.05, 0.15], [10.15, 0.4], [10.15, 1.0]],
        base="desk",
        c="photo",
        src="TBOTTOM+REAR",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101318",
    finish="matt",
    refs=[
        ("TBOTTOM", "four black discs"),
        ("U_BOTTOM", "used unit"),
        ("REAR", "both rear feet from the side"),
        ("DIM", "places"),
    ],
    build=["Flat disc with a soft lower edge."],
    unknown=["how it is fixed (glued, most likely)"],
)
star = lambda d, z, deep: [dict(box=[d, f2(d * 0.3), deep + 1], at=[0, 0, z - deep], turn=a, cut=True) for a in (0, 60, 120)]
P.part(
    "panel_screw",
    "Countersunk panel screw",
    "screw",
    dict(dia=ph(5.24, "TTOP", "head", 0.1), h=est(0.05, "about flush with the panel", 0.15)),
    dims=dict(
        countersink_dia=ph(6.6, "TTOP", "dark ring round the head", 0.2),
        recess="six-lobe (Torx)",
        recess_dia=ph(2.6, "TTOP", "star across its tips", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="TTOP+TFRONT",
        tol=0.2,
        solids=[
            dict(cyl=[6.6, 0.04], at=[0, 0, 0], colour="#060607"),
            dict(rz=[[1.5, -1.4], [2.62, -0.3], [2.62, 0.05], [2.4, 0.1]]),
        ]
        + star(2.6, 0.1, 1.1),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1c",
    finish="black oxide, satin",
    refs=[("TTOP", "eight heads"), ("TFRONT", "two heads close up"), ("U_CAPS", "head on a used unit")],
    build=["Countersunk head level with the panel in a dark ring, six-lobe recess."],
    unknown=["thread and length"],
)
P.part(
    "fader_screw",
    "Fader screw",
    "screw",
    dict(dia=ph(3.8, "TTOP", "head", 0.15), h=est(0.05, "about level with the panel", 0.3)),
    dims=dict(hole_dia=ph(4.35, "TTOP", "", 0.15), recess="six-lobe (Torx)"),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="TTOP",
        tol=0.2,
        solids=[dict(cyl=[4.35, 0.03], at=[0, 0, 0], colour="#060607"), dict(cyl=[3.8, 1.0], at=[0, 0, -0.93], bevel=0.12)]
        + star(1.9, 0.07, 0.7),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1c",
    finish="black, satin",
    refs=[("TTOP", "eight heads at the slot ends"), ("TFRONT", "close up"), ("TLOW", "heads at a low angle")],
    build=["Small dark head at both ends of every slot."],
    unknown=["thread (M3 is usual for slide faders)"],
)

# ---- 3. knobs --------------------------------------------------------------------------------------------------------------
# outline [depth below the knob top, radius]: read on the Xone:K2 rear photo, then checked on the K3 rear photo (skirt 16.07, cap 11.86 above and 12.04 at its foot, 14.1 from the top to the lower edge, shoulder 9.3 below the top)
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


def groove(top, low, r):
    out = []
    for a in (30, 90, 150, 210, 270, 330):
        out.append(
            dict(cyl=[1.0, f2(top - low)], at=[f2(r * math.sin(rad(a))), f2(-r * math.cos(rad(a))), f2(low)], bevel=0.3, cut=True)
        )
    return out


KNOB = dict(
    material="black plastic with a soft satin skin",
    colour="#1c1e22",
    finish="satin; the grooves and the lower edge catch the light",
)
SAME = "same piece as on the Xone:K2 (packet allen-heath-xone-k2)"
P.part(
    "encoder_knob",
    "Push encoder knob, flat top",
    "encoder",
    dict(dia=ph(12.04, "REAR", "cap at its foot", 0.1), skirt_dia=ph(16.07, "REAR+FRONT", "lower edge", 0.1), h=ZE),
    dims=dict(
        underside_above_panel=ph(2.05, "REAR", "lower edge of the skirt", 0.15),
        cap_top_dia=ph(11.2, "REAR", "below the round edge", 0.2),
        flat_top_dia=ph(8.6, "TBACK", "where the edge begins to round", 0.4),
        skirt_top_above_panel=ph(6.8, "REAR", "corner between cap and skirt", 0.2),
        groove_w=ph(1.0, "REAR+TBACK", "six grooves", 0.25),
        groove_len=ph(6.9, "REAR", "round lower end", 0.4),
        groove_deep=ph(0.4, "TBACK", "shadow in the groove", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the panel] and six grooves",
        rz=ERZ,
        base="panel face; the knob starts 2.05 above it",
        c="photo",
        src="REAR",
        tol=0.15,
        solids=[dict(rz=ERZ)] + groove(f2(ZE) + 1, f2(ZE) - 6.9, 5.85),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#1c1e22", body_color="#1c1e22", ribs=6),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, travel_mm=est(0.5, "usual push switch of an encoder", 0.3)),
    detail=[
        "Flat top with a shallow dish, no line: that is how it differs from the pot knob.",
        "The bright nut can be seen below the skirt from low angles.",
        SAME + "; all sizes were checked on the K3 rear photo.",
    ],
    mount="pushed onto the shaft of the encoder",
    refs=[
        ("REAR", "four knobs from behind, side outline"),
        ("FRONT", "two knobs from the front"),
        ("TBACK", "four knobs close up"),
        ("TFRONT", "two lower knobs close up"),
        ("U_CAPS", "used unit"),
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
        w=ph(11.0, "REAR+FRONT", "across the flats", 0.2),
        d=ph(11.0, "REAR+FRONT", "across the flats", 0.2),
        h=ph(1.4, "FRONT", "top of the nut above the panel", 0.15),
    ),
    dims=dict(
        bush_dia=ph(8.2, "REAR", "dark neck between nut and knob", 0.4), across_corners=ph(12.7, "REAR", "11.0 / cos 30", 0.2)
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="REAR+FRONT",
        tol=0.2,
        solids=[
            dict(
                xy=[[f2(6.351 * math.cos(rad(a))), f2(6.351 * math.sin(rad(a)))] for a in (0, 60, 120, 180, 240, 300)],
                h=1.4,
                metal=True,
                colour="#c9ccca",
            ),
            dict(cyl=[8.2, 1.0], at=[0, 0, 1.35], colour="#141416"),
        ],
    ),
    look=dict(type="nut"),
    material="steel, bright zinc",
    colour="#c9ccca",
    finish="bright, slightly rounded upper edges",
    detail=["Seen from low angles below the encoder skirts; the skirt covers it from above."],
    refs=[("REAR", "four nuts from behind"), ("FRONT", "two nuts from the front"), ("RIGHT", "nut below an encoder")],
    build=["Hexagon 11 mm across flats, 1.4 high, corners chamfered.", "Dark neck 8.2 mm on it."],
    unknown=["thread (M7 or M9 bush is usual)"],
)
P.part(
    "pot_knob",
    "Rotary knob with white line, domed top",
    "knob",
    dict(
        dia=ph(12.04, "LEFT+RIGHT", "cap at its foot", 0.2),
        skirt_dia=ph(16.1, "LEFT+RIGHT", "lower edge", 0.2),
        h=ph(15.1, "LEFT+RIGHT", "top of the dome above the panel; 15.35 on the left end", 0.3),
    ),
    dims=dict(
        underside_above_panel=ph(1.1, "LEFT", "lower edge of the skirt", 0.25),
        skirt_top_above_panel=ph(5.4, "LEFT", "corner between cap and skirt", 0.25),
        line_w=ph(1.0, "TBACK+TTOP", "white line", 0.15),
        line_r0=ph(0.4, "TTOP", "round end near the middle of the dome", 0.3),
        line_low_end=ph(5.9, "TBACK+LEFT", "round end at the foot of the cap, above the panel", 0.4),
        groove_w=ph(1.0, "TBACK", "six grooves", 0.25),
        groove_len=ph(6.4, "LEFT", "both ends round", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the panel], six grooves and the white line",
        rz=PRZ,
        base="panel face; the knob starts 1.1 above it",
        c="photo",
        src="LEFT+TBACK",
        tol=0.25,
        solids=[dict(rz=PRZ)]
        + groove(14.3, 7.9, 5.95)
        + [
            dict(
                box=[1.0, 6.4, 12.0],
                r=0.45,
                at=[0, -3.5, 5.9],
                within=dict(rz=[[r + 0.04, z + 0.03] for r, z in PRZ]),
                colour="#f2f2f0",
            )
        ],
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1c1e22", body_color="#1c1e22", ribs=6),
    motion=dict(kind="rotate", axis="z", range_deg=pub(270, "SPEC")),
    detail=[
        "Low dome instead of the flat top of the encoder knob.",
        "White line 1.0 mm wide: from the middle of the dome over the edge and down the cap; it ends with a round end at the foot of the cap, not on the skirt.",
        "Six short grooves; the line lies in the middle between two of them.",
        "End stops: 225 and 135 degrees (270 degrees of travel).",
        "Body " + SAME + "; there the line runs on over the shoulder of the skirt.",
    ],
    mount="pushed onto the shaft of the pot",
    refs=[
        ("LEFT", "twelve knobs from the end, outline"),
        ("RIGHT", "the same from the other end"),
        ("TBACK", "knobs and lines close up"),
        ("TTOP", "twelve knobs from above"),
        ("ANGLE", "lines upright"),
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
    dict(dia=ph(11.5, "LEFT+RIGHT", "dark ring below the skirt", 0.8), h=ph(1.0, "LEFT", "fills the gap below the skirt", 0.3)),
    look=dict(type="nut"),
    material="steel or plastic, black",
    colour="#121214",
    finish="satin black",
    detail=[
        "Hardly seen: the skirt of the pot knob covers it, only a dark line shows from the side.",
        'The maker calls it "nutted pots": every pot is held to the steel panel by its nut.',
    ],
    refs=[("LEFT", "dark gap below the pot skirts"), ("RIGHT", "the same from the other end")],
    build=["Black ring below the knob."],
    unknown=["shape: a hexagon is likely, only its shadow can be seen"],
)

# ---- 4. keys, windows, faders ----------------------------------------------------------------------------------------------
LIT = dict(material="milky translucent plastic with a black printed top", finish="satin body, matt black print")


def key(id, name, w, d, ow, od, tw, td, top, lit, refs, bar=None, **kw):
    fl = lambda v, o: f2(o - 0.85)
    zt = float(top)
    mark = [dict(box=[tw, td, 0.03], r=0.4, at=[0, 0, zt - 0.005], colour="#0a0a0c")]
    if bar:
        mark.append(dict(box=[bar[0], bar[1], 0.03], r=bar[1] / 2 - 0.02, at=[0, 0, zt + 0.015], colour=lit, glow=1.0))
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(w, "TTOP", "foot of the glowing body; its black rim is in dims", 0.15),
            d=ph(d, "TTOP", "foot of the glowing body", 0.15),
            h=top,
            corner_r=ph(0.9, "TTOP", "", 0.2),
        ),
        dims=dict(
            opening_w=ph(ow, "TTOP", "", 0.15),
            opening_d=ph(od, "TTOP", "", 0.15),
            opening_corner_r=ph(2.0, "TTOP", "", 0.2),
            rim_above_panel=ph(0.3, "FRONT+TFRONT", "flat black rim", 0.2),
            rim_w=ph(ow - 0.85, "TTOP", "black plastic rim round the glowing body", 0.25),
            rim_d=ph(od - 0.85, "TTOP", "", 0.25),
            rim_corner_r=ph(1.7, "TTOP", "", 0.3),
            top_print_w=ph(tw, "TTOP", "black print", 0.15),
            top_print_d=ph(td, "TTOP", "black print", 0.15),
            **(
                dict(bar_w=ph(bar[0], "TTOP", "clear bar with round ends", 0.15), bar_d=ph(bar[1], "TTOP", "", 0.1))
                if bar
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            base="panel face",
            c="photo",
            src="TTOP+A372+A383",
            tol=0.25,
            solids=[
                dict(inset=[[0, -1.4], [0, 0.15], [0.15, 0.3]], w=f2(ow - 0.85), d=f2(od - 0.85), r=1.7, colour="#121417"),
                dict(
                    inset=[
                        [0, 0.2],
                        [0.02, 0.55],
                        [0.1, 1.0],
                        [0.25, zt - 0.42],
                        [0.45, zt - 0.2],
                        [f2((w - tw) / 2 - 0.1), zt - 0.05],
                        [f2((w - tw) / 2), zt],
                    ],
                    w=w,
                    d=d,
                    r=0.95,
                    colour=lit,
                    glow=1.0,
                ),
            ]
            + mark,
        ),
        look=dict(type="button", style="framed", light=lit, cap_color="#0a0a0c"),
        colour="#8d959c",
        light=dict(
            colour=lit + " (one of 16 colours, RGB)",
            where="the milky body glows round the black top" + (", and the bar" if bar else ", and the word"),
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, 'usual tact switch (guide: "tactile")', 0.3)),
        refs=refs,
        build=[
            "Black rim 0.3 mm above the panel in a dark gap of about 0.4 mm.",
            "Milky body on it: sides nearly upright, upper edge rounded about 0.8 mm, as seen from the front.",
            "Black print on the top; the clear " + ("bar" if bar else "word") + " is left open in it.",
            "Even glow of the sides, a little brighter at the foot.",
        ],
        unknown=["how far it sinks when pressed"],
        **LIT,
        **kw,
    )


KH, KB = ph(
    1.75,
    "A372+A373+A383+TOFF",
    "upper edge of the black print above the panel: 1.5 to 1.9 on 28 keys, each from four solved photos",
    0.2,
), ph(1.7, "A372+A373+A383+TOFF", "LAYER 1.55, SHIFT 1.78, from four solved photos", 0.2)
KREF = [
    ("TTOP", "opening, rim, glowing body and print"),
    ("TFRONT", "sixteen keys close up, lit"),
    ("TBACK", "keys between the pots, lit"),
    ("U_CAPS", "switched off: grey-blue body"),
    ("A372", "height, with three more solved photos"),
]
key(
    "key_rgb",
    "RGB key with a bar",
    16.1,
    9.14,
    18.5,
    11.75,
    14.5,
    7.3,
    KH,
    "#3ad6ff",
    KREF,
    bar=(9.6, 1.4),
    detail=[
        "The same piece 28 times: 12 under the pots, 16 in the grid.",
        "Switched off the body is grey-blue and the bar a dull grey.",
    ],
)
key(
    "key_layer",
    "LAYER key",
    16.3,
    16.96,
    18.8,
    19.05,
    14.55,
    14.3,
    KB,
    "#ff3b4e",
    [KREF[0], KREF[1], ("U_CAPS", "SHIFT switched off"), KREF[4]],
    detail=["The word LAYER is left clear in the black print and glows with the key."],
)
key(
    "key_shift",
    "SHIFT key",
    16.3,
    16.96,
    18.8,
    19.05,
    14.55,
    14.3,
    KB,
    "#2fe08a",
    [KREF[0], KREF[1], ("U_CAPS", "switched off: grey letters"), KREF[4]],
    detail=["Same build as the LAYER key; the word SHIFT is left clear in the black print."],
)
P.part(
    "encoder_window",
    "RGB window under an encoder",
    "light",
    dict(
        w=ph(10.55, "TTOP", "milky field; its black rim is in dims", 0.15),
        d=ph(4.6, "TTOP", "milky field", 0.15),
        h=ph(0.5, "TBACK+REAR", "field a little above the panel", 0.3),
        corner_r=ph(1.4, "TTOP", "", 0.2),
    ),
    dims=dict(
        opening_w=ph(12.6, "TTOP", "", 0.15),
        opening_d=ph(7.25, "TTOP", "", 0.15),
        opening_corner_r=ph(2.2, "TTOP", "", 0.2),
        rim_w=ph(11.9, "TTOP", "black rim", 0.2),
        rim_d=ph(6.4, "TTOP", "black rim", 0.2),
        rim_corner_r=ph(1.9, "TTOP", "", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="panel face",
        c="photo",
        src="TTOP",
        tol=0.25,
        solids=[
            dict(inset=[[0, -1.3], [0, 0.1], [0.12, 0.2]], w=11.9, d=6.4, r=1.9, colour="#121417"),
            dict(inset=[[0, 0.1], [0, 0.35], [0.15, 0.5]], w=10.55, d=4.6, r=1.4, colour="#f4f2ff", glow=1.0),
        ],
    ),
    look=dict(type="led", style="window", light="#f4f2ff", cap_color="#d9dde0"),
    material="milky translucent plastic in a black rim",
    colour="#d9dde0",
    finish="satin",
    light=dict(colour="#f4f2ff (one of 16 colours, RGB)", where="the whole field"),
    detail=["Can not be pressed: it shows the state of the encoder above it."],
    refs=[("TTOP", "four windows"), ("TBACK", "windows close up"), ("ANGLE", "windows lit yellow")],
    build=["Black rim, milky field with 1.4 mm corners."],
    unknown=["exact height"],
)
# side outline of the fader cap [along the travel, height above the desk], read on the left end photo at the plane of the first fader
SIDE = [
    (0, 41.5),
    (0.7, 41.5),
    (2, 41.6),
    (4, 42.1),
    (5, 42.4),
    (6.5, 43.3),
    (8, 44.2),
    (9.2, 44.55),
    (10.4, 44.4),
    (10.9, 44.1),
    (12.0, 40.3),
    (13.0, 36.2),
    (12.85, 35.8),
    (11.0, 34.2),
]
ZP = f2(H)
up = [[f2(y), f2(z - ZP)] for y, z in smooth(SIDE[:9], 0.5)[:-1] + SIDE[8:]]
OUT = [[-y, z] for y, z in reversed(up)] + up[1:]
VAL = [q for q in up if q[0] <= 9.2]
DISH = [[-9.45, 0.9]] + [[-y, f2(z - 0.45)] for y, z in reversed(VAL)] + [[y, f2(z - 0.45)] for y, z in VAL[1:]] + [[9.45, 0.9]]
DISH[1][0], DISH[-2][0] = -9.45, 9.45
WAIST = [
    [f2(-0.7 * (y / 13) ** 2), y] for y in (-15, -13, -11, -9, -7, -5, -3, -1, 1, 3, 5, 7, 9, 11, 13, 15)
]  # drawn in on each side in the middle
side_cut = [
    dict(xy=[[s * f2(-x), y] for x, y in WAIST] + [[s * 9, 15], [s * 9, -15]], h=24, at=[s * 5.35, 0, -6], cut=True)
    for s in (-1, 1)
]
LINE = [
    [-5.38, 0.92],
    [5.38, 0.92],
    [5.38, 8.23],
    [4.56, 8.23],
    [4.5, 7.79],
    [-4.5, 7.79],
    [-4.56, 8.23],
    [-5.38, 8.23],
]  # 0.03 proud of the cap, over the valley and down both sides
DOME = [
    [-6.12, -1],
    [-5.56, 10.0],
    [-5.45, 10.5],
    [-5.2, 10.75],
    [-4.5, 11.0],
    [-3.5, 11.2],
    [-2.2, 11.3],
    [2.2, 11.3],
    [3.5, 11.2],
    [4.5, 11.0],
    [5.2, 10.75],
    [5.45, 10.5],
    [5.56, 10.0],
    [6.12, -1],
]  # crown of the humps on the front photo
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(12.1, "TTOP+FRONT", "foot of both ends; 11.1 in the waist", 0.3),
            d=ph(26.0, "LEFT", "widest, 2.9 above the panel", 0.2),
            h=ph(11.25, "LEFT", "top of the two humps above the panel", 0.25),
            color="#1c1e22",
            finish="satin",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(
        underside_above_panel=ph(0.9, "LEFT", "lower edge of the ends", 0.3),
        valley_above_panel=ph(8.2, "LEFT", "finger dip in the middle", 0.25),
        end_w_top=ph(11.1, "FRONT+TTOP", "upper edge of both ends", 0.25),
        waist_w_top=ph(10.1, "TTOP", "middle, upper edge", 0.3),
        waist_w_foot=ph(11.1, "TTOP", "middle, at the foot of the white line", 0.25),
        line_w=ph(1.0, "LEFT+TTOP", "white line across the dip and down both sides", 0.1),
        dish_w=ph(9.0, "TTOP", "sunk oval field", 0.2),
        dish_d=ph(19.1, "TTOP", "sunk oval field", 0.3),
        dish_corner_r=ph(4.0, "TTOP", "", 0.5),
        dish_deep=est(0.45, "height of the bright edge round the field", 0.25),
        end_lean_deg=ph(15, "LEFT", "both ends lean", 2),
    ),
    profile=dict(
        kind="solids",
        what="side outline [along the travel, height above the panel] pulled across the width, sides drawn in by 0.5 to 0.7 mm each in the middle, sunk oval field, white line",
        side_outline=OUT,
        base="panel face; the cap starts 0.9 above it",
        c="photo",
        src="LEFT+TTOP+FRONT",
        tol=0.25,
        solids=[
            dict(pts=OUT, d=12.1, turn=90, within=dict(pts=DOME, d=40)),
            dict(box=[9.0, 19.1, 20], r=4.0, at=[0, 0, 0.9], cut=True),
            dict(pts=DISH, d=20, turn=90, within=dict(box=[9.0, 19.1, 20], r=4.0, at=[0, 0, 0.9])),
        ]
        + side_cut
        + [dict(pts=LINE, d=1.0, colour="#f2f2f0")],
    ),
    look=dict(type="channel_fader"),
    material="black plastic",
    colour="#1c1e22",
    finish="satin, soft highlights in the dip",
    motion=dict(kind="slide", axis="y", travel_mm=pub(60, "SPEC")),
    detail=[
        "Saddle shape: a round valley between two humps, both ends lean outward toward the panel and tuck in just above it.",
        "Seen from above the sides are drawn in: widest at the ends, about 1 mm narrower in the middle.",
        "The crown of both humps is domed: its outer corners lie about 0.7 mm lower than its middle.",
        "A sunk oval field with a soft bright edge fills the valley: its floor is also hollow across, the white line bows down in the middle; no hard step.",
        "White line 1.0 mm wide across the valley and down both long sides.",
        "A different cap from the one of the Xone:K2, which has pointed ends.",
    ],
    mount="pushed onto the steel lever",
    refs=[
        ("LEFT", "four caps from the end, outline"),
        ("RIGHT", "the same from the other end"),
        ("TTOP", "waist, oval field and line"),
        ("FRONT", "four caps from the front"),
        ("TFRONT", "four caps close up"),
        ("U_CAPS", "used unit"),
    ],
    build=[
        "Pull the side outline 12.1 mm across.",
        "Draw the sides in; they lean in by about 0.5 mm from the foot to the top (the trial shape has them upright in the waist).",
        "Sink the oval field 0.45 mm.",
        "Lay the white line over the valley and both sides.",
        "Round every edge about 0.4 mm.",
    ],
    unknown=["maker part number", "inside of the cap", "true depth of the oval field"],
)
P.part(
    "fader_lever",
    "Steel lever of the fader",
    "lever",
    dict(
        w=est(1.2, "usual sheet, across the travel", 0.4),
        d=ph(5.0, "LEFT", "bright neck below the cap", 0.4),
        h=est(5.0, "ends inside the cap", 1.5),
    ),
    profile=dict(
        kind="solids", base="panel face", c="photo", src="LEFT", tol=0.6, solids=[dict(box=[1.2, 5.0, 7.0], at=[0, 0, -3.0])]
    ),
    look=dict(type="lever"),
    material="steel",
    colour="#b9bcbc",
    finish="bright, bare",
    detail=["Only a short bright neck shows below the cap from the side.", "Moves with the cap."],
    refs=[("LEFT", "bright neck below the caps"), ("RIGHT", "the same")],
    build=["Flat strip, 1.2 mm thick."],
    unknown=["shape inside the cap", "depth below the panel"],
)

# ---- 5. sockets, screw and labels ------------------------------------------------------------------------------------------
P.part(
    "rj45",
    "X:LINK socket, RJ45",
    "socket",
    dict(
        w=ph(16.0, "REAR", "metal shield"),
        hgt=ph(12.1, "REAR", "metal shield"),
        protrude=ph(0.1, "REAR+STAGE", "shield about level with the wall", 0.5),
    ),
    dims=dict(
        opening_mouth_w=ph(12.2, "REAR"),
        mouth_h=ph(7.3, "REAR"),
        latch_w=ph(6.7, "REAR"),
        hole_w=ph(17.3, "REAR", "soft edge"),
        hole_h=ph(12.9, "REAR", "soft edge"),
        contacts=8,
    ),
    profile=dict(
        kind="solids",
        base="wall face",
        c="photo",
        src="REAR+TREAR",
        tol=0.25,
        solids=[
            dict(box=[16.0, 12.1, 9], at=[0, 0, -9], colour="#a7adaf", metal=True),
            dict(box=[12.2, 7.3, 9], at=[0, 0.32, -7], cut=True),
            dict(box=[6.7, 3.0, 9], at=[0, -4.55, -7], cut=True),
            dict(box=[12.4, 10.4, 0.3], at=[0, -0.9, -7.1], colour="#0b0b0c"),
        ]
        + [dict(box=[0.45, 2.2, 0.2], at=[f2(-3.57 + 1.02 * i), 2.7, -6.8], colour="#c9a54a", metal=True) for i in range(8)],
    ),
    look=dict(type="socket", style="rj45"),
    material="tinned steel shield, black plastic inside, gold contacts",
    colour="#a7adaf",
    finish="bright shield",
    detail=[
        "Latch side up, eight contacts at the bottom.",
        "The shield has small spring tabs: two on its lower edge, one at each side.",
        "The shield fills the wall opening with a gap of about 0.6 mm.",
    ],
    standard="rj45-receptacle",
    refs=[("REAR", "both sockets straight on"), ("TREAR", "both sockets, shop photo"), ("STAGE", "lead plugged in")],
    build=["Shared RJ45 socket with metal shield."],
    unknown=["depth"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=ph(8.85, "REAR", "steel shell", 0.12),
        hgt=ph(3.05, "REAR", "steel shell", 0.12),
        protrude=ph(-0.3, "REAR", "shell a little behind the wall", 0.5),
    ),
    dims=dict(hole_w=ph(9.9, "REAR"), hole_h=ph(3.9, "REAR"), shell_corner_r=ph(1.5, "REAR", "fully round ends", 0.1)),
    profile=dict(
        kind="solids",
        base="wall face",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(box=[8.85, 3.05, 6], r=1.5, at=[0, 0, -6.3], colour="#a7adaf", metal=True),
            dict(box=[8.3, 2.5, 6], r=1.24, at=[0, 0, -5.8], cut=True),
            dict(box=[8.3, 2.5, 0.2], r=1.24, at=[0, 0, -5.85], colour="#08080a"),
            dict(box=[6.7, 0.7, 4.6], r=0.2, at=[0, 0, -5.7], colour="#101012"),
        ],
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#a7adaf",
    finish="bright shell",
    standard="usb-c-receptacle",
    refs=[("REAR", "straight on"), ("TREAR", "shop photo"), ("TOFF", "with the lead plugged in")],
    build=["Shared USB-C socket behind an opening with round ends."],
    unknown=["how deep it sits"],
)
P.part(
    "rear_screw",
    "Sunk screw below the USB socket",
    "screw",
    dict(dia=ph(3.7, "REAR", "head", 0.2), h=est(0.6, "head sits below the wall face", 0.4)),
    dims=dict(hole_dia=ph(4.8, "REAR"), recess="six-lobe (Torx)", recess_dia=ph(2.0, "REAR", "", 0.25)),
    profile=dict(
        kind="solids",
        base="wall face",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[dict(cyl=[4.8, 0.1], at=[0, 0, -1.6], colour="#0e0e10"), dict(cyl=[3.7, 1.0], at=[0, 0, -1.55], bevel=0.3)]
        + star(2.0, -0.55, 0.8),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1f2022",
    finish="dark satin",
    refs=[("REAR", "straight on"), ("TREAR", "shop photo")],
    build=["Small head in a 4.8 mm hole."],
    unknown=["how deep it sits", "thread and length"],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=ph(29.9, "TBOTTOM", "", 0.5), hgt=ph(7.0, "TBOTTOM", "", 0.4), protrude=est(0.1, "film", 0.05)),
    look=dict(type="label"),
    material="printed film",
    colour="#e4e4e0",
    finish="satin",
    detail=["White label with a bar code and a number: use neutral lines, never a real number."],
    refs=[("TBOTTOM", "between the front feet"), ("U_BOTTOM", "used unit")],
    build=["Thin white rectangle with neutral bars."],
    unknown=[],
)
ROWS = [(8.7, 57), (11.4, 60), (14.7, 57), (17.3, 58), (20.0, 60), (23.3, 40), (332.5, 0), (351.4, 58)]
P.part(
    "underside_print",
    "Black printing of the underside",
    "label",
    dict(w=ph(62, "TBOTTOM", "longest line", 2), hgt=ph(18, "TBOTTOM", "six lines", 1), protrude=est(0.03, "ink", 0.02)),
    dims=dict(cap_height=ph(1.6, "TBOTTOM", "", 0.2)),
    profile=dict(
        kind="solids",
        base="underside",
        c="photo",
        src="TBOTTOM",
        tol=1,
        solids=[dict(box=[w, 0.5, 0.03], at=[0, y - 16, 0]) for y, w in ROWS if y < 30 and w],
    ),
    look=dict(type="label"),
    material="ink",
    colour="#1b1c1e",
    finish="matt",
    detail=[
        "Six lines of approval text behind the rear feet line, letters 1.6 mm high: neutral words are enough; here one thin bar stands for each line.",
        'Further print, same ink: "SERIAL NO:" above the label (y 332.5), a row of approval signs at y 342.5 to 349 between x 39 and 97, one line "ENGINEERED IN ENGLAND ... MADE IN CHINA" at y 351.4 from x 38.9 to 97.',
    ],
    refs=[("TBOTTOM", "all lines, readable"), ("U_BOTTOM", "used unit")],
    build=["Print neutral lines of small capitals."],
    unknown=[],
)

# ---- 6. places -------------------------------------------------------------------------------------------------------------
P.place("bottom_case", "body", CX, CY, FOOT)
P.place("top_cover", "cover", CX, CY, f2(H) - 1.5, parent="body")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        dr(x, "DIM", "89.4 apart; 22.8 and 112.2 from below", 0.3),
        dr(y, "DIM", "314.8 apart; 20.7 and 335.5 from below: the front feet stand 1.8 mm further in", 0.3),
        0,
        parent="body",
    )
for i, (x, y) in enumerate(
    ((7.7, 44.0), (127.3, 44.0), (7.8, 178.0), (127.35, 178.0), (7.8, 243.9), (127.3, 243.9), (42.15, 350.05), (93.15, 350.1))
):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        ph(x, "TTOP", "centre of the head"),
        ph(y, "TTOP", "centre of the head"),
        f2(H),
        parent="cover",
        face="top",
    )
for i, x in enumerate(COL):
    n = i + 1
    P.put("encoder_knob", f"encoder_{n}", (x, ENC_Y), "channels", f"Encoder {n}, turn and push")
    P.place("encoder_nut", f"encoder_nut_{n}", x, ENC_Y, f2(H), parent=f"encoder_{n}")
    P.put("encoder_window", f"window_{n}", (x, WIN_Y), "channels", f"RGB window of encoder {n}")
    for j in range(3):
        P.put("pot_knob", f"pot_{j + 1}_{n}", (x, POT_Y[j]), "channels", f"Pot, row {j + 1}, channel {n}")
        P.place("pot_nut", f"pot_nut_{j + 1}_{n}", x, POT_Y[j], f2(H), parent=f"pot_{j + 1}_{n}")
        P.put("key_rgb", f"key_{j + 1}_{n}", (x, KEY_Y[j]), "channels", f"Key, row {j + 1}, channel {n}")
    P.put(
        "fader_cap",
        f"fader_{n}",
        (x, ph(210.4, "TTOP+SPEC", "middle of the travel; the photos show the caps at the front stop, y 240.4", 0.3)),
        "faders",
        f"Fader {n}",
        slot=dict(x=f2(x), y0=177.5, y1=243.3, w=3.15),
        **(
            dict(
                scale=dict(
                    x0=f2(x + 11.9),
                    x1=f2(x + 18.2),
                    y0=180.98,
                    y1=239.79,
                    ticks=11,
                    major_every=5,
                    line_mm=0.55,
                    major_line_mm=1.0,
                )
            )
            if n < 4
            else {}
        ),
    )
    P.place("fader_lever", f"fader_lever_{n}", x, ph(210.4, "TTOP+SPEC", "below its cap", 0.3), f2(H), parent=f"fader_{n}")
    for y, m in ((175.0, "rear"), (245.7, "front")):
        P.place("fader_screw", f"fader_screw_{n}_{m}", x, ph(y, "TTOP", "centre of the head"), f2(H), parent="cover", face="top")
    for j in range(4):
        P.put("key_rgb", f"grid_{j + 1}_{n}", (x, GRID_Y[j]), "grid", f"Grid key, row {j + 1}, column {n}")
for i, x, name in (
    (5, 52.51, "Lower left encoder: scroll, push"),
    (6, 82.56, "Lower right encoder: select, push; power on setup"),
):
    q = (ph(x, "TTOP", "centre of the printed marks", 0.1), ph(335.03, "TTOP", "centre of the printed marks", 0.1))
    P.put("encoder_knob", f"encoder_{i}", q, "lower", name)
    P.place("encoder_nut", f"encoder_nut_{i}", *q, f2(H), parent=f"encoder_{i}")
P.put("key_layer", "layer", (COL[0], BIG_Y), "lower", "Layer", label="LAYER", cap_text="LAYER")
P.put(
    "key_shift", "shift", (COL[3], BIG_Y), "lower", "Shift; leaves setup", label="SHIFT", sublabel="EXIT SETUP", cap_text="SHIFT"
)
for part, id, x, z, name, lab in (
    ("rj45", "rear.xlink_in", 77.1, 16.75, "X:LINK in", "IN"),
    ("rj45", "rear.xlink_out", 57.15, 16.75, "X:LINK out", "OUT"),
    ("usb_c", "rear.usb", 32.8, 17.2, "USB-C", None),
):
    P.put(
        part,
        id,
        (ph(x, "REAR", "middle of the shell"), ph(z, "REAR", "middle of the shell, above the desk", 0.2)),
        "rear",
        name,
        face="rear",
        face_y=0.3,
        **({"label": lab} if lab else {}),
    )
P.place("rear_screw", "rear_screw", ph(32.83, "REAR"), 0.3, ph(11.75, "REAR", "", 0.2), face="rear", parent="body")
P.place(
    "serial_label",
    "serial_label",
    ph(65.85, "TBOTTOM", "middle", 0.5),
    ph(336.9, "TBOTTOM", "middle", 0.5),
    F,
    face="bottom",
    parent="body",
)
P.place(
    "underside_print",
    "underside_print",
    ph(69, "TBOTTOM", "middle of the lines", 1),
    ph(16, "TBOTTOM", "middle of the six lines", 0.5),
    F,
    face="bottom",
    parent="body",
)

# ---- 7. printing -----------------------------------------------------------------------------------------------------------
WHITE = "#f2f2f2"
FONT = dict(color=WHITE, font="humanist sans, bold, capitals")
box = lambda pts, w: [
    f2(min(p[0] for p in pts) - w / 2),
    f2(min(p[1] for p in pts) - w / 2),
    f2(max(p[0] for p in pts) + w / 2),
    f2(max(p[1] for p in pts) + w / 2),
]


def path(pts, w, note):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        box(pts, w),
        "TTOP",
        points=pts,
        line_mm=w,
        color=WHITE,
        ends="round",
        note=note,
    )


for m, k, X in ((1, "left", 7.65), (-1, "right", 127.35)):
    q = lambda d: f2(X + m * d)
    path(
        [[q(1.7), 20.25], [q(1.0), 20.95], [q(0.45), 21.95], [q(0.1), 23.0], [q(0), 24.2], [q(0), 39.3]],
        0.63,
        f"{k} bracket of the upper field, part behind the screw",
    )
    path(
        [[q(0), 48.9], [q(0), 160.8], [q(0.08), 162.0], [q(0.25), 163.0], [q(0.6), 164.0], [q(1.15), 165.0], [q(1.75), 165.7]],
        0.63,
        f"{k} bracket of the upper field, long part with its bend",
    )
    path(
        [[q(1.75), 255.05], [q(0.95), 256.0], [q(0.45), 257.0], [q(0.12), 258.0], [q(0), 259.2], [q(0), 319.8]],
        0.63,
        f"{k} bracket of the lower field",
    )
for x in (37.46, 67.5, 97.55):
    path([[x, 24.45], [x, 162.27]], 0.46, "line between two channels")
    path([[x, 258.5], [x, 319.9]], 0.46, "line between two columns of the grid")


def block(x, y, a):
    at = lambda q, r: [f2(x + r * math.sin(rad(q))), f2(y - r * math.cos(rad(q)))]
    return [at(a + q, 9.28) for q in (-10.6, -5.3, 0, 5.3, 10.6)] + [at(a + q, 7.6) for q in (10.6, 0, -10.6)]


for i, x in enumerate(COL):
    x = f2(x)
    P.print(
        "printed_ticks",
        [f2(x - 9.4), f2(ENC_Y - 9.4), f2(x + 9.4), f2(ENC_Y + 9.4)],
        "TTOP",
        centre=[x, f2(ENC_Y)],
        r0=7.6,
        r1=9.4,
        marks=[[a, 0.65] for a in range(0, 360, 30) if a != 180],
        color=WHITE,
        ends="round",
        note=f"11 marks round encoder {i + 1}, none at the window",
    )
    for y in POT_Y:
        y = f2(y)
        P.print(
            "printed_icon",
            [f2(x - 9.28), f2(y - 9.28), f2(x + 9.28), f2(y + 6.6)],
            "TTOP+TBACK",
            icon="scale of a pot: ten blocks with square ends",
            centre=[x, y],
            outlines=[block(x, y, a) for a in range(-135, 136, 30)],
            color=WHITE,
            note="ten white blocks, 21.2 degrees each, from radius 7.6 (est, hidden by the skirt) to 9.28, open toward the player",
        )
for x in (52.51, 82.56):
    P.print(
        "printed_ticks",
        [x - 9.4, 325.63, x + 9.4, 344.43],
        "TTOP",
        centre=[x, 335.03],
        r0=7.6,
        r1=9.4,
        marks=[[a, 0.65] for a in range(0, 360, 30)],
        color=WHITE,
        ends="round",
        note="12 marks round a lower encoder",
    )
for k, x in enumerate((37.47, 67.51, 97.54)):
    ys = [f2(180.98 + 5.881 * j) for j in range(11)]
    thin, thick = [[f2(x - 2.67), y, f2(x + 2.67), y] for j, y in enumerate(ys) if j % 5], [
        [f2(x - 2.65), y, f2(x + 2.65), y] for j, y in enumerate(ys) if j % 5 == 0
    ]
    P.print(
        "printed_lines",
        [f2(x - 2.95), ys[1] - 0.3, f2(x + 2.95), ys[9] + 0.3],
        "TTOP",
        points=thin,
        line_mm=0.55,
        color=WHITE,
        ends="round",
        note=f"scale between fader {k + 1} and {k + 2}: eight thin lines, 5.8 long",
    )
    P.print(
        "printed_lines",
        [f2(x - 3.15), ys[0] - 0.5, f2(x + 3.15), ys[10] + 0.5],
        "TTOP",
        points=thick,
        line_mm=1.0,
        color=WHITE,
        ends="round",
        note=f"scale between fader {k + 1} and {k + 2}: first, middle and last line, 6.3 long",
    )


def words(text, cx, cy, w, h, src="TTOP", face="top", **kw):
    P.print(
        "printed_text",
        [f2(cx - w / 2), f2(cy - h / 2), f2(cx + w / 2), f2(cy + h / 2)],
        src,
        face=face,
        text=text,
        size_mm=h,
        text_size=round(h / 0.716, 2),
        **dict(FONT, **kw),
    )


words("POWER ON SETUP", 82.8, 323.9, 19.6, 1.8)
words("SCROLL", 70.7, 344.0, 8.5, 1.8)
words("SEL", 94.8, 343.6, 3.8, 1.7)
words("EXIT SETUP", 112.6, 346.6, 12.6, 1.8)
arc = [[f2(70.7 + 1.75 * t), f2(341.62 - 0.55 * (1 - t * t))] for t in (-1, -0.6, -0.2, 0.2, 0.6, 1)]
P.print("printed_path", box(arc, 0.4), "TTOP", points=arc, line_mm=0.4, color=WHITE, note="arc of the double arrow above SCROLL")
P.print(
    "printed_icon",
    [68.55, 341.1, 72.85, 342.35],
    "TTOP",
    icon="two arrow heads of the turn sign",
    outlines=[[[68.55, 342.3], [68.9, 341.1], [69.75, 342.15]], [[72.85, 342.3], [72.5, 341.1], [71.65, 342.15]]],
    color=WHITE,
)
P.print(
    "printed_icon",
    [94.2, 340.1, 95.4, 341.3],
    "TTOP",
    icon="arrow head down: push",
    outline=[[94.2, 340.15], [95.4, 340.15], [94.8, 341.25]],
    color=WHITE,
)
P.print(
    "printed_line",
    [93.8, 341.45, 95.8, 341.8],
    "TTOP",
    points=[[93.97, 341.62], [95.63, 341.62]],
    line_mm=0.35,
    color=WHITE,
    note="line below the arrow head",
)
words(
    "LAYER",
    f2(COL[0]),
    f2(BIG_Y),
    11.8,
    2.6,
    level=1.76,
    on="layer",
    color="#ff3b4e",
    note="clear letters in the black print of the key; they glow with it",
)
words(
    "SHIFT",
    f2(COL[3]),
    f2(BIG_Y),
    11.0,
    2.6,
    level=1.76,
    on="shift",
    color="#2fe08a",
    note="clear letters in the black print of the key; they glow with it",
)
P.brand([14.4, 9.2, 56.5, 15.1], "TTOP", "maker name")
P.brand([76.7, 9.2, 121.5, 15.1], "TTOP", "product mark and model name")
INK = dict(color="#1c1d20", font="humanist sans, capitals")
r = lambda *q: [f2(v) for v in q]
words("IN", 77.5, 25.5, 2.2, 1.6, "REAR", "rear", **INK)
words("OUT", 57.75, 25.5, 4.5, 1.6, "REAR", "rear", **INK)
for pts, n in (
    ([[86.26, 26.4], [86.26, 27.1], [85.97, 27.8], [85.26, 28.1], [74.3, 28.1]], "bracket above X:LINK in"),
    ([[61.1, 28.1], [50.2, 28.1], [49.5, 27.8], [49.2, 27.1], [49.2, 26.1]], "bracket above X:LINK out"),
):
    P.print("printed_path", box(pts, 0.42), "REAR", face="rear", points=pts, line_mm=0.42, color="#1c1d20", note=n)
P.brand([61.9, 27.05, 73.3, 29.1], "REAR", "X:LINK mark between the two brackets", face="rear")
dot = lambda x, z, q, n=14: [
    [f2(x + q * math.cos(2 * math.pi * k / n)), f2(z + q * math.sin(2 * math.pi * k / n))] for k in range(n)
]


def bar(a, b, w):
    dx, dz = b[0] - a[0], b[1] - a[1]
    k = w / 2 / math.hypot(dx, dz)
    return [
        r(a[0] - dz * k, a[1] + dx * k),
        r(b[0] - dz * k, b[1] + dx * k),
        r(b[0] + dz * k, b[1] - dx * k),
        r(a[0] + dz * k, a[1] - dx * k),
    ]


def strokes(pts, w):
    return [bar(a, b, w) for a, b in zip(pts, pts[1:])]


P.print(
    "printed_icon",
    [33.7, 20.17, 39.2, 22.65],
    "REAR",
    face="rear",
    icon="USB sign (trident)",
    color="#1c1d20",
    outlines=[
        dot(38.67, 21.38, 0.53),
        dot(35.72, 22.35, 0.3),
        [[35.33, 20.83], [34.67, 20.83], [34.67, 20.17], [35.33, 20.17]],
        [[34.17, 21.73], [33.67, 21.45], [34.17, 21.17]],
    ]
    + strokes([[38.6, 21.43], [34.1, 21.45]], 0.17)
    + strokes([[37.67, 21.43], [36.83, 22.33], [35.8, 22.35]], 0.17)
    + strokes([[36.78, 21.42], [35.94, 20.5], [35.2, 20.5]], 0.17),
)
P.print(
    "printed_icon",
    [27.8, 20.1, 32.45, 23.45],
    "REAR",
    face="rear",
    icon="laptop",
    color="#1c1d20",
    outlines=strokes(
        [
            [31.83, 21.37],
            [31.83, 23.33],
            [28.53, 23.33],
            [28.53, 21.37],
            [31.83, 21.37],
            [32.3, 20.2],
            [28.0, 20.22],
            [28.53, 21.37],
        ],
        0.22,
    )
    + [[[30.94, 20.2], [30.7, 20.65], [29.65, 20.65], [29.39, 20.2]]],
)
P.brand([55.2, 7.0, 78.2, 29.0], "FRONT", "product mark sunk into the front wall", face="front")

# ---- 8. proof and words ----------------------------------------------------------------------------------------------------
for k, f in (
    ("A372", "372"),
    ("A373", "373"),
    ("A383", "383"),
    ("TOFF", "397"),
    ("REAR", "rear"),
    ("FRONT", "front"),
    ("LEFT", "left"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TTOP", "work/flat.json")
P.gaps = [
    "Inside: no open picture of the opened unit, its boards or its switches was found (20 shops, magazines, second-hand sites and archives searched); wall thickness and screw lengths stay unknown.",
    "Depth of the sunk field of the underside and of the sunk mark on the front wall: estimated, no picture shows them from the side.",
    "Spare parts: no shop page of a single knob, key or fader cap was found.",
    "Panel thickness: only its upper 0.3 mm is seen.",
    "How deep the sockets of the rear wall reach in.",
]
P.brief = dict(
    summary="Slim controller of a hand's width: steel top in matt black with 18 satin knobs, 30 keys with glowing sides and 4 faders, let into a silver-grey cast metal case whose ends have long finger recesses.",
    start_from="Knobs, encoder nut and RJ45 socket are the same pieces as on the Xone:K2 (packet allen-heath-xone-k2); the layout is nearly the same too. New on the K3: cast case, keys, windows, fader caps, USB-C and all printing. The K3 has no phono, headphone or USB-B socket and no metal inlays.",
    new_shapes=[
        "Cast case with three leaning walls, upright rear wall and a finger recess along each end.",
        "Key with glowing sides that round into the top, black top and a clear bar or word.",
        "Saddle-shaped fader cap with drawn-in sides, sunk oval field and leaning ends.",
    ],
)
P.play = [
    "ENCODERS: turn without end stops and push; the window below shows the state.",
    "POTS: turn 270 degrees; the blocks round the knob are the scale.",
    "KEYS: every key and window can glow in 16 colours; the bar or word glows with the sides.",
    "FADERS: slide 60 mm; 0 at the player's end.",
    "LAYER: steps through the layers when latching layers are on.",
    "LOWER RIGHT ENCODER held while USB is plugged in: power on setup; SHIFT (EXIT SETUP) leaves it.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
