"""Casio XW-DJ1 Trackformer packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/casio-xw-dj1/ (see sources.json) and the measure kit.

Axes: x runs along the unit from the narrow fader end (0) to the socket side (344.7), y from the long side of the "left scratch" half (0) to the long side
of the "right scratch" half (232). The lettering of the control panel reads upright this way. The unit is a mirror image of itself about y = 116.
"""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "casio-xw-dj1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source("TOP", "manualsdir_doc008.png", title="User's guide EN-6: top view drawing, without the numbers", tag="drw", tol=0.3)
P.source(
    "REAR_D",
    "manualsdir_doc011.png",
    title="User's guide EN-9: socket side, underside and holder drawings, without the numbers",
    tag="drw",
    tol=0.3,
)
P.source("LIST", "manualsdir_9.png", title="User's guide EN-7: list of the numbered controls")
P.source("BATT", "manualsdir_14.png", title="User's guide: battery cover and cells")
P.source("SPEC", "manualsdir_21.png", title="User's guide EN-19: specifications")
P.source(
    "B_TOP",
    "googleapis_Casio_XW-DJ1_07-2048x1229.jpg",
    title="Bonedo test of a real unit: whole top, 2048 px",
    tag="photo",
    tol=0.25,
)
P.source(
    "B_JACK",
    "googleapis_Casio_XW-DJ1_09-2048x1229.jpg",
    title="Bonedo test: whole top from the socket side, 2048 px",
    tag="photo",
    tol=0.25,
)
P.source(
    "B_PANEL",
    "googleapis_Casio_XW-DJ1_10-2048x1228.jpg",
    title="Bonedo test: arms, control panel, faders and knobs from close up",
    tag="photo",
    tol=0.2,
)
P.source(
    "B_PLATTER",
    "googleapis_Casio_XW-DJ1_11-2048x1229.jpg",
    title="Bonedo test: platter, ring keys and hub screws from close up",
    tag="photo",
    tol=0.2,
)
P.source(
    "B_REAR",
    "googleapis_Casio_XW-DJ1_12-2048x1229.jpg",
    title="Bonedo test: socket side straight on, 2048 px",
    tag="photo",
    tol=0.3,
)
P.source("B_HOLD", "bonedo_Casio_XW-DJ1_15.jpg", title="Bonedo test: with the holder and a phone", tag="photo", tol=0.4)
P.source("B_BOX", "bonedo_Casio_XW-DJ1_06-2048x1229.jpg", title="Bonedo test: everything in the box")
P.source(
    "MAKER", "audiofanzine_casio-xw-dj1-230877.jpg", title="Maker picture, low from the narrow end, 1355 px", tag="photo", tol=0.4
)
P.source(
    "MAKER2",
    "yimg_i-img1200x901-17893965308294edi1k228.jpg",
    title="Maker picture from above at an angle, 1200 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "BAX",
    "bax-shop_1496232336Casio_XW-DJ1_Trackformer_DJ_controller_front.jpg",
    title="Bax Music: maker picture with the keys lit red",
)
P.source(
    "U_TOP",
    "yimg_i-img1200x1200-178394014493659t4o0k4382.jpg",
    title="Used unit straight from above, 1200 px",
    tag="photo",
    tol=0.2,
)
P.source(
    "U_SIDE",
    "yimg_i-img1200x1200-17839401452419dbz1ec4382.jpg",
    title="Used unit straight on the long side at y 0, 1200 px",
    tag="photo",
    tol=0.6,
)
P.source(
    "U_END",
    "yimg_i-img1200x1200-17839401453351vhiha74382.jpg",
    title="Used unit straight on the narrow end, 1200 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "U_UNDER",
    "yimg_i-img1200x1200-17839401454406o4u9rx4382.jpg",
    title="Used unit: whole underside straight on, 1200 px",
    tag="photo",
    tol=0.8,
)
P.source(
    "U_KEYS", "yimg_i-img1200x1200-17839401456366s0x9gy4382.jpg", title="Used unit: panel keys and a fader cap from close up"
)
P.source(
    "U_KNOBS",
    "yimg_i-img1200x1200-17839401457326cftqvb4382.jpg",
    title="Used unit: two knobs and ring keys from close up",
    tag="photo",
    tol=0.3,
)
P.source(
    "U_RING",
    "yimg_i-img1200x1200-178394014582870i7u7c4382.jpg",
    title="Used unit: platter ring, grooves, line and gap from close up",
    tag="photo",
    tol=0.3,
)
P.source(
    "V_UNDER", "yimg_i-img1200x1200-179809132472102buhrn34.jpg", title="Second used unit: underside at an angle, battery bay open"
)
P.source(
    "V_LABEL",
    "yimg_i-img1200x1200-17980913257354j1oh6h35.jpg",
    title="Second used unit: rating label and battery bay from close up",
)
P.source(
    "V_HUB", "yimg_i-img1200x1200-17980913255403aaeuoy34.jpg", title="Second used unit: hub, screws and ring keys from close up"
)
P.source(
    "V_ADAPT", "yimg_i-img1200x1200-17980913249327d81evw198.jpg", title="Second used unit: adaptor AD-A12150LW and mains cable"
)
P.source("W_BATT", "yimg_i-img1066x1200-17860065131968pwswio129178.jpg", title="Third used unit: battery bay open and closed")
P.source("W_LABEL", "yimg_i-img1200x674-17860065249036ejaceg8191.jpg", title="Third used unit: rating label from close up")
P.source("W_CABLE", "yimg_i-img1067x1200-17860065429857q46pao33.jpg", title="Third used unit: cables, adaptor and box")
P.source(
    "X_HOLD",
    "yimg_i-img1200x898-17935224564408tnz0lq34.jpg",
    title="Fourth used unit from above, holder, iOS cable and adaptor beside it",
    tag="photo",
    tol=5,
)

d = lambda v, src, how, tol=0.3: drw(v, src, how, tol)
ph = lambda v, src, how, tol=0.25: photo(v, src, how, tol)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(344.7, "SPEC"), pub(232.0, "SPEC")
HOW8 = "plane sweep over eight pictures solved together: the height at which the printed words lie on each other"
H = ph(52.4, "B_TOP+B_JACK+B_PANEL+U_TOP", "flat top of the two arms, where the faders and knobs stand; " + HOW8, 0.3)
H0 = 52.4
FOOT = d(4.8, "REAR_D", "underside above the desk = visible height of the feet", 0.3)
CX, CY = 172.35, 116.0
C = (228.7, 116.0)  # centre of the round end
ZP = ph(49.85, "B_TOP+B_JACK+B_PANEL+U_TOP", "sunk control panel; " + HOW8, 0.3)
ZJ = ph(43.7, "REAR_D+U_SIDE+U_END", "seam between the gloss top shell and the lower case", 0.3)
ZT = ph(57.1, "B_TOP+B_JACK+B_PLATTER+U_TOP", "flat of the platter: circle fits in five pictures give 57.0 to 57.6", 0.35)
cone = lambda r: 55.75 - (r - 94.5) * 0.1245  # surface of the ring that carries the 16 keys
P.identity = dict(
    brand="Casio",
    model="XW-DJ1",
    maker="Casio Computer Co., Ltd.",
    category="controller",
    decks=1,
    mixer_channels=0,
    year_released=est(
        2015,
        "press launch pictures of 4 August 2015 (Mynavi) and the serial numbers 0V3ADH15…; no year on the guide pages read",
        1,
    ),
    status="discontinued",
    naming='Show as "in the style of a round one-platter tablet DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(
        116.0,
        "TOP",
        "the socket end is a half circle; the narrow end is a fork with two pointed legs, see the outline in the case pieces",
    ),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(66.8, "SPEC", "desk to the top of a knob"),
        weight_kg=pub(1.1, "SPEC", "without batteries"),
    ),
    measured=dict(
        overall_height_mm=d(66.65, "REAR_D", "top of the knobs", 0.3),
        round_end_centre_x_mm=d(228.7, "TOP", "circle fit, residual 0.1 mm", 0.1),
        round_end_radius_mm=d(116.0, "TOP", "circle fit, residual 0.1 mm", 0.1),
        arm_edge_angle_deg=d(19.84, "TOP", "each arm runs as a straight tangent from the round end to its tip at (1.5, 75)", 0.3),
        control_panel_mm=ZP,
        ring_inner_edge_mm=ph(56.05, "B_TOP+B_JACK+B_PLATTER+U_TOP", "ring surface at the platter gap", 0.3),
        ring_outer_edge_mm=d(53.0, "REAR_D", "ring surface at its rounded outer edge", 0.3),
        platter_mm=ZT,
        seam_mm=ZJ,
        layers=[
            dict(what="feet", z0=0.0, z1=4.8),
            dict(what="battery and speaker tub, round end, two front legs", z0=4.8, z1=27.0),
            dict(what="skirt all round with a shelf behind it", z0=27.0, z1=43.7),
            dict(what="gloss top shell", z0=43.7, z1=52.4),
            dict(what="ring, sloping 7.1 degrees up to the platter", z0=53.0, z1=56.05),
            dict(what="platter", z0=53.0, z1=57.1),
        ],
    ),
    feet=dict(count=4, dia_mm=11.1, centres_mm=[[273.8, 36.0], [273.8, 196.0], [38.7, 78.0], [38.7, 154.0]]),
    engine=dict(
        body_color="#2e2f31",
        face_color="#17191a",
        top_color="#17191a",
        legend_color="#eef0f0",
        top_roughness=0.12,
        top_metalness=0.0,
        outline="teardrop: half circle R 116 at the socket end, straight sides to a fork 0 to 86.7 and 145.3 to 232 in y at the narrow end, notch between them to x 11.6",
    ),
    note="The top is level. The unit is mirror symmetric about y = 116; only lettering, slider labels and sockets differ.",
)
P.materials = [
    dict(
        part="top shell", material="ABS (est)", finish="piano black, high gloss, scratches easily", color="#17191a", src="B_PANEL"
    ),
    dict(part="lower case", material="ABS (est)", finish="fine leather-like texture, matt", color="#2e2f31", src="B_REAR"),
    dict(
        part="platter",
        material="aluminium (est)",
        finish="black coat with fine grooves, bare brushed rings and line",
        color="#1f2022",
        src="U_RING",
    ),
    dict(
        part="keys",
        material="translucent silicone or plastic (est)",
        finish="milky, satin; old units turn yellow",
        color="#dcdfe2",
        src="B_TOP",
    ),
    dict(part="knobs and fader caps", material="plastic, silver paint", finish="satin metallic", color="#c6c7c6", src="B_PANEL"),
]
P.specs = dict(
    power="6 AA cells or 12 V adaptor AD-A12150LW, 12 V 18 W",
    speaker="one 6 cm speaker, 2.0 W, in the underside",
    weight_kg=pub(1.1, "SPEC", "without batteries"),
    connection="USB to a computer, mini DIN with the Lightning cable to an iPhone or iPad",
    platter="turns; the ring key pair A and B stands at the arm side",
    included="Lightning to mini DIN cable, AC adaptor, iPhone holder, user's guide",
)
P.io = [
    dict(panel="right", what="USB type B", count=1),
    dict(panel="right", what="iOS cable, 8-pin mini DIN", count=1),
    dict(panel="right", what="speaker on/off slide switch", count=1),
    dict(panel="right", what="master out R and L, RCA", count=2),
    dict(panel="right", what="phones, 3.5 mm stereo jack", count=1),
    dict(panel="right", what="DC 12 V", count=1),
]
P.check("width of the top drawing, scaled by its depth", 344.9, 344.7, "SPEC", 0.5)
P.check("depth of the socket-side drawing, scaled with the same page's underside", 232.2, 232.0, "SPEC", 0.5)
P.check("height, desk to knob top, on the socket-side drawing", 66.65, 66.8, "SPEC", 0.6)
P.check("height, desk to knob top, three solved pictures", 66.6, 66.8, "SPEC", 1.0)
P.check("overall length on the used unit's side picture", 344.7, 344.7, "SPEC", 0.5)

# ---- 3. shapes ---------------------------------------------------------------------------------------------------------------
r3 = lambda v: round(float(v), 3)
rel = lambda pts: [[r3(a - CX), r3(b - CY)] for a, b in pts]
flip = lambda pts: [[a, r3(-b)] for a, b in pts]


def arc(cx, cy, r, a0, a1, n):
    return [
        [r3(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), r3(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


SIN, COS = 41 / 120.81, 0.0  # direction square to an arm's edge, see below
ANG = math.degrees(math.asin(0.3394))  # 19.84
FX, FY = C[0] - 116 * 0.3394, C[1] - 116 * 0.9406  # where the arm's edge touches the round end


def arm(pts, side, z=0.0, **k):
    """a section [distance inward from the arm's outer edge, height] pulled along that arm. side 1: the arm at y 0, -1: its mirror image"""
    return dict(pts=pts, d=560.0, turn=r3(side * (90 - ANG)), at=[r3(FX - CX), r3(side * (FY - CY)), z], **k)


def xz(pts, dd=400.0, z=0.0, **k):
    return dict(pts=[[r3(a - CX), b] for a, b in pts], d=dd, at=[0, 0, z], **k)


def yz(pts, x0, x1, z=0.0, **k):
    """section in y and height, pulled from x0 to x1"""
    return dict(pts=[[r3(a - CY), b] for a, b in pts], d=r3(x1 - x0), turn=90, at=[r3((x0 + x1) / 2 - CX), 0, z], **k)


def block(x0, x1, y0, y1, z0, z1, **k):
    return dict(box=[r3(x1 - x0), r3(y1 - y0), r3(z1 - z0)], at=[r3((x0 + x1) / 2 - CX), r3((y0 + y1) / 2 - CY), z0], **k)


AT = [r3(C[0] - CX), 0, 0]
DARK = "#0b0b0c"
SKIRT = [[0, 43.7], [1.5, 35], [2.7, 31], [4.5, 27], [7.3, 26.8], [9.8, 28.6], [125, 28.6], [125, 43.7]]
LEG = [[0, 43.7], [1.5, 35], [2.7, 31], [4.5, 25], [7.2, 8], [8.2, 5.8], [9.6, 4.8], [70, 4.8], [70, 43.7]]
# plan of one side of the body up to the line from the ring's centre to the point where the straight edge touches the round end
RAD = lambda s, m, r: [r3(C[0] + m - 0.3394 * r - CX), r3(s * -0.9406 * r)]
ROUNDXY = lambda m: dict(
    xy=[[r3(C[0] + m - CX), 0], RAD(1, m, 150), [r3(360 - CX), -141.0], [r3(360 - CX), 141.0], RAD(-1, m, 150)], h=60
)
half = lambda s, m=0.5: dict(
    xy=[
        [r3(-1 - CX), s * -140.0],
        [r3(-1 - CX), s * -29.3],
        [r3(12.6 - CX), s * -29.3],
        [r3(12.6 - CX), s * 0.5],
        RAD(s, m, 0),
        RAD(s, m, 150),
    ],
    h=60,
)
legs = lambda s: dict(
    xy=[[r3(-1 - CX), s * -140.0], [r3(-1 - CX), s * -29.3], [r3(70 - CX), s * -29.3], [r3(70 - CX), s * -140.0]], h=60
)
TIP = [[0, 43.7], [3.6, 27.4], [3.8, 20], [400, 20], [400, 43.7]]
LEGSIDE = [
    [0, 43.7],
    [3.6, 27.4],
    [7.9, 11.8],
    [10.8, 7.5],
    [13, 5.5],
    [15.5, 4.8],
    [43, 4.8],
    [46, 6.0],
    [47.8, 9],
    [51.9, 19.7],
    [56, 25.5],
    [62, 28.8],
    [62, 43.7],
]
WEDGE = [[24, 30], [24, 28.7], [27, 27.4], [29, 25], [41.5, 6.8], [45, 4.8], [230, 4.8], [230, 30]]
NOSE = [[71.5, 30], [71.5, 27.9], [74, 26.5], [99, 7], [101.5, 5.3], [105, 4.8], [228.7, 4.8], [228.7, 30]]
GRIP = [
    [120, 43.7],
    [120, 28.5],
    [232, 28.5],
    [239, 25.2],
    [244, 22.6],
    [249.5, 19.6],
    [255, 14.6],
    [259.5, 9.8],
    [263, 6.2],
    [266, 4.8],
    [350, 4.8],
    [350, 43.7],
]
ROUND = [[0, 4.85], [92.5, 4.85], [98, 6.5], [103, 10], [106, 14.5], [111, 25], [113.3, 31], [114.5, 35], [116, 43.7], [0, 43.7]]
BAY = [
    (180.2, 34.8),
    (178.8, 30),
    (172.7, 10.4),
    (170, 7),
    (168.5, 3),
    (63.5, 3),
    (62, 7),
    (59.3, 10.4),
    (53.2, 30),
    (51.8, 34.8),
]
SLOTY = [98.3 + 3.92 * i for i in range(10)]
HOLD = [(264.75, 13.1), (279.4, 13.1)]
SCREWS = [
    ("rear_a", 296.5, 48.0, 22.0),
    ("rear_b", 296.5, 184.0, 22.0),
    ("mid_a", 192.0, 27.3, 30.6),
    ("mid_b", 192.0, 204.7, 30.6),
    ("front_a", 100.8, 55.0, 30.6),
    ("front_b", 100.8, 177.0, 30.6),
    ("front_c", 22.35, 116.0, 30.0),
]


def holder_slot(x, w, s):
    f = math.asin((x - C[0]) / 116.0)
    return dict(
        box=[w, 20.0, 9.5],
        r=1.0,
        at=[r3(C[0] + 112 * math.sin(f) - CX), r3(s * -112 * math.cos(f)), 28.2],
        turn=r3(s * math.degrees(f)),
        cut=True,
        colour=DARK,
    )


CASE = (
    [
        dict(
            rz=[[105.5, 28.5], [106, 28.5], [108.6, 26.4], [111.4, 26.4], [112.8, 29.8], [112, 32], [105.5, 32], [105.5, 28.5]],
            at=AT,
            within=[ROUNDXY(-0.4), xz([[100, 0], [233, 0], [233, 60], [100, 60]])],
        ),
        arm(SKIRT, 1, within=[half(1), xz(TIP)]),
        arm(SKIRT, -1, within=[half(-1), xz(TIP)]),
        block(11.6, 100, 86.8, 145.2, 27.8, 43.6),
        arm(LEG, 1, within=[legs(1), xz(LEGSIDE)]),
        arm(LEG, -1, within=[legs(-1), xz(LEGSIDE)]),
        dict(
            rz=[[0, 4.83], [71, 4.83], [74.5, 6.8], [87, 25], [89, 27.4], [92, 28.7], [92, 30], [0, 30]],
            at=AT,
            within=[ROUNDXY(-0.4), xz([[140, 0], [262, 0], [262, 40], [140, 40]])],
        ),
        arm(WEDGE, 1, within=[half(1, 0.3), xz(NOSE)]),
        arm(WEDGE, -1, within=[half(-1, 0.3), xz(NOSE)]),
        dict(rz=ROUND, at=AT, within=[ROUNDXY(-0.4), xz(GRIP)]),
    ]
    + [yz(BAY, 321.6, 352, cut=True)]
    + [holder_slot(x, w, s) for x, w in HOLD for s in (1, -1)]
    + [
        dict(cyl=[8.8 if n[:4] == "rear" else 6.8, r3(z)], at=[r3(x - CX), r3(y - CY), 0], cut=True, colour=DARK)
        for n, x, y, z in SCREWS
    ]
    + [xz([[106.5, 8.6], [157.5, 8.6], [157.5, 26.5], [84, 26.5]], 46, cut=True, colour=DARK)]
    + [block(84.5, 159.0, y - 0.95, y + 0.95, -1, 24, cut=True, colour=DARK) for y in SLOTY]
    + [
        block(170.9, 234.6, 69.9, 162.1, -1, 21.5, cut=True, colour=DARK),
        block(234, 248.6, 102.9, 129.1, -1, 8.2, cut=True, colour=DARK),
    ]
)
# the seventh screw sits in the notch end of the body, whose underside is at 27.8
P.part(
    "lower_case",
    "Lower case with legs, tub and grips",
    "chassis",
    dict(w=W, d=D, h=ph(38.9, "REAR_D+U_SIDE", "underside 4.8 to the seam at 43.7 above the desk", 0.4)),
    dims=dict(
        side_wall_inset_z35=d(1.5, "REAR_D", "how far the wall has moved in at 35 above the desk", 0.2),
        side_wall_inset_z31=d(2.7, "REAR_D", "at 31", 0.2),
        side_wall_inset_z25=d(5.0, "REAR_D", "at 25", 0.3),
        side_wall_inset_z14=d(10.0, "REAR_D", "at 14.5, round end only", 0.3),
        side_wall_inset_bottom=d(23.5, "REAR_D", "where the round end meets the flat underside", 0.5),
        skirt_lower_edge_z=ph(26.8, "U_SIDE", "lower edge of the skirt along arms and middle", 0.7),
        shelf_z=est(
            28.6,
            "shelf behind the skirt edge: seen as a hollow about 2 deep on the underside pictures, its floor is not visible from the side",
            1.5,
        ),
        tub_flat_z=d(4.8, "REAR_D", "flat bottom of the tub", 0.3),
        tub_front_x_bottom=d(103, "REAR_D", "front slope of the tub, lower edge", 1.0),
        tub_front_x_top=d(71.5, "REAR_D", "front slope of the tub, upper edge", 1.0),
        grip_x0=d(232, "REAR_D", "start of the hand grip hollow on both long sides", 0.6),
        grip_x1=d(265.5, "REAR_D", "end of the hollow", 0.6),
        leg_inner_y=d(86.7, "REAR_D", "inner face of the leg at y 0 side; the other is its mirror image at 145.3", 0.3),
        leg_foot_x0=ph(15, "U_SIDE", "flat under the leg", 1.0),
        leg_foot_x1=ph(43, "U_SIDE", "flat under the leg", 1.0),
        notch_wall_x=d(11.6, "TOP", "front wall of the body between the legs", 0.4),
        notch_underside_z=ph(27.8, "U_END", "lower edge of that wall", 0.4),
        socket_bay_wall_x=d(321.6, "REAR_D", "flat wall that carries the sockets", 0.5),
        socket_bay_y0=d(52, "REAR_D", "bay at its upper edge", 0.5),
        socket_bay_y1=d(180, "REAR_D", "bay at its upper edge", 0.5),
        socket_bay_top_z=d(35.0, "REAR_D", "upper edge of the bay in the curved wall", 0.4),
        holder_slot_w=d(13.1, "REAR_D", "each of the four holder slots, along the wall", 0.4),
        holder_slot_h=d(9.5, "REAR_D", "28.2 to 37.7 above the desk", 0.3),
        holder_slot_depth=est(10, "dark on every picture, the prongs of the holder are about 40 long but bend", 4),
        speaker_slot_w=d(1.9, "REAR_D", "each of ten slots", 0.3),
        speaker_slot_l=d(74.5, "REAR_D", "x 84.5 to 159, they run on up the front slope of the tub", 0.4),
        speaker_slot_pitch=d(3.92, "REAR_D", "first at y 98.3, last at 133.6", 0.1),
        battery_bay_w=d(63.5, "REAR_D", "opening along x", 0.4),
        battery_bay_d=d(92, "REAR_D", "opening along y", 0.4),
        battery_bay_depth=est(16.7, "AA cells are 14.5 thick and lie below the cover", 1.5),
        screw_well_dia_deep=ph(8.8, "U_UNDER", "two deep wells near the sockets", 0.4),
        screw_well_dia=ph(6.8, "U_UNDER", "five shallow wells", 0.4),
        wall=est(2.5, "usual wall of a moulded case, not visible", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        base="desk; x from the middle of the unit, y from its middle toward y 232",
        c="drw",
        src="REAR_D+U_SIDE+U_END+U_UNDER",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2e2f31",
    finish="fine leather-like texture, matt",
    detail=[
        "Seen from above a teardrop: half circle at the sockets, straight sides, and at the narrow end a fork of two pointed tips with a notch 11.6 deep between them.",
        "Seen from the side: a skirt 17 high runs all round. Behind it a shelf; in the middle hangs a boat-shaped tub with speaker and batteries; at the narrow end two legs reach down to the feet.",
        "On both long sides a hollow for the hand lies between the shelf and the round end (x 232 to 265), its rear wall is a smooth concave slope.",
        "The rear of each leg slopes from x 43 at the bottom to x 62 at the shelf.",
        "The socket bay is a flat wall sunk into the round end, open at the bottom, its ends lean in like a boat's.",
        "Four open slots (two on each long side) take the prongs of the phone holder.",
        "Raised lettering on the case itself: names of the sockets, polarity sign, battery type line at x 168 beside the battery cover, arrow and OPEN on the latch.",
        "One round mould mark in the front wall of the notch (y 116, z 35).",
    ],
    refs=[
        ("REAR_D", "outlines from the socket side and from below"),
        ("U_SIDE", "side view"),
        ("U_END", "narrow end"),
        ("U_UNDER", "underside"),
        ("B_REAR", "socket bay"),
        ("V_UNDER", "underside at an angle"),
        ("MAKER", "legs and skirt from below eye level"),
    ],
    build=[
        "Turn the round end from the lathe outline; pull the skirt section along both straight arms (the `turn` of 70.16 degrees lays it along them) and trim them to the fork.",
        "Add the two legs, the tub (two mirrored slopes, front slope, cone at the round end) and the full-depth round end behind the grip.",
        "Cut the socket bay, four holder slots, seven screw wells, ten speaker slots, battery bay and latch bay.",
        "Blend the inner edges with 1.5 to 3 mm fillets, the outer lower edges with 2 mm: the pictures show soft edges everywhere.",
    ],
    unknown=["wall thickness", "floor height of the shelf behind the skirt (1.5 mm uncertain)", "inside of the holder slots"],
)
ARMTOP = [[0, 0], [0.2, 0.6], [1.7, 6.6], [2.0, 7.5], [2.6, 8.2], [3.5, 8.7], [125, 8.7], [125, 0]]
armxy = lambda s: dict(
    xy=[[r3(-1 - CX), s * -140.0], [r3(-1 - CX), s * -29.3], RAD(s, 0.5, 31.15), RAD(s, 0.5, 150)], h=30, at=[0, 0, -5]
)
armside = lambda s: dict(
    pts=[[s * -140.0, 0], [s * -29.3, 0], [s * -29.4, 7.9], [s * -30.0, 8.7], [s * -140.0, 8.7]], d=460, turn=90
)
ARMTIP = [[0, 0], [1.7, 6.6], [2.1, 7.6], [2.7, 8.3], [3.6, 8.7], [400, 8.7], [400, 0]]
RING = [
    [91.3, 3],
    [91.3, 11.9],
    [91.7, 12.3],
    [92.3, 12.33],
    [94.5, 12.05],
    [105, 10.74],
    [112.6, 9.79],
    [113.4, 9.5],
    [113.9, 9.0],
    [114.2, 8.2],
    [115.85, 0.6],
    [116, 0],
    [112, 0],
    [112, 3],
    [91.3, 3],
]
KEYA = [11.25 + 22.5 * k for k in range(16)]
sector = lambda a, r0, r1, half_deg: rel(
    arc(*C, r1, a - half_deg, a + half_deg, 10) + arc(*C, r0, a + half_deg, a - half_deg, 10)
)
SX, SY, SA = 56.4, 75.3, 11.1  # middle of the slider slot of the arm at y 0, and its angle
KN = [("filter_a", 112.3, 74.0), ("master", 124.3, 52.0), ("filter_b", 112.3, 158.0), ("phones", 124.3, 180.0)]
SHELL = (
    [
        arm(ARMTOP, 1, within=[armxy(1), armside(1), xz(ARMTIP)]),
        arm(ARMTOP, -1, within=[armxy(-1), armside(-1), xz(ARMTIP)]),
        dict(cyl=[227.4, 40], at=[AT[0], 0, -5], cut=True),
        dict(rz=RING, at=AT),
        block(11.6, 14.3, 86.7, 145.3, 0, 5.9, round=0.3),
        block(12.5, 13.1, 86.0, 146.0, 5.2, 7, cut=True),
    ]
    + [dict(cyl=[16.2, 20], at=[r3(x - CX), r3(y - CY), 4.7], cut=True, colour=DARK) for _, x, y in KN]
    + [
        dict(box=[56.3, 3.8, 30], r=0.3, at=[r3(SX - CX), r3(s * (SY - CY)), -10], turn=-s * SA, cut=True, colour=DARK)
        for s in (1, -1)
    ]
    + [dict(xy=sector(a, 98.75, 105.9, 9.35), h=12, at=[0, 0, 8.0], cut=True, colour=DARK) for a in KEYA]
)
P.part(
    "top_shell",
    "Gloss top shell: two arms and the key ring",
    "panel",
    dict(w=W, d=D, h=ph(12.35, "REAR_D+B_TOP+U_TOP", "seam at 43.7 to the inner edge of the ring at 56.05 above the desk", 0.35)),
    dims=dict(
        arm_top_above_seam=ph(8.7, "B_TOP+B_JACK+B_PANEL+U_TOP", "flat top of the arms at 52.4 above the desk", 0.35),
        band_inset_top=d(2.2, "REAR_D", "lean of the outer band from the seam up to its rounded edge", 0.2),
        edge_r=ph(1.2, "U_KNOBS+U_END", "rounded upper edge, a bright line on every picture", 0.4),
        ring_crease_r=d(115.2, "TOP", "line where the ring meets the arms and the control panel", 0.3),
        ring_bore_r=ph(91.3, "U_RING+B_PLATTER", "edge of the ring at the platter gap", 0.4),
        ring_slope_deg=ph(7.1, "B_TOP+B_JACK+B_PLATTER+U_TOP", "from 55.75 at radius 94.5 to 53.85 at 109.8", 0.8),
        ring_outer_edge_z=d(53.0, "REAR_D", "above the desk", 0.3),
        inner_edge_y=d(86.7, "TOP", "wall of the arm above the sunk panel; mirror image at 145.3", 0.3),
        panel_depth_below_arm=ph(2.55, "B_TOP+B_JACK+B_PANEL+U_TOP", "sunk control panel", 0.2),
        knob_well_dia=d(16.2, "TOP", "round well under each knob", 0.3),
        knob_well_depth=est(4, "dark in every picture; the knob's rim goes into it", 1.5),
        slider_slot_l=ph(56.3, "B_TOP+TOP", "visible slit", 0.5),
        slider_slot_w=ph(3.8, "B_TOP+B_PANEL", "visible slit; the drawing has 3", 0.3),
        key_opening_r0=ph(98.75, "B_TOP+B_JACK+B_PLATTER", "ring key opening", 0.25),
        key_opening_r1=ph(105.9, "B_TOP+B_JACK+B_PLATTER", "ring key opening", 0.25),
        key_opening_deg=ph(18.7, "B_TOP+B_PLATTER", "angle of one opening", 0.4),
        wall=est(2.5, "usual wall of a moulded cover, not visible", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=SHELL,
        base="seam at 43.7 above the desk; x and y from the middle of the unit",
        c="photo",
        src="TOP+REAR_D+B_TOP+B_PANEL+U_TOP",
        tol=0.35,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#17191a",
    finish="piano black, high gloss",
    detail=[
        "One moulding: the two flat arms and the ring round the platter. The ring rises 7 degrees toward the platter and meets the arms in a fine valley line.",
        "A thin rounded edge runs all round between the top and the leaning band; it shows as one bright line.",
        "The dark seam to the lower case is a real gap line about 0.4 wide.",
        "The strip in front of the panel (x 11.6 to 14.3) has one groove along its whole length.",
    ],
    refs=[
        ("TOP", "plan"),
        ("REAR_D", "band and ring from the side"),
        ("B_PANEL", "arms, valley line, sunk panel"),
        ("U_KNOBS", "wells and edge"),
        ("U_END", "arm tips"),
        ("MAKER", "whole shell"),
    ],
    build=[
        "Pull the arm section along both straight sides, trim to the fork, cut out the round field and add the turned ring.",
        "Cut four knob wells, two slider slits (11.1 degrees to the long axis) and 16 key openings.",
    ],
    unknown=["wall thickness", "depth of the knob wells"],
)
PX0, PX1 = 14.3, 119
panel_xy = rel(
    [[14.3, 86.75]]
    + [q for q in arc(*C, 114.9, 194.75, 165.25, 24)][:0]
    + [[C[0] - math.sqrt(114.9**2 - 29.25**2), 86.75]]
    + arc(*C, 114.9, 194.7, 165.3, 24)
    + [[C[0] - math.sqrt(114.9**2 - 29.25**2), 145.25], [14.3, 145.25]]
)
COLX = [34.5, 46.4, 58.4, 70.4, 82.35, 94.3]
SMALL = [
    ("fx_left_a", 34.5, 99.45),
    ("fx_a", 46.4, 99.45),
    ("fx_right_a", 58.4, 99.45),
    ("loop_x2_a", 70.4, 99.45),
    ("loop_a", 82.35, 99.45),
    ("loop_half_a", 94.3, 99.45),
    ("fx_left_b", 34.5, 132.55),
    ("fx_b", 46.4, 132.55),
    ("fx_right_b", 58.4, 132.55),
    ("loop_half_b", 70.4, 132.55),
    ("loop_b", 82.35, 132.55),
    ("loop_x2_b", 94.3, 132.55),
    ("power", 34.35, 115.9),
    ("shift_a", 94.3, 110.5),
    ("shift_b", 94.3, 121.5),
]
sq = lambda x, y, s: rel([[x - s, y - s], [x + s, y - s], [x + s, y + s], [x - s, y + s]])
P.part(
    "control_panel",
    "Sunk control panel",
    "panel",
    dict(
        w=d(101.2, "TOP", "x 14.3 to the ring at 115.5", 0.4),
        d=d(58.5, "TOP", "between the walls of the arms", 0.3),
        h=est(2.5, "usual wall of a moulded panel, only its face is visible", 0.8),
    ),
    dims=dict(key_window=ph(9.1, "B_TOP+B_PANEL", "square windows round the 15 keys, a thin dark gap", 0.25)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=panel_xy, holes=[sq(x, y, 4.55) for _, x, y in SMALL], h=2.5)],
        base="its lower face, 2.5 below the printed face",
        c="drw",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#17191a",
    finish="piano black, high gloss, screen printed",
    detail=["Ends in a hollow curve along the key ring.", "Legends printed in white, one word in red."],
    refs=[("TOP", "plan"), ("B_PANEL", "from close up"), ("U_KEYS", "a used one with scratches")],
    build=["Pull up the outline with its 15 windows, 2.55 below the arms."],
    unknown=["whether it is a part of the top shell or a panel of its own; a fine gap line shows along the arm walls"],
)

# ---- platter -----------------------------------------------------------------------------------------------------------------
GROOVES = [40.6 + 1.755 * i for i in range(25)]
field = [[38.5, 3.0], [38.5, 4.1]]
for g in GROOVES:
    field += [[r3(g - 0.2), 4.1], [r3(g - 0.08), 4.0], [r3(g + 0.08), 4.0], [r3(g + 0.2), 4.1]]
field += [[85.35, 4.1], [85.35, 3.0], [38.5, 3.0]]
LINE = -6.1  # rest angle of the white line, as on the maker's picture (free: the platter turns)
ALU = "#d2d0c8"
PLAT = [
    dict(rz=[[0, 0], [89.7, 0], [90.0, 0.3], [90.0, 3.2], [0, 3.2]]),
    dict(rz=[[0, 2.5], [35.1, 2.5], [35.1, 4.1], [0, 4.1]]),
    dict(rz=[[35.1, 2.5], [38.5, 2.5], [38.5, 4.11], [35.1, 4.11], [35.1, 2.5]], colour=ALU, metal=True),
    dict(rz=field),
    dict(
        rz=[[85.35, 2.5], [90.35, 2.5], [90.35, 3.45], [90.1, 3.7], [89.75, 4.05], [89.5, 4.11], [85.35, 4.11], [85.35, 2.5]],
        colour=ALU,
        metal=True,
    ),
    dict(
        box=[47.0, 1.05, 0.12],
        at=[r3(61.95 * math.cos(math.radians(LINE))), r3(61.95 * math.sin(math.radians(LINE))), 4.0],
        turn=LINE,
        colour=ALU,
        metal=True,
    ),
]
P.part(
    "platter",
    "Platter",
    "jog",
    dict(
        dia=ph(180.7, "B_TOP+B_JACK+B_PLATTER+U_TOP", "outer edge of the bare ring: circle fits 90.1 to 90.6", 0.6),
        h=est(4.1, "top measured (57.1 above the desk); the lower face lies in the ring's bore and is not visible", 1.5),
    ),
    dims=dict(
        ring_r0=ph(85.36, "B_TOP+B_JACK+B_PLATTER+U_TOP", "inner edge of the bare outer ring", 0.15),
        ring_r1=ph(90.33, "B_TOP+B_JACK+B_PLATTER+U_TOP", "outer edge", 0.3),
        edge_drop=ph(0.6, "B_TOP+B_JACK+U_TOP", "bevel at the rim: the edge lies 0.6 lower than the flat", 0.3),
        hub_ring_r0=ph(35.11, "B_TOP+B_JACK+B_PLATTER+U_TOP", "inner edge of the bare hub ring", 0.1),
        hub_ring_r1=ph(38.49, "B_TOP+B_JACK+B_PLATTER+U_TOP", "outer edge of the hub ring", 0.1),
        line_w=ph(1.05, "U_RING", "bare line from the hub ring to the outer ring", 0.1),
        groove_pitch=ph(1.755, "U_TOP+B_PLATTER+B_TOP+B_PANEL", "spectrum of the shine in four pictures", 0.03),
        groove_depth=est(0.1, "only seen in glancing light", 0.05),
        gap_to_ring=ph(0.95, "U_RING", "black gap round the platter", 0.4),
        gap_depth=est(3, "black in every picture", 2),
    ),
    profile=dict(
        kind="solids",
        solids=PLAT,
        base="lower face of the disc, 53.0 above the desk",
        c="photo",
        src="B_TOP+B_JACK+B_PLATTER+U_TOP+U_RING",
        tol=0.3,
    ),
    look=dict(type="jog_wheel", style="flat_platter"),
    material="aluminium (est), black coat, bare rings",
    colour="#1f2022",
    finish="black satin with fine turned grooves between the two rings; rings and line bare and brushed in one direction",
    detail=[
        "A thin flat disc, no raised rim, no touch plate of its own: side outline = flat top, 0.6 bevel at the edge, straight rim.",
        "The grooves (about 25 between radius 40 and 84) are only seen where light glances off them: they make bright fans.",
        "The brushing of the rings runs straight across the whole disc, not round it.",
        "Three black cross-head screws in countersunk holes at radius 13.5, 120 degrees apart; the first lies opposite the line.",
        "Inside the hub ring, on the side of the line, lies the app maker's logo: a blank zone here.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, note="turns without end; it is not driven"),
    refs=[
        ("B_PLATTER", "platter from close up"),
        ("U_RING", "ring, grooves and line"),
        ("V_HUB", "hub and screws"),
        ("U_TOP", "straight from above"),
        ("REAR_D", "height of the top"),
    ],
    build=["Turn the disc, turn 25 shallow grooves, set the two bare rings and the line flush, drill three countersunk holes."],
    unknown=["thickness and what it turns on: no picture of the inside"],
)
cross = lambda dia, h: [
    dict(rz=[[0, 0], [dia * 0.25, 0], [dia / 2, h - 0.25], [dia / 2, h - 0.1], [dia / 2 - 0.15, h], [0, h]]),
    dict(box=[dia * 0.55, 0.75, 1], at=[0, 0, h - 0.7], cut=True, colour=DARK),
    dict(box=[0.75, dia * 0.55, 1], at=[0, 0, h - 0.7], cut=True, colour=DARK),
]
P.part(
    "platter_screw",
    "Platter screw",
    "screw",
    dict(
        dia=ph(5.1, "B_PLATTER+B_TOP", "head with the bright edge of its hole", 0.3),
        h=est(2.0, "countersunk head, only its face is visible", 0.6),
    ),
    profile=dict(kind="solids", solids=cross(5.1, 2.0), base="under the head", c="photo", src="B_PLATTER", tol=0.3),
    look=dict(type="screw", drive="cross"),
    material="steel",
    colour="#1a1a1b",
    finish="black zinc",
    refs=[("B_PLATTER", "from close up"), ("V_HUB", "from close up")],
    build=["Countersunk cross head, its face 0.2 below the platter; the hole has a bright bare edge."],
)

# ---- keys, knobs, caps ---------------------------------------------------------------------------------------------------------
RM = 102.35
kl = lambda r, a: [r3(r * math.sin(math.radians(a))), r3(r * math.cos(math.radians(a)) - RM)]
ring_out = lambda r0, r1, h: [kl(r1, -h + 2 * h * i / 12) for i in range(13)] + [kl(r0, h - 2 * h * i / 12) for i in range(13)]
top = lambda y, up: round(3.0 + up - y * 0.1245, 3)
P.part(
    "ring_key",
    "Ring key",
    "button",
    dict(
        w=ph(32.8, "B_TOP+B_JACK+B_PLATTER", "along the ring, 18.35 degrees at radius 102.35", 0.4),
        d=ph(6.7, "B_TOP+B_JACK+B_PLATTER", "radius 99.0 to 105.7", 0.2),
        h=ph(1.4, "B_REAR+REAR_D", "above the ring", 0.25),
    ),
    dims=dict(
        r0=ph(99.0, "B_TOP+B_JACK+B_PLATTER+U_TOP", "inner edge", 0.2),
        r1=ph(105.68, "B_TOP+B_JACK+B_PLATTER", "outer edge", 0.2),
        angle_deg=ph(18.35, "B_TOP+B_PLATTER", "", 0.3),
        edge_bevel=ph(0.4, "U_KNOBS", "leaning sides, soft edges", 0.2),
        below_surface=est(3, "goes into the ring, not visible", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=ring_out(98.99, 105.68, 9.17),
                h=9,
                within=[dict(side=[[-5, 0], [5, 0], [5, top(5, 0.75)], [-5, top(-5, 0.75)]], w=60)],
            ),
            dict(
                xy=ring_out(99.35, 105.32, 8.97),
                h=9,
                within=[dict(side=[[-5, 0], [5, 0], [5, top(5, 1.4)], [-5, top(-5, 1.4)]], w=60)],
                round=0.3,
            ),
        ],
        base="3 below the ring surface; drawn as it stands at the side of y 232: its own +y points away from the platter",
        c="photo",
        src="B_TOP+B_PLATTER+B_REAR",
        tol=0.25,
    ),
    look=dict(type="button", style="ring_segment", cap_color="#dcdfe2", photo_color="#dcdfe2", light="#ff3a3f"),
    light=dict(colour="#ff3a3f", where="whole key glows red", off="milky white, clearly brighter than the case"),
    material="translucent plastic (est)",
    colour="#dcdfe2",
    finish="milky, satin; two of three used units have turned yellow (#d8d6bb)",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "tact switch under a rubber key", 0.5)),
    refs=[
        ("B_PLATTER", "from close up"),
        ("U_KNOBS", "ends of two keys"),
        ("B_REAR", "height over the ring"),
        ("BAX", "lit red"),
        ("V_HUB", "yellowed keys"),
    ],
    build=[
        "Pull up the ring segment, lean its top 7.1 degrees with the ring, bevel the edges.",
        "Give it a milky, lightly translucent material and a red lamp below.",
    ],
)
P.part(
    "small_key",
    "Square panel key",
    "button",
    dict(
        w=ph(8.75, "B_PANEL+B_TOP+TOP", "drawing 8.6, pictures 8.8 to 8.9", 0.2),
        d=ph(8.75, "B_PANEL+B_TOP+TOP", "drawing 8.6, pictures 8.8 to 8.9", 0.2),
        h=ph(1.2, "B_PANEL+B_TOP+B_JACK", "above the panel, from its upper edge in three pictures", 0.3),
    ),
    dims=dict(
        top_inset=ph(0.35, "B_PANEL", "leaning sides", 0.15),
        corner_r=ph(0.8, "B_PANEL+U_KEYS", "", 0.3),
        below_surface=est(2, "goes into its window, not visible", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 2.3], [0.2, 2.9], [0.35, 3.1], [0.6, 3.2]], w=8.75, d=8.75, r=0.8)],
        base="2 below the panel",
        c="photo",
        src="B_PANEL+B_TOP",
        tol=0.3,
    ),
    look=dict(type="button", style="square", cap_color="#dcdfe2", photo_color="#dcdfe2", light="#ff3a3f"),
    light=dict(colour="#ff3a3f", where="whole key glows red", off="milky white"),
    material="translucent plastic (est)",
    colour="#dcdfe2",
    finish="milky, satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "tact switch under a rubber key", 0.5)),
    refs=[("B_PANEL", "from close up"), ("U_KEYS", "from close up"), ("BAX", "lit red"), ("TOP", "plan")],
    build=["Square key with leaning sides and soft edges, dark gap 0.2 round it."],
)
KNOB = [
    [0, 0],
    [6.6, 0],
    [7.05, 0.3],
    [7.05, 1.3],
    [6.85, 1.7],
    [6.3, 2.6],
    [5.85, 3.8],
    [5.5, 5.2],
    [5.3, 6.6],
    [5.1, 8.6],
    [4.95, 11.5],
    [4.85, 14.2],
    [4.7, 14.7],
    [4.4, 14.95],
    [2.5, 15.15],
    [0, 15.25],
]
flat = [[4.02, 20], [4.02, 13], [4.12, 7], [4.35, 4.6], [5.0, 3.2], [6.0, 2.4], [12, 2.4], [12, 20]]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=ph(14.1, "B_TOP+U_TOP+U_KNOBS", "flange at its foot", 0.3),
        h=d(15.25, "REAR_D", "from the seat in the well to the top at 66.65 above the desk", 0.6),
        top_dia=d(9.6, "REAR_D", "round top", 0.3),
    ),
    dims=dict(
        opening_dia=d(16.2, "TOP", "well", 0.3),
        flats_apart=d(8.05, "TOP", "two flat sides", 0.3),
        mark_dia=ph(0.9, "U_KNOBS+U_TOP", "small round dent at the edge of the top, its pointer", 0.2),
        mark_r=ph(3.6, "U_TOP", "", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=KNOB),
            dict(pts=flat, d=30, cut=True),
            dict(pts=[[-a, b] for a, b in flat], d=30, cut=True),
            dict(cyl=[0.9, 2], at=[0, -3.7, 14.65], cut=True, colour="#58595b"),
        ],
        base="its seat in the well, 1 below the arm's face (est)",
        c="drw",
        src="REAR_D+TOP+U_KNOBS",
        tol=0.35,
    ),
    look=dict(type="knob", style="flat_sided", cap_color="#c6c7c6", body_color="#c6c7c6"),
    material="plastic, silver paint",
    colour="#c6c7c6",
    finish="satin metallic",
    detail=[
        "Flares out to a round foot like a chess piece; two flat sides fade out in a curve above the foot.",
        "The round top is slightly domed. The only pointer is a small round dent at the edge of the top, between the flats.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual potentiometer; the guide gives no angle", 20)),
    mount="push fit on a pot shaft (est)",
    refs=[
        ("U_KNOBS", "from close up"),
        ("REAR_D", "side outline"),
        ("TOP", "plan with both flats"),
        ("B_PANEL", "from the side"),
        ("MAKER", "from low down"),
    ],
    build=["Turn the outline, cut the two flats with the curved cutter, press the dent."],
    unknown=["shaft bore"],
)
CAPX = [[-5.2, 1.9], [5.2, 1.9], [5.1, 2.5], [3.55, 12.7], [3.2, 13.1], [-3.2, 13.1], [-3.55, 12.7], [-5.1, 2.5]]
CAPY = [
    [-10.45, 1.9],
    [10.45, 1.9],
    [10.4, 2.4],
    [10.0, 12.2],
    [9.7, 12.5],
    [5, 12.85],
    [0, 13.0],
    [-5, 12.85],
    [-9.7, 12.5],
    [-10.0, 12.2],
    [-10.4, 2.4],
]
BOW = [
    [-4.75, -10.6],
    [-5.0, -6],
    [-5.25, 0],
    [-5.0, 6],
    [-4.75, 10.6],
    [4.75, 10.6],
    [5.0, 6],
    [5.25, 0],
    [5.0, -6],
    [4.75, -10.6],
]
P.part(
    "slider_cap",
    "Slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(10.4, "TOP", "along the slot, at its foot", 0.3),
            d=d(20.9, "TOP", "across the slot", 0.3),
            h=d(13.0, "REAR_D", "top at 65.4 above the desk", 0.3),
            color="#c6c7c6",
        )
    ),
    dims=dict(
        top_w=ph(7.0, "B_PANEL+B_TOP", "top face along the slot, bows out to about 7.5 in the middle", 0.4),
        top_d=d(20.0, "REAR_D", "top face across the slot", 0.3),
        gap_below=ph(1.9, "U_SIDE", "air between the arm and the cap", 0.4),
        groove_w=ph(1.2, "B_PANEL+U_KEYS", "one groove along the middle, over the top and down both ends", 0.2),
        groove_depth=ph(0.5, "B_PANEL", "", 0.2),
        stem_w=ph(4.0, "U_SIDE", "black stem in the gap", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=CAPX, d=24, within=[dict(side=CAPY, w=20), dict(xy=BOW, h=20)]),
            dict(box=[1.2, 24, 3], at=[0, 0, 12.5], cut=True),
            dict(box=[1.2, 1.2, 14], at=[0, 10.7, 1.5], cut=True),
            dict(box=[1.2, 1.2, 14], at=[0, -10.7, 1.5], cut=True),
            dict(box=[4.0, 1.4, 12], at=[0, 0, -6], colour="#141415"),
        ],
        base="top face of the arm; its own x runs along the slot",
        c="photo",
        src="TOP+REAR_D+B_PANEL+U_SIDE",
        tol=0.35,
    ),
    look=dict(type="crossfader", cap_color="#c6c7c6"),
    material="plastic, silver paint",
    colour="#c6c7c6",
    finish="satin metallic",
    detail=[
        "Four leaning sides, wide at the foot. The top is slightly arched along its long side and its long edges bow outward.",
        "One groove with sharp edges runs over the top and down both short ends.",
    ],
    motion=dict(kind="slide", travel_mm=ph(45, "B_TOP", "between the end marks x 34 and 79 of its scale", 2)),
    refs=[
        ("B_PANEL", "both caps from close up"),
        ("U_KEYS", "end and groove"),
        ("REAR_D", "outline across the slot"),
        ("U_SIDE", "outline along the slot, stem"),
        ("MAKER", "from low down"),
    ],
    build=["Share the front and side outlines and the bowed plan, cut the groove, add the black stem."],
)

# ---- feet, screws, underside ------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=d(11.1, "REAR_D", "at the case", 0.3), h=FOOT),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [3.7, 0], [3.9, 0.8], [5.1, 0.8], [5.35, 1.1], [5.55, 4.8], [0, 4.8]],
        base="desk",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#1c1c1d",
    finish="matt",
    detail=["A short cone with a smaller round pad 0.8 high as its sole."],
    refs=[("REAR_D", "side outline"), ("U_UNDER", "all four"), ("U_SIDE", "in place")],
    build=["Turn the outline."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=ph(5.4, "U_UNDER", "head in its well", 0.4), h=est(1.6, "usual pan head of a 3 mm screw", 0.4)),
    profile=dict(kind="solids", solids=cross(5.4, 1.6), base="under the head", c="photo", src="U_UNDER", tol=0.4),
    look=dict(type="screw", drive="cross"),
    material="steel",
    colour="#1a1a1b",
    finish="black zinc",
    refs=[("U_UNDER", "seven places"), ("REAR_D", "seven places in the drawing"), ("V_LABEL", "from close up")],
    build=["Cross head, black."],
)
P.part(
    "battery_cover",
    "Battery cover with latch",
    "panel",
    dict(
        w=d(76.7, "REAR_D", "x 171.2 to 247.9 with its latch tongue", 0.5),
        d=d(91.4, "REAR_D", "y 70.3 to 161.7", 0.4),
        h=est(2.2, "usual wall, only the outer face is visible closed", 0.6),
    ),
    dims=dict(
        gap=ph(0.4, "W_BATT+U_UNDER", "line round the cover", 0.2),
        latch_w=d(25.4, "REAR_D", "tongue y 103.3 to 128.7", 0.5),
        latch_l=d(13.4, "REAR_D", "x 234.5 to 247.9", 0.5),
        latch_sink=ph(1.5, "U_UNDER+W_BATT", "the finger hollow in front of the tongue", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[63.0, 91.4, 2.2], r=0.6, bevel=0.0, at=[-6.85, 0, 0]),
            dict(box=[13.6, 25.4, 2.2], r=0.6, at=[31.5, 0, 0.6]),
            dict(box=[3.2, 24.6, 0.9], at=[26.3, 0, -0.1], cut=True, colour=DARK),
            dict(pts=[[-1.6, 0], [1.6, 0], [0, 1.6]], d=0.3, axis=[0, 0, -1], turn=0, at=[33, 0, 0.6]),
        ],
        base="outer face of the tub (it points down)",
        c="drw",
        src="REAR_D",
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2e2f31",
    finish="same fine texture as the case",
    detail=[
        "Flush with the tub. The tongue carries a raised arrow and the word OPEN and springs in when it is pressed toward the cover."
    ],
    refs=[("REAR_D", "underside drawing"), ("W_BATT", "open and closed"), ("U_UNDER", "closed"), ("BATT", "how it opens")],
    build=["Flat plate with the latch tongue at its socket side; arrow and OPEN raised 0.3."],
)
CELLY = [r3(-38.0 + 15.2 * i) for i in range(6)]
spring = lambda x, y, s: dict(
    rz=[[1.6, 0], [3.9, 0], [3.9, 0.6], [3.2, 1.6], [3.2, 2.2], [2.6, 3.2], [2.6, 3.8], [2.0, 5.5], [1.6, 5.5], [1.6, 0]],
    at=[x, y, 8.4],
    axis=[s, 0, 0],
    colour="#cfd0cf",
    metal=True,
)
P.part(
    "battery_tray",
    "Battery bay with contacts",
    "panel",
    dict(
        w=d(63.0, "REAR_D", "inside the opening", 0.6),
        d=d(91.4, "REAR_D", "inside the opening", 0.6),
        h=est(14, "AA cells are 14.5 thick; ribs and springs seen on pictures only", 2),
    ),
    dims=dict(cell_pitch=ph(15.2, "V_LABEL+W_BATT", "six cells side by side fill the width of 91.4", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[63, 91.4, 1.2], at=[0, 0, 12.8])]
        + [dict(box=[60, 1.4, 6.5], at=[0, r3(-30.4 + 15.2 * i), 6.4]) for i in range(5)]
        + [spring(-31 if i % 2 else 31, y, 1 if i % 2 else -1) for i, y in enumerate(CELLY)]
        + [
            dict(box=[0.6, 9, 8], at=[31.0 if i % 2 else -31.0, y, 4.4], colour="#cfd0cf", metal=True)
            for i, y in enumerate(CELLY)
        ],
        base="its open side toward the cover; heights count up into the unit",
        c="photo",
        src="V_LABEL+W_BATT",
        tol=1.0,
    ),
    look=dict(type="chassis"),
    material="ABS (est), nickel-plated steel springs",
    colour="#1b1b1c",
    finish="matt",
    detail=[
        "Six AA cells side by side, each turned round against the next; plus and minus signs and a cell outline are raised on the floor.",
        "Not seen while the cover is on.",
    ],
    refs=[("V_LABEL", "springs and ribs from close up"), ("W_BATT", "straight on"), ("V_UNDER", "at an angle")],
    build=["Floor, five ribs, six cone springs and six flat contacts, sides alternating."],
)
P.part(
    "speaker",
    "Speaker 6 cm",
    "grille",
    dict(dia=pub(60, "SPEC", "6 cm speaker"), h=est(12, "only seen through the slots", 5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[24.5, 0], [30, 0], [30, 1.2], [21, 12], [0, 12], [0, 9], [9, 5.5], [24.5, 1.5], [24.5, 0]]),
            dict(rz=[[0, 5.6], [9, 5.6], [8, 3.6], [4, 2.4], [0, 2.0]], colour="#2b2b2c"),
        ],
        base="its rim behind the slots",
        c="est",
        src="SPEC",
        tol=5,
    ),
    look=dict(type="grille"),
    material="steel basket, paper cone (est)",
    colour="#3a3b3d",
    finish="matt",
    detail=[
        "Fires downward through ten slots in the tub. Through the slots a dark cone and a lighter frame bar at x 135 can be seen."
    ],
    refs=[("SPEC", "size and power"), ("U_UNDER", "frame and cone behind the slots"), ("REAR_D", "slots")],
    build=["Round frame with a cone, 1 mm behind the slots."],
    unknown=["its exact middle: between x 115 and 130 (est)"],
)
LAB = "#0e0e0f"
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=d(44.7, "REAR_D", "x 252.8 to 297.5", 0.4), d=d(97.7, "REAR_D", "y 67.3 to 165", 0.6), h=est(0.15, "printed foil", 0.1)
    ),
    look=dict(type="label"),
    material="printed foil",
    colour=LAB,
    finish="black gloss, white print",
    printed=dict(
        reads="tops of the letters toward the sockets (x 344.7), lines run along y",
        lines=[
            "RATING : DC 12V (DC sign)",
            "use AC ADAPTOR only CASIO AD-A12150LW,",
            "RATED DC12V 1.5A or 6 BATTERIES (SUM-3,",
            'R6P, "AA" SIZE or EQUIV./ Ni-MH)',
            "CAN ICES-3(B)/NMB-3(B)",
            "Manufacturer : CASIO COMPUTER CO.,LTD.",
            "6-2, Hon-machi 1-chome, Shibuya-ku, Tokyo 151-8543, Japan",
            "Responsible within the European Union : CASIO EUROPE GmbH",
            "Casio-Platz 1, 22848 Norderstedt, Germany",
            "CASIO COMPUTER CO.,LTD.   MADE IN CHINA",
        ],
        blank_zones="maker logo at the upper left, model name at the upper right, FCC, RCM, EAC, bin and CE signs: leave blank",
        rule="one white line under logo and model name",
    ),
    refs=[("W_LABEL", "every word readable"), ("V_LABEL", "in place"), ("U_UNDER", "place"), ("REAR_D", "outline")],
    build=["Thin black foil in a shallow field of the case."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=d(10.7, "REAR_D", "x 299.2 to 309.9", 0.4),
        d=ph(50.3, "U_UNDER+REAR_D", "y 111.8 to 162.1", 0.8),
        h=est(0.12, "paper label", 0.1),
    ),
    look=dict(type="label"),
    material="paper",
    colour="#e9e9e4",
    finish="white, matt",
    printed="bar code with a serial number below it: use an invented one. Beside it (y 69.5 to 107.5) lies an empty sunk field of the same height.",
    refs=[("W_LABEL", "from close up"), ("V_LABEL", "in place"), ("REAR_D", "both fields")],
    build=["White label with a bar code."],
)

# ---- sockets -------------------------------------------------------------------------------------------------------------------------
sock = lambda dia, hole, h, col, inner=DARK, more=(): [
    dict(rz=[[hole / 2, 0], [dia / 2, 0], [dia / 2, h - 0.2], [dia / 2 - 0.2, h], [hole / 2, h], [hole / 2, 0]], colour=col),
    dict(cyl=[hole, 0.2], colour=inner),
] + list(more)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(12.2, "B_REAR+REAR_D", "metal frame", 0.3),
        hgt=ph(11.3, "B_REAR+REAR_D", "metal frame", 0.3),
        protrude=est(0.4, "lies nearly flush in the bay wall", 0.4),
    ),
    dims=dict(hole_w=ph(8.7, "B_REAR", "opening", 0.3), hole_h=ph(7.9, "B_REAR", "opening, upper corners cut", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.2, 11.3, 0.4], colour="#d9d9d6", metal=True),
            dict(
                xy=[[-4.35, 3.95], [4.35, 3.95], [4.35, -1.9], [2.4, -3.95], [-2.4, -3.95], [-4.35, -1.9]],
                h=2,
                at=[0, 0, -0.5],
                cut=True,
                colour=DARK,
            ),
            dict(box=[9.4, 8.6, 0.12], colour=DARK),
            dict(box=[5.2, 3.1, 0.35], at=[0, 0.2, 0], colour="#47494c"),
            dict(box=[13.0, 12.1, 0.05], colour=DARK),
        ],
        base="wall of the socket bay",
        c="photo",
        src="B_REAR",
        tol=0.3,
    ),
    look=dict(type="socket", style="usb_b"),
    material="nickel-plated steel, black insert",
    colour="#d9d9d6",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("B_REAR", "straight on"), ("REAR_D", "outline"), ("LIST", "what it is for")],
    build=["Metal frame with the cut-corner opening and its black tongue; a black gap of 0.4 runs round the frame."],
)
pins = [(-2.1, -1.9), (0, -2.1), (2.1, -1.9), (-2.6, 0.1), (0.7, 0.2), (2.6, 0.1), (-1.0, 2.1), (1.0, 2.1)]
P.part(
    "mini_din",
    "iOS cable socket, 8-pin mini DIN",
    "socket",
    dict(
        w=ph(14.5, "B_REAR+REAR_D", "square black frame", 0.3),
        hgt=ph(13.4, "B_REAR+REAR_D", "square frame", 0.3),
        protrude=est(0.4, "lies nearly flush in the bay wall", 0.4),
    ),
    dims=dict(
        shell_dia=ph(10.3, "B_REAR", "bright round shell", 0.4),
        insert_dia=ph(8.4, "B_REAR", "black insert with eight holes", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[14.5, 13.4, 0.4], colour="#3b3c3e"),
            dict(rz=[[4.3, 0.1], [5.15, 0.1], [5.15, 0.75], [4.3, 0.75], [4.3, 0.1]], colour="#d9d9d6", metal=True),
            dict(cyl=[8.5, 0.5], colour="#1d1d1e"),
        ]
        + [dict(cyl=[0.8, 0.3], at=[a, b, 0.35], cut=True, colour="#000000") for a, b in pins]
        + [dict(box=[1.6, 1.2, 0.3], at=[0, -3.5, 0.35], cut=True, colour="#000000")],
        base="wall of the socket bay",
        c="photo",
        src="B_REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="mini_din"),
    material="plastic frame, nickel-plated shell",
    colour="#3b3c3e",
    finish="satin",
    refs=[("B_REAR", "straight on"), ("REAR_D", "outline"), ("LIST", "what it is for")],
    build=["Square frame, bright round shell, black insert with eight pin holes and a key at the top."],
)
P.part(
    "speaker_switch",
    "Speaker on/off slide switch",
    "switch",
    dict(
        w=ph(5.6, "B_REAR+REAR_D", "opening", 0.3),
        hgt=ph(4.4, "B_REAR+REAR_D", "opening", 0.3),
        protrude=est(0.8, "small ribbed slider, does not stand out much", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.6, 4.4, 0.1], colour="#0c0c0d"), dict(box=[2.7, 4.0, 0.8], at=[-1.35, 0, 0], colour="#4a4b4d")]
        + [dict(box=[0.3, 4.0, 0.3], at=[-2.3 + 0.6 * i, 0, 0.6], cut=True, colour="#1a1a1b") for i in range(4)],
        base="wall of the socket bay",
        c="photo",
        src="B_REAR",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#4a4b4d",
    finish="matt",
    motion=dict(kind="slide", travel_mm=est(2.5, "the slider fills half of its opening", 0.4)),
    refs=[("B_REAR", "straight on"), ("REAR_D", "outline")],
    build=["Dark opening with a ribbed slider; drawn in the OFF place."],
)
RCA = dict(dia=ph(8.4, "B_REAR", "front face of the barrel", 0.3), protrude=d(7.3, "REAR_D", "x 321.6 to 328.9", 0.4))
for n, col, word in (("rca_red", "#c4202a", "red"), ("rca_white", "#e8e8e4", "white")):
    P.part(
        n,
        f"RCA output socket, {word}",
        "socket",
        dict(RCA),
        dims=dict(foot_dia=ph(9.6, "B_REAR+REAR_D", "ring at the wall", 0.4), hole_dia=est(3.4, "standard RCA jack", 0.2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[[3.3, 0], [4.8, 0], [4.8, 1.2], [4.2, 1.2], [4.2, 6.9], [3.9, 7.3], [3.3, 7.3], [3.3, 0]],
                    colour="#d5d5d1",
                    metal=True,
                ),
                dict(rz=[[1.7, 0], [3.35, 0], [3.35, 6.6], [1.7, 6.6], [1.7, 0]], colour=col),
                dict(cyl=[3.4, 1], colour=DARK),
            ],
            base="wall of the socket bay",
            c="photo",
            src="B_REAR+REAR_D",
            tol=0.4,
        ),
        look=dict(type="socket", style=n),
        material="nickel-plated barrel, plastic insert",
        colour=col,
        finish="bright metal round a coloured ring",
        standard="rca-panel-jack",
        refs=[
            ("B_REAR", "straight on"),
            ("REAR_D", "from the side and from below"),
            ("V_LABEL", "both barrels stand out of the case"),
        ],
        build=["Bright barrel with the coloured insert and a dark hole."],
        **({"same_as": "rca_red"} if n == "rca_white" else {}),
    )
P.part(
    "phones_jack",
    "Phones jack 3.5 mm",
    "socket",
    dict(
        dia=ph(7.5, "B_REAR+REAR_D", "round opening in the wall, seen as a black ring", 0.3),
        protrude=est(0.3, "flush collar", 0.3),
    ),
    dims=dict(
        hole_dia=est(3.6, "standard 3.5 mm jack", 0.1),
        collar_dia=ph(6.55, "B_REAR", "grey collar, outside", 0.2),
        collar_bore=ph(4.4, "B_REAR", "grey collar, inside", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.5, 0.05], colour=DARK),
            dict(rz=[[2.2, 0], [3.27, 0], [3.27, 0.25], [3.1, 0.35], [2.4, 0.35], [2.2, 0.2], [2.2, 0]], colour="#55585b"),
        ],
        base="wall of the socket bay",
        c="photo",
        src="B_REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="jack_35"),
    material="plastic",
    colour="#55585b",
    finish="satin",
    standard="jack-3.5mm",
    refs=[("B_REAR", "straight on"), ("REAR_D", "outline")],
    build=[
        "Opening of 7.5, in it the grey collar with a black gap of 0.5 round it, dark hole with a contact spring at one side."
    ],
)
P.part(
    "dc_jack",
    "DC 12 V jack",
    "socket",
    dict(dia=ph(8.5, "B_REAR+REAR_D", "round recess", 0.3), protrude=est(0.3, "flush collar", 0.3)),
    dims=dict(
        collar_dia=ph(7.5, "B_REAR", "grey collar, outside", 0.2),
        hole_dia=ph(5.75, "B_REAR", "grey collar, inside: the dark opening", 0.2),
        pin_dia=ph(2.85, "B_REAR", "grey tube in the middle", 0.2),
        pin_hole=ph(1.6, "B_REAR", "dark middle of the tube", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.5, 0.05], colour=DARK),
            dict(rz=[[2.87, 0], [3.75, 0], [3.75, 0.3], [2.87, 0.3], [2.87, 0]], colour="#55585b"),
            dict(rz=[[0.8, 0], [1.42, 0], [1.42, 0.25], [0.8, 0.25], [0.8, 0]], colour="#6a6d70"),
        ],
        base="wall of the socket bay",
        c="photo",
        src="B_REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="dc_jack"),
    material="plastic",
    colour="#55585b",
    finish="satin",
    standard="dc-jack-5.5",
    refs=[("B_REAR", "straight on"), ("REAR_D", "outline")],
    build=["Opening of 8.5, in it the grey collar with a black gap of 0.5 round it, dark ring, grey tube in its middle."],
)

# ---- loose pieces ------------------------------------------------------------------------------------------------------------------
HOW_X = "laid beside the unit on one picture, scaled by the unit's length; the unit's top is nearer to the camera, so about 5 % uncertain"
P.part(
    "phone_holder",
    "Phone holder",
    "other",
    dict(
        w=ph(115, "X_HOLD", HOW_X, 7),
        d=ph(100, "X_HOLD", "plate 60 and prongs 40", 7),
        h=est(14, "lip and plate thickness from the picture with a phone in it", 4),
    ),
    dims=dict(
        plate_h=ph(60, "X_HOLD", HOW_X, 4),
        prong_w=ph(10.5, "X_HOLD", "each of two prongs", 1),
        prongs_total_w=ph(26, "X_HOLD", "must fit two slots of 13.1 with 2 between them", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[115, 57, 3], r=6, at=[0, -21.5, 0]),
            dict(box=[102, 14, 1], at=[0, -40, 3], colour="#0e0e0f"),
            dict(box=[102, 14, 1], at=[0, -14, 3], colour="#0e0e0f"),
            dict(box=[106, 2.5, 14], at=[0, 8, 0]),
            dict(box=[26, 10, 5], at=[0, 13, 0]),
            dict(box=[10.5, 34, 5], r=1, at=[-7.75, 33, 0]),
            dict(box=[10.5, 34, 5], r=1, at=[7.75, 33, 0]),
        ],
        base="its back",
        c="photo",
        src="X_HOLD",
        tol=6,
    ),
    look=dict(type="other"),
    material="ABS (est), two rubber strips",
    colour="#1d1d1f",
    finish="textured plate, gloss lip, two smooth strips",
    detail=[
        "Plugs with its two prongs into the pair of slots of either long side and holds a phone lying on its long edge at the platter."
    ],
    refs=[
        ("X_HOLD", "laid flat"),
        ("B_HOLD", "in place with a phone"),
        ("REAR_D", "drawing with its two prongs"),
        ("B_BOX", "in the box"),
    ],
    build=["Plate with rounded corners, two strips, a lip along the lower edge, two prongs. Rough sizes: check with a real one."],
)
P.part(
    "ac_adaptor",
    "AC adaptor AD-A12150LW",
    "other",
    dict(
        w=ph(58, "X_HOLD", HOW_X, 5),
        d=ph(94, "X_HOLD", HOW_X, 6),
        h=est(34, "from the shading of the adaptor on two pictures", 6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[2, 0], [0, 3], [0, 26], [3, 32], [7, 34]], w=58, d=94, r=9)],
        base="its back",
        c="photo",
        src="X_HOLD",
        tol=6,
    ),
    look=dict(type="other"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="satin",
    detail=["Brick with a loose mains cable and a fixed 12 V cable with an angled plug."],
    refs=[("V_ADAPT", "with its label"), ("X_HOLD", "beside the unit"), ("W_CABLE", "with its cables")],
    build=["Rounded brick; cables as wanted. Rough sizes."],
)
P.part(
    "ios_cable",
    "Lightning to mini DIN cable",
    "cable",
    dict(
        dia=est(3.5, "thin round cable on two pictures", 0.7),
        h=est(400, "loose length along its curve on one picture is about 350 to 450", 100),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                path=[
                    [0, 0, 1.75],
                    [60, 20, 1.75],
                    [130, 18, 1.75],
                    [150, 50, 1.75],
                    [130, 95, 1.75],
                    [70, 105, 1.75],
                    [30, 90, 1.75],
                ],
                dia=3.5,
            ),
            dict(cyl=[10, 28], at=[2, 0, 5], axis=[-1, -0.3, 0]),
            dict(box=[22, 9, 6], r=2, at=[20, 88, 0]),
        ],
        base="desk",
        c="photo",
        src="X_HOLD",
        tol=20,
    ),
    look=dict(type="cable"),
    material="PVC",
    colour="#161617",
    finish="satin",
    refs=[("X_HOLD", "beside the unit"), ("B_HOLD", "plugged in"), ("W_CABLE", "with the other cables")],
    build=["Thin round cable with a round DIN plug and a flat Lightning plug."],
)

# ---- 4. places ---------------------------------------------------------------------------------------------------------------------------
P.place("lower_case", "case", CX, CY, 0)
P.place("top_shell", "shell", CX, CY, ZJ, parent="case")
P.place(
    "control_panel",
    "panel",
    CX,
    CY,
    round(49.85 - 2.5, 2),
    parent="shell",
    note="x and y are the middle of the unit: its outline counts from there; the printed face is at 49.85",
)
P.put(
    "platter",
    "deck.platter",
    (d(228.7, "TOP", "circle fit", 0.1), d(116.0, "TOP", "circle fit", 0.1)),
    "deck",
    "Platter",
    z_base=53.0,
    base_z=0.6,
    manual_ref="platter",
)
for i in range(3):
    a = math.radians(LINE + 180 + 120 * i)
    P.place(
        "platter_screw",
        f"platter_screw_{i + 1}",
        ph(C[0] + 13.5 * math.cos(a), "B_PLATTER+MAKER", "radius 13.5, 120 degrees apart, one opposite the line", 0.3),
        ph(C[1] + 13.5 * math.sin(a), "B_PLATTER+MAKER", "", 0.3),
        54.95,
        parent="deck.platter",
        face="top",
    )
RINGN = {
    0: ("sync", "SYNC"),
    1: ("cue", "CUE"),
    2: ("set", "SET"),
    3: ("play", "PLAY"),
    4: ("cue_1", "CUE 1"),
    5: ("cue_2", "CUE 2"),
    6: ("cue_3", "CUE 3"),
    7: ("scratch_b", "B"),
}
WHAT = dict(
    sync="Sync; with SHIFT: key lock (note sign)",
    cue="Cue; with SHIFT: search forward",
    set="Set cue; with SHIFT: search back",
    play="Play / pause; with SHIFT: back to start",
    cue_1="Cue point 1; with SHIFT: clear",
    cue_2="Cue point 2; with SHIFT: clear",
    cue_3="Cue point 3; with SHIFT: clear",
    scratch_b="Deck or scratch key B",
)
for k in range(16):
    lower = k < 8
    n, lab = RINGN[k if lower else 15 - k]
    a = math.radians(KEYA[k])
    if n == "scratch_b" and not lower:
        n, lab = "scratch_a", "A"
    P.put(
        "ring_key",
        f"ring_{'b' if lower else 'a'}.{n}" if n[:7] != "scratch" else f"ring.{n}",
        (
            ph(C[0] + RM * math.cos(a), "B_TOP+B_JACK+B_PLATTER+U_TOP", "16 keys, one every 22.5 degrees from 11.25", 0.2),
            ph(C[1] + RM * math.sin(a), "B_TOP+B_JACK+B_PLATTER+U_TOP", "", 0.2),
        ),
        "ring at y 232" if lower else "ring at y 0",
        f"{WHAT.get(n, 'Deck or scratch key A')} ({'right' if lower else 'left'} scratch half)",
        label=lab,
        rot_deg=round(KEYA[k] - 90, 2),
        z_base=round(cone(RM) - 3.0, 2),
        base_z=round(cone(RM) - 3.0 - H0, 2),
    )
NAMES = dict(
    fx_left_a=("FX back, left scratch half", None),
    fx_a=("FX on/off, left scratch half", "FX"),
    fx_right_a=("FX next, left scratch half", None),
    loop_x2_a=("Loop length x2, left scratch half", "x2"),
    loop_a=("Loop, left scratch half", "LOOP"),
    loop_half_a=("Loop length 1/2, left scratch half", "1/2"),
    fx_left_b=("FX back, right scratch half", None),
    fx_b=("FX on/off, right scratch half", "FX"),
    fx_right_b=("FX next, right scratch half", None),
    loop_half_b=("Loop length 1/2, right scratch half", "1/2"),
    loop_b=("Loop, right scratch half", "LOOP"),
    loop_x2_b=("Loop length x2, right scratch half", "x2"),
    power=("Power", None),
    shift_a=("SHIFT for the left scratch half", "SHIFT"),
    shift_b=("SHIFT for the right scratch half", "SHIFT"),
)
for n, x, y in SMALL:
    P.put(
        "small_key",
        f"panel.{n}",
        (d(x, "TOP", "key outline"), d(y, "TOP", "key outline")),
        "control panel",
        NAMES[n][0],
        z_base=47.85,
        base_z=-4.55,
        **({"label": NAMES[n][1]} if NAMES[n][1] else {}),
    )
KNAME = dict(
    filter_a=("Filter, left scratch half", "FILTER", 180),
    master=("Master volume", "MASTER", 180),
    filter_b=("Filter, right scratch half", "FILTER", 0),
    phones=("Phones volume", None, 0),
)
for n, x, y in KN:
    P.put(
        "knob",
        f"knob.{n}",
        (d(x, "TOP", "well and knob circles"), d(y, "TOP", "well and knob circles")),
        "arm at y 0" if y < 116 else "arm at y 232",
        KNAME[n][0],
        rot_deg=KNAME[n][2],
        z_base=51.4,
        base_z=-1.0,
        **({"label": KNAME[n][1]} if KNAME[n][1] else {}),
    )
for s, n, x in ((1, "slider_a", 38.2), (-1, "slider_b", 50.3)):
    y = SY - math.tan(math.radians(SA)) * (x - SX)
    y = y if s == 1 else 232 - y
    yc = SY if s == 1 else 232 - SY
    P.put(
        "slider_cap",
        f"slider.{n}",
        (
            ph(x, "MAKER", "where the cap stands on the maker's picture; it slides", 1.0),
            ph(round(y, 2), "MAKER+TOP", "on the middle line of its slot", 0.4),
        ),
        "arm at y 0" if s == 1 else "arm at y 232",
        (
            "FX parameter (right scratch) or cross fader (left scratch)"
            if s == 1
            else "Cross fader (right scratch) or FX parameter (left scratch)"
        ),
        label="FX PARAMETER" if s == 1 else "CROSS FADER",
        rot_deg=-s * SA,
        slot=dict(
            x0=round(SX - 28.15 * math.cos(math.radians(SA)), 2),
            x1=round(SX + 28.15 * math.cos(math.radians(SA)), 2),
            y=yc,
            w=3.8,
            angle_deg=-s * SA,
            length=56.3,
            note="the slit lies at this angle, clockwise seen from above; it is cut in the piece top_shell",
        ),
    )
for n, x, y in (("socket_a", 273.8, 36.0), ("socket_b", 273.8, 196.0), ("tip_a", 38.7, 78.0), ("tip_b", 38.7, 154.0)):
    P.place("foot", f"foot_{n}", d(x, "REAR_D", "underside drawing"), d(y, "REAR_D", "underside drawing"), 0, parent="case")
for n, x, y, z in SCREWS:
    P.place(
        "case_screw",
        f"case_screw_{n}",
        d(x, "REAR_D", "underside drawing"),
        d(y, "REAR_D", "underside drawing"),
        est(z, "head at the floor of its well: seen dark, depth from one picture only", 2.5),
        parent="case",
        face="bottom",
    )
P.place(
    "battery_cover",
    "battery_cover",
    d(209.55, "REAR_D", "underside drawing"),
    116.0,
    4.8,
    parent="case",
    note="its base is the outer face, level with the tub",
)
P.place("battery_tray", "battery_tray", d(202.7, "REAR_D", "underside drawing"), 116.0, 7.2, parent="case")
P.place(
    "speaker",
    "speaker",
    est(122.5, "frame and cone seen through the slots", 6),
    est(116, "middle of the ten slots", 2),
    9.0,
    parent="case",
)
P.place(
    "rating_label",
    "rating_label",
    d(275.15, "REAR_D", "underside drawing"),
    d(116.15, "REAR_D", "underside drawing"),
    4.85,
    parent="case",
    face="bottom",
)
P.place(
    "serial_label",
    "serial_label",
    d(304.55, "REAR_D", "underside drawing"),
    ph(136.95, "U_UNDER+REAR_D", "", 0.6),
    4.85,
    parent="case",
    face="bottom",
)
FXR = dict(face="right", face_x=321.6)
jk = lambda y, z, s="B_REAR+REAR_D": (
    ph(y, s, "camera and drawing agree within 0.6", 0.35),
    ph(z, s, "camera and drawing agree within 0.4", 0.3),
)
P.put("usb_b", "sockets.usb", jk(163.1, 19.5), "sockets", "USB to a computer", label="USB", **FXR)
P.put("mini_din", "sockets.ios", jk(141.3, 20.3), "sockets", "iOS cable", label="iOS CABLE", **FXR)
P.put("speaker_switch", "sockets.speaker", jk(123.7, 23.4), "sockets", "Speaker on or off", label="SPEAKER", **FXR)
P.put("rca_red", "sockets.master_r", jk(109.6, 20.4), "sockets", "Master out, right", label="R", **FXR)
P.put("rca_white", "sockets.master_l", jk(94.7, 20.4), "sockets", "Master out, left", label="L", **FXR)
P.put("phones_jack", "sockets.phones", jk(81.15, 21.9), "sockets", "Phones", label="PHONES", **FXR)
P.put("dc_jack", "sockets.dc", jk(64.75, 21.95), "sockets", "12 V adaptor", label="DC12V", **FXR)
P.place(
    "phone_holder", "phone_holder", 270, -80, 0, shown=False, note="supplied; plugs into the pair of slots of either long side"
)
P.place("ac_adaptor", "ac_adaptor", 420, 40, 0, shown=False, note="supplied")
P.place("ios_cable", "ios_cable", 380, 150, 0, shown=False, note="supplied")

# ---- 5. printing ---------------------------------------------------------------------------------------------------------------------------
WHITE, INK, RED = "#eef0f0", "#1a1b1c", "#e2343a"
LP, LA, LR1, LR2 = -2.55, 0.02, 3.45, 1.65  # panel, arms, inner words on the ring, boxes on the ring
FAR = 4000.0
turnp = lambda x, y, rot, u, v: [
    r3(x + u * math.cos(math.radians(rot)) - v * math.sin(math.radians(rot))),
    r3(y + u * math.sin(math.radians(rot)) + v * math.cos(math.radians(rot))),
]


def word(t, x, y, w, h, src, level, rot=0.0, color=WHITE, **k):
    """a word whose middle is (x, y), w long and h high, turned clockwise by rot"""
    if not rot:
        P.text(t, [r3(x - w / 2), r3(y - h / 2), r3(x + w / 2), r3(y + h / 2)], src, level=level, color=color, **k)
        return
    a, dg = math.radians(rot), math.degrees(w / 2 / FAR)
    q = [turnp(x, y, rot, u, v) for u in (-w / 2, w / 2) for v in (-h / 2, h / 2)]
    P.print(
        "printed_arc_text",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        src,
        text=t,
        centre=[r3(x - FAR * math.sin(a)), r3(y + FAR * math.cos(a))],
        r_mm=FAR - h / 2,
        from_deg=round(rot - dg, 5),
        to_deg=round(rot + dg, 5),
        size_mm=h,
        level=level,
        color=color,
        rot=round(rot % 360, 1),
        note=f"a straight word, turned {rot % 360:g} degrees clockwise; the circle of radius {FAR:g} only gives its direction",
        **k,
    )


def shape(pts, src, level, color=WHITE, icon="", **k):
    P.print(
        "printed_icon",
        [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)],
        src,
        icon=icon,
        outline=pts,
        level=level,
        color=color,
        **k,
    )


def rounded(w, h, r, n=4):
    return [
        [
            sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)),
            sy * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n)),
        ]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


def plate(x, y, w, h, src, level, rot=0.0, icon="white field", **k):
    shape([turnp(x, y, rot, u, v) for u, v in rounded(w, h, 0.45)], src, level, icon=icon, **k)


def frame(x, y, w, h, src, level, rot=0.0, dash=None, line=0.4):
    c = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    if not dash:
        shape([turnp(x, y, rot, u, v) for u, v in rounded(w, h, 0.5)], src, level, icon="frame", line_mm=line)
        return
    L = []
    for (a, b), (e, f) in zip(c, c[1:] + c[:1]):
        ln = math.hypot(e - a, f - b)
        n = max(1, round(ln / (1.6 * dash)))
        for i in range(n):
            t0, t1 = (i + 0.18) / n, (i + 0.82) / n
            L.append(turnp(x, y, rot, a + (e - a) * t0, b + (f - b) * t0) + turnp(x, y, rot, a + (e - a) * t1, b + (f - b) * t1))
    X, Y = [q[i] for q in L for i in (0, 2)], [q[i] for q in L for i in (1, 3)]
    P.print(
        "printed_lines",
        [min(X), min(Y), max(X), max(Y)],
        src,
        points=L,
        line_mm=line,
        color=WHITE,
        level=level,
        what="dashed frame",
    )


S = "B_PANEL+B_TOP"
# control panel: the row at y 99 reads from the other side (turned by 180), the row at y 132 reads upright
tri = lambda x, y, s, w=1.7, h=2.0: [
    [r3(x - s * w / 2), y],
    [r3(x + s * w / 2), r3(y - h / 2)],
    [r3(x + s * w / 2), r3(y + h / 2)],
]
for y0, yl, yb, rot in ((99.45, 93.3, 89.85, 180.0), (132.55, 138.7, 142.2, 0.0)):
    shape(tri(34.3, yl, 1), S, LP, icon="triangle to x 0")
    shape(tri(58.4, yl, -1), S, LP, icon="triangle to x 344")
    word("FX", 46.4, yl, 3.4, 2.0, S, LP, rot)
    word("LOOP", 82.3, yl, 7.6, 2.0, S, LP, rot)
    word("x2", 94.2 if not rot else 70.3, yl, 3.5, 2.0, S, LP, rot)
    word("1/2", 70.2 if not rot else 94.0, yl, 4.6, 2.0, S, LP, rot)
    plate(46.2, yb, 32.2, 2.7, S, LP, icon="white field under the FX words")
    plate(82.15, yb, 32.1, 2.7, S, LP, icon="white field under the loop words")
    for t, x, w in (("FX 1", 34.2, 4.6), ("FX 2", 46.2, 4.7), ("FX 3", 58.1, 4.7)):
        word(t, x, yb, w, 1.5, S, LP, rot, INK)
    for t, x, w in (
        ("1/4", 70.3 if not rot else 93.8, 3.8),
        ("1/2", 82.3 if not rot else 81.8, 3.8),
        ("1", 94.2 if not rot else 70.3, 0.7),
    ):
        word(t, x, yb, w, 1.5, S, LP, rot, INK)
P.print(
    "printed_arc",
    [32.3, 106.3, 36.5, 110.5],
    S,
    centre=[34.4, 108.5],
    r_outer=2.1,
    arcs=[dict(a0=35, a1=325, w0=0.45, w1=0.45)],
    level=LP,
    color=WHITE,
    what="power sign: ring open at the top",
)
P.print(
    "printed_line",
    [34.18, 106.1, 34.62, 108.6],
    S,
    points=[[34.4, 106.1], [34.4, 108.6]],
    line_mm=0.45,
    level=LP,
    color=WHITE,
    what="power sign: stroke",
)
for y in (110.45, 121.45):
    plate(87.5, y, 2.9, 8.1, S, LP, icon="white field SHIFT")
    word("SHIFT", 87.5, y, 6.9, 1.6, S, LP, 270.0, INK)
frame(106.4, 110.35, 13.0, 5.7, S, LP, dash=1.0)
word("LEFT", 103.4, 111.7, 6.0, 1.8, S, LP, 180.0)
word("SCRATCH", 106.4, 109.1, 11.8, 1.8, S, LP, 180.0)
frame(106.4, 121.5, 13.0, 5.7, S, LP)
word("RIGHT", 104.2, 120.3, 7.6, 1.8, S, LP)
word("SCRATCH", 106.3, 122.7, 11.8, 1.8, S, LP)
P.brand(
    [19.3, 101.2, 25.1, 130.8],
    S,
    "maker's logo, white, reads from bottom to top (turned 270 degrees); on the control panel",
    level=LP,
)
P.brand([40.4, 111.7, 84.8, 114.3], S, "series logo in red (#e2343a), special letters; on the control panel", level=LP)
P.brand([45.0, 116.3, 80.9, 120.0], S, "model logo in white, special letters; on the control panel", level=LP)
# arms
for s in (1, -1):
    m = lambda y: r3(y if s == 1 else 232 - y)
    src = "B_TOP" if s == 1 else "B_PANEL"
    T = [
        [33.0, 70.3, 34.3, 77.2],
        [35.1, 82.0, 35.9, 85.0],
        [54.2, 66.2, 55.6, 73.3],
        [56.6, 78.1, 57.9, 85.0],
        [76.3, 62.0, 77.7, 69.2],
        [78.6, 73.9, 80.0, 81.0],
    ]
    P.print(
        "printed_lines",
        [33.0, min(m(62), m(85)), 80.0, max(m(62), m(85))],
        src,
        points=[[a, m(b), c, m(e)] for a, b, c, e in T],
        line_mm=0.55,
        color=WHITE,
        level=LA,
        what="end and middle marks of the slider, square to its slot",
    )
    up = -SA if s == 1 else SA  # the solid frame reads upright, the dashed one from the other side
    inner, outer = ("FX PARAMETER", "CROSS FADER") if s == 1 else ("FX PARAMETER", "CROSS FADER")
    for t, x, y, w in ((inner, 68.1, 79.3, 20.6), (outer, 66.0, 67.4, 19.3)):
        solid = (t == "FX PARAMETER") == (s == 1)
        frame(x, m(y), w, 3.1, src, LA, up, dash=None if solid else 0.7, line=0.35)
        word(t, x, m(y), w - 1.6, 1.75, src, LA, up if solid else up + 180)
    rot = 180.0 if s == 1 else 0.0
    word("FILTER", 101.3, m(82.3), 9.3, 2.0, src, LA, rot)
    word("LP", 107.8 if s == -1 else 114.7, m(64.0), 3.2, 2.0, src, LA, rot)
    word("HP", 114.8 if s == -1 else 108.6, m(64.0), 3.5, 2.0, src, LA, rot)
    word("MIN", 119.4 if s == -1 else 127.4, m(41.7), 4.4, 2.0, src, LA, rot)
    word("MAX", 127.3 if s == -1 else 119.2, m(41.7), 5.2, 2.0, src, LA, rot)
word("MASTER", 112.7, 61.0, 11.0, 2.0, "B_TOP", LA, 180.0)
P.print(
    "printed_arc",
    [110.3, 173.3, 114.5, 177.5],
    "B_PANEL",
    centre=[112.4, 175.4],
    r_outer=2.05,
    arcs=[dict(a0=-95, a1=95, w0=0.35, w1=0.35)],
    level=LA,
    color=WHITE,
    what="headphones sign: bow",
)
for q in (-1, 1):
    shape(
        [turnp(112.4 + q * 1.35, 176.5, q * -15, u, v) for u, v in rounded(0.65, 1.9, 0.2)],
        "B_PANEL",
        LA,
        icon="headphones sign: ear pad",
    )
    shape(
        [turnp(112.4 + q * 2.15, 176.3, q * -15, u, v) for u, v in rounded(0.45, 1.4, 0.2)],
        "B_PANEL",
        LA,
        icon="headphones sign: outer shell",
    )


# ring: everything reads from outside the unit, tops of the letters toward the platter
def spot(a, r, u=0.0, v=0.0):
    """a point at angle a and radius r, u to the reader's right, v toward the reader"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [r3(C[0] + (r + v) * c + u * s), r3(C[1] + (r + v) * s - u * c)]


def around(t, a0, a1, foot, h, level, src, color=WHITE):
    q = [spot(a, r) for a in (a0, (a0 + a1) / 2, a1) for r in (foot, foot - h)]
    P.print(
        "printed_arc_text",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        src,
        text=t,
        centre=list(C),
        r_mm=foot,
        from_deg=round(a1 + 90, 2),
        to_deg=round(a0 + 90, 2),
        size_mm=h,
        reads="from outside",
        level=level,
        color=color,
    )


SR = "B_TOP+B_JACK+B_PLATTER"
for k in range(16):
    lower = k < 8
    j = k if lower else 15 - k
    s = 1 if lower else -1
    a = lambda v: v if lower else -v  # angles measured on the half at y 232; the other half: see below
    put = lambda lo, hi: (lo, hi)
    mid = KEYA[k]
    F0, HT = 96.95, 2.65
    dy = -0.4
    if j == 0:
        around("SYNC", mid + dy - 2.8, mid + dy + 2.8, F0, HT, LR1, SR)
    if j == 1:
        around("CUE", mid + dy - 2.15, mid + dy + 2.15, F0, HT, LR1, SR)
    if j == 2:
        around("SET", mid + dy - 0.15, mid + dy + 3.65, F0, HT, LR1, SR)
        P.print(
            "printed_dots",
            None,
            SR,
            points=[spot(mid + dy - 2.2, 95.65)],
            dot_mm=3.0,
            level=LR1,
            color=WHITE,
            what="round record sign",
        )
        P.prints["top"][-1]["rect"] = [v + e for v, e in zip(spot(mid + dy - 2.2, 95.65) * 2, (-1.5, -1.5, 1.5, 1.5))]
    if j == 3:
        around("PLAY", mid + dy + 0.45, mid + dy + 5.6, F0, HT, LR1, SR)
        around("/", mid + dy - 3.7, mid + dy - 2.9, F0, HT, LR1, SR)
        q = mid + dy - 1.4
        shape([spot(q, 95.65, -1.2, -1.25), spot(q, 95.65, 1.3, 0), spot(q, 95.65, -1.2, 1.25)], SR, LR1, icon="play triangle")
        for u in (-0.6, 0.6):
            shape(
                [spot(mid + dy - 4.9, 95.65, u + e, v) for e, v in ((-0.3, -1.25), (0.3, -1.25), (0.3, 1.25), (-0.3, 1.25))],
                SR,
                LR1,
                icon="pause bar",
            )
    if j in (4, 5, 6):
        around(f"CUE {j - 3}", mid + dy - 2.95, mid + dy + 2.95, F0, HT, LR1, SR)
    if j == 7:  # outlined letters A and B between two keys, outside the ring keys
        around(
            "B" if lower else "A",
            (168.4 if lower else 191.3) - 1.15,
            (168.4 if lower else 191.3) + 1.15,
            112.4,
            4.4,
            LR2,
            "B_PANEL+B_PLATTER",
        )
        P.prints["top"][-1][
            "note"
        ] = "outlined letter: white line 0.6 wide with the black case showing inside and a fine second line; drawn filled here only for its place"
        continue
    b = mid - 0.15
    shape([spot(b, 109.8, u, v) for u, v in rounded(15.4, 3.4, 0.6)], SR, LR2, icon="white field")
    if j in (4, 5, 6):
        around("CLEAR", b - 2.75, b + 2.75, 110.85, 2.0, LR2, SR, INK)
    if j in (1, 2):  # two triangles: forward at CUE, back at SET
        f = 1 if j == 1 else -1
        for u in (-1.05, 1.05):
            shape(
                [spot(b, 109.8, u - f * 0.95, -0.95), spot(b, 109.8, u + f * 0.95, 0), spot(b, 109.8, u - f * 0.95, 0.95)],
                SR,
                LR2,
                INK,
                icon="search triangle",
            )
    if j == 0:
        shape(
            [
                spot(b, 109.8, -0.75 + 0.55 * math.cos(t / 8 * 2 * math.pi), 0.75 + 0.42 * math.sin(t / 8 * 2 * math.pi))
                for t in range(8)
            ],
            SR,
            LR2,
            INK,
            icon="note sign: head",
        )
        shape(
            [
                spot(b, 109.8, u, v)
                for u, v in ((-0.35, 0.7), (-0.35, -1.2), (0.55, -0.55), (0.6, -0.1), (-0.1, -0.6), (-0.1, 0.7))
            ],
            SR,
            LR2,
            INK,
            icon="note sign: stem and flag",
        )
    if j == 3:
        shape(
            [
                spot(b, 109.8, u, v)
                for u, v in (
                    (-2.0, 0.65),
                    (-2.0, 0.35),
                    (1.1, 0.35),
                    (1.5, 0.1),
                    (1.5, -0.35),
                    (1.1, -0.55),
                    (0.2, -0.55),
                    (0.2, -0.85),
                    (1.2, -0.85),
                    (1.8, -0.5),
                    (1.8, 0.25),
                    (1.2, 0.65),
                )
            ],
            SR,
            LR2,
            INK,
            icon="return arrow: bow",
        )
        shape(
            [spot(b, 109.8, u, v) for u, v in ((-2.9, 0.5), (-1.9, -0.05), (-1.9, 1.05))], SR, LR2, INK, icon="return arrow: head"
        )
        shape(
            [spot(b, 109.8, u, v) for u, v in ((-3.2, -0.1), (-2.95, -0.1), (-2.95, 1.1), (-3.2, 1.1))],
            SR,
            LR2,
            INK,
            icon="return arrow: bar",
        )
# logo of the app maker on the platter, on the side of the line
c0, s0 = math.cos(math.radians(LINE)), math.sin(math.radians(LINE))
P.brand(
    [r3(C[0] + 3), 106.5, r3(C[0] + 32.5), 122.0],
    "B_PLATTER+V_HUB",
    "logo of the app maker, white, on the platter: radius 4 to 32 on the side of the line, two words above each other; it turns with the platter",
    level=4.75,
)
# raised words of the socket bay
E3 = "#55585b"
for t, r in (
    ("USB", (161.0, 11.0, 166.4, 13.1)),
    ("iOS CABLE", (134.4, 10.8, 148.7, 12.9)),
    ("OFF", (126.1, 17.5, 129.5, 19.4)),
    ("ON", (118.7, 17.5, 122.3, 19.4)),
    ("SPEAKER", (118.2, 13.6, 130.5, 15.6)),
    ("R", (113.3, 13.4, 114.7, 15.4)),
    ("L", (97.2, 13.3, 98.4, 15.3)),
    ("MASTER OUT", (93.7, 10.5, 111.2, 12.6)),
    ("PHONES", (77.0, 13.4, 87.6, 15.5)),
    ("OUT(L/R)", (75.3, 10.0, 88.8, 12.5)),
    ("DC12V", (61.5, 10.2, 68.4, 12.4)),
):
    P.text(
        t,
        list(r),
        "B_REAR",
        face="right",
        color=E3,
        raised_mm=est(0.3, "raised letters of the moulding, only their shading shows", 0.15),
        note="raised on the bay wall at x 321.6, same colour as the case",
    )
P.print(
    "printed_icon",
    [161.2, 14.1, 168.2, 15.8],
    "B_REAR",
    face="right",
    icon="polarity sign, raised: a diamond, an open ring with a line into its middle, a diamond, on one line (minus outside, plus inside)",
    color=E3,
)
P.print("printed_icon", [160.7, 26.8, 166.4, 28.6], "B_REAR", face="right", icon="USB trident (raised)", color=E3)
P.prints["right"][-2]["rect"] = [61.2, 14.1, 68.2, 15.8]

# ---- 6. proof and words -----------------------------------------------------------------------------------------------------------------------
for k, src, n in (
    ("AF", "MAKER", "maker's low picture"),
    ("P07", "B_TOP", "Bonedo, whole top"),
    ("P09", "B_JACK", "Bonedo, from the sockets"),
    ("TOP", "U_TOP", "used unit, straight from above"),
    ("P10", "B_PANEL", "Bonedo, panel close-up"),
    ("P11", "B_PLATTER", "Bonedo, platter close-up"),
    ("P15", "B_HOLD", "Bonedo, with the holder"),
    ("CY", "MAKER2", "maker's picture from above"),
    ("RB", "B_REAR", "Bonedo, socket side"),
    ("SD", "U_SIDE", "used unit, long side"),
    ("FR", "U_END", "used unit, narrow end"),
    ("BT", "U_UNDER", "used unit, underside"),
):
    P.camera_file(src, f"work/cam-{k}.json", name=f"{n} (photo)")
P.gaps = [
    "The size on our list, 420 x 230 x 60 mm, is wrong. Casio's user's guide says 344.7 x 232.0 x 66.8 mm; the drawings and pictures agree within 0.3 %.",
    "Casio's own manual PDF stands behind terms to accept, so it was left (link kept). The guide was read from the openly shown page pictures of manualsdir.com: pixel drawings at 1.5 to 2.3 px per mm, no vector drawing.",
    "No inside picture, no teardown, no exploded view, no spare parts found: wall thickness, platter bearing, thickness of the platter, depth of wells and what lies under the keys are estimates.",
    "Shelf behind the skirt: its floor height is an estimate (28.6 above the desk, +- 1.5). Seen only from below.",
    "The holder, the adaptor and the cable are sized from one picture (+- 5 to 10 %).",
    "The outlined letters A and B on the ring are given with place and height only.",
    "The top of the ring slopes 7 degrees; its prints lie on level films in the check build, so they float or sink by up to 0.2 mm there. Lay them on the slope in the model.",
    "looked for pictures on Bonedo, Yahoo Auctions Japan (five listings), Audiofanzine, Bax Music, Mynavi, DJ TechTools, DJWORX, Engadget, CDM, Synthtopia, Algoriddim. These turned the tool away: Thomann, Reverb, eBay, Gear4music, zZounds, Soundhouse, casio.com product pages.",
    "The checker's 'overlap' warnings (platter or knobs against ring keys) compare boxes round curved keys. The real outlines are 8.7 apart at the platter; the assembled model shows none touching.",
    "Cameras of the used unit's side, underside and narrow-end pictures are weaker (1.8, 1.5 and 0.4 mm on test marks, the first two at the picture's edges): use them for shape, not for places.",
    "Case mould: fillets between tub, shelf and legs are drawn as straight bevels here; read their softness from the underside pictures.",
]
P.brief = dict(
    summary="A one-platter controller shaped like a teardrop: piano-black top with a 181 mm flat black platter in a ring of 16 milky keys, two pointed arms with silver knobs and slanted sliders, a sunk key panel between them, on a matt black case with legs, hand grips, speaker and battery bay underneath.",
    start_from="Nothing measured shares its case. The red Casio XW-PD1 has the same case with 16 pads instead of the platter; the Casio XW-J1 is another shape.",
    new_shapes=[
        "teardrop case with a fork at the narrow end",
        "ring keys that lean with a cone",
        "flat platter with bare brushed rings",
        "knobs with two flats that fade into a flared foot",
        "bowed slider cap",
        "boat-shaped underside with grips and legs",
    ],
)
P.play = [
    "The unit is used from both long sides: solid frames and upright words count for the right hand on the platter (RIGHT SCRATCH), dashed frames and turned words for the left (LEFT SCRATCH).",
    "PLAY/II: starts and stops the deck. CUE 1 to 3: cue points; with SHIFT they are cleared.",
    "Platter: turns by hand, scratches and searches. Sliders: cross fader and FX parameter change places with the scratch side.",
    "Keys glow red when their function is on.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
