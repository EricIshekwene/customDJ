"""TORAIZ SP-16 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places on the panel are read square onto the 4 degree panel as (x, s): x from the outer face of the left end cheek, s down the panel
(s = 0 at the tip of the cable hook). Y(s) turns s into plan (y = 0 at the outer face of the rear wall)."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-toraiz-sp-16"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
QSG, MAN, SVC = (
    "manual/TORAIZ-SP-16_DRH1360B_quickstart-manual.pdf",
    "manual/TORAIZ-SP-16_DRI1377B_manual.pdf",
    "service/TORAIZSP16.pdf",
)
P.source("SPEC", QSG, page=14, title="Quick start guide DRH1360B p.14: specifications (sizes, weight, power, sockets)")
P.source("HOOKD", MAN, page=5, title="Manual p.5: the rear with cables and the cable hook", tag="drw", tol=0.5)
P.source("USBD", MAN, page=6, title="Manual p.6: the USB slot with its door open", tag="drw", tol=0.5)
P.source("TOPD", MAN, page=7, title="Manual p.7: line drawing of the whole top, square onto the panel", tag="drw", tol=0.15)
P.source("REARD", MAN, page=8, title="Manual p.8: line drawing of the rear", tag="drw", tol=0.1)
P.source(
    "PACK", SVC, page=1, title="Service manual p.59: packing, unit, mains adaptor and cables as line drawings", tag="drw", tol=5.0
)
P.source("PACKL", SVC, page=2, title="Service manual p.60: parts list of the packing")
P.source(
    "CASE",
    SVC,
    page=3,
    title="Service manual p.61: exploded view of the outside, an exact isometric CAD view (0.53046 pt per mm on all three axes)",
    tag="drw",
    tol=0.1,
)
P.source("CASEL", SVC, page=4, title="Service manual p.62: parts list of the outside")
P.source(
    "PANEL",
    SVC,
    page=5,
    title="Service manual p.63: exploded view of the panel, 1 of 2 (LCD, buttons of the USB corner, USB door)",
    tag="drw",
    tol=0.2,
)
P.source("PANELL", SVC, page=6, title="Service manual p.64: parts list of the panel, 1 of 2")
P.source(
    "PANEL2",
    SVC,
    page=7,
    title="Service manual p.65: exploded view of the panel, 2 of 2 (keys, pads, step keys, control panel sheet)",
    tag="drw",
    tol=0.2,
)
P.source("PANEL2L", SVC, page=8, title="Service manual p.66: parts list of the panel, 2 of 2")
P.source(
    "CHAS", SVC, page=9, title="Service manual p.67: exploded view of the chassis with boards and sockets", tag="drw", tol=1.0
)
P.source("CHASL", SVC, page=10, title="Service manual p.68: parts list of the chassis")
P.source("TOP", "photo/pioneerdj_toraiz-sp-16_5.png", title="Maker render, straight onto the top, 3501 px", tag="photo", tol=0.1)
P.source(
    "ANGLE",
    "photo/pioneerdj_toraiz-sp-16_2.png",
    title="Maker render, from the front right and above, 3500 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "REAR", "photo/pioneerdj_toraiz-sp-16_3.png", title="Maker render, straight onto the rear, 3502 px", tag="photo", tol=0.1
)
P.source("BAG", "photo/pioneerdj_djc-tsp16-bag_1.png", title="Maker photo of the unit, unlit, in its bag", tag="photo", tol=0.5)
P.source(
    "BONF",
    "photo/bonedo_00_Pioneer_Toraiz_SP16.jpg",
    title="Photo of a real unit from the front and above, 3400 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "BONR",
    "photo/bonedo_n10_Pioneer_Toraiz_SP16-2048x1229.jpg",
    title="Photo of a real unit: right half of the rear with hook, LINK, MIDI, USB",
    tag="photo",
    tol=0.4,
)
P.source(
    "BONR2",
    "photo/bonedo_11_Pioneer_Toraiz_SP16-2048x1205.jpg",
    title="Photo of a real unit: left half of the rear with the ten jacks",
    tag="photo",
    tol=0.4,
)
P.source(
    "BONS", "photo/bonedo_18_Pioneer_Toraiz_SP16-2048x1205.jpg", title="Photo of a real unit: lit screen", tag="photo", tol=0.5
)
P.source(
    "BONE",
    "photo/bonedo_19_Pioneer_Toraiz_SP16-2048x1205.jpg",
    title="Photo of a real unit: parameter knobs under the screen",
    tag="photo",
    tol=0.5,
)
P.source(
    "GTOP",
    "photo/googleapis_12_Pioneer_Toraiz_SP16-2048x1205.jpg",
    title="Photo of a real unit from above, switched off",
    tag="photo",
    tol=0.4,
)
P.source(
    "GSTRIP",
    "photo/googleapis_20_Pioneer_Toraiz_SP16-2048x1205.jpg",
    title="Photo of a real unit: touch strip, MODE and HOLD",
    tag="photo",
    tol=0.4,
)
P.source(
    "GFILT",
    "photo/googleapis_21_Pioneer_Toraiz_SP16-2048x1205.jpg",
    title="Photo of a real unit: filter knobs with their scales",
    tag="photo",
    tol=0.3,
)
P.source("STEPS", "photo/cdm_sps16-13.jpg", title="Photo of a real unit: step keys from close up", tag="photo", tol=0.4)
P.source("USBC", "photo/cdm_sps16-15.jpg", title="Photo of a real unit: USB corner, BACK, HOME", tag="photo", tol=0.4)
P.source("LCHEEK", "photo/cdm_sps16-5.jpg", title="Photo of a real unit: left end cheek", tag="photo", tol=0.5)
P.source("REARC", "photo/cdm_sps16-8.jpg", title="Photo of a real unit: rear corner", tag="photo", tol=0.5)
P.source(
    "BELOW",
    "photo/yimg_i-img1200x1200-1798694142400uqi3wj.jpg",
    title="Photo of a used unit, straight onto the underside",
    tag="photo",
    tol=0.5,
)
P.source("BELOW2", "photo/googleusercontent_10.jpg", title="Photo of a second used unit, underside", tag="photo", tol=0.8)
P.source(
    "BELOW3",
    "photo/yimg_i-img1200x1200-17979873891325qcjzf035.jpg",
    title="Photo of a used unit: print of the underside and a sunk screw from close up",
    tag="photo",
    tol=0.4,
)
P.source(
    "RREAR",
    "photo/googleusercontent_4_ec593d.jpg",
    title="Photo of a used unit, straight onto the rear, 2200 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "RTOP", "photo/googleusercontent_3_f0d2a1.jpg", title="Photo of a used unit, whole top, switched off", tag="photo", tol=0.4
)
P.source("END1", "photo/googleusercontent_1_f2bbfb.jpg", title="Photo of a used unit, one end cheek", tag="photo", tol=0.5)
P.source("END2", "photo/googleusercontent_2_49547d.jpg", title="Photo of a used unit, the other end cheek", tag="photo", tol=0.5)
P.source("UDOOR", "photo/googleusercontent_8.jpg", title="Photo of a used unit: USB door open", tag="photo", tol=0.5)
P.source(
    "UDOOR2",
    "photo/marktplaats_c58c2f1f-7ba9-4b63-a895-9a82b7e1a914.jpg",
    title="Photo of a second used unit: USB door open",
    tag="photo",
    tol=0.5,
)
P.source(
    "LEFTL", "photo/audiofanzine_1571753.jpg", title="Photo of a real unit from table height, left end", tag="photo", tol=0.5
)
P.source("REARL", "photo/audiofanzine_1571769.jpg", title="Photo of a real unit: rear from close up", tag="photo", tol=0.5)
P.source(
    "MLEFT",
    "photo/microcms-assets_FF809FED-4F15-4E94-B578-2286BC259AE8.jpg",
    title="Maker photo from the left",
    tag="photo",
    tol=0.4,
)
P.source(
    "MRIGHT",
    "photo/microcms-assets_D55BFAA7-7018-4F4F-8E46-5BD20C1ACEBB.jpg",
    title="Maker photo from the right",
    tag="photo",
    tol=0.4,
)
P.source(
    "MACRO",
    "photo/microcms-assets_180F35EA-807F-47C4-AE76-7BBD538A689C.jpg",
    title="Maker close-up: parameter knob, SHIFT, step keys",
    tag="photo",
    tol=0.2,
)
P.source(
    "ADAPT",
    "photo/marktplaats_f5b91f3f-0281-46d9-afe1-ca61a6050b04.jpg",
    title="Photo of the supplied mains adaptor",
    tag="photo",
    tol=3.0,
)
P.source(
    "SP_KNOB",
    "photo/bigcommerce_rotary-sw-knob-hm-3__71834.1556868470.jpg",
    title="Spare part: metal knob DAA1256",
    tag="photo",
    tol=0.3,
)
P.source(
    "SP_LEVEL",
    "photo/bigcommerce_DAA1369__35688.1672857698.png",
    title="Spare part: INPUT LEVEL knob DAA1369",
    tag="photo",
    tol=0.3,
)
P.source(
    "SP_SCREW", "photo/bigcommerce_screw-45__95529.1556868454.jpg", title="Spare part: screw BBZ30P080FTB", tag="photo", tol=0.4
)
P.source(
    "SP_SCREW10", "photo/bigcommerce_screw-48__34059.1556868456.jpg", title="Spare part: screw BPZ30P100FTB", tag="photo", tol=0.4
)
P.source(
    "SP_FLAT",
    "photo/bigcommerce_yhst-15436568105612_2272_2632316__06967.1556868545.jpg",
    title="Spare part: flat screw DBA1290",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_NUT", "photo/bigcommerce_nut-steel-9__37089.1556868800.jpg", title="Spare part: hexagon nut NKX2FNI", tag="photo", tol=0.4
)

# ---------------------------------------------------------------- 2. HELPERS
Y = lambda s, n=0.0: round(s * 0.997564 + n * 0.069756 - 11.74, 2)  # square onto the panel -> plan
c_ = lambda v, how, tol=0.1: drw(v, "CASE", how, tol)
t_ = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)
r_ = lambda v, how, tol=0.1: drw(v, "REARD", how, tol)
b_ = lambda v, how, tol=0.15: photo(v, "REAR", how, tol)
u_ = lambda v, how, tol=0.5: photo(v, "BELOW", how, tol)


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


def ring_pts(cx, cy, r, n=40):
    return [
        [round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


def rrect(cx, cy, w, h, r, n=4):
    return fillet([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r, n)


def T_(x, s, h):
    """a place read in the maker's straight render at h mm above the panel (minus: below): takes out the perspective of its camera
    (2290 mm above x 218, s 131.5) -> x, s square under the point"""
    return 218 + (x - 218) * (1 - h / 2290), 131.5 + (s - 131.5) * (1 - h / 2290)


def W_(x, s, h=0.0):
    """x, s read square onto the panel, h above it -> x, y in plan and z above the desk"""
    return round(x, 3), round(s * 0.997564 + h * 0.069756 - 11.74, 3), round(58.881 - s * 0.069756 + h * 0.997564, 3)


def Box(x0, x1, s0, s1, src="TOP", plan=True, h=0.0, seen=0.0):
    """the box round a printed word, for P.text: s read square onto the panel (turned into plan), or z on a wall (plan=False).
    h = height of the printed face above the panel, seen = height at which the render was read (takes out its perspective)"""
    if seen:
        (x0, s0), (x1, s1) = T_(x0, s0, seen), T_(x1, s1, seen)
    a, b = (Y(s0, h), Y(s1, h)) if plan else (s0, s1)
    d = dict(x0=round(x0, 2), y0=a, x1=round(x1, 2), y1=b, x=(x0 + x1) / 2, y=(a + b) / 2, w=x1 - x0, h=round(s1 - s0, 2))
    return Shape(d, src, "photo", 0.1, "letters")


# ---------------------------------------------------------------- 3. BODY
W, D = pub(436.5, "SPEC"), c_(247.38, "outer face of the rear wall to the front edge of the sheet, without cheeks and cable hook")
H = c_(53.1, "upper edge of the rear wall, where the rounded rear edge of the sheet begins")
FOOT = c_(4.0, "flat underside of the bottom cover above the desk")
SLOPE = [(0, 53.1), (1.27, 54.81), (7.03, 57.29), (7.89, 57.5), (230.46, 41.94), (230.89, 41.8), (245.91, 37.15), (247.38, 35.25)]
P.slope(
    SLOPE,
    "CASE",
    tol=0.1,
    note="side view of the control panel sheet: [y, z], y in plan from the outer face of the rear wall, z above the desk. "
    "A rounded edge and a 6 mm strip at the rear, then 4.0 degrees down toward the player over 222.6 mm, then 17.2 degrees over the front strip of 15 mm",
)
P.identity = dict(
    brand="Pioneer DJ",
    model="TORAIZ SP-16",
    type_no="TSP-16",
    maker="Pioneer DJ Corporation with Dave Smith Instruments",
    category="sampler (pad controller)",
    kind="standalone sampler and step sequencer with analog filters",
    decks=0,
    mixer_channels=0,
    year_released=pub(2016, "SPEC", "year printed in the quick start guide"),
    status="discontinued",
    colours=["black"],
)
FEET = [(35.25, 24.9), (401.25, 24.9), (35.25, 194.9), (401.25, 194.9), (218.25, 105.0)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=c_(0.5, "outer edges of the end cheeks seen from above, nearly sharp", 0.3),
    published=dict(width_mm=W, depth_mm=pub(261.2, "SPEC"), height_mm=pub(74.3, "SPEC"), weight_kg=pub(3.2, "SPEC")),
    measured=dict(
        height_over_knobs_mm=c_(74.39, "desk to the top of the metal knobs"),
        depth_with_hook_mm=c_(260.93, "front of the end cheeks to the tip of the cable hook"),
        rear_ridge_above_desk_mm=c_(57.5, "highest line of the sheet, 7.9 mm from the rear"),
        cheek_ridge_above_desk_mm=c_(58.05, "highest line of the end cheeks"),
        front_edge_above_desk_mm=c_(35.25, "front edge of the top"),
        front_face_foot_mm=c_(17.03, "lower edge of the front face above the desk"),
        panel_lean_deg=c_(4.0, "lean of the panel toward the player", 0.05),
    ),
    feet=dict(count=5, size_mm=[20.0, 20.0], centres_mm=[list(q) for q in FEET]),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1b1a1c",
        top_color="#1c1b1d",
        legend_color="#e2e2e4",
        top_roughness=0.42,
        top_metalness=0.3,
        profile_yz=[
            [0, 53.1],
            [1.27, 54.81],
            [7.03, 57.29],
            [7.89, 57.5],
            [230.46, 41.94],
            [230.89, 41.8],
            [245.91, 37.15],
            [247.38, 35.25],
            [247.05, 19.8],
            [217.9, 5.5],
            [214.5, 4.0],
            [1.9, 4.0],
            [0, 7.05],
        ],
        cheeks=dict(w=6.0, color="#272628"),
    ),
)
PLN = lambda name, x0, x1, s0, s1, h, src, what, tol=0.1: P.plane(
    name, W_(x0, s0, h), 4.0, (round(x1 - x0, 2), round(s1 - s0, 2)), src, what, tol=tol
)

# ---------------------------------------------------------------- 4. PIECES OF THE CASE
BLACK, SHEET, PLASTIC = "#1c1b1d", "satin black with fine brushing from left to right, soft long highlights", "#272628"
T_SHEET = c_(1.0, "outer and inner line of the sheet in the exploded view", 0.2)
CX = 218.25
CH = [
    [1.2, 8.15],
    [1.2, 52.0],
    [2.2, 54.0],
    [7.9, 56.35],
    [230.3, 40.8],
    [245.2, 36.2],
    [246.2, 35.0],
    [245.9, 20.6],
    [242.0, 18.4],
    [233.4, 18.3],
    [232.8, 17.3],
    [216.0, 8.3],
    [215.5, 8.15],
]
P.part(
    "chassis",
    "Chassis tray with boards and sockets (inside, not seen from outside)",
    "chassis",
    dict(
        w=c_(422.0, "between the side edges of the sheet", 1.0),
        d=c_(245.0, "rear strip to the front edge", 1.0),
        h=c_(48.2, "tray bottom to the panel at the rear", 1.0),
    ),
    look=dict(type="chassis"),
    dims=dict(
        wall=est(1.0, "bent steel sheet of this size; drawn as a double line", 0.3),
        pocket_w=est(420, "inside between the side flanges", 2.0),
        pocket_d=est(222, "inside, behind the rear strip to the front bend", 5.0),
        pocket_depth=est(20, "only to make the block hollow under the panel", 5.0),
        pocket_y0=est(8.0, "behind the rear strip", 2.0),
    ),
    profile=dict(
        side=CH,
        c="drw",
        src="CASE",
        tol=1.0,
        base="the desk",
        note="closed outline that fills the inside of the outer sheets; the real piece is a flat steel tray with pressed cones for the boards, a rear strip with the socket holes and two ears for the cheek screws",
    ),
    material="galvanised steel sheet (est, part number DNA = metal)",
    colour="#8d9092",
    finish="bare metal, never seen in the finished unit",
    detail=[
        "Flat tray with nine pressed cones and pads that carry the two boards, a rear strip with twelve round holes (eleven jacks and the INPUT LEVEL shaft), DC, power, LINK, MIDI and USB openings.",
        "The rear strip stands behind the rear wall of the control panel sheet; all jacks are held in it by M12 nuts, so no nut shows from outside.",
        "Two ears at each end with a dished hole take the screws of the end cheeks.",
    ],
    maker_part="DNA1461",
    refs=[
        ("CHAS", "the tray on its own, No. 9"),
        ("CASE", "the tray with boards and sockets between top and bottom"),
        ("CHASL", "parts list"),
    ],
    build=[
        "Use the closed outline as a dark filler block behind the openings.",
        "Or model the tray: flat sheet, rear strip about 28 mm high, two ears per side.",
        "Nothing of it is seen in the closed unit except darkness behind the sockets.",
    ],
    unknown=["sheet thickness", "exact heights of the cones"],
)
P.part(
    "top_cover",
    "Control panel sheet: the panel with the printed scales",
    "plate",
    dict(w=c_(424.5, "x 6.0 to 430.5"), d=D, h=T_SHEET),
    look=dict(type="plate"),
    dims=dict(
        lean_deg=c_(4.0, "lean of the flat part", 0.05),
        front_strip_deg=c_(17.2, "last 15 mm at the front", 0.3),
        rear_strip=c_(6.3, "strip between the rear edge and the first bend", 0.2),
        ridge_z=c_(57.5, "highest line, y 7.89"),
        rear_edge_r=c_(1.7, "rounded rear edge", 0.4),
    ),
    material="aluminium or steel sheet, 1 mm (est; bent in one piece with the rear wall and the front face)",
    colour=BLACK,
    finish=SHEET,
    detail=[
        "One bent sheet in reality: front lip, front face, front strip, 4 degree panel, rear strip, rear wall. Here it is three pieces (top cover, rear wall, front face) that touch without a gap.",
        "Light grey-white screen print straight on the black surface.",
        "Its two long sides run under the end cheeks, which stand 0.5 mm proud.",
    ],
    maker_part="DAH3089",
    refs=[
        ("TOP", "outline, openings, print"),
        ("CASE", "side line, edges, openings"),
        ("PANEL2", "the sheet on its own, No. 30, from below"),
        ("GTOP", "finish on a real unit"),
        ("BONF", "real unit from the front"),
    ],
    build=[
        "Sheet 424.5 x 247.4 mm bent along the side line of the top.",
        "Cut the openings: 16 pads, 10 mode and transport keys, 16 step keys, 4 bar keys, 4 lamps, screen, strip bay, USB slot, round buttons, 12 shafts.",
        "Fine horizontal brushing in the black surface (anisotropic highlight from left to right).",
    ],
    unknown=["metal and exact sheet thickness"],
)
RZ0, RZ1 = 7.05, 52.1
RCZ = round((RZ0 + RZ1) / 2, 3)
R2 = lambda x, z: [round(-(x - CX), 3), round(-(z - RCZ), 3)]
ringr = lambda x, z, r: [R2(x + r * math.cos(2 * math.pi * k / 40), z + r * math.sin(2 * math.pi * k / 40)) for k in range(40)]
rectr = lambda x0, z0, x1, z1, r: [
    [round(p[0] + R2((x0 + x1) / 2, 0)[0], 3), round(p[1] + R2(0, (z0 + z1) / 2)[1], 3)] for p in rrect(0, 0, x1 - x0, z1 - z0, r)
]
JX = dict(
    in_r=240.40,
    in_l=221.30,
    out_8=181.48,
    out_7=162.59,
    out_6=143.35,
    out_5=124.46,
    out_4=105.57,
    out_3=86.68,
    out_2=67.31,
    out_1=48.42,
)
JZ = 23.64
USBO = [[267.85, 17.81], [278.55, 17.81], [278.55, 25.05], [275.85, 27.81], [270.55, 27.81], [267.85, 25.05]]
HOLES = [
    ringr(398.70, 23.61, 4.5),
    ringr(381.30, 22.61, 5.0),
    rectr(353.55, 16.25, 371.76, 31.2, 0.6),
    ringr(332.30, 27.12, 7.53),
    ringr(300.60, 27.12, 7.53),
    [R2(*q) for q in USBO],
    ringr(201.48, 23.50, 4.0),
    ringr(19.42, 23.70, 6.0),
    rectr(30.45, 36.56, 37.55, 39.66, 0.8),
] + [ringr(x, JZ, 6.09) for x in JX.values()]
P.part(
    "rear_wall",
    "Rear wall of the control panel sheet with the socket openings",
    "panel",
    dict(w=c_(424.5, "x 6.0 to 430.5"), hgt=c_(45.05, "z 7.05 to the rounded edge at 52.1", 0.2), h=T_SHEET),
    look=dict(type="panel"),
    dims=dict(
        lower_edge_z=c_(7.05, "lower edge above the desk"),
        corner_r=c_(1.0, "lower corners", 0.2),
        jack_hole_dia=r_(12.18, "ten jacks"),
        phones_hole_dia=r_(12.0, "PHONES"),
        dc_hole_dia=r_(9.0, "DC IN"),
        power_hole_dia=r_(10.0, "power button"),
        midi_hole_dia=r_(15.06, "both MIDI sockets"),
        link_hole=dict(
            x0=r_(353.55, "LINK opening"),
            x1=r_(371.76, "LINK opening"),
            z0=r_(16.25, "LINK opening"),
            z1=b_(31.2, "LINK opening", 0.3),
        ),
        usb_hole=dict(
            w=r_(10.70, "USB opening"), hgt=r_(10.0, "USB opening"), cut_corner=r_(2.7, "both upper corners cut at 45 degrees")
        ),
        lock_hole=dict(w=r_(7.10, "lock slot"), hgt=r_(3.10, "lock slot"), corner_r=r_(0.8, "lock slot")),
        level_shaft_hole_dia=est(8.0, "hidden behind the INPUT LEVEL knob; the shaft is 6 mm", 3.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=fillet([R2(6.0, RZ1), R2(430.5, RZ1), R2(430.5, RZ0), R2(6.0, RZ0)], [0, 0, 1.0, 1.0]),
                holes=HOLES,
                h=1.0,
                at=[0, 0, -1.0],
            )
        ],
        c="drw",
        src="REARD+CASE",
        tol=0.12,
        base="outer face of the wall (the sheet lies behind it)",
    ),
    material="same sheet as the panel",
    colour=BLACK,
    finish=SHEET,
    maker_part="DAH3089",
    detail=[
        "All print of the rear stands on this wall: light frames with a light title band and dark titles.",
        "The rear strip of the chassis with the sockets lies directly behind it.",
    ],
    refs=[
        ("REARD", "outline, openings, print"),
        ("REAR", "maker render"),
        ("RREAR", "real unit, straight"),
        ("CASE", "the wall at an angle"),
        ("BONR", "real unit, right half"),
        ("BONR2", "real unit, left half"),
    ],
    build=[
        "Sheet 1 mm, bent down from the panel over a rounded edge.",
        "Cut the 19 openings.",
        "Print frames, title bands and words.",
    ],
    unknown=[],
)
LIP = [
    [247.38, 34.3],
    [247.05, 19.80],
    [242.36, 17.19],
    [233.98, 17.03],
    [233.98, 18.03],
    [242.10, 18.20],
    [246.04, 20.40],
    [246.36, 34.3],
]
ly, lz = 240.7, 17.03
P.part(
    "front_face",
    "Front face and lower lip of the control panel sheet",
    "panel",
    dict(
        w=c_(424.5, "x 6.0 to 430.5"), d=c_(13.4, "lip and face from above", 0.2), h=c_(17.27, "z 17.03 to the front edge", 0.3)
    ),
    look=dict(type="panel"),
    dims=dict(
        face_y=c_(247.05, "front face in plan at its lower edge"),
        face_z0=c_(19.80, "lower edge of the face"),
        face_z1=c_(35.25, "upper edge under the front strip"),
        lip_len=c_(8.4, "flat lip turned back under"),
        chamfer=c_(5.4, "slanted run between face and lip", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[round(y - ly, 2), round(z - lz, 2)] for y, z in LIP], d=424.5, turn=90)],
        c="drw",
        src="CASE",
        tol=0.15,
        base="lower face of the lip, 17.03 mm above the desk",
    ),
    material="same sheet as the panel",
    colour=BLACK,
    finish=SHEET,
    maker_part="DAH3089",
    detail=[
        "Plain face without print or openings.",
        "The lip runs back over the front tip of the bottom cover; three flat screws hold it from inside the joint.",
    ],
    refs=[
        ("CASE", "front edge and lip in the side view"),
        ("MLEFT", "front face of a real unit"),
        ("LEFTL", "real unit from table height"),
        ("BONF", "front of a real unit"),
    ],
    build=["Bend the sheet down 15 mm, then back under in a slanted run and a flat lip."],
    unknown=[],
)

# bottom cover
BY0, BZ0 = 119.95, 1.0
BOT = [
    [1.9, 4.0],
    [214.5, 4.0],
    [217.9, 5.5],
    [238.0, 16.0],
    [237.2, 16.9],
    [233.3, 16.9],
    [216.6, 8.1],
    [3.4, 8.1],
    [3.4, 6.2],
    [1.9, 6.2],
]
WELLS_L = [
    (422.4, 23.8),
    (422.4, 118.7),
    (422.4, 194.5),
    (14.1, 43.8),
    (14.1, 118.8),
    (14.1, 194.6),
    (253.1, 23.9),
    (272.3, 192.2),
    (111.9, 193.3),
]
WELLS_S = [(333.8, 23.3), (128.2, 23.3), (307.7, 118.9), (128.5, 118.9), (338.8, 192.5), (178.9, 192.6)]
bx = lambda x, y: [round(x - CX, 3), round(y - BY0, 3)]
RIBS = [(x, y0, y1) for x in (11.0, 16.0, 420.5, 425.5) for y0, y1 in ((55.0, 112.7), (124.9, 154.5))] + [
    (21.0, 55.0, 154.5),
    (415.5, 55.0, 154.5),
]
P.part(
    "bottom_cover",
    "Bottom cover with five foot bosses, vent ribs and 15 sunk screw holes",
    "panel",
    dict(
        w=c_(422.3, "x 7.1 to 429.4"),
        d=c_(236.1, "y 1.9 to 238.0"),
        h=c_(15.9, "face of the foot bosses, z 1.0, to the front tip under the lip, z 16.9", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(
        flat_z=c_(4.0, "flat underside above the desk"),
        front_slope_deg=c_(27.6, "slope from the flat underside up to the front tip", 0.3),
        front_tip=[c_(238.0, "front tip, y"), c_(16.0, "front tip, z")],
        rear_edge_z=c_(6.2, "upper end of the visible rear edge", 0.2),
        wall=est(
            2.5,
            "moulded cover of this size with ribs inside; the block here is 4 mm thick so that the screw holes have a floor",
            0.7,
        ),
        boss_dia=c_(29.0, "foot of the round boss"),
        boss_face_dia=c_(23.9, "face round the foot disc"),
        boss_h=c_(3.0, "boss below the flat underside"),
        centre_boss_h=c_(2.5, "middle boss, 0.5 mm lower than the four others"),
        rib_dia=c_(2.0, "half-round ribs, 1 mm below the underside"),
        well_dia=u_(8.9, "round screw hole", 0.4),
        well_depth=est(3.0, "the heads lie below the face in the close-up", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[round(y - BY0, 2), round(z - BZ0, 2)] for y, z in BOT], d=422.3, turn=90)]
        + [
            dict(rz=[[0, 0], [11.95, 0], [11.95, 0.44], [14.5, 3.0], [14.5, 3.2], [0, 3.2]], at=bx(x, y) + [0])
            for x, y in FEET[:4]
        ]
        + [dict(rz=[[0, 0.5], [11.95, 0.5], [11.95, 0.94], [14.5, 3.0], [14.5, 3.2], [0, 3.2]], at=bx(*FEET[4]) + [0])]
        + [dict(cyl=[2.0, round(y1 - y0, 2)], at=bx(x, y0) + [3.0], axis=[0, 1, 0]) for x, y0, y1 in RIBS]
        + [dict(cyl=[8.9, 4.0], at=bx(x, y) + [2.0], cut=True) for x, y in WELLS_L + WELLS_S],
        c="drw",
        src="CASE+BELOW",
        tol=0.3,
        base="face of the four outer bosses, 1.0 mm above the desk",
    ),
    material="moulded plastic, ribbed inside (exploded view)",
    colour="#1d1d1f",
    finish="fine matt grain",
    detail=[
        "Six half-round ribs in two groups of three run from rear to front near the left and right side; the two outer ones of each group stop short of the middle screw.",
        "15 screws in sunk round holes: nine 10 mm long, six 6 mm long.",
        "Grey print in one darker field: maker logo (leave blank), type words, approval marks, maker's address; a white sticker with bar code and serial number.",
    ],
    printed=dict(
        where="underside, x and y as seen from above",
        colour="#b7babd",
        zones=[
            dict(what="darker smooth field that carries all print", x=[242.5, 378.8], y=[35.4, 104.7]),
            dict(what="maker logo, leave blank", x=[313.8, 374.3], y=[39.0, 49.0]),
            dict(
                what="PROFESSIONAL SAMPLER / SAMPLEUR PROFESSIONEL, MODEL / MODELE TSP-16",
                x=[318.5, 374.0],
                y=[50.5, 56.8],
                letters_mm=2.0,
            ),
            dict(what="12 V DC sign 2 A", x=[350.0, 374.0], y=[59.0, 61.3], letters_mm=2.0),
            dict(what="MADE IN MALAYSIA / FABRIQUE EN MALAISIE", x=[340.0, 374.0], y=[63.5, 69.0], letters_mm=2.0),
            dict(
                what="DESIGNED BY PIONEER DJ IN JAPAN / CONCU PAR PIONEER DJ AU JAPON",
                x=[335.0, 374.0],
                y=[71.7, 77.0],
                letters_mm=2.0,
            ),
            dict(what="approval marks (bin, CE, RCM, FCC, EAC)", x=[312.5, 332.0], y=[61.0, 88.0]),
            dict(what="white sticker with bar code and serial number", x=[323.2, 374.3], y=[80.0, 100.5]),
            dict(
                what="maker's addresses and radio notes with thin lines at y 57.8, 76.5, 81.8 and 100.2",
                x=[246.0, 305.0],
                y=[39.0, 102.0],
            ),
        ],
    ),
    maker_part="DAH3095",
    refs=[
        ("BELOW", "whole underside: screws, ribs, feet, print"),
        ("BELOW2", "underside of a second unit"),
        ("CASE", "the cover on its own from inside, No. 13"),
        ("BELOW3", "print and a sunk screw from close up"),
        ("REARD", "rear edge, ribs and bosses seen from behind"),
    ],
    build=[
        "Flat cover, front part sloping up 27.6 degrees to the tip under the lip of the sheet.",
        "Five round bosses with cone sides.",
        "Six half-round ribs, 15 round screw holes with a flat floor.",
        "Print and sticker on the underside.",
    ],
    unknown=["wall thickness", "exact depth of the screw holes", "length of single print lines at their left end"],
)
P.part(
    "foot",
    "Round foot disc with a hole",
    "foot",
    dict(dia=c_(20.0, "disc"), h=c_(1.0, "disc below its boss")),
    look=dict(type="foot"),
    dims=dict(hole_dia=c_(6.0, "hole in the middle")),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[3.0, 0], [9.75, 0], [10.0, 0.25], [10.0, 1.0], [3.0, 1.0], [3.0, 0]])],
        c="drw",
        src="CASE",
        tol=0.1,
        base="its lower face",
    ),
    material="black rubber or foam disc, self-adhesive (listed as cushion)",
    colour="#111112",
    finish="matt",
    maker_part="DEC3177",
    refs=[("CASE", "five discs, No. 4"), ("BELOW", "all five in place"), ("BELOW2", "second unit")],
    build=["Flat ring 20 x 6 x 1 mm on the face of each boss."],
    unknown=["rubber or foam"],
)

# end cheeks
CKO = [
    [246.72, 37.44],
    [246.0, 37.76],
    [230.96, 42.32],
    [230.42, 42.44],
    [7.87, 58.05],
    [6.68, 57.89],
    [0.92, 55.42],
    [0.35, 55.07],
    [-0.21, 54.54],
    [-0.48, 53.83],
    [-0.63, 53.14],
    [-0.53, 10.02],
    [-0.45, 6.0],
    [2.0, 3.5],
    [215.4, 3.5],
    [228.24, 9.72],
    [246.48, 18.68],
    [247.05, 19.03],
    [247.41, 19.49],
    [247.65, 20.03],
    [247.45, 36.6],
]
ym, cz0 = round((247.65 - 0.63) / 2, 3), 3.5
own = [[round(y - ym, 3), round(z - cz0, 3)] for y, z in CKO]
low = [[round((y - ym) * (1 - 0.6 / 248.28), 3), round(z - cz0 - (0.3 if z > 30 else 0), 3)] for y, z in CKO]
EDGE = dict(pts=[[-3.0, 10.0 - cz0], [1.5, 0.0], [3.1, 0.0], [3.1, 60], [-3.0, 60]], d=400)
CHD = 4.0
CKS = [(38.2, 23.8), (202.1, 23.85)]
P.part(
    "cheek",
    "End cheek",
    "panel",
    dict(w=c_(6.0, "thickness"), d=c_(248.28, "y -0.63 to 247.65"), h=c_(54.55, "z 3.5 to 58.05")),
    look=dict(type="panel"),
    dims=dict(
        top_above_sheet=c_(0.5, "stands proud of the sheet all round"),
        chamfer=dict(
            from_z=c_(10.0, "upper line of the chamfer on the outer face"),
            inward=c_(4.5, "chamfer, at the bottom"),
            to_z=c_(3.5, "bottom edge"),
        ),
        edge_r=c_(0.3, "rounded outer edges", 0.15),
        screw_hole_rim_dia=c_(8.24, "chamfer round the hole"),
        screw_hole_dia=c_(7.0, "sunk hole below the rim"),
        screw_hole_depth=c_(CHD, "seat of the screw", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=own, d=5.7, turn=90, at=[0.15, 0, 0], within=EDGE),
            dict(pts=low, d=0.31, turn=90, at=[-2.845, 0, 0], within=EDGE),
        ]
        + [
            dict(
                rz=[[0, 0], [4.12, 0], [3.5, 0.5], [3.3, CHD], [0, CHD]],
                at=[-3.01, round(y - ym, 3), round(z - cz0, 3)],
                axis=[1, 0, 0],
                cut=True,
            )
            for y, z in CKS
        ],
        c="drw",
        src="CASE",
        tol=0.12,
        base="lowest edge of the cheek, 3.5 mm above the desk",
        outline_yz=[[round(y, 2), round(z - cz0, 2)] for y, z in CKO],
        note="left cheek; the right one is its mirror image. outline_yz: y in plan from the outer face of the rear wall, height from the lowest edge of the cheek",
    ),
    material="moulded plastic, ribbed inside (exploded view)",
    colour=PLASTIC,
    finish="fine matt grain, a shade greyer and softer than the brushed sheet",
    detail=[
        "Outer lower edge chamfered along the whole length: from z 10.0 on the outer face to 4.5 mm further in at the bottom.",
        "Two sunk screw holes with one black screw each.",
        "Light grey maker lettering is printed on the outer face of both cheeks: leave the zone blank.",
    ],
    maker_part="DNK6642 (left), DNK6641 (right)",
    refs=[
        ("CASE", "both cheeks on their own, No. 14 and 15, one from inside"),
        ("LEFTL", "left end of a real unit"),
        ("END1", "real unit"),
        ("END2", "real unit, other end"),
        ("MRIGHT", "maker photo from the right"),
    ],
    build=[
        "Pull the outline 6 mm thick, outer edges rounded by 0.3 mm.",
        "Cut the lower outer chamfer.",
        "Bore the two sunk holes with their rims.",
        "Mirror it for the other side.",
    ],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "cushion_top",
    "Cushion strip between cheek and panel sheet (hidden)",
    "strip",
    dict(w=est(0.4, "thin strip, its thickness is not stated", 0.3), d=c_(238.3, "length"), h=c_(10.6, "height")),
    look=dict(type="other"),
    profile=dict(kind="solids", solids=[dict(box=[0.4, 238.3, 10.6])], c="drw", src="CASE", tol=0.3, base="its lower edge"),
    material="thin foam or felt strip, self-adhesive (est)",
    colour="#0c0c0d",
    finish="matt",
    maker_part="DEC3724",
    refs=[("CASE", "No. 2, one at each end"), ("CASEL", "Cushion DEC3724")],
    build=["Flat strip in the joint between end cheek and sheet; it is not seen when the unit is closed."],
    unknown=["thickness", "exact place in the joint"],
)
P.part(
    "cushion_low",
    "Cushion strip between cheek and bottom cover (hidden)",
    "strip",
    dict(w=est(0.4, "thin strip, its thickness is not stated", 0.3), d=c_(213.9, "length"), h=c_(8.8, "height")),
    look=dict(type="other"),
    profile=dict(kind="solids", solids=[dict(box=[0.4, 213.9, 8.8])], c="drw", src="CASE", tol=0.3, base="its lower edge"),
    material="thin foam or felt strip, self-adhesive (est)",
    colour="#0c0c0d",
    finish="matt",
    maker_part="DEC3725",
    refs=[("CASE", "No. 3, one at each end"), ("CASEL", "Cushion DEC3725")],
    build=["Flat strip in the joint between end cheek and bottom cover; it is not seen when the unit is closed."],
    unknown=["thickness", "exact place in the joint"],
)


# screws
def head(dia, h, slot, w):
    r = dia / 2
    return [
        dict(
            rz=[
                [0, 0],
                [r - 0.12, 0],
                [r, 0.2],
                [r, round(h * 0.55, 2)],
                [round(r * 0.88, 2), round(h * 0.8, 2)],
                [round(r * 0.6, 2), round(h * 0.95, 2)],
                [0, h],
            ]
        ),
        dict(box=[slot, w, 3], at=[0, 0, round(h * 0.4, 2)], cut=True),
        dict(box=[w, slot, 3], at=[0, 0, round(h * 0.4, 2)], cut=True),
    ]


BLK = dict(material="blackened steel", colour="#232325", finish="satin black, small glints on the edge of the head")
P.part(
    "screw_b8",
    "Black pan head screw 3 x 8 (rear wall, cable hook, end cheeks)",
    "screw",
    dict(dia=b_(6.2, "head"), h=est(2.0, "usual pan head of a 3 mm screw", 0.5)),
    look=dict(type="other"),
    dims=dict(
        cross_len=b_(3.7, "cross slot", 0.3), cross_w=b_(0.8, "cross slot", 0.2), length=pub(8, "CASEL", "BBZ30P080 = 3.0 x 8 mm")
    ),
    profile=dict(kind="solids", solids=head(6.2, 2.0, 3.7, 0.8), c="photo", src="REAR", tol=0.3, base="underside of the head"),
    maker_part="BBZ30P080FTB",
    refs=[
        ("REAR", "two on the wall, one in the hook"),
        ("SP_SCREW", "the screw on its own"),
        ("CASE", "No. 17"),
        ("BONR", "real unit"),
    ],
    build=["Turned head, cross recess."],
    **BLK,
)
P.part(
    "screw_b6",
    "Black screw 3 x 6 of the bottom cover",
    "screw",
    dict(dia=photo(5.7, "BELOW3", "head in its sunk hole", 0.5), h=est(2.0, "usual pan head of a 3 mm screw", 0.5)),
    look=dict(type="other"),
    dims=dict(
        cross_len=est(3.4, "as the screws of the rear", 0.5),
        cross_w=est(0.8, "as the screws of the rear", 0.2),
        length=pub(6, "CASEL", "BBZ30P060 = 3.0 x 6 mm"),
    ),
    profile=dict(kind="solids", solids=head(5.7, 2.0, 3.4, 0.8), c="photo", src="BELOW3", tol=0.5, base="underside of the head"),
    maker_part="BBZ30P060FTB",
    refs=[("BELOW", "six in the bottom cover"), ("BELOW3", "close up"), ("CASE", "No. 16")],
    build=["Turned head, cross recess."],
    **BLK,
)
P.part(
    "screw_p10",
    "Black screw 3 x 10 of the bottom cover",
    "screw",
    dict(dia=photo(5.7, "BELOW3", "head in its sunk hole", 0.5), h=est(2.0, "usual pan head of a 3 mm screw", 0.5)),
    look=dict(type="other"),
    dims=dict(
        cross_len=est(3.4, "as the screws of the rear", 0.5),
        cross_w=est(0.8, "as the screws of the rear", 0.2),
        length=pub(10, "CASEL", "BPZ30P100 = 3.0 x 10 mm"),
    ),
    profile=dict(kind="solids", solids=head(5.7, 2.0, 3.4, 0.8), c="photo", src="BELOW3", tol=0.5, base="underside of the head"),
    maker_part="BPZ30P100FTB",
    refs=[("BELOW", "nine in the bottom cover"), ("SP_SCREW10", "the screw on its own"), ("CASE", "No. 19")],
    build=["Turned head, cross recess."],
    **BLK,
)
P.part(
    "screw_midi",
    "Black screw with washer beside the MIDI sockets",
    "screw",
    dict(dia=b_(5.9, "head"), h=est(2.3, "pan head with a fixed washer", 0.6)),
    look=dict(type="other"),
    dims=dict(
        cross_len=b_(3.3, "cross slot", 0.3),
        cross_w=b_(0.8, "cross slot", 0.2),
        length=pub(10, "CASEL", "PMH30P100 = 3.0 x 10 mm"),
    ),
    profile=dict(kind="solids", solids=head(5.9, 2.3, 3.3, 0.8), c="photo", src="REAR", tol=0.4, base="the rear wall"),
    maker_part="PMH30P100FTB",
    refs=[("REAR", "four of them"), ("BONR", "real unit: washer under each head"), ("CASE", "No. 22")],
    build=["Turned head on a thin washer, cross recess."],
    **BLK,
)
P.part(
    "screw_usb",
    "Black screw M3 x 5 over the USB socket",
    "screw",
    dict(dia=b_(5.0, "head"), h=est(1.8, "small pan head", 0.5)),
    look=dict(type="other"),
    dims=dict(cross_len=b_(2.7, "cross slot", 0.3), cross_w=b_(0.7, "cross slot", 0.2), length=pub(5, "CASEL", "Screw (M3x5)")),
    profile=dict(kind="solids", solids=head(5.0, 1.8, 2.7, 0.7), c="photo", src="REAR", tol=0.4, base="the rear wall"),
    maker_part="DBA1340",
    refs=[("REAR", "over the USB socket"), ("BONR", "real unit"), ("CASE", "No. 21")],
    build=["Turned head, cross recess."],
    **BLK,
)
P.part(
    "screw_lip",
    "Flat black screw of the front lip (hidden in the joint)",
    "screw",
    dict(dia=photo(5.7, "SP_FLAT", "head against its thread", 0.6), h=photo(0.9, "SP_FLAT", "very flat head", 0.3)),
    look=dict(type="other"),
    dims=dict(length=photo(8.0, "SP_FLAT", "below the head", 1.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.85, 0], [2.85, 0.3], [2.3, 0.75], [0, 0.9]]),
            dict(box=[3.0, 0.8, 1.2], at=[0, 0, 0.35], cut=True),
            dict(box=[0.8, 3.0, 1.2], at=[0, 0, 0.35], cut=True),
        ],
        c="photo",
        src="SP_FLAT",
        tol=0.4,
        base="underside of the head",
    ),
    maker_part="DBA1290",
    refs=[("SP_FLAT", "the screw on its own"), ("CASE", "No. 20, three in the front lip")],
    build=["Very flat domed head with a cross slot."],
    **BLK,
)


# ---------------------------------------------------------------- 5. KNOBS. Heights count from the panel under the knob
def flutes(n, r0, z0, r1, z1, dia, depth, first=0.0):
    """n round flutes that lean with the side of the knob: r0 at height z0, r1 at z1"""
    t, rc, out = math.atan2(r0 - r1, z1 - z0), r0 - depth + dia / 2, []
    for k in range(n):
        a = math.radians(first + 360 * k / n)
        out.append(
            dict(
                cyl=[dia, round(z1 - z0 + 5, 2)],
                at=[round(rc * math.sin(a), 3), round(-rc * math.cos(a), 3), z0],
                axis=[round(-math.sin(t) * math.sin(a), 5), round(math.sin(t) * math.cos(a), 5), round(math.cos(t), 5)],
                cut=True,
            )
        )
    return out


WHITE = "#e2e2e4"
FRZ = [[0, 1.15], [7.15, 1.15], [6.39, 15.5], [5.43, 16.55], [2.5, 16.86], [0, 16.9]]
P.part(
    "knob_filter",
    "Metal knob with a white line (drive and filters)",
    "knob",
    dict(
        dia=c_(14.3, "at the foot"),
        h=c_(17.0, "top of the white line above the panel"),
        top_dia=c_(12.78, "where the bevel of the rim begins"),
    ),
    look=dict(type="knob", style="pointer", cap_color="#8b8b8e", body_color="#77777a"),
    dims=dict(
        gap_below=c_(1.15, "between panel and knob"),
        rim_dia=c_(10.86, "flat top inside the bevel"),
        bevel_from_h=c_(15.5, "bevel begins"),
        top_h=c_(16.9, "middle of the slightly domed top"),
        flutes=t_(12, "count", 0),
        flute_w=t_(2.7, "one flute", 0.3),
        flute_depth=t_(0.4, "deepest place of a flute", 0.15),
        pointer_w=t_(1.35, "white line"),
        opening_dia=est(9.0, "hole round the 6 mm shaft, hidden by the knob", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=FRZ)]
        + flutes(12, 7.15, 1.15, 6.39, 15.5, 4.0, 0.4, 15)
        + [
            dict(
                box=[1.35, 7.4, 15.9],
                at=[0, -3.3, 1.15],
                colour="#f2f2f4",
                within=dict(rz=[[0, 1.15], [7.19, 1.15], [6.43, 15.52], [5.45, 16.65], [2.5, 16.97], [0, 17.0]]),
            )
        ],
        rz=FRZ,
        c="drw",
        src="CASE+TOP",
        tol=0.12,
        base="the panel",
    ),
    material="metal shell, dark nickel or anodised aluminium (est) on a plastic core",
    colour="#77777a",
    finish="brushed metal: vertical grain in the flutes, spun top with two bright fans",
    detail=[
        "12 round flutes, one every 30 degrees, the white line stands between two of them.",
        "White line from just behind the middle of the top over the rim and down the side to the foot.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t_(300, "end marks of the scales at 210 and 150 degrees", 4)),
    mount="push fit on a 6 mm shaft",
    maker_part="DAA1256",
    refs=[
        ("TOP", "plan, line, flutes"),
        ("CASE", "the knob on its own, No. 5"),
        ("GFILT", "real unit"),
        ("SP_KNOB", "the knob on its own"),
        ("BONR2", "four of them from behind"),
    ],
    build=["Turn the outline.", "Cut 12 flutes that lean with the side.", "White line 1.35 mm wide over top and side."],
    unknown=["metal", "inside of the knob"],
)
MB = 0.9  # gap under the MAIN OUT knob
MRZ = [
    [0, MB],
    [8.0, MB],
    [8.0, MB + 1.17],
    [6.86, MB + 1.66],
    [6.77, MB + 2.1],
    [5.99, MB + 14.9],
    [5.45, MB + 15.35],
    [0, 16.3],
]
P.part(
    "knob_main",
    "Black knob with a skirt and a white line (MAIN OUT)",
    "knob",
    dict(dia=c_(16.0, "skirt"), h=c_(16.3, "top above the panel", 0.15), top_dia=c_(11.98, "upper end of the fluted body")),
    look=dict(type="knob", style="pointer", cap_color="#2b2b2d", body_color="#1d1d1f"),
    dims=dict(
        skirt_h=c_(1.17, "straight edge of the skirt"),
        body_foot_dia=c_(13.54, "body over the skirt"),
        flutes=t_(12, "count", 0),
        flute_depth=t_(0.55, "deepest place of a flute at the top edge", 0.2),
        pointer_w=t_(1.05, "white line"),
        gap_below=est(MB, "the own height of the knob is 15.4, its top stands 16.3 above the panel", 0.3),
        opening_dia=c_(11.96, "hole in the panel"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=MRZ)]
        + flutes(12, 6.77, MB + 2.1, 5.99, MB + 14.9, 3.2, 0.5, 15)
        + [
            dict(
                box=[1.05, 7.2, 14.5],
                at=[0, -3.35, MB + 1.9],
                colour="#f2f2f4",
                within=dict(rz=[[0, MB + 1.7], [6.84, MB + 1.7], [6.03, MB + 14.95], [5.47, MB + 15.45], [0, 16.4]]),
            )
        ],
        rz=MRZ,
        c="drw",
        src="CASE+TOP",
        tol=0.15,
        base="the panel",
    ),
    material="moulded plastic",
    colour="#1f1f21",
    finish="satin black, the top with a fine leather grain",
    detail=["12 flutes that run up to the top edge.", "White line from the middle of the top to the rim and down the side."],
    motion=dict(kind="rotate", axis="z", range_deg=t_(300, "end marks of the scale at 210 and 150 degrees", 4)),
    mount="push fit on a 6 mm shaft",
    maker_part="DAA1370",
    refs=[
        ("TOP", "plan, line, flutes"),
        ("CASE", "the knob on its own, No. 6"),
        ("BONR2", "real unit from behind"),
        ("GSTRIP", "real unit"),
    ],
    build=["Turn the outline with its skirt.", "Cut 12 flutes above the skirt.", "White line."],
    unknown=["inside of the knob"],
)
PB = 1.26
PRZ = [
    [0, PB],
    [8.04, PB],
    [8.04, PB + 0.68],
    [7.74, PB + 1.04],
    [5.48, PB + 1.81],
    [5.46, PB + 2.3],
    [4.81, PB + 8.8],
    [4.31, PB + 15.0],
    [3.75, PB + 15.44],
    [0, 16.7],
]
P.part(
    "knob_param",
    "Slim black knob with a skirt, no line (six parameter encoders)",
    "knob",
    dict(dia=c_(16.08, "skirt"), h=c_(16.7, "top above the panel"), top_dia=c_(8.62, "upper end of the fluted body")),
    look=dict(type="encoder", cap_color="#1b1b1d", body_color="#1b1b1d"),
    dims=dict(
        skirt_h=c_(0.68, "straight edge of the skirt"),
        body_foot_dia=c_(10.92, "body over the skirt"),
        body_mid_dia=c_(9.62, "body 8.8 mm above its own foot"),
        flat_top_dia=c_(7.5, "flat top"),
        gap_below=c_(PB, "own height 15.44 against the top 16.7 above the panel", 0.2),
        flutes=t_(12, "count", 0),
        flute_depth=photo(0.35, "MACRO", "deepest place of a flute", 0.2),
        opening_dia=est(9.0, "hole round the 6 mm shaft, hidden by the skirt", 2.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=PRZ)] + flutes(12, 5.46, PB + 2.3, 4.31, PB + 15.0, 2.5, 0.38, 15),
        rz=PRZ,
        c="drw",
        src="CASE",
        tol=0.12,
        base="the panel",
    ),
    material="moulded plastic with a soft satin skin",
    colour="#1b1b1d",
    finish="satin black",
    detail=["12 flutes on the slim body, plain skirt.", "No line: the knob turns without end, the screen shows the value."],
    motion=dict(kind="rotate", axis="z", endless=True),
    mount="push fit on a 6 mm shaft",
    maker_part="DAA1358",
    refs=[("CASE", "the knob on its own, No. 8"), ("MACRO", "maker close-up"), ("BONE", "real unit"), ("TOP", "plan")],
    build=["Turn the outline with its skirt.", "Cut 12 flutes above the skirt."],
    unknown=["inside of the knob"],
)
RB = 11.46 - 16.97
RRZ = [[0, RB + 3], [9.42, RB + 3], [9.05, RB + 15.44], [8.85, RB + 16.06], [7.5, 11.46], [0, 11.46]]
P.part(
    "knob_rotary",
    "Large rotary selector in a round dish, turn and press",
    "knob",
    dict(
        dia=c_(19.0, "at its foot below the panel"),
        h=c_(11.46, "top above the panel"),
        top_dia=c_(18.1, "where the rounded rim begins"),
    ),
    look=dict(type="encoder", cap_color="#232325", body_color="#1b1b1d"),
    dims=dict(
        own_height=c_(16.97, "whole knob; its foot sits 5.5 mm below the panel"),
        flat_top_dia=c_(15.0, "flat top"),
        flutes=t_(12, "count", 0),
        flute_depth=photo(0.45, "TOP+CASE", "deepest place of a flute", 0.25),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=RRZ)] + flutes(12, 9.42, RB + 3, 9.05, RB + 15.44, 4.2, 0.45, 15),
        c="drw",
        src="CASE",
        tol=0.12,
        base="the panel (the foot stands below it)",
    ),
    material="moulded plastic, top of spun metal look",
    colour="#1d1d1f",
    finish="satin black side; the top is spun in fine circles and shows two bright fans",
    detail=["12 flutes run up to the rounded rim."],
    motion=dict(kind="rotate and press", axis="z", endless=True, travel_mm=est(0.5, "encoder with a push switch", 0.4)),
    mount="push fit on a 6 mm shaft",
    maker_part="DAA1342",
    refs=[("CASE", "the knob on its own, No. 7"), ("TOP", "plan"), ("BONR", "real unit from behind"), ("USBC", "real unit")],
    build=["Turn the outline.", "Cut 12 flutes.", "Spun top (anisotropic circles)."],
    unknown=["inside of the knob"],
)
P.part(
    "dial_ring",
    "Dished ring round the rotary selector",
    "bezel",
    dict(dia=c_(27.7, "outside", 0.2), h=c_(0.1, "flush with the panel", 0.1)),
    look=dict(type="label"),
    dims=dict(
        opening_dia=c_(27.8, "opening in the sheet", 0.3),
        rim_inner_dia=c_(24.78, "inner edge of the flat rim"),
        dish_dia=c_(20.34, "lower end of the dish"),
        dish_depth=c_(1.2, "dish below the panel"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [10.17, -1.2],
                    [12.39, 0.0],
                    [12.6, 0.1],
                    [13.46, 0.1],
                    [13.85, 0.0],
                    [13.85, -3.0],
                    [10.17, -3.0],
                    [10.17, -1.2],
                ]
            ),
            dict(cyl=[20.6, 0.4], at=[0, 0, -3.0], colour="#050505"),
        ],
        c="drw",
        src="CASE",
        tol=0.15,
        base="the panel",
    ),
    material="moulded plastic (part of the inner frame)",
    colour="#161617",
    finish="satin black",
    maker_part="DEA1060",
    refs=[("CASE", "ring and dish"), ("TOP", "plan"), ("BONR", "real unit"), ("USBC", "real unit")],
    build=["Ring with a flat rim, then a cone 1.2 mm down to the knob."],
    unknown=[],
)
P.part(
    "knob_level",
    "Black knob with a white line on the rear (INPUT LEVEL)",
    "knob",
    dict(
        dia=r_(13.18, "over the ridges"), h=photo(7.4, "CASE+TOP", "service drawing 7.0, straight top render 7.7 at the rim", 0.5)
    ),
    look=dict(type="knob", style="pointer", cap_color="#202022", body_color="#1c1c1e"),
    dims=dict(
        flute_dia=r_(12.64, "across the bottoms of the flutes"),
        flutes=r_(12, "count", 0),
        pointer_w=b_(1.35, "white line"),
        pointer_r=b_(7.0, "outer end of the white line from the middle of the knob"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0.3], [6.59, 0.3], [6.45, 6.6], [5.9, 7.2], [3.0, 7.55], [0, 7.7]])]
        + flutes(12, 6.59, 0.3, 6.45, 6.6, 3.0, 0.27, 0)
        + [
            dict(
                box=[1.35, 7.3, 7.6],
                at=[0, -3.35, 0.3],
                colour="#f2f2f4",
                within=dict(rz=[[0, 0.3], [7.0, 0.3], [6.85, 6.7], [6.0, 7.35], [3.0, 7.7], [0, 7.85]]),
            )
        ],
        c="drw",
        src="REARD+REAR+TOP",
        tol=0.3,
        base="the rear wall",
    ),
    material="moulded plastic, top with fine spun circles",
    colour="#1c1c1e",
    finish="satin black",
    detail=["White line from the middle of the face to the rim and down the side, standing 0.4 mm proud of the ridges."],
    motion=dict(kind="rotate", axis="out of the wall", range_deg=b_(300, "MIN and MAX ticks", 10)),
    maker_part="DAA1369",
    refs=[
        ("REARD", "plan"),
        ("REAR", "plan, line"),
        ("SP_LEVEL", "the knob on its own"),
        ("CASE", "No. 9"),
        ("BONR2", "real unit"),
    ],
    build=["Turn the outline.", "Cut 12 shallow flutes.", "White line."],
    unknown=["exact height (7.0 or 7.7)"],
)
P.part(
    "shaft",
    "Shaft of a pot or encoder in its panel hole (hidden by the knob)",
    "other",
    dict(dia=c_(6.0, "shaft", 0.3), h=c_(12.0, "bare shaft above the panel", 1.5)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[6.0, 12.0], at=[0, 0, -2.0]), dict(cyl=[9.0, 0.4], at=[0, 0, -3.0], colour="#050505")],
        c="drw",
        src="CASE",
        tol=0.5,
        base="the panel",
    ),
    material="metal shaft with a flat (exploded view)",
    colour="#8a8a8c",
    finish="bare metal, in the shadow of the knob",
    refs=[("CASE", "bare shafts under the lifted knobs"), ("CHAS", "the shaft of MAIN OUT on its board")],
    build=["Post dia 6 in the hole, hidden by the knob but for the thin gap."],
    unknown=["exact length"],
)

# ---------------------------------------------------------------- 6. PADS AND KEYS
FROST = "#a9b0aa"
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(w=c_(30.2, "body"), d=c_(23.7, "body"), h=c_(1.98, "top above the panel")),
    look=dict(type="performance_pad", unlit="#e4e8ea", cap_color="#e4e8ea", photo_color="#e4e8ea"),
    dims=dict(
        opening_w=c_(31.37, "opening in the sheet"),
        opening_d=c_(24.86, "opening in the sheet"),
        opening_corner_r=c_(1.9, "opening"),
        side_h=c_(1.64, "straight side"),
        top_w=c_(29.1, "flat top"),
        top_d=c_(22.6, "flat top"),
        pitch_x=c_(38.0, "from pad to pad"),
        pitch_s=c_(31.0, "from row to row, measured on the panel"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, -2.5], [0, 1.45], [0.08, 1.64], [0.3, 1.86], [0.55, 1.98]], w=30.2, d=23.7, r=1.5)],
        c="drw",
        src="CASE",
        tol=0.1,
        base="the panel",
    ),
    material="translucent silicone rubber, two sheets of eight pads",
    colour="#e4e8ea",
    finish="matt, milky white when unlit; lit from below in any colour, brightest in the middle",
    light=dict(colour="#e4e8ea", where="whole pad, RGB"),
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.8, "rubber pad on a sensor sheet", 0.5), note="senses how hard it is hit"
    ),
    detail=[
        "Rounded upper edge, flat top.",
        "In the maker's render each pad shows another colour; the unit lights them in the colour of the track.",
    ],
    maker_part="DEB2037",
    refs=[
        ("CASE", "16 pads, exact view"),
        ("TOP", "plan, lit"),
        ("GTOP", "real unit, unlit"),
        ("PANEL2", "the two rubber sheets, No. 24"),
        ("BONF", "real unit"),
    ],
    build=["Rounded box 30.2 x 23.7 with a soft upper edge.", "Milky translucent rubber with an even glow from below."],
    unknown=["travel"],
)
KTOP = 1.44


def keycap(w, d, ww, wd, wy=0.0, colour=FROST, glow=0.0, sign=()):
    """frosted cap with a bevelled rim and a black window on top"""
    return [
        dict(inset=[[0, -2.4], [0, 0.95], [0.49, KTOP]], w=w, d=d, r=0.7, colour=colour, glow=glow),
        dict(inset=[[0, 0], [0, 0.03]], w=ww, d=wd, r=0.35, at=[0, wy, KTOP], colour="#0a0a0b"),
    ] + list(sign)


SGN = KTOP + 0.03
KH = c_(1.47, "top above the panel; the frosted rim ends at 1.44, the black window lies on it")
KBUILD = [
    "Frosted cap with a 0.5 mm bevel.",
    "Black window on top with a clear sign that lets the light through.",
    "Rim and sign glow when lit.",
]
KEYW = dict(
    material="frosted translucent plastic cap, black window print on top",
    mount="caps on one moulded strip, tact switches and LEDs on the board below",
)
KP = lambda src="CASE": dict(c="drw", src=src, tol=0.1, base="the panel")
P.part(
    "key_mode",
    "Pad mode key: TRACK, MUTE, SLICE, SCALE",
    "button",
    dict(w=c_(30.0, "cap"), d=c_(8.07, "cap"), h=KH),
    look=dict(type="button", style="framed", light="#ffffff", cap_color="#0a0a0b"),
    dims=dict(
        opening_w=c_(31.53, "opening in the sheet"),
        opening_d=c_(9.47, "opening in the sheet"),
        opening_corner_r=c_(1.2, "opening", 0.3),
        side_h=c_(0.95, "straight side"),
        bevel=c_(0.49, "bevel"),
        window_w=t_(28.21, "black window"),
        window_d=t_(6.30, "black window"),
    ),
    profile=dict(kind="solids", solids=keycap(30.0, 8.07, 28.21, 6.30, 0.02, "#e4e6e6", 0.35), **KP()),
    colour=FROST,
    finish="unlit: grey-green frosted rim, dark grey letters on black; lit: white rim and letters",
    light=dict(colour="#ffffff", where="rim and letters, white when chosen"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    maker_part="DAC3197",
    refs=[
        ("CASE", "four keys, exact view"),
        ("TOP", "plan, words, lit"),
        ("GTOP", "real unit, unlit"),
        ("PANEL2", "the strip of four caps, No. 19 to 22"),
    ],
    build=KBUILD,
    unknown=["which of DAC3197, 3198, 3202, 3203 it is, read from its place in the exploded view"],
    **KEYW,
)


def tkey(id, name, sign, colour, light, note, part, words, w=19.6):
    dark = id == "key_shift"
    sol = (
        [
            dict(inset=[[0, -2.4], [0, 0.95], [0.49, KTOP]], w=w, d=8.11, r=0.7, colour="#1a1a1c"),
            dict(inset=[[0, 0], [0, 0.03]], w=16.0, d=4.68, r=0.2, at=[0, 0.03, KTOP], colour="#b9babd"),
        ]
        if dark
        else keycap(w, 8.11, 17.91, 6.30, 0.02, colour, 0.35, sign)
    )
    P.part(
        id,
        name,
        "button",
        dict(w=c_(w, "cap", 0.25), d=c_(8.11, "cap"), h=KH),
        look=dict(type="button", style="framed", light=None if dark else light, cap_color="#b9babd" if dark else "#0a0a0b"),
        dims=dict(
            opening_w=c_(20.91, "opening in the sheet"),
            opening_d=c_(9.47, "opening in the sheet"),
            opening_corner_r=c_(1.2, "opening", 0.3),
            side_h=c_(0.95, "straight side"),
            bevel=c_(0.49, "bevel"),
            window_w=t_(16.0 if dark else 17.91, "light field" if dark else "black window"),
            window_d=t_(4.68 if dark else 6.30, "light field" if dark else "black window"),
        ),
        profile=dict(kind="solids", solids=sol, **KP()),
        colour="#1a1a1c" if dark else FROST,
        finish=note,
        light=None if dark else dict(colour=light, where="rim and sign"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
        maker_part=part,
        refs=[
            ("CASE", "exact view"),
            ("TOP", "plan, sign, lit"),
            ("MACRO" if dark else "GTOP", "maker close-up" if dark else "real unit, unlit"),
            ("PANEL2", "caps from below"),
        ],
        build=["Black cap with a pale grey field and dark letters; it does not light up."] if dark else KBUILD,
        unknown=["place of its part number in the list, read from the exploded view"],
        **(dict(KEYW, material="black plastic cap, pale grey print on top") if dark else KEYW),
    )


tkey("key_shift", "SHIFT key", (), None, None, "satin black cap, pale grey field with dark letters, no light", "DAC3198", "SHIFT")
tkey(
    "key_rec",
    "Record key",
    [dict(cyl=[3.62, 0.02], at=[-0.07, 0.1, SGN], colour="#ff0b5f", glow=0.9)],
    "#f9274b",
    "#ff1b45",
    "red rim and dot when recording; unlit grey-green",
    "DAC3202",
    "REC",
)
tkey(
    "key_stop",
    "Stop key",
    [dict(box=[3.1, 3.1, 0.02], at=[0.03, 0.1, SGN], colour="#fdfdfd", glow=0.9)],
    "#e4e6e6",
    "#ffffff",
    "white rim and square when lit; unlit grey-green",
    "DAC3202",
    "STOP",
)
tkey(
    "key_play",
    "Play / pause key",
    [dict(xy=[[-1.56, -1.8], [3.06, 0.07], [-1.56, 1.95]], h=0.02, at=[0, 0, SGN], colour="#4dfe51", glow=0.9)],
    "#3ff343",
    "#35f03c",
    "green rim and triangle while playing; unlit grey-green",
    "DAC3202",
    "PLAY",
)
tkey("key_scene", "SCENE key", (), "#e4e6e6", "#ffffff", "white rim and letters when lit; unlit grey-green", "DAC3203", "SCENE")
tkey(
    "key_pattern",
    "PATTERN key",
    (),
    "#e4e6e6",
    "#ffffff",
    "white rim and letters when lit; unlit grey-green",
    "DAC3203",
    "PATTERN",
)
# step keys
arch = lambda half, end, mid, n=10: [
    [round(-half + 2 * half * k / n, 3), round(mid - (mid - end) * ((-half + 2 * half * k / n) / half) ** 2, 3)]
    for k in range(n + 1)
]
SK_TOP = [[-11.95, -2.2], [-11.95, 1.48]] + arch(11.4, 1.86, 2.37) + [[11.95, 1.48], [11.95, -2.2]]
SK_WALL = [[-6.65, -2.2], [-6.65, 1.98], [-6.05, 2.4], [6.05, 2.4], [6.65, 1.98], [6.65, -2.2]]
P.part(
    "step_frame",
    "Black frame round a step key",
    "bezel",
    dict(w=c_(16.2, "outside"), d=c_(26.8, "outside"), h=c_(0.28, "top above the panel")),
    look=dict(type="label"),
    dims=dict(
        opening_w=c_(16.4, "opening in the sheet", 0.15),
        opening_d=c_(26.9, "opening in the sheet", 0.15),
        opening_corner_r=c_(1.1, "opening", 0.3),
        hole_w=c_(13.85, "opening for the key"),
        hole_d=c_(24.4, "opening for the key"),
        rim_w=c_(1.18, "left and right"),
        rim_d=c_(1.2, "rear and front"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.0], [0, 0.08], [0.2, 0.28]], w=16.2, d=26.8, r=1.0),
            dict(box=[13.85, 24.4, 6], r=0.5, at=[0, 0, -3], cut=True),
        ],
        **KP("CASE+PANEL2"),
    ),
    material="moulded plastic (part of the inner frame)",
    colour="#121213",
    finish="satin black",
    maker_part="DEA1060",
    refs=[
        ("CASE", "sixteen frames, exact view"),
        ("STEPS", "real unit from close up"),
        ("MACRO", "maker close-up"),
        ("TOP", "plan"),
    ],
    build=["Thin ring that stands 0.28 mm above the sheet, soft upper edge."],
    unknown=[],
)
P.part(
    "step_key",
    "Step key: clear arched cap over a white plate",
    "button",
    dict(w=c_(13.3, "cap"), d=c_(23.9, "cap"), h=c_(2.37, "middle of the arched top; 1.86 at both ends")),
    look=dict(type="button", style="plain", light="#ffffff", cap_color="#dfe3e4"),
    dims=dict(
        side_h_ends=c_(1.48, "straight side at the rear and front end"),
        side_h_middle=c_(2.0, "straight side in the middle"),
        top_w=c_(12.1, "top inside the bevel"),
        top_d=c_(22.8, "top inside the bevel"),
        arch_r=c_(141, "top arched from rear to front", 15),
        pitch=c_(20.1, "from key to key", 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(side=SK_TOP, w=13.3, within=dict(pts=SK_WALL, d=40), colour="#e9edee", alpha=0.45),
            dict(
                side=[[-11.3, -2.2], [-11.3, 1.1]] + arch(11.2, 1.2, 1.6) + [[11.3, 1.1], [11.3, -2.2]], w=11.9, colour="#dfe3e4"
            ),
        ],
        **KP(),
    ),
    material="clear plastic cap, milky white light plate inside, black rubber sheet DEB2033 below",
    colour="#dfe3e4",
    finish="glossy clear edges round a milky white field; lit in any colour",
    light=dict(colour="#ffffff", where="whole key, RGB: pattern steps, scenes, patterns"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber sheet under the caps", 0.5)),
    maker_part="DNK6624",
    detail=["The top is slightly arched from rear to front.", "A thin clear edge runs round the white field."],
    refs=[
        ("CASE", "sixteen keys, exact view"),
        ("STEPS", "real unit from close up"),
        ("MACRO", "maker close-up"),
        ("TOP", "plan, lit"),
        ("PANEL2", "caps No. 29 and their rubber sheet No. 23"),
    ],
    build=[
        "Clear cap 13.3 x 23.9 with a small bevel, top arched by 0.5 mm.",
        "White plate inside, 0.7 mm smaller on every side.",
        "Glow from below.",
    ],
    unknown=["thickness of the cap"],
)
BK_TOP = [[-8.4, -2.2], [-8.4, 1.31]] + arch(7.83, 1.68, 1.87) + [[8.4, 1.31], [8.4, -2.2]]
P.part(
    "bar_key",
    "Bar key: clear arched cap over a white plate",
    "button",
    dict(w=c_(10.75, "cap"), d=c_(16.8, "cap"), h=c_(1.87, "middle of the arched top; 1.68 at both ends")),
    look=dict(type="button", style="plain", light="#2f8cff", cap_color="#dfe3e4"),
    dims=dict(
        opening_w=c_(11.83, "opening in the sheet"),
        opening_d=c_(17.84, "opening in the sheet"),
        opening_corner_r=c_(0.8, "opening", 0.2),
        side_h_ends=c_(1.31, "straight side at the ends"),
        side_h_middle=c_(1.53, "straight side in the middle"),
        top_w=c_(9.6, "top inside the bevel"),
        top_d=c_(15.66, "top inside the bevel"),
        pitch=c_(15.6, "from key to key", 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=BK_TOP,
                w=10.75,
                within=dict(pts=[[-5.375, -2.2], [-5.375, 1.5], [-4.8, 1.9], [4.8, 1.9], [5.375, 1.5], [5.375, -2.2]], d=40),
                colour="#e9edee",
                alpha=0.45,
            ),
            dict(
                side=[[-7.75, -2.2], [-7.75, 0.9]] + arch(7.65, 1.05, 1.2) + [[7.75, 0.9], [7.75, -2.2]], w=9.35, colour="#dfe3e4"
            ),
        ],
        **KP(),
    ),
    material="clear plastic cap, milky white light plate inside, black rubber sheet DEB2039 below",
    colour="#dfe3e4",
    finish="as the step keys",
    light=dict(colour="#2f8cff", where="whole key, blue for the bar that is shown"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "rubber sheet under the caps", 0.5)),
    maker_part="DNK6609",
    refs=[
        ("CASE", "four keys, exact view"),
        ("TOP", "plan, lit"),
        ("GTOP", "real unit, unlit"),
        ("PANEL2", "caps No. 27 and their rubber sheet No. 25"),
    ],
    build=["As the step key, smaller and without a frame."],
    unknown=["thickness of the cap"],
)
P.part(
    "bar_lamp",
    "Playback bar indicator",
    "lens",
    dict(w=c_(10.96, "lens"), d=c_(2.30, "lens"), h=est(0.02, "its face lies below the sheet", 0.02)),
    look=dict(type="lamp", light="#3fe92f", photo_color="#50ee30"),
    dims=dict(
        opening_w=c_(11.1, "opening in the sheet"),
        opening_d=c_(2.6, "opening in the sheet"),
        opening_corner_r=c_(0.6, "opening", 0.3),
        below_panel=c_(0.46, "face of the lens below the sheet"),
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[10.96, 2.30, 1.5], r=0.5, at=[0, 0, -1.96], colour="#48ea2f", glow=0.8)], **KP()
    ),
    material="clear plastic light guide",
    colour="#48ea2f",
    finish="unlit pale grey",
    light=dict(colour="#3fe92f", where="green: the bar that plays"),
    maker_part="DNK6308",
    refs=[("CASE", "four lenses, exact view"), ("TOP", "plan, lit"), ("PANEL2", "light guide No. 26"), ("GTOP", "real unit")],
    build=["Lens let into its slot, 0.46 mm below the sheet."],
    unknown=[],
)
P.part(
    "over_lamp",
    "OVER indicator",
    "lens",
    dict(w=c_(5.76, "lens"), d=c_(2.29, "lens"), h=est(0.02, "its face lies below the sheet", 0.02)),
    look=dict(type="lamp", light="#ffc92a", photo_color="#ffd83c"),
    dims=dict(
        opening_w=c_(5.91, "opening in the sheet"),
        opening_d=c_(2.39, "opening in the sheet"),
        opening_corner_r=c_(0.4, "opening", 0.2),
        below_panel=c_(0.5, "face of the lens below the sheet"),
    ),
    profile=dict(kind="solids", solids=[dict(box=[5.76, 2.29, 1.5], r=0.3, at=[0, 0, -2.0], colour="#ffd83c", glow=0.8)], **KP()),
    material="clear plastic light guide",
    colour="#ffd83c",
    finish="unlit pale grey",
    light=dict(colour="#ffc92a", where="amber: the drive clips"),
    refs=[("CASE", "exact view"), ("TOP", "plan, lit"), ("GFILT", "real unit, unlit")],
    build=["Small lens let into its slot, 0.5 mm below the sheet."],
    unknown=[],
)
P.part(
    "key_back",
    "BACK button",
    "button",
    dict(w=c_(11.02, "cap"), d=c_(6.81, "cap"), h=c_(1.55, "top of the raised bar")),
    look=dict(type="button", style="plain", cap_color="#1d1d1f"),
    dims=dict(
        opening_w=c_(13.23, "opening with round ends"),
        opening_d=c_(8.17, "opening with round ends"),
        opening_corner_r=c_(4.08, "round ends"),
        side_h=c_(0.5, "straight side"),
        top_h=c_(1.08, "rounded top"),
        bar_w=c_(5.0, "raised bar"),
        bar_d=c_(1.2, "raised bar"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.5], [0, 0.5], [0.25, 0.85], [0.8, 1.08]], w=11.02, d=6.81, r=3.4),
            dict(inset=[[0, 0], [0, 0.35], [0.12, 0.55]], w=5.0, d=1.2, r=0.6, at=[0, 0, 1.0]),
        ],
        **KP(),
    ),
    material="moulded plastic",
    colour="#1d1d1f",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    maker_part="DAC3017",
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("USBC", "real unit"), ("PANEL", "BACK and HOME on one strip, No. 24")],
    build=["Cap with round ends, soft edge, a raised bar in the middle.", "Dark gap of 1 mm all round."],
    unknown=[],
)
P.part(
    "key_home",
    "HOME button",
    "button",
    dict(dia=c_(7.02, "cap"), h=c_(1.1, "middle of the domed top", 0.15)),
    look=dict(type="button", style="round", cap_color="#1d1d1f"),
    dims=dict(opening_dia=c_(8.05, "opening"), side_h=c_(0.58, "straight side"), top_dia=c_(6.5, "at height 1.03")),
    profile=dict(
        kind="solids", solids=[dict(rz=[[0, -2.5], [3.51, -2.5], [3.51, 0.58], [3.25, 1.03], [1.8, 1.09], [0, 1.1]])], **KP()
    ),
    material="moulded plastic",
    colour="#1d1d1f",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    maker_part="DAC3017",
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("USBC", "real unit"), ("PANEL", "No. 24")],
    build=["Round cap with a soft edge and a slight dome."],
    unknown=[],
)
LED = lambda r, z: dict(cyl=[2 * r, 0.05], at=[0, 0, z], colour="#ff3337", glow=1.0)
P.part(
    "key_active",
    "Round ACTIVE button with a red lamp in the middle",
    "button",
    dict(dia=c_(7.96, "cap"), h=c_(0.97, "top above the panel")),
    look=dict(type="button", style="round", light="#ff3337", cap_color="#1a1a1c"),
    dims=dict(
        opening_dia=c_(9.18, "opening"),
        side_h=c_(0.45, "straight side"),
        top_dia=c_(7.38, "top edge"),
        lens_dia=c_(2.54, "red lamp"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -2.5], [3.98, -2.5], [3.98, 0.45], [3.69, 0.97], [2.6, 1.0], [1.27, 0.85], [0, 0.85]]),
            LED(1.27, 0.85),
        ],
        **KP(),
    ),
    material="moulded plastic with a clear lens",
    colour="#1a1a1c",
    finish="satin black",
    light=dict(colour="#ff3337", where="round lens in the middle, red while the high pass filter is on"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    maker_part="DAC3030",
    refs=[("CASE", "exact view"), ("TOP", "plan, lit"), ("PANEL2", "No. 18"), ("BONR2", "real unit from behind")],
    build=["Round cap with a soft edge, a red lens dia 2.54 in the middle."],
    unknown=[],
)
P.part(
    "key_usbstop",
    "Round USB STOP / WAKE UP button in a dish",
    "button",
    dict(dia=c_(8.36, "domed button"), h=est(0.4, "the button lies in its dish, about level with the panel", 0.4)),
    look=dict(type="button", style="round", light="#ff3337", cap_color="#1a1a1c"),
    dims=dict(lens_dia=c_(2.6, "red lamp", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, -2.5], [4.18, -2.5], [4.18, -0.35], [3.6, 0.1], [2.4, 0.35], [1.3, 0.4], [0, 0.4]]), LED(1.3, 0.4)],
        **KP(),
    ),
    material="moulded plastic with a clear lens",
    colour="#1a1a1c",
    finish="satin black",
    light=dict(colour="#ff3337", where="round lens in the middle"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    maker_part="DAC3030",
    refs=[("CASE", "exact view"), ("TOP", "plan, lit"), ("PANEL", "No. 25"), ("USBC", "real unit")],
    build=["Domed round cap in a shallow dish, a red lens in the middle."],
    unknown=["height of the dome"],
)
P.part(
    "stop_ring",
    "Dished ring round the USB STOP button",
    "bezel",
    dict(dia=c_(12.1, "outside"), h=c_(0.05, "about flush with the sheet", 0.1)),
    look=dict(type="label"),
    dims=dict(
        opening_dia=c_(12.2, "opening in the sheet", 0.2),
        rim_inner_dia=c_(11.4, "inner edge of the rim"),
        dish_dia=c_(9.56, "lower end of the dish"),
        dish_depth=c_(0.5, "dish"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[4.3, -0.5], [4.78, -0.5], [5.70, 0], [6.05, 0.05], [6.05, -2.5], [4.3, -2.5], [4.3, -0.5]])],
        **KP(),
    ),
    material="moulded plastic (part of the USB slot panel)",
    colour="#151516",
    finish="satin black",
    maker_part="DNK6623",
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("USBC", "real unit"), ("BONR", "real unit from behind")],
    build=["Ring with a small rim and a shallow dish."],
    unknown=[],
)


# ---------------------------------------------------------------- 7. TOUCH STRIP BAY, SCREEN, USB SLOT
def walls(w, d, r, op, fl, dep, th=1.0):
    """a frame with four sloped sides that meet in mitres: op, fl = [x0, y0, x1, y1] of the upper edge and of the floor from the middle of the piece, dep = depth"""
    lo = -dep - th
    keep = dict(box=[w, d, 30], r=r, at=[0, 0, lo])
    side = lambda x_o, x_f, x_e: dict(
        pts=[[x_f, -dep], [x_o, 0], [x_e, 0], [x_e, lo], [round(x_f + (x_f - x_o), 3), lo]], d=d, within=keep
    )
    fore = lambda y_o, y_f, y_e: dict(
        pts=[[y_f, -dep], [y_o, 0], [y_e, 0], [y_e, lo], [round(y_f + (y_f - y_o), 3), lo]], d=w, turn=90, within=keep
    )
    return [fore(op[1], fl[1], -d / 2), fore(op[3], fl[3], d / 2), side(op[0], fl[0], -w / 2), side(op[2], fl[2], w / 2)]


BXC, BSC, PLH, STH = 35.26, 129.19, -1.46, -1.46
P.part(
    "strip_bay",
    "Floor under the MODE plate and the touch strip",
    "bezel",
    dict(w=c_(25.0, "inside its opening"), d=c_(144.8, "inside its opening"), h=est(0.8, "moulded floor", 0.4)),
    look=dict(type="label"),
    dims=dict(
        opening_w=c_(25.2, "opening in the sheet, x 22.66 to 47.86"),
        opening_d=c_(145.0, "opening in the sheet, s 56.72 to 201.66"),
        opening_corner_r=c_(1.47, "opening"),
    ),
    profile=dict(kind="solids", solids=[dict(box=[25.0, 144.8, 0.8], r=1.4)], **KP()),
    material="moulded plastic (part of the inner frame)",
    colour="#0b0b0c",
    finish="black, hidden",
    maker_part="DEA1060",
    refs=[("CASE", "the opening with plate and film lifted off"), ("PANEL2", "inner frame, No. 13")],
    build=["Black floor 2.9 mm below the sheet; plate and strip frame stand on it."],
    unknown=["depth"],
)
PSC = 87.49
holep = lambda s: rrect(35.22 - BXC, s - PSC, 16.44, 9.40, 1.19)
P.part(
    "mode_plate",
    "Glossy plate with the MODE and HOLD openings",
    "panel",
    dict(
        w=c_(25.1, "in the 25.2 opening"),
        d=c_(61.32, "rear edge of the bay to the strip frame"),
        h=est(1.4, "clear or black sheet on the floor", 0.4),
    ),
    look=dict(type="label"),
    dims=dict(
        below_panel=c_(-PLH, "its face lies this much below the sheet"),
        key_opening_w=c_(16.44, "two openings"),
        key_opening_d=c_(9.40, "two openings"),
        key_opening_r=c_(1.19, "two openings"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=fillet([[-12.55, -30.66], [12.55, -30.66], [12.55, 30.66], [-12.55, 30.66]], [1.4, 1.4, 0.1, 0.1]),
                holes=[holep(65.13), holep(109.14)],
                h=1.4,
                at=[0, 0, -1.4],
            )
        ],
        c="drw",
        src="CASE",
        tol=0.1,
        base="its glossy face",
    ),
    material="glossy black plastic, the four indicator words are clear",
    colour="#050506",
    finish="high gloss black, mirrors",
    light=dict(colour="#91ff49", where="PITCH, REPEAT, USER1, USER2: the chosen word lights yellow-green"),
    maker_part="DAH3090",
    refs=[("CASE", "the plate on its own, No. 10"), ("GSTRIP", "real unit"), ("TOP", "plan, words lit")],
    detail=["Four indicator words that are only seen when lit; on the switched off unit they are very dark grey."],
    build=["Glossy plate 1.46 mm below the sheet with two openings for keys."],
    unknown=["thickness"],
)
P.part(
    "key_strip_mode",
    "MODE key of the touch strip",
    "button",
    dict(w=c_(15.2, "cap"), d=c_(8.2, "cap"), h=c_(1.56, "top above the sheet")),
    look=dict(type="button", style="framed", cap_color="#0a0a0b"),
    dims=dict(top_w=c_(14.2, "flat top"), top_d=c_(7.2, "flat top"), above_plate=c_(3.02, "top above the glossy plate", 0.15)),
    profile=dict(
        kind="solids", solids=[dict(inset=[[0, -2.8], [0, 1.05], [0.5, 1.56]], w=15.2, d=8.2, r=0.9, colour="#1a1a1c")], **KP()
    ),
    material="moulded plastic with white print",
    colour="#1a1a1c",
    finish="satin black cap, white letters, no light",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("GSTRIP", "real unit")],
    build=["Black cap with a 0.5 mm bevel and white letters."],
    unknown=["part number"],
)
P.part(
    "key_strip_hold",
    "HOLD key of the touch strip",
    "button",
    dict(w=c_(15.2, "cap"), d=c_(8.2, "cap"), h=c_(1.59, "top above the sheet")),
    look=dict(type="button", style="framed", light="#ffffff", cap_color="#0a0a0b"),
    dims=dict(
        top_w=c_(14.2, "flat top"),
        top_d=c_(7.2, "flat top"),
        window_w=t_(13.40, "black window"),
        window_d=t_(6.40, "black window"),
        above_plate=c_(3.02, "top above the glossy plate", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2.8], [0, 1.05], [0.5, 1.56]], w=15.2, d=8.2, r=0.9, colour="#e4e6e6", glow=0.35),
            dict(inset=[[0, 0], [0, 0.03]], w=13.4, d=6.4, r=0.35, at=[0, 0, 1.56], colour="#0a0a0b"),
        ],
        **KP(),
    ),
    material="frosted translucent plastic cap, black window print on top",
    colour=FROST,
    finish="unlit: grey-green frosted rim; lit: white rim and letters",
    light=dict(colour="#ffffff", where="rim and letters, white while the effect is held"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "tact switch", 0.2)),
    refs=[("CASE", "exact view"), ("TOP", "plan, lit"), ("GSTRIP", "real unit, unlit")],
    build=KBUILD,
    unknown=["part number"],
)
SFS = 159.75
P.part(
    "strip_frame",
    "Frame of the touch strip with four sloped sides",
    "bezel",
    dict(w=c_(24.4, "outside"), d=c_(83.3, "s 118.09 to 201.41"), h=c_(0.02, "rim flush with the sheet", 0.08)),
    look=dict(type="label"),
    dims=dict(
        rim=c_(0.5, "flat rim", 0.1),
        slope_top_w=c_(23.43, "upper edge of the slopes"),
        slope_top_d=c_(82.2, "upper edge of the slopes, s 118.63 to 200.86"),
        slope_top_r=c_(0.74, "corners", 0.2),
        floor_w=c_(19.41, "floor"),
        floor_d=c_(78.25, "floor, s 120.68 to 198.92"),
        depth=c_(1.46, "floor below the sheet", 0.06),
    ),
    profile=dict(
        kind="solids",
        solids=walls(
            24.4, 83.3, 1.3, [-11.715, 118.63 - SFS, 11.715, 200.86 - SFS], [-9.705, 120.68 - SFS, 9.705, 198.92 - SFS], 1.46, 0.6
        ),
        **KP(),
    ),
    material="moulded plastic (part of the inner frame)",
    colour="#18181a",
    finish="satin black; the sloped sides catch the light, the front and right ones brightest",
    maker_part="DEA1060",
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("GSTRIP", "real unit")],
    build=["Flat rim 0.5 mm, then four slopes 2 mm wide down to the film, mitred corners."],
    unknown=[],
)
P.part(
    "strip_film",
    "Touch strip film with eight light bars",
    "strip",
    dict(w=c_(19.41, "floor of the frame"), d=c_(78.25, "floor of the frame"), h=est(0.3, "printed sheet", 0.15)),
    look=dict(type="touch_strip", light="#1d7dff", photo_color="#2a2a2b"),
    dims=dict(
        bar_w=c_(1.2, "each light bar"),
        bar_len=c_(7.2, "each light bar"),
        bar_pitch=c_(9.0, "light bars"),
        bars=c_(8, "count", 0),
        bars_x=c_(41.1, "their middle line"),
        first_bar=[c_(124.64, "s of the rear edge of the first bar"), c_(131.84, "its front edge")],
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[19.41, 78.25, 0.3], r=0.2, at=[0, 0, -0.3])]
        + [
            dict(
                box=[1.2, 7.2, 0.02],
                at=[round(41.1 - BXC, 3), round(128.24 + 9.0 * k - 159.80, 3), 0],
                colour="#0a74ff",
                glow=0.9,
            )
            for k in range(8)
        ],
        c="drw",
        src="CASE",
        tol=0.1,
        base="its face, 1.46 mm below the sheet",
    ),
    material="printed plastic film over a touch sensor",
    colour="#2a2a2b",
    finish="fine matt grain, dark grey; unlit bars are light grey",
    light=dict(colour="#1d7dff", where="eight bars, blue: value of the touch strip"),
    motion=dict(kind="touch", travel_mm=0, note="a finger slides along it"),
    maker_part="DEC3662",
    refs=[("CASE", "the film on its own, No. 11"), ("GSTRIP", "real unit, unlit"), ("TOP", "plan, lit")],
    build=["Flat film with a fine grain, eight clear bars near its right edge."],
    unknown=["film thickness"],
)
SCX, SCS, GLZ = 302.71, 103.87, -2.75
P.part(
    "screen_frame",
    "Frame of the screen with four sloped sides",
    "bezel",
    dict(w=c_(160.74, "outside"), d=c_(93.3, "outside"), h=c_(0.08, "rim just above the sheet", 0.06)),
    look=dict(type="label"),
    dims=dict(
        opening_w=c_(161.46, "opening in the sheet"),
        opening_d=c_(94.05, "opening in the sheet"),
        opening_corner_r=c_(0.8, "opening", 0.3),
        rim_inner_w=c_(158.69, "upper edge of the slopes"),
        rim_inner_d=c_(91.2, "upper edge of the slopes"),
        glass_w=c_(152.2, "lower edge of the slopes"),
        glass_d=c_(83.7, "lower edge of the slopes"),
        depth=c_(-GLZ, "glass below the sheet"),
    ),
    profile=dict(
        kind="solids",
        solids=walls(160.74, 93.3, 0.6, [-79.345, -45.6, 79.345, 45.6], [-76.1, -41.85, 76.1, 41.85], 2.75, 1.0),
        **KP(),
    ),
    material="moulded plastic",
    colour="#17171a",
    finish="satin black; the slopes show soft light bands",
    maker_part="DNK6608 (holder)",
    refs=[
        ("CASE", "exact view"),
        ("TOP", "plan"),
        ("BONR", "real unit from behind"),
        ("BONS", "real unit, lit"),
        ("PANEL2", "No. 14"),
    ],
    build=[
        "Rim 1 mm wide, then four slopes 3.3 to 3.8 mm wide down to the glass, sharp mitred corners.",
        "Gap of 0.35 mm to the sheet.",
    ],
    unknown=[],
)
P.part(
    "display",
    "Touch screen, 7 inch colour LCD under glass",
    "display",
    dict(w=c_(152.2, "visible glass"), d=c_(83.7, "visible glass"), h=est(0.7, "touch panel glass", 0.4)),
    look=dict(type="display", style="lcd_color", screen_color="#07080a", text_color="#e8eaee"),
    dims=dict(
        diagonal_in=pub(7, "TOPD", "manual p.3: 7-inch large touch display"),
        below_panel=c_(-GLZ, "face of the glass below the sheet"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[152.2, 83.7, 0.7], at=[0, 0, -0.7], colour="#07080a")],
        c="drw",
        src="CASE",
        tol=0.1,
        base="face of the glass",
    ),
    material="glass touch panel over a TFT LCD",
    colour="#07080a",
    finish="glossy, dark grey-blue when off",
    light=dict(colour="#e8eaee", where="full colour picture"),
    maker_part="DSX1128, CWX4352",
    detail=[
        "The picture fills the whole visible glass: status line, page of the chosen menu, and a row of six values that stand over the six parameter knobs.",
        "Do not copy the maker's screen: draw own neutral content.",
    ],
    refs=[
        ("TOP", "lit picture, plan"),
        ("BONS", "real unit, lit"),
        ("PANEL", "TFT No. 4 and touch panel No. 5"),
        ("BONR", "real unit, off: mirrors the knobs"),
    ],
    build=["Dark glass 2.75 mm below the sheet.", "Own screen picture 152.2 x 83.7 mm as an emissive image."],
    unknown=["pixel count (not stated)"],
)
UX, US = 406.85, 42.60
P.part(
    "usb_frame",
    "Frame of the USB slot",
    "bezel",
    dict(w=c_(21.0, "outside", 0.15), d=c_(26.0, "outside", 0.15), h=c_(0.05, "flush with the sheet", 0.08)),
    look=dict(type="label"),
    dims=dict(
        opening_w=c_(21.67, "opening in the sheet"),
        opening_d=c_(26.74, "opening in the sheet"),
        opening_corner_r=c_(1.8, "opening", 0.2),
        inner_w=c_(19.5, "inside"),
        inner_d=c_(24.5, "inside"),
        inner_r=c_(0.7, "inside corners", 0.2),
        floor=c_(1.0, "floor below the sheet", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 21.0, 26.0, 1.5), holes=[rrect(0, 0, 19.5, 24.5, 0.7)], h=2.05, at=[0, 0, -2.0]),
            dict(box=[19.7, 24.7, 0.6], at=[0, 0, -1.6]),
        ],
        **KP(),
    ),
    material="moulded plastic",
    colour="#1a1a1b",
    finish="satin black",
    maker_part="DNK6623",
    refs=[("CASE", "exact view"), ("TOP", "plan"), ("USBC", "real unit"), ("UDOOR", "door open"), ("PANEL", "No. 18")],
    build=["Rounded frame flush with the sheet, field inside 1.0 mm deeper."],
    unknown=[],
)
P.part(
    "usb_door",
    "Door over the USB socket",
    "panel",
    dict(w=c_(17.86, "door"), d=c_(13.35, "door"), h=c_(0.8, "its face lies 0.2 mm below the sheet", 0.2)),
    look=dict(type="label"),
    dims=dict(
        notch_w=c_(9.06, "half-round finger notch in its front edge"),
        notch_d=c_(2.81, "depth of the notch from the front edge", 0.2),
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[17.86, 13.35, 0.8], r=0.5), dict(cyl=[10.18, 3], at=[0, 9.0, -0.5], cut=True)], **KP()
    ),
    material="moulded plastic, folds up and slides back",
    colour="#232325",
    finish="satin black",
    motion=dict(kind="hinge", axis="x", note="press the front edge or lift it at the notch; the socket lies below"),
    maker_part="DNK6497",
    refs=[
        ("CASE", "exact view, closed"),
        ("TOP", "plan"),
        ("UDOOR", "open"),
        ("UDOOR2", "open, second unit"),
        ("USBD", "maker's drawing of the open slot"),
        ("PANEL", "No. 30"),
    ],
    build=["Flat door with a half-round notch in its front edge."],
    unknown=["how far it opens"],
)
P.part(
    "usb_lamp",
    "USB indicator bar",
    "lens",
    dict(w=c_(10.54, "lens"), d=c_(2.19, "lens"), h=est(0.02, "its face lies in the sunk field", 0.02)),
    look=dict(type="lamp", light="#97f03a", photo_color="#9eef3e"),
    dims=dict(below_panel=c_(0.95, "face below the sheet", 0.2)),
    profile=dict(
        kind="solids", solids=[dict(box=[10.54, 2.19, 0.6], r=0.3, at=[0, 0, -1.55], colour="#9eef3e", glow=0.8)], **KP()
    ),
    material="clear plastic light guide",
    colour="#9eef3e",
    finish="unlit pale grey",
    light=dict(colour="#97f03a", where="lit while a USB device is in use, flashes while it is being closed"),
    refs=[("CASE", "exact view"), ("TOP", "plan, lit"), ("USBC", "real unit")],
    build=["Bar let into the sunk field in front of the door."],
    unknown=[],
)
P.part(
    "usb_a",
    "USB socket type A under the door",
    "socket",
    dict(
        w=est(13.1, "standard type A socket", 0.5),
        d=est(5.7, "standard type A socket", 0.5),
        h=est(0.1, "its mouth lies below the door", 0.1),
    ),
    look=dict(type="socket", style="usb_a"),
    standard="usb-a-receptacle",
    dims=dict(tongue_w=est(11.1, "standard type A socket", 0.3), tongue_h=est(1.84, "standard type A socket", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[13.1, 5.7, 0.1], r=0.4, colour="#b9babc", metal=True),
            dict(box=[12.5, 5.1, 0.05], at=[0, 0, 0.1], colour="#050505"),
            dict(box=[11.1, 1.84, 0.05], at=[0, -0.8, 0.15], colour="#e8e8e6"),
        ],
        c="est",
        src="UDOOR",
        tol=0.5,
        base="its mouth",
    ),
    material="tinned steel shell, white or black insert",
    colour="#b9babc",
    finish="bright metal",
    refs=[("UDOOR", "seen with the door open"), ("UDOOR2", "second unit"), ("CHAS", "on its own board, No. 6")],
    build=["Hidden while the door is closed."],
    unknown=["exact place below the door"],
)

# ---------------------------------------------------------------- 8. REAR. Own axes of a piece on the rear: x to the right as seen from behind, y down, height out of the wall
rx = lambda x, x0: round(-(x - x0), 3)
rz_ = lambda z, zc: round(-(z - zc), 3)
KR = lambda src="REARD+REAR", tol=0.15, base="outer face of the rear wall": dict(c="drw", src=src, tol=tol, base=base)
P.part(
    "jack",
    "6.3 mm jack socket",
    "socket",
    dict(
        dia=r_(12.0, "black threaded nose in its hole"),
        protrude=est(
            2.0,
            "the noses do not show over the rear edge in the straight top render, so less than 3.3; real photos show them a little proud of the wall",
            1.0,
        ),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(ring_dia=b_(8.95, "gold ring"), bore=b_(6.6, "bore", 0.3), collar_edge_dia=r_(11.2, "bevel of the nose", 0.3)),
    standard="jack-6.35-panel",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.47, -0.95], [6.0, -0.95], [6.0, 1.5], [5.6, 2.0], [4.47, 2.0], [4.47, -0.95]]),
            dict(
                rz=[[3.3, -0.95], [4.48, -0.95], [4.48, 2.0], [4.2, 2.2], [3.6, 2.2], [3.3, 1.9], [3.3, -0.95]],
                colour="#d2a044",
                metal=True,
            ),
            dict(cyl=[6.8, 0.1], at=[0, 0, -0.95], colour="#040404"),
        ],
        **KR(tol=0.2),
    ),
    material="black moulded body, gold plated ring",
    colour="#141415",
    finish="satin black nose, polished gold ring",
    maker_part="DKN1622 (spare list: jack, headphone 6.35 mm, JA4001-2 and others)",
    refs=[
        ("REAR", "eleven sockets"),
        ("REARD", "plan"),
        ("BONR2", "real unit"),
        ("RREAR", "real unit, straight"),
        ("CHAS", "in a row on the IO board"),
    ],
    build=[
        "Hollow black nose dia 12, a little proud of the wall.",
        "Gold ring at the mouth, bore 6.6, dark inside with two contact springs.",
        "The nuts that hold it lie behind the wall and are not seen.",
    ],
    unknown=["how far the nose stands out", "contacts inside"],
)
hexa = [
    [
        round(14.05 / 2 / math.cos(math.pi / 6) * math.cos(math.radians(60 * k)), 3),
        round(14.05 / 2 / math.cos(math.pi / 6) * math.sin(math.radians(60 * k)), 3),
    ]
    for k in range(6)
]
P.part(
    "jack_nut",
    "Hexagon nut M12 of the jack sockets (hidden behind the rear wall)",
    "screw",
    dict(
        dia=photo(16.2, "SP_NUT", "across the corners, against the M12 hole", 0.8),
        h=photo(2.5, "SP_NUT", "against the M12 hole", 0.6),
    ),
    look=dict(type="other"),
    dims=dict(across_flats=photo(14.05, "SP_NUT", "flat to flat, against the M12 hole", 0.6), hole=pub(12, "CHASL", "Nut (M12)")),
    profile=dict(
        kind="solids",
        solids=[dict(xy=hexa, holes=[ring_pts(0, 0, 6.0)], h=2.5)],
        c="photo",
        src="SP_NUT",
        tol=0.6,
        base="rear strip of the chassis",
    ),
    material="nickel plated steel or brass",
    colour="#cfc6b8",
    finish="bright metal",
    maker_part="NKX2FNI",
    refs=[("CHAS", "No. 14"), ("SP_NUT", "the nut on its own"), ("CASE", "nuts on the rear strip")],
    build=["Hexagon nut on the rear strip of the chassis; not seen in the closed unit."],
)
pins = [(-3.49, 0.0, 28), (-2.45, 2.39, 60), (0.0, 3.46, 90), (2.45, 2.39, 120), (3.49, 0.0, 152)]
P.part(
    "din",
    "MIDI socket, 5 pin DIN",
    "socket",
    dict(dia=r_(15.06, "opening and black ring"), protrude=est(0.3, "about flush with the wall in the photos", 0.5)),
    look=dict(type="socket", style="din"),
    dims=dict(
        ring_inner_dia=r_(13.59, "inner line of the ring"),
        insert_dia=r_(12.28, "insert"),
        key_w=b_(3.0, "key notch at the top", 0.2),
        key_from_z=b_(4.1, "lower end of the notch above the middle", 0.2),
        pin_circle=est(6.98, "five pin DIN, 180 degrees, as the same socket of the TORAIZ AS-1", 0.2),
        pin_hole=est(1.73, "as the TORAIZ AS-1", 0.2),
        slot_w=est(0.72, "as the TORAIZ AS-1", 0.2),
    ),
    standard="din-5-180",
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[12.6, 0.7], at=[0, 0, -0.9], colour="#1e1e20")]
        + [dict(cyl=[1.73, 2], at=[x, y, -1], cut=True) for x, y, a in pins]
        + [dict(box=[3.75, 0.72, 2], at=[x, y, -1], turn=round(-a if a != 90 else 90, 1), cut=True) for x, y, a in pins]
        + [
            dict(box=[3.0, 2.6, 3], at=[0, -5.4, -1.2], cut=True),
            dict(
                rz=[[6.14, -0.95], [7.5, -0.95], [7.5, 0.1], [7.3, 0.3], [6.8, 0.3], [6.14, -0.1], [6.14, -0.95]],
                colour="#0c0c0d",
            ),
            dict(cyl=[12.6, 0.02], at=[0, 0, -0.95], colour="#020202"),
        ],
        **KR(),
    ),
    material="moulded plastic",
    colour="#1a1a1b",
    finish="satin black",
    refs=[
        ("REAR", "both sockets"),
        ("REARD", "plan"),
        ("BONR", "real unit"),
        ("RREAR", "real unit, straight"),
        ("CHAS", "on the main board, in a shield case"),
    ],
    build=["Black ring, insert with five holes on a half circle, each with a slot.", "Key notch at the top."],
    unknown=["depth of ring and insert"],
)
UO = [[-5.2, 4.95], [-5.2, -2.3], [-2.55, -4.95], [2.55, -4.95], [5.2, -2.3], [5.2, 4.95]]
UI = [[-4.35, 4.01], [-4.35, -1.9], [-2.2, -4.01], [2.2, -4.01], [4.35, -1.9], [4.35, 4.01]]
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=r_(10.4, "metal shell"), hgt=r_(9.9, "metal shell"), protrude=est(0.2, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        inner_w=r_(8.70, "opening of the shell"),
        inner_h=r_(8.02, "opening of the shell"),
        tongue_w=r_(5.76, "contact block"),
        tongue_h=r_(3.28, "contact block"),
    ),
    standard="usb-b-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=UO, holes=[UI], h=1.0, at=[0, 0, -0.8], colour="#c4c4c2", metal=True),
            dict(xy=UI, h=0.05, at=[0, 0, -0.8], colour="#040404"),
            dict(box=[5.76, 3.28, 0.2], r=0.2, at=[0, -0.2, -0.75], colour="#303032"),
        ]
        + [dict(box=[1.2, 0.45, 0.02], at=[x, y - 0.2, -0.55], colour="#8a6a35") for x in (-1.45, 1.45) for y in (-0.6, 0.6)],
        **KR(),
    ),
    material="tinned steel shell, black insert",
    colour="#c4c4c2",
    finish="bright metal edge round a black opening",
    maker_part="DKN1237",
    refs=[("REAR", "plan"), ("REARD", "plan"), ("BONR", "real unit"), ("CHAS", "on the main board")],
    build=["Shell with cut upper corners, black inside, contact block set back."],
    unknown=["depth of the contact block"],
)
P.part(
    "dc_in",
    "DC input socket 12 V",
    "socket",
    dict(dia=r_(8.0, "round face"), protrude=est(0.1, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=b_(5.4, "dark hole", 0.4), pin_dia=b_(1.6, "pin", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[2.7, -0.9], [4.4, -0.9], [4.4, -0.3], [4.0, 0.1], [3.4, 0.1], [2.7, -0.2], [2.7, -0.9]]),
            dict(cyl=[5.6, 0.05], at=[0, 0, -0.9], colour="#040404"),
            dict(cyl=[1.6, 0.7], at=[0, 0, -0.9], colour="#b9b2a2", metal=True),
        ],
        **KR(tol=0.3),
    ),
    material="moulded plastic with a metal pin",
    colour="#1b1b1c",
    finish="satin black",
    maker_part="DKN1649",
    refs=[("REAR", "plan"), ("REARD", "plan"), ("BONR", "real unit"), ("CHAS", "on the main board")],
    build=["Round black face in a round hole, dark bore with a pin."],
    unknown=["barrel size of the plug (not stated)"],
)
LKX, LKZ = 362.52, 23.75
LH = [
    [rx(x, LKX), rz_(z, LKZ)]
    for x, z in (
        (368.7, 27.3),
        (356.6, 27.3),
        (356.6, 20.35),
        (358.8, 20.35),
        (358.8, 18.6),
        (360.4, 18.6),
        (360.4, 17.55),
        (361.2, 17.55),
        (361.2, 16.99),
        (364.0, 16.99),
        (364.0, 17.55),
        (364.8, 17.55),
        (364.8, 18.6),
        (366.5, 18.6),
        (366.5, 20.35),
        (368.7, 20.35),
    )
]
P.part(
    "link",
    "LINK socket, RJ45 in a metal shield",
    "socket",
    dict(
        w=b_(16.75, "shield, x 354.15 to 370.90"),
        hgt=b_(13.5, "shield, z 17.0 to 30.5"),
        protrude=est(0.1, "about flush with the wall", 0.5),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        plug_w=b_(12.1, "opening for the plug"),
        plug_h=b_(6.95, "opening for the plug, without the steps for its latch"),
        latch=[b_(7.7, "first step"), b_(4.4, "second step"), b_(2.8, "third step")],
    ),
    standard="rj45",
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[16.75, 13.5, 0.5], at=[0, 0, -0.4], r=0.3),
            dict(xy=LH, h=2, at=[0, 0, -1], cut=True),
            dict(box=[16.75, 13.5, 0.05], at=[0, 0, -0.9], colour="#030303"),
        ]
        + [
            dict(box=[0.4, 1.4, 0.1], at=[sx * 6.25, rz_(z, LKZ), 0.08], colour="#efefea", metal=True)
            for sx in (-1, 1)
            for z in (24.6, 22.1)
        ],
        **KR("REAR+REARD"),
    ),
    material="tinned steel shield over a black socket",
    colour="#b9bab8",
    finish="bright metal, slightly brushed",
    maker_part="AKN7115",
    refs=[("REAR", "plan"), ("REARD", "plan"), ("BONR", "real unit"), ("CHAS", "on the main board")],
    build=["Metal plate 16.8 x 13.5 with the stepped opening, dark behind it.", "Dark gap of about 0.7 mm to the wall opening."],
    unknown=["depth"],
)
P.part(
    "power",
    "Power button",
    "switch",
    dict(
        dia=r_(8.6, "cap"),
        protrude=photo(
            3.7, "TOP", "shows by 0.1 mm over the rear edge in the straight top render, worked out with its camera", 0.7
        ),
    ),
    look=dict(type="switch", style="push", cap_color="#1c1c1e"),
    dims=dict(face_dia=r_(7.1, "flat face inside the rounded edge")),
    profile=dict(
        kind="solids", solids=[dict(rz=[[0, -0.9], [4.3, -0.9], [4.3, 2.9], [4.05, 3.45], [3.55, 3.7], [0, 3.7]])], **KR(tol=0.3)
    ),
    material="moulded plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="press", axis="out of the wall", travel_mm=est(2.0, "push switch", 1.0)),
    maker_part="DNK6607",
    refs=[("REARD", "plan"), ("REAR", "plan"), ("BONR", "real unit"), ("CHAS", "the cap on its own, No. 12")],
    build=["Round cap with a rounded edge in a hole dia 10."],
    unknown=["travel"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=r_(7.10, "x 30.45 to 37.55"), hgt=r_(3.10, "z 36.56 to 39.66"), protrude=est(0.02, "an opening in the wall", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r_(0.8, "corners", 0.15)),
    standard="kensington-slot",
    profile=dict(kind="solids", solids=[dict(box=[7.1, 3.1, 0.02], r=0.8, at=[0, 0, -0.95], colour="#020202")], **KR()),
    material="opening in the sheet",
    colour="#020202",
    finish="black hole with a thin cut edge",
    refs=[("REARD", "plan"), ("REAR", "plan"), ("BONR2", "real unit")],
    build=["Cut through the 1 mm wall."],
)
hx, hz = 416.70, 21.61
hr = 11.03
HEAD = [[round(hr * math.sin(math.radians(a)), 3), round(-hr * math.cos(math.radians(a)), 3)] for a in range(-27, 28, 6)]
HEAD = [[max(-5.05, min(5.05, x)), y] for x, y in HEAD]
HEAD = [[-5.05, -9.8]] + HEAD[1:-1] + [[5.05, -9.8], [5.05, 9.8]] + [[-x, -y] for x, y in HEAD[1:-1]] + [[-5.05, 9.8]]
win = lambda z0, z1: rrect(0, rz_((z0 + z1) / 2, hz), 5.42, z1 - z0, 1.0)
P.part(
    "hook",
    "Cable hook",
    "other",
    dict(
        w=r_(14.75, "x 409.95 to 424.70 over the two side pegs", 0.2),
        hgt=r_(22.06, "z 10.58 to 32.64"),
        h=c_(13.28, "wall to the outer face"),
    ),
    look=dict(type="other"),
    dims=dict(
        head_w=r_(10.09, "x 411.65 to 421.74"),
        head_t=c_(6.82, "head, from 6.46 to 13.28 off the wall"),
        head_end_r=r_(11.03, "arched upper and lower end"),
        window_w=r_(5.42, "two windows"),
        window_h=r_(3.28, "two windows"),
        window_z=[r_(29.73, "middle of the upper window"), r_(13.48, "middle of the lower window")],
        recess_dia=r_(8.78, "round screw recess at the face"),
        recess_floor_dia=r_(7.60, "screw recess further in"),
        stem_h=est(11.0, "the exploded view shows a stem behind the middle of the head, narrower than its height", 2.0),
        pegs=dict(z0=r_(19.5, "side pegs"), z1=r_(23.8, "side pegs"), depth=est(3.0, "they lie near the wall", 1.5)),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.09, 11.0, 6.6]),
            dict(box=[14.75, 4.3, 3.0], at=[rx(417.325, hx), rz_(21.65, hz), 0], r=0.8),
            dict(xy=HEAD, holes=[win(28.10, 31.37), win(11.84, 15.12)], h=6.82, at=[0, 0, 6.46], round=0.4),
            dict(rz=[[0, 2.0], [3.6, 2.0], [3.8, 6.46], [4.39, 13.4], [0, 13.4]], cut=True),
        ],
        c="drw",
        src="REARD+CASE",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#1a1a1b",
    finish="fine matt grain",
    maker_part="DNK6664",
    detail=[
        "The adaptor cord runs behind the head, round the stem: above and below the stem there is a 6.5 mm gap to the wall.",
        "One black screw in the round recess holds it.",
    ],
    refs=[
        ("REARD", "plan"),
        ("HOOKD", "cord laid round it"),
        ("CASE", "the hook on its own, No. 12, at an angle"),
        ("BONR", "real unit"),
        ("REAR", "plan"),
    ],
    build=[
        "Head 10.1 x 22.1 x 6.8 mm with arched ends and two windows.",
        "Stem in the middle, two pegs at its sides by the wall.",
        "Round recess with the screw.",
    ],
    unknown=["shape of the back of the head", "height of the stem"],
)
P.part(
    "adaptor",
    "Mains adaptor 12 V 3 A (supplied, loose)",
    "other",
    dict(
        w=est(110, "ordinary table adaptor of this power; only seen without a scale", 20),
        d=est(48, "as before", 10),
        h=est(32, "as before", 6),
    ),
    look=dict(type="other"),
    dims=dict(output_volts=pub(12, "SPEC", "DC 12 V, 3 A"), input_volts=pub(240, "SPEC", "AC 100 to 240 V, 0.9 A")),
    profile=dict(
        kind="solids", solids=[dict(box=[110, 48, 32], r=5, bevel=2)], c="est", src="ADAPT", tol=15, base="its underside"
    ),
    material="moulded plastic",
    colour="#1a1a1b",
    finish="satin black",
    maker_part="DWR1553",
    refs=[
        ("ADAPT", "adaptor of a used unit"),
        ("PACK", "adaptor and cords as line drawings"),
        ("PACKL", "part numbers of the cords by country"),
    ],
    build=["Rounded box, thin cord to a barrel plug, mains socket for a separate cord.", "Left off in the normal view."],
    unknown=["true size", "length of the cord", "barrel size of the plug"],
)

# ---------------------------------------------------------------- 9. PLACES, case
P.place("chassis", "chassis", CX, (1.2 + 246.2) / 2, 0)
P.place("top_cover", "top_cover", CX, 123.69, float(H) - 1.0, parent="chassis")
P.place("rear_wall", "rear_wall", CX, 0, RCZ, face="rear", parent="top_cover")
P.place("front_face", "front_face", CX, ly, lz, parent="top_cover")
P.place("bottom_cover", "bottom_cover", CX, BY0, BZ0, parent="chassis")
for n, (x, y), z in zip(("rear_left", "rear_right", "front_left", "front_right", "middle"), FEET, (0, 0, 0, 0, 0.5)):
    P.place(
        "foot",
        f"foot_{n}",
        c_(x, "seen from below in the exploded view; the underside photo agrees"),
        c_(y, "as before"),
        z,
        parent="bottom_cover",
    )
P.place("cheek", "cheek_left", 3.0, ym, cz0, parent="chassis")
P.place("cheek", "cheek_right", 433.5, ym, cz0, parent="chassis", mirror=True)
for s_, x in (("left", 5.75), ("right", 430.75)):
    P.place(
        "cushion_top",
        f"cushion_top_{s_}",
        x,
        124.0,
        est(-12.0, "just below the edge of the sheet", 3),
        on_top=True,
        parent=f"cheek_{s_}",
        note="hidden in the joint, its place is estimated",
    )
    P.place(
        "cushion_low",
        f"cushion_low_{s_}",
        x,
        109.5,
        est(4.6, "along the side edge of the bottom cover", 3),
        parent=f"cheek_{s_}",
        note="hidden in the joint, its place is estimated",
    )
    for n, (y, z) in zip(("rear", "front"), CKS):
        P.place(
            "screw_b8",
            f"screw_cheek_{s_}_{n}",
            CHD if s_ == "left" else 436.5 - CHD,
            c_(y, "in the sunk hole"),
            c_(z, "in the sunk hole"),
            face=s_,
            parent=f"cheek_{s_}",
        )
for kind, L in (("screw_p10", WELLS_L), ("screw_b6", WELLS_S)):
    for i, (x, y) in enumerate(L):
        P.place(
            kind, f"{kind}_{i + 1}", u_(x, "seen from below"), u_(y, "seen from below"), 7.0, face="bottom", parent="bottom_cover"
        )
for i, x in enumerate((386.7, 215.5, 51.4)):
    P.place(
        "screw_lip",
        f"screw_lip_{i + 1}",
        c_(x, "dashed lines of the exploded view", 5),
        c_(235.0, "dashed lines of the exploded view", 5),
        18.05,
        axis=[0, 0, 1],
        parent="front_face",
        note="inside the front lip, hidden",
    )

# ---------------------------------------------------------------- 10. PLACES, controls on the top
at_ = lambda x, s: (
    c_(x, "middle, read in the service drawing; the straight render agrees"),
    c_(Y(s), "middle, read in the service drawing; the straight render agrees"),
)
DOTS = lambda r, col=WHITE: dict(dots=9, r_mm=r, dot_mm=1.05, from_deg=240, to_deg=120, end_dashes=[210, 150])
for n, part, x, s, sec, name, lab, grp, ref, sc in (
    ("main_out", "knob_main", 35.20, 38.44, "output", "MAIN OUT level", "MAIN OUT", None, "top 1", DOTS(9.19)),
    ("drive", "knob_filter", 74.73, 38.48, "filter", "DRIVE of the filters", "DRIVE", "LOW PASS", "top 2", DOTS(8.52)),
    (
        "lpf_cutoff",
        "knob_filter",
        112.73,
        38.48,
        "filter",
        "Low pass filter CUTOFF",
        "CUTOFF",
        "LOW PASS",
        "top 4",
        dict(arc="6 parts", r_mm=8.8, widest_at="210 degrees"),
    ),
    (
        "resonance",
        "knob_filter",
        150.73,
        38.48,
        "filter",
        "Low pass filter RESONANCE",
        "RESONANCE",
        "LOW PASS",
        "top 5",
        DOTS(8.52),
    ),
    (
        "hpf_cutoff",
        "knob_filter",
        188.73,
        38.48,
        "filter",
        "High pass filter CUTOFF",
        "CUTOFF",
        "HIGH PASS",
        "top 6",
        dict(arc="6 parts", r_mm=8.8, widest_at="150 degrees"),
    ),
):
    P.put(part, f"{sec}.{n}", at_(x, s), sec, name, label=lab, manual_ref=ref, scale=sc, **(dict(group_label=grp) if grp else {}))
    P.place("shaft", f"{sec}.{n}.shaft", x, Y(s), 0.0, on_top=True, parent="top_cover")
for i in range(6):
    x = 236.21 + 26.6 * i
    P.put(
        "knob_param",
        f"parameter.knob_{i + 1}",
        at_(round(x, 2), 167.49),
        "parameter",
        f"Parameter {i + 1}: value over it on the screen",
        manual_ref="top 15",
    )
    P.place("shaft", f"parameter.knob_{i + 1}.shaft", round(x, 2), Y(167.49), 0.0, on_top=True, parent="top_cover")
P.place("dial_ring", "browse.ring", 406.70, Y(104.45), 0.0, on_top=True, parent="top_cover")
P.put(
    "knob_rotary",
    "browse.rotary",
    at_(406.70, 104.45),
    "browse",
    "Rotary selector: turn to choose, press to enter",
    manual_ref="top 13",
)
P.put("over_lamp", "filter.over", at_(93.70, 38.44), "filter", "OVER indicator", label="OVER", manual_ref="top 3")
P.put(
    "key_active",
    "filter.active",
    at_(213.46, 38.50),
    "filter",
    "ACTIVE: high pass filter on or off",
    label="ACTIVE",
    manual_ref="top 7",
)
P.place("stop_ring", "usb.stop_ring", 371.23, Y(38.5), 0.0, on_top=True, parent="top_cover")
P.put(
    "key_usbstop",
    "usb.stop",
    at_(371.23, 38.50),
    "usb",
    "USB STOP / WAKE UP",
    label="USB STOP",
    sublabel="WAKE UP",
    manual_ref="top 8",
)
P.place("usb_frame", "usb.frame", UX, Y(US), 0.0, on_top=True, parent="top_cover")
P.place("usb_door", "usb.door", 406.85, Y(38.84), -1.0, on_top=True, parent="usb.frame")
P.place(
    "usb_a",
    "usb.socket",
    406.85,
    Y(38.84),
    -1.15,
    on_top=True,
    parent="usb.frame",
    note="under the door, not seen while it is closed",
)
P.control_of(
    ["usb.frame", "usb.door", "usb.socket"],
    "usb.slot",
    at_(406.85, 38.84),
    "usb",
    "USB slot for a memory device, under a door",
    "socket",
    src="CASE",
    w=17.86,
    d=13.35,
    h=0.1,
    style="usb_a",
    manual_ref="top 9",
)
P.put("usb_lamp", "usb.lamp", at_(406.88, 50.09), "usb", "USB indicator", manual_ref="top 9")
P.put("key_back", "browse.back", at_(399.34, 70.46), "browse", "BACK", label="BACK", manual_ref="top 11")
P.put("key_home", "browse.home", at_(417.80, 70.38), "browse", "HOME", label="HOME", manual_ref="top 10")
PADC = {
    13: "#d86cf0",
    14: "#f45cf8",
    15: "#fb45fb",
    16: "#f653cf",
    9: "#3fe9f4",
    10: "#5fd6f2",
    11: "#3fbaf6",
    12: "#4f83f2",
    5: "#f2f43a",
    6: "#cdf447",
    7: "#4fe552",
    8: "#5af2d6",
    1: "#fa4a4a",
    2: "#f9a645",
    3: "#f9cf4a",
    4: "#f6ea45",
}
for n in range(1, 17):
    r, k = (16 - n) // 4, (n - 1) % 4
    P.put(
        "pad",
        f"pads.pad_{n}",
        at_(74.73 + 38 * k, 70.49 + 31 * r),
        "pads",
        f"Performance pad {n}",
        label=str(n),
        light=PADC[n],
        manual_ref="top 26",
    )
for k, w in enumerate(("TRACK", "MUTE", "SLICE", "SCALE")):
    P.put(
        "key_mode",
        f"pad_mode.{w.lower()}",
        at_(74.73 + 38 * k, 190),
        "pad_mode",
        f"Pad mode {w}",
        label=w,
        cap_text=w,
        manual_ref="top 24",
    )
for n, part, x, sec, name, lab, sub, ref in (
    ("shift", "key_shift", 236.26, "transport", "SHIFT: second functions while held", "SHIFT", None, "top 22"),
    ("record", "key_rec", 275.10, "transport", "Record", None, None, "top 21"),
    ("stop", "key_stop", 302.85, "transport", "Stop", None, None, "top 20"),
    ("play", "key_play", 330.60, "transport", "Play / pause", None, None, "top 19"),
    ("scene", "key_scene", 369.30, "pattern", "SCENE: step keys choose the scene", "SCENE", None, "top 16"),
    (
        "pattern",
        "key_pattern",
        406.80,
        "pattern",
        "PATTERN: step keys choose the pattern; with SHIFT its length",
        "PATTERN",
        "LENGTH",
        "top 17",
    ),
):
    kw = {
        k: v
        for k, v in (
            ("label", lab),
            ("sublabel", sub),
            ("cap_text", lab),
            ("cap_icon", {"record": "record", "stop": "stop", "play": "play"}.get(n)),
        )
        if v
    }
    P.put(part, f"{sec}.{n}", at_(x, 190), sec, name, manual_ref=ref, **kw)
STC = [
    "#e8cf55",
    "#a6dc52",
    "#4f78e0",
    "#ee4fae",
    "#e9b34a",
    "#9fd94a",
    "#4db4e6",
    "#ee50e0",
    "#ee9a4c",
    "#a5dd45",
    "#4cc0e2",
    "#d85ae6",
    "#e25055",
    "#dede4c",
    "#52dcdc",
    "#b373cc",
]
for i in range(16):
    x = round(31.09 + 20.1 * i, 2)
    P.place("step_frame", f"steps.step_{i + 1}.frame", x, Y(226.58), 0.0, on_top=True, parent="top_cover")
    P.put(
        "step_key",
        f"steps.step_{i + 1}",
        at_(x, 226.58),
        "steps",
        f"Step key {i + 1}",
        label=str(i + 1),
        light=STC[i],
        manual_ref="top 23",
    )
for i in range(4):
    x = round(364.58 + 15.6 * i, 2)
    P.put("bar_lamp", f"bars.lamp_{i + 1}", at_(x, 215.23), "bars", f"Playback bar indicator {i + 1}", manual_ref="top 18")
    P.put(
        "bar_key",
        f"bars.bar_{i + 1}",
        at_(x, 229.94),
        "bars",
        f"Bar selection key {i + 1}",
        label=str(i + 1),
        manual_ref="top 18",
    )
PLN("plate", 22.71, 47.81, 56.83, 118.15, PLH, "CASE", "glossy MODE plate: parallel to the panel, 1.46 mm below it")
PLN(
    "strip",
    25.555,
    44.965,
    120.675,
    198.925,
    STH,
    "CASE",
    "face of the touch strip film: parallel to the panel, 1.46 mm below it",
)
PLN("screen", 226.61, 378.81, 62.02, 145.72, GLZ, "CASE", "glass of the screen: parallel to the panel, 2.75 mm below it")
P.place("strip_bay", "strip.bay", BXC, Y(BSC), -3.7, on_top=True, parent="top_cover")
P.place("mode_plate", "strip.plate", None, None, 0.0, on="plate", uv=(12.55, 30.66), parent="strip.bay")
P.place("strip_frame", "strip.frame", BXC, Y(SFS), 0.0, on_top=True, parent="strip.bay")
P.put(
    "strip_film",
    "strip.touch",
    None,
    "strip",
    "Touch strip",
    on="strip",
    uv=(9.705, 39.125),
    manual_ref="top 25",
    leds=dict(count=8, w=1.2, len=7.2, pitch=9.0, x=41.1, color="#1d7dff"),
)
P.put(
    "key_strip_mode",
    "strip.mode",
    at_(35.22, 65.13),
    "strip",
    "MODE: next mode of the touch strip",
    label="MODE",
    cap_text="MODE",
    manual_ref="top 29",
)
P.put(
    "key_strip_hold",
    "strip.hold",
    at_(35.22, 109.14),
    "strip",
    "HOLD: keeps the effect of the touch strip",
    label="HOLD",
    cap_text="HOLD",
    manual_ref="top 27",
)
P.place("screen_frame", "screen.frame", SCX, Y(SCS), 0.0, on_top=True, parent="top_cover")
P.put("display", "screen.display", None, "screen", "Touch display", on="screen", uv=(76.1, 41.85), manual_ref="top 14")

# ---------------------------------------------------------------- 11. PLACES, rear
OUTN = {
    "out_8": ("8", "OUT 7-8"),
    "out_7": ("7", "OUT 7-8"),
    "out_6": ("6", "OUT 5-6"),
    "out_5": ("5", "OUT 5-6"),
    "out_4": ("4", "OUT 3-4"),
    "out_3": ("3", "OUT 3-4"),
    "out_2": ("2", "OUT 1-2 / MASTER"),
    "out_1": ("1", "OUT 1-2 / MASTER"),
}
for n, x in JX.items():
    lab, grp = ("R", "INPUT") if n == "in_r" else ("L (MONO)", "INPUT") if n == "in_l" else OUTN[n]
    P.put(
        "jack",
        f"rear.{n}",
        (r_(x, "middle of the bore"), r_(JZ, "middle of the bore")),
        "rear",
        {"in_r": "Audio input right, 6.3 mm TS", "in_l": "Audio input left (mono), 6.3 mm TS"}.get(
            n, f"Audio output {lab}, 6.3 mm TS"
        ),
        face="rear",
        face_y=0,
        label=lab,
        group_label=grp,
        manual_ref="rear terminals",
    )
    P.place("jack_nut", f"rear.{n}.nut", x, 2.6, JZ, face="rear", parent="chassis", note="hidden behind the rear wall")
P.put(
    "jack",
    "rear.phones",
    (r_(19.42, "middle of the bore"), r_(23.70, "middle of the bore")),
    "rear",
    "Headphones, 6.3 mm stereo",
    face="rear",
    face_y=0,
    label="PHONES",
    manual_ref="rear terminals",
)
P.place("jack_nut", "rear.phones.nut", 19.42, 2.6, 23.70, face="rear", parent="chassis", note="hidden behind the rear wall")
P.put(
    "knob_level",
    "rear.input_level",
    (r_(201.45, "middle"), r_(23.61, "middle")),
    "rear",
    "INPUT LEVEL",
    face="rear",
    face_y=0,
    label="LEVEL",
    group_label="INPUT",
    manual_ref="rear 2",
)
P.put(
    "usb_b",
    "rear.usb",
    (r_(273.20, "middle"), r_(22.81, "middle")),
    "rear",
    "USB type B, to a computer",
    face="rear",
    face_y=0,
    label="USB",
    manual_ref="rear terminals",
)
P.place(
    "screw_usb", "screw_usb", b_(273.1, "middle of the head"), 0, b_(30.9, "middle of the head"), face="rear", parent="rear_wall"
)
P.put(
    "din",
    "rear.midi_in",
    (r_(300.60, "middle"), r_(27.12, "middle")),
    "rear",
    "MIDI in",
    face="rear",
    face_y=0,
    label="IN",
    group_label="MIDI",
    manual_ref="rear terminals",
)
P.put(
    "din",
    "rear.midi_out",
    (r_(332.30, "middle"), r_(27.12, "middle")),
    "rear",
    "MIDI out / thru",
    face="rear",
    face_y=0,
    label="OUT / THRU",
    group_label="MIDI",
    manual_ref="rear terminals",
)
for i, x in enumerate((343.2, 321.0, 311.6, 289.4)):
    P.place(
        "screw_midi",
        f"screw_midi_{i + 1}",
        b_(x, "middle of the head"),
        0,
        b_(27.15, "middle of the head"),
        face="rear",
        parent="rear_wall",
    )
P.put(
    "link",
    "rear.link",
    (b_(LKX, "middle of the shield"), b_(LKZ, "middle of the shield")),
    "rear",
    "LINK, LAN for PRO DJ LINK",
    face="rear",
    face_y=0,
    label="LINK",
    manual_ref="rear terminals",
)
P.put(
    "power",
    "rear.power",
    (r_(381.30, "middle"), r_(22.61, "middle")),
    "rear",
    "Power on / off",
    face="rear",
    face_y=0,
    manual_ref="rear 1",
)
P.put(
    "dc_in",
    "rear.dc_in",
    (r_(398.70, "middle"), r_(23.61, "middle")),
    "rear",
    "DC in, 12 V",
    face="rear",
    face_y=0,
    label="DC IN",
    manual_ref="rear terminals",
)
P.put(
    "lock_slot",
    "rear.lock",
    (r_(34.0, "middle"), r_(38.11, "middle")),
    "rear",
    "Kensington security slot",
    face="rear",
    face_y=0,
    manual_ref="rear terminals",
)
P.place("hook", "rear.hook", hx, 0, hz, face="rear", parent="rear_wall")
P.place(
    "screw_b8",
    "screw_hook",
    r_(hx, "in the recess of the hook"),
    -2.0,
    r_(hz, "in the recess of the hook"),
    face="rear",
    parent="rear.hook",
)
for n, x, z in (("middle", 257.6, 21.55), ("left", 33.9, 24.6)):
    P.place(
        "screw_b8",
        f"screw_wall_{n}",
        b_(x, "middle of the head"),
        0,
        b_(z, "middle of the head"),
        face="rear",
        parent="rear_wall",
    )
P.place("adaptor", "adaptor", -80, 60, 0, shown=False, note="supplied loose; stands beside the unit")

# ---------------------------------------------------------------- 12. PRINT on the top
DARK = "#1a1a1c"
for w, x0, x1, s0, s1 in (
    ("MAIN OUT", 26.98, 43.97, 24.76, 27.38),
    ("LOW PASS", 104.03, 121.88, 24.76, 27.38),
    ("HIGH PASS", 179.20, 197.68, 24.76, 27.38),
    ("DRIVE", 69.94, 79.55, 48.24, 50.86),
    ("OVER", 89.42, 98.03, 41.12, 43.74),
    ("CUTOFF", 106.15, 119.39, 48.24, 50.86),
    ("RESONANCE", 140.74, 161.34, 48.24, 50.86),
    ("CUTOFF", 182.69, 195.93, 48.24, 50.86),
    ("ACTIVE", 207.42, 219.15, 48.24, 50.86),
    ("USB STOP", 365.37, 380.98, 27.38, 29.88),
    ("WAKE UP", 363.75, 378.61, 48.11, 50.61),
    ("5V", 403.21, 406.90, 23.26, 25.39),
    ("500mA", 409.80, 419.19, 23.26, 25.39),
    ("BACK", 396.34, 405.33, 60.47, 62.97),
    ("HOME", 413.07, 422.56, 60.35, 62.97),
    ("SP-16", 397.84, 415.82, 159.99, 164.86),
    ("PROFESSIONAL", 394.22, 420.57, 168.23, 170.85),
    ("SAMPLER", 398.84, 415.45, 172.35, 174.97),
    ("1", 364.0, 365.12, 208.93, 211.55),
    ("2", 379.36, 381.11, 208.93, 211.55),
    ("3", 394.97, 396.84, 208.93, 211.55),
    ("4", 410.45, 412.32, 208.93, 211.55),
    ("13", 58.82, 62.57, 54.10, 56.73),
    ("14", 97.03, 100.78, 54.10, 56.73),
    ("15", 134.99, 138.74, 54.10, 56.73),
    ("16", 172.70, 176.45, 54.10, 56.73),
    ("9", 59.57, 61.45, 85.07, 87.82),
    ("10", 97.28, 101.03, 85.07, 87.82),
    ("11", 135.12, 138.24, 85.07, 87.82),
    ("12", 172.70, 176.45, 85.07, 87.82),
    ("5", 59.70, 61.57, 116.10, 118.78),
    ("6", 97.66, 99.53, 116.10, 118.78),
    ("7", 135.74, 137.62, 116.10, 118.78),
    ("8", 173.70, 175.58, 116.10, 118.78),
    ("1", 59.95, 61.20, 147.13, 149.75),
    ("2", 98.03, 99.91, 147.13, 149.75),
    ("3", 135.87, 137.74, 147.13, 149.75),
    ("4", 173.70, 175.58, 147.13, 149.75),
):
    P.text(w, Box(x0, x1, s0, s1), color=WHITE)
for i, (a, b) in enumerate(
    (
        (30.48, 31.60),
        (50.46, 52.21),
        (70.56, 72.44),
        (90.67, 92.41),
        (110.77, 112.64),
        (131.0, 132.87),
        (151.1, 152.85),
        (171.08, 172.83),
        (191.18, 193.06),
        (210.54, 214.28),
        (230.77, 233.76),
        (250.62, 254.37),
        (270.60, 274.35),
        (290.83, 294.45),
        (310.93, 314.68),
        (331.16, 334.78),
    )
):
    P.text(str(i + 1), Box(a, b, 208.75, 211.30), color=WHITE)
fr = lambda x0, x1, s0, s1, t, r=0.05, **kw: P.print(
    "printed_frame",
    [round(x0 + t / 2, 2), Y(s0 + t / 2), round(x1 - t / 2, 2), Y(s1 - t / 2)],
    "TOP",
    color=WHITE,
    line_mm=t,
    corner_r=r,
    **kw,
)
ln = lambda pts, t, **kw: P.print(
    "printed_line",
    [
        round(min(p[0] for p in pts) - t / 2, 2),
        round(Y(min(p[1] for p in pts)) - t / 2, 2),
        round(max(p[0] for p in pts) + t / 2, 2),
        round(Y(max(p[1] for p in pts)) + t / 2, 2),
    ],
    "TOP",
    color=WHITE,
    points=[[p[0], Y(p[1])] for p in pts],
    line_mm=t,
    **kw,
)
fr(
    59.0,
    204.35,
    25.76,
    52.40,
    0.5,
    0.6,
    gaps_top=[[101.90, 123.76], [177.45, 199.30]],
    shows="frame round the filter group, open at the two titles",
)
for a, b in ((24.24, 38.10), (104.65, 118.64), (185.07, 198.93), (265.36, 279.47)):
    fr(a, b, 207.81, 212.30, 0.4, shows="box round the step numbers 1, 5, 9 and 13")
fr(362.75, 379.86, 46.99, 51.48, 0.45, shows="box round WAKE UP")
ln([(169.77, 29.13), (169.77, 48.36)], 0.35, shows="line between the two filters")
ln([(204.4, 38.44), (207.79, 38.44)], 0.4, shows="line from the high pass group to the ACTIVE button")
ln([(360.88, 28.57), (363.88, 28.57)], 0.88, shows="dash before USB STOP: hold the button")
ln([(381.73, 38.50), (391.35, 38.50)], 0.5, shows="line from the USB STOP button to the slot")
ln([(381.33, 21.64), (381.33, 24.14)], 0.7, shows="angle beside the power sign, thick upright bar")
ln([(380.98, 23.99), (386.60, 23.99)], 0.3, shows="angle beside the power sign, thin foot")
ln([(407.41, 23.72), (409.21, 23.72)], 0.26, shows="direct current sign, upper line")
for k in range(3):
    ln([(407.41 + 0.66 * k, 24.49), (407.89 + 0.66 * k, 24.49)], 0.26, shows="direct current sign, lower dashes")
P.print(
    "printed_fill",
    [396.59, Y(196.94), 416.57, Y(201.56)],
    "TOP",
    color=WHITE,
    corner_r=0.05,
    shows="pale box under the PATTERN key",
)
P.text("LENGTH", Box(400.84, 412.95, 198.07, 200.44), color=DARK, note="dark letters left open in the pale box")
for cx, cs, r, a, name in (
    (35.16, 38.42, 9.19, (6.85, 10.0), "MAIN OUT"),
    (74.69, 38.40, 8.52, (6.6, 9.35), "DRIVE"),
    (150.75, 38.38, 8.52, (6.6, 9.35), "RESONANCE"),
):
    P.print(
        "printed_dots",
        [round(cx - r - 0.55, 2), Y(cs - r - 0.55), round(cx + r + 0.55, 2), Y(cs + r + 0.55)],
        "TOP",
        color=WHITE,
        centre=[cx, Y(cs)],
        r_mm=r,
        dot_mm=1.05,
        angles_deg=list(range(240, 481, 30)),
        shows=f"scale of {name}: nine small square dots with round corners, 30 degrees apart",
        points=[
            [round(cx + r * math.sin(math.radians(q)), 2), Y(cs - r * math.cos(math.radians(q)))] for q in range(240, 481, 30)
        ],
    )
    for q in (210, 150):
        ln(
            [(round(cx + e * math.sin(math.radians(q)), 2), round(cs - e * math.cos(math.radians(q)), 2)) for e in a],
            0.62,
            shows=f"end mark of the scale of {name}",
        )
RING = lambda cx, cs, r0, r1, what: P.print(
    "printed_arc",
    [round(cx - r1, 2), Y(cs - r1), round(cx + r1, 2), Y(cs + r1)],
    "TOP",
    color=WHITE,
    centre=[cx, Y(cs)],
    r_outer=r1,
    arcs=[dict(a0=0, a1=360, w0=round(r1 - r0, 2), w1=round(r1 - r0, 2))],
    shows=what,
)
for i in range(6):
    RING(round(236.21 + 26.6 * i, 2), 167.49, 8.72, 9.38, "ring round a parameter knob")
RING(406.70, 104.35, 14.76, 15.46, "ring round the rotary selector")
# outlines (x, s) from the maker's vector drawing p.7
LOW = [
    [
        [117.13, 45.58],
        [117.62, 46.48],
        [117.6, 46.59],
        [117.46, 46.73],
        [117.3, 46.74],
        [117.17, 46.66],
        [115.3, 43.43],
        [115.74, 43.18],
        [117.0, 45.36],
        [117.56, 44.98],
        [118.09, 44.55],
        [119.02, 43.59],
        [119.78, 42.48],
        [120.35, 41.28],
        [120.56, 40.64],
        [120.72, 39.99],
        [120.87, 38.64],
        [121.25, 38.64],
        [121.19, 39.35],
        [121.07, 40.04],
        [120.89, 40.72],
        [120.38, 42.01],
        [120.05, 42.62],
        [119.67, 43.21],
        [118.77, 44.28],
        [118.26, 44.76],
    ],
    [
        [106.95, 32.97],
        [106.08, 32.11],
        [105.67, 32.52],
        [104.94, 33.4],
        [104.33, 34.38],
        [103.85, 35.42],
        [103.67, 35.96],
        [103.4, 37.07],
        [103.28, 38.23],
        [104.86, 38.23],
        [104.88, 37.74],
        [105.02, 36.79],
        [105.43, 35.41],
        [106.08, 34.13],
    ],
    [
        [112.5, 29.64],
        [112.5, 30.3],
        [111.52, 30.42],
        [111.04, 30.53],
        [109.66, 31.0],
        [108.38, 31.72],
        [107.98, 32.01],
        [107.24, 32.67],
        [106.39, 31.82],
        [107.23, 31.17],
        [107.68, 30.88],
        [108.61, 30.4],
        [109.1, 30.2],
        [110.1, 29.89],
        [110.62, 29.78],
        [111.67, 29.65],
    ],
    [
        [118.32, 32.53],
        [118.71, 32.14],
        [117.9, 31.43],
        [117.46, 31.11],
        [116.54, 30.57],
        [116.05, 30.34],
        [115.05, 29.98],
        [114.0, 29.75],
        [112.92, 29.64],
        [112.92, 30.3],
        [113.42, 30.32],
        [114.41, 30.47],
        [115.83, 30.91],
        [117.14, 31.6],
    ],
    [
        [120.87, 38.22],
        [121.26, 38.22],
        [121.19, 37.16],
        [121.11, 36.64],
        [120.85, 35.62],
        [120.67, 35.12],
        [120.23, 34.17],
        [119.67, 33.28],
        [119.0, 32.45],
        [118.62, 32.83],
        [118.95, 33.2],
        [119.55, 34.01],
        [119.81, 34.43],
        [120.24, 35.32],
        [120.57, 36.25],
        [120.69, 36.73],
        [120.78, 37.22],
    ],
    [
        [104.86, 38.65],
        [103.27, 38.65],
        [103.3, 39.81],
        [103.42, 40.61],
        [103.6, 41.39],
        [103.84, 42.14],
        [104.16, 42.88],
        [104.53, 43.58],
        [105.46, 44.87],
        [106.0, 45.45],
        [106.6, 45.98],
        [107.25, 46.46],
        [107.95, 46.89],
        [108.06, 46.9],
        [108.16, 46.83],
        [108.86, 45.62],
        [108.87, 45.5],
        [108.79, 45.4],
        [107.68, 44.6],
        [107.19, 44.13],
        [106.74, 43.63],
        [105.96, 42.53],
        [105.38, 41.31],
        [105.17, 40.67],
        [104.9, 39.33],
    ],
]
HIGH = [
    [[round(112.73 + 188.73 - x, 2), s] for x, s in q] for q in LOW
]  # the high pass scale is the mirror image, read within 0.02 mm
icon = lambda L, what, rect=None: P.print(
    "printed_icon",
    [
        min(p[0] for q in L for p in q),
        Y(min(p[1] for q in L for p in q)),
        max(p[0] for q in L for p in q),
        Y(max(p[1] for q in L for p in q)),
    ],
    "TOPD",
    color=WHITE,
    icon=what,
    shows=what,
    outlines=[[[x, Y(s)] for x, s in q] for q in L],
)
icon(
    LOW,
    "scale of the low pass CUTOFF: a ring in six parts that grows from 0.4 mm at the right end to 1.6 mm at the left end, with an end mark",
)
icon(HIGH, "scale of the high pass CUTOFF: the same ring mirrored, thick at the right end")
icon(
    [
        [
            [397.67, 23.63],
            [397.31, 23.98],
            [400.81, 23.98],
            [400.81, 23.7],
            [401.61, 24.1],
            [400.81, 24.5],
            [400.81, 24.23],
            [398.11, 24.23],
            [398.88, 24.83],
            [399.18, 24.97],
            [399.51, 25.01],
            [399.51, 24.76],
            [400.21, 24.76],
            [400.21, 25.46],
            [399.51, 25.46],
            [399.51, 25.2],
            [399.19, 25.18],
            [398.88, 25.06],
            [398.11, 24.48],
            [397.7, 24.27],
            [397.44, 24.23],
            [396.54, 24.23],
            [396.44, 24.45],
            [396.25, 24.6],
            [395.93, 24.65],
            [395.67, 24.54],
            [395.5, 24.32],
            [395.46, 24.03],
            [395.57, 23.77],
            [395.79, 23.6],
            [396.01, 23.55],
            [396.25, 23.61],
            [396.44, 23.76],
            [396.54, 23.98],
            [396.95, 23.94],
            [397.22, 23.79],
            [397.71, 23.31],
            [397.99, 23.13],
            [398.39, 23.01],
            [398.97, 23.0],
            [399.1, 22.82],
            [399.31, 22.75],
            [399.49, 22.8],
            [399.65, 23.01],
            [399.65, 23.2],
            [399.49, 23.41],
            [399.2, 23.44],
            [399.07, 23.36],
            [398.97, 23.2],
            [398.43, 23.23],
            [398.07, 23.35],
        ]
    ],
    "USB sign",
)
icon(
    [
        [
            [388.98, 22.54],
            [389.14, 22.86],
            [388.75, 23.13],
            [388.48, 23.5],
            [388.35, 23.94],
            [388.35, 24.25],
            [388.47, 24.71],
            [388.64, 24.97],
            [388.98, 25.27],
            [389.26, 25.41],
            [389.72, 25.49],
            [390.18, 25.41],
            [390.58, 25.18],
            [390.79, 24.97],
            [390.96, 24.71],
            [391.09, 24.25],
            [391.05, 23.79],
            [390.95, 23.5],
            [390.78, 23.25],
            [390.56, 23.03],
            [390.3, 22.86],
            [390.45, 22.54],
            [390.94, 22.87],
            [391.27, 23.34],
            [391.44, 23.9],
            [391.45, 24.29],
            [391.36, 24.68],
            [391.19, 25.03],
            [390.95, 25.34],
            [390.48, 25.67],
            [389.92, 25.84],
            [389.52, 25.84],
            [389.13, 25.75],
            [388.63, 25.47],
            [388.36, 25.19],
            [388.15, 24.86],
            [387.99, 24.29],
            [387.99, 23.9],
            [388.08, 23.52],
            [388.25, 23.18],
            [388.5, 22.87],
        ],
        [[389.53, 21.98], [389.9, 21.98], [389.9, 24.08], [389.53, 24.08]],
    ],
    "power sign",
)
icon(
    [
        [
            [394.15, 60.91],
            [393.25, 60.91],
            [393.25, 60.25],
            [391.25, 61.05],
            [393.25, 61.85],
            [393.25, 61.19],
            [394.24, 61.19],
            [394.4, 61.23],
            [394.6, 61.37],
            [394.7, 61.5],
            [394.78, 61.73],
            [394.78, 61.9],
            [394.7, 62.13],
            [394.54, 62.32],
            [394.4, 62.4],
            [394.15, 62.45],
            [391.25, 62.45],
            [391.25, 62.72],
            [394.15, 62.72],
            [394.51, 62.65],
            [394.71, 62.53],
            [394.87, 62.37],
            [395.02, 62.06],
            [395.06, 61.82],
            [395.02, 61.58],
            [394.93, 61.36],
            [394.71, 61.1],
            [394.51, 60.99],
        ]
    ],
    "bent arrow to the left before BACK",
)
# words in the keys, on top of the caps
for w, idk, x0, x1, s0, s1, col, h in (
    ("TRACK", "pad_mode.track", 68.81, 80.93, 188.60, 191.45, "#ffffff", 1.47),
    ("MUTE", "pad_mode.mute", 107.77, 117.76, 188.60, 191.45, "#ffffff", 1.47),
    ("SLICE", "pad_mode.slice", 145.73, 155.85, 188.60, 191.45, "#ffffff", 1.47),
    ("SCALE", "pad_mode.scale", 182.94, 194.31, 188.60, 191.45, "#ffffff", 1.47),
    ("SCENE", "pattern.scene", 363.38, 375.36, 188.83, 191.58, "#ffffff", 1.47),
    ("PATTERN", "pattern.pattern", 398.96, 415.07, 188.83, 191.58, "#ffffff", 1.47),
    ("SHIFT", "transport.shift", 231.52, 241.38, 188.95, 191.45, DARK, 1.47),
    ("MODE", "strip.mode", 29.73, 40.47, 63.72, 66.46, "#e8e8ea", 1.56),
    ("HOLD", "strip.hold", 30.11, 40.09, 107.67, 110.54, "#ffffff", 1.59),
):
    P.text(w, Box(x0, x1, s0, s1, h=0.0, seen=h), color=col, on=idk, level=round(h + 0.02, 2))
for w, x0, x1, s0, s1 in (
    ("PITCH", 30.85, 39.72, 77.45, 79.82),
    ("REPEAT", 29.36, 41.59, 83.07, 85.44),
    ("USER1", 30.35, 39.84, 88.81, 91.19),
    ("USER2", 30.23, 40.22, 94.56, 96.93),
):
    P.text(
        w,
        Box(x0, x1, s0, s1, h=PLH, seen=PLH),
        color="#91ff49",
        on="plate",
        note="clear letters in the glossy plate, seen only when lit",
    )
# own neutral picture on the screen (not the maker's)
S0, S1, G = 62.02, 145.72, GLZ


def spr(kind, x0, s0, x1, s1, col, **kw):
    a, b = W_(x0, s0, G), W_(x1, s1, G)
    P.print(
        kind,
        [round(a[0], 2), round(a[1], 2), round(b[0], 2), round(b[1], 2)],
        "TOP",
        color=col,
        on="screen",
        shows=kw.pop("shows", "own example picture"),
        **kw,
    )


spr("printed_fill", 226.9, 62.4, 378.5, 69.6, "#20242a", corner_r=0.1)
spr("printed_fill", 230.0, 96.5, 375.5, 112.5, "#1c2530", corner_r=0.6)
spr("printed_fill", 230.0, 116.0, 375.5, 128.5, "#161b22", corner_r=0.6)
WAVE = [
    3.1,
    5.6,
    8.3,
    12.6,
    10.2,
    13.0,
    9.1,
    7.0,
    11.5,
    12.8,
    8.4,
    6.2,
    5.0,
    8.8,
    11.9,
    9.6,
    7.3,
    4.4,
    6.6,
    10.8,
    12.1,
    9.0,
    6.1,
    3.9,
    5.2,
    7.7,
    5.9,
    4.1,
    3.0,
    2.2,
]
for k, v in enumerate(WAVE):
    spr("printed_fill", 234.0 + 4.7 * k, 104.5 - v / 2, 236.6 + 4.7 * k, 104.5 + v / 2, "#3f86ff", corner_r=0.2)
for k in range(16):
    spr("printed_fill", 233.0 + 8.8 * k, 118.8, 239.6 + 8.8 * k, 125.7, "#35c46a" if k % 4 == 0 else "#2a3440", corner_r=0.4)
for w, x0, x1, s0, s1, col in (
    ("SOUND 01", 230.5, 247.5, 64.6, 67.2, "#e8eaee"),
    ("120.0", 352.0, 362.5, 64.6, 67.2, "#e8eaee"),
    ("BPM", 365.0, 372.5, 64.6, 67.2, "#8f98a3"),
    ("Kick One", 231.0, 254.0, 76.0, 81.0, "#ffffff"),
    ("SAMPLE", 231.0, 245.5, 87.5, 90.1, "#8f98a3"),
):
    P.text(w, Box(x0, x1, s0, s1, h=G), color=col, on="screen", note="own example text, not the maker's screen")
for i, (a, b) in enumerate((("PITCH", "0"), ("START", "0"), ("END", "99"), ("ATTACK", "2"), ("DECAY", "40"), ("LEVEL", "80"))):
    x = 236.21 + 26.6 * i
    P.text(a, Box(x - 5.0, x + 5.0, 132.6, 134.6, h=G), color="#8f98a3", on="screen", note="own example text over parameter knob")
    P.text(b, Box(x - 1.4 * len(b), x + 1.4 * len(b), 137.6, 141.4, h=G), color="#ffffff", on="screen", note="own example value")
P.brand([231.27, Y(33.13), 275.59, Y(47.86)], "TOP", "partner logo in handwriting with a line of small capitals below")
P.brand([288.58, Y(34.75), 351.26, Y(43.74)], "TOP", "maker logo")
P.brand([392.84, Y(136.14), 420.94, Y(142.01)], "TOP", "series logo")

# ---------------------------------------------------------------- 13. PRINT on the rear (x as on the top, z above the desk)
BAND = "#cfd1d3"
RT = lambda w, x0, x1, z0, z1, col=BAND, **kw: P.text(w, Box(x0, x1, z0, z1, "REAR", plan=False), face="rear", color=col, **kw)
for w, x0, x1, a, b in (
    ("LINK", 351.97, 373.47, 358.74, 366.70),
    ("MIDI", 285.23, 347.73, 312.84, 319.82),
    ("USB", 263.47, 282.97, 269.71, 276.72),
    ("INPUT", 192.27, 249.77, 216.41, 226.73),
    ("OUT 7-8", 152.77, 191.27, 165.05, 179.02),
    ("OUT 5-6", 114.77, 153.27, 127.09, 141.04),
    ("OUT 3-4", 76.77, 115.27, 88.94, 102.91),
    ("OUT 1-2 / MASTER", 38.77, 77.27, 42.13, 73.88),
    ("PHONES", 9.77, 29.27, 12.25, 26.74),
):
    P.print(
        "printed_frame",
        [round(x0 + 0.25, 2), 12.61, round(x1 - 0.25, 2), 47.62],
        "REARD",
        face="rear",
        color=BAND,
        line_mm=0.5,
        corner_r=2.0,
        title=w,
    )
    P.print(
        "printed_fill",
        [x0, 43.36, x1, 47.87],
        "REARD",
        face="rear",
        color=BAND,
        corner_r=2.2,
        shows="light title band, its lower corners are square",
    )
    P.print(
        "printed_fill",
        [x0, 43.36, x1, 45.4],
        "REARD",
        face="rear",
        color=BAND,
        corner_r=0.05,
        shows="lower half of the title band",
    )
    RT(w, a, b, 44.15, 46.8, DARK)
P.print(
    "printed_line",
    [210.78, 15.76, 211.28, 41.26],
    "REARD",
    face="rear",
    color=BAND,
    points=[[211.03, 15.76], [211.03, 41.26]],
    line_mm=0.5,
    shows="line between the inputs and the level knob",
)
for w, x0, x1, z0, z1 in (
    ("DC IN", 394.17, 403.26, 32.12, 34.79),
    ("12V", 391.68, 395.87, 14.60, 16.39),
    ("OUT / THRU", 322.41, 342.19, 37.1, 39.8),
    ("IN", 299.19, 302.25, 37.1, 39.8),
    ("R", 239.46, 241.58, 37.1, 39.8),
    ("L", 220.67, 222.46, 37.1, 39.8),
    ("(MONO)", 215.00, 228.07, 32.52, 35.86),
    ("LEVEL", 196.08, 207.09, 37.1, 39.8),
    ("MIN", 204.01, 208.77, 14.13, 16.14),
    ("MAX", 193.61, 199.62, 14.13, 16.14),
    ("8", 180.63, 182.37, 37.1, 39.8),
    ("7", 161.61, 163.39, 37.1, 39.8),
    ("6", 142.64, 144.36, 37.1, 39.8),
    ("5", 123.69, 125.41, 37.1, 39.8),
    ("4", 104.67, 106.43, 37.1, 39.8),
    ("3", 85.71, 87.43, 37.1, 39.8),
    ("2", 66.74, 68.45, 37.1, 39.8),
    ("1", 48.10, 49.19, 37.1, 39.8),
):
    RT(w, x0, x1, z0, z1)
rl = lambda pts, t, what: P.print(
    "printed_line",
    [
        round(min(p[0] for p in pts) - t / 2, 2),
        round(min(p[1] for p in pts) - t / 2, 2),
        round(max(p[0] for p in pts) + t / 2, 2),
        round(max(p[1] for p in pts) + t / 2, 2),
    ],
    "REARD",
    face="rear",
    color=BAND,
    points=[list(p) for p in pts],
    line_mm=t,
    shows=what,
)
rl([(204.6, 18.1), (205.6, 16.6)], 0.45, "MIN mark of the level knob")
rl([(198.6, 18.1), (197.6, 16.6)], 0.45, "MAX mark of the level knob")
for x, what in ((397.8, "diamond of the plus"), (404.44, "diamond of the minus")):
    rl([(x - 1.25, 15.5), (x, 16.75), (x + 1.25, 15.5), (x, 14.25), (x - 1.25, 15.5)], 0.15, what)
    rl([(x - 0.6, 15.5), (x + 0.6, 15.5)], 0.15, "bar of the plus or minus")
rl([(397.8, 14.9), (397.8, 16.1)], 0.15, "upright bar of the plus")
rl([(399.05, 15.5), (400.55, 15.5)], 0.15, "line from the plus to the middle dot: centre is positive")
rl([(402.05, 15.5), (403.2, 15.5)], 0.15, "line from the minus to the open ring")
P.print(
    "printed_dots",
    [400.54, 15.07, 401.4, 15.93],
    "REARD",
    face="rear",
    color=BAND,
    points=[[400.97, 15.5]],
    dot_mm=0.86,
    shows="middle dot",
)
P.print(
    "printed_arc",
    [399.86, 14.36, 402.12, 16.64],
    "REARD",
    face="rear",
    color=BAND,
    centre=[400.97, 15.5],
    r_outer=1.14,
    arcs=[dict(a0=-52, a1=232, w0=0.17, w1=0.17)],
    shows="open ring round the dot, open toward the plus",
)
P.print(
    "printed_arc",
    [379.75, 31.77, 382.78, 34.66],
    "REARD",
    face="rear",
    color=BAND,
    centre=[381.26, 33.29],
    r_outer=1.52,
    arcs=[dict(a0=22, a1=338, w0=0.32, w1=0.32)],
    shows="power sign: open ring",
)
rl([(381.26, 33.31), (381.26, 35.14)], 0.32, "power sign: bar")
P.print(
    "printed_icon",
    [31.9, 41.66, 36.14, 47.74],
    "REARD",
    face="rear",
    color=BAND,
    icon="padlock with a K",
    shows="padlock over the lock slot",
    outline=[
        [31.9, 41.66],
        [31.9, 45.52],
        [32.5, 45.52],
        [32.5, 46.22],
        [32.55, 46.62],
        [32.82, 47.15],
        [33.09, 47.42],
        [33.43, 47.62],
        [33.81, 47.72],
        [34.22, 47.72],
        [34.61, 47.62],
        [35.09, 47.29],
        [35.22, 47.15],
        [35.41, 46.81],
        [35.52, 46.43],
        [35.53, 45.52],
        [36.14, 45.52],
        [36.14, 41.66],
    ],
)
P.print(
    "printed_icon",
    [32.55, 42.14, 35.18, 47.07],
    "REARD",
    face="rear",
    color=DARK,
    icon="open parts of the padlock: the bow and the letter K",
    shows="open parts of the padlock: the bow and the letter K",
    outlines=[
        [
            [34.87, 46.22],
            [34.84, 46.45],
            [34.75, 46.65],
            [34.45, 46.95],
            [34.24, 47.04],
            [34.02, 47.07],
            [33.69, 46.99],
            [33.35, 46.73],
            [33.2, 46.44],
            [33.17, 45.52],
            [34.87, 45.52],
        ],
        [
            [35.18, 44.7],
            [35.1, 44.95],
            [34.95, 45.03],
            [34.66, 45.0],
            [34.52, 44.81],
            [34.52, 42.37],
            [34.62, 42.2],
            [34.79, 42.14],
            [35.07, 42.2],
            [35.17, 42.37],
        ],
        [
            [33.15, 44.92],
            [33.04, 45.02],
            [32.78, 45.03],
            [32.61, 44.9],
            [32.56, 44.76],
            [32.62, 44.51],
            [33.4, 43.61],
            [32.56, 42.58],
            [32.59, 42.31],
            [32.83, 42.15],
            [32.96, 42.15],
            [33.13, 42.25],
            [34.22, 43.59],
        ],
    ],
)
P.brand([377.69, 40.71, 419.54, 46.49], "REARD", "maker logo", face="rear")

# ---------------------------------------------------------------- 14. SPARE PARTS SHOP
SHOP = "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-toraiz-synth/djs-sampler-spare-parts/pioneer-toraiz-sp-16-spare-parts-sp16/"
pic = lambda end: next(r["url"] for r in P.saved if end in r["file"])
for parts, num, end, shows in (
    ("knob_filter", "DAA1256", "rotary-sw-knob-hm-3", "metal knob with its white line, from the front and above"),
    ("knob_level", "DAA1369", "DAA1369", "knob of the rear"),
    ("dc_in", "DKN1649", "DKN1649", "DC socket"),
    ("usb_b", "DKN1237", "usb-b-port-jack", "USB B socket"),
    ("jack", "DKN1622", "jack-headphone-6-35mm", "jack socket, headphones"),
    ("link", "AKN7115", "jack-link-ja902", "network socket in its shield"),
    ("display", "DSX1128", "touch-screen-2", "touch panel"),
    ("display", "CWX4352", "tft-main-lcd", "TFT display, also used in the CDJ-900nexus"),
    ("screw_b8", "BBZ30P080FTB", "screw-45", "screw"),
    ("screw_b6", "BBZ30P060FTB", "screw-42", "screw"),
    ("screw_p10", "BPZ30P100FTB", "screw-48", "screw"),
    ("screw_lip", "DBA1290", "2272_2632316", "flat black screw"),
    ("jack_nut", "NKX2FNI", "nut-steel-9", "hexagon nut M12"),
    ("adaptor", "DWR1553", "DWR1553", "mains adaptor"),
):
    P.spare(parts, num, pic(end), SHOP, shows)

# ---------------------------------------------------------------- 15. PROOF AND WORDS
P.check("width over both end cheeks: service drawing (sheet 424.49 + 2 x 6.0)", 436.49, 436.5, "SPEC", 0.3)
P.check("width: maker's rear line drawing between the real edges", 436.61, 436.5, "SPEC", 0.3)
P.check("height, desk to the top of the metal knobs", 74.39, 74.3, "SPEC", 0.3)
P.check("depth, front of the cheeks to the tip of the cable hook", 260.93, 261.2, "SPEC", 0.3)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight render, square onto the 4 degree panel")
for k in ("angle", "bonf", "mleft", "mright", "bonr", "bonr2", "leftl", "bag", "below", "rrear"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json")
P.materials = [
    dict(
        part="control panel sheet: top, rear wall, front face", material="1 mm sheet metal", finish=SHEET, color=BLACK, src="GTOP"
    ),
    dict(part="end cheeks", material="moulded plastic", finish="fine matt grain", color=PLASTIC, src="LCHEEK"),
    dict(part="bottom cover", material="moulded plastic", finish="fine matt grain", color="#1d1d1f", src="BELOW"),
    dict(part="filter knobs", material="metal", finish="vertical grain, spun top", color="#77777a", src="GFILT"),
    dict(part="other knobs", material="moulded plastic", finish="satin black", color="#1b1b1d", src="BONE"),
    dict(part="pads", material="silicone rubber", finish="matt milky white, RGB from below", color="#e4e8ea", src="GTOP"),
    dict(
        part="step and bar keys",
        material="clear plastic over a white plate",
        finish="glossy, RGB from below",
        color="#dfe3e4",
        src="STEPS",
    ),
    dict(
        part="mode and transport keys",
        material="frosted plastic with black print",
        finish="grey-green when unlit",
        color=FROST,
        src="GTOP",
    ),
    dict(part="MODE plate", material="glossy black plastic", finish="mirror gloss", color="#050506", src="GSTRIP"),
    dict(part="frames of screen and strip", material="moulded plastic", finish="satin black", color="#17171a", src="BONS"),
    dict(part="print", material="screen print", finish="matt grey-white", color=WHITE, src="TOP"),
    dict(part="jack rings", material="gold plated", finish="polished", color="#d2a044", src="BONR2"),
]
P.specs = dict(
    power="DC 12 V, 2 A, from the supplied adaptor (100 to 240 V, 0.9 A in, 12 V 3 A out)",
    weight_kg=pub(3.2, "SPEC"),
    screen="7 inch colour touch display",
    sampling_rate_khz=pub(44.1, "SPEC"),
    a_d_bits=pub(24, "SPEC"),
    d_a_bits=pub(32, "SPEC"),
    pads=pub(16, "TOPD"),
    step_keys=pub(16, "TOPD"),
    usb_slot="USB A, 5 V 500 mA",
)
P.extra["inside"] = [
    dict(name=n, part_no=k, where=w)
    for n, k, w in (
        ("Main board assembly", "DWX3864", "right part of the tray, carries DC, power, LINK, MIDI and USB B"),
        ("IO board assembly", "DWX3865", "left part of the tray, carries ten jacks and the INPUT LEVEL pot"),
        ("MAIN OUT board", "DWX3866", "on its bracket in the rear left corner, with PHONES"),
        ("USB A board", "DWX3868", "upright under the USB slot"),
        ("Pad board", "DWX3869", "under the pads"),
        ("Step key boards", "DWX3870, DWX3871", "under the step keys"),
        ("Bar key board", "DWX3872", "under the bar keys"),
        ("Rotary board", "DWX3873", "under the rotary selector"),
        ("Parameter board", "DWX3874", "under the six parameter knobs"),
        ("Filter board", "DWX3875", "under the filter knobs"),
        ("Standby board", "DWX3876", "under BACK, HOME and USB STOP"),
        ("Mode board", "DWX3878", "under MODE and HOLD"),
        ("LCD assembly", "DWX3867", "behind the screen"),
        ("Inner frame (stay)", "DEA1060", "moulded and metal frame under the whole panel, its rims show round the keys"),
        ("Rubber sheets", "DEB2033, DEB2037, DEB2039", "steps, pads, bars"),
        ("Touch strip sensor", "DEC3664", "under the film DEC3662"),
        ("Shield cases of the MIDI sockets", "DNH2736", "on the main board"),
        ("Shields of the jacks", "DNF1875", "on the IO board"),
        ("Heat sheet", "DEB2040", "between processor and tray"),
        ("Small bracket", "DNF1993", "between tray and panel, right side"),
        ("Stays", "DNF1985, DNF1986, DNF1987, DNF1988, DNF1989", "brackets of the boards"),
        ("Flat cables", "DDD1753 to DDD1765, DDD1533", "between the boards"),
        ("Board screws", "BPZ30P080FNI, BBZ30P060FTB", "inside"),
    )
]
P.io = [
    dict(panel="top", what="USB type A under a door, 5 V 500 mA", count=1),
    dict(panel="rear", what="PHONES 6.3 mm stereo jack", count=1),
    dict(panel="rear", what="OUT 1-2 / MASTER, 6.3 mm TS", count=2),
    dict(panel="rear", what="OUT 3 to 8, 6.3 mm TS", count=6),
    dict(panel="rear", what="INPUT L (MONO) and R, 6.3 mm TS", count=2),
    dict(panel="rear", what="INPUT LEVEL knob", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MIDI IN and MIDI OUT / THRU, 5 pin DIN", count=2),
    dict(panel="rear", what="LINK, RJ45 100 Base-TX", count=1),
    dict(panel="rear", what="DC IN 12 V, centre positive", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="rear", what="Kensington security slot", count=1),
    dict(panel="rear", what="cable hook", count=1),
]
P.gaps = [
    "Inside: no photo of an opened unit was found; boards and brackets are known from the service manual with part numbers and exact line views, see 'inside'.",
    "Bottom: two photos of used units; screws and print have +-0.5 mm, the depth of the 15 screw holes and the wall of the cover are estimated.",
    "Front: no straight picture of the front; the front face has no print and no opening, its height and lean come from the exact side line of the service drawing.",
    "How far the jack noses, DC socket and power button stand out of the rear wall is only known from pictures at an angle (+-1 mm).",
    "The maker's older data sheets give 437.2 mm width; the quick start guide says 436.5, and the service drawing agrees with 436.5 between the real edges.",
    "Manual p.7 has some pieces misplaced by up to 0.8 mm (step keys, some knobs): places were taken from the service drawing, which agrees with the straight render within 0.05 mm.",
    "Thickness of the two cushion strips and their exact place in the joint are not stated; they are hidden.",
    "Size of the mains adaptor: only photos without a scale.",
    "Metal of the panel sheet and of the filter knobs: not stated.",
    "Pixel count of the screen: not stated.",
]
P.brief = dict(
    summary="A flat black desk sampler: one brushed black sheet that leans 4 degrees toward the player between two plastic end cheeks, 16 square pads left, a 7 inch touch screen right, a row of 16 clear step keys along the front, a sunk touch strip at the left edge and all sockets in the rear wall.",
    start_from="TORAIZ AS-1 shares the cheek style and the DIN sockets; TORAIZ SQUID shares the pads and step layout idea.",
    new_shapes=[
        "Sheet bent over front and rear with one long lean",
        "Sunk strip bay with glossy MODE plate and mitred frame",
        "Screen 2.75 mm below the panel inside four slopes",
        "Arched clear step and bar keys with white plate",
        "Knob DAA1256 in metal with 12 flutes and white line",
        "Skirted knobs DAA1358 and DAA1370",
        "Rotary selector in a dish",
        "USB slot with folding door",
        "Cable hook with two windows",
    ],
    build_order=[
        "Bottom cover with bosses, ribs, feet and screws",
        "Sheet: rear wall with openings, top with openings, front face",
        "End cheeks with screws",
        "Frames of the screen, strip, USB slot and rotary dish",
        "Glass, film, MODE plate, lamps",
        "Pads, keys, step keys with frames",
        "Knobs",
        "Sockets, hook, rear screws",
        "Print on top and rear",
    ],
)
P.play = [
    "MAIN OUT: level of OUT 1-2 and PHONES.",
    "DRIVE, LOW PASS CUTOFF, RESONANCE, HIGH PASS CUTOFF: the analog filters, 300 degree pots with a white line; ACTIVE switches them on (red lamp); OVER lights when the sound is too loud.",
    "Pads: play samples, tracks, slices or scales, they feel how hard they are hit; TRACK, MUTE, SLICE, SCALE choose the mode.",
    "Six parameter knobs: endless encoders under the screen; each changes the value that stands over it.",
    "Rotary selector: turn to choose, press to enter; BACK one step back, HOME the first page. The screen reacts to touch.",
    "Step keys 1 to 16: set triggers of the pattern; with SCENE or PATTERN held they choose one of 16.",
    "Bar keys 1 to 4 choose the bar that is shown, the green lamps show the bar that plays.",
    "REC, STOP, PLAY: record, stop, play or pause; SHIFT held: second function of the next key.",
    "Touch strip: MODE steps through PITCH, REPEAT, USER1, USER2 (yellow-green words), HOLD keeps the effect, eight blue bars show the value.",
    "USB slot under a door for samples; USB STOP: hold until the bar stops flashing, then take the device out; WAKE UP ends standby.",
    "Rear: power button, INPUT LEVEL for the two inputs.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
