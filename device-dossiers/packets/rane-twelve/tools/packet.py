"""RANE TWELVE packet, first run of 2018. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("rane-twelve", raw=os.environ.get("RAW", "/home/user/raw/rane-twelve"), kit=KIT)
V11, V12 = "manual/rukovodstvo_polzovatelya_rane_twelve.pdf", "manual/Twelve-UserGuide-v1.2.pdf"
P.source("M3", V11, page=3, title="User guide v1.1 (December 2017, first run) p.3: what is in the box")
P.source("M4", V11, page=4, title="User guide v1.1 p.4: how platter, slip mat, disc, adapter and screw go together")
P.source("M6", V11, page=6, title="User guide v1.1 p.6: top view with numbered controls")
P.source("M7", V11, page=7, title="User guide v1.1 p.7: what each control does")
P.source(
    "M1",
    V11,
    page=8,
    title="User guide v1.1 p.8: rear elevation of the first run, vector drawing at 1.196 mm per pt",
    tag="drw",
    tol=0.15,
)
P.source("G5", V12, page=5, title="User guide v1.2 p.5: plan and right side, vector drawing", tag="drw", tol=0.25)
P.source("G6", V12, page=6, title="User guide v1.2 p.6: plan of the top, vector drawing at 2.382 mm per pt", tag="drw", tol=0.1)
P.source("G8", V12, page=8, title="User guide v1.2 p.8: underside of the later run with its recessed sockets", tag="drw", tol=0.3)
P.source("G34", V12, page=34, title="User guide v1.2 p.34: specifications")
P.source("DATA", "manual/37928-TwelveDataSheet.pdf", page=1, title="Data sheet of the later run: what is new")
P.source("TOP", "sera_rane-twelve-top-down-flat-xl.jpg", title="Maker render, straight from above, lights on, 2.42 px per mm")
P.source(
    "HERO", "sera_rane-twelve-top-down-angle-xl.jpg", title="Maker render, three-quarter view from the front left, lights on"
)
P.source("REAR", "sera_rane-twelve-reverse-xl.jpg", title="Maker picture, low rear view, 4.31 px per mm")
P.source("PAIR", "sera_battle-ready-xl.jpg", title="Maker picture, two units with a mixer from the front")
B = lambda key, end, title: P.source(key, end, title=title)
B("B01", "googleapis_01_Rane_Twelve_Teaser.jpg", "Review photo: three-quarter view from the right, lights on")
B("B04", "googleapis_04_Rane_Twelve_Front.jpg", "Review photo: straight on the front")
B("B05", "googleapis_05_Rane_Twelve_Top_ohne_Vinyl.jpg", "Review photo: from above with the bare platter")
B("B06", "googleapis_06_Rane_Twelve_Top.jpg", "Review photo: from high in front, lights off")
B("B08", "googleapis_08_Rane_Twelve_Plattenteller.jpg", "Review photo: underside of the platter")
B("B09", "googleapis_09_Rane_Twelve_Vinyl.jpg", "Review photo: underside of the control disc")
B("B10", "googleapis_10_Rane_Twelve_Branding.jpg", "Review photo: side wall close up")
B("B11", "googleapis_11_Rane_Twelve_Start_Stop.jpg", "Review photo: dial, START STOP and dots close up")
B("B12", "googleapis_12_Rane_Twelve_Strip.jpg", "Review photo: touch strip and keys close up")
B("B13", "googleapis_13_Rane_Twelve_Pitch.jpg", "Review photo: pitch fader close up")
B("B14", "googleapis_14_Rane_Twelve_Back.jpg", "Review photo: rear from above")
B("B15", "googleapis_15_Rane_Twelve_Lieferumfang.jpg", "Review photo: all supplied parts, unit without platter")
S_ = lambda key, n, title: P.source(key, f"co_RANE_TWELVE_{n}.jpg", title=title)
S_("S11", 11, "Shop photo: rear wall with both cables plugged in")
S_("S12", 12, "Shop photo: rear wall beside the mixer")
S_("S13", 13, "Shop photo: torque switch and USB plug close up")
S_("S14", 14, "Shop photo: touch strip switched off")
S_("S15", 15, "Shop photo: touch strip in needle drop mode")
S_("S16", 16, "Shop photo: touch strip in cue mode, eight colours")
S_("S17", 17, "Shop photo: dial, RPM keys and START STOP lit")
S_("S18", 18, "Shop photo: pitch fader, ticks and arrows")
S_("S19", 19, "Shop photo: front left corner close to the desk")
S_("S20", 20, "Shop photo: control disc lifted off the slotted spindle")
S_("S21", 21, "Shop photo: hex key in the screw of the adapter")
S_("S22", 22, "Shop photo: adapter and spindle from above")
B("WELL", "digitaldjtips_Twelve-Recall.jpg", "Review photo: unit without platter, seen into the well")
B("PRF", "zzounds_Twelve_Front_Media8x10-c772382f05c541e859340edf30acaa81.jpg", "Maker press photo, straight on the front")
B("PRL", "zzounds_Twelve_LeftSide_Media8x10-c7f21e3e47f345c2ccf7312a5f234f46.jpg", "Maker press photo, straight on the left side")
B(
    "PRR",
    "zzounds_Twelve_RightSide_Media8x10-ca4c1050d96c2cd990dbaa79bbee45f8.jpg",
    "Maker press photo, straight on the right side",
)
B("PRB", "zzounds_Twelve_Rear_Media8x10-dc603936a3183fdcc9003a7049567347.jpg", "Maker press photo, rear of the later run")
B(
    "PRT",
    "zzounds_Twelve_Ortho_Media8x10-91b8fb70b38f5d6b8813f512797546e8.jpg",
    "Maker press photo, straight from above, later run",
)
B("SPF", "bigcommerce_TWMT123060201__82225.1673539079.png", "Spare part picture: metal foot TWMT123060201 from above")
B("SPF2", "bigcommerce_TWMT123060201_2__80603.1673539079.png", "Spare part picture: the same foot from below")
B("SPD", "bigcommerce_NP612RAN38__85298.1568313411.jpg", "Spare part picture: black acrylic disc of the later run")
B(
    "SPA",
    "bigcommerce_TWMT120442502__06795.1567611884.jpg",
    "Spare part picture: quick release adapter with plate and three screws",
)
B("SPA2", "bigcommerce_TWMT120442502__92843.1640719238.jpg", "Spare part picture: quick release adapter, side with the button")
B("SPC", "bigcommerce_MT322031102__63069.1577127633.jpg", "Spare part picture: chrome sleeve of the motor dial")
B(
    "GCR",
    "guitarcenter_000000121230396-03-600x600.jpg",
    "Used unit: sockets on the rear wall together with the black acrylic disc",
)
B("WHITE", "djbooth_rane12.jpg", "Maker picture with the white acrylic disc, 2700 px")
B("VREAR", "virtualdj_REAR.png", "Software maker's drawing of the rear wall with numbered sockets")
B(
    "SPS",
    "bigcommerce_TWPT0710630704__03641.1673538968.png",
    "Spare part picture: START STOP key on its own, from the front and a little above",
)
B("SPH", "bigcommerce_MT3540202__38081.1721762564.png", "Spare part picture: brass shaft of the motor dial")
B("SPM", "bigcommerce_MD996YAH01__59415.1662126742.jpg", "Spare part picture: motor from above")
B("PTOP", "pcdn_twelve-top.jpg", "Maker render of the first run, straight from above, lights off, 3.05 px per mm")
B("UA_T", "yimg_i-img1200x674-178970795088662mlfgg4081.jpg", "Used unit A, first run: from above without the control disc")
B("UA_R", "yimg_i-img1200x674-17897079300466i5r9xi35.jpg", "Used unit A, first run: rear wall straight on")
B("UA_E", "yimg_i-img1200x674-17897079509005yb6rd04081.jpg", "Used unit A, first run: right side straight on")
B("UA_L", "yimg_i-img1200x674-178970795698629uuwvb7179.jpg", "Used unit A, first run: left side straight on")
B("UA_F", "yimg_i-img1200x674-17897079628794wiir5636.jpg", "Used unit A, first run: front straight on")
B("UA_A", "yimg_i-img1200x675-17897079288652zdbngt63888.jpg", "Used unit A, first run: three-quarter view")
B("UA_P", "yimg_i-img1200x675-178970792430194ys3rz9557.jpg", "Used unit A, first run: supplied parts")
B("UB_T", "yimg_i-img1200x675-178970794956453vu65f20216.jpg", "Used unit B, first run: from above without the control disc")
B("UB_R", "yimg_i-img1200x675-17897079616022yyz8u944689.jpg", "Used unit B, first run: rear wall straight on")
B("UB_F", "yimg_i-img1200x675-17897079273377c5iwn435.jpg", "Used unit B, first run: front straight on")
B("UB_E", "yimg_i-img1200x675-178970793170014rvzta673.jpg", "Used unit B, first run: right side straight on")
B("UB_L", "yimg_i-img1200x675-17897079372089yeofse7964.jpg", "Used unit B, first run: left side straight on")
B("UB_P", "yimg_i-img1200x675-17897079495803wpud3g20216.jpg", "Used unit B, first run: supplied parts")
B("U1", "yimg_i-img675x1200-179605236755140noemq36.jpg", "Used unit of the later run: whole underside, nearly straight")
B("U2", "yimg_i-img675x1200-17960523675668vkn3ao36.jpg", "Used unit of the later run: whole underside, second picture")
B("UC_R", "yimg_i-img1200x675-17960523675364t07g8v36.jpg", "Used unit of the later run: plain rear wall")
B("UC_D", "yimg_i-img1200x675-17960523676365gqunof36.jpg", "Used unit of the later run: motor dial and START STOP")
T, R, S5 = P.drawing("work/top.json", "G6"), P.drawing("work/rear1.json", "M1"), P.drawing("work/side.json", "G5")
m1 = lambda v, how=None, tol=0.15: drw(v, "M1", how, tol)
g6 = lambda v, how=None, tol=0.1: drw(v, "G6", how, tol)
g5 = lambda v, how=None, tol=0.25: drw(v, "G5", how, tol)
ph = lambda v, src, how=None, tol=0.3: photo(v, src, how, tol)
r3 = lambda L: [[round(float(q), 3) for q in p] for p in L]

# ---- body ----------------------------------------------------------------------------------------------------------------
W = m1(370.0, "over the folded sides; the plate on top is 368.5 wide")
D = g6(412.5, "front to rear")
H = m1(87.9, "top face above the desk, 87.96 in the drawing; 21 printed words in the maker's angled picture agree", 0.1)
HH = 87.9
up = lambda z: round(float(z) - HH, 3)  # height above the top face
CX, CY = g6(185.0, "platter circles"), g6(229.265, "platter circles; 1,900 strobe dots in three photos give 185.02, 229.18")
FEET = [(m1(a, "foot in the rear elevation"), g5(b, "foot in the side view")) for b in (43.1, 378.3) for a in (39.5, 330.5)]
P.identity = dict(
    brand="RANE",
    model="TWELVE",
    maker="Rane / inMusic Brands",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2018, "M1", "the guide of the first run is dated December 2017, shops had it from spring 2018"),
    status="replaced by the TWELVE MKII",
    naming='Show as "in the style of a motorised battle deck controller"; never as the maker\'s product.',
    colours=["black"],
    variants=[
        "This packet builds the FIRST RUN (guide v1.1, review and shop photos of 2018): sockets on the rear wall, vinyl control disc of 300.8 mm with a paper label, adapter of 38.0 x 8.0 mm held by a grub screw, slotted spindle whose tip is 121.3 mm above the desk.",
        "In between: a used unit (Guitar Center pictures) has the sockets on the rear wall and the black acrylic disc.",
        "LATER RUN (guide v1.2, data sheet, press photos): plain rear wall, the same three sockets in a recess under the case (recess x 84 to 288, y 24 to 116 on two photos from below, 116.4 and 84.7 to 285.2 in the guide; eight sunk screws round it at x, y 116.7,20.2  78.5,54.2  78.5,86.9  97.1,121.3  252.7,16.5  292.5,53.1  292.6,85.7  228.2,119.3; the words USB, HIGH LOW MOTOR TORQUE, AC IN and 100-240V~ 50/60Hz 60W stand printed on the case in front of it, y 119 to 129; inlet plate 33.0 x 40.2, torque switch frame 6.1 x 3.2, USB-B 13.6 x 12.2), black acrylic disc with raised rings and one long white stripe, quick release adapter, spindle tip 117.8 mm above the desk.",
        "A white acrylic disc was sold as well (maker picture of 2700 px). Case, plate, keys, strip, fader, dial and platter are the same in all of them.",
    ],
)
P.body(
    W,
    D,
    H,
    m1(20.17, "desk to the underside of the case"),
    corner_r=g6(1.5, "corners of the top plate"),
    published=dict(
        width_mm=pub(
            368, "G34", '"width x depth x height 14.5 x 16.25 x 3.5 in / 368 x 413 x 90 mm": the first number is the width'
        ),
        depth_mm=pub(413, "G34"),
        height_mm=pub(90, "G34", "case on its feet with the highest key; dial, disc and spindle stand higher"),
        weight_kg=pub(9.3, "G34", "20.5 lb"),
    ),
    measured=dict(
        top_plate_width_mm=g6(368.5, "centred, from x 0.75 to 369.25"),
        case_underside_above_desk_mm=m1(20.17),
        platter_top_above_desk_mm=m1(99.94),
        disc_top_above_desk_mm=m1(103.34),
        dial_rim_above_desk_mm=m1(110.03),
        adapter_top_above_desk_mm=m1(111.33),
        spindle_tip_above_desk_mm=m1(121.29, "overall height; the same on three real photos"),
    ),
    feet=dict(
        count=4,
        dia_mm=60.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=60.0,
        shape="turned metal foot: smooth cylinder above, knurled ring below, dark pad of 39.5 mm under it",
    ),
    engine=dict(
        body_color="#1b1b1d",
        face_color="#1b1b1d",
        top_color="#242426",
        legend_color="#e9eaec",
        legend_dim_color="#585c66",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="case", material="steel sheet, 2 mm (est)", finish="black fine-textured paint", color="#1b1b1d", src="B10"),
    dict(
        part="top plate",
        material="steel sheet, 1.5 mm (est)",
        finish="dark grey fine-textured paint with a faint metallic grain, white and grey printing",
        color="#242426",
        src="B12",
    ),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned lip and shoulder, black cone with raised bright dots, satin black top a little lighter than the top plate",
        color="#c9cacc",
        src="B05+UA_T",
    ),
    dict(part="keys", material="translucent white plastic", finish="satin", color="#e6ebec", src="B12"),
    dict(part="fader cap", material="plastic", finish="satin silver, black groove", color="#d7d8da", src="B13"),
]
P.specs = dict(
    drive="quartz direct drive motor",
    speeds="33 1/3 and 45 rpm",
    pitch_range_pct="+-8, +-16, +-50",
    torque_high_kgfcm="5.0 at start",
    torque_low_kgfcm="3.2 at start",
    start_time_s="below 0.4",
    brake="electronic",
    platter="die-cast aluminium, 332 mm",
    ticks_per_turn=3600,
    usb="1 type B",
    power="IEC inlet, 100-240 V AC, 60 W",
    tonearm="none; the touch strip takes its place",
    weight_kg=9.3,
)
P.io = [
    dict(panel="rear", what="IEC power inlet with rocker switch", count=1),
    dict(panel="rear", what="motor torque switch HIGH/LOW", count=1),
    dict(panel="rear", what="USB type B", count=1),
]
P.check("width: top plate against the published width", 368.5, 368, "G34", 0.5)
P.check("depth: top plate against the published depth", 412.5, 413, "G34", 0.5)
P.check("height: START STOP key above the desk against the published height", 90.0, 90, "G34", 0.7)
P.check("platter diameter in the plan", 332.03, 332, "G34", 0.1)
P.check("strobe row 3 for 33 1/3 rpm under 100 flashes a second: dots", 180, 100 * 60 / (100 / 3), "G6", 0.1)
P.check("spindle tip above the desk: real photo 04 against the drawing", 121.3, 121.29, "B04", 0.7)
P.check("key rim above the desk: real photos against the drawing", 89.55, 89.54, "B06+B12", 0.2)
P.check("x of the TORQUE lettering: review photo of the rear against the drawing", 292.05, 292.04, "B14", 0.1)
P.check("fader: way between both drawn ends of the lever against the printed scale", 100.0, 100.0, "M1", 0.2)

# ---- case ----------------------------------------------------------------------------------------------------------------
Z0, ZT, SH, BR = 20.17, 86.44, 2.0, 2.25  # underside of the case, top of the folded edges, sheet, outer bend radius
TT = round(ZT - Z0, 3)


def bend(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3),
        ]
        for k in range(n + 1)
    ]


mir = lambda L: [[-a, b] for a, b in L[::-1]]
OUTER = [[171.4, TT]] + bend(185 - BR, TT - BR, BR, 90, 0) + bend(185 - BR, BR, BR, 0, -90)
INNER = r3([[185 - BR, SH], [183, BR], [183, TT - BR], [185 - BR, TT - SH], [171.4, TT - SH]])
TRAY = OUTER + mir(OUTER) + mir(INNER) + INNER
CHEEK = (
    [[171.4, TT]]
    + bend(185 - BR, TT - BR, BR, 90, 0)
    + r3([[185, BR], [183, BR], [183, TT - BR], [185 - BR, TT - SH], [171.4, TT - SH]])
)
SL = round(81.5 - Z0, 3)  # the four corner slots end here
YR = -206.25  # rear edge from the middle of the case
WALL_LOW = [[a + YR, b] for a, b in bend(BR, BR, BR, -90, -180) + [[0, SL], [SH, SL], [SH, BR], [BR, SH]]]
WALL_TOP = [
    [a + YR, b]
    for a, b in [[0, SL]] + bend(BR, TT - BR, BR, 180, 90) + [[13.6, TT], [13.6, TT - SH], [BR, TT - SH], [SH, TT - BR], [SH, SL]]
]
GROOVES = [(y, z) for z in (71.7, 53.2, 34.7) for y in (76.75, 335.75)]
cut_rear = lambda x, z, w, h, r=0.3: dict(
    box=[w, h, 8], r=r, at=[round(x - 185, 3), YR + 5, round(z - Z0, 3)], axis=[0, -1, 0], cut=True
)
P.part(
    "case_shell",
    "Case, folded from one sheet",
    "chassis",
    dict(w=W, d=D, h=m1(66.27, "from 20.17 to the folded edges at 86.44")),
    dims=dict(
        sheet=m1(2.0, "inner and outer line of both sides"),
        bend_r=m1(2.25, "top bend; the lower one is the same within 0.2"),
        side_edge_inner_x=m1(13.6, "the sides fold inward under the plate"),
        rear_wall_x0=m1(2.2),
        rear_wall_x1=m1(367.8),
        corner_slot_w=m1(1.9, "relief slots beside the four corners"),
        corner_slot_bottom_z=m1(81.5),
        corner_tab_x0=m1(358.1),
        corner_tab_x1=m1(366.9),
        corner_tab_top_z=m1(84.35),
        groove_h=g5(5.0, "outer line, round ends"),
        groove_floor_h=g5(3.5, "inner line"),
        groove_depth=est(0.8, "flanks are 0.75 wide in the drawing; they look like 45 degrees in the close-up", 0.4),
        groove_len=g5(118.0),
        groove_rear_y0=g5(17.7),
        groove_rear_y1=g5(135.8),
        groove_front_y0=g5(276.8),
        groove_front_y1=g5(394.7),
        groove_z_top=g5(71.7),
        groove_z_mid=g5(53.2),
        groove_z_low=g5(34.7),
    ),
    profile=dict(
        kind="solids",
        base="20.17 above the desk",
        solids=[dict(pts=WALL_LOW, d=365.6, turn=90), dict(pts=WALL_TOP, d=342.4, turn=90)]
        + [dict(box=[8.8, 2.0, 2.85], at=[s * 177.5, YR + 1.0, SL]) for s in (-1, 1)]
        + [cut_rear(330.44, 51.09, 29.6, 36.6), cut_rear(292.0, 43.24, 6.0, 3.2), cut_rear(266.6, 44.98, 13.6, 12.17)]
        + [
            dict(pts=TRAY, d=round(412.5 - BR, 3), at=[0, BR / 2, 0]),
            dict(pts=CHEEK, d=BR, at=[0, YR + BR / 2, 0]),
            dict(pts=mir(CHEEK), d=BR, at=[0, YR + BR / 2, 0]),
        ]
        + [
            dict(
                inset=[[0.75, 0], [0, 0.8], [0, 2.0]],
                w=118.0,
                d=5.0,
                r=2.5,
                at=[s * (185 - 0.8), round(y - 206.25, 3), round(z - Z0, 3)],
                axis=[s, 0, 0],
                cut=True,
            )
            for s in (-1, 1)
            for y, z in GROOVES
        ],
        c="drw",
        src="M1+G5",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="steel sheet, 2 mm (est)",
    colour="#1b1b1d",
    finish="black fine-textured paint",
    detail=[
        "One sheet: bottom, both sides and rear wall. Sides and rear wall fold inward at the top with a small round bend; the plate lies on these edges and stays 0.75 inside the sides.",
        "Each side has three rows of two grooves with round ends and a flat floor. Between them lies the zone of the maker logo, a white inlay about 0.4 deep: keep it blank.",
        "Beside each rear corner the top edge has two narrow slots; at the lower rear corners a small half-moon relief is left between side and rear wall.",
        "The case is open at the front: the front wall is a plate of its own.",
    ],
    refs=[
        ("M1", "rear elevation: sheet, bends, slots and every opening"),
        ("G5", "right side with six grooves and the logo zone"),
        ("B10", "grooves, inlay, folded edge close up"),
        ("REAR", "rear wall"),
        ("PRR", "right side straight on"),
        ("PRL", "left side straight on"),
        ("UA_R", "used unit: rear wall straight on"),
        ("UB_R", "a second used unit: rear wall"),
        ("UA_E", "used unit: right side"),
        ("UA_L", "used unit: left side"),
        ("U1", "underside, later run"),
    ],
    build=[
        "Tray with folded edges from the front outline.",
        "Rear wall with its upper fold; cut the three openings.",
        "Press the twelve grooves into the sides.",
    ],
    unknown=[
        "underside of the first run: only units of the later run were photographed from below; whether the first run has vents or a sunk field there is not known",
        "inside: boards, power supply and stiffeners",
    ],
)
TF = round(ZT - 22.9, 3)
SF = round(81.5 - 22.9, 3)
FOLD = (
    [[1.0, SF]]
    + bend(1.0 - BR, TF - BR, BR, 0, 90)
    + r3([[-12.6, TF], [-12.6, TF - SH], [1.0 - BR, TF - SH], [-1.0, TF - BR], [-1.0, SF]])
)
P.part(
    "front_wall",
    "Front wall",
    "panel",
    dict(
        w=ph(365.6, "B04+HERO", "x 2.2 to 367.8, like the rear wall", 0.4),
        d=est(2.0, "same sheet as the case", 0.5),
        h=ph(63.54, "B04", "from 22.9 to the fold under the plate", 0.4),
    ),
    dims=dict(
        set_in=ph(0.9, "B04+B01", "behind the front edge of the sides", 0.3),
        corner_r=ph(0.8, "B04", "lower corners", 0.3),
        gap_below=ph(1.4, "B04", "dark gap above the edge of the bottom sheet", 0.3),
        logo_zone_w=ph(111.4, "B04", "white inlay, keep blank", 0.4),
        logo_zone_h=ph(40.5, "B04", "white inlay, keep blank", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="lower edge, 22.9 above the desk",
        solids=[dict(box=[365.6, SF, 2.0], r=0.8, at=[0, -1.0, SF / 2], axis=[0, 1, 0]), dict(pts=FOLD, d=342.4, turn=90)]
        + [dict(box=[8.8, 2.0, 2.85], at=[s * 177.5, 0, SF]) for s in (-1, 1)],
        c="photo",
        src="B04+B01",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#1b1b1d",
    finish="black fine-textured paint",
    detail=[
        "A separate plate let in between the sides, 0.9 behind their front edges; a fine dark gap runs round it.",
        "Its middle carries the maker logo as a white inlay: keep the zone blank.",
    ],
    refs=[
        ("B04", "straight on: edges, gap and logo zone"),
        ("PRF", "the same in the press photo"),
        ("S19", "front left corner: how the plate is let in"),
        ("HERO", "from above"),
        ("UA_F", "used unit: straight on"),
        ("UB_F", "a second used unit"),
    ],
    build=["Flat plate with a fold at the top, set between the sides."],
    unknown=["how it is fixed; one screw under the front edge most likely holds its lower fold"],
)
P.part(
    "top_plate",
    "Top cover plate",
    "plate",
    dict(w=g6(368.5), d=D, h=m1(1.46, "from 86.5 to 87.96")),
    dims=dict(corner_r=g6(1.5), edge_chamfer=m1(0.25), screws=g6(10, "count", 0)),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#242426",
    finish="dark grey fine-textured paint with a faint metallic grain; white and grey printing",
    detail=[
        "One flat plate, fixed with ten sunk black screws.",
        "Openings: platter 334.8, eight square keys, two RPM keys, START STOP, motor dial 31.8, the slit of the pitch fader, the touch strip and three small lights.",
    ],
    refs=[
        ("G6", "outline and every opening"),
        ("M1", "thickness and height"),
        ("TOP", "printing and colours"),
        ("B12", "surface close up"),
    ],
    build=["Flat plate.", "Cut every opening from assembly.json.", "Print the legends."],
)
P.part(
    "plate_screw",
    "Screw of the top plate",
    "screw",
    dict(dia=ph(5.4, "B01+B06+B13", "head", 0.3), h=est(0.5, "height of the head above the underside of the plate", 0.3)),
    dims=dict(
        opening_dia=ph(7.2, "B01+B06+B13", "pressed dish in the plate", 0.3),
        head_z=ph(86.9, "B01+B06", "head above the desk", 0.3),
        cross_w=ph(2.9, "B13", "cross recess", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate, 86.44",
        solids=[
            dict(rz=[[1.0, -0.6], [3.6, -0.6], [3.6, 1.46], [2.75, 0.44], [1.0, 0.44], [1.0, -0.6]], colour="#242426"),
            dict(cyl=[5.4, 0.9], bevel=0.15, at=[0, 0, -0.4], colour="#141415"),
            dict(box=[2.9, 0.7, 0.6], at=[0, 0, 0.1], cut=True),
            dict(box=[0.7, 2.9, 0.6], at=[0, 0, 0.1], cut=True),
        ],
        c="photo",
        src="B01+B06+B13",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[
        ("G6", "ten places"),
        ("B13", "screw in its dish"),
        ("B10", "dish at the edge of the plate"),
        ("B06", "four of them"),
        ("UA_T", "used unit: all ten"),
    ],
    build=["Countersunk dish in the plate, flat black cross-head screw in it, about 1 mm below the face."],
    unknown=["thread"],
)
KNURL = [
    dict(
        r=29.8,
        count=66,
        dia=1.15,
        top_dia=0.35,
        z=round(1.0 + 0.92 * k, 3),
        lean_deg=90,
        rise=0.25,
        first_deg=round(360 / 66 / 2 * (k % 2), 3),
    )
    for k in range(8)
]
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=m1(60.0), h=m1(18.57, "from 1.6 to the case at 20.17")),
    dims=dict(
        knurl_bottom_z=m1(2.1),
        knurl_top_z=m1(9.47),
        waist_dia=m1(59.2, "groove between knurl and cylinder"),
        waist_z=m1(10.1),
        cylinder_bottom_z=m1(10.96),
        edge_chamfer=m1(0.5),
        knurl_count_round=m1(66, "diamonds round the ring", 1),
        knurl_rows=m1(8, "rows of diamonds", 0),
        knurl_height=m1(0.25, "they stand out of the ring", 0.1),
        top_recess_dia=ph(32.3, "SPF", "round recess in the top; share of the 60 mm", 1.0),
        top_recess_depth=ph(4.8, "SPF", "the same", 0.8),
        boss_dia=ph(18.9, "SPF", "round boss in the recess", 0.8),
        stud_dia=ph(6.0, "SPF", "threaded stud, M6 by its look", 0.6),
        stud_len=ph(20.0, "SPF", "above the boss", 3),
    ),
    profile=dict(
        kind="solids",
        base="1.6 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [29.5, 0],
                    [29.85, 0.5],
                    [29.85, 7.87],
                    [29.5, 8.0],
                    [29.5, 9.3],
                    [30.0, 9.36],
                    [30.0, 18.07],
                    [29.5, 18.57],
                    [16.15, 18.57],
                    [16.15, 13.8],
                    [9.45, 13.8],
                    [9.45, 18.5],
                    [0, 18.5],
                ]
            ),
            dict(rz=[[28, 7.87], [29.85, 7.87], [29.6, 8.2], [29.6, 9.2], [30.0, 9.4], [28, 9.4]], colour="#d3d4d6", metal=True),
            dict(cyl=[6.0, 20.0], at=[0, 0, 18.5], bevel=0.6, colour="#1a1a1b"),
        ],
        dots=KNURL,
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="foot", dot_color="#2a2a2c"),
    material="aluminium (est)",
    colour="#1c1c1e",
    finish="black anodised, satin; the narrow step between cylinder and knurl is turned bright",
    detail=[
        "Smooth cylinder above, a ring with small diamonds below; between them a narrow step cut bright, seen as a fine silver line.",
        "A threaded stud goes up into the case; the foot turns to level the unit.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M1", "outline and knurl of two feet"),
        ("G5", "from the side"),
        ("B04", "real unit from the front"),
        ("S19", "close up"),
        ("SPF", "the foot on its own from above"),
    ],
    build=["Revolve the profile.", "Raise the eight rows of diamonds.", "Keep the narrow step between both bright."],
    unknown=["how far it can be turned out"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=m1(39.5), h=m1(1.6)),
    look=dict(type="foot"),
    material="dark rubber or felt (est)",
    colour="#17171a",
    finish="matt, fine texture",
    refs=[("M1", "pad under the ring"), ("SPF2", "the foot from below"), ("B04", "dark line under the foot")],
    build=["Flat disc in a shallow seat."],
)
P.part(
    "base_screw",
    "Screw under the case",
    "screw",
    dict(dia=m1(5.5, "pan head"), h=m1(2.72, "from 17.45 to the case at 20.17")),
    dims=dict(washer_dia=m1(5.75, "spring washer"), washer_h=m1(0.97)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.75, 0.97], colour="#8c8c8e", metal=True),
            dict(rz=[[0, 0.97], [2.75, 0.97], [2.75, 1.7], [2.35, 2.35], [1.5, 2.65], [0, 2.72]], colour="#3a3a3c", metal=True),
        ],
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3a3a3c",
    finish="plated",
    refs=[
        ("M1", "four heads below the case in the rear elevation"),
        ("U1", "the same four from below, later run"),
        ("U2", "second picture"),
        ("G8", "screws on the underside of the later run"),
    ],
    build=["Pan head on a spring washer."],
    detail=[
        "They hold the motor. The rear pair is 86.4 apart, the front pair 78.3; all four lie on one circle of about 60.5 round the platter axis."
    ],
)
FROM_LATER = "measured on the underside of the later run; not proven for the first run"
P.part(
    "edge_screw",
    "Screw at the front edge of the underside",
    "screw",
    dict(dia=est(5.6, FROM_LATER, 0.6), h=est(0.3, "flat head, nearly level with the sheet", 0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[("U1", "behind the middle of the front edge"), ("U2", "the same")],
    build=["Flat black cross-head."],
    unknown=["whether the first run has it: the drawing of its rear shows no head there, and a flat one would not show"],
)
LBX, LBY = 177.0, 338.0  # middle of the rating label; on the label own x runs from high x to low x, own y toward the player
lb = lambda L: [[round(LBX - x, 3), round(y - LBY, 3)] for x, y in L]
WH, DK = "#d9d6cc", "#1e1e20"


def frame_(x0, y0, x1, y1, w, r):
    return dict(
        inset=[[0, 0.1], [0, 0.12]],
        w=round(x1 - x0, 2),
        d=round(y1 - y0, 2),
        r=r,
        at=[round(LBX - (x0 + x1) / 2, 3), round((y0 + y1) / 2 - LBY, 3), 0],
        colour=WH,
    ), dict(
        inset=[[0, 0.1], [0, 0.125]],
        w=round(x1 - x0 - 2 * w, 2),
        d=round(y1 - y0 - 2 * w, 2),
        r=max(r - w, 0.05),
        at=[round(LBX - (x0 + x1) / 2, 3), round((y0 + y1) / 2 - LBY, 3), 0],
        colour=DK,
    )


P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=est(98.0, FROM_LATER, 2.5), d=est(108.0, FROM_LATER, 2.5), h=est(0.1, "thin film", 0.05)),
    dims=dict(
        caution_frame_w=est(91.3, FROM_LATER, 1.0),
        caution_frame_d=est(40.6, FROM_LATER, 1.0),
        caution_frame_line=est(0.5, FROM_LATER, 0.2),
        triangle_w=est(18.4, FROM_LATER, 0.5),
        triangle_d=est(16.6, FROM_LATER, 0.5),
        bar_w=est(38.4, FROM_LATER, 0.5),
        bar_d=est(8.0, FROM_LATER, 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[98.0, 108.0, 0.1], r=1.0),
            *frame_(131.3, 348.6, 222.6, 389.2, 0.5, 1.5),
            *frame_(157.8, 351.4, 196.2, 359.4, 0.3, 0.1),
            dict(xy=lb([[157.8, 359.2], [196.2, 359.2], [196.2, 367.2], [157.8, 367.2]]), h=0.03, at=[0, 0, 0.1], colour=WH),
        ]
        + [
            dict(xy=lb(p), h=0.03, at=[0, 0, 0.1], colour=WH)
            for p in ([[207.6, 350.4], [216.8, 367.1], [198.3, 367.1]], [[146.0, 350.2], [155.2, 366.9], [137.1, 366.9]])
        ]
        + [
            dict(xy=lb(p), h=0.02, at=[0, 0, 0.125], colour=DK)
            for p in (
                [[208.6, 352.7], [207.2, 352.7], [208.9, 359.2], [206.7, 358.1], [208.1, 365.4], [205.9, 356.2], [207.7, 357.3]],
                [[146.9, 353.0], [145.3, 353.0], [145.7, 362.9], [146.5, 362.9]],
                [[146.6, 364.1], [145.6, 364.1], [145.6, 365.1], [146.6, 365.1]],
            )
        ],
        c="est",
        src="U1",
        tol=2.5,
    ),
    look=dict(type="label"),
    material="printed film",
    colour=DK,
    finish="satin black, hardly lighter than the case; white print",
    printed=[
        "approval marks (keep blank)",
        "CAUTION / RISK OF ELECTRIC SHOCK / DO NOT OPEN",
        "safety and radio notices in small print",
    ],
    detail=[
        "Every word with its place stands in dossier.json under bottom_panel.",
        "The first run must carry a rating label too; its size and place are taken over from the later run.",
    ],
    refs=[("U1", "whole label"), ("U2", "the same, other light")],
    build=["Thin film, print it from bottom_panel.", "The approval marks and the address stay blank."],
    unknown=["the label of the first run itself"],
)
P.part(
    "serial_sticker",
    "Serial number sticker",
    "label",
    dict(w=est(69.5, FROM_LATER, 1.5), d=est(15.7, FROM_LATER, 1.0), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(bars_w=est(60.0, FROM_LATER, 4), bars_h=est(8.7, FROM_LATER, 0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[69.5, 15.7, 0.1], r=0.8)]
        + [
            dict(box=[w, 8.7, 0.02], at=[round(-29.6 + 59.2 * k / 40, 3), -1.6, 0.1], colour="#1a1a1a")
            for k, w in enumerate([0.5, 1.0, 0.5, 0.5, 1.0] * 8)
        ],
        c="est",
        src="U1",
        tol=1.5,
    ),
    look=dict(type="label"),
    material="white paper sticker",
    colour="#eceae4",
    finish="satin white, black bars",
    printed=["bar code; the number below it is left out"],
    refs=[("U1", "beside the rating label"), ("U2", "the same")],
    build=["White sticker with a made-up bar code."],
    unknown=["whether the first run has it at the same place"],
)

# ---- well and motor ------------------------------------------------------------------------------------------------------
wl = lambda v, how="two photos of the unit without platter, cameras solved", tol=0.5: photo(v, "B15+WELL", how, tol)


def sector(r0, r1, a, mid, n=10):
    L = [
        [r1 * math.sin(math.radians(mid - a + 2 * a * k / n)), -r1 * math.cos(math.radians(mid - a + 2 * a * k / n))]
        for k in range(n + 1)
    ] + [
        [r0 * math.sin(math.radians(mid + a - 2 * a * k / n)), -r0 * math.cos(math.radians(mid + a - 2 * a * k / n))]
        for k in range(n + 1)
    ]
    return r3(L)


STEPS = [(k / 6 + 1 / 12) for k in range(6)]
P.part(
    "platter_well",
    "Motor plate with the pressed well",
    "panel",
    dict(dia=wl(318.2, "fine joint line round the pressed plate"), h=wl(6.1, "from 75.9 to 82.0", 1.0)),
    dims=dict(
        opening_dia=g6(334.8, "opening in the top plate"),
        floor_z=wl(81.5, tol=0.7),
        ring_outer_r=wl(144.35),
        ring_floor_r0=wl(127.1),
        ring_floor_r1=wl(134.5),
        ring_floor_z=wl(77.7, tol=0.7),
        ring_inner_r=wl(117.2),
        inner_floor_z=wl(80.4, tol=0.7),
        recess_r0=wl(61.8),
        recess_r1=wl(100.5),
        recess_half_angle_deg=wl(34.3, tol=1),
        recess_floor_r0=wl(71.7),
        recess_floor_r1=wl(90.0),
        recess_floor_half_angle_deg=wl(27.0, tol=1),
        recess_floor_z=wl(77.4, tol=0.7),
        motor_opening_dia=wl(104.4),
        dimple_r=wl(108.6, "two small round dimples, in front of and behind the motor"),
        dimple_dia=wl(3.6, tol=0.8),
        dimple_depth=est(0.8, "soft shadow only", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="75.9 above the desk",
        solids=[
            dict(
                rz=[
                    [52.2, 0],
                    [127.1, 0],
                    [158.9, 3.9],
                    [158.9, 5.6],
                    [144.35, 5.35],
                    [134.5, 1.7],
                    [127.1, 1.9],
                    [117.2, 4.5],
                    [52.2, 4.5],
                    [52.2, 0],
                ]
            )
        ]
        + [
            dict(
                xy=sector(71.7 - 9.9 * t, 90.0 + 10.5 * t, 27.0 + 7.3 * t, m),
                h=0.62,
                at=[0, 0, round(1.5 + 3.0 * (t - 1 / 12), 3)],
                cut=True,
            )
            for m in (0, 90, 180, 270)
            for t in STEPS
        ]
        + [dict(cyl=[3.6, 2.0], at=[0, s * 108.6, 3.7], cut=True) for s in (-1, 1)]
        + [dict(rz=[[159.3, 4.6], [172.0, 4.6], [172.0, 6.1], [159.3, 6.1], [159.3, 4.6]])],
        c="photo",
        src="B15+WELL",
        tol=0.7,
    ),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#1c1c1e",
    finish="satin black",
    detail=[
        "Only seen with the platter off: a round floor 6 mm below the top face with one wide pressed ring and four sector-shaped recesses at the rear, right, front and left of the motor.",
        "Four bright screws stand between the recesses: they go into the four posts of the motor.",
    ],
    refs=[
        ("B15", "unit without platter"),
        ("WELL", "the same from nearer"),
        ("SPM", "the motor on its own with its four posts"),
        ("M4", "the platter goes down into it"),
    ],
    build=["Revolve the pressed floor.", "Press the four recesses."],
    unknown=["sheet thickness"],
)
P.part(
    "well_screw",
    "Screw of the motor",
    "screw",
    dict(dia=wl(6.0, "bright cross-head", 0.8), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(dish_dia=wl(9.5, "round dish it sits in", 1.0), circle_r=wl(69.3, tol=0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#c4c4c6",
    finish="bright",
    refs=[("B15", "four screws round the motor"), ("WELL", "the same")],
    build=["Pan head with a cross recess."],
    unknown=["thread"],
)
RO = 70.0
P.part(
    "motor_rotor",
    "Motor, rotor",
    "other",
    dict(dia=wl(93.5, tol=0.4), h=est(19.5, "its top lies at 89.5, the skirt goes down behind the well floor", 6)),
    dims=dict(
        top_z=wl(89.5, tol=0.6),
        dish_dia=wl(35.0, "round dish in the middle", 1.5),
        bush_dia=wl(19.6, "brass seat of the spindle", 0.8),
        bush_top_z=wl(82.2, tol=1.0),
        pin_hole_dia=wl(4.75, tol=0.5),
        pin_circle_r=wl(23.5, tol=0.4),
    ),
    profile=dict(
        kind="solids",
        base="70.0 above the desk",
        solids=[dict(rz=[[9.7, 0], [46.75, 0], [46.75, 18.7], [46.0, 19.5], [17.8, 19.5], [9.7, 13.4], [9.7, 0]])]
        + [dict(cyl=[4.75, 9], at=[s * 23.5, 0, 13], cut=True) for s in (-1, 1)]
        + [dict(cyl=[19.4, 12.2], bevel=0.4, colour="#b18f45", metal=True)],
        c="photo",
        src="B15+WELL",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="plated steel, brass seat",
    colour="#cfcfd1",
    finish="polished",
    detail=["A bright flat cup; the platter lies on its top and two pins under the platter drop into its two holes."],
    refs=[("B15", "rotor, brass seat, two holes"), ("WELL", "the same"), ("M4", "the platter pins go into the holes")],
    build=["Revolve the cup, cut two holes, add the brass seat."],
    unknown=["depth of the skirt"],
)
SPB = 82.2
P.part(
    "spindle",
    "Spindle",
    "other",
    dict(dia=m1(7.14), h=m1(33.39, "tip above the top face: from 87.9 to 121.29")),
    dims=dict(
        foot_dia=g6(9.45, "thick lower part; the same ring shows in the photo of the bare platter"),
        foot_top_z=ph(99.5, "B05+B15", "step to the thin part", 0.8),
        straight_top_z=m1(117.72),
        slot_w=ph(3.3, "S20", "flat slot for the screw of the adapter", 0.5),
        slot_h=ph(10.7, "S20", "long slot, z 97.6 to 108.3", 1.0),
        slot_depth=est(1.2, "not seen from the end", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="top face; it goes on down to the brass seat at 82.2",
        solids=[
            dict(
                rz=[[0, SPB - HH], [4.725, SPB - HH], [4.725, up(99.2)], [3.57, up(99.8)]]
                + [[3.57, up(117.72)]]
                + [
                    [round(3.57 * math.cos(math.radians(a)), 3), round(up(117.72) + 3.57 * math.sin(math.radians(a)), 3)]
                    for a in range(10, 91, 10)
                ]
            ),
            dict(box=[3.0, 3.3, 10.7], at=[-3.87, 0, up(97.6)], cut=True),
        ],
        c="drw",
        src="M1+G6",
        tol=0.15,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfcfd1",
    finish="polished",
    detail=[
        "It turns with the motor: the screw of the adapter grips its slot, so the disc is driven and still slips when the adapter is set loose."
    ],
    refs=[
        ("M1", "outline with the round head"),
        ("G6", "two circles"),
        ("S20", "slot below the lifted disc"),
        ("B15", "whole spindle on the bare motor"),
        ("M4", "the screw goes into the slot"),
    ],
    build=["Revolve the profile.", "Cut the slot on the side of the screw."],
)

# ---- platter, mat, disc, adapter -----------------------------------------------------------------------------------------
LIP, CT = (163.9, up(90.32)), (151.1, up(97.99))
LEAN = math.degrees(math.atan2(CT[1] - LIP[1], LIP[0] - CT[0]))
CONE = lambda r: LIP[1] + (LIP[0] - r) * math.tan(math.radians(LEAN))
ROWS = [(152.78, 168, 0.0, 2.5, 2.0), (155.54, 174, 1.03, 2.5, 2.0), (158.79, 180, 0.0, 3.7, 3.2), (162.03, 186, 0.97, 2.5, 2.0)]
PT = up(99.94)
hole25 = [
    dict(
        cyl=[25.5, 30],
        at=[round(s * 60.1 * math.sin(math.radians(45)), 3), round(-s * 60.1 * math.cos(math.radians(45)), 3), -8],
        cut=True,
    )
    for s in (-1, 1)
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "G34", "332.03 in the plan"), h=m1(PT, "top above the top face: from 87.9 to 99.94")),
    dims=dict(
        rim_r_above_plate=m1(165.5),
        lip_top_r=m1(163.9),
        lip_top_z=m1(90.32),
        cone_top_r=m1(151.1),
        cone_top_z=m1(97.99),
        shoulder_r=m1(149.0),
        shoulder_z=m1(98.59),
        cone_angle_deg=m1(round(LEAN, 1), tol=0.4),
        rim_lower_end_z=est(83.5, "hidden in every picture; it must clear the well floor at 81.5", 1.5),
        dot_rows=4,
        dot_rise=g6(0.5, "top circle lies .26 further out than the foot of the dot"),
        dot_small_dia_top=g6(2.0),
        dot_small_dia_base=g6(2.5),
        dot_big_dia_top=g6(3.2),
        dot_big_dia_base=g6(3.7),
        row_1_r=g6(153.04, "top faces, counted from the spindle"),
        row_2_r=g6(155.80),
        row_3_r=g6(159.05),
        row_4_r=g6(162.29),
        dark_top_r=ph(144.0, "B05", "satin black field", 0.4),
        dark_line_r=ph(144.7, "B05", "fine dark line round it", 0.4),
        finger_hole_dia=ph(25.5, "B05", "two holes to lift the platter", 0.3),
        finger_hole_r=ph(60.1, "B05", "middle of the holes from the spindle", 0.3),
        hub_hole_dia=ph(10.2, "B05", "round the spindle", 0.4),
        hub_ring_outer_dia=ph(94.6, "B08", "ring that lies on the motor", 1.5),
        hub_ring_inner_dia=ph(86.9, "B08", "ring that lies on the motor", 1.5),
        hub_ribs=8,
        underside_depth=est(4.5, "the hollow behind the rim is filled by the damper", 2),
    ),
    profile=dict(
        kind="solids",
        base="top face; the rim goes on 4.4 below it",
        solids=[
            dict(
                rz=r3(
                    [
                        [5.1, 4.5],
                        [43.45, 4.5],
                        [43.45, up(89.5)],
                        [47.3, up(89.5)],
                        [47.3, 4.5],
                        [162.5, 4.5],
                        [162.5, -4.4],
                        [166.0, -4.4],
                        [166.0, -0.4],
                        [165.5, 0],
                        [165.5, up(89.28)],
                        [LIP[0], LIP[1]],
                        [CT[0], CT[1]],
                        [151.1, up(98.59)],
                        [149.0, PT],
                        [5.1, PT],
                        [5.1, 4.5],
                    ]
                )
            ),
            dict(
                rz=r3(
                    [
                        [151.12, CONE(151.12) - 0.3],
                        [163.75, CONE(163.75) - 0.3],
                        [163.75, CONE(163.75) + 0.04],
                        [151.12, CONE(151.12) + 0.04],
                        [151.12, CONE(151.12) - 0.3],
                    ]
                ),
                colour="#111112",
            ),
            dict(cyl=[289.4, 0.04], at=[0, 0, PT - 0.02], colour="#1b1b1c"),
            dict(cyl=[288.0, 0.04], at=[0, 0, PT], colour="#2a2a2b"),
        ]
        + hole25
        + [dict(cyl=[10.2, 30], at=[0, 0, -8], cut=True)],
        dots=[
            dict(r=r, z=round(CONE(r) + 0.04, 3), count=n, first_deg=q, dia=b, top_dia=t, rise=0.5, lean_deg=round(LEAN, 2))
            for r, n, q, b, t in ROWS
        ],
        c="drw",
        src="M1+G6",
        tol=0.15,
    ),
    look=dict(type="turntable_platter", dot_color="#dfe0e2"),
    material="die-cast aluminium",
    colour="#c9cacc",
    finish="bright turned lip and shoulder; the cone between them satin black with raised bright dots; the top satin black, a little lighter than the top plate",
    detail=[
        "Four rows of low round studs. Counted from the spindle: 168 small, 174 small, 180 big, 186 small.",
        "Under a lamp that flashes 100 times a second the big row stands still at 33 1/3 rpm; the others stand still at +7.1, +3.4 and -3.2 percent (worked out from the counts).",
        "first_deg counts from the rear edge, clockwise seen from above.",
        "The top is hidden under mat and disc; the photo without disc shows its two finger holes.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("M1", "outline above the plate"),
        ("G6", "708 dots from above"),
        ("B05", "bare platter from above"),
        ("B08", "underside: hub, eight ribs, four lugs, two pins"),
        ("B11", "lip and dots close up"),
        ("UA_T", "used unit: bare platter in even light, colour of its top"),
        ("UB_T", "a second used unit, platter without mat"),
        ("G34", "die-cast aluminium, 332 mm"),
    ],
    build=[
        "Revolve the profile.",
        "Paint the cone and the top satin black.",
        "Add the 708 studs.",
        "Cut the two finger holes and the hub hole.",
    ],
    unknown=["thickness and ribs below"],
)
P.part(
    "platter_damper",
    "Rubber ring under the platter",
    "other",
    dict(dia=ph(323.7, "B08", "outer edge", 1.5), h=est(3.6, "seen from below only", 1.5)),
    dims=dict(
        inner_dia=est(95.0, "it ends at the hub ring", 4),
        groove_1_dia=ph(274.7, "B08", "round groove", 1.5),
        groove_2_dia=ph(172.8, "B08", "round groove", 1.5),
    ),
    profile=dict(
        kind="revolve",
        base="88.8 above the desk",
        rz=[
            [47.5, 0],
            [85.4, 0],
            [85.4, 1.0],
            [87.4, 1.0],
            [87.4, 0],
            [136.35, 0],
            [136.35, 1.0],
            [138.35, 1.0],
            [138.35, 0],
            [161.85, 0],
            [161.85, 3.6],
            [47.5, 3.6],
            [47.5, 0],
        ],
        c="photo",
        src="B08",
        tol=1.5,
    ),
    look=dict(type="other"),
    material="rubber",
    colour="#19191a",
    finish="matt",
    detail=["The maker logo is moulded on it: keep it blank."],
    refs=[("B08", "the whole underside"), ("M4", "platter with its pins")],
    build=["Flat ring with two shallow round grooves, glued into the platter."],
    unknown=["thickness"],
)
P.part(
    "hub_pin",
    "Pin under the platter",
    "other",
    dict(dia=ph(4.4, "B08", "plastic pin", 0.5), h=est(7.9, "it must reach into the holes of the rotor", 2)),
    dims=dict(circle_r=ph(23.5, "B08", "from the middle", 0.5)),
    look=dict(type="other"),
    material="plastic",
    colour="#d9d9d6",
    finish="satin",
    refs=[("B08", "two pins in the hub"), ("M4", "they go into the holes of the motor")],
    build=["Plain pin."],
    unknown=["length"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=m1(293.0), h=m1(1.1, "from 99.94 to 101.04")),
    dims=dict(
        ring_dia=ph(279.0, "B15", "white printed ring, share of the mat", 1.0),
        ring_w=ph(1.4, "B15", "white printed ring", 0.4),
        hole_dia=ph(7.2, "B15", "white spot in the middle", 0.4),
        logo_zone_h=ph(33.0, "B15", "maker logo left of the hole, keep blank", 2),
    ),
    profile=dict(kind="revolve", rz=[[3.6, 0], [146.5, 0], [146.5, 1.1], [3.6, 1.1], [3.6, 0]], c="drw", src="M1", tol=0.15),
    look=dict(type="platter"),
    material="felt (est)",
    colour="#1a1a1b",
    finish="black, fine woven look, white printed ring near its edge",
    refs=[("M1", "edge and thickness"), ("B15", "the mat on its own"), ("M3", "in the box")],
    build=["Flat ring.", "Print the thin white ring; the maker logo stays blank."],
)
DISC = [[3.8, 0], [149.9, 0], [150.4, 0.5], [150.4, 1.5], [149.9, 1.95], [147.1, 2.0], [143.9, 1.88]]
for q in (128.5, 107.7, 88.7, 76.4):
    DISC += [[q + 0.35, 1.86], [q, 1.78], [q - 0.35, 1.86]]
DISC += [[67.0, 1.88], [66.6, 1.95], [50.1, 1.95], [50.0, 1.9], [3.8, 1.9], [3.8, 0]]
ds = lambda v, how, tol=0.3: photo(v, "B06", how, tol)
P.part(
    "control_disc",
    "Control disc, vinyl",
    "platter",
    dict(dia=m1(300.8, "the printed artwork is drawn 304.8 wide"), h=m1(2.0, "from 101.34 to 103.34")),
    dims=dict(
        groove_outer_r=ds(143.9, "grooves begin"),
        groove_inner_r=ds(67.0, "grooves end"),
        band_1_r=ds(128.5, "smooth line between two fields"),
        band_2_r=ds(107.7, "smooth line"),
        band_3_r=ds(88.7, "smooth line"),
        band_4_r=ds(76.4, "smooth line"),
        rim_r=ds(147.1, "top of the round outer bead"),
        groove_depth=est(0.1, "fine record grooves", 0.05),
        hole_dia=ph(7.6, "B09", "middle hole of the plate below", 0.4),
    ),
    profile=dict(kind="revolve", base="101.34 above the desk", rz=r3(DISC), c="drw", src="M1+B06", tol=0.3),
    look=dict(type="platter"),
    material="vinyl",
    colour="#121214",
    finish="gloss black; the grooves spread the light into soft rays",
    detail=[
        "Looks like a record: a raised bead at the edge, five fields of fine grooves parted by four thin smooth lines, a smooth field round the label.",
        "A maker name is scratched into the smooth field: leave it out.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45], note="slips on the mat when it is held"),
    refs=[
        ("M1", "edge, height and thickness"),
        ("B06", "fields and lines"),
        ("B15", "the disc on its own"),
        ("B09", "from below"),
        ("S20", "lifted off the spindle"),
    ],
    build=["Revolve the profile.", "Give the groove fields a fine circular bump texture."],
)
P.part(
    "disc_label",
    "Label of the control disc",
    "label",
    dict(dia=g6(100.0), h=est(0.1, "printed paper", 0.05)),
    dims=dict(stripe_w=g6(5.3, "white stripe"), stripe_r=g6(50.0, "it runs from the adapter to the edge of the label")),
    profile=dict(kind="revolve", rz=[[3.8, 0], [50.0, 0], [50.0, 0.1], [3.8, 0.1], [3.8, 0]], c="drw", src="G6", tol=0.1),
    look=dict(type="label"),
    material="paper",
    colour="#25221f",
    finish="satin black, brownish in flash light",
    printed=["white stripe"],
    refs=[
        ("G6", "label, stripe and logo zone"),
        ("B06", "upper label"),
        ("B09", "the same label below"),
        ("UB_P", "label and adapter of a used unit in its sleeve"),
    ],
    build=[
        "Thin ring let into the disc, one on each side.",
        "White stripe to the right; the zone of the maker logo on the left stays blank.",
    ],
)
P.part(
    "disc_plate",
    "Plate under the control disc",
    "plate",
    dict(dia=m1(45.0, "44.3 in the photo"), h=m1(0.3, "from 101.04 to 101.34")),
    dims=dict(
        screw_circle_r=ph(15.0, "B09", "three screws, 120 degrees apart", 0.2),
        screw_hole_dia=ph(5.7, "B09", "round holes", 0.3),
        hole_dia=ph(7.6, "B09", "spindle hole", 0.3),
    ),
    profile=dict(kind="revolve", rz=[[3.8, 0], [22.5, 0], [22.5, 0.3], [3.8, 0.3], [3.8, 0]], c="drw", src="M1", tol=0.15),
    look=dict(type="other"),
    material="steel",
    colour="#c6c7c8",
    finish="satin silver",
    detail=["Three screws pull it against the adapter above, so disc, plate and adapter are one piece."],
    refs=[("M1", "thin edge between mat and disc"), ("B09", "plate, hole and three screws")],
    build=["Thin ring with three screw holes."],
)
P.part(
    "disc_screw",
    "Screw of the disc plate",
    "screw",
    dict(dia=ph(4.9, "B09", "black cross-head", 0.3), h=est(0.3, "level with the plate", 0.2)),
    look=dict(type="screw"),
    material="steel",
    colour="#1d1d1e",
    finish="black",
    refs=[("B09", "three screws"), ("M4", "disc with its adapter")],
    build=["Flat cross-head, seen from below only."],
    unknown=["thread"],
)
P.part(
    "adapter",
    "Spindle lock adapter",
    "other",
    dict(dia=m1(38.0), h=m1(7.99, "from 103.34 to 111.33")),
    dims=dict(
        lower_chamfer=m1(0.3),
        upper_bevel=m1(1.0, "polished"),
        hole_dia=g6(7.45, "spindle hole"),
        hole_edge_dia=ph(8.2, "B06+B04", "its broken edge", 0.4),
        screw_hole_dia=m1(4.3),
        screw_hole_z=m1(107.33),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.725, 0], [18.7, 0], [19.0, 0.3], [19.0, 6.99], [18.0, 7.99], [4.1, 7.99], [3.725, 7.6], [3.725, 0]]),
            dict(rz=[[19.02, 7.0], [18.0, 8.02], [17.8, 7.9], [18.8, 6.9], [19.02, 7.0]], colour="#dcdcde", metal=True),
            dict(cyl=[4.3, 14], at=[-4.5, 0, 3.99], axis=[-1, 0, 0], cut=True),
        ],
        c="drw",
        src="M1+G6",
        tol=0.15,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#1c1c1d",
    finish="black anodised, the upper bevel polished bright",
    detail=[
        "A flat puck. Its screw goes sideways into the slot of the spindle; how far it is pushed down while the screw is tightened sets how easily the disc slips."
    ],
    refs=[
        ("M1", "outline"),
        ("G6", "circles from above"),
        ("S21", "hex key in its screw"),
        ("B06", "bright bevel"),
        ("S20", "screw hole in the side"),
        ("UB_P", "from above, used unit"),
        ("M4", "how it is set"),
    ],
    build=["Revolve the profile.", "Drill the screw hole from the left side."],
)
P.part(
    "adapter_screw",
    "Grub screw of the adapter",
    "screw",
    dict(dia=est(4.0, "M4 in its hole of 4.3", 0.3), h=est(8.0, "it reaches from the slot of the spindle outward", 3)),
    dims=dict(hex_socket=est(2.0, "usual for M4", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.0, 8.0], bevel=0.3), dict(cyl=[2.2, 3.0], at=[0, 0, 5.5], cut=True)],
        c="est",
        src="S21",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2b2b2c",
    finish="black",
    refs=[
        ("S21", "hex key in it"),
        ("M1", "hole in the side of the adapter"),
        ("M3", '"spindle lock adapter with attached spindle screw"'),
    ],
    build=["Small grub screw with a hex socket, sunk in the hole."],
    unknown=["thread"],
)

# ---- keys ----------------------------------------------------------------------------------------------------------------
DISH = [[0, 1.12], [1.5, 1.143], [3.0, 1.21], [4.5, 1.323], [6.0, 1.482], [7.2, 1.64], [8.2, 1.80], [8.2, 4], [0, 4]]
P.part(
    "key_cap",
    "Square key",
    "button",
    dict(
        w=m1(11.18, "10.7 across the flat top in the photos"),
        d=m1(11.18),
        h=m1(1.64, "rim above the top face, 89.54 above the desk; 89.55 in the photos"),
    ),
    dims=dict(
        opening_w=g6(12.13),
        opening_d=g6(12.13),
        opening_corner_r=g6(1.03),
        corner_r=ph(0.7, "B12", "corner of the cap", 0.3),
        edge_r=m1(0.45),
        dish_middle_h=m1(1.12, "the top is hollow like a shallow bowl, radius 50"),
        rim_middle_h=m1(1.38, "rim halfway along a side"),
    ),
    profile=dict(
        kind="solids",
        base="top face; the skirt goes on 2 below it",
        solids=[
            dict(
                inset=[[0, -2.0], [0, 0], [0.03, 1.19], [0.07, 1.36], [0.18, 1.51], [0.32, 1.60], [0.47, 1.64]],
                w=11.18,
                d=11.18,
                r=0.7,
            ),
            dict(rz=DISH, cut=True),
        ],
        c="drw",
        src="M1",
        tol=0.1,
    ),
    look=dict(type="button", style="lit_full", corner_r=0.7),
    light=dict(
        colour="#e6ebec", where="the whole cap glows: CUE MODE light blue, DECK keys green, pitch range keys blue; white when off"
    ),
    material="translucent plastic",
    colour="#e6ebec",
    finish="satin white",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3)),
    refs=[
        ("M1", "outline of the caps with their hollow top"),
        ("G6", "caps and openings"),
        ("B12", "close up"),
        ("S14", "lit and unlit side by side"),
        ("B13", "close up of a range key"),
    ],
    build=["Rounded block with a hollow top.", "Leave a dark gap of 0.5 all round."],
    unknown=["skirt below the plate"],
)
RING = lambda w, d, r, iw, id_: [
    dict(inset=[[0, 0], [0, 0.27], [2.0, 1.27], [3.2, 1.27]], w=w, d=d, r=r),
    dict(inset=[[0, -2], [0, 0.27], [-1.0, 1.27], [-1.2, 3]], w=iw, d=id_, r=1.0, cut=True),
]
BZ = dict(
    edge_h=m1(0.27, "edge at 88.17"),
    top_h=m1(1.27, "top at 89.17"),
    slope_w=g6(2.0, "outer slope"),
    top_w=g6(1.0, "flat top"),
    inner_slope_w=g6(1.0, "inner slope"),
)
P.part(
    "strip_bezel",
    "Frame of the touch strip",
    "bezel",
    dict(w=g6(138.98), d=g6(29.01), h=m1(1.27)),
    dims=dict(BZ, corner_r=g6(5.0), inner_w=g6(131.0), inner_d=g6(21.01), inner_corner_r=g6(1.0)),
    profile=dict(kind="solids", solids=RING(138.98, 29.01, 5.0, 131.0, 21.01), c="drw", src="G6+M1", tol=0.15),
    look=dict(type="bezel"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    detail=[
        "Outside it slopes up over 2 mm, has a flat top of 1 mm and slopes down again inside; a fine dark gap shows under its outer edge."
    ],
    refs=[("G6", "four outlines"), ("M1", "height and slope"), ("B12", "close up of a corner")],
    build=["Rounded frame with the sloped outside.", "Cut the window with its inner slope."],
)
P.part(
    "fader_bezel",
    "Frame of the pitch fader",
    "bezel",
    dict(w=g6(137.97), d=g6(29.01), h=m1(1.27)),
    dims=dict(BZ, corner_r=g6(4.5), inner_w=g6(129.8), inner_d=g6(20.8), inner_corner_r=g6(1.0)),
    profile=dict(kind="solids", solids=RING(137.97, 29.01, 4.5, 129.8, 20.8), c="drw", src="G6+M1", tol=0.15),
    look=dict(type="bezel"),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    detail=["The same frame as round the touch strip. The floor inside it is the top plate itself."],
    refs=[("G6", "outlines"), ("M1", "height and slope"), ("B13", "close up")],
    build=["As the frame of the touch strip."],
)
DENTS = [(round(55.38 + 16.125 * k - 103.75, 3), round(y - 35.0, 3)) for y in (29.25, 40.76) for k in range(7)]
P.part(
    "strip_face",
    "Touch strip",
    "strip",
    dict(w=g6(131.0), d=g6(21.0), h=est(0.8, "film on its carrier", 0.4)),
    dims=dict(
        opening_w=est(131.6, "hidden under the frame", 1),
        opening_d=est(21.6, "hidden under the frame", 1),
        opening_corner_r=est(1.0, "hidden under the frame", 1),
        face_z=ph(87.65, "B12", "film above the desk", 0.15),
        dent_w=g6(2.70),
        dent_d=g6(5.45),
        dent_floor_w=g6(1.66),
        dent_floor_d=g6(4.41),
        dent_depth=est(0.5, "soft shadow in the close-up", 0.3),
        dent_pitch=g6(16.125),
        dent_count=14,
    ),
    profile=dict(
        kind="solids",
        base="86.85 above the desk",
        solids=[dict(box=[131.0, 21.0, 0.8], r=0.9)]
        + [dict(inset=[[0.52, 0.3], [0, 0.8], [0, 2]], w=2.70, d=5.45, r=1.35, at=[a, b, 0], cut=True) for a, b in DENTS],
        c="drw",
        src="G6",
        tol=0.15,
    ),
    look=dict(type="touch_strip", style="fsr_strip"),
    material="printed film over a pressure sensor",
    colour="#2b2b2d",
    finish="matt dark grey, fine grain like the top plate",
    light=dict(colour="#2b2b2d", where="eight bars behind the film: white in needle drop mode, eight colours in cue mode"),
    detail=[
        "Fourteen shallow oval dents in two rows of seven part the strip into eight fields; you feel them with the finger.",
        "The film lies 0.25 below the top face.",
    ],
    refs=[
        ("G6", "film, dents and light bars"),
        ("B12", "close up: dents, film, frame"),
        ("S15", "needle drop mode"),
        ("S16", "cue mode"),
        ("M7", "needle drop and hot cues"),
    ],
    build=["Flat film in the frame.", "Press the 14 dents."],
    unknown=["sensor and board below"],
)
P.part(
    "strip_led",
    "Light bar of the touch strip",
    "led",
    dict(w=g6(9.77), d=g6(2.52), h=est(0.03, "behind the film", 0.03)),
    dims=dict(pitch=g6(16.125)),
    look=dict(type="led", style="bar"),
    light=dict(
        colour="#f4f7ff",
        where="white in needle drop mode; in cue mode from left to right: violet, orchid, pale blue, red, yellow, lime, green, blue in the maker's picture",
    ),
    material="film, lit from behind",
    colour="#3a3a3c",
    finish="matt; dark when off",
    refs=[("G6", "eight bars"), ("S16", "eight colours"), ("S15", "white"), ("B12", "switched off")],
    build=["Soft-edged light patch in the film."],
)

# ---- pitch fader ---------------------------------------------------------------------------------------------------------
HALF = [
    (10.0, 90.16),
    (9.96, 91.37),
    (9.2, 91.70),
    (8.49, 91.86),
    (7.8, 92.06),
    (7.14, 92.31),
    (6.47, 92.69),
    (5.86, 93.15),
    (5.31, 93.69),
    (4.91, 94.18),
    (4.56, 94.70),
    (4.26, 95.26),
    (4.02, 95.81),
    (3.85, 96.38),
    (3.73, 97.05),
    (3.66, 97.72),
    (3.53, 101.36),
    (3.43, 101.75),
    (3.16, 102.10),
    (2.70, 102.31),
    (0.55, 102.53),
]
ALONG = [[a, up(z)] for a, z in HALF]
ALONG = ALONG + mir(ALONG)
ACROSS = [
    [9.1, up(90.16)],
    [9.05, up(91.1)],
    [8.85, up(91.5)],
    [8.85, up(95.7)],
    [8.63, up(97.3)],
    [8.63, up(102.2)],
    [8.35, up(102.53)],
]
ACROSS = ACROSS + mir(ACROSS)
FC = up(102.53)
P.part(
    "fader_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(18.2, "B13+B04", "across the way, at its foot", 0.3),
            d=m1(20.0, "along the way"),
            h=m1(FC, "top above the top face: from 87.9 to 102.53"),
        )
    ),
    dims=dict(
        foot_z=m1(90.16),
        top_d=m1(5.4, "flat ridge along the way"),
        wing_z=m1(91.7, "low wings on both sides"),
        top_w=ph(17.25, "B04", "across the way above 97.3", 0.3),
        groove_w=m1(1.1),
        groove_floor_z=m1(102.14),
        groove_depth_ends=est(0.4, "the groove runs down both end faces", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face; own x runs across the way, own y along it (the unit turns it by 90 degrees)",
        solids=[
            dict(pts=ALONG, d=30, turn=90, within=dict(pts=ACROSS, d=30)),
            dict(box=[24, 1.1, 2], at=[0, 0, up(102.14)], cut=True),
            dict(box=[2, 1.1, 14], at=[9.63, 0, up(90.0)], cut=True),
            dict(box=[2, 1.1, 14], at=[-9.63, 0, up(90.0)], cut=True),
            dict(box=[17.2, 1.08, 0.3], at=[0, 0, up(101.9)], colour="#0c0c0d"),
            dict(box=[0.2, 1.08, up(102.1) - up(90.3)], at=[8.52, 0, up(90.3)], colour="#0c0c0d"),
            dict(box=[0.2, 1.08, up(102.1) - up(90.3)], at=[-8.52, 0, up(90.3)], colour="#0c0c0d"),
        ],
        c="drw",
        src="M1+B13",
        tol=0.2,
    ),
    look=dict(type="pitch_fader", style="pitch_horizontal"),
    material="plastic",
    colour="#d7d8da",
    finish="satin silver, black groove",
    detail=[
        "A narrow ridge between two low hollow wings; the hollows run into the ridge in one soft curve.",
        "A black groove runs over the ridge and down both ends.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=m1(100.0, "lever drawn at both ends, 50.0 to each side")),
    refs=[
        ("M1", "outline seen from the rear"),
        ("G6", "from above"),
        ("B13", "close up"),
        ("S18", "cap in the middle, ticks"),
        ("B04", "from the front"),
    ],
    build=[
        "Intersect the two outlines.",
        "Cut the groove over the ridge and down both ends, paint it black.",
        "Break every edge by 0.3.",
    ],
)
P.part(
    "fader_lever",
    "Lever of the pitch fader",
    "other",
    dict(
        w=m1(4.0, "along the way"),
        d=m1(1.4, "as thick as drawn from the side view of the slit", 0.3),
        h=est(17.15, "from the slider at 83.5 to 100.65", 3),
    ),
    dims=dict(top_z=m1(100.65), collar_w=m1(8.0), collar_z0=m1(89.16), collar_z1=m1(90.66)),
    profile=dict(
        kind="solids",
        base="83.5 above the desk",
        solids=[dict(box=[4.0, 1.4, 17.15]), dict(box=[8.0, 2.4, 1.5], at=[0, 0, 5.66])],
        c="drw",
        src="M1",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="steel (est)",
    colour="#8a8a8c",
    finish="plated",
    refs=[("M1", "lever and collar, drawn at the middle and at both ends"), ("B13", "slit it runs in")],
    build=["Flat lever with a collar, inside the cap."],
    unknown=["slider below the plate"],
)
P.part(
    "zero_lens",
    "Light at pitch zero",
    "led",
    dict(w=g6(1.96), d=g6(5.0), h=m1(0.26, "stands .2 to .3 proud")),
    dims=dict(gap_w=g6(2.66, "opening in the plate"), gap_d=g6(5.66, "opening in the plate")),
    look=dict(type="led", style="bar"),
    light=dict(colour="#f6fbff", where="lights at exactly zero"),
    material="clear plastic",
    colour="#9aa1a8",
    finish="satin; grey when off",
    refs=[("G6", "lens in its opening"), ("S18", "lit"), ("B13", "off")],
    build=["Small bar in a slightly larger opening."],
)
P.part(
    "arrow_lens",
    "Takeover light, triangle",
    "led",
    dict(w=g6(4.35), d=g6(5.02), h=m1(0.26, "stands .2 to .3 proud")),
    dims=dict(gap_w=g6(5.16, "opening in the plate, the same shape"), gap_d=g6(5.97)),
    profile=dict(kind="outline", xy=[[-2.175, 0], [2.175, -2.51], [2.175, 2.51]], c="drw", src="G6", tol=0.1),
    look=dict(type="led", style="triangle"),
    light=dict(colour="#f6fbff", where="shows which way to move the fader after a deck change"),
    material="clear plastic",
    colour="#9aa1a8",
    finish="satin; grey when off",
    refs=[("G6", "both triangles in their openings"), ("S18", "left one"), ("B13", "off"), ("M7", "takeover lights")],
    build=["Flat triangle; the right one is turned by 180 degrees."],
)

# ---- transport -----------------------------------------------------------------------------------------------------------
sh = lambda v, how="solved photos", tol=0.15: photo(v, "B06+B11", how, tol)
P.part(
    "rpm_key",
    "RPM key",
    "button",
    dict(w=g6(17.31), d=g6(7.4), h=sh(1.8, "top at 89.7 above the desk; drawn 0.25 higher")),
    dims=dict(
        opening_w=g6(18.31),
        opening_d=g6(8.31),
        opening_corner_r=est(0.4, "as the START STOP opening", 0.3),
        edge_h=m1(1.16),
        window_w=g6(14.0),
        window_d=g6(4.0),
    ),
    profile=dict(
        kind="solids",
        base="top face; the skirt goes on 2 below it",
        solids=[
            dict(inset=[[0, -2.0], [0, 1.16], [0.65, 1.8]], w=17.31, d=7.4, r=0.4),
            dict(box=[14.0, 4.0, 0.05], at=[0, 0, 1.77], colour="#0d0d0e"),
        ],
        c="drw",
        src="G6+M1",
        tol=0.2,
    ),
    look=dict(type="button", style="framed"),
    light=dict(colour="#59cfff", where="frame and lettering; the active speed is bright, the other one dim"),
    material="translucent plastic",
    colour="#8b9197",
    finish="satin light grey frame round a black window",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3)),
    refs=[("G6", "frame, window and lettering"), ("M1", "outline"), ("B06", "both keys"), ("S17", "lit")],
    build=["Slim key with a sloped frame.", "Black window with the lettering."],
)
P.part(
    "start_frame",
    "START STOP key, body",
    "button",
    dict(w=m1(33.72), d=g6(33.72), h=sh(2.1, "top at 90.0 above the desk; drawn 0.66 higher")),
    dims=dict(
        opening_w=g6(34.8),
        opening_d=g6(34.8),
        opening_corner_r=g6(0.4),
        body_depth=photo(21.0, "SPS", "from the rim to the lower end of the loose key; its width taken as 33.72", 4.0),
        edge_h=sh(1.8, "outer edge at 89.7"),
        top_w=m1(31.98, "inner end of the slope"),
        plate_opening_w=g6(31.05),
    ),
    profile=dict(
        kind="solids",
        base="top face; the body goes on 18.9 below it",
        solids=[
            dict(inset=[[0, -18.9], [0, 1.8], [0.87, 2.1], [1.2, 2.1]], w=33.72, d=33.72, r=0.6),
            dict(box=[31.05, 31.05, 6], r=0.4, at=[0, 0, 1.0], cut=True),
        ],
        c="drw",
        src="G6+B11",
        tol=0.2,
    ),
    look=dict(type="button", style="framed"),
    light=dict(
        colour="#7dffc4",
        where="the frosted edge: dim green when ready, bright green while it plays, flashing red near the end of the track",
    ),
    material="frosted plastic",
    colour="#a4aeb2",
    finish="satin, light grey when off",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "large plunger key", 0.6)),
    refs=[
        ("G6", "outlines"),
        ("M1", "from the rear"),
        ("B11", "close up"),
        ("S17", "lit green"),
        ("M7", "dim, bright, flashing red"),
        ("SPS", "the key on its own"),
        ("UA_T", "used unit: light grey rim when off"),
    ],
    build=["Square body with a sloped rim that glows."],
    detail=[
        "Below the plate, never seen on the closed unit: the body is a frosted block about 21 deep; at the lower end of its front side it has a ledge about 21 wide, and two flat clips about 8 wide stand 1.4 out of its rear side."
    ],
    unknown=["switch below"],
)
P.part(
    "start_plate",
    "START STOP key, plate",
    "other",
    dict(w=sh(30.75, tol=0.2), d=sh(30.75, tol=0.2), h=est(0.9, "plate let into the body", 0.4)),
    dims=dict(top_z=sh(89.8)),
    look=dict(type="other"),
    material="aluminium (est)",
    colour="#1c1c1e",
    finish="black, brushed from left to right",
    printed=["START STOP with a dot between the words"],
    refs=[
        ("B11", "brushed face and lettering"),
        ("G6", "square and lettering"),
        ("SPS", "brushed face, straight light"),
        ("S17", "on the lit key"),
    ],
    build=["Thin square plate, 0.2 below the rim of the body."],
)


def az(r, a):
    return [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]


def wedge(r0, r1, a0, a1, n=24):
    return [az(r1, a0 + (a1 - a0) * k / n) for k in range(n + 1)] + [az(r0, a1 - (a1 - a0) * k / n) for k in range(n + 1)]


RIM, LOW = up(110.03), up(106.1)
N0, N1, SR, FALL = (
    67.5,
    213.4,
    6.0,
    RIM - LOW,
)  # the cut of the rim begins and ends here; its S-curves are two arcs of radius 6 with a short straight at 45 degrees between them


def way(u):  # u = how far below the rim; result = degrees along the outside from the beginning of the curve
    a = SR * (1 - math.sqrt(0.5))
    s = SR * math.sqrt(0.5)
    q = (
        math.sqrt(SR**2 - (SR - u) ** 2)
        if u <= a
        else s + u - a if u <= FALL - a else 2 * s + FALL - 2 * a - math.sqrt(SR**2 - (SR - (FALL - u)) ** 2)
    )
    return math.degrees(q / 15.5)


NOTCH = [
    dict(
        xy=wedge(12.0, 17.0, N0 + way(FALL * (1 - (k + 0.5) / 20)), N1 - way(FALL * (1 - (k + 0.5) / 20))),
        h=round(FALL / 20 + (0.4 if k == 19 else 0.01), 4),
        at=[0, 0, round(LOW + FALL * k / 20, 4)],
        cut=True,
    )
    for k in range(20)
]
WA, WE, WZ0, WZ1 = (
    287.3,
    371.8,
    88.8,
    102.95,
)  # window for the lamp: ends in degrees, lower and upper edge above the desk; corners of radius 1
ROUND = [(0.25 * k, math.degrees((1 - math.sqrt(1 - (1 - 0.25 * k - 0.125) ** 2)) / 15.5)) for k in range(4)]
WINDOW = [dict(xy=wedge(12.0, 17.0, WA, WE), h=round(WZ1 - WZ0 - 2, 3), at=[0, 0, up(WZ0 + 1)], cut=True)] + [
    dict(xy=wedge(12.0, 17.0, WA + q, WE - q), h=0.27, at=[0, 0, round(z, 3)], cut=True)
    for t, q in ROUND
    for z in (up(WZ0) + t, up(WZ1) - t - 0.27)
]
TABS = (78.0, 102.5, 257.9, 282.5)
dl = lambda v, src, how=None, tol=2: photo(v, src, how, tol)
CURVE = "its middle read on four pictures (84 and 197 degrees, +-4), its length from the shape; the drawing has it %s"
P.part(
    "motor_sleeve",
    "Motor dial, light sleeve",
    "knob",
    dict(dia=g6(31.0), h=m1(RIM, "rim above the top face: from 87.9 to 110.03")),
    dims=dict(
        opening_dia=g6(31.8),
        inner_dia=g6(28.5),
        rim_round=m1(0.5),
        lower_edge_z=photo(83.8, "SPC", "the loose sleeve with its rim at 110.03", 0.3),
        tab_lower_z=photo(81.9, "SPC", "four small tabs on the lower edge", 0.3),
        tab_w=photo(2.0, "SPC", "7.3 degrees", 0.2),
        tab_1_deg=g6(78.0, tol=2),
        tab_2_deg=g6(102.5, tol=2),
        tab_3_deg=g6(257.9, tol=2),
        tab_4_deg=g6(282.5, tol=2),
        notch_z=m1(106.1, "the rim is cut down so that the thumb reaches the ribs"),
        notch_curve_from_deg=dl(67.5, "B05+B11+B15+PTOP", CURVE % "at 64.8", 4),
        notch_from_deg=dl(100.4, "B05+B11+B15+PTOP", CURVE % "at 100.0", 4),
        notch_to_deg=dl(180.5, "B05+B11+B15+PTOP", CURVE % "at 170.9", 4),
        notch_curve_to_deg=dl(213.4, "B05+B11+B15+PTOP", CURVE % "at 206.1", 4),
        notch_curve_r=photo(6.0, "SPC", "both arcs of the S-curve, laid flat", 0.5),
        window_from_deg=dl(287.3, "B05+PTOP+HERO", "toward the platter"),
        window_to_deg=dl(371.8, "B05+PTOP+G5", "past the rear, 11.8"),
        window_z0=photo(88.8, "SPC", "the loose sleeve; constant all round", 0.3),
        window_z1=photo(102.95, "SPC", "the loose sleeve; 102.4 in the side view of the guide", 0.3),
        window_corner_r=photo(1.0, "SPC", None, 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face; the sleeve goes on 4.1 below it, its tabs 6.0",
        solids=[
            dict(
                rz=[
                    [14.25, up(83.8)],
                    [15.5, up(83.8)],
                    [15.5, round(RIM - 0.5, 3)],
                    [15.35, round(RIM - 0.15, 3)],
                    [15.0, RIM],
                    [14.6, RIM],
                    [14.25, round(RIM - 0.35, 3)],
                    [14.25, up(83.8)],
                ]
            )
        ]
        + [dict(xy=wedge(14.25, 15.5, a - 3.65, a + 3.65, 4), h=2.1, at=[0, 0, up(81.9)]) for a in TABS]
        + WINDOW
        + NOTCH,
        c="drw",
        src="G6+M1+SPC",
        tol=0.3,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="plated metal or plastic",
    colour="#b9bbbf",
    finish="chrome, mirrors the top plate",
    detail=[
        "A bright sleeve. Toward the front right its rim is cut down by 4 mm in two soft S-curves, so that the ribbed cap can be turned.",
        "On the other side, toward the platter, it has a wide window with round corners for the strobe lamp; its lower edge lies 0.9 above the top face.",
        "The loose sleeve sold as a spare part (MT322031102) belongs to another revision: its window is 77.9 degrees wide and stands otherwise to the cut rim. Heights, tabs and corner radii were read on it, all angles on whole units of the first run.",
        "Degrees count from the rear edge, clockwise seen from above.",
    ],
    refs=[
        ("G6", "circles, cut and window from above"),
        ("M1", "outline from the rear"),
        ("B11", "close up"),
        ("HERO", "cut rim from the front left"),
        ("B01", "window side"),
        ("SPC", "the sleeve on its own"),
        ("PTOP", "from straight above, lamp off"),
        ("B05", "window from above"),
        ("UB_F", "used unit: from the front"),
    ],
    build=["Revolve the sleeve.", "Cut the window and the notch with its S-curves."],
)
RIBS = [az(13.75 if k % 4 in (0, 1) else 13.25, k * 1.0 - 0.5) for k in range(360)]
P.part(
    "motor_cap",
    "Motor dial, cap",
    "knob",
    dict(dia=g6(27.5), h=ph(6.0, "B11", "from 103.9 to 109.9; the lower part is hidden", 1.5)),
    dims=dict(
        face_dia=g6(25.0),
        bevel_dia=g6(26.0),
        rib_count=m1(90, "4 degrees apart; counted in the photo as well", 0),
        rib_inner_dia=g6(26.5),
        rib_top_z=m1(109.4),
        rib_bottom_z=m1(106.4),
        face_z=ph(109.9, "B01+B06", "solved photos", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="103.9 above the desk",
        solids=[
            dict(xy=RIBS, h=3.0, at=[0, 0, 2.5]),
            dict(rz=[[0, 0], [13.2, 0], [13.2, 5.3], [13.0, 5.5], [12.5, 6.0], [0, 6.0]]),
        ],
        c="drw",
        src="G6+M1",
        tol=0.2,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black, fine ribs round the edge, white lettering",
    printed=["OFF", "ON", "MOTOR"],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=ph(30, "B06+B11", "the drawing and the photos show its two positions", 3),
        positions=["OFF", "ON"],
        note="all photos and this packet show the lettering 30 degrees further clockwise than the drawing",
    ),
    refs=[
        ("G6", "ribs and lettering"),
        ("B11", "cap in its sleeve close up"),
        ("S17", "lettering from the front"),
        ("UA_T", "used unit"),
        ("M7", "motor on/off"),
    ],
    build=["Revolve the cap, add 90 ribs.", "Lettering lies on the cap: see the prints with level 22.0."],
)
LX0, LY0 = -5.29, -9.15  # middle of the lamp's window, from the axis of the dial
P.part(
    "strobe_lamp",
    "Strobe light",
    "lamp",
    dict(
        w=dl(16.3, "B05+PTOP", "what shows through the window", 0.6),
        d=dl(9.9, "B05+PTOP", "the same", 0.6),
        h=photo(15.05, "SPC", "upper edge of the window at 102.95", 0.3),
    ),
    dims=dict(
        r=est(14.1, "just inside the sleeve", 0.3),
        from_deg=dl(287.3, "B05+PTOP+HERO", "end of the window"),
        to_deg=dl(371.8, "B05+PTOP+G5", "end of the window"),
        window_h=photo(14.15, "SPC", None, 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face; own middle = middle of the window",
        solids=[
            dict(
                xy=[[round(x - LX0, 3), round(y - LY0, 3)] for x, y in wedge(13.0, 14.1, WA - 1.8, WE + 1.8)],
                h=round(103.2 - 87.0, 3),
                at=[0, 0, up(87.0)],
                colour="#e6e7ea",
            )
        ],
        c="photo",
        src="SPC+B05",
        tol=0.4,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2023", where="red light through the window onto the dots of the platter while the motor is on"),
    material="milky white plastic diffuser",
    colour="#e6e7ea",
    finish="satin; white when off, red when lit",
    refs=[
        ("B05", "off: white window from above"),
        ("PTOP", "off, from straight above"),
        ("G5", "window from the side"),
        ("B01", "lit: red light on the dots"),
        ("TOP", "lit"),
        ("SPC", "the window it stands behind"),
        ("M7", '"on top of the strobe light"'),
    ],
    build=["Curved white window inside the sleeve.", "Lit: the diffuser glows red and a red spot light falls on the dots."],
    unknown=["lamp and lens inside"],
)
P.part(
    "dial_shaft",
    "Shaft of the motor dial",
    "other",
    dict(
        dia=est(6.0, "usual shaft; the picture of the loose part shows only its proportions", 0.5),
        h=est(68.2, "11.4 times its thickness in that picture", 6),
    ),
    dims=dict(
        spline_dia=est(6.5, "share of the thickness", 0.4),
        spline_len=est(8.9, "share", 1.0),
        groove_dia=est(5.2, "share", 0.5),
        groove_w=est(1.6, "share", 0.3),
        groove_from_top=est(14.4, "share", 1.5),
        flat_len=est(22.7, "D-cut at the lower end, share", 2.0),
        flat_from_axis=est(1.55, "share", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="its lower end",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [2.7, 0],
                    [3.0, 0.3],
                    [3.0, 3.1],
                    [2.7, 3.2],
                    [2.7, 3.6],
                    [3.0, 3.7],
                    [3.0, 52.2],
                    [2.6, 52.2],
                    [2.6, 53.8],
                    [3.0, 53.8],
                    [3.0, 59.3],
                    [3.25, 59.4],
                    [3.25, 67.8],
                    [2.9, 68.2],
                    [0, 68.2],
                ]
            ),
            dict(box=[8, 8, 22.7], at=[0, 5.55, 0], cut=True),
        ],
        c="est",
        src="SPH",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="brass",
    colour="#b99a4e",
    finish="turned, fine splines round the upper end",
    refs=[("SPH", "the shaft on its own")],
    build=["Revolve, cut the flat; only seen when the dial is open."],
    unknown=["true size: the seller gives none", "the switch it turns"],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
IX, IZ = 330.44, 42.605
loc = lambda L, xc, zc: [
    [round(-(x - xc), 3), round(-(z - zc), 3)] for x, z in L
]  # to the piece's own axes on the rear wall: x to the right as you look at it, y down
both_ = lambda L, xc: L + [[round(2 * xc - x, 3), z] for x, z in L[::-1]]
IEC = both_(
    [
        [336.61, 51.34],
        [337.7, 51.05],
        [338.6, 50.5],
        [342.45, 46.65],
        [343.0, 45.85],
        [343.19, 44.8],
        [343.19, 37.6],
        [342.9, 36.2],
        [342.1, 35.0],
        [340.9, 34.17],
        [339.45, 33.87],
    ],
    IX,
)
IECI = both_(
    [
        [336.61, 50.6],
        [337.4, 50.4],
        [338.1, 50.0],
        [341.9, 46.2],
        [342.3, 45.55],
        [342.44, 44.8],
        [342.44, 37.6],
        [342.2, 36.45],
        [341.55, 35.5],
        [340.6, 34.85],
        [339.45, 34.6],
    ],
    IX,
)
MZ = 51.09
P.part(
    "ac_module",
    "Power inlet module, frame",
    "panel",
    dict(w=m1(33.0), d=m1(39.94, "height on the wall"), h=ph(2.5, "B14+REAR", "stands out of the wall", 0.4)),
    dims=dict(
        corner_r=m1(1.0),
        edge_step=m1(1.0, "step round the edge"),
        rocker_window_w=m1(29.8),
        rocker_window_h=m1(14.78),
        rocker_well_w=m1(25.9, "inner end of the slopes"),
        rocker_well_h=m1(11.98),
        inlet_opening_w=m1(25.5),
        inlet_opening_h=m1(17.47),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is the middle of the frame",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.35, 1.5], [1.0, 1.5], [1.0, 2.5]], w=33.0, d=39.94, r=1.0),
            dict(inset=[[1.95, 1.0], [0, 2.5], [0, 4]], w=29.8, d=14.78, r=0.5, at=[0, round(MZ - 61.57, 3), 0], cut=True),
            dict(box=[25.9, 11.98, 8], r=0.3, at=[-0.05, round(MZ - 61.57, 3), -3], cut=True),
            dict(xy=loc(IEC, IX, MZ), h=12, at=[0, 0, -6], cut=True),
        ],
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="panel"),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=[
        "Rocker above, inlet below. The window of the rocker has sloped sides.",
        '"250V" stands small and raised at the lower right as you look at it.',
    ],
    refs=[
        ("M1", "every line of it"),
        ("S11", "real unit with the cord plugged in"),
        ("B14", "from above"),
        ("REAR", "maker picture"),
        ("VREAR", "numbered drawing"),
    ],
    build=["Frame with a stepped edge.", "Cut the window of the rocker and the inlet."],
)
P.part(
    "rocker",
    "Power switch",
    "switch",
    dict(w=m1(24.4), hgt=m1(10.98), protrude=est(3.4, "raised end of the rocker above the floor of its window", 0.8)),
    dims=dict(mark_h=m1(4.2, "raised I and O"), mark_o_x=m1(340.8), mark_i_x=m1(321.6)),
    profile=dict(
        kind="solids",
        base="1.0 inside the front of the frame",
        solids=[
            dict(pts=[[-12.2, -2.0], [12.2, -2.0], [12.2, 0.9], [0.6, 1.7], [-12.2, 3.4]], d=10.98),
            dict(box=[0.6, 3.4, 0.25], at=[9.8, 0, 0.95], colour="#3a3a3b"),
            dict(cyl=[4.2, 0.25], at=[-9.4, 0, 2.95], colour="#3a3a3b"),
            dict(cyl=[2.8, 0.4], at=[-9.4, 0, 2.95], colour="#161617"),
        ],
        c="drw",
        src="M1",
        tol=0.4,
    ),
    look=dict(type="switch", style="rocker"),
    material="black plastic",
    colour="#161617",
    finish="satin, raised I and O",
    motion=dict(kind="rock", axis="z", range_deg=est(14, "usual rocker", 5), positions=["I", "O"]),
    refs=[("M1", "outline and both marks"), ("S11", "real unit"), ("B14", "from above"), ("M6", "named: power switch")],
    build=["Bent rocker, I toward the outer end as you look at it from behind on the right."],
    unknown=["tilt"],
)
PIN = lambda x, z: dict(
    inset=[[0, 0], [0, 12], [0.75, 13.5]],
    w=2.0,
    d=4.0,
    r=0.2,
    at=[round(-(x - IX), 3), round(-(z - IZ), 3), -15.5],
    colour="#c9c9cb",
    metal=True,
)
P.part(
    "ac_inlet",
    "Power inlet, 3 pins",
    "socket",
    dict(w=m1(25.5), hgt=m1(17.47), recess=est(16.0, "standard inlet", 2)),
    dims=dict(
        inner_w=m1(24.0),
        inner_h=m1(16.0),
        pin_w=m1(2.0),
        pin_h=m1(4.0),
        pin_pitch=m1(14.0),
        pins_z=m1(40.6),
        earth_pin_z=m1(44.6),
        corner_r_low=m1(3.75),
    ),
    profile=dict(
        kind="solids",
        base="front of the frame",
        solids=[
            dict(xy=loc(IEC, IX, IZ), holes=[loc(IECI, IX, IZ)], h=16.6, at=[0, 0, -16.6]),
            dict(xy=loc(IECI, IX, IZ), h=0.6, at=[0, 0, -16.6]),
            PIN(323.44, 40.6),
            PIN(337.44, 40.6),
            PIN(330.44, 44.6),
        ],
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#121213",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[
        ("M1", "outline with cut upper corners, three pins"),
        ("REAR", "maker picture"),
        ("VREAR", "numbered drawing"),
        ("M6", "named: power input"),
    ],
    build=["Use the shared IEC C14 inlet."],
)
P.part(
    "torque_switch",
    "Motor torque switch",
    "switch",
    dict(w=m1(6.0), hgt=m1(3.2), protrude=m1(1.25, "knob in the side view", 0.3)),
    dims=dict(knob_w=m1(2.0), knob_h=m1(2.0), corner_r=m1(0.3), travel=est(2.0, "usual slide switch", 0.5)),
    profile=dict(
        kind="solids",
        base="rear wall",
        solids=[
            dict(box=[6.0, 3.2, 0.4], r=0.3, at=[0, 0, -2.4], colour="#070708"),
            dict(box=[4.6, 2.2, 0.6], at=[-0.6, 0, -2.0], colour="#141415"),
            dict(box=[2.0, 2.0, 3.45], at=[-1.0, 0, -2.2], colour="#d2d0b6"),
        ]
        + [dict(box=[0.25, 1.9, 0.12], at=[round(-1.0 + q, 2), 0, 1.22], colour="#e2e0c8") for q in (-0.75, -0.25, 0.25, 0.75)],
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#d2d0b6",
    finish="satin, ribbed ivory knob in a dark opening",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.0, "usual slide switch", 0.5), positions=["HIGH", "LOW"]),
    refs=[
        ("M1", "opening and ribbed knob"),
        ("S13", "close up"),
        ("B14", "ivory knob from above"),
        ("M1", "torque high and low"),
    ],
    build=["Dark opening with a small ribbed ivory knob; HIGH is on the left as you look at the rear wall."],
)
UX, UZ = 266.6, 44.98
UB = loc([[262.38, 41.04], [270.82, 41.04], [270.82, 47.2], [269.2, 48.8], [264.0, 48.8], [262.38, 47.2]], UX, UZ)
SQ = lambda w, h: [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=m1(12.04), hgt=m1(11.04), recess=ph(1.0, "B14", "its shell ends inside the wall", 0.6)),
    dims=dict(
        opening_width=m1(13.6, "opening in the wall"),
        opening_height=m1(12.17),
        corner_r=m1(0.4),
        insert_w=m1(9.14),
        insert_h=m1(8.43),
        tongue_w=m1(5.6),
        tongue_h=m1(3.17),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        solids=[
            dict(xy=SQ(12.04, 11.04), holes=[SQ(11.4, 10.4)], h=11, at=[0, 0, -11.4], colour="#d6d6d2", metal=True),
            dict(xy=SQ(11.4, 10.4), holes=[UB], h=10.4, at=[0, 0, -12], colour="#ea7a26"),
            dict(box=[8.44, 7.76, 0.4], at=[0, 0.06, -12], colour="#ea7a26"),
            dict(box=[5.6, 3.17, 9.6], r=0.4, bevel=0.4, at=[0, round(-(44.925 - UZ), 3), -11.8], colour="#ea7a26"),
        ],
        c="drw",
        src="M1",
        tol=0.15,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, orange plastic",
    colour="#d6d6d2",
    finish="bright nickel",
    standard="usb-b-receptacle",
    refs=[("M1", "shell, insert and tongue"), ("B14", "orange insert"), ("S13", "with the plug in"), ("REAR", "maker picture")],
    build=["Use the shared USB-B socket; its plastic is orange."],
)

# ---- loose parts in the box ----------------------------------------------------------------------------------------------
P.part(
    "hex_key",
    "Hex key",
    "other",
    dict(
        w=ph(22.0, "B15", "short arm; scale of the mat beside it", 4),
        d=ph(48.0, "B15", "long arm", 6),
        h=est(2.0, "fits the screw of the adapter", 0.3),
    ),
    profile=dict(
        kind="path", path=[[-10, -24, 1], [-10, 20, 1], [-8, 22.5, 1], [11, 23, 1]], dia=2.0, c="photo", src="B15", tol=5
    ),
    look=dict(type="other"),
    material="steel",
    colour="#8d8d8f",
    finish="plated",
    refs=[("B15", "in the box"), ("S21", "in use"), ("M3", '"Allen wrench"')],
    build=["Bent six-sided bar."],
)
P.part(
    "power_cord",
    "Power cord",
    "cable",
    dict(dia=ph(7.0, "B15", "round black cord", 1), length=est(1500, "the guide gives no length", 400)),
    profile=dict(
        kind="path", path=[[0, 0, 3.5], [0, -60, 3.5], [40, -110, 3.5], [140, -120, 3.5]], dia=7.0, c="photo", src="B15", tol=2
    ),
    look=dict(type="cable"),
    material="PVC",
    colour="#141415",
    finish="satin black",
    standard="iec-c13-plug",
    refs=[
        ("B15", "coiled, C13 plug"),
        ("S11", "plugged in"),
        ("UB_P", "cord of a unit sold in Japan: two flat pins and a green-yellow earth wire"),
        ("M3", "in the box"),
    ],
    build=["Use the shared C13 cord."],
    unknown=["length"],
)
P.part(
    "usb_cable",
    "USB cable",
    "cable",
    dict(dia=ph(4.5, "B15", "round black cable", 1), length=est(1500, "the guide gives no length", 500)),
    profile=dict(
        kind="path", path=[[0, 0, 2.3], [0, -60, 2.3], [-40, -110, 2.3], [-140, -120, 2.3]], dia=4.5, c="photo", src="B15", tol=2
    ),
    look=dict(type="cable"),
    material="PVC",
    colour="#141415",
    finish="satin black, with a ferrite block",
    standard="usb-b-plug",
    refs=[
        ("B15", "in its bag"),
        ("S13", "plug in the socket"),
        ("UB_P", "whole cable with its ferrite block"),
        ("M3", "in the box"),
    ],
    build=["Use the shared USB-B cable."],
    unknown=["length"],
)
# the later run's disc and adapter: supplied here as loose pieces, not shown
pt = lambda v, how, tol=1.0: photo(v, "PRT", how, tol)
SPIRAL = []
for k in range(30):
    q = round(144.0 - 2.832 * k, 3)
    SPIRAL += [[q + 0.6, 2.2], [q + 0.4, 1.95], [q - 0.4, 1.95], [q - 0.6, 2.2]]
P.part(
    "acrylic_disc",
    "Control disc of the later run, black acrylic",
    "platter",
    dict(
        dia=pt(300.8, "same size as the vinyl disc: taken as the scale of the picture", 1.5),
        h=photo(2.2, "PRF", "edge in the straight front picture", 0.5),
    ),
    dims=dict(
        groove_turns=pt(30, "one spiral groove from the edge inward", 1),
        groove_pitch=pt(2.83, "from turn to turn", 0.05),
        groove_outer_r=pt(144.0, "first turn"),
        groove_inner_r=pt(61.9, "last turn; the inside is smooth", 2.5),
        groove_w=est(1.0, "soft lines in the picture", 0.4),
        groove_depth=est(0.25, "not seen from the side", 0.15),
        stripe_w=pt(6.5, "white stripe from the middle to the edge", 0.4),
        screw_hole_dia=pub(6.0, "M6", '"three holes (6 mm)" for a disc of your own'),
        screw_hole_r=photo(15.0, "SPD", "three holes 120 degrees apart", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=r3([[3.8, 0], [150.4, 0], [150.4, 2.2]] + SPIRAL + [[3.8, 2.2], [3.8, 0]])),
            dict(box=[146.4, 6.5, 0.03], at=[77.1, 0, 2.2], colour="#ececec"),
        ]
        + [
            dict(
                cyl=[6.0, 9],
                at=[round(15 * math.sin(math.radians(a)), 3), round(-15 * math.cos(math.radians(a)), 3), -3],
                cut=True,
            )
            for a in (30, 150, 270)
        ],
        c="photo",
        src="PRT+SPD",
        tol=1.0,
    ),
    look=dict(type="platter"),
    material="acrylic",
    colour="#0f0f10",
    finish="gloss black, the groove a little brighter; also sold in white",
    refs=[
        ("SPD", "the disc on its own"),
        ("PRT", "on the unit, straight from above"),
        ("DATA", "what is new in the later run"),
        ("WHITE", "white version"),
    ],
    build=[
        "Swap it for the vinyl disc to build the later run.",
        "One spiral groove, white stripe, four holes; the zone of the maker logo on the left stays blank.",
    ],
    unknown=["depth of the groove"],
)
P.part(
    "quick_release",
    "Quick release adapter of the later run",
    "other",
    dict(
        dia=pt(38.0, "as the first adapter; share of its own plate in the spare part picture", 1.0),
        h=photo(9.0, "SPA2", "side wall against the width", 1.2),
    ),
    dims=dict(
        top_dia=pt(33.9, "inner end of the bevel", 0.8),
        hole_dia=photo(8.2, "SPA2", "share of the width", 0.6),
        button_w=photo(4.6, "SPA2", "square release button in the side", 0.8),
        button_out=photo(2.5, "SPA2", "stands out of the side", 0.8),
        plate_dia=m1(45.0, "the same plate below the disc"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.1, 0], [18.6, 0], [19.0, 0.4], [19.0, 7.4], [17.0, 9.0], [4.1, 9.0], [4.1, 0]]),
            dict(box=[4.6, 3.6, 4], r=0.6, bevel=0.5, at=[-17.5, 0, 3.6], axis=[-1, 0, 0]),
        ],
        c="photo",
        src="PRT+SPA2",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#17181a",
    finish="black anodised, satin",
    refs=[
        ("SPA2", "side with the button"),
        ("SPA", "adapter, plate and three countersunk screws"),
        ("PRT", "on the unit"),
        ("DATA", "named as new"),
    ],
    build=["Puck with a wide bevel and a square button in its side; press it to take the disc off."],
    unknown=["spring lock inside"],
)

# ---- places: case --------------------------------------------------------------------------------------------------------
MX, MY = 185.0, 206.25
P.place("case_shell", "body", MX, MY, m1(Z0))
P.place(
    "front_wall",
    "front_wall",
    MX,
    ph(410.6, "B04+B01", "middle of the sheet; its face lies at 411.6"),
    ph(22.9, "B04", "lower edge above the desk"),
    parent="body",
)
P.place("top_plate", "top_plate", MX, MY, m1(ZT), parent="body")
for n, (a, b, t) in enumerate(
    (
        (7.4, 7.2, 20),
        (185.0, 7.2, 65),
        (362.6, 7.2, 10),
        (7.4, 140.4, 50),
        (362.6, 140.4, 80),
        (7.4, 272.0, 35),
        (362.6, 272.0, 5),
        (7.4, 405.2, 70),
        (185.0, 405.2, 30),
        (362.6, 405.2, 55),
    )
):
    P.place("plate_screw", f"top_plate.screw_{n + 1}", g6(a), g6(b), m1(ZT), rot=t, face="top", parent="top_plate")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot", f"foot_{n}", a, b, m1(1.6), parent="body")
    P.place("foot_pad", f"foot_{n}.pad", a, b, m1(0.0), parent=f"foot_{n}")
for n, (a, b) in enumerate(((228.24, 186.6), (224.19, 275.2), (145.89, 275.2), (141.85, 186.6))):
    P.place(
        "base_screw",
        f"base_screw_{n + 1}",
        m1(a),
        photo(
            b,
            "U1+U2",
            "two photos of the later run from below, cameras solved; there the four x values are the same as in the drawing of the first run",
            1.5,
        ),
        m1(Z0),
        face="bottom",
        parent="body",
    )
P.place(
    "edge_screw", "base_screw_5", est(185.5, FROM_LATER, 1.5), est(406.0, FROM_LATER, 2.5), m1(Z0), face="bottom", parent="body"
)
P.place(
    "rating_label",
    "rating_label",
    est(LBX, FROM_LATER, 2.5),
    est(LBY, FROM_LATER, 2.5),
    m1(Z0),
    face="bottom",
    rot=180,
    parent="body",
)
P.place(
    "serial_sticker",
    "serial_sticker",
    est(91.15, FROM_LATER, 2.0),
    est(311.05, FROM_LATER, 2.0),
    m1(Z0),
    face="bottom",
    rot=180,
    parent="body",
)
P.place("platter_well", "well", CX, CY, wl(75.9, tol=1.0), parent="body")
for n, (a, b) in enumerate(((1, -1), (1, 1), (-1, 1), (-1, -1))):
    P.place(
        "well_screw",
        f"well.screw_{n + 1}",
        wl(185.0 + 49.0 * a),
        wl(229.265 + 49.0 * b),
        wl(79.6, "head just below the inner floor", 1.0),
        rot=25 * n,
        face="top",
        parent="well",
    )
P.place("motor_rotor", "motor.rotor", CX, CY, est(RO, "its top at 89.5 is measured, the lower end is hidden", 6), parent="well")

# ---- places: platter and disc --------------------------------------------------------------------------------------------
P.put(
    "platter",
    "platter.platter",
    (CX, CY),
    "platter",
    "Motor platter",
    rim=dict(
        bottom_r=165.5,
        bottom_h=0,
        lip_r=163.9,
        cone_bottom_h=up(90.32),
        cone_top_r=151.1,
        cone_top_h=up(97.99),
        chamfer_top_r=149.0,
        top_h=PT,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=t, count=n, dot_mm=b, first_deg=q, reads=w)
            for (r, n, q, b, _), t, w in zip(ROWS, (153.04, 155.80, 159.05, 162.29), ("+7.1 %", "+3.4 %", "33 1/3", "-3.2 %"))
        ],
        rise_mm=0.5,
        lit="red strobe lamp in the motor dial",
    ),
    slipmat=dict(dia=293.0, top_h=up(101.04), thickness=1.1),
    control_disc=dict(
        dia=300.8, top_h=up(103.34), thickness=2.0, label_dia=100.0, stripe=dict(r0=19.0, r1=50.0, w=5.3, at_deg=90)
    ),
    motorised=True,
    top_dia=298.0,
    manual_ref="1",
)
P.place(
    "platter_damper", "platter.damper", CX, CY, est(88.8, "glued into the hollow of the platter", 2), parent="platter.platter"
)
for n, s in (("l", -1), ("r", 1)):
    P.place(
        "hub_pin",
        f"platter.pin_{n}",
        ph(185.0 + 23.5 * s, "B08", tol=0.5),
        CY,
        est(84.5, "it hangs down into the hole of the rotor", 2),
        parent="platter.platter",
        note="pins and holes turn with the motor; any angle is right",
    )
P.put("spindle", "platter.spindle", (CX, CY), "platter", "Spindle")
P.place("slip_mat", "platter.slip_mat", CX, CY, m1(99.94), parent="platter.platter")
P.place("disc_plate", "platter.disc_plate", CX, CY, m1(101.04), parent="platter.control_disc")
P.place("control_disc", "platter.control_disc", CX, CY, m1(101.34), parent="platter.slip_mat")
P.place("disc_label", "platter.label", CX, CY, m1(103.24), parent="platter.control_disc")
P.place("disc_label", "platter.label_below", CX, CY, m1(101.44), face="bottom", parent="platter.control_disc")
for n, a in enumerate((90, 210, 330)):
    P.place(
        "disc_screw",
        f"platter.disc_screw_{n + 1}",
        ph(round(185 + 15 * math.sin(math.radians(a)), 3), "B09", tol=0.3),
        ph(round(229.265 - 15 * math.cos(math.radians(a)), 3), "B09", tol=0.3),
        m1(101.33),
        face="bottom",
        rot=40 * n,
        parent="platter.disc_plate",
    )
P.place("adapter", "platter.adapter", CX, CY, m1(103.34), parent="platter.control_disc")
P.place(
    "adapter_screw",
    "platter.adapter_screw",
    est(177.5, "its inner end lies in the slot of the spindle", 2),
    CY,
    m1(107.33),
    axis=(-1, 0, 0),
    parent="platter.adapter",
)
P.place(
    "acrylic_disc", "later_run.control_disc", CX, CY, m1(101.34), shown=False, note="later run: takes the place of the vinyl disc"
)
P.place(
    "quick_release",
    "later_run.adapter",
    CX,
    CY,
    est(103.54, "on top of the acrylic disc", 0.5),
    shown=False,
    note="later run: takes the place of the adapter with the grub screw",
)

# ---- places: keys, strip, fader ------------------------------------------------------------------------------------------
KEYS = (
    [("strip.cue_mode", "strip", "CUE MODE", 21.76, 35.31, "#8fd4ff", "11")]
    + [
        (f"strip.deck_{n}", "strip", f"DECK {n}", x, 64.51, "#86f7b4", "12")
        for n, x in ((1, 44.79), (2, 62.79), (3, 80.79), (4, 98.79))
    ]
    + [(f"pitch.range_{n}", "pitch", f"{n}%", x, 64.51, "#8fd4ff", "7") for n, x in ((8, 289.22), (16, 307.22), (50, 325.22))]
)
for i, g, t, x, y, c, ref in KEYS:
    P.put(
        "key_cap",
        i,
        (g6(x), g6(y)),
        g,
        t if g == "strip" else f"Pitch range +-{t[:-1]} %",
        label=t,
        light_color=c,
        manual_ref=ref,
        hole=dict(w=12.13, d=12.13, corner_r=1.03),
    )
P.place("strip_bezel", "strip.bezel", g6(103.76), g6(35.005), H, parent="top_plate")
P.put(
    "strip_face",
    "strip.touch_strip",
    (g6(103.75), g6(35.0)),
    "strip",
    "Touch strip",
    z_base=round(87.65 - 0.8, 3),
    manual_ref="10",
    ticks=dict(x0=55.38, pitch=16.125, count=7, rows_y=[29.25, 40.76], w=2.70, d=5.45, note="oval dents, no print"),
)
for k in range(8):
    P.put(
        "strip_led",
        f"strip.led_{k + 1}",
        (g6(round(47.31 + 16.125 * k, 3)), g6(28.35)),
        "strip",
        f"Touch strip light {k + 1}",
        z_base=87.65,
        light_color=("#bc8cfd", "#d5a3f9", "#d9f4f9", "#f64977", "#f4c140", "#e5fd71", "#0af48f", "#768cf6")[k],
        manual_ref="10",
    )
P.place("fader_bezel", "pitch.bezel", g6(266.235), g6(35.005), H, parent="top_plate")
P.place(
    "fader_lever",
    "pitch.fader_lever",
    g6(266.24),
    g6(35.01),
    est(83.5, "slider below the plate is not seen", 3),
    parent="pitch.fader",
)
P.put(
    "fader_cap",
    "pitch.fader",
    (g6(266.24), g6(35.01)),
    "pitch",
    "Pitch fader",
    cap=dict(w=20.0, d=18.2, h=FC, color="#d7d8da", finish="satin silver", line=True, line_color="#0c0c0d"),
    slot=dict(y=35.01, x0=g6(211.0), x1=g6(321.5), w=2.8),
    travel_mm=100.0,
    range="+-8, +-16 or +-50 %; minus is left",
    orientation="horizontal",
    scale=dict(printed_ticks=10, pitch_mm=10.0),
    manual_ref="8",
)
P.put("zero_lens", "pitch.zero_light", (g6(266.24), g6(15.20)), "pitch", "Light at pitch zero", label="0", manual_ref="8")
P.put(
    "arrow_lens", "pitch.takeover_left", (g6(199.965), g6(15.20)), "pitch", "Takeover light, left", arrow="left", manual_ref="9"
)
P.put(
    "arrow_lens",
    "pitch.takeover_right",
    (g6(332.515), g6(15.20)),
    "pitch",
    "Takeover light, right",
    arrow="right",
    rot_deg=180,
    manual_ref="9",
)

# ---- places: transport ---------------------------------------------------------------------------------------------------
for n, y, c in ((45, 327.745, "#2f6f96"), (33, 346.755, "#59cfff")):
    P.put(
        "rpm_key",
        f"transport.rpm_{n}",
        (g6(343.51), g6(y)),
        "transport",
        f"{n} RPM",
        label=f"{n} RPM",
        cap_text=f"{n} RPM",
        light_color=c,
        manual_ref="6",
    )
SX, SY = g6(336.91), g6(384.11)
P.put(
    "start_frame",
    "transport.start_stop",
    (SX, SY),
    "transport",
    "START STOP",
    cap_text="START\u2022STOP",
    label="START\u2022STOP",
    manual_ref="5",
)
P.place(
    "start_plate", "transport.start_stop.plate", SX, SY, sh(88.9, "its face lies at 89.8", 0.4), parent="transport.start_stop"
)
QX, QY = g6(292.85), g6(382.83)
P.put(
    "motor_sleeve",
    "transport.motor",
    (QX, QY),
    "transport",
    "Motor on/off dial",
    face_dia=25.0,
    cap_dia=27.5,
    legend="OFF, ON and MOTOR on the cap",
    positions=2,
    manual_ref="4",
)
P.place("motor_cap", "transport.motor.cap", QX, QY, ph(103.9, "B11", "its face lies at 109.9", 1.5), parent="transport.motor")
P.put(
    "strobe_lamp",
    "transport.strobe_light",
    (dl(292.85 + LX0, "B05+PTOP", "middle of the window", 0.6), dl(382.83 + LY0, "B05+PTOP", "middle of the window", 0.6)),
    "transport",
    "Strobe light",
    arc=dict(centre=[292.85, 382.83], r=14.1, from_deg=287.3, to_deg=371.8),
    manual_ref="4",
)
P.place(
    "dial_shaft",
    "transport.motor.shaft",
    QX,
    QY,
    est(39.7, "its upper end inside the cap at about 107.9", 6),
    parent="transport.motor.cap",
)

# ---- places: rear wall ---------------------------------------------------------------------------------------------------
P.place("ac_module", "rear.ac_module", m1(IX), m1(0.0), m1(MZ), face="rear", parent="body")
P.put(
    "rocker", "rear.power_switch", (m1(331.4), m1(61.57)), "rear", "Power switch", face="rear", face_y=-1.5, manual_ref="rear 2"
)
P.put("ac_inlet", "rear.ac_in", (m1(IX), m1(IZ)), "rear", "Power inlet", face="rear", face_y=-2.4, manual_ref="rear 1")
P.put(
    "torque_switch",
    "rear.torque",
    (m1(292.0), m1(43.24)),
    "rear",
    "Motor torque",
    face="rear",
    label="MOTOR TORQUE",
    manual_ref="rear 3",
)
P.put("usb_b", "rear.usb", (m1(UX), m1(UZ)), "rear", "USB", face="rear", label="USB", manual_ref="rear 4")

# ---- places: loose parts, not shown --------------------------------------------------------------------------------------
P.place(
    "hex_key", "box.hex_key", est(430.0, "loose part, any place", 50), est(300.0, "loose part, any place", 50), 0, shown=False
)
P.place("power_cord", "box.power_cord", m1(IX), est(-20.0, "plugged in when it is wanted", 10), m1(IZ - 3.5), shown=False)
P.place("usb_cable", "box.usb_cable", m1(UX), est(-20.0, "plugged in when it is wanted", 10), m1(UZ - 2.3), shown=False)

# ---- printing ------------------------------------------------------------------------------------------------------------
LIGHT, GREY = "#e9eaec", "#585c66"


def say(t, x0, y0, x1, y1, src="G6", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(abs(y1 - y0), 2), color=k.pop("color", LIGHT), **k)


P.print(
    "printed_arc",
    [15.0, 59.265, 355.0, 399.265],
    "G6",
    centre=[185.0, 229.265],
    r_outer=170.0,
    arcs=[dict(a0=0, a1=360, w0=2.6, w1=2.6)],
    color=GREY,
    note="grey ring round the platter, from the opening at 167.4 to 170.0",
)
P.print("printed_fill", [34.34, 56.45, 109.16, 72.58], "G6", corner_r=3.0, color=GREY, note="grey field round the DECK keys")
P.print("printed_fill", [279.06, 56.45, 335.37, 72.58], "G6", corner_r=3.0, color=GREY, note="grey field round the range keys")
say("CUE MODE", 15.30, 44.73, 28.27, 47.35)
for n, a, b in ((1, 40.37, 48.74), (2, 58.37, 67.14), (3, 76.37, 85.10), (4, 94.37, 103.18)):
    say(f"DECK {n}", a, 73.95, b, 76.57)
say("PITCH RANGE SELECT", 292.60, 52.23, 321.99, 54.84)
for t, a, b in (("8%", 287.17, 291.19), ("16%", 304.55, 309.92), ("50%", 322.35, 328.02)):
    say(t, a, 73.95, b, 76.57)
for k in range(11):
    x = round(216.24 + 10 * k, 2)
    if k != 5:
        P.print(
            "printed_line",
            [round(x - 0.27, 2), 13.95, round(x + 0.27, 2), 16.45],
            "G6",
            points=[[x, 13.95], [x, 16.45]],
            line_mm=0.53,
            color=LIGHT,
            note="tick of the pitch scale",
        )
P.print(
    "printed_line",
    [199.40, 9.23, 201.28, 9.77],
    "G6",
    points=[[199.40, 9.50], [201.28, 9.50]],
    line_mm=0.5,
    color=LIGHT,
    note="minus",
)
P.print(
    "printed_line",
    [331.19, 9.23, 333.07, 9.77],
    "G6",
    points=[[331.19, 9.50], [333.07, 9.50]],
    line_mm=0.5,
    color=LIGHT,
    note="plus",
)
P.print(
    "printed_line",
    [331.86, 8.56, 332.40, 10.44],
    "G6",
    points=[[332.13, 8.56], [332.13, 10.44]],
    line_mm=0.5,
    color=LIGHT,
    note="plus",
)
say("0", 265.45, 8.34, 267.01, 10.70)
for s, x in ((1, 199.965), (-1, 332.515)):
    P.print(
        "printed_line",
        [round(x - 2.6, 2), 12.2, round(x + 2.6, 2), 18.2],
        "G6",
        points=[[round(x + s * a, 2), round(15.2 + b, 2)] for a, b in ((-2.45, 0), (2.38, -2.78), (2.38, 2.78), (-2.45, 0))],
        line_mm=0.4,
        color="#0b0b0c",
        note="dark gap round the triangle light",
    )
say("TWELVE", 48.60, 380.27, 66.47, 384.86, note="model name")
P.brand([13.68, 377.01, 44.44, 388.00], "G6", "maker logo")
P.brand([300.42, 87.22, 333.29, 95.05], "G6", "logo of the software partner")
# on the keys, the disc and the dial: level = height above the top face
for n, y in ((45, 327.745), (33, 346.755)):
    say(f"{n} RPM", 338.06, round(y - 1.3, 2), 348.96, round(y + 1.3, 2), level=1.83, color="#b4b9bf", on_piece="rpm_key")
say("START\u2022STOP", 325.83, 382.56, 347.96, 385.66, level=1.92, on_piece="start_plate")
P.print(
    "printed_line",
    [204.0, 226.62, 235.0, 231.91],
    "G6",
    level=up(103.36),
    color="#f2f2f0",
    note="white stripe on the label, from under the adapter to the edge of the label",
)
P.brand([141.2, 225.9, 159.9, 232.6], "G6", "maker logo on the label", level=up(103.36))
P.print(
    "printed_arc",
    [45.5, 89.765, 324.5, 368.765],
    "B15",
    centre=[185.0, 229.265],
    r_outer=140.2,
    arcs=[dict(a0=0, a1=360, w0=1.4, w1=1.4)],
    level=up(101.06),
    color="#e4e4e2",
    note="white ring on the slip mat, hidden under the disc",
)
TURN = 30.0
DC = (292.85, 382.83)  # the photos show the cap 30 degrees further than the drawing


def round_text(t, r, a0, a1, h, **k):
    P.print(
        "printed_arc_text",
        [round(DC[0] - r - h, 2), round(DC[1] - r - h, 2), round(DC[0] + r + h, 2), round(DC[1] + r + h, 2)],
        "G6+B11",
        text=t,
        centre=list(DC),
        r_mm=r,
        from_deg=round(a0 + TURN, 1),
        to_deg=round(a1 + TURN, 1),
        size_mm=h,
        level=up(109.9),
        color=LIGHT,
        note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
        **k,
    )


round_text("ON", 8.95, 18.4, 37.3, 2.15)
round_text("OFF", 8.95, 227.7, 252.1, 2.15)
round_text("MOTOR", 11.1, 162.1, 112.0, 2.15, reads="from outside")
for r, a in ((10.13, 43.9), (10.31, 220.7)):
    x, y = az(r, a + TURN)
    P.print(
        "printed_dots",
        [round(DC[0] + x - 0.5, 2), round(DC[1] + y - 0.5, 2), round(DC[0] + x + 0.5, 2), round(DC[1] + y + 0.5, 2)],
        "G6+B11",
        points=[[round(DC[0] + x, 2), round(DC[1] + y, 2)]],
        dot_mm=1.0,
        level=up(109.9),
        color=LIGHT,
        note="dot beside ON or OFF",
    )
# walls: x (or y) and height above the desk
rear = lambda t, x0, z0, x1, z1, src="M1", **k: P.print(
    "printed_text", [x0, z0, x1, z1], src, face="rear", text=t, size_mm=round(z1 - z0, 2), color=LIGHT, **k
)
rear("AC INPUT: 100-240V~ 50/60Hz 60W", 308.8, 73.7, 351.2, 76.05, src="REAR")
rear("MOTOR", 287.27, 52.64, 296.55, 54.99)
rear("TORQUE", 286.84, 49.47, 297.23, 51.82)
rear("HIGH", 296.71, 42.23, 301.92, 44.23)
rear("LOW", 282.6, 42.23, 287.4, 44.23)
rear("USB", 260.65, 52.64, 265.79, 54.99)
rear("TWELVE", 43.15, 47.09, 91.82, 59.81, note="model name")
UL = lambda pts, w, note: P.print(
    "printed_line",
    [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts) + 0.01, max(q[1] for q in pts) + 0.01],
    "M1",
    face="rear",
    points=pts,
    line_mm=w,
    color=LIGHT,
    note=note,
)
UL([[272.3, 53.88], [267.6, 53.88]], 0.38, "USB sign: stem")
UL([[267.7, 54.35], [266.84, 53.88], [267.7, 53.42], [267.7, 54.35]], 0.3, "USB sign: arrow")
UL([[271.4, 53.88], [270.4, 54.87], [269.2, 54.87]], 0.38, "USB sign: upper branch")
UL([[270.5, 53.88], [269.5, 52.85], [268.7, 52.85]], 0.38, "USB sign: lower branch")
UL([[268.95, 52.6], [268.35, 52.95]], 0.7, "USB sign: block at the end of the lower branch")
for x, z, d in ((272.30, 53.88, 1.24), (269.20, 54.87, 0.82)):
    P.print(
        "printed_dots",
        [round(x - d / 2, 2), round(z - d / 2, 2), round(x + d / 2, 2), round(z + d / 2, 2)],
        "M1",
        face="rear",
        points=[[x, z]],
        dot_mm=d,
        color=LIGHT,
        note="USB sign",
    )
P.brand([133.35, 35.34, 234.03, 71.22], "M1", "maker logo, printed white", face="rear")
P.brand([129.3, 32.8, 240.7, 73.3], "B04", "maker logo, white inlay about 0.4 deep", face="front")
for f in ("left", "right"):
    P.brand([150.3, 32.2, 262.9, 73.9], "G5", "maker logo, white inlay about 0.4 deep", face=f)
# the underside: places in the unit's own axes; seen from below with the rear edge up, the words run from high x to low x and stand upright
WL = "#d9d6cc"


def low(kind, rect, what=None, **kw):
    return dict(kind=kind, rect=rect, src="U1", c="est", tol=1.0, **(dict(what=what) if what else {}), **kw)


def lowt(text, x0, y0, x1, y1, size, **kw):
    return low(
        "printed_text",
        [x0, y0, x1, y1],
        text=text,
        size_mm=size,
        color=kw.pop("color", WL),
        on=kw.pop("on", "rating_label"),
        reads="from below with the rear edge up: from high x to low x",
        **kw,
    )


SMALL = lambda x0, y0, x1, y1, what: low(
    "printed_text", [x0, y0, x1, y1], what, text=None, size_mm=1.3, color=WL, on="rating_label"
)
P.extra["bottom_panel"] = dict(
    note="Read on the underside of a used unit of the LATER run, laid flat with its solved camera: places within 1 mm of each other, the whole label within 2.5 mm on the unit. The label of the first run was never photographed: it is taken over, not proven. x and y as on the top of the unit.",
    prints=[
        low("approval_mark", [207.4, 288.0, 222.2, 309.2], "round mark of the test house with its name below: keep blank"),
        SMALL(205.6, 310.6, 222.6, 321.0, "four lines of standards beside the round mark: not readable, use grey lines"),
        SMALL(185.5, 288.7, 201.5, 299.8, "five lines with the address of the maker: keep blank"),
        low("approval_mark", [175.1, 290.0, 180.0, 299.0], "crossed-out bin with its bar: keep blank"),
        low("approval_mark", [160.0, 292.0, 169.2, 299.4], "tick mark in a triangle: keep blank"),
        low("approval_mark", [147.9, 292.0, 155.4, 298.6], "CE: keep blank"),
        low("approval_mark", [132.6, 291.8, 141.4, 298.7], "FCC: keep blank"),
        SMALL(133.0, 288.0, 162.6, 290.2, "one line, begins with CAN ICES-3: the rest is not readable"),
        lowt("ENGINEERED IN THE USA", 167.0, 303.4, 198.0, 305.8, 1.9),
        lowt("MADE IN TAIWAN", 137.3, 303.2, 158.6, 305.6, 1.9),
        lowt("WARNING: This product may contain Chemicals known", 134.0, 309.2, 202.2, 311.8, 1.8),
        lowt("to the State of California to cause cancer, or birth", 138.0, 312.6, 198.6, 315.2, 1.8),
        lowt("defects or other reproductive harm", 147.2, 316.3, 190.0, 318.8, 1.8),
        lowt("Equipment must be connected to a grounded mains socket-outlet.", 141.2, 323.0, 222.0, 325.3, 1.7),
        SMALL(132.6, 326.2, 222.0, 328.7, "the same notice in another language: not readable"),
        SMALL(174.0, 330.1, 222.0, 332.6, "the same notice in another language: not readable"),
        SMALL(131.6, 334.2, 222.0, 336.6, "radio notice of the FCC, line 1 of 4"),
        SMALL(131.6, 337.2, 222.0, 339.6, "line 2 of 4"),
        SMALL(131.6, 340.3, 222.0, 342.7, "line 3 of 4"),
        SMALL(187.4, 343.6, 222.0, 345.7, "line 4 of 4"),
        low("printed_frame", [131.3, 348.6, 222.6, 389.2], "frame round the caution notice", line_mm=0.5, corner_r=1.5, color=WL),
        low("printed_frame", [157.8, 351.4, 196.2, 359.4], "thin frame round CAUTION", line_mm=0.3, corner_r=0, color=WL),
        low("printed_fill", [157.8, 359.2, 196.2, 367.2], "white bar", color=WL),
        lowt("CAUTION", 164.9, 353.3, 186.3, 357.2, 3.6, note="thin strokes"),
        lowt("RISK OF ELECTRIC SHOCK", 160.4, 360.2, 193.5, 362.4, 2.1, color="#1e1e20"),
        lowt("DO NOT OPEN", 168.9, 363.6, 186.0, 366.0, 2.1, color="#1e1e20"),
        low("printed_icon", [198.3, 350.4, 216.8, 367.1], icon="white triangle with a black lightning arrow", color=WL),
        low("printed_icon", [137.1, 350.2, 155.2, 366.9], icon="white triangle with a black exclamation mark", color=WL),
    ]
    + [
        SMALL(a, b, c, d, f"small print of the caution notice, line {k} of 6: not readable")
        for k, (a, b, c, d) in enumerate(
            (
                (154.0, 368.9, 200.5, 371.0),
                (147.0, 371.8, 206.7, 374.0),
                (142.0, 375.3, 211.5, 377.6),
                (145.0, 378.2, 209.0, 380.5),
                (142.0, 381.2, 211.0, 383.6),
                (150.0, 384.4, 216.0, 386.8),
            ),
            1,
        )
    ]
    + [
        low(
            "number_zone",
            [56.4, 303.2, 125.9, 318.9],
            "white sticker with a bar code (x 58 to 124, y 305 to 313.7) and the serial number below it: make one up",
            color="#eceae4",
            on="serial_sticker",
        )
    ],
)

# ---- pictures, cameras, spare parts --------------------------------------------------------------------------------------
P.camera_file("HERO", "work/cam-hl.json", "HERO", "solved on 21 printed labels")
P.camera_file("B01", "work/cam-01.json", "B01", None)
P.camera_file("B06", "work/cam-06.json", "B06", None)
P.camera_file("B13", "work/cam-13.json", "B13", "close-up of the rear right part")
P.camera_file("B05", "work/cam-05.json", "B05", "unit without mat and disc")
P.camera_file("B11", "work/cam-11.json", "B11", "close-up of the dial and START STOP")
P.camera_file("WHITE", "work/cam-dj.json", "WHITE", "maker picture of 2700 px; its disc is the white one of a later delivery")
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "PTOP",
        "work/flat.json",
        "the plan of the packet laid over the maker's straight top picture; the fader cap and the spindle stand high and lean a little out of place there",
    )
IMG, SHOP = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/original/products/", "https://instrumentalparts.com/"
for parts, number, pic, page, shows in (
    ("hex_key", "MT1104485", "376575/111017/allen-wrench-2__49463.1544686108.jpg", "allen-wrench/", "hex key"),
    (
        "key_cap",
        "PT1210614",
        "364304/109301/button-touch-fx-and-shift-rane-dj-1__91715.1544684614.jpg",
        "button-touch-fx-and-shift-rane-dj/",
        "square key cap from the side, with its skirt",
    ),
    (
        "strip_face",
        "OTMAS130-B10K",
        "364154/116823/OTMAS130-B10K__79441.1677617740.png",
        "fsr-strip-rane-dj/",
        "touch strip with its dents and flat cable",
    ),
    (
        "motor_cap",
        "PT351060407",
        "364322/116466/PT351060407__70200.1663338881.png",
        "knob-rane-dj-pt351060407/",
        "cap of the motor dial",
    ),
    ("fader_cap", "PT0710631203", "364214/117050/PT710631203__53120.1687874150.jpg", "knob-slide-denon-dj/", "pitch fader cap"),
    (
        "foot",
        "TWMT123060201",
        "779012/116669/TWMT123060201__82225.1673539079.png",
        "metal-foot---rane-twelve---twmt123060201/",
        "foot from above",
    ),
    (
        "foot_pad",
        "TWMT123060201",
        "779012/116670/TWMT123060201_2__80603.1673539079.png",
        "metal-foot---rane-twelve---twmt123060201/",
        "foot from below with its pad",
    ),
    (
        "motor_rotor",
        "MD996EYAH01",
        "778821/116460/MD996YAH01__59415.1662126742.jpg",
        "motor-rane-md996eyah01/",
        "motor from above: rotor, brass seat, four posts",
    ),
    (
        "motor_rotor",
        "MD996EYAH01",
        "778821/116461/MD996YAH01_2__75155.1662126742.jpg",
        "motor-rane-md996eyah01/",
        "motor from below: mounting plate and driver board",
    ),
    ("platter", "TWMT35052110301", "364589/113648/TWMT35052110301__83256.1550653215.jpg", "platter-rane-dj/", "bare platter"),
    (
        "quick_release",
        "TWMT120442502",
        "390986/115166/TWMT120442502__06795.1567611884.jpg",
        "quick-release-adapter-assembly-twmt120442502/",
        "adapter, plate and three countersunk screws",
    ),
    (
        "quick_release",
        "TWMT120442502",
        "390986/116117/TWMT120442502__92843.1640719238.jpg",
        "quick-release-adapter-assembly-twmt120442502/",
        "side with the release button",
    ),
    (
        "acrylic_disc",
        "NP612RAN38",
        "391041/115254/NP612RAN38__85298.1568313411.jpg",
        "rane-twelve-black-acrylic-disk-np612ran38/",
        "black acrylic disc",
    ),
    (
        "motor_sleeve",
        "MT322031102",
        "765480/115545/MT322031102__63069.1577127633.jpg",
        "rane-twelve-light-cap-mt322031102/",
        "chrome sleeve with window and cut rim",
    ),
    (
        ["start_frame", "start_plate"],
        "TWPT0710630704",
        "364664/116665/TWPT0710630704__03641.1673538968.png",
        "button-start-stop-rane-dj-twpt0710630704/",
        "START STOP key: frosted body and black brushed plate",
    ),
    (
        "dial_shaft",
        "MT3540202",
        "364052/117361/MT3540202__38081.1721762564.png",
        "spindle-rane-dj/",
        "brass shaft with splines, groove and flat",
    ),
    (
        "power_cord",
        "PW63200UC01",
        "359058/116381/PW63200UC01__88339.1658340193.png",
        "power-cord-pw63200uc01/",
        "power cord, 110 V",
    ),
    (
        "plate_screw",
        "SC2605FIBI",
        "364521/116664/SC2605FIBI__28350.1673538946.png",
        "screw-rane-dj-sc2605fibi/",
        "black countersunk cross-head screw; most likely the screw of the top plate",
    ),
):
    P.spare(parts, number, IMG + pic, SHOP + page, shows)

P.gaps = [
    "Bottom: no picture of the underside of the FIRST run was found (maker, shops, reviews, used listings and the spare part shop were searched). Two photos show the underside of a used unit of the LATER run. From them come the depth of the four motor screws (their x values are those of the first run's drawing), one more screw at the front edge, the rating label and the serial sticker: the last three are marked as estimates for the first run. The later run shows no vents and no other screws below, apart from its sunk socket field.",
    "Grub screw of the adapter (width, depth, hex size): no picture of the loose screw was found, it is only seen from outside with the key in it. M4 is the largest usual screw for the drawn hole of 4.3; the length is a guess.",
    "Shaft of the motor dial: the spare part picture gives only its proportions. The spare sleeve of the dial belongs to another revision (window 77.9 instead of 84.5 degrees wide).",
    "Inside: boards, power supply, wiring and the slider of the pitch fader are not shown anywhere open to us. The motor, its spindle seat and the well were read from two photos without platter and from the spare part pictures. The spare part picture of the motor shows four posts: they are the four bright screws in the well.",
    "Heights of START STOP and of the RPM keys: the drawing shows them 0.25 to 0.66 mm higher than the solved photos; the packet uses the photos and names the drawing values here: START rim 90.66, RPM keys 89.96.",
    "The lower end of the platter rim (about 83.5), the thickness of the rubber ring and the length of the pins are hidden in every picture: estimates.",
    "Depth of the side grooves (about 0.8) and of the white logo inlays (about 0.4) is an estimate from close-ups.",
    "Published width 368 is the top plate (368.5); over the folded sides the case is 370.0. The sister packet of the TWELVE MKII took 368 for the outer line, so its sizes are 0.54 percent too small.",
    "The guide v1.1 page 4 (exploded view) draws an earlier platter and motor with other hub sizes: not used.",
    "The quick start guide of the software partner (serato.com/downloads) and one shop picture (store.shimamura.co.jp) refused us; their links are kept.",
    "A service manual exists only on a third-party site and is marked confidential: it was not saved or read.",
]
P.brief = dict(
    summary="Motorised battle deck in the shape of a turntable without tonearm: flat black steel case, 12 inch motor platter with strobe dots, vinyl control disc, a touch strip in the place of the arm, a pitch fader lying across at the rear right.",
    start_from="The TWELVE MKII build: same case, platter, keys, strip and fader (its sizes are 0.54 percent too small, see the gaps). Take away its display, DVS key, scroll encoder, BACK and INSTANT DOUBLES keys. The numbers here replace all of its sizes.",
    new_shapes=[
        "Case folded from one 2 mm sheet with round top bends, corner slots and six pressed grooves on each side; the front wall is a separate plate set in by 0.9.",
        "Platter with four rows of 708 raised round studs on a black cone between a bright lip and a bright shoulder.",
        "Motor dial: chrome sleeve whose rim is cut down in two S-curves, a wide window for the red strobe lamp on the other side, a ribbed cap with lettering on a circle.",
        "Pitch fader cap: narrow ridge between two hollow wings in one soft curve, black groove over the top and down both ends.",
        "Touch strip: dark film with 14 oval dents and 8 light bars in a sloped frame.",
        "Square white keys with a hollow top, START STOP with a glowing frosted rim round a black brushed plate.",
        "Feet with a knurled ring and one bright turned line.",
        "Rear wall: one block with rocker and inlet, orange USB socket, small ivory torque switch.",
    ],
)
P.play = [
    "The motor turns platter, mat and disc clockwise seen from above at 33 1/3 or 45 rpm; START STOP starts and brakes it.",
    "The disc can be held or turned by hand while the platter goes on below it: the mat slips.",
    "The motor dial has two positions 30 degrees apart. With the motor off the unit stays powered, so the platter runs down slowly.",
    "Touch strip, needle drop mode (CUE MODE dim): the strip is the whole track, white bars show the place. Cue mode (CUE MODE bright): eight fields hold hot cues in their own colours.",
    "DECK 1 to 4 choose the deck: the active key is bright, the free ones dim; hold it for two seconds to let it go.",
    "After a deck change one of the two triangle lights shows which way to move the fader until it meets the pitch of the software.",
    "START STOP: dim green when ready, bright green while it plays, flashing red near the end of the track.",
    "The red strobe lamp in the motor dial lights the dots; the third row (180) stands still at 33 1/3 rpm.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
