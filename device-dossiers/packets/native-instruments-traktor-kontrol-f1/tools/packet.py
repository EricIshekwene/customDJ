"""Traktor Kontrol F1 (2012) packet. Run:  python3 tools/packet.py   (from the packet folder; needs the private raw folder, see sources.json)

How it was measured: six review photos of one unit were solved together, so that one set of places fits all of them to 0.02 to 0.1 mm on the
plate. Heights come from the same solution, the outline of the ends from a second review (side and rear photos), the underside from four photos
of used units laid flat, the lights from photos in the dark. Scale: one scale fits 120 x 294 mm in both directions.
In this file y is counted from the rear edge, Z(..) turns a height counted from the flat top plate into millimetres above the desk.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-f1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
MAN = "manual/traktor_kontrol_f1_manual_english.pdf"
P.source("MAN19", MAN, page=19, title="Manual p.19: top panel with its three areas (maker's render)")
P.source("MAN20", MAN, page=20, title="Manual p.20: browsing and mode keys, display, encoder (maker's render)")
P.source("MAN22", MAN, page=22, title="Manual p.22: volume fader and SHIFT key (maker's render)")
P.source("MAN23", MAN, page=23, title="Manual p.23: filter knob, display and encoder (maker's render)")
P.source("MAN24", MAN, page=24, title="Manual p.24: pad matrix and what its colours mean (maker's render)")
P.source(
    "EDITOR",
    "manual/Controller_Editor_Manual_English_2017_01.pdf",
    page=164,
    title="Controller Editor manual, F1 chapter: names of all controls",
)
P.source("SETUP", "manual/traktor_kontrol_f1_setup_guide_english.pdf", page=1, title="Setup guide: cover render and first steps")
B = "bonedo_"
P.source(
    "MIX",
    B + "Mixer-Sektion_Traktor_Kontrol_F1_22.jpg",
    title="Review photo, rear half straight from above, about 2,800 px",
    tag="photo",
    tol=0.1,
)
P.source(
    "GLOB",
    B + "Global-Sektion_Traktor_Kontrol_F1_21.jpg",
    title="Review photo, faders, keys and display straight from above",
    tag="photo",
    tol=0.1,
)
P.source(
    "PADS", B + "Pad-Sektion_Traktor_Kontrol_F1_20.jpg", title="Review photo, pads straight from above", tag="photo", tol=0.1
)
P.source(
    "TEASER", B + "Teaser_Traktor_Kontrol_F1_10.jpg", title="Review photo, whole unit from the front left", tag="photo", tol=0.15
)
P.source(
    "BEHIND",
    B + "Schraeghinten_Traktor_Kontrol_F1_11.jpg",
    title="Review photo, whole unit from the rear right",
    tag="photo",
    tol=0.15,
)
P.source(
    "LAST", B + "Last_Traktor_Kontrol_F1_12.jpg", title="Review photo, whole unit from the front right", tag="photo", tol=0.15
)
P.source("BOX", B + "Lieferumfang2_Traktor_Kontrol_F1_08.jpg", title="Review photo, everything that is in the box")
P.source(
    "SHEET1",
    B + "Overlay_1_Traktor_Kontrol_F1_18.jpg",
    title="Review photo, first overlay sheet on the unit, straight from above",
)
P.source(
    "SHEET2",
    B + "Overlay_2_Traktor_Kontrol_F1_19.jpg",
    title="Review photo, second overlay sheet on the unit, straight from above",
)
P.source(
    "SHEET3",
    B + "Overlay_3_Traktor_Kontrol_F1_17.jpg",
    title="Review photo, third overlay sheet on the unit, straight from above",
)
P.source("LAYING", B + "Overlaying_Traktor_Kontrol_F1_15.jpg", title="Review photo, a sheet is laid on the unit")
P.source("SIDE", "djworx_kontrol_f2_side.jpg", title="Second review, left end at desk level", tag="photo", tol=0.3)
P.source("REAR", "djworx_kontrol_f2_back.jpg", title="Second review, rear wall at desk level", tag="photo", tol=0.2)
P.source("CORNER", "djworx_kontrol_f2_11.jpg", title="Second review, right rear corner enlarged", tag="photo", tol=0.1)
P.source("FRONTC", "djworx_kontrol_f2_16.jpg", title="Second review, front corner enlarged")
P.source("DJTOP", "djworx_kontrol_f2_1.jpg", title="Second review, whole unit from above")
P.source("DARK", "djworx_kontrol_f2_14.jpg", title="Second review, unit lit in the dark")
P.source("DARK2", "djworx_kontrol_f2_12.jpg", title="Second review, lit pads")
P.source("UPTOP", "djtechtools_f1-topsection.jpg", title="Third review, knobs and faders from above")
P.source("UPMID", "djtechtools_f1-middlesection.jpg", title="Third review, keys lit, display reads P1")
P.source("UPPAD", "djtechtools_f1-pad-section.jpg", title="Third review, lit pads from above")
P.source("CDMD", "cdm_NI_Traktor_Kontrol_F1_Detail.jpg", title="Maker's photo, keys, pads and display lit, close up")
P.source(
    "USERTOP",
    "audiofanzine_native-instruments-traktor-kontrol-f1-6652255.jpg",
    title="Owner's photo, whole panel from above, 3,629 px high",
)
P.source(
    "USERLIT",
    "audiofanzine_native-instruments-traktor-kontrol-f1-6767942.jpg",
    title="Owner's photo, lit unit from the front, 3,520 px high",
    tag="photo",
    tol=0.1,
)
P.source(
    "USERRED",
    "audiofanzine_native-instruments-traktor-kontrol-f1-6767947.jpg",
    title="Owner's photo, all pads red, stop keys unlit",
)
P.source(
    "USERCOV", "audiofanzine_native-instruments-traktor-kontrol-f1-6767948.jpg", title="Owner's photo, unit with its clear cover"
)
P.source(
    "UNDER1",
    "marktplaats_608a471e-f65f-4e86-8ef5-53cecf1720f7.jpg",
    title="Used unit photo, whole underside",
    tag="photo",
    tol=0.4,
)
P.source(
    "UNDER2",
    "kleinanzeigen_ca78cd6a-1a25-466f-b726-0774a67ef66f.jpg",
    title="Second used unit photo, whole underside",
    tag="photo",
    tol=0.4,
)
P.source(
    "UNDER3",
    "marktplaats_0b57293f-6fbf-4563-91a0-3d7034e79dd4.jpg",
    title="Third used unit photo, whole underside",
    tag="photo",
    tol=0.4,
)
P.source(
    "UNDER4",
    "kleinanzeigen_2499da71-f953-48d3-a6ad-fad16c029ce8.jpg",
    title="Fourth used unit photo, underside at an angle",
    tag="photo",
    tol=0.5,
)
P.source(
    "LABELS",
    "marktplaats_fec5e163-063e-4cc6-96eb-cfb6b4ed0087.jpg",
    title="First used unit once more, labels underneath enlarged",
    tag="photo",
    tol=0.15,
)
P.source("ENDR", "kleinanzeigen_ac063f61-ce6b-45a4-83d2-f53f273d31c3.jpg", title="Used unit photo, right end")
P.source("ENDL", "kleinanzeigen_0ed6df84-2689-4529-96c2-0bf6bdd7c2fd.jpg", title="Used unit photo, left end")
P.source("REARU", "kleinanzeigen_194c9f7c-79a3-42ee-8f65-755b051bd502.jpg", title="Used unit photo, rear wall")
P.source(
    "LITA",
    "kleinanzeigen_b941cfeb-9119-4619-a7de-04e1ed7071cd.jpg",
    title="Used unit photo, lit, from above, display reads P1",
    tag="photo",
    tol=0.15,
)
P.source(
    "LITB",
    "kleinanzeigen_7d40b64b-6b98-4e9c-938b-dc67799cea37.jpg",
    title="Used unit photo, pads show the whole colour palette, all mode keys bright",
    tag="photo",
    tol=0.15,
)
P.source(
    "LITC",
    "kleinanzeigen_87047179-392a-47ee-bd33-126636426297.jpg",
    title="Used unit photo, lit, from the front, display reads P1",
    tag="photo",
    tol=0.15,
)
P.source("CABLE", "marktplaats_8a8d4483-4283-4525-a3a1-b147ac2cada2.jpg", title="Used unit photo, USB cables")
P.source("BAG", "kleinanzeigen_0ff371e7-52ee-424b-ae04-a84ed62df287.jpg", title="Used unit photo, bag closed")
P.source("BAG2", "kleinanzeigen_39edc2ab-2693-4739-89bb-0673b8f9f8c1.jpg", title="Used unit photo, bag open")
P.source("STAND", "kleinanzeigen_5e7aea2e-9e9a-44e8-8965-369ba1629a68.jpg", title="Used unit photo, unit with skin and stand")
P.source("STAND2", "yimg_i-img1200x800-17936123006465z9vcsp35.jpg", title="Seller's photo, stand and underside")
P.source(
    "BONTXT",
    url="https://www.bonedo.de/artikel/einzelansicht/native-instruments-kontrol-f1.html",
    title="Review text: 294 x 120 mm, nearly the same case as the X1, 40 g heavier",
    kind="page",
)
P.source(
    "SHOP",
    url="https://www.sweelee.com.sg/products/native-instruments-traktor-kontrol-f1-dj-controller",
    title="Shop page: 120 x 52 x 294 mm, 730 g",
    kind="page",
)
P.source(
    "SHOP2",
    url="https://www.long-mcquade.com/19152/Pro-Audio-Recording/DJ/Native-Instruments/Kontrol-F1-DJ-Controller.htm",
    title="Second shop page: 120 x 52 x 294 mm, 730 g, USB 2.0, bus power",
    kind="page",
)
P.source(
    "X1IN",
    url="https://djtechtools.com/2013/10/03/diy-how-to-add-colored-buttons-to-traktor-kontrol-x1/",
    title="Repair article of the sister unit X1 (first version) in the same case: how it is opened and what is inside",
    kind="page",
)

ph = lambda v, src, how, tol: photo(v, src, how, tol)
BA = "MIX+GLOB+PADS"  # the joint solution of the six review photos
BO = "TEASER+BEHIND+LAST"  # the three oblique photos of that solution: heights

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W, D = tp(120.0, "SHOP+SHOP2", "stated by two shops with the maker's data sheet", 0.2), tp(
    294.0, "SHOP+SHOP2", "stated by two shops and the review", 0.2
)
H = ph(30.3, "SIDE+REAR", "desk to the flat top plate: side photo 30.5, rear photo 30.1, underside photos 29.8", 0.4)
FOOT = ph(3.9, "SIDE+UNDER1", "sole of the pads below the floor they are glued to", 0.5)
LIP = ph(
    2.8, "CORNER+TEASER+BEHIND", "flat of the raised end strips above the flat top plate: 2.74 to 2.91 by the print on it", 0.1
)
Z = lambda t: round(float(H) + t, 2)  # height above the desk of a point t mm above the flat top plate
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol F1",
    maker="Native Instruments GmbH, Berlin; made in China (type label)",
    category="pad controller for remix decks",
    list_category="pad-controller",
    decks=1,
    year_released=tp(2012, "BONTXT", "reviewed in 2012; the shop films are of 31 May 2012"),
    status="discontinued",
    naming='Show as "in the style of a sixteen-pad clip controller"; never as the maker\'s product.',
    colours=["black"],
    not_to_be_mixed_up_with="X1 (first version: same case, thirty keys) and Z1 (same family, mixer)",
)
REAR_EDGE = [
    (0.05, 0.05),
    (0.13, 0.44),
    (0.19, 1.1),
    (0.24, 1.42),
    (0.34, 1.75),
    (0.56, 2.07),
    (0.83, 2.4),
    (1.15, 2.63),
    (1.6, 2.8),
]
RAMP = [(14.7, 2.8), (14.95, 2.68), (15.27, 2.44), (15.58, 2.14), (16.22, 1.57), (16.85, 0.88), (17.49, 0.36), (18.07, 0.1)]
PROFILE = REAR_EDGE + RAMP + [(18.55, 0)]
side_line = [[y, Z(z)] for y, z in PROFILE] + [[round(294 - y, 2), Z(z)] for y, z in reversed(PROFILE)]
under_line = [
    [293.38, Z(-19.4)],
    [292.6, Z(-21.3)],
    [291.1, Z(-22.3)],
    [278.06, Z(-25.98)],
    [275.6, Z(-27.17)],
    [18.4, Z(-27.17)],
    [15.94, Z(-25.98)],
    [2.9, Z(-22.3)],
    [1.4, Z(-21.3)],
    [0.62, Z(-19.4)],
]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(0.6, "MIX+USERTOP", "the corners of the end strips are only just rounded; the plate looks sharp", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=tp(52, "SHOP+SHOP2", "shops; 50.4 measured from the desk to the knob pointers"),
        weight_kg=tp(0.73, "SHOP+SHOP2", "a third shop says 0.7"),
    ),
    measured=dict(
        end_strip_top_above_desk_mm=H + LIP,
        filter_knob_top_above_desk_mm=ph(49.95, "TEASER+BEHIND+SIDE", "flat of the cap", 0.4),
        overall_height_mm=ph(50.4, "TEASER+BEHIND+SIDE", "white pointer ribs of the filter knobs", 0.4),
        fader_cap_top_above_desk_mm=ph(45.4, "TEASER+BEHIND+LAST", "", 0.4),
        flat_bottom_above_desk_mm=ph(4.4, "SIDE", "", 0.5),
        end_profile_yz=side_line + under_line,
        note="seen from its end the case is the same at the rear and at the front, mirrored about y 147; it is the case of the X1 (first version)",
    ),
    feet=dict(
        count=4,
        size_mm=[29.8, 22.5],
        centres_mm=[[19.85, 31.75], [100.15, 31.75], [19.85, 262.5], [100.15, 262.5]],
        note="flat rubber pads, one near each corner",
    ),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#1b1b1c",
        top_color="#262627",
        legend_color="#cfd6d8",
        legend_dim_color="#6f7378",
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
        color="#262627",
        src="GLOB+CDMD",
    ),
    dict(
        part="end strips",
        material="aluminium, black anodised",
        finish="fine brushing from left to right",
        color="#252525",
        src="CORNER",
    ),
    dict(part="upper shell and lower tub", material="ABS (est)", finish="fine matt grain", color="#1b1b1c", src="SIDE+REAR"),
    dict(
        part="keys and pads",
        material="milky translucent plastic",
        finish="satin; keys with dark grey print, pads plain",
        color="#d8e1e6",
        src="PADS+GLOB",
    ),
    dict(
        part="knob and encoder caps",
        material="plastic with a rubber skin (est, as on the X1)",
        finish="matt",
        color="#2b2b2c",
        src="TEASER",
    ),
    dict(part="fader caps", material="black plastic with a white insert", finish="satin", color="#1d1d1e", src="TEASER"),
    dict(part="display window", material="smoked clear plastic", finish="glossy", color="#161716", src="USERTOP+LAST"),
]
P.specs = dict(
    power="USB bus, 5 V",
    weight_kg=0.73,
    connection="USB 2.0, type B socket",
    controls="16 pads, 4 stop keys, 8 mode keys, 4 faders, 4 knobs, 1 push encoder, 1 two-digit display",
    lights="pads in any colour, stop keys and mode keys each a dim and a bright state",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="lock slot", count=1)]
P.check("overall depth, scale set by the width of 120 mm alone", 294.0, 294.0, "SHOP", 0.3)
P.check(
    "fader travel, between the middles of the first and last bar of the scale, against the usual 45 mm fader",
    45.1,
    45.0,
    "GLOB",
    0.6,
)
P.check(
    "overall height, desk to the pointer ribs (published height rounded up by the maker; the X1 in the same case gives 50.7)",
    50.4,
    52.0,
    "SHOP",
    3.5,
)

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
LOW = 27.2
up = lambda L: [[a, round(b + LOW, 3)] for a, b in L]
rear_bottom = fillet(
    [
        [0.1, 0.1],
        [0.69, -21.7],
        [15.94, -25.98],
        [16.92, -26.34],
        [17.89, -26.92],
        [18.37, -27.17],
        [19.36, -27.17],
        [20.3, -26.6],
        [43.4, -26.6],
        [44.4, -27.17],
        [45.5, -27.17],
        [49.9, -25.85],
    ],
    1,
    3.0,
    6,
)
seam = [[0.1, 0.1], [13.57, -0.25], [16.42, -3.22]]  # joint between tub and upper shell, seen from the end
tub = mirror_y(up(rear_bottom)) + [[HY - y, z + LOW] for y, z in seam] + [[y - HY, z + LOW] for y, z in reversed(seam)]
channel = mirror_y(up([[3.4, 1.0], [3.26, -15.3], [3.39, -18.6], [4.0, -19.6], [15.9, -23.0], [25.8, -23.2]]))
room = mirror_y(up([[2.9, 1.5], [3.4, -19.2], [5.4, -20.6], [15.9, -23.6], [20.0, -24.0]]))
SCREWS_FLAT = [(88.81, 113.14), (103.33, 162.48), (16.47, 161.96)]
SCREWS_END = [(13.01, 12.59), (106.77, 12.31), (13.4, 281.96), (106.81, 281.96)]
SEAL_SCREW = (31.2, 113.1)
BIG = (59.69, 118.71)
at = lambda x, y, z: [round(x - HX, 2), round(y - HY, 2), round(z + LOW, 2)]
bosses = (
    [dict(cyl=[11.4, 9.0], at=at(x, y, -24.9)) for x, y in SCREWS_FLAT + [SEAL_SCREW]]
    + [dict(cyl=[11.4, 7.6], at=at(x, y, -22.6)) for x, y in SCREWS_END]
    + [dict(cyl=[12.6, 12.5], at=at(*BIG, -24.9))]
)
wells = [dict(cyl=[8.5, 5.5 + 1], at=at(x, y, -26.9), cut=True) for x, y in SCREWS_FLAT + [SEAL_SCREW]] + [
    dict(cyl=[8.5, 7.5], at=at(x, y, -26.6), cut=True) for x, y in SCREWS_END
]
wells += [
    dict(
        rz=[[0, -1], [5.65, -1], [5.65, 0], [5.1, 0.35], [4.55, 1.1], [4.35, 2.0], [4.35, 12.0], [0, 12.0]],
        at=at(*BIG, -25.9),
        cut=True,
    )
]
walls = [
    dict(box=[12.35, 9, 10.94], r=0.4, at=at(59.75, 1.5, -15.03), cut=True),
    dict(box=[7.43, 9, 3.43], r=0.2, at=at(18.42, 1.5, -12.28), cut=True),
]
P.part(
    "lower_tub",
    "Lower tub: floor, end walls and side walls",
    "chassis",
    dict(w=W, d=D, h=ph(27.3, "SIDE+REAR", "from the two cross ridges underneath to the joint line on the rear wall", 0.4)),
    dims=dict(
        rear_wall_lean_deg=ph(1.65, "CORNER+SIDE", "leans in on its way down: 0.55 mm over 19", 0.3),
        lower_corner_r=ph(3.0, "SIDE+CORNER", "rounding between the end wall and the slope underneath", 0.4),
        end_wall_h=ph(19.3, "SIDE+CORNER", "from the joint line to where the rounding begins", 0.4),
        end_slope_deg=ph(15.7, "SIDE", "slope under each end, from the corner to the first ridge", 0.6),
        ridge_1_y=ph(18.9, "SIDE+UNDER1", "first cross ridge underneath, from the outer edge", 0.4),
        ridge_2_y=ph(44.95, "SIDE+UNDER1", "second cross ridge underneath, from the outer edge", 0.4),
        ridge_below_plate=ph(27.17, "SIDE", "", 0.4),
        flat_bottom_below_plate=ph(25.9, "SIDE", "", 0.5),
        channel_depth=ph(
            3.9, "CORNER+ENDL+ENDR", "both side walls are sunk by so much: 3.75 to 4.7 read on the corner, 3.6 on the X1", 0.5
        ),
        channel_lower_edge_below_plate=ph(23.2, "SIDE+CORNER", "", 0.4),
        channel_end_y=ph(3.35, "SIDE+CORNER", "end arm between the outer edge and the channel", 0.3),
        usb_opening_w=ph(12.35, "REAR", "", 0.3),
        usb_opening_h=ph(10.94, "REAR", "", 0.3),
        lock_opening_w=ph(7.43, "REAR", "", 0.3),
        lock_opening_h=ph(3.43, "REAR", "", 0.2),
        screw_well_dia=ph(8.5, "UNDER1+UNDER2", "", 0.4),
        screw_well_depth=ph(5.5, "UNDER1", "to the screw heads; read on the X1 in the same case", 1.5),
        big_hole_rim_dia=ph(11.0, "UNDER1+UNDER2", "hole near the middle without a screw, wide rounded rim", 0.5),
        big_hole_dia=ph(8.7, "UNDER1", "read on the X1 in the same case", 0.5),
        side_wall=est(1.6, "not seen; as the X1 in the same case", 0.6),
        floor=est(2.0, "usual wall of a moulded tub", 0.6),
        lower_side_edge_r=ph(1.0, "ENDR+UNDER3", "", 0.5),
    ),
    profile=dict(
        what="seen from its end [y, height above the lowest ridge], pulled across the width; side channels, room, screw wells and sockets cut out",
        base="the two cross ridges underneath, 3.1 mm above the desk",
        c="photo",
        src="SIDE+CORNER+UNDER1",
        tol=0.4,
        solids=[
            dict(pts=tub, d=120, turn=90),
            dict(pts=channel, d=4.9, turn=90, at=[-58.55, 0, 0], cut=True),
            dict(pts=channel, d=4.9, turn=90, at=[58.55, 0, 0], cut=True),
            dict(pts=room, d=108.6, turn=90, cut=True),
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
        "Both long sides are sunk about 3.9 mm between an arm at each end and a lower rim; the upper edge of the channel is the upper shell.",
        "Underneath: a slope at each end, a ridge, a flat field for the rubber pads, a second ridge, then the flat bottom.",
        "Eight screw wells, one of them under the round warranty seal. One bigger hole with a rounded rim near the middle, without a screw.",
        "A raised outline of the maker's sign lies at x 22.6 to 98.1, y 123.1 to 180.6 underneath: maker lettering, leave the field plain.",
    ],
    refs=[
        ("SIDE", "outline from the left"),
        ("REAR", "rear wall straight on"),
        ("CORNER", "right rear corner"),
        ("UNDER1", "whole underside"),
        ("UNDER2", "whole underside of another unit"),
        ("ENDR", "right end with the channel"),
        ("FRONTC", "front corner"),
    ],
    build=[
        "Pull the end outline across the 120 mm width.",
        "Cut the two side channels.",
        "Hollow it from above.",
        "Set the screw posts on the floor and drill the wells from below.",
        "Cut the USB opening and the lock slot into the rear wall.",
        "Round the lower side edges by about 1 mm.",
    ],
    unknown=["the inside: no picture of an opened F1 was found", "exact wall thickness", "depth of the big hole"],
)

# the openings in the upper shell and the plate
PX, PY = [19.24, 46.43, 73.62, 100.79], [176.65, 199.39, 222.15, 244.94]
SMALL = dict(
    sync=(16.48, 130.99),
    quant=(38.28, 131.05),
    capture=(60.1, 131.05),
    shift=(16.52, 151.23),
    reverse=(38.27, 151.29),
    type=(60.08, 151.28),
    size=(81.79, 151.25),
    browse=(103.6, 151.28),
)
KNOBS = [(16.47, 31.96), (45.47, 31.99), (74.48, 31.99), (103.47, 32.02)]
ENC = (103.85, 135.15)
SLOT = [16.5, 45.5, 74.5, 103.51]
rect = lambda x, y, w, d: [
    [round(x - w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y - d / 2, 3)],
    [round(x + w / 2, 3), round(y + d / 2, 3)],
    [round(x - w / 2, 3), round(y + d / 2, 3)],
]
disc = lambda x, y, r, n=32: [
    [round(x + r * math.sin(2 * math.pi * i / n), 3), round(y - r * math.cos(2 * math.pi * i / n), 3)] for i in range(n)
]
holes = (
    [rect(x - HX, y - HY, 23.6, 20.7) for x in PX for y in PY]
    + [rect(x - HX, 264.92 - HY, 23.6, 9.9) for x in PX]
    + [rect(x - HX, y - HY, 17.9, 9.8) for x, y in SMALL.values()]
)
holes += (
    [disc(x - HX, y - HY, 5.2) for x, y in KNOBS]
    + [rect(x - HX, 84.3 - HY, 4.6, 57.0) for x in SLOT]
    + [rect(88.1 - HX, 135.2 - HY, 30.0, 16.0)]
    + [disc(ENC[0] - HX, ENC[1] - HY, 6.0)]
)
SH = 3.25  # lower edge of the upper shell, below the plate top
shell_end = [
    [0.5, 0.05],
    [0.66, 1.0],
    [0.75, 1.5],
    [1.1, 1.98],
    [1.75, 2.25],
    [14.6, 2.25],
    [16.5, 0.35],
    [17.4, -0.3],
    [18.55, -1.35],
    [18.55, -3.25],
    [16.42, -3.25],
    [13.57, -0.25],
    [0.5, -0.05],
]
P.part(
    "upper_shell",
    "Upper shell: frame under the top plate with a box rib at each end",
    "panel",
    dict(w=W, d=D, h=ph(5.5, "SIDE+CORNER", "from its lower edge along the sides to its top under the end strips", 0.4)),
    dims=dict(
        lower_edge_below_plate=ph(3.22, "CORNER+SIDE", "along the side channel", 0.2),
        end_step_y=ph(13.57, "CORNER", "the lower edge steps down between y 13.6 and 16.4 from each end", 0.3),
        slab=est(1.9, "what is left between the plate and the lower edge", 0.4),
        hole_play=est(0.25, "its openings are a little wider than those in the plate, they are not seen from above", 0.2),
    ),
    profile=dict(
        what="a slab with an opening for every control [x, y from its middle], and a rib at each end [y from the middle, height]",
        base="lower edge along the sides, 27.05 mm above the desk",
        c="photo",
        src="CORNER+SIDE",
        tol=0.4,
        solids=[
            dict(xy=rect(0, 0, 120, 257.2), holes=holes, h=1.9),
            dict(pts=[[round(y - HY, 3), round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
            dict(pts=[[round(HY - y, 3), round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1f1f20",
    finish="fine matt grain",
    detail=[
        "It is seen as a dark band about 2 mm high under the plate along both sides and as the cheek below each end strip.",
        "Its ribs and posts were not seen on the F1; those of the X1 are in the X1 packet.",
    ],
    refs=[
        ("CORNER", "left end: band, step and cheek"),
        ("SIDE", "band along the left side"),
        ("ENDR", "right end"),
        ("LAST", "band along the right side"),
        ("X1IN", "the same shell of the X1 from below"),
    ],
    build=["Slab 120 x 257.2 with the openings.", "Box rib at each end that carries the end strip."],
    unknown=["thickness of the slab", "ribs and posts underneath"],
)
outer = [[y, z] for y, z in REAR_EDGE + RAMP]
inner = [[17.55, -0.1], [16.55, 0.4], [14.55, 2.3], [1.75, 2.3], [1.1, 2.03], [0.75, 1.55], [0.64, 1.05], [0.5, 0.05]]
P.part(
    "end_strip",
    "Raised end strip, brushed aluminium",
    "panel",
    dict(
        w=W,
        d=ph(18.05, "CORNER+MIX", "from the outer edge to the dark slit before the plate", 0.15),
        h=ph(2.9, "CORNER+TEASER", "from the joint line to its flat top", 0.2),
    ),
    dims=dict(
        flat_y0=ph(1.6, "CORNER", "end of the rounded outer edge", 0.3),
        flat_y1=ph(14.8, "CORNER+MIX", "start of the slope down to the plate", 0.2),
        slope_deg=ph(45, "CORNER", "2.7 mm down over 2.9 mm, both ends of it rounded", 4),
        foot_of_slope_y=ph(18.07, "MIX", "", 0.15),
        sheet=est(0.5, "the edge is not seen anywhere", 0.3),
        slit_to_plate=ph(0.48, "MIX+PADS", "dark slit: 0.48 at the rear, 0.57 at the front", 0.12),
    ),
    profile=dict(
        what="seen from its end [y from its middle, height], pulled along the width; the outer edge is on the left (rear strip)",
        base="joint line, 0.1 mm below the flat plate",
        c="photo",
        src="CORNER+MIX",
        tol=0.15,
        solids=[dict(pts=[[round(y - 9.03, 3), round(z + 0.1, 3)] for y, z in outer + inner], d=120, turn=90)],
    ),
    look=dict(type="plate"),
    material="aluminium, black anodised",
    colour="#252525",
    finish="fine brushing along the width, satin; the outer edge is smooth",
    detail=[
        "The same piece at the rear and, turned round, at the front.",
        "Rounded outer edge, flat top, 45 degree slope that ends level with the flat plate, then a dark slit.",
        "Printed in white (rear) and grey (front): maker sign and product name; leave these zones blank.",
    ],
    refs=[
        ("CORNER", "outline from the right end"),
        ("MIX", "rear strip from above"),
        ("FRONTC", "front strip"),
        ("SIDE", "outline from the left"),
        ("USERTOP", "both strips from above"),
    ],
    build=["Pull the outline along the width.", "Place it at the rear, and once more turned by 180 degrees at the front."],
    unknown=["thickness of the metal"],
)
P.part(
    "top_cover",
    "Top cover: flat brushed plate",
    "plate",
    dict(
        w=ph(119.7, "MIX+PADS", "0.15 mm short of the end strips on each side", 0.15),
        d=ph(256.5, "MIX+PADS", "between the two dark slits", 0.2),
        h=ph(1.3, "SIDE+CORNER", "light edge and the black line under it", 0.25),
        corner_r=est(0.3, "looks sharp", 0.2),
    ),
    dims=dict(
        rear_edge_y=ph(18.55, "MIX", "", 0.12),
        front_edge_y=ph(275.08, "PADS", "", 0.12),
        shaft_hole_dia_filter=est(10.4, "covered by the black collar", 0.8),
    ),
    look=dict(type="plate"),
    material="aluminium sheet, black anodised",
    colour="#262627",
    finish="strong straight brushing along the width, satin",
    detail=[
        "All words are printed white; brackets and bars are printed in a thin grey, the brushing shows through.",
        "One opening is not round and not square: the display window, a rectangle that ends in a half circle round the encoder.",
        "Cut edges of the openings are bare: a hair-thin bright line at the long sides of the fader slots.",
    ],
    refs=[
        ("GLOB", "middle with openings and print"),
        ("MIX", "rear third"),
        ("PADS", "front half"),
        ("CDMD", "brushing and bars enlarged"),
        ("USERTOP", "whole plate of a used unit"),
    ],
    build=[
        "Flat plate 119.7 x 256.5 x 1.3 mm.",
        "Cut the openings from assembly.json: 16 pads, 4 stop keys, 8 keys, 4 slots, 4 round holes, the display window.",
        "Brushed texture along x, then the print.",
    ],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(w=ph(29.8, "UNDER1+UNDER2", "", 0.4), d=ph(22.5, "UNDER1+UNDER2+SIDE", "", 0.4), h=FOOT),
    dims=dict(sole_edge_r=ph(1.2, "UNDER1+FRONTC", "", 0.5)),
    profile=dict(
        what="rounded block, heights from the desk up",
        base="sole",
        c="photo",
        src="UNDER1",
        tol=0.4,
        inset=[[1.0, 0], [0.6, 0.2], [0.4, 0.6], [0.3, 1.2], [0, 3.7]],
    ),
    look=dict(type="foot"),
    material="foam-like rubber",
    colour="#161617",
    finish="matt with a fine pressed texture",
    refs=[
        ("UNDER1", "all four"),
        ("UNDER2", "all four of another unit"),
        ("SIDE", "both left pads from the side"),
        ("LABELS", "enlarged"),
    ],
    build=["Rounded block, lower edges rounded by about 1.2 mm."],
)
P.part(
    "case_screw",
    "Case screw, black tapping screw",
    "screw",
    dict(
        dia=ph(4.9, "UNDER1+LABELS", "head in its well; 4.7 to 5.2 on the X1 in the same case", 0.6),
        h=est(1.9, "low round head", 0.4),
    ),
    dims=dict(length=est(10.5, "read on the X1 in the same case", 1.5), thread_dia=est(2.6, "half the head", 0.4)),
    profile=dict(
        what="round head with a cross recess, shank behind it",
        c="photo",
        src="UNDER1",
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
    refs=[("UNDER1", "heads in their wells"), ("UNDER2", "heads of another unit"), ("X1IN", "the screws of the X1 taken out")],
    build=["Low round head with a cross recess, about 5.5 mm deep in its well."],
    unknown=["thread", "size of the cross recess"],
)

# ---- knobs, encoder and their collars -------------------------------------------------------------------------------------------
polar = lambda r, deg, h: [round(r * math.sin(math.radians(deg)), 3), round(-r * math.cos(math.radians(deg)), 3), h]


def flutes(count, dia, r_axis, lean, h0, tall, start=0.0):
    """round cutters standing in a ring, leaning inward like the wall of the cap; the first one stands at the angle start, clockwise from the rear"""
    turn = [start + k * 360 / count for k in range(count)]
    return [
        dict(
            cyl=[dia, tall],
            at=polar(r_axis, a, h0),
            axis=[round(-lean * math.sin(math.radians(a)), 5), round(lean * math.cos(math.radians(a)), 5), 1],
            cut=True,
        )
        for a in turn
    ]


FXR = [
    [0, 0.9],
    [7.35, 0.9],
    [7.5, 1.3],
    [7.5, 2.6],
    [7.1, 3.35],
    [6.55, 4.1],
    [6.05, 4.65],
    [5.95, 4.7],
    [5.9, 5.8],
    [5.7, 7.5],
    [5.6, 10],
    [5.35, 18.9],
    [5.15, 19.2],
    [4.1, 19.65],
    [0, 19.65],
]
POINTER = [
    [-3.48, 19.4],
    [-3.48, 20.05],
    [-3.65, 20.1],
    [-4.5, 20.1],
    [-5.14, 19.6],
    [-5.4, 19.1],
    [-5.5, 18.5],
    [-6.05, 6.0],
    [-6.15, 4.5],
    [-5.4, 4.5],
    [-5.05, 18.4],
    [-4.2, 19.2],
]
P.part(
    "filter_knob",
    "Filter knob cap",
    "knob",
    dict(
        dia=ph(11.7, "TEASER+BEHIND+LAST", "body above the skirt: 11.9 at its foot, 10.7 at the top", 0.2),
        skirt_dia=ph(15.0, "TEASER+BEHIND+MIX", "", 0.2),
        h=ph(20.1, "TEASER+BEHIND+LAST", "top of the white pointer above the plate; the cap itself 19.65", 0.2),
        top_dia=ph(8.2, "MIX", "flat inside the bevel", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(10.7, "TEASER+BEHIND", "from 15 to 18.9 mm", 0.2),
        gap_under_skirt=ph(0.9, "SIDE+TEASER", "", 0.2),
        flutes=ph(12, "MIX+UPTOP", "counted on two caps, one flute under the pointer", 0),
        flute_w=est(1.35, "read on the X1, same cap", 0.2),
        flute_depth=est(0.3, "read on the X1, same cap", 0.15),
        pointer_w=ph(1.3, "MIX", "", 0.1),
        pointer_from_centre=ph(3.48, "MIX+TEASER", "rounded inner end", 0.2),
        pointer_proud=ph(0.45, "TEASER+BEHIND", "above the flat of the cap", 0.15),
        pointer_lower_end_h=ph(4.5, "TEASER+BEHIND", "runs down to the top of the skirt", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=FXR,
        what="turned cap with 12 flutes and a pointer rib that points to the rear at the middle position",
        base="flat top plate; the skirt starts 0.9 mm above it",
        c="photo",
        src="TEASER+BEHIND+LAST",
        tol=0.15,
        solids=[dict(rz=FXR)]
        + flutes(12, 1.82, 5.85 + 0.609, 0.0308, 5.8, 16)
        + [dict(pts=POINTER, d=1.3, turn=90, colour="#e9e9e6")],
    ),
    look=dict(type="knob", style="pointer fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=12),
    material="plastic with a rubber skin (est, as on the X1)",
    colour="#2b2b2c",
    finish="matt, a little rough; flat top",
    detail=[
        "White pointer: a rib 1.3 mm wide from 3.5 mm off the centre over the edge and down the side to the skirt.",
        "The 12 flutes start above the skirt and cut into the bevel at the top.",
        "The skirt is a separate looking band: vertical at the bottom, then sloping in.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "the gap of the printed ring allows at most 314", 10),
        detent="middle position",
    ),
    mount="push fit on the shaft of a potentiometer that stands on the board (as on the X1)",
    maker_part=None,
    refs=[
        ("MIX", "all four from above"),
        ("TEASER", "side outline"),
        ("BEHIND", "from the rear"),
        ("UPTOP", "from above on another unit"),
        ("SIDE", "outline from the left"),
        ("MAN23", "maker's render"),
    ],
    build=["Revolve the outline.", "Cut 12 flutes at 30 degree steps.", "Add the white pointer rib."],
    unknown=["bore of the cap"],
)
P.part(
    "filter_collar",
    "Black collar under the filter knob",
    "ring",
    dict(dia=est(11.2, "read on the X1, same knob", 0.5), h=est(1.0, "it fills the gap under the skirt", 0.3)),
    dims=dict(opening_dia=est(10.4, "hole in the plate that it covers", 0.8), bore=est(7.0, "round the shaft bearing", 0.6)),
    profile=dict(
        what="flat ring",
        c="est",
        src="SIDE",
        tol=0.4,
        solids=[dict(rz=[[3.5, 0], [5.6, 0], [5.6, 0.9], [5.45, 1.0], [3.5, 1.0], [3.5, 0]])],
    ),
    look=dict(type="ring"),
    material="black plastic or black nut",
    colour="#111112",
    finish="satin",
    refs=[("SIDE", "gap under the first knob"), ("REAR", "gap under all four"), ("X1IN", "the same knobs on the X1")],
    build=["Flat ring."],
    unknown=["what it is made of"],
)
ENR = [
    [0, 1.45],
    [7.35, 1.45],
    [7.5, 1.85],
    [7.5, 3.1],
    [7.15, 3.85],
    [6.6, 4.6],
    [6.1, 5.2],
    [5.98, 5.3],
    [5.9, 6.5],
    [5.75, 8],
    [5.67, 10],
    [5.5, 13.5],
    [5.4, 14.5],
    [5.1, 14.8],
    [4.2, 15.0],
    [4.05, 15.0],
    [3.6, 14.65],
    [0, 14.55],
]
P.part(
    "encoder_cap",
    "Push encoder cap",
    "encoder",
    dict(
        dia=ph(11.7, "GLOB+TEASER+BEHIND+LAST", "body above the skirt: 11.9 at its foot, 10.8 at the top", 0.2),
        skirt_dia=ph(15.0, "GLOB+BEHIND", "", 0.2),
        h=ph(15.0, "TEASER+BEHIND+LAST", "rim of the top above the plate", 0.2),
        top_dia=ph(8.2, "GLOB+BEHIND", "flat ring round the shallow dish", 0.4),
    ),
    dims=dict(
        body_dia_top=ph(10.8, "GLOB+BEHIND", "at 14.5 mm", 0.2),
        gap_under_skirt=ph(1.45, "BEHIND+LAST", "", 0.25),
        dish_dia=ph(7.2, "GLOB+BEHIND", "", 0.5),
        dish_depth=est(0.4, "a shallow dish, seen as a soft ring", 0.25),
        flutes=ph(12, "GLOB", "counted on the unrolled rim", 0),
        flute_w=est(1.35, "as on the filter knob", 0.2),
        flute_depth=est(0.3, "as on the filter knob", 0.15),
    ),
    profile=dict(
        kind="revolve",
        rz=ENR,
        what="turned cap with flutes and a shallow dished top",
        base="flat top plate; the skirt starts 1.45 mm above it",
        c="photo",
        src="GLOB+TEASER+BEHIND+LAST",
        tol=0.2,
        solids=[dict(rz=ENR)] + flutes(12, 1.82, 5.85 + 0.609, 0.05, 6.3, 12, 16.6),
    ),
    look=dict(type="encoder", style="fluted rubber", cap_color="#2b2b2c", body_color="#2b2b2c", ribs=12),
    material="plastic with a rubber skin (est, as on the X1)",
    colour="#2b2b2c",
    finish="matt, no pointer",
    detail=[
        "Same family as the filter knob, but lower and without a pointer: it turns without end.",
        "It stands on the display window, in the middle of the round end.",
        "Drawn as it stood in the review photos: one flute 16.6 degrees clockwise from the rear.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel of a push encoder", 0.3)),
    mount="push fit on the shaft of an encoder that stands on the board (as on the X1)",
    refs=[
        ("BEHIND", "side outline and top"),
        ("LAST", "from the front right"),
        ("GLOB", "from above"),
        ("CDMD", "close up"),
        ("UPMID", "from above on another unit"),
        ("MAN23", "maker's render"),
    ],
    build=["Revolve the outline.", "Cut the flutes."],
    unknown=["detents per turn", "bore of the cap"],
)
P.part(
    "encoder_collar",
    "Black collar round the encoder shaft",
    "ring",
    dict(dia=est(9.8, "read on the X1, same maker and same build", 0.6), h=est(1.4, "just below the cap", 0.4)),
    dims=dict(bore=est(6.8, "round the shaft", 0.6)),
    profile=dict(
        what="short tube with a rounded upper rim",
        c="est",
        src="BEHIND",
        tol=0.6,
        solids=[dict(rz=[[3.4, 0], [4.9, 0], [4.9, 1.0], [4.6, 1.35], [4.2, 1.4], [3.4, 1.2], [3.4, 0]])],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#111112",
    finish="satin",
    refs=[("BEHIND", "gap under the cap"), ("LAST", "gap under the cap"), ("X1IN", "the X1 with an encoder cap off")],
    build=["Short tube round the shaft."],
)

# ---- faders ------------------------------------------------------------------------------------------------------------------------
HALF = [[5.75, 0.55], [5.6, 2.8], [5.45, 5.0], [4.95, 10.0], [4.6, 13.0], [4.4, 14.1], [4.05, 14.75], [3.6, 15.1]]
CAP_END = [[-y, z] for y, z in HALF] + [[y, z] for y, z in reversed(HALF)]
LONG = [[-9.585, 0.55], [-9.39, 14.6], [-9.15, 15.1], [9.15, 15.1], [9.39, 14.6], [9.585, 0.55]]
LINE = [[-9.62, 0.55], [-9.43, 14.75], [-9.2, 15.13], [9.2, 15.13], [9.43, 14.75], [9.62, 0.55]]
P.part(
    "fader_cap",
    "Volume fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(19.17, "GLOB+TEASER+BEHIND+LAST", "lower edge, across the slot", 0.15),
            d=ph(11.45, "GLOB+TEASER+BEHIND+LAST", "lower edge, along the slot", 0.15),
            h=ph(15.1, "TEASER+BEHIND+LAST", "top above the plate", 0.3),
            color="#1d1d1e",
            finish="satin",
            line=True,
            line_color="#eef0f0",
        )
    ),
    dims=dict(
        top_w=ph(18.75, "GLOB", "upper edge, across the slot", 0.15),
        top_flat_d=ph(7.2, "GLOB+LAST", "flat between the two rounded edges", 0.4),
        gap_below=ph(0.55, "TEASER+BEHIND", "between the cap and the plate", 0.2),
        line_w=ph(1.18, "GLOB", "white insert", 0.08),
        end_edge_r=ph(1.2, "TEASER+LAST", "rounding between the sloping faces and the top", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="block with sloping faces, seen from its end and from the front; a white insert goes up one end, over the top and down the other",
        base="flat top plate",
        c="photo",
        src="TEASER+BEHIND+LAST+GLOB",
        tol=0.2,
        solids=[dict(pts=CAP_END, d=30, turn=90, within=dict(pts=LONG, d=30)), dict(pts=LINE, d=1.18, colour="#eef0f0")],
    ),
    look=dict(type="channel_fader", cap_color="#1d1d1e"),
    material="black plastic, white plastic insert",
    colour="#1d1d1e",
    finish="satin, faint sheen along the upper edges",
    detail=[
        "The white line is an insert 1.18 mm wide: it is seen on both ends down to the lower edge.",
        "The cap stands 0.4 to 0.5 mm to the right of the middle of its slot on the measured unit.",
    ],
    motion=dict(
        kind="slide", axis="y", travel_mm=ph(45.1, "MIX+GLOB", "between the middles of the first and last bar of the scale", 0.5)
    ),
    mount="push fit on the flat stem of the fader under the plate",
    refs=[
        ("GLOB", "all four from above"),
        ("TEASER", "ends and faces from the front left"),
        ("BEHIND", "from the rear right"),
        ("LAST", "from the front right"),
        ("SIDE", "end view at desk level"),
        ("UPTOP", "on another unit"),
        ("MAN22", "maker's render"),
    ],
    build=["Intersect the end outline with the long outline.", "Lay the white insert over it."],
    unknown=["how the cap is hollowed underneath"],
)
P.part(
    "fader_body",
    "Fader under the plate",
    "other",
    dict(
        w=est(7.0, "usual slide potentiometer of 45 mm travel", 1.5),
        d=est(60, "usual length for 45 mm travel; its slot in the plate is 55 mm", 4),
        h=est(6.5, "usual height of the metal body", 1.5),
    ),
    dims=dict(travel=ph(45.1, "MIX+GLOB", "see the scale", 0.5)),
    profile=dict(
        what="flat metal body with a dark slot along its top",
        c="est",
        src="GLOB",
        tol=4,
        solids=[
            dict(box=[7.0, 60, 6.5], r=0.4, colour="#8f9194", metal=True),
            dict(box=[1.6, 50, 0.6], at=[0, 0, 5.95], colour="#0a0a0b"),
        ],
    ),
    look=dict(type="other"),
    material="steel cover",
    colour="#8f9194",
    finish="as made",
    refs=[
        ("GLOB", "the slot above it, closed by the dust strip"),
        ("USERTOP", "slots of a used unit"),
        ("X1IN", "how boards sit in the same case (no faders there)"),
    ],
    build=["Hidden by the plate and the dust strip."],
    unknown=["maker, exact size, real height"],
)
P.part(
    "fader_lever",
    "Flat stem of the fader",
    "other",
    dict(
        w=est(1.2, "usual flat stem of a small slide potentiometer", 0.3),
        d=est(4.0, "usual flat stem of a small slide potentiometer", 1.0),
        h=est(14.0, "from the fader body through the slot into the cap", 3),
    ),
    profile=dict(
        what="flat strip that stands up through the dust strip and the slot into the cap",
        c="est",
        src="GLOB",
        tol=3,
        solids=[dict(box=[1.2, 4.0, 14.0], r=0.2, colour="#1a1a1b")],
    ),
    look=dict(type="other"),
    material="black plastic or blackened metal (est)",
    colour="#1a1a1b",
    finish="as made",
    motion=dict(kind="slide", axis="y", travel_mm=ph(45.1, "MIX+GLOB", "together with its cap", 0.5)),
    refs=[
        ("GLOB", "its cap covers it from above"),
        ("BEHIND", "gap of 0.55 mm under the caps"),
        ("SIDE", "gap under the cap at desk level"),
    ],
    build=["It moves with the cap; only its foot can be seen, in the 0.55 mm gap under the cap."],
    unknown=["real size and colour: the cap hides it in every picture"],
)
SLIT_Y0, SLIT_Y1 = 60.9, 107.7
P.part(
    "dust_strip",
    "Dust strip under the fader slot, black felt with a slit",
    "strip",
    dict(
        w=est(8.0, "only the 2.7 mm inside the slot are seen", 3),
        d=est(60.0, "it goes on under the plate at the rear end of the slot; its own ends are not seen", 4),
        h=est(0.4, "looks like thin felt or foil", 0.2),
    ),
    dims=dict(
        top_below_plate=ph(
            1.4,
            "USERTOP",
            "in the fourth slot it starts right behind the 1.3 mm edge of the plate; in the other three a shadow lies there",
            0.5,
        ),
        slit_w=ph(0.7, "USERTOP", "dark line, 0.5 to 0.9 wide at its rear end and closed further on", 0.3),
        slit_rear_end_y=ph(60.9, "USERTOP", "from the rear edge of the case", 0.4),
        slit_front_end_y=est(107.7, "mirror image of its rear end, under the caps in every picture", 1.5),
    ),
    profile=dict(
        what="thin strip, its outline seen from above, with a slit for the stem",
        c="photo",
        src="USERTOP",
        tol=0.6,
        solids=[
            dict(box=[8.0, 60.0, 0.4], colour="#141415"),
            dict(box=[0.7, round(SLIT_Y1 - SLIT_Y0, 2), 1.0], at=[0, 0, -0.3], cut=True),
        ],
    ),
    look=dict(type="strip"),
    material="felt or foil (est)",
    colour="#141415",
    finish="matt and slightly fibrous; dust makes it grey-brown on used units",
    detail=[
        "Closes the slot: one looks at the strip, not into the case.",
        "The slit wanders by up to 0.6 mm to the left or right from slot to slot.",
        "The slit starts 3.9 mm in front of the rear end of the slot; behind that the strip is whole.",
    ],
    refs=[
        ("USERTOP", "all four slots: strip, slit and its rear end"),
        ("GLOB", "a hair lies on the strip"),
        ("UPTOP", "slots of another unit"),
    ],
    build=["Lay it under the plate, 1.4 mm below its face."],
    unknown=["width, length and thickness", "how it is fixed"],
)

# ---- display ------------------------------------------------------------------------------------------------------------------------
WX0, WY0, WY1, WR = 72.35, 126.35, 144.05, 8.85  # window: a rectangle that ends in a half circle about the encoder
win = (
    [[WX0, WY1 - 0.8], [WX0, WY0 + 0.8], [WX0 + 0.23, WY0 + 0.23], [WX0 + 0.8, WY0]]
    + [
        [round(ENC[0] + WR * math.sin(math.radians(a)), 3), round(135.2 - WR * math.cos(math.radians(a)), 3)]
        for a in range(0, 181, 6)
    ]
    + [[WX0 + 0.8, WY1], [WX0 + 0.23, WY1 - 0.23]]
)
MX, MY = 88.1, 135.2  # middle of the rectangle that the opening is cut from
shift = lambda L: [[round(x - MX, 3), round(y - MY, 3)] for x, y in L]
P.part(
    "display_window",
    "Display window, one flush piece that also runs round the encoder",
    "lens",
    dict(
        w=ph(40.35, "GLOB+USERTOP", "from its left edge to the end of the half circle", 0.2),
        d=ph(17.7, "GLOB+USERTOP", "", 0.2),
        h=est(1.5, "it lies in the thickness of the plate", 0.5),
    ),
    dims=dict(
        opening_w=ph(31.5, "GLOB+USERTOP", "straight part, from its left edge to the middle of the encoder", 0.3),
        opening_d=ph(17.7, "GLOB+USERTOP", "", 0.2),
        opening_corner_r=ph(0.8, "GLOB+USERTOP", "the two left corners", 0.3),
        round_end_r=ph(8.85, "GLOB+USERTOP", "about the middle of the encoder", 0.15),
        shaft_hole_dia=est(10.0, "covered by the encoder cap", 1.0),
        edge_bevel=ph(0.25, "USERTOP", "a thin light line all round", 0.15),
    ),
    profile=dict(
        what="flat plate, its outline seen from above [x, y from the middle of the opening]",
        base="1.5 mm below the flat top plate; its face is level with the plate",
        c="photo",
        src="GLOB+USERTOP",
        tol=0.2,
        solids=[dict(xy=shift(win), holes=[disc(ENC[0] - MX, ENC[1] - MY, 5.0)], h=1.48, alpha=0.45)],
    ),
    look=dict(type="lens", style="smoked", color="#161716"),
    material="smoked clear plastic",
    colour="#161716",
    finish="glossy, mirrors the encoder; dark, the figures are not seen while the display is off",
    detail=["Level with the plate, a thin bevel round its edge catches the light.", "The encoder stands in its round end."],
    refs=[
        ("USERTOP", "outline and gloss of a used unit"),
        ("GLOB", "from above"),
        ("LAST", "gloss at an angle"),
        ("CDMD", "lit"),
        ("UPMID", "lit, from above"),
        ("MAN23", "maker's render"),
    ],
    build=["Pull the outline up by 1.5 mm.", "Hole for the encoder shaft.", "Glossy, dark, see-through."],
    unknown=["thickness"],
)


DIG_H, DIG_W, BAR_X, BAR_Y, LEAN = (
    9.7,
    4.9,
    0.95,
    1.0,
    5.5,
)  # one figure: height, width at any one height, bar widths, lean in degrees
FACE = 6.0  # height of the figures above the underside of the module


def digit(x0, on, dot):
    """one figure of the display: seven bars with mitred ends and thin dark joints, and its dot; x from the middle of the module, y from the middle of the figures toward the player"""
    S, g, m, h = math.tan(math.radians(LEAN)), 0.07, DIG_W / 2, DIG_H / 2
    q = lambda x, y: [round(x0 + x - S * y, 3), round(y, 3)]
    X, Y, k = BAR_X, BAR_Y, BAR_Y / 2
    bars = dict(
        a=[(-m + g, -h), (m - g, -h), (m - X - g, -h + Y), (-m + X + g, -h + Y)],
        d=[(-m + X + g, h - Y), (m - X - g, h - Y), (m - g, h), (-m + g, h)],
        g=[(-m + X / 2 + g, 0), (-m + X + g, -k), (m - X - g, -k), (m - X / 2 - g, 0), (m - X - g, k), (-m + X + g, k)],
        f=[(-m, -h + g), (-m + X, -h + Y + g), (-m + X, -k - g), (-m + X / 2, -g), (-m, -k)],
        b=[(m, -h + g), (m, -k), (m - X / 2, -g), (m - X, -k - g), (m - X, -h + Y + g)],
        e=[(-m, k), (-m + X / 2, g), (-m + X, k + g), (-m + X, h - Y - g), (-m, h - g)],
        c=[(m, k), (m, h - g), (m - X, h - Y - g), (m - X, k + g), (m - X / 2, g)],
    )
    look = lambda lit: dict(colour="#ff4a14", glow=1.0) if lit else dict(colour="#2a1714")
    return [dict(xy=[q(*p) for p in L], h=0.06, at=[0, 0, FACE], **look(k in on)) for k, L in bars.items()] + [
        dict(cyl=[1.05, 0.06], at=[round(x0 - 1.8, 3), -5.87, FACE], **look(dot))
    ]


P.part(
    "display_module",
    "Two-digit seven-segment display under the window",
    "display",
    dict(
        w=est(15.0, "usual two-digit module with figures of this size; only the lit bars are seen", 1.0),
        d=est(14.5, "usual two-digit module with figures of this size", 1.5),
        h=est(6.0, "usual module of that size", 1.5),
    ),
    dims=dict(
        digit_h=ph(
            DIG_H,
            "LITA+USERLIT+LITC",
            "from the upper edge of bar a to the lower edge of bar d; d itself is not lit in these photos, its place is mirrored from a",
            0.25,
        ),
        digit_w=ph(DIG_W, "LITA+USERLIT+LITC", "outer edges at one height: 4.92, 4.94, 5.0", 0.12),
        digit_pitch=ph(7.62, "LITA+USERLIT+LITC", "7.56 to 7.65 measured: 0.3 inch", 0.06),
        lean_deg=ph(LEAN, "LITA+USERLIT+LITC", "to the right: 5.0, 5.4, 6.0", 0.6),
        upright_bar_w=ph(BAR_X, "USERLIT+LITA", "", 0.1),
        level_bar_w=ph(BAR_Y, "LITA", "", 0.12),
        joint_w=ph(0.12, "USERLIT", "dark mitred joints between the bars", 0.06),
        dot_dia=ph(1.05, "CDMD", "", 0.2),
        dot_from_figure_middle=[
            ph(-1.8, "CDMD", "above the upper left corner of the second figure", 0.3),
            ph(-5.87, "CDMD", "", 0.3),
        ],
        face_below_plate=ph(
            3.4,
            "USERLIT+LITA+LITC",
            "where the bars seem to lie when three photos are put together; through a clear window of 1.5 to 2.5 mm they really lie about 4.2 deep",
            0.3,
        ),
    ),
    profile=dict(
        what="dark block with two figures of seven bars and a dot each; the figures read P1 here",
        base="its underside; the bars lie 6 mm above it",
        c="photo",
        src="USERLIT+LITA+LITC",
        tol=0.3,
        solids=[dict(box=[15.0, 14.5, FACE], r=0.3, colour="#0c0b0b")] + digit(-3.81, "abefg", False) + digit(3.81, "bc", False),
    ),
    look=dict(type="display", style="segment", accent="#ff4a14"),
    material="black module, red-orange segments",
    colour="#0c0b0b",
    finish="matt black face behind the smoked window",
    light=dict(colour="#ff4a14", where="the seven bars and the dot of each figure"),
    detail=[
        "The figures lean to the right by 5 to 6 degrees; the ends of the bars are mitred.",
        "The dot stands at the upper left of a figure, over its corner: a usual module mounted the other way up.",
        "Off, nothing of it is seen through the window.",
        "Lit, the bars are mirrored as thin red lines on the left, rear and front edge of the window.",
    ],
    refs=[
        ("USERLIT", "reads P1, 9 px per mm: bars and joints"),
        ("LITA", "reads P1, from straight above"),
        ("LITC", "reads P1, from the front"),
        ("CDMD", "close up, with a dot"),
        ("UPMID", "reads P1, on a third unit"),
        ("MAN23", "maker's render: all bars lit"),
    ],
    build=[
        "Dark block under the window; the lit bars glow.",
        "Without a see-through window with real refraction keep the bars 3.4 mm below the plate.",
    ],
    unknown=["maker and exact size of the module"],
)

# ---- pads and keys ------------------------------------------------------------------------------------------------------------------
OFF, PRINT = "#c3cbd0", "#3a3b3e"
PALETTE = [
    "#fd4745",
    "#fd623f",
    "#fe8f49",
    "#fea64a",
    "#fbd855",
    "#e0de4b",
    "#38e14e",
    "#04d1a9",
    "#01ead1",
    "#05bfe3",
    "#268ccf",
    "#9a8ab3",
    "#db76e0",
    "#e16fcb",
    "#de70a4",
    "#c27489",
]  # LITB, corners of the sixteen pads, row by row
SOFT = [[0, -3.0], [0, 1.42], [0.07, 1.6], [0.2, 1.74], [0.4, 1.83]]
P.part(
    "pad",
    "Trigger pad",
    "pad",
    dict(
        w=ph(21.76, "PADS+GLOB", "mean of sixteen", 0.06),
        d=ph(18.82, "PADS+GLOB", "mean of sixteen", 0.06),
        h=ph(1.83, BO, "top above the plate", 0.1),
        corner_r=ph(1.22, "PADS", "", 0.15),
    ),
    dims=dict(
        opening_w=ph(23.12, BO, "slot in the plate", 0.1),
        opening_d=ph(20.19, BO, "slot in the plate", 0.1),
        opening_corner_r=ph(1.55, BO, "", 0.2),
        top_edge_r=ph(0.4, "PADS+LAST", "", 0.15),
    ),
    profile=dict(
        what="rounded cap, its walls go down through the slot into the frame underneath",
        base="flat top plate",
        c="photo",
        src="PADS+LAST",
        tol=0.1,
        inset=SOFT,
    ),
    look=dict(
        type="performance_pad",
        style="lit_full rect",
        light="#ffb61c",
        palette=PALETTE,
        hole=dict(w=23.12, d=20.19),
        photo_color="#d8e1e6",
    ),
    material="milky translucent plastic",
    colour="#d8e1e6",
    finish="satin, plain",
    light=dict(
        colour="sixteen colours of the palette and white",
        where="the whole pad from below, brightest in the middle",
        palette=PALETTE,
        states="bright = playing, dim = loaded, pulsing = about to play, off = empty (manual p.24 and 25)",
    ),
    detail=[
        "Off, the pad is a cool white (about #d8e1e6); old units turn cream.",
        "Dark gap of 0.7 mm all round.",
        "Lit, the light is strongest in the middle, seen as a soft round spot, and falls off toward the corners; the side walls and the gap glow too.",
        "The palette is read near the corners of the pads, where the photo is not overexposed.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "clicking key, not pressure sensitive", 0.3)),
    refs=[
        ("PADS", "all sixteen from above"),
        ("LAST", "edges at an angle"),
        ("CDMD", "lit, close up"),
        ("UPPAD", "lit, from above"),
        ("DARK", "lit in the dark"),
        ("LITB", "all sixteen colours"),
        ("USERLIT", "lit in daylight"),
        ("USERRED", "all red"),
        ("MAN24", "maker's render"),
    ],
    build=["Rounded box with a soft upper edge.", "Light it from below in the middle."],
    unknown=["how it is carried underneath"],
)


def key(id, name, w, d, h, r, ow, od, light, where, refs, detail):
    P.part(
        id,
        name,
        "button",
        dict(
            w=ph(w, "GLOB+PADS", "", 0.06),
            d=ph(d, "GLOB+PADS", "", 0.06),
            h=ph(h, BO, "top above the plate", 0.12),
            corner_r=ph(r, "GLOB+PADS", "", 0.15),
        ),
        dims=dict(
            opening_w=ph(ow, BO, "slot in the plate", 0.1),
            opening_d=ph(od, BO, "slot in the plate", 0.1),
            opening_corner_r=ph(1.4, BO, "", 0.2),
            top_edge_r=ph(0.43, "GLOB+LAST", "", 0.15),
        ),
        profile=dict(
            what="rounded cap, its walls go down through the slot into the frame underneath",
            base="flat top plate",
            c="photo",
            src="GLOB+LAST",
            tol=0.12,
            inset=[[0, -3.0], [0, h - 0.43], [0.08, h - 0.22], [0.22, h - 0.07], [0.43, h]],
        ),
        look=dict(type="button", style="lit_full rect", light=light, hole=dict(w=ow, d=od), photo_color=OFF, text_color=PRINT),
        material="milky translucent plastic",
        colour=OFF,
        finish="satin",
        light=dict(
            colour=light,
            where=where,
            dim="a faint warm or blue tint, about #9a7872 (orange keys) and #4443dd (blue key) in daylight",
        ),
        detail=[
            "Off, the key is a cool light grey (about #c3cbd0); old units turn cream.",
            "Dark gap of 0.6 to 0.7 mm all round.",
        ]
        + detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a soft upper edge."]
        + (["Print the word on top.", "Light it from below; the letters stay dark."] if ow < 20 else ["Light it from below."]),
    )


RED, WHITE_L, BLUE = "#ff6a1e", "#fff4e6", "#2f7dff"
key(
    "stop_key",
    "Stop key under a pad column",
    21.73,
    8.0,
    1.72,
    1.27,
    23.07,
    9.38,
    RED,
    "the whole key: orange, or off",
    [("PADS", "all four from above"), ("LAST", "at an angle"), ("UPPAD", "lit, from above"), ("DARK", "lit in the dark")],
    ["No print on it; the bars beside the row say STOP."],
)
key(
    "key_mode",
    "Mode key (SYNC, QUANT, CAPTURE, REVERSE, TYPE, SIZE)",
    16.05,
    8.04,
    1.88,
    1.08,
    17.35,
    9.31,
    RED,
    "the whole key, dim or bright",
    [
        ("GLOB", "all eight from above"),
        ("CDMD", "lit and unlit, close up"),
        ("UPMID", "lit, from above"),
        ("LAST", "at an angle"),
        ("MAN20", "maker's render"),
    ],
    ["Dark grey letters on top."],
)
key(
    "key_shift",
    "SHIFT key",
    16.05,
    8.04,
    1.88,
    1.08,
    17.35,
    9.31,
    WHITE_L,
    "the whole key: white",
    [("GLOB", "from above"), ("CDMD", "unlit, close up"), ("UPMID", "from above on another unit"), ("MAN22", "maker's render")],
    ["Dark grey letters on top."],
)
key(
    "key_browse",
    "BROWSE key",
    16.05,
    8.04,
    1.88,
    1.08,
    17.35,
    9.31,
    BLUE,
    "the whole key: blue",
    [("GLOB", "from above"), ("UPMID", "dim blue"), ("DARK", "lit in the dark"), ("MAN20", "maker's render")],
    ["Dark grey letters on top."],
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------------
usb_mouth = [[-4.55, 4.0], [4.55, 4.0], [4.55, -2.1], [2.63, -4.04], [-2.6, -4.04], [-4.5, -2.1]]
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(11.71, "REAR", "metal front", 0.2), hgt=ph(10.56, "REAR", "metal front", 0.2)),
    standard="usb_b_receptacle",
    dims=dict(
        behind_wall=ph(0.8, "CORNER", "read on the X1 in the same case", 0.4),
        body_depth=est(16.4, "standard part usb_b_receptacle", 0.4),
        mouth_w=est(8.45, "USB standard; 9.1 between the light rims on the photo", 0.1),
        mouth_h=est(7.78, "USB standard; 8.0 on the photo", 0.1),
        tongue_w=ph(5.6, "REAR", "", 0.2),
        tongue_h=ph(3.0, "REAR", "", 0.2),
    ),
    profile=dict(
        what="metal clad block with the usual mouth and tongue; own x to the right and own y down as seen from the rear",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(box=[11.71, 10.56, 16.4], r=0.4, at=[0, 0, -16.4]),
            dict(xy=usb_mouth, h=9, at=[0, 0, -8.88], cut=True),
            dict(
                xy=usb_mouth,
                holes=[[[round(x * 0.93, 2), round(y * 0.93, 2)] for x, y in usb_mouth]],
                h=8.5,
                at=[0, 0, -8.88],
                colour="#e8741c",
            ),
            dict(xy=[[round(x * 0.93, 2), round(y * 0.93, 2)] for x, y in usb_mouth], h=0.4, at=[0, 0, -8.88], colour="#c85a14"),
            dict(box=[5.63, 3.04, 8.4], at=[0, -0.35, -8.88], colour="#ff8c1a"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="tinned steel shell, orange plastic inside",
    colour="#b9b6ae",
    finish="dull metal frame round an orange mouth; upper corners of the mouth cut at 45 degrees",
    detail=["Tongue and lining are orange plastic (about #ff8c1a in the light, #8a3a20 in the shade inside)."],
    refs=[
        ("REAR", "straight on"),
        ("BEHIND", "orange lining, from above"),
        ("REARU", "on a used unit"),
        ("CORNER", "at an angle"),
    ],
    build=["Block with the mouth cut in and the tongue set back.", "Stand it 0.8 mm behind the wall."],
)
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=ph(7.43, "REAR", "", 0.2), hgt=ph(3.43, "REAR", "", 0.2)),
    standard="kensington_slot",
    dims=dict(depth_seen=est(3.0, "black inside", 1.0)),
    profile=dict(
        what="dark floor inside the opening of the rear wall",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[dict(box=[7.43, 3.43, 0.4], r=0.2, at=[0, 0, -3.4])],
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the plastic wall",
    colour="#050506",
    finish="black inside",
    refs=[("REAR", "straight on"), ("REARU", "on a used unit"), ("CORNER", "at an angle")],
    build=["Cut the opening into the rear wall (lower_tub), close it 3 mm inside with a black floor."],
    unknown=["whether a metal plate lies behind it"],
)

# ---- labels underneath --------------------------------------------------------------------------------------------------------------
# Layout of the words: millimetres from the upper left corner of the label, read with the rear edge of the unit up; h = height of the capitals
line = lambda text, u0, v0, u1, h, **kw: dict(text=text, box_mm=[u0, v0, u1, round(v0 + h, 2)], capital_mm=h, **kw)
P.part(
    "seal",
    "Round warranty seal over a screw",
    "label",
    dict(dia=ph(17.2, "UNDER1+UNDER2+UNDER3+UNDER4", "16.9 to 17.5 on four units", 0.4), h=est(0.1, "film", 0.05)),
    look=dict(type="label"),
    material="black film, white print",
    colour="#17171a",
    finish="satin; it shows as a dark disc, hardly lighter than the case",
    printed=dict(
        what="three lines of white condensed capitals round the middle of the disc; boxes count from the middle",
        color="#f0f0ee",
        lines=[
            line("WARRANTY", -5.35, -4.45, 5.35, 1.95),
            line("VOID IF", -3.7, -1.0, 3.7, 1.95),
            line("REMOVED", -4.8, 2.5, 4.8, 1.95),
        ],
        c="photo",
        src="UNDER1",
        tol=0.3,
    ),
    refs=[
        ("UNDER1", "black disc with white words"),
        ("UNDER4", "the same on another unit, larger"),
        ("UNDER2", "on another unit"),
        ("UNDER3", "scuffed, pressed in over the screw well"),
    ],
    build=["Thin black disc over the eighth screw well.", "Print three lines."],
)
P.part(
    "serial_label",
    "White serial label",
    "label",
    dict(
        w=ph(50.2, "UNDER1+LABELS", "50.1 to 51 on three units", 0.4),
        d=ph(15.2, "UNDER1+LABELS", "", 0.3),
        h=est(0.1, "paper label", 0.05),
        corner_r=ph(1.0, "LABELS", "", 0.3),
    ),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(
        what="black print in a plain upright sans serif; every unit has its own numbers: use made-up ones",
        color="#2a2a2c",
        lines=[
            line("TRAKTOR KONTROL F1 HW", 3.5, 3.07, 35.4, 1.75),
            line("Serial-No:", 3.5, 6.23, 14.0, 1.7),
            line("five groups of five figures with hyphens", 3.7, 10.1, 39.3, 1.55, made_up="00000-00000-00000-00000-00000"),
            line("five figures, turned: they read upward", 45.0, 2.73, 46.7, 6.57, rot_deg=-90, made_up="00000"),
        ],
        c="photo",
        src="LABELS",
        tol=0.15,
    ),
    refs=[
        ("LABELS", "enlarged, all words"),
        ("UNDER1", "place and size"),
        ("UNDER2", "on another unit, slightly turned"),
        ("UNDER3", "on a third unit, 5 mm further to the right of the unit"),
    ],
    build=["Flat label with the lines above and made-up numbers."],
)
P.part(
    "code_label",
    "White bar code label",
    "label",
    dict(
        w=ph(40.2, "UNDER1+LABELS", "", 0.3),
        d=ph(15.3, "UNDER1+LABELS", "", 0.3),
        h=est(0.1, "paper label", 0.05),
        corner_r=ph(1.0, "LABELS", "", 0.3),
    ),
    profile=dict(
        what="flat label with its bars",
        c="photo",
        src="LABELS",
        tol=0.3,
        solids=[dict(box=[40.2, 15.3, 0.1], r=1.0)]
        + [
            dict(
                box=[round(0.25 + 0.2 * (k * 7 % 4), 2), 8.2, 0.03],
                at=[round(-17.2 + 1.186 * k, 2), -1.25, 0.1],
                colour="#141414",
            )
            for k in range(30)
        ],
    ),
    look=dict(type="label"),
    material="cream white paper label",
    colour="#ecebe0",
    finish="satin",
    printed=dict(
        what="bar code with a line of letters and figures below it: every unit has its own number, use a made-up one",
        bars_box_mm=[2.2, 2.33, 37.6, 10.5],
        color="#1c1c1e",
        lines=[line("two letters, twelve figures, two letters", 5.96, 11.3, 33.9, 2.45, made_up="TF000000000000BA")],
        c="photo",
        src="LABELS",
        tol=0.15,
    ),
    refs=[("LABELS", "enlarged"), ("UNDER1", "place and size"), ("UNDER2", "on another unit")],
    build=["Flat label with a bar code and a made-up number."],
)
P.part(
    "type_label",
    "Black type label",
    "label",
    dict(
        w=ph(57.6, "UNDER1+LABELS", "", 0.3),
        d=ph(18.2, "UNDER1+LABELS", "", 0.3),
        h=est(0.1, "film label", 0.05),
        corner_r=ph(0.6, "LABELS", "", 0.3),
    ),
    look=dict(type="label"),
    material="black film label, white print",
    colour="#0d0d0e",
    finish="satin",
    printed=dict(
        what="white print in a narrow technical sans serif",
        read="upright with the rear edge of the unit up",
        color="#f2f2ee",
        lines=[
            line("Model: Traktor Kontrol F1", 0.85, 8.15, 15.5, 0.95),
            line("Controller Interface", 0.85, 10.3, 11.98, 0.95),
            line("Designed and engineered by", 0.85, 11.85, 17.15, 0.95),
            line("(maker's name and country: leave blank)", 0.85, 13.35, 24.8, 0.95),
            line("Manufactured in China", 0.85, 15.5, 14.1, 0.95),
            line("This device complies with part 15 of the FCC Rules", 29.15, 9.85, 52.3, 0.85),
            line("Operation is subject to the following conditions:", 29.15, 11.3, 51.0, 0.85),
            line("(1) This device may not cause harmful interference, and", 29.15, 12.7, 54.9, 0.85),
            line("(2) This device must accept any interference received,", 29.15, 14.15, 54.2, 0.85),
            line("including interference that may cause undesired operation", 29.15, 15.6, 56.3, 0.85),
        ],
        signs=[
            dict(what="CE sign", box_mm=[30.05, 2.4, 37.25, 7.65]),
            dict(what="FCC sign: leave blank", box_mm=[39.4, 2.4, 47.05, 7.7]),
            dict(what="crossed out bin with a bar below it", box_mm=[49.8, 1.2, 55.2, 8.8], bar_mm=[50.3, 7.65, 55.0, 8.75]),
        ],
        blank_zones=[
            dict(what="maker's sign", box_mm=[1.05, 1.7, 7.15, 6.2]),
            dict(what="maker's lettering", box_mm=[7.98, 3.2, 28.6, 4.5]),
        ],
        c="photo",
        src="LABELS",
        tol=0.15,
    ),
    refs=[("LABELS", "enlarged, all words"), ("UNDER1", "place and size"), ("UNDER2", "on another unit")],
    build=["Flat black label with white print; leave the maker's sign and lettering blank."],
)

# ---- supplied with the unit ----------------------------------------------------------------------------------------------------------
P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(dia=est(4.6, "read on the cable of the X1", 0.6), h=est(1500, "usual length; not stated", 400)),
    dims=dict(plug_a_w=est(12.0, "USB standard, metal part", 0.1), plug_b_w=est(8.0, "USB standard, metal part", 0.1)),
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
    refs=[("CABLE", "cables with both plugs"), ("BOX", "in the box")],
    build=["Loose accessory: left off in the normal view."],
    unknown=["length"],
)
sheet_holes = (
    [rect(x - HX, y - HY, 23.6, 20.7) for x in PX for y in PY]
    + [rect(x - HX, 264.92 - HY, 23.6, 9.9) for x in PX]
    + [rect(x - HX, y - HY, 17.9, 9.8) for x, y in SMALL.values()]
    + [disc(x - HX, y - HY, 9.2, 48) for x, y in KNOBS]
    + [rect(x - HX, 84.3 - HY, 4.0, 56.0) for x in SLOT]
    + [rect(92.5 - HX, 135.2 - HY, 40.5, 17.8)]
)
P.part(
    "overlay_sheet",
    "Overlay sheet with another print, three in the box",
    "panel",
    dict(
        w=est(119.0, "it covers the flat plate", 1.5),
        d=est(256.0, "it covers the flat plate between the end strips", 2.0),
        h=est(0.5, "thin stiff sheet, read on the X1", 0.2),
    ),
    profile=dict(
        what="thin sheet with an opening for every control",
        c="est",
        src="SHEET1",
        tol=1.5,
        solids=[dict(xy=rect(0, 0, 119, 256), holes=sheet_holes, h=0.5)],
    ),
    look=dict(type="panel"),
    material="plastic sheet",
    colour="#1b1b1c",
    finish="matt black, printed",
    refs=[
        ("SHEET1", "on the unit"),
        ("SHEET2", "second sheet on the unit"),
        ("SHEET3", "third sheet on the unit"),
        ("LAYING", "how thin it is"),
        ("BOX", "in the box"),
    ],
    build=["Loose accessory: left off in the normal view."],
)
P.part(
    "bag",
    "Bag that also serves as a stand",
    "other",
    dict(
        w=est(152, "bag of the X1, same case", 8),
        d=est(325, "bag of the X1, same case", 10),
        h=est(62, "bag of the X1, same case", 10),
    ),
    look=dict(type="other"),
    material="black ballistic nylon over a stiff shell, felt lining",
    colour="#141415",
    finish="woven",
    refs=[("BAG", "closed"), ("BAG2", "open")],
    build=["Sold separately: left off in the normal view."],
    unknown=["exact size"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------------
P.place("lower_tub", "case.tub", HX, HY, Z(-LOW), note="z = the two cross ridges underneath")
P.place("upper_shell", "case.shell", HX, HY, Z(-SH), parent="case.tub", note="z = its lower edge along the sides")
P.place("top_cover", "case.plate", HX, ph(146.82, "MIX+PADS", "", 0.1), Z(-1.3), parent="case.shell")
P.place("end_strip", "case.strip_rear", HX, ph(9.03, "MIX+CORNER", "", 0.15), Z(-0.1), parent="case.shell")
P.place("end_strip", "case.strip_front", HX, ph(284.97, "PADS", "", 0.15), Z(-0.1), rot=180, parent="case.shell")
for n, (x, y) in dict(
    rear_left=(19.85, 31.75), rear_right=(100.15, 31.75), front_left=(19.85, 262.5), front_right=(100.15, 262.5)
).items():
    P.place("foot", f"foot.{n}", ph(x, "UNDER1+UNDER2", "", 0.4), ph(y, "UNDER1+UNDER2+SIDE", "", 0.4), 0, parent="case.tub")
for i, (x, y) in enumerate(SCREWS_FLAT, 1):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER1+UNDER2", "", 0.4),
        ph(y, "UNDER1+UNDER2", "", 0.4),
        Z(-25.9 + 5.5 + 1.9),
        face="bottom",
        parent="case.tub",
        note="z = underside of the head, about 5.5 mm deep in its well",
    )
for i, (x, y) in enumerate(SCREWS_END, 4):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "UNDER1+UNDER2", "", 0.4),
        ph(y, "UNDER1+UNDER2", "", 0.4),
        Z(-24.95 + 4.6 + 1.9),
        face="bottom",
        parent="case.tub",
        note="in the slope under the end",
    )
P.place(
    "case_screw",
    "screw.bottom_8",
    ph(SEAL_SCREW[0], "UNDER1+UNDER4", "dent under the seal", 1.5),
    ph(SEAL_SCREW[1], "UNDER1+UNDER4", "dent under the seal", 1.5),
    Z(-25.9 + 5.5 + 1.9),
    face="bottom",
    parent="case.tub",
    note="covered by the warranty seal",
)
P.place(
    "seal",
    "label.seal",
    ph(31.4, "UNDER1+UNDER2", "differs by some mm from unit to unit", 2.0),
    ph(111.7, "UNDER1+UNDER2+UNDER3+UNDER4", "109 to 113.6 on four units", 2.5),
    Z(-25.9),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "serial_label",
    "label.serial",
    ph(60.0, "UNDER1+UNDER2", "one of three units has it at 64.9", 1.0),
    ph(201.7, "UNDER1+UNDER2", "", 0.6),
    Z(-25.9),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "code_label",
    "label.code",
    ph(60.0, "UNDER1+UNDER2", "", 1.0),
    ph(217.7, "UNDER1+UNDER2", "", 0.6),
    Z(-25.9),
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "type_label",
    "label.type",
    ph(60.3, "UNDER1+UNDER2", "", 0.6),
    ph(234.5, "UNDER1+UNDER2", "", 0.6),
    Z(-25.9),
    face="bottom",
    rot=180,
    parent="case.tub",
)


def put(part, id, spot, group, name, src=BA, tol=0.1, **kw):
    return P.put(
        part,
        id,
        (ph(spot[0], src, "joint solution of six photos", tol), ph(spot[1], src, "joint solution of six photos", tol)),
        group,
        name,
        **kw,
    )


w = lambda r, src="MIX", tol=0.1: Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    "photo",
    tol,
    "box round the letters",
)
WHITE, GREY, SIDEGREY = "#cfd6d8", "#6f7378", "#73767d"
print_word = lambda text, r, src, color=WHITE, **kw: P.text(text, w(r, src), color=color, **kw)
legend = lambda text, r, on: P.text(text, w(r, "GLOB"), color=PRINT, on=on)


def ring(centre, r1, r0, arcs, src, color=WHITE, **kw):
    x, y = centre
    P.print(
        "printed_arc",
        [x - r1, y - r1, x + r1, y + r1],
        src,
        centre=[x, y],
        r_outer=r1,
        r_inner=r0,
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        **kw,
    )


# four slots: filter knob, fader, four pads, stop key
SX = [(12.02, 42.82, 20.82, 45.38), (41.02, 42.88, 49.85, 45.4), (70.05, 42.88, 78.88, 45.4), (99.02, 42.9, 107.85, 45.45)]
CAPX, CAPY = [17.03, 46.04, 74.9, 103.87], [95.1, 103.45, 106.45, 106.65]  # as in the photos TEASER, BEHIND and LAST
for i in range(4):
    g, n = f"slot_{i + 1}", i + 1
    put("filter_knob", f"{g}.filter", KNOBS[i], g, f"Sample slot {n}: filter", label="FILTER")
    P.place(
        "filter_collar", f"{g}.filter_collar", ph(KNOBS[i][0], BA, "", 0.2), ph(KNOBS[i][1], BA, "", 0.2), H, parent="case.plate"
    )
    ring(KNOBS[i], 8.944, 8.076, [(3.3, 156.9), (202.5, 356.8)], "MIX")
    print_word("FILTER", SX[i], "MIX")
    dx = 29.0 * i
    put(
        "fader_cap",
        f"{g}.volume",
        (CAPX[i], CAPY[i]),
        g,
        f"Sample slot {n}: volume fader",
        src="TEASER+BEHIND+LAST",
        tol=0.3,
        orientation="vertical",
        slot=dict(x=SLOT[i], y0=56.79, y1=111.81, w=2.69),
        y_range=[61.87, 106.98],
        note="stands where it stood in the oblique review photos; it slides from y 61.9 to y 107.0",
    )
    P.place(
        "fader_body",
        f"inside.fader_{n}",
        ph(SLOT[i], "GLOB", "under its slot", 0.6),
        ph(84.3, "GLOB+MIX", "under its slot", 1.0),
        Z(-9.0),
        parent="case.shell",
    )
    P.place(
        "fader_lever",
        f"inside.fader_lever_{n}",
        ph(CAPX[i], "GLOB", "in the middle of its cap", 0.6),
        ph(CAPY[i], "TEASER+BEHIND+LAST", "in the middle of its cap", 0.6),
        Z(-2.6),
        parent=f"inside.fader_{n}",
        note="moves with the cap",
    )
    P.place(
        "dust_strip",
        f"inside.dust_strip_{n}",
        ph(SLOT[i], "USERTOP+GLOB", "under its slot", 0.6),
        ph(84.3, "USERTOP+GLOB", "under its slot", 1.5),
        Z(-1.8),
        parent="case.plate",
    )
    for r in (
        [4.95, 61.32, 14.3, 62.41],
        [18.77, 61.32, 28.12, 62.41],
        [4.95, 106.46, 14.3, 107.51],
        [18.77, 106.46, 28.12, 107.51],
        [13.69, 62.41, 14.3, 106.46],
        [18.77, 62.41, 19.37, 106.46],
    ):
        P.print("printed_fill", [round(r[0] + dx, 2), r[1], round(r[2] + dx, 2), r[3]], "MIX+GLOB", color=GREY)
    P.print(
        "printed_lines",
        [4.93 + dx, 67.93, 28.07 + dx, 101.01],
        "MIX+GLOB",
        points=[
            [round(a + dx, 2), y, round(b + dx, 2), y]
            for y in (68.2, 74.7, 81.2, 87.67, 94.15, 100.74)
            for a, b in ((4.93, 8.19), (24.83, 28.07))
        ],
        line_mm=0.54,
        color=GREY,
    )
    for j in range(4):
        put("pad", f"{g}.pad_{j + 1}", (PX[i], PY[j]), g, f"Sample slot {n}: pad {j + 1}", src="PADS+GLOB")
    put("stop_key", f"{g}.stop", (PX[i], 264.92), g, f"Sample slot {n}: stop", src="PADS")
# mode keys, display and encoder
NAMES = dict(
    sync=("SYNC", "MASTER", "Sync; with SHIFT: tempo master"),
    quant=("QUANT", "EDIT", "Quantise; with SHIFT: edit mode"),
    capture=("CAPTURE", "DELETE", "Capture mode; with SHIFT: delete mode"),
    shift=("SHIFT", None, "Shift"),
    reverse=("REVERSE", "COLOR", "Reverse mode; with SHIFT: colour mode"),
    type=("TYPE", "PITCH", "Type mode; with SHIFT: pitch mode"),
    size=("SIZE", "SPEED", "Size mode; with SHIFT: speed mode"),
    browse=("BROWSE", "MIDI", "Browse mode; with SHIFT: MIDI mode"),
)
KEYWORD = dict(
    sync=[13.0, 129.72, 19.98, 132.35],
    quant=[34.13, 129.75, 42.38, 132.38],
    capture=[53.92, 129.8, 66.29, 132.45],
    shift=[12.7, 149.92, 20.47, 152.5],
    reverse=[32.25, 150.0, 44.36, 152.62],
    type=[56.64, 150.0, 63.3, 152.6],
    size=[78.86, 150.0, 84.78, 152.58],
    browse=[97.7, 150.05, 109.15, 152.67],
)
for k, spot in SMALL.items():
    cap, sub, name = NAMES[k]
    put(
        dict(shift="key_shift", browse="key_browse").get(k, "key_mode"),
        f"modes.{k}",
        spot,
        "modes",
        name,
        src="GLOB",
        cap_text=cap,
        sublabel=sub,
    )
    legend(cap, KEYWORD[k], f"modes.{k}")
put("encoder_cap", "browse.encoder", ENC, "browse", "Browse encoder, push to load", src="GLOB+BEHIND")
P.place(
    "encoder_collar",
    "browse.collar",
    ph(ENC[0], "GLOB+BEHIND", "", 0.3),
    ph(ENC[1], "GLOB+BEHIND", "", 0.3),
    H,
    parent="case.plate",
)
P.place(
    "display_window",
    "browse.window",
    ph(MX, "GLOB+USERTOP", "middle of the straight part of its opening", 0.2),
    ph(MY, "GLOB+USERTOP", "", 0.2),
    Z(-1.5),
    parent="case.plate",
)
P.put(
    "display_module",
    "browse.display",
    (
        ph(81.6, "LITA+USERLIT+LITC", "middle between the two figures", 0.15),
        ph(135.6, "LITA+USERLIT+LITC", "middle of the figures", 0.2),
    ),
    "browse",
    "Display: page, tempo, mode",
    z_base=Z(-3.4 - FACE),
    inside=True,
)
P.put(
    "usb_b",
    "rear.usb",
    (ph(59.76, "REAR", "", 0.2), ph(Z(-9.55), "REAR", "9.55 below the flat plate", 0.4)),
    "rear",
    "USB",
    face="rear",
    face_y=1.0,
    label="USB",
)
P.put(
    "lock_slot",
    "rear.lock",
    (ph(18.42, "REAR", "", 0.2), ph(Z(-10.57), "REAR", "10.57 below the flat plate", 0.4)),
    "rear",
    "Lock slot",
    face="rear",
    face_y=0.4,
)
P.place("usb_cable", "loose.usb_cable", -60, 60, 0, shown=False, note="supplied with the unit")
for n in (1, 2, 3):
    P.place(
        "overlay_sheet",
        f"loose.overlay_sheet_{n}",
        -140 * n,
        HY,
        0,
        shown=False,
        note="supplied with the unit; lies on the flat plate when that layout is used",
    )
P.place("bag", "loose.bag", 240, HY, 0, shown=False, note="sold separately, or in a set")

# ---- 5. printing on the flat plate ---------------------------------------------------------------------------------------------------------
for t, bar, word in (
    ("MASTER", [8.39, 136.7, 24.57, 140.41], [11.26, 137.18, 21.58, 139.73]),
    ("EDIT", [30.15, 136.69, 46.31, 140.39], [35.28, 137.25, 41.1, 139.75]),
    ("DELETE", [51.9, 136.64, 68.06, 140.37], [55.23, 137.25, 64.76, 139.78]),
    ("COLOR", [30.15, 156.91, 46.3, 160.61], [33.85, 157.45, 42.5, 160.0]),
    ("PITCH", [51.9, 156.88, 68.05, 160.58], [56.1, 157.45, 63.9, 160.0]),
    ("SPEED", [73.66, 156.87, 89.82, 160.56], [77.56, 157.48, 86.04, 160.03]),
    ("MIDI", [95.45, 156.87, 111.6, 160.56], [100.63, 157.55, 106.5, 160.06]),
):
    P.print("printed_fill", bar, "GLOB", color=GREY, corner_r=0.62)
    print_word(t, word, "GLOB")
SIDES = [
    (
        "KEYLOCK",
        [3.12, 167.56, 6.9, 186.39],
        [3.68, 171.0, 6.28, 182.78],
        [113.1, 167.48, 116.85, 186.32],
        [113.72, 171.1, 116.32, 182.85],
    ),
    (
        "FX",
        [3.13, 190.17, 6.91, 209.06],
        [3.72, 197.98, 6.28, 201.02],
        [113.1, 190.12, 116.87, 208.97],
        [113.82, 198.0, 116.35, 201.08],
    ),
    (
        "MONITOR",
        [3.09, 212.81, 6.87, 231.74],
        [3.65, 216.12, 6.25, 228.18],
        [113.11, 212.75, 116.88, 231.63],
        [113.78, 216.15, 116.38, 228.22],
    ),
    (
        "PUNCH",
        [3.03, 235.51, 6.82, 254.46],
        [3.65, 240.3, 6.22, 249.37],
        [113.11, 235.42, 116.86, 254.32],
        [113.75, 240.27, 116.35, 249.35],
    ),
    (
        "STOP",
        [3.0, 260.92, 6.75, 269.06],
        [3.62, 261.45, 6.2, 268.15],
        [113.1, 260.83, 116.83, 268.96],
        [113.78, 261.45, 116.38, 268.08],
    ),
]
for t, lb, lw, rb, rw in SIDES:
    for bar, word in ((lb, lw), (rb, rw)):
        P.print("printed_fill", bar, "PADS", color=SIDEGREY, corner_r=0.62)
        P.print(
            "printed_text",
            word,
            "PADS",
            text=t,
            size_mm=round(word[2] - word[0], 2),
            text_size=round((word[2] - word[0]) / 0.716, 2),
            color=WHITE,
            rot_deg=-90,
            note="reads from the player's side upward: turned by 90 degrees to the left",
        )
# end strips and rear wall: only blank zones for sign, name and logo
P.brand([4.2, 4.47, 11.5, 11.8], "MIX", "round sign, white", level=2.8)
P.brand([13.45, 5.1, 57.55, 11.15], "MIX", "product line name in heavy square capitals, white", level=2.8)
P.brand([104.1, 3.6, 116.15, 12.25], "MIX", "maker logo, white", level=2.8)
P.brand([7.75, 282.95, 49.05, 289.0], "PADS", "model name in thin capitals, cooler grey (about #6a7075)", level=2.8)
P.brand([92.1, Z(-18.44), 113.25, Z(-3.46)], "REAR", "maker logo, light grey", face="rear")
P.text("USB", w([57.39, Z(-18.64), 62.04, Z(-16.53)], "REAR", 0.2), face="rear", color="#6b6c72")
P.print(
    "printed_fill",
    [16.76, Z(-18.39), 19.33, Z(-16.2)],
    "REAR",
    face="rear",
    color="#6b6c72",
    corner_r=0.25,
    note="padlock sign, body; the letter in it belongs to the maker of the lock: left out",
)
P.print(
    "printed_path",
    [17.2, Z(-16.3), 18.9, Z(-14.82)],
    "REAR",
    face="rear",
    points=[
        [17.4, Z(-16.25)],
        [17.4, Z(-15.6)],
        [17.65, Z(-15.2)],
        [18.05, Z(-15.02)],
        [18.45, Z(-15.2)],
        [18.7, Z(-15.6)],
        [18.7, Z(-16.25)],
    ],
    line_mm=0.4,
    color="#6b6c72",
    note="padlock sign, shackle",
)

# ---- 6. proof and words -----------------------------------------------------------------------------------------------------------------------
NOTE = "solved on printed marks and openings; a fifth of them kept out as the test"
UND = "solved together with five other phone photos on case corners, cross ridges, pads, screw wells and knobs; a fifth of the marks kept out as the test"
TOPS = "solved on the printed bars and on the tops of the knobs; a fifth of the bars kept out as the test"
for src, name, note in (
    ("MIX", "mixer", NOTE),
    ("GLOB", "global", NOTE),
    ("PADS", "pad", NOTE),
    ("TEASER", "teaser", NOTE),
    ("BEHIND", "behind", NOTE),
    ("LAST", "last", NOTE),
    ("SIDE", "side", "solved on edges of knobs, caps, end strips, pads and the desk line; desk level, from the left"),
    ("REAR", "rear", "solved on edges of knobs, end strip, pads and the desk line; desk level, from the rear"),
    (
        "CORNER",
        "corner",
        "solved on points of the right rear corner, the knob pointers and the socket; it shows the outline of the end strip",
    ),
    ("UNDER1", "under1", UND),
    ("UNDER2", "under2", UND),
    ("UNDER3", "under3", UND),
    ("UNDER4", "under4", UND),
    ("ENDR", "endr", UND),
    ("ENDL", "endl", UND),
    ("USERTOP", "usertop", TOPS),
    ("USERLIT", "userlit", TOPS),
    ("LITA", "litA", TOPS),
    ("LITB", "litB", TOPS),
    ("LITC", "litC", TOPS),
):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json", note=note)
P.gaps = [
    "No drawing with sizes was found: the maker's manuals hold renders only. All sizes are read from photos, scaled by the published width of 120 mm.",
    "No picture of the inside of an F1 was found (teardown, repair article, spare part): board, switches, frames and shafts are not listed as pieces, the faders only as an estimate. The X1 (first version) has the same case and its inside is in the X1 packet.",
    "Thickness of the end strips, the plate, the display window and the walls was not seen (estimates, all hidden).",
    "Labels underneath sit up to 3 mm apart from unit to unit.",
]
P.brief = dict(
    summary="Narrow black sixteen-pad controller, 120 x 294 mm, in the case of the X1: brushed aluminium top between two raised end strips, four fluted knobs with white pointers, four faders with white lines, eight milky mode keys, a smoked display window with an encoder in its round end, sixteen big milky pads lit in any colour and four stop keys.",
    start_from="Case, knobs and rear wall as in the X1 (first version) packet; compare the notes of both before copying.",
    new_shapes=[
        "raised end strip with a 45 degree slope",
        "tub with sunk side channels and sloped underside at both ends",
        "fader cap with a white insert over the top and both ends",
        "D-shaped display window round an encoder",
    ],
)
P.play = [
    "Each column is one sample slot: FILTER knob, volume fader, four pads, stop key.",
    "Pads trigger samples and show their colour; the display shows the page (P1 to P4) and values.",
    "SYNC, QUANT, CAPTURE, REVERSE, TYPE, SIZE and BROWSE switch modes; with SHIFT the word in the grey bar below counts.",
    "With SHIFT held the pad rows work as KEYLOCK, FX, MONITOR and PUNCH switches, as the grey bars at both sides say.",
    "Turn the encoder to browse or to change the value, push it to load or confirm.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
