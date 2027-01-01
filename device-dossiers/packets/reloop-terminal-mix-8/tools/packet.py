"""Terminal Mix 8 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-terminal-mix-8", raw=os.environ.get("RAW", "/home/user/raw/reloop-terminal-mix-8"), kit=KIT)
MR = "reloop_228148_Reloop_"
P.source("TP", MR + "TP.jpg", title="Maker picture, straight-on top view, 2953 px, 4.93 px per mm", tag="photo", tol=0.35)
P.source("FR", MR + "FR.jpg", title="Maker picture, high front view, 2953 px", tag="photo", tol=0.4)
P.source("BA", MR + "BA.jpg", title="Maker picture, high rear view, 2953 px", tag="photo", tol=0.4)
P.source("PP", MR + "PP.jpg", title="Maker picture, three-quarter view, 2953 px")
P.source("AB1", MR + "AB1.jpg", title="Maker close-up, right deck: knobs, effect keys and pads")
P.source("AB2", MR + "AB2.jpg", title="Maker close-up, left deck: jog and pads")
P.source("AB3", MR + "AB3.jpg", title="Maker close-up, mixer with faders, meters and browse knob")
P.source("AB4", MR + "AB4.jpg", title="Maker close-up, rear left corner with the outputs")
P.source("AB5", MR + "AB5.jpg", title="Maker picture, low three-quarter view with the front wall and the right end")
P.source("AB6", MR + "AB6.jpg", title="Maker close-up, rear right corner with the AUX input")
P.source(
    "SA",
    "sera_reloop-tm8-top-down-angle-xl.jpg",
    title="Serato hardware page, high front view, keys unlit, 1800 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "SR",
    "sera_reloop-tm8-reverse-xl.jpg",
    title="Serato hardware page, level rear view, 1800 px, 3.04 px per mm",
    tag="photo",
    tol=0.35,
)
P.source("FLAT", "sera_reloop-tm8-top-down-flat-xl.jpg", title="Serato hardware page, straight-on top view, 1800 px")
P.source("LEVEL", "digitaldjtips_tm8-front.png", title="Review picture, level front view, 956 px", tag="photo", tol=0.7)
P.source(
    "B_PITCH",
    "bonedo_Reloop_Terminal_Mix_8_26_Pitch_LED-2048x1365.jpg",
    title="bonedo review photo: pitch fader, LED and pads close up",
)
P.source("B_CF", "bonedo_Reloop_Terminal_Mix_8_12_CF-2048x1229.jpg", title="bonedo review photo: crossfader cap close up")
P.source("B_BACK", "bonedo_Reloop_Terminal_Mix_8_9_BP_Close_Out-2048x1229.jpg", title="bonedo review photo: outputs close up")
P.source(
    "B_BACK2",
    "bonedo_Reloop_Terminal_Mix_8_10_BP_Close_-2048x1229.jpg",
    title="bonedo review photo: AUX input and ground screw close up",
)
P.source(
    "B_TRANS",
    "bonedo_Reloop_Terminal_Mix_8_22_Transportsektion-2048x1229.jpg",
    title="bonedo review photo: transport keys close up",
)
P.source("B_JOG", "bonedo_Reloop_Terminal_Mix_8_3_Jogwheel-2048x1229.jpg", title="bonedo review photo: jog wheel close up")
P.source(
    "B_METER", "bonedo_Reloop_Terminal_Mix_8_11_Channelmeter-2048x1229.jpg", title="bonedo review photo: level meters close up"
)
P.source(
    "B_BROWSE",
    "bonedo_Reloop_Terminal_Mix_8_20_Browserencoder-2048x1229.jpg",
    title="bonedo review photo: browse encoder close up",
)
P.source("B_EQ", "bonedo_Reloop_Terminal_Mix_8_21_Mixer_EQs_iB-2048x1229.jpg", title="bonedo review photo: mixer knobs close up")
P.source(
    "B_FRONT",
    "googleapis_Reloop_Terminal_Mix_8_7_FP_Last-2048x1229.jpg",
    title="bonedo review photo: front wall, left part, with the left end",
)
P.source(
    "B_FRONT2",
    "bonedo_Reloop_Terminal_Mix_8_4_FP_Close_CFSwitch-2048x1229.jpg",
    title="bonedo review photo: crossfader assign switches close up",
)
P.source(
    "QSG",
    "manual/rukovodstvo_polzovatelya_reloop_terminal_mix_8.pdf",
    page=8,
    title="Quick start guide p.8: front and rear with labels",
)
P.source(
    "SPEC",
    url="https://www.reloop.com/reloop-terminal-mix-8",
    title="Maker product page: dimensions 525 x 63 x 362 mm, 5.3 kg, connections",
    kind="page",
)
T = P.drawing("work/top.json", "TP")

W, D = pub(525, "SPEC"), photo(
    346,
    "TP",
    "rear edge to front edge of the case; the published 362 mm includes the ground screw and cable clip at the rear and the knobs at the front",
    1.5,
)
FOOT = est(2.6, "the published height 63 minus the measured case (41.4) and knobs (19.0); no picture shows the feet", 1.2)
BODY = photo(41.4, "SR", "lower wall edge to top face on the level rear view; 41.0 on the front picture", 0.5)
H = BODY + FOOT
HH, WW, DD = float(H), float(W), float(D)
EX, EY, EH = 275.0, 130.0, 1940.0  # where the camera of the straight-on picture stands (solved with four pictures)


def dn(s, z):  # a mark z mm above the panel on the straight-on picture -> its true place
    return (s.x + (EX - float(s.x)) * z / EH, s.y + (EY - float(s.y)) * z / EH)


Z = dict(key=1.35, pad=1.7, big=2.8, deck=2.4, knob=17.6, loop=16.4, large=18.6, jog=8.5, browse=12.2, cap=17.4, pitch=10.6)
P.identity = dict(
    brand="Reloop",
    model="Terminal Mix 8",
    maker="Reloop (Global Distribution GmbH)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=tp(2014, "B_BACK", "the maker pictures and the reviews are from 2014"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black with silver jog wheels"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.0, "TP", "corners as seen from above", 0.7),
    published=dict(
        width_mm=pub(525, "SPEC"),
        depth_mm=pub(362, "SPEC", "with the ground screw, sockets and front knobs"),
        height_mm=pub(63, "SPEC", "desk to knob tops"),
        weight_kg=pub(5.3, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        wall_height_mm=BODY,
        long_edge_radius=photo(8.5, "SR", "upper left and right edge of the shell seen from behind", 1.0),
        end_flare=dict(run_mm=photo(0.7, "SR+FR", "each end leans out by this much from the rounding to the lower edge", 0.3)),
    ),
    feet=dict(count=4, dia_mm=None, centres_mm=None, note="no picture shows them"),
    engine=dict(
        body_color="#141415",
        face_color="#17171a",
        top_color="#161617",
        legend_color="#ececec",
        legend_dim_color="#b9c0c2",
        top_roughness=0.5,
        top_metalness=0.1,
    ),
    modules=[
        dict(id="deck_left", x=[10.4, 182.5], finish="satin black, fine sparkle"),
        dict(id="mixer", x=[182.5, 342.6], finish="satin black, fine sparkle"),
        dict(id="deck_right", x=[342.6, 515.4], finish="satin black, fine sparkle"),
    ],
)
P.materials = [
    dict(part="shell", material="painted metal (est)", finish="satin black, smooth", color="#141415", src="AB6"),
    dict(
        part="panel",
        material="painted metal plate (est)",
        finish="satin black with a fine sparkle texture",
        color="#161617",
        src="AB1",
    ),
    dict(
        part="jog",
        material="ABS, silver paint; vinyl-look top",
        finish="satin silver, 28 finger scoops",
        color="#c8c8cb",
        src="AB2",
    ),
]
P.specs = dict(
    power="external, DC 6 V 1.5 A",
    weight_kg=5.3,
    jog="155 mm published, touch top with vinyl grooves",
    pads="16 velocity sensitive RGB pads",
    faders="2 pitch faders 100 mm, 4 channel faders 60 mm class, 1 crossfader",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what="DC IN 6 V / 1.5 A", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER balanced, 6.35 mm jack", count=2),
    dict(panel="rear", what="MASTER unbalanced RCA pair", count=1),
    dict(panel="rear", what="BOOTH RCA pair", count=1),
    dict(panel="rear", what="AUX line/phono RCA pair with ground screw", count=1),
    dict(panel="front", what="MIC 6.35 mm jack", count=1),
    dict(panel="front", what="PHONES 3.5 mm and 6.35 mm", count=2),
]

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
R = 8.5
arc = lambda cx, cz, a0, a1, r: [
    [round(cx + r * math.sin(math.radians(a)), 2), round(cz + r * math.cos(math.radians(a)), 2)] for a in range(a0, a1 + 1, 15)
]
B = float(BODY)
OUT = [[0, 0]] + arc(0.7 + R, B - R, -90, 0, R) + arc(WW - 0.7 - R, B - R, 0, 90, R) + [[WW, 0]]
OUT = [[x, z + float(FOOT)] for x, z in OUT]
PLT = T["plate"]
PW, PD = PLT.w, PLT.h
P.part(
    "shell",
    "Case shell: top rim, both ends, front and rear wall",
    "chassis",
    dict(w=W, d=D, h=BODY),
    dims=dict(
        pocket_w=PW + 0.4,
        pocket_d=PD + 0.4,
        pocket_depth=est(2.0, "as deep as the panel is thick", 0.8),
        rim_w_left=PLT.x0,
        rim_w_front=D - PLT.y1,
        rim_w_rear=PLT.y0,
        long_edge_radius=photo(R, "SR", "upper ends", 1.0),
        end_wall_seen_w=photo(4.7, "FR+SR", "the ends of the bent shell show this wide beside the front and rear wall", 0.4),
        top_band_h=photo(4.0, "SR", "the upper edge of the shell shows this high above the front and rear wall", 0.4),
        wall_sunk=est(1.0, "the front and rear wall lie a little behind the shell edge: a dark step runs round them", 0.7),
        wall_corner_r=photo(3.5, "SR", "upper corners of the sunk wall", 0.8),
        bottom_opening_w=est(512, "no picture from below", 5),
        bottom_opening_d=est(338, "no picture from below", 5),
    ),
    profile=dict(kind="outline_xz", what="seen from the front, heights from the desk", pts=OUT, c="photo", src="SR", tol=0.5),
    look=dict(type="chassis"),
    material="painted metal (est)",
    colour="#141415",
    finish="satin black",
    detail=[
        "One bent sheet makes the top rim and both ends; the front and rear wall sit inside its edge and are sunk about 1 mm, with a dark step round them.",
        "The ends lean out a little toward the bottom (0.7 mm).",
        "Each end carries a raised lettering plate; the right end has a lock slot near the rear.",
        "The lower rear corners have a small notch, 3 x 1.5 mm, where the bottom plate begins.",
    ],
    refs=[
        ("SR", "rear outline"),
        ("FR", "front wall and left end"),
        ("AB6", "corner with the sunk wall"),
        ("AB5", "right end"),
        ("LEVEL", "level front view"),
    ],
    build=[
        "Extrude the outline along the depth.",
        "Cut the pocket for the panel (pocket_w, pocket_d, pocket_depth).",
        "Sink the front and rear wall by wall_sunk, leaving end_wall_seen_w at the ends and top_band_h above.",
        "Bevel all outer edges 0.5 mm.",
    ],
    unknown=["sheet thickness", "the inside"],
)
P.part(
    "panel",
    "Control panel, let into the shell",
    "plate",
    dict(w=PW, d=PD, h=est(2.0, "usual thickness of a printed control panel", 0.8)),
    dims=dict(corner_r=photo(1.8, "TP", "front corners", 0.5), bevel_run=photo(0.3, "TP", "thin bright line on its edge", 0.15)),
    look=dict(type="plate"),
    material="painted metal plate (est)",
    colour="#161617",
    finish="satin black with a fine sparkle texture, white, blue and silver print",
    detail=["A thin bright bevel runs along its edge.", "21 black cross-head screws in round wells hold it."],
    refs=[("TP", "outline and every opening"), ("AB1", "surface and print"), ("AB6", "plate edge at the rear right corner")],
    build=[
        "Flat plate with rounded corners and a 0.3 mm bevel.",
        "Cut an opening for every control and a round well for every screw.",
    ],
    unknown=["true thickness"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=est(512, "inside the walls; no picture from below", 6),
        d=est(338, "inside the walls; no picture from below", 6),
        h=est(1.5, "usual sheet", 0.7),
    ),
    look=dict(type="plate"),
    material="sheet metal (est)",
    colour="#141415",
    finish="satin black (est)",
    refs=[("AB6", "notch at the lower corner where the bottom begins"), ("B_FRONT", "lower front edge")],
    build=["Flat sheet between the walls."],
    unknown=["screws, vents and label: no picture from below was found"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=est(14, "no picture shows the feet; common size", 5), h=FOOT),
    look=dict(type="foot"),
    profile=dict(
        rz=[[0, 0], [6.5, 0], [7, 0.5], [7, float(FOOT)], [0, float(FOOT)]], c="est", src="why: no picture shows the feet", tol=5
    ),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[
        ("SPEC", "published height 63 mm leaves room for low feet"),
        ("SR", "the unit stands with its walls just above the ground"),
    ],
    build=["Low round disc."],
    unknown=["shape, number and place of the feet"],
)
SCR = T["s1"]
P.part(
    "panel_screw",
    "Panel screw in its well",
    "screw",
    dict(dia=photo(4.9, "TP", "head inside the well", 0.4), h=est(1.6, "usual head", 0.5)),
    dims=dict(
        opening_dia=SCR.w,
        cross_w=photo(2.6, "TP", "cross recess", 0.4),
        head_below_panel=est(0.5, "the wall of the well is just visible", 0.4),
    ),
    profile=dict(
        solids=[
            dict(cyl=[4.9, 1.6], bevel=0.4),
            dict(box=[2.6, 0.6, 1], at=[0, 0, 1.0], cut=True),
            dict(box=[0.6, 2.6, 1], at=[0, 0, 1.0], cut=True),
        ],
        c="photo",
        src="AB1",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#131314",
    finish="black",
    refs=[("AB1", "screw between DUAL and CUE"), ("TP", "21 screws"), ("AB3", "screw above the meters")],
    build=["Pan head with a cross recess in a round well 6.3 mm wide."],
    unknown=["thread"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
OFF = "Off, the edge is smoky clear grey (about #6d6664) and the lettering light grey; the colour comes only from the light."


def key(id, name, s, h, opening, r, refs, light="#ff3b30", top=1.0, base=2.0, tol_h=0.4, kind="button", look=None, **kw):
    w, d = s.w, s.h
    w0, d0 = float(w), float(d)
    ho = opening
    P.part(
        id,
        name,
        kind,
        dict(
            w=w,
            d=d,
            h=photo(h, "FR+BA+SA", "height of its lettering or dark top in three solved pictures", tol_h),
            corner_r=photo(r, "TP", "corner", 0.4),
        ),
        dims=dict(
            opening_w=photo(ho[0], "TP", "dark well round the key", 0.4),
            opening_d=photo(ho[1], "TP", "dark well round the key", 0.4),
            opening_corner_r=photo(ho[2], "TP", "corner of the well", 0.6),
            top_rim_w=photo(top, "TP", "lit rim round the dark top", 0.3),
            below_panel=est(base, "the side of the key goes on below the panel; the floor of the well is about this deep", 1.0),
        ),
        profile=dict(
            what="rounded block with leaning sides and a flat dark top; heights from the panel",
            solids=[
                dict(inset=[[0, 0], [0.15, h - 0.5], [0.45, h - 0.12], [0.7, h]], w=w0, d=d0, r=r),
                dict(box=[w0 - 2 * top, d0 - 2 * top, 0.06], r=max(0.3, r - top), at=[0, 0, h], colour="#101011"),
            ],
            c="photo",
            src="TP",
            tol=0.4,
        ),
        look=look or dict(type="button", style="framed", light=light, cap_color="#101011"),
        material="clear smoky plastic with a printed black top",
        colour="#6d6664 clear edge, #101011 top",
        finish="satin top, glossy clear sides",
        light=dict(colour=light, where="edge and lettering"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact travel", 0.3)),
        detail=[OFF] + kw.pop("detail", []),
        refs=refs,
        build=[
            "Rounded block of clear plastic, sides leaning in slightly.",
            "Flat black top with see-through lettering.",
            "It stands in a dark rounded well that is wider than the key.",
        ],
        **kw,
    )


key(
    "key_sq",
    "Square lit key (FX assign, JOG, AREA, VIEW, BACK, PREPARE)",
    T["La1"],
    Z["key"],
    (13.6, 13.1, 3.2),
    1.2,
    [("TP", "plan"), ("AB3", "AREA, VIEW, BACK and PREPARE close up"), ("AB6", "FX assign keys close up"), ("SA", "unlit")],
)
key(
    "key_rect",
    "Lit key (FX, performance mode, ON, load, headphones, DECK)",
    T["Lfx1"],
    Z["key"],
    (18.3, 12.9, 3.2),
    1.2,
    [("TP", "plan"), ("AB1", "FX and mode keys close up"), ("AB3", "load and headphone keys close up"), ("SA", "unlit")],
)
key(
    "key_deck",
    "DECK 3 / DECK 4 key",
    T["Ldeck"],
    Z["deck"],
    (18.5, 12.9, 3.2),
    1.2,
    [("TP", "plan"), ("AB5", "key beside SYNC"), ("B_TRANS", "transport keys close up")],
    light="#4a7dff",
)
key(
    "key_shift",
    "SHIFT key, white",
    T["Lshift"],
    Z["deck"],
    (18.0, 13.2, 3.2),
    2.0,
    [("TP", "plan"), ("AB5", "key at the right front corner"), ("B_TRANS", "transport keys close up")],
    light="#ffffff",
    top=0.2,
    tol_h=0.7,
    look=dict(type="button", style="rubber", cap_color="#e8e8e8", light="#ffffff"),
    unknown=["its height is read from the DECK key beside it"],
)
key(
    "key_big",
    "Large transport key (SYNC, STUTTER, CUE, PLAY/PAUSE)",
    T["Lcue"],
    Z["big"],
    (25.4, 15.4, 2.2),
    1.5,
    [("TP", "plan"), ("AB5", "four keys at an angle"), ("B_TRANS", "keys close up")],
    light="#ffb02e",
    top=1.4,
    tol_h=0.6,
)
key(
    "pad",
    "Performance pad",
    T["Lpad1"],
    Z["pad"],
    (27.9, 27.8, 1.5),
    1.3,
    [("TP", "plan"), ("AB2", "lit pads close up"), ("AB4", "pads from behind"), ("B_PITCH", "side of the pads")],
    light="#ff4fd8",
    top=1.6,
    kind="pad",
    look=dict(type="performance_pad", photo_color="#ff4fd8"),
    detail=["Soft dark grey top (#2c2c2e) with a fine grain; frosted grey-blue sides when off."],
)


# ---- knobs ---------------------------------------------------------------------------------------------------------------
def flutes(n, r, w, z0, z1, first=0):
    return [
        dict(
            cyl=[w, z1 - z0],
            at=[
                round(r * math.sin(math.radians(first + i * 360 / n)), 3),
                round(-r * math.cos(math.radians(first + i * 360 / n)), 3),
                z0,
            ],
            cut=True,
        )
        for i in range(n)
    ]


def small(id, name, h, ring, colour, line, finish, refs, notch=False, pointer=6.6, push=False, **kw):
    rz = [[0, 0], [8.0, 0], [8.2, 0.7], [8.05, 1.7], [7.45, 2.5], [6.75, h - 0.8], [6.35, h - 0.1], [0, h]]
    P.part(
        id,
        name,
        "encoder" if push else "knob",
        dict(
            dia=photo(16.4, "SR", "flange at the foot", 0.3),
            h=photo(h, "FR+BA+SR", "top in three solved pictures and on the level rear view: they differ by 0.8", 0.6),
            top_dia=photo(12.7, "SR", "flat top", 0.3),
        ),
        dims=dict(
            opening_dia=photo(ring, "TP", "dark ring round the knob", 0.4),
            body_dia_bottom=photo(14.9, "SR", "above the flange", 0.3),
            flange_h=photo(1.8, "SR", "flange", 0.3),
            flute_count=photo(15, "AB1+TP", "flutes 24 to 25 degrees apart on the visible half", 1),
            flute_z0=photo(2.8, "SR", "lower end of the flutes", 0.4),
            pointer_w=photo(1.35, "TP", "line on the top", 0.15),
            pointer_len=photo(pointer, "TP", "line from the edge toward the middle", 0.4),
        ),
        profile=dict(
            what="turned body with 15 flutes and a pointer line; heights from the panel",
            solids=[dict(rz=rz)]
            + flutes(15, 7.35, 1.1, 2.9, h + 1, 12)
            + (
                [dict(box=[1.2, pointer, 1.0], at=[0, -6.4 + pointer / 2, h - 0.6], cut=True)]
                if notch
                else [
                    dict(box=[1.35, pointer, 0.3], r=0.5, at=[0, -6.35 + pointer / 2, h - 0.2], colour=line),
                    dict(box=[1.35, 0.5, h - 3.4], at=[0, -7.0, 2.8], colour=line),
                ]
            ),
            c="photo",
            src="SR",
            tol=0.4,
        ),
        look=dict(
            type="encoder" if push else "knob",
            style="knob_pointer fluted",
            cap_color=colour,
            body_color=colour,
            ribs=15,
            line_color=line,
        ),
        material="plastic",
        colour=colour,
        finish=finish,
        motion=dict(
            kind="rotate and push" if push else "rotate",
            axis="z",
            range_deg=None if push else photo(300, "TP", "dots from -150 to 150 degrees", 3),
        ),
        refs=refs,
        detail=["It stands in a round black ring let into the panel; a step runs round it."] + kw.pop("detail", []),
        build=[
            "Revolve the profile.",
            "Cut 15 round-ended flutes.",
            "Add the pointer." if not notch else "Cut the pointer notch.",
            "Black recessed ring round it.",
        ],
        **kw,
    )


small(
    "knob",
    "Rotary knob (FX, GAIN, HIGH, MID, LOW, BOOTH, PHONES, CUE MIX)",
    Z["knob"],
    19.9,
    "#131314",
    "#f4f4f4",
    "satin black, white pointer over the top and down the side",
    [("TP", "plan"), ("SR", "side outline"), ("AB1", "knobs close up"), ("B_EQ", "mixer knobs close up")],
)
small(
    "loop_knob",
    "LOOP SIZE push encoder knob",
    Z["loop"],
    20.6,
    "#131314",
    "#050505",
    "satin black, the pointer is a notch without paint",
    [("TP", "plan"), ("AB1", "knob on the silver field"), ("SR", "stands lower than its neighbours")],
    notch=True,
    push=True,
)
small(
    "sampler_knob",
    "SAMPLER VOL push encoder knob, silver",
    17.3,
    20.4,
    "#c9c9cc",
    "#0a0a0a",
    "satin silver, black pointer line",
    [("TP", "plan"), ("AB3", "silver knob close up"), ("B_EQ", "mixer knobs close up")],
    pointer=7.6,
    push=True,
)


def large(id, name, collar, line, refs):
    h = Z["large"]
    rz = [
        [0, 1.0],
        [7.6, 1.0],
        [7.6, 1.8],
        [9.35, 2.0],
        [9.65, 2.8],
        [9.55, 3.9],
        [8.7, 4.6],
        [8.45, 5.0],
        [7.75, h - 0.5],
        [7.3, h],
        [0, h],
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=T["Lfx1"].w * 0 + photo(19.3, "TP", "coloured collar, mean of five", 0.2),
            h=photo(h, "FR+BA+SR", "top in two solved pictures (18.8) and on the level rear view (18.4)", 0.7),
            top_dia=photo(15.2, "SR", "flat top", 0.4),
        ),
        dims=dict(
            opening_dia=est(18.8, "hidden under the collar", 1.5),
            collar_dia=photo(19.3, "TP", "mean of five", 0.2),
            collar_z0=photo(1.8, "SR", "lower edge of the collar", 0.5),
            collar_z1=photo(4.6, "SR", "upper edge of the collar", 0.5),
            body_dia_bottom=photo(16.9, "TP", "inside the collar", 0.4),
            flute_count=photo(13, "TP", "scallops of the top edge: 12 to 14", 1),
            pointer_w=photo(1.7, "TP", "pointer", 0.2),
            pointer_len=photo(4.0, "TP", "pointer on the top", 0.4),
        ),
        profile=dict(
            what="turned body with 13 flutes, coloured collar and pointer; heights from the panel",
            solids=[
                dict(cyl=[15.2, 1.4], colour="#0a0a0b"),
                dict(rz=[[0, 1.0], [8.6, 1.0], [9.35, 1.8], [9.65, 2.8], [9.55, 3.9], [8.7, 4.6], [0, 4.6]], colour=collar),
                dict(rz=[[0, 4.0], [8.45, 4.0], [7.75, h - 0.5], [7.4, h], [0, h]], colour="#131314"),
            ]
            + flutes(13, 8.6, 2.0, 5.2, h + 1, 14)
            + [
                dict(box=[1.7, 4.0, 0.35], r=0.4, at=[0, -5.6, h - 0.2], colour=line),
                dict(box=[1.7, 0.8, h - 4.8], at=[0, -7.95, 4.6], colour=line),
            ],
            c="photo",
            src="SR",
            tol=0.5,
        ),
        look=dict(
            type="knob",
            style="knob_pointer fluted",
            cap_color="#131314",
            body_color="#131314",
            collar_color=collar,
            ribs=13,
            line_color=line,
        ),
        material="plastic, collar and pointer in one coloured piece",
        colour=f"#131314, {collar} collar",
        finish="satin black",
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TP", "printed arc", 4)),
        refs=refs,
        build=[
            "Revolve the black body and cut its flutes.",
            "Coloured collar under it, with the pointer rising from it over the edge.",
        ],
    )


large(
    "filter_knob",
    "FILTER knob with light blue collar",
    "#a5d8ea",
    "#a5d8ea",
    [("TP", "plan"), ("SR", "collar from the side"), ("AB3", "four knobs close up"), ("FR", "collar at an angle")],
)
large(
    "master_knob",
    "MASTER knob with grey collar",
    "#b9c1bf",
    "#d7dcda",
    [("TP", "plan"), ("SR", "side outline"), ("AB1", "collar at the picture edge")],
)
P.part(
    "browse_knob",
    "BROWSE push encoder",
    "encoder",
    dict(dia=T["browse"].w - 0.1, h=photo(Z["browse"], "FR+SA", "centre of the top in two solved pictures", 0.5)),
    dims=dict(
        opening_dia=photo(27.0, "TP", "dark ring round it", 0.6),
        top_bevel=photo(0.5, "AB3", "bright edge", 0.2),
        top_dia=photo(22.6, "FR", "top face", 0.4),
        print_circle_dia=photo(35.0, "TP", "printed white circle round it", 0.3),
    ),
    profile=dict(
        rz=[[0, 0], [11.7, 0], [11.6, Z["browse"] - 0.5], [11.2, Z["browse"]], [0, Z["browse"]]], c="photo", src="FR", tol=0.4
    ),
    look=dict(type="encoder", style="smooth spun", cap_color="#2a2a2c", body_color="#0f0f10"),
    material="aluminium cap (est)",
    colour="#1a1a1c",
    finish="spun top with four bright fans, smooth glossy black side",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("TP", "plan"), ("AB3", "close up"), ("FR", "side"), ("B_BROWSE", "close up")],
    build=["Plain cylinder with a small bevel.", "Radial anisotropic finish on the top.", "Black recessed ring round it."],
)

# ---- jog -----------------------------------------------------------------------------------------------------------------
J = Z["jog"]
jr = [
    [0, 0],
    [76.8, 0],
    [77.4, 0.8],
    [76.9, 1.6],
    [74.6, 4.6],
    [72.4, 7.4],
    [71.7, J - 0.2],
    [70.7, J - 0.1],
    [70.6, J - 0.55],
    [0, J - 0.55],
]
sc = [
    dict(
        ball=17.5,
        at=[
            round(82.6 * math.sin(math.radians(i * 360 / 28 + 4)), 2),
            round(-82.6 * math.cos(math.radians(i * 360 / 28 + 4)), 2),
            5.6 - 8.75,
        ],
        cut=True,
    )
    for i in range(28)
]
P.part(
    "jog_rim",
    "Jog wheel, silver rim",
    "jog",
    dict(
        dia=pub(155, "SPEC", "15.5 cm jog wheels; 153.7 at half height on the straight-on picture"),
        h=photo(J, "FR+BA+SA", "vinyl top in three solved pictures", 0.4),
        top_dia=photo(143.4, "TP", "outer edge of the bright inner band", 0.5),
    ),
    dims=dict(
        opening_dia=T["Lring"].w,
        vinyl_dia=T["Lvin"].w,
        scallop_count=photo(28, "TP", "counted by frequency on both jogs", 0),
        scallop_pitch_deg=photo(12.857, "TP", "360 / 28", 0.02),
        scallop_len=photo(11.3, "TP", "along the rim", 0.8),
        scallop_inner_radius=photo(73.8, "TP", "inner end of a scoop", 0.5),
        scallop_depth=est(1.8, "read by eye on the close-up", 0.8),
        ring_depth=est(2.0, "black gap under the rim", 1.0),
    ),
    profile=dict(
        what="turned rim with 28 finger scoops; heights from the panel", solids=[dict(rz=jr)] + sc, c="photo", src="TP", tol=0.6
    ),
    look=dict(
        type="jog_wheel",
        style="jog_vinyl scalloped",
        top_finish="vinyl",
        top_color="#141416",
        rim_color="#cfcfd2",
        hub_color="#d8d8da",
        scallops=28,
    ),
    material="plastic, silver paint",
    colour="#cfcfd2",
    finish="satin silver",
    detail=[
        "The side slopes in from 155 mm at the bottom to 143 mm at the top.",
        "28 round finger scoops.",
        "It stands in a round black recess 159.7 mm wide with a glossy lip.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="touch top"),
    refs=[("TP", "plan"), ("AB2", "left jog close up"), ("BA", "rim from behind"), ("SR", "side"), ("B_JOG", "close up")],
    build=["Revolve the profile.", "Cut 28 scoops.", "Set the vinyl disc on top.", "Black recess with a glossy lip round it."],
    unknown=["depth of the recess"],
)
rings = [
    dict(rz=[[r, 0.3], [r + 0.45, 0.3], [r + 0.45, 0.46], [r, 0.46], [r, 0.3]], colour="#1b1b1d")
    for r in [22.2 + 1.03 * i for i in range(47)]
]
P.part(
    "jog_plate",
    "Jog wheel, vinyl disc with hub",
    "jog",
    dict(dia=T["Lvin"].w, h=est(0.5, "thin disc on the wheel", 0.3)),
    dims=dict(
        hub_dia=T["Lhub"].w,
        groove_pitch=photo(1.03, "TP", "grooves counted along the radius", 0.1),
        hub_inner_ring_dia=photo(35.9, "TP", "inner edge of the silver ring", 0.3),
    ),
    profile=dict(
        what="disc with ring grooves and a silver hub",
        solids=[dict(cyl=[141.2, 0.34], colour="#0f0f11")] + rings + [dict(cyl=[41.4, 0.5], colour="#cfd0d3", metal=True)],
        c="photo",
        src="TP",
        tol=0.3,
    ),
    look=dict(type="jog_plate"),
    material="vinyl-look disc, brushed metal hub (est)",
    colour="#121214, #cfd0d3 hub",
    finish="ring grooves 1 mm apart; hub brushed",
    detail=["The hub carries the maker mark: leave it blank."],
    refs=[("TP", "plan"), ("AB2", "close up"), ("B_JOG", "close up")],
    build=["Flat disc with fine ring grooves.", "Silver hub disc in the middle, blank."],
)

# ---- faders and meters ---------------------------------------------------------------------------------------------------
CH = Z["cap"]
wide = [[-11.3, 1.5], [-10.45, CH - 1.0], [-9.6, CH], [9.6, CH], [10.45, CH - 1.0], [11.3, 1.5]]
narrow = [[-5.0, 1.5], [-3.2, CH - 0.7], [-2.6, CH], [2.6, CH], [3.2, CH - 0.7], [5.0, 1.5]]
wl = [dict(box=[19.4, 1.25, 0.35], at=[0, 0, CH - 0.2], colour="#f6f6f6")] + [
    dict(
        pts=[[q * 11.45, 1.6], [q * 10.6, CH - 0.9], [q * 9.6, CH + 0.12], [q * 9.0, CH - 0.6], [q * 10.2, 1.6]],
        d=1.25,
        colour="#f6f6f6",
    )
    for q in (1, -1)
]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(22.6, "TP", "base, mean of four", 0.3),
            d=photo(10.0, "TP", "base of the crossfader cap", 0.3),
            h=photo(CH, "FR+BA", "top in two solved pictures, 17.3 to 17.6", 0.5),
            color="#111112",
            finish="satin",
            line=True,
            line_color="#f6f6f6",
        )
    ),
    dims=dict(
        base_above_panel=photo(1.5, "LEVEL+FR", "gap under the cap", 0.5),
        top_w=photo(20.9, "LEVEL", "upper edge", 0.5),
        top_d=photo(6.3, "TP", "flat top of the crossfader cap", 0.4),
        line_w=photo(1.25, "TP", "white line", 0.15),
    ),
    profile=dict(
        what="wedge with a white line over the top and down both ends; heights from the panel",
        solids=[dict(pts=wide, d=10.0, within=dict(side=narrow, w=23.0), round=0.5)]
        + wl
        + [dict(box=[1.2, 4.5, 4], at=[0, 0, -2], colour="#222224")],
        c="photo",
        src="FR",
        tol=0.5,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#111112",
    finish="satin black, glossy bevels",
    detail=[
        "Both large faces are hollowed a little and carry the maker mark: leave them blank.",
        "The white line runs over the top and down both ends.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=photo(45, "TP", "printed scale from first to last line", 1)),
    refs=[("AB3", "three caps close up"), ("B_CF", "crossfader cap close up"), ("LEVEL", "front outline"), ("TP", "plan")],
    build=["Wedge from the two outlines, edges rounded 1 mm.", "White strip let into the top and both ends."],
    unknown=["lever thickness"],
)
PZ = Z["pitch"]
q = [
    [-10.1, 1.7],
    [-10.1, 2.4],
    [-7.6, 3.1],
    [-5.6, 4.6],
    [-4.3, 6.8],
    [-3.6, PZ],
    [3.6, PZ],
    [4.3, 6.8],
    [5.6, 4.6],
    [7.6, 3.1],
    [10.1, 2.4],
    [10.1, 1.7],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(16.5, "TP", "left to right", 0.3),
            d=photo(20.3, "TP", "front to rear", 0.4),
            h=photo(PZ, "SA+SR", "white line in the solved picture and on the level rear view", 0.5),
            color="#141415",
            finish="satin",
            line=True,
            line_color="#f6f6f6",
        )
    ),
    dims=dict(
        base_above_panel=photo(1.7, "SA+SR", "lower edge of the lips", 0.4),
        ridge_d=photo(7.2, "TP", "raised middle", 0.4),
        line_d=photo(1.3, "TP", "white line", 0.2),
    ),
    profile=dict(
        what="seen from the end: flat ridge with hollow slopes down to thin lips",
        solids=[
            dict(side=q, w=16.5),
            dict(box=[16.6, 1.3, 0.3], at=[0, 0, PZ - 0.15], colour="#f6f6f6"),
            dict(box=[2, 5, 4], at=[0, 0, -2], colour="#222224"),
        ],
        c="photo",
        src="B_PITCH",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#141415",
    finish="satin black, white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=pub(100, "SPEC", "100 mm pitch faders")),
    refs=[("B_PITCH", "cap close up from the side"), ("TP", "plan"), ("BA", "cap from behind"), ("SA", "cap at an angle")],
    build=["Extrude the end outline across the width.", "White strip along the ridge."],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(w=T["mL"].w, d=T["mL"].h, h=est(0.4, "about level with the panel", 0.4)),
    dims=dict(
        opening_w=T["mL"].w + 0.2,
        opening_d=T["mL"].h + 0.2,
        leds_below_window_top=est(0.1, "the lit bars look level with the window", 0.1),
        led_w=T["leda0"].w,
        led_d=T["leda0"].h,
        led_pitch=photo(6.02, "TP", "ten bars", 0.04),
        corner_r=photo(1.6, "TP", "corners", 0.4),
    ),
    look=dict(type="led_meter", style="gloss window"),
    light=dict(colour="red, amber, amber, seven yellow-green from the rear", count=10),
    material="smoked plastic",
    colour="#0b0b0c",
    finish="gloss",
    refs=[("TP", "plan"), ("AB3", "both meters close up"), ("B_METER", "close up")],
    build=["Dark window with rounded ends.", "Ten bars behind it."],
)
P.part(
    "status_led",
    "MIDI indicator",
    "led",
    dict(w=photo(5.7, "TP", "lens", 0.3), d=photo(2.4, "TP", "lens", 0.3), h=est(0.3, "about level with the panel", 0.3)),
    dims=dict(opening_w=T["midi"].w, opening_d=T["midi"].h),
    look=dict(type="led", style="led_rect"),
    material="clear plastic",
    colour="#d8d8d8",
    finish="clear; red when lit",
    light=dict(colour="#ff3a2a"),
    refs=[("TP", "both lamps"), ("AB5", "POWER lamp at an angle")],
    build=["Small lens in a dark rounded opening."],
)
P.part(
    "power_led",
    "POWER indicator",
    "led",
    dict(w=photo(5.7, "TP", "lens", 0.3), d=photo(2.4, "TP", "lens", 0.3), h=est(0.3, "about level with the panel", 0.3)),
    dims=dict(opening_w=T["pow"].w, opening_d=T["pow"].h),
    look=dict(type="led", style="led_rect"),
    material="clear plastic",
    colour="#d8d8d8",
    finish="clear; blue when lit",
    light=dict(colour="#3a5bff"),
    refs=[("TP", "both lamps"), ("AB5", "POWER lamp at an angle")],
    build=["Small lens in a dark rounded opening."],
)
P.part(
    "zero_led",
    "Pitch centre lamp",
    "led",
    dict(dia=photo(3.6, "B_PITCH", "blue lens inside the white printed ring", 0.5), h=est(0.4, "low dome", 0.3)),
    look=dict(type="led", style="led_round"),
    material="clear plastic",
    colour="#7fb4ff",
    finish="clear dome, blue when lit",
    light=dict(colour="#3f6bff"),
    refs=[("B_PITCH", "lens and its white ring"), ("SA", "lens at an angle")],
    build=["Round lens in the middle of a white printed ring 5.8 mm wide."],
)

# ---- wall pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "jack_635",
    "6.35 mm jack, front",
    "socket",
    dict(dia=photo(9.3, "FR", "bright ring", 0.3), protrude=photo(0.8, "FR+AB5", "ring just above the wall", 0.5)),
    dims=dict(recess_dia=photo(10.9, "FR", "dark ring round it", 0.4), hole_dia=photo(6.6, "FR", "opening", 0.3)),
    profile=dict(
        solids=[
            dict(cyl=[10.9, 0.1], colour="#040405"),
            dict(rz=[[3.3, 0], [4.65, 0], [4.65, 0.6], [4.45, 0.8], [3.3, 0.8], [3.3, 0]], colour="#d9d2c4", metal=True),
            dict(cyl=[6.6, 0.2], colour="#020202"),
        ],
        c="photo",
        src="FR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="nickel ring, black body",
    colour="#d9d2c4 ring",
    finish="bright metal",
    standard="jack-6.35-panel",
    refs=[("FR", "MIC and PHONES"), ("AB5", "PHONES at an angle"), ("B_FRONT", "MIC")],
    build=["Bright ring round a dark hole, contact spring visible."],
)
P.part(
    "jack_35",
    "3.5 mm jack, front",
    "socket",
    dict(dia=photo(7.3, "FR", "black ring", 0.3), protrude=photo(0.6, "FR+AB5", "ring just above the wall", 0.4)),
    dims=dict(hole_dia=photo(4.0, "FR", "dark opening", 0.4)),
    profile=dict(
        solids=[
            dict(rz=[[2.0, 0], [3.65, 0], [3.65, 0.4], [3.45, 0.6], [2.0, 0.6], [2.0, 0]], colour="#101011"),
            dict(cyl=[4.0, 0.15], colour="#020202"),
        ],
        c="photo",
        src="FR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic",
    colour="#101011",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("FR", "PHONES"), ("AB5", "PHONES at an angle")],
    build=["Black ring with a dark hole."],
)
P.part(
    "push_knob",
    "Front knob (LEVEL, TONE), can be pushed in",
    "knob",
    dict(
        dia=photo(7.8, "FR", "cap, mean of four", 0.3),
        protrude=photo(3.3, "FR", "the cap is shifted 1.3 mm against its ring in the solved picture", 0.8),
    ),
    dims=dict(recess_dia=photo(9.8, "FR", "dark opening round it", 0.3), dot_dia=photo(1.1, "FR", "white pointer dot", 0.2)),
    look=dict(type="knob", style="smooth", body_color="#1a1a1b"),
    profile=dict(
        solids=[dict(cyl=[7.8, 3.3], bevel=0.5), dict(cyl=[1.1, 0.1], at=[0, -2.6, 3.25], colour="#f2f2f2")],
        c="photo",
        src="FR",
        tol=0.5,
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white dot as pointer",
    motion=dict(kind="rotate and push-pull", axis="y", range_deg=est(300, "scale marks below", 15)),
    refs=[("FR", "four knobs"), ("AB5", "TONE at an angle"), ("B_FRONT", "left group"), ("QSG", "names")],
    build=["Short cylinder in a round opening.", "White dot near the upper edge."],
    unknown=["how far it comes out when pulled"],
)
P.part(
    "curve_knob",
    "Small knurled knob (CF CURVE, LED DIMMER)",
    "knob",
    dict(
        dia=photo(7.6, "SR", "LED DIMMER, level rear view", 0.3),
        protrude=photo(5.1, "TP+SR", "stands past the rear edge on the straight-on picture", 0.8),
    ),
    dims=dict(knurl_count=est(20, "read by eye", 4)),
    profile=dict(
        solids=[dict(cyl=[7.6, 5.1], bevel=0.4)]
        + [
            dict(
                box=[0.5, 0.5, 6],
                at=[round(3.85 * math.sin(i * math.pi / 10), 3), round(3.85 * math.cos(i * math.pi / 10), 3), 0.8],
                cut=True,
            )
            for i in range(20)
        ],
        c="photo",
        src="SR",
        tol=0.5,
    ),
    look=dict(type="knob", style="fluted", body_color="#121213"),
    material="plastic",
    colour="#121213",
    finish="satin black, knurled",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "scale marks below", 15)),
    refs=[("SR", "LED DIMMER"), ("AB6", "LED DIMMER at an angle"), ("FR", "CF CURVE")],
    build=["Small knurled cylinder."],
)
P.part(
    "slide_switch",
    "Two-way slide switch",
    "switch",
    dict(w=photo(6.0, "SR", "opening", 0.3), hgt=photo(4.6, "SR", "opening", 0.3), protrude=est(0.9, "tip of the slider", 0.6)),
    dims=dict(slider_w=photo(2.6, "SR", "slider", 0.4)),
    profile=dict(
        solids=[dict(box=[6.0, 4.6, 0.15], colour="#050506"), dict(box=[2.6, 3.8, 0.9], at=[1.5, 0, 0], colour="#1c1c1e")],
        c="photo",
        src="SR",
        tol=0.4,
    ),
    look=dict(type="toggle", style="slide"),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    refs=[("SR", "LED CHAIN and LN/PH"), ("AB6", "both at an angle"), ("FR", "INPUT ROUTING")],
    build=["Dark opening with a black slider in it."],
)
P.part(
    "assign_switch",
    "Crossfader assign lever (A / THRU / B)",
    "switch",
    dict(
        w=photo(10.8, "FR", "oval opening", 0.3),
        hgt=photo(6.8, "FR", "oval opening", 0.3),
        protrude=photo(4.5, "FR+AB5", "end of the lever", 1.0),
    ),
    dims=dict(lever_dia=photo(5.0, "FR", "silver end", 0.3)),
    profile=dict(
        solids=[
            dict(box=[10.8, 6.8, 0.1], r=3.35, colour="#040404"),
            dict(cyl=[4.4, 4.5], at=[-2.6, 0, 0], bevel=0.8, colour="#cdced1", metal=True),
        ],
        c="photo",
        src="FR",
        tol=0.4,
    ),
    look=dict(type="toggle", style="lever"),
    material="silver lever, black opening",
    colour="#cdced1",
    finish="satin metal look",
    motion=dict(kind="three positions", axis="x", travel_mm=photo(5.2, "FR", "from A to B, twice the way to the middle", 0.8)),
    refs=[("FR", "four levers"), ("AB5", "levers at an angle"), ("B_FRONT2", "close up"), ("LEVEL", "levers in the middle")],
    build=["Oval black opening.", "Round silver lever; pictured at the left (A)."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(
        dia=photo(8.6, "SR", "barrel", 0.3),
        protrude=photo(6.4, "SR+TP", "barrel end against its ring on the level view; 5.8 past the case edge from above", 0.8),
    ),
    dims=dict(
        recess_dia=photo(11.9, "SR", "bright ring round the opening", 0.3),
        pin_hole_dia=photo(3.4, "SR", "centre hole", 0.4),
        insert_dia=photo(6.8, "BA", "coloured insert against the barrel", 0.4),
        pitch=photo(14.0, "SR", "R to L", 0.2),
    ),
    profile=dict(
        what="the first entry is the coloured insert: red on R, white on L",
        solids=[
            dict(rz=[[1.7, 0], [3.4, 0], [3.4, 6.0], [1.7, 5.6], [1.7, 0]], colour="#ecebe8"),
            dict(rz=[[5.3, 0], [5.95, 0], [5.95, 0.4], [5.3, 0.4], [5.3, 0]], colour="#d6d2c8", metal=True),
            dict(rz=[[3.4, 0], [4.8, 0], [4.8, 1.2], [3.4, 1.2], [3.4, 0]], colour="#0a0a0b"),
            dict(rz=[[3.4, 0.5], [4.3, 0.5], [4.3, 6.1], [4.0, 6.4], [3.4, 6.4], [3.4, 0.5]], colour="#d6d2c8", metal=True),
            dict(cyl=[3.4, 0.3], colour="#020202"),
        ],
        c="photo",
        src="SR",
        tol=0.5,
    ),
    look=dict(type="socket", style="rca_white"),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("SR", "six sockets"), ("AB4", "outputs at an angle"), ("AB6", "AUX at an angle"), ("B_BACK", "close up")],
    build=["Bright flat ring in the wall.", "Black foot, metal barrel, coloured insert."],
)
P.part(
    "jack_out",
    "6.35 mm jack with nut, rear",
    "socket",
    dict(
        dia=photo(17.8, "SR", "flat nut washer", 0.3),
        protrude=photo(8.0, "TP+SR", "thread end past the case edge from above", 1.0),
    ),
    dims=dict(
        bush_dia=photo(9.4, "SR", "end of the bush", 0.3),
        hole_dia=photo(6.5, "SR", "opening", 0.3),
        nut_w=photo(14.0, "SR", "across the flats", 0.6),
        nut_h=est(2.2, "read by eye", 0.8),
    ),
    profile=dict(
        solids=[
            dict(cyl=[17.8, 0.8], colour="#d2cbc0", metal=True),
            dict(
                xy=[[round(8.1 * math.cos(i * math.pi / 3), 2), round(8.1 * math.sin(i * math.pi / 3), 2)] for i in range(6)],
                h=2.2,
                at=[0, 0, 0.8],
                colour="#d8d1c6",
                metal=True,
            ),
            dict(cyl=[11.6, 7.0], colour="#101011"),
            dict(cyl=[9.4, 8.0], colour="#d2c6b4", metal=True),
            dict(cyl=[6.5, 8], at=[0, 0, 1.5], cut=True),
            dict(cyl=[6.4, 1.8], colour="#020202"),
        ],
        c="photo",
        src="SR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="nickel washer and nut, black body",
    colour="#d2cbc0",
    finish="bright nickel",
    standard="jack-6.35-panel",
    refs=[("SR", "two jacks"), ("AB4", "at an angle"), ("B_BACK", "close up")],
    build=["Washer, six-sided nut, black threaded body, bright bush with a dark hole."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(12.0, "SR", "shell", 0.3),
        hgt=photo(10.9, "SR", "shell", 0.3),
        recess=est(0.5, "shell about level with the wall", 0.5),
    ),
    profile=dict(
        solids=[
            dict(box=[12.0, 10.9, 0.3], r=1.0, colour="#cfc9be", metal=True),
            dict(box=[10.6, 9.5, 0.34], r=0.8, colour="#050506"),
            dict(box=[6.0, 5.4, 0.4], colour="#ece9e2"),
        ],
        c="photo",
        src="SR",
        tol=0.6,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, white tongue",
    colour="#cfc9be shell, #ece9e2 tongue",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("SR", "straight on"), ("AB4", "at an angle")],
    build=["Use the shared USB-B socket with a white tongue."],
)
P.part(
    "dc_in",
    "DC input",
    "socket",
    dict(
        w=photo(9.7, "SR", "square body", 0.3),
        hgt=photo(11.4, "SR", "square body", 0.3),
        protrude=est(0.3, "level with the wall", 0.3),
    ),
    dims=dict(hole_dia=photo(6.3, "SR", "round opening", 0.3), pin_dia=est(2.0, "bright pin", 0.4)),
    profile=dict(
        solids=[
            dict(box=[9.7, 11.4, 0.3], colour="#0b0b0c"),
            dict(cyl=[6.3, 0.34], colour="#020202"),
            dict(cyl=[2.0, 0.4], colour="#d9d2c4", metal=True),
        ],
        c="photo",
        src="SR",
        tol=0.5,
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    standard="dc-jack",
    refs=[("SR", "straight on"), ("AB4", "at an angle")],
    build=["Black square block with a round opening and a pin."],
)
P.part(
    "power_button",
    "POWER push button",
    "button",
    dict(dia=photo(10.2, "SR", "button", 0.4), protrude=photo(2.5, "AB4", "stands a little out of its opening", 1.0)),
    dims=dict(opening_dia=photo(11.9, "SR", "dark opening", 0.3)),
    profile=dict(
        solids=[dict(cyl=[11.9, 0.1], colour="#040405"), dict(cyl=[10.2, 2.5], bevel=0.5)], c="photo", src="SR", tol=0.5
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    motion=dict(kind="push, latching", axis="y", travel_mm=est(2.5, "usual latching push switch", 1.0)),
    refs=[("SR", "straight on"), ("AB4", "at an angle")],
    build=["Round button in a round opening."],
)
P.part(
    "gnd_screw",
    "Ground screw",
    "terminal",
    dict(
        dia=photo(8.0, "SR", "knurled head", 0.4),
        protrude=photo(9.8, "SR+TP", "end of the head against its foot; 9.5 past the case edge from above", 1.0),
    ),
    dims=dict(slot_w=photo(1.1, "SR", "screwdriver slot", 0.3)),
    profile=dict(
        solids=[
            dict(cyl=[5.0, 4.0], metal=True),
            dict(cyl=[8.0, 6.3], at=[0, 0, 3.5], bevel=0.4, metal=True),
            dict(box=[8.4, 1.1, 1.2], at=[0, 0, 9.0], turn=-20, cut=True),
        ],
        c="photo",
        src="SR",
        tol=0.5,
    ),
    look=dict(type="terminal", style="gnd"),
    material="nickel plated steel",
    colour="#cfc6b8",
    finish="bright, knurled side",
    refs=[("SR", "straight on"), ("AB6", "at an angle"), ("B_BACK2", "close up")],
    build=["Knurled thumb screw with a slot across its end."],
)
P.part(
    "cable_clip",
    "Cable clip with its screw",
    "hinge",
    dict(
        w=photo(8.6, "SR", "strap", 0.5),
        hgt=photo(14.0, "SR", "top of the round part to the lower end", 0.5),
        protrude=photo(6.0, "AB4+TP", "read at an angle", 1.5),
    ),
    profile=dict(
        what="white plastic strap that loops down; seen from behind, y down",
        solids=[
            dict(cyl=[8.4, 1.2], at=[0, -2.8, 3.2], colour="#e9ecea", alpha=0.8),
            dict(box=[7.8, 8.6, 1.2], at=[0.4, 2.4, 3.2], colour="#e9ecea", alpha=0.8),
            dict(box=[7.8, 1.2, 4.4], at=[0.4, 6.4, 0], colour="#e9ecea", alpha=0.8),
            dict(cyl=[7.0, 2.0], at=[0, -2.8, 4.2], bevel=0.7, metal=True, colour="#d7d7d2"),
            dict(cyl=[3, 4], at=[0, -2.8, 0], metal=True),
        ],
        c="photo",
        src="SR",
        tol=0.8,
    ),
    look=dict(type="hinge"),
    material="white nylon, plated screw",
    colour="#e9ecea",
    finish="milky plastic",
    refs=[("SR", "straight on"), ("AB4", "at an angle")],
    build=["Bent nylon strap held by a cross-head screw; the power cable goes through its loop."],
    unknown=["exact bend"],
)
P.part(
    "rear_screw",
    "Wall screw, black, 6 mm head",
    "screw",
    dict(dia=photo(5.9, "SR", "head", 0.3), h=est(1.8, "usual pan head", 0.6)),
    dims=dict(cross_w=photo(3.0, "SR", "cross recess", 0.4)),
    profile=dict(
        solids=[
            dict(cyl=[5.9, 1.8], bevel=0.6),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 1.0], cut=True),
        ],
        c="photo",
        src="SR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#131314",
    finish="black",
    refs=[("SR", "five of them"), ("AB6", "two of them at an angle")],
    build=["Pan head with a cross recess."],
)
P.part(
    "usb_screw",
    "Small screw beside the USB socket",
    "screw",
    dict(dia=photo(3.9, "SR", "head", 0.3), h=est(1.2, "usual pan head", 0.5)),
    profile=dict(
        solids=[
            dict(cyl=[3.9, 1.2], bevel=0.4),
            dict(box=[2.0, 0.5, 1.0], at=[0, 0, 0.7], cut=True),
            dict(box=[0.5, 2.0, 1.0], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="SR",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#131314",
    finish="black",
    refs=[("SR", "right of the USB socket"), ("AB4", "at an angle")],
    build=["Pan head with a cross recess."],
)
# lettering on the keys (the builder's own check picture draws it to fit the key, larger than it is)
for i, n, t, w in (
    ("key_big", 3.3, 0.3, "capitals; SYNC is 11.5 wide, STUTTER 19.0, CUE 8.9, the play/pause sign 7.9 x 5.1"),
    ("key_rect", 2.6, 0.3, "capitals and digits; SLICE is 7.3 wide, FX1 4.9, the headphones sign 5.6 x 3.7"),
    ("key_sq", 2.7, 0.5, "digits"),
    ("key_deck", 3.0, 0.5, "digit"),
):
    P.parts[i]["dims"]["cap_letter_h"] = photo(n, "TP", w, t)
    P.parts[i]["detail"].append(f"Lettering {n} mm high in the middle of the top ({w}).")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "layout.py")).read())
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
