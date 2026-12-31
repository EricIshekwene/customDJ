"""Traktor Kontrol X1 (MK1, 2010) packet. Run:  python3 tools/packet.py   (from the packet folder; needs the private raw folder, see sources.json)

How it was measured: the maker's own top render (manual p.10) and 19 real photos were solved together, so that one set of places fits all of
them to 0.03 to 0.2 mm. Heights come from that solution, the end profile from a review photo of the rear corner, the underside from photos
straight from below, the inside from a repair article. Scale: 120 x 294 mm holds in both directions with one scale to 0.1 %.
In this file y is counted from the rear edge, Z(..) turns a height counted from the flat top plate into millimetres above the desk.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-x1-mk1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
MAN = "manual/traktor_kontrol_x1_manual_english.pdf"
P.source("TOP", MAN, page=10, title="Manual p.10: maker's render straight from above", tag="photo", tol=0.15)
P.source("REAR", MAN, page=11, title="Manual p.11: maker's render of the rear", tag="photo", tol=0.4)
P.source("COVER", MAN, page=1, title="Manual p.1: maker's render, three-quarter view (an earlier design: shapes only)")
P.source("MAN12", MAN, page=12, title="Manual p.12: the four sections and what they do")
P.source(
    "EDITOR",
    "manual/Controller_Editor_Manual_English_2017_01.pdf",
    page=152,
    title="Controller Editor manual p.152: 24 keys, 8 knobs, 4 push encoders, SHIFT and HOTCUE",
)
B = "bonedo_Traktor_Kontrol_X1_"
P.source("ANGLE", B + "MIDI-Controller.jpg", title="Review photo, whole unit from the front right, 2508 px")
P.source(
    "LIT",
    B + "und_Maschine_Designvergleich_Beleuchtungskonzept.jpg",
    title="Review photo, whole unit from above, keys lit, 2622 px",
)
P.source("SIDE", B + "und_Maschine_Designvergleich_Bauhoehe.jpg", title="Review photo, left end at desk level, 2948 px")
P.source("FXS", B + "effektsektion.jpg", title="Review photo, effects section with six knobs, 1622 px")
P.source("BROWSE", B + "_Browse__und_loopsektion.jpg", title="Review photo, browse and loop section from above, 2042 px")
P.source("TRANS", B + "Transportsektion.jpg", title="Review photo, transport section from above, 1998 px")
P.source("SLOTS", B + "Hardwareseitige_Timecode_Wahl.jpg", title="Review photo, transport keys and their slots, 2238 px")
P.source("ENC", B + "Buttons_Encoder.jpg", title="Review photo, two encoders and the keys round them, 3008 px")
P.source("FRONT", "bonedo_Traktor_Kontrol_X1.jpg", title="Review photo, front end with the front wall and a foot, 3008 px")
P.source("EDGE", B + "Effektshorcuts.jpg", title="Review photo, left edge: side channel, shell, FX keys, 3008 px")
P.source("HOTC", B + "_Hotcues_am_Deck.jpg", title="Review photo, transport keys lit blue, 1792 px")
P.source(
    "GREEN", B + "MIDI-Kompatibilitaetsmodus.jpg", title="Review photo, HOTCUE key lit green, encoder caps from above, 2286 px"
)
P.source("BOX", B + "Lieferumfang_korr.jpg", title="Review photo, everything that is in the box")
P.source(
    "REARP", "futurecdn_8c1a895684bc96bd6842b8e5577456b3.jpg", title="Review photo, rear wall and the whole left end, 1863 px"
)
P.source("FRONTR", "futurecdn_8b6495065c3daae133edb616c8cf8e4d.jpg", title="Review photo, front and right end, 850 px")
P.source("UTOP", "ebayimg_s-l1600_724019.jpg", title="Used unit photo, whole panel from above, 1599 px")
P.source("UFX", "ebayimg_s-l1600_f67139.jpg", title="Used unit photo, effects section from above, 1599 px")
P.source("UTOP2", "ebayimg_s-l1600_610497.jpg", title="Second used unit photo, straight from above, 1600 px")
P.source("UNDER", "ebayimg_s-l1600_f493a0.jpg", title="Second used unit photo, whole underside and the USB plug, 1600 px")
P.source("UNDER3", "imageflux_IMG20240423130515.jpg", title="Third used unit photo, underside straight from below, 1280 px")
P.source("LABELS", "imageflux_IMG20240423130527.jpg", title="Third used unit photo, labels on the underside enlarged, 1280 px")
P.source(
    "WELLS", "imageflux_IMG20240423130532.jpg", title="Third used unit photo, screw holes and the raised field enlarged, 1280 px"
)
P.source(
    "CABLE", "imageflux_IMG20240423130658.jpg", title="Third used unit photo, USB cable with ferrite bead and both plugs, 1280 px"
)
P.source("BAG", "imageflux_IMG20240423130642.jpg", title="Third used unit photo, both halves of the bag, 1280 px")
P.source(
    "REARU", "imageflux_f6d43c88304f5a8c1e6efb3ef13a4a11.jpg", title="Fourth used unit photo, rear wall straight on, 1280 px"
)
P.source(
    "FLATU",
    "imageflux_ed251d42cdcdfd056c4bb0be161231ca.jpg",
    title="Fourth used unit photo, straight from above, 1280 px high",
    tag="photo",
    tol=0.5,
)
P.source(
    "ENDR", "imageflux_a8085e5112b996f4bb07cf3b8a491fc0.jpg", title="Fifth used unit photo, right end at desk level, 1280 px"
)
P.source(
    "SHEET",
    "imageflux_f30e9431f77110f1050541aeee84b8d6.jpg",
    title="Fifth used unit photo, Sample Deck overlay sheet from its edge",
)
P.source(
    "SHEET2",
    "marktplaats_c11d5d77-055f-4f39-aeac-a2736d441592.jpg",
    title="Sixth used unit photo, overlay sheet beside the unit, straight from above, 1606 px",
)
P.source("BAG2", "imageflux_8aff5fa7401562d986092f8e1c77e1c4.jpg", title="Fifth used unit photo, bag closed with its strap")
P.source(
    "KEYBIG",
    "djworx_native-instruments-kontrol-x1_5161338130_o-scaled.jpg",
    title="Review close-up photo, HOTCUE key and its bar, 2048 px",
)
P.source(
    "KNOBBIG",
    "djworx_native-instruments-kontrol-x1_5161345122_o-scaled.jpg",
    title="Review close-up photo, FX knob with flutes, skirt and pointer, 2048 px",
)
P.source(
    "STRIPBIG",
    "djworx_native-instruments-kontrol-x1_5160739537_o-scaled.jpg",
    title="Review close-up photo, rear strip, brushed metal, USB plug, 2048 px",
)
P.source(
    "KNOBS2",
    "djworx_native-instruments-kontrol-x1_5160742405_o-scaled.jpg",
    title="Review close-up photo, FX knobs from the right front, 2048 px",
)
P.source(
    "LITALL",
    "djworx_native-instruments-kontrol-x1_5161344108_o-scaled.jpg",
    title="Review photo, whole panel lit, dim and bright keys, 2048 px",
)
P.source(
    "INSIDE",
    "pcdn_open-the-controller.jpg",
    title="Repair article photo: board in the lower tub, key frames in the upper shell, screws",
)
P.source(
    "INSIDE2",
    "pcdn_add-colored-buttons-traktor-kontrol-x1-mk1-mod.jpg",
    title="Repair article photo: whole board, whole upper shell from below, bare encoder shaft",
)
P.source(
    "FRAMES",
    "pcdn_cut-insert-paper-colors-kontrol-x1-2.jpg",
    title="Repair article photo: key frames and ribs of the upper shell from below, 1000 px",
)
P.source(
    "SHAFTS",
    "reverb_c6f6830a-9bb0-40e0-a41d-6abc37c04ae4.jpg",
    title="Used unit photo with one encoder cap missing: the bare shaft",
)
P.source("HERO", "digitaldjtips_traktor-kontrol-x1.jpg", title="Maker's render, three-quarter view, lit, 1180 px")
AF = "audiofanzine_native-instruments-traktor-kontrol-x1-"
P.source("LEFTP", AF + "2651797.jpg", title="Owner's photo, whole left side with channel, upper shell and knobs, 1600 px")
P.source("RIGHTP", AF + "2651796.jpg", title="Owner's photo, whole right side, unit upside down, 1600 px")
P.source("REARAF", AF + "2651798.jpg", title="Owner's photo, whole rear wall and the knobs behind it")
P.source("FRONTAF", AF + "2651799.jpg", title="Owner's photo, whole front wall")
P.source("REARBIG", AF + "6837527.jpg", title="Owner's photo, rear wall close up at its own height")
P.source("UNDERBIG", AF + "6349707.jpg", title="Owner's photo, whole underside, labels sharp, 12 megapixels")
P.source("UNDERBIG2", AF + "6528882.jpg", title="Owner's photo, whole underside, 12 megapixels")
P.source("UNDERBIG3", AF + "6553427.jpg", title="Owner's photo, whole underside, screw under the type label visible")
P.source("GRID", AF + "6568067.jpg", title="Owner's photo, unit on a cutting mat with a centimetre grid")
P.source("GRIDCABLE", AF + "6568071.jpg", title="Owner's photo, USB cable on a centimetre grid")
P.source("GRIDSHEET", AF + "6568069.jpg", title="Owner's photo, overlay sheet with red print on a centimetre grid")
P.source(
    "SIZES",
    "yimg_i-img1200x900-17835801607869df09m.jpg",
    title="Seller's data sheet: 120 x 52 x 294 mm, 650 g, USB 2.0 type B, bus powered (the scene in it is made up: not used for measuring)",
)
P.source(
    "BONTXT",
    url="https://www.bonedo.de/artikel/native-instruments-kontrol-x1/",
    title="Review text: 290 x 120 x 52 mm, 690 g, knobs with centre detent",
    kind="page",
)
P.source(
    "DJTT",
    url="https://djtechtools.com/2010/05/26/native-instruments-kontrol-x1-review/",
    title="Review of 26 May 2010: rubber-coated knobs, build",
    kind="page",
)
P.source(
    "REPAIR",
    url="https://djtechtools.com/2013/10/03/diy-how-to-add-colored-buttons-to-traktor-kontrol-x1/",
    title="Repair article: how the unit is opened, colour inserts in the key frames",
    kind="page",
)

ph = lambda v, src, how, tol: photo(v, src, how, tol)
BA = "TOP+ANGLE+UTOP"  # the joint solution of the render and the photos

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W, D = tp(120.0, "SIZES", "stated by the seller's sheet and the review", 0.2), tp(
    294.0, "SIZES", "stated by the seller's sheet; 294.05 measured", 0.2
)
H = ph(
    30.3,
    "REARP+REAR+SIDE",
    "desk to the flat top plate: mirror image in a glossy table 30.3 (35 readings on 7 knobs, 30.1 to 30.5), rear render 30.2, side photo 29.9, soles of two pads 30.5 and 30.9",
    0.3,
)
FOOT = ph(
    3.85,
    "REARP+SIDE+UNDER",
    "sole of the pads below the floor they are glued to: the plate 30.3 above the desk, that floor 26.45 below the plate; the soles on one used unit seen from both sides: 3.55",
    0.4,
)
LIP = ph(3.2, "SIDE+REARP", "flat of the raised end strips above the flat top plate", 0.15)
Z = lambda t: round(float(H) + t, 2)  # height above the desk of a point t mm above the flat top plate
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol X1 (first version, MK1)",
    maker="Native Instruments GmbH, Berlin; made in China (type label)",
    category="modular controller",
    list_category="modular",
    decks=2,
    year_released=tp(2010, "DJTT", "reviewed 26 May 2010; announced in November 2009"),
    status="discontinued",
    naming='Show as "in the style of a two-deck transport and effects controller"; never as the maker\'s product.',
    colours=["black"],
    not_to_be_mixed_up_with="X1 MK2 (2013: touch strip and displays) and X1 MK3 (2023: another case)",
)
PROFILE = [(0, 0.5), (0, 1.1), (0.65, 2.55), (2.1, 3.2), (15.1, 3.2), (17.3, 1.0), (18.2, 0.55), (18.5, 0)]
side_line = [[y, Z(z)] for y, z in PROFILE] + [[294 - y, Z(z)] for y, z in reversed(PROFILE)]
under_line = [
    [293.15, Z(-21.2)],
    [289.9, Z(-22.1)],
    [277.0, Z(-25.9)],
    [274.6, Z(-26.95)],
    [19.4, Z(-26.95)],
    [17.0, Z(-25.9)],
    [4.1, Z(-22.1)],
    [0.85, Z(-21.2)],
]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.4, "the corners of the flat plate and of the case look sharp in every photo", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=tp(52, "SIZES+BONTXT", "seller's sheet and review; 51.0 measured from the desk to the knob pointers"),
        weight_kg=tp(0.65, "SIZES", "the review says 0.69"),
    ),
    measured=dict(
        end_strip_top_above_desk_mm=H + LIP,
        fx_knob_top_above_desk_mm=ph(50.55, "SIDE+REARP", "flat of the cap", 0.4),
        overall_height_mm=ph(51.0, "SIDE+REARP", "white pointer ribs of the FX knobs", 0.4),
        flat_bottom_above_desk_mm=ph(3.9, "REARP+SIDE", "", 0.4),
        end_profile_yz=side_line + under_line,
        note="seen from its end the case is the same at the rear and at the front, mirrored about y 147",
    ),
    feet=dict(
        count=4,
        size_mm=[30.6, 22.6],
        centres_mm=[[20.2, 31.8], [99.9, 31.8], [20.2, 262.2], [99.9, 262.2]],
        note="flat textured rubber pads, one near each corner",
    ),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#1c1c1d",
        top_color="#2b2b2c",
        legend_color="#ececec",
        legend_dim_color="#888a8c",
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
        finish="strong straight brushing from left to right, satin",
        color="#2b2b2c",
        src="KEYBIG",
    ),
    dict(
        part="end strips",
        material="aluminium, black anodised",
        finish="very fine brushing from left to right",
        color="#27282c",
        src="STRIPBIG",
    ),
    dict(part="upper shell and lower tub", material="ABS (est)", finish="fine matt grain", color="#1c1c1d", src="REARP"),
    dict(
        part="keys", material="milky translucent plastic", finish="satin, dark grey print on top", color="#bcc4c8", src="KEYBIG"
    ),
    dict(
        part="knob caps",
        material="plastic with a rubber skin",
        finish="matt, slightly rough",
        color="#2b2b2c",
        src="KNOBBIG+DJTT",
    ),
]
P.specs = dict(
    power="USB bus",
    weight_kg=0.65,
    connection="USB 2.0, type B socket",
    controls="30 keys (24 assignable, SHIFT, HOTCUE and 4 FX assign keys counted by the maker as buttons), 8 knobs, 4 push encoders",
    lights="red under the 12 FX keys, blue under the 16 loop and transport keys, white or green under HOTCUE; each key has a dim and a bright state",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="lock slot", count=1)]
P.check("overall depth, scale set by the width of 120 mm alone", 294.05, 294.0, "SIZES", 0.3)
P.check(
    "overall height, desk to the pointer ribs (published height probably rounded up: the rear render shows 50.8)",
    51.0,
    52.0,
    "SIZES",
    3,
)
P.check("overall width over the end strips, scale set by the depth of 294 mm alone", 120.7, 120.0, "SIZES", 1)

# ---- 3. pieces ---------------------------------------------------------------------------------------------------------------
HX, HY = 60.0, 147.0  # middle of the case: solids of the case pieces are centred there


def mirror_y(half):
    """outline of the rear half [y from the rear edge, height] made whole: the front end is its mirror image"""
    return [[y - HY, z] for y, z in half] + [[HY - y, z] for y, z in reversed(half)]


def fillet(pts, i, r, n=5):
    """round corner i of an open outline with radius r"""
    (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[i + 1]
    u, v = (ax - bx, ay - by), (cx - bx, cy - by)
    lu, lv = math.hypot(*u), math.hypot(*v)
    u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
    half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
    t, m = r / math.tan(half), (u[0] + v[0], u[1] + v[1])
    k = r / math.sin(half) / math.hypot(*m)
    o = (bx + m[0] * k, by + m[1] * k)
    a0 = math.atan2(by + u[1] * t - o[1], bx + u[0] * t - o[0])
    a1 = math.atan2(by + v[1] * t - o[1], bx + v[0] * t - o[0])
    d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    arc = [[round(o[0] + r * math.cos(a0 + d * q / n), 3), round(o[1] + r * math.sin(a0 + d * q / n), 3)] for q in range(n + 1)]
    return pts[:i] + arc + pts[i + 1 :]


# lower tub. Heights in this list count from the flat top plate; LOW turns them into heights above the lowest point of the tub
LOW = 27.0
up = lambda L: [[a, round(b + LOW, 3)] for a, b in L]
rear_bottom = fillet(
    [
        [0.1, 0.5],
        [0.82, -21.35],
        [4.08, -22.1],
        [10.47, -24.0],
        [17.0, -25.9],
        [18.2, -26.8],
        [19.4, -26.95],
        [20.2, -26.45],
        [43.3, -26.45],
        [44.0, -27.0],
        [46.0, -27.0],
        [49.8, -26.4],
    ],
    1,
    2.8,
)
seam = [[0.1, 0.5], [14.25, 0.25], [16.75, -2.85]]  # joint between tub and upper shell, seen from the end
tub = mirror_y(up(rear_bottom)) + [[HY - y, z + LOW] for y, z in seam] + [[y - HY, z + LOW] for y, z in reversed(seam)]
channel = mirror_y(up([[2.8, 1.2], [2.9, -18.2], [3.5, -19.0], [7.0, -20.1], [14.6, -22.3], [17.5, -22.95], [19.5, -23.1]]))
room = mirror_y(up([[2.9, 1.5], [3.3, -18.9], [5.2, -20.2], [10.9, -21.9], [17.4, -23.8], [20.0, -24.4]]))
SCREWS_FLAT = [(18.2, 74.1), (101.8, 74.1), (60.2, 86.2), (13.2, 187.45), (106.9, 187.45)]
SCREWS_END = [(13.5, 13.0), (106.7, 13.0), (13.4, 280.9), (60.1, 280.9), (106.7, 280.9)]
HIDDEN_SCREW = (59.8, 234.8)
at = lambda x, y, z: [round(x - HX, 2), round(y - HY, 2), round(z + LOW, 2)]
bosses = (
    [dict(cyl=[11.4, 9.0], at=at(x, y, -25.2)) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]]
    + [dict(cyl=[11.4, 7.6], at=at(x, y, -22.8)) for x, y in SCREWS_END]
    + [dict(cyl=[12.6, 12.5], at=at(60.2, 118.1, -25.2))]
)
wells = [dict(cyl=[8.5, 5.5 + 1], at=at(x, y, -27.4), cut=True) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]] + [
    dict(cyl=[8.5, 7.5], at=at(x, y, -26.6), cut=True) for x, y in SCREWS_END
]
wells += [
    dict(
        rz=[[0, -1], [5.65, -1], [5.65, 0], [5.1, 0.35], [4.55, 1.1], [4.35, 2.0], [4.35, 12.0], [0, 12.0]],
        at=at(60.2, 118.1, -26.4),
        cut=True,
    )
]
walls = [
    dict(box=[13.2, 9, 11.3], r=0.4, at=at(60.1, 1.5, -9.2 - 5.65), cut=True),
    dict(box=[7.7, 9, 3.4], r=0.2, at=at(18.4, 1.5, -9.9 - 1.7), cut=True),
]
P.part(
    "lower_tub",
    "Lower tub: floor, end walls and side walls",
    "chassis",
    dict(w=W, d=D, h=ph(27.5, "REARP+UNDER", "from the two cross ridges underneath to the joint line on the rear wall", 0.4)),
    dims=dict(
        rear_wall_lean_deg=ph(1.8, "REARP", "leans in on its way down: 0.7 mm over 22", 0.3),
        lower_corner_y=ph(0.85, "REARP", "where the end wall and the slope would meet, from the outer edge", 0.3),
        lower_corner_r=ph(2.8, "REARP", "the corner between the end wall and the slope is round", 0.5),
        lower_corner_below_plate=ph(21.2, "REARP", "", 0.4),
        end_slope_deg=ph(16.4, "REARP+SIDE", "slope under each end, from the corner to the first ridge", 0.6),
        ridge_1_y=ph(18.8, "SIDE+UNDER3", "first cross ridge underneath, from the outer edge", 0.4),
        ridge_2_y=ph(45.0, "SIDE+UNDER3", "second cross ridge underneath, from the outer edge", 0.4),
        channel_depth=ph(3.6, "REARP+EDGE", "both side walls are sunk by so much", 0.5),
        channel_lower_edge_below_plate=ph(23.1, "REARP+ENDR+LEFTP+RIGHTP", "", 0.3),
        channel_end_y=ph(
            2.8,
            "LEFTP+RIGHTP+REARP",
            "end arm between the outer edge and the channel: 2.6 to 3.0 at three ends of the straightened side photos, 3.3 in the rear photo",
            0.4,
        ),
        usb_opening_w=ph(13.2, "REARP+REAR", "", 0.5),
        usb_opening_h=ph(11.3, "REARP+REAR", "", 0.4),
        lock_opening_w=ph(7.7, "REARP+REAR", "", 0.3),
        lock_opening_h=ph(3.4, "REARP+REAR", "", 0.2),
        screw_well_dia=ph(8.5, "UNDER", "mean of ten", 0.3),
        screw_well_depth=ph(5.5, "UNDER", "to the screw heads", 1.5),
        big_hole_dia=ph(8.7, "UNDER", "hole near the middle, without a screw", 0.4),
        big_hole_rim_dia=ph(11.3, "UNDER", "wide rounded rim", 0.4),
        inside_w=ph(109.4, "INSIDE", "the board fills the room between the side walls", 1.2),
        side_wall=est(1.6, "sunk side wall at 3.6, board edge at 5.2", 0.6),
        floor=est(2.0, "usual wall of a moulded tub", 0.6),
        lower_side_edge_r=ph(1.0, "ENDR+UNDER3", "", 0.5),
        rear_wall_lower_corner_r=ph(2.4, "REARU+REARP", "left and right lower corner of the end walls, seen from the rear", 0.6),
    ),
    profile=dict(
        what="seen from its end [y, height above the lowest ridge], pulled across the width; side channels, room, screw wells and sockets cut out",
        base="the two cross ridges underneath, 3.3 mm above the desk",
        c="photo",
        src="REARP+SIDE+UNDER",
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
    colour="#1c1c1d",
    finish="fine matt grain",
    detail=[
        "Rear and front end are the same shape, mirrored. The front wall is plain, the rear wall has the USB opening and the lock slot.",
        "Both long sides are sunk 3.6 mm between an arm at each end and a 3.3 mm high lower rim; the upper edge of the channel is the upper shell.",
        "Underneath: a slope at each end, a ridge, a flat field for the rubber pads, a second ridge, then the flat bottom.",
        "Ten screw wells; an eleventh screw sits under the type label. One bigger hole with a rounded rim near the middle ends in a closed dome that comes up through the board.",
        "A raised outline of the maker's sign lies at x 22.4 to 98.4, y 123 to 180.7 underneath: maker lettering, leave the field plain.",
    ],
    refs=[
        ("REARP", "rear wall and left end"),
        ("LEFTP", "whole left side"),
        ("RIGHTP", "whole right side"),
        ("UNDERBIG", "whole underside, sharp"),
        ("REARAF", "whole rear wall"),
        ("FRONTAF", "whole front wall"),
        ("UNDER3", "whole underside"),
        ("ENDR", "right end with the channel"),
        ("SIDE", "outline from the left"),
        ("FRONT", "front wall"),
        ("INSIDE", "tub from inside with the board"),
    ],
    build=[
        "Pull the end outline across the 120 mm width.",
        "Cut the two side channels 3.6 mm deep.",
        "Hollow it from above (109.6 mm wide).",
        "Set the screw posts on the floor and drill the wells from below.",
        "Cut the USB opening and the lock slot into the rear wall.",
        "Round the lower side edges by about 1 mm and the lower corners of the end walls by about 2 mm.",
    ],
    unknown=["ribs on the floor", "exact wall thickness", "depth of the big hole"],
)

# the openings in the upper shell and the plate
COL, ROW = [18.26, 41.39, 60.0, 78.6, 101.73], dict(
    on=31.4, one=58.62, two=85.81, three=112.96, shift=142.2, fx=162.3, hot=187.5, io=207.6, beat=225.8, cue=243.87, play=261.85
)
KEYS = (
    [(COL[c], ROW[r]) for r in ("on", "one", "two", "three") for c in (0, 4)]
    + [(60.0, ROW["shift"]), (60.0, ROW["hot"])]
    + [(COL[c], ROW[r]) for r in ("fx", "io", "beat", "cue", "play") for c in (0, 1, 3, 4)]
)
KNOBS = [(x, y) for y in (31.61, 58.75, 85.77, 112.94) for x in (41.5, 78.63)]
ENCS = [(18.33, 142.11), (101.67, 142.14), (29.86, 187.39), (90.15, 187.36)]
rect = lambda x, y, w, d: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
disc = lambda x, y, r, n=32: [
    [round(x + r * math.sin(2 * math.pi * i / n), 3), round(y - r * math.cos(2 * math.pi * i / n), 3)] for i in range(n)
]
holes = (
    [rect(x - HX, y - HY, 17.6, 9.7) for x, y in KEYS]
    + [disc(x - HX, y - HY, 5.2) for x, y in KNOBS]
    + [disc(x - HX, y - HY, 4.9) for x, y in ENCS]
)
SH = 2.95  # lower edge of the upper shell, below the plate top
shell_end = [
    [0.45, 0.5],
    [0.5, 1.0],
    [1.1, 2.15],
    [2.25, 2.65],
    [14.9, 2.65],
    [17.05, 0.5],
    [18.1, 0.05],
    [18.6, -1.05],
    [18.6, -2.95],
    [16.75, -2.95],
    [14.25, 0.25],
]
P.part(
    "upper_shell",
    "Upper shell: frame under the top plate with a box rib at each end",
    "panel",
    dict(w=W, d=D, h=ph(5.6, "REARP", "from its lower edge along the sides to its top under the end strips", 0.4)),
    dims=dict(
        lower_edge_below_plate=ph(2.95, "REARP", "along the side channel", 0.3),
        end_step_y=ph(14.25, "REARP", "the lower edge steps down between y 14.25 and 16.75 from each end", 0.4),
        slab=est(1.95, "what is left between the plate and the lower edge", 0.4),
        key_hole_w=est(17.6, "a little wider than the slot in the plate, it is not seen from above", 0.5),
        key_hole_d=est(9.7, "a little deeper than the slot in the plate", 0.5),
        rib_w=ph(1.1, "FRAMES", "ribs between the keys, underneath", 0.3),
        post_dia=ph(5.4, "FRAMES", "screw posts underneath", 0.6),
    ),
    profile=dict(
        what="a slab with an opening for every key and shaft [x, y from its middle], and a rib at each end [y from the middle, height]",
        base="lower edge along the sides, 27.35 mm above the desk",
        c="photo",
        src="REARP+EDGE",
        tol=0.4,
        solids=[
            dict(xy=rect(0, 0, 120, 257.4), holes=holes, h=1.95),
            dict(pts=[[y - HY, round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
            dict(pts=[[HY - y, round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#232325",
    finish="fine matt grain",
    detail=[
        "It is seen as a dark band 2 to 3 mm high under the plate along both sides and as the cheek below each end strip.",
        "Underneath: a grid of ribs 1.1 mm thick between the keys and knobs, screw posts between the key columns at y 73.9 and 234.8 and in both end boxes.",
    ],
    refs=[
        ("REARP", "left end: band, step and cheek"),
        ("FRAMES", "from below: ribs, posts, key frames"),
        ("INSIDE", "rear half from below"),
        ("EDGE", "band above the side channel"),
        ("ENDR", "right end"),
    ],
    build=[
        "Slab 120 x 257.4 with the openings.",
        "Box rib at each end that carries the end strip.",
        "Ribs and posts underneath if the inside is to be shown.",
    ],
    unknown=["thickness of the slab", "height of the ribs"],
)
STRIP = ph(
    120.6,
    "FRONT+HOTC+ANGLE+LIT+REARU",
    "stands out beyond the flat plate and the tub by 0.2 to 0.4 on each side; render 120.7",
    0.3,
)
outer = [[0, 0.5], [0, 1.1], [0.2, 1.75], [0.65, 2.55], [1.25, 3.0], [2.1, 3.2], [15.1, 3.2], [17.3, 1.0], [18.2, 0.55]]
inner = [[18.2, 0.05], [17.0, 0.5], [14.9, 2.7], [2.25, 2.7], [1.2, 2.3], [0.6, 1.5], [0.5, 1.05], [0.5, 0.5]]
P.part(
    "end_strip",
    "Raised end strip, brushed aluminium",
    "panel",
    dict(
        w=STRIP,
        d=ph(18.2, "REARP+SIDE", "from the outer edge to the dark slit before the plate", 0.2),
        h=ph(3.15, "SIDE+REARP", "", 0.2),
    ),
    dims=dict(
        flat_y0=ph(2.1, "REARP", "end of the rounded outer edge", 0.3),
        flat_y1=ph(15.1, "SIDE+REARP", "start of the slope down to the plate", 0.3),
        foot_of_slope_y=ph(17.3, "SIDE+REARP", "", 0.3),
        lip_h_at_foot=ph(0.55, "REARP", "edge at the slit, above the plate", 0.2),
        sheet=est(0.5, "the edge is not seen anywhere", 0.3),
        slit_to_plate=ph(0.4, "SLOTS+STRIPBIG", "dark slit", 0.15),
    ),
    profile=dict(
        what="seen from its end [y from its middle, height], pulled along the width; the outer edge is on the left (rear strip)",
        base="0.05 mm above the flat plate",
        c="photo",
        src="REARP+SIDE",
        tol=0.2,
        solids=[dict(pts=[[round(y - 9.1, 3), round(z - 0.05, 3)] for y, z in outer + inner], d=120.6, turn=90)],
    ),
    look=dict(type="plate"),
    material="aluminium, black anodised",
    colour="#27282c",
    finish="very fine brushing along the width, satin; the outer edge is polished smooth",
    detail=[
        "The same piece at the rear and, turned round, at the front.",
        "It stands out about 0.3 mm beyond the flat plate and the case at both sides.",
        "Rounded outer edge, flat top, 45 degree slope down to a 1 mm wide foot, then a dark slit before the flat plate.",
        "Printed in light grey: maker sign and product name; leave these zones blank.",
    ],
    refs=[
        ("STRIPBIG", "rear strip close up"),
        ("REARP", "outline from the rear left corner"),
        ("SIDE", "outline from the left"),
        ("FRONT", "front strip"),
        ("ENDR", "right end of the rear strip"),
    ],
    build=["Pull the outline along the width.", "Place it at the rear, and once more turned by 180 degrees at the front."],
    unknown=["thickness of the metal"],
)
P.part(
    "top_cover",
    "Top cover: flat brushed plate",
    "plate",
    dict(
        w=W,
        d=ph(257.0, "SLOTS+TOP", "between the two dark slits", 0.4),
        h=ph(1.0, "REARP", "light edge 0.5 and the black line under it 0.45 at the left end", 0.15),
        corner_r=est(0.3, "looks sharp", 0.2),
    ),
    dims=dict(
        rear_edge_y=ph(18.5, "TOP+SLOTS", "", 0.25),
        front_edge_y=ph(275.5, "TOP+SLOTS", "", 0.25),
        shaft_hole_dia_fx=est(10.4, "covered by the black collar", 0.8),
        shaft_hole_dia_encoder=est(9.7, "filled by the black collar", 0.4),
    ),
    look=dict(type="plate"),
    material="aluminium sheet, black anodised",
    colour="#2b2b2c",
    finish="strong straight brushing along the width, satin",
    detail=[
        "All words are printed white or grey; the blue-grey bars are printed as well, their brushing shows through.",
        "The words TEMPO, BEND and CUE are left out of the bars, so the plate shows.",
    ],
    refs=[
        ("TOP", "outline, openings and print"),
        ("KEYBIG", "brushing, slot and bar enlarged"),
        ("SLOTS", "slots and slit at the front"),
        ("UTOP", "whole plate of a used unit"),
        ("REARP", "its edge at the left end"),
    ],
    build=[
        "Flat plate 120 x 257 x 1 mm.",
        "Cut the 30 key slots (17.0 x 9.05, corner radius 1.35) and 12 round holes from assembly.json.",
        "Brushed texture along x, then the print.",
    ],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(w=ph(30.6, "UNDER", "where it meets the floor", 0.3), d=ph(22.6, "UNDER", "where it meets the floor", 0.3), h=FOOT),
    dims=dict(sole_w=ph(29.6, "UNDER", "", 0.4), sole_d=ph(21.5, "UNDER", "", 0.4), sole_edge_r=ph(1.2, "UNDER+FRONT", "", 0.4)),
    profile=dict(
        what="rounded block, heights from the desk up",
        base="sole",
        c="photo",
        src="UNDER",
        tol=0.4,
        inset=[[1.1, 0], [0.7, 0.2], [0.5, 0.6], [0.4, 1.2], [0, 3.85]],
    ),
    look=dict(type="foot"),
    material="foam-like rubber",
    colour="#161617",
    finish="matt with a fine pressed texture",
    refs=[
        ("UNDER", "all four"),
        ("UNDER3", "all four, texture"),
        ("FRONT", "front left pad from the side"),
        ("SIDE", "both left pads"),
    ],
    build=["Rounded block, lower edges rounded by about 1.2 mm."],
)
P.part(
    "case_screw",
    "Case screw, black tapping screw",
    "screw",
    dict(dia=ph(4.9, "WELLS+INSIDE", "head in its well 4.7 to 5.2", 0.5), h=est(1.9, "low round head", 0.4)),
    dims=dict(length=ph(10.5, "INSIDE", "scaled by the board beside it", 1.5), thread_dia=est(2.6, "half the head", 0.4)),
    profile=dict(
        what="round head with a cross recess, shank behind it",
        c="photo",
        src="INSIDE",
        tol=0.6,
        solids=[
            dict(rz=[[0, 0], [2.45, 0], [2.45, 0.7], [1.9, 1.5], [1.0, 1.85], [0, 1.9]]),
            dict(box=[2.6, 0.7, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.6, 2], at=[0, 0, 0.9], cut=True),
            dict(cyl=[2.6, 10], at=[0, 0, -10]),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0f0f10",
    finish="black, cross recess",
    refs=[("INSIDE", "13 screws in a bowl"), ("UNDER3", "ten heads in their wells"), ("WELLS", "heads enlarged")],
    build=["Low round head with a cross recess, 5.5 mm deep in its well."],
    unknown=["thread", "size of the cross recess"],
)

# ---- knobs, encoders and their collars -----------------------------------------------------------------------------------------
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
    [0, 1.1],
    [7.25, 1.1],
    [7.4, 1.6],
    [7.4, 2.4],
    [7.15, 3.5],
    [6.55, 4.6],
    [6.05, 5.1],
    [5.9, 5.2],
    [5.85, 6.3],
    [5.45, 19.3],
    [5.25, 19.6],
    [4.1, 20.25],
    [0, 20.25],
]
POINTER = [
    [-3.0, 19.8],
    [-3.0, 20.65],
    [-3.25, 20.7],
    [-4.35, 20.7],
    [-5.35, 20.2],
    [-5.62, 19.75],
    [-5.66, 19.2],
    [-6.05, 6.3],
    [-6.1, 5.2],
    [-5.4, 5.2],
    [-5.05, 19.0],
    [-4.2, 19.7],
]
P.part(
    "fx_knob",
    "FX knob cap",
    "knob",
    dict(
        dia=ph(11.7, "SIDE+FXS", "body above the skirt", 0.2),
        skirt_dia=ph(14.8, "SIDE+FXS+TOP", "", 0.2),
        h=ph(20.7, "SIDE+REARP", "top of the white pointer above the plate; the cap itself 20.25", 0.3),
        top_dia=ph(8.2, "FXS+TOP", "flat inside the bevel", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(10.9, "SIDE+FXS", "at 19.3 mm", 0.2),
        gap_under_skirt=ph(1.1, "SIDE+KNOBBIG", "", 0.2),
        flutes=ph(12, "KNOBBIG+TOP", "counted, one under the pointer", 0),
        flute_w=ph(1.35, "KNOBBIG+TOP", "", 0.2),
        flute_depth=ph(0.3, "KNOBBIG", "", 0.15),
        pointer_w=ph(1.33, "TOP+FXS", "", 0.1),
        pointer_from_centre=ph(3.0, "TOP", "rounded inner end", 0.3),
        pointer_proud=ph(0.45, "KNOBBIG+REARP", "above the flat of the cap; 0.15 to 0.2 at the side", 0.15),
        pointer_lower_end_h=ph(5.2, "KNOBBIG", "runs down to the top of the skirt", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=FXR,
        what="turned cap with 12 flutes and a pointer rib that points to the rear at the middle position",
        base="flat top plate; the skirt starts 1.1 mm above it",
        c="photo",
        src="SIDE+FXS+REARP",
        tol=0.2,
        solids=[dict(rz=FXR)]
        + flutes(12, 1.82, 5.85 + 0.609, 0.0308, 6.3, 16)
        + [dict(pts=POINTER, d=1.33, turn=90, colour="#e9e9e6")],
    ),
    look=dict(type="knob", style="pointer fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=12),
    material="plastic with a rubber skin (double injected, says the review)",
    colour="#2b2b2c",
    finish="matt, a little rough; flat top with a very faint round dish",
    detail=[
        "White pointer: a rib 1.33 mm wide from 3 mm off the centre over the edge and down the side to the skirt.",
        "The 12 flutes start above the skirt and cut into the bevel at the top.",
        "The skirt is a separate looking band: vertical for 1.3 mm at the bottom, then sloping in.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "the gap of the printed ring allows at most 316", 10),
        detent="one click in the middle (review)",
    ),
    mount="push fit on a 6 mm black plastic D shaft of a potentiometer that stands on the board",
    maker_part=None,
    refs=[
        ("KNOBBIG", "cap enlarged"),
        ("SIDE", "side outline"),
        ("FXS", "six knobs"),
        ("KNOBS2", "from the front right, collar"),
        ("REARP", "from the rear, eight knobs"),
        ("TOP", "from above"),
    ],
    build=["Revolve the outline.", "Cut 12 flutes at 30 degree steps.", "Add the white pointer rib."],
    unknown=["bore of the cap"],
)
P.part(
    "fx_collar",
    "Black collar under the FX knob",
    "ring",
    dict(dia=ph(11.2, "REARP", "seen in the gap under the skirt", 0.5), h=ph(1.2, "REARP", "", 0.3)),
    dims=dict(opening_dia=est(10.4, "hole in the plate that it covers", 0.8), bore=est(7.0, "round the shaft bearing", 0.6)),
    profile=dict(
        what="flat ring with fine upright teeth on its rim",
        c="photo",
        src="REARP",
        tol=0.4,
        solids=[dict(rz=[[3.5, 0], [5.6, 0], [5.6, 1.05], [5.45, 1.2], [3.5, 1.2], [3.5, 0]])],
    ),
    look=dict(type="ring"),
    material="black plastic or black nut (not to be told from the photos)",
    colour="#111112",
    finish="satin",
    detail=["Fine upright teeth on the rim are seen from the rear."],
    refs=[("REARP", "gap under the first knobs"), ("KNOBS2", "gap under the knobs")],
    build=["Flat ring; fine teeth on the rim are optional."],
    unknown=["what it is made of"],
)
ENR = [
    [0, 1.1],
    [9.45, 1.1],
    [9.6, 1.6],
    [9.6, 2.5],
    [9.45, 3.1],
    [9.1, 4.0],
    [8.6, 4.6],
    [8.0, 5.1],
    [7.9, 5.15],
    [7.85, 6.3],
    [7.55, 14.35],
    [7.1, 14.7],
    [6.0, 15.0],
    [5.9, 15.0],
    [3.4, 14.2],
    [0, 14.2],
]
P.part(
    "encoder_cap",
    "Push encoder cap",
    "encoder",
    dict(
        dia=ph(15.7, "SIDE+ENC", "body above the skirt", 0.2),
        skirt_dia=ph(19.2, "SIDE+ENC+TOP", "", 0.2),
        h=ph(15.0, "SIDE+ENC", "rim of the top", 0.3),
        top_dia=ph(12.0, "BROWSE+GREEN", "flat ring round the dish", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(15.1, "SIDE+ENC", "at 14.35 mm", 0.2),
        gap_under_skirt=ph(1.1, "SIDE", "", 0.2),
        dish_floor_dia=ph(6.8, "BROWSE+GREEN", "", 0.4),
        dish_depth=ph(0.8, "ENC+BROWSE", "", 0.3),
        flutes=ph(15, "TOP+GREEN", "counted", 0),
        flute_w=ph(1.35, "ENC", "", 0.2),
        flute_depth=ph(0.4, "ENC", "", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=ENR,
        what="turned cap with 15 flutes and a dished top",
        base="flat top plate; the skirt starts 1.1 mm above it",
        c="photo",
        src="SIDE+ENC+BROWSE",
        tol=0.2,
        solids=[dict(rz=ENR)] + flutes(15, 1.54, 7.85 + 0.37, 0.0373, 6.25, 10),
    ),
    look=dict(type="encoder", style="large fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=15),
    material="plastic with a rubber skin",
    colour="#2b2b2c",
    finish="matt, no pointer",
    detail=[
        "Dished top: a cone down to a flat round floor 6.8 mm wide.",
        "15 flutes that start above the skirt.",
        "No mark on it: it turns without end.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    mount="push fit on a 6 mm brass D shaft of an encoder that stands on the board",
    refs=[
        ("ENC", "two caps close up"),
        ("SIDE", "side outline"),
        ("BROWSE", "from above"),
        ("GREEN", "tops from above"),
        ("TOP", "all four"),
    ],
    build=["Revolve the outline.", "Cut 15 flutes at 24 degree steps."],
    unknown=["detents per turn"],
)
P.part(
    "encoder_collar",
    "Black collar round the encoder shaft",
    "ring",
    dict(
        dia=ph(9.8, "REARP+INSIDE2", "9.7 in the gap under the cap, 10.0 with the cap off", 0.4),
        h=est(1.4, "just below the cap", 0.4),
    ),
    dims=dict(
        opening_dia=ph(9.8, "INSIDE2", "it fills the hole in the plate", 0.4),
        bore=ph(6.8, "INSIDE2", "dark gap round the shaft", 0.6),
    ),
    profile=dict(
        what="short tube with a rounded upper rim",
        c="photo",
        src="INSIDE2",
        tol=0.4,
        solids=[dict(rz=[[3.4, 0], [4.9, 0], [4.9, 1.0], [4.6, 1.35], [4.2, 1.4], [3.4, 1.2], [3.4, 0]])],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#111112",
    finish="satin",
    refs=[
        ("INSIDE2", "bare encoder shaft with its collar"),
        ("SHAFTS", "another unit without that cap"),
        ("REARP", "gap under the cap"),
    ],
    build=["Short tube round the shaft."],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------------
OFF, PRINT = "#bcc4c8", "#3a3b3e"


def key(id, name, light, where, refs, detail):
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(
                16.0,
                "KEYBIG+SLOTS+TRANS",
                "15.92 from 374 edge readings on all keys in 17 photos, 16.07 on the largest close-up",
                0.1,
            ),
            d=ph(8.1, "KEYBIG+SLOTS+TRANS", "8.09 from the same readings", 0.1),
            h=ph(
                1.8,
                "KEYBIG+LEFTP+SLOTS+TRANS",
                "top above the plate: 1.86 on the largest close-up, 1.83 to 1.94 on six keys seen from the side, 1.61 from readings on all keys from above",
                0.15,
            ),
            corner_r=ph(1.2, "KEYBIG+TOP", "seen from above", 0.2),
        ),
        dims=dict(
            opening_w=ph(17.0, "SLOTS+TOP", "slot in the plate", 0.15),
            opening_d=ph(9.05, "SLOTS+TOP", "slot in the plate", 0.15),
            opening_corner_r=ph(1.35, "KEYBIG+SLOTS", "", 0.2),
            top_edge_r=ph(
                0.45, "KEYBIG+SLOTS", "0.45 from the edge readings, at least 0.28 from the shading of the close-up", 0.12
            ),
            print_h=ph(2.4, "TOP+TRANS", "capital letters", 0.15),
        ),
        profile=dict(
            what="rounded cap, its walls go down through the slot into the frame underneath",
            base="flat top plate",
            c="photo",
            src="SLOTS+KEYBIG",
            tol=0.2,
            inset=[[0, -3.0], [0, 1.35], [0.034, 1.522], [0.132, 1.668], [0.278, 1.766], [0.45, 1.8]],
        ),
        look=dict(
            type="button", style="lit_full rect", light=light, hole=dict(w=17.0, d=9.05), photo_color=OFF, text_color=PRINT
        ),
        material="milky translucent plastic, one piece with its frame",
        colour=OFF,
        finish="satin; dark grey letters on top",
        light=dict(colour=light, where=where),
        detail=[
            "Off, the key is a cool light grey (about #bcc4c8); old units turn yellow (about #e4deb3).",
            "Dark gap of 0.5 mm all round.",
        ]
        + detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a soft upper edge.", "Print the word on top.", "Light it from below; the letters stay dark."],
    )


RED, BLUE = "#ff4a38", "#3048ff"
key(
    "key_fx",
    "Effects key (ON, 1, 2, 3, FX 1, FX 2)",
    RED,
    "the whole key, dim or bright",
    [
        ("KEYBIG", "same key shape enlarged"),
        ("EDGE", "ON, 1, 2, 3 keys"),
        ("LITALL", "dim and bright red keys"),
        ("TOP", "from above"),
        ("UFX", "unlit"),
    ],
    [],
)
key(
    "key_deck",
    "Loop and transport key",
    BLUE,
    "the whole key, dim or bright",
    [
        ("SLOTS", "keys and slots close up"),
        ("TRANS", "all 16 from above"),
        ("HOTC", "lit blue"),
        ("LITALL", "dim and bright blue keys"),
        ("TOP", "from above"),
    ],
    ["Small 4 in the upper right corner of both OUT keys."],
)
key(
    "key_shift",
    "SHIFT key",
    "#e8ecee",
    "never seen lit; the board carries lamps for it",
    [("BROWSE", "from above"), ("TOP", "from above"), ("LITALL", "unlit beside lit keys")],
    [],
)
key(
    "key_hotcue",
    "HOTCUE key",
    "#f4efe8",
    "the whole key: white, green in MIDI mode",
    [("KEYBIG", "enlarged, half lit"), ("GREEN", "lit green"), ("BROWSE", "unlit"), ("TOP", "from above")],
    ["Green light in MIDI mode, about #4fe06a."],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------------
usb_mouth = [[-4.2, 3.89], [4.2, 3.89], [4.2, -2.26], [2.6, -3.89], [-2.6, -3.89], [-4.2, -2.26]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(12.1, "REARU+REARP", "metal front", 0.3), hgt=ph(10.9, "REARU+REARP", "metal front", 0.3)),
    standard="usb_b_receptacle",
    dims=dict(
        behind_wall=ph(0.8, "REARP", "its front lies so far inside the opening", 0.3),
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
            dict(xy=usb_mouth, h=9, at=[0, 0, -8.88], cut=True),
            dict(box=[5.6, 3.2, 8.4], at=[0, -0.8, -8.88], colour="#ece7da"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="tinned steel shell, ivory plastic inside",
    colour="#b9b6ae",
    finish="dull metal frame round an ivory mouth; upper corners of the mouth cut at 45 degrees",
    refs=[
        ("REARU", "straight on, 10.6 px per mm"),
        ("REARP", "at an angle: how far it is sunk"),
        ("REAR", "render"),
        ("INSIDE", "its body on the board"),
    ],
    build=["Block with the mouth cut in and the tongue set back.", "Stand it 0.8 mm behind the wall."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=ph(7.7, "REARP+REARU+REAR", "", 0.3), hgt=ph(3.4, "REARP+REARU+REAR", "", 0.2)),
    standard="kensington_slot",
    dims=dict(depth_seen=est(3.0, "black inside", 1.0)),
    profile=dict(
        what="dark floor inside the opening of the rear wall",
        c="photo",
        src="REARU",
        tol=0.3,
        solids=[dict(box=[7.7, 3.4, 0.4], r=0.2, at=[0, 0, -3.4])],
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the plastic wall",
    colour="#050506",
    finish="black inside",
    refs=[("REARU", "straight on"), ("REARP", "at an angle"), ("REAR", "render")],
    build=["Cut the opening into the rear wall (lower_tub), close it 3 mm inside with a black floor."],
    unknown=["whether a metal plate lies behind it"],
)

# ---- labels underneath --------------------------------------------------------------------------------------------------------------
P.part(
    "serial_label",
    "White bar code label",
    "label",
    dict(w=ph(40.7, "UNDER", "", 0.5), d=ph(11.8, "UNDER", "", 0.5), h=est(0.1, "paper label", 0.05)),
    profile=dict(
        what="flat label",
        c="photo",
        src="UNDER",
        tol=0.5,
        solids=[dict(box=[40.7, 11.8, 0.1], r=0.8)]
        + [
            dict(
                box=[round(0.25 + 0.2 * (k * 7 % 4), 2), 4.6, 0.03], at=[round(-13.8 + 0.95 * k, 2), -1.6, 0.1], colour="#141414"
            )
            for k in range(30)
        ],
    ),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(what="bar code with a line of figures below it: every unit has its own number, use a made-up one"),
    refs=[("UNDER", "place and size"), ("LABELS", "enlarged"), ("UNDER3", "from below")],
    build=["Flat label with a bar code and a made-up number."],
    detail=["Units sold without software carry a second white label (52 x 16 mm) above it with a serial line."],
)
P.part(
    "type_label",
    "Black type label",
    "label",
    dict(w=ph(58.7, "UNDER", "", 0.5), d=ph(18.3, "UNDER", "", 0.5), h=est(0.1, "film label", 0.05)),
    look=dict(type="label"),
    material="black film label, white print",
    colour="#0d0d0e",
    finish="satin",
    printed=dict(
        read="upright with the rear edge of the unit up; places are x to the right and y down from the label's upper left corner, mm",
        brand_zone=[1.3, 2.3, 29.6, 6.8],
        words=[
            dict(text="Model: Traktor Kontrol X1", at=[1.8, 7.8, 22.0, 9.4]),
            dict(text="Controller Interface", at=[1.8, 10.8, 13.5, 12.0]),
            dict(text="Designed and engineered by", at=[1.8, 12.2, 17.5, 13.4]),
            dict(text="NATIVE INSTRUMENTS GmbH, Germany", at=[1.8, 13.6, 24.5, 14.8]),
            dict(text="Manufactured in China", at=[1.8, 15.4, 14.5, 16.6]),
            dict(text="FCC part 15 note, five lines", at=[29.9, 10.3, 57.3, 16.8]),
        ],
        signs=[
            dict(sign="CE", at=[30.8, 2.6, 38.3, 8.2]),
            dict(sign="FCC", at=[40.4, 2.6, 48.1, 8.2]),
            dict(sign="crossed out bin", at=[51.0, 1.3, 56.3, 9.3]),
        ],
    ),
    refs=[("LABELS", "enlarged, all words"), ("UNDER", "place and size"), ("UNDER3", "from below")],
    build=["Flat black label with white print; leave the maker's sign and lettering blank."],
)

# ---- inside ------------------------------------------------------------------------------------------------------------------------
BOARD_TOP = -14.8  # below the flat plate
P.part(
    "main_board",
    "Main board",
    "other",
    dict(
        w=ph(109.2, "INSIDE", "scaled by the 30 key switches", 1.2),
        d=ph(280, "INSIDE2", "rear edge at y 5.3, front edge near 285", 3),
        h=est(1.6, "usual board", 0.1),
    ),
    dims=dict(
        top_below_plate=est(14.8, "a standard USB socket stands on it whose middle lies 9.2 below the plate", 0.8),
        hole_dia=ph(3.4, "INSIDE", "holes for the case screws", 0.6),
    ),
    look=dict(type="other"),
    material="green circuit board, white print, parts on the upper side",
    colour="#1f6b3a",
    finish="satin green lacquer",
    detail=[
        "Holes for the case screws at (13.4,12.5) and (106.7,12.5) copper dots, (73.1,12.5), (18.0,73.8), (101.0,73.9), (59.5,86.0), (12.8,187.3), (105.7,186.7), (74.4,189.9), (29.4,235.3), (59.4,234.8), (89.2,235.5), (13.2,280.7), (59.7,280.5), (105.9,280.1), each +- 1 mm.",
        "Main chip 21.7 x 15.5 mm at (59.3, 43), second chip about 13 mm square at (40, 142), crystal 3.5 x 11 mm at (66.5, 26.5).",
        "Two small lamps beside every key switch.",
    ],
    refs=[("INSIDE", "rear half"), ("INSIDE2", "whole board")],
    build=["Green plate, only needed when the unit is shown open."],
    unknown=["parts on its lower side", "how it is held apart from the case screws"],
)
P.part(
    "fx_pot",
    "Potentiometer under each FX knob",
    "other",
    dict(
        w=ph(11.7, "INSIDE", "housing", 1.0),
        d=ph(14.1, "INSIDE", "housing with its row of pins", 1.0),
        h=est(28.0, "from the board to the end of the shaft inside the cap", 3),
    ),
    dims=dict(shaft_dia=est(6.0, "standard part pot_alps_rk09k", 0.1), housing_h=est(6.8, "standard part pot_alps_rk09k", 0.8)),
    standard="pot_alps_rk09k",
    profile=dict(
        what="housing, bearing and black D shaft",
        c="photo",
        src="INSIDE",
        tol=1.0,
        solids=[
            dict(box=[11.7, 12.0, 6.8], r=0.6, colour="#d8d79a"),
            dict(cyl=[9.2, 1.4], at=[0, 0, 6.8], colour="#a9abae", metal=True),
            dict(cyl=[6.0, 19.8], at=[0, 0, 8.2], colour="#151516"),
            dict(box=[6.4, 2, 8], at=[0, 2.5, 20.5], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="metal and pale yellow plastic housing, black plastic shaft",
    colour="#d8d79a",
    finish="as made",
    refs=[("INSIDE", "eight of them"), ("INSIDE2", "whole board")],
    build=["Hidden under the cap; only for an open view."],
    unknown=["maker and exact height"],
)
P.part(
    "encoder_body",
    "Push encoder on the board",
    "other",
    dict(
        w=ph(12.0, "INSIDE2", "metal housing", 1.5),
        d=ph(12.5, "INSIDE2", "metal housing", 1.5),
        h=est(26.0, "from the board to the end of the shaft inside the cap", 3),
    ),
    dims=dict(
        shaft_dia=ph(6.0, "INSIDE2", "6.2 beside the white ring", 0.4),
        flat_depth=est(1.5, "standard part encoder_alps_ec11_vertical", 0.1),
    ),
    standard="encoder_alps_ec11_vertical",
    profile=dict(
        what="housing, bearing and brass D shaft",
        c="photo",
        src="INSIDE2",
        tol=1.0,
        solids=[
            dict(box=[11.7, 12.0, 4.5], r=0.4, colour="#a9abae", metal=True),
            dict(cyl=[7.0, 7.0], at=[0, 0, 4.5], colour="#a9abae", metal=True),
            dict(cyl=[6.0, 14.5], at=[0, 0, 11.5], colour="#c9b46a", metal=True),
            dict(box=[6.4, 2, 10], at=[0, 2.5, 16.5], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="steel housing, brass shaft",
    colour="#a9abae",
    finish="bare metal",
    refs=[("INSIDE2", "bare shaft and board"), ("SHAFTS", "bare shaft on another unit")],
    build=["Hidden under the cap; only for an open view."],
)
P.part(
    "key_frame",
    "Frame under each key, one piece with the key",
    "other",
    dict(w=ph(21.0, "FRAMES", "", 0.5), d=ph(16.2, "FRAMES", "", 0.5), h=est(5.0, "side seen at an angle", 1.5)),
    dims=dict(
        room_w=ph(17.2, "FRAMES", "hollow under the key", 0.6),
        room_d=ph(9.9, "FRAMES", "", 0.6),
        behind_key=ph(7.0, "FRAMES", "from the middle of the key to the rear edge of the frame", 0.5),
        in_front_of_key=ph(9.2, "FRAMES", "to the front edge", 0.5),
        peg_hole_dia=ph(1.9, "FRAMES", "two in the front bar", 0.3),
        peg_hole_x=ph(7.85, "FRAMES", "left and right of the middle", 0.3),
        peg_hole_y=ph(6.4, "FRAMES", "in front of the middle", 0.3),
        bridge_w=ph(3.2, "FRAMES", "strip that joins it to the next frame", 0.3),
    ),
    profile=dict(
        what="flat frame; own y toward the player, the key stands on its rear part",
        c="photo",
        src="FRAMES",
        tol=0.6,
        solids=[
            dict(
                xy=rect(0, 0, 21.0, 16.2),
                holes=[rect(0, -1.1, 17.2, 9.9), disc(-7.85, 5.3, 0.95, 16), disc(7.85, 5.3, 0.95, 16)],
                h=5.0,
            )
        ],
    ),
    look=dict(type="other"),
    material="milky translucent plastic",
    colour="#d5dcdd",
    finish="satin",
    detail=[
        "The frames of a column hang together by short strips; those of the FX keys leave a ring round the screw post between key 1 and key 2.",
        "A round boss about 6 mm wide in the middle of the hollow presses the switch.",
    ],
    refs=[("FRAMES", "from below, 1000 px"), ("INSIDE", "FX keys from below"), ("INSIDE2", "all 30 from below")],
    build=["Only for an open view: frame with a hollow and two peg holes."],
    unknown=["height"],
)
P.part(
    "key_switch",
    "Tact switch under each key",
    "other",
    dict(
        w=est(6.0, "standard part tact_alps_skhh_6mm, about 6 on the photo", 0.5),
        d=est(6.0, "standard part tact_alps_skhh_6mm", 0.5),
        h=est(9.5, "it must reach the hollow of the key", 2.5),
    ),
    standard="tact_alps_skhh_6mm",
    profile=dict(
        what="housing and round stem",
        c="est",
        src="INSIDE",
        tol=2.5,
        solids=[
            dict(box=[6.0, 6.0, 3.5], r=0.2, colour="#c9cbce", metal=True),
            dict(cyl=[3.5, 6.0], at=[0, 0, 3.5], colour="#141415"),
        ],
    ),
    look=dict(type="other"),
    material="steel cover, black plastic stem",
    colour="#c9cbce",
    finish="as made",
    refs=[("INSIDE", "switches with two lamps each"), ("INSIDE2", "all 30")],
    build=["Hidden; only for an open view."],
    unknown=["maker, exact height"],
)

# ---- supplied with the unit ----------------------------------------------------------------------------------------------------------
P.part(
    "usb_cable",
    "USB cable, type A to type B, with ferrite bead",
    "cable",
    dict(dia=ph(4.6, "CABLE", "beside the plugs of known size", 0.6), h=est(1500, "usual length; not stated", 400)),
    dims=dict(
        plug_a_w=est(12.0, "USB standard, metal part", 0.1),
        plug_b_w=est(8.0, "USB standard, metal part", 0.1),
        ferrite_dia=ph(13, "CABLE", "", 2),
        ferrite_len=ph(20, "CABLE", "", 2),
    ),
    profile=dict(
        what="short piece of the cable with the plug that goes into the unit",
        c="est",
        src="CABLE",
        tol=2,
        solids=[
            dict(cyl=[4.6, 60]),
            dict(box=[11.5, 10.5, 27], r=1.5, at=[0, 0, 60]),
            dict(box=[8.0, 7.3, 11.5], r=0.6, at=[0, 0, 87], colour="#c4c6c9", metal=True),
        ],
    ),
    look=dict(type="cable"),
    material="black PVC",
    colour="#141415",
    finish="satin",
    refs=[
        ("CABLE", "whole cable with both plugs and the bead"),
        ("UNDER", "type A plug"),
        ("BOX", "in the box"),
        ("STRIPBIG", "type B plug in the unit"),
    ],
    build=["Loose accessory: left off in the normal view."],
    unknown=["length"],
)
P.part(
    "overlay_sheet",
    "Sample Deck overlay sheet",
    "panel",
    dict(
        w=ph(119.0, "SHEET2", "beside the unit, same scale", 1.5),
        d=ph(256.0, "SHEET2", "it covers the flat plate between the end strips", 2.0),
        h=est(0.5, "thin stiff sheet seen from its edge", 0.2),
    ),
    profile=dict(
        what="thin sheet with an opening for every key and knob",
        c="photo",
        src="SHEET2",
        tol=1.5,
        solids=[
            dict(
                xy=rect(0, 0, 119, 256),
                holes=[rect(x - HX, y - HY, 17.6, 9.7) for x, y in KEYS]
                + [disc(x - HX, y - HY, 9.2, 48) for x, y in KNOBS]
                + [disc(x - HX, y - HY, 11.3, 48) for x, y in ENCS],
                h=0.5,
            )
        ],
    ),
    look=dict(type="panel"),
    material="plastic sheet",
    colour="#1b1b1c",
    finish="matt black, white print, red bars and red lines",
    detail=[
        "Its print is another layout: DECK A, DECK B, SAMPLER, SAMPLE 1 to 6, CUE 1 to 6, ROLL, TAP, CENSOR; red bars, some units white frames instead."
    ],
    refs=[("SHEET2", "beside the unit"), ("SHEET", "from its edge"), ("BOX", "in the box")],
    build=["Loose accessory: left off in the normal view."],
)
P.part(
    "bag",
    "Bag that also serves as a stand",
    "other",
    dict(w=ph(152, "BAG+BAG2", "beside the unit", 6), d=ph(325, "BAG+BAG2", "", 8), h=est(62, "two halves together", 10)),
    look=dict(type="other"),
    material="black ballistic nylon over a stiff shell, felt lining",
    colour="#141415",
    finish="woven",
    detail=[
        "Two halves with a wide strap; ribbed rubber pads on the back so that the unit stands on it at mixer height.",
        "The maker's sign and the product name are printed on strap and end: leave them blank.",
    ],
    refs=[("BAG", "both halves open"), ("BAG2", "closed with the strap")],
    build=["Sold separately: left off in the normal view."],
    unknown=["exact size"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------------
P.place("lower_tub", "case.tub", HX, HY, Z(-LOW), note="z = the two cross ridges underneath")
P.place("upper_shell", "case.shell", HX, HY, Z(-SH), parent="case.tub", note="z = its lower edge along the sides")
P.place("top_cover", "case.plate", HX, HY, Z(-1.0), parent="case.shell")
P.place("end_strip", "case.strip_rear", HX, ph(9.1, "REARP", "", 0.2), Z(0.05), parent="case.shell")
P.place("end_strip", "case.strip_front", HX, ph(284.9, "TOP+FRONT", "", 0.2), Z(0.05), rot=180, parent="case.shell")
for n, (x, y) in dict(
    rear_left=(20.2, 31.8), rear_right=(99.9, 31.8), front_left=(20.2, 262.2), front_right=(99.9, 262.2)
).items():
    P.place("foot", f"foot.{n}", ph(x, "UNDER", "", 0.4), ph(y, "UNDER", "", 0.4), 0, parent="case.tub")
for i, (x, y) in enumerate(SCREWS_FLAT, 1):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER+INSIDE", "", 0.4),
        ph(y, "UNDER+INSIDE", "", 0.4),
        Z(-26.4 + 5.5 + 1.9),
        face="bottom",
        parent="case.tub",
        note="z = underside of the head, 5.5 mm deep in its well",
    )
for i, (x, y) in enumerate(SCREWS_END, 6):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER+INSIDE", "", 0.4),
        ph(y, "UNDER+INSIDE", "", 0.4),
        Z(-24.6 + 4.6 + 1.9),
        face="bottom",
        parent="case.tub",
        note="in the slope under the end",
    )
P.place(
    "case_screw",
    "screw.bottom_11",
    ph(HIDDEN_SCREW[0], "INSIDE2+FRAMES", "hole in the board and post in the upper shell", 1.0),
    ph(HIDDEN_SCREW[1], "INSIDE2+FRAMES", "", 1.0),
    Z(-26.4 + 5.5 + 1.9),
    face="bottom",
    parent="case.tub",
    note="covered by the type label",
)
P.place(
    "serial_label",
    "label.serial",
    ph(59.75, "UNDER", "", 0.5),
    ph(218.0, "UNDER", "differs by some mm from unit to unit", 3.0),
    Z(-26.4),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "type_label",
    "label.type",
    ph(58.95, "UNDER", "", 0.5),
    ph(233.85, "UNDER", "differs by some mm from unit to unit", 3.0),
    Z(-26.4),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "main_board",
    "inside.board",
    ph(59.8, "INSIDE", "", 1.0),
    ph(145.2, "INSIDE2", "", 2.0),
    Z(BOARD_TOP - 1.6),
    parent="case.tub",
)


def put(part, id, spot, group, name, src=BA, tol=0.12, **kw):
    return P.put(
        part,
        id,
        (
            ph(spot[0], src, "joint solution of render and photos", tol),
            ph(spot[1], src, "joint solution of render and photos", tol),
        ),
        group,
        name,
        **kw,
    )


def below(part, id, x, y, parent, dy=0.0, z=None):
    P.place(
        part,
        id,
        ph(x, "INSIDE+TOP", "under its control", 0.6),
        ph(y + dy, "INSIDE+TOP", "under its control", 0.6),
        Z(BOARD_TOP) if z is None else z,
        parent=parent,
    )


w = lambda r, src="TOP", tol=0.15: Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    "photo",
    tol,
    "box round the letters",
)
WHITE, DIM, FIGURE, BAR, PLATE = "#ececec", "#888a8c", "#818386", "#72838e", "#2b2b2c"
print_word = lambda text, r, color=WHITE, src="TOP", **kw: P.text(text, w(r, src), color=color, **kw)
legend = lambda text, r, on: P.text(text, w(r, "TOP"), color=PRINT, on=on)


def ring(centre, r1, r0, arcs, color=WHITE, **kw):
    x, y = centre
    P.print(
        "printed_arc",
        [x - r1, y - r1, x + r1, y + r1],
        "TOP+UTOP",
        centre=[x, y],
        r_outer=r1,
        r_inner=r0,
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        **kw,
    )


# effects: two columns of knobs and keys
FXK = {
    "fx1": [
        ("on", [16.94, 30.28, 20.39, 32.78], "ON"),
        ("key_1", [18.11, 57.38, 18.98, 59.94], "1"),
        ("key_2", [17.85, 84.48, 19.22, 87.06], "2"),
        ("key_3", [17.89, 111.65, 19.21, 114.18], "3"),
    ],
    "fx2": [
        ("on", [99.74, 30.6, 103.28, 33.09], "ON"),
        ("key_1", [101.09, 57.58, 101.92, 60.1], "1"),
        ("key_2", [100.74, 84.64, 102.11, 87.22], "2"),
        ("key_3", [100.75, 111.61, 102.07, 114.21], "3"),
    ],
}
SECOND = dict(on="▶", key_1="DELAY", key_2="REVERB", key_3="FILTER")
KN = dict(dry_wet="DRY/WET", knob_1="1", knob_2="2", knob_3="3")
for u, (fx, cx, kx) in enumerate((("fx1", COL[0], 41.5), ("fx2", COL[4], 78.63))):
    for (k, box, cap), y in zip(FXK[fx], (31.4, 58.62, 85.81, 112.96)):
        name = {"on": "effect on or off", "key_1": "effect key 1", "key_2": "effect key 2", "key_3": "effect key 3"}[k]
        put(
            "key_fx", f"{fx}.{k}", (cx, y), fx, f"FX {u + 1}: {name}", cap_text=cap, sublabel=SECOND[k], group_label=f"FX {u + 1}"
        )
        legend(cap, box, f"{fx}.{k}")
        below("key_switch", f"inside.switch_{fx}_{k}", cx, y, "inside.board")
        below("key_frame", f"inside.frame_{fx}_{k}", cx, y, f"{fx}.{k}", 1.1, Z(-8.0))
    for (k, cap), y in zip(KN.items(), (31.61, 58.75, 85.77, 112.94)):
        put(
            "fx_knob",
            f"{fx}.{k}",
            (kx, y),
            fx,
            f"FX {u + 1}: " + ("dry / wet" if k == "dry_wet" else f"effect knob {cap}"),
            sublabel=cap,
        )
        P.place("fx_collar", f"{fx}.{k}_collar", ph(kx, BA, "", 0.2), ph(y, BA, "", 0.2), H, parent="case.plate")
        below("fx_pot", f"inside.pot_{fx}_{k}", kx, y, "inside.board")
        ring((kx, y), 8.99, 8.10, [(3.1, 157.8), (202.2, 357.1)])
# browse and loop encoders, SHIFT and HOTCUE
for id, spot, group, name, side, sub in (
    ("browse_left.encoder", ENCS[0], "browse_left", "Browse and load, left deck", ["BROWSE", "LOAD", "SEEK", "VIEW"], None),
    ("browse_right.encoder", ENCS[1], "browse_right", "Browse and load, right deck", ["BROWSE", "LOAD", "SEEK", "VIEW"], None),
    ("loop_left.encoder", ENCS[2], "loop_left", "Loop size and loop on, left deck", ["SIZE", "LOOP", "MOVE", "ACT"], None),
    ("loop_right.encoder", ENCS[3], "loop_right", "Loop size and loop on, right deck", ["SIZE", "LOOP", "MOVE", "ACT"], None),
):
    put("encoder_cap", id, spot, group, name, side_labels=side)
    P.place(
        "encoder_collar",
        id.replace("encoder", "collar"),
        ph(spot[0], BA, "", 0.2),
        ph(spot[1], BA, "", 0.2),
        H,
        parent="case.plate",
    )
    below("encoder_body", "inside." + id.replace(".encoder", "_encoder"), spot[0], spot[1], "inside.board")
    ring(spot, 11.10, 10.21, [(0, 360)])
put("key_shift", "decks.shift", (60.0, 142.2), "decks", "Shift", cap_text="SHIFT", group_label="DECKS")
put(
    "key_hotcue", "decks.hotcue", (60.0, 187.5), "decks", "Hotcue mode; with SHIFT: MIDI mode", cap_text="HOTCUE", sublabel="MIDI"
)
legend("SHIFT", [56.35, 140.94, 63.56, 143.33], "decks.shift")
legend("HOTCUE", [55.02, 186.2, 64.94, 188.62], "decks.hotcue")
for k, y in (("shift", 142.2), ("hotcue", 187.5)):
    below("key_switch", f"inside.switch_{k}", 60.0, y, "inside.board")
    below("key_frame", f"inside.frame_{k}", 60.0, y, f"decks.{k}", 1.1, Z(-8.0))
# both decks: assign keys, loop keys, transport keys
RED_ROW = {
    ("deck_left", 0): ("FX 1", "MASTER", [16.11, 160.9, 20.77, 163.33]),
    ("deck_left", 1): ("FX 2", "SNAP", [39.0, 161.14, 44.1, 163.62]),
    ("deck_right", 0): ("FX 1", "MASTER", [76.09, 161.16, 80.73, 163.59]),
    ("deck_right", 1): ("FX 2", "QUANT", [98.89, 160.88, 104.0, 163.33]),
}
for (deck, i), (cap, sub, box) in RED_ROW.items():
    x, id = COL[(0, 1, 3, 4)[(deck == "deck_right") * 2 + i]], f"{deck}.fx_{i + 1}"
    put("key_fx", id, (x, 162.3), deck, f"Send this deck to {cap}", cap_text=cap, sublabel=sub)
    legend(cap, box, id)
    below("key_switch", f"inside.switch_{deck}_fx_{i + 1}", x, 162.3, "inside.board")
    below("key_frame", f"inside.frame_{deck}_fx_{i + 1}", x, 162.3, id, 1.1, Z(-8.0))
BLUE_KEYS = [
    ("loop_in", 207.6, 0, "IN", "Loop in"),
    ("loop_out", 207.6, 1, "OUT", "Loop out"),
    ("beat_back", 225.8, 0, "◀ BEAT", "Jump back by a beat"),
    ("beat_forward", 225.8, 1, "BEAT ▶", "Jump forward by a beat"),
    ("cue", 243.87, 0, "CUE|REL", "Cue; with SHIFT: relative timecode mode"),
    ("cup", 243.87, 1, "CUP|ABS", "Cue and play; with SHIFT: absolute timecode mode"),
    ("play", 261.85, 0, "PLAY", "Play and pause"),
    ("sync", 261.85, 1, "SYNC", "Sync"),
]
SUBS = dict(
    loop_in="− TEMPO",
    loop_out="TEMPO +",
    beat_back="◀ BEND",
    beat_forward="BEND ▶",
    cue="◀ CUE",
    cup="CUE ▶",
    play="KEY",
    sync="TAP",
)
NUMBER = dict(loop_in="1", beat_back="2", cue="3", play="4", loop_out="5", beat_forward="6", cup="7", sync="8")
for u, deck in enumerate(("deck_left", "deck_right")):
    for k, y, i, cap, name in BLUE_KEYS:
        x = COL[(0, 1, 3, 4)[2 * u + i]]
        put(
            "key_deck",
            f"{deck}.{k}",
            (x, y),
            deck,
            name,
            cap_text=cap.replace("|", " | "),
            sublabel=SUBS[k],
            side_label=NUMBER[k],
        )
        below("key_switch", f"inside.switch_{deck}_{k}", x, y, "inside.board")
        below("key_frame", f"inside.frame_{deck}_{k}", x, y, f"{deck}.{k}", 1.1, Z(-8.0))
LEG = {
    "deck_left.loop_in": [("IN", [16.85, 206.46, 19.15, 208.88])],
    "deck_right.loop_in": [("IN", [77.33, 206.56, 79.62, 208.98])],
    "deck_left.loop_out": [("OUT", [38.75, 206.4, 43.53, 208.88]), ("4", [46.92, 204.62, 47.99, 206.5])],
    "deck_right.loop_out": [("OUT", [99.06, 206.58, 103.88, 209.03]), ("4", [107.3, 204.75, 108.4, 206.64])],
    "deck_left.beat_back": [("◀", [13.7, 224.66, 15.65, 226.86]), ("BEAT", [16.4, 224.53, 22.48, 226.97])],
    "deck_right.beat_back": [("◀", [74.25, 224.68, 76.17, 226.88]), ("BEAT", [76.92, 224.55, 83.0, 226.97])],
    "deck_left.beat_forward": [("BEAT", [36.79, 224.5, 42.91, 226.95]), ("▶", [43.69, 224.62, 45.56, 226.75])],
    "deck_right.beat_forward": [("BEAT", [97.34, 224.57, 103.44, 227.04]), ("▶", [104.23, 224.75, 106.08, 226.84])],
    "deck_left.cue": [
        ("CUE", [12.29, 242.62, 17.14, 245.08]),
        ("|", [18.06, 242.28, 18.31, 245.43]),
        ("REL", [19.29, 242.62, 23.89, 245.05]),
    ],
    "deck_right.cue": [
        ("CUE", [72.75, 242.68, 77.52, 245.15]),
        ("|", [78.55, 242.28, 78.72, 245.55]),
        ("REL", [79.77, 242.72, 84.35, 245.15]),
    ],
    "deck_left.cup": [
        ("CUP", [35.25, 242.62, 40.27, 245.11]),
        ("|", [41.2, 242.2, 41.38, 245.55]),
        ("ABS", [42.29, 242.62, 47.19, 245.1]),
    ],
    "deck_right.cup": [
        ("CUP", [95.71, 242.68, 100.76, 245.15]),
        ("|", [101.63, 242.3, 101.86, 245.55]),
        ("ABS", [102.71, 242.75, 107.61, 245.2]),
    ],
    "deck_left.play": [("PLAY", [14.85, 260.77, 20.95, 263.19])],
    "deck_right.play": [("PLAY", [75.45, 260.8, 81.58, 263.25])],
    "deck_left.sync": [("SYNC", [37.8, 260.65, 44.35, 263.14])],
    "deck_right.sync": [("SYNC", [98.28, 260.8, 104.88, 263.29])],
}
for id, rows in LEG.items():
    for text, r in rows:
        if text == "|":
            P.print(
                "printed_line",
                r,
                "TOP",
                points=[[(r[0] + r[2]) / 2, r[1]], [(r[0] + r[2]) / 2, r[3]]],
                line_mm=0.2,
                color=PRINT,
                on=id,
            )
        else:
            legend(text, r, id)
P.put(
    "usb_b",
    "rear.usb",
    (ph(60.1, "REARP+REAR", "", 0.3), ph(20.8, "REARP+REAR", "9.2 below the flat plate", 0.4)),
    "rear",
    "USB",
    face="rear",
    face_y=1.0,
    label="USB",
)
P.put(
    "lock_slot",
    "rear.lock",
    (ph(18.4, "REARP+REAR", "", 0.3), ph(20.1, "REARP+REAR", "9.9 below the flat plate", 0.4)),
    "rear",
    "Lock slot",
    face="rear",
    face_y=0.4,
)
P.place("usb_cable", "loose.usb_cable", -60, 60, 0, shown=False, note="supplied with the unit")
P.place(
    "overlay_sheet",
    "loose.overlay_sheet",
    -140,
    HY,
    0,
    shown=False,
    note="supplied with the unit; lies on the flat plate when the sample layout is used",
)
P.place("bag", "loose.bag", 240, HY, 0, shown=False, note="sold separately, or in a set")

# ---- 5. printing on the flat plate ---------------------------------------------------------------------------------------------------------
print_word("FX 1", [15.96, 22.57, 20.93, 25.32]), print_word("EFFECTS", [54.56, 22.55, 65.84, 25.25]), print_word(
    "FX 2", [99.17, 22.52, 104.55, 25.29]
)
print_word("DRY/WET", [35.35, 42.4, 47.71, 45.2]), print_word("DRY/WET", [72.53, 42.39, 84.9, 45.16])
for t, a, b in (
    ("1", [41.08, 69.61, 42.07, 72.32], [78.25, 69.59, 79.26, 72.31]),
    ("2", [40.8, 96.76, 42.34, 99.52], [77.93, 96.73, 79.52, 99.5]),
    ("3", [40.76, 123.84, 42.28, 126.64], [77.94, 123.82, 79.46, 126.58]),
):
    print_word(t, a), print_word(t, b)
print_word("DECKS", [56.07, 131.75, 64.27, 134.47])
for t, a, b, c in (
    ("BROWSE", [36.6, 138.13, 45.6, 140.41], [74.71, 138.12, 83.71, 140.39], WHITE),
    ("LOAD", [36.6, 141.49, 41.98, 143.71], [78.39, 141.47, 83.75, 143.69], WHITE),
    ("SEEK", [36.63, 144.65, 41.94, 146.93], [78.32, 144.7, 83.64, 146.91], DIM),
    ("VIEW", [36.63, 148.01, 42.14, 150.27], [78.23, 147.98, 83.72, 150.21], DIM),
    ("MOVE", [10.2, 176.56, 16.03, 178.83], [104.04, 176.49, 109.95, 178.73], DIM),
    ("ACT", [10.24, 179.82, 14.25, 182.04], [105.85, 179.76, 109.93, 182.01], DIM),
    ("SIZE", [10.22, 193.07, 14.97, 195.35], [105.17, 193.08, 109.89, 195.33], WHITE),
    ("LOOP", [10.19, 196.35, 15.77, 198.61], [104.38, 196.37, 109.95, 198.6], WHITE),
):
    print_word(t, a, c, "TOP+BROWSE"), print_word(t, b, c, "TOP+BROWSE")
for t, a, b in (
    ("1", [7.69, 203.71, 8.71, 206.38], [67.92, 203.65, 68.91, 206.34]),
    ("2", [7.37, 221.74, 8.98, 224.48], [67.63, 221.7, 69.16, 224.44]),
    ("3", [7.38, 239.79, 8.89, 242.55], [67.61, 239.73, 69.12, 242.53]),
    ("4", [7.3, 258.0, 8.99, 260.64], [67.57, 257.97, 69.17, 260.64]),
    ("5", [30.47, 203.63, 31.95, 206.37], [90.67, 203.63, 92.2, 206.36]),
    ("6", [30.45, 221.72, 31.96, 224.47], [90.69, 221.7, 92.22, 224.43]),
    ("7", [30.48, 239.86, 31.87, 242.52], [90.78, 239.81, 92.19, 242.51]),
    ("8", [30.48, 257.93, 31.95, 260.64], [90.67, 257.88, 92.21, 260.61]),
):
    print_word(t, a, FIGURE), print_word(t, b, FIGURE)
# small rings: open = turn, with a dot = push
SIGNS = [
    ((34.59, 139.11), 0, WHITE),
    ((85.5, 139.11), 0, WHITE),
    ((34.59, 142.38), 1, WHITE),
    ((85.5, 142.37), 1, WHITE),
    ((34.47, 145.68), 0, DIM),
    ((85.27, 145.7), 0, DIM),
    ((34.41, 148.91), 1, DIM),
    ((85.37, 148.95), 1, DIM),
    ((17.93, 177.47), 0, DIM),
    ((102.11, 177.49), 0, DIM),
    ((16.18, 180.75), 1, DIM),
    ((103.81, 180.7), 1, DIM),
    ((16.98, 194.05), 0, WHITE),
    ((103.48, 194.04), 0, WHITE),
    ((17.8, 197.33), 1, WHITE),
    ((102.68, 197.33), 1, WHITE),
]
for spot, dot, c in SIGNS:
    ring(spot, 1.15, 0.8, [(0, 360)], c)
    if dot:
        P.print(
            "printed_dots",
            [spot[0] - 0.43, spot[1] - 0.43, spot[0] + 0.43, spot[1] + 0.43],
            "TOP+BROWSE",
            points=[list(spot)],
            dot_mm=0.86,
            color=c,
        )
# bars of the second functions: blue-grey ink
bar = lambda x0, x1, y0: P.print("printed_fill", [x0, y0, x1, y0 + 3.69], "TOP+UTOP+TRANS", color=BAR, corner_r=0.3)
C = [
    (10.19, 26.34),
    (33.25, 49.4),
    (51.86, 67.97),
    (70.45, 86.55),
    (93.53, 109.65),
]  # medians over up to ten photos, spread 0.03 to 0.15
for y in (37.33, 64.49, 91.68, 118.77):
    bar(*C[0], y), bar(*C[4], y)
for y in (168.0, 267.73):
    for c in (0, 1, 3, 4):
        bar(*C[c], y)
bar(*C[2], 193.15)
for y in (213.34, 231.52, 249.62):
    bar(10.1, 49.41, y), bar(70.46, 109.65, y)
for t, r in (
    ("▶", [17.57, 38.15, 19.6, 40.38]),
    ("▶", [100.92, 38.2, 102.97, 40.38]),
    ("DELAY", [14.48, 64.94, 22.4, 67.61]),
    ("DELAY", [97.9, 64.92, 105.76, 67.54]),
    ("REVERB", [13.28, 92.05, 23.61, 94.74]),
    ("REVERB", [96.64, 92.08, 106.91, 94.71]),
    ("FILTER", [14.06, 119.22, 22.8, 121.85]),
    ("FILTER", [97.42, 119.21, 106.12, 121.83]),
    ("MASTER", [13.33, 168.51, 23.57, 171.15]),
    ("SNAP", [38.24, 168.48, 45.18, 171.12]),
    ("MASTER", [73.63, 168.49, 83.88, 171.07]),
    ("QUANT", [97.59, 168.47, 106.23, 171.23]),
    ("MIDI", [57.19, 193.66, 63.04, 196.25]),
    ("−", [17.49, 214.91, 19.3, 215.4]),
    ("+", [40.65, 214.24, 42.45, 216.02]),
    ("−", [77.85, 214.82, 79.67, 215.38]),
    ("+", [100.92, 214.22, 102.7, 216.0]),
    ("KEY", [16.14, 268.25, 20.97, 270.83]),
    ("TAP", [39.27, 268.28, 44.13, 270.87]),
    ("KEY", [76.42, 268.26, 81.25, 270.81]),
    ("TAP", [99.61, 268.23, 104.39, 270.74]),
    ("◀", [17.03, 232.2, 19.15, 234.45]),
    ("▶", [40.92, 232.14, 42.96, 234.46]),
    ("◀", [77.4, 232.11, 79.44, 234.38]),
    ("▶", [101.12, 232.07, 103.23, 234.42]),
    ("◀", [17.99, 250.29, 20.08, 252.55]),
    ("▶", [40.54, 250.3, 42.59, 252.59]),
    ("◀", [78.26, 250.28, 80.31, 252.53]),
    ("▶", [100.75, 250.28, 102.83, 252.55]),
):
    print_word(t, r, WHITE, "TOP+TRANS")
for r in (
    [19.5, 232.05, 20.0, 234.57],
    [40.09, 232.04, 40.58, 234.55],
    [79.75, 232.0, 80.28, 234.49],
    [100.28, 232.02, 100.83, 234.52],
    [17.06, 250.19, 17.55, 252.69],
    [77.26, 250.16, 77.76, 252.62],
):
    P.print(
        "printed_line",
        r,
        "TOP+TRANS",
        points=[[(r[0] + r[2]) / 2, r[1]], [(r[0] + r[2]) / 2, r[3]]],
        line_mm=round(r[2] - r[0], 2),
        color=WHITE,
    )
for t, r in (
    ("TEMPO", [25.37, 213.87, 34.2, 216.42]),
    ("TEMPO", [85.72, 213.85, 94.49, 216.39]),
    ("BEND", [26.45, 232.13, 33.18, 234.58]),
    ("BEND", [86.7, 232.11, 93.41, 234.56]),
    ("CUE", [27.36, 250.25, 32.28, 252.74]),
    ("CUE", [87.57, 250.23, 92.47, 252.7]),
):
    print_word(t, r, PLATE, "TOP+TRANS", note="left out of the bar: the plate shows")
# end strips and rear wall: only blank zones for sign, name and logo
P.brand([4.9, 4.2, 59.2, 11.2], "TOP+STRIPBIG", "round sign and product line name, light grey", level=3.2)
P.brand([106.0, 4.8, 115.8, 11.6], "TOP+STRIPBIG", "maker logo, light grey", level=3.2)
P.brand([7.0, 283.0, 49.0, 289.2], "TOP+FRONT", "model name in thin capitals, cooler grey (about #abb4bd)", level=3.2)
P.brand([92.0, Z(-17.6), 114.0, Z(-1.6)], "REARP", "maker logo, light grey", face="rear")
P.text("USB", w([57.75, Z(-18.85), 62.55, Z(-16.7)], "REARP", 0.3), face="rear", color="#b9bcbe")
P.print(
    "printed_fill",
    [16.8, Z(-17.0), 19.45, Z(-14.95)],
    "REARP",
    face="rear",
    color="#b9bcbe",
    corner_r=0.25,
    note="padlock sign, body; the letter in it belongs to the maker of the lock: left out",
)
P.print(
    "printed_path",
    [17.3, Z(-15.1), 18.95, Z(-13.35)],
    "REARP",
    face="rear",
    points=[
        [17.5, Z(-15.0)],
        [17.5, Z(-14.2)],
        [17.75, Z(-13.72)],
        [18.12, Z(-13.55)],
        [18.5, Z(-13.72)],
        [18.75, Z(-14.2)],
        [18.75, Z(-15.0)],
    ],
    line_mm=0.4,
    color="#b9bcbe",
    note="padlock sign, shackle",
)

# ---- 6. proof and words -----------------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLATU", "work/flat.json", note="the layout laid over a photo of another unit from straight above")
for src, name in (
    ("ANGLE", "angle"),
    ("LIT", "lit"),
    ("UTOP", "e2-top"),
    ("UTOP2", "e1-top"),
    ("SIDE", "side"),
    ("BROWSE", "browse"),
    ("TRANS", "transport"),
    ("FXS", "fx"),
    ("ENC", "encoder"),
    ("HOTC", "hotcue"),
    ("SLOTS", "timecode"),
    ("EDGE", "leftedge"),
    ("UFX", "e2-fx"),
    ("FRONT", "front"),
):
    P.camera_file(
        src, f"work/cam-{name}.json", note="solved on printed marks, key and knob outlines; a fifth of them kept out as the test"
    )
P.gaps = [
    "No drawing with sizes was found: the maker's manuals hold renders only. All sizes are read from the renders and photos, scaled by the width of 120 mm.",
    "Published sizes were found at a seller and in a review only (120 x 294 x 52 and 290 x 120 x 52), not on the maker's own pages; measured: 120 (120.6 over the end strips) x 294.05 x 51.0 with the pointer ribs.",
    "The real units differ a little: prints on the end strips sit up to 0.5 mm apart, labels underneath up to 3 mm.",
    "Not seen in any picture: thickness of the end strips and the walls, parts on the lower side of the board, bore of the caps, switch and shaft heights (estimates, all hidden).",
    "Single spare pieces of this unit are not on sale at the parts shops of the kit: looked for in the spare part list, not found.",
    "Links that turn our tool away are kept in images.json (eBay and Reverb pages); a gallery of 14 review photos has lost three files.",
]
P.brief = dict(
    summary="Narrow black two-deck controller, 120 x 294 mm: brushed aluminium top between two raised end strips, eight tall fluted knobs with white pointers, four bigger push encoders, thirty milky keys that light red, blue and white.",
    start_from="This is the first of its family; the F1, X1 MK2 and Z1 packets share the look of the case, compare their notes before copying.",
    new_shapes=[
        "raised end strip with a 45 degree slope",
        "tub with sunk side channels and sloped underside at both ends",
        "fluted cap with skirt and white pointer rib",
        "dished push encoder cap with skirt",
    ],
)
P.play = [
    "FX 1 / FX 2: ON switches the effect unit, 1 to 3 its keys, the knobs set dry/wet and three values.",
    "BROWSE / LOAD: turn to browse, push to load; with SHIFT: SEEK and VIEW.",
    "SIZE / LOOP: turn for the loop size, push for the loop; with SHIFT: MOVE and ACT.",
    "FX 1, FX 2 beside SHIFT send a deck to an effect unit; with SHIFT: MASTER, SNAP, QUANT.",
    "HOTCUE turns the eight blue keys of each deck into hotcue keys 1 to 8 (white light); with SHIFT it switches to MIDI mode (green light).",
    "IN, OUT, BEAT, CUE, CUP, PLAY, SYNC work the deck; the bars below name what SHIFT makes of them.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
