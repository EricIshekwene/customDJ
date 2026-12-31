"""Traktor Kontrol Z1 (2013) packet. Run:  python3 tools/packet.py   (from the packet folder; needs the private raw folder, see sources.json)

How it was measured: the maker's own render from straight above gives every place and every print; a 3,508 px three-quarter render of the same model,
the straight-on renders of both ends and 14 real photos were solved with it as cameras (0.02 to 0.2 mm on the prints of the panel) and give the heights.
The case is the same as that of the sister unit X1 (first version), where its end was measured on a review photo; every corner of it was checked on the Z1.
Scale: 120 mm width. In this file x counts from the left edge, y from the rear edge, and Z(..) turns a height counted from the flat glossy
panel into millimetres above the desk."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "native-instruments-traktor-kontrol-z1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources --------------------------------------------------------------------------------------------------------------
MAN = "manual/traktor_kontrol_z1_manual_english_1119.pdf"
P.source("COVER", MAN, page=1, title="Manual p.1: maker's render, three-quarter view")
P.source("MREAR", MAN, page=20, title="Manual p.20: maker's render of the rear wall, all sockets named")
P.source("MPOWER", MAN, page=21, title="Manual p.21: power input, power supply 15 V, 1.2 A")
P.source("MMAIN", MAN, page=22, title="Manual p.22: the two main outputs enlarged")
P.source("MFRONT", MAN, page=23, title="Manual p.23: maker's render of the front wall with the headphone socket")
P.source("MTOP", MAN, page=24, title="Manual p.24: maker's render of the top with the names of all sections")
P.source("MFADER", MAN, page=29, title="Manual p.29: both channel faders and the crossfader")
P.source("TOPR", "reverb_hs2cuym7hppbeqacfv2k.jpg", title="Maker's render straight from above, 1600 px", tag="photo", tol=0.12)
P.source(
    "BIG", "digitaldjtips_NI_Traktor_Kontrol_Z1.png", title="Maker's render, three-quarter view from the front left, 3508 px"
)
P.source("HERO", "reverb_jcocdoauqiwggmgngrkg.jpg", title="Maker's render, three-quarter view, 800 px")
P.source("RREAR", "pcdn_TK_Z1_Rueckseite_L.jpg", title="Maker's render of the rear, straight on, 1200 px")
P.source("RFRONT", "pcdn_TK_Z1_Vorderseite_L.jpg", title="Maker's render of the front, straight on, 1200 px")
P.source("RLEFT", "pcdn_TK_Z1_Links_L.jpg", title="Maker's render from the front left, 760 px")
P.source("RRIGHT", "pcdn_TK_Z1_Rechts_L.jpg", title="Maker's render from the front right, 751 px")
P.source(
    "LINES",
    "mixxx_native_instruments_traktor_kontrol_z1.png",
    title="Line drawing of the top with numbers, in a DJ program's manual",
)
P.source("UA", "yimg_i-img1200x1200-179791665956772kcbju407.jpg", title="Used unit A, whole top at an angle, 1200 px")
P.source("UB", "yimg_i-img1200x1200-17979166599632rnahtq407.jpg", title="Used unit A, all knobs and keys from above, 1200 px")
P.source(
    "UC",
    "yimg_i-img1200x1200-17979166601677as1nk8407.jpg",
    title="Used unit A, front left corner: strip, panel edge, crossfader slot, 13 px per mm",
)
P.source("ULAB", "yimg_i-img1200x1200-17979166603860ammo2f407.jpg", title="Used unit A, labels underneath, 1200 px")
P.source("UACC", "yimg_i-img1200x1200-17979166607981js3mt4407.jpg", title="Used unit A, power supply, cables and papers, 1200 px")
P.source("BSET", "yimg_i-img640x480-17946391040231dzhoub238.jpg", title="Used unit B with its stand and bag, 640 px")
P.source("BSIDE", "yimg_i-img640x480-17946391040282xrtzxx238.jpg", title="Used unit B, right side at desk level, 640 px")
P.source("BFAD", "yimg_i-img640x480-17946391040338gjeiro238.jpg", title="Used unit B, faders close up, 640 px")
P.source("BBOT", "yimg_i-img640x480-17946391040389wc7lxp238.jpg", title="Used unit B, whole underside, 640 px")
P.source("BLAB", "yimg_i-img640x480-17946391040445cflyvw238.jpg", title="Used unit B, labels underneath, 640 px")
P.source("BSET2", "yimg_i-img640x480-17946391040503c9kj43238.jpg", title="Used unit B, stand and bag, second view, 640 px")
P.source("BKNOB", "yimg_i-img640x480-17946391040557ssavis238.jpg", title="Used unit B, knobs from the right rear, 640 px")
P.source("HTOP", "imageflux_20250808_120132.jpg", title="Used unit C, whole unit from the front, 1280 px")
P.source("HFRONT", "imageflux_20250808_120138.jpg", title="Used unit C, front wall with the headphone socket, 1280 px")
P.source("HREAR", "imageflux_20250808_120149.jpg", title="Used unit C, rear wall with all sockets, 1280 px")
P.source("HPAPER", "imageflux_20250808_131632.jpg", title="Used unit C, papers, stickers and USB cable, 1280 px")
P.source("HPSU", "imageflux_20250808_131737.jpg", title="Used unit C, power supply with plug adapters, 1280 px")
P.source("KBOT", "imageflux_355e562a8adfbdff6d611f622486cb45.jpg", title="Used unit D, underside straight from below, 1280 px")
P.source("KREAR", "imageflux_45fc9ab37f2d69137e3cf553f11bde51.jpg", title="Used unit D, rear wall, 1280 px")
P.source("KTOP", "imageflux_6d66e32f12758e81a14002849ca0f674.jpg", title="Used unit D, whole top, 1280 px")
P.source("KFRONT", "imageflux_97ef6f58d2a3679bf09921cf7dc1383f.jpg", title="Used unit D, front wall, 1280 px")
P.source(
    "KPSU", "imageflux_aea77b0095a269a2302982c61a63b835.jpg", title="Used unit D, power supply, plug adapters, cable, 1280 px"
)
P.source("KBAG", "imageflux_2156c714a56d04e048956c468cf9773b.jpg", title="Used unit D, bag, 1280 px")
P.source("EREAR", "reverb_0c57e027-aa02-433c-8843-c0c6c69e6224.jpg", title="Used unit E, rear wall, 400 px")
P.source("FREAR", "reverb_d94ab6d6-9830-452a-a1a1-9117616abae7.jpg", title="Used unit F, rear wall, 400 px")
P.source("FCOR", "reverb_d9f292ad-4205-4a3e-945e-521223364973.jpg", title="Used unit F, front corner, 400 px")
P.source("FSIDE", "reverb_61ccaa82-174a-45c8-a0b9-ac3c1f2afd4b.jpg", title="Used unit F, side at an angle, 400 px")
P.source("GC", "guitarcenter_H98029000000000-00-600x600.jpg", title="Maker's render, three-quarter view, 600 px")
P.source("FSIDE2", "reverb_2ca3067d-89f6-4450-be1b-279a19d57118.jpg", title="Used unit F, right side at an angle, 400 px")
P.source("ITOP", "marktplaats_30a40343-f0ab-42af-8481-4dd95f57cae6.jpg", title="Used unit I, whole top at an angle, 1600 px")
P.source(
    "SET1",
    "kleinanzeigen_f5aca0dd-9bfe-409d-8f57-420281cc5554.jpg",
    title="Used unit K between F1 and X1 MK2, from above, 960 px",
)
P.source(
    "SET3", "kleinanzeigen_bd7c2ea0-62e0-4554-9fe7-e9a8af003776.jpg", title="Used unit K between F1 and X1 MK2, whole top, 960 px"
)
P.source("GTOP", "reverb_9d0b4b4c-6ab7-4363-9740-07665ddc7d65.jpg", title="Used unit G, whole top, 800 px")
P.source(
    "MPTOP", "marktplaats_0a67f14e-2742-40e3-83bb-d28c91c17d7f.jpg", title="Used unit H, whole top straight from above, 1262 px"
)
P.source("LIT", "pcdn_traktor-kontrol-x1-and-z1.jpg", title="Unit lit in the dark beside an X1, 360 px")
X = "https://cdn.mos.cms.futurecdn.net/8c1a895684bc96bd6842b8e5577456b3.jpg"
P.source(
    "X1END",
    url=X,
    title="Sister unit X1, same case: rear left corner with the outline of the end, 1863 px",
    kind="photo",
    tag="photo",
    tol=0.2,
)
P.source(
    "X1SIDE",
    url="https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2010/01/Traktor_Kontrol_X1_und_Maschine_Designvergleich_Bauhoehe.jpg",
    title="Sister unit X1, same case: left end at desk level, 2948 px",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "X1UNDER",
    url="https://i.ebayimg.com/images/g/0tQAAeSw3RNprhG8/s-l1600.jpg",
    title="Sister unit X1, same tub: underside with pads and screws, 1600 px",
    kind="photo",
    tag="photo",
    tol=0.3,
)
P.source(
    "X1IN",
    url="https://s11234.pcdn.co/wp-content/uploads/2013/10/open-the-controller.jpg",
    title="Sister unit X1 opened: board in the lower tub, upper shell, screws",
    kind="photo",
    tag="photo",
    tol=1.0,
)
P.source(
    "X1KNOB",
    url="https://djworx.com/wp-content/uploads/2020/05/native-instruments-kontrol-x1_5161345122_o-scaled.jpg",
    title="Sister unit X1, same medium knob enlarged, 2048 px",
    kind="photo",
    tag="photo",
    tol=0.2,
)

ph = lambda v, src, how, tol: photo(v, src, how, tol)
JOINT = "TOPR+BIG+UB"  # joint solution of the renders and the real photos

# ---- 2. body -----------------------------------------------------------------------------------------------------------------
W, D = ph(120.0, "TOPR", "it sets the scale; the published width", 0.3), ph(
    294.0, "TOPR+UA+BIG", "293.2 to 294.4 measured at the scale of the width", 0.6
)
H = ph(
    30.0,
    "RREAR+RFRONT",
    "sole of the pads to the glossy panel: 29.95 and 30.06 on the two straight end renders, 30.0 on the sister unit X1",
    0.4,
)
FOOT = ph(3.5, "RREAR+X1SIDE", "sole of the pads below the floor they are glued to", 0.4)
LIP = ph(3.2, "BIG+X1SIDE", "flat of the raised end strips above the glossy panel", 0.15)
Z = lambda t: round(float(H) + t, 2)  # height above the desk of a point t mm above the glossy panel
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol Z1 (first version, 2013)",
    maker="Native Instruments GmbH, Berlin; made in China (type label)",
    category="mixer",
    list_category="mixer",
    decks=2,
    year_released=2013,
    status="discontinued",
    naming='Show as "in the style of a small two-channel mixer controller"; never as the maker\'s product.',
    colours=["black"],
    not_to_be_mixed_up_with="Traktor Z1 MK2 (2024: another case with a display, 129 x 323 mm)",
)
PROFILE = [(0, 0.5), (0, 1.1), (0.65, 2.55), (2.1, 3.2), (15.1, 3.2), (17.3, 1.0), (18.2, 0.55), (18.5, 0)]
side_line = [[y, Z(z)] for y, z in PROFILE] + [[294 - y, Z(z)] for y, z in reversed(PROFILE)]
under_line = [
    [293.1, Z(-21.0)],
    [289.9, Z(-22.1)],
    [277.0, Z(-25.9)],
    [274.6, Z(-26.95)],
    [19.4, Z(-26.95)],
    [17.0, Z(-25.9)],
    [4.1, Z(-22.1)],
    [0.9, Z(-21.0)],
]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.4, "the corners of panel and case look sharp in every photo", 0.3),
    published=dict(width_mm=120, depth_mm=294, height_mm=52),
    measured=dict(
        end_strip_top_above_desk_mm=H + LIP,
        overall_height_mm=ph(50.8, "BIG+RREAR", "white pointer ribs of the seven medium knobs", 0.4),
        flat_bottom_above_desk_mm=ph(4.15, "RREAR+BBOT", "field between the cross ridges", 0.5),
        end_profile_yz=side_line + under_line,
        note="seen from its end the case is the same at the rear and at the front, mirrored about y 147; it is the case of the sister unit X1",
    ),
    feet=dict(
        count=4,
        size_mm=[30.0, 22.4],
        centres_mm=[[20.3, 31.9], [99.7, 31.9], [20.3, 262.1], [99.7, 262.1]],
        note="flat textured rubber pads, one near each corner",
    ),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#0b0c0e",
        top_color="#0b0c0e",
        legend_color="#eef0f0",
        legend_dim_color="#93a4b1",
        top_roughness=0.06,
        top_metalness=0.0,
        body_roughness=0.6,
        profile_yz=side_line + under_line,
    ),
)
P.materials = [
    dict(
        part="flat top panel",
        material="clear plastic with black print behind it (est)",
        finish="high gloss, shows scratches and dust",
        color="#0b0c0e",
        src="UC+UA",
    ),
    dict(
        part="end strips",
        material="aluminium, black anodised",
        finish="very fine brushing from left to right",
        color="#27282c",
        src="UC",
    ),
    dict(part="upper shell and lower tub", material="ABS (est)", finish="fine matt grain", color="#1c1c1d", src="HREAR+KREAR"),
    dict(
        part="ON keys",
        material="milky translucent plastic",
        finish="satin, dark print on top; blue when lit",
        color="#e6e2d2",
        src="UB",
    ),
    dict(part="knob caps", material="plastic with a rubber skin", finish="matt, slightly rough", color="#26282b", src="UB"),
]
P.specs = dict(
    power="USB bus, or the power supply 15 V, 1.2 A (needed with an iPad)",
    connection="USB 2.0, type B socket",
    audio="built-in 24 bit sound card: main out on two RCA sockets, headphones on a 3.5 mm socket",
    controls="13 knobs, 2 channel faders, crossfader, 5 lit keys",
    lights="blue under ON and the round cue keys, white round the word on MODE, two level meters of 7 lights (5 blue, 2 amber)",
)
P.io = [
    dict(panel="rear", what="power input 15 V, 1.2 A", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MAIN OUT, RCA", count=2),
    dict(panel="rear", what="lock slot", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
]
P.check("depth, scale set by the width of 120 mm alone (mean of three pictures)", 293.3, 294.0, "TOPR+UA+BIG", 1.0)
P.check("overall height, desk to the pointer ribs of the medium knobs", 50.8, 52.0, "BIG+RREAR", 3.0)
P.check("headphone socket, bore for the 3.5 mm plug named in the manual", 3.6, 3.5, "RFRONT", 5.0)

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


# lower tub. Heights in this list count from the glossy panel; LOW turns them into heights above the lowest point of the tub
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
        [20.2, -26.0],
        [43.3, -26.0],
        [44.0, -27.0],
        [46.0, -27.0],
        [49.8, -25.9],
    ],
    1,
    1.6,
)
seam = [[0.1, 0.5], [14.25, 0.25], [16.75, -2.85]]  # joint between tub and upper shell, seen from the end
tub = mirror_y(up(rear_bottom)) + [[HY - y, z + LOW] for y, z in seam] + [[y - HY, z + LOW] for y, z in reversed(seam)]
channel = mirror_y(up([[3.3, 1.2], [3.4, -18.2], [4.0, -19.0], [7.0, -20.1], [14.6, -22.3], [17.5, -22.95], [19.5, -23.1]]))
room = mirror_y(up([[2.9, 1.5], [3.3, -18.9], [5.2, -20.2], [10.9, -21.9], [17.4, -23.8], [20.0, -24.4]]))
SCREWS_FLAT = [(39.6, 187.5), (79.95, 187.4), (79.9, 100.0)]
SCREWS_END = [(13.6, 13.0), (106.4, 13.0), (13.5, 281.0), (106.5, 281.0)]
HIDDEN_SCREW = (40.0, 98.0)
at = lambda x, y, z: [round(x - HX, 2), round(y - HY, 2), round(z + LOW, 2)]
bosses = [dict(cyl=[11.4, 9.0], at=at(x, y, -25.0)) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]] + [
    dict(cyl=[11.4, 7.6], at=at(x, y, -22.8)) for x, y in SCREWS_END
]
wells = [dict(cyl=[8.5, 5.5 + 1.4], at=at(x, y, -27.4), cut=True) for x, y in SCREWS_FLAT + [HIDDEN_SCREW]] + [
    dict(cyl=[8.5, 7.5], at=at(x, y, -26.6), cut=True) for x, y in SCREWS_END
]
# sockets: x as on the top, height of the middle counted from the glossy panel
DC, USB, RCA2, RCA1, LOCK, PHONES = (79.25, -9.25), (60.05, -9.0), (43.65, -7.9), (28.65, -7.9), (12.0, -9.8), (98.95, -11.9)
walls = [
    dict(box=[9.9, 9, 11.8], r=0.4, at=at(DC[0], 1.5, DC[1] - 5.9), cut=True),
    dict(box=[13.5, 9, 11.6], r=0.4, at=at(USB[0], 1.5, USB[1] - 5.8), cut=True),
    dict(cyl=[13.4, 9], at=at(RCA2[0], -3, RCA2[1]), axis=[0, 1, 0], cut=True),
    dict(cyl=[13.4, 9], at=at(RCA1[0], -3, RCA1[1]), axis=[0, 1, 0], cut=True),
    dict(box=[8.1, 9, 3.6], r=0.2, at=at(LOCK[0], 1.5, LOCK[1] - 1.8), cut=True),
    dict(cyl=[11.0, 9], at=at(PHONES[0], 288, PHONES[1]), axis=[0, 1, 0], cut=True),
]
P.part(
    "lower_tub",
    "Lower tub: floor, end walls and side walls",
    "chassis",
    dict(w=W, d=D, h=ph(27.5, "BIG+X1END", "from the two cross ridges underneath to the joint line on the end walls", 0.4)),
    dims=dict(
        end_wall_lean_deg=ph(1.8, "BIG+X1END", "leans in on its way down: 0.7 mm over 20", 0.4),
        lower_corner_y=ph(0.85, "BIG+X1END", "sharp lower corner of the end wall, from the outer edge", 0.4),
        lower_corner_below_panel=ph(21.4, "BIG+RFRONT", "", 0.4),
        end_slope_deg=ph(16.4, "BIG+X1END", "slope under each end, from the corner to the first ridge", 0.6),
        ridge_1_y=ph(19.2, "BIG+BBOT", "first cross ridge underneath, from the outer edge", 0.5),
        ridge_2_y=ph(46.5, "BBOT+KBOT", "second cross ridge underneath, from the outer edge", 1.5),
        floor_below_panel=ph(25.9, "BIG+BSIDE", "flat field between the ridges", 0.3),
        channel_depth=ph(
            3.4, "BIG+X1END", "both side walls are sunk by so much: 2.75 on the render, 3.6 on the sister unit's photo", 0.7
        ),
        channel_lower_edge_below_panel=ph(22.9, "BIG+BSIDE", "", 0.4),
        channel_end_y=ph(3.7, "BIG", "end arm between the outer edge and the channel", 0.4),
        dc_opening_w=ph(9.9, "RREAR+HREAR", "", 0.5),
        dc_opening_h=ph(11.8, "RREAR+HREAR", "", 0.4),
        usb_opening_w=ph(13.5, "RREAR+HREAR", "", 0.3),
        usb_opening_h=ph(11.6, "RREAR+HREAR", "", 0.3),
        rca_opening_dia=ph(13.4, "RREAR+HREAR", "13.1 to 13.9", 0.4),
        rca_opening_pitch=ph(15.0, "RREAR+HREAR", "", 0.2),
        lock_opening_w=ph(8.1, "RREAR+HREAR", "", 0.3),
        lock_opening_h=ph(3.6, "RREAR+HREAR", "", 0.2),
        phones_opening_dia=ph(11.0, "RFRONT+HFRONT", "", 0.3),
        screw_well_dia=ph(8.5, "X1UNDER+KBOT", "same tub as the sister unit", 0.5),
        screw_well_depth=ph(5.5, "X1UNDER", "sister unit, to the screw heads", 1.5),
        inside_w=ph(109.4, "X1IN", "sister unit: the board fills the room between the side walls", 1.2),
        floor=est(1.6, "usual wall of a moulded tub", 0.6),
        lower_side_edge_r=est(1.0, "as on the sister unit", 0.5),
        lower_corner_r=est(2.2, "as on the sister unit, seen from the rear", 0.6),
    ),
    profile=dict(
        what="seen from its end [y, height above the lowest ridge], pulled across the width; side channels, room, screw wells and sockets cut out",
        base="the two cross ridges underneath, 3.0 mm above the desk",
        c="photo",
        src="BIG+X1END+BBOT",
        tol=0.4,
        solids=[
            dict(pts=tub, d=120, turn=90),
            dict(pts=channel, d=4.4, turn=90, at=[-58.8, 0, 0], cut=True),
            dict(pts=channel, d=4.4, turn=90, at=[58.8, 0, 0], cut=True),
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
        "Rear and front end are the same shape, mirrored. The rear wall has the power input, USB, two RCA sockets and the lock slot, the front wall only the headphone socket.",
        "Both long sides are sunk between an arm at each end and a lower rim about 3 mm high; the upper edge of the channel is the upper shell.",
        "Underneath: a slope at each end, a ridge, a field for the rubber pads, a second ridge, then the flat bottom.",
        "Eight screw wells: four in the slopes under the ends, four in the flat bottom. One of these (x 40, y 98) is covered by a round seal.",
        "A raised outline of the maker's sign lies at x 25 to 95, y 129 to 181.5 underneath: maker lettering, leave the field plain.",
    ],
    refs=[
        ("BIG", "front end, left side and outline of the case"),
        ("BBOT", "whole underside"),
        ("KBOT", "underside straight from below"),
        ("BSIDE", "right side with the channel"),
        ("HREAR", "rear wall with its openings"),
        ("HFRONT", "front wall"),
        ("X1END", "same case: outline of the end"),
        ("X1IN", "same tub from inside"),
    ],
    build=[
        "Pull the end outline across the 120 mm width.",
        "Cut the two side channels.",
        "Hollow it from above (109.6 mm wide).",
        "Set the screw posts on the floor and drill the wells from below.",
        "Cut the five openings of the rear wall and the round one of the front wall.",
        "Round the lower side edges by about 1 mm and the lower corners of the end walls by about 2 mm.",
    ],
    unknown=["ribs on the floor", "exact wall thickness"],
)

# ---- the places of all controls: the upper shell and the panel need them for their openings ------------------------------------------
SMALL = {"gain_a": (20.75, 32.02), "gain_b": (99.19, 32.02), "cue_vol": (60.01, 72.78), "cue_mix": (60.01, 99.87)}
MEDIUM = {
    "hi_a": (20.75, 59.1),
    "mid_a": (20.74, 86.39),
    "low_a": (20.76, 113.43),
    "main": (60.02, 32.12),
    "hi_b": (99.19, 59.1),
    "mid_b": (99.19, 86.39),
    "low_b": (99.19, 113.43),
}
LARGE = {"filter_a": (20.83, 144.42), "filter_b": (99.2, 144.42)}
KNOBS = {**SMALL, **MEDIUM, **LARGE}
KEY_ON = {"on_a": (20.7, 167.5), "on_b": (99.1, 167.5)}
KEY_MODE = (60.1, 167.5)
CUE = {"cue_a": (48.37, 124.42), "cue_b": (71.5, 124.4)}
SLOT_A, SLOT_B, SLOT_X = (
    dict(x=20.78, y0=187.3, y1=238.7, w=3.2),
    dict(x=99.18, y0=187.3, y1=238.7, w=3.2),
    dict(y=259.52, x0=35.8, x1=83.6, w=3.2),
)
rect = lambda x, y, w, d: [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
disc = lambda x, y, r, n=32: [
    [round(x + r * math.sin(2 * math.pi * i / n), 3), round(y - r * math.cos(2 * math.pi * i / n), 3)] for i in range(n)
]
holes = (
    [disc(x - HX, y - HY, 5.2) for x, y in KNOBS.values()]
    + [rect(x - HX, y - HY, 17.6, 9.4) for x, y in [*KEY_ON.values(), KEY_MODE]]
    + [disc(x - HX, y - HY, 4.9) for x, y in CUE.values()]
)
holes += [rect(s["x"] - HX, (s["y0"] + s["y1"]) / 2 - HY, 4.4, 53.4) for s in (SLOT_A, SLOT_B)] + [
    rect((SLOT_X["x0"] + SLOT_X["x1"]) / 2 - HX, SLOT_X["y"] - HY, 49.8, 4.4)
]
SH = 2.95  # lower edge of the upper shell, below the panel's face
PANEL = 1.2
shell_end = [
    [0.45, 0.5],
    [0.5, 1.0],
    [1.1, 2.15],
    [2.25, 2.65],
    [14.9, 2.65],
    [17.05, 0.5],
    [18.1, 0.05],
    [18.6, -1.25],
    [18.6, -2.95],
    [16.75, -2.95],
    [14.25, 0.25],
]
P.part(
    "upper_shell",
    "Upper shell: frame under the glossy panel with a box rib at each end",
    "panel",
    dict(w=W, d=D, h=ph(5.6, "BIG+X1END", "from its lower edge along the sides to its top under the end strips", 0.4)),
    dims=dict(
        lower_edge_below_panel=ph(2.8, "BIG", "along the side channel", 0.3),
        end_step_y=ph(14.0, "BIG", "the lower edge steps down between y 14.0 and 16.8 from each end", 0.4),
        slab=est(1.75, "what is left between the panel and the lower edge", 0.4),
        key_hole_w=est(17.6, "a little wider than the slot in the panel, it is not seen from above", 0.5),
        key_hole_d=est(9.4, "a little deeper than the slot in the panel", 0.5),
        rib_w=est(1.1, "ribs underneath as on the sister unit", 0.4),
    ),
    profile=dict(
        what="a slab with an opening for every key, shaft and fader [x, y from its middle], and a rib at each end [y from the middle, height]",
        base="lower edge along the sides, 27.05 mm above the desk",
        c="photo",
        src="BIG+X1END",
        tol=0.4,
        solids=[
            dict(xy=rect(0, 0, 120, 257.4), holes=holes, h=1.75),
            dict(pts=[[y - HY, round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
            dict(pts=[[HY - y, round(z + SH, 3)] for y, z in shell_end], d=120, turn=90),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1f1f21",
    finish="fine matt grain",
    detail=[
        "It is seen as a dark band about 2 mm high under the panel along both sides and as the cheek below each end strip.",
        "Underneath it will have ribs and screw posts as the sister unit has; no picture of the Z1 shows them.",
    ],
    refs=[
        ("BIG", "band along the left side, step and cheek at the front end"),
        ("UC", "cheek at the front left corner"),
        ("BSIDE", "right side"),
        ("X1END", "same shell: band, step and cheek"),
        ("X1IN", "same shell from below"),
    ],
    build=[
        "Slab 120 x 257.4 with the openings.",
        "Box rib at each end that carries the end strip.",
        "Ribs and posts underneath if the inside is to be shown.",
    ],
    unknown=["thickness of the slab", "ribs and posts underneath"],
)
outer = [[0, 0.5], [0, 1.1], [0.2, 1.75], [0.65, 2.55], [1.25, 3.0], [2.1, 3.2], [15.1, 3.2], [17.3, 1.0], [18.2, 0.55]]
inner = [[18.2, 0.05], [17.0, 0.5], [14.9, 2.7], [2.25, 2.7], [1.2, 2.3], [0.6, 1.5], [0.5, 1.05], [0.5, 0.5]]
P.part(
    "end_strip",
    "Raised end strip, brushed aluminium",
    "panel",
    dict(
        w=W,
        d=ph(18.2, "BIG+X1END", "from the outer edge to the dark slit before the panel", 0.2),
        h=ph(3.15, "BIG+X1SIDE", "", 0.2),
    ),
    dims=dict(
        flat_y0=ph(1.9, "BIG+X1END", "end of the rounded outer edge", 0.3),
        flat_y1=ph(14.6, "BIG+X1END", "start of the slope down to the panel: 14.1 on the render, 15.1 on the sister unit", 0.5),
        foot_of_slope_y=ph(17.7, "BIG+X1END", "", 0.4),
        lip_h_at_foot=ph(0.55, "BIG+X1END", "edge at the slit, above the panel", 0.2),
        sheet=est(0.5, "the edge is not seen anywhere", 0.3),
        slit_to_panel=ph(0.4, "UC+BIG", "dark slit", 0.2),
    ),
    profile=dict(
        what="seen from its end [y from its middle, height], pulled along the width; the outer edge is on the left (rear strip)",
        base="0.05 mm above the glossy panel",
        c="photo",
        src="BIG+X1END",
        tol=0.25,
        solids=[dict(pts=[[round(y - 9.1, 3), round(z - 0.05, 3)] for y, z in outer + inner], d=120, turn=90)],
    ),
    look=dict(type="plate"),
    material="aluminium, black anodised",
    colour="#27282c",
    finish="very fine brushing along the width, satin; the outer edge is polished smooth",
    detail=[
        "The same piece at the rear and, turned round, at the front.",
        "Rounded outer edge, flat top, 45 degree slope down to a narrow foot, then a dark slit before the glossy panel.",
        "Printed in light grey: maker sign and product name; leave these zones blank.",
    ],
    refs=[
        ("UC", "front strip and its corner at 13 px per mm"),
        ("BIG", "outline of the front strip"),
        ("X1END", "same strip: outline from the rear left corner"),
        ("UB", "rear strip"),
    ],
    build=["Pull the outline along the width.", "Place it at the rear, and once more turned by 180 degrees at the front."],
    unknown=["thickness of the metal"],
)
P.part(
    "top_cover",
    "Top cover: flat glossy panel",
    "plate",
    dict(
        w=W,
        d=ph(257.2, "TOPR+BIG", "between the two dark slits", 0.4),
        h=ph(1.2, "BIG", "light edge along the left side", 0.2),
        corner_r=est(0.3, "looks sharp", 0.2),
    ),
    dims=dict(
        rear_edge_y=ph(18.4, "TOPR+BIG", "", 0.3),
        front_edge_y=ph(275.6, "TOPR+BIG", "", 0.3),
        shaft_hole_dia=est(10.4, "covered by the skirt of the knob; dark collar in the gap", 0.8),
    ),
    look=dict(type="plate"),
    material="clear plastic with black print behind it (est)",
    colour="#0b0c0e",
    finish="piano black, high gloss: it mirrors the knobs",
    detail=[
        "One flat sheet from side to side; the level meters shine through it and cannot be seen when they are off.",
        "All words, rings and scales are printed white, FX in orange; a dark blue-grey field lies behind the headphone controls.",
        "On used units it is full of fine scratches.",
    ],
    refs=[
        ("TOPR", "outline, openings and print"),
        ("UB", "gloss, print and openings on a real unit"),
        ("UC", "its front edge and the crossfader slot enlarged"),
        ("BIG", "light edge along the left side"),
        ("MPTOP", "whole panel of a real unit straight from above"),
    ],
    build=[
        "Flat sheet 120 x 257.2 x 1.2 mm.",
        "Cut the three key slots, two round key holes, three fader slots and 13 shaft holes from assembly.json.",
        "Print on its face; mirror finish.",
    ],
    unknown=["whether the print lies on its face or behind it"],
)
P.part(
    "foot",
    "Rubber pad",
    "foot",
    dict(
        w=ph(30.0, "KBOT+BBOT", "where it meets the floor", 0.6), d=ph(22.4, "KBOT+BBOT", "where it meets the floor", 0.4), h=FOOT
    ),
    dims=dict(
        sole_w=ph(29.0, "KBOT", "", 0.4), sole_d=ph(21.6, "KBOT", "", 0.4), sole_edge_r=est(1.2, "as on the sister unit", 0.4)
    ),
    profile=dict(
        what="rounded block, heights from the desk up",
        base="sole",
        c="photo",
        src="KBOT",
        tol=0.4,
        inset=[[1.1, 0], [0.7, 0.2], [0.5, 0.6], [0.4, 1.2], [0, 3.5]],
    ),
    look=dict(type="foot"),
    material="foam-like rubber",
    colour="#161617",
    finish="matt with a fine pressed texture",
    refs=[
        ("KBOT", "all four from below"),
        ("BBOT", "all four at an angle"),
        ("RREAR", "both rear pads from the rear"),
        ("HFRONT", "both front pads"),
    ],
    build=["Rounded block, lower edges rounded by about 1.2 mm."],
)
HEAD = [[0, 0], [2.45, 0], [2.45, 0.7], [1.9, 1.5], [1.0, 1.85], [0, 1.9]]
P.part(
    "case_screw",
    "Case screw, black, cross recess",
    "screw",
    dict(dia=ph(4.9, "X1UNDER+BBOT", "head in its well, sister unit 4.7 to 5.2", 0.5), h=est(1.9, "low round head", 0.4)),
    dims=dict(
        length=ph(10.5, "X1IN", "sister unit, scaled by the board beside it", 1.5), thread_dia=est(2.6, "half the head", 0.4)
    ),
    profile=dict(
        what="round head with a cross recess, shank behind it",
        c="photo",
        src="X1IN",
        tol=0.6,
        solids=[
            dict(rz=HEAD),
            dict(box=[2.6, 0.7, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.7, 2.6, 2], at=[0, 0, 0.9], cut=True),
            dict(cyl=[2.6, 10], at=[0, 0, -10]),
        ],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0f0f10",
    finish="black, cross recess",
    refs=[
        ("BBOT", "front pair of heads in their wells"),
        ("KBOT", "all wells"),
        ("X1IN", "same screws taken out of the sister unit"),
    ],
    build=["Low round head with a cross recess, deep in its well."],
    unknown=["thread"],
)
P.part(
    "case_screw_lobe",
    "Case screw, black, six-lobe recess",
    "screw",
    dict(dia=ph(4.9, "ULAB", "head in its well", 0.6), h=est(1.9, "low round head", 0.4)),
    dims=dict(
        length=est(10.5, "as the other case screws", 2.0),
        thread_dia=est(2.6, "half the head", 0.4),
        recess_dia=ph(2.8, "ULAB", "points of the star", 0.4),
    ),
    profile=dict(
        what="round head with a six-lobe recess, shank behind it",
        c="photo",
        src="ULAB",
        tol=0.6,
        solids=[dict(rz=HEAD)]
        + [
            dict(
                cyl=[0.8, 2],
                at=[round(1.0 * math.sin(k * math.pi / 3), 3), round(1.0 * math.cos(k * math.pi / 3), 3), 0.9],
                cut=True,
            )
            for k in range(6)
        ]
        + [dict(cyl=[2.0, 2], at=[0, 0, 0.9], cut=True), dict(cyl=[2.6, 10], at=[0, 0, -10])],
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#0f0f10",
    finish="black, six-lobe recess",
    refs=[("ULAB", "two heads enlarged"), ("BBOT", "their wells"), ("KBOT", "their wells, second unit")],
    build=["Low round head with a six-lobe recess, deep in its well."],
    unknown=["thread", "size of the recess"],
)

# ---- knobs and their collars -----------------------------------------------------------------------------------------------------------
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


SKIRT = [
    [-0.4, 1.3],
    [-0.15, 1.6],
    [0, 2.4],
    [0, 3.4],
    [-0.25, 3.75],
    [-1.5, 5.1],
    [-1.75, 5.4],
    [-1.8, 6.0],
]  # the same ring on all three caps, counted from its radius


def cap(id, name, skirt, wall, top, flat, count, inner, refs, detail, lean, width=1.82, deep=0.609):
    """wall = [radius, height] where the upright wall ends, top = [radius, height] of the bevel's middle, flat = [radius, height] of the flat top"""
    foot = skirt - 1.8
    rz = [[0, 1.3]] + [[round(skirt + a, 2), b] for a, b in SKIRT] + [wall, top, flat, [0, flat[1]]]
    t = flat[1]
    rib = [
        [-inner, t - 0.35],
        [-inner, t + 0.35],
        [-inner - 0.25, t + 0.45],
        [-flat[0], t + 0.45],
        [-top[0] - 0.05, t - 0.02],
        [-wall[0] - 0.2, wall[1] + 0.05],
        [-foot - 0.22, 6.1],
        [-foot - 0.25, 5.2],
        [-foot + 0.45, 5.2],
        [-wall[0] + 0.4, wall[1] - 0.6],
        [-flat[0], t - 0.35],
    ]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=ph(2 * foot, "BIG+UB", "body above the skirt", 0.2),
            skirt_dia=ph(2 * skirt, "BIG+UB+TOPR", "", 0.25),
            h=ph(t + 0.45, "BIG+UB", f"top of the white pointer above the panel; the cap itself {t:g}", 0.3),
            top_dia=ph(2 * flat[0], "BIG+TOPR", "flat inside the bevel", 0.3),
        ),
        dims=dict(
            body_dia_top=ph(2 * wall[0], "BIG+TOPR", f"at {wall[1]:g} mm", 0.2),
            gap_under_skirt=ph(1.3, "BIG", "dark gap", 0.3),
            skirt_top=ph(3.4, "BIG", "end of the upright part of the skirt", 0.2),
            flutes=ph(count, "BIG+TOPR", "counted on the unrolled side", 0),
            flute_w=ph(1.35, "BIG+X1KNOB", "", 0.3),
            flute_depth=ph(0.3, "BIG+X1KNOB", "", 0.15),
            pointer_w=ph(1.3, "TOPR+BIG", "", 0.15),
            pointer_from_centre=ph(inner, "TOPR+BIG", "rounded inner end", 0.3),
        ),
        profile=dict(
            kind="revolve",
            rz=rz,
            what=f"turned cap with {count} flutes and a pointer rib that points to the rear at the middle position",
            base="glossy panel; the skirt starts 1.3 mm above it",
            c="photo",
            src="BIG+UB+TOPR",
            tol=0.2,
            solids=[dict(rz=rz)]
            + flutes(count, width, foot + deep, lean, 6.2, t)
            + [dict(pts=rib, d=1.3, turn=90, colour="#eceeee")],
        ),
        look=dict(type="knob", style="pointer fluted rubber", cap_color="#26282b", body_color="#26282b", ribs=count),
        material="plastic with a rubber skin",
        colour="#26282b",
        finish="matt, a little rough; flat top",
        detail=[
            f"White pointer: a rib 1.3 mm wide from {inner:g} mm off the centre over the edge and down the side to the skirt.",
            f"The {count} flutes start above the skirt, with round lower ends, and cut into the bevel at the top.",
            "The skirt is a separate looking band: upright at the bottom, then sloping in.",
        ]
        + detail,
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "the gap of the printed ring allows at most 314", 10)),
        mount="push fit on the shaft of a potentiometer that stands on the board (as on the sister unit)",
        refs=refs,
        build=["Revolve the outline.", f"Cut {count} flutes at {360 / count:g} degree steps.", "Add the white pointer rib."],
        unknown=["bore of the cap"],
    )


KREF = [
    ("BIG", "all 13 caps at 8 px per mm"),
    ("UB", "all 13 caps on a real unit"),
    ("BKNOB", "caps from the right rear"),
    ("TOPR", "from above"),
]
cap(
    "knob_small",
    "Small knob cap (GAIN, CUE VOL, CUE MIX)",
    6.65,
    [4.55, 16.9],
    [4.4, 17.3],
    [3.45, 17.7],
    10,
    1.0,
    KREF,
    [],
    0.0275,
)
cap(
    "knob_medium",
    "Medium knob cap (HI, MID, LOW, MAIN)",
    7.7,
    [5.6, 20.0],
    [5.45, 20.4],
    [4.4, 20.8],
    12,
    1.0,
    KREF + [("X1KNOB", "the like cap of the sister unit enlarged")],
    ["All caps but MAIN and the two headphone knobs turn through a click in the middle position (the ring has a gap there)."],
    0.0214,
)
cap("knob_large", "Large knob cap (FILTER)", 9.65, [7.65, 14.9], [7.5, 15.3], [6.5, 15.7], 16, 3.1, KREF, [], 0.0225)
P.part(
    "knob_collar",
    "Dark collar under each knob",
    "ring",
    dict(
        dia=est(9.8, "only its edge is seen in the gap under the skirt", 1.0),
        h=ph(1.2, "BIG", "fills the gap under the skirt", 0.3),
    ),
    dims=dict(opening_dia=est(9.2, "hole in the panel that it covers", 0.8), bore=est(7.0, "round the shaft bearing", 0.6)),
    profile=dict(
        what="flat ring",
        c="est",
        src="BIG+X1END",
        tol=0.6,
        solids=[dict(rz=[[3.5, 0], [4.9, 0], [4.9, 1.05], [4.75, 1.2], [3.5, 1.2], [3.5, 0]])],
    ),
    look=dict(type="ring"),
    material="black plastic or black nut (not to be told from the photos)",
    colour="#0f0f10",
    finish="satin",
    refs=[("BIG", "gap under the caps"), ("X1END", "sister unit: collar in the gap under the first knobs")],
    build=["Flat ring on the panel round every shaft."],
    unknown=["true diameter", "what it is made of"],
)

# ---- keys -----------------------------------------------------------------------------------------------------------------------------
IVORY, INK, BLUE, AMBER = "#e6e2d2", "#2e2f31", "#1b6dff", "#ffb000"
KEYBOX = [[0, -3.0], [0, 1.75], [0.08, 1.97], [0.24, 2.13], [0.45, 2.2]]
P.part(
    "key_on",
    "ON key of the filters",
    "button",
    dict(
        w=ph(16.34, "TOPR+UB", "", 0.15),
        d=ph(8.06, "TOPR+UB", "", 0.15),
        h=ph(2.2, "BIG+UB", "top above the panel", 0.5),
        corner_r=ph(1.0, "TOPR+UB", "", 0.3),
    ),
    dims=dict(
        opening_w=ph(16.9, "TOPR+UB", "slot in the panel", 0.25),
        opening_d=ph(8.65, "TOPR+UB", "slot in the panel", 0.25),
        opening_corner_r=ph(1.2, "UB", "", 0.3),
        top_edge_r=ph(0.45, "UB", "", 0.2),
        print_h=ph(2.4, "TOPR+UB", "capital letters", 0.2),
    ),
    profile=dict(
        what="rounded cap, its walls go down through the slot",
        base="glossy panel",
        c="photo",
        src="BIG+UB",
        tol=0.4,
        inset=KEYBOX,
    ),
    look=dict(type="button", style="lit_full rect", light=BLUE, hole=dict(w=16.9, d=8.65), photo_color=IVORY, text_color=INK),
    material="milky translucent plastic",
    colour=IVORY,
    finish="satin; dark letters on top",
    light=dict(colour=BLUE, where="the whole key"),
    detail=["Off, the key is ivory white; older units turn yellow.", "Dark gap of about 0.3 mm all round."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("UB", "both keys, off"), ("TOPR", "from above, lit"), ("BIG", "at an angle, lit"), ("LIT", "lit in the dark")],
    build=["Rounded box with a soft upper edge.", "Print the word on top.", "Light it from below; the letters stay dark."],
)
P.part(
    "key_mode",
    "MODE key",
    "button",
    dict(
        w=ph(16.26, "TOPR+UB", "", 0.15),
        d=ph(8.44, "TOPR+UB", "", 0.2),
        h=ph(2.2, "UB+BIG", "1.7 on the real photo, 2.5 on the render", 0.6),
        corner_r=ph(1.0, "UB", "", 0.3),
    ),
    dims=dict(
        opening_w=ph(16.9, "TOPR+UB", "slot in the panel", 0.25),
        opening_d=ph(9.0, "TOPR+UB", "slot in the panel", 0.25),
        opening_corner_r=ph(1.2, "UB", "", 0.3),
        black_top_w=ph(15.0, "UB", "dark print on the top, a light frame stays round it", 0.3),
        black_top_d=ph(7.0, "UB", "", 0.3),
        print_h=ph(2.9, "TOPR", "capital letters", 0.2),
    ),
    profile=dict(
        what="rounded cap with a dark print on its top that leaves a light frame and light letters",
        base="glossy panel",
        c="photo",
        src="UB+BIG",
        tol=0.4,
        solids=[dict(inset=KEYBOX, w=16.26, d=8.44, r=1.0), dict(box=[15.0, 7.0, 0.03], r=0.6, at=[0, 0, 2.2], colour="#2f3236")],
    ),
    look=dict(type="button", style="lit_legend rect", light="#e8f0f4", hole=dict(w=16.9, d=9.0), text_color="#d7dadb"),
    material="milky translucent plastic, dark grey print on top",
    colour="#cfd2cd",
    finish="satin",
    light=dict(colour="#e8f0f4", where="letters and the thin frame round the dark top"),
    detail=["Its upright sides are the same milky plastic as the ON keys and show as a light edge."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("UB", "real key, off"), ("TOPR", "from above"), ("BIG", "at an angle"), ("KTOP", "real unit from above")],
    build=[
        "Rounded box with a soft upper edge.",
        "Dark field on its top, a light frame of about 0.6 mm stays.",
        "Light letters.",
    ],
)
CUERZ = [[0, -3.0], [3.93, -3.0], [3.93, 0.8], [3.8, 1.03], [3.2, 1.2], [3.05, 1.4], [0, 1.4]]
P.part(
    "key_cue",
    "Round headphone cue key (A, B)",
    "button",
    dict(dia=ph(7.86, "UB+TOPR", "outer rim", 0.1), h=ph(1.4, "UB", "three real photos solved together", 0.4)),
    dims=dict(
        top_dia=ph(6.24, "UB+TOPR", "light field on top", 0.1),
        rim_h=ph(1.03, "UB+BIG", "edge of the rim above the panel", 0.2),
        opening_dia=ph(8.8, "UB+TOPR", "hole in the panel", 0.15),
        print_h=ph(2.6, "TOPR", "capital letter", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=CUERZ,
        what="low round cap with a slightly raised light field",
        base="glossy panel",
        c="photo",
        src="UB+TOPR",
        tol=0.2,
    ),
    look=dict(type="button", style="lit_full round", light=BLUE, hole_dia=8.8, photo_color="#c9cdd2", text_color=INK),
    material="milky translucent plastic",
    colour="#c9cdd2",
    finish="satin; dark letter on top; grey ring round the light field",
    light=dict(colour=BLUE, where="the light field on top"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    refs=[("UB", "both keys, off"), ("TOPR", "from above, lit"), ("BIG", "at an angle, lit"), ("BKNOB", "from the right rear")],
    build=["Revolve the outline.", "Dark letter on the light field.", "Light it from below."],
)

# ---- faders ---------------------------------------------------------------------------------------------------------------------------
WIDE = [
    [-10.1, 1.3],
    [-10.1, 3.0],
    [-9.72, 15.3],
    [-9.45, 15.85],
    [-9.2, 16.0],
    [9.2, 16.0],
    [9.45, 15.85],
    [9.72, 15.3],
    [10.1, 3.0],
    [10.1, 1.3],
]
NARROW = [
    [-5.6, 1.3],
    [-5.85, 3.2],
    [-5.6, 7.3],
    [-4.8, 11.0],
    [-4.5, 14.2],
    [-4.25, 15.3],
    [-3.2, 16.0],
    [3.2, 16.0],
    [4.25, 15.3],
    [4.5, 14.2],
    [4.8, 11.0],
    [5.6, 7.3],
    [5.85, 3.2],
    [5.6, 1.3],
]
LINE = [[round(x * 1.0035, 3), z + (0.03 if z > 15 else 0)] for x, z in WIDE]
CAPBLACK = "#1b1c1f"
P.part(
    "fader_cap",
    "Fader cap, the same on both channel faders and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(20.2, "TOPR+BIG", "at its foot", 0.2),
            d=ph(11.5, "TOPR+BIG", "at its foot", 0.4),
            h=ph(16.0, "BIG", "top above the panel", 0.3),
            color=CAPBLACK,
            finish="satin",
            line=True,
            line_color="#e9ecec",
        )
    ),
    dims=dict(
        gap_under_cap=ph(1.3, "BIG", "", 0.3),
        top_w=ph(19.4, "BIG+TOPR", "", 0.2),
        shoulder_d=ph(9.0, "BIG+TOPR", "between the upper edges", 0.5),
        top_flat_d=ph(6.4, "BIG", "flat between the round edges", 0.6),
        line_w=ph(1.38, "TOPR+BIG", "white line over the top and down both ends", 0.1),
    ),
    profile=dict(
        what="cap seen from the front and from the side; own x = its long side",
        base="glossy panel; it hangs 1.3 mm above it",
        c="photo",
        src="BIG+TOPR",
        tol=0.3,
        solids=[dict(pts=WIDE, d=12, within=dict(side=NARROW, w=21)), dict(pts=LINE, d=1.38, colour="#e9ecec")],
    ),
    look=dict(type="channel_fader"),
    material="plastic with a satin skin (est), white inlay or print",
    colour=CAPBLACK,
    finish="satin black, sides brighter at a low angle; white line",
    detail=["Its long sides curve in toward the top.", "The white line runs over the top and down both short ends."],
    motion=dict(kind="slide", travel_mm=ph(45, "TOPR", "between the end bars of the scale", 1.0)),
    mount="pushed on the lever of the slide potentiometer",
    refs=[
        ("BIG", "three caps at 8 px per mm"),
        ("BFAD", "real caps close up"),
        ("TOPR", "from above"),
        ("MFADER", "all three faders"),
        ("KTOP", "real unit from above"),
    ],
    build=[
        "Block from the two outlines.",
        "Round the upper edges.",
        "White line over the top and both ends.",
        "It hangs 1.3 mm above the panel.",
    ],
    unknown=["whether it is hollow below"],
)
P.part(
    "fader_dust_strip",
    "Dark strip seen in a fader slot",
    "fader_slot",
    dict(
        w=est(4.2, "a little wider than the slot", 0.8),
        d=est(53.0, "a little longer than the slot", 2.0),
        h=est(0.4, "thin strip", 0.3),
    ),
    dims=dict(slit_w=est(0.9, "dark middle line", 0.4)),
    profile=dict(
        what="flat strip with a dark slit in the middle",
        c="est",
        src="BIG+UC",
        tol=0.8,
        solids=[dict(box=[4.2, 53.0, 0.4], colour="#17181a"), dict(box=[0.9, 52.0, 0.02], at=[0, 0, 0.4], colour="#050506")],
    ),
    look=dict(type="fader_slot"),
    material="felt, foil or the top of the slide potentiometer (est)",
    colour="#17181a",
    finish="matt",
    refs=[("BIG", "seen in all three slots"), ("UC", "left end of the crossfader slot enlarged"), ("TOPR", "slots from above")],
    build=["Flat dark strip under the panel in every slot."],
    unknown=["what it is and its outer size"],
)

# ---- level meters ----------------------------------------------------------------------------------------------------------------------
for id, name, colour, n in (
    ("meter_light_blue", "Level meter light, blue", "#00b4ff", 10),
    ("meter_light_amber", "Level meter light, amber", AMBER, 4),
):
    P.part(
        id,
        name,
        "light",
        dict(
            w=ph(1.15, "TOPR+BIG", "", 0.08),
            d=ph(4.97, "TOPR+BIG", "", 0.08),
            h=est(0.02, "a window in the print; the panel is flat there", 0.02),
        ),
        dims=dict(pitch=ph(6.52, "TOPR", "mean of 12 steps", 0.03)),
        profile=dict(
            what="small upright bar that shines through the panel",
            c="photo",
            src="TOPR+BIG",
            tol=0.1,
            solids=[dict(box=[1.15, 4.97, 0.02], colour=colour, glow=1.0)],
        ),
        look=dict(type="lamp", style="rect"),
        light=dict(colour=colour, where="whole bar"),
        material="window in the black print, lamp below it",
        colour=colour,
        finish="flat, part of the glossy panel; black when off",
        refs=[
            ("TOPR", "both columns lit"),
            ("BIG", "at an angle, lit"),
            ("LIT", "real unit lit in the dark"),
            ("MFADER", "numbers beside them"),
        ],
        build=["Flat bar level with the panel, emissive.", "Black like the panel when it is off."],
    )

# ---- sockets: own x to the right and own y down as you look at the wall ----------------------------------------------------------------------
usb_mouth = [[-4.2, 3.89], [4.2, 3.89], [4.2, -2.26], [2.6, -3.89], [-2.6, -3.89], [-4.2, -2.26]]
P.part(
    "dc_jack",
    "Power input, 15 V",
    "socket",
    dict(w=ph(9.0, "RREAR+HREAR", "face of the black block", 0.2), hgt=ph(10.9, "RREAR+HREAR", "face of the black block", 0.2)),
    standard="dc_jack_pcb_5_5x2_1",
    dims=dict(
        hole_dia=ph(6.3, "RREAR+HREAR", "", 0.2),
        pin_dia=ph(2.1, "RREAR", "", 0.2),
        hole_above_middle=ph(1.25, "RREAR", "the hole sits in the upper half", 0.3),
        behind_wall=est(0.8, "its face lies a little inside the opening on the real photos", 0.6),
        body_depth=est(13.7, "standard part dc_jack_pcb_5_5x2_1", 0.8),
    ),
    profile=dict(
        what="black block with a round hole and a centre pin",
        c="photo",
        src="RREAR+HREAR",
        tol=0.3,
        solids=[
            dict(box=[9.0, 10.9, 13.7], r=0.4, at=[0, 0, -13.7]),
            dict(cyl=[6.3, 11.7], at=[-0.3, -1.25, -11.7], cut=True),
            dict(cyl=[2.1, 10.9], at=[-0.3, -1.25, -11.7], colour="#c4c6c9", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic housing, metal pin",
    colour="#131314",
    finish="satin",
    refs=[
        ("HREAR", "real rear wall"),
        ("RREAR", "straight on"),
        ("MPOWER", "manual: the socket and its supply"),
        ("KREAR", "second real unit"),
        ("EREAR", "third real unit"),
    ],
    build=["Block with a round hole and a pin.", "Stand it just behind the wall."],
    unknown=["how far it lies behind the wall"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ph(12.05, "RREAR+HREAR", "metal front", 0.2), hgt=ph(10.8, "RREAR+HREAR", "metal front", 0.2)),
    standard="usb_b_receptacle",
    dims=dict(
        behind_wall=est(0.8, "as on the sister unit", 0.4),
        body_depth=est(16.4, "standard part usb_b_receptacle", 0.4),
        mouth_w=est(8.45, "USB standard", 0.1),
        mouth_h=est(7.78, "USB standard", 0.1),
    ),
    profile=dict(
        what="metal clad block with the usual mouth and tongue",
        c="photo",
        src="RREAR+HREAR",
        tol=0.3,
        solids=[
            dict(box=[12.05, 10.8, 16.4], r=0.4, at=[0, 0, -16.4]),
            dict(xy=usb_mouth, h=9, at=[0, 0, -8.88], cut=True),
            dict(box=[8.4, 7.7, 0.3], at=[0, 0, -8.88], colour="#d9480f"),
            dict(box=[5.6, 3.2, 8.4], at=[0, -0.8, -8.88], colour="#ff6a1e"),
        ],
    ),
    look=dict(type="socket", style="usb_b orange"),
    material="tinned steel shell, orange plastic inside",
    colour="#b9b6ae",
    finish="dull metal frame round an orange mouth; upper corners of the mouth cut at 45 degrees",
    refs=[("HREAR", "real rear wall"), ("RREAR", "straight on"), ("KREAR", "second real unit"), ("MREAR", "manual")],
    build=["Block with the mouth cut in, orange tongue set back.", "Stand it 0.8 mm behind the wall."],
)
for id, name, colour, word in (
    ("rca_red", "RCA socket, red (output 2, right)", "#c4202c", "red"),
    ("rca_white", "RCA socket, white (output 1, left)", "#e8e9ea", "white"),
):
    P.part(
        id,
        name,
        "socket",
        dict(dia=ph(8.3, "HREAR+KREAR", "nickel barrel", 0.3)),
        standard="rca_jack_pcb_single_kycon_klpx",
        dims=dict(
            insert_dia=ph(6.9, "HREAR+RREAR", "coloured plastic", 0.3),
            pin_hole_dia=ph(3.2, "RREAR+HREAR", "", 0.2),
            recess_dia=ph(13.4, "RREAR+HREAR", "round opening in the wall", 0.4),
            barrel_end=ph(
                -0.7,
                "HREAR",
                "behind the outer face of the wall: its middle is seen higher than the middle of the opening from above",
                0.4,
            ),
            barrel_length=est(9.0, "usual length of the barrel", 1.0),
        ),
        profile=dict(
            what="metal barrel with a coloured insert and a dark hole, sunk in a round opening",
            c="photo",
            src="HREAR+RREAR",
            tol=0.4,
            solids=[
                dict(rz=[[1.6, -9.0], [3.45, -9.0], [3.45, -1.1], [2.6, -1.4], [1.6, -1.8], [1.6, -9.0]], colour=colour),
                dict(
                    rz=[[3.45, -9.0], [4.15, -9.0], [4.15, -1.0], [3.9, -0.7], [3.45, -0.7], [3.45, -9.0]],
                    metal=True,
                    colour="#b9bbbe",
                ),
                dict(cyl=[3.2, 0.3], at=[0, 0, -8.5], colour="#070708"),
                dict(
                    rz=[[4.15, -9.4], [7.6, -9.4], [7.6, -3.1], [6.7, -3.1], [6.7, -9.0], [4.15, -9.0], [4.15, -9.4]],
                    colour="#0c0c0d",
                ),
            ],
        ),
        look=dict(type="socket", style=f"rca_{word}"),
        material=f"nickel plated barrel, {word} plastic insert",
        colour="#b9bbbe",
        finish="bright metal ring round a coloured insert",
        refs=[
            ("HREAR", "real rear wall, both sockets"),
            ("KREAR", "second real unit"),
            ("EREAR", "third real unit"),
            ("RREAR", "straight on; this render has red and white swapped"),
            ("MMAIN", "manual: both outputs enlarged"),
        ],
        build=[
            "Barrel, insert and hole.",
            "Sink it in the round opening of the wall, its end 0.7 mm inside; the opening is a black well.",
        ],
    )
P.part(
    "lock_slot",
    "Lock slot",
    "socket",
    dict(w=ph(8.1, "RREAR+HREAR", "", 0.3), hgt=ph(3.6, "RREAR+HREAR", "", 0.2)),
    standard="kensington_slot",
    dims=dict(depth_seen=est(3.0, "black inside", 1.0)),
    profile=dict(
        what="dark floor inside the opening of the rear wall",
        c="photo",
        src="RREAR+HREAR",
        tol=0.3,
        solids=[dict(box=[8.1, 3.6, 0.4], r=0.2, at=[0, 0, -3.4])],
    ),
    look=dict(type="socket", style="kensington"),
    material="opening in the plastic wall",
    colour="#050506",
    finish="black inside",
    refs=[("HREAR", "real rear wall"), ("RREAR", "straight on"), ("KREAR", "second real unit")],
    build=["Cut the opening into the rear wall (lower_tub), close it 3 mm inside with a black floor."],
    unknown=["whether a metal plate lies behind it"],
)
P.part(
    "phones_jack",
    "Headphone socket, 3.5 mm",
    "socket",
    dict(dia=ph(6.3, "RFRONT+HFRONT", "ring", 0.2)),
    standard="jack_3_5_plain_samesky_sj1_353",
    dims=dict(
        bore=ph(3.6, "RFRONT+HFRONT", "3.8 to 3.9 on the render, 3.5 mm plug (manual)", 0.3),
        recess_dia=ph(11.0, "RFRONT+HFRONT", "round opening in the wall", 0.3),
        ring_end=ph(
            -2.05,
            "BIG+HFRONT+FCOR",
            "end of the ring behind the outer face of the wall: three pictures give 2.05, 2.05 and 2.06",
            0.25,
        ),
    ),
    profile=dict(
        what="bright ring with a bore, sunk in a round opening",
        c="photo",
        src="HFRONT+RFRONT+BIG",
        tol=0.3,
        solids=[
            dict(
                rz=[[1.8, -9.0], [3.15, -9.0], [3.15, -2.25], [2.95, -2.05], [1.95, -2.05], [1.8, -2.25], [1.8, -9.0]],
                metal=True,
                colour="#c4c6c9",
            ),
            dict(cyl=[3.6, 0.3], at=[0, 0, -8.8], colour="#050506"),
            dict(
                rz=[[3.15, -4.4], [6.4, -4.4], [6.4, -3.1], [5.5, -3.1], [5.5, -2.6], [3.15, -2.6], [3.15, -4.4]],
                colour="#0c0c0d",
            ),
        ],
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="nickel plated ring, black plastic round it",
    colour="#c4c6c9",
    finish="bright metal ring; the maker's renders show it black",
    refs=[
        ("HFRONT", "real front wall: bright ring"),
        ("KFRONT", "second real unit"),
        ("FCOR", "third real unit"),
        ("RFRONT", "straight on"),
        ("MFRONT", "manual"),
        ("BIG", "at an angle, 8 px per mm"),
    ],
    build=["Ring with a bore, 2 mm inside the wall.", "Sink it in the round opening of the front wall."],
)

# ---- labels underneath --------------------------------------------------------------------------------------------------------------------------
P.part(
    "type_label",
    "Black type label",
    "label",
    dict(w=ph(96.7, "ULAB+KBOT", "", 0.8), d=ph(45.7, "ULAB+KBOT", "", 0.8), h=est(0.1, "film label", 0.05)),
    dims=dict(corner_r=ph(0.8, "ULAB", "", 0.3)),
    look=dict(type="label"),
    material="black film label, white print",
    colour="#0d0d0e",
    finish="satin, bright cut edge",
    printed=dict(
        read="upright with the rear edge of the unit up; places are x to the right and y down from the label's upper left corner, mm, +- 0.3",
        brand_zones=[[9.8, 2.8, 43.3, 8.0], [8.8, 27.8, 15.1, 32.8]],
        words=[
            dict(text="Model: Traktor Kontrol Z1", at=[14.0, 10.0, 40.4, 12.3]),
            dict(text="Designed and engineered by", at=[12.2, 15.0, 40.4, 17.3]),
            dict(text="NATIVE INSTRUMENTS in Germany.", at=[9.6, 18.1, 43.1, 20.3]),
            dict(text="Manufactured in China.", at=[15.1, 21.4, 38.2, 23.6]),
            dict(
                text="This device complies with Part 15 of the FCC rules. Operation is subject to the following two conditions:",
                at=[2.8, 37.2, 71.2, 38.7],
            ),
            dict(
                text="(1) This device may not cause harmful interference, and (2) this device must accept any interference received,",
                at=[2.8, 39.5, 75.9, 41.0],
            ),
            dict(text="including interference that may cause undesired operation.", at=[2.8, 41.8, 41.9, 43.4]),
        ],
        lines=[dict(what="upright line", at=[18.0, 26.7, 18.5, 33.8])],
        signs=[
            dict(sign="CE", at=[21.2, 27.8, 28.0, 32.7]),
            dict(sign="FCC", at=[30.2, 27.8, 37.0, 32.6]),
            dict(sign="crossed out bin with a bar below", at=[38.9, 27.0, 43.9, 34.3]),
        ],
    ),
    refs=[("ULAB", "enlarged, all words"), ("KBOT", "place and size"), ("BLAB", "second real unit")],
    build=["Flat black label with white print; leave the maker's sign and lettering blank."],
)
BARS = [
    dict(box=[round(0.25 + 0.2 * (k * 7 % 4), 2), 3.6, 0.03], at=[round(-18.6 + 0.99 * k, 2), 5.35, 0.1], colour="#141414")
    for k in range(39)
]
P.part(
    "serial_label",
    "White label with the hardware serial number",
    "label",
    dict(w=ph(42.2, "ULAB", "", 0.5), d=ph(16.7, "ULAB", "", 0.5), h=est(0.1, "paper label", 0.05)),
    dims=dict(corner_r=ph(1.0, "ULAB", "", 0.3)),
    profile=dict(what="flat label", c="photo", src="ULAB", tol=0.5, solids=[dict(box=[42.2, 16.7, 0.1], r=1.0)] + BARS),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(
        read="as the type label",
        words=[
            dict(text="TRAKTOR KONTROL Z1 HW", at=[1.9, 1.5, 30.4, 3.8]),
            dict(text="Hardware Serial:", at=[1.8, 5.0, 19.7, 7.3]),
            dict(text="five groups of five figures", at=[1.2, 9.6, 37.5, 11.3]),
        ],
        what="bar code at [1.1, 12.2, 40.3, 15.8]; every unit has its own number, use a made-up one",
    ),
    refs=[("ULAB", "enlarged"), ("BLAB", "second real unit"), ("KBOT", "place")],
    build=["Flat label with a bar code and a made-up number."],
)
BARS2 = [
    dict(box=[round(0.25 + 0.2 * (k * 5 % 4), 2), 5.9, 0.03], at=[round(-19.0 + 0.94 * k, 2), 1.75, 0.1], colour="#141414")
    for k in range(36)
]
P.part(
    "device_id_label",
    "White label with the device ID",
    "label",
    dict(w=ph(42.4, "ULAB", "", 0.5), d=ph(12.8, "ULAB", "", 0.5), h=est(0.1, "paper label", 0.05)),
    dims=dict(corner_r=ph(1.0, "ULAB", "", 0.3)),
    profile=dict(what="flat label", c="photo", src="ULAB", tol=0.5, solids=[dict(box=[42.4, 12.8, 0.1], r=1.0)] + BARS2),
    look=dict(type="label"),
    material="white paper label",
    colour="#efefec",
    finish="satin",
    printed=dict(
        read="as the type label",
        words=[dict(text="Device ID", at=[31.6, 2.0, 39.7, 3.8])],
        what="a line of letters and figures at [2.0, 2.1, 21.9, 3.7], bar code at [1.8, 5.2, 35.6, 11.1]; every unit has its own number, use a made-up one",
    ),
    refs=[("ULAB", "enlarged"), ("BLAB", "second real unit"), ("KBOT", "place")],
    build=["Flat label with a bar code and a made-up number."],
)
P.part(
    "seal",
    "Round seal over one screw",
    "label",
    dict(dia=ph(18.0, "BBOT+KBOT", "", 1.5), h=est(0.1, "film seal", 0.05)),
    profile=dict(what="flat round label", c="photo", src="KBOT", tol=1.0, solids=[dict(cyl=[18.0, 0.1])]),
    look=dict(type="label"),
    material="black film seal, white print and a thin white edge line",
    colour="#101011",
    finish="satin",
    printed=dict(
        what="three lines in white: WARRANTY VOID / IF SEAL IS / BROKEN", words=["WARRANTY VOID", "IF SEAL IS", "BROKEN"]
    ),
    refs=[("KBOT", "place, size, print"), ("BBOT", "second real unit, pierced: the screw well under it shows")],
    build=["Flat round label over the screw well at x 40, y 98."],
)

# ---- inside: hidden, only for an open view. No picture of an opened Z1 was found --------------------------------------------------------------------
BOARD_TOP = -14.8  # below the glossy panel
P.part(
    "main_board",
    "Main board",
    "other",
    dict(
        w=est(109.2, "sister unit X1: the board fills the same tub", 2.0),
        d=est(280, "sister unit X1, same tub", 4),
        h=est(1.6, "usual board", 0.1),
    ),
    dims=dict(top_below_panel=est(14.8, "the USB socket stands on it, its middle lies 9.0 below the panel", 0.8)),
    look=dict(type="other"),
    material="circuit board",
    colour="#1f6b3a",
    finish="satin lacquer (colour as on the sister unit)",
    refs=[("X1IN", "sister unit opened: same tub, its board"), ("HREAR", "the sockets that stand on it")],
    build=["Flat plate, only needed when the unit is shown open."],
    unknown=["everything: no picture of an opened Z1 was found"],
)
P.part(
    "knob_pot",
    "Potentiometer under each knob",
    "other",
    dict(
        w=est(11.7, "sister unit X1", 1.0),
        d=est(12.0, "standard part pot_alps_rk09k", 1.0),
        h=est(28.0, "from the board to the end of the shaft inside the cap", 3),
    ),
    dims=dict(shaft_dia=est(6.0, "standard part pot_alps_rk09k", 0.1), housing_h=est(6.8, "standard part pot_alps_rk09k", 0.8)),
    standard="pot_alps_rk09k",
    profile=dict(
        what="housing, bearing and D shaft",
        c="est",
        src="X1IN",
        tol=1.5,
        solids=[
            dict(box=[11.7, 12.0, 6.8], r=0.6, colour="#d8d79a"),
            dict(cyl=[9.2, 1.4], at=[0, 0, 6.8], colour="#a9abae", metal=True),
            dict(cyl=[6.0, 17.0], at=[0, 0, 8.2], colour="#151516"),
            dict(box=[6.4, 2, 6], at=[0, 2.5, 19.5], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="metal and plastic housing, plastic shaft",
    colour="#d8d79a",
    finish="as made",
    refs=[("X1IN", "eight of them in the sister unit"), ("BIG", "the caps they carry")],
    build=["Hidden under the cap; only for an open view."],
    unknown=["maker and exact height"],
)
P.part(
    "slide_pot",
    "Slide potentiometer under each fader",
    "other",
    dict(
        w=est(9.0, "standard part, 45 mm travel (Bourns PTA45 class)", 1.0),
        d=est(60.0, "standard part, 45 mm travel (Bourns PTA45 class)", 1.5),
        h=est(6.5, "usual height of the housing", 1.0),
    ),
    dims=dict(travel=ph(45, "TOPR", "between the end bars of the scale", 1.0)),
    standard="fader_bourns_pta",
    profile=dict(
        what="metal housing with a slot",
        c="est",
        src="TOPR",
        tol=3,
        solids=[
            dict(box=[9.0, 60.0, 6.5], r=0.4, colour="#a9abae", metal=True),
            dict(box=[1.6, 48.0, 1.0], at=[0, 0, 5.6], cut=True),
        ],
    ),
    look=dict(type="other"),
    material="steel housing",
    colour="#a9abae",
    finish="as made",
    refs=[("BIG", "slots and caps it belongs to"), ("BFAD", "real faders")],
    build=["Hidden under the panel."],
    unknown=["maker and exact size"],
)
P.part(
    "fader_lever",
    "Lever between slide potentiometer and cap",
    "lever",
    dict(
        w=est(1.2, "usual flat lever", 0.4),
        d=est(4.0, "usual flat lever", 1.5),
        h=est(14.0, "from the slide potentiometer up into the cap", 4),
    ),
    profile=dict(what="flat metal strip", c="est", src="BIG", tol=1.5, solids=[dict(box=[1.2, 4.0, 14.0])]),
    look=dict(type="lever"),
    material="steel",
    colour="#8d9094",
    finish="bare metal",
    refs=[("BIG", "dark gap under the caps where it runs"), ("BFAD", "real faders")],
    build=["Hidden by the cap; it moves with it."],
    unknown=["size: the cap hides it"],
)
P.part(
    "key_switch",
    "Tact switch under each key",
    "other",
    dict(
        w=est(6.0, "standard part tact_alps_skhh_6mm", 0.5),
        d=est(6.0, "standard part tact_alps_skhh_6mm", 0.5),
        h=est(9.5, "it must reach the hollow of the key", 2.5),
    ),
    standard="tact_alps_skhh_6mm",
    profile=dict(
        what="housing and round stem",
        c="est",
        src="X1IN",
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
    refs=[("X1IN", "switches of the sister unit"), ("UB", "the keys they belong to")],
    build=["Hidden; only for an open view."],
    unknown=["maker, exact height"],
)

# ---- supplied with the unit ----------------------------------------------------------------------------------------------------------------------------
P.part(
    "power_supply",
    "Power supply 15 V, 1.2 A with changeable plug",
    "other",
    dict(
        w=est(45, "beside the plugs of known size", 10),
        d=est(78, "beside the plugs of known size", 12),
        h=est(32, "beside the plugs of known size", 10),
    ),
    profile=dict(what="plug-in block", c="est", src="KPSU+HPSU", tol=10, solids=[dict(box=[45, 78, 32], r=6, bevel=3)]),
    look=dict(type="other"),
    material="black plastic",
    colour="#161617",
    finish="satin",
    detail=["Several plug adapters for different countries lie in the box."],
    refs=[
        ("KPSU", "power supply, plug adapters, cable"),
        ("HPSU", "second real unit"),
        ("UACC", "third real unit"),
        ("MPOWER", "manual: 15 V, 1.2 A"),
    ],
    build=["Loose accessory: left off in the normal view."],
    unknown=["exact size"],
)
P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(dia=est(4.6, "as the cable of the sister unit", 0.6), h=est(1500, "usual length; not stated", 400)),
    dims=dict(plug_a_w=est(12.0, "USB standard, metal part", 0.1), plug_b_w=est(8.0, "USB standard, metal part", 0.1)),
    profile=dict(
        what="short piece of the cable with the plug that goes into the unit",
        c="est",
        src="HPAPER",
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
    refs=[("HPAPER", "cable with the papers"), ("KPSU", "cable beside the power supply")],
    build=["Loose accessory: left off in the normal view."],
    unknown=["length"],
)
P.part(
    "bag",
    "Bag that also serves as a stand",
    "other",
    dict(
        w=est(152, "same bag as for the sister unit X1", 8),
        d=est(325, "same bag as for the sister unit X1", 10),
        h=est(62, "two halves together", 12),
    ),
    look=dict(type="other"),
    material="black woven nylon over a stiff shell, felt lining",
    colour="#141415",
    finish="woven",
    detail=[
        "The unit stands on its hard half at the height of a DJ mixer.",
        "Maker's sign and product name are printed on it: leave them blank.",
    ],
    refs=[("BSET", "unit with stand and bag"), ("KBAG", "bag"), ("BSET2", "stand and bag, second view")],
    build=["Sold separately: left off in the normal view."],
    unknown=["exact size"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------------------------------
P.place("lower_tub", "case.tub", HX, HY, Z(-LOW), note="z = the two cross ridges underneath")
P.place("upper_shell", "case.shell", HX, HY, Z(-SH), parent="case.tub", note="z = its lower edge along the sides")
P.place("top_cover", "case.panel", HX, HY, Z(-PANEL), parent="case.shell")
P.place("end_strip", "case.strip_rear", HX, ph(9.1, "TOPR+BIG", "", 0.3), Z(0.05), parent="case.shell")
P.place("end_strip", "case.strip_front", HX, ph(284.9, "TOPR+BIG", "", 0.3), Z(0.05), rot=180, parent="case.shell")
for n, (x, y) in dict(
    rear_left=(20.3, 31.9), rear_right=(99.7, 31.9), front_left=(20.3, 262.1), front_right=(99.7, 262.1)
).items():
    P.place("foot", f"foot.{n}", ph(x, "KBOT+BBOT", "", 0.6), ph(y, "KBOT+BBOT", "", 0.6), 0, parent="case.tub")
for i, (x, y) in enumerate(SCREWS_FLAT + [HIDDEN_SCREW], 1):
    hid = (x, y) == HIDDEN_SCREW
    P.place(
        "case_screw_lobe",
        f"screw.bottom_{i}",
        ph(x, "BBOT+KBOT", "covered by the seal, seen on the pierced one" if hid else "", 0.6),
        ph(y, "BBOT+KBOT", "", 0.6),
        Z(-25.9 + 5.5 + 1.9),
        face="bottom",
        parent="case.tub",
        note="z = underside of the head, deep in its well" + ("; covered by the round seal" if hid else ""),
    )
for i, (x, y) in enumerate(SCREWS_END, 5):
    P.place(
        "case_screw",
        f"screw.bottom_{i}",
        ph(x, "BBOT+KBOT", "", 0.6),
        ph(y, "BBOT+KBOT", "", 0.6),
        Z(-24.6 + 4.6 + 1.9),
        face="bottom",
        parent="case.tub",
        note="in the slope under the end",
    )
FLOOR = Z(-25.9)
P.place(
    "type_label",
    "label.type",
    ph(60.35, "ULAB+BBOT", "", 0.8),
    ph(216.25, "ULAB+BBOT", "", 0.8),
    FLOOR,
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "serial_label",
    "label.serial",
    ph(35.3, "ULAB", "", 0.8),
    ph(204.75, "ULAB", "", 0.8),
    FLOOR - 0.1,
    face="bottom",
    rot=180,
    parent="label.type",
)
P.place(
    "device_id_label",
    "label.device_id",
    ph(34.9, "ULAB", "", 0.8),
    ph(220.85, "ULAB", "", 0.8),
    FLOOR - 0.1,
    face="bottom",
    rot=180,
    parent="label.type",
)
P.place(
    "seal",
    "label.seal",
    ph(40.0, "KBOT+BBOT", "", 1.0),
    ph(98.0, "KBOT+BBOT", "", 1.0),
    FLOOR,
    face="bottom",
    rot=180,
    parent="case.tub",
)
P.place(
    "main_board",
    "inside.board",
    est(60.0, "middle of the tub", 2.0),
    est(147.0, "middle of the tub", 4.0),
    Z(BOARD_TOP - 1.6),
    parent="case.tub",
)


def put(part, id, spot, group, name, src=JOINT, tol=0.1, **kw):
    return P.put(
        part,
        id,
        (
            ph(spot[0], src, "joint solution of renders and photos", tol),
            ph(spot[1], src, "joint solution of renders and photos", tol),
        ),
        group,
        name,
        **kw,
    )


def below(part, id, x, y, parent, z=None, **kw):
    P.place(
        part,
        id,
        est(x, "under its control", 0.6),
        est(y, "under its control", 0.6),
        Z(BOARD_TOP) if z is None else z,
        parent=parent,
        **kw,
    )


word_box = lambda r, src="TOPR", tol=0.12: Shape(
    dict(x0=r[0], y0=r[1], x1=r[2], y1=r[3], x=(r[0] + r[2]) / 2, y=(r[1] + r[3]) / 2, w=r[2] - r[0], h=r[3] - r[1]),
    src,
    "photo",
    tol,
    "box round the letters",
)
WHITE, ORANGE, SCALE, FIELD, REARINK = "#eef0f0", "#ff6a13", "#a9c0d0", "#26343d", "#b9bcbe"
print_word = lambda text, r, color=WHITE, src="TOPR", **kw: P.text(text, word_box(r, src), color=color, **kw)


def ring(centre, r1, r0, arcs, color=WHITE, **kw):
    x, y = centre
    P.print(
        "printed_arc",
        [x - r1, y - r1, x + r1, y + r1],
        "TOPR+UB",
        centre=[x, y],
        r_outer=r1,
        r_inner=r0,
        arcs=[dict(a0=a, a1=b, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2)) for a, b in arcs],
        color=color,
        **kw,
    )


RINGS = dict(knob_small=(7.89, 7.18), knob_medium=(8.95, 8.16), knob_large=(10.99, 10.2))
SPLIT, WHOLE = [(3.0, 156.8), (202.7, 356.8)], [(202.8, 515.6)]
NAMES = dict(
    gain=("GAIN", "Gain, channel {}"),
    hi=("HI", "HI equaliser, channel {}"),
    mid=("MID", "MID equaliser, channel {}"),
    low=("LOW", "LOW equaliser, channel {}"),
    filter=("FILTER", "Filter, channel {}; effect amount in the FX modes"),
    main=("MAIN", "Main volume"),
    cue_vol=("CUE VOL", "Headphone volume"),
    cue_mix=("CUE MIX", "Headphone mix of cue and main"),
)
for table, part in ((SMALL, "knob_small"), (MEDIUM, "knob_medium"), (LARGE, "knob_large")):
    for k, spot in table.items():
        ch = k[-1].upper() if k[-2:] in ("_a", "_b") else ""
        base = k[:-2] if ch else k
        group = f"channel_{ch.lower()}" if ch else "headphones" if base.startswith("cue") else "mixer"
        id = f"{group}.{base}"
        put(part, id, spot, group, NAMES[base][1].format(ch), label=NAMES[base][0])
        P.place("knob_collar", f"{id}_collar", ph(spot[0], JOINT, "", 0.3), ph(spot[1], JOINT, "", 0.3), H, parent="case.panel")
        below("knob_pot", f"inside.pot_{k}", spot[0], spot[1], "inside.board")
        r1, r0 = RINGS[part]
        ring(spot, r1, r0, WHOLE if base in ("main", "cue_vol") else SPLIT)
for ch in "ab":
    put(
        "key_on",
        f"channel_{ch}.filter_on",
        KEY_ON[f"on_{ch}"],
        f"channel_{ch}",
        f"Filter on, channel {ch.upper()}",
        cap_text="ON",
    )
    put(
        "key_cue",
        f"headphones.cue_{ch}",
        CUE[f"cue_{ch}"],
        "headphones",
        f"Headphone cue, channel {ch.upper()}",
        cap_text=ch.upper(),
    )
    below("key_switch", f"inside.switch_on_{ch}", *KEY_ON[f"on_{ch}"], "inside.board")
    below("key_switch", f"inside.switch_cue_{ch}", *CUE[f"cue_{ch}"], "inside.board")
put(
    "key_mode",
    "mixer.mode",
    KEY_MODE,
    "mixer",
    "Mode: filter, filter and effect, effect; with both cue keys: MIDI mode",
    cap_text="MODE",
)
below("key_switch", "inside.switch_mode", *KEY_MODE, "inside.board")
for ch, s, y in (("a", SLOT_A, 216.0), ("b", SLOT_B, 190.8)):
    P.put(
        "fader_cap",
        f"channel_{ch}.fader",
        (ph(s["x"], "TOPR+BIG", "middle of its slot", 0.15), ph(y, "TOPR", "where it stands on the maker's render", 0.3)),
        f"channel_{ch}",
        f"Channel fader {ch.upper()}",
        slot=s,
        orientation="vertical",
        travel=dict(y0=190.3, y1=235.5, note="middle of the cap at both ends of the scale"),
        manual_ref="Volume Faders and Crossfader",
    )
    P.place(
        "fader_dust_strip",
        f"channel_{ch}.fader_strip",
        ph(s["x"], "TOPR+BIG", "", 0.3),
        ph(213.0, "TOPR+BIG", "", 0.6),
        Z(-PANEL - 0.45),
        parent="case.shell",
    )
    P.place(
        "fader_lever",
        f"channel_{ch}.fader_lever",
        est(s["x"], "under its cap", 0.5),
        est(y, "under its cap", 0.5),
        Z(-5.0),
        parent=f"channel_{ch}.fader",
    )
    P.place(
        "slide_pot",
        f"inside.slide_{ch}",
        est(s["x"], "under its cap", 0.5),
        est(213.0, "under its slot", 1.0),
        Z(-9.5),
        parent="inside.board",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (ph(59.75, "TOPR", "where it stands on the maker's render", 0.3), ph(SLOT_X["y"], "TOPR+BIG", "middle of its slot", 0.15)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=SLOT_X,
    cap=dict(
        w=ph(11.5, "TOPR+BIG", "at its foot", 0.4),
        d=ph(20.2, "TOPR+BIG", "at its foot", 0.2),
        h=ph(16.0, "BIG", "top above the panel", 0.3),
        color=CAPBLACK,
        finish="satin",
        line=True,
        line_color="#e9ecec",
    ),
    travel=dict(x0=38.9, x1=81.1, note="middle of the cap at both ends of the scale"),
    manual_ref="Volume Faders and Crossfader",
)
P.place(
    "fader_dust_strip",
    "mixer.crossfader_strip",
    ph(59.7, "TOPR+BIG", "", 0.4),
    ph(SLOT_X["y"], "TOPR+BIG", "", 0.3),
    Z(-PANEL - 0.45),
    rot=90,
    parent="case.shell",
)
P.place(
    "fader_lever",
    "mixer.crossfader_lever",
    est(59.75, "under its cap", 0.5),
    est(SLOT_X["y"], "under its cap", 0.5),
    Z(-5.0),
    rot=90,
    parent="mixer.crossfader",
)
P.place(
    "slide_pot",
    "inside.slide_x",
    est(59.7, "under its slot", 1.0),
    est(SLOT_X["y"], "under its slot", 0.5),
    Z(-9.5),
    rot=90,
    parent="inside.board",
)
METER = [190.83, 197.30, 203.85, 210.27, 216.85, 223.37, 229.94]
for ch, x in (("a", 50.42), ("b", 69.53)):
    ids = []
    for i, y0 in enumerate(METER):
        ids.append(f"channel_{ch}.level_{i + 1}")
        P.place(
            "meter_light_amber" if i < 2 else "meter_light_blue",
            ids[-1],
            ph(x, "TOPR+BIG", "", 0.08),
            ph(round(y0 + 2.485, 2), "TOPR", "", 0.08),
            H,
            parent="case.panel",
        )
    P.control_of(
        ids,
        f"channel_{ch}.level",
        (ph(x, "TOPR+BIG", "", 0.08), ph(212.87, "TOPR", "", 0.08)),
        f"channel_{ch}",
        f"Level meter, channel {ch.upper()}",
        "led_meter",
        c="photo",
        src="TOPR",
        tol=0.1,
        w=1.15,
        d=44.1,
        leds=dict(
            count=7, pitch=6.52, y0=193.3, w=1.15, d=4.97, colors=[AMBER] * 2 + ["#00b4ff"] * 5, shape="rect", off_color="#0b0c0e"
        ),
        orientation="vertical",
        function="level before the fader; the lights come on from the front upward",
    )
# sockets
wall = lambda part, id, spot, group, name, face, face_y, tol=0.2, **kw: P.put(
    part,
    id,
    (
        ph(spot[0], "RREAR+HREAR" if face == "rear" else "RFRONT+HFRONT", "", tol),
        ph(Z(spot[1]), "RREAR+HREAR" if face == "rear" else "RFRONT+HFRONT", "counted from the glossy panel down", 0.3),
    ),
    group,
    name,
    face=face,
    face_y=face_y,
    **kw,
)
wall("dc_jack", "rear.power", DC, "rear", "Power input 15 V, 1.2 A", "rear", 1.2, manual_ref="DC Power")
wall("usb_b", "rear.usb", USB, "rear", "USB", "rear", 1.2, label="USB", manual_ref="USB")
wall("rca_red", "rear.main_out_2", RCA2, "rear", "Main out 2 (right)", "rear", 0.4, manual_ref="OUTPUT Section")
wall("rca_white", "rear.main_out_1", RCA1, "rear", "Main out 1 (left)", "rear", 0.4, manual_ref="OUTPUT Section")
wall("lock_slot", "rear.lock", LOCK, "rear", "Lock slot", "rear", 0.4)
wall("phones_jack", "front.phones", PHONES, "front", "Headphones", "front", 293.6, label="PHONES", manual_ref="PHONES Section")
P.place("power_supply", "loose.power_supply", -80, 220, 0, shown=False, note="supplied with the unit")
P.place("usb_cable", "loose.usb_cable", -60, 60, 0, shown=False, note="supplied with the unit")
P.place("bag", "loose.bag", 240, HY, 0, shown=False, note="sold separately, or in a set")

# ---- 5. printing on the panel ------------------------------------------------------------------------------------------------------------------------------
P.print(
    "printed_fill",
    [41.3, 59.0, 78.5, 131.6],
    "TOPR+UB",
    color=FIELD,
    corner_r=0.5,
    note="field behind the headphone controls; everything else lies on it",
)
for t, a, b in (
    ("GAIN", [17.45, 42.94, 24.1, 45.77], [95.83, 42.96, 102.5, 45.74]),
    ("HI", [19.4, 70.1, 22.23, 72.66], [97.75, 70.1, 100.63, 72.74]),
    ("MID", [18.23, 97.24, 23.31, 99.87], [96.68, 97.24, 101.78, 99.85]),
    ("LOW", [17.81, 124.33, 23.69, 127.04], [96.26, 124.43, 102.04, 127.06]),
    ("FILTER", [13.14, 158.44, 22.26, 161.12], [91.49, 158.46, 100.64, 161.05]),
):
    print_word(t, a), print_word(t, b)
for x0, x1 in ((23.2, 24.03), (101.59, 102.48)):
    P.print(
        "printed_line",
        [x0 + 0.2, 158.0, x1 - 0.2, 161.6],
        "TOPR",
        points=[[(x0 + x1) / 2, 158.0], [(x0 + x1) / 2, 161.6]],
        line_mm=0.4,
        color=WHITE,
    )
print_word("FX", [25.05, 158.46, 28.2, 160.93], ORANGE), print_word("FX", [103.45, 158.46, 106.6, 161.0], ORANGE)
print_word("MAIN", [56.26, 43.2, 63.32, 45.79]), print_word("CUE VOL", [54.21, 83.66, 65.41, 86.42]), print_word(
    "CUE MIX", [54.21, 110.73, 65.65, 113.59]
)
print_word("A", [49.67, 184.48, 51.39, 187.19]), print_word("LEVEL", [55.75, 184.41, 64.12, 187.26]), print_word(
    "B", [68.68, 184.46, 70.42, 187.26]
)
for t, r in (
    ("+6", [58.4, 192.3, 61.17, 194.18]),
    ("+3", [58.36, 198.64, 61.14, 200.72]),
    ("0", [59.27, 205.19, 60.48, 207.32]),
    ("−3", [58.49, 211.75, 61.2, 213.88]),
    ("−6", [58.52, 218.22, 61.11, 220.27]),
    ("−15", [58.49, 224.78, 61.4, 226.82]),
    ("−30", [58.17, 231.38, 61.47, 233.42]),
):
    print_word(t, r)
# headphone sign between the round keys
P.print(
    "printed_path",
    [57.91, 122.65, 61.84, 126.1],
    "TOPR+UB",
    points=[
        [58.35, 125.0],
        [58.2, 124.4],
        [58.45, 123.6],
        [59.1, 123.0],
        [59.88, 122.85],
        [60.65, 123.0],
        [61.3, 123.6],
        [61.55, 124.4],
        [61.4, 125.0],
    ],
    line_mm=0.4,
    color=WHITE,
    note="headphone sign: band",
)
P.print(
    "printed_fill", [58.0, 124.35, 59.05, 126.1], "TOPR+UB", color=WHITE, corner_r=0.35, note="headphone sign: left ear"
), P.print("printed_fill", [60.7, 124.35, 61.75, 126.1], "TOPR+UB", color=WHITE, corner_r=0.35, note="headphone sign: right ear")
for r in ([54.27, 124.05, 56.9, 124.8], [63.11, 124.05, 65.59, 124.8]):
    P.print("printed_line", r, "TOPR+UB", points=[[r[0], 124.42], [r[2], 124.42]], line_mm=0.45, color=WHITE)
# words on the keys
for ch, x in (("a", 20.7), ("b", 99.1)):
    P.text("ON", word_box([x - 2.05, 166.3, x + 2.05, 168.7]), color=INK, on=f"channel_{ch}.filter_on")
P.text("MODE", word_box([56.17, 166.11, 63.67, 169.01]), color="#d7dadb", on="mixer.mode")
for ch, (x, y) in (("a", CUE["cue_a"]), ("b", CUE["cue_b"])):
    P.text(ch.upper(), word_box([x - 0.85, y - 1.3, x + 0.85, y + 1.3]), color=INK, on=f"headphones.cue_{ch}")


# scales of the faders: light grey-blue
def bar(x0, y0, x1, y1):
    P.print("printed_fill", [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)], "TOPR+BIG", color=SCALE)


for (rl0, rl1, rr0, rr1), (bl, br), (tl, tr) in (
    ((18.22, 18.86, 22.69, 23.23), (9.23, 32.23), ((9.17, 12.38), (29.04, 32.26))),
    ((96.71, 97.24, 101.11, 101.68), (87.67, 110.7), ((87.66, 90.9), (107.58, 110.71))),
):
    bar(rl0, 189.87, rl1, 236.0), bar(rr0, 189.87, rr1, 236.0)
    for y0, y1 in ((189.87, 190.74), (235.09, 236.0)):
        bar(bl, y0, rl0, y1), bar(rr1, y0, br, y1)
    for y in (196.54, 203.13, 209.72, 216.14, 222.72, 229.29):
        bar(tl[0], y - 0.3, tl[1], y + 0.3), bar(tr[0], y - 0.3, tr[1], y + 0.3)
bar(38.41, 256.88, 81.55, 257.46), bar(38.41, 261.61, 81.55, 262.16)
for x0, x1 in ((38.41, 39.36), (80.6, 81.55)):
    bar(x0, 247.89, x1, 256.88), bar(x0, 262.16, x1, 271.17)
for x0, x1 in ((43.74, 44.53), (49.02, 49.88), (70.28, 70.94), (75.5, 76.21)):
    bar(x0, 253.74, x1, 256.88), bar(x0, 262.16, x1, 265.42)
# end strips: only blank zones for sign, name and logo
P.brand([3.73, 3.66, 53.2, 10.89], "TOPR+UB", "round sign and product line name, light grey (about #aebfcc)", level=3.2)
P.brand([104.3, 3.11, 116.18, 11.45], "TOPR+UB", "maker logo, light grey", level=3.2)
P.brand([5.39, 283.23, 41.89, 289.25], "TOPR+UC", "model name in thin capitals, light grey-blue (about #a9c0d0)", level=3.2)
# rear and front wall
rear = lambda t, x0, z0, x1, z1, face="rear", src="RREAR+HREAR": P.text(
    t,
    Shape(
        dict(x0=x0, y0=Z(z0), x1=x1, y1=Z(z1), x=(x0 + x1) / 2, y=Z((z0 + z1) / 2), w=x1 - x0, h=round(z1 - z0, 2)),
        src,
        "photo",
        0.2,
        "box round the letters",
    ),
    face=face,
    color=REARINK,
)
real = lambda t, x0, x1, z0=-17.55, z1=-15.45: rear(t, x0, z0, x1, z1, src="HREAR+KREAR")
real("15V", 82.4, 85.8, -17.75, -15.6), real("1.2A", 72.8, 77.3, -17.75, -15.6), real("USB", 57.8, 62.5), real(
    "2", 43.25, 44.3
), real("MAIN OUT", 30.75, 41.6), real("1", 28.25, 29.0)
P.print(
    "printed_line",
    [78.2, Z(-16.45), 81.1, Z(-16.15)],
    "HREAR",
    face="rear",
    points=[[78.2, Z(-16.3)], [81.1, Z(-16.3)]],
    line_mm=0.3,
    color=REARINK,
    note="direct current sign: full line",
)
for x in (78.2, 79.25, 80.3):
    P.print(
        "printed_line",
        [x, Z(-17.2), x + 0.8, Z(-16.9)],
        "HREAR+RREAR",
        face="rear",
        points=[[x, Z(-17.05)], [x + 0.8, Z(-17.05)]],
        line_mm=0.3,
        color=REARINK,
        note="direct current sign: broken line",
    )
P.print(
    "printed_fill",
    [11.0, Z(-17.25), 13.3, Z(-15.4)],
    "HREAR+RREAR",
    face="rear",
    color=REARINK,
    corner_r=0.25,
    note="padlock sign, body; the letter in it belongs to the maker of the lock: left out",
)
P.print(
    "printed_path",
    [11.4, Z(-15.5), 12.9, Z(-13.9)],
    "HREAR+RREAR",
    face="rear",
    points=[
        [11.58, Z(-15.4)],
        [11.58, Z(-14.6)],
        [11.78, Z(-14.25)],
        [12.15, Z(-14.1)],
        [12.52, Z(-14.25)],
        [12.72, Z(-14.6)],
        [12.72, Z(-15.4)],
    ],
    line_mm=0.4,
    color=REARINK,
    note="padlock sign, shackle",
)
P.brand(
    [91.3, Z(-17.2), 113.1, Z(-1.8)],
    "HREAR+KREAR",
    "maker logo, light grey-green (about #c9d6d2); two real units have it 1.7 mm further out than the maker's render",
    face="rear",
)
rear("PHONES", 93.64, -4.69, 104.61, -2.01, "front", "RFRONT+HFRONT")

# ---- 6. proof and words --------------------------------------------------------------------------------------------------------------------------------------
for src, name in (
    ("BIG", "big"),
    ("HERO", "hero"),
    ("COVER", "cover"),
    ("GC", "gc0"),
    ("UA", "ua"),
    ("UB", "ub"),
    ("HFRONT", "hfront"),
    ("HREAR", "hrear"),
    ("KREAR", "krear"),
    ("KFRONT", "kfront"),
    ("BFAD", "bfad"),
    ("BKNOB", "bknob"),
    ("BSIDE", "bside"),
    ("FSIDE", "fsidea"),
    ("FSIDE2", "fsideb"),
    ("FCOR", "fcor"),
    ("GTOP", "gtop"),
    ("ITOP", "itop"),
    ("KTOP", "ktop"),
    ("SET1", "ka1"),
    ("SET3", "ka3"),
):
    P.camera_file(
        src,
        f"work/cam-{name}.json",
        note="solved on the printed words, rings and scale ends of the panel; a fifth of them kept out as the test",
    )
P.gaps = [
    "No drawing with sizes was found: the maker's manuals (English, German, French, Spanish, Japanese, setup guides) hold renders only and name no outer size. All sizes are read from the renders and photos, scaled by the width of 120 mm.",
    "No inside picture of an opened Z1 was found (looked for pictures on shops, repair and used gear sites): the pieces under the panel are estimates taken from the sister unit X1, which has the same tub, and from standard parts.",
    "The maker's renders show the red and the white RCA socket swapped; three real units have red at 2 and white at 1: the real units are followed here.",
    "The light diagonal field on the panel in the maker's renders is a reflection, not a print.",
    "Not seen in any picture: thickness of the end strips and the walls, bore of the caps, switch and shaft heights (estimates, all hidden).",
]
P.brief = dict(
    summary="Narrow black two-channel mixer controller, 120 x 294 mm: a mirror-black panel between two raised, brushed end strips, thirteen tall fluted knobs with white pointers in three sizes, two channel faders and a crossfader, two level meters that only show when lit, and five lit keys.",
    start_from="native-instruments-traktor-kontrol-x1-mk1: same case, strips, feet; other wall openings, other screws in the flat bottom, a glossy panel in place of the brushed plate.",
    new_shapes=[
        "three fluted caps with the same skirt and a white pointer rib",
        "fader cap with curved long sides and a white line over its ends",
        "low round cue key with a light field",
        "level lights that shine through the panel",
    ],
)
P.play = [
    "GAIN, HI, MID, LOW: level and equaliser of the channel; the knobs click in the middle.",
    "FILTER: filter of the channel; with MODE it also sets the amount of an effect.",
    "ON under each filter knob switches the filter or the effect on (blue).",
    "MODE changes what the FILTER knobs do.",
    "Channel faders set the volume, the crossfader blends between A and B.",
    "A and B with the headphone sign send a channel to the headphones; CUE MIX blends it with the main signal, CUE VOL is the headphone volume.",
    "MAIN sets the volume at the MAIN OUT sockets.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
