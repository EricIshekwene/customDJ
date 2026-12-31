"""Reloop RMX-10 BT packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Every number below was read on the manual's straight-on renders (10.1 px per mm from above, 10.0 px per mm front and rear) or fitted on
the maker's three-quarter renders through five solved cameras; tolerances are what the two ways disagreed by, or the width of the edge.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rmx-10-bt", raw=os.environ.get("RAW", "/home/user/raw/reloop-rmx-10-bt"), kit=KIT)
M = "manual/Reloop-rmx-10_bt_instruction_manual_20191219.pdf"
P.source("M4", M, page=4, title="Instruction manual p.4: top view render with numbers", tag="photo", tol=0.1)
P.source("M5F", M, page=5, title="Instruction manual p.5: front view render", tag="photo", tol=0.1)
P.source("M5R", M, page=5, title="Instruction manual p.5: rear view render", tag="photo", tol=0.1)
P.source("M10", M, page=10, title="Instruction manual p.10: the top view again (English chapter)", tag="photo", tol=0.1)
P.source("M11", M, page=11, title="Instruction manual p.11: front and rear view again (English chapter)", tag="photo", tol=0.1)
P.source("M12", M, page=12, title="Instruction manual p.12: what each control does, specifications", kind="page")
P.source(
    "PAGE", url="https://www.reloop.com/reloop-rmx-10-bt", title="Maker product page: features and specifications", kind="page"
)
PIC = "photo/reloop_243160_Reloop_"
P.source("TP", PIC + "TP.jpg", title="Maker render, straight from above, 1800 px")
P.source("PP", PIC + "PP.jpg", title="Maker render, three-quarter view from the front left (left side), with a phone")
P.source("AB2", PIC + "AB2.jpg", title="Maker render, three-quarter view from the front right (right side)")
P.source("AB1", PIC + "AB1.jpg", title="Maker render, three-quarter view from behind (left side)")
P.source("FR", PIC + "FR.jpg", title="Maker render, front, camera a little above")
P.source("BA", PIC + "BA.jpg", title="Maker render, rear, camera a little above")
P.source("NEWS", "photo/reloop_new_rmx-10_bt.jpg", title="Maker news 6 November 2019: release picture")
P.source(
    "VIDEO", "photo/reloop_rmx-10_bt_introduction_video.jpg", title="Maker news 11 December 2019: real photo, the mixer in use"
)


# m: read on a straight render of the manual. v: fitted on a three-quarter picture through its solved camera
def m(x, how, tol=0.1, src="M4"):
    return photo(x, src, how, tol)


def f(x, how, tol=0.1):
    return photo(x, "M5F", how, tol)


def r(x, how, tol=0.1):
    return photo(x, "M5R", how, tol)


def v(x, src, how, tol=0.2):
    return photo(x, src, how, tol)


def turn(a, k):
    return [[round(-x, 3), z] for x, z in reversed(a)] if k else a


def mirror(a):
    return [[round(-x, 3), z] for x, z in a] + [[x, z] for x, z in reversed(a)]  # half outline (x, height) to a closed one


def circ(cx, cy, dia, n=40):
    return [
        [round(cx + dia / 2 * math.cos(2 * math.pi * i / n), 3), round(cy + dia / 2 * math.sin(2 * math.pi * i / n), 3)]
        for i in range(n)
    ]


def rrect(cx, cy, w, d, rad, n=8):
    out = []
    for sx, sy, a in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            out.append(
                [round(cx + sx * (w / 2 - rad) + rad * math.cos(t), 3), round(cy + sy * (d / 2 - rad) + rad * math.sin(t), 3)]
            )
    return out


BLACK, INK, GREY, BLUE = "#1c1c1c", "#f2f2f2", "#999d9c", "#5ca2d3"

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(180, "M12", "the top plate; the case below it is narrower"), pub(
    260, "M12", "the top plate; the case below it is shorter"
)
H = photo(69.45, "M5F+M5R", "front and rear elevation, desk to top face; four solved cameras agree", 0.05)
FOOT = photo(3.0, "M5F+M5R", "half brightness of the edge between foot and case", 0.1)
T = photo(1.47, "M5F+M5R", "the plate edge, z 67.98 to 69.45; probably 1.5 mm sheet", 0.05)
CX0, CX1, CY0, CY1, CZ1 = (
    f(4.0, "case side", 0.05),
    f(175.94, "case side", 0.05),
    v(7.39, "AB1+BA", "rear wall, fitted together with the cameras", 0.05),
    v(252.47, "AB2+PP+FR", "front wall, fitted together with the cameras", 0.05),
    f(67.98, "under side of the plate", 0.05),
)
CW, CD, CH = CX1 - CX0, CY1 - CY0, CZ1 - FOOT
P.identity = dict(
    brand="Reloop",
    model="RMX-10 BT",
    maker="Reloop (Global Distribution GmbH)",
    category="mixer",
    mixer_channels=2,
    year_released=pub(2019, "NEWS", "release news of 6 November 2019"),
    status="not checked",
    naming='Show as "in the style of a compact 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=v(3.7, "M4+TP", "cut on the diagonal at all four corners of both pictures: 3.6 to 3.8", 0.2),
    published=dict(
        width_mm=pub(180, "M12"),
        depth_mm=pub(260, "M12"),
        height_mm=pub(70, "M12", "desk to top face with the feet, without the knobs"),
        weight_kg=pub(1.72, "M12"),
    ),
    measured=dict(
        front_wall_y_mm=CY1,
        rear_wall_y_mm=CY0,
        case_x0_mm=CX0,
        case_x1_mm=CX1,
        case_bottom_above_desk_mm=FOOT,
        plate_underside_above_desk_mm=CZ1,
        plate_overhang_side_mm=CX0,
        plate_overhang_rear_mm=CY0,
        plate_overhang_front_mm=D - CY1,
        height_over_knobs_mm=photo(90.59, "M5F", "desk to the crown of a knob", 0.1),
        ground_posts_beyond_rear_edge_mm=v(3.7, "BA+AB1", "end of the knurled nut", 0.15),
    ),
    feet=dict(count=4, dia_mm=15.0, note="two across; how far from the front and rear wall is not visible in any picture"),
    engine=dict(
        body_color=BLACK,
        face_color=BLACK,
        top_color=BLACK,
        legend_color=INK,
        legend_dim_color=GREY,
        top_roughness=0.45,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel or aluminium sheet, 1.5 mm (the maker says full-metal case)",
        finish="fine matt black powder coat, printed",
        color=BLACK,
        src="TP",
    ),
    dict(
        part="case",
        material="sheet metal, about 1 mm",
        finish="satin black powder coat; takes a broad soft highlight on the side walls",
        color="#1e1e1e",
        src="AB2",
    ),
    dict(part="knobs and fader caps", material="black plastic, satin", color="#161616", src="PP"),
    dict(part="sockets and earth posts", material="nickel-plated brass", color="#c9c9c7", src="BA"),
]
P.specs = dict(
    power="100-240 V AC, 50/60 Hz, mains cable with a figure-8 plug, power supply inside",
    power_consumption="4.5 W on the product page, 3.5 W in the manual, 29 W printed on the rear",
    weight_kg=1.72,
    crossfader="45 mm, replaceable, crossfader curve fixed",
    bluetooth="for one player, replaces the line input of a channel (selector to BT)",
    sizes_published="180 x 260 x 70 mm: plate width x plate depth x desk to top face (feet included, knobs not)",
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="REC out, RCA pair", count=1),
    dict(panel="rear", what="CH-1 and CH-2 CD in, RCA pair each", count=2),
    dict(panel="rear", what="CH-1 and CH-2 PHONO in, RCA pair each", count=2),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="mains inlet, figure-8 (IEC C8)", count=1),
    dict(panel="rear", what="POWER rocker", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
    dict(panel="front", what="MIC, 6.35 mm jack", count=1),
]
P.check("plate depth, from the width scale of the manual top view", 260.01, 260, "M12")
P.check("plate depth, from the width scale of the maker render from above", 260.03, 260, "M12")
P.check("height, desk to top face", H, 70, "M12")
P.check("knob height over the panel (the page gives 21.5 for the knobs)", 21.14, 21.5, "PAGE", 2)
P.check("crossfader scale, first to last line, against the 45 mm crossfader", 44.99, 45, "M12")
P.check("power switch frame, long side, against the usual 15 x 21 rocker", 21.2, 21, "std:rocker_13x19", 1.5)
P.check(
    "RCA sockets, upper to lower row, against the usual 14.0 block", 13.99, 14, "std:rca_jack_pcb_2x2_switchcraft_pjras2x2s01"
)
P.check("height scale of the front elevation against the solved cameras", 1.0009, 1, "AB2+PP+FR")
P.check("height scale of the rear elevation against the solved cameras", 0.9995, 1, "AB1+BA")

# ---- case ----------------------------------------------------------------------------------------------------------------
cw, cd, ch, cyc = float(CW), float(CD), float(CH), (float(CY0) + float(CY1)) / 2
yy = lambda y: round(y - cyc, 3)
zz = lambda z: round(z - float(FOOT), 3)
xx = lambda x: round(x - 90 + 0.03, 3)
VENTS = [round(108.0 + 8 * i, 2) for i in range(15)]
CASE = [
    dict(inset=[[0.95, 0], [0.28, 0.28], [0, 0.95], [0, ch]], w=cw, d=cd, r=1.2, colour="#1e1e1e"),
    dict(box=[cw - 2, cd - 2, 80], r=0.3, at=[0, 0, 1.0], cut=True),
]
CASE += [dict(box=[cw + 10, b - a, 80], at=[0, (yy(a) + yy(b)) / 2, 1.4], cut=True) for a, b in ((19.4, 24.9), (234.6, 240.3))]
CASE += [dict(box=[cw + 10, 2.0, 23.6], r=0.15, at=[0, yy(y), zz(26.4)], cut=True) for y in VENTS]
for a, b in ((24.9, 19.4), (234.6, 240.3)):  # the floor edge runs back at a slant under each gap, 1.7 mm deep at the wall flange
    for sx in (-1, 1):
        CASE += [
            dict(
                xy=[[sx * (cw / 2 + 1), yy(a)], [sx * cw / 2, yy(a)], [sx * (cw / 2 - 1.7), yy(b)], [sx * (cw / 2 + 1), yy(b)]][
                    :: (1 if sx * (b - a) > 0 else -1)
                ],
                h=3,
                at=[0, 0, -1],
                cut=True,
            )
        ]
CASE += [dict(box=[2.0, 2.2, 1.3], at=[sx * cw / 2, sy * cd / 2, 0], cut=True) for sx in (-1, 1) for sy in (-1, 1)]
CASE += [
    dict(box=[20.86, 13.41, 6], r=6.7, axis=[0, -1, 0], at=[xx(154.97), yy(10.4), zz(23.02)], cut=True),
    dict(box=[19.2, 13.0, 6], axis=[0, -1, 0], at=[xx(154.93), yy(10.4), zz(42.9)], cut=True),
]
CASE += [
    dict(cyl=[9.0, 6], axis=[0, -1, 0], at=[xx(x), yy(10.4), zz(z)], cut=True)
    for x in (126.95, 112.95, 91.95, 77.95, 46.95, 32.95)
    for z in (34.46, 20.47)
]
CASE += [dict(cyl=[11, 6], axis=[0, 1, 0], at=[xx(x), yy(249.4), zz(28.06)], cut=True) for x in (30, 150)]
CASE += [
    dict(box=[3.2, 1.0, 62], at=[sx * (cw / 2 - 1.7), yy(y), 1.0], colour="#1a1a1a") for sx in (-1, 1) for y in (25.45, 234.05)
]
P.part(
    "case",
    "Case, folded from sheet metal: floor, four walls",
    "chassis",
    dict(w=CW, d=CD, h=CH),
    dims=dict(
        sheet=v(1.0, "AB2+PP", "edge of the sheet at the side gaps", 0.2),
        corner_bend_r=v(1.2, "AB2+PP", "vertical corners", 0.3),
        floor_bend_r=f(0.95, "lower corners seen from the front", 0.15),
        rear_flange_y1=v(19.4, "AB1", "end of the rear wall round the corner", 0.15),
        rear_gap_y1=v(24.9, "AB1", "start of the side panel", 0.15),
        front_gap_y0=v(234.6, "AB2+PP", "end of the side panel", 0.15),
        front_flange_y0=v(240.3, "AB2+PP", "end of the front wall round the corner", 0.15),
        side_panel_fold_depth=v(
            2.4, "AB2+PP+AB1", "the panel ends turn inward at least this far: seen from the end they close the gap", 0.8
        ),
        floor_cut_back=v(1.7, "AB2+PP", "slant of the lower edge under the gap", 0.5),
        vent_w=v(2.0, "AB1+AB2+PP", "width of a slot", 0.2),
        vent_pitch=v(8.0, "AB1+AB2+PP", "15 slots", 0.03),
        vent_first_y=v(108.0, "AB1+AB2+PP", "middle of the first slot", 0.15),
        vent_z0=v(26.4, "AB1+AB2+PP", "lower end", 0.2),
        vent_z1=v(50.0, "AB1+AB2+PP", "upper end", 0.2),
        corner_notch_w=f(1.0, "lower corners of the front and rear wall", 0.1),
        corner_notch_h=f(1.3, "lower corners of the front and rear wall", 0.1),
        inlet_cutout_w=r(20.86, "dark gap round the mains inlet"),
        inlet_cutout_h=r(13.41, "dark gap round the mains inlet"),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        c="photo",
        src="M5F+M5R+AB1+AB2+PP",
        tol=0.2,
        base="under side of the case, 3.0 mm above the desk; x and y from the middle of the case",
    ),
    look=dict(type="chassis"),
    material="sheet metal, about 1 mm",
    colour="#1e1e1e",
    finish="satin black powder coat",
    detail=[
        "The front and rear wall turn round the corner and end 12 mm along the side; then an open gap of 5.5 to 5.7 mm, then the side panel. Looking into the gap past the front or rear wall you see the turned-in end of the side panel, a grey face hardly darker than the panel; looking the other way it is dark.",
        "15 upright vent slots in the rear two thirds of each side, both sides the same.",
        "The front and rear wall stand 7.5 and 7.4 mm back from the edge of the plate, the sides 4.0 mm.",
        "Lower corners of the front and rear wall are cut out 1.0 x 1.3 mm for the fold.",
    ],
    refs=[
        ("AB2", "right side: slots, gaps and screws"),
        ("PP", "left side and front wall"),
        ("AB1", "rear wall and left side"),
        ("M5F", "front elevation"),
        ("M5R", "rear elevation"),
    ],
    build=[
        "Folded sheet box, open at the top, wall 1 mm, folds with the radii given.",
        "Cut the two side gaps over the whole height above the floor fold; turn the ends of the side panel inward.",
        "Cut 15 slots 2.0 x 23.6 mm in each side.",
        "Cut the holes for sockets, switch and inlet; only the inlet hole can be seen (0.4 mm dark gap).",
    ],
    unknown=[
        "under side: screws, label, vents (no picture)",
        "whether the walls are welded or folded from one sheet",
        "how the plate is held apart from the ten side screws",
    ],
)

COVER_HOLES = "every hole is listed with the piece that stands in it (opening_* in dims) or as the slot of a fader"
P.part(
    "top_cover",
    "Top cover plate",
    "plate",
    dict(w=W, d=D, h=T),
    dims=dict(
        overhang_side=CX0,
        overhang_rear=CY0,
        overhang_front=D - CY1,
        opening_edge_break=m(
            0.17,
            "fine line round every opening, 1.5 to 2 px wide: bright where the edge faces right, rear or front, dark where it faces left",
            0.05,
        ),
        outer_edge_break=f(0.1, "one brighter row along the upper edge", 0.06),
    ),
    look=dict(type="plate"),
    material="sheet metal, 1.5 mm",
    colour=BLACK,
    finish="fine matt black powder coat with white, grey and blue print",
    detail=[
        "Flat sheet, corner radius 3.7, all edges broken by 0.1 to 0.2 mm: every opening is drawn by a fine bright or dark line.",
        COVER_HOLES,
        "Six flush cross-head screws, two of them on the lines beside the EQ.",
    ],
    refs=[
        ("M4", "straight from above"),
        ("TP", "straight from above, 1800 px"),
        ("AB2", "plate edge at the front right"),
        ("VIDEO", "real plate with print"),
    ],
    build=[
        "Flat plate 180 x 260 x 1.5, corners 3.7.",
        "Cut the openings and slots; the sizes are between the walls. Break every edge by 0.17.",
        "Print the artwork (P.print entries of the dossier).",
    ],
)
XP = photo(118.2, "M4", "outer side of its broken edge, x 30.92 to 149.12"), photo(
    30.08, "M4", "outer side of its broken edge, y 214.94 to 245.02"
)
P.part(
    "crossfader_plate",
    "Crossfader plate",
    "panel",
    dict(w=XP[0], d=XP[1], h=est(1.5, "same sheet as the cover; only the flush top face is visible", 0.5)),
    dims=dict(
        corner_r=v(1.7, "AB2+PP", "corner of the dark gap", 0.4),
        gap=m(
            0.42,
            "left and right .35, front and rear .46; from above the floor of the gap is almost as light as the plate, at an angle it is a dark line",
            0.12,
        ),
        edge_break=m(
            0.17, "thin line along the edge: bright where the edge faces right, rear or front, dark where it faces left", 0.05
        ),
        opening_w=m(118.89, "between the walls, x 30.53 to 149.42"),
        opening_d=m(31.0, "between the walls, y 214.50 to 245.50"),
        opening_corner_r=v(2.1, "AB2+PP", "corner of the dark gap", 0.4),
        slot_w=m(3.06, "between the walls, y 228.47 to 231.53; the broken edge makes it 3.4 at the surface", 0.1),
        slot_len=m(51.97, "between the walls, x 64.02 to 115.99"),
        slot_y=m(230.0, "middle of the slot"),
        screw_hole_dia=m(6.45, "ring round the screw"),
        screw_spacing=m(105.0, "x 37.5 and 142.5"),
        below_top_face=v(0.0, "AB2+PP+AB1", "flush with the cover on all three pictures", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, 118.2, 30.08, 1.7),
                h=1.5,
                round=0.17,
                colour="#1e1e1e",
                holes=[rrect(-0.02, -0.02, 51.97, 3.06, 1.52), circ(-52.52, -0.02, 6.45), circ(52.48, -0.02, 6.45)],
            )
        ],
        c="photo",
        src="M4",
        tol=0.1,
        base="under side of the plate",
    ),
    look=dict(type="plate"),
    material="sheet metal",
    colour="#1e1e1e",
    finish="as the cover, a trace lighter",
    detail=[
        "Lies flush in its opening with a narrow gap all round, 0.35 mm at the ends and 0.46 mm at the long sides; both edges of the gap are broken, which draws two fine lines.",
        "Slot with round ends for the crossfader stem.",
        "At the left and right gap two short darker slits (y 218.1 to 219.8 and 241.1 to 242.9): probably the lugs that hold it.",
    ],
    refs=[("M4", "straight from above"), ("AB2", "corners and gap"), ("PP", "gap and screws"), ("TP", "straight from above")],
    build=[
        "Plate with rounded corners, slot and two countersunk holes, all edges broken by 0.17.",
        "Set it flush in the opening of the cover.",
    ],
    mount="two flush screws; take them out to change the crossfader (page: replaceable)",
    unknown=["what lies under it"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=f(15.0, "front elevation", 0.1), h=FOOT),
    profile=dict(
        kind="revolve", rz=[[0, 0], [7.3, 0], [7.5, 0.2], [7.5, 3.0], [0, 3.0]], base="desk", c="photo", src="M5F", tol=0.1
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#111111",
    finish="matt",
    detail=["Plain straight disc in both elevations."],
    refs=[
        ("M5F", "two front feet"),
        ("M5R", "two rear feet"),
        ("FR", "front feet at an angle"),
        ("BA", "foot shadow at the rear"),
    ],
    build=["Disc 15.0 x 3.0 with a small edge radius."],
    unknown=["screwed or glued", "exact place along the depth"],
)


def four(q):
    return [[round(c * x - s * y, 3), round(s * x + c * y, 3)] for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)) for x, y in q]


def cross(w, a, top, deep, k=0.32):  # plain cross with small radii in the inner corners and at the tips
    r, h = w / 2, a / 2
    q = [[r, -h + 0.12], [r, h - 0.12], [r - 0.12, h], [h + k, h], [h + 0.3 * k, h + 0.3 * k]]
    return [dict(xy=four(q), h=9, at=[0, 0, top - deep], cut=True)]


def star(top, deep):  # Phillips recess with hollow flanks and a smaller floor, in four steps
    rim, floor = [[1.725, -0.52], [1.725, 0.52], [1.35, 0.62], [1.10, 0.75], [0.93, 0.93], [0.75, 1.10], [0.62, 1.35]], [
        [1.24, -0.04],
        [1.24, 0.04],
        [0.90, 0.16],
        [0.66, 0.30],
        [0.48, 0.48],
        [0.30, 0.66],
        [0.16, 0.90],
    ]
    return [
        dict(
            xy=four([[p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t] for p, q in zip(rim, floor)]),
            h=9,
            at=[0, 0, round(top - 0.3 - (deep - 0.3) * t, 3)],
            cut=True,
        )
        for t in (0, 0.33, 0.67, 1)
    ]


SC = "#232323"
P.part(
    "screw_top",
    "Flush screw of the cover",
    "screw",
    dict(dia=m(5.45, "head", 0.06), h=est(1.6, "usual M3 countersunk head", 0.3)),
    dims=dict(
        opening_dia=m(5.9, "dark ring round the head", 0.06),
        cross_w=m(3.96, "tip to tip", 0.1),
        cross_arm=m(1.1, "width of an arm", 0.1),
        cross_depth=est(1.3, "usual depth in an M3 head", 0.4),
        below_top_face=v(0.0, "AB2+PP", "flush", 0.15),
    ),
    standard="screw_countersunk_phillips_iso7046",
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.6], [1.5, -1.6], [2.6, -0.25], [2.725, -0.1], [2.725, 0], [0, 0]], colour=SC, metal=True)]
        + cross(3.96, 1.1, 0, 1.3),
        base="top face",
        c="photo",
        src="M4",
        tol=0.1,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    refs=[("M4", "six screws"), ("AB2", "at an angle"), ("PP", "at an angle")],
    build=["Countersunk head, flush, cross recess."],
)
P.part(
    "screw_crossfader",
    "Flush screw of the crossfader plate",
    "screw",
    dict(dia=m(5.48, "head", 0.06), h=est(1.6, "usual M3 countersunk head", 0.3)),
    dims=dict(
        ring_dia=m(6.45, "hole round the head", 0.06),
        cross_w=m(3.96, "tip to tip", 0.1),
        cross_arm=m(1.1, "width of an arm", 0.1),
        below_plate=v(0.2, "AB2+PP+AB1", "head a trace below the plate", 0.15),
    ),
    standard="screw_countersunk_phillips_iso7046",
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.6], [1.5, -1.6], [2.6, -0.25], [2.74, -0.1], [2.74, 0], [0, 0]], colour=SC, metal=True)]
        + cross(3.96, 1.1, 0, 1.3),
        base="face of the head",
        c="photo",
        src="M4",
        tol=0.1,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    refs=[("M4", "two screws"), ("AB2", "at an angle"), ("AB1", "at a flat angle")],
    build=["Countersunk head in a 6.45 mm hole: a dark ring 0.5 mm wide shows round it."],
)
P.part(
    "screw_side",
    "Raised screw of the case sides",
    "screw",
    dict(dia=v(5.5, "AB2+PP+AB1", "outer rim", 0.15), protrude=f(1.05, "silhouette beside the case, x 2.96 to 4.0", 0.06)),
    dims=dict(
        foot_dia=v(4.1, "AB2+PP", "where it meets the wall", 0.3),
        cross_w=v(3.9, "AB2+PP", "tip to tip", 0.2),
        cross_arm=est(1.1, "as on the top screws", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -1.5], [1.4, -1.5], [2.05, 0], [2.72, 0.85], [2.75, 1.05], [0, 1.05]], colour=SC, metal=True)]
        + cross(3.9, 1.1, 1.05, 1.3),
        base="side wall",
        c="photo",
        src="AB2",
        tol=0.15,
    ),
    look=dict(type="screw"),
    material="steel",
    colour=SC,
    finish="black, satin",
    detail=["A countersunk head that stands in front of the sheet: flat outside, narrower at the wall."],
    refs=[("AB2", "five screws, right side"), ("PP", "left side"), ("M5F", "silhouette at both sides")],
    build=["Countersunk head standing 1.05 mm proud."],
)
P.part(
    "screw_rear",
    "Pan-head screw of the rear wall",
    "screw",
    dict(
        dia=r(6.03, "head", 0.06), protrude=v(1.6, "AB1+BA", "front of the dome; the widest ring lies 0.97 above the wall", 0.3)
    ),
    dims=dict(
        rim_h=v(0.97, "AB1+BA", "widest ring", 0.15),
        cross_w=r(3.45, "tip to tip", 0.1),
        cross_arm=r(1.04, "width of an arm", 0.1),
        recess_floor_dia=r(2.47, "flat middle of the recess", 0.1),
    ),
    standard="screw_pan_phillips_iso7045",
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [2.95, 0], [3.015, 0.5], [3.015, 0.97], [2.8, 1.25], [2.2, 1.48], [1.3, 1.58], [0, 1.6]],
                colour="#2a2a2a",
                metal=True,
            )
        ]
        + star(1.6, 1.2),
        base="rear wall",
        c="photo",
        src="M5R+AB1",
        tol=0.2,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#2a2a2a",
    finish="black, satin",
    refs=[("M5R", "five screws straight on"), ("BA", "close from slightly above"), ("AB1", "at an angle")],
    build=["Pan head with a Phillips recess: hollow flanks between the arms, sloping walls, floor 2.47 tip to tip."],
    detail=["One in the middle of each block of four RCA sockets, one on each side of the mains inlet."],
)

# ---- knobs, faders, keys -------------------------------------------------------------------------------------------------
KN = [
    [6.99, 0.745],
    [6.97, 1.04],
    [6.93, 1.84],
    [6.89, 2.44],
    [6.86, 3.04],
    [6.84, 3.64],
    [6.81, 4.24],
    [6.77, 4.84],
    [6.743, 5.345],
    [6.719, 5.445],
    [6.627, 5.545],
    [6.518, 5.645],
    [6.465, 5.745],
    [6.45, 6.05],
    [6.39, 6.65],
    [6.32, 7.25],
    [6.27, 7.85],
    [6.21, 8.45],
    [6.15, 9.05],
    [6.08, 9.65],
    [6.02, 10.26],
    [5.97, 10.86],
    [5.90, 11.46],
]
TOP = [[4.86, 20.68], [4.36, 20.78], [3.76, 20.88], [3.03, 20.98], [2.17, 21.08], [0, 21.14]]
RIB = [[5.90, 11.46], [5.885, 12.06], [5.885, 19.78], [5.84, 19.98], [5.76, 20.18], [5.61, 20.38], [5.36, 20.58], [5.05, 20.68]]
rib = lambda a: dict(pts=[[4.6, 11.2]] + RIB + [[4.4, 20.5]], d=0.95, turn=a, round=0.3, colour="#161616")
PTR = (
    [[x + 0.06, h] for x, h in KN[10:]]
    + [[x + 0.06, h] for x, h in RIB[1:3]]
    + [[x + 0.04, h + 0.05] for x, h in RIB[3:]]
    + [[x, h + 0.06] for x, h in TOP[1:5]]
    + [[0.8, 21.19]]
)
pointer = dict(pts=[[5.6, 5.5]] + PTR + [[0.8, 20.9], [4.0, 20.6], [5.0, 19.8], [5.4, 12]], d=1.05, turn=-90, colour="#f2f2f2")
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=f(11.8, "grip over the ribs, straight from 12 to 19.8 mm", 0.1),
        skirt_dia=f(13.98, "lower edge", 0.1),
        h=f(21.14, "crown of the top", 0.1),
        top_dia=m(9.72, "domed end face", 0.15),
    ),
    dims=dict(
        underside_above_panel=f(0.745, "gap over the nut", 0.05),
        step_h=f(5.45, "edge between skirt and cone", 0.05),
        step_dia_below=f(13.49, "above the skirt edge", 0.1),
        step_dia_above=f(12.93, "start of the cone", 0.1),
        rib_count=m(7, "seen from above, 45 degree steps; the pointer takes the eighth place", 0),
        rib_w=m(0.95, "from above", 0.1),
        rib_h0=f(12.0, "ribs start here", 0.3),
        pointer_w=m(1.05, "white line", 0.05),
        pointer_from_centre=m(0.8, "inner end", 0.15),
        pointer_down_to=f(5.43, "ends on the step", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0.745]] + KN + [[5.0, 20.2]] + TOP, colour="#161616")]
        + [rib(a) for a in (0, 45, 90, 135, 180, 225, 315)]
        + [pointer],
        rz_note="turned outline of the body; the ribs stand 0 mm out at 11.5 and 0.9 mm at the top",
        c="photo",
        src="M5F",
        tol=0.1,
        base="top face",
    ),
    look=dict(type="knob", style="knob_pointer ribbed", cap_color="#161616", body_color="#141414", ribs=8),
    material="black plastic",
    colour="#161616",
    finish="satin, a little soft; end face slightly domed",
    detail=[
        "Wide plain skirt up to 5.45 mm, a step, then a slim cone; seven soft ribs run along the upper half.",
        "White pointer line over the end face, down the side to the step.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(300, "the end marks stand at about 145 degrees on both sides, the usual potentiometer turns 300", 10),
    ),
    mount="push fit on the potentiometer shaft",
    refs=[
        ("M5F", "side view, four knobs across"),
        ("M4", "from above: ribs and pointer"),
        ("AB2", "at an angle"),
        ("PP", "at an angle"),
        ("VIDEO", "real knobs"),
    ],
    build=[
        "Turn the outline.",
        "Add seven soft ribs 0.95 mm wide at 45 degree steps.",
        "Add the white pointer as an inlaid line.",
        "Set it 0.75 mm above the panel.",
    ],
)
P.part(
    "pot_nut",
    "Nut under a knob",
    "other",
    dict(dia=f(9.0, "bright strip between knob and panel", 0.15), h=f(0.745, "fills the gap", 0.05)),
    dims=dict(opening_dia=est(7.2, "hole for the usual M7 bushing; hidden", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[9.0, 0.73], bevel=0.1, colour="#c4c4c2", metal=True)],
        base="top face",
        c="photo",
        src="M5F",
        tol=0.1,
    ),
    look=dict(type="nut"),
    material="nickel-plated steel",
    colour="#c4c4c2",
    finish="bright metal",
    refs=[
        ("M5F", "bright strip under each knob"),
        ("M5R", "the same from behind"),
        ("FR", "bright rim under the front knobs"),
        ("BA", "bright rim under the rear knobs"),
    ],
    build=["Flat ring or nut; only its edge shows."],
    unknown=["round washer or hexagon nut"],
)

CAPW = [
    [9.98, 0],
    [9.92, 2.106],
    [9.86, 3.306],
    [9.79, 5.716],
    [9.69, 8.116],
    [9.62, 10.526],
    [9.53, 12.926],
    [9.49, 14.136],
    [9.40, 14.65],
    [9.15, 15.02],
    [8.90, 15.22],
    [8.62, 15.336],
    [8.3, 15.336],
    [5.9, 15.151],
    [3.5, 15.016],
    [0, 14.951],
]
CAPN = [
    [4.91, 0],
    [4.70, 0.905],
    [4.49, 1.705],
    [4.32, 2.505],
    [4.15, 3.305],
    [3.97, 4.105],
    [3.85, 4.915],
    [3.71, 5.715],
    [3.60, 6.515],
    [3.50, 7.315],
    [3.38, 8.115],
    [3.33, 8.915],
    [3.25, 9.725],
    [3.21, 10.525],
    [3.17, 11.325],
    [3.13, 12.125],
    [3.12, 13.725],
    [3.10, 14.535],
    [2.90, 14.95],
    [2.60, 15.2],
    [2.26, 15.345],
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=f(19.96, "lower edge, long side", 0.1),
            d=f(9.82, "lower edge, narrow side, read on the crossfader", 0.1),
            h=f(17.07, "top of a channel cap over the panel; the crossfader cap ends at 16.38", 0.1),
            color="#141414",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        cap_height=f(15.345, "the cap alone", 0.08),
        channel_underside_above_panel=f(1.734, "gap below the cap", 0.06),
        crossfader_underside_above_panel=f(1.035, "gap below the cap", 0.06),
        waist_d=f(6.2, "narrow side near the top", 0.1),
        top_dish=f(0.385, "the top is hollow along its length", 0.05),
        top_corner_r=f(1.0, "ends of the top, from the side", 0.2),
        line_w=f(0.99, "white line", 0.05),
        edge_r=v(0.9, "M4+AB2+PP", "upright edges and top edges, seen from above and at an angle", 0.25),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=mirror(CAPW), d=12, within=dict(pts=mirror(CAPN), d=30, turn=90), round=0.8, colour="#141414"),
            dict(
                pts=mirror([[x + 0.05, z if z == 0 else z + 0.05] for x, z in CAPW])
                + [[7.8, 14.7], [9.0, 13.6], [9.2, 0], [-9.2, 0], [-9.0, 13.6], [-7.8, 14.7]][:0],
                d=0.99,
                colour="#f2f2f2",
            ),
        ],
        base="lower edge of the cap",
        c="photo",
        src="M5F",
        tol=0.1,
    ),
    material="black plastic",
    colour="#141414",
    finish="satin",
    detail=[
        "The two long sides sweep in from 9.8 to 6.3 mm, so a finger finds the hollow; the short ends lean in only 0.5 mm.",
        "White line 1 mm wide along the top and down both short ends.",
        "The same cap on both channel faders and, turned 90 degrees, on the crossfader.",
    ],
    motion=dict(kind="slide", travel_mm=pub(45, "M12", "published for the crossfader; the channel scales are 44.0 mm long")),
    refs=[
        ("M5F", "long side (channels) and narrow side (crossfader)"),
        ("M4", "from above"),
        ("AB2", "three caps at an angle"),
        ("PP", "three caps at an angle"),
    ],
    build=["Body that both outlines share (long side and narrow side).", "White line as a 0.99 mm inlay.", "Stem below it."],
)
P.part(
    "fader_stem",
    "Fader stem",
    "lever",
    dict(
        w=f(1.19, "blade seen from its edge", 0.08),
        d=f(3.97, "blade seen flat, under the crossfader cap", 0.08),
        h=est(5.6, "only the part between panel and cap shows", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[1.19, 3.97, 5.6], colour="#8d8d8b", metal=True)],
        base="4 mm below the cap edge",
        c="photo",
        src="M5F",
        tol=0.1,
    ),
    look=dict(type="lever"),
    material="steel",
    colour="#8d8d8b",
    finish="bare metal",
    refs=[
        ("M5F", "blade under the three caps"),
        ("M5R", "the same from behind"),
        ("AB1", "blade between the panel and the cap of channel 1"),
        ("AB2", "light patch in the slot under the cap of channel 1"),
    ],
    build=["Flat blade through the slot into the cap."],
)
P.part(
    "fader_body",
    "Channel fader under its slot",
    "fader_slot",
    dict(w=est(12, "hidden under the plate", 4), d=est(62, "hidden under the plate", 6), h=est(1, "hidden thickness", 0.5)),
    dims=dict(
        floor_below_top_face=v(2.0, "AB2", "far end wall of the slot", 0.4),
        opening_w=m(
            2.97, "slot in the cover between the walls, x 49.50 to 52.47; the broken edge makes it 3.27 at the surface", 0.08
        ),
        opening_d=m(52.0, "slot in the cover between the walls, y 150.00 to 202.00", 0.06),
        opening_corner_r=m(1.48, "round ends", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[12, 62, 1], at=[0, 0, -3.0], colour="#1b1b1b"), dict(box=[1.6, 58, 3], at=[0, 0, -3.5], cut=True)][:1],
        base="top face",
        c="photo",
        src="AB2",
        tol=0.4,
    ),
    look=dict(type="fader"),
    material="black plastic or felt strip (est)",
    colour="#1b1b1b",
    finish="matt; a dark grey floor shows through the slot",
    refs=[("M4", "slot with round ends"), ("PP", "slot at an angle"), ("AB2", "floor and end wall of the slot")],
    build=[
        "Cut the slot 2.97 x 52.0 with round ends and break its edge by 0.15.",
        "Close it with a dark grey floor 2.0 mm below the top face.",
    ],
    unknown=["maker and size of the fader"],
)

LAB = m(7.57, "dark print on the key", 0.06)
P.part(
    "key_pairing",
    "Lit Bluetooth pairing key",
    "button",
    dict(
        w=f(8.49, "side view", 0.08),
        d=v(8.5, "AB2+PP+AB1", "outline laid over three pictures", 0.15),
        h=v(2.02, "M5F+AB2+PP+AB1", "side view, checked on three pictures", 0.06),
        corner_r=v(1.5, "M4+AB2", "corner of the upper edge", 0.15),
    ),
    dims=dict(
        opening_w=m(9.19, "x 26.40 to 35.59", 0.1),
        opening_d=m(9.28, "y 36.80 to 46.08", 0.1),
        opening_corner_r=m(1.9, "outer edge of the light", 0.2),
        top_edge_r=f(0.5, "side view", 0.1),
        label_w=LAB,
        label_d=m(7.63, "dark print on the key", 0.06),
        label_corner_r=m(1.4, "dark print on the key", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, -1.5], [0, 1.55], [0.07, 1.78], [0.2, 1.94], [0.44, 2.02]],
                w=8.49,
                d=8.5,
                r=1.5,
                colour="#9ad6ec",
                glow=0.55,
            ),
            dict(box=[7.57, 7.58, 0.012], r=1.4, at=[0, 0, 2.02], colour="#2a2a2a"),
        ],
        base="top face",
        c="photo",
        src="M5F+M4",
        tol=0.1,
    ),
    look=dict(type="button", style="framed", cap_color="#2a2a2a", hole=dict(w=9.19, d=9.28)),
    light=dict(
        colour="#8fd0ea", where="the clear body glows at its edge and sides; the letters PAIRING are clear in the dark print"
    ),
    material="clear plastic with a dark printed top",
    colour="#9ad6ec sides, #2a2a2a top",
    finish="satin sides, matt print",
    detail=[
        "Steady light when a player is connected, blinks while it looks for one, off after 30 minutes without (manual).",
        "On the maker renders the light is pale blue; on the real photo it is a deeper blue.",
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
    refs=[("M4", "from above"), ("AB2", "lit side of the key"), ("PP", "lit side of the key"), ("VIDEO", "real light")],
    build=["Rounded box, light material, edge radius 0.5.", "Dark print 7.6 x 7.6 mm on the top with the word left open."],
)

HALF = [
    [3.6, 7.2],
    [3.38, 7.43],
    [3.07, 7.83],
    [2.61, 8.24],
    [2.10, 8.84],
    [1.73, 9.44],
    [1.34, 10.04],
    [1.15, 10.64],
    [1.02, 11.24],
    [0.955, 11.84],
    [0.955, 18.2],
]
P.part(
    "selector_lever",
    "Input selector lever",
    "lever",
    dict(dia=f(6.95, "round foot", 0.1), h=f(18.03, "tip", 0.1)),
    dims=dict(
        blade_w=m(1.91, "thickness of the flat end", 0.06),
        blade_d=m(5.78, "width of the flat end, y 17.74 to 23.52", 0.15),
        round_up_to=f(7.43, "end of the round part", 0.1),
        round_dia_top=f(6.77, "at 7.43 mm", 0.1),
        blade_from=f(11.84, "the hollows end here", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -1.3],
                    [3.5, -1.3],
                    [3.475, 0],
                    [3.385, 7.43],
                    [3.12, 12.5],
                    [2.96, 15.8],
                    [2.88, 16.7],
                    [2.6, 17.35],
                    [1.9, 17.8],
                    [1.0, 18.0],
                    [0, 18.03],
                ],
                within=dict(pts=mirror([[3.6, -2]] + HALF), d=10),
                round=0.12,
                colour="#a3a3a5",
                metal=True,
            )
        ],
        base="top face",
        c="photo",
        src="M5F+M4",
        tol=0.12,
    ),
    look=dict(type="switch", style="lever_3way", positions=3, body_color="#a3a3a5"),
    material="metal, nickel or chrome plated",
    colour="#a3a3a5",
    finish="polished; mirrors the dark room (reads #101010 to #444444 from above) and shines white in the hollows",
    detail=["Round stub that is hollowed on the left and right into a flat paddle.", "The tip is slightly round from the side."],
    motion=dict(
        kind="tilt left and right",
        positions=["PHONO", "CD", "BT"],
        throw_deg=est(15, "the pictures only show the middle position", 6),
    ),
    refs=[("M4", "from above"), ("M5F", "front view: hollows and blade"), ("AB1", "from behind"), ("AB2", "at an angle")],
    build=["Turn the stub.", "Keep only what the front outline also covers.", "Round the edges 0.1."],
    unknown=["tilt angle", "whether the curved floor moves with the lever"],
)
P.part(
    "selector_bed",
    "Curved floor round the selector lever",
    "panel",
    dict(
        w=est(18.6, "a little larger than its opening", 0.6),
        d=est(9.4, "a little larger than its opening", 0.6),
        h=est(1.6, "hidden thickness", 0.6),
    ),
    dims=dict(
        opening_w=m(17.43, "between the walls, x 62.25 to 79.67", 0.06),
        opening_d=m(7.95, "between the walls, y 16.70 to 24.65; 8.3 at the surface over the broken edge", 0.08),
        opening_corner_r=m(3.97, "full round ends", 0.06),
        below_top_face=v(1.3, "AB1+AB2", "far wall of the opening beside the lever", 0.3),
        crescent_w=m(0.9, "dark gap at both ends", 0.1),
        crescent_len=m(2.1, "dark gap at both ends", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(0, 0, 18.6, 9.4, 4.69), h=1.6, at=[0, 0, -2.9], colour="#262626")]
        + [dict(cyl=[2.1, 6], at=[sx * 8.87, 0, -5], cut=True) for sx in (-1, 1)],
        base="top face",
        c="photo",
        src="AB1+M4",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="black plastic (est)",
    colour="#282828",
    finish="satin; the shading shows a shallow curve",
    detail=["A small dark half moon shows at both ends of the opening."],
    refs=[("M4", "from above, with the two half moons"), ("AB1", "far wall and floor of the opening"), ("AB2", "at an angle")],
    build=["Shallow dished plate 1.3 mm below the top face.", "Cut a half moon at both ends."],
    unknown=["exact curve"],
)
P.part(
    "cue_slider",
    "Cue select slide switch",
    "switch",
    dict(
        w=m(3.6, "grip, x 28.08 to 31.68", 0.08),
        d=m(3.95, "y 143.00 to 146.95", 0.08),
        h=v(2.22, "M5F+AB2+PP", "side view, checked on two pictures", 0.1),
    ),
    dims=dict(
        stripe_w=m(0.76, "white line, x 29.52 to 30.28", 0.06),
        stripe_groove=f(0.2, "notch in the side view", 0.08),
        foot_w=m(1.3, "lower step beside the grip, to x 32.98", 0.1),
        foot_h=est(-0.3, "reads level with or just below the panel", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[3.6, 3.95, 3.52], r=0.15, bevel=0.12, at=[0, 0, -1.3], colour="#1f1f1f"),
            dict(box=[0.76, 6, 2], at=[0.02, 0, 2.02], cut=True),
            dict(box=[0.76, 3.93, 0.06], at=[0.02, 0, 2.02], colour="#e2e2e2"),
            dict(box=[1.3, 3.95, 1.0], at=[2.45, 0, -1.3], colour="#1c1c1c"),
        ],
        base="top face",
        c="photo",
        src="M4+M5F",
        tol=0.1,
    ),
    look=dict(type="switch", style="slide_2way", positions=2, body_color="#1f1f1f"),
    material="black plastic",
    colour="#1f1f1f",
    finish="satin, white line across the grip",
    motion=dict(
        kind="slide left and right", positions=["CH1", "CH2"], travel_mm=est(3, "the grip has 3.2 mm of room to the right", 1)
    ),
    refs=[("M4", "from above, stands at CH1"), ("AB2", "at an angle"), ("PP", "at an angle"), ("AB1", "from behind")],
    build=["Block with a white line in a 0.2 mm groove.", "Lower step to its right."],
)
P.part(
    "cue_bed",
    "Floor under the cue switch",
    "panel",
    dict(w=est(9.4, "hidden edge", 1), d=est(6.2, "hidden edge", 1), h=est(1.0, "hidden thickness", 0.5)),
    dims=dict(
        opening_w=m(7.52, "between the walls, x 27.25 to 34.77; 7.9 at the surface over the broken edge", 0.08),
        opening_d=m(4.66, "between the walls, y 142.65 to 147.31", 0.08),
        opening_corner_r=m(0.2, "nearly square", 0.1),
        below_top_face=v(1.3, "AB2", "far wall of the opening", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[9.4, 6.2, 1.0], at=[0, 0, -2.3], colour="#161616")],
        base="top face",
        c="photo",
        src="AB2",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="black plastic",
    colour="#161616",
    finish="satin",
    refs=[("M4", "opening from above"), ("AB2", "floor and far wall"), ("PP", "far wall")],
    build=["Flat dark floor 1.3 mm below the top face."],
)
DOME = [[0, -1.5], [1.45, -1.5], [1.45, 0], [1.40, 0.2], [1.27, 0.38], [1.05, 0.53], [0.75, 0.65], [0.4, 0.73], [0, 0.75]]
for k, c, g, n in (
    ("red", "#ef3f57", "#ff4a60", "red"),
    ("yellow", "#f7ee55", "#fff25a", "yellow"),
    ("green", "#77bf4e", "#7fdc4e", "green"),
):
    P.part(
        f"led_{k}",
        f"Level LED, {n}",
        "led",
        dict(dia=v(2.9, "M4+AB2+PP+AB1", "lens", 0.1), h=v(0.75, "M5F+AB2+PP+AB1", "crown over the panel", 0.1)),
        dims=dict(
            opening_dia=m(3.5, "lit hole round the lens", 0.08), lens_curve_r=v(1.78, "AB2+PP", "from width and height", 0.2)
        ),
        profile=dict(
            kind="solids", solids=[dict(rz=DOME, colour=c, glow=0.7)], base="top face", c="photo", src="M4+M5F", tol=0.1
        ),
        look=dict(type="led", cap_color=c),
        standard="led_3mm",
        light=dict(colour=g, where="whole lens; the rim of the hole takes the colour"),
        material="clear coloured plastic",
        colour=c,
        finish="glossy dome",
        refs=[("M4", "twelve LEDs in two columns"), ("TP", "colours"), ("AB2", "domes at an angle"), ("PP", "domes at an angle")],
        build=["Round 3 mm LED, only its crown stands out of a 3.5 mm hole."],
    )

# ---- sockets and rear parts (heights count from the wall) --------------------------------------------------------------------
HEX = [
    [
        round(15.25 / math.sqrt(3) * math.cos(math.radians(60 * i)), 3),
        round(15.25 / math.sqrt(3) * math.sin(math.radians(60 * i)), 3),
    ]
    for i in range(6)
]
JB = "#1d1d1d"
P.part(
    "jack_635",
    "6.35 mm jack socket, front",
    "socket",
    dict(dia=f(17.85, "round flange", 0.06), protrude=v(7.0, "AB2+PP+FR", "front end of the bush", 0.1)),
    dims=dict(
        flange_h=v(1.0, "AB2+PP+FR", "round flange", 0.1),
        nut_across_flats=f(15.25, "flats lie at the top and bottom", 0.06),
        nut_front=v(3.4, "AB2+PP+FR", "front face of the nut", 0.1),
        bush_dia=f(10.7, "round nose", 0.1),
        nose_edge_dia=f(9.9, "front face inside the edge radius", 0.1),
        hole_dia=f(6.2, "opening", 0.1),
    ),
    standard="jack_6_35_thread_rean_nrj6hf",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [8.925, 0], [8.925, 0.9], [8.8, 1.0], [0, 1.0]], colour=JB),
            dict(xy=HEX, h=2.4, at=[0, 0, 1.0], round=0.18, colour=JB),
            dict(
                rz=[
                    [0, 3.4],
                    [5.35, 3.4],
                    [5.35, 3.6],
                    [5.2, 3.65],
                    [5.2, 3.8],
                    [5.35, 3.9],
                    [5.35, 6.5],
                    [5.2, 6.75],
                    [4.95, 7.0],
                    [3.45, 7.0],
                    [3.1, 6.7],
                    [3.1, 6.0],
                    [0, 6.0],
                ],
                colour="#212121",
            ),
            dict(cyl=[6.2, 30], at=[0, 0, -18], cut=True),
        ],
        base="front wall",
        c="photo",
        src="M5F+AB2+PP",
        tol=0.1,
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    material="black plastic",
    colour=JB,
    finish="glossy: it mirrors the icon above it",
    detail=[
        "Round flange, hexagon nut with flats at the top and bottom, round nose with a soft edge.",
        "All black: no metal ring shows in the pictures.",
    ],
    refs=[("M5F", "straight on"), ("FR", "from slightly above"), ("AB2", "at an angle"), ("PP", "at an angle")],
    build=["Flange 17.85 x 1.0, hexagon 15.25 across flats up to 3.4, nose 10.7 dia up to 7.0.", "Hole 6.2 mm, dark inside."],
    unknown=["contacts inside the hole"],
)
RC = [[5.475, 0], [5.475, 0.6], [5.3, 0.95], [4.15, 0.95], [4.15, 5.5], [4.05, 6.0], [3.83, 6.28], [3.3, 6.55], [2.72, 6.63]]
for k, c, n in (("white", "#ececea", "white, left"), ("red", "#c8202c", "red, right")):
    P.part(
        f"rca_{k}",
        f"RCA socket, {n}",
        "socket",
        dict(dia=r(10.95, "flange", 0.06), protrude=v(6.63, "AB1+BA", "front rim; twelve sockets fitted together", 0.1)),
        dims=dict(
            barrel_dia=v(8.3, "M5R+AB1", "barrel", 0.1),
            flange_h=v(0.95, "AB1+BA", "flange with a bevelled edge", 0.15),
            insert_dia=r(5.44, "coloured ring", 0.1),
            insert_dish=v(1.0, "AB1+BA", "the ring falls toward the hole", 0.4),
            hole_dia=v(3.5, "AB1+BA+M5R", "pin hole, lined with a bright contact sleeve", 0.2),
        ),
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, 0]] + RC + [[2.72, 2.0], [0, 2.0]], colour="#c9c9c7", metal=True),
                dict(rz=[[1.75, 1.0], [2.72, 1.0], [2.72, 6.63], [1.75, 5.6], [1.75, 1.0]], colour=c),
                dict(rz=[[1.5, 1.2], [1.75, 1.2], [1.75, 5.2], [1.5, 5.1], [1.5, 1.2]], colour="#d4d4d2", metal=True),
                dict(cyl=[3.4, 0.6], at=[0, 0, 1.0], colour="#0c0c0c"),
            ],
            base="rear wall",
            c="photo",
            src="M5R+AB1+BA",
            tol=0.12,
        ),
        look=dict(type="socket", style=f"rca_{k}"),
        material="nickel-plated brass with a plastic insert",
        colour=f"{c} insert, #c9c9c7 metal",
        finish="bright metal, satin plastic",
        refs=[("M5R", "straight on"), ("BA", "from slightly above"), ("AB1", "at an angle: length of the barrel")],
        build=[
            "Turn flange and barrel, round the front rim.",
            "Coloured insert, dished, with a pin hole.",
            "Bright contact sleeve inside the hole, dark at its bottom.",
        ],
    )
TEETH = [
    [
        round((3.975 if i % 4 in (1, 2) else 3.725) * math.cos(math.radians(3.75 * i)), 3),
        round((3.975 if i % 4 in (1, 2) else 3.725) * math.sin(math.radians(3.75 * i)), 3),
    ]
    for i in range(96)
]
P.part(
    "gnd_post",
    "Earth post with knurled nut",
    "terminal",
    dict(dia=r(8.3, "smooth collar", 0.15), protrude=v(11.1, "BA+AB1", "front face of the nut", 0.15)),
    dims=dict(
        knurl_dia=r(7.95, "over the teeth", 0.1),
        teeth=v(24, "M5R+BA", "counted on both posts in both pictures", 0),
        knurl_from=v(6.6, "AB1+BA", "start of the teeth", 0.15),
        collar_from=v(5.3, "AB1+BA", "start of the collar", 0.15),
        washer_from=v(4.3, "AB1+BA", "thin washer", 0.15),
        washer_dia=v(8.2, "AB1+BA", "thin washer", 0.2),
        neck_dia=v(4.4, "AB1", "thread between wall and washer", 0.5),
        front_hole_dia=v(3.1, "BA+AB1", "dark ring round the stud", 0.2),
    ),
    standard="ground_terminal_knurled_din464_m4",
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [3.4, 0], [3.4, 0.5], [2.2, 0.6]]
                + [[2.2 if i % 2 else 2.0, round(0.6 + 0.35 * i, 2)] for i in range(1, 11)]
                + [[2.2, 4.3], [4.1, 4.3], [4.1, 4.6], [3.9, 4.7], [3.9, 5.2], [4.15, 5.3], [4.15, 6.45], [4.0, 6.6], [0, 6.6]],
                colour="#c9c9c7",
                metal=True,
            ),
            dict(xy=TEETH, h=4.5, at=[0, 0, 6.6], colour="#c9c9c7", metal=True, holes=[circ(0, 0, 3.1, 24)]),
            dict(rz=[[0, 6.5], [1.3, 6.5], [1.3, 9.9], [1.0, 10.4], [0, 10.6]], colour="#b9b9b7", metal=True),
        ],
        base="rear wall",
        c="photo",
        src="BA+AB1+M5R",
        tol=0.2,
    ),
    look=dict(type="terminal", style="ground_post"),
    material="nickel-plated brass",
    colour="#c9c9c7",
    finish="bright metal",
    detail=[
        "From the wall: thread, thin washer, smooth collar, nut with 24 teeth.",
        "The rounded end of the stud shows in the hole of the nut.",
    ],
    motion=dict(kind="screw", axis="out of the wall", range_deg=None),
    refs=[("M5R", "straight on"), ("BA", "from slightly above"), ("AB1", "at an angle: washer, collar and teeth")],
    build=["Turn the post, washer and collar.", "Pull up the outline with 24 teeth for the nut."],
    unknown=["foot of the post at the wall (hidden behind the washer)"],
)
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(w=r(21.2, "frame", 0.08), hgt=r(15.09, "frame", 0.08), protrude=v(2.0, "AB1+BA", "front of the frame", 0.15)),
    dims=dict(
        frame_corner_r=r(1.0, "frame", 0.2),
        window_w=r(16.25, "opening of the frame", 0.1),
        window_h=r(10.7, "opening of the frame", 0.1),
        rocker_split_x=r(154.96, "line between ON and OFF half", 0.1),
        rocker_high_end=v(3.7, "BA+AB1", "the ON end stands out of the wall by this much", 0.4),
        rocker_low_end=v(1.9, "BA+AB1", "the OFF half lies level with the frame", 0.3),
        frame_bevel=v(0.6, "AB1", "edge of the frame", 0.2),
    ),
    standard="rocker_13x19",
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.3], [0.25, 1.8], [0.6, 2.0]], w=21.2, d=15.09, r=1.0, colour="#202020"),
            dict(box=[16.25, 10.7, 9], at=[-0.045, -0.145, -4], cut=True),
            dict(
                pts=[[-7.95, -3], [8.03, -3], [8.03, 1.7], [7.8, 1.88], [0, 1.9], [-7.45, 3.7], [-7.8, 3.55], [-7.9, 0]],
                d=10.56,
                at=[-0.045, -0.145, 0],
                round=0.2,
                colour="#1b1b1b",
            ),
        ],
        base="rear wall",
        c="photo",
        src="M5R+BA+AB1",
        tol=0.2,
    ),
    look=dict(type="switch", style="rocker", positions=2, body_color="#1b1b1b"),
    material="black plastic",
    colour="#202020",
    finish="matt",
    detail=[
        "ON is the left half seen from behind. In the pictures the OFF half is pressed in.",
        "No sign on the rocker; ON, OFF and POWER are printed on the wall.",
    ],
    motion=dict(kind="rock", positions=["ON", "OFF"]),
    refs=[("M5R", "straight on"), ("BA", "from slightly above"), ("AB1", "at an angle: thickness of the frame")],
    build=["Frame with bevelled edge and window.", "Rocker as a wedge: level on the OFF side, rising to 3.7 mm at the ON end."],
)
P.part(
    "mains_inlet",
    "Mains inlet, figure-8 (C8)",
    "socket",
    dict(
        w=r(19.98, "face ring", 0.08),
        hgt=r(12.61, "face ring", 0.08),
        recess=tp(10.0, "std:iec_c8_snap_in", "usual depth of the mouth; the render does not show the floor", 1),
    ),
    dims=dict(
        mouth_w=r(17.96, "opening", 0.08),
        mouth_h=r(10.6, "opening", 0.08),
        face_level=v(0.0, "AB1+BA", "the ring lies flush with the wall", 0.1),
        cutout_gap=r(0.42, "dark line between ring and wall", 0.05),
        pin_spacing=r(8.0, "the two pins; the standard says 8.6", 0.1),
        pin_dia=r(1.96, "the standard says 2.36", 0.15),
        pin_tip_below_face=v(0.9, "AB1+BA", "bright tips", 0.3),
    ),
    standard="iec_c8_snap_in",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[19.98, 12.61, 12], r=6.3, at=[0, 0, -12], colour="#212121"),
            dict(box=[17.96, 10.6, 11], r=5.295, at=[0, 0, -10], cut=True),
        ]
        + [
            dict(rz=[[0, -10], [0.98, -10], [0.98, -1.6], [0.7, -1.1], [0, -0.9]], at=[x, 0, 0], colour="#d6d6d4", metal=True)
            for x in (-3.96, 4.03)
        ],
        base="rear wall",
        c="photo",
        src="M5R+AB1+BA",
        tol=0.12,
    ),
    look=dict(type="socket", style="c8"),
    material="black plastic, nickel-plated pins",
    colour="#212121",
    finish="satin",
    detail=["Plain oval in the maker renders; many real C8 inlets have a waist in the middle."],
    refs=[("M5R", "straight on"), ("BA", "from slightly above"), ("AB1", "at an angle")],
    build=["Oval block flush in its cut-out, oval mouth, two round pins."],
    unknown=["depth of the mouth on this unit"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = float(W) / 2, float(D) / 2
P.place(
    "case",
    "case",
    photo(89.97, "M5F", "middle of the case", 0.05),
    photo(round(cyc, 2), "AB1+AB2+PP", "middle of the case", 0.05),
    FOOT,
)
P.place("top_cover", "cover", MX, MY, H - T, parent="case")
P.place(
    "crossfader_plate",
    "crossfader_plate",
    m(90.02, "middle of the plate"),
    m(229.98, "middle of the plate"),
    H - 1.5,
    parent="cover",
)
for i, x in (("left", 25.0), ("right", 155.0)):
    for j, y in (("rear", 28.4), ("front", 231.5)):
        P.place(
            "foot",
            f"foot_{j}_{i}",
            f(x, "front elevation", 0.1),
            est(y, "as far from the wall as at the sides; not visible in any picture", 10),
            0,
            parent="case",
            note="the place along the depth is a guess: no picture of the bottom",
        )
for i, (x, y) in enumerate(((15, 20.5), (165, 20.5), (51.5, 126), (128.5, 126), (15, 238.5), (165, 238.5)), 1):
    P.place(
        "screw_top",
        f"cover_screw_{i}",
        m(x, "middle of the head", 0.1),
        m(y, "middle of the head", 0.1),
        H,
        face="top",
        parent="cover",
        rot=0,
    )
for i, x in enumerate((37.5, 142.5), 1):
    P.place(
        "screw_crossfader",
        f"crossfader_screw_{i}",
        m(x, "middle of the head", 0.1),
        m(230.0, "middle of the head", 0.1),
        H - 0.2,
        face="top",
        parent="crossfader_plate",
    )
for face, x, s in (("left", CX0, "PP"), ("right", CX1, "AB2")):
    for i, (y, z) in enumerate(((14.6, 57.8), (31.1, 62.0), (130.0, 62.0), (228.0, 62.0), (246.0, 57.8)), 1):
        P.place(
            "screw_side",
            f"{face}_screw_{i}",
            x,
            v(y, "AB1+" + s, "side wall laid flat through the solved cameras", 0.3),
            v(z, "AB1+" + s, "side wall laid flat through the solved cameras", 0.3),
            face=face,
            parent="case",
        )
for i, (x, z, n) in enumerate(
    (
        (169.44, 22.6, "beside the mains inlet"),
        (140.39, 22.6, "beside the mains inlet"),
        (119.76, 27.19, "between MASTER and REC"),
        (84.78, 27.19, "between CH-2 CD and PHONO"),
        (40.09, 27.19, "between CH-1 CD and PHONO"),
    ),
    1,
):
    P.place(
        "screw_rear",
        f"rear_screw_{i}",
        r(x, "middle of the head", 0.08),
        CY0,
        r(z, "middle of the head", 0.08),
        face="rear",
        parent="case",
        note=n,
    )

# ---- placement: controls on the top ------------------------------------------------------------------------------------------
KX, KY = (31.0, 70.0, 109.0, 148.0), (41.5, 69.5, 97.5, 125.5)
for id, c, row, sec, name, label, ref in [
    ("mic_volume", 0, 1, "mixer", "Microphone volume", "MIC VOL", 7),
    ("cue_volume", 0, 2, "mixer", "Headphones volume", "CUE VOL", 8),
    ("cue_mix", 0, 3, "mixer", "Headphones cue and master mix", "CUE MIX", 9),
    ("master_volume", 3, 3, "mixer", "Master volume", "MASTER", 11),
] + [
    (f"{k}_{n}", n, i, "mixer", f"{t} channel {n}", l, q)
    for n in (1, 2)
    for i, (k, t, l, q) in enumerate(
        (
            ("gain", "Gain", "GAIN", 2),
            ("eq_high", "EQ high", "HIGH", 3),
            ("eq_mid", "EQ mid", "MID", 3),
            ("eq_low", "EQ low", "LOW", 3),
        )
    )
]:
    at = m(KX[c], "middle of the knob", 0.06), m(KY[row], "middle of the knob", 0.06)
    P.put("knob", f"mixer.{id}", at, sec, name, label=label, manual_ref=str(ref))
    P.place("pot_nut", f"nut_{id}", at[0], at[1], H, parent="cover")
P.put(
    "key_pairing",
    "mixer.pairing",
    (m(31.0, "middle of the key", 0.06), m(41.5, "middle of the key", 0.06)),
    "mixer",
    "Bluetooth pairing",
    cap_text="PAIRING",
    group_label="BLUETOOTH",
    manual_ref="6",
)
for n, x, cx in ((1, 71.0, 51.0), (2, 110.0, 129.0)):
    P.place(
        "selector_bed",
        f"selector_bed_{n}",
        m(x, "middle of the opening", 0.06),
        m(20.68, "middle of the opening", 0.06),
        H,
        parent="cover",
    )
    P.put(
        "selector_lever",
        f"mixer.input_{n}",
        (m(x, "middle of the lever", 0.08), m(20.7, "middle of the lever", 0.1)),
        "mixer",
        f"Input selector channel {n}",
        label="CD",
        positions_text=["PHONO", "CD", "BT"],
        shown_at="CD",
        manual_ref="1",
    )
    P.place(
        "fader_body",
        f"fader_body_{n}",
        m(cx, "middle of the slot", 0.06),
        m(176.0, "middle of the slot", 0.06),
        H,
        parent="cover",
    )
    P.place(
        "fader_stem",
        f"fader_stem_{n}",
        m(cx, "middle of the slot", 0.06),
        m(176.08, "as the cap", 0.1),
        H + 1.734 - 4,
        parent=f"fader_body_{n}",
    )
    P.place(
        "fader_cap",
        f"fader_cap_{n}",
        m(cx, "middle of the cap", 0.08),
        m(176.08, "white line of the cap, corrected for its height: exactly on the middle line of the scale", 0.06),
        H + 1.734,
        parent=f"fader_stem_{n}",
    )
    P.control_of(
        [f"fader_cap_{n}", f"fader_stem_{n}", f"fader_body_{n}"],
        f"mixer.fader_{n}",
        (m(cx, "middle of the cap", 0.08), m(176.08, "middle of the cap and of the scale", 0.06)),
        "mixer",
        f"Line fader channel {n}",
        "channel_fader",
        c="photo",
        src="M4",
        tol=0.1,
        cap=dict(w=19.96, d=9.82, h=17.07, color="#141414", line=True, line_color="#f2f2f2"),
        slot=dict(x=cx, y0=150.0, y1=202.0, w=2.97),
        manual_ref="4",
    )
P.place(
    "fader_stem",
    "crossfader_stem",
    m(90.0, "as the cap", 0.1),
    m(230.0, "middle of the slot", 0.1),
    H + 1.035 - 4,
    rot=90,
    parent="crossfader_plate",
)
P.place(
    "fader_cap",
    "crossfader_cap",
    m(90.0, "middle of the cap: the crossfader stands in the middle", 0.1),
    m(230.0, "middle of the cap", 0.1),
    H + 1.035,
    rot=90,
    parent="crossfader_stem",
)
P.control_of(
    ["crossfader_cap", "crossfader_stem", "crossfader_plate"],
    "mixer.crossfader",
    (m(90.0, "middle of the cap", 0.1), m(230.0, "middle of the cap", 0.1)),
    "mixer",
    "Crossfader",
    "crossfader",
    c="photo",
    src="M4",
    tol=0.1,
    orientation="horizontal",
    cap=dict(w=9.82, d=19.96, h=16.38, color="#141414", line=True, line_color="#f2f2f2"),
    slot=dict(y=230.0, x0=64.02, x1=115.99, w=3.06),
    travel_mm=45,
    manual_ref="5",
)
P.place(
    "cue_bed", "cue_bed", m(31.01, "middle of the opening", 0.06), m(144.98, "middle of the opening", 0.06), H, parent="cover"
)
P.put(
    "cue_slider",
    "mixer.cue_select",
    (m(29.88, "middle of the grip", 0.08), m(144.98, "middle of the grip", 0.08)),
    "mixer",
    "Cue select",
    label="CH1",
    sublabel="CH2",
    shown_at="CH1",
    manual_ref="10",
)
LEDS = []
for s, x in (("l", 142.0), ("r", 154.0)):
    for i, (y, c, t) in enumerate(
        (
            (62.5, "red", "8"),
            (69.5, "red", "4"),
            (76.5, "yellow", "0"),
            (83.5, "green", "-4"),
            (90.5, "green", "-10"),
            (97.5, "green", "-18"),
        )
    ):
        LEDS.append(
            P.place(
                f"led_{c}",
                f"led_{s}_{i + 1}",
                m(x, "middle of the lens", 0.06),
                m(y, "middle of the lens", 0.06),
                H,
                parent="cover",
                note=f'master level {t}, {"left" if s == "l" else "right"}',
            )
            or f"led_{s}_{i + 1}"
        )
P.control_of(
    [f"led_{s}_{i}" for s in "lr" for i in range(1, 7)],
    "mixer.master_meter",
    (m(148.0, "between the columns", 0.06), m(80.0, "middle row", 0.06)),
    "mixer",
    "Master level LEDs",
    "led_meter",
    c="photo",
    src="M4",
    tol=0.1,
    w=14.9,
    d=37.9,
    leds=dict(
        count=6,
        columns_x=[142.0, 154.0],
        y0=62.5,
        pitch_mm=7.0,
        dia=2.9,
        colors=["#ef3f57", "#ef3f57", "#f7ee55", "#77bf4e", "#77bf4e", "#77bf4e"],
        levels=["8", "4", "0", "-4", "-10", "-18"],
    ),
    label="MASTER",
    manual_ref="12",
)

# ---- placement: front and rear -----------------------------------------------------------------------------------------------
for id, x, n, q in (("phones", 30.0, "Headphones", 13), ("mic", 150.0, "Microphone", 14)):
    P.put(
        "jack_635",
        f"front.{id}",
        (f(x, "middle of the socket", 0.06), f(28.06, "middle of the socket", 0.06)),
        "front",
        n,
        face="front",
        face_y=CY1,
        manual_ref=str(q),
    )
for x, sec, grp, lab, q in (
    (126.95, "master", "OUT", "MASTER", 17),
    (112.95, "rec", "OUT", "REC", 18),
    (91.95, "ch2_cd", "CH-2", "CD", 19),
    (77.95, "ch2_phono", "CH-2", "PHONO", 19),
    (46.95, "ch1_cd", "CH-1", "CD", 19),
    (32.95, "ch1_phono", "CH-1", "PHONO", 19),
):
    for k, z, c in (("l", 34.46, "white"), ("r", 20.47, "red")):
        P.put(
            f"rca_{c}",
            f"rear.{sec}_{k}",
            (r(x, "middle of the socket", 0.06), r(z, "middle of the socket", 0.06)),
            "rear",
            f'{grp} {lab}, {"left" if k == "l" else "right"}',
            face="rear",
            face_y=CY0,
            label=lab,
            group_label=grp,
            manual_ref=str(q),
        )
for id, x, n in (("gnd_2", 62.57, "Earth post beside CH-2"), ("gnd_1", 17.57, "Earth post beside CH-1")):
    P.put(
        "gnd_post",
        f"rear.{id}",
        (r(x, "axis", 0.1), r(27.55, "axis", 0.1)),
        "rear",
        n,
        face="rear",
        face_y=CY0,
        label="GND",
        manual_ref="20",
    )
P.put(
    "power_switch",
    "rear.power",
    (r(154.93, "middle of the frame", 0.08), r(42.9, "middle of the frame", 0.08)),
    "rear",
    "Power",
    face="rear",
    face_y=CY0,
    label="POWER",
    positions_text=["ON", "OFF"],
    shown_at="OFF",
    manual_ref="15",
)
P.put(
    "mains_inlet",
    "rear.mains",
    (r(154.97, "middle of the ring", 0.08), r(23.02, "middle of the ring", 0.08)),
    "rear",
    "Mains inlet",
    face="rear",
    face_y=CY0,
    label="AC IN",
    manual_ref="16",
)

# outlines of the printed signs, traced on the manual pictures at half brightness (+-0.05 mm; the wheeled bin +-0.1): x and y (top) or x and z
SIGNS = {
    "power": dict(
        outlines=[
            [
                [154.62, 5.47],
                [153.98, 5.88],
                [153.57, 6.34],
                [153.37, 6.72],
                [153.12, 7.77],
                [153.16, 8.33],
                [153.28, 8.71],
                [153.7, 9.44],
                [154.32, 9.97],
                [154.63, 10.14],
                [155.66, 10.37],
                [156.25, 10.28],
                [156.82, 10.09],
                [157.56, 9.54],
                [157.86, 9.14],
                [158.08, 8.69],
                [158.23, 7.67],
                [158.17, 7.19],
                [157.99, 6.71],
                [157.36, 5.88],
                [156.74, 5.48],
                [156.62, 5.5],
                [156.67, 5.69],
                [156.62, 6.27],
                [157.13, 6.82],
                [157.44, 7.44],
                [157.37, 8.28],
                [157.09, 8.85],
                [156.56, 9.33],
                [156.13, 9.51],
                [155.82, 9.56],
                [155.2, 9.51],
                [154.72, 9.29],
                [154.42, 9.04],
                [154.15, 8.7],
                [153.94, 8.19],
                [153.91, 7.62],
                [154.04, 7.13],
                [154.27, 6.74],
                [154.73, 6.27],
                [154.73, 5.51],
            ],
            [
                [155.29, 4.93],
                [155.2, 4.99],
                [155.24, 7.19],
                [155.33, 7.3],
                [156.08, 7.34],
                [156.13, 7.29],
                [156.13, 5.0],
                [156.06, 4.93],
            ],
        ],
        holes=[],
    ),
    "headphones": dict(
        outlines=[
            [
                [28.95, 44.57],
                [28.41, 44.18],
                [28.04, 43.74],
                [27.74, 43.15],
                [27.65, 42.8],
                [27.64, 42.09],
                [27.72, 41.46],
                [27.92, 40.77],
                [28.15, 40.28],
                [28.43, 39.86],
                [28.7, 39.68],
                [29.04, 39.72],
                [29.31, 39.98],
                [29.3, 41.47],
                [29.2, 41.69],
                [28.91, 41.85],
                [28.58, 41.82],
                [28.35, 41.67],
                [28.25, 41.72],
                [28.23, 42.78],
                [28.41, 43.29],
                [28.85, 43.82],
                [29.21, 44.04],
                [29.82, 44.22],
                [30.51, 44.22],
                [31.07, 44.07],
                [31.51, 43.79],
                [31.83, 43.43],
                [32.11, 42.78],
                [32.06, 41.71],
                [31.96, 41.67],
                [31.72, 41.84],
                [31.39, 41.85],
                [31.17, 41.72],
                [31.03, 41.5],
                [31.02, 40.0],
                [31.37, 39.68],
                [31.61, 39.67],
                [31.77, 39.75],
                [32.2, 40.3],
                [32.4, 40.71],
                [32.62, 41.54],
                [32.7, 42.69],
                [32.62, 43.08],
                [32.4, 43.59],
                [31.76, 44.33],
                [30.96, 44.74],
                [29.95, 44.84],
                [29.38, 44.74],
            ]
        ],
        holes=[],
    ),
    "microphone": dict(
        outlines=[
            [
                [150.55, 44.84],
                [150.23, 44.74],
                [149.99, 44.54],
                [149.81, 44.29],
                [149.75, 43.97],
                [149.82, 43.53],
                [150.08, 43.2],
                [150.08, 39.71],
                [151.22, 39.67],
                [151.28, 39.85],
                [151.27, 43.2],
                [151.57, 43.69],
                [151.58, 44.12],
                [151.44, 44.42],
                [151.12, 44.73],
            ]
        ],
        holes=[],
    ),
    "fcc": dict(
        outlines=[
            [
                [92.62, 62.68],
                [93.11, 62.53],
                [93.49, 62.3],
                [93.91, 61.85],
                [94.16, 61.27],
                [94.17, 60.37],
                [93.93, 59.76],
                [93.47, 59.24],
                [92.74, 58.92],
                [92.04, 58.89],
                [91.56, 59.03],
                [91.13, 59.31],
                [90.66, 59.89],
                [90.65, 60.03],
                [91.25, 60.04],
                [91.73, 59.61],
                [92.18, 59.46],
                [92.44, 59.44],
                [92.87, 59.57],
                [93.28, 59.89],
                [93.54, 60.32],
                [93.62, 60.81],
                [93.49, 61.39],
                [93.03, 61.92],
                [92.42, 62.14],
                [91.81, 62.02],
                [91.19, 61.49],
                [90.71, 61.49],
                [90.61, 61.57],
                [90.99, 62.12],
                [91.5, 62.5],
                [92.05, 62.68],
            ],
            [
                [89.71, 62.3],
                [90.1, 62.84],
                [90.51, 63.23],
                [91.18, 63.61],
                [91.89, 63.8],
                [92.97, 63.79],
                [93.49, 63.64],
                [93.99, 63.39],
                [94.65, 62.81],
                [95.16, 62.04],
                [95.45, 61.11],
                [97.53, 61.1],
                [97.61, 61.17],
                [97.61, 63.06],
                [97.54, 63.13],
                [95.35, 63.11],
                [95.28, 63.19],
                [95.3, 63.68],
                [98.19, 63.7],
                [98.24, 57.84],
                [97.69, 57.79],
                [97.6, 57.85],
                [97.61, 60.36],
                [97.51, 60.47],
                [95.45, 60.45],
                [95.16, 59.46],
                [94.85, 58.93],
                [94.28, 58.33],
                [93.38, 57.83],
                [92.67, 57.69],
                [92.05, 57.69],
                [91.51, 57.78],
                [91.03, 57.97],
                [90.26, 58.52],
                [89.87, 58.99],
                [89.74, 59.31],
                [90.4, 59.32],
                [91.23, 58.6],
                [91.98, 58.33],
                [92.7, 58.32],
                [93.27, 58.48],
                [93.86, 58.85],
                [94.47, 59.63],
                [94.72, 60.5],
                [94.73, 60.96],
                [94.63, 61.55],
                [94.32, 62.17],
                [93.83, 62.71],
                [93.17, 63.11],
                [92.58, 63.24],
                [91.65, 63.14],
                [91.24, 62.95],
                [90.39, 62.16],
                [89.72, 62.16],
            ],
        ],
        holes=[],
    ),
    "ce": dict(
        outlines=[
            [
                [83.12, 62.94],
                [83.89, 62.7],
                [84.59, 62.11],
                [85.0, 61.32],
                [85.06, 60.47],
                [84.84, 59.68],
                [84.59, 59.28],
                [84.17, 58.88],
                [83.47, 58.53],
                [82.61, 58.44],
                [82.49, 58.54],
                [82.51, 59.12],
                [83.1, 59.17],
                [83.55, 59.32],
                [84.02, 59.72],
                [84.31, 60.23],
                [84.26, 60.36],
                [83.1, 60.36],
                [83.03, 60.42],
                [83.08, 61.05],
                [84.22, 61.05],
                [84.31, 61.11],
                [84.06, 61.67],
                [83.68, 62.02],
                [83.06, 62.27],
                [82.53, 62.29],
                [82.52, 62.89],
                [82.62, 62.95],
            ],
            [
                [87.23, 62.91],
                [88.02, 62.58],
                [88.38, 62.27],
                [88.71, 61.85],
                [88.95, 61.26],
                [88.96, 60.2],
                [88.66, 59.48],
                [88.08, 58.87],
                [87.27, 58.49],
                [86.54, 58.44],
                [86.42, 58.55],
                [86.43, 59.13],
                [87.15, 59.19],
                [87.67, 59.44],
                [88.13, 59.97],
                [88.32, 60.51],
                [88.23, 61.23],
                [88.02, 61.64],
                [87.74, 61.94],
                [87.19, 62.22],
                [86.44, 62.3],
                [86.48, 62.93],
            ],
        ],
        holes=[],
    ),
    "bin": dict(
        outlines=[
            [
                [80.79, 58.49],
                [80.79, 57.78],
                [80.69, 57.7],
                [77.43, 57.7],
                [77.35, 57.76],
                [77.35, 58.52],
                [77.41, 58.58],
                [80.7, 58.58],
            ],
            [
                [81.08, 63.77],
                [81.07, 63.49],
                [80.03, 62.35],
                [79.91, 60.9],
                [80.03, 60.68],
                [81.05, 59.64],
                [81.04, 59.53],
                [80.87, 59.49],
                [80.0, 60.41],
                [79.9, 60.43],
                [79.74, 59.72],
                [79.48, 59.73],
                [79.35, 59.97],
                [78.9, 59.97],
                [78.57, 59.73],
                [78.31, 59.72],
                [78.12, 59.82],
                [77.93, 60.06],
                [77.38, 59.48],
                [77.27, 59.49],
                [77.21, 59.66],
                [78.19, 60.72],
                [78.07, 62.19],
                [77.81, 62.29],
                [77.75, 62.76],
                [77.06, 63.49],
                [77.03, 63.69],
                [77.12, 63.69],
                [77.71, 63.09],
                [77.9, 63.21],
                [78.16, 63.21],
                [78.71, 63.44],
                [79.25, 63.44],
                [79.39, 63.38],
                [79.79, 63.4],
                [80.28, 62.95],
            ],
        ],
        holes=[
            [[79.07, 61.31], [78.46, 60.58], [78.66, 60.5], [78.91, 60.17], [79.59, 60.17], [79.66, 60.26], [79.68, 60.73]],
            [[79.28, 61.9], [78.96, 61.95], [78.91, 61.85], [79.1, 61.7]],
            [[79.78, 62.02], [79.68, 62.0], [79.28, 61.52], [79.68, 61.07], [79.75, 61.16]],
            [[78.34, 62.1], [78.37, 61.07], [78.47, 61.0], [78.91, 61.52]],
            [
                [79.86, 62.68],
                [79.75, 62.78],
                [78.36, 62.76],
                [78.29, 62.56],
                [78.52, 62.29],
                [79.28, 62.29],
                [79.33, 62.02],
                [79.4, 62.0],
                [79.84, 62.46],
            ],
            [[79.53, 63.11], [79.43, 63.19], [78.5, 63.16], [78.31, 63.04], [79.45, 62.99]],
        ],
    ),
}


# ---- printing: top (letters measured one by one on the manual's top view, +-0.05 to 0.1 mm) --------------------------------------
def say(t, x0, y0, x1, y1, src="M4", face="top", **k):
    P.print(
        "printed_text", [x0, y0, x1, y1], src, face=face, text=t, size_mm=round(abs(y1 - y0), 2), color=k.pop("color", INK), **k
    )


def bar(x0, y0, x1, y1, src="M4", face="top", **k):
    P.print(
        "printed_line", [x0, y0, x1, y1], src, face=face, line_mm=round(min(x1 - x0, y1 - y0), 2), color=k.pop("color", INK), **k
    )


for (x0, y0, x1, y1), t, (a, b, c, d) in (
    ((51.13, 3.76, 88.69, 9.83), "CHANNEL 1", (61.08, 5.32, 78.84, 8.25)),
    ((91.58, 3.76, 129.13, 9.83), "CHANNEL 2", (101.31, 5.32, 119.41, 8.25)),
    ((15.76, 28.39, 46.25, 33.38), "BLUETOOTH", (23.98, 29.81, 38.40, 32.16)),
    ((15.76, 52.92, 46.25, 57.91), "MIC VOL", (26.07, 54.38, 36.37, 56.71)),
    ((15.75, 82.05, 46.26, 87.07), "CUE VOL", (25.98, 83.51, 36.40, 85.86)),
    ((15.75, 110.85, 46.26, 115.87), "CUE MIX", (25.98, 112.32, 36.37, 114.65)),
    ((132.97, 110.86, 163.45, 115.86), "MASTER", (143.10, 112.32, 153.38, 114.65)),
):
    P.print(
        "printed_box",
        [x0, y0, x1, y1],
        "M4",
        color=GREY,
        corner_r=0.05,
        note=f"grey field with the word {t}; the letters are left open and show the black panel",
    )
    say(t, a, b, c, d, color=BLACK, font="heavy condensed sans")
for x0, y0, x1, y1, n in (
    (49.22, 3.77, 49.99, 137.87, "left"),
    (89.89, 3.37, 90.27, 126.63, "middle, half as wide"),
    (130.20, 3.77, 130.96, 137.59, "right"),
):
    bar(x0, y0, x1, y1, note=f"channel line, {n}; the screws cut it" if n != "middle, half as wide" else n)
for t, *b in (
    ("PHONO", 58.47, 11.63, 67.48, 13.58),
    ("CD", 69.75, 11.63, 73.32, 13.58),
    ("BT", 77.78, 11.68, 80.90, 13.57),
    ("PHONO", 97.51, 11.63, 106.49, 13.59),
    ("CD", 108.77, 11.63, 112.35, 13.58),
    ("BT", 116.78, 11.68, 119.94, 13.57),
    ("GAIN", 66.02, 28.46, 74.45, 31.16),
    ("GAIN", 104.91, 28.45, 113.39, 31.15),
    ("HIGH", 66.03, 57.45, 74.56, 60.16),
    ("HIGH", 104.91, 57.44, 113.49, 60.17),
    ("MID", 67.06, 84.99, 73.63, 87.65),
    ("MID", 105.96, 84.98, 112.52, 87.64),
    ("LOW", 66.42, 113.29, 74.41, 115.99),
    ("LOW", 105.31, 113.29, 113.31, 116.00),
    ("−∞", 60.78, 50.63, 65.10, 52.12),
    ("max", 74.71, 50.88, 78.88, 52.12),
    ("−∞", 99.71, 50.63, 104.01, 52.13),
    ("max", 113.85, 50.88, 118.05, 52.12),
    ("−∞", 21.65, 78.68, 25.96, 80.20),
    ("max", 35.83, 78.96, 40.01, 80.19),
    ("−∞", 21.66, 107.73, 25.96, 109.21),
    ("max", 35.85, 108.00, 40.01, 109.23),
    ("cue", 22.49, 135.82, 26.10, 137.07),
    ("mst", 35.88, 135.52, 39.62, 137.03),
    ("−∞", 138.82, 135.63, 143.13, 137.18),
    ("max", 152.95, 135.91, 157.17, 137.16),
    ("-24", 61.69, 79.06, 64.84, 80.64),
    ("+15", 75.24, 79.08, 78.80, 80.67),
    ("-24", 61.70, 106.94, 64.84, 108.52),
    ("+15", 75.26, 106.96, 78.80, 108.56),
    ("-24", 61.71, 135.44, 64.84, 137.01),
    ("+15", 75.27, 135.44, 78.80, 137.02),
    ("-24", 100.70, 79.61, 103.69, 81.10),
    ("+15", 113.88, 79.61, 117.28, 81.12),
    ("-24", 100.68, 107.56, 103.69, 109.06),
    ("+15", 113.87, 107.60, 117.28, 109.09),
    ("-24", 100.69, 135.51, 103.69, 137.01),
    ("+15", 113.88, 135.51, 117.28, 137.01),
    ("EQ", 54.58, 98.09, 57.83, 100.01),
    ("EQ", 121.49, 98.06, 124.81, 100.03),
    ("COMPACT BLUETOOTH DJ MIXER", 138.26, 33.07, 171.97, 34.77),
    ("MASTER", 142.85, 52.32, 153.03, 54.21),
    ("L", 141.37, 56.58, 142.68, 58.37),
    ("R", 153.14, 56.58, 154.66, 58.39),
    ("8", 147.25, 61.83, 148.60, 63.66),
    ("4", 147.26, 68.95, 148.60, 70.74),
    ("0", 147.29, 76.01, 148.59, 77.85),
    ("-4", 146.83, 83.12, 149.10, 84.91),
    ("-10", 146.14, 90.20, 149.78, 92.03),
    ("-18", 146.17, 97.30, 149.79, 99.11),
    ("CH1", 16.12, 144.71, 20.66, 146.57),
    ("CH2", 40.86, 144.70, 45.76, 146.59),
    ("PHONES", 24.71, 254.97, 34.72, 256.76),
    ("MIC", 144.57, 254.96, 149.03, 256.74),
):
    say(t, *b, font="bold sans")
say(
    "PAIRING",
    27.6,
    40.77,
    34.3,
    42.08,
    level=2.04,
    color="#b6dffb",
    font="bold sans",
    note="open letters in the dark print of the key; they light",
)
P.print(
    "printed_dots",
    [62.4, 14.5, 79.8, 15.6],
    "M4",
    points=[[62.93, 15.03], [71.54, 15.03], [79.29, 15.03]],
    dot_mm=0.97,
    color=INK,
)
P.print(
    "printed_dots",
    [101.5, 14.5, 118.8, 15.6],
    "M4",
    points=[[102.0, 15.03], [110.56, 15.03], [118.3, 15.03]],
    dot_mm=0.97,
    color=INK,
)
P.print("printed_dots", [22.0, 145.0, 39.5, 146.3], "M4", points=[[22.67, 145.62], [38.84, 145.62]], dot_mm=1.23, color=INK)
for x, a in ((56.185, 59.31), (123.17, 120.0)):
    lo, hi = sorted((x, a))
    P.print(
        "printed_lines",
        [round(lo - 0.2, 2), 70.63, round(hi + 0.2, 2), 96.58],
        "M4",
        points=[[a, 70.805], [x, 70.805], [x, 96.58]],
        line_mm=0.39,
        color=INK,
        note="bracket that ties HIGH, MID and LOW together, upper half",
    )
    P.print(
        "printed_lines",
        [round(lo - 0.2, 2), 101.01, round(hi + 0.2, 2), 127.11],
        "M4",
        points=[[x, 101.01], [x, 126.92], [a, 126.92]],
        line_mm=0.39,
        color=INK,
        note="bracket, lower half",
    )
for (a, b), (c, d) in (((37.00, 49.33), (52.65, 65.21)), ((114.94, 127.35), (130.67, 143.15))):
    for i, y in enumerate((154.035, 158.425, 162.83, 167.22, 171.63, 176.08, 180.43, 184.84, 189.23, 193.62, 198.03)):
        w = 1.15 if i in (0, 10) else 0.55
        [bar(p, round(y - w / 2, 3), q, round(y + w / 2, 3)) for p, q in ((a, b), (c, d))]
for x0, x1, (a, b), (c, d) in (
    (66.66, 67.79, (217.95, 227.01), (232.52, 241.59)),
    (78.17, 78.77, (220.76, 227.0), (232.53, 238.76)),
    (89.42, 90.03, (217.95, 227.01), (232.52, 241.6)),
    (100.67, 101.27, (220.76, 227.0), (232.53, 238.76)),
    (111.65, 112.77, (217.95, 227.01), (232.52, 241.59)),
):
    bar(x0, a, x1, b, level=0.01, note="on the crossfader plate")
    bar(x0, c, x1, d, level=0.01, note="on the crossfader plate")
bar(155.46, 1.15, 155.88, 4.18, note="tick to the rear edge, over the power switch")
P.print(
    "printed_icon",
    [153.12, 4.93, 158.23, 10.37],
    "M4",
    icon="power: open ring with a bar at the top",
    color=INK,
    **SIGNS["power"],
)
bar(29.49, 257.26, 29.85, 260.0, note="tick to the front edge, over the headphone jack")
bar(146.58, 257.26, 146.96, 260.0, note="tick to the front edge, over the microphone jack")
P.brand([9.99, 4.27, 40.66, 9.22], "M4", "maker name")
P.brand([138.24, 26.56, 171.93, 32.34], "M4", "model name, three letters white, the rest blue " + BLUE)

# ---- printing: front and rear ------------------------------------------------------------------------------------------------------
P.print("printed_icon", [27.62, 39.66, 32.71, 44.86], "M5F", face="front", icon="headphones", color=INK, **SIGNS["headphones"])
P.print("printed_icon", [149.75, 39.66, 151.59, 44.86], "M5F", face="front", icon="microphone", color=INK, **SIGNS["microphone"])
P.brand([68.59, 40.08, 116.03, 47.65], "M5F", "maker name", face="front")
P.brand([68.59, 30.02, 115.96, 38.12], "M5F", "model name, three letters white, the rest blue " + BLUE, face="front")
say("COMPACT BLUETOOTH DJ MIXER", 68.59, 26.60, 116.0, 28.95, "M5F", "front", font="bold sans")
# these small labels stand at another place on the manual picture than on the two product pictures (all other words agree to 0.05 mm): [x0, z0] in the manual
OLD = {
    ("POWER", 149.45): [149.45, 51.54],
    ("ON", 158.28): [158.28, 31.85],
    ("OFF", 146.59): [146.59, 31.85],
    ("AC IN", 151.29): [151.29, 13.45],
    ("MASTER", 121.05): [120.02, 41.30],
    ("REC", 110.71): [109.69, 41.30],
    ("CD", 88.4): [89.78, 41.30],
    ("PHONO", 72.73): [73.48, 41.30],
    ("CD", 44.24): [45.62, 41.30],
    ("PHONO", 26.5): [28.13, 41.30],
    ("GND", 59.69): [59.67, 19.53],
    ("GND", 14.02): [14.00, 19.53],
}
for t, *b in (
    ("WARNING", 152.01, 64.25, 164.73, 66.08),
    ("TO PREVENT ELECTRIC SHOCK", 140.00, 62.61, 164.75, 63.80),
    ("DO NOT REMOVE COVER. NO", 142.10, 60.95, 164.78, 62.13),
    ("USER SERVICEABLE PARTS INSIDE.", 137.64, 59.31, 164.79, 60.58),
    ("LEAVE SERVICING TO QUALIFIED", 139.05, 57.61, 164.79, 58.82),
    ("SERVICE PERSONAL.", 148.38, 55.82, 164.79, 57.01),
    ("CAUTION", 122.32, 64.26, 134.36, 66.09),
    ("TO REDUCE THE RISK OF FIRE AND ELECTRIC", 99.56, 62.63, 134.44, 63.81),
    ("SHOCK DO NOT EXPOSE THIS APPLIANCE TO", 99.55, 60.95, 134.41, 62.13),
    ("RAIN AND MOISTURE. THIS PRODUCT IS NOT", 99.49, 59.31, 134.36, 60.50),
    ("INTENDED FOR USE OTHER THAN STATED.", 100.86, 57.67, 134.36, 58.84),
    ("AC 100-240V - 50/60 Hz - Power Consumption 29W", 88.05, 54.52, 134.36, 56.48),
    ("ASSEMBLED IN CHINA", 57.99, 60.26, 73.82, 61.37),
    ("POWER", 149.45, 51.80, 158.38, 53.67),
    ("ON", 158.28, 32.35, 161.63, 34.25),
    ("OFF", 146.59, 32.35, 151.25, 34.24),
    ("AC IN", 151.29, 13.97, 157.81, 15.90),
    ("OUT", 116.45, 45.46, 123.83, 48.16),
    ("CH-2", 76.51, 45.60, 85.13, 48.29),
    ("CH-1", 29.35, 45.60, 36.87, 48.29),
    ("MASTER", 121.05, 40.79, 132.75, 43.00),
    ("REC", 110.71, 40.79, 116.45, 43.00),
    ("CD", 88.40, 40.79, 92.45, 43.00),
    ("PHONO", 72.73, 40.79, 82.96, 43.00),
    ("CD", 44.24, 40.79, 48.28, 43.01),
    ("PHONO", 26.50, 40.79, 36.74, 43.00),
    ("L", 133.75, 34.42, 135.87, 37.44),
    ("R", 133.64, 19.75, 136.07, 22.77),
    ("GND", 59.69, 20.26, 65.83, 22.45),
    ("GND", 14.02, 20.26, 20.17, 22.45),
):
    moved = OLD.get((t, round(b[0], 2)))
    say(
        t,
        *b,
        src="BA+AB1" if moved else "M5R",
        face="rear",
        **(
            dict(
                note=f"manual p.5 shows it at {moved}: the product pictures BA and AB1 agree with each other to 0.02 mm and are used here"
            )
            if moved
            else {}
        ),
        font=(
            "bold sans"
            if t in ("MASTER", "REC", "CD", "PHONO")
            else "bold DIN-like sans" if b[1] < 55 or t in ("WARNING", "CAUTION") else "DIN-like sans"
        ),
        align="right" if b[1] > 54 else "centre",
    )
P.print(
    "printed_lines",
    [115.49, 46.35, 135.20, 46.87],
    "M5R",
    face="rear",
    points=[[125.13, 46.61], [134.935, 46.61], [134.935, 38.26]],
    line_mm=0.52,
    color=INK,
    note="frame round the RCA sockets: corner at the MASTER side",
)
for a, b in ((33.21, 23.71), (19.08, 10.075)):
    P.print(
        "printed_lines",
        [134.67, min(a, b), 135.20, max(a, b)],
        "M5R",
        face="rear",
        points=[[134.935, a], [134.935, b]],
        line_mm=0.52,
        color=INK,
        note="frame, MASTER side",
    )
P.print(
    "printed_lines",
    [9.84, 9.82, 135.20, 10.33],
    "M5R",
    face="rear",
    points=[[135.195, 10.075], [9.845, 10.075]],
    line_mm=0.52,
    color=INK,
    note="frame, lower line",
)
P.print(
    "printed_lines",
    [9.84, 9.82, 10.36, 46.87],
    "M5R",
    face="rear",
    points=[[10.1, 10.075], [10.1, 46.61], [28.04, 46.61]],
    line_mm=0.52,
    color=INK,
    note="frame, CH-1 side, up to the word CH-1",
)
for a, b in ((38.01, 74.87), (86.65, 115.49)):
    P.print(
        "printed_lines",
        [a, 46.35, b, 46.87],
        "M5R",
        face="rear",
        points=[[a, 46.61], [b, 46.61]],
        line_mm=0.52,
        color=INK,
        note="frame, upper line between the words",
    )
for x in (105.695, 55.625):
    P.print(
        "printed_lines",
        [round(x - 0.26, 2), 10.075, round(x + 0.26, 2), 46.61],
        "M5R",
        face="rear",
        points=[[x, 10.075], [x, 46.61]],
        line_mm=0.52,
        color=INK,
        note="frame, line between the groups",
    )
for k, i, *b in (
    ("fcc", "fcc mark", 89.69, 57.68, 98.26, 63.82),
    ("ce", "ce mark", 82.49, 58.43, 89.00, 62.95),
    ("bin", "crossed-out wheeled bin", 77.02, 57.70, 81.11, 63.76),
):
    P.print("printed_icon", b, "M5R", face="rear", icon=i, color=INK, **SIGNS[k])
P.brand([9.86, 62.30, 31.90, 65.76], "M5R", "maker name", face="rear")
P.brand([9.90, 57.62, 31.91, 61.37], "M5R", "model name", face="rear")
P.brand([56.05, 62.03, 73.89, 64.16], "M5R", "web address of the maker", face="rear")
P.brand([38.15, 57.70, 73.73, 59.28], "M5R", "one line with the name of the maker (design credit)", face="rear")

# ---- gaps, brief, cameras --------------------------------------------------------------------------------------------------------
P.gaps = [
    "No bottom picture and no inside picture was found: the place of the feet along the depth (10 mm either way), bottom screws, vents and the type label are not known.",
    "No straight left or right view exists; both sides were laid flat from three-quarter pictures (PP and AB1 for the left, AB2 for the right).",
    "No service manual, no spare part shop page and no spare part numbers were found for this unit.",
    "All maker pictures are renders. The one real photo shows the top only; on it the pairing light is a deeper blue. No detail picture (close-up) of a single part was found; the details were read on the 1,800 px renders and on the manual renders (10 px per mm).",
    "fader_body, selector_bed and cue_bed lie behind their openings: only the opening, the depth and the colour could be measured, so their own width and depth are estimates a little larger than the opening.",
    "The task text says 2018; the maker announced the unit on 6 November 2019.",
    "Twelve small labels on the rear (POWER, ON, OFF, AC IN, MASTER, REC, CD, PHONO, GND) stand 0.3 to 1.6 mm away from their place in the manual picture; the packet follows the two product pictures and each label carries the manual place in its note.",
    "The rear print says 29 W, the manual 3.5 W, the product page 4.5 W.",
    "The mains inlet is drawn as a plain oval with pins 8.0 mm apart; the standard for C8 says 8.6 mm and many have a waist. The render was measured as it is.",
    "The type faces are not named; every word has its measured box, so the width and height of the letters are known.",
]
P.brief = dict(
    summary="Small two-channel mixer in matt black: a flat 180 x 260 plate that overhangs a narrower folded case, slim ribbed knobs with a white line, two lever selectors, three short faders and one blue lit key.",
    start_from="The DJM-250MK2 and DJM-450 builds: same layout of gain, three EQ knobs and channel fader per channel, same kind of LED ladder and rear RCA blocks. The Reloop Elite build has the same matt powder coat.",
    new_shapes=[
        "Knob: wide skirt, step, slim cone with seven soft ribs and a white line over the domed end.",
        "Fader cap: long sides sweep in, hollow top, white line along the long side.",
        "Selector lever: round stub hollowed into a flat paddle, in a stadium opening with a curved floor.",
        "Crossfader plate let in flush with a 0.5 mm gap.",
        "Case set back under the plate, with open gaps at the corners and 15 vent slots on each side.",
        "Raised countersunk side screws.",
    ],
)
P.play = [
    "Input selector: PHONO, CD (line) or BT for each channel.",
    "GAIN: input level. HIGH, MID, LOW: -24 to +15 dB.",
    "Line faders: channel level. Crossfader: blends channel 1 (left) and 2 (right).",
    "PAIRING: looks for a Bluetooth player; the light is steady when one is connected, blinks when not, and goes out after 30 minutes.",
    "MIC VOL: microphone level. CUE VOL: headphone level. CUE MIX: blend of cue and master in the headphones.",
    "Cue select: CH1 or CH2 in the headphones.",
    "MASTER: output level; the twelve LEDs show it from -18 to +8.",
    "Rear: POWER, mains, MASTER and REC out, CD and PHONO in for both channels, two earth posts. Front: headphones and microphone.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TP", "work/flat.json", note="seen by eye on the overlay all outlines sit on their edges.")
for k, q in (("AB2", "hero"), ("PP", "pp"), ("AB1", "ab1"), ("FR", "fr"), ("BA", "ba"), ("TP", "tp")):
    P.camera_file(k, f"work/cam-{q}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
