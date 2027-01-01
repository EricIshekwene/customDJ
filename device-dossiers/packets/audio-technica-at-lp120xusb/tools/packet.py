"""AT-LP120XUSB packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
x from the left edge, y from the rear edge toward the player, z above the desk, all in mm."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("audio-technica-at-lp120xusb", raw=os.environ.get("RAW", "/home/user/raw/audio-technica-at-lp120xusb"), kit=KIT)
M = "manual/AT-LP120XUSB_UM_162501380_V1_FR_web_190605.pdf"
P.source("M4", M, page=4, title="User manual, top view (true-to-scale line drawing)", tag="drw", tol=0.3)
P.source("M5", M, page=5, title="User manual, front and rear view (true-to-scale line drawings)", tag="drw", tol=0.3)
P.source(
    "M6", M, page=6, title="User manual, tonearm close-up (line drawing 6.5 times larger than the top view)", tag="drw", tol=0.2
)
P.source("M15", M, page=15, title="User manual, drawing with the outer dimensions 452.0, 352.0 and 141.6")
P.source("M16", M, page=16, title="User manual, specifications")
S = P.source
S("TOP", "ldlc_LD0005241413_2.jpg", title="Maker shot straight from above, black, 1600 px")
S("FRONT", "did_ATLP120XUSBHCBK-1.jpg", title="Maker shot, high front view, black, 4080 px")
S("HERO", "did_ATLP120XUSBHCBK-2.jpg", title="Maker shot, three-quarter view from the right, black, 4080 px")
S(
    "LEFT",
    "shopify_366220-Product-0-I-638917004246140037.jpg",
    title="Maker shot, three-quarter view from the left, black, 2048 px",
)
S("SILVER", "ldlc_LD0005241508_2.jpg", title="Maker shot, high front view, silver")
S(
    "REAR",
    "shopify_120x-back_c8c1dff1-77f6-4a75-9f39-db85e4730eaa.jpg",
    title="Real photo straight from behind, black (Turntable Lab)",
)
S("COVER", "shopify_lp120x-black-coveron.jpg", title="Black unit with the cover closed (Turntable Lab)")
S("ARMCU", "shopify_lp120x-antiskate.jpg", title="Real close-up, arm base, black (Turntable Lab)")
S("WELLCU", "shopify_lp120x-directdrive.jpg", title="Real close-up, platter off, black (Turntable Lab)")
S("SHELLB", "shopify_lp120x-cartridge.jpg", title="Real close-up, headshell and cartridge, black (Turntable Lab)")
S("WEIGHT", "turntablelab_audiotechnica-counterweight.jpg", title="Spare weight 702-120X-133 of the black unit")
S("COVERP", "turntablelab_audiotechnica-lp120x-dustcover.jpg", title="Spare dust cover")
P.source(
    "CMP",
    url="https://turntablelab.com/blogs/guides/audio-technica-at-lp120x-vs-at-lp120-turntable-comparison-review",
    kind="page",
    title="Shop comparison of the AT-LP120X with the older AT-LP120",
)
S("BELOW", "ifixit_fjiqNyJpZApavkhJ.full.jpg", title="Real photo straight from below, 4032 px (iFixit guide)")
S("BELOW2", "ifixit_VsYVLCJQjMUNnUu1.full.jpg", title="Real photo straight from below, other screws marked (iFixit guide)")
S("OPEN_TOP", "ifixit_KSv1SPvlkkgCDwl1.full.jpg", title="Real photo from above, platter on (iFixit guide)")
S("WELL", "ifixit_OiQTBWiZ1OtXJyL3.full.jpg", title="Real photo from above, platter off (iFixit guide)")
A_ = "theaudiophileman_Screenshot-2021-05-20-at-%s-scaled-1.jpg"
for k, n, t in (
    ("KEYS", "16.55.01", "START/STOP, speed keys, power knob and strobe legend from above"),
    ("LAMP", "16.55.46", "target light in its jack"),
    ("LAMPF", "16.56.11", "target light from the front"),
    ("BASE", "16.56.50", "arm base from the front right"),
    ("KNOB", "16.57.11", "power knob and its window recess"),
    ("SHELL", "16.58.00", "headshell straight from above"),
    ("PLAT", "16.59.36", "platter without its mat"),
    ("WELLS", "16.59.58", "platter off"),
    ("PITCH", "17.00.24", "pitch slider and scale"),
    ("BAY", "17.01.13", "socket bay"),
):
    S(k, A_ % n, title="Real close-up, silver unit (review of theaudiophileman.com): " + t)
S(
    "LIT",
    "marktplaats_c20fe07a-133a-42b5-a8a5-ed4b83e4fdca.jpg",
    title="Real photo of a used unit straight from above: pitch slider with its lamps lit",
)
S(
    "CART",
    "futurecdn_vpXnQoZxw4bV3L2NLH2EBH.jpg",
    title="Real close-up, silver unit: headshell, cartridge and lead wires from the front left",
)

DY = (
    -0.48
)  # the top view of the manual is drawn 352.96 deep; the published 352.0 is reached when its places move .48 to the rear (proof: platter to pivot 214.5)
T, F, R = P.drawing("work/top.json", "M4"), P.drawing("work/front.json", "M5"), P.drawing("work/rear.json", "M5")
t4 = lambda v, how=None, tol=0.3: drw(v, "M4", how, tol)
f5 = lambda v, how=None, tol=0.3: drw(v, "M5", how, tol)
a6 = lambda v, how=None, tol=0.2: drw(v, "M6", how, tol)
two = lambda v, how="both angled maker pictures, cameras solved on the strobe dots", tol=0.5: photo(v, "FRONT+HERO", how, tol)
low = lambda v, how="photo from below, camera solved on case edges, foot centres and hinge holders", tol=2.0: photo(
    v, "BELOW", how, tol
)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(452, "M15"), pub(352, "M15")
H = f5(72.22, "top line of the case, front and rear view agree")
CX, CY = t4(179.98, "platter circles"), t4(175.0, "platter circles, places moved .48 to the rear")
PX, PY, AX = a6(379.05, "pivot circles"), a6(94.97, "pivot circles"), f5(107.47, "middle of the arm body and tube")
FY0, FY1 = low(40.5), low(314.0)
FEET = [(f5(38.46), FY0), (f5(413.57), FY0), (f5(38.46), FY1), (f5(413.57), FY1)]
P.identity = dict(
    brand="Audio-Technica",
    model="AT-LP120XUSB",
    maker="Audio-Technica Corporation",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2019, "M16", "issue date 2019.06 of the manual"),
    status="on sale",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black AT-LP120XUSB-BK", "silver AT-LP120XUSB-SV"],
)
P.body(
    W,
    D,
    H,
    f5(22.71, "top of the round feet"),
    corner_r=photo(3.0, "BELOW+HERO", "small round corners", 1.5),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(141.6, "M15", "with the closed dust cover"),
        weight_kg=pub(8.0, "M16", "without the dust cover"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=f5(32.21, "lower edge of the painted case"),
        belly_above_desk_mm=f5(9.71, "lowest face of the bottom cover"),
        overall_height_mm=f5(128.0, "pivot screw on the arm bracket"),
        cover_top_mm=f5(141.65, "closed dust cover"),
    ),
    feet=dict(
        count=4,
        dia_mm=66.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=66.0,
        shape="hollow black plastic ring on a cone, rubber disc in the middle",
    ),
    engine=dict(
        body_color="#2b2a2b",
        face_color="#2b2b2d",
        top_color="#2f2f31",
        legend_color="#e6e6e6",
        legend_dim_color="#bdbdbd",
        top_roughness=0.45,
        top_metalness=0.15,
    ),
)
P.materials = [
    dict(
        part="case and top face",
        material="ABS (moulded mark >ABS< inside)",
        finish="fine metallic satin paint, anthracite; silver on the other version",
        color="#2f2f31",
        src="HERO",
    ),
    dict(part="bottom cover and feet", material="ABS", finish="black, fine grain", color="#141415", src="BELOW"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black strobe band with raised metal dots",
        color="#b9b9bb",
        src="HERO",
    ),
]
P.specs = dict(
    drive="direct drive, DC motor",
    speeds="33 1/3, 45, 78 rpm (78: both keys)",
    tempo_range_pct="+-8, +-16",
    starting_torque="over 1.0 kgf cm",
    wow_flutter="0.2 % WRMS",
    signal_to_noise_db="over 50",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    effective_length_mm=230.5,
    overhang_mm=16,
    tracking_force_g="0 to 4",
    cartridge="AT-VM95E on AT-HS6 headshell",
    phono_gain_db=36,
    output_mv="4 PHONO, 240 LINE",
    power="12 V DC adapter, 2.8 W",
    usb="type B, USB 1.1",
    weight_kg=8.0,
)
P.io = [
    dict(panel="rear", what="PHONO/LINE switch", count=1),
    dict(panel="rear", what="RCA socket", count=2),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="top", what="jack for the target light", count=1),
]
P.check("depth of the top view against the published depth", 352.96, 352.0, "M15", 0.3)
P.check("height with the closed cover", 141.65, 141.6, "M15", 0.1)
P.check(
    "pivot to spindle: published effective length 230.5 less overhang 16",
    math.hypot(float(PX) - float(CX), float(PY) - float(CY)),
    214.5,
    "M16",
    0.1,
)
P.check(
    "strobe row 1: dots for 78.26 rpm at 60 Hz in the 45 rpm row (160 x 45 / 60 = 120 flashes per second)",
    160 * 45 / 60,
    120,
    "M4",
    0.1,
)
P.check("strobe row 3: 216 dots at 33 1/3 rpm", 216 * 33.3333 / 60, 120, "M4", 0.1)
P.check("printed scale against the front view: width of the pitch cap", 16.34, 16.5, "M5", 1.5)

# ---- case ----------------------------------------------------------------------------------------------------------------
P.part(
    "case",
    "Case (upper shell), walls",
    "chassis",
    dict(w=W, d=D, h=f5(40.01, "from 32.21 to 72.22")),
    dims=dict(
        corner_r=photo(3.0, "BELOW+HERO", tol=1.5),
        top_corner_r=photo(2.0, "HERO", tol=1.5),
        top_bevel_run=f5(1.03),
        top_bevel_rise=f5(1.0),
        wall_lean=f5(0.94, "over 36 mm"),
        bottom_bevel_run=f5(0.93),
        bottom_bevel_rise=f5(3.01),
        pocket_w=f5(448.06, "inside the bevel"),
        pocket_d=f5(348.06, "inside the bevel"),
        pocket_depth=est(3.0, "wall of a moulded shell", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.93, 0], [0, 3.01], [0.94, 39.02], [1.97, 40.01]], w=452, d=352, r=3),
            dict(box=[448.06, 348.06, 10], r=1.2, at=[0, 0, 37.01], cut=True),
            dict(box=[442.0, 342.0, 60], r=2, at=[0, 0, -5], cut=True),
            dict(xy=[[-100.3, -190], [100.3, -190], [100.3, -160], [-100.3, -160]], h=20.0, at=[0, 0, -0.01], cut=True),
        ],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="ABS",
    colour="#2b2a2b",
    finish="fine metallic satin paint, anthracite",
    detail=[
        "A plain box; the walls lean in by 1 mm toward the top, a 1 mm bevel runs round the top edge, a soft one below.",
        "Walls and top face are one moulding: the packet splits it in case and top_cover only so that every opening can be cut. Build it without a seam.",
        "The rear wall is cut out from x 125.7 to 326.3 up to 52.2 above the desk: the socket bay lies behind it.",
    ],
    refs=[
        ("M5", "front and rear view with bevels"),
        ("M15", "outer dimensions"),
        ("HERO", "front right corner and both walls"),
        ("FRONT", "front wall"),
        ("REAR", "rear wall with the bay"),
    ],
    build=[
        "Rounded box with the bevels of the profile, walls 5 mm (estimate), open below.",
        "Cut the socket bay out of the rear wall.",
        "Join it with top_cover to one body.",
    ],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Case (upper shell), top face",
    "plate",
    dict(w=f5(448.06), d=f5(348.06), h=est(3.0, "wall of a moulded shell", 1.0)),
    dims=dict(corner_r=photo(1.2, "HERO", tol=1)),
    look=dict(type="plate"),
    material="ABS",
    colour="#2f2f31",
    finish="fine metallic satin paint, anthracite, printing white",
    refs=[
        ("M4", "every opening"),
        ("TOP", "printing and colours"),
        ("FRONT", "surface"),
        ("WELL", "one moulding with the well under the platter"),
    ],
    build=["Flat face of the shell.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
P.part(
    "platter_well",
    "Well under the platter",
    "ring",
    dict(
        dia=t4(336.18, "outer circle round the platter"),
        h=est(6.0, "it lies hidden under the platter; the photos with the platter off show three shallow steps", 3),
    ),
    dims=dict(
        opening_dia=t4(336.18),
        step_1_dia=photo(269, "WELLS", "ring step", 6),
        step_2_dia=photo(190, "WELLS", "ring step", 6),
        hub_hole_dia=photo(33, "WELLS", "hole for the motor shaft", 4),
    ),
    profile=dict(
        kind="revolve",
        base="6 below the top face",
        rz=[
            [16.5, 0],
            [168.09, 0],
            [168.09, 6.0],
            [167.2, 5.0],
            [166.6, 3.0],
            [134.5, 3.0],
            [131, 1.6],
            [98, 1.6],
            [95, 3.2],
            [16.5, 3.2],
            [16.5, 0],
        ],
        c="est",
        src="WELLS+M4",
        tol=2,
    ),
    look=dict(type="ring"),
    material="ABS, one moulding with the case",
    colour="#29292b",
    finish="as the top face",
    detail=["Only the gap of 2 mm between platter and case shows it.", "Six screw holes and the motor shaft lie in it."],
    refs=[("M4", "outer circle"), ("WELL", "steps, black"), ("WELLS", "steps, silver"), ("WELLCU", "steps and shaft close up")],
    build=["Shallow round well with three ring steps.", "Leave the inside out when the platter stays on."],
    unknown=["depth of every step"],
)


# bottom cover: plan from the photo from below, heights from the rear and front view
def arc_xy(cx, cy, r, a0, a1, n=8):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
        ]
        for i in range(n + 1)
    ]


def belly(g, r):  # outline about the middle (226, 176): g = how much smaller; round recesses for the feet
    x0, x1, y0, y1 = -187.8 + g, 187.8 - g, -138.0 + g, 124.0 - g
    fx, fy0, fy1 = 187.55, -135.5, 138.0
    r = r + g
    a = lambda cx, cy, x=None, y=None: math.degrees(
        math.atan2(
            (y - cy) if y is not None else -math.copysign(math.sqrt(r * r - (x - cx) ** 2), cy),
            (x - cx) if x is not None else -math.copysign(math.sqrt(r * r - (y - cy) ** 2), cx),
        )
    )
    q = arc_xy(-fx, fy0, r, a(-fx, fy0, y=y0), a(-fx, fy0, x=x0)) + arc_xy(-fx, fy1, r, a(-fx, fy1, x=x0), a(-fx, fy1, y=y1))
    return q + [[-u, v] for u, v in reversed(q)]


B0, B1 = belly(0, 48.5), belly(1.6, 48.5)
SCREWS = [
    (365.0, 34.0),
    (88.5, 34.0),
    (437.7, 72.1),
    (437.2, 177.5),
    (437.5, 277.7),
    (13.7, 73.9),
    (14.2, 178.3),
    (14.1, 251.0),
    (365.8, 336.9),
    (225.8, 337.0),
    (117.8, 337.2),
]
HOLES = [
    (248.9, 175.7, 10.8),
    (109.3, 175.7, 10.8),
    (213.8, 155.6, 7.0),
    (145.2, 155.8, 7.0),
    (179.6, 215.0, 7.0),
    (275.4, 50.5, 7.0),
    (175.3, 50.7, 7.0),
]
P.part(
    "bottom_cover",
    "Bottom cover",
    "chassis",
    dict(w=low(446.0, tol=1.5), d=low(346.0, tol=1.5), h=f5(26.5, "from 9.71 up into the case")),
    dims=dict(
        belly_z=f5(9.71),
        belly_x0=f5(38.23),
        belly_x1=f5(413.76),
        belly_y0=low(38.0),
        belly_y1=low(300.0),
        ramp_y1=low(325.0),
        ramp_w=low(292.0, "between the recesses of the front feet", tol=4),
        ledge_z=f5(32.21),
        foot_recess_r=low(48.5, tol=1.5),
        pod_z=f5(28.71),
        bay_x0=f5(125.7),
        bay_x1=f5(326.3),
        bay_floor_z=f5(19.21),
        bay_floor_y=low(36.0, tol=3),
        screw_hole_dia=low(7.6, tol=1),
        motor_screw_hole_dia=low(10.8, tol=1),
        groove_w=low(2.0, tol=0.7),
    ),
    profile=dict(
        kind="solids",
        base="9.71 above the desk",
        solids=[
            dict(xy=B1, h=1.5),
            dict(xy=B0, h=21.3, at=[0, 0, 1.4]),
            dict(pts=[[123.0, 0.8], [149.0, 22.6], [123.0, 22.6]], d=292.0, turn=90),
            dict(box=[446, 346, 5.5], r=2, at=[0, 0, 22.4]),
        ]
        + [dict(box=[56.9, 56.9, 3.6], r=20, at=[a, b, 19.0]) for a in (-193.04, 193.04) for b in (-139.0, 141.5)]
        + [dict(box=[200.6, 140, 40], r=0.5, at=[0, -208.0, 9.5], cut=True)]
        + [dict(cyl=[7.6, 14], at=[round(x - 226, 2), round(y - 176, 2), 21.0], cut=True) for x, y in SCREWS]
        + [dict(cyl=[d, 12], at=[round(x - 226, 2), round(y - 176, 2), -1.0], cut=True) for x, y, d in HOLES]
        + [
            dict(box=[1.9, l, 1.4], r=0.9, at=[s * u, round(y - 176, 1), 21.9], cut=True)
            for s in (-1, 1)
            for u in (208.6, 214.6, 220.2)
            for y, l in ((144.0, 56.0), (210.0, 54.0))
        ],
        c="photo",
        src="BELOW+M5",
        tol=2,
    ),
    look=dict(type="chassis"),
    material="ABS",
    colour="#141415",
    finish="black, fine grain; the ramp at the front is smooth",
    detail=[
        "One tub: a flat belly 22.5 mm deep, with round recesses for the four feet, a steep smooth ramp at the front and a flat ledge round it on which the finger grips lie.",
        "Three finger grooves at each side in two runs (y 116 to 172 and 183 to 237).",
        "13 long cross screws and 2 short ones sit deep in round holes; three more plain holes and one round moulding mark (dia 14.3 at 225.8, 176.2).",
        "Raised moulded frames near the rear edge with warning words and two triangles; the words are in prints with face bottom only as this note: x 129 to 221 and 250 to 304, y 56 to 90.",
    ],
    refs=[
        ("BELOW", "whole underside"),
        ("BELOW2", "the same with other screws marked"),
        ("M5", "belly, ledge and bay floor from behind"),
        ("REAR", "bay floor and belly from behind"),
        ("HERO", "ledge over the foot"),
    ],
    build=[
        "Slab with the belly outline, 1.5 mm softer at its lower edge.",
        "Ledge plate, ramp at the front, pods over the feet.",
        "Cut the socket bay, the screw holes and the grip grooves.",
    ],
    unknown=["places are good to 2 mm: one photo", "depth of the screw holes", "exact shape of the pods over the feet"],
)
P.part(
    "bottom_screw",
    "Screw of the bottom cover",
    "screw",
    dict(dia=photo(5.6, "BELOW", "head deep in its hole", 1.0), h=est(2.2, "usual pan head", 0.7)),
    look=dict(type="screw"),
    dims=dict(drive="PH1", count=13),
    material="steel",
    colour="#17171a",
    finish="black",
    refs=[("BELOW", "heads in their holes"), ("BELOW2", "the same")],
    build=["Pan head with a cross recess, about 6 mm deep in the hole."],
    unknown=["thread length"],
)
NECK = [[19.25, 0], [18.9, 0.5], [17.0, 1.6], [14.6, 2.8], [11.6, 4.4], [9.6, 5.6], [8.85, 5.98]]
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=f5(38.5), h=f5(5.98, "from 22.72 to 28.70")),
    dims=dict(top_dia=f5(17.7)),
    profile=dict(kind="revolve", rz=[[0, 0]] + NECK + [[0, 5.98]], c="drw", src="M5", tol=0.4),
    look=dict(type="foot"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("M5", "hollow curve between foot and case"), ("REAR", "bright glint in the gap"), ("BELOW", "cone behind the foot")],
    build=["Revolve the profile."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=f5(66.02), h=f5(21.21, "from 1.5 to 22.71")),
    dims=dict(ring_wall=photo(3.0, "BELOW", "wall of the hollow ring", 0.8), rib_count=8, disc_dia=low(43, tol=2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 6.0],
                    [30.0, 6.0],
                    [30.0, 0.3],
                    [30.4, 0],
                    [32.3, 0],
                    [32.9, 0.75],
                    [33.01, 1.6],
                    [32.85, 20.4],
                    [32.1, 21.21],
                    [0, 21.21],
                ]
            )
        ]
        + [
            dict(
                box=[9.5, 1.0, 5.0],
                at=[
                    round(25.6 * math.cos(math.radians(k * 45 + 10)), 2),
                    round(25.6 * math.sin(math.radians(k * 45 + 10)), 2),
                    1.2,
                ],
                turn=k * 45 + 10,
            )
            for k in range(8)
        ]
        + [dict(cyl=[43.0, 6.2], at=[0, 0, 0])],
        c="drw",
        src="M5+BELOW",
        tol=0.6,
    ),
    look=dict(type="foot"),
    material="plastic, shock-absorbing",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "A smooth ring 66 mm wide; from below it is hollow with eight thin ribs and holds a grey rubber disc.",
        "The feet turn to level the unit.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("M5", "outline"), ("BELOW", "hollow side with ribs"), ("HERO", "right front foot"), ("REAR", "both rear feet")],
    build=["Revolve the profile.", "Eight ribs inside."],
    unknown=["thread and travel", "depth of the hollow"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=f5(39.5), h=f5(1.5)),
    dims=dict(hole_dia=low(10.6, tol=1.5)),
    profile=dict(kind="revolve", rz=[[5.3, 0], [19.75, 0], [19.75, 1.5], [5.3, 1.5], [5.3, 0]], c="drw", src="M5", tol=0.3),
    look=dict(type="foot"),
    material="rubber",
    colour="#5a5a58",
    finish="matt grey",
    refs=[("M5", "pad under the ring"), ("BELOW", "grey disc with its hole")],
    build=["Flat disc with a round hole in the middle."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
Z0 = 45.0  # the hinge holder is placed at this height
P.part(
    "hinge_holder",
    "Hinge holder",
    "hinge",
    dict(w=f5(53.02), hgt=f5(30.51, "from 28.21 to 58.72"), protrude=t4(14.6, "the socket stands out furthest", 0.4)),
    dims=dict(
        plate_thick=t4(1.2, tol=0.4),
        plate_w_top=f5(51.7),
        holder_w=t4(47.02),
        holder_protrude=t4(6.2, "step beside the socket", 0.6),
        socket_w=t4(18.51),
        socket_open_w=f5(17.5),
        socket_floor_z=f5(35.7),
        seat_dia=f5(6.0),
    ),
    profile=dict(
        kind="solids",
        base="rear wall; the point is x and z 45.0",
        solids=[
            dict(xy=[[-25.85, -13.72], [25.85, -13.72], [26.51, 16.0], [25.7, 16.79], [-25.7, 16.79], [-26.51, 16.0]], h=1.2),
            dict(xy=[[-23.5, -12.6], [23.5, -12.6], [23.5, 15.4], [-23.5, 15.4]], h=5.0, at=[0, 0, 1.2]),
            dict(xy=[[-9.25, -13.6], [9.25, -13.6], [9.25, 11.3], [-9.25, 11.3]], h=8.4, at=[0, 0, 6.2]),
            dict(box=[15.0, 30, 6.4], at=[0, -6.5, 6.6], cut=True),
        ]
        + [dict(cyl=[7.0, 3], at=[a, b, 4.4], cut=True) for a in (-16.5, 16.5) for b in (-7.6, 4.8)],
        c="drw",
        src="M5+M4",
        tol=0.5,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=[
        "A flat pad on the wall, a holder with four screws and in the middle a socket that is open at the top; the hinge tongue of the dust cover drops into it."
    ],
    refs=[
        ("M5", "front of it with four screws"),
        ("M4", "how far it stands out"),
        ("REAR", "both holders"),
        ("TOP", "socket from above"),
    ],
    build=["Pad, holder and socket from the solids of the profile.", "Cut the socket from above and the four screw seats."],
    unknown=["depth of the socket below the visible floor"],
)
P.part(
    "hinge_screw",
    "Screw of the hinge holder",
    "screw",
    dict(dia=f5(6.0), h=est(2.0, "usual pan head", 0.5)),
    dims=dict(cross_w=f5(3.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M5", "eight heads"), ("REAR", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
BAYY = low(34.0, "the floor of the bay ends 36 behind the rear edge in the photo from below; the panel stands on it", 4)
P.part(
    "socket_panel",
    "Socket panel in the bay",
    "plate",
    dict(w=f5(200.6, tol=2), hgt=f5(33.0, "from 19.21 to 52.22"), protrude=est(2.0, "usual wall", 0.8)),
    dims=dict(corner_r=f5(3.4), set_back=BAYY),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-100.3, 16.5],
                    [-100.3, -13.1],
                    [-99.2, -15.5],
                    [-96.9, -16.5],
                    [96.9, -16.5],
                    [99.2, -15.5],
                    [100.3, -13.1],
                    [100.3, 16.5],
                ],
                h=2.0,
            )
        ],
        c="drw",
        src="M5",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="ABS",
    colour="#1f1f21",
    finish="satin black, printing light grey",
    refs=[("M5", "outline with every socket"), ("REAR", "panel in the bay, black"), ("BAY", "silver unit")],
    build=["Flat panel deep in the bay."],
    unknown=["how deep it stands: 34 +- 4"],
)
P.part(
    "bay_frame",
    "Roof and side walls of the bay",
    "other",
    dict(w=f5(204.6), d=low(34.0, tol=4), h=f5(20.0, "from 33.0 to 53.4")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[204.6, 34.0, 2.0], at=[0, 0, 19.2]),
            dict(box=[2.0, 34.0, 20.0], at=[-101.3, 0, 0]),
            dict(box=[2.0, 34.0, 20.0], at=[101.3, 0, 0]),
        ],
        c="photo",
        src="REAR+BELOW",
        tol=2,
    ),
    look=dict(type="other"),
    material="ABS, one moulding with the case",
    colour="#1f1f21",
    finish="satin",
    refs=[("REAR", "right side wall and roof"), ("BELOW", "notch seen from below")],
    build=["Three walls from the rear wall in to the socket panel; join them with the case."],
    unknown=["draft of the walls"],
)
RCA = lambda c: dict(
    kind="solids",
    solids=[
        dict(rz=[[0, 0], [5.02, 0], [5.02, 1.0], [4.6, 1.3], [0, 1.3]], colour="#c9a65a", metal=True),
        dict(rz=[[2.9, 1.0], [4.1, 1.0], [4.1, 7.6], [3.7, 8.0], [2.9, 8.0], [2.9, 1.0]], colour="#c9a65a", metal=True),
        dict(rz=[[1.5, 1.0], [3.2, 1.0], [3.2, 7.4], [1.5, 7.4], [1.5, 1.0]], colour=c),
    ],
    c="drw",
    src="M5",
    tol=0.5,
)
for k, n, c in (("rca_r", "RCA socket R", "#a3202b"), ("rca_l", "RCA socket L", "#e8e6de")):
    P.part(
        k,
        n,
        "socket",
        dict(dia=f5(10.04), protrude=est(8.0, "usual RCA socket", 1.5)),
        dims=dict(ring_dia=f5(6.0), hole_dia=f5(3.0), recess_dia=photo(12.0, "REAR", "round seat in the panel", 1)),
        profile=RCA(c),
        look=dict(type="socket", style="rca"),
        material="gilt metal, coloured insert",
        colour=c,
        finish="gilt, satin",
        standard="rca-female",
        refs=[("M5", "three circles"), ("REAR", "gilt ring, coloured inside"), ("BAY", "silver unit")],
        build=["Use the shared RCA socket: gilt shell, coloured insert."],
    )
P.part(
    "ground_post",
    "Ground post",
    "screw",
    dict(dia=f5(6.8), h=est(7.0, "it stands well out of the panel in the photo", 2)),
    dims=dict(slot_w=f5(1.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.0, 3.0]),
            dict(cyl=[6.8, 4.6], at=[0, 0, 2.4], bevel=0.5),
            dict(box=[8, 1.2, 1.4], at=[0, 0, 6.0], turn=35, cut=True),
        ],
        c="drw",
        src="M5",
        tol=0.6,
    ),
    look=dict(type="screw"),
    material="nickel-plated metal",
    colour="#cfcfd0",
    finish="bright, ribbed edge",
    refs=[("M5", "circle with its slot"), ("REAR", "slotted head with ribs")],
    build=["Ribbed head with one slot."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=f5(11.1), hgt=f5(10.0), recess=est(0.4, "shell ends just inside the panel", 0.4)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, light tongue",
    colour="#c4c4c6",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("M5", "shell and tongue"), ("REAR", "light tongue"), ("BAY", "silver unit")],
    build=["Use the shared USB-B socket."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=f5(9.3), hgt=f5(11.3), recess=est(9.0, "usual barrel socket", 2)),
    dims=dict(hole_dia=f5(6.0), pin_dia=est(2.1, "usual centre pin", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.3, 11.3, 0.8], bevel=0.2),
            dict(cyl=[6.0, 3], at=[0, -0.6, 0.1], cut=True),
            dict(cyl=[6.0, 0.1], at=[0, -0.6, 0], colour="#050505"),
            dict(cyl=[2.1, 0.7], at=[0, -0.6, 0.05], colour="#d0d0d2", metal=True),
        ],
        c="drw",
        src="M5",
        tol=0.4,
    ),
    look=dict(type="socket", style="dc_barrel"),
    material="black plastic, metal pin",
    colour="#0d0d0e",
    finish="satin",
    standard="dc-barrel-5.5x2.1",
    refs=[("M5", "square with a round hole"), ("REAR", "black square with a pin"), ("BAY", "silver unit")],
    build=["Black square, round hole, pin in the middle."],
    unknown=["pin size: 5.5 x 2.1 is an assumption"],
)
P.part(
    "phono_switch",
    "PHONO/LINE switch",
    "switch",
    dict(w=f5(5.8), hgt=f5(2.7), protrude=est(0.9, "small slide switch", 0.6)),
    dims=dict(knob_w=f5(2.2), travel=est(2.0, "usual slide switch", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[5.8, 2.7, 0.3], colour="#060606"), dict(box=[2.4, 2.3, 1.2], at=[1.4, 0, 0.2], colour="#dadada")],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#dadada",
    finish="light knob in a dark slot",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.0, "usual slide switch", 0.5), positions=["PHONO", "LINE"]),
    refs=[("M5", "slot and knob"), ("REAR", "light knob in its slot")],
    build=["Dark slot, small light knob."],
)
P.part(
    "panel_screw",
    "Screw of the socket panel",
    "screw",
    dict(dia=f5(6.0), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=f5(3.4)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M5", "three heads"), ("REAR", "cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "usb_screw",
    "Screw beside the USB socket",
    "screw",
    dict(dia=f5(4.0), h=est(1.4, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=f5(2.2)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M5", "one small head"), ("REAR", "cross recess")],
    build=["Small pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "label_left",
    "Rating label",
    "plate",
    dict(w=photo(50.5, "REAR", tol=1), hgt=photo(24.0, "REAR", tol=1), protrude=est(0.1, "sticker", 0.1)),
    look=dict(type="label"),
    material="foil sticker",
    colour="#8a8a8b",
    finish="grey, matt, light words",
    printed=["DIRECT DRIVE TURNTABLE", "AT-LP120XUSB   INPUT: 12V 3A", "maker name", "MADE IN CHINA", "S/No field, white"],
    refs=[("REAR", "right end of the rear wall"), ("BAY", "silver unit")],
    build=["Grey sticker; leave logo and approval marks blank."],
)
P.part(
    "label_right",
    "Approval label",
    "plate",
    dict(w=photo(51.0, "REAR", tol=1), hgt=photo(24.5, "REAR", tol=1), protrude=est(0.1, "sticker", 0.1)),
    look=dict(type="label"),
    material="foil sticker",
    colour="#5a5a5b",
    finish="dark grey, matt, light words",
    printed=["Warning and approval text in ten small lines", "maker addresses"],
    refs=[("REAR", "left end of the rear wall as you look at it"), ("BAY", "silver unit")],
    build=["Dark grey sticker with ten lines of small print; leave approval marks blank."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
CONE = lambda r: 75.27 + (164.2 - r) * (83.01 - 75.27) / (164.2 - 150.33) - float(H)
ROWS = [
    (152.14, 180, 1.763, 2.56, 2.10),
    (155.49, 133, 0.745, 3.36, 2.90),
    (158.83, 216, 1.046, 2.56, 2.10),
    (162.17, 160, 0.710, 3.36, 2.90),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=f5(332.0), h=f5(12.91, "from 72.22 to 85.13")),
    dims=dict(
        lip_top_h=f5(3.05),
        cone_angle_deg=f5(29.2),
        cone_top_dia=f5(300.66),
        top_dia=f5(294.98),
        dot_rows=4,
        dot_rise=photo(0.4, "KNOB", "low studs", 0.2),
        dot_small_dia_base=t4(2.56),
        dot_small_dia_top=t4(2.10),
        dot_big_dia_base=t4(3.36),
        dot_big_dia_top=t4(2.90),
    ),
    profile=dict(
        kind="solids",
        base="the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [166.0, 0],
                    [166.0, 2.2],
                    [164.5, 3.05],
                    [164.2, 3.05],
                    [150.33, 10.79],
                    [150.33, 11.26],
                    [147.49, 12.91],
                    [0, 12.91],
                ]
            ),
            dict(rz=[[150.45, 10.47], [163.9, 2.97], [163.9, 3.27], [150.45, 10.77]], colour="#0f0f10"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.4, lean_deg=29.2)
            for r, n, ph, b, t in ROWS
        ],
        c="drw",
        src="M5+M4",
        tol=0.3,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright turned lip and shoulder; the 29 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots, all 689 found one by one on the straight top picture. From the spindle: 180 small, 133 big, 216 small, 160 big.",
        "The top view of the manual draws 182, 158, 216 and 160: its two inner rows are wrong.",
        "The printed legend beside the power knob names the rows: 78 small, big, 33 small, 45 big.",
        "first_deg counts from the rear edge, clockwise seen from above, as the platter stands in the straight top picture; it turns, so only the order inside a row matters.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("M4", "rows from above"),
        ("M5", "outline"),
        ("TOP", "689 dots counted"),
        ("HERO", "dots, lip and shoulder"),
        ("PLAT", "bare platter"),
        ("KEYS", "raised studs close up"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 689 studs from dots."],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Felt mat",
    "other",
    dict(dia=f5(295.1), h=f5(2.11, "from 85.13 to 87.24")),
    dims=dict(hole_dia=t4(7.3, tol=0.5)),
    profile=dict(
        kind="revolve",
        rz=[[3.65, 0], [147.55, 0], [147.55, 2.0], [147.2, 2.11], [3.65, 2.11], [3.65, 0]],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#161616",
    finish="rough black felt, maker logo in grey",
    refs=[("M5", "thickness"), ("TOP", "mat with its logo"), ("KNOB", "felt edge close up")],
    build=["Flat disc with a small hole.", "The logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=t4(7.15), h=f5(12.23, "from 87.24 to 99.47")),
    profile=dict(
        kind="revolve",
        base="top of the mat",
        rz=[[0, 0], [3.575, 0], [3.575, 7.74], [1.285, 11.52], [0.8, 12.0], [0, 12.23]],
        c="drw",
        src="M5",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("M5", "outline"), ("M4", "two circles"), ("REAR", "cone and cylinder"), ("WELLS", "shaft on its brass hub")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
WINDOW = lambda r0, r1, a0=-50.0, a1=50.0: [
    [
        round(r * math.cos(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
        round(r * math.sin(math.radians(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)), 3),
    ]
    for r in (r1, r0)
    for k in range(15)
]  # degrees from the right side, positive toward the player
P.part(
    "power_sleeve",
    "POWER knob, sleeve",
    "knob",
    dict(dia=t4(30.51), h=f5(21.71, "top at 93.93")),
    dims=dict(
        inner_dia=t4(27.9, tol=0.4),
        opening_dia=t4(30.8),
        notch_z=f5(89.9),
        notch_x=f5(16.8),
        window_z0=f5(75.2),
        window_z1=f5(86.7),
        window_floor_r=f5(13.25),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[13.1, 0], [15.25, 0], [15.0, 21.0], [14.4, 21.71], [13.95, 21.71], [13.95, 17.0], [13.1, 17.0], [13.1, 0]]),
            dict(box=[10, 40, 10], at=[-15.35, 0, 17.68], cut=True),
            dict(xy=WINDOW(11, 17, -50, 28), h=14.5, at=[0, 0, 0], cut=True),
        ],
        c="drw",
        src="M5+M4",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metallised plastic (est)",
    colour="#2c2c2e",
    finish="satin anthracite, bright edge; silver on the other version",
    detail=[
        "At the far left the sleeve is cut down 4 mm so that the ribbed edge of the cap can be gripped.",
        "A window with the red strobe lamp sits in its side toward the platter; above it the sleeve goes on as a hood.",
    ],
    refs=[
        ("M4", "plan"),
        ("M5", "outline with notch and window"),
        ("KNOB", "window recess"),
        ("FRONT", "sleeve and red window"),
        ("KEYS", "notch from above"),
    ],
    build=["Revolve the profile, cut the notch on the left and the window on the right.", "Set strobe_window into the side."],
    unknown=["ends of the window round the sleeve: 5 degrees"],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=t4(27.9), h=f5(21.3, "top at 93.5")),
    dims=dict(face_dia=t4(25.61), ribs=est(100, "teeth counted on a quarter of the close-up", 8)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [13.05, 0], [13.05, 17.6], [13.9, 17.7], [13.9, 20.6], [12.9, 21.3], [0, 21.3]],
        c="drw",
        src="M4+M5",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#19191a",
    finish="satin black, fine ribs round the edge, light printing",
    printed=["off", "on", "Power", "arc with two arrow heads from off to on and a short line in its middle"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap between off and on", 20)),
    refs=[
        ("KEYS", "printing and ribs"),
        ("FRONT", "cap in the sleeve"),
        ("M4", "circles and printing"),
        ("KNOB", "from the side"),
    ],
    build=["Revolve the profile, rib the edge.", "Printing lies on the cap."],
)
P.part(
    "strobe_window",
    "Strobe light window",
    "lamp",
    dict(w=f5(7.0, tol=1), d=photo(20.0, "FRONT", tol=2), h=f5(14.5, "top edge of the opening at 86.7")),
    dims=dict(face_r=f5(13.2)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(xy=WINDOW(12.6, 13.25, -48, 26), h=13.9, at=[0, 0, 0.4], colour="#ff2a2a", glow=1.0)],
        c="photo",
        src="FRONT+KNOB",
        tol=1,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff2a22", where="the curved red face glows and lights the dots beside it"),
    material="red plastic over a lamp",
    colour="#e8281f",
    finish="smooth; dark smoke grey when it is off",
    refs=[("FRONT", "red face beside the platter"), ("HERO", "the same from the right"), ("KNOB", "lamp off: grey recess")],
    build=["Curved face 2 mm behind the outside of the sleeve.", "Red light on the dots next to it."],
    unknown=["depth of the recess"],
)
P.part(
    "start_frame",
    "Frame round START/STOP",
    "bezel",
    dict(w=t4(43.02), d=t4(33.01), h=f5(2.0, "top at 74.2", 0.4)),
    dims=dict(opening_w=t4(43.02), opening_d=t4(33.01), wall=t4(1.6, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-21.51, -16.5], [21.51, -16.5], [21.51, 16.5], [-21.51, 16.5]],
                holes=[[[-19.9, -14.9], [19.9, -14.9], [19.9, 14.9], [-19.9, 14.9]]],
                h=2.0,
            ),
            dict(box=[42.0, 32.0, 1.0], at=[0, 0, -1.0]),
        ],
        c="drw",
        src="M4+M5",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    detail=["Its left, right and rear walls stand up, the front is lower: the key ends in front with a bright bevel."],
    refs=[("M4", "two outlines"), ("M5", "height"), ("KEYS", "black frame"), ("KNOB", "raised frame from the side")],
    build=["Raised frame let into the top face."],
)
P.part(
    "start_key",
    "START/STOP button",
    "button",
    dict(w=t4(39.01), d=t4(29.01), h=f5(3.11, "top at 75.33")),
    dims=dict(edge_bevel=f5(0.7)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 2.4], [0.7, 3.11]], r=0.4, c="drw", src="M4+M5", tol=0.3),
    look=dict(type="button", style="metal_top"),
    material="metallised plastic (est)",
    colour="#2d2d2f",
    finish="satin anthracite, bright bevel, white lettering; silver with black letters on the other version",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    printed=["START/STOP"],
    refs=[("M4", "outline and lettering"), ("M5", "height"), ("KEYS", "straight from above"), ("FRONT", "bright front bevel")],
    build=["Flat plate with a bevel.", "White lettering 2.5 mm high."],
)
P.part(
    "key_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=t4(48.52), d=t4(9.2), h=f5(1.0, "top at 73.22")),
    dims=dict(opening_w=t4(48.52), opening_d=t4(9.2), key_pitch=t4(23.76), divider_w=t4(2.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-24.26, -4.6], [24.26, -4.6], [24.26, 4.6], [-24.26, 4.6]],
                holes=[
                    [[-22.9, -3.25], [-0.95, -3.25], [-0.95, 3.25], [-22.9, 3.25]],
                    [[0.95, -3.25], [22.9, -3.25], [22.9, 3.25], [0.95, 3.25]],
                ],
                h=1.0,
            ),
            dict(box=[47.6, 8.4, 0.8], at=[0, 0, -0.8]),
        ],
        c="drw",
        src="M4+M5",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0e0e0f",
    finish="gloss black",
    refs=[
        ("M4", "frame, two openings and divider"),
        ("M5", "height"),
        ("KEYS", "black frame"),
        ("FRONT", "the same on the black unit"),
    ],
    build=["Flat raised frame with two openings."],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=t4(21.76), d=t4(6.2), h=f5(2.5, "top at 74.72")),
    dims=dict(
        top_w=t4(20.16),
        top_d=t4(4.6),
        window_w=t4(4.0),
        window_d=t4(1.5),
        window_x=t4(7.38, "middle of the window from the middle of the key"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.7], [0.8, 2.5]], w=21.76, d=6.2, r=0.3),
            dict(box=[4.0, 1.5, 0.12], at=[7.38, 0, 2.43], colour="#ff1a34", glow=1.0),
        ],
        c="drw",
        src="M4+M5",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#2a2a2c",
    finish="satin anthracite with a bevel; silver on the other version",
    light=dict(colour="#ff1a34", where="only the small window at the right end; both light for 78"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[
        ("M4", "plan with the window"),
        ("M5", "height"),
        ("KEYS", "bevel and window"),
        ("FRONT", "red window of the 33 key lit"),
    ],
    build=["Bevelled bar with a red window 4.0 x 1.5 mm."],
)

# ---- target light, headshell stand, adapter ------------------------------------------------------------------------------
P.part(
    "light_jack",
    "Jack of the target light",
    "socket",
    dict(dia=photo(12.4, "LAMP", "dark hole round the plug", 0.8), h=est(1.0, "flush ring", 0.6)),
    dims=dict(opening_dia=photo(12.4, "LAMP", tol=0.8), plug_dia=photo(8.6, "LAMP", "bright sleeve of the plug", 0.8)),
    profile=dict(
        kind="solids",
        base="6 below the top face",
        solids=[
            dict(rz=[[5.3, 0], [6.2, 0], [6.2, 5.9], [5.6, 6.0], [5.3, 5.5], [5.3, 0]]),
            dict(rz=[[0, 0], [5.3, 0], [5.3, 0.4], [0, 0.4]], colour="#040404"),
            dict(rz=[[0, 0.4], [4.3, 0.4], [4.3, 11.2], [0, 11.2]], colour="#c9c9cb", metal=True),
        ],
        c="photo",
        src="LAMP+WELLS",
        tol=1,
    ),
    look=dict(type="socket", style="jack"),
    material="plastic ring, metal sleeve",
    colour="#101011",
    finish="black ring, bright sleeve",
    detail=["The light is a plug: it can be pulled out, the maker shows the bare jack in its own close-ups."],
    refs=[
        ("LAMP", "hole and sleeve under the light"),
        ("LAMPF", "sleeve from the front"),
        ("WELLS", "bare jack, light taken out"),
    ],
    build=["Round hole with a black ring, bright sleeve standing in it."],
    unknown=["depth"],
)
LS = dict(z0=77.0)
P.part(
    "target_light",
    "Target light",
    "lamp",
    dict(dia=t4(14.0), h=two(22.6, "from 77.0 to its top at 99.6", 1.0)),
    dims=dict(
        bottom_dia=photo(12.0, "LAMP", tol=0.6),
        lens_dia=t4(5.2, tol=0.5),
        lens_z=two(93.1, tol=0.8),
        lens_out=t4(9.6, "end of the lens from the middle"),
        hood_w=t4(8.0, tol=0.5),
    ),
    profile=dict(
        kind="solids",
        base="77.0 above the desk",
        solids=[
            dict(rz=[[0, 0], [5.6, 0], [6.0, 0.5], [6.25, 7], [6.75, 15], [7.0, 20], [7.0, 21.9], [6.6, 22.5], [0, 22.6]]),
            dict(rz=[[0, 0], [4.1, 0], [4.1, 3.0], [3.2, 3.6], [0, 3.6]], at=[-1.9, -4.3, 16.1], axis=[-0.4, -0.9165, -0.05]),
            dict(
                rz=[[0, 0], [2.6, 0], [2.6, 2.3], [2.0, 3.4], [0, 3.9]],
                at=[-2.55, -5.85, 16.0],
                axis=[-0.4, -0.9165, -0.05],
                colour="#dfe9ff",
                glow=0.8,
            ),
        ]
        + [dict(box=[7.0, 1.6, 0.7], at=[2.3, 6.35, z], turn=-20, cut=True) for z in (15.2, 17.3, 19.4)],
        c="photo",
        src="LAMP+LAMPF+M4",
        tol=0.8,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#cfe0ff", where="blue-white light from the lens toward the rear left, on the edge of the platter"),
    material="metal shell",
    colour="#2c2c2e",
    finish="satin anthracite; silver on the other version",
    detail=[
        "A post that gets thinner toward the bottom, flat top with a small bevel.",
        "The lens sits high on the side toward the platter in a small hood; three short grip grooves lie on the opposite side.",
    ],
    motion=dict(kind="pull out", axis="z", travel_mm=None),
    refs=[
        ("M4", "circle with hood and lens"),
        ("LAMP", "shape and hood"),
        ("LAMPF", "three grip grooves"),
        ("FRONT", "post in front of the platter"),
        ("HERO", "blue glint on the platter"),
    ],
    build=[
        "Revolve the profile.",
        "Hood and lens at 23.6 degrees to the left of straight to the rear.",
        "Three grooves in front.",
    ],
    unknown=["height good to 1 mm"],
)
P.part(
    "headshell_stand",
    "Headshell stand",
    "other",
    dict(dia=t4(14.0, "outer edge of the bevel", 0.5), h=est(0.3, "flat rim", 0.2)),
    dims=dict(
        hole_dia=t4(12.54),
        opening_dia=t4(14.0, tol=0.5),
        inner_dia=t4(8.52),
        depth=est(18.0, "a headshell plug goes in", 6),
        slot_w=photo(1.7, "TOP", "groove at the front and rear of the hole", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="12 below the top face",
        solids=[
            dict(rz=[[4.26, 0], [7.0, 0], [7.0, 12.0], [6.27, 11.5], [6.27, 9.6], [4.26, 9.6], [4.26, 0]]),
            dict(box=[1.7, 12.4, 14], at=[0, 0, 1], cut=True),
            dict(rz=[[0, 0], [7, 0], [7, 0.3], [0, 0.3]], colour="#030303"),
        ],
        c="photo",
        src="TOP+M4",
        tol=0.5,
    ),
    look=dict(type="headshell_stand"),
    material="one moulding with the case",
    colour="#1d1d1f",
    finish="dark hole with a soft edge",
    refs=[("M4", "circle and inner outline"), ("TOP", "hole with a ring and two grooves"), ("HERO", "at an angle")],
    build=["Hole with a small bevel, inside a narrower step and a groove at the front and rear for the pin of the shell."],
    unknown=["depth"],
)
P.part(
    "ep_seat",
    "Seat of the 45 adapter",
    "ring",
    dict(dia=t4(42.52), h=est(6.5, "as deep as the adapter", 2)),
    dims=dict(opening_dia=t4(42.52), floor_dia=est(40.0, "dished", 1.5)),
    profile=dict(
        kind="revolve",
        base="6.5 below the top face",
        rz=[[0, 0], [21.26, 0], [21.26, 6.5], [20.9, 6.3], [20.0, 4.4], [20.0, 0.2], [0, 0.2]],
        c="est",
        src="M4",
        tol=1,
    ),
    look=dict(type="ring"),
    material="one moulding with the case",
    colour="#262628",
    finish="as the top face",
    refs=[("M4", "outer circle"), ("WELLS", "empty seat, silver"), ("TOP", "dark ring round the disc")],
    build=["Dished well in the top face."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "45 rpm adapter",
    "other",
    dict(dia=t4(38.73), h=est(6.4, "usual height of an adapter", 2)),
    dims=dict(
        hole_dia=est(7.3, "fits the spindle", 0.2),
        dimple_dia=photo(15.0, "FRONT", "raised ring round the hole", 1.5),
        top_above_face=two(0.6, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="5.8 below the top face",
        solids=[
            dict(
                rz=[
                    [3.65, 0],
                    [19.0, 0],
                    [19.36, 0.4],
                    [19.36, 5.6],
                    [18.7, 6.3],
                    [9.0, 6.4],
                    [7.6, 5.4],
                    [5.0, 5.4],
                    [4.4, 6.3],
                    [3.65, 6.2],
                    [3.65, 0],
                ]
            )
        ],
        c="photo",
        src="FRONT+TOP",
        tol=0.8,
    ),
    look=dict(type="ep_adaptor"),
    material="plastic",
    colour="#161617",
    finish="gloss black",
    refs=[
        ("M4", "circle"),
        ("FRONT", "black disc with a ring round the hole"),
        ("TOP", "the same from above"),
        ("REAR", "edge above the case"),
    ],
    build=["Turned disc with a hole and a round dent.", "It lies loose in its seat."],
    unknown=["its full height"],
)


# ---- tempo ---------------------------------------------------------------------------------------------------------------
def rr(w, d, r, n=5):
    return [
        [
            round(sx * (w / 2 - r) + r * math.cos(math.radians(a + 90 * k / n)), 3),
            round(sy * (d / 2 - r) + r * math.sin(math.radians(a + 90 * k / n)), 3),
        ]
        for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for k in range(n + 1)
    ]


P.part(
    "tempo_well",
    "Pitch slider, sunk plate",
    "plate",
    dict(w=t4(22.19), d=t4(125.93), h=est(3.4, "well with sloped walls", 0.8)),
    dims=dict(
        opening_w=t4(22.19),
        opening_d=t4(125.93),
        opening_corner_r=t4(2.0, tol=0.6),
        floor_w=t4(19.61),
        floor_d=t4(123.35),
        floor_below_face=est(2.4, "walls of 1.3 mm in plan seen at about 60 degrees", 0.8),
        slot_w=t4(2.9),
        slot_len=t4(110.84),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rr(22.19, 125.93, 2.0), holes=[rr(2.9, 110.84, 0.4, 2)], h=1.0)]
        + [
            dict(
                xy=rr(22.19, 125.93, 2.0),
                holes=[rr(19.61 + 2.58 * (k + 1) / 6, 123.35 + 2.58 * (k + 1) / 6, 1.0 + (k + 1) / 6)],
                h=0.4,
                at=[0, 0, 1.0 + 0.4 * k],
            )
            for k in range(6)
        ],
        c="drw",
        src="M4",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="one moulding with the case",
    colour="#2a2a2c",
    finish="as the top face, dark slot with a fine bright edge",
    refs=[
        ("M4", "two outlines and the slot"),
        ("PITCH", "sloped walls, rounded ends"),
        ("FRONT", "dark walls"),
        ("LIT", "straight from above"),
    ],
    build=["Sunk plate with sloped walls and a slot."],
    unknown=["depth"],
)
NAR = [
    [-9.93, -2.2],
    [-9.93, 0.3],
    [-9.4, 0.6],
    [-8.2, 0.75],
    [-7.2, 1.05],
    [-6.3, 1.5],
    [-5.5, 2.1],
    [-4.8, 2.8],
    [-4.1, 3.8],
    [-3.8, 4.5],
    [-3.5, 5.7],
    [-3.4, 6.7],
    [-3.3, 8.2],
    [-2.8, 8.48],
    [2.8, 8.48],
    [3.3, 8.2],
    [3.4, 6.7],
    [3.5, 5.7],
    [3.8, 4.5],
    [4.1, 3.8],
    [4.8, 2.8],
    [5.5, 2.1],
    [6.3, 1.5],
    [7.2, 1.05],
    [8.2, 0.75],
    [9.4, 0.6],
    [9.93, 0.3],
    [9.93, -2.2],
]
P.part(
    "tempo_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t4(16.34),
            d=t4(19.85),
            h=f5(8.48, "ridge at 80.7"),
            color="#252527",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(ridge_d=t4(6.8), line_w=t4(16.2), line_d=t4(0.7), base_below_face=est(2.0, "its foot goes into the well", 0.7)),
    profile=dict(
        kind="two outlines",
        wide=[[-8.17, -2.2], [8.17, -2.2], [8.17, 8.48], [-8.17, 8.48]],
        narrow=NAR,
        c="photo",
        src="M4+M5+PITCH",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic, metallised",
    colour="#252527",
    finish="satin anthracite with bright edges, silver on the other version; one line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=t4(100.0, "printed scale from minus to plus")),
    refs=[
        ("M4", "plan with ridge and line"),
        ("M5", "width and height"),
        ("PITCH", "hollow flanks and ridge"),
        ("FRONT", "cap on the black unit"),
        ("LIT", "from above"),
    ],
    build=["Side outline pulled 16.3 mm wide.", "One line 0.7 mm wide over the ridge."],
)
BTN = lambda ro, ri, rc: dict(
    kind="solids",
    base="1.5 below the top face",
    solids=[
        dict(
            rz=[
                [rc + 0.35, 0],
                [ro, 0],
                [ro, 1.5],
                [ro - 0.25, 1.75],
                [ri + 0.3, 1.3],
                [ri, 0.7],
                [rc + 0.35, 0.5],
                [rc + 0.35, 0],
            ]
        ),
        dict(rz=[[0, 0], [rc, 0], [rc, 1.35], [rc - 0.35, 1.7], [0, 1.85]], colour="#343437"),
    ],
    c="photo",
    src="FRONT+M4",
    tol=0.5,
)
for k, n, ro, ri, rc in (
    ("quartz_button", "QUARTZ button", 8.25, 6.75, 5.75),
    ("range_button", "TEMPO RANGE button", 8.25, 6.4, 5.6),
):
    P.part(
        k,
        n,
        "button",
        dict(dia=t4(16.51), h=est(0.35, "nearly level with the top face", 0.5)),
        dims=dict(ring_inner_dia=t4(2 * ri), cap_dia=t4(2 * rc, tol=0.4), opening_dia=t4(16.51)),
        profile=BTN(ro, ri, rc),
        look=dict(type="button", style="round"),
        material="plastic",
        colour="#0d0d0e",
        finish="gloss black dished ring; cap in the colour of the top face",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual push button", 0.3)),
        refs=[
            ("M4", "circles"),
            ("FRONT", "black ring with a grey cap"),
            ("PITCH", "silver unit"),
            ("LIT", "used unit from above"),
        ],
        build=["Dished gloss ring, slightly domed cap in it."],
        unknown=["depth of the ring"],
    )
P.part(
    "lamp_pill",
    "Lamp of the pitch slider",
    "led",
    dict(w=t4(5.8), d=t4(2.51), h=est(0.1, "flush lens", 0.1)),
    profile=dict(
        kind="solids",
        base=".6 below the top face",
        solids=[
            dict(xy=rr(5.8, 2.51, 1.25), holes=[rr(4.9, 1.6, 0.8)], h=0.65, colour="#101011"),
            dict(xy=rr(4.9, 1.6, 0.8), h=0.5, colour="#ff2440", glow=0.9),
        ],
        c="drw",
        src="M4",
        tol=0.3,
    ),
    dims=dict(opening_w=t4(5.8), opening_d=t4(2.51)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#ff2440", where="pitch lamp: at zero or when QUARTZ is on; 8 or 16 percent lamp: the chosen range"),
    material="plastic",
    colour="#ff2440",
    finish="red, glowing; dark when off",
    refs=[("M4", "three pills"), ("LIT", "two lamps lit"), ("FRONT", "pitch and 8 percent lamps lit"), ("PITCH", "lamps off")],
    build=["Flush pill with a thin dark edge."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
SAME = "the outline is the one measured on the PLX-500 (same maker family); its width, length and height agree with this unit's own drawings within .3"
V = (-0.0821, 0.9966, 0)
U = (0.9056, 0.4242, 0)
HS = (-0.5256, 0.8507, 0)  # along the arm body to the player, along the gimbal, along the headshell
END = (370.565, 265.135)
arm = lambda v, u=0.0: (float(PX) + v * V[0] + u * V[1], float(PY) + v * V[1] - u * V[0])  # a point on the arm body axis
hs = lambda u, v: (
    END[0] + 0.8507 * u - 0.5256 * v,
    END[1] + 0.5256 * u + 0.8507 * v,
)  # headshell frame: u right, v away from the arm
YAW = math.degrees(math.atan2(U[1], U[0]))
SHELL = math.degrees(math.atan2(-HS[0], HS[1]))
P.part(
    "scale_plate",
    "Arm base plate",
    "plate",
    dict(dia=a6(115.0), h=f5(2.2, "from 72.2 at the edge to 74.4")),
    dims=dict(
        ring_dia=photo(116.3, "OPEN_TOP+TOP", "groove in the top face", 0.5),
        cut_radius=a6(167.5, "cut off along the platter, round the spindle", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -0.5], [57.5, -0.5], [57.3, 0.1], [54.0, 0.7], [50.0, 1.5], [47.0, 2.0], [44.0, 2.2], [0, 2.2]]),
            dict(cyl=[336.0, 9], at=[round(float(CX) - float(PX), 2), round(float(CY) - float(PY), 2), -3], cut=True),
        ],
        c="drw",
        src="M6+M5",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#2c2c2e",
    finish="as the top face, no printing",
    detail=[
        "It falls away toward the edge.",
        "Beside the platter it is cut off along an arc round the spindle.",
        "No height scale is printed on it.",
    ],
    refs=[("M6", "outline with the cut"), ("M5", "height"), ("HERO", "plate and the bright groove"), ("BASE", "silver unit")],
    build=["Revolve the profile, cut it round the spindle."],
)
P.part(
    "plate_groove",
    "Bright line round the arm base",
    "ring",
    dict(dia=photo(116.3, "TOP", tol=0.5), h=est(0.3, "edge of the plate", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[57.55, 0], [58.15, 0], [58.15, 0.25], [57.55, 0.25], [57.55, 0]]),
            dict(cyl=[336.0, 9], at=[round(float(CX) - float(PX), 2), round(float(CY) - float(PY), 2), -3], cut=True),
        ],
        c="photo",
        src="TOP+HERO",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="gap",
    colour="#0a0a0b",
    finish="dark gap with a bright glint at the front",
    refs=[("TOP", "dark circle"), ("HERO", "bright line at the front")],
    build=["Thin groove round the plate."],
)
NR = 120
GEAR = [
    [round(r * math.sin(math.radians(3 * k + a)), 3), round(-r * math.cos(math.radians(3 * k + a)), 3)]
    for k in range(NR)
    for r, a in ((44.09, 0.25), (44.09, 1.75), (42.8, 1.95), (42.8, 3.05))
]
P.part(
    "height_ring",
    "Ribbed ring of the arm base",
    "dial",
    dict(dia=a6(88.19), h=f5(9.5, "from 74.4 to 83.9")),
    dims=dict(
        rib_count=photo(120, "HERO+BASE", "ribs laid over the picture", 6),
        rib_root_dia=est(85.6, "depth of the grooves in the close-up", 0.8),
        chamfer=f5(1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=GEAR, h=8.5), dict(rz=[[0, 8.5], [42.8, 8.5], [42.5, 9.5], [0, 9.5]])],
        c="drw",
        src="M5+M6",
        tol=0.4,
    ),
    look=dict(type="arm_height_ring", style="ribbed"),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black, silver on the other version",
    detail=[
        "Upright ribs all round.",
        "Fixed: the shop comparison (CMP) says that the height setting of the older model was removed; no scale is printed.",
    ],
    refs=[("M5", "height and outline"), ("M6", "diameter"), ("BASE", "ribs"), ("HERO", "ribs, black"), ("REAR", "from behind")],
    build=["Ribbed outline pulled up, small chamfer on top."],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=a6(80.74), h=f5(1.5, "from 83.9 to 85.4")),
    dims=dict(top_dia=a6(77.9)),
    profile=dict(kind="revolve", rz=[[0, 0], [40.37, 0], [40.37, 0.6], [39.0, 1.5], [0, 1.5]], c="drw", src="M6+M5", tol=0.3),
    look=dict(type="other"),
    material="plastic",
    colour="#1e1e20",
    finish="satin black",
    refs=[("M6", "two circles"), ("M5", "height"), ("TOP", "from above")],
    build=["Flat disc with a chamfer."],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=a6(35.71), h=f5(9.0, "from 85.4 to 94.4")),
    dims=dict(step_dia=a6(30.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [17.86, 0], [17.86, 7.5], [17.3, 8.1], [15.0, 8.1], [14.7, 9.0], [0, 9.0]],
        c="drw",
        src="M6+M5",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    refs=[("M6", "circles about the pivot"), ("HERO", "round step under the bracket"), ("BASE", "silver unit")],
    build=["Revolve the profile."],
)
AH = (
    [[-34.0, -10], [0, -10]]
    + [[round(10 * math.sin(math.radians(a)), 3), round(-10 * math.cos(math.radians(a)), 3)] for a in range(10, 180, 10)]
    + [[0, 10], [-34.0, 10]]
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=a6(44.0), d=a6(20.0), h=f5(9.6, "from 83.7 to 93.3")),
    dims=dict(end_radius=a6(10.0), mark_x=a6(406.7), mark_size=a6(2.6, "raised triangle that points at the dial", 0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=AH, h=9.6, round=0.4), dict(xy=[[-13.6, -1.0], [-11.0, 0], [-13.6, 1.0]], h=0.8, at=[0, 0, 9.6])],
        c="drw",
        src="M6+M5",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1e1e20",
    finish="satin black",
    refs=[
        ("M6", "outline with the round end"),
        ("M5", "height and the small mark"),
        ("HERO", "arm with the dial on it"),
        ("BASE", "round end over the ring"),
    ],
    build=["Bar with a round end that runs from the bearing seat to the dial; its end hangs over the ribbed ring."],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=a6(18.41), h=f5(5.4, "from 93.3 to 98.7")),
    dims=dict(top_dia=f5(16.9), ribs=est(80, "fine ribs on the side in the close-up", 15)),
    profile=dict(kind="revolve", rz=[[0, 0], [9.2, 0], [9.2, 4.6], [8.45, 5.4], [0, 5.4]], c="drw", src="M5+M6", tol=0.3),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#202022",
    finish="satin black, fine ribs on the side, light printing",
    printed=["ANTI-SKATING", "0 1 2 3 4 5 6", "long mark at each figure, four short marks between"],
    motion=dict(kind="rotate", axis="z", range_deg=a6(173, "from 0 to 6 on its scale", 5)),
    refs=[("M6", "dial with its printing"), ("M5", "outline"), ("BASE", "ribbed side"), ("HERO", "printing on the black unit")],
    build=["Revolve the profile, fine ribs on the side.", "Printing lies on it."],
)
BR = [
    [-35.7, 0],
    [-32.1, 36.8],
    [-31.5, 39.2],
    [-30.0, 40.8],
    [-27.6, 41.4],
    [0, 41.4],
    [0, 36.4],
    [-22.6, 36.4],
    [-24.6, 35.3],
    [-25.45, 32.4],
    [-25.45, 12.5],
    [-23.4, 10.5],
    [8.0, 10.5],
    [8.0, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=a6(41.7, "leg to the end over the pivot"), d=a6(12.0, "width of the top bar"), h=f5(41.4, "from 85.4 to 126.8")),
    dims=dict(foot_d=a6(12.9), top_bar_h=f5(5.0), lean_of_leg=f5(3.6), end_radius=a6(6.0), edge_radius=f5(0.75, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=BR, d=12.0, round=0.75),
            dict(cyl=[12.0, 5.0], at=[0, 0, 36.4], round=0.75),
            dict(pts=[[-36.2, 0], [-35.6, 5.5], [-24, 5.5], [-24, 0]], d=12.9, round=0.5),
        ],
        c="drw",
        src="M6+M5",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#29292b",
    finish="dark grey with fine black specks on the front and top faces; plain silver on the other version",
    detail=[
        "A C-shaped yoke seen from the front: a broad leaning leg on the left, a bar over the top that ends right over the pivot in a half circle.",
        SAME + ".",
    ],
    refs=[
        ("FRONT", "the yoke almost from the front"),
        ("HERO", "at an angle, specks"),
        ("M6", "plan, turned 25 degrees"),
        ("M5", "outline from the rear"),
        ("BASE", "silver unit"),
    ],
    unknown=["small shapes behind the gimbal"],
    build=[
        "Pull the outline 12 mm deep, widen the foot to 12.9 mm.",
        "Round the edges, round the end over the pivot.",
        "Fine black specks .3 to .8 mm on front and top.",
    ],
)
FRAME = lambda x0, z0, x1, z1, r, n=5: [
    [round(x + r * math.cos(math.radians(a + 90 * k / n)), 3), round(z + r * math.sin(math.radians(a + 90 * k / n)), 3)]
    for x, z, a in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for k in range(n + 1)
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=a6(40.0, "from 22.4 left to 17.6 right of the pivot"), d=a6(10.07), h=f5(24.75, "from 95.8 to 120.55")),
    dims=dict(
        bar_left=two(4.05),
        bar_right=two(4.5),
        bar_top=two(4.8),
        corner_r=f5(4.6, tol=0.6),
        cross_tube_dia=two(12.0, tol=1.0),
        edge_radius=f5(0.75, tol=0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=FRAME(-22.4, 0, 17.6, 24.75, 4.6), d=10.07, at=[0, 0, 0], round=0.75),
            dict(pts=FRAME(-18.3, 4.9, 13.1, 19.95, 2.0), d=30, cut=True),
            dict(cyl=[12.0, 27.8], at=[-17.0, 0, 11.67], axis=[1, 0, 0], colour="#1a1a1c", metal=True),
            dict(cyl=[9.0, 31.2], at=[-18.2, 0, 11.67], axis=[1, 0, 0], colour="#2a2a2c"),
        ],
        c="drw",
        src="M5+M6+FRONT",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#29292b",
    finish="dark grey, fine black specks in front; black gloss tube across",
    detail=[
        "A rounded frame that hangs in the bracket on the pivot screw and turns with the arm.",
        "The arm body tilts on a cross tube held by two side screws.",
        SAME + ".",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[
        ("FRONT", "frame, cross tube and side screw"),
        ("HERO", "at an angle"),
        ("M5", "outline"),
        ("BASE", "silver unit with its side screw"),
        ("M6", "plan"),
    ],
    build=["Rounded frame, window, tube across."],
    unknown=["parts inside the frame"],
)
P.part(
    "pivot_screw",
    "Pivot screw",
    "screw",
    dict(dia=a6(6.0), h=f5(1.0, "top at 127.8 on the bracket")),
    dims=dict(inner_dia=a6(4.1), slot_w=a6(0.7)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.0, 0.7], bevel=0.15),
            dict(cyl=[4.1, 1.0], bevel=0.1),
            dict(box=[8, 0.7, 1], at=[0, 0, 0.5], cut=True),
        ],
        c="drw",
        src="M6",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d6d6d4",
    finish="bright, slotted screw in a nut",
    refs=[("M6", "two circles and the slot"), ("HERO", "top and side screw"), ("BASE", "side screw close up")],
    build=["Bright ring with a slotted screw in it."],
)

# ---- arm, headshell, cartridge -------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=a6(14.0), h=a6(50.0, "length along the arm")),
    dims=dict(front_dia=a6(12.0), taper_from=a6(40.5)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[[0, 0], [6.6, 0], [7.0, 0.4], [7.0, 40.5], [6.0, 49.6], [5.7, 50.0], [4.75, 50.0], [0, 50.0]],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#1b1b1d",
    finish="gloss black; satin silver on the other version",
    refs=[("M6", "outline from above"), ("TOP", "black gloss body"), ("BASE", "taper toward the tube")],
    build=["Revolve the profile and lay it along the arm."],
)


def arc(p, a0, a1, r, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * r * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


A0, A1 = (376.70, 124.80), (376.285, 130.03)
P1 = arc(A1, -4.71, 10.3, 65.0)
L1 = (388.785, 211.19)
P2 = arc(L1, 10.3, -31.7, 50.04, 14)
TUBE = [
    [round(a - float(PX), 3), round(b - float(PY), 3), 0] for a, b in [A0, A1] + P1 + [L1] + P2[:-1] + [(382.12, 246.43), END]
]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=a6(9.5), h=a6(9.5)),
    dims=dict(
        bend_1_radius=a6(65.0),
        bend_1_deg=a6(15.0),
        bend_2_radius=a6(50.0),
        bend_2_deg=a6(42.0),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.5, path=TUBE, base="the pivot at the height of the tube axis", c="drw", src="M6", tol=0.2),
    look=dict(type="tonearm"),
    material="metal tube",
    colour="#262628",
    finish="satin black, soft shine; matt silver on the other version",
    detail=[
        "The S: straight 5 mm, bend to the right (radius 65, 15 degrees), straight 65 mm, bend to the left (radius 50, 42 degrees), straight 22 mm.",
        "It lies level at 107.5 above the desk.",
    ],
    refs=[("M6", "both edges of the tube"), ("M5", "height"), ("TOP", "from above"), ("HERO", "reflections")],
    build=["Sweep a 9.5 mm circle along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock ring",
    "ring",
    dict(dia=a6(14.0), h=a6(14.4, "length along the arm")),
    dims=dict(body_dia=a6(13.0), knurl_from=a6(2.5), knurl_to=a6(6.5), neck_dia=a6(10.4)),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the shell",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.2, 0],
                    [6.5, 0.3],
                    [6.5, 2.5],
                    [7.0, 3.0],
                    [7.0, 3.33],
                    [6.5, 3.83],
                    [7.0, 4.33],
                    [7.0, 4.67],
                    [6.5, 5.17],
                    [7.0, 5.67],
                    [7.0, 6.0],
                    [6.5, 6.5],
                    [6.5, 13.3],
                    [6.3, 13.5],
                    [5.2, 13.5],
                    [5.2, 14.4],
                    [0, 14.4],
                ]
            ),
            dict(rz=[[0, 14.0], [5.85, 14.0], [5.85, 15.9], [0, 15.9]], colour="#d9d4c8", metal=True),
        ],
        c="drw",
        src="M6",
        tol=0.2,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#2b2b2d",
    finish="satin dark grey, one band of small points; a bright gilt or steel plug shows in the gap to the shell",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("M6", "outline with the knurled band"), ("SHELL", "points close up"), ("FRONT", "band and bright gap")],
    build=["Revolve the profile, three rows of small points on the 4 mm band."],
)
OUT = [
    [7.78, 15.9],
    [8.07, 16.02],
    [8.18, 16.3],
    [8.18, 18.45],
    [7.85, 26.13],
    [7.76, 30.11],
    [7.73, 41.45],
    [8.03, 43.02],
    [8.65, 44.48],
    [9.58, 45.78],
    [10.55, 46.74],
    [10.7, 47.15],
    [10.71, 60.8],
    [9.52, 62.34],
    [8.21, 63.79],
    [6.21, 64.4],
    [4.17, 64.83],
]
INN = [
    [3.48, 16.57],
    [3.71, 16.86],
    [5.35, 42.9],
    [5.7, 44.29],
    [6.07, 45.16],
    [6.54, 45.99],
    [7.41, 47.12],
    [8.1, 47.78],
    [9.21, 48.62],
    [9.6, 49.18],
    [9.7, 49.51],
    [10.47, 54.64],
    [10.52, 55.32],
    [10.54, 60.51],
    [10.35, 61.05],
    [8.57, 63.28],
    [8.14, 63.7],
    [6.41, 64.26],
    [4.08, 64.77],
]


def width(q, v):
    for (a, s), (b, t) in zip(q, q[1:]):
        if s <= v <= t:
            return a + (b - a) * (v - s) / max(1e-9, t - s)
    return q[0][0] if v < q[0][1] else q[-1][0]


VS = [
    0,
    0.012,
    0.06,
    0.2,
    0.3,
    0.4,
    0.5,
    0.55,
    0.575,
    0.6,
    0.62,
    0.635,
    0.65,
    0.665,
    0.68,
    0.72,
    0.78,
    0.85,
    0.91,
    0.94,
    0.955,
    0.97,
    1,
]


def loft(f):
    half = []
    for t in VS:
        vo, vi = 15.9 + t * (64.83 - 15.9), 16.57 + t * (64.77 - 16.57)
        half.append([round((1 - f) * width(OUT, vo) + f * width(INN, vi), 3), round((1 - f) * vo + f * vi, 3)])
    return half + [[-a, b] for a, b in reversed(half)]


slot = lambda x, y0, y1, r, n=6: [
    [round(x + r * math.cos(math.pi * i / n), 3), round(y1 - r + r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)
] + [[round(x - r * math.cos(math.pi * i / n), 3), round(y0 + r - r * math.sin(math.pi * i / n), 3)] for i in range(n + 1)]
SKIRT = [
    [15.9, -9.3],
    [20.4, -9.4],
    [21.2, -9.1],
    [22.6, -7.2],
    [24.6, -5.0],
    [27.5, -3.2],
    [31.5, -1.8],
    [37.0, -0.6],
    [40.0, 0.1],
    [15.9, 0.1],
]
LIFT = [
    [6.6, 3.9],
    [8.6, 5.0],
    [10.8, 5.9],
    [13.1, 6.6],
    [17.8, 7.5],
    [22.5, 7.92],
    [27.8, 7.95],
    [29.0, 7.2],
    [30.0, 5.75],
    [27.5, 5.8],
    [27.2, 6.1],
    [24.9, 6.0],
    [20.2, 5.45],
    [15.5, 4.25],
    [12.0, 2.8],
    [9.0, 1.3],
    [6.6, 0.2],
]
P.part(
    "headshell",
    "Headshell AT-HS6",
    "other",
    dict(
        w=a6(21.42),
        d=a6(49.28, "from the ring to the front edge"),
        h=f5(13.4, "from the lower end of the skirt at 100.7 to the top at 114.0", 0.5),
    ),
    dims=dict(
        plate_h=f5(3.95, "from 110.05 to 114.0"),
        flank_drop=est(2.6, "slope of the flanks in the close-ups", 0.8),
        top_w_rear=a6(6.96),
        rear_w=a6(16.36),
        waist_w=a6(15.46),
        screw_slot_w=a6(4.74),
        screw_slot_through_w=a6(2.7),
        screw_slot_len=a6(12.47),
        screw_pitch=a6(12.7, "the half inch of the standard"),
        lift_out=a6(30.3, "from the middle of the shell"),
        lift_w_root=a6(3.2),
        lift_w_tip=a6(1.6),
        lift_top_z=f5(118.0),
        weight_g=pub(9, "M16", "with its wires"),
    ),
    profile=dict(
        kind="solids",
        base="underside of the plate, 110.05 above the desk; the point is the end of the arm tube",
        solids=[dict(xy=loft(0), h=1.35)]
        + [dict(xy=loft((k + 0.5) / 10), h=0.27, at=[0, 0, round(1.34 + 0.26 * k, 3)]) for k in range(10)]
        + [
            dict(pts=SKIRT, d=15.6, turn=90),
            dict(pts=[[17.2, -12], [42.0, -12], [42.0, 0.2], [38.0, 1.4], [17.2, 1.4]], d=12.6, turn=90, cut=True),
        ]
        + [dict(xy=slot(x, 50.67, 61.17, 1.35), h=6, at=[0, 0, -1], cut=True) for x in (-6.35, 6.35)]
        + [dict(xy=slot(x, 49.65, 62.12, 2.37), h=4, at=[0, 0, 1.6], cut=True) for x in (-6.35, 6.35)]
        + [
            dict(
                pts=LIFT,
                d=6,
                at=[0, 37.9, 0],
                within=dict(
                    xy=[
                        [5.4, 39.97],
                        [7.9, 39.55],
                        [30.0, 38.71],
                        [30.34, 38.35],
                        [30.34, 37.45],
                        [30.0, 37.12],
                        [7.9, 36.3],
                        [5.4, 35.9],
                    ],
                    h=12,
                    at=[0, 0, -1],
                ),
            )
        ],
        c="drw",
        src="M6+M5+SHELL",
        tol=0.4,
    ),
    look=dict(type="headshell"),
    material="aluminium die-cast",
    colour="#2e2e30",
    finish="satin dark grey with fine grain; silver on the other version",
    detail=[
        "A flat top that narrows from the full width in front to 7 mm at the ring; sloped flanks run down on both sides.",
        "The rear half is a hood, open below; its side walls end in a hook just before the lock ring.",
        "Two slots with a wider seat for the screw heads.",
        "The finger lift is a thin curved blade on the right that rises 4 mm.",
        "The middle of the top carries a round maker logo: leave it blank.",
    ],
    refs=[
        ("SHELL", "straight from above"),
        ("M6", "both outlines, slots and lift"),
        ("M5", "plate, hood and lift from the front"),
        ("FRONT", "dark version, flanks"),
        ("CART", "hood from the side"),
        ("SHELLB", "dark version from the front"),
    ],
    build=[
        "Loft the top 2.6 mm from the outer to the inner outline.",
        "Side walls of the hood under it, hollow below.",
        "Cut the slots, set the blade of the lift.",
    ],
    unknown=["walls inside the hood", "exact lower line of the hood"],
)
P.part(
    "shell_screw",
    "Cartridge screw with nut",
    "screw",
    dict(dia=a6(4.5), h=f5(12.0, "from the thread end at 101.6 to the head at 113.6", 0.6)),
    dims=dict(slot_w=a6(0.7), nut_w=f5(4.6), nut_z=f5(102.6), thread_dia=est(2.6, "M2.6, the usual screw of this maker", 0.2)),
    profile=dict(
        kind="solids",
        base="lower end of the thread",
        solids=[
            dict(cyl=[2.6, 10.5], bevel=0.2),
            dict(cyl=[4.5, 1.7], at=[0, 0, 10.3], bevel=0.3),
            dict(box=[6, 0.7, 1], at=[0, 0, 11.3], cut=True),
            dict(cyl=[4.6, 1.9], at=[0, 0, 1.0], bevel=0.2),
        ],
        c="drw",
        src="M5+M6",
        tol=0.5,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d2d2d4",
    finish="bright",
    refs=[("M6", "slotted heads"), ("M5", "nut and thread end"), ("SHELL", "heads in their slots"), ("FRONT", "bright heads")],
    build=["Cylinder head with a slot, thread and nut below."],
)
P.part(
    "cartridge",
    "Cartridge body AT-VM95E",
    "other",
    dict(
        w=est(17.2, "over the two ears; the front view shows them only in part", 1.2),
        d=two(22.4, "front edge to the rear plate", 1.0),
        h=f5(11.75, "from the lower end of the rear plate at 98.3 to 110.05", 0.8),
    ),
    dims=dict(
        front_w=a6(10.4),
        front_v=a6(67.2, "front face from the end of the tube"),
        front_low_z=two(101.65, "edge to the green block", 0.8),
        face_lean_deg=two(29, "the logo face leans back, from the upright 61", 4),
        rear_plate_t=est(1.0, "close-up from the left", 0.4),
        side_label_h=two(2.9, tol=0.6),
        ear_low_z=f5(104.5),
        pin_count=4,
        weight_g=pub(6.1, "M16"),
    ),
    profile=dict(
        kind="solids",
        base="98.3 above the desk; the point is the middle between the two screws",
        solids=[
            dict(
                pts=[
                    [-11.2, 0],
                    [-10.2, 0],
                    [-10.2, 3.1],
                    [-2.4, 2.1],
                    [-2.4, 1.2],
                    [9.0, 3.2],
                    [10.8, 3.35],
                    [11.2, 5.35],
                    [3.5, 9.45],
                    [3.5, 11.75],
                    [-11.2, 11.75],
                ],
                d=10.8,
                turn=90,
                round=0.2,
            ),
            dict(xy=[[5.5, 9.0], [3.8, 10.8], [3.8, 13], [8, 13], [8, 9.0]], h=9, cut=True),
            dict(xy=[[-5.5, 9.0], [-8, 9.0], [-8, 13], [-3.8, 13], [-3.8, 10.8]], h=9, cut=True),
            dict(pts=[[-10.2, 0.3], [-10.2, 3.1], [-2.4, 2.1], [-2.4, 1.2]], d=10.2, turn=90, colour="#c9cacc"),
            dict(xy=[[-8.6, -5.6], [8.6, -5.6], [8.6, 3.2], [6.2, 5.2], [-6.2, 5.2], [-8.6, 3.2]], h=5.55, at=[0, 0, 6.2]),
        ]
        + [
            dict(cyl=[1.2, 2.2], at=[a, -11.2, b], axis=[0, -1, 0], colour="#c9a24a", metal=True)
            for a in (-2.5, 2.5)
            for b in (4.35, 8.55)
        ]
        + [dict(cyl=[c, 14], at=[a, 0, 1.7], cut=True) for a in (-6.35, 6.35) for c in (2.7,)],
        c="photo",
        src="FRONT+HERO+M5",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=[
        "A black nose with a round maker logo on its leaning front face (leave it blank; the face narrows a little upward) and two ears with the threaded holes.",
        "Four gilt pins at the rear.",
        "Behind the green block a light grey side panel shows between the body and the thin rear plate.",
    ],
    refs=[
        ("M5", "front and rear outline"),
        ("FRONT", "nose and ear"),
        ("CART", "left side with the wires"),
        ("SHELLB", "front, straight on"),
    ],
    build=["Nose from its side outline, 10.4 mm wide.", "Block with two ears behind it, pins at the rear."],
    unknown=["side outline of the body: corners measured in two or three solved pictures, no side drawing"],
)
P.part(
    "stylus",
    "Stylus AT-VMN95E",
    "other",
    dict(
        w=two(11.2, tol=0.6),
        d=two(13.3, "rear edge to front edge", 0.8),
        h=two(8.05, "from the needle to the edge under the black body", 0.6),
    ),
    dims=dict(
        needle_v=pub(66.1, "M16", "effective length 230.5 laid from the pivot onto the middle line of the shell", 1.0),
        needle_z=two(93.6, tol=1.0),
        body_low_z=two(95.2, tol=0.8),
        notch_w=f5(1.8, "V notch in front of the needle", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="tip of the needle, 93.6 above the desk; the point is the middle between the two screws",
        solids=[
            dict(
                pts=[
                    [-5.6, 9.3],
                    [-5.4, 4.6],
                    [-4.4, 1.6],
                    [-2.0, 1.4],
                    [-0.8, 4.0],
                    [0.8, 4.0],
                    [2.0, 1.4],
                    [4.4, 1.6],
                    [5.4, 4.6],
                    [5.6, 9.3],
                ],
                d=40,
                within=dict(pts=[[-2.4, 2.5], [-2.4, 5.9], [9.0, 7.9], [10.8, 8.05], [9.8, 1.4], [6.0, 1.4]], d=12, turn=90),
            ),
            dict(xy=[[5.6, 9.0], [3.8, 10.8], [3.4, 13], [8, 13], [8, 9.0]], h=9.5, cut=True),
            dict(xy=[[-5.6, 9.0], [-8, 9.0], [-8, 13], [-3.4, 13], [-3.8, 10.8]], h=9.5, cut=True),
            dict(path=[[0, 3.0, 4.6], [0, 10.0, 0.7]], dia=0.6, colour="#c8c8ca", metal=True),
            dict(rz=[[0, 0], [0.25, 0.5], [0, 0.5]], at=[0, 10.2, 0], colour="#303033"),
        ],
        c="photo",
        src="FRONT+HERO+LEFT",
        tol=1.0,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#12a35a",
    finish="satin green, slightly see-through",
    detail=[
        "A green block pushed on from the front under the black body, with a V notch in front of the needle and sloped lower edges."
    ],
    refs=[
        ("FRONT", "green block, notch and needle"),
        ("CART", "left side"),
        ("SHELLB", "front, straight on"),
        ("M5", "front outline"),
    ],
    build=["Front outline pulled along the arm, cut by the side outline.", "Fine needle holder below."],
    unknown=["needle and its holder", "side outline"],
)
WIRE = lambda x, z: [
    [x, -15.2, z + 0.3],
    [x, -17.8, z + 1.2],
    [x * 0.8, -21.5, 7.6],
    [x * 0.5, -27.0, 6.4],
    [x * 0.4, -38.0, 6.6],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.2, "CART", "blue wire", 0.3), h=photo(6.0, "CART", "from the lower clips up into the hood", 2)),
    dims=dict(clip_dia=photo(2.0, "CART", tol=0.4), clip_len=photo(6.0, "CART", tol=1.5)),
    profile=dict(
        kind="solids",
        base="as the cartridge",
        solids=[
            q
            for a, b, c in ((-2.5, 7.8, "#e8e8e8"), (2.5, 7.8, "#c0252b"), (-2.5, 3.6, "#2356a8"), (2.5, 3.6, "#2b8a3e"))
            for q in (
                dict(path=[[a, -11.6, b], [a, -16.2, b + 0.4]], dia=2.0, colour="#c9a24a", metal=True),
                dict(path=WIRE(a, b), dia=1.2, colour=c),
            )
        ],
        c="photo",
        src="CART+LAMPF",
        tol=1.5,
    ),
    look=dict(type="cable"),
    material="wire, gilt clips",
    colour="#2356a8",
    finish="red, white, green and blue",
    detail=["Gilt clips on the four pins, the wires go up into the hood and to the plug."],
    refs=[("CART", "blue, red and white wire under the hood"), ("LAMPF", "wires from the front")],
    build=["Four clips on the pins.", "Four thin wires from the clips into the hood."],
    unknown=["which colour sits on which pin"],
)

# ---- weight --------------------------------------------------------------------------------------------------------------
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=a6(8.8), h=a6(44.4, "length behind the arm body")),
    dims=dict(line_w=a6(1.16, "bright line along the top")),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[dict(rz=[[0, 0], [4.4, 0], [4.4, 42.5], [3.4, 44.4], [0, 44.4]])],
        c="drw",
        src="M6",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="steel",
    colour="#161617",
    finish="gloss black; a light centre line on its top is the mark for the 0 of the ring",
    refs=[
        ("M6", "outline, centre line and rear end"),
        ("TOP", "black shaft with a bright line"),
        ("REAR", "black end in the weight"),
    ],
    build=["Revolve the profile and lay it along the arm.", "White line 1.2 x 14.7 mm along the top, see the prints."],
)
teeth = lambda r0, r1, n, w=0.45: [
    [round(r * math.cos(math.radians((k + a) * 360 / n)), 3), round(r * math.sin(math.radians((k + a) * 360 / n)), 3)]
    for k in range(n)
    for r, a in ((r0, -w * 0.72), (r1, -w * 0.38), (r1, w * 0.38), (r0, w * 0.72))
]
P.part(
    "pressure_ring",
    "Tracking force ring",
    "dial",
    dict(dia=a6(30.5), h=a6(8.5, "length along the arm")),
    dims=dict(
        cone_dia_front=a6(10.6),
        cone_dia_rear=a6(29.5),
        rim_w=a6(4.5, "the straight top picture shows about 5", 0.6),
        bore_dia=photo(15.0, "WEIGHT", "dark bore round the shaft", 1.5),
        teeth=est(100, "fine teeth in the close-ups", 15),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [5.3, 0], [14.75, 4.0], [0, 4.0]]),
            dict(xy=teeth(14.8, 15.25, 100), h=4.4, at=[0, 0, 4.0]),
            dict(rz=[[0, 8.3], [14.9, 8.3], [14.7, 8.5], [0, 8.5]]),
        ],
        c="drw",
        src="M6",
        tol=0.3,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#121213",
    finish="satin black, light blue-white printing on the cone, toothed edge",
    printed=["0", "0.5", "1", "1.5", "2.0", "2.5", "3.0", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[("M6", "outline"), ("HERO", "scale on the cone"), ("WEIGHT", "bore, scale and teeth"), ("FRONT", "2.0 on top")],
    build=[
        "Revolve the profile, fine teeth on the edge.",
        "Print the scale on the cone: 45 degrees for every 0.5, clockwise seen from the front; 2.0 on top as in the maker pictures.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=a6(29.7), h=a6(22.5, "length along the arm")),
    dims=dict(
        chrome_len=photo(13.4, "TOP", "measured against the 14 mm arm body", 0.8),
        knurl_len=photo(7.0, "TOP", tol=0.8),
        hole_dia=f5(10.0),
        end_dish_dia=f5(22.4),
        side_screw_dia=photo(4.6, "TOP", tol=0.5),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [14.3, 0],
                    [14.85, 0.4],
                    [14.85, 20.6],
                    [14.27, 21.6],
                    [13.0, 22.5],
                    [11.2, 22.5],
                    [10.9, 20.6],
                    [0, 20.6],
                ]
            ),
            dict(cyl=[4.6, 1.0], at=[-14.0, -1.5, 6.4], axis=[-1, -0.1, 0], colour="#e0e0e0", metal=True),
        ],
        c="drw",
        src="M6+M5",
        tol=0.4,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#c6c6c8",
    finish="polished chrome",
    detail=[
        "A band with a black toothed rubber or paint finish lies near its rear end: weight_band.",
        "A small slotted screw sits in its left side.",
        "The rear end is dished.",
        "One real photo of an early unit shows the rear face plain silver.",
    ],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 4)),
    refs=[
        ("M6", "outline"),
        ("M5", "circles of the rear face"),
        ("TOP", "chrome, black band, screw"),
        ("WEIGHT", "the spare part"),
        ("HERO", "at an angle"),
    ],
    build=["Revolve the profile."],
)
P.part(
    "weight_band",
    "Toothed band of the weight",
    "ring",
    dict(dia=photo(31.0, "TOP", tol=0.6), h=photo(7.0, "TOP", "both rows", 0.8)),
    dims=dict(teeth=est(60, "counted on part of the edge", 8), rows=2),
    profile=dict(
        kind="solids",
        base="front edge of the band; runs to the rear",
        solids=[dict(xy=[[a, b] for a, b in teeth(14.9, 15.5, 60)], h=3.3, at=[0, 0, b]) for b in (0.1, 3.6)],
        c="photo",
        src="TOP+WEIGHT",
        tol=0.6,
    ),
    look=dict(type="ring"),
    material="black finish",
    colour="#141415",
    finish="satin black",
    refs=[("TOP", "two rows of teeth"), ("WEIGHT", "close up"), ("HERO", "at an angle")],
    build=["Two toothed bands side by side."],
)

# ---- arm rest, clamp, lifter ---------------------------------------------------------------------------------------------
sq = lambda q: [[a, round(b * 0.69 if b < 3 else b - 0.93, 3)] for a, b in q]
REST = sq(
    [
        [-11.9, 7.8],
        [-11.6, 8.6],
        [-10.9, 9.0],
        [-4.5, 9.0],
        [-3.3, 8.3],
        [-1.5, 7.98],
        [0.3, 8.3],
        [1.5, 9.0],
        [2.6, 10.4],
        [3.3, 12.2],
        [3.5, 13.6],
        [3.5, 24.7],
        [3.75, 25.4],
        [4.3, 25.6],
        [4.9, 25.7],
        [5.5, 25.55],
        [6.05, 25.1],
        [6.3, 24.5],
        [6.3, 8.2],
        [5.95, 7.0],
        [4.85, 4.1],
        [4.6, 1.5],
        [4.6, 0],
        [-4.6, 0],
        [-4.6, 2.65],
        [-4.9, 4.9],
        [-5.9, 5.7],
        [-8.4, 6.25],
        [-10.75, 6.65],
        [-11.6, 7.0],
    ]
)
CLAMP = (
    [
        [-9.3, 8.6],
        [-8.6, 9.2],
        [-7.6, 8.9],
        [-5.5, 7.4],
        [-3.0, 7.0],
        [2.0, 7.2],
        [6.0, 8.5],
        [9.6, 8.7],
        [12.2, 7.5],
        [14.0, 4.8],
        [14.6, 1.0],
        [14.0, -3.2],
        [12.4, -6.6],
        [10.6, -9.0],
        [8.2, -10.0],
        [8.6, -8.2],
        [9.2, -5.8],
        [8.2, -4.6],
        [4.8, -4.8],
    ]
    + [[round(4.9 * math.sin(math.radians(a)), 3), round(4.9 * math.cos(math.radians(a)), 3)] for a in range(90, -91, -15)]
    + [[-6.2, 2.4], [-7.4, 4.4]]
)
NOSE = [
    [-10.05, 0],
    [-10.05, 24.6],
    [-7.65, 35.6],
    [-7.05, 37.3],
    [-5.95, 39.1],
    [-4.95, 40.1],
    [-3.45, 41.0],
    [-1.75, 41.6],
    [0, 41.8],
    [1.75, 41.6],
    [3.45, 41.0],
    [4.95, 40.1],
    [5.95, 39.1],
    [7.05, 37.3],
    [7.65, 35.6],
    [10.0, 24.6],
    [10.0, 0],
]
P.part(
    "rest_housing",
    "Arm rest housing",
    "other",
    dict(w=a6(20.05), d=a6(41.8), h=f5(7.8, "from 83.7 to 91.5")),
    dims=dict(boss_dia=f5(9.0), boss_h=f5(2.0)),
    profile=dict(
        kind="solids",
        base="83.7 above the desk; the point is x 379.05, y 111.0",
        solids=[
            dict(xy=NOSE, h=7.8, round=0.4),
            dict(cyl=[9.0, 2.0], at=[0, 34.3, 7.8], bevel=0.3),
            dict(cyl=[4.0, 1.0], at=[0, 34.3, -1.0], colour="#c9c9cb", metal=True),
        ],
        c="drw",
        src="M6+M5",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1e1e20",
    finish="satin black; silver on the other version",
    refs=[
        ("M6", "outline"),
        ("M5", "height and boss"),
        ("BASE", "nose over the ring with its boss"),
        ("FRONT", "from the front"),
    ],
    build=["Tapered nose with a round end that carries rest, clamp and lifter; it hangs over the ribbed ring."],
)
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=f5(5.0), h=f5(3.0, "from 93.5 to the rest at 95.7")),
    look=dict(type="other"),
    material="steel",
    colour="#c9c9cb",
    finish="polished",
    refs=[("M5", "post between boss and rest"), ("BASE", "bright post"), ("HERO", "bright spot below the rest")],
    build=["Plain pin from the boss into the rest."],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=a6(18.44), d=a6(7.0), h=f5(24.8, "from 95.7 to 120.5", 0.5)),
    dims=dict(
        prong_w=f5(2.8, tol=0.4),
        saddle_dia=a6(9.5, "the tube lies in it"),
        turned_deg=a6(9.9, "counterclockwise seen from above"),
    ),
    profile=dict(
        kind="solids",
        base="95.7 above the desk; pull the front outline 7.0 deep",
        solids=[dict(pts=REST, d=7.0, round=0.3)],
        c="drw",
        src="M5+M6+BASE",
        tol=0.7,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=[
        "One piece: a short flat arm on the left, a shallow saddle for the tube, a tall thin prong on the right with a rounded top.",
        "Below the saddle it narrows to a stem on the post.",
        "Its outline comes from the PLX-500 with the heights of this unit; width, depth, turn and prong are measured here.",
    ],
    refs=[("BASE", "from the right"), ("M6", "plan"), ("M5", "prong and stem from the front"), ("HERO", "prong beside the tube")],
    build=["Pull the front outline 7 mm deep, round the edges .3 mm."],
    unknown=["shape of the left arm under the tube"],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(
        w=photo(23.9, "M6+BASE", "from the tip of the tab to the right side", 1.0),
        d=a6(2.0, "thickness along the tube"),
        h=photo(19.2, "BASE+M5", tol=1.5),
    ),
    dims=dict(over_tube=f5(2.4, tol=0.5), right_edge_x=a6(390.98)),
    profile=dict(
        kind="solids",
        base="the middle of the tube beside the rest",
        solids=[dict(pts=CLAMP, d=2.0, round=0.3)],
        c="photo",
        src="BASE+HERO+M6",
        tol=1.2,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#19191a",
    finish="satin black, slightly see-through",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[
        ("BASE", "hook over the tube with its tab, tail behind the prong"),
        ("HERO", "round plate behind the prong"),
        ("M6", "plan"),
        ("FRONT", "from the front"),
    ],
    build=[
        "Flat hook 2 mm thick behind the rest: over the tube, a tab that points up on the left, a wide round part and a tail behind the prong."
    ],
    unknown=["hinge pin behind the prong"],
)
ARC = (
    lambda rm, hw, a0, a1, n=20: [
        [
            round((rm + hw) * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(-(rm + hw) * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a1)) + hw * math.sin(math.radians(a1 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a1)) - hw * math.cos(math.radians(a1 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
    + [
        [
            round((rm - hw) * math.sin(math.radians(a1 + (a0 - a1) * i / n)), 3),
            round(-(rm - hw) * math.cos(math.radians(a1 + (a0 - a1) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]
    + [
        [
            round(rm * math.sin(math.radians(a0)) + hw * math.sin(math.radians(a0 + 180 + 22.5 * k)), 3),
            round(-rm * math.cos(math.radians(a0)) - hw * math.cos(math.radians(a0 + 180 + 22.5 * k)), 3),
        ]
        for k in range(1, 8)
    ]
)  # a curved bar with round ends
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(w=a6(45.61, "from x 342.2 to 387.9"), d=a6(27.09), h=f5(6.4, "from 92.0 to 98.4", 0.8)),
    dims=dict(
        band_w=a6(5.0),
        radius=a6(37.4),
        ridge_w=a6(2.2),
        ridge_radius=a6(37.7),
        band_top_z=f5(96.8),
        right_end_top_z=f5(95.7),
        end_right_deg=a6(170.5, "degrees from the rear edge, clockwise", 1),
        end_left_deg=a6(245.8, tol=1),
    ),
    profile=dict(
        kind="solids",
        base="92.0 above the desk; the point is the pivot",
        solids=[
            dict(xy=ARC(37.4, 2.5, 170.5, 200.0), h=3.7),
            dict(xy=ARC(37.4, 2.5, 193.0, 245.8), h=4.8),
            dict(xy=ARC(37.7, 1.1, 193.5, 245.9), h=6.4, colour="#2f2f31"),
            dict(cyl=[7.7, 1.8], at=[-23.9, 24.1, -1.7]),
            dict(xy=[[-26.8, 21.0], [-21.4, 24.6], [-24.5, 28.0], [-29.5, 23.5]], h=2.2, at=[0, 0, 0]),
        ],
        c="drw",
        src="M6+M5",
        tol=0.6,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a soft ridge",
    colour="#161617",
    finish="satin black",
    detail=[
        "A curved bar round the pivot with round ends; it runs on under the tube to the right of the rest.",
        "The tube lies on the soft ridge when the arm is lifted.",
    ],
    motion=dict(kind="lift", axis="z", travel_mm=est(8.0, "arm up and down", 3)),
    refs=[
        ("M6", "named lift, plan"),
        ("M5", "heights"),
        ("HERO", "left end and ridge"),
        ("BASE", "right end behind the rest"),
        ("TOP", "from above"),
    ],
    build=["Curved band with a narrow ridge on top, one post below."],
    unknown=["how thick the band is"],
)
P.part(
    "lifter_block",
    "Block under the lifter",
    "other",
    dict(w=a6(16.23), d=a6(13.04), h=f5(4.9, "from 85.4 to 90.3")),
    dims=dict(piston_dia=a6(3.1)),
    profile=dict(
        kind="solids",
        base="85.4 above the desk; the point is the piston",
        solids=[
            dict(
                xy=[
                    [-3.1, -2.7],
                    [-2.3, -3.6],
                    [-1.2, -4.2],
                    [0, -4.5],
                    [1.2, -4.4],
                    [2.3, -4.0],
                    [3.2, -3.3],
                    [4.7, -2.0],
                    [6.4, -0.6],
                    [8.1, 0.6],
                    [9.6, 1.5],
                    [11.4, 2.4],
                    [13.2, 3.2],
                    [13.2, 8.5],
                    [11.9, 8.1],
                    [9.9, 7.3],
                    [7.9, 6.3],
                    [5.9, 5.2],
                    [4.1, 4.0],
                    [2.3, 2.7],
                    [-1.0, 1.0],
                ],
                h=4.9,
            ),
            dict(cyl=[3.1, 6.6], at=[0, 0, 0], colour="#8d8d8f", metal=True),
        ],
        c="drw",
        src="M6+M5",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    refs=[("M6", "outline and piston"), ("M5", "front face"), ("FRONT", "step under the lifter"), ("HERO", "lighter grey glint")],
    build=["Low block beside the rest housing with the piston of the lifter in it."],
)
P.part(
    "lifter_lever",
    "Arm lift lever",
    "switch",
    dict(dia=f5(5.6, "thick end of the handle", 0.3), h=two(34.0, "from 85.4 to the tip at 119.3", 0.6)),
    dims=dict(handle_len=two(19.5, tol=1), tip_dia=a6(2.9), rod_dia=f5(2.5)),
    profile=dict(
        kind="solids",
        base="85.4 above the desk; the point is where the rod leaves the slot",
        solids=[
            dict(
                path=[
                    [0.9, -1.1, -1.5],
                    [0.85, -1.4, 2.5],
                    [0.85, -1.9, 5.7],
                    [0.85, -2.7, 8.9],
                    [1.1, -3.9, 10.9],
                    [1.9, -5.4, 13.2],
                    [3.7, -6.7, 15.5],
                    [6.4, -7.6, 18.2],
                ],
                dia=2.5,
                colour="#d8d2c4",
                metal=True,
            ),
            dict(
                rz=[
                    [0, -1.7],
                    [1.9, -1.7],
                    [2.5, -0.9],
                    [2.8, 1.2],
                    [2.6, 3.5],
                    [1.75, 15.6],
                    [1.45, 17.0],
                    [0.8, 17.8],
                    [0, 18.0],
                ],
                at=[7.0, -7.6, 19.1],
                axis=[0.57, 0.02, 0.821],
            ),
        ],
        c="photo",
        src="FRONT+HERO",
        tol=0.6,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a bent steel rod",
    colour="#141415",
    finish="gloss black handle with long flutes, bright rod",
    motion=dict(kind="swing", axis="x", range_deg=est(50, "from arm down to arm up", 15), positions=["up", "down"]),
    detail=[
        "The lever leans to the right, as in all maker pictures. The line drawing of the manual and one real close-up (BASE) show the same lever swung toward the player: with the drawn plan its tip stands at 400.2, 137.6 and 114.0 above the desk."
    ],
    refs=[
        ("BASE", "handle, rod and slot"),
        ("M6", "plan"),
        ("M5", "outline"),
        ("HERO", "bright rod"),
        ("FRONT", "from the front"),
    ],
    build=[
        "Bent rod out of the slot, on it a handle that is thickest near the rod and runs out to a round tip.",
        "The rod is bright steel: colour #d8d2c4.",
    ],
)
SEG = [[25.51, 0]] + [
    [round(a - 389.05 + 10.0, 2), round(b - 94.97, 2)]
    for a, b in (
        (414.56, 111.13),
        (413.25, 113.73),
        (411.77, 116.21),
        (410.12, 118.56),
        (408.3, 120.78),
        (406.34, 122.85),
        (404.23, 124.77),
        (401.98, 126.53),
        (399.61, 128.12),
        (397.12, 129.54),
        (394.53, 130.78),
        (391.84, 131.83),
        (389.05, 132.68),
        (389.05, 111.13),
    )
]
SEG = SEG[1:]
TRI = [
    ([[21.1, 19.2], [23.1, 19.2], [22.1, 21.7]], 0.5),
    ([[21.0, 22.75], [23.1, 22.75], [23.1, 23.25], [21.0, 23.25]], 0.5),
    ([[21.1, 26.2], [23.1, 26.2], [22.1, 28.7]], 0.5),
    ([[21.0, 28.75], [23.1, 28.75], [23.1, 29.25], [21.0, 29.25]], 0.5),
]
P.part(
    "base_cover",
    "Cover plate beside the lever",
    "other",
    dict(w=a6(25.5), d=a6(21.55), h=f5(1.5, "from 85.4 to 86.9")),
    dims=dict(slot_w=a6(3.0), slot_y0=a6(113.13), slot_y1=a6(126.97)),
    profile=dict(
        kind="solids",
        base="85.4 above the desk; the point is the pivot",
        solids=[
            dict(xy=SEG, h=1.5),
            dict(box=[3.0, 13.84, 6], at=[18.01, 25.08, -2], cut=True),
            dict(box=[3.0, 13.84, 0.1], at=[18.01, 25.08, 0], colour="#030303"),
        ]
        + [dict(xy=q, h=h, at=[0, 0, 1.5]) for q, h in TRI],
        c="drw",
        src="M6+M5",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1e1e20",
    finish="satin black; silver on the other version",
    refs=[("M6", "outline, slot and the two raised marks"), ("BASE", "raised plate with the lever slot"), ("M5", "height")],
    detail=[
        "Two raised marks right of the slot, .5 mm high: an arrow head with a gap to its bar means arm up, an arrow head that touches its bar means arm down."
    ],
    build=["Segment of a disc with the lever slot, the two raised marks beside it."],
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=f5(444.1), d=est(344.1, "as far inside the front and rear edge as at the sides", 3), h=f5(69.42, "from 72.23 to 141.65")
    ),
    dims=dict(wall=f5(4.0, "inner outline of the front view", 0.5), rim_h=f5(6.4), rim_step=f5(1.4), wall_lean=f5(4.2)),
    profile=dict(
        kind="solids",
        base="its rim, closed",
        solids=[
            dict(inset=[[0, 0], [0, 6.4], [1.43, 7.4], [5.3, 67.4], [7.2, 69.42]], w=444.1, d=344.1, r=4),
            dict(inset=[[3.94, -1], [3.94, 5.0], [5.3, 6.4], [9.44, 65.5]], w=444.1, d=344.1, r=3, cut=True),
        ],
        c="drw",
        src="M5",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="clear acrylic",
    colour="#a6a6ba",
    finish="clear, faint blue in the edges",
    detail=[
        "A clear box with a thicker rim; two moulded pockets at the rear take the black hinges.",
        "Small black pads at the front corners; one small grey maker label in the middle of the top.",
    ],
    motion=dict(kind="swing", axis="x", range_deg=est(60, "open angle in the maker pictures", 10)),
    refs=[("M5", "both outlines, front and rear"), ("COVER", "closed"), ("COVERP", "spare part"), ("HERO", "open")],
    build=["Hollow box, 4 mm walls that lean in.", "Leave it off for the normal view; placed closed here."],
    unknown=["depth: no side drawing exists"],
)
P.part(
    "cover_hinge",
    "Hinge of the dust cover",
    "hinge",
    dict(w=f5(38.0), d=est(14.0, "plate in the pocket", 4), h=f5(31.7, "from 62.4 to 94.1")),
    dims=dict(tongue_w=f5(10.1), pocket_w=f5(48.0), pocket_z0=f5(78.6), pocket_z1=f5(98.7)),
    profile=dict(
        kind="solids",
        base="62.4 above the desk",
        solids=[
            dict(box=[38.0, 7.0, 20.9], r=1.0, at=[0, 5.0, 10.8]),
            dict(box=[10.1, 5.5, 12.0], at=[0, -3.0, 0]),
            dict(box=[14.0, 12.0, 6.0], at=[0, 0, 10.8]),
        ],
        c="drw",
        src="M5",
        tol=1.5,
    ),
    look=dict(type="hinge"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
    refs=[
        ("M5", "outline from behind"),
        ("HERO", "black plate in its clear pocket"),
        ("FRONT", "left hinge"),
        ("REAR", "holders it drops into"),
    ],
    build=["Black plate with a tongue down into the holder; the clear pocket belongs to the cover."],
    unknown=["depth and joint"],
)
P.part(
    "cover_pad",
    "Soft pad of the dust cover",
    "foot",
    dict(w=photo(5.0, "FRONT", tol=1), d=photo(8.0, "HERO", tol=1.5), h=est(6.0, "black clip at both front corners", 2)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("FRONT", "at both front corners"), ("HERO", "the same"), ("COVERP", "spare part")],
    build=["Small clip over the rim; the cover rests on it."],
)
P.part(
    "power_adapter",
    "Power adapter",
    "other",
    dict(
        w=est(45, "usual plug adapter; no size is published", 15),
        d=est(75, "usual plug adapter", 20),
        h=est(32, "usual plug adapter", 10),
    ),
    dims=dict(cable_length=pub(1300, "M16", "about 1.3 m")),
    look=dict(type="other"),
    material="plastic",
    colour="#121213",
    finish="satin black",
    refs=[("REAR", "socket it goes into"), ("BAY", "the same")],
    build=["Loose part in the box: a black block with a thin cable; 12 V."],
    unknown=["its size"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 226.0, 176.0
P.place("case", "body", MX, MY, f5(32.21))
P.place("top_cover", "cover", MX, MY, float(H) - 3.0)
P.place("platter_well", "deck.well", CX, CY, float(H) - 6.0, parent="cover")
P.place("bottom_cover", "lower", MX, MY, f5(9.71), parent="body")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_pad", f"foot_{n}.pad", a, b, f5(0.0), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, f5(1.5), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, f5(22.72), parent=f"foot_{n}")
for i, (a, b) in enumerate(SCREWS):
    P.place(
        "bottom_screw",
        f"lower.screw_{i + 1}",
        low(a),
        low(b),
        est(36.0, "deep in its hole", 4),
        rot=180,
        face="bottom",
        parent="lower",
    )
for i, (a, b) in enumerate(((248.9, 175.7), (109.3, 175.7))):
    P.place(
        "bottom_screw",
        f"lower.motor_screw_{i + 1}",
        low(a),
        low(b),
        est(18.0, "deep in its hole", 4),
        face="bottom",
        parent="lower",
    )
for n, a in (("l", 85.93), ("r", 366.05)):
    P.place("hinge_holder", f"hinge_{n}", f5(a), 0, f5(Z0), face="rear", parent="body")
    for i, (q, w) in enumerate(((-16.5, 40.2), (16.5, 40.2), (-16.5, 52.6), (16.5, 52.6))):
        P.place("hinge_screw", f"hinge_{n}.screw_{i + 1}", f5(a + q), t4(-4.4, tol=0.6), f5(w), face="rear", parent=f"hinge_{n}")
BY = 34.0
P.place("socket_panel", "rear.panel", f5(226.0), low(BY + 2.0, tol=4), f5(35.71), face="rear", parent="body")
P.place("bay_frame", "rear.bay_frame", f5(226.0), low(19.0, tol=3), f5(33.0), parent="body")
rear = lambda part, i, x, zz, name, **k: P.put(
    part, i, (f5(x), f5(zz)), "rear", name, face="rear", face_y=BY, manual_ref="rear", **k
)
rear("phono_switch", "rear.phono_line", 301.03, 33.2, "PHONO/LINE switch", label="PHONO/LINE")
rear("rca_r", "rear.rca_r", 283.03, 37.51, "RCA out R", label="R")
rear("rca_l", "rear.rca_l", 269.04, 37.51, "RCA out L", label="L")
rear("ground_post", "rear.ground", 252.0, 35.6, "Ground post", label="GND")
rear("usb_b", "rear.usb", 232.0, 36.8, "USB", label="USB")
rear("dc_in", "rear.dc_in", 151.98, 36.5, "DC IN 12 V", label="DC IN 12V")
for i, (a, b) in enumerate(((317.03, 35.6), (276.02, 44.5), (136.97, 35.6))):
    P.place("panel_screw", f"rear.panel_screw_{i + 1}", f5(a), low(BY, tol=4), f5(b), face="rear", parent="rear.panel")
P.place("usb_screw", "rear.usb_screw", f5(222.25), low(BY, tol=4), f5(36.5), face="rear", parent="rear.panel")
P.place(
    "label_left", "rear.label_rating", photo(33.4, "REAR", tol=1), 0.3, photo(52.0, "REAR", tol=1), face="rear", parent="body"
)
P.place(
    "label_right", "rear.label_approval", photo(421.2, "REAR", tol=1), 0.3, photo(51.2, "REAR", tol=1), face="rear", parent="body"
)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=72.22,
    rim=dict(
        bottom_r=166.0,
        bottom_h=0.0,
        lip_r=164.5,
        cone_bottom_h=3.05,
        cone_top_r=150.33,
        cone_top_h=10.79,
        chamfer_top_r=147.49,
        top_h=12.91,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("78", "big dots, no name", "33", "45"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.1, top_h=15.02, thickness=2.11, color="#161616"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, f5(85.13), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=87.24)
PWX, PWY = t4(27.15), t4(280.14)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=25.61,
    cap_dia=27.9,
    legend="off to on arc and Power on the knob",
    manual_ref="power",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (PWX, PWY),
    "deck",
    "Strobe light",
    arc=dict(centre=[27.15, 280.14], r=13.25, from_deg=-50, to_deg=28),
    manual_ref="strobe",
)
P.place("start_frame", "deck.start_frame", t4(34.18), t4(324.15), H, parent="cover")
P.put(
    "start_key", "deck.start_stop", (t4(34.18), t4(324.15)), "deck", "START/STOP", cap_text="START/STOP", manual_ref="start/stop"
)
P.place("key_frame", "deck.key_frame", t4(85.35), t4(336.06), H, parent="cover")
for n, a in ((33, 73.47), (45, 97.23)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (t4(a), t4(336.06)),
        "deck",
        f"Speed {n}",
        legend=str(n),
        light_color="#ff1a34",
        group_label="78",
        manual_ref="speed",
    )
P.put(
    "light_jack",
    "deck.light_jack",
    (t4(260.51), t4(333.59)),
    "deck",
    "Jack of the target light",
    z_base=66.22,
    manual_ref="target light",
)
P.put(
    "target_light", "deck.target_light", (t4(260.51), t4(333.59)), "deck", "Target light", z_base=77.0, manual_ref="target light"
)
P.put(
    "headshell_stand",
    "deck.headshell_stand",
    (t4(317.33), t4(27.45)),
    "deck",
    "Headshell stand",
    z_base=float(H) - 11.9,
    h=0.1,
    manual_ref="headshell stand",
)
P.place("ep_seat", "deck.ep_seat", t4(36.85), t4(35.95), float(H) - 6.5, parent="cover")
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (t4(36.85), t4(36.2)),
    "deck",
    "45 rpm adapter",
    z_base=float(H) - 5.8,
    h=0.6,
    manual_ref="45 rpm adapter",
)
P.place("tempo_well", "pitch.well", t4(414.07), t4(270.03), float(H) - 3.4, parent="cover")
P.put(
    "tempo_cap",
    "pitch.fader",
    (t4(414.07), t4(270.03)),
    "pitch",
    "Pitch slider",
    label="TEMPO",
    slot=dict(x=414.07, y0=214.62, y1=325.45, w=2.9),
    travel_mm=100.0,
    range="+-8 or +-16 %",
    orientation="vertical",
    manual_ref="pitch",
)
P.put(
    "quartz_button",
    "pitch.quartz",
    (a6(379.05), a6(315.05)),
    "pitch",
    "QUARTZ",
    label="QUARTZ",
    z_base=float(H) - 1.5,
    manual_ref="quartz",
)
P.put(
    "range_button",
    "pitch.tempo_range",
    (t4(414.06), t4(189.01)),
    "pitch",
    "TEMPO RANGE",
    label="TEMPO RANGE",
    z_base=float(H) - 1.5,
    manual_ref="tempo range",
)
for i, x, y, n in (
    ("pitch.lamp_centre", 391.56, 270.03, "Pitch lamp"),
    ("pitch.lamp_16", 414.06, 163.1, "16 % lamp"),
    ("pitch.lamp_8", 414.06, 172.0, "8 % lamp"),
):
    P.put("lamp_pill", i, (t4(x), t4(y)), "pitch", n, z_base=float(H) - 0.6, light_color="#ff2440")

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(q, i, a6(round(x, 3)), a6(round(y, 3)), f5(zz), **k)
on("scale_plate", "tonearm.base_plate", PX, PY, 72.2)
on("plate_groove", "tonearm.base_groove", PX, PY, 72.1, parent="tonearm.base_plate")
on("height_ring", "tonearm.ring", PX, PY, 74.4, parent="tonearm.base_plate")
on("arm_base", "tonearm.base", PX, PY, 83.9, parent="tonearm.ring")
on("turret", "tonearm.turret", PX, PY, 85.4, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 419.06, 101.12, 83.7, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 418.99, 101.13, 93.3, parent="tonearm.anti_skating.housing")
on("arm_bracket", "tonearm.bracket", PX, PY, 85.4, rot=round(YAW, 2), parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", PX, PY, 95.8, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 126.8, rot=-20, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 17.6 * U[0],
    float(PY) + 17.6 * U[1],
    107.47,
    axis=U,
    rot=40,
    parent="tonearm.gimbal",
)
back = [-q for q in V]
x, y = arm(-20.08, -0.19)
on("arm_body", "tonearm.body", x, y, 107.47, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, 107.47, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, 107.47, axis=back, parent="tonearm.body")
x, y = arm(-29.78, -0.19)
on("pressure_ring", "tonearm.pressure_ring", x, y, 107.47, axis=back, parent="tonearm.counterweight")
x, y = arm(-38.28, -0.19)
on("counterweight", "tonearm.counterweight", x, y, 107.47, axis=back, parent="tonearm.rear_shaft")
x, y = arm(-51.6, -0.19)
on("weight_band", "tonearm.weight_band", x, y, 107.47, axis=back, parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, 107.47, axis=HS, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *END, 110.05, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u in (("l", -6.35), ("r", 6.35)):
    on(
        "shell_screw",
        f"tonearm.shell_screw_{n}",
        *hs(u, 55.91),
        101.6,
        rot=round(SHELL + 63.3, 1),
        parent="tonearm.headshell.shell",
        face="top",
    )
on("cartridge", "tonearm.cartridge", *hs(0, 55.91), 98.3, rot=round(SHELL, 2), parent="tonearm.headshell.shell")
P.place(
    "stylus",
    "tonearm.stylus",
    a6(round(hs(0, 55.91)[0], 2)),
    a6(round(hs(0, 55.91)[1], 2)),
    two(93.6, tol=1.0),
    rot=round(SHELL, 2),
    parent="tonearm.cartridge",
)
on("lead_wires", "tonearm.lead_wires", *hs(0, 55.91), 99.05, rot=round(SHELL, 2), parent="tonearm.cartridge")
on("rest_housing", "tonearm.rest_housing", 379.05, 111.0, 83.7, parent="tonearm.base")
on("rest_post", "tonearm.rest_post", 379.05, 145.3, 93.5, parent="tonearm.rest_housing")
on("arm_rest", "tonearm.arm_rest.rest", 379.0, 145.05, 95.7, rot=-9.9, parent="tonearm.rest_post")
on("arm_clamp", "tonearm.arm_clamp.strap", 376.35, 140.35, 107.47, rot=-9.9, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 92.0, parent="tonearm.base")
on("lifter_block", "tonearm.arm_lifter.block", 355.2, 119.05, 85.4, parent="tonearm.base")
on("lifter_lever", "tonearm.lifter_lever.lever", 396.97, 120.0, 85.4, parent="tonearm.base")
on("base_cover", "tonearm.base_cover", PX, PY, 85.4, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M6", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
ST = hs(0, 66.1)
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.base_plate",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=115.0,
    h=55.6,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=379.05, y=94.97),
        effective_length_mm=230.5,
        overhang_mm=16,
        offset_angle_deg=20.9,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(379.05 - 179.98, 94.97 - 175.0), 2), published_derived=214.5),
        rest_stylus=dict(x=round(ST[0], 1), y=round(ST[1], 1)),
        pivot_to_stylus_line_deg=round(-math.degrees(math.atan2(379.05 - ST[0], ST[1] - 94.97)), 2),
        headshell_axis_deg=-31.71,
        arm_axis_h_mm=35.25,
        top_h_mm=55.6,
        tube_dia_mm=9.5,
        tube_path_rest_xy=dict(points=[[379.05, 94.97]] + path),
        rear_stub=dict(dir_xy=[0.0821, -0.9966], length_mm=64.5, dia_mm=8.8),
        counterweight=dict(
            centre_behind_pivot_mm=49.5,
            dia_mm=29.7,
            length_mm=22.5,
            end_cap=dict(dish_dia=22.4, hole_dia=10.0),
            pressure_ring=dict(dia_mm=30.5, len_mm=8.5, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(
            len_mm=41.7, w_mm=12.0, bottom_h_mm=13.2, yaw_deg=round(YAW, 1), top_h_mm=54.58, centre_offset_xy=[-14.4, -6.7]
        ),
        turret=dict(dia_mm=35.71, h_mm=22.2),
        base_well=dict(dia_mm=115.0, depth_mm=0, rings_dia_mm=[115.0, 88.2, 80.7, 35.7, 30.0]),
        height_ring=dict(dia_mm=88.2, h_mm=11.7),
        headshell=dict(
            root_xy=[370.6, 265.1],
            plate_len_mm=49.3,
            plate_w_mm=21.4,
            plate_t_mm=3.95,
            nut_dia_mm=13.0,
            nut_len_mm=14.4,
            finger_lift_len_mm=22.5,
            color="#2e2e30",
        ),
        arm_rest=dict(x=379.0, y=145.1, h_mm=48.3),
        arm_lift=dict(x=355.2, y=119.1, dia_mm=3.1, h_mm=26.2),
    ),
)
wx, wy = arm(-49.5)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    (a6(round(wx, 1)), a6(round(wy, 1))),
    ["tonearm.counterweight", "tonearm.weight_band"],
    dia=29.7,
    h=50.1,
    part_of="tonearm.arm",
)
wx, wy = arm(-35.8)
G(
    "tonearm.stylus_pressure",
    "Tracking force ring",
    "stylus_pressure_ring",
    (a6(round(wx, 1)), a6(round(wy, 1))),
    ["tonearm.pressure_ring"],
    dia=30.5,
    h=50.5,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 40.0)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    (a6(round(wx, 1)), a6(round(wy, 1))),
    [
        "tonearm.headshell.shell",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=21.42,
    d=49.28,
    h=41.8,
    rotation_deg=-31.71,
    part_of="tonearm.arm",
)
wx, wy = hs(0, 6.8)
G(
    "tonearm.locking_nut",
    "Headshell lock ring",
    "locking_nut",
    (a6(round(wx, 1)), a6(round(wy, 1))),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=42.3,
    part_of="tonearm.arm",
)
G("tonearm.height_ring", "Ribbed ring of the arm base", "arm_height_ring", (PX, PY), ["tonearm.ring"], dia=88.19, h=11.7)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (a6(418.99), a6(101.13)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=18.41,
    h=26.5,
    base_z=21.1,
    legend="ANTI-SKATING, 0 to 6",
)
G(
    "tonearm.lifter_lever",
    "Lift lever",
    "cue_lever",
    (a6(396.97), a6(120.0)),
    ["tonearm.lifter_lever.lever", "tonearm.base_cover"],
    tip=dict(x=414.2, y=112.8),
    w=6.0,
    d=20.0,
    h=47.1,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (a6(355.2), a6(119.05)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.block"],
    dia=3.1,
    h=26.2,
    curve_r_mm=37.7,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (a6(379.0), a6(145.05)),
    ["tonearm.arm_rest.rest", "tonearm.rest_housing", "tonearm.rest_post"],
    dia=9.0,
    h=48.3,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (a6(376.4), a6(140.4)),
    ["tonearm.arm_clamp.strap"],
    w=23.9,
    d=2.0,
    h=44.4,
    part_of="tonearm.arm_rest",
)

# ---- dust cover, closed; loose adapter -----------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, est(176.0, "centred on the case", 2), f5(72.23), shown=False)
for n, a in (("l", 86.0), ("r", 366.05)):
    P.place(
        "cover_hinge",
        f"dust_cover.hinge_{n}",
        f5(a),
        est(-5.0, "over the socket of the holder", 3),
        f5(62.4),
        parent="dust_cover",
        shown=False,
    )
for n, a in (("l", 7.0), ("r", 445.0)):
    P.place(
        "cover_pad",
        f"dust_cover.pad_{n}",
        photo(a, "FRONT", tol=2),
        est(335.0, "front corners", 5),
        H,
        parent="dust_cover",
        shown=False,
    )
P.place("power_adapter", "power_adapter", 226, -150, 0, shown=False)

# ---- printing ------------------------------------------------------------------------------------------------------------
INK = "#e6e6e6"


def say(t, x0, y0, x1, y1, src="M4", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", INK), **k)


say("16%", 411.15, 165.40, 416.98, 167.7)
say("8%", 411.93, 174.28, 416.2, 176.62)
say("TEMPO RANGE", 402.44, 199.42, 425.69, 201.73)
say("QUARTZ", 372.66, 325.34, 385.45, 327.62)
say("78", 83.31, 324.58, 87.14, 327.54)
P.print(
    "printed_path",
    [73.29, 325.81, 82.89, 330.86],
    "M4",
    points=[[73.44, 330.86], [73.44, 325.96], [82.89, 325.96]],
    line_mm=0.3,
    color=INK,
)
P.print(
    "printed_path",
    [87.8, 325.81, 97.4, 330.86],
    "M4",
    points=[[97.25, 330.86], [97.25, 325.96], [87.8, 325.96]],
    line_mm=0.3,
    color=INK,
)
for y, d in ((291.66, 1.6), (295.17, 2.5), (298.77, 1.6), (302.27, 2.5)):
    P.print(
        "printed_dots",
        [round(45.72 - d / 2, 2), round(y - d / 2, 2), round(45.72 + d / 2, 2), round(y + d / 2, 2)],
        "M4",
        points=[[45.72, y]],
        dot_mm=d,
        color=INK,
    )
say("78", 47.65, 290.84, 50.54, 292.5)
say("33", 47.75, 297.94, 50.65, 299.6)
say("45", 47.66, 301.44, 50.65, 303.08)
P.print(
    "printed_path",
    [378.88, 269.86, 388.16, 306.8],
    "M4",
    points=[[388.16, 270.03], [379.05, 270.03], [379.05, 306.8]],
    line_mm=0.35,
    color=INK,
    note="line from the pitch lamp to QUARTZ",
)
for k in range(11):
    y = round(220.02 + 10.003 * k, 2)
    P.print(
        "printed_line",
        [395.46, round(y - 0.3, 2), 404.26, round(y + 0.3, 2)],
        "M4",
        points=[[395.46, y], [402.9 if 0 < k < 10 else 402.9, y]],
        line_mm=0.6,
        color=INK,
    )
for k in range(10):
    y = round(225.02 + 10.003 * k, 2)
    P.print(
        "printed_line",
        [397.96, round(y - 0.23, 2), 402.9, round(y + 0.23, 2)],
        "M4",
        points=[[397.96, y], [402.9, y]],
        line_mm=0.45,
        color=INK,
    )
for y, n in ((220.02, "minus"), (320.05, "plus")):
    P.print(
        "printed_arc",
        [391.04, round(y - 2.36, 2), 395.76, round(y + 2.36, 2)],
        "M4",
        centre=[393.4, y],
        r_outer=2.357,
        arcs=[dict(a0=0, a1=360, w0=0.35, w1=0.35)],
        color=INK,
        note="circle round " + n,
    )
    P.print(
        "printed_line",
        [392.34, round(y - 0.24, 2), 394.46, round(y + 0.24, 2)],
        "M4",
        points=[[392.34, y], [394.46, y]],
        line_mm=0.5,
        color=INK,
        note=n,
    )
P.print(
    "printed_line",
    [393.14, 318.98, 393.66, 321.12],
    "M4",
    points=[[393.4, 318.98], [393.4, 321.12]],
    line_mm=0.5,
    color=INK,
    note="plus",
)
P.brand([303.64, 331.66, 352.06, 340.4], "M4", "maker logo")
say("AT-LP120XUSB", 355.7, 335.69, 369.95, 337.72, note="model name, thin letters; the drawing and early units say AT-LP120X")
say("START/STOP", 23.28, 322.88, 45.08, 325.43, level=3.13)
say("33", 66.02, 334.81, 70.34, 337.31, level=2.52)
say("45", 89.4, 334.81, 93.85, 337.31, level=2.52)
turned_text = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
    "printed_arc_text",
    [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
    src,
    text=t,
    centre=[float(c[0]), float(c[1])],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", INK),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
PW, LV = (27.15, 280.14), 21.32
turned_text("off", 9.0, -12, 11, 2.0, LV, PW, "M4")
turned_text("on", 9.0, 107, 130, 2.0, LV, PW, "M4")
turned_text("Power", 11.2, 266, 213, 2.2, LV, PW, "M4", reads="from outside")
P.print(
    "printed_path",
    [29.72, 269.97, 37.8, 283.04],
    "M4",
    points=[
        [round(27.15 + 10.5 * math.sin(math.radians(a)), 2), round(280.14 - 10.5 * math.cos(math.radians(a)), 2)]
        for a in range(17, 104, 6)
    ],
    line_mm=0.35,
    level=LV,
    color=INK,
    note="arc from off to on",
)
P.print(
    "printed_icon",
    [29.86, 269.97, 32.37, 270.98],
    "M4",
    icon="arrow head",
    outline=[[29.86, 269.97], [32.28, 270.03], [32.37, 270.98]],
    level=LV,
    color=INK,
)
P.print(
    "printed_icon",
    [37.36, 280.28, 38.52, 282.97],
    "M4",
    icon="arrow head",
    outline=[[37.36, 282.97], [38.52, 280.84], [37.76, 280.28]],
    level=LV,
    color=INK,
)
P.print(
    "printed_line",
    [36.23, 274.07, 37.59, 275.04],
    "M4",
    points=[[36.3, 274.91], [37.52, 274.2]],
    line_mm=0.3,
    level=LV,
    color=INK,
)
P.brand([48.0, 164.6, 161.0, 185.4], "TOP", "maker logo on the felt mat", level=15.05)
AK, AL = (418.99, 101.13), 26.5
turned_text("ANTI-SKATING", 6.4, -66, 60, 1.35, AL, AK, "M6")
for k in range(31):
    a = 270 - 28.9 * k / 5
    o = k % 5 == 0
    b, e = [
        [round(AK[0] + r * math.sin(math.radians(a)), 2), round(AK[1] - r * math.cos(math.radians(a)), 2)]
        for r in (6.3 if o else 7.15, 8.1)
    ]
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), round(max(b[0], e[0]) + 0.1, 2), round(max(b[1], e[1]) + 0.1, 2)],
        "M6",
        points=[b, e],
        line_mm=0.4 if o else 0.25,
        level=AL,
        color=INK,
    )
for k in range(7):
    turned_text(
        str(k), 5.3, round(270 - 28.9 * k + 7, 1), round(270 - 28.9 * k - 7, 1), 1.2, AL, AK, "M6", reads="upright at 270"
    )
z2 = lambda x: H
rprint = lambda t, x0, z0, x1, z1: P.print(
    "printed_text", [x0, z0, x1, z1], "M5", face="rear", text=t, size_mm=round(z1 - z0, 2), color="#c9ccd2", level=-BY
)
rprint("LINE", 294.7, 29.0, 299.3, 30.9)
rprint("PHONO", 303.2, 29.0, 311.0, 30.9)
rprint("R", 282.1, 26.7, 284.1, 29.1)
rprint("L", 268.4, 26.7, 270.0, 29.1)
rprint("GND", 249.0, 26.7, 255.0, 29.1)
rprint("USB", 229.2, 26.7, 234.8, 29.1)
rprint("DC IN 12V", 146.0, 26.7, 158.0, 29.1)
P.print(
    "printed_icon",
    [147.6, 23.6, 156.4, 25.6],
    "REAR",
    face="rear",
    icon="polarity: minus outside, plus on the pin",
    color="#c9ccd2",
    level=-BY,
)
for i, t in enumerate(("DIRECT DRIVE TURNTABLE", "AT-LP120XUSB   INPUT: 12V 3A", "MADE IN CHINA")):
    P.print(
        "printed_text",
        [31.0, round(54.2 - 2.6 * i - (2.0 if i == 2 else 0), 1), 56.0, round(55.7 - 2.6 * i - (2.0 if i == 2 else 0), 1)],
        "REAR",
        face="rear",
        text=t,
        size_mm=1.5,
        color="#e4e4e4",
    )
P.brand([28.0, 57.0, 56.5, 62.0], "REAR", "maker logo on the rating label", face="rear")
P.brand([10.0, 47.0, 26.0, 62.0], "REAR", "approval marks", face="rear")

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for k, f in (("FRONT", "work/cam-1.json"), ("HERO", "work/cam-2.json"), ("LEFT", "work/cam-3.json")):
    if os.path.exists(f"{P.raw}/{f}"):
        P.camera_file(k, f, k, "the dust cover stands open here; the packet leaves it off")
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
P.spare(
    ["counterweight", "weight_band", "pressure_ring"],
    "702-120X-133",
    "WEIGHT",
    "https://www.turntablelab.com/collections/audio-technica-parts",
    "the whole weight of the black unit: bore, scale, teeth, chrome",
)
P.spare(
    "dust_cover",
    "705-140XP-1815",
    "COVERP",
    "https://www.turntablelab.com/collections/audio-technica-parts",
    "the cover alone; it fits the LP140XP too",
)
P.gaps = [
    "No picture straight from the left or right end was found: the ends are plain walls in both three-quarter pictures; nothing lies on them. All pictures are front, top, rear, below and three-quarter.",
    "How deep the socket panel stands in its bay is read from one photo from below: 34 +- 4 mm.",
    "Everything on the underside comes from one phone photo (places +- 2 mm); foot centres along the depth 40.5 and 314 +- 2.",
    "Depth of the pitch slider well, the seat of the 45 adapter, the headshell stand, the well under the platter and the rings round QUARTZ and TEMPO RANGE are estimates.",
    "The side outlines of cartridge and stylus are corners measured in the solved maker pictures (+- .8 mm); the lower line of the headshell hood comes from angled close-ups (+- 1 mm).",
    "The dust cover has no side drawing: its depth is an estimate.",
    "The size of the power adapter is not published.",
    "The top view of the manual is drawn 352.96 deep; places were moved .48 mm to the rear to meet the published 352.0. In the straight maker picture the platter stands .5 to .7 mm away from the drawn place; the drawing was kept because it gives the published 214.5 mm from pivot to spindle.",
    "The straight maker picture shows the force ring and the toothed band of the weight a little longer than the drawing (whole weight 28 against 27 mm); the drawn total was kept and divided as in the picture.",
    "The sites audio-technica.com, thomann, crutchfield, adorama, fullcompass and trustedreviews turn the tool away; their pages were not read.",
    "Differences to the older AT-LP120-USB, as the shop comparison (source CMP) states them; the older unit was not measured and none of its pictures is used here: the X weighs about 17.6 lb, some 6 lb less; nearly the same outline but 1/2 inch lower; the arm height cannot be set any more (fixed); outside AC adapter, the older one converts inside its body; all cables come off; the target light is a plug-in LED; new motor with more starting torque. Both have the 33, 45 and 78 keys, feet and a hinged cover. More about the older body: not found.",
    "The target light stands in its jack: deck.light_jack and deck.target_light overlap on purpose.",
    "Platter: with the cameras tied to the printed marks of the top face, all three angled maker pictures show the strobe dots about 0.4 % further out (0.6 mm at the outer row) and the platter 0.7 to 1.2 mm nearer to the player than drawn. The published 332 mm and the drawing were kept; the dot radii carry +- 0.7 mm. The platter of each picture is turned by 0.7 to 1.4 degrees against the packet.",
    "In the maker pictures the headshell hangs 2.5 to 3 mm lower at its front than in the front view of the manual (needle at 90.5, not 93.6: the arm hangs down by about .7 degrees) and the cartridge is screwed on 1.5 mm further back in its slots. The packet keeps the level arm of the drawing; the shapes of cartridge and stylus are taken against the needle point.",
    "The words of the socket panel belong on the panel deep in the bay (level -34); the test build of the kit shows all rear print on the plane of the rear wall.",
    "The automatic test of the straight maker picture against the layout failed: 4 of 28 pieces within .5 mm. That picture is a perspective shot (raised pieces move outward by several mm) and black on black; by eye the marks and keys at the height of the top face lie on it to about 1 mm.",
    "LEFT and HERO look like the same maker shot in two crops: they are not independent of each other.",
]
P.brief = dict(
    summary="Direct drive turntable in anthracite (also sold in silver) with an S-shaped tonearm, red strobe lamp in the power knob, a plug-in target light, a big square START/STOP key and a hinged clear cover.",
    start_from="The PLX-500 packet: same platter with four rows of strobe dots, same bracket, gimbal, arm body and tube, all 16.2 mm lower. Different here: case, feet, bottom cover, socket bay, power knob window, square start key, target light, headshell, cartridge, weight, pitch well, no height scale.",
    new_shapes=[
        "Headshell with a flat top that narrows to the rear and sloped flanks, blade-shaped finger lift.",
        "Black cartridge with a green stylus block.",
        "Weight in chrome with a black toothed band and a black force ring with scale.",
        "Plug-in target light: tapered post with a small hood and lens.",
        "Power knob: sleeve with a curved red lamp recess under a hood, ribbed cap that sticks out on the left.",
        "Socket panel deep in a bay of the rear wall; round hollow feet with ribs; bottom tub with grip grooves.",
        "Arm base with a ribbed ring, nose, cover plate and anti-skating arm that hang over it.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal: the stylus is 230.5 mm from the pivot.",
    "Pressing 33 and 45 together gives 78.",
    "The target light can be pulled out.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
