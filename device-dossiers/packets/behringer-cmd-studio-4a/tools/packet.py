"""Behringer CMD Studio 4a packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
x right from the left edge, y from the rear edge toward the player, heights from the top face unless the text says 'above the desk'.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "behringer-cmd-studio-4a"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
QSG, IMG, AF = (
    "manual/8849652973598.pdf",
    "empowertribe_Image_BE_0700-AAC_CMD-STUDIO-4a_",
    "audiofanzine_behringer-cmd-studio-4a-",
)

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source("COVER", QSG, page=1, title="Quick start guide p.1: top view drawing without call-outs (vector)", tag="drw", tol=0.2)
P.source("CALL", QSG, page=6, title="Quick start guide p.6: top view with call-outs", tag="drw", tol=0.3)
P.source("REAR_D", QSG, page=7, title="Quick start guide p.7: front connections and rear view drawing", tag="drw", tol=0.4)
P.source("TEXT", QSG, page=8, title="Quick start guide p.8 and 9: what the controls do")
P.source("SPEC", QSG, page=10, title="Quick start guide p.10: specifications")
P.source("BRO", "manual/205364-original.pdf", page=4, title="Product information document p.4: specifications")
P.source("TOP", IMG + "Top_XL.png", title="Maker picture, straight down, 2,000 px (3.979 px per mm)", tag="photo", tol=0.25)
P.source(
    "LEFT", IMG + "Left_XL.png", title="Maker picture, three-quarter view, left end in front, 2,000 px", tag="photo", tol=0.2
)
P.source(
    "RIGHT", IMG + "Right_XL.png", title="Maker picture, three-quarter view, right end in front, 2,000 px", tag="photo", tol=0.2
)
P.source(
    "REAR", IMG + "Rear_XL.png", title="Maker picture, straight at the rear, 2,000 px (3.981 px per mm)", tag="photo", tol=0.25
)
P.source(
    "REAL_LATE", AF + "3119612.jpg", title="Owner's photo from above, 4,032 px: later production (24 scallops, fluted knobs)"
)
P.source("REAL_LATE2", AF + "3119610.jpg", title="Owner's second photo of the same later unit, 4,032 px")
P.source(
    "REAL_TOP", AF + "3211379.jpg", title="Owner's photo from above, 4,032 px: earlier production (round dimples, smooth knobs)"
)
P.source("REAL_FRONT", AF + "3211380.jpg", title="Owner's photo from the front, 4,032 px, earlier production")
P.source("REAL_REAR", AF + "3211381.jpg", title="Owner's photo from the rear, 4,032 px, earlier production")
P.source("LIT", "audiofanzine_2460580.jpg", title="Owner's photo in the dark: every key lit, in its own colour")
P.source("LIT2", "audiofanzine_1473982.jpg", title="Owner's photo by day: keys lit orange")
P.source("UNLIT", "audiofanzine_1473983.jpg", title="Owner's photo by day: the same unit switched off")
T = P.drawing("work/top1.json", "COVER")

# ---- how the pictures give numbers -----------------------------------------------------------------------------------------
top = lambda v, how=None, tol=0.25: photo(v, "TOP", how, tol)
two = lambda v, how=None, tol=0.2: photo(
    v,
    "LEFT",
    (how or "") + "; the same in both three-quarter pictures (LEFT and RIGHT, cameras solved on 116 printed marks, 0.05 mm)",
    tol,
)
HTOP = 41.95
rx = lambda px: round(251 + (999.8 - px) / 3.981, 2)  # rear picture: pixel column to x, the unit seen from behind
rz = lambda row: round(HTOP - (row - 72.5) / 3.981, 2)  # pixel row to height above the desk
fz = lambda h: round(HTOP + h, 2)  # front wall: height below the top face to height above the desk
at_rear = lambda px, row, how, tol=0.2: (photo(rx(px), "REAR", how, tol), photo(rz(row), "REAR", how, tol))
at_front = lambda x, h, how, tol=0.2: (
    photo(x, "LEFT", how + "; front wall laid flat in both three-quarter pictures", tol),
    photo(fz(h), "LEFT", how + "; front wall laid flat in both three-quarter pictures", tol),
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(502, "SPEC", "19.8 in; the drawing and the straight picture are scaled to it"), drw(
    305.42,
    "COVER",
    "case without the front knobs, drawing scaled to 502 mm wide in both directions; the straight picture gives 305.25",
    0.3,
)
H, FOOT = photo(HTOP, "REAR", "desk to top face: 38.05 case plus 3.9 foot", 0.3), photo(
    3.9, "REAR", "3.8 to 3.9 under the case; the sisters DC-1 and MM-1 give 4.03 and 4.05", 0.2
)
LID, GROOVE = photo(3.1, "REAR", "light band above the dark joint", 0.1), photo(0.8, "REAR", "dark joint under the lid", 0.1)
CASE = float(H - FOOT - LID - GROOVE)  # height of the lower case, 34.15
P.identity = dict(
    brand="Behringer",
    model="CMD Studio 4a",
    maker="Behringer (Music Tribe / Empower Tribe), maker number 0700-AAC",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2013, "the CMD series was new in the 2013 reviews of its sisters; the maker's page gives no date", 1),
    status="on the maker's product page on 31 December 2026",
    colours=["black"],
    naming="Two decks at a time, four virtual decks (keys A, B, C, D). Not the CMD Studio 2a, which is smaller.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(5.5, "lid corner", 0.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(317, "SPEC", "12.5 in, with the two front knobs"),
        height_mm=pub(59, "SPEC", "2.3 in, desk to fader caps"),
        weight_kg=pub(2.7, "SPEC", "6.0 lbs"),
    ),
    measured=dict(
        lower_case_height=CASE,
        lid_height=LID,
        joint_height=GROOVE,
        wall_lean_each_side_mm=photo(1.85, "REAR", "from the joint to the bottom", 0.15),
        bottom_edge_r=photo(2.9, "REAR", "lower corners", 0.4),
        front_knobs_beyond_the_case=top(12.4, "end of MIX and VOLUME", 0.3),
        phono_sockets_beyond_the_case=top(3.24, "ends of the four sockets", 0.15),
    ),
    feet=dict(
        count=6,
        size_mm=[37, 38],
        centres_mm=[[x, y] for y in (31, 274) for x in (36.3, 251.0, 465.7)],
        note="x and width from the straight rear picture; the depth and the places front to back are estimates",
    ),
    engine=dict(
        body_color="#1d1d1e",
        face_color="#1d1d1e",
        top_color="#232324",
        legend_color="#ececee",
        top_roughness=0.45,
        top_metalness=0.35,
        wall_draft_mm=1.85,
        top_plate_lip_mm=3.1,
    ),
)
P.materials = [
    dict(
        part="lid",
        material="aluminium look, brushed (metal or foil: est)",
        finish="black, hairlines run front to back",
        color="#2b2b2c",
        src="REAL_LATE",
    ),
    dict(part="lower case", material="plastic (est)", finish="fine matt grain, black", color="#1d1d1e", src="REAL_REAR"),
    dict(
        part="key bodies", material="milky plastic", finish="light grey when off, lit from inside", color="#a9b0b2", src="UNLIT"
    ),
    dict(part="jog plates", material="plastic", finish="black, fine matt texture", color="#262627", src="REAL_LATE"),
]
P.specs = dict(
    power="external adapter, 12 V DC, 1000 mA",
    audio="24 bit audio interface, two stereo outputs and headphones",
    weight_kg=2.7,
    jog="touch sensitive plate, 150 mm class",
    faders="100 mm pitch, 60 mm channel, 45 mm crossfader (the 45 is measured on its scale)",
    keys="two-colour or multi-colour lighting",
    src="SPEC, BRO",
)
P.io = [
    dict(panel="rear", what="DC IN, 12 V 1000 mA", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="OUTPUTS 1 and 2, RCA", count=4),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
]
P.check("rear edge to the ends of the front knobs", 317.65, 317, "SPEC", 0.5)
P.check("desk to the top of the channel fader caps", float(H) + 16.56, 59, "SPEC", 1.5)
P.check(
    "case depth: drawing against the straight picture (1214.6 px at 3.979 px per mm), both scaled to 502 mm wide",
    305.42,
    305.25,
    "TOP",
    0.3,
)
P.check("pitch fader travel, from the end marks of its scale", 99.85, 100, "SPEC", 0.5)
P.check("channel fader travel, from the end marks of its scale", 59.95, 60, "BRO", 0.5)

# ---- case ----------------------------------------------------------------------------------------------------------------
LEAN, BR = 1.85, 2.9
CURVE = [
    [
        round(LEAN * (1 - BR * (1 - math.sin(math.radians(a))) / CASE) + BR * (1 - math.cos(math.radians(a))), 3),
        round(BR * (1 - math.sin(math.radians(a))), 3),
    ]
    for a in (90, 72, 54, 36, 18, 0)
]
P.part(
    "lower_case",
    "Lower case: floor and four leaning walls",
    "chassis",
    dict(w=W, d=D, h=H - FOOT - LID),
    dims=dict(
        wall_lean_each_side=photo(LEAN, "REAR", "x 0 at the joint, 1.85 at the bottom", 0.15),
        bottom_edge_r=photo(BR, "REAR", "lower corners", 0.4),
        corner_r=top(5.5, "seen from above", 0.5),
        joint_h=GROOVE,
        joint_depth=photo(1.0, "REAR", "step in the outline at both ends", 0.2),
        wall_thickness=est(2.5, "usual wall of a moulded case; no picture shows the inside", 1),
    ),
    profile=dict(
        what="rounded box that leans in toward the bottom, dark joint on top; heights from its underside, 3.9 above the desk",
        base="underside of the case",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[dict(inset=CURVE + [[0, CASE], [1.0, CASE + 0.01], [1.0, CASE + float(GROOVE)]], w=float(W), d=float(D), r=5.5)],
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#1d1d1e",
    finish="fine matt grain, black",
    detail=[
        "All four walls lean in by 3.1 degrees toward the bottom; the lower edge is round.",
        "A dark joint 0.8 mm high runs all round under the lid.",
        "The front and rear walls are plain: no sunk panel. Everything on them is printed or let in.",
        "The solid shape only gives the outside; the real unit is hollow.",
    ],
    refs=[
        ("REAR", "outline, joint and feet"),
        ("LEFT", "front wall and right end"),
        ("RIGHT", "front wall and left end"),
        ("REAL_REAR", "real unit, rear"),
        ("REAL_FRONT", "real unit, front"),
    ],
    build=[
        "Loft from the bottom outline to the joint, corners 5.5 mm.",
        "Round the lower edge 2.9 mm.",
        "Cut the joint 1 mm deep.",
        "Hollow it, cut the holes for the sockets.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "whether the bottom is a plate of its own"],
)
P.part(
    "top_cover",
    "Lid with the brushed top",
    "plate",
    dict(w=W, d=D, h=LID),
    dims=dict(
        corner_r=top(5.5, "outer corner", 0.5),
        rim_w=two(1.2, "smooth rim outside the fine line round the brushed field", 0.2),
        edge_r=est(0.4, "the upper edge catches a fine light line", 0.2),
    ),
    look=dict(type="plate"),
    material="aluminium look, brushed (metal or foil: est)",
    colour="#2b2b2c",
    finish="brushed, hairlines run front to back, satin black; the 1.2 mm rim is smooth",
    detail=["A fine dark line 1.2 mm inside the edge parts the brushed field from the rim.", "No screw is visible from above."],
    refs=[
        ("COVER", "outline, openings and printing"),
        ("TOP", "brushing and rim"),
        ("REAL_LATE", "real brushed lid close up"),
        ("UNLIT", "real lid by day"),
    ],
    build=[
        "Flat plate 3.1 mm high, corners 5.5 mm, fine bevel.",
        "Cut one opening for every key, knob and fader.",
        "Brushed normal map, lines parallel to the ends.",
    ],
    unknown=["real thickness: only the edge can be seen"],
)
P.part(
    "foot",
    "Foot, square with round corners",
    "foot",
    dict(
        w=photo(37.0, "REAR", "x 17.8 to 54.8", 0.4),
        d=est(38, "not visible; the feet of the sister MM-1 are 37.8 x 38.2 in its own packet", 1.5),
        h=FOOT,
    ),
    dims=dict(corner_r=est(9, "round corner of the sister's foot", 1.5), side_lean=photo(0.6, "REAR", "each side leans in", 0.2)),
    profile=dict(
        what="rounded pad, heights from the desk",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[dict(inset=[[1.2, 0], [0.7, 0.3], [0.5, 0.9], [0, float(FOOT)]], w=37.0, d=38.0, r=9.0)],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#121212",
    finish="matt",
    refs=[("REAR", "three feet from behind, the front row behind them"), ("REAL_REAR", "real unit standing on its feet")],
    build=["Rounded pad with a rounded sole edge."],
    unknown=["depth", "screw in the foot: the sisters have one"],
)

# ---- knobs ---------------------------------------------------------------------------------------------------------------
KNOB = [
    [0, 1.5],
    [7.12, 1.5],
    [7.12, 4.0],
    [7.0, 8.0],
    [6.77, 11.0],
    [6.35, 13.0],
    [6.1, 13.8],
    [5.4, 14.25],
    [4.0, 14.65],
    [2.0, 15.0],
    [0, 15.1],
]
DOT = lambda z: dict(cyl=[1.3, 0.35], at=[-1.1, -4.6, z], colour="#f4f4f6")
kn = dict(dia=two(14.24, "foot of the knob"), h=two(15.1, "top of the dome"))
KREF = [
    ("LEFT", "side outline"),
    ("RIGHT", "side outline"),
    ("REAR", "row of knobs from behind"),
    ("REAL_FRONT", "the same smooth knobs on a real unit"),
    ("REAL_LATE", "the later knob: fluted, spun metal top"),
]
LATER = "Later production (owner's photos REAL_LATE): the same places, but a gloss black fluted knob with a spun metal disc on top and a white line from the middle to the edge."
P.part(
    "knob",
    "Smooth knob with a white dot",
    "knob",
    kn,
    look=dict(type="knob", style="smooth", cap_color="#2a2a2b", body_color="#222223"),
    dims=dict(
        collar_dia=two(9.5, "dark collar under the knob", 0.5),
        gap_under_knob=two(1.5, "air between lid and knob", 0.3),
        dia_at_8=two(14.0),
        dia_at_13=two(12.7),
        dot_dia=two(1.3, "white dot", 0.15),
        dot_from_centre=two(4.7, "white dot, triangulated 14.65 above the lid"),
        opening_dia=est(9.6, "the lid closes round the collar", 0.6),
    ),
    profile=dict(
        what="turned body, slightly domed top, dark collar below; heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.2,
        solids=[dict(cyl=[9.5, 1.6], colour="#0a0a0a"), dict(rz=KNOB), DOT(14.42)],
    ),
    material="plastic, soft matt",
    colour="#262627",
    finish="matt black, white dot let in",
    detail=["No ribs. The white dot sits near the edge of the dome.", LATER],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual range; the lid shows no end marks", 30)),
    mount="push fit (est)",
    refs=KREF,
    build=["Revolve the outline.", "Dark collar 9.5 mm wide under it.", "White dot 1.3 mm, flush."],
    unknown=["shaft"],
)
P.part(
    "browse_knob",
    "BROWSE knob, no dot",
    "encoder",
    dict(kn),
    look=dict(type="encoder", style="smooth", cap_color="#2a2a2b", body_color="#222223"),
    dims=dict(
        collar_dia=two(9.5, "dark collar", 0.5),
        gap_under_knob=two(1.5, "air under the knob", 0.3),
        opening_dia=est(9.6, "the lid closes round the collar", 0.6),
    ),
    profile=dict(
        what="the same turned body as the other knobs, without the dot",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.2,
        solids=[dict(cyl=[9.5, 1.6], colour="#0a0a0a"), dict(rz=KNOB)],
    ),
    material="plastic, soft matt",
    colour="#262627",
    finish="matt black",
    detail=["Turns without end.", LATER],
    motion=dict(kind="rotate", axis="z", endless=True),
    mount="push fit (est)",
    refs=[
        ("LEFT", "side outline, no dot"),
        ("COVER", "drawn without a pointer"),
        ("REAL_FRONT", "real unit"),
        ("TEXT", "browse dial"),
    ],
    build=["The knob without its dot."],
    unknown=["whether it can be pressed: the guide names an ENTER key for that"],
)
P.part(
    "front_knob",
    "MIX and VOLUME knob at the front",
    "knob",
    dict(dia=top(14.1, "seen from above"), protrude=top(12.4, "beyond the case edge", 0.3)),
    look=dict(type="knob", style="smooth", cap_color="#2a2a2b", body_color="#222223"),
    dims=dict(
        full_length=two(15.1, "same outline as the top knobs"),
        recess_dia=two(14.9, "dark ring: the round hole in the wall"),
        out_of_the_wall=two(13.1, "the wall leans, so the knob stands 12.1 to 12.4 beyond the lid edge"),
        dot_dia=two(1.3, "white dot", 0.15),
        dot_from_centre=two(4.8, "white dot"),
    ),
    profile=dict(
        what="the knob of the top, sunk about 2 mm into a round hole; heights count from the vertical plane through the lid edge",
        base="plane of the front edge",
        c="photo",
        src="TOP",
        tol=0.3,
        solids=[
            dict(cyl=[14.9, 0.6], at=[0, 0, -1.75], colour="#050505"),
            dict(rz=[[r, round(h - 2.8, 2)] for r, h in KNOB]),
            DOT(11.62),
        ],
    ),
    material="plastic, soft matt",
    colour="#262627",
    finish="matt black, white dot",
    detail=["The hole in the wall is 0.35 mm wider all round than the knob.", LATER],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "two dots below the knob mark the ends", 20)),
    refs=[
        ("TOP", "seen from above, beyond the front edge"),
        ("LEFT", "side and cap"),
        ("RIGHT", "side and cap"),
        ("REAL_FRONT", "real unit"),
        ("REAR_D", "drawing with call-outs 1 and 2"),
    ],
    build=["Copy the knob, turn it to the front.", "Cut a 14.9 mm hole and let it in 2 mm."],
    unknown=["shaft"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
KH = two(3.17, "52 legends triangulated, 3.10 to 3.21", 0.05)
ORANGE, BLUE, MAGENTA, GREEN = "#ffa24a", "#6dd5ff", "#fe86fe", "#71e96d"
OFF = "Off: light grey milky body (about #a9b0b2), black field, grey lettering (UNLIT, REAL_LATE)."


def key(id, name, outer, inner, light, refs, bt, note, same_as=None, **kw):
    a, b = T[outer], T[inner]
    w, d, r = float(a.w), float(a.h), float(a.r)
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=a.h, h=KH, corner_r=a.r),
        look=dict(type="button", style="framed", light=light),
        same_as=same_as,
        dims=dict(
            field_w=b.w,
            field_d=b.h,
            field_corner_r=top(0.8, "inner corner", 0.3),
            frame_w=drw(bt, "COVER", "light edge between the black field and the outside", 0.2),
            opening_w=est(w + 0.5, "narrow dark gap round the key", 0.3),
            opening_d=est(d + 0.5, "narrow dark gap round the key", 0.3),
            opening_corner_r=est(r + 0.25, "follows the key", 0.3),
            top_bevel=two(0.4, "light upper edge", 0.15),
        ),
        profile=dict(
            what="milky block with a black printed field on top; heights from the lid, it goes on 1.5 mm below it",
            base="lid",
            c="photo",
            src="LEFT",
            tol=0.15,
            solids=[
                dict(inset=[[0, -1.5], [0, 2.77], [0.12, 3.05], [0.4, 3.17]], w=w, d=d, r=r, colour=light, glow=0.35),
                dict(box=[float(b.w), float(b.h), 0.05], r=0.8, at=[0, 0, 3.14], colour="#141415"),
            ],
        ),
        material="milky plastic, black print on top",
        colour="#a9b0b2",
        finish="satin",
        light=dict(colour=light, where="the milky edge all round and the lettering; the black field stays dark"),
        detail=[OFF, note] + kw.pop("detail", []),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        mount="stands in its opening, switch below (est)",
        refs=refs,
        build=[
            "Rounded block, corners as given, upper edge 0.4 mm.",
            "Black field printed on top, lettering left clear.",
            "Light it from inside.",
        ],
        unknown=["gap between key and opening", "what is below the lid"],
        **kw,
    )


KR = [
    ("COVER", "plan, frame and lettering"),
    ("TOP", "lit, from above"),
    ("LEFT", "height"),
    ("LIT", "lit in the dark"),
    ("UNLIT", "switched off"),
]
MULTI = "Orange in the maker's picture; the owner's photo in the dark (LIT) shows keys of this kind in orange and in blue."
key("key_wide", "Wide low key (FX, arrows, ENTER, LOAD)", "F549", "F550", ORANGE, KR, 1.07, MULTI)
key("key_small", "Small key (hot cues, KILL, PHONES, FX ASSIGN, LOCK, PITCH BEND)", "F683", "F684", ORANGE, KR, 1.1, MULTI)
key("key_square", "Square key (C, D, LOOP ON/OFF)", "F561", "F562", ORANGE, KR, 1.5, MULTI)
key("key_deck", "Square key (A, B)", "F561", "F562", BLUE, KR, 1.5, "Shown blue in the maker's picture.", same_as="key_square")
key("key_cue", "Large key, CUE", "F661", "F662", MAGENTA, KR, 1.5, "Lights magenta.")
key("key_play", "Large key, PLAY / PAUSE", "F661", "F662", GREEN, KR, 1.5, "Lights green.", same_as="key_cue")
key("key_sync", "Large key, SYNC", "F661", "F662", ORANGE, KR, 1.5, MULTI, same_as="key_cue")
P.part(
    "key_scratch",
    "SCRATCH key, round",
    "button",
    dict(dia=top(13.7, "lit disc", 0.2), h=two(2.7, "upper edge matched in both pictures", 0.2)),
    dims=dict(opening_dia=two(14.4, "dark ring at its foot", 0.4), top_bevel=two(0.35, "rounded edge", 0.15)),
    look=dict(type="button", style="lit_full round_icon", light="#ffd761", hole_dia=14.4),
    light=dict(colour="#ffd761", where="the whole disc"),
    profile=dict(
        what="plain milky disc, heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.2,
        solids=[dict(rz=[[0, -1.5], [6.95, -1.5], [6.95, 2.2], [6.8, 2.52], [6.5, 2.7], [0, 2.7]], colour="#ffd761", glow=0.5)],
    ),
    material="milky plastic",
    colour="#dfe5e2",
    finish="satin, no print",
    detail=["Off: plain white disc. Lit: orange-yellow in the maker's picture, orange to red in the owner's photos."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[
        ("TOP", "lit, from above"),
        ("LEFT", "height"),
        ("RIGHT", "height"),
        ("REAL_LATE", "real key switched off, close up"),
        ("LIT", "lit"),
    ],
    build=["Revolve the disc.", "Light it from inside."],
    unknown=["what is below the lid"],
)

# ---- jog wheels ----------------------------------------------------------------------------------------------------------
JREF = [
    ("LEFT", "outline at an angle"),
    ("RIGHT", "outline at an angle"),
    ("TOP", "circles from above"),
    ("REAL_LATE", "real scalloped wheel"),
    ("REAL_FRONT", "the earlier rim with round dimples"),
]
RING = [[75.9, 0], [80.15, 0], [80.05, 0.6], [79.4, 1.3], [78.2, 2.0], [76.9, 2.38], [76.2, 2.46], [75.9, 2.4], [75.9, 0]]
P.part(
    "jog_ring",
    "Gloss ring round the jog wheel",
    "ring",
    dict(dia=T["F709"].w, h=two(2.46, "inner edge")),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=two(151.8, "inner edge", 0.4),
        top_edge_dia=two(152.4, "highest line"),
        opening_dia=est(153, "the cover opens under the ring", 2),
    ),
    profile=dict(what="quarter-round ring, heights from the lid", base="lid", c="photo", src="LEFT", tol=0.2, rz=RING),
    material="plastic",
    colour="#0b0b0c",
    finish="high gloss black",
    detail=["Rises from the lid in a round curve to 2.46 mm beside the wheel. It stands still; the wheel turns inside it."],
    refs=JREF,
    build=["Revolve the curve."],
    unknown=["how it is fixed"],
)
A0 = 87.2
# a ball stands on its lowest point: middle 14.81 up, radius 13.11
SCOOPS = [
    dict(
        ball=26.22,
        at=[round(83.94 * math.cos(math.radians(A0 + 15 * i)), 3), round(83.94 * math.sin(math.radians(A0 + 15 * i)), 3), 1.7],
        cut=True,
    )
    for i in range(24)
]
P.part(
    "jog_rim",
    "Jog wheel, scalloped rim",
    "jog",
    dict(
        dia=two(151.0, "foot of the wall", 0.3),
        top_dia=two(140.6, "upper end of the slope", 0.3),
        h=two(14.04, "lip round the plate", 0.2),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped",
        scallops=24,
        scallop_len_mm=14.8,
        top_finish="satin",
        top_color="#262627",
        rim_color="#1b1b1c",
        top_ring=dict(inner_dia=136.8, outer_dia=140.6, color="#1b1b1c"),
    ),
    dims=dict(
        ridge_dia=two(150.4, "sharp line between wall and slope"),
        ridge_h=two(9.0, "sharp line"),
        slope_top_h=two(13.3),
        lip_dia=two(137.0, "groove round the plate", 0.3),
        scallop_count=top(24, "counted on the picture", 0),
        scallop_pitch_deg=top(15, "360 / 24", 0.1),
        first_scallop_deg=two(A0, "from +x toward the player, left wheel; the wheel can stand anywhere", 0.5),
        scallop_w=two(14.8, "at the ridge", 0.4),
        scallop_low_h=two(4.8, "lowest point on the wall", 0.3),
        scallop_high_h=two(12.7, "highest point on the slope", 0.3),
        scallop_ball_dia=two(
            26.2,
            "ball that cuts such a hollow, its middle 83.94 from the axis and 14.81 up; its edge was drawn on six hollows",
            0.6,
        ),
        scallop_depth=two(2.6, "at the ridge", 0.4),
    ),
    profile=dict(
        what="turned rim with 24 round hollows on the ridge, heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.25,
        solids=[
            dict(
                rz=[
                    [0, 0.2],
                    [75.5, 0.2],
                    [75.2, 8.9],
                    [75.05, 9.15],
                    [70.5, 13.2],
                    [70.1, 13.4],
                    [69.0, 13.95],
                    [68.6, 14.04],
                    [68.5, 13.3],
                    [0, 13.3],
                ]
            )
        ]
        + SCOOPS,
    ),
    material="plastic",
    colour="#161617",
    finish="satin to gloss black",
    detail=[
        "The hollows sit on the ridge: half in the wall, half in the slope.",
        "Earlier production: the same wheel with round dimples about 8 mm wide in the slope in place of the hollows (REAL_FRONT, REAL_TOP).",
        "The oldest pictures show a silver spun plate (link in images.json).",
    ],
    motion=dict(kind="rotate", axis="z", endless=True),
    refs=JREF,
    build=[
        "Revolve the outline.",
        "Cut 24 balls round the ridge, 15 degrees apart.",
        "Lay the plate into the top.",
        "Set the wheel in the gloss ring with a hairline gap.",
    ],
    unknown=["bearing", "inside of the wheel"],
)
P.part(
    "jog_plate",
    "Jog wheel, touch plate",
    "jog",
    dict(dia=two(136.8, "edge of the disc", 0.3), h=est(1.2, "thin disc; only its edge can be seen", 0.6)),
    look=dict(type="jog_wheel", style="plate", top_finish="satin", top_color="#262627"),
    dims=dict(
        seam_dia=two(129.16, "fine circle, 129.1 on the real unit as well", 0.2), top_above_lid=two(14.5, "left wheel", 0.3)
    ),
    profile=dict(
        what="flat disc with a fine circular groove, heights from its own underside",
        c="photo",
        src="LEFT",
        tol=0.3,
        rz=[[0, 0], [68.4, 0], [68.4, 0.95], [68.2, 1.05], [64.75, 1.2], [64.68, 1.05], [64.48, 1.05], [64.41, 1.2], [0, 1.2]],
    ),
    material="plastic",
    colour="#262627",
    finish="black, fine matt texture (real units); the maker's picture shows faint turned lines",
    detail=["A circular line 3.8 mm inside the edge, no other print."],
    refs=[
        ("TOP", "circles"),
        ("LEFT", "edge and line"),
        ("REAL_LATE", "real texture and wear"),
        ("REAL_TOP", "real unit from above"),
    ],
    build=["Disc with a fine groove at radius 64.6."],
    unknown=["real thickness"],
)

# ---- faders --------------------------------------------------------------------------------------------------------------
FRONTC = [[-9.4, 1.0], [9.4, 1.0], [8.65, 15.9], [8.45, 16.4], [8.1, 16.56], [-8.1, 16.56], [-8.45, 16.4], [-8.65, 15.9]]
SIDEC = [
    [-4.25, 1.0],
    [4.25, 1.0],
    [2.78, 15.2],
    [2.6, 15.85],
    [2.1, 16.38],
    [1.4, 16.56],
    [-1.4, 16.56],
    [-2.1, 16.38],
    [-2.6, 15.85],
    [-2.78, 15.2],
]
grow = lambda pts, e=0.05: [[round(x + math.copysign(e, x), 3), round(z + (e if z > 1.1 else 0), 3)] for x, z in pts]


def capshape(drop=0.0):
    low = lambda pts: [[x, round(max(z - drop, 0.05), 3)] for x, z in pts]
    return [
        dict(pts=low(FRONTC), d=9.4, within=dict(pts=low(SIDEC), d=20, turn=90)),
        dict(pts=low(grow(FRONTC)), d=1.3, colour="#f2f2f4"),
    ]


rear = lambda v, how=None, tol=0.2: photo(v, "REAR", how, tol)
CDIM = dict(
    top_w=two(17.1, "flat top"),
    top_d=rear(5.5, "just below the round shoulders, crossfader cap seen from its end", 0.2),
    shoulder_r=rear(1.3, "round upper edges", 0.3),
    line_w=two(1.3, "white line", 0.15),
)
CREF = [
    ("LEFT", "cap at an angle"),
    ("RIGHT", "cap at an angle"),
    ("TOP", "from above"),
    ("REAL_LATE", "real caps close up"),
    ("REAL_FRONT", "real caps"),
]
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=two(18.8, "foot"),
            d=two(8.4, "foot"),
            h=two(16.56, "top"),
            color="#161617",
            finish="satin",
            line=True,
            line_color="#f2f2f4",
        )
    ),
    look=dict(type="channel_fader", shape="fin"),
    dims=dict(base_above_panel=two(1.0, "gap under the cap", 0.3), **CDIM),
    profile=dict(
        what="wedge shared by the front and the side outline; a white line over the top and down both ends; heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.2,
        solids=capshape(),
    ),
    material="plastic",
    colour="#161617",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(59.95, "COVER", "end marks of the scale", 0.2)),
    mount="push fit on the slider lever (est)",
    refs=CREF,
    build=["Loft from the foot to the top.", "White line 1.3 mm wide over the top and down both ends."],
    unknown=["inside of the cap"],
)
P.part(
    "crossfader_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=two(18.8, "foot", 0.3),
            d=two(8.4, "foot", 0.3),
            h=two(13.3, "top; 13.2 in the straight rear picture as well: this cap sits 3.3 mm lower than the others", 0.3),
            color="#161617",
            finish="satin",
            line=True,
            line_color="#f2f2f4",
        )
    ),
    same_as="fader_cap",
    look=dict(type="crossfader", shape="fin"),
    dims=dict(base_above_panel=est(0.05, "its foot reaches the lid in the maker's pictures", 0.5), **CDIM),
    profile=dict(
        what="the channel cap, pushed 3.3 mm deeper; heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.5,
        solids=capshape(3.26),
    ),
    material="plastic",
    colour="#161617",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="x", travel_mm=drw(44.93, "COVER", "end marks of the scale", 0.2)),
    mount="push fit on the slider lever (est)",
    refs=CREF,
    detail=["Seen from its end the upper edges are round and the white line lies in a shallow groove."],
    build=["The channel cap turned by 90 degrees."],
    unknown=["inside of the cap"],
)
S1 = [(10.2, 0.6), (10.2, 2.2), (9.9, 2.6), (8.2, 3.0), (6.8, 3.7), (5.6, 5.2), (4.6, 7.5), (3.9, 10), (3.6, 11.2), (3.2, 11.6)]
SADDLE = [[-y, z] for y, z in S1] + [[y, z] for y, z in S1[::-1]]
ENDS = [[-8.6, 0.6], [8.6, 0.6], [8.6, 3.0], [8.15, 11.3], [7.9, 11.6], [-7.9, 11.6], [-8.15, 11.3], [-8.6, 3.0]]
P.part(
    "pitch_cap",
    "Pitch fader cap, saddle shape",
    "fader_cap",
    dict(
        cap=dict(
            w=two(17.2, "foot"),
            d=two(20.4, "foot"),
            h=two(11.6, "ridge"),
            color="#161617",
            finish="satin",
            line=True,
            line_color="#f2f2f4",
        )
    ),
    look=dict(type="pitch_fader", shape="saddle"),
    dims=dict(
        base_above_panel=two(0.6, "gap under the cap", 0.3),
        ridge_w=two(16.3),
        ridge_d=two(6.8, "between the two upper edges", 0.3),
        line_w=two(0.8, "white line", 0.15),
        low_edge_h=two(2.2, "upright edge at the front and rear", 0.3),
    ),
    profile=dict(
        what="saddle seen from the side, slightly narrower at the ridge; white line across the ridge and down both sides; heights from the lid",
        base="lid",
        c="photo",
        src="LEFT",
        tol=0.25,
        solids=[dict(side=SADDLE, w=20, within=dict(pts=ENDS, d=24)), dict(pts=grow(ENDS), d=0.8, colour="#f2f2f4")],
    ),
    material="plastic",
    colour="#161617",
    finish="satin black, white line",
    detail=[
        "The two hollow sides fit a fingertip.",
        "The line runs over the ridge and down both ends on the real cap (REAL_LATE); the maker's picture shows it only on the ridge.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=drw(99.85, "COVER", "end marks of the scale", 0.2)),
    mount="push fit on the slider lever (est)",
    refs=[("LEFT", "side curve"), ("RIGHT", "side curve"), ("TOP", "from above"), ("REAL_LATE", "real cap close up")],
    build=["Extrude the side curve.", "Narrow it toward the ridge.", "White line 0.8 mm."],
    unknown=["inside of the cap"],
)
SW, SD = float(T["F15"].w), float(T["F15"].h)
ring4 = lambda w, d, dy=0.0: [[-w / 2, dy - d / 2], [w / 2, dy - d / 2], [w / 2, dy + d / 2], [-w / 2, dy + d / 2]]
P.part(
    "pitch_strip",
    "Gloss strip under the pitch fader",
    "panel",
    dict(w=T["F15"].w, d=T["F15"].h, h=two(0.05, "level with the lid", 0.05)),
    look=dict(type="panel"),
    dims=dict(corner_r=T["F15"].r, slit_w=T["F16"].w, slit_d=T["F16"].h),
    profile=dict(
        what="flat strip with the slit of the fader",
        c="drw",
        src="COVER",
        tol=0.2,
        solids=[dict(xy=ring4(SW, SD), holes=[ring4(2.283, float(T["F16"].h), float(T["F16"].y - T["F15"].y))], h=0.05)],
    ),
    material="plastic or gloss print (est)",
    colour="#0c0c0d",
    finish="gloss black, mirrors the room; not brushed",
    detail=["Its gloss against the brushed lid is clear on every real photo."],
    refs=[("COVER", "outline and slit"), ("REAL_LATE", "gloss strip close up"), ("TOP", "darker, not brushed")],
    build=["Thin strip, corners 2 mm, slit 2.3 mm."],
    unknown=["whether it is a plate or a print"],
)
P.part(
    "meter_window",
    "Level meter window",
    "lens",
    dict(w=T["F63"].w, d=T["F63"].h, h=est(0.05, "level with the lid", 0.2)),
    look=dict(type="led_meter", style="smoked window"),
    dims=dict(
        corner_r=T["F63"].r,
        opening_w=T["F63"].w,
        opening_d=T["F63"].h,
        opening_corner_r=T["F63"].r,
        leds_below_window_top=two(1.24, "the bars, triangulated", 0.2),
        led_w=drw(2.99, "COVER", "drawn bar", 0.2),
        led_d=drw(1.0, "COVER", "drawn bar", 0.2),
        led_pitch=drw(3.17, "COVER", "15 rows", 0.02),
        glow_w=top(5.0, "lit bar with its glow"),
        glow_d=top(2.2, "lit bar with its glow"),
    ),
    profile=dict(
        what="smoked window over a dark floor; heights from the lid",
        base="lid",
        c="drw",
        src="COVER",
        tol=0.2,
        solids=[
            dict(box=[float(T["F63"].w), float(T["F63"].h), 0.4], r=2.0, at=[0, 0, -1.8], colour="#050505"),
            dict(box=[float(T["F63"].w), float(T["F63"].h), 0.35], r=2.0, at=[0, 0, -0.3], colour="#111112", alpha=0.35),
        ],
    ),
    light=dict(colour="top 3 red, 12 yellow", count=30),
    material="smoked plastic",
    colour="#111112",
    finish="satin, almost black",
    detail=[
        "Two columns of 15 bars. Off, the bars show through as small grey dashes (REAL_LATE).",
        "The maker's picture lights 13 rows: the lowest red one and 12 yellow ones. The red of the two rows above is taken from the sister MM-1, which has the same meter.",
    ],
    refs=[
        ("COVER", "window and 30 bars"),
        ("TOP", "lit, 13 rows"),
        ("REAL_LATE", "real window, off"),
        ("LEFT", "depth of the bars"),
    ],
    build=["Window flush with the lid.", "30 bars 1.24 mm below its top.", "Dark floor."],
    unknown=["real thickness of the window"],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------
rear = lambda v, how=None, tol=0.2: photo(v, "REAR", how, tol)
P.part(
    "rca",
    "RCA output socket",
    "socket",
    dict(dia=rear(8.2, "metal shell"), protrude=top(3.24, "ends of the sockets beyond the rear edge", 0.15)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        recess_dia=rear(10.5, "dark ring round the shell"),
        insert_dia=rear(5.0, "coloured insert"),
        hole_dia=rear(3.1, "middle hole"),
    ),
    profile=dict(
        what="shell with coloured insert, heights from the vertical plane through the rear edge",
        base="plane of the rear edge",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(rz=[[0, -3.0], [2.5, -3.0], [2.5, 3.0], [1.55, 3.0], [1.55, -1.0], [0, -1.0]]),
            dict(
                rz=[[3.3, -3.0], [4.1, -3.0], [4.1, 3.0], [3.9, 3.24], [3.4, 3.24], [3.3, 3.0], [3.3, -3.0]],
                colour="#c9cacb",
                metal=True,
            ),
            dict(cyl=[10.5, 1.5], at=[0, 0, -2.6], colour="#060606"),
        ],
    ),
    material="nickel-plated shell, coloured plastic insert",
    colour="#e9eaea",
    finish="shiny metal",
    standard="rca-jack",
    refs=[
        ("REAR", "four sockets straight on"),
        ("TOP", "their ends beyond the edge"),
        ("REAL_REAR", "order white, red, white, red"),
        ("REAR_D", "drawing"),
    ],
    build=["Shell, insert, centre hole."],
    unknown=["contact spring inside"],
    detail=[
        "Seen from behind, left to right: white, red (1), white, red (2) on the real unit and in the guide. The maker's rendered picture swaps the colours."
    ],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(12.05, "metal shell"), hgt=rear(11.0, "metal shell"), recess=est(1.0, "its mouth lies just inside the wall", 0.8)
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(tongue_w=est(5.6, "standard part", 0.3)),
    profile=dict(
        what="metal frame with the two cut upper corners and a white tongue; heights from the plane of the rear edge",
        base="plane of the rear edge",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(
                xy=[[-6.02, 5.5], [6.02, 5.5], [6.02, -3.3], [4.0, -5.5], [-4.0, -5.5], [-6.02, -3.3]],
                holes=[[[-4.3, 4.0], [4.3, 4.0], [4.3, -2.4], [2.9, -3.9], [-2.9, -3.9], [-4.3, -2.4]]],
                h=2.6,
                at=[0, 0, -3.2],
            ),
            dict(box=[12.0, 11.0, 0.4], at=[0, 0, -3.4], colour="#050505"),
            dict(box=[5.6, 3.2, 2.0], at=[0, 0, -3.1], colour="#e6e6e6"),
        ],
    ),
    material="steel",
    colour="#b9babb",
    finish="metal",
    standard="usb-b-receptacle",
    refs=[("REAR", "straight on"), ("REAL_REAR", "real unit"), ("REAR_D", "drawing")],
    build=["Use the standard part."],
)
P.part(
    "dc_jack",
    "DC power socket",
    "socket",
    dict(w=rear(9.5, "black block"), hgt=rear(11.6, "black block"), recess=est(1.0, "just inside the wall", 0.8)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=rear(6.3, "round mouth"),
        hole_above_middle=rear(1.0, "the hole sits above the middle of the block"),
        pin_dia=est(2.1, "usual pin", 0.4),
    ),
    profile=dict(
        what="black block with a round mouth and a pin; heights from the plane of the rear edge",
        base="plane of the rear edge",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(box=[9.5, 11.6, 3.0], r=0.4, at=[0, 0, -3.5]),
            dict(cyl=[6.3, 5], at=[0, -1.0, -2.4], cut=True),
            dict(cyl=[2.1, 1.9], at=[0, -1.0, -2.5], colour="#b8b8ba", metal=True),
        ],
    ),
    material="plastic",
    colour="#0b0b0c",
    finish="satin black",
    refs=[("REAR", "straight on"), ("REAL_REAR", "real unit, with 12 V 1000 mA"), ("REAR_D", "drawing")],
    build=["Block with a round hole and a centre pin."],
    unknown=["pin width"],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=rear(6.9, "slot"), hgt=rear(2.9, "slot"), recess=est(4, "usual depth of such a slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    standard="kensington-slot",
    material="opening in the wall",
    colour="#030303",
    finish="dark",
    profile=dict(
        what="dark opening, heights from the plane of the rear edge",
        base="plane of the rear edge",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[dict(box=[6.9, 2.9, 1.0], r=1.2, at=[0, 0, -1.7])],
    ),
    refs=[("REAR", "straight on"), ("REAL_REAR", "real unit"), ("REAR_D", "drawing")],
    build=["Cut the slot 6.9 x 2.9 mm, ends rounded."],
)
P.part(
    "rca_screw",
    "Screw of the RCA block",
    "screw",
    dict(dia=rear(5.9, "head"), h=est(2.0, "usual pan head; it reaches 0.2 beyond the lid edge in TOP", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.0, "cross recess, half the head", 0.5)),
    material="steel, black",
    colour="#1a1a1b",
    finish="satin black",
    refs=[("REAR", "two heads above the sockets"), ("TOP", "heads just beyond the rear edge"), ("REAL_REAR", "real unit")],
    build=["Pan head with a cross recess."],
    unknown=["thread and length"],
)
P.part(
    "phones_jack",
    "6.35 mm headphone socket",
    "socket",
    dict(
        dia=top(10.8, "ring seen from above", 0.2), protrude=top(0.65, "beyond the case edge; 1.5 out of the leaning wall", 0.2)
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(hole_dia=two(6.35, "dark hole", 0.3)),
    profile=dict(
        what="black collar with the hole; heights from the plane of the front edge",
        base="plane of the front edge",
        c="photo",
        src="LEFT",
        tol=0.3,
        solids=[dict(rz=[[0, -2.5], [5.4, -2.5], [5.4, 0.35], [5.1, 0.65], [3.6, 0.65], [3.2, 0.3], [3.2, -2.0], [0, -2.0]])],
    ),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    standard="jack-6.35",
    refs=[
        ("LEFT", "collar at an angle"),
        ("RIGHT", "collar at an angle"),
        ("TOP", "collar beyond the edge"),
        ("REAL_FRONT", "real unit"),
        ("REAR_D", "drawing, call-out 3"),
    ],
    build=["Collar 10.8 mm, rounded edge, 6.35 mm hole."],
    unknown=["contacts inside"],
)

# ---- places: case ----------------------------------------------------------------------------------------------------------
P.place("lower_case", "body", float(W) / 2, float(D) / 2, FOOT)
P.place("top_cover", "cover", float(W) / 2, float(D) / 2, H - LID, parent="body")
for n, x in (("left", 36.3), ("middle", 251.0), ("right", 465.7)):
    for m, y in (("rear", 31.0), ("front", 274.0)):
        P.place(
            "foot",
            f"foot_{m}_{n}",
            photo(x, "REAR", "three feet from behind", 0.4),
            est(y, "the front row shows behind the rear row; its rear edge is near y 255", 8),
            0,
            parent="body",
        )

# ---- places: decks ---------------------------------------------------------------------------------------------------------
WHITE = "#ececee"


def legend(id, text, inner, light, icon=None):
    """the lettering of a key: the box round the drawn letters, printed on the key"""
    b = T[inner]
    q = T.box(float(b.x0) + 0.4, float(b.y0) + 0.4, float(b.x1) - 0.4, float(b.y1) - 0.4)
    if icon:
        P.print("printed_icon", [q.x0, q.y0, q.x1, q.y1], "COVER", on=id, color=light, **icon)
    else:
        P.text(text, q, on=id, color=light)


def put(part, id, f, sec, name, text=None, light="#ffd05c", ref=None, icon=None, **kw):
    n = int(f[1:])
    inner = f"F{n + 1}"
    P.put(
        part,
        id,
        T[f],
        sec,
        name,
        **({"cap_text": text} if text else {}),
        light={"key_deck": BLUE, "key_cue": MAGENTA, "key_play": GREEN}.get(part, ORANGE),
        **({"manual_ref": ref} if ref else {}),
        **kw,
    )
    legend(id, text, inner, light, icon)


tri = lambda x0, y0, x1, y1, left: (
    [[x1, y0], [x0, (y0 + y1) / 2], [x1, y1]] if left else [[x0, y0], [x1, (y0 + y1) / 2], [x0, y1]]
)


def arrow(id, f, left, part="key_wide", sec="mixer", name="", **kw):
    b = T[f"F{int(f[1:]) + 1}"]
    q = T.box(float(b.x0) + 0.4, float(b.y0) + 0.4, float(b.x1) - 0.4, float(b.y1) - 0.4)
    P.put(part, id, T[f], sec, name, cap_icon="arrow_left" if left else "arrow_right", light=ORANGE, **kw)
    P.print(
        "printed_icon",
        [q.x0, q.y0, q.x1, q.y1],
        "COVER",
        on=id,
        icon="triangle, corners slightly rounded",
        outline=tri(*(float(q[k]) if isinstance(q, dict) else float(getattr(q, k)) for k in ("x0", "y0", "x1", "y1")), left),
        color="#ffd05c",
    )


arrow("mixer.browse_left", "F549", True, sec="deck_left", name="Browse, back", manual_ref="browse")
arrow("mixer.browse_right", "F547", False, sec="deck_left", name="Browse, forward", manual_ref="browse")
put("key_wide", "mixer.enter", "F553", "deck_left", "Enter", "ENTER")
P.put("browse_knob", "mixer.browse", T["F775"], "deck_left", "Browse", label="BROWSE")
P.put("knob", "mixer.main", T["F789"], "deck_right", "Main level", label="MAIN", manual_ref="4")
DECKS = dict(
    deck_left=dict(
        fx=("F578", "F575", "F572", "F568"),
        knobs=("F771", "F769", "F763", "F765"),
        n=1,
        loop=("F583", "F581", "F587"),
        keys=(("A", "F561"), ("C", "F565")),
        lock="F639",
        scratch=63.416,
        jog=("F709", 126.72),
        hot=("F683", "F680", "F677", "F696", "F692", "F688", "F685", "F698"),
        dele="F694",
        cue="F661",
        play="F666",
        sync="F671",
        bend=("F657", "F655"),
        strip="F15",
        slot="F16",
        cap=233.8,
        load="F612",
        assign=("F624", "F621"),
        eq=("F792", "F798", "F804"),
        kill=("F627", "F739", "F751"),
        phones="F807",
        fslot="F9",
        fcap=215.6,
    ),
    deck_right=dict(
        fx=("F867", "F864", "F861", "F857"),
        knobs=("F785", "F783", "F777", "F779"),
        n=2,
        loop=("F872", "F870", "F876"),
        keys=(("B", "F893"), ("D", "F895")),
        lock="F902",
        scratch=438.667,
        jog=("F827", 375.10),
        hot=("F996", "F993", "F990", "F1007", "F1005", "F1001", "F998", "F1009"),
        dele="F1018",
        cue="F966",
        play="F971",
        sync="F976",
        bend=("F986", "F984"),
        strip="F909",
        slot="F910",
        cap=186.6,
        load="F597",
        assign=("F609", "F606"),
        eq=("F12", "F795", "F801"),
        kill=("F633", "F745", "F757"),
        phones="F809",
        fslot="F8",
        fcap=237.4,
    ),
)
for s, q in DECKS.items():
    n = q["n"]
    for i in range(4):
        P.put("knob", f"{s}.fx_amount_{i + 1}", T[q["knobs"][i]], s, f"FX {n}, knob {i + 1}")
        put("key_wide", f"{s}.fx_{i + 1}", q["fx"][i], s, f"FX {n}, key {i + 1}", str(i + 1))
    arrow(f"{s}.loop_half", q["loop"][0], True, sec=s, name="Loop, shorter")
    arrow(f"{s}.loop_double", q["loop"][1], False, sec=s, name="Loop, longer")
    put("key_square", f"{s}.loop_on", q["loop"][2], s, "Loop on / off", "ON / OFF")
    for t, f in q["keys"]:
        put(
            "key_deck" if t in "AB" else "key_square",
            f"{s}.deck_{t.lower()}",
            f,
            s,
            f"Deck {t}",
            t,
            light="#a8ecff" if t in "AB" else "#ffd05c",
        )
    put("key_small", f"{s}.lock", q["lock"], s, "Key lock", "LOCK")
    P.put(
        "key_scratch",
        f"{s}.scratch",
        (drw(q["scratch"], "COVER", "round key"), drw(80.432, "COVER", "round key")),
        s,
        "Scratch",
        label="SCRATCH",
    )
    P.place("jog_ring", f"{s}.jog_ring", T[q["jog"][0]].x, T[q["jog"][0]].y, H, parent="cover")
    P.put("jog_rim", f"{s}.jog", T[q["jog"][0]], s, "Jog wheel")
    P.place("jog_plate", f"{s}.jog_plate", T[q["jog"][0]].x, T[q["jog"][0]].y, H + 13.3, parent=f"{s}.jog")
    for i, f in enumerate(q["hot"]):
        put("key_small", f"{s}.hot_cue_{i + 1}", f, s, f"Hot cue {i + 1}", str(i + 1))
    put("key_small", f"{s}.hot_cue_del", q["dele"], s, "Delete hot cue", "DEL")
    put("key_cue", f"{s}.cue", q["cue"], s, "Cue", "CUE", light="#ffb4ff")
    b = T[f"F{int(q['play'][1:]) + 1}"]
    g = T.box(float(b.x0) + 0.4, float(b.y0) + 0.4, float(b.x1) - 0.4, float(b.y1) - 0.4)
    P.put("key_play", f"{s}.play", T[q["play"]], s, "Play / pause", cap_icon="play_pause", light=GREEN)
    gx, gy0, gy1 = float(g.x0), float(g.y0), float(g.y1)
    bars = [[round(float(g.x1) - e, 2), round(float(g.x1) - e + 0.8, 2)] for e in (2.37, 0.8)]
    P.print(
        "printed_icon",
        [g.x0, g.y0, g.x1, g.y1],
        "COVER",
        on=f"{s}.play",
        icon="play and pause",
        text="PLAY / PAUSE sign",
        color="#b8ffb0",
        outlines=[[[gx, gy0], [bars[0][0] - 1.1, (gy0 + gy1) / 2], [gx, gy1]]]
        + [[[a, gy0], [c, gy0], [c, gy1], [a, gy1]] for a, c in bars],
    )
    put("key_sync", f"{s}.sync", q["sync"], s, "Sync", "SYNC")
    put("key_small", f"{s}.bend_down", q["bend"][0], s, "Pitch bend down", "−")
    put("key_small", f"{s}.bend_up", q["bend"][1], s, "Pitch bend up", "+")
    sl = T[q["slot"]]
    P.place("pitch_strip", f"{s}.pitch_strip", T[q["strip"]].x, T[q["strip"]].y, H, parent="cover")
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (T[q["strip"]].x, top(q["cap"], "where the cap stands in the maker's pictures")),
        s,
        "Pitch",
        slot=dict(x=sl.x, y0=sl.y0, y1=sl.y1, w=sl.w),
    )
    c = n
    put("key_wide", f"mixer.load_{c}", q["load"], "mixer", f"Load, deck {c}", "LOAD")
    for i, f in enumerate(q["assign"]):
        put("key_small", f"mixer.fx_assign_{c}_{i + 1}", f, "mixer", f"FX {i + 1} on channel {c}", str(i + 1))
    for f, k, t, y in zip(q["eq"], q["kill"], ("HIGH", "MID", "LOW"), (63.946, 99.466, 134.913)):
        P.put(
            "knob",
            f"mixer.{t.lower()}_{c}",
            (drw(221.515 if c == 1 else 280.484, "COVER", f"{f}, knob centre"), drw(y, "COVER", f"{f}, knob centre")),
            "mixer",
            f"{t}, channel {c}",
            label=t,
        )
        put("key_small", f"mixer.kill_{t.lower()}_{c}", k, "mixer", f"Kill {t}, channel {c}", "KILL")
    put("key_small", f"mixer.phones_{c}", q["phones"], "mixer", f"Headphones, channel {c}", "PHONES")
    sl = T[q["fslot"]]
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (sl.x, top(q["fcap"], "where the cap stands in the maker's pictures")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=sl.x, y0=sl.y0, y1=sl.y1, w=sl.w),
    )
P.put(
    "meter_window",
    "mixer.level_meter",
    T["F63"],
    "mixer",
    "Main level",
    leds=dict(
        count=15,
        pitch=3.17,
        y0=31.605,
        columns=[248.465, 253.535],
        w=2.99,
        d=1.0,
        colors=["#f5474a"] * 3 + ["#f6f04a"] * 12,
        shape="rect",
    ),
)
P.put(
    "crossfader_cap",
    "mixer.crossfader",
    (top(238.9, "where the cap stands in the maker's pictures"), T["F10"].y),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=T["F10"].y, x0=T["F10"].x0, x1=T["F10"].x1, w=T["F10"].h),
)

# ---- places: rear and front --------------------------------------------------------------------------------------------------
P.put("lock_slot", "rear.lock", at_rear(181.25, 163.75, "middle of the slot"), "rear", "Security slot", face="rear")
P.put(
    "dc_jack",
    "rear.dc",
    at_rear(343, 164.25, "middle of the block"),
    "rear",
    "Power, 12 V DC",
    face="rear",
    label="DC IN",
    manual_ref="5",
)
P.put("usb_b", "rear.usb", at_rear(412.5, 165, "middle of the shell"), "rear", "USB", face="rear", label="USB", manual_ref="6")
for i, (px, style, side) in enumerate(
    ((478, "rca_white", "left"), (533, "rca_red", "right"), (598.5, "rca_white", "left"), (654, "rca_red", "right"))
):
    P.put(
        "rca",
        f"rear.out_{i // 2 + 1}_{side}",
        at_rear(px, 154.8, "middle of the socket"),
        "rear",
        f"Output {i // 2 + 1}, {side}",
        face="rear",
        style=style,
        manual_ref=str(7 + i // 2),
    )
for i, px in enumerate((505.7, 626)):
    x, z = at_rear(px, 118.7, "screw head")
    P.place("rca_screw", f"rear.screw_{i + 1}", x, 1.8, z, face="rear", parent="body")
P.put(
    "front_knob",
    "front.mix",
    at_front(411.0, -22.2, "middle of the round hole"),
    "front",
    "Headphones: mix of cue and main",
    face="front",
    label="MIX",
    manual_ref="1",
)
P.put(
    "front_knob",
    "front.volume",
    at_front(441.4, -22.2, "middle of the round hole"),
    "front",
    "Headphones: volume",
    face="front",
    label="VOLUME",
    manual_ref="2",
)
P.put(
    "phones_jack",
    "front.phones",
    at_front(471.5, -22.7, "middle of the collar", 0.3),
    "front",
    "Headphones",
    face="front",
    manual_ref="3",
)

# ---- printing: top -------------------------------------------------------------------------------------------------------------
for t, *b in (
    ("BROWSE", 23.3, 8.2, 37.2, 11.6),
    ("FX 1", 123.2, 9.0, 130.1, 12.2),
    ("FX 2", 371.5, 9.0, 379.1, 12.2),
    ("MAIN", 467.2, 9.0, 476.1, 12.2),
    ("FX ASSIGN", 212.8, 29.3, 230.1, 32.7),
    ("FX ASSIGN", 271.8, 29.3, 289.1, 32.7),
    ("LOOP", 137.5, 51.4, 146.1, 54.7),
    ("LOOP", 355.6, 51.4, 364.3, 54.7),
    ("SCRATCH", 55.6, 66.9, 70.9, 70.3),
    ("SCRATCH", 431.0, 66.9, 446.3, 70.3),
    ("HIGH", 217.5, 73.3, 225.4, 76.7),
    ("HIGH", 276.5, 73.3, 284.4, 76.7),
    ("MID", 218.3, 108.9, 224.7, 112.1),
    ("MID", 277.3, 108.9, 283.7, 112.1),
    ("LOW", 217.8, 144.3, 225.0, 147.7),
    ("LOW", 276.7, 144.3, 284.0, 147.7),
    ("HOT CUE", 119.6, 241.0, 133.6, 244.3),
    ("HOT CUE", 368.2, 241.0, 382.2, 244.3),
    ("PITCH BEND", 20.5, 277.1, 40.0, 280.5),
    ("PITCH BEND", 461.8, 277.1, 481.4, 280.5),
):
    P.text(t, T.box(*b), color=WHITE)
LW = 0.6
for f in (
    "F264",
    "F263",
    "F285",
    "F286",
    "F280",
    "F281",
    "F266",
    "F265",
    "F279",
    "F278",
    "F268",
    "F267",
    "F262",
    "F261",
    "F253",
    "F252",
    "F297",
    "F296",
    "F288",
    "F287",
    "F169",
    "F168",
    "F154",
    "F153",
):
    a, y = T[f], float(T[f].y)
    P.print("printed_line", [a.x0, y - LW / 2, a.x1, y + LW / 2], "COVER", color=WHITE, line_mm=LW)
EQY = (63.946, 99.466, 134.913)
for x in (221.515, 280.484):
    for y in EQY:
        P.print(
            "printed_dots",
            [x - 0.5, y - 8.2, x + 0.5, y - 7.2],
            "COVER",
            points=[[x, round(y - 7.66, 2)]],
            dot_mm=1.0,
            color=WHITE,
        )
        P.print(
            "printed_dots",
            [x - 5.2, y + 7.1, x + 5.2, y + 8.5],
            "COVER",
            points=[[round(x - 4.475, 2), round(y + 7.78, 2)], [round(x + 4.475, 2), round(y + 7.78, 2)]],
            dot_mm=1.4,
            color=WHITE,
        )
P.print("printed_dots", [465.7, 30.5, 477.6, 31.9], "COVER", points=[[466.4, 31.2], [476.9, 31.2]], dot_mm=1.4, color=WHITE)


def ticks(points, mm, **k):
    xs, ys = [p[i] for p in points for i in (0, 2)], [p[i] for p in points for i in (1, 3)]
    P.print(
        "printed_lines",
        [round(min(xs) - mm / 2, 2), round(min(ys) - mm / 2, 2), round(max(xs) + mm / 2, 2), round(max(ys) + mm / 2, 2)],
        "COVER",
        points=[[round(v, 2) for v in p] for p in points],
        line_mm=mm,
        color=WHITE,
        **k,
    )


for dx in (0.0, 441.134):
    lng, sht = (21.14, 27.93, 32.75, 39.53), (22.92, 27.93, 32.75, 37.76)
    big, small = [162.395, 212.32, 262.245], [166.93 + 4.538 * i for i in range(10)] + [216.86 + 4.538 * i for i in range(10)]
    for ys, xs, mm in ((big, lng, 0.65), (small, sht, 0.27)):
        for a, b in ((xs[0], xs[1]), (xs[2], xs[3])):
            ticks([[a + dx, y, b + dx, y] for y in ys], mm, level=0.05)
for dx in (0.0, 58.971):
    big, small = [196.315, 226.275, 256.225], [200.59 + 4.281 * i for i in range(6)] + [230.56 + 4.281 * i for i in range(6)]
    for ys, xs, mm in ((big, (211.06, 218.63, 224.4, 231.97), 0.65), (small, (212.9, 218.63, 224.4, 230.12), 0.27)):
        for a, b in ((xs[0], xs[1]), (xs[2], xs[3])):
            ticks([[a + dx, y, b + dx, y] for y in ys], mm)
for xs, y4, mm in (
    ([228.535, 250.995, 273.465], (269.08, 276.65, 282.42, 289.99), 0.65),
    ([233.115, 237.59, 242.06, 246.53, 255.47, 259.94, 264.415, 268.885], (270.93, 276.65, 282.42, 288.14), 0.27),
):
    for a, b in ((y4[0], y4[1]), (y4[2], y4[3])):
        ticks([[x, a, x, b] for x in xs], mm)
for x, t, y0, y1 in ((16.25, "-", 161.92, 162.87), (485.75, "-", 161.92, 162.87)):
    P.print(
        "printed_line", [x - 1.39, y0, x + 1.39, y1], "COVER", color=WHITE, line_mm=0.95, note="minus sign of the pitch fader"
    )
for x in (16.25, 485.75):
    P.print(
        "printed_icon",
        [x - 1.75, 260.5, x + 1.75, 264.0],
        "COVER",
        color=WHITE,
        icon="plus sign of the pitch fader",
        outlines=[
            [[x - 1.75, 261.78], [x + 1.75, 261.78], [x + 1.75, 262.73], [x - 1.75, 262.73]],
            [[x - 0.475, 260.5], [x + 0.475, 260.5], [x + 0.475, 264.0], [x - 0.475, 264.0]],
        ],
    )
P.text("DJ CONSOLE", T.box(286.2, 8.9, 306.3, 12.3), color=WHITE)
P.brand([199.2, 6.9, 283.0, 12.0], "COVER", "product name in the maker's own lettering, behind the LOAD keys")
P.brand([235.5, 162.2, 266.5, 187.4], "COVER", "maker's logo between the PHONES keys")
P.brand([460.6, 51.1, 483.5, 56.0], "COVER", "USB audio sign")


# ---- printing: rear (seen from behind) and front ---------------------------------------------------------------------------------
def rtext(t, p0, r0, p1, r1, **k):
    P.text(t, [rx(p1), rz(r1), rx(p0), rz(r0)], "REAR", face="rear", color=WHITE, **k)


rtext("DC IN", 325, 97, 360, 108)
rtext("USB", 400, 97, 424.5, 108)
rtext("12 V", 301, 126, 323.5, 135.5)
rtext("1000 mA", 339, 126, 385, 135.5)
P.print(
    "printed_lines",
    [rx(337), rz(133.5), rx(324), rz(128)],
    "REAR",
    face="rear",
    color=WHITE,
    line_mm=0.3,
    points=[[rx(337), rz(129.5), rx(324), rz(129.5)]] + [[rx(a + 3.2), rz(132.5), rx(a), rz(132.5)] for a in (324, 328.9, 333.8)],
    note="direct current sign: a line over three dashes",
)
rtext("OUTPUTS", 536, 97, 595, 108)
rtext("1", 503, 184, 510, 195)
rtext("2", 621, 184, 630, 195)
rtext("DJ CONSOLE", 1767, 169, 1958, 195)
for a, b in ((455, 531.5), (601, 677)):
    P.print(
        "printed_line",
        [rx(b), round(rz(102.7) - 0.3, 2), rx(a), round(rz(102.7) + 0.3, 2)],
        "REAR",
        face="rear",
        color=WHITE,
        line_mm=0.6,
    )
P.print(
    "printed_icon", [rx(429), rz(137), rx(395), rz(121)], "REAR", face="rear", color=WHITE, icon="USB trident (draw a plain one)"
)
P.print(
    "printed_icon",
    [rx(365), rz(208), rx(321), rz(195)],
    "REAR",
    face="rear",
    color=WHITE,
    icon="polarity sign: minus outside, plus in the middle",
    line_mm=0.3,
    outlines=[
        [
            [round(rx(c) + q * math.cos(math.radians(a)), 2), round(rz(201.5) + q * math.sin(math.radians(a)), 2)]
            for a in range(0, 360, 30)
        ]
        for c, q in ((325.7, 1.1), (344, 0.7), (359.3, 1.1))
    ]
    + [
        [[rx(a), rz(201.5)], [rx((a + b) / 2), rz(201.5)], [rx(b), rz(201.5)]]
        for a, b in ((330.2, 339), (347, 354.8), (323.5, 327.9), (357.1, 361.5))
    ],
)
P.print(
    "printed_icon",
    [rx(189), rz(151), rx(173.5), rz(130)],
    "REAR",
    face="rear",
    color=WHITE,
    icon="padlock",
    outlines=[
        [[rx(189), rz(151)], [rx(173.5), rz(151)], [rx(173.5), rz(140)], [rx(189), rz(140)]],
        [
            [rx(186.5), rz(140)],
            [rx(186.5), rz(130)],
            [rx(176), rz(130)],
            [rx(176), rz(140)],
            [rx(178.3), rz(140)],
            [rx(178.3), rz(132.5)],
            [rx(184.2), rz(132.5)],
            [rx(184.2), rz(140)],
        ],
    ],
)
P.brand([rx(139), rz(196), rx(40), rz(116)], "REAR", "maker's logo, left end of the rear wall", face="rear")
P.brand([rx(1730), rz(196), rx(780), rz(139)], "REAR", "product name in the maker's own lettering, 239 mm wide", face="rear")


def ftext(t, x0, h0, x1, h1):
    P.text(t, [x0, fz(h1), x1, fz(h0)], "LEFT", face="front", color=WHITE)


ftext("PHONES", 434.85, -5.65, 447.75, -8.75)
ftext("MIX", 407.55, -10.4, 414.2, -13.5)
ftext("VOLUME", 434.75, -10.4, 448.2, -13.5)
for a, b in ((403.2, 432.7), (450.2, 479.5)):
    P.print("printed_line", [a, fz(-7.45), b, fz(-6.85)], "LEFT", face="front", color=WHITE, line_mm=0.6)
hx, hz, hr = 471.85, fz(-9.6) - 2.45, 2.45
arc = lambda q: [
    [round(hx + q * math.cos(math.radians(a)), 2), round(hz + q * math.sin(math.radians(a)), 2)] for a in range(0, 181, 15)
]
cup = lambda x0, x1: [[x0, fz(-13.6)], [x1, fz(-13.6)], [x1, fz(-11.2)], [x0, fz(-11.2)]]
P.print(
    "printed_icon",
    [469.4, fz(-13.6), 474.3, fz(-9.6)],
    "LEFT",
    face="front",
    color=WHITE,
    icon="headphones",
    outlines=[arc(hr) + arc(1.75)[::-1], cup(469.4, 471.0), cup(472.7, 474.3)],
)
for x in (406.3, 415.9, 436.7, 446.4):
    P.print(
        "printed_dots",
        [x - 0.7, fz(-30.2), x + 0.7, fz(-28.8)],
        "LEFT",
        face="front",
        points=[[x, fz(-29.5)]],
        dot_mm=1.4,
        color=WHITE,
    )
P.brand([17.8, fz(-29.4), 42.6, fz(-10.4)], "LEFT", "maker's logo, left end of the front wall", face="front")

# ---- proof and words ---------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for k, f in (("LEFT", "left"), ("RIGHT", "right")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
marks = json.load(open(f"{P.raw}/work/real-points.json")) if os.path.exists(f"{P.raw}/work/real-points.json") else []
if marks:
    name = lambda m: " ".join(f"{n}{v:g}" for n, v in zip("xyz", m[:3]))
    P.camera(
        "REAL_LATE",
        {tuple(m[:3]): (m[3], m[4]) for m in marks},
        test=[name(m) for m in marks[::5]],
        name="Owner's photo from above, later production",
        note="solved on 57 printed words and key letters found by matching the maker's picture; no lens correction",
    )
P.gaps = [
    "Underside (bottom view): looked for on shops, used listings (Hard Off, Marktplaats, Yahoo Auctions Japan), owner photos and in the guide; no picture found. Number and width of the feet are seen from behind; their depth, their places front to back, screws, vents and the rating label are not known.",
    "Left end and right end: no straight picture (left view, right view) was found. Both three-quarter pictures show the ends plain, without print, grip or screw.",
    "Inside: no teardown, exploded view or service manual was found. Shafts, switches, boards and wall thickness are open.",
    "Two productions exist. Built here: the maker's current pictures (24 scallops, smooth knobs with a white dot). Owner's photos of one unit (REAL_LATE) show the scalloped wheel with fluted knobs and spun metal tops; owner's photos of other units (REAL_TOP, LIT2) show round dimples in the rim and smooth knobs. Everything else is in the same place.",
    "The right jog wheel stands 1.5 mm lower than the left one in the maker's rendered pictures (13.0 against 14.5). No reason for it is seen on the real units, so both are given 14.5.",
    "The crossfader cap is 3.3 mm lower than the channel caps in the maker's pictures of both productions (13.2 to 13.3 against 16.6); the owner's photos do not contradict it, but none is square enough to measure it.",
    "The colours of the four phono sockets are swapped in the maker's rendered rear picture. The real unit and the guide show white, red, white, red from left to right; that order is used.",
    "Red for the two top rows of the meter is an estimate: the maker's picture leaves them dark; the sister CMD MM-1 with the same 15 rows has three red ones.",
    "The published height of 59 mm fits the fader caps (58.5 measured); the published depth of 317 mm fits the case with the front knobs (317.7). The size 430 x 300 x 55 mm in the old list has no source and fits nothing.",
    "Adapter and USB cable in the box are only seen in owner's photos and are not measured.",
    "Spare parts: a shop lists a channel fader under the number Y00-00000-45462, but its page turns our tool away; it is kept as a link only.",
]
P.brief = dict(
    summary="Flat black two-deck controller, 502 x 305 mm, brushed lid, two 160 mm jog wheels with 24 scallops, milky keys with a black field that light at the edge.",
    start_from="The sisters behringer-cmd-mm-1, behringer-cmd-dc-1 and behringer-cmd-pl-1: same lid, joint, leaning walls, feet, knobs, keys and fader caps. The case height, key height and knob outline agree with them within 0.3 mm.",
    new_shapes=[
        "Jog wheel with 24 ball-shaped hollows on its ridge, in a gloss quarter-round ring.",
        "Saddle-shaped pitch cap on a gloss strip.",
        "Front knobs sunk 2 mm into round holes of a leaning wall.",
    ],
    finish="Lid: brushed front to back, satin black. Pitch strips and jog ring: gloss. Jog plate: matt texture. Keys off: light grey edge.",
)
P.play = [
    "The guide names the sections and explains only MIX, VOLUME, PHONES, MAIN and the sockets; the other lines follow the lettering.",
    "BROWSE, arrows, ENTER: find a track. LOAD: put it on the deck.",
    "A, B, C, D: choose the virtual deck.",
    "FX knobs and keys: effect amount and on or off. FX ASSIGN: send the channel to FX 1 or 2.",
    "Jog: scratch when SCRATCH is lit, else nudge.",
    "LOOP: shorter, longer, on or off.",
    "HOT CUE 1 to 8, DEL: jump points.",
    "CUE, PLAY/PAUSE, SYNC: transport.",
    "Pitch fader, LOCK, PITCH BEND: tempo.",
    "HIGH, MID, LOW with KILL, channel faders, crossfader: mix. PHONES: listen first.",
    "MIX and VOLUME at the front: headphones.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
