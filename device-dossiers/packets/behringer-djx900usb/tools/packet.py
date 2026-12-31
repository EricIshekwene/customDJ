"""Behringer PRO MIXER DJX900USB packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import math, os, re, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("behringer-djx900usb", raw=os.environ.get("RAW", "/home/user/raw/behringer-djx900usb"), kit=KIT)
QSG, DSH = "manual/DJX900USB_DJX750_QSG_WW.pdf", "manual/259424_datasheet.pdf"
P.source("Q1", QSG, page=1, title="Quick start guide, first sheet: top view drawing", tag="drw", tol=0.15)
P.source("Q8", QSG, page=8, title="Quick start guide, controls: gain, EQ, input switch, meters, cue")
P.source("Q9", QSG, page=9, title="Quick start guide, controls: rear view drawing", tag="drw", tol=0.25)
P.source("Q10", QSG, page=10, title="Quick start guide, controls: monitor, faders, effect display, assign, crossfader")
P.source("Q11", QSG, page=11, title="Quick start guide, controls: talk, source, booth, kill")
P.source("Q12", QSG, page=12, title="Quick start guide, controls: effect level, curve, effect select, balance")
P.source("Q15", QSG, page=15, title="Quick start guide, specifications: 107 x 320 x 370 mm, 3.7 kg")
P.source("DS1", DSH, page=1, title="Data sheet of 2010, page 1: 45 mm optical crossfader with adjustable tension")
P.source("DS3", DSH, page=3, title="Data sheet of 2010, page 3: rear view drawing with every label", tag="drw", tol=0.25)
E = "empowertribe_Image_BE_0701-ABC_DJX900USB_"
P.source("TOP", E + "Top_XL.png", title="Maker render, straight from above, 2000 px")
P.source("TOPFRONT", E + "Top-Front_XL.png", title="Maker render, high front view, 2000 px")
P.source("LEFT", E + "Left_XL.png", title="Maker render, three-quarter view from the front left, 2000 px")
P.source("RIGHT", E + "Right_XL.png", title="Maker render, three-quarter view from the front right, 2000 px")
P.source("REAR", E + "Rear_XL.png", title="Maker render, straight from behind, 2000 px")
B, BT = "photo/bonedo_", "Review photo (bonedo, 2011 unit): "
P.source(
    "REVIEW",
    url="https://www.bonedo.de/artikel/behringer-djx900-usb/",
    title="bonedo review of 2011: 45 mm faders, all-metal case, 107 x 320 x 370 mm, 3.7 kg",
    kind="page",
)
P.source("B_FRONT", B + "Vorne.jpg", title=BT + "front from above, 3403 px")
P.source("B_REAR", B + "rueckseite-1024x617.jpg", title=BT + "rear")
P.source("B_SIDE", B + "Seite-1024x617.jpg", title=BT + "seen from the right side")
P.source("B_ANGLE1", B + "schraeg_1-1024x617.jpg", title=BT + "angled from the front left")
P.source("B_ANGLE2", B + "schraeg_2-1024x617.jpg", title=BT + "angled from the front right")
P.source("B_FADER", B + "Fader-1024x617.jpg", title=BT + "channel fader caps close up")
P.source("B_XF", B + "Crossfader-1024x617.jpg", title=BT + "crossfader close up")
P.source("B_FX", B + "FX-1024x617.jpg", title=BT + "effect display, FX SELECT and SOURCE knobs close up")
P.source("B_FXON", B + "FX_on-1024x617.jpg", title=BT + "FX ON button and front right corner close up")
P.source("B_LOGO", B + "Logo-1024x617.jpg", title=BT + "master meter, toggle and BPM display close up")
P.source("B_KEYS", B + "Master-1024x617.jpg", title=BT + "cue keys close up")
P.source("B_EQ", B + "EQ-1024x617.jpg", title=BT + "EQ knobs and channel meters close up")
P.source("B_BOX", B + "lieferumfang-1024x617.jpg", title=BT + "everything in the carton")
H1, HT = "photo/thomann_138193", "Shop photo (Thomann, current unit): "
P.source("T_FRONT", H1 + "46.jpg", title=HT + "front from above, 3000 px")
P.source("T_BACK", H1 + "51.jpg", title=HT + "rear from above, 3000 px")
P.source("T_ANGLE1", H1 + "56.jpg", title=HT + "angled from the front left, 3000 px")
P.source("T_ANGLE2", H1 + "61.jpg", title=HT + "angled from the front right, 3000 px")
P.source("T_TOP", H1 + "66.jpg", title=HT + "straight from above, 3000 px")
P.source("T_FX", H1 + "71.jpg", title=HT + "front right corner close up, 3000 px")
P.source("T_BOTTOM", "photo/static-thomann_13819376_800.jpg", title=HT + "whole underside, 600 px")
P.source("T_FADER", "photo/static-thomann_13819381_800.jpg", title=HT + "faders and knobs close up")
P.source("T_KNOBS", H1 + "86.jpg", title=HT + "knobs, meters and toggles close up, 3000 px")
P.source("T_METER", H1 + "91.jpg", title=HT + "master meter and BPM displays close up, 3000 px")
P.source("T_REAR", H1 + "96.jpg", title=HT + "straight from behind, 3000 px")
P.source("T_CORD", "photo/static-thomann_13819341_800.jpg", title=HT + "power cord and USB cable")
P.source(
    "MK_REAR",
    "photo/marktplaats_7d248859-da51-4de3-a5e8-9b81558b1b81.jpg",
    title="Used unit (listing photo, date code 1607): rear wall straight on",
)
P.source(
    "MK_TOP",
    "photo/marktplaats_06c80c7b-7235-4970-af63-3ad736371701.jpg",
    title="Used unit (listing photo): whole top from the front right, switched on",
)
P.source(
    "MK_LIT",
    "photo/marktplaats_49ddf0a5-e406-4fb2-8a6d-b99372d8e355.jpg",
    title="Used unit (listing photo): in a flight case, meters, displays and FX ON lit",
)
P.source(
    "MK_RACK",
    "photo/marktplaats_bdff0925-ba68-48c1-91e1-73fb135f3af1.jpg",
    title="Used unit (listing photo): built into a drawer, worn top from above",
)
P.source(
    "GC_REAR",
    "photo/guitarcenter_H79227000000000-05-600x600.jpg",
    title="Shop picture (Guitar Center): older maker render of the rear, inlet with the socket on top",
)
P.source("OLDTOP", "reverb_dpdov6lpnryt5yrr95gk.jpg", title="Second maker render generation, straight from above, 1600 px")
P.source("RV1", "reverb_zr2t23oxyrqpc413ui8y.jpg", title="Reverb product page: photo of a unit")
P.source("CFM1", "photo/thomann_10550428.jpg", title="Spare crossfader CFM-1 of the sister mixers DJX700 and VMX, 3000 px")
P.source("CFM2", "photo/thomann_11590794.jpg", title="Spare channel fader CFM-2 of the sister mixers DJX700 and VMX, 3000 px")
T, S, SR = P.drawing("work/top.json", "Q1"), P.drawing("work/snap-top.json", "TOP"), P.drawing("work/snap-real.json", "T_TOP")
WT, WR, WQ = (
    P.drawing("work/print-top.json", "TOP"),
    P.drawing("work/print-rear.json", "REAR"),
    P.drawing("work/print-rear-real.json", "T_REAR"),
)
Q = P.drawing("work/snap-rear.json", "REAR")
for d in (S, SR, WT, WR, WQ, Q):
    d.tag, d.tol = "photo", 0.15
R = lambda v, n=2: round(float(v), n)
WHITE, LINEC, PANELC, PLATEC, KNOBC = "#eef0f1", "#3a424c", "#343b45", "#1d1d21", "#131416"
FLAT = "seen from straight above on the real unit"

# ---- body ----------------------------------------------------------------------------------------------------------------
# x right, y toward the player from the rear left corner of the top plate, z up from the desk
W, D = pub(320, "Q15"), T["F0"].h
H = photo(87.7, "T_FRONT", "four real photos and three renders solved together: plate at this height", 0.4)
FOOT = photo(5.4, "T_FRONT", "lower edge of the case on the solved front and angled photos", 0.4)
PT = photo(2.48, "T_FX", "thickness of the raw plate edge", 0.2)
CX0, CX1, CY0, CY1 = (
    photo(4.0, "T_FRONT", "left end of the case", 0.3),
    photo(316.0, "T_FRONT", "right end of the case", 0.3),
    photo(11.6, "T_BACK", "rear wall, set back under the plate", 0.3),
    photo(366.9, "T_FRONT", "front wall", 0.3),
)
CW, CD, CH = CX1 - CX0, CY1 - CY0, H - PT - FOOT
CMX, CMY = R(4.0 + 156.0), R((11.6 + 366.9) / 2)  # middle of the case in plan
FEET = [(298.5, 28.4), (22.1, 28.7), (298.6, 349.1), (21.2, 349.0)]
P.identity = dict(
    brand="Behringer",
    model="PRO MIXER DJX900USB",
    maker="Behringer (Music Tribe)",
    category="mixer",
    decks=4,
    mixer_channels=5,
    year_released=pub(2010, "DS3", "date of the data sheet; shown at NAMM in January 2011"),
    status="current",
    colours=["black brushed plate with blue-grey panels"],
    naming='Show as "in the style of a 5-channel DJ mixer"; never as the maker\'s product.',
    versions="The packet describes the current unit (Thomann photos and the newest maker pictures). First units of 2011 have darker grey-green panels, MASTER instead of MAIN on the rear and a mains inlet with the socket above the fuse drawer.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3.25, "Q1", "F0.r", 0.2),
    published=dict(
        width_mm=W,
        depth_mm=pub(370, "Q15"),
        height_mm=pub(107, "Q15", "desk to the top of the white-ring knobs"),
        weight_kg=pub(3.7, "Q15"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + photo(19.4, "T_FRONT", "top edge of a white-ring knob above the plate", 0.4),
        pointer_top_above_desk_mm=H + photo(20.4, "T_FRONT", "white rib on a white-ring knob", 0.4),
        plate_thickness_mm=PT,
        case_width_mm=CW,
        case_depth_mm=CD,
        case_height_mm=CH,
        plate_overhang_rear_mm=CY0,
        plate_overhang_front_mm=D - CY1,
        plate_overhang_sides_mm=CX0,
    ),
    feet=dict(
        count=4, square_mm=13.15, centres_mm=[list(p) for p in FEET], note="square rubber feet that taper to 8 mm at the desk"
    ),
    engine=dict(
        body_color="#1a1b1d",
        face_color="#1a1b1d",
        top_color=PLATEC,
        legend_color=WHITE,
        legend_dim_color=LINEC,
        top_roughness=0.42,
        top_metalness=0.35,
        wall_y=dict(rear=11.6, front=366.9),
    ),
    modules=[
        dict(id=n, x=x)
        for n, x in (
            ("mic", [10.16, 52.06]),
            ("ch1", [52.06, 95.24]),
            ("ch2", [95.24, 138.41]),
            ("ch3", [138.41, 181.59]),
            ("ch4", [181.59, 224.76]),
            ("master", [224.76, 267.94]),
            ("effects", [267.94, 309.84]),
        )
    ],
)
P.materials = [
    dict(
        part="top plate",
        material="sheet metal (steel or aluminium, not stated)",
        finish="black hairline brushed from rear to front, semi gloss; raw cut edge rough and lighter",
        color=PLATEC,
        src="T_FX",
    ),
    dict(
        part="panels on the plate",
        material="screen print",
        finish="smooth blue-grey fields, the brushing shines through",
        color=PANELC,
        src="T_METER",
    ),
    dict(part="case", material="folded sheet metal", finish="black, smooth satin powder coat", color="#1a1b1d", src="T_FX"),
    dict(
        part="knobs with white ring",
        material="rubber coated plastic",
        finish="matt black, white rib and ring glossy",
        color=KNOBC,
        src="T_FX",
    ),
]
P.specs = dict(
    power="mains, IEC inlet; made for one voltage: 220-230 V (fuse T 500 mA H 250 V), 120 V or 100 V (fuse T 1 A H 250 V); 32 W. The photographed unit is printed 220-230V~50/60Hz 32W",
    channels="4 stereo + 1 microphone",
    faders="45 mm; optical contact-free crossfader",
    eq="3 bands per channel, printed KILL to +6; microphone +/-15 dB",
    usb="stereo in and out, 48 kHz",
    weight_kg=3.7,
)
P.io = [
    dict(
        panel="rear",
        what="phono (RCA) sockets, 13 pairs: MAIN, BOOTH, TAPE, SEND, RETURN, LINE and PHONO for inputs 4 and 3, CD and PHONO for input 2, CD and LINE for input 1",
        count=26,
    ),
    dict(panel="rear", what="ground nut for a turntable", count=3),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="mains inlet IEC C14 with fuse drawer", count=1),
    dict(panel="top", what="microphone input, XLR female", count=1),
    dict(panel="top", what="headphones, 6.35 mm stereo jack", count=1),
    dict(panel="top", what="toggle switches for the inputs", count=4),
]
P.check("depth of the top plate: drawing scaled by its width", D, 370, "Q15", 0.5)
P.check("overall height: solved photos", 87.7 + 19.4, 107, "Q15", 0.5)
P.check("width of the plate on the real photo from above, scaled by the printing", 320.1, 320, "Q15", 0.3)
P.check("crossfader travel: first to last printed line", 160.85 - 115.95, 45, "DS1", 1.0)
P.check("channel fader travel: line 10 to line 0", 276.2 - 231.7, 45, "REVIEW", 1.5)


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def capsule(q, L):
    """a rod with a round lower end: cuts a groove that ends round"""
    return [[0, 0], [R(q * 0.38), R(q * 0.08)], [R(q * 0.71), R(q * 0.29)], [R(q * 0.92), R(q * 0.62)], [q, q], [q, L], [0, L]]


def grooves(q, r0, z0, r1, z1, L, first=1, n=12):
    """n round grooves of radius q round a knob; their floor lies at r0 (height z0) and r1 (height z1). The place at 0 degrees belongs to the pointer"""
    out = []
    for k in range(first, n):
        a = 2 * math.pi * k / n
        s, c = math.sin(a), math.cos(a)
        out.append(
            dict(
                rz=capsule(q, L),
                at=[R((r0 + q) * s, 3), R(-(r0 + q) * c, 3), z0],
                axis=[R((r1 - r0) * s, 4), R(-(r1 - r0) * c, 4), R(z1 - z0, 3)],
                cut=True,
            )
        )
    return out


def cross(w, arm, deep, z=0.0):
    """Phillips recess: two bars cut from the top z down"""
    return [dict(box=[w, arm, deep + 1], at=[0, 0, R(z - deep)], cut=True, turn=t) for t in (45, 135)]


def arc(cx, cy, r, a0, a1, n=6):
    return [
        [R(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))), R(cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


# ---- chassis pieces ------------------------------------------------------------------------------------------------------
RX = [
    255.3,
    241.4,
    227.4,
    207.1,
    193.1,
    172.8,
    158.7,
    138.4,
    124.5,
    104.1,
    90.2,
    69.8,
    55.97,
]  # phono socket columns, x as on the top
ZL, ZR = 57.4, 43.4
back = lambda x, z: [R(x - CMX), R(-float(CD) / 2 + 3), R(z - 5.4)]  # a point behind the rear wall, in the axes of the case
wallcut = lambda x, z, dia: dict(cyl=[dia, 8], at=back(x, z), axis=[0, -1, 0], cut=True)
WID, DEP, HIG = float(CW), float(CD), float(CH)
well = lambda x0, y0, x1, y1, r, run, deep: dict(
    inset=[[-0.02, -0.1], [0, 0], [run, deep]],
    w=R(x1 - x0),
    d=R(y1 - y0),
    r=r,
    at=[R((x0 + x1) / 2 - CMX), R((y0 + y1) / 2 - CMY), 0],
    cut=True,
)
pan = lambda x0, y0, x1, y1, r: dict(
    inset=[[0, 0.6], [0, 3.0]], w=R(x1 - x0), d=R(y1 - y0), r=r, at=[R((x0 + x1) / 2 - CMX), R((y0 + y1) / 2 - CMY), 0]
)
seam = lambda x, y: dict(box=[0.65, 2.2, 63.4], at=[R(x - CMX), R(y - CMY), 8.2], cut=True)
case = [
    dict(inset=[[0.8, 0], [0.23, 0.23], [0, 0.8], [0, HIG]], w=WID, d=DEP, r=0.9),
    dict(box=[WID - 2.4, DEP - 2.4, 100], at=[0, 0, 1.2], r=0.4, cut=True),
    pan(55, 35.5, 287.5, 66.5, 14),
    pan(231, 71, 305.5, 168, 10),
    dict(cyl=[21, 3.0], at=[R(215.1 - CMX), R(105.8 - CMY), 0]),
]
case += [
    well(57.3, 37.9, 285.3, 64.3, 13, 2.7, 1.5),
    well(233.1, 73.3, 303.4, 165.7, 9.5, 4.0, 1.5),
    dict(
        rz=[[0, -0.1], [8.9, -0.1], [8.9, 0], [7.85, 1.0], [5.2, 1.5], [0, 1.5]], at=[R(215.1 - CMX), R(105.8 - CMY), 0], cut=True
    ),
]
case += [dict(cyl=[3.4, 6], at=[R(x - CMX), R(55.7 - CMY), -1], cut=True) for x in (246.7, 223.8, 200.8)]
case += [seam(x, y) for x in (5.2, 314.85) for y in (11.6, 366.9)] + [
    dict(box=[2.55, 4, 1.2], at=[R(x - CMX), R(11.6 - CMY), R(HIG - 0.7)], cut=True) for x in (306.6, 13.45)
]
MARKS = dict(left=[(23.5, 68), (23, 37.5), (357, 69.5), (356.5, 38.5)], right=[(22.5, 65.5), (22, 35.5), (356, 40)])
case += [
    dict(ball=8, at=[s * R(WID / 2 + 3.71), R(y - CMY), R(z - 5.4)], cut=True)
    for s, k in ((-1, "left"), (1, "right"))
    for y, z in MARKS[k]
]
case += [
    dict(box=[w, d, 8], at=back(x, z), axis=[0, -1, 0], cut=True)
    for x, z, w, d in ((27.55, 44.1, 9.4, 8.6), (284.5, 30.5, 27, 30), (284.5, 62.45, 18.4, 12.4))
]
case += [wallcut(x, z, 11.5) for x in RX for z in (ZL, ZR)] + [
    dict(box=[9.65, 5.9, 8], at=back(x, 29.45), axis=[0, -1, 0], cut=True) for x in (158.82, 124.52, 90.24)
]
P.part(
    "case",
    "Case: folded sheet with rear, front, ends and floor",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    look=dict(type="chassis"),
    dims=dict(
        sheet=est(1.2, "usual steel sheet of a mixer this size; the edges seen are 1.0 to 1.2 mm", 0.3),
        bend_r=photo(0.8, "T_FX", "round of the lower front edge", 0.3),
        seam_w=photo(0.65, "T_REAR", "dark joint between end sheet and wall, front and rear", 0.15),
        seam_from_edge=photo(0.9, "T_REAR", "end sheet seen edge on", 0.2),
        seam_z0=photo(13.6, "T_REAR", "the joint starts here, above the desk", 0.4),
        seam_z1=photo(77.0, "T_REAR", "and ends here", 0.4),
        socket_hole_dia=photo(11.5, "T_REAR", "hole in the wall round a phono socket", 0.2),
        key_hole_w=photo(9.65, "T_REAR", "hole round a PHONO/LINE key", 0.2),
        key_hole_h=photo(5.9, "T_REAR", "same", 0.2),
        long_well_w=photo(228.0, "T_BOTTOM", "long recess in the floor, outer edge", 0.8),
        long_well_d=photo(26.4, "T_BOTTOM", "same", 0.8),
        square_well_w=photo(70.3, "T_BOTTOM", "second recess, outer edge", 0.8),
        square_well_d=photo(92.4, "T_BOTTOM", "same", 0.8),
        well_depth=est(1.5, "pressed into the sheet; the shadow shows the way but not the depth", 0.7),
        dimple_dia=photo(17.9, "T_BOTTOM", "round dimple, outer edge", 0.8),
        weld_mark_dia=photo(3.0, "T_ANGLE1", "round marks on the end walls, laid flat with the solved cameras", 0.8),
        rivet_hole_dia=photo(3.4, "T_BOTTOM", "three small round holes in the long recess", 0.5),
    ),
    profile=dict(
        what="open box of sheet with rounded bends, seams, socket holes in the rear wall and pressed recesses in the floor; heights from the lower face of the floor",
        c="photo",
        src="T_REAR",
        tol=0.3,
        solids=case,
    ),
    material="sheet metal, painted",
    colour="#1a1b1d",
    finish="black, smooth satin coat",
    detail=[
        "The plate stands over the case on all sides: 11.6 mm at the rear, 3.9 mm at the front, 4.0 mm at the ends.",
        "End sheets and walls meet in an upright joint 0.65 mm wide, 0.9 mm in from each end, on the front and on the rear.",
        "The floor has a long recess with round ends, a rounded square recess and a round dimple, all pressed inward.",
        "Three small round holes lie in the long recess at x 200.8, 223.8 and 246.7; something bright is seen in them.",
        "The front and both end walls carry no print and no controls.",
        "Each end wall shows four shallow round marks of about 3 mm (spot welds under the paint): left at y/z 23.5/68, 23/37.5, 357/69.5 and 356.5/38.5; right at 22.5/65.5, 22/35.5 and 356/40, the fourth one is hidden by the plate on every picture.",
    ],
    refs=[
        ("T_FRONT", "front wall, joints and the plate over it"),
        ("T_REAR", "rear wall with holes and joints"),
        ("T_BOTTOM", "floor with recesses, feet and screws"),
        ("MK_REAR", "rear wall of a used unit"),
        ("LEFT", "left end wall"),
    ],
    build=[
        "Box with 0.8 mm round bends, open on top.",
        "Cut the upright joints into front and rear wall.",
        "Cut 26 round holes for the phono sockets and three for the PHONO/LINE keys.",
        "Press the three recesses into the floor.",
    ],
    unknown=[
        "sheet thickness",
        "depth of the recesses in the floor",
        "what sits behind the three small holes",
        "inside: boards and wiring, no open unit was found",
    ],
)
P.part(
    "face_plate",
    "Face plate (top cover)",
    "plate",
    dict(w=W, d=D, h=PT),
    look=dict(type="plate"),
    dims=dict(corner_r=drw(3.25, "Q1", "F0.r", 0.2), overhang_rear=CY0, overhang_front=D - CY1, overhang_side=CX0),
    material="sheet metal",
    colour=PLATEC,
    finish="black, hairlines run from rear to front, semi gloss; screen print in white, dark grey lines and blue-grey fields",
    detail=[
        "The cut edge is raw: rough, lighter grey, with fine tear marks (close-up of the front right corner).",
        "The hairlines run along the depth of the unit and give long soft highlights; they also shine through the printed grey fields.",
        "Edge of the upper face only slightly broken, about 0.2 mm.",
        "Both side edges stand out 0.15 to 0.2 mm over about 8 mm at y 174: two cuts meet there.",
        "First units of 2011 have green-grey fields.",
    ],
    refs=[
        ("Q1", "outline and every opening, true to scale"),
        ("T_FX", "brushing and raw edge close up"),
        ("T_TOP", "whole plate from above"),
        ("MK_TOP", "brushing of a used unit in side light"),
    ],
    build=[
        "Flat plate with 3.25 mm corners.",
        "Cut one opening for each control.",
        "Anisotropic roughness along the depth.",
        "Print as one layer.",
    ],
    unknown=["steel or aluminium"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        w=photo(13.15, "T_BOTTOM", "side of the square foot at its root", 0.6),
        d=photo(13.15, "T_BOTTOM", "as deep as wide", 0.6),
        h=FOOT,
    ),
    dims=dict(
        sole_w=photo(8.05, "T_BOTTOM", "side of the flat sole", 0.6),
        straight_h=photo(1.55, "T_FRONT", "upright part under the case", 0.4),
    ),
    profile=dict(
        what="square block that tapers to the desk; heights from the desk",
        c="photo",
        src="T_BOTTOM",
        tol=0.6,
        inset=[[2.55, 0], [0.9, 2.6], [0, 3.85], [0, 5.4]],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0f",
    finish="matt",
    detail=["A dark square edge 16.4 mm wide surrounds each foot on the photo from below: a shadow or a shallow seat."],
    refs=[("T_BOTTOM", "four feet from below"), ("T_FRONT", "feet under the front edge"), ("GC_REAR", "feet from behind")],
    build=["Square block 13.15 mm.", "Taper it to 8 mm at the desk."],
    unknown=["whether it is glued, screwed or pushed in"],
)
cone = [dict(rz=[[0, -2.4], [3.3, -2.4], [3.3, 0], [3.2, 0], [1.7, -1.5], [0, -1.5]], colour="#26272a")]
P.part(
    "plate_screw",
    "Countersunk screw of the face plate",
    "screw",
    dict(dia=photo(5.86, "T_TOP", "mean of 19 heads", 0.1), h=est(1.6, "head of a 3 mm countersunk screw (ISO 7046: 1.65)", 0.2)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(6.4, "T_TOP", "edge of the countersink", 0.15),
        recess_w=photo(3.3, "T_FX", "Phillips cross, tip to tip", 0.3),
    ),
    profile=dict(
        what="flat head flush with the plate, in its cone; height 0 is the face of the plate",
        c="photo",
        src="T_TOP",
        tol=0.2,
        solids=cone
        + [dict(rz=[[0, -1.6], [1.5, -1.6], [2.86, -0.15], [2.93, -0.04], [2.8, 0], [0, 0]], colour="#17181a", metal=True)]
        + cross(3.3, 0.8, 1.1),
    ),
    material="steel",
    colour="#17181a",
    finish="black, glossy",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("T_FX", "three screws close up"), ("T_TOP", "all 19 from above"), ("B_FXON", "screws in the front right corner")],
    build=["Cone and flat head flush with the plate.", "Phillips cross, turned at will."],
    unknown=["thread (3 mm by its head)"],
)
PANH = [
    dict(
        rz=[[0, 0], [2.62, 0], [2.65, 0.3], [2.6, 0.95], [2.35, 1.5], [1.8, 1.9], [1.0, 2.05], [0, 2.05]],
        colour="#121314",
        metal=True,
    )
] + cross(3.0, 0.75, 1.3, 2.05)
P.part(
    "xlr_screw",
    "Screw of the microphone socket",
    "screw",
    dict(
        dia=photo(5.3, "T_KNOBS", "round black head", 0.2), h=photo(2.05, "T_FRONT", "height above the plate, four photos", 0.25)
    ),
    look=dict(type="screw"),
    profile=dict(what="pan head", c="photo", src="T_FRONT", tol=0.25, solids=PANH),
    dims=dict(recess_w=photo(3.0, "T_ANGLE1", "Phillips cross", 0.3)),
    material="steel",
    colour="#121314",
    finish="black, glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("T_ANGLE1", "both heads beside the microphone socket"), ("T_TOP", "from above"), ("T_BACK", "from behind")],
    build=["Pan head on the plate.", "Phillips cross."],
    unknown=["thread"],
)
P.part(
    "bottom_screw",
    "Black screw in the floor",
    "screw",
    dict(
        dia=photo(7.7, "T_BOTTOM", "black Phillips head", 0.7),
        h=est(1.4, "low head: it does not reach out of the 1.5 mm recess", 0.5),
    ),
    look=dict(type="screw"),
    profile=dict(
        what="low round head",
        c="photo",
        src="T_BOTTOM",
        tol=0.7,
        solids=[dict(rz=[[0, 0], [3.8, 0], [3.85, 0.4], [3.3, 1.05], [2.0, 1.4], [0, 1.4]], colour="#101112", metal=True)]
        + cross(4.2, 1.0, 0.9, 1.4),
    ),
    dims=dict(recess_w=photo(4.2, "T_BOTTOM", "cross", 0.6)),
    material="steel",
    colour="#101112",
    finish="black",
    refs=[("T_BOTTOM", "two heads in the square recess"), ("T_FX", "the same kind of cross recess close up")],
    build=["Low round head with a cross."],
    unknown=["what it holds (by its place the power supply)"],
)
P.part(
    "bottom_screw_bright",
    "Bright screw in the dimple of the floor",
    "screw",
    dict(
        dia=photo(8.3, "T_BOTTOM", "bright Phillips head at the bottom of the dimple", 0.7),
        h=est(1.4, "it does not reach out of the dimple", 0.5),
    ),
    look=dict(type="screw"),
    profile=dict(
        what="low round head",
        c="photo",
        src="T_BOTTOM",
        tol=0.7,
        solids=[dict(rz=[[0, 0], [4.1, 0], [4.15, 0.4], [3.6, 1.05], [2.2, 1.4], [0, 1.4]], colour="#b9bcbf", metal=True)]
        + cross(4.4, 1.0, 0.9, 1.4),
    ),
    dims=dict(recess_w=photo(4.4, "T_BOTTOM", "cross", 0.6)),
    material="steel, zinc plated",
    colour="#b9bcbf",
    finish="bright metal",
    refs=[("T_BOTTOM", "bright head in the round dimple"), ("T_REAR", "other screws of the case for comparison")],
    build=["Low round head with a cross."],
    unknown=["what it holds (by its look the earth wire)"],
)

# ---- pieces on the plate ---------------------------------------------------------------------------------------------------
TURN = dict(kind="rotate", axis="z", range_deg=photo(300, "T_TOP", "printed end marks at -150 and +150 degrees", 4))
STEP = lambda n, d, how: dict(kind="rotate in steps", axis="z", positions=n, step_deg=photo(d, "T_TOP", how, 1))
SHAFT = dict(cyl=[6.2, 8.0], at=[0, 0, -5.6], colour="#1a1a1b")  # hidden under the knob: closes the gap to the plate
SLIM = dict(
    rz=[[0, 1.1], [6.2, 1.1], [6.3, 1.25], [6.3, 1.85], [6.05, 2.2], [5.3, 3.0], [0, 3.0]]
)  # flared foot of the slim knob
SBODY = dict(rz=[[0, 2.6], [5.3, 2.6], [5.22, 3.4], [4.66, 16.4], [4.52, 17.0], [4.2, 17.37], [2.4, 17.62], [0, 17.7]])
SGROOVE = grooves(1.2, 4.6, 3.9, 4.42, 16.2, 16)
rib = lambda pts, w, colour: dict(pts=pts, d=w, turn=90, colour=colour)
SDIM = dict(
    foot_dia=photo(12.6, "T_TOP", "flared foot from above", 0.2),
    foot_h=photo(1.85, "T_FRONT", "upright edge of the foot", 0.3),
    body_dia_bottom=photo(10.5, "T_FRONT", "above the foot", 0.3),
    body_dia_top=photo(9.3, "T_FRONT", "below the top edge", 0.2),
    underside_above_plate=photo(1.1, "T_FRONT", "gap under the knob", 0.3),
    groove_count=photo(12, "T_KNOBS", "grooves counted; one of the 12 places carries the pointer", 0),
    groove_w=photo(1.9, "T_KNOBS", "width at the surface", 0.4),
)


def slim(id, name, colour, look, material, finish, extra, detail, refs, motion=TURN, **kw):
    solids = [dict(SLIM, colour=colour), dict(SBODY, colour=colour)] + SGROOVE + extra + [SHAFT]
    P.part(
        id,
        name,
        kw.pop("kind", "knob"),
        dict(
            dia=photo(12.6, "T_TOP", "flared foot from above", 0.2),
            h=photo(17.9, "T_FRONT", "four real photos", 0.4),
            top_dia=photo(8.6, "T_TOP", "flat top", 0.3),
        ),
        look=dict(dict(type="knob", style="knob_pointer fluted skirt", cap_color=colour, body_color=colour, ribs=12), **look),
        dims=dict(SDIM, **kw.pop("dims", {})),
        profile=dict(
            what="fluted body on a flared foot; heights from the face of the plate",
            c="photo",
            src="T_FRONT",
            tol=0.3,
            solids=solids,
        ),
        material=material,
        colour=colour,
        finish=finish,
        detail=detail,
        motion=motion,
        mount="push fit on a 6 mm shaft (est); 1.1 mm of air over the plate",
        refs=refs,
        build=[
            "Turn the foot and the body.",
            "Cut 11 round grooves at 30 degree steps, round at the lower end, running out at the top edge.",
        ]
        + kw.pop("build", []),
        unknown=kw.pop("unknown", ["shaft bore"]),
        **kw,
    )


slim(
    "knob_gain",
    "Gain knob, grey",
    "#8b9594",
    dict(pointer_color=WHITE),
    "plastic",
    "satin grey with a white line",
    [
        rib(
            [
                [-0.7, 17.4],
                [-0.7, 18.1],
                [-4.1, 17.95],
                [-4.75, 17.4],
                [-4.95, 16.3],
                [-5.5, 3.2],
                [-6.42, 2.0],
                [-6.42, 1.4],
                [-5.8, 1.4],
                [-4.9, 3.2],
                [-4.4, 16.2],
                [-4.1, 17.2],
            ],
            0.95,
            WHITE,
        )
    ],
    [
        "The white line runs from near the middle over the edge and down the side to the foot; it stands a little proud, most of all at the top edge.",
        "Used for GAIN of the microphone and channels 1 to 4 and for XPQ LEVEL.",
    ],
    [("T_KNOBS", "grey knobs close up"), ("T_ANGLE2", "knobs from the side"), ("B_EQ", "first unit: the same knobs")],
    dims=dict(pointer_w=photo(0.95, "T_KNOBS", "white line", 0.15)),
    build=["Lay the white line over top and side."],
)
TOPRIB = [
    rib([[-0.4, 17.4], [-0.4, 18.1], [-3.5, 18.05], [-3.5, 17.2]], 1.1, WHITE),
    rib([[-3.5, 17.2], [-3.5, 18.05], [-4.35, 17.95], [-4.85, 17.45], [-4.95, 16.4], [-4.5, 16.0]], 1.1, KNOBC),
]
slim(
    "knob_small",
    "Microphone EQ knob, black",
    KNOBC,
    dict(pointer_color=WHITE),
    "plastic",
    "satin black, semi gloss",
    TOPRIB,
    [
        "Same body as the grey gain knob.",
        "The rib lies on the top only: its upper face is white, its outer end and the side of the knob are black.",
    ],
    [("T_KNOBS", "three knobs in front, close up"), ("T_ANGLE1", "from the front left"), ("T_TOP", "from above")],
    dims=dict(pointer_w=photo(1.1, "T_TOP", "white top of the rib", 0.15)),
    build=["Add the rib on the top, white on its upper face only."],
)
slim(
    "knob_select",
    "Selector knob (SOURCE, ASSIGN A, ASSIGN B)",
    KNOBC,
    dict(pointer_color=WHITE, type="rotary_switch"),
    "plastic",
    "satin black, semi gloss",
    TOPRIB,
    ["The same knob as the microphone EQ knobs, on a switch with steps of 30 degrees."],
    [("T_FX", "SOURCE and ASSIGN B close up"), ("T_TOP", "from above"), ("B_FX", "first unit: SOURCE knob")],
    motion=STEP("6 (SOURCE), 4 (ASSIGN)", 30, "printed marks at 15, 45, 75 degrees"),
    same_as="knob_small",
    dims=dict(pointer_w=photo(1.1, "T_TOP", "white top of the rib", 0.15)),
)
slim(
    "knob_fx",
    "FX SELECT knob",
    "#1c1d1f",
    dict(type="encoder", style="encoder fluted no_pointer"),
    "soft rubber coated plastic",
    "dead matt black, no pointer",
    [],
    [
        "Same body as the slim knobs but coated with matt rubber: the grooves are shallow and soft, the edge of the foot is round.",
        "It has no pointer.",
        "Turn to scroll, hold for two seconds to select.",
    ],
    [("T_FX", "knob close up, front right corner"), ("B_FX", "first unit: knob under the display"), ("T_TOP", "from above")],
    motion=dict(
        kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of an encoder with a switch", 0.3)
    ),
)

RINGG = grooves(1.45, 6.1, 5.2, 5.38, 18.6, 17)
P.part(
    "knob_ring",
    "Knob with white ring",
    "knob",
    dict(
        dia=photo(16.02, "T_TOP", "white ring, mean of 18", 0.1),
        h=photo(20.0, "T_FRONT", "middle of the top, four real photos", 0.4),
        top_dia=photo(11.3, "T_FX", "top face inside its round edge", 0.4),
    ),
    look=dict(
        type="knob",
        style="knob_pointer fluted ring",
        cap_color=KNOBC,
        body_color=KNOBC,
        pointer_color=WHITE,
        ring_color=WHITE,
        skirt_dia=16.0,
        ribs=12,
    ),
    dims=dict(
        ring_h=photo(2.65, "T_FRONT", "white ring from its underside to its top", 0.3),
        ring_underside_above_plate=photo(1.15, "T_FRONT", "gap", 0.3),
        body_dia_bottom=photo(13.6, "T_FRONT", "above the ring", 0.3),
        body_dia_top=photo(11.6, "T_FRONT", "below the round edge", 0.3),
        pointer_w=photo(1.2, "T_FX", "white rib", 0.1),
        pointer_top_above_plate=photo(20.4, "T_FRONT", "white rib", 0.4),
        groove_count=photo(12, "T_FX", "grooves counted; one of the 12 places carries the pointer", 0),
        groove_dia=photo(2.9, "T_FX", "round of a groove", 0.4),
    ),
    profile=dict(
        what="fluted black body on a white ring; heights from the face of the plate",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [0, 3.3],
                    [6.8, 3.3],
                    [6.78, 4.2],
                    [5.86, 18.4],
                    [5.75, 18.95],
                    [5.45, 19.4],
                    [4.9, 19.7],
                    [3.0, 19.9],
                    [0, 19.95],
                ],
                colour=KNOBC,
            )
        ]
        + RINGG
        + [
            dict(
                rz=[[0, 1.15], [7.5, 1.15], [7.85, 1.3], [8.0, 1.65], [8.0, 2.5], [7.85, 3.05], [7.4, 3.5], [6.6, 3.8], [0, 3.8]],
                colour=WHITE,
            ),
            rib(
                [
                    [-0.55, 19.5],
                    [-0.55, 20.25],
                    [-0.8, 20.35],
                    [-4.9, 20.1],
                    [-5.6, 19.8],
                    [-6.0, 19.3],
                    [-6.14, 18.4],
                    [-7.05, 3.6],
                    [-6.4, 3.6],
                    [-5.5, 18.4],
                    [-4.9, 19.3],
                ],
                1.2,
                WHITE,
            ),
            SHAFT,
        ],
    ),
    material="plastic with a rubber coat; ring and rib white plastic",
    colour=KNOBC,
    finish="matt black, fine grain; ring and rib glossy white",
    detail=[
        "12 places at 30 degree steps: 11 grooves and the white rib in the place of the twelfth.",
        "The grooves end round, 1.4 mm above the ring, and run out in the round upper edge.",
        "The rib starts just beside the middle, runs flat over the top, over the round edge and down the side into the ring.",
        "The top is slightly domed.",
    ],
    motion=TURN,
    mount="push fit on a 6 mm shaft (est); 1.15 mm of air over the plate",
    refs=[
        ("T_FX", "four of them close up, two with the rib in front"),
        ("T_KNOBS", "twelve of them from the side"),
        ("MK_REAR", "from behind at the height of the plate"),
        ("B_EQ", "first unit"),
    ],
    build=["Turn the body and the ring.", "Cut 11 grooves.", "Lay the rib over top and side."],
    unknown=["shaft bore"],
)
P.part(
    "knob_curve",
    "CF CURVE knob",
    "knob",
    dict(
        dia=photo(9.7, "T_TOP", "fluted body from above", 0.2),
        h=photo(6.05, "T_ANGLE1", "white line met on three real photos", 0.4),
        top_dia=photo(8.4, "T_TOP", "smooth top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted trim", cap_color=KNOBC, body_color=KNOBC, pointer_color=WHITE, ribs=12),
    dims=dict(
        opening_dia=photo(11.9, "T_ANGLE2", "dark gap round the knob", 0.3),
        pointer_w=photo(0.95, "T_TOP", "white line", 0.15),
        groove_count=photo(12, "T_TOP", "edge unrolled: a groove every 30 degrees", 0),
    ),
    profile=dict(
        what="short fluted knob that stands in a hole of the plate; height 0 is the face of the plate",
        c="photo",
        src="T_ANGLE1",
        tol=0.4,
        solids=[dict(rz=[[0, -2.6], [4.9, -2.6], [4.86, 5.2], [4.7, 5.7], [4.2, 5.98], [0, 6.05]], colour=KNOBC)]
        + grooves(1.0, 4.5, -4, 4.45, 5, 10)
        + [rib([[-0.8, 5.8], [-0.8, 6.2], [-4.3, 6.15], [-4.95, 5.6], [-5.02, -1.2], [-4.4, -1.2], [-4.3, 5.4]], 0.95, WHITE)],
    ),
    material="plastic",
    colour=KNOBC,
    finish="satin black, white line",
    detail=[
        "Low trimmer knob without a foot: it comes straight out of a hole in the plate.",
        "The white line runs from beside the middle over the edge and down the side.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=photo(300, "T_TOP", "the printed ring is open for 66 degrees at the front", 8)
    ),
    refs=[("T_FX", "knob close up"), ("T_ANGLE2", "line in front"), ("T_TOP", "from above")],
    build=["Turn the body.", "Cut 11 grooves.", "Lay the white line."],
    unknown=["how deep it goes"],
)

KW = dict(
    w=photo(17.4, "T_TOP", "outer edge, mean of 14", 0.15),
    d=photo(9.75, "T_TOP", "outer edge, mean of 14", 0.15),
    h=photo(1.0, "T_ANGLE1", "above the plate, four photos", 0.3),
)
P.part(
    "key_frame",
    "Frame of a latching key",
    "bezel",
    dict(KW, corner_r=photo(2.0, "T_TOP", "outer corners", 0.3)),
    look=dict(type="label"),
    dims=dict(
        opening_w=photo(14.9, "T_TOP", "hidden under the frame; not larger than its rim", 1),
        opening_d=photo(7.8, "T_TOP", "same", 1),
        inner_w=photo(14.2, "T_TOP", "edge of the sunk well", 0.2),
        inner_d=photo(7.1, "T_TOP", "same", 0.2),
        inner_r=photo(1.6, "T_TOP", "same", 0.3),
        rim_w=photo(1.05, "T_TOP", "flat rim", 0.15),
    ),
    profile=dict(
        what="raised frame with a sunk well; height 0 is the face of the plate",
        c="photo",
        src="T_ANGLE1",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 0.45], [0.18, 0.8], [0.55, 1.0]], w=17.4, d=9.75, r=2.0),
            dict(inset=[[0.25, -0.5], [0.25, 0.6], [-0.1, 1.05]], w=14.2, d=7.1, r=1.6, cut=True),
            dict(box=[15.6, 8.6, 0.5], at=[0, 0, -3.2]),
            dict(
                xy=[[-7.4, -3.85], [7.4, -3.85], [7.4, 3.85], [-7.4, 3.85]],
                holes=[[[-6.95, -3.4], [6.95, -3.4], [6.95, 3.4], [-6.95, 3.4]]],
                h=3.4,
                at=[0, 0, -3.2],
            ),
        ],
    ),
    material="plastic",
    colour="#0f1011",
    finish="black, semi gloss, soft edges",
    detail=[
        "Its outer edge is round, the inner edge drops into a dark well round the key.",
        "The long side toward the player waves a little and shows a flat mark in the middle (mould gate).",
    ],
    refs=[
        ("T_KNOBS", "four frames close up"),
        ("T_FX", "kill keys with their frames"),
        ("B_KEYS", "first unit: cue keys close up"),
    ],
    build=["Rounded frame with a soft outer edge.", "Sink the well and close it with a black floor."],
    unknown=["how it is fixed"],
)
P.part(
    "key",
    "Latching key",
    "button",
    dict(
        w=photo(12.5, "T_TOP", "body at the frame", 0.3),
        d=photo(5.6, "T_TOP", "body at the frame", 0.3),
        h=photo(4.7, "T_FRONT", "XPQ ON standing out: edges met on three real photos", 0.3),
        corner_r=photo(0.8, "T_TOP", "corners", 0.2),
    ),
    look=dict(type="button", style="rubber", cap_color="#121314", hole=dict(w=14.2, d=7.1)),
    dims=dict(
        top_w=photo(11.9, "T_TOP", "top face", 0.2),
        top_d=photo(4.8, "T_TOP", "top face", 0.2),
        pressed_h=photo(2.7, "T_FRONT", "CH-1 pressed: edges met on three real photos", 0.3),
    ),
    profile=dict(
        what="bar with bevelled edges; height 0 is the face of the plate when the key stands out",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        inset=[[0, -2.6], [0.02, 3.7], [0.1, 4.25], [0.32, 4.6], [0.6, 4.68], [1.6, 4.72]],
    ),
    material="plastic",
    colour="#121314",
    finish="black, satin, bright line on the bevel",
    detail=["The top is slightly arched and bevelled all round.", "Pressed keys stay 2 mm lower and their LED is lit."],
    motion=dict(kind="press and latch", axis="z", travel_mm=photo(2.0, "T_FRONT", "standing out 4.7, pressed 2.7", 0.4)),
    refs=[
        ("T_KNOBS", "cue keys close up, pressed"),
        ("T_FX", "kill keys close up"),
        ("T_ANGLE2", "XPQ ON standing out, the others pressed"),
        ("B_KEYS", "first unit"),
    ],
    build=["Rounded bar.", "Bevel the top edge 0.5 mm."],
)


def led(id, name, colour, lit, refs, use):
    P.part(
        id,
        name,
        "led",
        dict(dia=photo(2.97, "T_TOP", "dome", 0.1), h=photo(1.55, "T_ANGLE1", "above the plate", 0.25)),
        look=dict(type="lamp", style="dome", light=lit, off_color=colour),
        dims=dict(opening_dia=photo(4.4, "T_TOP", "hole in the plate", 0.15)),
        light=dict(colour=lit, where="the whole dome", off=colour),
        standard="led_3mm",
        profile=dict(
            what="round-topped 3 mm LED in a wider hole; height 0 is the face of the plate",
            c="photo",
            src="T_ANGLE1",
            tol=0.25,
            solids=[
                dict(
                    rz=[[0, -2.2], [1.485, -2.2], [1.485, 0.1], [1.4, 0.62], [1.13, 1.1], [0.65, 1.45], [0, 1.55]],
                    colour=colour,
                    glow=0.25,
                ),
                dict(cyl=[5.4, 0.5], at=[0, 0, -2.9], colour="#0b0b0c"),
            ],
        ),
        material="coloured epoxy",
        colour=colour,
        finish="clear gloss",
        detail=[use, "A dark gap 0.7 mm wide runs round it."],
        refs=refs,
        build=["3 mm dome in a 4.4 mm hole.", "Black floor 2.4 mm below the face."],
    )


led(
    "led_amber",
    "Amber LED",
    "#9a4a18",
    "#ff7a1c",
    [
        ("T_METER", "unlit and lit LEDs close up"),
        ("T_FX", "lit beside the kill keys, unlit in the two rows"),
        ("T_KNOBS", "lit above the cue keys"),
    ],
    "Lit it is orange (#ff7a1c), dark it is red-brown (#9a4a18).",
)
led(
    "led_red",
    "Red LED",
    "#5f1013",
    "#ff2a1a",
    [("T_METER", "BPM row and SYNC LOCK close up"), ("T_FX", "middle of the two rows"), ("MK_TOP", "used unit, switched on")],
    "Lit it is red (#ff2a1a), dark it is deep red (#5f1013).",
)
P.part(
    "round_key",
    "Round key (SYNC LOCK, BEAT ASSIST)",
    "button",
    dict(dia=photo(5.5, "T_METER", "body in its hole", 0.3), h=photo(1.7, "T_ANGLE1", "top met on four real photos", 0.3)),
    look=dict(type="button", style="round rubber", cap_color="#0f1011", hole_dia=6.36),
    dims=dict(opening_dia=photo(6.36, "T_TOP", "hole in the plate", 0.12), top_dia=photo(4.28, "T_TOP", "flat top", 0.15)),
    profile=dict(
        what="round key with a wide round edge; height 0 is the face of the plate",
        c="photo",
        src="T_ANGLE1",
        tol=0.3,
        solids=[
            dict(rz=[[0, -2.6], [2.75, -2.6], [2.75, 0.35], [2.62, 0.95], [2.38, 1.4], [2.1, 1.64], [0, 1.7]], colour="#0f1011"),
            dict(cyl=[7.2, 0.5], at=[0, 0, -3.1], colour="#0b0b0c"),
        ],
    ),
    material="plastic",
    colour="#0f1011",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "small tact switch", 0.3)),
    refs=[("T_METER", "keys close up"), ("T_ANGLE1", "from the front left"), ("T_BACK", "from behind")],
    build=["Turned pin with a round edge in a 6.4 mm hole."],
)

CELL, PITCH = (2.25, 4.8), 8.885
P.part(
    "meter_bar",
    "Level meter bar with ten windows",
    "lens",
    dict(
        w=photo(4.4, "T_TOP", "bar", 0.15),
        d=photo(91.4, "T_TOP", "bar", 0.3),
        h=photo(1.0, "T_ANGLE1", "above the plate", 0.25),
        corner_r=photo(1.2, "T_TOP", "ends", 0.2),
    ),
    look=dict(type="led_meter", style="segments", cap_color="#1d1e20"),
    dims=dict(
        opening_w=photo(4.68, "T_TOP", "slot in the plate", 0.1),
        opening_d=photo(91.9, "T_TOP", "slot in the plate", 0.2),
        opening_corner_r=photo(1.3, "T_TOP", "slot ends", 0.2),
        window_w=photo(2.25, "T_TOP", "window", 0.1),
        window_d=photo(4.8, "T_TOP", "window", 0.15),
        window_pitch=photo(PITCH, "T_TOP", "first to last window / 9", 0.02),
        leds_below_window_top=photo(0.66, "T_FRONT", "lit cells met at 0.34 above the plate on four photos, bar top at 1.0", 0.3),
        bevel=photo(0.5, "T_METER", "bright bevel along both sides", 0.15),
    ),
    profile=dict(
        what="bar with bevelled edges and ten windows; height 0 is the face of the plate",
        c="photo",
        src="T_TOP",
        tol=0.2,
        solids=[dict(inset=[[0, -2.4], [0, 0.5], [0.5, 1.0]], w=4.4, d=91.4, r=1.2, colour="#1d1e20")]
        + [dict(box=[2.25, 4.8, 3], at=[0, R((i - 4.5) * PITCH), -0.6], cut=True) for i in range(10)]
        + [
            dict(box=[2.6, 5.2, 0.3], at=[0, R((i - 4.5) * PITCH), -0.6], colour="#4a1010" if i < 4 else "#5a2a10", glow=0.15)
            for i in range(10)
        ],
    ),
    material="black plastic",
    colour="#1d1e20",
    finish="fine grained, bright bevels",
    light=dict(
        colour="#ff2a1a",
        where="four windows from the top (+7, +4, +2, 0) red, the six below (-2 to -30) orange #ff7a1c with a yellow core",
    ),
    detail=[
        "Ten sunk windows: +7, +4, +2, 0 red; -2, -4, -7, -10, -20, -30 orange.",
        "Each lit window shows a brighter core in the middle.",
    ],
    refs=[
        ("T_METER", "master meters close up"),
        ("T_KNOBS", "channel meters close up"),
        ("T_TOP", "all six from above"),
        ("B_EQ", "first unit"),
    ],
    build=["Bar with bevels in the slot of the plate.", "Cut ten windows and lay glowing cells under them."],
)
P.part(
    "display_window",
    "Display window (BPM A, BPM B, effect)",
    "display",
    dict(
        w=photo(40.4, "T_TOP", "window inside its joint", 0.2),
        d=photo(15.1, "T_TOP", "window inside its joint", 0.2),
        h=photo(-0.3, "T_METER", "lies a little below the plate", 0.2) * -1,
    ),
    look=dict(type="display", segment="7", digits=3, color="#ff4a1c", off_color="#2a1213", style="gloss window"),
    dims=dict(
        opening_w=photo(40.68, "T_TOP", "opening in the plate", 0.1),
        opening_d=photo(15.38, "T_TOP", "opening in the plate", 0.1),
        opening_corner_r=photo(1.3, "T_TOP", "corners", 0.2),
        digits_x0=photo(278.4, "T_TOP", "red field of the digits", 0.3),
        digits_x1=photo(300.0, "T_TOP", "same", 0.3),
        digits_h=photo(9.7, "T_TOP", "same", 0.3),
        digit_h=photo(7.9, "T_METER", "height of a digit", 0.2),
        digit_pitch=photo(7.5, "T_METER", "digit to digit", 0.15),
        segment_w=photo(0.85, "T_METER", "stroke", 0.15),
        slant_deg=photo(11, "T_METER", "lean of the digits", 2),
    ),
    profile=dict(
        what="smoked window, its face 0.3 mm below the plate; height 0 is 0.6 mm below the plate",
        c="photo",
        src="T_METER",
        tol=0.2,
        solids=[dict(inset=[[0, -1.6], [0, 0.2], [0.1, 0.3]], w=40.4, d=15.1, r=1.2, colour="#202023", alpha=0.45)],
    ),
    material="smoked acrylic",
    colour="#202023",
    finish="gloss, dark; the digits glow through",
    light=dict(colour="#ff4a1c", where="segments orange-red with a yellow core; the field behind the three digits is dull red"),
    detail=[
        "Dark window as wide as the grey field, with a 0.15 mm dark joint round it.",
        "Only the middle holds digits: three slanted 7-segment figures with points in a red field 21.6 x 9.7 mm.",
    ],
    refs=[
        ("T_METER", "both BPM displays close up"),
        ("B_FX", "first unit: effect display close up"),
        ("T_ANGLE1", "from the front left, lit"),
    ],
    build=[
        "Dark window in the opening, 0.3 mm below the face.",
        "The digit module stands 3.7 mm below the face of the plate and glows through it.",
    ],
)
WIDE, NARROW = [[-10, 1.3], [10, 1.3], [8.9, 15.2], [8.55, 15.8], [-8.55, 15.8], [-8.9, 15.2]], [
    [-4.85, 1.3],
    [4.85, 1.3],
    [2.5, 15.3],
    [2.05, 15.8],
    [-2.05, 15.8],
    [-2.5, 15.3],
]
CAPW = [[-10.06, 1.25], [10.06, 1.25], [8.97, 15.2], [8.6, 15.86], [-8.6, 15.86], [-8.97, 15.2]]
CAP = [
    dict(pts=WIDE, d=9.8, within=dict(pts=NARROW, d=22, turn=90), colour="#1a1b1d"),
    dict(pts=CAPW, d=1.6, colour=WHITE),
    dict(box=[1.2, 4.2, 12], at=[0, 0, -9], colour="#b89a4a", metal=True),
]


def cap(id, name, src, detail, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(20.0, "T_TOP", "widest edge, five caps", 0.2),
                d=photo(9.7, "T_TOP", "widest edge, five caps", 0.2),
                h=photo(15.8, "T_FRONT", "top above the plate, four real photos", 0.4),
                color="#1a1b1d",
                line=True,
                line_color=WHITE,
            )
        ),
        look=dict(type=kw.pop("type", "channel_fader")),
        dims=dict(
            top_w=photo(17.3, "T_TOP", "narrow top face", 0.2),
            top_d=photo(4.6, "T_TOP", "narrow top face", 0.2),
            underside_above_plate=photo(1.3, "T_FRONT", "gap", 0.3),
            line_w=photo(1.6, "T_TOP", "white line", 0.15),
        ),
        profile=dict(
            what="wedge seen from the front and from the end, with a white line over the ridge and down both ends; heights from the plate",
            c="photo",
            src="T_FRONT",
            tol=0.3,
            solids=CAP,
        ),
        material="plastic",
        colour="#1a1b1d",
        finish="satin black, white line",
        detail=detail,
        motion=dict(kind="slide", travel_mm=photo(44.7, "T_TOP", "first to last printed line", 0.3)),
        mount="pushed on a flat metal lever",
        refs=refs,
        build=[
            "Body shared by the front and the end outline.",
            "White band 1.6 mm wide over the ridge and down both end faces.",
            "Yellow metal lever down into the slot.",
        ],
        unknown=["width of the lever tip under the cap"],
        **kw,
    )


cap(
    "fader_cap",
    "Fader cap",
    "T_FADER",
    ["Two sloping faces with sharp edges and a narrow flat ridge.", "Below the cap a yellow metal lever shows in the slot."],
    [
        ("T_FX", "four caps close up"),
        ("T_FADER", "caps and slots close up"),
        ("B_FADER", "first unit"),
        ("CFM2", "channel fader of the sister mixers on its own: metal body and lever"),
    ],
)
cap(
    "xfader_cap",
    "Crossfader cap",
    "T_TOP",
    [
        "The same cap as on the channel faders, turned by 90 degrees.",
        "Only the newest maker picture (Top-Front) shows a longer cap, 10.0 x 21.7 mm; every photo of a real unit shows this one.",
    ],
    [
        ("T_TOP", "crossfader from above"),
        ("B_XF", "first unit: crossfader close up"),
        ("T_FRONT", "from the front"),
        ("CFM1", "crossfader of the sister mixers on its own"),
    ],
    same_as="fader_cap",
    type="crossfader",
)
P.part(
    "tension_hole",
    "Hole for the crossfader tension screw",
    "other",
    dict(
        dia=photo(5.25, "T_TOP", "hole in the plate", 0.15),
        h=est(0.4, "the screw lies deep in the dark; only the hole counts", 0.3),
    ),
    look=dict(type="label"),
    dims=dict(opening_dia=photo(5.25, "T_TOP", "hole in the plate", 0.15)),
    profile=dict(
        what="dark floor under the hole; height 0 is 6 mm below the face of the plate",
        c="est",
        src=None,
        tol=2,
        solids=[dict(rz=[[0, 0], [3.4, 0], [3.4, 0.4], [0, 0.4]])],
    ),
    material="opening in the plate",
    colour="#0a0a0b",
    finish="dark",
    detail=["Plain round hole left of the crossfader: the tension of the crossfader is set through it."],
    refs=[("T_TOP", "hole from above"), ("Q1", "drawn as a circle of 4.95 mm"), ("DS1", "adjustable tension")],
    build=["Round hole.", "Black floor below."],
    unknown=["the screw below it was not seen on any picture"],
)


# ---- the rest of the pieces on the plate ------------------------------------------------------------------------------------
def flatcircle(r, flat, n=48):
    """a circle with one flat on its right side, flat = distance of the flat from the middle"""
    a0 = math.degrees(math.acos(flat / r))
    return [
        [
            R(r * math.cos(math.radians(a0 + (360 - 2 * a0) * i / n)), 3),
            R(-r * math.sin(math.radians(a0 + (360 - 2 * a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def dished(r0, r1, deep):
    """the pressed edge of a hole in the plate: r0 at the face, r1 below; closed ring"""
    return dict(
        rz=[
            [r0, 0],
            [R(r1 + (r0 - r1) * 0.62), R(-deep * 0.14)],
            [R(r1 + (r0 - r1) * 0.25), R(-deep * 0.45)],
            [r1, -deep],
            [r1, -2.48],
            [r0 + 0.05, -2.48],
            [r0 + 0.05, 0],
            [r0, 0],
        ],
        colour=PLATEC,
    )


P.part(
    "fx_rim",
    "Pressed edge of the FX ON opening",
    "ring",
    dict(dia=photo(22.2, "T_FX", "edge of the hollow at the face of the plate", 0.4), h=PT),
    look=dict(type="label"),
    dims=dict(
        opening_dia=photo(22.2, "T_FX", "edge of the hollow", 0.4),
        inner_dia=photo(20.0, "T_FX", "clear hole below", 0.4),
        edge_depth=photo(1.4, "T_FX", "dark hole begins here", 0.4),
    ),
    profile=dict(
        what="edge of the plate that bends down round the FX ON key; height 0 is the face of the plate",
        c="photo",
        src="T_FX",
        tol=0.4,
        solids=[dished(11.1, 10.0, 1.4)],
    ),
    material="sheet metal, the plate itself",
    colour=PLATEC,
    finish="as the plate, smooth bright line on the bend",
    detail=[
        "The hole is punched so that its edge bends inward: a soft bright ring from 22.2 mm at the face to 20 mm.",
        "Part of the plate: model it as one piece with the plate if you can.",
    ],
    refs=[("T_FX", "soft edge close up"), ("B_FXON", "first unit, unlit"), ("T_ANGLE2", "from the front right")],
    build=["Bend the edge of the 22.2 mm hole down by 1.4 mm to 20 mm."],
)
P.part(
    "fx_key",
    "FX ON key, lit from inside",
    "button",
    dict(dia=photo(17.8, "T_FX", "flat top", 0.3), h=photo(0.95, "T_FX", "top above the plate; 1.2 on the first unit", 0.4)),
    look=dict(type="button", style="round illuminated", cap_color="#b7b7ab", light="#f5907c", hole_dia=20.0),
    dims=dict(
        collar_dia=photo(19.3, "B_FXON", "collar below the edge, unlit key", 0.4),
        collar_below_plate=photo(1.4, "B_FXON", "upper face of the collar", 0.4),
        edge_r=photo(0.4, "T_FX", "round of the upper edge", 0.2),
    ),
    profile=dict(
        what="flat translucent key on a wider collar; height 0 is the face of the plate",
        c="photo",
        src="T_FX",
        tol=0.4,
        solids=[
            dict(
                rz=[[0, -7], [9.65, -7], [9.65, -1.6], [9.0, -1.4], [8.95, 0.45], [8.8, 0.75], [8.45, 0.9], [0, 0.95]],
                colour="#f5907c",
                glow=0.75,
            )
        ],
    ),
    material="translucent plastic",
    colour="#b7b7ab",
    finish="satin, slightly see-through",
    light=dict(
        colour="#f5907c",
        where="the whole top: salmon with an orange-red edge (#f0502c) and a yellow core (#ffd9a0) in the middle",
        off="#b7b7ab, milky grey-white with a yellowish side",
    ),
    detail=[
        "Lit it is salmon pink with a yellow spot in the middle, where the LED stands 5.4 mm below the plate.",
        "Dark it is milky grey-white; the round LED shows through the middle.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual travel of a key of this size", 0.5)),
    refs=[
        ("T_FX", "lit, close up"),
        ("B_FXON", "first unit, dark, close up"),
        ("MK_LIT", "lit in a dark room"),
        ("T_TOP", "from above"),
    ],
    build=["Turn the key with its collar.", "Salmon emission, brighter in the middle."],
    unknown=["how it is fixed"],
)
P.part(
    "phones_rim",
    "Pressed edge of the headphone opening",
    "ring",
    dict(dia=photo(11.1, "T_FRONT", "edge of the hollow at the face of the plate", 0.3), h=PT),
    look=dict(type="label"),
    dims=dict(
        opening_dia=photo(11.1, "T_FRONT", "edge of the hollow", 0.3), inner_dia=photo(9.9, "T_FRONT", "clear hole below", 0.3)
    ),
    profile=dict(
        what="edge of the plate that bends down round the socket; height 0 is the face of the plate",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        solids=[dished(5.55, 4.95, 1.3)],
    ),
    material="sheet metal, the plate itself",
    colour=PLATEC,
    finish="as the plate",
    detail=["Part of the plate: the edge of the hole bends inward."],
    refs=[("T_FRONT", "socket from the front"), ("T_ANGLE1", "from the front left"), ("T_TOP", "from above")],
    build=["Bend the edge of the 11.1 mm hole down by 1.3 mm to 9.9 mm."],
)
P.part(
    "phones_jack",
    "Headphone socket 6.35 mm",
    "socket",
    dict(
        dia=photo(9.2, "T_FRONT", "dark grey barrel, four photos", 0.2),
        h=photo(0.42, "T_FRONT", "face above the plate, four photos", 0.2),
    ),
    look=dict(type="socket", style="jack_6_35 metal ring"),
    dims=dict(
        ring_dia=photo(7.2, "T_TOP", "bright ring, outside", 0.1),
        hole_dia=photo(6.4, "T_TOP", "hole", 0.1),
        flat_from_middle=photo(4.2, "T_FRONT", "flat on the right side of the barrel", 0.3),
    ),
    profile=dict(
        what="plastic barrel with a flat on the right and a thin metal ring round the hole; height 0 is the face of the plate",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        solids=[
            dict(xy=flatcircle(4.6, 4.2), h=10.36, at=[0, 0, -10]),
            dict(cyl=[7.2, 12], at=[0, 0, -9.4], cut=True),
            dict(
                rz=[[3.2, -9.0], [3.6, -9.0], [3.6, 0.32], [3.5, 0.42], [3.3, 0.42], [3.2, 0.32], [3.2, -9.0]],
                colour="#c9cacb",
                metal=True,
            ),
            dict(cyl=[7.0, 0.4], at=[0, 0, -9.4], colour="#08080a"),
        ],
    ),
    material="plastic barrel, nickel plated ring",
    colour="#2b2c2f",
    finish="satin dark grey, bright ring",
    detail=[
        "No nut: the socket is fixed below the plate and stands loose in a dished hole.",
        "The barrel has a flat on its right side.",
        "Inside the ring it is black.",
    ],
    mount="soldered to the board below the plate (no nut or screw to be seen)",
    refs=[("T_TOP", "from above"), ("T_FRONT", "from the front"), ("T_ANGLE1", "from the front left"), ("B_FRONT", "first unit")],
    build=["Barrel 9.2 mm with a flat.", "Bright ring 7.2 / 6.4 mm, 0.4 mm above the plate.", "Black inside."],
    unknown=["maker of the socket"],
)
NUM = lambda x, y: dict(box=[0.55, 1.1, 0.1], at=[x, y, -0.12], colour="#2d2e31")
P.part(
    "xlr_socket",
    "Microphone socket, XLR female",
    "socket",
    dict(
        dia=photo(23.2, "T_TOP", "ring, outside", 0.15),
        h=photo(0.1, "T_ANGLE1", "ring and insert level with the plate within 0.2, four photos", 0.2),
    ),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        opening_dia=photo(23.6, "T_TOP", "hole in the plate", 0.2),
        ring_inner_dia=photo(20.7, "T_TOP", "inner edge of the ring", 0.2),
        insert_dia=photo(15.0, "T_TOP", "round insert", 0.15),
        pin_hole_dia=photo(2.65, "T_TOP", "three holes", 0.15),
        pin_spread=photo(8.2, "T_TOP", "hole 1 to hole 2", 0.1),
        pin_row=photo(4.0, "T_TOP", "third hole in front of the two others", 0.1),
        latch_w=photo(4.0, "T_BACK", "small bright latch in the rear of the gap", 0.5),
        gap_depth=est(12, "the ground of the gap stays black on every photo; XLR contacts need 12 mm", 3),
    ),
    profile=dict(
        what="ring, deep gap and round insert with three holes; height 0 is the face of the plate",
        c="photo",
        src="T_TOP",
        tol=0.2,
        solids=[
            dict(
                rz=[
                    [10.35, -14],
                    [11.6, -14],
                    [11.6, -0.7],
                    [11.48, -0.2],
                    [11.15, 0.1],
                    [10.75, 0.1],
                    [10.45, -0.12],
                    [10.35, -0.6],
                    [10.35, -14],
                ],
                colour="#1c1d20",
            ),
            dict(rz=[[0, -13], [7.5, -13], [7.5, -0.35], [7.3, -0.12], [7.1, -0.08], [0, -0.08]], colour="#1c1d20"),
            dict(box=[1.3, 1.5, 13], r=0.5, at=[-5.1, -5.55, -13.12], turn=-45, colour="#1c1d20"),
        ]
        + [dict(cyl=[2.65, 9], at=[x, y, -8], cut=True) for x, y in ((-4.1, 0), (4.1, 0), (0, 4.0))]
        + [
            dict(cyl=[22.4, 0.5], at=[0, 0, -13.2], colour="#070708"),
            dict(box=[4.0, 0.9, 3], at=[0, -9.75, -3.0], colour="#9a9c9e", metal=True),
        ],
    ),
    material="black plastic, bright latch",
    colour="#1c1d20",
    finish="satin black, bright line on the round edges",
    standard="xlr_female_d_neutrik_nc3fd_s",
    mount="from below; two black pan head screws in the usual 19 x 24 mm pattern",
    detail=[
        "Order of the holes as you look at them: 2 left, 1 right, 3 in front; the figures stand beside the holes in relief.",
        "A small key bump sits on the insert at the rear left.",
        "A relief of the socket maker lies between the two rear holes (4.9 x 3.1 mm): leave it blank.",
        "The latch shows as a small bright bar in the rear of the gap; there is no PUSH tab.",
    ],
    refs=[
        ("T_TOP", "from above"),
        ("T_BACK", "from behind with the latch"),
        ("T_ANGLE1", "from the front left"),
        ("B_FRONT", "first unit"),
    ],
    build=[
        "Ring 23.2 / 20.7 mm level with the plate.",
        "Insert 15 mm with three holes 2.65 mm.",
        "Black gap between them, latch at the rear.",
    ],
    unknown=["maker of the socket"],
)
FLOOR = "#101113"
for id, w, what, k in (
    ("toggle_well_wide", 12.76, "channel 1, three places", "F2598"),
    ("toggle_well", 9.98, "channels 2 to 4, two places", "F2600"),
):
    P.part(
        id,
        f"Slot of an input switch ({what})",
        "other",
        dict(
            w=drw(w, "Q1", k, 0.3),
            d=drw(6.16, "Q1", k, 0.3),
            h=est(5.0, "the ground under the lever is black and lies clearly deeper than the plate is thick", 2),
        ),
        look=dict(type="label"),
        dims=dict(opening_w=drw(w, "Q1", k, 0.3), opening_d=drw(6.16, "Q1", k, 0.3), opening_corner_r=drw(3.05, "Q1", k, 0.1)),
        profile=dict(
            what="dark ground and the bush of the switch under the slot; height 0 is the face of the plate",
            c="est",
            src=None,
            tol=2,
            solids=[
                dict(box=[w + 3, 9, 0.6], at=[0, 0, -5.6], colour=FLOOR),
                dict(
                    rz=[[0, -5.2], [2.9, -5.2], [2.9, -3.9], [2.6, -3.6], [1.9, -3.6], [1.7, -4.2], [0, -4.2]],
                    colour="#8d8f91",
                    metal=True,
                ),
            ],
        ),
        material="opening in the plate, black below",
        colour=FLOOR,
        finish="dark, textured",
        detail=["Slot with round ends.", "Under the lever a bright rim of its bush can be guessed."],
        refs=[("T_KNOBS", "slots and levers close up"), ("Q1", "outline of the slots"), ("T_TOP", "from above")],
        build=["Slot with round ends in the plate.", "Black ground 5 mm below, bush of the lever on it."],
        unknown=["the switch below the slot"],
    )
P.part(
    "toggle_lever",
    "Lever of an input switch",
    "lever",
    dict(
        dia=photo(4.95, "T_KNOBS", "thickest part of the lever, four photos", 0.2),
        h=photo(16.47, "T_FRONT", "pivot to tip; the solved photos of both leaning ways agree", 0.4),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9cbcd"),
    dims=dict(
        tip_dia=photo(4.15, "T_KNOBS", "flat round tip", 0.2),
        neck_dia=photo(3.0, "T_KNOBS", "thin lower part", 0.4),
        pivot_below_plate=photo(5.3, "T_FRONT", "axes of a lever leaning 28.7 and of one leaning 12.3 degrees meet here", 0.5),
    ),
    profile=dict(
        what="round lever that grows a little from the tip down, then a neck; height 0 is the pivot",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [1.3, 0],
                    [1.5, 1.97],
                    [2.2, 3.97],
                    [2.475, 5.97],
                    [2.3, 16.17],
                    [2.2, 16.37],
                    [2.075, 16.47],
                    [0, 16.47],
                ],
                colour="#c9cbcd",
                metal=True,
            )
        ],
    ),
    material="metal, chrome plated",
    colour="#c9cbcd",
    finish="bright chrome, mirror",
    detail=["Flat round tip, long body that gets thicker toward the plate by 0.35 mm, then a short thin neck."],
    motion=dict(
        kind="toggle",
        axis="y",
        tilt_deg=[photo(-28.7, "T_FRONT", "channel 1 on LINE", 1), 0, photo(28.7, "T_FRONT", "mirror of the other end place", 3)],
        note="channels 2 to 4 have two places, 12.3 degrees to the left and to the right",
    ),
    standard="toggle_mini_6mm",
    refs=[
        ("T_KNOBS", "levers close up"),
        ("T_FRONT", "from the front"),
        ("B_LOGO", "first unit: lever close up"),
        ("MK_TOP", "used unit"),
    ],
    build=["Turn the lever.", "Lean it round the pivot 5.3 mm below the plate."],
    unknown=["how the neck enters the switch"],
)
P.part(
    "slide_well",
    "Window of the MODE switch",
    "other",
    dict(w=drw(11.78, "Q1", "F2376", 0.2), d=drw(4.88, "Q1", "F2376", 0.2), h=est(2.6, "black ground just below the plate", 1)),
    look=dict(type="label"),
    dims=dict(
        opening_w=drw(11.78, "Q1", "F2376", 0.2),
        opening_d=drw(4.88, "Q1", "F2376", 0.2),
        opening_corner_r=photo(0.3, "T_TOP", "corners", 0.2),
    ),
    profile=dict(
        what="black ground under the window; height 0 is the face of the plate",
        c="est",
        src=None,
        tol=1,
        solids=[dict(box=[13.8, 6.9, 0.5], at=[0, 0, -3.1], colour=FLOOR)],
    ),
    material="opening in the plate, black below",
    colour=FLOOR,
    finish="dark, textured",
    detail=["Rectangular window in the plate, black ground."],
    refs=[("Q1", "outline of the window"), ("T_TOP", "from above"), ("T_ANGLE1", "from the front left")],
    build=["Rectangular window.", "Black ground 2.6 mm below."],
    unknown=["the switch below the window"],
)
P.part(
    "slide_knob",
    "Knob of the MODE switch",
    "switch",
    dict(
        w=photo(5.45, "T_TOP", "along its travel", 0.15),
        d=photo(3.95, "T_TOP", "across", 0.15),
        h=photo(2.0, "T_FRONT", "above the plate, four photos", 0.3),
    ),
    look=dict(type="switch", style="slide", cap_color="#141517"),
    dims=dict(rib_count=photo(7, "T_TOP", "ridges counted", 0), rib_pitch=photo(0.84, "T_TOP", "ridge to ridge", 0.06)),
    profile=dict(
        what="small block with ridges across its travel; height 0 is the face of the plate",
        c="photo",
        src="T_FRONT",
        tol=0.3,
        solids=[dict(box=[5.45, 3.95, 4.05], r=0.2, at=[0, 0, -2.6], colour="#141517")]
        + [
            dict(
                pts=[[-0.3, 1.4], [0.3, 1.4], [0.14, R(2.0 - 0.012 * (k - 3) ** 2)], [-0.14, R(2.0 - 0.012 * (k - 3) ** 2)]],
                d=3.8,
                at=[R((k - 3) * 0.84), 0, 0],
                colour="#1b1c1f",
            )
            for k in range(7)
        ],
    ),
    material="plastic",
    colour="#141517",
    finish="satin black",
    standard="slide_switch_small",
    detail=["Seven ridges across the travel, the middle ones a trace higher."],
    motion=dict(kind="slide", axis="x", travel_mm=photo(4.3, "T_TOP", "the same gap on the other side of the window", 0.4)),
    refs=[("T_TOP", "from above"), ("T_ANGLE1", "from the front left"), ("T_FRONT", "from the front")],
    build=["Small block in the window.", "Seven ridges on top."],
)
P.part(
    "digit_module",
    "LED digits behind a display window",
    "display",
    dict(
        w=photo(21.4, "T_TOP", "red field behind the window", 0.3),
        d=photo(9.4, "T_TOP", "same", 0.3),
        h=est(6.0, "usual height of a 0.3 inch digit; stands on the board below", 2),
    ),
    look=dict(type="display", segment="7", digits=3, color="#ff4a1c", off_color="#4a1a16"),
    dims=dict(
        face_below_plate=photo(3.7, "T_FRONT", "digits met on four real photos through the window", 0.3),
        digit_h=photo(7.9, "T_METER", "height of a digit", 0.2),
        digit_w=photo(4.9, "T_METER", "width of a digit", 0.2),
        digit_pitch=photo(7.6, "T_METER", "digit to digit", 0.15),
        segment_w=photo(0.9, "T_METER", "stroke", 0.15),
        point_dia=photo(0.9, "T_METER", "point at the lower right of each digit", 0.2),
        slant_deg=photo(11, "T_METER", "lean of the digits", 2),
    ),
    profile=dict(
        what="block with a dull red face that carries three slanted digits; height 0 is its underside",
        c="photo",
        src="T_METER",
        tol=0.4,
        solids=[dict(box=[21.4, 9.4, 6.0], r=0.2, colour="#4a1a16")],
    ),
    standard="seg7_0_30_single",
    material="red epoxy face",
    colour="#4a1a16",
    finish="dull",
    light=dict(colour="#ff4a1c", where="segments orange-red with a yellow core", off="#5a2a26"),
    detail=[
        "Three figures with a point each; dark segments stay visible as slightly lighter red.",
        "On the photos and on the maker's newest picture they show 160, 160 and 15.",
    ],
    refs=[
        ("T_METER", "both BPM displays close up"),
        ("B_FX", "first unit: effect display close up"),
        ("T_TOP", "all three from above"),
    ],
    build=["Dull red block 3.7 mm below the face of the plate, behind the window.", "Three slanted 7-segment figures."],
    unknown=["one module or three single digits"],
)
P.part(
    "inner_board",
    "Dark ground below the plate",
    "panel",
    dict(
        w=photo(308.0, "T_TOP", "black behind every slot and gap up to the case walls", 4),
        d=photo(351.0, "T_TOP", "same", 4),
        h=est(1.6, "usual board thickness", 0.4),
    ),
    look=dict(type="label"),
    profile=dict(
        what="plain sheet that closes the view through the openings",
        c="est",
        src=None,
        tol=5,
        solids=[dict(box=[308, 351, 1.6], r=0.5, colour="#0a0b0a")],
    ),
    material="stands for the circuit boards",
    colour="#0a0b0a",
    finish="matt",
    detail=[
        "Stands for the boards of the unit: no picture of an open unit was found. Only its darkness is seen through slots and holes."
    ],
    refs=[("T_TOP", "black behind the slots"), ("T_KNOBS", "black behind the fader slots close up")],
    build=["Dark sheet 16 mm below the plate."],
    unknown=["the boards themselves: no open unit was found"],
)


# ---- pieces on the rear wall: x to the right and y down as you look at the wall from behind, height out of the wall ---------------
def rca(id, name, colour, same):
    ring = [
        [3.05, -1],
        [5.2, -1],
        [5.2, 0.35],
        [5.05, 0.6],
        [4.75, 1.3],
        [4.45, 1.9],
        [4.1, 2.35],
        [4.1, 5.9],
        [3.85, 6.2],
        [3.15, 6.2],
        [3.05, 6.05],
        [3.05, -1],
    ]
    P.part(
        id,
        name,
        "socket",
        dict(dia=photo(10.4, "T_REAR", "flange", 0.1), protrude=photo(6.2, "T_BACK", "out of the wall", 0.3)),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_dia=photo(8.2, "T_REAR", "barrel", 0.1),
            insert_dia=photo(6.0, "T_REAR", "coloured insert", 0.1),
            hole_dia=photo(3.2, "T_REAR", "middle hole", 0.1),
            notch_dia=photo(0.85, "T_REAR", "four dark notches at 45 degrees on a radius of 4.6", 0.2),
        ),
        profile=dict(
            what="flange that runs into a barrel with a slight lip, coloured insert inside; height 0 is the wall",
            c="photo",
            src="T_REAR",
            tol=0.2,
            solids=[
                dict(rz=[[0, 0], [2.98, 0], [2.98, 5.9], [2.8, 6.1], [1.75, 6.1], [1.6, 5.9], [1.6, 2], [0, 2]], colour=colour),
                dict(rz=ring, colour="#c9c9c6", metal=True),
            ]
            + [
                dict(cyl=[0.85, 3], at=[R(4.6 * a), R(4.6 * b), 0.9], cut=True)
                for a in (-0.7071, 0.7071)
                for b in (-0.7071, 0.7071)
            ],
        ),
        material="nickel plated metal, plastic insert",
        colour="#c9c9c6",
        finish="polished nickel, insert satin",
        standard="rca_jack_pcb_stacked_pair_rcj22",
        detail=[
            "The flange stands in an 11.5 mm hole of the wall and flares into the barrel.",
            "Four small dark notches at 45 degrees where the flange meets the barrel.",
            "White on top (left), red below (right).",
        ],
        refs=[("T_REAR", "all 26 straight on"), ("T_BACK", "from above and behind"), ("MK_REAR", "used unit")],
        build=["Turn flange and barrel as one polished shell.", "Coloured insert with a 3.2 mm hole."],
        same_as=same,
    )


rca("rca_white", "Phono socket, white (left)", "#e8e8e4", None)
rca("rca_red", "Phono socket, red (right)", "#c4202a", "rca_white")
STAR = [
    [
        R((4.08 if k % 2 == 0 else 3.78) * math.cos(math.pi * k / 24), 3),
        R((4.08 if k % 2 == 0 else 3.78) * math.sin(math.pi * k / 24), 3),
    ]
    for k in range(48)
]
P.part(
    "ground_nut",
    "Ground nut for a turntable",
    "terminal",
    dict(dia=photo(8.16, "T_REAR", "tip to tip of the ribs", 0.1), protrude=photo(7.75, "T_BACK", "out of the wall", 0.3)),
    look=dict(type="terminal", style="knurled brass"),
    dims=dict(
        rib_count=photo(24, "T_REAR", "ribs counted on two nuts", 0),
        root_dia=photo(7.56, "T_REAR", "between the ribs", 0.1),
        face_dia=photo(7.4, "T_REAR", "flat face", 0.15),
    ),
    profile=dict(
        what="nut with 24 triangular ribs over its whole length; height 0 is the wall",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[
            dict(xy=STAR, h=7.35, colour="#c79a4b", metal=True),
            dict(rz=[[0, 7.3], [3.78, 7.3], [3.7, 7.6], [3.5, 7.75], [0, 7.75]], colour="#c79a4b", metal=True),
        ],
    ),
    material="brass",
    colour="#c79a4b",
    finish="bare brass, fine turning marks and scratches on the face",
    standard="ground_terminal_knurled_din464_m4",
    detail=["No head and no washer: the ribs run down to the wall.", "The thread does not show through the face."],
    motion=dict(kind="rotate", axis="out of the wall", note="unscrews to clamp the earth wire"),
    refs=[("T_REAR", "three nuts straight on"), ("T_BACK", "from above"), ("MK_REAR", "used unit")],
    build=["Star outline with 24 ribs, 7.35 mm long.", "Slightly smaller flat face with a soft edge."],
    unknown=["thread"],
)
P.part(
    "push_key",
    "PHONO/LINE key",
    "button",
    dict(
        w=photo(9.0, "T_REAR", "key", 0.1),
        d=photo(4.9, "T_REAR", "height on the wall", 0.1),
        h=photo(3.8, "T_BACK", "input 3 standing out (PHONO)", 0.3),
    ),
    look=dict(type="button", style="push latch", cap_color="#141517"),
    dims=dict(
        pressed_protrude=photo(2.0, "T_BACK", "input 4 pushed in (LINE); input 2 stands at 2.2", 0.3),
        mark_w=photo(3.8, "T_REAR", "raised triangle, foot", 0.3),
        mark_h=photo(3.3, "T_REAR", "raised triangle, height", 0.3),
        hole_w=photo(9.65, "T_REAR", "hole in the wall", 0.2),
        hole_h=photo(5.9, "T_REAR", "hole in the wall", 0.2),
    ),
    profile=dict(
        what="plain block with a raised triangle; height 0 is the wall when the key stands out",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[
            dict(box=[9.0, 4.9, 9.8], r=0.25, bevel=0.2, at=[0, 0, -6]),
            dict(
                xy=[[0, -1.75], [1.95, 1.6], [-1.95, 1.6]],
                holes=[[[0, -1.05], [1.4, 1.25], [-1.4, 1.25]]],
                h=0.12,
                at=[0, 0, 3.78],
            ),
        ],
    ),
    material="plastic",
    colour="#141517",
    finish="satin black",
    detail=[
        "The face carries an outlined triangle in relief that points up.",
        "Out = PHONO, in = LINE, as the arrows beside it say.",
    ],
    motion=dict(
        kind="press and latch",
        axis="out of the wall",
        travel_mm=photo(1.8, "T_BACK", "difference of a key that stands out and one that is pushed in", 0.4),
    ),
    refs=[("T_REAR", "three keys straight on"), ("T_BACK", "from above and behind"), ("MK_REAR", "used unit")],
    build=["Block 9.0 x 4.9 mm in a 9.65 x 5.9 mm hole.", "Outlined triangle on the face."],
)
P.part(
    "rear_screw",
    "Screw of the rear wall",
    "screw",
    dict(dia=photo(5.01, "T_REAR", "nine heads", 0.1), h=photo(2.1, "T_BACK", "out of the wall", 0.2)),
    look=dict(type="screw"),
    dims=dict(recess_w=photo(3.0, "T_REAR", "Phillips cross", 0.3)),
    profile=dict(
        what="pan head; height 0 is the wall",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[
            dict(
                rz=[[0, 0], [2.45, 0], [2.5, 0.3], [2.45, 0.95], [2.2, 1.55], [1.7, 1.95], [1.0, 2.1], [0, 2.1]],
                colour="#131416",
                metal=True,
            )
        ]
        + cross(3.0, 0.75, 1.3, 2.1),
    ),
    material="steel",
    colour="#131416",
    finish="black, glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("T_REAR", "all nine straight on"), ("T_BACK", "from above"), ("MK_REAR", "used unit")],
    build=["Pan head on the wall.", "Phillips cross."],
    unknown=["thread"],
)
OPENING_B = [[-4.55, 4.15], [4.55, 4.15], [4.55, -2.15], [2.65, -4.15], [-2.65, -4.15], [-4.55, -2.15]]
P.part(
    "usb_socket",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(11.9, "T_REAR", "metal frame", 0.15),
        hgt=photo(10.6, "T_REAR", "metal frame", 0.15),
        protrude=photo(0.25, "T_BACK", "frame nearly level with the wall", 0.2),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=photo(9.1, "T_REAR", "opening", 0.15),
        opening_h=photo(8.3, "T_REAR", "opening, upper corners cut", 0.15),
        tongue_w=photo(5.6, "T_REAR", "black tongue", 0.15),
        tongue_h=photo(2.8, "T_REAR", "black tongue", 0.2),
    ),
    profile=dict(
        what="bright metal frame with the opening for the plug and a black tongue; height 0 is the wall",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[
            dict(
                xy=[[-5.95, -5.3], [5.95, -5.3], [5.95, 5.3], [-5.95, 5.3]],
                holes=[OPENING_B],
                h=1.25,
                at=[0, 0, -1.0],
                colour="#c8c4ba",
                metal=True,
            ),
            dict(
                xy=[[-4.9, -4.6], [4.9, -4.6], [4.9, 4.5], [-4.9, 4.5]], holes=[OPENING_B], h=8, at=[0, 0, -9.0], colour="#0c0c0d"
            ),
            dict(box=[10, 9.4, 0.4], at=[0, 0, -9.4], colour="#060607"),
            dict(inset=[[0, 0], [0, 7.6], [0.45, 8.1]], w=5.6, d=2.8, r=0.2, at=[0, -0.35, -9.0], colour="#17181b"),
        ],
    ),
    material="nickel plated steel, black plastic",
    colour="#c8c4ba",
    finish="bright nickel, slightly brushed",
    standard="usb_b_receptacle",
    refs=[("T_REAR", "straight on"), ("T_BACK", "from above"), ("MK_REAR", "used unit")],
    build=["Frame 11.9 x 10.6 mm, opening with two cut corners on top.", "Black tongue in the middle."],
    unknown=["maker of the socket"],
)
IN = [[-12.4, -3.0], [12.4, -3.0], [12.4, 8.85], [7.5, 13.75], [-7.5, 13.75], [-12.4, 8.85]]
P.part(
    "mains_inlet",
    "Mains inlet IEC C14 with fuse drawer",
    "socket",
    dict(
        w=photo(29.75, "T_REAR", "flange", 0.2),
        hgt=photo(33.0, "T_REAR", "flange", 0.2),
        protrude=photo(5.0, "T_BACK", "face out of the wall", 0.3),
    ),
    look=dict(type="socket", style="iec_c14 fuse"),
    dims=dict(
        flange_t=photo(2.5, "T_BACK", "step round the face", 0.3),
        face_w=photo(28.2, "T_REAR", "raised face", 0.2),
        face_h=photo(31.1, "T_REAR", "raised face", 0.2),
        socket_w=photo(24.8, "T_REAR", "hollow for the plug", 0.2),
        socket_h=photo(16.75, "T_REAR", "hollow for the plug", 0.2),
        corner_cut=photo(4.9, "T_REAR", "two lower corners", 0.3),
        drawer_w=photo(24.2, "T_REAR", "fuse drawer", 0.3),
        drawer_h=photo(8.3, "T_REAR", "fuse drawer without its tab", 0.3),
        pin_spread=photo(14.0, "T_REAR", "outer pins; IEC 60320 C14", 0.3),
        hollow_depth=est(16.0, "IEC 60320 C14", 1),
    ),
    profile=dict(
        what="flange, raised face with the hollow of a C14 inlet below and the fuse drawer above; height 0 is the wall",
        c="photo",
        src="T_REAR",
        tol=0.3,
        solids=[
            dict(inset=[[0, 0], [0, 2.1], [0.4, 2.5]], w=29.75, d=33.0, r=3.0),
            dict(inset=[[0, 2.4], [0, 4.7], [0.3, 5.0]], w=28.2, d=31.1, r=2.2),
            dict(xy=IN, h=8, at=[0, 0, -1.0], cut=True),
            dict(xy=[[-14, -16], [14, -16], [14, 16], [-14, 16]], holes=[IN], h=15, at=[0, 0, -15.0]),
            dict(box=[26, 18, 0.5], at=[0, 5.4, -15.5], colour="#0a0a0b"),
        ]
        + [
            dict(box=[2.0, 4.0, 14.5], bevel=0.4, at=[x, y, -15.0], colour="#c4c5c6", metal=True)
            for x, y in ((-7.0, 3.0), (7.0, 3.0), (0, 7.5))
        ]
        + [
            dict(
                xy=[
                    [-12.7, -13.3],
                    [11.5, -13.3],
                    [11.5, -5.0],
                    [1.6, -5.0],
                    [1.6, -3.1],
                    [-2.8, -3.1],
                    [-2.8, -5.0],
                    [-12.7, -5.0],
                ],
                holes=[
                    [
                        [-12.45, -13.05],
                        [11.25, -13.05],
                        [11.25, -5.25],
                        [1.35, -5.25],
                        [1.35, -3.1],
                        [-2.55, -3.1],
                        [-2.55, -5.25],
                        [-12.45, -5.25],
                    ]
                ],
                h=0.06,
                at=[0, 0, 4.98],
                colour="#050506",
            ),
            dict(
                xy=[
                    [-7.9, -10.7],
                    [-7.2, -11.4],
                    [-4.7, -11.4],
                    [-4.7, -10.8],
                    [3.0, -10.8],
                    [3.0, -11.4],
                    [5.5, -11.4],
                    [6.2, -10.7],
                    [6.2, -7.8],
                    [5.5, -7.1],
                    [3.0, -7.1],
                    [3.0, -7.7],
                    [-4.7, -7.7],
                    [-4.7, -7.1],
                    [-7.2, -7.1],
                    [-7.9, -7.8],
                ],
                holes=[
                    [
                        [-7.65, -10.6],
                        [-7.1, -11.15],
                        [-4.95, -11.15],
                        [-4.95, -10.55],
                        [3.25, -10.55],
                        [3.25, -11.15],
                        [5.4, -11.15],
                        [5.95, -10.6],
                        [5.95, -7.9],
                        [5.4, -7.35],
                        [3.25, -7.35],
                        [3.25, -7.95],
                        [-4.95, -7.95],
                        [-4.95, -7.35],
                        [-7.1, -7.35],
                        [-7.65, -7.9],
                    ]
                ],
                h=0.12,
                at=[0, 0, 4.98],
            ),
        ],
    ),
    material="black plastic, tin plated pins",
    colour="#17181a",
    finish="satin, fine grain",
    standard="iec_c14_fused_jr101",
    detail=[
        "The fuse drawer sits above the hollow, with a tab down into it.",
        "On the drawer in relief, upside down as you look at the unit: USE ONLY WITH A 250V FUSE and the sign of a fuse.",
        "First units of 2011 have the hollow on top and the drawer below.",
    ],
    refs=[
        ("T_REAR", "straight on"),
        ("T_BACK", "from above and behind"),
        ("MK_REAR", "used unit"),
        ("GC_REAR", "older kind with the hollow on top"),
    ],
    build=[
        "Flange, then the raised face.",
        "Hollow with two cut corners below, three pins.",
        "Fuse drawer with its joint line and relief above.",
    ],
    unknown=["maker of the inlet"],
)
ROCK = [
    [-8.05, -3],
    [8.05, -3],
    [8.05, 2.75],
    [3.55, 7.1],
    [3.1, 7.25],
    [2.6, 6.95],
    [0.4, 5.45],
    [-2.0, 4.2],
    [-4.5, 3.3],
    [-6.6, 2.85],
    [-8.05, 2.75],
]
P.part(
    "power_rocker",
    "Power switch",
    "switch",
    dict(
        w=photo(20.8, "T_REAR", "frame", 0.2),
        hgt=photo(14.7, "T_REAR", "frame", 0.2),
        protrude=photo(7.25, "T_BACK", "ridge of the rocker out of the wall", 0.4),
    ),
    look=dict(type="switch", style="rocker", cap_color="#141517"),
    dims=dict(
        frame_t=photo(2.0, "T_BACK", "frame out of the wall", 0.3),
        opening_in_frame_w=photo(16.3, "T_REAR", "window for the rocker", 0.2),
        opening_in_frame_h=photo(11.5, "T_REAR", "same", 0.2),
        end_height=photo(2.75, "T_BACK", "both ends of the rocker", 0.4),
        ridge_from_middle=photo(3.1, "T_REAR", "upright ridge", 0.3),
        mark_w=photo(1.3, "T_REAR", "white I", 0.1),
        mark_h=photo(3.7, "T_REAR", "white I", 0.15),
    ),
    profile=dict(
        what="frame and a rocker that is hollow on the side marked I and flat and steep on the other; height 0 is the wall",
        c="photo",
        src="T_REAR",
        tol=0.4,
        solids=[
            dict(
                xy=[[-10.4, -7.35], [10.4, -7.35], [10.4, 7.35], [-10.4, 7.35]],
                holes=[[[-8.15, -5.75], [8.15, -5.75], [8.15, 5.75], [-8.15, 5.75]]],
                h=2.0,
            ),
            dict(box=[16.6, 11.8, 0.5], at=[0, 0, -3.4], colour="#08080a"),
            dict(pts=ROCK, d=11.1, colour="#161719"),
            dict(box=[1.3, 3.7, 0.08], at=[-5.85, 0.1, 2.98], colour="#e8ecee"),
        ],
    ),
    material="black plastic",
    colour="#141517",
    finish="frame satin, rocker finely grained",
    standard="rocker_13x19",
    detail=[
        "Turned on: the side with the white I is pressed in.",
        "The other half, which carries the 0, faces away and is seen from the side only.",
    ],
    motion=dict(kind="rocker", axis="upright", positions=2),
    refs=[("T_REAR", "straight on"), ("T_BACK", "from above and behind"), ("MK_REAR", "used unit")],
    build=["Frame 20.8 x 14.7 mm, 2 mm high.", "Rocker with a hollow and a flat half.", "White I on the hollow half."],
    unknown=["mark on the half that faces away"],
)
P.part(
    "rating_sticker",
    "Rating label below the inlet",
    "label",
    dict(w=photo(30.1, "T_REAR", "label", 0.2), hgt=photo(4.55, "T_REAR", "label", 0.2), protrude=est(0.05, "thin label", 0.05)),
    look=dict(type="label"),
    dims=dict(),
    profile=dict(
        what="thin label on the wall",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[dict(box=[30.1, 4.55, 0.05], r=0.15, colour="#e3ebef")],
    ),
    material="plastic film",
    colour="#e3ebef",
    finish="satin white, black print",
    detail=["The print names the one voltage this unit is made for."],
    printed="220-230V ~ 50/60Hz 32W / FUSE: T 500mA H 250 V",
    refs=[("T_REAR", "straight on"), ("MK_REAR", "used unit")],
    build=["Thin white label with two lines of black print."],
)
P.part(
    "serial_sticker",
    "Serial number label",
    "label",
    dict(w=photo(44.9, "T_REAR", "label", 0.2), hgt=photo(9.0, "T_REAR", "label", 0.2), protrude=est(0.05, "thin label", 0.05)),
    look=dict(type="label"),
    dims=dict(),
    profile=dict(
        what="thin label on the wall",
        c="photo",
        src="T_REAR",
        tol=0.2,
        solids=[dict(box=[44.9, 9.0, 0.05], r=0.6, colour="#e3ebef")],
    ),
    material="plastic film",
    colour="#e3ebef",
    finish="white, black print",
    detail=["Bar code with a line of figures below it. Show no real number: write S/N."],
    refs=[("T_REAR", "straight on"), ("MK_REAR", "used unit")],
    build=["Thin white label.", "Plain bars and the letters S/N."],
)
P.part(
    "power_cord",
    "Mains cord (loose)",
    "cable",
    dict(
        w=photo(170, "T_CORD", "width of the coil, scaled by the plugs", 30),
        d=photo(120, "T_CORD", "same", 30),
        h=photo(24, "T_CORD", "thickness of the plug", 6),
    ),
    look=dict(type="label"),
    dims=dict(cable_dia=photo(6.5, "T_CORD", "scaled by the plugs", 1.5)),
    profile=dict(
        what="coil of round cable; only for a picture of the whole set",
        c="photo",
        src="T_CORD",
        tol=30,
        solids=[
            dict(
                path=[
                    [R(70 * math.cos(math.radians(a))), R(45 * math.sin(math.radians(a))), R(4 + a / 360 * 6.8)]
                    for a in range(0, 721, 20)
                ],
                dia=6.5,
                colour="#141414",
            )
        ],
    ),
    material="black PVC",
    colour="#141414",
    finish="satin",
    detail=["Comes in the box: IEC C13 at one end, the plug of the country at the other (Schuko on the photo)."],
    refs=[("T_CORD", "both cables"), ("B_BOX", "everything in the carton")],
    build=["Only needed for a picture of the whole set."],
    unknown=["length"],
)
P.part(
    "usb_cable",
    "USB cable A to B (loose)",
    "cable",
    dict(
        w=photo(120, "T_CORD", "width of the coil, scaled by the plugs", 30),
        d=photo(90, "T_CORD", "same", 30),
        h=photo(12, "T_CORD", "thickness of a plug", 3),
    ),
    look=dict(type="label"),
    dims=dict(cable_dia=photo(4.5, "T_CORD", "scaled by the plugs", 1)),
    profile=dict(
        what="coil of round cable; only for a picture of the whole set",
        c="photo",
        src="T_CORD",
        tol=30,
        solids=[
            dict(
                path=[
                    [R(50 * math.cos(math.radians(a))), R(34 * math.sin(math.radians(a))), R(3 + a / 360 * 4.7)]
                    for a in range(0, 721, 20)
                ],
                dia=4.5,
                colour="#1a1a1a",
            )
        ],
    ),
    material="black PVC",
    colour="#1a1a1a",
    finish="satin",
    detail=["Comes in the box."],
    refs=[("T_CORD", "both cables"), ("B_BOX", "everything in the carton")],
    build=["Only needed for a picture of the whole set."],
    unknown=["length"],
)

# ---- places: case, plate, screws ----------------------------------------------------------------------------------------------
G = lambda k: T[k]  # a shape of the top view drawing
ph = lambda v, src, how, tol=0.3: photo(v, src, how, tol)
FACE = photo(87.7, "T_FRONT", "face of the plate", 0.4)
low = lambda mm, tol=0.4: photo(R(87.7 - mm), "T_FRONT", f"{mm} mm below the face of the plate", tol)
P.place("case", "case", ph(CMX, "T_FRONT", "middle of the ends"), ph(CMY, "T_FRONT", "middle of rear and front wall"), FOOT)
P.place("face_plate", "plate", drw(160.0, "Q1", "F0"), drw(R(D / 2, 1), "Q1", "F0"), low(2.48), parent="case")
P.place(
    "inner_board",
    "case.inner_board",
    ph(160.0, "T_TOP", "middle", 2),
    ph(189.2, "T_TOP", "middle", 2),
    est(70.1, "hidden, below the switches", 5),
    parent="case",
)
for n, (x, y) in enumerate(FEET, 1):
    P.place(
        "foot",
        f"case.foot_{n}",
        ph(x, "T_BOTTOM", "underside laid flat", 0.5),
        ph(y, "T_BOTTOM", "underside laid flat", 0.5),
        0.0,
        parent="case",
    )
for n, y in enumerate((84.1, 156.4), 1):
    P.place(
        "bottom_screw",
        f"case.bottom_screw_{n}",
        ph(283.5, "T_BOTTOM", "underside laid flat", 0.6),
        ph(y, "T_BOTTOM", "underside laid flat", 0.6),
        est(6.9, "floor of the square recess", 0.7),
        face="bottom",
        rot=20,
        parent="case",
    )
P.place(
    "bottom_screw_bright",
    "case.bottom_screw_bright",
    ph(215.1, "T_BOTTOM", "underside laid flat", 0.6),
    ph(105.9, "T_BOTTOM", "underside laid flat", 0.6),
    est(6.9, "floor of the dimple", 0.7),
    face="bottom",
    rot=20,
    parent="case",
)
SCREWS = (
    "F1692 F2308 F1694 F2286 F2306 F2190 F2304 F2192 F2302 F2284 F2282 F2300 F2310 F2288 F2290 F2296 F2298 F2292 F2294".split()
)
for n, k in enumerate(SCREWS, 1):
    P.place("plate_screw", f"plate.screw_{n}", G(k).x, G(k).y, FACE, face="top", rot=(n * 37) % 90, parent="plate")
for n, k in enumerate(("F1699", "F1701"), 1):
    P.place("xlr_screw", f"mic.socket_screw_{n}", G(k).x, G(k).y, FACE, face="top", rot=(15, 40)[n - 1], parent="plate")
P.place(
    "tension_hole",
    "plate.tension_hole",
    ph(116.2, "T_TOP", FLAT),
    ph(352.8, "T_TOP", FLAT),
    low(6.0, 1),
    parent="plate",
    note="hole for a screwdriver: tension of the crossfader",
)
P.place("fx_rim", "fx.on_rim", G("F2279").x, G("F2279").y, FACE, parent="plate")
P.place("phones_rim", "phones.rim", G("F2379").x, G("F2379").y, FACE, parent="plate")


# ---- places: controls on the top. Knobs, faders, levers and lamps stand as on the photos of the real unit --------------------------------
def led_put(kind, id, k, section, name, lit, **kw):
    P.put(kind, id, G(k), section, name, lit=bool(lit), light="#ff7a1c" if kind == "led_amber" else "#ff2a1a", **kw)


def latch(id, frame, lamp, section, name, words, pressed=True, kind="led_amber", **kw):
    """a latching key with its frame and its lamp; pressed keys stand 2 mm lower and their lamp is lit"""
    P.place("key_frame", f"{id}_frame", G(frame).x, G(frame).y, FACE, parent="plate")
    P.put("key", id, G(frame), section, name, z_base=low(2.0 if pressed else 0.0), pressed=pressed, label=words, **kw)
    led_put(kind, f"{id}_lamp", lamp, section, f"{name} lamp", pressed)


s = "microphone"
P.put("xlr_socket", "mic.input", G("F1697"), s, "Microphone input, XLR female", manual_ref="1")
P.put("knob_gain", "mic.gain", G("F1711"), s, "Microphone gain", rot_deg=5, label="GAIN", manual_ref="2")
for band, k, a in (("high", "F1860", 2), ("mid", "F1875", 2), ("low", "F1890", 1)):
    P.put("knob_small", f"mic.eq_{band}", G(k), s, f"Microphone EQ {band}", rot_deg=a, label=band.upper(), manual_ref="3")
latch("mic.on", "F2194", "F2462", s, "Microphone on", "MIC ON", manual_ref="4")
P.put("knob_ring", "mic.talk", G("F1907"), s, "Talkover: how far the music goes down", rot_deg=-152, label="TALK", manual_ref="5")
SRC = [["LINE", "CD", "USB"], ["PHONO", "CD"], ["PHONO", "LINE"], ["PHONO", "LINE"]]
LEVER = [
    ("F2598", -28.7, (-7.9, -0.34, 14.45)),
    ("F2600", -12.3, (-3.51, -0.43, 16.09)),
    ("F2602", -12.3, (-3.51, -0.43, 16.09)),
    ("F2604", -12.3, (-3.51, -0.43, 16.09)),
]
EQ = [
    ("high", ("F1964", "F2021", "F2078", "F2135"), (148, 150, 148, 149)),
    ("mid", ("F1983", "F2040", "F2097", "F2154"), (147, 146, 149, 148)),
    ("low", ("F2002", "F2059", "F2116", "F2173"), (145, 149, 149, 141)),
]
FD = ph(228.05, "T_TOP", "rear end of the slot; the drawing has 225.6"), ph(
    279.7, "T_TOP", "front end of the slot; the drawing has 282.2"
)
METER = ["#ff2a1a"] * 4 + ["#ff7a1c"] * 6
for i in range(4):
    n, s = i + 1, f"channel {i + 1}"
    k, tilt, way = LEVER[i]
    P.place("toggle_well_wide" if i == 0 else "toggle_well", f"mixer.source_{n}_slot", G(k).x, G(k).y, FACE, parent="plate")
    P.place(
        "toggle_lever",
        f"mixer.source_{n}_lever",
        G(k).x,
        ph(40.4, "T_FRONT", "pivot, solved photos"),
        low(5.3),
        axis=way,
        parent="plate",
        note=f"leans {-tilt} degrees to the left: {SRC[i][0]}",
    )
    P.control_of(
        [f"mixer.source_{n}_slot", f"mixer.source_{n}_lever"],
        f"mixer.source_{n}",
        G(k),
        s,
        f"Channel {n} input switch",
        "switch",
        src="Q1",
        tol=0.2,
        w=G(k).w,
        d=G(k).h,
        h=9.2 if i == 0 else 10.8,
        style="toggle",
        position=0,
        positions=SRC[i],
        label=" / ".join(SRC[i]),
        tilt_deg=tilt,
        manual_ref="6",
    )
    P.put(
        "knob_gain",
        f"mixer.gain_{n}",
        G(("F1726", "F1741", "F1756", "F1771")[i]),
        s,
        f"Channel {n} gain",
        rot_deg=150,
        label="GAIN",
        manual_ref="7",
    )
    for band, ks, turn in EQ:
        P.put(
            "knob_ring",
            f"mixer.eq_{band}_{n}",
            G(ks[i]),
            s,
            f"Channel {n} EQ {band}",
            rot_deg=turn[i],
            label=band.upper(),
            manual_ref="8",
        )
    x = G(("F2312", "F2323", "F2334", "F2345")[i])
    P.put(
        "meter_bar",
        f"mixer.level_meter_{n}",
        x,
        s,
        f"Channel {n} level",
        leds=dict(
            count=10, pitch=PITCH, y0=R(110.5 - 4.5 * PITCH), w=2.25, d=4.8, columns=[R(x.x)], colors=METER, lit=10, shape="rect"
        ),
        manual_ref="9",
    )
    latch(
        f"mixer.cue_{n}",
        ("F2196", "F2198", "F2200", "F2202")[i],
        ("F2463", "F2464", "F2465", "F2466")[i],
        s,
        f"Channel {n} cue",
        f"CH-{n}",
        group_label="MONITOR CUE",
        manual_ref="10",
    )
    x = drw((73.71, 116.83, 159.95, 203.16)[i], "Q1", "middle between the fader lines", 0.15)
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{n}",
        (x, ph((248.1, 258.9, 248.0, 258.9)[i], "T_TOP", "place of the cap on the photo from above", 0.4)),
        s,
        f"Channel {n} fader",
        slot=dict(x=R(x), y0=R(FD[0]), y1=R(FD[1]), w=3.5, r=1.75),
        manual_ref="11",
    )
s = "master"
for side, k in (("l", "F61"), ("r", "F60")):
    P.put(
        "meter_bar",
        f"mixer.master_meter_{side}",
        G(k),
        s,
        f"Master level, {'left' if side == 'l' else 'right'}",
        leds=dict(
            count=10,
            pitch=PITCH,
            y0=R(110.5 - 4.5 * PITCH),
            w=2.25,
            d=4.8,
            columns=[R(G(k).x)],
            colors=METER,
            lit=7,
            shape="rect",
        ),
        label=side.upper(),
        manual_ref="12",
    )
latch("mixer.cue_master", "F2204", "F2467", s, "Master cue", "MASTER", group_label="MONITOR CUE", manual_ref="10")
P.put(
    "fader_cap",
    "mixer.master_fader",
    (
        drw(246.37, "Q1", "middle between the fader lines", 0.15),
        ph(253.2, "T_TOP", "place of the cap on the photo from above", 0.4),
    ),
    s,
    "Master fader",
    slot=dict(x=246.37, y0=R(FD[0]), y1=R(FD[1]), w=3.5, r=1.75),
    manual_ref="13",
)
P.put("knob_ring", "mixer.balance", G("F2243"), s, "Master balance", rot_deg=0, label="MASTER BALANCE", manual_ref="14")
P.put("knob_ring", "mixer.booth", G("F2262"), s, "Booth level", rot_deg=1, label="BOOTH LEVEL", manual_ref="15")
s = "xpq"
P.put(
    "knob_gain",
    "fx.xpq_level",
    G("F1845"),
    s,
    "XPQ surround level",
    rot_deg=-6,
    label="LEVEL",
    group_label="XPQ SURROUND",
    manual_ref="16",
)
latch("fx.xpq_on", "F2208", "F2469", s, "XPQ surround on", "XPQ ON", pressed=False, manual_ref="17")
s = "bpm"
for u, ks, sy, be, r1, r2, on, disp, y in (
    ("a", ("F55", "F54", "F52", "F50"), "F51", "F53", "F49", "F48", 4, "F2496", 91.47),
    ("b", ("F47", "F46", "F44", "F42"), "F43", "F45", "F41", "F40", 3, "F2523", 139.68),
):
    for n, k in enumerate(ks, 1):
        led_put("led_red", f"fx.beat_{u}_{n}", k, s, f"Beat lamp {u.upper()} {n}", n == on, label=str(n), group_label=u.upper())
    P.put(
        "display_window", f"fx.bpm_{u}", G(disp), s, f"BPM display {u.upper()}", z_base=low(0.6, 0.2), text="160", manual_ref="18"
    )
    P.place(
        "digit_module",
        f"fx.bpm_{u}_digits",
        ph(289.45, "T_METER", "red field behind the window", 0.4),
        ph(y, "T_TOP", "middle of the window", 0.3),
        low(9.7),
        parent=f"fx.bpm_{u}",
    )
    led_put("led_red", f"fx.sync_{u}_lamp", sy, s, f"Sync lock lamp {u.upper()}", False)
    P.put("round_key", f"fx.sync_{u}", G(r1), s, f"Sync lock {u.upper()}", label="SYNC LOCK", manual_ref="19")
    led_put("led_amber", f"fx.assist_{u}_lamp", be, s, f"Beat assist lamp {u.upper()}", True)
    P.put("round_key", f"fx.assist_{u}", G(r2), s, f"Beat assist {u.upper()}", label="BEAT ASSIST", manual_ref="20")
s = "effects"
latch("mixer.cue_fx", "F2206", "F2468", s, "Effect cue", "FX", group_label="MONITOR CUE", manual_ref="10")
P.put(
    "knob_select",
    "fx.source",
    G("F1786"),
    s,
    "Effect source",
    rot_deg=-45,
    positions=["1", "2", "3", "4", "MIC", "MASTER"],
    label="SOURCE",
    manual_ref="21",
)
P.put("display_window", "fx.display", G("F2550"), s, "Effect display", z_base=low(0.6, 0.2), text="15", manual_ref="22")
P.place(
    "digit_module",
    "fx.display_digits",
    ph(289.45, "T_METER", "red field behind the window", 0.4),
    ph(253.97, "T_TOP", "middle of the window", 0.3),
    low(9.7),
    parent="fx.display",
)
P.put("knob_fx", "fx.select", G("F2413"), s, "Effect select and parameter", label="FX SELECT / PARAMETER", manual_ref="23")
P.put("knob_ring", "fx.level", G("F2224"), s, "Effect level", rot_deg=148, label="LEVEL", manual_ref="24")
P.put("fx_key", "fx.on", G("F2279"), s, "Effect on", label="FX ON", lit=True, manual_ref="25")
s = "monitor"
P.place("slide_well", "mixer.monitor_mode_window", G("F2376").x, G("F2376").y, FACE, parent="plate")
P.place(
    "slide_knob",
    "mixer.monitor_mode_knob",
    ph(28.3, "T_TOP", FLAT, 0.2),
    ph(261.7, "T_TOP", FLAT, 0.2),
    FACE,
    parent="plate",
    note="stands at the left: STEREO",
)
P.control_of(
    ["mixer.monitor_mode_window", "mixer.monitor_mode_knob"],
    "mixer.monitor_mode",
    G("F2376"),
    s,
    "Monitor mode",
    "switch",
    src="Q1",
    tol=0.2,
    w=11.78,
    d=4.88,
    h=2.0,
    style="slide",
    position=0,
    positions=["STEREO", "SPLIT"],
    knob_x=28.3,
    label="MODE",
    group_label="MONITOR",
    manual_ref="26",
)
P.put("knob_ring", "mixer.cue_mix", G("F1926"), s, "Monitor mix", rot_deg=-151, label="MIX", manual_ref="27")
P.put("knob_ring", "mixer.cue_level", G("F1945"), s, "Monitor level", rot_deg=-150, label="LEVEL", manual_ref="28")
P.put("phones_jack", "phones.jack", G("F2379"), s, "Headphones 6.35 mm", label="PHONES", manual_ref="29")
s = "crossfader"
for u, frames, lamps in (
    ("a", ("F2216", "F2218", "F2220"), ("F2461", "F2460", "F2459")),
    ("b", ("F2210", "F2212", "F2214"), ("F2458", "F2457", "F2456")),
):
    for band, k, q in zip(("high", "mid", "low"), frames, lamps):
        latch(
            f"mixer.kill_{band}_{u}",
            k,
            q,
            s,
            f"Kill {band} {u.upper()}",
            band.upper(),
            group_label=f"KILL {u.upper()}",
            manual_ref="30",
        )
P.put(
    "knob_select",
    "mixer.xf_assign_a",
    G("F1801"),
    s,
    "Channel on side A of the crossfader",
    rot_deg=45,
    positions=["1", "2", "3", "4"],
    label="ASSIGN A",
    manual_ref="31",
)
P.put(
    "knob_select",
    "mixer.xf_assign_b",
    G("F1816"),
    s,
    "Channel on side B of the crossfader",
    rot_deg=15,
    positions=["1", "2", "3", "4"],
    label="ASSIGN B",
    manual_ref="31",
)
P.put("knob_curve", "mixer.xf_curve", G("F1831"), s, "Crossfader curve", rot_deg=149, label="CF CURVE", manual_ref="32")
for row, name, first in (("tempo", "TEMPO DIFFERENCE", 2438), ("time", "TIME OFFSET", 2439)):
    for n in range(9):
        led_put(
            "led_red" if n == 4 else "led_amber",
            f"mixer.{row}_{n + 1}",
            f"F{first + 2 * n}",
            s,
            f"{name.capitalize()} lamp {n + 1}",
            False,
            group_label=name,
        )
P.put(
    "xfader_cap",
    "mixer.crossfader",
    (
        ph(149.35, "T_TOP", "place of the cap on the photo from above", 0.4),
        drw(347.95, "Q1", "middle between the crossfader lines", 0.15),
    ),
    s,
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=347.95, x0=112.2, x1=165.2, w=3.2, r=1.6),
    label="A",
    sublabel="B",
    manual_ref="33",
    note="the cap stands across its slot, long side toward the player",
)

# ---- places: rear wall. x as on the top, z above the desk; the wall lies 11.6 mm in front of the rear edge of the plate ----------------------
WALL = dict(face="rear", face_y=11.6)
rx = lambda k: Q[k].x
COLS = [
    ("main", "Main out", "MAIN", "MAIN OUTPUTS"),
    ("booth", "Booth out", "BOOTH", "MAIN OUTPUTS"),
    ("tape", "Tape out", "TAPE", "MAIN OUTPUTS"),
    ("fx_send", "Effect send", "SEND", "FX"),
    ("fx_return", "Effect return", "RETURN", "FX"),
]
COLS += [
    ("ch4_line", "Input 4 line", "LINE", "INPUT 4"),
    ("ch4_phono", "Input 4 phono", "PHONO", "INPUT 4"),
    ("ch3_line", "Input 3 line", "LINE", "INPUT 3"),
    ("ch3_phono", "Input 3 phono", "PHONO", "INPUT 3"),
    ("ch2_cd", "Input 2 CD", "CD", "INPUT 2"),
    ("ch2_phono", "Input 2 phono", "PHONO", "INPUT 2"),
    ("ch1_cd", "Input 1 CD", "CD", "INPUT 1"),
    ("ch1_line", "Input 1 line", "LINE", "INPUT 1"),
]
for i, (id, name, word, group) in enumerate(COLS):
    for side, z, col in (("l", ZL, "white"), ("r", ZR, "red")):
        P.put(
            f"rca_{col}",
            f"io.{id}_{side}",
            (rx(f"rca_{col[0]}{i}"), ph(z, "T_REAR", "rear wall laid flat", 0.2)),
            "rear",
            f"{name}, {'left' if side == 'l' else 'right'}",
            label=word if side == "l" else None,
            side_label=side.upper(),
            group_label=group,
            **WALL,
        )
for i, n in enumerate((4, 3, 2)):
    P.put(
        "ground_nut",
        f"io.ground_{n}",
        (rx(f"gn{i}"), ph(72.7, "T_REAR", "rear wall laid flat", 0.2)),
        "rear",
        f"Ground for the turntable on input {n}",
        **WALL,
    )
    out = n == 3
    P.put(
        "push_key",
        f"io.phono_line_{n}",
        (rx(f"pb{i}"), ph(29.45, "T_REAR", "rear wall laid flat", 0.2)),
        "rear",
        f"Input {n} phono or line",
        label="PHONO",
        sublabel="LINE",
        position=0 if out else 1,
        positions=["PHONO", "LINE"],
        face="rear",
        face_y=11.6 if out else 13.4,
    )
for n in range(7):
    P.place(
        "rear_screw",
        f"case.rear_screw_{n + 1}",
        rx(f"rs{n}"),
        ph(11.6, "T_BACK", "rear wall"),
        ph(50.4, "T_REAR", "rear wall laid flat", 0.2),
        face="rear",
        rot=(n * 41) % 90,
        parent="case",
    )
for n in range(2):
    P.place(
        "rear_screw",
        f"case.usb_screw_{n + 1}",
        rx(f"us{n}"),
        ph(11.6, "T_BACK", "rear wall"),
        ph(41.2, "T_REAR", "rear wall laid flat", 0.2),
        face="rear",
        rot=(20, 5)[n],
        parent="case",
    )
P.put(
    "usb_socket",
    "io.usb",
    (ph(27.55, "T_REAR", "rear wall laid flat", 0.2), ph(44.1, "T_REAR", "rear wall laid flat", 0.2)),
    "rear",
    "USB to the computer",
    label="USB",
    **WALL,
)
P.put(
    "mains_inlet",
    "io.mains",
    (ph(284.5, "T_REAR", "rear wall laid flat", 0.3), ph(30.5, "T_REAR", "rear wall laid flat", 0.3)),
    "rear",
    "Mains inlet with fuse",
    **WALL,
)
P.put(
    "power_rocker",
    "io.power",
    (ph(284.5, "T_REAR", "rear wall laid flat", 0.3), ph(62.45, "T_REAR", "rear wall laid flat", 0.3)),
    "rear",
    "Power switch",
    label="POWER",
    position=1,
    positions=["O", "I"],
    **WALL,
)
P.place(
    "rating_sticker",
    "case.rating_label",
    ph(284.45, "T_REAR", "rear wall laid flat", 0.3),
    ph(11.6, "T_BACK", "rear wall"),
    ph(9.37, "T_REAR", "rear wall laid flat", 0.3),
    face="rear",
    parent="case",
)
P.place(
    "serial_sticker",
    "case.serial_label",
    ph(148.45, "T_REAR", "rear wall laid flat", 0.3),
    ph(11.6, "T_BACK", "rear wall"),
    ph(20.1, "T_REAR", "rear wall laid flat", 0.3),
    face="rear",
    parent="case",
)
P.place(
    "power_cord",
    "box.power_cord",
    est(460, "loose, beside the mixer", 50),
    est(90, "loose, beside the mixer", 50),
    0.0,
    shown=False,
)
P.place(
    "usb_cable",
    "box.usb_cable",
    est(460, "loose, beside the mixer", 50),
    est(260, "loose, beside the mixer", 50),
    0.0,
    shown=False,
)

# ---- printing on the top. Order: fields first, then lines, words and signs. Widths of strokes are read on the real photo from above -----------
import json

bounds = lambda pts, m=0.0: [
    R(min(q[0] for q in pts) - m),
    R(min(q[1] for q in pts) - m),
    R(max(q[0] for q in pts) + m),
    R(max(q[1] for q in pts) + m),
]
F = lambda n: f"F{n}"
for n in (1, 2, 3, 4, 5, 18):
    f = T.F[F(n)]
    P.print(
        "printed_fill",
        [R(f["x0"] - 0.33), R(f["y0"] - 0.33), R(f["x1"] + 0.33), R(f["y1"] + 0.33)],
        "Q1",
        color=PANELC,
        corner_r=1.5,
        note="blue-grey field; the brushing of the plate shines through",
    )
for n in range(6, 18):
    P.print("printed_frame", T[F(n)].rect, "Q1", color=LINEC, line_mm=0.66, corner_r=1.28)
for n in range(19, 35):
    f = T.F[F(n)]
    P.print(
        "printed_line",
        [R(f["x0"] - 0.33), R(f["y0"] - (0.33 if f["w"] < 1 else 0.33)), R(f["x1"] + 0.33), R(f["y1"] + 0.33)],
        "Q1",
        points=[[R(f["x0"]), R(f["y0"])], [R(f["x1"]), R(f["y1"])]],
        color=LINEC,
        line_mm=0.66,
    )
# words: every one measured on the maker's straight picture and met again on the real photo from above within 0.15 mm
for id, f in WT.F.items():
    if id in ("to_a", "to_b"):
        continue
    P.text(f["text"], WT[id], color=WHITE, font="heavy square condensed sans capitals")


def outline(k):
    p = [[R(a), R(b)] for a, b in simplify(T.F[F(k)]["pts"], 0.02)]
    return p if p[0] == p[-1] else p + [p[0]]


def rect_of(k):
    f = T.F[F(k)]
    return [R(f[c]) for c in ("x0", "y0", "x1", "y1")]


for letter, a, b, shape, name in (
    ("A", 98.28, 101.38, 840, "arrow head that points to side A"),
    ("B", 175.58, 178.36, 839, "arrow head that points to side B"),
):
    P.text(letter, [a, 362.01, b, 366.6], "Q1", color=WHITE, font="heavy square condensed sans capitals")
    P.print("printed_icon", rect_of(shape), "Q1", icon=name, outline=outline(shape), color=WHITE)
# dots round the knobs, on a circle each
KNOBS = {i["id"]: (float(i["a"]), float(i["b"])) for i in P.items if i["face"] == "top" and i["part"].startswith("knob_")}
near = lambda x, y: min(KNOBS, key=lambda k: math.hypot(KNOBS[k][0] - x, KNOBS[k][1] - y))
DOTS, TICKS = {}, {}
for f in T.F.values():
    if f["kind"] == "circle" and 1.2 < f["dia"] < 1.33:
        L = DOTS.setdefault(near(f["x"], f["y"]), [])
        if not any(math.hypot(f["x"] - a, f["y"] - b) < 0.5 for a, b in L):
            L.append([R(f["x"]), R(f["y"])])
    elif f["kind"] == "open" and 0.5 < f["w"] < 0.8 and 0.9 < f["h"] < 1.4:
        TICKS.setdefault((near(f["x"], f["y"]), 0.73), []).append([R(v) for q in (f["pts"][0], f["pts"][-1]) for v in q])
    elif f["kind"] == "line" and f["w"] < 0.05 and 1.2 < f["h"] < 1.4:
        TICKS.setdefault((near(f["x"], f["y"]), 0.68), []).append([R(v) for q in (f["pts"][0], f["pts"][-1]) for v in q])
for n in [*range(621, 627), *range(705, 709), *range(1573, 1577)]:
    f = T.F[F(n)]
    TICKS.setdefault((near(f["x"], f["y"]), 0.75), []).append([R(v) for q in (f["pts"][0], f["pts"][-1]) for v in q])
assert sum(map(len, DOTS.values())) == 237 and sum(map(len, TICKS.values())) == 54 + 17 + 14, (
    sum(map(len, DOTS.values())),
    sum(map(len, TICKS.values())),
)
for k, pts in DOTS.items():
    pts.sort(key=lambda q: math.atan2(q[0] - KNOBS[k][0], KNOBS[k][1] - q[1]))
    P.print(
        "printed_dots",
        bounds(pts, 0.72),
        "Q1",
        points=pts,
        dot_mm=1.43,
        centre=[R(v) for v in KNOBS[k]],
        r_mm=R(math.hypot(pts[0][0] - KNOBS[k][0], pts[0][1] - KNOBS[k][1])),
        color=WHITE,
        of=k,
    )
strokes = lambda L, wide, src="Q1", color=WHITE, **kw: P.print(
    "printed_lines",
    bounds([q for a, b, c, d in L for q in ((a, b), (c, d))], wide / 2),
    src,
    points=L,
    line_mm=wide,
    color=color,
    **kw,
)
for (k, wide), L in TICKS.items():
    strokes(L, wide, of=k)
seg = lambda n: [R(v) for q in (T.F[F(n)]["pts"][0], T.F[F(n)]["pts"][-1]) for v in q]
strokes([seg(n) for n in range(529, 569)], 0.57, name="marks of the two master meters")
for g in range(5):  # fader lines: first and last thick, the nine between thin
    L = [T.F[F(n)] for n in range(856 + 22 * g, 878 + 22 * g)]
    who = f"mixer.channel_fader_{g + 1}" if g < 4 else "mixer.master_fader"
    for thick, wide in ((True, 0.78), (False, 0.48)):
        strokes([[R(f["x0"]), R(f["y"]), R(f["x1"]), R(f["y"])] for f in L if (f["h"] > 0.4) == thick], wide, of=who)
L = [seg(n) for n in range(1585, 1607)]
bold = [q for q in L if min(abs(q[0] - x) for x in (160.805, 138.33, 115.85)) < 0.1]
strokes(bold, 0.73, of="mixer.crossfader"), strokes([q for q in L if q not in bold], 0.49, of="mixer.crossfader")
for n, who in ((1072, "fx.sync_a"), (1027, "fx.assist_a"), (1029, "fx.sync_b"), (1028, "fx.assist_b")):
    pts = [[R(a), R(b)] for a, b in simplify(T.F[F(n)]["pts"], 0.03)]
    P.print(
        "printed_path",
        bounds(pts, 0.3),
        "Q1",
        points=pts,
        line_mm=0.6,
        color=WHITE,
        of=who,
        name="bracket from lamp and key to the words",
    )
# sign between SCROLL and HOLD TO: a knob between two strokes
strokes([seg(1069), seg(1068)], 0.6, name="strokes of the scroll sign")
P.print(
    "printed_arc",
    [287.72, 263.6, 291.32, 267.2],
    "T_TOP",
    centre=[289.52, 265.4],
    r_outer=1.8,
    arcs=[dict(a0=0, a1=360, w0=0.6, w1=0.6)],
    color=WHITE,
    name="ring of the scroll sign",
)
P.print(
    "printed_dots",
    [288.8, 264.68, 290.24, 266.12],
    "Q1",
    points=[[289.52, 265.4]],
    dot_mm=1.4,
    color=WHITE,
    name="middle of the scroll sign",
)
SIGNS = json.load(open(f"{P.raw}/work/signs.json"))  # outlines traced on the real photos
polys = lambda k, hole=False: [q["pts"] for q in SIGNS[k]["polys"] if q["hole"] == hole]
P.print(
    "printed_icon",
    bounds(polys("phones")[0]),
    "T_TOP",
    icon="headphones",
    outline=polys("phones")[0],
    color=WHITE,
    of="phones.jack",
)
ring, *_ = [q for q in polys("curve") if len(q) == 88]
P.print(
    "printed_icon",
    bounds(ring),
    "T_TOP",
    icon="ring round the CF CURVE knob, open toward the player",
    outline=ring,
    color=WHITE,
    of="mixer.xf_curve",
)
for n, what in ((30, "steep curve"), (32, "flat curve")):
    q, *_ = [q for q in polys("curve") if len(q) == n]
    P.print(
        "printed_icon",
        bounds(q),
        "T_TOP",
        icon=f"sign of the crossfader curve: {what}",
        outline=q,
        color=WHITE,
        of="mixer.xf_curve",
    )
# the sign USB INTERFACE left of the crossfader
P.print(
    "printed_frame",
    [88.92, 327.42, 110.18, 332.38],
    "T_TOP",
    color=WHITE,
    line_mm=0.65,
    corner_r=1.1,
    name="frame of the sign USB INTERFACE",
)
P.print("printed_fill", [98.2, 327.4, 110.2, 330.5], "T_TOP", color=WHITE, corner_r=0.4, name="white field of the sign")
P.text("USB", [99.2, 328.1, 108.5, 329.7], "T_TOP", color=PLATEC, font="wide square sans capitals")
P.text("INTERFACE", [99.6, 330.7, 108.3, 332.0], "T_TOP", color=WHITE, font="wide square sans capitals")
P.print("printed_line", [97.9, 327.4, 98.4, 332.4], "Q1", points=[[98.16, 327.53], [98.16, 332.44]], line_mm=0.5, color=WHITE)
P.brand([89.6, 328.25, 97.34, 331.73], "T_TOP", "sign of the USB group (trident), white")
P.brand([9.3, 6.2, 50.8, 15.0], "T_TOP", "maker's wordmark, white")
P.brand([227.5, 28.3, 265.3, 58.7], "T_TOP", "maker's triangle with the ear and the wordmark below it, white")
P.brand([162.4, 326.6, 187.3, 332.7], "T_TOP", "infinium technologies sign (partner logo), white")
P.brand(
    [265.07, 7.4, 310.1, 13.0],
    "T_TOP",
    "model name in the maker's lettering, one line: DJX900 in solid white letters 5.5 mm high, USB only outlined (stroke 0.5)",
)


# lit segments of the three displays, behind the window
def digit(c, x, y):
    """filled segments of one 7-segment figure 4.9 x 7.9 mm, stroke 0.9, leaning 11 degrees"""
    lean, w, h, t = math.tan(math.radians(11)), 4.0, 7.9, 0.9
    X, Y, g = w / 2 - t / 2, h / 2 - t / 2, 0.12
    flat_ = lambda yy: [
        [-X + g, yy],
        [-X + g + t / 2, yy - t / 2],
        [X - g - t / 2, yy - t / 2],
        [X - g, yy],
        [X - g - t / 2, yy + t / 2],
        [-X + g + t / 2, yy + t / 2],
    ]
    up = lambda xx, a, b: [
        [xx, a + g],
        [xx + t / 2, a + g + t / 2],
        [xx + t / 2, b - g - t / 2],
        [xx, b - g],
        [xx - t / 2, b - g - t / 2],
        [xx - t / 2, a + g + t / 2],
    ]
    seg = dict(a=flat_(-Y), g=flat_(0), d=flat_(Y), f=up(-X, -Y, 0), b=up(X, -Y, 0), e=up(-X, 0, Y), c=up(X, 0, Y))
    on = {"0": "abcdef", "1": "bc", "5": "acdfg", "6": "acdefg", " ": ""}[c]
    return [[[R(x + a - b * lean), R(y + b)] for a, b in seg[k]] for k in seg if k in on]


for word, y, who in (("160", 91.47, "fx.bpm_a"), ("160", 139.68, "fx.bpm_b"), (" 15", 253.97, "fx.display")):
    L = [q for i, c in enumerate(word) for q in digit(c, 289.45 + (i - 1) * 7.6, y)]
    P.print(
        "printed_icon",
        bounds([p for q in L for p in q]),
        "T_METER",
        icon=f"lit segments of the display: {word.strip()}",
        outlines=L,
        color="#ff6a2e",
        level=-3.62,
        of=who,
    )

# ---- printing on the rear wall: rect = [x0, z0, x1, z1], x as on the top, z above the desk ---------------------------------------------------
RW, BLK = "#e3ebef", "#101113"
wall = lambda kind, rect, src="T_REAR", color=RW, **kw: P.print(kind, rect, src, face="rear", color=color, **kw)
rwords = lambda text, rect, src="T_REAR", color=RW, **kw: P.text(text, rect, src, face="rear", color=color, **kw)
rframe = lambda x0, z0, x1, z1, line, r=1.2, **kw: wall(
    "printed_frame", [R(x0 + line / 2), R(z0 + line / 2), R(x1 - line / 2), R(z1 - line / 2)], line_mm=line, corner_r=r, **kw
)
corners = lambda x0, z0, x1, z1, arm, line, **kw: [
    wall(
        "printed_path",
        bounds([(x + sx * arm, z), (x, z + sz * arm)], line / 2),
        points=[[R(x + sx * arm), z], [x, z], [x, R(z + sz * arm)]],
        line_mm=line,
        **kw,
    )
    for x, sx in ((x0, 1), (x1, -1))
    for z, sz in ((z0, 1), (z1, -1))
]
for z0, z1, what in ((55.5, 59.4, "white band behind the white sockets"), (41.5, 45.4, "white band behind the red sockets")):
    wall("printed_fill", [45.9, z0, 264.6, z1], corner_r=1.0, name=what)
for x in (265.89, 217.18, 182.91, 148.65, 114.39, 80.15, 45.88):
    wall("printed_line", [R(x - 0.28), 26.7, R(x + 0.28), 68.4], points=[[x, 26.7], [x, 68.4]], line_mm=0.55)
wall("printed_line", [8.8, 25.8, 9.36, 68.4], points=[[9.08, 25.8], [9.08, 68.4]], line_mm=0.55)
for x in RX:
    wall(
        "printed_line",
        [R(x - 0.28), 49.2, R(x + 0.28), 51.9],
        points=[[x, 49.2], [x, 51.9]],
        line_mm=0.55,
        name="short line between white and red socket",
    )
for n in range(14):
    q = Q[f"lb{n}"]
    box = [R(q.x0), R(q.y0), R(q.x1), R(q.y1)]
    if n < 5:
        wall("printed_fill", box, corner_r=1.0)
    else:
        rframe(*box, 0.4, 1.0)
    f = WR.F[f"box_{n}"]
    rwords(f["text"], WR[f"box_{n}"], color=BLK if n < 5 else RW, font="heavy square condensed sans capitals")
for id, f in WR.F.items():
    if id == "power" or id.startswith(("group_", "phono_", "line_")):
        rwords(f["text"], WR[id], font="heavy square condensed sans capitals")
    elif id.startswith(("L_", "R_")):
        rwords(f["text"], WR[id], color=BLK, font="heavy square condensed sans capitals")
    elif id.startswith("rule_"):
        wall("printed_line", WR[id].rect, "REAR")
    elif id.startswith(("up_", "down_")):
        a, b, c, d = WR[id].rect
        m = R((a + c) / 2)
        wall(
            "printed_icon",
            [a, b, c, d],
            "REAR",
            icon="small arrow " + ("up: key out" if id[0] == "u" else "down: key in"),
            outline=[[a, b], [c, b], [m, d], [a, b]] if id[0] == "u" else [[a, d], [c, d], [m, b], [a, d]],
        )
    elif id.startswith("earth_"):
        a, b, c, d = WR[id].rect
        m = R((a + c) / 2)
        wall(
            "printed_lines",
            [a, b, c, d],
            "REAR",
            points=[
                [m, d, m, R(b + 1.5)],
                [a, R(b + 1.5), c, R(b + 1.5)],
                [R(m - 1.87), R(b + 0.8), R(m + 1.87), R(b + 0.8)],
                [R(m - 0.95), R(b + 0.16), R(m + 0.95), R(b + 0.16)],
            ],
            line_mm=0.33,
            name="earth sign",
        )
rwords("PRO", [211.0, 77.4, 234.1, 83.6], font="heavy wide square sans capitals"), rwords(
    "MIXER", [163.4, 77.4, 201.3, 83.6], font="heavy wide square sans capitals"
)
P.brand(
    [87.2, 77.4, 153.6, 83.6],
    "T_REAR",
    "model name in the maker's lettering: DJX900 solid, USB only outlined (stroke 0.36)",
    face="rear",
)
# label fields along the lower edge
rframe(221.73, 7.52, 264.23, 25.99, 0.43)
wall("printed_fill", [173.41, 7.68, 220.42, 25.78], corner_r=1.2, name="white field of the warning")
rframe(124.84, 7.69, 171.88, 25.77, 0.41, 0.3), wall(
    "printed_line", [124.84, 14.5, 171.88, 14.9], points=[[124.84, 14.7], [171.88, 14.7]], line_mm=0.41
)
rframe(80.31, 7.55, 123.49, 25.97, 0.42)
rframe(39.21, 7.57, 79.15, 25.97, 0.38), wall(
    "printed_fill", [39.3, 7.6, 79.1, 17.31], corner_r=1.1, name="white lower half of the warning in Chinese"
)
rframe(10.68, 7.63, 38.04, 19.18, 0.38), rframe(8.85, 69.58, 55.82, 79.18, 0.38), rframe(
    22.2, 21.08, 36.32, 24.73, 0.24, 0.1
), rframe(10.65, 27.88, 19.36, 36.55, 0.25, 0.1)
corners(40.8, 17.83, 78.4, 22.56, 1.5, 0.28, name="corner mark of an empty field"), corners(
    20.59, 20.1, 37.96, 32.41, 1.54, 0.28, name="corner mark round the approval signs"
)
DARK = ("k", "z2", "z3", "z4", "s", "code")
for id, f in WQ.F.items():
    if f["text"] and re.fullmatch(r"[cknifs]\d|date|z[234]|code", id):
        rwords(
            "S/N" if id == "code" else f["text"],
            WQ[id],
            color=BLK if id.startswith(DARK) else RW,
            font="plain sans" if id[0] in "if" else "heavy square condensed sans",
        )
for text, x0, x1 in (
    ("型", 75.75, 77.74),
    ("号:", 70.78, 73.48),
    ("DJX900USB", 57.24, 69.5),
    ("DJ", 53.64, 55.48),
    ("调音台", 47.29, 52.45),
):
    rwords(text, [x0, 23.2, x1, 25.12], font="plain sans")
rwords("N11999", [22.8, 21.87, 32.1, 24.03], font="plain sans")
a, b, c, d = WQ["bars"].rect
bars, x = [], a
for n, wide in enumerate((0.3, 0.5, 0.2, 0.3, 0.6, 0.2, 0.4, 0.3, 0.2, 0.5) * 9):  # an invented pattern: no real number behind it
    if x + wide > c:
        break
    if n % 2 == 0:
        bars.append([R(x + wide / 2), b, R(x + wide / 2), d, wide])
    x += wide
for wide in sorted({q[4] for q in bars}):
    wall(
        "printed_lines",
        [a, b, c, d],
        points=[q[:4] for q in bars if q[4] == wide],
        line_mm=wide,
        color=BLK,
        name="bar code: plain bars, no real number",
    )
for k, what in (
    ("tri_shock_1", "warning triangle with a flash"),
    ("tri_warn_1", "warning triangle with an exclamation mark"),
    ("tri_shock_2", "warning triangle with a flash"),
    ("tri_warn_2", "warning triangle with an exclamation mark"),
):
    wall("printed_icon", bounds(polys(k)[0]), icon=what, outline=polys(k)[0], color=BLK)
    wall(
        "printed_icon", bounds([p for q in polys(k, True) for p in q]), icon="white sign in the triangle", outlines=polys(k, True)
    )
for rect, what in (
    ([102.1, 20.9, 122.2, 25.1], "maker's wordmark"),
    ([23.5, 51.5, 31.4, 55.2], "sign of the USB group (trident)"),
    ([281.8, 72.5, 287.0, 79.4], "approval sign: crossed-out bin"),
    ([25.4, 25.9, 33.1, 31.5], "approval sign: CE"),
    ([32.6, 21.6, 35.8, 24.4], "approval sign: C-tick, left of the number"),
    ([10.9, 28.1, 19.1, 36.3], "approval sign: PSE in a circle with two small lines of Japanese below it"),
    ([10.67, 19.95, 19.83, 26.45], "approval sign: FCC"),
):
    P.brand(rect, "T_REAR", what + ", white", face="rear")

# ---- proof and words ---------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("T_TOP", "work/flat.json", note="real unit from straight above")
for k, src in (
    ("hero", "TOPFRONT"),
    ("left", "LEFT"),
    ("right", "RIGHT"),
    ("real-front", "T_FRONT"),
    ("real-back", "T_BACK"),
    ("real-left", "T_ANGLE1"),
    ("real-right", "T_ANGLE2"),
):
    P.camera_file(src, f"work/cam-{k}.json")
P.gaps = [
    "front: no straight picture of the front wall was found. It is seen whole on T_FRONT, T_ANGLE1, T_ANGLE2 and TOPFRONT: a plain wall with one upright joint near each end, no print and no controls.",
    "left and right: no straight picture of an end wall was found. Both ends are seen whole at an angle (T_ANGLE1, LEFT; T_ANGLE2, RIGHT, B_SIDE) and were laid flat with the solved cameras: plain, four spot weld marks each, no print, no screws, no lock slot.",
    "inside: no picture of an open unit was found; looked for pictures on Reverb, eBay, Marktplaats, Audiofanzine, djworx and in the maker's service pages. The piece inner_board only stands for the darkness behind the openings.",
    "spare parts: no shop lists single pieces of this unit. CFM-1 and CFM-2 are the faders of the sister mixers DJX700 and VMX; they show the kind of lever, not proven for this unit.",
    "the date code field on the rear is empty on the photo of the current unit; a used unit carries a stamped four-digit code there.",
]
P.brief = dict(
    summary="A flat black steel box under a wider brushed plate: four channel strips and a master strip, 18 fluted knobs with a white ring, 6 grey and 6 slim black knobs, 14 framed latching keys, 6 LED bars, 3 red displays, 5 faders and a crossfader, a big lit FX ON key; 26 phono sockets behind.",
    start_from="plain box with a plate that stands over it on all sides; every knob is a turned body with 11 round grooves and a white rib.",
    new_shapes=["knob_ring", "knob_gain", "key_frame", "fx_key", "meter_bar", "ground_nut"],
)
P.play = []
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(0 if P.write(out) else 1)
