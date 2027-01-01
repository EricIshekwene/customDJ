"""Technics SL-1200MK5 / SL-1210MK5 / SL-1210M5G packet. Run: /home/user/envs/measure/bin/python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math, glob, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/technics-sl-1200mk5-m5g")
P = Packet("technics-sl-1200mk5-m5g", raw=RAW, kit=KIT)
pic = lambda s: "photo/" + os.path.basename(sorted(glob.glob(f"{RAW}/photo/*{s}*"))[0])
for n, t in (
    (2, "accessories with part numbers"),
    (4, "names of the parts, true-to-scale top view"),
    (5, "platter underside, assembly"),
    (6, "connections and preparation"),
    (7, "arm height, anti-skating, arm lift"),
    (9, "pitch control"),
    (11, "specifications"),
):
    P.source(
        f"US{n}",
        "manual/mk5-us.pdf",
        page=n,
        title=f"Operating instructions SL-1200MK5/SL-1210MK5, RQT7018, p.{n}: {t}",
        **(dict(tag="drw", tol=1.0) if n == 4 else {}),
    )
P.source("EU", "manual/waregem.pdf", page=9, title="Operating instructions SL-1210M5G/SL-1200GLD, RQT7019, p.9: specifications")
P.source("JP", "manual/japanese-manual-12036.pdf", page=1, title="Japanese operating instructions SL-1200MK5")
P.source(
    "SEC",
    pic("mk5_4_"),
    title="Maker section drawing of the SL-1200MK5 with the cover closed",
    tag="drw",
    tol=2.0,
    note="1.072 mm per pixel across, 1.199 upright",
)
P.source("SHAFT", pic("mk5_2_"), title="Maker close-up: spindle, brass hub and motor")
P.source("SHEET", pic("mk5_3_"), title="Maker picture of the disc slip sheet")
for k, a, m in (("EX", "50037436", "SL-1200MK5"), ("GX", "50037438", "SL-1210M5G")):
    for n, t in ((1, "cabinet, platter, well cover, motor"), (2, "top controls, inner base, bottom cover, feet"), (3, "tonearm")):
        P.source(f"{k}{n}", f"drawing/searspartsdirect_{a}-0000{n}.png", title=f"{m} exploded view {n}: {t}")
for k, s, t in (
    ("D", "250yginob21943", "Used SL-1200MK5, whole unit from the front above, camera solved on the strobe dots"),
    ("C", "927216pch2e8", "Near-unused SL-1200MK5 from above, camera solved"),
    ("E", "7329dptprs34", "Bare SL-1200MK5 cabinet from above, camera solved: every opening"),
    ("U", "8292mh1e2u34", "The same cabinet straight from below"),
    ("F", "5833bge9i34", "The same cabinet, front left corner, camera solved"),
    ("G", "7860orrjyu34", "The same cabinet, rear, camera solved"),
    ("RL", "7973warnjp34", "The same cabinet, rear corner"),
    ("RR", "8107zyybxr34", "The same cabinet, other rear corner"),
    ("FR", "7436oldp0i34", "The same cabinet, front"),
    ("ARM", "751rnozpr8", "Near-unused SL-1200MK5, tonearm close up"),
    ("SHELLP", "644i6rkqh8", "Near-unused SL-1200MK5, headshell, print and pitch slider"),
    ("KEYS", "713k8okkw8", "Near-unused SL-1200MK5, power knob, start and speed keys"),
    ("COR", "729qvtmgj8", "Near-unused SL-1200MK5, front right corner with foot and raised light"),
    ("DOTS", "759f2kes08", "Near-unused SL-1200MK5, strobe dots and cartridge"),
    ("LID", "775fe9kao8", "Near-unused SL-1200MK5, cover closed"),
    ("LID2", "830jo59r8", "Near-unused SL-1200MK5, dome of the cover and EP seat through the cover"),
    ("J", "8917nqfac29", "Used SL-1200MK5 with insets of the lit power knob and stylus light"),
    ("A", "4d2ad7fa", "Used SL-1210M5G from above, camera solved on the strobe dots"),
    ("G6F", "IMG_20250527_113341", "Used SL-1200MK6, front, camera solved"),
    ("G6R", "IMG_20250527_113352", "Used SL-1200MK6, rear, camera solved"),
    ("G6L", "IMG_20250527_113400", "Used SL-1200MK6, rating label"),
    ("G6S", "IMG_20250527_113354", "Used SL-1200MK6, serial label and foot"),
    ("G6C", "IMG_20250527_113356", "Used SL-1200MK6, plugs"),
    ("TA", "8655cjpnq46484", "Tonearm of this family out of the unit, from above (its anti-skating dial ends at 3: older dial)"),
    ("TB", "8478qjxge96484", "The same tonearm from the front right"),
    ("TC", "9312dc80pk6484", "The same tonearm from the left: bracket, gimbal, lift"),
    ("TD", "9480nucvah6484", "The same tonearm from below: base plate and cables"),
    ("TE", "8830b4ktk86484", "The same tonearm from behind with plugs"),
    ("TF", "8267jvvqvv6484", "The same tonearm, cable and earth wires"),
    ("HINGE", "81lmarve29", "Hinges, holders, nut plates and screws of the family"),
    ("FEET", "147wscdtl28", "Four feet of the family, silver ring"),
    ("FEET2", "840ljjmx29", "Four feet of the family"),
    ("REST", "723iirrc31", "Arm rest clip of the family, new"),
    ("WEIGHT", "427uw7ua329", "Balance weights for MK3, MK3D and MK5"),
    ("PLAT", "7um2tdp94910", "Platters without mats"),
    ("MAT", "6tetl31761", "Thin rubber mats of the family"),
    ("COVT", "y2bmar16561", "Dust cover of the family from above"),
    ("END_R", "2026_09_15_14_19_41", "SL-1200MK3D, right end, low angle"),
    (
        "END_L",
        "2026_09_15_14_20_52",
        "SL-1200MK3D, left end, low angle; camera solved with lens distortion, about .5 mm per pixel at the tonearm",
    ),
    ("SHELLS", "2026_09_15_14_22_27", "SL-1200MK3D: headshell straight from the side"),
    ("KBL", "kz6kcy36", "Used black SL-1200MK5 with the cover open"),
    ("KNOB", "ed50b50dd50f", "SL-1210M5G: bracket with the knurled knob"),
    ("SHELL", "2026_09_15_14_22_38", "SL-1200MK3D: headshell with the shell weight, straight from above"),
    ("COVR", "2026_09_15_14_22_56", "SL-1200MK3D: dust cover from behind"),
    ("BADGE", "2026_09_15_14_23_46", "SL-1200MK3D: name plate of the cover"),
):
    P.source(k, pic(s), title=t)

f3 = lambda v: round(float(v), 3)
FH = 85.0
W, D, H = (
    pub(453, "US11", "45.3 cm"),
    photo(350.0, "D+E+A", "edges of the top casting in three solved pictures with the published width as the scale", 1.0),
    photo(FH, "G+G6F+G6R", "top face above the desk in solved side views; the feet turn by hand", 1.0),
)
two = lambda v, how="read in two or three solved pictures", tol=0.4: photo(v, "D+E", how, tol)
tri = lambda v, how="read in three solved pictures", tol=0.8: photo(v, "D+C+A", how, tol)
en = lambda v, how="end views of the MK3D, same castings", tol=1.0: photo(v, "END_L+END_R", how, tol)
sd = lambda v, how="solved side views", tol=0.8: photo(v, "G+G6F+G6R", how, tol)
un = lambda v, how="flattened by the four foot bolts", tol=1.5: photo(v, "U", how, tol)
sec = lambda v, how="section drawing", tol=2.0: drw(v, "SEC", how, tol)
z = lambda v, src="G+G6F+D", how="height above the desk with the top face at 85.0", tol=1.0: photo(
    round(FH + v, 2), src, how, tol
)
MX, MY = 226.5, 175.0
rel = lambda x, y: (f3(x - MX), f3(y - MY))
CX, CY = photo(178.3, "D+A", "middle of the four rows of dots, 1,176 dots", 0.5), photo(
    173.8, "D+A", "middle of the four rows of dots, 1,176 dots", 0.5
)
PX, PY = tri(377.3, "pivot screw and circles of the arm base", 0.7), tri(87.0, "pivot screw and circles of the arm base", 0.7)
WX, WY = two(378.0, "edge of the black dish", 0.7), two(87.0, "edge of the black dish", 0.7)
SILVER, BLACK, INK = "#bfbdb2", "#17181b", "#1c1c1c"
circle = lambda r, n=48, x=0, y=0: [
    [f3(x + r * math.cos(2 * math.pi * i / n)), f3(y + r * math.sin(2 * math.pi * i / n))] for i in range(n)
]
disc = lambda x, y, r, n=60, a0=0, a1=360: [
    [f3(x + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))), f3(y - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + (a1 - a0 < 360))
]  # degrees from the rear edge, clockwise


def slot(l, w, x=0, y=0, n=10):
    r = w / 2
    a = l / 2 - r
    return [[f3(x + a + r * math.sin(math.pi * i / n)), f3(y - r * math.cos(math.pi * i / n))] for i in range(n + 1)] + [
        [f3(x - a - r * math.sin(math.pi * i / n)), f3(y + r * math.cos(math.pi * i / n))] for i in range(n + 1)
    ]


rect = lambda w, d, x=0, y=0: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
cut = lambda **k: dict(k, cut=True)
sol = lambda s, c, src, tol, **k: dict(kind="solids", solids=s, c=c, src=src, tol=tol, **k)

P.identity = dict(
    brand="Technics",
    model="SL-1200MK5",
    maker="Matsushita Electric Industrial Co., Ltd. (Panasonic)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["silver SL-1200MK5", "black SL-1210MK5", "black SL-1210M5G with champagne-grey arm and gold printing"],
    sister="SL-1200MK2, SL-1200MK3D, SL-1200MK6, SL-1200MK7",
)
P.extra["variants"] = [
    dict(
        name="SL-1200MK5 (this packet)",
        what="Silver. One round reset key with a printed line to the zero light, pitch +-8 %, warm white pop-up stylus light, chrome arm tube, anti-skating scale 0 to 6.",
        src="D+C+ARM",
    ),
    dict(
        name="SL-1210MK5 (in Japan: black SL-1200MK5)",
        what="The same unit in matt black: cabinet, pitch plate, arm base and arm bracket are black, the printing is white and has the same places. Power sleeve, start and speed keys, reset key, slider, balance weight and arm tube stay silver.",
        src="US2+KBL",
    ),
    dict(
        name="SL-1210M5G",
        what='Black, printing gold: maker logo and QUARTZ, second line "Direct Drive Turntable System SL-1210M5G" from x 291.5 to 368.5. Pitch +-8 or +-16 %: a sunk black panel x 381 to 439, y 167 to 323 with two cross screws at (411.5, 174) and (411, 316.5); inner window x 388 to 433, y 182 to 309; slot recess x 413 to 433. Blue lit figures at x 396: -16 (y 195), -8 (207.5), 0 (245.5), 4 (258.5), 8 (271), 12 (283.5), +16 (296). Dumb-bell marks x 406 to 411 every 12.6 with thin half marks. Green zero light at (408.5, 246), green end on the fader. "pitch adj." is printed above the panel (x 402 to 417, y 162). Two round silver keys with their words at y 342.5: "+-16/+-8" at (399, 333.5) and "reset" at (422.5, 333.5); no reset key beside the slider. Blue pop-up light. Knurled knob for the side weight of the arm on the left of the bracket, its end at about (334, 68), 32 above the top face, axis along the gimbal. Champagne-grey arm and EP adaptor. Tolerance 1 mm.',
        src="A+KNOB+GX2+GX3",
    ),
    dict(
        name="SL-1200MK3D",
        what="Older sister with the same cover, headshell and reset key. Print and label read SL-1200MK3D, 13.5 W.",
        src="SHELL+COVR",
    ),
    dict(
        name="SL-1200MK6",
        what="Same body and controls as the MK5; print and label read SL-1200MK6 (AC 100 V, 11 W); arm tube satin silver.",
        src="G6F+G6R+G6L",
    ),
]
P.body(
    W,
    D,
    H,
    sd(28.5, "underside of the black base, 56.5 below the top face"),
    corner_r=photo(1.5, "F+COR", "corners of the casting are nearly sharp", 0.7),
    published=dict(
        width_mm=W,
        depth_mm=pub(355, "US11", "35.5 cm, over the hinge holders; the 36.0 cm of our list belongs to the SL-1200GLD"),
        height_mm=pub(172, "US11", "17.2 cm with the cover closed"),
        weight_kg=pub(11.7, "EU", "11.7 kg for the M5G; the US manual of the MK5 says 12 kg"),
    ),
    measured=dict(
        edge_band_h_mm=sd(16.0),
        base_bottom_below_top_face_mm=sd(56.5),
        top_of_pivot_screw_above_top_face_mm=tri(54.1, tol=1.0),
        cover_above_top_face_mm=est(87.0, "published 172 less the measured 85.0; the section drawing gives 88.7", 2),
    ),
    feet=dict(
        count=4,
        dia_mm=55.5,
        centres_mm=[dict(x=32, y=31.7), dict(x=421, y=31.7), dict(x=32, y=318.3), dict(x=421, y=318.3)],
        diameter_mm=55.5,
        shape="black knurled cup with a thin metal ring on its upper edge, on an M6 thread",
    ),
    engine=dict(
        body_color=BLACK,
        face_color=SILVER,
        top_color=SILVER,
        legend_color=INK,
        legend_dim_color="#3a3a3a",
        top_roughness=0.45,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(part="cabinet", material="die-cast aluminium", finish="fine blasted, satin champagne silver", color=SILVER, src="C"),
    dict(part="bottom cover", material="heavy rubber", finish="matt black", color=BLACK, src="U"),
    dict(part="inner base", material="T.N.R.C. (filled resin)", finish="hidden", color="#2a2a2a", src="SEC"),
    dict(
        part="platter",
        material="die-cast aluminium with deadening rubber",
        finish="turned bright edges, black strobe band with raised bright dots",
        color="#c3c3c1",
        src="DOTS",
    ),
]
P.specs = dict(
    drive="direct drive, quartz lock",
    speeds="33 1/3 and 45 rpm",
    pitch_range_pct="+-8 (M5G: +-8 and +-16)",
    starting_torque="1.5 kg cm",
    platter_mm=332,
    platter_weight_kg=1.7,
    tonearm="static balance, S-shaped, gimbal bearing",
    effective_length_mm=230,
    overhang_mm=15,
    offset_deg=22,
    arm_height_range_mm=6,
    stylus_pressure_g="0 to 4",
    effective_mass_g=12,
    shell_weight_g=7.5,
    power_w="13.5 (US, 120 V), 11 (Japan, 100 V, from the label), 15 (M5G, Europe)",
    cable="fixed audio cable with RCA plugs and earth wire, fixed mains cable",
    weight_kg="11.7 (M5G), 12 (US manual of the MK5)",
)
P.io = [
    dict(panel="below", what="fixed audio cable, 2 RCA plugs", count=1),
    dict(panel="below", what="earth wire with a fork", count=1),
    dict(panel="below", what="fixed mains cable", count=1),
]
PV = math.hypot(float(PX) - float(CX), float(PY) - float(CY))
P.check("pivot to spindle: published effective length less overhang", PV, 215, "US11", 1.3)
P.check("height with the closed cover: measured deck 85.0 plus the dome of the section drawing 88.7", 173.7, 172, "US11", 1.2)
P.check(
    "section drawing: deck height over the foot, 69.5 of 143.5 pixels of the published 172, against the solved side views",
    83.3,
    85.0,
    "SEC",
    2.5,
)
P.check("strobe rows 1 to 3 for +6.4 %: 182 against 171 dots", 182 / 171, 1.064, "KEYS", 0.3)
P.check("strobe rows 2 to 3 for +3.3 %: 182 against 176 dots", 182 / 176, 1.033, "KEYS", 0.3)
P.check("strobe rows 4 to 3 for -3.3 %: 182 against 188 dots", 182 / 188, 0.967, "KEYS", 0.3)

# ---- case ----------------------------------------------------------------------------------------------------------------
bx, by = rel(177.9, 173.6)
wx, wy = rel(378.0, 87.0)
ex, ey = rel(34.8, 32.5)
P.part(
    "cabinet",
    "Cabinet",
    "chassis",
    dict(w=W, d=D, h=sd(16.0, "silver edge band")),
    dims=dict(
        corner_r=photo(1.5, "F+COR", tol=0.7),
        top_chamfer_run=photo(2.0, "F+E", tol=0.5),
        top_chamfer_rise=photo(2.0, "F+G", "lower line 1.8 to 2.2 below the top face", 0.3),
        platter_well_dia=two(339.0, tol=1.0),
        platter_well_depth=est(10.0, "floor of the rim step in the section drawing", 2),
        arm_dish_dia=two(122.6, tol=0.6),
        arm_dish_depth=est(13.0, "step in the opening; the black dish fills it", 4),
        arm_opening_dia=two(97.4, "inner opening", 1.0),
        ep_seat_dia=two(41.0),
        power_hole_dia=two(28.8),
        start_hole_w=two(44.9),
        start_hole_d=two(33.6),
        key_hole_w=two(49.7),
        key_hole_d=two(8.6),
        pitch_hole_w=two(29.5),
        pitch_hole_d=two(122.2),
        light_hole_w=two(26.6),
        light_hole_d=two(13.7),
        stand_hole_dia=two(13.4),
        reset_hole_dia=two(16.0),
        hinge_socket_w=photo(59.0, "G", "two sockets: 58.4 and 59.1", 0.8),
        hinge_socket_top=photo(6.2, "G", "below the top face", 0.8),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [0, 14.0], [2.0, 16.0]], w=453, d=350, r=1.5),
            cut(cyl=[339.0, 20], at=[bx, by, 6.0]),
            cut(cyl=[318.0, 40], at=[bx, by, -10]),
            cut(cyl=[122.6, 20], at=[wx, wy, 3.0]),
            cut(cyl=[97.4, 40], at=[*rel(375.5, 87.0), -10]),
            cut(cyl=[41.0, 20], at=[ex, ey, 11.0]),
            cut(
                xy=[[-20.4, -2.0], [20.4, -2.0], [19.0, 7.7], [12.0, 16.6], [0, 20.4], [-12.0, 16.6], [-19.0, 7.7]],
                h=20,
                at=[ex, ey, 9.0],
            ),
        ]
        + [cut(cyl=[6.0, 40], at=[*rel(a, b), -10]) for a, b in ((332.5, 54.0), (425.5, 65.5), (370.0, 141.5))]
        + [
            cut(cyl=[28.8, 40], at=[*rel(24.6, 278.4), -10]),
            cut(box=[44.9, 33.6, 40], r=0.6, at=[*rel(30.75, 323.8), -10]),
            cut(box=[49.7, 8.6, 40], r=0.5, at=[*rel(82.75, 336.3), -10]),
            cut(box=[29.5, 122.2, 40], r=0.4, at=[*rel(416.65, 244.8), -10]),
            cut(xy=slot(26.6, 13.7), h=40, at=[*rel(265.2, 332.8), -10]),
            cut(cyl=[13.4, 40], at=[*rel(314.4, 29.6), -10]),
            cut(cyl=[16.0, 40], at=[*rel(387.0, 282.4), -10]),
        ]
        + [cut(box=[59.0, 12.0, 9.9], at=[*rel(x, 3.0), -0.1]) for x in (85.0, 367.4)],
        "photo",
        "E+D+G",
        0.6,
        base="lower edge of the silver band",
    ),
    look=dict(type="chassis"),
    material="die-cast aluminium",
    colour=SILVER,
    finish="fine blasted satin champagne silver; a bright chamfer runs round the top",
    detail=[
        "One casting: top face, 2 mm chamfer, a straight silver edge down to 16.0 below the top face, then the black bottom cover.",
        "The well of the platter and the dish of the tonearm run into each other at two sharp points.",
        "EP seat: a half-moon, its front part deeper than its rear step.",
        "Two sockets for the cover hinges in the rear edge.",
        "SL-1210MK5 and SL-1210M5G: matt black.",
    ],
    refs=[
        ("E", "every opening of a bare cabinet from above"),
        ("D", "outline and openings, camera solved"),
        ("G", "rear edge with both hinge sockets"),
        ("F", "front left corner, chamfer and band"),
        ("US4", "true-to-scale top view"),
        ("EX1", "exploded view no. 112"),
    ],
    build=["Rounded box with the chamfer of the profile.", "Cut wells, sockets and openings."],
    unknown=["wall thickness", "ribs inside"],
)
RIM = [[13.0, 0], [8.0, 1.3], [5.2, 4.6], [4.2, 10.5], [2.4, 24.0], [1.0, 40.5]]
TC = rel(180.3, 173.4)
spoke = lambda x0, y0, x1, y1, w: dict(
    box=[f3(math.hypot(x1 - x0, y1 - y0)), w, 6.0],
    turn=f3(math.degrees(math.atan2(y1 - y0, x1 - x0))),
    at=[*rel((x0 + x1) / 2, (y0 + y1) / 2), 0.9],
)
P.part(
    "bottom_cover",
    "Bottom cover",
    "chassis",
    dict(
        w=sd(451.0, "1.0 behind the silver band on every side", 1.0),
        d=sd(348.0, tol=1.5),
        h=sd(40.5, "from 16.0 to 56.5 below the top face"),
    ),
    dims=dict(
        bottom_inset=photo(13.0, "G+F", "rounded lower edge", 2),
        rim_w=un(26.0, "flat rim"),
        field_depth=est(5.0, "low field between the ribs, seen only from straight below", 3),
        ring_outer_dia=un(292.0),
        ring_inner_dia=un(256.0),
        rib_w=un(12.5),
        arm_hole_dia=un(41.0),
        arm_boss_dia=un(60.0),
        mains_hole_w=un(40.0),
        mains_hole_d=un(26.6),
    ),
    profile=sol(
        [
            dict(inset=RIM, w=453, d=350, r=6),
            cut(box=[395.0, 294.0, 5.0], r=3, at=[*rel(225.6, 174.0), -0.01]),
            cut(box=[424, 320, 40], r=6, at=[0, 0, 11.0]),
            dict(rz=[[128, 0.8], [146, 0.8], [146, 6], [128, 6], [128, 0.8]], at=[*TC, 0]),
        ]
        + [
            spoke(*q)
            for q in (
                (324.5, 173.5, 206, 173.5, 12.5),
                (180.3, 32, 180.3, 146, 12.5),
                (180.3, 201, 180.3, 318, 12.5),
                (278, 77.7, 200, 154, 13.5),
                (278.3, 269.8, 200, 193, 13.5),
                (423, 173.5, 324, 173.5, 13.5),
                (376, 60, 366, 27, 13.5),
                (424, 90, 406, 90, 13.5),
                (376, 120, 376, 170, 13.0),
                (347, 101, 318, 113, 13.5),
                (278.3, 269.8, 299, 321, 12),
            )
        ]
        + [
            dict(cyl=[60.0, 6.0], at=[*rel(376.0, 90.0), 0.8]),
            dict(xy=slot(54, 40), h=6.0, at=[*rel(180.4, 62.9), 0.8]),
            dict(cyl=[62.0, 6.0], at=[*TC, 1.0]),
        ]
        + [
            dict(cyl=[24.0, 6.0], at=[*rel(a, b), 0.8])
            for a, b in (
                (277.3, 77.7),
                (317.7, 173.6),
                (240.4, 173.5),
                (179.8, 113.9),
                (180.4, 232.6),
                (122.3, 188.6),
                (278.3, 269.8),
                (83.2, 270.4),
                (41.9, 173.2),
            )
        ]
        + [
            cut(cyl=[41.0, 80], at=[*rel(376.0, 90.0), -10]),
            cut(xy=slot(40.0, 26.6), h=80, at=[*rel(180.4, 62.9), -10]),
            cut(cyl=[52.0, 80], at=[*TC, -10]),
        ]
        + [cut(box=[59.0, 12.0, 26.0], at=[*rel(x, 3.0), 21.0]) for x in (85.0, 367.4)],
        "photo",
        "U+G+F",
        1.5,
        base="its underside, 56.5 below the top face",
    ),
    look=dict(type="chassis"),
    material="heavy rubber",
    colour=BLACK,
    finish="matt, fine grain, slightly blue black",
    detail=[
        "A thick tub under the casting; its sides lean in a little and round off below.",
        "Below: a flat rim, a wide ring round the motor with ribs to it, bosses with screws, an open round hole under the tonearm for the cables, an oval hole for the mains cable.",
        "The die-cast motor cap and the die-cast bulge of the transformer look through it.",
        "It is an open tub; the inner base lies in it.",
    ],
    refs=[
        ("U", "whole underside straight from below"),
        ("G", "rear wall with its rounded lower edge"),
        ("F", "front and left wall"),
        ("SEC", "section: rubber tub round the inner base"),
        ("EX2", "exploded view no. 115"),
    ],
    build=[
        "Rounded box with the inset profile, hollow it from above.",
        "Cut the field, add ring, ribs and bosses, cut the holes.",
    ],
    unknown=["depth of the field between the ribs", "wall thickness"],
)
P.part(
    "inner_base",
    "Inner base",
    "chassis",
    dict(w=sec(422.0, tol=6), d=est(318.0, "the same gap as at both ends", 8), h=sec(27.0, tol=3)),
    profile=sol(
        [
            dict(inset=[[2, 0], [0, 3], [0, 27.0]], w=422, d=318, r=6),
            cut(cyl=[320, 60], at=[*rel(178.3, 173.8), 5.0]),
            cut(cyl=[52, 80], at=[*TC, -10]),
            cut(cyl=[104, 80], at=[*rel(376.5, 88.0), -10]),
            cut(box=[32, 126, 60], at=[*rel(416.6, 244.8), 4]),
            cut(box=[100, 40, 60], at=[*rel(60, 322), 4]),
            cut(box=[30, 18, 60], at=[*rel(265.2, 332.8), 4]),
            cut(box=[60, 40, 60], r=4, at=[*rel(30, 290), 4]),
        ]
        + [cut(box=[61.0, 22.0, 60], at=[*rel(x, 10.0), -5]) for x in (85.0, 367.4)],
        "drw",
        "SEC",
        4,
        base="floor of the bottom cover",
    ),
    look=dict(type="chassis"),
    material="T.N.R.C., a heavy filled resin",
    colour="#26262a",
    finish="rough, hidden",
    refs=[
        ("SEC", "pink layer between casting and rubber"),
        ("EX2", "exploded view no. 116: ribs, wells and openings"),
        ("GX2", "the same part in the M5G"),
    ],
    build=["Only for an exploded view: block with the wells cut out."],
    unknown=["its ribs in detail"],
)
P.part(
    "foot_cup",
    "Seat of the foot",
    "chassis",
    dict(dia=un(56.5), h=est(16.0, "its upper end is hidden in the bottom cover", 3)),
    dims=dict(
        stands_below_cover=sd(10.5, "from 56.5 to 67.0 below the top face", 1.5),
        wall=un(4.0),
        bolt_plate_dia=un(12.5, "bright washer with a hexagon in its middle"),
    ),
    profile=sol(
        [
            dict(rz=[[24.0, 0], [27.8, 0], [28.2, 0.6], [28.2, 16], [0, 16], [0, 9.0], [24.0, 9.0], [24.0, 0]]),
            dict(cyl=[12.5, 0.8], at=[0, 0, 8.25], colour="#b9b7ae", metal=True),
            dict(cyl=[7.0, 1.2], at=[0, 0, 7.9], colour="#2b2b2b"),
        ],
        "photo",
        "U+G",
        1.5,
    ),
    look=dict(type="foot"),
    material="heavy rubber",
    colour=BLACK,
    finish="matt",
    detail=["Every seat has a cross-head screw beside the bolt, toward the corner of the unit."],
    refs=[("U", "four seats with washer and hexagon"), ("G", "black boss above the foot"), ("SEC", "section")],
    build=["Cup open below; the foot dips into it."],
)
KNF = [
    [f3((27.75 if i % 2 else 27.2) * math.cos(math.pi * i / 90)), f3((27.75 if i % 2 else 27.2) * math.sin(math.pi * i / 90))]
    for i in range(180)
]
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=sd(55.5, "two feet in three solved views: 55.3 to 56", 0.8), h=sd(18.0, "from the desk to its ring", 0.8)),
    dims=dict(
        ring_h=photo(1.6, "FEET", "metal ring against the diameter", 0.5),
        knurl_teeth=photo(90, "FEET", "studs round the side", 10),
        knurl_rows=photo(6, "FEET", tol=1),
        neck_dia=photo(15.0, "FEET", "collar against the ring", 1.5),
        thread_dia=photo(6.0, "FEET", "against the ring; M6", 0.6),
        thread_len=photo(13.0, "FEET", tol=2),
    ),
    profile=sol(
        [
            dict(cyl=[51.0, 1.2], colour="#0b0b0b"),
            dict(xy=KNF, h=14.6, at=[0, 0, 1.0]),
            dict(
                rz=[[24.6, 15.4], [27.9, 15.4], [27.9, 17.4], [27.3, 18.0], [24.6, 18.0], [24.6, 15.4]],
                colour="#bdb79f",
                metal=True,
            ),
            dict(rz=[[0, 15.0], [24.6, 15.0], [24.4, 16.4], [20.0, 18.6], [12.0, 21.0], [7.6, 22.0], [7.5, 26.0], [0, 26.0]]),
            dict(cyl=[6.0, 11.0], at=[0, 0, 26.0], colour="#b79f58", metal=True),
        ]
        + [
            dict(rz=[[27.6, a], [27.8, a + 0.1], [27.8, a + 0.5], [27.6, a + 0.6], [27.6, a]], colour="#050505")
            for a in (3.3, 5.7, 8.1, 10.5, 12.9)
        ],
        "photo",
        "FEET+G",
        1,
    ),
    look=dict(type="foot"),
    material="rubber cup with a spring inside, metal ring, steel thread",
    colour="#141416",
    finish="square knurl, matt; thin satin ring, silver to pale gold",
    detail=[
        "Six rows of small square studs round the side.",
        "Soft dome with a collar in its middle; the bolt goes into the seat.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("FEET", "four feet from above"),
        ("FEET2", "four more, pale gold ring"),
        ("G6S", "foot under an MK6"),
        ("COR", "foot under the MK5"),
        ("SEC", "section with its spring"),
    ],
    build=["Revolve the parts, square knurl on the side."],
    unknown=["felt or rubber below"],
)
P.part(
    "motor_cap",
    "Motor cap below",
    "other",
    dict(dia=un(47.5, "46.4 across, 49 along"), h=sec(17.0, "how deep the casting hangs through the cover", 3)),
    dims=dict(lug_dia=un(8.0, "three round lugs on its edge")),
    profile=sol(
        [dict(rz=[[0, 0], [21.8, 0], [23.4, 1.4], [23.7, 17], [0, 17]])]
        + [
            dict(cyl=[8.0, 14], at=[f3(21.8 * math.sin(math.radians(a))), f3(-21.8 * math.cos(math.radians(a))), 1.0])
            for a in (0, 121, 239)
        ],
        "photo",
        "U",
        2,
    ),
    look=dict(type="other"),
    material="die-cast aluminium",
    colour="#c6c5bd",
    finish="rough casting",
    refs=[("U", "light disc with three lugs"), ("SEC", "cup under the motor")],
    build=["Cup with a soft lower edge and three lugs."],
)
TRO = [(102.2, 62.9), (86.8, 73.2), (47.4, 136.7), (64.5, 158.2), (113.1, 177.9), (146.1, 157.8), (161.8, 109.0), (127.2, 74.2)]
TRI = [(91.8, 84.6), (60.0, 125.9), (106.4, 160.9), (140.6, 114.9)]
P.part(
    "transformer_bulge",
    "Transformer bulge below",
    "other",
    dict(w=un(114.4), d=un(115.0), h=est(10.0, "depth is not visible from straight below", 5)),
    dims=dict(step_side_a=un(52.1), step_side_b=un(58.1)),
    profile=sol(
        [
            dict(xy=[[f3(a - 104), f3(b - 120)] for a, b in TRO], h=8.0, at=[0, 0, 2.0], round=0.8),
            dict(xy=[[f3(a - 104), f3(b - 120)] for a, b in TRI], h=2.6, round=0.8),
        ],
        "photo",
        "U",
        2,
    ),
    look=dict(type="other"),
    material="die-cast aluminium",
    colour="#c6c5bd",
    finish="rough casting, round ejector marks",
    refs=[("U", "eight-sided light plate with a square step"), ("EX1", "pocket in the casting for the transformer")],
    build=["Eight-sided plate with a square step on it."],
    unknown=["its depth"],
)
P.part(
    "bottom_screw",
    "Bottom screw with washer",
    "screw",
    dict(dia=un(14.5, "washer"), h=est(2.6, "washer and pan head", 0.8)),
    dims=dict(head_dia=un(6.0, tol=0.8)),
    profile=sol(
        [
            dict(cyl=[14.5, 0.8], colour="#1c1c1e"),
            dict(cyl=[6.0, 1.8], at=[0, 0, 0.8], bevel=0.5),
            cut(box=[3.4, 0.8, 2.0], at=[0, 0, 1.7]),
            cut(box=[0.8, 3.4, 2.0], at=[0, 0, 1.7]),
        ],
        "photo",
        "U",
        0.8,
    ),
    look=dict(type="screw"),
    material="steel, black washer",
    colour="#8d8d90",
    finish="dull",
    refs=[("U", "eleven round the motor"), ("EX2", "exploded view no. 69")],
    build=["Pan head with a cross recess on a wide washer."],
)
P.part(
    "case_screw",
    "Bottom screw",
    "screw",
    dict(dia=un(6.0, tol=1), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(seat_dia=un(14.0)),
    profile=sol(
        [dict(cyl=[6.0, 1.8], bevel=0.5), cut(box=[3.4, 0.8, 2.0], at=[0, 0, 0.9]), cut(box=[0.8, 3.4, 2.0], at=[0, 0, 0.9])],
        "photo",
        "U",
        0.8,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d90",
    finish="dull",
    refs=[("U", "round the rim and in the four foot seats"), ("EX2", "exploded view no. 74")],
    build=["Pan head with a cross recess in a round seat."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
hg = lambda v, how="scale .15 mm per pixel from the holder in its socket", tol=2.0: photo(v, "HINGE", how, tol)
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(
        w=photo(58.0, "G", "fills the socket", 1.0),
        hgt=photo(29.0, "G", "from 6.2 to 35.5 below the top face", 1.2),
        protrude=est(5.0, "published depth 355 less the measured body 350", 1.5),
    ),
    dims=dict(block_w=hg(46.0), step_w=hg(18.8), block_h=hg(27.6), screw_pitch=hg(33.5)),
    profile=sol(
        [
            dict(box=[58.0, 29.0, 1.0]),
            dict(pts=[[-23.0, 1.0], [23.0, 1.0], [22.4, 4.0], [-22.4, 4.0]], d=27.6, axis=[0, 0, 1]),
            dict(box=[18.8, 25.0, 1.6], at=[0, 1.2, 3.4], bevel=0.5),
            cut(box=[15.0, 22.0, 3.2], at=[0, 5.0, 0.9]),
        ]
        + [cut(cyl=[7.4, 3], at=[x, 0, 2.2]) for x in (-16.7, 16.7)],
        "photo",
        "HINGE+G",
        1.5,
        base="rear wall",
    ),
    look=dict(type="hinge"),
    material="moulded plastic",
    colour="#151517",
    finish="leather-like grain, matt",
    detail=[
        "A grained block with a raised middle part; the steel arm of the cover drops into it from above.",
        "A nut plate of steel sits behind it inside.",
    ],
    refs=[
        ("HINGE", "both holders with their screws"),
        ("G", "sockets in the bare cabinet, two holes each"),
        ("G6R", "holders on a complete unit"),
        ("EX2", "exploded view no. 66"),
    ],
    build=["Plate, block and middle part from the solids.", "Cut the socket from above and two screw seats."],
    unknown=["depth of the socket"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=hg(6.0, tol=0.8), h=est(2.0, "pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("HINGE", "four with round heads"), ("G6R", "two per holder")],
    build=["Pan head with a cross recess."],
)
P.part(
    "serial_label",
    "Serial label",
    "plate",
    dict(
        w=photo(48.0, "G+G6S", "x 404 to 452", 1.5),
        hgt=photo(12.4, "G+G6S", "18.6 to 31 below the top face", 1),
        protrude=est(0.2, "thin film", 0.1),
    ),
    look=dict(type="plate"),
    material="film",
    colour="#d9d8d2",
    finish="satin white, black digits",
    refs=[("G", "near the corner"), ("G6S", "the same place on an MK6")],
    build=["Thin film; leave the digits out."],
)
P.part(
    "rating_label",
    "Rating label",
    "plate",
    dict(w=photo(46.0, "G+G6L", tol=3), hgt=photo(28.0, "G+G6L", tol=3), protrude=est(0.2, "thin film", 0.1)),
    look=dict(type="plate"),
    material="film",
    colour="#1b1b1d",
    finish="black with silver printing",
    printed=["SL-1200MK5", "DIRECT DRIVE TURNTABLE SYSTEM", "100V 11W 50/60Hz", "Made in Japan (in Japanese)"],
    refs=[("G", "near the other corner"), ("G6L", "the same label of an MK6 close up")],
    build=["Thin film; maker logo and approval marks stay blank."],
)
P.part(
    "audio_cable",
    "Fixed audio cable with two RCA plugs",
    "cable",
    dict(dia=photo(5.5, "TE+TD", "against the plugs", 1.0), length=est(1500, "not published", 400)),
    dims=dict(plug_len=photo(42, "TE", tol=5), plug_dia=photo(11.0, "TE", tol=1.5)),
    profile=sol(
        [
            dict(path=[[0, 0, 33], [0, -8, 22], [-3, -40, 8], [-8, -92, 3.0], [-20, -122, 3.0], [-140, -126.5, 5.5]], dia=5.5),
            dict(path=[[5.6, 0, 33], [5.6, -8, 22], [3, -42, 8], [-1, -98, 3.0], [-20, -130, 3.0], [-140, -139, 5.5]], dia=5.5),
        ]
        + [
            q
            for y, c in ((-126.5, "#d21f2a"), (-139.0, "#ece2cb"))
            for q in (
                dict(
                    rz=[[0, 0], [3.0, 0], [3.8, 9], [4.4, 12], [5.5, 18], [5.5, 34], [0, 34]],
                    at=[-140, y, 5.5],
                    axis=[-1, 0, 0],
                    colour=c,
                ),
                dict(cyl=[8.4, 7.0], at=[-173, y, 5.5], axis=[-1, 0, 0], colour="#c9a24a", metal=True),
                dict(cyl=[3.2, 9.0], at=[-179, y, 5.5], axis=[-1, 0, 0], colour="#c9a24a", metal=True),
            )
        ],
        "photo",
        "TE+TF",
        5,
        base="desk; the point is where it leaves the bottom",
    ),
    look=dict(type="cable"),
    material="black twin cable, red and cream grips, gilt plugs",
    colour="#141415",
    finish="satin, white lettering along it",
    detail=["It leaves the round hole under the tonearm."],
    refs=[
        ("TE", "both plugs"),
        ("TD", "where it leaves the arm base"),
        ("G6C", "plugs of an MK6"),
        ("US6", "how it is connected"),
        ("EX3", "exploded view no. 82"),
    ],
    build=["Two round cores side by side, stepped grips, gilt plugs."],
    unknown=["length"],
)
P.part(
    "earth_wire",
    "Earth wire with fork",
    "cable",
    dict(dia=photo(2.0, "TF", tol=0.6), length=est(1500, "not published", 400)),
    dims=dict(fork_w=photo(7.0, "TF", tol=1.5)),
    profile=sol(
        [
            dict(path=[[0, 0, 33], [2, -10, 20], [10, -60, 4], [20, -104, 1.2], [60, -122, 1.2]], dia=2.0),
            dict(box=[9.0, 2.0, 0.8], at=[66.0, -120.0, 0.8], colour="#b9b9bb", metal=True),
            dict(box=[9.0, 2.0, 0.8], at=[66.0, -124.6, 0.8], colour="#b9b9bb", metal=True),
            dict(box=[5.0, 6.6, 0.8], at=[62.0, -122.3, 0.8], colour="#b9b9bb", metal=True),
        ],
        "photo",
        "TF",
        5,
        base="desk",
    ),
    look=dict(type="cable"),
    material="black wire, plated fork",
    colour="#141415",
    finish="satin",
    refs=[("TF", "thin wire with its fork"), ("US6", "phono earth lead"), ("EX3", "exploded view no. 83")],
    build=["Thin wire with an open fork at its end."],
    unknown=["length"],
)
P.part(
    "mains_cable",
    "Fixed mains cable",
    "cable",
    dict(
        w=est(7.0, "usual flat twin cable", 1.0), h=est(4.0, "usual flat twin cable", 0.8), length=est(2000, "not published", 500)
    ),
    dims=dict(plug_w=est(26.0, "flat plug with two blades, Japan and USA", 3)),
    profile=sol(
        [
            dict(path=[[0, 0, 33], [0, -10, 20], [-10, -40, 5], [-30, -84, 2.4], [-50, -94, 2.4], [-104, -96, 2.4]], dia=4.0),
            dict(path=[[3, 0, 33], [3, -10, 20], [-7, -42, 5], [-28, -87, 2.4], [-50, -97, 2.4], [-104, -99, 2.4]], dia=4.0),
            dict(box=[24.0, 14.0, 11.0], r=2, bevel=1.5, at=[-114.0, -97.5, 0.2]),
            dict(box=[14.0, 26.0, 11.0], r=2, bevel=1.5, at=[-121.0, -97.5, 0.2]),
            dict(box=[16.0, 1.5, 6.3], at=[-136.0, -91.2, 2.6], colour="#b9b7ae", metal=True),
            dict(box=[16.0, 1.5, 6.3], at=[-136.0, -103.8, 2.6], colour="#b9b7ae", metal=True),
        ],
        "est",
        "EX1",
        8,
        base="desk",
    ),
    look=dict(type="cable"),
    material="black twin cable",
    colour="#141415",
    finish="satin",
    refs=[("GX1", "exploded view no. 65: cable with its plug"), ("US6", "power supply cord"), ("U", "oval hole it comes out of")],
    build=["Two round cores side by side with a flat plug; the plug depends on the country."],
    unknown=["length", "plug of the European model"],
)

# ---- under the platter ---------------------------------------------------------------------------------------------------
we = lambda v, how="flattened at 3 below the top face", tol=2.0: photo(v, "E", how, tol)


def vent(a0, a1, n, r0, r1, w=4.0):
    out = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        q = lambda r, s: [f3(r * math.sin(a) + s * math.cos(a)), f3(-r * math.cos(a) + s * math.sin(a))]
        out += [[q(r0, -w / 2), q(r1, -w / 2), q(r1, w / 2), q(r0, w / 2)]]
    return out


VENTS = (
    vent(-20, 24, 10, 88, 116)
    + vent(-18, 22, 8, 68, 84)
    + vent(66, 127, 11, 104, 128)
    + vent(74, 128, 10, 68, 90)
    + vent(181, 214, 7, 104, 122)
    + vent(181, 214, 7, 68, 90)
)
LEFTGAP = disc(0, 0, 164.0, 14, 265, 311) + disc(0, 0, 146.0, 14, 265, 311)[::-1]
P.part(
    "well_lid",
    "Vent plate under the platter",
    "plate",
    dict(dia=we(323.0, "flange", 2), h=est(3.0, "shallow pressed plate; the vents are seen, the depth is not", 2)),
    dims=dict(
        centre_hole_dia=we(101.0),
        vent_w=we(4.0, tol=0.8),
        notch_dia=we(9.0, "three half-round notches at the edge"),
        cut_from_deg=we(265, "cut away beside the strobe lamp, degrees from the rear edge, clockwise", 3),
        cut_to_deg=we(311, tol=3),
    ),
    profile=sol(
        [
            dict(xy=disc(0, 0, 161.5, 90), holes=[circle(50.5, 48)] + VENTS, h=1.2),
            dict(rz=[[50.5, 0], [54.0, 0], [54.0, 3.0], [52.0, 3.0], [50.5, 1.4], [50.5, 0]]),
            cut(xy=LEFTGAP, h=10, at=[0, 0, -4]),
        ]
        + [cut(cyl=[9.0, 10], at=[f3(a - 178.3), f3(b - 173.8), -4]) for a, b in ((219.0, 20.0), (333.0, 213.0), (138.0, 325.0))],
        "photo",
        "E",
        2,
    ),
    look=dict(type="plate"),
    material="moulded plastic",
    colour="#1b2027",
    finish="satin, dark blue black",
    detail=[
        "Three pressed sectors with rows of vents, a stepped collar round the motor.",
        "It is cut away at the left, where the casting has two long windows.",
        "Five black screws hold it.",
    ],
    refs=[
        ("E", "plate in the bare cabinet"),
        ("EX1", "exploded view no. 118 with screws 77"),
        ("GX1", "the same part in the M5G"),
    ],
    build=["Disc with vents, collar and the cut at the left."],
    unknown=["depth", "the exact pattern of the vents is simplified"],
)
P.part(
    "well_screw",
    "Screw of the vent plate",
    "screw",
    dict(dia=we(5.6, tol=0.8), h=est(1.8, "pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("E", "five on the flange"), ("EX1", "exploded view no. 77")],
    build=["Pan head with a cross recess."],
)
sh = lambda v, how="against the spindle of 7.1", tol=2.0: photo(v, "SHAFT", how, tol)
P.part(
    "motor_hub",
    "Motor with brass hub",
    "other",
    dict(dia=sh(62.0, "black ring on the coils", 5), h=est(16.0, "the hub goes up into the platter", 5)),
    dims=dict(ring_inner_dia=sh(34.0, tol=4), hub_top_dia=sh(8.5, tol=1), hub_foot_dia=sh(12.5, tol=1.5), hub_h=sh(20.0, tol=3)),
    profile=sol(
        [
            dict(rz=[[17, 0], [31, 0], [31, 4.0], [29.5, 5.0], [18.5, 5.0], [17, 3.0], [17, 0]]),
            dict(rz=[[0, 0], [9.0, 0], [9.0, 3], [6.2, 4.0], [0, 4.0]], colour="#b9b9b6", metal=True),
            dict(rz=[[0, 4.0], [6.2, 4.0], [4.3, 16.0], [0, 16.0]], colour="#c79b3b", metal=True),
        ]
        + [
            dict(
                box=[9.0, 14.0, 5.0],
                turn=30 * i,
                at=[f3(33.0 * math.sin(math.radians(30 * i))), f3(-33.0 * math.cos(math.radians(30 * i))), -3.0],
                colour="#4d6a2c",
            )
            for i in range(12)
        ],
        "photo",
        "SHAFT",
        3,
    ),
    look=dict(type="other"),
    material="brass cone, black resin ring, green coils",
    colour="#1a1a1b",
    finish="bright cone",
    refs=[("SHAFT", "maker close-up"), ("SEC", "section of motor and hub"), ("EX1", "exploded view nos. 1 to 3 and 63")],
    build=["Ring, twelve coils under it, brass cone; the platter hides it."],
    unknown=["number of coils", "true heights"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
dg = lambda v, how="solved on 1,176 dots", tol=0.3: photo(v, "D+A", how, tol)
CONE = lambda r: 7.8 - (r - 153.9) * 0.66 + 6.0
ROWS = [
    (153.9, 171, -0.74, 2.1, 1.7),
    (156.7, 176, -0.21, 2.1, 1.7),
    (160.3, 182, -0.43, 3.3, 3.1),
    (163.3, 188, -0.71, 2.1, 1.7),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=pub(332, "US11", "33.2 cm"),
        h=photo(15.6, "D+G+SEC", "from 6.0 below to 9.6 above the top face; the part in the well is from the drawing", 1.0),
    ),
    dims=dict(
        cone_angle_deg=dg(33.4, "heights and radii of the four rows", 1.5),
        shoulder_dia=dg(301.2, "edge between the black band and the bright shoulder", 0.8),
        top_above_face=dg(9.6, tol=0.7),
        dot_rows=4,
        dot_small_dia_top=dg(1.7, tol=0.3),
        dot_big_dia_top=dg(3.1, tol=0.2),
        dot_rise=photo(0.5, "DOTS", "shaded side of the studs", 0.3),
        finger_hole_dia=photo(22.0, "PLAT", "two holes against the platter", 3),
        finger_hole_r=photo(112.0, "PLAT", tol=5),
        label_w=photo(80.0, "PLAT", "light card against the platter", 6),
        label_d=photo(42.0, "PLAT", tol=5),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 3.0],
                    [120, 3.0],
                    [150, 0],
                    [165.0, 0],
                    [166.0, 0.8],
                    [166.0, 6.3],
                    [164.6, 7.0],
                    [150.9, 15.0],
                    [150.2, 15.5],
                    [148.9, 15.6],
                    [147.6, 15.3],
                    [0, 15.3],
                ]
            ),
            dict(rz=[[151.0, 14.75], [164.4, 5.9], [164.4, 6.9], [151.0, 15.75], [151.0, 14.75]], colour="#101011"),
            dict(rz=[[4, 15.3], [147.4, 15.3], [147.4, 15.45], [4, 15.45], [4, 15.3]], colour="#17171a"),
        ]
        + [cut(cyl=[22.0, 40], at=[s * 112.0, 0, -5]) for s in (-1, 1)]
        + [dict(box=[80.0, 42.0, 0.1], r=2, at=[0, 38.0, 15.45], colour="#cfcfcd")],
        "photo",
        "D+A+DOTS",
        0.5,
        base="6.0 below the top face, in the well",
        dots=[
            dict(r=r, z=f3(CONE(r)), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.5, lean_deg=33.4) for r, n, ph, b, t in ROWS
        ],
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcda"),
    material="die-cast aluminium, black deadening rubber inside",
    colour="#c3c3c1",
    finish="bright turned lip and shoulder; the cone between them is black with raised bright dots",
    detail=[
        "Four rows of studs from the spindle out: 171 small (+6.4 %), 176 small (+3.3 %), 182 big (0), 188 small (-3.3 %).",
        "Counted on whole circles in two pictures: median error of a dot 0.05 to 0.1 mm.",
        "first_deg counts from the rear edge, clockwise seen from above, as in the main picture.",
        "Under the mat: black top with two finger holes left and right and a light card with a note.",
        "Underneath: magnet of the motor with two screws, deadening rubber, three ribs.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("DOTS", "studs, lip and shoulder close up"),
        ("D", "all four rows, camera solved"),
        ("A", "all four rows from above"),
        ("PLAT", "top without mats"),
        ("US5", "underside"),
        ("SEC", "section"),
        ("EX1", "exploded view no. 117"),
        ("US11", "33.2 cm, 1.7 kg"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 717 studs from dots.", "Cut the two finger holes."],
    unknown=["exact underside"],
)
P.part(
    "turntable_mat",
    "Mat",
    "other",
    dict(
        dia=dg(295.5, "edge between the bright shoulder and the mat", 1.5), h=dg(3.2, "from 9.6 to 12.8 above the top face", 0.7)
    ),
    dims=dict(
        hole_dia=est(7.4, "fits the spindle", 0.3),
        ring_dia=dg(286.0, "grey blue printed ring", 3),
        ring_w=photo(1.6, "ARM+SHELLP", "against the strobe dots", 0.4),
    ),
    look=dict(type="platter"),
    material="black felt slip mat on the platter",
    colour="#141416",
    finish="felt; one thin grey blue ring near the edge",
    detail=[
        "The unit comes with a rubber mat and with a slip sheet; used units mostly carry the felt mat shown here. The height of 3.2 may be two layers."
    ],
    refs=[
        ("D", "mat on the platter"),
        ("ARM", "felt and printed ring"),
        ("MAT", "the thin rubber mat with its rings"),
        ("US2", "accessories: turntable mat and slip sheet"),
        ("EX1", "exploded view no. 120"),
    ],
    build=["Flat disc, one printed ring; the maker logo on the mat stays blank."],
    unknown=["whether a sheet lies under the felt"],
)
P.part(
    "slip_sheet",
    "Disc slip sheet",
    "other",
    dict(dia=est(300.0, "fits a 30 cm record; the maker shows it without a scale", 5), h=est(1.0, "thin sheet", 0.6)),
    dims=dict(hole_dia=est(7.4, "fits the spindle", 0.3)),
    look=dict(type="platter"),
    material="printed felt or film (est)",
    colour="#18181a",
    finish="black, thin light ring at the edge, maker name twice",
    refs=[("SHEET", "maker picture"), ("US2", "accessories")],
    build=["Loose accessory: thin disc; the maker logo stays blank."],
    unknown=["size", "material"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=dg(7.1, "6.9 to 7.1", 0.3), h=dg(10.3, "from 12.8 to 23.1 above the top face", 0.6)),
    profile=dict(
        kind="revolve",
        base="top of the mat",
        rz=[[0, 0], [3.55, 0], [3.55, 6.6], [3.2, 8.4], [2.2, 9.7], [0, 10.3]],
        c="photo",
        src="D+SHAFT",
        tol=0.6,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfcfd0",
    finish="polished, round top",
    refs=[("SHAFT", "round top close up"), ("D", "height, camera solved"), ("SEC", "section")],
    build=["Revolve the profile."],
)

# ---- power, start, speed -------------------------------------------------------------------------------------------------
P.part(
    "power_sleeve",
    "Power knob, silver sleeve",
    "knob",
    dict(dia=two(28.2, "base 27.8 to 28.6", 0.5), h=two(16.7, tol=0.6)),
    dims=dict(
        window_from_deg=est(36, "lamp window toward the platter; its ends are hidden", 12),
        window_to_deg=est(100, "lamp window toward the platter; its ends are hidden", 12),
    ),
    profile=sol(
        [
            dict(rz=[[0, -6], [14.1, -6], [14.1, 16.0], [13.6, 16.7], [0, 16.7]]),
            cut(
                xy=[[0, 0]]
                + [[f3(17 * math.sin(math.radians(a))), f3(-17 * math.cos(math.radians(a)))] for a in range(36, 101, 4)],
                h=12.6,
                at=[0, 0, 1.0],
            ),
        ],
        "photo",
        "D+KEYS",
        0.5,
        base="top face; it goes on into its hole",
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="aluminium",
    colour="#b9b9b6",
    finish="satin turned, soft upright reflections",
    refs=[
        ("KEYS", "sleeve close up"),
        ("D", "size, camera solved"),
        ("J", "inset of the lit knob"),
        ("EX2", "exploded view no. 21"),
    ],
    build=["Cylinder with a small bevel at the top.", "Cut the window for the lamp toward the platter."],
)
RIBS = [
    [
        f3((13.2 if i % 2 else 12.5) * math.sin(math.radians(3 * i))),
        f3(-(13.2 if i % 2 else 12.5) * math.cos(math.radians(3 * i))),
    ]
    for i in range(120)
]
P.part(
    "power_cap",
    "Power knob, cap",
    "knob",
    dict(dia=photo(26.4, "KEYS", "against the sleeve", 0.6), h=two(1.7, "from 16.7 to 18.4 above the top face", 0.5)),
    dims=dict(face_dia=photo(20.4, "KEYS", "flat disc inside the ribs", 0.8), rib_count=photo(60, "KEYS", tol=8)),
    profile=sol([dict(xy=RIBS, h=1.2), dict(rz=[[0, 1.1], [12.4, 1.1], [10.6, 1.7], [0, 1.7]])], "photo", "KEYS+D", 0.4),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#141416",
    finish="satin black, ring of small ribs, white printing",
    printed=["off", "on", "power", "arc with an arrow head at each end and a small mark in its middle"],
    motion=dict(kind="rotate", axis="z", range_deg=est(45, "half of the printed arc", 20)),
    refs=[("KEYS", "printing and ribs"), ("D", "height"), ("US4", "power switch"), ("EX2", "exploded view no. 23")],
    build=["Disc with a ring of 60 ribs, bevel to the flat face.", "Printing lies on it, level 18.4."],
)
P.part(
    "strobe_lamp",
    "Strobe lamp window",
    "lamp",
    dict(
        w=est(10.0, "chord of the window", 2),
        d=est(10.0, "chord of the window", 2),
        h=est(12.4, "from just above the top face to the cap", 1.5),
    ),
    profile=sol(
        [
            dict(
                xy=disc(0, 0, 14.0, 12, 37, 99) + disc(0, 0, 12.2, 12, 37, 99)[::-1],
                h=12.4,
                at=[0, 0, 1.1],
                colour="#ff3b46",
                glow=1.0,
            )
        ],
        "est",
        "J",
        2,
        base="top face",
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff3b46", where="glows through the side of the sleeve onto the dots; also the pilot lamp"),
    material="clear red plastic",
    colour="#ff3b46",
    finish="gloss",
    refs=[("J", "inset: lit knob"), ("US4", "stroboscope illuminator"), ("EX2", "exploded view no. 21 with its window")],
    build=["Curved window in the sleeve."],
    unknown=["exact start and end of the window round the sleeve"],
)
P.part(
    "start_frame",
    "Frame of the start/stop button",
    "bezel",
    dict(w=two(44.9), d=two(33.6), h=est(4.4, "depth of the black frame", 1.5)),
    dims=dict(wall=two(1.4, tol=0.4)),
    profile=sol(
        [dict(xy=rect(44.9, 33.6), holes=[rect(42.2, 31.0)], h=4.4), dict(box=[43.4, 32.0, 0.8])],
        "photo",
        "D+KEYS",
        0.5,
        base="3.6 below the top face",
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black",
    refs=[("KEYS", "black frame, wider at the right side"), ("D", "outline, camera solved"), ("E", "opening with the frame out")],
    build=["Thin frame a little above the top face."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "Start/stop button",
    "button",
    dict(w=two(39.4, "x 10.9 to 50.3"), d=two(29.6, "y 309.4 to 339"), h=two(2.8, "top above the top face", 0.4)),
    dims=dict(side_below_face=est(2.0, "it goes down into the frame", 0.8), edge=photo(0.8, "KEYS", tol=0.3)),
    profile=sol(
        [dict(inset=[[-0.4, -2.0], [-0.3, 2.0], [0.5, 2.8]], w=39.4, d=29.6, r=0.4)], "photo", "D+KEYS", 0.4, base="top face"
    ),
    look=dict(type="button", style="metal_top"),
    material="aluminium cap",
    colour="#aeaca8",
    finish="brushed left to right, bright bevel",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.5)),
    printed=["start . stop, upright thin letters, black"],
    refs=[("KEYS", "close up"), ("D", "outline and height"), ("US4", "start/stop button"), ("EX2", "exploded view no. 28")],
    build=["Plate with a small bevel, brushed."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=two(49.7), d=two(8.6), h=est(4.4, "depth of the black frame", 1.5)),
    dims=dict(wall=two(0.8, tol=0.3)),
    profile=sol(
        [dict(xy=rect(49.7, 8.6), holes=[rect(48.1, 7.0)], h=4.4), dict(box=[48.4, 7.4, 0.8]), dict(box=[1.6, 7.0, 3.4])],
        "photo",
        "D+KEYS",
        0.5,
        base="3.6 below the top face",
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black",
    refs=[("KEYS", "frame with a gap between the keys"), ("D", "outline"), ("E", "opening")],
    build=["Thin frame, dark gap between the keys."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=two(22.6, "half of the frame less the gap"), d=two(6.2), h=two(2.7, "top above the top face", 0.4)),
    dims=dict(window_w=two(3.7), window_d=two(1.2), window_x=two(6.9, "middle of the window from the middle of the key", 0.5)),
    profile=sol(
        [
            dict(inset=[[-0.15, -2.0], [-0.1, 2.1], [0.4, 2.7]], w=22.6, d=6.2, r=0.3),
            dict(box=[4.3, 1.8, 0.06], at=[6.9, -0.2, 2.67], colour="#1a1012"),
            dict(box=[3.7, 1.2, 0.12], at=[6.9, -0.2, 2.67], colour="#c81f35", glow=0.8),
        ],
        "photo",
        "D+KEYS",
        0.4,
        base="top face",
    ),
    look=dict(type="button", style="slim"),
    material="plastic with a silver face",
    colour="#c4c2ba",
    finish="satin silver, black digits, small window at the right end",
    light=dict(colour="#ff2a3d", where="small window; dark brown when off"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.5)),
    refs=[
        ("KEYS", "both keys close up"),
        ("D", "outline and windows"),
        ("US4", "speed select buttons"),
        ("EX2", "exploded view nos. 26, 27"),
    ],
    build=["Slim key with a small bevel, lit window at the right end."],
)

# ---- stylus light, stand, adaptor ----------------------------------------------------------------------------------------
P.part(
    "light_plate",
    "Plate of the stylus light",
    "plate",
    dict(w=two(26.4, "x 252 to 278.4"), d=two(13.6, "y 326 to 339.6"), h=est(2.2, "usual insert", 0.8)),
    dims=dict(
        post_hole_dia=two(11.5),
        pit_dia=two(11.0, "stepped dish round the button", 0.5),
        pit_depth=est(3.0, "seen from above only", 1.5),
    ),
    profile=sol(
        [
            dict(xy=slot(26.4, 13.6), holes=[circle(5.75, 36, -6.8, -0.3), circle(5.5, 36, 6.6, -0.3)], h=2.2),
            dict(cyl=[12.6, 0.5], at=[-6.8, -0.3, -4.0], colour="#111112"),
            dict(
                rz=[[3.0, -1.6], [5.6, -1.6], [5.6, 0.6], [4.4, 0.6], [4.0, -0.8], [3.0, -0.8], [3.0, -1.6]],
                at=[6.6, -0.3, 0],
                colour="#a3a19a",
                metal=True,
            ),
            dict(cyl=[11.4, 0.5], at=[6.6, -0.3, -2.0], colour="#3a3a3b"),
        ],
        "photo",
        "D+COR+C",
        0.4,
    ),
    look=dict(type="plate"),
    material="metal insert",
    colour="#b3b1a9",
    finish="satin silver, thin black gap round it, bright inner edge",
    refs=[
        ("C", "plate, post and button"),
        ("D", "the same, camera solved"),
        ("E", "plate in the bare cabinet"),
        ("COR", "at an angle"),
    ],
    build=["Slot-shaped plate level with the top face, hole and stepped dish."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(dia=two(10.3), h=photo(28.0, "C+D", "raised; three pictures give 27, 29 and 33", 2)),
    dims=dict(
        window_w=photo(4.0, "C", "dark window against the post", 0.8),
        window_h=photo(8.0, "C", tol=1.5),
        window_z=photo(13.0, "C", "lower edge above the top face", 2),
    ),
    profile=sol(
        [
            dict(rz=[[0, -8.0], [5.15, -8.0], [5.15, 27.6], [4.8, 28.0], [0, 28.0]]),
            dict(box=[4.0, 0.8, 8.0], at=[0, -4.95, 13.0], colour="#fff0cf", glow=1.0),
        ],
        "photo",
        "C+COR",
        1,
        base="top face; the shaft goes on below it",
    ),
    look=dict(type="target_light"),
    light=dict(colour="#fff0cf", where="window in its rear side, toward the needle; warm white on the MK5, blue on the M5G"),
    material="aluminium tube",
    colour="#b9b8b2",
    finish="satin turned, star reflection on the flat top",
    motion=dict(kind="lift", axis="z", travel_mm=est(28.0, "it sinks level with the plate", 2)),
    refs=[
        ("C", "raised post with its window"),
        ("COR", "post at an angle"),
        ("J", "inset of the lit lamp"),
        ("US4", "stylus illuminator"),
        ("EX2", "exploded view no. 38"),
    ],
    build=["Turned tube with a flat top, upright window at its rear side."],
)
P.part(
    "light_button",
    "Button of the stylus light",
    "button",
    dict(dia=two(5.5), h=est(5.0, "stands in its dish, top 1.8 above the top face", 1)),
    dims=dict(top_above_face=two(1.8, tol=0.6)),
    profile=dict(
        kind="revolve",
        base="floor of the dish",
        rz=[[0, 0], [2.75, 0], [2.75, 4.5], [2.2, 5.0], [0, 5.0]],
        c="photo",
        src="D+COR",
        tol=0.5,
    ),
    look=dict(type="button", style="round"),
    material="metal",
    colour="#c9c8c2",
    finish="bright, bevelled top",
    motion=dict(kind="press", axis="z", travel_mm=est(2.0, "usual catch", 1)),
    refs=[("D", "button in its dish"), ("C", "from above"), ("US4", "stylus illuminator switch")],
    build=["Small pin with a bevel."],
)
P.part(
    "headshell_stand",
    "Stand for a spare headshell",
    "other",
    dict(dia=two(13.6, "thin flange on the hole of 13.4", 0.5), h=est(1.0, "thin flange", 0.5)),
    dims=dict(
        hole_dia=photo(9.0, "ARM", "against the flange", 1.0),
        notch_w=photo(2.2, "ARM", tol=0.6),
        depth=est(18.0, "a headshell plug goes in", 6),
    ),
    profile=sol(
        [
            dict(rz=[[4.5, 0], [6.6, 0], [6.6, 0.6], [6.8, 0.6], [6.8, 1.0], [6.0, 1.0], [4.5, 0.2], [4.5, 0]]),
            dict(rz=[[0, -1], [6.6, -1], [6.6, -0.8], [0, -0.8]], colour="#050505"),
            cut(box=[2.2, 11.4, 4], at=[0, 0, -0.7]),
        ],
        "photo",
        "ARM+E",
        0.7,
    ),
    look=dict(type="headshell_stand"),
    material="plastic",
    colour="#131314",
    finish="satin black",
    refs=[("ARM", "dark ring with its notches"), ("E", "open hole in the bare cabinet"), ("US4", "headshell stand")],
    build=["Low ring, a hole with two notches."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "45 rpm adaptor",
    "other",
    dict(dia=two(38.8), h=est(5.0, "usual adaptor; only its top is seen", 1.5)),
    dims=dict(hole_dia=two(7.0, tol=0.6), top_below_face=est(0.2, "level with the top face", 0.6)),
    profile=sol(
        [dict(rz=[[3.6, 0], [19.0, 0], [19.4, 0.5], [19.4, 4.5], [18.9, 5.0], [4.2, 5.0], [3.6, 4.5], [3.6, 0]])],
        "photo",
        "D",
        0.6,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c6c5c0",
    finish="turned, star reflection; champagne on the M5G",
    refs=[
        ("D", "in its seat"),
        ("A", "the champagne one of the M5G"),
        ("US2", "accessory SFWE010"),
        ("E", "empty half-moon seat"),
    ],
    build=["Flat turned disc with a hole."],
    unknown=["height and underside"],
)

# ---- pitch slider --------------------------------------------------------------------------------------------------------
P.part(
    "pitch_plate",
    "Pitch slider plate",
    "plate",
    dict(w=two(29.3, "x 402 to 431.3"), d=two(122.0, "y 183.8 to 305.8"), h=est(1.0, "floor of the trough", 0.5)),
    dims=dict(
        scale_w=two(10.0, "level strip at the left with the scale"),
        trough_below_face=two(2.3, tol=0.5),
        slot_x=two(420.6, tol=0.3),
        slot_w=two(2.5),
        slot_len=two(110.3),
    ),
    profile=sol(
        [
            dict(xy=rect(29.3, 122.0), holes=[[[f3(3.98 + b), f3(0.35 + a)] for a, b in slot(110.3, 2.5)]], h=1.0),
            dict(box=[10.0, 122.0, 3.2], at=[-9.65, 0, 0]),
            dict(box=[0.8, 122.0, 3.2], at=[14.25, 0, 0]),
            dict(box=[19.6, 0.8, 3.2], at=[4.9, -60.6, 0]),
            dict(box=[19.6, 0.8, 3.2], at=[4.9, 60.6, 0]),
            dict(box=[8, 114, 0.3], at=[4.0, 0, -4.0], colour="#060606"),
        ],
        "photo",
        "D+SHELLP",
        0.5,
        base="3.3 below the top face",
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#aaa8a4",
    finish="brushed along its length, bright edges, a little darker than the cabinet",
    detail=[
        "The left strip with the scale is nearly level with the top face, the right part is a trough 2.3 deep with the slot in it."
    ],
    refs=[
        ("SHELLP", "strip, trough and slot"),
        ("D", "outline, camera solved"),
        ("E", "plate in the bare cabinet"),
        ("C", "from above"),
        ("US9", "pitch control"),
        ("EX2", "exploded view"),
    ],
    build=["Trough with a level strip at the left, one slot."],
)
P.part(
    "pitch_cap",
    "Pitch slider",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(17.6, "SHELLP", "against the plate of 29.3", 1.0),
            d=two(20.5, tol=0.8),
            h=two(7.2, "ridge above the top face", 0.4),
            color="#b1afa9",
            finish="satin",
            line=True,
            line_color="#101011",
        )
    ),
    dims=dict(ridge_d=photo(7.4, "SHELLP", "against the length", 0.8), line_w=photo(0.7, "SHELLP", tol=0.3)),
    profile=sol(
        [
            dict(
                pts=[
                    [-10.2, 0],
                    [-10.2, 1.2],
                    [-9.0, 1.7],
                    [-7.0, 2.6],
                    [-5.2, 4.2],
                    [-4.2, 6.4],
                    [-3.8, 8.6],
                    [-3.4, 9.0],
                    [3.4, 9.0],
                    [3.8, 8.6],
                    [4.2, 6.4],
                    [5.2, 4.2],
                    [7.0, 2.6],
                    [9.0, 1.7],
                    [10.2, 1.2],
                    [10.2, 0],
                ],
                d=17.6,
                turn=90,
            ),
            dict(box=[17.7, 0.7, 0.1], at=[0, 0, 8.95], colour="#101011"),
            dict(box=[7.0, 2.0, 3.0], at=[0, 0, -2.4], colour="#1a1a1b"),
        ],
        "photo",
        "SHELLP+D",
        0.6,
        base="1.8 below the top face",
    ),
    look=dict(type="pitch_fader"),
    material="plastic, metal coat",
    colour="#b1afa9",
    finish="satin silver, hollow flanks, black line over the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=two(100.9, "from the -8 mark to the +8 mark")),
    refs=[
        ("SHELLP", "close up at +8"),
        ("D", "plan and height"),
        ("COR", "from the front"),
        ("US9", "pitch control"),
        ("EX2", "exploded view no. 14"),
    ],
    build=["Pull the side outline 17.6 wide.", "Black line over the ridge."],
)
P.part(
    "zero_light",
    "Zero light of the pitch slider",
    "led",
    dict(w=two(5.2), d=two(1.9), h=est(0.2, "level with the strip", 0.1)),
    profile=sol([dict(box=[5.2, 1.9, 0.2], r=0.4, colour="#3bd46a", glow=1.0)], "photo", "D+SHELLP", 0.3),
    look=dict(type="led"),
    light=dict(colour="#3bd46a", where="lit when the slider stands at 0 or after reset"),
    material="clear green window",
    colour="#3bd46a",
    finish="gloss; dark green when off",
    refs=[("SHELLP", "off, dark green"), ("D", "at the 0 of the scale"), ("US9", "what it shows")],
    build=["Bar at the 0 of the scale."],
)
P.part(
    "reset_ring",
    "Ring of the reset key",
    "ring",
    dict(dia=two(15.9, tol=0.4), h=est(3.0, "let into the plate", 1.2)),
    profile=dict(
        kind="revolve",
        base="2.6 below the top face",
        rz=[[7.1, 0], [7.95, 0], [7.95, 3.0], [7.5, 3.0], [7.1, 2.0], [7.1, 0]],
        c="photo",
        src="D+SHELLP",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0d0d0e",
    finish="gloss black",
    refs=[("SHELLP", "black ring round the key"), ("E", "hole of 16")],
    build=["Thin ring in the hole."],
    unknown=["depth"],
)
P.part(
    "reset_key",
    "Reset key",
    "button",
    dict(dia=two(13.9, "13.3 to 14.5", 0.6), h=two(2.8, "top above the top face", 0.5)),
    profile=dict(
        kind="revolve",
        base="top face; its side goes on 2 below it",
        rz=[[0, -2.0], [6.95, -2.0], [6.95, 2.2], [6.4, 2.8], [0, 2.8]],
        c="photo",
        src="D+SHELLP",
        tol=0.4,
    ),
    look=dict(type="button", style="metal_top round"),
    material="metal cap",
    colour="#bab9b5",
    finish="satin turned silver",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual key", 0.5)),
    detail=["Sets the speed back to 33 1/3 or 45 wherever the slider stands."],
    refs=[("SHELLP", "close up"), ("COR", "from the front"), ("D", "place, camera solved"), ("US9", "what it does")],
    build=["Revolve the profile."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
ta = lambda v, how="tonearm of this family close up, scaled on the base disc of 72", tol=1.2: photo(v, "TA+D", how, tol)
OFF = [
    [-34, 64],
    [-36.0, 53],
    [-46, 28],
    [-56, 4],
    [-61.0, -9],
    [-60, -40],
    [-46, -64],
    [-80, -64],
    [-80, 64],
]  # beyond the edge along the platter
P.part(
    "arm_well",
    "Black dish of the tonearm",
    "other",
    dict(dia=two(122.4, "outer edge", 0.8), h=est(12.0, "rim 2.5 above the top face, floor in the shade", 3)),
    dims=dict(
        rim_above_face=two(2.5, "front rim", 0.8),
        ledge_from_deg=photo(238, "C", "clockwise from the rear edge", 6),
        ledge_to_deg=photo(298, "C", tol=6),
        drum_dia=ta(96.0, "drum below the dish", 3),
        floor_inner_dia=est(60.0, "its floor runs under the height ring", 20),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [30.0, 0],
                    [30.0, -2.0],
                    [46.0, -2.0],
                    [46.0, -14.0],
                    [48.0, -14.0],
                    [48.6, -2.0],
                    [58.0, 6.0],
                    [61.2, 7.8],
                    [61.2, 11.0],
                    [60.4, 12.0],
                    [59.4, 11.6],
                    [58.6, 9.0],
                    [57.0, 4.0],
                    [48.0, 0],
                    [30.0, 0],
                ]
            ),
            dict(xy=disc(0, 0, 60.6, 14, 238, 298) + disc(0, 0, 42.2, 14, 238, 298)[::-1], h=10.6, round=0.6),
            cut(xy=OFF, h=60, at=[0, 0, -30]),
        ],
        "photo",
        "D+TC+TB",
        1.5,
        base="9.5 below the top face",
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour="#101113",
    finish="satin black, bright line on its rounded rim",
    detail=[
        "A round dish with a raised rounded rim; toward the platter it is cut off along the curve of the platter.",
        "Beside the platter, between the height ring and the cut edge, the dish is filled up to a flat ledge almost level with its rim; in front of it and behind it a deep bay makes room for the fingers.",
        "A drum hangs below it in the cabinet.",
    ],
    refs=[
        ("ARM", "dish from above"),
        ("TC", "cut edge and both bays"),
        ("TB", "rim and drum"),
        ("D", "outline, camera solved"),
        ("EX3", "exploded view no. 88"),
    ],
    build=["Revolve the profile and cut it along the platter.", "Sink the two bays."],
    unknown=["depth of the dish floor"],
)
KR = [
    [
        f3((40.7 if i % 2 else 40.0) * math.sin(math.radians(2 * i))),
        f3(-(40.7 if i % 2 else 40.0) * math.cos(math.radians(2 * i))),
    ]
    for i in range(180)
]
P.part(
    "height_ring",
    "Arm height ring",
    "ring",
    dict(dia=tri(81.4, "edge in three solved pictures", 0.8), h=est(13.0, "from the dish up to 6.7 above the top face", 3)),
    dims=dict(top_above_face=tri(6.7, tol=0.8), knurl_rows=ta(4, tol=1), knurl_teeth=ta(90, tol=12)),
    profile=sol(
        [dict(xy=KR, h=2.3, at=[0, 0, f3(1.6 + 2.6 * k)]) for k in range(4)]
        + [dict(rz=[[0, 0], [39.9, 0], [39.9, 12.4], [39.3, 13.0], [0, 13.0]])],
        "photo",
        "D+TE",
        1,
    ),
    look=dict(type="arm_height_ring"),
    material="metal",
    colour="#121213",
    finish="black, square knurl round the side, white scale on its flat top",
    printed=["0 1 2 3 4 5 6mm", "height adj.", "a line at every full millimetre, a short one half way"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(290, "TA+ARM", "figures 0 to 6 read round the ring, about 48 degrees apart", 20),
        lifts_mm=pub(6, "US11"),
    ),
    refs=[
        ("TA", "scale from above"),
        ("TE", "knurl and the words height adj."),
        ("ARM", "scale on the MK5"),
        ("D", "diameter"),
        ("US7", "how it is set"),
        ("EX3", "exploded view no. 90"),
    ],
    build=["Ring with a square knurl.", "Scale lies on it: prints with level 6.7."],
    unknown=["how deep it goes"],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=tri(72.0, "edge in three solved pictures", 0.8), h=tri(2.8, "from 6.7 to 9.5 above the top face", 0.8)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [35.7, 0], [36.0, 0.3], [36.0, 2.3], [35.5, 2.8], [0, 2.8]], c="photo", src="D+TA", tol=0.6
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver; black on the SL-1210MK5",
    refs=[("TA", "disc from above"), ("D", "size, camera solved"), ("ARM", "on the MK5"), ("EX3", "exploded view no. 90")],
    build=["Flat disc with a small bevel."],
)
KID = [
    [-35.0, 4.0],
    [-33.6, 11.5],
    [-29.5, 19.0],
    [-23.0, 26.3],
    [-14.0, 31.6],
    [-3.4, 33.0],
    [-4.4, 51.0],
    [0.4, 51.4],
    [1.6, 30.5],
    [17.8, 27.4],
    [18.4, 17.4],
    [30.0, 17.0],
    [30.0, 3.6],
    [18.0, 3.6],
    [12.0, 9.0],
    [0, 14.0],
    [-10.0, 12.0],
    [-15.0, 4.0],
]
P.part(
    "arm_block",
    "Raised land of the arm base",
    "other",
    dict(w=ta(65.0, tol=2), d=ta(47.8, tol=2), h=en(9.0, "from 9.5 to 18.5 above the top face: 17.8 to 19.0 read")),
    dims=dict(
        rest_arm_w=ta(5.0),
        collar_dia=ta(29.0, "round cup the gimbal turns in", 2),
        arm_under=en(12.2, "underside of the narrow arm above the top face"),
    ),
    profile=sol(
        [
            dict(xy=KID, h=9.0, round=0.6),
            cut(box=[16.0, 24.0, 2.8], at=[-2.0, 48.5, -0.01]),
            dict(rz=[[13.2, 0], [14.6, 0], [14.6, 9.6], [14.2, 10.0], [13.6, 10.0], [13.2, 9.6], [13.2, 0]]),
        ],
        "photo",
        "TA+TC+END_L",
        1.3,
        base="top of the base disc; the point is the pivot",
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver",
    detail=[
        "A raised land in front of the pivot carries the lift at the left, the cue lever at the right and a narrow arm toward the player for the arm rest.",
        "A round thin-walled cup stands under the gimbal; the cone of the gimbal turns in it.",
        "The narrow arm for the rest hangs free over the height ring.",
        "Pieces placed from the pivot agree within 2 mm with the MK5 and M5G pictures.",
    ],
    refs=[("TA", "land, arm and collar from above"), ("TC", "collar and lift side"), ("TB", "front"), ("ARM", "on the MK5")],
    build=["Pull the outline up, round its edges.", "Collar from the lathe profile."],
    unknown=["the part hidden below gimbal and weight"],
)
P.part(
    "rest_boss",
    "Boss of the arm rest",
    "other",
    dict(dia=ta(9.2, tol=0.8), h=en(6.5, "from 12.2 to 18.7 above the top face; it ends free below")),
    profile=sol([dict(cyl=[9.2, 6.5], bevel=0.4), cut(cyl=[6.7, 6.0], at=[0, 0, 1.2])], "photo", "TB+D+END_L", 0.8),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver",
    refs=[("TB", "round end with the post of the clip in it"), ("D", "place, camera solved"), ("ARM", "round end on the MK5")],
    build=["Short post at the end of the narrow arm."],
)
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=ta(9.6), h=ta(3.4, "from 9.5 to about 13 above the top face", 1)),
    dims=dict(lever_len=ta(13.0), lever_w=ta(5.0)),
    profile=sol(
        [dict(cyl=[9.6, 3.4], bevel=0.3), dict(pts=[[0, 0.4], [13.0, 0.4], [13.0, 1.4], [10.6, 2.8], [0, 2.8]], d=4.8, turn=-58)],
        "photo",
        "TA+ARM",
        0.8,
    ),
    look=dict(type="tonearm_lock"),
    material="metal",
    colour="#bdbcb6",
    finish="turned bright top with an arrow and the word LOCK",
    printed=["LOCK", "curved arrow"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "locked and open", 30), positions=["LOCK", "open"]),
    refs=[("ARM", "round top with its lever"), ("TA", "the same close up"), ("US7", "arm lock knob")],
    build=["Round knob, flat lever to the rear right."],
)
P.part(
    "antiskate_pod",
    "Pod of the anti-skating dial",
    "other",
    dict(dia=ta(22.8), h=ta(6.0, "from 6.7 to 12.7 above the top face", 1.2)),
    dims=dict(neck_w=ta(18.0, "arm to the base disc", 2)),
    profile=sol(
        [
            dict(cyl=[22.8, 6.0], bevel=0.5),
            dict(xy=[[-22, -9.2], [0, -10.6], [0, 10.6], [-22, 9.2]], h=6.0),
            dict(xy=[[-15.6, -1.8], [-12.4, 0], [-15.6, 1.8]], h=0.35, at=[0, 0, 5.95], colour="#4a4a46"),
        ],
        "photo",
        "TA+TB",
        0.9,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver",
    detail=["A small triangle points at the dial from the left."],
    refs=[("TA", "pod and triangle"), ("TB", "height below the dial"), ("ARM", "on the MK5")],
    build=["Short cylinder with a neck to the base disc."],
)
DK = [
    [
        f3((11.25 if i % 2 else 10.8) * math.sin(math.radians(3 * i))),
        f3(-(11.25 if i % 2 else 10.8) * math.cos(math.radians(3 * i))),
    ]
    for i in range(120)
]
P.part(
    "antiskate_dial",
    "Anti-skating dial",
    "dial",
    dict(dia=tri(22.5, tol=0.8), h=tri(7.3, "from 12.7 to 20.0 above the top face", 1.2)),
    dims=dict(face_dia=ta(20.4)),
    profile=sol(
        [
            dict(xy=DK, h=2.6, at=[0, 0, 0.3]),
            dict(xy=DK, h=2.6, at=[0, 0, 3.3]),
            dict(rz=[[0, 0], [10.7, 0], [10.7, 6.2], [10.0, 7.3], [0, 7.3]]),
        ],
        "photo",
        "ARM+TB",
        0.6,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#131314",
    finish="turned black top, square knurl round the side, white printing",
    printed=["anti-skating", "0 with a dot", "2 4 6", "long mark at every 1, short marks between"],
    motion=dict(kind="rotate", axis="z", range_deg=photo(250, "ARM", "from the dot at 0 to 6 on its scale", 20)),
    detail=["The scale goes to 6 on MK5 and M5G; older units end at 3."],
    refs=[
        ("ARM", "scale 0 to 6 on the MK5"),
        ("A", "the same on the M5G"),
        ("TB", "height and knurl"),
        ("US7", "anti-skating control"),
        ("EX3", "exploded view no. 89"),
    ],
    build=["Disc with a knurled side and a small bevel.", "Printing lies on it: prints with level 20.0."],
)
P.part(
    "lift_rail",
    "Arm lift",
    "other",
    dict(w=ta(13.0, tol=2), d=ta(34.0, tol=2), h=en(5.6, "from 19.5 to 25.1 above the top face with the arm down")),
    dims=dict(radius=ta(32.0, "round the pivot", 1.5), band_w=ta(4.6), foot_dia=ta(9.5, "round foot with the screw")),
    profile=sol(
        [
            dict(
                xy=[
                    [f3(r * math.sin(math.radians(a))), f3(-r * math.cos(math.radians(a)))]
                    for r, seq in ((34.3, range(222, 287, 5)), (29.7, range(282, 221, -5)))
                    for a in seq
                ],
                h=5.6,
                round=1.2,
            ),
            dict(cyl=[9.5, 4.0], at=[-20.2, 26.6, -1.0], bevel=0.4),
            dict(cyl=[2.4, 2.0], at=[-28.4, -6.0, -1.2], colour="#c9c9c9", metal=True),
        ],
        "photo",
        "TC+ARM+END_L",
        1.2,
        base="lower side of the rail, 19.5 above the top face; the point is the pivot",
    ),
    look=dict(type="arm_lift"),
    material="plastic with a soft top",
    colour="#141416",
    finish="satin black",
    detail=[
        "A curved rail round the pivot; the bright pin beside the arm lies on it when the arm is lifted.",
        "A round foot with a cross-head screw stands at its front end.",
    ],
    motion=dict(
        kind="lift",
        axis="z",
        travel_mm=photo(4.6, "END_L+D", "top of the rail 25.1 with the lever down, 29.7 with the lever up", 2),
    ),
    refs=[
        ("TC", "rail and screw close up"),
        ("END_L", "height of the rail from the side"),
        ("ARM", "rail on the MK5"),
        ("US7", "arm lift height"),
        ("EX3", "exploded view no. 93"),
    ],
    build=["Curved band with a round foot."],
)
P.part(
    "lift_screw",
    "Screw of the arm lift",
    "screw",
    dict(dia=ta(6.0, tol=0.8), h=est(1.4, "sunk head", 0.5)),
    profile=sol(
        [dict(cyl=[6.0, 1.4], bevel=0.4), cut(box=[4.2, 0.9, 1.2], at=[0, 0, 0.7]), cut(box=[0.9, 4.2, 1.2], at=[0, 0, 0.7])],
        "photo",
        "TC",
        0.6,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#18181a",
    finish="black, cross recess",
    refs=[("TC", "cross recess in the round foot"), ("US7", "it sets the height of the lift"), ("EX3", "exploded view no. 97")],
    build=["Round head with a cross recess."],
)
P.part(
    "lift_pin",
    "Pin beside the arm",
    "other",
    dict(dia=ta(4.6), h=ta(9.0, tol=1.5)),
    dims=dict(arm_w=ta(4.2), arm_len=ta(13.0)),
    profile=sol(
        [dict(cyl=[4.6, 9.0], bevel=0.4), dict(box=[13.0, 4.2, 3.4], at=[7.4, 1.0, 1.2], turn=8, round=0.5)], "photo", "TC+ARM", 1
    ),
    look=dict(type="other"),
    material="metal",
    colour="#c3c2bd",
    finish="satin silver",
    refs=[("TC", "upright pin on its arm"), ("ARM", "from above"), ("TA", "from above")],
    build=["Pin with a flat arm that goes under the tonearm."],
)
P.part(
    "cue_lever",
    "Cue lever",
    "switch",
    dict(w=ta(7.4, "widest part of the handle"), h=tri(16.0, "from its slot to the handle with the arm down", 3)),
    dims=dict(rod_dia=ta(2.6), rod_len=ta(22.0, tol=2), handle_len=ta(27.0, tol=2)),
    profile=sol(
        [
            dict(path=[[0, 0, -3], [0, 1.0, 1.0], [3.0, 8.0, 3.6], [9.0, 18.0, 6.0]], dia=2.6, colour="#b7b19f", metal=True),
            dict(path=[[8.4, 17.0, 5.8], [10.4, 21.0, 6.6]], dia=5.0),
            dict(
                pts=[[0, 0], [2.0, 4.0], [10.0, 4.6], [27.0, 1.8], [27.0, 0.4], [10.0, 0]],
                d=6.4,
                turn=65,
                at=[9.4, 19.4, 4.0],
                round=0.9,
            ),
        ],
        "photo",
        "TB+A",
        1.8,
        base="top of the land; the point is where the rod leaves its slot",
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a steel rod",
    colour="#121213",
    finish="satin black",
    detail=["The handle is a flat spoon, thick at the rod and thin at its round end."],
    motion=dict(
        kind="swing",
        axis="across the slot",
        range_deg=photo(60, "A+D", "down in one picture, up in the other", 20),
        positions=["up", "down"],
    ),
    refs=[
        ("TB", "close up, arm down"),
        ("A", "down, camera solved"),
        ("D", "up"),
        ("ARM", "rod in its slot"),
        ("EX3", "exploded view no. 95"),
    ],
    build=["Bent rod out of the slot, spoon-shaped handle."],
)
P.part(
    "lever_slot",
    "Slot of the cue lever",
    "bezel",
    dict(w=ta(5.0), d=ta(11.0), h=est(0.2, "dark slot in the land", 0.1)),
    look=dict(type="bezel"),
    profile=sol([dict(box=[5.0, 11.0, 0.2], r=2.4)], "photo", "TA", 1),
    material="opening",
    colour="#0a0a0a",
    finish="dark",
    refs=[("TA", "dark slot with the rod in it"), ("A", "the same on the M5G")],
    build=["Dark slot; cut it if the inside is built."],
)

# ---- bracket and gimbal --------------------------------------------------------------------------------------------------
YAW, GYAW = 33.0, 33.0
UU = lambda y: (math.cos(math.radians(y)), math.sin(math.radians(y)))
BR = [
    [-34.8, 0],
    [-33.6, 35.0],
    [-33.0, 40.0],
    [-31.4, 42.6],
    [-28.6, 43.3],
    [0, 43.3],
    [0, 37.0],
    [-19.5, 36.8],
    [-22.0, 35.2],
    [-23.0, 32.0],
    [-24.4, 5.0],
    [-21.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=tri(40.4, "from the foot to the end over the pivot", 1.2),
        d=ta(10.6, tol=1.0),
        h=photo(
            43.3,
            "D+C+A+END_L+END_R",
            "from 9.5 to 52.8 above the top face: 52.2 in three pictures from above, 53.5 in both end views",
            1.0,
        ),
    ),
    dims=dict(yaw_deg=tri(33.0, "arch in three pictures", 2), top_bar_h=ta(6.3), end_dia=ta(11.4), lean_of_leg=ta(3.0)),
    profile=sol(
        [
            dict(pts=BR, d=10.6, round=0.9),
            dict(cyl=[11.4, 6.3], at=[0, 0, 37.0], bevel=0.5),
            dict(box=[13.0, 13.0, 4.0], at=[-28.0, 0, 0], round=0.6),
        ],
        "photo",
        "D+TC+TE",
        1,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver; champagne grey on the M5G",
    detail=[
        "An arch open at the right: a broad leg that leans in, a flat bar over the top and a round end over the pivot.",
        "The window under the bar has soft round corners.",
        "M5G: a knurled knob for the side weight goes through the leg.",
    ],
    refs=[
        ("TC", "arch from the left"),
        ("TE", "arch from behind"),
        ("D", "place, camera solved"),
        ("ARM", "from above"),
        ("A", "on the M5G with the knob"),
    ],
    build=["Pull the outline 10.6 deep and round its edges.", "Round end over the pivot."],
)


def frame(x0, z0, x1, z1, r, n=5):
    return [
        [f3(x + r * math.cos(math.radians(a + 90 * k / n))), f3(y + r * math.sin(math.radians(a + 90 * k / n)))]
        for x, y, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
        for k in range(n + 1)
    ]


P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=tri(46.0, "from the pivot 24 to the side screw", 2.0),
        d=ta(8.4),
        h=en(27.4, "from 18.3 to 45.7 above the top face", 1.2),
    ),
    dims=dict(
        window_bottom=en(27.7, "above the top face"),
        window_top=en(41.3, "above the top face"),
        cone_dia=en(25.0, "lower edge, partly hidden", 2),
        yaw_deg_at_rest=tri(33.0, "the frame turns with the arm", 5),
        side_bar=ta(5.2),
        top_bar=ta(4.4),
        cross_tube_dia=photo(12.4, "TC", "against the arm body of 14.6", 1.0),
    ),
    profile=sol(
        [
            dict(
                pts=[
                    [-22.6, 4.0],
                    [-22.6, 22.5],
                    [-19.6, 25.6],
                    [-6, 27.4],
                    [6, 27.4],
                    [22.0, 26.6],
                    [24.6, 24.0],
                    [24.6, 4.0],
                    [21.6, 0],
                    [-19.0, 0],
                ],
                d=8.4,
                round=0.8,
            ),
            cut(pts=frame(-16.6, 9.4, 19.0, 23.0, 3.0), d=30),
            dict(rz=[[0, -1.2], [12.5, -1.2], [12.5, 0], [10.7, 1.4], [4.6, 6.4], [0, 6.4]]),
            dict(cyl=[12.4, 28.0], at=[-13.4, 0, 14.7], axis=[1, 0, 0], colour="#b1b1ae", metal=True),
            dict(cyl=[7.6, 35.4], at=[-16.6, 0, 14.7], axis=[1, 0, 0], colour="#8f8f8c", metal=True),
            dict(cyl=[9.0, 2.0], at=[-16.4, 0, 14.7], axis=[1, 0, 0], colour="#d3d3d0", metal=True),
            dict(cyl=[9.0, 2.0], at=[16.6, 0, 14.7], axis=[1, 0, 0], colour="#d3d3d0", metal=True),
        ],
        "photo",
        "TC+TE+END_L",
        1.0,
        base="18.3 above the top face",
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#cbc8ba",
    finish="fine blasted champagne silver",
    detail=[
        "A frame that hangs under the bracket and turns with the arm; its top is slightly roofed.",
        "A thick tube runs across and makes a cross with the arm body; it tilts between two point bearings, each set by a slotted screw in the side of the frame.",
        "Below, the frame widens into a cone that turns in the cup of the base.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[("TC", "window with the cross tube"), ("TE", "from behind"), ("TB", "right side with its screw"), ("D", "on the MK5")],
    build=["Frame outline with its window, round edges.", "Tube across the window."],
)
P.part(
    "pivot_screw",
    "Pivot screw with ring nut",
    "screw",
    dict(dia=ta(8.0), h=tri(1.2, "stands a little out of the bracket", 0.8)),
    dims=dict(inner_dia=ta(4.0, tol=0.5), slot_w=ta(0.8, tol=0.3)),
    profile=sol(
        [
            dict(rz=[[2.1, 0], [4.0, 0], [4.0, 0.9], [3.7, 1.2], [2.1, 1.2], [2.1, 0]]),
            dict(cyl=[4.0, 1.2]),
            cut(box=[4.0, 0.8, 1], at=[0, 0, 0.8]),
            cut(box=[9.4, 0.8, 1], at=[0, 0, 0.9], turn=90),
        ],
        "photo",
        "TA+ARM",
        0.5,
    ),
    look=dict(type="screw"),
    material="brass or steel",
    colour="#c2ba9c",
    finish="bright, warm tone",
    refs=[("TA", "slotted screw in a ring nut"), ("ARM", "on the MK5"), ("TB", "the same screw in the side of the gimbal")],
    build=["Ring nut with two notches round a slotted screw."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
AX = -5.2  # degrees: the arm at rest points a little to the left of straight toward the player
V = (math.sin(math.radians(AX)), math.cos(math.radians(AX)))
arm = lambda t, u=0: (float(PX) + V[0] * t + V[1] * u, float(PY) + V[1] * t - V[0] * u)
AZ = 33.0
AZF = 32.0  # height of the tube axis above the top face at the pivot and at the lock nut
rd = lambda v, how="rectified at the height of the arm axis", tol=1.0: photo(v, "D+A", how, tol)
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=rd(14.6, "14 to 15.5", 1), h=rd(49.5, "from 20 behind to 29.5 before the pivot", 1.5)),
    dims=dict(front_dia=rd(11.4), rear_dia=ta(12.6), line_from_front=ta(11.0, "fine line round it")),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[
            [0, 0],
            [5.9, 0],
            [6.3, 0.4],
            [6.3, 16.0],
            [7.0, 24.0],
            [7.3, 32.0],
            [7.2, 38.2],
            [7.0, 38.3],
            [7.0, 38.6],
            [7.15, 38.7],
            [5.9, 49.0],
            [5.6, 49.5],
            [0, 49.5],
        ],
        c="photo",
        src="D+TA",
        tol=0.7,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#8e8a83",
    finish="satin, warm grey, very fine turned lines",
    refs=[("ARM", "warm grey body from above"), ("TA", "outline"), ("D", "size, camera solved")],
    build=["Revolve the profile and lay it along the arm."],
)
TP = [
    (374.9, 115.0),
    (374.95, 122.5),
    (375.3, 130.0),
    (376.4, 138.5),
    (377.9, 147.0),
    (379.9, 160.0),
    (383.2, 180.0),
    (386.0, 198.0),
    (386.85, 206.0),
    (387.0, 213.0),
    (386.5, 221.0),
    (384.9, 230.0),
    (382.3, 237.5),
    (379.0, 244.2),
    (374.8, 251.0),
    (369.2, 259.0),
]
tz = lambda y: (AZF - AZ) * (y - 87.0) / 172.0
TUBE = [[f3(a - 377.3), f3(b - 87.0), f3(tz(b))] for a, b in TP]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=rd(9.2, "both edges in two solved pictures: 9.0 to 9.5", 0.4), h=rd(9.2, tol=0.4)),
    dims=dict(
        bend_1_deg=rd(14.0, "right behind the rest", 2),
        bend_2_deg=rd(43.0, tol=2),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.2, path=TUBE, base="the pivot at the height of the arm axis", c="photo", src="D+A", tol=1.0),
    look=dict(type="tonearm"),
    material="aluminium tube",
    colour="#d6d5d2",
    finish="polished chrome; champagne grey on the M5G, satin silver on the MK6",
    detail=[
        "S shape: a soft bend to the right at the rest, a long straight run, a wide bend to the left and a short straight end."
    ],
    refs=[
        ("D", "whole tube, camera solved"),
        ("A", "whole tube of the M5G"),
        ("TB", "reflections"),
        ("TC", "rear half"),
        ("US4", "true-to-scale top view"),
    ],
    build=["Sweep a circle of 9.2 along the path."],
)
sp = lambda v, how="scale: half inch between the two slots", tol=0.6: photo(v, "SHELL", how, tol)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=rd(13.4, tol=0.8), h=rd(15.5, "length along the arm: 14 to 17", 1.2)),
    dims=dict(knurl_len=photo(5.5, "SHELLP", "against its diameter", 1), body_dia=photo(12.4, "SHELLP", tol=0.8)),
    profile=dict(
        kind="revolve",
        base="end of the tube; runs toward the shell",
        rz=[
            [0, 0],
            [5.9, 0],
            [6.1, 0.5],
            [6.1, 1.6],
            [6.7, 1.9],
            [6.7, 7.2],
            [6.2, 7.5],
            [6.2, 14.6],
            [5.6, 15.1],
            [5.0, 15.5],
            [0, 15.5],
        ],
        c="photo",
        src="SHELLP+D",
        tol=0.6,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#cfcdc8",
    finish="polished, one band of pointed diamond knurl",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("SHELLP", "knurl and polished part"), ("TB", "arm without a shell"), ("D", "place, camera solved")],
    build=["Revolve the profile, diamond knurl on the band."],
)
PLAN = [
    [-7.45, 0],
    [7.45, 0],
    [7.45, 30.4],
    [8.2, 31.6],
    [9.5, 32.0],
    [10.1, 33.0],
    [10.1, 50.6],
    [9.4, 51.5],
    [-9.4, 51.5],
    [-10.1, 50.6],
    [-10.1, 33.0],
    [-9.5, 32.0],
    [-8.2, 31.6],
    [-7.45, 30.4],
]
SIDE = [
    [0, 0.2],
    [0.8, 0],
    [6.0, 0.3],
    [9.0, 2.0],
    [13.0, 5.0],
    [18.0, 7.6],
    [24.0, 9.0],
    [31.0, 9.4],
    [51.5, 9.4],
    [51.5, 13.2],
    [1.0, 13.2],
    [0, 12.8],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=sp(20.2),
        d=sp(51.5, "mounting end to front edge", 1.0),
        h=photo(13.2, "DOTS", "against its length, no straight side view", 2),
    ),
    dims=dict(
        rear_w=sp(14.9),
        hole_1_dia=sp(7.9, "near the nut"),
        hole_2_dia=sp(7.4),
        hole_3_dia=sp(7.6),
        hole_v1=sp(7.8),
        hole_v2=sp(17.8),
        hole_v3=sp(27.2),
        slot_pitch=est(12.7, "half inch standard", 0.1),
        slot_w=sp(5.2, "sunk rim"),
        slot_len=sp(12.5),
        lift_reach=sp(27.0, "from the middle line; the blade stands higher", 2),
        plate_thick=photo(3.8, "DOTS", tol=0.8),
        weight_g=pub(7.5, "US11"),
    ),
    profile=sol(
        [
            dict(pts=SIDE, d=20.2, turn=90, within=dict(xy=PLAN, h=40, at=[0, 0, -5])),
            cut(pts=[[2.0, -2], [26.0, -2], [28.0, 8.6], [12.0, 10.8], [2.0, 11.0]], d=11.6, turn=90),
        ]
        + [cut(cyl=[d, 20], at=[0, v, 4]) for v, d in ((7.8, 7.9), (17.8, 7.4), (27.2, 7.6))]
        + [cut(xy=[[f3(s * 6.35 + b), f3(41.4 + a)] for a, b in slot(10.2, 2.7)], h=30, at=[0, 0, 0]) for s in (-1, 1)]
        + [cut(xy=[[f3(s * 6.35 + b), f3(41.4 + a)] for a, b in slot(12.5, 5.2)], h=5, at=[0, 0, 11.6]) for s in (-1, 1)]
        + [
            dict(
                path=[
                    [6.8, 27.4, 11.4],
                    [11.0, 27.2, 12.8],
                    [16.0, 26.8, 14.0],
                    [22.0, 26.4, 14.4],
                    [26.0, 26.2, 13.4],
                    [27.0, 26.2, 11.6],
                ],
                dia=2.3,
            )
        ],
        "photo",
        "SHELL+SHELLP+DOTS",
        0.8,
        base="its lowest edge; the point is the middle of the mounting end",
    ),
    look=dict(type="headshell"),
    material="die-cast aluminium",
    colour="#141416",
    finish="satin black, maker name on the front edge: leave it blank",
    detail=[
        "A narrow rear part with three round holes, a wider front with two sunk slots for the cartridge screws.",
        "Below the rear part two side walls slope down to the nut like a hood.",
        "The finger lift is a slim arched blade at the right with a short hook down at its end.",
        "The M5G picture shows another shell of the owner.",
    ],
    refs=[
        ("SHELL", "straight from above"),
        ("SHELLP", "on the MK5"),
        ("DOTS", "from the side with a cartridge"),
        ("US2", "accessory SFPCC31001K"),
        ("EX3", "exploded view no. 119"),
    ],
    build=[
        "Side outline pulled wide and cut by the plan outline.",
        "Hollow it from below, cut holes and slots.",
        "Arched blade for the finger lift.",
    ],
    unknown=["inside of the hood", "exact side outline"],
)
P.part(
    "lead_wires",
    "Four lead wires",
    "cable",
    dict(dia=photo(1.4, "DOTS", "against the shell", 0.4), h=photo(6.0, "DOTS", tol=2)),
    profile=sol(
        [
            q
            for x, zz, c in ((-3.0, 8.0, "#e8e8e8"), (3.0, 8.0, "#c0252b"), (-3.0, 4.6, "#2356a8"), (3.0, 4.6, "#2b8a3e"))
            for q in (
                dict(cyl=[2.0, 6.0], at=[x, 2.4, zz], axis=[0, 1, 0], colour="#c9a24a", metal=True),
                dict(path=[[x, 8.0, zz], [f3(x * 1.1), 14.0, zz - 1.0], [f3(x * 1.2), 21.0, 3.6]], dia=1.4, colour=c),
                dict(path=[[f3(x * 1.2), 21.0, 3.6], [f3(x * 1.2), 27.0, 3.2]], dia=2.0, colour="#c9a24a", metal=True),
            )
        ],
        "photo",
        "DOTS+SHELL",
        2,
        base="as the headshell",
    ),
    look=dict(type="cable"),
    material="wire with gilt clips",
    colour="#c0252b",
    finish="white, red, green and blue",
    refs=[
        ("DOTS", "four wires to the cartridge"),
        ("SHELL", "gilt clips through the holes"),
        ("US4", "preparation of the cartridge"),
    ],
    build=["Four short wires from the pins of the shell to the cartridge."],
    unknown=["the unit is sold without a cartridge"],
)
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=ta(13.0, "against the arm body", 0.8), h=ta(48.0, "length behind the arm body", 3)),
    dims=dict(line_w=ta(0.8, "black line along its top", 0.3), neck_w=ta(1.4, "dark groove at the arm body", 0.5)),
    profile=sol(
        [
            dict(rz=[[0, 0], [5.8, 0], [5.8, 1.4], [0, 1.4]], colour="#1a1a1b"),
            dict(rz=[[0, 1.4], [6.5, 1.4], [6.5, 47.4], [6.0, 48.0], [0, 48.0]]),
            dict(cyl=[10.4, 0.5], at=[0, 0, 47.7], colour="#b79f58", metal=True),
            dict(cyl=[4.4, 0.3], at=[0, 0, 48.05], colour="#1a1a1b"),
        ],
        "photo",
        "TA+TE",
        1,
        base="rear end of the arm body; runs to the rear",
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#bcbbb7",
    finish="satin silver, black line along the top; brass insert at the end",
    refs=[("TA", "shaft with its line"), ("TE", "brass end"), ("ARM", "part in front of the weight")],
    build=["Revolve the profile and lay it along the arm to the rear."],
)
wt = lambda v, how="heights along its axis against its diameter; two solved pictures of the unit agree", tol=1.0: photo(
    v, "WEIGHT+D+C", how, tol
)
KW = [
    [f3((15.75 if i % 2 else 15.3) * math.cos(math.pi * i / 72)), f3((15.75 if i % 2 else 15.3) * math.sin(math.pi * i / 72))]
    for i in range(144)
]
TICKS = [
    dict(
        path=[
            [f3(r * math.cos(a)), f3(r * math.sin(a)), f3((r - 8.0) * 4.4 / 7.4 - 0.02)]
            for r in ((9.4 if k % 5 == 0 else 11.4), 14.9)
        ],
        dia=0.3,
        colour="#e6e6e6",
    )
    for k in range(40)
    for a in [math.radians(9.0 * k + 90)]
]  # white marks on the cone, one for each 0.1 g
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=rd(31.5, tol=1.0), h=wt(9.8, "cone 4.4 and knurl 5.4")),
    dims=dict(cone_front_dia=wt(16.0), knurl_rows=wt(4, tol=1)),
    profile=sol(
        [
            dict(rz=[[6.6, 0], [8.0, 0], [15.4, 4.4], [15.4, 9.8], [6.6, 9.8], [6.6, 0]]),
            dict(xy=KW, h=5.0, at=[0, 0, 4.6], holes=[circle(7.0, 32)]),
        ]
        + TICKS,
        "photo",
        "WEIGHT",
        0.8,
        base="front end; runs to the rear",
    ),
    look=dict(type="stylus_pressure_ring"),
    material="metal",
    colour="#131314",
    finish="satin black cone with white scale, square knurl",
    printed=["0 0.5 1 1.5 2 2.5 3 3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("WEIGHT", "cone, scale and knurl"), ("ARM", "on the MK5"), ("D", "place"), ("US6", "how it is set")],
    build=["Revolve the profile, square knurl on the rear band.", "Print the scale on the cone: 0.5 every 45 degrees."],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=rd(31.5, tol=1.0), h=wt(17.4, "silver band 11.0 and rear knurl 6.4")),
    dims=dict(silver_len=wt(11.0), knurl_len=wt(6.4)),
    profile=sol(
        [
            dict(rz=[[6.6, 0], [15.5, 0], [15.5, 11.0], [6.6, 11.0], [6.6, 0]]),
            dict(xy=KW, h=5.6, at=[0, 0, 11.0], holes=[circle(7.0, 32)], colour="#131314"),
            dict(rz=[[6.6, 16.4], [15.2, 16.4], [14.6, 17.4], [6.6, 17.4], [6.6, 16.4]], colour="#131314"),
        ],
        "photo",
        "WEIGHT+D",
        0.8,
        base="front end; runs to the rear",
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#bdbcb8",
    finish="satin silver band, black knurled rear band",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(12, "moves on its thread", 5)),
    refs=[
        ("WEIGHT", "two weights from above"),
        ("D", "on the arm, camera solved"),
        ("C", "the same"),
        ("US2", "SFPWG17201K"),
        ("EX3", "exploded view no. 104"),
    ],
    build=["Turned ring on the arm shaft, black knurled band at its rear."],
)

# ---- arm rest ------------------------------------------------------------------------------------------------------------
rs = lambda v, how="scale: its post of 6.6 fits the seat", tol=1.0: photo(v, "REST", how, tol)
RP_ = [
    (340, 850),
    (310, 835),
    (205, 750),
    (300, 708),
    (330, 722),
    (380, 712),
    (420, 690),
    (447, 650),
    (460, 600),
    (462, 530),
    (460, 486),
    (425, 495),
    (380, 530),
    (352, 590),
    (335, 625),
    (320, 637),
    (245, 600),
    (202, 578),
    (202, 552),
    (225, 545),
    (262, 548),
    (300, 480),
    (350, 425),
    (400, 396),
    (466, 385),
    (466, 185),
    (490, 174),
    (605, 200),
    (613, 215),
    (655, 640),
    (640, 720),
    (600, 790),
    (550, 845),
    (510, 880),
    (508, 850),
]
P.part(
    "arm_rest",
    "Arm rest with clamp",
    "other",
    dict(w=rs(17.7), d=est(5.6, "its depth is seen at an angle only", 1.5), h=rs(34.0, "with the post")),
    dims=dict(post_dia=rs(6.6, tol=0.5), post_len=rs(7.8), gap_for_tube=rs(9.2, "inner round", 0.6)),
    profile=sol(
        [
            dict(cyl=[6.6, 7.9]),
            dict(pts=[[f3((a - 425) * 0.039), f3(7.8 + (850 - b) * 0.039)] for a, b in RP_], d=5.6, round=0.4),
        ],
        "photo",
        "REST",
        1.2,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#141416",
    finish="satin black",
    detail=[
        "One moulded clip: a saddle for the tube, a tall prong at the right, and the curved clamp that snaps over the tube from above.",
        "Its round post turns in the boss of the base.",
    ],
    motion=dict(kind="swing", axis="along the arm", range_deg=est(60, "the clamp opens to free the arm", 30)),
    refs=[
        ("REST", "new clip straight from the front"),
        ("TC", "closed over the tube"),
        ("ARM", "on the MK5"),
        ("US4", "arm rest and arm clamp"),
        ("EX3", "exploded view no. 92"),
    ],
    build=["Pull the front outline 5.6 deep on a round post."],
    unknown=["the hinge of the clamp"],
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=sec(446.0, "over the rim", 3),
        d=est(344.0, "the same step as at both ends", 4),
        h=pub(87.0, "US11", "published 172 less the measured 85.0; section drawing 88.7", 2),
    ),
    dims=dict(
        flat_h=sec(67.5, "flat top above the top face: 68.3 in the drawing, scaled to 172"),
        side_inset=sec(3.4, "walls lean in"),
        wall=sec(3.2, tol=1),
        dome_dia=sec(124.0, tol=4),
        dome_h=sec(19.5),
        dome_x=sec(367.0, tol=4),
        dome_y=photo(93.0, "COVT+LID2", "over the arm base", 6),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [3.0, 66.5], [4.0, 67.5]], w=446, d=344, r=2),
            cut(inset=[[3.2, -1], [6.4, 64.3]], w=446, d=344, r=1),
            dict(
                rz=[
                    [59.5, 64.3],
                    [62.0, 67.5],
                    [54.0, 72.6],
                    [42.0, 78.6],
                    [28.0, 83.4],
                    [14.0, 86.2],
                    [0, 87.0],
                    [0, 84.2],
                    [14.0, 83.4],
                    [28.0, 80.6],
                    [42.0, 75.8],
                    [54.0, 69.6],
                    [59.5, 64.3],
                ],
                at=[140.5, -82.0, 0],
            ),
            cut(
                rz=[[0, 50], [58.6, 50], [58.6, 65.2], [54.0, 69.5], [42.0, 75.7], [28.0, 80.5], [14.0, 83.3], [0, 84.1]],
                at=[140.5, -82.0, 0],
            ),
        ],
        "drw",
        "SEC+COVT",
        2,
        base="its rim, on the top plate",
    ),
    look=dict(type="other"),
    material="clear acrylic with a light smoke tint",
    colour="#9aa4ad",
    finish="clear, glossy; the edges look dark",
    detail=[
        "A clear box whose walls lean in a little; a round dome gives room to the tonearm.",
        "A small name plate near the middle of the top.",
        "Japanese units carry a warning print near one corner.",
    ],
    refs=[
        ("SEC", "section with box and dome"),
        ("COVT", "from above"),
        ("COVR", "from behind with both hinge pockets"),
        ("LID", "closed on the MK5"),
        ("LID2", "dome on the MK5"),
        ("US2", "RYF0370B-X"),
        ("EX1", "exploded view no. 113"),
    ],
    build=["Hollow box, walls 3.2 thick that lean in.", "Dome over the arm.", "Leave it off for the normal view."],
    unknown=["exact depth"],
)
P.part(
    "cover_hinge",
    "Hinge of the cover",
    "hinge",
    dict(w=hg(54.0), d=est(10.0, "plate, joint and arm", 4), h=hg(42.0, "plate 14 and arm 28")),
    dims=dict(arm_w=hg(14.6), screw_pitch=hg(39.0)),
    profile=sol(
        [
            dict(box=[54.0, 3.0, 14.0], at=[0, 3.0, 28.0], bevel=0.6),
            dict(box=[14.6, 3.6, 30.0], at=[0, -2.4, 0], bevel=0.4),
            dict(box=[12.0, 8.0, 10.0], at=[0, 0, 27.0], bevel=1.0),
        ],
        "photo",
        "HINGE",
        2,
        base="lower end of the arm in the holder",
    ),
    look=dict(type="hinge"),
    material="black steel arm, plastic plate",
    colour="#17171a",
    finish="matt",
    motion=dict(kind="swing", axis="x", range_deg=est(60, "cover open", 15)),
    refs=[("HINGE", "both hinges"), ("COVR", "pockets of the cover"), ("US5", "how the cover is put on")],
    build=["Plate, joint block and flat arm."],
)
P.part(
    "hinge_cap",
    "Cap over the hinge in the cover",
    "other",
    dict(
        w=photo(64.0, "COVR", "against the cover", 4),
        d=est(9.0, "seen from behind and above only", 3),
        h=photo(20.0, "COVR", "against the cover", 3),
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, round corners",
    refs=[("COVR", "two dark blocks on the rear wall"), ("COVT", "the same from above"), ("GX1", "exploded view no. 113-1")],
    build=["Rounded block on the rear wall."],
    unknown=["depth"],
)
P.part(
    "lid_badge",
    "Name plate of the dust lid",
    "plate",
    dict(w=photo(21.0, "COVT", "against the width of the cover", 3), d=photo(9.0, "COVT", tol=2), h=est(0.6, "thin plate", 0.3)),
    look=dict(type="plate"),
    material="foil",
    colour="#17171a",
    finish="black, light lower field",
    refs=[("BADGE", "close up"), ("COVT", "place")],
    build=["Thin plate; the maker logo stays blank."],
)
P.part(
    "shell_weight",
    "Shell weight",
    "screw",
    dict(dia=sp(12.0, "it lies higher than the shell", 1), h=est(5.0, "only its top is seen", 2)),
    profile=sol(
        [
            dict(
                xy=[
                    [
                        f3((6.0 if i % 2 else 5.7) * math.cos(math.pi * i / 36)),
                        f3((6.0 if i % 2 else 5.7) * math.sin(math.pi * i / 36)),
                    ]
                    for i in range(72)
                ],
                h=3.6,
            ),
            dict(cyl=[2.6, 5.0], at=[0, 0, -5.0]),
        ],
        "photo",
        "SHELL",
        1,
    ),
    look=dict(type="screw"),
    material="nickel-plated brass",
    colour="#c9bfa6",
    finish="turned top, knurled side",
    printed=["+4g"],
    refs=[("SHELL", "on the headshell"), ("US2", "accessory SFPZB3501"), ("GX3", "exploded view no. 119-2")],
    build=["Knurled disc on a thread; loose accessory for light cartridges."],
    unknown=["height"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("cabinet", "body", MX, MY, z(-16.0))
P.place("bottom_cover", "lower", MX, MY, z(-56.5), parent="body")
P.place("inner_base", "inside.base", MX, MY, sec(FH - 45.5, tol=4), parent="lower", shown=False)
for n, a, b in (("rl", 32.0, 31.7), ("rr", 421.0, 31.7), ("fl", 32.0, 318.3), ("fr", 421.0, 318.3)):
    fx, fy = photo(a, "U+G+G6F", "three pictures", 1.5), photo(b, "U+G+G6F", "three pictures", 1.5)
    P.place("foot_cup", f"foot_{n}.cup", fx, fy, z(-67.0), parent="lower")
    P.place("foot", f"foot_{n}", fx, fy, 0.0, parent="lower")
P.place("motor_cap", "lower.motor_cap", un(180.4), un(172.5), z(-59.0, "SEC", tol=2), parent="lower")
P.place("transformer_bulge", "lower.transformer", un(104.0), un(120.0), z(-57.0, "U", tol=3), parent="lower")
for i, (a, b) in enumerate(
    (
        (180.2, 37.6),
        (277.3, 77.7),
        (317.7, 173.6),
        (240.4, 173.5),
        (179.8, 113.9),
        (180.4, 232.6),
        (122.3, 188.6),
        (41.9, 173.2),
        (180.4, 309.9),
        (278.3, 269.8),
        (83.2, 270.4),
    )
):
    P.place(
        "bottom_screw",
        f"lower.screw_{i + 1}",
        un(a),
        un(b),
        z(-55.6, "U", "washer on its boss; depth is not visible", 3),
        face="bottom",
        parent="lower",
    )
for i, (a, b) in enumerate(
    (
        (226.2, 20.7),
        (424.4, 157.3),
        (57.2, 76.6),
        (28.5, 242.1),
        (298.7, 321.5),
        (215.1, 321.1),
        (433.6, 19.8),
        (19.2, 19.5),
        (433.0, 329.6),
        (20.5, 330.2),
    )
):
    P.place(
        "case_screw",
        f"lower.case_screw_{i + 1}",
        un(a),
        un(b),
        z(-57.8 if i > 5 else -56.0, "U", "depth of its seat is not visible", 4),
        face="bottom",
        parent="lower",
    )
for n, a in (("l", 85.0), ("r", 367.4)):
    X = photo(a, "G+E", "middle of the socket", 0.8)
    P.place("hinge_holder", f"hinge_{n}", X, est(0.4, "in the socket", 1), z(-20.9, "G"), face="rear", parent="body")
    for i, q in enumerate((-16.7, 16.7)):
        P.place(
            "hinge_screw",
            f"hinge_{n}.screw_{i + 1}",
            photo(a + q, "HINGE", tol=2),
            est(-1.8, "in its seat", 1),
            z(-20.9, "G"),
            face="rear",
            parent=f"hinge_{n}",
        )
P.place(
    "serial_label",
    "rear.serial_label",
    photo(428.0, "G", tol=1.5),
    est(1.3, "on the sloping wall", 0.5),
    z(-24.8, "G"),
    face="rear",
    parent="lower",
)
P.place(
    "rating_label",
    "rear.rating_label",
    photo(27.5, "G", tol=3),
    est(1.8, "on the sloping wall", 0.6),
    z(-33.0, "G", tol=2),
    face="rear",
    parent="lower",
)
P.place(
    "audio_cable", "audio_cable", un(372.0, "hole below the tonearm", 6), un(88.0, "hole below the tonearm", 6), 0, parent="lower"
)
P.place(
    "earth_wire", "earth_wire", un(386.0, "beside the audio cable", 6), un(88.0, "hole below the tonearm", 6), 0, parent="lower"
)
P.place("mains_cable", "mains_cable", un(180.4, "oval hole", 4), un(62.9, "oval hole", 4), 0, parent="lower")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.place("well_lid", "deck.well_lid", CX, CY, est(FH - 9.8, "on the step of the casting", 3), parent="body")
for i, (a, b) in enumerate(((93, 41), (277, 50), (327, 228), (172, 328), (27, 213))):
    P.place(
        "well_screw",
        f"deck.well_screw_{i + 1}",
        we(a),
        we(b),
        est(FH - 8.6, "on the flange", 3),
        face="top",
        parent="deck.well_lid",
    )
P.place("motor_hub", "deck.motor_hub", CX, CY, est(FH - 14.0, "under the platter", 5), parent="deck.well_lid", shown=False)
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=round(FH - 6.0, 2),
    rim=dict(
        bottom_r=166.0,
        bottom_h=-6.0,
        lip_r=164.6,
        cone_bottom_h=1.0,
        cone_top_r=150.9,
        cone_top_h=9.0,
        chamfer_top_r=148.9,
        top_h=9.6,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("+6.4 %", "+3.3 %", "0 %", "-3.3 %"))
        ],
        rise_mm=0.5,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.5, top_h=12.8, thickness=3.2, ring_r=143.0, ring_w=1.6, color="#141416"),
    manual_ref="turntable platter",
)
P.place("turntable_mat", "deck.mat", CX, CY, z(9.6, "D+A"), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=round(FH + 12.8, 2), manual_ref="center spindle")
P.place("slip_sheet", "accessory.slip_sheet", CX, CY, z(12.9, "D+A"), parent="deck.mat", shown=False)
KX, KY = two(24.6), two(278.4)
P.put(
    "power_sleeve",
    "deck.power",
    (KX, KY),
    "deck",
    "Power switch",
    legend="off to on arc and power on the cap",
    manual_ref="power switch",
)
P.place("power_cap", "deck.power.cap", KX, KY, z(16.7, "D+KEYS"), parent="deck.power")
P.put(
    "strobe_lamp",
    "deck.strobe_light",
    (KX, KY),
    "deck",
    "Strobe illuminator",
    arc=dict(centre=[24.6, 278.4], r=14.0, from_deg=37, to_deg=99),
    manual_ref="stroboscope illuminator",
)
P.place("start_frame", "deck.start_frame", two(30.75), two(323.8), z(-3.6, "D+E"), parent="body")
P.put(
    "start_cap",
    "deck.start_stop",
    (two(30.6), two(324.2)),
    "deck",
    "Start/stop",
    cap_text="start stop",
    manual_ref="start stop button",
)
P.place("key_frame", "deck.key_frame", two(82.75), two(336.3), z(-3.6, "D+E"), parent="body")
for n, a in ((33, 70.4), (45, 95.0)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (two(a), two(336.5)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff2a3d",
        manual_ref="speed select buttons",
    )
P.place("light_plate", "deck.light_plate", two(265.2), two(332.8), z(-2.2, "D+E"), parent="body")
P.put(
    "stylus_light",
    "deck.stylus_light",
    (two(258.4), two(332.5)),
    "deck",
    "Stylus illuminator",
    raised=True,
    h_up=28.0,
    manual_ref="stylus illuminator",
)
P.put(
    "light_button",
    "deck.stylus_light_switch",
    (two(271.8), two(332.5)),
    "deck",
    "Stylus illuminator switch",
    z_base=round(FH - 3.2, 2),
    manual_ref="stylus illuminator switch",
)
P.put(
    "headshell_stand",
    "deck.headshell_stand",
    (two(314.4), two(29.6)),
    "deck",
    "Headshell stand",
    z_base=round(FH - 0.6, 2),
    manual_ref="headshell stand",
)
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (two(35.0), two(32.2)),
    "deck",
    "45 rpm adaptor",
    z_base=round(FH - 5.0, 2),
    manual_ref="45-rpm adaptor",
)
P.place("pitch_plate", "pitch.plate", two(416.65), two(244.8), z(-3.3, "D+E"), parent="body")
P.put(
    "pitch_cap",
    "pitch.fader",
    (two(421.6), two(245.0)),
    "pitch",
    "Pitch control",
    label="pitch adj.",
    z_base=round(FH - 1.8, 2),
    slot=dict(x=420.6, y0=190.0, y1=300.3, w=2.5),
    travel_mm=100.9,
    range="+-8 %",
    orientation="vertical",
    manual_ref="pitch control",
)
P.put(
    "zero_light",
    "pitch.zero_light",
    (two(406.5), two(245.0)),
    "pitch",
    "Pitch indicator",
    light_color="#3bd46a",
    manual_ref="pitch indicator",
)
P.place("reset_ring", "pitch.reset_ring", two(387.0), two(282.4), z(-2.6, "D+E"), parent="body")
P.put("reset_key", "pitch.reset", (two(387.0), two(282.4)), "pitch", "Reset", label="reset", manual_ref="pitch reset button")

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, h, tol=1.2, **k: P.place(q, i, tri(f3(x), tol=tol), tri(f3(y), tol=tol), z(h, "D+C+A", tol=1.2), **k)
X0, Y0 = 377.3, 87.0
on("arm_well", "tonearm.well", WX, WY, -9.5, parent="body")
on("height_ring", "tonearm.height_ring.ring", WX, WY, -6.3, parent="tonearm.well")
on("arm_base", "tonearm.base", WX, WY, 6.7, parent="tonearm.height_ring.ring")
on("arm_block", "tonearm.base_land", X0, Y0, 9.5, parent="tonearm.base")
on("rest_boss", "tonearm.rest_boss", 374.9, 137.9, 12.2, parent="tonearm.base_land")
on("height_lock", "tonearm.height_lock.knob", 397.6, 77.6, 9.5, parent="tonearm.base")
on("antiskate_pod", "tonearm.anti_skating.pod", 416.5, 92.8, 6.7, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 416.5, 92.8, 12.7, parent="tonearm.anti_skating.pod")
on("lift_rail", "tonearm.arm_lift.rail", X0, Y0, 19.5, tol=1.5, parent="tonearm.base_land")
on("lift_screw", "tonearm.arm_lift.screw", X0 - 20.2, Y0 + 26.6, 21.2, face="top", parent="tonearm.arm_lift.rail")
on("lift_pin", "tonearm.lift_pin", 359.4, 112.5, 23.6, tol=1.5, parent="tonearm.base_land")
on("lever_slot", "tonearm.cue_lever.slot", 397.8, 109.0, 18.5, tol=1.5, parent="tonearm.base_land")
on("cue_lever", "tonearm.cue_lever.lever", 397.8, 110.0, 18.5, tol=1.5, parent="tonearm.base_land")
on("arm_bracket", "tonearm.bracket", X0, Y0, 9.5, rot=YAW, parent="tonearm.base")
on("pivot_screw", "tonearm.pivot_screw_top", X0, Y0, 52.8, rot=40, face="top", parent="tonearm.bracket")
g = UU(GYAW)
on("gimbal", "tonearm.gimbal", X0, Y0, 18.3, rot=GYAW, parent="tonearm.bracket")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    X0 + 24.2 * g[0],
    Y0 + 24.2 * g[1],
    AZ,
    axis=(g[0], g[1], 0),
    rot=20,
    parent="tonearm.gimbal",
)
on(
    "pivot_screw",
    "tonearm.pivot_screw_left",
    X0 - 22.2 * g[0],
    Y0 - 22.2 * g[1],
    AZ,
    axis=(-g[0], -g[1], 0),
    rot=20,
    parent="tonearm.gimbal",
)
FW, BK = (V[0], V[1], 0), (-V[0], -V[1], 0)
on("arm_body", "tonearm.body", *arm(-20.0), AZ, axis=FW, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", X0, Y0, AZ, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", *arm(-20.0), AZ, axis=BK, parent="tonearm.body")
on("pressure_ring", "tonearm.pressure_ring", *arm(-34.0), AZ, tol=2, axis=BK, parent="tonearm.counterweight")
on("counterweight", "tonearm.counterweight", *arm(-43.8), AZ, tol=2, axis=BK, parent="tonearm.rear_shaft")
SDEG = 33.0
HS = (-math.sin(math.radians(SDEG)), math.cos(math.radians(SDEG)))
hs = lambda t: (369.2 + HS[0] * t, 259.0 + HS[1] * t)
on("locking_nut", "tonearm.locking_nut.nut", *hs(-0.5), AZF, axis=(HS[0], HS[1], 0), parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *hs(15.2), AZF - 6.8, rot=SDEG, parent="tonearm.locking_nut.nut")
on("lead_wires", "tonearm.lead_wires", *hs(15.2), AZF - 6.8, rot=SDEG, parent="tonearm.headshell.shell")
P.place(
    "shell_weight",
    "accessory.shell_weight",
    tri(f3(hs(48.0)[0])),
    tri(f3(hs(48.0)[1])),
    z(AZF + 6.6, "SHELL", tol=2),
    face="top",
    parent="tonearm.headshell.shell",
    shown=False,
)
RZ = AZ + tz(137.9)
on("arm_rest", "tonearm.arm_rest.rest", 374.9, 137.9, RZ - 19.0, rot=-7, parent="tonearm.rest_boss")
path = [[round(X0 + a, 1), round(Y0 + b, 1)] for a, b, _ in TUBE]
stylus = hs(15.2 + 52)
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, c="photo", src="D+A", tol=1.2, **k)
v = lambda x: photo(round(float(x), 1), "D+A", "solved pictures", 1.2)
P.check(
    "pivot to stylus tip, 52 mm in front of the lock nut (standard of this shell)",
    math.hypot(stylus[0] - X0, stylus[1] - Y0),
    230,
    "US11",
    1.0,
)
P.check(
    "offset angle: headshell axis against the line from pivot to stylus",
    SDEG - math.degrees(math.atan2(X0 - stylus[0], stylus[1] - Y0)),
    22,
    "US11",
    6,
)
G(
    "tonearm.arm",
    "Tonearm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.well",
        "tonearm.base",
        "tonearm.base_land",
        "tonearm.rest_boss",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=122.4,
    h=54.1,
    manual_ref="tonearm",
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=X0, y=Y0),
        effective_length_mm=230,
        overhang_mm=15,
        offset_angle_deg=22,
        pivot_to_spindle_mm=dict(measured=round(PV, 1), published_derived=215.0),
        rest_stylus=dict(x=round(stylus[0], 1), y=round(stylus[1], 1)),
        headshell_axis_deg=-SDEG,
        arm_axis_h_mm=AZ,
        top_h_mm=54.1,
        tube_dia_mm=9.2,
        tube_path_rest_xy=dict(points=[[X0, Y0]] + path),
        rear_stub=dict(dir_xy=[round(-V[0], 4), round(-V[1], 4)], length_mm=68.0, dia_mm=13.0),
        counterweight=dict(
            centre_behind_pivot_mm=52.5,
            dia_mm=31.5,
            length_mm=17.4,
            pressure_ring=dict(dia_mm=31.5, len_mm=9.8, scale="0 to 3.5 on the ring, 0 to 4 g published"),
        ),
        gimbal_yoke=dict(len_mm=40.4, w_mm=10.6, bottom_h_mm=9.5, yaw_deg=YAW, top_h_mm=52.8),
        base_well=dict(dia_mm=122.4, depth_mm=9.5),
        height_ring=dict(dia_mm=81.4, h_mm=6.7, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[round(q, 1) for q in hs(15.2)],
            plate_len_mm=51.5,
            plate_w_mm=20.2,
            plate_t_mm=3.8,
            finger_lift_len_mm=22.4,
            nut_dia_mm=13.4,
            nut_len_mm=15.5,
            color="#141416",
        ),
        arm_rest=dict(x=374.9, y=137.9, h_mm=round(RZ + 15.2, 1)),
        arm_lift=dict(x=349.0, y=108.0, h_mm=25.1),
    ),
)
q = arm(-52.5)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (v(q[0]), v(q[1])),
    ["tonearm.counterweight"],
    dia=31.5,
    h=48.7,
    part_of="tonearm.arm",
    manual_ref="balance weight",
)
q = arm(-39)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (v(q[0]), v(q[1])),
    ["tonearm.pressure_ring"],
    dia=31.5,
    h=48.7,
    part_of="tonearm.arm",
    manual_ref="stylus pressure control",
)
q = hs(41)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (v(q[0]), v(q[1])),
    ["tonearm.headshell.shell", "tonearm.lead_wires"],
    w=20.2,
    d=51.5,
    h=38.6,
    rotation_deg=-SDEG,
    part_of="tonearm.arm",
    manual_ref="headshell",
)
q = hs(7.3)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (v(q[0]), v(q[1])),
    ["tonearm.locking_nut.nut"],
    dia=13.4,
    h=38.7,
    part_of="tonearm.arm",
    manual_ref="locking nut",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (WX, WY),
    ["tonearm.height_ring.ring"],
    dia=81.4,
    h=6.7,
    scale="0 to 6 mm",
    manual_ref="arm-height control",
)
G(
    "tonearm.height_lock",
    "Arm lock knob",
    "tonearm_lock",
    (tri(397.6), tri(77.6)),
    ["tonearm.height_lock.knob"],
    dia=9.6,
    h=12.9,
    label="LOCK",
    manual_ref="arm lock knob",
)
G(
    "tonearm.anti_skating",
    "Anti-skating control",
    "tonearm_dial",
    (tri(416.5), tri(92.8)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.pod"],
    dia=22.5,
    h=20.0,
    legend="anti-skating, 0 to 6",
    manual_ref="anti-skating control",
)
G(
    "tonearm.cue_lever",
    "Cue lever",
    "cue_lever",
    (tri(397.8), tri(110.0)),
    ["tonearm.cue_lever.lever", "tonearm.cue_lever.slot"],
    tip=dict(x=413.9, y=152.7),
    w=7.4,
    d=43.0,
    h=27.0,
    manual_ref="cue lever",
)
G(
    "tonearm.arm_lift",
    "Arm lift",
    "arm_lift",
    (tri(349.0), tri(108.0)),
    ["tonearm.arm_lift.rail", "tonearm.arm_lift.screw", "tonearm.lift_pin"],
    dia=9.5,
    h=25.1,
    curve_r_mm=32.0,
    manual_ref="arm lift",
)
G(
    "tonearm.arm_rest",
    "Arm rest with clamp",
    "arm_rest",
    (tri(374.9), tri(137.9)),
    ["tonearm.arm_rest.rest"],
    dia=9.2,
    h=round(RZ + 15.2, 1),
    manual_ref="arm rest",
)

# ---- dust cover, closed --------------------------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, est(175.0, "middle of the deck", 3), z(0), shown=False)
for n, a in (("l", 85.0), ("r", 367.4)):
    P.place(
        "cover_hinge",
        f"dust_cover.hinge_{n}",
        photo(a, "G", tol=1.5),
        est(-1.0, "in the holder", 3),
        z(-31.0, "HINGE", tol=4),
        parent="dust_cover",
        shown=False,
    )
    P.place(
        "hinge_cap",
        f"dust_cover.hinge_cap_{n}",
        photo(a, "COVR", tol=5),
        est(9.5, "inside the rear wall", 4),
        z(1.0, "COVR", tol=3),
        parent="dust_cover",
        shown=False,
    )
P.place(
    "lid_badge",
    "dust_cover.badge",
    photo(226.5, "COVT", tol=5),
    photo(150.0, "COVT", "a little behind the middle", 15),
    z(67.5, "COVT", tol=2),
    parent="dust_cover",
    shown=False,
)

# ---- printing ------------------------------------------------------------------------------------------------------------
INKZ = 0.01  # printed on the top face itself: the thickness of the ink


def say(t, x0, y0, x1, y1, src="D", **k):
    k.setdefault("level", INKZ)
    P.print(
        "printed_text",
        [round(q, 2) for q in (x0, y0, x1, y1)],
        src,
        text=t,
        size_mm=round(k.pop("size", y1 - y0), 2),
        color=k.pop("color", INK),
        **k,
    )


def line(pts, w, src="D", **k):
    k.setdefault("level", INKZ)
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [
            round(min(p[0] for p in pts) - w / 2, 2),
            round(min(p[1] for p in pts) - w / 2, 2),
            round(max(p[0] for p in pts) + w / 2, 2),
            round(max(p[1] for p in pts) + w / 2, 2),
        ],
        src,
        points=pts,
        line_mm=w,
        color=k.pop("color", INK),
        **k,
    )


P.brand([299.9, 326.8, 329.0, 331.8], "D", "maker logo")
say("QUARTZ", 334.0, 328.3, 351.5, 331.2, note="outlined letters, the Q as a hexagon")
say("Direct Drive Turntable System", 300.0, 333.6, 352.6, 336.6)
say("SL-1200MK5", 355.6, 333.6, 376.8, 336.6, note="model name")
say("pitch adj.", 409.0, 309.0, 424.0, 312.0, size=2.3)
say("reset", 382.5, 293.0, 391.5, 295.5, size=2.3)
line([[387.0, 270.5], [387.0, 244.7], [401.0, 244.7]], 0.3, note="from the reset key to the zero light")
SL_ = -0.05
for i in range(17):
    k = i - 8
    y = round(194.5 + 6.306 * i, 2)
    if k == 0:
        continue
    if i % 2 == 0:
        line([[409.0, y], [411.0, y]], 1.8, "D+SHELLP", level=SL_)
        say(
            ("-" if k == -8 else "+" if k == 8 else "") + str(abs(k)),
            404.8 if abs(k) != 8 else 402.8,
            y - 1.05,
            407.0,
            y + 1.05,
            "D+SHELLP",
            level=SL_,
        )
    else:
        line([[409.7, y], [411.0, y]], 0.25, "D+SHELLP", level=SL_)
line([[411.1, 194.5], [411.1, 295.4]], 0.25, "D+SHELLP", level=SL_, note="long line that carries the marks")
for t, y, d, x0 in (("+6.4", 290.8, 1.0, 39.6), ("3.3", 293.9, 1.0, 41.4), ("0", 297.1, 2.0, 41.6), ("-3.3", 300.1, 1.0, 39.6)):
    P.print(
        "printed_dots",
        [38.0 - d / 2, y - d / 2, 38.0 + d / 2, y + d / 2],
        "D+KEYS",
        points=[[38.0, y]],
        dot_mm=d,
        level=INKZ,
        color=INK,
    )
    say(t, x0, y - 1.05, 45.4 if t != "0" else 43.2, y + 1.05, "D+KEYS")
line([[46.0, 290.8], [47.8, 290.8], [47.8, 294.4]], 0.25, "D+KEYS", note="bracket round the four figures")
line([[47.8, 298.4], [47.8, 300.1], [46.0, 300.1]], 0.25, "D+KEYS", note="bracket")
say("%", 46.7, 295.2, 49.2, 297.5, "D+KEYS")
say("start . stop", 19.8, 322.6, 41.4, 326.0, "KEYS", level=2.85, size=2.8)
say("33", 62.4, 334.9, 66.8, 338.0, "KEYS", level=2.75)
say("45", 86.6, 334.9, 91.0, 338.0, "KEYS", level=2.75)


def arc(t, r, a0, a1, h, lv, c, src, color="#e6e6e6", **k):
    P.print(
        "printed_arc_text",
        [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
        src,
        text=t,
        centre=[float(c[0]), float(c[1])],
        r_mm=r,
        from_deg=a0,
        to_deg=a1,
        size_mm=h,
        level=lv,
        color=color,
        **k,
    )


pt = lambda r, a, c: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]
KC = (24.6, 278.4)
arc("off", 7.0, -52, -20, 2.3, 18.4, KC, "KEYS")
arc("on", 7.0, 44, 70, 2.3, 18.4, KC, "KEYS")
arc("power", 6.6, 212, 144, 2.6, 18.4, KC, "KEYS", reads="from outside")
line(
    [pt(8.6, a, KC) for a in range(-24, 45, 6)],
    0.35,
    "KEYS",
    level=18.4,
    color="#e6e6e6",
    note="arc with an arrow head at each end and a short mark in its middle",
)
line([pt(8.6, 9, KC), pt(7.6, 9, KC)], 0.3, "KEYS", level=18.4, color="#e6e6e6")
for a, s in ((-28, 1), (46, -1)):
    q = [pt(8.6, a, KC), pt(9.3, a + 9 * s, KC), pt(7.9, a + 9 * s, KC)]
    P.print(
        "printed_icon",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        "KEYS",
        icon="arrow head",
        outline=q,
        level=18.4,
        color="#e6e6e6",
    )
P.print(
    "printed_arc",
    [round(178.3 - 143.8, 2), round(173.8 - 143.8, 2), round(178.3 + 143.8, 2), round(173.8 + 143.8, 2)],
    "D+A",
    centre=[178.3, 173.8],
    r_outer=143.8,
    arcs=[dict(a0=0, a1=360, w0=1.6, w1=1.6)],
    level=12.85,
    color="#5e6b80",
    note="ring on the mat",
)
AD = (416.5, 92.8)
arc("anti-skating", 8.0, 8, 98, 1.9, 20.0, AD, "ARM")
q = pt(8.9, -22, AD)
P.print(
    "printed_dots",
    [round(q[0] - 0.5, 2), round(q[1] - 0.5, 2), round(q[0] + 0.5, 2), round(q[1] + 0.5, 2)],
    "ARM",
    points=[q],
    dot_mm=1.0,
    level=20.0,
    color="#e6e6e6",
)
for k in range(31):
    a = 285 - 5.4 * k
    line([pt(7.6 if k % 5 == 0 else 8.6, a, AD), pt(10.0, a, AD)], 0.25, "ARM", level=20.0, color="#e6e6e6")
for t, a in (("0", -24), ("2", 258), ("4", 204), ("6", 128)):
    arc(t, 6.0, a - 8, a + 8, 1.8, 20.0, AD, "ARM")
HC = (378.0, 87.0)
for k in range(7):
    a = 222 - 48 * k
    line([pt(37.0, a, HC), pt(38.6, a, HC)], 0.5, "TA+ARM", level=6.7, color="#e6e6e6")
    arc(
        str(k) if k < 6 else "6mm",
        39.0,
        a - (1.8 if k < 6 else 5),
        a + (1.8 if k < 6 else 5),
        1.7,
        6.7,
        HC,
        "TA+ARM",
        reads="from outside",
    )
    if k < 6:
        line([pt(37.0, a - 24, HC), pt(38.0, a - 24, HC)], 0.35, "TA+ARM", level=6.7, color="#e6e6e6")
arc("height adj.", 37.6, -86, -106, 2.0, 6.7, HC, "TA+TE", reads="from outside")
arc("LOCK", 3.0, 300, 420, 1.3, 12.9, (397.6, 77.6), "ARM+TA", color="#5a5a58")
zr = lambda q: round(FH + q, 2)
for t, a, b, x0, x1, h in (
    ("SL-1200MK5", -23.4, -21.2, 12.0, 34.0, 2.0),
    ("DIRECT DRIVE TURNTABLE SYSTEM", -26.6, -24.8, 8.0, 46.0, 1.6),
    ("100V 11W 50/60Hz", -31.6, -29.6, 12.0, 42.0, 1.8),
):
    P.print("printed_text", [x0, zr(a), x1, zr(b)], "G+G6L", face="rear", text=t, size_mm=h, color="#d8d8d8")

# ---- cameras, spare parts, gaps ------------------------------------------------------------------------------------------
for k, n in (
    ("D", "arm on its rest, light raised, slider off zero"),
    ("A", "SL-1210M5G: other pitch panel, keys and arm colour"),
    ("E", "bare cabinet: nothing on it"),
    ("C", "from above, arm on its rest"),
    ("END_L", "SL-1200MK3D: left end, low angle"),
    ("END_R", "SL-1200MK3D: right end, low angle"),
):
    if os.path.exists(f"{RAW}/work/cam-{k}.json"):
        P.camera_file(k, f"work/cam-{k}.json", k, n)
SRC = {q["file"]: q for q in json.load(open(os.path.join(RAW, "sources.json"))) if q.get("file")}
for part, no, s, shows in (
    ("arm_rest", "SL-1200 arm rest", "723iirrc31", "the clip on its own"),
    ("hinge_holder", "SL-1200 hinge set", "81lmarve29", "holders, hinges, nut plates and screws"),
    ("foot", "SL-1200 insulator", "147wscdtl28", "four feet from above"),
    ("counterweight", "SFPWG17201K", "427uw7ua329", "two balance weights"),
    ("dust_cover", "RYF0370B-X", "y2bmar16561", "cover on its own"),
):
    q = SRC[pic(s)]
    P.spare(part, no, q["url"], q.get("page") or q["url"], shows)
P.gaps = [
    "Pivot to stylus comes out 232.7 against 230 published (1.2 %): it rests on the usual 52 mm from the lock nut to the stylus and on the middle of the pivot, not on a cartridge that was measured.",
    "Published size settled: the US manual of the MK5 (RQT7018) and the European one of the M5G (RQT7019) both say 453 x 172 x 355 mm (width, height, depth). 360 is the depth of the SL-1200GLD, 353 x 162 a Japanese figure for the limited MK5G. Weight 11.7 kg (M5G) and 12 kg (US, MK5).",
    "Both ends were only found on an SL-1200MK3D, at a low angle; the ends of the MK5 are read from the solved front, rear and corner views.",
    "The height above the desk is good to 1 mm: the feet turn by hand.",
    "Depth of the frames round the keys, of the EP adaptor, of the field and ribs below, of the transformer bulge and of the dish of the tonearm are estimates.",
    "The tonearm close-ups show a tonearm sold as fitting the MK5 whose anti-skating dial ends at 3; the dial of the MK5 and M5G ends at 6 and was read on their own pictures. Castings are the same as far as the pictures show.",
    "Side heights of the tonearm come from two low end views of an SL-1200MK3D, whose castings are the same; +-1 mm.",
    "Lengths of the three cables are not published.",
    "Spindle top: 23.1 above the top face in the pictures from above, about 25 in both end views of the MK3D.",
    "Pivot to spindle comes out 217.0 against 215.0 published less overhang: about 1 %, the largest error of the plan.",
    "No cartridge is supplied, so none is measured.",
    "Transformer, main board and switch units inside are only seen as loose used parts without a scale; they are not drawn.",
    "Loose parts in the box that are only named: rubber mat RGS0008, auxiliary weight SFPWG17202, overhang gauge SFK0135-01, cartridge screws and nuts.",
    "Only estimated in width and depth: mains cable, slip sheet, lamp window (hidden behind the knob in every picture).",
    "Sites with a bot check were left alone: searspartsdirect.com pages (their drawings are open), hifi-wiki.com, manualmachine.com.",
]
P.brief = dict(
    summary="Direct drive turntable in blasted champagne silver on a black rubber tub, with an S-shaped chrome tonearm in a black dish, a round reset key beside the pitch slider, a warm white pop-up stylus light and a clear cover with a dome. Black as SL-1210MK5; black with gold print, blue lights and +-16 % pitch as SL-1210M5G.",
    start_from="The SL-1200MK2 packet and the SL-1200MK7 build: same outline, strobe counts and arm geometry. All numbers here come from pictures and manuals of the MK5 and its nearest sisters.",
    new_shapes=[
        "Round reset key in a black ring with a printed line to the zero light.",
        "Feet of 55.5 with six rows of studs and a thin metal ring.",
        "Balance weight with a black knurled ring at both ends and a silver band between.",
        "One-piece arm rest clip with a tall prong.",
        "M5G: sunk black pitch panel with blue figures, two round keys at the front right, knob for the side weight in the arm bracket.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the pivot at x 377.3, y 87.0; the stylus is 230 mm from it.",
    "Turning the height ring lifts base, arm and weight together by up to 6 mm.",
    "The stylus light springs up when its button is pressed and is pushed down by hand.",
    "Reset switches the pitch slider off; the green light goes on.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
