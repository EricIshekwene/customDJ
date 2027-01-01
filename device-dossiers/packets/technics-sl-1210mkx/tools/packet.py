"""Technics SL-1210MKX packet. Run: /home/user/envs/measure/bin/python packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("technics-sl-1210mkx", raw=os.environ.get("RAW", "/home/user/raw/technics-sl-1210mkx"), kit=KIT)
M = "manual/sl_1210mkxe_dvqp3576za_x1_guide_eng_s.pdf"
for n, t in (
    (7, "accessories"),
    (8, "names of the parts and a true-to-scale rear view"),
    (9, "cartridge, 52 mm gauge"),
    (11, "underside of the platter, motor board"),
    (15, "balance weight and stylus pressure"),
    (16, "arm height scale and lock"),
    (17, "arm lift screw"),
    (20, "DIP switches under the platter"),
    (21, "pitch range and pitch slider"),
    (24, "specifications"),
):
    P.source(f"M{n}", M, page=n, title=f"Usage guide DVQP3576ZA p.{n}: {t}", **(dict(tag="drw", tol=0.3) if n == 8 else {}))
SV = lambda key, n, t: P.source(key, f"sonovente_128545_{n}.jpg", title=t)
SV("HERO", 1, "Maker picture, three-quarter view, 3000 px")
SV("HIGH", 2, "Maker picture, high front view, 3000 px")
SV("FRONT", 3, "Maker picture, front at face level, 3000 px")
SV("TOP", 4, "Maker picture, straight-on top view, 6.5 px per mm")
SV("COVER", 5, "Maker picture, dust cover on, 3000 px")
SV("PLATCU", 10, "Maker close-up from above, platter without mats")
SV("WELLCU", 11, "Maker close-up from above, platter taken off")
SV("LIGHTCU", 12, "Maker close-up, stylus light on")
SV("REARCU", 13, "Maker close-up, rear terminals")
SV("SHELLCU", 17, "Maker close-up, headshell and tube clip from below")
SV("WEIGHTCU", 18, "Maker picture, inner weight block")
SV("FOOTCU", 19, "Maker picture, foot on its own")
SV("FOOTDARK", 9, "Maker picture, foot under the unit")
P.source(
    "REARCU2",
    "kopfhoerer_Technics-SL-1210MKX-News-5-scaled.jpg",
    title="Maker close-up of the rear terminals at 2560 px, on a news page",
)
P.source("LABEL", "audiofanzine_technics-sl-1210mkx-6995540.png", title="Real photo of the rating label")
P.source(
    "PAGE",
    url="https://www.sonovente.com/en-gb/technics-sl-1210mkx-p128545.html",
    title="Shop page with the maker pictures",
    kind="page",
)
P.source(
    "NEWS",
    url="https://musictech.com/news/gear/technics-sl-1210mkx/",
    title="News, October 2026: on sale in January 2027",
    kind="page",
)
P.source(
    "NEWS2",
    url="https://www.stereonet.com/news/technics-sl-1210mkx-pitched-to-play",
    title="News, October 2026: prices and what is new",
    kind="page",
)
P.source(
    "TTL",
    url="https://turntablelab.com/sl1210mkx",
    title="Shop page: pre-order, ships January 2027; heavier by 5.3 lbs than the SL-1200MK7",
    kind="page",
)
P.source(
    "SUPPORT",
    url="https://av.jpn.support.panasonic.com/support/technics/downloads/oi/SL-1210MKX.html",
    title="Maker support page with the usage guide",
    kind="page",
)
m8 = lambda v, how=None, tol=0.3: drw(v, "M8", how, tol)
top = lambda v, how="straight-on top picture, corrected for height", tol=0.3: photo(v, "TOP", how, tol)
two = lambda v, how="two angled pictures, cameras solved on the strobe dots", tol=0.8: photo(v, "HERO+HIGH", how, tol)
fr = lambda v, how="front picture at face level", tol=0.4: photo(v, "FRONT", how, tol)
f3 = lambda v: round(float(v), 3)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = pub(453, "M24"), pub(353, "M24"), m8(86.3, "top face above the desk in the rear view", 0.3)
TX, TY, CAM = (
    226.5,
    176.5,
    1150.0,
)  # the top picture was taken from about 1150 mm above the middle of the unit (this distance makes 583 dots of both angled pictures fit best)


def tru(x, y, z):
    k = 1 - z / CAM
    return TX + (x - TX) * k, TY + (y - TY) * k  # place in the top picture -> true place of a thing z above the top face


CX, CY = top(179.5, "centre of the four rows of dots", 0.3), top(175.1, "centre of the four rows of dots", 0.3)
PX, PY = two(
    377.7, "centre of the arm base circles 377.5 and the pivot screw in two pictures 377.0; arm body axis 377.9", 0.6
), two(88.9, "arm base circles 89.6, pivot screw 87.8", 0.8)
RX, RY = top(377.45, "circles of the arm well and of the height ring", 0.3), top(89.6, "circles of the arm well", 0.4)
FEET = [
    (two(31.8), est(32.9, "as far from the rear edge as the front feet are from the front edge", 2)),
    (two(421.2), est(32.9, "as far from the rear edge as the front feet are from the front edge", 2)),
    (two(31.8), two(320.1)),
    (two(421.2), two(320.1)),
]
P.identity = dict(
    brand="Technics",
    model="SL-1210MKX",
    maker="Panasonic Entertainment & Communication (Technics brand)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2027, "NEWS", "shown in October 2026, in the shops from January 2027"),
    status="announced in October 2026, pre-order on 31 December 2026, ships from January 2027 (GBP 1,299, EUR 1,499, USD 1,899.99, AUD 2,599)",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
    sister="SL-1200MK7 / SL-1210MK7",
    new_against_the_mk7=[
        "weight 11.9 kg instead of 9.6 kg: a cast block inside",
        "new larger knurled feet",
        "pitch ranges +-4, 8, 16 and 50 % on a small panel with two keys; the MK7 has one x2 key",
        "quieter RESET key without click",
        "larger earth terminal",
        "clip with two screws under the arm tube behind the lock nut (reinforced headshell joint)",
        "bright silver tonearm",
        "own slip mat",
    ],
)
P.body(
    W,
    D,
    H,
    m8(25.0, "under the round corner blocks"),
    corner_r=top(2.5, "corner of the top plate", 0.7),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(169, "M24", "with the dust cover on"), weight_kg=pub(11.9, "M24")),
    measured=dict(
        body_bottom_above_desk_mm=m8(9.7, "belly of the rear view"),
        top_plate_band_mm=m8(10.3, "from 76.0 to 86.3"),
        overall_height_mm=two(
            138.3,
            "pivot screw on top of the arm bracket; the rear view draws the arm 2 mm higher because its height ring is turned up",
            1,
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=61.9,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=61.9,
        shape="black ring with five knurled bands round a rubber dome",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1a1a1b",
        top_color="#232324",
        legend_color="#d2d2d3",
        legend_dim_color="#9a9a9b",
        top_roughness=0.6,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(part="top plate", material="die-cast aluminium", finish="fine black grain, satin", color="#232324", src="TOP"),
    dict(part="cabinet", material="resin with glass fibre (est)", finish="fine black grain, matt", color="#1a1a1b", src="FRONT"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned lip and shoulder, black strobe band with bright raised dots",
        color="#c4c4c6",
        src="HERO",
    ),
    dict(part="tonearm", material="aluminium", finish="polished silver", color="#cfcfd2", src="HIGH"),
]
P.specs = dict(
    drive="direct drive, coreless brushless DC motor",
    speeds="33 1/3, 45 rpm, 78 rpm with a DIP switch",
    pitch_range_pct="+-4, 8, 16, 50",
    starting_torque="0.18 N m (1.8 kgf cm)",
    start_time_s=0.7,
    brake="electronic",
    wow_flutter_pct=0.025,
    platter_mm=332,
    platter_weight_kg=1.8,
    tonearm="static balance, S-shaped",
    effective_length_mm=230,
    overhang_mm=15,
    offset_angle_deg=22,
    tracking_error="2 deg 32 min outer, 0 deg 32 min inner groove",
    arm_height_range_mm=6,
    stylus_pressure_g="0 to 4",
    headshell_weight_g=7.6,
    cartridge_weight_g="5.6 to 12.0",
    power="AC 100 to 240 V, 50/60 Hz, 7 W, 0.2 W off",
    weight_kg=11.9,
)
P.io = [
    dict(panel="rear", what="PHONO OUT, RCA", count=2),
    dict(panel="rear", what="PHONO EARTH terminal", count=1),
    dict(panel="rear well, side wall", what="AC inlet", count=1),
    dict(panel="under the platter", what="USB type C, service only", count=1),
]
PV = math.hypot(float(PX) - float(CX), float(PY) - float(CY))
ST = (333.9, 317.4)  # stylus tip in the maker's 52 mm position: 52 mm from the mounting end of the headshell
P.check("top plate: width divided by depth of the outline in the top picture", 1.2838, 453 / 353, "M24", 0.2)
P.check("platter diameter over the lip, corrected for the height of the camera", 332.9, 332, "M24", 0.5)
P.check("pivot to spindle: published effective length less overhang", PV, 215, "M24", 1)
P.check("pivot to stylus tip", math.hypot(ST[0] - float(PX), ST[1] - float(PY)), 230, "M24", 1.5)
P.check(
    "offset angle: headshell axis against the line from pivot to stylus",
    33.0 - math.degrees(math.atan2(float(PX) - ST[0], ST[1] - float(PY))),
    22,
    "M24",
    2,
)
P.check("dots of the second row against the third for +3.3 %", 188 / 182, 1.033, "TOP", 0.2)
P.check("dots of the first two rows for -3.3 %", 176 / 182, 0.967, "TOP", 0.2)
P.check("dots of row 1 for +6.4 %, 171 against 182", 182 / 171, 1.064, "TOP", 0.2)

# ---- case ----------------------------------------------------------------------------------------------------------------
disc = lambda x, y, r, n=60, a0=0, a1=360: [
    [f3(x + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))), f3(y - r * math.cos(math.radians(a0 + (a1 - a0) * i / n)))]
    for i in range(n + (a1 - a0 < 360))
]  # degrees from the rear edge, clockwise
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=m8(10.3, "from 76.0 to 86.3", 0.2)),
    dims=dict(corner_r=top(2.5, tol=0.7), edge_r=photo(0.5, "HERO", "fine bright line along the edge", 0.3)),
    look=dict(type="plate"),
    material="die-cast aluminium",
    colour="#232324",
    finish="fine black grain, satin; printing light grey",
    detail=[
        "It stands 0.6 mm out over the cabinet at both ends (front picture; the rear drawing has 1.08); a dark line runs below it.",
        "Its edge leans in by about 0.3 mm from bottom to top, before the 0.5 mm round.",
    ],
    refs=[
        ("TOP", "outline, openings and printing"),
        ("M8", "height of the band"),
        ("FRONT", "band over the cabinet"),
        ("HERO", "edge and corner"),
    ],
    build=["Rounded plate, sharp edges with a .5 mm round.", "Cut the openings from assembly.json."],
    unknown=["ribs below"],
)
HB = 66.3
P.part(
    "case",
    "Cabinet",
    "chassis",
    dict(
        w=fr(
            451.8,
            "upper edge right below the top plate; 448.1 at the crease; the rear drawing has 450.84, about the middle of both",
            0.4,
        ),
        d=est(351.8, "the same step of 0.6 as at both ends", 0.6),
        h=m8(66.3, "from 9.7 to 76.0"),
    ),
    dims=dict(
        w_at_crease=fr(448.1, "both edges in the front picture, 1.87 in on each side", 0.4),
        draft_deg=fr(3.3, "both ends lean in toward the bottom", 0.3),
        chamfer_top_z=m8(44.0),
        corner_block_z=m8(25.0),
        corner_block_r=m8(28.2, "from the arch it cuts in the chamfer", 0.6),
        belly_z=m8(9.7),
        belly_x0=m8(74.7),
        belly_x1=m8(378.3),
        belly_y1=est(262.0, "its front edge lies in the dark of the front picture", 30),
        well_x0=m8(134.0),
        well_x1=m8(320.0),
        well_top_z=m8(64.0),
        well_depth=est(24.0, "the terminals and their labels are drawn; depth guessed from the shaded side wall", 6),
    ),
    profile=dict(
        kind="solids",
        base="9.7 above the desk",
        solids=[dict(inset=[[18.7, 16.9], [17.0, 16.9], [1.87, 34.3], [0, 66.3]], w=451.8, d=351.8, r=5)]
        + [
            dict(rz=[[0, 15.3], [28.2, 15.3], [28.2, 38], [0, 38]], at=[f3(a - 226.5), f3(b - 176.5), 0])
            for a, b in [(float(p), float(q)) for p, q in FEET]
        ]
        + [
            dict(pts=[[-160.5, 16.95], [-151.8, 0], [151.8, 0], [160.5, 16.95]], d=260.9, at=[0, -44.95, 0]),
            dict(
                pts=[
                    [-225.9, 66.3],
                    [-224.05, 34.3],
                    [-169.5, 34.3],
                    [-169.5, 16.9],
                    [-160.5, 16.9],
                    [-151.8, 0],
                    [151.8, 0],
                    [160.5, 16.9],
                    [169.5, 16.9],
                    [169.5, 34.3],
                    [224.05, 34.3],
                    [225.9, 66.3],
                ],
                d=30,
                at=[0, -160.9, 0],
                within=dict(inset=[[0, 0], [0, 66.3]], w=451.8, d=351.8, r=5),
            ),
            dict(box=[186.0, 26.0, 55.3], r=2, at=[0.5, -164.5, -1], cut=True),
            dict(box=[105.0, 62.0, 14.3], r=3, at=[40.0, -146.0, -2.5], cut=True),
            dict(xy=[[-92.6, -175.4], [-91.6, -175.4], [-83.0, -151.4], [-92.6, -151.4]], h=54.3),
            dict(cyl=[340, 60], at=[-47.0, -1.4, 40], cut=True),
            dict(box=[90, 100, 60], at=[151, -87, 40], cut=True),
            dict(box=[24, 130, 40], at=[190, 68, 40], cut=True),
        ],
        c="drw",
        src="M8",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="resin with glass fibre (est)",
    colour="#1a1a1b",
    finish="fine grain, matt",
    detail=[
        "Front and both ends lean in by 3.3 degrees from the top plate down to 44, then a 45 degree chamfer inwards (front: taken from both ends).",
        "Four upright round blocks over the feet cut an arch into the chamfer, highest 39.2 above the desk.",
        "The rear wall goes straight down to the belly (only over the rear feet it has the chamfer with the arches); a wide well in it carries the terminals.",
        "Below the terminal plate the belly is open from x 214 to 319 and up to 21.5 above the desk; how deep is not shown.",
        "In the well the wall with the AC inlet stands at an angle: its frame shows 10 mm wide in the straight rear view.",
        "Two more upright lines in the well at x 147 and x 173.5 (top) to 176.5 (bottom) show that its back wall is not flat there; the drawing gives no depth.",
        "Hollow inside; the openings below platter, arm and pitch slider are only there so that nothing collides.",
    ],
    refs=[
        ("M8", "rear view: every edge and height"),
        ("FRONT", "chamfer and both arches"),
        ("HERO", "front corner over the foot"),
        ("REARCU", "well and rear wall"),
        ("LABEL", "lower rear corner beside the well"),
    ],
    build=["Rounded box with the chamfer of the profile.", "Round blocks at the corners, belly tray, well at the rear."],
    unknown=["underside: no picture from below was found", "depth of the well", "inner walls"],
)
P.part(
    "weight_block",
    "Inner weight block",
    "other",
    dict(
        w=est(300.0, "the maker shows the block without a scale; drawn to fill the cabinet between the feet", 60),
        d=est(200.0, "from the same picture", 50),
        h=est(22.0, "from the same picture", 8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-147, -60],
                    [-120, -100],
                    [-20, -98],
                    [20, -70],
                    [40, -95],
                    [80, -98],
                    [95, -60],
                    [150, 55],
                    [148, 75],
                    [60, 92],
                    [-60, 98],
                    [-140, 60],
                ],
                holes=[disc(-30, -22, 50, 36)],
                h=22,
            )
        ]
        + [
            dict(cyl=[18, 30], at=[x, y, 8], cut=True)
            for x, y in ((-105, 30), (60, -45), (40, 12), (0, 72), (70, 66), (-108, -50))
        ],
        c="est",
        src="WEIGHTCU",
        tol=50,
    ),
    look=dict(type="other"),
    material="cast iron (est)",
    colour="#1b1b1c",
    finish="coarse black casting",
    detail=[
        "New on the MKX: it brings the weight from 9.6 to 11.9 kg.",
        "A cloverleaf opening round the motor, blind holes with screws, bevelled edges.",
    ],
    refs=[("WEIGHTCU", "the block on its own"), ("M24", "weight 11.9 kg"), ("TTL", "5.3 lbs heavier than the SL-1200MK7")],
    build=["Only for an exploded view; it is never seen from outside."],
    unknown=["size", "place"],
)
KN = [
    [
        f3((30.0 + (0.95 if i % 2 else 0)) * math.sin(math.radians(1.875 * i))),
        f3(-(30.0 + (0.95 if i % 2 else 0)) * math.cos(math.radians(1.875 * i))),
    ]
    for i in range(192)
]
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(
        dia=two(61.9, "both side edges of two feet in two pictures; the rear view draws the old 54.4 ring", 0.8),
        h=m8(19.4, "from 1.7 to 21.1"),
    ),
    dims=dict(
        band_count=5,
        band_pitch=fr(3.16, "five bands", 0.1),
        teeth=photo(96, "FOOTCU", "tooth pitch 2.05 at the front of the ring", 6),
        top_opening_dia=photo(48.8, "FOOTCU", "edge of the grooved top against the ring", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [24.4, 4],
                    [24.4, 19.0],
                    [28.6, 19.4],
                    [29.6, 18.9],
                    [30.0, 17.6],
                    [30.0, 1.6],
                    [28.6, 0],
                    [0, 0],
                    [0, 4],
                    [24.4, 4],
                ]
            )
        ]
        + [dict(xy=KN, h=2.55, at=[0, 0, f3(1.6 + 3.16 * k)]) for k in range(5)],
        c="photo",
        src="FRONT+FOOTCU",
        tol=0.8,
    ),
    look=dict(type="foot"),
    material="aluminium or hard resin (est)",
    colour="#1d1d1f",
    finish="black, satin; bright glints on the knurl points",
    detail=[
        "Five bands of pointed teeth, each tooth a four-sided pyramid; a fine groove between the bands.",
        "The flat top has fine concentric grooves and a round opening with a rubber dome in it.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("FOOTCU", "ring, grooves and dome close up"),
        ("FRONT", "five bands from the front"),
        ("HERO", "under the front corner"),
        ("FOOTDARK", "under the unit"),
    ],
    build=["Revolve the ring.", "Five knurled bands: round every tooth to a pyramid with its point 0.95 out."],
    unknown=["travel of the thread"],
)
P.part(
    "foot_neck",
    "Foot, rubber dome",
    "foot",
    dict(
        dia=m8(40.0, "neck between ring and corner block", 1),
        h=m8(11.0, "from 14.0 to 25.0; its lower part is hidden in the ring", 4),
    ),
    dims=dict(boss_dia=photo(15.8, "FOOTCU", tol=1.5), top_dia=m8(20.5, "upper end of the drawn neck", 1)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [20.0, 0], [20.0, 5.0], [18.5, 8.0], [15.0, 9.6], [9.0, 10.2], [7.9, 11.0], [0, 11.0]],
        c="photo",
        src="FOOTCU",
        tol=1.5,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#111113",
    finish="satin black",
    refs=[("FOOTCU", "dome with its upper boss"), ("FRONT", "dark neck above the ring"), ("M8", "neck")],
    build=["Revolve the profile."],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=m8(44.8), h=m8(1.7)),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("M8", "pad under the ring"), ("FRONT", "shadow under the ring")],
    build=["Flat disc."],
)
P.part(
    "foot_bolt",
    "Bolt of the foot",
    "screw",
    dict(dia=photo(6.0, "FOOTCU", "against the ring of 61.9; M6", 0.6), h=est(25.0, "cut off by the picture", 8)),
    look=dict(type="screw"),
    material="steel, zinc plated",
    colour="#c9ccd0",
    finish="bright",
    refs=[("FOOTCU", "thread above the dome"), ("M8", "the foot screws into the corner block")],
    build=["Threaded rod out of the boss; hidden once the foot is on."],
    unknown=["length"],
)

# ---- rear well -----------------------------------------------------------------------------------------------------------
P.part(
    "rear_panel",
    "Terminal plate",
    "plate",
    dict(w=m8(111.0, "x 199.3 to 310.3"), d=m8(40.4, "z 23.4 to 63.8"), h=est(1.5, "rim that shows round it", 0.6)),
    dims=dict(
        inner_w=m8(105.5),
        inner_h=m8(37.5),
        side_slope_mm=m8(3.0, "its left side seen from behind leans in toward the bottom", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-52.5, -20.2], [55.5, -20.2], [55.5, 18.0], [53.3, 20.2], [-50.5, 20.2], [-51.0, 19.0]], h=1.0),
            dict(
                xy=[[-55.5, -20.2], [55.5, -20.2], [55.5, 18], [53.3, 20.2], [-50.0, 20.2], [-52.5, 18.0]],
                holes=[[[-52.9, -18.9], [52.6, -18.9], [52.6, 18.6], [-49.8, 18.6]]],
                h=1.5,
            ),
        ],
        c="drw",
        src="M8",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="resin (est)",
    colour="#1c1c1d",
    finish="coarse black grain; the lettering is raised, not printed",
    refs=[("M8", "outline"), ("REARCU", "grain, rim and raised lettering")],
    build=["Plate with a raised rim, on the back wall of the well."],
)
for c, col, n in (("l", "#e6e6e4", "L"), ("r", "#c23546", "R")):
    P.part(
        f"rca_{c}",
        f"PHONO OUT {n}",
        "socket",
        dict(dia=m8(8.6, "barrel"), protrude=photo(9.0, "REARCU", "barrel against its width", 1.5)),
        dims=dict(recess_dia=m8(12.2, "round recess in the plate"), hole_dia=m8(4.7), pitch=m8(14.1)),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[8.6, 9.0], bevel=0.3, colour="#c9a24a", metal=True),
                dict(cyl=[7.0, 0.5], at=[0, 0, 8.8], colour=col),
                dict(cyl=[4.0, 8], at=[0, 0, 3.0], cut=True),
                dict(cyl=[11.4, 0.8], colour="#0b0b0c"),
            ],
            c="drw",
            src="M8",
            tol=0.4,
        ),
        look=dict(type="socket", style="rca"),
        material="gilt metal, coloured ring",
        colour=col,
        finish="gilt, glossy",
        standard="rca-jack",
        refs=[("M8", "three circles"), ("REARCU", "gilt barrel with its coloured ring")],
        build=["Shared RCA jack, barrel 8.6 wide in a 12.2 recess."],
    )
P.part(
    "earth_terminal",
    "PHONO EARTH terminal",
    "screw",
    dict(dia=m8(8.56, "knob"), protrude=photo(10.5, "REARCU", "knurled knob against its diameter", 1.5)),
    dims=dict(plate_w=m8(10.4), plate_h=m8(12.65), slot_w=photo(0.9, "REARCU", tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[10.4, 12.65, 0.8], colour="#d9d9da", metal=True),
            dict(cyl=[4.0, 4.0], colour="#bfbfc1", metal=True),
            dict(cyl=[8.56, 8.0], at=[0, 0.05, 2.5], bevel=0.4),
            dict(box=[9, 0.9, 1], at=[0, 0.05, 9.8], cut=True),
        ],
        c="drw",
        src="M8",
        tol=0.4,
    ),
    look=dict(type="ground_terminal"),
    material="nickel-plated brass",
    colour="#d6d6d8",
    finish="bright, fine diamond knurl",
    detail=["Larger than on the MK7 so that it can be turned with the fingers."],
    motion=dict(kind="rotate", axis="along itself", range_deg=None),
    refs=[
        ("M8", "square plate and knob"),
        ("REARCU", "knurl and slot"),
        ("REARCU2", "the same at 2560 px"),
        ("NEWS2", "smaller refinements"),
        ("TTL", "larger ground post"),
    ],
    build=["Square plate, threaded post, knurled knob with a slot."],
)
P.part(
    "panel_screw",
    "Screw of the terminal plate",
    "screw",
    dict(dia=m8(5.66), h=est(1.6, "usual pan head", 0.5)),
    dims=dict(cross_w=m8(3.66, tol=0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("M8", "head"), ("REARCU", "cross recess")],
    build=["Pan head with a cross recess."],
)
P.part(
    "ac_inlet",
    "AC inlet",
    "socket",
    dict(
        w=est(26.0, "usual frame of an IEC C14 inlet; the rear view shows it at an angle, 10 mm wide", 2),
        hgt=m8(40.4, "frame from 23.3 to 63.7", 1),
    ),
    dims=dict(protrude=m8(2.0, "edge of its frame", 1)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[26.0, 40.4, 2.0], r=2), dict(box=[24.0, 16.6, 1.8], r=2, at=[0, 0, 0.6], cut=True)]
        + [dict(box=[2, 4, 1.0], at=[x, y, 0.3], colour="#c9c9cb", metal=True) for x, y in ((-7, 2), (7, 2), (0, -2))],
        c="est",
        src="M8",
        tol=2,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#161617",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("M8", "named AC IN; seen at an angle in the side wall of the well"), ("M7", "AC mains lead of the unit")],
    build=["Shared IEC C14 inlet in the side wall of the well, pointing to the terminals."],
    unknown=["its face: no picture shows it"],
)
P.part(
    "rating_label",
    "Rating label",
    "plate",
    dict(
        w=photo(52.0, "LABEL", "against the 58.5 wide wall beside the well", 2),
        d=photo(32.4, "REARCU", "from 14.9 to 47.3 above the desk", 2),
        h=est(0.1, "printed film", 0.05),
    ),
    look=dict(type="plate"),
    material="printed film",
    colour="#4a4b50",
    finish="grey, white lettering",
    printed=[
        "Model / Modele SL-1210MKX",
        "DIRECT DRIVE TURNTABLE SYSTEM / PLATINE TOURNE-DISQUE A ENTRAINEMENT DIRECT",
        "MAR 100 V-240 V ~ 7 W 50 Hz / 60 Hz",
        "Panasonic Corporation Osaka Japan",
        "Made in Malaysia / Fabrique en Malaisie",
        "DVQL2122ZA/X1",
    ],
    refs=[("LABEL", "whole label on a real unit"), ("REARCU", "its right half beside the well")],
    build=["Grey film on the rear wall; leave the marks and the maker logo blank."],
)

# ---- well under the platter ----------------------------------------------------------------------------------------------
WZ = est(-13.0, "floor under the platter; no picture shows its depth", 5)
P.part(
    "platter_well",
    "Well under the platter",
    "ring",
    dict(dia=top(338.6, "outer edge of the dark gap", 0.4), h=est(13.0, "no picture shows its depth", 5)),
    dims=dict(
        gap_w=top(2.85, "dark gap round the lip", 0.3),
        board_opening_offset=photo(6.0, "WELLCU", "dark gap round the motor board", 1),
    ),
    profile=dict(
        kind="solids",
        base="its floor",
        solids=[
            dict(xy=disc(0, 0, 169.3, 90), holes=[disc(0, 0, 80.0, 48)], h=2.5),
            dict(rz=[[80, -4], [80, 2.5], [84, 2.5], [84, -4], [80, -4]]),
            dict(rz=[[0, -5], [84, -5], [84, -4], [0, -4], [0, -5]]),
            dict(rz=[[150, 2.5], [152, 5.0], [156, 5.0], [158, 2.5], [150, 2.5]]),
            dict(rz=[[168.3, 0], [169.3, 0], [169.3, 12.8], [168.3, 12.8], [168.3, 0]]),
        ],
        c="est",
        src="WELLCU",
        tol=5,
    ),
    look=dict(type="ring"),
    material="part of the top plate",
    colour="#202021",
    finish="fine black grain",
    detail=["Flat floor with a low round rib near the edge; a pit in the middle holds the motor board."],
    refs=[("WELLCU", "floor, ribs and pit"), ("M11", "platter taken off"), ("TOP", "gap round the platter")],
    build=["Round tray under the platter."],
    unknown=["depth"],
)
arcp = lambda r, a0, a1, n=8: disc(0, 0, r, n, a0, a1)
BOARD = (
    arcp(74.0, 6.6, 44.8)
    + arcp(73.7, 94.7, 139.9)
    + [[53.1, 73.9], [7.6, 91.3], [0.9, 73.9]]
    + arcp(74.0, 183.0, 223.2)
    + arcp(74.4, 265.4, 312.7)
)
P.part(
    "motor_board",
    "Motor board",
    "plate",
    dict(w=photo(147.5, "WELLCU", tol=2), d=photo(164.8, "WELLCU", "with the tongue", 2), h=est(1.6, "usual circuit board", 0.3)),
    dims=dict(
        teeth_ring_outer_dia=photo(130, "WELLCU", tol=2),
        teeth_ring_inner_dia=photo(108, "WELLCU", tol=2),
        screw_dia=photo(4.4, "WELLCU", tol=0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=BOARD, h=1.6),
            dict(rz=[[53.9, 1.6], [65, 1.6], [65, 1.72], [53.9, 1.72], [53.9, 1.6]], colour="#2f9c80"),
            dict(rz=[[0, 1.6], [16.4, 1.6], [16.4, 1.75], [0, 1.75]], colour="#0c8a68"),
        ]
        + [
            dict(cyl=[4.4, 1.6], at=[x, y, 1.6], bevel=0.4, colour="#cfcfd1", metal=True)
            for x, y in ((29.1, -63.6), (-64.5, -29.2), (63.4, 29.3), (-29.8, 63.6))
        ],
        c="photo",
        src="WELLCU",
        tol=2,
    ),
    look=dict(type="plate"),
    material="circuit board",
    colour="#62c4a4",
    finish="green lacquer",
    detail=[
        "Round board with four flats and a tongue toward the player; a ring of meander tracks and slanting stripes under the lacquer.",
        "Four cross-head screws.",
    ],
    refs=[("WELLCU", "whole board from above"), ("M11", "drawing with the platter off")],
    build=["Outline from the profile, four screws; stripes as a texture."],
)
P.part(
    "motor_hub",
    "Motor hub",
    "other",
    dict(dia=photo(22.0, "WELLCU", "white ring", 1), h=est(10.0, "up to the platter", 4)),
    dims=dict(brass_dia=photo(17.5, "WELLCU", tol=1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[22.0, 3], colour="#dcdcdc"),
            dict(cyl=[17.4, 6], colour="#c8a95a", metal=True),
            dict(cyl=[9.5, 10], colour="#c8a95a", metal=True),
        ],
        c="photo",
        src="WELLCU",
        tol=2,
    ),
    look=dict(type="other"),
    material="brass and plastic",
    colour="#c8a95a",
    finish="bright",
    refs=[("WELLCU", "white ring, brass and spindle"), ("PLATCU", "brass collar round the spindle")],
    build=["Three discs."],
    unknown=["heights"],
)
P.part(
    "dip_switch",
    "DIP switch, 8 positions",
    "switch",
    dict(w=photo(8.0, "WELLCU", tol=0.6), d=photo(22.2, "WELLCU", tol=0.8), h=est(3.0, "usual height above the floor", 1.5)),
    dims=dict(pitch=photo(2.54, "WELLCU", "eight levers over 17.8", 0.1), lever_w=photo(1.3, "WELLCU", tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[8.0, 22.2, 2.2])]
        + [
            dict(box=[1.9, 1.3, 0.7], at=[-0.6 if k != 2 else 0.6, f3(-8.89 + 2.54 * k), 2.2], colour="#e8e8e8") for k in range(8)
        ],
        c="photo",
        src="WELLCU",
        tol=0.8,
    ),
    look=dict(type="switch", style="dip"),
    material="plastic",
    colour="#101011",
    finish="black, white levers",
    printed=["8 BK2", "7 BK1", "6 TQ2", "5 TQ1", "4 78", "3 REV", "2 (none)", "1 LED", "ON"],
    motion=dict(kind="slide", axis="across itself", travel_mm=est(1.0, "usual DIP switch", 0.4), positions=["off", "on"]),
    refs=[("WELLCU", "switch and labels"), ("M20", "what each one does")],
    build=["Black block, eight white levers."],
)
P.part(
    "dip_label",
    "Label beside the DIP switch",
    "plate",
    dict(w=photo(6.5, "WELLCU", tol=0.5), d=photo(27.5, "WELLCU", tol=0.8), h=est(0.1, "printed film", 0.05)),
    look=dict(type="plate"),
    material="printed film",
    colour="#6c7084",
    finish="blue grey, white lettering",
    printed=["BK2", "BK1", "TQ2", "TQ1", "78", "REV", "-", "LED", "ON"],
    refs=[("WELLCU", "label"), ("M20", "the same names")],
    build=["Film."],
)
P.part(
    "brake_label",
    "Label for brake and torque",
    "plate",
    dict(w=photo(28.9, "WELLCU", tol=0.8), d=photo(35.5, "WELLCU", tol=0.8), h=est(0.1, "printed film", 0.05)),
    look=dict(type="plate"),
    material="printed film",
    colour="#6c7084",
    finish="blue grey, white lettering",
    printed=["BRAKE", "SLOW", "FAST", "BK2", "BK1", "TORQUE", "LOW", "HIGH", "TQ2", "TQ1"],
    refs=[("WELLCU", "label"), ("PLATCU", "seen through the finger hole of the platter")],
    build=["Film."],
)
P.part(
    "service_port",
    "USB type C, service only",
    "socket",
    dict(w=photo(8.9, "WELLCU", tol=0.4), hgt=photo(3.2, "WELLCU", tol=0.3), recess=est(0.6, "just inside the floor", 0.5)),
    look=dict(type="socket", style="usb_c"),
    material="metal shell",
    colour="#1b1b1c",
    finish="dark",
    standard="usb-c-receptacle",
    refs=[("WELLCU", "slot beside the raised words SERVICE ONLY"), ("M11", "place under the platter")],
    build=["Shared USB-C socket."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
app = lambda r, z: f3(r * (1 - z / CAM))
ROWS = [
    (app(154.819, 9.25), 171, 1.919, 1.5, 9.25),
    (app(157.357, 7.5), 176, 2.037, 1.5, 7.5),
    (app(160.393, 5.42), 182, 0.192, 2.6, 5.42),
    (app(163.389, 3.37), 188, 0.386, 1.4, 3.37),
]
LIP = [[0, 0], [164.0, 0], [166.4, 0.5], [166.45, 1.5], [165.4, 2.1], [164.7, 2.2]]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=top(332.9, "outer edge of the lip; published 332", 0.5),
        h=two(12.0, "from .3 below the top face to the shoulder", 0.5),
    ),
    dims=dict(
        published_dia=pub(332, "M24"),
        shoulder_dia=top(302.0, "outer edge of the bright shoulder", 0.4),
        shoulder_inner_dia=top(299.0, tol=0.5),
        dot_rows=4,
        dot_rise=est(0.4, "low studs with a shadow in the close-ups", 0.2),
        finger_hole_dia=photo(26.1, "PLATCU", tol=0.4),
        finger_hole_r=photo(112.1, "PLATCU", tol=0.5),
        centre_label_w=photo(85.2, "PLATCU", tol=0.5),
        centre_label_d=photo(36.3, "PLATCU", tol=0.5),
    ),
    profile=dict(
        kind="solids",
        base=".3 below the top face",
        solids=[
            dict(rz=LIP + [[151.4, 11.2], [151.0, 11.8], [149.5, 12.0], [146.5, 12.0], [144.4, 11.3], [0, 11.3]]),
            dict(rz=[[151.55, 10.9], [164.6, 2.15], [164.6, 2.45], [151.55, 11.2]], colour="#0e0e0f"),
            dict(rz=[[3.6, 11.3], [144.2, 11.3], [144.2, 11.42], [3.6, 11.42], [3.6, 11.3]], colour="#2b2b2c"),
        ]
        + [dict(cyl=[26.1, 30], at=[s * 112.1, 0, -5], cut=True) for s in (-1, 1)]
        + [dict(box=[85.2, 36.3, 0.1], r=2, at=[-1.3, 32.2, 11.42], colour="#8d90a0")],
        dots=[
            dict(r=r, z=f3(z + 0.3), count=n, first_deg=ph, dia=b, top_dia=f3(b * 0.8), rise=0.4, lean_deg=33.7)
            for r, n, ph, b, z in ROWS
        ],
        c="photo",
        src="TOP+HERO+HIGH+FRONT",
        tol=0.4,
    ),
    look=dict(type="turntable_platter", dot_color="#e0e0e2"),
    material="die-cast aluminium",
    colour="#c4c4c6",
    finish="bright turned lip and shoulder; the cone between them is black with raised bright dots; the top is satin black",
    detail=[
        "Four rows of dots from the spindle out: 171 small (+6.4 %), 176 small (+3.3 %), 182 big (0), 188 small (-3.3 %).",
        "Two finger holes to lift the platter and a label with the DIP switch note; the mats hide both.",
        "Underneath a magnet cover with three screws.",
        "first_deg counts from the rear edge, clockwise seen from above, in the straight-on top picture.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("TOP", "717 dots counted from above"),
        ("HIGH", "dots, lip and shoulder, camera solved on them"),
        ("PLATCU", "without mats: finger holes and label"),
        ("M11", "underside"),
        ("M24", "332 mm, 1.8 kg with both mats"),
    ],
    build=[
        "Revolve the profile.",
        "Black cone between lip and shoulder.",
        "Add the 717 studs from dots.",
        "Cut the two finger holes.",
    ],
    unknown=["exact underside"],
)
P.part(
    "slip_sheet",
    "Slip sheet",
    "other",
    dict(dia=est(290.0, "it is hidden under the mat", 6), h=est(0.2, "thin sheet", 0.15)),
    look=dict(type="platter"),
    material="plastic film (est)",
    colour="#d8d8d6",
    finish="satin",
    refs=[("M7", "in the list of parts"), ("M24", "platter weight with slip mat and slip sheet")],
    build=["Thin disc under the mat."],
    unknown=["size", "colour"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(
        dia=two(295.5, "edge between the bright shoulder and the mat", 1), h=two(1.9, "from 11.8 to 13.7 above the top face", 0.4)
    ),
    dims=dict(
        ring_outer_dia=top(286.3, "grey printed ring", 0.5),
        ring_inner_dia=top(282.3, "grey printed ring", 0.5),
        hole_dia=est(7.4, "spindle and a little play", 0.4),
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#1b1b1c",
    finish="woven black felt",
    detail=["New pattern of the MKX: one thin grey ring, the maker name in light grey and mirrored below in dark grey."],
    refs=[("TOP", "mat with its ring"), ("FRONT", "thickness"), ("M7", "in the list of parts"), ("TTL", "exclusive mat")],
    build=["Flat disc, one printed ring; the maker logo stays blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=m8(7.1, tol=0.3), h=two(10.8, "from 13.7 to 24.5 above the top face; 25.0 in the rear view", 0.5)),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.55, 0], [3.55, 7.6], [2.4, 9.6], [1.2, 10.6], [0, 10.8]],
        c="drw",
        src="M8",
        tol=0.4,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#cfcfd1",
    finish="polished",
    refs=[("M8", "outline above the platter"), ("PLATCU", "dome from above"), ("HIGH", "above the mat")],
    build=["Revolve the profile."],
)

# ---- power, start, speed -------------------------------------------------------------------------------------------------
sect = lambda r0, r1, a0, a1, n=12: disc(0, 0, r1, n, a0, a1) + disc(0, 0, r0, n, a0, a1)[::-1]
RIBS = [
    [
        f3((12.95 if i % 2 else 12.0) * math.sin(math.radians(3 * i))),
        f3(-(12.95 if i % 2 else 12.0) * math.cos(math.radians(3 * i))),
    ]
    for i in range(120)
]
P.part(
    "power_knob",
    "ON/OFF knob",
    "knob",
    dict(
        dia=m8(28.1, "27.9 in the front picture", 0.3),
        h=m8(18.6, "top at 105.1 in the rear view (18.8), 18.2 to 18.6 in the pictures", 0.4),
    ),
    dims=dict(
        edge_h=m8(17.2, "upper edge of the side"),
        face_dia=top(19.2, "spun flat disc", 0.4),
        rib_count=photo(60, "TOP", "rib spacing 1.35 on a radius of 12.5", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [14.05, 0], [13.75, 16.6], [13.5, 17.2], [13.0, 17.2], [12.9, 16.9], [0, 16.9]]),
            dict(xy=RIBS, h=1.0, at=[0, 0, 16.9]),
            dict(rz=[[0, 17.8], [10.6, 17.8], [9.6, 18.45], [0, 18.6]], colour="#333335", metal=True),
        ],
        c="photo",
        src="TOP+HERO+M8",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="metal or metallised plastic",
    colour="#1c1c1e",
    finish="satin black side, thin bright edge, ring of ribs, spun top with light printing",
    printed=["OFF", "ON", "arc with two arrow heads"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc between OFF and ON", 20)),
    refs=[("TOP", "printing, ribs, spun disc"), ("HERO", "side and thin edge"), ("HIGH", "from the front"), ("M8", "outline")],
    build=["Revolve the profile, 60 ribs in the ring between side and disc.", "Printing lies on the disc, level 18.6."],
)
P.part(
    "strobe_window",
    "Strobe light",
    "lamp",
    dict(
        w=two(8.0, "its curved face seen from above", 1),
        d=two(14.0, "from 46 to 100 degrees", 1.5),
        h=two(9.9, "top edge of the window", 0.6),
    ),
    dims=dict(
        window_z0=two(3.2, tol=0.5),
        window_z1=two(9.9, tol=0.5),
        from_deg=two(46, "from the rear edge, clockwise", 3),
        to_deg=top(101, "red arc in the top picture", 3),
        face_r=top(15.6, tol=0.4),
        base_r=top(16.7, "dark foot under the lamp", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(xy=sect(13.6, 16.7, 32, 118), h=3.2, colour="#141415"),
            dict(xy=sect(13.6, 15.6, 46, 101), h=6.7, at=[0, 0, 3.2], colour="#ff4a3a", glow=1.0),
        ],
        c="photo",
        src="HERO+TOP",
        tol=0.6,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#ff3a2c", where="the window glows toward the platter and lights the dots; blue with the LED DIP switch"),
    material="clear red plastic",
    colour="#e8332a",
    finish="gloss, glowing",
    refs=[
        ("HERO", "glowing window in the side of the knob"),
        ("HIGH", "its left edge"),
        ("TOP", "red arc from above"),
        ("FRONT", "red strip beside the knob"),
    ],
    build=["Dark foot, curved window on it; red light on the plate and the dots."],
    unknown=["how far it goes in behind the knob"],
)
P.part(
    "start_frame",
    "Frame of START-STOP",
    "bezel",
    dict(w=top(42.9), d=top(34.2), h=est(4.0, "let into the top plate", 1.5)),
    dims=dict(opening_w=top(43.0), opening_d=top(34.3), inner_w=top(40.0), inner_d=top(31.4), rim_above_face=two(0.8, tol=0.4)),
    profile=dict(
        kind="solids",
        base="3.2 below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 3.7], [0.4, 4.0]], w=42.9, d=34.2, r=1.6),
            dict(box=[40.0, 31.4, 5], r=0.8, at=[0, 0, 0.8], cut=True),
        ],
        c="photo",
        src="TOP+HERO",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0f0f10",
    finish="gloss black with a bright inner line",
    refs=[("TOP", "outline"), ("HERO", "low frame round the key"), ("PLATCU", "the same close up")],
    build=["Low frame let into the plate."],
    unknown=["depth"],
)
P.part(
    "start_key",
    "START-STOP key",
    "button",
    dict(w=top(39.4), d=top(30.8), h=two(2.9, "top face; 2.8 in the front picture", 0.3)),
    dims=dict(opening_w=top(40.0), opening_d=top(31.4)),
    profile=dict(
        kind="solids",
        base="top face; its side goes on 2 below it",
        solids=[dict(inset=[[0, -2], [0, 2.4], [0.5, 2.9]], w=39.4, d=30.8, r=0.8)],
        c="photo",
        src="HERO+FRONT",
        tol=0.4,
    ),
    look=dict(type="button"),
    material="plastic",
    colour="#262627",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(1.5, "usual key", 0.8)),
    printed=["START - STOP"],
    refs=[("TOP", "outline and lettering"), ("HERO", "edge height"), ("FRONT", "height above the plate")],
    build=["Flat key with a small bevel."],
)
P.part(
    "speed_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=top(50.2), d=top(8.7), h=est(3.0, "let into the top plate", 1.2)),
    dims=dict(opening_w=top(50.3), opening_d=top(8.8)),
    profile=dict(
        kind="solids",
        base="2.6 below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 2.8], [0.3, 3.0]], w=50.2, d=8.7, r=1.0),
            dict(box=[22.7, 6.6, 5], r=0.5, at=[-12.95, 0.3, 0.6], cut=True),
            dict(box=[22.7, 6.6, 5], r=0.5, at=[12.25, 0.3, 0.6], cut=True),
        ],
        c="photo",
        src="TOP+HERO",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0f0f10",
    finish="gloss black",
    refs=[("TOP", "outline with a bar between the keys"), ("HERO", "rim"), ("PLATCU", "close up")],
    build=["Low frame with two openings."],
    unknown=["depth"],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=top(21.5), d=top(5.5, "printed top; the key itself about 6", 0.5), h=two(1.9, tol=0.3)),
    dims=dict(
        window_w=top(6.1),
        window_d=top(1.6),
        window_x=top(5.95, "middle of the window from the middle of the key", 0.3),
        opening_w=top(22.7),
        opening_d=top(6.6),
    ),
    profile=dict(
        kind="solids",
        base="top face; its side goes on 1.5 below it",
        solids=[
            dict(inset=[[0, -1.5], [0, 1.5], [0.4, 1.9]], w=21.5, d=5.9, r=0.4),
            dict(box=[6.1, 1.6, 0.1], at=[5.95, -0.1, 1.85], colour="#6b2a2c"),
        ],
        c="photo",
        src="TOP+HERO",
        tol=0.4,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#2a2a2b",
    finish="satin black, small window",
    light=dict(colour="#ff2a2a", where="small window at the right end of the key that is on; dark when off"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.4)),
    refs=[("TOP", "lettering and window"), ("HERO", "bevel, lit window of 33"), ("HIGH", "both keys")],
    build=["Bevelled bar with a window 6.1 x 1.6."],
)

# ---- light, stand, adaptor -----------------------------------------------------------------------------------------------
P.part(
    "light_collar",
    "Collar of the stylus light",
    "ring",
    dict(dia=top(13.0), h=est(1.0, "dished black ring", 0.5)),
    dims=dict(inner_dia=top(11.5, tol=0.4), opening_dia=top(13.0)),
    profile=dict(
        kind="revolve",
        base=".8 below the top face",
        rz=[[5.75, 0], [6.5, 0], [6.5, 1.0], [6.2, 0.9], [5.75, 0.2], [5.75, 0]],
        c="est",
        src="HERO",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("HERO", "dark ring at the foot of the post"), ("TOP", "ring from above")],
    build=["Small ring in the plate."],
    unknown=["depth"],
)
P.part(
    "stylus_light",
    "Stylus light",
    "lamp",
    dict(dia=m8(11.3), h=two(26.6, "raised; from its length in both angled pictures", 1.2)),
    dims=dict(
        down_h=m8(19.8, "top at 106.1 in the rear view", 0.5),
        window_w=photo(4.0, "LIGHTCU", "white lamp window near the top", 0.8),
        window_h=photo(5.5, "LIGHTCU", tol=1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[0, 0], [5.65, 0], [5.65, 26.1], [5.3, 26.5], [0, 26.45]]),
            dict(rz=[[0, 26.4], [5.3, 26.5], [0, 26.6]], colour="#8f8f92", metal=True),
            dict(cyl=[4.0, 0.8], at=[0, -5.1, 21.0], axis=[0, -1, 0], colour="#f4f6ff", glow=1.0),
        ],
        c="photo",
        src="HERO+HIGH",
        tol=1,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#f4f6ff", where="white lamp in the side of the post toward the needle"),
    material="metal",
    colour="#232325",
    finish="satin black, spun bright top",
    motion=dict(kind="pop up", axis="z", travel_mm=est(20.0, "it goes down until the top is near the plate", 7)),
    detail=[
        "Shown raised, as in every maker picture.",
        "The maker retouched it in both angled pictures: its foot lies 3 mm off there, so its place is read from the top picture.",
    ],
    refs=[
        ("HERO", "whole post"),
        ("HIGH", "the same from the front"),
        ("LIGHTCU", "lamp window, lit"),
        ("M8", "diameter and lower position"),
        ("TOP", "place"),
    ],
    build=["Revolve the profile, small lamp window near the top."],
)
P.part(
    "headshell_stand",
    "Stand for a spare headshell",
    "other",
    dict(dia=top(13.8), h=est(1.6, "dished ring in the plate", 0.7)),
    dims=dict(
        hole_dia=top(9.3), notch_w=top(2.0, tol=0.4), opening_dia=top(13.8), depth=est(18.0, "a headshell plug goes in", 6)
    ),
    profile=dict(
        kind="solids",
        base="1.4 below the top face",
        solids=[
            dict(rz=[[4.65, 0], [6.9, 0], [6.9, 1.4], [6.6, 1.6], [6.0, 1.3], [4.65, 0.3], [4.65, 0]]),
            dict(box=[2.0, 12.4, 4], at=[0, 0, -1], cut=True),
            dict(rz=[[0, -1], [4.8, -1], [4.8, -0.9], [0, -0.9]], colour="#050505"),
        ],
        c="photo",
        src="TOP",
        tol=0.5,
    ),
    look=dict(type="headshell_stand"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[
        ("TOP", "ring, hole and two notches"),
        ("HIGH", "from the front"),
        ("HERO", "at an angle"),
        ("M8", "named in the list"),
    ],
    build=["Dished ring, a hole with a notch at the front and rear for the pin of the shell."],
    unknown=["depth"],
)
P.part(
    "ep_seat",
    "Seat of the EP adaptor",
    "ring",
    dict(dia=top(40.8), h=est(5.0, "as deep as the adaptor", 2)),
    dims=dict(opening_dia=top(40.8)),
    profile=dict(
        kind="revolve",
        base="5.0 below the top face",
        rz=[[0, 0], [20.4, 0], [20.4, 5.0], [19.3, 4.2], [19.2, 0.4], [0, 0.4]],
        c="est",
        src="TOP",
        tol=1.5,
    ),
    look=dict(type="ring"),
    material="part of the top plate",
    colour="#111112",
    finish="satin",
    refs=[("TOP", "dark ring round the disc"), ("HERO", "the same at an angle")],
    build=["Shallow round pocket."],
    unknown=["depth"],
)
P.part(
    "ep_adaptor",
    "EP record adaptor",
    "other",
    dict(dia=top(37.7), h=est(5.2, "usual height of a turned adaptor", 1.5)),
    dims=dict(hole_dia=top(8.2), top_above_face=two(0.2, "its hole comes out .2 above the top face", 0.3)),
    profile=dict(
        kind="revolve",
        base="5.0 below the top face",
        rz=[[4.1, 0], [18.85, 0], [18.85, 4.8], [18.45, 5.2], [4.5, 5.2], [4.1, 4.8], [4.1, 0]],
        c="photo",
        src="TOP+HERO",
        tol=0.4,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#2e2e30",
    finish="spun, black anodised",
    refs=[("TOP", "spun disc in its seat"), ("HERO", "the same"), ("M7", "in the list of parts")],
    build=["Turned disc with a hole; lies loose in its seat."],
    unknown=["its full height"],
)

# ---- pitch ---------------------------------------------------------------------------------------------------------------
P.part(
    "range_panel",
    "Range panel",
    "plate",
    dict(w=top(41.6), d=top(24.7), h=est(1.5, "sheet let into the plate", 0.6)),
    dims=dict(opening_w=top(41.7), opening_d=top(24.8), sunk=two(0.3, "fine edge round it", 0.3), corner_r=top(1.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 1.5]], w=41.6, d=24.7, r=1.0),
            dict(box=[15.4, 6.8, 5], r=0.6, at=[-9.4, 5.75, -1], cut=True),
            dict(box=[15.4, 6.8, 5], r=0.6, at=[9.5, 5.75, -1], cut=True),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    light=dict(colour="#ff3040", where="the figure of the range that is on lights red, the others white"),
    detail=["New on the MKX. The figures 4, 8, 16 and 50 are lamps under the sheet."],
    refs=[
        ("TOP", "panel with 16 lit"),
        ("HIGH", "the same from the front"),
        ("WELLCU", "the same panel in the close-up from above"),
        ("M21", "how the range is set"),
    ],
    build=["Sheet with two key openings."],
)
P.part(
    "range_key",
    "Range key",
    "button",
    dict(w=top(14.4), d=top(5.8), h=two(1.6, "top of the key", 0.5)),
    dims=dict(opening_w=top(15.4), opening_d=top(6.8)),
    profile=dict(
        kind="solids",
        base="top face; its side goes on 1.5 below it",
        solids=[dict(inset=[[0, -1.5], [0, 1.2], [0.4, 1.6]], w=14.4, d=5.8, r=0.4)],
        c="photo",
        src="TOP+HIGH",
        tol=0.5,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#2a2a2b",
    finish="satin dark grey, white arrow",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.4)),
    refs=[("TOP", "outline and arrow"), ("HIGH", "front side of the key"), ("M21", "< and > keys")],
    build=["Bevelled bar."],
)
P.part(
    "pitch_plate",
    "Pitch slider, sunk plate",
    "plate",
    dict(w=top(19.6), d=top(121.8), h=est(1.0, "usual sheet", 0.4)),
    dims=dict(
        opening_w=top(19.8),
        opening_d=top(122.0),
        floor_below_face=two(1.6, "shaded edge at the rear", 0.6),
        slot_w=top(5.5),
        slot_len=top(110.7),
        corner_r=top(1.5, tol=0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-9.8, -60.9], [9.8, -60.9], [9.8, 60.9], [-9.8, 60.9]],
                holes=[
                    [
                        [-2.8, -53.3],
                        [-2.0, -55.2],
                        [-0.2, -56.05],
                        [1.8, -55.2],
                        [2.7, -53.3],
                        [2.7, 52],
                        [1.8, 53.9],
                        [-0.2, 54.65],
                        [-2.0, 53.9],
                        [-2.8, 52],
                    ]
                ],
                h=1.0,
            ),
            dict(box=[8, 114, 0.3], at=[0, 0, -4.0], colour="#060606"),
        ],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#1d1d1e",
    finish="fine grain, black",
    refs=[("TOP", "plate and slot"), ("HERO", "sunk plate with its slot"), ("WELLCU", "close up")],
    build=["Sheet with a round-ended slot, sunk 1.6 mm."],
    unknown=["depth"],
)
NAR = [
    [-10, -1.4],
    [-10, 0.6],
    [-9.4, 0.9],
    [-8.0, 1.2],
    [-6.6, 2.0],
    [-5.3, 3.4],
    [-4.5, 5.0],
    [-4.0, 6.0],
    [-3.6, 6.3],
    [3.6, 6.3],
    [4.0, 6.0],
    [4.5, 5.0],
    [5.3, 3.4],
    [6.6, 2.0],
    [8.0, 1.2],
    [9.4, 0.9],
    [10, 0.6],
    [10, -1.4],
]
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=top(15.9),
            d=top(20.0),
            h=two(6.3, "ridge above the top face; 6.3 in the front picture", 0.5),
            color="#1b1b1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(
        ridge_d=top(7.6, "raised bar in the middle", 0.6),
        line_d=top(1.0, tol=0.2),
        base_below_face=est(1.4, "its foot runs in the sunk plate", 0.5),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-7.95, -1.4], [7.95, -1.4], [7.95, 6.3], [-7.95, 6.3]],
        narrow=NAR,
        c="photo",
        src="TOP+HERO+FRONT",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=top(100.1, "printed scale from - to +", 0.3)),
    refs=[("TOP", "plan and white line"), ("HERO", "hollow flanks and ridge"), ("FRONT", "height"), ("WELLCU", "close up")],
    build=["Side outline pulled 15.9 mm wide, white line over the ridge."],
)
P.part(
    "reset_ring",
    "Ring of the RESET key",
    "ring",
    dict(dia=top(16.4), h=est(1.4, "dished ring in the plate", 0.6)),
    dims=dict(inner_dia=top(14.7), opening_dia=top(16.4)),
    profile=dict(
        kind="revolve",
        base="1.4 below the top face",
        rz=[[7.35, 0], [8.2, 0], [8.2, 1.4], [7.9, 1.4], [7.35, 0.6], [7.35, 0]],
        c="est",
        src="TOP",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black with a bright inner line",
    refs=[("TOP", "two circles"), ("HERO", "dark ring")],
    build=["Thin dished ring."],
    unknown=["depth"],
)
P.part(
    "reset_key",
    "RESET key",
    "button",
    dict(dia=top(14.5), h=two(1.6, "spun top above the plate", 0.6)),
    dims=dict(opening_dia=top(14.7)),
    profile=dict(
        kind="revolve",
        base="top face; its side goes on 1.4 below it",
        rz=[[0, -1.4], [7.25, -1.4], [7.25, 1.2], [6.8, 1.6], [0, 1.6]],
        c="photo",
        src="HERO+HIGH",
        tol=0.6,
    ),
    look=dict(type="button", style="metal_top round"),
    material="metal cap",
    colour="#303032",
    finish="spun black metal",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual key", 0.6)),
    detail=["Works without a click, new on the MKX."],
    refs=[("TOP", "spun top"), ("HERO", "edge"), ("NEWS", "quieter reset switch")],
    build=["Revolve the profile, spun highlights."],
)
P.part(
    "reset_led",
    "RESET light",
    "led",
    dict(w=top(5.2), d=top(1.7), h=est(0.1, "flush lens", 0.1)),
    look=dict(type="led", style="bar"),
    light=dict(colour="#ff2a38", where="lights at pitch 0"),
    material="plastic",
    colour="#ff2a38",
    finish="red, glowing; dark when off",
    refs=[("TOP", "red bar at the middle of the scale"), ("HIGH", "the same from the front"), ("M21", "what it shows")],
    build=["Flush bar."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
# heights: the rear view (M8) draws the arm with the height ring about 2 mm up; every picture shows it at 0. Heights here = pictures.
LOW = "rear view less 2.0: the pictures show the arm height at 0, the drawing about 2 mm up"
low = lambda z, tol=0.5: m8(f3(z - 2.0), LOW, tol)
YAW, TILT = 5.3, 1.03  # degrees: the arm body lies turned toward the platter and falls a little toward the headshell
V = (-math.sin(math.radians(YAW)), math.cos(math.radians(YAW)), -math.tan(math.radians(TILT)))
BACK = [-q for q in V]
AZ = 31.9  # arm axis above the top face at the pivot
G0 = 37.0
U = (math.cos(math.radians(G0)), math.sin(math.radians(G0)), 0)  # bracket and gimbal


def on_arm(s, z=None):
    return float(PX) + s * V[0], float(PY) + s * V[1], AZ + s * V[2] if z is None else z


SA = 33.0
SV_ = (-math.sin(math.radians(SA)), math.cos(math.radians(SA)))
SU = (math.cos(math.radians(SA)), math.sin(math.radians(SA)))
S0 = (362.2, 273.8)
SZ = 28.2  # middle of the mounting end of the headshell; axis of plug and nut there
hs = lambda u, v: (S0[0] + u * SU[0] + v * SV_[0], S0[1] + u * SU[1] + v * SV_[1])
WR, WC = 61.4, (float(CX) - float(RX), float(CY) - float(RY))
GAPCUT = dict(cyl=[338.7, 40], at=[f3(WC[0]), f3(WC[1]), -20], cut=True)
pocket = (
    disc(0, 0, 57.0, 60, -52, 204)
    + [
        [
            f3(49 * math.sin(math.radians(204)) + 8 * math.sin(math.radians(204 + a))),
            f3(-49 * math.cos(math.radians(204)) - 8 * math.cos(math.radians(204 + a))),
        ]
        for a in range(20, 180, 20)
    ]
    + disc(0, 0, 41.2, 60, -52, 204)[::-1]
    + [
        [
            f3(49 * math.sin(math.radians(-52)) + 8 * math.sin(math.radians(-52 + a))),
            f3(-49 * math.cos(math.radians(-52)) - 8 * math.cos(math.radians(-52 + a))),
        ]
        for a in range(200, 360, 20)
    ]
)
P.part(
    "arm_well",
    "Plate under the tonearm",
    "plate",
    dict(dia=top(122.8, "outer edge of the dark groove"), h=est(9.5, "as thick as the top plate", 2)),
    dims=dict(
        groove_w=top(1.6, "dark groove"),
        opening_dia=top(122.9),
        pocket_outer_dia=top(114.0),
        pocket_from_deg=top(-60, "from the rear edge, clockwise", 4),
        pocket_to_deg=top(212, tol=4),
        pocket_depth=est(6.0, "dished pocket round the height ring", 2),
    ),
    profile=dict(
        kind="solids",
        base="9.5 below the top face",
        solids=[
            dict(rz=[[0, 0], [61.4, 0], [61.4, 8.6], [59.9, 8.6], [59.7, 9.3], [59.2, 9.5], [0, 9.5]]),
            dict(xy=pocket, h=8, at=[0, 0, 3.5], cut=True),
            dict(rz=[[0, 0], [41.3, 0], [41.3, 12], [0, 12]], at=[0, 0, 3.4], cut=True),
            GAPCUT,
        ],
        c="photo",
        src="TOP+HIGH",
        tol=1,
    ),
    look=dict(type="plate"),
    material="die-cast aluminium",
    colour="#1f1f20",
    finish="fine black grain",
    detail=[
        "Round plate level with the top, a dark groove round it; the gap of the platter cuts its left front side.",
        "A deep dished pocket runs round the height ring from the rear left over the right side to the front left, with round ends; the rest stays level.",
    ],
    refs=[("TOP", "groove, pocket and its round ends"), ("HIGH", "dished pocket"), ("HERO", "groove and rim at the front")],
    build=["Disc, cut the pocket, dish its walls.", "Cut it round the platter."],
    unknown=["depth of the pocket"],
)
KR = [
    [
        f3((40.9 if i % 2 else 40.25) * math.sin(math.radians(1.25 * i))),
        f3(-(40.9 if i % 2 else 40.25) * math.cos(math.radians(1.25 * i))),
    ]
    for i in range(288)
]
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=m8(81.8, "x 336.3 to 418.1"), h=est(11.6, "from the floor of the pocket to 6.1 above the top face", 2)),
    dims=dict(
        top_above_face=m8(6.1, "z 92.4", 0.3),
        knurl_teeth=photo(144, "HERO", "four rows of points, spacing about 1.8", 12),
        scale_inner_dia=top(71.0, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="5.5 below the top face",
        solids=[dict(xy=KR, h=2.5, at=[0, 0, f3(0.4 + 2.55 * k)]) for k in range(4)]
        + [dict(rz=[[0, 0], [40.3, 0], [40.3, 10.7], [39.9, 11.3], [39.3, 11.6], [0, 11.6]])],
        c="drw",
        src="M8+HERO",
        tol=0.6,
    ),
    look=dict(type="arm_height_ring", style="knurled"),
    material="metal (est)",
    colour="#1a1a1b",
    finish="satin black, fine diamond knurl with bright points; light printing on its flat top",
    motion=dict(kind="rotate", axis="z", range_deg=top(98, "16.35 degrees for each millimetre", 2), lifts_arm_mm=pub(6, "M24")),
    printed=["0 1 2 3 4 5 6mm", "a square at every full millimetre, a short line half way"],
    refs=[
        ("M8", "diameter and top"),
        ("TOP", "scale"),
        ("HERO", "four rows of knurl points"),
        ("REARCU", "knurl from behind"),
        ("M16", "how it is set"),
    ],
    build=["Stack of knurled bands, smooth chamfer, flat top with the scale."],
    unknown=["how deep it goes"],
)
P.part(
    "arm_base",
    "Arm base disc",
    "other",
    dict(dia=m8(71.2, "x 341.3 to 412.5"), h=low(9.6)),
    dims=dict(slot_x=top(399.0, tol=0.5), slot_y0=top(107.0, tol=0.6), slot_y1=top(119.0, tol=1)),
    profile=dict(
        kind="solids",
        base="top of the height ring",
        solids=[
            dict(rz=[[0, -1], [35.4, -1], [35.6, 0.2], [35.6, 0.9], [35.0, 1.5], [0, 1.5]]),
            dict(box=[0.7, 4.2, 0.12], at=[f3(35.6 * 0.81 * -0.72), f3(35.6 * 0.81 * 0.98), 1.5], turn=36, colour="#dcdcdc"),
        ],
        c="drw",
        src="M8",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="metal or plastic (est)",
    colour="#1b1b1c",
    finish="satin black",
    detail=["One white index line at the front left reads the height scale."],
    refs=[("M8", "outline"), ("HIGH", "disc with the white index line"), ("TOP", "from above")],
    build=["Flat disc, index line."],
)
P.part(
    "turret",
    "Arm bearing block",
    "other",
    dict(dia=top(31.0, "outer round step", 1), h=low(17.5, 0.6)),
    dims=dict(inner_step_dia=top(26.0, tol=1), block_x0=m8(369.7), block_x1=m8(392.6)),
    profile=dict(
        kind="solids",
        base="top of the arm base disc",
        solids=[
            dict(rz=[[0, 0], [15.5, 0], [15.5, 6.4], [13.2, 6.4], [13.0, 7.4], [0, 7.4]]),
            dict(rz=[[0, 0], [11.4, 0], [11.4, 9.6], [0, 9.6]]),
        ],
        c="drw",
        src="M8+TOP",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="metal (est)",
    colour="#161617",
    finish="satin black",
    refs=[("M8", "block under the gimbal"), ("TOP", "round steps beside the arm")],
    build=["Two round steps."],
)
P.part(
    "antiskate_housing",
    "Anti-skating housing",
    "other",
    dict(w=m8(44.4, "x 383.7 to 428.1"), d=top(20.4, tol=0.6), h=low(15.2, 0.5)),
    dims=dict(end_dia=m8(22.4, tol=0.6), mark_size=top(3.2, "raised triangle that points at the dial", 0.4)),
    profile=dict(
        kind="solids",
        base="top of the arm base disc; the point is the middle of the dial",
        solids=[
            dict(xy=[[-33, -10.2], [0, -11.2]] + disc(0, 0, 11.2, 16, 0, 180)[1:-1] + [[0, 11.2], [-33, 10.2]], h=5.7),
            dict(xy=[[-33, -10.2], [-7.5, -10.2], [-7.5, 10.2], [-33, 10.2]], h=6.5),
            dict(xy=[[-14.6, -1.6], [-11.6, 0], [-14.6, 1.6]], h=0.6, at=[0, 0, 6.5]),
            dict(cyl=[20.6, 7.2], at=[0, 0, -7.0]),
            dict(cyl=[6.4, 5.0], at=[0, 10.4, -7], cut=True),
        ],
        c="drw",
        src="M8+TOP",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="metal or plastic (est)",
    colour="#1b1b1c",
    finish="satin black",
    refs=[
        ("M8", "outline and heights"),
        ("TOP", "arm with the round end and its triangle"),
        ("HERO", "round end with the dial on it"),
    ],
    build=["Bar with a round end, a round foot below it, raised triangle."],
)
DK = [
    [
        f3((11.3 if i % 2 else 10.8) * math.sin(math.radians(3 * i))),
        f3(-(11.3 if i % 2 else 10.8) * math.cos(math.radians(3 * i))),
    ]
    for i in range(120)
]
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=m8(22.6, "x 405.5 to 428.1"), h=m8(5.0, "z 101.5 to 106.5")),
    dims=dict(top_dia=top(21.4, tol=0.5), teeth=photo(60, "HERO", tol=8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=DK, h=1.9, at=[0, 0, 0.3]),
            dict(xy=DK, h=1.9, at=[0, 0, 2.4]),
            dict(rz=[[0, 0], [10.9, 0], [10.9, 4.5], [10.6, 5.0], [0, 5.0]]),
        ],
        c="drw",
        src="M8+HERO",
        tol=0.4,
    ),
    look=dict(type="tonearm_dial"),
    material="metal",
    colour="#1d1d1e",
    finish="knurled side, spun black top, light printing",
    printed=["ANTI-SKATING", "0 1 2 3", "dot at 0; from 1 to 3 a long mark at every half, short marks every tenth"],
    motion=dict(kind="rotate", axis="z", range_deg=top(197, "from 0 to 3 on its scale", 6)),
    refs=[("TOP", "scale"), ("HERO", "knurled side"), ("HIGH", "scale and side"), ("M8", "outline")],
    build=["Knurled disc with a flat spun top."],
)
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=m8(11.5, "x 391.2 to 402.7", 0.4), h=m8(3.5, "z 96.7 to 100.2")),
    dims=dict(lever_len=top(12.5, "from its middle to the end of the lever", 0.8), lever_w=top(4.6, tol=0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.5, 3.5], bevel=0.3),
            dict(pts=[[0, 0.2], [12.4, 0.2], [12.4, 1.2], [10.6, 2.8], [0, 2.8]], d=4.6, turn=-42),
        ],
        c="drw",
        src="M8+TOP",
        tol=0.6,
    ),
    look=dict(type="tonearm_lock"),
    material="metal cap on a lever",
    colour="#19191a",
    finish="spun black top, light printing",
    printed=["LOCK", "curved arrow"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "locked and open", 30), positions=["LOCK", "open"]),
    refs=[("TOP", "spun knob with its lever"), ("M8", "height and lever"), ("M16", "locks the arm height")],
    build=["Round knob, flat lever to the rear right."],
)
BR = [
    [-35.0, 0],
    [-30.6, 40.8],
    [-29.4, 42.6],
    [-27.0, 43.0],
    [0, 44.2],
    [0, 37.2],
    [-22.8, 35.2],
    [-24.4, 33.6],
    [-26.0, 1.6],
    [-24.4, 0.2],
    [8.0, 0.2],
    [8.0, -0.4],
    [-35, -0.4],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=two(41.0, "outer foot of the leg to the round end over the pivot"),
        d=top(11.5, "width of the bar", 0.4),
        h=two(44.6, "from 7.6 to 51.8 above the top face", 0.8),
    ),
    dims=dict(
        top_bar_h=two(7.0, tol=0.8),
        leg_w=two(6.0, tol=0.8),
        end_radius=top(5.75, tol=0.3),
        lean_of_leg=m8(4.4, "x 348.5 to 344.9 over 40, turned by 37 degrees", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="7.6 above the top face; pulled along the bar",
        solids=[
            dict(pts=BR, d=11.5, round=0.7),
            dict(cyl=[11.5, 7.0], at=[0, 0, 37.2], round=0.7),
            dict(pts=[[-34.8, 0], [-34.0, 7], [-24.5, 7], [-24.5, 0]], d=15.0, round=0.5),
        ],
        c="photo",
        src="HERO+HIGH+M8",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#1c1c1e",
    finish="fine black grain, satin",
    detail=[
        "A yoke: a broad leg at the left rear that leans in, a bar over the top that ends in a half circle right over the pivot.",
        "The bar falls 1.2 mm toward the leg.",
    ],
    refs=[
        ("HERO", "from the right front"),
        ("HIGH", "from the front"),
        ("TOP", "plan, turned 37 degrees"),
        ("M8", "outline from behind"),
    ],
    build=["Pull the outline 11.5 deep, round all edges, half circle at the end."],
)
FR = [
    [-24.0, 21.5],
    [-24.0, 40.4],
    [-22.8, 42.4],
    [-20.5, 43.2],
    [-6, 45.4],
    [6, 45.4],
    [19.0, 43.0],
    [21.4, 41.8],
    [22.3, 40.0],
    [22.3, 22.0],
    [21.4, 20.2],
    [19.0, 19.2],
    [6, 17.9],
    [-6, 17.9],
    [-20.5, 19.2],
    [-22.8, 19.8],
]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=two(46.3, "from 24.0 left to 22.3 right of the pivot"), d=two(11.0, "side face with the screw", 1), h=low(47.5, 0.8)),
    dims=dict(
        bar_left=two(5.8, tol=0.6),
        bar_right=two(5.2, tol=0.6),
        window_top=two(38.3, "above the top face", 0.6),
        bearing_tube_dia=two(9.0, "chrome tube in the window", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="17.9 above the top face",
        solids=[
            dict(pts=[[a, f3(b - 17.9)] for a, b in FR], d=11.0, round=0.8),
            dict(
                pts=[
                    [-18.2, 7.6],
                    [-18.2, 19.4],
                    [-17.2, 20.4],
                    [16.1, 21.0],
                    [17.1, 20.0],
                    [17.1, 7.6],
                    [16.1, 6.6],
                    [-17.2, 6.6],
                ],
                d=30,
                cut=True,
            ),
            dict(cyl=[9.0, 14.0], at=[-16.5, 0, 14.0], axis=[1, 0, 0], colour="#c9c9cc", metal=True),
            dict(cyl=[7.6, 2.4], at=[-18.4, 0, 14.0], axis=[1, 0, 0], colour="#d8d8da", metal=True),
            dict(cyl=[9.0, 10.0], at=[5.0, 0, 14.0], axis=[1, 0, 0], colour="#3a3a3c", metal=True),
            dict(cyl=[6.4, 3.4], at=[15.0, 0, 14.0], axis=[1, 0, 0], colour="#c9c9cc", metal=True),
        ],
        c="photo",
        src="HERO+HIGH+M8",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#1b1b1d",
    finish="fine black grain; bright bearing tube across",
    detail=[
        "A closed frame, highest in the middle, that hangs under the bracket on the pivot screw and turns with the arm.",
        "A bright tube with a stepped end carries the arm body in the window.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(65, "from the rest to the end of a record", 10)),
    refs=[("HIGH", "window with the bright tube"), ("HERO", "frame and side screw"), ("M8", "outline from behind")],
    build=["Frame outline 11 deep with its window, round edges.", "Bright tube across the window."],
)
P.part(
    "pivot_screw",
    "Pivot screw with lock ring",
    "screw",
    dict(dia=top(6.7), h=est(0.8, "stands a little out of the bracket", 0.3)),
    dims=dict(inner_dia=top(4.1, tol=0.3), slot_w=top(0.5, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[6.7, 0.6], bevel=0.2),
            dict(cyl=[4.1, 0.8], bevel=0.1),
            dict(box=[8, 0.5, 1], at=[0, 0, 0.5], cut=True),
        ],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#d4d4d6",
    finish="bright",
    refs=[("TOP", "slotted screw in a bright ring"), ("HERO", "on top and in the side of the frame"), ("HIGH", "both")],
    build=["Bright ring with a slotted screw in it."],
)

# ---- arm -----------------------------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=top(14.3), h=top(47.1, "length along the arm", 0.8)),
    dims=dict(line_from_front=top(10.5, "fine line round it", 0.5), front_dia=top(10.9), collar_dia=top(13.3)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[
            [0, 0],
            [6.9, 0],
            [7.15, 0.4],
            [7.15, 14],
            [6.0, 20],
            [6.0, 26],
            [6.7, 36.3],
            [6.55, 36.6],
            [6.7, 36.9],
            [5.6, 46.6],
            [5.2, 47.1],
            [0, 47.1],
        ],
        c="photo",
        src="TOP+HIGH",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#c3c3c6",
    finish="satin silver",
    refs=[("TOP", "outline from above"), ("HIGH", "collar and front end"), ("HERO", "from the side")],
    build=["Revolve the profile and lay it along the arm."],
    unknown=["the part hidden under the bracket"],
)
AP = [
    (379.79, 120),
    (379.64, 123),
    (379.5, 126),
    (379.6, 129),
    (379.95, 132),
    (380.45, 135),
    (380.95, 138),
    (381.41, 140.82),
    (381.91, 143.78),
    (383.0, 149.68),
    (385.07, 161.5),
    (387.14, 173.32),
    (389.18, 185.14),
    (390.78, 194.0),
    (392.28, 202.87),
    (392.75, 205.84),
    (393.15, 208.81),
    (393.42, 211.8),
    (393.58, 214.79),
    (393.61, 217.79),
    (393.48, 220.79),
    (393.22, 223.78),
    (392.85, 226.76),
    (392.3, 229.71),
    (391.65, 232.63),
    (390.92, 235.54),
    (389.99, 238.4),
    (388.6, 242.2),
    (386.4, 247.0),
    (383.3, 251.5),
]


def tube(p):
    k = (p[1] - 120) / 143
    z = AZ - 0.55 - k * 3.15
    x, y = tru(p[0], p[1], z)
    return [f3(x - 1.1 + 0.6 * k - float(PX)), f3(y + 0.9 * k - float(PY)), f3(z - AZ)]


_a = on_arm(28)
_e = hs(0, -13.5)
TUBE = (
    [[f3(_a[0] - float(PX)), f3(_a[1] - float(PY)), f3(_a[2] - AZ)]]
    + [tube(p) for p in AP]
    + [[f3(_e[0] - float(PX)), f3(_e[1] - float(PY)), f3(SZ - AZ)]]
)
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=top(8.7, "both edges found at 40 places", 0.15), h=top(8.7)),
    dims=dict(
        bend_1="about 17 degrees to the right just behind the rest",
        bend_2_radius=top(60, tol=3),
        bend_2_deg=top(43, tol=2),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=8.7, path=TUBE, base="the pivot at the height of the arm axis", c="photo", src="TOP", tol=0.5),
    look=dict(type="tonearm"),
    material="aluminium tube",
    colour="#d4d4d7",
    finish="polished silver, long soft reflections",
    detail=[
        "S shape: short straight, small bend to the right at the rest, long straight, wide bend to the left, short straight into the lock nut.",
        "It falls about 3.5 mm from the bearing to the nut when it lies in the rest.",
    ],
    refs=[("TOP", "both edges"), ("HERO", "reflections"), ("HIGH", "from the front"), ("SHELLCU", "front end")],
    build=["Sweep a circle of 8.7 along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=top(13.65), h=top(14.3, "length along the arm", 0.4)),
    dims=dict(
        body_dia=top(12.0),
        collar_dia=top(12.1),
        knurl_len=top(3.6, tol=0.3),
        knurl_rows=4,
        ring_groove=top(1.0, "black rubber ring at its front end", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="rear end; runs toward the shell",
        solids=[
            dict(rz=[[0, 0], [5.8, 0], [6.05, 0.3], [6.05, 2.4], [0, 2.4]]),
            dict(rz=[[0, 2.4], [6.4, 2.4], [6.8, 2.8], [6.8, 5.7], [6.4, 6.1], [0, 6.1]]),
            dict(rz=[[0, 6.1], [6.0, 6.1], [6.0, 12.6], [5.7, 12.9], [0, 12.9]]),
            dict(rz=[[0, 12.9], [5.5, 12.9], [5.5, 13.7], [0, 13.7]], colour="#0a0a0a"),
            dict(rz=[[0, 13.7], [5.0, 13.7], [5.0, 14.5], [0, 14.5]]),
        ],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#d2d2d4",
    finish="polished, one band with four rows of diamond knurl",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("TOP", "outline and four rows of points"), ("SHELLCU", "from below"), ("HERO", "knurl and black ring")],
    build=["Revolve the profile, diamond knurl on the band."],
)
P.part(
    "tube_clip",
    "Clip under the arm tube",
    "other",
    dict(
        w=photo(5.6, "SHELLCU", "against the nut", 0.6),
        d=photo(12.5, "SHELLCU", "against the nut; the same length in the three-quarter picture", 1),
        h=photo(2.6, "SHELLCU", "against the nut", 0.6),
    ),
    dims=dict(screw_pitch=photo(6.0, "SHELLCU", tol=0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0.5, 0], [0, 0.5], [0, 2.6]], w=5.6, d=12.5, r=2.4),
            dict(cyl=[1.8, 0.3], at=[0, 0, -0.2], colour="#2b2b2c"),
        ],
        c="photo",
        src="SHELLCU",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="metal or plastic",
    colour="#0e0e0f",
    finish="satin black",
    detail=["New on the MKX: it holds the front socket of the arm so that the headshell joint stays tight."],
    refs=[
        ("SHELLCU", "clip with its two screws from below"),
        ("HERO", "dark bar under the tube"),
        ("TTL", "reinforced headshell connection"),
    ],
    build=["Rounded bar under the tube, right behind the nut."],
)
P.part(
    "clip_screw",
    "Screw of the clip",
    "screw",
    dict(dia=photo(3.0, "SHELLCU", "against the nut", 0.4), h=est(1.1, "usual pan head", 0.3)),
    dims=dict(cross_w=photo(1.7, "SHELLCU", tol=0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#d0ccc6",
    finish="bright",
    refs=[("SHELLCU", "two cross heads"), ("HERO", "glints under the tube")],
    build=["Pan head with a cross recess."],
)
SL = lambda u, v0, v1, r, n=6: [
    [f3(u + r * math.cos(math.pi * i / n)), f3(v1 + r * math.sin(math.pi * i / n))] for i in range(n + 1)
] + [[f3(u - r * math.cos(math.pi * i / n)), f3(v0 - r * math.sin(math.pi * i / n))] for i in range(n + 1)]
SB = 18.4  # lowest point of the shell above the top face
SIDE = [
    [0, 0.3],
    [0.8, 0],
    [6.2, 0.1],
    [8.5, 1.9],
    [12.0, 5.4],
    [16.5, 8.3],
    [21.5, 9.9],
    [27.0, 10.5],
    [32.0, 10.5],
    [51.7, 7.9],
    [51.7, 9.9],
    [31.0, 13.6],
    [27.3, 13.8],
    [8.6, 14.9],
    [1.0, 15.4],
    [0, 15.0],
]
PLAN = [
    [-7.6, 0],
    [7.6, 0],
    [7.6, 30.4],
    [8.4, 31.7],
    [9.6, 31.7],
    [10.1, 32.6],
    [10.1, 51.1],
    [9.5, 51.7],
    [-9.5, 51.7],
    [-10.1, 51.1],
    [-10.1, 32.6],
    [-9.6, 31.7],
    [-8.4, 31.7],
    [-7.6, 30.4],
]
LIFT = [
    [7.4, 11.0],
    [10.0, 13.2],
    [14.0, 15.6],
    [18.0, 17.0],
    [22.0, 17.9],
    [24.6, 18.3],
    [25.4, 17.9],
    [25.4, 15.4],
    [24.2, 15.4],
    [24.0, 16.5],
    [21.0, 16.0],
    [17.0, 14.9],
    [13.0, 13.0],
    [10.0, 11.0],
    [7.4, 9.0],
]
P.part(
    "headshell",
    "Headshell",
    "other",
    dict(
        w=two(20.2, "both front corners; 20.2 in the top picture"),
        d=top(51.7, "mounting end to front edge", 0.5),
        h=two(15.4, "from 18.4 to 33.8 above the top face", 0.8),
    ),
    dims=dict(
        neck_w=top(15.2),
        hole_1_dia=top(8.5, "near the nut"),
        hole_2_dia=top(7.9),
        hole_3_dia=top(7.3),
        hole_v=[8.6, 18.0, 27.2],
        slot_pitch=pub(12.7, "M24", "cartridge mount"),
        slot_w=top(2.6),
        slot_bevel_w=top(4.8),
        slot_len=top(11.2, tol=0.5),
        plate_thick=two(2.4, "front edge 2.0, middle 3.1", 0.5),
        nose_falls=two(3.7, "from the last hole to the front edge", 0.5),
        finger_tip_u=two(25.4, tol=0.6),
        finger_tip_z=two(37.0, "above the top face", 0.8),
        weight_g=pub(7.6, "M24"),
    ),
    profile=dict(
        kind="solids",
        base="18.4 above the top face; the point is the middle of the mounting end",
        solids=[
            dict(pts=SIDE, d=20.2, turn=90, within=dict(xy=PLAN, h=40, at=[0, 0, -5])),
            dict(pts=[[2.6, -2], [27.5, -2], [29.0, 10.4], [27.0, 11.2], [8.6, 12.6], [2.6, 12.9]], d=12.4, turn=90, cut=True),
        ]
        + [dict(cyl=[d, 9], at=[0, v, 9], cut=True) for v, d in ((8.6, 7.9), (18.0, 7.3), (27.2, 6.7))]
        + [dict(xy=SL(u, 37.3, 45.9, 1.3), h=12, at=[0, 0, 4], cut=True) for u in (-6.35, 6.35)]
        + [dict(xy=SL(0, -4.3, 4.3, 2.4), h=4, at=[u, 41.6, 10.35], axis=[0, 0.179, 1], cut=True) for u in (-6.35, 6.35)]
        + [dict(pts=LIFT, d=3.0, at=[0, 27.9, 0])],
        c="photo",
        src="TOP+HERO+HIGH+SHELLCU",
        tol=0.6,
    ),
    look=dict(type="headshell"),
    material="die-cast aluminium",
    colour="#cbcbcc",
    finish="matt silver, fine grain",
    detail=[
        "A flat top with three round holes in a row, each a little smaller toward the front; coloured leads show through.",
        "Two bevelled slots for the cartridge screws; the front part is wider than the neck and falls by 9 degrees.",
        "Seen from the side the walls sweep up in a concave curve from the tall mounting end to the thin front plate.",
        "Finger lift: a narrow curved blade on the right that rises 4 mm and turns down at its tip.",
        "The maker logo in front of the slots stays blank.",
    ],
    refs=[
        ("TOP", "outline, holes and slots"),
        ("HERO", "side wall and finger lift"),
        ("HIGH", "holes, slots and lift"),
        ("SHELLCU", "from below: walls, hollow, slots"),
        ("M9", "52 mm gauge"),
    ],
    build=[
        "Side outline pulled wide and cut by the plan outline.",
        "Hollow it from below, cut holes and slots, bevel the slots.",
        "Blade of the lift from its front outline.",
    ],
    unknown=["wall thickness inside"],
)
P.part(
    "shell_contacts",
    "Contact plate in the headshell",
    "plate",
    dict(w=est(11.8, "fills the hollow", 1), d=est(10.5, "fills the hollow", 1), h=est(1.4, "white insulating plate", 0.5)),
    dims=dict(pin_dia=pub(1.2, "M24", "lug terminals 1.2 mm, 4 pins")),
    profile=dict(
        kind="solids",
        base="inner face of the mounting end; its own height points to the front",
        solids=[dict(box=[11.8, 10.5, 1.4])]
        + [dict(cyl=[1.2, 5.0], at=[x, y, 1.4], colour="#d0a548", metal=True) for x in (-3, 3) for y in (-2.6, 2.6)],
        c="est",
        src="SHELLCU",
        tol=1,
    ),
    look=dict(type="plate"),
    material="plastic, gilt pins",
    colour="#e6e6e4",
    finish="white with black lettering White, Red, Blue, Green",
    printed=["White +", "Red", "Blue", "Green"],
    refs=[("SHELLCU", "white plate with lettering and four pins"), ("HIGH", "the word White through the first hole")],
    build=["White plate with four gilt pins inside the mounting end."],
)
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.4, "SHELLCU", "against the shell", 0.3), h=est(7.0, "inside the hollow", 2)),
    dims=dict(length=photo(31.0, "SHELLCU", "from pin to open clip", 3), clip_dia=photo(1.8, "SHELLCU", tol=0.3)),
    profile=dict(
        kind="solids",
        base="as the headshell",
        solids=[
            q
            for u, z, c in ((-3, 4.7, "#e8e8e8"), (3, 4.7, "#c9273a"), (-3, 9.9, "#2356a8"), (3, 9.9, "#1d7a52"))
            for q in (
                dict(path=[[u, 4.4, z], [u, 10.0, z]], dia=1.8, colour="#d0a548", metal=True),
                dict(
                    path=[[u, 10.0, z], [f3(u * 0.9), 16.0, f3(z * 0.7 + 2.6)], [f3(u * 0.7), 27.0, f3(8.6 if z > 5 else 7.6)]],
                    dia=1.4,
                    colour=c,
                ),
                dict(
                    path=[[f3(u * 0.7), 27.0, 8.6 if z > 5 else 7.6], [f3(u * 0.8), 34.0, 8.2 if z > 5 else 7.2]],
                    dia=1.8,
                    colour="#d0a548",
                    metal=True,
                ),
            )
        ],
        c="photo",
        src="SHELLCU",
        tol=2,
    ),
    look=dict(type="cable"),
    material="wire with gilt clips",
    colour="#c9273a",
    finish="white, red, blue and green",
    detail=["No cartridge is supplied: the four open clips end under the front plate."],
    refs=[
        ("SHELLCU", "all four from below"),
        ("TOP", "red, green and white through the holes"),
        ("HIGH", "gilt clips through the slots"),
    ],
    build=["Four short wires from the pins to the open clips."],
    unknown=["which colour sits on which pin: the lettering is only partly readable"],
)

# ---- weight --------------------------------------------------------------------------------------------------------------
P.part(
    "rear_stub",
    "Arm shaft behind the body",
    "other",
    dict(dia=top(13.5), h=top(42.6, "from the body to the rear end behind the weight", 0.8)),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [6.2, 0], [6.2, 2.2], [0, 2.2]], colour="#101011"),
            dict(rz=[[0, 2.2], [6.75, 2.2], [6.75, 41.9], [6.4, 42.5], [0, 42.5]]),
        ],
        c="photo",
        src="TOP+M8",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#cfcfd2",
    finish="satin silver, a black ring next to the body",
    refs=[("TOP", "end behind the weight and the sleeve in front of it"), ("M8", "circle 13.5")],
    build=["Revolve the profile and lay it along the arm."],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=m8(31.2), h=top(11.5, "from the end of the cone to the rear of the knurl", 0.6)),
    dims=dict(knurl_len=top(7.6, tol=0.5), cone_front_dia=top(14.6, tol=0.6), knurl_rows=photo(6, "TOP", tol=1)),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [7.3, 0], [14.9, 3.4], [15.3, 3.9], [0, 3.9]], colour="#c9c9cb"),
            dict(rz=[[0, 3.9], [15.6, 3.9], [15.6, 11.0], [15.2, 11.5], [0, 11.5]]),
        ],
        c="photo",
        src="TOP+M8",
        tol=0.4,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="metal",
    colour="#cfcfd1",
    finish="silver cone with black printing, bright diamond knurl",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[
        ("HERO", "scale on the cone"),
        ("HIGH", "0 and 0.5 from the front"),
        ("TOP", "knurl from above"),
        ("M15", "how it is set"),
    ],
    build=[
        "Revolve the profile, six rows of fine diamond knurl.",
        "Print the scale on the cone: 0 on top, 0.5 every 45 degrees.",
    ],
)
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=m8(28.8, "28.8 in the top picture as well", 0.3), h=top(18.1, "length along the arm behind the knurl", 0.5)),
    profile=dict(
        kind="revolve",
        base="front end; runs to the rear",
        rz=[[6.8, 0], [14.4, 0], [14.4, 17.2], [13.9, 18.1], [6.8, 18.1], [6.8, 0]],
        c="photo",
        src="TOP+M8",
        tol=0.3,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#cfcfd2",
    finish="satin silver",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(12, "moves on its thread", 5)),
    refs=[("TOP", "outline from above"), ("M8", "circle"), ("HERO", "silver body"), ("M15", "how it is set")],
    build=["Turned ring on the arm shaft."],
)

# ---- arm rest, lift ------------------------------------------------------------------------------------------------------
P.part(
    "rest_post",
    "Post of the arm rest",
    "other",
    dict(dia=two(13.0, "round foot", 1.5), h=est(21.0, "from the arm base plate up to the rest", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [6.5, 0], [6.3, 5.0], [5.6, 6.0], [0, 6.0]]),
            dict(rz=[[0, 6.0], [2.6, 6.0], [2.6, 21.0], [0, 21.0]]),
            dict(box=[13, 8, 3.2], r=1, at=[-1, -3.0, 12.5]),
            dict(box=[8, 22, 3.0], r=1, at=[0, -12, 12.5]),
        ],
        c="est",
        src="HIGH",
        tol=2,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    refs=[("HIGH", "round foot in front of the height ring, bar above it"), ("HERO", "dark post under the rest")],
    build=["Round foot, thin post and a bar back to the arm base."],
    unknown=["parts in the shadow"],
)
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(
        w=top(16.6, "left tip to the outside of the prong", 0.6),
        d=top(5.6, tol=0.6),
        h=two(17.5, "from 25.0 to the top of the prong at 42.5", 0.8),
    ),
    dims=dict(
        prong_w=two(2.6, tol=0.5), prong_top=two(42.5, "above the top face", 0.6), saddle_dia=est(8.9, "the tube lies in it", 0.3)
    ),
    profile=dict(
        kind="solids",
        base="25.0 above the top face; the point is the middle of the tube",
        solids=[
            dict(
                pts=[[-8.0, 1.2], [-8.0, 4.4], [-5.2, 4.4], [-4.6, 6.1]]
                + [[f3(4.55 * math.sin(math.radians(a))), f3(6.1 - 4.55 * math.cos(math.radians(a)))] for a in range(-80, 81, 16)]
                + [[4.9, 6.1], [5.2, 17.0], [6.2, 17.5], [7.6, 17.0], [8.4, 3.0], [6.0, 0.6], [3.0, 0], [-3.0, 0]],
                d=5.6,
                round=0.4,
            )
        ],
        c="photo",
        src="HERO+HIGH",
        tol=0.8,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    detail=["A saddle for the tube with a tall thin prong on its right side."],
    refs=[("HERO", "tall prong beside the tube"), ("HIGH", "saddle and prong from the front"), ("TOP", "plan")],
    build=["Pull the front outline 5.6 deep."],
)
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=top(17.5, tol=0.8), d=top(2.5, "strap over the tube", 0.4), h=two(9.0, "from the hub to the top of the strap", 1)),
    profile=dict(
        kind="solids",
        base="middle of the tube in the rest",
        solids=[
            dict(
                pts=[
                    [-8.6, 1.5],
                    [-7.2, 2.0],
                    [-5.6, 3.2],
                    [-3.4, 5.4],
                    [0, 6.5],
                    [3.4, 5.6],
                    [6.0, 3.0],
                    [8.9, 1.0],
                    [8.9, -2.5],
                    [5.0, -2.5],
                ]
                + [[f3(4.6 * math.sin(math.radians(a))), f3(4.6 * math.cos(math.radians(a)))] for a in range(90, -71, -16)]
                + [[-6.2, 0.6], [-8.2, 0.3]],
                d=2.5,
                round=0.3,
            )
        ],
        c="photo",
        src="HIGH+TOP",
        tol=0.8,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(100, "swings off the tube to the right", 30)),
    refs=[("HIGH", "strap over the tube"), ("TOP", "strap from above"), ("M16", "arm clamp in the drawing")],
    build=["Flat hook over the tube with a hub at the prong."],
)
rail = lambda r0, r1, a0, a1: disc(0, 0, r1, 24, a0, a1) + disc(0, 0, r0, 24, a0, a1)[::-1]
P.part(
    "lift_rail",
    "Arm lift",
    "other",
    dict(w=top(17.0, tol=1), d=top(36.0, tol=1), h=low(23.4, 0.6)),
    dims=dict(
        radius=top(32.7, "middle line round the pivot", 0.5),
        band_w=top(4.1, tol=0.4),
        from_deg=top(217, "from the rear edge, clockwise", 2),
        to_deg=top(284, tol=2),
        pad_w=top(1.6, "soft strip in a groove along the middle", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="16.7 above the top face; the point is the pivot",
        solids=[
            dict(xy=rail(30.4, 34.5, 215, 286), h=4.0),
            dict(xy=rail(31.6, 33.2, 218, 283), h=4.7, colour="#0c0c0d"),
            dict(cyl=[4.8, 3.2], at=[-27.0, -1.0, 0.6]),
            dict(box=[5, 4.8, 3.2], at=[-29.3, -1.0, 0.6]),
        ],
        c="photo",
        src="TOP+M8",
        tol=0.6,
    ),
    look=dict(type="arm_lift"),
    material="metal with a soft strip",
    colour="#1c1c1d",
    finish="satin black",
    detail=["A curved rail round the pivot; the bright pin on the arm body rests on its strip when the arm is lifted."],
    motion=dict(kind="lift", axis="z", travel_mm=est(8.0, "arm up and down", 3)),
    refs=[
        ("TOP", "curved rail with its groove"),
        ("HIGH", "rail from the front"),
        ("HERO", "left of the tube"),
        ("M8", "its end from behind"),
    ],
    build=["Curved band with a groove and a soft strip."],
)
P.part(
    "lift_boss",
    "Post of the arm lift",
    "other",
    dict(dia=top(9.4), h=low(17.0, 1.5)),
    dims=dict(screw_seat_dia=top(6.4, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [4.7, 0], [4.7, 7.6], [0, 7.6]]),
            dict(cyl=[6.4, 4], at=[0, 0, 6.2], cut=True),
            dict(xy=[[-4.0, 2.0], [-9.0, -8.0], [-13.5, -14], [-9.0, -16], [-2.0, -4.4]], h=6.0),
        ],
        c="photo",
        src="TOP",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("TOP", "round boss with the screw"), ("M17", "arm lift screw")],
    build=["Round boss with a seat for the screw and a rib to the rail."],
    unknown=["height"],
)
P.part(
    "lift_screw",
    "Arm lift screw",
    "screw",
    dict(dia=top(5.2), h=est(1.6, "usual pan head", 0.5)),
    dims=dict(slot_w=top(0.9, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.2, 1.6], bevel=0.2), dict(box=[7, 0.9, 1], at=[0, 0, 0.9], cut=True)],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#4a4a4c",
    finish="dark, slotted",
    refs=[("TOP", "slotted head in its seat"), ("M17", "sets the height of the lift")],
    build=["Slotted head."],
)
P.part(
    "lift_pin",
    "Lift pin on the arm body",
    "other",
    dict(
        w=top(16.4, "from the pin to the arm body", 0.6),
        dia=top(5.0),
        h=two(9.4, "from the rail to the top of the pin at 32.1", 0.8),
    ),
    dims=dict(bar_w=top(3.6, tol=0.3), bar_h=two(1.9, tol=0.4)),
    profile=dict(
        kind="solids",
        base="lower end of the pin",
        solids=[
            dict(cyl=[4.5, 6.6], bevel=0.2),
            dict(cyl=[5.0, 1.4], at=[0, 0, 6.4], bevel=0.2),
            dict(cyl=[4.2, 1.6], at=[0, 0, 7.8], bevel=0.3),
            dict(box=[13.0, 3.6, 1.9], at=[7.4, 0.3, 5.2]),
        ],
        c="photo",
        src="TOP+HIGH+HERO",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#d0d0d2",
    finish="bright silver",
    refs=[("HIGH", "pin and bar beside the arm"), ("HERO", "pin on the rail"), ("TOP", "round pin and its bar")],
    build=["Upright pin with a flat bar into the arm body."],
)
P.part(
    "cue_lever",
    "Cueing lever",
    "switch",
    dict(w=top(6.2), h=low(29.3, 1)),
    dims=dict(
        paddle_w=top(5.1),
        paddle_len=top(20.0, tol=0.6),
        rod_dia=top(2.3, tol=0.3),
        paddle_top_mid=two(22.3, "above the top face", 0.6),
        knob_dia=m8(4.6, "round end of the handle", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="7.6 above the top face; the point is the foot of the lever in its slot",
        solids=[
            dict(path=[[0, 0, 1.0], [0, 1.0, 4.0], [0.6, 5.0, 8.4], [1.9, 11.6, 11.0]], dia=2.3),
            dict(rz=[[0, 0], [2.3, 0], [2.9, 3.0], [2.9, 9.0], [2.3, 11], [0, 11]], at=[1.6, 10.0, 10.6], axis=[0.31, 1, 0.12]),
            dict(xy=SL(0, 0, 14.9, 2.9), h=1.6, at=[5.4, 20.6, 12.0], turn=17.5),
            dict(xy=SL(0, 0, 14.9, 2.55), h=1.1, at=[5.4, 20.6, 13.6], turn=17.5, colour="#4b4b4d"),
        ],
        c="photo",
        src="TOP+HIGH+M8",
        tol=0.8,
    ),
    look=dict(type="cue_lever"),
    material="bent rod with a plastic paddle",
    colour="#1a1a1b",
    finish="satin black, grey soft top on the paddle",
    motion=dict(kind="swing", axis="x", range_deg=est(45, "from arm down to arm up", 15), positions=["up", "down"]),
    refs=[
        ("TOP", "rod, handle and grey paddle"),
        ("HIGH", "paddle from the front"),
        ("HERO", "end of the paddle"),
        ("M8", "from behind"),
    ],
    build=["Bent rod out of the slot, handle, grey pill on top."],
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
cov = lambda v, how="read on the picture with the cover on", tol=2.0: photo(v, "COVER", how, tol)
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(w=cov(448.6), d=cov(346.0), h=pub(82.7, "M24", "169 less 86.3; the picture gives 82.8 to 86 over the bubble")),
    dims=dict(
        box_h=cov(61.0, tol=1.5),
        wall=cov(3.5, "thick clear edge", 1),
        top_inset=cov(6.0, "the walls lean in toward the top", 1.5),
        bubble_dia=cov(131.0, tol=2),
        bubble_x=cov(367.1, tol=1.5),
        bubble_y=cov(88.5, tol=3),
    ),
    profile=dict(
        kind="solids",
        base="its rim, on the top plate",
        solids=[
            dict(inset=[[0, 0], [5.6, 59.5], [7.2, 61.0]], w=448.6, d=346.0, r=2),
            dict(inset=[[3.5, -1], [9.1, 57.5]], w=448.6, d=346.0, r=1, cut=True),
            dict(
                rz=[
                    [62.0, 57.4],
                    [65.5, 61.0],
                    [63.5, 63.6],
                    [55, 69.5],
                    [42, 75.8],
                    [25, 80.6],
                    [0, 82.7],
                    [0, 79.7],
                    [25, 77.6],
                    [42, 72.8],
                    [55, 66.5],
                    [61.5, 61.0],
                    [62.0, 57.4],
                ],
                at=[140.6, -87.0, 0],
            ),
            dict(
                rz=[[0, 50], [61.6, 50], [61.6, 60.9], [55, 66.4], [42, 72.7], [25, 77.5], [0, 79.6]],
                at=[140.6, -87.0, 0],
                cut=True,
            ),
        ],
        c="photo",
        src="COVER",
        tol=2,
    ),
    look=dict(type="other"),
    material="clear acrylic",
    colour="#c9cdd2",
    finish="clear, glossy",
    detail=[
        "A clear box that is put on and lifted off; it has no hinges.",
        "A round bubble in its top gives room to the tonearm.",
        "Small rubber pads in the front corners.",
    ],
    refs=[("COVER", "on the unit, from the front"), ("M7", "in the list of parts, no hinges"), ("M24", "height 169 with cover")],
    build=["Hollow box, walls 3.5 mm that lean in.", "Dome over the arm: a lens 131 wide.", "Leave it off for the normal view."],
    unknown=["exact size: no drawing shows it"],
)
P.part(
    "cover_block",
    "Clear block at the rear of the dust cover",
    "other",
    dict(w=cov(64.5), d=est(8.0, "seen from the front only", 4), h=cov(25.0)),
    look=dict(type="other"),
    material="clear or smoked acrylic (est)",
    colour="#8d9196",
    finish="glossy",
    refs=[("COVER", "two dark rectangles behind the rear wall"), ("M7", "cover in the list of parts")],
    build=["Plain rounded block."],
    unknown=["depth and use"],
)
P.part(
    "cover_badge",
    "Name plate of the dust cover",
    "plate",
    dict(w=cov(30.6), d=cov(7.1), h=est(1.0, "thin plate", 0.5)),
    look=dict(type="plate"),
    material="metal or plastic",
    colour="#1f2022",
    finish="dark, light rim",
    refs=[("COVER", "middle of the rear wall"), ("M7", "cover in the list of parts")],
    build=["Thin plate; the maker logo stays blank."],
)
P.part(
    "cover_pad",
    "Pad of the dust cover",
    "foot",
    dict(w=cov(4.5, tol=1), d=est(4.5, "seen from the front only", 2), h=cov(8.0, tol=1.5)),
    look=dict(type="foot"),
    material="rubber",
    colour="#19191a",
    finish="matt",
    refs=[("COVER", "dark pads in both front corners"), ("M7", "cover in the list of parts")],
    build=["Small block in the corner."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
MX, MY = 226.5, 176.5
P.place("top_cover", "cover", MX, MY, m8(76.0))
P.place("case", "body", MX, MY, m8(9.7), parent="cover")
P.place("weight_block", "inside.weight_block", MX, MY, est(30.0, "inside the cabinet", 15), parent="body", shown=False)
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_pad", f"foot_{n}.pad", a, b, m8(0.0), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, m8(1.7), parent="body")
    P.place("foot_neck", f"foot_{n}.neck", a, b, m8(14.0), parent=f"foot_{n}")
    P.place("foot_bolt", f"foot_{n}.bolt", a, b, est(25.0, "on top of the dome", 2), parent=f"foot_{n}", shown=False, face="top")
WY = 25.0  # back wall of the rear well
P.place("rear_panel", "rear.panel", m8(254.8), est(WY, "depth of the well", 6), m8(43.6), face="rear", parent="body")
P.put(
    "rca_l",
    "rear.phono_l",
    (m8(278.07), m8(51.0)),
    "rear",
    "PHONO OUT L",
    face="rear",
    label="PHONO OUT L",
    face_y=WY - 1.0,
    manual_ref="PHONO OUT",
)
P.put(
    "rca_r",
    "rear.phono_r",
    (m8(278.07), m8(36.9)),
    "rear",
    "PHONO OUT R",
    face="rear",
    label="PHONO OUT R",
    face_y=WY - 1.0,
    manual_ref="PHONO OUT",
)
P.put(
    "earth_terminal",
    "rear.phono_earth",
    (m8(298.0), m8(36.93)),
    "rear",
    "PHONO EARTH",
    face="rear",
    label="PHONO EARTH",
    face_y=WY - 1.0,
    manual_ref="PHONO EARTH",
)
P.place(
    "panel_screw", "rear.panel_screw", m8(285.0), est(WY - 1.0, "on the plate", 6), m8(44.0), face="rear", parent="rear.panel"
)
P.place(
    "ac_inlet",
    "rear.ac_inlet",
    m8(138.7, "middle of the frame, seen from 134 to 144", 1),
    est(12.8, "middle of the well", 4),
    m8(43.5),
    axis=(0.94, -0.34, 0),
    rot=0,
    parent="body",
)
P.control_of(
    ["rear.ac_inlet"],
    "rear.ac_in",
    (m8(140.0), m8(43.5)),
    "rear",
    "AC IN",
    "socket",
    face="rear",
    c="est",
    src="M8",
    tol=4,
    z=43.5,
    w=12.0,
    hgt=24.0,
    style="iec_c14",
    note="it points sideways into the well and about 20 degrees to the rear",
)
P.place(
    "rating_label",
    "rear.rating_label",
    photo(351.5, "LABEL", "between the well and the slope of the belly", 2),
    photo(1.0, "LABEL", "on the rear wall", 0.5),
    photo(31.1, "REARCU", tol=2),
    face="rear",
    parent="body",
)

# ---- placement: deck -----------------------------------------------------------------------------------------------------
near = lambda x, y, a=24.4: (f3(x), f3(y))
P.place("platter_well", "deck.platter_well", CX, CY, est(H - 13.0, "depth is an estimate", 5), parent="cover")
P.place("motor_board", "deck.motor_board", CX, CY, est(H - 15.0, "depth is an estimate", 5), parent="deck.platter_well")
P.place("motor_hub", "deck.motor_hub", CX, CY, est(H - 13.4, "on the board", 5), parent="deck.motor_board")
fl = est(H - 10.4, "on the floor of the well", 5)
P.place(
    "brake_label",
    "deck.brake_label",
    photo(281.4, "WELLCU", tol=1),
    photo(190.8, "WELLCU", tol=1),
    fl,
    rot=24.4,
    parent="deck.platter_well",
)
P.place(
    "dip_switch",
    "deck.dip_switch",
    photo(279.6, "WELLCU", tol=1),
    photo(224.5, "WELLCU", tol=1),
    fl,
    rot=24.4,
    parent="deck.platter_well",
)
P.place(
    "dip_label",
    "deck.dip_label",
    photo(287.5, "WELLCU", tol=1),
    photo(229.1, "WELLCU", tol=1),
    fl,
    rot=24.4,
    parent="deck.platter_well",
)
P.place(
    "service_port",
    "deck.service_port",
    photo(266.1, "WELLCU", tol=1),
    photo(218.1, "WELLCU", tol=1),
    fl,
    rot=-65.6,
    face="top",
    parent="deck.platter_well",
)
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=H - 0.3,
    rim=dict(bottom_r=164.0, lip_r=166.45, cone_bottom_h=1.9, cone_top_r=151.4, cone_top_h=10.9, chamfer_top_r=149.5, top_h=11.7),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t)
            for (r, n, ph, b, _), t in zip(ROWS, ("+6.4 %", "+3.3 %", "0", "-3.3 %"))
        ],
        rise_mm=0.4,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=295.5, top_h=13.7, thickness=1.9, ring_r=142.2, ring_w=2.0, color="#1b1b1c"),
    manual_ref="platter",
)
P.place("slip_sheet", "deck.slip_sheet", CX, CY, two(H + 11.6, tol=0.5), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", CX, CY, two(H + 11.8, tol=0.4), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=H + 13.7)
KX, KY = top(22.3, "base circle"), top(281.2, "base circle")
P.put(
    "power_knob",
    "deck.power",
    (KX, KY),
    "deck",
    "ON/OFF knob",
    face_dia=19.2,
    cap_dia=28.1,
    legend="OFF to ON arc on the knob",
    manual_ref="power",
)
P.put(
    "strobe_window",
    "deck.strobe_light",
    (KX, KY),
    "deck",
    "Strobe light",
    arc=dict(centre=[22.3, 281.2], r=15.6, from_deg=46, to_deg=101),
    manual_ref="strobe light",
)
P.place("start_frame", "deck.start_frame", top(32.75), top(324.9), H - 3.2, parent="cover")
P.put(
    "start_key",
    "deck.start_stop",
    (top(32.75), top(324.9)),
    "deck",
    "START-STOP",
    label="START - STOP",
    cap_text="START - STOP",
    manual_ref="START-STOP",
)
P.place("speed_frame", "deck.speed_frame", top(83.0), top(338.05), H - 2.6, parent="cover")
for n, a in ((33, 70.05), (45, 95.25)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (top(a), top(338.2)),
        "deck",
        f"Speed {n}",
        label=str(n),
        legend=str(n),
        light_color="#ff2a2a",
        manual_ref="speed select",
    )
P.place("light_collar", "deck.light_collar", top(260.3), top(333.4), H - 0.8, parent="cover")
P.put(
    "stylus_light",
    "deck.stylus_light",
    (top(260.3), top(333.4)),
    "deck",
    "Stylus light",
    raised=True,
    h_up=26.6,
    manual_ref="stylus illuminator",
)
P.put("headshell_stand", "deck.headshell_stand", (top(323.6), top(31.1)), "deck", "Headshell stand", manual_ref="headshell stand")
P.place("ep_seat", "deck.ep_seat", top(36.45), top(34.1), H - 5.0, parent="cover")
P.put(
    "ep_adaptor",
    "deck.ep_adaptor",
    (top(36.5), top(34.2)),
    "deck",
    "EP record adaptor",
    z_base=H - 5.0,
    h=0.2,
    manual_ref="EP record adaptor",
)
P.place("range_panel", "pitch.range_panel", top(420.1), top(166.55), H - 1.8, parent="cover")
P.put("range_key", "pitch.range_down", (top(410.9), top(172.4)), "pitch", "Range, smaller", label="<", manual_ref="pitch range")
P.put("range_key", "pitch.range_up", (top(429.6), top(172.4)), "pitch", "Range, larger", label=">", manual_ref="pitch range")
P.place("pitch_plate", "pitch.plate", top(420.05), top(247.9), H - 2.6, parent="cover")
P.put(
    "pitch_cap",
    "pitch.fader",
    (top(419.9), top(247.3)),
    "pitch",
    "PITCH ADJ slider",
    label="PITCH ADJ",
    slot=dict(x=419.9, y0=191.9, y1=302.5, w=5.5),
    travel_mm=100.1,
    range="+-4, 8, 16, 50 %",
    orientation="vertical",
    manual_ref="pitch adjust",
)
P.place("reset_ring", "pitch.reset_ring", top(386.7), top(284.1), H - 1.4, parent="cover")
P.put("reset_key", "pitch.reset", (top(386.7), top(284.1)), "pitch", "RESET", label="RESET", bezel_dia=16.4, manual_ref="reset")
P.put("reset_led", "pitch.reset_led", (top(403.7), top(247.7)), "pitch", "RESET light", light_color="#ff2a38", manual_ref="reset")


# ---- placement: tonearm --------------------------------------------------------------------------------------------------
def on(q, i, x, y, zz, tol=0.8, **k):
    return P.place(
        q,
        i,
        photo(f3(x), "TOP+HERO+HIGH", None, tol),
        photo(f3(y), "TOP+HERO+HIGH", None, tol),
        photo(f3(H + zz), "HERO+HIGH+M8", None, tol),
        **k,
    )


B0 = 7.6  # top of the arm base disc above the top face
on("arm_well", "tonearm.well", RX, RY, -9.5, parent="cover")
on("height_ring", "tonearm.height_ring.ring", RX, RY, -5.5, parent="tonearm.well")
on("arm_base", "tonearm.base", 377.3, 89.4, 6.1, parent="tonearm.height_ring.ring")
on("turret", "tonearm.turret", PX, PY, B0, parent="tonearm.base")
on("antiskate_housing", "tonearm.anti_skating.housing", 416.9, 94.0, B0 - 0.3, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 416.9, 94.0, 13.2, parent="tonearm.anti_skating.housing")
on("height_lock", "tonearm.height_lock.knob", 397.0, 78.9, 8.4, parent="tonearm.base")
on("arm_bracket", "tonearm.bracket", PX, PY, 7.6, rot=G0, parent="tonearm.turret")
on("gimbal", "tonearm.gimbal", PX, PY, 17.9, rot=G0, parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 51.5, rot=35, parent="tonearm.bracket", face="top")
on(
    "pivot_screw",
    "tonearm.pivot_screw_side",
    float(PX) + 22.3 * U[0],
    float(PY) + 22.3 * U[1],
    AZ,
    axis=U,
    rot=20,
    parent="tonearm.gimbal",
)
on("arm_body", "tonearm.body", *on_arm(-16.2), axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, AZ, parent="tonearm.body")
on("rear_stub", "tonearm.rear_shaft", *on_arm(-16.2), axis=BACK, parent="tonearm.body")
on("pressure_ring", "tonearm.pressure_ring", *on_arm(-20.8), axis=BACK, parent="tonearm.counterweight")
on("counterweight", "tonearm.counterweight", *on_arm(-32.3), axis=BACK, parent="tonearm.rear_shaft")
NAX = (SV_[0], SV_[1], -0.02)
on("locking_nut", "tonearm.locking_nut.nut", *hs(0, -14.6), SZ + 0.2, axis=NAX, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", *hs(0, 0), SB, rot=SA, parent="tonearm.locking_nut.nut")
on("shell_contacts", "tonearm.shell_contacts", *hs(0, 2.6), SB + 6.9, axis=(SV_[0], SV_[1], 0), parent="tonearm.headshell.shell")
on("lead_wires", "tonearm.lead_wires", *hs(0, 2.6), SB, rot=SA, parent="tonearm.shell_contacts")
CLIPV = (-SV_[0], -SV_[1])
tc = hs(0, -21.3)
on("tube_clip", "tonearm.tube_clip", *tc, SZ - 6.7, rot=SA, parent="tonearm.tube")
for n, v in (("front", -18.3), ("rear", -24.3)):
    on("clip_screw", f"tonearm.clip_screw_{n}", *hs(0, v), SZ - 6.7, face="bottom", parent="tonearm.tube_clip")
_r = min(TUBE, key=lambda q: abs(q[1] + float(PY) - 135.0))
RXY = (float(PX) + _r[0], float(PY) + _r[1])
RZ = AZ + _r[2]
on("rest_post", "tonearm.rest_post", RXY[0] + 1.5, 131.5, 7.6 - 3.6, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", RXY[0], 134.6, RZ - 6.1, rot=-8, parent="tonearm.rest_post")
on("arm_clamp", "tonearm.arm_clamp.strap", RXY[0] + 0.2, 138.4, RZ, rot=-8, parent="tonearm.arm_rest.rest")
on("lift_rail", "tonearm.arm_lift.rail", PX, PY, 16.7, parent="tonearm.base")
on("lift_boss", "tonearm.arm_lift.post", 363.2, 106.7, B0, parent="tonearm.base")
on("lift_screw", "tonearm.lift_screw", 363.2, 106.7, B0 + 6.2, rot=-30, parent="tonearm.arm_lift.post", face="top")
on("lift_pin", "tonearm.lift_pin", 360.2, 114.3, 22.6, parent="tonearm.body", rot=2)
on("cue_lever", "tonearm.cue_lever.lever", 398.7, 109.1, B0, parent="tonearm.base")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(
    pieces, i, at, "tonearm", name, type, c="photo", src="TOP+HERO+HIGH", tol=0.8, **k
)
q_ = lambda x, y: (photo(round(float(x), 1), "TOP+HERO+HIGH", None, 0.8), photo(round(float(y), 1), "TOP+HERO+HIGH", None, 0.8))
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    q_(PX, PY),
    [
        "tonearm.well",
        "tonearm.base",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
        "tonearm.tube_clip",
    ],
    dia=122.8,
    h=52.3,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=float(PX), y=float(PY)),
        effective_length_mm=230,
        overhang_mm=15,
        offset_angle_deg=22,
        pivot_to_spindle_mm=dict(measured=round(PV, 1), published_derived=215),
        rest_stylus=dict(x=ST[0], y=ST[1]),
        headshell_axis_deg=-SA,
        arm_axis_h_mm=AZ,
        top_h_mm=52.3,
        tube_dia_mm=8.7,
        tube_path_rest_xy=dict(points=[[float(PX), float(PY)]] + path),
        rear_stub=dict(dir_xy=[round(-V[0], 4), round(-V[1], 4)], length_mm=58.7, dia_mm=13.5),
        counterweight=dict(
            centre_behind_pivot_mm=41.3,
            dia_mm=28.8,
            length_mm=18.1,
            pressure_ring=dict(dia_mm=31.2, len_mm=11.5, scale="0 to 4 g"),
        ),
        gimbal_yoke=dict(len_mm=46.3, w_mm=11.0, bottom_h_mm=17.9, yaw_deg=G0, top_h_mm=45.4),
        turret=dict(dia_mm=31.0, h_mm=17.2),
        base_well=dict(dia_mm=122.8, depth_mm=6, rings_dia_mm=[122.8, 114.0, 81.8, 71.2, 31.0]),
        height_ring=dict(dia_mm=81.8, h_mm=6.1, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=list(S0),
            plate_len_mm=51.7,
            plate_w_mm=20.2,
            plate_t_mm=2.4,
            finger_lift_len_mm=20.8,
            nut_dia_mm=13.65,
            nut_len_mm=14.3,
            color="#cbcbcc",
        ),
        arm_rest=dict(x=round(RXY[0], 1), y=134.6, h_mm=42.5),
        arm_lift=dict(x=351.0, y=108.0, h_mm=21.4),
    ),
)
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    q_(*on_arm(-41.3)[:2]),
    ["tonearm.counterweight"],
    dia=28.8,
    h=46.3,
    part_of="tonearm.arm",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    q_(*on_arm(-27)[:2]),
    ["tonearm.pressure_ring"],
    dia=31.2,
    h=47.9,
    part_of="tonearm.arm",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    q_(*hs(0, 26)),
    ["tonearm.headshell.shell", "tonearm.shell_contacts", "tonearm.lead_wires"],
    w=20.2,
    d=51.7,
    h=33.8,
    rotation_deg=-SA,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock nut",
    "locking_nut",
    q_(*hs(0, -7.4)),
    ["tonearm.locking_nut.nut"],
    dia=13.65,
    h=35.0,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    q_(RX, RY),
    ["tonearm.height_ring.ring"],
    dia=81.8,
    h=6.1,
    scale="0 to 6 mm",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    q_(397.0, 78.9),
    ["tonearm.height_lock.knob"],
    dia=11.5,
    h=11.9,
    base_z=8.4,
    label="LOCK",
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    q_(416.9, 94.0),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.housing"],
    dia=22.6,
    h=18.2,
    base_z=13.2,
    legend="ANTI-SKATING, 0 to 3",
)
G(
    "tonearm.cue_lever",
    "Cueing lever",
    "cue_lever",
    q_(400.0, 112.0),
    ["tonearm.cue_lever.lever"],
    tip=dict(x=409.6, y=143.7),
    w=6.0,
    d=36.0,
    h=22.3,
)
G(
    "tonearm.arm_lift",
    "Arm lift",
    "arm_lift",
    q_(351.0, 108.0),
    ["tonearm.arm_lift.rail", "tonearm.arm_lift.post", "tonearm.lift_screw", "tonearm.lift_pin"],
    dia=9.4,
    h=21.4,
    curve_r_mm=32.7,
)
G("tonearm.arm_rest", "Arm rest", "arm_rest", q_(RXY[0], 134.6), ["tonearm.arm_rest.rest", "tonearm.rest_post"], dia=13.0, h=42.5)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    q_(RXY[0] + 0.2, 138.4),
    ["tonearm.arm_clamp.strap"],
    w=17.5,
    d=2.5,
    h=37.5,
    part_of="tonearm.arm_rest",
)

# ---- dust cover ----------------------------------------------------------------------------------------------------------
P.place("dust_cover", "dust_cover", MX, cov(175.5), H, shown=False)
for n, a in (("l", 86.7), ("r", 366.3)):
    P.place(
        "cover_block", f"dust_cover.block_{n}", cov(a), est(10.0, "against the rear wall", 5), H, parent="dust_cover", shown=False
    )
P.place(
    "cover_badge",
    "dust_cover.badge",
    cov(226.2),
    est(7.5, "on the rear wall", 4),
    cov(H + 8.4),
    face="front",
    parent="dust_cover",
    shown=False,
)
for n, a in (("l", 8.0), ("r", 445.0)):
    P.place("cover_pad", f"dust_cover.pad_{n}", cov(a), cov(341.0, tol=4), H, parent="dust_cover", shown=False)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY = "#d2d2d3"


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


def line(pts, w, src="TOP", **k):
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [
            min(p[0] for p in pts) - 0.05,
            min(p[1] for p in pts) - 0.05,
            max(p[0] for p in pts) + 0.05,
            max(p[1] for p in pts) + 0.05,
        ],
        src,
        points=pts,
        line_mm=w,
        color=k.pop("color", GREY),
        **k,
    )


P.brand([298.8, 327.5, 334.7, 333.0], "TOP", "maker logo")
say("DIRECT DRIVE TURNTABLE SYSTEM", 299.0, 335.9, 345.8, 338.0)
say("SL-1210MKX", 348.0, 335.4, 368.5, 338.1, note="model name")
for y, t, d, x1 in ((290.85, "+6.4", 1.0, 46.2), (293.6, "3.3", 1.0, 46.2), (296.4, "0", 1.9, 44.8), (299.2, "-3.3", 1.0, 46.2)):
    P.print("printed_dots", [38.5 - d / 2, y - d / 2, 38.5 + d / 2, y + d / 2], "TOP", points=[[38.5, y]], dot_mm=d, color=GREY)
    say(t, 40.3 if t in ("+6.4", "-3.3") else 42.0, round(y - 1.0, 2), x1, round(y + 1.0, 2))
line([[46.9, 290.9], [49.2, 290.9], [49.2, 294.4]], 0.3)
line([[49.2, 297.9], [49.2, 299.3], [46.9, 299.3]], 0.3)
say("%", 47.9, 295.2, 50.3, 297.3)
for k in range(9):
    y = round(197.73 + 12.51 * k, 2)
    if k != 4:
        P.print(
            "printed_line",
            [405.8, round(y - 1.15, 2), 408.2, round(y + 1.15, 2)],
            "TOP",
            points=[[405.8, y], [408.2, y]],
            line_mm=2.3,
            color=GREY,
        )
    if k < 8:
        P.print(
            "printed_line",
            [406.0, round(y + 6.08, 2), 408.2, round(y + 6.43, 2)],
            "TOP",
            points=[[406.0, round(y + 6.255, 2)], [408.2, round(y + 6.255, 2)]],
            line_mm=0.35,
            color=GREY,
        )
line([[408.0, 196.6], [408.0, 298.95]], 0.4, note="scale line")
line([[401.4, 197.7], [404.1, 197.7]], 0.5, note="minus")
line([[401.4, 297.8], [404.2, 297.8]], 0.4, note="plus")
line([[402.8, 296.4], [402.8, 299.2]], 0.4, note="plus")
line(
    [[386.7, 275.5], [386.7, 247.7], [399.3, 247.7]],
    0.4,
    note="from RESET to its light; its corner lies under the arm in the top picture",
)
say("RESET", 382.7, 294.9, 390.5, 297.3)
say("PITCH ADJ", 412.6, 312.1, 426.6, 314.5)
for t, x0, x1, c in (
    ("4", 403.6, 405.9, GREY),
    ("8", 413.9, 416.0, GREY),
    ("16", 423.2, 426.6, "#ff3a4a"),
    ("50", 433.2, 437.0, GREY),
):
    say(t, x0, 158.6, x1, 161.7, color=c, level=-0.25, note="lamp under the panel")
say("RANGE%", 414.1, 164.6, 426.3, 166.9, level=-0.25)
line([[405.1, 163.6], [405.1, 165.5], [413.0, 165.5]], 0.35, level=-0.25)
line([[427.1, 165.5], [435.1, 165.5], [435.1, 163.6]], 0.35, level=-0.25)
line([[412.0, 170.9], [409.1, 172.4], [412.0, 173.9]], 0.55, level=1.6, note="arrow on the key")
line([[428.5, 170.9], [431.4, 172.4], [428.5, 173.9]], 0.55, level=1.6, note="arrow on the key")
say("START - STOP", 21.2, 324.5, 43.6, 326.9, level=2.9)
say("33", 62.2, 336.9, 66.0, 339.3, level=1.9)
say("45", 87.3, 336.9, 91.3, 339.3, level=1.9)
rad = lambda r, a, c: [
    round(float(c[0]) + r * math.sin(math.radians(a)), 2),
    round(float(c[1]) - r * math.cos(math.radians(a)), 2),
]
turned_text = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
    "printed_arc_text",
    [round(float(c[0]) - r - h, 2), round(float(c[1]) - r - h, 2), round(float(c[0]) + r + h, 2), round(float(c[1]) + r + h, 2)],
    src,
    text=t,
    centre=[float(c[0]), float(c[1])],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", GREY),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
KN_ = (22.3, 281.2)
turned_text("OFF", 6.9, -20, 22, 2.0, 18.6, KN_, "TOP")
turned_text("ON", 6.9, 100, 128, 2.0, 18.6, KN_, "TOP")
line([rad(8.2, a, KN_) for a in range(28, 95, 6)], 0.35, level=18.6, note="arc with an arrow head at each end, from OFF to ON")
P.print(
    "printed_arc",
    [float(CX) - 143.2, float(CY) - 143.2, float(CX) + 143.2, float(CY) + 143.2],
    "TOP",
    centre=[float(CX), float(CY)],
    r_outer=143.15,
    arcs=[dict(a0=0, a1=360, w0=2.0, w1=2.0)],
    level=13.7,
    color="#77777a",
    note="ring on the slip mat",
)
P.brand(
    [75.0, 141.0, 284.0, 210.0], "TOP", "maker logo on the slip mat, upright in light grey and mirrored in dark grey", level=13.7
)
HR = (float(RX), float(RY))
for k in range(7):
    a = 217.4 - 16.36 * k
    b, e = rad(35.9, a, HR), rad(37.3, a, HR)
    line([b, e], 1.4, level=6.1)
    turned_text(
        str(k) if k < 6 else "6mm",
        37.9,
        round(a + (2.0 if k < 6 else 2.0), 1),
        round(a - (2.0 if k < 6 else 6.5), 1),
        1.8,
        6.1,
        HR,
        "TOP",
        reads="from outside",
    )
    if k < 6:
        line([rad(35.9, a - 8.18, HR), rad(37.5, a - 8.18, HR)], 0.35, level=6.1)
AK = (416.9, 94.0)
turned_text("ANTI-SKATING", 8.6, -58, 58, 1.7, 18.2, AK, "TOP")
P.print(
    "printed_dots",
    [AK[0] - 9.6, AK[1] - 0.6, AK[0] - 8.4, AK[1] + 0.6],
    "TOP",
    points=[[AK[0] - 9.0, AK[1]]],
    dot_mm=1.1,
    level=18.2,
    color=GREY,
)
turned_text("0", 7.0, 276, 264, 1.9, 18.2, AK, "TOP", reads="upright at 270")
for k in range(21):
    a = 212.0 - 7.65 * k
    line([rad(8.0 if k % 5 == 0 else 9.2, a, AK), rad(10.4, a, AK)], 0.25, level=18.2)
for n, a in ((1, 173.8), (2, 118.0), (3, 62.0)):
    turned_text(str(n), 6.6, a + 6, a - 6, 1.7, 18.2, AK, "TOP", reads="upright at 270")
LKC = (397.0, 78.9)
turned_text("LOCK", 3.6, -20, 65, 1.5, 11.9, LKC, "TOP")
line([rad(4.0, a, LKC) for a in range(72, 125, 8)], 0.4, level=11.9, note="arrow that shows the way to LOCK")
for t, x0, z0, x1, z1 in (
    ("PHONO", 293.4, 54.2, 302.6, 57.0),
    ("EARTH", 293.4, 50.7, 302.6, 53.5),
    ("PHONO OUT", 270.6, 26.4, 285.4, 29.4),
    ("L", 269.6, 56.3, 271.6, 58.7),
    ("R", 269.6, 42.4, 271.6, 44.8),
):
    P.print(
        "printed_text",
        [x0, z0, x1, z1],
        "M8",
        face="rear",
        text=t,
        size_mm=round(z1 - z0, 2),
        color="#3a3a3b",
        face_y=24.0,
        note="raised, same black as the plate, on the terminal plate at the back of the well",
    )
P.print(
    "printed_frame",
    [303.0, 25.4, 305.2, 29.2],
    "M8",
    face="rear",
    line_mm=0.3,
    color="#3a3a3b",
    face_y=24.0,
    note="small raised frame below the earth terminal, on the terminal plate at the back of the well",
)
P.print(
    "printed_icon",
    [295.2, 45.2, 300.8, 50.0],
    "M8",
    face="rear",
    icon="earth symbol",
    color="#3a3a3b",
    face_y=24.0,
    note="raised, on the terminal plate at the back of the well",
)
for x, z in ((270.6, 57.5), (270.6, 43.6)):
    P.print(
        "printed_frame",
        [x - 2.1, z - 1.9, x + 2.1, z + 1.9],
        "M8",
        face="rear",
        line_mm=0.3,
        color="#3a3a3b",
        face_y=24.0,
        note="raised, on the terminal plate at the back of the well",
    )

# ---- pictures, gaps, brief -----------------------------------------------------------------------------------------------
for key, f, n in (
    ("HERO", "work/cam-1.json", None),
    ("HIGH", "work/cam-2.json", None),
    ("COVER", "work/cam-5.json", "the dust cover is on here"),
):
    if os.path.exists(os.path.join(os.environ.get("RAW", "/home/user/raw/technics-sl-1210mkx"), f)):
        P.camera_file(key, f, key, n)
P.gaps = [
    "Bottom: no picture from below was found anywhere (new unit, not on sale before January 2027). The belly, vents and screws of the underside are estimates; a real unit is needed.",
    "Left and right: no straight picture of either end; both ends are read from the rear view and the three-quarter picture.",
    "Inside: the maker shows only the loose weight block and the motor board; no teardown, service manual or exploded view was found.",
    "The PDF that help.na.panasonic.com offers for the SL-1210MKX is really the manual of the SL-1200MK5 of 2004; nothing was taken from it.",
    "The rear view of the usage guide is a simplified drawing: it shows the old 54.4 mm feet and a platter 1.2 to 1.4 mm too low; the pictures were used for both. It shows the arm about 2 mm higher than the pictures (height ring turned up).",
    "The maker retouched the angled pictures: the strobe legend, the START-STOP lettering and the stylus light lie up to 3 mm off there. Places in plan come from the straight-on top picture.",
    "Depths of the rear well, the well under the platter, the pocket round the arm, the key frames and the EP seat are estimates.",
    "The face of the AC inlet is not shown in any picture; the IEC C14 shape is an estimate.",
    "The dust cover has no drawing; it was measured on one solved picture (+-2 mm) and agrees with the published 169 mm.",
    "Loose parts in the box that are only named: auxiliary balance weight, cartridge screws and nuts, PHONO cable, earth lead, AC leads.",
    "The angled pictures have barrel distortion that the three cameras (plain pinhole) cannot hold: plate corners lie up to 13 px (about 2 mm) off there, the platter under 0.4 mm. With distortion (Brown k1, about -0.16 for the three-quarter picture, -0.18 for the other two, on x/z) all is within 0.2 to 0.35 px on average.",
    "Looked for pictures on Sonovente, Audiocostruzioni, AV Connection, BOP DJ, WestendDJ, Energyson, Turntable Lab, Stars Music, Kopfhoerer.de, StereoNET, eCoustics, audioXpress, MusicTech, Audiofanzine, the maker and image search: all show the same set of maker pictures; the only real photo found is one of the rear label (Audiofanzine). No used unit exists before the sale starts.",
    "Sizes of the weight block, slip sheet and shell contacts in width and depth: the pictures have no scale of their own or show them half hidden, so they stay estimates.",
    "Sites that refused and were left alone: technics.com, thomann, djmag, ra.co, channelnews, darko.audio, gearpatrol, panasonic.com (Australia, Belgium).",
]
P.brief = dict(
    summary="Direct drive turntable in satin black with a silver S-shaped tonearm, a red strobe light in the side of the power knob, a small panel for four pitch ranges and large knurled feet. Shown in October 2026, on sale from January 2027.",
    start_from="The sl-1200mk7 build of the studio: same outline, same rear bay, same strobe counts (171, 176, 182, 188), same arm geometry. Change: feet, range panel in place of the x2 key, silver arm with a clip behind the nut, slip mat, weight.",
    new_shapes=[
        "Foot with five knurled bands of pyramids round a rubber dome.",
        "Range panel with four lit figures and two keys.",
        "Headshell with three round holes, bevelled slots and a curved finger lift.",
        "Arm plate with a dished pocket that has round ends.",
        "Bracket and gimbal: yoke and frame with an arched top.",
        "Dust cover with a round bubble over the arm.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the bracket screw: the stylus is 230 mm from the pivot, at rest it stands 10.9 degrees to the left of straight toward the player.",
    "The height ring lifts base, arm and weight together by up to 6 mm, 16.4 degrees for each millimetre.",
    "< and > step through the pitch ranges 4, 8, 16 and 50 %; the lit figure is red.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
