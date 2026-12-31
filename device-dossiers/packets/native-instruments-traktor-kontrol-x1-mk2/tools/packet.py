"""Traktor Kontrol X1 MK2 (2013) packet. Run:  python3 tools/packet.py   (from the packet folder; needs the private raw folder, see sources.json)

How it was measured: 19 pictures (eight big review photos, maker renders, shop photos, two photos on a cutting mat with a centimetre grid) were
solved together, so that one set of places fits all of them to 0.03 to 0.2 mm. The underside comes from two photos straight from below, solved in
the same frame. The solution is a few parts in a thousand free in size: it is scaled so that the width is the published 120 mm.
In this file y is counted from the rear edge, Z(..) turns a height counted from the flat brushed plate into millimetres above the desk, and the
raw readings of the solution are turned into millimetres by S."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-x1-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
MAN = "manual/traktor_kontrol_x1_mk2_manual_english.pdf"
P.source("TOP", MAN, page=36, title="Manual p.36: maker's render straight from above", tag="photo", tol=0.4)
P.source("REAR", MAN, page=10, title="Manual p.10: maker's render of the rear", tag="photo", tol=0.4)
P.source("NAMES", MAN, page=9, title="Manual p.9: names of the 19 kinds of controls")
P.source("DISP", MAN, page=12, title="Manual p.12: the displays flash A and b when the unit is connected")
P.source("LEDPREF", MAN, page=48, title="Manual p.48: keys have a dim and a bright state")
B = "bonedo_NI_Kontrol_X1_Mk2_"
P.source("FRONT", B + "1.jpg", title="Review photo, front left corner: front wall and left end, 4017 px")
P.source("DESK", B + "2.jpg", title="Review photo, front at desk level, 2654 px")
P.source("WHOLE", B + "3.jpg", title="Review photo, whole unit from above and behind, 3386 px")
P.source("BOX", B + "4.jpg", title="Review photo, everything that is in the box")
P.source("FXS", B + "5.jpg", title="Review photo, effects section from above, 3172 px")
P.source("PANEL", B + "6.jpg", title="Review photo, glossy panel from above, 2606 px")
P.source("TRANS", B + "7.jpg", title="Review photo, transport section from above, 3908 px")
P.source("CLOSE", B + "9.jpg", title="Review photo, glossy panel close up, displays lit, 3909 px")
P.source("LIT1", B + "10.jpg", title="Review photo, panel in use: right display, lamps and arrow keys lit, 3666 px")
P.source("LIT2", B + "11.jpg", title="Review photo, panel in use: left display shows 1/2, 3677 px")
P.source("DARK", B + "12.jpg", title="Review photo, keys lit in the dark")
P.source("HERO", "cdm_kontrol_x1.jpg", title="Maker's render, three-quarter view, lit, 1392 px")
P.source("HERO2", "pcdn_KONTROL-X1MK2-5.jpg", title="Maker's render from the front right, lit")
P.source("HERO3", "pcdn_KONTROL-X1MK2-3.jpg", title="Maker's render of the front")
P.source("RENDTOP", "ebayimg_s-l1600.jpg", title="Maker's render straight from above, 1000 px")
P.source("PAIR", "pcdn_x1-versus-x1MK2.jpg", title="Maker's renders of the MK1 and the MK2 side by side, same scale")
K = "knightsoundandlight_EXDTRAKX1MK2"
P.source("SHOPR", K + "2_1024x1024.jpg", title="Shop photo from the right")
P.source("SHOPL", K + "5_1024x1024.jpg", title="Shop photo from the left")
P.source("SHOPLIT", K + "3_1024x1024.jpg", title="Shop photo, whole unit lit")
P.source("SHOPCAB", K + "6_1024x1024.jpg", title="Shop photo with the USB cable plugged in")
U = "kleinanzeigen_"
P.source(
    "UNDER",
    U + "800ea86c-e30e-428f-b78b-0bc1a19d6df9.jpg",
    title="Used unit photo, whole underside between two MK1 units, 960 px",
)
P.source(
    "UNDER2",
    U + "5118bb69-de57-4b1b-8b7c-d08712083d7c.jpg",
    title="Second used unit photo (blue edition), rear half of the underside, 960 px",
)
P.source("REARU", U + "60562a41-2f75-46ab-a563-7cdb8e61dfe0.jpg", title="Used unit photo, USB socket and lock slot close up")
P.source("REARU2", U + "5251f638-db99-4faa-a7b6-a616633fede0.jpg", title="Used unit photo, rear wall at an angle")
P.source(
    "CAPSOFF", U + "2c30ba1c-42e9-4df4-814a-f3cd544a74f4.jpg", title="Used unit photo, encoder caps from below and the USB plug"
)
P.source("SHAFTS", U + "ace4c367-fc4e-4813-9e14-06e7fef28e88.jpg", title="Used unit photo, encoder caps off: the bare shafts")
P.source(
    "MAT", U + "532eb7fd-4244-41e4-8d9b-e24a6df3f75b.jpg", title="Used unit photo on a cutting mat with a centimetre grid, lit"
)
P.source("MAT2", U + "661907b9-4da7-4c6c-be89-16403f830eb0.jpg", title="Used unit photo beside a Z1 on a cutting mat, lit")
P.source("BLUE", U + "164ebf81-499f-441a-81cc-bf6e658389d3.jpg", title="Used unit photo, blue anniversary edition")
P.source("STAND", U + "50c63729-3eac-4432-becb-1be89d766e45.jpg", title="Used unit photo, stand")
P.source("BAG", "marktplaats_22f40e52-4a21-43ea-86b3-3bdb0bb04429.jpg", title="Used unit photo, bag")
P.source("CABLE", U + "e8e82969-d069-435e-a44f-75656dc8ebaa.jpg", title="Used unit photo, cables")
P.source(
    "KEYBIG", "djworx_traktor-kontrol-x1-17.jpg", title="Review close-up photo, MODE and FX 1 keys, strip and two knobs, 2048 px"
)
P.source("LOGOBIG", "djworx_traktor-kontrol-x1-18.jpg", title="Review close-up photo, rear wall corner, 2048 px")
P.source("EDGE", "djworx_traktor-kontrol-x1-11.jpg", title="Review close-up photo, FX keys and right edge, 2048 px")
P.source("KEYLIT", "djworx_traktor-kontrol-x1-7.jpg", title="Review close-up photo, front keys lit, 2048 px")
P.source("LITALL", "djworx_traktor-kontrol-x1-4.jpg", title="Review photo, whole unit lit, 2048 px")
P.source("CDMT", "cdm_konrolx1_touch.jpg", title="Review close-up photo, touch strip")
P.source("CDME", "cdm_kontrolx1_encoders.jpg", title="Review close-up photo, encoders and panel")
P.source(
    "AFTOP",
    "audiofanzine_native-instruments-traktor-kontrol-x1-mk2-6765441.jpg",
    title="Used unit photo straight from above, 4032 px",
)
P.source(
    "AFLIT",
    "audiofanzine_native-instruments-traktor-kontrol-x1-mk2-6946175.jpg",
    title="Used unit photo from above, lit, 5712 px high",
)
P.source(
    "SIZES",
    url="https://www.knightsoundandlight.com/products/native-instruments-traktor-kontrol-x1-mk2.html",
    title="Shop page with the maker's data: 4.7 x 2 x 11.5 inch (120 x 52 x 294 mm), 1.5 lb (691 g), USB 2.0, 5 V 500 mA",
    kind="page",
)
P.source(
    "SIZES2",
    url="https://www.thedjshop.co.uk//kontrol-x1-mk2-controller.html",
    title="Second shop page with the same data",
    kind="page",
)
P.source(
    "SISTER",
    url="https://djtechtools.com/2013/10/03/diy-how-to-add-colored-buttons-to-traktor-kontrol-x1/",
    title="Repair article on the older X1 (MK1): how that unit looks inside",
    kind="page",
)
P.source(
    "REVIEW",
    url="https://djworx.com/review-traktor-kontrol-x1-mk2-dj-controller/",
    title="Review text of the X1 MK2",
    kind="page",
)

S = 1.0026  # turns readings of the photo solution into millimetres: width 119.69 read, 120 published
q = lambda v: round(v * S, 2)
qq = lambda L: [[q(a), q(b)] for a, b in L]
ph = lambda v, src, how="", tol=0.3: photo(q(v), src, how, tol)
BA = "FXS+PANEL+TRANS+CLOSE"  # the joint solution of the photos

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W = tp(120.0, "SIZES+SIZES2", "stated by two shops that quote the maker; sets the scale of the photo solution", 0.3)
D = ph(291.78, BA, "scaled by the width; published 294, see the checks", 0.7)
H = ph(30.4, "FRONT+DESK", "desk to the flat brushed plate, from the solved photos of the front", 0.4)
FOOT = ph(4.2, "UNDER+FRONT", "sole of the pads below the floor they are glued to", 0.4)
LIP = ph(2.75, BA + "+FRONT", "flat of the raised end strips above the plate: rear 2.73, front 2.76", 0.15)
Z = lambda t: round(float(H) + q(t), 2)  # height above the desk of a point read t mm above the brushed plate
DD = 291.78  # depth in readings
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol X1 MK2",
    maker="Native Instruments GmbH, Berlin; made in China (type label)",
    category="modular controller",
    list_category="modular",
    decks=2,
    year_released=tp(2013, "REVIEW", "reviewed in the autumn of 2013"),
    status="discontinued",
    naming='Show as "in the style of a two-deck transport and effects controller"; never as the maker\'s product.',
    colours=["black", "blue (25th anniversary edition of 2021, 200 units)"],
    not_to_be_mixed_up_with="X1 MK1 (2010: no touch strip, no displays, four encoders) and X1 MK3 (2023: another case)",
)
# seen from its end: [y from the outer edge, height above the brushed plate], the same at the rear and, mirrored, at the front
STRIP = [
    [0.05, -0.65],
    [0, 0.3],
    [0.12, 1.2],
    [0.5, 2.05],
    [1.05, 2.55],
    [1.6, 2.73],
    [14.3, 2.73],
    [17.35, -0.75],
    [17.5, -0.95],
]
under = [
    [0.7, -20.3],
    [1.2, -21.4],
    [2.0, -22.2],
    [15.8, -25.9],
    [17.5, -27.0],
    [19.8, -27.0],
    [19.88, -26.2],
    [43.75, -26.2],
    [44.4, -27.3],
    [46.8, -27.3],
    [50.33, -26.2],
]
half = STRIP + [[18.1, 0]]
side_line = [[q(y), Z(z)] for y, z in half] + [[q(DD - y), Z(z)] for y, z in reversed(half)]
under_line = [[q(DD - y), Z(z)] for y, z in under] + [[q(y), Z(z)] for y, z in reversed(under)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.4, "the corners of the plate and of the case look sharp in every photo", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=tp(294.0, "SIZES+SIZES2", "stated by two shops"),
        height_mm=tp(52, "SIZES+SIZES2", "stated by two shops"),
        weight_kg=tp(0.691, "SIZES+SIZES2", "stated by two shops"),
    ),
    measured=dict(
        end_strip_top_above_desk_mm=H + LIP,
        fx_knob_top_above_desk_mm=ph(50.62, "DESK+FXS", "flat of the cap", 0.5),
        overall_height_mm=ph(51.0, "DESK+FXS", "white pointer ribs of the FX knobs", 0.6),
        flat_bottom_above_desk_mm=ph(4.2, "UNDER+FRONT", "", 0.4),
        end_profile_yz=side_line + under_line,
        note="seen from its end the case is the same at the rear and at the front, mirrored about the middle",
    ),
    feet=dict(
        count=4,
        size_mm=[29.6, 23.3],
        centres_mm=[[q(19.7), q(32.3)], [q(100.0), q(32.3)], [q(19.7), q(DD - 32.3)], [q(100.0), q(DD - 32.3)]],
        note="flat rubber pads, one near each corner",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color="#1d1d1e",
        legend_color="#e3e7e6",
        legend_dim_color="#8d9694",
        top_roughness=0.38,
        top_metalness=0.6,
        body_roughness=0.6,
        profile_yz=side_line + under_line,
    ),
)
P.materials = [
    dict(
        part="flat top plate",
        material="aluminium sheet, black anodised",
        finish="straight brushing from left to right, satin",
        color="#1d1d1e",
        src="KEYBIG",
    ),
    dict(
        part="end strips",
        material="aluminium, black anodised",
        finish="very fine brushing from left to right",
        color="#262627",
        src="KEYBIG",
    ),
    dict(
        part="glossy panel",
        material="clear plastic, printed black on its back",
        finish="mirror gloss",
        color="#0b0b0c",
        src="CLOSE",
    ),
    dict(part="touch strip floor", material="plastic film", finish="fine matt grain", color="#232324", src="CLOSE"),
    dict(part="upper shell and lower tub", material="ABS (est)", finish="fine matt grain", color="#1b1b1c", src="FRONT"),
    dict(part="keys", material="milky translucent plastic", finish="satin, dark grey print on top", color="#bac5ce", src="TRANS"),
    dict(part="knob caps", material="plastic with a rubber skin", finish="matt, slightly rough", color="#2b2b2c", src="KEYBIG"),
]
P.specs = dict(
    power="USB bus, 5 V, 500 mA",
    weight_kg=0.691,
    connection="USB 2.0, type B socket",
    controls="31 keys (8 effect keys, 4 effect assign keys, 2 load keys, SHIFT, 8 hotcue keys, 8 transport keys), 8 knobs, 3 push encoders that feel a finger, 1 touch strip",
    lights="every key has a dim and a bright state; 2 orange-red displays of three digits, 20 lamps above the touch strip, 4 arrow lamps beside BROWSE",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="lock slot", count=1)]
P.check("overall depth, scale set by the width of 120 mm alone", float(D), 294.0, "SIZES", 1.0)
P.check("overall height, desk to the pointer ribs of the FX knobs (the maker gives whole millimetres)", 51.0, 52.0, "SIZES", 3)
P.check(
    "ten centimetre lines of the cutting mat under the unit, read in the scaled solution (the lens of that camera is not known better)",
    100.4,
    100.0,
    "MAT",
    1.0,
)

# ---- 3. pieces ---------------------------------------------------------------------------------------------------------------
HX, HY = 60.0, round(float(D) / 2, 2)  # middle of the case: solids of the case pieces are centred there
MX = HX / S  # the same in readings


def mirror_y(L):
    """outline of the rear half [y from the rear edge, height] made whole: the front end is its mirror image"""
    return [[round(y - HY, 3), z] for y, z in L] + [[round(HY - y, 3), z] for y, z in reversed(L)]


# lower tub. Readings count from the brushed plate; LOW turns them into heights above the lowest point of the tub
LOW = 27.3
up = lambda L: [[q(a), round(q(b + LOW), 3)] for a, b in L]
tub_half = [[0.05, -0.7]] + under
seam = [[0.05, -0.7], [13.5, -0.7], [16.5, -3.8]]  # joint between tub and upper shell, seen from the end
tub = (
    mirror_y(up(tub_half)) + [[round(HY - y, 3), z] for y, z in up(seam)] + [[round(y - HY, 3), z] for y, z in reversed(up(seam))]
)
channel = mirror_y(up([[3.6, 1.2], [3.6, -19.3], [3.7, -19.9], [15.8, -23.2], [30, -23.2]]))
room = mirror_y(up([[3.0, 1.5], [3.3, -18.9], [5.2, -20.4], [16.5, -23.6], [20.0, -24.3]]))
SCREWS_FLAT = [(9.5, 97.05), (110.52, 97.05), (17.2, 183.5), (102.5, 183.5)]
HIDDEN_SCREW = (59.85, 94.57)
SCREWS_END = [(13.3, 12.45), (106.4, 12.45), (13.3, DD - 12.45), (106.4, DD - 12.45)]
WELL, END_WELL = 3.0, 3.8  # the screw heads lie so deep in their wells
at = lambda x, y, z: [round(q(x) - HX, 2), round(q(y) - HY, 2), round(q(z + LOW), 2)]
bosses = (
    [dict(cyl=[9.4, 9.0], at=at(x, y, -25.2)) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]]
    + [dict(cyl=[10.8, 8.0], at=at(x, y, -23.4)) for x, y in SCREWS_END]
    + [dict(cyl=[13.4, 12.5], at=at(60.08, 117.9, -25.2))]
)
wells = [dict(cyl=[6.2, WELL + 1.2], at=at(x, y, -27.4), cut=True) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]] + [
    dict(cyl=[7.9, END_WELL + 2.0], at=at(x, y, -27.0), cut=True) for x, y in SCREWS_END
]
wells += [
    dict(
        rz=[[0, -1.2], [6.24, -1.2], [6.24, 0], [5.6, 0.4], [4.7, 1.2], [4.0, 2.2], [4.0, 12.0], [0, 12.0]],
        at=at(60.08, 117.9, -26.2),
        cut=True,
    )
]
USB = dict(x=(53.38, 66.47), z=(-3.75, -15.3))
LOCK = dict(x=(13.15, 20.65), z=(-8.65, -11.95))
mid = lambda t: (t[0] + t[1]) / 2
wide = lambda t: round(abs(q(t[1] - t[0])), 2)
walls = [
    dict(box=[wide(USB["x"]), 9, wide(USB["z"])], r=0.4, at=at(mid(USB["x"]), 1.5, USB["z"][1]), cut=True),
    dict(box=[wide(LOCK["x"]), 9, wide(LOCK["z"])], r=0.4, at=at(mid(LOCK["x"]), 1.5, LOCK["z"][1]), cut=True),
]
P.part(
    "lower_tub",
    "Lower tub: floor, end walls and side walls",
    "chassis",
    dict(w=W, d=D, h=ph(26.6, "FRONT+UNDER", "from the cross ridges underneath to the joint line under the end strips", 0.4)),
    dims=dict(
        end_wall_lean_deg=photo(2.0, "FRONT", "leans in on its way down: 0.7 mm over 20", 0.4),
        lower_corner_y=ph(1.2, "FRONT", "rounded lower corner of the end wall, from the outer edge", 0.4),
        lower_corner_below_plate=ph(21.4, "FRONT", "", 0.4),
        end_slope_deg=photo(15.0, "FRONT", "slope under each end, 3.7 mm down over 13.8", 0.8),
        ridge_1_y=ph(18.6, "FRONT+UNDER", "first cross ridge underneath, from the outer edge", 0.5),
        pad_field_y0=ph(19.88, "UNDER+UNDER2", "step down to the pad field", 0.3),
        pad_field_y1=ph(43.75, "UNDER+UNDER2", "start of the second ridge", 0.3),
        ridge_2_y1=ph(50.33, "UNDER+UNDER2", "end of the slope behind the second ridge", 0.4),
        channel_depth=est(
            3.6, "both side walls are sunk; depth read on the sister unit (MK1), the same channel is seen here", 0.8
        ),
        channel_lower_edge_below_plate=ph(23.2, "FRONT", "", 0.4),
        channel_end_y=ph(3.6, "FRONT", "end arm between the outer edge and the channel", 0.4),
        usb_opening_w=ph(13.09, "WHOLE+REARU+REAR", "mean of three pictures", 0.3),
        usb_opening_h=ph(11.55, "WHOLE+REARU+REAR", "mean of three pictures", 0.4),
        usb_opening_corner_r=ph(0.8, "REARU", "rounded corners, soft lower lip about 0.5 high", 0.4),
        lock_opening_w=ph(7.5, "WHOLE+REARU+REAR", "mean of three pictures", 0.3),
        lock_opening_h=ph(3.3, "WHOLE+REARU+REAR", "with its soft rim", 0.3),
        screw_well_dia=ph(6.17, "UNDER+UNDER2", "the four in the flat bottom", 0.4),
        screw_well_depth=ph(WELL, "UNDER", "from the shift between the cross recess and the rim", 1.5),
        end_well_dia=ph(7.9, "UNDER", "the four in the slopes", 0.4),
        end_well_depth=ph(END_WELL, "UNDER", "from the shift between head and rim, mean of four", 1.2),
        big_hole_dia=ph(8.0, "UNDER+UNDER2", "hole near the middle, without a screw", 0.6),
        big_hole_rim_dia=ph(12.44, "UNDER+UNDER2", "wide rounded rim", 0.4),
        side_wall=est(1.6, "usual wall of a moulded tub, as in the sister unit", 0.6),
        floor=est(2.0, "usual wall of a moulded tub", 0.6),
    ),
    profile=dict(
        what="seen from its end [y, height above the lowest ridge], pulled across the width; side channels, room, screw wells and sockets cut out",
        base="the cross ridges underneath, 3.1 mm above the desk",
        c="photo",
        src="FRONT+UNDER",
        tol=0.4,
        solids=[
            dict(pts=tub, d=120, turn=90),
            dict(pts=channel, d=3.6, turn=90, at=[-58.2, 0, 0], cut=True),
            dict(pts=channel, d=3.6, turn=90, at=[58.2, 0, 0], cut=True),
            dict(pts=room, d=109.6, turn=90, cut=True),
        ]
        + bosses
        + wells
        + walls,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1b1b1c",
    finish="fine matt grain",
    detail=[
        "Rear and front end are the same shape, mirrored. The front wall is plain, the rear wall has the USB opening and the lock slot.",
        "The maker's rear render in the manual shows a power socket between the logo and the USB socket and a smaller logo: none of the seven photographed units has that socket, do not build it.",
        "Both long sides are sunk between an arm at each end and a lower rim about 3 mm high; the upper edge of the channel is the upper shell.",
        "Underneath: a slope at each end, a ridge, a flat field for the rubber pads, a second ridge, then the flat bottom.",
        "Eight open screw wells; a ninth screw sits under the round DO NOT OPEN sticker. One bigger hole with a rounded rim near the middle.",
        "A raised outline of the maker's sign lies at x 22 to 97, y 123 to 180 underneath: maker lettering, leave the field plain.",
    ],
    refs=[
        ("FRONT", "front wall and left end"),
        ("UNDER", "whole underside"),
        ("UNDER2", "rear half of the underside"),
        ("WHOLE", "rear wall"),
        ("DESK", "front wall straight on"),
        ("REARU", "rear wall with the sockets"),
    ],
    build=[
        "Pull the end outline across the 120 mm width.",
        "Cut the two side channels.",
        "Hollow it from above (109.6 mm wide).",
        "Set the screw posts on the floor and drill the wells from below.",
        "Cut the USB opening and the lock slot into the rear wall.",
        "Round the lower corners of the end walls by about 1.5 mm.",
    ],
    unknown=["ribs on the floor", "exact wall thickness", "depth of the big hole", "depth of the side channels"],
)

# places of the controls, in readings
CL, CR = [16.345, 41.28, 78.21, 103.165], (16.345, 103.31)
ROW = dict(mode=31.67, fx1=58.60, fx2=85.54, fx3=112.45, one=209.0, three=225.95, flux=242.9, cue=261.9)
KNOB = {
    (0, 0): (41.31, 31.46),
    (0, 1): (41.27, 58.49),
    (0, 2): (41.23, 85.48),
    (0, 3): (41.23, 112.49),
    (1, 0): (78.29, 31.45),
    (1, 1): (78.24, 58.47),
    (1, 2): (78.23, 85.44),
    (1, 3): (78.24, 112.45),
}
ENC = dict(browse=(59.91, 143.51), loop_left=(20.74, 166.46), loop_right=(98.94, 166.49))
SMALL = {
    ("left", 0): (14.14, 132.70),
    ("left", 1): (28.63, 132.70),
    ("right", 0): (90.79, 132.70),
    ("right", 1): (105.36, 132.70),
}
LOAD = dict(left=(41.27, 166.79), right=(78.30, 166.78))
SHIFT = (59.85, 166.63)
PAN = dict(x0=7.92, x1=111.79, y0=126.3, y1=198.92)  # glossy panel
OPEN = dict(x0=7.68, x1=111.99, y0=126.05, y1=199.15)  # its opening in the plate
PC = ((PAN["x0"] + PAN["x1"]) / 2, (PAN["y0"] + PAN["y1"]) / 2)
TOPP, INK, FLOOR = 0.435, -1.69, -1.12  # heights: top of the panel, its printed back, floor of the touch strip
rect = lambda x, y, w, d, r=0: [
    [round(x - w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y + d / 2, 3)],
    [round(x - w / 2, 3), round(y + d / 2, 3)],
]


def rrect(x, y, w, d, r, n=5):
    """rounded rectangle as a list of points"""
    out = []
    for cx, cy, a0 in (
        (x + w / 2 - r, y - d / 2 + r, 0),
        (x + w / 2 - r, y + d / 2 - r, 90),
        (x - w / 2 + r, y + d / 2 - r, 180),
        (x - w / 2 + r, y - d / 2 + r, 270),
    ):
        for i in range(n + 1):
            t = math.radians(a0 + 90 * i / n)
            out.append([round(cx + r * math.sin(t), 3), round(cy - r * math.cos(t), 3)])
    return out


disc = lambda x, y, r, n=32: [
    [round(x + r * math.sin(2 * math.pi * i / n), 3), round(y - r * math.cos(2 * math.pi * i / n), 3)] for i in range(n)
]
KEYS = (
    [(CR[c], ROW[r], 8.0) for r in ("mode", "fx1", "fx2", "fx3") for c in (0, 1)]
    + [(x, ROW[r], 8.0) for r in ("one", "three", "flux") for x in CL]
    + [(x, ROW["cue"], 11.8) for x in CL]
)
hx, hy = lambda x: round(q(x) - HX, 3), lambda y: round(q(y) - HY, 3)
key_holes = [rrect(hx(x), hy(y), 17.4, q(d) + 1.5, 1.2) for x, y, d in KEYS] + [disc(hx(x), hy(y), 5.2) for x, y in KNOB.values()]
panel_holes = (
    [rrect(hx(x), hy(y), 10.4, 10.4, 1.4) for x, y in list(SMALL.values()) + list(LOAD.values())]
    + [rrect(hx(SHIFT[0]), hy(SHIFT[1]), 17.8, 9.8, 1.4)]
    + [disc(hx(x), hy(y), 5.2) for x, y in ENC.values()]
)
pocket = rrect(hx(PC[0]), hy(PC[1]), 105.4, 74.1, 1.2)
SH = 3.8  # lower edge of the upper shell, below the plate top
shell_end = [
    [0.5, -0.7],
    [0.5, 0.3],
    [0.6, 1.1],
    [1.0, 1.85],
    [1.75, 2.2],
    [14.0, 2.2],
    [16.9, -1.0],
    [17.6, -1.2],
    [18.1, -1.05],
    [18.6, -1.05],
    [18.6, -3.8],
    [16.5, -3.8],
    [13.5, -0.7],
]
P.part(
    "upper_shell",
    "Upper shell: frame under the top plate with a box rib at each end",
    "panel",
    dict(w=W, d=D, h=ph(6.0, "FRONT", "from its lower edge along the sides to its top under the end strips", 0.5)),
    dims=dict(
        lower_edge_below_plate=ph(3.8, "FRONT", "along the side channel", 0.4),
        end_step_y=ph(13.5, "FRONT", "the lower edge steps up between 16.5 and 13.5 from each end", 0.5),
        slab=est(2.75, "what is left between the plate and the lower edge", 0.5),
        key_hole_w=est(17.4, "a little wider than the slot in the plate, it is not seen from above", 0.6),
        panel_seat_depth=est(
            1.9, "the glossy panel lies in a sunk field of the shell: its printed back is 1.7 below the plate", 0.6
        ),
    ),
    profile=dict(
        what="a slab with an opening for every key and shaft and a sunk field for the glossy panel [x, y from its middle], and a rib at each end [y from the middle, height]",
        base="lower edge along the sides",
        c="photo",
        src="FRONT",
        tol=0.5,
        solids=[
            dict(xy=rect(0, 0, 120, 2 * (HY - q(18.2))), holes=key_holes + panel_holes, h=round(q(1.95), 3)),
            dict(
                xy=rect(0, 0, 120, 2 * (HY - q(18.2))),
                holes=key_holes + [pocket],
                h=round(q(0.8), 3),
                at=[0, 0, round(q(1.95), 3)],
            ),
            dict(pts=[[round(q(y) - HY, 3), round(q(z + SH), 3)] for y, z in shell_end], d=120, turn=90),
            dict(pts=[[round(HY - q(y), 3), round(q(z + SH), 3)] for y, z in shell_end], d=120, turn=90),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#202021",
    finish="fine matt grain",
    detail=[
        "It is seen as a dark band about 2.4 mm high under the plate along both sides and as the cheek below each end strip."
    ],
    refs=[
        ("FRONT", "left end: band, step and cheek"),
        ("SHOPL", "left side"),
        ("SHOPR", "right side"),
        ("EDGE", "right edge"),
        ("SISTER", "the same shell of the older unit from below"),
    ],
    build=["Slab with the openings.", "Sunk field for the glossy panel.", "Box rib at each end that carries the end strip."],
    unknown=["its shape inside: no picture of an opened MK2 was found"],
)
inner = [[17.3, -1.2], [16.85, -1.0], [13.95, 2.2], [1.75, 2.2], [1.05, 1.85], [0.6, 1.1], [0.5, 0.3], [0.5, -0.65]]
P.part(
    "end_strip",
    "Raised end strip, brushed aluminium",
    "panel",
    dict(
        w=W,
        d=ph(17.5, "FRONT+TRANS", "from the outer edge to the dark slit before the plate", 0.3),
        h=ph(3.7, "FRONT", "from the foot of its slope to its top", 0.3),
    ),
    dims=dict(
        flat_y0=ph(1.44, "FRONT", "end of the rounded outer edge: 1.1 at the rear, 1.44 at the front", 0.3),
        flat_y1=ph(14.3, "FRONT+TRANS", "start of the slope down to the plate", 0.3),
        foot_of_slope_y=ph(17.4, "FRONT+TRANS", "", 0.3),
        slope_deg=photo(48, "FRONT", "3.5 mm down over 3.1", 3),
        sheet=est(0.5, "the edge is not seen anywhere", 0.3),
        slit_to_plate=ph(0.6, "TRANS+KEYBIG", "dark slit", 0.2),
    ),
    profile=dict(
        what="seen from its end [y from its middle, height], pulled along the width; the outer edge is on the left (rear strip)",
        base="foot of the slope, 1.2 mm below the plate",
        c="photo",
        src="FRONT",
        tol=0.3,
        solids=[dict(pts=[[round(q(y - 8.75), 3), round(q(z + 1.2), 3)] for y, z in STRIP + inner], d=119.6, turn=90)],
    ),
    look=dict(type="plate"),
    material="aluminium, black anodised",
    colour="#262627",
    finish="very fine brushing along the width, satin; the slope catches the light as a grey band",
    detail=[
        "The same piece at the rear and, turned round, at the front.",
        "Rounded outer edge, flat top, slope of about 48 degrees down to the plate, then a dark slit.",
        "Printed in grey: maker sign and product name; leave these zones blank.",
    ],
    refs=[
        ("KEYBIG", "rear strip close up"),
        ("FRONT", "front strip and its left end"),
        ("TRANS", "front strip from above"),
        ("FXS", "rear strip from above"),
        ("LOGOBIG", "outer edge at the rear"),
    ],
    build=["Pull the outline along the width.", "Place it at the rear, and once more turned by 180 degrees at the front."],
    unknown=["thickness of the metal"],
)
P.part(
    "top_cover",
    "Top cover: flat brushed plate",
    "plate",
    dict(
        w=ph(119.5, BA, "0.1 to 0.2 short of the case on both sides", 0.2),
        d=ph(255.6, "TRANS+FXS", "between the two dark slits", 0.4),
        h=ph(1.0, "FRONT", "light edge and the dark line under it at the left end", 0.3),
        corner_r=est(0.3, "looks sharp", 0.2),
    ),
    dims=dict(
        rear_edge_y=ph(18.1, "FXS", "", 0.25),
        front_edge_y=ph(273.7, "TRANS+FRONT", "", 0.25),
        shaft_hole_dia_fx=est(8.8, "hidden under the skirts of the knobs", 1.5),
        panel_opening_w=ph(OPEN["x1"] - OPEN["x0"], "CLOSE+LIT2+HERO", "opening for the glossy panel", 0.2),
        panel_opening_d=ph(OPEN["y1"] - OPEN["y0"], "CLOSE+LIT2+TRANS", "", 0.2),
    ),
    look=dict(type="plate"),
    material="aluminium sheet, black anodised",
    colour="#1d1d1e",
    finish="straight brushing along the width, satin, single long scratches of the brush catch the light",
    detail=["Words are printed white or grey; the blue-grey bars are printed as well, their brushing shows through."],
    refs=[
        ("FXS", "rear part with keys, knobs and print"),
        ("TRANS", "front part with 16 keys"),
        ("KEYBIG", "brushing, slot and bar enlarged"),
        ("AFTOP", "whole plate of a used unit"),
        ("TOP", "maker's render from above"),
        ("FRONT", "its edge at the left end"),
    ],
    build=[
        "Flat plate 119.8 x 256.3 x 1 mm.",
        "Cut the 24 key slots, 8 round holes and the big opening for the glossy panel from assembly.json.",
        "Brushed texture along x, then the print.",
    ],
)

# the glossy panel: a clear sheet, black and printed on its back
gx, gy = lambda x: round(q(x - PC[0]), 3), lambda y: round(q(y - PC[1]), 3)
g_holes = [rrect(gx(x), gy(y - 0.05), 9.75, 9.8, 1.35) for x, y in list(SMALL.values()) + list(LOAD.values())] + [
    rrect(gx(SHIFT[0]), gy(SHIFT[1]), 17.2, 9.1, 1.35)
]
g_round = [disc(gx(x), gy(y), 4.42) for x, y in ENC.values()]
lip = rrect(gx(59.93), gy(190.18), q(100.15), q(14.05), 0.4)
WIN = [(22.05, 146.95), (98.1, 146.95)]  # dark fields of the two displays
gh = q(TOPP - INK)
P.part(
    "glass_panel",
    "Glossy panel in the middle: clear sheet, black on its back",
    "panel",
    dict(
        w=ph(PAN["x1"] - PAN["x0"], "CLOSE+LIT2+HERO", "outer edge", 0.2),
        d=ph(PAN["y1"] - PAN["y0"], "CLOSE+LIT2+TRANS", "outer edge", 0.25),
        h=ph(
            TOPP - INK,
            "CLOSE+LIT1+LIT2+HERO",
            "the prints are seen 2.13 below the surface when the sheet is taken as acrylic (index 1.49)",
            0.3,
        ),
        corner_r=ph(1.0, "CLOSE", "", 0.3),
    ),
    dims=dict(
        opening_w=ph(OPEN["x1"] - OPEN["x0"], "CLOSE+LIT2+HERO", "opening in the brushed plate", 0.2),
        opening_d=ph(OPEN["y1"] - OPEN["y0"], "CLOSE+LIT2+TRANS", "", 0.2),
        opening_corner_r=ph(1.2, "CLOSE", "", 0.3),
        top_above_plate=ph(TOPP, "CLOSE+LIT1+LIT2", "", 0.1),
        edge_bevel=ph(0.35, "CLOSE+LIT2+HERO", "bright bevel all round", 0.12),
        small_key_hole_w=ph(9.72, "CLOSE+LIT1", "", 0.2),
        small_key_hole_d=ph(9.77, "CLOSE+LIT1", "", 0.25),
        small_key_hole_r=ph(1.35, "CLOSE+LIT1", "", 0.3),
        shift_hole_w=ph(17.2, "CLOSE+LIT1", "", 0.3),
        shift_hole_d=ph(9.1, "CLOSE+LIT1", "", 0.3),
        strip_lip_w=ph(100.15, "CLOSE+LIT2+HERO", "recess of the touch strip at the surface", 0.2),
        strip_lip_d=ph(14.05, "CLOSE+LIT1+LIT2", "", 0.25),
        strip_floor_w=ph(97.54, "CLOSE+LIT1+LIT2", "", 0.25),
        strip_floor_d=ph(11.8, "CLOSE+LIT1+LIT2", "", 0.2),
        strip_floor_below_surface=ph(TOPP - FLOOR, "CLOSE+LIT1+LIT2", "", 0.2),
        encoder_hole_dia=ph(8.8, "SHAFTS", "seen with the caps off: a plain round hole round the bare shaft, no collar", 0.4),
    ),
    profile=dict(
        what="clear sheet with the openings of the keys and encoders and a sunk field with sloping walls for the touch strip; under it the black layer with all its print",
        base="printed back of the sheet, 1.7 mm below the brushed plate",
        c="photo",
        src="CLOSE+LIT1+LIT2",
        tol=0.25,
        solids=[
            dict(
                xy=rrect(0, 0, q(PAN["x1"] - PAN["x0"]), q(PAN["y1"] - PAN["y0"]), 1.0),
                holes=g_holes + g_round,
                h=round(gh - 0.3, 3),
                colour="#101011",
            ),
            dict(
                xy=rrect(0, 0, q(PAN["x1"] - PAN["x0"]) - 0.5, q(PAN["y1"] - PAN["y0"]) - 0.5, 0.9),
                holes=g_holes + g_round,
                h=0.3,
                at=[0, 0, round(gh - 0.3, 3)],
                colour="#101011",
            ),
            dict(
                inset=[[1.25, 0], [1.25, q(FLOOR - INK)], [0, gh], [0, gh + 1]],
                w=q(100.15),
                d=q(14.05),
                r=1.3,
                at=[gx(59.93), gy(190.1), 0],
                cut=True,
            ),
        ],
    ),
    look=dict(type="panel"),
    material="clear plastic (acrylic or polycarbonate), printed on its back",
    colour="#101011",
    finish="mirror gloss, reflects the room; edges polished and bevelled",
    detail=[
        "It stands 0.4 mm above the brushed plate in an opening with a gap of about 0.2 mm all round.",
        "BROWSE, the three encoder rings, the lamps, the displays and the two arrows all lie on its back, 2.1 mm under the surface: they shift against the edges when the view changes.",
        "Lamps and displays are only visible as faintly darker fields when they are off.",
        "The touch strip is a sunk field with sloping, polished walls: the corners catch the light as short bright lines.",
    ],
    refs=[
        ("CLOSE", "whole left and middle part, 3909 px"),
        ("PANEL", "whole panel from above"),
        ("LIT1", "in use, reflections"),
        ("LIT2", "in use"),
        ("CDMT", "touch strip and its walls"),
        ("HERO", "render with a white reflection: outline"),
    ],
    build=[
        "Clear sheet 104.1 x 72.8 x 2.1 mm with a 0.35 mm bevel, gloss.",
        "Cut the 7 key openings and 3 round holes.",
        "Sink the touch strip field with sloping walls.",
        "Put a black layer with the print on the back; leave clear windows for lamps and displays (dark tinted).",
    ],
    unknown=["which clear plastic it is", "how it is fixed (probably glued into the shell)"],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(w=ph(29.46, "UNDER", "", 0.4), d=ph(23.2, "UNDER+UNDER2", "", 0.4), h=FOOT),
    dims=dict(sole_edge_r=est(1.0, "soft edge as on the sister unit", 0.5)),
    profile=dict(
        what="rounded block, heights from the desk up",
        base="sole",
        c="photo",
        src="UNDER",
        tol=0.4,
        inset=[[1.0, 0], [0.6, 0.2], [0.4, 0.6], [0.3, 1.2], [0, 4.2]],
    ),
    look=dict(type="foot"),
    material="foam-like rubber",
    colour="#161617",
    finish="matt with a fine pressed texture",
    refs=[
        ("UNDER", "all four"),
        ("UNDER2", "both rear pads"),
        ("DESK", "both front pads from the front"),
        ("FRONT", "front left pad"),
    ],
    build=["Rounded block, lower edges rounded by about 1 mm."],
)
P.part(
    "case_screw",
    "Case screw, black tapping screw",
    "screw",
    dict(dia=ph(5.0, "UNDER", "head in its well", 0.6), h=est(1.9, "low round head as in the sister unit", 0.4)),
    dims=dict(length=est(10.5, "as in the sister unit", 2), thread_dia=est(2.6, "half the head", 0.4)),
    profile=dict(
        what="round head with a cross recess, shank behind it",
        c="photo",
        src="UNDER",
        tol=0.6,
        solids=[
            dict(rz=[[0, 0], [2.45, 0], [2.45, 0.7], [1.9, 1.5], [1.0, 1.85], [0, 1.9]]),
            dict(box=[2.6, 0.7, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.6, 2], at=[0, 0, 0.9], cut=True),
            dict(cyl=[2.6, 8.6], at=[0, 0, -8.6]),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0f0f10",
    finish="black, cross recess",
    refs=[("UNDER", "eight heads in their wells"), ("UNDER2", "four of them")],
    build=["Low round head with a cross recess, about 5 mm deep in its well."],
    unknown=["thread", "size of the cross recess"],
)

# ---- knobs and encoders ------------------------------------------------------------------------------------------------------
polar = lambda r, deg, h: [round(r * math.sin(math.radians(deg)), 3), round(-r * math.cos(math.radians(deg)), 3), h]


def flutes(count, dia, r_axis, lean, h0, tall):
    """round cutters standing in a ring, leaning inward like the wall of the cap"""
    pitch = 360 / count
    return [
        dict(
            cyl=[dia, tall],
            at=polar(r_axis, k * pitch, h0),
            axis=[round(-lean * math.sin(math.radians(k * pitch)), 5), round(lean * math.cos(math.radians(k * pitch)), 5), 1],
            cut=True,
        )
        for k in range(count)
    ]


FXR = [
    [0, 1.0],
    [7.25, 1.0],
    [7.5, 1.4],
    [7.5, 2.8],
    [7.3, 3.2],
    [6.75, 4.0],
    [6.15, 4.8],
    [5.9, 5.2],
    [5.64, 7.0],
    [5.49, 10.0],
    [5.36, 12.0],
    [5.22, 15.0],
    [5.18, 19.0],
    [5.12, 19.82],
    [4.08, 20.22],
    [0, 20.22],
]
FXR = [[q(r), q(z)] for r, z in FXR]
POINTER = [
    [-3.0, 19.8],
    [-3.0, 20.6],
    [-3.25, 20.65],
    [-4.3, 20.65],
    [-5.2, 20.2],
    [-5.4, 19.75],
    [-5.45, 19.2],
    [-5.85, 6.3],
    [-5.95, 5.2],
    [-5.3, 5.2],
    [-4.9, 19.0],
    [-4.1, 19.7],
]
P.part(
    "fx_knob",
    "FX knob cap",
    "knob",
    dict(
        dia=ph(11.3, "DESK+FXS", "body above the skirt, at 7 mm", 0.25),
        skirt_dia=ph(15.0, "DESK+FXS", "", 0.25),
        h=ph(20.6, "DESK+FXS", "top of the white pointer above the plate; the cap itself 20.2", 0.3),
        top_dia=ph(8.16, "FXS", "flat inside the bevel", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(10.36, "DESK+FXS", "at 19 mm", 0.25),
        gap_under_skirt=est(1.0, "dark gap, 1.1 on the sister unit", 0.4),
        flutes=photo(12, "FXS+CLOSE", "counted: 30 degree steps, found by wave analysis of the unrolled side", 0),
        opening_dia=est(
            8.8, "round hole in the plate, hidden under the skirt; the bare encoder shafts stand in such a hole", 1.5
        ),
        flute_w=est(1.35, "as on the sister unit", 0.3),
        flute_depth=est(0.3, "as on the sister unit", 0.15),
        pointer_w=ph(1.27, "FXS", "", 0.15),
        pointer_from_centre=ph(3.0, "FXS", "rounded inner end", 0.4),
        pointer_proud=est(0.4, "as on the sister unit", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=FXR,
        what="turned cap with 12 flutes and a pointer rib that points to the rear at the middle position",
        base="brushed plate; the skirt starts 1 mm above it",
        c="photo",
        src="DESK+FXS",
        tol=0.25,
        solids=[dict(rz=FXR)]
        + flutes(12, 1.82, 5.62 + 0.609, 0.0308, 6.3, 16)
        + [dict(pts=POINTER, d=1.27, turn=90, colour="#e9e9e6")],
    ),
    look=dict(type="knob", style="pointer fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=12),
    material="plastic with a rubber skin",
    colour="#2b2b2c",
    finish="matt, a little rough; flat top",
    detail=[
        "White pointer: a rib from 3 mm off the centre over the edge and down the side to the skirt.",
        "The flutes start above the skirt and cut into the bevel at the top.",
        "The skirt is a separate looking band: vertical at the bottom, then sloping in.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "the gap of the printed ring allows at most 315", 10),
        detent="click in the middle not checked",
    ),
    mount="push fit on a potentiometer shaft (est)",
    maker_part=None,
    refs=[
        ("KEYBIG", "two caps enlarged"),
        ("FXS", "eight knobs from above"),
        ("DESK", "side outline"),
        ("WHOLE", "from the rear"),
        ("TOP", "from above"),
    ],
    build=["Revolve the outline.", "Cut 12 flutes at 30 degree steps.", "Add the white pointer rib."],
    unknown=["bore of the cap"],
)
ENR = [
    [0, 1.75],
    [9.4, 1.75],
    [9.7, 2.3],
    [9.7, 3.3],
    [9.6, 3.6],
    [9.1, 4.4],
    [8.3, 5.2],
    [7.9, 5.6],
    [7.75, 6.0],
    [7.7, 8.0],
    [7.6, 11.0],
    [7.5, 14.0],
    [7.48, 15.3],
    [7.1, 15.55],
    [6.25, 15.74],
    [5.9, 15.7],
    [3.67, 14.95],
    [0, 14.95],
]
ENR = [[q(r), q(z)] for r, z in ENR]
P.part(
    "encoder_cap",
    "Push encoder cap",
    "encoder",
    dict(
        dia=ph(15.4, "CLOSE+DESK", "body above the skirt, at 8 mm", 0.25),
        skirt_dia=ph(19.4, "CLOSE+DESK", "", 0.25),
        h=ph(15.74, "CLOSE+LIT1+LIT2", "rim of the top above the brushed plate", 0.3),
        top_dia=ph(12.5, "CLOSE+PANEL", "ring round the dish", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(14.96, "CLOSE+LIT1", "at 15.3 mm", 0.25),
        gap_under_skirt=est(1.75, "above the brushed plate, 1.3 above the glossy panel", 0.4),
        dish_dia=ph(11.8, "CLOSE+PANEL", "outer edge of the dish", 0.4),
        dish_floor_dia=ph(7.34, "CLOSE+PANEL", "", 0.4),
        dish_depth=est(0.8, "as on the sister unit", 0.3),
        flutes=photo(
            16, "CLOSE", "counted: 22.5 degree steps, found by wave analysis of the unrolled side (the older X1 has 15)", 0
        ),
        flute_w=est(1.35, "as on the sister unit", 0.3),
        flute_depth=est(0.4, "as on the sister unit", 0.15),
        under_ring_dia=ph(12.2, "CAPSOFF", "outer edge of the ring groove underneath, scaled by the skirt", 0.4),
        bore_tube_dia=ph(8.9, "CAPSOFF", "", 0.4),
        bore_dia=ph(6.7, "CAPSOFF", "with ribs that make a D", 0.5),
    ),
    profile=dict(
        kind="revolve",
        rz=ENR,
        what="turned cap with 16 flutes and a dished top; hollow underneath with a tube for the shaft",
        base="brushed plate; the skirt starts 1.75 mm above it",
        c="photo",
        src="CLOSE+LIT1+LIT2",
        tol=0.25,
        solids=[dict(rz=ENR)]
        + flutes(16, 1.54, 7.72 + 0.37, 0.0373, 6.9, 10)
        + [
            dict(rz=[[4.45, 1.0], [6.1, 1.0], [6.1, 11.0], [4.45, 11.0], [4.45, 1.0]], cut=True),
            dict(cyl=[6.7, 11.0], at=[0, 0, 1.0], cut=True),
        ],
    ),
    look=dict(type="encoder", style="large fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=16),
    material="plastic with a rubber skin",
    colour="#2b2b2c",
    finish="matt, no pointer",
    detail=[
        "Dished top: a cone down to a flat round floor.",
        "Flutes that start above the skirt.",
        "No mark on it: it turns without end.",
        "The three caps are the same piece.",
        "The metal shaft under it feels the touch of a finger (manual).",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    mount="push fit on a bright metal D shaft",
    refs=[
        ("CLOSE", "two caps close up"),
        ("CDME", "close up"),
        ("CAPSOFF", "caps from below: bore and hollow"),
        ("LIT1", "right cap"),
        ("PANEL", "from above"),
    ],
    build=["Revolve the outline.", "Cut 16 flutes at 22.5 degree steps."],
    unknown=["detents per turn"],
)
# ---- keys ------------------------------------------------------------------------------------------------------------------------
OFF, PRINT = "#bac5ce", "#2f3236"


def key(id, name, d, h, light, where, refs, detail=()):
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(15.95, BA, "", 0.12),
            d=ph(d, BA, "", 0.12),
            h=ph(h, BA, "top above the brushed plate", 0.15),
            corner_r=ph(1.2, "TRANS+KEYBIG", "", 0.3),
        ),
        dims=dict(
            opening_w=ph(16.75, BA, "slot in the plate", 0.25),
            opening_d=ph(d + 0.8, BA, "slot in the plate", 0.25),
            opening_corner_r=ph(1.4, "TRANS+KEYBIG", "", 0.3),
            top_edge_r=ph(0.4, "KEYBIG", "", 0.2),
        ),
        profile=dict(
            what="rounded cap, its walls go down through the slot",
            base="brushed plate",
            c="photo",
            src="TRANS+KEYBIG",
            tol=0.2,
            inset=[[0, -3.0], [0, h - 0.45], [0.08, h - 0.2], [0.22, h - 0.06], [0.42, h]],
        ),
        look=dict(
            type="button",
            style="lit_full rect",
            light=light,
            hole=dict(w=16.8, d=round(d + 0.8, 2)),
            photo_color=OFF,
            text_color=PRINT,
        ),
        material="milky translucent plastic",
        colour=OFF,
        finish="satin",
        light=dict(colour=light, where=where),
        detail=["Off, the key is a cool light grey (about #bac5ce).", "Dark gap of 0.4 mm all round."] + list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a soft upper edge.", "Print the word on top.", "Light it from below; the letters stay dark."],
    )


ORANGE, BLUE, GREEN = "#ff7a1e", "#2f7dff", "#4fe04a"
key(
    "key_fx",
    "Effects key, blank",
    8.0,
    1.90,
    ORANGE,
    "the whole key, dim or bright orange",
    [
        ("FXS", "eight keys from above"),
        ("KEYBIG", "enlarged"),
        ("LITALL", "lit"),
        ("EDGE", "right column"),
        ("TOP", "from above"),
    ],
    ["Nothing is printed on it: its name stands on the bar below."],
)
key(
    "key_hotcue",
    "Hotcue key 1 to 4",
    8.0,
    1.84,
    "#ffffff",
    "the whole key, any colour (red, green and blue lamp)",
    [("TRANS", "keys and slots from above"), ("KEYLIT", "lit"), ("DARK", "lit in the dark"), ("TOP", "from above")],
    ["Takes the colour of the cue point: white, yellow, green, blue, orange."],
)
key(
    "key_deck",
    "FLUX and SYNC key",
    8.0,
    1.84,
    BLUE,
    "the whole key, dim or bright blue",
    [("TRANS", "from above"), ("KEYLIT", "lit"), ("DARK", "lit in the dark"), ("TOP", "from above")],
)
key(
    "key_cue",
    "CUE key, taller",
    11.8,
    1.98,
    BLUE,
    "the whole key, dim or bright blue",
    [("TRANS", "from above"), ("KEYLIT", "lit"), ("DARK", "lit in the dark"), ("TOP", "from above")],
    ["Same body as the PLAY key."],
)
key(
    "key_play",
    "PLAY key, taller",
    11.8,
    1.98,
    GREEN,
    "the whole key, dim or bright green",
    [("TRANS", "from above"), ("KEYLIT", "lit"), ("DARK", "lit in the dark"), ("TOP", "from above")],
    ["Same body as the CUE key."],
)


def small(id, name, light, refs, what):
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(8.7, "CLOSE+LIT1", "black frame at the panel surface", 0.25),
            d=ph(8.7, "CLOSE+LIT1", "", 0.3),
            h=ph(1.85, BA + "+LIT1+LIT2", "top above the brushed plate, 1.4 above the glossy panel", 0.2),
            corner_r=ph(1.0, "CLOSE", "", 0.3),
        ),
        dims=dict(
            top_flat_w=ph(7.5, "CLOSE+LIT1", "inside the rounded edge", 0.3),
            window_w=ph(5.8, BA + "+LIT1+LIT2", "white window", 0.1),
            window_d=ph(5.65, BA + "+LIT1+LIT2", "", 0.15),
            window_r=ph(0.5, "CLOSE", "", 0.2),
            panel_hole_w=ph(9.72, "CLOSE+LIT1", "opening in the glossy panel", 0.2),
        ),
        profile=dict(
            what="black frame with a rounded upper edge and a flush white window",
            base="brushed plate",
            c="photo",
            src="CLOSE+LIT1",
            tol=0.25,
            solids=[
                dict(
                    inset=[[0, -4.0], [0, 0.9], [0.12, 1.35], [0.35, 1.7], [0.62, 1.86]],
                    w=q(8.7),
                    d=q(8.7),
                    r=1.0,
                    colour="#121213",
                ),
                dict(box=[q(5.8), q(5.65), 0.06], r=0.5, at=[0, 0, 1.83], colour="#dfe6ea", glow=0.25),
            ],
        ),
        look=dict(
            type="button", style="lit_window square", light=light, cap_color="#121213", photo_color="#dfe6ea", text_color=PRINT
        ),
        material="glossy black plastic with a milky window",
        colour="#121213",
        finish="gloss black frame, satin window",
        light=dict(colour=light, where="the window; the sign on it stays dark"),
        detail=[
            what,
            "Off, the window is white with a very faint blue tint; the frame is black and its rounded front edge catches a bright line.",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=[
            "Black rounded block with a 0.6 mm soft edge.",
            "Set the white window flush into its top.",
            "Print the sign on the window.",
        ],
    )


small(
    "key_assign",
    "Small FX assign key",
    ORANGE,
    [("CLOSE", "enlarged"), ("LIT1", "enlarged"), ("PANEL", "all four"), ("HERO", "lit yellow-orange in the render")],
    "Dark letters FX on the window.",
)
small(
    "key_load",
    "Small load key with an arrow",
    BLUE,
    [("CLOSE", "enlarged, off"), ("LIT1", "enlarged, lit"), ("LIT2", "lit"), ("PANEL", "both")],
    "Dark triangle on the window: it points left on the left key and right on the right key.",
)
P.part(
    "key_shift",
    "SHIFT key",
    "button",
    dict(
        w=ph(15.94, BA + "+LIT1+LIT2", "", 0.12),
        d=ph(7.79, BA + "+LIT1+LIT2", "", 0.12),
        h=ph(2.1, BA + "+LIT1+LIT2", "top above the brushed plate", 0.15),
        corner_r=ph(0.9, "CLOSE", "", 0.3),
    ),
    dims=dict(
        field_w=ph(14.66, BA, "dark field on its top", 0.1),
        field_d=ph(6.55, BA, "", 0.12),
        base_w=ph(16.7, "CLOSE+LIT1", "at the panel surface: the walls lean out", 0.3),
        base_d=ph(8.7, "CLOSE+LIT1", "", 0.3),
        panel_hole_w=ph(17.2, "CLOSE+LIT1", "opening in the glossy panel", 0.3),
    ),
    profile=dict(
        what="milky block with a dark field on its top",
        base="brushed plate",
        c="photo",
        src="CLOSE+LIT1",
        tol=0.25,
        solids=[
            dict(
                inset=[[-0.4, -4.0], [-0.4, 0.6], [-0.2, 1.4], [0, 1.85], [0.25, 2.05], [0.4, 2.1]],
                w=q(15.94),
                d=q(7.79),
                r=0.9,
                colour="#cfd6da",
            ),
            dict(box=[q(14.66), q(6.55), 0.04], r=0.35, at=[0, 0, 2.09], colour="#2a2a2b"),
        ],
    ),
    look=dict(
        type="button", style="lit_frame rect", light="#eef3f6", cap_color="#2a2a2b", photo_color="#2a2a2b", text_color="#e6e9e8"
    ),
    material="milky translucent plastic, dark film or paint on top",
    colour="#cfd6da",
    finish="satin",
    light=dict(colour="#eef3f6", where="the light frame and the letters"),
    detail=["Off, the frame and the letters are cool white, the field is dark grey.", "The frame and the letters light white."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("CLOSE", "enlarged"), ("LIT1", "enlarged"), ("PANEL", "from above"), ("LIT2", "from above"), ("HERO", "lit")],
    build=["Milky block, walls lean out a little.", "Dark field on top, letters left out."],
)

# ---- touch strip, displays, lamps ------------------------------------------------------------------------------------------------
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(
        w=ph(97.54, "CLOSE+LIT1+LIT2", "floor of the sunk field", 0.25),
        d=ph(11.8, "CLOSE+LIT1+LIT2", "", 0.2),
        h=ph(FLOOR - INK, "CLOSE+LIT1+LIT2", "film on the floor", 0.2),
    ),
    dims=dict(
        surface_below_panel=ph(TOPP - FLOOR, "CLOSE+LIT1+LIT2", "", 0.2),
        line_w=ph(0.6, BA + "+LIT1+LIT2", "two white lines", 0.05),
        line_len=ph(7.8, BA + "+LIT1+LIT2", "", 0.15),
        line_gap=ph(9.57, BA + "+LIT1+LIT2", "between their middles", 0.05),
    ),
    profile=dict(
        what="flat film, heights from the brushed plate",
        base="brushed plate",
        c="photo",
        src="CLOSE+LIT1",
        tol=0.2,
        solids=[
            dict(box=[q(97.54), q(11.8), q(FLOOR - INK)], r=0.3, at=[0, 0, q(INK)]),
            dict(box=[q(0.6), q(7.8), 0.02], at=[q(55.03 - 59.93), q(189.6 - 189.93), q(FLOOR)], colour="#dfe4e4"),
            dict(box=[q(0.6), q(7.8), 0.02], at=[q(64.6 - 59.93), q(189.6 - 189.93), q(FLOOR)], colour="#dfe4e4"),
        ],
    ),
    look=dict(type="touch_strip", style="sunk touch strip", cap_color="#232324"),
    material="plastic film over the sensor",
    colour="#232324",
    finish="matt with a fine sparkling grain",
    detail=["Two white lines divide it: the left part works deck A, the right part deck B."],
    motion=dict(kind="touch", axis="x", travel_mm=ph(97.54, "CLOSE", "whole length", 0.3)),
    refs=[
        ("CLOSE", "grain, lines and walls"),
        ("CDMT", "close up"),
        ("LIT1", "right part"),
        ("PANEL", "whole strip"),
        ("TOP", "from above"),
    ],
    build=["Flat film on the floor of the sunk field.", "Two white lines."],
)
SEG = "#ff4a24"
lean = 0.128  # a digit leans to the right: this much sideways for each mm of height


def digit(x, y, on):
    """seven bars; x, y = middle of the digit"""
    L, half_w, half_h = [], 2.13, 4.2

    def bar(x0, y0, x1, y1):
        a, w = math.atan2(y1 - y0, x1 - x0), 0.46
        n, t = (-math.sin(a) * w, math.cos(a) * w), (math.cos(a) * 0.46, math.sin(a) * 0.46)
        return [
            [round(px, 3), round(py, 3)]
            for px, py in (
                (x0, y0),
                (x0 + t[0] + n[0], y0 + t[1] + n[1]),
                (x1 - t[0] + n[0], y1 - t[1] + n[1]),
                (x1, y1),
                (x1 - t[0] - n[0], y1 - t[1] - n[1]),
                (x0 + t[0] - n[0], y0 + t[1] - n[1]),
            )
        ]

    p = lambda u, v: (x + u * half_w - lean * v * half_h, y + v * half_h)
    g = 0.08
    for name, a, b in (
        ("a", (-1, -1), (1, -1)),
        ("b", (1, -1), (1, 0)),
        ("c", (1, 0), (1, 1)),
        ("d", (-1, 1), (1, 1)),
        ("e", (-1, 0), (-1, 1)),
        ("f", (-1, -1), (-1, 0)),
        ("g", (-1, 0), (1, 0)),
    ):
        (x0, y0), (x1, y1) = p(*a), p(*b)
        L.append(
            dict(
                xy=bar(x0 + (x1 - x0) * g, y0 + (y1 - y0) * g, x1 - (x1 - x0) * g, y1 - (y1 - y0) * g),
                h=0.04,
                at=[0, 0, q(TOPP) + 0.02],
                colour=SEG if name in on else "#1a1314",
                glow=1.0 if name in on else 0.0,
            )
        )
    return L


DX = [14.45 - 22.05, 22.2 - 22.05, 29.95 - 22.05]


def display(id, name, letter, on, where):
    dots = [dict(cyl=[q(0.95), 0.04], at=[q(x + 3.25), q(4.35), q(TOPP) + 0.02], colour="#1a1314") for x in DX]
    P.part(
        id,
        name,
        "display",
        dict(
            w=ph(21.9, "CLOSE", "dark field behind the panel", 0.4),
            d=ph(11.9, "CLOSE", "", 0.4),
            h=est(0.05, "only its window is modelled; the module lies behind the panel", 0.05),
        ),
        dims=dict(
            digit_h=ph(9.35, "CLOSE+LIT1+LIT2", "outer edges of the bars", 0.2),
            digit_w=ph(5.2, "CLOSE+LIT1+LIT2", "without the lean", 0.3),
            digit_pitch=ph(7.75, "LIT2", "", 0.2),
            bar_w=ph(0.92, "CLOSE+LIT1+LIT2", "", 0.1),
            lean_deg=photo(7.3, "CLOSE+LIT1+LIT2", "", 1),
            behind_panel_surface=ph(2.13, "CLOSE+LIT1+LIT2", "", 0.3),
            digits=tp(
                3,
                "DISP",
                "three digits with a point each: the manual (p.27) speaks of three flashing dots; two digits are seen lit in photos",
                0,
            ),
            point_dia=est(0.95, "as wide as a bar", 0.3),
        ),
        profile=dict(
            what="dark window and the bars of three digits, each with a point",
            base="brushed plate",
            c="photo",
            src="CLOSE+LIT2",
            tol=0.3,
            solids=[dict(box=[q(21.9), q(11.9), 0.02], at=[0, 0, q(TOPP)], colour="#08080a")]
            + digit(DX[0], -0.05, "")
            + digit(DX[1], -0.05, on)
            + digit(DX[2], -0.05, "")
            + dots,
        ),
        look=dict(type="display", style="segment", accent=SEG, screen_color="#08080a"),
        material="LED module behind the clear sheet",
        colour="#08080a",
        finish="a slightly darker field when it is off",
        light=dict(colour=SEG, where="the bars: orange red"),
        printed=dict(
            what=f"shows {letter} for the deck when idle, else the loop size (1 to 32, 1'2 for a half) and short words",
            note="built with the deck letter in the middle digit",
        ),
        refs=[("CLOSE", "A and b lit, fields seen"), where, ("DISP", "what it shows"), ("CDME", "close up")],
        build=[
            "Dark window behind the sheet.",
            "Three digits of seven bars with a point each, leaning 7 degrees to the right; unlit bars stay almost black.",
        ],
        unknown=["type of the module"],
    )


display("display_a", "LED display, left deck", "A", "abcefg", ("LIT2", "1'2 lit"))
display("display_b", "LED display, right deck", "b", "cdefg", ("LIT1", "4 lit"))
P.part(
    "strip_lamp",
    "Lamp above the touch strip",
    "led",
    dict(
        w=ph(1.88, "LIT1+LIT2", "", 0.1),
        d=ph(0.97, "LIT1+LIT2", "", 0.08),
        h=est(0.05, "a clear window in the black layer", 0.03),
    ),
    dims=dict(pitch=ph(4.8, "LIT1+LIT2+HERO", "", 0.05)),
    profile=dict(
        what="small flat window",
        base="brushed plate",
        c="photo",
        src="LIT1",
        tol=0.1,
        solids=[dict(box=[q(1.88), q(0.97), 0.04], at=[0, 0, q(TOPP)], colour="#3f7be8", glow=0.8)],
    ),
    look=dict(type="led", shape="rect", light="#4a90ff", off_color="#0a0a0b"),
    material="window in the black layer behind the sheet",
    colour="#0a0a0b",
    finish="not to be seen when it is off",
    light=dict(colour="#4a90ff", where="the window: blue, red for a mark"),
    detail=[
        "Ten for each deck with a gap of two steps between the groups.",
        "Blue for the track that has been played, one red lamp for the place of the finger or the cue; the maker's render shows light blue and yellow.",
    ],
    refs=[("LIT1", "19 of 20 lit"), ("LIT2", "right group"), ("HERO", "render, all 20"), ("CDMT", "close up")],
    build=["Flat rectangle on the back of the sheet, glowing."],
)
P.part(
    "deck_arrow",
    "Arrow lamp beside BROWSE",
    "led",
    dict(
        w=ph(1.65, "CLOSE+PANEL", "dark triangle, seen when it is off", 0.3),
        d=ph(1.9, "CLOSE+PANEL", "", 0.4),
        h=est(0.05, "a clear window in the black layer", 0.03),
    ),
    profile=dict(
        what="small triangle that points to the left",
        base="brushed plate",
        c="photo",
        src="CLOSE",
        tol=0.3,
        solids=[dict(xy=[[-0.83, 0], [0.83, -0.95], [0.83, 0.95]], h=0.04, at=[0, 0, q(TOPP)], colour="#050506")],
    ),
    look=dict(type="led", shape="triangle", light="#ffd84a", off_color="#050506"),
    material="window in the black layer behind the sheet",
    colour="#050506",
    finish="hardly to be seen when it is off: a darker triangle",
    light=dict(colour="#ffd84a", where="the triangle (yellow in the maker's render, where only the two outer ones are lit)"),
    detail=["Four of them: a pair (left, right) on each side of the word BROWSE.", "The manual does not explain them."],
    refs=[("CLOSE", "left pair, off"), ("PANEL", "right pair, off"), ("HERO", "render, outer two lit"), ("PAIR", "render, lit")],
    build=["Flat triangle on the back of the sheet; turned by 180 degrees for the ones that point to the right."],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------------
usb_mouth = [[-4.2, 3.89], [4.2, 3.89], [4.2, -2.26], [2.6, -3.89], [-2.6, -3.89], [-4.2, -2.26]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(12.1, "WHOLE+REAR", "metal front", 0.3), hgt=ph(10.9, "WHOLE+REAR", "metal front", 0.4)),
    standard="usb_b_receptacle",
    dims=dict(
        behind_wall=ph(
            0.5, "WHOLE+REARU2", "almost level with the wall in five units; one used unit (REARU) shows it about 2.3 deeper", 0.5
        ),
        body_depth=est(16.4, "standard part usb_b_receptacle", 0.4),
        mouth_w=est(8.45, "USB standard", 0.1),
        mouth_h=est(7.78, "USB standard", 0.1),
    ),
    profile=dict(
        what="metal clad block with the usual mouth and tongue; own x to the right and own y down as seen from the rear",
        c="photo",
        src="REARU",
        tol=0.3,
        solids=[
            dict(box=[12.1, 10.9, 16.4], r=0.4, at=[0, 0, -16.4]),
            dict(xy=[[a * 1.06, b * 1.06] for a, b in usb_mouth], h=9.6, at=[0, 0, -9.48], cut=True),
            dict(
                xy=[[a * 1.055, b * 1.055] for a, b in usb_mouth],
                holes=[[[a * 0.93, b * 0.93] for a, b in usb_mouth]],
                h=8.7,
                at=[0, 0, -9.0],
                colour="#c8402a",
            ),
            dict(xy=[[a * 1.055, b * 1.055] for a, b in usb_mouth], h=0.4, at=[0, 0, -9.4], colour="#a83020"),
            dict(box=[5.7, 3.2, 8.2], at=[0, -0.8, -9.0], colour="#e8641e"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="tinned steel shell, orange-red translucent plastic inside",
    colour="#b9b6ae",
    finish="dull metal frame; the whole mouth is lined with orange-red translucent plastic, the tongue looks brighter orange; upper corners of the mouth cut at 45 degrees",
    refs=[("REARU", "close up"), ("REARU2", "at an angle"), ("WHOLE", "from above and behind"), ("REAR", "render")],
    build=["Block with the mouth cut in and the tongue set back.", "Stand it 0.8 mm behind the wall."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=ph(7.5, "WHOLE+REARU+REAR", "", 0.3), hgt=ph(3.3, "WHOLE+REARU+REAR", "", 0.3)),
    standard="kensington_slot",
    dims=dict(depth_seen=est(3.0, "black inside", 1.0)),
    profile=dict(
        what="dark floor inside the opening of the rear wall",
        c="photo",
        src="REARU",
        tol=0.3,
        solids=[dict(box=[7.4, 3.2, 0.4], r=0.4, at=[0, 0, -3.4])],
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the plastic wall, metal behind it (manual: metal-reinforced)",
    colour="#050506",
    finish="black inside",
    refs=[("REARU", "close up"), ("WHOLE", "from above and behind"), ("REAR", "render")],
    build=["Cut the opening into the rear wall (lower_tub), close it 3 mm inside with a black floor."],
)

# ---- labels underneath --------------------------------------------------------------------------------------------------------------
P.part(
    "type_label",
    "Black type label",
    "label",
    dict(w=ph(97.7, "UNDER", "", 0.8), d=ph(45.0, "UNDER", "", 0.8), h=est(0.1, "film label", 0.05)),
    look=dict(type="label"),
    material="black film label, white print",
    colour="#0d0d0e",
    finish="satin",
    printed=dict(
        read="upright with the rear edge of the unit up; places are x to the right and y down from the label's upper left corner, mm, +- 1",
        brand_zone=[9.5, 2.0, 44.5, 8.0],
        words=[
            dict(text="Model: Traktor Kontrol X1 MK2", at=[10.0, 9.5, 43.0, 12.0]),
            dict(text="Designed and engineered by", at=[12.0, 14.5, 41.0, 17.0]),
            dict(text="NATIVE INSTRUMENTS in Germany.", at=[9.5, 17.5, 43.5, 20.0]),
            dict(text="Manufactured in China.", at=[14.5, 21.0, 38.5, 23.5]),
            dict(text="FCC part 15 note, three lines", at=[2.5, 36.5, 77.5, 43.0]),
        ],
        signs=[
            dict(sign="maker sign: leave blank", at=[8.5, 27.0, 16.0, 33.0]),
            dict(sign="CE", at=[21.0, 27.0, 28.5, 33.0]),
            dict(sign="FCC", at=[30.0, 27.0, 38.0, 33.0]),
            dict(sign="crossed out bin", at=[39.5, 26.0, 44.5, 34.0]),
        ],
    ),
    refs=[("UNDER", "whole label"), ("UNDER2", "place of the label")],
    build=["Flat black label with white print; leave the maker's sign and lettering blank."],
)
bars = lambda n, x0, step, y, tall: [
    dict(box=[round(0.3 + 0.2 * (k * 7 % 4), 2), tall, 0.03], at=[round(x0 + step * k, 2), y, 0.1], colour="#141414")
    for k in range(n)
]
P.part(
    "serial_label",
    "White bar code label, hardware serial",
    "label",
    dict(w=ph(42.3, "UNDER", "", 0.6), d=ph(16.2, "UNDER", "", 0.6), h=est(0.1, "paper label", 0.05)),
    profile=dict(
        what="flat label",
        c="photo",
        src="UNDER",
        tol=0.6,
        solids=[dict(box=[42.4, 16.2, 0.1], r=0.8)] + bars(32, -18.5, 1.05, 4.9, 3.6),
    ),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(
        what="'TRAKTOR KONTROL X1 MK2 HW', 'Hardware Serial:', a line of figures and a bar code; a small round sign upper right: use a made-up number"
    ),
    refs=[("UNDER", "whole label"), ("UNDER2", "place")],
    build=["Flat label with a bar code and a made-up number."],
)
P.part(
    "device_label",
    "White bar code label, device number",
    "label",
    dict(w=ph(42.3, "UNDER", "", 0.6), d=ph(12.3, "UNDER", "", 0.6), h=est(0.1, "paper label", 0.05)),
    profile=dict(
        what="flat label",
        c="photo",
        src="UNDER",
        tol=0.6,
        solids=[dict(box=[42.4, 12.3, 0.1], r=0.8)] + bars(30, -18.0, 1.1, 1.6, 6.0),
    ),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(what="a line of figures, the words 'Device ID' and a bar code: use a made-up number"),
    refs=[("UNDER", "whole label"), ("UNDER2", "place")],
    build=["Flat label with a bar code and a made-up number."],
)
P.part(
    "seal_sticker",
    "Round black sticker over the middle screw",
    "label",
    dict(dia=ph(17.62, "UNDER", "", 0.4), h=est(0.1, "film label", 0.05)),
    profile=dict(what="flat disc", c="photo", src="UNDER", tol=0.4, solids=[dict(cyl=[17.67, 0.1])]),
    look=dict(type="label"),
    material="black film label, white print",
    colour="#0d0d0e",
    finish="satin",
    printed=dict(what="DO NOT / OPEN in white capitals about 3 mm high, upright with the rear edge up"),
    refs=[("UNDER", "whole sticker"), ("UNDER2", "blue unit")],
    build=["Flat black disc with two words."],
)

# ---- inside: no picture of an opened MK2 was found ---------------------------------------------------------------------------------
BOARD_TOP = -14.8
P.part(
    "main_board",
    "Main board",
    "other",
    dict(
        w=est(109, "room between the side walls, as in the sister unit", 3),
        d=est(280, "room between the end walls, as in the sister unit", 6),
        h=est(1.6, "usual board", 0.2),
    ),
    dims=dict(top_below_plate=est(14.8, "a standard USB socket stands on it whose middle lies 9.6 below the plate", 1.0)),
    look=dict(type="other"),
    material="circuit board",
    colour="#1f3b2b",
    finish="satin lacquer",
    refs=[("SISTER", "board of the older unit"), ("REARU", "the socket that stands on it")],
    build=["Plate, only needed when the unit is shown open."],
    unknown=["everything but its place: no picture of an opened MK2 was found"],
)
P.part(
    "encoder_body",
    "Push encoder on the board",
    "other",
    dict(
        w=est(12.0, "usual push encoder", 1.5),
        d=est(12.5, "usual push encoder", 1.5),
        h=est(27.0, "from the board to the end of the shaft inside the cap", 3),
    ),
    dims=dict(
        shaft_dia=photo(6.0, "SHAFTS+CAPSOFF", "bright metal D shaft in a hole of 8.8", 0.5),
        flat_depth=est(1.5, "standard part encoder_alps_ec11_vertical", 0.2),
    ),
    standard="encoder_alps_ec11_vertical",
    profile=dict(
        what="housing, bearing and D shaft",
        c="est",
        src="SHAFTS",
        tol=1.5,
        solids=[
            dict(box=[11.7, 12.0, 4.5], r=0.4, colour="#a9abae", metal=True),
            dict(cyl=[7.0, 7.0], at=[0, 0, 4.5], colour="#a9abae", metal=True),
            dict(cyl=[6.0, 15.5], at=[0, 0, 11.5], colour="#b9babd", metal=True),
            dict(box=[6.4, 2, 11], at=[0, 2.5, 16.5], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="steel housing, bright metal shaft",
    colour="#a9abae",
    finish="bare metal",
    refs=[("SHAFTS", "bare shafts above the panel"), ("CAPSOFF", "bore of the caps")],
    build=["Hidden under the cap; only for an open view."],
)

# ---- supplied with the unit ----------------------------------------------------------------------------------------------------------
P.part(
    "usb_cable",
    "USB cable, type A to type B, with ferrite bead",
    "cable",
    dict(
        dia=photo(4.2, "REARU2", "a third of the bead, half of the type B plug", 0.6),
        h=est(1500, "usual length; not stated", 400),
    ),
    dims=dict(
        plug_a_w=est(12.0, "USB standard, metal part", 0.1),
        plug_b_w=est(8.0, "USB standard, metal part", 0.1),
        ferrite_dia=photo(14, "REARU2", "3.5 times the cable", 2),
        ferrite_len=photo(21, "REARU2", "foreshortened", 3),
    ),
    profile=dict(
        what="straight short model of the cable: type A plug, bead, type B plug",
        c="photo",
        src="REARU2",
        tol=2,
        solids=[
            dict(cyl=[4.2, 170]),
            dict(cyl=[14, 21], at=[0, 0, 40]),
            dict(rz=[[0, 162], [3.0, 162], [3.6, 176], [0, 176]]),
            dict(box=[11.5, 10.5, 27], r=2.5, at=[0, 0, 174]),
            dict(box=[8.0, 7.3, 11.5], r=0.6, at=[0, 0, 201], colour="#c4c6c9", metal=True),
            dict(rz=[[0, -6], [3.6, -6], [3.0, 8], [0, 8]]),
            dict(box=[15.5, 8.0, 26], r=2.0, at=[0, 0, -30]),
            dict(box=[12.0, 4.5, 12], r=0.3, at=[0, 0, -42], colour="#c4c6c9", metal=True),
        ],
    ),
    look=dict(type="cable"),
    material="black PVC",
    colour="#141415",
    finish="satin",
    detail=["Both plugs carry a moulded maker sign: leave the field plain.", "The bead sits near the type A plug."],
    refs=[
        ("REARU2", "whole cable with both plugs and the bead"),
        ("SHOPCAB", "plugged in"),
        ("CAPSOFF", "type B plug"),
        ("BOX", "in the box"),
        ("CABLE", "cables"),
    ],
    build=["Loose accessory: left off in the normal view."],
    unknown=["length"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------------
P.place("lower_tub", "case.tub", HX, HY, Z(-LOW), note="z = the cross ridges underneath")
P.place("upper_shell", "case.shell", HX, HY, Z(-SH), parent="case.tub", note="z = its lower edge along the sides")
P.place("top_cover", "case.plate", HX, ph((18.1 + 273.7) / 2, "FXS+TRANS", "", 0.25), Z(-1.0), parent="case.shell")
P.place("end_strip", "case.strip_rear", HX, ph(8.75, "FRONT", "", 0.3), Z(-1.2), parent="case.shell")
P.place("end_strip", "case.strip_front", HX, ph(DD - 8.75, "FRONT", "", 0.3), Z(-1.2), rot=180, parent="case.shell")
P.place(
    "glass_panel",
    "case.panel",
    ph(PC[0], "CLOSE+LIT2", "", 0.15),
    ph(PC[1], "CLOSE+LIT2", "", 0.2),
    Z(INK),
    parent="case.shell",
    note="z = its printed back",
)
for n, (x, y) in dict(
    rear_left=(19.7, 32.3), rear_right=(100.0, 32.3), front_left=(19.7, DD - 32.3), front_right=(100.0, DD - 32.3)
).items():
    P.place("foot", f"foot.{n}", ph(x, "UNDER+UNDER2", "", 0.4), ph(y, "UNDER+UNDER2", "", 0.4), 0, parent="case.tub")
for i, (x, y) in enumerate(SCREWS_FLAT, 1):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER", "", 0.4),
        ph(y, "UNDER", "", 0.4),
        Z(-26.2 + WELL + 1.9),
        face="bottom",
        parent="case.tub",
        note="z = underside of the head, deep in its well",
    )
for i, (x, y) in enumerate(SCREWS_END, 5):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER", "rim of the well laid flat on the slope, mean of both ends", 0.5),
        ph(y, "UNDER", "", 0.6),
        Z(-25.0 + END_WELL + 1.9),
        face="bottom",
        parent="case.tub",
        note="in the slope under the end",
    )
P.place(
    "case_screw",
    "screw.bottom_9",
    ph(HIDDEN_SCREW[0], "UNDER", "under the sticker", 1.0),
    ph(HIDDEN_SCREW[1], "UNDER", "under the sticker", 1.0),
    Z(-26.2 + WELL + 1.9),
    face="bottom",
    parent="case.tub",
    note="covered by the round sticker",
)
P.place(
    "seal_sticker",
    "label.seal",
    ph(59.85, "UNDER", "", 0.6),
    ph(94.57, "UNDER", "", 0.6),
    Z(-26.2),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "type_label",
    "label.type",
    ph(58.15, "UNDER", "", 0.8),
    ph(213.5, "UNDER", "", 0.8),
    Z(-26.2),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "serial_label",
    "label.serial",
    ph(31.15, "UNDER", "", 0.8),
    ph(202.4, "UNDER", "", 0.8),
    Z(-26.3),
    face="bottom",
    rot=180,
    parent="label.type",
)
P.place(
    "device_label",
    "label.device",
    ph(31.15, "UNDER", "", 0.8),
    ph(217.15, "UNDER", "", 0.8),
    Z(-26.3),
    face="bottom",
    rot=180,
    parent="label.type",
)
P.place(
    "main_board",
    "inside.board",
    est(60, "middle of the case", 2),
    est(146, "middle of the case", 3),
    Z(BOARD_TOP - 1.6),
    parent="case.tub",
)


def put(part, id, spot, group, name, src=BA, tol=0.12, **kw):
    return P.put(
        part,
        id,
        (ph(spot[0], src, "joint solution of the photos", tol), ph(spot[1], src, "joint solution of the photos", tol)),
        group,
        name,
        **kw,
    )


w = lambda r, src=BA, tol=0.12: Shape(
    dict(
        x0=q(r[0]),
        y0=q(r[1]),
        x1=q(r[2]),
        y1=q(r[3]),
        x=q((r[0] + r[2]) / 2),
        y=q((r[1] + r[3]) / 2),
        w=q(r[2] - r[0]),
        h=q(r[3] - r[1]),
    ),
    src,
    "photo",
    tol,
    "box round the letters",
)
WHITE, DIM, BAR = "#e3e7e6", "#8d9694", "#55626d"
print_word = lambda text, r, color=WHITE, src=BA, **kw: P.text(text, w(r, src), color=color, **kw)
legend = lambda text, r, on, color=PRINT: P.text(text, w(r), color=color, on=on)


def ring(centre, r1, r0, arcs, color=WHITE, **kw):
    x, y, r1, r0 = q(centre[0]), q(centre[1]), q(r1), q(r0)
    P.print(
        "printed_arc",
        [x - r1, y - r1, x + r1, y + r1],
        BA,
        centre=[x, y],
        r_outer=r1,
        r_inner=r0,
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        **kw,
    )


# effects: two columns of knobs and keys
FX = [
    ("mode", "Effect unit on or off; with SHIFT: single or group mode", "FX", "MODE", "dry_wet", "dry / wet"),
    ("fx1", "effect key 1", None, "FX 1", "knob_1", "effect knob 1"),
    ("fx2", "effect key 2", None, "FX 2", "knob_2", "effect knob 2"),
    ("fx3", "effect key 3", None, "FX 3", "knob_3", "effect knob 3"),
]
for u, side in enumerate(("fx_left", "fx_right")):
    for i, (k, does, above, bar, knob, kdoes) in enumerate(FX):
        put(
            "key_fx",
            f"{side}.{k}",
            (CR[u], ROW[k]),
            side,
            f"Effects {'left' if u == 0 else 'right'}: {does}",
            label=above,
            sublabel=bar,
        )
        put("fx_knob", f"{side}.{knob}", KNOB[u, i], side, f"Effects {'left' if u == 0 else 'right'}: {kdoes}")
        ring(KNOB[u, i], 8.93, 8.06, [(3.1, 157.7), (202.3, 356.9)])
for id, name, does in (
    ("browse", "BROWSE", "Browse: turn to scroll, push to choose"),
    ("loop_left", None, "Loop left deck: turn for the size, push to start"),
    ("loop_right", None, "Loop right deck: turn for the size, push to start"),
):
    put("encoder_cap", f"browse_loop.{id}", ENC[id], "browse_loop", does, label=name)
    P.place(
        "encoder_body",
        f"inside.{id}_encoder",
        ph(ENC[id][0], BA, "", 0.6),
        ph(ENC[id][1], BA, "", 0.6),
        Z(BOARD_TOP),
        parent="inside.board",
    )
ring(ENC["browse"], 10.99, 10.09, [(0, 360)], level=q(TOPP), note="lies on the back of the clear panel")
ring(ENC["loop_left"], 11.02, 10.15, [(0, 360)], level=q(TOPP), note="lies on the back of the clear panel")
ring(ENC["loop_right"], 11.0, 10.12, [(0, 360)], level=q(TOPP), note="lies on the back of the clear panel")
for (deck, i), spot in SMALL.items():
    put(
        "key_assign", f"deck_{deck}.assign_{i + 1}", spot, f"deck_{deck}", f"Send this deck to effect unit {i + 1}", cap_text="FX"
    )
for deck, spot in LOAD.items():
    put(
        "key_load",
        f"deck_{deck}.load",
        spot,
        f"deck_{deck}",
        f"Load the chosen track into the {deck} deck",
        cap_text="◀" if deck == "left" else "▶",
    )
put("key_shift", "browse_loop.shift", SHIFT, "browse_loop", "Shift", cap_text="SHIFT")
put("display_a", "deck_left.display", WIN[0], "deck_left", "Display: deck letter and loop size", tol=0.3)
put("display_b", "deck_right.display", WIN[1], "deck_right", "Display: deck letter and loop size", tol=0.3)
put(
    "touch_strip",
    "strip.touch",
    (59.93, 189.93),
    "strip",
    "Touch strip: pitch bend, seek, scratch, loop and effect control",
    tol=0.2,
)
LX = [11.84 + 4.823 * i for i in range(10)] + [64.68 + 4.803 * i for i in range(10)]
for i, x in enumerate(LX):
    put("strip_lamp", f"strip.lamp_{i + 1}", (x, 179.42), "strip", f"Lamp {i + 1} above the touch strip", tol=0.15)
for i, (x, turn, what) in enumerate(
    (
        (39.0, 0, "left pair, points left"),
        (43.6, 180, "left pair, points right"),
        (76.1, 0, "right pair, points left"),
        (80.7, 180, "right pair, points right"),
    ),
    1,
):
    put(
        "deck_arrow",
        f"strip.arrow_{i}",
        (x, 132.4),
        "strip",
        f"Arrow lamp beside BROWSE, {what}",
        "CLOSE+PANEL",
        0.3,
        rot_deg=turn,
    )
DECK = [
    ("hotcue_1", "one", 0, "1", "key_hotcue", "Hotcue 1", None),
    ("hotcue_2", "one", 1, "2", "key_hotcue", "Hotcue 2", None),
    ("hotcue_3", "three", 0, "3", "key_hotcue", "Hotcue 3", None),
    ("hotcue_4", "three", 1, "4", "key_hotcue", "Hotcue 4", None),
    ("flux", "flux", 0, "FLUX", "key_deck", "Flux mode; with SHIFT: tap the tempo", "TAP"),
    ("sync", "flux", 1, "SYNC", "key_deck", "Sync; with SHIFT: tempo master", "MASTER"),
    ("cue", "cue", 0, "CUE", "key_cue", "Cue", None),
    ("play", "cue", 1, "PLAY", "key_play", "Play and pause", None),
]
for u, deck in enumerate(("deck_left", "deck_right")):
    for k, row, i, cap, part, does, sub in DECK:
        put(part, f"{deck}.{k}", (CL[2 * u + i], ROW[row]), deck, does, cap_text=cap, sublabel=sub)
P.put(
    "usb_b",
    "rear.usb",
    (ph(59.85, "WHOLE+REARU+REAR", "", 0.3), photo(Z(-9.55), "WHOLE+REARU+REAR", "9.6 below the brushed plate", 0.4)),
    "rear",
    "USB",
    face="rear",
    face_y=0.8,
    label="USB",
)
P.put(
    "lock_slot",
    "rear.lock",
    (ph(16.9, "WHOLE+REARU+REAR", "", 0.3), photo(Z(-10.3), "WHOLE+REARU+REAR", "10.3 below the brushed plate", 0.4)),
    "rear",
    "Lock slot",
    face="rear",
    face_y=0.4,
)
P.place("usb_cable", "loose.usb_cable", -60, 60, 0, shown=False, note="supplied with the unit")

# ---- 5. printing ---------------------------------------------------------------------------------------------------------------------------
LEG = {
    "deck_left.hotcue_1": [("1", [16.33, 207.98, 17.08, 210.48])],
    "deck_right.hotcue_1": [("1", [78.07, 207.98, 78.83, 210.48])],
    "deck_left.hotcue_2": [("2", [40.98, 207.98, 42.28, 210.48])],
    "deck_right.hotcue_2": [("2", [102.72, 207.98, 104.05, 210.48])],
    "deck_left.hotcue_3": [("3", [16.10, 224.90, 17.37, 227.47])],
    "deck_right.hotcue_3": [("3", [77.83, 224.90, 79.10, 227.47])],
    "deck_left.hotcue_4": [("4", [40.85, 224.77, 42.33, 227.30])],
    "deck_right.hotcue_4": [("4", [102.62, 224.77, 104.08, 227.30])],
    "deck_left.flux": [("FLUX", [13.48, 241.87, 19.93, 244.42])],
    "deck_right.flux": [("FLUX", [75.27, 241.87, 81.75, 244.42])],
    "deck_left.sync": [("SYNC", [38.18, 241.70, 45.03, 244.30])],
    "deck_right.sync": [("SYNC", [99.95, 241.70, 106.80, 244.30])],
    "deck_left.cue": [("CUE", [14.13, 260.73, 19.28, 263.32])],
    "deck_right.cue": [("CUE", [75.82, 260.73, 80.95, 263.32])],
    "deck_left.play": [("PLAY", [38.33, 260.70, 44.60, 263.25])],
    "deck_right.play": [("PLAY", [100.20, 260.70, 106.48, 263.25])],
    "deck_left.assign_1": [("FX", [12.70, 131.4, 15.45, 133.95])],
    "deck_left.assign_2": [("FX", [27.30, 131.4, 30.07, 133.95])],
    "deck_right.assign_1": [("FX", [89.40, 131.4, 92.10, 133.95])],
    "deck_right.assign_2": [("FX", [103.95, 131.4, 106.70, 133.95])],
    "deck_left.load": [("◀", [40.20, 165.53, 42.07, 168.05])],
    "deck_right.load": [("▶", [77.50, 165.55, 79.31, 168.02])],
}
for id, rows in LEG.items():
    for text, r in rows:
        legend(text, r, id)
legend("SHIFT", [56.4, 165.1, 64.0, 167.85], "browse_loop.shift", "#e6e9e8")
print_word("FX", [14.68, 22.55, 17.83, 25.15], DIM), print_word("FX", [101.68, 22.53, 104.80, 25.12], DIM)
print_word(
    "BROWSE", [54.33, 127.82, 64.73, 130.47], DIM, "CLOSE+PANEL", level=q(TOPP), note="lies on the back of the clear panel"
)
bar = lambda x0, x1, y0: P.print("printed_fill", [q(x0), q(y0), q(x1), q(y0 + 3.66)], BA, color=BAR, corner_r=0.3)
for y in (37.17, 64.21, 91.18, 118.17):
    bar(8.31, 24.34, y), bar(95.28, 111.32, y)
for x0, x1 in ((8.31, 24.33), (33.28, 49.31), (70.26, 86.29), (95.28, 111.30)):
    bar(x0, x1, 248.50)
for t, a, b in (
    ("MODE", [12.58, 37.63, 20.05, 40.22], [99.57, 37.63, 107.05, 40.22]),
    ("FX 1", [13.75, 64.70, 18.78, 67.23], [100.78, 64.70, 105.80, 67.23]),
    ("FX 2", [13.47, 91.68, 18.98, 94.25], [100.52, 91.68, 106.03, 94.25]),
    ("FX 3", [13.53, 118.68, 18.98, 121.25], [100.55, 118.68, 106.02, 121.25]),
    ("TAP", [13.85, 248.98, 18.80, 251.55], [75.72, 248.98, 80.67, 251.55]),
    ("MASTER", [35.92, 248.97, 46.53, 251.58], [97.87, 248.97, 108.50, 251.58]),
):
    print_word(t, a), print_word(t, b)
# end strips and rear wall: only blank zones for sign, name and logo
P.brand([q(3.9), q(4.35), q(11.4), q(11.8)], "FXS+WHOLE", "round sign, light grey, 7.4 across", level=float(LIP))
P.brand(
    [q(12.8), q(5.05), q(53.2), q(11.0)], "FXS+WHOLE", "product line name in fat capitals 5.9 high, light grey", level=float(LIP)
)
P.brand([q(103.9), q(3.2), q(115.95), q(12.0)], "FXS+WHOLE", "maker logo, light grey", level=float(LIP))
P.brand(
    [q(5.0), q(281.6), q(41.4), q(287.6)], "TRANS", "model name in thin capitals, cool grey (about #6f7c86)", level=float(LIP)
)
P.brand([q(89.8), Z(-18.1), q(111.6), Z(-2.4)], "WHOLE+REARU+LOGOBIG", "maker logo, light grey", face="rear")
P.text(
    "USB",
    [q(57.35), Z(-19.35), q(62.1), Z(-17.2)],
    src="WHOLE+REARU+REAR",
    face="rear",
    color="#b9bcbe",
    note="reads upright from the rear",
)
P.print(
    "printed_fill",
    [q(15.4), Z(-19.4), q(18.05), Z(-17.05)],
    "WHOLE+REARU+REAR",
    face="rear",
    color="#b9bcbe",
    corner_r=0.1,
    note="padlock sign, body; the letter in it belongs to the maker of the lock: left out",
)
P.print(
    "printed_path",
    [q(15.8), Z(-17.05), q(17.65), Z(-15.75)],
    "WHOLE+REARU+REAR",
    face="rear",
    points=[
        [q(16.0), Z(-17.05)],
        [q(16.0), Z(-16.65)],
        [q(16.2), Z(-16.2)],
        [q(16.72), Z(-15.98)],
        [q(17.25), Z(-16.2)],
        [q(17.45), Z(-16.65)],
        [q(17.45), Z(-17.05)],
    ],
    line_mm=0.45,
    color="#b9bcbe",
    note="padlock sign, shackle",
)

# ---- 6. proof and words -----------------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("RENDTOP", "work/flat.json", note="the layout laid over the maker's render from straight above")
for src, name in (
    ("FXS", "fxs"),
    ("PANEL", "panel"),
    ("TRANS", "trans"),
    ("CLOSE", "close"),
    ("LIT1", "lit1"),
    ("LIT2", "lit2"),
    ("FRONT", "front"),
    ("WHOLE", "whole"),
    ("HERO", "hero"),
    ("HERO2", "hero2"),
    ("HERO3", "hero3"),
    ("SHOPR", "shopr"),
    ("SHOPCAB", "shopcab"),
    ("MAT2", "mat2"),
    ("MAT", "mat"),
):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(
            src,
            f"work/cam-{name}.json",
            note="solved on printed marks, key and ring outlines; a fifth of them kept out as the test",
        )
P.gaps = [
    "No drawing with sizes was found: the maker's manual and setup guide hold renders only and give no size. All sizes are read from photos, scaled by the published width of 120 mm.",
    "The published depth is 294 mm; the photo solution gives 292.5 +- 0.7 when the width is 120 mm. The published height is 52 mm; measured 51.0 to the pointer ribs.",
    "No picture of an opened MK2 was found (looked for on review pages, repair articles and used-unit sites): board, encoders and everything hidden are estimates taken from the older X1.",
    "Single spare pieces of this unit were not found at the parts shops of the kit: looked for in the spare part list.",
]
P.brief = dict(
    summary="Narrow black two-deck controller, 120 x 292.5 mm: brushed aluminium top between two raised end strips, eight tall fluted knobs with white pointers, a mirror-glossy panel in the middle with three push encoders, two red displays, a row of 20 lamps and a sunk touch strip, sixteen milky keys in front.",
    start_from="The case, end strips, FX knobs and encoder caps are those of the older X1 (MK1) with small changes; the glossy panel is new.",
    new_shapes=[
        "raised end strip with a slope",
        "tub with sunk side channels and sloped underside at both ends",
        "clear panel with the print on its back and a sunk touch field with sloping walls",
        "small black key with a flush white window",
        "fluted cap with skirt and white pointer rib",
    ],
)
P.play = [
    "FX left / right: the blank key under FX switches the effect unit, with SHIFT it changes between single and group mode; FX 1 to FX 3 work the single effects; the knobs set dry/wet and three values.",
    "Small FX keys: send the deck of that side to effect unit 1 or 2.",
    "BROWSE: turn to scroll, push to choose; the arrow keys load the track into the left or right deck; with SHIFT they switch Snap (left) and Quantize (right).",
    "Loop encoders: turn for the loop size (shown on the display), push to start the loop; with SHIFT: needle drop.",
    "Touch strip: pitch bend while playing, seek when stopped; with an effect or loop key held it sets that value; the 20 lamps show the place in the track.",
    "1 to 4: hotcues in their own colours; FLUX (with SHIFT: TAP), SYNC (with SHIFT: MASTER), CUE, PLAY.",
    "SHIFT with both arrow keys: MIDI mode on and off.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
