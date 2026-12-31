"""Allen & Heath Xone:K1 packet. Run in the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/allen-heath-xone-k1/ (work/layout_k1.json and work/layout_k2.json are the named outlines of the two guides).
"""

import os, sys, json, math

KIT = os.environ.get(
    "MEASURE_KIT",
    (
        "/home/user/kit-allen-heath-xone-k1"
        if os.path.exists("/home/user/kit-allen-heath-xone-k1/kit.py")
        else "/home/user/measure-kit"
    ),
)
sys.path.insert(0, KIT)
from kit import *

ID = "allen-heath-xone-k1"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
G, SERA = "manual/XoneK1_UG_AP9694_2.pdf", "sera_allen-_-heath-xone-k1-"
K2G, K2P = (
    "https://www.allen-heath.com/content/uploads/2023/06/XoneK2_UG_AP8509_3.pdf",
    "https://www.allen-heath.com/content/uploads/2023/06/Xone_K2_",
)
P.source("G13", G, page=13, title="K1 user guide p.13 and 14: top view drawing, upper and lower part", tag="drw", tol=0.15)
P.source("G14", G, page=14, title="K1 user guide p.14: top view drawing, lower part", tag="drw", tol=0.15)
P.source("G9", G, page=9, title="K1 user guide p.9: rear view drawing", tag="drw", tol=0.2)
P.source("G8", G, page=8, title="K1 user guide p.8: what the controls do")
P.source("G12", G, page=12, title="K1 user guide p.12: lower keys, setup mode")
P.source("G16", G, page=16, title="K1 user guide p.16: dimensions and weight")
P.source("G5", G, page=5, title="K1 user guide p.5: straight-on photo and list of features")
P.source("COVER", "k1guide_p01_three-quarter.jpg", title="K1 user guide p.1: three-quarter photo, 1990 px")
P.source("STRAIGHT", "k1guide_p05_straight-on.jpg", title="K1 user guide p.5: straight-on photo, 1967 px high")
P.source("SERA_TOP", SERA + "top-down-flat-xl.jpg", title="Serato hardware page, straight-on top view")
P.source("SERA_ANGLE", SERA + "top-down-angle-xl.jpg", title="Serato hardware page, three-quarter view")
P.source("SERA_REAR", SERA + "reverse-xl.jpg", title="Serato hardware page, rear view, 12.3 px per mm", tag="photo", tol=0.15)
P.source("SERA_FRONT", SERA + "hero-shot-xl.jpg", title="Serato hardware page, view from the front and above")
P.source(
    "K2G11",
    url=K2G,
    page=11,
    title="K2 user guide p.11: top view drawing (sister unit; its LED windows and pot rows 2 and 3 lie on the K1 photos within 0.06 mm)",
    kind="manual",
    tag="drw",
    tol=0.15,
)
P.source(
    "K2SIDE",
    url=K2P + "Side_Profile_2800-scaled.jpg",
    title="K2 maker photo, right end (sister unit with the same knobs, fader caps, side recess and feet)",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "K2QUARTER",
    url=K2P + "3Quarter_2800-scaled.jpg",
    title="K2 maker photo, three-quarter view (sister unit with the same knobs, fader caps and screws)",
    kind="photo",
    tag="photo",
    tol=0.3,
)
T, T2 = P.drawing("work/layout_k1.json", "G13"), P.drawing("work/layout_k2.json", "K2G11")
off = json.load(open(f"{RAW}/work/word_offsets.json"))  # printed words: photo place minus drawn place
ph = lambda v, src, how, tol=0.2: photo(v, src, how, tol)
BOTH = "STRAIGHT+SERA_TOP"

# ---- 1. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(135, "G16"), T["case"].h
RIM_UP = ph(
    0.5, "SERA_REAR", "steel panel stands proud of the plastic rim: 0.58 along the rear edge, about level at the front", 0.4
)
H, FOOT = ph(
    38.4, "SERA_REAR", "desk to the face of the steel panel on the solved rear photo; the guide draws one top line at 38.02", 0.3
), drw(5.0, "G9", "desk to the underside of the case", 0.2)
HF = float(H)
RIM = HF - float(RIM_UP)
HC = RIM - 5.0
z = lambda h: HF + h  # h = height above the panel face
CX, CY = float(W) / 2, float(D) / 2
WHITE, DOTS, PANEL, CASE = "#e4e6ea", "#2a2529", "#171416", "#3a393e"
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:K1",
    maker="Allen & Heath Ltd",
    category="controller",
    decks=None,
    mixer_channels=4,
    year_released=pub(2014, "G16", "guide AP9694 issue 2"),
    status="discontinued",
    colours=["black"],
    naming='Show as "in the style of a compact 4-channel MIDI controller"; never as the maker\'s product.',
)
FEET = [[20, 20.4], [115, 20.4], [20, 337.7], [115, 337.7]]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(20.02, "G13", "case outline", 0.1),
    published=dict(
        width_mm=W,
        depth_mm=pub(358, "G16"),
        height_mm=pub(54, "G16", "desk to the top of the pot knobs"),
        weight_kg=pub(1.0, "G16"),
    ),
    measured=dict(
        case_rim_above_desk_mm=ph(RIM, "SERA_REAR", "panel face minus 0.5; the guide draws 38.02", 0.3),
        underside_above_desk_mm=FOOT,
        wall_lean_mm=drw(1.12, "G9", "both ends lean in 1.12 mm over 32 mm, 2 degrees", 0.1),
        encoder_knobs_top_above_desk_mm=ph(z(16.4), "SERA_REAR", "the six encoder knobs stand 0.9 higher than the pots", 0.3),
    ),
    feet=dict(count=4, dia_mm=19.7, centres_mm=FEET),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=PANEL,
        legend_color=WHITE,
        legend_dim_color=WHITE,
        top_roughness=0.62,
        top_metalness=0.0,
        side_insets="black brushed inlay in both ends",
    ),
)
P.materials = [
    dict(
        part="case",
        material='plastic (guide: "light plastic base")',
        finish="fine satin texture on the walls, smoother on the rim",
        color=CASE,
        src="SERA_REAR",
    ),
    dict(
        part="top panel",
        material='steel (guide: "steel front panel")',
        finish="powder coat with a fine grain, white print, a dot pattern in glossier black",
        color=PANEL,
        src="COVER",
    ),
    dict(
        part="side inlays",
        material="brushed sheet, black",
        finish="hairlines run along the unit",
        color="#1a1718",
        src="SERA_ANGLE",
    ),
]
P.specs = dict(
    power="USB bus",
    interface="MIDI over USB, class compliant; default MIDI channel 15",
    x_link="RJ45 in and out: power and data for a second unit",
    controls="52: 6 push encoders, 12 pots, 12 pot keys, 4 faders, 16 matrix keys, 2 setup keys",
    lights="every key and the four windows under the encoders light in three colours",
    weight_kg=1.0,
    packed_with="USB A-B lead and RJ45 patch lead",
)
P.io = [
    dict(panel="rear", what="X:LINK in, RJ45", count=1),
    dict(panel="rear", what="X:LINK out, RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
]
DOME = 14.18 + 1.3
P.check("depth of the drawing at the published width", T["case"].h, 358, "G16", 0.5)
P.check("overall height: panel face plus the top of a pot knob", HF + DOME, 54, "G16", 1)
P.check(
    "pitch of the four columns, K1 guide against K2 guide (three columns)",
    T["pot_14"].x - T["pot_11"].x,
    T2["pot_24"].x - T2["pot_21"].x,
    "K2G11",
    0.2,
)
P.check("travel of the fader scale against a 60 mm fader", T["tick_1_12"].y - T["tick_1_0"].y, 60, "G13", 0.5)
P.check("width of the USB socket's metal front against the type B part", 12.0, 12.04, "SERA_REAR", 2)

# ---- 2. case, panel, inlays, feet, screws ------------------------------------------------------------------------------------
# side recess: outline of the inlay (y from the rear, h below the panel face) and of the lip round it, read on the K2 end photo, proved on the K1 photos
IN = [
    (24.9, -33.4),
    (24.9, -21.9),
    (25.3, -19.6),
    (26.3, -17.9),
    (28.0, -16.1),
    (30.0, -14.7),
    (32.2, -13.9),
    (34.5, -13.65),
    (91.5, -13.7),
    (93.8, -13.95),
    (96.0, -14.6),
    (98.2, -15.7),
    (109.0, -22.0),
    (111.2, -23.0),
    (113.4, -23.5),
    (115.5, -23.62),
    (311.0, -23.5),
    (313.5, -23.65),
    (315.5, -24.05),
    (317.5, -24.85),
    (332.9, -33.4),
]
LIP = [
    (24.2, -33.4),
    (24.2, -21.5),
    (24.7, -19.0),
    (26.0, -16.4),
    (28.0, -14.2),
    (30.5, -12.6),
    (33.0, -12.0),
    (35.5, -11.85),
    (92.5, -12.0),
    (95.3, -12.3),
    (97.7, -13.05),
    (99.8, -14.3),
    (109.3, -19.8),
    (111.4, -21.1),
    (113.6, -21.75),
    (116.0, -22.0),
    (312.5, -21.8),
    (315.0, -22.1),
    (317.2, -22.7),
    (319.0, -23.6),
    (336.1, -33.4),
]


def ring(t, low=0.0):  # t 0 = inlay outline, 1 = lip
    return [
        [round(a[0] + t * (b[0] - a[0]) - CY, 2), round(a[1] + t * (b[1] - a[1]) + HF - 5.0 - (low if a[1] == -33.4 else 0), 2)]
        for a, b in zip(IN, LIP)
    ]


recess = []
for t, x in ((0, 3.5), (0.35, 2.7), (0.7, 2.1), (1.0, 1.5), (1.4, 1.1), (1.9, 0.8)):
    for s in (-1, 1):
        recess.append(dict(pts=ring(t, 3.0), d=round(x + 3, 2), turn=90, at=[s * (CX - (x - 3) / 2), 0, 0], cut=True))
sock = lambda x, h0, h1, w: dict(
    box=[w, 16.0, round(h0 - h1, 2)], r=0.3, at=[x - CX, -CY + 4.0, round(HF + h1 - 5.0, 2)], cut=True
)
P.part(
    "case",
    "Plastic case",
    "chassis",
    dict(w=W, d=D, h=HC),
    dims=dict(
        pocket_w=T["rim"].w,
        pocket_d=T["rim"].h,
        pocket_depth=est(1.0, "plate 1.5 mm thick, 0.5 of it above the rim", 0.5),
        rim_edge_r=ph(0.7, "SERA_FRONT", "bright band between the wall and the dark rim", 0.3),
        bottom_edge_r=drw(1.0, "G9", "round between wall and underside", 0.3),
        corner_r_top=drw(20.02, "G13", "case outline", 0.1),
        wall_lean_per_side=drw(1.12, "G9", "end walls", 0.1),
        recess_y0=ph(24.2, "SERA_ANGLE+K2SIDE", "rear end of the side recess, both ends the same", 0.7),
        recess_y1=ph(336.1, "SERA_ANGLE+K2SIDE", "front end at the underside", 0.7),
        recess_top_rear=ph(11.9, "SERA_ANGLE+K2SIDE", "lip below the panel face, y 36 to 92", 0.5),
        recess_top_front=ph(21.9, "SERA_ANGLE+K2SIDE", "lip below the panel face, y 116 to 312", 0.5),
        recess_floor_from_edge=ph(
            3.2, "COVER+SERA_ANGLE", "the inlay face lies 3.2 inside the widest edge, 2.5 behind the wall", 0.5
        ),
        recess_lip_soft_r=est(2.0, "the wall rolls into the recess over about 2 mm on both three-quarter photos", 0.7),
        front_sign_sunk=est(0.7, "depth of the shadow in the moulded sign on the front wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 5.0 mm above the desk",
        c="drw",
        src="G9",
        tol=0.2,
        solids=[
            dict(
                inset=[[2.1, 0], [1.42, 0.3], [1.12, 1.0], [0.03, HC - 0.7], [0.2, HC - 0.2], [0.7, HC]],
                w=135.0,
                d=358.32,
                r=20.02,
            ),
            dict(box=[131.0, 354.33, 5], r=18.0, at=[0, 0, HC - 1.0], cut=True),
        ]
        + recess
        + [sock(70.6, -9.6, -22.7, 17.0), sock(50.6, -9.6, -22.7, 17.0), sock(29.1, -10.8, -22.06, 12.75)],
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour=CASE + " dark warm grey",
    finish="fine satin texture on the walls, the narrow rim is smoother and looks blacker",
    detail=[
        "One tub with leaning walls: 135.0 x 358.3 at the rim, 132.8 x 356.1 at the bottom, plan corners 20 mm round.",
        "A flat rim 2 mm wide runs round the steel panel; between them is a dark gap of 0.5 mm. Its outer edge is round (0.7) and catches the light along the front.",
        "Both ends have a long recess with a black brushed inlay. It is open at the underside, tall at the rear (y 24 to 97) and low toward the front (y 113 to 336); a slope joins both heights. The wall rolls softly into it.",
        "Front wall: only a sunk moulded sign (maker's mark: leave the zone blank). The K2 has a headphone jack in its middle, the K1 has none.",
        "Rear wall: three square openings for X:LINK in, X:LINK out and USB, moulded words in the colour of the case, no screws. The four audio sockets of the K2 are missing.",
    ],
    refs=[
        ("SERA_REAR", "rear wall, both bottom corners, feet"),
        ("G9", "rear outline with the lean of the ends"),
        ("SERA_FRONT", "front wall, rim and gap"),
        ("COVER", "left end with its recess"),
        ("SERA_ANGLE", "left end with its recess, front wall"),
        ("K2SIDE", "right end seen straight on: outline of the recess (sister unit)"),
    ],
    build=[
        "Build the leaning tub from the solids.",
        "Cut the pocket for the steel panel.",
        "Cut the two side recesses: six layers make the soft lip; replace them by one smooth loft in the final model.",
        "Cut the three rear openings.",
    ],
    unknown=[
        "underside: no picture was found (screws, label, vents)",
        "wall thickness and inner ribs",
        "depth of the moulded words and of the sign",
    ],
)
P.part(
    "top_panel",
    "Steel top panel (cover)",
    "plate",
    dict(
        w=T["panel"].w,
        d=T["panel"].h,
        h=est(1.5, "usual steel sheet for a front panel; its edge shows 0.6 mm above the rim", 0.5),
    ),
    dims=dict(
        corner_r=drw(17.5, "G13", "panel outline", 0.1),
        gap_to_case=drw(0.49, "G13", "panel outline to pocket outline", 0.1),
        edge_break=est(0.2, "no bevel is seen", 0.15),
    ),
    look=dict(type="plate"),
    material="steel",
    colour=PANEL,
    finish="black powder coat with a fine grain, matt; white print; dot pattern in a glossier black",
    detail=[
        "The dot pattern is printed under the white lines: it looks lighter than the panel where the light is mirrored (upper half) and darker elsewhere (lower half). Model it as a second black with less roughness, not as grey paint.",
        "Two fields: rows 21.3 to 165.9 and 256.1 to 345.0; nothing round the faders and the two lower encoders.",
    ],
    refs=[
        ("G13", "outline and every opening"),
        ("STRAIGHT", "straight-on photo"),
        ("SERA_TOP", "straight-on photo"),
        ("SERA_REAR", "edge of the plate above the rim"),
    ],
    build=[
        "Flat plate, 17.5 mm corners.",
        "Cut one opening for every key, LED window and fader slot from assembly.json.",
        "Print: white words and lines, then the dot pattern as a roughness mask.",
    ],
    unknown=["true thickness", "bends or studs at the back"],
)
IC, IZ = 178.9, 15.0  # middle of the inlay piece: y, height above the desk
inlay = [[round(a - IC, 2), round(-(HF + h - IZ), 2)] for a, h in IN]
P.part(
    "side_inlay",
    "Side inlay, brushed black strip",
    "label",
    dict(
        w=ph(308.0, "K2SIDE+SERA_ANGLE", "y 24.9 to 332.9", 0.8),
        hgt=ph(19.75, "K2SIDE+SERA_ANGLE", "from the underside of the case to its top edge near the rear", 0.5),
        protrude=est(1.0, "thin sheet, its edge is not seen", 0.6),
    ),
    dims=dict(
        low_part_h=ph(9.8, "K2SIDE+SERA_ANGLE", "height of the front part", 0.4),
        rear_corner_r=ph(8.0, "K2SIDE", "top corner at the rear end", 0.6),
        slope_deg=ph(30.2, "K2SIDE", "both slopes", 1),
        step_y0=ph(94.0, "K2SIDE", "start of the slope between tall and low part", 0.8),
        step_y1=ph(113.0, "K2SIDE", "end of that slope", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="back of the sheet; x toward the player, y down the wall",
        c="photo",
        src="K2SIDE",
        tol=0.4,
        solids=[dict(xy=inlay, h=1.0)],
    ),
    look=dict(type="label", style="brushed"),
    material="brushed sheet (aluminium, est)",
    colour="#1a1718 black",
    finish="brushed, the hairlines run along the unit; white print",
    printed="maker's mark near the rear end: leave blank",
    detail=[
        "Black with white print on the K1; the K2 has the same strip in silver with black print.",
        "The right strip is the mirror image, but its lettering reads from the front to the rear in the same way as on the left: on the left end the mark stands at y 30.7 to 93.7, on the right end at y 36.7 to 99.8.",
    ],
    refs=[
        ("COVER", "left end"),
        ("SERA_ANGLE", "left end, black strip with hairlines"),
        ("K2SIDE", "the same outline straight on, right end (sister unit, silver)"),
    ],
    build=[
        "Cut the outline from thin sheet.",
        "Set it on the floor of the recess, flush with the underside of the case.",
        "Leave the mark blank.",
    ],
    unknown=["thickness and fixing", "the right end of a K1: no picture was found"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=drw(19.71, "G9", "foot seen from behind", 0.1), h=FOOT),
    dims=dict(edge_r=drw(1.0, "G9", "lower edge", 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[8.86, 0], [9.35, 0.15], [9.7, 0.5], [9.86, 0.96], [9.86, 5.0]],
        base="desk",
        c="drw",
        src="G9",
        tol=0.15,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[
        ("G9", "both rear feet: 19.7 wide, 5 high"),
        ("SERA_REAR", "right rear foot from behind"),
        ("K2SIDE", "front and rear foot from the end (sister unit)"),
    ],
    build=["Turn the outline."],
    unknown=["how it is fixed; screw or recess in its sole"],
)
TORX = [dict(r=1.27, count=6)]


def screw(id, name, dia, sink, lobe, h, std, refs, src):
    k = 24
    star = [
        [
            round((lobe / 2) * (0.86 + 0.14 * math.cos(6 * 2 * math.pi * i / 48)) * math.sin(2 * math.pi * i / 48), 3),
            round(-(lobe / 2) * (0.86 + 0.14 * math.cos(6 * 2 * math.pi * i / 48)) * math.cos(2 * math.pi * i / 48), 3),
        ]
        for i in range(48)
    ]
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=est(h, "the head lies in its sink", 0.15)),
        dims=dict(
            opening_dia=sink,
            socket_dia=ph(lobe, "K2QUARTER+SERA_TOP", "dark six-lobe hole", 0.3),
            head_below_panel=est(0.2, "dark ring round the head", 0.15),
        ),
        profile=dict(
            kind="solids",
            base="0.2 mm under the panel face is the top of the head",
            c="drw",
            src=src,
            tol=0.15,
            solids=[
                dict(
                    rz=[
                        [float(dia) / 2 - 1.2, -1.4],
                        [float(dia) / 2, -0.2],
                        [float(dia) / 2, h - 0.05],
                        [float(dia) / 2 - 0.1, h],
                    ]
                ),
                dict(xy=star, h=2.0, at=[0, 0, h - 0.8], cut=True),
            ],
        ),
        look=dict(type="screw", style="torx countersunk black"),
        material="steel",
        colour="#0b0b0c",
        finish="black oxide, slightly shiny",
        standard=std,
        refs=refs,
        build=["Flat countersunk head in a sink cut into the steel panel.", "Six-lobe socket."],
        unknown=["length and thread below the panel"],
    )


screw(
    "panel_screw",
    "Panel screw, countersunk, six-lobe socket (M3 class)",
    drw(5.3, "G13", "inner circle", 0.1),
    drw(5.79, "G13", "outer circle: edge of the sink", 0.1),
    2.6,
    0.05,
    "screw_countersunk_torx_iso14581",
    [
        ("G13", "eight pairs of circles"),
        ("STRAIGHT", "three screws down each side"),
        ("SERA_FRONT", "the two front screws"),
        ("K2QUARTER", "six-lobe sockets, sharp (sister unit)"),
    ],
    "G13",
)
screw(
    "fader_screw",
    "Fader screw, countersunk, six-lobe socket (M2 class)",
    drw(3.5, "G13", "inner circle", 0.1),
    drw(4.5, "G13", "outer circle: edge of the sink", 0.1),
    1.7,
    0.05,
    "screw_countersunk_torx_iso14581",
    [
        ("G13", "a screw at both ends of every fader"),
        ("SERA_FRONT", "screws at the ends of the slots"),
        ("K2QUARTER", "six-lobe sockets, sharp (sister unit)"),
    ],
    "G13",
)

# ---- 3. knobs ----------------------------------------------------------------------------------------------------------------
POT = [
    [6.4, 1.3],
    [7.96, 1.3],
    [7.96, 3.4],
    [7.9, 3.75],
    [7.7, 4.1],
    [7.3, 4.55],
    [6.6, 5.15],
    [6.2, 5.45],
    [6.15, 5.9],
    [5.95, 9.0],
    [5.78, 12.1],
    [5.68, 13.4],
    [5.62, 13.8],
    [5.4, 14.38],
    [5.13, 14.72],
    [4.74, 15.02],
    [4.0, 15.21],
    [3.0, 15.38],
    [2.0, 15.44],
    [0, 15.48],
]
ENC = [
    [4.48, 1.75],
    [4.48, 2.5],
    [7.96, 2.5],
    [7.96, 3.4],
    [7.94, 4.3],
    [7.85, 4.72],
    [7.62, 5.12],
    [7.12, 5.68],
    [6.05, 6.8],
    [6.0, 6.95],
    [5.97, 7.2],
    [5.83, 11.0],
    [5.71, 15.25],
    [5.55, 15.75],
    [5.3, 16.03],
    [5.0, 16.25],
    [4.6, 16.38],
    [4.2, 16.32],
    [3.8, 16.05],
    [3.0, 15.55],
    [2.0, 15.2],
    [1.0, 15.05],
    [0, 15.0],
]


def flutes(h0, h1, rb, rt, n0=0, skip=()):
    L = []
    for i in range(6):
        if i in skip:
            continue
        a = math.radians(60 * i)
        s, c = math.sin(a), -math.cos(a)
        q = lambda h: rb + (rt - rb) * (h - h0) / (h1 - h0) + 0.35
        L += [dict(path=[[round(q(h) * s, 3), round(q(h) * c, 3), h] for h in (h0 + 0.7, h1 - 0.7)], dia=1.55, cut=True)] + [
            dict(ball=1.55, at=[round(q(h) * s, 3), round(q(h) * c, 3), h], cut=True) for h in (h0 + 0.7, h1 - 0.7)
        ]
    return L


FL = dict(
    flute_count=ph(6, "SERA_ANGLE+SERA_FRONT", "two flutes stand 60 degrees apart on every knob", 0),
    flute_w=ph(1.5, "SERA_FRONT+SERA_ANGLE", "dark slot with a bright edge", 0.25),
    flute_depth=est(0.45, "shadow inside the slot", 0.2),
)
P.part(
    "pot_knob",
    "Pot knob with white pointer",
    "knob",
    dict(
        dia=drw(12.3, "G13", "pot_11.shoulder: body at its foot", 0.15),
        skirt_dia=T["pot_11"].w,
        h=ph(
            DOME,
            "K2SIDE+COVER",
            "underside 1.3 over the panel plus 14.2 of the knob outline; 54 mm published over the desk",
            0.25,
        ),
    ),
    dims=dict(
        skirt_underside_above_panel=ph(1.3, "COVER+SERA_ANGLE+SERA_REAR", "median of the knobs on three photos", 0.2),
        skirt_top=ph(3.4, "K2SIDE", "straight part of the skirt", 0.2),
        body_dia_at_top=ph(11.3, "K2SIDE", "under the round edge", 0.15),
        pointer_w=drw(1.0, "G13", "pointer", 0.1),
        pointer_r0=ph(1.8, BOTH, "inner end, from the middle of the knob, mean of 24 readings", 0.4),
        pointer_r1=ph(5.9, BOTH, "outer end: over the edge", 0.3),
        pointer_rises=est(0.2, "the rear drawing shows 0.47, the K2 end photo shows no step above the dome", 0.2),
        flute_h0=ph(8.2, "SERA_ANGLE+SERA_FRONT", "lower end above the panel", 0.4),
        flute_h1=ph(15.0, "SERA_ANGLE+SERA_FRONT", "upper end above the panel, just under the round edge", 0.4),
        **FL,
    ),
    profile=dict(
        kind="solids",
        base="panel face; the skirt hangs 1.3 mm above it",
        c="photo",
        src="K2SIDE",
        tol=0.2,
        solids=[dict(rz=POT)]
        + flutes(8.2, 15.0, 6.0, 5.45, skip=(0,))
        + [
            dict(
                path=[[0, -1.8, 15.1], [0, -3.6, 15.0], [0, -5.0, 14.55], [0, -5.45, 13.9], [0, -5.62, 12.6]],
                dia=1.05,
                colour="#eef0f2",
            )
        ],
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1b1b1e", body_color="#1b1b1e", ribs=6),
    material="plastic (soft-touch look)",
    colour="#1b1b1e",
    finish="fine matt texture",
    motion=dict(
        kind="rotate", axis="z", range_deg=drw(300, "G13", "eleven marks from 210 to 150 degrees over the top, none at 180", 5)
    ),
    mount='pot held to the panel by a nut under the knob (guide: "nutted pots")',
    detail=[
        "Domed top; the white pointer runs from 1.8 mm beside the middle over the edge and ends on the side.",
        "Six long flutes with round ends, 60 degrees apart; the pointer stands in the place of one of them. The flute opposite the pointer has a small round dimple half-way up (seen on three photos).",
        "The wide skirt has a round shoulder.",
    ],
    refs=[
        ("K2SIDE", "outline from the end, sharp (sister unit)"),
        ("G13", "plan: 16.0, 12.3 and 12.0 mm circles"),
        ("SERA_ANGLE", "flutes and pointer close up"),
        ("SERA_FRONT", "pointer and flutes from the front"),
        ("STRAIGHT", "twelve knobs from above"),
    ],
    build=["Revolve the outline.", "Cut the flutes.", "Add the pointer."],
    unknown=["how far the pointer runs down the side", "shaft bore"],
)
P.part(
    "encoder_knob",
    "Push encoder knob, dished top",
    "encoder",
    dict(
        dia=ph(12.0, "SERA_REAR", "body above the skirt", 0.15),
        skirt_dia=T["enc_1"].w,
        h=ph(16.4, "SERA_REAR", "top of its rim over the panel", 0.25),
    ),
    dims=dict(
        skirt_underside_above_panel=ph(2.5, "SERA_REAR", "gap over the nut", 0.15),
        hub_dia=ph(8.96, "SERA_REAR", "hub under the skirt", 0.2),
        rim_crest_dia=ph(9.2, BOTH, "bright ring on the straight-on photos", 0.5),
        dish_depth=est(1.35, "dark hollow on the front photo", 0.6),
        flute_h0=ph(9.2, "SERA_ANGLE+SERA_FRONT", "lower end above the panel", 0.4),
        flute_h1=ph(15.8, "SERA_ANGLE+SERA_FRONT", "upper end above the panel", 0.4),
        lower_pair_reads_lower=ph(
            0.45,
            "COVER+SERA_ANGLE+SERA_FRONT",
            "the two lower encoders stand 0.3 to 0.7 lower than the upper four on all three photos",
            0.3,
        ),
        **FL,
    ),
    profile=dict(
        kind="solids",
        base="panel face; the skirt hangs 2.5 mm above it",
        c="photo",
        src="SERA_REAR",
        tol=0.2,
        solids=[dict(rz=ENC)] + flutes(9.2, 15.8, 5.9, 5.65),
    ),
    look=dict(type="encoder", style="encoder_small fluted no_pointer", cap_color="#1b1b1e", ribs=6),
    material="plastic (soft-touch look)",
    colour="#1b1b1e",
    finish="fine matt texture, fine radial lines in the dish",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    mount="push fit on the encoder shaft; nut on the panel",
    detail=[
        "Not the pot knob: no pointer, the top is a shallow round dish with a soft rim, and it stands 0.9 mm higher because the gap under its skirt is 2.5 mm (pot 1.3 mm).",
        "Six flutes, 60 degrees apart, that end just under the rim.",
        "A bright zinc nut can be seen under it from the rear and the side.",
    ],
    refs=[
        ("SERA_REAR", "four knobs from behind, sharp"),
        ("G13", "plan: the same circles as the pots, no pointer"),
        ("SERA_FRONT", "dished top of the lower right encoder"),
        ("SERA_ANGLE", "flutes"),
        ("STRAIGHT", "rim and dish from above"),
    ],
    build=["Revolve the outline.", "Cut six flutes."],
    unknown=["steps per turn", "exact depth of the dish"],
)
hexa = lambda af: [
    [round(af / math.sqrt(3) * math.cos(math.radians(60 * i)), 3), round(af / math.sqrt(3) * math.sin(math.radians(60 * i)), 3)]
    for i in range(6)
]
circ = lambda r, n=36: [
    [round(r * math.cos(2 * math.pi * i / n), 3), round(r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]
nut = lambda af, h: dict(
    kind="solids",
    base="panel face",
    c="photo",
    src="SERA_REAR",
    tol=0.3,
    solids=[
        dict(
            xy=hexa(af),
            holes=[circ(3.45)],
            h=h,
            within=dict(
                rz=[
                    [3.0, 0],
                    [af / math.sqrt(3) - 0.5, 0],
                    [af / math.sqrt(3), 0.35],
                    [af / math.sqrt(3), h - 0.35],
                    [af / math.sqrt(3) - 0.5, h],
                    [3.0, h],
                ]
            ),
        )
    ],
)
P.part(
    "encoder_nut",
    "Encoder nut, hexagon",
    "other",
    dict(
        dia=ph(12.7, "SERA_REAR", "over the corners; 11.0 across the flats", 0.3),
        h=ph(1.73, "SERA_REAR", "nut on the panel", 0.15),
    ),
    dims=dict(
        across_flats=ph(11.0, "SERA_REAR", "two flats seen from behind", 0.2),
        thread_dia=est(7.0, "M7 bush, the usual encoder", 0.2),
    ),
    profile=nut(11.0, 1.73),
    look=dict(type="nut"),
    material="steel, zinc plated",
    colour="#c9ccd0",
    finish="bright, chamfered corners",
    refs=[
        ("SERA_REAR", "four nuts under the rear encoders"),
        ("K2SIDE", "bright nuts under the encoders, black ones under the pots (sister unit)"),
    ],
    build=["Hexagon plate with a hole, corners chamfered.", "A shiny threaded bush stands 0.8 mm out of it."],
    unknown=["washer under the nut"],
)
P.part(
    "pot_nut",
    "Pot nut, black",
    "other",
    dict(
        dia=est(11.5, "black nut under the pot knobs; its width is hidden by the skirt", 1.5),
        h=est(1.2, "fills the gap under the skirt", 0.3),
    ),
    dims=dict(across_flats=est(10.0, "usual nut of an M7 pot", 1)),
    profile=nut(10.0, 1.2),
    look=dict(type="nut"),
    material="steel",
    colour="#121214",
    finish="black",
    refs=[("K2SIDE", "black nuts in the gap under the pot knobs (sister unit)"), ("G5", '"nutted pots" construction')],
    build=["Hexagon plate with a hole."],
    unknown=["true width: hidden under the knob"],
)

# ---- 4. keys and light windows ---------------------------------------------------------------------------------------------------
KEYH = ph(1.2, "SERA_REAR+COVER+SERA_ANGLE", "rear photo 1.1 to 1.25, three-quarter photos 1.2 to 1.4; the guide draws 1.80", 0.2)
OFFC = "#c3c9cf"
LIGHT = dict(
    colour="#ff5a4e red, #ffc04a amber, #a9dc7e green",
    off=OFFC,
    where="flat top is the brightest; the sloping side stays whitish",
    note="three-colour LED under every key; on the photos: pot keys red and green, A to H amber, M to P green, I to L and the two large keys off",
)


def key(id, name, ow, od, w, d, tw, td, refs, extra=(), **kw):
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=KEYH, corner_r=ph(1.6, BOTH, "plan corner at the panel", 0.3)),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=drw(1.8, "G13", "corner of the opening", 0.3),
            top_flat_w=tw,
            top_flat_d=td,
            side_slope_run=ph(0.98, BOTH, "width of the sloping border", 0.1),
            top_edge_r=est(0.3, "soft edge between border and top", 0.15),
        ),
        profile=dict(
            kind="inset",
            inset=[[0, -1.5], [0, 0.1], [0.12, 0.35], [0.8, 1.05], [1.05, float(KEYH)]],
            base="panel face",
            c="photo",
            src="STRAIGHT",
            tol=0.2,
        ),
        look=dict(type="button", style="lit_full", light="#ff5a4e", hole=dict(w=plain(ow), d=plain(od)), cap_color=OFFC),
        material="translucent silicone rubber (est)",
        colour=OFFC + " off",
        finish="satin, milky",
        light=LIGHT,
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "rubber key", 0.5)),
        refs=refs,
        detail=[
            "A flat top with a sloping border of 1.0 mm all round, like a shallow tray upside down.",
            "The gap to the steel is 0.17 mm.",
        ]
        + list(extra),
        build=["Rounded box with a sloping border.", "Cut the opening 0.35 mm larger."],
        **kw,
    )


KR = [
    ("STRAIGHT", "places and sizes, straight on"),
    ("SERA_TOP", "the same on a second photo"),
    ("G13", "four nested outlines"),
    ("COVER", "keys from the side"),
    ("SERA_FRONT", "lit and unlit keys"),
]
key(
    "key",
    "Rubber key, 18 x 11 mm, three-colour light",
    T["key_11.open"].w,
    T["key_11.open"].h,
    ph(18.05, BOTH, "edge at the panel", 0.08),
    ph(11.06, BOTH, "edge at the panel", 0.08),
    ph(16.1, BOTH, "flat top", 0.1),
    ph(9.05, BOTH, "flat top", 0.1),
    KR,
)
key(
    "key_big",
    "Rubber key, 18 x 18 mm, three-colour light",
    T["key_shift.open"].w,
    T["key_shift.open"].h,
    ph(18.0, BOTH, "edge at the panel", 0.08),
    ph(18.1, BOTH, "edge at the panel", 0.08),
    ph(16.1, BOTH, "flat top", 0.1),
    ph(16.1, BOTH, "flat top", 0.1),
    KR + [("G12", "the two large keys of the setup mode")],
    unknown=["colour of these two when lit: no photo shows it"],
)
P.part(
    "led_window",
    "Light window under an encoder",
    "led",
    dict(
        w=T2["led_1.in"].w,
        d=T2["led_1.in"].h,
        h=ph(0.4, "COVER+SERA_ANGLE", "its flat top over the panel face; its edge lies 0.2 below the face", 0.2),
        corner_r=ph(1.6, BOTH, "plan corner", 0.3),
    ),
    dims=dict(
        opening_w=T2["led_1"].w,
        opening_d=T2["led_1"].h,
        opening_corner_r=drw(1.8, "K2G11", "corner of the opening", 0.3),
        top_flat_w=T2["led_1.lens"].w,
        top_flat_d=T2["led_1.lens"].h,
    ),
    profile=dict(
        kind="inset",
        inset=[[0, -1.5], [0, -0.2], [0.9, 0.32], [1.05, 0.4]],
        base="panel face",
        c="photo",
        src="SERA_ANGLE",
        tol=0.2,
    ),
    look=dict(type="led", style="lit_full", light="#c9e81a"),
    material="translucent silicone rubber (est)",
    colour="#b4b6b4 off",
    finish="satin, milky",
    light=dict(
        colour="#c9e81a green-yellow; three colours like the keys",
        off="#b4b6b4",
        where="flat top; the sloping border stays white",
    ),
    refs=[
        ("K2G11", "outlines of the opening and the window"),
        ("STRAIGHT", "lit, straight on"),
        ("SERA_ANGLE", "two of them off, seen from the side: almost flush"),
        ("COVER", "lit, from the side"),
    ],
    build=["Low rounded box with a sloping border, nearly flush with the panel."],
    detail=["Not a key: it sits almost flush, a dark gap shows along its rear edge."],
)

# ---- 5. faders -------------------------------------------------------------------------------------------------------------------
HALF = [
    (0, 5.92),
    (2.39, 5.94),
    (2.67, 6.34),
    (4.32, 6.78),
    (4.6, 7.11),
    (5.79, 7.98),
    (6.4, 8.18),
    (6.8, 8.86),
    (7.44, 9.6),
    (8.18, 9.85),
    (9.19, 9.8),
    (9.89, 9.37),
    (10.57, 8.31),
    (11.4, 6.84),
    (12.04, 5.18),
    (12.78, 3.25),
    (13.0, 2.3),
    (10.5, 0),
]
SIDEV = [[-a, b] for a, b in HALF[1:]][::-1] + [[a, b] for a, b in HALF]
SIDEV = [[round(a, 2), round(b, 2)] for a, b in SIDEV]
CAPZ = ph(
    2.1,
    "SERA_ANGLE+COVER+K2SIDE",
    "underside of the cap over the panel: 2.3 on two K1 photos, 1.9 to 2.3 on the K2 end photo; the guide draws 1.81",
    0.3,
)
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["fcap_1.a"].w,
            d=drw(26.0, "G13", "fcap_1.a to fcap_1.b", 0.15),
            h=ph(9.85, "K2SIDE", "from its underside to the two ridges", 0.15),
            color="#232326",
            finish="satin",
            line=True,
            line_color="#eef0f2",
        )
    ),
    dims=dict(
        underside_above_panel=CAPZ,
        saddle_h=ph(5.92, "K2SIDE", "middle of the cap over its underside", 0.15),
        end_edge_h=ph(2.3, "K2SIDE", "sharp edge at both ends; below it the end is cut back 2.5 mm", 0.2),
        line_w_across=T["fline_1"].w,
        line_d=T["fline_1"].h,
        line_stands_out=ph(0.25, "G13+SERA_FRONT", "the white strip is 11.5 wide, the cap 11.0", 0.08),
        line_bottom=ph(0.3, "K2SIDE", "the strip ends above the underside", 0.2),
        step_edges=ph(3, "SERA_ANGLE", "bright step edges between ridge and saddle, on both halves", 0),
        side_dimple_dia=est(1.0, "two small dark marks on each side face beside the white strip", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="side outline pulled across, white strip let in",
        base="underside of the cap",
        c="photo",
        src="K2SIDE",
        tol=0.15,
        solids=[
            dict(pts=SIDEV, d=11.0, turn=90),
            dict(pts=[[-0.51, 0.3], [0.51, 0.3], [0.51, 6.05], [-0.51, 6.05]], d=11.5, turn=90, colour="#eef0f2"),
        ]
        + [dict(cyl=[1.0, 0.5], at=[s * 5.5, q * 2.6, 3.0], axis=[s, 0, 0], colour="#0c0c0d") for s in (-1, 1) for q in (-1, 1)],
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#232326",
    finish="smooth satin on top and sides, the two sloping ends have a fine grain",
    motion=dict(kind="slide", axis="y", travel_mm=drw(60.0, "G13", "first to last mark", 0.2)),
    detail=[
        "High ridge at each end, low saddle in the middle; three small steps lead from each ridge to the saddle.",
        "A white strip 1.0 mm wide lies over the saddle and runs down both sides; it stands 0.25 mm out of the sides.",
        "Each side face has two small dark marks beside the strip, about 2.6 mm from it.",
    ],
    refs=[
        ("K2SIDE", "four caps from the end, sharp (sister unit)"),
        ("SERA_ANGLE", "cap close up: strip, steps, grain"),
        ("COVER", "the same from the guide photo"),
        ("SERA_FRONT", "four caps from the front"),
        ("G13", "plan 11.0 x 26.0, strip 11.5 x 1.0"),
    ],
    build=["Pull the side outline 11 mm wide.", "Add the white strip.", "Fine grain on the sloping ends."],
    unknown=["depth of the side marks"],
)
P.part(
    "fader_stem",
    "Fader lever",
    "lever",
    dict(
        w=est(1.2, "thin metal lever in a 3 mm slot", 0.3),
        d=ph(4.7, "K2SIDE", "dark lever between cap and panel", 0.4),
        h=est(6.0, "reaches into the cap", 1),
    ),
    look=dict(type="lever"),
    material="metal",
    colour="#1a1a1b",
    finish="dark",
    standard="fader_alps_rs6011_60",
    refs=[("K2SIDE", "four levers from the end (sister unit)"), ("SERA_FRONT", "slot under the caps")],
    build=["Flat bar from 2 mm under the panel into the cap; it moves with the cap."],
    unknown=["make of the fader; only its 60 mm travel is known"],
)

# ---- 6. sockets --------------------------------------------------------------------------------------------------------------------
R9 = "SERA_REAR"
GOLD, METAL = "#c9a24a", "#c8cace"
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(12.0, R9, "metal front", 0.15), hgt=ph(10.6, R9, "metal front", 0.15), protrude=est(0.0, "level with the wall", 0.4)
    ),
    dims=dict(
        opening_in_case_w=ph(12.75, R9, "square hole in the case", 0.12),
        opening_in_case_h=ph(11.25, R9, "square hole in the case", 0.12),
        mouth_w=ph(9.3, R9, "flared mouth; the clear hole of the part is 8.45", 0.2),
        mouth_h=ph(8.5, R9, "flared mouth; the clear hole of the part is 7.78", 0.2),
        corner_cut=ph(1.95, R9, "the two LOWER corners are cut: the socket stands upside down", 0.2),
        tongue_w=ph(5.4, R9, "block with the contacts", 0.2),
        tongue_h=ph(3.3, R9, "block with the contacts", 0.2),
        sheet=ph(0.45, R9, "bright folded edges", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; x to the right, y down as you look at it",
        c="photo",
        src=R9,
        tol=0.2,
        solids=[
            dict(box=[12.0, 10.6, 12.0], r=0.4, at=[-0.2, -0.15, -12.2]),
            dict(
                xy=[[-4.8, -4.33], [4.4, -4.33], [4.4, 2.22], [2.45, 4.17], [-2.85, 4.17], [-4.8, 2.22]],
                h=12,
                at=[0, 0, -9],
                cut=True,
            ),
            dict(box=[11.0, 9.6, 1.0], at=[-0.2, -0.15, -9.5], colour="#0a0a0b"),
            dict(box=[5.4, 3.3, 7.6], r=0.2, at=[-0.28, -0.08, -9.0], colour="#26262a"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb_b_receptacle",
    material="nickel-plated steel shell",
    colour=METAL,
    finish="bright metal",
    refs=[("SERA_REAR", "straight on, sharp"), ("G9", "rear drawing")],
    build=[
        "Use the standard part turned by 180 degrees.",
        "It lies level with the wall behind a square hole 0.35 mm wider on each side.",
    ],
    unknown=["how deep it lies behind the wall"],
)
P.part(
    "rj45",
    "X:LINK socket, RJ45, shielded",
    "socket",
    dict(
        w=ph(15.95, R9, "metal front", 0.15), hgt=ph(12.0, R9, "metal front", 0.15), protrude=est(0.0, "level with the wall", 0.4)
    ),
    dims=dict(
        opening_in_case_w=ph(17.0, R9, "square hole in the case", 0.12),
        opening_in_case_h=ph(13.1, R9, "square hole in the case", 0.12),
        plug_hole_w=ph(12.06, R9, "opening", 0.15),
        plug_hole_h=ph(7.05, R9, "opening without the notch", 0.15),
        notch_w=ph(6.9, R9, "notch for the latch, open to the top edge", 0.15),
        notch_h=ph(3.15, R9, "from the top edge of the metal", 0.15),
        contacts=pub(8, "G9", "RJ45"),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; x to the right, y down as you look at it",
        c="photo",
        src=R9,
        tol=0.2,
        solids=[
            dict(box=[15.95, 12.0, 12.0], r=0.3, at=[0.08, 0.45, -12.2]),
            dict(box=[12.06, 7.05, 12.0], at=[0, 0.9, -10.2], cut=True),
            dict(box=[6.9, 3.6, 12.0], at=[0, -4.2, -10.2], cut=True),
            dict(box=[3.2, 0.9, 3.0], at=[-4.1, 6.3, -2.5], cut=True),
            dict(box=[3.2, 0.9, 3.0], at=[3.85, 6.3, -2.5], cut=True),
            dict(box=[15.0, 11.0, 0.8], at=[0.08, 0.45, -10.8], colour="#0a0a0b"),
        ]
        + [
            dict(path=[[-3.57 + 1.02 * i, -2.4, -2.0], [-3.57 + 1.02 * i, 0.8, -8.5]], dia=0.35, colour=GOLD, metal=True)
            for i in range(8)
        ],
    ),
    look=dict(type="socket", style="rj45"),
    standard="rj45_jack_bare",
    material="nickel-plated steel shell, black insert",
    colour=METAL,
    finish="bright metal, eight gold contacts",
    refs=[("SERA_REAR", "both sockets straight on, sharp"), ("G9", "rear drawing"), ("G8", "X:LINK carries power and data")],
    build=["Use the standard part; latch notch at the top.", "It lies level with the wall behind a square hole."],
    unknown=["how deep it lies behind the wall", "no lamps are seen"],
)

# ---- 7. places ---------------------------------------------------------------------------------------------------------------------
P.place("case", "body", CX, CY, 5.0)
P.place("top_panel", "cover", CX, CY, HF - 1.5)
P.place("side_inlay", "inlay_left", 4.2, IC, IZ, face="left")
P.place(
    "side_inlay",
    "inlay_right",
    float(W) - 4.2,
    IC,
    IZ,
    face="right",
    mirror=True,
    note="outline from the K2 end photo; no picture of a K1 right end was found",
)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", x, y, 0)
for i in range(1, 9):
    s = T[f"screw_{i}.sink"]
    P.place("panel_screw", f"screw_{i}", s.x, s.y, HF - 0.2, face="top")
COL = ["column 1", "column 2", "column 3", "column 4"]
for c in range(1, 5):
    X = T[f"enc_{c}"]
    P.put("encoder_knob", f"enc_{c}", X, COL[c - 1], f"Encoder {c}, turn and push", manual_ref="p.8")
    P.place("encoder_nut", f"enc_{c}_nut", X.x, X.y, HF)
    P.put("led_window", f"led_{c}", T2[f"led_{c}"], COL[c - 1], f"Light window {c}")
    for r in range(1, 4):
        q = T["pot_1%d" % c] if r == 1 else T2[f"pot_{r}{c}"]
        k = T["key_1%d.open" % c] if r == 1 else T2[f"key_{r}{c}.open"]
        P.put("pot_knob", f"pot_{r}{c}", (q.x, q.y), COL[c - 1], f"Pot row {r}, column {c}", manual_ref="p.8")
        P.place("pot_nut", f"pot_{r}{c}_nut", q.x, q.y, HF)
        P.put(
            "key",
            f"key_{r}{c}",
            (
                ph(float(k.x) - (0.03, 0.04, 0.06)[r - 1], BOTH, "photographed place", 0.08),
                ph(float(k.y) + (0.06, 0.04, 0)[r - 1], BOTH, "photographed place", 0.08),
            ),
            COL[c - 1],
            f"Key under pot row {r}, column {c}",
        )
    s = T[f"slot_{c}.a"]
    m = T[f"fline_{c}"]
    P.put(
        "fader_cap",
        f"fader_{c}",
        (s.x, m.y),
        COL[c - 1],
        f"Fader {c}",
        slot=dict(x=s.x, y0=T[f"slot_{c}.a"].y0, y1=T[f"slot_{c}.b"].y1, w=drw(3.02, "G13", "slot", 0.1)),
        scale=dict(
            x0=T[f"tick_{c}_0"].x0,
            x1=T[f"tick_{c}_0"].x1,
            y0=T[f"tick_{c}_0"].y,
            y1=T[f"tick_{c}_12"].y,
            ticks=13,
            major_every=12,
            line_mm=0.35,
            major_line_mm=0.79,
        ),
        z_base=z(float(CAPZ)),
        manual_ref="p.8",
    )
    P.place("fader_stem", f"fader_{c}_stem", s.x, m.y, HF - 2.0, note="moves with the cap")
    for e in "ab":
        q = T[f"fscrew_{c}{e}.sink"]
        P.place("fader_screw", f"fader_{c}_screw_{e}", q.x, q.y, HF - 0.2, face="top")
DX = {
    "a": (-0.08, -0.17),
    "b": (-0.12, -0.13),
    "c": (-0.18, -0.10),
    "d": (-0.23, -0.09),
    "e": (-0.09, -0.21),
    "f": (-0.14, -0.17),
    "g": (-0.19, -0.15),
    "h": (-0.25, -0.15),
    "i": (-0.11, -0.27),
    "j": (-0.17, -0.24),
    "k": (-0.20, -0.22),
    "l": (-0.26, -0.20),
    "m": (-0.11, -0.34),
    "n": (-0.17, -0.32),
    "o": (-0.21, -0.30),
    "p": (-0.28, -0.27),
}
for ch, (dx, dy) in DX.items():
    k = T[f"key_{ch}.open"]
    P.put(
        "key",
        f"key_{ch}",
        (
            ph(float(k.x) + dx, BOTH, f"photographed place; the guide draws it {abs(dx):.2f} further right", 0.08),
            ph(float(k.y) + dy, BOTH, f"photographed place; the guide draws it {abs(dy):.2f} further front", 0.08),
        ),
        "key matrix",
        f"Key {ch.upper()}",
        label=ch.upper(),
        **({"group_label": "(MIDI CH)"} if ch == "a" else {}),
        manual_ref="p.8",
    )
P.put(
    "key_big",
    "key_shift",
    (ph(22.35, BOTH, "photographed place", 0.08), ph(334.6, BOTH, "photographed place; the guide draws 335.05", 0.08)),
    "setup",
    "Shift key",
    label="SHIFT",
    manual_ref="p.12",
)
P.put(
    "key_big",
    "key_exit",
    (ph(112.21, BOTH, "photographed place", 0.08), ph(334.66, BOTH, "photographed place; the guide draws 335.05", 0.08)),
    "setup",
    "Exit setup key",
    sublabel="EXIT SETUP",
    manual_ref="p.12",
)
P.put("encoder_knob", "enc_5", T["enc_5"], "setup", "Lower left encoder, turn and push", manual_ref="p.8")
P.put(
    "encoder_knob",
    "enc_6",
    T["enc_6"],
    "setup",
    "Lower right encoder, turn and push",
    label="POWER ON SETUP",
    sublabel="SCROLL",
    manual_ref="p.12",
)
for c in (5, 6):
    P.place("encoder_nut", f"enc_{c}_nut", T[f"enc_{c}"].x, T[f"enc_{c}"].y, HF)
P.put(
    "rj45",
    "rear.link_in",
    (ph(70.6, R9, "middle of the hole in the case", 0.15), ph(z(-16.15), R9, "middle of the hole in the case", 0.15)),
    "rear",
    "X:LINK in",
    face="rear",
    label="IN",
    manual_ref="p.9 no.1",
)
P.put(
    "rj45",
    "rear.link_out",
    (ph(50.6, R9, "middle of the hole in the case", 0.15), ph(z(-16.15), R9, "middle of the hole in the case", 0.15)),
    "rear",
    "X:LINK out",
    face="rear",
    label="OUT",
    manual_ref="p.9 no.3",
)
P.put(
    "usb_b",
    "rear.usb",
    (ph(29.1, R9, "middle of the hole in the case", 0.15), ph(z(-16.43), R9, "middle of the hole in the case", 0.15)),
    "rear",
    "USB",
    face="rear",
    label="USB",
    manual_ref="p.9 no.2",
)


# ---- 8. print ------------------------------------------------------------------------------------------------------------------------
def word(text, w, cap=None, **kw):
    q, (dx, dy) = T["w_" + w].d, off["w_" + w]
    r = [q["x0"] + dx, q["y0"] + dy, q["x1"] + dx, q["y1"] + dy]
    h = cap or r[3] - r[1]
    P.print("printed_text", r, "G13", text=text, size_mm=h, text_size=round(h / 0.716, 2), color=WHITE, **kw)


for ch in "abcdefghijklmnop":
    word(ch.upper(), ch, 2.15)
word("(MIDI CH)", "midi", 1.66)
word("POWER ON SETUP", "power", 1.73)
word("SCROLL", "scroll", 1.73)
word("SEL", "sel", 1.66)
word("EXIT SETUP", "exit", 1.73)
P.print("printed_text", [18.47, 322.42, 26.45, 324.57], "STRAIGHT", text="SHIFT", size_mm=2.15, text_size=3.0, color=WHITE)
ax, ay = off["w_arrows"]
TRI = lambda a, b, d: [[p[0] + ax, p[1] + ay] for p in ([[b, a[0]], [b, a[1]], [d, (a[0] + a[1]) / 2], [b, a[0]]])]
for nm, rect, ic in (
    ("left", [76.38, 346.19, 77.92, 347.89], "solid triangle pointing left"),
    ("right", [78.08, 346.19, 79.62, 347.89], "solid triangle pointing right"),
    ("down", [80.1, 348.8, 82.1, 350.35], "solid triangle pointing down"),
):
    P.print("printed_icon", [rect[0] + ax, rect[1] + ay, rect[2] + ax, rect[3] + ay], "G14", icon=ic, color=WHITE)
for i in (1, 2, 3):
    q = T[f"div_{i}"]
    P.print("printed_line", q.rect, "G13", points=[[q.x, q.y0], [q.x, q.y1]], line_mm=0.34, color=WHITE)


def ticks(cx, cy, skip):  # scale round a knob: marks every 30 degrees, 0 = rear
    for k in range(12):
        if k in skip:
            continue
        a = math.radians(30 * k)
        s, c = math.sin(a), -math.cos(a)
        a0, a1 = [cx + 7.5 * s, cy + 7.5 * c], [cx + 10.0 * s, cy + 10.0 * c]
        P.print(
            "printed_line",
            [min(a0[0], a1[0]), min(a0[1], a1[1]), max(a0[0], a1[0]), max(a0[1], a1[1])],
            "G13",
            points=[a0, a1],
            line_mm=0.37,
            color=WHITE,
        )


for c in range(1, 5):
    ticks(float(T[f"enc_{c}"].x), float(T[f"enc_{c}"].y), (5, 6, 7))
    for r in range(1, 4):
        q = T["pot_1%d" % c] if r == 1 else T2[f"pot_{r}{c}"]
        ticks(float(q.x), float(q.y), (6,))
for c in (5, 6):
    ticks(float(T[f"enc_{c}"].x), float(T[f"enc_{c}"].y), ())
# dot pattern, two fields; five sizes, the largest under the middle of every column; measured on both straight-on photos (0.05 mm apart)
UP, LO, SIZE = (
    (-12.97, -9.83, -6.68, -3.45, 0.06, 3.6, 6.82, 9.97, 12.98),
    (-13.34, -10.22, -7.0, -3.8, -0.33, 3.2, 6.38, 9.6, 12.74),
    (1.77, 2.0, 2.28, 2.52, 3.15, 2.52, 2.28, 2.0, 1.77),
)
OPEN = [(float(T2[f"led_{c}"].x), float(T2[f"led_{c}"].y), 6.4, 3.4) for c in range(1, 5)] + [
    (float(q.x), float(q.y), float(q.w) / 2, float(q.h) / 2)
    for q in [T[f"key_1{c}.open"] for c in range(1, 5)]
    + [T2[f"key_{r}{c}.open"] for r in (2, 3) for c in range(1, 5)]
    + [T[f"key_{ch}.open"] for ch in DX]
    + [T["key_shift.open"], T["key_exit.open"]]
]
field = {}
for i in range(42):
    for c in range(4):
        for j, x in enumerate(UP):
            if not (c == 0 and j == 0 or c == 3 and j == 8):
                field.setdefault(SIZE[j], []).append((22.5 + 30 * c + x, 21.34 + 3.5266 * i))
for i in range(26):
    for c in range(4):
        for j, x in enumerate(LO):
            if (
                c == 0
                and j == 0
                or c == 3
                and j == 8
                or i > 18
                and c in (1, 2)
                or 19 < i < 25
                and j not in (1, 7)
                or i == 25
                and j in (0, 8)
            ):
                continue
            field.setdefault(SIZE[j], []).append((22.5 + 30 * c + x, 256.12 + 3.555 * i))
for dia, L in sorted(field.items()):
    L = [
        [round(x, 2), round(y, 2)]
        for x, y in L
        if not any(
            abs(x - a) < w + dia / 2 - 0.25 and abs(y - b) < h + dia / 2 - 0.25
            for a, b, w, h in OPEN
            if abs(x - a) < w and abs(y - b) < h
        )
    ]
    P.prints["top"].insert(
        0,
        dict(
            kind="printed_dots",
            rect=[min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)],
            src="STRAIGHT",
            points=L,
            dot_mm=dia,
            color=DOTS,
            gloss="satin black on the matt panel",
            note="dot pattern, rows 3.53 mm apart above the faders and 3.56 below",
        ),
    )
P.brand([15.34, 8.14, 60.17, 15.80], "G13", "white box with the maker's sign and the model name")
P.brand([74.7, 9.1, 119.5, 14.8], "G13", "maker logo in white")
P.brand(
    [30.7, z(-29.6), 93.7, z(-17.1)],
    "SERA_ANGLE",
    "maker's sign and product line in white, left end (x = from the rear)",
    face="left",
)
P.brand([36.7, z(-29.4), 99.8, z(-17.2)], "K2SIDE", "the same on the right end (place from the K2)", face="right")
P.brand([57.0, z(-22.0), 77.5, z(-2.5)], "SERA_FRONT", "maker's sign, moulded and sunk, colour of the case", face="front")
P.brand([49.3, z(-8.6), 70.4, z(-4.75)], "SERA_REAR", "X:LINK sign, moulded, colour of the case", face="rear")
for t, r in (
    ("IN", [69.5, z(-26.3), 71.5, z(-24.0)]),
    ("OUT", [48.2, z(-26.3), 52.8, z(-24.0)]),
    ("USB", [27.4, z(-8.3), 31.8, z(-5.95)]),
):
    P.print(
        "printed_text",
        r,
        "SERA_REAR",
        face="rear",
        text=t,
        size_mm=2.35,
        text_size=3.28,
        color="#55545a",
        note="moulded, same colour as the case",
    )

# ---- 9. words for the builder ------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Front view: no picture straight at the front wall was found; the front photo looks down at it, so the sunk sign is known in place and size, not in depth.",
    "Right end: no picture of a K1 was found; outline and place of the mark come from the K2 maker photo, colour from the left end of the K1.",
    "Left end: only seen at an angle on two photos; laid flat through the solved cameras they agree within 1.5 mm along the unit.",
    "Bottom: no picture was found (screws, label, vents, sole of the feet).",
    "Inside: no picture was found; the guide only names a flat board, nutted pots, a steel front panel and a plastic base.",
    "Key height: the guide draws 1.80 above the panel, the K1 photos show 1.2.",
    "The knob and cap outlines were read on the K2 end photo; they fit the K1 photos, no loose spare part was found.",
    "Colour of the lit SHIFT and EXIT SETUP keys: no photo shows them lit.",
]
P.brief = dict(
    first=[
        "A slim black strip: 135 mm wide, 358 mm long, only 38 mm high without its knobs.",
        "Four equal columns, 30 mm apart: encoder, light window, three pots with a key under each, fader, four keys. Below them a large key, two encoders and a large key.",
    ],
    look=[
        "The case is dark warm grey plastic, the steel panel is blacker and has a fine grain.",
        "The dot pattern is part of the look: a glossier black that turns lighter or darker with the light.",
        "Encoder knobs are not pot knobs: dished top, no pointer, 0.9 mm higher, bright nut under them.",
        "Keys are flat trays with a sloping border, only 1.2 mm high; their light is softest at the border.",
    ],
)
P.play = dict(note="default MIDI channel 15; every key and window can light red, amber or green")
for key_, path in (
    ("STRAIGHT", "work/cam-p5.json"),
    ("SERA_TOP", "work/cam-flat.json"),
    ("COVER", "work/cam-p1.json"),
    ("SERA_ANGLE", "work/cam-ang.json"),
    ("SERA_FRONT", "work/cam-hero.json"),
):
    if os.path.exists(f"{RAW}/{path}"):
        P.camera_file(key_, path)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
