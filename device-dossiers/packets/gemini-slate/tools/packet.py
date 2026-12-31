"""Gemini Slate (2-channel) packet, with the differences of the Slate 4 written in body.variant_slate_4.
Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "gemini-slate"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M = "manual/243947_m.pdf"
# ---- 1. sources ----------------------------------------------------------------------------------------------------------
P.source(
    "M3",
    M,
    page=3,
    title="Slate and Slate 4 operations manual p.3: top view and left end view (vector drawing, scaled to the depth 225 mm)",
    tag="drw",
    tol=0.3,
)
P.source("M4", M, page=4, title="Slate and Slate 4 operations manual p.4: what every control does")
P.source(
    "TOP",
    "cloudfront_eedfde2e-683c-4c1e-9d67-12e2cc9c3f37.jpg",
    title="Maker picture, Slate straight from above, 3000 px (scaled to the depth 225 mm)",
    tag="photo",
    tol=0.6,
)
P.source(
    "HERO", "cloudfront_3f621e6f-e8c0-4992-99b4-db623973239f.jpg", title="Maker picture, Slate from the front and above, 3492 px"
)
P.source("SIDE", "sera_gemini-slate-side-xl.jpg", title="Maker picture, left end of an older build, 1800 px")
P.source("SERATOP", "sera_gemini-slate-top-down-angle-xl.jpg", title="Serato hardware page, Slate from above at an angle")
P.source("SERAHERO", "sera_gemini-slate-hero-shot-xl.jpg", title="Serato hardware page, Slate three-quarter view")
P.source(
    "R6", "bonedo_Gemini_Slate-4_06.jpg", title="Real Slate 4, high front view, 2809 px (camera solved)", tag="photo", tol=0.4
)
P.source(
    "R7",
    "googleapis_Gemini_Slate-4_07-2048x1234.jpg",
    title="Real Slate 4, front left view, 2048 px (camera solved)",
    tag="photo",
    tol=0.4,
)
P.source(
    "R8",
    "googleapis_Gemini_Slate-4_08-2048x1235.jpg",
    title="Real Slate 4, front right view, 2048 px (camera solved)",
    tag="photo",
    tol=0.4,
)
P.source("R9", "googleapis_Gemini_Slate-4_09-2048x1234.jpg", title="Real Slate 4, faders and front edge close up")
P.source("R12", "googleapis_Gemini_Slate-4_12-2048x1234.jpg", title="Real Slate 4, knobs and keys close up")
P.source("R15", "googleapis_Gemini_Slate-4_15-2048x1234.jpg", title="Real Slate 4, left end with all sockets")
P.source("DW1", "djworx_gemini-slate-4-1.jpg", title="Real Slate 4, DJ Worx review, overview (camera solved)")
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/gemini-slate-4-test/",
    title="Bonedo review of the Slate 4: measured data",
    kind="page",
)
P.source(
    "WOOT",
    url="https://electronics.woot.com/offers/2-channel-serato-dj-intro-controller",
    title="Shop page of the Slate: thin (25 mm)",
    kind="page",
)
R3 = "R6+R7+R8"  # the same mark in three solved photos of the real Slate 4
T = P.drawing("work/top.json", "M3")

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = photo(
    372.7, "TOP", "outline of the straight picture at the depth 225; the real Slate 4 less its two extra columns gives 371", 1.5
), tp(225.0, "BONEDO", "stated for the Slate 4; both share one end view in the manual", 1.0)
H, FOOT = drw(26.53, "M3", "left end view, top face above the desk", 0.25), drw(1.53, "M3", "left end view, feet", 0.2)
w, d, hh = float(W), float(D), float(H)
P.identity = dict(
    brand="Gemini",
    model="Slate",
    maker="Gemini (GCI Technologies)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=photo(2014, "M4", "manual dated November 2014", 1),
    status="discontinued",
    sister="Slate 4 (4 channels, same depth and height, see body.variant_slate_4)",
    naming='Show as "in the style of a slim 2-channel DJ controller"; never as the maker\'s product.',
    colours=["dark grey"],
)

# Slate 4: places in mm from its own left edge, read in four real photos solved together (y from the drawing)
S4X = dict(
    key_lock_range=[25.7, 402.4],
    fx1_pads_1_5=[54.7, 299.0],
    fx2_pads_2_6=[79.5, 323.8],
    fx3_pads_3_7=[104.3, 348.6],
    level_pads_4_8_pad_mode=[129.4, 373.5],
    vinyl_slip=[130.8, 297.6],
    jog=[74.9, 353.3],
    pitch_slot=[25.4, 402.8],
    transport_cue=[44.8, 317.2],
    transport_play=[77.5, 349.9],
    transport_sync=[110.3, 382.5],
    deck_select=[20.4, 407.8],
    column_3=157.0,
    column_1=185.6,
    centre_column=213.8,
    column_2=241.8,
    column_4=270.4,
    crossfader_slot=[188.0, 239.2],
)
VAR = dict(
    what="Gemini Slate 4, the 4-channel sister. Build it from the same pieces; only what stands here is different.",
    width_mm=photo(428.5, R3 + "+DW1", "body from edge to edge, four solved photos; both decks lie mirror-wise round 214.1", 3.0),
    width_published_mm=tp(
        436,
        "BONEDO",
        "7.5 mm more than the body in the photos: most likely with the phono sockets, which stand 6.5 mm out of the left end; the manual drawing plus the column it leaves out also gives 436",
        1.0,
    ),
    depth_mm=tp(225, "BONEDO", None, 1.0),
    height_mm=tp(25, "BONEDO", "without feet", 1.0),
    jog_dia_mm=tp(115, "BONEDO", None, 1.0),
    x_from_left_edge_mm=S4X,
    x_tolerance_mm=1.0,
    rows_y_mm=dict(
        note="from the rear edge, from the drawing; they differ from the maker picture of the Slate by up to 1.5 mm",
        load_fx_key_lock_level=12.93,
        browse=22.14,
        high=31.32,
        pads=[38.13, 63.13],
        back=43.56,
        mid=55.51,
        master=67.56,
        low=79.71,
        pad_mode=88.4,
        cue_volume=91.96,
        filter=103.89,
        cue_shift=124.54,
        jog=140.83,
        vinyl=192.45,
        transport=212.22,
        crossfader=211.45,
        slip_frame=201.47,
        off_frame=202.72,
    ),
    extra_pieces=[
        "Two more mixer columns: LOAD 3 at the far left, LOAD 4 at the far right of the mixer. Each has a LOAD key, HIGH, MID, LOW and FILTER knob, CUE key and a channel fader, the same pieces and rows as columns 1 and 2; column pitch 28.6 mm.",
        "Channel scales: columns 3 and 1 carry their ticks and 10 / 5 / 0 on the left of the slot, columns 2 and 4 on the right, 9.6 mm long, 11 ticks, y 143.7 to 189.4.",
        "Two DECK SEL slide switches, one near each front corner: window 9.6 x 4.8 mm in the top face, centre y 212.1, black ribbed lever 5.4 mm wide (4 ribs), about 3 mm high (est, +-1), 4 mm travel. Words DECK SEL above (y 206.3 to 208.2), 3 left and 1 right of the left switch, 2 left and 4 right of the right one.",
        "Two thin upright white lines between mixer and decks, 0.35 mm wide, y 7.5 to 189, 143.0 and 285.5 mm from the left edge, broken where the figures 10, 5 and 0 of columns 3 and 4 stand.",
        "A white 4 under the model name, y 183.5 to 187, centre x 213.8.",
    ],
    moved="The CUE, PLAY and SYNC keys, the jogs and the VINYL keys stand closer to the front corners and to the mixer than on the Slate: use the list of x places.",
    left_end="Same sockets, in the places of the manual drawing: slot 16.8, USB 34.8, phono 52.6 and 66.6, headphones 86.7, CUE MIX 104.8, MIC VOL 176.9, MIC 195.1 mm from the rear edge. On the Slate they stand up to 5 mm from there.",
    front_joint="The step in the joint line of the front wall starts at the middle (213.6) and ends at 222.9.",
    unchanged="All keys, pads, knobs, caps, jogs, sockets, colours, heights and letter sizes.",
    weight="Shop weight with box 4.0 kg against 3.0 kg for the Slate (bax-shop); the bare weight is not published.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(5.0, "TOP", "corners of the outline", 0.5),
    published=dict(height_mm=tp(25, "WOOT", "thin (25 mm), without feet", 1.0), depth_mm=D),
    measured=dict(
        case_height_mm=drw(25.0, "M3", "left end view, without feet", 0.2),
        top_edge_radius_mm=drw(2.05, "M3", "left end view", 0.2),
        bottom_edge_radius_mm=drw(2.0, "M3", "left end view", 0.2),
        listed_size_note="480 x 280 x 35 mm in the task list is close to the shop's box (490 x 300 x 110 mm), not to the unit",
    ),
    feet=dict(
        count=4,
        dia_mm=20.0,
        centres_mm=[[33, 32.8], [340, 32.8], [33, 192.7], [340, 192.7]],
        note="y read from the end view, x is an estimate: no picture of the underside was found",
    ),
    engine=dict(
        body_color="#46484c",
        face_color="#46484c",
        top_color="#4a4c50",
        legend_color="#eceef0",
        top_roughness=0.5,
        top_metalness=0.15,
    ),
    joint_line=dict(
        width_mm=drw(0.53, "M3", "left end view", 0.1),
        depth_mm=est(0.6, "dark in every photo, depth not visible", 0.3),
        left_end=[[0, 23.3], [202.5, 23.3], [212.0, 13.8], [225, 13.8]],
        front_wall_xz=[[0, 13.8], [186.4, 13.8], [195.9, 23.3], [372.7, 23.3]],
        right_end_and_rear="level at 23.3 (est: no picture of these sides)",
        note="[y, height] on the end, [x, height] in front; upper and lower case shell meet here",
    ),
    early_build=dict(
        note="as on the maker's own pictures of the Slate; use these to match those pictures",
        knob_h_mm=photo(13.7, "HERO+SIDE", "height sweep on the solved picture 13.5 to 14, side picture 13.4", 0.6),
        fader_cap_h_mm=photo(14.3, "HERO+SIDE", "height sweep 14, side picture 14.5", 0.7),
        browse_knob="12 flutes like the other knobs, 14.3 mm high",
        left_end_order="slot, USB, phono, phono, knob, 3.5 mm jack, knob, 6.35 mm jack",
    ),
    variant_slate_4=VAR,
)
P.materials = [
    dict(part="case shells", material="plastic (Bonedo)", finish="fine metallic paint, satin", color="#4a4c50", src="R6"),
    dict(
        part="jog plate",
        material="aluminium, touch sensitive (Bonedo)",
        finish="matt black, fine grain",
        color="#262a2b",
        src="R6",
    ),
    dict(part="jog rim", material="plastic (est)", finish="silver paint", color="#c3c6cd", src="R6"),
]
P.specs = dict(
    power="USB bus",
    jog="touch sensitive, 115 mm",
    fader_travel_mm=tp(45, "BONEDO", None, 1),
    weight_with_box_kg=3.0,
    software="Serato DJ Intro",
    colour_note="The maker pictures show a brown grey (#55504b); all real photos show a neutral dark grey (#4a4c50), which is used here.",
)
P.io = [
    dict(panel="left", what="security slot", count=1),
    dict(panel="left", what="USB mini-B", count=1),
    dict(panel="left", what="MASTER out, phono pair", count=1),
    dict(panel="left", what="headphones, 6.35 mm stereo jack", count=1),
    dict(panel="left", what="MIC in, 6.35 mm jack, unbalanced", count=1),
]
P.check("jog rim: drawing against the review", T.F and drw(114.9, "M3"), 115, "BONEDO", 1.0)
P.check("case height without feet: drawing against the shop page", 25.0, 25, "WOOT", 1.0)
P.check("crossfader travel: drawing (first to last tick) against the review", 44.75, 45, "BONEDO", 1.0)
P.check("channel fader travel: drawing (first to last tick) against the review", 45.68, 45, "BONEDO", 2.0)
P.check("Slate 4 width: manual drawing plus the 28.5 mm column it leaves out", 407.5 + 28.5, 436, "BONEDO", 0.5)
P.check("Slate width: straight picture against the real Slate 4 less two columns of 28.6", 372.7, 428.5 - 57.2, "R6", 1.0)

# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
arc = lambda cx, cz, r, a0, a1, n=5: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
z0, z1, RT, RB = 1.53, hh, 2.05, 2.0


def outline(size, lean=0.36):  # one end or front view: walls lean in by 0.36 mm toward the bottom
    a, b = 0.0, size
    return (
        arc(b - RB - lean, z0 + RB, RB, -90, 0)
        + arc(b - RT, z1 - RT, RT, 0, 90)
        + arc(a + RT, z1 - RT, RT, 90, 180)
        + arc(a + RB + lean, z0 + RB, RB, 180, 270)
    )


TOPIN = 2.05
q = lambda t: math.radians(15 * t)
EDGE = [[round(0.36 + RB * (1 - math.sin(q(t))), 3), round(z0 + RB * (1 - math.cos(q(t))), 3)] for t in range(7)] + [
    [round(RT * (1 - math.cos(q(t))), 3), round(z1 - RT + RT * math.sin(q(t)), 3)] for t in range(7)
]
P.part(
    "bottom_case",
    "Case: lower shell with walls and rounded rim",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        corner_r=photo(5.0, "TOP", "vertical corners", 0.5),
        top_edge_r=drw(2.05, "M3", "end view", 0.2),
        bottom_edge_r=drw(2.0, "M3", "end view", 0.2),
        wall_lean_mm=drw(0.36, "M3", "end view: each wall leans in toward the bottom", 0.15),
        joint_w=drw(0.53, "M3", "end view", 0.1),
        joint_z_high=drw(23.3, "M3", "end view, middle of the line", 0.2),
        joint_z_low=drw(13.8, "M3", "end view, middle of the line", 0.2),
        pocket_w=W - TOPIN * 2,
        pocket_d=D - TOPIN * 2,
        pocket_depth=est(2.0, "as deep as the face is thick; not a visible edge, only how this file splits the shell", 0.7),
    ),
    profile=dict(
        kind="rounded box",
        what="round upright corners, rounded upper and lower edge, walls that lean in 0.36 mm toward the bottom; heights from the desk; the pocket takes top_cover",
        c="drw",
        src="M3",
        tol=0.25,
        solids=[
            dict(inset=EDGE, w=w, d=d, r=5.0),
            dict(box=[w - 2 * TOPIN, d - 2 * TOPIN, 6.0], r=3.0, at=[0, 0, hh - 2.0], cut=True),
        ],
        end_outline=outline(d),
    ),
    look=dict(type="chassis"),
    material="plastic",
    colour="#46484c",
    finish="fine metallic dark grey paint, satin",
    detail=[
        "Two shells meet in a dark joint 0.5 mm wide. On the left end it runs level 3.2 mm under the top face, drops at 45 degrees near the front corner and goes on low; on the front wall it stays low up to the middle, climbs at 45 degrees and runs high to the right end.",
        "Everything above the joint is the upper shell; it is one moulding with the top face: show no seam between rim and face.",
    ],
    refs=[
        ("M3", "left end outline and joint"),
        ("R15", "left end of a real unit"),
        ("R6", "front wall with the step of the joint"),
        ("HERO", "front wall of the Slate"),
    ],
    build=[
        "Intersect both outlines, round the four upright corners.",
        "Cut the joint 0.5 mm wide along body.joint_line.",
        "Merge it with top_cover: one skin above the joint.",
    ],
    unknown=["wall thickness", "screws and vents on the underside", "whether the joint stays high on the right end and the rear"],
)
P.part(
    "top_cover",
    "Top face of the upper shell",
    "plate",
    dict(w=W - TOPIN * 2, d=D - TOPIN * 2, h=est(2.0, "usual wall of a moulded shell", 0.7)),
    dims=dict(corner_r=est(3.0, "corner of the case less the rim", 0.7)),
    look=dict(type="plate"),
    material="plastic",
    colour="#4a4c50",
    finish="fine metallic dark grey paint, satin; white and blue print",
    detail=["It is the flat part of the upper shell, split off only so that openings and print have a piece of their own."],
    refs=[("TOP", "openings and print"), ("M3", "openings"), ("R6", "colour and paint on a real unit")],
    build=["Cut one opening for every control from assembly.json.", "Fuse it with the rim, no gap."],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Rubber foot, large and round",
    "foot",
    dict(dia=drw(20.0, "M3", "end view", 0.3), h=FOOT),
    look=dict(type="foot"),
    profile=dict(kind="revolve", rz=[[0, 0], [9.6, 0], [10.0, 0.4], [10.0, 1.53], [0, 1.53]], c="drw", src="M3", tol=0.25),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("M3", "two feet in the end view"), ("R15", "feet under a real unit"), ("BONEDO", "four large rubber feet")],
    build=["Flat disc with a small edge."],
    unknown=["x places", "how it is fixed"],
)

OFF = "Off, the window is pale blue, almost white, and milky; the light makes it red orange."
P.part(
    "key_lit",
    "Key with a lit window",
    "button",
    dict(
        w=drw(14.1, "M3", "drawn key"),
        d=drw(10.1, "M3", "drawn key"),
        h=photo(1.65, R3, "corner of the window 1.85, rear edge 1.4 in three solved photos", 0.4),
        corner_r=drw(0.4, "M3", "drawn corner", 0.2),
    ),
    dims=dict(
        opening_w=drw(15.0, "M3", "drawn opening"),
        opening_d=drw(11.0, "M3", "drawn opening"),
        window_w=drw(12.8, "M3", "window"),
        window_d=drw(8.8, "M3", "window"),
        top_bevel=est(0.4, "edge highlight in the close-up", 0.2),
    ),
    look=dict(type="button", style="window", light="#ff5a3c", hole=dict(w=15.0, d=11.0)),
    light=dict(colour="#ff5a3c", where="the whole window"),
    profile=dict(
        what="black frame with a milky window let in flush",
        c="drw",
        src="M3",
        tol=0.3,
        solids=[
            dict(box=[14.1, 10.1, 1.6], r=0.4, bevel=0.4),
            dict(box=[12.8, 8.8, 0.3], r=0.25, at=[0, 0, 1.35], colour="#ff6a50", glow=0.7),
        ],
    ),
    material="black plastic, milky window",
    colour="#0e0f10",
    finish="satin frame, smooth window",
    detail=[OFF, "Used for LOAD, FX, KEY LOCK, PAD MODE, headphone CUE and VINYL."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M3", "plan with three outlines"), ("R12", "LOAD keys close up, unlit"), ("TOP", "lit"), ("R6", "unlit from above")],
    build=["Black box with a soft edge.", "Milky window 12.8 x 8.8 in its top."],
    unknown=["depth of the opening"],
)
P.part(
    "key_black",
    "Black key (BACK, SHIFT)",
    "button",
    dict(
        w=drw(14.1, "M3", "drawn key"),
        d=drw(10.1, "M3", "drawn key"),
        h=photo(1.65, R3, "word BACK 1.78, rear edge 1.4 in three solved photos", 0.4),
        corner_r=drw(0.4, "M3", "drawn corner", 0.2),
    ),
    dims=dict(
        opening_w=drw(15.0, "M3", "drawn opening"),
        opening_d=drw(11.0, "M3", "drawn opening"),
        top_bevel=est(0.5, "edge highlight in the close-up", 0.2),
    ),
    look=dict(type="button", style="rubber", cap_color="#17181a", hole=dict(w=15.0, d=11.0)),
    material="black plastic",
    colour="#17181a",
    finish="satin black, not lit",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M3", "plan"), ("R12", "BACK key close up"), ("R6", "both keys")],
    build=["Black box with a 0.5 mm bevel."],
    unknown=["depth of the opening"],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=drw(18.0, "M3", "drawn pad"),
        d=drw(18.0, "M3", "drawn pad"),
        h=photo(1.9, R3, "rear edge of a pad in three solved photos", 0.4),
        corner_r=photo(0.9, "R6", "corners", 0.3),
    ),
    dims=dict(
        opening_w=photo(18.5, "TOP", "dark line round the pads", 0.3),
        opening_d=photo(18.5, "TOP", "dark line round the pads", 0.3),
        top_bevel=est(0.5, "soft edge in the photos", 0.3),
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e8eef8", light="#ff6a4a"),
    light=dict(colour="#ff6a4a", where="the whole pad, brightest in the middle; every colour is possible (RGB)"),
    material="milky translucent rubber",
    colour="#e8eef8",
    finish="matt",
    detail=[
        "Off, the pad is milky white with a slight blue tint.",
        "The maker picture shows: red, green, blue, yellow in the rear row; light blue, pink, white and off in front.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber pad", 0.3)),
    refs=[("M3", "plan"), ("R6", "white, unlit"), ("TOP", "lit in eight colours")],
    build=["Rounded box with a soft edge."],
    unknown=["depth of the opening"],
)
P.part(
    "key_transport",
    "CUE, PLAY and SYNC key",
    "button",
    dict(
        w=photo(21.4, "TOP+R6", "coloured body", 0.4),
        d=photo(11.6, "TOP+R6", "coloured body", 0.4),
        h=photo(2.65, R3, "corner of the black field in three solved photos", 0.4),
        corner_r=photo(0.8, "R6", "corners", 0.3),
    ),
    dims=dict(
        opening_w=drw(21.8, "M3", "drawn opening"),
        opening_d=drw(11.8, "M3", "drawn opening"),
        top_print_w=drw(19.0, "M3", "black field"),
        top_print_d=drw(9.6, "M3", "black field"),
        top_print_corner_r=photo(0.7, "R6", "corners of the black field", 0.3),
        top_bevel=est(0.3, "soft edge", 0.2),
    ),
    look=dict(type="button", style="framed transport", hole=dict(w=21.8, d=11.8)),
    light=dict(colour="#ff5a3c", where="edge band, sides and lettering; CUE red, PLAY green, SYNC yellow"),
    profile=dict(
        what="milky block with a black printed field; the lettering is left clear",
        c="drw",
        src="M3",
        tol=0.3,
        solids=[
            dict(box=[21.4, 11.6, 2.6], r=0.8, bevel=0.3, glow=0.6, colour="#ff6a50"),
            dict(box=[19.0, 9.6, 0.1], r=0.7, at=[0, 0, 2.55], colour="#111214"),
        ],
    ),
    material="milky translucent plastic, black print",
    colour="#dfe8f2",
    finish="smooth; black field satin",
    detail=["Off, the body is pale blue white and the lettering light grey."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M3", "plan"), ("R6", "unlit keys"), ("TOP", "lit, three colours")],
    build=["Milky block.", "Black field with clear lettering."],
    unknown=["depth of the opening"],
)

KH = 17.3
KN = [[0, 0.3], [6.0, 0.3], [6.55, 0.8], [6.55, 1.6], [6.3, 2.0], [5.95, 9.0], [5.65, 16.6], [5.35, 17.1], [5.1, 17.3], [0, 17.3]]
P.part(
    "knob",
    "Rotary knob, fluted",
    "knob",
    dict(
        dia=drw(12.65, "M3", "body at its foot"),
        h=photo(KH, R3, "white pointer of two knobs in three solved photos: 17.2 and 17.5", 0.5),
        top_dia=photo(11.3, "R6", "outside of the flutes at the top", 0.4),
    ),
    dims=dict(
        opening_dia=drw(13.62, "M3", "outer circle, the hole in the top face"),
        foot_dia=photo(13.1, "R6+R12", "smooth foot under the flutes", 0.4),
        flute_count=photo(12, "TOP+R12", "lobes at the top edge", 1),
        flute_depth=photo(0.5, "TOP", "wave of the top edge", 0.2),
        pointer_w=photo(1.25, "TOP", "white line", 0.2),
        pointer_len=photo(5.6, "TOP", "white line from the edge toward the middle", 0.3),
        pointer_rises_above_cap=est(0.1, "nearly flush", 0.1),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2c2e", body_color="#101112", ribs=12),
    profile=dict(kind="revolve", rz=KN, base="top face", c="photo", src="R6", tol=0.5),
    material="plastic",
    colour="#131415",
    finish="satin black, flat top a little lighter",
    detail=[
        "Tall and nearly straight: about 12.6 mm wide at the foot of the flutes, 11.3 mm at the top.",
        "12 round flutes run the whole height; the top edge is wavy.",
        "The white pointer lies on the top only: from the edge to just before the middle, round ends.",
        "It stands in an open round hole, there is no collar; a dark gap shows all round.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "scale ends at 150 degrees each way", 5)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("M3", "four circles in plan"),
        ("R12", "eight knobs close up"),
        ("TOP", "flutes and pointer from above"),
        ("R6", "height"),
    ],
    build=[
        "Revolve the profile.",
        "Cut 12 round flutes 0.5 mm deep.",
        "Add the pointer.",
        "Hole 13.6 mm in the top face, dark inside.",
    ],
    unknown=["shaft bore"],
)
P.part(
    "browse_knob",
    "Browse encoder knob",
    "encoder",
    dict(
        dia=drw(13.97, "M3", "knob"),
        h=photo(14.3, R3, "middle of the top in three solved photos", 0.5),
        top_dia=photo(12.7, "R6", "flat top", 0.4),
    ),
    dims=dict(
        opening_dia=drw(15.14, "M3", "hole"),
        rib_count=photo(60, "R12", "fine ribs, counted over a quarter", 10),
        rib_depth=est(0.25, "fine", 0.1),
        print_ring_dia=drw(17.65, "M3", "white ring"),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#2a2c2e", ribs=60),
    profile=dict(
        kind="revolve",
        rz=[[0, 0.3], [6.5, 0.3], [6.95, 0.8], [6.95, 1.6], [6.75, 2.4], [6.4, 13.9], [6.1, 14.3], [0, 14.3]],
        base="top face",
        c="photo",
        src="R6",
        tol=0.5,
    ),
    material="plastic",
    colour="#131415",
    finish="satin black, flat top, no pointer",
    detail=["Finely ribbed all round, flat plain top.", "Stands in an open hole inside a printed white ring."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("M3", "plan"), ("R12", "close up"), ("R6", "height")],
    build=["Revolve the profile.", "Cut about 60 fine ribs."],
    unknown=["detents per turn"],
)

SC, PITCH = [], 40.0
for i in range(9):  # finger scoops: one shallow round cut each, seen from above in the drawing
    a = math.radians(10 + i * PITCH)
    SC.append(
        dict(ball=55.4, at=[round(77.2 * math.sin(a), 2), round(77.2 * math.cos(a), 2), -7.8], cut=True)
    )  # at 6.1 mm it bites 1.3 mm into the flat ring over 20 mm
RIM = [[50.9, 0.4], [57.0, 0.4], [57.45, 0.9], [57.2, 1.8], [54.5, 6.1], [51.6, 6.1], [51.4, 5.6], [50.9, 5.6], [50.9, 0.4]]
P.part(
    "jog_rim",
    "Jog wheel, silver rim with nine finger scoops",
    "jog",
    dict(
        dia=drw(114.9, "M3", "outer circle", 0.2),
        h=photo(6.1, R3 + "+DW1", "white ring of the plate in four solved photos: 5.9 to 6.3", 0.4),
        top_dia=photo(109.0, "R6", "outer edge of the flat ring between two scoops", 0.8),
    ),
    dims=dict(
        opening_dia=drw(117.03, "M3", "hole in the top face"),
        scoop_count=drw(9, "M3", "counted", 0),
        scoop_pitch_deg=drw(40, "M3", "360 / 9", 0.2),
        scoop_len=photo(20, "R6", "along the rim", 2),
        scoop_depth=est(1.8, "soft hollows", 0.7),
        flat_ring_w=photo(2.9, "R6", "bright flat ring between two scoops; 2.0 where a scoop bites into it", 0.5),
        plate_recess_dia=drw(103.2, "M3", "plate circle", 0.2),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped",
        top_finish="metal",
        top_color="#262a2b",
        rim_color="#c3c6cd",
        hub_color="#262a2b",
        scallops=9,
        scallop_len_mm=20.0,
    ),
    profile=dict(
        kind="revolve plus cuts",
        what="slanted rim, heights from the top face",
        c="photo",
        src="R6",
        tol=0.5,
        solids=[dict(rz=RIM)] + SC,
    ),
    material="plastic",
    colour="#c3c6cd",
    finish="silver paint, satin",
    detail=[
        "The flank slants from the flat ring down to the outer edge; nine long scoops are cut in it.",
        "A dark gap of 1 mm shows round it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("M3", "plan with nine scoops"), ("R6", "rim from above"), ("R7", "rim from the left"), ("HERO", "rim on the Slate")],
    build=["Revolve the rim.", "Cut nine soft scoops, 40 degrees apart.", "Drop the plate in."],
    unknown=["true depth of the scoops", "depth of the hole under the rim"],
)
P.part(
    "jog_plate",
    "Jog wheel, touch plate",
    "jog",
    dict(dia=drw(102.7, "M3", "plate", 0.2), h=est(0.8, "thin sheet", 0.4)),
    dims=dict(ring_outer_dia=drw(40.18, "M3", "white ring", 0.1), ring_inner_dia=drw(38.27, "M3", "white ring", 0.1)),
    look=dict(type="jog_plate"),
    profile=dict(kind="revolve", rz=[[0, 0], [51.35, 0], [51.35, 0.65], [51.2, 0.8], [0, 0.8]], c="drw", src="M3", tol=0.2),
    material="aluminium",
    colour="#262a2b",
    finish="matt black, fine grain",
    detail=["White ring in the middle; the maker sign inside it stays blank."],
    refs=[("M3", "circles"), ("R6", "plate from above"), ("BONEDO", "aluminium, touch sensitive")],
    build=["Flat black disc with a printed white ring."],
    unknown=["thickness"],
)

CW = [[-10.05, 1.0], [10.05, 1.0], [9.95, 2.0], [9.45, 15.9], [9.1, 16.8], [-9.1, 16.8], [-9.45, 15.9], [-9.95, 2.0]]
CN = [
    [-5.0, 1.0],
    [5.0, 1.0],
    [4.85, 2.2],
    [4.1, 5.0],
    [3.55, 9.0],
    [3.2, 13.0],
    [3.05, 16.2],
    [2.8, 16.8],
    [-2.8, 16.8],
    [-3.05, 16.2],
    [-3.2, 13.0],
    [-3.55, 9.0],
    [-4.1, 5.0],
    [-4.85, 2.2],
]
P.part(
    "fader_cap",
    "Fader cap (pitch, channel and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.1, R3, "foot of the cap", 0.4),
            d=photo(10.0, "TOP+R6", "foot of the cap", 0.4),
            h=photo(16.8, R3, "top edges: 16.9 on the crossfader, 16.2 and 17.2 on the pitch fader", 0.6),
            color="#2b2d2f",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=photo(1.0, "R6", "dark gap under the cap", 0.4),
        top_w=photo(18.9, "R6", "length of the top", 0.4),
        top_d=photo(5.8, "R6", "depth of the top", 0.3),
        line_w=photo(1.6, "R6", "white line", 0.2),
        line_h=est(0.1, "nearly flush", 0.1),
        top_sag=est(0.3, "the top dips a little in the middle", 0.2),
    ),
    profile=dict(kind="two outlines", wide=CW, narrow=CN, c="photo", src="R6", tol=0.5),
    material="plastic",
    colour="#2b2d2f",
    finish="satin black",
    detail=[
        "Tall wedge: both long faces are hollow and flare out to the foot.",
        "A white line runs over the top and down both ends to 3 mm above the foot.",
        "The crossfader has the same cap, turned a quarter.",
    ],
    motion=dict(
        kind="slide", travel_mm=tp(45, "BONEDO", "channel and crossfader; the pitch fader has 30.4 mm between its end ticks", 1)
    ),
    refs=[("R9", "faders close up"), ("R6", "three caps from above"), ("TOP", "caps from above"), ("HERO", "caps on the Slate")],
    build=["Share of both outlines.", "White line over the top and both ends."],
    unknown=["lever under the cap"],
)

# left end: sizes and heights from the drawing, places along y from the printing of the Slate picture (see gaps)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(
        w=drw(3.58, "M3", "slot", 0.15), hgt=drw(7.52, "M3", "slot", 0.15), recess=est(4, "usual depth of the standard slot", 1.5)
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M3", "end view"), ("R15", "real unit")],
    build=["Upright rounded slot."],
)
P.part(
    "usb_mini",
    "USB mini-B socket",
    "socket",
    dict(
        w=drw(8.2, "M3", "outer outline", 0.2),
        hgt=drw(4.5, "M3", "outer outline", 0.2),
        recess=est(0.5, "sits just inside the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_mini_b"),
    dims=dict(shell_w=drw(6.6, "M3", "inner outline", 0.2), shell_h=drw(3.5, "M3", "inner outline", 0.2)),
    material="steel shell, black tongue",
    colour="#b9bbbe",
    finish="plated",
    standard="usb-mini-b",
    refs=[("M3", "end view"), ("R15", "real unit"), ("BONEDO", "USB mini-B")],
    build=["Opening with the shell in it."],
)
P.part(
    "rca",
    "Phono socket",
    "socket",
    dict(dia=drw(8.3, "M3", "barrel", 0.2), protrude=photo(6.5, R3, "end of the barrel in two solved photos", 0.7)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        flange_dia=drw(9.1, "M3", "outer circle", 0.2),
        insert_dia=drw(6.3, "M3", "coloured ring", 0.2),
        pin_hole_dia=drw(3.5, "M3", "hole", 0.2),
        pitch=drw(14.0, "M3", "one to the other", 0.1),
    ),
    material="gold-plated barrel, plastic insert",
    colour="#d9b45c",
    finish="gold",
    standard="rca-panel-jack",
    detail=["White insert nearer the rear, red insert next to it."],
    refs=[("M3", "end view, five circles"), ("R15", "both sockets"), ("R7", "how far they stand out")],
    build=["Gold barrel, coloured insert, dark hole."],
)
P.part(
    "jack_635",
    "6.35 mm jack (headphones, microphone)",
    "socket",
    dict(dia=drw(11.0, "M3", "outer circle", 0.2), protrude=est(0.5, "nearly flush in the photos", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=drw(8.4, "M3", "third circle", 0.2), hole_dia=drw(6.34, "M3", "hole", 0.1)),
    material="plastic ring, metal contact",
    colour="#0d0d0e",
    finish="satin black",
    standard="jack-6.35-panel",
    refs=[("M3", "end view, four circles"), ("R15", "both jacks"), ("BONEDO", "6.3 mm sockets")],
    build=["Black ring with a dark hole."],
)
P.part(
    "side_knob",
    "Small knob on the left end (CUE MIX, MIC VOL)",
    "knob",
    dict(dia=drw(7.0, "M3", "body", 0.2), protrude=photo(4.4, R3, "end of the knob in two solved photos", 0.6)),
    look=dict(type="knob", style="knob_side ribbed", body_color="#17181a"),
    dims=dict(ring_dia=drw(7.28, "M3", "outer circle", 0.2), cap_dia=drw(5.99, "M3", "inner circle", 0.2)),
    material="plastic",
    colour="#17181a",
    finish="satin black, fine ribs along its axis",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "as the knobs on top", 20)),
    refs=[("M3", "end view"), ("R15", "real unit"), ("HERO", "ribbed knob on the Slate")],
    build=["Cylinder with fine ribs and a slight end bevel."],
    unknown=["pointer mark"],
)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
tx = lambda v, how="straight picture", tol=0.6: photo(v, "TOP", how, tol)
dy = lambda v, how="row in the drawing", tol=0.4: drw(v, "M3", how, tol)
P.place("bottom_case", "body", W / 2, D / 2, 0)
P.place("top_cover", "cover", W / 2, D / 2, H - 2.0)
for i, x in enumerate((33.0, 340.0)):
    for j, y in enumerate((32.8, 192.7)):
        P.place(
            "foot",
            f"foot_{'lr'[i]}{'rf'[j]}",
            est(x, "as far from the end as from the rear edge; not seen", 12),
            drw(y, "M3", "end view", 0.3),
            0,
            parent="body",
        )

DECK = dict(
    deck_left=dict(
        n=1,
        lock=26.2,
        col=(55.3, 80.2, 105.1, 130.15),
        fx=(55.2, 80.0, 104.9),
        level=130.15,
        mode=129.95,
        vinyl=129.95,
        jog=78.0,
        keys=(47.3, 78.4, 110.1),
        pitch=26.15,
        tx0=15.0,
        sign=8.5,
    ),
    deck_right=dict(
        n=2,
        lock=346.7,
        col=(242.8, 267.8, 292.7, 317.6),
        fx=(243.1, 267.9, 292.7),
        level=317.65,
        mode=242.35,
        vinyl=242.5,
        jog=294.5,
        keys=(264.2, 295.4, 327.1),
        pitch=346.45,
        tx0=347.8,
        sign=362.1,
    ),
)
PADS = (
    ("IN", "HOT CUE", "1/8", "#ff6a4a"),
    ("OUT", "MANUAL", "1/4", "#8fdc6a"),
    ("EXIT", "AUTO", "1/2", "#4a78ff"),
    ("1/2X", "SAMPLER", "1", "#fff04a"),
    (None, "ROLL", "2", "#6ac8f0"),
    (None, "HOT LOOP", "4", "#f06ac0"),
    (None, "SLICER", "8", "#ffffff"),
    (None, "BANK", "16", "#e8eef8"),
)
for s, q in DECK.items():
    n = q["n"]
    P.put(
        "key_lit",
        f"{s}.key_lock",
        (tx(q["lock"]), tx(12.5)),
        s,
        f"Key lock, deck {n}",
        label="KEY LOCK",
        sublabel="RANGE",
        manual_ref="8",
    )
    for i in range(3):
        P.put(
            "key_lit",
            f"{s}.fx{i + 1}",
            (tx(q["fx"][i]), tx(12.0)),
            s,
            f"Effect {i + 1}, deck {n}",
            label=f"FX{i + 1}",
            sublabel="SEL",
            manual_ref=str(9 + i),
        )
    P.put(
        "knob",
        f"{s}.fx_level",
        (tx(q["level"]), tx(12.4, "printed ring")),
        s,
        f"Effect level, deck {n}",
        label="LEVEL",
        sublabel="BEATS",
        manual_ref="12",
    )
    for i, (up, low, beat, glow) in enumerate(PADS):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            (tx(q["col"][i % 4]), dy((38.13, 63.13)[i // 4])),
            s,
            f"Pad {i + 1}, deck {n}",
            label=up,
            sublabel=low,
            light=glow,
            manual_ref="6",
        )
    P.put("key_lit", f"{s}.pad_mode", (tx(q["mode"]), tx(88.2)), s, f"Pad mode, deck {n}", label="PAD MODE", manual_ref="13")
    P.put(
        "key_lit",
        f"{s}.vinyl",
        (tx(q["vinyl"]), tx(191.7)),
        s,
        f"Vinyl mode, deck {n}",
        label="VINYL",
        sublabel="SLIP",
        manual_ref="5",
    )
    P.put(
        "jog_rim",
        f"{s}.jog",
        (
            tx(q["jog"], "between the white ring and the outer edge", 0.6),
            tx(141.1, "between the white ring and the outer edge", 0.5),
        ),
        s,
        f"Jog wheel, deck {n}",
        sublabel="SCRUB",
        manual_ref="4",
    )
    P.place("jog_plate", f"{s}.jog_plate", tx(q["jog"]), tx(141.1), H + 5.3, parent=f"{s}.jog")
    for (k, nm, txt, col), x, ref in zip(
        (("cue", "Cue", "CUE", "#ff5a3c"), ("play", "Play / pause", None, "#6fe04a"), ("sync", "Sync", "SYNC", "#fff04a")),
        q["keys"],
        ("3", "2", "1"),
    ):
        P.put(
            "key_transport",
            f"{s}.{k}",
            (tx(x, "lettering and black field"), tx(210.85)),
            s,
            f"{nm}, deck {n}",
            light=col,
            manual_ref=ref,
            **(
                dict(cap_text=txt)
                if txt
                else dict(
                    cap_icon="play_pause",
                    cap_icon_shape="triangle 3.1 wide and 3.2 high, slanted bar 0.3 wide and 4.4 high, two upright bars 0.8 x 3.2, 0.6 apart; together 8.9 mm wide, middle on the key",
                )
            ),
            **(dict(sublabel="OFF") if k == "sync" else {}),
        )
    P.put(
        "fader_cap",
        f"{s}.pitch",
        (tx(q["pitch"]), dy(50.8, "middle tick")),
        s,
        f"Pitch fader, deck {n}",
        type="pitch_fader",
        slot=dict(x=q["pitch"], y0=31.9, y1=69.3, w=3.2),
        scale=dict(
            x0=q["tx0"],
            x1=q["tx0"] + 9.8,
            y0=35.55,
            y1=66.05,
            ticks=9,
            major_every=4,
            side="left of the slot" if n == 1 else "right of the slot",
        ),
        manual_ref="7",
    )
for c, kx, nx, fx in ((1, 159.1, 159.0, 159.4), (2, 215.1, 214.8, 214.5)):
    P.put("key_lit", f"mixer.load_{c}", (tx(kx), tx(12.5)), "mixer", f"Load, deck {c}", label=f"LOAD {c}", manual_ref="14")
    for t, y, ref in (("HIGH", 30.8, "15"), ("MID", 55.4, "15"), ("LOW", 79.45, "15"), ("FILTER", 103.8, "16")):
        P.put("knob", f"mixer.{t.lower()}_{c}", (tx(nx), tx(y)), "mixer", f"{t.title()}, channel {c}", label=t, manual_ref=ref)
    P.put("key_lit", f"mixer.cue_{c}", (tx(kx), tx(124.3)), "mixer", f"Headphone cue, channel {c}", label="CUE", manual_ref="17")
    a = 147.8 if c == 1 else 216.4
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (tx(fx, "slot"), dy(166.6, "tick 5")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=fx, y0=140.6, y1=192.6, w=3.2),
        scale=dict(x0=a, x1=a + 9.7, y0=143.72, y1=189.4, ticks=11, major_every=2),
        manual_ref="18",
    )
CX = 187.1
P.put(
    "browse_knob",
    "mixer.browse",
    (tx(CX), tx(21.7, "printed ring")),
    "mixer",
    "Browse, press to go forward",
    label="BROWSE",
    manual_ref="19",
)
P.put("key_black", "mixer.back", (tx(186.9), tx(43.5)), "mixer", "Back", label="BACK", manual_ref="19")
P.put("knob", "mixer.master_volume", (tx(CX), tx(67.3)), "mixer", "Master volume", label="MASTER", manual_ref="20")
P.put("knob", "mixer.cue_volume", (tx(CX), tx(91.4)), "mixer", "Headphone volume", label="CUE VOL", manual_ref="21")
P.put("key_black", "mixer.shift", (tx(186.9), tx(124.4)), "mixer", "Shift", label="SHIFT", manual_ref="22")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (tx(CX), dy(211.45, "slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=211.45, x0=161.3, x1=213.2, w=3.2),
    scale=dict(x0=164.75, x1=209.4, y0=202.3, y1=220.3, ticks=11, major_every=5, line_mm=0.35, major_line_mm=0.7),
    manual_ref="23",
)
ly = lambda v, tol=1.2: photo(v, "TOP", "beside its word on the Slate picture, with the small offset of the real Slate 4", tol)
lz = lambda v: drw(v, "M3", "left end view", 0.2)
P.put(
    "lock_slot",
    "left.lock",
    (drw(16.84, "M3", "end view; no print to check it on the Slate", 4), lz(14.32)),
    "left",
    "Security slot",
    face="left",
)
P.put("usb_mini", "left.usb", (ly(30.65), lz(11.95)), "left", "USB", face="left", word_on_top="USB", manual_ref="A")
P.put(
    "rca",
    "left.master_l",
    (ly(49.45), lz(16.0)),
    "left",
    "Master out, left",
    face="left",
    word_on_top="MASTER",
    style="rca_white",
    manual_ref="B",
)
P.put(
    "rca",
    "left.master_r",
    (ly(63.45), lz(16.0)),
    "left",
    "Master out, right",
    face="left",
    word_on_top="MASTER",
    style="rca_red",
    manual_ref="B",
)
P.put(
    "jack_635",
    "left.phones",
    (ly(89.75), lz(15.54)),
    "left",
    "Headphones",
    face="left",
    word_on_top="headphones sign",
    manual_ref="C",
)
P.put("side_knob", "left.cue_mix", (ly(108.6), lz(16.5)), "left", "Cue mix", face="left", word_on_top="CUE MIX", manual_ref="24")
P.put(
    "side_knob",
    "left.mic_volume",
    (ly(177.2), lz(16.5)),
    "left",
    "Microphone volume",
    face="left",
    word_on_top="MIC VOL",
    manual_ref="25",
)
P.put("jack_635", "left.mic", (ly(196.6), lz(15.52)), "left", "Microphone in", face="left", word_on_top="MIC", manual_ref="D")

# ---- 5. printing ---------------------------------------------------------------------------------------------------------
WHITE, BLUE = "#eceef0", "#5fc3e4"
r2 = lambda *v: [round(float(a), 2) for a in v]


def say(t, x0, y0, x1, y1, color=WHITE, **k):
    P.print("printed_text", r2(x0, y0, x1, y1), k.pop("src", "TOP"), text=t, size_mm=round(y1 - y0, 2), color=color, **k)


def frame(x0, y0, x1, y1, r=0.7, t=None):
    P.print(
        "printed_frame", r2(x0 + 0.17, y0 + 0.17, x1 - 0.17, y1 - 0.17), "TOP", line_mm=0.35, corner_r=r, color=WHITE, title=t
    )


def word(t, x, y, wide, tall=1.8):
    say(t, x - wide / 2, y - tall / 2, x + wide / 2, y + tall / 2)


def tag(t, x0, y0, x1, y1):
    P.print(
        "printed_box",
        r2(x0, y0, x1, y1),
        "TOP",
        text=t,
        text_color="#2c2d30",
        color=WHITE,
        corner_r=0.05,
        note="white field, dark letters 1.8 mm high",
    )


def down(t, x0, x1, y0, y1):  # a word turned a quarter clockwise: it reads downward, letter tops to the right
    big, half = 2000.0, math.degrees((y1 - y0) / 2 / 2000.0)
    P.print(
        "printed_arc_text",
        r2(x0, y0, x1, y1),
        "TOP",
        text=t,
        centre=r2(x0 - big, (y0 + y1) / 2),
        r_mm=big,
        from_deg=round(90 - half, 4),
        to_deg=round(90 + half, 4),
        size_mm=round(x1 - x0, 2),
        color=WHITE,
        note="a straight word that reads downward (turned 90 degrees clockwise); given on a very large circle",
    )


for s, q in DECK.items():
    L = q["n"] == 1
    m = (lambda a, b: a) if L else (lambda a, b: b)
    x = m(26.65, 347.35)
    say("KEY LOCK", x - 6.25, 4.1, x + 6.25, 5.95)
    x = m(26.15, 346.95)
    frame(x - 7.05, 18.85, x + 7.05, 22.85, t="RANGE")
    word("RANGE", x, 20.95, 8.8)
    for i, t in enumerate(("FX1", "FX2", "FX3")):
        word(t, m((55.1, 80.15, 105.2), (242.6, 267.65, 292.7))[i], 4.7, (3.9, 4.5, 4.6)[i])
        x = m((55.1, 80.15, 105.15), (242.6, 267.7, 292.7))[i]
        frame(x - 3.05, 19.5, x + 3.05, 22.5, t="SEL")
        word("SEL", x, 21.0, 3.5, 1.5)
    x = m(114.8, 302.35)
    say("LEVEL", x, 3.8, x + 8.0, 5.6)
    x = m(117.0, 304.55)
    frame(x, 19.6, x + 9.35, 22.5, t="BEATS")
    word("BEATS", x + 4.65, 21.05, 6.3, 1.5)
    P.print(
        "printed_arc",
        r2(q["level"] - 9, 3.4, q["level"] + 9, 21.4),
        "M3",
        centre=r2(q["level"], 12.4),
        r_outer=9.0,
        w_centre=0.6,
        w_ends=0.6,
        arcs=[dict(a0=-137, a1=180), dict(a0=180, a1=201)],
        color=WHITE,
        note="white ring, open where the BEATS field stands",
    )
    for i, (t, ww) in enumerate((("IN", 2.3), ("OUT", 5.3), ("EXIT", 5.5), ("1/2X", 5.3))):
        word(t, m((55.3, 80.25, 105.25, 130.15), (242.5, 267.45, 292.35, 317.3))[i], 26.7, ww)
    for i, (up, low, beat, glow) in enumerate(PADS):
        b = m(
            (
                (51.7, 64.6),
                (76.7, 89.6),
                (106.8, 115.5),
                (125.1, 139.5),
                (55.8, 64.6),
                (74.9, 89.6),
                (103.0, 114.5),
                (129.4, 139.5),
            ),
            (
                (239.0, 251.9),
                (263.9, 276.8),
                (293.9, 302.9),
                (312.4, 326.8),
                (242.9, 251.9),
                (262.1, 276.9),
                (290.1, 301.8),
                (316.6, 326.8),
            ),
        )[i]
        y = (49.1, 74.0)[i // 4]
        tag(low, b[0], y, b[1], y + 3.0)
        x = m((47.1, 72.1, 97.0, 122.0), (234.3, 259.2, 284.2, 309.2))[i % 4]
        ww = (3.2, 3.1, 3.1, 0.7, 1.1, 1.3, 1.2, 2.1)[i]
        say(beat, x, y + 0.55, x + ww, y + 2.25, BLUE)
    x = m((122.95, 137.95), (235.1, 250.15))
    tag("PAD MODE", x[0], 94.95, x[1], 97.85)
    x = m(130.25, 242.6)
    word("VINYL", x, 184.45, 7.6)
    x = m(130.2, 242.65)
    frame(x - 5.3, 198.0, x + 5.3, 201.9, t="SLIP")
    word("SLIP", x, 200.0, 5.4, 1.75)
    x = m(110.4, 327.0)
    frame(x - 5.4, 198.8, x + 5.4, 202.65, t="OFF")
    word("OFF", x, 200.75, 4.5, 1.7)
    # pitch scale
    a, g = q["tx0"], q["sign"]
    P.print(
        "printed_lines",
        r2(a, 35.1, a + 9.8, 66.5),
        "TOP",
        points=[r2(a, 35.55 + 3.8125 * i, a + 9.8, 35.55 + 3.8125 * i) for i in (1, 2, 3, 5, 6, 7)],
        line_mm=0.35,
        color=WHITE,
        note="fine ticks of the pitch scale; the middle ones lie under the cap",
    )
    P.print(
        "printed_lines",
        r2(a, 35.1, a + 9.8, 66.5),
        "TOP",
        points=[r2(a, y, a + 9.8, y) for y in (35.55, 50.8, 66.05)],
        line_mm=0.8,
        color=WHITE,
        note="end and middle ticks",
    )
    say("−", g, 35.2, g + 2.0, 35.75)
    say("0", g + 0.1, 49.9, g + 1.7, 51.8)
    say("+", g, 65.0, g + 2.0, 67.1)
    # jog: ring on the plate, scrub sign, direction arrows
    jx, jy = q["jog"], 141.1
    P.print(
        "printed_arc",
        r2(jx - 20.1, jy - 20.1, jx + 20.1, jy + 20.1),
        "M3",
        centre=r2(jx, jy),
        r_outer=20.09,
        w_centre=0.95,
        w_ends=0.95,
        arcs=[dict(a0=0, a1=360)],
        color="#f4f4f4",
        level=6.1,
        note="white ring on the touch plate",
    )
    P.brand(r2(jx - 13.2, jy - 6.2, jx + 13.0, jy + 6.0), "TOP", "maker sign in the white ring of the jog plate")
    jy = 140.83
    j = 77.7 if L else 294.2
    e = -1 if L else 1
    A = sorted((e * 52.5, e * 73.0))
    ro, ri = 64.9, 61.0
    ring_ = [
        r2(j + ro * math.sin(math.radians(t)), jy - ro * math.cos(math.radians(t)))
        for t in (A[0] + (A[1] - A[0]) * i / 10 for i in range(11))
    ] + [
        r2(j + ri * math.sin(math.radians(t)), jy - ri * math.cos(math.radians(t)))
        for t in (A[1] - (A[1] - A[0]) * i / 10 for i in range(11))
    ]
    P.print(
        "printed_icon",
        r2(*m((16.6, 106.1, 26.8, 122.5), (345.6, 106.1, 355.8, 122.5))),
        "TOP",
        icon="frame that follows the jog, corners rounded 0.8",
        outline=ring_,
        line_mm=0.35,
        color=WHITE,
    )
    P.print(
        "printed_arc_text",
        r2(*m((17.5, 108.0, 26.0, 120.8), (346.5, 108.0, 355.0, 120.8))),
        "TOP",
        text="◄◄SCRUB►►" if False else "SCRUB",
        centre=r2(j, jy),
        r_mm=62.1,
        from_deg=A[0] + 4.3,
        to_deg=A[1] - 4.3,
        size_mm=1.75,
        color=WHITE,
        note="with two filled triangles at each end, pointing away from the word",
    )
    for a0, sg in ((A[0] + 1.2, -1), (A[0] + 2.7, -1), (A[1] - 1.2, 1), (A[1] - 2.7, 1)):
        pt = lambda t, r: r2(j + r * math.sin(math.radians(t)), jy - r * math.cos(math.radians(t)))
        P.print(
            "printed_icon",
            (
                None
                or r2(
                    *[min(v) for v in zip(pt(a0 - 0.8, 62.0), pt(a0 + 0.8, 63.9))],
                    *[max(v) for v in zip(pt(a0 - 0.8, 62.0), pt(a0 + 0.8, 63.9))],
                )
                if False
                else r2(
                    j + 63 * math.sin(math.radians(a0)) - 1,
                    jy - 63 * math.cos(math.radians(a0)) - 1,
                    j + 63 * math.sin(math.radians(a0)) + 1,
                    jy - 63 * math.cos(math.radians(a0)) + 1,
                )
            ),
            "TOP",
            icon="scrub triangle",
            outline=[pt(a0 + sg * 0.75, 62.95), pt(a0 - sg * 0.6, 62.05), pt(a0 - sg * 0.6, 63.85)],
            color=WHITE,
        )
    for x, y0, txt, side in ((m(20.4, 236.6), 167.4, "REV", 1), (m(135.95, 352.5), 167.4, "FWD", -1)):
        P.print(
            "printed_path",
            r2(min(x + side * 2.4, x + side * 11.4), y0, max(x + side * 2.4, x + side * 11.4), 180.6),
            "TOP",
            points=[r2(x + side * a, b) for a, b in ((2.45, 167.5), (4.2, 171.2), (6.5, 175.0), (9.2, 178.6))],
            line_mm=0.3,
            color=WHITE,
        )
        P.print(
            "printed_icon",
            r2(min(x + side * 8.4, x + side * 11.8), 177.6, max(x + side * 8.4, x + side * 11.8), 180.9),
            "TOP",
            icon="arrow head",
            outline=[r2(x + side * 11.8, 180.9), r2(x + side * 8.5, 178.9), r2(x + side * 9.9, 177.7)],
            color=WHITE,
        )
        a = x if side == 1 else x - 8.5
        say({"REV": "− REV", "FWD": "+ FWD"}[txt], a, 176.9, a + (7.4 if side == 1 else 8.5), 178.75)
    for t, x, ww, on, col in (
        ("CUE", m(47.3, 264.2), 10.2, "cue", "#ff8a78"),
        ("SYNC", m(110.1, 327.1), 13.4, "sync", "#fff27a"),
    ):
        P.print(
            "printed_text",
            r2(x - ww / 2, 210.85 - 1.7, x + ww / 2, 210.85 + 1.7),
            "TOP",
            text=t,
            size_mm=3.3,
            color=col,
            on=f"{s}.{on}",
            note="clear lettering, lit with the key",
        )


def ticks(cx, cy, skip=()):
    P.print(
        "printed_ticks",
        r2(cx - 8.4, cy - 8.4, cx + 8.4, cy + 8.4),
        "TOP",
        centre=r2(cx, cy),
        r0=7.4,
        r1=8.3,
        marks=[[a, 0.28] for a in range(-150, 151, 30) if a not in skip],
        color=WHITE,
        note="11 fine marks, 30 degrees apart",
    )


FIELD = "a field of fine white dots, 0.25 mm wide, 0.5 mm apart in rows that are shifted by half a step; seen from far it looks a shade lighter than the paint"
for x0, y0, x1, y1 in ((145.55, 91.25, 171.75, 115.0), (202.1, 91.25, 228.4, 115.0), (173.85, 54.5, 200.1, 115.0)):
    P.print(
        "printed_box",
        r2(x0, y0, x1, y1),
        "TOP",
        color="#6c6e72",
        corner_r=0.05,
        pattern=dict(kind="dots", dot_mm=0.25, pitch_mm=0.5, color="#c9ccd0", tag="est"),
        note=FIELD,
    )
for c, nx, kx in ((1, 159.0, 159.1), (2, 214.8, 215.1)):
    a, b = ((155.0, 163.8), (210.9, 220.4))[c - 1]
    say(f"LOAD {c}", a, 4.2, b, 6.0)
    for t, y, yc in (("HIGH", 20.9, 30.8), ("MID", 45.35, 55.4), ("LOW", 68.85, 79.45)):
        word(t, nx + 0.15, y, dict(HIGH=6.1, MID=4.7, LOW=5.9)[t])
        ticks(nx, yc)
        say("MIN", nx - 7.4, yc + 8.6, nx - 4.0, yc + 9.95)
        say("MAX", nx + 4.4, yc + 8.6, nx + 8.5, yc + 9.95)
    word("FILTER", (158.8, 215.0)[c - 1], 93.05, 7.9)
    P.print(
        "printed_arc",
        r2(nx - 9, 94.8, nx + 9, 112.8),
        "M3",
        centre=r2(nx, 103.8),
        r_outer=9.0,
        arcs=[dict(a0=-150, a1=-4, w0=1.3, w1=0.35), dict(a0=4, a1=150, w0=0.35, w1=1.3)],
        color=BLUE,
        note="blue, grows wider from the middle to both ends",
    )
    say("LPF", nx - 7.7, 113.0, nx - 4.3, 114.35)
    say("HPF", nx + 3.7, 113.0, nx + 7.3, 114.35)
    word("CUE", nx, 132.75, 5.0)
    a = 147.8 if c == 1 else 216.4
    P.print(
        "printed_lines",
        r2(a, 143.4, a + 9.7, 189.8),
        "TOP",
        points=[r2(a, 143.72 + 4.568 * i, a + 9.7, 143.72 + 4.568 * i) for i in range(1, 10) if i % 2 and i != 5],
        line_mm=0.4,
        color=WHITE,
        note="fine ticks",
    )
    P.print(
        "printed_lines",
        r2(a, 143.4, a + 9.7, 189.8),
        "TOP",
        points=[r2(a, 143.72 + 4.568 * i, a + 9.7, 143.72 + 4.568 * i) for i in (0, 2, 4, 5, 6, 8, 10)],
        line_mm=0.6,
        color=WHITE,
        note="ticks 10, 8, 6, 5, 4, 2 and 0; the outer two are 0.7 mm wide",
    )
    for t, y, x0, ww in (
        ("10", 143.65, (143.2, 227.6)[c - 1], 2.6),
        ("5", 166.5, (143.9, 228.2)[c - 1], 1.25),
        ("0", 189.3, (143.8, 228.0)[c - 1], 1.45),
    ):
        say(t, x0, y - 0.9, x0 + ww, y + 0.9)
P.print(
    "printed_arc",
    r2(CX - 8.83, 12.87, CX + 8.83, 30.53),
    "M3",
    centre=r2(CX, 21.7),
    r_outer=8.83,
    w_centre=0.5,
    w_ends=0.5,
    arcs=[dict(a0=0, a1=360)],
    color=WHITE,
    note="white ring",
)
word("BROWSE", 187.0, 33.15, 11.2)
P.print("printed_text", r2(183.4, 42.65, 190.4, 44.45), "TOP", text="BACK", size_mm=1.8, color=WHITE, on="mixer.back")
word("MASTER", 187.05, 57.25, 10.4)
word("CUE VOL", 187.3, 81.2, 9.7)
for yc in (67.3, 91.4):
    ticks(CX, yc)
    say("MIN", CX - 7.6, yc + 8.45, CX - 4.2, yc + 9.8)
    say("MAX", CX + 4.1, yc + 8.45, CX + 8.2, yc + 9.8)
frame(179.9, 130.4, 194.1, 134.2, t="SHIFT")
word("SHIFT", 187.0, 132.35, 7.5)
P.brand([171.9, 148.4, 202.0, 157.4], "TOP", "maker logo")
P.brand([174.1, 164.8, 199.0, 170.8], "TOP", "software partner logo")
P.brand([172.0, 178.4, 201.9, 182.1], "TOP", "product name in the maker's lettering")
for w_, L_ in ((0.7, (0, 5, 10)), (0.35, (1, 2, 3, 4, 6, 7, 8, 9))):
    P.print(
        "printed_lines",
        [164.4, 202.2, 209.75, 220.3],
        "TOP",
        points=[r2(164.75 + 4.465 * i, a, 164.75 + 4.465 * i, b) for i in L_ for a, b in ((202.3, 209.85), (213.05, 220.3))],
        line_mm=w_,
        color=WHITE,
        note="crossfader scale",
    )
P.print(
    "printed_icon",
    [154.0, 210.7, 156.6, 212.4],
    "TOP",
    icon="arrow left",
    outline=[[154.0, 211.55], [156.6, 210.7], [156.6, 212.4]],
    color=BLUE,
)
P.print(
    "printed_icon",
    [217.5, 210.7, 220.1, 212.4],
    "TOP",
    icon="arrow right",
    outline=[[220.1, 211.55], [217.5, 210.7], [217.5, 212.4]],
    color=BLUE,
)
# words beside the left edge that name the sockets of the left end
P.print(
    "printed_icon",
    [2.8, 27.1, 5.1, 32.4],
    "TOP",
    icon="USB trident, its round foot toward the player",
    outlines=[
        [[3.75, 28.0], [4.05, 28.0], [4.05, 31.3], [3.75, 31.3]],
        [[3.45, 28.1], [3.9, 27.1], [4.35, 28.1]],
        [[3.4, 31.6], [3.65, 31.15], [4.15, 31.15], [4.4, 31.6], [4.15, 32.3], [3.65, 32.3]],
        [[2.8, 28.7], [3.5, 28.7], [3.5, 29.4], [2.8, 29.4]],
        [[4.45, 28.3], [5.1, 28.3], [5.1, 28.95], [4.45, 28.95]],
    ],
    color=WHITE,
)
hp = [4.5, 89.6]
P.print(
    "printed_icon",
    [2.5, 87.9, 6.5, 92.0],
    "TOP",
    icon="headphones",
    outlines=[
        [
            r2(hp[0] + r * math.sin(math.radians(t)), hp[1] - r * math.cos(math.radians(t)))
            for r, T_ in ((2.0, range(-125, 126, 25)), (1.5, range(125, -126, -25)))
            for t in T_
        ],
        [[3.25, 90.0], [4.3, 90.0], [4.3, 91.95], [3.6, 91.6], [3.25, 91.0]],
        [[4.7, 90.0], [5.75, 90.0], [5.75, 91.0], [5.4, 91.6], [4.7, 91.95]],
    ],
    color=WHITE,
)
down("MASTER", 3.85, 5.65, 50.1, 61.0)
down("CUE MIX", 3.85, 5.65, 103.5, 114.2)
down("MIC VOL", 3.85, 5.65, 171.5, 182.2)
down("MIC", 3.85, 5.65, 193.5, 198.0)
say("CUE", 4.1, 95.9, 8.0, 97.2)
say("PGM", 4.1, 120.9, 8.2, 122.2)
for O in (
    [[4.1, 98.4], [5.2, 98.4], [4.3, 102.6]],
    [[4.3, 115.2], [5.2, 119.5], [4.1, 119.5]],
    [[7.6, 171.1], [10.2, 182.9], [7.5, 182.9]],
):
    P.print(
        "printed_icon",
        r2(min(p[0] for p in O), min(p[1] for p in O), max(p[0] for p in O), max(p[1] for p in O)),
        "TOP",
        icon="wedge: more or less",
        outline=O,
        color=WHITE,
    )
# the joint between the two shells, drawn as a dark line on the walls
P.print(
    "printed_path",
    [0.0, 13.5, 225.0, 23.6],
    "M3",
    face="left",
    points=[[0.3, 23.27], [202.5, 23.27], [212.0, 13.77], [224.7, 13.77]],
    line_mm=0.53,
    color="#0a0a0b",
    role="groove",
    note="not print: the joint between upper and lower shell, a groove 0.5 mm wide",
)
P.print(
    "printed_path",
    [0.0, 13.5, w, 23.6],
    "HERO",
    face="front",
    points=[[0.4, 13.77], [186.4, 13.77], [195.9, 23.27], [w - 0.4, 23.27]],
    line_mm=0.53,
    color="#0a0a0b",
    role="groove",
    note="not print: the same joint on the front wall",
)

# ---- 6. proof and words --------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP", "work/flat.json", note="straight maker picture; tall pieces lean toward the rear by 0.17 mm per mm of height"
    )
NOTE = "The maker picture is put together from parts: this camera fits the marks of the mixer and the inner deck edges only; toward the ends the picture is 1 to 3 mm off."
for k, f in (("HERO", "work/cam-hero.json"), ("SERAHERO", "work/cam-sera.json"), ("SERATOP", "work/cam-seratop.json")):
    if os.path.exists(f"{P.raw}/{f}"):
        P.camera_file(k, f, note=NOTE)
P.gaps = [
    "Size: the maker publishes none for the Slate. Depth 225 is from a review of the Slate 4 (same end view in the shared manual), the width follows from the straight maker picture, +-1.5 mm. The listed 480 x 280 x 35 mm is about the shop's box.",
    "No picture of the bottom was found (searched shops, reviews, used units): screws, vents, label and the x places of the four feet are unknown; feet x is an estimate, +-12 mm.",
    "No picture of the rear wall and none of the right end was found: both are taken as plain walls, with the joint line high.",
    "No picture of the inside or of single spare parts was found.",
    "Looked for pictures on: serato.com, woot.com, bax-shop, bonedo, djworx, digitaldjtips, gearjunkies, 123dj, thomann, amazon, Yahoo Auctions Japan, 17 shops and magazines by the kit's search; used units on eBay and Reverb are kept as links only (the sites refuse our tool).",
    "Real photos show the Slate 4 only: four of them were solved together (up to 75 printed marks each, rows from the drawing, columns free; median error 0.5 px of a 2000 px picture, about 0.1 mm). The outlines of knob, caps, keys, pad and jog laid over two of them fit within about 0.5 mm. Heights of knobs, caps, keys, pads and jog were measured on it; the manual, the pictures and the pieces are shared by both units.",
    "The maker's pictures of the Slate are retouched: its straight and its angled picture disagree by 1 to 2.6 mm in x between decks and mixer. The straight one is used, so x places of whole groups may be off by 1 mm.",
    "Left end: the manual draws the Slate 4. On the straight Slate picture the words and the parts that stand out lie up to 5 mm elsewhere, so the places along the edge follow that picture (+-1.2 mm); sizes and heights are from the drawing. The security slot could not be checked (+-4 mm).",
    "Two builds: all maker pictures of the Slate (also HERO and TOP, used here for the places) show an early one with lower knobs (13.4 to 14 mm) and caps (14 to 14.5 mm), a browse knob with 12 flutes like the others and, on the side picture, a 3.5 mm headphone jack in the order slot, USB, phono, phono, knob, small jack, knob, large jack. The unit in the reviews (Slate 4) and the end view in the manual have knobs of 17.3, caps of 16.8, a finely ribbed browse knob and a 6.35 mm headphone jack. The packet builds that later version; no photo of a real Slate was found that proves it for the 2-channel unit. body.early_build has the other numbers.",
    "Bare weight is not published (shop weight with box 3.0 kg). Wall thickness, depth of openings, depth of the scoops in the jog rim are estimates.",
    "Dotted fields behind FILTER, MASTER and CUE VOL: dot size and pitch are estimates from a close-up.",
    "Two pages (zzounds, desertcart) showed a bot check and were then opened once more with another tool; nothing from them is used.",
    "The kit has no form for variants: the Slate 4 is described in dossier body.variant_slate_4, with places from its own left edge.",
]
P.brief = dict(
    summary="Slim dark grey 2-channel controller, 373 x 225 x 25 mm on four flat feet: two 115 mm jogs with silver scalloped rims, 16 milky pads, tall fluted knobs, keys with lit windows; all sockets on the left end. Slate 4 (4-channel): every difference with places is in dossier.json, body.variant_slate_4. Early build with lower knobs and caps, as on the maker pictures: body.early_build.",
    start_from="pioneer-dj-ddj-sb3 for the way of building; no piece is shared.",
    new_shapes=[
        "Tall fluted knob in an open hole.",
        "Fader cap with hollow flanks and a line over both ends.",
        "Jog rim with nine soft scoops.",
        "Two-shell case whose joint steps down in front.",
    ],
    slate_4="Same pieces, wider case, two more mixer columns, two deck switches: see dossier.json, body.variant_slate_4.",
)
P.play = [
    "CUE, PLAY, SYNC under each jog; SYNC with SHIFT turns sync off.",
    "PAD MODE steps through the modes in the white fields under the pads: HOT CUE, MANUAL, AUTO, SAMPLER, ROLL, HOT LOOP, SLICER, BANK.",
    "VINYL switches scratching; with SHIFT slip mode.",
    "KEY LOCK keeps the pitch; with SHIFT changes the pitch range.",
    "FX1 to FX3 switch effects, with SHIFT choose them; LEVEL sets the amount, with SHIFT the beats.",
    "BROWSE turns through the lists, BACK steps back, LOAD puts a track on a deck.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
