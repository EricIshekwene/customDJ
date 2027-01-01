"""Technics SL-1200MK2 packet. Run:  python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math, glob

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

RAW = os.environ.get("RAW", "/home/user/raw/technics-sl-1200mk2")
P = Packet("technics-sl-1200mk2", raw=RAW, kit=KIT)
SMF, SUP = "service/Technics_SL-1200MK2_Service_Manual.pdf", "manual/201909111947531.pdf"
pic = lambda s: os.path.basename(glob.glob(f"{RAW}/photo/*{s}*")[0])
P.source("SM1", SMF, page=1, title="Service manual p.1: specifications")
P.source("SM3", SMF, page=3, title="Service manual p.3: parts identification, photo from straight above")
P.source(
    "SM5",
    SMF,
    page=5,
    title="Service manual p.5: section drawing of cabinet, motor, feet, cover and tonearm",
    tag="drw",
    tol=1.0,
    note="width and depth of it are not drawn to one scale: 0.429 mm per unit over the cabinet, 0.452 over the platter",
)
P.source("SM15", SMF, page=15, title="Service manual p.19: mechanical parts list with part numbers")
P.source("SM16", SMF, page=16, title="Service manual p.20: exploded view of the tonearm")
P.source("SUP", SUP, page=1, title="Service manual supplement SL-1200MK2/SL-1210MK2: size and weight")
P.source("SUP2", SUP, page=2, title="Service manual supplement: rear and bottom drawing")
for k, s, t in (
    ("A", "dc5c1678", "Used silver unit from above, 1600 px, camera solved"),
    ("B", "2c03ccfd", "The same unit from the front above, camera solved"),
    ("C", "5e1c9db1", "The same unit, tonearm close-up, camera solved on 70 strobe dots"),
    ("D", "e8d0b575", "The same unit, pitch slider and front right corner, camera solved"),
    ("E", "5e6358fc", "The same unit, front left controls, camera solved"),
    ("LIGHT", "349ec316", "The same unit, stylus light and pin close up"),
    ("RIGHT", "17946206719411ooshbb", "Used unit, straight right end, camera solved"),
    ("LEFT", "17946206719621", "Used unit, straight left end, camera solved"),
    ("FRONT", "17946206719288", "Used unit, straight front with the cover closed"),
    ("REAR", "17946206719643", "Used unit, straight rear and two close-ups of the hinge and plates"),
    ("UNDER", "17946206719483", "Used unit: underside, tonearm from both sides, plugs"),
    ("COVER", "17946206719550", "Used unit, dust cover from above"),
    ("OPEN", "17946206718718", "Used unit, cover open"),
    ("BARE", "17946206719411xiud", "Used unit without its mat, from above"),
    ("CABTOP", "906x1200-17706063737469", "Bare cabinet straight from above, every opening"),
    ("CABBOT", "1200x1002-177060637383559", "Bare cabinet straight from below, feet off"),
    ("CABREAR", "1200x514", "Bare cabinet, rear left with the hinge recess"),
    ("BLACK", "gear4music", "Black SL-1210MK2 almost straight from above, camera solved"),
    ("HARM", "a084de2b", "Close-up of bracket, gimbal and lifter bar"),
    ("HWEIGHT", "ee2d1eb7", "Close-up of pressure ring, weight and lock knob"),
    ("HARMTOP", "e6de8ada", "Close-up of the tonearm base from above"),
    ("HSHELL", "8706a9d7", "Close-up of the headshell from the side"),
    ("SHELL", "35171d00", "Headshell straight from above"),
    ("HREAR", "de9a8fec", "Close-up of hinge holder, serial plate and foot"),
    ("HPLATE", "f0c9b882", "Name plate, 100 V model"),
    ("HLEFT", "c1cd98d7", "Front left controls from above"),
    ("HLIGHT", "4d0b18da", "Stylus light from above"),
    ("HPLATTER", "9dc2df4c", "Platter without its mat"),
    ("HBTN", "715c4e92", "Brushed start button and corner"),
    ("CABLES", "86210282", "Audio cable plugs and earth wire"),
    ("REDREAR", "17984570163124", "Repainted unit, rear with cables"),
    ("FEET", "Fuesse_original__3_", "Four original feet, thread and collar"),
    ("FEET2", "Fuesse_original__4_", "Four original feet, felt pads"),
    ("WFRONT", "17933679400667", "Balance weight straight from the front"),
    ("KNOB", "1795778363757", "Cap of the power knob from above"),
    ("PLATTER", "17914420924120", "Loose platter from above"),
    ("SCREWS", "17962247803749", "Bottom screws and washers"),
    ("LAMP", "1007x1200", "Stylus light unit with its bracket"),
    ("SWITCH", "17978361342697", "Start/stop and speed switch unit"),
    ("STUDIO", "springair_90205a", "Studio photo, front left controls"),
    ("STUDIOC", "springair_90205c", "Studio photo, tonearm"),
):
    P.source(k, "photo/" + pic(s), title=t)

W, D, H = (
    pub(453, "SUP", "45.3 cm"),
    photo(351.3, "A+B+E", "cabinet edge with the published width as the scale; the published 360 includes the hinges", 0.6),
    photo(
        83.5,
        "RIGHT+LEFT",
        "mean of two ways: feet in the solved end views (80.6 to 85.9 at four feet, they stand on a towel) and the published 162 less the closed cover (76.6 to 79.8); the feet turn, so it can be set",
        2.0,
    ),
)
FH = float(H)
ae = lambda v, how="corners read in two solved pictures", tol=0.3: photo(v, "A+E", how, tol)
ad = lambda v, how="read in two solved pictures", tol=0.3: photo(v, "A+D", how, tol)
ac = lambda v, how="read in two or three solved pictures", tol=0.8: photo(v, "A+C", how, tol)
er = lambda v, how="solved end view", tol=0.7: photo(v, "RIGHT", how, tol)
lr = lambda v, how="both solved end views", tol=0.7: photo(v, "RIGHT+LEFT", how, tol)
ct = lambda v, how="flattened by the four corners of the cabinet", tol=1.0: photo(v, "CABTOP", how, tol)
cb = lambda v, how="flattened by the four foot threads", tol=2.0: photo(v, "CABBOT", how, tol)
bk = lambda v, how="solved picture, arm on its rest", tol=1.0: photo(v, "BLACK", how, tol)
sm = lambda v, how="section drawing", tol=1.0: drw(v, "SM5", how, tol)
up = lambda z: FH + z  # heights below are measured from the top face
CX, CY = photo(177.7, "A+B", "middle of 717 strobe dots", 0.3), photo(174.8, "A+B", "middle of 717 strobe dots", 0.3)
PX, PY = ac(375.6, "pivot screw in three solved pictures", 1.0), ac(88.5, "pivot screw in three solved pictures", 1.2)
WX, WY = photo(376.9, "A+C+CABTOP", "edge of the round well", 0.8), photo(88.8, "A+C+CABTOP", "edge of the round well", 0.8)
SILVER, BLACK = "#b9b8b0", "#141415"
circle = lambda r, n=48, x=0, y=0: [
    [round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)
]


def slot(l, w, x=0, y=0, n=10):
    r = w / 2
    a = l / 2 - r
    return [
        [round(x + a + r * math.sin(math.pi * i / n), 3), round(y - r * math.cos(math.pi * i / n), 3)] for i in range(n + 1)
    ] + [[round(x - a - r * math.sin(math.pi * i / n), 3), round(y + r * math.cos(math.pi * i / n), 3)] for i in range(n + 1)]


def teeth(n, low, high, sharp=False):
    """outline of a toothed or knurled round part"""
    step = 360 / n
    seq = ((low, 0), (high, 0.5)) if sharp else ((low, 0), (high, 0.18), (high, 0.68), (low, 0.86))
    return [
        [round(q * math.cos(math.radians(step * (k + a))), 3), round(q * math.sin(math.radians(step * (k + a))), 3)]
        for k in range(n)
        for q, a in seq
    ]


rect = lambda w, d, x=0, y=0: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
MX, MY = 226.5, 175.65
rel = lambda x, y: (round(x - MX, 3), round(y - MY, 3))

P.identity = dict(
    brand="Technics",
    model="SL-1200MK2",
    maker="Matsushita Electric Industrial Co., Ltd.",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="discontinued",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["silver SL-1200MK2", "black SL-1210MK2: cabinet, arm base, bracket and knobs black, printing white; same shapes"],
)
P.body(
    W,
    D,
    H,
    photo(31.0, "RIGHT+LEFT", "underside of the black base, 52.5 (+-0.7) below the top face", 2.0),
    corner_r=photo(1.5, "D+E", "corners of the cabinet are nearly sharp", 0.7),
    published=dict(
        width_mm=W,
        depth_mm=pub(360, "SUP", "36 cm, includes the hinge holders"),
        height_mm=pub(162, "SUP", "16.2 cm with the closed dust cover"),
        weight_kg=pub(12.5, "SUP", "11 kg in the first service manual for the USA"),
    ),
    measured=dict(
        cabinet_edge_h_mm=lr(15.3),
        overall_height_without_cover_mm=round(FH + 50.6, 1),
        cover_flat_top_above_top_face_mm=lr(60.0),
        dome_above_top_face_mm=lr(77.5, "end views and drawing: 76.6 to 79.8", 1.5),
    ),
    feet=dict(
        count=4,
        dia_mm=57.0,
        centres_mm=[dict(x=31.5, y=31.5), dict(x=421.5, y=31.5), dict(x=31.5, y=319.8), dict(x=421.5, y=319.8)],
        diameter_mm=57.0,
        shape="knurled black cup with a brass coloured ring on top and a felt pad below, it hangs on a thread and turns to level the unit",
    ),
    engine=dict(
        body_color="#1b1b1d",
        face_color=SILVER,
        top_color=SILVER,
        legend_color="#1a1a1a",
        legend_dim_color="#3a3a3a",
        top_roughness=0.45,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(part="cabinet", material="die-cast aluminium", finish="fine blasted, satin silver lacquer", color=SILVER, src="A"),
    dict(part="base", material="heavy rubber", finish="matt black", color="#1b1b1d", src="CABBOT"),
    dict(
        part="platter",
        material="die-cast aluminium, rubber damped",
        finish="turned bright edges, black strobe band with raised bright dots",
        color="#c3c3c3",
        src="E",
    ),
]
P.specs = dict(
    drive="direct drive, quartz lock",
    speeds="33 1/3 and 45 rpm",
    pitch_range_pct="+-8",
    starting_torque="1.5 kg cm",
    build_up_time_s=0.7,
    platter_mm=332,
    platter_weight_kg=2.0,
    tonearm="static balance, S-shaped, gimbal bearing",
    effective_length_mm=230,
    overhang_mm=15,
    offset_deg=22,
    arm_height_range_mm=6,
    stylus_pressure_g="0 to 2.5 direct reading",
    shell_weight_g=7.5,
    power_w="13.5 (100 V), 14 (120 V), 16 (110 to 240 V)",
    cable="fixed audio cable with RCA plugs and earth wire, fixed mains cable",
    weight_kg=12.5,
)
P.io = [
    dict(panel="below", what="fixed audio cable, 2 RCA plugs", count=1),
    dict(panel="below", what="earth wire with a fork", count=1),
    dict(panel="below", what="fixed mains cable", count=1),
]
P.check("platter: outer edge of the bright lip, median of 42 places in two solved pictures", 331.6, 332, "A+E", 0.6)
P.check(
    "pivot to spindle: published effective length less overhang",
    math.hypot(float(PX) - float(CX), float(PY) - float(CY)),
    215,
    "SM1",
    1.0,
)
for t, n, q in (("+6 %", 171, 1.06), ("+3.3 %", 176, 1.033), ("-3.3 %", 188, 0.967)):
    P.check(
        f"strobe row {t}: big dots (182) divided by the dots of that row ({n}), against the printed pitch",
        round(182 / n, 4),
        q,
        "A+B+PLATTER",
        0.6,
    )
P.check("height of the unit with the closed cover", 83.5 + 77.5, 162, "SUP", 1.0)

# ---- cabinet -------------------------------------------------------------------------------------------------------------
cut = lambda **k: dict(k, cut=True)
bx, by = rel(177.9, 174.4)
wx, wy = rel(376.9, 88.8)
ex, ey = rel(36.3, 34.8)
P.part(
    "cabinet",
    "Cabinet",
    "chassis",
    dict(w=W, d=D, h=lr(15.3, "silver edge seen from both ends")),
    dims=dict(
        corner_r=1.5,
        top_chamfer_run=photo(2.0, "A+E", "bright line round the top", 0.3),
        top_chamfer_rise=photo(1.7, "A+E", "bright line round the top", 0.5),
        platter_well_dia=ct(338.0, tol=1.4),
        platter_well_depth=sm(10.3),
        arm_well_dia=photo(121.7, "A+C+CABTOP", "edge in three pictures", 0.8),
        arm_well_depth=sm(9.8),
        adaptor_seat_dia=photo(41.0, "A+B+CABTOP", tol=0.6),
        power_hole_dia=ct(29.0, tol=0.8),
        button_hole_w=ae(45.1),
        button_hole_d=ae(33.3),
        key_hole_w=ae(49.3),
        key_hole_d=ae(8.1),
        pitch_hole_w=ad(29.7),
        pitch_hole_d=ad(124.2),
        light_hole_w=photo(26.6, "A+B", tol=0.3),
        light_hole_d=photo(13.7, "A+B", tol=0.3),
        hinge_notch_w=photo(61.5, "CABREAR+HREAR", "cut out of the rear edge", 2),
        hinge_notch_top_below_face=photo(5.0, "REAR+HREAR", tol=1.0),
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the silver rim",
        solids=[dict(inset=[[0, 0], [0, 13.6], [2.0, 15.3]], w=453, d=351.3, r=1.5)]
        + [
            cut(cyl=[338.0, 20], at=[bx, by, 5.0]),
            cut(cyl=[121.7, 20], at=[wx, wy, 5.5]),
            cut(cyl=[92.0, 30], at=[wx, wy, -5]),
            cut(cyl=[41.0, 20], at=[ex, ey, 5.3]),
        ]
        + [
            cut(cyl=[29.0, 30], at=[*rel(26.5, 278.6), -5]),
            cut(box=[45.1, 33.3, 30], r=0.6, at=[*rel(31.65, 323.9), -5]),
            cut(box=[49.3, 8.1, 30], r=0.5, at=[*rel(83.75, 336.4), -5]),
            cut(box=[29.7, 124.2, 30], r=0.3, at=[*rel(416.3, 244.3), -5]),
            cut(xy=slot(26.6, 13.7), h=30, at=[*rel(264.9, 332.4), -5]),
        ]
        + [cut(box=[61.5, 8.0, 10.3], at=[*rel(x, 1.0), -0.01]) for x in (87.0, 366.0)],
        c="photo",
        src="A+B+CABTOP",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="die-cast aluminium",
    colour=SILVER,
    finish="fine blasted satin silver; the chamfer round the top catches the light",
    detail=[
        "One casting: top face with a 2 mm chamfer, a straight silver edge 15.3 mm high, below it the black rubber base.",
        "The platter well and the tonearm well run into each other; two sharp points stand where they meet.",
        "The rear edge has two notches for the hinge holders.",
        "SL-1210MK2: matt black instead of silver.",
    ],
    refs=[
        ("CABTOP", "every opening from straight above"),
        ("A", "outline and openings, camera solved"),
        ("E", "front left corner with its chamfer"),
        ("RIGHT", "height of the silver edge"),
        ("CABREAR", "notch in the rear edge"),
    ],
    build=["Rounded box with the chamfer of the profile.", "Cut the wells and the openings."],
    unknown=["wall thickness (6 units in the section drawing, about 2.7 mm)", "ribs inside"],
)
CASE_SCREWS = (
    (21.0, 19.0),
    (111.0, 32.5),
    (299.0, 29.0),
    (372.0, 38.0),
    (433.0, 20.0),
    (61.0, 78.0),
    (27.0, 134.0),
    (25.5, 244.0),
    (322.0, 114.0),
    (411.0, 129.0),
    (425.0, 159.0),
    (372.5, 251.0),
    (18.0, 334.0),
    (126.0, 324.5),
    (299.0, 323.0),
    (376.0, 324.5),
    (433.0, 331.0),
)
RIM = [[16.0, 0], [9.0, 1.2], [4.2, 4.2], [1.6, 9.0], [0.9, 14.5], [0.6, 37.2]]
P.part(
    "base",
    "Base",
    "chassis",
    dict(
        w=photo(451.8, "RIGHT+LEFT", "0.6 behind the silver edge on every side", 1.0),
        d=photo(350.1, "RIGHT+LEFT", tol=1.0),
        h=lr(37.2, "from 52.5 to 15.3 below the top face"),
    ),
    dims=dict(
        bottom_edge_run=lr(15.4, "soft round lower edge", 2),
        bottom_edge_rise=lr(12.0, tol=2),
        rim_w=cb(25.0, "flat rim round the lower side", 3),
        floor_recess=est(11.0, "depth of the field inside the rim, only seen from straight below", 5),
        ring_dia_outer=cb(292.0, "raised ring round the motor"),
        ring_dia_inner=cb(270.0),
        inner_disc_dia=cb(150.0),
        arm_hole_dia=cb(90.0, "hole below the tonearm: 88 wide, 92 deep"),
        mains_hole_w=cb(39.0),
        mains_hole_d=cb(26.0),
    ),
    profile=dict(
        kind="solids",
        base="underside of the rim",
        solids=[
            dict(inset=RIM, w=453, d=351.3, r=6),
            cut(box=[404, 300, 11.0], r=8, at=[0, 0, -0.01]),
            dict(rz=[[135, 1.5], [146, 1.5], [147, 11.2], [134, 11.2], [135, 1.5]], at=[*rel(178.5, 174.5), 0]),
            dict(rz=[[0, 3.5], [74, 3.5], [75, 11.2], [0, 11.2]], at=[*rel(178.5, 174.5), 0]),
        ]
        + [
            dict(
                box=[60.0, 13.0, 9.0],
                turn=a,
                at=[*rel(178.5 + 104 * math.sin(math.radians(b)), 174.5 - 104 * math.cos(math.radians(b))), 2.2],
            )
            for a, b in ((0, 90), (90, 0), (90, 180), (45, 135), (-45, 45), (-45, 225))
        ]
        + [
            dict(box=[100.0, 11.0, 9.0], at=[*rel(375.0, 174.5), 2.2]),
            cut(cyl=[90.0, 60], at=[*rel(368.7, 94.0), -10]),
            cut(xy=slot(39.0, 26.0), h=60, at=[*rel(181.0, 62.0), -10]),
            cut(cyl=[52.0, 60], at=[*rel(178.5, 174.5), -10]),
        ]
        + [cut(cyl=[13.0, 7.5], at=[*rel(a, b), -5.0]) for a, b in CASE_SCREWS]
        + [cut(cyl=[338.0, 60], at=[bx, by, 32.0])],
        c="photo",
        src="CABBOT+RIGHT+LEFT",
        tol=2,
    ),
    look=dict(type="chassis"),
    material="heavy rubber",
    colour="#1b1b1d",
    finish="matt, fine grain",
    detail=[
        "A thick rubber tub under the casting with a soft round lower edge.",
        "Below: a flat rim, a raised ring round the motor with spokes, bosses with screws, an open hole under the tonearm, an oval hole for the mains cable.",
        "The die-cast motor cap and the die-cast bulge for the transformer look through it.",
    ],
    refs=[
        ("CABBOT", "the whole underside"),
        ("UNDER", "underside with feet and cables"),
        ("RIGHT", "end with the round lower edge"),
        ("LEFT", "the same from the other end"),
        ("SM5", "section"),
        ("SUP2", "bottom drawing"),
    ],
    build=["Rounded box with the soft lower edge.", "Cut the field, add ring, disc and spokes, cut the holes."],
    unknown=["depth of the field and height of the ribs"],
)
P.part(
    "foot_cup",
    "Seat of the foot",
    "chassis",
    dict(dia=cb(56.0), h=est(15.0, "its upper end is hidden in the base", 3)),
    dims=dict(
        stands_below_base=photo(
            10.5,
            "REAR+RIGHT+LEFT",
            "its lower edge touches the brass ring of the foot when that is screwed in; the section drawing shows about 5",
            1.5,
        ),
        wall=cb(3.4),
        thread_plate_dia=cb(12.5, "bright washer in its middle"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[24.6, 0], [27.6, 0], [28.0, 0.6], [28.0, 15], [0, 15], [0, 7.0], [24.6, 7.0], [24.6, 0]]),
            dict(cyl=[12.5, 0.6], at=[0, 0, 6.45], colour="#b9b7ae", metal=True),
        ],
        c="photo",
        src="CABBOT",
        tol=1.5,
    ),
    look=dict(type="foot"),
    material="heavy rubber",
    colour="#1b1b1d",
    finish="matt",
    refs=[("CABBOT", "four round seats with a threaded bush"), ("RIGHT", "seen above the brass ring"), ("SM5", "section")],
    build=["Cup open below, the foot dips into it."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        dia=photo(57.0, "RIGHT+LEFT", "fitted in both end views", 2.0),
        h=lr(19.9, "from the desk to the top of the brass ring", 1.5),
    ),
    dims=dict(
        knurl_z0=lr(3.0, tol=1.0),
        knurl_z1=lr(17.8, tol=1.0),
        ring_h=lr(1.6, tol=0.4),
        pad_dia=photo(52.0, "FEET2", "felt against the cup", 1.5),
        neck_dia=photo(15.5, "FEET", "collar against the cup", 1.0),
        neck_h=photo(5.0, "FEET", "collar over the dish, picture angle taken out", 1),
        stud_rows=photo(7, "HREAR+FEET", "counted"),
        stud_count=photo(
            78, "FEET", "strongest period round the front edge; 70 in a closer picture, where the near side looks larger", 6
        ),
        thread_dia=est(6.0, "M6 by its looks", 0.5),
        thread_len=photo(15.0, "FEET", "picture angle taken out", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[52.0, 1.6], colour="#0b0b0b"),
            dict(rz=[[0, 0.6], [26.8, 0.6], [27.4, 3.0], [28.05, 3.2], [28.05, 17.7], [27.8, 18.0], [27.8, 18.3], [0, 18.3]]),
            dict(
                rz=[[24.8, 18.2], [28.2, 18.2], [28.2, 19.6], [27.8, 19.9], [24.8, 19.9], [24.8, 18.2]],
                colour="#b6a477",
                metal=True,
            ),
            dict(rz=[[0, 18.0], [24.8, 18.0], [24.6, 19.4], [14.0, 18.6], [8.0, 20.2], [7.75, 20.8], [7.75, 25.0], [0, 25.0]]),
            dict(cyl=[6.0, 15.0], at=[0, 0, 25.0], colour="#a89a5e", metal=True),
        ]
        + [dict(xy=teeth(78, 28.0, 28.6), h=1.5, at=[0, 0, round(3.2 + 2.08 * k, 2)]) for k in range(7)],
        c="photo",
        src="FEET+RIGHT",
        tol=1,
    ),
    look=dict(type="foot"),
    material="rubber cup with a spring inside, brass coloured ring, steel thread",
    colour="#161617",
    finish="square knurl, matt",
    detail=[
        "Seven rows of small square studs round the side, 78 in a row.",
        "Brass coloured ring on the upper edge, a soft dished disc inside it, a collar and a thread in the middle.",
        "Felt pad below.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("FEET", "four original feet"),
        ("FEET2", "pads"),
        ("RIGHT", "two feet under the unit"),
        ("HREAR", "knurl and brass ring"),
        ("SM5", "section with its spring"),
    ],
    build=[
        "Revolve the profile.",
        "Square knurl on the side: 7 rows of 78 studs, 2.1 mm apart in height, 2.3 mm round the side.",
    ],
    unknown=["the spring inside is only known from the section drawing"],
)
P.part(
    "motor_cap",
    "Motor cap below",
    "other",
    dict(dia=cb(47.0), h=sm(12.0, "how deep the casting hangs down", 2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [21.5, 0], [23.0, 1.2], [23.5, 12], [0, 12]])]
        + [
            dict(cyl=[6.5, 9], at=[round(23.0 * math.sin(math.radians(a)), 2), round(-23.0 * math.cos(math.radians(a)), 2), 2.0])
            for a in (0, 122, 238)
        ],
        c="photo",
        src="CABBOT",
        tol=2,
    ),
    look=dict(type="other"),
    material="die-cast aluminium",
    colour="#c9c6b4",
    finish="rough casting",
    refs=[("CABBOT", "round cap with three small bosses"), ("SM5", "section"), ("UNDER", "light disc in the middle")],
    build=["Cylinder with a soft lower edge and three bosses."],
)
P.part(
    "transformer_bulge",
    "Transformer bulge below",
    "other",
    dict(w=cb(116.0), d=cb(117.0), h=est(14.0, "depth is not visible from straight below", 6)),
    dims=dict(inner_w=cb(68.0), inner_d=cb(68.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-3.5, -57.5],
                    [21.5, -47.0],
                    [57.5, -11.0],
                    [46.5, 36.0],
                    [9.5, 58.0],
                    [-36.5, 38.5],
                    [-58.0, 16.5],
                    [-40.5, -26.0],
                ],
                h=14.0,
                at=[0, 0, 3.0],
            ),
            dict(xy=[[-19.0, -31.0], [28.5, -8.0], [3.5, 35.0], [-43.0, 7.0]], h=6.0),
        ],
        c="photo",
        src="CABBOT",
        tol=3,
    ),
    look=dict(type="other"),
    material="die-cast aluminium",
    colour="#c9c6b4",
    finish="rough casting",
    refs=[("CABBOT", "eight-sided light bulge with a square step"), ("UNDER", "the same with the unit on its side")],
    build=["Eight-sided plate with a square step on it."],
    unknown=["its depth"],
)
P.part(
    "bottom_screw",
    "Bottom screw with washer",
    "screw",
    dict(dia=cb(15.5, "washer", 1.5), h=photo(2.6, "SCREWS", "washer and head", 0.6)),
    dims=dict(
        head_dia=photo(6.0, "CABBOT", "against the washer", 0.8),
        thread_dia=pub(3, "SM15", "XTN3+25BFZ and XTN3+40BFZ"),
        thread_len=pub(25, "SM15", "XTN3+25BFZ"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[15.5, 0.8]),
            dict(cyl=[6.0, 1.8], bevel=0.5, at=[0, 0, 0.8]),
            cut(box=[3.4, 0.8, 1.0], at=[0, 0, 1.7]),
            cut(box=[0.8, 3.4, 1.0], at=[0, 0, 1.7]),
        ],
        c="photo",
        src="CABBOT",
        tol=0.8,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#7d6f5c",
    finish="dull, often rusty",
    refs=[("CABBOT", "ring of screws with big washers"), ("SCREWS", "loose screws and washers"), ("SM15", "sizes")],
    build=["Pan head with a cross recess on a wide washer."],
)
P.part(
    "case_screw",
    "Bottom screw",
    "screw",
    dict(dia=cb(6.0, tol=1), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(seat_dia=cb(13.0, "round seat in the rubber", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 1.8], bevel=0.5),
            cut(box=[3.4, 0.8, 1.0], at=[0, 0, 0.9]),
            cut(box=[0.8, 3.4, 1.0], at=[0, 0, 0.9]),
        ],
        c="photo",
        src="CABBOT",
        tol=0.8,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2b2b2c",
    finish="black",
    refs=[("CABBOT", "screws round the rim"), ("SM15", "sizes")],
    build=["Pan head with a cross recess in a round seat."],
)
P.part(
    "hinge_support",
    "Steel plate behind the hinge",
    "plate",
    dict(w=cb(53.5), d=cb(12.5), h=est(1.6, "usual sheet", 0.5)),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#2a2522",
    finish="black, two screws",
    refs=[("CABBOT", "two plates in the rear rim"), ("SM15", "hinge supporters")],
    build=["Flat plate in a slot of the rear rim."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "hinge_recess",
    "Hinge recess plate",
    "plate",
    dict(
        w=photo(59.0, "CABREAR+REAR", "black steel plate in the recess", 2),
        hgt=photo(29.0, "CABREAR+REAR", tol=1.5),
        protrude=est(1.0, "it lies in the recess", 0.8),
    ),
    dims=dict(
        slot_w=photo(4.0, "CABREAR", tol=0.6), slot_h=photo(7.0, "CABREAR", tol=0.8), slot_pitch=photo(43.0, "CABREAR", tol=3)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rect(59, 29), holes=[rect(3.6, 6.6, x, 1.0) for x in (-21.5, 21.5)], h=1.0)],
        c="photo",
        src="CABREAR",
        tol=1.5,
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#111112",
    finish="black paint",
    refs=[("CABREAR", "plate with two slots, holder taken off"), ("HREAR", "its edge beside the holder")],
    build=["Sheet with two upright slots."],
)
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(
        w=photo(56.0, "REAR+REDREAR", "over the rear plate; 48 over the raised part", 2),
        hgt=photo(28.0, "REAR+HREAR", tol=1.5),
        protrude=bk(12.7, "rear face behind the cabinet edge in the picture from above", 1.5),
    ),
    dims=dict(
        raised_w=photo(46.0, "REDREAR", tol=2),
        socket_w=photo(20.0, "HREAR+REDREAR", "raised middle part that takes the arm of the cover", 2),
        screw_pitch=photo(37.0, "REAR+REDREAR", tol=2),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        solids=[
            dict(box=[56.0, 26.0, 4.0], r=1.0),
            dict(pts=[[-23.0, 4.0], [23.0, 4.0], [22.0, 10.0], [-22.0, 10.0]], d=28.0, axis=[0, 0, 1]),
            dict(box=[20.0, 28.0, 4.0], at=[0, 0, 8.7], bevel=0.8),
            cut(box=[14.0, 22.0, 7.0], at=[0, -5.0, 3.5]),
        ]
        + [cut(cyl=[8.5, 6], at=[x, 1.0, 5.5]) for x in (-18.5, 18.5)],
        c="photo",
        src="REAR+HREAR",
        tol=1.5,
    ),
    look=dict(type="hinge"),
    material="moulded plastic",
    colour="#19191a",
    finish="leather-like grain, matt",
    detail=[
        "Three steps: a flat plate, a grained block and a raised middle part with sloped flanks, open at the top.",
        "The flat steel arm of the cover drops into the middle part.",
    ],
    refs=[
        ("HREAR", "close-up"),
        ("REAR", "straight from behind"),
        ("REDREAR", "both holders"),
        ("BLACK", "how far it stands out"),
        ("SM15", "case hinge SFUM170-07"),
    ],
    build=["Plate, block and middle part from the solids.", "Cut the socket from above and two screw seats."],
    unknown=["depth of the socket"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=photo(6.0, "HREAR", "against the holder", 0.8), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#8b8b8d",
    finish="bright or black",
    refs=[("HREAR", "cross recess in a round seat"), ("REAR", "two per holder")],
    build=["Pan head with a cross recess."],
)
P.part(
    "serial_plate",
    "Serial number plate",
    "plate",
    dict(w=photo(47.4, "REAR", tol=1.5), hgt=photo(12.5, "REAR+HREAR", tol=1.0), protrude=est(0.3, "thin foil", 0.2)),
    look=dict(type="plate"),
    material="aluminium foil",
    colour="#c9bfae",
    finish="satin, stamped digits",
    refs=[("REAR", "model code and serial number"), ("HREAR", "other type with SER NO")],
    build=["Thin plate with round corners; leave the digits out."],
)
P.part(
    "name_plate",
    "Name plate",
    "plate",
    dict(w=photo(89.7, "REAR", tol=2), hgt=photo(20.0, "REAR", tol=1.5), protrude=est(0.3, "thin foil", 0.2)),
    look=dict(type="plate"),
    material="foil",
    colour="#1a1a1b",
    finish="black with silver printing",
    printed=[
        "MODEL SL-1200MK2",
        "DIRECT DRIVE TURNTABLE SYSTEM",
        "POWER SOURCE line in a frame",
        "Matsushita Electric Industrial Co., Ltd.  Made in Japan",
    ],
    refs=[("REAR", "120 V model"), ("HPLATE", "100 V model"), ("REDREAR", "110 to 240 V model")],
    build=["Thin plate, text from the prints of the rear."],
)
P.part(
    "caution_label",
    "Caution label (120 V model)",
    "plate",
    dict(w=photo(56.4, "REAR", tol=1.5), hgt=photo(20.9, "REAR", tol=1.5), protrude=est(0.3, "thin foil", 0.2)),
    look=dict(type="plate"),
    material="foil",
    colour="#d9d9d6",
    finish="white with black printing",
    printed=[
        "CAUTION, RISK OF ELECTRIC SHOCK, DO NOT OPEN",
        "ATTENTION, RISQUE DE CHOC ELECTRIQUE, NE PAS OUVRIR",
        "two warning triangles",
    ],
    refs=[("REAR", "straight from behind"), ("SUP2", "rear drawing")],
    build=["Thin plate; only on units for the USA and Canada."],
)
P.part(
    "audio_cable",
    "Fixed audio cable with two RCA plugs",
    "cable",
    dict(dia=photo(4.5, "UNDER", "one core beside the plugs", 0.8), length=est(1500, "the manual does not give it", 400)),
    dims=dict(plug_len=photo(36, "UNDER", tol=4), plug_dia=photo(10.0, "UNDER", tol=1.5)),
    profile=dict(
        kind="solids",
        base="desk; the point is where it leaves the base",
        solids=[
            dict(path=[[0, 0, 33], [0, -8, 22], [-3, -40, 8], [-8, -92, 2.6], [-20, -122, 2.4], [-140, -128, 2.4]], dia=4.5),
            dict(path=[[4.6, 0, 33], [4.6, -8, 22], [2, -42, 8], [-3, -96, 2.6], [-20, -127, 2.4], [-140, -133, 2.4]], dia=4.5),
        ]
        + [
            dict(
                rz=[[0, 0], [2.6, 0], [3.2, 9], [4.4, 12], [5.0, 20], [5.0, 31], [0, 31]],
                at=[-140, y, 5.0],
                axis=[-1, 0, 0],
                colour=c,
            )
            for y, c in ((-126.5, "#c4262c"), (-138.0, "#e8dcc4"))
        ]
        + [dict(cyl=[3.2, 9.0], at=[-171, y, 5.0], axis=[-1, 0, 0], colour="#bdbdbf", metal=True) for y in (-126.5, -138.0)],
        c="photo",
        src="UNDER+REDREAR",
        tol=4,
    ),
    look=dict(type="cable"),
    material="black twin cable, red and white grips",
    colour="#141415",
    finish="satin",
    detail=[
        "It leaves the base through the open hole under the tonearm, held by a clamp.",
        "The earth wire comes out beside it.",
    ],
    refs=[("UNDER", "both plugs, white one yellowed"), ("REDREAR", "coil behind the unit"), ("CABLES", "other plugs")],
    build=["Two round cores side by side, lay them behind the unit."],
    unknown=["length"],
)
P.part(
    "earth_wire",
    "Earth wire with fork",
    "cable",
    dict(dia=photo(2.0, "UNDER", tol=0.5), length=est(1500, "the manual does not give it", 400)),
    dims=dict(fork_w=photo(7.0, "UNDER", tol=1.5)),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(path=[[0, 0, 33], [2, -10, 20], [10, -60, 4], [20, -104, 1.2], [60, -122, 1.2]], dia=2.0),
            dict(box=[9.0, 2.0, 0.8], at=[66.0, -120.0, 0.8], colour="#b9b9bb", metal=True),
            dict(box=[9.0, 2.0, 0.8], at=[66.0, -124.6, 0.8], colour="#b9b9bb", metal=True),
            dict(box=[5.0, 6.6, 0.8], at=[62.0, -122.3, 0.8], colour="#b9b9bb", metal=True),
        ],
        c="photo",
        src="UNDER",
        tol=4,
    ),
    look=dict(type="cable"),
    material="black wire, plated fork",
    colour="#141415",
    finish="satin",
    refs=[("UNDER", "thin wire with its fork"), ("CABLES", "fork close up"), ("SM15", "ground wire SFEL028-01E")],
    build=["Thin wire with an open fork at its end."],
)
P.part(
    "mains_cable",
    "Fixed mains cable",
    "cable",
    dict(
        w=photo(7.0, "UNDER", "flat twin cable", 1.0),
        h=photo(4.0, "UNDER", tol=0.8),
        length=est(2000, "the manual does not give it", 500),
    ),
    dims=dict(plug_w=photo(26.0, "UNDER", "flat plug with two blades, 100 and 120 V models", 3)),
    profile=dict(
        kind="solids",
        base="desk",
        solids=[
            dict(path=[[0, 0, 33], [0, -10, 20], [-10, -40, 5], [-30, -84, 2.4], [-50, -94, 2.4], [-104, -96, 2.4]], dia=4.0),
            dict(path=[[3, 0, 33], [3, -10, 20], [-7, -42, 5], [-28, -87, 2.4], [-50, -97, 2.4], [-104, -99, 2.4]], dia=4.0),
            dict(box=[24.0, 14.0, 11.0], r=2, bevel=1.5, at=[-114.0, -97.5, 0.2]),
            dict(box=[14.0, 26.0, 11.0], r=2, bevel=1.5, at=[-121.0, -97.5, 0.2]),
            dict(box=[16.0, 1.5, 6.3], at=[-136.0, -91.2, 2.6], colour="#b9b7ae", metal=True),
            dict(box=[16.0, 1.5, 6.3], at=[-136.0, -103.8, 2.6], colour="#b9b7ae", metal=True),
        ],
        c="photo",
        src="UNDER",
        tol=4,
    ),
    look=dict(type="cable"),
    material="black twin cable",
    colour="#141415",
    finish="satin",
    refs=[
        ("UNDER", "plug with two flat blades"),
        ("REAR", "where it comes out below"),
        ("REDREAR", "other plug on the export model"),
    ],
    build=["Two round cores side by side with a flat plug; the plug depends on the country."],
    unknown=["length"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
CONE = lambda r: 7.65 - (r - 152.69) * 0.627 + 6.3
ROWS = [
    (152.69, 171, -0.12, 2.1, 1.6),
    (155.49, 176, 0.64, 2.1, 1.6),
    (158.78, 182, 0.505, 3.5, 3.0),
    (162.03, 188, 0.363, 2.1, 1.6),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=pub(332, "SM1", "33.2 cm"),
        h=photo(16.5, "A+E+SM5", "from 6.3 below to 10.2 above the top face; the part in the well is from the drawing", 0.8),
    ),
    dims=dict(
        cone_angle_deg=photo(32.1, "A+B+E", "heights and radii of the four rows", 0.8),
        cone_top_dia=ae(301.2, "edge between the black band and the bright shoulder", 0.5),
        cone_bottom_dia=ae(328.0, "edge between the black band and the bright lip", 0.6),
        top_dia=sm(297.6, "where the shoulder ends, scaled on the platter", 2),
        top_above_face=er(10.2, tol=0.7),
        dot_rows=4,
        dot_small_dia_top=ae(1.6, tol=0.2),
        dot_big_dia_top=ae(3.0, tol=0.2),
        dot_rise=ae(0.6, "shadow and bright side of the studs", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="6.3 below the top face, in the well",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [165.6, 0],
                    [166.0, 0.4],
                    [166.0, 6.5],
                    [164.0, 7.2],
                    [163.95, 6.86],
                    [150.6, 15.22],
                    [150.55, 15.4],
                    [148.8, 16.5],
                    [0, 16.5],
                ]
            ),
            dict(rz=[[150.6, 14.9], [163.9, 6.5], [163.9, 6.95], [150.6, 15.28], [150.6, 14.9]], colour="#101011"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.6, lean_deg=32)
            for r, n, ph, b, t in ROWS
        ],
        c="photo",
        src="A+B+E",
        tol=0.4,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcda"),
    material="die-cast aluminium",
    colour="#c3c3c3",
    finish="bright turned lip and shoulder; the 32 degree cone between them is black with raised bright dots",
    detail=[
        "Four rows of studs, counted from the spindle: 171 small, 176 small, 182 big, 188 small.",
        "The rows stand still at +6, +3.3, 0 and -3.3 % (printed beside the power knob, top to bottom = inside to outside).",
        "The studs have turned bright tops, the black sinks between them.",
        "first_deg counts from the rear edge, clockwise seen from above.",
        "Without the mat: flat grey-black top with two lift holes left and right of the middle.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("E", "studs, lip and shoulder close up"),
        ("A", "all four rows, camera solved"),
        ("LIGHT", "studs and lip from the side"),
        ("HPLATTER", "top without its mat"),
        ("PLATTER", "loose platter"),
        ("SM5", "section"),
        ("SM1", "die-cast aluminium, 332 mm, 2 kg"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 717 studs from dots."],
    unknown=["underside: rubber damped, ring magnet in its middle (see the section drawing)"],
)
GROOVES = (
    118.1,
    97.1,
    84.7,
    73.5,
    63.4,
    55.1,
    47.5,
    41.8,
    37.0,
    33.2,
    30.0,
    26.8,
    23.9,
    21.2,
    19.0,
    16.7,
    14.6,
    12.6,
)  # mean of four directions in the solved picture BLACK
P.part(
    "platter_mat",
    "Rubber mat",
    "other",
    dict(dia=photo(290.0, "BLACK+SM5", "edge in the solved picture and in the drawing", 2), h=sm(3.5, "from 10.2 to 13.7", 0.6)),
    dims=dict(
        hole_dia=est(7.4, "fits the spindle", 0.3),
        groove_count=photo(18, "BLACK", "fine dark rings counted in four directions from r 12.6 to 118.1", 1),
        groove_first_r=photo(118.1, "BLACK", "outermost ring, mean of four directions", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[3.7, 0], [145.0, 0], [145.0, 2.9], [144.4, 3.5]]
                + [q for a in GROOVES for q in ([a + 0.5, 3.5], [a, 3.0], [a - 0.5, 3.5])]
                + [[3.7, 3.5], [3.7, 0]]
            )
        ],
        c="photo",
        src="BLACK",
        tol=1,
    ),
    look=dict(type="platter"),
    material="rubber",
    colour="#262524",
    finish="matt, fine rings that come closer together toward the middle",
    detail=["Many units carry a felt slip mat instead, 1.5 mm thick."],
    refs=[("BLACK", "mat with its rings"), ("SM5", "thickness"), ("SM3", "from straight above"), ("SM15", "mat SFTG172-01")],
    build=[
        "Flat disc with 18 fine rings cut in.",
        "Radii: 118.1, 97.1, 84.7, 73.5, 63.4, 55.1, 47.5, 41.8, 37.0, 33.2, 30.0, 26.8, 23.9, 21.2, 19.0, 16.7, 14.6, 12.6.",
    ],
    unknown=["width and depth of the rings (0.5 and 0.5 are estimates)", "underside"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=sm(7.1, "16 units wide; the standard hole is 7.24", 0.3), h=sm(9.0, "20 units above the mat", 1)),
    profile=dict(
        kind="revolve",
        base="top of the mat",
        rz=[[0, 0], [3.55, 0], [3.55, 6.0], [3.1, 7.6], [2.0, 8.6], [0, 9.0]],
        c="drw",
        src="SM5",
        tol=0.6,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfcfd0",
    finish="polished, round top",
    refs=[("E", "bright spindle in a record"), ("SM5", "section"), ("HPLATTER", "from above")],
    build=["Revolve the profile."],
)

# ---- power, start, speed -------------------------------------------------------------------------------------------------
P.part(
    "power_sleeve",
    "Power knob, silver sleeve",
    "knob",
    dict(dia=ae(30.0, "base circle in two solved pictures", 0.4), h=ae(15.6, tol=0.6)),
    dims=dict(
        window_from_deg=est(35, "red window toward the platter", 12), window_to_deg=est(100, "red window toward the platter", 12)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [15.0, 0], [15.0, 14.6], [14.3, 15.6], [0, 15.6]]),
            cut(
                xy=[[0, 0]]
                + [
                    [round(17 * math.sin(math.radians(a)), 3), round(-17 * math.cos(math.radians(a)), 3)]
                    for a in range(35, 101, 5)
                ],
                h=12.2,
                at=[0, 0, 0.8],
            ),
        ],
        c="photo",
        src="A+E",
        tol=0.5,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="aluminium",
    colour="#b9b9ba",
    finish="satin turned, vertical soft reflections",
    refs=[("E", "sleeve close up"), ("A", "from above"), ("STUDIO", "studio photo"), ("HLEFT", "from above")],
    build=["Cylinder with a small bevel at the top.", "Cut the window for the lamp on the side of the platter."],
)
P.part(
    "power_cap",
    "Power knob, cap",
    "knob",
    dict(dia=ae(28.5, tol=0.4), h=ae(2.9, "from 15.6 to 18.5 above the top face", 0.4)),
    dims=dict(
        face_dia=ae(25.4, tol=0.4),
        knurl_rows=photo(3, "E", "rows of small diamonds"),
        knurl_count=photo(
            94,
            "A+E",
            "strongest period round the edge in two solved pictures: 94 and 95; the loose cap in KNOB is another version with 48 long teeth",
            2,
        ),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[27.7, 2.2])]
        + [dict(xy=teeth(94, 13.8, 14.25, True), h=0.6, at=[0, 0, z]) for z in (0.05, 0.77, 1.49)]
        + [dict(rz=[[0, 2.1], [14.0, 2.1], [12.7, 2.9], [0, 2.85]])],
        c="photo",
        src="A+E",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#161617",
    finish="satin black, diamond knurl round the edge, white printing",
    printed=["off", "on", "power", "arc with an arrow head at each end and a small mark in its middle"],
    motion=dict(kind="rotate", axis="z", range_deg=est(45, "half of the printed arc", 20)),
    refs=[("KNOB", "loose cap straight from above"), ("E", "printing and knurl"), ("A", "from above")],
    build=["Disc with a bevel and three rows of small diamonds on its side.", "Printing lies on it: prints with level 18.5."],
)
P.part(
    "strobe_lamp",
    "Strobe lamp window",
    "lamp",
    dict(w=ae(10.5, "chord of the window", 1.5), d=ae(10.5, tol=1.5), h=ae(12.2, "from just above the top face to the cap", 1.0)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(
                xy=[
                    [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
                    for r, seq in ((14.9, range(36, 100, 4)), (13.0, range(96, 35, -4)))
                    for a in seq
                ],
                h=12.0,
                at=[0, 0, 0.9],
                colour="#ff3b52",
                glow=1.0,
            )
        ],
        c="photo",
        src="A+E",
        tol=1,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff3b52", where="glows through the side of the sleeve onto the dots; also the pilot lamp"),
    material="red clear plastic",
    colour="#ff3b52",
    finish="gloss",
    refs=[("A", "glow from above"), ("E", "window at the side"), ("SM3", "strobe illuminator and pilot lamp")],
    build=["Curved red window in the sleeve."],
    unknown=["exact start and end of the window round the sleeve"],
)
P.part(
    "start_frame",
    "Frame of the start/stop button",
    "bezel",
    dict(w=ae(45.1), d=ae(33.3), h=est(4.0, "depth of the black frame", 1.5)),
    dims=dict(wall=ae(1.0, tol=0.3)),
    profile=dict(
        kind="solids",
        base="3.6 below the top face",
        solids=[dict(xy=rect(45.1, 33.3), holes=[rect(42.9, 31.1)], h=3.8), dict(box=[43.4, 31.6, 0.8])],
        c="photo",
        src="A+E",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black",
    refs=[("E", "black frame"), ("A", "from above"), ("CABTOP", "opening with the frame out")],
    build=["Thin frame flush with the top face, floor below the button."],
    unknown=["depth"],
)
P.part(
    "start_cap",
    "Start/stop button",
    "button",
    dict(w=ae(39.3, "upper edges; the side flares a little", 0.4), d=ae(29.2, tol=0.4), h=ae(2.6, "top above the top face", 0.4)),
    dims=dict(side_below_face=est(2.0, "it goes down into the frame", 0.8), edge=ae(0.8, "bright bevel at the right", 0.3)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(inset=[[-0.6, -2.0], [-0.5, 1.8], [0.3, 2.6]], w=39.3, d=29.2, r=0.4)],
        c="photo",
        src="A+E",
        tol=0.4,
    ),
    look=dict(type="button", style="metal_top"),
    material="aluminium cap",
    colour="#b4b4b4",
    finish="brushed left to right, bright bevel",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.5)),
    printed=["start . stop, slanted letters, engraved black"],
    refs=[("E", "close up"), ("A", "from above"), ("HBTN", "brushed metal and gap"), ("SWITCH", "the switch below it")],
    build=["Rounded plate with a small bevel, brushed."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=ae(49.3), d=ae(8.1), h=est(4.0, "depth of the black frame", 1.5)),
    dims=dict(wall=ae(0.7, tol=0.3)),
    profile=dict(
        kind="solids",
        base="3.6 below the top face",
        solids=[dict(xy=rect(49.3, 8.1), holes=[rect(47.9, 6.9)], h=3.7), dict(box=[48.0, 7.2, 0.8]), dict(box=[1.6, 7.0, 2.8])],
        c="photo",
        src="A+E",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black",
    refs=[("E", "frame with a gap between the keys"), ("A", "from above"), ("CABTOP", "opening")],
    build=["Thin frame, floor below the keys, dark gap between them."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=ae(21.3), d=ae(6.1), h=ae(2.5, "corners in two pictures", 0.4)),
    dims=dict(window_w=ae(4.1), window_d=ae(1.8), window_x=ae(7.35, "middle of the window from the middle of the key")),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(inset=[[-0.15, -2.0], [-0.1, 1.9], [0.4, 2.5]], w=21.3, d=6.1, r=0.3),
            dict(box=[4.1, 1.8, 0.12], at=[7.35, 0, 2.42], colour="#ff2a4d", glow=1.0),
        ],
        c="photo",
        src="A+E",
        tol=0.4,
    ),
    look=dict(type="button", style="slim"),
    material="plastic, silver",
    colour="#b4b4b4",
    finish="satin silver, bright front bevel, engraved black digits",
    light=dict(colour="#ff2a4d", where="small window at the right end; dark brown when off"),
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.5)),
    refs=[("E", "both keys close up"), ("A", "from above"), ("SM15", "knobs SFKT015-01E and -02E")],
    build=["Slim key with a small bevel, lit window at the right end."],
)

# ---- stylus light, adaptor -----------------------------------------------------------------------------------------------
LX = lambda v: photo(v, "A+B", "two solved pictures", 0.4)
P.part(
    "light_plate",
    "Plate of the stylus light",
    "plate",
    dict(w=LX(26.4), d=LX(13.5), h=est(2.0, "usual insert", 0.8)),
    dims=dict(post_hole_dia=LX(11.6), pit_dia=LX(10.4), pit_depth=est(5.0, "dark pit round the pin", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=slot(26.4, 13.5), holes=[circle(5.8, 36, -6.95, 0), circle(5.2, 36, 6.6, 0)], h=2.0),
            dict(cyl=[12.6, 0.5], at=[-6.95, 0, -4.0], colour="#111112"),
            dict(cyl=[11.4, 0.5], at=[6.6, 0, -3.5], colour="#4a4a4b"),
        ],
        c="photo",
        src="A+B+LIGHT",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="metal insert",
    colour="#a8a8a6",
    finish="satin silver, thin black gap round it, bright inner edge",
    refs=[("LIGHT", "plate, post and pin"), ("A", "from above"), ("CABTOP", "the two holes")],
    build=["Slot-shaped plate level with the top face, two round holes."],
)
P.part(
    "stylus_light",
    "Stylus light",
    "light",
    dict(dia=LX(10.4), h=photo(28.3, "A+B", "raised", 1.0)),
    dims=dict(slit=est(4.0, "the lamp looks out at the platter side", 2)),
    profile=dict(
        kind="solids",
        base="top face; the shaft goes on below it",
        solids=[
            dict(rz=[[0, -8.0], [5.2, -8.0], [5.2, 28.2], [4.9, 28.5], [0, 28.5]]),
            dict(box=[1.0, 3.0, 5.0], at=[-4.75, -1.6, 21.5], turn=20, colour="#fff2cf", glow=1.0),
        ],
        c="photo",
        src="A+B+LIGHT",
        tol=0.6,
    ),
    look=dict(type="stylus_light"),
    light=dict(colour="#fff2cf", where="small opening near the top, toward the record"),
    material="aluminium tube",
    colour="#bdbdbd",
    finish="turned: fine grooves all round, star reflection on the flat top",
    motion=dict(kind="lift", axis="z", travel_mm=est(28.0, "it sinks level with the plate", 2)),
    refs=[
        ("LIGHT", "close-up"),
        ("A", "from above"),
        ("B", "from the front"),
        ("LAMP", "the whole unit out of the case"),
        ("HLIGHT", "from above"),
    ],
    build=["Turned tube with a flat top, fine horizontal grooves."],
    unknown=["the opening of the lamp faces away in every picture"],
)
P.part(
    "light_pin",
    "Release pin of the stylus light",
    "button",
    dict(dia=LX(4.2), h=photo(6.0, "LIGHT", "against the post", 1.0)),
    profile=dict(
        kind="revolve",
        base="floor of the pit; its top lies level with the top face",
        rz=[[0, 0], [2.1, 0], [2.1, 5.5], [1.6, 6.0], [0, 6.0]],
        c="photo",
        src="LIGHT",
        tol=0.5,
    ),
    look=dict(type="button", style="round"),
    material="metal",
    colour="#c9c9c9",
    finish="bright, bevelled top",
    motion=dict(kind="press", axis="z", travel_mm=est(2.0, "usual catch", 1)),
    refs=[("LIGHT", "pin in its pit"), ("A", "from above"), ("SM3", "stylus illuminator switch")],
    build=["Small pin with a bevel in the round pit."],
)
P.part(
    "ep_adaptor",
    "45 rpm adaptor",
    "other",
    dict(
        dia=photo(39.2, "BLACK+A", "in its seat, black gap 0.8 wide", 0.8), h=est(5.0, "usual adaptor; only its top is seen", 1.5)
    ),
    dims=dict(hole_dia=bk(7.3, tol=0.6), top_below_face=est(0.3, "level with the top face", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.65, 0], [19.0, 0], [19.6, 0.6], [19.6, 4.2], [19.0, 4.8], [5.2, 5.0], [3.65, 4.4], [3.65, 0]])],
        c="photo",
        src="BLACK",
        tol=0.8,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#c6c6c6",
    finish="turned, star reflection",
    refs=[("BLACK", "in its seat"), ("A", "from above"), ("SM15", "accessory SFWE010"), ("SM3", "named there")],
    build=["Flat turned disc with a hole."],
    unknown=["height and underside"],
)

# ---- pitch slider --------------------------------------------------------------------------------------------------------
P.part(
    "pitch_plate",
    "Pitch slider plate",
    "plate",
    dict(w=ad(29.5), d=ad(124.0), h=est(1.6, "thickness of the sunk plate", 0.6)),
    dims=dict(
        scale_w=ad(9.9, "level strip at the left with the scale"),
        trough_w=ad(19.6),
        trough_below_face=ad(2.0, "slot end and lower edges", 0.6),
        slot_x_from_left=ad(20.0, tol=0.4),
        slot_w=ad(2.0, tol=0.3),
        slot_len=ad(112.0, tol=1.0),
    ),
    profile=dict(
        kind="solids",
        base="3.0 below the top face",
        solids=[
            dict(xy=rect(29.5, 124.0), holes=[slot(112.0, 2.0) and [[5.25 + b, a] for a, b in slot(112.0, 2.0)]], h=1.0),
            dict(box=[9.9, 124.0, 2.9], at=[-9.8, 0, 0]),
            dict(box=[0.8, 124.0, 2.6], at=[14.35, 0, 0]),
            dict(box=[19.6, 0.8, 2.6], at=[4.9, -61.6, 0]),
            dict(box=[19.6, 0.8, 2.6], at=[4.9, 61.6, 0]),
        ],
        c="photo",
        src="A+D",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#b4b4b2",
    finish="brushed along its length; bright edges",
    detail=[
        "The left strip with the scale lies level with the top face, the right part is a trough 2 mm deep with the slot in it.",
        "A thin dark gap runs round it.",
    ],
    refs=[("D", "close-up, camera solved"), ("A", "from above"), ("CABTOP", "slider taken out"), ("SM15", "ornament SFKK122-03")],
    build=["Trough with a level strip at the left, one slot."],
)
P.part(
    "pitch_cap",
    "Pitch slider",
    "fader_cap",
    dict(
        w=ad(16.2),
        d=ad(19.4, "front skirt to rear skirt, taken as equal on both sides of the line", 1.0),
        h=ad(8.3, "ridge above the top face", 0.3),
    ),
    dims=dict(ridge_d=ad(7.3, tol=0.6), skirt_h=ad(0.8, "front edge at the level of the top face", 0.4), line_w=ad(0.7, tol=0.2)),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[
            dict(
                pts=[
                    [-9.7, 0],
                    [-9.7, 1.4],
                    [-9.7, 1.6],
                    [-8.66, 1.72],
                    [-7.65, 2.06],
                    [-6.7, 2.63],
                    [-5.84, 3.4],
                    [-5.1, 4.35],
                    [-4.5, 5.45],
                    [-4.06, 6.67],
                    [-3.79, 7.96],
                    [-3.6, 9.6],
                    [-3.3, 9.8],
                    [3.3, 9.8],
                    [3.6, 9.6],
                    [3.79, 7.96],
                    [4.06, 6.67],
                    [4.5, 5.45],
                    [5.1, 4.35],
                    [5.84, 3.4],
                    [6.7, 2.63],
                    [7.65, 2.06],
                    [8.66, 1.72],
                    [9.7, 1.6],
                    [9.7, 1.4],
                    [9.7, 0],
                ],
                d=16.2,
                turn=90,
            ),
            dict(box=[16.3, 0.7, 0.1], at=[0, 0, 9.75], colour="#101011"),
            dict(box=[8.0, 1.8, 3.0], at=[0, 0, -2.2], colour="#1a1a1b"),
        ],
        c="photo",
        src="A+D",
        tol=0.4,
    ),
    look=dict(type="pitch_fader_cap"),
    material="plastic, metal coat",
    colour="#b9b9b9",
    finish="satin silver, hollow flanks, black line over the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=ad(100.9, "from the -8 mark to the +8 mark"), centre_click=True),
    refs=[("D", "close-up"), ("A", "from above"), ("LIGHT", "side outline in the distance"), ("SM15", "knob SFKT122-02")],
    build=["Pull the outline 16.2 mm wide: flat ridge, hollow flanks, thin skirts.", "Black line across the ridge."],
)
P.part(
    "zero_light",
    "Zero light of the pitch slider",
    "led",
    dict(
        w=ad(6.2, "its glow makes the ends soft", 0.5),
        d=ad(3.0, "lit: 3.5 and 4.8 with its glow, unlit it is slimmer", 0.9),
        h=est(0.2, "level with the strip", 0.1),
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=slot(6.2, 3.0), h=0.2, colour="#63ff1a", glow=1.0)], c="photo", src="A+D", tol=0.3
    ),
    look=dict(type="led"),
    light=dict(colour="#63ff1a", where="lit when the slider stands at 0: quartz lock"),
    material="clear green window",
    colour="#63ff1a",
    finish="gloss",
    refs=[("D", "lit bar with round ends"), ("A", "lit"), ("SM3", "pitch indicator")],
    build=["Bar with round ends at the 0 of the scale."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
P.part(
    "arm_well",
    "Black cover of the tonearm well",
    "other",
    dict(
        dia=photo(121.3, "A+C", "it fills the well", 0.8),
        h=photo(10.6, "A+C+SM5", "floor from the drawing, rim just above the top face", 1.2),
    ),
    dims=dict(rim_w=ac(3.0), floor_below_face=sm(9.4), bay_r=ac(8.0, "two round finger bays at the front left", 2)),
    profile=dict(
        kind="solids",
        base="floor of the well",
        solids=[
            dict(cyl=[118.0, 0.8]),
            dict(
                rz=[[57.0, 0], [60.6, 0], [60.6, 10.2], [60.1, 10.6], [59.2, 10.6], [58.4, 9.8], [57.6, 6.0], [57.0, 0]],
                within=dict(
                    xy=[[-46, -62], [62, -62], [62, 62], [-34, 62], [-36.5, 48], [-50, 20], [-58.5, -8], [-61.5, -13]],
                    h=20,
                    at=[0, 0, -1],
                ),
            ),
        ],
        c="photo",
        src="A+C",
        tol=1,
    ),
    look=dict(type="other"),
    material="moulded plastic",
    colour="#111113",
    finish="satin black, bright line on its rounded rim",
    detail=[
        "A round tray with a rounded rim; it is open where the well runs into the platter well.",
        "Two shallow round bays at the left make room for the fingers at the height ring.",
    ],
    refs=[
        ("C", "tray and rim close up"),
        ("A", "from above"),
        ("B", "from the front"),
        ("BLACK", "the same on the black unit"),
        ("SM15", "arm base cover SFPZB12203"),
    ],
    build=["Tray with a rounded rim, cut open at the left beside the platter."],
    unknown=["depth of the floor and of the finger bays"],
)
P.part(
    "height_ring",
    "Arm height ring",
    "ring",
    dict(dia=photo(84.0, "C+RIGHT+SM5", "three ways", 2.5), h=er(8.4, "from 2.4 below to 6.0 above the top face", 1.5)),
    dims=dict(
        knurl_z0=er(0.5, tol=1),
        knurl_z1=er(5.0, tol=1),
        scale_r=ac(38.5, "middle of the figures"),
        knurl_count=est(130, "studs about 2 mm apart; not counted", 20),
        degrees_per_mm=photo(30.35, "C", "marks of 0, 1, 2, 3 and 5", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[34.0, 0], [41.8, 0], [41.8, 7.2], [41.2, 8.0], [36.0, 8.4], [34.0, 8.4], [34.0, 0]])]
        + [dict(xy=teeth(130, 41.75, 42.3), holes=[circle(40.0, 72)], h=1.05, at=[0, 0, z]) for z in (0.6, 2.1, 3.6, 5.1)],
        c="photo",
        src="C+RIGHT",
        tol=1.5,
    ),
    look=dict(type="arm_height_ring"),
    material="metal",
    colour="#121213",
    finish="black, square knurl round the side, white scale on top",
    printed=["0 1 2 3 4 5 6, 30.35 degrees apart, a mark at each figure and one halfway"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(182, "C", "marks of 0, 1, 2, 3 and 5 read round the ring: 30.35 degrees for each mm", 4),
        lifts_mm=pub(6, "SM1"),
    ),
    refs=[
        ("C", "scale and bright edge"),
        ("B", "knurl"),
        ("RIGHT", "height"),
        ("HREAR", "knurled side"),
        ("SM15", "ring SFPKB17201S"),
    ],
    build=[
        "Ring with a square knurl.",
        "The bright line round its top is the light on the edge, no printing.",
        "Scale lies on it: prints with level 6.",
    ],
)
KID = [
    [-35.0, 4.0],
    [-33.6, 11.5],
    [-29.5, 19.0],
    [-23.0, 26.3],
    [-14.0, 31.6],
    [-3.4, 33.0],
    [-3.4, 51.8],
    [1.2, 51.8],
    [1.2, 30.5],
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
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=ac(71.4, "edge in three pictures", 1.0), h=er(2.6, "from 6.0 to 8.6 above the top face", 0.7)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [35.4, 0], [35.7, 0.3], [35.7, 2.2], [35.3, 2.6], [0, 2.6]], c="photo", src="C+RIGHT", tol=0.6
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver, bright edge; black on the SL-1210MK2",
    refs=[("C", "disc close up"), ("HARMTOP", "from above"), ("RIGHT", "height"), ("SM15", "arm base SFPKD17203")],
    build=["Flat disc with a small bevel."],
)
P.part(
    "arm_block",
    "Raised block of the arm base",
    "other",
    dict(w=ac(65.0, tol=2), d=ac(48.2, tol=2), h=er(7.4, "from 8.6 to 16.0 above the top face", 1.2)),
    dims=dict(rest_arm_w=ac(4.6), neck_ring_dia=ac(27.0, "round collar under the gimbal", 2)),
    profile=dict(
        kind="solids",
        base="top of the base disc; the point is the pivot",
        solids=[
            dict(xy=KID, h=7.4, round=0.6),
            dict(rz=[[0, 0], [13.5, 0], [13.5, 5.5], [12.6, 6.4], [9.0, 8.2], [7.0, 10.4], [0, 10.4]]),
        ],
        c="photo",
        src="C+HARM",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver",
    detail=[
        "A flat raised land in front of the pivot that carries the lifter at the left, the cue lever at the right and a narrow arm toward the player for the arm rest.",
        "A round domed collar stands under the gimbal.",
    ],
    refs=[
        ("C", "land, arm and collar"),
        ("HARM", "side of the land with the lifter"),
        ("HARMTOP", "from above"),
        ("UNDER", "from the other side"),
    ],
    build=["Pull the outline up, round its edges.", "Collar from the lathe profile."],
    unknown=["the part hidden below gimbal and weight"],
)
P.part(
    "rest_boss",
    "Boss of the arm rest",
    "other",
    dict(dia=ac(8.8), h=er(11.6, "from 6.0 to 17.6 above the top face", 1.2)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[8.8, 11.6], bevel=0.4), cut(cyl=[6.6, 2.0], at=[0, 0, 10.6])],
        c="photo",
        src="C",
        tol=0.8,
    ),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver",
    refs=[("C", "round end with its seat"), ("B", "empty seat from the front")],
    build=["Short post at the end of the narrow arm."],
)
P.part(
    "height_lock",
    "Arm height lock knob",
    "knob",
    dict(dia=ac(9.0), h=er(4.1, "from 8.6 to 12.7 above the top face", 0.7)),
    dims=dict(tab_len=ac(12.0), tab_w=ac(4.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[9.0, 4.1], bevel=0.3), dict(box=[4.5, 9.0, 2.6], at=[0, -8.0, 0.4], bevel=0.5)],
        c="photo",
        src="C+HWEIGHT",
        tol=0.7,
    ),
    look=dict(type="tonearm_lock"),
    material="metal",
    colour="#c2c2c0",
    finish="turned bright top with the word LOCK and an arrow, engraved",
    motion=dict(kind="rotate", axis="z", range_deg=est(45, "usual clamp", 20)),
    refs=[
        ("C", "close up"),
        ("HWEIGHT", "word LOCK and the lever"),
        ("BLACK", "turned the other way"),
        ("SM15", "knob SFPZB17202"),
    ],
    build=["Round cap with a flat lever at its side."],
)
P.part(
    "antiskate_pod",
    "Pod of the anti-skating dial",
    "other",
    dict(dia=er(22.4), h=er(5.6, "from 6.2 to 11.8 above the top face", 0.7)),
    dims=dict(neck_w=ac(15.0, "arm to the base disc", 2)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[22.4, 5.6], bevel=0.5), dict(box=[14.0, 14.0, 5.6], at=[-9.5, 2.0, 0], round=0.4)]
        + [dict(xy=[[-14.8, -3.6], [-11.6, -2.0], [-14.4, -0.2]], h=0.35, at=[0, 0, 5.55])],
        c="photo",
        src="C+RIGHT",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver",
    detail=["A small raised arrow head points at the dial from the left."],
    refs=[("RIGHT", "pod under the dial"), ("C", "edge and arrow head"), ("UNDER", "from the other side")],
    build=["Short cylinder with a neck to the base disc."],
)
P.part(
    "antiskate_dial",
    "Anti-skating dial",
    "dial",
    dict(dia=er(21.6, tol=0.6), h=er(6.4, "from 11.8 to 18.2 above the top face", 0.6)),
    dims=dict(face_dia=ac(19.6), knurl_count=est(62, "diagonal knurl, the period is hard to read", 8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[20.8, 5.2]),
            dict(xy=teeth(62, 10.35, 10.8, True), h=5.2),
            dict(rz=[[0, 5.1], [10.5, 5.1], [9.8, 6.4], [0, 6.4]]),
        ],
        c="photo",
        src="C+RIGHT",
        tol=0.5,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#131314",
    finish="turned black top, diamond knurl round the side, white printing",
    printed=["anti-skating", "0 with a dot", "1 2 3", "long mark every 0.5 from 0.5 on, four short marks between"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(206, "C", "from the dot at 0 to 3; 3 lies under the cue lever and is carried on from 0.5 to 2.4", 8),
    ),
    refs=[("C", "scale close up"), ("RIGHT", "height"), ("STUDIOC", "studio photo"), ("SM15", "knob SFPAB17206")],
    build=["Disc with a knurled side and a small bevel.", "Printing lies on it: prints with level 18.2."],
)
P.part(
    "lifter_bar",
    "Arm lifter bar",
    "other",
    dict(w=ac(12.0, tol=2), d=ac(33.0, tol=2), h=photo(4.2, "HARM", "against the bracket", 1.0)),
    dims=dict(
        radius=ac(31.5, "points round the pivot", 1.5),
        band_w=ac(4.0),
        stub_dia=photo(9.0, "HARM", "black sleeve under its front end", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="lower side of the bar; the point is the pivot",
        solids=[
            dict(
                xy=[
                    [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
                    for r, seq in ((33.5, range(218, 289, 5)), (29.5, range(288, 217, -5)))
                    for a in seq
                ],
                h=4.2,
                round=0.8,
            ),
            dict(cyl=[9.0, 7.0], at=[-22.6, 24.6, -6.9]),
            dict(cyl=[2.4, 8.0], at=[-28.9, -6.0, -7.8], colour="#c9c9c9", metal=True),
        ],
        c="photo",
        src="C+HARM",
        tol=1.5,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a soft top",
    colour="#141416",
    finish="satin black",
    detail=[
        "A curved bar round the pivot; the front body of the arm lies on it when it is lifted.",
        "A black sleeve at its front end and a thin bright pin at its rear end go down into the base.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=pub(5, "SM1", "arm lift 8 to 13 mm")),
    refs=[("HARM", "bar from the left"), ("C", "from above"), ("A", "both ends"), ("HARMTOP", "from above")],
    build=["Curved band with rounded edges, sleeve and pin below."],
    unknown=["where it ends under the arm"],
)
P.part(
    "lifter_post",
    "Lifter height post",
    "other",
    dict(dia=ac(4.4), h=ac(18.5, "top at 34.5 above the top face", 2.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 12.0]),
            dict(cyl=[4.4, 6.5], at=[0, 0, 12.0], bevel=0.4),
            dict(box=[13.0, 3.4, 3.0], at=[7.0, 1.6, 12.5], turn=10, round=0.4),
        ],
        c="photo",
        src="C+HARM",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#b9b9b6",
    finish="satin silver",
    refs=[("C", "round head with its arm"), ("HARM", "post beside the bar"), ("A", "from above")],
    build=["Round post with a flat arm that reaches under the tonearm."],
    unknown=["how it goes on under the tonearm"],
)
P.part(
    "cue_lever",
    "Cue lever",
    "switch",
    dict(
        dia=photo(6.5, "BLACK+C", "widest part of the handle", 1.0),
        h=er(16.0, "from 8.6 to about 22 above the top face with the arm down", 2),
    ),
    dims=dict(
        rod_dia=ac(2.3),
        rod_len=bk(26.0, tol=2),
        handle_len=bk(28.0, tol=2),
        tip_up_x=ac(416.0, "arm up"),
        tip_up_y=ac(116.2, "arm up"),
        tip_up_z=ac(55.0, "arm up, at the lowest arm height", 2),
    ),
    profile=dict(
        kind="solids",
        base="top of the base disc; the point is where the rod leaves its slot",
        solids=[
            dict(path=[[0, 0, -3], [0, 1.0, 0.5], [2.2, 8.0, 2.8], [6.6, 22.0, 7.4]], dia=2.3, colour="#c9c6bd", metal=True),
            dict(path=[[6.2, 20.6, 7.0], [8.6, 28.4, 9.6]], dia=5.6),
            dict(path=[[8.4, 27.8, 9.4], [10.6, 36.0, 11.0], [12.9, 45.6, 10.2]], dia=5.0),
            dict(ball=5.6, at=[8.6, 28.4, 6.8]),
            dict(ball=5.0, at=[12.9, 45.6, 7.7]),
        ],
        c="photo",
        src="BLACK+RIGHT",
        tol=1.5,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a steel rod",
    colour="#121213",
    finish="satin black",
    detail=["The handle is a flat spoon: thick at the rod, thin and slightly hollow at its round end."],
    motion=dict(
        kind="swing",
        axis="across the slot",
        range_deg=photo(70, "A+BLACK", "tip up in one picture, down in the other", 12),
        positions=["up", "down"],
    ),
    refs=[
        ("UNDER", "lever down, close up"),
        ("C", "lever up from above"),
        ("A", "lever up"),
        ("BLACK", "lever down from above"),
        ("SM15", "knob SFPAB13202"),
    ],
    build=["Bent rod with a spoon-shaped handle; flatten the outer half to 2.5 mm."],
    unknown=["exact outline of the spoon from the side"],
)
P.part(
    "lever_slot",
    "Slot of the cue lever",
    "bezel",
    dict(w=ac(4.4), d=ac(12.0), h=est(0.2, "dark slot in the land", 0.1)),
    look=dict(type="bezel"),
    profile=dict(kind="solids", solids=[dict(box=[4.4, 12.0, 0.2], r=1.5)], c="photo", src="C", tol=0.8),
    material="opening",
    colour="#0a0a0a",
    finish="dark",
    refs=[("C", "dark slot with the rod in it"), ("UNDER", "from the front")],
    build=["Dark slot; cut it if the inside is built."],
)

# ---- bracket and gimbal --------------------------------------------------------------------------------------------------
YAW, GYAW = 33.0, 44.0
U = lambda y: (math.cos(math.radians(y)), math.sin(math.radians(y)))
BR = [
    [-34.5, 0],
    [-32.0, 34.0],
    [-31.4, 38.4],
    [-29.8, 41.0],
    [-27.0, 42.0],
    [0, 42.0],
    [0, 36.6],
    [-18.5, 36.6],
    [-21.0, 35.2],
    [-22.2, 32.0],
    [-23.6, 5.0],
    [-21.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=ac(39.2, "from the foot to the end over the pivot", 1.0),
        d=ac(8.2, tol=0.8),
        h=er(42.0, "from 8.6 to 50.6 above the top face", 0.8),
    ),
    dims=dict(
        yaw_deg=photo(33.0, "A+C+BLACK", "edges of the bar", 1.0),
        top_bar_h=er(5.4),
        end_dia=ac(9.6),
        lean_of_leg=ac(2.5, tol=0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=BR, d=8.2, round=0.8),
            dict(cyl=[9.6, 5.4], at=[0, 0, 36.6], bevel=0.4),
            dict(box=[13.0, 12.0, 4.0], at=[-28.0, 0, 0], round=0.6),
        ],
        c="photo",
        src="A+C+RIGHT",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver; black on the SL-1210MK2",
    detail=[
        "An arch open at the right: a broad leaning leg, a flat bar over the top and a round end over the pivot.",
        "The window under the bar has soft round corners.",
    ],
    refs=[
        ("C", "from above"),
        ("HARM", "leg and window"),
        ("RIGHT", "height of bar and end"),
        ("UNDER", "from both sides"),
        ("SM16", "exploded view"),
    ],
    build=["Pull the outline 8.2 mm deep and round its edges.", "Round end over the pivot."],
)


def frame(x0, z0, x1, z1, r, n=5):
    return [
        [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(z + r * math.sin(math.radians(a + 90 * k / n)), 3)]
        for x, z, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
        for k in range(n + 1)
    ]


P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(
        w=ac(45.0, "from the pivot 23.2 to the side screw; the other half taken as 21.8", 2.0),
        d=er(7.2),
        h=er(23.9, "from 19.9 to 43.8 above the top face", 0.8),
    ),
    dims=dict(
        yaw_deg_at_rest=photo(44.0, "RIGHT+BLACK+C", "turns with the arm; the pictures differ", 7),
        side_bar=ac(4.6),
        top_bar=er(5.0),
        bottom_bar=er(4.4),
        corner_z=er(41.8),
        cross_tube_dia=ac(9.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=frame(-21.8, 0, 23.2, 21.9, 5.0), d=7.2, round=0.7),
            dict(pts=[[-14, 20], [14, 20], [8, 23.9], [-8, 23.9]], d=7.2, round=0.5),
            dict(pts=frame(-17.2, 4.4, 18.6, 18.4, 3.0), d=30, cut=True),
            dict(cyl=[9.0, 27.0], at=[-13.5, 0, 11.8], axis=[1, 0, 0], colour="#b9b9b8", metal=True),
            dict(cyl=[6.0, 36.2], at=[-17.4, 0, 11.8], axis=[1, 0, 0], colour="#8f8f8f", metal=True),
        ],
        c="photo",
        src="RIGHT+C",
        tol=1,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#b7b5ad",
    finish="fine blasted silver",
    detail=[
        "A rounded frame that hangs under the bracket and turns with the arm; its top is slightly roofed.",
        "A round tube runs across; the arm tilts on it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[
        ("RIGHT", "side face and roofed top"),
        ("HARM", "frame from the left"),
        ("C", "from above"),
        ("UNDER", "both sides"),
        ("SM16", "exploded view"),
    ],
    build=["Rounded frame, window cut out, cross tube through the arm body."],
)
P.part(
    "pivot_screw",
    "Pivot screw with lock nut",
    "screw",
    dict(dia=ac(7.6), h=est(0.5, "nearly level with the bracket", 0.3)),
    dims=dict(inner_dia=ac(3.5), nut_slots=2, slot_w=ac(0.8, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.9, 0], [3.8, 0], [3.8, 0.4], [3.6, 0.5], [1.9, 0.5], [1.9, 0]]),
            dict(cyl=[3.5, 0.4]),
            cut(box=[3.6, 0.8, 1], at=[0, 0, 0.15]),
            cut(box=[9.0, 0.8, 1], at=[0, 0, 0.3], turn=90),
        ],
        c="photo",
        src="C",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="brass or steel",
    colour="#a9a699",
    finish="bright",
    refs=[("C", "slotted screw in a ring nut"), ("HWEIGHT", "close up"), ("HARMTOP", "from above")],
    build=["Ring nut with two notches round a slotted screw."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
AX = -5.4  # degrees: the arm at rest points a little to the left of straight toward the player
V = (math.sin(math.radians(AX)), math.cos(math.radians(AX)))
arm = lambda t, u=0: (float(PX) + V[0] * t + V[1] * u, float(PY) + V[1] * t - V[0] * u)
AZ = 31.7
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=bk(13.2, "widest place", 0.7), h=bk(48.5, "length along the arm", 1.5)),
    dims=dict(front_dia=bk(10.2, tol=0.6), rear_dia=er(11.6, tol=0.5), line_from_pivot=ac(18.0, "fine line round it")),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[
            [0, 0],
            [5.4, 0],
            [5.8, 0.4],
            [5.8, 16.0],
            [6.3, 24.0],
            [6.6, 32.0],
            [6.5, 37.9],
            [6.35, 38.0],
            [6.35, 38.3],
            [6.4, 38.4],
            [5.2, 48.2],
            [4.9, 48.5],
            [0, 48.5],
        ],
        c="photo",
        src="BLACK+C+RIGHT",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#b4b4b2",
    finish="satin silver, very fine turned lines",
    refs=[("C", "from above"), ("HWEIGHT", "rear half"), ("HARM", "front half with its line"), ("RIGHT", "thickness")],
    build=["Revolve the profile and lay it along the arm."],
)
OFF = (-375.66, -87.25)
TP = [
    (374.1, 114.6),
    (373.75, 124.5),
    (373.71, 133.45),
    (374.6, 143.0),
    (376.35, 151.47),
    (381.05, 183.69),
    (385.0, 205.5),
    (386.0, 213.0),
    (386.0, 220.5),
    (384.5, 228.4),
    (381.3, 235.4),
    (374.52, 246.99),
    (368.8, 256.23),
]
TUBE = [[round(a + OFF[0], 2), round(b + OFF[1], 2), 0] for a, b in TP]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=photo(8.7, "C+RIGHT+BLACK", "three pictures", 0.4), h=photo(8.7, "C+RIGHT+BLACK", tol=0.4)),
    dims=dict(
        bend_1_deg=bk(14.0, tol=2),
        bend_2_deg=bk(40.0, tol=2),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
        axis_above_face=er(31.0, "pivot 31.7, front end 29.8: it stands almost level", 1.0),
    ),
    profile=dict(
        kind="path", dia=8.7, path=TUBE, base="the pivot at the height of the tube axis", c="photo", src="BLACK", tol=1.0
    ),
    look=dict(type="tonearm"),
    material="aluminium tube",
    colour="#d2d2d3",
    finish="polished chrome",
    detail=[
        "The S: a soft bend to the right close behind the rest, a long straight run, a bend to the left (about 40 degrees) and a short straight end."
    ],
    refs=[("BLACK", "the whole S from above"), ("C", "rear half"), ("RIGHT", "height"), ("SM3", "from straight above")],
    build=["Sweep a round section along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=er(13.0, tol=0.6), h=bk(15.6, "length along the arm; 15.4 against the shell", 0.8)),
    dims=dict(
        knurl_from=photo(1.4, "SHELL", "against the half inch of the shell slots", 0.4), knurl_to=photo(7.6, "SHELL", tol=0.4)
    ),
    profile=dict(
        kind="revolve",
        base="end of the tube; runs toward the shell",
        rz=[
            [0, 0],
            [5.9, 0],
            [6.1, 0.5],
            [6.1, 1.4],
            [6.5, 1.7],
            [6.5, 7.3],
            [6.15, 7.6],
            [6.15, 14.4],
            [5.5, 14.8],
            [5.0, 15.6],
            [0, 15.6],
        ],
        c="photo",
        src="SHELL",
        tol=0.4,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#cbcbcc",
    finish="polished, one band of pointed diamond knurling",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("SHELL", "knurl and polished part"), ("RIGHT", "arm without a shell"), ("HSHELL", "from the side")],
    build=["Revolve the profile, diamond knurl on the 6 mm band."],
)
SH = photo(20.2, "SHELL+BLACK", "against the half inch between the slots and in the solved picture", 0.6)
OUT = [
    [-7.35, 0],
    [7.35, 0],
    [7.35, 27.6],
    [8.0, 28.7],
    [9.4, 29.2],
    [10.1, 30.3],
    [10.1, 49.0],
    [9.4, 50.0],
    [-9.4, 50.0],
    [-10.1, 49.0],
    [-10.1, 30.3],
    [-9.4, 29.2],
    [-8.0, 28.7],
    [-7.35, 27.6],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=SH,
        d=photo(50.0, "SHELL+BLACK", "from the nut to the front edge", 1.0),
        h=photo(13.0, "HSHELL", "top to the lower corner of the skirt, against the length", 2),
    ),
    dims=dict(
        rear_w=photo(14.7, "SHELL+BLACK", tol=0.4),
        plate_h=photo(4.0, "HSHELL", tol=0.7),
        hole_dia=photo(6.2, "SHELL", "three round holes", 0.3),
        hole_pitch=photo(9.9, "SHELL", tol=0.4),
        slot_w=photo(5.0, "SHELL", tol=0.3),
        slot_len=photo(12.8, "SHELL", tol=0.5),
        slot_pitch=pub(12.7, "SM1", "half inch standard"),
        small_hole_dia=photo(2.6, "SHELL", tol=0.3),
        lift_len=photo(21.0, "SHELL", tol=0.8),
        lift_root_w=photo(3.9, "SHELL", tol=0.5),
        lift_tip_w=photo(2.1, "SHELL", tol=0.5),
        lift_rise=photo(5.5, "HSHELL", "over the plate, against the length of the shell", 1.2),
        weight_g=pub(7.5, "SM1"),
        nut_to_stylus=est(52.0, "standard: 52 mm", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate; the point is the front end of the lock nut",
        solids=[
            dict(
                xy=OUT,
                holes=[circle(3.1, 28, 0, y) for y in (6.0, 15.9, 25.8)]
                + [circle(1.3, 16, 0, 32.0)]
                + [[[s * 6.35 + b, 39.4 + a] for a, b in slot(12.8, 2.7)] for s in (-1, 1)],
                h=4.0,
            ),
            dict(pts=[[0, -9.0], [3.0, -9.0], [6.5, -7.2], [12.0, -3.4], [19.0, -0.8], [27.0, 0], [0, 0]], d=14.7, turn=90),
            cut(box=[11.5, 40.0, 11.0], at=[0, 18.5, -11.0]),
        ]
        + [cut(box=[5.0, 12.8, 3.0], r=2.4, at=[s * 6.35, 39.4, 1.6]) for s in (-1, 1)]
        + [
            dict(
                pts=[[6.5, 0.4], [8.6, 2.6], [11.5, 4.8], [15.0, 6.5], [15.0, 8.3], [11.0, 6.6], [8.0, 4.4], [6.5, 3.4]],
                d=3.8,
                at=[0, 25.3, 0],
                round=0.3,
            ),
            dict(
                pts=[
                    [14.9, 6.45],
                    [19.0, 7.5],
                    [23.0, 8.0],
                    [26.5, 8.0],
                    [26.7, 4.6],
                    [28.2, 4.4],
                    [28.2, 8.6],
                    [27.4, 9.6],
                    [23.0, 9.7],
                    [19.0, 9.3],
                    [14.9, 8.25],
                ],
                d=2.6,
                at=[0, 25.1, 0],
                round=0.3,
            ),
        ],
        c="photo",
        src="SHELL+HSHELL",
        tol=0.8,
    ),
    look=dict(type="headshell"),
    material="aluminium",
    colour="#151516",
    finish="satin black",
    detail=[
        "A narrow rear part with three round holes in a row, a wider front with two long sunk slots and one small hole between them.",
        "Below the rear part two side walls slope down toward the nut like a hood.",
        "The finger lift is a slim arched blade at the right with a short hook down at its end.",
        "The front edge carries the maker name: leave it blank.",
    ],
    refs=[
        ("SHELL", "straight from above"),
        ("HSHELL", "from the side"),
        ("D", "at an angle with a cartridge"),
        ("BLACK", "on the arm"),
        ("SM15", "head shell SFPCC31001K"),
    ],
    build=[
        "Pull the outline 4 mm and cut the holes.",
        "Sloping hood below the rear part, open below.",
        "Arched blade for the finger lift.",
    ],
    unknown=["inside of the hood"],
)
P.part(
    "lead_wires",
    "Four lead wires",
    "cable",
    dict(dia=est(1.1, "usual shell wire", 0.3), h=photo(7.0, "HSHELL", "loop below the shell", 2)),
    profile=dict(
        kind="solids",
        base="underside of the shell",
        solids=[
            dict(path=[[x, 2.0, -1.5], [x * 1.1, 9.0, -3.0], [x * 1.2, 15.0, -5.5], [x * 1.2, 21.0, -6.2]], dia=1.1, colour=c)
            for x, c in ((-3.0, "#e8e8e8"), (-1.0, "#c0252b"), (1.0, "#2b8a3e"), (3.0, "#2356a8"))
        ],
        c="photo",
        src="HSHELL+D",
        tol=2,
    ),
    look=dict(type="cable"),
    material="wire",
    colour="#c0252b",
    finish="white, red, green and blue",
    refs=[("HSHELL", "four wires to the cartridge"), ("D", "red, white, green and blue beside the shell")],
    build=["Four thin wires that hang from the plug of the shell; they end at the pins of the cartridge."],
    unknown=["the unit is sold without a cartridge"],
)
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=photo(10.8, "RIGHT+BLACK", "two pictures", 0.7), h=bk(50.4, "length behind the arm body", 2)),
    dims=dict(line_w=ac(0.5, "black line on top, 0 mark of the ring", 0.2)),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [4.7, 0], [4.7, 0.8], [5.2, 1.0], [5.2, 13.0], [5.4, 13.2], [5.4, 49.6], [5.0, 50.4], [0, 50.4]]),
            cut(cyl=[4.0, 4], at=[0, 0, 47.5]),
        ],
        c="photo",
        src="BLACK+RIGHT",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#c4c4c4",
    finish="satin bright, black line along the top in front of the ring",
    refs=[
        ("HWEIGHT", "line and ring"),
        ("RIGHT", "end behind the weight"),
        ("BLACK", "from above"),
        ("REAR", "round end with a small hole"),
    ],
    build=["Revolve the profile and lay it along the arm to the rear."],
)


def cone(q, a):
    return [
        round(q * math.sin(math.radians(a)), 3),
        round(-q * math.cos(math.radians(a)), 3),
        round((q - 7.3) * 2.6 / 6.3 - 0.02, 3),
    ]  # a point of the sloping face


STROKES = {
    "0": [[(0, 0.25), (0, 0.75), (0.25, 1), (0.5, 0.75), (0.5, 0.25), (0.25, 0), (0, 0.25)]],
    "1": [[(0.1, 0.8), (0.3, 1), (0.3, 0)]],
    "2": [[(0, 0.8), (0.25, 1), (0.5, 0.78), (0.4, 0.5), (0, 0), (0.5, 0)]],
    "3": [[(0, 0.9), (0.3, 1), (0.5, 0.76), (0.22, 0.53), (0.5, 0.28), (0.27, 0), (0, 0.12)]],
    "5": [[(0.47, 1), (0.06, 1), (0, 0.55), (0.3, 0.62), (0.5, 0.33), (0.28, 0), (0, 0.1)]],
    ".": [[(0.12, 0), (0.12, 0.1)]],
}


def figure(t, a, base, h):  # figures stand with their feet toward the hole
    wide = {".": 0.3}
    full = sum(wide.get(c, 0.72) for c in t) - 0.22
    at, out = -full / 2, []
    for c in t:
        out += [
            dict(
                path=[cone(base + v * h, a + math.degrees((at + u) * h / (base + h / 2))) for u, v in line],
                dia=0.22,
                colour="#e4e4e4",
            )
            for line in STROKES[c]
        ]
        at += wide.get(c, 0.72)
    return out


# the piece points to the rear, so its own x runs the other way seen from the front: clockwise from the front = the other way round here
SCALE = [
    dict(path=[cone(7.6, -9.0 * k), cone(10.9 if k % 5 == 0 else 9.6, -9.0 * k)], dia=0.25, colour="#e4e4e4") for k in range(40)
] + [q for k in range(8) for q in figure(("0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5")[k], -45.0 * k, 11.4, 1.7)]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=photo(29.0, "RIGHT+BLACK", "two pictures", 1.2), h=photo(9.0, "RIGHT+BLACK", "two pictures", 1.2)),
    dims=dict(
        hole_dia=photo(14.7, "WFRONT", "against the outer edge", 0.7),
        knurl_len=photo(4.5, "HWEIGHT", tol=0.8),
        knurl_count=photo(90, "WFRONT", "strongest period round the front edge", 5),
        knurl_rows=photo(5, "HWEIGHT", "rows of small pyramids", 1),
        mark_deg=photo(9.0, "WFRONT", "40 marks round the hole", 0.1),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(
                rz=[[5.5, 0.8], [7.3, 0], [13.6, 2.6], [14.0, 3.2], [14.0, 8.6], [14.3, 8.7], [14.3, 9.0], [5.5, 9.0], [5.5, 0.8]]
            ),
            dict(rz=[[5.5, 3.4], [14.1, 3.4], [14.1, 8.6], [5.5, 8.6], [5.5, 3.4]]),
        ]
        + [dict(xy=teeth(90, 14.05, 14.5, True), holes=[circle(12.0, 48)], h=0.8, at=[0, 0, 3.7 + 0.92 * k]) for k in range(5)]
        + SCALE,
        c="photo",
        src="WFRONT+HWEIGHT",
        tol=0.8,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#121213",
    finish="satin black, sloping face with white scale, diamond knurl on the edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("WFRONT", "whole scale"), ("HWEIGHT", "knurl and face"), ("C", "scale from above")],
    build=[
        "Revolve the profile, diamond knurl on the edge.",
        "Scale on the sloping face: 0.5 every 45 degrees, clockwise seen from the front.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=photo(28.4, "RIGHT+BLACK", "polished part", 0.8), h=photo(19.6, "RIGHT+BLACK", "length along the arm", 1.2)),
    dims=dict(
        band_from=photo(10.8, "RIGHT+BLACK", tol=0.8),
        band_to=photo(17.8, "RIGHT+BLACK", tol=0.8),
        band_dia=photo(29.6, "RIGHT+BLACK", tol=1.2),
        teeth=photo(56, "WFRONT", "strongest period round the front edge: 55 to 56", 3),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[5.6, 0], [14.0, 0], [14.2, 0.3], [14.2, 18.2], [12.9, 19.6], [5.6, 19.6], [5.6, 0]]),
            dict(xy=teeth(56, 14.25, 14.8), holes=[circle(12.0, 48)], h=3.2, at=[0, 0, 10.9], colour="#151516"),
            dict(xy=teeth(56, 14.25, 14.8), holes=[circle(12.0, 48)], h=3.2, at=[0, 0, 14.5], colour="#151516"),
        ],
        c="photo",
        src="RIGHT+HWEIGHT",
        tol=1,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c7",
    finish="polished; two bands of coarse black teeth near the rear",
    motion=dict(
        kind="rotate",
        axis="along the arm",
        range_deg=None,
        travel_mm=est(20, "the weight stands 18 mm further forward in the end view than in the picture from above", 5),
    ),
    refs=[
        ("HWEIGHT", "close up"),
        ("RIGHT", "from the side"),
        ("BLACK", "from above"),
        ("REAR", "from behind"),
        ("SM15", "balance weight SFPWG17201K"),
    ],
    build=["Revolve the profile, two toothed black bands."],
    unknown=["which of the rows of teeth are deeper"],
)

# ---- arm rest ------------------------------------------------------------------------------------------------------------
P.part(
    "arm_rest",
    "Arm rest with clamp",
    "other",
    dict(w=ac(17.0, tol=1.5), d=er(6.1), h=er(25.7, "from 17.6 to 43.3 above the top face", 1.0)),
    dims=dict(prong_w=ac(3.0), window_h=er(4.0, "two windows in the prong", 0.8), saddle_dia=8.7),
    profile=dict(
        kind="solids",
        base="top of its boss; the point is the middle of the boss",
        solids=[
            dict(cyl=[6.4, 5.0], at=[0, 0, -1.8]),
            dict(
                pts=[
                    [-8.0, 5.6],
                    [-8.0, 9.2],
                    [-6.0, 9.2],
                    [-4.6, 9.4],
                    [-3.0, 8.9],
                    [0, 8.7],
                    [3.0, 8.9],
                    [4.5, 9.6],
                    [4.9, 12.0],
                    [4.9, 25.0],
                    [5.6, 25.7],
                    [7.2, 25.7],
                    [7.9, 25.0],
                    [7.9, 6.0],
                    [6.8, 3.4],
                    [3.4, 2.6],
                    [-4.5, 2.6],
                ],
                d=6.1,
                round=0.4,
            ),
            cut(box=[8.0, 3.2, 4.0], at=[6.4, 0, 19.4]),
            cut(box=[8.0, 3.2, 4.0], at=[6.4, 0, 13.6]),
        ],
        c="photo",
        src="RIGHT+C",
        tol=1.2,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#18181a",
    finish="satin black",
    detail=["A saddle for the tube, a tall prong at the right with two windows; the clamp swings over the tube from the prong."],
    refs=[
        ("RIGHT", "prong with two windows"),
        ("C", "from above, clamp folded out"),
        ("A", "from above"),
        ("UNDER", "clamp over the tube"),
    ],
    build=["Pull the front outline 6 mm deep, cut the two windows."],
    unknown=["exact outline from the front"],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=ac(14.0, tol=2), d=est(5.0, "a little narrower than the rest", 1), h=photo(5.0, "UNDER", "strap over the tube", 1.5)),
    profile=dict(
        kind="solids",
        base="upper side of the tube",
        solids=[
            dict(
                pts=[
                    [-7.0, -3.5],
                    [-6.0, -3.8],
                    [-4.8, -1.4],
                    [-3.0, 0.3],
                    [0, 0.9],
                    [3.0, 0.4],
                    [5.0, -0.6],
                    [5.2, 1.6],
                    [3.2, 2.4],
                    [0, 2.7],
                    [-3.6, 2.0],
                    [-6.2, -0.4],
                ],
                d=5.0,
                round=0.3,
            )
        ],
        c="photo",
        src="UNDER",
        tol=1.5,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#18181a",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(110, "folds out to the right", 30)),
    refs=[("UNDER", "over the tube, two pictures"), ("C", "folded out to the right"), ("HARMTOP", "from above")],
    build=["Bent strap from the prong over the tube with a hooked end."],
    unknown=["exact outline"],
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=sm(446.0, "over the rim", 3), d=lr(344.5, "over the rim", 2), h=lr(77.5, "with its dome; the flat top is at 60.0", 1.5)
    ),
    dims=dict(
        flat_h=lr(60.0, "flat top above the top face", 1.2),
        top_w=sm(437.0, tol=3),
        top_d=lr(332.5, tol=2),
        wall=sm(2.7, tol=0.6),
        rim_h=sm(7.8, tol=1),
        rim_w=sm(1.4, tol=0.4),
        dome_dia=sm(123.0, tol=4),
        dome_h=sm(18.0, tol=1.5),
        dome_x=sm(370.0, tol=4),
        dome_y=lr(96.0, "peak in the two end views", 6),
    ),
    profile=dict(
        kind="solids",
        base="its rim, closed",
        solids=[
            dict(inset=[[0, 0], [0, 7.4], [1.4, 8.2], [4.8, 58.0], [6.2, 60.0]], w=446, d=344.5, r=3),
            cut(inset=[[4.0, -1], [4.0, 6], [7.4, 57.3]], w=446, d=344.5, r=2),
            dict(
                rz=[
                    [59.0, 57.3],
                    [61.5, 60.0],
                    [54.0, 64.6],
                    [42.0, 70.3],
                    [28.0, 74.6],
                    [14.0, 76.9],
                    [0, 77.6],
                    [0, 75.0],
                    [14.0, 74.3],
                    [28.0, 72.0],
                    [42.0, 67.6],
                    [54.0, 61.6],
                    [59.0, 57.3],
                ],
                at=[round(370.0 - 226.5, 2), round(96.0 - 173.5, 2), 0],
            ),
        ],
        c="photo",
        src="RIGHT+LEFT+SM5",
        tol=2,
    ),
    look=dict(type="other"),
    material="clear acrylic, light smoke tint",
    colour="#8a8a96",
    finish="clear; dark edges",
    detail=[
        "A clear box whose walls lean in; a round dome over the tonearm pivot.",
        "Four black rubber pads sit under its rim, two clear pockets at the rear hold the hinge plates.",
    ],
    motion=dict(kind="swing", axis="x", range_deg=est(60, "opened in several pictures", 10)),
    refs=[
        ("RIGHT", "closed, right end"),
        ("LEFT", "closed, left end"),
        ("FRONT", "closed, front"),
        ("COVER", "from above"),
        ("OPEN", "open"),
        ("SM5", "section with the dome"),
        ("SM15", "dust cover SFAD122-01A"),
    ],
    build=[
        "Hollow box with leaning walls, dome joined on top; open the flat top under the dome.",
        "Leave it off for the normal view.",
    ],
    unknown=["the flat top goes on under the dome in this simple build"],
)
P.part(
    "cover_pad",
    "Rubber pad of the cover",
    "foot",
    dict(w=photo(5.0, "LEFT+RIGHT", tol=1), d=photo(11.0, "LEFT+RIGHT", tol=1.5), h=photo(4.0, "LEFT+RIGHT", tol=1)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt",
    refs=[("RIGHT", "black block under the front corner"), ("LEFT", "the same")],
    build=["Small block under the rim near the front corners."],
)
P.part(
    "cover_hinge",
    "Hinge of the cover",
    "hinge",
    dict(
        w=photo(61.0, "REAR", "plate in the pocket of the cover", 2),
        d=est(12.0, "plate, joint and arm", 4),
        h=photo(38.0, "REAR", "plate and arm", 3),
    ),
    dims=dict(plate_h=photo(19.0, "REAR", tol=2), arm_w=photo(16.5, "REAR", tol=1.5), screw_pitch=photo(44.0, "REAR", tol=2)),
    profile=dict(
        kind="solids",
        base="lower end of the arm in the holder",
        solids=[
            dict(box=[61.0, 3.0, 19.0], at=[0, 4.5, 19.0], bevel=0.5),
            dict(box=[16.5, 3.0, 24.0], at=[0, -3.5, 0]),
            dict(box=[16.0, 9.0, 9.0], at=[0, 0, 22.0], bevel=1.0),
        ]
        + [dict(cyl=[6.0, 2.0], at=[x, 7.9, 28.0], axis=[0, 1, 0], colour="#9a9a9c", metal=True) for x in (-22.0, 22.0)],
        c="photo",
        src="REAR+REDREAR",
        tol=2,
    ),
    look=dict(type="hinge"),
    material="steel, black",
    colour="#141415",
    finish="satin black",
    refs=[
        ("REAR", "both hinges with the cover closed"),
        ("REDREAR", "close up"),
        ("B", "plate with two screws from inside"),
        ("SM15", "hinge SFAT122-01A"),
    ],
    build=["Plate in the cover, joint and a flat arm that drops into the holder."],
    unknown=["the spring joint inside"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
z = lambda v, src="RIGHT", how="height above the desk with the top face at 83.5", tol=2.0: photo(round(FH + v, 2), src, how, tol)
P.place("cabinet", "body", MX, MY, z(-15.3))
P.place("base", "lower", MX, MY, z(-52.5), parent="body")
FEET = [("rl", 31.5, 31.5), ("rr", 421.5, 31.5), ("fl", 31.5, 319.8), ("fr", 421.5, 319.8)]
for n, a, b in FEET:
    P.place("foot_cup", f"foot_{n}.cup", cb(a), cb(b), z(-63.0), parent="lower")
    P.place("foot", f"foot_{n}", cb(a), cb(b), 0.0, parent="lower")
P.place("motor_cap", "lower.motor_cap", cb(180.5), cb(174.5), z(-57.0), parent="lower")
P.place("transformer_bulge", "lower.transformer", cb(104.0), cb(120.0), z(-57.0), parent="lower")
for i, (a, b) in enumerate(
    (
        (180.8, 37.0),
        (277.5, 77.5),
        (318.0, 174.5),
        (278.0, 272.0),
        (179.5, 313.0),
        (80.5, 272.5),
        (40.0, 174.5),
        (181.0, 114.5),
        (241.0, 174.5),
        (181.0, 234.0),
        (122.0, 189.5),
    )
):
    P.place(
        "bottom_screw",
        f"lower.screw_{i + 1}",
        cb(a),
        cb(b),
        z(-51.0 if i < 7 else -49.0, "CABBOT", "on the ring or the inner disc, whose heights are estimates", 5),
        face="bottom",
        parent="lower",
    )
for i, (a, b) in enumerate(CASE_SCREWS):
    P.place(
        "case_screw",
        f"lower.case_screw_{i + 1}",
        cb(a),
        cb(b),
        est(FH - 50.0, "floor of its round seat; the depth is not visible from straight below", 6),
        face="bottom",
        parent="lower",
    )
for n, a in (("l", 88.5), ("r", 366.0)):
    P.place("hinge_support", f"hinge_{n}.support", cb(a), cb(19.0), z(-52.9, "CABBOT"), parent="lower")
for n, a in (("l", 87.0), ("r", 366.0)):
    X = photo(a, "REAR+CABTOP+CABBOT", "three pictures: middle of the holder", 1.5)
    P.place(
        "hinge_recess",
        f"hinge_{n}.plate",
        X,
        photo(0.6, "CABREAR", "just behind the rear edge", 0.8),
        z(-20.5, "REAR"),
        face="rear",
        parent="body",
    )
    P.place(
        "hinge_holder",
        f"hinge_{n}",
        X,
        est(-0.2, "on the steel plate", 0.5),
        z(-19.5, "REAR"),
        face="rear",
        parent=f"hinge_{n}.plate",
    )
    for i, q in enumerate((-18.5, 18.5)):
        P.place(
            "hinge_screw",
            f"hinge_{n}.screw_{i + 1}",
            photo(a + q, "REAR", tol=1.5),
            est(-5.8, "in its seat", 1),
            z(-20.5, "REAR"),
            face="rear",
            parent=f"hinge_{n}",
        )
P.place("serial_plate", "rear.serial_plate", photo(422.4, "REAR", tol=2), 0.3, z(-25.5, "REAR"), face="rear", parent="lower")
P.place("caution_label", "rear.caution_label", photo(183.8, "REAR", tol=2), 0.3, z(-29.2, "REAR"), face="rear", parent="lower")
P.place("name_plate", "rear.name_plate", photo(286.6, "REAR", tol=2), 0.3, z(-28.0, "REAR"), face="rear", parent="lower")
P.place(
    "audio_cable",
    "audio_cable",
    cb(366.0, "hole below the tonearm", 6),
    cb(60.0, "hole below the tonearm", 10),
    0,
    parent="lower",
)
P.place(
    "earth_wire", "earth_wire", cb(374.0, "beside the audio cable", 8), cb(60.0, "hole below the tonearm", 10), 0, parent="lower"
)
P.place("mains_cable", "mains_cable", cb(181.0, "oval hole", 4), cb(62.0, "oval hole", 4), 0, parent="lower")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=round(FH - 6.3, 2),
    rim=dict(
        bottom_r=166.0,
        bottom_h=-6.3,
        lip_r=164.0,
        cone_bottom_h=1.35,
        cone_top_r=150.6,
        cone_top_h=9.1,
        chamfer_top_r=148.8,
        top_h=10.2,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("+6 %", "+3.3 %", "0 %", "-3.3 %"))
        ],
        rise_mm=0.6,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=290.0, top_h=13.7, thickness=3.5, color="#262524"),
    manual_ref="turntable platter",
)
P.place("platter_mat", "deck.platter_mat", CX, CY, z(10.2), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=round(FH + 13.7, 2), manual_ref="center spindle")
KX, KY = ae(26.5), ae(278.6)
P.put(
    "power_sleeve",
    "deck.power",
    (KX, KY),
    "deck",
    "Power knob",
    legend="off to on arc and power on the cap",
    manual_ref="power switch",
)
P.place("power_cap", "deck.power.cap", KX, KY, z(15.6, "A+E"), parent="deck.power")
P.put(
    "strobe_lamp",
    "deck.strobe_light",
    (KX, KY),
    "deck",
    "Strobe light and pilot lamp",
    arc=dict(centre=[26.5, 278.6], r=15.0, from_deg=36, to_deg=100),
    manual_ref="strobe-illuminator/pilot lamp",
)
P.place("start_frame", "deck.start_frame", ae(31.65), ae(323.9), z(-3.6, "A+E"))
P.put(
    "start_cap",
    "deck.start_stop",
    (ae(31.65), ae(325.0)),
    "deck",
    "Start/stop",
    cap_text="start stop",
    manual_ref="start stop button",
)
P.place("key_frame", "deck.key_frame", ae(83.75), ae(336.4), z(-3.6, "A+E"))
for n, a in ((33, 70.9), (45, 95.25)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (ae(a), ae(336.5)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff2a4d",
        manual_ref="speed select buttons",
    )
P.place("light_plate", "deck.light_plate", LX(264.85), LX(332.4), z(-2.0, "A+B"))
P.put(
    "stylus_light",
    "deck.stylus_light",
    (LX(257.9), LX(332.0)),
    "deck",
    "Stylus light",
    raised=True,
    h_up=28.5,
    manual_ref="stylus illuminator",
)
P.put(
    "light_pin",
    "deck.stylus_light_switch",
    (LX(271.4), LX(332.4)),
    "deck",
    "Stylus light switch",
    z_base=round(FH - 5.4, 2),
    manual_ref="stylus illuminator switch",
)
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (photo(36.3, "A+B+CABTOP", tol=0.6), photo(34.8, "A+B+CABTOP", tol=0.8)),
    "deck",
    "45 rpm adaptor",
    z_base=round(FH - 5.3, 2),
    manual_ref="45-rpm adaptor",
)
P.place("pitch_plate", "pitch.plate", ad(416.3), ad(244.3), z(-3.0, "A+D"))
P.put(
    "pitch_cap",
    "pitch.fader",
    (ad(421.5), ad(245.0)),
    "pitch",
    "Pitch slider",
    label="pitch adj.",
    z_base=round(FH - 1.5, 2),
    slot=dict(x=421.5, y0=189.0, y1=301.0, w=2.0),
    travel_mm=100.9,
    range="+-8 %",
    orientation="vertical",
    manual_ref="pitch control knob",
)
P.put(
    "zero_light",
    "pitch.zero_light",
    (ad(406.5), ad(244.3)),
    "pitch",
    "Zero light",
    light_color="#63ff1a",
    manual_ref="pitch indicator",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, h, **k: P.place(q, i, ac(round(float(x), 3)), ac(round(float(y), 3)), z(h), **k)
on("arm_well", "tonearm.well", WX, WY, -9.8, parent="body")
on("height_ring", "tonearm.height_ring.ring", WX, WY, -2.4, parent="tonearm.well")
on("arm_base", "tonearm.base", WX, WY, 6.0, parent="tonearm.height_ring.ring")
on("arm_block", "tonearm.base_block", PX, PY, 8.6, parent="tonearm.base")
on("rest_boss", "tonearm.rest_boss", 374.4, 140.1, 6.0, parent="tonearm.base_block")
on("height_lock", "tonearm.height_lock.knob", 395.6, 80.0, 8.6, rot=48, parent="tonearm.base")
on("antiskate_pod", "tonearm.anti_skating.pod", 415.4, 95.2, 6.2, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 415.4, 95.2, 11.8, parent="tonearm.anti_skating.pod")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 23.0, parent="tonearm.base_block")
on("lifter_post", "tonearm.arm_lifter.post", 353.4, 110.5, 16.0, parent="tonearm.base_block")
on("lever_slot", "tonearm.lifter_lever.slot", 398.2, 109.5, 8.6, parent="tonearm.base")
on("cue_lever", "tonearm.lifter_lever.lever", 398.7, 108.0, 8.6, parent="tonearm.base")
on("arm_bracket", "tonearm.bracket", PX, PY, 8.6, rot=YAW, parent="tonearm.base")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 50.6, rot=40, face="top", parent="tonearm.bracket")
g = U(GYAW)
on("gimbal", "tonearm.gimbal", PX, PY, 19.9, rot=GYAW, parent="tonearm.bracket")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 23.2 * g[0],
    float(PY) + 23.2 * g[1],
    AZ,
    axis=(g[0], g[1], 0),
    rot=20,
    parent="tonearm.gimbal",
)
F, B_ = (V[0], V[1], 0), (-V[0], -V[1], 0)
on("arm_body", "tonearm.body", *arm(-20.0), AZ, axis=F, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, AZ, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", *arm(-20.0), AZ, axis=B_, parent="tonearm.body")
on("pressure_ring", "tonearm.pressure_ring", *arm(-33.0), AZ, axis=B_, parent="tonearm.counterweight")
on("counterweight", "tonearm.counterweight", *arm(-42.2), AZ, axis=B_, parent="tonearm.rear_shaft")
SHELL_DEG = 31.4
HS = (-math.sin(math.radians(SHELL_DEG)), math.cos(math.radians(SHELL_DEG)))
ENDP = (float(PX) + TUBE[-1][0], float(PY) + TUBE[-1][1])
hs = lambda t: (ENDP[0] + HS[0] * t, ENDP[1] + HS[1] * t)
on("locking_nut", "tonearm.locking_nut.nut", *ENDP, AZ, axis=(HS[0], HS[1], 0), parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *hs(15.7), AZ + 2.0, rot=SHELL_DEG, parent="tonearm.locking_nut.nut")
on("lead_wires", "tonearm.lead_wires", *hs(15.7), AZ + 2.0, rot=SHELL_DEG, parent="tonearm.headshell.shell")
on("arm_rest", "tonearm.arm_rest.rest", 374.4, 140.1, 17.6, parent="tonearm.rest_boss")
on("arm_clamp", "tonearm.arm_clamp.strap", 374.3, 140.1, AZ + 4.4, parent="tonearm.arm_rest.rest")

path = [[round(float(PX) + a, 1), round(float(PY) + b, 1)] for a, b, _ in TUBE]
stylus = hs(15.6 + 51.3)
G = lambda i, name, type, at, pieces, **k: P.control_of(
    pieces, i, at, "tonearm", name, type, c="photo", src="BLACK", tol=1.0, **k
)
v = lambda x: photo(round(float(x), 1), "BLACK", "solved picture", 1.0)
G(
    "tonearm.arm",
    "Tonearm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.well",
        "tonearm.base",
        "tonearm.base_block",
        "tonearm.rest_boss",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=121.3,
    h=51.1,
    manual_ref="tonearm",
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=375.6, y=88.5),
        effective_length_mm=230,
        overhang_mm=15,
        offset_angle_deg=22,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(375.6 - 177.7, 174.8 - 88.5), 1), published_derived=215.0),
        rest_stylus=dict(x=round(stylus[0], 1), y=round(stylus[1], 1)),
        headshell_axis_deg=-SHELL_DEG,
        arm_axis_h_mm=AZ,
        top_h_mm=51.1,
        tube_dia_mm=8.7,
        tube_path_rest_xy=dict(points=[[375.6, 88.5]] + path),
        rear_stub=dict(dir_xy=[round(-V[0], 4), round(-V[1], 4)], length_mm=70.4, dia_mm=10.8),
        counterweight=dict(
            centre_behind_pivot_mm=52.0,
            dia_mm=28.4,
            length_mm=19.6,
            pressure_ring=dict(dia_mm=29.0, len_mm=9.0, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(len_mm=39.2, w_mm=8.2, bottom_h_mm=8.6, yaw_deg=YAW, top_h_mm=50.6),
        base_well=dict(dia_mm=121.7, depth_mm=9.8),
        height_ring=dict(dia_mm=84.0, h_mm=6.0, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[round(q, 1) for q in hs(15.7)],
            plate_len_mm=50.0,
            plate_w_mm=20.2,
            plate_t_mm=4.0,
            nut_dia_mm=13.0,
            nut_len_mm=15.6,
            finger_lift_len_mm=21.0,
            color="#151516",
        ),
        arm_rest=dict(x=374.4, y=140.1, h_mm=43.3),
        arm_lift=dict(x=353.4, y=110.5, dia_mm=4.4, h_mm=34.5),
    ),
)
q = arm(-52.0)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (v(q[0]), v(q[1])),
    ["tonearm.counterweight"],
    dia=28.4,
    h=46.5,
    part_of="tonearm.arm",
    manual_ref="balance weight",
)
q = arm(-37.5)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    (v(q[0]), v(q[1])),
    ["tonearm.pressure_ring"],
    dia=29.0,
    h=46.2,
    part_of="tonearm.arm",
    manual_ref="stylus pressure ring",
)
q = hs(40.7)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (v(q[0]), v(q[1])),
    ["tonearm.headshell.shell", "tonearm.lead_wires"],
    w=20.2,
    d=50.0,
    h=37.7,
    rotation_deg=-SHELL_DEG,
    part_of="tonearm.arm",
    manual_ref="headshell",
)
q = hs(7.8)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    (v(q[0]), v(q[1])),
    ["tonearm.locking_nut.nut"],
    dia=13.0,
    h=38.2,
    part_of="tonearm.arm",
    manual_ref="locking nut",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (WX, WY),
    ["tonearm.height_ring.ring"],
    dia=84.0,
    h=6.0,
    scale="0 to 6 mm",
    manual_ref="arm-height adjustment ring",
)
G(
    "tonearm.height_lock",
    "Arm lock knob",
    "tonearm_lock",
    (ac(395.6), ac(80.0)),
    ["tonearm.height_lock.knob"],
    dia=9.0,
    h=12.7,
    label="LOCK",
    manual_ref="arm lock knob",
)
G(
    "tonearm.anti_skating",
    "Anti-skating dial",
    "tonearm_dial",
    (ac(415.4), ac(95.2)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.pod"],
    dia=21.6,
    h=18.2,
    legend="anti-skating, 0 to 3",
    manual_ref="anti-skating control knob",
)
G(
    "tonearm.lifter_lever",
    "Cue lever",
    "cue_lever",
    (ac(398.7), ac(108.0)),
    ["tonearm.lifter_lever.lever", "tonearm.lifter_lever.slot"],
    tip=dict(x=411.6, y=156.0),
    w=6.5,
    d=48.0,
    h=22.0,
    manual_ref="cueing lever",
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (ac(353.4), ac(110.5)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.post"],
    dia=4.4,
    h=34.5,
    curve_r_mm=31.5,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (ac(374.4), ac(140.1)),
    ["tonearm.arm_rest.rest"],
    dia=8.8,
    h=43.3,
    manual_ref="arm rest",
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (ac(374.4), ac(140.1)),
    ["tonearm.arm_clamp.strap"],
    w=14.0,
    d=5.0,
    h=40.0,
    part_of="tonearm.arm_rest",
    manual_ref="arm clamp",
)

# ---- dust cover, closed --------------------------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", sm(226.5), lr(173.5, tol=2), z(0.4), shown=False)
for n, a in (("l", 87.0), ("r", 366.0)):
    P.place(
        "cover_hinge",
        f"dust_cover.hinge_{n}",
        photo(a, "REAR", tol=1.5),
        est(-5.0, "in the holder", 3),
        z(-16.0, "REAR", tol=3),
        parent="dust_cover",
        shown=False,
    )
for n, a in (("fl", 9.0), ("fr", 444.0)):
    P.place(
        "cover_pad",
        f"dust_cover.pad_{n}",
        est(a, "under the rim at the corner", 3),
        lr(324.0, tol=4),
        z(0),
        parent="dust_cover",
        shown=False,
    )

# ---- printing ------------------------------------------------------------------------------------------------------------
INK = "#1c1c1c"
_print = P.print


def on_top(kind, rect, src, **k):  # printing on the top face lies .03 above it, so that the Blender check shows it
    if "level" not in k and k.get("face", "top") == "top":
        k["level"] = 0.03
    return _print(kind, rect, src, **k)


P.print = on_top


def say(t, x0, y0, x1, y1, src="D", **k):
    P.print(
        "printed_text",
        [round(q, 2) for q in (x0, y0, x1, y1)],
        src,
        text=t,
        size_mm=round(k.pop("size", y1 - y0), 2),
        color=k.pop("color", INK),
        **k,
    )


P.brand([298.9, 327.6, 327.7, 332.0], "D", "maker logo")
say("QUARTZ", 330.0, 329.0, 349.2, 331.7)
say("Direct Drive Turntable System SL-1200MK2", 299.4, 333.4, 366.3, 335.9, note="model line, slanted letters")
say("pitch adj.", 408.7, 309.5, 422.2, 312.0, size=2.1)
for i in range(17):
    y = round(194.33 + 6.307 * i, 2)
    k = i - 8
    if k == 0:
        continue
    if i % 2 == 0:
        P.print("printed_line", [408.0, y - 0.55, 411.2, y + 0.55], "D", points=[[408.0, y], [411.2, y]], line_mm=1.1, color=INK)
        say(("-" if k == -8 else "+" if k == 8 else "") + str(abs(k)), 404.6 if abs(k) != 8 else 403.0, y - 1.05, 406.8, y + 1.05)
    else:
        P.print("printed_line", [409.4, y - 0.15, 411.2, y + 0.15], "D", points=[[409.4, y], [411.2, y]], line_mm=0.3, color=INK)
P.print(
    "printed_line",
    [411.2, 183.0, 411.5, 305.8],
    "D",
    points=[[411.35, 183.0], [411.35, 305.8]],
    line_mm=0.3,
    color=INK,
    note="edge line of the strip",
)
for t, y, d, x0, x1 in (
    ("+6", 291.2, 1.1, 40.1, 43.3),
    ("3.3", 293.6, 1.1, 42.2, 45.5),
    ("0", 296.2, 2.2, 42.2, 43.6),
    ("-3.3", 298.6, 1.1, 40.3, 45.4),
):
    P.print("printed_dots", [38.9 - d / 2, y - d / 2, 38.9 + d / 2, y + d / 2], "E", points=[[38.9, y]], dot_mm=d, color=INK)
    say(t, x0, y - 0.75, x1, y + 0.75, "E")
P.print(
    "printed_path",
    [46.1, 291.0, 47.3, 294.7],
    "E",
    points=[[46.2, 291.1], [47.2, 291.1], [47.2, 294.7]],
    line_mm=0.25,
    color=INK,
    note="bracket round the four figures",
)
P.print(
    "printed_path",
    [46.0, 297.4, 47.3, 298.8],
    "E",
    points=[[47.2, 297.4], [47.2, 298.7], [46.1, 298.7]],
    line_mm=0.25,
    color=INK,
    note="bracket",
)
say("%", 46.5, 295.2, 47.9, 297.0, "E")
say("start · stop", 20.5, 322.2, 41.9, 325.4, "E", level=2.6, size=3.0, note="slanted, engraved")
say("33", 63.4, 335.2, 67.9, 337.8, "E", level=2.5)
say("45", 88.0, 334.7, 92.1, 337.2, "E", level=2.5)


def arc(t, r, a0, a1, h, lv, c, src, color="#e4e4e4", **k):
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


KC = (26.5, 278.6)
arc("off", 9.6, -22, 6, 2.2, 18.5, KC, "E+KNOB")
arc("on", 9.6, 102, 126, 2.2, 18.5, KC, "E+KNOB")
arc("power", 9.8, 246, 198, 2.4, 18.5, KC, "E+KNOB", reads="from outside")
P.print(
    "printed_path",
    [28.4, 268.6, 36.3, 279.0],
    "A+KNOB",
    points=[
        [round(26.5 + 9.6 * math.sin(math.radians(a)), 2), round(278.6 - 9.6 * math.cos(math.radians(a)), 2)]
        for a in range(12, 91, 6)
    ],
    line_mm=0.45,
    level=18.5,
    color="#e4e4e4",
    note="arc with an arrow head at each end and a short mark in its middle",
)
P.print(
    "printed_line",
    [33.6, 271.8, 34.9, 273.0],
    "A+KNOB",
    points=[[34.06, 272.69], [34.85, 272.08]],
    line_mm=0.3,
    level=18.5,
    color="#e4e4e4",
    note="small mark in the middle of the arc",
)
for a, s in ((8, 1), (94, -1)):
    t = lambda r, b: [round(26.5 + r * math.sin(math.radians(b)), 2), round(278.6 - r * math.cos(math.radians(b)), 2)]
    pts = [t(9.6, a), t(10.4, a + 9 * s), t(8.8, a + 9 * s)]
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        "KNOB",
        icon="arrow head",
        outline=pts,
        level=18.5,
        color="#e4e4e4",
    )
AD = (415.4, 95.2)
arc("anti-skating", 7.8, 82, 172, 2.2, 18.2, AD, "C", reads="from inside")
r2 = lambda r, a, c=AD: [round(c[0] + r * math.sin(math.radians(a)), 2), round(c[1] - r * math.cos(math.radians(a)), 2)]
P.print(
    "printed_dots",
    [
        round(r2(9.0, 53.5)[0] - 0.75, 2),
        round(r2(9.0, 53.5)[1] - 0.75, 2),
        round(r2(9.0, 53.5)[0] + 0.75, 2),
        round(r2(9.0, 53.5)[1] + 0.75, 2),
    ],
    "C",
    points=[r2(9.0, 53.5)],
    dot_mm=1.5,
    level=18.2,
    color="#e4e4e4",
)
for k in range(5, 31):  # 0.5 to 3.0, a mark every 0.1, 6.4 degrees apart
    a = 367 - 6.38 * (k - 5)
    b, e = r2(6.6 if k % 5 == 0 else 7.9, a), r2(9.3, a)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "C",
        points=[b, e],
        line_mm=0.3,
        level=18.2,
        color="#e4e4e4",
    )
for t, a, q in (("0", 55.0, 5.7), ("1", 338.0, 4.2), ("2", 274.0, 4.2), ("3", 208.0, 4.2)):
    arc(t, q, a - 10, a + 10, 1.9, 18.2, AD, "C")
WC = (376.9, 88.8)
for k in range(13):  # height scale, marks every 0.5 mm; measured at 0, 1, 2, 3, 5
    a = 219.0 - 15.175 * k
    b, e = r2(35.9, a, WC), r2(37.5, a, WC)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        "C",
        points=[b, e],
        line_mm=0.45,
        level=6.0,
        color="#e4e4e4",
    )
    if k % 2 == 0:
        arc(str(k // 2), 40.0, a - 1.5, a + 1.5, 2.1, 6.0, WC, "C", reads="from outside")
arc("LOCK", 2.9, 300, 420, 1.3, 12.7, (395.6, 80.0), "C+HWEIGHT", color="#5a5a58")
zr = lambda v: round(FH + v, 2)
P.print(
    "printed_text",
    [285.6, zr(-23.2), 330.0, zr(-20.8)],
    "REAR",
    face="rear",
    text="MODEL SL-1200MK2",
    size_mm=2.4,
    color="#d8d8d8",
)
P.print(
    "printed_text",
    [262.0, zr(-26.4), 304.0, zr(-24.0)],
    "REAR",
    face="rear",
    text="DIRECT DRIVE TURNTABLE SYSTEM",
    size_mm=2.0,
    color="#d8d8d8",
)
P.print(
    "printed_text",
    [262.0, zr(-32.4), 330.0, zr(-29.4)],
    "REAR",
    face="rear",
    text="POWER SOURCE : AC 120V 60Hz 14W",
    size_mm=2.0,
    color="#d8d8d8",
)
P.print(
    "printed_text",
    [250.0, zr(-37.4), 330.0, zr(-35.6)],
    "REAR",
    face="rear",
    text="Matsushita Electric Industrial Co., Ltd.   Made in Japan",
    size_mm=1.6,
    color="#d8d8d8",
)

# ---- cameras, spare parts, gaps ------------------------------------------------------------------------------------------
for k in "ABCDE":
    P.camera_file(
        k,
        f"work/cam-{k}.json",
        k,
        dict(
            A="arm on the record, light raised",
            B="arm on the record, light raised",
            C="arm on the record, arm height set about 4 mm up",
            D="arm on the record",
            E=None,
        )[k],
    )
for k, n in dict(
    cabinet="SFAC122-01",
    base="SFAU122-01",
    foot="SFGC122-02E",
    bottom_screw="XTN3+25BFZ",
    hinge_holder="SFUM170-07",
    name_plate="SFNN122M01",
    audio_cable="SFDH360M01",
    earth_wire="SFEL028-01E",
    platter="SFTE172-01Z",
    platter_mat="SFTG172-01",
    power_cap="SFKT122-01",
    power_sleeve="SFKK122-01E",
    start_cap="SFKT015-06",
    speed_key="SFKT015-01E, SFKT015-02E",
    light_plate="SFUM172-04",
    ep_adaptor="SFWE010",
    pitch_plate="SFKK122-03",
    pitch_cap="SFKT122-02",
    arm_well="SFPZB12203",
    height_ring="SFPKB17201S",
    arm_base="SFPKD17203",
    height_lock="SFPZB17202",
    antiskate_dial="SFPAB17206",
    lifter_bar="SFPRT18201K",
    cue_lever="SFPAB13202",
    arm_bracket="SFPKD12201",
    arm_tube="SFPAM18201K",
    headshell="SFPCC31001K",
    counterweight="SFPWG17201K",
    arm_rest="SFPRT17201K",
    dust_cover="SFAD122-01A",
    cover_hinge="SFAT122-01A",
).items():
    P.parts[k]["maker_part_no"] = n  # parts list, SM15
P.gaps = [
    "The height above the desk is good to 2 mm only: the feet turn, every end view stands on a soft towel, and the manual gives no height without the cover.",
    "Depth of the frames round the start button and the speed keys, height of the adaptor, depth of the field and ribs of the underside and of the transformer bulge are estimates.",
    "The tonearm was measured on three units with the arm at different heights (0 to 4 mm); places in plan agree within 1 to 3 mm, the gimbal was seen at three different turns.",
    "The arm rest and its clamp have no straight front picture: outlines are fitted by eye.",
    "Lengths of the three cables are not published in the pages at hand.",
    "No cartridge is supplied: the pictures show different makes, so none is built.",
    'ifixit.com offers the service manual as a web page only; audiolights.gr, hifi-wiki.com, radiomuseum.org, vinylengine.com, technics.com, ebay.com and guitarcenter.com refuse automatic access, so they were left alone; two Wikimedia pictures answered "too many requests", their links are in images.json.',
    "SL-1210MK2: same shapes in black, checked on one picture from above; its own part numbers are in the supplement.",
]
P.brief = dict(
    summary="Direct drive turntable in blasted silver on a black rubber base, with an S-shaped tonearm in a round black well, a red strobe lamp in the side of the power knob and a clear cover with a dome.",
    start_from="The SL-1200MK7 and SL-1200GR2 builds in this repo: same maker, same layout. All numbers here come from pictures and manuals of the MK2 itself and replace theirs.",
    new_shapes=[
        "Cabinet with two wells that run into each other and two notches in the rear edge.",
        "Start button as a big brushed plate in a black frame, two slim silver keys in a common frame.",
        "Pitch slider in a sunk trough beside a level strip with the scale; silver cap with hollow flanks.",
        "Raised stylus light tube beside its release pin in a slot-shaped plate.",
        "Arm bracket as an open arch, gimbal frame with a cross tube, curved lifter bar, spoon-shaped cue lever.",
        "Headshell with three round holes, two slots and an arched finger lift.",
        "Hinge holders of three steps with leather grain.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the pivot at x 375.6, y 88.5; the stylus is 230 mm from it.",
    "Turning the height ring lifts base, arm and weight together by up to 6 mm.",
    "The stylus light springs up when its pin is pressed and is pushed down by hand.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
