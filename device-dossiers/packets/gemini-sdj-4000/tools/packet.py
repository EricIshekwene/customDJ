"""Gemini SDJ-4000 packet. Run: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder, see sources.json)
x = 0 left end, y = 0 rear edge, 430 front edge, z = 0 desk. The manual draws the rear console square-on: yp() turns its y into plan.
"""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "gemini-sdj-4000"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
M = "manual/SDJ-4000_MANUAL.pdf"
P.source(
    "MAN", M, page=3, title="Manual p.3: top view and rear elevation, picture of 2256 px = 3.247 px per mm", tag="drw", tol=0.2
)
P.source("MANF", M, page=4, title="Manual p.3 to 5: what each numbered control does")
P.source(
    "SPEC", url="https://geminisound.com/products/sdj-4000", title="Maker product page: 665 x 436 x 111 mm, 13.27 lb", kind="page"
)
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/gemini-dj-sdj-4000-test/",
    title="Bonedo review of a real unit with photos of every side",
    kind="page",
)
SH = "shopify_gemini-sound-sdj-4000-dj-media-players-747705005892-"
for k, f, t in (
    ("TOP", "com_SDJ-4000-2.jpg", "Maker picture from straight above, lit, 1000 px"),
    ("HERO", "com_SDJ-4000-1.jpg", "Maker picture from the front, 1000 px"),
    ("HERO2", "com_SDJ-4000.jpg", "Maker picture from the other side, 1000 px"),
    ("LEFT", "com_SDJ-4000-3.jpg", "Maker picture of the left end, 1000 px"),
    ("REAR", "com_SDJ-4000-4.jpg", "Maker picture of the rear, 1000 px"),
    ("RIGHT", SH + "30064049750127.jpg", "Maker picture of the right end, 800 px"),
    ("FRONT", SH + "30064050667631.jpg", "Maker picture of the front, 800 px"),
    ("VDJ", "virtualdj_SDJ4000.png", "VirtualDJ hardware page: top with numbered dots, 1600 px"),
    ("CJOG", "co_sdj-4000-jog-wheel-djs_1.jpg", "Maker close-up: left jog, lit"),
    ("CKNOB", "co_sdj-4000-knobs_1.jpg", "Maker close-up: mixer, lit"),
    ("CDECK", "co_sdj-4000-left-button-close-up-angle-djs.jpg", "Maker close-up: left deck, pads and front corner, lit"),
    ("CMIC", "co_sdj-4000-top-side-djs.jpg", "Maker close-up: microphone section, one USB cover open"),
):
    P.source(k, f, title=t)
B = lambda n: f"bonedo_{n}_Gemini_DJ_SDJ-4000.jpg"
for k, n, t in (
    ("RV_TOP", "04", "from above, with cables"),
    ("RV_HIGH", "05", "high front view"),
    ("RV_ANGLE", "06", "from the front left"),
    ("RV_REAR", "07", "rear with all sockets"),
    ("RV_UNDER", "08", "whole underside"),
    ("RV_MIX", "12", "faders, crossfader, transport keys close up"),
    ("RV_EQ", "13", "mixer knobs, meters, pitch fader close up"),
    ("RV_JOG", "14", "jog, scrub strip and pitch fader close up"),
    ("RV_PADS", "24", "pads lit in the dark"),
    ("RV_SCREEN", "27", "screen on"),
    ("RV_NAV", "33", "browse knob, browse keys and FX knobs close up"),
    ("RV_MIC", "34", "USB covers, microphone and master knobs, master meter close up"),
    ("RV_LIT", "36", "lit, high front view"),
):
    P.source(k, B(n), title="Review photo of a real unit: " + t + ", 2032 px")
m = lambda v, how="", tol=0.2: drw(v, "MAN", how or "plan", tol)
four = lambda v, how, tol=0.3, src="RV_ANGLE+RV_HIGH": photo(v, src, how, tol)
und = lambda v, how, tol=0.8: photo(v, "RV_UNDER", how, tol)
# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(665.0, "SPEC", "width; the drawing is scaled with it"), m(
    430.0, "rear lip to front wall; the drawing is true to scale (jog circles round to 0.04 %)", 2
)
BEND, LEAN = four(
    131.4, "line where the console starts; fitted on six solved photos", 0.9, "RV_HIGH+RV_ANGLE+RV_TOP+RV_NAV+RV_MIC+RV_LIT"
), four(10.03, "lean of the console, fitted on six solved photos", 0.14, "RV_HIGH+RV_ANGLE+RV_TOP+RV_NAV+RV_MIC+RV_LIT")
DECK = m(71.0, "level of the flat deck: top edge of the rear elevation 93.3 less the rise of the console", 0.5)
SN, CS = math.sin(math.radians(float(LEAN))), math.cos(math.radians(float(LEAN)))
yp = lambda y: round(float(y) if y > 131.4 else 131.4 - (131.4 - float(y)) * CS, 2)
H = round(71.0 + 131.4 * math.tan(math.radians(float(LEAN))), 2)
FOOT = m(31.9, "underside of the case", 0.3)
P.slope(
    [(0.0, H), (131.4, 71.0), (430.0, 71.0)],
    "MAN+RV_HIGH+RV_ANGLE",
    note="flat deck, console rises toward the rear by 10.03 degrees; the top face itself ends at y 6.2, z 93.3",
    tol=0.5,
)
zt = lambda y: 71.0 + max(0, 131.4 - y) * SN / CS
P.identity = dict(
    brand="Gemini",
    model="SDJ-4000",
    maker="Gemini Sound (Innovative Concepts and Design)",
    category="all-in-one",
    decks=2,
    mixer_channels=4,
    status="shown on the maker page when read (December 2026)",
    naming='Show as "in the style of a 4-channel all-in-one DJ system"; never as the maker\'s product.',
    colours=["black"],
)
SIDE = [
    [0.7, 53.0],
    [0.3, 56.0],
    [0.9, 59.4],
    [3.6, 90.9],
    [6.2, 93.2],
    [131.4, 71.0],
    [427.0, 71.0],
    [430.0, 68.6],
    [430.0, 37.0],
    [128.7, 38.0],
    [16.4, 54.4],
]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m(8.2, "front corners; the rear corners are square", 0.5),
    published=dict(
        width_mm=pub(665, "SPEC"),
        depth_mm=pub(436, "SPEC", "6 mm more than every drawing and photo gives (430)"),
        height_mm=pub(111, "SPEC", "desk to the top of the rear knobs"),
        weight_kg=pub(6.02, "SPEC", "13.27 lb"),
    ),
    measured=dict(
        deck_above_desk_mm=DECK,
        console_lean_deg=LEAN,
        console_starts_y=BEND,
        rear_top_edge_z=m(93.33, "rear elevation"),
        rear_top_edge_y=m(6.2, "line 3.9 on the leaning face"),
        overall_height_mm=m(111.2, "top of the rear knobs in the rear elevation"),
        rear_lip_underside_z=m(52.98, "rear elevation"),
        case_underside_z=FOOT,
        side_wall_draft_mm=m(1.1, "each side leans in from 53 to 91", 0.3),
        lowest_box_z=m(6.93, "rear elevation"),
    ),
    feet=dict(count=4, dia_mm=60.0, centres_mm=[[42.8, 57.5], [622.5, 57.5], [42.8, 385.4], [622.5, 385.4]]),
    engine=dict(
        body_color="#18181a",
        face_color="#18181a",
        top_color="#1c1c1f",
        legend_color="#e6e6e8",
        legend_dim_color="#c9c9cc",
        top_roughness=0.55,
        top_metalness=0.0,
        profile_yz=[[a, b] for a, b in SIDE],
        modules=[
            dict(id="deck_left", x=[3.2, 228.4], finish="mirror gloss black plate"),
            dict(id="mixer", x=[228.6, 436.4], finish="fine grained matt"),
            dict(id="deck_right", x=[436.6, 661.8], finish="mirror gloss black plate"),
        ],
        seams=[dict(x=228.5, y0=134, y1=427), dict(x=436.5, y0=134, y1=427)],
    ),
)
P.materials = [
    dict(
        part="upper case: console, mixer and walls",
        material="moulded plastic (est)",
        finish="fine leather-like grain, matt black",
        color="#1c1c1f",
        src="RV_NAV",
    ),
    dict(part="two deck plates", material="plastic (est)", finish="mirror gloss black, no grain", color="#08080a", src="RV_EQ"),
    dict(part="screen plate", material="plastic or glass (est)", finish="gloss black", color="#0a0a0c", src="RV_SCREEN"),
    dict(
        part="lower case",
        material="moulded plastic (est)",
        finish="fine grained dark grey-black",
        color="#242529",
        src="RV_UNDER",
    ),
    dict(part="feet", material="chrome plated", finish="mirror, brushed ring at the foot", color="#c8cacc", src="LEFT"),
]
P.specs = dict(power="100-240 V, 50/60 Hz, 70 W (label on the underside)", screen="7-inch colour screen", weight_kg=6.02)
P.io = [
    dict(panel="rear", what="AC IN and POWER switch", count=1),
    dict(panel="rear", what="LINK (RJ45)", count=1),
    dict(panel="rear", what="MIDI (USB type B)", count=1),
    dict(panel="rear", what="MASTER OUTPUT XLR", count=2),
    dict(panel="rear", what="MASTER and BOOTH OUTPUT RCA pairs", count=2),
    dict(panel="rear", what="PHONO/LINE inputs CH1 to CH4, RCA pairs", count=4),
    dict(panel="rear", what="ground post", count=2),
    dict(panel="rear", what="PHONO/LINE switch", count=2),
    dict(panel="rear", what="MIC2 combo", count=1),
    dict(panel="rear", what="MIC1 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm and 6.35 mm", count=2),
    dict(panel="top", what="USB type A under a cover", count=2),
]
P.check("overall height: highest line of the rear elevation", 111.2, 111, "SPEC", 0.5)
P.check(
    "overall depth: rear lip to front wall (published size is 6 mm more; no drawing or photo shows where)", D, 436, "SPEC", 1.5
)
P.check("RCA pair pitch in the rear elevation against the usual 14 mm", 14.0, 14.0, "MAN", 0.5)
P.check("visible screen diagonal against 7 inch", math.hypot(153.93, 85.71), 177.8, "MAN", 1.5)
P.check("distance of the feet: photo from below against the end pictures", 327.9, 326.7, "RV_UNDER", 1.0)
R_ = lambda *k: [((a, b)) for a, b in k]
CASE, GLOSS = "#1c1c1f", "#08080a"
# ---- case pieces -----------------------------------------------------------------------------------------------------------
P.part(
    "case_upper",
    "Upper case: console, mixer field and outer walls",
    "chassis",
    dict(w=W, d=D, h=round(93.2 - 37, 1)),
    dims=dict(
        front_corner_r=m(8.2, "front corners", 0.5),
        front_top_chamfer=m(3.0, "from y 427 to the wall, 2.5 high", 0.3),
        rear_top_chamfer=m(2.5, "90.86 to 93.33", 0.3),
        side_top_chamfer=m(3.2, "inner line from the wall", 0.3),
        side_draft=m(1.1, "lean of each side wall", 0.3),
        rear_lip_h=m(6.4, "band 52.98 to 59.39, set out by about 0.5"),
        wall_thickness=est(2.5, "usual moulded wall, not seen", 1),
        pocket_w=658.6,
        pocket_d=est(420.6, "the top face is drawn as a piece of its own only so that every opening and print has a face", 1),
        pocket_depth=2.0,
        pocket_y0=6.3,
    ),
    profile=dict(side=SIDE, base="desk", c="drw", src="MAN", tol=0.6),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour=CASE,
    finish="fine leather-like grain, matt",
    refs=R_(
        ("MAN", "plan and rear elevation"),
        ("RIGHT", "side outline and the seam to the lower case"),
        ("RV_ANGLE", "walls and front corner"),
        ("RV_NAV", "grain close up"),
    ),
    detail=[
        "Side outline: flat deck, 10 degree console, chamfered edges, rear wall leaning 5 degrees and a small lip at its foot.",
        "The seam to the lower case runs level along the front (z 37) and half the side, then climbs to the lip at the rear.",
        "Front corners round (8.2), rear corners square.",
    ],
    build=[
        "Extrude the side outline over 665 mm, lean the end walls in 1.1 mm, round the two front corners 8.2 mm, chamfer the top edge 3 mm.",
        "Hollow, wall 2.5 mm.",
        "Cut every opening from assembly.json right through the case; the round one under NAVIGATE (46.2 mm) must be open 4.6 mm deep, or the lit ring in it is hidden.",
    ],
    unknown=["inside, ribs and screw posts"],
)
P.part(
    "top_cover",
    "Top cover face of the upper case (moulded in one with it)",
    "plate",
    dict(w=658.6, d=m(420.6, "inner lines of the top edges", 0.5), h=2.0, corner_r=m(6.0, "inner line of the front corners", 1)),
    look=dict(type="plate"),
    material="moulded plastic (est)",
    colour=CASE,
    finish="fine leather-like grain, matt",
    refs=R_(("MAN", "all openings and printing"), ("RV_MIC", "grain and print close up"), ("TOP", "whole face")),
    detail=[
        "Not a separate sheet on the unit: console and mixer are one moulding with the walls.",
        "A shallow V-shaped groove runs from the screen plate round the two LINE keys (points in the prints list).",
    ],
    build=["Join it to case_upper."],
)
DX = 431.8
DP = [[3.2, 120.2], [217.5, 124.0], [228.4, 134.2], [228.4, 426.6], [9.0, 426.6], [5.0, 425.0], [3.2, 421.0]]
for s, nm in ((0, "left"), (1, "right")):
    q = [[round(665 - a if s else a, 2), yp(b)] for a, b in DP]
    cx, cy = (437.0 + 661.8) / 2 if s else 115.8, (yp(120.2) + 426.6) / 2
    P.part(
        f"deck_plate_{nm}",
        f"Gloss deck cover plate, {nm}",
        "plate",
        dict(
            w=m(225.2, "x 3.2 to 228.4"),
            d=m(306.4, "y 120.2 to 426.6 on the face", 0.3),
            h=est(1.5, "thin sheet let into the case, edge not seen", 0.7),
            corner_r=m(4.0, "front outer corner", 1),
        ),
        dims=dict(
            rear_edge_rise_over_width=m(3.8, "the rear edge runs from y 120.2 at the outer end to 124.0"),
            cut_corner=m(10.5, "corner beside the mixer cut at about 45 degrees", 0.5),
            above_case=est(0.1, "looks flush in every photo", 0.3),
        ),
        profile=dict(
            kind="xy",
            xy=[[round(a - cx, 2), round(b - cy, 2)] for a, b in q],
            what="true outline in plan about the middle of the plate; it bends with the top face at y 131.4",
            base="its underside",
            c="drw",
            src="MAN",
            tol=0.3,
        ),
        look=dict(type="plate"),
        material="plastic (est)",
        colour=GLOSS,
        finish="mirror gloss black",
        refs=R_(
            ("MAN", "outline"),
            ("RV_EQ", "gloss against the grain of the mixer"),
            ("RV_JOG", "plate with the jog"),
            ("CJOG", "gloss, lit"),
        ),
        detail=["Its rear strip, about 11 mm, lies on the leaning console: the plate has the same bend as the case."],
        build=["Flat plate from the outline, bent along y 131.4.", "Cut the openings from assembly.json."],
    )
SK = "taper of the box sides, seen from below"


def slots(cols, y0, y1, n, z):
    out = []
    for c in cols:
        for i in range(n):
            y = y0 + (y1 - y0) * i / (n - 1)
            out.append(
                [
                    [c - 11.25 + 0.9, y - 1.15],
                    [c + 11.25 - 0.9, y - 1.15],
                    [c + 11.25, y],
                    [c + 11.25 - 0.9, y + 1.15],
                    [c - 11.25 + 0.9, y + 1.15],
                    [c - 11.25, y],
                ]
            )
    return [[[round(a - 332.5, 2), round(b - 230, 2)] for a, b in q] for q in out]


VA = slots([402.9 + 30 * i for i in range(3)], 105.1, 149.8, 10, 0) + slots(
    [82.0 + 30.1 * i for i in range(6)] + [432.5 + 30.1 * i for i in range(6)], 189.5, 260.0, 15, 0
)
VB = slots([137.6 + 30 * i for i in range(5)] + [407.6 + 30 * i for i in range(5)], 305.2, 374.7, 15, 0)
low = lambda y: round(y - 230, 2)
VENTS = (
    []
)  # each field: a pocket in the solid tray and a 2.5 mm wall with the slots in it, so that every slot opens into a dark hollow
for V, n, zz in ((VA[:30], 1, 0), (VA[30:], 2, 0), (VB, 2, 11.1)):
    k = len(V) // n
    for F in (V[i * k : (i + 1) * k] for i in range(n)):
        a0, a1, b0, b1 = (
            min(q[0] for o in F for q in o) - 3,
            max(q[0] for o in F for q in o) + 3,
            min(q[1] for o in F for q in o) - 3,
            max(q[1] for o in F for q in o) + 3,
        )
        VENTS += [
            dict(
                box=[round(a1 - a0, 2), round(b1 - b0, 2), 9],
                at=[round((a0 + a1) / 2, 2), round((b0 + b1) / 2, 2), zz - 1],
                cut=True,
            ),
            dict(xy=[[a0, b0], [a1, b0], [a1, b1], [a0, b1]], holes=F, h=2.5, at=[0, 0, zz]),
        ]
P.part(
    "case_lower",
    "Lower case with its two stepped boxes",
    "panel",
    dict(w=m(664.6, "width at the seam", 0.5), d=und(413.0, "y 16.4 at the lip to 429.5", 1), h=m(47.5, "6.93 to 54.4")),
    dims=dict(
        underside_z=FOOT,
        underside_chamfer=m(3.1, "z 31.9 to 34.97"),
        rear_edge_y=und(27.7, "underside starts here, the wall slopes up to y 17 under the lip"),
        rear_box_bottom_z=m(6.93, "lowest line"),
        rear_box_x0=und(63.0, SK),
        rear_box_x1=und(602.2, SK),
        rear_box_foot_x0=und(42.3, "foot of its sloped side"),
        rear_box_foot_x1=und(622.7, "foot of its sloped side"),
        rear_box_front_y=und(272.4, "edge of the flat bottom"),
        rear_box_front_foot_y=und(292.9, "foot of the front slope"),
        rear_box_narrow_x0=m(74.9, "box at the socket panel", 0.5),
        rear_box_narrow_x1=m(589.9, "box at the socket panel", 0.5),
        front_box_bottom_z=und(18.0, "where its flat meets the slope of the rear box", 1.5),
        front_box_x0=und(110.3, SK),
        front_box_x1=und(554.6, SK),
        front_box_foot_x0=und(81.0, "foot"),
        front_box_foot_x1=und(584.0, "foot"),
        front_box_front_y=und(389.6, "edge of the flat bottom"),
        front_box_front_foot_y=und(418.7, "foot of the front slope"),
        vent_slot_w=und(22.5, "one slot", 0.4),
        vent_slot_d=und(2.3, "one slot, round ends", 0.4),
        vent_column_pitch=und(30.0, "column to column", 0.2),
        vent_row_pitch=und(5.0, "row to row", 0.1),
        vent_slots=und(360, "3 x 10, 12 x 15 and 10 x 15 slots counted", 0),
        socket_panel_x0=m(83.05, "recess"),
        socket_panel_x1=m(582.0, "recess"),
        socket_panel_z0=m(11.28, "recess"),
        socket_panel_z1=m(47.69, "recess"),
        socket_panel_corner_r=m(2.5, "recess", 0.5),
        socket_panel_y=photo(
            39.3, "RV_REAR+RV_UNDER", "panel lies this far inside the rear edge; 37 to 41 by two solved photos", 2
        ),
        wall_thickness=est(2.5, "not seen", 1),
        screw_hole_dia=und(6.5, "sunk holes", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [low(16.6), 47.4],
                    [low(17.2), 45.4],
                    [low(27.7), 25.0],
                    [low(426.5), 25.0],
                    [low(429.5), 28.0],
                    [low(429.5), 30.0],
                    [low(128.7), 31.0],
                ],
                w=664.4,
            ),
            dict(inset=[[20.6, 0], [0, 25.2]], w=580.4, d=222.0, r=2, at=[0, low(181.9), 0]),
            dict(box=[515.0, 51.0, 40.8], r=1, at=[-0.1, low(65.95), 0]),
            dict(inset=[[29.2, 11.1], [0, 25.2]], w=503.0, d=170, r=2, at=[0, low(333.7), 0]),
            dict(box=[498.95, 40, 36.4], r=2.5, at=[0, low(19.4), 4.35], cut=True),
            *VENTS,
        ],
        base="z 6.93, the lowest face",
        c="photo",
        src="RV_UNDER",
        tol=1.5,
    ),
    look=dict(type="panel"),
    material="moulded plastic (est)",
    colour="#242529",
    finish="fine grain, satin",
    refs=R_(
        ("RV_UNDER", "whole underside"),
        ("RIGHT", "side outline of the boxes"),
        ("FRONT", "boxes under the front"),
        ("MAN", "rear elevation"),
        ("RV_REAR", "socket recess"),
    ),
    detail=[
        "Rear box: bottom 7 mm above the desk, all four sides slope; at the socket panel it is narrower because the round rear feet stand beside it.",
        "Front box: 11 mm shallower, with a 28 mm wide bevel at the front and sloped sides.",
        "Vents: one field of 3 x 10 slots at the rear right as seen from below-left, two of 6 x 15, two of 5 x 15.",
        "About 30 deep screw holes, black self-tapping screws inside.",
        "Black label with maker name, warnings and bar code in the middle (blank zone in our model).",
    ],
    build=[
        "Build the tray from its side outline, add the two boxes as sloped blocks, round all edges 1 to 2 mm, hollow it.",
        "Cut the vents and the socket recess.",
    ],
    unknown=["how far the narrow rear part of the box reaches forward: the feet hide it", "inside"],
)
P.part(
    "label_under",
    "Rating label",
    "label",
    dict(w=und(100.2, "x 281.7 to 382.0"), d=und(58.0, "y 190.4 to 248.6"), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    material="sticker",
    colour="#0d0d0e",
    finish="satin black, white print and one yellow warning sign",
    refs=R_(("RV_UNDER", "readable"), ("REVIEW", "page")),
    detail=["Text in our model: neutral, no maker name."],
    build=["Thin plane on the rear box."],
)
P.part(
    "foot",
    "Chrome foot with rubber pad",
    "foot",
    dict(dia=m(60.0, "rear elevation", 0.3), h=FOOT),
    dims=dict(pad_dia=m(52.4, "rubber", 0.3), pad_h=m(1.85, "below the metal")),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[52.4, 2.2], colour="#121213"),
            dict(rz=[[0, 1.85], [29.4, 1.85], [30.0, 2.4], [30.0, 31.9], [0, 31.9]]),
        ],
        base="the desk",
        c="drw",
        src="MAN",
        tol=0.3,
    ),
    look=dict(type="foot", style="chrome"),
    material="chrome plated",
    colour="#c8cacc",
    finish="mirror chrome side, brushed ring round the black rubber pad",
    refs=R_(
        ("MAN", "rear elevation"),
        ("LEFT", "chrome side"),
        ("RV_UNDER", "pad and ring from below"),
        ("HERO", "seen from the front"),
    ),
    build=["Lathe.", "Mirror metal, pad matt black."],
    mount="screwed from inside (est)",
)
P.part(
    "screw_case",
    "Case screw, sunk",
    "screw",
    dict(dia=und(6.0, "black head in a 6.5 mm hole", 0.8), h=est(1.6, "pan head M3", 0.5)),
    look=dict(type="screw", style="cross"),
    material="black steel",
    colour="#0c0c0d",
    finish="satin black, cross recess",
    refs=R_(("RV_UNDER", "about 30 screws"), ("REVIEW", "page")),
    build=["Pan head with cross recess, 2 to 6 mm deep in its hole."],
    unknown=["depth of each hole"],
)
P.part(
    "screw_xf",
    "Crossfader plate screw",
    "screw",
    dict(dia=m(6.5, "outer circle", 0.1), h=est(1.0, "low head in a countersink", 0.5)),
    dims=dict(recess_dia=m(6.5, "outer circle"), head_dia=m(3.9, "inner circle", 0.3)),
    look=dict(type="screw", style="hex"),
    material="black steel",
    colour="#101012",
    finish="black, socket head sunk in the plate",
    refs=R_(("MAN", "plan"), ("RV_MIX", "four black screws close up")),
    build=["Head with a hexagon or cross recess (not readable), level with the plate."],
    unknown=["kind of drive"],
)
P.part(
    "plate_xf",
    "Crossfader plate",
    "panel",
    dict(
        w=m(129.3, "outline"),
        d=m(27.3, "outline"),
        h=est(1.0, "its edge throws a thin shadow", 0.5),
        corner_r=m(4.8, "corners", 0.5),
    ),
    dims=dict(
        opening_w=m(129.9, "outline and a thin gap", 0.4),
        opening_d=m(27.9, "outline and a thin gap", 0.4),
        opening_corner_r=m(5.0, "corners", 0.5),
        slot_w=m(3.4, "y 408.6 to 412", 0.3),
        slot_len=m(50.0, "x 307.6 to 357.8", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[129.3, 27.3, 1.0], r=4.8), dict(box=[50, 3.4, 5], r=0.3, at=[0, 0, -2], cut=True)],
        base="its underside",
        c="drw",
        src="MAN",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="sheet (est)",
    colour="#1c1c1f",
    finish="same grain as the mixer, matt black",
    refs=R_(("MAN", "outline and screws"), ("RV_MIX", "plate close up"), ("RV_HIGH", "from the front")),
    build=["Rounded plate let into the mixer, slot in the middle."],
)
SW, SDD = 194.1, 118.4
P.part(
    "screen_plate",
    "Gloss plate round the screen",
    "bezel",
    dict(w=m(SW, "x 235.3 to 429.4"), d=m(SDD, "y 5.3 to 123.7 on the face"), h=est(1.2, "thin sheet let in flush", 0.6)),
    dims=dict(
        opening_w=m(SW, "outline"),
        opening_d=m(SDD, "outline"),
        cut_corners=m(10.0, "both front corners cut at 45 degrees", 0.4),
        window_w=m(156.3, "thin line round the picture", 0.3),
        window_d=m(88.2, "thin line round the picture", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-97.05, -59.2], [97.05, -59.2], [97.05, 49.2], [87.05, 59.2], [-87.05, 59.2], [-97.05, 49.2]],
                h=1.2,
                holes=[[[-81.1, -48.6], [75.2, -48.6], [75.2, 39.7], [-81.1, 39.7]]],
            )
        ],
        base="its underside",
        c="drw",
        src="MAN",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic or glass (est)",
    colour="#0a0a0c",
    finish="gloss black",
    refs=R_(
        ("MAN", "outline and window"),
        ("RV_SCREEN", "plate and picture"),
        ("RV_HIGH", "gloss seen from the front"),
        ("TOP", "from above"),
    ),
    build=["Plate with two cut corners, window for the screen.", "Leave the maker name at the lower left blank."],
    unknown=["whether plate and screen glass are one sheet"],
)
P.part(
    "screen",
    "Colour screen, 7 inch",
    "display",
    dict(w=m(153.93, "visible picture"), d=m(85.71, "visible picture"), h=est(0.9, "glass", 0.4)),
    look=dict(type="display", style="lcd"),
    dims=dict(diagonal_inch=pub(7, "SPEC", "7-inch class"), below_face=est(0.3, "looks almost level with the plate", 0.3)),
    light=dict(colour="colour picture", where="whole area"),
    material="glass",
    colour="#05070c",
    finish="smooth gloss",
    refs=R_(("MAN", "inner line"), ("RV_SCREEN", "picture on"), ("TOP", "picture on, from above"), ("CKNOB", "wave picture")),
    build=["Emissive picture of our own; two decks side by side with waves below."],
)
# ---- jog -------------------------------------------------------------------------------------------------------------------
P.part(
    "jog_ring",
    "Light ring round the jog",
    "ring",
    dict(dia=m(162.4, "just inside the opening", 0.3), h=est(3.0, "only its top shows", 1)),
    dims=dict(
        opening_dia=m(163.2, "outer circle"),
        lit_outer_dia=m(160.0, "circle"),
        inner_dia=est(148.0, "hidden under the rim", 3),
        lit_face_below_plate=four(1.3, "height sweep of the circle on four photos", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[74.0, 0], [81.2, 0], [81.2, 3.0], [80.0, 3.0], [79.8, 1.7], [74.0, 1.7], [74.0, 0]],
        base="3 mm below the plate",
        c="photo",
        src="RV_HIGH",
        tol=0.6,
    ),
    look=dict(type="ring", style="lit"),
    light=dict(colour="#2f6bff", where="whole ring; white when switched off"),
    material="translucent plastic",
    colour="#e9ebee",
    finish="satin white, glows blue",
    refs=R_(("MAN", "circles"), ("CJOG", "lit blue"), ("RV_JOG", "off: white")),
    build=["Lathe, emissive blue."],
)
RIM = [
    [0, 0.8],
    [75.6, 0.8],
    [76.4, 1.4],
    [76.4, 2.6],
    [73.9, 7.2],
    [65.4, 22.4],
    [64.2, 23.8],
    [63.0, 24.1],
    [60.2, 23.9],
    [59.5, 23.0],
    [59.5, 20.0],
    [0, 20.0],
]
P.part(
    "jog_rim",
    "Jog rim with facets",
    "jog",
    dict(
        dia=m(152.8, "foot circle"),
        h=four(24.0, "faint line of the jog in the rear elevation z 94.3 and height sweeps", 0.5, "MAN+RV_HIGH"),
        top_dia=m(128.5, "crest circle"),
    ),
    dims=dict(
        crest_inner_dia=m(119.2, "circle"),
        facet_foot_dia=m(147.8, "circle at the foot of the facets", 0.3),
        facet_top_dia=m(130.8, "circle at the head of the facets", 0.3),
        facet_pairs=m(16, "one trapezoid and one triangle every 22.5 degrees", 0),
        trapezoid_centre_deg=m(7.5, "first one, clockwise from the rear", 0.5),
        trapezoid_half_angle_foot=m(6.7, "r 73.9", 0.4),
        trapezoid_half_angle_head=m(3.6, "r 65.5", 0.4),
        trapezoid_floor_r=m(68.4, "edge between its sloped head and its floor", 0.5),
        triangle_centre_deg=m(18.8, "first one", 0.5),
        triangle_half_angle_head=m(2.7, "r 65.6; the point is at the foot, r 73.6", 0.4),
        triangle_ridge_r=m(68.6, "its deepest point", 0.6),
        facet_depth=est(1.5, "read from the shading of close-ups", 0.7),
    ),
    profile=dict(
        kind="revolve",
        rz=RIM,
        base="the deck plate; cut the facets into the slope from r 73.9 to 65.4",
        c="drw",
        src="MAN",
        tol=0.6,
    ),
    look=dict(type="jog_wheel", style="scalloped", scallops=32, rim_color="#8d9296", top_color="#1a1a1c", top_finish="grooved"),
    material="rubber (est)",
    colour="#8b8f93",
    finish="matt grey, soft",
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end"),
    refs=R_(("MAN", "circles and facets"), ("RV_JOG", "facets close up"), ("CJOG", "facets, lit"), ("LEFT", "from the side")),
    detail=[
        "All round its slope 16 sunk trapezoids alternate with 16 sunk triangles that point down.",
        "A thin black gap lies between rim and light ring.",
    ],
    build=["Lathe the profile.", "Cut 16 trapezoid and 16 triangle pockets, about 1.5 mm deep, from the angles in dims."],
    unknown=["exact depth of the facets"],
)
P.part(
    "jog_plate",
    "Jog top plate",
    "platter",
    dict(dia=m(118.1, "circle"), h=est(2.8, "only the top shows; it hides the hub", 1)),
    dims=dict(
        groove_field_dia=m(115.0, "fine turned grooves inside"),
        dish_outer_dia=m(34.2, "circle"),
        dish_inner_dia=m(30.2, "circle"),
        dish_depth=four(0.8, "height sweeps read 21 to 22.8 for the inner circle", 0.8),
        top_above_deck=four(22.8, "height sweep on four photos", 0.5),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [59.05, 0], [59.05, 2.6], [58.8, 2.8], [17.1, 2.8], [15.1, 2.0], [0, 2.0]],
        base="20.0 above the deck plate",
        c="drw",
        src="MAN",
        tol=0.5,
    ),
    look=dict(type="platter", style="spun_metal"),
    material="spun aluminium, anodised (est)",
    colour="#17171a",
    finish="dark spun metal: fine circular grooves with fan highlights",
    refs=R_(("MAN", "circles"), ("RV_JOG", "spun top close up"), ("CJOG", "lit"), ("RV_LIT", "from above")),
    build=["Lathe.", "Radial anisotropic gloss."],
)
# ---- keys ------------------------------------------------------------------------------------------------------------------
OFF = "#c3c6cc"
TR = est(0.4, "tact switch under the key", 0.3)


def rkey(id, name, half, lab, h, light, refs, r=1.2, colour=OFF, pill=False, **kw):
    """clear key with a black printed field. half: outer sizes (opening, foot, head); lab: black field"""
    (ow, od), (w, d), (tw, td) = half
    lw, ld = lab
    hh = float(h)
    rr = d / 2 - 0.05 if pill else r
    sol = [
        dict(
            inset=[[0, -3.0], [0, round(hh * 0.55, 2)], [round((w - tw) / 2, 2), round(hh - 0.02, 2)]],
            w=w,
            d=d,
            r=rr,
            colour=light or colour,
            glow=0.5 if light else 0,
        )
    ]
    if lw:
        sol.append(
            dict(
                box=[lw, ld, 0.1],
                r=ld / 2 - 0.05 if pill == "lab" or pill is True else 0.3,
                at=[0, 0, round(hh - 0.08, 2)],
                colour="#0b0b0c",
            )
        )
    P.part(
        id,
        name,
        "button",
        dict(w=m(w, "key outline", 0.15), d=m(d, "key outline", 0.15), h=h, corner_r=m(rr, "corner", 0.4)),
        dims=dict(
            opening_w=m(ow, "outer line", 0.15),
            opening_d=m(od, "outer line", 0.15),
            opening_corner_r=m(round(od / 2 - 0.05, 2) if pill is True else 1.6, "corner", 0.5),
            top_w=m(tw, "head line", 0.2),
            top_d=m(td, "head line", 0.2),
            **(dict(black_field_w=m(lw, "black field", 0.15), black_field_d=m(ld, "black field", 0.15)) if lw else {}),
        ),
        profile=dict(kind="solids", solids=sol, base="the panel face; minus = inside the opening", c=h.c, src=h.src, tol=h.tol),
        look=dict(type="button", style="framed" if lw else "lit_full", **({"light": light} if light else {})),
        light=dict(colour=light or OFF, where="the clear frame and the letters" if lw else "the whole key"),
        material="translucent plastic, black print",
        colour=colour,
        finish="satin; switched off the frame is pale grey",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        refs=refs,
        build=["Clear body with a bevelled edge, black field on top with the letters left open.", "Emissive frame."],
        **kw,
    )


BIG, LAB = ((26.6, 14.1), (25.4, 12.9), (24.0, 11.6)), (21.4, 9.5)
HD, HC = four(0.6, "sweep of the black field: 0.3 and 0.6", 0.3), four(0.95, "sweep of the black field: 0.75 and 1.2", 0.3)
WHITE, BLUE, GREEN, RED, PINK, AMBER = "#eef2ff", "#2f6bff", "#22e06a", "#ff2a22", "#ff8fb4", "#ffc23a"
rr = R_(("MAN", "plan"), ("RV_MIX", "keys close up, off"), ("TOP", "lit, from above"), ("CDECK", "lit, close up"))
rn = R_(("MAN", "plan"), ("RV_NAV", "keys close up, off"), ("RV_MIC", "left column close up"), ("RV_SCREEN", "lit"))
rkey("key_deck", "Deck key (KEYLOCK, SYNC, BPM MODE, QUANTIZE)", BIG, LAB, HD, WHITE, rr)
rkey("key_deck_blue", "Deck key, blue light (VINYL, MASTER)", BIG, LAB, HD, BLUE, rr)
rkey(
    "key_console",
    "Console key (USB 2, LINK, BROWSE, LOAD, FX ON ...)",
    BIG,
    LAB,
    HC,
    WHITE,
    rn,
    detail=["The light can be white or blue: the active page is blue."],
)
rkey("key_console_blue", "Console key, blue light (USB 1)", BIG, LAB, HC, BLUE, rn)
rkey(
    "key_shift_fx", "SHIFT key of the console", ((26.6, 14.1), (25.4, 12.9), (24.0, 11.6)), (21.4, 9.5), HC, WHITE, rn, pill="lab"
)
rkey("key_shift", "SHIFT key of a deck", ((26.4, 14.1), (25.4, 12.9), (24.0, 11.6)), (20.8, 9.5), HD, WHITE, rr, pill=True)
MODE = ((27.4, 14.2), (25.9, 12.9), (24.0, 11.4))
rkey("key_mode_green", "Pad mode key HOTCUES", ((26.6, 14.1), (25.6, 13.1), (24.0, 11.6)), (20.6, 9.2), HD, GREEN, rr)
rkey("key_mode_pink", "Pad mode key LOOP, SLICER, ROLL", ((26.6, 14.1), (25.6, 13.1), (24.0, 11.6)), (20.6, 9.2), HD, PINK, rr)
HM = four(0.6, "sweep of the outline 0.45, head a little higher", 0.3)
rm = R_(("MAN", "plan"), ("RV_MIX", "white keys, off"), ("CKNOB", "lit"), ("RV_EQ", "close up"))
rkey(
    "key_cue_mix",
    "Headphone CUE and MASTER key",
    ((22.7, 8.6), (22.0, 7.9), (20.4, 6.4)),
    (0, 0),
    HM,
    WHITE,
    rm,
    colour="#e4e5e8",
)
rkey("key_fast", "FAST FX key", ((17.7, 9.7), (17.0, 9.0), (15.7, 7.5)), (0, 0), HM, WHITE, rm, colour="#e4e5e8")
TRI = [[-7.3, -7.3], [7.3, -7.3], [7.3, 7.3]]
for i, s in ((1, 1), (2, -1)):
    P.part(
        f"key_line{i}",
        f"LINE {i} key, triangle",
        "button",
        dict(w=m(14.6, "outline", 0.4), d=m(14.6, "outline", 0.4), h=HM),
        dims=dict(hole_note=est(0.4, "gap round the key", 0.3), leg=m(14.6, "both short sides", 0.4)),
        profile=dict(
            kind="solids",
            solids=[dict(xy=[[a * s, b] for a, b in TRI], h=float(HM), at=[0, 0, 0], colour="#eef0f4", glow=0.5)],
            base="the panel face",
            c="drw",
            src="MAN",
            tol=0.4,
        ),
        look=dict(type="button", style="lit_full", light=WHITE),
        light=dict(colour=WHITE, where="whole key"),
        material="translucent plastic",
        colour="#e4e5e8",
        finish="satin white, black letters",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        refs=rm,
        build=["Right-angled triangle, right angle at the rear next to the middle line; edges rounded 0.5."],
    )
PH = four(2.25, "sweep of the black field: 2.25 on three photos", 0.15, "RV_ANGLE+RV_HIGH+RV_LIT")
FLD = [[-10.3, -10.3], [10.3, -10.3], [10.3, 4.8], [9.9, 6.9], [8.7, 8.7], [6.9, 9.9], [4.8, 10.3], [-10.3, 10.3]]
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=m(24.9, "pad outline", 0.3), d=m(24.9, "pad outline", 0.3), h=PH, corner_r=m(1.2, "corners", 0.5)),
    dims=dict(
        opening_w=m(26.0, "outer line", 0.2),
        opening_d=m(26.0, "outer line", 0.2),
        opening_corner_r=m(1.6, "corner", 0.5),
        black_field=m(20.6, "square field"),
        black_field_round_corner_r=m(5.5, "only the corner nearest the player on the right", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -3], [0, 1.3], [1.0, 2.2]], w=24.9, d=24.9, r=1.2, colour=AMBER, glow=0.6),
            dict(xy=FLD, h=0.1, at=[0, 0, 2.16], colour="#0c0c0d"),
        ],
        base="the deck plate",
        c="photo",
        src="RV_ANGLE",
        tol=0.3,
    ),
    look=dict(type="performance_pad", style="pad_rgb", photo_color=AMBER),
    light=dict(colour="any colour (amber, green, red, blue seen)", where="clear frame round the black field"),
    material="translucent rubber or plastic (est), black print",
    colour=OFF,
    finish="satin; frame pale grey when off",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "usual pad", 0.4)),
    refs=R_(("MAN", "plan"), ("RV_PADS", "lit in the dark"), ("RV_MIX", "off, close up"), ("CDECK", "lit")),
    build=["Clear square with a black field; its number stands in the rear left corner of the field."],
)


def cir(id, name, op, foot, head, lab, h, light, refs, colour=OFF):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(foot, "key circle", 0.15), h=h),
        dims=dict(
            opening_dia=m(op, "outer circle", 0.15),
            top_dia=m(head, "head circle", 0.2),
            black_field_dia=m(lab, "black field", 0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [0, -3],
                        [foot / 2, -3],
                        [foot / 2, round(float(h) * 0.55, 2)],
                        [head / 2, round(float(h) - 0.02, 2)],
                        [0, round(float(h) - 0.02, 2)],
                    ],
                    colour=light,
                    glow=0.5,
                ),
                dict(cyl=[lab, 0.1], at=[0, 0, round(float(h) - 0.08, 2)], colour="#0b0b0c"),
            ],
            base="the panel face",
            c=h.c,
            src=h.src,
            tol=h.tol,
        ),
        look=dict(type="button", style="round_icon", light=light),
        light=dict(colour=light, where="clear ring and sign"),
        material="translucent plastic, black print",
        colour=colour,
        finish="satin; ring pale grey when off",
        motion=dict(kind="press", axis="z", travel_mm=TR),
        refs=refs,
        build=["Revolve, black disc on top with the sign left open, emissive ring."],
    )


HS = four(1.0, "sweep of the black field: 0.6 to 1.35", 0.3)
cir("key_cue", "CUE key", 30.3, 29.2, 27.3, 25.0, HS, RED, rr)
cir("key_play", "PLAY/PAUSE key", 30.3, 29.2, 27.3, 25.0, HS, GREEN, rr)
cir("key_slip", "SLIP / REV key", 18.2, 17.4, 15.6, 13.5, HS, WHITE, rr)
cir("key_small", "Small round key (+, -, back, TRACK)", 13.3, 12.7, 11.3, 9.2, HS, WHITE, rn)
cir(
    "key_mini",
    "Mini round key (USB stop, MIC ON)",
    10.7,
    10.1,
    8.8,
    6.7,
    HS,
    WHITE,
    R_(("MAN", "plan"), ("RV_MIC", "close up"), ("CMIC", "lit")),
)
# ---- knobs -----------------------------------------------------------------------------------------------------------------
KH = m(22.0, "top of the rear knobs 111.2 in the elevation, base on the leaning console", 0.4)
a31 = math.radians(31)
ax = [0, -round(math.sin(a31), 4), round(math.cos(a31), 4)]


def knob(id, name, body, ptr, skirt, refs, **kw):
    sol = [
        dict(
            rz=[[0, 0.4], [7.5, 0.4], [7.45, 1.6], [7.05, 4.6], [6.85, 7.0], [6.35, 20.6], [6.0, 21.6], [5.64, 22.0], [0, 22.0]],
            colour=body,
        ),
        dict(
            box=[13, 13, 10],
            at=[0, round(-2.1 - 6.5 * math.cos(a31), 2), round(22.0 - 6.5 * math.sin(a31), 2)],
            axis=ax,
            cut=True,
        ),
        dict(
            box=[1.9, 4.6, 0.5],
            at=[0, round(-2.1 - 2.4 * math.cos(a31), 2), round(21.85 - 2.4 * math.sin(a31), 2)],
            axis=ax,
            colour=ptr,
        ),
        dict(box=[1.9, 1.0, 12.4], at=[0, -6.75, 7.2], colour=ptr),
    ]
    if skirt:
        sol.append(dict(rz=[[6.9, 0.3], [7.75, 0.3], [7.7, 2.4], [7.2, 4.6], [6.9, 4.6], [6.9, 0.3]], colour=skirt))
    P.part(
        id,
        name,
        "knob",
        dict(dia=m(15.0, "foot circle", 0.2), h=KH, top_dia=m(12.8, "outer circle of the top", 0.2)),
        dims=dict(
            flat_top_dia=m(11.3, "inner circle", 0.2),
            rib_foot_h=m(7.0, "ribs end here in the elevation", 0.6),
            flute_count=est(28, "counted roughly on close-ups", 4),
            pointer_w=m(1.9, "pointer outline", 0.2),
            slope_starts=m(2.1, "edge of the slanted half, from the middle toward the pointer", 0.5),
            slope_drop=photo(2.6, "LEFT", "top edge falls toward the pointer", 1.0),
            skirt_h=photo(4.6, "RV_EQ", "smooth or coloured band at the foot", 0.8),
            hole_dia=est(8.0, "hidden under the knob", 2),
        ),
        profile=dict(kind="solids", solids=sol, base="the panel face", c="drw", src="MAN", tol=0.5),
        look=dict(type="knob", style="pointer", cap_color=body, body_color=body, pointer_color=ptr),
        material="plastic, soft feel (est)",
        colour=body,
        finish="satin; fine ribs, smooth flat top, half of it slanted",
        motion=dict(kind="rotate", axis="z", range_deg=kw.pop("rng", m(270, "end marks of the scale", 10))),
        mount="push fit on the shaft (est)",
        refs=refs,
        detail=[
            "The flat top covers more than half; the other half slants down to the pointer, which runs over the slant and down the side.",
            *([f"A {skirt} band lies round the foot."] if skirt else []),
        ],
        build=["Revolve, cut the ribs, cut the slant, add the raised pointer."],
        unknown=["exact number of ribs"],
        **kw,
    )


KB = "#1d1d1f"
knob(
    "knob_white",
    "Black knob, white pointer (GAIN, MASTER, BOOTH, PHONES, VOLUME)",
    KB,
    "#f2f2f2",
    None,
    R_(("MAN", "plan and elevation"), ("RV_EQ", "GAIN close up"), ("RV_MIC", "close up"), ("LEFT", "from the side")),
)
knob(
    "knob_yellow",
    "Black knob, yellow pointer (HIGH, MID, LOW)",
    KB,
    "#efd23a",
    None,
    R_(("MAN", "plan and elevation"), ("RV_EQ", "close up"), ("RV_MIC", "close up"), ("LEFT", "from the side")),
)
knob(
    "knob_fx",
    "Black knob with blue band and pointer (FX section)",
    KB,
    "#2f7be0",
    "#2f6fd6",
    R_(("MAN", "plan and elevation"), ("RV_NAV", "close up"), ("REAR", "from behind")),
)
knob(
    "knob_fxmix",
    "Grey knob with blue band and pointer (FX MIX)",
    "#9b9ea2",
    "#2f9be8",
    "#2f86d6",
    R_(("MAN", "plan and elevation"), ("RV_EQ", "close up"), ("CKNOB", "lit")),
)
NH = four(12.9, "top edge read 12.7 on a photo, 12.3 at the edge and 13.3 in the middle in the elevation", 0.5, "MAN+RV_ANGLE")
P.part(
    "nav_well",
    "Dish round the NAVIGATE knob",
    "ring",
    dict(dia=m(46.2, "outer circle"), h=est(4.6, "dish 3.0 deep and a floor", 1)),
    dims=dict(
        opening_dia=m(46.2, "outer circle"),
        inner_dia=m(39.7, "foot of the slope"),
        dish_depth=four(3.0, "sweep of the inner circle read 2.1 to 6", 1.0),
    ),
    profile=dict(
        kind="revolve",
        rz=[[17.0, 0], [23.1, 0], [23.1, 4.6], [22.7, 4.6], [19.85, 1.6], [17.0, 1.6], [17.0, 0]],
        base="4.6 below the panel face",
        c="photo",
        src="RV_NAV",
        tol=1,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0d0d0f",
    finish="smooth satin black slope",
    refs=R_(("MAN", "circles"), ("RV_NAV", "close up"), ("RV_ANGLE", "angled")),
    build=["Lathe."],
)
P.part(
    "nav_light",
    "Lit ring under the NAVIGATE knob",
    "ring",
    dict(dia=m(39.5, "circle", 0.2), h=est(0.6, "light guide floor", 0.3)),
    dims=dict(inner_dia=est(33.6, "runs under the knob", 1)),
    profile=dict(
        kind="revolve",
        rz=[[16.8, 0], [19.75, 0], [19.75, 0.6], [16.8, 0.6], [16.8, 0]],
        base="floor of the dish",
        c="drw",
        src="MAN",
        tol=0.5,
    ),
    look=dict(type="ring", style="lit"),
    light=dict(colour=WHITE, where="whole ring"),
    material="translucent plastic",
    colour="#e9ebee",
    finish="satin white",
    refs=R_(("RV_NAV", "white ring, off"), ("TOP", "lit")),
    build=["Lathe, emissive white."],
)
P.part(
    "nav_knob",
    "NAVIGATE knob",
    "encoder",
    dict(dia=m(33.2, "outer circle", 0.2), h=NH),
    dims=dict(
        top_dia=m(31.0, "inner circle", 0.3),
        rib_count=est(90, "fine ribs, counted on a part of the edge", 15),
        foot_below_face=est(2.6, "stands just over the lit ring", 0.8),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, -2.6], [16.6, -2.6], [16.6, 9.8], [16.2, 11.4], [15.4, 12.4], [12.0, 12.8], [0, 12.9]],
        base="the panel face",
        c="drw",
        src="MAN",
        tol=0.6,
    ),
    look=dict(type="encoder", style="large", cap_color="#2a2a2c", body_color="#151517"),
    material="plastic, soft feel (est)",
    colour="#29292b",
    finish="matt top, fine upright ribs on the side",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, note="turns without end"),
    refs=R_(("MAN", "plan and elevation"), ("RV_NAV", "close up"), ("RV_HIGH", "from the front")),
    build=["Lathe, cut fine ribs."],
)
# ---- faders ----------------------------------------------------------------------------------------------------------------
FH = four(21.7, "top corners of four caps read 21.5 to 22.2 on one photo and 22.9 to 23.5 on a second", 0.8)
nar = [[-5.1, 2.6], [5.1, 2.6], [5.0, 4.0], [3.8, 20.6], [3.3, 21.7], [-3.3, 21.7], [-3.8, 20.6], [-5.0, 4.0]]


def cap(id, name, w, h, base, look, refs, along):
    n = [[a, base if b == 2.6 else round(b * h / 21.7, 2)] for a, b in nar]
    body = dict(side=n, w=w, colour="#141416") if along == "x" else dict(pts=n, d=w, colour="#141416")
    L = [[w + 0.1, 0.9, 0.2], [0.25, 0.9, round(float(h) - base - 1.5, 2)]]
    tw = lambda b: b if along == "x" else [b[1], b[0], b[2]]
    pos = lambda s: [s * w / 2, 0, base + 1] if along == "x" else [0, s * w / 2, base + 1]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=m(w if along == "x" else 10.2, "outline"),
                d=m(10.2 if along == "x" else w, "outline"),
                h=h if isinstance(h, Num) else four(h, "top edge", 0.8),
                color="#141416",
                finish="satin",
                line=True,
                line_color="#f0f0f0",
            )
        ),
        dims=dict(
            top_d=m(6.8, "inner lines of the plan", 0.4),
            line_w=m(0.9, "line over the top", 0.2),
            foot_above_panel=four(base, "foot of the line down the end", 1.0),
            stem_w=est(2.0, "metal or plastic stem in the slot", 0.7),
        ),
        profile=dict(
            kind="solids",
            solids=[
                body,
                dict(box=[*tw([4.0, 1.4, 0])[:2], base + 1], colour="#0a0a0a", at=[0, 0, -0.5]),
                dict(box=tw(L[0]), at=[0, 0, round(float(h) - 0.1, 2)], colour="#f0f0f0"),
                *[dict(box=tw(L[1]), at=pos(s), colour="#f0f0f0") for s in (-1, 1)],
            ],
            base="the panel face",
            c="photo",
            src="RV_ANGLE",
            tol=0.8,
        ),
        look=look,
        material="plastic",
        colour="#141416",
        finish="satin black, white line over the top and down both ends",
        motion=dict(
            kind="slide", travel_mm=m(100.8 if "pitch" in id else 45.0, "outer cap places of the drawing or end lines", 0.5)
        ),
        refs=refs,
        build=["Extrude the outline, round the edges 0.4 mm, add the line."],
        unknown=["stem"],
    )


cap(
    "fader_cap",
    "Channel fader cap",
    21.25,
    FH,
    2.6,
    dict(type="channel_fader", style="fader_flat"),
    R_(("MAN", "plan, three places drawn"), ("RV_MIX", "close up"), ("LEFT", "outline from the end")),
    "x",
)
cap(
    "crossfader_cap",
    "Crossfader cap",
    21.2,
    FH,
    2.6,
    dict(type="crossfader", style="fader_flat"),
    R_(("MAN", "plan"), ("RV_MIX", "close up"), ("LEFT", "wide face from the end")),
    "y",
)
cap(
    "pitch_cap",
    "Pitch fader cap",
    14.2,
    four(16.0, "height of the cap: 15.1 on one photo, 16.7 by its mirror image in the gloss plate on a second", 1.2),
    1.0,
    dict(type="pitch_fader", style="pitch_100"),
    R_(("MAN", "plan"), ("RV_JOG", "close up"), ("RV_EQ", "at the end of its travel")),
    "x",
)
P.part(
    "assign_switch",
    "Crossfader assign switch A THRU B",
    "switch",
    dict(w=m(12.1, "inner outline 256.4 to 268.5"), d=m(6.8, "inner outline"), h=est(1.2, "lever low in its frame", 0.7)),
    dims=dict(
        opening_w=m(15.8, "frame"),
        opening_d=m(8.8, "frame"),
        opening_corner_r=m(1.2, "frame", 0.5),
        lever_w=m(6.0, "lever", 0.3),
        lever_d=m(6.2, "lever", 0.3),
        travel=est(3.0, "to each side, three places", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-7.9, -4.4], [7.9, -4.4], [7.9, 4.4], [-7.9, 4.4]],
                holes=[[[-6.05, -3.4], [6.05, -3.4], [6.05, 3.4], [-6.05, 3.4]]],
                h=2.2,
                at=[0, 0, -2.0],
            ),
            dict(box=[12.1, 6.8, 0.5], at=[0, 0, -2.0]),
            dict(box=[6.0, 6.2, 2.6], r=0.3, at=[0, 0, -1.4], colour="#1a1a1c"),
            dict(box=[0.6, 3.4, 0.1], at=[0, 0, 1.15], colour="#e8e8e8"),
        ],
        base="the panel face",
        c="drw",
        src="MAN",
        tol=0.5,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#0f0f11",
    finish="satin black, white mark on the lever",
    motion=dict(kind="slide", axis="x", positions=3),
    refs=R_(("MAN", "plan"), ("RV_MIX", "close up"), ("CKNOB", "lit scene")),
    build=["Sunk frame with a small lever."],
)
P.part(
    "scrub_strip",
    "SCRUB touch strip",
    "strip",
    dict(
        w=m(128.1, "x 52.7 to 180.8"),
        d=m(21.6, "y 300.7 to 322.3"),
        h=est(0.4, "its gloss differs from the plate, a thin edge shows", 0.3),
    ),
    dims=dict(
        field_w=m(101.0, "middle field between two lines"),
        end_field_w=m(13.2, "each end field", 0.3),
        marks=m(45, "arrow marks in one row, a straight one in the middle", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[128.1, 21.6, 0.3], r=0.6), dict(box=[101.0, 21.0, 0.4], r=0.2, colour="#101012")],
        base="the deck plate",
        c="drw",
        src="MAN",
        tol=0.4,
    ),
    look=dict(type="touch_strip"),
    material="plastic film (est)",
    colour="#0a0a0b",
    finish="satin black, less gloss than the plate, grey arrow marks",
    refs=R_(("MAN", "plan"), ("RV_JOG", "close up"), ("CDECK", "lit scene")),
    build=["Thin plate; two end fields a little lower."],
)
LED = ["#ee3333", "#ffbb33", "#ffbb33", "#ffbb33"] + ["#2ee85a"] * 12
P.part(
    "meter_channel",
    "Channel level window",
    "lens",
    dict(w=m(4.7, "black bar 241 to 245.7", 0.3), d=m(102.4, "y 138.4 to 240.8", 0.4), h=est(0.1, "flush", 0.2)),
    dims=dict(
        opening_w=m(4.7, "bar", 0.3),
        opening_d=m(102.4, "bar", 0.4),
        led_rows=m(16, "segments", 0),
        led_pitch=m(6.0, "row to row", 0.05),
        leds_below_window_top=est(0.3, "behind a clear face", 0.3),
    ),
    look=dict(type="led_meter", style="led_bar_1col"),
    light=dict(colour="green, amber, red", count=16),
    material="smoked plastic",
    colour="#0a0a0b",
    finish="gloss black slot, segments white when off",
    refs=R_(("MAN", "plan"), ("RV_EQ", "segments, off"), ("CKNOB", "green segments lit")),
    build=["Slot with 16 segments, 2.6 x 5.2 mm."],
)
P.part(
    "meter_master",
    "Master level window",
    "lens",
    dict(w=m(14.78, "black bar"), d=m(76.77, "black bar"), h=est(0.1, "flush", 0.2)),
    dims=dict(
        opening_w=m(14.78, "bar"),
        opening_d=m(76.77, "bar"),
        opening_corner_r=m(1.5, "corner", 0.5),
        led_rows=m(12, "segments in each of two columns", 0),
        led_pitch=m(5.96, "row to row", 0.05),
        leds_below_window_top=est(0.3, "behind a clear face", 0.3),
    ),
    look=dict(type="led_meter", style="led_bar_2col"),
    light=dict(colour="green, amber, red", count=24),
    material="smoked plastic",
    colour="#0a0a0b",
    finish="gloss black window, segments white when off",
    refs=R_(("MAN", "plan"), ("RV_MIC", "close up, off"), ("TOP", "green segments lit")),
    build=["Window with two columns of 12 segments, 2.0 x 5.2 mm."],
)
P.part(
    "usb_port",
    "USB type A slot with its cover",
    "socket",
    dict(w=m(20.6, "cover"), d=m(20.6, "cover"), h=est(0.3, "almost flush", 0.3)),
    dims=dict(
        opening_w=m(21.0, "outline"),
        opening_d=m(21.0, "outline"),
        opening_corner_r=m(1.0, "corner", 0.4),
        notch_w=m(10.4, "round finger notch at the front edge"),
        notch_d=m(5.0, "finger notch"),
        cover_thickness=est(1.5, "seen open on a close-up", 0.6),
        socket_w=est(13.1, "USB type A receptacle, common size", 0.5),
        socket_d=est(5.7, "USB type A receptacle, common size", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[20.6, 20.6, 1.8], r=0.8, at=[0, 0, -1.5]), dict(cyl=[10.4, 3], at=[0, 10.4, -0.5], cut=True)],
        base="the panel face",
        c="drw",
        src="MAN",
        tol=0.5,
    ),
    look=dict(type="socket", style="usb_a_flap"),
    standard="usb-a-receptacle",
    material="soft black plastic",
    colour="#0c0c0e",
    finish="satin black, no grain",
    refs=R_(("MAN", "plan"), ("RV_MIC", "both covers, one half open"), ("CMIC", "one cover open")),
    detail=["Hinged at the rear edge; opens to an upright USB A socket."],
    build=["Flap with a half-round finger notch.", "Hidden socket below."],
    unknown=["the socket itself: no picture looks into it"],
)
# ---- sockets ---------------------------------------------------------------------------------------------------------------
rs = lambda what: R_(("MAN", "rear elevation"), ("RV_REAR", what), ("REAR", "whole rear"))
P.part(
    "jack35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=photo(10.5, "RV_UNDER", "flange", 0.8), h=est(0.6, "flange", 0.4)),
    dims=dict(bore_dia=est(3.6, "3.5 mm plug", 0.2)),
    look=dict(type="socket", style="jack_3.5"),
    standard="jack-3.5mm",
    material="black plastic",
    colour="#111113",
    finish="satin black",
    refs=R_(("RV_UNDER", "front wall"), ("FRONT", "front"), ("CDECK", "front corner")),
    build=["Black flange with a 3.6 mm bore."],
)
P.part(
    "jack63",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=photo(13.0, "RV_UNDER", "flange", 0.8), h=est(1.0, "flange", 0.5)),
    dims=dict(bore_dia=est(6.5, "6.35 mm plug", 0.2), gold_ring_dia=photo(9.0, "RV_UNDER", "gold ring", 0.8)),
    look=dict(type="socket", style="jack_6.35"),
    standard="jack-6.35mm",
    material="black plastic with a gold ring",
    colour="#111113",
    finish="satin black, gold inside",
    refs=R_(("RV_UNDER", "front wall"), ("FRONT", "front"), ("CDECK", "front corner")),
    build=["Flange, gold ring, bore 6.5 mm."],
)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(w=m(21.87, "frame"), hgt=m(10.47, "frame"), protrude=est(2.0, "frame and lever", 1)),
    dims=dict(lever_w=m(15.3, "lever"), lever_h=m(4.6, "lever", 0.3)),
    look=dict(type="switch", style="rocker"),
    material="black plastic",
    colour="#121214",
    finish="satin black",
    motion=dict(kind="rock", positions=2),
    refs=rs("rocker in its frame"),
    build=["Frame with an oval rocker."],
)
P.part(
    "iec",
    "AC IN socket",
    "socket",
    dict(w=m(32.42, "frame"), hgt=m(25.34, "frame"), protrude=est(1.0, "frame", 0.5)),
    dims=dict(cavity_w=m(24.0, "opening", 0.3), cavity_h=m(16.2, "opening", 0.3)),
    look=dict(type="socket", style="iec_c14"),
    standard="iec-c14-inlet",
    material="black plastic, three metal pins",
    colour="#0e0e10",
    finish="satin black",
    refs=rs("inlet with three pins"),
    build=["Six-sided cavity, three flat pins."],
)
P.part(
    "rj45",
    "LINK socket",
    "socket",
    dict(w=m(18.6, "frame"), hgt=m(11.6, "frame"), protrude=est(0.3, "metal shell flush", 0.3)),
    look=dict(type="socket", style="rj45"),
    standard="rj45",
    material="metal shell",
    colour="#b9bcc0",
    finish="bright metal, black inside, latch upward",
    refs=rs("metal frame"),
    build=["Shell with a stepped opening."],
)
P.part(
    "usb_b",
    "MIDI socket, USB type B",
    "socket",
    dict(w=m(12.6, "frame"), hgt=m(11.3, "frame"), protrude=est(0.3, "flush", 0.3)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, white inside",
    colour="#e6e7e8",
    finish="white insert in a metal shell",
    refs=rs("white insert"),
    build=["Shell with cut upper corners."],
)
P.part(
    "xlr_out",
    "MASTER OUTPUT XLR socket",
    "socket",
    dict(dia=m(24.1, "outer ring"), protrude=est(2.0, "ring", 1)),
    dims=dict(inner_dia=m(18.4, "opening", 0.3), pin_circle_dia=m(8.0, "three pins", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    standard="xlr-3-male-panel",
    material="black metal, three silver pins",
    colour="#111113",
    finish="satin black",
    refs=rs("two sockets with screws"),
    build=["Ring with two latch notches, three pins."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=m(11.78, "body"), protrude=photo(8.0, "RV_REAR", "front ring stands out of the panel by about its own width", 2)),
    dims=dict(ring_dia=m(8.6, "metal ring", 0.2), bore_dia=m(3.7, "bore", 0.2)),
    look=dict(type="socket", style="rca_white"),
    standard="rca-jack",
    material="metal ring, white or red insert",
    colour="#d8d9da",
    finish="bright metal ring",
    refs=rs("twelve sockets, white over red"),
    build=["White insert = L (upper row), red = R (lower row)."],
)
P.part(
    "ground_post",
    "Ground post",
    "socket",
    dict(dia=m(8.6, "circle", 0.2), protrude=photo(12.0, "RV_REAR", "knurled post hides the switch below it", 3)),
    dims=dict(end_bore_dia=m(3.1, "inner circle", 0.3)),
    look=dict(type="socket", style="ground_post"),
    material="nickel plated",
    colour="#c4c6c8",
    finish="bright, knurled side",
    refs=rs("two posts"),
    build=["Knurled thumb nut."],
)
P.part(
    "phono_switch",
    "PHONO / LINE switch",
    "switch",
    dict(w=m(13.1, "slot"), hgt=m(8.8, "slot"), protrude=est(3.0, "round lever", 1.5)),
    dims=dict(lever_dia=m(8.0, "round lever", 0.3), travel=est(4.0, "slot less lever", 1)),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#0e0e10",
    finish="black, white line on the lever",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=rs("round lever with a white line"),
    build=["Oval slot, round lever."],
)
P.part(
    "mic_combo",
    "MIC2 combo socket",
    "socket",
    dict(dia=m(23.9, "outer ring"), protrude=est(1.5, "ring", 1)),
    dims=dict(face_dia=m(20.3, "ring", 0.2), bore_dia=est(6.5, "6.35 mm plug", 0.2)),
    look=dict(type="socket", style="combo_xlr"),
    standard="combo-xlr-trs",
    material="black plastic",
    colour="#111113",
    finish="satin black",
    refs=rs("combo socket"),
    build=["Ring, face with three XLR holes round a 6.35 mm bore."],
)
P.part(
    "mic_jack",
    "MIC1 socket 6.35 mm",
    "socket",
    dict(dia=m(11.0, "outer ring", 0.4), protrude=est(1.0, "ring", 0.5)),
    dims=dict(ring_dia=m(8.7, "inner ring", 0.2), bore_dia=est(6.5, "6.35 mm plug", 0.2)),
    look=dict(type="socket", style="jack_6.35"),
    standard="jack-6.35mm",
    material="gold ring in black plastic",
    colour="#c9a457",
    finish="gold ring",
    refs=rs("gold ring"),
    build=["Ring and bore."],
)
P.part(
    "screw_panel",
    "Screw of a rear socket",
    "screw",
    dict(dia=m(5.2, "head", 0.4), h=est(1.2, "countersunk or pan head M3", 0.5)),
    look=dict(type="screw", style="cross"),
    material="black steel",
    colour="#141416",
    finish="black, cross recess",
    refs=rs("cross-head screws"),
    build=["Pan head."],
)
P.part(
    "screw_lip",
    "Screw under the rear lip",
    "screw",
    dict(dia=m(9.0, "round hole seen flat in the elevation", 0.4), h=est(1.6, "pan head deep in its hole", 0.8)),
    look=dict(type="screw", style="cross"),
    material="black steel",
    colour="#0c0c0d",
    finish="black",
    refs=R_(("MAN", "six ellipses under the lip"), ("RV_REAR", "lip")),
    build=["Screw in a 9 mm round hole, pointing down."],
    unknown=["the photos do not show the holes clearly"],
)
# ---- places: case ----------------------------------------------------------------------------------------------------------
cx = 332.5
P.place("case_upper", "body", cx, 215.0, 0)
P.place("case_lower", "body.lower", cx, 230.0, 6.93, parent="body")
P.place("top_cover", "body.face", cx, 216.6, H - 2.0, parent="body")
for s, nm in ((0, "left"), (1, "right")):
    P.place(
        f"deck_plate_{nm}", f"body.deck_plate_{nm}", 115.8 if not s else 549.4, (yp(120.2) + 426.6) / 2, H - 1.4, parent="body"
    )
P.place("label_under", "body.label", und(331.9, "middle"), und(219.4, "middle"), 6.93, parent="body.lower", face="bottom")
for i, (x, y) in enumerate(((42.8, 57.5), (622.5, 57.5), (42.8, 385.4), (622.5, 385.4))):
    P.place("foot", f"body.foot_{i + 1}", m(x, "rear elevation", 0.2), und(y, "solved from below", 1.0), 0, parent="body.lower")
SC = [
    (30.7, 140.8, 31.9),
    (634.6, 140.8, 31.9),
    (12.0, 214.8, 31.9),
    (653.0, 214.8, 31.9),
    (11.0, 419.2, 31.9),
    (654.0, 419.2, 31.9),
    (81.6, 355.9, 31.9),
    (583.4, 355.9, 31.9),
    (81.6, 395.9, 31.9),
    (583.4, 395.9, 31.9),
    (192.3, 418.7, 31.9),
    (472.7, 418.7, 31.9),
    (55.8, 289.9, 30),
    (609.2, 289.9, 30),
    (332.8, 276.1, 11.6),
    (483.7, 105.3, 6.93),
    (487.9, 140.0, 6.93),
    (189.6, 102.4, 6.93),
    (177.7, 140.1, 6.93),
    (488.9, 290.4, 18),
    (177.3, 290.5, 18),
    (549.6, 355.7, 18),
    (115.8, 356.0, 18),
    (515.2, 355.7, 18),
    (150.8, 356.0, 18),
    (332.8, 389.5, 18.1),
    (549.0, 396.3, 21.2),
    (116.6, 396.6, 21.2),
    (515.0, 396.5, 21.2),
    (150.6, 396.4, 21.2),
]
for i, (x, y, z) in enumerate(SC):
    P.place(
        "screw_case",
        f"body.screw_{i + 1}",
        und(x, "middle of the hole"),
        und(y, "middle of the hole"),
        round(z + 1.4, 2),
        parent="body.lower",
        face="bottom",
    )
for i, x in enumerate((10.5, 97.3, 236.9, 331.9, 491.9, 652.0)):
    P.place(
        "screw_lip",
        f"body.lip_screw_{i + 1}",
        m(665 - x, "rear elevation", 0.4),
        est(8.0, "middle of the underside of the lip", 3),
        m(54.0, "rear elevation", 0.5),
        parent="body",
        face="bottom",
    )
P.place("plate_xf", "mixer.crossfader_plate", m(332.6), m(410.4), -0.95, parent="body", on_top=True)
for i, x in enumerate((275.21, 287.61, 377.57, 390.12)):
    P.place(
        "screw_xf", f"mixer.xf_screw_{i + 1}", m(x), m(410.45), -0.8, parent="mixer.crossfader_plate", on_top=True, face="top"
    )
P.place("screen_plate", "body.screen_plate", m(332.33), yp(64.49), -1.15, parent="body", on_top=True)
P.put("screen", "console.screen", (m(329.38), drw(yp(60.02), "MAN", "plan", 0.3)), "console", "Screen, 7 inch", manual_ref=1)
P.place("nav_well", "console.nav_well", m(504.52), yp(64.87), -4.6, parent="body", on_top=True)
P.place("nav_light", "console.nav_light", m(504.52), yp(64.87), -3.0, parent="console.nav_well", on_top=True)
# ---- places: controls ------------------------------------------------------------------------------------------------------
Y = lambda y: drw(yp(y), "MAN", "plan" if y > 131.4 else f"{y} on the leaning face", 0.25)


def put(part, id, x, y, sec, name, **kw):
    P.put(part, id, (m(x), Y(y)), sec, name, **kw)


for n, dx in ((1, 0), (2, DX)):
    d = f'deck_{"left" if n == 1 else "right"}'
    X = lambda x: round(x + dx, 2)
    P.place("jog_ring", f"{d}.jog_ring", m(X(116.74)), m(213.55), -3.0, parent="body", on_top=True)
    P.place("jog_plate", f"{d}.jog_plate", m(X(116.74)), m(213.55), 20.0, parent=f"{d}.jog", on_top=True)
    put("jog_rim", f"{d}.jog", X(116.74), 213.55, d, f"Jog wheel {n}", manual_ref=41)
    put("key_slip", f"{d}.slip", X(24.3), 165.75, d, "SLIP", cap_text="SLIP", manual_ref=40)
    put("key_slip", f"{d}.rev", X(24.3), 252.7, d, "REV", cap_text="REV", manual_ref=39)
    put("key_deck_blue", f"{d}.vinyl", X(24.38), 282.1, d, "VINYL", cap_text="VINYL", manual_ref=38)
    for i, (x, t) in enumerate(((15.17, "<"), (33.34, ">"))):
        put(
            "key_small",
            f'{d}.track_{"prev" if not i else "next"}',
            X(x),
            311.5,
            d,
            "TRACK " + ("previous" if not i else "next"),
            cap_text=t,
            manual_ref=37,
        )
    put("key_shift", f"{d}.shift", X(24.3), 335.1, d, "SHIFT", cap_text="SHIFT", manual_ref=36)
    put("key_cue", f"{d}.cue", X(24.4), 361.45, d, "CUE", cap_text="CUE", manual_ref=35)
    put("key_play", f"{d}.play", X(24.4), 395.45, d, "PLAY/PAUSE", cap_icon="play", manual_ref=34)
    put("scrub_strip", f"{d}.scrub", X(116.74), 311.5, d, "SCRUB strip")
    for i, (x, t) in enumerate(zip((65.65, 99.76, 133.72, 167.67), ("HOTCUES", "LOOP", "SLICER", "ROLL"))):
        put(
            "key_mode_pink" if i else "key_mode_green",
            f"{d}.mode_{t.lower()}",
            X(x),
            335.3,
            d,
            t + " pad mode",
            cap_text=t,
            manual_ref=49 + i,
        )
    for i in range(8):
        put(
            "pad",
            f"{d}.pad_{i + 1}",
            X((65.65, 99.76, 133.72, 167.67)[i % 4]),
            (361.4, 395.45)[i // 4],
            d,
            f"Pad {i + 1}",
            manual_ref=53,
        )
    put(
        "pitch_cap",
        f"{d}.pitch",
        X(209.15),
        213.7,
        d,
        "PITCH",
        slot=dict(x=X(209.15), y0=163.4, y1=264.1, w=3.1),
        label="PITCH",
        manual_ref=42,
    )
    for i, (x, t) in enumerate(((200.44, "-"), (218.23, "+"))):
        put(
            "key_small",
            f'{d}.bend_{"minus" if not i else "plus"}',
            X(x),
            289.15,
            d,
            "Pitch bend " + t,
            cap_icon="minus" if not i else "plus",
            manual_ref=43,
        )
    for i, (y, t) in enumerate(
        ((311.4, "KEYLOCK"), (333.9, "MASTER"), (356.4, "SYNC"), (378.9, "BPM MODE"), (401.4, "QUANTIZE"))
    ):
        put(
            "key_deck_blue" if t == "MASTER" else "key_deck",
            f'{d}.{t.lower().replace(" ", "_")}',
            X(209.18),
            y,
            d,
            t,
            cap_text=t,
            manual_ref=44 + i,
        )
for i, y in enumerate((31.2, 64.8)):
    put("usb_port", f"console.usb_{i + 1}", 24.21, y, "console", f"USB {i + 1} slot", label=f"USB {i + 1}", manual_ref=29)
    put("key_mini", f"console.usb_stop_{i + 1}", 46.28, y + 0.15, "console", f"USB {i + 1} stop", cap_icon="eject", manual_ref=29)
put("key_console", "console.usb_rec", 24.2, 98.25, "console", "USB REC", cap_text="USB REC", manual_ref=30)
for i, x in enumerate((78.7, 116.25)):
    put("knob_yellow", f"mic.high_{i + 1}", x, 31.38, "mic", f"MIC {i + 1} HIGH", label="HIGH", manual_ref=32)
    put("knob_yellow", f"mic.low_{i + 1}", x, 64.88, "mic", f"MIC {i + 1} LOW", label="LOW", manual_ref=32)
    put("knob_white", f"mic.volume_{i + 1}", x, 98.1, "mic", f"MIC {i + 1} VOLUME", label="VOLUME", manual_ref=33)
    put("key_mini", f"mic.on_{i + 1}", (56.7, 138.25)[i], 106.95, "mic", f"MIC {i + 1} ON", cap_text="ON", manual_ref=31)
for y, t, r in ((31.35, "MASTER", 16), (64.88, "BOOTH", 18), (98.1, "PHONES", 19)):
    put("knob_white", f"master.{t.lower()}", 175.69, y, "master", t, label=t, manual_ref=r)
put(
    "meter_master",
    "master.meter",
    152.7,
    57.09,
    "master",
    "Master level",
    leds=dict(
        columns=[149.0, 154.6],
        count=12,
        w=2.0,
        d=5.2,
        y0=yp(24.0),
        pitch=round(5.96 * CS, 3),
        colors=["#ee3333", "#ffbb33", "#ffbb33"] + ["#2ee85a"] * 9,
    ),
    manual_ref=17,
)
for i, (y, t) in enumerate(((24.9, "USB 1"), (44.9, "USB 2"), (64.9, "LINK"), (84.85, "MIDI"), (104.9, "SETTINGS"))):
    put(
        "key_console_blue" if not i else "key_console",
        f'console.{t.lower().replace(" ", "")}_key',
        213.19,
        y,
        "console",
        t + " source" if i < 4 else t,
        cap_text=t,
        manual_ref=11 + i,
    )
for i, (y, t) in enumerate(((24.9, "BROWSE"), (44.9, "PLAYLIST"), (64.9, "INFO"), (84.85, "VIEWS"))):
    put("key_console", f"browse.{t.lower()}", 453.0, y, "browse", t, cap_text=t, manual_ref=(4, 7, 8, 9)[i])
for i, x in enumerate((487.45, 521.5)):
    put("key_console", f"browse.load_{i + 1}", x, 24.9, "browse", f"LOAD {i + 1}", cap_text=f"LOAD {i + 1}", manual_ref=5 + i)
put("nav_knob", "browse.navigate", 504.52, 64.87, "browse", "NAVIGATE", label="NAVIGATE", manual_ref=2)
put("key_small", "browse.back", 504.45, 104.76, "browse", "Back", cap_icon="back", manual_ref=3)
for i, (x, t) in enumerate(((444.0, "-"), (462.0, "+"))):
    put(
        "key_small",
        f'browse.zoom_{"out" if not i else "in"}',
        x,
        104.76,
        "browse",
        "ZOOM " + t,
        cap_icon="minus" if not i else "plus",
        manual_ref=10,
    )
for id, x, y, r in (
    ("source", 562.05, 31.35, 59),
    ("effect", 602.0, 31.35, 60),
    ("parameter", 562.05, 64.88, 61),
    ("dry_wet", 602.0, 64.88, 62),
):
    put("knob_fx", f"fx.{id}", x, y, "fx", id.upper().replace("_", "/"), label=id.upper().replace("_", "/"), manual_ref=r)
for g, y, xs, r in (
    ("beat", 24.8, (628.5, 646.5), 63),
    ("bpm", 104.76, (569.0, 587.0), 66),
    ("grid", 104.76, (628.5, 646.5), 67),
):
    for i, x in enumerate(xs):
        put(
            "key_small",
            f'fx.{g}_{"minus" if not i else "plus"}',
            x,
            y,
            "fx",
            f"{g.upper()} " + "-+"[i],
            cap_icon="minus" if not i else "plus",
            manual_ref=r,
        )
put("key_console", "fx.on", 637.4, 46.8, "fx", "FX ON", cap_text="FX ON", manual_ref=64)
put("key_shift_fx", "fx.shift", 637.4, 69.85, "fx", "SHIFT", cap_text="SHIFT", manual_ref=65)
CH = ((3, 262.66), (1, 302.62), (2, 362.6), (4, 402.56))
for n, x in CH:
    for y, t, p, r in (
        (149.57, "GAIN", "knob_white", 20),
        (181.57, "HIGH", "knob_yellow", 21),
        (213.56, "MID", "knob_yellow", 21),
        (245.56, "LOW", "knob_yellow", 21),
        (277.52, "FX MIX", "knob_fxmix", 58),
    ):
        put(p, f'mixer.{t.lower().replace(" ", "_")}_{n}', x, y, "mixer", f"{t}, channel {n}", label=t, manual_ref=r)
    put("key_cue_mix", f"mixer.cue_{n}", x, 299.6, "mixer", f"CUE, channel {n}", cap_text="CUE", manual_ref=22)
    put("assign_switch", f"mixer.assign_{n}", x, 314.5, "mixer", f"Crossfader assign, channel {n}", label="THRU", manual_ref=24)
    put(
        "fader_cap",
        f"mixer.fader_{n}",
        x,
        355.35,
        "mixer",
        f"Channel fader {n}",
        slot=dict(x=x, y0=332.8, y1=377.7, w=3.0),
        label=str(n),
        manual_ref=25,
    )
    put(
        "meter_channel",
        f"mixer.meter_{n}",
        {3: 243.36, 1: 283.36, 2: 382.2, 4: 422.2}[n],
        189.6,
        "mixer",
        f"Level, channel {n}",
        leds=dict(
            columns=[{3: 243.36, 1: 283.36, 2: 382.2, 4: 422.2}[n]], count=16, w=2.6, d=5.1, y0=144.6, pitch=6.0, colors=LED
        ),
        manual_ref=27,
    )
put("key_cue_mix", "mixer.cue_master", 332.6, 299.6, "mixer", "MASTER cue", cap_text="MASTER", manual_ref=23)
for i, (y, t) in enumerate(((181.55, "FILTER"), (202.85, "CHOP"), (224.2, "NOISE"), (245.6, "FLANGER"))):
    put("key_fast", f"mixer.fast_{t.lower()}", 332.6, y, "mixer", "FAST FX " + t, cap_text=t, manual_ref=54 + i)
put("key_line1", "mixer.line_1", 323.2, 141.8, "mixer", "LINE 1", cap_text="LINE 1", manual_ref=28)
put("key_line2", "mixer.line_2", 342.2, 141.8, "mixer", "LINE 2", cap_text="LINE 2", manual_ref=28)
put(
    "crossfader_cap",
    "mixer.crossfader",
    332.8,
    410.45,
    "mixer",
    "Crossfader",
    slot=dict(y=410.45, x0=310.2, x1=355.3, w=3.4),
    manual_ref=26,
)
P.put(
    "jack35",
    "front.phones_35",
    (photo(53.6, "RV_UNDER+CDECK", "middle", 1), photo(48.3, "RV_UNDER+CDECK", "middle", 1)),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front",
)
P.put(
    "jack63",
    "front.phones_63",
    (photo(72.7, "RV_UNDER+CDECK", "middle", 1), photo(48.3, "RV_UNDER+CDECK", "middle", 1)),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="front",
)
YP = 39.3
yr = lambda z: round(YP, 2)


def rear(part, id, xv, z, name, **kw):
    P.put(
        part,
        "rear." + id,
        (m(round(665 - xv, 2), "rear elevation", 0.15), m(z, "rear elevation", 0.2)),
        "rear",
        name,
        face="rear",
        face_y=YP,
        **kw,
    )


rear("power_switch", "power", 118.43, 30.8, "POWER switch", label="POWER", manual_ref=68)
rear("iec", "ac_in", 162.44, 29.3, "AC IN", label="AC IN 100V -240V", manual_ref=69)
rear("rj45", "link", 204.4, 23.1, "LINK", label="LINK", manual_ref=70)
rear("usb_b", "midi", 235.3, 22.95, "MIDI", label="MIDI", manual_ref=71)
rear("xlr_out", "xlr_r", 272.4, 30.1, "MASTER OUTPUT R", label="R", manual_ref=72)
rear("xlr_out", "xlr_l", 310.4, 30.1, "MASTER OUTPUT L", label="L", manual_ref=72)
for t, xv, r in (
    ("master", 339.3, 73),
    ("booth", 353.3, 74),
    ("ch4", 413.3, 76),
    ("ch3", 427.3, 76),
    ("ch2", 487.3, 75),
    ("ch1", 501.3, 75),
):
    T_ = {"master": "MASTER OUTPUT", "booth": "BOOTH OUTPUT"}.get(t, "PHONO/LINE CH " + t[-1])
    lb = {"master": "MASTER", "booth": "BOOTH"}.get(t, "CH " + t[-1])
    rear("rca", f"{t}_l", xv, 37.75, T_ + " L", style="rca_white", label="L", manual_ref=r)
    rear("rca", f"{t}_r", xv, 23.8, T_ + " R", style="rca_red", label=lb, manual_ref=r)
for i, xv in enumerate((383.3, 457.3)):
    rear("ground_post", f"ground_{i + 1}", xv, 36.1, "Ground post " + ("CH 4, CH 3", "CH 2, CH 1")[i])
    rear(
        "phono_switch",
        f"phono_line_{i + 1}",
        xv + 0.1,
        24.0,
        "PHONO/LINE switch " + ("CH 4, CH 3", "CH 2, CH 1")[i],
        label="PHONO LINE",
        manual_ref=77 + i,
    )
rear("mic_combo", "mic_2", 529.25, 32.07, "MIC2 INPUT", label="MIC2 INPUT", manual_ref=80)
rear("mic_jack", "mic_1", 559.23, 23.8, "MIC1 INPUT", label="MIC1 INPUT", manual_ref=79)
for i, (xv, z) in enumerate(
    (
        (285.0, 39.2),
        (260.6, 21.3),
        (322.2, 39.2),
        (298.6, 21.3),
        (346.3, 30.8),
        (420.3, 30.8),
        (494.3, 30.8),
        (519.1, 43.7),
        (539.3, 20.7),
    )
):
    P.place(
        "screw_panel",
        f"rear.screw_{i + 1}",
        m(round(665 - xv, 2), "rear elevation", 0.2),
        YP,
        m(z, "rear elevation", 0.2),
        parent="body.lower",
        face="rear",
    )
# ---- printing --------------------------------------------------------------------------------------------------------------
WD = json.load(open(f"{RAW}/work/words.json"))
LC, LT = "#e8e8ea", "#0c0c0d"
box = lambda b: [b[0], yp(b[1]), b[2], yp(b[3])]


def say(t, b, **kw):
    P.text(t, box(b), "MAN", color=kw.pop("color", LC), **kw)


for i, t in {
    44: "MIC 1",
    45: "MIC 2",
    46: "MASTER OUTPUT",
    47: "FX",
    48: "BEAT",
    52: "NAVIGATE",
    53: "SOURCE",
    54: "EFFECT",
    55: "USB 1",
    56: "HIGH",
    57: "HIGH",
    58: "MASTER",
    61: "USB 2",
    62: "LOW",
    63: "LOW",
    64: "BOOTH",
    65: "PARAMETER",
    66: "DRY/WET",
    67: "BEAT GRID",
    71: "VOLUME",
    72: "VOLUME",
    73: "PHONES",
    74: "SORT",
    75: "ZOOM",
    76: "BPM",
    77: "GRID",
    81: "PITCH",
    83: "PITCH",
    84: "GAIN",
    85: "GAIN",
    86: "GAIN",
    87: "GAIN",
    89: "HIGH",
    90: "HIGH",
    91: "HIGH",
    92: "HIGH",
    95: "MID",
    96: "MID",
    97: "MID",
    98: "MID",
    99: "LOW",
    100: "LOW",
    101: "LOW",
    102: "LOW",
    106: "FX MIX",
    107: "FX MIX",
    108: "FX MIX",
    109: "FX MIX",
    110: "SCRUB",
    111: "SCRUB",
    117: "THRU",
    118: "THRU",
    119: "THRU",
    120: "THRU",
    125: "TRACK",
    126: "TRACK",
}.items():
    say(t, WD[i]["mm"])
say("FAST FX", [323.9, 263.7, 341.0, 266.7], italic=True)
for n, x in CH:
    say(str(n), [x - 1.9, 387.5, x + 1.9, 392.1])
    say("A", [x - 8.9, 305.5, x - 6.7, 307.6])
    say("B", [x + 7.0, 305.5, x + 8.9, 307.6])
    P.print("printed_dots", None or [x - 0.7, 308.0, x + 0.7, 309.4], "MAN", points=[[x, 308.7]], dot_mm=1.3, color=LC)
    for sx in (-1, 1):
        P.print(
            "printed_icon",
            [x + sx * 9.6 - 1.0, 312.3, x + sx * 9.6 + 1.0, 316.6],
            "MAN",
            icon="small triangle beside the switch",
            outline=[[x + sx * 10.6, 312.3], [x + sx * 8.8, 312.3], [x + sx * 9.0, 316.6]],
            color=LC,
        )


def path(pts, w=0.45, **kw):
    q = [[a, yp(b)] for a, b in pts]
    P.print(
        "printed_path" if len(q) > 2 else "printed_line",
        [min(a for a, _ in q) - w / 2, min(b for _, b in q) - w / 2, max(a for a, _ in q) + w / 2, max(b for _, b in q) + w / 2],
        "MAN",
        points=q,
        line_mm=w,
        color=kw.pop("color", LC),
        **kw,
    )


for q in (
    [[10.3, 46.5], [10.3, 20.5], [11.3, 19.5], [44.5, 19.5], [45.9, 21], [45.9, 25.2]],
    [[10.3, 103], [10.3, 54], [11.3, 53], [44.5, 53], [45.7, 54.5], [45.7, 58.2]],
    [[57.1, 93.5], [57.1, 15.2], [58.1, 14.2], [73, 14.2]],
    [[122.2, 14.2], [137, 14.2], [138, 15.2], [138, 93.5]],
    [[143.3, 14.2], [142, 15.4], [142, 95], [143.8, 96.9], [157, 96.9]],
    [[183.4, 14.2], [192, 14.2], [193, 15.2], [193, 44.8], [192, 45.9], [185.6, 45.9]],
    [[200.5, 14.2], [226, 14.2]],
    [[545.4, 80], [545.4, 15.2], [546.4, 14.3], [577, 14.3]],
    [[587, 14.3], [628, 14.3]],
    [[545.4, 104], [545.4, 90.6], [546.4, 89.6], [593.8, 89.6]],
    [[621.4, 89.6], [657.3, 89.6]],
    [[561.5, 105], [561.5, 96], [562.5, 95], [564.3, 95]],
    [[592.3, 95], [593.5, 95], [594.5, 96], [594.5, 105]],
    [[621.2, 105], [621.2, 96], [622.2, 95], [624, 95]],
    [[652, 95], [653.1, 95], [654.1, 96], [654.1, 105]],
    [[623.6, 74.5], [623.6, 62], [624.8, 60.9], [650, 60.9], [651.3, 62], [651.3, 74.5]],
):
    path(q)
for x in (453.0, 487.45, 521.5):
    path([[x - 13.8, 28.5], [x - 13.8, 15], [x - 12.8, 14], [x - 10.6, 14]])
    path([[x + 10.6, 14], [x + 12.8, 14], [x + 13.8, 15], [x + 13.8, 28.5]])


def pill(t, x, y, w, h, s, **kw):
    r = h / 2
    o = [
        [round(x + sx * (w / 2 - r) + r * math.sin(math.radians(a)), 2), yp(y - r * math.cos(math.radians(a)))]
        for sx, a0 in ((1, 0), (-1, 180))
        for a in range(a0, a0 + 181, 30)
    ]
    P.print(
        "printed_icon",
        [x - w / 2, yp(y - r), x + w / 2, yp(y + r)],
        "MAN",
        icon="white pill behind the word " + t,
        outline=o,
        color="#dcdde0",
    )
    lw = min(w - h * 0.6, len(t) * s * 0.78)
    P.text(t, [x - lw / 2, yp(y - s / 2), x + lw / 2, yp(y + s / 2)], "MAN", color=LT, **kw)


for t, x in (("SEARCH", 453.0), ("FOCUS 1", 487.45), ("FOCUS 2", 521.5)):
    pill(t, x, 14.1, 21.2, 3.9, 2.0)
for t, x in (("-10", 568.4), ("+10", 586.9), ("-10", 627.9), ("+10", 646.4)):
    pill(t, x, 95.0, 9.0, 3.9, 1.9)
JX, JY = 116.74, 213.55


def arc(c, r, a, col=LC, **kw):
    ro = r
    P.print(
        "printed_arc",
        [c[0] - ro, yp(c[1] - ro), c[0] + ro, yp(c[1] + ro)],
        "MAN",
        centre=[c[0], yp(c[1])],
        r_outer=ro,
        arcs=a,
        color=col,
        **kw,
    )


for dx in (0, DX):
    for t, x, w in (
        ("SAMPLER", 65.65, 20.4),
        ("SAMPLE BANK", 99.76, 21.4),
        ("LOOP SLICER", 133.72, 19.6),
        ("KEYPLAY", 167.67, 20.4),
    ):
        pill(t, x + dx, 325.6, w, 3.8, 1.9)
        path([[x + dx - 13.8, 338], [x + dx - 13.8, 326.5], [x + dx - 12.8, 325.5], [x + dx - w / 2, 325.5]])
        path([[x + dx + w / 2, 325.5], [x + dx + 12.8, 325.5], [x + dx + 13.8, 326.5], [x + dx + 13.8, 338]])
    for t, x in (("/2", 14.8), ("x2", 33.0)):
        pill(t, x + dx, 301.7, 8.6, 3.6, 1.8)
    path([[7.8 + dx, 311.5], [7.8 + dx, 303.5], [9.2 + dx, 302], [10.5 + dx, 302]])
    path([[37.4 + dx, 302], [39.3 + dx, 302], [40.7 + dx, 303.5], [40.7 + dx, 311.5]])
    path(
        [
            [10.2 + dx, 335],
            [11.4 + dx, 330.5],
            [14.6 + dx, 327.4],
            [17.5 + dx, 326.6],
            [31.3 + dx, 326.6],
            [34.2 + dx, 327.4],
            [37.4 + dx, 330.5],
        ],
        0.6,
    )
    arc((24.4 + dx, 361.45), 16.9, [dict(a0=-130, a1=-26, w0=0.2, w1=0.6), dict(a0=26, a1=130, w0=0.6, w1=0.2)])
    P.print(
        "printed_arc_text",
        [16 + dx, 343.4, 32.8 + dx, 347.6],
        "MAN",
        centre=[24.4 + dx, 361.45],
        r_mm=16.2,
        from_deg=-24,
        to_deg=24,
        size_mm=1.8,
        text="SET GRID",
        color=LC,
        note="black letters on a bent white pill, 16 to 18 mm from the middle of the key",
    )
    arc(
        (JX + dx, JY),
        86.2,
        [dict(a0=258, a1=283, w0=0.2, w1=0.5), dict(a0=318, a1=336, w0=0.5, w1=0.2)],
        note="two thin arrows round the jog; heads at 284 and 317 degrees",
    )
    say("-", [220.0 + dx, 165.6, 222.4 + dx, 166.6])
    say("+", [219.3 + dx, 260.3, 222.1 + dx, 263.4])
    for o in ([[220.6, 160.0], [219.4, 162.2], [221.8, 162.2]], [[220.6, 268.0], [219.4, 265.8], [221.8, 265.8]]):
        P.print(
            "printed_icon",
            [219.4 + dx, min(b for _, b in o), 221.8 + dx, max(b for _, b in o)],
            "MAN",
            icon="arrow of the pitch scale",
            outline=[[a + dx, b] for a, b in o],
            color=LC,
        )
    L = []
    for i in range(13):
        for s in ((-1, 1) if i else (1,)):
            y = 213.7 + s * i * 3.88 if i else 213.7
            for a, b in (((201.5, 207.2), (211.0, 216.8)) if not i else ((203.6, 207.2), (211.0, 214.8))):
                L.append([a + dx, round(y, 2), b + dx, round(y, 2)])
    for y in (163.3, 264.1):
        L += [[201.5 + dx, y, 216.8 + dx, y]]
    P.print("printed_lines", [201.5 + dx, 163.1, 216.8 + dx, 264.3], "MAN", points=L, line_mm=0.35, color=LC)
    CV = [
        [
            round(JX + dx - 43.8 + 2.0 * i, 2),
            309.9,
            round(JX + dx - 43.8 + 2.0 * i - (0.7 if i < 22 else -0.7 if i > 22 else 0), 2),
            311.55,
        ]
        for i in range(45)
    ]
    P.print(
        "printed_lines",
        [73.0 + dx, 309.9, 160.5 + dx, 313.2],
        "MAN",
        points=[q for a in CV for q in (a, [a[2], a[3], a[0], 313.2])],
        line_mm=0.3,
        color="#a8a8ac",
        on=f'deck_{"right" if dx else "left"}.scrub',
    )
for n, x in CH:
    pts = [[x - 12.1, y, x + 12.1, y] for y in (332.98, 355.35, 377.7)] + [
        [a, y, b, y] for y in (339.05, 344.5, 349.9, 360.7, 366.05, 371.5) for a, b in ((x - 8.2, x - 1.8), (x + 1.8, x + 8.2))
    ]
    P.print("printed_lines", [x - 12.1, 332.7, x + 12.1, 378.0], "MAN", points=pts, line_mm=0.45, color=LC)
    side = -1 if n in (3, 1) else 1
    mx = {3: 243.36, 1: 283.36, 2: 382.2, 4: 422.2}[n]
    path([[mx - side * 2.0, 136.7], [mx + side * 2.8, 136.7], [mx + side * 3.8, 137.7], [mx + side * 3.8, 240.5]], 0.35)
XL = [[x, a, x, b] for x in (310.1, 332.8, 355.3) for a, b in ((398.3, 408.4), (412.4, 422.3))] + [
    [x, a, x, b] for x in (315.75, 321.35, 326.95, 338.6, 343.95, 349.45) for a, b in ((402.0, 408.4), (412.4, 418.2))
]
P.print("printed_lines", [309.8, 398.3, 355.6, 422.3], "MAN", points=XL, line_mm=0.45, color=LC, level=0.05)
for s in (-1, 1):
    a = lambda x: 332.85 + s * x
    for y0, y1 in ((187.3, 197.8), (208.3, 219.4), (229.6, 240.8), (251.0, 262.0)):
        for d in (1.9, 3.4):
            path([[a(d), y0], [a(d), y1]], 0.4)
    path([[a(1.9), 268], [a(1.9), 275], [a(3.0), 277], [a(5.2), 277.75], [a(19.8), 277.75]], 0.4)
    path([[a(3.4), 269], [a(3.4), 274], [a(4.4), 275.8], [a(6), 276.4], [a(17.3), 276.4]], 0.3)
path([[278, 277.75], [292, 277.75]], 0.3)
path([[373, 277.75], [387, 277.75]], 0.3)
path([[280.2, 299.7], [291.2, 299.7]], 0.35)
path(
    [
        [314.2, 299.7],
        [319.6, 299.7],
        [320.6, 298.7],
        [320.6, 295.8],
        [321.8, 294.5],
        [343.5, 294.5],
        [344.6, 295.8],
        [344.6, 298.7],
        [345.6, 299.7],
        [351.4, 299.7],
    ],
    0.35,
)
path([[374.2, 299.7], [390, 299.7]], 0.3)
path(
    [[303.4, 128.5], [331.3, 156.4], [332.6, 157.1], [333.9, 156.4], [361.7, 128.5]],
    0.5,
    color="#2f2f33",
    note="moulded groove, not a print",
)


def ticks(x, y, marks, arcs, r0=10.2, r1=13.1):
    P.print(
        "printed_ticks", [x - r1, yp(y - r1), x + r1, yp(y + r1)], "MAN", centre=[x, yp(y)], r0=r0, r1=r1, marks=marks, color=LC
    )
    arc((x, y), 8.95, arcs)


EQ = (
    [[0, 0.9]] + [[s * a, 0.35] for a in (30, 60, 90, 132) for s in (-1, 1)],
    [dict(a0=0, a1=132, w0=0.15, w1=1.0), dict(a0=-132, a1=0, w0=1.0, w1=0.15)],
)
LV = ([[s * a, 0.4] for a in (30, 60, 90, 120, 142) for s in (-1, 1)] + [[0, 0.4]], [dict(a0=-142, a1=142, w0=0.15, w1=1.1)])
for n, x in CH:
    ticks(x, 149.57, *LV)
    [ticks(x, y, *EQ) for y in (181.57, 213.56, 245.56, 277.52)]
for x in (78.7, 116.25):
    ticks(x, 31.38, *EQ)
    ticks(x, 64.88, *EQ)
    ticks(x, 98.1, *LV)
for y in (31.35, 64.88, 98.1):
    ticks(175.69, y, *LV)
for x in (562.05, 602.0):
    ticks(x, 64.88, *LV)
    arc((x, 31.35), 8.95, [dict(a0=-152, a1=152, w0=0.6, w1=0.6)])
arc((504.52, 64.87), 25.9, [dict(a0=-144, a1=-24, w0=0.15, w1=0.9), dict(a0=24, a1=144, w0=0.9, w1=0.15)])
for dx in (0, DX):
    for i in range(8):
        x, y = (65.65, 99.76, 133.72, 167.67)[i % 4] + dx, (361.4, 395.45)[i // 4]
        P.text(
            str(i + 1),
            [x - 10.0, y - 10.1, x - 6.6, y - 5.2],
            "MAN",
            color=LC,
            on=f'deck_{"right" if dx else "left"}.pad_{i + 1}',
        )
RX = lambda a, b: [round(665 - b, 2), None, round(665 - a, 2), None]
for t, c, z, w, h in (
    ("POWER", 118.4, 20.4, 14.3, 2.7),
    ("AC IN 100V -240V", 162.5, 45.4, 20.4, 1.9),
    ("~50-60Hz", 162.5, 43.1, 11.5, 1.7),
    ("LINK", 204.4, 35.8, 8.6, 2.7),
    ("MIDI", 235.3, 35.8, 8.3, 2.7),
    ("R", 272.3, 44.2, 2.4, 2.8),
    ("L", 310.3, 44.2, 2.0, 2.8),
    ("MASTER OUTPUT", 290.6, 14.6, 31.1, 2.4),
    ("OUTPUT", 346.3, 45.1, 10.5, 1.8),
    ("L", 346.3, 41.4, 2.0, 2.8),
    ("R", 346.3, 18.7, 2.6, 3.0),
    ("MASTER", 337.9, 14.9, 14.8, 2.4),
    ("BOOTH", 355.8, 14.9, 13.2, 2.4),
    ("PHONO LINE", 383.3, 14.9, 22.8, 2.4),
    ("CH 4", 413.2, 14.9, 8.4, 2.4),
    ("CH 3", 427.4, 14.9, 8.6, 2.4),
    ("L", 420.3, 41.4, 2.0, 2.8),
    ("R", 420.3, 18.7, 2.6, 3.0),
    ("PHONO LINE", 457.2, 14.9, 22.8, 2.4),
    ("CH 2", 487.3, 14.9, 8.6, 2.4),
    ("CH 1", 501.2, 14.9, 8.0, 2.4),
    ("L", 494.3, 41.4, 2.0, 2.8),
    ("R", 494.3, 18.7, 2.6, 3.0),
    ("MIC2 INPUT", 529.3, 14.9, 20.6, 2.4),
    ("MIC1 INPUT", 559.1, 14.9, 19.7, 2.4),
):
    P.text(
        t,
        [round(665 - c - w / 2, 2), round(z - h / 2, 2), round(665 - c + w / 2, 2), round(z + h / 2, 2)],
        "MAN",
        face="rear",
        color=LC,
        note="printed on the sunk socket panel, y 39.3",
    )
for a, b, zz in ((387.5, 408.3, 30.4), (432.0, 453.0, 30.4)):
    P.print(
        "printed_line",
        [round(665 - b, 2), zz - 0.2, round(665 - a, 2), zz + 0.2],
        "MAN",
        face="rear",
        points=[[round(665 - b, 2), zz], [round(665 - a, 2), zz]],
        line_mm=0.4,
        color=LC,
    )
_a = [math.radians(q) for q in range(180, -1, -20)]
P.print(
    "printed_icon",
    [84.9, 45.7, 91.7, 53.3],
    "RV_HIGH",
    face="front",
    icon="headphones",
    color=LC,
    note="white headphone sign right of the 6.35 mm socket: head band and two ear pads, read on the photo laid flat on the front wall, +- 0.4 mm",
    outlines=[
        [[round(88.3 + 3.3 * math.cos(q), 2), round(50.0 + 3.3 * math.sin(q), 2)] for q in _a]
        + [[round(88.3 + 2.4 * math.cos(q), 2), round(49.6 + 2.4 * math.sin(q), 2)] for q in _a[::-1]],
        [[85.0, 49.2], [86.0, 49.8], [87.1, 49.6], [87.1, 46.2], [86.6, 45.7], [85.8, 46.0], [85.0, 47.4]],
        [[91.6, 49.2], [90.6, 49.8], [89.5, 49.6], [89.5, 46.2], [90.0, 45.7], [90.8, 46.0], [91.6, 47.4]],
    ],
)


# letters and signs on the keys, read on the drawing (+- 0.3 mm)
def sign(on, name, polys, colour):
    q = [[[round(a, 2), yp(b)] for a, b in o] for o in polys]
    f = [c for o in q for c in o]
    P.print(
        "printed_icon",
        [min(a for a, _ in f), min(b for _, b in f), max(a for a, _ in f), max(b for _, b in f)],
        "MAN",
        icon=name,
        outlines=q,
        color=colour,
        on=on,
    )


bar = lambda x, y, w, h: [[x - w, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h]]
minus = lambda on, x, y: sign(on, "minus", [bar(x, y, 1.95, 0.48)], WHITE)
plus = lambda on, x, y: sign(on, "plus", [bar(x, y, 2.05, 0.48), bar(x, y, 0.52, 2.2)], WHITE)
for dx, d in ((0, "deck_left"), (DX, "deck_right")):
    sign(d + ".play", "play triangle", [[[20.2 + dx, 389.9], [31.0 + dx, 395.45], [20.2 + dx, 401.0]]], GREEN)
    minus(d + ".bend_minus", 200.44 + dx, 289.15)
    plus(d + ".bend_plus", 218.23 + dx, 289.15)
for a, x0, x1, y in (
    ("browse.zoom_out browse.zoom_in", 444.0, 462.0, 104.8),
    ("fx.bpm_minus fx.bpm_plus", 569.0, 587.0, 104.8),
    ("fx.grid_minus fx.grid_plus", 628.5, 646.5, 104.8),
    ("fx.beat_minus fx.beat_plus", 628.5, 646.5, 24.8),
):
    a = a.split()
    minus(a[0], x0, y)
    plus(a[1], x1, y)
for i, y in enumerate((31.4, 64.95)):
    sign(
        f"console.usb_stop_{i + 1}",
        "eject: triangle over a bar",
        [[[46.3, y - 2.0], [48.1, y - 0.2], [44.5, y - 0.2]], bar(46.3, y + 1.0, 1.9, 0.3)],
        WHITE,
    )
sign(
    "browse.back",
    "back: arrow bent to the left",
    [
        [[501.7, 103.2], [503.5, 101.8], [503.5, 104.6]],
        [
            [503.4, 102.8],
            [505.0, 103.0],
            [506.3, 103.8],
            [507.1, 105.0],
            [507.2, 106.9],
            [506.8, 106.9],
            [506.5, 105.3],
            [505.8, 104.3],
            [504.8, 103.7],
            [503.4, 103.6],
        ],
    ],
    WHITE,
)
key = lambda t, b, on: P.text(t, box(b), "MAN", color=LT, on=on, note="black letters on the lit key")
for i, t, on in (
    (88, "FILTER", "fast_filter"),
    (93, "CHOP", "fast_chop"),
    (94, "NOISE", "fast_noise"),
    (112, "CUE", "cue_3"),
    (113, "CUE", "cue_1"),
    (114, "MASTER", "cue_master"),
    (115, "CUE", "cue_2"),
    (116, "CUE", "cue_4"),
):
    key(t, WD[i]["mm"], "mixer." + on)
key("FLANGER", [325.4, 244.5, 339.9, 246.7], "mixer.fast_flanger")
key("LINE", [322.8, 137.3, 329.2, 139.3], "mixer.line_1")
key("1", [327.8, 140.9, 328.9, 143.2], "mixer.line_1")
key("LINE", [336.8, 137.3, 343.2, 139.3], "mixer.line_2")
key("2", [337.0, 140.9, 338.9, 143.2], "mixer.line_2")
P.brand([254.5, yp(110.6), 285.0, yp(119.2)], "MAN", "maker name on the screen plate")
P.brand([402.0, 404.8, 430.4, 415.2], "MAN", "V-CASE software sign")
P.brand([299.0, 64.5, 367.0, 84.9], "MAN", "maker name on the rear wall", face="rear")
P.brand([561.8, 44.8, 631.0, 62.5], "FRONT", "maker name on the front wall", face="front")
P.brand([175.0, 42.7, 246.5, 63.4], "LEFT", "maker name on the left end", face="left")
P.brand([177.7, 42.5, 247.5, 63.0], "RIGHT", "maker name on the right end", face="right")
# ---- proof -----------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("VDJ", "work/flat.json", note="straight-on picture with numbered dots")
for r in json.load(open(f"{RAW}/work/straight.json")):
    P.saved.append(r)  # the same photos with the bending of the lens taken out (own copies, only for the overlays)
for k, n, t in (
    ("RV_HIGH_S", "05", "high front view"),
    ("RV_ANGLE_S", "06", "from the front left"),
    ("RV_LIT_S", "36", "lit, high front view"),
    ("RV_TOP_S", "04", "from above"),
):
    P.source(
        k,
        f"work/straight_{n}.jpg",
        title="Review photo of a real unit: " + t + ", bending of the lens taken out",
        note="made from the photo at this address",
    )
    P.camera_file(
        k, f"work/cam-{n}.json", note="marks: printed words found by matching the drawing on the photo to a fraction of a pixel"
    )
P.gaps = [
    "Depth: the maker states 436 mm; drawing and photos give 430 mm from the rear lip to the front wall. Nothing that stands out 6 mm was found.",
    "No inside picture, exploded view, service manual or spare part was found: wall thickness, screw posts and boards are not known.",
    "No straight picture of the rear at more than 2 px per mm shows the upper part of the socket panel: the lip hides it. Places come from the manual, depth of the panel (39 mm) from two solved photos, +- 2 mm.",
    "Heights of keys (0.6 to 1.0), fader caps (21.7, 16.0) and the dish of the NAVIGATE knob are read on angled photos, +- 0.3 to 1.2 mm.",
    "Depth of the jog facets, thickness of deck plates and screen plate, and the USB sockets under their covers are estimates.",
    "The front reach of the narrow part of the rear box is hidden by the rear feet.",
    "Thomann, Gear4music, Juno, zZounds, Music Store, Guitar Center and manuals.plus turned the tool away; only links are kept. No used unit was found.",
    "Text on the rating label is not copied: warnings and maker name.",
    "The printed ring of the POWER and AC text could not be checked on a photo (hidden by the lip).",
]
P.brief = dict(
    summary="All-in-one 4-channel DJ system, 665 mm wide: flat black deck with two mirror-gloss deck plates and a grained mixer, a console that rises 10 degrees with a 7-inch screen, grey faceted jogs with a blue light ring, four large chrome feet.",
    start_from="pioneer-dj-xdj-rx2 (all-in-one with screen and big metal feet) and akai-force (sloping top).",
    new_shapes=[
        "Jog rim with 16 trapezoid and 16 triangle facets.",
        "Knob with a half slanted top and a pointer that runs down the side.",
        "Two triangular LINE keys.",
        "Stepped bottom boxes with 360 vent slots.",
    ],
)
P.play = [
    "PLAY/PAUSE and CUE start, stop and set the cue point; SYNC, MASTER, KEYLOCK, BPM MODE and QUANTIZE set tempo behaviour.",
    "Jog: top scratches when VINYL is lit, side bends. SCRUB strip moves quickly through the track.",
    "HOTCUES, LOOP, SLICER, ROLL choose what the eight pads do; with SHIFT: SAMPLER, SAMPLE BANK, LOOP SLICER, KEYPLAY.",
    "NAVIGATE turns and pushes through the list; LOAD 1 and LOAD 2 load a deck.",
    "FAST FX keys choose one effect, FX MIX sets its amount per channel.",
    "Assign switch: A, THRU or B side of the crossfader.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
