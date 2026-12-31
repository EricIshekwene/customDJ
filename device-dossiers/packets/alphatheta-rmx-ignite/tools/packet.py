"""AlphaTheta RMX-IGNITE packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Frame: x from the left edge (0 to 340), y in plan from the rear edge of the top face toward the player, z above the desk.
Places on the top were read square onto the 2.85 degree panel (s, 0 = rear edge) and are turned into plan by Y()."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "alphatheta-rmx-ignite"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
MAN = "manual/AlphaTheta_RMX-IGNITE.pdf"
P.source("SPEC", MAN, page=58, title="Manual p.58: size, weight, power")
P.source("SPEC2", MAN, page=60, title="Manual p.60: USB and LINK terminals, power adaptor")
P.source(
    "PRESS",
    "manual/a.pdf",
    page=1,
    title="Maker's press release of 15 January 2026 (Japanese): on sale 28 January 2026, size 340.0 x 213.3 x 72.8 mm, 2.3 kg",
)
P.source("TOPD", MAN, page=1, title="Manual p.1: line drawing of the whole top, square onto the panel", tag="drw", tol=0.12)
P.source("REARD", MAN, page=9, title="Manual p.9: line drawing of the rear", tag="drw", tol=0.2)
P.source("SIDED", MAN, page=11, title="Manual p.11: line drawing of the right end", tag="drw", tol=0.12)
P.source("NAMES", MAN, page=8, title="Manual p.8: names of the five sections of the top panel")
P.source("DISPD", MAN, page=12, title="Manual p.12: display section, drawing and names", tag="drw", tol=0.3)
P.source("HOOKD", MAN, page=20, title="Manual p.20: the cord hook at an angle, with and without cords", tag="drw", tol=0.5)
P.source("GLOBD", MAN, page=21, title="Manual p.21: global section, drawing and names", tag="drw", tol=0.3)
P.source("FXD", MAN, page=25, title="Manual p.25: 3-Band FX section, drawing and names, lever positions", tag="drw", tol=0.3)
P.source("RELD", MAN, page=32, title="Manual p.32: Release Echo section, drawing and names", tag="drw", tol=0.3)
P.source("SAMPD", MAN, page=35, title="Manual p.35: Sampler section, drawing and names", tag="drw", tol=0.3)
P.source(
    "TOP",
    "photo/co_RMX-IGNITE-top.png",
    title="Maker render, straight onto the top panel, 3300 px, 8.823 px per mm",
    tag="photo",
    tol=0.08,
)
P.source(
    "REAR",
    "photo/co_RMX-IGNITE_prm_rear_251215.png",
    title="Maker render, straight onto the rear, 3300 px, 8.823 px per mm",
    tag="photo",
    tol=0.08,
)
P.source(
    "ANGLE",
    "photo/alphatheta_RMX-IGNITE_prm_angle_251215.png",
    title="Maker render, from the front right and above, 3300 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "FRONTUP",
    "photo/thedjhookup_rmx-ignite_prm_frontangle_251215_1e7c264a-1f50-4a6d-9b90-e2d8c59f6f49.jpg",
    title="Maker render, from the front and above, 3300 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "T0",
    "photo/alphatheta_ignite_rotate_image_00_pc_no_inchi.png",
    title="Maker's turn-around 00: rear with 340.0, 72.8 and 54.9 mm",
    tag="pub",
)
P.source(
    "T1",
    "photo/alphatheta_ignite_rotate_image_01_pc_no_inchi.png",
    title="Maker's turn-around 01: from the rear right and above",
    tag="photo",
    tol=0.5,
)
P.source(
    "T2",
    "photo/alphatheta_ignite_rotate_image_02_pc_no_inchi.png",
    title="Maker's turn-around 02: right end from above",
    tag="photo",
    tol=0.5,
)
P.source(
    "T3",
    "photo/alphatheta_ignite_rotate_image_03_pc_no_inchi.png",
    title="Maker's turn-around 03: from the front right and above",
    tag="photo",
    tol=0.5,
)
P.source(
    "T4",
    "photo/alphatheta_ignite_rotate_image_04_pc_no_inchi.png",
    title="Maker's turn-around 04: top with 340.0 and 213.3 mm",
    tag="photo",
    tol=0.3,
)
P.source(
    "T5",
    "photo/alphatheta_ignite_rotate_image_05_pc_no_inchi.png",
    title="Maker's turn-around 05: from the front left and above",
    tag="photo",
    tol=0.5,
)
P.source(
    "T6",
    "photo/alphatheta_ignite_rotate_image_06_pc_no_inchi.png",
    title="Maker's turn-around 06: left end from above, with the cord hook",
    tag="photo",
    tol=0.5,
)
P.source(
    "T7",
    "photo/alphatheta_ignite_rotate_image_07_pc_no_inchi.png",
    title="Maker's turn-around 07: from the rear left and above",
    tag="photo",
    tol=0.5,
)
P.source(
    "XRAY",
    "photo/alphatheta_ignite_fidelity.png",
    title="Maker's see-through picture: boards, jack bodies and lever units inside",
    tag="photo",
    tol=2.0,
)
P.source(
    "RTOP",
    "photo/bonedo_07_Pioneer_RMX-Ignite_Test_Review.jpg",
    title="Photo of a real unit: the whole top, lit",
    tag="photo",
    tol=0.5,
)
P.source(
    "RREAR",
    "photo/thomann_21270100.jpg",
    title="Photo of a real unit straight onto the rear (under a clear cover), 3000 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RLEFT",
    "photo/thomann_21270109.jpg",
    title="Photo of a real unit straight onto the left end (under a clear cover), 3000 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "RFRONT",
    "photo/thomann_21270099.jpg",
    title="Photo of a real unit straight onto the front (under a clear cover), 3000 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "RANGLE",
    "photo/media-platform_AlphaTheta_1.jpg",
    title="Photo of a real unit on a stand from the front right, 5184 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "RRIGHT",
    "photo/media-platform_AlphaTheta_2.jpg",
    title="Photo of a real unit from the right end, 5184 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "RSOCK",
    "photo/media-platform_AlphaTheta_4.jpg",
    title="Photo of a real unit: rear from close up, 5184 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RLEVER",
    "photo/media-platform_AlphaTheta_8.jpg",
    title="Photo of a real unit: levers, RELEASE key and slide switch from close up, 5184 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RKNOB",
    "photo/media-platform_AlphaTheta_7.jpg",
    title="Photo of a real unit: ISOLATE FX knobs and keys from close up, 5184 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RSAMP",
    "photo/media-platform_AlphaTheta_5.jpg",
    title="Photo of a real unit: sampler half from close up, 5184 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RDISP",
    "photo/media-platform_AlphaTheta_11.jpg",
    title="Photo of a real unit: display, FX SOURCE keys and encoder from close up, 5184 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RHOOK",
    "photo/alphatheta_09-DIGITAL-SEND-RETURN.jpg",
    title="Photo of a real unit: USB sockets, power button and cord hook in use",
    tag="photo",
    tol=0.5,
)
P.source(
    "RPAD",
    "photo/co_Screenshot-2026-01-14-at-1.10.12_pm.png",
    title="Video still of a real unit: trigger pads from very close",
    tag="photo",
    tol=0.5,
)
P.source(
    "ROFF",
    "photo/refurbed_alphatheta-rmx-ignite-368674-1796651866582160799.jpg",
    title="Photo of a used unit, power off, from the rear left and above",
    tag="photo",
    tol=1.0,
)
P.source(
    "BOX",
    "photo/bonedo_02_Pioneer_RMX-Ignite_Test_Review.jpg",
    title="Photo of the open carton: power adaptor and mains cord",
    tag="photo",
    tol=3.0,
)

# ---------------------------------------------------------------- 2. HELPERS
LEAN = 2.85
Y = lambda s: round(s * 0.998763, 2)  # square onto the panel -> plan
t_ = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)
r_ = lambda v, how, tol=0.1: photo(v, "REAR", how, tol)
d_ = lambda v, how, tol=0.12: drw(v, "TOPD", how, tol)
s_ = lambda v, how, tol=0.12: drw(v, "SIDED", how, tol)
WALL = lambda z: round(-(54.97 - z) * 0.0498, 2)  # rear wall of the case in plan at a height


def fillet(Q, rad, n=4):
    """round the corners of a closed outline: rad = one radius for all, or a list"""
    out = []
    for i, p in enumerate(Q):
        r = rad[i] if isinstance(rad, (list, tuple)) else rad
        a, b = Q[i - 1], Q[(i + 1) % len(Q)]
        u, v = [(a[k] - p[k]) for k in (0, 1)], [(b[k] - p[k]) for k in (0, 1)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [k / lu for k in u], [k / lv for k in v]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if r <= 0 or half > math.pi / 2 - 0.01:
            out.append([round(p[0], 3), round(p[1], 3)])
            continue
        t = min(r / math.tan(half), 0.49 * lu, 0.49 * lv)
        r2 = t * math.tan(half)
        m = [u[k] + v[k] for k in (0, 1)]
        lm = math.hypot(*m)
        c = [p[k] + m[k] / lm * r2 / math.sin(half) for k in (0, 1)]
        a0 = math.atan2(p[1] + u[1] * t - c[1], p[0] + u[0] * t - c[0])
        a1 = math.atan2(p[1] + v[1] * t - c[1], p[0] + v[0] * t - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(c[0] + r2 * math.cos(a0 + d * k / n), 3), round(c[1] + r2 * math.sin(a0 + d * k / n), 3)] for k in range(n + 1)
        ]
    return out


def ring_pts(cx, cy, r, n=24):
    return [
        [round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


def rrect(cx, cy, w, h, r, n=4):
    return fillet([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r, n)


def Box(x0, s0, x1, s1, src="TOP", plan=True):
    """the box round a printed word, for P.text: s read square onto the panel (turned into plan), or z on a wall (plan=False)"""
    a, b = (Y(s0), Y(s1)) if plan else (s0, s1)
    d = dict(x0=x0, y0=a, x1=x1, y1=b, x=(x0 + x1) / 2, y=(a + b) / 2, w=round(x1 - x0, 2), h=round(abs(s1 - s0), 2))
    return Shape(d, src, "photo", 0.1, "letters")


R2 = lambda x0, s0, x1, s1: [x0, Y(s0), x1, Y(s1)]  # a rect on the panel, turned into plan

# ---------------------------------------------------------------- 3. BODY
W = pub(340.0, "SPEC")
D = s_(207.2, "rear edge of the top face to the front wall, in plan; the rear wall leans out below by 2.4 mm more")
H = s_(54.97, "rear edge of the top above the desk; the maker's turn-around says 54.9, the rear render 54.93", 0.08)
FOOT = r_(2.21, "outer feet, desk to the underside of the bottom plate", 0.1)
SLOPE = [(0, 54.97), (195.5, 45.2), (199.1, 44.12), (206.6, 40.0), (207.2, 39.1)]
P.slope(
    SLOPE,
    "SIDED",
    tol=0.12,
    note="the face the controls stand on: [y, z], y in plan from the rear edge, z above the desk. One straight run of 2.85 degrees down toward the player "
    "over 195.5 mm, then the front bevel at about 29 degrees. This is the line at the right end; left of x = 128 the bevel begins 6 mm further back (see the upper shell)",
)
P.identity = dict(
    brand="AlphaTheta",
    model="RMX-IGNITE",
    maker="AlphaTheta Corporation",
    category="effects unit (controller)",
    kind="DJ effector with sampler",
    decks=0,
    mixer_channels=0,
    year_released=pub(2026, "PRESS"),
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(5.0, "both left corners seen square onto the panel, circle fit to 0.01 mm; both right corners are 10.0", 0.05),
    published=dict(width_mm=W, depth_mm=pub(213.3, "SPEC"), height_mm=pub(72.8, "SPEC"), weight_kg=pub(2.3, "SPEC")),
    measured=dict(
        height_over_knobs_mm=r_(72.74, "desk to the top of the multi encoder"),
        height_of_rear_edge_mm=r_(54.93, "desk to the rear edge of the top"),
        depth_of_case_mm=s_(209.6, "front wall to the foot of the leaning rear wall"),
        depth_with_hook_mm=s_(214.98, "front wall to the rear face of the cord hook", 0.2),
        front_edge_above_desk_mm=s_(39.2, "upper edge of the front wall"),
        corner_r_right_mm=t_(10.0, "both right corners seen square onto the panel, circle fit to 0.01 mm", 0.05),
        slope_deg=s_(2.85, "main face against the desk", 0.05),
        rear_wall_lean_deg=s_(2.85, "the rear wall is square to the top face and leans out at its foot", 0.1),
    ),
    feet=dict(
        count=5, size_mm=[40.0, 19.9], centres_mm=[[40.0, 27.8], [300.0, 27.8], [170.0, 87.8], [40.0, 177.9], [300.0, 177.9]]
    ),
    engine=dict(
        body_color="#262627",
        face_color="#2a2a2b",
        top_color="#2e2e2f",
        legend_color="#e0e0e0",
        top_roughness=0.55,
        top_metalness=0.0,
        profile_yz=[
            [0, 54.97],
            [195.5, 45.2],
            [199.1, 44.12],
            [206.6, 40.0],
            [207.2, 39.1],
            [207.2, 6.64],
            [205.76, 4.8],
            [-0.98, 4.9],
            [-2.42, 6.38],
        ],
        rear_print_yz=[[0.55, 54.97], [-0.45, 4.9]],
    ),
)

# ---------------------------------------------------------------- 4. PIECES OF THE CASE
BLACK, GRAIN = "#2e2e2f", "fine matt grain (moulded texture)"
CY, Z_UP, Z_LO = (
    102.4,
    31.13,
    4.8,
)  # middle of the case in plan (y -2.42 to 207.22); lowest point of the upper and of the lower shell
SIN, COS = math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))
yb = lambda y: round(y - CY, 3)  # plan -> own y of a shell
MAIN = lambda y: 54.97 - 0.04978 * y  # the main face
GT = lambda y: 40.2 + (24.38 - y) * 0.04977  # upper edge of the seam without the step
GB = lambda y: 38.76 + (24.32 - y) * 0.04980  # lower edge of the seam without the step
STEP_T = [
    [24.38, 40.2],
    [23.55, 40.16],
    [22.73, 40.02],
    [21.77, 39.72],
    [21.1, 39.39],
    [20.44, 38.96],
    [14.41, 34.4],
    [13.67, 34.01],
    [13.13, 33.85],
    [12.24, 33.78],
]
STEP_B = [
    [24.32, 38.76],
    [23.51, 38.7],
    [22.59, 38.48],
    [21.82, 38.14],
    [21.32, 37.81],
    [15.28, 33.25],
    [14.45, 32.77],
    [13.45, 32.44],
    [12.17, 32.33],
]


def bevel(yi):
    """front end of the top: the main face, a soft bend round yi, the bevel, the rounded upper edge of the front wall"""
    k = (MAIN(yi) - 39.96) / (206.63 - yi)
    return [
        [yi - 1.7, MAIN(yi - 1.7)],
        [yi - 0.55, MAIN(yi - 0.55) - 0.06],
        [yi + 0.55, MAIN(yi) - 0.55 * k - 0.07],
        [yi + 1.6, MAIN(yi) - 1.6 * k],
        [206.63, 39.96],
        [206.99, 39.63],
        [207.18, 39.24],
    ]


def shell_up(yi, right, lift=1.0):
    """outline [y, z] of the upper shell; the main face stands lift mm too high here and is cut flat by the shape in within"""
    seam = STEP_T + [[-1.02, 34.44]] if right else [[WALL(41.4), GT(WALL(41.4))]]
    front = bevel(yi)
    top = [[-0.02, 54.62], [0.12, 54.82], [0.4, 54.97], [0.6, MAIN(0.6) + lift], [front[0][0] - 0.02, front[0][1] + lift]] + front
    return [[207.22, 31.13]] + seam + top


def shell_lo(right):
    seam = [[-1.09, 32.99]] + STEP_B[::-1] if right else [[WALL(40.0), GB(WALL(40.0))]]
    return [[-0.98, 4.9], [-2.42, 6.38]] + seam + [[207.22, 29.65], [207.21, 6.64], [205.76, 4.8]]


def own(line, z0):
    return [[yb(y), round(z - z0, 3)] for y, z in line]


def corners(left, z0, inset=0.0):
    """the two rounded corners of one end, r 5 left and r 10 right: a box that leans with the rear wall and an upright one for the front"""
    r = (5.0 if left else 10.0) - inset
    x = (-170 + inset + 200) if left else (170 - inset - 200)
    foot = WALL(z0) + inset / COS  # rear wall at the height of the piece's base
    return [
        dict(box=[400, 500, 90], r=r, at=[x, round(foot - CY + 250 - 10 * SIN, 3), -10], axis=[0, round(SIN, 5), round(COS, 5)]),
        dict(box=[400, 500, 120], r=r, at=[x, round(207.21 - inset - CY - 250, 3), -20]),
    ]


def flat_top(z0, r=0.8):
    """cuts the main face flat and rounds its left and right edge: an outline across the case, pulled along the slope"""
    a = fillet([[-170, -70], [170, -70], [170, 0], [-170, 0]], [0, 0, r, r], 4)
    return dict(pts=a, d=600, at=[0, 0, round(MAIN(CY) - z0, 3)], axis=[0, round(SIN, 5), round(COS, 5)])


OPENING = [[8.11, -40], [328.14, -40], [328.14, 42.1], [326.2, 44.06], [10.05, 44.06], [8.11, 42.1]]  # in the rear wall, x and z
rear_cut = lambda z0, deep: dict(
    pts=[[round(x - 170, 2), round(z - z0, 2)] for x, z in OPENING], d=deep * 2, at=[0, round(-2.0 - CY, 2), 0], cut=True
)
SLICES = 9
up_blocks = (
    [(-1.0, 128.0, 191.8, False)]
    + [
        (128 + 4 * i, 132 + 4 * i, 191.8 + 5.3 * (0.5 - 0.5 * math.cos(math.pi * (i + 0.5) / SLICES)), False)
        for i in range(SLICES)
    ]
    + [(164.0, 341.0, 197.1, True)]
)
UPPER = []
for x0, x1, yi, right in up_blocks:
    keep = [flat_top(Z_UP)] + (corners(True, Z_UP) if x0 < 0 else corners(False, Z_UP) if x1 > 340 else [])
    UPPER.append(
        dict(side=own(shell_up(yi, right), Z_UP), w=round(x1 - x0, 2), at=[round((x0 + x1) / 2 - 170, 2), 0, 0], within=keep)
    )
UPPER += [dict(box=[334.0, 184.0, 90], r=5.0, at=[0, round(3 + 92 - CY, 2), -20], cut=True), rear_cut(Z_UP, 14.0)]
P.part(
    "upper_shell",
    "Upper shell: walls, rear edge and front bevel",
    "panel",
    dict(w=W, d=s_(209.6, "foot of the rear wall to the front wall"), h=s_(23.8, "seam at the front to the rear edge")),
    look=dict(type="panel"),
    dims=dict(
        corner_r_left=t_(5.0, "both left corners, circle fit", 0.05),
        corner_r_right=t_(10.0, "both right corners, circle fit", 0.05),
        edge_r=s_(0.8, "rounded upper edge all round", 0.3),
        front_wall_h=s_(8.1, "seam to the bevel, z 31.1 to 39.2"),
        bevel_deg_right=s_(28.7, "right of x = 164", 0.5),
        bevel_deg_left=t_(20.1, "left of x = 128; from where the bevel begins, both end at the same front edge", 1.5),
        bevel_begins_right_y=s_(197.1, "bend, right of x = 164"),
        bevel_begins_left_y=t_(191.8, "bend, left of x = 128", 0.4),
        bevel_shift=t_(5.3, "S-curve between x = 128 and 164", 0.4),
        bend_soft=t_(3.6, "length of the soft bend", 0.6),
        seam_h=s_(1.43, "groove between the shells", 0.1),
        seam_depth=s_(0.53, "groove between the shells", 0.1),
        rear_opening=dict(
            x0=r_(8.11, "edge"),
            x1=r_(328.14, "edge"),
            z1=r_(44.06, "upper edge"),
            corner_cut=r_(1.95, "45 degree cut in both upper corners", 0.2),
        ),
        wall=est(2.5, "usual wall of a moulded case", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=UPPER,
        c="drw",
        src="SIDED+TOP+REAR",
        tol=0.15,
        base="lower edge at the front wall, 31.13 mm above the desk",
        outline_yz_right=[[round(y, 2), round(z - Z_UP, 2)] for y, z in shell_up(197.1, True, 0.0)],
        outline_yz_left=[[round(y, 2), round(z - Z_UP, 2)] for y, z in shell_up(191.8, False, 0.0)],
        note="one moulding in reality together with the flat field (top cover) that is let in here; the outlines are cuts through the right and the left end: y in plan from the rear edge of the top, z from the lower edge, which is 31.13 above the desk",
    ),
    material="moulded plastic (est ABS)",
    colour=BLACK,
    finish=GRAIN,
    detail=[
        "The bevel along the front is wide and shallow on the sampler side and narrow and steep on the 3-Band FX side; the bend moves over in an S-curve between x = 128 and x = 164.",
        "The seam runs parallel to the top along the front and both ends. On the right end it steps down by 6.4 mm between y = 24 and y = 12; on the left end it runs straight to the rear edge.",
        "On the rear the seam meets the orange line of the rear panel on both sides: z 33.2 to 34.5 on the right, z 40.1 to 41.4 on the left.",
        "The left corners are tighter (r 5) than the right ones (r 10), rear and front.",
    ],
    refs=[
        ("SIDED", "outline of the right end, seam and step"),
        ("TOP", "corner radii and the S-curve of the bevel"),
        ("ANGLE", "bevel, right end"),
        ("T7", "left end: the seam runs straight"),
        ("REAR", "opening of the rear panel"),
        ("RFRONT", "front wall of a real unit"),
    ],
    build=[
        "Loft the outline of the left end into the outline of the right end between x = 128 and x = 164.",
        "Round the four upright corners: left 5, right 10.",
        "Round the upper edge 0.8.",
        "Cut the rear opening.",
        "In your own model make shell and top cover one mesh.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
LOWER = []
for left in (True, False):
    LOWER.append(
        dict(
            side=own(shell_lo(not left), Z_LO),
            w=171.0,
            at=[-85.5 if left else 85.5, 0, 0],
            within=corners(left, Z_LO)
            + [dict(pts=[[-168.5, 0], [168.5, 0], [170, 1.8], [170, 60], [-170, 60], [-170, 1.8]], d=500)],
        )
    )
LOWER += [dict(side=own([[4.5, 7.3], [4.5, 60], [204.7, 60], [204.7, 7.3]], Z_LO), w=335.0, cut=True), rear_cut(Z_LO, 14.0)]
for left in (True, False):  # the lip that shows as the dark floor of the seam
    lip = [
        [-0.2, (GB(0) if left else 32.9) - 2],
        [204, GB(204) - 2],
        [206.69, GB(206.7) - 2],
        [206.69, GT(206.7) + 2],
        [-0.2, GT(0) + 2],
    ]
    LOWER.append(
        dict(side=own(lip, Z_LO), w=170.5, at=[-85.0 if left else 85.0, 0, 0], within=corners(left, Z_LO, 0.53), colour="#101011")
    )
LOWER += [dict(side=own([[3.0, 7.3], [3.0, 60], [204.0, 60], [204.0, 7.3]], Z_LO), w=334.0, cut=True), rear_cut(Z_LO, 14.0)]
P.part(
    "lower_shell",
    "Lower shell",
    "chassis",
    dict(
        w=W,
        d=s_(209.63, "foot of the rear wall to the front wall"),
        h=s_(34.0, "underside to the highest place of the seam", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        corner_r_left=t_(5.0, "both left corners", 0.05),
        corner_r_right=t_(10.0, "both right corners", 0.05),
        chamfer_w=r_(1.5, "lower edge at both ends", 0.2),
        chamfer_h=r_(1.8, "lower edge at both ends", 0.2),
        front_wall_h=s_(24.85, "underside to the seam at the front, z 4.8 to 29.65"),
        underside_z=s_(4.8, "underside above the desk", 0.15),
        step_down=s_(6.4, "step of the seam at the right end"),
        step_y0=s_(12.2, "lower end of the step"),
        step_y1=s_(24.3, "upper end of the step"),
        wall=est(2.5, "usual wall of a moulded case", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=LOWER,
        c="drw",
        src="SIDED+REAR",
        tol=0.15,
        base="underside, 4.8 mm above the desk",
        outline_yz_right=[[round(y, 2), round(z - Z_LO, 2)] for y, z in shell_lo(True)],
        outline_yz_left=[[round(y, 2), round(z - Z_LO, 2)] for y, z in shell_lo(False)],
        note="outlines: y in plan from the rear edge of the top, z from the underside, which is 4.8 above the desk",
    ),
    material="moulded plastic (est ABS)",
    colour="#262627",
    finish=GRAIN,
    detail=[
        "Front, left and right wall and the floor in one piece; the rear is open for the rear panel.",
        "The right end carries the security lock slot and a lock sign.",
    ],
    refs=[
        ("SIDED", "outline, seam, chamfer"),
        ("REAR", "both rear corners from behind"),
        ("ANGLE", "front wall and right end"),
        ("RLEFT", "left end of a real unit"),
        ("RRIGHT", "right end of a real unit"),
    ],
    build=[
        "Pull the outline of each end to the middle.",
        "Round the corners as on the upper shell.",
        "Chamfer the lower edge.",
        "Add the lip that makes the floor of the seam 0.53 mm deep.",
        "Cut the rear opening and the lock slot.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside", "vents: none are seen on any picture of the walls"],
)
P.part(
    "top_cover",
    "Top cover: the flat field of the upper shell",
    "plate",
    dict(
        w=est(334.0, "only a cut for this model: the flat field without the 3 mm edge that belongs to the upper shell", 0.5),
        d=est(184.0, "the same cut, y 3 to 187", 0.5),
        h=est(2.5, "usual wall of a moulded case", 0.8),
    ),
    look=dict(type="plate"),
    dims=dict(
        lean_deg=s_(2.85, "main face against the desk", 0.05),
        divider=dict(
            x=t_(140.44, "groove between sampler and 3-Band FX"),
            w=t_(0.68, "groove"),
            y0=t_(Y(89.4), "rear end"),
            y1=t_(Y(183.5), "front end"),
            depth=est(0.6, "looks as deep as wide on the angled picture", 0.3),
        ),
    ),
    material="moulded plastic (est ABS), one piece with the upper shell in reality",
    colour=BLACK,
    finish=GRAIN + ", white and grey print",
    detail=[
        "Carries every opening and all the print on the matt field.",
        "A fine groove 0.68 mm wide divides the sampler (left) from the 3-Band FX section (right).",
    ],
    refs=[
        ("TOP", "openings, print, groove"),
        ("TOPD", "openings as lines"),
        ("ANGLE", "finish and groove"),
        ("RTOP", "a real unit"),
    ],
    build=[
        "In your own model: part of the upper shell, wall about 2.5 mm.",
        "Cut the openings; round their upper edges about 0.2.",
        "Cut the dividing groove.",
    ],
    unknown=["wall thickness"],
)

# ------- glossy panel: outline square onto the panel (x, s), own middle at (170, 39.3)
GX, GS = 170.0, 39.3
GL = fillet(
    [[1.95, 1.8], [338.05, 1.8], [338.05, 41.95], [158.5, 41.95], [130.35, 76.95], [1.95, 76.95]],
    [3.1, 8.1, 1.0, 8.2, 8.2, 0.8],
    6,
)
KEYS1 = {"input": (12.31, 29.95), "smplr": (12.31, 49.88)}
KEYS2 = {
    "back": (112.43, 21.83),
    "browse": (131.50, 21.83),
    "sync": (169.05, 21.83),
    "auto": (188.17, 21.83),
    "tap": (207.29, 21.83),
}
gh = (
    [rrect(x - GX, s - GS, 11.57, 9.50, 1.4) for x, s in KEYS1.values()]
    + [rrect(x - GX, s - GS, 15.39, 9.50, 1.4) for x, s in KEYS2.values()]
    + [rrect(246.30 - GX, 22.04 - GS, 46.23, 9.46, 1.4)]
)
P.part(
    "glass_panel",
    "Glossy black panel",
    "panel",
    dict(
        w=t_(336.1, "x 1.95 to 338.05"),
        d=t_(75.15, "rear edge 1.8 to 76.95 on the sampler side"),
        h=est(0.12, "flush with the shell in reality; drawn 0.06 mm proud so that it shows", 0.1),
    ),
    look=dict(type="panel"),
    dims=dict(
        corners_x_and_mm_from_rear_edge=[
            [1.95, 1.8],
            [338.05, 1.8],
            [338.05, 41.95],
            [158.5, 41.95],
            [130.35, 76.95],
            [1.95, 76.95],
        ],
        d_right=t_(40.15, "rear edge 1.8 to 41.95 on the effect side"),
        gap=t_(0.35, "dark line all round", 0.1),
        corner_r=dict(
            rear_left=t_(3.1, "corner", 0.3),
            rear_right=t_(8.1, "corner", 0.3),
            front_right=t_(1.0, "corner", 0.3),
            front_left=t_(0.8, "corner", 0.3),
            bends=t_(8.2, "both bends of the slanted edge", 0.5),
        ),
        slanted_edge=dict(
            x0=t_(134.0, "straight part"),
            s0=t_(72.3, "straight part"),
            x1=t_(156.0, "straight part"),
            s1=t_(44.9, "straight part"),
            deg=t_(51.2, "against the width", 0.4),
        ),
        thickness=est(2.0, "usual acrylic panel", 0.7),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[round(x - GX, 3), round(s - GS, 3)] for x, s in GL], holes=gh, h=0.12)],
        c="photo",
        src="TOP",
        tol=0.1,
        base="0.06 mm under the top face",
        note="own middle = x 170, 39.3 mm in front of the rear edge measured square onto the panel",
    ),
    material="clear acrylic, printed black from behind (est)",
    colour="#050506",
    finish="high gloss: knobs mirror in it",
    detail=[
        "Runs over the whole width behind, comes forward on the sampler side round the display; a slanted edge with two soft bends joins the two depths.",
        "Window of the display is a shade lighter than the black print; a real unit under a lamp shows it as a dark grey field.",
        "Eight openings: INPUT, SMPLR, BACK, BROWSE, SYNC, AUTO, TAP, and one for the three PHASE keys. The shafts of the multi encoder and of ECHO TIME come through round holes under the knobs.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("TOPD", "outline as a line"),
        ("ANGLE", "gloss, mirrored knobs, gap"),
        ("RDISP", "a real unit from close up"),
    ],
    build=[
        "Cut the outline from a 2 mm sheet, let it in flush, gap 0.35.",
        "Mirror finish, black behind, clear over the display.",
        "Cut the openings.",
    ],
    unknown=["thickness", "size of the shaft holes"],
)
P.part(
    "display",
    "Colour display behind the glossy panel",
    "display",
    dict(
        w=d_(65.06, "printed frame of the window"),
        d=d_(51.47, "printed frame of the window"),
        h=est(0.13, "lies behind the panel; drawn on it", 0.1),
    ),
    look=dict(type="display", style="lcd", screen_color="#0b0b0c", text_color="#f0f3f0"),
    dims=dict(
        active_w=d_(55.04, "lit field"),
        active_d=d_(40.42, "lit field"),
        active_dy=d_(-0.84, "middle of the lit field against the middle of the frame"),
        diagonal_mm=d_(68.3, "from width and depth, 2.7 inch", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[65.06, 51.47, 0.04], at=[0, 0, 0.07], colour="#19191a"),
            dict(box=[55.04, 40.42, 0.02], at=[0.04, -0.84, 0.11], colour="#0b0b0c", glow=0.05),
        ],
        c="photo",
        src="TOP",
        tol=0.15,
        base="face of the glossy panel",
    ),
    material="LCD behind the clear part of the panel",
    colour="#19191a",
    finish="glossy",
    light=dict(colour="#f0f3f0", where="full colour screen"),
    detail=[
        "Main screen in the maker's picture: INPUT and OUTPUT level bars green, yellow, red at the upper left; a grey SYNC field and the BPM with one small decimal at the upper right; a yellow beat number and two beat lines (yellow and blue) with white ticks and a middle mark; bank name in small grey letters; four grey bars A to D with the sample names, A highlighted; a grey field with the name of the Sampler Color FX at the right."
    ],
    printed=dict(
        where="screen, all places in mm on the panel (x, s)",
        zones=[
            dict(what="level bars", x=[42.6, 56.9], y=[21.3, 25.2]),
            dict(what="SYNC field", x=[58.6, 67.1], y=[21.3, 25.3]),
            dict(what="BPM, figures 4.0 mm high", x=[68.6, 84.4], y=[21.3, 25.3]),
            dict(what="beat number and beat lines", x=[32.8, 81.3], y=[27.1, 31.7]),
            dict(what="bank name", x=[33.0, 45.3], y=[34.3, 36.2]),
            dict(what="four sample names, letters 2.8 mm high, 5.8 mm apart", x=[33.5, 70.5], y=[37.2, 59.3]),
            dict(what="Sampler Color FX", x=[72.0, 84.4], y=[37.1, 59.3]),
        ],
    ),
    refs=[("TOP", "frame, lit field, layout"), ("DISPD", "frame and lit field as lines"), ("RDISP", "a real unit, lit")],
    build=[
        "Dark window 65.06 x 51.47, lit field 55.04 x 40.42 in it, 0.84 mm toward the rear.",
        "Draw your own neutral screen in this layout.",
    ],
    unknown=["pixel count", "depth of the screen behind the panel"],
)

# ------- rear panel: own middle at x 168.1, z 24.5
RX, RZ = 168.12, 24.5
PLATE = fillet(
    [
        [RX - 8.35, 24.5 - 4.98],
        [RX - 327.9, 24.5 - 4.98],
        [RX - 327.9, 24.5 - 42.0],
        [RX - 325.95, 24.5 - 43.8],
        [RX - 10.3, 24.5 - 43.8],
        [RX - 8.35, 24.5 - 42.0],
    ],
    0.3,
    2,
)
SUNK = est(1.2, "to be measured", 1.0)
JACKS = dict(out_r=306.03, out_l=286.0, in_r=262.1, in_l=242.05)
SCREWS_R = dict(a=324.1, b=224.2, c=125.0, d=69.0)
ry = lambda z: round(RZ - z, 3)
rh = [ring_pts(RX - x, ry(19.87), 6.3, 32) for x in JACKS.values()] + [
    rrect(RX - 208.6, ry(17.3), 10.3, 5.6, 1.4),
    rrect(RX - 142.1, ry(22.24), 21.7, 23.4, 0.6),
    rrect(RX - 113.3, ry(17.55), 15.1, 7.5, 1.3),
    rrect(RX - 85.0, ry(14.9), 14.8, 9.5, 3.4),
    rrect(RX - 52.85, ry(14.9), 14.8, 9.5, 3.4),
    ring_pts(RX - 52.85, ry(31.9), 5.7, 32),
]
P.part(
    "rear_plate",
    "Rear panel",
    "panel",
    dict(w=r_(319.6, "x 8.35 to 327.9"), hgt=r_(38.8, "z 5.0 to 43.8"), h=est(2.0, "moulded or sheet panel", 0.8)),
    look=dict(type="panel"),
    dims=dict(
        sunk=SUNK,
        lean_deg=s_(2.85, "parallel to the rear edge of the shells", 0.3),
        border=r_(0.75, "narrow bevelled edge all round", 0.15),
        corner_cut=r_(1.95, "45 degree cut in both upper corners", 0.2),
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=PLATE, holes=rh, h=2.0)], c="photo", src="REAR", tol=0.12, base="inner face of the panel"
    ),
    material="moulded plastic (est)",
    colour="#38383a",
    finish="fine matt grain, a shade lighter than the shells; orange and white print",
    detail=[
        "Fills the opening between both corner posts and stands back from them.",
        "Held by four black screws in round recesses.",
    ],
    refs=[
        ("REAR", "outline, openings, print"),
        ("REARD", "the same as lines"),
        ("RREAR", "a real unit"),
        ("T1", "how far it stands back"),
    ],
    build=[
        "Plate with bevelled edge, let in between the corner posts.",
        "Cut the openings for the sockets, the switch and the button.",
        "Round recesses for the four screws.",
    ],
    unknown=["thickness"],
)
BX, BY = 170.0, 103.5
BP = [
    [x - BX, y - BY]
    for x, y in (
        (15.7, 6.95),
        (324.3, 6.95),
        (332.45, 15.2),
        (332.45, 193.1),
        (324.3, 199.97),
        (15.7, 199.97),
        (7.55, 193.1),
        (7.55, 15.2),
    )
]
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=r_(324.9, "x 7.55 to 332.45 at its upper edge"),
        d=s_(193.0, "y 6.95 to 199.97 at its upper edge"),
        h=s_(2.4, "z 2.12 to 4.5"),
    ),
    look=dict(type="panel"),
    dims=dict(
        flat_w=r_(320.8, "x 9.6 to 330.4 below"),
        flat_d=s_(188.9, "y 9.1 to 198.0 below"),
        corner_cut_w=r_(8.1, "slanted corner, seen from behind", 0.4),
        corner_cut_d=s_(8.2, "slanted corner, seen from the end", 0.4),
        notch_rear=dict(x0=r_(154.3, "round-ended notch in the rear edge"), x1=r_(162.6, "round-ended notch in the rear edge")),
        notch_right=dict(y0=s_(87.15, "notch in the right edge"), y1=s_(96.2, "notch in the right edge")),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=BP, h=2.6, within=dict(inset=[[2.1, 0], [1.6, 0.4], [0, 2.3], [0, 2.6]], w=324.9, d=193.02, r=1.0)),
            dict(box=[8.3, 6, 3.4], r=1.0, at=[158.45 - BX, 8.0 - BY, 0.3], cut=True),
            dict(box=[6, 9.05, 3.4], r=1.0, at=[331.0 - BX, 91.7 - BY, 0.3], cut=True),
        ],
        c="drw",
        src="SIDED+REAR",
        tol=0.3,
        base="its underside, 2.12 mm above the desk",
    ),
    material="plastic or painted steel (not seen on any picture)",
    colour="#1a1a1b",
    finish="matt black",
    detail=[
        "Slanted lower edge all round and four slanted corners.",
        "One notch in the middle of the rear edge and one in the middle of the right edge.",
    ],
    refs=[("SIDED", "side view, slanted ends, notch"), ("REAR", "rear view, slanted corners, notch"), ("RREAR", "a real unit")],
    build=["Plate with sloped edges and cut corners.", "Notch the rear and the right edge."],
    unknown=["the whole underside: no picture of it was found, so screws, vents, labels and print are missing", "material"],
)
P.part(
    "foot",
    "Rubber foot, long",
    "foot",
    dict(w=r_(40.0, "both rear feet, x 20 to 60 and 280 to 320"), d=s_(19.9, "y 17.8 to 37.7", 0.15), h=FOOT),
    look=dict(type="foot"),
    dims=dict(corner_r=est(1.0, "not seen from below", 0.8)),
    material="black rubber, stuck on (est)",
    colour="#101011",
    finish="matt",
    refs=[
        ("REAR", "width and height"),
        ("SIDED", "depth and height"),
        ("RFRONT", "both front feet of a real unit"),
        ("RLEFT", "both left feet of a real unit"),
    ],
    build=["Plain block 40 x 19.9 x 2.2.", "Five pieces: four near the corners, one thinner one in the middle."],
    unknown=["corner radius and pattern of the underside"],
)
P.part(
    "foot_mid",
    "Rubber foot in the middle, thinner",
    "foot",
    dict(
        w=r_(40.0, "x 150 to 190"), d=s_(19.9, "y 77.8 to 97.7", 0.15), h=r_(1.41, "z 0.80 to 2.21; it does not reach the desk")
    ),
    look=dict(type="foot"),
    dims=dict(gap_to_desk=r_(0.80, "the drawing of the end says 0.47", 0.35)),
    material="black rubber, stuck on (est)",
    colour="#0c0c0d",
    finish="matt",
    refs=[("REAR", "width and height"), ("SIDED", "depth and height"), ("RREAR", "a real unit")],
    build=["As the other feet, 1.4 mm thick."],
    unknown=["corner radius"],
)

# ------- screws of the rear
CROSS = lambda l, w, z: [dict(box=[l, w, 3], at=[0, 0, z], cut=True), dict(box=[w, l, 3], at=[0, 0, z], cut=True)]
P.part(
    "screw_rear",
    "Black screw of the rear panel",
    "screw",
    dict(dia=r_(6.2, "head"), h=est(1.6, "rounded head of an M3 screw", 0.5)),
    look=dict(type="other"),
    dims=dict(
        recess_dia=r_(7.6, "round recess in the panel"),
        recess_rim_dia=r_(8.0, "fine bright rim round the recess", 0.2),
        cross_w=r_(0.82, "cross slot"),
        cross_len=r_(3.8, "cross slot", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.6, 0.03], colour="#161617"),
            dict(rz=[[0, 0.03], [3.0, 0.03], [3.1, 0.2], [3.1, 0.75], [2.6, 1.25], [1.6, 1.5], [0, 1.6]]),
        ]
        + CROSS(3.8, 0.82, 0.8),
        c="photo",
        src="REAR",
        tol=0.2,
        base="floor of its recess",
    ),
    material="blackened steel",
    colour="#1d1d1f",
    finish="satin black",
    refs=[("REAR", "four of them"), ("RSOCK", "a real unit from close up"), ("RREAR", "a real unit")],
    build=["Domed head with a cross slot, sunk in a round recess."],
    unknown=["thread and length"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=s_(7.37, "y 31.45 to 38.82"), hgt=s_(3.09, "z 23.67 to 26.76"), protrude=est(0.02, "an opening in the wall", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=s_(0.6, "corners", 0.2)),
    standard="kensington-slot",
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.37, 3.09, 0.03], r=0.6, colour="#030303")],
        c="drw",
        src="SIDED",
        tol=0.12,
        base="the right wall",
    ),
    material="opening in the lower shell",
    colour="#030303",
    finish="black hole",
    refs=[("SIDED", "place and size"), ("ANGLE", "at an angle"), ("RRIGHT", "a real unit")],
    build=["Cut through the wall of the right end."],
)


# ---------------------------------------------------------------- 5. KNOBS (heights count square from the panel)
def flutes(n, r_top, h_top, r_foot, h_foot, dia, deep, skip=(), z0=0.0, length=30.0):
    """round flutes that lean with the side of a cone: n places round the knob, 0 = at the pointer"""
    t = math.atan((r_foot - r_top) / (h_top - h_foot))
    r0 = r_foot + (h_foot - z0) * math.tan(t) - deep + dia / 2
    out = []
    for i in range(n):
        if i in skip:
            continue
        a = 2 * math.pi * i / n
        out.append(
            dict(
                cyl=[dia, length],
                at=[round(r0 * math.sin(a), 3), round(-r0 * math.cos(a), 3), z0],
                axis=[round(-math.sin(t) * math.sin(a), 5), round(math.sin(t) * math.cos(a), 5), round(math.cos(t), 5)],
                cut=True,
            )
        )
    return out


WHITE = "#f1f1f1"
SMALL_RZ = [[0, 1.26], [6.97, 1.26], [6.97, 2.27], [5.52, 2.96], [4.70, 15.6], [4.42, 15.98], [0, 15.98]]
SMALL_PT = [
    [0.5, 15.7],
    [0.5, 16.3],
    [0.3, 16.55],
    [-4.1, 16.55],
    [-4.66, 16.45],
    [-5.2, 16.1],
    [-5.58, 15.35],
    [-6.23, 2.7],
    [-5.3, 2.7],
    [-4.6, 14.6],
    [-4.1, 15.7],
]
KNOBMAT = dict(
    material="moulded plastic with a soft satin skin (est)", mount="push fit on the shaft of the control below (est 6 mm)"
)
P.part(
    "knob_small",
    "Small knob with white pointer",
    "knob",
    dict(dia=t_(13.95, "foot ring", 0.1), h=s_(15.98, "flat top above the panel")),
    look=dict(type="knob", style="pointer", cap_color="#f1f1f1", body_color="#1d1d1f"),
    dims=dict(
        foot_ring_h=s_(1.0, "straight edge of the foot ring, h 1.26 to 2.27"),
        gap_below=s_(1.26, "foot ring above the panel"),
        cone_foot_dia=s_(11.04, "cone at h 2.96"),
        cone_top_dia=s_(9.4, "cone at h 15.6"),
        top_dia=s_(8.84, "flat top"),
        flutes=t_(11, "count: one every 30 degrees, none under the pointer", 0),
        flute_w=s_(1.85, "each flute"),
        flute_foot_h=s_(3.6, "round lower end of the flutes"),
        flute_depth=t_(0.35, "at the top edge", 0.1),
        pointer_w=t_(1.0, "white line; the drawing says 1.04"),
        pointer_top_h=s_(16.55, "white line above the panel"),
        pointer_y0=t_(0.5, "starts this much in front of the middle"),
        pointer_foot_h=s_(2.66, "lower end of the white line on the side"),
        pointer_foot_r=s_(6.23, "lower end from the middle"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=SMALL_RZ)]
        + flutes(12, 4.70, 15.6, 5.48, 3.6, 2.8, 0.36, skip=(0,), z0=3.7)
        + [dict(pts=SMALL_PT, d=1.0, turn=90, colour=WHITE), dict(cyl=[6.0, 1.4], at=[0, 0, 0], colour="#0c0c0d")],
        rz=SMALL_RZ,
        c="drw",
        src="SIDED+TOP",
        tol=0.12,
        base="the panel under the knob",
    ),
    colour="#1d1d1f",
    finish="satin black, glossy white pointer",
    detail=[
        "The white pointer is a raised bar: it lies 0.57 mm proud of the flat top, bends over the edge and runs down the side to the foot ring."
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t_(300, "end marks of the scales at 210 and 150 degrees", 4)),
    refs=[
        ("SIDED", "side view of three of them"),
        ("TOP", "flutes, pointer and foot ring"),
        ("ANGLE", "all five at an angle"),
        ("RLEVER", "a real unit from close up"),
        ("T1", "pointer from behind"),
    ],
    build=[
        "Turn the outline.",
        "Cut 11 round flutes that lean with the cone and end round above the foot ring.",
        "Add the raised white bar over top and side.",
    ],
    unknown=["shaft and inside"],
    **KNOBMAT,
)
ENC_RZ = [
    [0, 1.22],
    [8.02, 1.22],
    [8.02, 2.39],
    [6.75, 3.1],
    [6.62, 4.2],
    [6.33, 7.4],
    [6.16, 9.73],
    [5.98, 12.52],
    [5.82, 15.75],
    [5.67, 19.39],
    [5.2, 19.89],
    [0, 19.89],
]
P.part(
    "encoder_knob",
    "Multi encoder knob, no pointer",
    "encoder",
    dict(dia=t_(16.03, "foot ring", 0.08), h=s_(19.89, "flat top above the panel")),
    look=dict(type="encoder", cap_color="#1d1d1f", body_color="#1d1d1f"),
    dims=dict(
        foot_ring_h=s_(1.17, "straight edge of the foot ring, h 1.22 to 2.39"),
        gap_below=s_(1.22, "foot ring above the panel"),
        cone_foot_dia=t_(13.5, "cone at h 3.1"),
        cone_top_dia=s_(11.36, "cone at h 19.4"),
        top_dia=s_(10.4, "flat top", 0.3),
        flutes=t_(12, "count: one every 30 degrees", 0),
        flute_w=s_(2.25, "at the top; 1.95 at the foot"),
        flute_foot_h=s_(4.22, "round lower end of the flutes"),
        flute_depth=t_(0.45, "at the top edge", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=ENC_RZ)]
        + flutes(12, 5.67, 19.39, 6.62, 4.2, 3.4, 0.45, z0=4.3)
        + [dict(cyl=[7.0, 1.3], colour="#0c0c0d")],
        rz=ENC_RZ,
        c="drw",
        src="SIDED+TOP",
        tol=0.12,
        base="the panel under the knob",
    ),
    colour="#1d1d1f",
    finish="satin black",
    detail=[
        "The side is slightly hollow (concave) from the foot to the top.",
        "The knob that stands highest: 72.7 mm above the desk.",
    ],
    motion=dict(kind="rotate", axis="z", endless=True, note="turn to select, press to confirm (manual p.45)"),
    refs=[
        ("SIDED", "side view"),
        ("TOP", "flutes and foot ring"),
        ("ANGLE", "at an angle"),
        ("RDISP", "a real unit from close up"),
    ],
    build=["Turn the slightly hollow outline.", "Cut 12 round flutes."],
    unknown=["shaft and inside", "press travel"],
    **KNOBMAT,
)
BIG_RZ = [[0, 1.26], [11.97, 1.26], [10.85, 22.27], [9.9, 23.18], [9.33, 23.18], [9.33, 22.4], [0, 22.4]]
BIG_PT = [
    [-5.77, 22.6],
    [-5.77, 23.25],
    [-5.93, 23.52],
    [-6.29, 23.64],
    [-10.6, 23.64],
    [-11.17, 23.46],
    [-12.26, 22.39],
    [-12.56, 21.73],
    [-13.55, 1.3],
    [-11.8, 1.3],
    [-10.8, 21.2],
    [-9.9, 22.6],
]
P.part(
    "knob_isolate",
    "Large ISOLATE FX knob with silver ring",
    "knob",
    dict(dia=s_(23.94, "foot"), h=s_(23.18, "upper edge above the panel")),
    look=dict(type="knob", style="pointer", cap_color="#151516", body_color="#1d1d1f"),
    dims=dict(
        gap_below=s_(1.26, "foot above the panel"),
        top_edge_dia=s_(21.7, "upper end of the side, h 22.27"),
        top_dia=s_(19.8, "flat rim, h 23.18"),
        ring_outer_dia=t_(18.64, "silver ring"),
        ring_inner_dia=t_(14.92, "silver ring"),
        disc_dia=t_(14.92, "black disc inside the ring"),
        disc_below_rim=est(0.4, "a shade deeper than the ring on the angled picture", 0.3),
        flutes=t_(27, "count: one every 12.86 degrees, none under the pointer", 0),
        flute_w=s_(1.7, "each flute"),
        flute_depth=t_(0.5, "at the top edge", 0.12),
        pointer_w=t_(1.22, "white bar"),
        pointer_top_h=s_(23.64, "white bar above the panel"),
        pointer_r0=t_(5.8, "inner end from the middle"),
        pointer_foot_r=s_(13.55, "lower end from the middle"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=BIG_RZ)]
        + flutes(28, 10.85, 22.27, 11.97, 1.26, 1.9, 0.5, skip=(0,), z0=0.0, length=22.5)
        + [
            dict(xy=[[-2.0, -10.6], [-0.9, -12.0], [0.9, -12.0], [2.0, -10.6]], h=21.0, at=[0, 0, 1.26]),
            dict(
                rz=[[7.46, 22.3], [9.31, 22.3], [9.31, 23.2], [8.6, 23.2], [7.46, 22.85], [7.46, 22.3]],
                colour="#cfcfd1",
                metal=True,
            ),
            dict(cyl=[14.92, 0.35], at=[0, 0, 22.4], colour="#151516"),
            dict(pts=BIG_PT, d=1.22, turn=90, colour=WHITE),
            dict(cyl=[9.0, 1.4], colour="#0c0c0d"),
        ],
        rz=BIG_RZ,
        c="drw",
        src="SIDED+TOP",
        tol=0.15,
        base="the panel under the knob",
    ),
    colour="#1d1d1f",
    finish="satin black side, brushed silver ring turned on a lathe, matt black disc, glossy white pointer",
    detail=[
        "The ring shines in light and dark sectors like turned aluminium.",
        "The white pointer is a raised bar: it starts on the black disc, crosses the ring, bends over the edge and runs down a low nose on the side to the foot.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=t_(290, "ends of the printed arcs at 215 and 145 degrees", 4),
        detent="centre position is no effect (manual p.27)",
    ),
    refs=[
        ("SIDED", "side view with every flute"),
        ("TOP", "ring, disc, pointer, flutes"),
        ("ANGLE", "ring and nose at an angle"),
        ("RKNOB", "a real unit from close up"),
        ("RLEVER", "a real unit at an angle"),
    ],
    build=[
        "Turn the cone and cut 27 flutes over its full height.",
        "Let in the silver ring and the black disc.",
        "Add the raised white bar over ring, edge and side.",
    ],
    unknown=["shaft and inside"],
    **KNOBMAT,
)
SEL_RZ = [[0, 1.51], [6.43, 1.51], [6.43, 2.45], [5.55, 3.07], [4.4, 15.7], [4.1, 15.92], [0, 15.92]]
SEL_PT = [
    [0.35, 15.7],
    [0.35, 16.1],
    [0.15, 16.29],
    [-4.6, 16.29],
    [-5.5, 16.0],
    [-6.1, 15.5],
    [-6.3, 14.8],
    [-6.85, 2.7],
    [-6.0, 2.7],
    [-5.4, 14.0],
    [-4.6, 15.7],
]
flat_cut = lambda s: dict(pts=[[s * 1.97, 15.98], [s * 5.42, 5.2], [s * 20, 5.2], [s * 20, 30], [s * 1.97, 30]], d=30, cut=True)
P.part(
    "selector_knob",
    "Selector knob with two flats and white pointer",
    "knob",
    dict(dia=t_(12.86, "foot ring", 0.1), h=s_(15.92, "ridge above the panel")),
    look=dict(type="rotary_switch", style="pointer", cap_color="#f1f1f1", body_color="#1d1d1f"),
    dims=dict(
        gap_below=s_(1.51, "foot ring above the panel"),
        foot_ring_h=s_(0.94, "straight edge of the foot ring"),
        body_foot_dia=s_(11.1, "cone at h 3.07"),
        body_top_dia=t_(8.2, "round ends of the ridge", 0.3),
        ridge_w=t_(3.93, "flat ridge between the two cuts"),
        flat_foot_h=s_(5.55, "lowest point of the two flats"),
        pointer_w=t_(1.0, "white bar"),
        pointer_top_h=s_(16.29, "white bar above the panel"),
        pointer_foot_r=t_(6.9, "outer end from the middle"),
        collar_dia=s_(9.2, "round collar under the knob", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=SEL_RZ),
            flat_cut(-1),
            flat_cut(1),
            dict(pts=[[-3.5, 3.0], [-6.0, 3.0], [-5.6, 14.6], [-5.0, 15.6], [-3.5, 15.9]], d=2.3, turn=90),
            dict(pts=SEL_PT, d=1.0, turn=90, colour=WHITE),
            dict(cyl=[9.2, 1.55], colour="#0c0c0d"),
        ],
        rz=SEL_RZ,
        c="drw",
        src="SIDED+TOP",
        tol=0.25,
        base="the panel under the knob",
    ),
    colour="#1d1d1f",
    finish="satin black, glossy white pointer",
    detail=[
        "A cone with two slanted flats; each flat ends below in a round U-shaped edge.",
        "Drawn with the pointer to the rear; the unit's picture shows it at DECAY, turned 45 degrees clockwise.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        steps_deg=[-75, -45, -15, 15, 45, 75],
        names=["ECHO", "SPACE", "FILTER", "PITCH", "DECAY", "SWING"],
    ),
    refs=[
        ("SIDED", "side view, turned 45 degrees"),
        ("TOP", "ridge, flats, pointer"),
        ("ANGLE", "flats at an angle"),
        ("RSAMP", "a real unit from close up"),
    ],
    build=["Turn the cone, cut both flats from the ridge outward.", "Add the raised white bar over the ridge and down the side."],
    unknown=["shaft and inside"],
    **KNOBMAT,
)

# ---------------------------------------------------------------- 6. LEVERS
FR = 24.68
P.part(
    "lever_frame",
    "Lever slot with slanted rim",
    "bezel",
    dict(w=t_(28.04, "x 151.72 to 179.76"), d=t_(24.8, "77.16 to 101.96"), h=est(0.05, "flush with the panel", 0.2)),
    look=dict(type="label"),
    dims=dict(
        opening_w=t_(28.04, "opening in the panel"),
        opening_d=t_(24.8, "opening in the panel"),
        opening_corner_r=d_(2.77, "opening in the panel"),
        inner_w=t_(25.4, "x 152.95 to 178.35", 0.3),
        inner_d=t_(19.71, "79.63 to 99.34"),
        depth=est(4.0, "to be measured", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[28.0, 24.76, 4.0], r=2.75, at=[0, 0, -4.02]),
            dict(inset=[[2.52, -5], [2.52, -4.0], [0.0, 0.0], [0, 1.0]], w=30.44 - 0.0, d=24.75, r=2.75, cut=True),
        ],
        c="photo",
        src="TOP",
        tol=0.3,
        base="the panel",
    ),
    material="part of the upper shell (est)",
    colour="#1b1b1c",
    finish="matt",
    refs=[("TOP", "both outlines"), ("TOPD", "the same as lines"), ("RLEVER", "a real unit at an angle"), ("ANGLE", "all three")],
    build=["Cut the slot, slant its rear and front rim inward.", "Dark inside."],
    unknown=[],
)
DRUM = 13.0
LEV = [[-3.78, -1.0], [-3.02, 14.13], [-2.47, 14.68], [2.47, 14.68], [3.02, 14.13], [3.78, -1.0]]
P.part(
    "lever",
    "FX lever: paddle on a round drum",
    "lever",
    dict(
        w=t_(23.5, "x 153.95 to 177.45 at the panel"),
        d=s_(7.6, "at the panel"),
        h=s_(14.68, "top above the panel, middle position"),
    ),
    look=dict(type="paddle_lever", light="#ff5a14", cap_color="#1d1d1f"),
    dims=dict(
        top_w=t_(19.4, "flat top, x 156.05 to 175.4", 0.3),
        top_d=s_(4.94, "flat top"),
        light_w=t_(2.07, "light bar"),
        light_len=t_(21.96, "light bar from above, x 154.7 to 176.66"),
        light_below_top=s_(0.33, "light bar below the top edge"),
        corner_cut=t_(0.8, "slanted corners of the paddle seen from above", 0.2),
        drum_w=t_(25.0, "x 153.2 to 178.2", 0.3),
        drum_r=est(DRUM, "to be measured", 3.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[2 * DRUM, 25.0], at=[-12.5, 0, -DRUM - 0.6], axis=[1, 0, 0]),
            dict(
                pts=LEV,
                d=30,
                turn=90,
                within=[
                    dict(
                        pts=[
                            [-11.75, -1],
                            [-11.0, 11.6],
                            [-10.6, 13.6],
                            [-9.7, 14.7],
                            [9.7, 14.7],
                            [10.6, 13.6],
                            [11.0, 11.6],
                            [11.75, -1],
                        ],
                        d=20,
                    ),
                    dict(
                        xy=[
                            [-11.75, -2.9],
                            [-10.9, -3.9],
                            [10.9, -3.9],
                            [11.75, -2.9],
                            [11.75, 2.9],
                            [10.9, 3.9],
                            [-10.9, 3.9],
                            [-11.75, 2.9],
                        ],
                        h=20,
                        at=[0, 0, -2],
                    ),
                ],
            ),
            dict(
                pts=[
                    [-11.55, 0.65],
                    [-10.95, 11.5],
                    [-10.5, 13.5],
                    [-9.6, 14.75],
                    [9.6, 14.75],
                    [10.5, 13.5],
                    [10.95, 11.5],
                    [11.55, 0.65],
                ],
                d=2.07,
                colour="#ff5a14",
                glow=1.0,
            ),
        ],
        c="drw",
        src="SIDED+TOP",
        tol=0.3,
        base="the panel",
    ),
    material="moulded plastic, clear light bar in a groove",
    colour="#1d1d1f",
    finish="satin black, orange light bar",
    light=dict(
        colour="#ff5a14",
        where="the bar over the top and down both ends; orange on the maker's picture, red-orange on real photos",
    ),
    detail=[
        "The light bar lies in a groove 2.4 mm wide that runs over the top and down both ends to 0.6 mm above the panel.",
        "The paddle stands on a round drum that fills the slot; drum and paddle tilt together.",
    ],
    motion=dict(
        kind="tilt",
        axis="x",
        positions=["HOLD (to the rear, stays)", "middle (off)", "ON (toward the player, springs back)"],
        tilt_deg=est(25, "not stated; photos show the paddle leaning far over", 10),
    ),
    refs=[
        ("SIDED", "side view of paddle and groove"),
        ("TOP", "plan"),
        ("ANGLE", "paddle, drum and light bar"),
        ("RLEVER", "a real unit, two levers pulled to ON"),
        ("T1", "from behind"),
    ],
    build=[
        "Paddle from side and front outline, corners cut slantwise.",
        "Groove with the clear bar over top and ends.",
        "Drum below, turning about an axis along the width.",
    ],
    unknown=["tilt angle of both end positions"],
)

# ---------------------------------------------------------------- 7. KEYS AND PADS
KEY, LIT, AMBER, FIRE, RED, PALE = "#1c1c1e", "#f3f1f6", "#ffa200", "#ff5010", "#ff2606", "#e6e5ee"
TAP_ = dict(kind="press", axis="z", travel_mm=est(0.4, "a tact switch below (not stated)", 0.3))
UNKEY = ["inside, switch and light guide"]


def cap(w, d, h, r=0.5, edge=0.33, side=0.48, deep=1.5):
    """key cap that stands h above the panel, its upper edge cut by edge x side"""
    return dict(inset=[[-0.03, -deep], [0, 0], [0.07, round(h - side, 2)], [0.07 + edge, h]], w=w, d=d, r=r)


CAPNOTE = "side view of the keys: sides lean in 0.07, upper edge cut 0.33 x 0.48"


def keydims(ow=None, od=None, r=1.4, **kw):
    q = dict(edge_w=s_(0.33, "slanted upper edge"), edge_h=s_(0.48, "slanted upper edge"), **kw)
    return dict(q, opening_w=ow, opening_d=od, opening_corner_r=d_(r, "opening in the panel")) if ow else q


P.part(
    "key_source",
    "FX SOURCE key, white translucent with a black window",
    "button",
    dict(w=d_(10.03, "cap"), d=d_(7.96, "cap"), h=s_(1.47, "above the panel")),
    look=dict(type="button", style="framed", light=LIT, cap_color="#141415"),
    dims=keydims(
        d_(11.57, "opening in the panel"),
        d_(9.50, "opening in the panel"),
        window_w=t_(8.41, "black window, x 8.12 to 16.53"),
        window_d=t_(6.82, "black window"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cap(10.03, 7.96, 1.47, 1.0), colour=PALE, glow=0.7),
            dict(box=[8.41, 6.82, 0.04], r=0.3, at=[0, 0, 1.45], colour="#141415"),
        ],
        c="drw",
        src="SIDED+TOP",
        tol=0.12,
        base="the panel",
    ),
    material="frosted translucent plastic, black film on top",
    colour=PALE,
    finish="unlit: light grey sides; lit: sides and letters glow white",
    light=dict(colour=LIT, where="sides and letters, white when on"),
    detail=["The lit white sides show all round the black window."],
    motion=TAP_,
    refs=[
        ("TOP", "plan, lit"),
        ("SIDED", "height and edge"),
        ("ANGLE", "lit sides at an angle"),
        ("RDISP", "a real unit from close up"),
    ],
    build=["White cap with a slanted edge.", "Black window on top with clear letters."],
    unknown=UNKEY,
)
P.part(
    "key_square",
    "Black key with lit letters",
    "button",
    dict(w=d_(13.85, "cap"), d=d_(7.96, "cap"), h=s_(1.47, "above the panel")),
    look=dict(type="button", style="transport", light="#f4f0f3", cap_color=KEY),
    dims=keydims(d_(15.39, "opening in the panel"), d_(9.50, "opening in the panel")),
    profile=dict(kind="solids", solids=[cap(13.85, 7.96, 1.47, 0.6)], c="drw", src="SIDED+TOP", tol=0.12, base="the panel"),
    material="moulded plastic, letters lit from behind",
    colour=KEY,
    finish="satin black",
    light=dict(colour="#f4f0f3", where="letters: white; AUTO glows red when it is on"),
    detail=["BACK, BROWSE, SYNC, AUTO and TAP: the same cap with another word."],
    motion=TAP_,
    refs=[("TOP", "plan"), ("SIDED", "height and edge"), ("ANGLE", "slanted edges"), ("RDISP", "BACK and BROWSE of a real unit")],
    build=["Cap with slanted upper edge, letters as a clear film."],
    unknown=UNKEY,
)
for nm, sg, say in (("key_nudge_minus", -1, "minus"), ("key_nudge_plus", 1, "plus")):
    P.part(
        nm,
        f"PHASE NUDGE {say} key, rising outward",
        "button",
        dict(w=d_(10.42, "cap"), d=d_(6.95, "cap"), h=r_(2.1, "outer end; 1.45 at the inner end", 0.2)),
        look=dict(type="button", style="transport", light="#f4f0f3", cap_color=KEY),
        dims=keydims(outer_h=r_(2.1, "outer end above the panel", 0.2), inner_h=r_(1.45, "inner end above the panel", 0.2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    pts=[
                        [sg * x, z]
                        for x, z in ([-5.21, -1.5], [-5.21, 0.95], [-4.75, 1.45], [4.3, 2.1], [5.21, 0.95], [5.21, -1.5])
                    ],
                    d=6.95,
                    within=cap(10.42, 6.95, 2.2, 0.6, 0.35, 0.9),
                )
            ],
            c="photo",
            src="REAR+TOP",
            tol=0.25,
            base="the panel",
            note="the plus key is the mirror image of the minus key",
        ),
        material="moulded plastic, sign lit from behind",
        colour=KEY,
        finish="satin black",
        light=dict(colour="#f4f0f3", where="sign, white"),
        detail=["The top slants up toward the outer end, so a finger feels the difference to RESET."],
        motion=TAP_,
        refs=[
            ("REAR", "slanted top behind the rear edge"),
            ("TOP", "plan"),
            ("TOPD", "plan as lines"),
            ("ANGLE", "both keys at an angle"),
        ],
        build=["Cap with a slanting top, higher outside.", "Mirror it for the other key."],
        unknown=UNKEY,
    )
P.part(
    "key_reset",
    "PHASE RESET key",
    "button",
    dict(w=d_(18.14, "cap"), d=d_(6.95, "cap"), h=s_(1.4, "above the panel", 0.2)),
    look=dict(type="button", style="transport", light="#f4f0f3", cap_color=KEY),
    dims=keydims(),
    profile=dict(kind="solids", solids=[cap(18.14, 6.95, 1.4, 0.4)], c="drw", src="SIDED+TOP", tol=0.15, base="the panel"),
    material="moulded plastic, letters lit from behind",
    colour=KEY,
    finish="satin black",
    light=dict(colour="#f4f0f3", where="letters, white"),
    motion=TAP_,
    refs=[("TOP", "plan"), ("REAR", "height behind the rear edge"), ("ANGLE", "at an angle")],
    build=["Cap between the two nudge keys, gaps 0.8 mm."],
    unknown=UNKEY,
)
FXK = dict(w=d_(19.37, "cap"), d=d_(8.06, "cap"))
P.part(
    "key_leverfx",
    "LEVER FX key",
    "button",
    dict(FXK, h=s_(1.47, "above the panel")),
    look=dict(type="button", style="transport", light=FIRE, cap_color=KEY),
    dims=keydims(gap=t_(0.63, "between two keys")),
    profile=dict(kind="solids", solids=[cap(19.37, 8.06, 1.47, 0.3)], c="drw", src="SIDED+TOP", tol=0.12, base="the panel"),
    material="moulded plastic, letters lit from behind",
    colour=KEY,
    finish="satin black",
    light=dict(colour=FIRE, where="letters, orange-red; the selected key blinks (manual p.25)"),
    detail=["Six in one slot: ECHO, REVERB, JUGGLE, REVERSE, SOLO, STRETCH."],
    motion=TAP_,
    refs=[("TOP", "plan"), ("SIDED", "height and edge"), ("ANGLE", "at an angle"), ("RTOP", "a real unit, lit")],
    build=["Cap with slanted upper edge.", "Six side by side, pitch 20.0 mm."],
    unknown=UNKEY,
)
P.part(
    "key_isolatefx",
    "ISOLATE FX key",
    "button",
    dict(FXK, h=s_(1.51, "above the panel")),
    look=dict(type="button", style="transport", light=AMBER, cap_color=KEY),
    dims=keydims(gap=t_(0.63, "between two keys")),
    profile=dict(kind="solids", solids=[cap(19.37, 8.06, 1.51, 0.3)], c="drw", src="SIDED+TOP", tol=0.12, base="the panel"),
    material="moulded plastic, letters lit from behind",
    colour=KEY,
    finish="satin black",
    light=dict(colour=AMBER, where="letters, amber; the selected key blinks (manual p.26)"),
    detail=["Six in one slot: TAPE ECHO, REVERB, DRIVE, FILTER, DUCKER, RHYTHM."],
    motion=TAP_,
    refs=[("TOP", "plan"), ("SIDED", "height and edge"), ("ANGLE", "at an angle"), ("RKNOB", "a real unit, lit")],
    build=["Same cap as LEVER FX, other light."],
    unknown=UNKEY,
)
P.part(
    "key_release",
    "RELEASE key, square",
    "button",
    dict(w=d_(24.44, "cap"), d=d_(24.44, "cap"), h=s_(1.52, "above the panel")),
    look=dict(type="button", style="framed", light=RED, cap_color=KEY),
    dims=dict(
        edge_w=s_(0.55, "slanted upper edge"),
        edge_h=s_(0.53, "slanted upper edge"),
        opening_w=d_(26.91, "opening in the panel"),
        opening_d=d_(26.91, "opening in the panel"),
        opening_corner_r=d_(2.24, "opening in the panel"),
        frame_outer=t_(22.46, "printed white frame"),
        frame_line=t_(0.46, "printed white frame"),
    ),
    profile=dict(
        kind="solids", solids=[cap(24.44, 24.44, 1.52, 1.4, 0.55, 0.53)], c="drw", src="SIDED+TOP", tol=0.12, base="the panel"
    ),
    material="moulded plastic, letters lit from behind",
    colour=KEY,
    finish="satin black, thin white frame",
    light=dict(colour=RED, where="letters, red"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "large key, not stated", 0.5)),
    refs=[
        ("TOP", "plan, frame, letters"),
        ("SIDED", "height and edge"),
        ("ANGLE", "at an angle"),
        ("RLEVER", "a real unit from close up"),
    ],
    build=["Square cap with rounded corners and a slanted edge.", "Thin white frame 1 mm inside the edge."],
    unknown=UNKEY,
)
ROLL_FLOOR = 2.6  # floor of the sunk field below the panel
ROLL_DOWN = est(0.7, "to be measured", 0.8)
P.part(
    "roll_frame",
    "Sunk field of the SAMPLE ROLL keys",
    "bezel",
    dict(w=d_(87.67, "outer edge"), d=d_(34.41, "outer edge"), h=est(0.05, "flush with the panel", 0.2)),
    look=dict(type="label"),
    dims=dict(
        opening_w=d_(87.67, "opening in the panel"),
        opening_d=d_(34.41, "opening in the panel"),
        opening_corner_r=d_(2.49, "opening in the panel"),
        inner_w=d_(84.72, "foot of the slanted rim"),
        inner_d=d_(31.46, "foot of the slanted rim"),
        depth=est(3.0, "to be measured", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[87.63, 34.37, 3.4], r=2.47, at=[0, 0, -3.4]),
            dict(inset=[[1.47, -2.9], [1.47, -2.6], [0, 0.0], [0, 1.0]], w=87.65, d=34.39, r=2.48, cut=True),
        ],
        c="drw",
        src="TOPD+TOP",
        tol=0.3,
        base="the panel",
    ),
    material="part of the upper shell (est)",
    colour="#1b1b1c",
    finish="matt",
    refs=[("TOPD", "both outlines"), ("TOP", "plan"), ("ANGLE", "slanted rim"), ("RSAMP", "a real unit from close up")],
    build=["Sunk field with a slanted rim 1.5 mm wide all round, corners 2.5."],
    unknown=[],
)
P.part(
    "key_roll",
    "SAMPLE ROLL key",
    "button",
    dict(
        w=d_(16.20, "cap"),
        d=d_(14.73, "cap"),
        h=est(1.9, "stands on the floor of the sunk field; top about 1.2 mm under the panel", 0.8),
    ),
    look=dict(type="button", style="transport", light=LIT, cap_color="#212123"),
    dims=dict(
        edge_w=t_(0.48, "slanted upper edge"),
        pitch_x=d_(16.80, "from key to key"),
        pitch_y=d_(15.27, "from key to key"),
        top_below_panel=ROLL_DOWN,
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 1.4], [0.48, 1.9]], w=16.2, d=14.73, r=0.25)],
        c="photo",
        src="TOP",
        tol=0.3,
        base="floor of the sunk field",
    ),
    material="moulded plastic, figures lit from behind",
    colour="#212123",
    finish="satin black",
    light=dict(colour=LIT, where="figures, white; goes out while the key is held (manual p.35)"),
    detail=["Ten keys in two rows: 1/8 1/4 1/2 1 2 and 1/6 1/3 2/3 3/4 4."],
    motion=TAP_,
    refs=[("TOP", "plan"), ("TOPD", "plan as lines"), ("ANGLE", "slanted edges"), ("RSAMP", "a real unit, lit")],
    build=["Cap with a slanted edge, ten side by side."],
    unknown=UNKEY,
)
for nm, what, code, say in (("key_overdub", "OVERDUB / DELETE", RED, "red"), ("key_hold", "HOLD / MUTE", "#faf9fa", "white")):
    P.part(
        nm,
        f"Round key {what}",
        "button",
        dict(dia=t_(12.1, "cap, 27.14 to 39.24"), h=s_(1.0, "above the panel")),
        look=dict(type="button", style="round", light=code, cap_color=KEY),
        dims=dict(
            opening_dia=t_(15.6, "upper edge of the slanted opening, 25.44 to 41.0"),
            opening_foot_dia=t_(13.45, "lower edge of the slanted opening, 26.47 to 39.93"),
            top_dia=t_(10.93, "flat top"),
            edge_h=s_(0.46, "slanted edge"),
            light_dia=t_(4.04, "round light in the middle"),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, -1.5], [6.05, -1.5], [6.05, 0.54], [5.46, 1.0], [0, 1.0]]),
                dict(cyl=[4.04, 0.04], at=[0, 0, 0.99], colour=code, glow=1.0),
                dict(rz=[[6.72, -1.3], [7.8, 0.0], [7.8, -1.6], [6.72, -1.6], [6.72, -1.3]], colour="#29292a"),
            ],
            c="photo",
            src="TOP+SIDED",
            tol=0.12,
            base="the panel",
        ),
        material="moulded plastic, clear light in the middle",
        colour=KEY,
        finish="satin black",
        light=dict(colour=code, where=f"round light in the middle, {say} when on"),
        detail=["The opening is a slanted ring 1.1 mm wide; a dark gap of 0.7 mm runs round the cap."],
        motion=TAP_,
        refs=[
            ("TOP", "rings and light"),
            ("SIDED", "height and edge"),
            ("ANGLE", "at an angle"),
            ("RSAMP", "a real unit from close up"),
        ],
        build=["Turned cap with a slanted edge.", f"Round {say} light, dia 4."],
        unknown=UNKEY,
    )
P.part(
    "pad",
    "SAMPLE TRIGGER pad, white rim and black window",
    "pad",
    dict(w=s_(17.54, "side view at the panel", 0.25), d=s_(17.54, "side view at the panel", 0.25), h=s_(2.04, "above the panel")),
    look=dict(type="performance_pad", unlit="#c9c8d0", lit=LIT, cap_color="#141415"),
    dims=dict(
        opening_w=t_(18.94, "opening in the panel"),
        opening_d=t_(18.96, "opening in the panel"),
        opening_corner_r=d_(1.4, "opening in the panel", 0.4),
        window_w=t_(15.92, "black window"),
        window_d=t_(15.89, "black window"),
        edge_r=s_(0.5, "rounded upper edge"),
        corner_r=t_(1.6, "seen from above", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[-0.1, -1.6], [0, 0], [0.03, 1.55], [0.17, 1.9], [0.5, 2.04]],
                w=17.54,
                d=17.54,
                r=1.6,
                colour=PALE,
                glow=0.8,
            ),
            dict(box=[15.92, 15.89, 0.04], r=0.25, at=[0, 0, 2.02], colour="#141415"),
        ],
        c="drw",
        src="SIDED+TOP",
        tol=0.2,
        base="the panel",
    ),
    material="translucent white rubber or plastic, black film on top",
    colour=PALE,
    finish="unlit: pale grey rim; lit: the rim glows white",
    light=dict(colour=LIT, where="the rim round the window and the letter, white; blinks when a slot is chosen (manual p.50)"),
    detail=["A small letter A to D in the upper left corner of the window."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "not stated", 0.5)),
    refs=[
        ("TOP", "plan, lit"),
        ("SIDED", "height and rounded edge"),
        ("ANGLE", "lit rims at an angle"),
        ("RPAD", "a real unit from very close"),
        ("RSAMP", "a real unit"),
    ],
    build=["Translucent block with a rounded edge.", "Black window 15.9 square on top."],
    unknown=UNKEY,
)
P.part(
    "slide_bed",
    "Sunk bed of the DRY / MUTE switch",
    "bezel",
    dict(w=t_(14.85, "x 312.6 to 327.45"), d=t_(7.8, "136.85 to 144.65"), h=est(0.05, "flush with the panel", 0.2)),
    look=dict(type="label"),
    dims=dict(
        opening_w=t_(14.85, "opening in the panel"),
        opening_d=t_(7.8, "opening in the panel"),
        opening_corner_r=t_(1.35, "opening in the panel", 0.2),
        depth=est(2.0, "to be measured", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.8, 7.75, 3.0], r=1.33, at=[0, 0, -3.0]),
            dict(inset=[[0.55, -2.0], [0.1, 0], [0.1, 1]], w=14.8, d=7.75, r=1.33, cut=True),
        ],
        c="photo",
        src="TOP",
        tol=0.3,
        base="the panel",
    ),
    material="part of the upper shell (est)",
    colour="#1a1a1b",
    finish="matt",
    refs=[("TOP", "plan"), ("RELD", "drawing of the section"), ("ANGLE", "at an angle"), ("RLEVER", "a real unit from close up")],
    build=["Sunk bed with rounded corners; the cap slides in it."],
    unknown=[],
)
P.part(
    "slide_cap",
    "Cap of the DRY / MUTE switch",
    "switch",
    dict(w=t_(9.05, "x 317.0 to 326.05"), d=t_(5.6, "137.9 to 143.5"), h=s_(4.06, "above the panel")),
    look=dict(type="switch", style="slide", cap_color="#1c1c1e"),
    dims=dict(
        top_w=t_(3.45, "flat top, x 319.65 to 323.1"),
        top_d=t_(4.55, "flat top, 138.42 to 142.97"),
        ribs=t_(2, "count: two fine dark grooves across the top, 0.8 mm apart", 0),
        rib_len=t_(3.6, "grooves"),
        positions=2,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-4.5, -1.9], [-4.5, 0.4], [-1.75, 3.9], [-1.5, 4.06], [1.5, 4.06], [1.75, 3.9], [4.5, 0.4], [4.5, -1.9]],
                d=12,
                within=dict(pts=[[-2.8, -2.0], [-2.3, 3.7], [-2.05, 4.06], [2.05, 4.06], [2.3, 3.7], [2.8, -2.0]], d=20, turn=90),
            ),
            dict(box=[0.3, 3.6, 0.5], at=[-0.35, 0, 3.75], cut=True),
            dict(box=[0.3, 3.6, 0.5], at=[0.42, 0, 3.75], cut=True),
        ],
        c="drw",
        src="SIDED+TOP",
        tol=0.25,
        base="the panel",
    ),
    material="moulded plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=t_(3.0, "from dot to dot of the print", 0.3), positions=["DRY", "MUTE"]),
    refs=[("TOP", "plan, at MUTE"), ("SIDED", "side view"), ("ANGLE", "slanted sides"), ("RLEVER", "a real unit from close up")],
    build=["Roof-shaped cap: long slanted sides left and right, steep sides front and rear.", "Two fine grooves across the top."],
    unknown=["how deep the grooves are"],
)
P.part(
    "row_floor",
    "Dark floor under a row of six keys",
    "bezel",
    dict(w=d_(120.9, "inside the slot", 0.2), d=d_(9.45, "inside the slot", 0.2), h=est(0.05, "lies deep in the slot", 0.2)),
    look=dict(type="label"),
    dims=dict(
        opening_w=d_(120.98, "slot in the panel"),
        opening_d=d_(9.52, "slot in the panel"),
        opening_corner_r=d_(0.5, "slot in the panel", 0.3),
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[120.9, 9.45, 0.2], at=[0, 0, -1.7])], c="drw", src="TOPD", tol=0.2, base="the panel"
    ),
    material="inner frame, plastic (est)",
    colour="#0b0b0c",
    finish="matt",
    refs=[("TOPD", "slot as a line"), ("TOP", "slot"), ("ANGLE", "dark gap at both ends")],
    build=["One long slot for six keys; dark inside."],
    unknown=["real depth"],
)
P.part(
    "phase_floor",
    "Dark floor under the PHASE keys",
    "bezel",
    dict(
        w=d_(46.15, "inside the opening", 0.2), d=d_(9.4, "inside the opening", 0.2), h=est(0.05, "lies deep in the opening", 0.2)
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=d_(46.23, "opening in the panel"),
        opening_d=d_(9.46, "opening in the panel"),
        opening_corner_r=d_(1.4, "opening in the panel"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[46.15, 9.4, 0.2], r=1.3, at=[0, 0, -1.7])],
        c="drw",
        src="TOPD",
        tol=0.2,
        base="the panel",
    ),
    material="inner frame, plastic (est)",
    colour="#0b0b0c",
    finish="matt",
    refs=[("TOPD", "opening as a line"), ("TOP", "opening"), ("ANGLE", "dark gap round the three keys")],
    build=["One opening for three keys; dark inside."],
    unknown=["real depth"],
)

# ---------------------------------------------------------------- 8. REAR. Own axes: x to the right as seen from behind, y down, height out of the panel
PN = 2.0  # thickness of the panel piece; sockets start at its outer face
P.part(
    "jack",
    "6.3 mm jack socket",
    "socket",
    dict(
        dia=r_(11.0, "black nose, z 14.35 to 25.36", 0.15),
        protrude=est(1.0, "to be measured; it does not reach beyond the corner posts", 0.8),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        ring_dia=r_(9.05, "gold ring"),
        bore=r_(6.33, "bore"),
        nose_w=r_(11.85, "black nose at its widest, x 300.06 to 311.93"),
        flats=r_(2, "count: the nose is cut flat above and below", 0),
        panel_hole=r_(12.7, "round recess in the panel with a fine bright edge", 0.2),
    ),
    standard="jack-6.35-panel",
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[4.5, -1.0], [5.92, -1.0], [5.92, 0.7], [5.6, 1.0], [4.5, 1.0], [4.5, -1.0]],
                within=dict(box=[14, 11.0, 20], at=[0, 0, -10]),
            ),
            dict(
                rz=[[3.17, -1.0], [4.52, -1.0], [4.52, 0.95], [4.2, 1.1], [3.6, 1.1], [3.17, 0.6], [3.17, -1.0]],
                colour="#d9b357",
                metal=True,
            ),
            dict(cyl=[6.4, 0.2], at=[0, 0, -1.0], colour="#0a0805"),
            dict(cyl=[12.6, 0.1], at=[0, 0, -1.6], colour="#0b0b0c"),
        ],
        c="photo",
        src="REAR",
        tol=0.15,
        base="outer face of the rear panel",
    ),
    material="black moulded body, gold plated ring",
    colour="#141415",
    finish="satin black, polished gold ring",
    detail=["OUTPUT and INPUT, right and left channel: unbalanced (TS), manual p.9."],
    refs=[
        ("REAR", "four sockets"),
        ("REARD", "the same as lines"),
        ("XRAY", "jack bodies inside"),
        ("RREAR", "a real unit"),
        ("T1", "how far they stand out"),
    ],
    build=["Black sleeve with a flat above and below.", "Gold ring at the mouth, bore 6.3, dark inside."],
    unknown=["contacts inside"],
)
P.part(
    "slide_rear",
    "CONNECTION slide switch, three positions",
    "switch",
    dict(
        dia=r_(4.1, "round stem"),
        h=est(1.6, "stands in a recess", 0.8),
        w=r_(4.1, "round stem"),
        hgt=r_(4.1, "round stem"),
        protrude=est(0.4, "about flush with the panel", 0.8),
    ),
    look=dict(type="switch", style="slide", cap_color="#3a3a3c"),
    dims=dict(
        recess_w=r_(10.2, "x 203.4 to 213.6"),
        recess_h=r_(5.5, "z 14.6 to 20.06"),
        recess_r=r_(1.4, "corners", 0.2),
        rim_dia=r_(4.1, "stem"),
        top_dia=r_(3.2, "flat of the stem", 0.3),
        positions=3,
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.4, 5.7, 0.2], r=1.4, at=[0, 0, -1.8], colour="#131314"),
            dict(rz=[[0, -1.7], [2.05, -1.7], [2.05, 0.1], [1.6, 0.4], [0, 0.4]]),
        ],
        c="photo",
        src="REAR",
        tol=0.2,
        base="outer face of the rear panel",
    ),
    material="moulded plastic",
    colour="#3a3a3c",
    finish="satin dark grey",
    motion=dict(
        kind="slide", axis="x", travel_mm=est(5.0, "stem 4.1 in a recess 10.2 wide", 1.0), positions=["CDJ", "SEND/RETURN", "MST"]
    ),
    refs=[("REAR", "stem in the middle position"), ("REARD", "the same as lines"), ("RREAR", "a real unit")],
    build=["Recess with round corners, a short round stem in it, middle position."],
    unknown=["depth of the recess"],
)
RJ_IN = [
    (-7.25, 3.65),
    (-7.25, 0.55),
    (-6.05, 0.55),
    (-6.05, -1.35),
    (-4.15, -1.35),
    (-4.15, -2.6),
    (-3.05, -2.6),
    (-3.05, -3.85),
    (3.05, -3.85),
    (3.05, -2.6),
    (4.15, -2.6),
    (4.15, -1.35),
    (6.05, -1.35),
    (6.05, 0.55),
    (7.25, 0.55),
    (7.25, 3.65),
    (6.05, 3.65),
    (6.05, 6.05),
    (-6.05, 6.05),
    (-6.05, 3.65),
]
jz = lambda z: round(22.3 - z, 3)
P.part(
    "rj45",
    "LINK socket (RJ45) in a black frame",
    "socket",
    dict(
        w=r_(22.0, "frame, x 131.4 to 153.4"),
        hgt=r_(23.8, "frame, z 10.4 to 34.2"),
        protrude=est(0.1, "about flush with the panel", 0.5),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        frame_r=r_(1.3, "corners of the frame", 0.3),
        inner_w=r_(19.0, "inner opening of the frame", 0.3),
        inner_h=r_(21.2, "inner opening, z 12.0 to 33.2", 0.3),
        socket_w=r_(16.64, "white face, x 133.93 to 150.57"),
        socket_h=r_(13.35, "white face, z 13.53 to 26.86"),
        contacts=r_(8, "count", 0),
        contact_pitch=r_(1.2, "gold contacts"),
    ),
    standard="rj45-jack",
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 22.0, 23.8, 1.3), holes=[rrect(0, jz(22.6), 19.0, 21.2, 0.3)], h=1.7, at=[0, 0, -1.6]),
            dict(box=[19.6, 21.8, 0.2], at=[0, jz(22.6), -5.0], colour="#0c0c0d"),
            dict(box=[19.0, 6.2, 0.3], at=[0, jz(30.0), -2.4], colour="#202022"),
            dict(
                xy=rrect(0.25, jz(20.2), 16.64, 13.35, 0.2),
                holes=[[[x + 0.25, y + jz(21.4)] for x, y in RJ_IN]],
                h=3.0,
                at=[0, 0, -4.8],
                colour="#e8e8e6",
            ),
            dict(box=[13.5, 9.5, 0.1], at=[0.25, jz(20.5), -4.8], colour="#3a3a3c"),
        ]
        + [dict(box=[0.45, 1.6, 0.1], at=[round(-4.2 + 1.2 * i + 0.4, 2), jz(17.3), -4.68], colour="#c9a233") for i in range(8)],
        c="photo",
        src="REAR",
        tol=0.25,
        base="outer face of the rear panel",
    ),
    material="black plastic frame, light plastic or metal socket body",
    colour="#1b1b1c",
    finish="satin black frame; the socket looks white on the render and like bare metal on real photos",
    refs=[("REAR", "plan"), ("REARD", "the same as lines"), ("RSOCK", "a real unit with a plug in it"), ("RREAR", "a real unit")],
    build=["Frame let into the panel, the socket sits lower in it, latch side up.", "Eight gold contacts below."],
    unknown=["how deep the socket sits in the frame"],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=r_(14.35, "shell, x 106.03 to 120.38"),
        hgt=r_(7.0, "shell, z 13.77 to 20.77"),
        protrude=est(0.1, "about flush with the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        opening_in_panel_w=r_(15.15, "x 105.63 to 120.78"),
        opening_in_panel_h=r_(7.6, "z 13.75 to 21.36"),
        tongue_w=r_(10.9, "contact tongue", 0.3),
        tongue_h=r_(1.9, "contact tongue, in the upper half", 0.3),
    ),
    standard="usb-a-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0.28, 14.35, 7.0, 0.4),
                holes=[rrect(0, 0.28, 12.9, 5.4, 0.2)],
                h=1.6,
                at=[0, 0, -1.6],
                colour="#d6d6d4",
                metal=True,
            ),
            dict(box=[13.2, 5.8, 0.1], at=[0, 0.28, -1.6], colour="#0a0a0b"),
            dict(box=[10.9, 1.9, 1.2], at=[-0.4, -0.75, -1.5], colour="#2c2c2e"),
        ],
        c="photo",
        src="REAR",
        tol=0.15,
        base="outer face of the rear panel",
    ),
    material="tinned steel shell, black insert",
    colour="#d6d6d4",
    finish="bright metal",
    refs=[("REAR", "plan"), ("REARD", "the same as lines"), ("RSOCK", "a real unit from close up"), ("HOOKD", "at an angle")],
    build=["Metal shell in a rounded opening, dark tongue in its upper half."],
    unknown=["depth"],
)
P.part(
    "usb_c",
    "USB type C socket in a sunk black field",
    "socket",
    dict(
        w=r_(14.94, "sunk field, x 77.55 to 92.49"), hgt=r_(10.24, "sunk field, z 9.8 to 20.04"), protrude=est(0.0, "sunk", 0.5)
    ),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        field_r=r_(3.3, "corners of the field", 0.3),
        shell_w=r_(9.02, "metal shell"),
        shell_h=r_(3.23, "metal shell"),
        shell_line=r_(0.35, "metal edge", 0.08),
        hole_w=r_(10.1, "black opening in the field"),
        hole_h=r_(4.2, "black opening in the field"),
    ),
    standard="usb-c-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.94, 10.24, 0.4], r=3.3, at=[0, 0, -1.7]),
            dict(box=[10.1, 4.2, 0.03], r=1.4, at=[0, 0, -1.3], colour="#040404"),
            dict(
                xy=rrect(0, 0, 9.02, 3.23, 1.55),
                holes=[rrect(0, 0, 8.3, 2.5, 1.2)],
                h=0.6,
                at=[0, 0, -1.3],
                colour="#dcdcdc",
                metal=True,
            ),
            dict(box=[6.4, 0.6, 0.1], r=0.2, at=[0, 0, -1.27], colour="#4a5056"),
        ],
        c="photo",
        src="REAR",
        tol=0.15,
        base="outer face of the rear panel",
    ),
    material="steel shell, black plastic",
    colour="#1b1b1c",
    finish="satin black field, bright metal edge",
    detail=["USB for MULTI I/O has a white ring round the field, USB for power an orange one (print)."],
    refs=[
        ("REAR", "both sockets"),
        ("REARD", "the same as lines"),
        ("RSOCK", "a real unit with plugs"),
        ("HOOKD", "at an angle"),
    ],
    build=["Sunk field with round corners.", "Narrow opening with the metal shell in it."],
    unknown=["depth of the field"],
)
P.part(
    "power",
    "Power button, round",
    "switch",
    dict(
        dia=r_(8.35, "x 48.71 to 56.95"),
        h=est(2.0, "to be measured", 1.0),
        w=r_(8.35, "round button"),
        hgt=r_(8.5, "z 27.45 to 35.97"),
        protrude=t_(1.4, "its face ends 0.16 mm behind the foot line of the rear wall, seen square from above", 0.8),
    ),
    look=dict(type="switch", style="push", cap_color="#2c2c2e"),
    dims=dict(
        top_dia=r_(7.4, "flat face", 0.3),
        gap_dia=r_(11.32, "black gap round the button"),
        rim_dia=r_(13.6, "slanted ring in the panel, x 45.92 to 59.71", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.3, 0.1], at=[0, 0, -1.6], colour="#060606"),
            dict(rz=[[0, -1.5], [4.17, -1.5], [4.17, 1.0], [3.7, 1.4], [0, 1.4]]),
            dict(rz=[[5.66, 0.0], [6.8, 0.0], [6.8, 0.06], [5.66, 0.06], [5.66, 0.0]], colour="#29292b"),
        ],
        c="photo",
        src="REAR+TOP",
        tol=0.4,
        base="outer face of the rear panel",
    ),
    material="moulded plastic",
    colour="#2c2c2e",
    finish="satin, a shade lighter than the panel",
    motion=dict(kind="press", axis="out of the panel", travel_mm=est(1.5, "not stated", 1.0)),
    refs=[
        ("REAR", "plan"),
        ("TOP", "its face stands out behind the rear edge"),
        ("HOOKD", "at an angle"),
        ("RSOCK", "a real unit from close up"),
    ],
    build=["Round button with a rounded edge in a round opening with a slanted rim."],
    unknown=["travel"],
)
HX, HZ = 25.5, 27.7
HK = [
    [-8.8, HZ - 16.0],
    [-8.8, HZ - 20.0],
    [-8.47, HZ - 20.0],
    [-8.47, HZ - 28.5],
    [-5.4, HZ - 37.9],
    [-4.4, HZ - 38.7],
    [4.4, HZ - 38.7],
    [5.4, HZ - 37.9],
    [8.47, HZ - 28.5],
    [8.47, HZ - 20.0],
    [8.8, HZ - 20.0],
    [8.8, HZ - 16.0],
]
# side view read off the drawing: [mm down the leaning rear wall from the rear edge, mm square behind the line of that wall]
HOOK_S = [
    [17.77, 0],
    [16.73, 3.7],
    [16.93, 6.43],
    [17.13, 6.77],
    [17.33, 6.88],
    [17.53, 6.9],
    [34.78, 6.0],
    [35.35, 5.89],
    [35.72, 5.69],
    [37.96, 3.18],
    [38.12, 2.92],
    [38.2, 2.64],
    [38.23, 2.27],
    [38.07, 0.07],
]
HOOK_T = [
    [19.24, 0],
    [20.29, 2.46],
    [20.45, 2.75],
    [20.87, 3.19],
    [21.37, 3.48],
    [21.8, 3.61],
    [22.3, 3.65],
    [26.72, 3.42],
    [27.45, 3.27],
    [28.06, 3.03],
    [28.68, 2.64],
    [29.24, 2.04],
    [29.48, 1.65],
    [29.68, 1.2],
    [29.82, 0.67],
    [29.91, 0.07],
]
SK, D0 = float(SUNK), (54.97 - HZ) / COS
side_ = (
    lambda L, floor: [[round(L[0][0] - D0, 3), floor]]
    + [[round(a - D0, 3), round(b + SK, 3)] for a, b in L]
    + [[round(L[-1][0] - D0, 3), floor]]
)
P.part(
    "hook",
    "Cord hook",
    "other",
    dict(
        w=r_(17.6, "x 16.7 to 34.3 at its foot"),
        hgt=r_(21.3, "z 17.1 to 38.4"),
        h=s_(6.9 + SK, "outer face 6.9 behind the line of the rear wall, plus the depth of the panel behind that line", 0.4),
    ),
    look=dict(type="other"),
    dims=dict(
        top_w=r_(8.8, "upper edge between the corner bends", 0.5),
        full_w=r_(16.94, "x 16.97 to 33.95 below z 28.5"),
        behind_wall_line=t_(6.74, "seen square from above; the drawing of the end says 6.9", 0.2),
        tunnel=dict(
            z0=s_(25.1, "hole for the cords"),
            z1=s_(35.75, "hole for the cords"),
            behind_wall_line=s_(3.65, "farthest place of the hole"),
        ),
        outer_wall_t=s_(3.0, "wall outside the cords"),
        screw_pocket=dict(w=r_(8.85, "x 21.1 to 29.95, open below"), top_z=r_(26.1, "round upper end")),
        side_outline=[[round(54.97 - a * COS, 2), b] for a, b in HOOK_S],
        cord_hole=[[round(54.97 - a * COS, 2), b] for a, b in HOOK_T],
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=side_(HOOK_S, 0.0), d=17.6, turn=90, within=dict(xy=HK, h=30, at=[0, 0, -5])),
            dict(pts=side_(HOOK_T, -1.0), d=40, turn=90, cut=True),
            dict(cyl=[8.85, 12], at=[0, round(HZ - 21.67, 2), 1.6 + SK - 1.2], cut=True),
            dict(box=[8.85, 9, 12], at=[0, round(HZ - 17.17, 2), 1.6 + SK - 1.2], cut=True),
        ],
        c="drw",
        src="SIDED+REAR",
        tol=0.4,
        base="outer face of the rear panel",
    ),
    material="moulded plastic",
    colour="#232325",
    finish="fine matt grain",
    detail=[
        "Both cords of the USB-C sockets run through the hole behind its thick outer wall.",
        "Fixed with one screw in a round pocket that is open below.",
    ],
    refs=[
        ("SIDED", "side view with the hole for the cords"),
        ("REAR", "front view"),
        ("HOOKD", "with cords"),
        ("T6", "from above"),
        ("RHOOK", "a real unit in use"),
    ],
    build=[
        "Pull the side outline over the width, cut it with the front outline.",
        "Cut the hole for the cords from side to side.",
        "Cut the screw pocket.",
    ],
    unknown=["how it is keyed into the panel", "depth of the screw pocket"],
)
P.part(
    "screw_hook",
    "Screw of the cord hook",
    "screw",
    dict(dia=r_(5.2, "head", 0.2), h=est(1.6, "pan head of an M3 screw", 0.5)),
    look=dict(type="other"),
    dims=dict(cross_w=r_(0.7, "cross slot", 0.15), cross_len=r_(2.8, "cross slot", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.55, 0], [2.6, 0.2], [2.6, 0.9], [2.1, 1.35], [1.2, 1.55], [0, 1.6]])] + CROSS(2.8, 0.7, 0.8),
        c="photo",
        src="REAR",
        tol=0.25,
        base="floor of the pocket",
    ),
    material="blackened steel",
    colour="#2a2a2c",
    finish="satin black",
    refs=[("REAR", "in the pocket"), ("RSOCK", "a real unit from close up"), ("HOOKD", "at an angle")],
    build=["Domed head with a cross slot."],
    unknown=["thread and length"],
)
P.part(
    "adaptor",
    "Power adaptor with USB-C cable (loose, in the box)",
    "other",
    dict(
        w=est(75, "only seen at an angle beside the carton", 20),
        d=est(75, "only seen at an angle beside the carton", 20),
        h=est(30, "only seen at an angle beside the carton", 8),
    ),
    look=dict(type="other"),
    material="black plastic",
    colour="#1a1a1b",
    finish="matt black",
    detail=[
        "Model FSP045-A2CR3: 5 V 3 A, 9 V 3 A, 12 V 3 A, 15 V 3 A, 20 V 2.25 A over USB type C (manual p.58 and p.60).",
        "Comes with a mains cord for the country.",
    ],
    refs=[("BOX", "adaptor and mains cord in the carton"), ("SPEC2", "type and ratings")],
    build=["Leave it off in the normal view."],
    unknown=["size: no measured source was found"],
)

# ---------------------------------------------------------------- 9. PLACES, case
OUT = (0, -COS, SIN)  # direction out of the leaning rear panel
RP = lambda z, out=0.0: round(
    WALL(z) + SK / COS - out * COS, 2
)  # outer face of the rear panel at a height, or a place so many mm in front of it
P.place(
    "upper_shell",
    "upper_shell",
    t_(170.0, "middle of the case", 0.05),
    s_(CY, "middle of the case with its leaning rear wall"),
    s_(Z_UP, "seam at the front"),
)
P.place(
    "lower_shell",
    "lower_shell",
    t_(170.0, "middle of the case", 0.05),
    s_(CY, "middle of the case with its leaning rear wall"),
    s_(Z_LO, "underside", 0.15),
)
P.place("top_cover", "top_cover", 170.0, 95.0, round(float(H) - 2.5, 2), parent="upper_shell")
P.place(
    "glass_panel",
    "glass_panel",
    t_(GX, "middle of the outline"),
    t_(Y(GS), "middle of the outline"),
    -0.06,
    on_top=True,
    parent="top_cover",
)
P.place(
    "bottom_plate",
    "bottom_plate",
    r_(BX, "middle of its width"),
    s_(BY, "middle of its depth", 0.2),
    s_(2.12, "its underside", 0.15),
    parent="lower_shell",
)
for n, x, y in (
    ("rear_left", 40.0, 27.75),
    ("rear_right", 300.0, 27.75),
    ("front_left", 40.0, 177.9),
    ("front_right", 300.0, 177.9),
):
    P.place("foot", f"foot_{n}", r_(x, "middle, seen from behind"), s_(y, "middle, seen from the end"), 0, parent="bottom_plate")
P.place(
    "foot_mid",
    "foot_middle",
    r_(170.0, "middle, seen from behind"),
    s_(87.75, "middle, seen from the end"),
    0.80,
    parent="bottom_plate",
)
P.place(
    "rear_plate",
    "rear_plate",
    r_(RX, "middle of its width"),
    RP(RZ, -2.0),
    r_(RZ, "middle of its height"),
    axis=OUT,
    parent="lower_shell",
)
for n, x in SCREWS_R.items():
    P.place(
        "screw_rear",
        f"screw_rear_{n}",
        r_(x, "middle of the head"),
        RP(26.2),
        r_(26.2, "middle of the head"),
        axis=OUT,
        parent="rear_plate",
    )
P.place("hook", "rear.hook", r_(HX, "middle of its width"), RP(HZ), r_(HZ, "middle of its height"), axis=OUT, parent="rear_plate")
P.place(
    "screw_hook",
    "screw_hook",
    r_(25.5, "middle of the head"),
    RP(21.2, 0.4 + SK),
    r_(21.2, "middle of the head"),
    axis=OUT,
    parent="rear.hook",
)
P.place("adaptor", "adaptor", -70, 80, 0, shown=False, note="supplied loose with a mains cord; stands beside the unit")
P.put(
    "lock_slot",
    "right.lock",
    (s_(35.14, "middle"), s_(25.2, "middle")),
    "right",
    "Security lock slot",
    face="right",
    manual_ref="manual p.11",
)


# ---------------------------------------------------------------- 10. PLACES, controls on the top (s = mm square onto the panel from its rear edge)
def ctl(part, id, x, s, name, src=t_, **kw):
    P.put(
        part,
        id,
        (src(x, "middle"), src(Y(s), "middle; read square onto the panel and turned into plan")),
        id.split(".")[0],
        name,
        **{k: v for k, v in kw.items() if v is not None},
    )


ctl("display", "display.screen", 58.58, 41.24, "Colour display", manual_ref="manual p.12")
ctl("key_square", "display.back", 112.43, 21.83, "Back", label="BACK", cap_text="BACK", manual_ref="manual p.12")
ctl(
    "key_square",
    "display.browse",
    131.50,
    21.83,
    "Browse / utility settings",
    label="BROWSE",
    cap_text="BROWSE",
    sublabel="UTILITY",
    manual_ref="manual p.12",
)
ctl("encoder_knob", "global.encoder", 121.97, 46.80, "Multi encoder: turn and press", manual_ref="manual p.21")
ctl(
    "key_source",
    "global.source_input",
    12.31,
    29.95,
    "FX SOURCE INPUT: effects on the input signal",
    label="INPUT",
    cap_text="INPUT",
    group_label="FX SOURCE",
    manual_ref="manual p.21",
)
ctl(
    "key_source",
    "global.source_smplr",
    12.31,
    49.88,
    "FX SOURCE SMPLR: effects on the sampler",
    label="SMPLR",
    cap_text="SMPLR",
    group_label="FX SOURCE",
    manual_ref="manual p.21",
)
ctl("key_square", "global.beat_sync", 169.05, 21.83, "Beat sync", label="SYNC", cap_text="SYNC", manual_ref="manual p.21")
ctl(
    "key_square",
    "global.auto",
    188.17,
    21.83,
    "Auto BPM / wake up",
    label="AUTO",
    cap_text="AUTO",
    sublabel="WAKE UP",
    light="#ff2606",
    manual_ref="manual p.21",
)
ctl("key_square", "global.tap", 207.29, 21.83, "Tap tempo", label="TAP", cap_text="TAP", manual_ref="manual p.21")
ctl(
    "key_nudge_minus",
    "global.phase_minus",
    230.22,
    22.04,
    "Phase nudge minus",
    label="\u2212",
    cap_text="\u2212",
    group_label="PHASE",
    manual_ref="manual p.21",
)
ctl(
    "key_reset",
    "global.phase_reset",
    246.25,
    22.04,
    "Phase reset",
    label="RESET",
    cap_text="RESET",
    group_label="PHASE",
    manual_ref="manual p.21",
)
ctl(
    "key_nudge_plus",
    "global.phase_plus",
    262.38,
    22.04,
    "Phase nudge plus",
    label="+",
    cap_text="+",
    group_label="PHASE",
    manual_ref="manual p.21",
)
P.place(
    "phase_floor",
    "global.phase_floor",
    d_(246.30, "middle of the opening"),
    d_(Y(22.04), "middle of the opening"),
    0.0,
    on_top=True,
    parent="top_cover",
)
ctl(
    "knob_small",
    "global.echo_time",
    290.76,
    22.00,
    "Echo time",
    label="ECHO TIME",
    scale=dict(dots=6, r_mm=9.0, dot_mm=1.13, from_deg=210, to_deg=150, words=["1/16", "1/8", "1/4", "1/2", "3/4", "1/1"]),
    manual_ref="manual p.21",
)
for row, sname, ss, part, names in (
    ("lever_fx", "LEVER FX", 55.43, "key_leverfx", ("ECHO", "REVERB", "JUGGLE", "REVERSE", "SOLO", "STRETCH")),
    ("isolate_fx", "ISOLATE FX", 176.44, "key_isolatefx", ("TAPE ECHO", "REVERB", "DRIVE", "FILTER", "DUCKER", "RHYTHM")),
):
    P.place(
        "row_floor",
        f"{row}.floor",
        d_(222.64, "middle of the slot"),
        d_(Y(ss), "middle of the slot"),
        0.0,
        on_top=True,
        parent="top_cover",
    )
    for i, w in enumerate(names):
        ctl(
            part,
            f"{row}.{w.lower().replace(' ', '_')}",
            round(172.64 + 20.0 * i, 2),
            ss,
            f"{sname} button {w}",
            src=d_,
            label=w,
            cap_text=w,
            group_label=sname,
            manual_ref="manual p.25",
        )
    ctl(
        "knob_small",
        f"{row}.sub_parameter",
        320.02,
        62.12 if row == "lever_fx" else 169.90,
        f"{sname} sub parameter",
        label="SUB PARAMETER",
        scale=dict(ticks_deg=[210, 0, 150]),
        manual_ref="manual p.25",
    )
for n, w, xl, xk in (("low", "LOW", 165.69, 165.75), ("mid", "MID", 222.68, 222.70), ("hi", "HI", 279.68, 279.70)):
    P.place(
        "lever_frame",
        f"lever_fx.{n}_slot",
        t_(xl, "middle of the slot"),
        t_(Y(89.57), "middle of the slot"),
        0.0,
        on_top=True,
        parent="top_cover",
    )
    ctl(
        "lever",
        f"lever_fx.{n}",
        xl,
        90.80,
        f"LEVER FX lever {w}",
        label=w,
        sublabel="ON",
        hold_label="HOLD",
        group_label="LEVER FX",
        manual_ref="manual p.25",
    )
    ctl(
        "knob_isolate",
        f"isolate_fx.{n}",
        xk,
        140.73,
        f"ISOLATE FX knob {w}",
        label=w,
        group_label="ISOLATE FX",
        scale=dict(arcs_deg=[[4.3, 47.6], [52.3, 98.0], [101.6, 148.5]], both_sides=True, r_outer=14.4, line_mm=0.75),
        manual_ref="manual p.25",
    )
ctl(
    "key_release",
    "release_echo.release",
    320.0,
    114.5,
    "Release",
    label="RELEASE",
    cap_text="RELEASE",
    group_label="RELEASE ECHO",
    manual_ref="manual p.32",
)
P.place(
    "slide_bed", "release_echo.switch_bed", t_(320.02, "middle"), t_(Y(140.75), "middle"), 0.0, on_top=True, parent="top_cover"
)
ctl(
    "slide_cap",
    "release_echo.switch",
    321.5,
    140.70,
    "Release echo switch DRY / MUTE, shown at MUTE",
    label="DRY / MUTE",
    manual_ref="manual p.32",
)
P.place("roll_frame", "sampler.roll_field", d_(58.22, "middle"), d_(Y(108.01), "middle"), 0.0, on_top=True, parent="top_cover")
ROLL = ((100.37, ("1/8", "1/4", "1/2", "1", "2")), (115.64, ("1/6", "1/3", "2/3", "3/4", "4")))
for ss, words in ROLL:
    for x, w in zip((24.63, 41.43, 58.22, 75.02, 91.81), words):
        ctl(
            "key_roll",
            f"sampler.roll_{w.replace('/', '_')}",
            x,
            ss,
            f"Sample roll {w} beat",
            src=d_,
            label=w,
            cap_text=w,
            group_label="SAMPLE ROLL",
            z_base=round(float(H) - ROLL_FLOOR, 2),
            manual_ref="manual p.35",
        )
ctl(
    "key_overdub",
    "sampler.overdub",
    33.2,
    144.4,
    "Overdub / delete",
    label="OVERDUB",
    sublabel="DELETE",
    manual_ref="manual p.35",
)
ctl("key_hold", "sampler.hold", 83.2, 144.4, "Hold / mute", label="HOLD", sublabel="MUTE", manual_ref="manual p.35")
for x, w in zip((24.48, 47.05, 69.62, 92.20), "ABCD"):
    ctl(
        "pad",
        f"sampler.trigger_{w.lower()}",
        x,
        172.80,
        f"Sample trigger pad {w}",
        label=w,
        cap_text=w,
        group_label="SAMPLE TRIGGER",
        manual_ref="manual p.35",
    )
ctl(
    "selector_knob",
    "sampler.color_fx_select",
    122.05,
    97.72,
    "Sampler color FX selector, shown at DECAY",
    rot_deg=45,
    label="SAMPLER COLOR FX",
    positions=["ECHO", "SPACE", "FILTER", "PITCH", "DECAY", "SWING"],
    manual_ref="manual p.35",
)
ctl(
    "knob_small",
    "sampler.color_fx",
    121.97,
    129.80,
    "Sampler color FX amount",
    label="SAMPLER COLOR FX",
    manual_ref="manual p.35",
)
ctl(
    "knob_small",
    "sampler.volume",
    121.97,
    169.76,
    "Sampler volume",
    label="SAMPLER VOLUME",
    scale=dict(ticks_deg=[210, 150]),
    manual_ref="manual p.35",
)


# ---------------------------------------------------------------- 11. PLACES, rear (x as on the top, z above the desk)
def rear(part, id, x, z, name, **kw):
    P.put(
        part,
        f"rear.{id}",
        (r_(x, "middle"), r_(z, "middle")),
        "rear",
        name,
        face="rear",
        face_y=RP(z),
        tilt_deg=-LEAN,
        **{k: v for k, v in kw.items() if v is not None},
    )


for n, x, w, g in (
    ("out_r", 306.03, "R", "OUTPUT"),
    ("out_l", 286.0, "L", "OUTPUT"),
    ("in_r", 262.1, "R", "INPUT"),
    ("in_l", 242.05, "L", "INPUT"),
):
    rear("jack", n, x, 19.87, f"{g} {w}, 6.3 mm TS, unbalanced", label=w, group_label=g, manual_ref="manual p.9")
rear(
    "slide_rear",
    "connection",
    208.5,
    17.25,
    "CONNECTION switch CDJ / SEND-RETURN / MST, shown in the middle",
    label="CONNECTION",
    positions=["CDJ", "SEND/RETURN", "MST"],
    manual_ref="manual p.9",
)
rear("rj45", "link", 142.4, 22.3, "LINK (LAN) socket", label="LINK", manual_ref="manual p.9")
rear("usb_a", "usb_sampler", 113.2, 17.55, "USB for SAMPLER (type A)", label="USB", sublabel="SAMPLER", manual_ref="manual p.9")
rear("usb_c", "usb_multi_io", 85.01, 14.92, "USB for MULTI I/O (type C)", label="USB", sublabel="MULTI", manual_ref="manual p.9")
rear("usb_c", "usb_power", 52.83, 14.92, "USB for power supply (type C)", manual_ref="manual p.9")
rear("power", "power", 52.82, 31.71, "Power switch", manual_ref="manual p.9")

# ---------------------------------------------------------------- 12. PRINT on the top (boxes read square onto the panel: x0, s0, x1, s1)
PRT, GREY, GLOSS = "#e0e0e0", "#949494", 0.09  # GLOSS: the glossy panel stands 0.06 proud in this model
for w, b, c, lv in (
    ("FX", (10.95, 37.13, 14.01, 39.05), PRT, GLOSS),
    ("SOURCE", (6.87, 40.30, 17.86, 42.23), PRT, GLOSS),
    ("UTILITY", (127.45, 29.31, 137.54, 31.12), GREY, GLOSS),
    ("PHASE", (242.04, 29.19, 250.76, 31.12), GREY, GLOSS),
    ("1/4", (281.93, 11.06, 285.78, 13.10), PRT, GLOSS),
    ("1/2", (295.87, 11.06, 299.72, 13.10), PRT, GLOSS),
    ("1/8", (276.49, 20.92, 280.46, 22.96), PRT, GLOSS),
    ("3/4", (301.20, 20.92, 305.28, 22.96), PRT, GLOSS),
    ("1/16", (280.57, 30.89, 285.78, 32.82), PRT, GLOSS),
    ("1/1", (295.87, 30.89, 299.38, 32.82), PRT, GLOSS),
    ("ECHO", (283.06, 35.88, 290.88, 37.92), PRT, GLOSS),
    ("TIME", (291.90, 35.88, 298.70, 37.92), PRT, GLOSS),
    ("LEVER", (212.12, 65.91, 226.06, 69.09), PRT, None),
    ("FX", (228.10, 65.91, 233.42, 69.09), PRT, None),
    ("ISOLATE", (209.74, 161.68, 228.44, 164.97), PRT, None),
    ("FX", (230.48, 161.80, 235.80, 164.97), PRT, None),
    ("HOLD", (162.36, 73.85, 168.94, 75.55), "#8b8b8b", None),
    ("HOLD", (219.48, 73.85, 226.06, 75.55), "#8b8b8b", None),
    ("HOLD", (276.38, 73.85, 282.95, 75.55), "#8b8b8b", None),
    ("ON", (163.95, 103.09, 167.35, 104.90), "#8b8b8b", None),
    ("ON", (221.07, 103.09, 224.36, 104.90), "#8b8b8b", None),
    ("ON", (277.96, 103.09, 281.25, 104.90), "#8b8b8b", None),
    ("LOW", (159.87, 112.61, 171.43, 116.46), PRT, None),
    ("MID", (217.90, 112.61, 227.42, 116.35), PRT, None),
    ("HI", (277.17, 112.61, 281.82, 116.35), PRT, None),
    ("SUB", (317.40, 73.39, 322.73, 75.32), PRT, None),
    ("PARAMETER", (312.08, 76.57, 328.06, 78.49), PRT, None),
    ("SUB", (317.40, 181.06, 322.73, 182.99), PRT, None),
    ("PARAMETER", (312.08, 184.24, 328.06, 186.16), PRT, None),
    ("RELEASE", (310.04, 97.42, 321.82, 99.35), PRT, None),
    ("ECHO", (322.96, 97.42, 330.21, 99.35), PRT, None),
    ("DRY", (312.87, 147.74, 318.20, 149.67), PRT, None),
    ("MUTE", (322.16, 147.74, 329.42, 149.67), PRT, None),
    ("SAMPLE", (44.95, 84.61, 60.25, 87.45), PRT, None),
    ("ROLL", (61.95, 84.61, 71.58, 87.45), PRT, None),
    ("SAMPLE", (41.43, 156.81, 56.73, 159.64), PRT, None),
    ("TRIGGER", (58.09, 156.81, 74.98, 159.64), PRT, None),
    ("FILTER", (111.93, 87.22, 120.20, 88.92), PRT, None),
    ("PITCH", (124.06, 87.22, 131.20, 89.03), PRT, None),
    ("SPACE", (107.39, 90.73, 115.44, 92.55), PRT, None),
    ("DECAY", (128.82, 90.73, 136.98, 92.66), PRT, None),
    ("ECHO", (106.83, 94.36, 113.62, 96.29), PRT, None),
    ("SWING", (130.74, 94.36, 138.90, 96.17), PRT, None),
    ("SAMPLER", (115.78, 140.94, 128.36, 142.98), PRT, None),
    ("COLOR", (115.33, 144.12, 124.62, 146.16), PRT, None),
    ("FX", (125.76, 144.23, 128.82, 146.16), PRT, None),
    ("SAMPLER", (115.78, 181.06, 128.36, 182.99), PRT, None),
    ("VOLUME", (116.46, 184.24, 127.57, 186.16), PRT, None),
    ("OVERDUB", (43.36, 140.49, 56.17, 142.53), PRT, None),
    ("DELETE", (45.29, 145.25, 54.35, 146.95), GREY, None),
    ("HOLD", (64.89, 140.60, 72.03, 142.53), PRT, None),
    ("MUTE", (65.12, 145.25, 71.92, 147.06), GREY, None),
):
    P.text(w, Box(*b), color=c, **(dict(level=lv) if lv else {}))
P.print("printed_fill", R2(182.65, 28.74, 193.87, 31.57), "TOP", color="#a9a9a9", corner_r=0.25, level=GLOSS, shows="grey field")
P.text("WAKE UP", Box(183.25, 29.31, 193.30, 30.99), color="#0a0a0b", level=GLOSS + 0.02, note="dark letters in the grey field")
P.print(
    "printed_fill", R2(125.42, 29.31, 126.0, 31.12), "TOP", color=GREY, level=GLOSS, shows="small upright bar in front of UTILITY"
)
for x0, x1 in ((223.45, 239.66), (253.14, 269.35)):
    P.print(
        "printed_line",
        R2(x0, 29.99, x1, 30.33),
        "TOP",
        color="#9b9b9b",
        points=[[x0, Y(30.16)], [x1, Y(30.16)]],
        line_mm=0.34,
        level=GLOSS,
        shows="line beside PHASE",
    )
# scale of ECHO TIME: six dots, five thin arcs with round ends between them
c0, on6 = [290.76, Y(22.0)], [math.radians(a) for a in range(-150, 151, 60)]
P.print(
    "printed_dots",
    [281.2, round(c0[1] - 8.4, 2), 300.4, round(c0[1] + 8.4, 2)],
    "TOP",
    color=PRT,
    points=[[round(c0[0] + 9.0 * math.sin(a), 3), round(c0[1] - 9.0 * math.cos(a), 3)] for a in on6],
    dot_mm=1.13,
    level=GLOSS,
    shows="1/16, 1/8, 1/4, 1/2, 3/4 and 1/1",
)
P.print(
    "printed_arc",
    [281.5, round(c0[1] - 9.2, 2), 300.0, round(c0[1] + 9.2, 2)],
    "TOP",
    color=PRT,
    centre=c0,
    r_outer=9.2,
    arcs=[dict(a0=a + 9.2, a1=a + 50.8, w0=0.4, w1=0.4) for a in range(-150, 91, 60)],
    level=GLOSS,
    shows="thin arcs between the dots, open at the front",
)
# lines and marks of the 3-Band FX section
for x0, x1 in ((179.02, 208.83), (236.60, 266.29)):
    P.print(
        "printed_line",
        R2(x0, 114.20, x1, 114.76),
        "TOP",
        color="#909090",
        points=[[x0, Y(114.48)], [x1, Y(114.48)]],
        line_mm=0.56,
        shows="line between two band names",
    )
for s0, k in ((55.32, 1), (176.47, -1)):
    pts = [[x, Y(s0 + k * v)] for x, v in ((288.05, 0), (302.6, 0), (303.6, 0.10), (304.4, 0.38), (308.85, 2.20))]
    P.print(
        "printed_path",
        [288.05, min(p[1] for p in pts) - 0.17, 308.95, max(p[1] for p in pts) + 0.17],
        "TOP",
        color=GREY,
        points=pts,
        line_mm=0.34,
        shows="bent line from the six keys to the SUB PARAMETER knob",
    )
for s0 in (62.12, 169.90):
    P.print(
        "printed_ticks",
        R2(315.1, s0 - 9.5, 324.9, s0 + 8.3),
        "TOP",
        color="#c7c7c7",
        centre=[320.02, Y(s0)],
        r0=6.95,
        r1=9.45,
        marks=[[-150, 0.56], [0, 0.56], [150, 0.56]],
        shows="three marks with round outer ends",
    )
for x in (165.75, 222.70, 279.70):
    P.print(
        "printed_arc",
        R2(x - 14.4, 140.73 - 14.4, x + 14.4, 140.73 + 12.4),
        "TOP",
        color="#cfcfcf",
        centre=[x, Y(140.73)],
        r_outer=14.4,
        arcs=[
            dict(a0=k * a if k > 0 else k * b, a1=k * b if k > 0 else k * a, w0=0.75, w1=0.75)
            for k in (-1, 1)
            for a, b in ((4.3, 47.6), (52.3, 98.0), (101.6, 148.5))
        ],
        shows="three arcs on each side",
    )
# Release Echo
P.print(
    "printed_line",
    R2(319.90, 130.06, 320.24, 134.48),
    "TOP",
    color="#8d8d8d",
    points=[[320.07, Y(130.06)], [320.07, Y(134.48)]],
    line_mm=0.34,
    shows="line between the key and its switch",
)
P.print(
    "printed_dots",
    R2(317.97, 145.48, 322.05, 146.61),
    "TOP",
    color="#d6d6d6",
    points=[[318.53, Y(146.05)], [321.54, Y(146.05)]],
    dot_mm=1.1,
    shows="both places of the switch",
)
# Sampler
P.print(
    "printed_ticks",
    R2(113.9, 89.7, 130.2, 97.0),
    "TOP",
    color="#c8c8c8",
    centre=[122.05, Y(97.72)],
    r0=6.45,
    r1=8.0,
    marks=[[a, 0.34] for a in (-75, -45, -15, 15, 45, 75)],
    shows="six marks of the selector",
)
P.print(
    "printed_line",
    R2(121.90, 108.87, 122.24, 115.10),
    "TOP",
    color="#8b8b8b",
    points=[[122.07, Y(108.87)], [122.07, Y(115.10)]],
    line_mm=0.34,
    shows="line from the selector to its knob",
)
P.print(
    "printed_arc",
    R2(112.79, 120.62, 131.15, 137.8),
    "TOP",
    color="#d4d4d4",
    centre=[121.97, Y(129.80)],
    r_outer=9.18,
    arcs=[dict(a0=-150, a1=-3.6, w0=0.45, w1=0.45), dict(a0=3.6, a1=150, w0=0.45, w1=0.45)],
    shows="two arcs, gap behind and wide open in front",
)
P.print(
    "printed_ticks",
    R2(117.2, 175.6, 126.9, 177.9),
    "TOP",
    color="#c7c7c7",
    centre=[121.97, Y(169.76)],
    r0=6.95,
    r1=9.2,
    marks=[[-150, 0.56], [150, 0.56]],
    shows="two end marks",
)
for x0, x1 in ((43.93, 55.71), (63.87, 73.17)):
    P.print(
        "printed_frame",
        R2(x0, 144.34, x1, 147.97),
        "TOP",
        color=GREY,
        line_mm=0.23,
        corner_r=0.35,
        shows="thin frame round the second function",
    )
# letters on the keys, on top of the caps
for w, idk, b, c, lv in (
    ("INPUT", "global.source_input", (8.74, 28.93, 15.95, 30.70), LIT, 1.51),
    ("SMPLR", "global.source_smplr", (9.13, 48.91, 15.59, 50.84), LIT, 1.51),
    ("BACK", "display.back", (109.0, 21.03, 116.0, 22.85), "#f4f0f3", 1.49),
    ("BROWSE", "display.browse", (126.15, 21.03, 137.0, 22.84), "#f4f0f3", 1.49),
    ("SYNC", "global.beat_sync", (165.55, 21.03, 172.85, 22.86), "#f4f0f3", 1.49),
    ("AUTO", "global.auto", (184.60, 21.03, 191.95, 22.86), RED, 1.49),
    ("TAP", "global.tap", (204.65, 21.03, 209.90, 22.86), "#f4f0f3", 1.49),
    ("RESET", "global.phase_reset", (242.04, 20.92, 250.54, 23.07), "#f4f0f3", 1.42),
    ("ECHO", "lever_fx.echo", (168.94, 54.24, 176.76, 56.28), FIRE, 1.49),
    ("REVERB", "lever_fx.reverb", (187.30, 54.24, 198.40, 56.28), FIRE, 1.49),
    ("JUGGLE", "lever_fx.juggle", (207.13, 54.24, 218.46, 56.28), FIRE, 1.49),
    ("REVERSE", "lever_fx.reverse", (226.40, 54.24, 239.32, 56.28), FIRE, 1.49),
    ("SOLO", "lever_fx.solo", (248.95, 54.24, 256.66, 56.28), FIRE, 1.49),
    ("STRETCH", "lever_fx.stretch", (266.18, 54.24, 279.21, 56.28), FIRE, 1.49),
    ("TAPE ECHO", "isolate_fx.tape_echo", (164.86, 175.40, 180.61, 177.44), AMBER, 1.53),
    ("REVERB", "isolate_fx.reverb", (187.30, 175.40, 198.40, 177.44), AMBER, 1.53),
    ("DRIVE", "isolate_fx.drive", (208.72, 175.40, 216.99, 177.44), AMBER, 1.53),
    ("FILTER", "isolate_fx.filter", (228.10, 175.40, 237.50, 177.44), AMBER, 1.53),
    ("DUCKER", "isolate_fx.ducker", (247.02, 175.40, 258.70, 177.44), AMBER, 1.53),
    ("RHYTHM", "isolate_fx.rhythm", (266.86, 175.40, 278.76, 177.44), AMBER, 1.53),
    ("RELEASE", "release_echo.release", (314.46, 113.29, 325.56, 115.78), RED, 1.54),
):
    P.text(w, Box(*b), color=c, on=idk, level=lv, glow=1)
P.print(
    "printed_line",
    R2(229.00, 21.60, 231.61, 22.17),
    "TOP",
    color="#f4f0f3",
    points=[[229.0, Y(21.88)], [231.61, Y(21.88)]],
    line_mm=0.45,
    on="global.phase_minus",
    level=1.86,
    glow=1,
    shows="minus sign",
)
P.text(
    "\u2212",
    Box(229.00, 21.60, 231.61, 22.17),
    color="#f4f0f3",
    on="global.phase_minus",
    level=1.86,
    glow=1,
    note="minus sign, 2.6 x 0.45 mm",
)
for q in ([[261.33, 21.88], [263.95, 21.88]], [[262.64, 20.57], [262.64, 23.19]]):
    P.print(
        "printed_line",
        R2(min(p[0] for p in q) - 0.2, min(p[1] for p in q) - 0.2, max(p[0] for p in q) + 0.2, max(p[1] for p in q) + 0.2),
        "TOP",
        color="#f4f0f3",
        points=[[a, Y(b)] for a, b in q],
        line_mm=0.45,
        on="global.phase_plus",
        level=1.86,
        glow=1,
        shows="bar of the plus sign",
    )
P.text(
    "+",
    Box(261.33, 20.57, 263.95, 23.19),
    color="#f4f0f3",
    on="global.phase_plus",
    level=1.86,
    glow=1,
    note="plus sign, both bars 2.62 x 0.45 mm",
)
P.print(
    "printed_frame",
    R2(308.76, 103.26, 331.22, 125.73),
    "TOP",
    color=PRT,
    line_mm=0.46,
    corner_r=0.8,
    on="release_echo.release",
    level=1.54,
    shows="white frame on the RELEASE key",
)
for ss, z0, z1, words in (
    (
        100.37,
        99.01,
        101.27,
        (("1/8", 22.62, 26.81), ("1/4", 39.39, 43.59), ("1/2", 56.17, 60.47), ("1", 74.41, 75.32), ("2", 91.19, 92.66)),
    ),
    (
        115.64,
        114.42,
        116.69,
        (("1/6", 22.62, 26.81), ("1/3", 39.39, 43.70), ("2/3", 56.05, 60.59), ("3/4", 72.83, 77.25), ("4", 91.07, 92.66)),
    ),
):
    for w, x0, x1 in words:
        P.text(
            w, Box(x0, z0, x1, z1), color=LIT, on=f"sampler.roll_{w.replace('/', '_')}", level=round(1.92 - ROLL_FLOOR, 2), glow=1
        )
for w, x0, x1 in (("A", 17.86, 19.79), ("B", 40.98, 42.68), ("C", 63.31, 65.12), ("D", 85.75, 87.56)):
    P.text(w, Box(x0, 166.44, x1, 168.50), color=LIT, on=f"sampler.trigger_{w.lower()}", level=2.08, glow=1)
# own neutral picture for the screen in the layout of the maker's picture
SCR = dict(on="display.screen", level=0.15, glow=1)
for k, s0 in enumerate((21.5, 23.7)):
    for x0, x1, c in ((42.6, 51.2, "#35d04a"), (51.3, 54.6, "#e6d23a"), (54.7, 56.9, "#4a1512")):
        P.print("printed_fill", R2(x0, s0, x1, s0 + 1.3), "TOP", color=c, shows="level bar on the screen", **SCR)
P.print("printed_fill", R2(58.6, 21.3, 67.1, 25.3), "TOP", color="#8d8f92", corner_r=0.4, shows="SYNC field on the screen", **SCR)
for w, b, c, lv in (
    ("IN", (38.6, 21.4, 41.2, 22.9), "#cfd2d4", 0.15),
    ("OUT", (37.2, 23.6, 41.2, 25.1), "#cfd2d4", 0.15),
    ("SYNC", (59.6, 22.4, 66.1, 24.2), "#101011", 0.17),
    ("128.0", (70.2, 21.3, 84.0, 25.3), "#f0f3f0", 0.15),
    ("1", (33.2, 27.6, 34.6, 31.2), "#ffd42a", 0.15),
    ("BANK 1", (33.0, 34.3, 43.8, 36.0), "#a4a7aa", 0.15),
    ("A  Sample 1", (34.4, 38.4, 56.0, 41.2), "#101011", 0.17),
    ("B  Sample 2", (34.4, 44.2, 56.0, 47.0), "#f0f3f0", 0.17),
    ("C  Sample 3", (34.4, 50.0, 56.0, 52.8), "#f0f3f0", 0.17),
    ("D  Sample 4", (34.4, 55.8, 56.0, 58.6), "#f0f3f0", 0.17),
    ("DECAY", (74.0, 47.0, 82.4, 49.0), "#f0f3f0", 0.17),
):
    P.text(
        w,
        Box(*b),
        color=c,
        on="display.screen",
        level=lv,
        glow=1,
        note="own neutral screen text in the places of the maker's picture, not printed on the unit",
    )
for k, c in enumerate(("#d9dbdd", "#3a3c3f", "#3a3c3f", "#3a3c3f")):
    P.print(
        "printed_fill",
        R2(33.4, 37.3 + 5.8 * k, 70.5, 42.2 + 5.8 * k),
        "TOP",
        color=c,
        corner_r=0.3,
        shows=f"sample bar {'ABCD'[k]} on the screen",
        **SCR,
    )
P.print(
    "printed_fill",
    R2(72.0, 37.1, 84.4, 59.3),
    "TOP",
    color="#3a3c3f",
    corner_r=0.4,
    shows="field of the Sampler Color FX on the screen",
    **SCR,
)
for s0, c in ((28.2, "#e6c62e"), (30.4, "#3f7de0")):
    P.print(
        "printed_line",
        R2(37.0, s0 - 0.35, 81.3, s0 + 0.35),
        "TOP",
        color=c,
        points=[[37.0, Y(s0)], [81.3, Y(s0)]],
        line_mm=0.7,
        shows="beat line on the screen",
        **SCR,
    )
P.brand(R2(285.8, 200.9, 327.94, 204.98), "TOP", "maker's model lettering on the front bevel")

# ---------------------------------------------------------------- 13. PRINT on the rear (x as on the top, z above the desk)
BAND, ORANGE = "#bababa", "#e67b24"
rb = lambda x0, z0, x1, z1: Box(x0, z0, x1, z1, "REAR", plan=False)
for w, b, c in (
    ("CORD", (25.97, 13.27, 34.02, 15.31), BAND),
    ("HOOK", (16.57, 13.27, 24.73, 15.31), BAND),
    ("5V\u23931A", (107.92, 9.64, 118.46, 11.57), BAND),
    ("SEND/RETURN", (197.58, 8.28, 218.43, 10.32), BAND),
    ("R", (305.03, 8.28, 306.84, 10.44), BAND),
    ("L", (285.08, 8.28, 286.44, 10.44), BAND),
    ("R", (260.60, 8.28, 262.30, 10.44), BAND),
    ("L", (240.99, 8.28, 242.46, 10.44), BAND),
    ("MST", (196.10, 11.91, 202.00, 14.06), BAND),
    ("CDJ", (214.81, 11.91, 220.13, 14.06), BAND),
    ("UNBAL", (246.77, 12.59, 256.29, 14.63), BAND),
    ("UNBAL", (290.75, 12.59, 300.27, 14.63), BAND),
    ("CONNECTION", (199.16, 23.59, 217.98, 25.63), BAND),
    ("I/O", (78.57, 28.69, 82.19, 30.61), BAND),
    ("MULTI", (83.44, 28.69, 91.37, 30.61), BAND),
    ("SAMPLER", (106.90, 28.69, 119.48, 30.61), BAND),
    ("for", (83.21, 31.75, 86.73, 33.56), BAND),
    ("for", (111.44, 31.75, 114.95, 33.56), BAND),
    ("USB", (81.40, 35.49, 88.43, 38.09), BAND),
    ("USB", (109.62, 35.49, 116.76, 38.09), BAND),
    ("LINK", (138.19, 35.49, 146.12, 38.09), BAND),
    ("INPUT", (246.43, 28.57, 257.08, 31.07), BAND),
    ("OUTPUT", (288.59, 28.57, 303.10, 31.07), BAND),
    ("PROFESSIONAL", (235.21, 36.17, 267.06, 38.89), ORANGE),
    ("DJ", (228.75, 36.17, 234.07, 38.89), ORANGE),
    ("EFFECTOR", (206.19, 36.17, 227.50, 38.89), ORANGE),
):
    P.text(w, rb(*b), face="rear", color=c)


def way(points, rad, n=5):
    """a stroke with round bends: straight pieces through the given corners"""
    closed = fillet(
        points + [[points[-1][0], points[-1][1] + 500], [points[0][0], points[0][1] + 500]],
        [0] + [rad] * (len(points) - 2) + [0, 0, 0],
        n,
    )
    return closed[: len(closed) - 2]


P.print(
    "printed_path",
    [8.35, 33.2, 327.9, 41.37],
    "REAR",
    face="rear",
    color=ORANGE,
    points=way([[327.9, 33.83], [196.06, 33.83], [187.75, 40.74], [8.35, 40.74]], 5.0),
    line_mm=1.26,
    shows="orange line over the whole width with a slanted step up in the middle; the seam of the case goes on from both its ends",
)
for x0, x1, zz, lw in (
    (248.36, 255.50, 19.73, 0.9),
    (292.33, 299.47, 19.73, 0.9),
    (35.84, 42.75, 14.91, 0.34),
    (62.92, 75.17, 14.91, 0.34),
):
    P.print(
        "printed_line",
        [x0, round(zz - lw / 2, 2), x1, round(zz + lw / 2, 2)],
        "REAR",
        face="rear",
        color=BAND,
        points=[[x0, zz], [x1, zz]],
        line_mm=lw,
        shows="line between two sockets",
    )
P.print(
    "printed_icon",
    [229.88, 25.63, 232.83, 27.44],
    "REAR",
    face="rear",
    color=BAND,
    icon="triangle",
    outline=[[232.83, 25.63], [232.83, 27.44], [229.88, 26.53]],
    shows="triangle that points to the screw beside it",
)
P.print(
    "printed_arc",
    [39.35, 29.71, 43.43, 33.8],
    "REAR",
    face="rear",
    color=BAND,
    centre=[41.39, 31.76],
    r_outer=2.05,
    arcs=[dict(a0=32, a1=328, w0=0.52, w1=0.52)],
    shows="power sign: open ring",
)
P.print(
    "printed_line",
    [41.13, 31.9, 41.65, 34.35],
    "REAR",
    face="rear",
    color=BAND,
    points=[[41.39, 31.9], [41.39, 34.35]],
    line_mm=0.52,
    shows="power sign: bar",
)
P.print(
    "printed_frame",
    [76.98, 9.2, 93.0, 20.55],
    "REAR",
    face="rear",
    color=BAND,
    line_mm=0.57,
    corner_r=3.9,
    shows="white ring round the socket for MULTI I/O",
)
P.print(
    "printed_frame",
    [44.70, 9.21, 60.96, 20.74],
    "REAR",
    face="rear",
    color=ORANGE,
    line_mm=0.86,
    corner_r=4.1,
    shows="orange ring round the socket for power",
)
P.print(
    "printed_line",
    [38.9, 9.2, 47.5, 9.65],
    "REAR",
    face="rear",
    color=ORANGE,
    points=[[47.5, 9.43], [38.9, 9.43]],
    line_mm=0.45,
    shows="line from the ring to the plug sign",
)
plug = (
    [[36.0, 7.65]]
    + [
        [round(37.23 + 1.78 * math.sin(math.radians(a)), 2), round(9.43 - 1.78 * math.cos(math.radians(a)), 2)]
        for a in range(0, 181, 20)
    ]
    + [[36.0, 11.21]]
)
bar = lambda x0, z0, x1, z1: [[x0, z0], [x1, z0], [x1, z1], [x0, z1]]
P.print(
    "printed_icon",
    [34.2, 7.35, 39.05, 11.45],
    "REAR",
    face="rear",
    color=ORANGE,
    icon="mains plug",
    outlines=[plug, bar(36.0, 7.35, 36.45, 11.45), bar(34.2, 8.25, 36.0, 8.72), bar(34.2, 10.12, 36.0, 10.58)],
    shows="plug sign: half-round body, plate, two pins",
)
for x, x1 in ((210.45, 213.45), (206.45, 203.36)):
    P.print(
        "printed_line",
        [min(x, x1), 12.8, max(x, x1), 13.2],
        "REAR",
        face="rear",
        color=BAND,
        points=[[x, 13.0], [x1, 13.0]],
        line_mm=0.4,
        shows="stroke beside a place of the switch",
    )
P.print(
    "printed_line",
    [208.25, 11.23, 208.65, 13.0],
    "REAR",
    face="rear",
    color=BAND,
    points=[[208.45, 13.0], [208.45, 11.23]],
    line_mm=0.4,
    shows="stroke under the middle place of the switch",
)
P.print(
    "printed_dots",
    [205.88, 12.43, 211.02, 13.57],
    "REAR",
    face="rear",
    color=BAND,
    points=[[210.45, 13.0], [208.45, 13.0], [206.45, 13.0]],
    dot_mm=1.13,
    shows="three places of the switch",
)
P.brand([274.20, 36.17, 317.61, 40.70], "REAR", "maker's model lettering", face="rear")
P.brand([161.3, 11.1, 189.4, 33.9], "REAR", "maker's sign and lettering", face="rear")
P.print(
    "printed_icon",
    [20.63, 23.61, 24.14, 28.63],
    "SIDED",
    face="right",
    color=BAND,
    icon="padlock with a K",
    shows="lock sign beside the security slot",
    outlines=[bar(20.63, 23.61, 24.14, 26.6)],
)
P.print(
    "printed_arc",
    [21.0, 26.3, 23.8, 28.63],
    "SIDED",
    face="right",
    color=BAND,
    centre=[22.39, 27.2],
    r_outer=1.43,
    arcs=[dict(a0=-90, a1=90, w0=0.42, w1=0.42)],
    shows="bow of the lock sign",
)

# ---------------------------------------------------------------- 14. PROOF AND WORDS
P.check(
    "width: line drawing of the top (scale from the depth of the case) against the maker's number", 340.05, 340.0, "TOPD", 0.1
)
P.check("height, desk to the top of the multi encoder (rear render)", 72.74, 72.8, "REAR", 0.3)
P.check(
    "height of the rear edge of the top above the desk (rear render) against the maker's turn-around", 54.93, 54.9, "REAR", 0.3
)
P.check("depth square onto the panel, front bevel to rear edge: top render against the side drawing", 206.9, 206.9, "TOP", 0.3)
P.check(
    "depth: front wall to the rear face of the cord hook against the maker's number (the maker measures without the hook but not from edge to edge; see gaps)",
    214.98,
    213.3,
    "SIDED",
    1.0,
)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight render, square onto the 2.85 degree panel")
for k in ("angle", "frontup", "t1", "t3", "t5", "t7", "rtop", "rleft", "rrear", "rear", "rangle", "rright"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json")
P.materials = [
    dict(
        part="upper shell and top cover",
        material="moulded plastic (est ABS)",
        finish="fine matt grain; the maker's render is bright, real photos show it nearly black",
        color=BLACK,
        src="RANGLE",
    ),
    dict(part="lower shell", material="moulded plastic (est ABS)", finish="the same grain", color="#262627", src="RFRONT"),
    dict(
        part="glossy panel",
        material="clear acrylic printed black from behind (est)",
        finish="mirror gloss",
        color="#050506",
        src="ANGLE",
    ),
    dict(part="knobs", material="moulded plastic", finish="satin black with glossy white pointer", color="#1d1d1f", src="RLEVER"),
    dict(
        part="rings of the large knobs",
        material="turned aluminium (est)",
        finish="spun, light and dark fans",
        color="#cfcfd1",
        src="RKNOB",
    ),
    dict(part="keys", material="moulded plastic, letters lit from behind", finish="satin black", color="#1c1c1e", src="RKNOB"),
    dict(
        part="pads and FX SOURCE keys",
        material="translucent white plastic or rubber with a black window",
        finish="matt; the rim glows white",
        color="#e6e5ee",
        src="RPAD",
    ),
    dict(
        part="levers",
        material="moulded plastic with a clear light bar",
        finish="satin black, orange light",
        color="#1d1d1f",
        src="RLEVER",
    ),
    dict(
        part="rear panel",
        material="moulded plastic (est)",
        finish="fine matt grain, orange and light grey print",
        color="#38383a",
        src="RREAR",
    ),
    dict(part="jack rings", material="gold plated", finish="polished", color="#d9b357", src="REAR"),
    dict(part="print on the top", material="screen print", finish="matt white and mid grey", color=PRT, src="TOP"),
]
P.specs = dict(
    power="DC 15 V 3.0 A over USB type C, from the supplied adaptor (5, 9, 12, 15 V 3.0 A, 20 V 2.25 A)",
    standby_w=pub(0.3, "SPEC"),
    weight_kg=pub(2.3, "SPEC"),
    sampling_khz=pub(96, "SPEC"),
    converters="32 bit",
    frequency_range="20 Hz to 40 kHz",
    signal_to_noise_db="115 (USB), 114 (LINK), 108 (INPUT)",
    distortion_percent=pub(0.0018, "SPEC"),
    input_impedance="47 kohm",
    output_impedance="680 ohm",
    price="184800 yen with tax in Japan (press release)",
    in_the_box="power adaptor, mains cord, warranty, quick start guide, precautions",
)
P.io = [
    dict(panel="rear", what="OUTPUT R and L, 6.3 mm TS, unbalanced", count=2),
    dict(panel="rear", what="INPUT R and L, 6.3 mm TS, unbalanced", count=2),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="USB type A for SAMPLER", count=1),
    dict(panel="rear", what="USB type C for MULTI I/O", count=1),
    dict(panel="rear", what="USB type C for power", count=1),
    dict(panel="rear", what="CONNECTION switch, three positions", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="cord hook", count=1),
    dict(panel="right", what="security lock slot", count=1),
]
P.gaps = [
    "Depth: the maker states 213.3 mm. Its own drawings and renders, which agree with each other within 0.2 mm, give 207.2 for the top face, 209.6 with the leaning rear wall and 215.0 with the cord hook. The drawings are kept.",
    "Underside: no picture of it was found (bottom view missing), so its screws, vents, labels and print are not described; feet and bottom plate are known from the side and from behind only.",
    "Spare parts: no shop lists a spare part of this unit yet; the part numbers are unknown.",
    "Inside: only the maker's see-through picture, no photo of an opened unit and no service manual; boards and brackets are not measured.",
    "Tilt of the levers in both end positions: not stated; estimated.",
    "Thickness of the shells and of the glossy panel: not stated; estimated.",
    "Key travel: not stated; estimated.",
    "Pixel count of the display: not stated in the manual; the lit field is 55.0 x 40.4 mm.",
    "Colour of the shells: the maker's renders are lit brightly (about #4a4a4a), photos of real units show nearly black plastic; the value here is between them.",
    "The quick start guide and the precautions sheet in the box were not found as files.",
]
P.brief = dict(
    summary="A desk effect unit in black moulded plastic, leaning 2.85 degrees toward the player: a glossy black strip behind with display, encoder and tempo keys, on the left a sampler with four white-rimmed pads, on the right three light-bar levers and three large silver-ringed knobs.",
    start_from="RMX-1000 only for the idea (levers, large knobs): no piece is taken over from it, every shape here is measured on this unit.",
    new_shapes=[
        "Two-part case with a seam that steps down at the right end",
        "Front bevel that changes its width in an S-curve",
        "Glossy panel with a slanted edge",
        "Lever: paddle on a drum with a light bar over the top",
        "Knob with 27 flutes, silver ring and raised pointer",
        "Selector knob with two flats",
        "Pad with a translucent rim",
        "Cord hook with a hole from side to side",
    ],
    build_order=[
        "Lower shell, bottom plate and feet",
        "Upper shell with top cover, openings cut",
        "Glossy panel and display",
        "Rear panel with sockets, button, screws and hook",
        "Sunk fields and lever slots",
        "Keys, pads and levers",
        "Knobs",
        "Print",
    ],
)
P.play = [
    "FX SOURCE INPUT / SMPLR: choose whether the effects work on the input signal, on the sampler or on both; lit when on.",
    "BACK, BROWSE / UTILITY and the multi encoder: move in the menus of the display.",
    "SYNC: couples the tempo to linked players. AUTO: measures the tempo (red when on); held for WAKE UP. TAP: tempo by hand.",
    "PHASE minus, RESET, plus: shift the beat of the effects.",
    "ECHO TIME: length of the release echo, 1/16 to 1/1 beat.",
    "LEVER FX: choose one of six effects, then push a lever to HOLD (stays) or pull it to ON (springs back), one each for LOW, MID and HI; SUB PARAMETER changes its colour.",
    "ISOLATE FX: six effects on three knobs LOW, MID, HI; the middle position is no effect.",
    "RELEASE: ends all effects at once with an echo; the switch below chooses whether the dry sound stays (DRY) or goes (MUTE).",
    "SAMPLE ROLL: ten keys repeat the sound in the printed beat length.",
    "OVERDUB / DELETE and HOLD / MUTE: record pad hits and keep them running.",
    "SAMPLE TRIGGER A to D: play the four samples.",
    "SAMPLER COLOR FX: six-way selector and amount knob; SAMPLER VOLUME: level of the sampler.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
