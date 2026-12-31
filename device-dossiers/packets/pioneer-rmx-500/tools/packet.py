"""Pioneer DJ RMX-500 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places on the panel are read square onto it: x from the left end, s along the slope from the rear of the plan, h square above the panel.
Y(s) turns s into plan y. The panel leans 4.4674 degrees toward the player."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-rmx-500"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
MAN, QS, SVC = "manual/RMX-500_DRI1210_manual.pdf", "manual/RMX-500_DRH1251A_quickstart-manual.pdf", "service/RMX500.pdf"
P.source("SPEC", QS, page=14, title="Quick start DRH1251A p.14: specifications (306 W x 67 H x 132 D mm, 0.93 kg)")
P.source(
    "NEWS", url="https://www.pioneerdj.com/en/news/2014/rmx-500/", title="Maker's launch news of the RMX-500, 2014", kind="page"
)
P.source("M8", MAN, page=8, title="Manual p.8: rear with the lock slot, socket end, part names", tag="drw", tol=0.4)
P.source("M9", MAN, page=9, title="Manual p.9: line drawing of the socket end, straight on", tag="drw", tol=0.1)
P.source("M10", MAN, page=10, title="Manual p.10: line drawing of the whole top, square onto the panel", tag="drw", tol=0.1)
P.source("M11", MAN, page=11, title="Manual p.11: large line drawing of the RHYTHM FX dial", tag="drw", tol=0.1)
P.source("M12", MAN, page=12, title="Manual p.12: large line drawing of the SCENE FX dial", tag="drw", tol=0.1)
P.source("M13", MAN, page=13, title="Manual p.13: line drawing of the RELEASE FX part", tag="drw", tol=0.1)
P.source("EXPA", SVC, page=3, title="Service manual RRV4508 p.56: exploded view of the chassis, isometric", tag="drw", tol=1.0)
P.source("EXPAL", SVC, page=4, title="Service manual RRV4508 p.57: parts list of the chassis")
P.source("EXPB", SVC, page=5, title="Service manual RRV4508 p.58: exploded view of the panel, isometric", tag="drw", tol=1.0)
P.source("EXPBL", SVC, page=6, title="Service manual RRV4508 p.59: parts list of the panel")
P.source("TOPR", "photo/pioneerdj_rmx-500_1.png", title="Maker render, square onto the panel, 2369 px", tag="photo", tol=0.1)
P.source(
    "ANGLE", "photo/pioneerdj_rmx-500_2.png", title="Maker render, from the front right and above, 2500 px", tag="photo", tol=0.1
)
P.source(
    "ENDR", "photo/pioneerdj_rmx-500_3.png", title="Maker render, straight onto the socket end, 2224 px", tag="photo", tol=0.1
)
P.source(
    "BAG",
    "photo/pioneerdj_prodj-rmxbag_2.png",
    title="Maker photo of a real early sample in its bag, 4020 px (its printing differs from the sold unit)",
    tag="photo",
    tol=0.3,
)
P.source(
    "CDIAL",
    "photo/microcms-assets_9C16043B-BE73-48DB-8D25-C26489E68A64.jpg",
    title="Maker close-up of the RHYTHM FX dial from above",
    tag="photo",
    tol=0.2,
)
P.source(
    "CMID",
    "photo/microcms-assets_8CF266C2-349C-4171-9E6A-2668ABE268F6.jpg",
    title="Maker close-up of the middle column from above",
    tag="photo",
    tol=0.2,
)
P.source(
    "CREL",
    "photo/microcms-assets_26A0D3D4-574D-4741-8F56-FDEEAE706093.jpg",
    title="Maker close-up of the RELEASE FX part from above",
    tag="photo",
    tol=0.2,
)
P.source(
    "CEND",
    "photo/microcms-assets_404FBB4B-97DA-4E7F-BD3A-AF32CAAD3A9A.jpg",
    title="Maker close-up of the sockets",
    tag="photo",
    tol=0.2,
)
P.source(
    "CKNOB",
    "photo/microcms-assets_C5C2D0DB-4029-4E90-BA04-B95DEE19FE56.jpg",
    title="Maker close-up of a dial from the front left",
    tag="photo",
    tol=0.3,
)
P.source(
    "CLUB",
    "photo/microcms-assets_79373394-3F96-45A8-BD6D-3DA9B272A10F.jpg",
    title="Maker photo in a club, unit from behind",
    tag="photo",
    tol=4.0,
)
P.source(
    "BFRONT",
    "photo/bonedo_Pioneer_RMX-500_03_Front.jpg",
    title="Photo of a real unit from the front, 3828 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "BREAR", "photo/bonedo_Pioneer_RMX-500_04_Back.jpg", title="Photo of a real unit from behind, 3375 px", tag="photo", tol=0.5
)
P.source(
    "BEND", "photo/bonedo_Pioneer_RMX-500_05_Seite.jpg", title="Photo of a real unit, socket end, 4198 px", tag="photo", tol=0.4
)
P.source(
    "BNOISE",
    "photo/bonedo_Pioneer_RMX-500_12_Noise_Level.jpg",
    title="Close-up of a real unit: NOISE LEVEL rocker and rear right corner",
    tag="photo",
    tol=0.3,
)
P.source(
    "BSCENE",
    "photo/bonedo_Pioneer_RMX-500_13_Scene_Rhythmn_Fx.jpg",
    title="Close-up of a real unit: lit SCENE FX dial from above",
    tag="photo",
    tol=0.3,
)
P.source(
    "BREL",
    "photo/bonedo_Pioneer_RMX-500_14_Release_FX.jpg",
    title="Close-up of a real unit: middle column and RELEASE FX",
    tag="photo",
    tol=0.3,
)
P.source(
    "BOVER",
    "photo/bonedo_Pioneer_RMX-500_16_Overdub.jpg",
    title="Close-up of a real unit: rhythm dial from the front left, OVER DUB red, EXIT orange",
    tag="photo",
    tol=0.3,
)
P.source(
    "BDISP",
    "photo/bonedo_Pioneer_RMX-500_17_Cymbal3.jpg",
    title="Close-up of a real unit: display with cy3, CUSTOMIZE SHIFT",
    tag="photo",
    tol=0.3,
)
P.source(
    "BINST",
    "photo/bonedo_Pioneer_RMX-500_18_Inst_Level.jpg",
    title="Close-up of a real unit: INSTRUMENT LEVEL rocker, front left corner",
    tag="photo",
    tol=0.3,
)
P.source(
    "BNUDGE",
    "photo/bonedo_Pioneer_RMX-500_19_BPM_Nudge.jpg",
    title="Close-up of a real unit: AUTO, display, TAP, NUDGE",
    tag="photo",
    tol=0.3,
)
P.source(
    "DJWEND",
    "photo/djworx_rmx500-connections.jpg",
    title="Close-up of a real unit: socket end from the front left and above",
    tag="photo",
    tol=0.5,
)
P.source("DJWUP", "photo/djworx_rmx500-rhythmfx.jpg", title="Rhythm dial of a real unit, knob not pushed", tag="photo", tol=0.4)
P.source(
    "DJWDOWN", "photo/djworx_rmx500-rhythmfx-push.jpg", title="The same dial and camera, knob pushed down", tag="photo", tol=0.4
)
P.source("KNOBP", "photo/djtechtools_rmx-500-knob.jpg", title="Review photo: big knob in profile", tag="photo", tol=0.5)
P.source(
    "REAR1",
    "photo/yimg_i-img1200x1200-17864400997760hr0izm6994.jpg",
    title="Photo of a real unit, rear straight on",
    tag="photo",
    tol=0.6,
)
P.source(
    "LEFTP",
    "photo/yimg_i-img1200x1200-17864400934249jonlo534.jpg",
    title="Photo of a real unit, socket end straight on",
    tag="photo",
    tol=0.4,
)
P.source(
    "UNDER",
    "photo/yimg_i-img1200x1200-17958362673088wwsknd37.jpg",
    title="Photo of a real unit, almost the whole underside",
    tag="photo",
    tol=1.2,
)
P.source(
    "UNDER2",
    "photo/yimg_i-img1200x1200-17864400998172zlmbox6994.jpg",
    title="Photo of another real unit, part of the underside",
    tag="photo",
    tol=1.2,
)
P.source("RIGHTP", "photo/ebayimg_s-l1600.jpg", title="Photo of a real unit, plain right end from above", tag="photo", tol=0.8)
P.source(
    "RIGHT2", "photo/sonovente_41479-16.jpg", title="Photo of a real unit on a turntable, plain right end", tag="photo", tol=0.8
)
P.source(
    "SP_KNOB",
    "photo/bigcommerce_DAA1325__67421.1688139863.png",
    title="Spare part DAA1325: the big knob on its own",
    tag="photo",
    tol=0.3,
)
P.source(
    "SP_FOOT",
    "photo/bigcommerce_foot-rubber-11__68547.1556868808.jpg",
    title="Spare part VEB1349: rubber foot",
    tag="photo",
    tol=0.3,
)
P.source(
    "SP_SCRE",
    "photo/bigcommerce_yhst-15436568105612_2272_2632316__06967.1556868545.jpg",
    title="Spare part DBA1290: flat black screw",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_SCRB",
    "photo/bigcommerce_screw-59__88997.1556868455.jpg",
    title="Spare part BPZ30P080FTB: case screw",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_RCA",
    "photo/bigcommerce_jack-master-out-ja702-3__14243.1556868451.jpg",
    title="Spare part AKB7181: pair of phono sockets",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_PHONES",
    "photo/bigcommerce_jack-headphone-6-35mm-ja4001-2__86531.1556868597.jpg",
    title="Spare part DKN1622: 6.3 mm jack socket",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_DC",
    "photo/bigcommerce_dc-input-connector-port-pioneer-2__18653.1556868596.jpg",
    title="Spare part DKN1523: DC socket",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_USB",
    "photo/bigcommerce_usb-b-port-jack-connector-pioneer-ddj-cdj-djm-xdj-8__02917.1556868595.webp",
    title="Spare part DKN1237: USB B socket",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_VOL",
    "photo/bigcommerce_DCS1111__50136.1578595318.jpg",
    title="Spare part DCS1111: headphone volume pot with its knurled shaft",
    tag="photo",
    tol=0.4,
)

# ---------------------------------------------------------------- 2. HELPERS
C, N, H0 = 0.996962, 0.077890, 47.316  # cos and sin of 4.4674 degrees; height of the panel line at the rear of the plan
P.slope(
    [
        (0, drw(47.316, "M9", "line of the panel, carried on to the rear of the plan", 0.1)),
        (132.0, drw(37.003, "M9", "the same line at the front of the plan", 0.1)),
    ],
    "M9",
    tol=0.1,
    note="side view of the panel: [y, z], y in plan from the rear, z above the desk. One flat face, 4.4674 degrees down toward the player; it is real from y 6.04 (z 46.84) to y 130.48 (z 37.12), outside that the edges are bevelled",
)
Y = lambda s: round(s * C, 3)
rad = math.radians
m9 = lambda v, how, tol=0.1: drw(v, "M9", how, tol)
m10 = lambda v, how, tol=0.1: drw(v, "M10", how, tol)
m11 = lambda v, how, tol=0.1: drw(v, "M11+M12", how, tol)
top_ = lambda v, how, tol=0.1: photo(v, "TOPR", how, tol)
ang_ = lambda v, how, tol=0.15: photo(v, "ANGLE", how, tol)
end_ = lambda v, how, tol=0.15: photo(v, "ENDR", how, tol)
und_ = lambda v, how, tol=1.2: photo(v, "UNDER", how, tol)
bowl = lambda r: -0.935 + r * r / 528  # height of the hollow dial face above the panel at radius r
DL, DR, DS = 79.33, 226.63, 68.47  # middle of the two dials
AX_N, AX_R = [0, N, C], [0, -C, N]  # square out of the panel; up the slope to the rear


def XY(x, s, src="M10", tol=0.1):
    """a place on the panel for P.put"""
    return drw(x, src, "from the left end", tol) if src[0] == "M" else photo(x, src, "from the left end", tol), (
        drw if src[0] == "M" else photo
    )(Y(s), src, f"s {s:g} along the slope, in plan", tol)


def fillet(Q, r_, n=5):
    """round the corners of a closed outline: one radius for all, or a list"""
    out = []
    for i, p in enumerate(Q):
        r = r_[i] if isinstance(r_, (list, tuple)) else r_
        a, b = Q[i - 1], Q[(i + 1) % len(Q)]
        u, v = [(a[k] - p[k]) for k in (0, 1)], [(b[k] - p[k]) for k in (0, 1)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [k / lu for k in u], [k / lv for k in v]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if r <= 0 or half > math.pi / 2 - 0.01:
            out.append([round(p[0], 3), round(p[1], 3)])
            continue
        t = min(r / math.tan(half), 0.499 * lu, 0.499 * lv)
        r2, m = t * math.tan(half), [u[k] + v[k] for k in (0, 1)]
        c = [p[k] + m[k] / math.hypot(*m) * r2 / math.sin(half) for k in (0, 1)]
        a0 = math.atan2(p[1] + u[1] * t - c[1], p[0] + u[0] * t - c[0])
        d = (math.atan2(p[1] + v[1] * t - c[1], p[0] + v[0] * t - c[0]) - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(c[0] + r2 * math.cos(a0 + d * k / n), 3), round(c[1] + r2 * math.sin(a0 + d * k / n), 3)] for k in range(n + 1)
        ]
    return out


def arc(cx, cy, r, a0, a1, n=12):
    """points on a circle, degrees clockwise from the rear as seen from above"""
    return [
        [round(cx + r * math.sin(rad(a0 + (a1 - a0) * k / n)), 3), round(cy - r * math.cos(rad(a0 + (a1 - a0) * k / n)), 3)]
        for k in range(n + 1)
    ]


def pill(cx, cy, w, h, n=10):
    """a round-ended field as an outline"""
    r = min(w, h) / 2
    return fillet(
        [[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r * 0.999, n
    )


def Box(x0, a0, x1, a1, src="TOPR", plan=True):
    """the box round a printed word for P.text: s on the panel (turned into plan), or y and z on a wall (plan=False)"""
    a, b = (Y(a0), Y(a1)) if plan else (a0, a1)
    d = dict(x0=x0, y0=a, x1=x1, y1=b, x=(x0 + x1) / 2, y=(a + b) / 2, w=x1 - x0, h=round(a1 - a0, 2))
    return Shape(d, src, "photo" if src[0] != "M" else "drw", 0.1, "letters")


WORK = json.load(open(f"{P.raw}/work/words.json"))
POLAR = json.load(open(f"{P.raw}/work/polwords.json"))
UND = json.load(open(f"{P.raw}/work/under.json"))

# ---------------------------------------------------------------- 3. BODY
W, D, FOOT = pub(306, "SPEC"), pub(132, "SPEC"), m9(2.5, "underside of the bottom plate above the desk")
P.identity = dict(
    brand="Pioneer DJ",
    model="RMX-500",
    type_no="RMX-500",
    maker="Pioneer DJ Corporation (Pioneer Corporation until 2015)",
    category="effects unit (controller)",
    kind="remix station: two effect dials, sampler sounds, release effects",
    decks=0,
    mixer_channels=0,
    year_released=pub(2014, "NEWS", "launch news"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    m9(47.316, "line of the panel at the rear of the plan; the real rear edge of the panel lies 6 mm further in at 46.84"),
    FOOT,
    corner_r=m10(5.0, "corner of the case seen from above, at the foot of the bevel"),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(67, "SPEC"), weight_kg=pub(0.93, "SPEC")),
    measured=dict(
        height_over_knobs_mm=m9(67.09, "desk to the crown of the big knobs"),
        panel_rear_edge_z=m9(46.84, "y 6.04"),
        panel_front_edge_z=m9(37.12, "y 130.48"),
        width_at_the_lower_edge_mm=drw(
            307.7, "M8", "the walls lean out 1.5 degrees below the bevel; 306 is the width at the foot of the bevel", 0.4
        ),
        case_along_the_slope_mm=m10(128.28, "foot of the bevel, rear to front"),
        panel_width_mm=m10(302.34, "flat part, middle"),
        panel_along_the_slope_mm=m10(124.84, "flat part"),
    ),
    feet=dict(count=4, size_mm=[10.6, 10.6], centres_mm=[[19.5, 11.3], [273.5, 11.3], [19.5, 118.8], [273.5, 118.8]]),
    engine=dict(
        body_color="#1c1c1d",
        face_color="#1b1b1c",
        top_color="#202021",
        legend_color="#e6e6e6",
        top_roughness=0.5,
        top_metalness=0.0,
        profile_yz=[
            [6.04, 46.84],
            [130.48, 37.12],
            [132.0, 33.59],
            [130.6, 5.61],
            [128.91, 2.0],
            [1.1, 2.0],
            [0, 5.39],
            [3.99, 43.59],
        ],
    ),
)

# ---------------------------------------------------------------- 4. PIECES OF THE CASE
PAINT, PANEL_FINISH = (
    "#202021",
    "satin black paint with a fine silver speckle (grey #717171 grains in the glare); smoother and plainer on the walls",
)
WP = lambda x, s, h: [round(x - 153, 3), round(s * C + h * N - 66, 3), round(H0 - s * N + h * C, 3)]  # own place in the shell


def PR(poly, h0, h1, x0, s0, **kw):
    """a plan outline [[x, s], ...] of the panel, pulled along the panel normal from h0 to h1, in the shell's own axes"""
    return dict(
        pts=[[round(-(x - x0), 3), round(-(s - s0), 3)] for x, s in poly],
        d=round(h1 - h0, 3),
        at=WP(x0, s0, (h0 + h1) / 2),
        axis=AX_R,
        **kw,
    )


SIDE = [
    [6.041, 46.844],
    [130.479, 37.122],
    [132.0, 33.588],
    [130.603, 5.609],
    [128.909, 2.005],
    [1.097, 2.002],
    [0, 5.390],
    [3.992, 43.590],
]
SIDEP = dict(side=[[round(y - 66, 3), z] for y, z in SIDE], w=330)
ENDS = [[0, -70], [353.10, -70], [351.4, -3.404], [349.57, 0], [349.57, 30], [0, 30]]
LOWS = [[0, 1.5], [350.98, 1.5], [352.245, 5.39], [400, 5.4], [400, 80], [0, 80]]
UP_L, UP_R = dict(rz=ENDS, at=WP(351.4, 68.47, 0), axis=AX_N), dict(rz=ENDS, at=WP(-45.4, 68.47, 0), axis=AX_N)
LO_L, LO_R = dict(rz=LOWS, at=[198.4, -0.58, 0]), dict(rz=LOWS, at=[-198.4, -0.58, 0])
CORN = [
    (10.09, 9.33, -20, 10.09, -20, 8.475),
    (10.06, 127.63, -20, 10.06, 128.485, 160),
    (295.91, 9.33, 295.91, 330, -20, 8.475),
    (295.94, 127.63, 295.94, 330, 128.485, 160),
]
CROSS = [
    [-20, 8.475],
    [10.09, 8.475],
    [10.09, -20],
    [295.91, -20],
    [295.91, 8.475],
    [330, 8.475],
    [330, 128.485],
    [295.94, 128.485],
    [295.94, 160],
    [10.06, 160],
    [10.06, 128.485],
    [-20, 128.485],
]
MOUTH = [
    [6.82, -6.0],
    [6.82, 2.0],
    [9.94, 31.87],
    [10.18, 32.93],
    [10.53, 33.94],
    [10.99, 34.86],
    [11.54, 35.71],
    [12.17, 36.48],
    [12.89, 37.15],
    [13.69, 37.73],
    [14.55, 38.21],
    [15.48, 38.59],
    [16.45, 38.85],
    [17.48, 39.0],
    [18.55, 39.03],
    [116.91, 31.35],
    [118.01, 31.12],
    [119.03, 30.79],
    [119.97, 30.36],
    [120.83, 29.85],
    [121.61, 29.24],
    [122.3, 28.56],
    [122.89, 27.79],
    [123.38, 26.96],
    [123.78, 26.05],
    [124.06, 25.07],
    [124.24, 24.03],
    [124.3, 22.93],
    [123.2, 2.01],
    [122.8, -6.0],
]


def rocker(cx, cs, a0, a1, r0, r1, cr, flip=False):
    """outline of a level rocker or its opening: a piece of a ring with round corners"""
    q = arc(cx, cs, r0, a0, a1, 10) + arc(cx, cs, r1, a1, a0, 10)
    return fillet(q, [cr if k in (0, 10, 11, 21) else 0 for k in range(22)], 5)


HOLE = lambda x, s, dia: dict(cyl=[dia, 9], at=WP(x, s, -7), axis=AX_N, cut=True)
CUTS = [
    dict(
        side=[[y - 66, z] for y, z in [[2.4, -1.0], [6.0, 41.5], [7.5, 44.5], [128.2, 35.1], [129.7, 32.6], [128.3, -1.0]]],
        w=288,
        at=[0.5, 0, 0],
        cut=True,
    ),
    dict(side=[[round(y - 66, 2), z] for y, z in MOUTH], w=16, at=[2.5 - 153, 0, 0], cut=True),
    dict(cyl=[107.0, 12], at=WP(DL, DS, -7), axis=AX_N, cut=True),
    dict(cyl=[107.0, 12], at=WP(DR, DS, -7), axis=AX_N, cut=True),
    HOLE(129.44, 23.75, 10.77),
    HOLE(176.55, 23.75, 10.77),
    HOLE(152.96, 68.44, 8.62),
    dict(rz=[[0, -9], [9.965, -9], [9.965, -0.9], [12.35, 0.3], [0, 0.3]], at=WP(152.96, 113.0, 0), axis=AX_N, cut=True),
    PR(pill(152.96, 53.92, 10.98, 4.45), -7, 2, 152.96, 53.92, cut=True),
    PR(pill(152.96, 95.96, 10.98, 4.45), -7, 2, 152.96, 95.96, cut=True),
    PR(pill(152.92, 39.90, 24.87, 6.40), -7, 2, 152.92, 39.9, cut=True),
    PR(rocker(DL, DS, -145.08, -118.70, 59.94, 66.42, 1.4), -7, 2, 35.4, 111.0, cut=True),
    PR(rocker(DR, DS, 34.92, 61.30, 59.94, 66.42, 1.4), -7, 2, 273.5, 26.0, cut=True),
    dict(box=[27.02, 14.12, 6], r=0.83, at=WP(153.0, 23.82, -4), axis=AX_N, cut=True),
    dict(box=[7.1, 3.1, 8], r=1.2, at=[20.3 - 153, 7.0 - 66, 33.4], axis=[0, -0.9946, 0.1039], cut=True),
]
CORNER = [
    dict(
        rz=[[0, -70], [6.745, -70], [5.0, -3.404], [3.2, 0], [0, 0]],
        at=WP(cx, cs, 0),
        axis=AX_N,
        within=[SIDEP, LO_L if cx < 153 else LO_R, PR([[x0, s0], [x1, s0], [x1, s1], [x0, s1]], -80, 10, cx, cs)],
    )
    for cx, cs, x0, x1, s0, s1 in CORN
]
SADDLE = [[-1.7, 0], [1.7, 0], [1.7, 3.33], [1.1, 3.12], [0.55, 3.05], [0, 3.02], [-0.55, 3.05], [-1.1, 3.12], [-1.7, 3.33]]
BRIDGES = [
    dict(pts=SADDLE, d=6.5, at=WP(152.95, 39.9, -3.5), axis=AX_N),
    dict(
        pts=SADDLE,
        d=6.6,
        at=WP(DL + 63.18 * math.sin(rad(-131.9)), DS - 63.18 * math.cos(rad(-131.9)), -3.5),
        axis=AX_N,
        turn=-131.9,
    ),
    dict(
        pts=SADDLE, d=6.6, at=WP(DR + 63.18 * math.sin(rad(48.1)), DS - 63.18 * math.cos(rad(48.1)), -3.5), axis=AX_N, turn=48.1
    ),
]
SHELL = [dict(SIDEP, within=[UP_L, UP_R, LO_L, LO_R, PR(CROSS, -80, 10, 153, 68.47)])] + CUTS + CORNER + BRIDGES
P.part(
    "shell",
    "Upper shell: panel, front wall, rear wall and both end walls in one moulding",
    "chassis",
    dict(w=W, d=D, h=m9(44.84, "lower edge at z 2.0 to the rear edge of the panel at z 46.84")),
    look=dict(type="chassis"),
    dims=dict(
        lean_deg=m9(4.467, "panel, down toward the player", 0.03),
        panel_w=m10(302.34, "flat panel, in the middle"),
        panel_along_slope=m10(124.84, "flat panel"),
        panel_end_radius=m10(351.0, "both ends of the panel are bowed outward", 5),
        case_end_radius=m10(
            351.4, "both ends at the foot of the bevel; the middle stands 5.0 mm further out than the corners", 5
        ),
        corner_r=m10(
            5.0, "four corners at the foot of the bevel, middle of the arc 10.09 from the end and 5.0 from the rear edge"
        ),
        corner_r_panel=m10(5.07, "the same corners at the edge of the panel; the bevel moves the middle of the arc 1.7 in"),
        bevel_h=ang_(3.40, "bevel round the panel, square to it"),
        bevel_in_rear_front=m9(1.72, "bevel, inward, front and rear"),
        bevel_in_ends=ang_(1.83, "bevel, inward, at the ends"),
        wall_draft_deg=m9(1.5, "all four walls lean outward below the bevel, against the panel normal", 0.2),
        lower_bevel_h=m9(3.39, "bevel at the lower edge, z 2.0 to 5.4"),
        lower_bevel_in=m9(1.1, "rear; front 1.7"),
        width_lower_edge=drw(307.7, "M8", "at z 5.4", 0.4),
        wall=est(2.4, "usual wall of such an ABS case; not seen on any picture", 0.6),
        panel_thickness=est(2.2, "usual wall of such an ABS case", 0.6),
        dial_opening_dia=est(107.0, "hidden under the ribbed ring of the dial", 1.5),
        auto_tap_hole_dia=m10(10.77, "holes of AUTO and TAP"),
        signal_flow_hole_dia=m10(8.62, "hole"),
        release_dish_dia=m10(23.57, "round dish at the panel"),
        release_hole_dia=m10(19.93, "lower edge of the dish"),
        release_dish_depth=ang_(0.9, "dish", 0.15),
        pill_hole_w=m10(10.91, "CUSTOMIZE SHIFT and RELEASE type key"),
        pill_hole_d=m10(4.34, "the same"),
        nudge_hole_w=top_(24.87, "round-ended opening"),
        nudge_hole_d=top_(6.4, "round-ended opening", 0.15),
        nudge_bridge_w=m10(3.3, "painted bridge between the two keys, a shallow saddle 0.17 to 0.48 below the panel", 0.15),
        level_hole_r0=m11(59.94, "inner side, from the middle of the dial"),
        level_hole_r1=m11(66.42, "outer side"),
        level_hole_span_deg=m11(26.38, "opening of each LEVEL rocker"),
        window_hole_w=ang_(27.02, "opening of the display window, fitted on 227 edge points"),
        window_hole_d=ang_(14.12, "opening of the display window"),
        window_hole_r=ang_(0.83, "corners; the 2.55 of the line drawing is not real", 0.2),
        left_mouth=dict(
            y0=m9(6.82, "open left end, at the foot"),
            y1=m9(124.3, "open left end"),
            z1=m9(39.03, "highest place"),
            corner_r_rear=m9(8.3, "rear upper corner"),
            corner_r_front=m9(8.2, "front upper corner"),
        ),
        lock_slot=dict(w=drw(7.1, "M8", "slot"), hgt=drw(3.1, "M8", "slot")),
    ),
    profile=dict(
        kind="solids",
        solids=SHELL,
        c="drw",
        src="M9+M10+ANGLE",
        tol=0.15,
        base="the desk",
        outline_yz=SIDE,
        mouth_yz=MOUTH[1:-1],
        note="outline_yz = side view [y, z] from the desk, pulled along the width; mouth_yz = the open left end. The end walls are parts of a cone round (351.4, s 68.47) and its mirror image: radius 349.57 at the panel, 351.4 at the foot of the bevel, + 0.0255 per mm further down",
    ),
    material="moulded plastic (est ABS; a review calls the unit largely plastic), painted",
    colour=PAINT,
    finish=PANEL_FINISH,
    maker_part="DNK6292",
    detail=[
        "Front, rear, right end and panel are one moulding; the left end is open and holds the socket panel.",
        "The bevel round the panel is flat and sharp-edged on the maker's pictures; round its two edges by about 0.3 mm.",
        "The end walls are bowed: seen from above the ends stand 5.0 mm further out in the middle than at the corners.",
        "Rear wall: a large maker lettering (blank zone) and the lock slot. Front wall: a small maker lettering on the left (blank zone). Right end: plain.",
    ],
    refs=[
        ("M9", "side outline and open left end"),
        ("M10", "plan and all openings"),
        ("EXPB", "the shell on its own, No. 44"),
        ("BNOISE", "paint, bevel, corner on a real unit"),
        ("RIGHTP", "plain right end"),
        ("REAR1", "rear wall"),
    ],
    build=[
        "Pull the side outline 306 mm wide and cut both ends with the bowed cones.",
        "Round the four corners: r 5.0 at the foot of the bevel, growing 0.026 per mm downward.",
        "Hollow it out from below, open the left end along mouth_yz.",
        "Cut the openings square to the panel.",
        "Leave the painted bridges in the NUDGE and LEVEL openings.",
        "Fine silver speckle in the paint.",
    ],
    unknown=["wall thickness and ribs inside (only drawn in the exploded view)", "exact speckle of the paint"],
)

# bottom plate: outline in plan, tabs at the six screws
SCREWS = {
    k: [round((UND[k][0] + a) / 2, 1), round((UND[k][1] + b) / 2, 1)]
    for k, a, b in (
        ("rear right", 289.9, 10.1),
        ("rear mid", 196.9, 10.05),
        ("rear left", 35.0, 10.0),
        ("front right", 287.8, 117.2),
        ("front mid", 171.9, 118.75),
        ("front left", 61.9, 117.3),
    )
}
STUDS = [[round(v, 1) for v in UND[f"stud{i}"]] for i in range(1, 6)]
edge_r = lambda y: 302.8 - (349 - math.sqrt(349**2 - (y - 65.4) ** 2))
BP = [[10.1, 4.2]]
for k in ("rear left", "rear mid", "rear right"):
    x = SCREWS[k][0]
    BP += [[x - 5.3, 4.2], [x - 5.3, 2.8], [x + 5.3, 2.8]] + ([[x + 5.3, 4.2]] if k != "rear right" else [])
BP += [[edge_r(6.5) - 1.2, 3.6]] + [[round(edge_r(y), 2), y] for y in range(8, 124, 9)] + [[edge_r(124) - 1.5, 126.6]]
for k in ("front right", "front mid", "front left"):
    x = SCREWS[k][0]
    BP += ([[x + 5.3, 126.2]] if k != "front right" else []) + [[x + 5.3, 127.4], [x - 5.3, 127.4], [x - 5.3, 126.2]]
BP += [[12.6, 126.2], [10.1, 123.6]]
own = lambda x, y: [round(x - 156.4, 2), round(y - 65.4, 2)]
DENT_R, DENT_O = [("round_dent_right", "floor_r"), ("round_dent_left", "floor_l")], ["obl1", "obl2", "obl3", "obl4"]
mid = lambda k: ((UND[k][0] + UND[k][2]) / 2, (UND[k][1] + UND[k][3]) / 2)
BUMPS = (
    [dict(rz=[[0, 0.9], [9.4, 0.9], [3.2, 6.0], [0, 6.0]], at=own(*mid(k)) + [0]) for k, _ in DENT_R]
    + [dict(inset=[[0, 0.9], [6.6, 6.0]], w=23.6, d=17.0, r=8.4, at=own(*mid(k)) + [0]) for k in DENT_O]
    + [dict(cyl=[12.0, 2.0], at=own(*q) + [0.9]) for q in SCREWS.values()]
)
DIPS = (
    [dict(rz=[[0, -1], [9.35, -1], [8.4, 0], [2.0, 5.0], [0, 5.0]], at=own(*mid(k)) + [0], cut=True) for k, _ in DENT_R]
    + [dict(inset=[[-0.6, -1], [0.6, 0], [7.0, 5.0]], w=23.6, d=16.4, r=8.0, at=own(*mid(k)) + [0], cut=True) for k in DENT_O]
    + [dict(cyl=[10.3, 2.9], at=own(*q) + [-1], cut=True) for q in SCREWS.values()]
)
Z = lambda what, k, **kw: dict(
    what=what, x=[round(UND[k][0], 1), round(UND[k][2], 1)], y=[round(UND[k][1], 1), round(UND[k][3], 1)], **kw
)
P.part(
    "bottom_plate",
    "Bottom plate, sheet steel, with a bent-up flange behind the sockets",
    "plate",
    dict(
        w=drw(292.7, "EXPA", "x 10.1 to 302.8", 1.0),
        d=und_(124.6, "y 2.8 to 127.4 over the screw tabs"),
        h=est(1.0, "usual sheet of such a chassis", 0.2),
    ),
    look=dict(type="plate"),
    dims=dict(
        underside_z=m9(2.5, "0.5 above the lower edge of the shell"),
        seat_dia=und_(10.3, "round sunk seats of the six screws", 0.5),
        seat_depth=est(1.9, "the screw heads lie about flush; no picture shows the depth", 0.7),
        tab_w=und_(10.6, "tab at each screw", 0.8),
        round_dent_dia=und_(17.0, "two round dents pressed inward, read 18.2 and 15.7", 1.4),
        round_dent_floor_dia=und_(3.9, "flat middle", 0.5),
        oblong_dent_w=und_(23.2, "four oblong dents, read 21.5 to 24.8", 1.6),
        oblong_dent_d=und_(16.0, "read 14.4 to 17.6", 1.6),
        oblong_floor_w=und_(11.0, "flat middle"),
        oblong_floor_d=und_(3.3, "flat middle"),
        dent_depth=est(5.0, "sides of about 45 degrees in the photos", 1.5),
        dent_centres=[
            [round(v, 1) for v in mid(k)] for k in ("round_dent_right", "round_dent_left", "obl1", "obl2", "obl3", "obl4")
        ],
        flange_x=drw(9.4, "EXPA", "flange behind the sockets", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[own(*q) for q in BP], h=1.0)]
        + BUMPS
        + DIPS
        + [dict(box=[1.0, 109.0, 27.0], at=[9.9 - 156.4, 66.0 - 65.4, 0.5], colour="#8d8f92", metal=True)],
        c="photo",
        src="UNDER+EXPA",
        tol=1.2,
        base="its underside, 2.5 mm above the desk",
        note="x and y from the middle of the plate; the underside is read from a photo laid flat with the four feet and six screws, checked against the exploded view (1.0 mm apart in the mean)",
    ),
    printed=dict(
        where="underside, light grey",
        colour="#b9bcc4",
        letters_mm=2.1,
        zones=[
            Z("maker lettering, leave blank", "logo"),
            Z("company name line, English", "corp"),
            Z("company name line, Chinese", "corp_cn"),
            Z("thin upright line", "line1"),
            Z("REMIX STATION", "remix"),
            Z("TABLE DE REMIXAGE", "table"),
            Z("the same in Chinese", "remix_cn"),
            Z("MODEL RMX-500", "model"),
            Z("MODELE RMX-500", "modele"),
            Z("the same in Chinese", "model_cn"),
            Z("5 V, DC sign, 600 mA", "five"),
            Z("MADE IN MALAYSIA", "made"),
            Z("FABRIQUE EN MALAISIE", "fab"),
            Z("the same in Chinese", "made_cn"),
            Z("thin upright line", "line2"),
            Z("FCC mark", "fcc"),
            Z("framed: CAN ICES-3 (B) / NMB-3 (B)", "ices"),
            Z("crossed-out bin", "bin"),
            Z("CE mark", "ce"),
            Z("RCM mark", "rcm"),
            Z("VCCI mark", "vcci"),
            Z("ring with 10", "ten"),
            Z("round sign, wet use", "x1"),
            Z("round sign, 2000 m", "m2000"),
            Z("EAC mark", "eac"),
            Z("DESIGNED BY PIONEER IN JAPAN", "des"),
            Z("the same in French", "con"),
            Z("the same in Chinese", "des_cn"),
            Z("thin frame round two lines of small italic print (FCC text)", "frame"),
            Z("oval with DRW2310 S&E", "oval"),
            Z("white label with a serial number: private, leave blank", "label"),
        ],
    ),
    material="painted steel sheet (part number DNA = metal)",
    colour="#26272a",
    finish="matt dark grey paint with a fine grain",
    maker_part="DNA1454",
    detail=[
        "Seen from below the right end of the unit is on the left.",
        "The plate lies 0.5 mm above the lower edge of the shell with a dark gap of 1 to 2 mm round it.",
        "Behind the socket panel the sheet is bent up and carries the sockets; bare steel shows through the gaps round the phono sockets.",
    ],
    refs=[("UNDER", "almost the whole underside"), ("UNDER2", "one end of it, sharp"), ("EXPA", "the plate on its own, No. 8")],
    build=[
        "Cut the outline with a tab at each of the six screws, right end bowed like the shell.",
        "Press two round and four oblong dents inward, and a round seat at each screw.",
        "Bend up the left flange with the socket holes.",
        "Print the light grey text; leave logo and label blank.",
    ],
    unknown=["sheet thickness", "depth of the dents and seats", "places on the underside are only good to about 1 mm"],
)
P.part(
    "stud",
    "Press-in stud in the bottom plate, toothed rim",
    "other",
    dict(dia=und_(8.0, "silver toothed disc, five of them", 0.4), h=est(0.3, "nearly flush", 0.2)),
    look=dict(type="other"),
    dims=dict(hole_dia=und_(2.6, "dark hole in the middle", 0.5), teeth=photo(30, "UNDER2", "counted on the sharpest photo", 4)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[7.4, 0.3])]
        + [dict(box=[8.0, 0.42, 0.3], at=[0, 0, 0], turn=12 * k) for k in range(15)]
        + [dict(cyl=[2.6, 0.02], at=[0, 0, 0.3], colour="#2a2a2c")],
        c="photo",
        src="UNDER+UNDER2",
        tol=0.4,
        base="underside of the plate",
    ),
    material="zinc plated steel",
    colour="#c9c9c6",
    finish="bare bright metal",
    refs=[("UNDER", "all five"), ("UNDER2", "toothed rim from close up"), ("EXPA", "the standoffs inside")],
    build=["Flat disc dia 8 with about 30 small teeth, a hole dia 2.6 in the middle."],
    unknown=["length of the standoff inside"],
)
P.part(
    "foot",
    "Rubber foot, square",
    "foot",
    dict(w=und_(10.6, "read 10.4 to 11", 0.4), d=und_(10.6, "read 10.4 to 11", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        dome_dia=photo(5.3, "SP_FOOT", "low round bump in the middle", 0.6),
        dome_h=est(0.49, "the same foot VEB1349 on the TORAIZ AS-1, read on the maker's side view", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [1.5, 0.06], [2.2, 0.25], [2.65, 0.49], [0, 0.49]]),
            dict(inset=[[0.75, 0.49], [0.38, 1.47], [0, 1.47], [0, 2.5]], w=10.6, d=10.6, r=0.3),
        ],
        c="photo",
        src="UNDER+SP_FOOT",
        tol=0.3,
        base="the desk",
    ),
    material="black rubber, self-adhesive",
    colour="#161617",
    finish="matt",
    maker_part="VEB1349",
    refs=[("SP_FOOT", "the foot on its own"), ("UNDER", "all four feet"), ("M9", "height")],
    build=["Square plate with sides that lean in and a shallow round bump in the middle."],
    unknown=["exact step of the side"],
)
P.part(
    "screw_bottom",
    "Case screw with cross recess",
    "screw",
    dict(dia=und_(6.0, "head, read 5.7 to 6.4", 0.5), h=photo(2.0, "SP_SCRB", "head height against its diameter", 0.4)),
    look=dict(type="other"),
    dims=dict(
        cross_len=photo(3.4, "SP_SCRB", "cross recess", 0.5),
        cross_w=photo(0.8, "SP_SCRB", "cross recess", 0.3),
        thread_dia=pub(3.0, "EXPAL", "BPZ30P080FTB = M3 x 8"),
        length=pub(8.0, "EXPAL", "BPZ30P080FTB = M3 x 8"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.7], [2.6, 1.4], [1.7, 1.85], [0, 2.0]]),
            dict(box=[3.4, 0.8, 2.0], at=[0, 0, 0.8], cut=True),
            dict(box=[0.8, 3.4, 2.0], at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="SP_SCRB+UNDER",
        tol=0.4,
        base="underside of the head",
    ),
    material="steel, black finish",
    colour="#5b5a58",
    finish="dark, worn to grey metal on used units",
    maker_part="BPZ30P080FTB",
    refs=[("SP_SCRB", "the screw on its own"), ("UNDER", "all six in their seats"), ("EXPA", "No. 28")],
    build=["Low domed head with a cross recess, in a round seat of the bottom plate."],
)
P.part(
    "screw_end",
    "Flat black screw of the socket panel",
    "screw",
    dict(dia=m9(6.0, "head"), h=photo(0.9, "SP_SCRE", "head height against its diameter", 0.3)),
    look=dict(type="other"),
    dims=dict(
        cross_len=m9(2.65, "cross recess"), cross_w=m9(0.75, "cross recess"), length=photo(8.0, "SP_SCRE", "below the head", 1.0)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.3], [2.4, 0.75], [0, 0.9]]),
            dict(box=[2.65, 0.75, 1.2], at=[0, 0, 0.3], cut=True),
            dict(box=[0.75, 2.65, 1.2], at=[0, 0, 0.3], cut=True),
        ],
        c="drw",
        src="M9+SP_SCRE",
        tol=0.3,
        base="underside of the head",
    ),
    material="blackened steel",
    colour="#1c1c1e",
    finish="satin black",
    maker_part="DBA1290",
    refs=[("SP_SCRE", "the screw on its own"), ("LEFTP", "both in place"), ("EXPA", "No. 29")],
    build=["Very flat domed head with a cross recess."],
)

# socket panel in the left end: own x = y - 66 (toward the player), own y = 20 - z (down), height = outward
EP = lambda y, z: [round(y - 66, 3), round(20 - z, 3)]


def grow(Q, d):
    """move a closed outline of close points outward by d (inward when negative)"""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1]))
    out = []
    for i, p in enumerate(Q):
        a, b = Q[i - 1], Q[(i + 1) % len(Q)]
        n1, n2 = [(q[1] - r[1], -(q[0] - r[0])) for r, q in ((a, p), (p, b))]
        l1, l2 = math.hypot(*n1) or 1, math.hypot(*n2) or 1
        n = [n1[0] / l1 + n2[0] / l2, n1[1] / l1 + n2[1] / l2]
        k = d * (1 if area > 0 else -1) / max(0.3, (n[0] ** 2 + n[1] ** 2) / 2)
        out.append([round(p[0] + n[0] * k, 3), round(p[1] + n[1] * k, 3)])
    return out


PLATE_YZ = [q for q in grow([[6.90, 2.33]] + MOUTH[2:-2] + [[123.22, 2.33]], -0.45)]
POCKET = [
    [12.37, 29.6],
    [12.37, 30.68],
    [13.07, 37.38],
    [13.4, 38.0],
    [14.1, 38.4],
    [15.03, 38.49],
    [24.8, 38.01],
    [25.52, 37.69],
    [26.06, 37.14],
    [26.35, 36.43],
    [26.38, 35.89],
    [25.96, 30.6],
    [25.77, 29.91],
    [25.34, 29.37],
    [24.73, 29.03],
    [24.02, 28.94],
    [21.42, 29.14],
]
NOTCH1 = fillet(
    [[28.86, 40.0], [28.60, 34.94], [28.36, 31.69], [37.76, 31.43], [38.01, 34.20], [38.45, 40.0]], [0, 0, 3.0, 3.0, 0, 0]
)
NOTCH2 = fillet(
    [[59.62, 38.0], [59.32, 33.0], [59.08, 29.29], [70.45, 28.87], [70.73, 32.5], [71.15, 38.0]], [0, 0, 3.0, 3.0, 0, 0]
)
RCA_Y, SZ_Z = (43.625, 57.683, 71.695, 85.754), 16.64
circle = lambda y, z, r, n=40: [
    EP(y + r * math.cos(2 * math.pi * k / n), z + r * math.sin(2 * math.pi * k / n)) for k in range(n)
]
rect_yz = lambda y0, y1, z0, z1, r: [EP(*q) for q in fillet([[y0, z0], [y1, z0], [y1, z1], [y0, z1]], r)]
HOOK = [
    [10.40, 27.53],
    [10.99, 28.36],
    [11.70, 29.04],
    [12.37, 29.57],
    [17.94, 34.02],
    [18.42, 34.33],
    [18.92, 34.51],
    [19.42, 34.58],
    [19.92, 34.55],
    [20.39, 34.41],
    [20.83, 34.19],
    [21.23, 33.89],
    [21.55, 33.52],
    [21.80, 33.09],
    [21.96, 32.61],
    [22.02, 32.08],
    [21.95, 31.52],
    [20.39, 24.56],
    [20.20, 23.70],
    [19.90, 22.91],
    [19.59, 22.22],
    [19.2, 21.85],
    [18.7, 21.75],
    [18.15, 21.95],
    [17.65, 22.80],
    [18.12, 23.33],
    [18.45, 23.75],
    [18.69, 24.21],
    [18.87, 24.68],
    [18.97, 25.17],
    [19.01, 25.67],
    [18.97, 26.16],
    [18.87, 26.64],
    [18.69, 27.11],
    [18.46, 27.55],
    [18.15, 27.95],
    [17.79, 28.31],
    [17.36, 28.63],
    [16.89, 28.88],
    [16.4, 29.05],
    [15.9, 29.14],
    [15.4, 29.16],
    [14.91, 29.11],
    [14.43, 29.0],
    [13.97, 28.81],
    [13.54, 28.57],
    [13.15, 28.26],
    [12.8, 27.89],
    [12.5, 27.47],
    [12.26, 27.0],
    [11.99, 26.34],
    [11.82, 26.07],
    [11.57, 25.87],
    [11.26, 25.76],
    [10.93, 25.77],
    [10.61, 25.9],
    [10.36, 26.13],
    [10.21, 26.43],
    [10.2, 27.0],
]
HOOKFOOT = [
    [21.36, 28.88],
    [20.39, 24.56],
    [20.20, 23.70],
    [19.90, 22.91],
    [19.59, 22.22],
    [19.2, 21.85],
    [18.7, 21.75],
    [18.15, 21.95],
    [17.65, 22.80],
    [18.45, 23.75],
    [18.87, 24.68],
    [19.01, 25.67],
    [18.87, 26.64],
    [18.46, 27.55],
    [17.79, 28.31],
    [16.89, 28.88],
    [18.0, 28.9],
]
FACE_H = [
    circle(15.50, SZ_Z, 4.965),
    rect_yz(21.25, 34.20, 9.41, 21.86, 1.2),
    rect_yz(36.59, 92.80, 9.57, 23.70, 7.07),
    circle(115.72, SZ_Z, 4.01),
    [
        EP(*q)
        for q in [
            [101.68 + 6.26 * math.cos(rad(a)), min(22.14, max(11.12, 16.64 + 6.26 * math.sin(rad(a))))] for a in range(0, 360, 6)
        ]
    ],
]
BACK_H = [circle(15.50, SZ_Z, 4.965), rect_yz(21.25, 34.20, 9.41, 21.86, 1.2), circle(115.72, SZ_Z, 4.01), FACE_H[4]] + [
    circle(y, SZ_Z, 6.6) for y in RCA_Y
]
sunk = lambda Q: dict(xy=[EP(*q) for q in Q], h=6.0, at=[0, 0, 0.4], cut=True)
P.part(
    "end_panel",
    "Socket panel in the open left end",
    "panel",
    dict(w=m9(116.25, "y 7.55 to 123.8"), hgt=m9(35.7, "z 2.78 to 38.5"), h=est(2.0, "usual wall; not seen", 0.5)),
    look=dict(type="panel"),
    dims=dict(
        face_x=end_(5.0, "its flat face lies 5 mm inside the bowed end wall of the shell", 0.5),
        gap_to_shell=m9(0.45, "dark gap along the opening", 0.1),
        lower_corner_r=m9(1.1, "two lower corners"),
        dc_hole_dia=m9(9.93, "round opening"),
        usb_hole_w=m9(12.95, "opening"),
        usb_hole_hgt=m9(12.45, "opening"),
        usb_hole_r=m9(1.2, "opening"),
        rca_field_w=m9(56.21, "sunk round-ended field round the four phono sockets"),
        rca_field_hgt=m9(14.13, "the same"),
        rca_field_depth=est(1.2, "a step is seen in the photos, its depth is not", 0.5),
        rca_hole_dia=m9(13.2, "four round holes in the sunk field", 0.3),
        phones_hole_dia=m9(12.52, "round opening with a flat above and below, 11.02 between the flats"),
        vol_hole_dia=m9(8.02, "round opening"),
        notch_w=[
            m9(9.41, "cut-out of the ON/STANDBY switch, open at the upper edge"),
            m9(11.41, "cut-out of the SIGNAL LEVEL switch"),
        ],
        hook_pocket_w=m9(14.0, "sunk field behind the cord hook"),
        hook_pocket_depth=est(1.6, "seen in shade only", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[EP(*q) for q in PLATE_YZ], holes=BACK_H, h=0.8),
            dict(xy=[EP(*q) for q in PLATE_YZ], holes=FACE_H, h=1.2, at=[0, 0, 0.8]),
            sunk(POCKET),
            dict(sunk(NOTCH1), at=[0, 0, -1]),
            dict(sunk(NOTCH2), at=[0, 0, -1]),
        ],
        c="drw",
        src="M9+ENDR",
        tol=0.15,
        base="its inner face, 7 mm inside the end",
        world_yz=dict(points=PLATE_YZ),
        note="world_yz = outline in depth and height above the desk; own x = toward the player from y 66, own y = down from z 20, height = outward",
    ),
    material="moulded plastic (est ABS)",
    colour="#1d1d1e",
    finish="fine matt grain, unpainted, a little greyer than the shell; light grey print",
    maker_part="DNK6314",
    detail=[
        "The flat panel stands back in the bowed end: 5.0 mm in the middle, almost level near the corners.",
        "Two cut-outs at its upper edge show the slide switches; the edges lean with the slope of the panel.",
        "Two flat black screws hold it, one of them inside the cord hook.",
    ],
    refs=[
        ("M9", "outline, openings, print"),
        ("ENDR", "maker render straight on"),
        ("BEND", "real unit, large"),
        ("DJWEND", "real unit from above: depth of everything"),
        ("EXPA", "the panel on its own, No. 10"),
    ],
    build=[
        "Flat panel 0.45 mm smaller than the open end.",
        "Openings for DC, USB, phones and volume; a sunk round-ended field with four holes for the phono sockets.",
        "Two cut-outs for the slide switches and the pocket behind the hook.",
    ],
    unknown=["thickness", "depth of the sunk field and of the pocket"],
)
P.part(
    "cord_hook",
    "Cord hook over the DC socket",
    "other",
    dict(
        w=m9(11.84, "y 10.18 to 22.02"),
        hgt=m9(12.83, "z 21.75 to 34.58"),
        h=end_(2.9, "panel face at x 5.0 to the face of the hook at x 2.1", 0.5),
    ),
    look=dict(type="other"),
    dims=dict(
        inner_arc_r=m9(3.5, "round the screw at y 15.5, z 25.66; the render shows 4.0", 0.4),
        plate_t=est(1.8, "the cord of about 4 mm slides in behind it", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[EP(y + 50.5, z - 8.0) for y, z in HOOK], h=1.8, at=[0, 0, 1.1]),
            dict(xy=[EP(y + 50.5, z - 8.0) for y, z in HOOKFOOT], h=1.2),
        ],
        c="drw",
        src="M9+ENDR",
        tol=0.3,
        base="face of the socket panel",
        world_yz=dict(points=HOOK),
        note="world_yz = outline in depth and height above the desk; own middle at y 15.5, z 28",
    ),
    material="moulded in one piece with the socket panel",
    colour="#1d1d1e",
    finish="fine matt grain",
    maker_part="DNK6314",
    detail=[
        "A sickle-shaped plate that stands off the panel; its lower end curls round the screw. The cord of the adaptor is laid behind it."
    ],
    refs=[
        ("M8", "how the cord runs, No. 1"),
        ("M9", "outline"),
        ("BEND", "real unit"),
        ("DJWEND", "from above, cord plugged in"),
    ],
    build=[
        "Pull the outline 1.8 mm thick, stand it 1.1 mm off the panel on a foot at its front limb.",
        "Round the edges by 0.3 mm.",
    ],
    unknown=["how it is joined to the panel behind"],
)
P.part(
    "lock_slot",
    "Security lock slot in the rear wall",
    "socket",
    dict(w=drw(7.1, "M8", "slot"), hgt=drw(3.1, "M8", "slot"), protrude=est(0.02, "an opening in the wall", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(frame_w=drw(21.9, "M8", "thin oval line round slot and lock sign"), frame_hgt=drw(8.9, "M8", "the same")),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.0, 3.0, 0.02], r=1.2, colour="#050505")],
        c="drw",
        src="M8",
        tol=0.4,
        base="the rear wall",
    ),
    material="opening in the shell, a metal part behind it (est)",
    colour="#050505",
    finish="dark opening",
    refs=[("M8", "drawing with sizes, No. 2"), ("REAR1", "real unit straight on"), ("BREAR", "real unit, large")],
    build=["Cut a round-ended slot 7.1 x 3.1 through the rear wall."],
    unknown=["what lies behind the slot"],
)

# ---------------------------------------------------------------- 5. THE TWO DIALS: every piece on the panel plane, heights above the panel, middle of the dial = own middle
BLACKP, SATIN = "#1a1a1b", "#262628"
AMBER, REDA, BLUE, REDK, ORANGE, GREEN = "#ecb05f", "#df5b47", "#6da5fa", "#e8283c", "#ff9a1e", "#ccf35d"
SMOKE = "#4a4643"
top_line = lambda r0, r1, up=0.0, step=2.0: [
    [
        round(r0 + (r1 - r0) * k / max(1, round((r1 - r0) / step)), 3),
        round(bowl(r0 + (r1 - r0) * k / max(1, round((r1 - r0) / step))) + up, 3),
    ]
    for k in range(max(1, round((r1 - r0) / step)) + 1)
]
P.part(
    "dial_deck",
    "Ribbed black ring of a dial, with the floor under the keys",
    "ring",
    dict(dia=m10(113.92, "foot of the ring on the panel"), h=ang_(2.96, "upper edge above the panel", 0.1)),
    look=dict(type="other"),
    dims=dict(
        side_h=ang_(1.5, "upright side"),
        top_dia=top_(106.9, "upper edge of the ribbed slope"),
        rib_count=top_(23, "fine turned grooves on the slope, counted 22 to 25", 2),
        inner_dia=est(106.5, "outer edge of the chrome ring, no gap seen", 0.4),
        floor_h=est(-6.0, "floor under the keys, never seen", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [10.5, -7.5],
                    [53.4, -7.5],
                    [53.4, -0.05],
                    [56.96, -0.05],
                    [56.96, 1.5],
                    [53.45, 2.96],
                    [53.25, 2.9],
                    [53.25, -6.0],
                    [10.5, -6.0],
                    [10.5, -7.5],
                ]
            )
        ],
        c="photo",
        src="ANGLE+TOPR+M10",
        tol=0.15,
        base="the panel",
    ),
    material="moulded in one piece with the upper shell (exploded view)",
    colour="#141415",
    finish="gloss black, about 23 fine concentric grooves on the sloping face that split the light into a fan",
    maker_part="DNK6292",
    detail=[
        "Modelled as a piece of its own because its finish differs from the painted panel.",
        "Upright side 1.5 mm, then a slope 3.5 mm wide up to the chrome ring.",
    ],
    refs=[
        ("M11", "circles"),
        ("ANGLE", "side and slope"),
        ("BOVER", "grooves on a real unit"),
        ("EXPB", "it belongs to the shell, No. 44"),
    ],
    build=["Turn the outline.", "Bump map or real grooves on the slope: 23 rings, pitch 0.16 mm.", "Gloss black, no speckle."],
    unknown=["shape of the floor under the keys"],
)
P.part(
    "dial_ring",
    "Spun metal ring round the keys",
    "ring",
    dict(dia=ang_(106.5, "outer edge"), h=ang_(2.4, "visible part; crest 3.46 above the panel", 0.4)),
    look=dict(type="other"),
    dims=dict(
        crest_dia=top_(104.3, "line between the two faces"),
        inner_dia=top_(100.9, "inner edge"),
        crest_h=ang_(3.46, "above the panel"),
        outer_h=ang_(2.96, "above the panel"),
        inner_h=est(2.6, "the inner face falls toward the keys; the pictures do not give the height", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[50.45, 1.06], [53.25, 1.06], [53.25, 2.96], [52.15, 3.46], [50.45, 2.6], [50.45, 1.06]])],
        c="photo",
        src="ANGLE+TOPR",
        tol=0.2,
        base="the panel",
    ),
    material="aluminium, turned (SPN in the parts list), bright",
    colour="#d4d6d8",
    finish="spun metal: bright, brushed round the ring, a crisp crest between two faces",
    maker_part="DNK6299",
    refs=[
        ("ANGLE", "both faces"),
        ("BOVER", "real unit, large"),
        ("EXPB", "No. 46, one for each dial"),
        ("TOPR", "both edges from above"),
    ],
    build=["Turn the outline.", "Circular brushing (anisotropic)."],
    unknown=["height of the inner edge"],
)
P.part(
    "dial_lens",
    "Clear ring under the metal ring",
    "ring",
    dict(
        dia=est(104.0, "it disappears under the metal ring", 1.5),
        h=est(1.6, "seen only as a dark glassy line in the gap between keys and metal ring", 0.8),
    ),
    look=dict(type="other"),
    dims=dict(inner_dia=top_(100.5, "inner edge, 0.2 beside the keys", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[50.25, -0.6], [52.0, -0.6], [52.0, 1.0], [50.25, 1.0], [50.25, -0.6]])],
        c="photo",
        src="TOPR+EXPB",
        tol=0.8,
        base="the panel",
    ),
    material="clear or smoky plastic",
    colour="#2c2d2f",
    finish="glossy, dark; not lit on any picture",
    maker_part="DNK6300",
    refs=[("EXPB", "No. 47, one for each dial"), ("BNUDGE", "dark gap with small glints on a real unit")],
    build=["Thin glossy ring at the bottom of the gap."],
    unknown=["true outline; the parts list calls it a lens, no picture shows it lit"],
)


def sector(a0, a1, gap=0.3, r0=28.0, r1=52.0, dy=0.0):
    """wedge between two radii directions, its sides moved in by gap; dy: own middle of the key lies dy behind the dial's middle"""
    e = lambda a: (math.sin(rad(a)), -math.cos(rad(a)))
    p = lambda a, r, side: [
        round(r * e(a)[0] + side * gap * math.cos(rad(a)), 3),
        round(r * e(a)[1] + side * gap * math.sin(rad(a)) + dy, 3),
    ]
    far = [p(a0 + (a1 - a0) * k / 6, r1 / math.cos(rad((a1 - a0) / 12)), 0) for k in range(1, 6)]
    return [p(a0, r0, 1), p(a0, r1, 1)] + far + [p(a1, r1, -1), p(a1, r0, -1)]


RING_KEY = (
    [[30.17, -2.5], [50.05, -2.5], [50.05, 3.61], [49.85, 3.77]] + top_line(30.42, 49.6)[::-1] + [[30.17, 0.55], [30.17, -2.5]]
)
SIDE_FIELD = (
    [[30.17, -3.5], [50.05, -3.5], [50.05, 3.61], [49.85, 3.77]] + top_line(30.42, 49.6)[::-1] + [[30.17, 0.55], [30.17, -3.5]]
)
PLATE = (
    [[10.5, -4.6], [29.6, -4.6], [29.6, 0.45], [29.3, bowl(29.3)]]
    + top_line(19.75, 29.0)[::-1]
    + [[19.55, -0.45], [18.85, -2.4], [17.0, -2.6], [10.5, -2.6], [10.5, -4.6]]
)
TILT = math.degrees(math.atan(40.1 / 264))  # lean of the hollow face at the round keys
key_hole = lambda a: dict(
    cyl=[10.54, 7], at=[round(40.1 * math.sin(rad(a)), 3), round(-40.1 * math.cos(rad(a)), 3), round(bowl(40.1) - 5, 3)], cut=True
)
ESC = dict(kind="escutcheon")
esc_dims = dict(
    plate_dia=m11(59.2, "round middle plate"),
    plate_edge_h=ang_(0.75, "above the panel, at its edge", 0.1),
    well_dia=m11(39.4, "round well for the knob, read 39.1 to 39.7", 0.3),
    well_foot_dia=top_(37.7, "foot of the sloping wall", 0.4),
    bowl_radius=ang_(264, "keys, side fields and middle plate lie on one hollow face: h = -0.935 + r x r / 528", 15),
    side_field_deg=m11(60, "each side field, from 60 to 120 degrees", 0.3),
    groove=top_(0.57, "dark groove between middle plate and keys, r 29.6 to 30.17"),
    round_hole_dia=m11(10.54, "holes for the two round keys"),
    round_hole_r=m11(40.1, "from the middle of the dial"),
    long_hole_w=m11(17.99, "opening of the long key, along the radius"),
    long_hole_d=m11(8.56, "the same, across"),
)
esc_kw = dict(
    material="moulded plastic",
    finish="middle plate gloss black like piano lacquer, the two side fields satin black with a fine grain",
    detail=[
        "One moulding: a round middle plate with two side fields, 60 degrees each, on the same hollow face as the keys.",
        "A dark groove runs all round between the middle plate and the outer fields.",
        "The parts list names the two the other way round: the drawing puts No. 42 (DNK6301, FX) on the RHYTHM FX dial.",
    ],
)


def escutcheon(long_side, round_side):
    s = [
        dict(rz=PLATE, colour="#101012"),
        dict(rz=SIDE_FIELD, within=dict(xy=sector(60, 120), h=14, at=[0, 0, -6])),
        dict(rz=SIDE_FIELD, within=dict(xy=sector(-120, -60), h=14, at=[0, 0, -6])),
    ]
    slot = arc(0, 0, 47.2, 90 * long_side - 5.21 * long_side, 90 * long_side + 5.21 * long_side, 6)
    s += [
        dict(xy=[[29.2 * long_side, slot[0][1]]] + slot + [[29.2 * long_side, slot[-1][1]]], h=14, at=[0, 0, -2.2], cut=True),
        key_hole(round_side * 72.95),
        key_hole(round_side * 107.05),
    ]
    return s


P.part(
    "dial_escutcheon_rhythm",
    "Middle plate with side fields, RHYTHM FX dial",
    "panel",
    dict(
        w=m11(100.1, "outer edge of the side fields"),
        d=m11(59.2, "round middle plate"),
        h=ang_(3.81, "outer edge above the panel"),
    ),
    look=dict(type="panel"),
    dims=esc_dims,
    profile=dict(kind="solids", solids=escutcheon(1, -1), c="drw", src="M11+ANGLE", tol=0.15, base="the panel"),
    colour=SATIN,
    maker_part="DNK6301",
    refs=[
        ("M11", "outlines and circles"),
        ("CDIAL", "from above"),
        ("BOVER", "real unit: gloss and grain"),
        ("EXPB", "the moulding on its own, No. 42"),
    ],
    build=[
        "Turn the hollow face, cut it into plate and two side fields.",
        "Well for the knob in the middle.",
        "Two round holes on the left, one long opening on the right.",
    ],
    unknown=["what lies below the surface"],
    **esc_kw,
)
P.part(
    "dial_escutcheon_scene",
    "Middle plate with side fields, SCENE FX dial",
    "panel",
    dict(
        w=m11(100.1, "outer edge of the side fields"),
        d=m11(59.2, "round middle plate"),
        h=ang_(3.81, "outer edge above the panel"),
    ),
    look=dict(type="panel"),
    dims=esc_dims,
    profile=dict(kind="solids", solids=escutcheon(-1, 1), c="drw", src="M12+ANGLE", tol=0.15, base="the panel"),
    colour=SATIN,
    maker_part="DNK6302",
    refs=[
        ("M12", "outlines and circles"),
        ("BSCENE", "real unit from above"),
        ("ANGLE", "render at an angle"),
        ("EXPB", "the moulding on its own, No. 43"),
    ],
    build=["As the other one, turned by 180 degrees: long opening on the left, two round holes on the right."],
    unknown=["what lies below the surface"],
    **esc_kw,
)

RK = 40.25  # own middle of a sector key
WEDGE = sector(-12, 12, 0.275, dy=RK)


def sector_key(light):
    strip = [
        [33.58, bowl(33.58) - 0.6],
        [35.0, bowl(35.0) - 0.6],
        [35.0, bowl(35.0) + 0.02],
        [33.58, bowl(33.58) + 0.02],
        [33.58, bowl(33.58) - 0.6],
    ]
    keep = dict(xy=WEDGE, h=14, at=[0, 0, -6])
    return [
        dict(rz=RING_KEY, at=[0, RK, 0], within=keep),
        dict(rz=[[a, round(b, 3)] for a, b in strip], at=[0, RK, 0], within=keep, colour=light, glow=0.8),
    ]


SK_SIZE = dict(
    w=top_(20.3, "across the outer edge"),
    d=top_(20.5, "from the inner to the outer edge, in the middle of the key"),
    h=ang_(3.81, "outer edge above the panel; the inner edge is 0.79"),
)
SK_DIMS = dict(
    inner_r=top_(30.17, "from the middle of the dial"),
    outer_r=m11(50.05, "from the middle of the dial"),
    pitch_deg=top_(24.0, "ten keys, middles at 0, 24, 48 and 132, 156, 180 degrees to both sides", 0.2),
    gap=top_(0.55, "dark gap between two keys"),
    gap_side=top_(0.6, "to the side fields"),
    strip_r0=m11(33.58, "light strip"),
    strip_r1=m11(35.0, "light strip"),
    bowl_radius=ang_(264, "the key follows the hollow face of the dial", 15),
    side_depth=est(4.0, "the side goes down out of sight", 1.5),
    edge_r=est(0.2, "fine bright line along the edges", 0.1),
)
sk = dict(
    kind="solids",
    c="drw",
    src="M11+ANGLE+TOPR",
    tol=0.12,
    base="the panel",
    note="own middle at 40.25 mm from the middle of the dial; the middle of the dial lies toward the player of the key when it stands at 0 degrees",
)
SK_KW = dict(
    material="moulded plastic with a clear strip let in",
    finish="satin black, fine grain; the strip is smoky grey when it is off",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "a tact switch DSG1079 under the key", 0.3)),
    mount="arm that ends in a snap frame near the middle of the dial (exploded view), tact switch DSG1079 below",
    build=[
        "Turn the hollow ring r 30.17 to 50.05 and cut out 24 degrees less the gap.",
        "Let in the light strip over the full width, level with the surface.",
        "Print the name with its letters following the circle.",
    ],
    unknown=["arm and lower side"],
)
P.part(
    "key_rhythm",
    "Sector key of the RHYTHM FX dial, amber strip",
    "button",
    SK_SIZE,
    dims=SK_DIMS,
    look=dict(type="button", style="sector", light=AMBER, cap_color=SATIN),
    light=dict(colour=AMBER, where="strip, r 33.6 to 35.0"),
    profile=dict(sk, solids=sector_key(AMBER)),
    colour=SATIN,
    maker_part="DAC2963 to DAC2972 (one for each name)",
    detail=["Upper five: ROLL, TRANS, ADD, REV DELAY, OFFSET. Lower five: CYMBAL, HI HAT, CLAP, SNARE, KICK in white outlines."],
    refs=[
        ("M11", "all ten"),
        ("CDIAL", "lit, from above"),
        ("BOVER", "real unit, off and on"),
        ("EXPB", "keys on their own, No. 29 to 38"),
    ],
    **SK_KW,
)
P.part(
    "key_scene_up",
    "Sector key of the SCENE FX dial, upper half, red strip",
    "button",
    SK_SIZE,
    dims=SK_DIMS,
    look=dict(type="button", style="sector", light=REDA, cap_color=SATIN),
    light=dict(colour=REDA, where="strip, r 33.6 to 35.0"),
    profile=dict(sk, solids=sector_key(REDA)),
    colour=SATIN,
    maker_part="DAC2953 to DAC2957",
    same_as="key_rhythm",
    detail=["MOD, ECHO, NOISE (dark letters in a filled white field), SPIRAL UP, REVERB UP."],
    refs=[
        ("M12", "all ten"),
        ("BSCENE", "real unit, lit"),
        ("ANGLE", "render at an angle"),
        ("EXPB", "keys on their own, No. 19 to 23"),
    ],
    **SK_KW,
)
P.part(
    "key_scene_down",
    "Sector key of the SCENE FX dial, lower half, blue strip",
    "button",
    SK_SIZE,
    dims=SK_DIMS,
    look=dict(type="button", style="sector", light=BLUE, cap_color=SATIN),
    light=dict(colour=BLUE, where="strip, r 33.6 to 35.0"),
    profile=dict(sk, solids=sector_key(BLUE)),
    colour=SATIN,
    maker_part="DAC2958 to DAC2962",
    same_as="key_rhythm",
    detail=["HPF, LPF, ZIP, SPIRAL DOWN, REVERB DOWN."],
    refs=[
        ("M12", "all ten"),
        ("BSCENE", "real unit, lit"),
        ("ANGLE", "render at an angle"),
        ("EXPB", "keys on their own, No. 24 to 28"),
    ],
    **SK_KW,
)

# long keys DELETE and ECHO+: own x = along the radius outward, own middle at r 37.47, foot on the hollow face there
RL, HL = 37.47, bowl(37.47)
LK_TOP = (
    [[-7.38, 0.35 + bowl(30.1) - HL], [-7.1, 0.62 + bowl(30.4) - HL]]
    + [[round(u, 2), round(0.90 + bowl(RL + u) - HL, 3)] for u in (-5, -2.5, 0, 2.5, 5)]
    + [[7.1, round(0.62 + bowl(44.6) - HL, 3)], [7.37, round(0.35 + bowl(44.9) - HL, 3)]]
)


LKT = math.atan(37.47 / 264)  # the key climbs with the hollow face


def long_key(light):
    body = dict(
        pts=[[-7.38, -3.4]] + [[a, round(b, 3)] for a, b in LK_TOP] + [[7.37, -3.4]],
        d=7.1,
        within=dict(
            cyl=[44.0, 16],
            at=[round(-8 * math.cos(LKT) + 21.1 * math.sin(LKT), 3), 0, round(-21.1 * math.cos(LKT) - 8 * math.sin(LKT), 3)],
            axis=[round(math.cos(LKT), 5), 0, round(math.sin(LKT), 5)],
        ),
    )
    lens = dict(
        rz=[[45.5, -3.0], [47.1, -3.0], [47.1, round(bowl(47.1) + 0.25, 3)], [45.5, round(bowl(45.5) + 0.25, 3)], [45.5, -3.0]],
        at=[-RL, 0, -HL],
        within=dict(box=[6, 8.0, 14], at=[8.9, 0, -5]),
        colour=light,
        glow=0.8,
    )
    return [body, lens]


LK_SIZE, LK_DIMS = dict(
    w=m11(15.27, "along the radius; the render shows 14.75 to 15.1", 0.3),
    d=top_(7.1, "across"),
    h=ang_(0.9, "top above the hollow face, in the middle"),
), dict(
    front_edge_h=ang_(0.55, "long edge toward the player, above the hollow face", 0.15),
    rear_edge_h=ang_(0.3, "the other long edge", 0.15),
    crown_r=ang_(22, "rounded across", 5),
    strip_r0=top_(45.5, "light strip at the outer end, from the middle of the dial", 0.2),
    strip_r1=top_(47.1, "the same", 0.2),
    end_r=est(0.4, "small round edges", 0.2),
)
lk = dict(
    kind="solids",
    c="photo",
    src="ANGLE+TOPR+M11",
    tol=0.2,
    base="the hollow face at the middle of the key (0.24 above the panel plane is added by the place)",
)
LK_KW = dict(
    colour=SATIN,
    material="moulded plastic, clear strip at its outer end",
    finish="satin black",
    maker_part="DAC2981",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "a tact switch DSG1079 under the key", 0.3)),
    mount="snap frame in the side field, tact switch DSG1079 below",
    build=[
        "Block 15 x 7.1 with a rounded top that follows the hollow face along its length.",
        "Clear strip across the outer end of the opening.",
    ],
    unknown=["lower side"],
)
P.part(
    "key_delete",
    "DELETE key",
    "button",
    LK_SIZE,
    dims=LK_DIMS,
    look=dict(type="button", style="long", light=ORANGE, cap_color=SATIN),
    light=dict(colour=ORANGE, where="strip at the outer end"),
    profile=dict(lk, solids=long_key(ORANGE)),
    refs=[("M11", "plan, No. 4"), ("CDIAL", "from above"), ("ANGLE", "height"), ("EXPB", "the key on its own, No. 41")],
    **LK_KW,
)
P.part(
    "key_echo_plus",
    "ECHO+ key, the same piece as DELETE turned by 180 degrees",
    "button",
    LK_SIZE,
    dims=LK_DIMS,
    look=dict(type="button", style="long", light=REDK, cap_color=SATIN),
    light=dict(colour=REDK, where="strip at the outer end"),
    profile=dict(lk, solids=long_key(REDK)),
    same_as="key_delete",
    refs=[("M12", "plan, No. 7"), ("BSCENE", "real unit, lit"), ("ANGLE", "height"), ("EXPB", "the key on its own, No. 41")],
    **LK_KW,
)


def round_key(ring, glow, disc="#121214", sign=None):
    ax = [0, round(math.sin(rad(TILT)), 5), round(math.cos(rad(TILT)), 5)]
    up = lambda h: [0, round(ax[1] * h, 3), round(ax[2] * h, 3)]
    s = [dict(rz=[[0, -3.0], [4.75, -3.0], [4.75, 0.38], [4.58, 0.55], [0, 0.55]], axis=ax, colour=ring, glow=glow)]
    return s + ([dict(cyl=[8.3, 0.02], at=up(0.55), axis=ax, colour=disc)] if disc else [])


RND = dict(dia=m11(9.49, "cap"), h=ang_(0.55, "top above the hollow face, square to it", 0.1))
rk_dims = dict(
    lean_deg=ang_(8.64, "it stands square to the hollow face and leans toward the middle of the dial", 0.8),
    hole_dia=m11(10.54, "round hole"),
    edge_r=est(0.17, "small bright edge", 0.1),
)
rk_kw = dict(
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "a tact switch DSG1079 under the key", 0.3)),
    mount="two keys on one arm (exploded view), tact switches DSG1079 below",
    unknown=["arm and lower side"],
)
P.part(
    "key_seq_overdub",
    "OVER DUB key",
    "button",
    RND,
    dims=dict(rk_dims, disc_dia=m11(8.30, "black disc")),
    look=dict(type="button", style="ring", light=REDK, cap_color="#121214"),
    light=dict(colour=REDK, where="ring and letters, red"),
    profile=dict(
        kind="solids", solids=round_key(REDK, 0.7), c="drw", src="M11+ANGLE", tol=0.12, base="the hollow face at r 40.1"
    ),
    colour="#b6b2ae",
    material="translucent cap with a black disc printed on top",
    finish="ring frosted, disc satin black",
    maker_part="DAC2979",
    refs=[("M11", "plan, No. 7"), ("BOVER", "real unit, lit red"), ("CDIAL", "from above"), ("EXPB", "No. 39")],
    build=[
        "Round cap in frosted plastic, black disc dia 8.3 on top, clear letters.",
        "Lean it 8.6 degrees toward the middle of the dial.",
    ],
    **rk_kw,
)
P.part(
    "key_seq_exit",
    "EXIT key",
    "button",
    RND,
    dims=dict(rk_dims, disc_dia=m11(8.30, "black disc")),
    look=dict(type="button", style="ring", light=ORANGE, cap_color="#121214"),
    light=dict(colour=ORANGE, where="ring and letters, orange"),
    profile=dict(
        kind="solids", solids=round_key(ORANGE, 0.7), c="drw", src="M11+ANGLE", tol=0.12, base="the hollow face at r 40.1"
    ),
    colour="#b6b2ae",
    same_as="key_seq_overdub",
    material="translucent cap with a black disc printed on top",
    finish="ring frosted, disc satin black",
    maker_part="DAC2979",
    refs=[("M11", "plan, No. 6"), ("BOVER", "real unit, lit orange"), ("CDIAL", "from above"), ("EXPB", "No. 39")],
    build=["As OVER DUB, orange light."],
    **rk_kw,
)
P.part(
    "key_beat",
    "Round BEAT key with a sunk triangle",
    "button",
    RND,
    dims=dict(
        rk_dims,
        triangle_w=m11(2.03, "sunk sign"),
        triangle_d=m11(2.47, "sunk sign"),
        triangle_depth=est(0.15, "a fine shade line round it", 0.1),
    ),
    look=dict(type="button", style="plain", cap_color=SATIN),
    profile=dict(
        kind="solids", solids=round_key(SATIN, 0, None), c="drw", src="M12+ANGLE", tol=0.12, base="the hollow face at r 40.1"
    ),
    colour=SATIN,
    material="moulded plastic",
    finish="satin black, unlit",
    maker_part="DAC2980",
    refs=[("M12", "plan, No. 6"), ("BSCENE", "real unit"), ("TOPR", "from above"), ("EXPB", "No. 40")],
    build=["Round cap, top flat with a fine edge, a sunk triangle.", "Lean it 8.6 degrees toward the middle of the dial."],
    **rk_kw,
)

# big knob
KNOB = [
    [0, 0.8],
    [16.9, 0.8],
    [17.35, 1.3],
    [17.65, 2.15],
    [17.65, 3.2],
    [17.45, 3.42],
    [15.17, 3.8],
    [14.6, 4.1],
    [14.0, 4.55],
    [13.4, 5.07],
    [12.88, 5.64],
    [12.45, 6.2],
    [12.2, 6.75],
    [12.0, 7.2],
    [11.72, 8.55],
    [11.33, 10.35],
    [10.98, 12.2],
    [10.6, 14.0],
    [10.4, 15.4],
    [10.25, 16.9],
    [10.05, 18.9],
    [9.85, 21.2],
    [9.7, 22.7],
    [9.64, 23.8],
    [9.5, 24.15],
    [9.2, 24.35],
    [8.6, 24.55],
    [7.3, 24.9],
    [5.7, 25.2],
    [4.1, 25.43],
    [2.4, 25.6],
    [0, 25.67],
]
side_r = lambda h: next(
    a[0] + (b[0] - a[0]) * (h - a[1]) / (b[1] - a[1]) for a, b in zip(KNOB[7:], KNOB[8:]) if a[1] <= h <= b[1] and b[1] > a[1]
)
flute = lambda a: dict(
    path=[
        [round((side_r(h) + o) * math.sin(rad(a)), 3), round(-(side_r(h) + o) * math.cos(rad(a)), 3), h]
        for h, o in ((8.0, 0.55), (9.2, 0.12), (11.5, 0), (14.5, 0), (18.0, 0), (21.5, 0.05), (23.3, 0.4))
    ],
    dia=0.9,
    cut=True,
)
skirt_h = lambda r: 3.8 + (3.42 - 3.8) * (r - 15.17) / (17.45 - 15.17) if r > 15.17 else 3.8 + (4.55 - 3.8) * (15.17 - r) / 1.17
dimple = lambda a, r, dia: dict(
    ball=round(1.5 * dia, 2),
    at=[round(r * math.sin(rad(a)), 3), round(-r * math.cos(rad(a)), 3), round(skirt_h(r) - 0.19 * dia, 3)],
    cut=True,
)
STRIPE = [
    [-0.55, 25.0],
    [0, 25.85],
    [2.4, 25.78],
    [5.7, 25.38],
    [8.6, 24.73],
    [9.5, 24.35],
    [9.9, 23.85],
    [10.05, 21.2],
    [10.45, 16.9],
    [10.8, 14.0],
    [11.53, 10.35],
    [12.2, 7.25],
    [12.42, 6.75],
    [13.08, 5.75],
    [14.15, 4.75],
    [15.25, 4.0],
    [17.5, 3.62],
    [17.85, 3.3],
    [17.85, 2.2],
    [16.0, 2.2],
    [14.0, 3.8],
    [12.0, 5.6],
    [11.0, 8.5],
    [9.6, 16.0],
    [9.0, 23.0],
    [7.0, 24.2],
]
P.part(
    "knob",
    "Big effect knob with a skirt and a white line",
    "knob",
    dict(
        dia=top_(35.3, "skirt"),
        h=m9(25.67, "crown above the panel, 26.0 over the line"),
        top_dia=m9(19.0, "upper edge of the grip"),
    ),
    look=dict(type="knob", style="pointer", cap_color="#2a2a2c", body_color="#222224"),
    dims=dict(
        skirt_h=ang_(3.42, "upper edge of the skirt above the panel", 0.15),
        skirt_edge_h=ang_(2.15, "lower edge line of the skirt", 0.2),
        underside_h=est(0.8, "the skirt stands down in its well", 0.4),
        grip_dia_mid=m9(20.8, "at half height"),
        waist_dia=m9(24.0, "where the grip runs out into the skirt"),
        flutes=top_(20, "grooves, one every 18 degrees, the white line midway between two", 0),
        flute_h0=m9(8.6, "lower end"),
        flute_h1=m9(23.18, "upper end"),
        flute_w=photo(0.65, "SP_KNOB", "V-shaped, one side steeper", 0.15),
        flute_depth=est(0.4, "half of its width", 0.15),
        pointer_w=photo(1.1, "SP_KNOB", "white line, against the skirt of 35.3", 0.12),
        pointer_proud=m9(0.18, "the line stands this much above the surface", 0.12),
        dimple_rows=[
            dict(r=m11(13.98, "row"), dia=m11(0.6, "dimple"), count=20, first_deg=0),
            dict(r=m11(15.23, "row"), dia=m11(1.0, "dimple"), count=20, first_deg=5.8),
            dict(r=m11(16.67, "row"), dia=m11(1.1, "dimple"), count=20, first_deg=11.3),
        ],
        push_travel=est(1.5, "two pairs of photos with the knob up and down exist, not measured yet", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KNOB)]
        + [flute(9 + 18 * k) for k in range(20)]
        + [
            dimple(18 * k + a, r, d)
            for r, a, d in ((13.98, 0, 0.6), (15.23, 5.8, 1.0), (16.67, 11.3, 1.1))
            for k in range(20)
            if (a, k) != (0, 0)
        ]
        + [dict(pts=STRIPE, d=1.1, turn=-90, colour="#ececea")],
        rz=KNOB,
        c="drw",
        src="M9+ENDR",
        tol=0.12,
        base="the panel; the knob starts 0.8 above it",
        dimples="small round dents, not bumps: three to each groove, stepping sideways",
    ),
    material="rubber-coated plastic (a review calls it rubbery)",
    colour="#242426",
    finish="matt soft black, collects dust; line white",
    maker_part="DAA1325",
    detail=[
        "Straight on it stands with the line to the rear on both dials in the maker's render.",
        "Three rows of 20 round dimples in the skirt; seen from above each group of three steps outward clockwise.",
        "The crown is slightly domed (1.1 mm).",
    ],
    motion=dict(
        kind="rotate_and_push", axis="z", range_deg=m11(246, "white arc round it from -123 to +123 degrees", 6), push=True
    ),
    mount="on the shaft of the pot DCS1104 with nut DBN1008; the whole pot rides on a sprung holder and can be pushed (exploded view, No. 12 to 17)",
    refs=[
        ("SP_KNOB", "the knob on its own"),
        ("M9", "side outline"),
        ("BOVER", "real unit: dents and grooves"),
        ("KNOBP", "in profile"),
        ("TOPR", "from above"),
        ("EXPA", "No. 21"),
    ],
    build=[
        "Turn the outline.",
        "Cut 20 grooves.",
        "Press in three rows of 20 dimples.",
        "Lay the raised white line from the middle of the crown over the edge down to the rim of the skirt.",
    ],
    unknown=["push travel in mm", "depth of the dimples"],
)

# ---------------------------------------------------------------- 6. KEYS, WINDOW AND LAMPS OF THE PANEL
KEY_KW = dict(
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "a tact switch DSG1079 under the key", 0.3)),
    mount="moulding that snaps into the shell from below (exploded view), tact switch DSG1079 on the panel board",
)
SPUN = "spun metal look: a turned, fine-lined disc that shows light fans from the middle; black"
P.part(
    "key_auto",
    "AUTO key",
    "button",
    dict(dia=ang_(9.8, "cap"), h=ang_(0.89, "top above the panel", 0.05)),
    dims=dict(
        hole_dia=m10(10.77, "round hole"),
        side_h=ang_(0.72, "to the edge of the top", 0.05),
        disc_dia=m10(8.67, "black disc"),
        top_dia=ang_(9.05, "flat top"),
    ),
    look=dict(type="button", style="ring", light=REDK, cap_color="#121214"),
    light=dict(colour=REDK, where="ring round the disc and the letters, red"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -3.5], [4.9, -3.5], [4.9, 0.72], [4.52, 0.87], [0, 0.87]], colour=REDK, glow=0.7),
            dict(cyl=[8.67, 0.02], at=[0, 0, 0.87], colour="#121214"),
        ],
        c="photo",
        src="ANGLE+M10",
        tol=0.08,
        base="the panel",
    ),
    colour="#b6b2ae",
    material="translucent cap with a black disc on top",
    finish="ring frosted, disc satin black",
    maker_part="DAC2973",
    refs=[
        ("M10", "plan, No. 1"),
        ("BNUDGE", "real unit, lit red"),
        ("CMID", "from above"),
        ("EXPB", "the key on its own, No. 8 and 9 (AUTO and TAP)"),
    ],
    build=["Round cap in frosted plastic with a black disc and clear letters.", "Red light from below."],
    unknown=["lower side"],
    **KEY_KW,
)
P.part(
    "key_tap",
    "TAP key",
    "button",
    dict(dia=ang_(9.75, "cap"), h=ang_(0.9, "crown; the edge of the top is at 0.72", 0.15)),
    dims=dict(hole_dia=m10(10.77, "round hole"), side_h=ang_(0.72, "edge of the top", 0.05)),
    look=dict(type="button", style="plain", cap_color=SATIN),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -3.5], [4.875, -3.5], [4.875, 0.6], [4.75, 0.72], [3.6, 0.82], [2.0, 0.88], [0, 0.9]])],
        c="photo",
        src="ANGLE+M10",
        tol=0.1,
        base="the panel",
    ),
    colour=SATIN,
    material="moulded plastic",
    finish="satin black, slightly domed, unlit",
    maker_part="DAC2974",
    refs=[("M10", "plan, No. 3"), ("BNUDGE", "real unit"), ("CMID", "from above"), ("EXPB", "the key on its own")],
    build=["Round cap with a shallow dome and a small edge."],
    unknown=["lower side"],
    **KEY_KW,
)
PILL_RINGS = [[0, -3.5], [0, 0.55], [0.12, 0.80], [0.35, 0.90], [0.8, 1.02], [1.3, 1.09], [1.62, 1.1]]
P.part(
    "key_pill",
    "Small round-ended key",
    "button",
    dict(
        w=ang_(10.0, "cap, both keys 9.97 and 10.03", 0.05),
        d=ang_(3.27, "cap, both keys 3.24 and 3.31; 3.54 in the line drawing", 0.15),
        h=ang_(1.1, "crown; the edge of the top is at 0.86", 0.2),
    ),
    dims=dict(
        hole_w=ang_(11.03, "round-ended hole", 0.05),
        hole_d=ang_(4.45, "4.34 in the line drawing, 4.7 on its front half in the render", 0.25),
        edge_h=ang_(0.86, "edge of the top", 0.05),
    ),
    look=dict(type="button", style="plain", cap_color=SATIN),
    profile=dict(
        kind="solids",
        solids=[dict(inset=PILL_RINGS, w=10.0, d=3.4, r=1.7)],
        c="photo",
        src="ANGLE+M10",
        tol=0.15,
        base="the panel",
    ),
    colour=SATIN,
    material="moulded plastic",
    finish="satin black, domed over its whole length, ends rounded",
    maker_part="part of DAC2975 (CUSTOMIZE SHIFT, with the NUDGE keys) and of DAC2977 (RELEASE type, with the RELEASE key)",
    detail=["CUSTOMIZE SHIFT and the RELEASE FX type key look the same but hang on two different mouldings."],
    refs=[
        ("M10", "plan"),
        ("ANGLE", "dome and edges"),
        ("BDISP", "real unit, CUSTOMIZE SHIFT"),
        ("CREL", "RELEASE type key"),
        ("EXPB", "mouldings No. 10 and 12"),
    ],
    build=["Round-ended bar with a domed top like a flat half cylinder, ends rounded too."],
    unknown=["lower side"],
    **KEY_KW,
)
NX = 152.95
nud = lambda x: 0.865 + 0.00769 * (x - NX) ** 2
NOUT = [
    [-4.8, -2.75],
    [2.05, -2.75],
    [2.95, -2.6],
    [3.75, -2.15],
    [4.35, -1.45],
    [4.72, -0.65],
    [4.8, 0],
    [4.72, 0.65],
    [4.35, 1.45],
    [3.75, 2.15],
    [2.95, 2.6],
    [2.05, 2.75],
    [-4.8, 2.75],
]
NM = 160.05  # middle of the right half
NTOP = [[u, round(nud(NM + u), 3)] for u in (-4.8, -3.2, -1.6, 0, 1.6, 3.2, 4.8)]
P.part(
    "key_nudge",
    "One half of the NUDGE rocker",
    "button",
    dict(
        w=top_(9.6, "outer end is a half circle"),
        d=top_(5.5, "between the long sides"),
        h=ang_(1.97, "outer end above the panel; 0.93 at the inner end", 0.1),
    ),
    dims=dict(
        inner_h=ang_(0.93, "inner end above the panel", 0.1),
        top_curve=ang_(0.00769, "the top rises outward: h = 0.865 + 0.00769 x (distance from x 152.95) squared", 0.001),
        triangle_w=m10(2.19, "sunk sign"),
        triangle_d=m10(1.78, "sunk sign"),
        gap=top_(0.45, "dark gap all round", 0.1),
        end_r=top_(2.75, "outer end, a half circle"),
    ),
    look=dict(type="button", style="plain", cap_color=SATIN),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-4.8, -3.5]] + NTOP + [[4.8, -3.5]], d=8, within=dict(xy=NOUT, h=12, at=[0, 0, -5]))],
        c="photo",
        src="ANGLE+TOPR",
        tol=0.12,
        base="the panel",
        note="right half; the left half is its mirror image",
    ),
    colour=SATIN,
    material="moulded plastic",
    finish="satin black, crisp edges",
    maker_part="part of DAC2975",
    detail=[
        "Both halves hang on one moulding and stand in one round-ended opening; a painted bridge of the shell runs between them.",
        "The hollow top climbs from 0.9 mm at the bridge to 2.0 mm at the ends.",
    ],
    refs=[
        ("M10", "plan, No. 4"),
        ("BNUDGE", "real unit at an angle"),
        ("ANGLE", "curve of the top"),
        ("EXPB", "moulding No. 10"),
    ],
    build=["Pull the plan outline up, cut the top with the curve.", "Sink the triangle 0.15 mm.", "Mirror it for the left half."],
    unknown=["lower side"],
    **KEY_KW,
)
RM = 63.18  # middle radius of the level rockers
lev = lambda t: 1.085 + 0.00365 * t * t
LEVS = {}
for sg in (
    1,
    -1,
):  # own middle at the rocker middle (r 63.18, 0 degrees), dial middle toward the player; then moved to the middle of the half
    q = rocker(0, RM, 1.79, 12.73, 60.46, 65.91, 1.15)
    LEVS[sg] = dict(
        pts=[[-7.2 * sg, -3.5]]
        + [[round(sg * (t - 8.2), 3), round(lev(t), 3)] for t in (1.0, 3.0, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0)]
        + [[6.8 * sg, -3.5]],
        d=14,
        within=dict(xy=[[round(sg * (x - 8.2), 3), round(y - 0.5, 3)] for x, y in q], h=12, at=[0, 0, -5]),
    )
LEV_SIZE = dict(
    w=m11(12.6, "along the ring, across the outer side"),
    d=m11(5.9, "with the bend of the ring"),
    h=ang_(1.8, "outer end above the panel; about 1.1 at the inner end", 0.3),
)
LEV_KW = dict(
    dims=dict(
        inner_r=m11(60.46, "from the middle of the dial"),
        outer_r=m11(65.91, "from the middle of the dial"),
        span_deg=m11(10.94, "each half, from 1.79 to 12.73 degrees beside the middle of the rocker"),
        bridge_deg=m11(3.0, "painted bridge between the halves"),
        inner_h=ang_(1.1, "two pictures give 1.0 to 1.2", 0.2),
        corner_r=top_(1.15, "outer corners", 0.3),
        triangle_len=m11(2.4, "sunk sign, pointing outward along the ring", 0.3),
    ),
    look=dict(type="button", style="plain", cap_color=SATIN),
    colour=SATIN,
    material="moulded plastic",
    finish="satin black, crisp edges",
    maker_part="DAC2978 (two mouldings, each with both halves)",
    detail=["INSTRUMENT LEVEL (front left) and NOISE LEVEL (rear right) are the same moulding turned by 180 degrees."],
    refs=[
        ("M11", "plan of the left rocker, No. 5"),
        ("M12", "plan of the right rocker, No. 4"),
        ("BNOISE", "real unit"),
        ("BINST", "real unit"),
        ("EXPB", "the moulding on its own, No. 13"),
    ],
    unknown=["lower side", "top height: two readings differ by 0.2 to 0.4 mm"],
    **KEY_KW,
)
lev_note = "own middle 8.2 mm along the ring from the middle of the rocker. h = 1.085 + 0.00365 x t squared, t = mm from the middle of the rocker"
P.part(
    "key_level_a",
    "LEVEL rocker, the half clockwise from the bridge",
    "button",
    LEV_SIZE,
    profile=dict(kind="solids", solids=[LEVS[1]], c="photo", src="ANGLE+M11+M12", tol=0.25, base="the panel", note=lev_note),
    build=[
        "A piece of a ring r 60.5 to 65.9, 10.9 degrees long, top climbing toward its outer end.",
        "Sink the triangle 0.15 mm.",
    ],
    **LEV_KW,
)
P.part(
    "key_level_b",
    "LEVEL rocker, the other half (mirror image)",
    "button",
    LEV_SIZE,
    profile=dict(kind="solids", solids=[LEVS[-1]], c="photo", src="ANGLE+M11+M12", tol=0.25, base="the panel", note=lev_note),
    same_as="key_level_a",
    build=["Mirror image of the first half."],
    **LEV_KW,
)
P.part(
    "key_signal",
    "SIGNAL FLOW key",
    "button",
    dict(dia=ang_(7.53, "side"), h=ang_(1.41, "top above the panel", 0.05)),
    dims=dict(
        hole_dia=m10(8.62, "round hole"), side_h=ang_(0.94, "to the sloping rim", 0.05), top_dia=ang_(6.45, "flat turned face")
    ),
    look=dict(type="button", style="spun", cap_color="#2a2a2c"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -3.5], [3.765, -3.5], [3.765, 0.94], [3.225, 1.41], [0, 1.41]])],
        c="photo",
        src="ANGLE+M10",
        tol=0.08,
        base="the panel",
    ),
    colour="#333335",
    material="plastic with a turned face (est)",
    finish=SPUN,
    maker_part="DAC2976",
    refs=[
        ("M13", "plan, SIGNAL FLOW No. 1"),
        ("CREL", "from above"),
        ("ANGLE", "side and rim"),
        ("BREL", "real unit"),
        ("EXPB", "the key on its own, No. 11"),
    ],
    build=["Low drum with a sloping rim.", "Circular brushing on the face (anisotropic)."],
    unknown=["lower side"],
    **KEY_KW,
)
P.part(
    "key_release",
    "Big RELEASE FX key in its dish",
    "button",
    dict(dia=ang_(18.9, "side"), h=ang_(0.85, "top above the panel", 0.05)),
    dims=dict(
        dish_dia=m10(23.57, "dish in the panel"),
        hole_dia=m10(19.93, "at the bottom of the dish"),
        dish_depth=ang_(0.9, "dish", 0.15),
        side_h=ang_(0.38, "to the sloping rim", 0.05),
        top_dia=ang_(17.81, "flat turned face"),
    ),
    look=dict(type="button", style="spun", cap_color="#2a2a2c"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -4.0], [9.45, -4.0], [9.45, 0.38], [8.905, 0.85], [0, 0.85]])],
        c="photo",
        src="ANGLE+M10",
        tol=0.08,
        base="the panel",
    ),
    colour="#333335",
    material="plastic with a turned face (est)",
    finish=SPUN,
    maker_part="DAC2977",
    refs=[
        ("M13", "plan, RELEASE FX No. 2"),
        ("CREL", "from above"),
        ("ANGLE", "side, rim and dish"),
        ("BREL", "real unit"),
        ("EXPB", "the key on its own, No. 12"),
    ],
    build=["Low drum with a sloping rim in the painted dish of the panel.", "Circular brushing on the face (anisotropic)."],
    unknown=["lower side"],
    **KEY_KW,
)
# window with a lit 120: square dots, own middle (153.0, 23.82)
COL = {1: [142.64, 144.19, 145.74, 147.29], 2: [150.64, 152.19, 153.74, 155.29], 3: [158.64, 160.19, 161.74, 163.28]}
ROW = [20.08, 21.64, 23.18, 24.74, 26.27, 27.83]
DOTS = (
    [(147.29, q) for q in ROW]
    + [(COL[2][i], 20.08) for i in (1, 2, 3)]
    + [(COL[2][3], 21.64), (COL[2][3], 23.18), (COL[2][1], 23.97), (COL[2][2], 23.97), (COL[2][0], 24.74), (COL[2][0], 26.27)]
    + [(COL[2][i], 27.83) for i in (0, 1, 2)]
)
DOTS += [(c, q) for c in COL[3] for q in (20.08, 27.83)] + [(c, q) for c in (COL[3][0], COL[3][3]) for q in ROW[1:-1]]
P.part(
    "display",
    "Display window with three digits of square red dots",
    "display",
    dict(
        w=ang_(26.7, "window in its opening of 27.02"),
        d=ang_(13.85, "window in its opening of 14.12"),
        h=est(0.03, "flush with the panel, fitted at 0.00 +- 0.02", 0.05),
    ),
    look=dict(type="display", style="dots", light="#ff1230", value="120"),
    dims=dict(
        opening_corner_r=ang_(0.83, "opening", 0.2),
        dot_w=m10(0.89, "square dot"),
        dot_d=m10(0.86, "square dot"),
        digit_pitch=m10(8.0, "digit to digit"),
        column_pitch=m10(1.55, "four columns in a digit"),
        row_pitch=m10(1.55, "six rows at the sides of a digit, and a middle row for the two inner dots"),
        digit_h=m10(8.61, "outer edges of the first and last row"),
        digit_w=m10(5.54, "outer edges of the first and last column"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[26.7, 13.85, 1.6], r=0.7, bevel=0.12, at=[0, 0, -1.57])]
        + [
            dict(box=[0.89, 0.86, 0.02], at=[round(x - 153.0, 3), round(q - 23.82, 3), 0.03], colour="#f0082c", glow=1.0)
            for x, q in DOTS
        ],
        c="photo",
        src="ANGLE+M10",
        tol=0.1,
        base="the panel",
        dot_places=dict(columns_x=[COL[1], COL[2], COL[3]], rows_s=ROW + [23.97]),
        note="dot_places are places on the panel (x and s). Each digit is a seven segment figure drawn with dots: 6 dots down each side, 2 inner dots in the top, middle and bottom bar",
    ),
    light=dict(colour="#f0082c", where="dots"),
    colour="#0b0b0c",
    material="smoked clear plastic, dots shine through a sheet from a light guide block",
    finish="high gloss, black when off",
    maker_part="DNK6297 (window), DWX3487 (7SEG board), DNK6296 (holder), DEC3529 (sheet)",
    detail=["Shows the tempo, or short names such as cy3."],
    refs=[
        ("M10", "window and dots, No. 2"),
        ("BNUDGE", "real unit showing 120"),
        ("BDISP", "real unit showing cy3"),
        ("CMID", "from above"),
        ("EXPB", "No. 1, 7, 17 and 45"),
    ],
    build=[
        "Flat glossy window with a fine bright edge, flush in the panel.",
        "Dots as separate glowing squares 0.4 mm below the surface.",
    ],
    unknown=["depth of the dots below the window"],
)
TRI = lambda s: [
    [round(s * a, 3), b] for a, b in ([-1.15, -1.02], [-0.98, -1.05], [1.12, -0.12], [1.12, 0.12], [-0.98, 1.05], [-1.15, 1.02])
]
P.part(
    "lamp_arrow",
    "SIGNAL FLOW arrow lamp",
    "lens",
    dict(
        w=m10(2.25, "triangle"),
        d=m10(1.86, "triangle; 2.1 with its bright edge in the render", 0.25),
        h=est(0.05, "flush with the panel", 0.05),
    ),
    look=dict(type="lamp", light="#d0ff40"),
    light=dict(colour="#d0ff40", where="whole triangle, yellow-green"),
    profile=dict(
        kind="solids",
        solids=[dict(xy=TRI(1), h=1.0, at=[0, 0, -0.95], colour="#d0ff40", glow=1.0)],
        c="drw",
        src="M10+TOPR",
        tol=0.15,
        base="the panel",
    ),
    colour="#9aa08c",
    material="clear plastic",
    finish="milky when off",
    maker_part="DNK6303 (two)",
    refs=[("M13", "SIGNAL FLOW No. 2 and 3"), ("CREL", "lit"), ("TOPR", "from above"), ("EXPB", "No. 15")],
    build=["Small triangle, flush, pointing outward."],
)
P.part(
    "lamp_peak",
    "PEAK lamp",
    "lens",
    dict(w=m10(1.65, "upright field"), d=m10(3.16, "upright field"), h=est(0.05, "flush with the panel", 0.05)),
    look=dict(type="lamp", light=GREEN),
    dims=dict(corner_r=top_(0.25, "corners", 0.1)),
    light=dict(colour=GREEN, where="whole field: green, orange or red (manual p.9)"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[1.55, 3.05, 1.0], r=0.25, at=[0, 0, -0.95], colour=GREEN, glow=1.0),
            dict(box=[1.75, 3.3, 0.02], r=0.3, at=[0, 0, 0], colour="#0c0c0d"),
        ],
        c="drw",
        src="M10+TOPR",
        tol=0.12,
        base="the panel",
    ),
    colour="#a8aca0",
    material="clear plastic",
    finish="milky when off, thin dark gap round it",
    maker_part="DNK6298 (one moulding with both fields)",
    refs=[("M9", "No. 1 and 2"), ("M10", "plan"), ("TOPR", "lit green"), ("BNUDGE", "real unit"), ("EXPB", "No. 14")],
    build=["Upright field 1.65 x 3.16 with small corner radii, flush."],
)
P.part(
    "lamp_dot",
    "Small round red lamp",
    "lens",
    dict(dia=m10(1.6, "lens"), h=est(0.12, "a faint dome on real units", 0.1)),
    look=dict(type="lamp", light="#e01505"),
    dims=dict(rim_dia=top_(1.78, "bright ring round the lit lens", 0.1)),
    light=dict(colour="#e01505", where="whole lens, red"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -0.9], [0.8, -0.9], [0.8, 0.02], [0.55, 0.09], [0, 0.12]], colour="#e01505", glow=1.0)],
        c="drw",
        src="M10+TOPR",
        tol=0.1,
        base="the panel",
    ),
    colour="#4a3a38",
    material="clear plastic pin",
    finish="dark, hardly seen when off",
    maker_part="DNK6304 (three mouldings with three pins each)",
    refs=[
        ("M12", "beat lamps, No. 5"),
        ("M13", "RELEASE lamps"),
        ("BNOISE", "real unit, lit"),
        ("CREL", "lit"),
        ("EXPB", "No. 16"),
    ],
    build=["Pin dia 1.6 with a slightly domed end, flush in a tight hole."],
)

# ---------------------------------------------------------------- 7. SOCKETS, SWITCHES AND VOLUME IN THE LEFT END (base = steel flange, 9.4 mm inside the end)
FX = 9.4
P.part(
    "dc_in",
    "5V DC socket",
    "socket",
    dict(
        w=m9(8.2, "block behind the round opening", 0.2),
        hgt=m9(8.2, "z 11.7 to 19.9", 0.4),
        protrude=est(3.0, "the face lies about 1.5 mm behind the panel face in the photos", 1.0),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(bore_dia=m9(4.40, "round hole"), pin_dia=m9(1.65, "middle pin")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.2, 8.2, 3.0], r=0.4),
            dict(cyl=[4.4, 6], at=[0, 0, -1.0], cut=True),
            dict(cyl=[4.4, 0.1], at=[0, 0, -1.0], colour="#090909"),
            dict(cyl=[1.65, 3.2], at=[0, 0, -1.0], colour="#c9b98a", metal=True),
        ],
        c="drw",
        src="M9",
        tol=0.3,
        base="steel flange behind the panel",
    ),
    material="black plastic, metal pin",
    colour="#151516",
    finish="satin",
    maker_part="DKN1523",
    refs=[("SP_DC", "the socket on its own"), ("M9", "straight on"), ("BEND", "real unit")],
    build=["Block with a round hole dia 4.4 and a pin dia 1.65, seen through a round opening dia 9.9."],
    unknown=["how far it stands back"],
)
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(
        w=m9(11.02, "metal shell"),
        hgt=m9(11.02, "metal shell"),
        protrude=est(4.6, "the metal edge is about level with the panel face in the photos", 0.8),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    dims=dict(
        cut_corner=m9(3.0, "two upper corners of the shell"),
        inner_w=m9(9.07, "opening"),
        inner_hgt=m9(8.40, "opening"),
        inner_cut=m9(2.18, "two upper corners"),
        tongue_w=m9(5.62, "contact block"),
        tongue_hgt=m9(3.19, "contact block"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-5.51, 4.51], [-5.51, -3.51], [-2.51, -6.51], [2.51, -6.51], [5.51, -3.51], [5.51, 4.51]],
                holes=[[[-4.535, 3.01], [-4.535, -3.21], [-2.355, -5.39], [2.355, -5.39], [4.535, -3.21], [4.535, 3.01]]],
                h=4.6,
            ),
            dict(xy=[[-5.4, 4.4], [-5.4, -3.4], [-2.4, -6.4], [2.4, -6.4], [5.4, -3.4], [5.4, 4.4]], h=0.4, colour="#0b0b0c"),
            dict(box=[5.62, 3.19, 3.6], at=[0, -1.19, 0.4], colour="#1b1b1d"),
        ],
        c="drw",
        src="M9",
        tol=0.2,
        base="steel flange behind the panel",
        note="own middle at z 16.64",
    ),
    material="nickel plated steel shell, black insulator",
    colour="#b9bcc0",
    finish="bright metal",
    maker_part="DKN1237",
    refs=[("SP_USB", "the socket on its own"), ("M9", "straight on"), ("BEND", "real unit"), ("DJWEND", "real unit from above")],
    build=["Shell with two cut upper corners, contact block in the upper half."],
    unknown=["how far it stands out"],
)


def rca(tint):
    return [
        dict(rz=[[0, 0], [5.745, 0], [5.745, 0.5], [4.985, 0.5], [4.985, 1.4], [0, 1.4]], colour="#141415"),
        dict(rz=[[3.08, 1.0], [4.155, 1.0], [4.155, 7.0], [3.75, 7.41], [3.08, 7.41], [3.08, 1.0]], colour="#c4c1ba", metal=True),
        dict(rz=[[1.99, 1.0], [3.08, 1.0], [3.08, 7.2], [2.7, 7.0], [1.99, 7.0], [1.99, 1.0]], colour=tint),
        dict(cyl=[3.98, 0.1], at=[0, 0, 1.4], colour="#0c0c0c"),
    ]


RCA_SIZE = dict(
    dia=m9(8.31, "metal barrel"), protrude=end_(7.41, "end of the barrel at x 1.99, 3 mm in front of the panel face", 0.15)
)
RCA_DIMS = dict(
    barrel_inner_dia=m9(6.16, "metal barrel"),
    hole_dia=m9(3.98, "middle hole"),
    body_dia=m9(9.97, "black collar"),
    body_foot_dia=m9(11.49, "black collar"),
    chamfer=end_(0.4, "end of the barrel", 0.1),
)
rca_kw = dict(
    material="nickel plated barrel, coloured plastic inside, black collar",
    finish="bright metal ring",
    maker_part="AKB7181 (pair)",
)
P.part(
    "rca_red",
    "Phono socket, red (R)",
    "socket",
    RCA_SIZE,
    dims=RCA_DIMS,
    look=dict(type="socket", style="rca_red"),
    profile=dict(kind="solids", solids=rca("#c4202a"), c="drw", src="M9+ENDR", tol=0.15, base="steel flange behind the panel"),
    colour="#c4202a",
    refs=[
        ("SP_RCA", "the pair on its own"),
        ("M9", "straight on"),
        ("CEND", "render, close up"),
        ("DJWEND", "real unit from above"),
    ],
    build=["Turned barrel with red insert, black collar behind it."],
    **rca_kw,
)
P.part(
    "rca_white",
    "Phono socket, white (L)",
    "socket",
    RCA_SIZE,
    dims=RCA_DIMS,
    look=dict(type="socket", style="rca_white"),
    profile=dict(kind="solids", solids=rca("#e8e6df"), c="drw", src="M9+ENDR", tol=0.15, base="steel flange behind the panel"),
    colour="#e8e6df",
    refs=[
        ("SP_RCA", "the pair on its own"),
        ("M9", "straight on"),
        ("CEND", "render, close up"),
        ("DJWEND", "real unit from above"),
    ],
    same_as="rca_red",
    build=["As the red one with a white insert."],
    **rca_kw,
)
P.part(
    "phones",
    "PHONES socket, 6.3 mm",
    "socket",
    dict(dia=m9(10.64, "black nose"), protrude=end_(8.29, "end of the nose at x 1.11, 3.9 mm in front of the panel face", 0.15)),
    look=dict(type="socket", style="jack_6_35 gold"),
    dims=dict(
        bore_dia=m9(6.47, "bore; 7.02 at the ring"),
        front_dia=m9(10.04, "gold ring, outer edge"),
        chamfer=drw(0.39, "M8", "edge of the nose", 0.1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[3.235, 0], [5.32, 0], [5.32, 7.7], [5.02, 8.0], [3.235, 8.0], [3.235, 0]]),
            dict(
                rz=[[3.235, 7.6], [4.95, 7.6], [4.95, 8.05], [4.6, 8.29], [3.6, 8.29], [3.235, 7.95], [3.235, 7.6]],
                colour="#d8b25a",
                metal=True,
            ),
            dict(cyl=[6.4, 0.1], at=[0, 0, 0.5], colour="#060606"),
        ],
        c="drw",
        src="M9+ENDR",
        tol=0.15,
        base="steel flange behind the panel",
    ),
    material="black plastic with a gold plated ring",
    colour="#141415",
    finish="satin black, ring polished gold",
    maker_part="DKN1622",
    mount="nut NKX2FNI (M12) behind the panel",
    refs=[
        ("SP_PHONES", "the socket on its own"),
        ("M9", "straight on"),
        ("BEND", "real unit"),
        ("DJWEND", "real unit from above"),
    ],
    build=["Turned nose with a gold ring in its end, bore dia 6.5."],
)
P.part(
    "vol_shaft",
    "Headphone VOL control, a small knurled shaft",
    "knob",
    dict(dia=m9(6.02, "over the knurls"), h=end_(8.0, "end of the shaft at x 1.40, 3.6 mm in front of the panel face", 0.15)),
    look=dict(type="knob", style="plain", cap_color="#151516", body_color="#151516"),
    dims=dict(
        end_dia=m9(5.0, "flat end"),
        chamfer=m10(0.53, "at the end"),
        knurls=photo(18, "SP_VOL", "coarse ribs, counted on one side and doubled", 4),
        slot_w=est(0.5, "short pointer notch at the edge of the end", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.75, 0], [2.75, 7.47], [2.5, 8.0], [0, 8.0]])]
        + [
            dict(
                box=[0.55, 0.45, 7.4],
                at=[round(2.78 * math.sin(rad(20 * k)), 3), round(-2.78 * math.cos(rad(20 * k)), 3), 0],
                turn=20 * k,
            )
            for k in range(18)
        ]
        + [dict(box=[0.5, 1.6, 0.6], at=[0, -2.1, 7.6], cut=True)],
        c="drw",
        src="M9+M10+SP_VOL",
        tol=0.15,
        base="steel flange behind the panel",
    ),
    material="black plastic",
    colour="#151516",
    finish="satin",
    maker_part="DCS1111",
    motion=dict(kind="rotate", axis="x", range_deg=end_(300, "two dots left and right below it", 20)),
    refs=[("SP_VOL", "the pot with its shaft"), ("M9", "straight on"), ("BEND", "real unit"), ("DJWEND", "from above")],
    build=["Thin shaft with coarse ribs along it and a small notch at the top of the end."],
    unknown=["exact number of ribs"],
)
P.part(
    "slide_cap",
    "Cap of a slide switch",
    "switch",
    dict(dia=m9(4.0, "round nose"), protrude=est(3.6, "its end lies about 0.8 mm behind the panel face in the photos", 0.8)),
    look=dict(type="switch", style="slide"),
    dims=dict(
        bevel=m9(0.5, "edge of the nose", 0.15),
        plate_w=drw(12.0, "EXPB", "flat plate behind the cut-out", 1.5),
        plate_hgt=drw(6.0, "EXPB", "the same", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.0, 0], [2.0, 3.1], [1.5, 3.6], [0, 3.6]]),
            dict(box=[12.0, 6.0, 0.8], r=0.5, colour="#101011"),
        ],
        c="drw",
        src="M9+EXPB",
        tol=0.4,
        base="steel flange behind the panel",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin",
    maker_part="DAC3002",
    refs=[("M9", "both, straight on"), ("LEFTP", "real unit"), ("BEND", "real unit"), ("EXPB", "the cap on its own, No. 5")],
    build=["Round peg dia 4 on a flat plate that closes the cut-out."],
    motion=dict(kind="slide", axis="y"),
    unknown=["how far the peg stands out", "size of the plate"],
)

# ---------------------------------------------------------------- 8. PLACES
P.place("shell", "shell", 153.0, 66.0, 0.0, note="own axes from the middle of the case, base = desk")
P.place(
    "bottom_plate",
    "bottom_plate",
    drw(156.4, "EXPA", "middle of x 10.1 and 302.8", 1.0),
    65.4,
    m9(2.5, "underside"),
    parent="shell",
)
for k, (x, y) in SCREWS.items():
    P.place(
        "screw_bottom",
        "bottom.screw_" + k.replace(" ", "_"),
        photo(x, "UNDER+EXPA", "mean of photo and exploded view", 1.0),
        photo(y, "UNDER+EXPA", "mean of photo and exploded view", 1.0),
        est(4.4, "seat 1.9 deep", 0.7),
        parent="bottom_plate",
        face="bottom",
    )
for i, (x, y) in enumerate(STUDS):
    P.place(
        "stud",
        f"bottom.stud_{i + 1}",
        und_(x, "disc in the photo laid flat"),
        und_(y, "disc in the photo laid flat"),
        2.5,
        parent="bottom_plate",
        face="bottom",
    )
for k, x, y in (
    ("rear_left", 19.5, 11.3),
    ("rear_right", 273.5, 11.3),
    ("front_left", 19.5, 118.8),
    ("front_right", 273.5, 118.8),
):
    P.place(
        "foot", "foot_" + k, drw(x, "M8", "rear elevation", 0.5), drw(y, "EXPA", "exploded view", 0.8), 0, parent="bottom_plate"
    )
P.place("end_panel", "end_panel", end_(7.0, "inner face; outer face at x 5.0", 0.5), 66.0, 20.0, face="left", parent="shell")
P.place(
    "cord_hook",
    "cord_hook",
    end_(5.0, "on the panel face", 0.5),
    m9(15.5, "own middle"),
    m9(28.0, "own middle"),
    face="left",
    parent="end_panel",
)
P.place(
    "screw_end",
    "left.screw_rear",
    est(5.2, "head flat on the panel face", 0.6),
    m9(15.50, "head"),
    m9(25.66, "head"),
    face="left",
    parent="end_panel",
)
P.place(
    "screw_end",
    "left.screw_front",
    est(5.2, "head flat on the panel face", 0.6),
    m9(115.69, "head"),
    m9(28.155, "head"),
    face="left",
    parent="end_panel",
)
P.put(
    "lock_slot",
    "rear.lock_slot",
    (drw(20.3, "M8", "rear elevation", 0.4), drw(33.8, "M8", "rear elevation", 0.4)),
    "rear",
    "Security lock slot",
    face="rear",
    face_y=2.97,
)

DIAL = dict(rhythm=(DL, "M11", "dial_escutcheon_rhythm"), scene=(DR, "M12", "dial_escutcheon_scene"))
for side, (dx, src, esc) in DIAL.items():
    X_, Y_ = m11(dx, "middle of the dial"), m11(Y(DS), "middle of the dial, s 68.47, in plan")
    P.place("dial_deck", f"{side}.deck", X_, Y_, 0, on_top=True, parent="shell")
    P.place("dial_ring", f"{side}.ring", X_, Y_, 0, on_top=True, parent=f"{side}.deck")
    P.place("dial_lens", f"{side}.lens", X_, Y_, 0, on_top=True, parent=f"{side}.deck")
    P.place(esc, f"{side}.escutcheon", X_, Y_, 0, on_top=True, parent=f"{side}.deck")


def on_dial(dx, a, r):
    return m11(round(dx + r * math.sin(rad(a)), 3), f"{r:g} mm from the middle of the dial at {a:g} degrees"), m11(
        Y(DS - r * math.cos(rad(a))), f"{r:g} mm from the middle of the dial at {a:g} degrees, in plan"
    )


RHY = [
    (-48, "roll", "ROLL"),
    (-24, "trans", "TRANS"),
    (0, "add", "ADD"),
    (24, "rev_delay", "REV DELAY"),
    (48, "offset", "OFFSET"),
    (132, "cymbal", "CYMBAL"),
    (156, "hi_hat", "HI HAT"),
    (180, "clap", "CLAP"),
    (-156, "snare", "SNARE"),
    (-132, "kick", "KICK"),
]
SCN = [
    (-48, "mod", "MOD"),
    (-24, "echo", "ECHO"),
    (0, "noise", "NOISE"),
    (24, "spiral_up", "SPIRAL UP"),
    (48, "reverb_up", "REVERB UP"),
    (132, "reverb_down", "REVERB DOWN"),
    (156, "spiral_down", "SPIRAL DOWN"),
    (180, "zip", "ZIP"),
    (-156, "lpf", "LPF"),
    (-132, "hpf", "HPF"),
]
for a, k, word in RHY:
    P.put(
        "key_rhythm",
        "rhythm." + k,
        on_dial(DL, a, RK),
        "RHYTHM FX",
        word + (" (audio effect)" if abs(a) < 90 else " (instrument sound)"),
        rot_deg=a,
        inside="rhythm.escutcheon",
        label=word,
        group_label="RHYTHM FX",
        manual_ref="p.11 No. 1",
    )
for a, k, word in SCN:
    P.put(
        "key_scene_up" if abs(a) < 90 else "key_scene_down",
        "scene." + k,
        on_dial(DR, a, RK),
        "SCENE FX",
        word + (" (build up)" if abs(a) < 90 else " (break down)"),
        rot_deg=a,
        inside="scene.escutcheon",
        label=word,
        group_label="SCENE FX",
        manual_ref="p.12 No. 3",
    )
P.put(
    "key_delete",
    "rhythm.delete",
    on_dial(DL, 90, RL),
    "RHYTHM FX",
    "DELETE",
    z_base=round(H0 + HL, 3),
    inside="rhythm.escutcheon",
    label="DELETE",
    manual_ref="p.11 No. 4",
)
P.put(
    "key_echo_plus",
    "scene.echo_plus",
    on_dial(DR, -90, RL),
    "SCENE FX",
    "ECHO+",
    rot_deg=180,
    z_base=round(H0 + HL, 3),
    inside="scene.escutcheon",
    label="ECHO+",
    manual_ref="p.12 No. 7",
)
ZR = round(H0 + bowl(40.1), 3)
P.put(
    "key_seq_overdub",
    "rhythm.overdub",
    (m10(40.99, "circle"), m10(Y(56.69), "circle, s 56.69")),
    "RHYTHM FX",
    "OVER DUB",
    rot_deg=-72.95,
    z_base=ZR,
    inside="rhythm.escutcheon",
    label="OVER DUB",
    group_label="4-BEAT SEQUENCER",
    manual_ref="p.11 No. 7",
)
P.put(
    "key_seq_exit",
    "rhythm.exit",
    (m10(40.99, "circle"), m10(Y(80.17), "circle, s 80.17")),
    "RHYTHM FX",
    "EXIT",
    rot_deg=-107.05,
    z_base=ZR,
    inside="rhythm.escutcheon",
    label="EXIT",
    group_label="4-BEAT SEQUENCER",
    manual_ref="p.11 No. 6",
)
P.put(
    "key_beat",
    "scene.beat_up",
    (m10(264.96, "circle"), m10(Y(56.69), "circle, s 56.69")),
    "SCENE FX",
    "ECHO+ BEAT up",
    rot_deg=72.95,
    z_base=ZR,
    inside="scene.escutcheon",
    cap_icon="triangle up",
    group_label="ECHO+BEAT",
    manual_ref="p.12 No. 6",
)
P.put(
    "key_beat",
    "scene.beat_down",
    (m10(264.96, "circle"), m10(Y(80.17), "circle, s 80.17")),
    "SCENE FX",
    "ECHO+ BEAT down",
    rot_deg=107.05,
    z_base=ZR,
    inside="scene.escutcheon",
    cap_icon="triangle down",
    group_label="ECHO+BEAT",
    manual_ref="p.12 No. 6",
)
P.put(
    "knob",
    "rhythm.control",
    (m11(DL, "middle of the dial"), m11(Y(DS), "middle of the dial")),
    "RHYTHM FX",
    "RHYTHM FX control, turn and push",
    rot_deg=0,
    inside="rhythm.escutcheon",
    manual_ref="p.11 No. 3",
    scale=dict(arc_deg=[-123, 123], r_mm=21.6),
)
P.put(
    "knob",
    "scene.control",
    (m11(DR, "middle of the dial"), m11(Y(DS), "middle of the dial")),
    "SCENE FX",
    "SCENE FX control, turn and push",
    rot_deg=0,
    inside="scene.escutcheon",
    manual_ref="p.12 No. 1",
    scale=dict(arc_deg=[-123, 123], r_mm=21.6),
)

P.put("key_auto", "bpm.auto", XY(129.44, 23.75), "BPM", "AUTO", label="AUTO", manual_ref="p.10 No. 1")
P.put("display", "bpm.display", XY(153.0, 23.82), "BPM", "BPM display", label="BPM", manual_ref="p.10 No. 2")
P.put("key_tap", "bpm.tap", XY(176.55, 23.75), "BPM", "TAP", label="TAP", manual_ref="p.10 No. 3")
P.put(
    "key_nudge",
    "bpm.nudge_minus",
    XY(145.85, 39.90, "TOPR"),
    "BPM",
    "NUDGE -",
    rot_deg=180,
    label="NUDGE",
    sublabel="-",
    cap_icon="triangle left",
    manual_ref="p.10 No. 4",
)
P.put(
    "key_nudge",
    "bpm.nudge_plus",
    XY(160.05, 39.90, "TOPR"),
    "BPM",
    "NUDGE +",
    label="NUDGE",
    sublabel="+",
    cap_icon="triangle right",
    manual_ref="p.10 No. 4",
)
P.put(
    "key_pill",
    "middle.customize_shift",
    XY(152.96, 53.92),
    "MIDDLE",
    "CUSTOMIZE SHIFT",
    label="CUSTOMIZE SHIFT",
    manual_ref="p.13",
)
P.put(
    "key_signal",
    "middle.signal_flow",
    XY(152.96, 68.44),
    "MIDDLE",
    "SIGNAL FLOW",
    label="SIGNAL FLOW",
    manual_ref="p.13 SIGNAL FLOW No. 1",
)
P.put(
    "lamp_arrow",
    "middle.signal_right",
    XY(161.44, 68.44),
    "MIDDLE",
    "SIGNAL FLOW to the right",
    manual_ref="p.13 SIGNAL FLOW No. 2",
)
P.put(
    "lamp_arrow",
    "middle.signal_left",
    XY(144.48, 68.44),
    "MIDDLE",
    "SIGNAL FLOW to the left",
    rot_deg=180,
    manual_ref="p.13 SIGNAL FLOW No. 3",
)
P.put("key_pill", "release.type", XY(152.96, 95.96), "RELEASE FX", "RELEASE FX type select", manual_ref="p.13 RELEASE FX No. 1")
P.put(
    "key_release",
    "release.key",
    XY(152.96, 113.00),
    "RELEASE FX",
    "RELEASE FX",
    label="RELEASE FX",
    manual_ref="p.13 RELEASE FX No. 2",
)
for x, k, word in ((146.433, "vinyl_brake", "VINYL BRAKE"), (152.923, "echo", "ECHO"), (159.447, "back_spin", "BACK SPIN")):
    P.put("lamp_dot", "release.lamp_" + k, XY(x, 89.749), "RELEASE FX", word + " lamp", label=word)
for x, s, k, word in (
    (286.569, 52.307, "short", "SHORT"),
    (287.962, 58.699, "1_8", "1/8"),
    (288.631, 65.154, "1_4", "1/4"),
    (288.661, 71.663, "1_2", "1/2"),
    (287.992, 78.143, "3_4", "3/4"),
    (286.588, 84.52, "1_1", "1/1"),
):
    P.put("lamp_dot", "scene.lamp_" + k, XY(x, s), "SCENE FX", "ECHO+ beat " + word, label=word, manual_ref="p.12 No. 5")
P.put("lamp_peak", "peak.in", XY(145.31, 8.87), "PEAK", "INPUT peak", label="IN", group_label="PEAK", manual_ref="p.9 No. 1")
P.put("lamp_peak", "peak.out", XY(160.61, 8.87), "PEAK", "OUTPUT peak", label="OUT", group_label="PEAK", manual_ref="p.9 No. 2")


def level_place(dx, mid_deg, side):
    """middle of one half: 8.2 mm along the ring and 0.5 mm toward the dial from the middle of the rocker"""
    t, u = (math.cos(rad(mid_deg)), math.sin(rad(mid_deg))), (math.sin(rad(mid_deg)), -math.cos(rad(mid_deg)))
    x, s = dx + RM * u[0] + side * 8.2 * t[0] - 0.5 * u[0], DS + RM * u[1] + side * 8.2 * t[1] - 0.5 * u[1]
    return m11(round(x, 3), "middle of the half"), m11(Y(s), "middle of the half, in plan")


P.put(
    "key_level_a",
    "instrument_level.plus",
    level_place(DL, -131.9, 1),
    "INSTRUMENT LEVEL",
    "INSTRUMENT LEVEL +",
    rot_deg=-131.9,
    label="INSTRUMENT LEVEL",
    sublabel="+",
    cap_icon="triangle outward",
    manual_ref="p.11 No. 5",
)
P.put(
    "key_level_b",
    "instrument_level.minus",
    level_place(DL, -131.9, -1),
    "INSTRUMENT LEVEL",
    "INSTRUMENT LEVEL -",
    rot_deg=-131.9,
    label="INSTRUMENT LEVEL",
    sublabel="-",
    cap_icon="triangle outward",
    manual_ref="p.11 No. 5",
)
P.put(
    "key_level_b",
    "noise_level.plus",
    level_place(DR, 48.1, -1),
    "NOISE LEVEL",
    "NOISE LEVEL +",
    rot_deg=48.1,
    label="NOISE LEVEL",
    sublabel="+",
    cap_icon="triangle outward",
    manual_ref="p.12 No. 4",
)
P.put(
    "key_level_a",
    "noise_level.minus",
    level_place(DR, 48.1, 1),
    "NOISE LEVEL",
    "NOISE LEVEL -",
    rot_deg=48.1,
    label="NOISE LEVEL",
    sublabel="-",
    cap_icon="triangle outward",
    manual_ref="p.12 No. 4",
)

LE = lambda y, z: (m9(y, "from the rear of the plan"), m9(z, "above the desk"))
P.put("dc_in", "left.dc_in", LE(15.50, 15.8), "left end", "5V DC", face="left", face_x=FX, label="5V DC", manual_ref="p.8 No. 3")
P.put("usb_b", "left.usb", LE(27.72, SZ_Z), "left end", "USB", face="left", face_x=FX, label="USB", manual_ref="p.8 No. 4")
for y, k, part, word, one in (
    (43.625, "in_r", "rca_red", "INPUT", "R"),
    (57.683, "in_l", "rca_white", "INPUT", "L"),
    (71.695, "out_r", "rca_red", "OUTPUT", "R"),
    (85.754, "out_l", "rca_white", "OUTPUT", "L"),
):
    P.put(
        part,
        "left." + k,
        LE(y, SZ_Z),
        "left end",
        f"{word} {one}",
        face="left",
        face_x=FX,
        label=word,
        sublabel=one,
        manual_ref="p.8 No. 6" if word == "INPUT" else "p.8 No. 8",
    )
P.put(
    "phones",
    "left.phones",
    LE(101.68, SZ_Z),
    "left end",
    "PHONES",
    face="left",
    face_x=FX,
    label="PHONES",
    manual_ref="p.8 No. 9",
)
P.put(
    "vol_shaft",
    "left.phones_vol",
    LE(115.72, SZ_Z),
    "left end",
    "Headphones VOL",
    face="left",
    face_x=FX,
    label="VOL",
    manual_ref="p.8 No. 10",
)
P.put(
    "slide_cap",
    "left.power",
    LE(32.31, 34.67),
    "left end",
    "ON / STANDBY switch",
    face="left",
    face_x=FX,
    label="ON",
    sublabel="STANDBY",
    manual_ref="p.8 No. 5",
)
P.put(
    "slide_cap",
    "left.signal_level",
    LE(65.03, 32.12),
    "left end",
    "SIGNAL LEVEL switch, +4 dB / 0 dB / -10 dB",
    face="left",
    face_x=FX,
    label="SIGNAL LEVEL",
    manual_ref="p.8 No. 7",
)

# ---------------------------------------------------------------- 9. PRINTING (level = height of the printed surface above the panel)
INK, ON_PANEL = "#e8e8e8", dict(level=0.02, note="printed on the painted panel")
WHITE = dict(color=INK)
box_ = lambda k: Box(*WORK[k])
YH = lambda s, h: round(s * C + h * N, 3)
for k, word, col in (
    ("RHYTHM FX", None, "#c4c4c8"),
    ("SCENE FX", None, "#c4c4c8"),
    ("BPM", None, INK),
    ("TAP", None, INK),
    ("IN", None, INK),
    ("PEAK", None, INK),
    ("OUT", None, INK),
    ("NUDGE", None, INK),
    ("CUSTOMIZE SHIFT", None, INK),
    ("SIGNAL FLOW", None, INK),
    ("RELEASE FX", None, INK),
    ("VINYL", None, INK),
    ("BRAKE", None, INK),
    ("ECHO", None, INK),
    ("BACK", None, INK),
    ("SPIN", None, INK),
    ("LEVEL left", "LEVEL", INK),
    ("LEVEL right", "LEVEL", INK),
    ("SHORT", None, INK),
    ("1/8", None, INK),
    ("1/4", None, INK),
    ("1/2", None, INK),
    ("3/4", None, INK),
    ("1/1", None, INK),
    ("REMIX STATION", None, INK),
    ("RMX-500", None, INK),
):
    P.text(word or k, box_(k), color=col, **ON_PANEL)
P.text("INSTRUMENT", Box(10.3, 114.9, 26.6, 117.0), color=INK, **ON_PANEL)
P.print(
    "printed_icon",
    [8.2, Y(113.7), 28.8, Y(118.15)],
    "TOPR",
    icon="round-ended outline round INSTRUMENT",
    outline=[[x, Y(s)] for x, s in pill(18.5, 115.92, 20.05, 3.9)],
    line_mm=0.55,
    color=INK,
    **ON_PANEL,
)
P.print("printed_fill", [276.55, Y(16.95), 287.45, Y(20.4)], "TOPR", corner_r=1.7, color=INK, **ON_PANEL)
P.text("NOISE", box_("NOISE"), color="#1c1c1d", level=0.03, note="dark letters in the filled white field")
for x0, s0, x1, s1, what in (
    (143.1, 33.93, 145.25, 34.40, "minus"),
    (160.7, 33.93, 162.8, 34.40, "plus, bar"),
    (161.53, 33.13, 162.0, 35.22, "plus, post"),
    (20.2, 107.4, 22.27, 107.87, "plus, bar"),
    (21.0, 106.6, 21.47, 108.7, "plus, post"),
    (33.25, 121.87, 35.35, 122.35, "minus"),
    (270.65, 14.72, 272.7, 15.18, "plus, bar"),
    (271.45, 13.9, 271.9, 15.97, "plus, post"),
    (283.65, 29.17, 285.75, 29.62, "minus"),
    (152.74, 98.22, 153.2, 100.85, "line from the type key to the RELEASE key"),
):
    P.print("printed_line", [x0, Y(s0), x1, Y(s1)], "TOPR", what=what, color=INK, **ON_PANEL)
T = P.drawing("work/top.json", "M10", along=True)
FLOW = [[round(f["x"], 2), round(f["y"], 2)] for f in T.inside(138, Y(63.8), 168, Y(73.3)) if f["w"] < 0.45 and f["h"] < 0.45]
P.print(
    "printed_dots",
    [139.5, Y(64.3), 166.4, Y(72.8)],
    "M10",
    points=FLOW,
    dot_mm=0.35,
    what=f"field of {len(FLOW)} dots in the shape of a double arrow, pitch 1.2 x 1.0",
    color=INK,
    **ON_PANEL,
)
P.brand([13.1, Y(12.4), 45.2, Y(17.1)], "TOPR", "maker lettering, white, on the panel")


def arc_word(word, key, dx, src, on, level, outside=False, r=None, color=INK, **kw):
    a0, a1, r0, r1 = POLAR[key]
    r0, r1 = r or (r0, r1)
    if a0 > 180 or a1 > 180.5 and a0 > 170:
        pass
    a = [(dx + q * math.sin(rad(b)), DS - q * math.cos(rad(b))) for q in (r0, r1) for b in (a0, (a0 + a1) / 2, a1)]
    rect = [
        round(min(p[0] for p in a), 2),
        YH(min(p[1] for p in a), level),
        round(max(p[0] for p in a), 2),
        YH(max(p[1] for p in a), level),
    ]
    f, t = (a1, a0) if outside else (a0, a1)
    P.print(
        "printed_arc_text",
        rect,
        src,
        text=word,
        centre=[dx, YH(DS, level)],
        r_mm=round(r1 if outside else r0, 2),
        from_deg=f,
        to_deg=t,
        size_mm=round(r1 - r0, 2),
        color=color,
        level=level,
        **(dict(on=on) if on else {}),
        **(dict(reads="from outside") if outside else {}),
        **kw,
    )


LOWT, MIDT, PILT, HIGHT = 2.2, 2.45, 2.62, 2.85  # heights of the hollow face under the letters
for word, key, on in (
    ("ROLL", "L ROLL", "roll"),
    ("TRANS", "L TRANS", "trans"),
    ("ADD", "L ADD", "add"),
    ("OFFSET", "L OFFSET", "offset"),
):
    arc_word(word, key, DL, "M11", "rhythm." + on, MIDT, r=(39.72, 41.95))
arc_word("REV", "L REV", DL, "M11", "rhythm.rev_delay", HIGHT)
arc_word("DELAY", "L DELAY", DL, "M11", "rhythm.rev_delay", LOWT)
TL = P.drawing("work/topL.json", "M11", along=True)
for word, key, on, shape in (
    ("CYMBAL", "L CYMBAL", "cymbal", "F174"),
    ("HI HAT", "L HI HAT", "hi_hat", "F173"),
    ("CLAP", "L CLAP", "clap", "F172"),
    ("SNARE", "L SNARE", "snare", "F171"),
    ("KICK", "L KICK", "kick", "F170"),
):
    arc_word(word, key, DL, "M11", "rhythm." + on, PILT, outside=True, r=(39.8, 42.0))
    P.print(
        "printed_icon",
        TL[shape].rect,
        "M11",
        icon="bent round-ended outline round " + word,
        outline=[[round(x, 2), round(y + PILT * N, 2)] for x, y in TL[shape].pts],
        line_mm=0.55,
        color=INK,
        level=PILT,
        on="rhythm." + on,
    )
for word, key, on in (("MOD", "R MOD", "mod"), ("ECHO", "R ECHO", "echo")):
    arc_word(word, key, DR, "M12", "scene." + on, MIDT, r=(39.75, 41.97))
arc_word("SPIRAL", "R SPIRAL top", DR, "M12", "scene.spiral_up", HIGHT)
arc_word("UP", "R UP a", DR, "M12", "scene.spiral_up", LOWT)
arc_word("REVERB", "R REVERB top", DR, "M12", "scene.reverb_up", HIGHT)
arc_word("UP", "R UP b", DR, "M12", "scene.reverb_up", LOWT)
for word, key, on, lev_ in (
    ("DOWN", "R DOWN a", "reverb_down", HIGHT),
    ("REVERB", "R REVERB low", "reverb_down", LOWT),
    ("DOWN", "R DOWN b", "spiral_down", HIGHT),
    ("SPIRAL", "R SPIRAL low", "spiral_down", LOWT),
    ("ZIP", "R ZIP", "zip", MIDT),
    ("LPF", "R LPF", "lpf", MIDT),
    ("HPF", "R HPF", "hpf", MIDT),
):
    arc_word(word, key, DR, "M12", "scene." + on, lev_, outside=True)
NOISE_OUT = (
    arc(DR, DS, 42.8, -6.2, 6.2, 10)
    + [
        [DR + 40.66 * math.sin(rad(6.2)) + 2.14 * math.cos(rad(q)), DS - 40.66 * math.cos(rad(6.2)) + 2.14 * math.sin(rad(q))]
        for q in range(-66, 80, 18)
    ]
    + arc(DR, DS, 38.52, 6.2, -6.2, 10)
    + [
        [DR - 40.66 * math.sin(rad(6.2)) - 2.14 * math.cos(rad(q)), DS - 40.66 * math.cos(rad(6.2)) + 2.14 * math.sin(rad(q))]
        for q in range(66, -80, -18)
    ]
)
P.print(
    "printed_icon",
    [DR - 6.0, YH(DS - 42.8, PILT), DR + 6.0, YH(DS - 38.3, PILT)],
    "M12",
    icon="bent round-ended field, filled, under NOISE",
    outline=[[round(x, 2), YH(s, PILT)] for x, s in NOISE_OUT],
    color=INK,
    level=PILT,
    on="scene.noise",
)
POLAR["R NOISE"] = [-5.2, 5.2, 39.65, 41.85]
arc_word("NOISE", "R NOISE", DR, "M12", "scene.noise", 2.64, color="#1c1c1d", note="dark letters in the filled white field")
for k, side in (("DELETE", "rhythm"), ("ECHO+", "scene")):
    x0, s0, x1, s1 = WORK[k]
    P.text(
        k,
        [x0, YH(s0, 2.5), x1, YH(s1, 2.5)],
        "TOPR",
        color=INK,
        level=2.5,
        note=f"on the side field of the {side} dial, which rises from 1.4 to 2.5 mm under the word",
    )
for k, z in (("4-BEAT", 3.0), ("SEQUENCER", 3.4), ("ECHO+BEAT", 3.4)):
    x0, s0, x1, s1 = WORK[k]
    P.text(
        k,
        [x0, YH(s0, z), x1, YH(s1, z)],
        "TOPR",
        color=INK,
        level=z,
        note="on the hollow side field, which rises outward from 1.1 to 3.4 mm under the word; level is its highest place",
    )
KEYT = 3.42
for k, col, on in (("OVER", REDK, "rhythm.overdub"), ("DUB", REDK, "rhythm.overdub"), ("EXIT", ORANGE, "rhythm.exit")):
    x0, s0, x1, s1 = WORK[k]
    P.text(
        k,
        [x0, YH(s0, KEYT), x1, YH(s1, KEYT)],
        "TOPR",
        color=col,
        level=KEYT,
        on=on,
        light=True,
        note="clear letters in the black disc; the disc leans 8.6 degrees toward the middle of the dial, level is its highest place",
    )
P.text("AUTO", Box(*WORK["AUTO"]), color=REDK, level=0.92, on="bpm.auto", light=True, note="clear letters in the black disc")
for dx, src, words in (
    (
        DL,
        "M11",
        (
            ("AUDIO EFFECT", "L AUDIO EFFECT", 0.6, False),
            ("INSTRUMENT", "L INSTRUMENT", 0.6, True),
            ("PUSH EFFECT", "L PUSH EFFECT", 0.02, True),
        ),
    ),
    (
        DR,
        "M12",
        (
            ("BUILD UP", "R BUILD UP", 0.6, False),
            ("BREAK DOWN", "R BREAK DOWN", 0.6, True),
            ("PUSH EFFECT", "R PUSH EFFECT R", 0.02, True),
        ),
    ),
):
    for word, key, lv, out_ in words:
        arc_word(word, key, dx, src, None, lv, outside=out_, note="on the gloss black middle plate")
ARCS = {
    DL: [dict(a0=-114.0, a1=-40.1), dict(a0=-35.9, a1=35.8), dict(a0=40.1, a1=111.9), dict(a0=116.1, a1=123.0)],
    DR: [dict(a0=-123.0, a1=123.0)],
}
for dx, src in ((DL, "M11"), (DR, "M12")):
    P.print(
        "printed_arc",
        [round(dx - 21.96, 2), Y(DS - 21.96), round(dx + 21.96, 2), Y(DS + 12.0)],
        src,
        centre=[dx, Y(DS)],
        r_outer=21.96,
        r_inner=21.23,
        w_centre=0.73,
        arcs=[dict(q, w0=0.73, w1=0.73) for q in ARCS[dx]],
        color=INK,
        level=0.01,
        note="white arc on the gloss black middle plate round the knob",
    )
P.print(
    "printed_dots",
    [DL - 18.8, Y(DS + 11.0), DL - 17.4, Y(DS + 12.4)],
    "M11",
    points=[[round(DL + 21.6 * math.sin(rad(-122.9)), 2), Y(DS - 21.6 * math.cos(rad(-122.9)))]],
    dot_mm=1.2,
    color=INK,
    level=0.01,
    note="round dot at the lower left end of the arc: effect off",
)
# sunk signs of the keys
SUNK = dict(color="#0c0c0d", line_mm=0.12)
tri = lambda x, s, h, pts: [[round(x + a, 3), YH(s + b, h)] for a, b in pts]
for x, d, on in ((144.14, -1, "bpm.nudge_minus"), (161.70, 1, "bpm.nudge_plus")):
    q = tri(x, 39.90, 1.5, [(-1.095 * d, -0.89), (1.095 * d, 0), (-1.095 * d, 0.89)])
    P.print(
        "printed_icon",
        [x - 1.1, YH(39.0, 1.5), x + 1.1, YH(40.8, 1.5)],
        "M10",
        icon="sunk triangle pointing " + ("right" if d > 0 else "left"),
        outline=q,
        level=1.55,
        on=on,
        **SUNK,
    )
for s, d, on in ((56.69, -1, "scene.beat_up"), (80.17, 1, "scene.beat_down")):
    q = tri(264.96, s, KEYT, [(-1.015, -1.235 * d), (1.015, -1.235 * d), (0, 1.235 * d)])
    P.print(
        "printed_icon",
        [263.94, YH(s - 1.24, KEYT), 265.98, YH(s + 1.24, KEYT)],
        "M12",
        icon="sunk triangle pointing " + ("down" if d > 0 else "up"),
        outline=q,
        level=KEYT,
        on=on,
        **SUNK,
    )
for dx, tip, on, src in (
    (DL, -122.05, "instrument_level.plus", "M11"),
    (DL, -141.70, "instrument_level.minus", "M11"),
    (DR, 38.29, "noise_level.plus", "M12"),
    (DR, 57.94, "noise_level.minus", "M12"),
):
    d = 1 if (tip > -131.9 and dx == DL) or (tip > 48.1 and dx == DR) else -1
    back = tip - d * 2.1
    q = [(dx + r * math.sin(rad(a)), DS - r * math.cos(rad(a))) for a, r in ((tip, 63.18), (back, 62.25), (back, 64.11))]
    P.print(
        "printed_icon",
        [
            round(min(p[0] for p in q), 2),
            YH(min(p[1] for p in q), 1.6),
            round(max(p[0] for p in q), 2),
            YH(max(p[1] for p in q), 1.6),
        ],
        src,
        icon="sunk triangle pointing outward along the ring",
        outline=[[round(a, 2), YH(b, 1.6)] for a, b in q],
        level=1.65,
        on=on,
        **SUNK,
    )

# left end: [y0, z0, y1, z1]
GREY = "#c9c9cb"
for word, y0, z0, y1, z1 in (
    ("5V DC", 11.91, 5.93, 19.09, 8.29),
    ("USB", 25.32, 5.93, 30.13, 8.29),
    ("INPUT", 47.0, 5.93, 54.23, 8.29),
    ("OUTPUT", 73.94, 5.93, 83.51, 8.29),
    ("PHONES", 96.75, 5.93, 106.59, 8.29),
    ("VOL", 113.34, 5.93, 118.05, 8.29),
    ("ON", 27.82, 26.67, 31.09, 29.04),
    ("STANDBY", 32.76, 26.67, 43.71, 29.04),
    ("-10dB", 52.5, 26.67, 60.29, 29.04),
    ("+4dB", 69.11, 26.67, 75.67, 29.04),
    ("0dB", 62.41, 24.38, 66.98, 26.70),
    ("SIGNAL", 80.94, 26.67, 89.77, 29.04),
    ("LEVEL", 90.51, 26.67, 97.75, 29.04),
):
    P.text(word, [y0, z0, y1, z1], "M9", face="left", color=GREY)
for word, y0, y1 in (("R", 41.13, 43.64), ("L", 57.70, 60.20), ("R", 69.19, 71.69), ("L", 85.75, 88.26)):
    P.print(
        "printed_fill",
        [y0, 5.60, y1, 8.61],
        "M9",
        face="left",
        corner_r=0.3,
        color=GREY,
        text=word,
        text_color="#1d1d1e",
        text_rect=[round(y0 + 0.55, 2), 6.0, round(y1 - 0.55, 2), 8.2],
    )
P.print("printed_line", [108.09, 6.98, 111.84, 7.24], "M9", face="left", color=GREY, what="line between PHONES and VOL")
P.print(
    "printed_dots",
    [29.1, 30.2, 36.9, 31.0],
    "M9",
    face="left",
    points=[[29.5, 30.6], [36.5, 30.6]],
    dot_mm=0.8,
    color=GREY,
    what="ends of the ON / STANDBY switch",
)
P.print(
    "printed_dots",
    [61.7, 27.45, 67.6, 28.25],
    "M9",
    face="left",
    points=[[62.1, 27.85], [64.7, 27.85], [67.2, 27.85]],
    dot_mm=0.8,
    color=GREY,
    what="three positions of the SIGNAL LEVEL switch",
)
P.print(
    "printed_dots",
    [111.5, 11.6, 120.0, 12.4],
    "M9",
    face="left",
    points=[[111.9, 12.0], [119.6, 12.0]],
    dot_mm=0.8,
    color=GREY,
    what="ends of the VOL control",
)
P.print(
    "printed_icon",
    [77.3, 27.1, 78.8, 28.6],
    "M9",
    face="left",
    icon="small filled triangle pointing to the switch",
    outline=[[77.3, 27.85], [78.8, 27.1], [78.8, 28.6]],
    color=GREY,
)
P.print(
    "printed_icon",
    [113.69, 22.15, 117.70, 24.21],
    "M9",
    face="left",
    icon="wedge: volume rises toward the player",
    outline=[[113.69, 22.15], [117.70, 22.15], [117.70, 24.21]],
    line_mm=0.2,
    color=GREY,
)
P.print(
    "printed_icon",
    [10.94, 8.48, 20.06, 11.19],
    "M9",
    face="left",
    icon="polarity: minus outside, plus inside",
    line_mm=0.2,
    color=GREY,
    outlines=[
        [[10.94, 9.83], [12.3, 11.19], [13.66, 9.83], [12.3, 8.48]],
        [[17.34, 9.83], [18.7, 11.19], [20.06, 9.83], [18.7, 8.48]],
        [[11.7, 9.75], [12.9, 9.75], [12.9, 9.92], [11.7, 9.92]],
        [[18.1, 9.75], [19.3, 9.75], [19.3, 9.92], [18.1, 9.92]],
        [[18.62, 9.23], [18.78, 9.23], [18.78, 10.43], [18.62, 10.43]],
        [[13.66, 9.80], [14.3, 9.80], [14.3, 9.87], [13.66, 9.87]],
        [[15.5, 9.80], [17.34, 9.80], [17.34, 9.87], [15.5, 9.87]],
    ]
    + [
        [[round(15.5 + 1.2 * math.sin(rad(a)), 2), round(9.83 + 1.2 * math.cos(rad(a)), 2)] for a in range(-140, -39, 20)]
        + [[round(15.5 + 1.1 * math.sin(rad(a)), 2), round(9.83 + 1.1 * math.cos(rad(a)), 2)] for a in range(-40, -141, -20)]
    ],
)
P.brand([17.0, 15.3, 60.3, 21.9], "ANGLE", "maker lettering, silver grey, on the front wall", face="front")
P.brand([92.0, 15.0, 208.0, 32.0], "REAR1", "large maker lettering, on the rear wall", face="rear")
P.print(
    "printed_icon",
    [13.15, 29.35, 35.05, 38.25],
    "M8",
    face="rear",
    icon="thin round-ended outline round the lock slot and its sign",
    outline=[[x, z] for x, z in pill(24.1, 33.8, 21.45, 8.45)],
    line_mm=0.45,
    color="#a9a9ab",
)
P.print(
    "printed_icon",
    [27.2, 31.2, 31.2, 36.4],
    "M8",
    face="rear",
    icon="padlock with K (lock sign)",
    color="#a9a9ab",
    outlines=[
        [[27.2, 31.2], [31.2, 31.2], [31.2, 34.4], [27.2, 34.4]],
        [[27.9, 34.4], [28.4, 34.4], [28.4, 35.9], [30.0, 35.9], [30.0, 34.4], [30.5, 34.4], [30.5, 36.4], [27.9, 36.4]],
    ],
)

# ---------------------------------------------------------------- 10. PROOF AND WORDS
P.check("height over the knobs", 67.09, 67, "SPEC", 0.5)
P.check("depth in plan, side drawing set to scale by the width in the top drawing", 131.87, 132, "SPEC", 0.5)
P.check("case along the slope: top drawing against end drawing", 128.28, 128.40, "M9", 0.5)
P.check("ribbed ring of a dial: top drawing against dial drawing", 113.92, 113.93, "M11", 0.3)
P.camera_file(
    "ANGLE", "work/cam-angle.json", name="Maker render from the front right", note="576 marks shared with the straight render"
)
P.camera_file("ENDR", "work/cam-left.json", name="Maker render of the socket end", note="tested on 53 marks that were not used")
P.camera_file(
    "BAG",
    "work/cam-bag.json",
    name="Photo of a real early sample in its bag",
    note="picture taken at 0.8 of its size; only shapes, not the printing",
)
SHOP = "https://instrumentalparts.com/"
for ids, pic, page, shows in (
    (
        ["knob"],
        "products/371923/114098/control-booth-level-vr5506-2__30043.1556868553.jpg?c=2",
        "control-booth-level-vr5506/",
        "spare part DCS1104: the potentiometer under the knob, D-shaped shaft",
    ),
    (
        ["knob"],
        "products/371906/116417/DBN1008__38570.1660595308.png",
        "flange-nut-m9/",
        "spare part DBN1008: flange nut M9 that holds the potentiometer, hidden by the knob",
    ),
    (
        ["phones"],
        "products/374135/114732/nut-steel-9__37089.1556868800.jpg",
        "nut-m12/",
        "spare part NKX2FNI: nut M12 behind the socket panel",
    ),
    (
        [
            "key_rhythm",
            "key_scene_up",
            "key_scene_down",
            "key_delete",
            "key_echo_plus",
            "key_seq_overdub",
            "key_beat",
            "key_pill",
            "key_nudge",
            "key_signal",
            "key_release",
        ],
        "products/373078/116171/DSG1079__34078.1642780609.jpg?c=2",
        "switch-tact-dsg1079/",
        "spare part DSG1079: the tact switch under the key",
    ),
):
    for i in ids:
        P.parts[i]["references"].append(
            dict(
                source="spare part",
                url="https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/" + pic,
                found_on=SHOP + page,
                shows=shows,
            )
        )
P.materials = [
    dict(
        part="upper shell",
        material="plastic (est ABS), painted",
        finish="satin black with fine silver speckle",
        color=PAINT,
        src="BNOISE",
    ),
    dict(part="dial rings", material="turned aluminium", finish="bright, brushed round", color="#d4d6d8", src="BOVER"),
    dict(part="keys", material="plastic", finish="satin black, fine grain", color=SATIN, src="BOVER"),
    dict(part="middle plates of the dials", material="plastic", finish="gloss black", color="#101012", src="BOVER"),
    dict(part="big knobs", material="rubber-coated plastic", finish="matt soft black", color="#242426", src="BOVER"),
    dict(part="bottom plate", material="painted steel", finish="matt dark grey", color="#26272a", src="UNDER"),
]
P.specs = dict(
    power="5 V DC, 2 A from the adaptor DWR1542 (100-240 V); the unit takes 600 mA (USB 500 mA)",
    sampling="48 kHz, 24 bit",
    signal_to_noise_db=96,
    weight_kg=0.93,
    supplied=["AC adaptor DWR1542", "power cord", "USB cable", "quick start", "software card"],
    usb="class compliant MIDI and audio with the maker's driver; runs as a plug-in controller (RMX-500 plug-in)",
)
P.io = [
    dict(panel="left", what="5V DC in", count=1),
    dict(panel="left", what="USB type B", count=1),
    dict(panel="left", what="phono input L/R", count=1),
    dict(panel="left", what="phono output L/R", count=1),
    dict(panel="left", what="6.3 mm phones jack", count=1),
    dict(panel="rear", what="security lock slot", count=1),
]
P.gaps = [
    "The size in the batch list (320 x 167.3 x 73.9 mm) is wrong: the maker's quick start p.14 says 306 x 67 x 132 mm and 0.93 kg, and the two line drawings of the manual agree with it to 0.1 %.",
    "Inside: no photo or teardown found after about 30 searches; only the two exploded views of the service manual (RRV4508 p.56 and p.58) show the inside.",
    "Right end: no straight-on picture at table height; it is plain, its outline is the mirror image of the left end.",
    "Wall thickness of the shell, thickness of the two plates and the depth of the dents, seats and pockets are estimates.",
    "Underside: places read from one photo laid flat with feet and screws, good to about 1 mm; the serial number label is left blank on purpose.",
    "Printing on the underside differs by year: units of 2014 name Pioneer Corporation, a unit of 2019 names Pioneer DJ Corporation.",
    "Top of the LEVEL rockers: two readings differ by 0.2 to 0.4 mm.",
    "Rear lettering: zone good to 4 mm only (read from one photo taken in a club), lock slot and its frame from the small rear drawing.",
    "The parts list names the two middle plates the other way round than the exploded view draws them (DNK6301 FX, DNK6302 RTM).",
    "Single pieces without an online picture: panel, keys DAC2953 to DAC2981, lenses, end panel, slide caps, boards; shops list them without a photo.",
    "Not modelled as pieces: boards DWX3484 to DWX3490, holders, springs, flat cables, adaptor DWR1542 and power cord XDG3052 (part numbers in the service manual pages).",
    "Refused by the site: the whole service manual RRV4508 at elektrotanya.com, eBay and Reverb pages, several shops (bot check or 403).",
]
P.brief = dict(
    summary="A small wedge-shaped effect box: speckled black panel that leans 4.5 degrees toward the player, two raised round dials with ten curved keys each round a big ribbed knob, a narrow middle column with a red dot display and a turned RELEASE key, all sockets in the open left end.",
    start_from="Shares its foot, flat screw, sockets and tact keys with the RMX-1000 and the TORAIZ AS-1 (packets pioneer-rmx-1000 and pioneer-dj-toraiz-as-1). The dials are new.",
    new_shapes=[
        "Hollow dial face: ten keys, two side fields and the middle plate all lie on one bowl, h = -0.935 + r x r / 528 mm above the panel (radius 264 mm); its outer edge stands 3.8 mm above the panel, its middle lies 0.9 mm below.",
        "Sector key: 24 degrees less a 0.55 mm gap, r 30.17 to 50.05, with a light strip r 33.6 to 35.0 over its full width.",
        "Ribbed gloss black ring and bright turned ring round each dial.",
        "Big knob: skirt with 60 dimples, 20 grooves, raised white line that runs from the crown over the edge to the rim.",
        "LEVEL rockers: pieces of a ring that climb toward their ends, with a painted bridge between them.",
        "Shell with bowed ends (5.0 mm), a flat bevel round the panel and walls that lean outward 1.5 degrees.",
        "Open left end with a flat socket panel set 5 mm back and a sickle-shaped cord hook.",
    ],
)
P.play = [
    "RHYTHM FX keys: upper five choose an audio effect, lower five a drum sound; the big knob turns the amount and is pushed for an extra effect.",
    "SCENE FX keys: upper five build up (red), lower five break down (blue); the knob turns both ways from the middle and is pushed for an echo or a cut.",
    "OVER DUB records the drum hits in a 4 beat loop, EXIT stops it, DELETE + a key clears its hits.",
    "ECHO+ adds an echo, the two round keys set its beat length, shown by six red lamps from SHORT to 1/1.",
    "RELEASE FX: hold and let go for VINYL BRAKE, ECHO or BACK SPIN; the small key above chooses which.",
    "SIGNAL FLOW swaps the order of the two dials, shown by the two green arrows.",
    "AUTO finds the tempo, TAP sets it by hand, NUDGE - / + shifts it.",
    "CUSTOMIZE SHIFT + keys changes the sound settings.",
    "INSTRUMENT LEVEL and NOISE LEVEL: louder or softer.",
    "PEAK lamps: green, orange, red for input and output.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
