"""Korg handytraxx play packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)

Numbers: pub = stated by Korg, drw = read off the to-scale drawings in Korg's manual, photo = measured on Korg's 2400 px renders whose cameras
were solved on the printing and the 428 speaker holes (or on photos of real units where the note says so), est = estimate with its reason.
x from the left edge, y from the rear edge toward the player, z above the desk."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "korg-handytraxx-play"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
M = "manual/a179fc60a4266b29f2f0eb82c3eb0887.pdf"
for k, n, t, dr in (
    ("M6", 6, "true-to-scale top view", 1),
    ("M7", 7, "control panel, larger", 1),
    ("M8", 8, "socket panel on the right side", 1),
    ("M9", 9, "front view with the cover locked and unlocked", 1),
    ("M10", 10, "underside with battery door", 1),
    ("M21", 21, "stylus and cartridge", 0),
):
    P.source(
        k, M, page=n, title=f"Owner's Manual (30 July 2025), p.{n}: {t}", tag="drw" if dr else None, tol=0.15 if dr else None
    )
P.source(
    "SPEC",
    url="https://www.korg.com/us/products/dj/handytraxx_play/specifications.php",
    title="Korg product page: specifications",
    kind="page",
)
P.source(
    "ROT",
    "manual/02e9cc39003ba1ad3fb10c866d27ba34.pdf",
    page=1,
    title="Korg guide: turning the control panel by 180 degrees, photos of the opened panel",
)
P.source(
    "MMG",
    "manual/b96fd129823eafd09384546d0d36deaf.pdf",
    page=1,
    title="Korg guide: replacing the cartridge, close photos of the head",
)
P.source("ACG", "manual/d146e35cda602d8dec0ebbb4ed5536dc.pdf", page=1, title="Korg guide: plugs of the AC adapter")
for k, f, t in (
    ("RTOP", "co_handytraxx_play_top01.jpg", "Maker render, straight from above, arm in its clip, 2400 px"),
    ("RTOP2", "co_handytraxx_play_top02.jpg", "Maker render, straight from above, arm on a record, clip open, 2400 px"),
    ("RLID", "co_handytraxx_play_top03.jpg", "Maker render, closed cover from above, 2400 px"),
    ("RFRONT", "co_handytraxx_play_front01.jpg", "Maker render, front, high, bare platter, 2400 px"),
    ("RFRONT2", "co_handytraxx_play_front02.jpg", "Maker render, front, high, with a 12-inch record, 2400 px"),
    ("RSIDE", "co_handytraxx_play_side.jpg", "Maker render, right side, straight, 2400 px"),
    ("RSLANT", "co_handytraxx_play_slant01.jpg", "Maker render, right front corner, high, with a 7-inch record, 2400 px"),
    ("RSHUT", "co_handytraxx_play_slant02.jpg", "Maker render, closed cover at an angle, 2400 px"),
    ("B2", "bonedo_02_Korg_handytraxx_play_Seitlich_Front.jpg", "Real photo, left front corner"),
    ("B4", "bonedo_04_Korg_handytraxx_play_Deckel.jpg", "Real photo, closed cover with handle and buckles"),
    ("B5", "bonedo_05_Korg_handytraxx_play_Top.jpg", "Real photo from above"),
    ("B6", "bonedo_06_Korg_handytraxx_play_Front.jpg", "Real photo, front, low"),
    ("B7", "bonedo_07_Korg_handytraxx_play_Seite.jpg", "Real photo, right side"),
    ("B8", "bonedo_08_Korg_handytraxx_play_Teller.jpg", "Real close-up, platter mat and spindle"),
    ("B9", "bonedo_09_Korg_handytraxx_play_Tonabnehmer.jpg", "Real close-up, head, cartridge and fader cap"),
    ("B10", "bonedo_10_Korg_handytraxx_play_Tonarmbasis.jpg", "Real close-up, arm base, clip and pressure knob"),
    ("B11", "bonedo_11_Korg_handytraxx_play_Back.jpg", "Real photo, rear"),
    ("B12", "bonedo_12_Korg_handytraxx_play_Lieferumfang.jpg", "Real photo, supplied items"),
    ("B17", "bonedo_17_Korg_handytraxx_play_Delay.jpg", "Real close-up, delay section"),
    ("B18", "bonedo_18_Korg_handytraxx_play_Looper_Filter.jpg", "Real close-up, looper and filter section"),
    ("HBOT", "imageflux_IMG_1788076567323.jpg", "Real photo of a used unit, straight from below, 1280 px"),
    ("HHEAD", "imageflux_IMG20260830162224.jpg", "Real close-up of a used unit, head from the front"),
    ("HSIDE", "imageflux_IMG20260830162246.jpg", "Real photo of a used unit, right side"),
    ("HACC", "imageflux_IMG20260830162442.jpg", "Real photo of a used unit, slip mat, slip sheet, adapter and plugs"),
    ("GFAD", "loom-app_240124korghandytraxxplay_03.jpg", "Real photo, crossfader cap in the hand, latch recess"),
    ("GPAN", "loom-app_240124korghandytraxxplay_04.jpg", "Real close-up, control panel"),
    ("KBAT", "korg_16ba56312425e1a624769d3b08392559_pc.jpg", "Maker photos, among them the open battery compartment"),
    ("KPAN", "korg_6029889289e2d43c06ef5e36b2f8d747_pc.jpg", "Maker photo, control panel close up"),
    ("AFHEAD", "audiofanzine_korg-handytraxx-play-6638833.png", "Real close-up, head with a cartridge of another maker"),
):
    P.source(k, f, title=t)

# ---- numbers with their source ---------------------------------------------------------------------------------------------
m6 = lambda v, how=None, tol=0.15: drw(v, "M6", how, tol)
m8 = lambda v, how=None, tol=0.15: drw(v, "M8", how, tol)
m9 = lambda v, how=None, tol=0.2: drw(v, "M9", how, tol)
m10 = lambda v, how=None, tol=0.4: drw(v, "M10", how, tol)
sd = lambda v, how="side render, camera solved", tol=0.3: photo(v, "RSIDE", how, tol)
ph = lambda v, how="two solved renders agree", tol=0.3, src="RFRONT+RSLANT": photo(v, src, how, tol)
bo = lambda v, how="photo from below, camera solved on feet and handle notch", tol=1.0: photo(v, "HBOT", how, tol)
T = P.drawing("work/top.json", "M6")

# ---- small shapes ------------------------------------------------------------------------------------------------------------
R3 = lambda L: [[round(float(a), 3) for a in q] for q in L]


def arc(cx, cy, r, a0, a1, n=8, ry=None):
    return [
        [cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + (ry or r) * math.sin(math.radians(a0 + (a1 - a0) * k / n))]
        for k in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=8):
    a, b = w / 2 - r, d / 2 - r
    return R3(
        arc(cx + a, cy + b, r, 0, 90, n)
        + arc(cx - a, cy + b, r, 90, 180, n)
        + arc(cx - a, cy - b, r, 180, 270, n)
        + arc(cx + a, cy - b, r, 270, 360, n)
    )


disc = lambda dia, cx=0.0, cy=0.0, n=40: R3(arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1))
move = lambda L, dx, dy: R3([[a + dx, b + dy] for a, b in L])
sol = lambda L, c, src, tol=0.3, **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)


def clean(L, step=0.6):
    """drawing outline without double points and without points that lie on a straight run"""
    Q = [L[0]]
    for q in L[1:]:
        if math.hypot(q[0] - Q[-1][0], q[1] - Q[-1][1]) > step:
            Q.append(q)
    if math.hypot(Q[0][0] - Q[-1][0], Q[0][1] - Q[-1][1]) < step:
        Q.pop()
    return R3([q[:2] for q in Q])


def grow(L, g):
    """outline g mm wider all round"""
    n, S = len(L), sum(L[i][0] * L[(i + 1) % len(L)][1] - L[(i + 1) % len(L)][0] * L[i][1] for i in range(len(L)))
    s, out = (1 if S > 0 else -1), []
    for i in range(n):
        a, b, c = L[i - 1], L[i], L[(i + 1) % n]
        u = [b[0] - a[0], b[1] - a[1]]
        v = [c[0] - b[0], c[1] - b[1]]
        lu, lv = math.hypot(*u), math.hypot(*v)
        nu, nv = [s * u[1] / lu, -s * u[0] / lu], [s * v[1] / lv, -s * v[0] / lv]
        m = [nu[0] + nv[0], nu[1] + nv[1]]
        q = max(0.5, (m[0] ** 2 + m[1] ** 2) / 2)
        out.append([b[0] + g * m[0] / q, b[1] + g * m[1] / q])
    return R3(out)


CX, CY = 185.0, 139.95  # middle of the case in plan
A = lambda x, y, z=0.0: [round(x - CX, 3), round(y - CY, 3), round(z, 3)]
GREY, DARK, BLACK, METAL = "#c9c9c6", "#4a4d50", "#131314", "#c8c8c6"

# ---- body ---------------------------------------------------------------------------------------------------------------------
W, D = pub(370, "SPEC"), pub(280, "SPEC")
H = m9(
    54.7,
    "rim of the case, where the cover begins; the printed faces lie level with it (54.3 and 55.0 in two solved renders)",
    0.2,
)
FOOT = m9(1.6, "lowest part of the domed underside; the case itself rests on four feet", 0.2)
FEET = [("rl", 20.0, 19.2), ("rr", 350.0, 19.2), ("fl", 20.0, 260.4), ("fr", 350.0, 260.4)]
P.identity = dict(
    brand="Korg",
    model="handytraxx play",
    maker="Korg Inc.",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="on sale",
    naming='Show as "in the style of a portable scratch turntable with looper"; never as the maker\'s product.',
    colours=["light grey with black knobs, mat and tone arm"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m6(20.0, "outer corners of the case"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(84, "SPEC", "without cover, to the highest point"),
        depth_with_cover_mm=pub(286, "SPEC"),
        height_with_cover_mm=pub(87, "SPEC"),
        weight_kg=pub(2.3, "SPEC"),
    ),
    measured=dict(
        depth_mm=m6(279.91),
        height_with_cover_mm=m9(86.72),
        highest_point_mm=sd(83.1, "clip of the arm", 0.5),
        seam_z_mm=m9(43.2, "line between the lower and the upper half; here the case is widest"),
        lower_wall_edge_z_mm=m9(16.1),
    ),
    feet=dict(
        count=4,
        dia_mm=7.5,
        centres_mm=[dict(x=a, y=b) for _, a, b in FEET],
        shape="low black rubber domes at the ends of four round ribs",
    ),
    engine=dict(
        body_color=GREY,
        face_color=GREY,
        top_color=GREY,
        legend_color=DARK,
        legend_dim_color="#77797b",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case, cover, side panel", material="ABS (est)", finish="light grey, very fine matt grain", color=GREY, src="B5+RTOP"
    ),
    dict(
        part="top plate and control panel",
        material="plastic (est)",
        finish="same light grey, smooth matt",
        color=GREY,
        src="B10+RTOP",
    ),
    dict(part="knobs, keys, fader caps, tone arm", material="plastic", finish="black, satin", color=BLACK, src="B9+B10"),
    dict(
        part="platter", material="plated or polished metal (not stated)", finish="mirror-bright edge", color="#d6d6d4", src="B8"
    ),
    dict(
        part="platter mat",
        material="rubber or plastic (not stated)",
        finish="black, fine sandy grain, sunk maker logo",
        color="#1c1c1d",
        src="B8",
    ),
    dict(part="tone arm tube", material="metal", finish="nickel, mirror", color="#c9c3ba", src="B9+B10"),
    dict(part="three switches", material="metal", finish="bright, fine thread over the whole length", color=METAL, src="B7"),
]
P.specs = dict(
    drive="belt drive with digital rotation correction, DC servo motor",
    speeds="33 1/3, 45, 78 rpm",
    cartridge="stereo ceramic, MM can be fitted",
    tracking_force="5 to 6 g, 5.5 g normal",
    looper="about 20 s",
    filter="3 types",
    delay="feedback 0 to 80 %, time 1000 to 10 ms",
    crossfader="yes, with reverse switch",
    power="5 V through USB-C, or six AA cells",
    consumption_w=2.35,
    battery_life_h=11,
    speakers="two, behind the front grilles",
    aux_in="3.5 mm stereo",
    headphones="3.5 mm",
    weight_kg=2.3,
    included="AC adapter with five plugs, cover, slip mat, slip sheet, EP adapter, Quick Start Guide",
)
P.io = [
    dict(panel="right", what="headphones 3.5 mm with volume knob", count=1),
    dict(panel="right", what="output RCA, red and white", count=2),
    dict(panel="right", what="AUX IN 3.5 mm", count=1),
    dict(panel="right", what="DC 5V IN, USB-C", count=1),
    dict(panel="right", what="power key", count=1),
    dict(panel="right", what="slide switches: fader reverse, direct/master, MM/ceramic, speaker", count=4),
]
P.check("depth of the top view, scaled by the published width", 279.91, 280, "SPEC", 0.3)
P.check("height with the cover, front view scaled by the published width", 86.72, 87, "SPEC", 0.5)
P.check("highest point without cover, side render", 83.1, 84, "SPEC", 1.3)
P.check("depth with the cover: case 279.91 plus buckles 6.0", 285.9, 286, "SPEC", 0.4)

# ---- case --------------------------------------------------------------------------------------------------------------------
zb = lambda z: round(z - 1.6, 3)
HULL = [
    (92, 1.6),
    (73, 1.65),
    (60, 2.3),
    (47, 3.6),
    (32, 7.0),
    (22, 9.4),
    (15, 11.9),
    (6, 15.0),
    (1.5, 16.1),
    (1.1, 16.8),
    (0.97, 17.5),
    (0, 43.2),
]
hull = lambda up=0.0: R3([[a, zb(z) + up] for a, z in HULL])


def rib(x, y):
    sx, sy = (1 if x < CX else -1), (1 if y < CY else -1)
    v = (74.6 * sx, 54.4 * sy, 0)
    n = math.hypot(*v[:2])
    return [dict(ball=20.0, at=A(x, y, zb(1.7))), dict(cyl=[20.0, 88.0], at=A(x, y, zb(11.7)), axis=[round(q / n, 5) for q in v])]


CORNER = [(8.83, 10.9), (361.17, 10.9), (8.83, 268.95), (361.17, 268.95)]
WELLS = [
    (125.0, 23.3, 6.2),
    (245.0, 23.3, 6.2),
    (129.7, 140.7, 1.6),
    (239.9, 140.7, 1.6),
    (125.0, 256.7, 8.4),
    (245.0, 256.7, 8.4),
]
HOLES = [
    (23.006 + 3.5 * k + (1.75 if r % 2 else 0), 38.715 - 3.031 * r, r, k) for r in range(7) for k in range(30 if r % 2 else 31)
]  # left field; the right one is its mirror
THRU = lambda r, k: r < 6 and ((5 - r % 2 <= k <= 14 - r % 2) or (18 - r % 2 <= k <= 25 - r % 2))


def field(side):
    s = 1 if side == "l" else -1
    f = lambda x: s * (x - 77.0) if side == "l" else s * (x - 77.0)
    return [(round(f(x), 3), z, THRU(r, k)) for x, z, r, k in HOLES]


DOOR = R3(
    [[1.0, 83.0], [54.8, 83.0]]
    + arc(55.0, 85.4, 2.4, -80, 0, 5)
    + [[57.45, 134.35], [63.0, 134.35]]
    + arc(62.85, 139.8, 5.45, -90, 90, 14)
    + [[57.45, 145.25], [57.45, 194.4]]
    + arc(55.05, 194.5, 2.4, 0, 80, 5)
    + [[54.8, 196.9], [1.0, 196.9]]
)
sr = lambda y, z: [round(y - CY, 3), zb(z)]
SIDE_CUT = R3(
    [sr(43.2, 0), sr(43.2, 26.4)]
    + [sr(43.2 + 11.8 - 11.8 * math.cos(math.radians(t)), 26.4 + 11.8 * math.sin(math.radians(t))) for t in range(15, 91, 15)]
    + [sr(238.0 - 11.8 + 11.8 * math.sin(math.radians(t)), 26.4 + 11.8 * math.cos(math.radians(t))) for t in range(0, 91, 15)]
    + [sr(238.0, 0)]
)
P.part(
    "case_bottom",
    "Case, lower half",
    "chassis",
    dict(w=W, d=m6(279.91), h=m9(41.6, "from 1.6 to the seam at 43.2")),
    dims=dict(
        corner_r=m6(20.0),
        wall_lean=m9(0.97, "each wall leans in by this much from the seam to z 17.5"),
        wall_low_z=m9(16.1),
        belly_z=m9(1.6),
        dome_run=m9(92, "from the edge to the flat middle", 4),
        rib_dia=m10(20.0, "four ribs from the feet toward the middle"),
        rib_len=m10(92.3),
        rib_axis_z=sd(11.7, "ball end of the rib", 0.4),
        rib_tip_x=m10(94.6),
        rib_tip_y=m10(73.4),
        handle_notch_x0=m9(133.24),
        handle_notch_x1=m9(236.77),
        handle_notch_top_z=m9(39.13),
        handle_notch_rear_y=bo(244.6, "agrees with the opening in the top plate, 246.7"),
        handle_notch_corner_r=bo(13.5, "rear corners", 2),
        side_recess_y0=sd(43.3),
        side_recess_y1=sd(237.9),
        side_recess_top_z=sd(38.2),
        side_recess_depth=photo(5.6, "RSIDE+RSLANT", "ten marks of the panel in two renders: its face lies at x 364.2", 0.4),
        side_recess_corner_r=m8(11.8),
        speaker_hole_dia=m9(2.2),
        speaker_hole_count=m9(428, "counted in the drawing, 214 on each side", 0),
        speaker_hole_pitch_x=m9(3.5, tol=0.05),
        speaker_row_pitch=m9(3.03, tol=0.05),
        speaker_rows=m9(7, "rows of 31 and 30 holes in turn", 0),
        speaker_holes_open=photo(
            216,
            "RFRONT+B6",
            "only two groups on each side go through (10 and 8 holes wide, six rows); the others are blind dimples",
            4,
        ),
        screw_well_dia=m9(7.07),
        corner_screw_well_dia=m10(7.8),
        middle_screw_well_dia=bo(7.6, tol=0.6),
        logo_field_w=bo(91.0),
        logo_field_d=bo(31.5),
        logo_relief=est(0.4, "thin shadow line", 0.2),
        label_recess_w=bo(112, tol=1.5),
        label_recess_d=bo(36, tol=1.5),
        wall=est(2.5, "usual wall of a moulded case", 0.6),
    ),
    profile=sol(
        [dict(inset=hull(), w=370.0, d=279.91, r=20.0)]
        + [q for _, x, y in FEET for q in rib(x, y)]
        + [
            cut(inset=[[-2.0, zb(-1)], [-0.4, zb(17)], [0, zb(39.13)]], w=102.5, d=70.0, r=13.5, at=A(185.0, 280.2)),
            cut(box=[100.08, 22.58, 8], r=11.2, at=A(185.03, 257.97, zb(38.0))),
            cut(side=SIDE_CUT, w=17.4, at=[round(371.3 - CX, 3), 0, 0]),
        ]
        + [cut(cyl=[7.8, 14], at=A(x, y, zb(8))) for x, y in CORNER]
        + [cut(cyl=[7.6 if abs(y - 140) < 5 else 7.07, 18], at=A(x, y, zb(0.6))) for x, y, _ in WELLS]
        + [
            cut(xy=move(grow(DOOR, 0.25), -CX, -CY), h=15.6, at=[0, 0, -1]),
            cut(box=[111.0, 35.6, 0.3], r=0.4, at=A(185.0, 183.1, -0.1)),
            cut(box=[46.0, 104.0, 19.0], r=2, at=A(29.5, 139.8, 14.0)),
        ]
        + [cut(box=[111.5, 4.0, 24.0], at=[s * 108.0, round(280 - CY - 0.45 - 1.55, 3), zb(18.0)]) for s in (-1, 1)],
        "drw",
        "M9+M10+M6",
        0.3,
        base="1.6 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=GREY,
    finish="light grey, very fine matt grain",
    printed=[
        dict(
            text="maker logo in low relief, x 139 to 230, y 125 to 156, tops of the letters toward the handle: leave blank",
            src="HBOT",
        )
    ],
    detail=[
        "Seen from above 370 x 280 mm with 20 mm corners. The walls lean in by 1 mm toward the bottom and end in a small round edge at z 16.",
        "The underside is a shallow dome: 16 mm above the desk at the edge, 1.6 mm in the middle.",
        "Four round ribs of 20 mm run from the feet toward the middle and vanish in the dome after 92 mm; each ends in a ball over its foot.",
        "The handle notch is open to the front and to the underside; together with the opening in the top it leaves a grip bar 11 mm deep and 15.6 mm high.",
        "Front: 428 round holes in two fields. Only two groups in each field are open (dark), the rest are shallow dimples; the lowest row has no open hole.",
        "Right side: a long recess with round upper corners, open to the underside; the socket panel lies on its floor.",
        "The rear and the left wall are plain.",
    ],
    refs=[
        ("M9", "front view: walls, dome, notch, holes"),
        ("M10", "underside: ribs, door, screws"),
        ("HBOT", "whole underside of a real unit"),
        ("B6", "front of a real unit"),
        ("B7", "right side of a real unit"),
        ("B11", "plain rear wall"),
        ("RFRONT", "which holes are open"),
    ],
    build=[
        "Rounded box with the leaning walls and the domed bottom of the profile.",
        "Add the four ribs: 20 mm cylinders with a ball at the foot, axis 11.7 mm above the desk.",
        "Cut the handle notch, the side recess, ten screw wells, the label recess and the battery opening.",
        "The speaker fields stand in two shallow pockets of the front wall as pieces of their own; join them without a seam.",
    ],
    unknown=[
        "wall thickness and ribs inside",
        "depth of the blind holes",
        "left wall: no straight photo exists; drawing and angled photos show nothing on it",
    ],
)
FIELD = lambda only: [disc(2.2, x - 77.0, 30.0 - z, 12) for x, z, r, k in HOLES if THRU(r, k) or not only]
P.part(
    "speaker_field",
    "Speaker field in the front wall",
    "grille",
    dict(
        w=est(111.5, "the field is part of the wall; this is only the area that holds the holes", 3),
        hgt=est(24.0, "same", 2),
        protrude=est(1.9, "usual wall", 0.5),
    ),
    dims=dict(
        hole_dia=m9(2.2),
        holes=m9(214, "rows of 31 and 30 in turn", 0),
        open_holes=photo(108, "RFRONT", "two groups, 10 and 8 wide, in the upper six rows", 2),
        pitch_x=m9(3.5, tol=0.05),
        row_pitch=m9(3.03, tol=0.05),
        rows=m9(7, tol=0),
        first_hole_x=m9(23.0),
        top_row_z=m9(38.7),
        dimple_depth=est(0.9, "shallow shadow", 0.4),
        lean_deg=m9(2.2, "as the wall", 0.3),
    ),
    profile=sol(
        [
            dict(xy=rr(111.5, 24.0, 0.3), h=0.05, at=[0, 0, -0.3], colour="#070707"),
            dict(xy=rr(111.5, 24.0, 0.3), holes=FIELD(1), h=1.0),
            dict(xy=rr(111.5, 24.0, 0.3), holes=FIELD(0), h=0.9, at=[0, 0, 1.0]),
        ],
        "drw",
        "M9",
        0.15,
        base="1.9 behind the face of the front wall; x right and y down as seen from the front",
    ),
    look=dict(type="grille"),
    material="ABS (est)",
    colour=GREY,
    finish="as the case; no visible edge round the field",
    detail=[
        "In one piece with the case: build it as holes in the wall, without a seam.",
        "Rows from the top: five blind, ten open, three blind, eight open, five blind; the short rows begin and end half a step further in and have four blind ones at the outer end.",
        "The lowest row is blind.",
        "The right field is the mirror image.",
    ],
    refs=[("M9", "all holes"), ("RFRONT", "open and blind holes"), ("B6", "real front"), ("RSLANT", "right field at an angle")],
    build=["Round holes of 2.2 mm in the wall, 0.9 mm deep.", "Let the marked ones go through; dark behind them."],
    unknown=["the two speakers behind it"],
)
zt = lambda z: round(z - 43.2, 3)
TOPL = clean(T["F2294"].pts)
_i = max(
    range(len(TOPL)),
    key=lambda i: (
        math.dist(TOPL[i - 1], TOPL[i])
        if TOPL[i][1] > 250
        and TOPL[i - 1][1] > 250
        and abs(TOPL[i][0] - TOPL[i - 1][0]) > 95
        and 130 < min(TOPL[i][0], TOPL[i - 1][0]) < 140
        else -1
    ),
)
_a = arc(223.87, 257.9, 11.2, 0, -90, 8) + arc(
    146.2, 257.9, 11.2, -90, -180, 8
)  # the plate ends at the rear half of the hand opening
TOPL = R3(TOPL[:_i] + (_a if TOPL[_i - 1][0] > 200 else _a[::-1]) + TOPL[_i:])
PANL = rr(72.45, 267.42, 13.74, 327.495, 139.99, 12)
LATCH = ((57.35, 77.9, 101.5, 70.27, 85.75), (312.65, 292.1, 268.5, 299.73, 284.25))
bx = lambda a, b, y0, y1, z0, z1: dict(
    box=[round(abs(b - a), 3), round(y1 - y0, 3), round(z1 - z0, 3)], at=A((a + b) / 2, (y0 + y1) / 2, zt(z0))
)
P.part(
    "case_top",
    "Case, upper half",
    "chassis",
    dict(w=W, d=m6(279.91), h=m9(11.5, "from the seam at 43.2 to 54.7")),
    dims=dict(
        corner_r=m6(20.0),
        wall_lean=m9(0.77),
        rim_w=m6(5.04, "flat rim from the outer edge to the groove"),
        groove_w=m6(1.0),
        groove_corner_r=m6(14.96),
        plate_pocket_depth=est(2.0, "thickness of the plates is not visible", 0.6),
        handle_opening_w=m6(100.08),
        handle_opening_d=m6(22.58),
        handle_opening_r=m6(11.2),
        hinge_slot_w=m6(13.36),
        hinge_slot_d=m6(3.24),
        hinge_slot_depth=ph(3.0, "floor seen in the front render", 0.8, "RFRONT"),
        latch_deep_w=m9(20.6),
        latch_deep_z=m9(46.5),
        latch_low_w=m9(23.6),
        latch_low_z=m9(52.53),
        latch_depth=m6(3.7, "from y 276.1 to the wall"),
        latch_groove_l=m6(15.48),
        latch_groove_w=m6(2.18),
        latch_groove_depth=est(0.8, "thin shadow", 0.4),
        latch_tongue_l=m6(7.6, "part of the step that reaches over the deep pocket"),
        latch_tongue_t=photo(1.4, "RFRONT", "its front face, scaled by the wall above the seam", 0.3),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [0.6, 11.1], [0.77, 11.35], [1.1, 11.5]], w=370.0, d=279.91, r=20.0),
            cut(xy=move(grow(TOPL, 0.55), -CX, -CY), h=4, at=[0, 0, zt(52.7)]),
            cut(xy=move(grow(PANL, 0.6), -CX, -CY), h=14, at=[0, 0, -1]),
            cut(cyl=[191.0, 14], at=A(102.5, 132.5, -1)),
            cut(cyl=[41.5, 14], at=A(195.04, 35.0, zt(48.5))),
            cut(box=[100.08, 22.58, 16], r=11.2, at=A(185.03, 257.97, -1)),
        ]
        + [cut(**bx(a, b, 1.76, 5.6, 51.5, 56)) for a, b in ((73.35, 86.71), (283.33, 296.70))]
        + [cut(**bx(a, b, 276.1, 282, 46.5, 56)) for a, b, *_ in LATCH]
        + [cut(**bx(b, c, 276.1, 282, 52.53, 56)) for a, b, c, *_ in LATCH]
        + [cut(**bx(b, e, 276.1, 278.18, 51.7, 56)) for a, b, c, d, e in LATCH]
        + [
            q
            for a, b, c, d, e in LATCH
            for q in (
                bx(d, b + (0.3 if b < 185 else -0.3), 275.6, 279.5, 51.1, 51.7),
                bx(d, b + (0.3 if b < 185 else -0.3), 278.18, 279.5, 51.6, 52.53),
            )
        ],
        "drw",
        "M6+M9",
        0.3,
        base="43.2 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=GREY,
    finish="light grey, very fine matt grain",
    detail=[
        "A ring 11.5 mm high round the whole deck, with a hairline seam to the lower half.",
        "Its flat rim is 5 mm wide; a groove 1 mm wide with a dark floor separates it from the two plates.",
        "Round the handle opening the rim widens and is the grip itself.",
        "Two slots at the rear take the hooks of the cover.",
        "At the front two L-shaped recesses: a shallow step in the rim runs outward as a thin tongue over a deep pocket; the buckle slides under this tongue. A shallow groove runs along the outer half of the step.",
    ],
    refs=[
        ("M6", "rim, groove, slots and recesses"),
        ("M9", "recesses from the front"),
        ("B6", "recesses of a real unit"),
        ("GFAD", "recess close up"),
        ("RSLANT", "rim and groove at the corner"),
    ],
    build=[
        "Rounded box in line with the lower half.",
        "Pocket for both plates, then the openings.",
        "Slots; latch recesses with step, tongue and groove.",
    ],
    unknown=["ribs and wall thickness inside"],
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=m6(284.0), d=m6(268.0), h=est(2.0, "usual moulded plate", 0.6)),
    dims=dict(corner_r=m6(14.0), handle_cut_r=m6(14.6, "concave curves beside the handle opening"), gap_to_rim=m6(1.0)),
    profile=dict(
        kind="outline",
        xy=move(TOPL, -148.03, -140.0),
        holes=[
            disc(q[2], q[0] - 148.03, q[1] - 140.0, 96)
            for q in ((102.5, 132.5, 187.5), (195.04, 35.0, 39.93), (265.02, 67.5, 45.9), (265.1, 109.55, 8.6))
        ],
        h=2.0,
        c="drw",
        src="M6",
        tol=0.15,
        note="outline of the drawing with the cut round the handle; four round openings: platter 187.5, EP adapter 39.93, disc of the arm base 45.9, bush of the clip 8.6",
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=GREY,
    finish="light grey, smooth matt",
    detail=[
        "One plate from the left rim to the control panel, level with the rim.",
        "Its front edge runs in two S-shaped curves round the handle opening.",
        "Printed: maker logo and model name in dark grey, right-aligned under the arm clip.",
    ],
    refs=[
        ("M6", "outline and openings"),
        ("RTOP", "straight from above"),
        ("B10", "surface and edge close up"),
        ("B5", "real unit from above"),
    ],
    build=[
        "Flat plate with the outline of the profile.",
        "Openings: platter well, EP adapter, round disc of the arm base, bush of the clip.",
    ],
)
P.part(
    "control_panel",
    "Control panel",
    "plate",
    dict(w=m6(72.45), d=m6(267.42), h=est(2.0, "usual moulded plate", 0.6)),
    dims=dict(corner_r=m6(13.74), gap_to_top_plate=m6(1.24), screw_count=m6(4, tol=0)),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=GREY,
    finish="light grey, smooth matt; dark grey printing",
    detail=[
        "A plate of its own with four screws: it can be taken out and put back turned by 180 degrees for left-handed use.",
        "All words, frames and scales are printed in dark grey.",
    ],
    refs=[
        ("M7", "all controls"),
        ("RTOP", "straight from above"),
        ("KPAN", "maker close-up"),
        ("ROT", "panel taken out"),
        ("GPAN", "real close-up"),
    ],
    build=["Rounded plate, one opening for every control.", "Four countersunk screw seats of 6.5 mm."],
)
P.part(
    "control_frame",
    "Black frame under the control panel",
    "other",
    dict(
        w=ph(70.0, "just inside the panel", 3, "ROT"),
        d=ph(262.0, "just inside the panel", 4, "ROT"),
        h=est(3.0, "only darkness is visible through the slots", 2),
    ),
    profile=sol([dict(box=[70.0, 262.0, 3.0], r=11)], "photo", "ROT", 3, base="43.4 above the desk"),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0a0a0b",
    finish="matt black",
    detail=["Held to the panel by six screws; it carries faders, switches and boards. Seen only as black floor in the slots."],
    refs=[("ROT", "photos of the opened panel"), ("RSLANT", "black in the slots")],
    build=["Plain black plate below the slots."],
    unknown=["true shape"],
)
for i, (a, b) in enumerate(((73.35, 86.71), (283.33, 296.70))):
    P.part(
        f'hinge_insert_{"lr"[i]}',
        f'Hinge insert, {("left", "right")[i]}',
        "hinge",
        dict(w=m6(13.36), d=m6(3.24), h=est(1.0, "only its top is visible", 0.5)),
        dims=dict(ribs=m6(2, "two small upright walls", 0), rib_pitch=m6(5.6, tol=0.4)),
        profile=sol(
            [
                dict(box=[13.16, 3.1, 0.6]),
                dict(box=[1.6, 2.0, 1.6], at=[-2.8, 0.4, 0]),
                dict(box=[1.6, 2.0, 1.6], at=[2.8, 0.4, 0]),
            ],
            "drw",
            "M6",
            0.3,
        ),
        look=dict(type="hinge"),
        material="plastic",
        colour="#6e6f70",
        finish="matt, darker than the case",
        refs=[("M6", "slot with two walls"), ("B11", "slots at the rear of a real unit"), ("B8", "slot close up")],
        build=["Small dark block with two walls on the floor of the slot."],
        unknown=["depth"],
    )

# ---- underside ----------------------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=m9(7.5), h=est(4.5, "2.6 stands out of the rib, the rest sits in it", 0.8)),
    dims=dict(stands_out=m9(2.6), base_dia=m10(8.06)),
    profile=dict(
        kind="revolve",
        base="desk",
        rz=[[0, 0], [1.0, 0.08], [2.0, 0.5], [2.8, 1.25], [3.4, 2.1], [3.75, 2.6], [4.0, 2.9], [4.0, 4.5], [0, 4.5]],
        c="drw",
        src="M9",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0e",
    finish="matt black",
    refs=[("M9", "outline"), ("HBOT", "four black discs"), ("RSIDE", "side view"), ("KBAT", "close view")],
    build=["Revolve the profile."],
)
cross = lambda w, t, h, z: [cut(box=[w, t, h], at=[0, 0, z]), cut(box=[t, w, h], at=[0, 0, z])]
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=bo(5.4, "head in the well", 0.6), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(cross_w=est(3.0, "usual for this head", 0.5)),
    profile=sol([dict(rz=[[0, 0], [2.7, 0], [2.7, 0.9], [2.0, 1.8], [0, 2.0]])] + cross(3.0, 0.65, 2, 1.0), "photo", "HBOT", 0.6),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8f",
    finish="plated, cross recess",
    refs=[("HBOT", "ten wells with screws"), ("M10", "corner screws")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["how deep the heads lie"],
)
DOTS = [(40.4 + 2.167 * c, 87.0 + (1.256 if c % 2 else 0) + 2.512 * k) for c in range(7) for k in range(42 if c % 2 else 43)]
dome = (
    lambda x: 1.6
    + [
        (b[1] - 1.6) + (a[1] - b[1]) * (b[0] - x) / (b[0] - a[0])
        for a, b in zip(sorted(HULL), sorted(HULL)[1:])
        if a[0] <= x <= b[0]
    ][0]
)
DX, DY = 34.65, 139.95
SHELLX = [(0.9, 16.1), (1.5, 16.0), (6, 15.0), (15, 11.9), (22, 9.4), (32, 7.0), (47, 3.6), (60, 2.3), (69, 1.8)]
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=m10(67.3), d=m10(113.9), h=m10(14.5, "it follows the dome and turns up at the wall")),
    dims=dict(
        corner_r=m10(2.7),
        tab_w=m10(10.9),
        tab_l=m10(10.9),
        gap=bo(0.25, tol=0.15),
        wall=est(2.5, "usual wall", 0.6),
        dot_dia=m10(1.5),
        dot_count=m10(298, "seven upright columns of 43 and 42 dots in turn", 6),
        dot_pitch_x=m10(2.17, tol=0.05),
        dot_pitch_y=m10(2.51, tol=0.05),
        dot_h=est(0.35, "shadow only", 0.2),
    ),
    profile=sol(
        [
            dict(
                pts=R3(
                    [[x - DX, zb(z)] for x, z in SHELLX]
                    + [[x - DX + (0.8 if x < 3 else 0), zb(z) + 2.5] for x, z in SHELLX[::-1]]
                ),
                d=118.0,
                within=dict(xy=move(DOOR, -DX, -DY), h=30.0, at=[0, 0, -5]),
            ),
            cut(cyl=[3.2, 6], at=[round(62.85 - DX, 2), round(139.8 - DY, 2), -1]),
        ]
        + [
            dict(cyl=[1.5, 0.8], at=[round(x - DX, 3), round(y - DY, 3), round(zb(dome(x)) - 0.35, 3)], bevel=0.0)
            for x, y in DOTS
        ]
        + [dict(box=[8.0, 4.0, 3.0], at=[round(58.0 - DX, 2), round(y - DY, 2), 4.2]) for y in (92.0, 186.0)]
        + [
            dict(box=[34.0, 9.0, 0.6], at=[round(33.0 - DX, 2), round(y - DY, 2), 13.0], colour="#151515")
            for y in (101.0, 127.0, 153.0, 179.0)
        ],
        "drw",
        "M10",
        0.4,
        base="1.6 above the desk; the point is the middle of the door in plan",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=GREY,
    finish="as the case",
    detail=[
        "It reaches from the left wall 57 mm inward and follows the dome of the underside.",
        "A round tab in the middle of its inner edge takes one screw.",
        "A band of 298 small round dots gives grip along the inner edge.",
        "Two hooks stand out from its inner edge under the case; four black foam strips on ribs press on the cells.",
        "Below it six AA cells: three side by side, two in line, each cell the other way round than its neighbour.",
    ],
    motion=dict(kind="lift off after loosening the screw", axis="z"),
    refs=[
        ("M10", "outline and dots"),
        ("HBOT", "real door with its dots"),
        ("KBAT", "door taken off, inside with four black foam strips"),
    ],
    build=["Cut it out of the dome of the case with a gap of 0.25 mm.", "Add the dots.", "Hole for the screw."],
    unknown=["inner ribs"],
)
P.part(
    "door_screw",
    "Screw of the battery door",
    "screw",
    dict(dia=bo(6.2, tol=0.5), h=est(2.0, "usual pan head", 0.6)),
    profile=sol([dict(rz=[[0, 0], [3.1, 0], [3.1, 0.8], [2.3, 1.7], [0, 2.0]])] + cross(3.2, 0.7, 2, 1.0), "photo", "HBOT", 0.5),
    look=dict(type="screw"),
    material="steel",
    colour="#9a8f78",
    finish="plated, slightly yellow",
    refs=[("HBOT", "head in the tab"), ("M10", "place")],
    build=["Pan head with a cross recess, level with the door."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=bo(110.1), d=bo(34.7), h=est(0.1, "sticker", 0.05)),
    dims=dict(corner_r=bo(0.6, tol=0.4)),
    profile=sol([dict(xy=rr(110.1, 34.7, 0.6), h=0.1)], "photo", "HBOT", 1.0, base="floor of its shallow recess; it points down"),
    look=dict(type="label"),
    material="printed film",
    colour="#e4e4de",
    finish="white, black print",
    printed=[
        dict(text=t, src="HBOT")
        for t in (
            "maker logo: leave blank",
            "MODEL: HNDYTRX PLAY",
            "BATTERY: AA SIZE (LR6) x 6 (9V)",
            "AC ADAPTER DC5V 2A",
            "FCC text in five lines",
            "CAN ICES-003 (B) / NMB-003 (B)",
            "MADE IN CHINA",
            "RCM, UKCA, CE, China RoHS 10 and crossed-out bin marks",
            "serial number field and maker address: not written out here",
        )
    ],
    refs=[("HBOT", "whole label"), ("KBAT", "at an angle")],
    build=['Thin white film with the lines of "printed"; the tops of the letters point to the handle.'],
)
P.part(
    "battery_cell",
    "AA cell",
    "other",
    dict(dia=est(14.5, "standard size LR6", 0.1), h=est(50.5, "standard size LR6", 0.3)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [7.1, 0], [7.25, 0.3], [7.25, 48.6], [6.9, 49.0], [2.75, 49.0], [2.75, 50.5], [0, 50.5]],
        c="est",
        src="KBAT",
        tol=0.3,
    ),
    look=dict(type="battery"),
    material="steel jacket",
    colour="#b9b9b6",
    finish="printed film; brand differs",
    refs=[("KBAT", "six cells in the open compartment"), ("M10", "how they lie")],
    build=["Standard AA cell; hidden behind the door."],
)

# ---- platter --------------------------------------------------------------------------------------------------------------------
PX, PY = m6(102.5, "platter circles"), m6(132.5, "platter circles")
P.part(
    "platter_well",
    "Platter well",
    "ring",
    dict(dia=est(190.6, "hidden below the plate", 1.5), h=est(6.0, "only darkness is visible in the gap", 2)),
    dims=dict(
        opening_dia=photo(187.5, "RTOP", "edge of the plate at 36 angles; same in both angled renders", 0.3),
        gap=photo(1.8, "RTOP", "black ring between plate and platter", 0.3),
    ),
    profile=dict(
        kind="revolve",
        base="46.7 above the desk",
        rz=[[0, 0], [95.3, 0], [95.3, 6.0], [94.2, 6.0], [94.2, 1.0], [0, 1.0]],
        c="est",
        src="RFRONT",
        tol=2,
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#0a0a0b",
    finish="black",
    refs=[("RFRONT", "black gap"), ("RSLANT", "black gap"), ("RTOP", "width of the gap"), ("B8", "gap on a real unit")],
    build=["Dark tub under the platter."],
    unknown=["true depth and shape"],
)
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=m6(183.9), h=est(6.1, "top at 57.1; the lower edge is hidden in the well", 1)),
    dims=dict(
        top_dia=m6(177.3, "inner edge of the bright bevel"),
        edge_z=ph(55.2, "lower end of the bevel; edge fitted at many angles", 0.3),
        top_z=ph(57.0, tol=0.3),
        bevel_w=m6(3.3),
        mat_bed_depth=est(1.6, "thickness of the mat", 0.4),
    ),
    profile=dict(
        kind="revolve",
        base="51.0 above the desk",
        rz=[
            [0, 0],
            [90.5, 0],
            [91.95, 0.8],
            [91.95, 3.9],
            [91.75, 4.25],
            [88.95, 5.8],
            [88.65, 6.0],
            [88.4, 6.0],
            [88.4, 4.5],
            [0, 4.5],
        ],
        c="photo",
        src="RFRONT+RSLANT",
        tol=0.3,
    ),
    look=dict(type="turntable_platter"),
    material="bright plated or polished metal (not stated)",
    colour="#d6d6d4",
    finish="mirror-bright bevel",
    detail=[
        "Seven-inch platter without strobe dots; only its bevelled rim is visible round the mat.",
        "It stands 2.4 mm above the plate; a black gap of 1.8 mm runs round it.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[("M6", "circles"), ("RFRONT", "bevel at the front"), ("B8", "real rim"), ("RSLANT", "rim at the left")],
    build=["Revolve the profile; metal with clear reflections."],
    unknown=["underside and belt"],
)
P.part(
    "platter_mat",
    "Platter mat",
    "other",
    dict(dia=photo(176.7, "RFRONT+RSLANT+RTOP", "edge fitted at many angles", 0.5), h=est(1.6, "step at the middle hole", 0.4)),
    dims=dict(
        hole_dia=photo(32.5, "RTOP", None, 0.4),
        logo_w=m6(52.6),
        logo_d=m6(18.4),
        logo_depth=est(0.3, "sunk letters, thin shadow", 0.15),
    ),
    profile=sol(
        [dict(xy=disc(176.7, n=120), holes=[disc(32.5, n=48)], h=1.6)], "photo", "RTOP+RFRONT", 0.4, base="55.5 above the desk"
    ),
    look=dict(type="platter"),
    material="rubber or plastic (not stated)",
    colour="#1c1c1d",
    finish="matt black, fine sandy grain",
    printed=[dict(text="maker logo sunk into the mat, x 35.1 to 87.7, y 123.3 to 141.7 at rest: leave blank", src="M6+B8")],
    refs=[("B8", "real mat with sunk logo and middle hole"), ("RFRONT", "mat and its edge"), ("M6", "place of the logo")],
    build=["Flat disc with a round hole.", "Sink the blank logo field by 0.3 mm or leave it plain."],
)
P.part(
    "hub",
    "Hub in the middle of the platter",
    "other",
    dict(dia=photo(32.4, "RTOP", "fills the hole of the mat", 0.5), h=est(0.6, "low step", 0.3)),
    dims=dict(disc_dia=photo(26.8, "RTOP", "inner circle of the recess", 0.5)),
    profile=sol(
        [dict(rz=[[0, 0], [16.2, 0], [16.2, 0.15], [13.4, 0.15], [13.4, 0.45], [13.2, 0.6], [0, 0.6]])],
        "photo",
        "RTOP+B8",
        0.5,
        base="55.5 above the desk",
    ),
    look=dict(type="platter"),
    material="plastic",
    colour="#202021",
    finish="matt black, fine grain",
    refs=[("B8", "disc in the recess"), ("RFRONT", "recess"), ("RTOP", "circles")],
    build=["Low disc inside the hole of the mat, about 1.5 mm below its face."],
)
P.part(
    "spindle_clip",
    "Retaining clip at the spindle",
    "ring",
    dict(dia=photo(11.6, "RTOP+RFRONT", None, 0.5), h=est(0.6, "usual spring clip", 0.2)),
    dims=dict(inner_dia=m6(7.1), notches=photo(3, "B8+RTOP", "open places between ring and spindle", 1)),
    profile=sol(
        [
            dict(xy=disc(11.6, n=36), holes=[disc(7.3, n=24)], h=0.6),
            cut(cyl=[2.4, 2], at=[2.6, -3.2, -0.5]),
            cut(cyl=[2.4, 2], at=[-3.9, -1.2, -0.5]),
            cut(cyl=[2.4, 2], at=[1.4, 3.8, -0.5]),
        ],
        "photo",
        "B8",
        0.5,
        base="55.6 above the desk",
    ),
    look=dict(type="ring"),
    material="steel",
    colour="#cfcfce",
    finish="bright",
    refs=[("B8", "clip on a real unit"), ("RFRONT", "clip in the render")],
    build=["Flat ring with three notches."],
    unknown=["exact outline"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=m6(7.1), h=ph(20.0, "top at 75.25", 0.2)),
    dims=dict(dome_z=ph(72.3, tol=0.4), waist=photo(0.2, "B8", "a faint wider step a third of the way up", 0.15)),
    profile=dict(
        kind="revolve",
        base="55.25 above the desk",
        rz=R3(
            [[0, 0], [3.55, 0], [3.55, 16.7]]
            + [[3.4 * math.cos(math.radians(t)), 16.8 + 3.2 * math.sin(math.radians(t))] for t in range(0, 91, 10)]
        ),
        c="photo",
        src="RFRONT+RSLANT",
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c4c1bb",
    finish="brushed shaft, mirror-bright dome",
    refs=[("B8", "dome and shaft"), ("RSLANT", "height above a record"), ("M6", "circle")],
    build=["Revolve the profile."],
)
EX, EY = m6(195.04), m6(35.0)
P.part(
    "adapter_seat",
    "Seat of the EP adapter",
    "ring",
    dict(
        dia=est(41.0, "just wider than the opening", 0.8),
        h=est(6.0, "its floor shows through the adapter, the depth cannot be read", 1.5),
    ),
    dims=dict(opening_dia=m6(39.93)),
    profile=dict(
        kind="revolve",
        base="48.6 above the desk",
        rz=[[0, 0], [20.5, 0], [20.5, 6.0], [19.97, 6.0], [19.97, 0.8], [0, 0.8]],
        c="est",
        src="RSLANT",
        tol=1.5,
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour=GREY,
    finish="light grey as the case",
    refs=[("RTOP", "light floor through the openings of the adapter"), ("RSLANT", "gap round the adapter"), ("M6", "circle")],
    build=["Round tub; the adapter lies in it with a gap of 1.1 mm."],
    unknown=["depth"],
)
_c = [[13.6 * (2 * k / 18 - 1), 11.95 - 5.48 * (1 - (2 * k / 18 - 1) ** 2)] for k in range(19)]
_t = math.degrees(math.atan2(11.95, 13.6))
WEB = R3(
    arc(0, 0, math.hypot(13.6, 11.95), -_t, _t, 10)
    + _c[::-1][1:-1]
    + arc(0, 0, math.hypot(13.6, 11.95), 180 - _t, 180 + _t, 10)
    + [[a, -b] for a, b in _c[1:-1]]
)
P.part(
    "adapter",
    "EP adapter (45 rpm)",
    "other",
    dict(dia=m6(37.77), h=est(4.5, "not seen from the side", 1)),
    dims=dict(
        top_z=ph(54.5, "edge level with the plate", 0.3),
        hole_dia=m6(7.2),
        moon_chord=m6(26.5),
        moon_curve_rise=m6(5.18),
        moon_outer_r=m6(17.65, "upper edge of the sloped wall"),
        moon_floor_r=m6(14.1, "lower edge of the sloped wall; below it the light seat shows"),
        moon_floor_chord=m6(20.6),
        rim_w=m6(1.2),
    ),
    profile=sol(
        [
            dict(rz=[[14.1, 0], [18.885, 0], [18.885, 4.2], [18.6, 4.5], [17.65, 4.5], [14.1, 0]]),
            dict(xy=WEB, holes=[disc(7.2, n=32)], h=4.5),
        ],
        "drw",
        "M6",
        0.3,
        base="50.0 above the desk",
    ),
    look=dict(type="ep_adaptor"),
    material="plastic",
    colour="#1b1b1c",
    finish="black, satin; edge rounded",
    detail=[
        "Flat black disc with two half-moon openings for the fingers; their outer wall slopes, the inner one is upright.",
        "The light grey floor of the seat shows through both openings.",
        "The slotted post of the seat shows in its hole.",
        "It lies loose and can be turned: in the drawing the openings are at the rear and the front, in all photos left and right.",
    ],
    refs=[("M6", "plan"), ("RSLANT", "recesses at an angle"), ("B8", "real adapter"), ("B10", "real adapter")],
    build=["Disc with a hole; cut the two half-moons through, the outer wall sloped."],
    unknown=["true thickness"],
)
P.part(
    "adapter_post",
    "Post in the EP adapter",
    "other",
    dict(dia=m6(7.05), h=est(4.6, "top at 53.6, foot hidden", 1.5)),
    dims=dict(slot_w=m6(1.02), top_z=ph(53.6, tol=0.4)),
    profile=sol(
        [dict(cyl=[7.05, 4.6], bevel=0.25), cut(box=[1.02, 8, 1.6], at=[0, 0, 3.4])], "drw", "M6", 0.4, base="49.0 above the desk"
    ),
    look=dict(type="spindle"),
    material="ABS (est)",
    colour=GREY,
    finish="light grey as the case",
    refs=[("M6", "circle and slot"), ("RSLANT", "slotted light post"), ("B11", "on a real unit")],
    build=["Short post with a slot from rear to front."],
)

# ---- controls ---------------------------------------------------------------------------------------------------------------------------
flute = lambda k: cut(
    cyl=[1.15, 15.5],
    at=[round(7.42 * math.sin(math.radians(22.5 * k)), 3), round(-7.42 * math.cos(math.radians(22.5 * k)), 3), 2.2],
    axis=[round(-0.055 * math.sin(math.radians(22.5 * k)), 4), round(0.055 * math.cos(math.radians(22.5 * k)), 4), 0.9985],
)
P.part(
    "knob_big",
    "Large rotary knob",
    "knob",
    dict(dia=photo(15.7, "RSIDE+M6", "skirt", 0.2), h=photo(17.1, "RSIDE+RFRONT+RSLANT", "top at 71.8 above the desk", 0.3)),
    dims=dict(
        opening_dia=m6(16.02),
        body_foot_dia=sd(14.5),
        body_top_dia=sd(12.97),
        top_flat_dia=m6(11.78),
        skirt_h=sd(1.8),
        flutes=m6(16, "every 22.5 degrees", 0),
        pointer_w=m6(0.92),
        pointer_l=m6(6.0, "from just beside the middle to the edge of the flat top", 0.5),
    ),
    profile=sol(
        [dict(rz=[[0, 0], [7.85, 0], [7.85, 0.5], [7.6, 0.95], [7.25, 1.8], [6.5, 15.9], [6.25, 16.6], [5.89, 17.1], [0, 17.1]])]
        + [flute(k) for k in range(16)]
        + [dict(box=[0.92, 6.0, 0.06], at=[0, -2.9, 17.08], colour="#f0f0ee")],
        "photo",
        "RSIDE+M6",
        0.25,
        base="54.7 above the desk",
    ),
    look=dict(type="knob", style="pointer", cap_color="#1a1a1b", body_color=BLACK),
    material="plastic",
    colour=BLACK,
    finish="satin black; white pointer on the flat top",
    detail=[
        "Tapered body with 16 upright grooves over a low skirt that sits in a round hole of the panel.",
        "White line on the top; none on the side.",
        "A thin dark ring is printed round it, open at the front and split at the middle.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=m6(300, "ends of the printed ring", 6)),
    refs=[
        ("RSIDE", "side outline"),
        ("M7", "plan"),
        ("B7", "real knobs"),
        ("B18", "filter knob close up"),
        ("RSLANT", "grooves"),
    ],
    build=["Revolve the profile.", "Cut 16 round grooves.", "Thin white bar on the top."],
    unknown=["shaft"],
)
P.part(
    "knob_small",
    "Small rotary knob",
    "knob",
    dict(dia=m6(6.85), h=photo(11.7, "RSIDE+RFRONT+RSLANT", "top at 64.4 above the desk; it reaches about 2 into its hole", 0.5)),
    dims=dict(
        opening_dia=m6(7.6, tol=0.4),
        body_dia=sd(5.9),
        top_dia=m6(4.92),
        above_panel=sd(9.7),
        collar_z=sd(57.2, "here the ribs end; below it the knob is smooth"),
        knurls=m6(40, "fine ribs, 9 degrees apart", 4),
        dot_dia=ph(1.0, "white dot on the skirt", 0.2),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [3.42, 0],
                    [3.42, 1.7],
                    [3.05, 2.8],
                    [2.85, 3.0],
                    [2.85, 4.4],
                    [2.95, 4.5],
                    [2.95, 10.9],
                    [2.46, 11.7],
                    [0, 11.7],
                ]
            ),
            cut(box=[0.7, 1.3, 1.6], at=[0, -2.5, 10.9]),
        ]
        + [
            dict(
                box=[0.16, 0.16, 6.0],
                at=[round(2.95 * math.sin(math.radians(9 * k)), 3), round(-2.95 * math.cos(math.radians(9 * k)), 3), 4.6],
                turn=9 * k,
            )
            for k in range(40)
        ]
        + [dict(cyl=[1.0, 0.35], at=[0, 2.95, 2.3], axis=[0, 0.94, 0.34], colour="#eeeeec")],
        "photo",
        "RSIDE+M6",
        0.3,
        base="52.7 above the desk",
    ),
    look=dict(type="knob", style="fluted", body_color="#1b1b1c"),
    material="plastic",
    colour="#1b1b1c",
    finish="matt black, fine upright ribs",
    detail=[
        "Slim ribbed cylinder with a smooth neck; at the level of the panel it widens to a skirt that carries a white dot.",
        "A small notch in the top edge lies opposite the dot.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=m6(300, "printed end marks", 10)),
    refs=[("RSIDE", "side outline"), ("B17", "real knobs close up"), ("RSLANT", "skirt with dot"), ("M7", "plan")],
    build=["Revolve the profile, fine ribs as bump.", "White dot on the skirt, notch in the top edge."],
)
P.part(
    "key",
    "Key",
    "button",
    dict(w=m6(11.92), d=m6(5.40), h=sd(2.8, "top at 57.5 above the desk")),
    dims=dict(
        corner_r=m6(0.97),
        opening_w=est(12.3, "thin dark gap", 0.2),
        opening_d=est(5.8, "thin dark gap", 0.2),
        ridge_y=ph(-0.4, "edge between the flat rear half and the sloping front", 0.4),
        front_h=ph(1.2, tol=0.4),
    ),
    profile=sol(
        [
            dict(
                side=[[-2.7, -0.6], [2.7, -0.6], [2.7, 1.1], [2.4, 1.5], [-0.2, 2.75], [-0.6, 2.8], [-2.2, 2.8], [-2.7, 2.3]],
                w=11.92,
                round=0.25,
            )
        ],
        "photo",
        "RSIDE+RFRONT",
        0.3,
        base="54.7 above the desk",
    ),
    look=dict(type="button", style="rubber key", cap_color="#151516"),
    material="rubber or plastic (not stated)",
    colour="#151516",
    finish="satin black",
    detail=["Five equal keys. The rear half of the top is flat, the front half slopes down.", "No light in the key itself."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual small key", 0.3)),
    refs=[("M7", "plan"), ("RFRONT", "ridge along the top"), ("B18", "real keys"), ("RSLANT", "end of a key")],
    build=["Extrude the side outline over 11.92 mm, round the edges."],
)
TH = [q for k in range(27) for q in ([2.25, round(1.0 + 0.8 * k, 2)], [1.98, round(1.4 + 0.8 * k, 2)])]
P.part(
    "toggle",
    "Switch lever",
    "lever",
    dict(
        dia=photo(4.5, "RSIDE+RFRONT", None, 0.2), h=est(22.8, "12.5 stands above the panel when upright, the rest is hidden", 3)
    ),
    dims=dict(
        above_panel=photo(12.5, "RSIDE+RFRONT+RSLANT", "top at 67.2 above the desk", 0.4),
        thread_pitch=photo(0.8, "B7", "fine rings on the real lever", 0.2),
    ),
    profile=sol(
        [dict(rz=[[0, 0], [2.0, 0], [2.0, 0.8]] + TH + [[1.9, 22.7], [1.75, 22.8], [0, 22.8]])],
        "photo",
        "RSIDE+B7",
        0.25,
        base="44.4 above the desk, below the panel",
    ),
    look=dict(type="paddle_lever", style="round threaded lever", cap_color=METAL),
    material="metal",
    colour=METAL,
    finish="bright, fine thread",
    detail=[
        "Round rod with a fine thread from end to end; it tips sideways in a long slot with round ends.",
        "Three of them: SCRATCH & EFFECT (two places), SPEED and RPM (three places each).",
    ],
    motion=dict(
        kind="tilt",
        axis="y",
        range_deg=photo(45, "RTOP+RFRONT+RSLANT", "lever of SCRATCH & EFFECT leans 45 degrees at BYPASS", 4),
        positions=["left", "middle", "right"],
    ),
    refs=[
        ("B7", "threads on a real unit"),
        ("B9", "RPM lever close up"),
        ("RSLANT", "levers in their slots"),
        ("RSIDE", "height"),
        ("M7", "slots"),
    ],
    build=["Round rod with a thread (rings are enough).", "Slot in the panel, black below."],
    unknown=["pivot under the panel"],
)
CAPR = [[-4.36, 0], [4.36, 0], [4.36, 0.8], [2.72, 15.0], [2.35, 15.4], [-2.35, 15.4], [-2.72, 15.0], [-4.36, 0.8]]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=m6(20.0), d=sd(8.73, "at its foot"), h=sd(15.4, "from 58.0 to 73.4"), color=BLACK, line=True, line_color="#e9e9e6"
        )
    ),
    dims=dict(
        top_w=sd(19.1),
        top_d=sd(5.4),
        foot_z=sd(58.0, "LEVEL, gap of 3.3 to the panel; the crossfader cap sits 0.7 lower"),
        line_w=m6(0.99),
        half_d=m6(3.99),
        stem_t=sd(1.1, "across the slot"),
        stem_l=est(5.0, "along the slot, usual fader", 1.5),
    ),
    profile=sol(
        [
            dict(side=CAPR, w=22, within=dict(pts=[[-10.0, 0], [10.0, 0], [9.52, 15.4], [-9.52, 15.4]], d=10)),
            dict(
                side=[[-0.5, 0.1], [0.5, 0.1], [0.5, 15.46], [-0.5, 15.46]],
                w=20.06,
                colour="#e9e9e6",
                within=dict(pts=[[-10.03, 0], [10.03, 0], [9.55, 15.46], [-9.55, 15.46]], d=8),
            ),
            dict(box=[1.1, 5.0, 7.0], at=[0, 0, -6.9], colour="#8c8c8a", metal=True),
        ],
        "photo",
        "RSIDE+M6",
        0.3,
        base="58.0 above the desk",
    ),
    look=dict(type="channel_fader", style="two halves with a light line"),
    material="plastic",
    colour=BLACK,
    finish="satin black, light grey line all the way round between the halves",
    detail=[
        "Two black halves with a light plate between them that shows as a line on the top and on both ends.",
        "Same cap on both faders, turned by 90 degrees; it pulls off.",
    ],
    motion=dict(kind="slide", travel_mm=m6(45.0, "first to last mark of the scale", 0.3)),
    refs=[
        ("RSIDE", "both caps, one from the end and one from the side"),
        ("B9", "real cap close up"),
        ("GFAD", "cap in the hand"),
        ("M7", "plan"),
    ],
    build=[
        "Body shared by the end outline and the long outline.",
        "Light plate of 1 mm in the middle.",
        "Thin flat metal stem into the slot, its long side along the slot.",
    ],
)
P.part(
    "toggle_slot",
    "Slot of a switch lever",
    "bezel",
    dict(w=m6(20.03), d=m6(6.0), h=est(0.6, "dark floor", 0.4)),
    dims=dict(opening_w=m6(20.03), opening_d=m6(6.0), opening_corner_r=m6(3.0, "round ends")),
    look=dict(type="bezel"),
    material="plastic",
    colour="#050505",
    finish="black",
    refs=[("M7", "three slots"), ("RSLANT", "slots at an angle"), ("B18", "real slots")],
    build=["Slot with round ends, dark floor."],
    unknown=["depth"],
)
P.part(
    "led",
    "Lamp",
    "led",
    dict(dia=m6(2.6, tol=0.3), h=est(0.9, "level with the panel", 0.4)),
    dims=dict(ring_dia=m6(2.96), opening_dia=m6(2.96)),
    profile=dict(
        kind="revolve",
        base="54.0 above the desk",
        rz=[[0, 0], [1.4, 0], [1.4, 0.6], [0.9, 0.85], [0, 0.95]],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="led", light="#ffe27a"),
    light=dict(colour="#ffe27a", where="whole face; FILTER and LOOP pale yellow, DELAY red"),
    material="clear plastic",
    colour="#e9e6da",
    finish="gloss",
    refs=[("RTOP", "three lit lamps"), ("M7", "circles"), ("GFAD", "DELAY lit red on a real unit")],
    build=["Small round lens in a 3 mm hole."],
)
P.part(
    "power_led",
    "Power lamp",
    "led",
    dict(dia=m6(1.98), h=est(0.8, "level with the panel", 0.4)),
    dims=dict(opening_dia=m6(1.98)),
    profile=dict(
        kind="revolve",
        base="54.0 above the desk",
        rz=[[0, 0], [0.97, 0], [0.97, 0.55], [0.6, 0.75], [0, 0.8]],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="led", light="#ff4a30"),
    light=dict(colour=None, where="whole face; colour not seen lit"),
    material="clear plastic",
    colour="#d8d6dc",
    finish="gloss",
    refs=[("RTOP", "unlit, bluish white"), ("M7", "circle")],
    build=["Small round lens."],
    unknown=["colour of its light"],
)
P.part(
    "panel_screw",
    "Screw of the control panel",
    "screw",
    dict(dia=m6(6.02), h=est(1.8, "countersunk head", 0.4)),
    dims=dict(opening_dia=m6(6.49), cross_w=m6(3.53)),
    profile=sol(
        [dict(rz=[[0, 0], [1.6, 0], [3.01, 1.5], [2.7, 1.8], [0, 1.9]])] + cross(3.53, 0.75, 2, 0.9),
        "drw",
        "M6",
        0.3,
        base="52.9 above the desk",
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#b9b5aa",
    finish="plated, cross recess",
    refs=[("RTOP", "head from above"), ("M6", "circles and cross"), ("RSLANT", "level with the panel")],
    build=["Countersunk head with a cross recess, level with the panel."],
    unknown=["length"],
)
P.part(
    "fader_slot_v",
    "Slot of the LEVEL fader",
    "bezel",
    dict(w=m6(3.14), d=m6(52.14), h=est(0.6, "dark floor", 0.4)),
    dims=dict(opening_w=m6(3.14), opening_d=m6(52.14), opening_corner_r=m6(0.59)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#050505",
    finish="black",
    refs=[("M7", "slot"), ("B9", "real slot")],
    build=["Slot with a dark floor."],
    unknown=["depth"],
)
P.part(
    "fader_slot_h",
    "Slot of the crossfader",
    "bezel",
    dict(w=m6(52.14), d=m6(3.42), h=est(0.6, "dark floor", 0.4)),
    dims=dict(opening_w=m6(52.14), opening_d=m6(3.42), opening_corner_r=m6(0.59)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#050505",
    finish="black",
    refs=[("M7", "slot"), ("RSLANT", "slot at an angle")],
    build=["Slot with a dark floor."],
    unknown=["depth"],
)

# ---- right side panel: drawing in units of 1/200 of the panel; 0.963 mm each, y runs from 236.28 to the rear, z from 14.5 up -------------------------
SU = 0.963
sy = lambda u, tol=0.3: m8(round(236.28 - SU * u, 2), "scaled by the side render; five marks agree within 0.2", tol)
sz = lambda v, tol=0.3: m8(round(14.5 + SU * v, 2), "scaled by the side render; five marks agree within 0.2", tol)
s8 = lambda v, how=None, tol=0.15: m8(round(v * SU, 2), how, tol)
lx = lambda u: round((u - 100) * SU, 3)
ly = lambda v: round(-(v - 11.725) * SU, 3)
SW = [(17.95, 6.58), (60.56, 6.58), (75.07, 6.76), (124.93, 6.58)]
PH = [
    disc(7.4, lx(31.47), ly(10.19), 28),
    disc(7.4, lx(138.45), ly(10.19), 28),
    disc(6.6, lx(46.02), ly(10.19), 28),
    rr(3.95, 9.75, 1.9, lx(168.55), ly(8.70), 6),
    disc(4.1, lx(183.11), ly(7.58), 24),
] + [rr(5.5, 3.98, 0.15, lx(u), ly(v), 2) for u, v in SW]
P.part(
    "side_panel",
    "Socket panel, right side",
    "panel",
    dict(w=s8(200, "from y 43.7 to 236.3"), hgt=s8(23.45, "from z 14.5 to 37.1"), protrude=est(1.6, "usual wall", 0.6)),
    dims=dict(
        corner_r=s8(11.64),
        face_x=photo(364.2, "RSIDE+RSLANT", "ten marks in two renders", 0.4),
        rca_window_w=s8(26.96),
        rca_window_h=s8(13.5),
        rca_window_depth=est(0.4, "thin step round both sockets", 0.2),
    ),
    profile=sol([dict(xy=rr(192.6, 22.58, 11.2, n=14), holes=PH, h=1.6)], "drw", "M8", 0.2, base="1.6 behind the visible face"),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=GREY,
    finish="smooth matt light grey, dark grey printing",
    detail=[
        "A long plate with half-round ends on the floor of the side recess, held by three screws.",
        "All printing of the right side lies on this panel, at x 364.2, not on the outer wall.",
        "A thin raised frame in the shape of a wide H runs round the two RCA sockets and up to the middle screw.",
    ],
    refs=[("M8", "outline, sockets and printing"), ("RSIDE", "straight render"), ("B7", "real panel"), ("HSIDE", "used unit")],
    build=["Plate with half-round ends, one hole per socket.", "Print the words."],
)
P.part(
    "panel_screw_side",
    "Screw of the socket panel",
    "screw",
    dict(dia=s8(6.52), protrude=sd(1.0, "low dome", 0.4)),
    dims=dict(cross_w=s8(2.6), middle_dia=s8(5.66)),
    profile=sol(
        [dict(rz=[[0, 0], [3.1, 0], [3.1, 0.3], [2.4, 0.8], [1.2, 1.0], [0, 1.05]])] + cross(2.5, 0.6, 2, 0.35), "drw", "M8", 0.3
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d0cfcb",
    finish="bright, cross recess",
    refs=[("RSIDE", "three heads"), ("M8", "circles and cross"), ("B7", "real heads")],
    build=["Low domed head with a cross recess."],
)
P.part(
    "jack_35",
    "Socket 3.5 mm",
    "socket",
    dict(dia=s8(7.47), protrude=est(0.4, "almost level with the panel", 0.3)),
    dims=dict(ring_dia=s8(4.76), hole_dia=s8(3.74)),
    profile=sol(
        [
            dict(
                rz=[[0, -1.4], [3.55, -1.4], [3.55, 0.2], [3.35, 0.4], [2.3, 0.4], [2.3, 0.1], [1.8, 0], [1.8, -1.2], [0, -1.2]]
            ),
            dict(cyl=[3.5, 0.06], at=[0, 0, -1.2], colour="#030303"),
        ],
        "drw",
        "M8",
        0.2,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M8", "three circles"), ("RSIDE", "both sockets"), ("B7", "real sockets")],
    build=["Shared 3.5 mm socket with this plain black ring."],
)
P.part(
    "phones_knob",
    "Headphone volume knob",
    "knob",
    dict(dia=s8(7.62), protrude=bo(6.0, "its end in the photo from below, against the RCA sockets", 0.8)),
    dims=dict(front_dia=s8(5.13), ribs=photo(18, "RSIDE", "coarse ribs", 2)),
    profile=sol(
        [dict(rz=[[0, -0.6], [2.6, -0.6], [2.6, 0.8], [3.3, 0.8], [3.3, 5.6], [2.9, 6.0], [0, 6.0]])]
        + [
            dict(
                box=[0.55, 0.6, 4.6],
                at=[round(3.35 * math.sin(math.radians(20 * k)), 3), round(3.35 * math.cos(math.radians(20 * k)), 3), 1.0],
                turn=-20 * k,
            )
            for k in range(18)
        ]
        + [dict(box=[0.5, 2.2, 0.06], at=[0, -2.0, 5.98], colour="#3c3c3e")],
        "drw",
        "M8",
        0.4,
    ),
    look=dict(type="knob", style="fluted"),
    material="plastic",
    colour="#141415",
    finish="satin black, coarse ribs",
    motion=dict(kind="rotate", axis="x", range_deg=m8(285, "printed ring from MIN to MAX", 10)),
    refs=[("M8", "circles"), ("RSIDE", "front face with ribs"), ("B7", "stands out"), ("HBOT", "length seen from below")],
    build=["Small cylinder with 18 ribs."],
)
P.part(
    "slide_switch",
    "Slide switch",
    "switch",
    dict(w=s8(5.71), hgt=s8(4.14), protrude=est(1.6, "the cap stands out a little in the photos", 0.6)),
    dims=dict(cap_w=s8(3.11), cap_h=s8(3.11), ribs=m8(7, "fine upright grooves", 0), travel=s8(2.1, "window less cap", 0.3)),
    profile=sol(
        [dict(box=[5.4, 3.9, 0.2], at=[0, 0, -1.4], colour="#050505")]
        + [dict(box=[3.0, 3.0, 2.5], at=[1.0, 0, -1.2])]
        + [dict(box=[0.2, 3.0, 0.35], at=[round(1.0 + 0.36 * (k - 3), 3), 0, 1.3]) for k in range(7)],
        "drw",
        "M8",
        0.3,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#131314",
    finish="satin black, ribbed cap",
    detail=["Square ribbed cap in a small window; two places.", "Drawn at OFF, MASTER, CERAMIC and OFF."],
    motion=dict(kind="slide", axis="y", travel_mm=s8(2.1, "window less cap", 0.3), positions=["front", "rear"]),
    refs=[("M8", "window and cap"), ("RSIDE", "four switches"), ("B7", "real switches")],
    build=["Dark window, square cap with seven ribs."],
)
for n, c in (("red", "#c4343a"), ("white", "#ecece8")):
    P.part(
        f"rca_{n}",
        f"Output socket, {n}",
        "socket",
        dict(dia=s8(8.79), protrude=photo(4.3, "RSLANT+RSIDE", "end of the barrel at x 368.4", 0.4)),
        dims=dict(
            flange_dia=s8(11.5), ring_dia=s8(10.4), hole_dia=s8(3.66), insulator_dia=photo(6.0, "RSIDE", "coloured ring", 0.4)
        ),
        profile=sol(
            [
                dict(rz=[[1.76, 3.0], [3.05, 3.0], [3.05, 4.1], [2.0, 4.1], [1.76, 3.8], [1.76, 3.0]], colour=c),
                dict(rz=[[0, 0], [5.54, 0], [5.54, 0.5], [5.0, 0.7], [4.3, 0.7], [4.3, 0], [0, 0]], colour="#171718"),
                dict(
                    rz=[[0, 0], [4.23, 0], [4.23, 3.9], [3.9, 4.3], [3.05, 4.3], [3.05, 3.4], [0, 3.4]],
                    colour="#cfccc4",
                    metal=True,
                ),
                dict(cyl=[3.5, 0.05], at=[0, 0, 3.42], colour="#040404"),
            ],
            "drw",
            "M8",
            0.3,
        ),
        look=dict(type="socket", style=f"rca_{n}"),
        material="plated metal, plastic ring",
        colour="#cfccc4",
        finish="bright metal in a black ring; insulator " + n,
        standard="rca-panel-jack",
        refs=[("M8", "circles"), ("RSIDE", "from the front"), ("RSLANT", "length of the barrel"), ("B7", "real sockets")],
        build=["Shared RCA socket in a black ring.", f"Insulator ring {n}."],
    )
P.part(
    "usb_c",
    "USB-C socket, upright",
    "socket",
    dict(w=s8(3.85), hgt=s8(9.86), protrude=est(0.3, "almost level", 0.2)),
    dims=dict(shell_wall=est(0.35, "usual receptacle", 0.1)),
    profile=sol(
        [
            dict(xy=rr(3.7, 9.45, 1.84), holes=[rr(3.0, 8.75, 1.49)], h=1.6, at=[0, 0, -1.3], metal=True, colour="#cfcdc8"),
            dict(xy=rr(3.0, 8.75, 1.49), h=0.1, at=[0, 0, -1.3], colour="#050505"),
            dict(box=[0.7, 6.7, 1.2], at=[0, 0, -1.2], colour="#1a1a1b"),
        ],
        "drw",
        "M8",
        0.2,
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#cfcdc8",
    finish="plated",
    standard="usb-c-receptacle",
    detail=["It stands on end."],
    refs=[("M8", "outline"), ("RSIDE", "from the front"), ("B7", "real socket")],
    build=["Shared USB-C receptacle turned by 90 degrees."],
)
P.part(
    "power_key",
    "Power key",
    "button",
    dict(dia=s8(3.9), protrude=photo(1.0, "RSLANT", "stands out a little", 0.4)),
    dims=dict(opening=s8(4.18)),
    profile=sol([dict(rz=[[0, -1.4], [1.88, -1.4], [1.88, 0.75], [1.6, 1.0], [0, 1.0]])], "drw", "M8", 0.2),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black",
    motion=dict(kind="press", axis="x", travel_mm=est(0.8, "usual latching key", 0.4)),
    refs=[("M8", "circles"), ("RSIDE", "front face"), ("B7", "real key")],
    build=["Small round key in its hole."],
)

# ---- tonearm -------------------------------------------------------------------------------------------------------------------------
AX, AY = m6(265.02, "middle of the drum"), m6(67.5, "middle of the drum")
TZ = lambda y: 75.45 - 0.0176 * (y - 101.0)  # axis of the tube, both ends read in the side render
P.part(
    "arm_disc",
    "Round disc under the arm base",
    "plate",
    dict(dia=m6(45.5), h=est(2.0, "level with the plate", 0.6)),
    dims=dict(opening_dia=m6(45.9, "thin dark ring")),
    profile=dict(
        kind="revolve",
        base="52.7 above the desk",
        rz=[[0, 0], [22.75, 0], [22.75, 1.85], [22.6, 2.0], [0, 2.0]],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour=GREY,
    finish="as the top plate",
    refs=[("B10", "disc with its fine edge on a real unit"), ("M6", "circle"), ("RTOP", "thin ring")],
    build=["Disc let into the plate, a hairline gap round it."],
)
P.part(
    "arm_column",
    "Column of the arm base",
    "tonearm",
    dict(dia=sd(9.0, "its rear part is hidden", 1.5), h=sd(6.2, "gap between plate and drum", 0.4)),
    profile=sol([dict(rz=[[0, 0], [6.0, 0], [6.0, 0.8], [4.5, 1.2], [4.5, 6.2], [0, 6.2]])], "photo", "RSIDE+B9", 1.5),
    look=dict(type="tonearm", style="column"),
    material="plastic",
    colour="#c6c6c3",
    finish="light grey",
    detail=["In the shadow under the drum; the drum floats 5.8 mm above the plate."],
    refs=[("RSIDE", "light column under the drum"), ("B9", "seen from the front")],
    build=["Short light grey post."],
    unknown=["details in the shadow"],
)
P.part(
    "arm_drum",
    "Drum of the arm base",
    "tonearm",
    dict(dia=photo(38.9, "RSIDE+M6", None, 0.3), h=ph(18.4, "lowest edge 60.4, top of the dome about 78.8", 0.7)),
    dims=dict(
        bottom_z=sd(60.4),
        rim_z=ph(75.4, "edge between wall and dome", 0.4),
        dome_rise=est(3.4, "the dome disappears under the housing", 0.8),
        pivot_hole_dia=photo(3.6, "B10+RSLANT", None, 0.4),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [19.0, 0],
                    [19.45, 0.5],
                    [19.45, 14.7],
                    [19.2, 15.1],
                    [16.0, 16.3],
                    [11.0, 17.5],
                    [5.5, 18.2],
                    [0, 18.4],
                ]
            ),
            cut(cyl=[3.6, 3.0], at=[17.6, 0, 13.6], axis=[1, 0, 0]),
            cut(cyl=[3.6, 3.0], at=[-17.6, 0, 13.6], axis=[-1, 0, 0]),
        ],
        "photo",
        "RSIDE+RFRONT",
        0.4,
    ),
    look=dict(type="tonearm", style="round pivot drum"),
    material="plastic",
    colour="#151516",
    finish="satin black; the dome a little smoother",
    detail=[
        "Upright wall, thin shiny edge, then a flat dome; the arm housing lies across it.",
        "A small pivot screw sits in a hole in the right side (and, by the same design, in the left).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(45, "from the clip to the end of a record", 8)),
    refs=[("B10", "real drum close up"), ("RSIDE", "side outline"), ("RFRONT", "from the front"), ("M6", "plan")],
    build=["Revolve the profile.", "Pivot hole on both sides."],
    unknown=["left side: not seen close up"],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=photo(2.0, "B10+RSLANT", None, 0.3), protrude=est(1.6, "it lies in its hole", 0.5)),
    profile=sol([dict(rz=[[0, 0], [1.0, 0], [1.0, 1.4], [0.8, 1.6], [0.35, 1.6], [0, 1.2]])], "photo", "B10", 0.3),
    look=dict(type="screw"),
    material="steel",
    colour="#d8d5cc",
    finish="bright pin with a small hollow in the middle",
    refs=[("B10", "close up"), ("RSIDE", "place")],
    build=["Bright pin in the pivot hole."],
)
P.part(
    "arm_housing",
    "Arm housing",
    "tonearm",
    dict(dia=m6(9.98), h=m6(52.38)),
    dims=dict(
        axis_z=sd(75.85, tol=0.2),
        block_w=est(8.0, "narrower than the housing", 1),
        block_y0=sd(80.0, "where it meets the drum", 1),
        block_y1=sd(93.4, tol=0.4),
        block_low_z=sd(69.0),
        waist_w=m6(9.6, "slightly slimmer where it crosses the drum", 0.2),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [4.6, 0], [4.99, 0.4], [4.99, 51.9], [4.5, 52.38], [0, 52.38]]),
            dict(box=[8.0, 7.0, 15.0], r=1.2, at=[0, 3.4, 34.5]),
        ],
        "drw",
        "M6+RSIDE",
        0.3,
        base="its rear end; the axis runs to the front and y of the piece points down",
    ),
    look=dict(type="tonearm", style="tube housing"),
    material="plastic",
    colour="#121213",
    finish="satin black, long highlight",
    refs=[("B10", "real housing"), ("M6", "plan"), ("RSIDE", "height"), ("RSLANT", "front end with its block")],
    build=["Round bar along the arm; flat block below its front end.", "Blend it into the dome of the drum."],
)
P.part(
    "pressure_knob",
    "Knob for the tracking force",
    "tonearm",
    dict(dia=sd(9.85), h=m6(6.0, "y 39.0 to 45.0")),
    dims=dict(
        knurl_l=m6(3.4), knurls=photo(60, "B10", "fine upright ribs, interrupted by smooth bands", 15), axis_z=sd(75.85, tol=0.2)
    ),
    profile=sol(
        [dict(rz=[[0, 0], [4.3, 0], [4.3, 1.0], [4.7, 1.2], [4.92, 1.5], [4.92, 4.9], [4.5, 5.6], [4.2, 6.0], [0, 6.0]])]
        + [
            dict(
                box=[0.22, 0.3, 3.2],
                at=[round(4.93 * math.sin(math.radians(9 * k)), 3), round(-4.93 * math.cos(math.radians(9 * k)), 3), 1.6],
                turn=9 * k,
                colour="#b9b4a8",
                metal=True,
            )
            for k in range(40)
            if k % 10 not in (4, 5)
        ],
        "photo",
        "RSIDE+B10",
        0.3,
    ),
    look=dict(type="tonearm_weight", style="small knurled knob"),
    material="metal",
    colour="#d0ccc0",
    finish="nickel, mirror",
    detail=["Turning it sets the tracking force (5 to 6 g, 5.5 g normal). There is no counterweight."],
    motion=dict(kind="rotate", axis="y"),
    refs=[("B10", "close up"), ("M6", "plan"), ("RSIDE", "height")],
    build=["Revolve the profile, fine ribs in four groups."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(dia=m6(6.0), h=m6(82.0, "y 96 to 178, both ends hidden in their sleeves", 0.5)),
    dims=dict(visible_l=m6(79.0), droop_deg=sd(1.0, "axis falls from 75.5 to 74.2 toward the head", 0.3)),
    look=dict(type="tonearm", style="tube"),
    material="metal",
    colour="#cbc6bc",
    finish="nickel, mirror",
    refs=[("B9", "real tube"), ("M6", "plan"), ("RSIDE", "height at both ends")],
    build=["Straight tube."],
)
HX, HY = 263.5, 212.0  # middle of the head in plan
hp = lambda L: R3([[a - HX, b - HY] for a, b in L])
SHELL = clean([q for q in T["F1912"].pts], 0.5)
BODYL = [q for q in SHELL if not (q[0] > 270.9 and q[1] > 224)]
LIFT = [
    [268.6, 224.9],
    [271.0, 226.8],
    [276.1, 229.1],
    [281.5, 231.3],
    [283.0, 232.0],
    [283.3, 233.0],
    [282.7, 234.0],
    [281.4, 234.0],
    [277.1, 232.5],
    [270.0, 230.3],
    [266.8, 229.3],
]
hz = lambda z: round(z - 65.6, 3)
PLSIDE = [
    (244.6, 76.6),
    (243.6, 78.4),
    (242.6, 78.95),
    (212.0, 79.15),
    (206.0, 79.25),
    (202.9, 78.95),
    (199.2, 77.8),
    (194.7, 76.0),
    (188.8, 73.9),
    (179.9, 69.75),
    (178.5, 69.6),
    (178.0, 67.4),
    (179.6, 65.6),
    (182.9, 67.2),
    (188.2, 67.25),
    (188.5, 69.3),
    (193.3, 71.4),
    (200.7, 74.8),
    (204.8, 75.65),
    (209.6, 75.4),
    (227.4, 75.1),
    (243.7, 75.2),
]
V, U2 = (-0.34202, 0.93969), (0.93969, 0.34202)
slot = lambda cx, cy: dict(
    xy=hp([[cx + a * U2[0] + b * V[0], cy + a * U2[1] + b * V[1]] for a, b in rr(3.7, 11.6, 1.85)]), h=8, at=[0, 0, hz(74)]
)
P.part(
    "head_shell",
    "Head with finger lift",
    "tonearm",
    dict(w=m6(39.7, "finger lift included"), d=m6(68.0, "y 179 to 247, with the front notch"), h=sd(13.9, "from 65.6 to 79.5")),
    dims=dict(
        plate_t=sd(3.8),
        front_w=m6(17.9, "across the turned front part", 0.3),
        angle_deg=m6(20.0, tol=0.5),
        slot_l=m6(11.6),
        slot_w=m6(3.7),
        slot_pitch=m6(12.7),
        groove_l=m6(19.5),
        groove_w=m6(0.9, tol=0.3),
        sleeve_dia=m6(9.95),
        sleeve_l=m6(24.2),
        lift_reach=m6(14.5),
        lift_end_z=ph(77.7, "upper edge of its end", 0.4),
        lift_t=ph(2.3, "at its end", 0.4),
        rear_wing_low_z=sd(65.6),
        notch_w=m6(1.0, "small notch in the middle of the front edge", 0.4),
    ),
    profile=sol(
        [
            dict(side=R3([[y - HY, hz(z)] for y, z in PLSIDE]), w=60, within=dict(xy=hp(BODYL), h=30, at=[0, 0, -4])),
            cut(**slot(250.36, 229.8)),
            cut(**slot(262.25, 234.2)),
            cut(
                xy=hp(
                    [
                        [260.4 + 0.45 * U2[0], 222.0],
                        [260.4 - 0.45 * U2[0], 221.7],
                        [253.3 - 0.45 * U2[0], 240.1],
                        [253.3 + 0.45 * U2[0], 240.4],
                    ]
                ),
                h=3,
                at=[0, 0, hz(78.4)],
            ),
            cut(xy=hp([[252.8, 242.2], [253.9, 242.6], [252.9, 246.0], [251.4, 245.4]]), h=12, at=[0, 0, hz(72)]),
            dict(xy=hp(LIFT), h=2.6, at=[0, 0, hz(75.3)], round=0.5),
            dict(cyl=[4.2, 3.4], at=[round(270.0 - HX, 2), round(228.6 - HY, 2), hz(74.9)]),
            dict(
                rz=[[0, 0], [4.6, 0], [4.98, 0.4], [4.98, 20.0], [4.6, 22.5], [3.4, 24.2], [0, 24.6]],
                at=[round(264.9 - HX, 3), round(176.4 - HY, 3), hz(TZ(176.4))],
                axis=[0, 0.99985, -0.0176],
            ),
        ],
        "photo",
        "M6+RSIDE",
        0.4,
        base="65.6 above the desk; x 263.5, y 212",
    ),
    look=dict(type="headshell"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=[
        "A plate 3.8 mm thick, turned 20 degrees to the left from the arm; it is fixed to the arm.",
        "Behind the bend the plate sinks below the round sleeve and carries it like a saddle; its rear end hangs down to z 65.6.",
        "Two long slots with round ends for the cartridge screws; a thin groove between them.",
        "A slim finger lift stands out to the right and hangs down a little at its end.",
        "A small notch in the front edge.",
    ],
    refs=[
        ("M6", "plan"),
        ("RSIDE", "side outline"),
        ("B9", "real head close up"),
        ("HHEAD", "from the front"),
        ("RFRONT", "from the front, high"),
        ("MMG", "taken apart"),
    ],
    build=[
        "Extrude the side outline and keep what lies inside the plan outline.",
        "Two slots, one groove, front notch.",
        "Finger lift as a separate slim bar, blended in.",
        "Sleeve round the end of the tube.",
    ],
    unknown=["underside of the plate"],
)
P.part(
    "head_screw",
    "Screw of the cartridge",
    "screw",
    dict(dia=m6(4.0), h=ph(7.6, "head at 79.6, end of the thread at 72.0", 0.5)),
    dims=dict(
        slot_w=m6(0.65),
        slot_l=m6(3.95),
        head_h=ph(1.3, tol=0.3),
        thread_dia=est(2.5, "usual M2.5 cartridge screw", 0.1),
        nut_dia=sd(3.0, "round nut under the plate", 0.4),
        nut_h=sd(2.0, tol=0.4),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [1.25, 0], [1.25, 5.9], [2.0, 5.9], [2.0, 7.3], [1.8, 7.6], [0, 7.6]], metal=True),
            dict(cyl=[3.0, 2.0], at=[0, 0, 0.1], bevel=0.2, metal=True),
            cut(box=[4.6, 0.65, 1.0], at=[0, 0, 6.95]),
        ],
        "photo",
        "RSIDE+RFRONT",
        0.4,
        base="72.0 above the desk",
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#dcdcda",
    finish="bright, straight slot",
    standard="M2.5 cartridge screw",
    refs=[("B9", "both screws with their nuts"), ("RFRONT", "heads"), ("RSIDE", "nuts and thread"), ("M6", "circles and slots")],
    build=["Cheese head with a straight slot, thin shaft, small round nut below the plate."],
)
P.part(
    "cartridge",
    "Cartridge",
    "tonearm",
    dict(
        w=ph(10.0, "mounting plate", 0.4),
        d=sd(27.9, "without pins; side view turned back by 20 degrees", 1.0),
        h=sd(13.5, "z 61.5 to 75.0", 0.5),
    ),
    dims=dict(
        plate_h=sd(3.6),
        body_w=ph(6.3, "black body behind the red part", 0.5),
        body_tilt_deg=sd(8.0, "the lower part falls toward the front", 1.5),
        pins=photo(4, "B9+RSIDE", "two rows of two", 0),
        pin_l=sd(4.5, tol=0.6),
    ),
    profile=sol(
        [
            dict(box=[10.0, 27.9, 3.6], r=0.6, at=[0, -1.4, 9.9]),
            dict(box=[8.4, 20.0, 1.2], r=0.5, at=[0, -4.8, 8.8]),
            dict(
                side=[
                    [12.6, 7.8],
                    [12.6, 4.8],
                    [0.3, 4.8],
                    [-1.6, 0.9],
                    [-12.4, 2.6],
                    [-12.4, 7.4],
                    [-9.4, 7.8],
                    [-9.4, 9.0],
                    [0, 9.0],
                ],
                w=6.4,
                round=0.25,
            ),
        ]
        + [
            dict(cyl=[1.0, 4.5], at=[a, -11.3, b], axis=[0, -1, 0.06], colour="#c9c2ae", metal=True)
            for a in (-1.9, 1.9)
            for b in (4.6, 7.3)
        ],
        "photo",
        "RSIDE+RFRONT",
        0.7,
        base="61.5 above the desk; y of the piece runs to the front of the head",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="plastic, metal pins",
    colour="#101011",
    finish="semi-gloss black",
    detail=[
        "Stereo ceramic cartridge under a black mounting plate with grooves on its front.",
        "Four pins at the rear with small metal clips and thin leads.",
    ],
    refs=[
        ("RSIDE", "side"),
        ("B9", "real cartridge close up"),
        ("HHEAD", "from the front"),
        ("M21", "stylus drawing"),
        ("MMG", "cartridge taken off"),
    ],
    build=["Plate, body and four pins from the profile."],
    unknown=["rear face"],
)
P.part(
    "stylus",
    "Stylus with its red holder",
    "tonearm",
    dict(w=ph(8.6, tol=0.4), d=sd(12.4), h=sd(6.1, "tip at 60.1")),
    dims=dict(tip_z=sd(60.1, "arm in its clip", 0.3), front_h=sd(4.4), arm_l=sd(4.5, tol=1)),
    profile=sol(
        [
            dict(
                side=[[5.8, 5.4], [5.8, 1.2], [4.8, 1.0], [-6.1, 2.0], [-6.1, 2.3], [-4.0, 2.5], [-5.6, 6.3]], w=8.6, round=0.25
            ),
            dict(path=[[0, 2.0, 1.6], [0, 4.6, 0.9], [0, 5.2, 0.5]], dia=0.8, colour="#1b1b1c"),
            dict(rz=[[0, 0], [0.15, 0.4], [0.2, 0.9], [0, 1.0]], at=[0, 5.2, 0], colour="#d8d8d8"),
        ],
        "photo",
        "RSIDE+RFRONT",
        0.4,
        base="60.1 above the desk; y of the piece runs to the front of the head",
    ),
    look=dict(type="headshell", style="stylus"),
    material="plastic, tip not stated",
    colour="#d1302a",
    finish="bright red, slightly see-through",
    refs=[("B9", "real stylus"), ("HHEAD", "from the front with the needle"), ("RSIDE", "side"), ("M21", "how it comes off")],
    build=["Extrude the side outline.", "Thin black lever with the needle below the front."],
    unknown=["tip material"],
)
P.part(
    "head_leads",
    "Leads at the cartridge",
    "cable",
    dict(dia=photo(0.9, "B9", None, 0.3), length=sd(22.0, "from the pins to the rear end of the plate", 4)),
    profile=sol(
        [
            dict(
                path=R3(
                    [
                        [a, -15.0, b],
                        [a, -17.5, b - 0.2],
                        [a * 0.8, -21.0, b + 1.6],
                        [a * 0.6, -25.0, b + 4.6],
                        [a * 0.5, -30.0, b * 0.25 + 9.6],
                    ]
                ),
                dia=0.9,
                colour=c,
            )
            for a, b, c in ((-1.9, 4.6, "#e8e8e6"), (1.9, 4.6, "#1a1a1b"), (-1.9, 7.3, "#9c2a2a"), (1.9, 7.3, "#2b2b2d"))
        ],
        "photo",
        "RSIDE+B9",
        1.2,
        base="61.5 above the desk",
    ),
    look=dict(type="cable"),
    material="thin wire",
    colour="#1c1c1d",
    finish="matt",
    detail=["Four thin leads in white, red and black; they run in an arc from the pins up under the plate."],
    refs=[("B9", "close up"), ("RSIDE", "side"), ("MMG", "colours of the leads")],
    build=["Four thin tubes along the paths."],
)
P.part(
    "clip_bush",
    "Bush of the arm clip",
    "ring",
    dict(dia=ph(9.2, "at its foot", 0.5), h=sd(3.9, "top at 58.6")),
    dims=dict(opening_dia=est(8.6, "hidden below its rim", 0.6), top_dia=sd(7.0)),
    profile=dict(
        kind="revolve",
        base="54.7 above the desk",
        rz=[[0, 0], [4.6, 0], [4.6, 0.5], [4.25, 0.9], [3.6, 1.3], [3.5, 3.3], [3.0, 3.9], [2.4, 3.9], [2.3, 2.5], [0, 2.5]],
        c="photo",
        src="RSIDE+RSLANT",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#d2d2cf",
    finish="smooth light grey",
    refs=[("B10", "real bush"), ("RSLANT", "collar"), ("RSIDE", "side outline")],
    build=["Revolve the profile."],
)
fx = lambda L: R3([[x - 266.0, z - 57.2] for x, z in L])
FORK = fx(
    [
        (262.9, 57.2),
        (267.4, 57.2),
        (267.4, 66.4),
        (268.6, 66.0),
        (270.6, 66.6),
        (272.4, 68.6),
        (273.6, 73.0),
        (273.6, 80.5),
        (272.4, 82.6),
        (270.2, 83.1),
        (268.8, 81.5),
        (268.6, 74.6),
        (267.6, 72.5),
        (265.2, 71.6),
        (263.2, 72.6),
        (262.5, 75.0),
        (261.6, 76.5),
        (260.2, 75.6),
        (259.3, 73.4),
        (260.6, 68.0),
        (261.4, 66.2),
        (262.9, 65.6),
    ]
)
P.part(
    "clip_fork",
    "Arm clip, fork",
    "tonearm",
    dict(w=photo(14.2, "RTOP2", None, 0.3), d=photo(5.2, "RTOP2", "y 106.8 to 111.9", 0.3), h=sd(25.9, "from 57.2 to 83.1")),
    dims=dict(
        post_dia=sd(4.45),
        left_prong_top_z=ph(76.5, tol=0.6),
        right_prong_top_z=sd(83.1, tol=0.4),
        channel_w=ph(6.2, "the tube lies in it", 0.5),
    ),
    profile=sol(
        [dict(pts=FORK, d=5.2, within=dict(box=[30, 5.2, 40], at=[0, 0, 8.4])), dict(cyl=[4.45, 10.0], at=[-0.9, 0.2, 0])],
        "photo",
        "RFRONT+RSLANT",
        0.6,
        base="57.2 above the desk; the point is x 266.0, y 109.35",
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=[
        "A round post that carries a Y-shaped fork: a short left prong and a tall right prong.",
        "The post turns in the light bush.",
    ],
    refs=[("B9", "fork from the front"), ("B10", "fork from the side"), ("RSLANT", "open fork"), ("RTOP2", "open, from above")],
    build=["Extrude the outline over 5.2 mm; round post below it."],
    unknown=["depth of the post in the bush"],
)
gx = lambda L: R3([[x - 267.5, z - 66.6] for x, z in L])
P.part(
    "clip_latch",
    "Arm clip, latch",
    "tonearm",
    dict(w=photo(14.0, "RTOP", "closed", 0.4), d=photo(3.1, "RTOP", "y 103.4 to 106.6", 0.3), h=sd(15.9, "from 66.6 to 82.5")),
    dims=dict(pivot_x=ph(269.6, tol=0.5), pivot_z=ph(69.5, tol=0.6), tab_tip_z=ph(82.1, "finger tab at the upper left", 0.5)),
    profile=sol(
        [
            dict(
                pts=gx(
                    [
                        (268.4, 66.6),
                        (271.4, 66.6),
                        (273.4, 69.2),
                        (274.4, 73.4),
                        (274.2, 77.2),
                        (272.6, 80.4),
                        (269.6, 82.3),
                        (265.6, 82.5),
                        (262.4, 81.7),
                        (260.7, 82.3),
                        (260.4, 80.6),
                        (261.2, 79.0),
                        (260.6, 75.6),
                        (261.0, 72.6),
                        (262.3, 72.4),
                        (262.0, 75.6),
                        (263.2, 78.0),
                        (265.4, 78.8),
                        (267.8, 78.0),
                        (268.9, 75.6),
                        (268.2, 72.0),
                    ]
                ),
                d=3.1,
            )
        ],
        "photo",
        "RSIDE+B10+RTOP",
        0.8,
        base="66.6 above the desk; the point is x 267.5, y 105.0",
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=[
        "A flat crescent behind the fork that turns over the tube; a small tab at its upper left end is for the finger.",
        "Open it swings to the right and stands out to x 282.",
    ],
    motion=dict(
        kind="rotate",
        axis="y",
        range_deg=ph(90, "closed over the tube, open to the right", 15, "RTOP+RTOP2"),
        pivot=[269.6, 105.0, 69.5],
    ),
    refs=[("B10", "closed, from the rear"), ("RTOP", "closed, from above"), ("RTOP2", "open, from above"), ("RSLANT", "open")],
    build=["Extrude the crescent over 3.1 mm."],
    unknown=["exact inner curve"],
)
P.part(
    "clip_screw",
    "Pivot screw of the latch",
    "screw",
    dict(dia=ph(3.2, tol=0.4), protrude=est(0.6, "low head", 0.3)),
    profile=sol(
        [dict(rz=[[0, 0], [1.6, 0], [1.6, 0.4], [1.3, 0.6], [0, 0.6]])] + cross(1.8, 0.45, 1, 0.25), "photo", "B9+RFRONT", 0.4
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, cross recess",
    refs=[("B9", "screw in the fork"), ("RFRONT", "place")],
    build=["Small black pan head on the front of the fork."],
)

# ---- cover and loose pieces ---------------------------------------------------------------------------------------------------------
zl = lambda z: round(z - 54.7, 3)
DOME = [
    (0.77, 54.7),
    (1.6, 71.0),
    (1.75, 71.4),
    (2.5, 72.0),
    (4.9, 72.9),
    (11.4, 75.1),
    (19.3, 77.4),
    (26.4, 79.3),
    (39.1, 82.1),
    (51.3, 84.1),
    (65.1, 85.6),
    (80.3, 86.5),
    (100, 86.72),
]
P.part(
    "lid",
    "Cover",
    "other",
    dict(w=m9(368.46), d=m6(278.4, "level with the case, as in the front view", 0.6), h=m9(32.0, "from 54.7 to 86.7")),
    dims=dict(
        wall_h=m9(16.3, "upright wall to the shoulder"),
        dome_rise=m9(15.7),
        dome_run=m9(100, "from the edge to the flat middle", 4),
        handle_x0=m9(133.74),
        handle_x1=m9(236.26),
        handle_y0=photo(247.0, "RLID", "scaled by the width", 0.8),
        handle_y1=photo(273.0, "RLID", "scaled by the width", 0.8),
        wall=est(2.5, "usual wall of a moulded cover", 0.6),
        corner_r=m6(19.4),
    ),
    profile=sol(
        [
            dict(inset=R3([[a, zl(z)] for a, z in DOME]), w=370.0, d=279.91, r=20.0),
            cut(
                inset=R3([[a + 2.4, zl(z) - (0 if z > 60 else 1) - (2.5 if z > 71 else 0)] for a, z in DOME]),
                w=370.0,
                d=279.91,
                r=20.0,
            ),
            dict(
                xy=rr(106.5, 29.0, 14.5, 0, round(260.0 - CY, 3)),
                h=24.0,
                at=[0, 0, 1.0],
                within=dict(inset=R3([[a, zl(z)] for a, z in DOME]), w=370.0, d=279.91, r=20.0),
            ),
            cut(box=[102.5, 26.0, 60], r=12.9, at=A(185.0, 260.0, -5)),
        ]
        + [dict(box=[12.6, 4.5, 4.0], at=A(x, 4.2, -2.6)) for x in (80.03, 290.0)],
        "drw",
        "M9",
        0.5,
        base="54.7 above the desk, the edge that rests on the case",
    ),
    look=dict(type="chassis", style="lid"),
    material="ABS (est)",
    colour=GREY,
    finish="light grey, very fine matt grain",
    printed=[
        dict(
            text="maker logo, dark grey, x 87.7 to 180.4, y 142.7 to 175.6, tops of the letters toward the handle: leave blank",
            src="RLID",
        ),
        dict(text="handytraxx, dark grey, x 143.4 to 282.5, y 100.3 to 124.5", src="RLID"),
        dict(text="play, red #b01116, x 86.7 to 134.9, y 100.9 to 125.6", src="RLID"),
    ],
    detail=[
        "Lifts off: two hooks at the rear hang in the slots of the case, two buckles at the front lock it.",
        "Upright walls, then a soft dome that is flat in the middle.",
        "A long opening for the hand lies over the handle opening of the case.",
        "The printing reads upright when the unit is carried by its handle.",
    ],
    motion=dict(kind="lift off", hinge_y=m6(3.4, "slots of the case")),
    refs=[
        ("M9", "outline from the front"),
        ("RLID", "straight from above"),
        ("RSHUT", "at an angle"),
        ("B4", "real cover"),
        ("B12", "cover beside the unit"),
    ],
    build=[
        "Rounded box with the dome of the profile, hollow, 2.5 mm wall.",
        "Hand opening with a closed wall round it.",
        "Two hooks at the rear.",
    ],
    unknown=["inner side: ribs, hook shape"],
)
P.part(
    "buckle",
    "Buckle of the cover",
    "hinge",
    dict(w=m9(35.0), d=photo(6.0, "RLID", "thick end, scaled by the width", 0.5), h=m9(15.0, "z 47.5 to 62.5")),
    dims=dict(
        corner_r=m9(3.2),
        thick_end_w=m9(8.6),
        thin_d=photo(4.6, "RLID", None, 0.4),
        dot_dia=m9(1.02),
        dot_count=m9(13, "rows of 3, 2, 3, 2, 3", 0),
        travel=m9(11.5, "locked and unlocked views", 1.5),
    ),
    profile=sol(
        [
            dict(pts=rr(35.0, 15.0, 3.2, 0, 7.5), d=4.6, at=[0, 2.3, 0]),
            dict(pts=rr(9.0, 15.0, 3.2, -13.0, 7.5), d=6.0, at=[0, 3.0, 0]),
            dict(box=[3.0, 6.0, 15.0], at=[-10.0, 3.0, 0], within=dict(side=[[-3.0, 0], [3.0, 0], [3.0, 15], [-3.0, 15]], w=1.6)),
        ]
        + [
            dict(
                cyl=[1.02, 0.35],
                at=[round(-2.6 + 2.5 * c + (1.25 if r % 2 else 0), 2), 4.55, round(3.1 + 2.15 * r, 2)],
                axis=[0, 1, 0],
            )
            for r in range(5)
            for c in range(2 if r % 2 else 3)
        ],
        "drw",
        "M9",
        0.4,
        base="47.5 above the desk; the point is the middle of the buckle at the wall of the case",
    ),
    look=dict(type="hinge", style="sliding buckle"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=[
        "It slides along the front edge of the cover and hooks under the tongue of the case.",
        "Its outer end is thicker and gives the finger a hold; 13 small raised dots beside it.",
        "The right one is the mirror image.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=m9(11.5, "locked and unlocked views", 1.5)),
    refs=[("M9", "both places from the front"), ("RLID", "from above"), ("B4", "real buckles")],
    build=["Rounded plate with a thicker end and 13 dots."],
    unknown=["hook behind it"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=m6(165.0), h=est(1.0, "thin felt", 0.4)),
    dims=dict(hole_dia=m6(7.1, tol=0.4)),
    profile=sol([dict(xy=disc(165.0, n=96), holes=[disc(7.3, n=24)], h=1.0)], "drw", "M6", 0.4),
    look=dict(type="platter"),
    material="felt",
    colour="#161617",
    finish="black felt, maker logo in gloss black",
    printed=[dict(text="maker logo, black on black: leave blank", src="B6+HACC")],
    refs=[("B6", "on the platter of a real unit"), ("B2", "on the platter"), ("HACC", "by itself"), ("M6", "circle and logo")],
    build=["Flat felt disc."],
)
P.part(
    "slip_sheet",
    "Slip sheet",
    "other",
    dict(dia=photo(165.0, "HACC+B12", "same size as the slip mat", 3), h=est(0.2, "thin film", 0.1)),
    dims=dict(hole_dia=est(7.3, "fits the spindle", 0.4)),
    profile=sol([dict(xy=disc(165.0, n=96), holes=[disc(7.3, n=24)], h=0.2, alpha=0.75)], "photo", "B12", 3),
    look=dict(type="platter"),
    material="plastic film",
    colour="#3a3b3d",
    finish="smooth, dark, slightly see-through",
    refs=[("B12", "half over the slip mat"), ("HACC", "under or over the mat")],
    build=["Thin smooth disc between mat and felt."],
)
P.part(
    "power_adapter",
    "AC adapter",
    "other",
    dict(
        w=photo(68.0, "HACC", "scaled by the slip mat", 4),
        d=photo(45.0, "HACC", "scaled by the slip mat", 4),
        h=est(30.0, "usual for this kind", 5),
    ),
    dims=dict(cable_dia=photo(3.6, "HACC", None, 0.8), ferrite_dia=photo(13.0, "HACC", None, 2)),
    profile=sol(
        [
            dict(box=[68.0, 45.0, 30.0], r=4, bevel=1.5),
            dict(cyl=[7, 14], at=[34, 4, 14], axis=[1, 0, 0]),
            dict(path=R3([[48, 4, 14], [60, 4, 8], [70, 20, 3], [66, 44, 3], [40, 52, 3], [20, 44, 3], [24, 34, 3]]), dia=3.6),
        ],
        "photo",
        "HACC",
        4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#161617",
    finish="black, matt grain",
    refs=[("HACC", "adapter with cable"), ("ACG", "how the plugs fit"), ("B12", "with EU plug and USB-C end")],
    build=["Rounded block with cable and USB-C plug."],
    unknown=["cable length"],
)
for k, t, w, d in (
    ("us", "US and Japan", 45, 33),
    ("eu", "Europe", 43, 33),
    ("au", "Australia", 42, 44),
    ("uk", "United Kingdom", 48, 50),
    ("kr", "second flat type", 42, 33),
):
    P.part(
        f"plug_{k}",
        f"Plug insert, {t}",
        "other",
        dict(
            w=photo(w, "HACC", "scaled by the slip mat", 4),
            d=photo(d, "HACC", "scaled by the slip mat", 4),
            h=est(9.0, "thin insert without pins", 3),
        ),
        profile=sol(
            [dict(box=[w, d, 9.0], r=(d / 2.2 if k == "au" else 4), bevel=0.8)]
            + [
                dict(box=q, at=a, turn=g, colour="#c9c6bc", metal=True)
                for q, a, g in {
                    "us": [([1.5, 6.3, 17], [-6.35, 0, 9], 0), ([1.5, 6.3, 17], [6.35, 0, 9], 0)],
                    "eu": [([4, 4, 19], [-9.5, 0, 9], 0), ([4, 4, 19], [9.5, 0, 9], 0)],
                    "au": [([1.6, 6.3, 17], [-6.9, 0, 9], 30), ([1.6, 6.3, 17], [6.9, 0, 9], -30)],
                    "uk": [([6.3, 4, 17], [-11, 6, 9], 0), ([6.3, 4, 17], [11, 6, 9], 0), ([4, 8, 22], [0, -14, 9], 0)],
                    "kr": [([1.5, 6.3, 17], [-6.35, 0, 9], 0), ([1.5, 6.3, 17], [6.35, 0, 9], 0)],
                }[k]
            ],
            "photo",
            "HACC",
            4,
        ),
        look=dict(type="other"),
        material="plastic, metal pins",
        colour="#161617",
        finish="black, fine grain",
        refs=[("HACC", "five inserts from above"), ("ACG", "how they fit")],
        build=["Small insert with its pins; pin sizes follow the plug standards."],
        unknown=["thickness"],
    )

# ---- placement: case ------------------------------------------------------------------------------------------------------------------
P.place("case_bottom", "case", m6(CX), m6(CY), FOOT)
P.place("case_top", "case.top", m6(CX), m6(CY), m9(43.2), parent="case")
for n, x, m in (("l", 77.0, False), ("r", 293.0, True)):
    P.place(
        "speaker_field", f"case.speaker_{n}", m9(x), m9(277.6), m9(30.07), axis=(0, 0.99929, -0.0377), parent="case", mirror=m
    )
P.place("top_plate", "plate", m6(148.03), m6(140.0), ph(52.7, "its top is 54.7", 0.3), parent="case.top")
P.place("control_panel", "panel", m6(327.495), m6(139.99), ph(52.7, "its top is 54.7", 0.3), parent="case.top")
P.place("control_frame", "panel.frame", m6(327.495), m6(139.99), est(43.4, "hidden", 3), parent="panel")
for i, x in enumerate((80.03, 290.015)):
    P.place(
        f'hinge_insert_{"lr"[i]}',
        f'case.hinge_{"lr"[i]}',
        m6(x),
        m6(3.38),
        ph(51.6, "floor of the slot", 0.8, "RFRONT"),
        parent="case.top",
    )
for s, x, y in FEET:
    P.place("foot", f"foot_{s}", m9(x), m10(y, tol=0.6), 0, parent="case")
for i, (x, y) in enumerate(CORNER):
    P.place(
        "case_screw",
        f"case.screw_corner_{i + 1}",
        m10(x),
        m10(y),
        est(20.0, "head at the bottom of its well", 3),
        face="bottom",
        rot=[20, 65, 10, 40][i],
        parent="case",
    )
for i, (x, y, z) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case.screw_{i + 1}",
        m9(x) if y > 200 else bo(x),
        bo(y),
        est(16.0, "head deep in its well", 4),
        face="bottom",
        rot=[75, 30, 50, 5, 25, 60][i],
        parent="case",
    )
P.place("battery_door", "battery_door", m10(DX), m10(DY), FOOT, parent="case")
[
    P.place(
        "battery_cell",
        f"battery.cell_{i + 1}",
        photo(14.5 + 15.0 * (i % 3), "KBAT", "three side by side, centred in the opening", 4),
        photo(139.8 - 51 + 51 * (i // 3) + (50.5 if i % 2 else 0), "KBAT", "two in line", 4),
        est(24.5, "behind the door", 4),
        axis=(0, -1 if i % 2 else 1, 0),
        parent="case",
        shown=False,
        note="not supplied; hidden behind the door",
    )
    for i in range(6)
]
P.place(
    "door_screw",
    "battery_door.screw",
    m10(62.85),
    m10(139.8),
    est(4.3, "head level with the door", 0.6),
    face="bottom",
    rot=35,
    parent="battery_door",
)
P.place(
    "rating_label",
    "label.rating",
    bo(185.0),
    bo(183.1),
    est(1.8, "floor of its shallow recess", 0.1),
    face="bottom",
    parent="case",
)

# ---- placement: right side --------------------------------------------------------------------------------------------------------------
FXS = 364.2
P.place(
    "side_panel",
    "case.side_panel",
    photo(362.6, "RSIDE+RSLANT", "its face lies at 364.2", 0.4),
    m8(139.98),
    m8(25.79),
    face="right",
    parent="case",
)
for i, (u, v) in enumerate(((6.59, 8.21), (100.0, 17.49), (193.5, 8.21))):
    P.place(
        "panel_screw_side",
        f"right.screw_{i + 1}",
        photo(FXS, "RSIDE+RSLANT", "panel face", 0.4),
        sy(u),
        sz(v),
        face="right",
        rot=[10, 45, 30][i],
        parent="case.side_panel",
    )
side = lambda part, id, u, v, name, **k: P.put(part, id, (sy(u), sz(v)), "right", name, face="right", face_x=FXS, **k)
side("slide_switch", "right.fader_reverse", 17.95, 6.58, "Fader reverse", label="FADER REVERSE")
side("jack_35", "right.headphones", 31.47, 10.19, "Headphones 3.5 mm")
side("phones_knob", "right.headphone_volume", 46.02, 10.19, "Headphone volume")
side("slide_switch", "right.phones_source", 60.56, 6.58, "Headphones: direct or master", label="DIRECT MASTER")
side("slide_switch", "right.cartridge", 75.07, 6.76, "Cartridge type", label="CARTRIDGE")
side("rca_red", "right.output_r", 92.74, 10.19, "Output, right", label="R")
side("rca_white", "right.output_l", 107.29, 10.19, "Output, left", label="L")
side("slide_switch", "right.speaker", 124.93, 6.58, "Speaker on or off", label="SPEAKER")
side("jack_35", "right.aux_in", 138.45, 10.19, "AUX input 3.5 mm", label="AUX IN")
side("usb_c", "right.dc_in", 168.55, 8.70, "Power input USB-C", label="DC 5V IN")
side("power_key", "right.power", 183.11, 7.58, "Power")

# ---- placement: deck ------------------------------------------------------------------------------------------------------------------
P.place("platter_well", "deck.well", PX, PY, est(46.7, "hidden", 2), parent="case.top")
P.put(
    "platter",
    "deck.platter",
    (PX, PY),
    "deck",
    "Platter",
    z_base=51.0,
    slipmat=dict(dia=165.0, top_h=3.4, thickness=1.0, color="#161617"),
)
P.place("platter_mat", "deck.mat", PX, PY, ph(55.5, "its face lies at 57.1", 0.3), parent="deck.platter")
P.place("hub", "deck.hub", PX, PY, ph(55.5, "floor of the recess, 1.6 below the mat", 0.5), parent="deck.platter")
P.place("spindle_clip", "deck.spindle_clip", PX, PY, ph(55.6, tol=0.4), parent="deck.platter")
P.put("spindle", "deck.spindle", (PX, PY), "deck", "Centre spindle", z_base=55.25)
P.place("adapter_seat", "deck.adapter_seat", EX, EY, est(48.6, "floor not visible", 1.5), parent="case.top")
P.put("adapter", "deck.ep_adaptor", (EX, EY), "deck", "EP adapter", z_base=50.0, h=0.05, rot_deg=90)
P.place("adapter_post", "deck.adapter_post", EX, EY, est(49.0, "its top lies at 53.6", 1), parent="deck.adapter_seat")

# ---- placement: control panel -------------------------------------------------------------------------------------------------------------
for i, (x, y) in enumerate(((299.52, 14.99), (355.50, 14.99), (299.52, 264.99), (355.50, 264.99))):
    P.place(
        "panel_screw",
        f"panel.screw_{i + 1}",
        m6(x),
        m6(y),
        ph(52.9, "head level with the panel", 0.3),
        rot=[22, 5, 40, 70][i],
        face="top",
        parent="panel",
    )
P.put("power_led", "panel.power_led", (m6(327.49), m6(16.97)), "panel", "Power lamp", z_base=54.0)
put = lambda part, id, x, y, g, name, **k: P.put(part, id, (m6(x), m6(y)), g, name, **k)
big = lambda id, x, y, g, name, label: put("knob_big", id, x, y, g, name, label=label)
small = lambda id, x, y, g, name, label: put("knob_small", id, x, y, g, name, label=label, z_base=52.7)
big("panel.master_volume", 343.01, 37.00, "panel", "Master volume", "MASTER VOLUME")
big("filter.cutoff", 312.01, 61.98, "filter", "Filter", "FILTER")
big("panel.pitch", 343.01, 138.49, "panel", "Pitch", "PITCH")
small("loop.mix", 312.01, 93.46, "loop", "Loop mix", "MIX")
small("delay.feedback", 343.01, 171.45, "delay", "Delay feedback", "FEEDBACK")
small("delay.tempo", 343.01, 193.96, "delay", "Delay tempo", "TEMPO")
put("key", "filter.type", 342.98, 62.00, "filter", "Filter type", label="TYPE")
put("key", "loop.rec", 312.01, 114.48, "loop", "Record loop", label="REC")
put("key", "loop.stop", 327.49, 114.48, "loop", "Stop or clear loop", label="STOP/CLEAR")
put("key", "loop.play", 342.98, 114.48, "loop", "Play loop", label="PLAY")
put("key", "delay.on", 342.98, 216.50, "delay", "Delay on", label="ON")
for id, x, y, g, c in (
    ("filter.led", 320.01, 49.98, "filter", "#fff0a0"),
    ("loop.led", 320.01, 78.49, "loop", "#f4ff50"),
    ("delay.led", 320.01, 155.0, "delay", "#ff5a58"),
):
    put("led", id, x, y, g, f"{g.capitalize()} lamp", z_base=54.0, light_color=c)
P.place(
    "toggle",
    "panel.scratch_effect.lever",
    ph(319.3, "its foot; the lever crosses the panel at x 312", 0.8),
    m6(37.0),
    est(47.6, "hidden end", 1),
    axis=(-0.7071, 0, 0.7071),
    parent="panel",
)
for id, x, y in (("loop.speed.lever", 343.0, 93.5), ("panel.rpm.lever", 312.0, 138.49)):
    P.place("toggle", id, m6(x), m6(y), est(44.4, "hidden end; the top lies at 67.2", 1), parent="panel")
for id, x, y in (("scratch_effect", 312.01, 37.0), ("speed", 343.0, 93.48), ("rpm", 312.01, 138.49)):
    P.place("toggle_slot", f"panel.slot_{id}", m6(x), m6(y), est(47.2, "dark floor", 1.5), parent="panel")
P.control_of(
    ["panel.scratch_effect.lever"],
    "panel.scratch_effect",
    (m6(312.01), m6(37.0)),
    "panel",
    "Scratch and effect",
    "switch",
    src="M7",
    w=20.03,
    d=6.0,
    h=9.8,
    label="SCRATCH &EFFECT",
    orientation="tips left and right",
    positions=["BYPASS", "ON"],
)
P.control_of(
    ["loop.speed.lever"],
    "loop.speed",
    (m6(343.0), m6(93.5)),
    "loop",
    "Loop speed",
    "switch",
    src="M7",
    w=20.03,
    d=6.0,
    h=12.5,
    label="SPEED",
    orientation="tips left and right",
    positions=["33/45", "1", "45/33"],
)
P.control_of(
    ["panel.rpm.lever"],
    "panel.rpm",
    (m6(312.0), m6(138.49)),
    "panel",
    "Platter speed",
    "switch",
    src="M7",
    w=20.03,
    d=6.0,
    h=12.5,
    label="RPM",
    orientation="tips left and right",
    positions=["33", "45", "78"],
)
P.place("fader_slot_v", "delay.level.slot", m6(311.99), m6(193.98), est(47.0, "dark floor", 1.5), parent="panel")
P.place("fader_slot_h", "crossfader.slot", m6(327.53), m6(247.47), est(47.0, "dark floor", 1.5), parent="panel")
put(
    "fader_cap",
    "delay.level",
    312.02,
    193.98,
    "delay",
    "Delay level",
    z_base=58.0,
    label="LEVEL",
    slot=dict(x=311.99, y0=167.91, y1=220.05, w=3.14),
)
put(
    "fader_cap",
    "crossfader",
    327.49,
    247.47,
    "crossfader",
    "Crossfader",
    z_base=57.3,
    rot_deg=90,
    slot=dict(y=247.47, x0=301.46, x1=353.60, w=3.42),
)

# ---- placement: tonearm, resting in its clip ---------------------------------------------------------------------------------------------
P.place("arm_disc", "tonearm.disc", AX, AY, ph(52.7, "level with the plate", 0.3), parent="plate")
P.place("arm_column", "tonearm.column", AX, m6(68.5, tol=1.5), H, parent="tonearm.disc")
P.place("arm_drum", "tonearm.drum", AX, AY, sd(60.4), parent="tonearm.column")
for n, x, f in (("left", 247.0, "left"), ("right", 283.0, "right")):
    P.place("pivot_screw", f"tonearm.pivot_{n}", ph(x, "in its hole", 0.5), sd(67.4), sd(74.1), face=f, parent="tonearm.drum")
P.place("arm_housing", "tonearm.housing", m6(265.25), m6(45.01), sd(75.85), axis=(0, 1, 0), parent="tonearm.drum")
P.place("pressure_knob", "tonearm.pressure", m6(265.02), m6(45.0), sd(75.85), axis=(0, -1, 0), parent="tonearm.housing")
P.place(
    "arm_tube", "tonearm.tube", m6(265.02), m6(96.0), sd(round(TZ(96), 2)), axis=(0, 0.99985, -0.0176), parent="tonearm.housing"
)
P.place("head_shell", "tonearm.head.shell", m6(HX), m6(HY), sd(65.6), parent="tonearm.tube")
for n, x, y, a in (("left", 250.36, 229.82, 20), ("right", 262.24, 234.23, 20)):
    P.place(
        "head_screw", f"tonearm.head.screw_{n}", m6(x), m6(y), sd(72.0, tol=0.5), rot=a, face="top", parent="tonearm.head.shell"
    )
hq = lambda u, v: (
    round(251.2 + U2[0] * u + V[0] * v, 2),
    round(243.0 + U2[1] * u + V[1] * v, 2),
)  # u to the right of the head, v toward its front, from the middle of the front edge
hx, hy = hq(1.0, -15.5)
P.place(
    "cartridge",
    "tonearm.cartridge",
    ph(hx, tol=0.5),
    ph(hy, tol=0.5),
    sd(61.5),
    rot=m6(20.0, tol=0.5),
    parent="tonearm.head.shell",
)
P.place(
    "head_leads",
    "tonearm.leads",
    ph(hx, tol=1),
    ph(hy, tol=1),
    sd(61.5, tol=0.6),
    rot=m6(20.0, tol=0.5),
    parent="tonearm.cartridge",
)
hx, hy = hq(1.0, -10.2)
P.place("stylus", "tonearm.stylus", ph(hx, tol=0.5), ph(hy, tol=0.5), sd(60.1), rot=m6(20.0, tol=0.5), parent="tonearm.cartridge")
TIP = hq(1.0, -5.0)
P.place("clip_bush", "tonearm.clip.bush", m6(265.1), sd(109.55), H, parent="plate")
P.place(
    "clip_fork",
    "tonearm.clip.fork",
    photo(266.0, "RTOP2", None, 0.3),
    photo(109.35, "RTOP2", None, 0.3),
    sd(57.2, tol=0.5),
    parent="tonearm.clip.bush",
)
P.place(
    "clip_latch",
    "tonearm.clip.latch",
    photo(267.5, "RTOP", None, 0.3),
    photo(105.0, "RTOP", None, 0.3),
    sd(66.6, tol=0.5),
    parent="tonearm.clip.fork",
)
P.place(
    "clip_screw",
    "tonearm.clip.screw",
    ph(270.0, tol=0.5),
    photo(111.95, "RTOP2", None, 0.3),
    ph(69.3, tol=0.6),
    face="front",
    parent="tonearm.clip.fork",
)
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M6", **k)
G(
    "tonearm.arm",
    "Tone arm (straight, spring-loaded force)",
    "tonearm",
    (AX, AY),
    ["tonearm.drum", "tonearm.housing", "tonearm.pressure", "tonearm.tube"],
    dia=38.9,
    h=26.1,
    tonearm=dict(
        kind="straight tube, fixed head turned by 20 degrees, tracking force set with a small knob, no counterweight",
        pivot=dict(x=265.02, y=67.5),
        effective_length_mm=round(math.hypot(TIP[0] - 265.02, TIP[1] - 67.5), 1),
        offset_angle_deg=20.0,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(265.02 - 102.5, 67.5 - 132.5), 2)),
        rest_stylus=dict(x=TIP[0], y=TIP[1]),
        arm_axis_h_mm=21.1,
        top_h_mm=26.1,
        tube_dia_mm=6.0,
        tube_path_rest_xy=dict(points=[[265.02, 97.4], [265.02, 176.4]]),
        headshell=dict(
            root_xy=[264.9, 200.5], plate_len_mm=44.0, plate_w_mm=17.9, plate_t_mm=3.8, finger_lift_len_mm=14.5, color="#19191a"
        ),
        arm_rest=dict(x=266.0, y=109.35, h_mm=28.4),
        arm_lift=None,
    ),
)
G(
    "tonearm.head",
    "Head with cartridge",
    "headshell",
    (m6(HX), m6(HY)),
    ["tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus", "tonearm.leads"],
    w=39.7,
    d=68.0,
    h=24.8,
    rotation_deg=20.0,
    part_of="tonearm.arm",
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", (m6(266.0), m6(109.35)), ["tonearm.clip.fork"], w=14.2, d=5.2, h=28.4)
G(
    "tonearm.clip",
    "Arm clip",
    "arm_clamp",
    (m6(267.5), m6(105.0)),
    ["tonearm.clip.latch"],
    w=14.0,
    d=3.1,
    h=27.8,
    part_of="tonearm.arm_rest",
)

# ---- placement: loose pieces ---------------------------------------------------------------------------------------------------------------
P.place("lid", "lid", m9(CX), m6(CY), H, shown=False, note="clipped on for transport; left off in the normal view")
P.place("buckle", "lid.buckle_l", m9(76.0), m6(279.6), m9(47.5), parent="lid", shown=False)
P.place("buckle", "lid.buckle_r", m9(294.0), m6(279.6), m9(47.5), parent="lid", mirror=True, shown=False)
P.place(
    "slip_mat", "accessory.slip_mat", PX, PY, 57.3, parent="deck.platter", shown=False, note="lies on the slip sheet when in use"
)
P.place(
    "slip_sheet",
    "accessory.slip_sheet",
    PX,
    PY,
    57.1,
    parent="deck.platter",
    shown=False,
    note="lies between platter mat and slip mat",
)
P.place("power_adapter", "accessory.power_adapter", 440.0, 60.0, 0, shown=False, note="loose, beside the unit")
for i, k in enumerate(("us", "eu", "au", "uk", "kr")):
    P.place(
        f"plug_{k}",
        f"accessory.plug_{k}",
        410.0 + 56 * (i % 2),
        140.0 + 56 * (i // 2),
        0,
        shown=False,
        note="loose, beside the unit",
    )

# ---- printing --------------------------------------------------------------------------------------------------------------------------------
say = lambda t, x0, y0, x1, y1, src="M7", **k: P.text(t, [x0, y0, x1, y1], src, color=k.pop("color", DARK), **k)
P.brand([256.9, 122.1, 286.75, 132.6], "M6", "maker logo on the top plate")
P.brand([210.7, 140.2, 286.7, 149.7], "M6", "model name in the maker's own letters on the top plate")
P.brand([35.1, 123.3, 87.7, 141.7], "M6", "maker logo sunk into the platter mat", level=2.4)
for t, *b in (
    ("SCRATCH", 304.67, 20.53, 319.24, 23.04),
    ("&EFFECT", 305.06, 24.09, 319.03, 26.56),
    ("MASTER", 336.63, 20.53, 349.47, 23.0),
    ("VOLUME", 336.42, 24.09, 349.54, 26.53),
    ("BYPASS", 293.59, 28.08, 305.8, 30.55),
    ("ON", 318.22, 28.11, 322.45, 30.55),
    ("FILTER", 322.1, 48.75, 332.68, 51.2),
    ("TYPE", 338.92, 54.64, 347.07, 57.01),
    ("LOOP", 323.44, 77.0, 331.76, 79.4),
    ("SPEED", 337.86, 80.57, 348.13, 83.04),
    ("MIX", 309.4, 84.59, 314.75, 87.02),
    ("33/45", 330.63, 84.34, 337.41, 87.31),
    ("1", 342.35, 84.6, 343.35, 87.02),
    ("45/33", 348.52, 84.34, 355.47, 87.31),
    ("STOP", 323.44, 103.53, 331.58, 106.0),
    ("/CLEAR", 321.46, 106.85, 333.35, 109.81),
    ("REC", 309.12, 107.13, 315.04, 109.56),
    ("PLAY", 339.1, 107.13, 347.11, 109.49),
    ("RPM", 308.73, 125.61, 315.36, 127.98),
    ("PITCH", 338.5, 125.61, 347.53, 128.05),
    ("33", 302.06, 129.64, 305.8, 132.07),
    ("45", 310.0, 129.64, 313.95, 132.07),
    ("78", 318.11, 129.6, 321.78, 132.03),
    ("DELAY", 322.3, 153.76, 332.68, 156.2),
    ("LEVEL", 307.11, 161.14, 316.91, 163.5),
    ("FEEDBACK", 334.69, 162.62, 351.55, 165.05),
    ("TEMPO", 337.51, 185.12, 348.45, 187.52),
    ("ON", 340.83, 209.11, 345.06, 211.51),
):
    say(t, *b)
for _n, _p in (
    (
        "ring",
        R3([[327.53 + 1.3 * math.sin(math.radians(a)), 12.62 - 1.3 * math.cos(math.radians(a))] for a in range(40, 321, 20)]),
    ),
    ("bar", [[327.53, 10.75], [327.53, 12.45]]),
):
    P.print("printed_path", [326.08, 10.69, 328.98, 13.97], "M7", points=_p, line_mm=0.33, color=DARK, note=f"power sign, {_n}")

P.print(
    "printed_dots",
    [304.6, 31.6, 319.45, 32.4],
    "M7",
    points=[[305.02, 31.99], [319.03, 31.99]],
    dot_mm=0.78,
    color=DARK,
    note="two dots over the SCRATCH & EFFECT slot",
)
P.print(
    "printed_dots",
    [335.6, 88.1, 350.4, 88.9],
    "M7",
    points=[[336.0, 88.5], [343.01, 88.5], [350.0, 88.5]],
    dot_mm=0.78,
    color=DARK,
    note="three dots over the SPEED slot",
)
P.print(
    "printed_dots",
    [304.6, 133.0, 319.5, 133.9],
    "M7",
    points=[[305.02, 133.48], [312.01, 133.48], [319.03, 133.48]],
    dot_mm=0.78,
    color=DARK,
    note="three dots over the RPM slot",
)
for t, x0, x1, y0, y1, gx1 in (
    ("FILTER", 296.42, 358.64, 50.0, 74.01, 334.0),
    ("LOOP", 296.38, 358.64, 78.5, 121.59, 334.0),
    ("DELAY", 296.38, 358.64, 155.0, 226.57, 334.0),
):
    r = 1.7
    P.print(
        "printed_path",
        [x0, y0, x1, y1],
        "M7",
        points=R3(
            [[318.3, y0], [x0 + r, y0]]
            + arc(x0 + r, y0 + r, r, 270, 180, 5)
            + arc(x0 + r, y1 - r, r, 180, 90, 5)
            + arc(x1 - r, y1 - r, r, 90, 0, 5)
            + arc(x1 - r, y0 + r, r, 0, -90, 5)
            + [[gx1, y0]]
        ),
        line_mm=0.25,
        color=DARK,
        note=f"frame of {t}: open at the lamp and its word",
    )
XS, YS = [round(300.64 + 1.0345 * k, 3) for k in range(23)], [round(82.62 + 1.034 * k, 3) for k in range(18)]
fade = (
    lambda x, y: (abs(x - 312.02) < 6.6 and abs(y - 86) < 2.0 and abs(x - 312.02) < 4.2)
    or math.hypot(x - 312.01, y - 93.46) < 3.8
    or (abs(x - 312.02) < 0.9 and 88 < y < 91)
    or (y > 95 and abs(abs(x - 312.01) - (y - 93.46) * 0.6) < 0.7 and y < 98.2)
    or ((x, y) in [(XS[0], YS[0]), (XS[-1], YS[0]), (XS[0], YS[-1]), (XS[-1], YS[-1])])
)
P.print(
    "printed_dots",
    [300.5, 82.5, 323.5, 100.3],
    "M7",
    points=[[x, y] for y in YS for x in XS if not fade(x, y)],
    dot_mm=0.21,
    color=DARK,
    note="grid of about 340 tiny dots round the MIX knob, 23 x 18 with a pitch of 1.03; free round the word and the knob",
)
for n, x, y in (("MASTER VOLUME", 343.01, 37.0), ("FILTER", 312.01, 61.98), ("PITCH", 343.01, 138.49)):
    P.print(
        "printed_arc",
        [round(x - 9.63, 2), round(y - 9.63, 2), round(x + 9.63, 2), round(y + 8.4, 2)],
        "M7",
        centre=[x, y],
        r_outer=9.63,
        arcs=[dict(a0=210, a1=355, w0=0.12, w1=0.3), dict(a0=5, a1=150, w0=0.12, w1=0.3)],
        color=DARK,
        note=f"ring round the {n} knob in two halves that grow a little thicker; degrees from the rear, clockwise",
    )
for n, x, y in (("FEEDBACK", 343.05, 171.45), ("TEMPO", 343.05, 193.96)):
    P.print(
        "printed_arc",
        [round(x - 4.62, 2), round(y - 4.62, 2), round(x + 4.62, 2), round(y + 4.05, 2)],
        "M7",
        centre=[x, y],
        r_outer=4.62,
        arcs=[dict(a0=210, a1=355, w0=0.12, w1=0.25), dict(a0=5, a1=150, w0=0.12, w1=0.25)],
        color=DARK,
        note=f"ring round the {n} knob in two halves",
    )
P.print(
    "printed_ticks",
    [309.2, 88.7, 314.8, 98.0],
    "M7",
    centre=[312.01, 93.46],
    r0=3.6,
    r1=4.75,
    marks=[[0, 0.22], [150, 0.22], [210, 0.22]],
    color=DARK,
    note="three marks of the MIX knob: both ends and the middle",
)
P.print(
    "printed_lines",
    [300.01, 171.2, 324.0, 216.75],
    "M7",
    points=[
        [a, y, b, y]
        for y in (175.97, 180.49, 184.97, 189.48, 198.47, 202.99, 207.47, 211.99)
        for a, b in ((300.01, 310.46), (313.56, 324.0))
    ],
    line_mm=0.25,
    color=DARK,
    note="fine marks of the LEVEL scale",
)
P.print(
    "printed_lines",
    [300.01, 171.2, 324.0, 216.75],
    "M7",
    points=[[a, y, b, y] for y in (171.47, 193.98, 216.48) for a, b in ((300.01, 310.46), (313.56, 324.0))],
    line_mm=0.49,
    color=DARK,
    note="heavy marks at both ends and in the middle",
)
P.print(
    "printed_lines",
    [304.8, 235.5, 350.25, 259.48],
    "M7",
    points=[[x, a, x, b] for x in (305.02, 327.49, 350.0) for a, b in ((235.5, 245.8), (249.15, 259.48))],
    line_mm=0.49,
    color=DARK,
    note="three marks of the crossfader: both ends and the middle",
)
yu = lambda u: round(236.28 - SU * u, 2)
zv = lambda v: round(14.5 + SU * v, 2)
on = lambda t, u0, v0, u1, v1, **k: P.text(t, [yu(u1), zv(v0), yu(u0), zv(v1)], "M8", face="right", color=DARK, **k)
for t, *b in (
    ("FADER", 14.84, 17.55, 21.14, 19.05),
    ("REVERSE", 13.44, 14.98, 22.57, 16.49),
    ("ON", 14.65, 10.95, 17.4, 12.49),
    ("OFF", 18.7, 10.95, 22.24, 12.49),
    ("MIN", 39.93, 3.63, 43.38, 5.09),
    ("MAX", 48.54, 3.63, 52.83, 5.09),
    ("DIRECT", 53.16, 10.95, 60.1, 12.49),
    ("MASTER", 61.2, 10.95, 69.06, 12.49),
    ("CARTRIDGE", 70.45, 14.98, 81.81, 16.52),
    ("MM", 71.29, 10.99, 74.3, 12.46),
    ("CERAMIC", 75.73, 10.95, 84.7, 12.49),
    ("R", 92.18, 18.28, 93.31, 19.75),
    ("L", 106.83, 18.28, 107.78, 19.75),
    ("OUTPUT", 95.99, 0.95, 104.01, 2.53),
    ("SPEAKER", 120.28, 14.98, 129.58, 16.49),
    ("ON", 121.56, 10.95, 124.3, 12.49),
    ("OFF", 125.75, 10.95, 129.29, 12.49),
    ("AUX IN", 135.12, 14.95, 141.67, 16.49),
    ("DC 5V IN", 164.39, 14.98, 172.7, 16.52),
):
    on(t, *b)
P.print(
    "printed_dots",
    [yu(126.3), zv(9.9), yu(16.6), zv(10.5)],
    "M8",
    face="right",
    points=[[yu(u), zv(10.18)] for u in (16.92, 19.02, 59.5, 61.58, 74.04, 76.13, 123.9, 125.95)],
    dot_mm=0.49,
    color=DARK,
    note="pairs of dots over the four slide switches",
)
P.print(
    "printed_path",
    [yu(63.8), zv(17.3), yu(27.6), zv(17.6)],
    "M8",
    face="right",
    points=[[yu(27.7), zv(17.45)], [yu(63.7), zv(17.45)]],
    line_mm=0.25,
    color=DARK,
    note="line over socket, knob and switch of the headphones",
)
for _n, _p in (
    (
        "bow",
        R3(
            [
                [yu(45.94) + 0.75 * math.cos(math.radians(a)), zv(19.72) + 0.75 * math.sin(math.radians(a))]
                for a in range(-20, 201, 20)
            ]
        ),
    ),
    ("left cup", [[yu(46.58), zv(18.35)], [yu(46.58), zv(19.0)]]),
    ("right cup", [[yu(45.3), zv(18.35)], [yu(45.3), zv(19.0)]]),
):
    P.print(
        "printed_path",
        [yu(46.76), zv(18.28), yu(45.12), zv(20.55)],
        "M8",
        face="right",
        points=_p,
        line_mm=0.35,
        color=DARK,
        note=f"headphone sign, {_n}",
    )
for _n, _p in (
    (
        "ring",
        R3(
            [
                [yu(183.07) + 1.0 * math.sin(math.radians(a)), zv(15.6) + 1.0 * math.cos(math.radians(a))]
                for a in range(40, 321, 20)
            ]
        ),
    ),
    ("bar", [[yu(183.07), zv(15.75)], [yu(183.07), zv(17.0)]]),
):
    P.print(
        "printed_path",
        [yu(184.17), zv(14.54), yu(181.97), zv(17.04)],
        "M8",
        face="right",
        points=_p,
        line_mm=0.25,
        color=DARK,
        note=f"power sign, {_n}",
    )
P.print(
    "printed_path",
    [yu(50.8), zv(5.6), yu(41.2), zv(15.0)],
    "M8",
    face="right",
    points=R3(
        [[yu(46.02) - 4.6 * math.sin(math.radians(a)), zv(10.19) + 4.6 * math.cos(math.radians(a))] for a in range(-142, 143, 12)]
    ),
    line_mm=0.25,
    color=DARK,
    note="ring round the headphone knob from MIN to MAX",
)

# ---- pictures and cameras --------------------------------------------------------------------------------------------------------------------
for k, f, n in (
    ("RFRONT", "front01", None),
    ("RSLANT", "slant01", "the arm lies on a record here and its clip is open"),
    ("RSIDE", "side", None),
    ("RTOP", "top01", "straight from above"),
    ("RTOP2", "top02", "straight from above; the arm lies on a record"),
):
    if f != "top01" and os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json", None, n)
P.flat_file(
    "RTOP",
    "work/flat-top01.json",
    "straight from above; raised pieces look shifted away from the middle of the picture, and the outline of the turned crossfader cap is drawn unturned",
)
P.gaps = [
    "The highest point measures 83.1 mm (tip of the arm clip, closed), 0.9 mm less than the published height of 84 mm; not explained, the measured value is kept.",
    "No straight photo of the left side was found; drawing, rear and angled photos show a plain wall.",
    "Inside of the case, belt, motor and battery compartment were not measured; Korg's photos of the opened control panel and of the open battery compartment are linked.",
    "Thickness of both plates, depth of slots, platter well and EP adapter seat, and the speakers behind the holes are estimates: only darkness is visible.",
    "Inner side of the cover and the hooks of its hinge and buckles are not shown anywhere.",
    "Underside: screws, label and logo come from one photo of a used unit (+-1 mm); feet, ribs and battery door from the drawing.",
    "Korg's renders print TIME where the manual and real units print TEMPO: TEMPO is used.",
    "The colour of the lit power lamp is not shown.",
    "AC adapter and plugs: sizes from one photo scaled by the slip mat; the cable length is not published.",
    "The label carries a serial number and an address; both are left out on purpose.",
    "Pictures of the 2024 prototype (square arm base) were found and not measured.",
    "Used units are often shown with a clear plastic strip under the head; it is a transport guard, not described in the manual, and not modelled.",
]
P.brief = dict(
    summary="Portable turntable of 370 x 280 mm in light grey with a seven-inch platter, a black arm with fixed head on a round drum, a hand opening at the front, two speaker fields in the front wall and a control panel along the right side with looper, filter, delay, two faders and three metal switches. The domed cover is a loose piece.",
    start_from="No finished build is close: take the general belt-drive deck only for the platter and the spindle. Case, plates, arm, clip and controls follow the profiles here.",
    new_shapes=[
        "Case with a domed underside and four round ribs that end over the feet.",
        "Hand opening in the top that runs into a notch of the front wall, with a grip bar between them.",
        "Speaker fields of 428 small holes, half of them blind.",
        "Top plate that curves round the hand opening, and a separate control panel with four screws.",
        "Low black tone arm: drum with a flat dome, round housing across it, small knurled force knob, straight tube, head turned by 20 degrees with a slim finger lift.",
        "Arm clip: round post with a Y-shaped fork and a crescent latch.",
        "Threaded metal switch levers in long slots.",
        "Domed cover with a hand opening and two sliding buckles.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about its drum, the needle is about 171 mm from that point; open the clip first.",
    "The crossfader cuts the record; its direction can be reversed with the switch on the side.",
    "REC, PLAY and STOP/CLEAR run a loop of about 20 seconds; SPEED plays it at 33/45, 1 or 45/33 of its speed.",
    "The panel can be turned by 180 degrees for left-handed use.",
    "A twelve-inch record is wider than the platter and reaches over the EP adapter and the hand opening.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
