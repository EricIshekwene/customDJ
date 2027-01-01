"""Behringer PRO MIXER DDM4000 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("behringer-ddm4000", raw=os.environ.get("RAW", "/home/user/raw/behringer-ddm4000"), kit=KIT)
QSG, MAN = "manual/QSG_BE_0701-AAK_DDM4000_WW.pdf", "manual/35-4395.pdf"
P.source("Q7", QSG, page=7, title="Quick start guide, controls: top view drawing", tag="drw", tol=0.15)
P.source("Q8", QSG, page=8, title="Quick start guide, controls: rear view drawing")
P.source("QS", QSG, title="Quick start guide of 2023, specifications: approx. 110 x 320 x 392 mm, 5.6 kg, 20 W")
P.source("M6", MAN, page=6, title="User manual, page 6: rear view drawing with every label", tag="drw", tol=0.25)
P.source("MS", MAN, title="User manual, specifications: LCD of 320 x 40 px, sockets, fuse, size and weight")
E = "photo/empowertribe_Image_BE_0701-AAK_DDM4000_"
P.source("TOP", E + "Top_XL.png", title="Maker render, straight from above, 2000 px")
P.source("TOPFRONT", E + "Top-Front_XL.png", title="Maker render, high front view, 2000 px")
P.source("LEFT", E + "Left_XL.png", title="Maker render, three-quarter view, 2000 px")
P.source("RIGHT", E + "Right_XL.png", title="Maker render, three-quarter view, 2000 px")
P.source("REAR", E + "Rear_XL.png", title="Maker render, straight from behind, 2000 px")
b = lambda key, name, title: P.source(
    key, f"photo/bonedo_{name}_Behringer_DDM4000.jpg", title="Review photo (bonedo, first unit): " + title
)
b("B_BACK", "Backpanel", "rear and top from behind, 2556 px")
b("B_XF1", "Crossfadersektion1", "front left corner close up, 2951 px")
b("B_XF2", "Crossfadersektion2", "front right corner close up, 2692 px")
b("B_EQ", "EQ_Sektionen", "gain and EQ knobs, meters and keys, 2468 px")
b("B_FXBANK", "Effektbank", "effect section and display")
b("B_FXKNOB", "Effektregler", "effect knobs, encoder and keys close up, 1952 px")
b("B_FRONT", "Frontshot", "whole top from the front")
b("B_KILL", "Killbuttons", "EQ knobs, program keys and printed scales close up, 2640 px")
b("B_BOX", "Lieferumfang", "everything in the carton")
b("B_MIC", "Mikrofon-in", "rear right corner and end wall close up, 1988 px")
named = lambda n: next(r["file"] for r in P.saved if n in r["file"])
c = lambda key, name, title: P.source(
    key, named("co_" + name), title="Used unit (shop photo, audiotrader, current print): " + title
)
c("U_WHOLE", "263fe7f6", "whole top")
c("U_FRONT", "00faf2db", "front wall and lower half of the top")
c("U_FL", "732618d9", "front left part of the top")
c("U_FR", "2adb3b92", "front right part of the top")
c("U_L", "baa01713", "left part of the top")
c("U_R", "daf5d3ce", "right part of the top")
c("U_RL", "7407e07b", "rear left part of the top")
c("U_RM", "9967b074", "rear middle part of the top")
c("U_RR", "087366dc", "rear right part of the top")
c("U_BACK", "a42bc490", "whole rear and top from behind")
c("U_BACK2", "2f0be84a", "middle of the rear close up")
c("U_BACK3", "6aca5bc2", "mains side of the rear close up")
c("U_BACK4", "fe4153ef", "socket side of the rear close up")
c("U_ENDL", "cb7acf63", "left end wall")
c("U_ENDR", "c3696ddd", "right end wall")
m = lambda key, name, title: P.source(key, named("marktplaats_" + name), title="Used unit (listing photo, Marktplaats): " + title)
m("K_BOTTOM", "05102539", "whole underside with rating label")
m("K_BOTTOM2", "e2dee682", "whole underside of a second unit, straight")
m("K_REAR", "d351328a", "rear wall straight on (serial number of 2022)")
m("K_REAR2", "61140cb1", "rear wall of another unit")
m("K_EARS", "b41c4597", "rack ears and mains cord")
m("K_TOP", "c5c63f7d", "whole top from above")
m("K_TOP2", "46c00261", "top from above")
T, S, S2 = P.drawing("work/top.json", "Q7"), P.drawing("work/snap-top.json", "TOP"), P.drawing("work/snap2.json", "TOP")
S.tag = S2.tag = "photo"
S.tol = S2.tol = 0.2
R = lambda v, n=2: round(float(v), n)
W_ = json.load(open(f"{P.raw}/work/w-top.json"))  # words of the top view drawing: boxes in mm
WR = json.load(
    open(f"{P.raw}/work/w-rear.json")
)  # words of the rear view drawing: x as on the top, z above the lower edge of the wall
WHITE, FIELD, PLATEC, KNOBC, GREYC, KEYW = "#d3d7da", "#4b525b", "#232425", "#17181a", "#aca8a2", "#e3e4e6"
HH = json.load(open(f"{P.raw}/work/heights.json"))  # heights read with the solved cameras: name -> [mm, tolerance, source, how]
hh = lambda k, off=0.0: (photo if HH[k][2] else lambda v, s, how, t: est(v, how, t))(
    R(HH[k][0] + off), HH[k][2], HH[k][3], HH[k][1]
)
hv = lambda k: float(HH[k][0])

# ---- body ----------------------------------------------------------------------------------------------------------------
# x right, y toward the player from the rear left corner of the top plate, z up from the desk
W, D = pub(320, "QS"), T["F0"].h
FOOT, H, PT, CY0, CY1 = hh("foot"), hh("plate"), hh("plate_t"), hh("rear_y"), hh("front_y")
CX0, CX1 = photo(4.0, "REAR", "left end of the case; plate and wall on the straight rear picture", 0.25), photo(
    316.0, "REAR", "right end of the case", 0.25
)
CW, CD, CH = CX1 - CX0, CY1 - CY0, H - PT - FOOT
F_, H_, RY, FY, PT_ = float(FOOT), float(H), float(CY0), float(CY1), float(PT)
CMX, CMY = 160.0, R((RY + FY) / 2)
FEET = HH["feet"][0]
P.identity = dict(
    brand="Behringer",
    model="DDM4000",
    maker="Behringer (Music Tribe)",
    category="mixer",
    decks=4,
    mixer_channels=5,
    year_released=pub(2007, "MS", "date of the first manual"),
    status="current",
    colours=["black sparkling powder coat with blue-grey fields"],
    naming='Show as "in the style of a digital 5-channel DJ mixer"; never as the maker\'s product.',
    versions="The packet describes the current unit (maker pictures, Marktplaats unit of 2022, audiotrader unit). The first units (bonedo review) carry the old wordmark, the old triangle and the words BEHRINGER DIGITAL DJ MIXER on the rear, and a mains inlet with the fuse drawer above the socket.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(5.5, "Q7", "F0", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(392, "QS"),
        height_mm=pub(110, "QS", "desk to the top of the knobs"),
        weight_kg=pub(5.6, "QS", "the manual of 2007 says 4.2 kg"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + hh("knob"),
        plate_thickness_mm=PT,
        case_width_mm=CW,
        case_depth_mm=CD,
        case_height_mm=CH,
        plate_overhang_rear_mm=CY0,
        plate_overhang_front_mm=D - CY1,
        plate_overhang_sides_mm=CX0,
    ),
    feet=dict(count=4, square_mm=13, centres_mm=[list(p) for p in FEET], note="square rubber feet that taper to the desk"),
    engine=dict(
        body_color="#19191b",
        face_color="#19191b",
        top_color=PLATEC,
        legend_color=WHITE,
        legend_dim_color=FIELD,
        top_roughness=0.35,
        top_metalness=0.25,
        wall_y=dict(rear=RY, front=FY),
    ),
    modules=[
        dict(id=n, x=x)
        for n, x in (
            ("mic", [11.1, 58.8]),
            ("ch1", [58.8, 106.4]),
            ("ch2", [106.4, 154.0]),
            ("ch3", [154.0, 201.7]),
            ("ch4", [201.7, 249.3]),
            ("master", [249.3, 309.1]),
        )
    ],
)
P.materials = [
    dict(
        part="top plate",
        material="sheet steel (not stated)",
        finish="black powder coat, finely grained, with sparkling flakes; semi gloss",
        color=PLATEC,
        src="B_XF1",
    ),
    dict(part="fields on the plate", material="screen print", finish="smooth blue-grey", color=FIELD, src="B_FXKNOB"),
    dict(part="case", material="folded sheet metal", finish="black, smooth satin powder coat", color="#19191b", src="B_MIC"),
    dict(part="white keys", material="translucent plastic", finish="glossy milk white, lit from below", color=KEYW, src="B_KILL"),
    dict(
        part="knobs",
        material="rubber coated plastic",
        finish="matt black (grey for the gains), white pointer",
        color=KNOBC,
        src="B_KILL",
    ),
]
P.specs = dict(
    power="mains, IEC inlet, 100-240 V~ 50/60 Hz, 20 W, fuse T 1 A H 250 V",
    channels="4 stereo + 2 microphones",
    faders="4 channel faders, 1 crossfader",
    display="LCD 320 x 40 px",
    digital="S/PDIF out (phono), MIDI in, out, thru",
    weight_kg=5.6,
)
P.io = [
    dict(panel="rear", what="phono (RCA) sockets, 11 pairs: LINE and PHONO for inputs 4 to 1, main OUT A, OUT B, TAPE", count=22),
    dict(panel="rear", what="S/PDIF phono socket, gold", count=1),
    dict(panel="rear", what="XLR female, microphones 1 and 2", count=2),
    dict(panel="rear", what="XLR male, OUT A left, right and subwoofer", count=3),
    dict(panel="rear", what="MIDI sockets, 5-pin DIN: out, thru, in", count=3),
    dict(panel="rear", what="ground nut for a turntable", count=2),
    dict(panel="rear", what="mains inlet IEC C14 with fuse drawer", count=1),
    dict(panel="top", what="headphones, 6.35 mm stereo jack", count=1),
]
P.check("depth of the top plate: drawing scaled by its width", D, 392, "QS", 0.5)
P.check("depth of the plate on the maker picture from above, scaled by its width", 391.15, 392, "QS", 0.5)
P.check("overall height: solved pictures", R(H_ + hv("knob")), 110, "QS", 1.5)
P.check("XLR screw pattern on the rear drawing, width", 18.9, 19.0, "M6", 1.5)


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


circ = lambda x, y, r, n=32: [
    [R(x + r * math.cos(2 * math.pi * k / n), 3), R(y + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
]
rib = lambda pts, w, colour: dict(pts=pts, d=w, turn=90, colour=colour)


def rrect(w, d, r, x=0.0, y=0.0, n=6):
    """outline of a rounded rectangle round (x, y)"""
    return [
        [
            R(x + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)), 3),
            R(y + sy * (d / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n)), 3),
        ]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


# ---- chassis pieces ------------------------------------------------------------------------------------------------------
# rear wall: x as on the top, z above the lower edge of the wall (add FOOT for the height above the desk); read on the rear drawing at 312 mm wall width
RX = [244.1, 230.0, 203.3, 189.2, 162.6, 148.5, 122.1, 108.0]
ZL, ZR = 57.7, 43.7
MX = [136.0, 121.9, 108.2]
MZL, MZR = 24.8, 10.8
XF = [(61.3, 50.6), (31.8, 50.6)]
XM = [(223.1, 17.8), (196.2, 17.8), (169.1, 17.8)]
MIDI = [(70.0, 17.5), (48.6, 17.5), (27.2, 17.5)]
WID, DEP, HIG = float(CW), FY - RY, H_ - PT_ - F_
back = lambda x, z: [R(x - CMX), R(-DEP / 2 + 3), R(z)]
wallcut = lambda x, z, dia: dict(cyl=[dia, 8], at=back(x, z), axis=[0, -1, 0], cut=True)
wallbox = lambda x, z, w, d: dict(box=[w, d, 8], at=back(x, z), axis=[0, -1, 0], cut=True)
well = lambda x, y, w, d, r, run, deep: dict(
    inset=[[-0.02, -0.1], [0, 0], [run, deep]], w=w, d=d, r=r, at=[R(x - CMX), R(y - CMY), 0], cut=True
)
pan = lambda x, y, w, d, r: dict(inset=[[0, 0.6], [0, 3.2]], w=R(w + 0.4), d=R(d + 0.4), r=r, at=[R(x - CMX), R(y - CMY), 0])
U = HH["under"][0]  # what the floor carries, read on both photos of the underside
case = [
    dict(inset=[[0.8, 0], [0.23, 0.23], [0, 0.8], [0, HIG]], w=WID, d=DEP, r=0.9),
    dict(box=[WID - 2.4, DEP - 2.4, 100], at=[0, 0, 1.2], r=0.4, cut=True),
]
case += [pan(*w[:4], w[2] / 2 - 0.1) for w in U["wells"]] + [
    dict(cyl=[U["dimple"][2] + 0.5, 3.2], at=[R(U["dimple"][0] - CMX), R(U["dimple"][1] - CMY), 0])
]
case += [well(*w[:4], w[2] / 2 - 0.2, 3.0, 2.0) for w in U["wells"]]
case += [
    dict(
        rz=[
            [0, -0.1],
            [R(U["dimple"][2] / 2), -0.1],
            [R(U["dimple"][2] / 2), 0],
            [R(U["dimple"][2] / 2 - 1.2), 1.0],
            [6.0, 2.0],
            [0, 2.0],
        ],
        at=[R(U["dimple"][0] - CMX), R(U["dimple"][1] - CMY), 0],
        cut=True,
    )
]
case += [dict(box=[s[2], s[3], 6], at=[R(s[0] - CMX), R(s[1] - CMY), -1], cut=True) for s in U["slits"]]
case += (
    [wallcut(x, z, 11.0) for x in RX for z in (ZL, ZR)]
    + [wallcut(x, z, 11.0) for x in MX for z in (MZL, MZR)]
    + [wallcut(92.7, 15.1, 11.0)]
)
case += (
    [wallcut(x, z, 21.5) for x, z in XF + XM]
    + [wallcut(x, z, 16.8) for x, z in MIDI]
    + [wallbox(x, 57.5, 9.6, 5.7) for x in (217.4, 176.9, 136.4, 95.7)]
    + [wallbox(292.6, 25.7, 27, 30), wallbox(292.8, 60.4, 19.4, 13.0)]
)
for side, sx in (("left", -1), ("right", 1)):
    case += [
        dict(cyl=[d, 6], at=[R(sx * (WID / 2 - 3)), R(y - CMY), R(z - F_)], axis=[sx, 0, 0], cut=True)
        for y, z, d in HH["end_holes"][0][side]
    ]
P.part(
    "case",
    "Case: folded sheet with rear, front, ends and floor",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    look=dict(type="chassis"),
    dims=dict(
        sheet=est(1.2, "usual steel sheet of a mixer this size", 0.3),
        bend_r=est(0.8, "soft lower edges on the photos, not measured", 0.4),
        phono_hole_dia=photo(11.0, "K_REAR", "dark ring round the phono sockets", 0.4),
        slit_w=photo(U["slits"][0][2], "K_BOTTOM2", "four small slits in the floor", 0.6),
        slit_l=photo(U["slits"][0][3], "K_BOTTOM2", "same", 0.8),
        well_w=photo(U["wells"][0][2], "K_BOTTOM2", "two long recesses in the floor", 1),
        well_l=photo(U["wells"][0][3], "K_BOTTOM2", "same", 1),
        well_depth=est(2.0, "pressed into the sheet; the shadow shows the way but not the depth", 0.8),
        dimple_dia=photo(U["dimple"][2], "K_BOTTOM", "round dimple with the bright screw", 1),
        end_hole_dia=photo(3.4, "U_ENDR", "small round holes in the end walls", 0.6),
    ),
    profile=dict(
        what="open box of sheet with socket holes in the rear wall, pressed recesses and slits in the floor; heights from the lower face of the floor",
        c="photo",
        src="K_REAR",
        tol=0.4,
        solids=case,
    ),
    material="sheet metal, painted",
    colour="#19191b",
    finish="black, smooth satin coat",
    detail=[
        f"The plate stands over the case on all sides: {RY:.1f} mm at the rear, {float(D) - FY:.1f} mm at the front, 4.0 mm at the ends.",
        "Rear, front, ends and floor carry the same smooth satin coat; the plate has a coarser sparkling one.",
        "The floor is one piece with the walls: two long recesses with two black screws each near the front, a round dimple with a bright screw near the mains inlet, four small slits.",
        "Something light grey is seen through the slits (a clip or a pin inside).",
        "The front wall carries no print, no controls and no screws.",
        "Small round holes in each end wall take the screws of the rack ears that come in the box.",
    ],
    refs=[
        ("K_REAR", "rear wall straight on"),
        ("K_BOTTOM", "floor with recesses, slits and label"),
        ("U_FRONT", "front wall"),
        ("B_MIC", "rear right corner and end wall"),
        ("U_ENDL", "left end wall"),
    ],
    build=[
        "Box with soft bends, open on top.",
        "Cut the holes of the sockets into the rear wall.",
        "Press the two long recesses and the dimple into the floor, cut the four slits.",
        "Drill the holes of the rack ears into the ends.",
    ],
    unknown=[
        "sheet thickness",
        "depth of the recesses in the floor",
        "what the slits are for",
        "inside: boards and wiring, no open unit was found",
    ],
)
P.part(
    "face_plate",
    "Face plate (top cover)",
    "plate",
    dict(w=W, d=D, h=PT),
    look=dict(type="plate"),
    dims=dict(corner_r=drw(5.5, "Q7", "F0", 0.3), overhang_rear=CY0, overhang_front=D - CY1, overhang_side=CX0),
    material="sheet steel (not stated)",
    colour=PLATEC,
    finish="black powder coat, finely grained like orange peel, with small silvery flakes; semi gloss. Screen print in light grey, fields in smooth blue-grey",
    detail=[
        "In side light the coat sparkles and looks brown-black; straight on it is black.",
        "The edge of the plate is coated as well and a little rounded, about 0.4 mm.",
        "The printed fields are smoother than the coat round them.",
    ],
    refs=[
        ("Q7", "outline and every opening, true to scale"),
        ("B_XF1", "coat and corner close up"),
        ("B_XF2", "front right corner close up"),
        ("U_WHOLE", "whole plate of a used unit"),
    ],
    build=[
        "Flat plate with 5.5 mm corners.",
        "Cut one opening for each control.",
        "Fine bump and a flake layer.",
        "Print as one layer.",
    ],
    unknown=["steel or aluminium"],
)
P.part(
    "xf_plate",
    "Crossfader plate (a small cover of its own)",
    "plate",
    dict(w=photo(99.8, "U_FL", "outer edge, three real photos laid flat", 0.4), d=photo(25.1, "U_FL", "outer edge", 0.3), h=PT),
    look=dict(type="plate"),
    dims=dict(
        opening_w=photo(100.6, "U_FL", "dark joint round the plate", 0.4),
        opening_d=photo(25.9, "U_FL", "same", 0.4),
        opening_corner_r=photo(0.5, "B_XF1", "nearly sharp corners", 0.3),
        corner_r=est(0.4, "nearly sharp corners", 0.3),
        joint_w=photo(0.4, "B_XF1", "dark joint", 0.15),
        slot_w=photo(3.2, "TOP", "slot", 0.15),
        slot_l=photo(56.3, "TOP", "slot", 0.2),
    ),
    profile=dict(
        what="separate plate level with the face plate, with the slot of the crossfader and four screws; height 0 is its underside",
        c="photo",
        src="U_FL",
        tol=0.4,
        solids=[
            dict(
                xy=rrect(99.8, 25.1, 0.4),
                holes=[
                    rrect(56.3, 3.2, 1.55, 0.0, -0.35),
                    *[circ(x - 154.0, 361.0 - 361.25, 2.7, 24) for x in (108.1, 121.4, 186.6, 199.8)],
                ],
                h=PT_,
                colour=PLATEC,
            )
        ],
    ),
    material="sheet steel, coated as the face plate",
    colour=PLATEC,
    finish="as the face plate",
    detail=[
        "A plate of its own: take out the two outer screws and the crossfader comes out with it.",
        "It lies level with the face plate, with a dark joint all round.",
        "The two inner screws hold the crossfader below.",
    ],
    refs=[("B_XF1", "plate and joint close up"), ("U_FL", "left half"), ("U_FRONT", "from the front"), ("Q7", "outline F3")],
    build=["Rectangle with the slot and four countersunk holes.", "Leave a 0.4 mm dark joint to the face plate."],
    mount="two outer countersunk screws",
    unknown=["thickness (taken as the face plate)"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=hh("foot_w"), d=hh("foot_w"), h=FOOT),
    dims=dict(sole_w=hh("foot_sole")),
    profile=dict(
        what="square block that tapers to the desk; heights from the desk",
        c="photo",
        src="REAR",
        tol=0.6,
        inset=[[R((hv("foot_w") - hv("foot_sole")) / 2), 0], [0.7, R(F_ * 0.72)], [0.25, R(F_ * 0.9)], [0, F_]],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0e0e0f",
    finish="matt",
    refs=[
        ("K_BOTTOM2", "four feet from below"),
        ("K_BOTTOM", "four feet from below"),
        ("REAR", "outline from behind"),
        ("K_REAR", "from behind"),
    ],
    build=["Square block.", "Taper it toward the desk."],
    unknown=["whether it is glued or pushed in"],
)
CONE = [dict(rz=[[0, -2.2], [2.9, -2.2], [2.9, 0], [2.72, 0], [1.5, -1.35], [0, -1.35]], colour="#26272a")]
FLAT_ = [
    dict(rz=[[0, -1.5], [1.4, -1.5], [2.2, -0.32], [2.25, -0.2], [2.15, -0.14], [0, -0.14]], colour="#1c1d1f", metal=True)
] + cross(2.8, 0.7, 1.0, -0.14)
P.part(
    "plate_screw",
    "Countersunk screw of the face plate",
    "screw",
    dict(dia=photo(4.45, "TOP", "head, mean of 22", 0.15), h=est(1.6, "head of a countersunk screw this size", 0.3)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=photo(5.4, "TOP", "edge of the countersink, mean of 22", 0.15),
        recess_w=photo(2.8, "U_RR", "Phillips cross, tip to tip", 0.3),
    ),
    profile=dict(
        what="flat head a trace below the plate, in its cone; height 0 is the face of the plate",
        c="photo",
        src="U_RR",
        tol=0.2,
        solids=CONE + FLAT_,
    ),
    material="steel",
    colour="#1c1d1f",
    finish="black, glossy",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("B_XF2", "two heads close up"), ("U_RR", "head beside the LOAD key"), ("TOP", "all of them from above")],
    build=["Cone and flat head.", "Phillips cross, turned at will."],
    unknown=["thread"],
)
P.part(
    "xf_screw",
    "Countersunk screw of the crossfader plate",
    "screw",
    dict(dia=photo(4.45, "U_FL", "head", 0.2), h=est(1.6, "as the screws of the face plate", 0.3)),
    look=dict(type="screw"),
    dims=dict(opening_dia=photo(5.3, "U_FL", "edge of the countersink", 0.2), recess_w=photo(2.8, "U_FL", "Phillips cross", 0.3)),
    profile=dict(
        what="flat head in its cone; height 0 is the face of the plate",
        c="photo",
        src="U_FL",
        tol=0.2,
        solids=[dict(CONE[0], rz=[[0, -1.15], [2.65, -1.15], [2.65, 0], [2.6, 0], [1.6, -1.1], [0, -1.1]])] + FLAT_,
    ),
    material="steel",
    colour="#1c1d1f",
    finish="black, glossy",
    same_as="plate_screw",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("U_FL", "two heads close up"), ("B_XF1", "heads close up"), ("U_FRONT", "all four")],
    build=["As the screw of the face plate."],
    unknown=["thread"],
)
PANH = lambda r, h, col="#121314": [
    dict(
        rz=[
            [0, 0],
            [R(r - 0.03), 0],
            [r, 0.3],
            [R(r - 0.05), R(h * 0.46)],
            [R(r * 0.88), R(h * 0.73)],
            [R(r * 0.68), R(h * 0.92)],
            [R(r * 0.38), h],
            [0, h],
        ],
        colour=col,
        metal=True,
    )
] + cross(R(r * 1.15), 0.75, 1.2, h)
P.part(
    "rear_screw",
    "Screw of the rear wall",
    "screw",
    dict(dia=drw(5.4, "M6", "20 heads", 0.2), h=hh("screw_rear")),
    look=dict(type="screw"),
    dims=dict(recess_w=photo(3.1, "K_REAR", "Phillips cross", 0.3)),
    profile=dict(what="pan head; height 0 is the wall", c="photo", src="B_MIC", tol=0.3, solids=PANH(2.7, hv("screw_rear"))),
    material="steel",
    colour="#131416",
    finish="black, glossy",
    standard="screw_pan_phillips_iso7045",
    refs=[("B_MIC", "heads close up"), ("K_REAR", "all of them straight on"), ("U_BACK4", "from above")],
    build=["Pan head on the wall.", "Phillips cross."],
    unknown=["thread"],
)
P.part(
    "bottom_screw",
    "Black screw in the floor",
    "screw",
    dict(
        dia=photo(U["well_screw_dia"], "K_BOTTOM", "black head", 0.7),
        h=est(1.6, "low head: it does not reach out of the recess", 0.5),
    ),
    look=dict(type="screw"),
    dims=dict(recess_w=photo(3.2, "K_BOTTOM", "cross", 0.6)),
    profile=dict(what="round head", c="photo", src="K_BOTTOM", tol=0.6, solids=PANH(U["well_screw_dia"] / 2, 1.6)),
    material="steel",
    colour="#121314",
    finish="black",
    refs=[("K_BOTTOM", "two in each long recess"), ("K_BOTTOM2", "second unit")],
    build=["Round head with a cross."],
    unknown=["what it holds (by its place the board of the crossfader and the faders)"],
)
STARW = [
    [R((r := (5.0 if k % 2 == 0 else 3.9)) * math.cos(math.pi * k / 10), 3), R(r * math.sin(math.pi * k / 10), 3)]
    for k in range(20)
]
P.part(
    "bottom_screw_bright",
    "Bright earth screw with toothed washer in the dimple",
    "screw",
    dict(dia=photo(10.0, "K_BOTTOM", "tips of the washer", 1), h=est(1.9, "it does not reach out of the dimple", 0.5)),
    look=dict(type="screw"),
    dims=dict(
        head_dia=photo(6.6, "K_BOTTOM", "bright head", 0.8),
        recess_w=photo(3.6, "K_BOTTOM", "cross", 0.8),
        washer_teeth=photo(10, "K_BOTTOM", "about ten teeth seen", 2),
    ),
    profile=dict(
        what="toothed washer and round head",
        c="photo",
        src="K_BOTTOM",
        tol=0.8,
        solids=[
            dict(xy=STARW, h=0.5, colour="#aeb1b3", metal=True),
            dict(rz=[[0, 0.45], [3.3, 0.45], [3.3, 0.8], [2.9, 1.4], [1.9, 1.85], [0, 1.9]], colour="#c3c6c8", metal=True),
        ]
        + cross(3.6, 0.9, 1.0, 1.9),
    ),
    material="steel, zinc plated",
    colour="#c3c6c8",
    finish="bright metal",
    refs=[("K_BOTTOM", "close enough to see the teeth"), ("K_BOTTOM2", "second unit")],
    build=["Toothed washer.", "Round head with a cross."],
    unknown=["what it holds (by its look the earth wire)"],
)
LB = U["label"]
P.part(
    "rating_label",
    "Rating label on the floor",
    "label",
    dict(w=photo(LB[2], "K_BOTTOM2", "label", 1), d=photo(LB[3], "K_BOTTOM2", "label", 1), h=est(0.1, "plastic film", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=est(1.0, "soft corners", 0.5)),
    profile=dict(
        what="thin label", c="photo", src="K_BOTTOM", tol=1, solids=[dict(box=[LB[2], LB[3], 0.1], r=1.0, colour="#17181a")]
    ),
    material="plastic film",
    colour="#17181a",
    finish="satin black with light print",
    printed="DIGITAL PRO MIXER DDM4000 / CONCEIVED AND DESIGNED BY BEHRINGER GERMANY. MADE IN CHINA; FCC and class B notes, CAUTION / ATTENTION in a white field, SERIAL NUMBER, DATE CODE, approval signs",
    detail=[
        "The maker's wordmark on top and the approval signs in the middle stay blank zones.",
        "Show no real serial number.",
        "It reads upright when the rear edge is on top.",
    ],
    refs=[("K_BOTTOM", "readable"), ("K_BOTTOM2", "straight on")],
    build=["Thin black label with light print."],
)

# ---- pieces on the plate ---------------------------------------------------------------------------------------------------
TURN = dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "first and last printed mark", 5))
KH = hv("knob")
kz = lambda pts, h0, h1: [[r, R(z * h1 / h0)] for r, z in pts]
KNOB = kz(
    [
        [0, 1.2],
        [7.6, 1.2],
        [7.88, 1.4],
        [7.9, 2.15],
        [7.75, 2.5],
        [7.05, 3.4],
        [6.9, 3.8],
        [6.86, 4.3],
        [6.0, 18.2],
        [5.88, 18.9],
        [5.5, 19.4],
        [4.0, 19.75],
        [0, 19.85],
    ],
    19.85,
    KH,
)
KGR = grooves(1.15, 6.05, 5.2, 5.38, R(18.6 * KH / 19.85), 17)
SHAFT = dict(cyl=[6.2, 9.0], at=[0, 0, -6.6], colour="#1a1a1b")  # hidden under the knob: closes the gap to the plate
z_ = lambda v: R(v * KH / 19.85)
KPOINT = [
    rib(
        [
            [-0.9, z_(19.5)],
            [-0.9, z_(19.98)],
            [-4.2, z_(19.93)],
            [-5.6, z_(19.5)],
            [-6.02, z_(18.9)],
            [-6.16, z_(18.2)],
            [-6.95, z_(5.2)],
            [-6.3, z_(5.2)],
            [-5.5, z_(18.2)],
            [-4.9, z_(19.1)],
        ],
        1.4,
        "#f2f3f4",
    )
]
KDIM = dict(
    skirt_dia=photo(15.8, "TOP", "flared foot, mean of 28", 0.15),
    skirt_h=photo(z_(2.2), "REAR", "upright edge of the foot", 0.3),
    body_dia_bottom=photo(13.7, "REAR", "above the foot", 0.3),
    body_dia_top=photo(12.0, "REAR", "below the round edge", 0.3),
    top_dia=photo(11.2, "REAR", "flat top", 0.5),
    underside_above_plate=photo(1.2, "REAR", "gap under the knob", 0.4),
    pointer_w=photo(1.4, "TOP", "white line", 0.15),
    groove_count=photo(12, "B_KILL", "places at 30 degree steps, one of them carries the pointer", 0),
    groove_w=photo(2.2, "B_KILL", "width at the surface", 0.5),
    groove_start_above_plate=photo(z_(5.4), "REAR", "round lower ends of the grooves", 0.5),
)
for id, name, col, use in (
    ("knob_grey", "Gain knob, grey", GREYC, "Used for the five GAIN controls."),
    ("knob_black", "Knob, black", KNOBC, "Used for EQ, outputs, balance, phones, DEPTH and VOLUME/MIX."),
):
    P.part(
        id,
        name,
        "knob",
        dict(dia=photo(15.8, "TOP", "flared foot, mean of 28", 0.15), h=hh("knob"), top_dia=photo(11.2, "REAR", "flat top", 0.5)),
        look=dict(
            type="knob", style="knob_pointer fluted skirt", cap_color=col, body_color=col, pointer_color="#f2f3f4", ribs=12
        ),
        dims=dict(KDIM),
        profile=dict(
            what="fluted body on a flared foot; heights from the face of the plate",
            c="photo",
            src="REAR",
            tol=0.3,
            solids=[dict(rz=KNOB, colour=col)] + KGR + KPOINT + [SHAFT],
        ),
        material="rubber coated plastic",
        colour=col,
        finish=(
            "satin, finely grained; the foot shines a little more"
            if col == GREYC
            else "matt black, finely grained; the edge of the foot shines"
        ),
        same_as=None if col == GREYC else "knob_grey",
        detail=[
            use,
            "Eleven grooves with round lower ends run out at the top edge, so that the edge looks scalloped.",
            "The white line starts near the middle of the top, bends over the edge and runs down the side to just above the foot.",
            "Its foot flares out in a soft hollow.",
        ],
        motion=TURN,
        mount="push fit on a 6 mm shaft (est)",
        refs=[
            ("B_KILL", "knobs close up"),
            ("B_FXKNOB", "white line in front, close up"),
            ("B_EQ", "grey and black knobs side by side"),
            ("REAR", "outline from the side"),
        ],
        build=[
            "Turn the body with its flared foot.",
            "Cut 11 grooves at 30 degree steps.",
            "Lay the white line over top and side.",
        ],
        unknown=["shaft bore"],
    )
EH = hv("encoder")
ENC = [
    [0, 1.2],
    [6.0, 1.2],
    [6.15, 1.4],
    [6.15, 2.3],
    [5.95, 2.6],
    [5.45, 3.4],
    [5.35, 3.8],
    [4.75, R(EH - 1.4)],
    [4.6, R(EH - 0.7)],
    [4.2, R(EH - 0.3)],
    [2.5, R(EH - 0.08)],
    [0, EH],
]
P.part(
    "encoder",
    "Encoder knob (PARAM and CONSOLE SETUP)",
    "encoder",
    dict(dia=photo(12.3, "TOP", "flared foot", 0.25), h=hh("encoder"), top_dia=photo(8.8, "U_L", "flat top", 0.5)),
    look=dict(type="encoder", style="encoder fluted no_pointer", cap_color=KNOBC, body_color=KNOBC, ribs=12),
    dims=dict(
        body_dia_bottom=photo(10.7, "B_FXKNOB", "above the foot", 0.5),
        body_dia_top=photo(9.4, "B_FXKNOB", "below the edge", 0.5),
        groove_count=photo(12, "B_FXKNOB", "six seen on the near half", 1),
    ),
    profile=dict(
        what="slim fluted body on a flared foot; heights from the face of the plate",
        c="photo",
        src="B_FXKNOB",
        tol=0.4,
        solids=[dict(rz=ENC, colour=KNOBC)] + grooves(0.95, 4.65, 4.6, 4.1, R(EH - 0.9), 16, first=0) + [SHAFT],
    ),
    material="rubber coated plastic",
    colour=KNOBC,
    finish="matt black, finely grained",
    detail=[
        "The same family as the big knobs but slimmer and without a pointer.",
        "Twelve grooves scallop the top edge.",
        "Turn for the value, press for OK.",
    ],
    motion=dict(
        kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of an encoder with a switch", 0.3)
    ),
    refs=[("B_FXKNOB", "left encoder close up"), ("U_BACK2", "middle encoder from behind"), ("TOP", "all three from above")],
    build=["Turn the body with its foot.", "Cut 12 grooves."],
    unknown=["shaft bore", "clicks per turn"],
)
VH = hv("curve")
P.part(
    "knob_curve",
    "Crossfader CURVE knob",
    "knob",
    dict(
        dia=photo(9.9, "TOP", "body from above", 0.3),
        h=hh("curve"),
        top_dia=photo(8.0, "U_FR", "flat top inside the notches", 0.4),
    ),
    look=dict(type="knob", style="knob_pointer fluted trim", cap_color="#141517", body_color="#141517", ribs=15),
    dims=dict(
        opening_dia=photo(11.4, "TOP", "hole in the plate", 0.4),
        notch_count=photo(15, "U_FR", "notches counted round the edge", 2),
        mark_l=photo(2.8, "U_FR", "drop-shaped mark", 0.4),
    ),
    profile=dict(
        what="short round knob with notches round its upper edge and a drop-shaped mark on top; height 0 is the face of the plate",
        c="photo",
        src="B_XF2",
        tol=0.5,
        solids=[dict(rz=[[0, -2.5], [4.95, -2.5], [4.85, R(VH - 0.9)], [4.6, R(VH - 0.3)], [4.2, VH], [0, VH]], colour="#141517")]
        + [
            dict(
                rz=capsule(0.55, 9),
                at=[R(5.05 * math.sin(2 * math.pi * k / 15), 3), R(-5.05 * math.cos(2 * math.pi * k / 15), 3), R(VH - 4.2)],
                cut=True,
            )
            for k in range(15)
        ]
        + [
            dict(
                xy=[[-0.45, -0.3], [-0.3, 0.05], [0, 0.2], [0.3, 0.05], [0.45, -0.3], [0.12, -2.5], [-0.12, -2.5]],
                h=0.3,
                at=[0, 0, R(VH - 0.1)],
                colour="#24262a",
            )
        ],
    ),
    material="plastic",
    colour="#141517",
    finish="glossy black",
    detail=[
        "Smooth below, notched above; the notches catch the light as short bright lines.",
        "No white pointer: a raised drop on the top shows the way.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=photo(300, "TOP", "three printed marks, outer ones at about 150 degrees", 10)),
    refs=[("B_XF2", "close up"), ("U_FR", "from above"), ("TOP", "from above")],
    build=["Turn the body.", "Cut 15 notches into the upper half.", "Add the drop on top."],
    unknown=["how deep it goes"],
)


def key(id, name, w, d, r, hkey, colour, lit, refs, detail, src, dish=None, op=0.5, **kw):
    h = hv(hkey)
    body = [
        dict(
            inset=[[0, -2.4], [0, R(h - 1.1)], [0.1, R(h - 0.65)], [0.35, R(h - 0.28)], [0.75, R(h - 0.06)], [1.3, h]],
            w=w,
            d=d,
            r=r,
            colour=colour,
            glow=0.0,
        )
    ]
    if dish:
        body += [dict(ball=dish, at=[0, 0, R(h - 0.28)], cut=True)]
    P.part(
        id,
        name,
        "button",
        dict(
            w=photo(w, src, "key, mean of all", 0.2),
            d=photo(d, src, "key, mean of all", 0.2),
            h=hh(hkey),
            corner_r=photo(r, "B_KILL", "corners", 0.4),
        ),
        look=dict(
            type="button",
            style="rubber",
            cap_color=colour,
            **(dict(light=lit) if lit else {}),
            hole=dict(w=R(w + op), d=R(d + op)),
        ),
        dims=dict(
            opening_w=photo(R(w + op), "U_FL", "hole in the plate: narrow dark gap", 0.25),
            opening_d=photo(R(d + op), "U_FL", "same", 0.25),
            opening_corner_r=photo(R(r + 0.1), "U_FL", "corners of the hole", 0.4),
            edge_r=photo(0.9, "B_KILL", "round upper edge", 0.3),
        ),
        profile=dict(
            what="rounded bar with a soft upper edge; height 0 is the face of the plate",
            c="photo",
            src="B_KILL",
            tol=0.3,
            solids=body,
        ),
        colour=colour,
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "key on a small tact switch", 0.3)),
        refs=refs,
        build=[
            "Bar with round corners that passes through its hole in the plate.",
            "Round the upper edge in one soft bend.",
            "Leave a narrow dark gap to the hole.",
        ],
        **kw,
    )


LIGHTK = dict(
    colour="#ff9a3c",
    where="the whole key from below: orange-yellow with a redder rim; PFL, RECORD, MIDI START, BASS, SPLIT and CF ON shine light blue (#5cc4ff)",
    off="milk white with a grey shade in the middle",
)
key(
    "key_big",
    "Big white key",
    14.9,
    11.3,
    1.3,
    "key_big",
    KEYW,
    "#ff9a3c",
    [
        ("B_FXKNOB", "FX ON and PFL keys close up"),
        ("B_XF1", "sampler keys, one lit blue"),
        ("U_RR", "ULTRAMIZE and LOAD keys from above"),
    ],
    ["Glossy milk white; a soft grey shade in the middle shows the switch below.", "The top is flat, all upper edges are round."],
    "TOP",
    light=LIGHTK,
    material="translucent plastic",
    finish="glossy milk white",
)
key(
    "key_small",
    "Small white key",
    8.4,
    8.4,
    1.3,
    "key_small",
    KEYW,
    "#ff9a3c",
    [("B_KILL", "program keys close up"), ("B_FXKNOB", "effect keys close up"), ("B_XF1", "MODE and kill keys, some lit")],
    ["Glossy milk white with a shallow round dish in the top (clear on P1 to P3, hardly seen on the others)."],
    "TOP",
    dish=None,
    light=LIGHTK,
    material="translucent plastic",
    finish="glossy milk white",
)
key(
    "key_black",
    "Small black key",
    8.4,
    8.4,
    1.3,
    "key_black",
    "#1a1b1d",
    None,
    [("B_EQ", "input and MODE keys close up"), ("B_KILL", "MODE key close up"), ("B_XF1", "BANK ASSIGN key")],
    ["The same shape as the small white key in black, not lit."],
    "TOP",
    material="plastic",
    finish="satin black",
    same_as="key_small",
)
QH = hv("key_round")
P.part(
    "key_round",
    "Round black key",
    "button",
    dict(dia=photo(5.0, "U_L", "body", 0.3), h=hh("key_round")),
    look=dict(type="button", style="round rubber", cap_color="#151618", hole_dia=5.8),
    dims=dict(
        opening_dia=photo(5.8, "TOP", "hole in the plate, mean of 17", 0.2), top_dia=photo(3.7, "B_FXKNOB", "flat top", 0.4)
    ),
    profile=dict(
        what="round pin with a wide round edge; height 0 is the face of the plate",
        c="photo",
        src="B_FXKNOB",
        tol=0.3,
        solids=[
            dict(
                rz=[[0, -2.4], [2.5, -2.4], [2.48, R(QH - 1.0)], [2.35, R(QH - 0.5)], [2.1, R(QH - 0.15)], [1.8, QH], [0, QH]],
                colour="#151618",
            )
        ],
    ),
    material="plastic",
    colour="#151618",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "small tact switch", 0.3)),
    refs=[("B_FXKNOB", "BEAT keys close up"), ("B_XF2", "BEAT and CF ASSIGN keys close up"), ("U_L", "from above")],
    build=["Turned pin with a round edge in a 5.8 mm hole."],
)
LH = hv("led")


def led(id, name, colour, lit, refs, use):
    P.part(
        id,
        name,
        "led",
        dict(dia=photo(3.0, "TOP", "dome, mean of 49", 0.15), h=hh("led")),
        look=dict(type="lamp", style="dome", light=lit, off_color=colour),
        dims=dict(opening_dia=photo(3.7, "B_XF1", "hole in the plate", 0.3)),
        light=dict(colour=lit, where="the whole dome", off=colour),
        standard="led_3mm",
        profile=dict(
            what="3 mm LED in a slightly wider hole; height 0 is the face of the plate",
            c="photo",
            src="B_XF1",
            tol=0.3,
            solids=[
                dict(
                    rz=[
                        [0, -2.2],
                        [1.5, -2.2],
                        [1.5, R(LH - 1.45)],
                        [1.4, R(LH - 0.9)],
                        [1.13, R(LH - 0.42)],
                        [0.65, R(LH - 0.1)],
                        [0, LH],
                    ],
                    colour=colour,
                    glow=0.2,
                )
            ],
        ),
        material="coloured epoxy",
        colour=colour,
        finish="clear gloss",
        detail=[use],
        refs=refs,
        build=["3 mm dome in a 3.7 mm hole."],
    )


led(
    "led_yellow",
    "Yellow LED",
    "#b7a51e",
    "#ffb52e",
    [("B_FXKNOB", "row of sample lamps close up"), ("B_XF1", "lit and unlit"), ("B_XF2", "crossfader lamps")],
    "Dark it is olive yellow (#b7a51e), lit it is orange-yellow (#ffb52e).",
)
led(
    "led_red",
    "Red LED",
    "#9c1a20",
    "#ff2a24",
    [("B_EQ", "red lamps of the inputs"), ("B_XF1", "REVERSE lamps close up"), ("U_FL", "from above")],
    "Dark it is deep red (#9c1a20), lit it is bright red (#ff2a24).",
)
led(
    "led_green",
    "Green LED",
    "#4f9a63",
    "#8dff5a",
    [("B_EQ", "SINGLE lamps close up"), ("B_KILL", "close up"), ("U_RM", "from above")],
    "Dark it is dull green (#4f9a63), lit it is yellow-green (#8dff5a).",
)
CP = 3.183  # pitch of the cells of both kinds of meter
MW, MDp = 8.75, 25.0
P.part(
    "meter_channel",
    "Channel level meter with seven cells",
    "lens",
    dict(
        w=photo(MW, "U_RM", "window", 0.25),
        d=photo(MDp, "U_RM", "window", 0.25),
        h=photo(0.1, "B_EQ", "level with the plate", 0.3),
        corner_r=photo(1.3, "U_RM", "corners", 0.3),
    ),
    look=dict(type="led_meter", style="segments", cap_color="#101113"),
    dims=dict(
        opening_w=photo(9.1, "U_RM", "opening in the plate", 0.3),
        opening_d=photo(25.4, "U_RM", "same", 0.3),
        opening_corner_r=photo(1.5, "U_RM", "same", 0.3),
        cell_w=drw(4.6, "Q7", "cells", 0.2),
        cell_d=drw(1.6, "Q7", "cells", 0.2),
        cell_pitch=drw(CP, "Q7", "first to last cell / 6", 0.03),
    ),
    profile=dict(
        what="dark clear window, level with the plate, over seven cells; height 0 is the face of the plate",
        c="photo",
        src="B_EQ",
        tol=0.3,
        solids=[dict(inset=[[0, -1.6], [0, 0], [0.1, 0.1]], w=MW, d=MDp, r=1.3, colour="#141517")]
        + [
            dict(box=[4.6, 1.6, 0.06], r=0.2, at=[0, R((i - 3) * CP), 0.08], colour="#6d6550" if i > 2 else "#5e5146", glow=0.1)
            for i in range(7)
        ],
    ),
    material="smoked acrylic",
    colour="#141517",
    finish="gloss, dark",
    light=dict(colour="#ffb347", where="each cell orange-yellow, the three upper ones redder on real units"),
    detail=[
        "Seven cells: +9, +6, +3, 0, -3, -7, -20; the figures stand on the plate to the left of the window.",
        "New units carry a clear film with a pull tab over it.",
    ],
    refs=[("B_EQ", "five meters close up"), ("U_RM", "from above"), ("TOP", "three cells dark, four lit")],
    build=["Dark window in the opening.", "Seven glowing cells below its face."],
)
MM = (18.4, 74.2)
P.part(
    "meter_main",
    "Main level meter, two rows of 22 cells",
    "lens",
    dict(
        w=photo(MM[0], "U_RR", "window", 0.3),
        d=photo(MM[1], "TOP", "window", 0.4),
        h=photo(0.1, "B_EQ", "level with the plate", 0.3),
        corner_r=photo(1.0, "TOP", "corners", 0.4),
    ),
    look=dict(type="led_meter", style="segments", cap_color="#101113"),
    dims=dict(
        opening_w=photo(18.8, "U_RR", "opening in the plate", 0.3),
        opening_d=photo(74.6, "TOP", "same", 0.4),
        opening_corner_r=photo(1.2, "TOP", "same", 0.4),
        cell_w=drw(4.6, "Q7", "cells", 0.2),
        cell_d=drw(1.6, "Q7", "cells", 0.2),
        cell_pitch=drw(CP, "Q7", "first to last cell / 21", 0.03),
        row_spread=photo(11.0, "TOP", "left to right row", 0.4),
    ),
    profile=dict(
        what="dark clear window, level with the plate, over two rows of cells; height 0 is the face of the plate",
        c="photo",
        src="B_EQ",
        tol=0.3,
        solids=[dict(inset=[[0, -1.6], [0, 0], [0.1, 0.1]], w=MM[0], d=MM[1], r=1.0, colour="#141517")]
        + [
            dict(
                box=[4.3, 1.6, 0.06],
                r=0.2,
                at=[x, R((i - 10.5) * CP - 0.15), 0.08],
                colour="#6d6550" if i > 6 else "#5e4a44",
                glow=0.1,
            )
            for i in range(22)
            for x in (-5.5, 5.5)
        ],
    ),
    material="smoked acrylic",
    colour="#141517",
    finish="gloss, dark",
    light=dict(colour="#ffb347", where="each cell orange-yellow; CLIP to +2 redder"),
    detail=[
        "22 steps: CLIP, +12, +10, +8, +6, +4, +2, 0, -1, -2, -3, -4, -5, -6, -8, -10, -12, -14, -16, -18, -20, -24.",
        "The light figures stand between the rows, behind the window.",
    ],
    refs=[("B_EQ", "upper part close up"), ("U_RR", "lower end from above"), ("TOP", "whole")],
    build=["Dark window in the opening.", "Two rows of 22 cells below its face."],
)
LW = json.load(open(f"{P.raw}/work/lcd.json"))
wx, wy = 154.02, 167.6
WOUT = [
    [R(x - wx, 3), R(y - wy, 3)] for x, y in LW["window"] if not (y > 179.33 or (y > 179.31 and 100 < x < 200))
]  # the bar; the tab in the middle is the piece lcd_tab
P.part(
    "lcd_window",
    "Display window",
    "display",
    dict(
        w=photo(152.0, "TOP", "dark window", 0.4),
        d=photo(23.1, "Q7", "bar without its tab", 0.3),
        h=photo(1.0, "B_FXKNOB", "its face lies a little below the plate", 0.4),
    ),
    look=dict(type="display", segment="lcd", style="gloss window", color="#ffb21e", off_color="#8ea4c4"),
    dims=dict(
        opening_w=photo(152.4, "TOP", "opening in the plate", 0.3),
        opening_d=photo(23.5, "TOP", "bar without the tab", 0.3),
        opening_corner_r=photo(6.0, "Q7", "round corners", 0.4),
        depth_with_tab=drw(26.2, "Q7", "F65", 0.3),
        opening_outline=[[R(x), R(y)] for x, y in LW["window"]],
        lcd_w=photo(145.0, "U_WHOLE", "light field of the LCD", 0.8),
        lcd_d=photo(19.3, "U_WHOLE", "same", 0.5),
        face_below_plate=photo(0.6, "B_FXKNOB", "plate edge seen above the window", 0.4),
        pixels_w=pub(320, "MS"),
        pixels_h=pub(40, "MS"),
    ),
    profile=dict(
        what="clear window with a black border; the LCD shows through it; height 0 is 1.6 mm below the face of the plate",
        c="photo",
        src="B_FXKNOB",
        tol=0.4,
        solids=[
            dict(xy=WOUT, h=1.0, colour="#0c0d0f"),
            dict(box=[145.0, 19.3, 0.05], r=0.2, at=[0, R(167.7 - wy), 1.0], colour="#8ea4c4", glow=0.25),
        ],
    ),
    material="clear acrylic with black print, LCD behind",
    colour="#0c0d0f",
    finish="gloss",
    light=dict(
        colour="#ffb21e",
        where="the maker's picture shows amber figures on dark; the used and the reviewed units show a pale blue-grey field when off",
        off="#8ea4c4",
    ),
    detail=[
        "The window is a long bar with big round corners and a tab in the middle toward the player, black behind the glass. Bar and tab (piece lcd_tab) are one sheet; opening_outline is the whole edge.",
        "The light field of the LCD measures 145 x 19.3 mm; its 320 x 40 pixels make a picture of about 144 x 18 mm.",
        "Under the tab the black border runs on into the grey field round CONSOLE SETUP.",
    ],
    refs=[
        ("B_FXKNOB", "left end close up"),
        ("B_FXBANK", "whole display"),
        ("TOP", "lit, straight on"),
        ("U_WHOLE", "off, from above"),
    ],
    build=[
        "Black window in the opening, 0.6 mm below the face.",
        "Pale LCD field behind it.",
        "Lit picture as in the printing list.",
    ],
    unknown=["how deep the LCD lies under the window"],
)
P.part(
    "lcd_tab",
    "Tab of the display window (one sheet with the window)",
    "display",
    dict(w=drw(31.1, "Q7", "F65", 0.3), d=drw(3.1, "Q7", "F65", 0.3), h=photo(1.0, "B_FXKNOB", "as the window", 0.4)),
    look=dict(type="display", style="gloss window", color="#0c0d0f"),
    dims=dict(
        opening_w=drw(31.1, "Q7", "F65", 0.3),
        opening_d=drw(3.1, "Q7", "F65", 0.3),
        opening_corner_r=est(0.1, "sharp lower corners on the drawing", 0.2),
        hollow_r=drw(2.0, "Q7", "F65: hollow corners where bar and tab meet", 0.3),
    ),
    profile=dict(
        what="black tab that runs on from the lower edge of the window; height 0 is 1.6 mm below the face of the plate",
        c="drw",
        src="Q7",
        tol=0.3,
        solids=[dict(box=[31.1, 3.4, 1.0], at=[0, -0.15, 0], colour="#0c0d0f")],
    ),
    material="clear acrylic with black print",
    colour="#0c0d0f",
    finish="gloss",
    refs=[("TOP", "straight on"), ("B_FXBANK", "whole display"), ("U_WHOLE", "from above")],
    build=[
        "Make it in one sheet with the window, by the outline opening_outline of lcd_window.",
        "Round the two inner corners with a radius of 2 mm.",
    ],
)
CH_ = hv("cap")
CAPWIDE = [[-10.2, 1.6], [10.2, 1.6], [9.4, R(CH_ - 0.5)], [9.1, CH_], [-9.1, CH_], [-9.4, R(CH_ - 0.5)]]
CAPNAR = [[-6.75, 1.6], [6.75, 1.6], [2.7, R(CH_ - 0.4)], [2.3, CH_], [-2.3, CH_], [-2.7, R(CH_ - 0.4)]]
CAPL = [[-10.27, 1.6], [10.27, 1.6], [9.47, R(CH_ - 0.46)], [9.14, R(CH_ + 0.06)], [-9.14, R(CH_ + 0.06)], [-9.47, R(CH_ - 0.46)]]
CAPS_ = [
    dict(pts=CAPWIDE, d=13.6, within=dict(pts=CAPNAR, d=24, turn=90), colour="#17181a"),
    dict(pts=CAPL, d=1.0, colour="#eceeef"),
    dict(box=[1.2, 4.2, 14], at=[0, 0, -12], colour="#7b7d80", metal=True),
]


def cap(id, name, detail, refs, **kw):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(20.4, "U_FL", "widest edge", 0.4),
                d=photo(13.5, "U_FL", "widest edge", 0.4),
                h=hh("cap"),
                color="#17181a",
                line=True,
                line_color="#eceeef",
            )
        ),
        look=dict(type=kw.pop("type", "channel_fader")),
        dims=dict(
            top_w=photo(18.2, "U_FL", "narrow top face", 0.5),
            top_d=photo(4.6, "U_FRONT", "narrow top face", 0.6),
            underside_above_plate=est(1.6, "dark gap under the cap", 0.8),
            line_w=photo(1.0, "U_FL", "white line", 0.2),
        ),
        profile=dict(
            what="tall wedge seen from the front and from the end, with a white line over the ridge and down both ends; heights from the plate",
            c="photo",
            src="B_XF1",
            tol=0.4,
            solids=CAPS_,
        ),
        material="plastic",
        colour="#17181a",
        finish="satin black, white line",
        detail=detail,
        motion=dict(kind="slide", travel_mm=photo(45.0, "TOP", "first to last printed mark", 0.3)),
        mount="pushed on the flat lever of the fader",
        refs=refs,
        build=[
            "Body shared by the front and the end outline.",
            "White band 1 mm wide over the ridge and down both end faces.",
            "Metal lever down into the slot.",
        ],
        unknown=["width of the lever under the cap"],
        **kw,
    )


cap(
    "fader_cap",
    "Fader cap",
    ["Two long sloping faces, steep ends and a narrow ridge with a white line.", "The faces are flat, the edges sharp."],
    [
        ("B_XF1", "channel and crossfader caps close up"),
        ("U_FL", "from above"),
        ("U_FRONT", "from the front"),
        ("U_BACK", "from behind"),
    ],
)
cap(
    "xfader_cap",
    "Crossfader cap",
    ["The same cap as on the channel faders, turned by 90 degrees."],
    [("B_XF1", "close up"), ("U_FRONT", "from the front"), ("U_BACK", "from behind")],
    same_as="fader_cap",
    type="crossfader",
)
SH = hv("curvesw")
P.part(
    "curve_window",
    "Window of a CURVE switch",
    "other",
    dict(
        w=photo(5.0, "TOP", "window", 0.2),
        d=photo(11.7, "TOP", "window", 0.2),
        h=est(2.6, "black ground just below the plate", 1),
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=photo(5.0, "TOP", "window", 0.2),
        opening_d=photo(11.7, "TOP", "window", 0.2),
        opening_corner_r=photo(0.3, "B_XF2", "corners", 0.2),
    ),
    profile=dict(
        what="black ground under the window; height 0 is the face of the plate",
        c="est",
        src=None,
        tol=1,
        solids=[dict(box=[7.0, 13.6, 0.5], at=[0, 0, -3.1], colour="#0c0c0d")],
    ),
    material="opening in the plate, black below",
    colour="#0c0c0d",
    finish="dark",
    refs=[("B_XF2", "close up"), ("B_XF1", "from the front left"), ("TOP", "from above")],
    build=["Rectangular window.", "Black ground 2.6 mm below."],
    unknown=["the switch below the window"],
)
P.part(
    "curve_slider",
    "Slider of a CURVE switch",
    "switch",
    dict(w=photo(4.6, "TOP", "across", 0.3), d=photo(5.9, "TOP", "along its travel", 0.3), h=hh("curvesw")),
    look=dict(type="switch", style="slide", cap_color="#121315"),
    dims=dict(rib_count=photo(6, "TOP", "ridges counted", 1), rib_pitch=photo(0.95, "TOP", "ridge to ridge", 0.12)),
    profile=dict(
        what="block with ridges across its travel; height 0 is the face of the plate",
        c="photo",
        src="B_XF2",
        tol=0.5,
        solids=[dict(box=[4.6, 5.9, R(SH + 2.0)], r=0.2, at=[0, 0, -2.6], colour="#121315")]
        + [dict(box=[4.5, 0.5, 0.7], bevel=0.15, at=[0, R((k - 2.5) * 0.95), R(SH - 0.65)], colour="#191a1d") for k in range(6)],
    ),
    material="plastic",
    colour="#121315",
    finish="satin black",
    standard="slide_switch_small",
    motion=dict(kind="slide", axis="y", travel_mm=photo(5.6, "TOP", "window less slider", 0.5)),
    refs=[("B_XF2", "close up"), ("B_FXKNOB", "from the front left"), ("TOP", "from above")],
    build=["Block in the window.", "Six ridges on top."],
)
JH = hv("jack")
P.part(
    "phones_jack",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=photo(10.4, "U_RR", "dark barrel in the hole", 0.5), h=hh("jack")),
    look=dict(type="socket", style="jack_6_35 metal ring"),
    dims=dict(
        opening_dia=photo(12.0, "U_RR", "hole in the plate", 0.4),
        ring_dia=photo(8.6, "U_RR", "bright ring, outside; two photos", 0.2),
        hole_dia=photo(6.6, "U_RR", "hole", 0.2),
    ),
    profile=dict(
        what="dark barrel with a bright metal ring that stands out of the hole; height 0 is the face of the plate",
        c="photo",
        src="U_RR",
        tol=0.4,
        solids=[
            dict(rz=[[3.6, -9], [5.2, -9], [5.2, -0.4], [5.0, -0.2], [3.6, -0.2], [3.6, -9]], colour="#1c1d1f"),
            dict(
                rz=[[3.3, -9.0], [4.3, -9.0], [4.3, R(JH - 0.25)], [4.05, JH], [3.5, JH], [3.3, R(JH - 0.25)], [3.3, -9.0]],
                colour="#d2cfc6",
                metal=True,
            ),
            dict(cyl=[8.0, 0.4], at=[0, 0, -9.4], colour="#08080a"),
        ],
    ),
    material="plastic barrel, nickel plated ring",
    colour="#1c1d1f",
    finish="satin black, polished ring",
    standard="jack_6_35_pcb",
    detail=["No nut: the ring stands loose in a wider hole of the plate.", "It leans a little on the used unit."],
    refs=[("U_RR", "close up from above"), ("U_FR", "from above"), ("B_BACK", "from behind, the ring stands out")],
    build=["Dark barrel.", "Bright ring 8.6 / 6.6 mm.", "Black inside."],
    unknown=["maker of the socket"],
)
P.part(
    "inner_board",
    "Dark ground below the plate",
    "panel",
    dict(w=est(306.0, "fills the case", 4), d=est(R(DEP - 8), "fills the case", 4), h=est(1.6, "usual board thickness", 0.4)),
    look=dict(type="label"),
    profile=dict(
        what="plain sheet that closes the view through the openings",
        c="est",
        src=None,
        tol=5,
        solids=[dict(box=[306, R(DEP - 8), 1.6], r=0.5, colour="#0a0b0a")],
    ),
    material="stands for the circuit boards",
    colour="#0a0b0a",
    finish="matt",
    detail=[
        "Stands for the boards of the unit: no picture of an open unit was found. Only its darkness is seen through slots and holes."
    ],
    refs=[("B_XF1", "black behind the fader slots"), ("U_FL", "black behind the crossfader slot")],
    build=["Dark sheet 18 mm below the plate."],
    unknown=["the boards themselves: no open unit was found"],
)

# ---- pieces on the rear wall: x to the right and y down as you look at the wall from behind, height out of the wall ---------------
RH, RC = hv("rca"), hv("rca_collar")


def rca(id, name, colour, metal, same, refs, detail):
    gold = metal == "#c9a24e"
    insert = dict(
        rz=[[0, 0], [3.0, 0], [3.0, R(RH - 0.3)], [2.8, R(RH - 0.15)], [1.75, R(RH - 0.5)], [1.6, R(RH - 0.8)], [1.6, 2], [0, 2]],
        colour=colour,
    )
    if gold:
        shell = [
            dict(
                rz=[
                    [3.05, -1],
                    [4.35, -1],
                    [4.15, R(RH - 0.5)],
                    [4.05, R(RH - 0.15)],
                    [3.8, RH],
                    [3.25, RH],
                    [3.05, R(RH - 0.2)],
                    [3.05, -1],
                ],
                colour=metal,
                metal=True,
            ),
            dict(rz=[[4.4, -1], [5.05, -1], [5.05, 0.25], [4.9, 0.4], [4.4, 0.4], [4.4, -1]], colour="#141517"),
        ]
    else:
        shell = [
            dict(
                rz=[
                    [3.05, -1],
                    [3.7, -1],
                    [3.7, R(RH - 0.75)],
                    [3.95, R(RH - 0.65)],
                    [3.95, R(RH - 0.3)],
                    [3.7, RH],
                    [3.25, RH],
                    [3.05, R(RH - 0.2)],
                    [3.05, -1],
                ],
                colour=metal,
                metal=True,
            ),
            dict(
                rz=[
                    [3.72, -1],
                    [5.05, -1],
                    [5.05, R(RC - 0.1)],
                    [4.95, RC],
                    [4.75, RC],
                    [4.75, R(RC + 0.5)],
                    [4.55, R(RC + 0.55)],
                    [4.1, R(RH - 0.8)],
                    [4.0, R(RH - 0.68)],
                    [3.72, R(RH - 0.68)],
                    [3.72, -1],
                ],
                colour="#141517",
            ),
        ]
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(10.1, "M6", "black foot", 0.3), protrude=hh("rca")),
        look=dict(type="socket", style=id),
        dims=dict(
            foot_protrude=hh("rca_collar"),
            ring_dia=photo(8.3 if gold else 7.9, "U_BACK", "metal ring at the front", 0.3),
            sleeve_dia_bottom=photo(
                8.7 if gold else 9.1, "U_BACK", "gold barrel at the wall" if gold else "black sleeve above its foot", 0.4
            ),
            insert_dia=photo(6.1, "U_BACK", "coloured insert", 0.3),
            hole_dia=photo(3.2, "B_MIC", "middle hole", 0.3),
        ),
        profile=dict(
            what=(
                "gold barrel in a low black foot, black insert; height 0 is the wall"
                if gold
                else "black tapered sleeve on a stepped foot, a narrow metal ring at the front, coloured insert; height 0 is the wall"
            ),
            c="photo",
            src="U_BACK",
            tol=0.4,
            solids=[insert] + shell,
        ),
        material=(
            "gold plated metal, black insert and foot" if gold else "black plastic sleeve, nickel plated ring, plastic insert"
        ),
        colour=metal,
        finish="polished metal, black parts satin",
        standard="rca_jack_pcb",
        detail=detail,
        refs=refs,
        build=(
            ["Gold barrel, a little narrower toward the front.", "Black insert with a hole."]
            if gold
            else [
                "Black sleeve with two steps at the wall, a little narrower toward the front.",
                "Metal ring 7.9 mm that stands 0.7 mm out of the sleeve.",
                "Coloured insert, hollow toward its 3.2 mm hole.",
            ]
        ),
        same_as=same,
    )


RR_ = [
    ("U_BACK4", "sleeve and ring close up"),
    ("B_MIC", "close up"),
    ("K_REAR", "straight on"),
    ("U_BACK2", "from above and behind"),
]
rca(
    "rca_white",
    "Phono socket, white (left)",
    "#e8e8e4",
    "#c9c9c6",
    None,
    RR_,
    [
        "Seen from the side the socket is black: only the narrow ring at the front is metal.",
        "White on top (left), red below (right).",
    ],
)
rca("rca_red", "Phono socket, red (right)", "#c4202a", "#c9c9c6", "rca_white", RR_, ["The same socket with a red insert."])
rca("rca_gold", "S/PDIF phono socket, gold", "#18191b", "#c9a24e", None, RR_, ["Gold plated barrel with a black insert."])
STAR = [
    [
        R((4.05 if k % 2 == 0 else 3.72) * math.cos(math.pi * k / 24), 3),
        R((4.05 if k % 2 == 0 else 3.72) * math.sin(math.pi * k / 24), 3),
    ]
    for k in range(48)
]
NH = hv("nut")
P.part(
    "ground_nut",
    "Ground nut for a turntable",
    "terminal",
    dict(dia=drw(8.1, "M6", "nut", 0.2), protrude=hh("nut")),
    look=dict(type="terminal", style="knurled brass"),
    dims=dict(
        rib_count=est(24, "fine ribs, about as many as on the DJX900USB of the same maker, where 24 were counted", 4),
        root_dia=est(7.45, "as on the DJX900USB", 0.2),
    ),
    profile=dict(
        what="nut with triangular ribs over its whole length; height 0 is the wall",
        c="photo",
        src="U_BACK2",
        tol=0.4,
        solids=[
            dict(xy=STAR, h=R(NH - 0.4), colour="#c79a4b", metal=True),
            dict(
                rz=[[0, R(NH - 0.45)], [3.72, R(NH - 0.45)], [3.6, R(NH - 0.15)], [3.4, NH], [0, NH]],
                colour="#c79a4b",
                metal=True,
            ),
        ],
    ),
    material="brass",
    colour="#c79a4b",
    finish="bare brass, fine turning marks on the face",
    standard="ground_terminal_knurled_din464_m4",
    motion=dict(kind="rotate", axis="out of the wall", note="unscrews to clamp the earth wire"),
    refs=[("U_BACK2", "two nuts from above"), ("U_BACK3", "one close up"), ("B_BACK", "first unit"), ("K_REAR", "straight on")],
    build=["Star outline with 24 ribs.", "Slightly smaller flat face."],
    unknown=["thread"],
)
PH_ = hv("pushkey")
P.part(
    "push_key",
    "PHONO/LINE key",
    "button",
    dict(w=drw(8.8, "M6", "key", 0.2), hgt=drw(4.9, "M6", "height on the wall", 0.2), protrude=hh("pushkey")),
    look=dict(type="button", style="push latch", d=4.9, cap_color="#141517"),
    dims=dict(
        hole_w=photo(9.6, "K_REAR", "hole in the wall", 0.4),
        hole_h=photo(5.7, "K_REAR", "hole in the wall", 0.4),
        mark_w=photo(3.6, "REAR", "raised triangle", 0.4),
        mark_h=photo(3.0, "REAR", "raised triangle", 0.4),
    ),
    profile=dict(
        what="plain block with a raised triangle; height 0 is the wall when the key stands out",
        c="photo",
        src="U_BACK3",
        tol=0.4,
        solids=[
            dict(box=[8.8, 4.9, R(PH_ + 6)], r=0.25, bevel=0.2, at=[0, 0, -6]),
            dict(xy=[[0, -1.6], [1.85, 1.5], [-1.85, 1.5]], h=0.12, at=[0, 0, R(PH_ - 0.02)], colour="#1d1f22"),
        ],
    ),
    material="plastic",
    colour="#141517",
    finish="satin black",
    detail=[
        "The face carries a triangle in relief that points up.",
        "Out = PHONO, in = LINE, as the arrows beside it say. All four stand out on the photos.",
    ],
    motion=dict(kind="press and latch", axis="out of the wall", travel_mm=est(1.8, "as on the DJX900USB of the same maker", 0.6)),
    refs=[("U_BACK3", "from above"), ("B_MIC", "close up"), ("K_REAR", "four straight on")],
    build=["Block 8.8 x 4.9 mm in a slightly larger hole.", "Triangle on the face."],
)
VL = hv("level")
P.part(
    "knob_level",
    "MIC 2 LEVEL knob",
    "knob",
    dict(dia=drw(10.6, "M6", "knob", 0.3), protrude=hh("level")),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#17181a", body_color="#17181a", ribs=18),
    dims=dict(
        top_dia=photo(8.6, "B_MIC", "flat top", 0.5),
        groove_count=photo(18, "B_MIC", "grooves on the near half counted", 3),
        pointer_l=photo(4.0, "B_MIC", "fine sunk line on the top", 0.6),
    ),
    profile=dict(
        what="fluted knob with a flat top and a sunk line; height 0 is the wall",
        c="photo",
        src="B_MIC",
        tol=0.5,
        solids=[
            dict(
                rz=[[0, 0.5], [5.2, 0.5], [5.3, 0.7], [5.0, R(VL - 1.6)], [4.6, R(VL - 0.5)], [4.3, VL], [0, VL]],
                colour="#17181a",
            )
        ]
        + [
            dict(
                rz=capsule(0.4, 14),
                at=[R(5.25 * math.sin(2 * math.pi * k / 18), 3), R(-5.25 * math.cos(2 * math.pi * k / 18), 3), 2.0],
                cut=True,
            )
            for k in range(18)
        ]
        + [dict(box=[0.45, 4.2, 1.0], at=[0, -2.4, R(VL - 0.25)], cut=True), dict(cyl=[6, 6], at=[0, 0, -4])],
    ),
    material="plastic",
    colour="#17181a",
    finish="satin black",
    motion=dict(kind="rotate", axis="out of the wall", range_deg=photo(300, "REAR", "printed end marks", 10)),
    refs=[("B_MIC", "close up"), ("U_BACK4", "from above"), ("K_REAR", "straight on")],
    build=["Turn the body.", "Cut fine grooves round it.", "Sink the pointer line."],
    unknown=["shaft"],
)
OUTL = [[0, -1.5]]
MR = hv("midi")
MUP = -0.8
TURN = (-40, -40, 0, 40, 40)
PINS = [(R(3.45 * math.sin(math.radians(a))), R(3.45 * math.cos(math.radians(a)) + MUP)) for a in (90, 45, 0, -45, -90)]
SHELL = [
    [R(8.8 * math.cos(math.radians(a))), R(8.8 * math.sin(math.radians(a)))] for a in [116.1 + 307.8 * k / 40 for k in range(41)]
]  # circle with a flat edge below
P.part(
    "midi_socket",
    "MIDI socket, 5-pin DIN, sunk behind a round hole",
    "socket",
    dict(dia=drw(17.5, "M6", "metal shell; its edge lies behind the hole of the wall", 0.3), protrude=hh("midi")),
    look=dict(type="socket", style="din_5"),
    dims=dict(
        opening_dia=photo(16.8, "K_REAR", "round hole in the wall, on two real photos laid flat", 0.3),
        shell_inner_dia=photo(13.8, "B_BACK", "front edge of the opening in the metal shell", 0.3),
        shell_flat=photo(7.1, "B_BACK", "straight lower edge of the shell below the centre of the hole", 0.4),
        shell_below_wall=photo(1.9, "U_BACK2", "shift between two real photos taken from different heights", 0.6),
        insert_dia=photo(11.8, "B_BACK", "round insert", 0.3),
        insert_below_wall=photo(2.6, "U_BACK2", "shift between two real photos taken from different heights", 0.6),
        insert_up=photo(0.8, "B_BACK", "insert and shell sit this much above the centre of the hole", 0.3),
        pin_circle_dia=photo(6.9, "B_BACK", "five holes", 0.3),
        key_w=photo(2.4, "B_BACK", "notch on top", 0.3),
        key_h=photo(1.7, "B_BACK", "notch on top", 0.3),
        slot_l=photo(3.4, "B_BACK", "slot through each hole, end to end", 0.4),
    ),
    profile=dict(
        what="sunk metal shell with a straight lower edge, gap and round insert with five holes; height 0 is the wall, all of it lies below",
        c="photo",
        src="B_BACK",
        tol=0.4,
        solids=[
            dict(xy=SHELL, h=7.1, at=[0, MUP, -9], colour="#c4c4c2", metal=True),
            dict(cyl=[13.8, 9], at=[0, MUP, -8.6], cut=True),
            dict(cyl=[17, 0.5], at=[0, 0, -9.6], colour="#08080a"),
            dict(cyl=[11.8, 6.4], at=[0, MUP, -9], colour="#17181a"),
            dict(box=[2.4, 2.4, 6], at=[0, R(MUP - 5.4), -5.0], cut=True),
        ]
        + [dict(cyl=[1.6, 6], at=[x, y, -6.2], cut=True) for x, y in PINS]
        + [dict(box=[0.6, 3.4, 6], at=[x, y, -6.2], turn=a, cut=True) for (x, y), a in zip(PINS, TURN)],
    ),
    material="nickel plated steel, black plastic",
    colour="#17181a",
    finish="bright shell, satin insert",
    standard="din_5_midi",
    detail=[
        "The wall has a plain round hole; shell and insert sit behind it, nothing stands out.",
        "The shell is cut straight along the bottom: a dark gap shows below it, with the edge of the circuit board far behind.",
        "Notch on top, five holes on a half circle below.",
        "Each hole is round with a thin slot through it; the slots of the four outer holes lean about 40 degrees.",
        "The maker render shows a full ring in front of the wall; four real photos show the sunk shell, and they were followed.",
    ],
    refs=[
        ("B_MIC", "three close up"),
        ("B_BACK", "nearly straight, sharp"),
        ("U_BACK2", "from above, board visible in the gap"),
        ("K_REAR", "straight on"),
    ],
    build=[
        "Round hole in the wall.",
        "Bright shell behind it with a straight lower edge.",
        "Black insert with a notch and five slotted holes.",
    ],
)
FR_, ML = hv("xlrf"), hv("xlrm")
P.part(
    "xlr_female",
    "Microphone socket, XLR female",
    "socket",
    dict(dia=drw(23.3, "M6", "ring", 0.3), protrude=hh("xlrf")),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        ring_inner_dia=photo(19.6, "REAR", "inner edge of the ring", 0.4),
        insert_dia=photo(15.2, "REAR", "round insert", 0.4),
        pin_hole_dia=photo(2.6, "REAR", "three holes", 0.3),
        pin_spread=photo(8.1, "REAR", "left to right hole", 0.2),
        pin_row=photo(4.0, "REAR", "third hole below the others", 0.3),
        gap_depth=est(12, "XLR contacts need 12 mm; the ground stays black", 3),
    ),
    profile=dict(
        what="raised ring, deep gap and round insert with three holes; height 0 is the wall",
        c="photo",
        src="B_MIC",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [9.8, -12],
                    [10.6, -12],
                    [10.6, 0],
                    [11.65, 0],
                    [11.65, R(FR_ - 0.5)],
                    [11.3, FR_],
                    [10.3, FR_],
                    [9.9, R(FR_ - 0.4)],
                    [9.8, R(FR_ - 0.8)],
                    [9.8, -12],
                ],
                colour="#17181a",
            ),
            dict(rz=[[0, -12], [7.6, -12], [7.6, R(FR_ - 0.9)], [7.35, R(FR_ - 0.6)], [0, R(FR_ - 0.6)]], colour="#1a1b1d"),
            dict(box=[1.4, 1.6, 12], r=0.5, at=[-4.9, -6.2, -12.1], turn=-40, colour="#1a1b1d"),
        ]
        + [dict(cyl=[2.6, 11], at=[x, y, -8], cut=True) for x, y in ((-4.05, 0), (4.05, 0), (0, 4.0))]
        + [
            dict(cyl=[21, 0.5], at=[0, 0, -12.3], colour="#070708"),
            dict(box=[4.4, 1.2, 6], at=[0, -8.9, -6.4], colour="#26282b"),
        ],
    ),
    material="black plastic",
    colour="#17181a",
    finish="satin black",
    standard="xlr_female_d",
    detail=[
        "A relief of the socket maker lies between the two upper holes: leave it blank.",
        "Small key bump at the upper left of the insert, latch at the top of the gap.",
    ],
    mount="two black pan head screws, 19 x 24 mm pattern",
    refs=[("B_MIC", "both close up"), ("U_BACK4", "from above"), ("K_REAR", "straight on")],
    build=["Ring round a deep gap.", "Insert 15.2 mm with three holes.", "Latch at the top."],
    unknown=["maker of the socket"],
)
P.part(
    "xlr_male",
    "Output socket, XLR male",
    "socket",
    dict(dia=drw(22.7, "M6", "ring", 0.3), protrude=hh("xlrm")),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        opening_inner_dia=photo(18.8, "REAR", "hollow", 0.4),
        pin_dia=photo(2.3, "REAR", "gold pins", 0.4),
        pin_spread=photo(7.9, "REAR", "left to right pin", 0.2),
        pin_row=photo(4.0, "REAR", "third pin below the others", 0.3),
        hollow_depth=est(14, "usual depth of an XLR hollow", 3),
    ),
    profile=dict(
        what="raised ring round a hollow with three gold pins; height 0 is the wall",
        c="photo",
        src="B_BACK",
        tol=0.4,
        solids=[
            dict(
                rz=[
                    [9.4, -14],
                    [10.6, -14],
                    [10.6, 0],
                    [11.35, 0],
                    [11.35, R(ML - 0.5)],
                    [11.0, ML],
                    [9.8, ML],
                    [9.4, R(ML - 0.5)],
                    [9.4, -14],
                ],
                colour="#17181a",
            ),
            dict(cyl=[21, 0.6], at=[0, 0, -14.4], colour="#08080a"),
            dict(box=[7.0, 0.5, 9], at=[0, -9.05, R(ML - 9.4)], colour="#c9cbcc", metal=True),
        ]
        + [
            dict(rz=[[0, 0], [1.15, 0], [1.15, 10.6], [0.7, 11.6], [0, 11.8]], at=[x, y, -13.8], colour="#d9b45a", metal=True)
            for x, y in ((-3.95, 0), (3.95, 0), (0, 4.0))
        ],
    ),
    material="black plastic, gold plated pins, bright latch strip",
    colour="#17181a",
    finish="satin black",
    standard="xlr_male_d",
    detail=["A bright metal strip lies at the top of the hollow.", "Three gold pins, the third one below the two others."],
    mount="two black pan head screws, 19 x 24 mm pattern",
    refs=[("B_BACK", "three close up"), ("U_BACK3", "from above"), ("K_REAR", "straight on")],
    build=["Ring round a hollow.", "Three gold pins and the bright strip."],
    unknown=["maker of the socket"],
)
IH = hv("inlet")
turn180 = lambda L: [[-a, -b_] for a, b_ in L]
HOLLOW = turn180([[-12.1, -2.6], [12.1, -2.6], [12.1, 8.9], [7.6, 13.4], [-7.6, 13.4], [-12.1, 8.9]])
FLANGE = [
    [-14.2, -13.6],
    [-12.0, -16.1],
    [12.0, -16.1],
    [14.2, -13.6],
    [21.3, -2.6],
    [21.7, 0],
    [21.3, 2.6],
    [14.2, 13.6],
    [12.0, 16.1],
    [-12.0, 16.1],
    [-14.2, 13.6],
    [-21.3, 2.6],
    [-21.7, 0],
    [-21.3, -2.6],
]
P.part(
    "mains_inlet",
    "Mains inlet IEC C14 with fuse drawer",
    "socket",
    dict(w=photo(43.4, "REAR", "flange with its two ears", 0.3), hgt=photo(32.4, "REAR", "flange", 0.3), protrude=hh("inlet")),
    look=dict(type="socket", style="iec_c14 fuse"),
    dims=dict(
        flange_t=est(2.4, "step round the face, seen but not measured", 0.8),
        face_w=photo(28.4, "REAR", "raised face", 0.3),
        hollow_w=photo(24.2, "REAR", "hollow for the plug", 0.3),
        hollow_h=photo(16.0, "REAR", "same", 0.3),
        corner_cut=photo(4.5, "REAR", "two upper corners", 0.5),
        drawer_w=photo(24.2, "REAR", "fuse drawer", 0.5),
        screw_spread=photo(36.2, "REAR", "screws in the ears", 0.4),
        pin_spread=photo(14.0, "REAR", "outer pins", 0.4),
        hollow_depth=est(16.0, "IEC 60320 C14", 1),
    ),
    profile=dict(
        what="flange with two ears, raised face with the hollow of a C14 inlet on top and the fuse drawer below; height 0 is the wall",
        c="photo",
        src="U_BACK3",
        tol=0.4,
        solids=[
            dict(xy=FLANGE, h=2.4),
            dict(inset=[[0, 2.3], [0, R(IH - 0.4)], [0.4, IH]], w=28.4, d=32.0, r=2.4),
            dict(xy=HOLLOW, h=IH + 4, at=[0, 0, -1.0], cut=True),
            dict(xy=rrect(26, 29, 1), holes=[HOLLOW], h=15.4, at=[0, 0, -15.0]),
            dict(box=[26, 18, 0.5], at=[0, -5.4, -15.5], colour="#0a0a0b"),
        ]
        + [
            dict(box=[2.0, 4.0, 13.5], bevel=0.4, at=[x, y, -15.0], colour="#c4c5c6", metal=True)
            for x, y in ((-7.0, -3.4), (7.0, -3.4), (0, -7.6))
        ]
        + [
            dict(
                xy=rrect(24.6, 11.0, 0.6, 0, 8.6),
                holes=[rrect(24.1, 10.5, 0.5, 0, 8.6)],
                h=0.06,
                at=[0, 0, R(IH - 0.02)],
                colour="#050506",
            ),
            dict(xy=rrect(13.8, 4.2, 1.0, 0, 8.4), holes=[rrect(13.2, 3.6, 0.8, 0, 8.4)], h=0.12, at=[0, 0, R(IH - 0.02)]),
        ],
    ),
    material="black plastic, tin plated pins",
    colour="#17181a",
    finish="satin, fine grain",
    standard="iec_c14_fused",
    detail=[
        "On current units the hollow is on top and the fuse drawer below; the maker's picture and the first units show the same part turned by 180 degrees.",
        "On the drawer in relief: USE ONLY WITH A 250V FUSE and the sign of a fuse.",
        "Two black screws hold the ears.",
    ],
    refs=[
        ("U_BACK3", "close up from above"),
        ("K_REAR", "straight on"),
        ("B_BACK", "first unit, turned round"),
        ("REAR", "maker picture, turned round"),
    ],
    build=[
        "Flange with two ears, then the raised face.",
        "Hollow with two cut corners on top, three pins.",
        "Fuse drawer below with its joint line and relief.",
    ],
    unknown=["maker of the inlet"],
)
KR = hv("rocker") / 7.25
ROCK = [
    [a, R(b_ * KR) if b_ > 0 else b_]
    for a, b_ in [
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
]
P.part(
    "power_rocker",
    "Power switch",
    "switch",
    dict(w=photo(21.0, "REAR", "frame", 0.3), hgt=photo(14.5, "REAR", "frame", 0.3), protrude=hh("rocker")),
    look=dict(type="switch", style="rocker", cap_color="#141517"),
    dims=dict(
        frame_t=est(2.0, "as on the DJX900USB of the same maker", 0.5),
        window_w=photo(16.6, "REAR", "window for the rocker", 0.4),
        window_h=photo(11.5, "REAR", "same", 0.4),
        mark_h=photo(3.9, "REAR", "white I", 0.3),
        mark_w=photo(0.8, "REAR", "white I", 0.2),
    ),
    profile=dict(
        what="frame and a rocker with a ridge; height 0 is the wall",
        c="photo",
        src="U_BACK3",
        tol=0.6,
        solids=[
            dict(xy=rrect(21.0, 14.5, 0.6), holes=[rrect(16.8, 11.7, 0.3)], h=2.0),
            dict(box=[17.2, 12.1, 0.5], at=[0, 0, -3.4], colour="#08080a"),
            dict(pts=ROCK, d=11.3, colour="#161719"),
            dict(box=[0.8, 3.9, 0.08], at=[-5.0, 0, R(3.2 * KR)], colour="#e8ecee"),
        ],
    ),
    material="black plastic",
    colour="#141517",
    finish="frame satin, rocker finely grained",
    standard="rocker_13x19",
    detail=["The half with the white I lies on the side of the end wall.", "The other half faces away."],
    motion=dict(kind="rocker", axis="upright", positions=2),
    refs=[("U_BACK3", "close up from above"), ("B_BACK", "first unit"), ("K_REAR", "straight on")],
    build=["Frame 21 x 14.5 mm, 2 mm high.", "Rocker with a ridge.", "White I."],
    unknown=["mark on the half that faces away"],
)
P.part(
    "power_cord",
    "Mains cord (loose)",
    "cable",
    dict(w=est(170, "coil as it lies in the carton", 40), d=est(120, "same", 40), h=est(24, "thickness of the plug", 6)),
    look=dict(type="label"),
    dims=dict(cable_dia=est(7.0, "usual cord with three wires", 1)),
    profile=dict(
        what="coil of round cable; only for a picture of the whole set",
        c="est",
        src=None,
        tol=30,
        solids=[
            dict(
                path=[
                    [R(70 * math.cos(math.radians(a))), R(45 * math.sin(math.radians(a))), R(4 + a / 360 * 7.2)]
                    for a in range(0, 721, 20)
                ],
                dia=7.0,
                colour="#141414",
            )
        ],
    ),
    material="black PVC",
    colour="#141414",
    finish="satin",
    refs=[("K_EARS", "cord beside the rack ears"), ("B_BOX", "everything in the carton")],
    build=["Only needed for a picture of the whole set."],
    unknown=["length"],
)
EA = HH["ear"][0]
P.part(
    "rack_ear",
    "Rack ear (loose, in the box)",
    "other",
    dict(w=est(EA[0], "read on one angled photo, scaled by the mixer", 8), d=est(EA[1], "same", 15), h=est(EA[2], "same", 8)),
    look=dict(type="label"),
    dims=dict(sheet=est(2.0, "usual steel of a rack ear", 0.5)),
    profile=dict(
        what="angle of sheet; only for a picture of the whole set",
        c="est",
        src=None,
        tol=10,
        solids=[
            dict(box=[EA[0], EA[1], 2.0], r=1.0, colour="#17181a"),
            dict(box=[2.0, EA[1], EA[2]], at=[R(1 - EA[0] / 2), 0, 0], colour="#17181a"),
        ],
    ),
    material="sheet steel, painted black",
    colour="#17181a",
    finish="satin black",
    refs=[("K_EARS", "both ears"), ("K_BOTTOM2", "ears in their bags beside the mixer")],
    build=["Only needed for a picture of the whole set."],
    unknown=["true size and holes: no straight picture was found"],
)

# ---- places: case, plate, screws ----------------------------------------------------------------------------------------------
ph = lambda v, src, how, tol=0.3: photo(R(v), src, how, tol)
FACE = hh("plate")
low = lambda mm, tol=0.4: photo(R(H_ - mm), HH["plate"][2], f"{mm:g} mm below the face of the plate", tol)
G = lambda k: S[k]
P.place("case", "case", ph(CMX, "REAR", "middle of the ends"), hh("rear_y", R(CMY - RY)), FOOT)
P.place("face_plate", "plate", drw(160.0, "Q7", "F0"), drw(R(D / 2, 1), "Q7", "F0"), low(PT_), parent="case")
P.place(
    "inner_board",
    "case.inner_board",
    est(160.0, "middle", 3),
    est(CMY, "middle", 3),
    est(R(H_ - PT_ - 18), "hidden, below the switches", 5),
    parent="case",
)
for n, (x, y) in enumerate(FEET, 1):
    P.place(
        "foot",
        f"case.foot_{n}",
        ph(x, "K_BOTTOM2", "underside laid flat", 1),
        ph(y, "K_BOTTOM2", "underside laid flat", 1),
        0.0,
        parent="case",
    )
for n, (x, y) in enumerate(U["well_screws"], 1):
    P.place(
        "bottom_screw",
        f"case.bottom_screw_{n}",
        ph(x, "K_BOTTOM2", "underside laid flat", 1),
        ph(y, "K_BOTTOM2", "underside laid flat", 1),
        est(R(F_ + 2.0), "floor of the long recess", 0.8),
        face="bottom",
        rot=20,
        parent="case",
    )
P.place(
    "bottom_screw_bright",
    "case.bottom_screw_bright",
    ph(U["dimple"][0], "K_BOTTOM2", "underside laid flat", 1),
    ph(U["dimple"][1], "K_BOTTOM2", "underside laid flat", 1),
    est(R(F_ + 2.0), "floor of the dimple", 0.8),
    face="bottom",
    rot=20,
    parent="case",
)
P.place(
    "rating_label",
    "case.rating_label",
    ph(LB[0], "K_BOTTOM2", "underside laid flat", 1),
    ph(LB[1], "K_BOTTOM2", "underside laid flat", 1),
    FOOT,
    face="bottom",
    parent="case",
)
for n in range(1, 23):
    q = S2[f"s{n}"]
    P.place("plate_screw", f"plate.screw_{n}", q.x, q.y, FACE, face="top", rot=(n * 37) % 90, parent="plate")
P.place(
    "xf_plate",
    "plate.crossfader_plate",
    ph(154.0, "U_FL", "middle of the joint, three real photos", 0.3),
    ph(361.25, "U_FL", "middle of the joint", 0.3),
    low(PT_),
    parent="plate",
)
for n in range(23, 27):
    q = S2[f"s{n}"]
    P.place(
        "xf_screw",
        f"plate.crossfader_screw_{n - 22}",
        q.x,
        q.y,
        FACE,
        face="top",
        rot=(n * 37) % 90,
        parent="plate.crossfader_plate",
    )

# ---- places: controls on the top. Places are read on the maker's straight picture and agree with eight real photos within 0.2 mm ------------
KN = lambda n: G(f"knob_F{n}")
BIG = lambda n: G(f"big_F{n}")
SM = lambda n: G(f"small_F{n}")
blk = lambda n, y: (SM(n).x, ph(y, "U_RM", "black key: middle between its edges on the drawing and the real photo", 0.25))
RK = lambda n: G(f"rk_F{n}")
LED = lambda n, row=False: G(f"{'ledr' if row else 'led'}_F{n}")


def lamp(kind, id, shape, section, name, lit=False, **kw):
    P.put(
        kind,
        id,
        shape,
        section,
        name,
        lit=bool(lit),
        light=dict(led_yellow="#ffb52e", led_red="#ff2a24", led_green="#8dff5a")[kind],
        **kw,
    )


s = "microphone"
P.put("knob_grey", "mic.gain", KN(3770), s, "Microphone gain", rot_deg=-20, label="GAIN", manual_ref="1")
for band, n, a in (("high", 3788, 0), ("mid", 3734, -25), ("low", 3752, -45)):
    P.put("knob_black", f"mic.eq_{band}", KN(n), s, f"Microphone EQ {band}", rot_deg=a, label=band.upper())
lamp("led_yellow", "mic.xmc_vu_lamp", LED(3161), s, "Compressor level lamp", label="XMC VU")
lamp("led_red", "mic.in_vu_lamp", LED(3162), s, "Input level lamp", True, label="IN VU")
P.put("key_black", "mic.vu_select", blk(2704, 38.45), s, "Microphone meter: compressor or input")
for id, n, name, words in (
    ("mic.setup", 2739, "Microphone setup", "MIC SETUP"),
    ("mic.xmc_on", 2774, "Microphone compressor on", "XMC ON"),
    ("mic.fx_on", 2809, "Microphone effect on", "MIC FX ON"),
    ("mic.talk_on", 2844, "Talkover on", "TALK ON"),
):
    P.put("key_small", id, SM(n), s, name, label=words, lit=True)
P.put("key_big", "mic.on", BIG(3055), s, "Microphone on or off", label="ON/OFF", lit=True)
P.put(
    "meter_channel",
    "mic.level_meter",
    (ph(50.2, "U_RL", "window laid flat", 0.3), ph(58.4, "U_RL", "window laid flat", 0.3)),
    s,
    "Microphone level",
    leds=dict(count=7, pitch=CP, y0=R(58.4 - 3 * CP), w=4.6, d=1.6, columns=[50.2], lit=4, shape="rect"),
)
CHAN = [(1, 3680, 3716, 3608, 3644), (2, 3698, 3806, 3626, 3662), (3, 3482, 3572, 3320, 3356), (4, 3500, 3590, 3338, 3374)]
ROT = [(-20, -75, 0, -100), (-75, -100, -45, -25), (25, -125, -100, -25), (-20, -25, 50, -50)]
MXS = [97.9, 145.6, 193.2, 240.7]
CAPY = [274.4, 295.0, 279.7, 300.1]
for (n, g, h, m_, l), rot in zip(CHAN, ROT):
    s, i = f"channel {n}", n - 1
    P.put("knob_grey", f"mixer.gain_{n}", KN(g), s, f"Channel {n} gain", rot_deg=rot[0], label="GAIN")
    for band, k, a in (("high", h, rot[1]), ("mid", m_, rot[2]), ("low", l, rot[3])):
        P.put("knob_black", f"mixer.eq_{band}_{n}", KN(k), s, f"Channel {n} EQ {band}", rot_deg=a, label=band.upper())
    a = 3163 + 4 * i
    lamp("led_yellow", f"mixer.source_{n}_phono_lamp", LED(a), s, f"Channel {n} phono/line lamp", label="PHONO/LINE")
    lamp("led_red", f"mixer.source_{n}_line_lamp", LED(a + 1), s, f"Channel {n} line lamp", True, label="LINE")
    P.put("key_black", f"mixer.source_{n}", blk(2711 + 7 * i, 38.45), s, f"Channel {n} input", positions=["PHONO/LINE", "LINE"])
    P.put(
        "meter_channel",
        f"mixer.level_meter_{n}",
        (ph(MXS[i], "U_RM", "window laid flat", 0.3), ph(58.4, "U_RM", "window laid flat", 0.3)),
        s,
        f"Channel {n} level",
        leds=dict(count=7, pitch=CP, y0=R(58.4 - 3 * CP), w=4.6, d=1.6, columns=[MXS[i]], lit=4, shape="rect"),
    )
    lamp("led_yellow", f"mixer.eq_multi_{n}_lamp", LED(a + 2), s, f"Channel {n} EQ mode lamp multi", label="MULTI")
    lamp("led_green", f"mixer.eq_single_{n}_lamp", LED(a + 3), s, f"Channel {n} EQ mode lamp single", True, label="SINGLE")
    P.put("key_black", f"mixer.eq_mode_{n}", blk(2746 + 7 * i, 85.3), s, f"Channel {n} EQ mode", label="MODE")
    for p, k in ((1, 2781 + 7 * i), (2, 2816 + 7 * i), (3, 3026 + 7 * i)):
        P.put("key_small", f"mixer.eq_preset_{n}_{p}", SM(k), s, f"Channel {n} EQ preset {p}", label=f"P{p}", lit=False)
    P.put("key_big", f"mixer.pfl_{n}", BIG(3090 + 5 * i), s, f"Channel {n} pre-listen", label="PFL", lit=True, light="#5cc4ff")
    x = S2[f"slot{n}"].x
    P.put(
        "fader_cap",
        f"mixer.channel_fader_{n}",
        (x, ph(CAPY[i], "TOP", "place of the white line on the maker picture less 0.4 for its height above the plate", 0.5)),
        s,
        f"Channel {n} fader",
        slot=dict(x=R(x), y0=259.4, y1=315.8, w=3.25, r=1.62),
    )
    c_ = G(("curvesw_F3318", "curvesw_F3316", "curvesw_F3314", "curvesw_F3312")[i])
    P.place("curve_window", f"mixer.fader_curve_{n}_window", c_.x, c_.y, FACE, parent="plate")
    P.place(
        "curve_slider",
        f"mixer.fader_curve_{n}_slider",
        c_.x,
        ph(c_.y + 2.7, "TOP", "slider in the window", 0.4),
        FACE,
        parent="plate",
        note="stands in front: SOFT",
    )
    P.control_of(
        [f"mixer.fader_curve_{n}_window", f"mixer.fader_curve_{n}_slider"],
        f"mixer.fader_curve_{n}",
        c_,
        s,
        f"Channel {n} fader curve",
        "switch",
        src="TOP",
        tol=0.2,
        w=5.0,
        d=11.7,
        h=R(SH),
        style="slide",
        position=2,
        positions=["SHARP", "MID", "SOFT"],
        label="CURVE",
    )
    a = 3241 + 2 * i
    lamp("led_yellow", f"mixer.cf_assign_{n}_a_lamp", LED(a), s, f"Channel {n} crossfader side A lamp", label="A")
    lamp("led_yellow", f"mixer.cf_assign_{n}_b_lamp", LED(a + 1), s, f"Channel {n} crossfader side B lamp", True, label="B")
    P.put("key_round", f"mixer.cf_assign_{n}", RK(3851 + 3 * i), s, f"Channel {n} crossfader assign", label="CF ASSIGN")
s = "main output"
P.put(
    "meter_main",
    "mixer.master_meter",
    (ph(265.3, "U_RR", "window laid flat", 0.3), ph(70.5, "TOP", "window", 0.4)),
    s,
    "Main level",
    leds=dict(count=22, pitch=CP, y0=R(70.35 - 10.5 * CP), w=4.3, d=1.6, columns=[259.8, 270.8], lit=15, shape="rect"),
    label="OUTPUT LEVEL",
)
P.put("knob_black", "mixer.output_a", KN(3518), s, "Output A level", rot_deg=0, label="OUTPUT A")
P.put("knob_black", "mixer.balance_a", KN(3536), s, "Output A balance", rot_deg=-45, label="BALANCE A")
P.put("knob_black", "mixer.output_b", KN(3554), s, "Output B level", rot_deg=-105, label="OUTPUT B")
P.put("key_big", "mixer.ultramize", BIG(3150), s, "Ultramize on or off", label="ON/OFF", group_label="ULTRAMIZE", lit=False)
P.put(
    "key_big",
    "mixer.user_settings_load",
    BIG(3155),
    s,
    "Load user settings",
    label="LOAD",
    group_label="USER SETTINGS",
    lit=False,
)
s = "phones"
P.put(
    "phones_jack",
    "phones.jack",
    (ph(279.1, "TOP", "hole", 0.3), ph(167.7, "TOP", "hole", 0.3)),
    s,
    "Headphones 6.35 mm",
    label="PHONES",
)
P.put("knob_black", "mixer.phones_level", KN(3392), s, "Phones level", rot_deg=-75, label="OUTPUT")
P.put("knob_black", "mixer.phones_mix", KN(3410), s, "Phones mix: pre-listen to programme", rot_deg=-75, label="MIX")
P.put("key_big", "mixer.punch_snare", BIG(3135), s, "Punch EQ snare", label="SNARE", group_label="PUNCH EQ", lit=True)
P.put(
    "key_big", "mixer.punch_bass", BIG(3140), s, "Punch EQ bass", label="BASS", group_label="PUNCH EQ", lit=True, light="#5cc4ff"
)
P.put("key_big", "mixer.phones_split", BIG(3145), s, "Phones split", label="SPLIT", lit=True, light="#5cc4ff")
s = "display"
P.put(
    "lcd_window",
    "fx.display",
    (ph(154.02, "TOP", "window", 0.3), ph(167.6, "TOP", "middle of the bar, without its tab", 0.3)),
    s,
    "Display",
    z_base=low(1.6),
)
P.place("lcd_tab", "fx.display_tab", drw(154.02, "Q7", "F65"), drw(180.95, "Q7", "F65"), low(1.6), parent="plate")
P.put("encoder", "fx.console_setup", G("enc_F3232"), s, "Console setup", label="CONSOLE SETUP")
P.put("key_round", "fx.bpm_adjust_down", RK(3869), s, "BPM adjust down", label="ADJUST")
P.put("key_round", "fx.bpm_adjust_up", RK(3830), s, "BPM adjust up", label="ADJUST")
P.put(
    "key_big", "fx.midi_start", BIG(3130), s, "MIDI start, stop, escape", label="MIDI START-STOP/ ESC", lit=True, light="#5cc4ff"
)
for u, tap, enc, sel, par, dfl, b1, b2, asg, on, dep, rot in (
    (1, 2858, 3236, 2865, 2872, 2879, 3836, 3824, 2886, 3060, 3446, -105),
    (2, 3019, 3224, 2998, 3005, 3012, 3872, 3833, 2991, 3125, 3428, -75),
):
    s = f"effects {u}"
    P.put("key_small", f"fx.tap_{u}", SM(tap), s, f"Effect {u} auto BPM, tap", label="TAP", group_label="AUTO BPM", lit=True)
    P.put("encoder", f"fx.param_{u}", G(f"enc_F{enc}"), s, f"Effect {u} parameter", label="PARAM")
    P.put(
        "key_small",
        f"fx.select_{u}",
        SM(sel),
        s,
        f"Effect {u} select, low band",
        label="SELECT/ LOW",
        group_label="EFFECT/BAND",
        lit=True,
    )
    P.put(
        "key_small",
        f"fx.band_param_{u}",
        SM(par),
        s,
        f"Effect {u} parameter, mid band",
        label="PARAM/ MID",
        group_label="EFFECT/BAND",
        lit=True,
    )
    P.put(
        "key_small",
        f"fx.default_{u}",
        SM(dfl),
        s,
        f"Effect {u} default, high band",
        label="DEFAULT/ HIGH",
        group_label="EFFECT/BAND",
        lit=True,
    )
    P.put("key_round", f"fx.beat_down_{u}", RK(b1), s, f"Effect {u} beat down", label="BEAT")
    P.put("key_round", f"fx.beat_up_{u}", RK(b2), s, f"Effect {u} beat up", label="BEAT")
    P.put("key_small", f"fx.assign_{u}", SM(asg), s, f"Effect {u} assign", label=f"FX{u} ASSIGN", lit=True)
    P.put("key_big", f"fx.on_{u}", BIG(on), s, f"Effect {u} on", label="FX ON", lit=True)
    P.put("knob_black", f"fx.depth_{u}", KN(dep), s, f"Effect {u} depth", rot_deg=rot, label="DEPTH")
s = "sampler"
P.put("knob_black", "sampler.volume", KN(3464), s, "Sampler volume, mix", rot_deg=0, label="VOLUME/MIX")
P.put("key_small", "sampler.insert", SM(2851), s, "Sampler insert", label="INSERT", lit=True)
for k, n, w in zip((561, 560, 554, 555, 558, 557), range(1, 7), ("1", "2", "3", "4", "MIC", "MST")):
    lamp(
        "led_yellow",
        f"sampler.source_{n}_lamp",
        LED(k, True),
        s,
        f"Record source lamp {w}",
        n == 2,
        label=w,
        group_label="REC SOURCE",
    )
P.put("key_round", "sampler.source_down", RK(3839), s, "Record source down", label="REC SOURCE")
P.put("key_round", "sampler.source_up", RK(3842), s, "Record source up", label="REC SOURCE")
P.put("key_big", "sampler.pfl", BIG(3065), s, "Sampler pre-listen", label="PFL", lit=True, light="#5cc4ff")
for k, n, w in zip((568, 567, 566, 565, 564, 563), range(1, 7), ("1", "2", "4", "8", "16", "∞")):
    lamp(
        "led_yellow",
        f"sampler.length_{n}_lamp",
        LED(k, True),
        s,
        f"Sample length lamp {w}",
        n == 3,
        label=w,
        group_label="SAMPLE LENGTH",
    )
P.put("key_round", "sampler.length_down", RK(3845), s, "Sample length down", label="SAMPLE LENGTH")
P.put("key_round", "sampler.length_up", RK(3848), s, "Sample length up", label="SAMPLE LENGTH")
P.put("key_big", "sampler.record", BIG(3070), s, "Sampler record, in", label="RECORD/IN", lit=True, light="#5cc4ff")
P.put("key_black", "sampler.bank_assign", blk(2893, 288.4), s, "Bank assign", label="BANK ASSIGN")
for n, rv, lp, pl, md in ((1, 3240, 3249, 3075, 2900), (2, 3250, 3251, 3080, 2907)):
    lamp("led_red", f"sampler.reverse_{n}_lamp", LED(rv), s, f"Bank {n} reverse lamp", label="REVERSE")
    lamp("led_yellow", f"sampler.loop_{n}_lamp", LED(lp), s, f"Bank {n} loop lamp", True, label="LOOP")
    P.put("key_big", f"sampler.play_{n}", BIG(pl), s, f"Bank {n} play, out", label=f"PLAY/OUT (BANK {n})", lit=False)
    P.put("key_small", f"sampler.mode_{n}", SM(md), s, f"Bank {n} mode", label=f"MODE (BANK {n})", lit=n == 1)
P.put("key_big", "sampler.fx_on", BIG(3085), s, "Sampler effect on", label="SMP FX ON", lit=True)
P.put("key_small", "sampler.select", SM(2914), s, "Sampler effect select", label="SELECT", lit=False)
lamp("led_yellow", "sampler.cf_a_lamp", LED(3252), s, "Sampler crossfader side A lamp", label="A")
lamp("led_yellow", "sampler.cf_b_lamp", LED(3253), s, "Sampler crossfader side B lamp", label="B")
P.put("key_round", "sampler.cf_assign", RK(3827), s, "Sampler crossfader assign", label="CF ASSIGN")
P.put("key_small", "sampler.cf_start", SM(2921), s, "Start the sampler with the crossfader", label="CF START", lit=True)
s = "crossfader"
for u, hi, fu, mi, lo in (("a", 2928, 2935, 2977, 2984), ("b", 2956, 2949, 2963, 2970)):
    P.put("key_small", f"mixer.kill_high_{u}", SM(hi), s, f"Crossfader {u.upper()} high", label="HIGH", lit=True)
    P.put("key_small", f"mixer.kill_full_{u}", SM(fu), s, f"Crossfader {u.upper()} full frequency", label="FULL FREQ", lit=False)
    P.put("key_small", f"mixer.kill_mid_{u}", SM(mi), s, f"Crossfader {u.upper()} mid", label="MID", lit=True)
    P.put("key_small", f"mixer.kill_low_{u}", SM(lo), s, f"Crossfader {u.upper()} low", label="LOW", lit=True)
P.put("key_small", "mixer.cf_on", SM(2942), s, "Crossfader on", label="CF ON", lit=True, light="#5cc4ff")
P.put(
    "xfader_cap",
    "mixer.crossfader",
    (ph(154.0, "TOP", "white line on the maker picture", 0.3), ph(361.0, "TOP", "slot", 0.2)),
    s,
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=361.0, x0=125.8, x1=182.1, w=3.2, r=1.6),
    label="A",
    sublabel="B",
    note="the cap stands across its slot, long side toward the player",
)
for k, n, w in zip((548, 547, 546, 545, 544), range(1, 6), ("1", "2", "4", "8", "16")):
    lamp(
        "led_yellow", f"mixer.cf_beat_{n}_lamp", LED(k, True), s, f"Crossfader beat lamp {w}", n == 3, label=w, group_label="BEAT"
    )
P.put("key_round", "mixer.cf_beat_down", RK(3866), s, "Crossfader beat down", label="BEAT")
P.put("key_round", "mixer.cf_beat_up", RK(3863), s, "Crossfader beat up", label="BEAT")
P.put("key_big", "mixer.cf_bounce", BIG(3110), s, "Bounce to MIDI clock", label="BOUNCE TO MIDI CLK", lit=True)
P.put("key_big", "mixer.cf_reverse_tap", BIG(3120), s, "Crossfader reverse, tap", label="REVERSE TAP", lit=False)
P.put("key_big", "mixer.cf_reverse_hold", BIG(3115), s, "Crossfader reverse, hold", label="REVERSE HOLD", lit=True)
P.put("knob_curve", "mixer.xf_curve", G("curve_F3228"), s, "Crossfader curve", rot_deg=-90, label="CURVE")

# ---- places: rear wall. x as on the top, z above the desk ------------------------------------------------------------------------------
WALL = dict(face="rear", face_y=RY)
rp = lambda x, z, tol=0.25: (
    drw(x, "M6", "rear view drawing", tol),
    drw(R(F_ + z), "M6", "rear view drawing plus the feet", tol + 0.2),
)
for i, (id, name, word, group) in enumerate(
    [(f"ch{n}_{k}", f"Input {n} {k}", k.upper(), f"INPUT {n}") for n in (4, 3, 2, 1) for k in ("line", "phono")]
):
    for side, z, col in (("l", ZL, "white"), ("r", ZR, "red")):
        P.put(
            f"rca_{col}",
            f"io.{id}_{side}",
            rp(RX[i], z),
            "rear",
            f"{name}, {'left' if side == 'l' else 'right'}",
            label=word if side == "l" else None,
            side_label=side.upper(),
            group_label=group,
            **WALL,
        )
for x, id, name, word in zip(
    MX, ("main_a", "main_b", "tape"), ("Main out A", "Main out B", "Tape out"), ("OUT A", "OUT B", "TAPE")
):
    for side, z, col in (("l", MZL, "white"), ("r", MZR, "red")):
        P.put(
            f"rca_{col}",
            f"io.{id}_{side}",
            rp(x, z),
            "rear",
            f"{name}, {'left' if side == 'l' else 'right'}",
            label=word if side == "l" else None,
            side_label=side.upper(),
            group_label="MAIN OUT",
            **WALL,
        )
P.put("rca_gold", "io.spdif_out", rp(92.7, 15.1), "rear", "Digital out S/PDIF", label="DIGITAL OUT", sublabel="S/PDIF", **WALL)
for n, (x, z) in zip((2, 1), XF):
    P.put("xlr_female", f"io.mic_{n}", rp(x, z), "rear", f"Microphone {n}", label=f"MIC {n}", group_label="MIC INPUT", **WALL)
for (x, z), id, w in zip(XM, ("left", "right", "sub"), ("LEFT", "RIGHT", "SUBWOOFER")):
    P.put("xlr_male", f"io.out_a_{id}", rp(x, z), "rear", f"Out A {w.lower()}, XLR", label=w, group_label="OUT A", **WALL)
for (x, z), w in zip(MIDI, ("OUT", "THRU", "IN")):
    P.put("midi_socket", f"io.midi_{w.lower()}", rp(x, z), "rear", f"MIDI {w.lower()}", label=w, group_label="MIDI", **WALL)
for x, n in ((216.5, 4), (135.4, 2)):
    P.put(
        "ground_nut",
        f"io.ground_{n}",
        (
            ph(x, "REAR", "middle of the nut; the real rear photo agrees", 0.3),
            ph(F_ + 43.6, "REAR", "middle of the nut plus the feet", 0.5),
        ),
        "rear",
        f"Ground for the turntables, beside input {n}",
        label="GND",
        **WALL,
    )
for x, n in ((217.4, 4), (176.9, 3), (136.4, 2), (95.7, 1)):
    P.put(
        "push_key",
        f"io.phono_line_{n}",
        rp(x, 57.5),
        "rear",
        f"Input {n} phono or line",
        label="PHONO",
        sublabel="LINE",
        position=0,
        positions=["PHONO", "LINE"],
        **WALL,
    )
P.put("knob_level", "mic.level_2", rp(82.0, 50.8), "rear", "Microphone 2 level", label="LEVEL", **WALL)
P.put("mains_inlet", "io.mains", rp(292.6, 25.7), "rear", "Mains inlet with fuse", **WALL)
P.put(
    "power_rocker", "io.power", rp(292.8, 60.4), "rear", "Power switch", label="POWER", position=1, positions=["O", "I"], **WALL
)
RSC = [
    (11.7, 10.6),
    (86.0, 21.9),
    (115.1, 17.7),
    (129.1, 17.7),
    (213.0, 7.6),
    (206.2, 27.9),
    (158.9, 7.6),
    (179.1, 27.9),
    (186.1, 7.6),
    (233.1, 27.9),
    (70.5, 62.7),
    (51.6, 38.6),
    (41.1, 62.7),
    (22.1, 38.6),
    (115.1, 50.6),
    (155.7, 50.6),
    (196.4, 50.6),
    (237.1, 50.6),
    (88.9, 71.6),
    (170.1, 71.6),
]
for n, (x, z) in enumerate(RSC, 1):
    P.place(
        "rear_screw",
        f"case.rear_screw_{n}",
        drw(x, "M6", "rear view drawing", 0.25),
        hh("rear_y"),
        drw(R(F_ + z), "M6", "rear view drawing plus the feet", 0.4),
        face="rear",
        rot=(n * 41) % 90,
        parent="case",
    )
for n, x in enumerate((292.6 + 18.1, 292.6 - 18.1), 1):
    P.place(
        "rear_screw",
        f"case.inlet_screw_{n}",
        photo(R(x), "REAR", "screw in the ear of the inlet", 0.3),
        hh("rear_y", -2.4),
        drw(R(F_ + 25.7), "M6", "rear view drawing plus the feet", 0.4),
        face="rear",
        rot=(n * 41) % 90,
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
for n in (1, 2):
    P.place(
        "rack_ear",
        f"box.rack_ear_{n}",
        est(460 + 80 * n, "loose, in the box", 50),
        est(260, "loose, in the box", 50),
        0.0,
        shown=False,
    )

# ---- printing on the top. Order: fields first, then lines, scales, words and signs. Positions from the drawing; it lies on eight real photos within 0.2 mm ------
bounds = lambda pts, m=0.0: [
    R(min(q[0] for q in pts) - m),
    R(min(q[1] for q in pts) - m),
    R(max(q[0] for q in pts) + m),
    R(max(q[1] for q in pts) + m),
]
near_ = lambda a, b_: math.hypot(a[0] - b_[0], a[1] - b_[1])


def simp(pts, eps):
    """Douglas-Peucker for an open or closed outline"""
    if len(pts) < 3:
        return pts
    a, b_ = pts[0], pts[-1]
    L = math.hypot(b_[0] - a[0], b_[1] - a[1])
    far = [(abs((b_[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b_[1] - a[1])) / L if L > 1e-6 else near_(p, a)) for p in pts]
    k = max(range(len(pts)), key=lambda i: far[i])
    return [a, b_] if far[k] < eps else simp(pts[: k + 1], eps)[:-1] + simp(pts[k:], eps)


def outline(f, eps=0.025, close=True):
    p = [[R(a), R(b_)] for a, b_ in simp(f["pts"], eps)]
    return p if not close or p[0] == p[-1] else p + [p[0]]


fr = lambda f: [R(f[c]) for c in ("x0", "y0", "x1", "y1")]
Ff = lambda n: T.F[f"F{n}"]
SANS, FLATS, NARROW = "heavy wide square sans capitals", "heavy square sans capitals", "heavy narrow square sans capitals"
field = lambda n, **kw: P.print(
    "printed_fill", fr(Ff(n)), "Q7", color=FIELD, corner_r=R(Ff(n)["corner_r"]), note="blue-grey field", **kw
)
for n in (*range(524, 534), 535, 537, 539, 541, 543, 549, 569, 550, 551, 552, 553):
    field(n)
for n, what in (
    (2, "field round CONSOLE SETUP; its top runs under the tab of the display"),
    (523, "field round CF ON"),
    (522 if "F522" in T.F else 572, "field of side A"),
    (572, "field of side B"),
    (571, "field FX 1 with a hollow edge toward the display"),
    (570, "field FX 2 with a hollow edge toward the display"),
):
    P.print("printed_icon", fr(Ff(n)), "Q7", icon=what, outline=outline(Ff(n)), color=FIELD)
P.print("printed_fill", [17.85, 216.04, 52.11, 221.54], "Q7", color=FIELD, corner_r=1.59, note="field of the REC SOURCE lamps")
for x in (29.23, 40.66):
    P.print(
        "printed_line",
        [x - 0.2, 216.04, x + 0.2, 221.54],
        "U_L",
        points=[[x, 216.04], [x, 221.54]],
        line_mm=0.4,
        color=PLATEC,
        name="gap between the lamps of the channels, the pair behind it and MIC, MST",
    )

line = lambda n, wide=0.5, **kw: P.print(
    "printed_line",
    [
        R(Ff(n)["x0"] - (wide / 2 if Ff(n)["w"] < 0.1 else 0)),
        R(Ff(n)["y0"] - (wide / 2 if Ff(n)["h"] < 0.1 else 0)),
        R(Ff(n)["x1"] + (wide / 2 if Ff(n)["w"] < 0.1 else 0)),
        R(Ff(n)["y1"] + (wide / 2 if Ff(n)["h"] < 0.1 else 0)),
    ],
    "Q7",
    points=[[R(v) for v in Ff(n)["pts"][0]], [R(v) for v in Ff(n)["pts"][-1]]],
    line_mm=wide,
    color=WHITE,
    **kw,
)
for n in (*range(2576, 2585), *range(2602, 2611)):
    line(n)
for n in range(2585, 2589):
    line(n, 0.3, name="line beside EFFECT/BAND")
line(2598, 0.3, name="line from BEAT to BOUNCE TO MIDI CLK"), line(2599, 0.3, name="line between REVERSE TAP and REVERSE HOLD")
path = lambda n, wide, **kw: P.print(
    "printed_path", bounds(Ff(n)["pts"], wide / 2), "Q7", points=outline(Ff(n), 0.03, False), line_mm=wide, color=WHITE, **kw
)
path(2600, 0.3, name="bracket from PUNCH EQ to SNARE and BASS"), line(2601, 0.3, name="branch of the bracket to SNARE")
for n, what in (
    (2591, "sign of the middle curve"),
    (2593, "sign of the flat curve"),
    (2594, "sign of the steep curve, one half"),
    (2595, "sign of the steep curve, other half"),
):
    path(n, 0.35, of="mixer.xf_curve", name=what)
for n in (2590, 2592):
    line(n, 0.35, name="upper line of a curve sign")
P.print(
    "printed_lines",
    [276.0, 322.5, 282.4, 334.6],
    "Q7",
    points=[[R(v) for q in (Ff(n)["pts"][0], Ff(n)["pts"][-1]) for v in q] for n in (2589, 2596, 2597)],
    line_mm=0.5,
    color=WHITE,
    of="mixer.xf_curve",
    name="three marks round the CURVE knob",
)

# scales round the knobs: the true outline of every mark
KNOBS = {
    i["id"]: (float(i["a"]), float(i["b"])) for i in P.items if i["face"] == "top" and i["part"] in ("knob_grey", "knob_black")
}
kn = lambda f: min(KNOBS, key=lambda k: near_(KNOBS[k], (f["x"], f["y"])))
MARKS = {}
for f in T.F.values():
    if f["kind"] == "shape" and f.get("fill") == "#231f20" and 20 < len(f["pts"]) < 30 and f["w"] < 7.5 and f["h"] < 7.5:
        k = kn(f)
        far = max(near_(q, KNOBS[k]) for q in f["pts"])
        if 9.3 < far < 12 and near_(KNOBS[k], (f["x"], f["y"])) < 10:
            MARKS.setdefault(k, []).append(f)
for k, L in MARKS.items():
    o = [outline(f, 0.03) for f in L]
    P.print(
        "printed_icon",
        bounds([q for p in o for q in p]),
        "Q7",
        icon=f"scale of {len(L)} round-ended marks",
        outlines=o,
        color=WHITE,
        of=k,
    )
for n in (*range(2611, 2617), *range(2623, 2626), *range(2629, 2632), *range(2635, 2638)):
    f = Ff(n)
    P.print(
        "printed_icon",
        fr(f),
        "Q7",
        icon="ring with eleven or more round-ended marks; the knob covers its middle",
        outline=outline(f, 0.03),
        color=WHITE,
        of=kn(f),
    )
# lines beside the faders: tapered bars
bar = lambda b_: 5.5 < b_["w"] < 7.2 and 1.1 < b_["h"] < 1.4 and 262 < b_["y"] < 312
BARS = [f for f in T.F.values() if f["kind"] == "shape" and f.get("fill") == "#231f20" and bar(f)]
for n, x in enumerate((74.84, 122.48, 170.12, 217.76), 1):
    L = [outline(f, 0.03) for f in BARS if f["w"] > 5 and abs(f["x"] - x) < 14]
    assert len(L) == 20, len(L)
    P.print(
        "printed_icon",
        bounds([q for p in L for q in p]),
        "Q7",
        icon="ten tapered bars on each side of the fader, thick end outside",
        outlines=L,
        color=WHITE,
        of=f"mixer.channel_fader_{n}",
    )
L = [outline(Ff(n), 0.03) for n in range(502, 520)]
assert len(L) == 18, len(L)
P.print(
    "printed_icon",
    bounds([q for p in L for q in p]),
    "Q7",
    icon="nine tapered bars behind and in front of the crossfader",
    outlines=L,
    color=WHITE,
    of="mixer.crossfader",
)

# words: boxes round the letters of the drawing
LOWM = float(P.parts["meter_main"]["size"]["h"])


def words(text, *idx, font=FLATS, src="Q7", dx=0.0, **kw):
    b_ = [W_[i] for i in idx]
    P.text(
        text,
        [R(min(q[0] for q in b_) - dx), R(min(q[1] for q in b_)), R(max(q[2] for q in b_)), R(max(q[3] for q in b_))],
        src,
        color=kw.pop("color", WHITE),
        font=font,
        **kw,
    )


row = lambda text, idx, **kw: [words(text, *(i if isinstance(i, tuple) else (i,)), **kw) for i in idx]
for text, idx in (
    ("PROFESSIONAL", (4,)),
    ("DIGITAL", (10,)),
    ("DJ", (13,)),
    ("MIXER", (15,)),
    ("MIC", (23,)),
    ("CH-1", (24, 38, 25)),
    ("CH-2", (26, 39, 27)),
    ("CH-3", (28, 40, 29)),
    ("CH-4", (30, 41, 31)),
    ("MAIN", (33,)),
    ("OUTPUT", (35,)),
    ("ULTRAMIZE", (614,)),
    ("USER", (617,)),
    ("SETTINGS", (619,)),
    ("PHONES", (740,)),
    ("SAMPLER", (752,)),
    ("CROSSFADER", (968,)),
    ("OUTPUT", (63,)),
    ("LEVEL", (66,)),
    ("OUTPUT A", (225, 226)),
    ("BALANCE A", (444, 445)),
    ("OUTPUT B", (604, 605)),
    ("MIC", (456,)),
    ("SETUP", (473,)),
    ("XMC", (558,)),
    ("ON", (574,)),
    ("MIC FX", (620, 621)),
    ("ON", (645,)),
    ("TALK ON", (700, 701)),
    ("ON/OFF", (693,)),
    ("ON/OFF", (745,)),
    ("LOAD", (696,)),
    ("INSERT", (806,)),
    ("SNARE", (822,)),
    ("OUTPUT", (842,)),
    ("BASS", (890,)),
    ("SPLIT", (956,)),
    ("MIX", (954,)),
    ("VOLUME/MIX", (843,)),
    ("PUNCH EQ", (758, 760)),
    ("MIDI", (921,)),
    ("START-STOP/", (941, 944)),
    ("ESC", (950,)),
    ("FX ON", (919, 920)),
    ("FX ON", (923, 924)),
    ("FX1", (915,)),
    ("FX2", (916,)),
    ("RECORD/IN", (1077,)),
    ("BANK", (1067,)),
    ("ASSIGN", (1084,)),
    ("BOUNCE TO", (1078, 1079)),
    ("MIDI CLK", (1096, 1098)),
    ("CF ON", (1169, 1170)),
    ("SELECT", (1200,)),
    ("SMP FX ON", (1205, 1207, 1208)),
    ("CF ASSIGN", (1238, 1239)),
    ("CF START", (1240, 1241)),
    ("TAP", (1154,)),
    ("HOLD", (1157,)),
    ("CURVE", (1186,)),
    ("DIGITAL", (1245,)),
    ("ULTRACURVE", (1248,)),
    ("CROSSFADER", (1252,)),
):
    words(text, *idx, font=SANS)
row("GAIN", (220, 221, 222, 223, 224), font=SANS), row("HIGH", (436, 437, 438, 439, 440, 1167, 1173), font=SANS), row(
    "MID", (599, 600, 601, 602, 603, 1201, 1203), font=SANS
), row("LOW", (730, 731, 732, 733, 734, 1243, 1258), font=SANS)
row("MODE", (457, 460, 463, 466, 1129, 1164), font=SANS), row("P1", (560, 563, 566, 569), font=SANS), row(
    "P2", (622, 624, 626, 628), font=SANS
), row("P3", (702, 703, 704, 705), font=SANS), row("PFL", (958, 959, 960, 961, 962), font=SANS)
row("DEPTH", (947, 951), font=SANS), row("ASSIGN", (933, 935), font=SANS), row("CURVE", (1023, 1026, 1029, 1032), font=SANS), row(
    "FULL", (1168, 1172), font=SANS
), row("FREQ", (1180, 1181), font=SANS), row("PLAY/OUT", (1132, 1174), font=SANS), row("REVERSE", (1144, 1145), font=SANS)
row("CF ASSIGN", ((1136, 1137), (1138, 1139), (1140, 1141), (1142, 1143)), font=SANS), row("FX", (743, 744), font=SANS)
for i, w in zip((750, 751, 1053, 1054, 1055, 1056), "121234"):
    words(w, i, font=SANS)
words("<A", 1210, font=SANS), words("B>", 1211, font=SANS)
for text, idx in (
    ("PHONO/", (42, 43, 44, 45)),
    ("LINE", (49, 51, 53, 55, 50, 52, 54, 56)),
    ("XMC VU", (46,)),
    ("IN VU", ((47, 48),)),
    ("MIN", (195, 199, 203, 207, 211, 218, 596, 839)),
    ("MAX", (196, 200, 204, 208, 212, 219, 597, 840)),
    ("LEFT", (434,)),
    ("RIGHT", (435,)),
    ("MULTI", (369, 373, 377, 381)),
    ("SINGLE", (370, 374, 378, 382)),
    ("+9", (197, 201, 205, 209, 213)),
    ("+6", (228, 231, 234, 237, 240)),
    ("+3", (249, 251, 253, 256, 258)),
    ("0", (264, 266, 268, 270, 272)),
    ("-3", (278, 280, 282, 284, 286)),
    ("-7", (292, 295, 298, 301, 304)),
    ("-12", (413, 576, 706)),
    ("+12", (414, 418, 422, 426, 430, 577, 582, 586, 590, 594, 707, 713, 718, 723, 728)),
    ("AUTO BPM", ((767, 768), (771, 772))),
    ("EFFECT/BAND", (769, 770)),
    ("TAP", (808, 815)),
    ("SELECT/", (809, 812)),
    ("PARAM/", (810, 813)),
    ("DEFAULT/", (811, 814)),
    ("LOW", (827, 832)),
    ("MID", (828, 833)),
    ("HIGH", (829, 834)),
    ("BEAT", (847, 853, 1020)),
    ("PARAM", (825, 835)),
    ("OK", (826, 831, 836)),
    ("CONSOLE", (762,)),
    ("SETUP", (773,)),
    ("(HOLD)", (763,)),
    ("BPM", (802,)),
    ("ADJUST", (830, 850)),
    ("MIN/", (817,)),
    ("MAX/", (818,)),
    ("DRY", (837, 931, 937)),
    ("WET", (838, 932, 938)),
    ("MIX", (857, 858)),
    ("PFL", (939,)),
    ("PGM", (940,)),
    ("REC SOURCE", ((928, 929),)),
    ("SAMPLE LENGTH", ((1018, 1019),)),
    ("SHARP", (988, 991, 994, 997)),
    ("MID", (998, 999, 1000, 1001)),
    ("SOFT", (1010, 1011, 1012, 1013)),
    ("REVERSE", (1099, 1160)),
    ("LOOP", (1116, 1161)),
    ("(BANK 1)", ((1146, 1147), 1153)),
    ("(BANK 2)", ((1178, 1179), (1188, 1189))),
    ("A", (1100, 1102, 1104, 1106, 1213)),
    ("B", (1101, 1103, 1105, 1107, 1214)),
):
    row(text, idx, font=NARROW)
row("-20", (325, 329, 333, 337, 341), font=NARROW, dx=1.1)
row("-∞", (415, 419, 423, 427, 579, 583, 587, 591, 710, 715, 720, 725), font=NARROW, dx=1.4)
for i, w in zip(range(870, 876), ("1", "2", "3", "4", "MIC", "MST")):
    words(w, i, font=NARROW)
for i, w in zip((*range(975, 981), *range(981, 986)), ("1", "2", "4", "8", "16", "∞", "1", "2", "4", "8", "16")):
    words(w, i, font=NARROW)
for i, w in zip(
    (106, 131, 170, 192, 216, 243, 261, 275, 289, 307, 344, 361, 384, 410, 432, 442, 451, 454, 470, 481, 496, 520 + 3),
    (
        "CLIP",
        "+12",
        "+10",
        "+8",
        "+6",
        "+4",
        "+2",
        "0",
        "-1",
        "-2",
        "-3",
        "-4",
        "-5",
        "-6",
        "-8",
        "-10",
        "-12",
        "-14",
        "-16",
        "-18",
        "-20",
        "-24",
    ),
):
    words(w, i, font=NARROW, level=R(LOWM + 0.02), of="mixer.master_meter", color="#c3c7ca")
# signs
for n, (x, y) in enumerate(((84.66, 201.08), (153.585, 201.04), (222.51, 201.08))):
    who = ("fx.param_1", "fx.console_setup", "fx.param_2")[n]
    P.print(
        "printed_arc",
        [R(x - 1.65), R(y - 1.65), R(x + 1.65), R(y + 1.65)],
        "Q7",
        centre=[R(x), R(y)],
        r_outer=1.65,
        arcs=[dict(a0=0, a1=360, w0=0.4, w1=0.4)],
        color=WHITE,
        of=who,
        name="ring of the turn-and-push sign",
    )
    P.print(
        "printed_dots",
        [R(x - 0.85), R(y - 0.85), R(x + 0.85), R(y + 0.85)],
        "TOP",
        points=[[R(x), R(y)]],
        dot_mm=1.7,
        color=WHITE,
        of=who,
        name="middle of the turn-and-push sign",
    )
    P.print(
        "printed_lines",
        [R(x - 2.05), R(y - 0.2), R(x + 2.05), R(y + 0.2)],
        "Q7",
        points=[[R(x - 2.05), y, R(x - 1.6), y], [R(x + 1.6), y, R(x + 2.05), y]],
        line_mm=0.4,
        color=WHITE,
        of=who,
        name="two strokes of the sign",
    )
L = [outline(Ff(n), 0.03) for n in (2313, 2314, 2315)]
P.print("printed_icon", bounds([q for p in L for q in p]), "Q7", icon="headphones", outlines=L, color=WHITE, of="phones.jack")
f = Ff(2317)
P.print(
    "printed_path",
    [259.95, 109.83, 271.09, 116.18],
    "TOP",
    points=[
        [262.1, 110.05],
        [269.9, 110.05],
        [270.7, 110.4],
        [270.9, 111.2],
        [270.1, 114.9],
        [269.6, 115.7],
        [268.7, 116.0],
        [261.0, 116.0],
        [260.3, 115.6],
        [260.15, 114.8],
        [260.95, 111.1],
        [261.4, 110.35],
        [262.1, 110.05],
    ],
    line_mm=0.4,
    color=WHITE,
    name="leaning frame of the sign 24 BIT",
)
P.text("24", [261.04, 110.83, 268.28, 115.18], "Q7", color=WHITE, font="heavy leaning sans figures")
P.text("B", [268.7, 110.83, 269.9, 112.14], "Q7", color=WHITE, font="small sans capital"), P.text(
    "I", [268.75, 112.36, 269.31, 113.66], "Q7", color=WHITE, font="small sans capital"
), P.text("T", [268.34, 113.88, 269.35, 115.19], "Q7", color=WHITE, font="small sans capital")
P.brand([11.0, 4.8, 54.4, 14.0], "TOP", "maker's wordmark, light grey")
P.brand(
    [249.2, 6.6, 309.6, 13.9],
    "TOP",
    "model name in the maker's lettering: DDM solid, 4000 as an outline, in a frame with round corners",
)
P.brand([265.9, 350.4, 292.5, 370.0], "TOP", "maker's triangle sign as an outline")
P.brand([261.4, 371.6, 297.0, 379.2], "TOP", "maker's wordmark below the triangle")

# lit picture of the display, as the maker's render shows it; lies on the light field of the LCD
GL = R(-1.6 + 1.05 + 0.02)
P.print(
    "printed_fill",
    [81.5, 158.05, 226.5, 177.35],
    "TOP",
    color="#33211f",
    corner_r=0.2,
    level=GL,
    of="fx.display",
    note="dark ground of the lit display; leave this and the amber figures out to show the unit switched off",
)
for q in json.load(open(f"{P.raw}/work/lcd-lit.json")):
    P.print(
        "printed_icon",
        bounds(q["pts"]),
        "TOP",
        icon="amber figure of the display" if q["depth"] % 2 == 0 else "dark inside of an amber figure",
        outline=q["pts"] + [q["pts"][0]],
        color="#ffb41f" if q["depth"] % 2 == 0 else "#33211f",
        level=R(GL + 0.01 * (q["depth"] + 1), 3),
        of="fx.display",
    )

# ---- printing on the rear wall: x as on the top, z above the desk; level: the wall lies RY mm in front of the rear edge of the plate ------------------------------------------------------------------
SILVER, DARK = "#b4b9c0", "#17181a"
Q6 = P.drawing("work/rear0.json", "M6")
up = lambda b_: [R(b_[0]), R(b_[1] + F_), R(b_[2]), R(b_[3] + F_)]
wall = lambda kind, rect, src="M6", color=SILVER, **kw: P.print(kind, rect, src, face="rear", level=-RY, color=color, **kw)
q6 = lambda n: Q6.F[f"F{n}"]
rb = lambda n: [q6(n)["x0"] + 4, q6(n)["y0"], q6(n)["x1"] + 4, q6(n)["y1"]]
for n in (2, 35, 36, 65, 72, 87, 99, 109, 123, 132):
    wall("printed_fill", up(rb(n)), corner_r=0.7)
for n in (23, 30, 138, 165, 166, 208, 209, 248, 249, 293, 294):
    wall("printed_frame", up(rb(n)), line_mm=0.35, corner_r=0.7)
for n in (
    24,
    25,
    37,
    53,
    54,
    61,
    62,
    63,
    64,
    100,
    101,
    102,
    124,
    125,
    126,
    127,
    163,
    164,
    181,
    182,
    183,
    191,
    192,
    205,
    206,
    207,
    224,
    232,
    233,
    246,
    247,
    264,
    265,
    273,
    274,
    287,
    288,
    309,
    310,
    319,
    320,
    333,
    334,
    335,
    336,
    338,
    339,
    340,
):
    a, b_, c_, d_ = rb(n)
    v = abs(c_ - a) < 0.1
    wall(
        "printed_line",
        up([a - (0.2 if v else 0), b_ - (0 if v else 0.2), c_ + (0.2 if v else 0), d_ + (0 if v else 0.2)]),
        points=[[R(a), R(b_ + F_)], [R(c_), R(d_ + F_)]],
        line_mm=0.4,
    )


def rwords(text, *idx, color=SILVER, font=FLATS, **kw):
    b_ = [WR[i] for i in idx]
    P.text(
        text,
        up([min(q[0] for q in b_), min(q[1] for q in b_), max(q[2] for q in b_), max(q[3] for q in b_)]),
        "M6",
        face="rear",
        level=-RY,
        color=color,
        font=font,
        **kw,
    )


for text, x0, x1 in (("PROFESSIONAL", 172.5, 250.8), ("DIGITAL", 129.7, 168.3), ("DJ", 112.9, 125.4), ("MIXER", 76.3, 109.1)):
    P.text(text, up([x0, 74.65, x1, 81.0]), "REAR", face="rear", level=-RY, color=SILVER, font=SANS)
for text, idx in (
    ("POWER", (9,)),
    ("LEFT", (101,)),
    ("RIGHT", (102,)),
    ("SUBWOOFER", (103,)),
    ("OUT A", (104, 105)),
    ("OUT B", (106, 107)),
    ("TAPE", (108,)),
    ("DIGITAL OUT", (109, 110)),
    ("OUT", (111,)),
    ("THRU", (112,)),
):
    rwords(text, *idx, color=DARK)
for text, idx in (
    ("IN", (113,)),
    ("INPUT 4", (21, 22)),
    ("INPUT 3", (23, 24)),
    ("INPUT 2", (25, 26)),
    ("INPUT 1", (27, 28)),
    ("MIC INPUT", (29, 30)),
    ("MIC 2", (41, 42)),
    ("MIC 1", (43, 44)),
    ("LEVEL", (55,)),
    ("OUT A", (197, 198)),
    ("MAIN OUT", (199, 201)),
    ("S/PDIF", (203,)),
    ("MIDI", (205,)),
    ("L", (56,)),
    ("L", (131,)),
    ("R", (92,)),
    ("R", (190,)),
    ("0", (93,)),
    ("MAX", (94,)),
):
    rwords(text, *idx)
for i in (33, 35, 37, 39, 63, 65, 67, 69):
    rwords("LINE", i)
for i in (34, 36, 38, 40, 45, 47, 49, 51):
    rwords("PHONO", i)
rwords("GND", 97), rwords("GND", 98)
for i, tip in [(i, 1) for i in (46, 48, 50, 52)] + [(i, 0) for i in (64, 66, 68, 70)]:
    x0, z0, x1, z1 = up(WR[i][:4])
    m_ = R((x0 + x1) / 2)
    wall(
        "printed_icon",
        [x0, z0, x1, z1],
        icon="triangle, tip up" if tip else "triangle, tip down",
        outline=[[x0, z0], [x1, z0], [m_, z1], [x0, z0]] if tip else [[x0, z1], [x1, z1], [m_, z0], [x0, z1]],
    )
wall(
    "printed_lines",
    up([78.5, 43.6, 85.5, 45.8]),
    src="REAR",
    points=[[R(82 + s_ * 3.05), R(F_ + 50.8 - 5.35), R(82 + s_ * 3.8), R(F_ + 50.8 - 6.65)] for s_ in (-1, 1)],
    line_mm=0.4,
    of="mic.level_2",
    name="two end marks of LEVEL",
)
rwords("100-240V~ 50/60Hz 20W", *range(77, 84)), rwords("FUSE: T 1A H 250V", *range(84, 91))
for text, a, b_ in (
    ("CAUTION", 116, 116),
    ("REPLACE FUSE WITH SAME", 117, 120),
    ("FUSE TYPE AND RATING.", 127, 130),
    ("ATTENTION", 142, 142),
    ("UTILISER UN FUSIBLE DE", 155, 158),
    ("RECHANGE DE MEME TYPE", 180, 183),
    ("ET CALIBRE.", 188, 189),
):
    rwords(text, *range(a, b_ + 1), font="plain bold sans capitals")
P.brand(
    up([16.3, 74.6, 72.8, 81.2]),
    "REAR",
    "model name in the maker's lettering: DDM solid, 4000 as an outline, in a frame with round corners",
    face="rear",
    level=-RY,
)
P.brand(up([255.6, 69.0, 273.6, 81.4]), "REAR", "maker's triangle sign as an outline", face="rear", level=-RY)
P.brand(up([252.9, 63.0, 276.0, 68.2]), "REAR", "maker's wordmark below the triangle", face="rear", level=-RY)

# ---- proof and words ----------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker picture from straight above")
for k, src in (
    ("hero", "TOPFRONT"),
    ("left", "LEFT"),
    ("right", "RIGHT"),
    ("real-front", "U_FRONT"),
    ("real-back", "U_BACK"),
    ("real-back2", "U_BACK2"),
    ("real-back4", "U_BACK4"),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(src, f"work/cam-{k}.json")
P.gaps = [
    "front: no straight picture of the front wall was found. U_FRONT, TOPFRONT and B_FRONT show it whole at an angle: a plain wall without print, controls or screws.",
    "left and right: U_ENDL and U_ENDR show the ends at an angle; the places of the four small holes in each come from the maker render LEFT, laid flat.",
    "inside: no picture of an open unit, no service manual, no exploded view and no spare part list was found (searched the shops and repair sites that the kit asks, used-unit listings, the maker's pages and a web search). The piece inner_board only stands for the darkness behind the openings.",
    "overall height: the solved pictures give about 108 mm from desk to knob top, the maker says approx. 110 mm. The least certain part is the foot, 4.2 mm +- 0.6.",
    "white keys: the real photos give 1.7 mm (big) and 2.2 mm (small) above the plate, +- 0.4; in the maker renders the keys stand about 1 mm lower. The real units were followed.",
    "estimated: sheet thickness, depth of the recesses in the floor, hidden depth of the sockets, rack ears and mains cord (loose, in the box; only seen at an angle), the ground nut's number of ribs, travel of the push keys.",
    "rating label: its words are listed with the piece, its small lettering was not measured line by line.",
    "display: the lit picture comes from the maker render; the photos of real units show the display switched off.",
]
P.brief = dict(
    summary="A flat black steel case under a wider sparkling black plate with blue-grey printed fields: microphone and sampler strip, four channel strips and a master strip, 23 fluted knobs of one family (the five gains grey), 3 slim encoders, 65 milk white square keys that light amber or blue, 7 black keys, 17 small round keys, a long amber display across the middle, four faders and a crossfader on a plate of its own; 23 phono, 5 XLR and 3 MIDI sockets behind.",
    start_from="plain box with a plate that stands over it on all sides; every knob is one turned body on a flared foot with 11 round grooves and a white line over top and side.",
    new_shapes=["knob_grey", "encoder", "key_small", "key_big", "lcd_window", "meter_main", "mains_inlet"],
)
P.play = []
if __name__ == "__main__":
    from collections import Counter

    n_ = Counter(i["part"] for i in P.items)
    P.brief["summary"] = (
        P.brief["summary"]
        .replace("23 fluted knobs", f"{n_['knob_grey'] + n_['knob_black']} fluted knobs")
        .replace("65 milk white", f"{n_['key_big'] + n_['key_small']} milk white")
        .replace("7 black keys", f"{n_['key_black']} black keys")
        .replace("17 small round", f"{n_['key_round']} small round")
    )
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(0 if P.write(out) else 1)
