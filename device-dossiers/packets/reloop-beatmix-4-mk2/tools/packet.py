"""Reloop Beatmix 4 MK2 packet.  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)

How the numbers were made: the maker's six studio photos (2,362 to 2,953 px) were matched mark by mark, each got its own camera with the
lens bend taken out (test error 0.14 to 0.21 mm), and the straight-on one was laid flat on the printed scale dots. One scale factor for
all of it comes from the published 558 x 317 mm. Places are read on that flat picture (6 px per mm), heights from two or three cameras.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-beatmix-4-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
S = P.source
S(
    "SPEC",
    url="https://www.reloop.com/reloop-beatmix-4-mk2",
    title="Maker product page: specifications, 558 x 317 x 41 mm, 2.7 kg",
    kind="page",
)
S(
    "QSG",
    "Reloop-QSG_Beatmix_4_V1.2_web.pdf",
    title="Maker quick start guide V1.2 (file of 8 April 2015), with photos of this model",
    tag="photo",
    tol=0.5,
)
S("TP", "photo/reloop_234969_Reloop_TP.jpg", title="Maker studio photo, straight from above, 2835 px", tag="photo", tol=0.3)
S(
    "PP",
    "photo/reloop_234969_Reloop_PP.jpg",
    title="Maker studio photo, three-quarter view from the front right, 2362 px",
    tag="photo",
    tol=0.4,
)
S("FR", "photo/reloop_234969_Reloop_FR.jpg", title="Maker studio photo, front, 2953 px", tag="photo", tol=0.3)
S("BA", "photo/reloop_234969_Reloop_BA.jpg", title="Maker studio photo, rear, 2953 px", tag="photo", tol=0.3)
S("AB1", "photo/reloop_234969_Reloop_AB1.jpg", title="Maker studio photo, close from above, 2953 px", tag="photo", tol=0.4)
S("AB2", "photo/reloop_234969_Reloop_AB2.jpg", title="Maker studio photo, front from higher up, 2953 px", tag="photo", tol=0.3)
S("JOGD", "photo/reloop_detail_jogwheel.jpg", title="Maker close-up, jog wheel lit")
S("PADD", "photo/reloop_detail_pad_section.jpg", title="Maker close-up, pads")
S("FXD", "photo/reloop_detail_fx.jpg", title="Maker close-up, effect knobs")
S("IFD", "photo/reloop_detail_interface.jpg", title="Maker close-up, connections")
S("LMQ1", "lg_101_4302da55bf93180e6aa06c17540771a0_reloop1.webp", title="Used unit at Long & McQuade, from above, 1100 px")
S("LMQ2", "lg_101_4302da55bf93180e6aa06c17540771a0_reloop2.webp", title="Used unit at Long & McQuade, rear and box, 936 px")
S(
    "B2F",
    "bonedo_05_Reloop_Beatmix_2_MK2_Frontal_Anschluesse.jpg",
    title="Test photo of the sister unit Beatmix 2 MK2, front at desk level, 1260 px",
    tag="photo",
    tol=1,
)
S(
    "B2K",
    "bonedo_07_Reloop_Beatmix_2_MK2_Closeup_FX_potis_Jogwheel.jpg",
    title="Test photo of the sister unit Beatmix 2 MK2, knobs and jog edge",
)
S(
    "B2C",
    "bonedo_08_Reloop_Beatmix_2_MK2_Closeup_Cross.jpg",
    title="Test photo of the sister unit Beatmix 2 MK2, faders and keys, partly unlit",
)
S(
    "B2P",
    "bonedo_09_Reloop_Beatmix_2_MK2_Closeup_Play_Cue.jpg",
    title="Test photo of the sister unit Beatmix 2 MK2, pads, keys and pitch fader",
)

ph = lambda v, src, how, tol=0.3: photo(v, src, how, tol)
top = lambda v, how="read on the flattened straight-on photo", tol=0.3: photo(v, "TP", how, tol)
DARK, PANEL, GREY, WHITE, LINE = "#141416", "#1d1e20", "#8d9095", "#f2f2f2", "#8a8c8f"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(558.0, "SPEC"), pub(317.0, "SPEC")
JOGTOP = ph(6.7, "FR", "top of the jog plate above the top face, edge circle fitted in FR, AB2 and PP", 0.6)
H = ph(
    34.3,
    "FR+AB2",
    "top face above the desk: the published 41 mm less the jog wheel (6.7); the shadow of the LEVEL knob, met in two cameras, puts the desk at 33.5",
    1.0,
)
FOOT = ph(3.6, "FR+AB2", "gap between the desk and the flat bottom of the middle pod (30.7 mm deep below the top face)", 1.0)
P.identity = dict(
    brand="Reloop",
    model="Beatmix 4 MK2",
    maker="Global Distribution GmbH (Reloop)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=ph(
        2015, "QSG", "file date of the quick start guide that shows this model: 8 April 2015; the maker page gives no year", 1
    ),
    status="discontinued (est)",
    order_number="234969",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(
        26,
        "round corner that meets the outline on the diagonal; the true curve is longer and flatter, see the outline of the case",
        3,
    ),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(41.0, "SPEC", "desk to the top of the jog wheels; the knobs and fader caps stand higher"),
        weight_kg=pub(2.70, "SPEC"),
    ),
    measured=dict(
        overall_height_mm=H + ph(19.0, "FR+AB2", "crossfader cap, the highest piece", 0.5),
        body_bottom_above_desk_mm=FOOT,
        depth_over_front_knob_and_rca_mm=ph(327, "FR+BA", "LEVEL knob 6 mm in front, RCA sockets 5 mm behind", 2),
    ),
    feet=dict(count=4, dia_mm=12, centres_mm=None, note="not seen in any picture: count, size and places are estimates"),
    engine=dict(
        body_color="#161719",
        face_color="#17181a",
        top_color="#1d1e20",
        legend_color="#f2f2f2",
        legend_dim_color="#8d9095",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 191.0], finish="matt black"),
        dict(id="mixer", x=[191.0, 366.6], finish="matt black"),
        dict(id="deck_right", x=[366.6, 558], finish="matt black"),
    ],
)
P.materials = [
    dict(part="top cover", material="plastic panel (est)", finish="matt black, very fine grain", color=PANEL, src="TP"),
    dict(part="case", material="ABS (est)", finish="matt black, fine texture", color="#17181a", src="FR"),
    dict(part="jog plate", material="aluminium", finish="spun: circular hairlines, light fans", color="#c9cacb", src="TP"),
    dict(
        part="keys",
        material="translucent plastic",
        finish="light grey frame when off, printed black top",
        color="#a9abae",
        src="B2C",
    ),
]
P.specs = dict(
    power="USB bus powered",
    weight_kg=2.7,
    jog="aluminium plates, touch sensitive, LED ring",
    pads="16, two colours (blue and red)",
    software="Serato DJ Intro / Lite",
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA pair, unbalanced", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="MIC in, 6.3 mm jack", count=1),
    dict(panel="front", what="PHONES, 3.5 mm jack", count=1),
    dict(panel="front", what="PHONES, 6.3 mm jack", count=1),
]
P.check("depth when the photos are scaled by the published width alone", 315.6, 317, "SPEC", 1.0)
P.check("overall height: desk met by two cameras (33.5) plus the jog wheel (6.6)", 40.1, 41, "SPEC", 3.0)
P.check(
    "depth of the middle pod below the top face: this unit (FR, AB2) against the sister unit photographed at desk level",
    30.7,
    30.9,
    "B2F",
    2.0,
)

# ---- outline of the case, seen from above: one corner read on TP (rear left), the other three are its mirror images -----------
Q = [
    (138.5, 0.55),
    (120, 0.5),
    (100, 0.4),
    (80, 0.25),
    (60, 0.1),
    (50, 0),
    (40.8, 0.05),
    (30.8, 0.45),
    (24.8, 1.0),
    (18.8, 2.1),
    (14.8, 3.3),
    (10.7, 5.2),
    (8.3, 7.1),
    (6.4, 9.2),
    (3.9, 13.2),
    (2.4, 17.2),
    (1.5, 21.2),
    (0.8, 25.2),
    (0.4, 29.2),
    (0.15, 34),
    (0, 45),
    (0, 55),
    (0.1, 68.5),
]
w2, d2 = 279.0, 158.5
quarter = [(x - w2, y - d2) for x, y in Q]


def plan_outline(side_in, rear_in, pod, front_in, lip=0.0):
    """side_in, rear_in, front_in: how far the middle of each side stands back; pod: rear pod inset or None"""
    q = [(x, y) for x, y in quarter]
    rear = [(-80.7, rear_in - d2), (-77.5, pod - d2), (77.5, pod - d2), (80.7, rear_in - d2)] if pod is not None else []
    out = rear + [(135.3, rear_in - d2)] + [(-x, y) for x, y in q] + [(w2 - side_in, 70.5 - d2), (w2 - side_in, d2 - 70.5)]
    out += [(-x, -y) for x, y in reversed(q)] + [(135.3, d2 - front_in), (-135.3, d2 - front_in)] + [(x, -y) for x, y in q]
    out += [(side_in - w2, d2 - 70.5), (side_in - w2, 70.5 - d2)] + list(reversed(q)) + [(-135.3, rear_in - d2)]
    return [[round(a, 2), round(b, 2)] for a, b in out]


OUT = plan_outline(2.2, 2.6, 1.3, 2.0)


def shrink(ring, by):
    n, r = len(ring), []
    for i in range(n):
        (ax, ay), (bx, by_), (cx, cy) = ring[i - 1], ring[i], ring[(i + 1) % n]
        t = math.hypot(cx - ax, cy - ay) or 1
        nx, ny = -(cy - ay) / t, (cx - ax) / t
        r.append([round(bx + nx * by, 2), round(by_ + ny * by, 2)])
    return r


plain_ring = plan_outline(1.2, 1.2, None, 1.2)
INNER = shrink(plain_ring, 3.4)
if max(p[0] for p in INNER) > max(p[0] for p in plain_ring):
    INNER = shrink(plain_ring, -3.4)

# height of the shell at a given distance in from the edge (ends: sister unit at desk level; front and rear: 0.6 of that, set by two cameras)
UNDER = [
    (0, 32.8),
    (3.9, 28.1),
    (6.3, 23.8),
    (8.7, 19.9),
    (11.0, 16.8),
    (13.4, 14.1),
    (15.8, 11.4),
    (18.2, 9.4),
    (20.5, 7.8),
    (22.9, 6.7),
    (27.5, 4.8),
    (32, 4.3),
    (46, 3.6),
]


def section(half, k, back=0.0):
    a = [[-half + back + i * k, z] for i, z in UNDER]
    return [[round(x, 2), z] for x, z in a] + [[round(-x, 2), z] for x, z in reversed(a)]


ENDS = section(w2, 1.0)
CREASE = [
    (139.4, 33.0),
    (133.0, 26.7),
    (124.5, 20.0),
    (114.4, 15.8),
    (101, 12.8),
    (85, 11.6),
    (60, 11.2),
]  # the bow on the front and rear wall
crease = [[x, z] for x, z in CREASE] + [[60, 0], [290, 0], [290, 33]]
crease_l = [[-x, z] for x, z in reversed(crease)]
PODF = [(89.9, 32.8), (82.3, 24.4), (77.5, 19.0), (72.5, 13.7), (66.5, 9.4), (60, 5.8), (55, 4.2), (51, 3.6)]
PODR = [(80.5, 32.8), (71.6, 22.6), (61, 13.6), (51.5, 7.0), (43, 4.4), (38, 3.6)]
sym = lambda q: [[-x, z] for x, z in q] + [[x, z] for x, z in reversed(q)]
box_ = dict(xy=OUT, h=60, at=[0, 0, -10])
DIAG = [
    dict(pts=section(298.5, 1.13), d=1200, turn=t) for t in (45, -45)
]  # the corners run in below as well: both insets added along the diagonal
shell = [dict(side=section(d2, 0.6, 2.0), w=560, within=[dict(pts=ENDS, d=340), box_] + DIAG)]
shell += [
    dict(side=section(d2, 0.6), w=560, within=[dict(pts=ENDS, d=340), box_, dict(pts=c, d=340)] + DIAG)
    for c in (crease, crease_l)
]
shell += [dict(pts=sym(PODF), d=156.6, at=[0, 78.2, 0]), dict(pts=sym(PODR), d=157.2, at=[0, -78.6, 0])]
shell += [dict(box=[8.6, 9, 7.2], r=2.0, at=[x, 151.5, 10.8], cut=True) for x in (-158.6, 158.6)]


# the rim falls from the joint line (33.7) to the measured outer edge (32.8 = top face less rim_drop): five thin layers stand for one smooth slope
def rim_ring(by):
    a = shrink(OUT, by)
    return a if max(p[0] for p in a) < w2 else shrink(OUT, -by)


shell += [
    dict(xy=rim_ring(by), holes=[INNER], h=0.18, at=[0, 0, round(32.8 + 0.18 * i, 2)])
    for i, by in enumerate((0.3, 0.65, 1.0, 1.3, 1.6))
]
P.part(
    "case",
    "Case: shell with middle pod and rim",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    dims=dict(
        corner_step_mm=top(2.2, "the four corners stand proud of the middle of each side", 0.3),
        corner_step_y=top(70, "from the front and rear edge", 0.8),
        corner_step_x=ph(139.5, "TP", "from the end to the middle of the slanted step", 0.5),
        rim_w=ph(3.4, "FR+TP", "from the outer edge to the dark joint line of the top panel", 0.6),
        rim_drop=ph(1.5, "FR", "outer edge of the rim below the top face", 0.4),
        pod_front_w_top=ph(179.8, "FR", "front wall laid flat", 0.5),
        pod_front_w_bottom=ph(110, "FR", "flat part of the lower edge", 2),
        pod_rear_w_top=ph(161, "BA", "rear wall laid flat", 0.8),
        pod_rear_w_bottom=ph(86, "BA", "flat part of the lower edge", 3),
        pod_depth_below_top=ph(30.7, "FR+AB2", "front lower edge met in both cameras", 0.6),
        screw_well_w=ph(8.6, "FR", "opening in the front wall", 0.4),
        screw_well_h=ph(6.5, "FR", "opening in the front wall", 0.6),
        screw_well_x=ph(158.6, "FR", "left and right of the middle; a second pair at 80 is half hidden by the pod", 0.6),
    ),
    profile=dict(
        what="shell undercut on all four sides, corners proud by 2.2 mm, a bow on the front and rear wall, a deeper middle pod with straight walls, a thin rim round the top panel; heights from the desk; the lower corners are only good to 3 mm",
        c="photo",
        src="FR+AB2+BA+TP+B2F",
        tol=1.0,
        solids=shell,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#17181a",
    finish="fine matt texture",
    detail=[
        "Seen from above the four corners stand 2.2 mm proud; short slanted steps lead back to the middle of each side.",
        "The step of the corners runs down the front and the rear wall as a bow and meets the middle pod near the bottom.",
        "The shell runs in below: 25 mm at the ends, about 15 mm at the front and rear.",
        "The middle pod is a trapezoid with curved flanks; its walls are upright and carry all sockets.",
        "Rounded screw wells open into the lower front wall at 158.6 mm left and right of the middle, a second pair at 80 mm is half covered by the pod; the rear has flat ones at 144 mm on the lower edge.",
    ],
    refs=[
        ("TP", "outline"),
        ("FR", "front wall, pod, bow and wells"),
        ("AB2", "rim and undercut"),
        ("BA", "rear wall and pod"),
        ("B2F", "profile of the ends on the sister unit"),
        ("PP", "corner and rim"),
    ],
    build=[
        "Loft the shell between the outline (top) and the flat bottom, using the two edge profiles.",
        "Raise the corners along the bow.",
        "Add the pod front and rear.",
        "Cut the screw wells.",
        "Add the rim round the top panel: one smooth, slightly rounded slope from 33.7 mm at the joint line down to 32.8 mm at the outer edge; the five thin layers in the solids only stand for it.",
    ],
    unknown=[
        "underside",
        "wall thickness",
        "whether the pod runs through from front to rear",
        "screw wells at the far ends (seen on the sister unit only)",
    ],
)
P.part(
    "top_cover",
    "Top panel",
    "plate",
    dict(
        w=ph(548.8, "TP+FR", "case less the rim on both sides", 1),
        d=ph(307.8, "TP+FR", "case less the rim on both sides", 1),
        h=est(1.5, "a thin panel let into the rim", 0.7),
    ),
    profile=dict(xy=INNER, what="outline inside the rim", c="photo", src="TP+FR", tol=0.8),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=PANEL,
    finish="matt, very fine grain, grey and white silk screen",
    detail=["A fine dark joint line runs round it.", "Its surface is flat to 0.1 mm over the whole unit (675 marks)."],
    refs=[("TP", "print and openings"), ("FR", "joint line and rim"), ("B2C", "grain and print close up")],
    build=["Extrude the outline.", "Cut one opening for each control.", "Print."],
    unknown=["material"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=est(12, "usual size; no picture shows it", 4), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[("FR", "the pod floats just above the desk"), ("AB2", "shadow gap")],
    build=["Short cylinder."],
    unknown=["size, shape, number and places"],
)

# ---- control pieces ------------------------------------------------------------------------------------------------------
KNOB = [[0, 0], [7.05, 0], [7.05, 1.2], [6.35, 14.3], [6.1, 14.75], [5.2, 15.05], [3, 15.25], [0, 15.3]]
flute = lambda r: [
    dict(cyl=[1.3, 12.6], at=[round(r * math.sin(a), 3), round(-r * math.cos(a), 3), 2.0], cut=True)
    for a in [math.radians(20 * i + 10) for i in range(18)]
]
knob_dots = [
    dict(
        cyl=[0.5, 0.1],
        at=[round(7.0 * math.sin(a), 3), round(-7.0 * math.cos(a), 3), 0.8],
        axis=[math.sin(a), -math.cos(a), 0],
        colour="#9a9ca0",
    )
    for a in [math.radians(30 * i + 15) for i in range(12)]
]
pointer = [
    dict(box=[1.1, 6.2, 0.25], at=[0, -3.3, 15.15], colour="#f4f4f4", glow=0.1),
    dict(box=[1.1, 0.7, 13.6], at=[0, -6.55, 1.2], colour="#f4f4f4", glow=0.1),
]


def knob(id, name, extra, detail, refs):
    P.part(
        id,
        name,
        "encoder" if id == "knob_beats" else "knob",
        dict(
            dia=ph(14.1, "FR+BA", "foot of the cap in the plane of its axis, 6 knobs", 0.2),
            top_dia=ph(12.6, "FR+BA", "upper edge, 6 knobs", 0.2),
            h=ph(15.2, "FR+BA", "upper edge 14.6 to 15.2 above the panel plus a low dome", 0.4),
        ),
        dims=dict(
            opening_dia=top(16.6, "black gap round the knob", 0.3),
            flutes=ph(18, "B2K", "counted on the close-up, half of them hidden", 2),
            dome=ph(0.4, "FR", "rise of the top", 0.2),
            pointer_width=ph(1.1, "BA", "white line", 0.15),
        ),
        look=dict(
            type=("encoder" if id == "knob_beats" else "knob"),
            style="knob_pointer fluted" if extra else "encoder fluted",
            cap_color="#1b1c1e",
            body_color="#121214",
            ribs=18,
            line=bool(extra),
        ),
        profile=dict(
            what="slim cone with a low dome; heights from the top panel",
            c="photo",
            src="FR+BA",
            tol=0.3,
            solids=[dict(rz=KNOB)] + flute(7.35) + knob_dots + extra,
        ),
        material="plastic",
        colour="#131315",
        finish="satin black, top face a little lighter",
        detail=detail,
        motion=dict(
            kind="rotate and push" if id == "knob_beats" else "rotate",
            axis="z",
            range_deg=None if id == "knob_beats" else top(300, "end dots at 210 and 150 degrees", 4),
        ),
        mount="push fit (est)",
        refs=refs,
        build=[
            "Turn the profile.",
            "Cut the shallow flutes; they end below the top edge as small notches.",
            "Set twelve grey dots round the foot.",
        ]
        + (["White line over the top edge and down the side."] if extra else []),
        unknown=["shaft"],
    )


knob(
    "knob",
    "Rotary knob with a white line",
    pointer,
    [
        "White line from the middle of the top over the edge and down to the foot.",
        "Twelve tiny light dots round the foot, 30 degrees apart.",
        "It stands in a round opening 16.6 mm wide with a black gap.",
    ],
    [("FR", "outline from the front"), ("BA", "outline and white line"), ("B2K", "flutes close up"), ("TP", "from above")],
)
knob(
    "knob_beats",
    "BEATS encoder knob without a line",
    [],
    ["The same cap without the white line, turns without end and can be pushed (TAP)."],
    [("TP", "from above"), ("BA", "from the rear"), ("B2K", "close up")],
)
P.part(
    "browse_knob",
    "Browse encoder knob",
    "encoder",
    dict(
        dia=ph(23.7, "TP+FR", "knob from above and width at the front", 0.3),
        h=ph(12.7, "FR+AB2", "upper edge above the panel", 0.5),
    ),
    dims=dict(opening_dia=top(25.6, "black gap", 0.3), chamfer=ph(0.4, "PP", "bright edge", 0.2)),
    look=dict(type="encoder", style="encoder smooth", cap_color="#3a3b3d", body_color="#0e0e0f"),
    profile=dict(
        what="plain cylinder, spun top with a thin bright edge",
        c="photo",
        src="FR+AB2",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [11.85, 0], [11.85, 12.3], [11.45, 12.6], [0, 12.6]]),
            dict(cyl=[22.7, 0.1], at=[0, 0, 12.6], colour="#4a4b4d", metal=True),
        ],
    ),
    material="plastic with a metal top (est)",
    colour="#101011",
    finish="glossy black side, spun dark metal top",
    detail=["The top shows a fan of light like turned metal.", "The side is smooth.", "Turn to scroll, push to load or open."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("AB2", "side"), ("TP", "from above"), ("PP", "edge"), ("B2C", "close up")],
    build=["Cylinder with a small bright chamfer.", "Spun disc on top."],
    unknown=["detents"],
)

RED, BLUE, ORANGE, GREEN, PALE = "#ff3d55", "#3f7dff", "#ff9a1e", "#4fe03c", "#e9e9f2"


def key(id, name, w, d, ww, wd, light, light_name, h, src, refs, r=2.6, detail=()):
    F = "#e8e8ea" if light == PALE else light
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(w, "TP", "foot of the key, light frame", 0.3),
            d=ph(d, "TP", "foot of the key, light frame", 0.3),
            h=ph(h, src, "printed top above the panel, corners met in two or three cameras", 0.4),
            corner_r=top(r, "corner of the frame", 0.5),
        ),
        dims=dict(
            opening_w=ph(w + 0.8, "TP+FR", "dark gap at the foot", 0.3),
            opening_d=ph(d + 0.8, "TP+FR", "dark gap at the foot", 0.3),
            top_w=top(ww, "printed black top", 0.3),
            top_d=top(wd, "printed black top", 0.3),
        ),
        look=dict(type="button", style="framed", light=light),
        light=dict(colour=light, where="frame and lettering; the printed top stays black"),
        profile=dict(
            what="flat pyramid: a light frame leaning in to a black printed top",
            c="photo",
            src=src,
            tol=0.4,
            solids=[
                dict(
                    inset=[[0, 0], [0.15, 0.35 * h], [round((w - ww) / 2 * 0.8, 2), h - 0.1], [round((w - ww) / 2, 2), h]],
                    w=w,
                    d=d,
                    r=r,
                    colour=F,
                    glow=0.9,
                ),
                dict(inset=[[0, 0], [0, 0.06]], w=ww, d=wd, r=0.9, at=[0, 0, h - 0.02], colour="#1b1b1d"),
            ],
        ),
        material="translucent plastic",
        colour="#a9abae",
        finish="satin, black print on top",
        detail=[
            f"On: frame and lettering {light_name}. Off: frame light grey, lettering grey (seen on the sister unit and in the quick start guide)."
        ]
        + list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual rubber key", 0.3)),
        refs=refs,
        build=["Rounded pyramid with a leaning edge.", "Black printed field on top.", "Lettering cut out of the print."],
        unknown=["travel"],
    )


R_ = [("TP", "from above, lit"), ("FR", "edge from the front"), ("B2C", "the same keys unlit on the sister unit")]
key("key_sync", "SYNC key", 24.7, 15.3, 20.9, 11.1, RED, "red", 1.3, "FR+AB2+PP", R_ + [("PP", "corner")])
key("key_cue", "CUP and CUE key (transport)", 24.7, 15.3, 20.9, 11.1, ORANGE, "orange", 1.3, "FR+AB2+PP", R_ + [("PP", "corner")])
key("key_play", "PLAY / PAUSE key", 24.8, 15.3, 20.9, 11.1, GREEN, "green", 1.3, "FR+AB2+PP", R_ + [("PP", "corner")])
key("key_shift", "SHIFT key", 15.7, 11.1, 11.8, 6.7, PALE, "white", 1.2, "FR+AB2", R_, detail=["White frame."])
key("key_red", "Mixer key: load 1 to 4, headphone CUE, DECK 3 and 4", 16.4, 11.4, 12.1, 6.6, RED, "red", 1.0, "FR+AB2", R_)
key("key_small_red", "Small key: pitch - and +, PAD MODE B", 9.8, 10.1, 6.2, 6.4, RED, "red", 1.0, "FR+AB2", R_)
key("key_small_blue", "Small key: PAD MODE A", 9.8, 10.1, 6.2, 6.4, BLUE, "blue", 1.0, "FR+AB2", R_)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(w=top(9.8, "foot"), d=top(9.9, "foot"), h=ph(1.0, "AB2+PP", "above the panel", 0.4), corner_r=top(2.4, "corner", 0.5)),
    dims=dict(
        opening_w=top(10.6, "gap"), opening_d=top(10.7, "gap"), top_w=top(5.9, "printed top"), top_d=top(5.8, "printed top")
    ),
    look=dict(type="button", style="framed grey", cap_color="#1b1b1d"),
    profile=dict(
        what="flat pyramid, grey frame, black printed top",
        c="photo",
        src="AB2+PP",
        tol=0.4,
        solids=[
            dict(inset=[[0, 0], [0.15, 0.35], [1.6, 0.9], [1.95, 1.0]], w=9.8, d=9.9, r=2.4, colour="#a4a5a7"),
            dict(inset=[[0, 0], [0, 0.06]], w=5.9, d=5.8, r=0.9, at=[0, 0, 0.98], colour="#1b1b1d"),
        ],
    ),
    material="plastic",
    colour="#a4a5a7",
    finish="satin",
    detail=["Not lit in any picture; a grey return arrow on the black top."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual rubber key", 0.3)),
    refs=[("TP", "from above"), ("PP", "at an angle"), ("AB2", "front")],
    build=["As the other small keys."],
    unknown=["whether it lights"],
)
PADC = "#a8e4ff"
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=top(30.0, "mean of 16, 0.07 mm apart"),
        d=top(30.2, "mean of 16"),
        h=ph(2.0, "TP+FR+PP", "print on the pads, plane matched in three cameras", 0.5),
        corner_r=top(2.0, "corners; the lower right one is cut wider", 0.4),
    ),
    dims=dict(
        opening_w=top(30.6, "thin dark gap"),
        opening_d=top(30.8, "thin dark gap"),
        pitch_x=top(34.86, "8 columns"),
        pitch_y=top(34.9, "2 rows"),
        wide_corner=top(3.0, "slanted corner at the lower right (left deck) or lower left (right deck)", 0.5),
    ),
    look=dict(type="performance_pad", style="pad_rgb flat", light=PADC),
    light=dict(colour=PADC, where="whole pad, blue in mode A, red (#ff6a62) in mode B"),
    profile=dict(
        what="flat soft block with a tiny bevel",
        c="photo",
        src="TP+FR",
        tol=0.4,
        solids=[dict(inset=[[0, 0], [0, 1.6], [0.4, 2.0]], w=30.0, d=30.2, r=2.0, glow=0.8, colour=PADC)],
    ),
    material="translucent silicone",
    colour="#e6e7e6",
    finish="soft matt, dark print",
    detail=[
        "Lit blue or red over the whole face; white and milky when off (sister unit).",
        "Dark lettering top left and bottom right.",
        "One lower corner is cut wider: right on the left deck, left on the right deck; the upper corners are small.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "firm pad", 0.4)),
    refs=[("TP", "from above, blue"), ("FR", "blue and red"), ("PADD", "close up"), ("B2P", "unlit on the sister unit")],
    build=["Rounded slab with a small bevel.", "Print on top."],
    unknown=["travel", "velocity"],
)

RIM = [[64, 0], [76.9, 0], [76.9, 0.9], [76.3, 1.5], [70.6, 5.9], [70.0, 6.25], [69.9, 6.4], [64, 6.4], [64, 0]]
scoops = [
    dict(ball=18.2, at=[round(79.8 * math.sin(a), 2), round(-79.8 * math.cos(a), 2), -0.2], cut=True)
    for a in [math.radians(360 / 28 * i) for i in range(28)]
]
P.part(
    "jog_rim",
    "Jog wheel: black leaning rim with finger scoops",
    "jog",
    dict(
        dia=ph(153.8, "FR+TP", "outer edge of the wheel", 0.8),
        top_dia=ph(139.8, "TP+FR", "outer edge of the grey ring", 0.8),
        h=JOGTOP,
    ),
    dims=dict(
        opening_dia=top(156.4, "round opening in the panel, dark gap round the wheel", 0.6),
        scoop_count=ph(28, "FR+PP", "9 scoops in FR and 4 in PP, 12.9 degrees apart", 0),
        scoop_w=ph(10, "FR", "scoop at the front", 0.8),
        scoop_depth=est(1.5, "shading only", 0.6),
        rim_slope_deg=ph(38, "FR", "cone from radius 76.3 to 70.6", 5),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact scalloped metal",
        top_finish="metal",
        top_color="#c9cacb",
        rim_color="#1b1c1e",
        scallops=28,
    ),
    light=dict(colour="#2f3cff", where="blue to violet glow through the rim along the lit part of the ring"),
    profile=dict(
        what="ring with a leaning outer side and 28 round scoops, heights from the top panel",
        c="photo",
        src="FR+TP+PP",
        tol=0.7,
        solids=[dict(rz=RIM)] + scoops,
    ),
    material="smoked plastic (est)",
    colour="#1b1c1e",
    finish="satin black, shines through blue where the ring is lit",
    detail=[
        "28 dish-shaped scoops sit on the lower half of the slope; the upper half is smooth.",
        "A dark gap about 1.3 mm wide runs round it in the panel.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("FR", "slope and scoops from the front"),
        ("PP", "scoops at an angle"),
        ("TP", "from above"),
        ("JOGD", "lit"),
        ("B2F", "slope from the side on the sister unit"),
    ],
    build=["Turn the ring.", "Cut 28 dishes with a ball.", "Set the grey ring and the plate on top."],
    unknown=["depth of the scoops", "bearing"],
)
P.part(
    "jog_ring",
    "Jog wheel: grey light ring",
    "led",
    dict(dia=top(139.8, "outer edge", 0.8), h=ph(0.45, "FR", "it shows as a thin step below the plate", 0.2)),
    dims=dict(inner_dia=top(135.6, "edge of the plate", 0.8), ring_w=top(2.0, "seen from above", 0.3)),
    look=dict(type="led", style="ring"),
    light=dict(colour="#4f8dff", where="an arc of the ring lights blue and shows the play position"),
    profile=dict(
        what="flat ring",
        c="photo",
        src="TP+FR",
        tol=0.5,
        solids=[dict(rz=[[67.7, 0], [69.9, 0], [69.7, 0.35], [67.7, 0.45], [67.7, 0]], colour="#8d8f91", glow=0.1)],
    ),
    material="translucent plastic",
    colour="#8d8f91",
    finish="milky grey",
    detail=["Grey when off.", "In TP the arc from about 110 to 200 degrees is lit."],
    refs=[("TP", "from above"), ("JOGD", "lit arc"), ("FR", "edge")],
    build=["Thin ring."],
    unknown=["number of LEDs"],
)
P.part(
    "jog_plate",
    "Jog wheel: aluminium plate",
    "jog",
    dict(dia=top(135.6, "edge circle in TP, FR, AB2, PP", 1.0), h=est(0.5, "thin sheet", 0.3)),
    dims=dict(edge_bevel=ph(0.4, "TP", "bright double line at the edge", 0.2)),
    look=dict(type="plate", style="metal"),
    profile=dict(rz=[[0, 0], [67.8, 0], [67.8, 0.25], [67.5, 0.5], [0, 0.5]], c="photo", src="TP", tol=0.8),
    material="aluminium",
    colour="#c9cacb",
    finish="spun metal, circular hairlines, no print",
    detail=["Bare and flat, without a hub or print."],
    refs=[("TP", "spun face"), ("JOGD", "close up"), ("B2K", "real light on it")],
    build=["Thin disc with a small bevel.", "Circular brushed normal map."],
    unknown=["thickness"],
)

LOGO = dict(line_mm=0.5)
cap = (
    [
        dict(
            side=[[-4.35, 2.8], [4.35, 2.8], [2.6, 16.2], [2.1, 16.7], [-2.1, 16.7], [-2.6, 16.2]],
            w=21.5,
            within=dict(pts=[[-10.75, 2.7], [10.75, 2.7], [10.4, 16.3], [10.0, 16.8], [-10.0, 16.8], [-10.4, 16.3]], d=20),
            colour="#161618",
        ),
        dict(box=[20.6, 1.25, 0.3], at=[0, 0, 16.6], colour="#f4f4f4", glow=0.15),
    ]
    + [dict(box=[0.35, 1.25, 13.3], at=[s * 10.5, 0, 3.0], colour="#f4f4f4", glow=0.1) for s in (-1, 1)]
    + [dict(box=[2.0, 1.2, 4], at=[0, 0, -1], colour="#8f9194")]
)
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(21.5, "FR+AB2", "lower edge, 20.8 at the top", 0.4),
            d=ph(8.7, "FR+AB2", "foot of the crossfader, the same cap", 0.6),
            h=ph(16.7, "FR+AB2", "top above the panel, 3 caps", 0.4),
            color="#161618",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        base_above_panel=ph(2.9, "FR+AB2", "lower edge", 0.5),
        top_d=ph(5.0, "FR", "top seen from its end", 0.5),
        line_mm=top(1.25, "white line on top", 0.15),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        what="slab that grows thicker downward; heights from the panel", c="photo", src="FR+AB2+PP", tol=0.6, solids=cap
    ),
    material="plastic",
    colour="#161618",
    finish="satin black",
    detail=[
        "White line along the top and down both ends.",
        "The front face carries the maker's sign in low relief: leave that face plain.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=top(44.6, "scale 10 to 0", 0.5)),
    refs=[("FR", "front face"), ("AB2", "from higher up"), ("PP", "end with the white line"), ("B2C", "close up")],
    build=["Trapezoid slab.", "White strip on top and down both ends."],
    unknown=["stem"],
)
xcap = (
    [
        dict(
            side=[[-4.65, 3.1], [4.65, 3.1], [2.7, 18.4], [2.2, 19.0], [-2.2, 19.0], [-2.7, 18.4]],
            w=20.4,
            within=dict(pts=[[-10.2, 3], [10.2, 3], [9.95, 18.5], [9.5, 19.1], [-9.5, 19.1], [-9.95, 18.5]], d=20),
            colour="#161618",
        ),
        dict(box=[19.6, 1.25, 0.3], at=[0, 0, 18.9], colour="#f4f4f4", glow=0.15),
    ]
    + [dict(box=[0.35, 1.25, 15.3], at=[s * 10.05, 0, 3.2], colour="#f4f4f4", glow=0.1) for s in (-1, 1)]
    + [dict(box=[2.0, 1.2, 4.5], at=[0, 0, -1], colour="#8f9194")]
)
P.part(
    "cross_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(20.4, "FR+AB2", "front and rear edge met in two cameras", 0.7),
            d=ph(9.3, "FR+AB2", "foot, seen from its end", 0.4),
            h=ph(19.0, "FR+AB2", "top above the panel", 0.5),
            color="#161618",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        base_above_panel=ph(3.1, "FR+AB2", "lower edge", 0.4),
        top_d=ph(5.4, "FR+AB2", "top edge", 0.5),
        line_mm=top(1.25, "white line", 0.15),
    ),
    look=dict(type="crossfader"),
    profile=dict(
        what="the channel cap turned by 90 degrees, 2 mm higher; drawn with its long side along x",
        c="photo",
        src="FR+AB2",
        tol=0.6,
        solids=xcap,
    ),
    material="plastic",
    colour="#161618",
    finish="satin black, top a little lighter",
    detail=["White line along the top and down the end that faces the player."],
    motion=dict(kind="slide", axis="x", travel_mm=top(44.8, "outer marks of the scale", 0.8)),
    refs=[("FR", "end face"), ("AB2", "from higher up"), ("B2F", "outline on the sister unit"), ("TP", "from above")],
    build=["As the channel cap, 2 mm higher."],
    unknown=["stem"],
)
pc = [
    [-9.6, 1.0],
    [9.6, 1.0],
    [9.6, 3.2],
    [8.9, 3.6],
    [6.0, 4.3],
    [3.6, 6.2],
    [2.4, 9.0],
    [2.1, 11.6],
    [1.5, 12.0],
    [-1.5, 12.0],
    [-2.1, 11.6],
    [-2.4, 9.0],
    [-3.6, 6.2],
    [-6.0, 4.3],
    [-8.9, 3.6],
    [-9.6, 3.2],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(17.3, "FR+AB2", "foot, 16.9 at the top", 0.4),
            d=top(19.2, "front to rear, corrected for its height", 0.8),
            h=ph(12.0, "FR+AB2+PP", "ridge above the panel", 0.5),
            color="#19191b",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        base_above_panel=ph(1.0, "FR+AB2", "lower edge", 0.4),
        line_mm=top(1.2, "white line", 0.15),
        ridge_d=ph(4, "PP", "ridge", 0.8),
    ),
    look=dict(type="pitch_fader"),
    profile=dict(
        what="saddle: hollow slopes at the front and rear lead up to a narrow ridge",
        c="photo",
        src="PP+FR+AB2",
        tol=0.8,
        solids=[
            dict(
                side=pc, w=17.3, within=dict(pts=[[-8.65, 0.9], [8.65, 0.9], [8.45, 12.1], [-8.45, 12.1]], d=30), colour="#19191b"
            ),
            dict(box=[16.6, 1.2, 0.3], at=[0, 0, 11.85], colour="#f4f4f4", glow=0.15),
            dict(box=[2, 1.2, 2.5], at=[0, 0, -1], colour="#101011"),
        ],
    ),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    detail=["White line along the ridge.", "The ends are flat."],
    motion=dict(kind="slide", axis="y", travel_mm=top(59.7, "scale - to +", 0.5)),
    refs=[("PP", "saddle at an angle"), ("FR", "front"), ("AB2", "end"), ("B2P", "close up"), ("B2F", "outline from the front")],
    build=["Saddle outline pulled along the width.", "White strip on the ridge."],
    unknown=["stem"],
)
P.part(
    "pitch_led",
    "Pitch zero light",
    "led",
    dict(dia=top(1.9, "blue dot", 0.4), h=est(0.4, "low lens", 0.2)),
    dims=dict(opening_dia=top(2.1, "lens", 0.4)),
    look=dict(type="led", style="round"),
    light=dict(colour="#3f7dff", where="whole lens when the pitch fader stands at zero"),
    material="clear plastic",
    colour="#c9d3e6",
    finish="glossy",
    refs=[("TP", "lit beside the scale"), ("AB1", "at an angle"), ("B2P", "close up")],
    build=["Tiny lens."],
    unknown=["height"],
)

# ---- sockets --------------------------------------------------------------------------------------------------------------
P.part(
    "jack63",
    "6.3 mm jack socket",
    "socket",
    dict(
        dia=ph(10.6, "FR", "round opening in the front wall", 0.3),
        protrude=ph(1.9, "FR", "the silver ring is shifted 0.7 mm down", 0.8),
    ),
    dims=dict(ring_outer_dia=ph(9.0, "FR", "silver ring", 0.2), hole_dia=ph(6.6, "FR", "hole", 0.3)),
    look=dict(type="socket", style="jack_6_35"),
    profile=dict(
        what="metal bush in a round opening",
        c="photo",
        src="FR",
        tol=0.5,
        solids=[
            dict(cyl=[10.6, 0.1], colour="#050505"),
            dict(rz=[[3.3, 0], [4.5, 0], [4.5, 1.6], [4.2, 1.9], [3.7, 1.9], [3.3, 1.4], [3.3, 0]], colour="#c8c9ca", metal=True),
            dict(cyl=[6.5, 0.15], at=[0, 0, 0.1], colour="#030303"),
        ],
    ),
    standard="jack-6.35",
    material="nickel-plated bush",
    colour="#c8c9ca",
    finish="bright metal",
    detail=["Three notches in the ring."],
    refs=[("FR", "front"), ("AB2", "from higher up"), ("B2F", "straight on, sister unit")],
    build=["Ring in a black hole."],
    unknown=["depth"],
)
P.part(
    "jack35",
    "3.5 mm jack socket",
    "socket",
    dict(dia=ph(7.4, "FR", "round opening in the front wall", 0.3), protrude=ph(0.6, "FR", "black bush", 0.5)),
    dims=dict(hole_dia=ph(3.7, "FR", "hole", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    profile=dict(
        what="black plastic bush in a round opening",
        c="photo",
        src="FR",
        tol=0.5,
        solids=[
            dict(cyl=[7.4, 0.1], colour="#060606"),
            dict(rz=[[1.85, 0], [3.0, 0], [3.0, 0.5], [2.8, 0.6], [1.85, 0.6], [1.85, 0]], colour="#26272a"),
        ],
    ),
    standard="jack-3.5",
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    refs=[("FR", "front"), ("AB2", "from higher up"), ("B2F", "straight on, sister unit")],
    build=["Ring in a black hole."],
    unknown=["depth"],
)
P.part(
    "mic_knob",
    "Microphone LEVEL knob",
    "knob",
    dict(
        dia=ph(10.0, "FR+AB2", "face of the knob", 0.5),
        protrude=ph(6.0, "FR+AB2", "the face is shifted against its opening: 6.2 and 5.9 mm", 1.0),
    ),
    dims=dict(
        opening_dia=ph(11.5, "FR", "round opening", 0.3),
        mark_w=ph(1.1, "FR", "white bar", 0.2),
        mark_len=ph(3.0, "FR", "white bar", 0.4),
    ),
    look=dict(type="knob", style="smooth", body_color="#121214", line=True),
    profile=dict(
        what="small fluted knob",
        c="photo",
        src="FR+AB2",
        tol=0.8,
        solids=[dict(cyl=[11.5, 0.1], colour="#050505"), dict(rz=[[0, 0], [5.0, 0], [4.7, 5.6], [4.3, 6.0], [0, 6.0]])]
        + [
            dict(cyl=[0.9, 6], at=[round(5.1 * math.sin(a), 3), round(-5.1 * math.cos(a), 3), 0.3], cut=True)
            for a in [math.radians(30 * i + 15) for i in range(12)]
        ]
        + [
            dict(
                box=[1.1, 3.0, 0.15],
                at=[round(2.7 * math.sin(math.radians(210)), 2), round(-2.7 * math.cos(math.radians(210)), 2), 5.95],
                turn=210,
                colour="#f4f4f4",
                glow=0.1,
            )
        ],
    ),
    material="plastic",
    colour="#121214",
    finish="satin black",
    detail=["Shown at its left end: the white bar points to 0."],
    motion=dict(kind="rotate", axis="-y", range_deg=ph(300, "FR", "end dots", 10)),
    refs=[("FR", "front"), ("AB2", "from higher up"), ("B2F", "straight on, sister unit")],
    build=["Short knob in a round opening."],
    unknown=["number of flutes"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=ph(8.3, "BA", "metal ring", 0.2), protrude=ph(4.8, "BA", "the ring is shifted 1.8 mm against its opening", 1.0)),
    dims=dict(
        opening_dia=ph(8.6, "BA", "round opening in the wall", 0.3),
        insert_dia=ph(6.2, "BA", "coloured insert", 0.3),
        pin_hole_dia=ph(3.0, "BA", "hole", 0.3),
        pitch=ph(14.0, "BA", "R to L", 0.2),
    ),
    look=dict(type="socket", style="rca_white"),
    profile=dict(
        what="metal barrel with a coloured insert",
        c="photo",
        src="BA",
        tol=0.8,
        solids=[
            dict(rz=[[3.1, 0], [4.15, 0], [4.15, 4.5], [3.9, 4.8], [3.1, 4.8], [3.1, 0]], colour="#d5d6d7", metal=True),
            dict(rz=[[1.5, 0], [3.1, 0], [3.1, 4.4], [1.5, 4.4], [1.5, 0]], colour="#efefef"),
            dict(cyl=[3.0, 0.3], colour="#050505"),
        ],
    ),
    standard="rca-phono",
    material="plated metal, plastic insert",
    colour="#d5d6d7",
    finish="bright metal",
    detail=["Red insert for R, white for L."],
    refs=[("BA", "rear"), ("LMQ2", "used unit"), ("IFD", "close-up"), ("QSG", "rear photo in the guide")],
    build=["Barrel, insert, hole."],
    unknown=["depth"],
)
P.part(
    "rca_red",
    "RCA socket with a red insert",
    "socket",
    dict(dia=ph(8.3, "BA", "metal ring", 0.2), protrude=ph(4.8, "BA", "as the white one", 1.0)),
    dims=dict(
        opening_dia=ph(8.6, "BA", "round opening in the wall", 0.3),
        insert_dia=ph(6.2, "BA", "coloured insert", 0.3),
        pin_hole_dia=ph(3.0, "BA", "hole", 0.3),
    ),
    look=dict(type="socket", style="rca_red"),
    profile=dict(
        what="metal barrel with a red insert",
        c="photo",
        src="BA",
        tol=0.8,
        solids=[
            dict(rz=[[3.1, 0], [4.15, 0], [4.15, 4.5], [3.9, 4.8], [3.1, 4.8], [3.1, 0]], colour="#d5d6d7", metal=True),
            dict(rz=[[1.5, 0], [3.1, 0], [3.1, 4.4], [1.5, 4.4], [1.5, 0]], colour="#e2553f"),
            dict(cyl=[3.0, 0.3], colour="#050505"),
        ],
    ),
    standard="rca-phono",
    material="plated metal, plastic insert",
    colour="#d5d6d7",
    finish="bright metal",
    refs=[("BA", "rear"), ("LMQ2", "used unit"), ("QSG", "rear photo in the guide")],
    build=["As the white one."],
    unknown=["depth"],
    same_as="rca",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(11.9, "BA", "metal shell", 0.2),
        hgt=ph(10.7, "BA", "metal shell", 0.2),
        protrude=ph(0.3, "BA", "about flush with the wall", 0.4),
    ),
    dims=dict(hole_w=ph(9.2, "BA", "dark opening", 0.3), hole_h=ph(8.3, "BA", "dark opening", 0.3)),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        what="metal shell with a dark opening, upper corners cut",
        c="photo",
        src="BA",
        tol=0.4,
        solids=[
            dict(box=[11.9, 10.7, 0.3], r=0.6, colour="#cfd0d1", metal=True),
            dict(
                xy=[[-3.0, -4.15], [3.0, -4.15], [4.6, -2.4], [4.6, 4.15], [-4.6, 4.15], [-4.6, -2.4]],
                h=0.1,
                at=[0, 0, 0.28],
                colour="#08080a",
            ),
            dict(box=[5.2, 2.7, 0.1], at=[0, -0.9, 0.36], colour="#35363a"),
        ],
    ),
    standard="usb-b-receptacle",
    material="plated steel",
    colour="#cfd0d1",
    finish="bright metal",
    refs=[("BA", "rear"), ("LMQ2", "used unit"), ("IFD", "close-up")],
    build=["Shell with a dark opening."],
    unknown=["depth"],
)

# ---- places: case ----------------------------------------------------------------------------------------------------------
P.place("case", "body", w2, d2, 0)
P.place("top_cover", "cover", w2, d2, H - 1.5, parent="body")
for n, x, y in (("rear_left", 236, 30), ("rear_right", 322, 30), ("front_left", 236, 287), ("front_right", 322, 287)):
    P.place(
        "foot",
        f"foot_{n}",
        est(x, "under the flat of the pod; not seen", 20),
        est(y, "under the flat of the pod; not seen", 20),
        0,
        parent="body",
    )

# ---- places: decks ---------------------------------------------------------------------------------------------------------
SEC = {"deck_left": 0, "deck_right": 1}
FXY = 26.5
for s, i in SEC.items():
    fx = [(42.6, 80.7, 118.7, 156.6), (401.2, 439.3, 477.1, 515.3)][i]
    jx = (99.0, 458.7)[i]
    for n, x in enumerate(fx[:3], 1):
        P.put(
            "knob",
            f"{s}.fx{n}",
            (top(x), top(FXY)),
            s,
            f"Effect {n} amount, SHIFT: select",
            label=f"FX {n}",
            sublabel="SEL",
            scale=dict(dots=11, centre_mark=True, r_mm=10.25),
        )
    P.put(
        "knob_beats",
        f"{s}.beats",
        (top(fx[3]), top(FXY)),
        s,
        "Beats encoder, push: tap",
        label="BEATS",
        sublabel="TAP",
        scale=dict(dots=12, r_mm=10.25),
    )
    P.put(
        "jog_rim",
        f"{s}.jog",
        (top(jx, "circle through the outer edge", 0.5), top(118.4, "circle through the outer edge", 0.5)),
        s,
        "Jog wheel",
    )
    P.place("jog_ring", f"{s}.jog_ring", top(jx), top(118.4), H + 6.0, parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", top(jx), top(118.4), H + 6.2, parent=f"{s}.jog")
    ax, bx = ((161.0, 178.0), (380.0, 397.0))[i]
    mx, qx = ((21.5, 38.4), (519.8, 536.5))[i]
    P.put("key_small_blue", f"{s}.pad_mode_a", (top(ax), top(188.0)), s, "Pad mode A", cap_text="A", group_label="PAD MODE")
    P.put(
        "key_small_red",
        f"{s}.pad_mode_b",
        (top(bx), top(188.0)),
        s,
        "Pad mode B",
        cap_text="B",
        sublabel="SPLIT",
        group_label="PAD MODE",
    )
    P.put(
        "key_small_red",
        f"{s}.pitch_minus",
        (top(mx), top(188.0)),
        s,
        "Pitch bend -",
        cap_text="−",
        sublabel="FX1",
        group_label="PITCH",
    )
    P.put(
        "key_small_red",
        f"{s}.pitch_plus",
        (top(qx), top(188.0)),
        s,
        "Pitch bend +",
        cap_text="+",
        sublabel="FX2",
        group_label="PITCH",
    )
    px = (29.9, 528.0)[i]
    sx = ((16.3, 44.0), (513.8, 541.5))[i]
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        (top(px), top(237.5, "at the zero mark")),
        s,
        "Pitch fader",
        slot=dict(x=px, y0=203.2, y1=271.6, w=2.3),
        scale=dict(x0=sx[0], x1=sx[1], y0=207.7, y1=267.4, ticks=11, major_every=10),
    )
    P.put("pitch_led", f"{s}.pitch_zero", (top((43.2, 515.0)[i]), top(237.6)), s, "Pitch at zero")
    x0 = (67.2, 386.0)[i]
    for r in range(2):
        for c in range(4):
            n = r * 4 + c + 1
            P.put(
                "pad",
                f"{s}.pad{n}",
                (top(round((x0 + 34.83 * c - 278.7) * 0.9985 + 278.7, 2)), top((220.0, 255.0)[r])),
                s,
                f"Pad {n}",
                cap_text=(f"A\\ CUE {c + 1}" if r == 0 else f"A\\ loop {(1, 2, 4, 8)[c]}"),
                label="A\\ DEL" if r == 0 else ("A\\ SET", "A\\ 1\\2x", "A\\ x2", "A\\ ACTV/RLP")[c],
                sublabel="B/ CYCL" if r == 0 else "B/ EJECT",
            )
    kx = [(73.9, 104.4, 134.9, 165.6), (392.3, 423.0, 453.8, 484.3)][i]
    for id, part, x, name, t, sub in (
        ("sync", "key_sync", kx[0], "Sync", "SYNC", "OFF"),
        ("cup", "key_cue", kx[1], "Cue and play on release (CUP)", "CUP", "RANGE"),
        ("cue", "key_cue", kx[2], "Cue", "CUE", "<|"),
        ("play", "key_play", kx[3], "Play / pause", None, "CENSOR"),
    ):
        P.put(
            part,
            f"{s}.{id}",
            (top(x), top(293.5)),
            s,
            name,
            **(dict(cap_text=t) if t else dict(cap_icon="play_pause")),
            sublabel=sub,
        )
    P.put("key_shift", f"{s}.shift", (top((42.1, 516.2)[i]), top(293.3)), s, "Shift", cap_text="SHIFT")

# ---- places: mixer ---------------------------------------------------------------------------------------------------------
COL = {3: 210.3, 1: 244.6, 2: 313.1, 4: 347.4}
MX = 278.85
ROW = dict(gain=35.1, high=65.85, mid=96.6, low=127.3)
for n, x in COL.items():
    for id, y in ROW.items():
        P.put(
            "knob",
            f"mixer.{id}_{n}",
            (top(x), top(y)),
            "mixer",
            f"{id.upper()}, channel {n}",
            label=id.upper(),
            scale=dict(dots=11, centre_mark=True, r_mm=10.25),
        )
    P.put(
        "key_red",
        f"mixer.load_{n}",
        (top(x), top(152.5)),
        "mixer",
        f"Load into deck {n}, SHIFT: fader start",
        cap_text=str(n),
        sublabel="F.START",
    )
    P.put("key_red", f"mixer.cue_{n}", (top(x), top(180.0)), "mixer", f"Headphone cue, channel {n}", cap_text="CUE")
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (top(x), top(round(232.5 + {3: 17.8, 1: 11.9, 2: -11.3, 4: -20.8}[n], 1), "as it stands in the photo", 1.5)),
        "mixer",
        f"Channel fader {n}",
        label=f"CH-{n}",
        slot=dict(x=x, y0=205.3, y1=260.0, w=2.5),
        scale=dict(x0=x - 14, x1=x + 14, y0=210.2, y1=254.8, ticks=11, major_every=10),
    )
for id, y, name, lab in (
    ("master", 41.4, "Master level", "MASTER"),
    ("phones", 72.1, "Headphone level", "PHONES"),
    ("cue_mix", 102.9, "Headphone mix, cue to master", "CUE MIX"),
):
    P.put("knob", f"mixer.{id}", (top(MX), top(y)), "mixer", name, label=lab, scale=dict(dots=11, centre_mark=True, r_mm=10.25))
P.put("browse_knob", "mixer.browse", (top(278.7), top(152.6)), "mixer", "Browse, push to open")
P.put("key_back", "mixer.back", (top(278.8), top(180.0)), "mixer", "Back", cap_icon="return", label="BACK")
P.put(
    "fader_cap",
    "mixer.fader_sampler",
    (top(MX), top(233.0, "as it stands in the photo", 1.5)),
    "mixer",
    "Sampler level",
    label="SAMPLER",
    slot=dict(x=MX, y0=205.3, y1=260.0, w=2.5),
    scale=dict(x0=MX - 14, x1=MX + 14, y0=210.2, y1=254.8, ticks=11, major_every=10),
)
P.put(
    "cross_cap",
    "mixer.crossfader",
    (top(MX), top(281.0)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=281.0, x0=253.6, x1=304.3, w=2.4),
    scale=dict(x0=256.4, x1=301.2, y0=267.1, y1=294.3, ticks=5, major_every=2),
)
for n in (3, 4):
    P.put("key_red", f"mixer.deck_{n}", (top(COL[n]), top(293.4)), "mixer", f"Deck {n} on / off", cap_text=str(n), label="DECK")

# ---- places: front and rear (x as on the top, z above the desk) --------------------------------------------------------------
fz = lambda x, z, src="FR": (
    ph(x, src, "wall laid flat through the solved camera", 0.3),
    ph(z, src, "wall laid flat through the solved camera", 0.5),
)
P.put("jack63", "front.mic", fz(232.2, 17.5), "front", "Microphone in", face="front", label="MIC")
P.put("mic_knob", "front.mic_level", fz(248.7, 17.3), "front", "Microphone level", face="front", label="LEVEL")
P.put("jack35", "front.phones_35", fz(309.3, 17.4), "front", "Headphones, 3.5 mm", face="front")
P.put("jack63", "front.phones_63", fz(325.8, 17.5), "front", "Headphones, 6.3 mm", face="front")
P.put("rca_red", "rear.master_r", fz(303.5, 16.9, "BA"), "rear", "Master out, right", face="rear", label="R")
P.put("rca", "rear.master_l", fz(289.5, 16.9, "BA"), "rear", "Master out, left", face="rear", label="L")
P.put("usb_b", "rear.usb", fz(267.3, 15.3, "BA"), "rear", "USB", face="rear", label="USB")

# ---- printing ---------------------------------------------------------------------------------------------------------------
r2 = lambda *a: [round(float(v), 2) for v in a]


def say(t, x, y, cap, wide, src="TP", color=GREY, **k):
    P.text(t, r2(x - wide / 2, y - cap / 2, x + wide / 2, y + cap / 2), src, color=color, **k)


def tag(t, x0, y0, x1, y1, **k):
    P.print(
        "printed_box",
        r2(x0, y0, x1, y1),
        "TP",
        text=t,
        text_color="#1d1e20",
        color="#7c7f84",
        corner_r=0.6,
        note="grey field with dark letters: second use of the key with SHIFT",
        **k,
    )


def dots_field(x0, y0, x1, y1, gap=None, step=0.96, dot=0.42, **k):
    n, m = round((x1 - x0) / step), round((y1 - y0) / step)
    pts = [r2(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / m) for j in range(m + 1) for i in range(n + 1)]
    if gap:
        pts = [p for p in pts if not (gap[0] < p[0] < gap[2] and gap[1] < p[1] < gap[3])]
    P.print("printed_dots", r2(x0, y0, x1, y1), "TP", points=pts, dot_mm=dot, color="#76797e", **k)


def ring(cx, cy, angles, mm=1.0):
    P.print(
        "printed_dots",
        r2(cx - 10.75, cy - 10.75, cx + 10.75, cy + 10.75),
        "TP",
        centre=r2(cx, cy),
        r_mm=10.25,
        dot_mm=mm,
        color=GREY,
        angles_deg=list(angles),
        points=[r2(cx + 10.25 * math.sin(math.radians(a)), cy - 10.25 * math.cos(math.radians(a))) for a in angles],
    )


def line(x0, y0, x1, y1, mm=0.35, color=LINE, **k):
    P.print(
        "printed_line",
        r2(
            min(x0, x1) - (mm / 2 if x0 == x1 else 0),
            min(y0, y1) - (mm / 2 if y0 == y1 else 0),
            max(x0, x1) + (mm / 2 if x0 == x1 else 0),
            max(y0, y1) + (mm / 2 if y0 == y1 else 0),
        ),
        "TP",
        points=[r2(x0, y0), r2(x1, y1)],
        line_mm=mm,
        color=color,
        **k,
    )


def phones_sign(cx, cy, k, up=-1):
    """band and two cups; k = half the width; up: -1 on the top (y runs to the player), 1 on a wall (z runs up)"""
    P_ = lambda x, y: r2(cx + k * x, cy + up * k * y)
    ang = [math.radians(-20 + 220 * i / 24) for i in range(25)]
    band = [P_(math.cos(a), 0.02 + math.sin(a)) for a in ang] + [
        P_(0.74 * math.cos(a), 0.02 + 0.74 * math.sin(a)) for a in reversed(ang)
    ]
    cup = lambda q: [
        P_(q * x, y)
        for x, y in ((0.36, 0.02), (0.56, -0.05), (0.9, -0.3), (0.93, -0.62), (0.72, -1.0), (0.5, -1.03), (0.36, -0.9))
    ]
    return [band, cup(1), cup(-1)]


def arc_pts(cx, cy, r, a0, a1, n=14):
    return [
        r2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
        for i in range(n + 1)
    ]


D11 = range(-150, 151, 30)
for x in (191.0, 366.6):
    line(x, 11.6, x, 307.8, 0.75)
for x in (260.3, 297.3):
    line(x, 21.3, x, 113.8, 0.55)
for n, x in COL.items():
    for id, y in ROW.items():
        ring(x, y, D11)
        say(id.upper(), x, y - 12.85, 1.9, dict(gain=6.8, high=6.8, mid=5.0, low=5.6)[id])
        say("-∞" if id == "gain" else "min", x - 7.5, y + 10.6, 1.7, 4.3)
        say("max", x + 7.3, y + 10.6, 1.4, 5.0)
for y, t, a, b, wide in (
    (41.4, None, "-∞", "max", 0),
    (72.1, "PHONES", "-∞", "max", 11.4),
    (102.9, "CUE MIX", "cue", "mst", 11.6),
):
    ring(MX, y, D11)
    if t:
        say(t, MX, y - 12.85, 1.9, wide)
    say(a, MX - 7.4, y + 10.6, 1.7, 4.3)
    say(b, MX + 7.2, y + 10.6, 1.5, 4.8)
dots_field(261.7, 21.7, 296.3, 28.1, gap=(270.0, 23.0, 288.0, 26.9))
say("MASTER", MX, 24.9, 3.2, 17.4, color=WHITE)
P.brand([261.4, 11.2, 297.0, 17.0], "TP", "model logo")
P.brand([261.3, 121.9, 296.4, 130.5], "TP", "software partner logo")
P.brand([253.7, 300.2, 303.8, 308.2], "TP", "maker logo in a frame")
# grey band with a round bulge at the browse knob
by0, by1, bc, br = 144.0, 161.0, (278.6, 152.6), 16.4
arc = lambda a0, a1, n: [
    r2(bc[0] + br * math.sin(math.radians(a0 + (a1 - a0) * i / n)), bc[1] - br * math.cos(math.radians(a0 + (a1 - a0) * i / n)))
    for i in range(n + 1)
]
au, al = math.degrees(math.acos((bc[1] - by0) / br)), math.degrees(math.acos((by1 - bc[1]) / br))
band = [r2(191.4, by0)] + arc(-au, au, 24) + [r2(366.2, by0), r2(366.2, by1)] + arc(180 - al, 180 + al, 24) + [r2(191.4, by1)]
P.print(
    "printed_icon",
    [191.4, 136.2, 366.2, 169.0],
    "TP",
    icon="grey band across the mixer with a round bulge round the browse knob",
    outline=band,
    color="#606367",
)
for x in (227.4, 330.2):
    line(x, 161.0, x, 175.8, 0.35)
    line(x, 184.0, x, 193.8, 0.35)
    line(x - 8.9, 179.9, x - 4.6, 179.9, 0.35)
    line(x + 4.6, 179.9, x + 8.9, 179.9, 0.35)
    P.print(
        "printed_dots",
        r2(x - 4.2, 175.6, x + 4.2, 183.9),
        "TP",
        points=[
            r2(x - 4.2 + 0.8 * i, 175.6 + 0.8 * j)
            for i in range(11)
            for j in range(11)
            if 3.4 < math.hypot(-4.2 + 0.8 * i, -4.0 + 0.8 * j) < 4.6
        ],
        dot_mm=0.38,
        color="#76797e",
        note="round field of small dots behind the sign",
    )
    P.print(
        "printed_icon",
        r2(x - 3.2, 176.5, x + 3.2, 183.1),
        "TP",
        icon="headphones",
        outlines=phones_sign(x, 179.8, 3.2),
        color=WHITE,
    )
for x in (261.5, 295.7):
    line(x, 161.0, x, 193.8, 0.35)
line(278.7, 170.5, 278.7, 174.0, 0.3)
say("BACK", 278.8, 187.7, 2.2, 8.2)
for x in COL.values():
    tag("F.START", x - 6.4, 162.1, x + 6.4, 165.4)
words = [(210.3, "CH-3", 10.0), (244.6, "CH-1", 9.2), (MX, "SAMPLER", 20.4), (313.1, "CH-2", 10.2), (347.4, "CH-4", 10.6)]
gaps = [(x - w / 2 - 0.5, x + w / 2 + 0.5) for x, _, w in words]
pts = [r2(191.9 + (365.8 - 191.9) * i / 181, 194.6 + 6.6 * j / 7) for j in range(8) for i in range(182)]
P.print(
    "printed_dots",
    [191.7, 194.4, 366.0, 201.4],
    "TP",
    points=[p for p in pts if not (195.9 < p[1] < 199.7 and any(a < p[0] < b for a, b in gaps))],
    dot_mm=0.42,
    color="#76797e",
)
for x, t, w in words:
    say(t, x, 197.9, 3.2, w, color=WHITE)
for x in list(COL.values()) + [MX]:
    P.print(
        "printed_lines",
        r2(x - 14, 210.0, x + 14, 255.0),
        "TP",
        points=[
            r2(a, 210.2 + 4.46 * i, b, 210.2 + 4.46 * i) for i in range(11) for a, b in ((x - 14.0, x - 2.4), (x + 2.4, x + 14.0))
        ],
        line_mm=0.28,
        color=LINE,
        note="the first and the last line are a little brighter (0.35 mm)",
    )
for x in (227.4, 261.6, 295.8, 330.1):
    for i in range(11):
        say(str(10 - i), x, 210.2 + 4.46 * i, 2.2, 2.7 if i == 0 else 1.5, color=WHITE)
P.print(
    "printed_lines",
    [256.2, 267.1, 301.4, 294.3],
    "TP",
    points=[
        r2(x, a, x, b)
        for x, out in ((256.4, 1), (267.6, 0), (MX, 1), (290.0, 0), (301.2, 1))
        for a, b in ((267.1 if out else 270.0, 277.9), (283.5, 294.3 if out else 291.5))
    ],
    line_mm=0.35,
    color=LINE,
)
say("<A", 241.6, 281.0, 3.3, 4.7)
say("B>", 316.0, 280.4, 3.3, 4.6)
for n in (3, 4):
    dots_field(COL[n] - 13.9, 279.5, COL[n] + 13.9, 285.9, gap=(COL[n] - 7.0, 280.6, COL[n] + 7.0, 284.7))
    say("DECK", COL[n], 282.6, 3.4, 13.0, color=WHITE)
for s, i in SEC.items():
    fx = [(42.6, 80.7, 118.7, 156.6), (401.2, 439.3, 477.1, 515.3)][i]
    for n, x in enumerate(fx, 1):
        ring(x, FXY, range(-150, 181, 30) if n == 4 else D11)
        say("BEATS" if n == 4 else f"FX {n}", x, 10.4, 1.9, 8.8 if n == 4 else 5.8)
        tag("TAP" if n == 4 else "SEL", x - 3.25, 12.2, x + 3.25, 15.1)
        if n < 4:
            say("min", x - 7.0, 37.3, 1.5, 4.5)
            say("max", x + 7.0, 37.3, 1.4, 5.0)
            P.print(
                "printed_arc",
                r2(x - 10.5, 29.0, x - 5.0, 35.6),
                "TP",
                centre=r2(x, FXY),
                r_outer=10.4,
                w_centre=0.35,
                w_ends=0.35,
                color=GREY,
                arcs=[dict(a0=-150, a1=-108)],
                arrow_head="upper end, 1.8 mm long",
                note="arc with an arrow head: the effect is on",
            )
            P.print(
                "printed_arc_text",
                r2(x - 12.6, 29.5, x - 7.2, 36.4),
                "TP",
                text="ON",
                centre=r2(x, FXY),
                r_mm=11.1,
                from_deg=-137,
                to_deg=-121,
                size_mm=1.6,
                color=GREY,
                reads="from outside",
            )
    ux = (179.4, 378.8)[i]
    dots_field(ux - 3.3, 11.6, ux + 3.3, 35.0, gap=(ux - 1.9, 12.9, ux + 1.9, 33.4))
    P.text(
        f"FX UNIT {i + 1}",
        r2(ux - 1.65, 13.3, ux + 1.65, 33.0),
        "TP",
        color=WHITE,
        rot=(90, -90)[i],
        text_mm=3.3,
        note="reads downward" if i == 0 else "reads upward",
    )
    jx = (99.0, 458.7)[i]
    m = (1, -1)[i]
    a0, a1 = sorted((m * -60.5, m * -28.5))
    P.print(
        "printed_arc",
        r2(*sorted((jx - m * 70.8, jx - m * 38.0))[:1], 47.2, max(jx - m * 70.8, jx - m * 38.0), 82.0),
        "TP",
        centre=r2(jx, 118.4),
        r_outer=80.3,
        w_centre=0.45,
        w_ends=0.45,
        color=GREY,
        arcs=[dict(a0=a0, a1=a1)],
        arrow_head="both ends, 4.5 mm long, 1.6 mm wide, on the outer side",
    )
    a0, a1 = sorted((m * -48.6, m * -39.0))
    P.print(
        "printed_arc",
        r2(min(jx - m * 62.5, jx - m * 50.5), 55.5, max(jx - m * 62.5, jx - m * 50.5), 66.0),
        "TP",
        centre=r2(jx, 118.4),
        r_outer=82.9,
        w_centre=2.9,
        w_ends=2.9,
        color="#7c7f84",
        arcs=[dict(a0=a0, a1=a1)],
        note="grey field for SKIP",
    )
    P.print(
        "printed_arc_text",
        r2(min(jx - m * 61.6, jx - m * 51.6), 56.4, max(jx - m * 61.6, jx - m * 51.6), 64.6),
        "TP",
        text="SKIP",
        centre=r2(jx, 118.4),
        r_mm=80.6,
        from_deg=m * -43.8 - 3.0,
        to_deg=m * -43.8 + 3.0,
        size_mm=1.9,
        color="#1d1e20",
    )
    dx = (0.0, 497.4)[i]
    dots_field(16.7 + dx, 174.5, 43.9 + dx, 181.0, gap=(23.6 + dx, 175.6, 37.0 + dx, 179.8))
    say("PITCH", 30.3 + dx, 177.7, 3.4, 12.3, color=WHITE)
    mx, qx = ((21.9, 38.6), (519.2, 535.8))[i]
    tag("FX1", mx - 2.85, 194.7, mx + 2.85, 198.0)
    tag("FX2", qx - 2.85, 194.7, qx + 2.85, 198.0)
    x0, x1 = ((155.9, 183.2), (374.6, 401.9))[i]
    mid = (x0 + x1) / 2
    dots_field(x0, 174.5, x1, 180.9, gap=(mid - 11.4, 175.7, mid + 11.4, 179.7))
    say("PAD MODE", mid, 177.7, 3.4, 21.8, color=WHITE)
    ax, bx = ((161.0, 178.0), (379.7, 396.8))[i]
    P.print(
        "printed_path",
        r2(ax, 194.2, bx, 195.7),
        "TP",
        points=[r2(ax, 194.2), r2(ax, 195.5), r2(bx, 195.5), r2(bx, 194.2)],
        line_mm=0.35,
        color=GREY,
    )
    say("SPLIT", (ax + bx) / 2, 197.3, 2.0, 7.0)
    px = (30.15, 527.65)[i]
    P.print(
        "printed_lines",
        r2(px - 14, 207.4, px + 14, 267.7),
        "TP",
        points=[
            r2(a, 207.7 + 5.97 * k, b, 207.7 + 5.97 * k)
            for k in range(11)
            for a, b in (
                (px - 13.9, px - (2.8 if k in (0, 10) else 2.3)),
                (px + (2.8 if k in (0, 10) else 2.3), px + (12.0 if k == 5 and i == 0 else 13.9)),
            )
        ],
        line_mm=0.38,
        color=LINE,
    )
    ex = (46.3, 511.5)[i]
    line(ex - 1.2, 207.5, ex + 1.2, 207.5, 0.7, GREY)
    P.print(
        "printed_lines",
        r2(ex - 1.2, 266.2, ex + 1.2, 268.6),
        "TP",
        points=[r2(ex - 1.2, 267.4, ex + 1.2, 267.4), r2(ex, 266.2, ex, 268.6)],
        line_mm=0.7,
        color=GREY,
    )
    x0 = (52.2, 371.0)[i]
    for c in range(4):
        x = x0 + 34.83 * c
        tag("A\\ DEL", x - 0.1 + 0.2 * i, 201.1, x + 13.4, 204.2)
        tag("B/ EJECT", x + 14.3, 270.5, x + 30.3, 273.6)
        tag(("A\\ SET", "A\\ 1\\2x", "A\\ x2", "A\\ ACTV/RLP")[c], x, 236.6, x + (18.2 if c == 3 else 13.4), 239.6)
        tag("B/ CYCL", x + (19.1 if c == 3 else 16.8), 235.5, x + (30.2), 238.5)
        for r in range(2):
            on, y, k = f"{s}.pad{r * 4 + c + 1}", (205.0, 240.0)[r], dict(color="#1c2a33", level=2.0)
            n = (str(c + 1), ("1", "2", "4", "8")[c])[r]
            if r == 0:
                P.text(f"A\\ CUE {n}", r2(x + 2.6, y + 2.9, x + 14.6, y + 4.7), "TP", on=on, **k)
            else:
                P.text("A\\", r2(x + 2.6, y + 3.0, x + 5.4, y + 4.9), "TP", on=on, **k)
                P.text(n, r2(x + 11.6, y + 3.0, x + 12.9, y + 4.9), "TP", on=on, **k)
                P.print(
                    "printed_lines",
                    r2(x + 6.2, y + 2.9, x + 10.7, y + 4.9),
                    "TP",
                    on=on,
                    line_mm=0.28,
                    points=[
                        r2(x + 7.0, y + 3.1, x + 9.0, y + 3.1),
                        r2(x + 6.3, y + 3.5, x + 6.3, y + 4.3),
                        r2(x + 6.9, y + 4.8, x + 7.6, y + 4.8),
                        r2(x + 8.4, y + 4.8, x + 10.0, y + 4.8),
                        r2(x + 10.6, y + 3.5, x + 10.6, y + 4.3),
                    ],
                    note="loop sign: a flat oval of two bent arrows",
                    **k,
                )
            P.text(f"B/ S{c + 1}", r2(x + 17.8, y + 26.0, x + 24.5, y + 28.0), "TP", on=on, **k)
            if r == 0:
                P.print(
                    "printed_icon",
                    r2(x + 25.5, y + 26.2, x + 27.0, y + 27.9),
                    "TP",
                    icon="play",
                    outline=[r2(x + 25.5, y + 26.2), r2(x + 27.0, y + 27.05), r2(x + 25.5, y + 27.9)],
                    on=on,
                    **k,
                )
            else:
                P.print(
                    "printed_icon",
                    r2(x + 25.4, y + 25.9, x + 27.1, y + 27.7),
                    "TP",
                    icon="stop",
                    outline=[r2(x + 25.4, y + 25.9), r2(x + 27.1, y + 25.9), r2(x + 27.1, y + 27.7), r2(x + 25.4, y + 27.7)],
                    on=on,
                    **k,
                )
    for x, t in zip(((74.05, 104.6, 135.2, 165.7), (392.0, 422.6, 453.1, 483.7))[i], ("OFF", "RANGE", "<|", "CENSOR")):
        tag(t, x - 6.75, 301.9, x + 6.75, 305.0)
# walls
say("MIC", 232.4, 27.65, 1.9, 3.8, "FR", face="front")
say("LEVEL", 248.8, 27.65, 1.9, 6.8, "FR", face="front")
wall = lambda x0, z0, x1, z1, src, face, mm=0.35: P.print(
    "printed_line",
    r2(
        min(x0, x1) - (mm / 2 if x0 == x1 else 0),
        z0 - (mm / 2 if z0 == z1 else 0),
        max(x0, x1) + (mm / 2 if x0 == x1 else 0),
        z1 + (mm / 2 if z0 == z1 else 0),
    ),
    src,
    face=face,
    points=[r2(x0, z0), r2(x1, z1)],
    line_mm=mm,
    color="#6f7276",
)
wall(235.6, 27.7, 244.0, 27.7, "FR", "front")
wall(248.9, 23.3, 248.9, 26.3, "FR", "front")
wall(313.3, 17.1, 320.2, 17.1, "FR", "front")
say("0", 244.8, 10.1, 1.3, 1.0, "FR", face="front")
say("10", 252.7, 10.1, 1.3, 1.5, "FR", face="front")
P.print(
    "printed_dots",
    [244.9, 11.0, 252.7, 11.8],
    "FR",
    face="front",
    points=[[245.3, 11.4], [252.3, 11.4]],
    dot_mm=0.8,
    color="#6f7276",
    note="end marks of the LEVEL knob",
)
P.print(
    "printed_icon",
    [306.7, 24.0, 312.6, 29.8],
    "FR",
    icon="headphones, drawn as an outline",
    outlines=phones_sign(309.65, 26.9, 2.9, 1),
    line_mm=0.3,
    face="front",
    color="#7d8085",
)
P.brand([259.3, 21.7, 299.2, 27.9], "FR", "maker logo", face="front")
wall(259.4, 18.1, 299.2, 18.1, "FR", "front")
P.brand([259.3, 6.8, 299.2, 16.2], "FR", "software partner logo", face="front")
say("MASTER UNBALANCED", 296.2, 30.4, 2.0, 27.2, "BA", face="rear")
say("R", 303.1, 24.9, 2.0, 1.6, "BA", face="rear")
say("L", 289.2, 24.9, 2.0, 1.3, "BA", face="rear")
say("USB", 267.0, 22.8, 2.0, 4.8, "BA", face="rear")
ce = lambda x, m: P.print(
    "printed_path",
    [x - 2.3, 21.8, x + 2.3, 26.4],
    "BA",
    face="rear",
    points=[[round(2 * x - q[0], 2), q[1]] for q in arc_pts(x + 1.4, 24.1, 1.95, 95, 265)],
    line_mm=0.65,
    color="#6f7276",
    note=m,
)
ce(317.0, "C of the CE sign")
ce(313.0, "E of the CE sign")
P.print(
    "printed_line",
    [312.6, 23.8, 314.5, 24.4],
    "BA",
    face="rear",
    points=[[312.6, 24.1], [314.5, 24.1]],
    line_mm=0.6,
    color="#6f7276",
    note="middle stroke of the E",
)
P.print(
    "printed_lines",
    [311.3, 12.8, 319.2, 20.7],
    "BA",
    face="rear",
    line_mm=0.3,
    color="#6f7276",
    note="crossed-out bin",
    points=[
        [311.4, 20.5, 319.0, 13.0],
        [319.0, 20.5, 311.4, 13.0],
        [312.9, 19.6, 317.6, 19.6],
        [313.2, 19.4, 313.8, 14.0],
        [317.4, 19.4, 316.8, 14.0],
        [313.8, 14.0, 316.8, 14.0],
    ],
)
P.print(
    "printed_icon",
    [311.9, 9.7, 318.8, 11.4],
    "BA",
    icon="solid bar under the bin",
    face="rear",
    outline=[[311.9, 9.7], [318.8, 9.7], [318.8, 11.4], [311.9, 11.4]],
    color="#6f7276",
)
P.brand([214.0, 21.3, 258.6, 29.8], "BA", "model logo (older lettering in the maker photo)", face="rear")
P.brand([324.2, 28.1, 345.5, 31.5], "BA", "maker logo", face="rear")
wall(324.2, 26.3, 345.5, 26.3, "BA", "rear")
P.brand([324.2, 20.2, 345.5, 25.3], "BA", "software partner logo", face="rear")
P.brand([225.8, 9.0, 257.6, 17.8], "BA", "three lines of small print: web address, place of assembly, design", face="rear")

# ---- proof and words ----------------------------------------------------------------------------------------------------------
if "within_half_mm" in open(f"{P.raw}/work/flat.json").read():
    P.flat_file("TP", "work/flat.json")
# how to get from the maker's original to the picture each camera fits
RECIPE = {
    "FR": "THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE lens-free_234969_Reloop_FR.png (3307 x 3307 px), NOT THE ORIGINAL AT THE URL (2953 x 2953 px). Make it from the original (do not scale it): make a new picture of 3307 x 3307 px. For each of its pixels (u, v) take the original at x = cx + (u - cu) * g, y = cy + (v - cv) * g, with g = 1 + k1 * r2 + k2 * r2 * r2, r2 = ((u - cu)^2 + (v - cv)^2) / 2953^2, cu = 1653.5, cv = 1653.5, cx = 1470.556467, cy = 1787.445706, k1 = 0.0944910882, k2 = 0.0441332149. Pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. The formula runs from the corrected pixel to the original pixel, so nothing has to be inverted. There is no separate padding step: the new frame is 354 px wider and 354 px higher than the original, and the lens centre (cx, cy) of the original comes to lie in its middle (cu, cv). Focal length 5100.8 px and centre (1653.5, 1653.5) count in the corrected picture; no scaling, no turning, no homography.",
    "BA": "THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE lens-free_234969_Reloop_BA.png (3307 x 3307 px), NOT THE ORIGINAL AT THE URL (2953 x 2953 px). Make it from the original (do not scale it): make a new picture of 3307 x 3307 px. For each of its pixels (u, v) take the original at x = cx + (u - cu) * g, y = cy + (v - cv) * g, with g = 1 + k1 * r2 + k2 * r2 * r2, r2 = ((u - cu)^2 + (v - cv)^2) / 2953^2, cu = 1653.5, cv = 1653.5, cx = 1330.940471, cy = 1867.950758, k1 = 0.1110925249, k2 = 0.0906608578. Pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. The formula runs from the corrected pixel to the original pixel, so nothing has to be inverted. There is no separate padding step: the new frame is 354 px wider and 354 px higher than the original, and the lens centre (cx, cy) of the original comes to lie in its middle (cu, cv). Focal length 4983.6 px and centre (1653.5, 1653.5) count in the corrected picture; no scaling, no turning, no homography.",
    "PP": "THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE lens-free_234969_Reloop_PP.png (2645 x 2645 px), NOT THE ORIGINAL AT THE URL (2362 x 2362 px). Make it from the original (do not scale it): make a new picture of 2645 x 2645 px. For each of its pixels (u, v) take the original at x = cx + (u - cu) * g, y = cy + (v - cv) * g, with g = 1 + k1 * r2 + k2 * r2 * r2, r2 = ((u - cu)^2 + (v - cv)^2) / 2362^2, cu = 1322.5, cv = 1322.5, cx = 1177.750995, cy = 1232.352002, k1 = 0.0811769489, k2 = 0.1114488233. Pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. The formula runs from the corrected pixel to the original pixel, so nothing has to be inverted. There is no separate padding step: the new frame is 283 px wider and 283 px higher than the original, and the lens centre (cx, cy) of the original comes to lie in its middle (cu, cv). Focal length 4251.2 px and centre (1322.5, 1322.5) count in the corrected picture; no scaling, no turning, no homography.",
    "AB1": "THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE lens-free_234969_Reloop_AB1.png (3307 x 3307 px), NOT THE ORIGINAL AT THE URL (2953 x 2953 px). Make it from the original (do not scale it): make a new picture of 3307 x 3307 px. For each of its pixels (u, v) take the original at x = cx + (u - cu) * g, y = cy + (v - cv) * g, with g = 1 + k1 * r2 + k2 * r2 * r2, r2 = ((u - cu)^2 + (v - cv)^2) / 2953^2, cu = 1653.5, cv = 1653.5, cx = 1171.898293, cy = 1334.866205, k1 = -0.1570903435, k2 = 0.2944439170. Pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. The formula runs from the corrected pixel to the original pixel, so nothing has to be inverted. There is no separate padding step: the new frame is 354 px wider and 354 px higher than the original, and the lens centre (cx, cy) of the original comes to lie in its middle (cu, cv). Focal length 2689.7 px and centre (1653.5, 1653.5) count in the corrected picture; no scaling, no turning, no homography.",
    "AB2": "THIS CAMERA FITS ONLY THE LENS-CORRECTED PICTURE lens-free_234969_Reloop_AB2.png (3307 x 3307 px), NOT THE ORIGINAL AT THE URL (2953 x 2953 px). Make it from the original (do not scale it): make a new picture of 3307 x 3307 px. For each of its pixels (u, v) take the original at x = cx + (u - cu) * g, y = cy + (v - cv) * g, with g = 1 + k1 * r2 + k2 * r2 * r2, r2 = ((u - cu)^2 + (v - cv)^2) / 2953^2, cu = 1653.5, cv = 1653.5, cx = 1450.973678, cy = 1913.851334, k1 = 0.0987542137, k2 = 0.0551068087. Pixel centres at whole numbers counted from 0, cubic interpolation, white outside the original. The formula runs from the corrected pixel to the original pixel, so nothing has to be inverted. There is no separate padding step: the new frame is 354 px wider and 354 px higher than the original, and the lens centre (cx, cy) of the original comes to lie in its middle (cu, cv). Focal length 5279.3 px and centre (1653.5, 1653.5) count in the corrected picture; no scaling, no turning, no homography.",
}
LIMIT = dict(
    PP=" LIMIT: no mark lies within 160 mm of the two rear corners, and marks at the far left end are off by 0.7 mm; do not measure the rear or left edge of the case with this camera (the case drawn from the other pictures lies up to 2.0 mm off there)."
)
for k in ("FR", "AB2", "PP", "BA", "AB1"):
    P.camera_file(k, f"work/cam/{k}.json", name=f"{k} (lens bend taken out)", note=RECIPE[k] + LIMIT.get(k, ""))
P.gaps = [
    "Underside: no picture found (looked at maker page and guides, Thomann, eBay, Reverb, Yahoo Auctions Japan, marktplaats, bonedo, djworx, Digital DJ Tips, DJ shops). eBay item 147190896047 has 14 pictures but the page refuses our tool. Feet, bottom screws and the rating plate are therefore estimates or missing.",
    "Left and right end, straight on: no picture. Their profile comes from a desk-level front photo of the sister unit Beatmix 2 MK2 and from the outline in three cameras.",
    "Inside, circuit boards, service manual, exploded view: nothing found.",
    "Drawing with sizes: none; the guide has photos only. All places come from photos, one scale factor from the published 558 x 317 mm.",
    "The published height of 41 mm does not say what it covers; it fits desk to jog plate. Knobs, fader caps and crossfader stand higher (about 53 mm in all).",
    "The rear print differs: the maker photo shows an older model logo, a used unit at Long & McQuade seems to show the newer one.",
    "Spare parts: audiolights.gr lists the key set (SYNC, CUP, CUE, PLAY); the site refuses our tool, so there is no part number or picture for single pieces.",
    "All five cameras fit ONLY lens-corrected copies (lens-free_234969_Reloop_FR, AB2, PP, BA, AB1 .png), not the maker's originals at the URLs: a build laid over an original is far off. The copies are not in this folder (they are the maker's pictures); each camera's note in references.json gives the exact formula and numbers to make its copy from the original.",
    "Case corners, build against the corrected pictures: along the rim the typical gap is 0.8 mm or less in BA, FR and AB2; in PP it is 1.6 mm (at most 2.0) at the rear right corner, where that camera has no marks. The far edges in BA, FR and AB2 would fit best with the outer edge of the rim near 32.2 mm above the desk instead of 32.8; the measured value and its tolerance of 0.4 were left as they are.",
    "Case, lower front corners: the undercut wall below the rim is about 3 mm too full there in PP, while FR and BA show it about 1.5 mm too slim lower down. Its two edge profiles come from the ends and from the middle of the front; the true corner is one smooth rounded surface between them. Model it by eye from PP, FR and BA, not from the solids.",
    "Year: the maker page gives none; 2015 rests on the date of the guide file.",
]
P.brief = dict(
    summary="Wide, flat black 4-channel controller: two bare aluminium jog plates in leaning black rims with 28 finger scoops, 16 glowing pads, keys as light frames round black tops, slim knobs with a long white line, and a deeper middle pod that carries the sockets.",
    start_from="pioneer-dj-ddj-sb3 for the general build; the Beatmix 2 MK2 shares every small piece and the case style of this unit. BEFORE YOU LAY A BUILD OVER A PICTURE: the five cameras in references.json fit only lens-corrected copies of the maker's photos, not the originals at the URLs. Make each copy first with the formula in that camera's note (new pixel to original pixel, wider white frame, no scaling), then use its focal length, centre and position on that copy.",
    new_shapes=[
        "shell undercut all round with proud corners and a bow on the front wall",
        "jog rim with 28 dished scoops on a cone",
        "pyramid keys with a light frame",
        "saddle pitch cap",
        "upright slab fader caps with a white line over the top and down the ends",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops the deck. SHIFT + PLAY: censor.",
    "CUE: jumps to the cue point; CUP: cue, starts on release.",
    "SYNC: matches the tempo. SHIFT + SYNC: off.",
    "PAD MODE A or B chooses hot cues and loops (blue) or sampler (red); both together: split.",
    "DECK 3 / DECK 4: the left or right deck controls deck 3 or 4.",
    "Load keys 1 to 4: load the chosen track. SHIFT: fader start.",
    "The jog plate reacts to touch; outside it bends the pitch. SHIFT + jog: skip.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
