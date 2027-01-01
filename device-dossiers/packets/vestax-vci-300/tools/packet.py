"""Vestax VCI-300 packet (the first version, 2008). Run from the packet folder:  python3 tools/packet.py
It needs the private raw folder $RAW_ROOT/vestax-vci-300/ (see sources.json).

Where the numbers come from: the manual (page 9) holds a line drawing of the top that is true to scale; at 4.531 px per mm nearly every
size in it is a whole number (knob pitch 25, keys 15 x 8, jog 130), and it lies on a real unit to 0.1 mm (34 keys). Page 10 holds a
straight front and a straight rear photo. Both cameras were fitted together (0.1 mm), which gives every height. The manual shows an early
unit: where a real unit differs (front knobs, rear print, cap of the tempo slider, all lettering), the real unit was measured."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-vci-300"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source("TOP", "manual_p09_top.png", title="VCI-300 manual p.9: line drawing of the top, true to scale", tag="drw", tol=0.2)
P.source(
    "WALLS",
    "manual_p10_front_rear.png",
    title="VCI-300 manual p.10: straight front and rear photo of an early unit",
    tag="photo",
    tol=0.3,
)
P.source("COVER", "manual_p01_cover.png", title="VCI-300 manual p.1: maker's three-quarter view")
P.source("MANUAL", "258488.pdf", title="VCI-300 / ITCH manual 1.0 (German), p.9-10: list of all controls")
P.source("REAL", "vestax-vci-300-6571130.jpg", title="Used unit from straight above, 3759 px, lights off", tag="photo", tol=0.3)
P.source(
    "STRAIGHT",
    "audiofanzine_79113.jpg",
    title="Maker's straight-on top picture, 1069 px (early print: EQ HI)",
    tag="photo",
    tol=0.4,
)
P.source("ANGLE", "digitaldjtips_Vestax-VCI-300.jpg", title="Maker's three-quarter view, 1000 px")
P.source("ANGLE2", "digitaldjtips_Vestax-VCI-300-2.jpg", title="Maker's three-quarter view, 1204 px")
P.source(
    "LEFT",
    "17975876016716fahspb34.jpg",
    title="Used unit: left end straight on (the lower one of two units)",
    tag="photo",
    tol=0.6,
)
P.source(
    "RIGHT",
    "17975876275875m60axp35.jpg",
    title="Used unit: right end straight on (the lower one of two units)",
    tag="photo",
    tol=0.6,
)
P.source("LEFT2", "17963377723649hrjppm36.jpg", title="Used unit: left end from above")
P.source("RIGHT2", "17963377723338ocj7op36.jpg", title="Used unit: right end from above")
P.source("FRONTL", "17963377722587qch43t36.jpg", title="Used unit: front left part")
P.source("FRONTR", "17963377722737kygubu36.jpg", title="Used unit: front right part")
P.source("FRONT2", "1797587655885974zj3g34.jpg", title="Used unit: whole front")
P.source("REARA", "17975877556468x2yxp81224.jpg", title="Used unit: whole rear wall", tag="photo", tol=0.8)
P.source("REARL", "17974819497246ltwkxi37.jpg", title="Used unit: rear wall, left half as you look at it", tag="photo", tol=0.7)
P.source("REARR", "17974819497408zw5wia37.jpg", title="Used unit: rear wall close-up, trimmers to USB", tag="photo", tol=0.7)
P.source("MIXER", "17974819496943yzmh3337.jpg", title="Used unit: mixer part and right deck")
P.source("KNOBS", "controller-09.jpg", title="DJWORX review: rotary knobs from the side")
P.source("JOG", "controller-15.jpg", title="DJWORX review: jog wheel with its grooves, lit keys")
P.source("END", "controller-16.jpg", title="DJWORX review: end wall with the torque wheel")
P.source("POTS", "controller-17.jpg", title="DJWORX review: touch sensor trimmers")
P.source("KEYS", "controller-23.jpg", title="DJWORX review: CUE and PLAY keys lit blue")
P.source("LIT", "controller-05-1.jpg", title="DJWORX review: the whole unit with its lights on")
P.source(
    "DJWORX",
    "djworx_review-vestax-vci-300-controller.html",
    title="DJWORX review, 2009: materials, fader lengths, jog mechanism",
    kind="page",
)
P.source("DDJT", "digitaldjtips_vestax-vci-300-serato-itch-review.html", title="Digital DJ Tips review: materials", kind="page")
P.source("NPI", "vci-300mk2_npi.pdf", title="Vestax product information VCI-300MKII, July 2010: size, weight, what is new")
P.source("ANGLE3", "17975876016566gcelt234.jpg", title="Used unit at an angle")
P.source("USE", "vestax-vci-300-3612104.png", title="Used unit with its lights on, at an angle")
P.source("TOP2", "17963377722434yxunp736.jpg", title="Used unit from above")
P.source("WHITE", "179697193136968e8lrz65508.jpg", title="Used unit in white")
P.source(
    "MK2TOP",
    "sera_vestex-vci-300-mk2-top-down-flat-xl.jpg",
    title="Serato hardware page: VCI-300MKII straight from above, 1800 px",
)
P.source("MK2BOTTOM", "1751882072705496azso9s8.jpg", title="VCI-300MKII straight from below", tag="photo", tol=1.0)
P.source("MK2DETAIL", "1751882072705525pd5ic78.jpg", title="VCI-300MKII: keys, knobs and LEDs close up")
P.source("MK2FRONT", "imageflux_2026_11_13_14_57_51.jpg", title="VCI-300MKII: front right part with the jacks")
P.source("MK2REAR", "imageflux_2026_11_13_14_57_28.jpg", title="VCI-300MKII: rear right part")
T = P.drawing("work/top.json", "TOP")
FIT = "WALLS"
WHITE, BAR, INK = "#e6e7e6", "#7f8789", "#141516"
ph = lambda v, what, tol=0.3, src=FIT: photo(v, src, what, tol)
dr = lambda v, what: drw(v, "TOP", what)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W = dr(411.4, "over the corner bumpers")
D = dr(276.4, "over the corner bumpers")
H = ph(39.3, "desk to the top face: front and rear photo fitted together", 0.3)
FOOT = ph(2.7, "desk to the underside of the lower case, front and rear photo", 0.2)
WL, DL, HL = float(W), float(D), float(H)
P.identity = dict(
    brand="Vestax",
    model="VCI-300",
    maker="Vestax Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2008, "year given in the order; the oldest page read is the DJWORX review of August 2009", 1),
    status="discontinued, followed by the VCI-300MKII in July 2010",
    naming='Show it as "in the style of a 2-channel DJ controller with two jog wheels"; never as the maker\'s product.',
    colours=["black faceplate, silver case (standard)", "white faceplate with white jog plates"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=dr(19.6, "corner bumper seen from above"),
    published=dict(
        width_mm=pub(410.0, "NPI", "410(W) x 43(H) x 275(D) mm excluding knob height, sheet of the MKII with the same case"),
        depth_mm=pub(275.0, "NPI", "sheet of the MKII, same case"),
        height_mm=pub(43.0, "NPI", "sheet of the MKII, knobs excluded; the pictures give 39.3 to the top face"),
        weight_kg=pub(3.2, "NPI", "sheet of the MKII"),
    ),
    measured=dict(
        metal_case_w_mm=dr(408.5, "silver sides without the bumpers"),
        metal_case_d_mm=dr(273.5, "silver sides without the bumpers"),
        jog_top_above_desk_mm=ph(47.4, "black plate of the jog wheel", 0.3),
        knob_top_above_desk_mm=ph(56.1, "rotary knobs, the highest point", 0.3),
    ),
    feet=dict(
        count=4,
        dia_mm=14.2,
        centres_mm=[[33.5, 256.5], [376.0, 254.5], [31.0, 15.0], [383.0, 15.0]],
        note="within 4 mm; read on the underside of a MKII and on both wall photos",
    ),
    engine=dict(
        body_color="#b9babc",
        face_color="#5f5d5b",
        top_color="#141416",
        legend_color=WHITE,
        legend_dim_color="#c9cbca",
        top_roughness=0.12,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="metal (DJWORX, Digital DJ Tips)",
        finish="silver, fine sand-blasted look, satin",
        color="#b9babc",
        src="RIGHT",
    ),
    dict(part="corner bumpers", material="rubberised plastic (DJWORX)", finish="off-white, matt", color="#cbc8ba", src="RIGHT"),
    dict(
        part="faceplate",
        material="plastic in two halves (DJWORX)",
        finish="black, high gloss, printed from behind: letters show a second time in the depth",
        color="#141416",
        src="REAL",
    ),
    dict(part="lower case", material="painted metal (est)", finish="grey-brown metallic, satin", color="#5f5d5b", src="RIGHT"),
    dict(part="keys", material="hard plastic (DJWORX)", finish="milky white, satin", color="#e6e9ea", src="MK2DETAIL"),
    dict(
        part="jog wheel",
        material="clear acrylic disc, black metal plate (DJWORX, Digital DJ Tips)",
        finish="polished edge; plate matt black with fine grooves",
        color="#1f2022",
        src="JOG",
    ),
    dict(part="rotary knobs", material="rubber over a silver ring (DJWORX)", finish="matt black", color="#19191a", src="KNOBS"),
]
P.specs = dict(
    power="USB (DC 5 V 150 mA printed) or adaptor DC 9 V 500 mA, chosen with the slide switch",
    usb="USB type B",
    weight_kg=pub(3.2, "NPI"),
    tempo_range="+-6 percent, moved in steps of 12 percent with PITCH SHIFT",
    eq="three bands, off to +6 dB",
    jog="touch plate on a brass wheel with an adjustable brake, held by three screws",
    crossfader="45 mm (DJWORX)",
    software="Serato ITCH",
    works_without_computer="only THRU: aux and microphone go straight to the master out",
)
P.io = [
    dict(panel="front", what="MIC IN, 6.35 mm jack", count=1),
    dict(panel="front", what="PHONES, 6.35 mm jack", count=1),
    dict(panel="rear", what="INPUT / THRU, RCA pair with level knob and ground screw", count=1),
    dict(panel="rear", what="MASTER OUT 1, 6.35 mm jacks", count=2),
    dict(panel="rear", what="MASTER OUT 2, RCA pair", count=1),
    dict(panel="rear", what="DC 9 V in, USB type B", count=2),
    dict(panel="rear", what="lock slot", count=1),
]
P.check("width over the bumpers", 411.4, 410.0, "TOP against NPI (MKII, same case)", 1.0)
P.check("depth over the bumpers", 276.4, 275.0, "TOP against NPI (MKII, same case)", 1.0)
P.check("crossfader: outer marks of its scale against its published travel", 45.0, 45.0, "TOP + REAL against DJWORX", 1.0)
P.check("jog wheel against the 5 inch of the review (a round number)", 130.0, 127.0, "TOP against DJWORX", 3.0)
P.check(
    "scale of the rear photo: the two RCA sockets of a pair against the maker's sheet of a double socket (shared part rca_jack_pcb_stacked_pair_rcj22)",
    14.0,
    14.0,
    "WALLS",
    1.5,
)

# ---- 3. case ---------------------------------------------------------------------------------------------------------------
SW, SD, SI = 408.5, 273.5, 1.45  # silver case and how far it lies inside the bumpers
SB, ST = 18.5, 38.1  # its lower edge and the level on which the faceplate lies
WX0, WX1, WY0, WY1 = 9.3, 402.1, 9.2, 267.2  # faceplate
SEAM = 125.7
up = lambda z: round(z - SB, 2)
cx = lambda x: round(x - WL / 2, 2)
WALL_R, WALL_F = 1.9, 272.2  # y of the black rear panel and of the front of the lower case
RX = [(388.0, 4.9), (388.0, 18.6), (383.4, 18.6), (379.6, 26.5), (32.2, 26.5), (27.1, 18.6), (23.4, 18.6), (23.4, 4.9)]
P.part(
    "case_shell",
    "Case, silver upper part",
    "chassis",
    dict(
        w=dr(SW, "silver sides"),
        d=dr(SD, "silver sides"),
        h=ph(ST - SB, "z 18.5 to 38.1", 0.3),
        corner_r=est(17.0, "its corners are hidden under the bumpers", 4),
    ),
    look=dict(type="chassis"),
    dims=dict(
        lower_edge_z=ph(SB, "front photo", 0.2),
        edge_line_z=ph(33.8, "fine crease where the upright side turns into the rounded edge", 0.4),
        rim_w=dr(7.85, "silver rim round the faceplate, seen from above"),
        rear_cutout_x0=ph(23.4, "opening for the black rear panel", 0.5),
        rear_cutout_x1=ph(388.0, "opening for the black rear panel", 0.5),
        rear_cutout_top_z=ph(26.5, "opening for the black rear panel, upper edge", 0.4),
        rear_cutout_slant=ph(4.6, "both upper corners are cut at an angle, from z 18.6 to z 26.5", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[
                    [0, 0],
                    [0, up(33.5)],
                    [0.35, up(34.6)],
                    [1.3, up(35.9)],
                    [2.9, up(37.0)],
                    [5.0, up(37.7)],
                    [7.85, up(ST)],
                ],
                w=SW,
                d=SD,
                r=17.0,
            ),
            dict(box=[SW - 4, SD - 4, 2.2], r=15, at=[0, 0, -0.2], cut=True),
            dict(
                pts=[[cx(x), up(z)] for x, z in RX[1:7]] + [[cx(23.4), -1], [cx(388.0), -1]], d=8.0, at=[0, -SD / 2, 0], cut=True
            ),
            dict(box=[WX1 - WX0 - 0.2, WY1 - WY0 - 0.2, 0.05], r=10.9, at=[0, 0, up(ST) - 0.02], colour="#101012"),
        ],
        base="lower edge of the silver sides, 18.5 mm above the desk",
        c="photo",
        src="WALLS+TOP",
        tol=0.4,
    ),
    material="metal, bent or drawn (DJWORX: a metal case)",
    colour="#b9babc",
    finish="silver, fine sand-blasted look, satin; the rounded upper edge catches a bright line",
    detail=[
        "An upright wall 15 mm high runs round the unit and rolls over into a soft rounded edge that rises to the faceplate.",
        "At the rear the wall has a long opening for the black socket panel; its two upper corners are cut at an angle.",
        "Below its lower edge the darker lower case stands back: 11 mm at both ends, 2.8 mm at the front.",
        "Two black screws in each end, four in the rear wall, none in the front.",
    ],
    refs=[
        ("WALLS", "front and rear straight on"),
        ("LEFT", "left end straight on"),
        ("RIGHT", "right end straight on"),
        ("END", "surface close up"),
        ("TOP", "rim from above"),
    ],
    build=[
        "Rounded box with the inset outline (upright wall, rounded edge).",
        "Cut the opening for the rear panel, corners at an angle.",
        "Lay the two faceplates on its top.",
        "Eight black screws.",
    ],
    unknown=["sheet thickness and inner ribs: no inside picture", "what lies under the faceplate: drawn as a plain dark face"],
)
BR, BC = 19.6, 19.6
arc = lambda r, a0, a1, n, c=BC: [
    [
        round(c + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(c + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
BUMP = (
    [[19.4, 0.0], [20.3, 0.45], [20.8, 1.5], [20.8, 9.2]]
    + arc(11.0, 270, 180, 8, 20.3)
    + [[9.2, 20.8], [1.5, 20.8], [0.45, 20.3], [0.0, 19.4]]
    + arc(BR, 180, 270, 12)[1:-1]
)
P.part(
    "corner_bumper",
    "Corner bumper",
    "other",
    dict(w=dr(20.8, "along the rear and front side"), d=dr(20.8, "along the ends"), h=ph(21.8, "z 17.2 to 39.0", 0.3)),
    look=dict(type="case_part"),
    dims=dict(
        outer_r=dr(19.6, "outer arc"),
        inner_r=dr(11.0, "arc along the faceplate"),
        end_r=dr(1.4, "rounded ends"),
        stands_out=dr(1.45, "beyond the silver sides"),
        shoulder_z=ph(35.2, "above this the outer face rolls inward", 0.6),
        bottom_z=ph(17.2, "1.3 mm lower than the silver sides", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[round(x - 10.4, 2), round(y - 10.4, 2)] for x, y in BUMP],
                h=21.8,
                within=dict(
                    inset=[[0.25, 0], [0, 0.4], [0, 18.0], [0.5, 19.4], [1.8, 20.6], [4.2, 21.4], [8.4, 21.8]],
                    w=80,
                    d=80,
                    r=19.6,
                    at=[29.6, 29.6, 0],
                ),
            )
        ],
        base="its lower edge, 17.2 mm above the desk",
        c="photo",
        src="TOP+WALLS",
        tol=0.4,
    ),
    material="rubberised plastic (DJWORX: rounded rubberised corners)",
    colour="#cbc8ba",
    finish="warm off-white, matt",
    detail=[
        "A quarter ring round each corner. It covers the corner of the silver case and ends in a thin dark gap line.",
        "Rolls over at the top down to the edge of the faceplate, a trace lower than the plate.",
        "The drawn piece is the rear left one; turn it for the other three.",
    ],
    refs=[
        ("TOP", "outline from above"),
        ("REAL", "all four from above"),
        ("RIGHT", "two from the end"),
        ("FRONTL", "front left one"),
        ("WALLS", "outline from the front"),
    ],
    build=["Pull the plan outline up.", "Round the outer and upper edge.", "Place four, turned by 90 degrees each."],
    unknown=["how it is fixed"],
)
TX0, TX1, TY0, TY1 = 12.5, 398.9, 2.7, 272.2
DX0, DX1, DY0, DY1 = 148.8, 263.9, 117.0, 261.0
tcx, tcy = (TX0 + TX1) / 2, (TY0 + TY1) / 2
rect = lambda x0, y0, x1, y1: [[round(x - tcx, 2), round(y - tcy, 2)] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
P.part(
    "lower_case",
    "Case, grey lower part",
    "panel",
    dict(
        w=ph(TX1 - TX0, "x 12.5 to 398.9", 0.4),
        d=ph(TY1 - TY0, "y 2.7 to 272.2", 0.8),
        h=ph(17.8, "z 2.7 to 20.5: it reaches 2 mm up into the silver part (est)", 1.0),
    ),
    look=dict(type="case_part"),
    dims=dict(
        wall_seen_h=ph(15.8, "from its underside to the edge of the silver part", 0.3),
        door_opening_w=ph(DX1 - DX0, "opening for the service door, read on a MKII", 1.0, "MK2BOTTOM"),
        door_opening_d=ph(DY1 - DY0, "opening for the service door, read on a MKII", 1.5, "MK2BOTTOM"),
        end_slot_len=ph(
            18.5,
            "two dark slots beside each end, in the ledge under the silver part, y 35 to 54 and 194 to 213",
            2.0,
            "MK2BOTTOM",
        ),
        lower_edge_r=ph(1.0, "bent edge", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.8, 0], [0.2, 0.3], [0, 0.9], [0, 17.8]], w=TX1 - TX0, d=TY1 - TY0, r=1.2),
            dict(
                box=[DX1 - DX0, DY1 - DY0, 1.3],
                r=0.4,
                at=[round((DX0 + DX1) / 2 - tcx, 2), round((DY0 + DY1) / 2 - tcy, 2), -0.1],
                cut=True,
            ),
        ]
        + [
            dict(box=[3.0, 18.5, 0.3], at=[sx * 198.5, round(y - tcy, 2), 17.55], colour="#050506")
            for sx in (-1, 1)
            for y in (44.5, 203.5)
        ],
        base="its underside, 2.7 mm above the desk",
        c="photo",
        src="WALLS+MK2BOTTOM",
        tol=0.6,
    ),
    material="bent sheet metal (est from the sharp bends)",
    colour="#5f5d5b",
    finish="grey-brown metallic paint, satin",
    detail=[
        "A flat box that carries the front jacks and knobs; seen from below it is plain, with one large door for changing the faders.",
        "A round quality sticker (dia about 18 mm) sits at the rear left of the underside: leave it out.",
        "Two shallow round marks of 7 mm beside the front corners of the door.",
    ],
    refs=[
        ("WALLS", "front straight on"),
        ("LEFT", "end straight on"),
        ("RIGHT", "end straight on"),
        ("MK2BOTTOM", "underside of the MKII, same case"),
        ("FRONTL", "front wall at an angle"),
    ],
    build=[
        "Box with small bent edges.",
        "Opening for the service door.",
        "Holes in the front wall for two jacks and three knobs.",
    ],
    unknown=["the underside was only seen on a MKII", "sheet thickness"],
)
P.part(
    "service_door",
    "Service door for the faders",
    "panel",
    dict(
        w=ph(DX1 - DX0 - 0.6, "read on a MKII", 1.0, "MK2BOTTOM"),
        d=ph(DY1 - DY0 - 0.8, "read on a MKII", 1.5, "MK2BOTTOM"),
        h=est(1.0, "usual sheet", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(
        gap=ph(0.3, "dark line round it, wider along the front edge (0.8)", 0.2, "MK2BOTTOM"),
        screw_x=ph(102.5, "between the left and right screws", 0.8, "MK2BOTTOM"),
        screw_y=ph(80.7, "between the front and rear screws", 0.8, "MK2BOTTOM"),
    ),
    material="sheet metal (est)",
    colour="#5f5d5b",
    finish="as the lower case",
    detail=["Four black screws. The channel faders and the crossfader sit right above it and can be changed through it."],
    refs=[("MK2BOTTOM", "underside of the MKII"), ("NPI", "replacement faders IF-300 and CF-300 for both versions")],
    build=["Flat sheet, level with the underside.", "Four pan-head screws."],
    unknown=["only seen on a MKII; the same replacement faders are sold for both"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(14.2, "front photo", 0.4), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    detail=["Low round discs, straight sides."],
    refs=[("WALLS", "all four from the side"), ("MK2BOTTOM", "round, from below")],
    build=["Short cylinder with a 0.4 mm edge."],
    unknown=["exact distance from the edges: the pictures differ by up to 4 mm, so they are glued on by hand"],
)
zc = (4.9 + 26.5) / 2
xm = (23.4 + 388.0) / 2
P.part(
    "rear_panel",
    "Rear socket panel",
    "panel",
    dict(w=ph(364.6, "x 23.4 to 388.0", 0.4), d=ph(21.6, "z 4.9 to 26.5", 0.3), h=est(1.0, "usual sheet", 0.4)),
    look=dict(type="panel"),
    dims=dict(
        notch_z=ph(18.6, "foot of the slanted upper corners", 0.5),
        corner_r=ph(4.0, "lower corners", 1.0),
        behind_silver=est(0.5, "it looks almost level with the silver wall", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [round(xm - x, 2), round(zc - z, 2)]
                    for x, z in [(384.6, 4.9), (386.9, 5.7), (388.0, 7.9)] + RX[1:7] + [(23.4, 7.9), (24.5, 5.7), (26.8, 4.9)]
                ],
                h=1.0,
            )
        ],
        base="back of the sheet",
        c="photo",
        src=FIT,
        tol=0.5,
    ),
    material="sheet metal (est)",
    colour="#111112",
    finish="black, satin, light grey print",
    detail=["One long black panel with all sockets; held by five small black screws."],
    refs=[
        ("WALLS", "straight on (early unit)"),
        ("REARA", "whole panel of a real unit"),
        ("REARL", "left half"),
        ("REARR", "right half"),
    ],
    build=["Flat sheet with two slanted corners.", "Holes for every socket of assembly.json.", "Print in light grey."],
    unknown=["thickness"],
)
PLATE_H = ph(1.2, "dark edge of the plate above the silver rim, front photo", 0.3)
for n, y0, y1, name in (("rear", WY0, SEAM - 0.3, "Faceplate, rear half"), ("front", SEAM + 0.3, WY1, "Faceplate, front half")):
    P.part(
        f"faceplate_{n}",
        name,
        "plate",
        dict(
            w=dr(WX1 - WX0, "between the silver rims"),
            d=dr(round(y1 - y0, 2), "from the rim to the seam"),
            h=PLATE_H,
            corner_r=dr(11.0, f"the two corners at the {n}; the corners at the seam are square"),
        ),
        look=dict(type="plate"),
        dims=dict(
            seam_y=ph(SEAM, "middle of the seam", 0.2, "REAL"),
            seam_gap=ph(0.6, "dark line across the whole unit", 0.2, "REAL"),
            slot_bevel=ph(0.4, "bright bevel along the fader slots", 0.2, "MK2TOP"),
        ),
        material="clear or smoked plastic, printed from behind (DJWORX: a split but full face plastic faceplate)",
        colour="#141416",
        finish="black, high gloss, mirrors like glass; white print",
        detail=[
            "The upper face is a clear layer: at a low angle every printed line shows a second, darker copy below it.",
            "Without visible screws. Two halves that meet in a straight seam across the unit.",
            f"Only its two {n} corners are rounded, the two at the seam are square (the check render rounds all four).",
        ],
        refs=[
            ("REAL", "both halves and the seam from above"),
            ("TOP", "outline and every opening"),
            ("MIXER", "gloss and seam"),
            ("MK2FRONT", "double image of the print in the depth"),
            ("WALLS", "edge of the plate over the silver rim"),
        ],
        build=[
            "Flat plate, two corners rounded.",
            "Cut one opening for every control from assembly.json.",
            "Black backing and white print on its underside, clear gloss above.",
        ],
        unknown=["how it is held"],
    )


# ---- screws ----------------------------------------------------------------------------------------------------------------
def pan(d, h, slot, w=0.9):
    r = d / 2
    return [
        dict(
            rz=[
                [0, 0],
                [r, 0],
                [r, round(h * 0.35, 2)],
                [round(r * 0.86, 2), round(h * 0.78, 2)],
                [round(r * 0.55, 2), h],
                [0, h],
            ]
        ),
        dict(box=[slot, w, h], r=0.2, at=[0, 0, round(h * 0.35, 2)], turn=45, cut=True),
        dict(box=[w, slot, h], r=0.2, at=[0, 0, round(h * 0.35, 2)], turn=45, cut=True),
    ]


def screw(id, name, d, h, slot, colour, finish, refs, detail, src, metal=False):
    P.part(
        id,
        name,
        "screw",
        dict(dia=d, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=ph(slot, "cross recess from end to end", 0.5, src)),
        profile=dict(
            kind="solids", solids=pan(float(d), float(h), slot), base="the surface it stands on", c="photo", src=src, tol=0.4
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        build=["Pan head with a cross recess.", "Turn each one to another angle, as real screws are."],
        unknown=["thread, length"],
    )


HEAD = lambda v, t=0.6: est(v, "usual height of a pan head of this width (ISO 7045)", t)
screw(
    "case_screw",
    "Screw of the silver case",
    ph(6.0, "rear photo and both ends", 0.3),
    ph(1.5, "it stands out over the rear edge on the straight top picture", 0.4, "STRAIGHT"),
    3.4,
    "#141415",
    "black, slightly glossy",
    [
        ("LEFT", "two in the left end"),
        ("RIGHT", "two in the right end"),
        ("WALLS", "four in the rear wall"),
        ("REARR", "close up"),
    ],
    ["Black, cross recess (Phillips)."],
    "REARR",
)
screw(
    "panel_screw",
    "Small screw (rear panel, underside)",
    ph(5.6, "rear photo", 0.4),
    HEAD(1.9),
    3.0,
    "#141415",
    "black, slightly glossy",
    [("REARR", "two of the rear panel"), ("WALLS", "five of the rear panel"), ("MK2BOTTOM", "six of the underside")],
    ["Black, cross recess (Phillips)."],
    "REARR",
)
screw(
    "jog_screw",
    "Screw of the jog wheel",
    photo(5.7, "REAL", "mean of six", 0.3),
    HEAD(1.2, 0.5),
    3.2,
    "#8f9294",
    "steel, dull silver",
    [("REAL", "three on each wheel"), ("JOG", "close up"), ("WHITE", "the same screws on white plates")],
    ["Cross recess (Phillips). Three of them hold the plate and the clear disc on the turning hub (DJWORX)."],
    "REAL",
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
P.part(
    "key_small",
    "Key 15 x 8 mm",
    "button",
    dict(
        w=dr(15.0, "34 keys, middle of the drawn line"),
        d=dr(8.0, "34 keys, middle of the drawn line"),
        h=photo(
            1.0,
            "COVER",
            "heights swept on the solved cover picture; the marks of seven solved pictures give 0.3 to 1.3; DJWORX: ultra low profile",
            0.4,
        ),
        corner_r=dr(1.0, "corner"),
    ),
    look=dict(type="button", style="rect lit_full"),
    dims=dict(
        top_bevel=ph(0.4, "soft edge round the top", 0.2, "MK2DETAIL"),
        opening_w=est(15.5, "fine dark gap round the key", 0.2),
        opening_d=est(8.5, "fine dark gap round the key", 0.2),
    ),
    material="translucent hard plastic",
    colour="#e6e9ea",
    finish="milky white, satin",
    light=dict(
        colour="white when off; lit: CUE 1 red, CUE 2 orange, CUE 3 blue or green, OUT 1 red, OUT 2 orange or green, OUT 3 green, PFL and SCROLL amber",
        where="whole key",
    ),
    detail=["All 34 keys of the top are the same.", "Unlit they are milky white; several colours were seen while in use."],
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.4, "clicks: tact switch under the key (DJWORX: a reassuring click)", 0.3)
    ),
    refs=[
        ("TOP", "all 34 from above"),
        ("REAL", "all 34, unlit"),
        ("MK2DETAIL", "close up"),
        ("LIT", "lit in several colours"),
        ("JOG", "lit red, orange, blue and green"),
    ],
    build=["Rounded box, 0.4 mm soft upper edge.", "Opening 0.25 mm larger all round."],
)
BW, BD = 24.0, 15.1
P.part(
    "key_big",
    "CUE and PLAY key",
    "button",
    dict(
        w=dr(BW, "four keys, middle of the drawn line"),
        d=dr(BD, "four keys, middle of the drawn line"),
        h=ph(2.3, "front photo 2.5, marks of two solved pictures 2.2", 0.5),
        corner_r=dr(0.8, "corner"),
    ),
    look=dict(type="button", style="framed"),
    dims=dict(
        field_w=photo(20.5, "REAL", "grey field", 0.3),
        field_d=photo(12.4, "REAL", "grey field", 0.3),
        side_lean=photo(0.9, "KEYS", "the sides lean in toward the top", 0.4),
        opening_w=est(24.5, "fine dark gap", 0.2),
        opening_d=est(15.6, "fine dark gap", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 0.9], [0.8, 2.05], [1.1, 2.3]], w=BW, d=BD, r=0.8),
            dict(box=[20.5, 12.4, 0.05], r=0.6, at=[0, 0, 2.28], colour="#8b9293"),
        ],
        base="top face",
        c="photo",
        src="WALLS+REAL+KEYS",
        tol=0.4,
    ),
    material="translucent white plastic, grey printed field",
    colour="#e3e8ec",
    finish="satin frame, flat grey field with a white word or sign",
    light=dict(colour="#4f7dff", where="frame, word and sign glow blue"),
    detail=["The grey field leaves the word CUE or the play / pause sign and a frame of 1.4 mm free, so these glow blue."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
    refs=[
        ("KEYS", "both lit, close up"),
        ("REAL", "all four, unlit"),
        ("TOP", "outline"),
        ("MK2FRONT", "unlit at an angle"),
        ("LIT", "all four lit"),
    ],
    build=["Block with leaning sides.", "Grey field on its top.", "Word or sign left free in the field."],
)
P.part(
    "key_pitch",
    "PITCH SHIFT button",
    "button",
    dict(dia=photo(4.2, "MK2DETAIL", "black button in its hole", 0.4), h=ph(0.9, "it hardly stands out", 0.6, "MK2DETAIL")),
    look=dict(type="button", style="round", cap_color="#1b1b1c"),
    dims=dict(
        opening_dia=photo(5.0, "REAL", "hole in the faceplate", 0.4),
        drawn_ring_dia=dr(6.91, "outer ring in the drawing, larger than the real hole"),
    ),
    profile=dict(
        rz=[[0, -1], [2.1, -1], [2.1, 0.6], [1.8, 0.85], [0, 0.9]], base="top face", c="photo", src="MK2DETAIL", tol=0.5
    ),
    material="black plastic",
    colour="#1b1b1c",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    refs=[("MK2DETAIL", "two close up"), ("REAL", "four from above"), ("MIXER", "two at an angle")],
    build=["Small round pin in a round hole."],
)
P.part(
    "led_dot",
    "Round LED window",
    "led",
    dict(
        dia=photo(2.9, "MK2DETAIL", "seven alike", 0.3), h=est(0.05, "level with the faceplate: a clear spot in the print", 0.1)
    ),
    look=dict(type="led", style="round"),
    dims=dict(drawn_ring_dia=dr(3.79, "outer ring in the drawing")),
    light=dict(colour="red; at the 0 of the tempo scale green", where="whole spot"),
    material="clear spot in the faceplate, LED behind it",
    colour="#8a6f70",
    finish="dull rose when off (the two at 0: pale green)",
    detail=[
        "Off they show as dull rose spots; POWER lights red.",
        "Nine in all: POWER, DATA, THRU, two at each PITCH SHIFT, one at each 0.",
    ],
    refs=[
        ("MK2DETAIL", "POWER lit, five others off"),
        ("REAL", "all nine, off"),
        ("TOP", "places"),
        ("MIXER", "three of the right deck"),
    ],
    build=["Flat round window in the print, light from below."],
)
P.part(
    "meter",
    "Level meter windows",
    "lens",
    dict(
        w=photo(10.1, "REAL", "over both columns", 0.3),
        d=photo(74.1, "REAL", "first to last window", 0.4),
        h=est(0.05, "level with the faceplate", 0.1),
    ),
    look=dict(type="led_meter", style="windows in the print"),
    dims=dict(
        led_w=photo(1.9, "REAL", "window", 0.2),
        led_d=photo(3.7, "REAL", "window", 0.2),
        led_pitch=photo(6.4, "REAL", "mean of 11 steps", 0.05),
        column_gap=photo(8.0, "REAL", "between the columns", 0.2),
        leds_below_window_top=est(0.0, "windows in the print", 0.1),
    ),
    light=dict(colour="three red, then nine green from the rear", count=24),
    material="clear windows in the print of the faceplate",
    colour="#141416",
    finish="gloss like the plate; off the windows look grey-green, the upper three brown-red",
    refs=[("REAL", "both columns, off"), ("MK2TOP", "both columns, colours seen"), ("TOP", "places"), ("LIT", "lit")],
    build=["Two columns of twelve windows in the print, light from below."],
)


# ---- knobs on the top ---------------------------------------------------------------------------------------------------------
def turned(rz):
    return [[round(r, 2), round(z, 2)] for r, z in rz]


N = 18
FL = []
for i in range(N):
    a = math.radians(360 / N * (i + 0.5))
    FL.append(
        dict(
            cyl=[1.3, 11.0],
            at=[round(5.45 * math.sin(a), 3), round(-5.45 * math.cos(a), 3), 4.2],
            axis=[round(-0.75 * math.sin(a), 3), round(0.75 * math.cos(a), 3), 10.97],
            cut=True,
        )
    )
P.part(
    "knob",
    "Rotary knob with a silver ring",
    "knob",
    dict(
        dia=ph(13.8, "silver ring", 0.2),
        h=ph(16.8, "top above the faceplate", 0.3),
        top_dia=ph(8.4, "upper edge of the cap", 0.3),
    ),
    look=dict(
        type="knob",
        style="pointer ring fluted",
        cap_color="#19191a",
        body_color="#19191a",
        skirt_dia=13.8,
        pointer_color="#e2472f",
        ribs=N,
    ),
    dims=dict(
        ring_h=ph(4.4, "silver ring", 0.3),
        ring_top_dia=ph(11.8, "silver ring where the cap begins", 0.4),
        cap_foot_dia=ph(10.6, "small lip at the foot of the cap", 0.3),
        cap_dia_low=ph(10.1, "cap over the lip", 0.2),
        flute_count=est(N, "about nine are seen on the near side", 3),
        flute_depth=est(0.35, "soft flutes that run out under the rounded top", 0.2),
        pointer_w=photo(0.7, "MK2DETAIL", "red line", 0.2),
        pointer_len=photo(3.6, "MK2DETAIL", "red line from the edge inward", 0.4),
        opening_dia=dr(16.05, "dark seat round the ring"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=turned([[0, 0], [6.9, 0], [6.9, 1.9], [6.75, 2.4], [6.35, 3.5], [5.9, 4.4], [0, 4.4]]),
                colour="#b7babc",
                metal=True,
            ),
            dict(
                rz=turned(
                    [
                        [0, 4.4],
                        [5.3, 4.4],
                        [5.3, 4.8],
                        [5.05, 5.1],
                        [4.35, 15.2],
                        [4.1, 16.0],
                        [3.3, 16.55],
                        [1.8, 16.8],
                        [0, 16.8],
                    ]
                )
            ),
        ]
        + FL
        + [dict(box=[0.7, 3.4, 0.35], at=[0, -2.3, 16.5], colour="#e2472f")],
        base="top face",
        c="photo",
        src="WALLS+KNOBS",
        tol=0.3,
    ),
    material="rubber cap (DJWORX) over a silver ring",
    colour="#19191a",
    finish="matt black rubber with soft flutes, red line on the top; ring satin silver, bright at its edge",
    detail=[
        "The flutes end below the domed top.",
        "The ring has an upright foot and then leans in up to the cap.",
        "Real units turn stiffly and do not wobble (DJWORX).",
        "On the white version the cap is grey.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "ring and dot are printed at the usual end stops", 10)),
    refs=[
        ("KNOBS", "from the side, close up"),
        ("WALLS", "outline over the rim"),
        ("MK2DETAIL", "at an angle, close up"),
        ("REAL", "eleven from above"),
    ],
    build=["Revolve the ring and the cap.", "Cut the soft flutes.", "Inlay the red line on the top."],
    unknown=["exact number of flutes"],
)
P.part(
    "nav_wheel",
    "Navigation disc",
    "button",
    dict(
        dia=photo(32.3, "REAL", "outer edge", 0.3),
        h=photo(1.4, "COVER", "heights swept on the solved cover picture: outer edge 0.9, middle 1.4", 0.4),
    ),
    look=dict(type="button", style="round metal", cap_color="#d9dadb"),
    dims=dict(
        opening_dia=dr(33.94, "seat ring"),
        inner_dia=dr(12.3, "gap round the middle button"),
        rim=photo(1.2, "REAL", "bevelled outer edge", 0.4),
    ),
    profile=dict(
        rz=turned([[6.15, 0], [16.15, 0], [16.15, 0.7], [15.9, 0.95], [15.0, 1.4], [6.4, 1.4], [6.15, 1.2], [6.15, 0]]),
        base="top face",
        c="photo",
        src="REAL+COVER",
        tol=0.5,
    ),
    material="plastic with a metal-look coat (est)",
    colour="#d9dadb",
    finish="light silver, fine satin; catches the light in a fan",
    detail=["One disc that tips four ways: UP, DOWN, BACK, FWD (manual: works like arrow keys).", "Smooth, no print on it."],
    motion=dict(kind="tip four ways", axis="z", travel_mm=est(0.5, "four switches under the disc", 0.3)),
    refs=[
        ("REAL", "from above"),
        ("MIXER", "from above, close up"),
        ("ANGLE", "at an angle"),
        ("TOP", "outline"),
        ("WHITE", "the same part on the white version"),
    ],
    build=["Flat ring with a bevelled edge."],
    unknown=["exact height"],
)
P.part(
    "nav_centre",
    "Navigation, middle button (TAB)",
    "button",
    dict(dia=dr(11.76, "middle button"), h=photo(1.4, "COVER", "level with the disc", 0.4)),
    look=dict(type="button", style="round metal", cap_color="#e4e5e6"),
    dims=dict(gap=photo(0.3, "REAL", "dark ring round it", 0.1)),
    profile=dict(
        rz=turned([[0, 0], [5.88, 0], [5.88, 1.2], [5.7, 1.4], [0, 1.4]]), base="top face", c="photo", src="REAL", tol=0.8
    ),
    material="plastic with a metal-look coat (est)",
    colour="#e4e5e6",
    finish="light silver, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("REAL", "from above"), ("TOP", "outline"), ("MIXER", "close up")],
    build=["Low round button in the middle of the disc."],
)

# ---- faders -------------------------------------------------------------------------------------------------------------------
CH0, CH1 = 2.4, 13.9
GRO = [[0.5, CH1], [0.5, 13.0], [-0.5, 13.0], [-0.5, CH1]]
P.part(
    "fader_cap",
    "Fader cap (both channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(19.8, "long side at its foot; the drawing has 19.4", 0.4),
            d=ph(9.4, "short side at its foot", 0.4),
            h=ph(CH1, "top above the faceplate", 0.3),
            color="#a6a9ac",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=ph(CH0, "gap under the cap, front photo of the crossfader", 0.4),
        top_w=photo(19.4, "REAL", "long side at the top", 0.3),
        top_d=ph(7.8, "short side at the top", 0.3),
        groove_w=ph(1.0, "groove across the top and down both ends", 0.2),
        groove_depth=est(0.9, "dark line, its floor is not visible", 0.4),
        stem_w=ph(5.8, "black foot seen under the cap", 0.6),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.9, CH0], [9.9, CH0], [9.75, 12.6], [9.6, CH1], [-9.6, CH1], [-9.75, 12.6]],
        narrow=[[-4.7, CH0], [4.7, CH0], [4.35, 8.6], [4.0, 13.2], [3.85, CH1]]
        + GRO
        + [[-3.85, CH1], [-4.0, 13.2], [-4.35, 8.6]],
        c="photo",
        src="WALLS+REAL",
        tol=0.4,
        base="top face",
    ),
    material="plastic with a metal-look coat (wear on the real unit shows white plastic under it)",
    colour="#a6a9ac",
    finish="satin silver, bright edges",
    detail=[
        "A wedge with two flat bars on top; one groove runs across the middle and down both ends.",
        "The crossfader has the same cap turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=dr(60.0, "eleven lines of the channel scale; the crossfader moves 45 mm")),
    refs=[
        ("REAL", "three caps from above"),
        ("WALLS", "wide and narrow side over the rim"),
        ("MK2TOP", "three caps from above"),
        ("RIGHT2", "side view"),
        ("ANGLE", "at an angle"),
    ],
    build=["Body that both outlines share.", "Groove across the top and the ends.", "Black foot below."],
    unknown=["lever inside"],
)
HALF = [
    [8.55, 1.9],
    [8.5, 2.4],
    [7.3, 2.95],
    [6.1, 3.7],
    [5.0, 4.8],
    [4.3, 6.2],
    [3.85, 8.0],
    [3.55, 10.2],
    [3.45, 12.7],
    [3.25, 13.0],
    [0.5, 13.0],
    [0.5, 12.0],
]
TS = [[-a, b] for a, b in HALF] + [[a, b] for a, b in reversed(HALF)]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.2, "REAL", "width at its foot", 0.4),
            d=photo(17.1, "RIGHT", "depth at its foot, end view", 0.4),
            h=photo(
                13.0,
                "RIGHT",
                "body 11.0 mm high in both end views, over a gap of 1.9; the solved MIXER picture gives 15 +-1.5",
                1.0,
            ),
            color="#a9adb0",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=photo(1.9, "RIGHT", "gap under the cap, end view", 0.6),
        ridge_w=photo(17.3, "REAL", "ridge from end to end", 0.3),
        ridge_d=photo(6.9, "RIGHT", "ridge front to rear", 0.3),
        groove_w=photo(1.0, "RIGHT", "black groove over the ridge and right down both ends", 0.2),
        ramp_r=photo(6.0, "RIGHT", "hollow ramps, about a quarter circle", 1.5),
        lip_h=photo(0.5, "RIGHT", "thin front and rear lip", 0.3),
        early_cap_w=dr(15.0, "the drawing and the manual photo show an early, smaller cap 15 x 9.9 mm"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=TS, d=17.2, turn=90, round=0.2),
            dict(box=[0.05, 1.0, 11.0], at=[8.6, 0, 1.95], colour="#0c0c0d"),
            dict(box=[0.05, 1.0, 11.0], at=[-8.6, 0, 1.95], colour="#0c0c0d"),
        ],
        base="top face",
        c="photo",
        src="RIGHT+REAL",
        tol=0.6,
    ),
    material="plastic with a metal-look coat (est)",
    colour="#a9adb0",
    finish="satin silver",
    detail=[
        "Saddle shape: a high ridge in the middle, hollow ramps to the front and to the rear.",
        "A black groove runs along the middle of the ridge and down both ends to the foot.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=dr(60.0, "eleven lines of the printed scale")),
    refs=[
        ("REAL", "from above, close up"),
        ("LEFT2", "side view of the saddle"),
        ("RIGHT2", "side view of the saddle"),
        ("MIXER", "from above"),
        ("RIGHT", "outline of the saddle straight from the end"),
    ],
    build=["Pull the saddle outline across the width.", "Groove along the ridge.", "Round the edges 0.25 mm."],
    unknown=["inside of the cap"],
)

# ---- jog wheel ----------------------------------------------------------------------------------------------------------------
P.part(
    "jog_hub",
    "Jog wheel, hub",
    "jog",
    dict(
        dia=est(30.0, "wide enough to carry the three screws; seen only blurred through the clear disc", 6),
        h=ph(2.6, "from the faceplate to the clear disc", 0.3),
    ),
    look=dict(type="jog_part"),
    dims=dict(
        neck_dia=ph(14.2, "dark neck seen under the disc", 1.0), opening_dia=est(17.0, "hole in the faceplate for the neck", 4)
    ),
    profile=dict(
        rz=turned([[0, -2], [7.1, -2], [7.1, 1.4], [15.0, 1.4], [15.0, 2.6], [0, 2.6]]),
        base="top face",
        c="est",
        src="WALLS",
        tol=1.0,
    ),
    material="metal (DJWORX: a brass wheel with a small spring lies under the plate)",
    colour="#2a2a2b",
    finish="dark, in the shade under the disc",
    light=dict(colour="#2f55ff", where="blue light shines from below into the clear disc and round its edge"),
    detail=["The wheel stands on this hub like a mushroom: the glossy faceplate goes on under the clear disc and mirrors it."],
    refs=[
        ("WALLS", "dark neck under the disc, front photo"),
        ("MK2FRONT", "faceplate goes on under the disc"),
        ("LIT", "blue light under both wheels"),
    ],
    build=["Neck and flange under the disc.", "Blue light round it."],
    unknown=["everything under the disc"],
)
P.part(
    "jog_disc",
    "Jog wheel, clear disc",
    "jog",
    dict(dia=dr(130.0, "both wheels"), h=ph(7.5, "upper edge above the faceplate", 0.3)),
    look=dict(
        type="jog_wheel",
        style="flat touch plate, clear rim",
        top_color="#1f2022",
        rim_color="#8c9294",
        hub_color="#1f2022",
        ring_count=16,
        edge="plain",
        top_surface="fine turned grooves",
        touch="capacitive",
        light="#2f55ff",
    ),
    dims=dict(
        thickness=ph(4.9, "2.6 to 7.5 above the faceplate", 0.3),
        z_bottom=ph(2.6, "lower edge", 0.3),
        rim_seen=dr(5.8, "clear ring round the black plate"),
        chamfer=est(0.3, "fine bright line at both edges", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=turned([[0, 2.6], [64.7, 2.6], [65.0, 2.9], [65.0, 7.2], [64.7, 7.5], [0, 7.5]]), alpha=0.35)],
        base="top face",
        c="photo",
        src="TOP+WALLS",
        tol=0.3,
    ),
    material="clear acrylic (Digital DJ Tips)",
    colour="#9aa1a4",
    finish="polished, bright lines along its edges",
    light=dict(colour="#2f55ff", where="edge glows blue; red while the plate is touched was seen in one photo"),
    detail=["Used for pitch bend: only the black plate senses the hand (DJWORX).", "Smooth edge without finger scoops."],
    motion=dict(kind="rotate", axis="z", range_deg=None, brake="torque wheel in the end wall"),
    refs=[
        ("TOP", "outline"),
        ("WALLS", "side view, front and rear"),
        ("MK2FRONT", "edge close up"),
        ("REAL", "both from above"),
        ("JOG", "edge lit"),
    ],
    build=["Clear disc with fine polished edges."],
    unknown=["inside of the disc under the plate"],
)
GR = [28.45 + 1.903 * i for i in range(16)]
gro = [q for r in reversed(GR) for q in ([r + 0.3, 0.6], [r, 0.42], [r - 0.3, 0.6])]
P.part(
    "jog_plate",
    "Jog wheel, black touch plate",
    "jog",
    dict(dia=dr(118.4, "both wheels"), h=ph(0.6, "7.5 to 8.1 above the faceplate", 0.3)),
    look=dict(type="jog_part"),
    dims=dict(
        groove_count=dr(16, "rings in the drawing"),
        groove_pitch=dr(1.903, "mean of 15 steps"),
        first_groove_r=dr(28.45, "innermost ring"),
        last_groove_r=dr(57.0, "outermost ring"),
        groove_depth=est(0.18, "fine turned groove", 0.12),
    ),
    profile=dict(
        rz=turned([[0, 0], [59.0, 0], [59.2, 0.2], [59.2, 0.45], [59.0, 0.6]] + gro + [[0, 0.6]]),
        base="upper face of the clear disc",
        c="photo",
        src="TOP+JOG",
        tol=0.3,
    ),
    material="metal (DJWORX: the metal part of the platter senses the touch)",
    colour="#1f2022",
    finish="matt black, fine turned grooves in the outer part, smooth middle",
    detail=[
        "The grooves only show in raking light; from straight above the plate looks plain.",
        "On the white version it is cream white.",
    ],
    refs=[
        ("JOG", "grooves in raking light"),
        ("TOP", "rings drawn"),
        ("REAL", "both from above"),
        ("WHITE", "white plate"),
        ("WALLS", "thin dark line over the disc"),
    ],
    build=["Thin turned plate.", "Sixteen fine grooves.", "Three screws at r 13.7."],
    unknown=["exact groove section"],
)
P.part(
    "torque_wheel",
    "Jog torque wheel",
    "wheel",
    dict(
        dia=photo(21.0, "LEFT", "chord 18.3 mm and 5.4 mm of its height seen under the silver edge, both ends alike", 1.0),
        h=photo(3.0, "END", "width of its rim", 1.0),
    ),
    look=dict(type="wheel", style="knurled"),
    dims=dict(
        knurl_pitch=photo(0.7, "LEFT", "fine teeth on the rim", 0.3),
        hole_dia=est(11.0, "a dark spot at the level of the silver edge in one photo", 4),
    ),
    profile=dict(
        kind="solids", solids=[dict(cyl=[21.0, 3.0], bevel=0.3)], base="its inner face", c="photo", src="LEFT+RIGHT", tol=1.0
    ),
    material="metal or white plastic (it looks light grey in every photo)",
    colour="#c9cac8",
    finish="light grey, satin face with a finely knurled rim",
    detail=[
        "Its lower part shows under the edge of the silver side; you turn it with a finger from below.",
        "Printed on the faceplate above it: JOG TORQ ADJ.",
    ],
    motion=dict(kind="rotate", axis="x", range_deg=None),
    refs=[("LEFT", "straight on"), ("RIGHT", "straight on"), ("END", "at an angle, close up"), ("RIGHT2", "from above")],
    build=["Flat disc with a knurled rim, face outward."],
    unknown=["how thick it is behind the silver side"],
)

# ---- front and rear wall ----------------------------------------------------------------------------------------------------------
hexa = lambda r: [
    [round(r * math.cos(math.radians(60 * i + 30)), 2), round(r * math.sin(math.radians(60 * i + 30)), 2)] for i in range(6)
]
P.part(
    "panel_knob",
    "Small knob in the front wall",
    "knob",
    dict(dia=ph(8.0, "three alike", 0.4), protrude=photo(4.0, "MK2FRONT", "tip from the front wall", 1.2)),
    look=dict(type="knob", style="pointer knurled", cap_color="#19191a", body_color="#141415"),
    dims=dict(
        opening_dia=photo(10.6, "MK2FRONT", "dark hole round the knob", 0.6),
        line_w=photo(0.7, "MK2FRONT", "cut pointer line", 0.2),
        line_len=photo(2.8, "MK2FRONT", "pointer line from the edge inward", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[10.6, 0.05], colour="#040405"),
            dict(rz=turned([[0, 0], [4.0, 0], [4.0, 3.6], [3.7, 4.0], [0, 4.0]])),
            dict(box=[0.7, 2.8, 1], at=[0, -2.6, 3.6], cut=True),
        ],
        base="front wall",
        c="photo",
        src="MK2FRONT+WALLS",
        tol=0.6,
    ),
    material="black plastic",
    colour="#19191a",
    finish="matt black, fine knurl, a cut line as pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot", 10)),
    refs=[
        ("MK2FRONT", "two close up (MKII, same part)"),
        ("FRONTL", "MIC LEVEL"),
        ("FRONT2", "all three"),
        ("WALLS", "three, early unit with other places"),
    ],
    build=["Short knurled cylinder in a larger round hole.", "Cut line on its face."],
    unknown=["number of teeth"],
)
P.part(
    "jack_front",
    "6.35 mm jack in the front wall",
    "socket",
    dict(dia=ph(9.4, "threaded bush", 0.4), protrude=photo(2.5, "MK2FRONT", "bush beyond the wall", 1.0)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=est(6.5, "bore of such a jack", 0.2), opening_dia=ph(10.9, "hole in the wall", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[10.9, 0.05], colour="#040405"),
            dict(rz=turned([[3.25, 0], [4.7, 0], [4.7, 2.1], [4.3, 2.5], [3.25, 2.5], [3.25, 0]])),
            dict(cyl=[6.5, 0.1], colour="#030303"),
        ],
        base="front wall",
        c="photo",
        src="WALLS+MK2FRONT",
        tol=0.6,
    ),
    material="nickel-plated metal",
    colour="#b7b7b2",
    finish="bright metal, threaded, dark bore",
    standard="jack-6.35-panel",
    detail=["The threaded bush stands in a slightly larger hole, without a nut."],
    refs=[("FRONTL", "MIC IN"), ("MK2FRONT", "PHONES, close up (MKII)"), ("WALLS", "both straight on"), ("FRONT2", "both")],
    build=["Threaded bush with a 6.35 mm bore in a round hole."],
)
P.part(
    "jack_rear",
    "6.35 mm jack with nut (MASTER OUT 1)",
    "socket",
    dict(dia=ph(14.0, "nut from corner to corner", 0.5), protrude=photo(6.4, "MIXER", "bush beyond the rear panel", 1.5)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        hole_dia=est(6.5, "bore of such a jack", 0.2),
        bush_dia=photo(9.4, "REARL", "threaded bush", 0.5),
        nut_h=est(2.2, "usual nut", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=hexa(7.0), h=2.2),
            dict(rz=turned([[3.25, 0], [4.7, 0], [4.7, 6.0], [4.3, 6.4], [3.25, 6.4], [3.25, 0]])),
            dict(cyl=[6.5, 0.3], colour="#030303"),
        ],
        base="rear panel",
        c="photo",
        src="WALLS+REARL",
        tol=0.8,
    ),
    material="nickel-plated metal",
    colour="#b7b5ad",
    finish="bright metal, dark bore",
    standard="jack-6.35-panel",
    refs=[
        ("REARL", "both at an angle"),
        ("WALLS", "both straight on"),
        ("REARA", "both"),
        ("MIXER", "both from above, beyond the edge"),
    ],
    build=["Hexagon nut, threaded bush with a 6.35 mm bore."],
    unknown=["thread pitch"],
)


def rca(id, name, colour, what):
    P.part(
        id,
        name,
        "socket",
        dict(dia=ph(10.6, "black sleeve", 0.4), protrude=photo(5.2, "STRAIGHT", "end of the socket from the rear panel", 1.0)),
        look=dict(type="socket", style=what),
        dims=dict(
            barrel_dia=photo(8.3, "REARR", "bright end ring", 0.3),
            hole_dia=est(3.4, "usual middle contact", 0.3),
            pitch=ph(14.0, "to the other socket of the pair", 0.2),
            sleeve_h=photo(3.0, "REARR", "black sleeve", 1.0),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=turned([[4.1, 0], [5.3, 0], [5.1, 3.0], [4.1, 3.0], [4.1, 0]]), colour="#141415"),
                dict(
                    rz=turned([[3.2, 0], [4.15, 0], [4.15, 4.8], [3.9, 5.2], [3.2, 5.2], [3.2, 0]]), colour="#d0cec8", metal=True
                ),
                dict(rz=turned([[1.7, 0], [3.2, 0], [3.2, 5.0], [1.7, 5.0], [1.7, 0]]), colour=colour),
                dict(rz=turned([[0, 0], [1.7, 0], [1.7, 2.5], [0, 2.5]]), colour="#8a6a2a"),
            ],
            base="rear panel",
            c="photo",
            src="REARR+STRAIGHT",
            tol=0.8,
        ),
        material="nickel-plated barrel, plastic insert, brass contact, black plastic sleeve",
        colour=f"{colour} insert, #d0cec8 barrel",
        finish="bright nickel ring",
        standard="rca-panel-jack",
        refs=[("REARR", "MASTER OUT 2, close up"), ("REARL", "INPUT, close up"), ("WALLS", "straight on"), ("REARA", "all four")],
        build=["Black sleeve.", "Nickel barrel.", "Coloured insert with a brass contact."],
    )


rca("rca_red", "RCA socket, red (right channel)", "#c0302c", "rca_red")
rca("rca_white", "RCA socket, white (left channel)", "#e4e2dc", "rca_white")
P.part(
    "level_knob",
    "Input LEVEL knob",
    "knob",
    dict(
        dia=photo(10.9, "STRAIGHT", "seen from above beyond the edge", 0.4),
        protrude=photo(11.0, "STRAIGHT", "tip from the rear panel", 1.0),
        top_dia=photo(9.6, "STRAIGHT", "tip", 0.5),
    ),
    look=dict(type="knob", style="fluted", cap_color="#171718", body_color="#171718"),
    dims=dict(
        out_of_case=photo(10.4, "STRAIGHT", "beyond the silver rear wall", 0.6),
        flute_count=est(N, "looks like the caps on the top", 4),
    ),
    profile=dict(
        rz=turned([[0, 0], [5.45, 0], [5.45, 0.6], [5.2, 1.0], [4.85, 9.6], [4.5, 10.6], [3.6, 11.0], [0, 11.0]]),
        base="rear panel",
        c="photo",
        src="STRAIGHT+REARL",
        tol=0.5,
    ),
    material="rubber (est, looks like the knobs on the top)",
    colour="#171718",
    finish="matt black, soft flutes, black pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot", 10)),
    refs=[
        ("REARL", "at an angle"),
        ("STRAIGHT", "beyond the rear edge"),
        ("MIXER", "beyond the rear edge"),
        ("WALLS", "from the tip"),
    ],
    build=["Revolve the outline.", "Soft flutes."],
)
P.part(
    "ground_screw",
    "Ground screw",
    "terminal",
    dict(dia=photo(6.0, "REARL", "head", 0.4), protrude=est(3.4, "head and washer", 1.0)),
    look=dict(type="socket", style="ground"),
    dims=dict(cross_w=photo(3.2, "REARL", "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[7.2, 0.6], colour="#c9c7c0", metal=True)]
        + [dict(rz=turned([[0, 0.6], [3.0, 0.6], [3.0, 2.4], [2.5, 3.1], [1.7, 3.4], [0, 3.4]]))]
        + [dict(box=[a, b, 2], at=[0, 0, 2.2], cut=True) for a, b in ((3.2, 0.9), (0.9, 3.2))],
        base="rear panel",
        c="photo",
        src="REARL",
        tol=0.6,
    ),
    material="nickel-plated steel",
    colour="#c4c1b8",
    finish="bright metal",
    refs=[("REARL", "beside the word GND"), ("REARA", "same"), ("WALLS", "straight on")],
    build=["Washer and pan head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "slide_switch",
    "Slide switch (THRU, POWER)",
    "switch",
    dict(
        w=ph(6.8, "opening of the power switch", 0.4),
        d=ph(3.1, "opening of the power switch", 0.3),
        protrude=photo(1.6, "REARR", "black lever", 0.8),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(lever_w=photo(2.4, "REARR", "black lever", 0.6)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.8, 3.1, 0.05], r=0.3, colour="#030304"), dict(box=[2.4, 2.5, 1.6], r=0.2, bevel=0.2)],
        base="rear panel",
        c="photo",
        src="REARR+WALLS",
        tol=0.6,
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "POWER has three places: ADAPTOR, OFF, USB. THRU has two: PC and THRU ON.",
        "The opening of the THRU switch was taken as large as that of the POWER switch.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(4.0, "usual small slide switch", 1.0)),
    refs=[("REARR", "POWER switch"), ("REARL", "THRU switch"), ("WALLS", "both straight on")],
    build=["Dark opening with a small lever."],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(
        w=ph(3.0, "slot stands upright", 0.4),
        hgt=ph(7.0, "slot", 0.4),
        protrude=est(0.05, "an opening in the panel", 0.05),
        recess=est(4.0, "usual depth of such a slot", 2),
    ),
    look=dict(type="socket", style="kensington"),
    profile=dict(kind="solids", solids=[dict(box=[3.0, 7.0, 0.05], r=0.8)], base="rear panel", c="photo", src="REARL", tol=0.5),
    material="opening in the panel",
    colour="#030304",
    finish="dark",
    standard="kensington-slot",
    refs=[("REARL", "beside the padlock sign"), ("REARA", "same")],
    build=["Upright rounded slot cut through the panel."],
)
P.part(
    "trimmer",
    "Touch sensor trimmer",
    "knob",
    dict(
        dia=photo(6.4, "REARR", "cream disc, two alike", 0.4),
        protrude=est(0.2, "recessed pot (DJWORX), its face about level with the panel", 0.6),
    ),
    look=dict(type="knob", style="screwdriver", cap_color="#cfcbbd", body_color="#cfcbbd"),
    dims=dict(
        cross_w=photo(3.6, "REARR", "cross for a screwdriver", 0.5), seat_dia=photo(7.2, "REARR", "dark hole round it", 0.5)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.2, 0.05], colour="#030304"),
            dict(cyl=[6.4, 0.2], bevel=0.05),
            dict(box=[3.6, 0.9, 0.05], at=[0, 0, 0.18], colour="#4b4940"),
            dict(box=[0.9, 3.6, 0.05], at=[0, 0, 0.18], colour="#4b4940"),
        ],
        base="rear panel",
        c="photo",
        src="REARR+POTS",
        tol=0.6,
    ),
    material="plastic",
    colour="#cfcbbd",
    finish="cream white, a cross cut for a screwdriver, fine teeth round the edge",
    motion=dict(
        kind="rotate with a screwdriver", axis="y", range_deg=est(270, "MIN and MAX are printed below, left and right", 20)
    ),
    refs=[("POTS", "both, close up"), ("REARR", "both"), ("REARA", "both")],
    build=["Small disc in a round hole.", "Cross-shaped cut."],
    unknown=["exact depth"],
)
P.part(
    "dc_jack",
    "DC socket",
    "socket",
    dict(
        w=ph(8.7, "face of the socket", 0.3),
        hgt=ph(10.2, "face of the socket", 0.3),
        protrude=est(0.4, "almost level with the panel", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=photo(5.8, "REARR", "bore", 0.4), pin_dia=est(2.1, "usual pin (shared part dc_jack_pcb_5_5x2_1)", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.7, 10.2, 8.4], at=[0, 0, -8], r=0.5, bevel=0.2),
            dict(cyl=[5.8, 9], at=[0, -0.5, -7.2], cut=True),
            dict(cyl=[2.1, 6.4], at=[0, -0.5, -7.2], bevel=0.5, colour="#c9cbcd", metal=True),
        ],
        base="rear panel",
        c="photo",
        src="REARR+WALLS",
        tol=0.4,
    ),
    material="black plastic, metal pin",
    colour="#151517",
    finish="satin black",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[("REARR", "close up"), ("WALLS", "straight on"), ("REARA", "same")],
    build=["Black block with a round bore and a pin."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(11.6, "metal shell", 0.3), hgt=ph(10.8, "metal shell", 0.3), protrude=est(0.6, "its face stands a trace out", 0.6)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(shell_t=est(0.4, "sheet of such a socket", 0.1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[11.6, 10.8, 8.6], at=[0, 0, -8], r=0.4, bevel=0.2),
            dict(box=[8.45, 7.78, 9], at=[0, 0, -7.4], r=0.4, cut=True),
            dict(box=[5.6, 3.18, 7.4], at=[0, -0.8, -7.6], colour="#101012"),
        ],
        base="rear panel",
        c="photo",
        src="WALLS+REARR",
        tol=0.4,
    ),
    material="metal shell, black tongue",
    colour="#c9c8c6",
    finish="light grey metal face",
    standard="usb-b-receptacle",
    refs=[("WALLS", "straight on"), ("REARR", "beside the POWER switch"), ("REARA", "same")],
    build=["Shared USB-B socket."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=photo(26.0, "REARL", "white sticker", 0.8),
        hgt=photo(7.4, "REARL", "white sticker", 0.6),
        protrude=est(0.1, "sticker", 0.05),
    ),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(box=[26.0, 7.4, 0.1], r=0.3)], base="rear panel", c="photo", src="REARL", tol=0.6),
    material="film sticker",
    colour="#e4e3df",
    finish="white",
    detail=[
        "Leave it blank or use an invented number: never copy the number of a real unit.",
        "It lies in the lower part of a printed frame; above it two printed lines in a black field.",
    ],
    refs=[("REARL", "in its frame"), ("REARA", "same")],
    build=["Thin white label in the printed frame."],
)

# ---- 4. places: case ---------------------------------------------------------------------------------------------------------
MX, MY = W / 2, D / 2
P.place("case_shell", "case", MX, MY, ph(SB, "lower edge of the silver sides", 0.2))
P.place("lower_case", "lower_case", ph(tcx, "middle", 0.3), ph(tcy, "middle", 0.8), FOOT, parent="case")
P.place(
    "service_door",
    "service_door",
    ph((DX0 + DX1) / 2, "middle", 1.0, "MK2BOTTOM"),
    ph((DY0 + DY1) / 2, "middle", 1.5, "MK2BOTTOM"),
    FOOT,
    parent="lower_case",
)
P.place(
    "rear_panel",
    "rear_panel",
    ph(xm, "middle", 0.4),
    ph(WALL_R + 1.0, "back of the sheet", 0.6),
    ph(zc, "middle", 0.3),
    face="rear",
    parent="case",
)
for n, y0, y1 in (("rear", WY0, SEAM - 0.3), ("front", SEAM + 0.3, WY1)):
    P.place(
        f"faceplate_{n}",
        f"faceplate_{n}",
        dr((WX0 + WX1) / 2, "middle"),
        dr(round((y0 + y1) / 2, 2), "middle"),
        ph(HL - 1.2, "on the silver case", 0.3),
        parent="case",
    )
for n, x, y, rot in (
    ("rear_left", 10.4, 10.4, 0),
    ("rear_right", WL - 10.4, 10.4, 90),
    ("front_right", WL - 10.4, DL - 10.4, 180),
    ("front_left", 10.4, DL - 10.4, 270),
):
    P.place(
        "corner_bumper",
        f"bumper_{n}",
        dr(x, "middle of the piece"),
        dr(y, "middle of the piece"),
        ph(17.2, "its lower edge", 0.3),
        rot=rot,
        parent="case",
    )
for i, (x, y) in enumerate(((33.5, 256.5), (376.0, 254.5), (31.0, 15.0), (383.0, 15.0))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        ph(x, "mean of the wall photo and the picture from below", 4.0, "WALLS+MK2BOTTOM"),
        ph(y, "picture from below", 4.0, "MK2BOTTOM"),
        0,
        parent="lower_case",
    )
for i, (x, y) in enumerate(((46.9, 258.2), (386.3, 257.6), (155.0, 229.5), (257.5, 229.2), (155.0, 149.0), (257.4, 148.6))):
    P.place(
        "panel_screw",
        f"bottom_screw_{i + 1}",
        ph(x, "read on a MKII", 1.0, "MK2BOTTOM"),
        ph(y, "read on a MKII", 1.5, "MK2BOTTOM"),
        FOOT,
        face="bottom",
        rot=(23 * i * i) % 90,
        parent="lower_case" if i < 2 else "service_door",
    )
for i, (x, z) in enumerate(((384.7, 28.0), (265.3, 29.9), (145.7, 29.9), (26.3, 28.0))):
    P.place(
        "case_screw",
        f"rear.case_screw_{i + 1}",
        ph(x, "silver rear wall", 0.4),
        dr(SI, "silver rear wall"),
        ph(z, "silver rear wall", 0.4),
        face="rear",
        rot=(17 * i * i) % 90,
        parent="case",
    )
for n, x in (("left", SI), ("right", WL - SI)):
    for i, y in enumerate((49.2, 214.6)):
        P.place(
            "case_screw",
            f"{n}.case_screw_{i + 1}",
            dr(x, "silver end wall"),
            photo(y, "LEFT+RIGHT", "mean of both ends, 0.4 apart", 0.6),
            photo(25.6, "LEFT+RIGHT", "7.1 mm over the lower edge", 0.6),
            face=n,
            rot=(29 * (i + 1)) % 90,
            parent="case",
        )
    P.place(
        "torque_wheel",
        f"{n}.torque_wheel",
        photo(
            9.4 if n == "left" else WL - 9.4,
            "LEFT2+RIGHT2",
            "inner face; the wheel stands about 5 mm behind the silver side",
            1.5,
        ),
        photo(172.7, "LEFT+RIGHT", "172.4 and 173.4, level with the jog axis", 0.7),
        photo(23.6, "LEFT+RIGHT", "axis, from the arc that shows", 0.8),
        face=n,
        parent="lower_case",
    )
for i, (x, z) in enumerate(((358.1, 23.8), (205.0, 11.7), (160.5, 23.8), (91.2, 11.5), (31.3, 15.2))):
    P.place(
        "panel_screw",
        f"rear.panel_screw_{i + 1}",
        ph(x, "black rear panel", 0.4),
        ph(WALL_R, "black rear panel", 0.6),
        ph(z, "black rear panel", 0.4),
        face="rear",
        rot=(31 * i * i) % 90,
        parent="rear_panel",
    )

# ---- places: decks --------------------------------------------------------------------------------------------------------------
KEYS = (
    ("keylock", "Key lock; with SHIFT quartz", "KEY LOCK", "QUARTZ"),
    ("autotempo", "Auto tempo; with SHIFT beat sync", "AUTO TEMPO", "SYNC"),
    ("cue1", "Cue point 1 / loop in", "CUE 1 / IN", "CLEAR"),
    ("cue2", "Cue point 2 / loop in", "CUE 2 / IN", "CLEAR"),
    ("cue3", "Cue point 3 / loop in", "CUE 3 / IN", "CLEAR"),
    ("out1", "Loop out 1", "OUT 1 / LOOP", "CLEAR"),
    ("out2", "Loop out 2", "OUT 2 / LOOP", "CLEAR"),
    ("out3", "Loop out 3", "OUT 3 / LOOP", "CLEAR"),
    ("scratch", "Scratch mode of the jog wheel", "SCRATCH", None),
    ("shift", "Shift", "SHIFT", None),
    ("censor", "Censor; with SHIFT reverse", "CENSOR", "REVERSE"),
    ("autoloop", "Auto loop", "AUTO LOOP", None),
    ("half", "Half loop length; with SHIFT previous track", "HALF", None),
    ("double", "Double loop length; with SHIFT next track", "DOUBLE", None),
)
SLOT_T = {"A": (24.64, 24.68), "B": (386.79, 386.92)}
for c, sec in (("A", "deck_left"), ("B", "deck_right")):
    for f, name, word, sub in KEYS:
        P.put(
            "key_small",
            f"{sec}.{f}",
            T[f"{c}_{f}"],
            sec,
            name,
            label=word,
            sublabel=sub,
            **(
                {
                    "light": {
                        "cue1": "#ff4a3a",
                        "cue2": "#ff9a2e",
                        "cue3": "#3f6bff",
                        "out1": "#ff4a3a",
                        "out2": "#ff9a2e",
                        "out3": "#46d35a",
                    }[f]
                }
                if f[:3] in ("cue", "out")
                else {}
            ),
        )
    for f, name in (("up", "Pitch shift up"), ("dn", "Pitch shift down")):
        P.put("key_pitch", f"{sec}.pitch_{f}", T[f"p_{c}_{f}"], sec, name, label="PITCH SHIFT")
    for f, name, light in (
        ("l1", "Lamp: pitch range up", "#e8322a"),
        ("l2", "Lamp: pitch range down", "#e8322a"),
        ("l0", "Lamp: tempo at 0", "#4fd06a"),
    ):
        P.put("led_dot", f"{sec}.lamp_{f}", T[f"{c}_{f}"], sec, name, light=light)
    x = dr(SLOT_T[c][0], "slot")
    P.put(
        "tempo_cap",
        f"{sec}.tempo",
        (x, dr(61.2, "middle of its travel")),
        sec,
        "Tempo slider, 6 percent up or down",
        slot=dict(
            x=x,
            y0=photo(25.3, "REAL", "slot; 28.2 in the drawing", 0.3),
            y1=photo(96.3, "REAL", "slot; 94.2 in the drawing", 0.3),
            w=dr(3.06, "slot"),
        ),
    )
    P.put("key_big", f"{sec}.cue", T[f"{c}_cue"], sec, "Cue", cap_text="CUE", light="#4f7dff")
    P.put("key_big", f"{sec}.play", T[f"{c}_play"], sec, "Play / pause", cap_icon="play_pause", light="#4f7dff")
    jx, jy = T[f"{c}_jog"].x, T[f"{c}_jog"].y
    P.put("jog_disc", f"{sec}.jog", T[f"{c}_jog"], sec, "Jog wheel: plate for scratching, clear rim for pitch bend")
    P.place("jog_hub", f"{sec}.jog_hub", jx, jy, H, parent=f"faceplate_front")
    P.place("jog_plate", f"{sec}.jog_plate", jx, jy, ph(HL + 7.5, "upper face of the clear disc", 0.3), parent=f"{sec}.jog")
    for i, a in enumerate((-64, 56, 176)):
        P.place(
            "jog_screw",
            f"{sec}.jog_screw_{i + 1}",
            photo(
                float(jx) + 13.7 * math.sin(math.radians(a)),
                "REAL",
                "on a circle of r 13.7, 120 degrees apart; the wheel turns, so the angle is free",
                0.5,
            ),
            photo(float(jy) - 13.7 * math.cos(math.radians(a)), "REAL", "on a circle of r 13.7, 120 degrees apart", 0.5),
            est(HL + 7.9, "head stands on the plate, sunk a little", 0.4),
            face="top",
            rot=(37 * (i + 1) ** 2) % 90,
            parent=f"{sec}.jog",
        )
# ---- places: mixer ------------------------------------------------------------------------------------------------------------
for f, id, name, word in (
    ("k_A_trim", "trim_1", "Trim, channel A", "TRIM"),
    ("k_A_high", "high_1", "High, channel A", "HIGH"),
    ("k_A_mid", "mid_1", "Mid, channel A", "MID"),
    ("k_A_low", "low_1", "Low, channel A", "LOW"),
    ("k_master", "master", "Master level", "MASTER LEVEL"),
    ("k_monsel", "monitor_select", "Headphones: master or cue", "MONITOR SELECT"),
    ("k_monlev", "monitor_level", "Headphones level", "MONITOR LEVEL"),
    ("k_B_high", "high_2", "High, channel B", "HIGH"),
    ("k_B_mid", "mid_2", "Mid, channel B", "MID"),
    ("k_B_low", "low_2", "Low, channel B", "LOW"),
    ("k_B_trim", "trim_2", "Trim, channel B", "TRIM"),
):
    P.put("knob", f"mixer.{id}", T[f], "mixer", name, label=word)
for f, name, word, sub in (
    ("crates", "Crates panel", "CRATES", None),
    ("files", "Files panel", "FILES", None),
    ("browse", "Browse panel", "BROWSE", None),
    ("pfl_a", "Headphone cue A; with SCROLL load A", "PFL A", "LOAD A"),
    ("scroll", "Scroll the library with the jog wheels", "SCROLL", None),
    ("pfl_b", "Headphone cue B; with SCROLL load B", "PFL B", "LOAD B"),
):
    P.put(
        "key_small",
        f"mixer.{f}",
        T[f],
        "mixer",
        name,
        label=word,
        sublabel=sub,
        **(dict(light="#ffb43a") if sub or f == "scroll" else {}),
    )
P.put("nav_wheel", "mixer.nav", T["wheel"], "mixer", "Navigation: tips up, down, back, forward", label="UP", sublabel="DOWN")
P.put(
    "nav_centre",
    "mixer.nav_tab",
    T["wheel_c"],
    "mixer",
    "Navigation: press for the next panel",
    label="TAB",
    stands_in="navigation disc",
)
for f, id, name, word in (
    ("l_power", "power_lamp", "Lamp: power", "POWER"),
    ("l_data", "data_lamp", "Lamp: data", "DATA"),
    ("l_thru", "thru_lamp", "Lamp: THRU is on", "THRU"),
):
    P.put("led_dot", f"mixer.{id}", T[f], "mixer", name, label=word, light="#e8322a")
for c, ch, x in (("A", 1, 175.70), ("B", 2, 235.73)):
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        (dr(x, "slot"), dr(180.2, "middle of its travel")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(
            x=dr(x, "slot"),
            y0=photo(144.1, "REAL", "slot; 146.8 in the drawing", 0.3),
            y1=photo(216.6, "MK2TOP", "slot; its end is under the caps on the real unit; 213.6 in the drawing", 0.5),
            w=dr(2.98, "slot"),
        ),
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (dr(205.7, "middle"), dr(248.28, "slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(
        y=dr(248.28, "slot"),
        x0=photo(176.9, "REAL", "slot; 177.8 in the drawing", 0.3),
        x1=photo(234.7, "REAL", "slot; 233.6 in the drawing", 0.3),
        w=dr(3.24, "slot"),
    ),
)
P.put(
    "meter",
    "mixer.level_meter",
    (photo(205.45, "REAL", "middle of both columns", 0.2), photo(179.8, "REAL", "middle of twelve windows", 0.2)),
    "mixer",
    "Level meter, left and right",
    leds=dict(
        count=12,
        pitch=6.4,
        y0=144.6,
        columns=[201.45, 209.45],
        w=1.9,
        d=3.7,
        colors=["#e8503c"] * 3 + ["#4fc46e"] * 9,
        shape="rect",
    ),
)

# ---- places: walls -------------------------------------------------------------------------------------------------------------
FW = dict(face="front", face_y=WALL_F)
FZ = ph(11.2, "all five on one line", 0.3)
P.put(
    "jack_front",
    "front.mic",
    (ph(35.8, "front photo, same on real units", 0.5), FZ),
    "front",
    "Microphone in, 6.35 mm",
    named_on_top="MIC IN",
    **FW,
)
P.put(
    "panel_knob",
    "front.mic_level",
    (ph(75.2, "front photo, same on real units", 0.5), FZ),
    "front",
    "Microphone level",
    named_on_top="MIC LEVEL",
    **FW,
)
P.put(
    "panel_knob",
    "front.cf_curve",
    (photo(282.6, "REAL", "under its printed arrow; the early unit has it at 317", 1.0), FZ),
    "front",
    "Crossfader curve",
    named_on_top="C.F.CURVE",
    **FW,
)
P.put(
    "panel_knob",
    "front.if_curve",
    (photo(325.7, "REAL", "under its printed arrow; the early unit has it at 347", 1.0), FZ),
    "front",
    "Input fader curve",
    named_on_top="I.F.CURVE",
    **FW,
)
P.put(
    "jack_front",
    "front.phones",
    (ph(375.6, "front photo, same on real units", 0.5), FZ),
    "front",
    "Headphones, 6.35 mm",
    named_on_top="PHONES",
    **FW,
)
RY = dict(face="rear", face_y=WALL_R)
rp = lambda x, z, t=0.4: (ph(x, "rear photo", t), ph(z, "rear photo", t))
P.put("rca_red", "rear.input_r", rp(365.0, 15.8), "rear", "Aux input, right", label="INPUT", **RY)
P.put("rca_white", "rear.input_l", rp(351.0, 15.8), "rear", "Aux input, left", label="INPUT", sublabel="THRU", **RY)
P.put("level_knob", "rear.input_level", rp(333.1, 15.6), "rear", "Aux input level", label="LEVEL", **RY)
P.put("ground_screw", "rear.ground", rp(319.8, 10.7), "rear", "Ground screw", label="GND", **RY)
P.put(
    "slide_switch",
    "rear.thru",
    (photo(284.6, "REARL", "production unit", 1.0), photo(14.6, "REARL", "production unit", 1.0)),
    "rear",
    "PC or THRU: sends aux and microphone straight to the master out",
    label="THRU ON",
    sublabel="PC",
    **RY,
)
P.put(
    "lock_slot",
    "rear.lock",
    (photo(265.2, "REARL", "production unit", 0.8), photo(17.5, "REARL", "production unit", 0.8)),
    "rear",
    "Security lock slot",
    **RY,
)
P.put(
    "serial_label",
    "rear.serial",
    (photo(245.8, "REARL", "in its printed frame", 0.8), photo(12.6, "REARL", "in its printed frame", 0.8)),
    "rear",
    "Serial number label",
    **RY,
)
P.put("jack_rear", "rear.master1_a", rp(217.7, 15.9), "rear", "Master out 1, first channel", label="MASTER OUT 1", **RY)
P.put(
    "jack_rear", "rear.master1_b", rp(193.1, 16.1), "rear", "Master out 1, second channel", label="MASTER OUT 1", rot_deg=12, **RY
)
P.put("rca_red", "rear.master2_r", rp(167.6, 15.8), "rear", "Master out 2, right", label="MASTER OUT 2", **RY)
P.put("rca_white", "rear.master2_l", rp(153.6, 15.8), "rear", "Master out 2, left", label="MASTER OUT 2", **RY)
P.put("trimmer", "rear.touch_a", rp(118.2, 14.3), "rear", "Touch sensor level, one jog wheel", label="TOUCH SENSOR LEVEL", **RY)
P.put("trimmer", "rear.touch_b", rp(104.4, 14.3), "rear", "Touch sensor level, other jog wheel", label="TOUCH SENSOR LEVEL", **RY)
P.put("dc_jack", "rear.dc", rp(76.4, 15.7), "rear", "DC 9 V in", label="ADAPTOR", sublabel="DC 9V 500mA", **RY)
P.put(
    "slide_switch", "rear.power", rp(61.6, 12.0), "rear", "Power switch: adaptor, off, USB", label="POWER", sublabel="OFF", **RY
)
P.put("usb_b", "rear.usb", rp(46.4, 14.9), "rear", "USB", label="USB", sublabel="(DC5V-150mA)", **RY)

# ---- 5. printing on the top: read on the real unit (REAL) ------------------------------------------------------------------------
AFM = dict(
    zip(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        (
            667,
            667,
            722,
            722,
            667,
            611,
            778,
            722,
            278,
            500,
            667,
            556,
            833,
            722,
            778,
            667,
            778,
            722,
            667,
            611,
            722,
            667,
            944,
            667,
            667,
            611,
        ),
    )
)
AFM.update({" ": 278, "/": 278, ".": 278, "-": 333, "+": 584, "%": 889, "(": 333, ")": 333})
wide = lambda text, cap: sum(AFM.get(ch, 556) for ch in text) / 718 * cap
CAP = 2.2


def say(text, x, base, cap=CAP, color=WHITE, w=None, src="REAL", **k):
    """x = middle, base = y of the foot of the letters"""
    w = w or wide(text, cap)
    P.print(
        "printed_text",
        [round(x - w / 2, 2), round(base - cap, 2), round(x + w / 2, 2), round(base, 2)],
        src,
        text=text,
        size_mm=cap,
        text_size=round(cap / 0.718, 2),
        color=color,
        **k,
    )


def skip(x, y, left):
    """grey bar with the sign of the previous or the next track"""
    P.print(
        "printed_fill",
        [round(x - 7.5, 2), round(y - 1.75, 2), round(x + 7.5, 2), round(y + 1.75, 2)],
        "REAL",
        color=BAR,
        corner_r=0.3,
        shape="upper corners square, lower corners cut a little",
    )
    k = -1 if left else 1
    q = [
        [[x - k * 1.9, y - 0.85], [x - k * 1.9, y + 0.85], [x - k * 0.1, y]],
        [[x - k * 0.1, y - 0.85], [x - k * 0.1, y + 0.85], [x + k * 1.7, y]],
        [[x + k * 1.7, y - 0.85], [x + k * 2.0, y - 0.85], [x + k * 2.0, y + 0.85], [x + k * 1.7, y + 0.85]],
    ]
    for part in q:
        o = [[round(a, 2), round(b, 2)] for a, b in part]
        P.print(
            "printed_icon",
            [min(a for a, _ in o), min(b for _, b in o), max(a for a, _ in o), max(b for _, b in o)],
            "REAL",
            icon="previous track" if left else "next track",
            outline=o,
            color=INK,
        )


def bar(text, x, y, w=15.0, d=3.5, icon=None):
    P.print(
        "printed_box",
        [round(x - w / 2, 2), round(y - d / 2, 2), round(x + w / 2, 2), round(y + d / 2, 2)],
        "REAL",
        text=text or icon,
        text_color=INK,
        color=BAR,
        corner_r=0.3,
        shape="upper corners square, lower corners cut a little",
        **(dict(icon=icon) if icon else {}),
    )


def strokes(points, mm=0.35, color=WHITE, **k):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_path" if len(points) > 2 else "printed_line",
        [
            min(xs) - (mm / 2 if len(points) == 2 and xs[0] == xs[1] else 0),
            min(ys) - (mm / 2 if len(points) == 2 and ys[0] == ys[1] else 0),
            max(xs) + (mm / 2 if len(points) == 2 and xs[0] == xs[1] else 0),
            max(ys) + (mm / 2 if len(points) == 2 and ys[0] == ys[1] else 0),
        ],
        "REAL",
        points=points,
        line_mm=mm,
        color=color,
        **k,
    )


def tri(x, y, down=True, w=1.9, h=1.8, **k):
    o = (
        [[x - w / 2, y - h / 2], [x + w / 2, y - h / 2], [x, y + h / 2]]
        if down
        else [[x - w / 2, y + h / 2], [x + w / 2, y + h / 2], [x, y - h / 2]]
    )
    P.print(
        "printed_icon",
        [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
        "REAL",
        icon="full triangle",
        outline=[[round(a, 2), round(b, 2)] for a, b in o],
        color=WHITE,
        **k,
    )


for c in "AB":
    sec = "deck_left" if c == "A" else "deck_right"
    P.print(
        "printed_fill",
        [round(float(T[f"{c}_shift"].x) - 8.75, 2), 82.3, round(float(T[f"{c}_shift"].x) + 8.75, 2), 95.7],
        "REAL",
        color="#8d9597",
        corner_r=0.3,
        note="grey field that carries the SHIFT key and its name",
    )
    for f, _, word, sub in KEYS:
        q = T[f"{c}_{f}"]
        say(word, float(q.x), float(q.y) - (5.5 if f in ("half", "double") else 4.7), color=INK if f == "shift" else WHITE)
        if sub:
            bar(sub, float(q.x), float(q.y) + 8.0)
    for f in ("half", "double"):
        skip(float(T[f"{c}_{f}"].x), float(T[f"{c}_{f}"].y) + 7.6, f == "half")
    sx = SLOT_T[c][0]
    mirror = c == "B"
    pairs = ((16.5, 22.7), (26.6, 34.2)) if c == "A" else ((377.5, 384.7), (388.9, 395.0))
    for i in range(11):
        y = round(31.95 + 5.98 * i, 2)
        for a, b in pairs:
            strokes([[a, y], [b, y]], mm=0.3, scale_of=f"{sec}.tempo")
    lx = 36.6 if c == "A" else 374.9
    for word, i in (("-6", 0), ("-3", 2.5), ("+3", 7.5), ("+6", 10)):
        say(word, lx + (0 if word[0] == "-" else 0.2) * (1 if c == "A" else -1), 31.95 + 5.98 * i + 1.05, 2.1)
    say("(%)", lx, 35.9, 1.9)
    say("0", 38.9 if c == "A" else 372.4, 62.9, 2.1)
    px = float(T[f"p_{c}_up"].x)
    say("PITCH", px, 60.9)
    say("SHIFT", px, 64.2)
    tri(px, 55.8, down=False)
    tri(px, 67.1)
    # frame from AUTO LOOP to HALF and DOUBLE
    m = (lambda x: x) if c == "A" else (lambda x: 411.4 - x)
    strokes(
        [
            [round(m(120.4), 2), 71.0],
            [round(m(117.2), 2), 71.0],
            [round(m(117.2), 2), 95.35],
            [round(m(125.2) if c == "A" else 288.4, 2), 95.35],
        ],
        note="starts beside AUTO LOOP and leads round to HALF or DOUBLE",
    )
    strokes([[136.4, 95.35], [147.8, 95.35]] if c == "A" else [[261.4, 95.35], [272.6, 95.35]], note="joins HALF and DOUBLE")
    # torque wheel print, turned by 90 degrees
    tx = 12.3 if c == "A" else 399.4
    P.print(
        "printed_text",
        [round(tx - 1.0, 2), 148.0, round(tx + 1.0, 2), 167.6],
        "REAL",
        text="JOG TORQ ADJ.",
        size_mm=2.0,
        text_size=2.79,
        color=WHITE,
        rot_deg=-90,
        note="written upright, read from the front to the rear",
        belongs_to="torque wheel in the end wall",
    )
    P.print(
        "printed_icon",
        [round(tx - 1.0, 2), 170.0, round(tx + 1.0, 2), 171.9],
        "REAL",
        icon="full triangle, points to the end wall",
        outline=(
            [[tx + 0.9, 170.0], [tx + 0.9, 171.9], [tx - 0.9, 170.95]]
            if c == "A"
            else [[tx - 0.9, 170.0], [tx - 0.9, 171.9], [tx + 0.9, 170.95]]
        ),
        color=WHITE,
    )
for word, f in (
    ("CRATES", "crates"),
    ("FILES", "files"),
    ("BROWSE", "browse"),
    ("PFL A", "pfl_a"),
    ("SCROLL", "scroll"),
    ("PFL B", "pfl_b"),
):
    say(word, float(T[f].x), float(T[f].y) - 4.7)
for f, word in (
    ("k_A_trim", "TRIM"),
    ("k_A_high", "HIGH"),
    ("k_A_mid", "MID"),
    ("k_A_low", "LOW"),
    ("k_B_high", "HIGH"),
    ("k_B_mid", "MID"),
    ("k_B_low", "LOW"),
    ("k_B_trim", "TRIM"),
):
    q = T[f]
    say(word, float(q.x), float(q.y) - 10.4 + (1.05 if word in ("MID", "LOW") else 0))
for f, a, b in (("k_master", "MASTER", "LEVEL"), ("k_monsel", "MONITOR", "SELECT"), ("k_monlev", "MONITOR", "LEVEL")):
    say(a, float(T[f].x), 15.8)
    say(b, float(T[f].x), 18.7)
for f in ("k_A_trim", "k_A_high", "k_A_mid", "k_A_low", "k_master", "k_monlev", "k_B_high", "k_B_mid", "k_B_low", "k_B_trim"):
    x, y = float(T[f].x), float(T[f].y) + 10.0
    P.print(
        "printed_arc",
        [round(x - 6.5, 2), round(y - 1, 2), round(x - 4.5, 2), round(y + 1, 2)],
        "REAL",
        centre=[round(x - 5.5, 2), round(y, 2)],
        r_outer=1.0,
        w_centre=0.3,
        w_ends=0.3,
        arcs=[dict(a0=0, a1=360)],
        color=WHITE,
        note="open ring: the lower end of the knob's travel",
    )
    P.print(
        "printed_dots",
        [round(x + 4.8, 2), round(y - 1, 2), round(x + 6.8, 2), round(y + 1, 2)],
        "REAL",
        points=[[round(x + 5.8, 2), round(y, 2)]],
        dot_mm=2.0,
        color=WHITE,
        note="full disc: the upper end of the knob's travel",
    )
say("MSTR", 197.5, 38.4)
say("CUE", 212.9, 38.4)
say("POWER", 92.4, 15.6)
say("DATA", 108.6, 15.6)
say("THRU", 303.6, 15.6)
for word, x, y in (
    ("UP", 205.7, 65.5),
    ("BACK", 181.8, 84.5),
    ("FWD", 228.5, 84.5),
    ("DOWN", 215.5, 102.8),
    ("TAB", 229.2, 96.9),
):
    say(word, x, y)
P.print(
    "printed_arc",
    [219.9, 94.0, 223.5, 97.6],
    "REAL",
    centre=[221.7, 95.8],
    r_outer=1.8,
    w_centre=0.3,
    w_ends=0.3,
    arcs=[dict(a0=0, a1=360)],
    color=WHITE,
    note="ring round a dot: press the middle button",
)
P.print("printed_dots", [220.9, 95.0, 222.5, 96.6], "REAL", points=[[221.7, 95.8]], dot_mm=1.3, color=WHITE)
strokes([[223.5, 95.8], [225.4, 95.8]])
for word, x, a, b, p, q in (("LOAD A", 193.1, 183.5, 187.0, 199.3, 202.5), ("LOAD B", 218.5, 209.0, 212.4, 224.7, 228.0)):
    say(word, x, 121.2)
    strokes([[a, 117.1], [a, 120.1], [b, 120.1]], mm=0.4)
    strokes([[p, 120.1], [q, 120.1], [q, 117.1]], mm=0.4, note="bracket that ties a PFL key and SCROLL together: LOAD")
for ch, pairs in ((1, ((163.5, 174.0), (177.3, 187.7))), (2, ((223.0, 233.7), (237.2, 247.7)))):
    for i in range(11):
        y = 150.1 + 6.0 * i
        for a, b in pairs:
            strokes([[a, round(y, 2)], [b, round(y, 2)]], mm=0.3, scale_of=f"mixer.fader_{ch}")
for x, runs in (
    (183.2, ((236.2, 245.6), (251.0, 260.4))),
    (205.7, ((236.2, 245.6), (251.0, 260.4))),
    (228.2, ((236.2, 245.6), (251.0, 260.4))),
):
    for a, b in runs:
        strokes([[x, a], [x, b]], mm=0.35, scale_of="mixer.crossfader")
FB = 265.5
for word, x, w in (
    ("MIC IN", 42.6, 9.0),
    ("MIC LEVEL", 85.0, 15.0),
    ("C.F.CURVE", 253.4, 15.8),
    ("I.F.CURVE", 352.6, 13.8),
    ("PHONES", 384.4, 12.0),
):
    say(word, x, FB, 2.1, w=w, belongs_to="control of the front wall under it")
for x in (35.4, 75.2, 282.6, 325.7, 375.3):
    tri(x, 264.4, note="points down to the control in the front wall")
strokes([[263.0, 263.4], [268.8, 265.4]], mm=0.3)
strokes([[263.0, 265.4], [268.8, 263.4]], mm=0.3, note="sign: soft crossfader curve")
strokes([[274.4, 265.4], [275.2, 263.4], [279.4, 263.4], [280.0, 265.4]], mm=0.3, note="sign: hard crossfader curve")
strokes([[329.0, 265.4], [331.6, 265.1], [333.0, 264.4], [334.0, 263.4]], mm=0.3, note="sign: soft fader curve")
strokes([[339.4, 265.4], [340.2, 263.4], [344.8, 263.4]], mm=0.3, note="sign: hard fader curve")
for x in (271.6, 336.8):
    P.print(
        "printed_icon",
        [x - 1.4, 262.9, x + 1.4, 265.6],
        "REAL",
        icon="small turning knob: ring open at the bottom with two feet",
        color=WHITE,
    )
P.brand([18.0, 13.9, 47.5, 19.4], "REAL", "model name, white slanted letters")
P.brand([50.0, 13.4, 75.6, 15.7], "REAL", "product line under the model name (white)")
P.brand([156.8, 129.6, 193.4, 138.2], "REAL", "maker logo, red")
P.brand([222.6, 129.4, 250.0, 138.2], "REAL", "software partner logo, white with an orange flame")

# ---- printing on the rear panel: x as on the top, z above the desk; read on real units ---------------------------------------------
LG = "#c3c5c3"


def back(text, x0, z0, x1, z1, **k):
    P.print(
        "printed_text",
        [x0, z0, x1, z1],
        "REARL" if x0 > 180 else "REARR",
        face="rear",
        text=text,
        size_mm=round(z1 - z0, 2),
        text_size=round((z1 - z0) / 0.718, 2),
        color=LG,
        face_y=WALL_R,
        **k,
    )


def rl(x0, z0, x1, z1, mm=0.3, **k):
    h = mm / 2
    P.print(
        "printed_line",
        [x0 - (h if x0 == x1 else 0), z0 - (h if z0 == z1 else 0), x1 + (h if x0 == x1 else 0), z1 + (h if z0 == z1 else 0)],
        "REARL" if x0 > 180 else "REARR",
        face="rear",
        color=LG,
        line_mm=mm,
        face_y=WALL_R,
        **k,
    )


def frame(x0, z0, x1, z1, mm=0.3, **k):
    P.print("printed_frame", [x0, z0, x1, z1], "REARL", face="rear", color=LG, line_mm=mm, corner_r=0.2, face_y=WALL_R, **k)


back("INPUT /", 357.8, 6.6, 367.7, 8.7)
back("THRU", 346.4, 6.6, 354.6, 8.7)
frame(345.0, 5.9, 356.0, 9.4)
back("LEVEL", 337.1, 21.9, 346.0, 23.8)
back("GND", 308.8, 9.7, 314.8, 11.7)
back("PC", 287.0, 9.6, 290.6, 11.6)
back("THRU ON", 270.0, 9.6, 282.6, 11.6)
frame(268.6, 8.8, 284.0, 12.4)
rl(224.0, 7.6, 345.0, 7.6, note="long line from THRU to MASTER OUT 1")
P.print(
    "printed_icon",
    [219.8, 6.9, 223.8, 8.3],
    "REARL",
    face="rear",
    icon="arrow head, points to the word MASTER",
    color=LG,
    face_y=WALL_R,
)
rl(276.3, 7.6, 276.3, 8.8)
back("MASTER", 207.1, 6.4, 218.7, 8.4)
back("OUT 1", 194.2, 6.4, 202.0, 8.4)
rl(175.4, 7.4, 193.4, 7.4, note="line from MASTER OUT 1 to MASTER OUT 2")
P.print(
    "printed_icon",
    [171.4, 6.7, 175.4, 8.1],
    "REARR",
    face="rear",
    icon="arrow head, points to MASTER OUT 2",
    color=LG,
    face_y=WALL_R,
)
back("MASTER OUT 2", 149.6, 6.0, 170.4, 8.0)
back("TOUCH SENSOR LEVEL", 96.7, 21.0, 124.2, 22.8)
for x in (118.2, 104.4):
    back("MIN", round(x + 0.9, 1), 7.6, round(x + 4.4, 1), 9.0)
    back("MAX", round(x - 6.6, 1), 7.6, round(x - 2.2, 1), 9.0)
    rl(x, 18.2, x, 19.8)
back("ADAPTOR", 70.2, 22.4, 82.0, 24.3)
back("USB", 58.6, 22.4, 64.0, 24.3)
back("POWER", 47.0, 22.4, 56.4, 24.3)
back("OFF", 58.9, 19.6, 63.9, 21.4)
for x, z in ((64.6, 14.6), (61.6, 14.6), (58.6, 14.6)):
    P.print(
        "printed_dots",
        [x - 0.4, z - 0.4, x + 0.4, z + 0.4],
        "REARR",
        face="rear",
        points=[[x, z]],
        dot_mm=0.8,
        color=LG,
        face_y=WALL_R,
        note="place of the switch lever",
    )
rl(61.6, 15.0, 61.6, 18.8)
P.print(
    "printed_path",
    [64.6, 14.6, 69.6, 23.3],
    "REARR",
    face="rear",
    points=[[69.6, 23.3], [66.8, 23.3], [66.8, 15.4], [64.6, 15.4]],
    line_mm=0.3,
    color=LG,
    face_y=WALL_R,
    note="leads from ADAPTOR to its place of the switch",
)
P.print(
    "printed_path",
    [57.0, 14.6, 58.6, 21.8],
    "REARR",
    face="rear",
    points=[[57.0, 21.8], [57.0, 15.4], [58.6, 15.4]],
    line_mm=0.3,
    color=LG,
    face_y=WALL_R,
    note="leads from USB to its place of the switch",
)
P.print(
    "printed_icon",
    [82.0, 14.7, 92.0, 17.5],
    "REARR",
    face="rear",
    icon="plug polarity: plus on the left, ring and dot, minus on the right",
    color=LG,
    face_y=WALL_R,
)
back("DC 9V", 78.0, 6.6, 86.3, 8.4)
back("500mA", 65.2, 6.6, 73.6, 8.4)
rl(74.2, 7.8, 77.4, 7.8, 0.25, note="sign for direct current, upper line")
rl(74.2, 7.1, 77.4, 7.1, 0.25, note="sign for direct current, lower line, broken in three")
back("(DC5V-150mA)", 36.7, 6.5, 54.3, 8.3)
P.print(
    "printed_icon", [269.9, 17.6, 275.0, 24.9], "REARL", face="rear", icon="padlock (draw a plain one)", color=LG, face_y=WALL_R
)
frame(225.5, 8.6, 262.2, 24.6, 0.4, note="frame of the serial number field")
rl(225.5, 16.6, 262.2, 16.6, 0.3)
back("SERIAL NO.", 243.5, 17.4, 260.6, 19.2)
back("Made in China.", 227.0, 17.4, 242.4, 19.2)
P.brand([227.0, 20.2, 260.6, 23.6], "REARL", "maker's company name", face="rear")
P.brand([289.6, 17.1, 323.7, 24.8], "REARL", "maker logo", face="rear")
P.brand([124.9, 14.9, 147.8, 23.1], "REARR", "model name and product line", face="rear")
P.brand([372.0, 6.2, 380.0, 24.6], "REARL", "conformity marks: leave them out", face="rear")

# ---- 6. spare part ------------------------------------------------------------------------------------------------------------
# ---- 7. proof ----------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("STRAIGHT", "work/flat.json")
for src, path in (
    ("ANGLE", "work/cam-angle.json"),
    ("ANGLE2", "work/cam-angle2.json"),
    ("COVER", "work/cam-cover.json"),
    ("MIXER", "work/cam-mixer.json"),
    ("TOP2", "work/cam-top2.json"),
    ("ANGLE3", "work/cam-an3.json"),
    ("USE", "work/cam-use.json"),
    ("REARL", "work/cam-rearl.json"),
    ("REARR", "work/cam-rearr.json"),
    ("FRONTL", "work/cam-frontl.json"),
):
    if os.path.exists(f"{RAW}/{path}"):
        P.camera_file(src, path)
P.gaps = [
    "The size in the order (425 x 293 x 45.5 mm) was found nowhere and fits no picture. The maker's sheet of the MKII, which has the same case, says 410 x 275 x 43 mm without knobs; no size sheet of the first version was found.",
    "The published height of 43 mm fits no edge: the pictures give 39.3 mm to the top face, 47.4 mm to the jog wheel and 56.1 mm to the knobs.",
    "Bottom: only a MKII was found from straight below. Door, feet and screws are read there; the four feet differ by up to 4 mm between pictures.",
    "No inside picture and no service manual were found: sheet thickness, the parts under the faceplate and under the jog wheels are unknown.",
    "The manual shows an early unit: its front knobs, rear print, the print EQ HI and the small tempo cap differ from every real unit. The packet follows the real units.",
    "Flutes of the knobs and all depths of recessed parts are estimates or read at an angle.",
    "Width of the printed words is worked out from the letter height and checked on a few words, about 0.5 mm.",
    "Colours of the lit keys come from two photos of a unit in use; which colour each key can show is not listed in the manual.",
]
P.brief = dict(
    summary="A flat two-channel DJ controller: silver metal case with four off-white corner bumpers, a mirror-black plastic faceplate in two halves, two 130 mm jog wheels with a clear rim, 34 equal white keys and a narrow mixer in the middle.",
    start_from="The VCI-380 packet for the order of the scene; only the shape of the fader and tempo caps is close to it.",
    new_shapes=[
        "Silver case with a rolled upper edge and a rear opening with slanted corners",
        "Corner bumper: quarter ring with a rolled edge",
        "Jog wheel like a mushroom: clear disc on a hidden hub, thin black plate with 16 grooves, three screws",
        "Knob: silver ring with an upright foot and a leaning top, fluted rubber cap, red line",
        "Torque wheel whose lower part shows under each end",
    ],
)
P.play = [
    "Tempo slider: 6 percent up or down; PITCH SHIFT moves the range in steps of 12 percent, both together set it back (manual).",
    "Keys CUE 1-3 / IN set or start a cue point, OUT 1-3 / LOOP close a loop; with SHIFT they clear it (manual).",
    "SCRATCH switches the plate of the jog wheel between scratching and pitch bend; the clear rim always bends (manual, DJWORX).",
    "CENSOR plays backwards while held; with SHIFT it stays in reverse (manual).",
    "PFL A or PFL B together with SCROLL loads a track to that deck (manual).",
    "Navigation disc: works like four arrow keys; the middle is TAB.",
    "THRU: aux input and microphone go straight to the master out, the computer is cut off (manual).",
    "Torque wheel in each end: how easily the jog wheel turns; the trimmers at the rear set how much touch it needs.",
]
P.extra["variants"] = [
    dict(
        name="white version",
        same_body=True,
        differences=["white faceplate with grey print", "cream white jog plates", "grey rubber caps on the knobs"],
        pictures=["source WHITE"],
    ),
    dict(
        name="VCI-300MKII (July 2010)",
        same_body=True,
        differences=[
            "name VCI-300MKII on the top and the rear",
            "an extra 3.5 mm headphone jack in the front wall, between I.F.CURVE and the 6.35 mm jack",
            "I.F.CURVE is printed to the left of its signs, the arrow to the right",
            "two small black knobs at the rear in place of the two white screwdriver trimmers",
            "adaptor DC 7.5 V instead of DC 9 V; louder headphone and master outputs (maker's sheet)",
            "THRU works without the computer (maker's sheet: direct audio thru)",
            "can take the maker's digital crossfader CF-X2 as an option (maker's sheet)",
        ],
        pictures=["sources MK2TOP, MK2FRONT, MK2REAR, MK2BOTTOM; text: source NPI"],
    ),
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
