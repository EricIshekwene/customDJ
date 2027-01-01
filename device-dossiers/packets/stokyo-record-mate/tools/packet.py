"""Stokyo Record Mate RM-1B packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Numbers: pub = stated by the maker, 3p = shop, photo = measured on real photos. Three photos of the open unit (two of the cream RM-1, one of
the black RM-1B) were solved together as one camera set, five more (both sides, both ends, underside) against that result; the scale is
the published 220 x 385 mm. RM-1, RM-1B, RM-1C, the Turntable Lab editions and the Japanese ANABAS GP-N3R come from one mould: the RM-1B photo
fits the RM-1 geometry within 0.4 mm. Colours and printing are those of the black RM-1B."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "stokyo-record-mate"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
P.source(
    "SITE",
    "page/stokyoworld_record-mate-portable-record-player-black.html",
    title="Maker shop page of the RM-1B: size in inches, weight, colours",
)
P.source(
    "MAN",
    "page/manualshive_1426859.html",
    title="RM-1 user manual, 14 pages: text of p.6 (parts), p.9 (hanging holes), p.13 (specifications)",
)
P.source(
    "TLP",
    "page/turntablelab_stokyo-rm-1b-record-mate-portable-turntable.html",
    title="Turntable Lab page of the RM-1B: size, speaker, batteries, input",
)
P.source("DJT", "page/digitaldjtips_stokyo-record-mate.html", title="Digital DJ Tips review with the size and weight")
TT = "turntablelab_stokyo-rm-1b-record-mate-portable-turntable-black%d.jpg"
for k, f, t in (
    ("V1", "stokyoworld_RM-1_01.jpg", "Maker photo, RM-1, three-quarter from above"),
    ("V2", "stokyoworld_RM-1_02.jpg", "Maker photo, RM-1, straight from above, 3100 px"),
    ("V3", "stokyoworld_RM-1_03.jpg", "Maker close-up, RM-1, control panel, ribs, rest pin"),
    ("V4", "stokyoworld_RM-1_04.jpg", "Maker close-up, RM-1, speed lever corner"),
    ("V5", "stokyoworld_RM-1_05.jpg", "Maker close-up, RM-1, rear left corner with label plate and DC jack"),
    ("V6", "stokyoworld_RM-1_06.jpg", "Maker photo, RM-1, underside, straight, 3716 px"),
    ("V7", "stokyoworld_RM-1_07.jpg", "Maker close-up, RM-1, arm pivot and 45 adapter"),
    ("V8", "stokyoworld_RM-1_08.jpg", "Maker close-up, RM-1, record holder inside the lid"),
    ("V9", "stokyoworld_RM-1_09.jpg", "Maker photo, RM-1, lid closed"),
    ("B1", TT % 1, "RM-1B straight from above, 1800 px"),
    ("B2", TT % 2, "RM-1B close-up, control panel and arm pivot"),
    ("B3", TT % 3, "RM-1B close-up, head from the front, platter, stylus pocket"),
    ("B4", TT % 4, "RM-1B open, from the left"),
    ("B5", TT % 5, "RM-1B open, from the right"),
    ("S1", "stokyoworld_rm-1b-1.png", "Maker photo, RM-1B from above"),
    ("S4", "stokyoworld_rm-1b-4.jpg", "Maker close-up, RM-1B, stylus pocket"),
    ("S5", "stokyoworld_rm-1b-5.jpg", "Maker close-up, RM-1B, control panel"),
    (
        "T1",
        "turntablelab_stokyo-ttl-black-1_911dbc71-ae8f-4995-8d3d-76e00315199b.jpg",
        "Shop edition, black, straight from above",
    ),
    ("T2", "turntablelab_stokyo-ttl-black-2.jpg", "Shop edition, black, with holder and adapter"),
    ("T4", "turntablelab_stokyo-ttl-black-4.jpg", "Shop edition, black, right side, low, head on a record"),
    ("T5", "turntablelab_stokyo-ttl-black-5.jpg", "Shop edition, black, left side, rear part"),
    ("T6", "turntablelab_stokyo-ttl-black-6.jpg", "Shop edition, black, lid closed"),
    ("T7", "turntablelab_stokyo-ttl-black-7.jpg", "Shop edition, black, lever and platter"),
    ("T8", "turntablelab_stokyo-ttl-black-8.jpg", "Shop edition, black, corner of the closed lid"),
    ("T9", "turntablelab_stokyo-ttl-black-9.jpg", "Shop edition, black, underside"),
    ("T10", "turntablelab_stokyo-ttl-black-10.jpg", "Shop edition, black, lid from inside"),
    ("C1", "turntablelab_stokyo-ttl-clear-1.jpg", "Shop edition, clear, from above: speaker and wires visible"),
    ("C5", "turntablelab_stokyo-ttl-clear-5.jpg", "Shop edition, clear, left side, low"),
    ("C6", "turntablelab_stokyo-ttl-clear-6.jpg", "Shop edition, clear, head on a record, low"),
    ("C8", "turntablelab_stokyo-ttl-clear-8.jpg", "Shop edition, clear, underside: motor, boards, speaker, battery bay"),
    ("C9", "turntablelab_stokyo-ttl-clear-9.jpg", "Shop edition, clear, lid from inside"),
    ("C11", "turntablelab_stokyo-ttl-clear-11.jpg", "Shop edition: power adapter, holder, 45 adapter from above"),
    ("AE", "ascii_24e82009a070ea6c_f30f17.jpg", "Sister GP-N3R, closed: rear end and front end, straight"),
    ("AS", "ascii_d68b55aefbbcdaa5_f2e4f6.jpg", "Sister GP-N3R, closed: right side and left side, straight"),
    ("AB", "ascii_ebf0e7dae32cfbab_77fc47.jpg", "Sister GP-N3R, underside"),
    ("AL", "ascii_406911591b06d2ec_47d4dd.jpg", "Sister GP-N3R, lid closed, from above"),
    ("AT", "ascii_c893f795e3cfe08a_cc1ad2.jpg", "Sister GP-N3R, open, from above"),
    ("AI", "ascii_84ae2b9847514d65_9a83a5.jpg", "Sister GP-N3R, lid from inside, foam pad, empty 45 seat"),
    ("AD", "ascii_b9282dbf73033c7b_d68434.jpg", "Sister GP-N3R, battery bay open"),
    ("AH", "ascii_2521aa4ef1628b95_725492.jpg", "Sister GP-N3R, head straight from the front"),
    ("AW", "ascii_450e055d96ebe509_23c1c9.jpg", "Sister GP-N3R on a scale"),
    ("Y1", "yomuno_large-0b17699970a8fe58f99d76d21ab33d2d.jpg", "Sister GP-N3R, front right, low"),
    ("Y2", "yomuno_large-2709c39d598371927b193f865af8e8d8.jpg", "Sister GP-N3R, head on a record from the front"),
    ("Y7", "yomuno_large-fe96f5030fa188964537fc7524e3e248.jpg", "Sister GP-N3R, 7 inch record with the holder"),
    ("NEED", "stokyoworld_need1.jpg", "Maker photo, spare stylus ATN3600L"),
    ("PSU", "stokyoworld_20250709_154155.jpg", "Maker photo, spare power adapter"),
):
    P.source(k, f, title=t)

# ---- numbers with their source ---------------------------------------------------------------------------------------------
Q3 = "V1+V2+B1"
SD = "AE+AS"
ph = lambda v, how="three photos solved together", tol=0.5, src=Q3: photo(v, src, how, tol)
sd = lambda v, how="side and end photos solved together", tol=0.7, src=SD: photo(v, src, how, tol)
bo = lambda v, how="underside photo laid flat", tol=0.7: photo(v, "V6", how, tol)
li = lambda v, how="closed lid laid flat between its four corners", tol=0.8, src="V9": photo(v, src, how, tol)
ar = lambda v, how="arm fitted as one rigid piece in three photos", tol=0.8, src=Q3: photo(v, src, how, tol)
hd = lambda v, how="front view of the head, scaled by its width", tol=0.8, src="AH+C6": photo(v, src, how, tol)
ac = lambda v, how="loose piece from above, scaled by the 45 adapter", tol=1.2, src="C11": photo(v, src, how, tol)

# ---- small shapes ------------------------------------------------------------------------------------------------------------
R3 = lambda L: [[round(float(a), 3) for a in q] for q in L]


def arc(cx, cy, r, a0, a1, n=8, ry=None):
    return [
        [cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + (ry or r) * math.sin(math.radians(a0 + (a1 - a0) * k / n))]
        for k in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    a, b = w / 2 - r, d / 2 - r
    return R3(
        arc(cx + a, cy + b, r, 0, 90, n)
        + arc(cx - a, cy + b, r, 90, 180, n)
        + arc(cx - a, cy - b, r, 180, 270, n)
        + arc(cx + a, cy - b, r, 270, 360, n)
    )


disc = lambda dia, cx=0.0, cy=0.0, n=40: R3(arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1))
move = lambda L, dx, dy: R3([[a + dx, b + dy] for a, b in L])
rect = lambda x0, y0, x1, y1: R3([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
sol = lambda L, c, src, tol=0.5, **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)
BLACK, FIELD, SILV, WHITE = "#1b1b1d", "#1e1e20", "#c9cacc", "#e9e9ea"
CASE = dict(material="ABS (est)", colour=BLACK)

# ---- body ---------------------------------------------------------------------------------------------------------------------
W, D = pub(220, "MAN", '"About 220 W"', 1), ph(338.9, "case without the handle: rear wall to front wall", 0.8)
H = sd(52.8, "deck above the desk", 0.8)
FOOT = sd(7.0, "underside above the desk; it stands on two pads", 0.9)
CX, CY = 110.0, 169.45
A = lambda x, y, z=0.0: [round(x - CX, 3), round(y - CY, 3), round(z, 3)]
L_ = lambda pts: move(pts, -CX, -CY)
FEET = [("rear", 58.8, 20.0), ("front", 59.5, 327.8), ("bar", 148.4, 169.2)]
P.identity = dict(
    brand="Stokyo",
    model="Record Mate RM-1B",
    maker="Stokyo Co., Ltd. (Japan); edition of the ANABAS GP-N3R",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="on sale",
    naming='Show as "in the style of a portable record player"; never as the maker\'s product.',
    colours=["RM-1B black (this packet)", "RM-1 cream with red lid and red lower half", "RM-1C clear"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(4.0, "outer corners of the case", 1.0),
    published=dict(
        width_mm=W,
        depth_mm=pub(385, "MAN", '"385 D", the carry handle is part of it'),
        height_mm=pub(73, "MAN", "without the parts that stick out; the maker page rounds to 8.26 cm, a shop gives 80 mm"),
        weight_kg=pub(1.32, "SITE", "2 lb 15 oz; manual 1.3 kg without batteries"),
    ),
    measured=dict(
        depth_with_handle_mm=ph(383.7, "handle end at y -44.8", 0.8),
        seam_z_mm=sd(32.6, "line between the two halves"),
        height_with_lid_mm=sd(78.3, "top of the closed lid; 71.3 above the underside"),
        highest_point_open_mm=ar(81.5, "top of the arm at its pivot; the pivot is on a spring", 1.5),
        listed_size_note="381 x 216 x 82.6 mm in the shop list is the maker's 15 x 8.5 x 3.25 inch: the unit itself, not its box, rounded to quarter inches",
    ),
    feet=dict(
        count=3,
        centres_mm=[dict(x=a, y=b) for _, a, b in FEET],
        shape="two short raised pads and one long raised bar, moulded in the lower half",
    ),
    engine=dict(
        body_color=BLACK,
        face_color=BLACK,
        top_color=FIELD,
        legend_color=WHITE,
        legend_dim_color="#b9b9ba",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case, lid, handle",
        material="ABS (est)",
        finish="black; edges, flange and ribs satin, the flat fields of the deck with a leather-like grain",
        color=BLACK,
        src="B1+B3",
    ),
    dict(
        part="control panel and label plate",
        material="thin aluminium or foil plate (est)",
        finish="dark grey, fine brushing, white printing",
        color="#58595d",
        src="B2",
    ),
    dict(
        part="knob caps",
        material="aluminium insert in black plastic",
        finish="spun: light rays from the middle",
        color=SILV,
        src="V3",
    ),
    dict(
        part="platter",
        material="plastic or rubber-like (not stated)",
        finish="black, grained middle field, smooth ring grooves",
        color="#151517",
        src="T7",
    ),
    dict(part="tonearm", material="ABS (est)", finish="satin black", color="#19191b", src="V7"),
    dict(part="spindle, spring", material="steel", finish="bright", color="#cfcfd1", src="T7+V7"),
    dict(part="stylus", material="translucent white plastic", finish="satin", color="#eceae6", src="B3"),
]
P.specs = dict(
    drive="not stated by the maker; the clear edition shows a small motor at the front left corner of the platter",
    speeds="33 1/3 and 45 rpm",
    speed_control="rotary, SPEED ADJUST",
    platter_mm=ph(170.6),
    cartridge="Audio-Technica type AT-3600L, stylus ATN-3600L",
    tonearm="straight, moulded, bent head, tail block as weight",
    start="by itself: the platter turns when the arm is lifted (manual p.8)",
    speaker="10 cm, 8 ohm (Turntable Lab)",
    power="8 V DC 350 mA adapter or six D cells, 4 W",
    outputs="3.5 mm headphone and recording jack",
    weight_kg=1.32,
    hanging="can hang on two nails: holes 215 mm apart upright, 314 mm apart lying",
)
P.io = [dict(panel="top", what="headphones and recording 3.5 mm", count=1), dict(panel="left", what="DC input 8 V", count=1)]
P.check("depth over the handle on the solved photos (scale set by width and depth together)", 383.7, 385, "MAN", 0.6)
P.check("width of the case on the photos of the RM-1B", 219.4, 220, "MAN", 0.6)
P.check("hanging holes A and B on the underside photo (not used for the scale)", 213.4, 215, "MAN", 1.0)
P.check("hanging holes C and D on the underside photo (not used for the scale)", 316.3, 314, "MAN", 1.0)

# ---- case --------------------------------------------------------------------------------------------------------------------
VENTS = [(x, y) for y in (85.2, 145.2) for x in (89.5, 95.5, 101.5, 107.5, 113.5, 181.8, 187.8, 193.8, 199.8, 205.8)]
key = lambda x, y, dx, dy: [
    cut(cyl=[8.0, 4], at=A(x, y, -0.5)),
    cut(box=[abs(dx) + 4.3, abs(dy) + 4.3, 4], r=2.1, at=A(x + dx / 2, y + dy / 2, -0.5)),
]
P.part(
    "case_bottom",
    "Case, lower half",
    "chassis",
    dict(w=W, d=D, h=sd(25.6, "z 7.0 to the seam at 32.6")),
    dims=dict(
        corner_r=bo(4.5),
        wall_lean=sd(1.35, "each side is 1.35 further in at the bottom"),
        vent_w=bo(2.4),
        vent_l=bo(29.8),
        vent_pitch=bo(6.0),
        vent_count=photo(20, "V6", "four blocks of five slots", 0),
        screw_well_dia=bo(8.8),
        nail_hole_dia=bo(8.0),
        nail_slot_w=bo(4.3),
        hole_b_l=bo(16.0),
        battery_opening=bo(68.0, "y 249 to 317"),
        circle_field_dia=bo(26.6, "smooth sunk circle at x 46.5, y 42.5"),
        square_field=bo(24.2, "smooth sunk field x 35.3 to 59.5, y 58.7 to 99.5"),
        wall=est(2.3, "usual wall of a moulded case", 0.7),
    ),
    profile=sol(
        [
            dict(inset=[[2.4, 0], [1.6, 0.4], [1.35, 1.2], [0, 25.6]], w=220.0, d=338.9, r=4.5),
            cut(box=[214.5, 333.5, 24], r=3, at=[0, 0, 2.4]),
        ]
        + [cut(box=[2.4, 29.8, 5], at=A(x, y, -1)) for x, y in VENTS]
        + [cut(cyl=[8.8, 9], at=A(x, y, -1)) for x, y in ((15.5, 42.0), (186.0, 41.2), (171.0, 327.5))]
        + key(25.0, 11.5, -10.3, -0.3)
        + key(110.0, 21.2, 0, -10.2)
        + key(25.8, 328.0, -10.2, -0.2)
        + [cut(box=[8.0, 16.0, 5], r=3.95, at=A(110.0, 228.4, -1))]
        + [
            cut(
                xy=L_(
                    R3(
                        [[-5, 248.7], [74.8, 248.7]]
                        + arc(74.8, 254.0, 5.3, -90, 0, 6)
                        + arc(74.8, 312.0, 5.3, 0, 90, 6)
                        + [[-5, 317.3]]
                    )
                ),
                h=6,
                at=[0, 0, -2],
            ),
            cut(cyl=[8.8, 9], at=A(50.2, 329.0, -1)),
            cut(box=[4, 66.6, 17], at=A(0, 283.4, -2)),
            cut(cyl=[26.6, 0.7], at=A(46.5, 42.5, -0.4)),
            cut(box=[24.2, 40.8, 0.7], at=A(47.4, 79.1, -0.4)),
        ],
        "photo",
        "V6+AE+AS",
        0.8,
        base="7.0 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    finish="fine leather-like grain below, smooth walls",
    detail=[
        "Shallow tray; walls lean in slightly toward the bottom.",
        "Four blocks of five long vent slots left and right of the foot bar.",
        "Three key-shaped nail holes (A, C, D) and one long hole (B) to hang the unit on a wall.",
        "Raised letters and lines on the left half: a battery diagram with six cells and the word BATTERY, y 165 to 245.",
        "Smooth sunk circle and rectangle beside the rear pad.",
    ],
    refs=[
        ("V6", "whole underside, straight"),
        ("T9", "the same in black"),
        ("AS", "both long sides"),
        ("AE", "both ends"),
        ("C8", "inside seen through the clear one"),
    ],
    build=[
        "Rounded tray with the leaning walls.",
        "Cut vents, nail holes, screw wells and the battery opening from the lists.",
        "Raised battery diagram as a bump map.",
    ],
    unknown=["wall thickness and ribs inside", "exact lines of the battery diagram"],
    **CASE,
)
PX, PY = ph(109.5, "platter rings"), ph(240.4, "platter rings")
CORNER = R3([[-5, -5], [50.1, -5], [50.1, 25.0]] + arc(25.6, 25.0, 24.5, 0, 90, 10) + [[-5, 49.5]])
LV = (160.4, 281.4)
RECESS = R3(
    [[190.6, 277.6], [208.9, 283.2]]
    + arc(LV[0], LV[1], 48.2, 6, 84, 14)
    + [[162.7, 329.0], [156.6, 311.8]]
    + arc(109.5, 240.4, 87.0, 56, 26, 8)
)
FLOOR = R3(arc(109.5, 240.4, 89.0, 25, 57, 10) + arc(109.5, 240.4, 80.0, 57, 25, 10))
SLOT = R3(arc(LV[0], LV[1], 36.0, 9, 79, 12) + arc(LV[0], LV[1], 26.0, 78, 10, 12))
HX, HY, HA = 198.0, 181.7, 38.3  # middle of the front edge of the head at rest; its turn


def hp(r, f):  # head axes -> plan: r to its right, f forward
    c, s = math.cos(math.radians(HA)), math.sin(math.radians(HA))
    return [HX + r * c + f * s, HY - r * s + f * c]


POCKET = R3(
    [hp(-9.8, -18.3), hp(9.8, -18.3), hp(9.8, -9.8), hp(6.3, -9.8), hp(6.3, 0.5), hp(-6.3, 0.5), hp(-6.3, -9.8), hp(-9.8, -9.8)]
)
GX, GY = 135.4, 104.25
SPX, SPY = 147.4, 103.9


def front_y(x):
    q = 92.4**2 - (x - 109.5) ** 2
    return min(153.5, 240.4 - math.sqrt(q)) if q > 0 else 153.5


ribs = [round(74.75 + 5.05 * k, 3) for k in range(25)]
slots = []
for k in range(19):  # openings: between two ribs, ends cut by the circle
    x0 = 101.32 + 5.05 * k
    x1 = x0 + 2.4
    rad = 46.4
    if max(abs(x0 - SPX), abs(x1 - SPX)) >= rad - 2:
        continue
    v0, v1 = (math.sqrt(rad**2 - (x - SPX) ** 2) for x in (x0, x1))
    for a, b in ((0, 85.7), (88.9, 118.7), (122.0, 999)):
        q = [max(a, SPY - v0), max(a, SPY - v1), min(b, SPY + v1), min(b, SPY + v0)]
        if min(q[3] - q[0], q[2] - q[1]) > 0.4:
            slots.append(R3([[x0 - GX, q[0] - GY], [x1 - GX, q[1] - GY], [x1 - GX, q[2] - GY], [x0 - GX, q[3] - GY]]))
RINGF = R3(
    [[72.2 - GX, 56.4 - GY], [198.6 - GX, 56.4 - GY], [198.6 - GX, 153.6 - GY], [183.0 - GX, 153.6 - GY]]
    + [[x - GX, front_y(x) - GY] for x in range(178, 72, -7)]
    + [[72.2 - GX, 153.6 - GY]]
)
P.part(
    "case_top",
    "Case, upper half with the deck",
    "chassis",
    dict(w=W, d=D, h=sd(20.2, "z 32.6 to 52.8")),
    dims=dict(
        corner_r=ph(4.0, tol=1.0),
        flange_w=ph(3.7, "rim round the raised deck, the lid stands on it"),
        flange_step=photo(1.1, "V4", "deck above the rim", 0.5),
        platter_well_dia=ph(178.0),
        lip_outer_dia=ph(184.0),
        arm_well_dia=ph(30.0, tol=0.8),
        seat_dia=ph(41.0),
        latch_slot_w=ph(19.8),
        latch_slot_d=ph(5.3),
        hinge_opening_w=ph(19.8),
        hinge_opening_d=ph(3.6),
        label_step_z=ph(44.9, "corner plate lies 7.9 lower", 0.6),
        label_step_r=ph(24.5, tol=1),
        lever_recess_r=ph(48.2),
        lever_recess_depth=ph(2.8, tol=0.6),
        lever_slot_r0=ph(26.0, tol=0.7),
        lever_slot_r1=ph(36.0, tol=0.7),
        groove_y=ph(154.6, "line across the deck"),
        arm_well_depth=est(2.5, "seen at an angle", 1),
        platter_well_depth=est(8.0, "floor under the platter: hidden, closed as far as one can see past the rim", 4),
        lever_arc_r=ph(41.0, "fine engraved arc in the sunk field"),
        adapter_seat_depth=est(2.5, "seen at an angle", 1),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [0.6, 17.6], [1.1, 19.1]], w=220.0, d=338.9, r=4.0),
            dict(xy=L_(rr(210.9, 279.0, 3.0, 109.65, 194.9)), h=1.1, at=[0, 0, 19.1]),
            dict(xy=L_(rect(49.4, 0.6, 219.0, 55.4)), h=1.1, at=[0, 0, 19.1]),
        ]
        + [
            cut(xy=L_(CORNER), h=20, at=[0, 0, 12.0]),
            cut(xy=L_(rect(52.6, 3.2, 216.0, 46.5)), h=5, at=[0, 0, 19.0]),
            cut(cyl=[178.0, 9], at=A(109.5, 240.4, 15.4)),
            cut(cyl=[30.0, 9], at=A(46.9, 85.4, 17.7)),
            cut(cyl=[12.5, 30], at=A(46.4, 84.8, -2)),
            cut(cyl=[41.0, 9], at=A(35.3, 129.5, 17.7)),
            cut(xy=L_(RECESS), h=9, at=[0, 0, 17.4]),
            cut(xy=L_(POCKET), h=30, at=[0, 0, -2]),
            cut(box=[19.8, 5.3, 30], at=A(109.7, 52.35, 5)),
            cut(xy=L_(move(RINGF, GX, GY)), h=30, at=[0, 0, -2]),
            cut(box=[210.6, 0.7, 2], at=A(109.65, 154.6, 19.6)),
        ]
        + [cut(box=[19.8, 3.7, 30], at=A(x, 335.2, 3)) for x in (28.7, 190.9)]
        + [cut(box=[213.5, 332.0, 16.5], r=3, at=[0, 0, -0.5])]
        + [
            dict(xy=L_(rect(3.0, 3.0, 49.4, 49.4)), h=1.6, at=[0, 0, 10.5]),
            dict(rz=[[0, 10.6], [90.6, 10.6], [90.6, 16.0], [89.0, 16.0], [89.0, 12.2], [0, 12.2]], at=A(109.5, 240.4)),
            dict(xy=L_(FLOOR), h=1.8, at=[0, 0, 15.6]),
            cut(xy=L_(SLOT), h=30, at=[0, 0, -2]),
            cut(xy=L_(R3(arc(LV[0], LV[1], 41.3, 12, 78, 16) + arc(LV[0], LV[1], 40.8, 78, 12, 16))), h=2, at=[0, 0, 17.15]),
        ],
        "photo",
        Q3 + "+" + SD,
        0.7,
        base="32.6 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    finish="satin edges; grained fields left of the ribs, in front of them and on the front corners",
    detail=[
        "The deck stands about 1 mm above a narrow rim; the lid sits on that rim.",
        "The rear left corner is a step 7.9 mm lower with a quarter-round inner wall; the label plate lies there.",
        "A fine groove runs across the deck at y 154.6, in front of the ribs.",
        "Round dish for the arm post, round seat for the 45 adapter, T-shaped opening under the head for the stylus.",
        "Front right: a sunk field in the shape of a quarter ring with a curved slot for the speed lever.",
        "A slot behind the ribs takes the latch of the lid; two openings at the front take its hinge tongues.",
        "Raised letters 33, 45 and OFF round the lever.",
    ],
    refs=[
        ("V2", "whole deck, straight"),
        ("B1", "the same in black"),
        ("V1", "at an angle"),
        ("V4", "front right corner"),
        ("V5", "step of the rear left corner"),
        ("B3", "opening under the head"),
        ("Y1", "low view from the front"),
    ],
    build=[
        "Rounded box with the rim and the raised deck.",
        "Cut step, dishes, slots and openings from the lists.",
        "Grain by bump map on the flat fields.",
    ],
    unknown=["depth of the platter well", "ribs inside"],
    **CASE,
)
for i, x in ((0, 29.55), (1, 190.4)):
    s = "lr"[i]
    P.part(
        f"hinge_block_{s}",
        f'Hinge block, {"left" if s == "l" else "right"}',
        "chassis",
        dict(
            w=ph(26.1 if i == 0 else 26.4, "x 16.6 to 42.4 on the end photo", 0.6, "AE+V2"),
            d=ph(4.2, "stands out of the front wall to y 343.0", 0.6, "AE+V2"),
            h=sd(20.0, "z 32.6 to 52.6"),
        ),
        dims=dict(front_y=sd(343.0), corner_r=ph(1.0, tol=0.5)),
        profile=sol([dict(box=[26.2, 4.2, 20.0], r=0.9, bevel=0.6)], "photo", "AE+V2", 0.6, base="32.6 above the desk"),
        look=dict(type="chassis"),
        finish="satin",
        detail=[
            "Block on the front wall; together with the opening behind it, it makes the socket for a hinge tongue of the lid."
        ],
        refs=[("V4", "block and opening close up"), ("AE", "front end"), ("T7", "in black")],
        build=["Box with small rounded edges, one piece with the upper half."],
        **CASE,
    )
P.part(
    "platter_lip",
    "Raised lip round the platter",
    "ring",
    dict(dia=ph(184.0), h=photo(1.6, "Y1+V4", "above the deck", 0.6)),
    dims=dict(
        inner_dia=ph(178.0),
        gap_from_deg=ph(26, "open at the lever, degrees toward the player from the right", 2),
        gap_to_deg=ph(56, tol=2),
    ),
    profile=sol(
        [
            dict(rz=[[89.0, 0], [92.0, 0], [91.3, 1.1], [90.0, 1.6], [89.0, 1.5], [89.0, 0]]),
            cut(xy=R3([[0, 0]] + arc(0, 0, 100, 27, 56, 6)), h=5, at=[0, 0, -1]),
        ],
        "photo",
        Q3,
        0.6,
        base="deck",
    ),
    look=dict(type="ring"),
    finish="satin, catches the light",
    detail=["Low rounded lip; it stops at the sunk field of the speed lever."],
    refs=[("V1", "lip and gap"), ("V4", "its end at the lever"), ("Y1", "low view"), ("B1", "black")],
    build=["Revolve the profile, cut the gap."],
    **CASE,
)

# ---- ribs and speaker ----------------------------------------------------------------------------------------------------------
P.part(
    "rib_field",
    "Ribbed field with the speaker grille",
    "grille",
    dict(
        w=ph(126.4),
        d=ph(97.2),
        h=photo(
            4.0,
            "V1",
            "depth of the openings, rib top to lower edge: the visible side walls are 1.15 to 1.45 wide in a view where 1 of height moves 0.29 to 0.35",
            0.5,
        ),
    ),
    dims=dict(
        rib_above_deck=photo(1.0, "V3+V1", None, 0.4),
        rib_above_groove=photo(2.8, "V1", "outside the circle", 0.5),
        rib_top_w=ph(2.2, tol=0.3),
        rib_w=ph(2.6, "at the foot", 0.3),
        rib_pitch=ph(5.05, tol=0.03),
        rib_count=photo(25, "V2+B1", "counted", 0),
        slot_w=ph(2.4, tol=0.3),
        grille_dia=ph(92.8),
        cross_bar_w=ph(3.2, "two bars at y 87.3 and 120.35"),
        slot_rows=photo(3, "V2", "counted", 0),
    ),
    profile=sol(
        [dict(xy=RINGF, holes=slots, h=1.2)]
        + [
            dict(
                inset=[[0, 0], [0.1, 3.6], [0.45, 4.0]],
                w=2.6,
                d=round(front_y(x) - 57.2, 2),
                r=0.6,
                at=[round(x - GX, 3), round((front_y(x) + 57.2) / 2 - GY, 3), 0],
            )
            for x in ribs
        ],
        "photo",
        Q3,
        0.5,
        base="49.8 above the desk, 3.0 below the deck",
    ),
    look=dict(type="grille", style="ribs"),
    finish="satin; dark between the ribs",
    detail=[
        "25 parallel ribs from the rear to the front over the whole right part of the deck; toward the platter they end on a circle.",
        "Inside a circle of 93 mm the gaps between the ribs are open: the speaker sits below. Two bars cross the openings, as deep as the grooves.",
        "On the black unit the circle is hardly visible; on the cream one it stands out.",
    ],
    refs=[("V2", "ribs and openings, straight"), ("V3", "close-up"), ("B2", "black, close-up"), ("C1", "speaker behind them")],
    build=[
        "Sheet with the slots of the list, sunk so that its upper face is 1.8 below the deck.",
        "Put the 25 ribs on it; they rise 1.0 above the deck.",
    ],
    **CASE,
)
P.part(
    "speaker",
    "Speaker",
    "other",
    dict(dia=tp(100, "TLP", '"10 cm, 8 ohm"', 2), h=est(24.0, "not measured", 8)),
    dims=dict(cone_dia=photo(88.0, "C1", "dark cone behind the ribs", 4)),
    profile=dict(
        kind="revolve",
        base="25.5 above the desk",
        rz=[[0, 0], [20, 0], [20, 9], [46, 20], [50, 20], [50, 24], [44, 24], [40, 22.5], [16, 12], [12, 14.5], [0, 16]],
        c="est",
        src="C1+C8",
        tol=5,
    ),
    look=dict(type="grille"),
    material="steel basket, paper cone (est)",
    colour="#0b0b0c",
    finish="matt black cone",
    refs=[("C1", "cone through the ribs"), ("C8", "basket and magnet from below")],
    build=["Plain dark cone under the grille."],
    unknown=["true depth"],
)
P.part(
    "arm_rest",
    "Rest pin of the arm",
    "tonearm",
    dict(dia=ph(13.2, tol=0.5), h=ph(22.1, "tip at z 73.1, foot in the grooves", 1.0)),
    dims=dict(
        collar_dia=photo(9.6, "V3+T4", "top 8.2", 0.6),
        collar_h=photo(6.8, "T4", None, 0.8),
        pin_base_dia=photo(5.4, "T4+V3", None, 0.5),
        pin_tip_dia=photo(3.0, "T4", None, 0.5),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [6.6, 0], [6.6, 2.6], [4.9, 2.9], [4.2, 8.6], [0, 8.6]]),
            dict(
                rz=R3(
                    [[0, 8.6], [2.7, 8.6], [1.6, 20.6]]
                    + [[1.6 * math.cos(math.radians(t)), 20.6 + 1.5 * math.sin(math.radians(t))] for t in range(20, 91, 14)]
                ),
                colour="#111112",
            ),
        ],
        "photo",
        "V2+V3+T4",
        0.8,
        base="51.0 above the desk, 1.8 below the deck",
    ),
    look=dict(type="tonearm"),
    material="ABS collar, soft black pin (est)",
    colour=BLACK,
    finish="satin; the pin glossier",
    detail=["Stepped collar with a slim black cone on it, among the ribs. With the arm swung back it stands under the arm."],
    refs=[("V3", "close-up"), ("T4", "outline from the side"), ("B2", "black"), ("V2", "from above")],
    build=["Revolve both profiles."],
)
P.part(
    "guide_rail",
    "Curved rail beside the head",
    "other",
    dict(w=ph(15.0, "x 198.4 to 213.4"), d=ph(74.5, "y 87.8 to 162.3"), h=ph(2.4, tol=0.5)),
    dims=dict(rail_w=ph(2.9, tol=0.4)),
    profile=sol(
        [
            dict(
                xy=R3(
                    [
                        [a - 205.9, b - 125.05]
                        for a, b in (
                            (210.5, 87.8),
                            (213.4, 87.8),
                            (213.4, 121.8),
                            (211.9, 131.0),
                            (208.7, 141.6),
                            (205.0, 151.0),
                            (201.0, 162.3),
                            (198.4, 161.2),
                            (202.4, 149.9),
                            (206.0, 140.7),
                            (209.1, 130.4),
                            (210.5, 121.4),
                        )
                    ]
                ),
                h=2.4,
            )
        ],
        "photo",
        Q3,
        0.7,
        base="deck",
    ),
    look=dict(type="bezel"),
    finish="satin",
    detail=[
        "Raised rail along the right edge; toward the player it bends inward to the opening under the head. It guides the finger lift back to the rest."
    ],
    refs=[("V2", "from above"), ("V1", "at an angle"), ("B5", "black, from the right")],
    build=["Extrude the outline, round its top edge."],
    **CASE,
)
P.part(
    "pocket_post",
    "Post beside the stylus opening",
    "other",
    dict(w=photo(2.2, "B3+T4", None, 0.6), d=photo(6.0, "B3+V1", None, 1.0), h=photo(5.5, "T4", "against the rest pin", 1.2)),
    profile=sol(
        [dict(side=[[-3.0, 0], [3.0, 0], [2.0, 3.6], [0.4, 5.5], [-0.6, 5.5], [-3.0, 1.2]], w=2.2)],
        "photo",
        "B3+T4",
        1.0,
        base="deck",
    ),
    look=dict(type="bezel"),
    finish="satin",
    detail=["Two small wedges, left and right of the opening; the head comes to rest between them."],
    refs=[("T4", "both posts from the side"), ("B3", "both from the front"), ("V1", "cream")],
    build=["Extrude the outline."],
    **CASE,
)

# ---- control panel ---------------------------------------------------------------------------------------------------------------
PZ = 52.1
P.part(
    "top_cover",
    "Control panel",
    "plate",
    dict(w=ph(163.2), d=ph(43.1), h=est(0.5, "thin plate in a shallow pocket", 0.3)),
    dims=dict(corner_r=ph(0.6, tol=0.4), face_z=photo(PZ, "V3+V5", "about 0.7 below the edge round it", 0.6)),
    profile=sol(
        [
            dict(
                xy=rr(163.2, 43.1, 0.6),
                holes=[
                    disc(7.0, 110.2 - 134.3, 25.3 - 24.85, 24),
                    disc(7.0, 165.9 - 134.3, 25.1 - 24.85, 24),
                    disc(12.4, 200.9 - 134.3, 17.9 - 24.85, 36),
                ],
                h=0.5,
            )
        ],
        "photo",
        Q3,
        0.5,
        base="51.6 above the desk",
    ),
    look=dict(type="plate"),
    material="aluminium or metal-look plate (est)",
    colour="#58595d",
    finish="dark grey, brushed from left to right, white printing",
    detail=["Rectangular plate let into the rear of the deck."],
    refs=[("B1", "straight from above"), ("B2", "close-up"), ("S5", "close-up"), ("V3", "edge, cream unit")],
    build=["Flat plate with three round holes.", "Print from the assembly file."],
)
P.part(
    "label_plate",
    "Label plate, rear left",
    "label",
    dict(w=ph(45.2), d=ph(44.4), h=est(0.5, "thin plate", 0.3)),
    dims=dict(corner_r=ph(23.0, "inner corner", 1.0)),
    profile=sol(
        [dict(xy=R3([[-22.6, -22.2], [22.6, -22.2], [22.6, -0.8]] + arc(-0.4, -0.8, 23.0, 0, 90, 12) + [[-22.6, 22.2]]), h=0.5)],
        "photo",
        "B1+V2",
        0.6,
        base="44.7 above the desk",
    ),
    look=dict(type="plate"),
    material="aluminium or metal-look plate (est)",
    colour="#7b7d82",
    finish="grey, brushed; white printing",
    detail=[
        "Lies in the lowered corner, the corner toward the deck is a quarter circle.",
        "Printed: brand mark, line, PORTABLE PLAYER, MODEL RM-1B, by and the maker mark.",
    ],
    refs=[("B1", "whole plate"), ("V5", "at an angle"), ("B2", "right part")],
    build=["Flat plate; leave the two marks blank."],
)
KN = [
    [0, 0],
    [14.0, 0],
    [14.0, 0.9],
    [13.3, 2.0],
    [11.9, 3.1],
    [11.4, 3.3],
    [11.35, 4.0],
    [10.9, 9.3],
    [10.4, 10.1],
    [9.9, 10.1],
    [9.85, 9.7],
    [0, 9.7],
]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=ph(28.0, "skirt"), h=ph(10.1, "top at z 62.2", 0.8)),
    dims=dict(
        cap_dia=photo(22.8, "AE+V2", None, 0.5),
        top_dia=ph(20.8),
        disc_dia=ph(19.7),
        pointer_l=ph(6.8),
        pointer_w=ph(1.6, tol=0.3),
        skirt_h=photo(3.1, "AE+C5", None, 0.5),
        rib_pitch=photo(0.6, "V3", "very fine upright ribs on the wall", 0.2),
    ),
    profile=sol(
        [
            dict(rz=KN),
            dict(cyl=[19.7, 0.12], at=[0, 0, 9.68], colour=SILV, metal=True),
            dict(box=[1.6, 6.8, 0.5], r=0.75, at=[0, -6.9, 9.7], colour="#121213"),
        ],
        "photo",
        "V2+B1+AE+C5",
        0.6,
        base="panel",
    ),
    look=dict(type="knob", style="silver top"),
    material="black plastic, aluminium disc",
    colour="#121213",
    finish="gloss skirt, finely ribbed wall, spun disc",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual control", 30)),
    detail=[
        "Wide round skirt, slightly tapered wall with very fine ribs, bright disc sunk in a black rim.",
        "A black bar runs from the rim toward the middle.",
    ],
    refs=[("V3", "both knobs close up"), ("B2", "on the black unit"), ("C5", "from the side"), ("T5", "from the side, black")],
    build=["Revolve the profile.", "Disc with round-brushed metal, bar on top."],
)
P.part(
    "phones_jack",
    "Headphone jack 3.5 mm",
    "socket",
    dict(dia=ph(12.4), h=photo(1.0, "V3", "collar above the panel", 0.4)),
    dims=dict(nut_dia=ph(8.2, tol=0.5), hole_dia=pub(3.5, "MAN", "3.5 mm jack")),
    profile=sol(
        [
            dict(rz=[[4.1, 0], [6.2, 0], [6.2, 0.7], [5.8, 1.0], [4.4, 1.0], [4.1, 0.8], [4.1, 0]]),
            dict(
                rz=[[1.75, 0], [4.05, 0], [4.05, 0.5], [3.2, 0.9], [2.2, 0.8], [1.75, 0.4], [1.75, 0]],
                colour="#b9babc",
                metal=True,
            ),
            dict(cyl=[3.5, 0.05], colour="#040404"),
        ],
        "photo",
        "V2+V3+B1",
        0.5,
        base="panel",
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="plastic collar, nickel-plated sleeve",
    colour=BLACK,
    finish="satin collar, bright metal",
    standard="jack-3.5-panel",
    refs=[("V3", "close-up"), ("B1", "black"), ("V2", "from above")],
    build=["Shared 3.5 mm socket with a wide collar in case colour."],
)
P.part(
    "dc_jack",
    "Power socket 8 V",
    "socket",
    dict(w=sd(6.0, tol=0.6), hgt=sd(9.3, tol=0.7), protrude=est(0.6, "nearly level with the wall", 0.4)),
    dims=dict(
        hole_dia=photo(5.4, "T5", "against the block", 0.5),
        pin_dia=photo(1.8, "T5", None, 0.4),
        hole_below_middle=photo(0.6, "T5", None, 0.4),
    ),
    profile=sol(
        [
            dict(xy=rr(6.0, 9.3, 0.3), holes=[disc(5.4, 0, 0.6, 28)], h=0.6),
            dict(xy=rr(5.8, 9.1, 0.2), h=0.1, colour="#040404"),
            dict(cyl=[1.8, 0.5], at=[0, 0.6, 0.1], colour="#c9c9c6", metal=True),
        ],
        "photo",
        "AS+T5",
        0.6,
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#141415",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("T5", "black, close-up"), ("V5", "cream"), ("AS", "left side, straight")],
    build=["Shared barrel socket in an upright block; the seam runs through it."],
)
P.part(
    "lever",
    "Speed lever",
    "switch",
    dict(w=ph(11.1, "at its broad end"), d=ph(19.0), h=photo(6.6, "V4+Y1", "above the sunk field", 1.2)),
    dims=dict(root_w=ph(8.6), top_w=photo(5.6, "V4", "flat strip on top", 0.7)),
    profile=sol(
        [
            dict(
                xy=R3(
                    [
                        [-4.3, -7.5],
                        [-3.0, -9.3],
                        [3.0, -9.3],
                        [4.3, -7.5],
                        [4.4, -3.0],
                        [5.5, 8.6],
                        [4.7, 9.6],
                        [-4.7, 9.6],
                        [-5.5, 8.6],
                        [-4.4, -3.0],
                    ]
                ),
                h=3.4,
            ),
            dict(
                xy=R3([[-3.9, -7.3], [-2.8, -8.8], [2.8, -8.8], [3.9, -7.3], [3.0, -3.4], [3.0, 7.4], [-3.0, 7.4], [-3.0, -3.4]]),
                h=6.2,
            ),
            dict(box=[0.9, 9.5, 0.25], at=[0, 1.6, 6.2]),
        ],
        "photo",
        "V1+V2+V4",
        0.9,
        base="50.2 above the desk",
    ),
    look=dict(type="switch", style="lever"),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    detail=["Paddle with a rounded root over the slot; both long sides slope down from a flat middle strip with one fine line."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(62, "slot from 9 to 79 degrees less the width of the lever", 8),
        positions=["33", "OFF", "45"],
    ),
    refs=[("V4", "close-up"), ("T7", "black"), ("Y1", "low view"), ("V2", "from above")],
    build=["Extrude the outline, bevel both long sides to the middle strip."],
)

# ---- platter ------------------------------------------------------------------------------------------------------------------------
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=ph(170.6, tol=0.8), h=ph(6.0, "top at z 61.9; the lower edge is hidden behind the lip", 1.5)),
    dims=dict(
        groove_1_dia=ph(157.0, "smooth sunk ring near the edge"),
        groove_1_w=ph(1.9),
        groove_2_dia=ph(119.0),
        groove_2_w=ph(1.6),
        well_dia=ph(103.0, "edge of the lower middle field"),
        grain_dia=ph(95.0),
        hub_dia=ph(40.4),
        hub_hole_dia=ph(4.7),
        hub_hole_circle=ph(26.6),
        hub_z=ph(58.4, tol=1.0),
        well_depth=ph(2.4, tol=0.8),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [83.5, 0],
                    [84.6, 0.6],
                    [84.9, 3.2],
                    [85.3, 3.4],
                    [85.3, 4.6],
                    [84.5, 5.6],
                    [82.9, 6.0],
                    [79.4, 6.0],
                    [79.2, 5.4],
                    [77.7, 5.4],
                    [77.5, 6.0],
                    [60.3, 6.0],
                    [60.1, 5.5],
                    [58.9, 5.5],
                    [58.7, 6.0],
                    [51.5, 6.0],
                    [49.8, 3.8],
                    [47.5, 3.6],
                    [20.4, 3.6],
                    [20.2, 3.2],
                    [0, 3.2],
                ]
            )
        ]
        + [
            cut(cyl=[4.7, 4], at=[round(13.3 * math.cos(math.radians(a)), 3), round(13.3 * math.sin(math.radians(a)), 3), 1.4])
            for a in range(0, 360, 60)
        ],
        "photo",
        Q3 + "+Y1+T7",
        0.8,
        base="55.9 above the desk",
    ),
    look=dict(type="turntable_platter"),
    material="plastic with a rubber-like face (not stated)",
    colour="#151517",
    finish="matt outer band with fine grain, gloss grooves, coarse leather grain in the middle field, gloss black rim",
    detail=[
        "Seven-inch platter, no slip mat, no strobe dots.",
        "From outside to inside: rounded rim, groove, broad flat band, groove, narrow band, sloped step down, grained field, smooth hub disc with six blind holes.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[("T7", "close-up"), ("Y1", "low view with the profile"), ("B3", "grooves close up"), ("B1", "straight from above")],
    build=["Revolve the profile, cut the six holes.", "Two grains by bump map: fine on the band, coarse in the middle."],
    unknown=["underside and drive"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=photo(7.3, "Y1+V1", "black sleeve, against the ring of six holes", 0.4), h=ph(12.2, "tip at z 70.6", 1.0)),
    dims=dict(
        sleeve_h=photo(6.2, "Y1", "half of the visible length", 0.8),
        pin_dia=photo(4.45, "V2+V1+Y1", "steel tip", 0.3),
        neck_dia=photo(3.5, "V1+T7", "two ring grooves", 0.4),
        ring_count=photo(2, "V1+T7", "steel rings below the head", 0),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.65, 0], [3.65, 5.7], [3.2, 6.2], [0, 6.2]], colour="#121213"),
            dict(
                rz=[
                    [0, 6.0],
                    [2.2, 6.0],
                    [2.2, 7.0],
                    [1.75, 7.2],
                    [1.75, 7.9],
                    [2.2, 8.1],
                    [2.2, 9.0],
                    [1.75, 9.2],
                    [1.75, 10.0],
                    [2.2, 10.2],
                    [2.23, 11.8],
                    [1.85, 12.2],
                    [0, 12.2],
                ],
                colour="#cfcfd1",
                metal=True,
            ),
        ],
        "photo",
        "V1+V2+Y1+T7",
        0.7,
        base="58.4 above the desk",
    ),
    look=dict(type="spindle"),
    material="black plastic sleeve, steel pin",
    colour="#cfcfd1",
    finish="satin sleeve; pin bright, turned",
    detail=[
        "The lower half is a black sleeve that centres the record; a thinner steel pin with two ring grooves stands out of it.",
        "The record holder grips the grooves when the unit stands upright.",
    ],
    refs=[("Y1", "sleeve and pin"), ("T7", "pin from above"), ("T4", "outline from the side")],
    build=["Revolve both profiles."],
    unknown=["exact place of the grooves"],
)
P.part(
    "adapter_post",
    "Split post of the 45 adapter seat",
    "other",
    dict(dia=ph(7.2, tol=0.4), h=est(5.6, "its top is about level with the adapter", 1.2)),
    dims=dict(slot_w=ph(1.4, tol=0.4), foot_dia=photo(11.6, "B1+AT", "ring at its foot", 0.8)),
    profile=sol(
        [
            dict(rz=[[0, 0], [5.8, 0], [5.8, 0.6], [3.6, 0.8], [3.6, 5.0], [3.2, 5.6], [0, 5.6]]),
            cut(box=[12, 1.4, 5], at=[0, 0, 1.0]),
            cut(cyl=[3.0, 5], at=[0, 0, 1.0]),
        ],
        "photo",
        "V2+B1+V7",
        0.9,
        base="50.3 above the desk",
    ),
    look=dict(type="spindle"),
    finish="satin",
    detail=["Hollow post split from left to right; the adapter snaps on it."],
    refs=[("V7", "post in the hole of the adapter"), ("AI", "empty seat"), ("B1", "empty seat, black")],
    build=["Short tube with a slot."],
    **CASE,
)
wing = lambda t: arc(0, 0, 19.3, t - 28, t + 28, 8) + arc(
    9.5 * math.cos(math.radians(t + 60)), 9.5 * math.sin(math.radians(t + 60)), 3.6, t + 310, t + 170, 8
)
P.part(
    "adapter",
    "45 rpm adapter",
    "other",
    dict(dia=ph(38.6, tol=0.8), h=photo(6.0, "V7", "edge against its width", 0.8)),
    dims=dict(hole_dia=ac(8.1, tol=0.5), wing_deg=ac(56, "width of a wing at its rim", 3), waist_r=ac(5.9, tol=0.6)),
    profile=sol(
        [dict(xy=R3(wing(-90) + wing(30) + wing(150)), holes=[disc(8.1, n=28)], h=6.0, round=0.5)],
        "photo",
        "C11+V2+V7",
        0.7,
        base="50.3 above the desk",
    ),
    look=dict(type="ep_adaptor"),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    detail=["Three broad wings round a hub; hollow curves between them."],
    refs=[("C11", "straight from above"), ("V7", "in its seat"), ("V2", "in its seat, from above")],
    build=["Extrude the outline, round the edges by 0.5."],
)

# ---- tonearm ------------------------------------------------------------------------------------------------------------------------
AX, AY, AYAW = 45.87, 84.55, 29.73


def ap(b, a):  # arm axes -> plan: a along the arm from its pivot, b to the player side
    c, s = math.cos(math.radians(AYAW)), math.sin(math.radians(AYAW))
    return AX + a * c - b * s, AY + a * s + b * c


ARMC = dict(material="ABS (est)", colour="#19191b", finish="satin black")
P.part(
    "arm_spring",
    "Spring round the arm post",
    "tonearm",
    dict(
        dia=photo(8.3, "V7+C5", "against the block and the case", 0.6),
        h=photo(16.0, "C5+V7", "visible length, z 50 to 66; it changes with the load", 2),
    ),
    dims=dict(coil_pitch=photo(1.2, "C5", "8 coils on the visible length of about 9.5", 0.3)),
    profile=sol(
        [
            dict(
                rz=R3(
                    [[0, 0]]
                    + [q for k in range(13) for q in ([3.55, 1.25 * k], [4.15, 1.25 * k + 0.62])]
                    + [[3.55, 16.0], [0, 16.0]]
                )
            )
        ],
        "photo",
        "V7+C5",
        0.8,
        base="50.0 above the desk",
    ),
    look=dict(type="tonearm"),
    material="steel",
    colour="#b9b9bb",
    finish="bright wire",
    detail=["Tight coil; the whole arm sits springy on it and is pressed down a little by the closed lid."],
    refs=[("V7", "close-up"), ("C5", "from the side"), ("T5", "black")],
    build=["Helix of 1.2 mm wire, or the ringed profile."],
)
P.part(
    "arm_block",
    "Arm, pivot block",
    "tonearm",
    dict(w=ar(19.9), d=ar(24.7), h=photo(15.8, "V7+C5", "top lies at z 80.8 in the middle", 1.0)),
    dims=dict(
        cap_dia=ar(14.4, "ring line on top"),
        nose_w=ar(14.9),
        nose_chamfer=ar(4.7),
        side_hole_dia=photo(1.5, "V7+C5", "pin hole in both sides", 0.4),
        lean_deg=ar(2.9, "the arm falls toward the head at rest", 0.5),
    ),
    profile=sol(
        [
            dict(xy=R3([[-9.95, -12.2], [9.95, -12.2], [9.9, 7.8], [7.45, 12.5], [-7.45, 12.5], [-9.9, 7.8]]), h=17),
            cut(side=[[-20, 16.2], [20, 14.2], [20, 24], [-20, 24]], w=40),
            cut(rz=[[7.0, 14.0], [7.35, 14.0], [7.35, 19], [7.0, 19], [7.0, 14.0]]),
            dict(cyl=[14.0, 0.05], at=[0, 0, 15.2]),
        ]
        + [cut(cyl=[1.5, 2], at=[s * 9.0, 2.0, 9.5], axis=[s, 0, 0]) for s in (1, -1)],
        "photo",
        Q3 + "+V7",
        0.8,
        base="65.6 above the desk; the point is the pivot",
    ),
    look=dict(type="tonearm"),
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rear pin to the label of a record", 10)),
    detail=["Block with two cut front corners; a round cap line on top, a rounded shield with a pin hole in each side."],
    refs=[("V7", "close-up"), ("B1", "from above, black"), ("C5", "from the side")],
    build=["Extrude the outline, lean its top by 2.9 degrees."],
    **ARMC,
)
P.part(
    "arm_tail",
    "Arm, tail weight",
    "tonearm",
    dict(
        w=ar(21.0, "at its foot", 1.2),
        d=ar(30.0, "from the rear end to the pivot block", 1.0),
        h=photo(20.7, "C5+V7", "z 60.8 to 81.5", 1.2),
    ),
    dims=dict(strip_w=ar(12.3, "raised strip on top"), top_w=ar(18.4), neck_l=ar(5.8, "gap to the pivot block")),
    profile=sol(
        [
            dict(inset=[[0, 0], [1.3, 18.3], [4.3, 20.3]], w=21.0, d=24.4, r=0.5, at=[0, -2.8, 0]),
            dict(box=[12.3, 25.4, 14.7], at=[0, 2.3, 6.0]),
        ],
        "photo",
        Q3 + "+C5",
        1.0,
        base="60.8 above the desk; the point lies 27.2 behind the pivot",
    ),
    look=dict(type="tonearm"),
    detail=[
        "Block that widens downward; its upper edges are broad slopes beside a flat strip. The strip runs on to the pivot block."
    ],
    refs=[("V5", "end of the tail"), ("B1", "from above"), ("T5", "from the left"), ("C5", "from the left, clear unit")],
    build=["Leaning box plus the strip."],
    **ARMC,
)
TOP = [[13, 80.0], [160, 64.2]]
P.part(
    "arm_bar",
    "Arm, long bar",
    "tonearm",
    dict(
        w=ar(14.4, "at its foot near the pivot", 1.0),
        d=ar(147.5),
        h=ar(26.0, "z 54.0 to 80.0: it falls from the pivot to the head", 1.5),
    ),
    dims=dict(
        line_at=ar(128.0, "fine cross line on top, from the pivot", 1.0),
        top_w=ar(9.2),
        bottom_w=ar(9.9, "from 37 mm in front of the pivot on"),
        depth_at_pivot=photo(10.2, "C5+V7", None, 1.0),
        depth_at_head=photo(7.2, "C5+V7", None, 1.0),
    ),
    profile=sol(
        [
            dict(
                side=R3(
                    [
                        [y - 86.5, z - 54.0]
                        for y, z in ((12, 80.1), (160.5, 64.2), (160.5, 57.6), (150, 58.2), (40, 69.3), (16, 69.6), (12, 71))
                    ]
                ),
                w=15,
                within=dict(
                    xy=R3(
                        [
                            [x, y - 86.5]
                            for x, y in (
                                (-4.7, 11.9),
                                (4.7, 11.9),
                                (4.7, 16.2),
                                (7.2, 16.3),
                                (5.0, 37),
                                (4.8, 161),
                                (-4.8, 161),
                                (-5.0, 37),
                                (-7.2, 16.3),
                                (-4.7, 16.2),
                            )
                        ]
                    ),
                    h=40,
                    at=[0, 0, -5],
                ),
            ),
            cut(box=[12, 0.5, 2], at=[0, 41.5, 13.4]),
        ],
        "photo",
        Q3 + "+C5+V7",
        0.9,
        base="54.0 above the desk; the point lies 86.5 in front of the pivot",
    ),
    look=dict(type="tonearm"),
    detail=[
        "One moulded bar with sloping sides; near the pivot its foot flares out.",
        "A fine line runs across its top 128 in front of the pivot.",
        "A short neck and a fine step where it meets the block.",
    ],
    refs=[("B1", "from above"), ("V2", "from above"), ("V7", "from the side"), ("C5", "from the side")],
    build=["Extrude the side outline, cut it with the outline from above; lean the sides by about 3 degrees."],
    **ARMC,
)
HO = [[-7.9, 0], [7.9, 0], [7.9, -21.4], [6.7, -21.4], [6.4, -34.0], [5.2, -34.0], [5.2, -43.3], [-2.5, -43.3], [-8.4, -32.4]]
P.part(
    "head",
    "Head with finger lift",
    "tonearm",
    dict(w=ar(31.6, "finger lift included"), d=ar(43.3), h=hd(9.2, "z 55.9 to 65.1")),
    dims=dict(
        front_w=ar(15.8, tol=0.5),
        front_h=hd(7.4, tol=0.6),
        slot_w=hd(1.2, "fine groove over the middle and down the front", 0.3),
        slot_l=ar(12.4),
        lobe_step=photo(1.1, "V1+V2", "part behind the lift lies lower than the head", 0.5),
        lift_out=ar(15.3, "from the side of the head"),
        lift_w=ar(3.0, tol=0.5),
        lift_t=hd(2.2, tol=0.5),
        lift_lip_h=hd(3.7, "bent down at its end", 0.6),
        offset_deg=ar(22.0, "head against the arm", 1.0),
        wall=est(1.2, "seen from below", 0.4),
    ),
    profile=sol(
        [
            dict(
                xy=R3(HO),
                h=14,
                within=dict(side=[[-46, 0.8], [-46, 8.2], [-21.4, 7.2], [-21.4, 8.33], [0, 7.4], [0.35, 0], [-21.5, 0]], w=40),
            ),
            cut(xy=R3([[-6.7, -1.3], [6.7, -1.3], [6.7, -20.5], [5.0, -33.0], [-7.0, -31.0]]), h=5.6, at=[0, 0, -1]),
            cut(box=[1.2, 12.4, 2], at=[0, -6.2, 7.3]),
            cut(box=[1.2, 0.6, 12], at=[0, 0.3, -1]),
            dict(box=[16.6, 3.0, 2.2], r=0.4, at=[14.9, -22.7, 5.5]),
            dict(box=[1.0, 3.0, 3.7], at=[22.7, -22.7, 4.0]),
            dict(pts=[[6.4, 5.6], [15.0, 5.6], [8.0, 0.6], [6.4, 0.6]], d=1.4, at=[0, -22.7, 0]),
        ],
        "photo",
        Q3 + "+AH+C6",
        0.8,
        base="55.9 above the desk; the point is the middle of the front edge",
    ),
    look=dict(type="headshell", style="moulded"),
    detail=[
        "Hollow hood turned 22 degrees to the right; a side lobe fills the inner corner behind the lift.",
        "Straight finger lift to the right with its end bent down and a three-cornered web below.",
        "One fine groove runs over the middle of the top and down the front.",
    ],
    refs=[("AH", "straight from the front"), ("B3", "from the front, black"), ("C6", "low view"), ("V2", "from above")],
    build=["Extrude the outline, hollow it from below, add the lift."],
    unknown=["inside of the hood"],
    **ARMC,
)
P.part(
    "stylus",
    "Stylus body",
    "tonearm",
    dict(
        w=hd(11.0, "three photos give 9.8 to 12.3", 1.3, "AH+Y2+B3"),
        d=photo(12.0, "NEED+C6", "nearly as deep as wide", 1.8),
        h=hd(10.9, "z 45.0 to 55.9, needle included", 1.2),
    ),
    dims=dict(
        body_h=hd(9.3),
        needle_out=hd(1.6, tol=0.5),
        front_panel_h=hd(6.8, "raised front field"),
        nose_w=photo(4.8, "B3", "tab at the lower front edge", 0.8),
    ),
    profile=sol(
        [
            dict(box=[11.0, 11.3, 9.3], r=0.4, at=[0, 0.35, 1.6]),
            dict(box=[9.2, 0.6, 6.8], at=[0, 5.9, 4.1]),
            dict(box=[4.8, 1.8, 1.0], at=[0, 5.1, 2.2]),
            dict(box=[4.4, 3.2, 1.4], at=[0, 3.6, 0.9], colour="#111112"),
            dict(rz=[[0, 0], [0.35, 0.6], [0.35, 1.7], [0, 1.7]], at=[0, 4.4, 0], colour="#111112"),
        ],
        "photo",
        "AH+B3+NEED+C6",
        1.2,
        base="45.0 above the desk, at rest",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="translucent white plastic",
    colour="#eceae6",
    finish="satin",
    detail=[
        "White stylus of the ATN-3600L type; raised field with a round brand sign on its front (leave blank), the word PULL below it."
    ],
    refs=[("NEED", "spare stylus by itself"), ("B3", "in the head, from the front"), ("AH", "straight from the front")],
    build=["Box with the raised front field; short dark needle lever below."],
    unknown=["exact depth"],
)
P.part(
    "cartridge",
    "Cartridge body",
    "tonearm",
    dict(
        w=est(12.0, "mostly hidden in the hood", 2),
        d=photo(7.0, "C6+T4", "seen behind the white stylus", 2),
        h=photo(6.4, "C6", "below the hood", 1.5),
    ),
    profile=sol(
        [dict(box=[12.0, 7.0, 6.4], r=0.3), dict(box=[8.6, 1.2, 0.2], at=[0, -3.0, 6.4], colour="#c9b26a", metal=True)],
        "photo",
        "C6+T4",
        1.8,
        base="50.5 above the desk",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="plastic, metal pins",
    colour="#2a2a2c",
    finish="satin dark grey",
    detail=["Body of the AT-3600L type, plugged in from below; pins and wires stay inside the hood."],
    refs=[("C6", "body behind the stylus"), ("T4", "the same in black"), ("AH", "from the front, lifted")],
    build=["Plain block behind the stylus."],
    unknown=["pins and wires: hidden"],
)

# ---- handle -------------------------------------------------------------------------------------------------------------------------
ARML = R3(
    [
        [33.0, 0.6],
        [35.0, -3.0],
        [35.5, -7.0],
        [39.9, -44.0],
        [40.7, -44.8],
        [56.6, -44.8],
        [57.6, -43.9],
        [58.6, -2.0],
        [59.6, 0.6],
    ]
)
ARMR = R3([[219.8 - x, y] for x, y in ARML[::-1]])
hz = lambda L: R3([[x - CX, y + 22.1] for x, y in L])
BAR = rect(57.7, -43.9, 162.1, -30.7)
P.part(
    "handle_top",
    "Carry handle, upper half",
    "chassis",
    dict(w=ph(153.8, "at its root"), d=ph(45.4), h=sd(10.4, "z 32.7 to 43.1")),
    dims=dict(
        end_w=ph(140.3, "at its outer end"),
        arm_w=ph(17.9, "at the outer end"),
        grip_w=ph(13.2, "front to rear"),
        opening_w=ph(102.6),
        opening_d=ph(30.7),
        groove_y=ph(1.8, "two long grooves, 1.8 from both edges of the grip"),
        grip_step=ph(0.7, "grip lower than the arms", 0.4),
    ),
    profile=sol(
        [dict(xy=hz(ARML), h=10.4), dict(xy=hz(ARMR), h=10.4), dict(xy=hz(BAR), h=9.7)]
        + [cut(box=[103.0, 0.5, 1.2], at=[0, round(y + 22.1, 2), 9.2]) for y in (-41.9, -34.2)],
        "photo",
        "V2+B1+AE",
        0.6,
        base="32.7 above the desk",
    ),
    look=dict(type="chassis"),
    finish="satin, smooth",
    detail=[
        "Fixed handle: two arms that taper toward the outside and a straight grip between them.",
        "Two fine lengthwise grooves in the grip.",
    ],
    refs=[("V3", "close-up"), ("V2", "from above"), ("B2", "black"), ("AE", "from the rear")],
    build=["Extrude both arms and the grip, one piece with the upper half of the case."],
    **CASE,
)
P.part(
    "handle_bottom",
    "Carry handle, lower half",
    "chassis",
    dict(w=ph(153.8, "at its root"), d=ph(45.4), h=sd(17.7, "z 15.0 at the case, 21.8 at the outer end, up to 32.7")),
    dims=dict(end_z=sd(21.8), root_z=sd(15.0), grip_bottom_z=sd(22.5)),
    profile=sol(
        [
            dict(xy=hz(L), h=17.7, within=dict(side=[[-22.7, 7.9], [-21.2, 6.8], [22.7, 0], [22.7, 17.7], [-22.7, 17.7]], w=170))
            for L in (ARML, ARMR, BAR)
        ],
        "photo",
        "AS+AE+V6",
        0.8,
        base="15.0 above the desk",
    ),
    look=dict(type="chassis"),
    finish="satin, smooth; red on the RM-1",
    detail=["Its underside slopes up toward the outer end; seam in line with the case."],
    refs=[("AS", "slope from the side"), ("AE", "from the rear"), ("V5", "seam"), ("V6", "from below")],
    build=["Same outlines as the upper half, cut by the slope."],
    unknown=["whether the underside is open"],
    **CASE,
)

# ---- underside ----------------------------------------------------------------------------------------------------------------------
P.part(
    "foot_bar",
    "Foot bar",
    "foot",
    dict(w=bo(60.6), d=bo(200.0), h=sd(6.0, "it ends about 1 above the desk", 0.9)),
    dims=dict(corner_r=bo(11.0, tol=1.5), pip_dia=bo(5.0, "two small round marks at its right corners, slightly raised")),
    profile=sol(
        [
            dict(inset=[[1.3, 0], [0.5, 0.4], [0, 1.4], [0, 6.0]], w=60.6, d=200.0, r=11.0),
            cut(rz=[[2.1, -1], [2.5, -1], [2.5, 0.25], [2.1, 0.25], [2.1, -1]], at=[21.9, -85.4, 0]),
            cut(rz=[[2.1, -1], [2.5, -1], [2.5, 0.25], [2.1, 0.25], [2.1, -1]], at=[22.6, 92.8, 0]),
        ],
        "photo",
        "V6+AE",
        0.8,
        base="1.0 above the desk",
    ),
    look=dict(type="foot"),
    finish="smooth, glossier than the grained floor",
    detail=[
        "Long raised cushion, moulded in one with the lower half; its inside is room for the platter drive or the batteries."
    ],
    refs=[("V6", "from below"), ("AE", "height against the pads"), ("T9", "black")],
    build=["Rounded box with a bevelled lower edge."],
    **CASE,
)
P.part(
    "foot_pad_rear",
    "Foot pad, rear",
    "foot",
    dict(w=bo(31.5), d=bo(16.0, tol=1.5), h=sd(7.0, "from the desk to the underside", 0.9)),
    dims=dict(corner_r=bo(7.5)),
    profile=sol(
        [
            dict(inset=[[1.4, 0], [0.5, 0.5], [0, 1.6], [0, 7.0]], w=31.5, d=16.0, r=7.9),
            cut(rz=[[2.1, -1], [2.5, -1], [2.5, 0.25], [2.1, 0.25], [2.1, -1]], at=[-9.8, -2.0, 0]),
        ],
        "photo",
        "V6+AE+AS",
        0.8,
        base="desk",
    ),
    look=dict(type="foot"),
    finish="smooth",
    detail=["Short raised pill; the unit stands on two of them; one small round mark, slightly raised."],
    refs=[("V6", "from below"), ("AD", "close-up"), ("AS", "from the side")],
    build=["Pill with a bevelled lower edge."],
    **CASE,
)
P.part(
    "foot_pad_front",
    "Foot pad, front",
    "foot",
    dict(w=bo(31.5), d=bo(16.0, tol=1.5), h=sd(7.0, "from the desk to the underside", 0.9)),
    dims=dict(corner_r=bo(7.5), screw_well_dia=bo(8.8)),
    profile=sol(
        [
            dict(inset=[[1.4, 0], [0.5, 0.5], [0, 1.6], [0, 7.0]], w=31.5, d=16.0, r=7.9),
            cut(rz=[[2.1, -1], [2.5, -1], [2.5, 0.25], [2.1, 0.25], [2.1, -1]], at=[0.8, 2.2, 0]),
            cut(cyl=[8.8, 12], at=[-9.3, 1.2, -1]),
        ],
        "photo",
        "V6+AE+AS",
        0.8,
        base="desk",
    ),
    look=dict(type="foot"),
    finish="smooth",
    detail=["Short raised pill; the unit stands on two of them; this one holds the well of a case screw."],
    refs=[("V6", "from below"), ("AD", "close-up"), ("AS", "from the side")],
    build=["Pill with a bevelled lower edge."],
    **CASE,
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=est(6.0, "seen only as a shadow in the wells", 1), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(drive=est(2, "cross recess, size PH2", 0)),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.0, 0], [3.0, 1.2], [2.2, 2.0], [0, 2.0]]),
            cut(box=[3.4, 0.8, 2], at=[0, 0, 1.0]),
            cut(box=[0.8, 3.4, 2], at=[0, 0, 1.0]),
        ],
        "est",
        "V6",
        1,
    ),
    look=dict(type="screw", style="phillips"),
    material="steel",
    colour="#8d8d90",
    finish="zinc",
    refs=[("V6", "four wells"), ("AD", "well in the front pad")],
    build=["Shared cross-head screw, sunk in its well."],
    unknown=["head shape: too deep in the wells"],
)
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=bo(78.4), d=bo(68.0), h=sd(14.6, "its side wall reaches z 21.5")),
    dims=dict(
        corner_r=bo(5.0),
        wall_y0=sd(250.4),
        wall_y1=sd(316.6),
        sign_l=bo(11.0, "raised arrow and two bars at x 60 to 71, y 283"),
        tab_w=photo(6.0, "AD", "tongue at its inner end", 1.5),
    ),
    profile=sol(
        [
            dict(
                xy=R3(
                    [[-37.25, -34.0], [34.2, -34.0]]
                    + arc(34.2, -29.0, 5.0, -90, 0, 6)
                    + arc(34.2, 29.0, 5.0, 0, 90, 6)
                    + [[-37.25, 34.0]]
                ),
                h=2.0,
            ),
            dict(box=[2.0, 66.2, 14.6], at=[-38.25, 0.5, 0]),
            dict(xy=R3([[21.0, 0], [26.5, -5.8], [26.5, 5.8]]), h=0.3, at=[0, 0, -0.3]),
            dict(box=[1.8, 11.6, 0.3], at=[28.4, 0, -0.3]),
            dict(box=[1.2, 11.6, 0.3], at=[31.0, 0, -0.3]),
        ],
        "photo",
        "V6+AS",
        0.8,
        base="7.0 above the desk",
    ),
    look=dict(type="plate"),
    finish="grained like the floor",
    detail=[
        "Wraps round the lower left edge; slides out to the left.",
        "Raised arrow with two bars; two dark felt strips inside.",
    ],
    refs=[("V6", "from below"), ("AD", "taken off, inside"), ("AS", "its part in the left wall")],
    build=["L-shaped plate with two rounded corners."],
    unknown=["ribs inside"],
    **CASE,
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=bo(35.2), d=bo(49.6), h=est(0.15, "foil", 0.1)),
    dims=dict(corner_r=bo(2.0)),
    profile=sol([dict(xy=rr(35.2, 49.6, 2.0), h=0.15)], "photo", "V6", 0.7),
    look=dict(type="label"),
    material="silver foil",
    colour="#b9babc",
    finish="satin",
    detail=[
        "Black printing turned by 90 degrees: brand mark, PORTABLE PLAYER, model, Input Voltage 8V 350mA or D size battery x6, power consumption 4W, serial number, maker, Designed in Tokyo Japan, Made in China. The serial number is left out on purpose."
    ],
    refs=[("V6", "whole label"), ("T9", "label of the black edition")],
    build=["Thin plate with small unreadable text lines."],
)

# ---- lid and loose pieces -----------------------------------------------------------------------------------------------------------
LX, LY = 110.0, 194.7
lslots = [
    rect(112.35 + 4.02 * k - LX, a - LY, 114.05 + 4.02 * k - LX, b - LY)
    for k in range(20)
    for a, b in ((62.8, 88.0), (91.4, 119.2), (122.7, 147.2))
]
P.part(
    "lid",
    "Lid",
    "chassis",
    dict(w=sd(215.9, "at its lower edge"), d=sd(285.6, "y 51.9 to 337.5"), h=sd(25.0, "z 53.3 to 78.3")),
    dims=dict(
        top_w=sd(211.8),
        top_d=sd(281.8),
        corner_r=li(3.0),
        slot_count=photo(60, "V9+T6", "three rows of 20", 0),
        slot_w=li(1.7, tol=0.4),
        slot_pitch=li(4.02, tol=0.05),
        field_x0=li(53.5),
        field_x1=li(200.3),
        field_y0=li(162.7),
        field_y1=li(315.0),
        window=li(6.1, "square clear window at x 126.6, y 238", 0.5),
        ridge_y=li(157.3),
        wall=est(2.0, "edge seen from inside", 0.5),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [1.9, 24.0], [2.9, 25.0]], w=215.9, d=285.6, r=3.5),
            cut(inset=[[2.0, -1], [2.0, 0], [3.7, 23.0]], w=215.9, d=285.6, r=3.5),
        ]
        + [cut(xy=q, h=6, at=[0, 0, 21.5]) for q in lslots]
        + [
            dict(box=[1.7, 94.5, 0.5], at=[round(57.2 + 4.02 * k - LX, 2), round(104.75 - LY, 2), 25.0])
            for k in range(36)
            if not 111 < 57.2 + 4.02 * k < 190
        ]
        + [dict(box=[204.0, 1.6, 0.7], at=[0, round(157.3 - LY, 2), 25.0])]
        + [dict(box=[204.0, 0.9, 0.5], at=[0, round(y - LY, 2), 25.0]) for y in (319.8, 331.3)]
        + [dict(box=[157.0, 0.7, 0.4], at=[round(132.5 - LX, 2), round(y - LY, 2), 25.0]) for y in (322.6, 324.6, 326.6, 328.6)]
        + [
            dict(xy=move(rr(146.8, 152.3, 2.0), 126.9 - LX, 238.85 - LY), h=0.25, at=[0, 0, 25.0]),
            dict(box=[6.1, 6.1, 0.1], at=[round(126.6 - LX, 2), round(238.0 - LY, 2), 25.25], colour="#c9cacc"),
            dict(box=[42.5, 6.5, 0.2], at=[round(31.2 - LX, 2), round(325.7 - LY, 2), 25.0], colour="#7b7d82"),
        ],
        "photo",
        "V9+AE+AS",
        0.8,
        base="53.3 above the desk when closed",
    ),
    look=dict(type="dust_cover"),
    finish="satin; large square field with a leather-like grain",
    detail=[
        "Deep tray that covers the deck and leaves the control panel free.",
        "Ribs like on the deck; 60 slots over the speaker so that the unit can be heard closed.",
        "Cross ridge, grained square field with a small clear window, brand strip at the front left.",
        "Hinge tongues at the front, latch tongue at the rear.",
    ],
    refs=[
        ("T6", "black, closed, from above"),
        ("V9", "at an angle"),
        ("AS", "both long sides"),
        ("AE", "both ends"),
        ("T10", "inside, black"),
        ("T8", "front left corner"),
    ],
    build=["Leaning tray with the slots cut.", "Add ribs, ridge and lines as low strips.", "Leave the brand strip blank."],
    unknown=["inner ribs"],
    **CASE,
)
P.part(
    "lid_latch",
    "Latch tongue of the lid",
    "hinge",
    dict(
        w=sd(17.5, "x 101.0 to 118.5 between two cuts", 1.0),
        d=est(2.0, "usual wall", 0.5),
        h=sd(20.0, "the free part, z 47.4 to 67.4", 2),
    ),
    profile=sol(
        [
            dict(box=[17.5, 2.0, 20.0]),
            dict(box=[17.5, 1.2, 1.4], at=[0, -1.4, 1.0]),
            dict(box=[12.6, 0.5, 1.6], at=[0, -1.2, 15.4]),
        ],
        "photo",
        "AE+T10",
        1.2,
        base="47.4 above the desk when closed",
    ),
    look=dict(type="hinge"),
    finish="satin",
    detail=[
        "Springy tongue cut out of the rear wall; it snaps in the slot behind the ribs. A flat raised bar marks where to press."
    ],
    refs=[("AE", "from the rear"), ("T10", "from inside"), ("V8", "from inside, red")],
    build=["Flat tongue with a small hook."],
    unknown=["hook"],
    **CASE,
)
P.part(
    "lid_hinge",
    "Hinge tongue of the lid",
    "hinge",
    dict(w=li(18.6, tol=1.0), d=est(2.0, "fits the opening of 3.6", 0.7), h=est(8.0, "only its root is visible", 3)),
    profile=sol([dict(box=[18.6, 2.0, 8.0], r=0.4)], "photo", "V9+AL", 1.5, base="46.0 above the desk when closed"),
    look=dict(type="hinge"),
    finish="satin",
    detail=["Plain tongue below the front edge; it hooks in the opening of the hinge block, so the lid can be taken off."],
    refs=[("V9", "at the front edge"), ("T8", "black"), ("AL", "from above")],
    build=["Flat tongue."],
    unknown=["its length and hook"],
    **CASE,
)
P.part(
    "lid_foam",
    "Foam pad inside the lid",
    "other",
    dict(dia=photo(30.0, "AI", "against the 45 seat of 41 mm", 3), h=est(14.0, "it presses the arm down", 5)),
    profile=dict(
        kind="revolve",
        base="62 above the desk when closed",
        rz=[[0, 0], [14.2, 0], [15.0, 0.8], [15.0, 14.0], [0, 14.0]],
        c="est",
        src="AI+T10",
        tol=4,
    ),
    look=dict(type="platter"),
    material="foam rubber",
    colour="#3a3a3d",
    finish="open pores, dark grey",
    refs=[("AI", "inside the lid"), ("T10", "inside, black")],
    build=["Short foam cylinder on the ceiling of the lid."],
    unknown=["true height"],
)
arm = lambda s: [[s * 13.4, -7.8], [s * 35.6, -5.8], [s * 35.6, 6.0], [s * 13.4, 8.2]]
P.part(
    "record_holder",
    "Record holder",
    "other",
    dict(w=ac(75.0), d=ac(30.4), h=photo(9.0, "V8+T10", "end bars and clamp", 2.5)),
    dims=dict(
        disc_dia=ac(30.4),
        slot_w=ac(3.6, tol=0.5),
        slot_l=ac(16.6),
        end_bar_l=ac(15.0),
        end_bar_w=ac(2.8, tol=0.6),
        plate_t=est(2.0, "seen at an angle", 0.5),
    ),
    profile=sol(
        [
            dict(xy=disc(30.4, n=56), h=2.0),
            dict(xy=R3(arm(1)), h=2.0),
            dict(xy=R3(arm(-1)[::-1]), h=2.0),
            cut(box=[3.6, 16.8, 5], r=1.7, at=[0, -7.0, -1]),
        ]
        + [dict(box=[2.8, 15.0, 7.0], r=1.3, at=[s * 36.1, 0, 0]) for s in (1, -1)]
        + [dict(box=[1.4, 15.0, 2.2], r=0.6, at=[s * 4.0, -5.0, 2.0]) for s in (1, -1)]
        + [dict(box=[1.6, 9.0, 9.0], at=[s * 7.0, 1.0, 0]) for s in (1, -1)],
        "photo",
        "C11+V8",
        1.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    detail=[
        "Disc with two wings and round end bars; an open slot slides on the ring grooves of the spindle and holds a 7-inch record when the unit stands or hangs.",
        "When not used it clips on two posts inside the lid.",
    ],
    refs=[("C11", "from above"), ("V8", "from below, in the lid"), ("Y7", "on a record"), ("T10", "in the black lid")],
    build=["Disc, two wings, end bars, cut the slot."],
    unknown=["its clip hooks"],
)
P.part(
    "power_adapter",
    "Power adapter",
    "other",
    dict(w=ac(35.7, tol=3), d=ac(44.6, tol=3), h=est(28.0, "only seen from above", 8)),
    dims=dict(blade_l=ac(17.0, tol=2), cable_l=est(1800, "not published", 500)),
    profile=sol(
        [dict(box=[35.7, 44.6, 28.0], r=2.0, bevel=1.2)]
        + [dict(box=[1.5, 17.0, 6.3], at=[s * 5.5, 30.6, 11], colour="#cfcfd1", metal=True) for s in (1, -1)]
        + [dict(path=[[17.5, -14, 14], [32, -14, 14], [48, -6, 4], [70, 10, 3], [98, 22, 3], [120, 14, 3]], dia=3.6)],
        "photo",
        "C11",
        3,
    ),
    look=dict(type="other"),
    material="plastic, tinned blades",
    colour="#161618",
    finish="matt grained",
    detail=[
        "Plug-in adapter, 8 V, with an angled barrel plug and a filter bead on the cable. The Japanese set has a bigger block."
    ],
    refs=[("C11", "export version"), ("PSU", "spare adapter of the maker"), ("AW", "unit without it on the scale")],
    build=["Rounded block with two blades; short cable."],
    unknown=["its depth and the length of the cable"],
)

# ---- placement ----------------------------------------------------------------------------------------------------------------------
P.place("case_bottom", "case", W / 2, D / 2, FOOT)
P.place("case_top", "case.top", W / 2, D / 2, sd(32.6), parent="case")
P.place("hinge_block_l", "case.hinge_l", ph(29.6), ph(340.9), sd(32.6), parent="case.top")
P.place("hinge_block_r", "case.hinge_r", ph(190.4), ph(340.9), sd(32.6), parent="case.top")
P.place("platter_lip", "deck.lip", PX, PY, H, parent="case.top")
P.place("guide_rail", "deck.rail", ph(205.9), ph(125.05), H, parent="case.top")
P.place("speaker", "deck.speaker.unit", ph(SPX), ph(SPY), est(25.5, "close under the ribs", 3), parent="case.top")
P.put("rib_field", "deck.speaker", (ph(GX), ph(GY)), "deck", "Speaker", z_base=49.8)
for n, r in (("l", -11.2), ("r", 11.2)):
    x, y = hp(r, -14.0)
    P.place("pocket_post", f"deck.pocket_post_{n}", ph(x, tol=1.2), ph(y, tol=1.2), H, rot=ph(-38.3, tol=3), parent="case.top")
P.place("top_cover", "panel", ph(134.3), ph(24.85), photo(51.6, "V3+V5", "its face lies at 52.1", 0.6), parent="case.top")
P.place("label_plate", "label", ph(25.3), ph(25.1), ph(44.7), parent="case.top")
P.put("knob", "panel.speed_adjust", (ph(110.2), ph(25.3)), "panel", "Speed adjust", z_base=PZ, label="SPEED ADJUST")
P.put(
    "knob",
    "panel.volume",
    (ph(165.9), ph(25.1)),
    "panel",
    "Volume and power switch",
    z_base=PZ,
    label="VOLUME",
    note="turned fully left it clicks and the unit is off",
)
P.put("phones_jack", "panel.headphones", (ph(200.9), ph(17.9)), "panel", "Headphones", z_base=PZ, label="HEADPHONE")
P.put("dc_jack", "left.dc_in", (sd(15.3), sd(33.6)), "left", "DC input 8 V", face="left", label="DC IN 8V")
P.put(
    "lever",
    "deck.speed",
    (ph(184.8, tol=0.8), ph(309.3, tol=0.8)),
    "deck",
    "Speed lever 33 / OFF / 45",
    z_base=50.2,
    rot_deg=-41.5,
)
P.put("platter", "deck.platter", (PX, PY), "deck", "Platter", z_base=55.9)
P.put("spindle", "deck.spindle", (PX, PY), "deck", "Centre spindle", z_base=58.4)
EX, EY = ph(35.3), ph(129.5)
P.place("adapter_post", "deck.adapter_post", EX, EY, est(50.3, "floor of the seat", 1), parent="case.top")
P.put("adapter", "deck.ep_adaptor", (EX, EY), "deck", "45 rpm adapter", z_base=50.3, rot_deg=68)
P.place("handle_top", "handle.top", W / 2, ph(-22.1), sd(32.7), parent="case.top")
P.place("handle_bottom", "handle.bottom", W / 2, ph(-22.1), sd(15.0), parent="case")
P.place("foot_bar", "foot_bar", bo(148.4), bo(169.2), sd(1.0), parent="case")
for n, x, y in FEET[:2]:
    P.place(f"foot_pad_{n}", f"foot_{n}", bo(x), bo(y, tol=2), 0, parent="case")
for i, (x, y) in enumerate(((15.5, 42.0), (186.0, 41.2), (171.0, 327.5))):
    P.place(
        "case_screw",
        f"case.screw_{i + 1}",
        bo(x),
        bo(y),
        est(15.0, "deep in its well", 4),
        face="bottom",
        rot=[20, 65, 40][i],
        parent="case",
    )
P.place(
    "case_screw",
    "case.screw_4",
    bo(50.2),
    bo(329.0),
    est(15.0, "deep in the well of the front pad", 4),
    face="bottom",
    rot=10,
    parent="case",
)
P.place("battery_door", "battery_door", bo(40.6), bo(283.0), FOOT, parent="case")
P.place("rating_label", "rating_label", bo(41.6), bo(133.5), FOOT, face="bottom", parent="case")
RA = ar(-60.27, "arm turned 29.7 degrees from the width", 0.5)
P.place("arm_spring", "tonearm.spring", ar(46.4), ar(84.8), est(50.0, "floor of the dish", 1.5), parent="case.top")
P.place("arm_block", "tonearm.block", ar(AX), ar(AY), ar(65.6, tol=1.5), rot=RA, parent="tonearm.spring")
x, y = ap(0, -27.2)
P.place("arm_tail", "tonearm.tail", ar(x), ar(y), ar(60.8, tol=1.5), rot=RA, parent="tonearm.block")
x, y = ap(0, 86.5)
P.place("arm_bar", "tonearm.bar", ar(x), ar(y), ar(54.0, tol=1.5), rot=RA, parent="tonearm.block")
RH = ar(-38.3, "head turned 51.7 degrees from the width", 1.0)
P.place("head", "tonearm.head.shell", ar(HX), ar(HY), ar(55.9, tol=1.5), rot=RH, parent="tonearm.bar")
x, y = hp(0, -8.0)
P.place(
    "stylus",
    "tonearm.stylus",
    ar(x, tol=1.2),
    ar(y, tol=1.2),
    hd(45.0, "at rest in the opening", 1.8),
    rot=RH,
    parent="tonearm.cartridge",
)
x, y = hp(0, -17.6)
P.place("cartridge", "tonearm.cartridge", ar(x, tol=1.8), ar(y, tol=1.8), hd(50.5, tol=1.8), rot=RH, parent="tonearm.head.shell")
P.place("arm_rest", "tonearm.rest", ph(86.8), ph(80.1), ph(51.0), parent="case.top")
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, c="photo", src=Q3, tol=0.8, **k)
tipx, tipy = hp(0, -3.6)
G(
    "tonearm.arm",
    "Tone arm (straight, tail block as weight)",
    "tonearm",
    (ar(AX), ar(AY)),
    ["tonearm.spring", "tonearm.block", "tonearm.tail", "tonearm.bar"],
    dia=19.9,
    h=28.7,
    tonearm=dict(
        kind="straight moulded bar with a bent head, fixed tail weight, on a spring post",
        pivot=dict(x=AX, y=AY),
        effective_length_mm=round(math.hypot(tipx - AX, tipy - AY), 1),
        offset_angle_deg=22.0,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(AX - 109.5, AY - 240.4), 2)),
        rest_stylus=dict(x=round(tipx, 2), y=round(tipy, 2)),
        arm_axis_h_mm=20.0,
        tube_path_rest_xy={"points": [[45.87, 84.55], [172.0, 151.2]], "note": "middle line of the moulded bar"},
        top_h_mm=28.7,
        headshell=dict(
            root_xy=[round(v, 1) for v in hp(-1.5, -40)],
            plate_len_mm=43.3,
            plate_w_mm=15.8,
            plate_t_mm=7.4,
            finger_lift_len_mm=15.3,
            color="#19191b",
        ),
        arm_rest=dict(x=86.8, y=80.1, h_mm=20.3),
        arm_lift=None,
    ),
)
x, y = hp(0, -14)
G(
    "tonearm.head",
    "Head with cartridge",
    "headshell",
    (ar(x), ar(y)),
    ["tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus"],
    w=15.8,
    d=43.3,
    h=12.3,
    rotation_deg=-38.3,
    part_of="tonearm.arm",
)
G("tonearm.arm_rest", "Rest pin", "arm_rest", (ph(86.8), ph(80.1)), ["tonearm.rest"], w=13.2, d=13.2, h=22.1)
P.place("lid", "lid", sd(LX), sd(LY), sd(53.3), shown=False, note="closed position; lifted off in the normal view")
P.place("lid_latch", "lid.latch", sd(109.8, tol=1), sd(53.0, tol=1), sd(47.4, tol=2), parent="lid", shown=False)
for n, x in (("l", 28.7), ("r", 190.9)):
    P.place("lid_hinge", f"lid.hinge_{n}", li(x), li(335.4), est(46.0, "inside the hinge block", 3), parent="lid", shown=False)
P.place(
    "lid_foam",
    "lid.foam",
    photo(28.0, "AI+T10", "near the left wall", 6),
    photo(165.0, "AI+T10", "in front of the cross ridge", 8),
    est(62.0, "under the ceiling", 5),
    parent="lid",
    shown=False,
)
P.place("record_holder", "accessory.record_holder", 270.0, 60.0, 0, shown=False, note="loose; kept inside the lid")
P.place("power_adapter", "accessory.power_adapter", 280.0, 180.0, 0, shown=False, note="loose, beside the unit")

# ---- printing (black RM-1B: white on dark grey) --------------------------------------------------------------------------------------
LVL = PZ - 52.8
on = lambda t, x0, y0, x1, y1, **k: P.text(t, [x0, y0, x1, y1], "V2+B1", color=WHITE, level=LVL, **k)
on("SPEED ADJUST", 69.8, 6.4, 95.8, 9.4)
on("SLOW", 83.9, 21.9, 93.7, 24.9)
on("FAST", 127.4, 21.9, 135.6, 24.9)
on("VOLUME", 135.8, 6.7, 150.9, 9.7)
on("MIN", 141.0, 33.3, 147.6, 36.2)
on("POWER OFF", 136.9, 41.3, 156.4, 44.2)
on("MAX", 178.2, 41.3, 185.7, 44.2)
on("HEADPHONE", 190.9, 26.2, 212.4, 29.2)
P.print(
    "printed_arc",
    [93.0, 8.4, 127.4, 25.3],
    "V2+B1",
    centre=[110.2, 25.3],
    r_outer=17.2,
    arcs=[dict(a0=-59, a1=59, w0=0.45, w1=0.45)],
    color=WHITE,
    level=LVL,
    note="arc over the speed knob",
)
P.print(
    "printed_icon",
    [94.0, 15.8, 97.1, 20.0],
    "V2+B1",
    icon="arrow head of the arc, left",
    outline=[[94.0, 15.9], [97.1, 15.9], [94.4, 20.0]],
    color=WHITE,
    level=LVL,
)
P.print(
    "printed_icon",
    [124.6, 15.8, 127.6, 20.0],
    "V2+B1",
    icon="arrow head of the arc, right",
    outline=[[124.6, 15.9], [127.6, 15.9], [127.2, 20.0]],
    color=WHITE,
    level=LVL,
)
P.print(
    "printed_ticks",
    [147.1, 6.3, 184.7, 43.9],
    "V2+B1",
    centre=[165.9, 25.1],
    r0=15.2,
    r1=18.8,
    marks=[[a, 0.4] for a in (-90, -60, -30, 0, 30, 60, 90, 119)] + [[a, 1.0] for a in (-120, -158, 145)],
    color=WHITE,
    level=LVL,
    note="the three thick marks at MIN, POWER OFF and MAX have the shape of a drop, thick end outside",
)
LL = 45.2 - 52.8
P.brand([4.6, 8.0, 44.6, 14.6], "B1", "RECORD MATE brand mark on the label plate", level=LL)
P.brand([9.9, 31.7, 27.0, 36.5], "B1", "maker mark on the label plate", level=LL)
P.print("printed_line", [3.4, 19.0, 46.2, 19.9], "B1", color=WHITE, level=LL)
for t, q in (
    ("PORTABLE PLAYER", (4.7, 22.8, 38.4, 26.0)),
    ("MODEL RM-1B", (4.7, 27.1, 30.0, 30.2)),
    ("by", (4.7, 32.8, 8.7, 36.6)),
):
    P.text(t, list(q), "B1", color=WHITE, level=LL)
for t, q in (("33", (202.7, 275.3, 208.3, 279.7)), ("OFF", (197.0, 320.3, 208.2, 324.7)), ("45", (149.8, 325.9, 155.6, 330.2))):
    P.text(t, list(q), "V2+V1", color="#2a2a2c", note="raised letters in case colour, about 0.3 high, no paint")
P.print(
    "printed_frame",
    [195.4, 193.7, 212.4, 203.8],
    "V2+B1",
    line_mm=0.4,
    color="#2a2a2c",
    note='raised frame with two raised lines of text: the Japanese words for "spare needle" and ATN-3600L',
)
P.text("ATN-3600L", [197.2, 199.4, 210.8, 202.4], "B3+V2", color="#2a2a2c", note="raised, no paint")
P.print(
    "printed_lines",
    [195.6, 272.0, 214.6, 272.4],
    "V2+V1",
    points=[[195.6, 272.2, 214.6, 272.2]],
    line_mm=0.4,
    color="#2a2a2c",
    note="small step in the deck behind the 33",
)
P.print(
    "printed_lines",
    [146.1, 324.0, 146.5, 334.3],
    "V1",
    points=[[146.3, 324.0, 146.3, 334.3]],
    line_mm=0.4,
    color="#2a2a2c",
    note="small step left of the 45",
)
P.text("DC IN 8V", [7.8, 23.6, 21.9, 26.7], "AS+T5", face="left", color=WHITE)

# ---- pictures and cameras --------------------------------------------------------------------------------------------------------------------
for k, n in (
    ("V2", "straight from above, cream RM-1"),
    ("V1", "cream RM-1"),
    ("B1", "black RM-1B; the shop stretched this picture by about 3 percent"),
    ("V6", "underside"),
    ("ASL", None),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json") and k in P.src:
        P.camera_file(k, f"work/cam-{k}.json", None, n)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("V2", "work/flat.json", "straight from above")
P.gaps = [
    "The size in our list, 381 x 216 x 82.6 mm, is the maker's inch size of the unit itself (15 x 8.5 x 3.25 inch), not of the box. The manual gives 220 x 385 x 73 mm; 385 includes the fixed carry handle. The packet uses the manual.",
    "Heights published: 73 mm (manual, without protruding parts), 80 mm (Turntable Lab), 82.6 mm (maker page). Measured with the lid closed: 78.3 mm above the desk, 71.3 mm above the underside.",
    "Most of the geometry was measured on the cream RM-1 and, for the four walls, on its Japanese sister ANABAS GP-N3R. Proof of the same mould: the photo of the black RM-1B fits the RM-1 geometry within 0.4 mm; the walls agree with the RM-1 underside photo. No straight side photo of an RM-1B was found.",
    "Looked for pictures on the maker shop, Turntable Lab, Digital DJ Tips, ASCII, Yomuno and other shops and reviews. Not read: gear4music, a Thomann page and radiomuseum (bot checks), stokyo.com (no connection), one Reverb listing (not tried).",
    "Relation to the Vestax Handy Trax: no size of it was used here.",
    "The pivot of the arm stands on a spring: its height differs by several millimetres between photos (z 74 to 82). The packet shows it free, as on the maker photos.",
    "Depths of the platter well, the arm dish, the adapter seat and the speaker are estimates: they are dark or hidden.",
    "Drive of the platter: not stated and not visible. The clear edition shows motor, boards, wires and speaker from below; they were not measured.",
    "Screw heads are deep in their wells; type and size are estimates.",
    "The nail holes look closed inside (red behind them on the RM-1); how deep they are is not known.",
    "The raised battery diagram and the words on the underside are described, not drawn; they are plain mouldings in case colour.",
    "Cartridge and stylus: outer sizes from photos at an angle, +-1 to 2 mm. The maker mark on the front of the stylus stays blank.",
    "Lid: hook of the latch, hinge tongues and the inside are estimates.",
    "Power adapter: seen from above only; its depth and cable length are not published.",
    "The English manual on the maker shop answers 404 today; its text was read on manualshive, whose page pictures are too small to measure on.",
    "The serial number of the rating label is left out on purpose.",
]
P.brief = dict(
    summary="Slim portable record player of 220 x 385 mm with a fixed carry handle at the rear, all black: seven-inch platter at the front, ribbed field with a hidden speaker, moulded tonearm on a spring post, two silver-topped knobs on a grey panel and a lift-off lid.",
    start_from="No finished build is close. Use the general platter and spindle only as a starting point; everything else follows the profiles here.",
    new_shapes=[
        "Two-part case with a lowered quarter-round corner at the rear left and a narrow rim for the lid.",
        "Handle with two tapering arms and a grooved grip, seam in line with the case.",
        "25 ribs that end on a circle toward the platter; open slots with two cross bars inside a 93 mm circle.",
        "Tonearm: tail block with sloped shoulders, pivot block with cut corners, falling bar, hollow head turned by 22 degrees with a straight finger lift.",
        "Quarter-ring recess with a curved slot and a paddle lever.",
        "Lid with 60 slots, a cross ridge and a large grained field.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; it starts when the arm is lifted from its place at the right edge.",
    "The lever has three places: 33 at the rear, OFF in the middle, 45 at the front left.",
    "The volume knob is also the power switch: fully left is off.",
    "A twelve-inch record is wider than the case and runs over the lever and the ribs.",
    "The arm moves on a spring post, so it may sink a little when touched.",
]
if __name__ == "__main__":
    P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
