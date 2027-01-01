"""Numark N4 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-n4"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/n4___quickstart_guide___v1.3.pdf"
for k, pg, t in (
    ("TR", 7, "Guide p.7: right deck, drawn from above"),
    ("TL", 6, "Guide p.6: rear left part, drawn from above"),
    ("TM", 7, "Guide p.7: mixer, drawn from above"),
    ("RV", 6, "Guide p.6: rear, drawn straight on"),
    ("FV", 5, "Guide p.5: front, drawn straight on"),
):
    P.source(k, MAN, page=pg, title=t, tag="drw", tol=0.4)
P.source("SPEC", MAN, page=33, title="Guide p.33: specifications")
for k, f, t in (
    ("TOPV", "numark_n4_top_vdj_lg_02.jpg", "Maker picture, straight from above, black print of the bare unit, 1200 px"),
    (
        "FLAT",
        "sera_numark-n4-top-down-flat-xl.jpg",
        "Serato hardware page, straight from above, grey overlay sheet on the rear part, 1800 px",
    ),
    ("TANGLE", "sera_numark-n4-top-down-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("ANGLE", "numark_n4_angle_vdj_lg_02.jpg", "Maker picture, three-quarter view, black print"),
    ("FANGLE", "numark_n4_frontangle_vdj_lg_02.jpg", "Maker picture from the front and above, black print"),
    ("FRONT", "numark_n4_front_lg_02.jpg", "Maker picture, front"),
    ("REAR", "numark_n4_back_lg_02.jpg", "Maker picture, rear"),
    ("USED", "marktplaats_9cf78ca8-27ed-46f3-96c4-258ef417f996.jpg", "Used unit from above, keys off, 1600 px"),
    ("BOX", "marktplaats_f77864ed-2b15-4501-9cbd-05c356547b45.jpg", "Used unit with its box"),
    ("HP", "audiofanzine_numark-n4-6516047.jpg", "User photo: headphone jacks and front edge close up, 1884 px"),
    ("KEYS", "digitaldjtips_cues.jpg", "Review photo: keys close up"),
    ("REV", "audiofanzine_numark-n4-127677.jpg", "Review site copy, three-quarter view with the grey overlay"),
):
    P.source(k, f, title=t)
T, TM, RV, FV = (
    P.drawing("work/topr.json", "TR"),
    P.drawing("work/topm.json", "TM"),
    P.drawing("work/rearv.json", "RV"),
    P.drawing("work/frontv.json", "FV"),
)
d = lambda v, how, tol=0.4, s="TR": drw(v, s, how, tol)
pl = lambda v, how="place read on both straight pictures laid on the drawing", tol=0.5: photo(v, "FLAT+TOPV", how, tol)
fr = lambda v, how, tol=0.6: photo(v, "FRONT", how + " (2.0 px a mm)", tol)
re_ = lambda v, how, tol=0.6: photo(v, "REAR", how + " (2.0 px a mm)", tol)
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(571.5, "SPEC", "22.5 in", 0.5), d(298.4, "case without sockets, jacks and knobs", 0.5)
H, FOOT = d(57.2, "top face above the desk, rear and front elevation", 0.4, "RV"), d(2.5, "pads under the case", 0.3, "FV")
P.identity = dict(
    brand="Numark",
    model="N4",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=est(2011, "first reviews are of 2011", 1),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["silver with a gloss black top"],
)
XC, YC = float(W) / 2, float(D) / 2
FEET = [(42.4, 42.0), (529.1, 42.0), (42.4, 256.4), (529.1, 256.4)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(20.0, "plan corners, drawn 21 by 17", 1.5),
    published=dict(
        width_mm=pub(571.5, "SPEC", "22.5 in"),
        depth_mm=pub(304.8, "SPEC", "12.0 in, over jacks and sockets"),
        height_mm=pub(61.0, "SPEC", "2.4 in; the browse knob stands higher"),
        weight_kg=pub(3.2, "SPEC", "7.1 lb"),
    ),
    measured=dict(
        joint_z_mm=d(31.1, "joint of the two shells", 0.4, "RV"),
        overall_height_mm=d(74.9, "desk to the top of the browse knob", 0.5, "RV"),
        side_recess_depth_mm=d(6.4, "grip in both end walls"),
    ),
    feet=dict(
        count=4,
        size_mm=[24.5, 24.5],
        centres_mm=[list(q) for q in FEET],
        note="x from the front and rear elevation; how far they sit from the front and rear edge is estimated, no picture of the underside was found",
    ),
    engine=dict(
        body_color="#c3c5c7",
        face_color="#c3c5c7",
        top_color="#0a0a0b",
        legend_color="#f0f0f0",
        legend_dim_color="#cfcfd0",
        top_roughness=0.16,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[22.2, 211.0], finish="gloss black sheet"),
        dict(id="mixer", x=[211.0, 360.0], finish="the same sheet"),
        dict(id="deck_right", x=[360.0, 549.3], finish="the same sheet"),
    ],
)
P.materials = [
    dict(part="case", material="ABS (est)", finish="satin silver metallic paint", color="#c3c5c7", src="TANGLE+HP"),
    dict(
        part="top",
        material="clear sheet printed on its back or lacquered metal (est)",
        finish="mirror gloss black, white print",
        color="#0a0a0b",
        src="FANGLE+HP",
    ),
    dict(
        part="jog wheel",
        material="plastic with silver paint, black plate",
        finish="satin silver, fine textured black",
        color="#c9cbcd",
        src="HP",
    ),
]
P.specs = dict(
    power="12 V DC, 2 A, or USB",
    audio_out="XLR pair and RCA MASTER, RCA BOOTH, 6.35 and 3.5 mm headphones",
    audio_in="two RCA inputs with line / phono switches, two 6.35 mm microphones",
    jog="touch sensitive, not motorised",
    weight_kg=3.2,
)
P.io = [
    dict(panel="rear", what="XLR BALANCED OUTPUT", count=2),
    dict(panel="rear", what="RCA pairs: MASTER, BOOTH, INPUT B, INPUT A", count=4),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="12 V DC", count=1),
    dict(panel="rear", what="GND post", count=1),
    dict(panel="front", what="microphone 6.35 mm", count=2),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
]
P.check("depth with jacks and sockets on the drawing", 307.0, 304.8, "SPEC", 1.5)
P.check("case height with feet on the front elevation, width as scale", 57.2, 61.0, "SPEC", 7)
P.check("RCA pitch on the rear elevation against the usual 14 mm", 33.4 - 19.5, 14.0, "RV", 1.5)
P.check("FX key pitch, picture against drawing", 26.7, 18.26 * 1.47097, "TR", 1.0)
P.check("left jog to right jog, mixer drawing against picture", 311.1, 310.7, "FLAT", 0.5)
# ---- case ----------------------------------------------------------------------------------------------------------------
Z0 = float(FOOT)
J = 31.1 - Z0
TZ = float(H) - Z0


def half(q):
    return [[-(XC - i), z] for i, z in q] + [[XC - i, z] for i, z in q[::-1]]


UP = [(0.0, J), (0.85, 47.1 - Z0), (5.0, 51.7 - Z0), (8.4, 53.5 - Z0), (15.0, 56.2 - Z0), (19.3, 57.0 - Z0), (22.2, TZ)]
LO = [(21.5, 0.0), (17.6, 0.3), (10.0, 2.6), (6.2, 4.7), (5.0, 5.5), (1.0, 9.8), (0.0, J)]


def plan_():
    q = []
    for sx, sy, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        c = [
            [
                sx * (XC - 21) + 21 * math.cos(math.radians(a0 + 10 * i)),
                sy * (YC - 17.2) + 17.2 * math.sin(math.radians(a0 + 10 * i)),
            ]
            for i in range(10)
        ]
        g = [[sx * XC, 69.6 - YC], [sx * 279.3, 79.6 - YC], [sx * 279.3, 218.9 - YC], [sx * XC, 228.8 - YC]]
        q += c + (g if (sx, sy) == (1, -1) else g[::-1] if (sx, sy) == (-1, 1) else [])
    return [[round(a, 2), round(b, 2)] for a, b in q]


PLAN = plan_()
SIDE_UP = [
    [-YC, J - 1],
    [-YC + 0.3, 48.3 - Z0],
    [-YC + 3.6, TZ - 0.4],
    [-YC + 4.6, TZ],
    [YC - 4.6, TZ],
    [YC - 3.6, TZ - 0.4],
    [YC - 0.3, 48.3 - Z0],
    [YC, J - 1],
]
SIDE_LO = [
    [-YC + 6.5, 0],
    [-YC + 0.6, 11.1 - Z0],
    [-YC, J],
    [-YC, 43.2 - Z0],
    [YC, 43.2 - Z0],
    [YC, J],
    [YC - 0.6, 11.1 - Z0],
    [YC - 6.5, 0],
]
P.part(
    "upper_shell",
    "Upper shell with sloping ends",
    "chassis",
    dict(w=W, d=D, h=H - 31.1),
    dims=dict(
        joint_z=d(31.1, "joint above the desk", 0.4, "RV"),
        end_break_z=d(47.1, "end wall below, slope above", 0.4, "RV"),
        end_slope_run=d(22.2, "end wall to the flat top", 0.5, "RV"),
        panel_notch_x0=d(22.0, "ends of the front and rear panel; the edge leans by 1 mm", 0.5, "RV"),
        panel_notch_top_z=d(43.4, "upper edge of both panels", 0.4, "RV"),
        front_slope_z=d(48.3, "edge between the slope and the wall", 0.5, "RV"),
        front_slope_run=photo(3.6, "FLAT", "narrow bright strip at the front edge against the whole rim of 8.4", 1.0),
        pocket_w=d(527.1, "black sheet, x 22.2 to 549.3"),
        pocket_d=d(282.0, "black sheet, y 8.05 to 290", 0.6),
        pocket_depth=est(1.0, "thin sheet let in level with the rim", 0.7),
        recess_y0=d(69.6, "grip, rear end of its slope"),
        recess_y1=d(228.8, "grip, front end of its slope"),
        recess_floor_y0=d(79.6, "flat part"),
        recess_floor_y1=d(218.9, "flat part"),
        recess_depth=d(6.4, "x 565.1"),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level of the case, 2.5 above the desk",
        c="drw",
        src="RV+TR",
        tol=0.6,
        solids=[
            dict(pts=half(UP), d=float(D), within=[dict(xy=PLAN, h=70, at=[0, 0, -2]), dict(side=SIDE_UP, w=600)]),
            dict(box=[526.6, 40, 43.4 - 31.1 + 1], at=[0, -YC, J - 1], cut=True),
            dict(box=[526.6, 40, 43.4 - 31.1 + 1], at=[0, YC, J - 1], cut=True),
            dict(box=[527.1, 282.0, 10], r=5.0, at=[0, 149.0 - YC, TZ - 1.0], cut=True),
            dict(box=[520, 262, TZ - J - 1.8], r=4, at=[0, 0, J - 0.4], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#c3c5c7",
    finish="satin silver metallic paint",
    detail=[
        "Each end wall slopes over 22 mm to the flat top; front and rear edges only have a narrow slope.",
        "Both end walls are set back 6.4 mm between y 80 and 219 as a grip, with slanting ends.",
        "The front and rear panel belong to the lower shell and reach up into a notch of the upper shell.",
        "Big maker lettering on the grip of the right end wall: leave blank.",
    ],
    refs=[
        ("RV", "outline of the ends, joint lines"),
        ("TR", "plan, grip and corners"),
        ("TANGLE", "front right corner and right end"),
        ("HP", "front edge close up"),
        ("FLAT", "rim from above"),
    ],
    build=[
        "Front outline pulled along the depth, cut to the plan outline with its grips.",
        "Slope the front and rear edge.",
        "Sink the pocket for the black sheet.",
    ],
    unknown=["wall thickness", "left end wall: taken as the mirror image of the right one"],
)
gcut = lambda q: dict(
    pts=[[70 - YC, -2], [79.6 - YC, -0.5], [124 - YC, J - 3.5], [174.5 - YC, J - 3.5], [218.9 - YC, -0.5], [228.8 - YC, -2]],
    d=60,
    turn=90,
    at=[q * (XC + 5), 0, 0],
    cut=True,
)
P.part(
    "lower_shell",
    "Lower shell with front and rear panel",
    "panel",
    dict(w=W, d=D, h=d(40.7, "2.5 to 43.2 above the desk", 0.4, "RV")),
    dims=dict(
        panel_x0=d(22.8, "panel at its upper edge", 0.5, "RV"),
        panel_x1=d(548.7, "panel at its upper edge", 0.5, "RV"),
        panel_top_z=d(43.2, "upper edge of both panels", 0.4, "RV"),
        panel_low_z=d(11.1, "fold between panel and lower strip", 0.5, "RV"),
        end_slope_run=d(21.5, "lower edge of the ends", 0.6, "FV"),
        low_strip_run=photo(
            6.5, "TANGLE", "the strip below the panels leans in: only a 3 px dark line shows on the solved picture", 1.5
        ),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level of the case, 2.5 above the desk",
        c="drw",
        src="RV+TR+TANGLE",
        tol=1.0,
        solids=[
            dict(pts=half(LO), d=float(D), within=[dict(xy=PLAN, h=70, at=[0, 0, -2]), dict(side=SIDE_LO, w=600)]),
            gcut(1),
            gcut(-1),
            dict(
                pts=[[-264.1, J - 0.2], [-262.95, 43.2 - Z0], [262.95, 43.2 - Z0], [264.1, J - 0.2]], d=2.5, at=[0, -YC + 1.25, 0]
            ),
            dict(
                pts=[[-264.1, J - 0.2], [-262.95, 43.2 - Z0], [262.95, 43.2 - Z0], [264.1, J - 0.2]], d=2.5, at=[0, YC - 1.25, 0]
            ),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#b9bbbd",
    finish="satin silver metallic paint, a little darker than the upper shell",
    detail=[
        "Below the grips the lower shell is cut away on a slant so that fingers fit under the case; seen on the rear half of the right end (TANGLE, ANGLE), the front half is taken as its mirror image.",
        "Maker lettering on the front right and with the model name on the rear: leave blank.",
    ],
    refs=[
        ("RV", "rear elevation"),
        ("FV", "front elevation"),
        ("TANGLE", "right end with the slanting cut"),
        ("ANGLE", "the same on the other print"),
        ("REAR", "rear panel"),
    ],
    build=["Mirror-image outline below the joint.", "Cut the slants below the grips.", "Raise both panels to 43.2 mm."],
    unknown=["the whole underside: no picture was found"],
)
P.part(
    "top_sheet",
    "Top sheet, gloss black, one piece",
    "plate",
    dict(w=d(527.1, "x 22.2 to 549.3"), d=d(282.0, "y 8.05 to 290", 0.6), h=est(1.0, "usual sheet", 0.7)),
    dims=dict(corner_r=d(5.0, "sheet corners", 0.6), gap_w=photo(0.4, "TANGLE", "fine line round the sheet", 0.2)),
    look=dict(type="plate"),
    material="printed sheet (est)",
    colour="#0a0a0b",
    finish="mirror gloss black with white print",
    detail=[
        "A grey paper-thin overlay for Serato DJ Intro came with later units; it covers x 74 to 498, y 9 to 90 and repeats the texts with other names. Model the bare black print."
    ],
    refs=[
        ("TR", "outline and openings"),
        ("TOPV", "black print"),
        ("USED", "used unit without overlay"),
        ("FLAT", "overlay in place"),
        ("HP", "gloss and frames close up"),
    ],
    build=["Flat sheet, one opening for every control, see assembly.json."],
    unknown=["material and thickness"],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(
        w=d(24.5, "front elevation", 0.5, "FV"),
        d=est(24.5, "taken as wide as it is drawn from the front; round or square is not known", 4),
        h=FOOT,
    ),
    dims=dict(corner_r=est(3.0, "not visible", 2)),
    look=dict(type="foot"),
    material="rubber",
    colour="#101010",
    finish="matt",
    refs=[("FV", "pads seen from the front"), ("RV", "the same two places from behind")],
    build=["Low pad under each corner."],
    unknown=["shape seen from below", "distance to the front and rear edge"],
)
P.place("upper_shell", "case", XC, YC, FOOT)
P.place("lower_shell", "bottom", XC, YC, FOOT, parent="case")
P.place("top_sheet", "top", d(285.75, "middle of the sheet"), d(149.0, "middle of the sheet"), float(H) - 1.0, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        d(x, "centre of the pad", 0.5, "FV"),
        est(y, "not visible: about as far from the front and rear edge as from the ends", 25),
        0,
        parent="bottom",
    )
# ---- controls ------------------------------------------------------------------------------------------------------------
WHITE, SILVER = "#f0f0f0", "#d4d6d8"
AMB, BLUE, RED, GREEN = "#ff9a1f", "#2f8fe8", "#f0382c", "#8fd14a"
hr = lambda v, how, tol=0.4: d(v, how, tol, "RV")
KZ = [
    [6.45, 0.2],
    [6.2, 2.9],
    [5.2, 14.5],
    [4.2, 15.7],
    [2.5, 15.95],
    [0, 16.0],
]  # the drawing gives 17.1; three solved pictures and the rear picture give 15.8 to 16.0


def slots(n, r0, z0, r1, z1, w, dp):
    o, lean = [], math.atan2(r0 - r1, z1 - z0)
    L = math.hypot(r0 - r1, z1 - z0)
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        o.append(
            dict(
                box=[w, dp * 2, L],
                turn=0,
                at=[r0 * math.cos(a), r0 * math.sin(a), z0],
                axis=[-math.sin(lean) * math.cos(a), -math.sin(lean) * math.sin(a), math.cos(lean)],
                cut=True,
            )
        )
    return o


def knob(id, name, fin, refs):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=hr(12.9, "widest, at the foot", 0.3),
            h=photo(
                16.3 if fin else 16.0,
                "TANGLE+ANGLE+FANGLE+REAR",
                "eight caps on three solved pictures 15.8, rear picture 16.0; the drawing has 17.1",
                0.5,
            ),
        ),
        look=dict(type="knob", style="fluted no_pointer", cap_color="#141415", body_color="#0f0f10", ribs=8),
        dims=dict(
            dia_at_14_5=hr(10.4, "upper edge of the side", 0.3),
            top_flat_dia=hr(8.4, "inside the chamfer", 0.4),
            slot_count=d(8, "slots counted from above, one every 45 degrees", 0, "TM"),
            slot_w=photo(1.0, "TANGLE", "dark notches in the upper edge", 0.3),
            gap=hr(0.2, "under the knob", 0.2),
            **(
                dict(
                    fin_w=photo(0.8, "FLAT", "raised rib from the middle to the edge", 0.2),
                    fin_len=photo(5.0, "FLAT", "from the middle to just past the edge", 0.4),
                    fin_h=hr(0.6, "above the cap", 0.3),
                )
                if fin
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="RV",
            tol=0.4,
            solids=[dict(rz=KZ)]
            + slots(8, 6.05, 5.0, 4.95, 16.4, 0.9, 0.45)
            + (
                [
                    dict(box=[0.8, 5.4, 0.9], at=[0, -2.5, 15.45], colour="#1b1b1c"),
                    dict(box=[0.8, 0.8, 10.0], at=[0, -5.2, 6.0], axis=[0, 0.08, 1], colour="#1b1b1c"),
                ]
                if fin
                else []
            ),
        ),
        material="soft-touch plastic (est)",
        colour="#121213",
        finish="matt black" + (", the pointer is a raised black rib, not painted" if fin else ""),
        detail=[
            "Leaning side with eight narrow slots that show as notches in the upper edge.",
            "A white printed ring lies round its foot.",
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=photo(300, "FLAT", "MIN and MAX marks at about 212 and 148 degrees", 10) if fin else None,
        ),
        refs=refs,
        build=["Revolve the outline.", "Cut eight slots."] + (["Raised rib on the cap and down the side."] if fin else []),
    )


knob(
    "knob",
    "Rotary knob with a raised pointer rib",
    True,
    [
        ("RV", "side outline"),
        ("TM", "plan with eight slots"),
        ("TANGLE", "mixer knobs at an angle"),
        ("REAR", "knobs from behind"),
        ("FLAT", "ribs and white rings"),
    ],
)
knob(
    "fx_knob",
    "FX knob, no pointer",
    False,
    [
        ("RV", "side outline"),
        ("TANGLE", "four FX knobs at an angle"),
        ("REAR", "FX knobs from behind"),
        ("FLAT", "smooth caps from above"),
    ],
)
P.part(
    "browse_knob",
    "BROWSE knob, large, press",
    "encoder",
    dict(dia=hr(20.0, "widest, at the foot", 0.6), h=hr(17.7, "top above the sheet", 0.4)),
    look=dict(type="encoder", style="large", cap_color="#141415", ribs=8),
    dims=dict(
        top_dia=photo(14.5, "REAR", "upper edge against the foot", 0.8),
        slot_count=photo(12, "REAR", "slots seen on the near side, about six", 3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="RV+REAR",
        tol=0.6,
        solids=[dict(rz=[[10.0, 0.2], [9.6, 3.5], [8.2, 14.6], [7.2, 16.6], [4.0, 17.5], [0, 17.7]])]
        + slots(12, 9.35, 5.5, 8.05, 15.5, 1.0, 0.4),
    ),
    material="soft-touch plastic (est)",
    colour="#121213",
    finish="matt black, slightly domed, no pointer",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("RV", "height"), ("TANGLE", "big knob between the small ones"), ("REAR", "side"), ("FLAT", "plan and white ring")],
    build=["Revolve the outline.", "Cut twelve slots."],
    unknown=["detents"],
)

SRC4 = [
    ("TR", "plan"),
    ("FLAT", "lit, from above"),
    ("TANGLE", "side of the keys"),
    ("USED", "off: milky grey rim, black top"),
    ("KEYS", "keys close up"),
]


def key(id, name, w, dd, bw, bd, tw, td, h, lit, refs=SRC4, r=1.0, cap="#121214", **k):
    """w, dd: silver frame; bw, bd: key body; tw, td: black top field"""
    gw, gd = round(float(w) - 2.0, 2), round(float(dd) - 2.0, 2)
    P.part(
        id,
        name,
        "button",
        dict(w=bw, d=bd, h=h, corner_r=d(r, "corner of the key", 0.4)),
        dims=dict(
            frame_w=w,
            frame_d=dd,
            frame_line=d(1.0, "silver frame", 0.2),
            frame_h=hr(0.3, "silver frame above the sheet", 0.2),
            opening_w=d(gw, "inside the frame"),
            opening_d=d(gd, "inside the frame"),
            opening_corner_r=d(0.8, "inside the frame", 0.3),
            top_w=tw,
            top_d=td,
            travel=est(0.4, "tact switch under the key", 0.3),
        ),
        look=dict(type="button", style="framed", hole=dict(w=gw, d=gd), light=lit),
        profile=dict(
            kind="solids",
            base="top face",
            c="drw",
            src="TR+RV",
            tol=0.4,
            solids=[
                dict(inset=[[0, 0], [0, 0.2], [0.12, 0.3]], w=float(w), d=float(dd), r=1.5, colour=SILVER, metal=True),
                dict(box=[gw, gd, 3], r=0.8, at=[0, 0, -1], cut=True),
                dict(
                    inset=[[0, -1.5], [0, float(h) - 0.8], [0.5, float(h) - 0.15], [1.1, float(h) - 0.06]],
                    w=float(bw),
                    d=float(bd),
                    r=r,
                    colour="#cfd0d2",
                    glow=0.2,
                ),
                dict(box=[float(tw), float(td), 0.08], r=0.2, at=[0, 0, float(h) - 0.08], colour=cap),
            ],
        ),
        colour="#cfd0d2",
        material="translucent milky plastic with a black printed top",
        light=dict(colour=lit, where="the rim all round; the lettering of CUE, PLAY and LOAD glows through the top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        detail=["A raised silver frame 1 mm wide lies round the key.", "Off, the rim is milky grey."],
        build=["Rounded block with a bevelled translucent rim.", "Black field on top.", "Silver frame on the sheet."],
        **k,
    )


key(
    "key_bar",
    "Key, 15 by 7 mm (FX, loop, LOAD, CUE, SHIFT, DECK, TAP, SYNC)",
    d(18.4, "silver frame"),
    d(10.44, "silver frame"),
    d(15.36, "key"),
    d(7.5, "key"),
    pl(12.3, "black top field"),
    pl(6.5 - 0.9, "black top field"),
    hr(2.0, "top above the sheet", 0.3),
    AMB,
)
key(
    "key_transport",
    "CUE and PLAY key, 22 by 13 mm",
    d(25.4, "silver frame"),
    d(15.5, "silver frame"),
    d(22.4, "key"),
    d(12.5, "key"),
    pl(19.3, "dark top field"),
    pl(9.6, "dark top field"),
    hr(1.9, "top above the sheet", 0.3),
    AMB,
)
key(
    "key_assign",
    "X-FADER ASSIGN key, square",
    d(10.44, "silver frame"),
    d(10.44, "silver frame"),
    d(7.5, "key"),
    d(7.5, "key"),
    pl(5.0, "black top field"),
    pl(5.0, "black top field"),
    hr(1.9, "top above the sheet", 0.3),
    AMB,
)
P.part(
    "key_round",
    "Round key (PITCH RANGE, KEY LOCK, SCRATCH, PITCH BEND)",
    "button",
    dict(dia=d(8.74, "key"), h=hr(1.9, "top above the sheet", 0.4)),
    dims=dict(
        frame_dia=d(11.2, "silver ring"),
        frame_line=d(1.0, "silver ring", 0.2),
        opening_dia=d(9.2, "inside the ring"),
        top_dia=d(4.9, "black middle"),
        travel=est(0.4, "tact switch under the key", 0.3),
    ),
    look=dict(type="button", style="round", hole_dia=9.2, light=AMB),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TR",
        tol=0.4,
        solids=[
            dict(rz=[[4.6, 0], [5.6, 0], [5.6, 0.2], [5.45, 0.3], [4.75, 0.3], [4.6, 0.2], [4.6, 0]], colour=SILVER, metal=True),
            dict(rz=[[4.37, -1.5], [4.37, 0.9], [3.9, 1.5], [2.5, 1.86]], colour="#cfd0d2", glow=0.2),
            dict(cyl=[4.9, 0.08], at=[0, 0, 1.82], colour="#121214"),
        ],
    ),
    colour="#cfd0d2",
    material="translucent milky plastic, black middle",
    light=dict(colour=AMB, where="the ring round the black middle"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("TR", "plan: three circles"), ("FLAT", "lit, from above"), ("TANGLE", "six round keys at an angle"), ("USED", "off")],
    detail=["The sides slope up to the black middle like a low cone."],
    build=["Low cone with a flat black middle.", "Silver ring on the sheet."],
)
# faders
CAPX = [(-9.9, 2.6), (-9.55, 17.0), (9.55, 17.0), (9.9, 2.6)]
cap = lambda: dict(
    w=hr(19.8, "at the base; 19.1 at the top", 0.4),
    d=d(8.9, "at the base; 5.5 at the top", 0.4),
    h=hr(17.2, "top above the sheet, 16.7 to 17.7", 0.5),
    color="#141415",
    finish="satin",
    shape="fin",
    line=True,
    line_color=WHITE,
)
P.part(
    "fader_cap",
    "Fader cap (four channels, crossfader)",
    "fader_cap",
    dict(cap=cap()),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=hr(19.1, "at the top", 0.4),
        top_d=d(5.5, "at the top", 0.4),
        line_w=photo(0.9, "TANGLE", "white line on the middle of both short ends", 0.3),
        line_on_top_len=photo(2.6, "TANGLE", "the line runs in from both ends", 0.6),
        clearance=hr(2.6, "gap to the sheet", 0.4),
        stem_w=photo(4.0, "FRONT", "metal lever under the cap", 1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="RV+TR",
        tol=0.5,
        solids=(
            [
                dict(
                    wide=[[-9.9, 2.6], [-9.55, 16.7], [-9.0, 17.2], [9.0, 17.2], [9.55, 16.7], [9.9, 2.6]],
                    narrow=[[-4.45, 2.6], [-2.75, 16.6], [-2.2, 17.2], [2.2, 17.2], [2.75, 16.6], [4.45, 2.6]],
                )
            ]
            if False
            else [
                dict(
                    pts=[[-9.9, 2.6], [-9.55, 16.7], [-9.0, 17.2], [9.0, 17.2], [9.55, 16.7], [9.9, 2.6]],
                    d=20,
                    within=dict(side=[[-4.45, 2.5], [-2.75, 16.6], [-2.2, 17.3], [2.2, 17.3], [2.75, 16.6], [4.45, 2.5]], w=30),
                ),
                dict(box=[4.0, 1.2, 6.0], at=[0, 0, -3.0], colour="#b9bbbd", metal=True),
            ]
            + [
                q
                for s in (-1, 1)
                for q in (
                    dict(box=[2.6, 0.9, 0.12], at=[s * 7.9, 0, 17.13], colour=WHITE),
                    dict(box=[0.14, 0.9, 13.9], at=[s * 9.86, 0, 2.8], axis=[-s * 0.025, 0, 1], colour=WHITE),
                )
            ]
        ),
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white line over both short ends",
    motion=dict(kind="slide", axis="y (x for the crossfader)", travel_mm=photo(44.5, "FLAT", "first to last mark", 1)),
    refs=[
        ("RV", "front outline and height"),
        ("TR", "plan"),
        ("TANGLE", "four caps and the crossfader at an angle"),
        ("FRONT", "caps from the front"),
        ("USED", "caps on a used unit"),
    ],
    build=["Tapered fin.", "White line on both short ends and a little way over the top."],
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(19.9, "at the ends of the foot; the ridge is 21.9 wide", 0.4),
            d=d(17.0, "drawing 17.3, picture 16.3", 0.6),
            h=hr(11.8, "top above the sheet", 0.5),
            color="#141415",
            finish="satin",
            shape="ridge",
            line=True,
            line_color=WHITE,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        ridge_w=d(21.9, "finger ridge", 0.5),
        ridge_d=photo(6.0, "TANGLE", "ridge against the whole depth", 1.0),
        foot_h=photo(4.0, "REAR", "low wings before and behind the ridge", 1.0),
        clearance=hr(2.0, "gap to the sheet", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="REAR+TANGLE",
        tol=0.8,
        solids=[
            dict(
                side=[
                    [-8.5, 2.0],
                    [-8.5, 3.6],
                    [-7.6, 4.6],
                    [-5.6, 5.4],
                    [-4.0, 7.2],
                    [-3.3, 10.8],
                    [-2.6, 11.7],
                    [-1.6, 11.8],
                    [1.6, 11.8],
                    [2.6, 11.7],
                    [3.3, 10.8],
                    [4.0, 7.2],
                    [5.6, 5.4],
                    [7.6, 4.6],
                    [8.5, 3.6],
                    [8.5, 2.0],
                ],
                w=19.9,
            ),
            dict(box=[21.9, 6.4, 6.6], r=0.8, bevel=0.6, at=[0, 0, 5.2]),
            dict(box=[4.0, 1.2, 6.0], at=[0, 0, -3.0], colour="#b9bbbd", metal=True),
        ]
        + [
            q
            for s in (-1, 1)
            for q in (
                dict(box=[3.0, 0.8, 0.12], at=[s * 9.3, 0, 11.73], colour=WHITE),
                dict(box=[0.14, 0.8, 6.0], at=[s * 10.96, 0, 5.4], colour=WHITE),
            )
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, white pointer at both ends of the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=photo(99.1, "FLAT", "first to last mark", 1)),
    refs=[("TR", "plan"), ("TANGLE", "both pitch caps at an angle"), ("REAR", "height and wings"), ("ANGLE", "side")],
    build=["Saddle outline pulled along the width.", "Finger ridge a little wider than the foot.", "White line at both ends."],
)
for id, n, L, w in (
    ("slot_channel", "Slot frame, channel fader", 54.2, 5.0),
    ("slot_cross", "Slot frame, crossfader", 54.6, 5.0),
    ("slot_pitch", "Slot frame, pitch slider", 111.0, 5.0),
):
    P.part(
        id,
        n,
        "bezel",
        dict(w=pl(w, "silver frame"), d=pl(L, "silver frame", 0.7), h=hr(0.3, "like the key frames", 0.2)),
        look=dict(type="bezel"),
        dims=dict(
            line_w=photo(0.9, "TANGLE", "bright rim round the dark slot", 0.3), slot_w=photo(3.2, "TANGLE", "inside the rim", 0.4)
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="FLAT+TANGLE",
            tol=0.4,
            solids=[
                dict(inset=[[0, 0], [0, 0.2], [0.12, 0.3]], w=w, d=L, r=2.4, colour=SILVER, metal=True),
                dict(box=[3.2, L - 1.8, 3], r=1.5, at=[0, 0, -1], cut=True),
            ],
        ),
        material="silver print or trim",
        colour=SILVER,
        finish="satin silver, round ends",
        refs=[("TANGLE", "slots at an angle"), ("TR", "plan"), ("FLAT", "from above")],
        build=["Thin rim with round ends round the slot."],
    )
# jogs
a0 = lambda i: math.radians(11.25 * (i + 0.5))
lean = math.atan2(77.0 - 68.1, 13.5 - 2.1)
notch = [
    dict(
        cyl=[4.2, 14],
        at=[(78.3) * math.cos(a0(i)) - 2.6 * math.cos(a0(i)), 78.3 * math.sin(a0(i)) - 2.6 * math.sin(a0(i)), 5.0],
        axis=[-math.sin(lean) * math.cos(a0(i)), -math.sin(lean) * math.sin(a0(i)), math.cos(lean)],
        cut=True,
    )
    for i in range(32)
]
P.part(
    "jog_ring",
    "Raised silver ring round the jog",
    "ring",
    dict(dia=d(158.7, "outer edge"), h=hr(1.0, "above the sheet", 0.4)),
    dims=dict(inner_dia=d(155.2, "inner edge", 2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="TR",
        tol=0.4,
        solids=[dict(rz=[[77.6, 0], [79.35, 0], [79.35, 0.5], [78.9, 1.0], [78.1, 1.0], [77.6, 0.5], [77.6, 0]])],
    ),
    look=dict(type="ring"),
    material="plastic, silver paint",
    colour=SILVER,
    finish="bright satin silver",
    refs=[("TR", "two circles"), ("HP", "ring close up in front of the wheel"), ("FLAT", "from above")],
    build=["Low rounded ring."],
)
P.part(
    "jog_wheel",
    "Jog wheel body with 32 grooves",
    "jog",
    dict(dia=hr(154.0, "widest, at the foot", 1.0), h=hr(14.0, "silver lip above the sheet", 0.5)),
    look=dict(
        type="jog_wheel", style="fluted metal", top_finish="vinyl", top_color="#141414", rim_color="#c9cbcd", hub_color="#b9bbbd"
    ),
    dims=dict(
        gap_dia=d(155.2, "inside the silver ring", 2),
        top_dia=d(136.2, "upper edge of the slope", 0.8),
        lip_inner_dia=d(131.4, "inside the silver lip", 0.8),
        groove_count=d(32, "grooves counted: one every 11.25 degrees", 0),
        groove_w=d(4.2, "round-bottomed groove", 0.4),
        groove_z0=hr(5.0, "round lower end", 0.6),
        gap_under=hr(2.1, "dark gap to the sheet", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="RV+TR",
        tol=0.6,
        solids=[
            dict(rz=[[76.5, 2.1], [77.0, 2.6], [76.6, 3.6], [68.4, 13.2], [67.6, 14.0], [66.2, 14.0], [65.7, 13.6], [0, 13.6]])
        ]
        + notch,
    ),
    material="plastic, silver paint",
    colour="#c9cbcd",
    finish="satin silver",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("HP", "grooves and lip close up"),
        ("RV", "side outline"),
        ("TR", "plan with 32 grooves"),
        ("TANGLE", "both wheels at an angle"),
        ("FRONT", "wheel from the front"),
    ],
    detail=["Each groove has a round lower end that catches the light; it runs out through the upper edge."],
    build=["Revolve the outline.", "Cut 32 round grooves along the slope."],
)
P.part(
    "jog_plate",
    "Jog plate, black",
    "jog",
    dict(dia=d(130.0, "black plate, radius 64 to 65", 1.0), h=est(1.0, "level with or just above the lip", 0.5)),
    dims=dict(sign_dia=d(50.1, "round maker sign"), sign_inner_dia=d(44.8, "inside its bright edge")),
    profile=dict(
        kind="solids",
        c="drw",
        src="RV+TR",
        tol=0.5,
        solids=[
            dict(rz=[[65.0, 0], [65.0, 0.7], [64.6, 1.0], [0, 1.0]]),
            dict(cyl=[50.1, 0.25], at=[0, 0, 1.0], colour="#0b0b0c"),
            dict(cyl=[44.8, 0.06], at=[0, 0, 1.22], colour="#101011"),
        ],
    ),
    look=dict(type="jog_plate"),
    material="plastic with a fine texture",
    colour="#131313",
    finish="fine textured black; round gloss black badge in the middle with a silver maker sign that stays blank",
    refs=[("HP", "plate at a low angle"), ("TR", "plate and badge"), ("FLAT", "plate from above")],
    build=["Flat disc with a soft edge.", "Blank gloss black badge."],
    unknown=["thickness"],
)
P.part(
    "meter",
    "Output meter, two columns of eight",
    "lens",
    dict(
        w=pl(12.3, "outer edges of both columns"),
        d=pl(47.3, "first to last segment"),
        h=est(0.06, "windows level with the sheet", 0.05),
    ),
    dims=dict(led_w=pl(2.3), led_d=pl(5.2), led_pitch=pl(6.0, "mean of eight", 0.1), column_gap=pl(10.0)),
    profile=dict(
        kind="solids",
        c="photo",
        src="FLAT",
        tol=0.3,
        solids=[
            dict(box=[2.3, 5.2, 0.06], at=[x, -21.05 + 6.0 * i, 0], colour=c, glow=0.9)
            for x in (-5, 5)
            for i, c in enumerate(["#ff2a20"] * 2 + ["#e8c62a"] * 6)
        ],
    ),
    look=dict(type="led_meter", style="flush windows"),
    light=dict(colour="two red, six amber", count=16),
    material="windows in the sheet",
    colour="#e8c62a",
    finish="gloss",
    refs=[("FLAT", "meter lit"), ("TOPV", "the same"), ("TANGLE", "segments at an angle"), ("TM", "frame of the meter")],
    build=["Sixteen emissive windows level with the sheet."],
)
P.part(
    "lamp",
    "Round signal lamp",
    "led",
    dict(dia=d(3.2, "circle", 0.3, "TM"), h=est(0.06, "window level with the sheet", 0.05)),
    look=dict(type="led"),
    light=dict(colour="#ffffff", where="POWER, USB and the four PC / LINE lamps"),
    profile=dict(kind="solids", c="drw", src="TM", tol=0.3, solids=[dict(cyl=[3.2, 0.06], colour="#e9eaf0", glow=0.6)]),
    material="window in the sheet",
    colour="#e9eaf0",
    finish="gloss",
    refs=[("TM", "circles"), ("FLAT", "POWER and USB lit"), ("TOPV", "the same")],
    build=["Round window."],
)
P.part(
    "zero_lamp",
    "Zero window of the pitch slider",
    "led",
    dict(w=d(5.0, "lens", 0.4), d=d(2.0, "lens", 0.4), h=est(0.06, "window level with the sheet", 0.05)),
    look=dict(type="led"),
    dims=dict(frame_w=d(7.0, "frame", 0.4), frame_d=d(4.0, "frame", 0.4)),
    light=dict(colour="#ffffff", where="lights at zero"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TR",
        tol=0.4,
        solids=[dict(box=[7.0, 4.0, 0.05], r=0.4, colour=SILVER), dict(box=[5.0, 2.0, 0.08], r=0.2, colour="#8d8f92")],
    ),
    material="window in the sheet",
    colour="#8d8f92",
    finish="gloss, silver edge",
    refs=[("TR", "two frames"), ("FLAT", "from above"), ("TANGLE", "at an angle")],
    build=["Small window with a silver edge."],
)
# front and rear hardware
P.part(
    "front_knob",
    "Front knob (MIC GAIN, TREBLE, BASS)",
    "knob",
    dict(
        dia=d(11.6, "front elevation", 0.3, "FV"),
        protrude=fr(10.0, "stands out as far as the shaded side of the knob shows", 2.0),
    ),
    look=dict(type="knob", style="smooth", body_color="#101011"),
    dims=dict(face_dia=fr(8.5, "flat face", 0.8), pointer_w=fr(1.2, "white bar", 0.3), pointer_len=fr(4.0, "white bar", 0.6)),
    profile=dict(
        kind="solids",
        c="photo",
        src="FV+FRONT+TANGLE",
        tol=1.0,
        solids=[
            dict(rz=[[5.8, 0], [5.8, 2.0], [5.0, 8.8], [4.2, 10.0]]),
            dict(box=[1.2, 4.0, 0.12], at=[0, -2.6, 9.96], colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, white bar",
    motion=dict(kind="rotate", axis="y", range_deg=photo(300, "FRONT", "MIN and MAX marks", 10)),
    refs=[("FV", "circle and scale"), ("FRONT", "four knobs"), ("TANGLE", "they stand out of the front")],
    build=["Slightly tapered knob with a white bar."],
    unknown=["exact length"],
)
P.part(
    "jack_635",
    "6.35 mm jack with hexagonal nut",
    "socket",
    dict(dia=d(16.5, "nut over the corners", 0.3, "FV"), protrude=photo(3.5, "TANGLE", "nut in front of the panel", 1.2)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=d(11.2, "threaded bush", 0.3, "FV"), hole_dia=pub(6.35, "SPEC", "1/4 inch")),
    profile=dict(
        kind="solids",
        c="drw",
        src="FV+HP",
        tol=0.8,
        solids=[
            dict(
                xy=[[8.25 * math.cos(math.radians(60 * i + 30)), 8.25 * math.sin(math.radians(60 * i + 30))] for i in range(6)],
                h=2.6,
            ),
            dict(rz=[[3.2, 0], [5.6, 0], [5.6, 3.2], [5.2, 3.5], [3.6, 3.5], [3.2, 3.1], [3.2, 0]]),
            dict(cyl=[6.3, 0.2], at=[0, 0, 2.61], colour="#020202"),
        ],
    ),
    material="black plastic nut and bush",
    colour="#121213",
    finish="satin black",
    standard="jack-6.35-panel",
    refs=[("HP", "headphone jack close up"), ("FV", "nut and bush"), ("FRONT", "three jacks")],
    build=["Hexagonal nut, bush, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=d(7.4, "outer ring", 0.3, "FV"), protrude=est(0.4, "nearly level with the panel", 0.4)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=pub(3.5, "SPEC", "1/8 inch")),
    material="black plastic",
    colour="#121213",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("HP", "jack with a plug in it"), ("FV", "circles"), ("FRONT", "place")],
    build=["Black ring, dark hole."],
)
slide = lambda id, n, w, h2, dia, off, col, refs: P.part(
    id,
    n,
    "switch",
    dict(w=w, hgt=h2, protrude=photo(3.0, "TANGLE" if id == "switch_front" else "REAR", "round tip in front of the panel", 1)),
    look=dict(type="switch", style="slide"),
    dims=dict(
        knob_dia=d(dia, "round tip", 0.3, "FV" if id == "switch_front" else "RV"),
        travel=d(2 * off, "the two drawn places of the tip", 0.3, "FV" if id == "switch_front" else "RV"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="FV+FRONT" if id == "switch_front" else "RV+REAR",
        tol=0.6,
        solids=[
            dict(box=[float(w), float(h2), 0.06], r=min(float(w), float(h2)) / 2 - 0.01, colour="#0a0a0a"),
            dict(
                cyl=[dia, 3.0], at=[-off, 0, 0] if id == "switch_front" else [0, off, 0], bevel=0.4, colour="#d9dbdd", metal=True
            ),
        ],
    ),
    material="metal-look tip in a black slot",
    colour="#d9dbdd",
    finish="turned silver tip",
    motion=dict(kind="slide", travel_mm=2 * off),
    refs=refs,
    build=["Dark slot with round ends, silver tip."],
)
slide(
    "switch_front",
    "Slide switch, sideways",
    d(11.7, "slot", 0.5, "FV"),
    d(7.6, "slot", 0.3, "FV"),
    5.5,
    2.0,
    0,
    [("FV", "slot and both places of the tip"), ("FRONT", "four switches"), ("TANGLE", "tips stand out")],
)
slide(
    "switch_rear",
    "Slide switch, upright",
    re_(7.6, "slot"),
    re_(9.6, "slot"),
    5.5,
    0.95,
    0,
    [("RV", "both places of the tip"), ("REAR", "three switches"), ("REV", "the same unit from the other side")],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(
        dia=hr(8.4, "metal barrel", 0.3),
        protrude=d(8.0, "sockets reach about 8 mm out of the wall, case 298.4 of 307 overall", 1.0),
    ),
    look=dict(type="socket", style="rca_white"),
    dims=dict(bush_dia=hr(11.7, "black ring", 0.3), pitch=hr(13.9, "19.5 to 33.4", 0.2), pin_hole_dia=hr(3.6, "middle", 0.3)),
    material="gold plated barrel, white or red insert",
    colour="gold barrel, red R, white L",
    finish="gold",
    standard="rca-panel-jack",
    refs=[("RV", "circles"), ("REAR", "eight sockets, gold with white and red"), ("TR", "they stand out of the rear")],
    build=["Black ring, gold barrel, coloured insert, dark hole."],
)
P.part(
    "xlr",
    "XLR output, three pins",
    "socket",
    dict(dia=hr(22.0, "flange", 0.3), protrude=re_(1.5, "thin flange", 1)),
    look=dict(type="socket", style="xlr_m"),
    dims=dict(
        well_dia=hr(16.6, "inner edge", 0.3),
        pin_dia=hr(2.5, "three pins", 0.2),
        pin_circle_dia=hr(9.0, "pins at 9, 3 and 6 o'clock", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="RV+REAR",
        tol=0.6,
        solids=[
            dict(rz=[[8.3, 0], [11.0, 0], [11.0, 1.0], [10.6, 1.5], [8.6, 1.5], [8.3, 1.2], [8.3, 0]]),
            dict(cyl=[16.6, 0.1], colour="#050505"),
        ]
        + [
            dict(cyl=[2.5, 1.2], at=[x, y, 0], bevel=0.3, colour="#d8b25a", metal=True)
            for x, y in ((-4.5, 0), (4.5, 0), (0, 4.5))
        ],
    ),
    material="black plastic, gold plated pins",
    colour="#101011",
    finish="satin black",
    standard="xlr-3-male-panel",
    refs=[("RV", "circles and pins"), ("REAR", "both sockets"), ("SPEC", "balanced output")],
    build=["Black flange, dark well, three gold pins, latch notch at the top."],
    unknown=["depth of the well"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=re_(13.1, "metal frame"), hgt=re_(10.8, "metal frame"), recess=est(0.5, "nearly level with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    material="plated shell, black tongue",
    colour="#b9bbbd",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REAR", "socket"), ("RV", "opening")],
    build=["Shared USB-B socket with a black tongue."],
)
P.part(
    "dc_jack",
    "12 V DC jack",
    "socket",
    dict(w=re_(10.2, "black square"), hgt=re_(12.0, "black square"), protrude=est(0.4, "nearly level with the wall", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=hr(6.4, "round hole", 0.3), pin_dia=est(2.1, "usual pin", 0.4)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+RV",
        tol=0.7,
        solids=[
            dict(box=[10.2, 12.0, 0.4], r=0.6),
            dict(cyl=[6.4, 0.06], at=[0, 0, 0.4], colour="#020202"),
            dict(cyl=[2.1, 0.3], at=[0, 0, 0.42], colour="#c9cbcd", metal=True),
        ],
    ),
    material="black plastic, metal pin",
    colour="#131314",
    finish="satin black",
    standard="dc-barrel-panel",
    refs=[("REAR", "black square with a pin"), ("RV", "hole")],
    build=["Black square, dark hole, bright pin."],
)
P.part(
    "power_switch",
    "POWER slide switch between two guards",
    "switch",
    dict(w=hr(12.8, "over both guards", 0.6), hgt=hr(10.2, "guards", 0.8), protrude=re_(3.0, "guards in front of the wall", 1.2)),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_w=re_(6.4, "black slider"), slider_hgt=hr(6.4, "black slider", 0.4)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+RV",
        tol=0.8,
        solids=[
            dict(box=[1.8, 10.2, 3.0], r=0.5, bevel=0.6, at=[-5.5, 0, 0], colour="#c9cbcd"),
            dict(box=[1.8, 10.2, 3.0], r=0.5, bevel=0.6, at=[5.5, 0, 0], colour="#c9cbcd"),
            dict(box=[9.2, 6.4, 0.06], colour="#060606"),
            dict(box=[6.0, 6.2, 2.2], bevel=0.3, colour="#131314"),
        ],
    ),
    material="black plastic",
    colour="#131314",
    finish="satin black between two silver guards",
    motion=dict(kind="slide", travel_mm=est(3, "usual", 1.5)),
    refs=[("REAR", "switch between two silver guards"), ("RV", "outline")],
    build=["Two silver guards, black slider."],
)
P.part(
    "cable_clamp",
    "Clamp for the power cable",
    "other",
    dict(w=re_(9.7, "plate"), hgt=re_(15.8, "plate with its point"), protrude=est(4.0, "a finger that holds the cable", 2)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=1.0,
        solids=[
            dict(xy=[[0, -7.9], [4.85, -4.2], [3.3, 6.0], [2.2, 7.9], [-2.2, 7.9], [-3.3, 6.0], [-4.85, -4.2]], h=4.0),
            dict(cyl=[5.6, 0.5], at=[0, -1.6, 4.0], bevel=0.25, colour="#d5d7d9", metal=True),
        ],
    ),
    material="black plastic with a screw",
    colour="#131314",
    finish="satin black",
    refs=[("REAR", "shield-shaped plate with a screw"), ("RV", "screw")],
    build=["Shield-shaped plate, cross-head screw."],
    unknown=["its hook for the cable"],
)
P.part(
    "gnd_post",
    "GND post",
    "terminal",
    dict(dia=re_(8.6, "thumb nut", 0.8), protrude=re_(9.0, "it shows its side below", 3)),
    look=dict(type="terminal"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+RV",
        tol=1.5,
        solids=[
            dict(cyl=[5.0, 4.0], colour="#c9cbcd", metal=True),
            dict(cyl=[8.6, 5.0], at=[0, 0, 4.0], bevel=0.5),
            dict(cyl=[3.6, 0.4], at=[0, 0, 9.0], colour="#d5d7d9", metal=True),
        ],
    ),
    material="metal post, black thumb nut",
    colour="#151516",
    finish="satin black, metal core",
    refs=[("REAR", "post seen from the front and above"), ("RV", "place")],
    build=["Metal foot, black knurled nut, bright screw end."],
    unknown=["length"],
)
P.part(
    "panel_screw",
    "Cross-head screw of the rear sockets",
    "screw",
    dict(dia=re_(5.0, "mean of the heads", 0.5), h=est(1.4, "pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=re_(3.0, "cross", 0.6)),
    material="nickel plated steel",
    colour="#d5d7d9",
    finish="bright",
    refs=[("REAR", "eight bright screws"), ("RV", "places of the sockets")],
    build=["Pan head with a cross recess."],
)

# ---- placement: top ------------------------------------------------------------------------------------------------------
zf = float(H)
DK = dict(
    deck_left=dict(
        j=130.4,
        fx=(90.1, 116.8, 143.5, 170.2),
        y0=25.7,
        k=202.0,
        dk=202.3,
        px=40.0,
        r=40.3,
        b=40.8,
        pb=(33.4, 48.6),
        tr=(115.2, 147.0),
        z=56.75,
        n=1,
    ),
    deck_right=dict(
        j=441.4,
        fx=(401.15, 428.0, 454.85, 481.7),
        y0=25.3,
        k=369.3,
        dk=369.3,
        px=531.2,
        r=532.0,
        b=531.9,
        pb=(524.3, 539.6),
        tr=(425.4, 457.3),
        z=514.25,
        n=2,
    ),
)
FXN = (
    ("EFFECT", "FX parameter 1"),
    ("EFFECT", "FX parameter 2"),
    ("SAMPLE 1", "Sample 1 volume"),
    ("SAMPLE 2", "Sample 2 volume"),
)
for s, q in DK.items():
    n = q["n"]
    for i, x in enumerate(q["fx"]):
        sm = i - 1 + (0 if n == 1 else 2)
        P.put(
            "fx_knob",
            f"{s}.fx_knob{i + 1}",
            (pl(x), pl(q["y0"])),
            s,
            f"FX parameter {i + 1}" if i < 2 else f"Sample {sm} volume",
            label=None,
        )
        P.put(
            "key_bar",
            f"{s}.fx{i + 1}",
            (pl(x), pl(53.9)),
            s,
            f"Effect {i + 1} on / off" if i < 2 else f"Sample {sm}",
            photo_color=AMB,
        )
        P.put(
            "key_bar",
            f"{s}.loop{i + 1}",
            (pl(x), pl(76.8)),
            s,
            ("Loop in", "Loop out", "Reloop", "Smart loop")[i],
            photo_color=AMB,
        )
    P.put("key_bar", f"{s}.shift", (pl(q["k"]), pl(65.0)), s, "Shift", photo_color=AMB)
    P.put("key_bar", f"{s}.deck", (pl(q["dk"]), pl(97.65)), s, "Deck select", photo_color=AMB)
    jx = pl(q["j"], "centre of the silver ring")
    jy = pl(175.1, "centre of the silver ring")
    P.put("jog_wheel", f"{s}.jog", (jx, jy), s, "Jog wheel")
    P.place("jog_plate", f"{s}.jog_plate", jx, jy, zf + 13.6, parent=f"{s}.jog")
    P.place("jog_ring", f"{s}.jog_ring", jx, jy, zf)
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (pl(q["px"], "middle of the slot"), pl(71.95, "middle of the scale")),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=q["px"], y0=17.4, y1=126.6, w=3.2),
        scale=dict(x0=round(q["px"] - 13, 1), x1=round(q["px"] + 13.1, 1), y0=22.4, y1=121.5, ticks=19, major_every=18),
    )
    P.place("slot_pitch", f"{s}.pitch_slot", pl(q["px"]), pl(72.0), zf)
    P.place("zero_lamp", f"{s}.pitch_zero", pl(q["z"]), pl(71.8), zf - 0.02)
    for y, t, nm in (
        (150.5, "pitch_range", "Pitch range"),
        (175.1, "key_lock", "Key lock"),
        (199.9, "scratch", "Scratch / search"),
    ):
        P.put("key_round", f"{s}.{t}", (pl(q["r"]), pl(y)), s, nm, photo_color=AMB)
    P.put("key_bar", f"{s}.tap", (pl(q["b"]), pl(228.1)), s, "Tap tempo", photo_color=AMB)
    P.put("key_bar", f"{s}.sync", (pl(q["b"]), pl(251.4)), s, "Sync", photo_color=AMB)
    for i, x in enumerate(q["pb"]):
        P.put(
            "key_round",
            f'{s}.pitch_bend_{("minus", "plus")[i]}',
            (pl(x), pl(274.0)),
            s,
            f'Pitch bend {("down", "up")[i]}',
            photo_color=AMB,
        )
    P.put(
        "key_transport", f"{s}.cue", (pl(q["tr"][0]), pl(273.75)), s, "Cue", cap_text="CUE", photo_color=GREEN if n == 1 else RED
    )
    P.put(
        "key_transport",
        f"{s}.play",
        (pl(q["tr"][1]), pl(273.75)),
        s,
        "Play / pause",
        cap_icon="triangle and two bars",
        photo_color=BLUE if n == 1 else AMB,
    )
COL, CX = (GREEN, BLUE, RED, AMB), (228.8, 266.6, 304.3, 342.1)
CH = (3, 1, 2, 4)
for c, kx, lx, qx, fx, col in zip(
    CH, CX, (229.1, 267.0, 304.4, 342.4), (229.4, 267.3, 304.7, 342.6), (229.3, 267.2, 304.7, 342.5), COL
):
    P.put("key_bar", f"mixer.load_{c}", (pl(lx), pl(56.7)), "mixer", f"Load to deck {c}", cap_text="LOAD", photo_color=col)
    for y, t in ((74.0, "gain"), (101.0, "treble"), (128.3, "mid"), (155.2, "bass")):
        P.put("knob", f"mixer.{t}_{c}", (pl(kx), pl(y)), "mixer", f"{t.title()}, channel {c}", label=None, sublabel=t.upper())
    P.put(
        "key_bar", f"mixer.pfl_{c}", (pl(qx), pl(178.2)), "mixer", f"Headphone cue, channel {c}", cap_text="CUE", photo_color=col
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (pl(fx, "middle of the slot"), pl(219.4, "middle of the scale")),
        "mixer",
        f"Channel fader {c}",
        type="channel_fader",
        slot=dict(x=fx, y0=193.4, y1=245.8, w=3.2),
        scale=dict(x0=round(fx - 12.4, 1), x1=round(fx + 12.4, 1), y0=197.1, y1=241.6, ticks=10, major_every=9),
    )
    P.place("slot_channel", f"mixer.fader_slot_{c}", pl(fx), pl(219.6), zf)
for x, i, t in (
    (216.5, "cue_mix", "Headphone mix"),
    (241.0, "cue_volume", "Headphone volume"),
    (329.8, "booth", "Booth volume"),
    (354.6, "master", "Master volume"),
):
    P.put("knob", f"mixer.{i}", (pl(x), pl(25.5)), "mixer", t, label=None)
P.put("browse_knob", "mixer.browse", (pl(285.6), pl(25.7)), "mixer", "Browse, press to open", sublabel="BROWSE")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (pl(285.8, "middle of the slot"), pl(270.6, "middle of the slot")),
    "mixer",
    "Crossfader",
    rot=90,
    cap=dict(cap(), w=d(8.9, "cap outline"), d=d(19.8, "cap outline")),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=270.6, x0=259.6, x1=312.4, w=3.2),
    scale=dict(x0=263.3, x1=308.0, y0=258.0, y1=283.0, ticks=11, major_every=10),
)
P.place("slot_cross", "mixer.crossfader_slot", pl(286.0), pl(270.6), zf, rot=90)
P.put(
    "meter",
    "mixer.master_level",
    (pl(285.7, "middle of both columns"), pl(141.55, "middle of the column")),
    "mixer",
    "Master level",
    leds=dict(
        count=8, pitch=6.0, y0=120.5, columns=[280.7, 290.7], w=2.3, d=5.2, colors=["#ff2a20"] * 2 + ["#e8c62a"] * 6, shape="rect"
    ),
)
for i, x, y in (
    ("power_lamp", 285.7, 95.5),
    ("usb_lamp", 285.7, 107.4),
    ("pc_lamp_a", 223.4, 260.7),
    ("line_lamp_a", 235.3, 260.7),
    ("pc_lamp_b", 336.4, 260.7),
    ("line_lamp_b", 348.3, 260.7),
):
    P.put("lamp", f"mixer.{i}", (pl(x), pl(y)), "mixer", i.replace("_", " ").capitalize(), label=None)
for s, xs in (("deck_left", (189.9, 204.4)), ("deck_right", (367.8, 382.4))):
    for i, (c, col) in enumerate(((1, BLUE), (2, RED), (3, GREEN), (4, AMB))):
        P.put(
            "key_assign",
            f"{s}.assign_{c}",
            (pl(xs[i % 2]), pl((260.9, 276.4)[i // 2])),
            s,
            f"Crossfader side for channel {c}",
            cap_text=str(c),
            photo_color=col,
        )
# ---- placement: front and rear -------------------------------------------------------------------------------------------
fp = lambda v, how="front elevation": d(v, how, 2.0, "FV")
fz = d(20.8, "front elevation", 0.4, "FV")
for i, x, n in (
    ("mic1_gain", 78.9, "Microphone 1 gain"),
    ("mic2_gain", 153.6, "Microphone 2 gain"),
    ("mic_treble", 178.4, "Microphone treble"),
    ("mic_bass", 203.1, "Microphone bass"),
):
    P.put("front_knob", f"front.{i}", (fp(x), fz), "front", n, face="front", label=None)
for i, x, n in (
    ("mic1", 104.0, "Microphone 1 in"),
    ("mic2", 128.7, "Microphone 2 in"),
    ("phones_635", 374.8, "Headphones 6.35 mm"),
):
    P.put("jack_635", f"front.{i}", (fp(x), fz), "front", n, face="front")
P.put(
    "jack_35", "front.phones_35", (fp(402.0), d(21.0, "front elevation", 0.4, "FV")), "front", "Headphones 3.5 mm", face="front"
)
for i, x, n in (
    ("mic_on", 228.6, "Microphones on / off"),
    ("source_a", 266.3, "Source PC / input A"),
    ("source_b", 304.0, "Source PC / input B"),
    ("contour", 341.8, "Crossfader curve"),
):
    P.put(
        "switch_front",
        f"front.{i}",
        (fp(x), d(20.0, "front elevation", 0.4, "FV")),
        "front",
        n,
        face="front",
        **(dict(rot=180) if i == "contour" else {}),
    )
rp = lambda v, how="rear elevation", tol=1.5: hr(v, how, tol)
P.put("power_switch", "rear.power", (rp(533.7), rp(18.5)), "rear", "Power", face="rear", label="POWER")
P.put("dc_jack", "rear.dc", (rp(514.7), rp(19.0)), "rear", "12 V DC in", face="rear", label="12V DC, 2A")
P.place("cable_clamp", "rear.clamp", rp(498.4), 0, rp(20.6), face="rear")
P.put("usb_b", "rear.usb", (rp(481.3), rp(18.2)), "rear", "USB", face="rear", label="USB")
for i, x, n in (
    ("usb_in", 462.1, "USB in: record / timecode"),
    ("line_b", 315.8, "Input B line / phono"),
    ("line_a", 246.2, "Input A line / phono"),
):
    P.put("switch_rear", f"rear.{i}", (rp(x), rp(19.2)), "rear", n, face="rear")
for i, x, n in (("xlr_r", 440.3, "Balanced output, right"), ("xlr_l", 409.0, "Balanced output, left")):
    P.put("xlr", f"rear.{i}", (rp(x), rp(25.5)), "rear", n, face="rear")
    for j, (a, b) in enumerate(((10.8, 35.6), (-9.7, 15.3))):
        P.place(
            "panel_screw",
            f"rear.{i}_screw{j + 1}",
            re_(x + a, "against the socket", 1),
            0,
            re_(b, "against the socket", 1),
            face="rear",
        )
P.put("gnd_post", "rear.gnd", (rp(382.3), rp(25.0)), "rear", "Ground", face="rear", label="GND")
for i, x, n in (
    ("master", 362.6, "Master output"),
    ("booth", 337.7, "Booth output"),
    ("input_b", 293.0, "Input B"),
    ("input_a", 268.1, "Input A"),
):
    P.put("rca", f"rear.{i}_l", (rp(x), hr(33.4, "rear elevation")), "rear", f"{n}, left", face="rear", style="rca_white")
    P.put("rca", f"rear.{i}_r", (rp(x), hr(19.5, "rear elevation")), "rear", f"{n}, right", face="rear", style="rca_red")
    P.place(
        "panel_screw",
        f"rear.{i}_screw",
        re_(x - 6.5, "against the sockets", 1),
        0,
        re_(26.2, "against the sockets", 1),
        face="rear",
    )

# ---- printing on the top -------------------------------------------------------------------------------------------------
B = "#0a0a0b"


def say(t, xc, w, y0, y1, c=WHITE, **k):
    P.text(t, [round(xc - w / 2, 2), y0, round(xc + w / 2, 2), y1], "TOPV", color=c, **k)


def box(t, xc, w, y0, y1, tw=None):
    P.print("printed_fill", [round(xc - w / 2, 2), y0, round(xc + w / 2, 2), y1], "TOPV", color=WHITE, corner_r=0.3)
    m = (y0 + y1) / 2
    say(t, xc, tw or min(w - 1.6, 1.35 * len(t)), round(m - 1.0, 2), round(m + 1.0, 2), B)


def line(pts, w=0.4, c=WHITE, **k):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            min(p[0] for p in pts) - w / 2,
            min(p[1] for p in pts) - w / 2,
            max(p[0] for p in pts) + w / 2,
            max(p[1] for p in pts) + w / 2,
        ],
        "TOPV",
        points=pts,
        line_mm=w,
        color=c,
        **k,
    )


def ring(x, y, do, di):
    m = (do + di) / 4
    P.print(
        "printed_arc",
        [round(x - do / 2, 2), round(y - do / 2, 2), round(x + do / 2, 2), round(y + do / 2, 2)],
        "FLAT",
        centre=[x, y],
        r_outer=do / 2,
        arcs=[dict(a0=0, a1=360, w0=round((do - di) / 2, 2), w1=round((do - di) / 2, 2))],
        color=WHITE,
    )


def minmax(x, y, a="MIN", b="MAX", tick=True):
    say(a, x - 6.9, 3.4, round(y + 8.4, 2), round(y + 9.8, 2))
    say(b, x + 8.0, 4.0, round(y + 8.4, 2), round(y + 9.8, 2))
    P.print(
        "printed_ticks",
        [round(x - 10.5, 2), round(y - 10.5, 2), round(x + 10.5, 2), round(y + 10.5, 2)],
        "FLAT",
        centre=[x, y],
        r0=8.7,
        r1=10.9,
        marks=[[210, 0.5], [150, 0.5]] + ([[0, 0.6]] if tick else []),
        color=WHITE,
    )


WID = {
    "EFFECT": 9.4,
    "SAMPLE 1": 11.2,
    "SAMPLE 2": 11.2,
    "SAMPLE 3": 11.2,
    "SAMPLE 4": 11.2,
    "LOOP IN": 9.6,
    "LOOP OUT": 11.6,
    "RELOOP": 9.0,
    "SMART": 8.4,
}
for s, q in DK.items():
    n, L = q["n"], q["n"] == 1
    sm = ("SAMPLE 1", "SAMPLE 2") if L else ("SAMPLE 3", "SAMPLE 4")
    for i, x in enumerate(q["fx"]):
        y = q["y0"]
        ring(x, y, 16.9, 14.3)
        say(("FX PARAM 1", "FX PARAM 2")[i] if i < 2 else sm[i - 2], x, 14.6 if i < 2 else 11.2, 10.6, 12.8)
        if i != 1:
            box("FX SELECT" if i == 0 else "VOLUME", x, 15.8, 13.2, 16.7)
        line([[x, 34.7], [x, 44.1]])
        t = "EFFECT" if i < 2 else sm[i - 2]
        say(t, x, WID[t], 45.1, 47.5, for_=None) if False else say(t, x, WID[t], 45.1, 47.5)
        box(("DELETE", "CUE 1", "CUE 2", "CUE 3")[i], x, 15.8, 60.4, 63.9)
        t = ("LOOP IN", "LOOP OUT", "RELOOP", "SMART")[i]
        say(t, x, WID[t], 67.9, 70.4)
        box(("1/2", "2X", "LEFT", "RIGHT")[i], x, 15.8, 83.3, 86.8)
    kx = q["k"]
    box("SHIFT", kx, 15.7, 71.4, 74.9)
    say(str(n), kx, 2.4, 85.6, 89.8)
    say(str(n + 2), kx, 2.8, 105.5, 109.7)
    P.brand([63.5, 20.0, 74.0, 78.7] if L else [497.0, 19.0, 507.5, 78.0], "TOPV", "maker lettering, reads from the side")
    px = q["px"]
    e = [13.0, 11.5]
    P.print(
        "printed_lines",
        [round(px - 13.1, 2), 22.0, round(px + 13.2, 2), 121.9],
        "TOPV",
        points=[
            [round(px + a, 2), round(22.4 + 5.506 * i, 2), round(px + b, 2), round(22.4 + 5.506 * i, 2)]
            for i in range(19)
            for a, b in ((-e[0 if i in (0, 18) else 1], -2.9), (2.9, e[0 if i in (0, 18) else 1]))
        ],
        line_mm=0.35,
        color=WHITE,
    )
    tx = px + 17.0 if L else px - 17.0
    say("−%", tx, 4.2, 21.4, 23.4)
    say("+%", tx, 4.4, 120.5, 122.5)
    r = q["r"]
    say("PITCH RANGE", r, 18.6, 140.6, 142.9)
    say("KEY LOCK", r, 13.2, 165.2, 167.5)
    say("SCRATCH", r, 12.6, 190.0, 192.3)
    box("SEARCH", r, 12.4, 206.6, 210.0)
    say("TAP", q["b"], 5.4, 218.8, 221.1)
    say("SYNC", q["b"], 7.4, 242.2, 244.6)
    m = sum(q["pb"]) / 2
    say("−", m - 9.7, 2.0, 265.2, 266.0, icon_like=True)
    say("PITCH BEND", m, 15.6, 264.5, 266.9)
    say("+", m + 9.7, 2.0, 264.7, 266.7, icon_like=True)
    a, b = q["tr"]
    say("CUE", a, 8.0, 272.0, 275.5, "#f3f3f3", on=f"{s}.cue", level=1.95)
    P.print(
        "printed_icon",
        [round(b - 4.0, 2), 271.6, round(b + 4.2, 2), 275.9],
        "FLAT",
        icon="triangle and two bars",
        on=f"{s}.play",
        level=1.95,
        color="#f3f3f3",
        outlines=[
            [[round(b - 4.0, 2), 271.6], [round(b - 0.4, 2), 273.75], [round(b - 4.0, 2), 275.9]],
            [[round(b + 0.8, 2), 271.7], [round(b + 1.9, 2), 271.7], [round(b + 1.9, 2), 275.8], [round(b + 0.8, 2), 275.8]],
            [[round(b + 3.0, 2), 271.7], [round(b + 4.1, 2), 271.7], [round(b + 4.1, 2), 275.8], [round(b + 3.0, 2), 275.8]],
        ],
    )
    ax = 197.15 if L else 375.1
    box("VID FADE", ax, 15.0, 251.0, 254.3)
    say("X-FADER ASSIGN", ax, 21.0, 282.9, 285.1)
    for i, c in enumerate((1, 2, 3, 4)):
        say(
            str(c),
            ((189.9, 204.4) if L else (367.8, 382.4))[i % 2],
            1.7,
            (259.6, 275.1)[i // 2],
            (262.2, 277.7)[i // 2],
            "#f3f3f3",
            on=f"{s}.assign_{c}",
            level=1.95,
        )
    P.brand(
        [round(q["j"] - 25.1, 2), 150.0, round(q["j"] + 25.1, 2), 200.2], "FLAT", "round maker sign on the jog badge", level=14.9
    )
for c, kx, lx, qx, fx, col in zip(
    CH, CX, (229.1, 267.0, 304.4, 342.4), (229.4, 267.3, 304.7, 342.6), (229.3, 267.2, 304.7, 342.5), COL
):
    P.print(
        "printed_icon",
        [lx - 3.8, 37.4, lx + 3.8, 44.0],
        "TOPV",
        icon="triangle that points to the key",
        color=col,
        outlines=[[[lx - 3.8, 37.4], [lx + 3.8, 37.4], [lx, 44.0]]],
    )
    say(str(c), lx, 2.0, 46.9, 50.1)
    say("LOAD", lx, 7.0, 55.7, 57.8, "#e6e6e6", on=f"mixer.load_{c}", level=2.02)
    say("CUE", qx, 5.6, 177.2, 179.3, "#e6e6e6", on=f"mixer.pfl_{c}", level=2.02)
    for y, t, w in ((74.0, "GAIN", 6.2), (101.0, "TREBLE", 9.2), (128.3, "MID", 4.8), (155.2, "BASS", 6.6)):
        ring(kx, y, 16.9, 14.3)
        minmax(kx, y, tick=t != "GAIN")
        say(t, kx, w, round(y + 11.5, 2), round(y + 13.8, 2))
    P.print(
        "printed_lines",
        [round(fx - 12.5, 2), 196.8, round(fx + 12.5, 2), 241.9],
        "TOPV",
        points=[
            [round(fx + a, 2), round(197.1 + 4.944 * i, 2), round(fx + b, 2), round(197.1 + 4.944 * i, 2)]
            for i in range(10)
            for a, b in ((-12.4 if i in (0, 9) else -10.4, -2.9), (2.9, 12.4 if i in (0, 9) else 10.4))
        ],
        line_mm=0.35,
        color=WHITE,
    )
    say(str(c), fx + 6.0, 1.9, 189.6, 192.6)
for x in (216.5, 241.0, 329.8, 354.6):
    ring(x, 25.5, 16.9, 14.3)
ring(285.6, 25.7, 23.5, 21.0)
say("MIX", 216.5, 5.2, 13.0, 15.2)
say("CUE", 228.7, 5.6, 13.0, 15.2)
say("VOLUME", 241.0, 9.6, 13.0, 15.2)
say("BOOTH", 329.8, 8.6, 13.0, 15.2)
say("MASTER", 354.6, 10.0, 13.0, 15.2)
for a, b in ((220.0, 225.0), (232.4, 235.4)):
    line([[a, 14.1], [b, 14.1]])
minmax(216.5, 25.5, "CUE", "MASTER", False)
for x in (241.0, 329.8, 354.6):
    minmax(x, 25.5, tick=False)
box("VIDEO TRANSITION", 285.6, 26.6, 9.7, 13.0, 23.0)
say("BROWSE", 285.6, 10.4, 40.2, 42.7)
say("POWER", 285.7, 8.2, 90.4, 92.6)
say("USB", 285.7, 4.8, 102.3, 104.5)
P.brand([183.5, 23.6, 202.5, 27.8], "TOPV", "software partner logo")
P.brand([487.0, 268.5, 500.0, 278.0], "TOPV", "model name")
for q, x0, x1 in ((1, 223.4, 235.3), (-1, 336.4, 348.3)):
    m = (x0 + x1) / 2
    say("INPUT", m, 7.4, 251.9, 254.1)
    say("PC", x0, 3.3, 255.4, 257.5)
    say("LINE", x1, 5.6, 255.4, 257.5)
    e = 267.2 if q == 1 else 304.4
    line([[m, 260.0], [m, 285.5], [e, 285.5], [e, 288.0]])
hs = [12.4, 10.6, 9.0, 7.4, 5.8, 4.4, 5.8, 7.4, 9.0, 10.6, 12.4]
P.print(
    "printed_lines",
    [263.1, 258.1, 308.2, 283.1],
    "TOPV",
    points=[
        [round(263.3 + 4.47 * i, 2), round(270.6 + a, 2), round(263.3 + 4.47 * i, 2), round(270.6 + b, 2)]
        for i, h in enumerate(hs)
        for a, b in ((-h, -2.9), (2.9, h))
    ],
    line_mm=0.35,
    color=WHITE,
)


# ---- printing on the front and rear --------------------------------------------------------------------------------------
def wall(face, src, t, x, w, z, h):
    P.print(
        "printed_text",
        [round(x - w / 2, 2), round(z - h / 2, 2), round(x + w / 2, 2), round(z + h / 2, 2)],
        src,
        face=face,
        text=t,
        size_mm=h,
        color=B,
    )


F = lambda *a: wall("front", "FRONT", *a)
Rr = lambda *a: wall("rear", "REAR", *a)


def wl(face, src, pts, w=0.4):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            min(p[0] for p in pts) - w / 2,
            min(p[1] for p in pts) - w / 2,
            max(p[0] for p in pts) + w / 2,
            max(p[1] for p in pts) + w / 2,
        ],
        src,
        face=face,
        points=pts,
        line_mm=w,
        color=B,
    )


for x, a, b in ((78.9, "MIC 1", "GAIN"), (153.6, "MIC 2", "GAIN"), (178.4, None, "TREBLE"), (203.1, None, "BASS")):
    if a:
        F(a, x, 7.0, 35.8, 2.2)
    F(b, x, {"GAIN": 6.3, "TREBLE": 9.8, "BASS": 7.0}[b], 33.0, 2.2)
    wl("front", "FRONT", [[x, 26.6], [x, 29.0]])
    F("MIN", x - 5.0, 3.6, 14.2, 1.3)
    F("MAX", x + 7.4, 4.0, 14.2, 1.3)
    wl("front", "FRONT", [[x - 4.0, 16.4], [x - 5.0, 14.8]]) if False else None
wl("front", "FRONT", [[84.7, 20.8], [95.8, 20.8]])
wl("front", "FRONT", [[137.0, 20.8], [147.8, 20.8]])
for x, t, tw, a, aw, b, bw in (
    (228.6, "MIC", 5.0, "ON", 3.9, "OFF", 4.7),
    (266.3, "SOURCE", 10.4, "PC", 3.4, "INPUT", 8.0),
    (304.0, "SOURCE", 10.4, "PC", 3.4, "INPUT", 8.0),
    (341.8, "CF CONTOUR", 16.8, "NORMAL", 11.4, "SCRATCH", 12.4),
):
    F(t, x, tw, 26.3, 2.2)
    F(a, x - 6.8 - aw / 2, aw, 20.2, 2.2)
    F(b, x + 6.8 + bw / 2, bw, 22.0 if b == "INPUT" else 20.2, 2.2)
    if b == "INPUT":
        F("A" if x < 300 else "B", x + 10.8, 1.6, 18.8, 2.2)
F("HEADPHONES", 391.2, 18.2, 35.5, 2.2)
wl("front", "FRONT", [[364.8, 33.0], [364.8, 35.0], [365.4, 35.5], [381.6, 35.5]])
wl("front", "FRONT", [[400.8, 35.5], [417.0, 35.5], [417.6, 35.0], [417.6, 33.0]])
P.print("printed_icon", [407.6, 18.5, 414.2, 24.2], "FRONT", face="front", icon="headphones", color=B, line_mm=0.6)
P.brand([445.7, 12.8, 531.5, 28.2], "FRONT", "large maker logo", face="front")
for t, x, w, z in (
    ("POWER", 533.7, 9.4, 29.0),
    ("12V DC, 2A", 514.7, 14.2, 29.0),
    ("USB", 481.3, 4.6, 29.0),
    ("USB IN REC", 462.1, 12.4, 26.4),
    ("TIMECODE", 462.1, 11.2, 12.5),
    ("BALANCED OUTPUT", 424.7, 24.4, 41.5),
    ("RIGHT", 440.3, 6.6, 12.5),
    ("LEFT", 409.0, 5.2, 12.5),
    ("GND", 382.3, 4.8, 37.5),
    ("LEFT", 372.8, 5.0, 33.5),
    ("RIGHT", 373.0, 6.6, 19.5),
    ("MASTER", 362.6, 9.2, 41.5),
    ("BOOTH", 337.7, 7.4, 41.5),
    ("INPUT B", 293.0, 9.2, 41.5),
    ("INPUT A", 268.1, 9.4, 41.5),
    ("LINE", 315.8, 5.2, 26.5),
    ("PHONO", 315.8, 7.8, 12.5),
    ("LINE", 246.2, 5.2, 26.5),
    ("PHONO", 246.2, 7.8, 12.5),
):
    Rr(t, x, w, z, 2.2)
wl("rear", "REAR", [[454.6, 38.8], [454.6, 41.0], [454.0, 41.5], [438.4, 41.5]])
wl("rear", "REAR", [[411.0, 41.5], [397.1, 41.5], [396.5, 41.0], [396.5, 38.8]])
wl("rear", "REAR", [[382.3, 35.6], [382.3, 32.6]])
wl("rear", "REAR", [[380.3, 32.6], [384.3, 32.6]])
wl("rear", "REAR", [[381.2, 31.8], [383.4, 31.8]])
P.print(
    "printed_icon",
    [508.5, 24.6, 521.0, 27.0],
    "REAR",
    face="rear",
    icon="polarity sign: minus, ring, dot, plus",
    color=B,
    line_mm=0.35,
)
P.brand([133.8, 14.0, 234.5, 29.5], "REAR", "large maker logo and model name", face="rear")
P.brand([92.0, 33.5, 206.0, 46.0], "TANGLE", "large maker logo in the grip", face="right")
# ---- the rest ------------------------------------------------------------------------------------------------------------
P.gaps = [
    "Looked for pictures on numark.com, serato.com, virtualdj.com, digitaldjtips, djworx, audiofanzine, marktplaats, guitarcenter, djmag, adorama, juno and zzounds; the last five show none or refuse. No straight top photo of a clean unit beyond the maker pictures.",
    "The elevation drawings are up to 3 percent too tall against the straight front and rear pictures (case 53.3 instead of 54.7 mm without pads) and 7 percent at the knobs; the case follows the drawing, the knobs follow the pictures.",
    "No bottom picture: none of the underside was found on any site; pads front to rear, screws, vents and rating label are unknown and are not drawn, only four pads with an estimated distance to the front and rear edge.",
    "No picture of the left end was found; it is taken as the mirror image of the right end, which shows on the three-quarter views (TANGLE, ANGLE). No straight side view of either end exists.",
    "No service manual, inside picture or spare part listing of this unit was found; shops that sell parts of its sister units list nothing for it.",
    "The straight front picture shows its controls 5 mm further left than the elevation drawing; the solved high front view puts them within 1.7 mm of the drawing, so the drawing was used.",
    "The drawing prints INPUT 3 and 4 and MIC OFF / ON; the pictures print INPUT A and B and ON / OFF. The pictures were followed.",
    "How far the front knobs, the GND post and the cable clamp stand out is read off slanting pictures only.",
]
P.brief = dict(
    summary="Two-deck, four-channel controller: silver case with sloping ends and a gloss black top, big silver jog wheels with black plates.",
    start_from="Any of the Numark Mixtrack builds for scale of keys and knobs; the case is new.",
    new_shapes=[
        "Case with 22 mm sloping ends and a set-back grip in each end wall.",
        "Jog wheel with 32 round grooves that run out through the upper edge, in a raised silver ring.",
        "Keys with a coloured translucent rim, black top and a raised silver frame.",
        "Matt knobs with eight slots and a raised black rib as pointer, white ring printed round the foot.",
        "Saddle-shaped pitch caps.",
    ],
)
P.play = [
    "DECK switches each side between two decks (1/3 and 2/4).",
    "CUE, PLAY, SYNC, TAP: transport and tempo. SHIFT: the functions in the white boxes.",
    "FX knobs and keys: effects and samples. LOOP IN, LOOP OUT, RELOOP, SMART: loops.",
    "GAIN, TREBLE, MID, BASS, channel fader for each of four channels; crossfader with X-FADER ASSIGN keys.",
    "BROWSE turns through the library; LOAD puts the track on that deck.",
    "SCRATCH switches the jog between scratching and nudging.",
]
R = P.raw
for k, f in (
    ("TANGLE", "tangle"),
    ("ANGLE", "angle"),
    ("FANGLE", "fangle"),
    ("FRONT", "front"),
    ("REAR", "rear"),
    ("USED", "used"),
):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
