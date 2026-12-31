"""PT01 Scratch packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Numbers: pub = stated by the maker, drw = read off the maker's to-scale drawings in the user guide, photo = measured on a real photo
whose camera was solved on that drawing. Where the drawing and the real unit differ, the real unit is used and the note says so.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-pt01-scratch"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources -------------------------------------------------------------------------------------------------------------
M = "manual/PT01_Scratch_-_User_Guide_-_v1.2.pdf"
for k, n, t in (
    ("M3", 3, "box contents, batteries and connections"),
    ("M4", 4, "true-to-scale top view and what every control does"),
    ("M5", 5, "true-to-scale views of the right and the left side"),
    ("M18", 18, "specifications"),
):
    P.source(
        k, M, page=n, title=f"User guide v1.2, p.{n}: {t}", tag="drw" if n in (4, 5) else None, tol=0.15 if n in (4, 5) else None
    )
for k, f, t in (
    (
        "HERO",
        "numark_PT01Scratch_angle_3000x1875_web.jpg",
        "Maker picture, three-quarter view, lid off, arm on a record, 3000 px",
    ),
    ("RSIDE_L", "numark_PT01Scratch_side1_3000x1875_web.jpg", "Maker picture, left side, straight, 3000 px"),
    ("RSIDE_R", "numark_PT01Scratch_side2_3000x1875_web.jpg", "Maker picture, right side, straight, 3000 px"),
    (
        "RLID",
        "numark_PT01Scratch_ortho_3000x1875_web.jpg",
        "Maker picture, closed lid from above (older ring and printing), 3000 px",
    ),
    ("LAP", "numark_PT01Scratch_lifestyle_3000x1875_web.jpg", "Maker photo, unit on a lap, red handle bar"),
    ("T454", "thomann_11577454.jpg", "Real photo, front, high, 3000 px"),
    ("T464", "thomann_11577464.jpg", "Real photo, front right, 3000 px"),
    ("T469", "thomann_11577469.jpg", "Real photo, front left, 3000 px"),
    ("T459", "thomann_11577459.jpg", "Real photo, rear, high, 3000 px"),
    ("T549", "thomann_11577549.jpg", "Real photo, straight from above, 3000 px"),
    ("T544", "thomann_11577544.jpg", "Real photo, left side, straight, 3000 px"),
    ("T539", "thomann_11577539.jpg", "Real photo, right side, straight, 3000 px"),
    ("T554", "thomann_11577554.jpg", "Real photo, straight from below, 3000 px"),
    ("T499", "thomann_11577499.jpg", "Real close-up, scratch switch and front left corner"),
    ("T482", "thomann_11577482.jpg", "Real close-up, speed switch, knobs, speaker"),
    ("T509", "thomann_11577509.jpg", "Real close-up, platter with mat, pads, 45 adapter"),
    ("T519", "thomann_11577519.jpg", "Real close-up, head, cartridge and arm clip"),
    ("T534", "thomann_11577534.jpg", "Real close-up, right side and rear corner, tail of the arm"),
    ("T524", "thomann_11577524.jpg", "Real photo, lid closed, latch and right side"),
    ("T529", "thomann_11577529.jpg", "Real photo, unit with USB cable and power adapter"),
    ("C533", "thomann_17141533.jpg", "Real photo, replacement cartridge at an angle"),
    ("C549", "thomann_17141549.jpg", "Real photo, replacement cartridge from above"),
    ("C548", "thomann_17141548.jpg", "Real photo, rear end of the cartridge with four pins"),
    ("C551", "thomann_17141551.jpg", "Real photo, underside of the cartridge with the stylus arm"),
    ("C550", "thomann_17141550.jpg", "Real photo, cartridge with its stylus guard"),
    ("BARE", "ebayimg_s-l1600_4cec88.jpg", "Real photo, front, high, bare platter without mat, scratch plate turned"),
    ("SHUT", "ebayimg_s-l1600_f40001.jpg", "Real photo, lid closed, front, high"),
    ("SHUT2", "ebayimg_s-l1600_826938.jpg", "Real photo, lid closed, right front, low"),
    ("RIGHT", "ebayimg_s-l1600_d3c49e.jpg", "Real photo, right side with arm and clip"),
    ("BELOW", "ebayimg_s-l1600_db5aff.jpg", "Real photo, sister unit PT01 USB from below without battery door"),
    ("CLIP", "ebayimg_s-l1600_3425c0.jpg", "Real close-up, clip, speaker, felt pad"),
    ("BOX", "ebayimg_s-l1600_1086d8.jpg", "Real photo, supplied items"),
    ("TL", "turntablelab_numark-pt01-scratch-top.jpg", "Real photo, straight from above, bare platter, 1800 px"),
    ("DJ2", "djworx_numark-pt01-scratch-review-2.jpg", "Real photo, closed unit from the front"),
    ("DJ3", "djworx_numark-pt01-scratch-review-3.jpg", "Real photo, rear of the open unit"),
    ("DJ4", "djworx_numark-pt01-scratch-review-4.jpg", "Real photo, right side, arm on a record"),
    ("DJ6", "djworx_numark-pt01-scratch-review-6.jpg", "Real photo, scratch switch lifted out on its cable"),
    ("DJ8", "djworx_numark-pt01-scratch-review-8.jpg", "Real close-up, head straight from the side"),
    ("DJ9", "djworx_numark-pt01-scratch-review-9.jpg", "Real close-up, felt mat drawn off the platter, spindle"),
    ("DJ12", "djworx_numark-pt01-scratch-review-12.jpg", "Real photo, left side from a low angle"),
    ("DJ14", "djworx_numark-pt01-scratch-review-14.jpg", "Real close-up, scratch switch taken out, seen from its end"),
    (
        "DJ15",
        "djworx_numark-pt01-scratch-review-15.jpg",
        "Real close-up, seat ring under the scratch plate with eight threaded holes",
    ),
    ("IHEAD", "imageflux_IMG_1797660105653.jpg", "Real close-up, head from the side"),
    ("IKNOB", "imageflux_IMG_1797660110508.jpg", "Real close-up, speed switch and three knobs"),
    ("ISCR", "imageflux_IMG_1797660117508.jpg", "Real close-up, scratch switch turned by 45 degrees"),
    ("IRIGHT", "imageflux_IMG_1797660121817.jpg", "Real close-up, sockets of the right side"),
    ("ILEFT", "imageflux_IMG_1797660135480.jpg", "Real close-up, sockets of the left side"),
    ("ILID", "imageflux_IMG_1797660097229.jpg", "Real photo, closed unit from above"),
    ("IACC", "imageflux_IMG_1797660140891.jpg", "Real photo, power adapter and USB cable"),
    ("OARM", "openformat_Numark-PT-01-Tone-arm.jpg", "Real photo, spare arm on its own with brass pivot tube"),
    ("ONON", "openformat_tone-no-needle.jpg", "Real photo, spare arm without cartridge from the side"),
    (
        "OSET",
        "openformat_ovnumrp0001.jpg",
        "Real photo, set of plastic spares: lid, latch cover, clip, adapter, battery door, feet",
    ),
    ("OLATCH", "openformat_ovnumrp0001_3.jpg", "Real close-up, spare latch cover"),
    ("OCLIP", "openformat_ovnumrp0001_4.jpg", "Real close-up, spare arm clip"),
    ("OADAP", "openformat_ovnumrp0001_5.jpg", "Real close-up, spare 45 adapter"),
    ("ODOOR", "openformat_ovnumrp0001_6.jpg", "Real close-up, spare battery door"),
    ("OFEET", "openformat_ovnumrp0001_2.jpg", "Real close-up, four spare feet"),
    ("OLID", "openformat_ovnumrp0001_1.jpg", "Real close-up, spare lid at an angle"),
    (
        "WUND",
        "wixstatic_1dec72_7ca1ece4dbb34b669056d1a880b4bc93_mv2.jpg",
        "Real photo, underside at an angle: battery opening, handle bar",
    ),
    (
        "WSCREW",
        "wixstatic_1dec72_4584ce4218ef47db962e5b4ae4de9fd3_mv2.png",
        "Real photo, underside with the eight case screws marked",
    ),
    ("WIN", "wixstatic_1dec72_665c4ae18e754ea1875a7847fa855441_mv2.jpg", "Real photo, upper half of the case from inside"),
    ("SEAT45", "portablist_pic_1_45_adapter.jpg", "Real close-up, sister unit PT01 USB: seat of the 45 adapter"),
    ("EDGE", "portablist_pic_2_outer_edge.jpg", "Real close-up, sister unit PT01 USB: edge of the metal face plate"),
    ("PUTTY", "portablist_pic_3_putty_knife.jpg", "Real close-up, sister unit PT01 USB: face plate and speaker disc"),
):
    P.source(k, f, title=t)

# ---- numbers with their source ---------------------------------------------------------------------------------------------
Q4 = "T454+T464+T469+T459"
m4 = lambda v, how=None, tol=0.15: drw(v, "M4", how, tol)
r5 = lambda v, how=None, tol=0.15: drw(v, "M5", how, tol)
ph = lambda v, how="same point found in four solved photos", tol=0.3, src=Q4: photo(v, src, how, tol)
bo = lambda v, how="photo from below, laid flat on the four feet", tol=0.3: photo(v, "T554", how, tol)
cl = lambda v, how="photo of the closed unit, camera solved on the case", tol=0.8: photo(v, "T524", how, tol)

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
arch = lambda w, h, x=0.0: R3(
    [[x - w / 2, 0], [x + w / 2, 0]] + arc(x, h - w / 2, w / 2, 0, 180, 14)
)  # flat below, half round on top
sol = lambda L, c, src, tol=0.3, **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)
CX, CY = 151.0, 150.81  # middle of the case in plan
A = lambda x, y, z=0.0: [round(x - CX, 3), round(y - CY, 3), round(z, 3)]

# ---- body ---------------------------------------------------------------------------------------------------------------------
W, D = pub(302, "M18"), m4(301.62, "outline of the top view; the two pads at the front reach 304.76")
H = r5(60.33, "face plate above the desk, both side views", 0.1)
FOOT = r5(2.96, "underside of the case above the desk", 0.1)
FEET = [("rl", 28.70, 28.33), ("rr", 273.40, 28.33), ("fl", 28.70, 273.30), ("fr", 273.40, 273.30)]
P.identity = dict(
    brand="Numark",
    model="PT01 Scratch",
    maker="Numark (inMusic Brands)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    status="on sale",
    naming='Show as "in the style of a portable scratch turntable"; never as the maker\'s product.',
    colours=["black with red pads, mat, scratch plate and handle bar"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=m4(28.4, "outer corners of the case"),
    published=dict(
        width_mm=W, depth_mm=pub(302, "M18"), height_mm=pub(102, "M18", "with the lid on"), weight_kg=pub(2.15, "M18")
    ),
    measured=dict(
        depth_over_front_pads_mm=m4(304.76),
        seam_z_mm=r5(49.45, "groove between the lower and the upper half of the case; it is 0.99 high"),
        upper_half_edge_z_mm=r5(58.35, "above it the narrower lip that the lid slips over"),
        lip_inset_mm=r5(2.48),
        highest_point_open_mm=ph(91.0, "finger lift of the head with the arm in its clip", 0.8, "T464+T469"),
        height_with_lid_mm=cl(102.1, "upper edge of the lid", 0.5),
    ),
    feet=dict(count=4, dia_mm=9.6, centres_mm=[dict(x=a, y=b) for _, a, b in FEET], shape="low rubber cone in a round well"),
    engine=dict(
        body_color="#2a2a2c",
        face_color="#2a2a2c",
        top_color="#343538",
        legend_color="#e8e8e8",
        legend_dim_color="#b9b9ba",
        top_roughness=0.42,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="case, lid, arm base, clip",
        material="ABS (est)",
        finish="matt black with a fine leather-like grain",
        color="#2a2a2c",
        src="T464",
    ),
    dict(
        part="face plate",
        material="aluminium",
        finish="black, brushed from left to right, faint gloss",
        color="#343538",
        src="T454+PUTTY",
    ),
    dict(
        part="control strip", material="plastic (est)", finish="black, very fine grain, no brushing", color="#323336", src="T482"
    ),
    dict(part="slip mat and four pads", material="felt", finish="bright red, fibres visible", color="#c8242c", src="T509"),
    dict(part="scratch plate", material="aluminium", finish="red anodised, faint brushing", color="#c02a26", src="T499"),
    dict(part="handle bar", material="aluminium tube (est)", finish="red anodised, satin", color="#c8323a", src="T554+T459"),
]
P.specs = dict(
    drive="belt drive",
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-10",
    platter_mm=ph(170.5),
    cartridge="ceramic type with red stylus, user-replaceable, CZ-800-10",
    tonearm="straight, pre-balanced, no counterweight, no lifter",
    start="by itself when the arm is moved over the record",
    speaker="built in, under the round grille",
    power="12 V DC 500 mA, centre positive, or six D cells",
    usb="type B, audio out only",
    outputs="RCA line out, 6.35 mm and 3.5 mm headphones",
    input="3.5 mm stereo with gain control",
    weight_kg=2.15,
    screws="scratch plate: 3.0 mm thread, #5 screwdriver",
)
P.io = [
    dict(panel="right", what="headphones 6.35 mm", count=1),
    dict(panel="right", what="headphones 3.5 mm", count=1),
    dict(panel="right", what="line out RCA, white and red", count=2),
    dict(panel="right", what="DC input 12 V", count=1),
    dict(panel="right", what="power switch", count=1),
    dict(panel="left", what="USB type B", count=1),
    dict(panel="left", what="gain knob", count=1),
    dict(panel="left", what="stereo input 3.5 mm", count=1),
]
P.check("depth of the top view, scaled by the published width", 301.62, 302, "M18", 0.5)
P.check("height with the lid, photo of the closed unit", 102.1, 102, "M18", 0.6)
P.check("hole of the 6.35 mm headphone socket on the side view", 6.39, 6.35, "M18", 1.0)
P.check("hole of the 3.5 mm headphone socket on the side view", 3.47, 3.5, "M18", 1.0)

# ---- case --------------------------------------------------------------------------------------------------------------------
LOW = R3(
    [[11.94 - 9.93 * math.sin(math.radians(t)), 9.38 * (1 - math.cos(math.radians(t)))] for t in range(0, 91, 10)]
    + [[0.05, 46.49], [0.42, 46.49], [0.42, 47.48]]
)
PADS = (
    (46.41, 49.55, 65.02, 68.16),
    (233.84, 236.98, 252.45, 255.37),
)  # the two pads at the front: x at the wall and at their front


def wedge(q, side, h):
    a, b, c, d = q
    return dict(
        side=R3([[y - CY, z] for y, z in side]),
        w=round(d - a + 1, 2),
        at=A((a + d) / 2, CY),
        within=dict(
            xy=R3(
                [[a - CX - 6, 145.0], [a - CX, 150.81], [b - CX, 153.95], [c - CX, 153.95], [d - CX, 150.81], [d - CX + 6, 145.0]]
            ),
            h=h + 4,
            at=[0, 0, -2],
        ),
    )


WELLS = [
    (217.28, 24.80),
    (72.86, 24.94),
    (257.04, 97.47),
    (28.13, 97.47),
    (242.17, 167.22),
    (28.15, 187.18),
    (212.21, 251.90),
    (72.87, 273.74),
]
bay = lambda xi, sign: R3(
    [[xi, 0], [xi + sign * 5.55, 6], [-2 * sign, 6], [-2 * sign, 0]]
)  # half of the front bay: 45 degree flank and flat back
z3 = lambda z: round(z - 2.96, 3)
P.part(
    "case_bottom",
    "Case, lower half",
    "chassis",
    dict(w=W, d=D, h=r5(47.48, "from 2.96 to the bottom of the seam groove at 50.44")),
    dims=dict(
        corner_r=m4(28.4),
        wall_top_inset=r5(0.05, "at z 49.45"),
        wall_low_inset=r5(2.01, "at z 12.34: the walls lean in by 2 mm"),
        bottom_inset=r5(11.94, "flat underside"),
        bottom_round_w=r5(9.93),
        bottom_round_h=r5(9.38),
        seam_groove_h=r5(0.99),
        seam_groove_depth=r5(0.42),
        bay_x0=m4(100.67),
        bay_x1=m4(201.33),
        bay_depth=m4(2.91),
        bay_flank_deg=m4(45),
        pad_out=m4(3.14),
        pad_foot_z=r5(24.76, "the two pads at the front run out here"),
        recess_x0=bo(98.3, tol=0.5),
        recess_x1=bo(203.9, tol=0.5),
        recess_corner_r=bo(17.0, tol=0.8),
        recess_bevel=bo(2.75),
        handle_recess_y1=bo(49.5, tol=0.5),
        front_recess_y0=bo(251.9, tol=0.5),
        front_recess_ceiling_z=ph(8.2, "front view of the bay", 0.8, "T454"),
        handle_opening_z=ph(42.7, "upper edge in the rear wall", 0.6, "T459"),
        side_recess_y0=r5(47.94),
        side_recess_y1=r5(253.68),
        side_recess_z1=r5(36.09),
        side_recess_corner_r=r5(13.4),
        side_recess_chamfer=r5(3.9),
        side_panel_inset=ph(14.4, "words of both side panels fitted at the same time as the camera", 0.4, "T464+T469"),
        screw_well_dia=bo(7.3),
        screw_well_depth=bo(30, "heads of the screws", 4),
        foot_well_dia=bo(13.9),
        foot_well_depth=est(1.0, "feet stand out 2.96, a stick-on foot is about 4 high", 0.5),
        wall=est(2.3, "usual wall of a moulded case", 0.7),
    ),
    profile=sol(
        [dict(inset=LOW, w=302.0, d=301.62, r=28.4)]
        + [wedge(q, [(285, 21.0), (300.29, 21.80), (303.44, 25.28), (304.55, 46.49), (285, 46.49)], 47.48) for q in PADS]
        + [
            cut(
                side=R3(
                    [
                        [y - CY, z3(z)]
                        for y, z in (
                            (297.9, 24),
                            (296.75, 14.6),
                            (296.25, 11.8),
                            (295.1, 9.9),
                            (293.3, 8.72),
                            (291.0, 8.05),
                            (291.0, 5),
                            (310, 5),
                            (310, 24),
                        )
                    ]
                ),
                w=99.4,
                at=[0.05, 0, 0],
            ),
            cut(pts=bay(-48.37, -1), d=36.9, axis=[0, 0.99826, -0.05898], turn=2.33, at=A(CX, 297.689, z3(32.15))),
            cut(pts=bay(48.31, 1), d=36.9, axis=[0, 0.99826, -0.05898], turn=-2.85, at=A(CX, 297.689, z3(32.15))),
            cut(inset=[[0, -1], [0, 0], [2.75, 5.24]], w=105.6, d=78.1, r=17, at=A(151.1, 290.95)),
            cut(
                inset=[[0, -1], [0, 0], [2.75, 2.74], [3.2, 13.5], [4.4, 22], [7.5, 29.5], [12.5, 34.5], [20, 37.04]],
                w=105.6,
                d=99.5,
                r=17,
                at=A(151.1, -0.25),
            ),
            cut(inset=[[2.7, -12], [2.7, 0], [0, 2.7], [0, 8]], w=104.0, d=80, r=13, axis=[0, -1, 0], at=A(150.9, 3.7, z3(2.7))),
        ]
        + [
            cut(
                inset=[[3.96, 0], [3.9, 11.8], [0, 15.7], [0, 19]], w=205.74, d=80, r=13.4, axis=[s, 0, 0], at=A(x, CY, z3(-3.91))
            )
            for s, x in ((1, 285.9), (-1, 16.0))
        ]
        + [cut(cyl=[7.3, 30], at=A(x, y, -0.5)) for x, y in WELLS]
        + [cut(cyl=[13.9, 1.5], at=A(x, y, -0.5)) for _, x, y in FEET]
        + [
            cut(box=[70.2, 74.3, 3.0], r=0.6, at=A(151.1, 83.65, -0.5)),
            cut(box=[109.9, 40.0, 0.7], r=1.5, at=A(151.25, 151.2, -0.5)),
        ]
        + [dict(box=[1.6, 197.6, 2.87], at=A(x, CY)) for x in (286.7, 15.2)],
        "drw",
        "M4+M5",
        0.3,
        base="2.96 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt black, fine leather-like grain",
    detail=[
        "Seen from above a 302 mm square with 28.4 mm corners; the walls lean in by 2 mm toward the bottom and end in a quarter round.",
        "Front: a flat bay 3 mm deep between two 45 degree flanks for the latch of the lid; it runs down into a recess of the underside.",
        "Left and right of the bay two pads stand out by 3.1 mm; they fade out half way down.",
        "Rear: a hand opening that goes through to a deep recess of the underside; the red bar lies in it.",
        "Both ends: a long recess with a 3.9 mm chamfer, open at the bottom, with the socket panels 14 mm behind the outer edge.",
        "Two small cheeks at the ends of the hand opening carry the bar.",
    ],
    refs=[
        ("M4", "outline, bay and pads from above"),
        ("M5", "both ends: walls, seam, side recess"),
        ("T554", "underside: hand recess, front recess, wells"),
        ("T464", "front right corner, bay and pad"),
        ("T459", "rear with the hand opening"),
        ("T539", "right recess, straight"),
        ("WUND", "underside at an angle"),
    ],
    build=[
        "Rounded box with the leaning walls and the quarter round of the profile.",
        "Add the two front pads, cut the bay between them.",
        "Cut the two recesses of the underside; open the rear one through the rear wall, bevel its edge by 2.7 mm.",
        "Cut the two side recesses, the eight screw wells, the four foot wells and the pocket of the battery door.",
    ],
    unknown=["wall thickness and ribs inside", "exact curve of the ceiling of the hand recess"],
)
PLATE = dict(x0=6.13, x1=295.87, y0=5.77, y1=295.58, r=22.6)


def plate_line(g=0.0, notches=True):
    """outline of the face plate, g mm wider all round; clockwise from the rear left"""
    x0, x1, y0, y1, r = PLATE["x0"] - g, PLATE["x1"] + g, PLATE["y0"] - g, PLATE["y1"] + g, PLATE["r"] + g
    L = arc(x0 + r, y0 + r, r, 180, 270)
    if notches:
        L += [
            [46.89, y0],
            [46.89, 12.72],
            [68.12, 12.72],
            [68.12, y0],
            [233.88, y0],
            [233.88, 12.72],
            [255.12, 12.72],
            [255.12, y0],
        ]
        return (
            L
            + arc(x1 - r, y0 + r, r, 270, 360)
            + arc(x1 - r, y1 - r, r, 0, 90)
            + [[203.69, y1], [200.87, 292.58], [101.13, 292.58], [98.31, y1]]
            + arc(x0 + r, y1 - r, r, 90, 180)
        )
    return L + arc(x1 - r, y0 + r, r, 270, 360) + arc(x1 - r, y1 - r, r, 0, 90) + arc(x0 + r, y1 - r, r, 90, 180)


z5 = lambda z: round(z - 50.44, 3)
HINGE = ((49.77, 64.80, 46.89, 68.12), (237.21, 252.00, 233.88, 255.12))
P.part(
    "case_top",
    "Case, upper half",
    "chassis",
    dict(w=W, d=D, h=r5(9.89, "from 50.44 to 60.33")),
    dims=dict(
        corner_r=m4(28.4),
        side_h=r5(7.91, "to z 58.35"),
        side_lean=r5(0.42),
        lip_inset=r5(2.48),
        lip_h=r5(1.98),
        lip_corner_r=m4(25.8),
        lip_bevel=r5(0.5),
        hinge_slot_w=m4(15.03),
        hinge_slot_y1=m4(9.64),
        hinge_slot_floor_z=ph(57.3, "rear wall in front of the slot", 0.5, "T459"),
        plate_pocket_depth=ph(1.1, "edge of the plate seen in the opening of the 45 adapter", 0.3, "T509"),
        platter_well_dia=ph(176.2),
        platter_well_floor_z=est(58.0, "just under the platter", 2),
    ),
    profile=sol(
        [dict(inset=[[0, 0], [0.42, 7.91], [2.48, 7.91], [2.48, 9.40], [2.98, 9.89]], w=302.0, d=301.62, r=28.4)]
        + [wedge(q, [(285, 0), (304.60, 0), (304.18, 7.91), (285, 7.91)], 9.89) for q in PADS]
        + [
            dict(
                xy=R3(
                    [
                        [a - CX, 147],
                        [a - CX, 148.57],
                        [a + 2.91 - CX, 151.48],
                        [b - 2.91 - CX, 151.48],
                        [b - CX, 148.57],
                        [b - CX, 147],
                    ]
                ),
                h=1.98,
                at=[0, 0, 7.91],
            )
            for a, b in ((47.76, 66.58), (235.19, 254.01))
        ]
        + [
            cut(
                xy=R3([[97.55 - CX, 154.19], [103.36 - CX, 147.90], [198.42 - CX, 147.90], [204.45 - CX, 154.19]]),
                h=12,
                at=[0, 0, -1],
            ),
            cut(
                xy=R3([[96.70 - CX, 151.2], [102.5 - CX, 145.43], [199.5 - CX, 145.43], [205.3 - CX, 151.2]]),
                h=4,
                at=[0, 0, 7.91],
            ),
            cut(xy=move(plate_line(0.3, False), -CX, -CY), h=3, at=[0, 0, z5(59.23)]),
        ]
        + [cut(box=[round(b - a, 2), 11.64, 5], at=A((a + b) / 2, 3.82, z5(57.3))) for a, b, _, _ in HINGE]
        + [cut(box=[round(b - a, 2), 4.26, 12], at=A((a + b) / 2, 7.51, z5(51.0))) for a, b, _, _ in HINGE]
        + [
            cut(cyl=[176.2, 9], at=A(102.65, 117.20, z5(58.0))),
            cut(cyl=[40.8, 9], at=A(213.57, 77.04, z5(53.6))),
            cut(cyl=[57.0, 9], at=A(255.83, 217.20, z5(51.0))),
            cut(cyl=[45.7, 9], at=A(37.62, 268.01, z5(56.5))),
            cut(xy=rr(217.7, 22.8, 11.4), h=9, at=A(175.81, 272.975, z5(56.6))),
        ],
        "drw",
        "M4+M5",
        0.3,
        base="50.44 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt black, same grain as the lower half",
    detail=[
        "A flat ring 10 mm high; its top edge is a narrow lip, 2.5 mm further in, that the lid slips over.",
        "The rim is level with the face plate; a hairline gap runs between them.",
        "Two slots at the rear take the hinge hooks of the lid; they are open to the rear and black inside.",
        "Pockets for the face plate, the platter, the 45 adapter, the control strip and the scratch switch.",
    ],
    refs=[
        ("M4", "rim, slots and bay from above"),
        ("M5", "edge and lip from both ends"),
        ("T459", "slots and rim from the rear"),
        ("T464", "front edge with bay and pads"),
        ("EDGE", "rim and edge of the metal plate, sister unit"),
        ("WIN", "the same half from inside"),
    ],
    build=[
        "Rounded box with the lip of the profile, the two pads and the bay in line with the lower half.",
        "Cut the 1.1 mm pocket for the face plate, then the openings.",
        "Leave a 1 mm dark groove to the lower half.",
    ],
    unknown=["ribs and wall thickness inside"],
)
P.part(
    "top_cover",
    "Face plate",
    "plate",
    dict(w=m4(289.74), d=m4(289.81), h=ph(1.1, "its edge seen in the opening of the 45 adapter", 0.3, "T509")),
    dims=dict(
        corner_r=m4(22.6),
        rear_notch_w=m4(21.23),
        rear_notch_y1=m4(12.72),
        front_cut_w=m4(99.74, "at its back, 45 degree flanks"),
        front_cut_depth=m4(3.0),
        gap_to_rim=ph(0.3, "dark hairline", 0.2, "T499"),
    ),
    profile=dict(
        kind="outline",
        xy=move(plate_line(), -151.0, -150.675),
        h=1.1,
        c="drw",
        src="M4",
        tol=0.15,
        note='outline with the notches of the two hinge slots and the cut over the latch bay; the round and long openings are the "opening" entries of assembly.json',
    ),
    look=dict(type="plate"),
    material="aluminium sheet",
    colour="#343538",
    finish="black, brushed from left to right; long fine lines catch the light",
    detail=[
        "One sheet over the whole deck, level with the rim of the case.",
        "Openings for platter, 45 adapter, speaker, control strip, scratch switch, clip and arm base.",
        "It carries almost no printing: all words stand on the control strip.",
    ],
    refs=[
        ("M4", "outline, notches and every opening"),
        ("T454", "brushing and gloss"),
        ("TL", "straight from above"),
        ("PUTTY", "the bare metal sheet of the sister unit"),
        ("EDGE", "its edge in the rim"),
    ],
    build=[
        "Flat sheet with the outline of the profile.",
        "Cut one opening for each entry of assembly.json.",
        "Brushed-metal material along x with streaks of 0.05 to 0.2 mm.",
    ],
)
for i, (a, b, c, d) in enumerate(HINGE):
    s, x = "lr"[i], (c + d) / 2
    P.part(
        f"hinge_frame_{s}",
        f'Rim round the {"left" if s == "l" else "right"} hinge slot',
        "bezel",
        dict(
            w=m4(round(d - c, 2)),
            d=m4(10.0, "from the lip at y 2.7 to 12.72"),
            h=ph(1.1, "level with the face plate", 0.3, "T459"),
        ),
        dims=dict(
            opening_w=m4(round(d - c, 2)),
            opening_d=m4(13.9, "notch of the face plate, centred on its rear edge"),
            slot_w=m4(round(b - a, 2)),
            slot_y1=m4(9.64),
        ),
        profile=sol(
            [
                dict(
                    xy=R3(
                        [
                            [c - x, -3.0],
                            [a - x, -3.0],
                            [a - x, 3.87],
                            [b - x, 3.87],
                            [b - x, -3.0],
                            [d - x, -3.0],
                            [d - x, 6.95],
                            [c - x, 6.95],
                        ]
                    ),
                    h=1.1,
                )
            ],
            "drw",
            "M4",
            0.2,
            base="59.23 above the desk; the point lies on the rear edge of the face plate, y 5.77",
        ),
        look=dict(type="bezel"),
        material="ABS (est)",
        colour="#2a2a2c",
        finish="matt, as the case",
        detail=["Part of the upper half of the case; listed by itself because the face plate is notched round it."],
        refs=[("M4", "slot and notch"), ("T459", "slot from the rear"), ("T549", "slot from above")],
        build=["Model it in one with the upper half of the case."],
    )
P.part(
    "latch_rim",
    "Rim above the latch bay",
    "bezel",
    dict(
        w=m4(105.38), d=m4(6.6, "from the cut of the face plate to the lip"), h=ph(1.1, "level with the face plate", 0.3, "T454")
    ),
    dims=dict(
        opening_w=m4(102.6),
        opening_d=m4(6.0, "cut of the face plate, centred on its front edge"),
        back_y=m4(292.58),
        lip_y=m4(296.24),
    ),
    profile=sol(
        [
            dict(
                xy=R3(
                    [
                        [101.13 - 151, -3.0],
                        [200.87 - 151, -3.0],
                        [203.99 - 151, 0.3],
                        [201.6 - 151, 0.66],
                        [100.4 - 151, 0.66],
                        [98.01 - 151, 0.3],
                    ]
                ),
                h=1.1,
            )
        ],
        "drw",
        "M4",
        0.2,
        base="59.23 above the desk; the point lies on the front edge of the face plate, y 295.58",
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt, as the case",
    detail=["Part of the upper half of the case; listed by itself because the face plate is cut round it."],
    refs=[("M4", "cut and lip"), ("T454", "bay from above"), ("T549", "straight from above")],
    build=["Model it in one with the upper half of the case."],
)
P.part(
    "catch_tab",
    "Catch for the latch of the lid",
    "other",
    dict(
        w=ph(17.4, "x 127.2 to 144.6", 0.5, "T464+T454"),
        d=ph(3.0, "stands out of the bay wall by 1.6 to 2.3", 0.6, "T464"),
        h=ph(3.7, "z 53.9 to 57.6", 0.4, "T464"),
    ),
    profile=sol(
        [dict(side=[[-1.5, 0], [0.8, 0], [0.8, 1.2], [1.5, 2.7], [-0.8, 3.7], [-1.5, 3.7]], w=17.4)],
        "photo",
        "T464",
        0.5,
        base="53.9 above the desk; the point is y 299.5",
    ),
    look=dict(type="hinge", style="catch"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt",
    detail=[
        "A small fixed nose on the wall of the bay, left of the middle; the slider of the lid grips behind it.",
        "Upright front face, ridge at z 56.6, sloped top.",
    ],
    refs=[("T464", "nose in the bay"), ("T454", "seen from the front"), ("HERO", "the same in the maker picture")],
    build=["Extrude the side outline over 17.4 mm."],
)

# ---- sides --------------------------------------------------------------------------------------------------------------------
VENTS = [(y, 14.8 + 2.97 * k) for y in (177.65, 180.63, 183.61) for k in range(5)] + [(180.63, 11.86), (180.63, 29.67)]
panel = lambda: R3(
    [[-98.9, 13.35], [98.9, 13.35], [98.9, -3.98]]
    + arc(88.97, -3.98, 9.93, 0, -90, 8, 9.37)
    + arc(-88.97, -3.98, 9.93, -90, -180, 8, 9.37)
)  # y down, seen from outside; middle at y 150.8, z 19.28
for s, n, x in (("right", "Right", 287.5), ("left", "Left", 14.4)):
    holes = [disc(2.0, 150.8 - y, 19.28 - z, 14) for y, z in VENTS] if s == "right" else None
    P.part(
        f"side_panel_{s}",
        f"{n} socket panel",
        "panel",
        dict(w=r5(197.8, "from 51.9 to 249.7"), hgt=r5(26.7, "from 5.93 to 32.63"), protrude=est(1.6, "usual wall", 0.6)),
        dims=dict(
            corner_w=r5(9.93),
            corner_h=r5(9.37),
            behind_outer_edge=ph(14.4, "words of the panel fitted at the same time as the camera", 0.4, "T464+T469"),
            **(dict(vent_dia=r5(1.98), vent_count=r5(17), vent_pitch=r5(2.97)) if holes else {}),
        ),
        profile=sol(
            (
                [dict(xy=panel(), h=0.4, colour="#050505"), dict(xy=panel(), holes=holes, h=1.2, at=[0, 0, 0.4])]
                if holes
                else [dict(xy=panel(), h=1.6)]
            ),
            "drw",
            "M5",
            0.2,
            base="1.6 behind the visible face",
        ),
        look=dict(type="plate"),
        material="ABS (est)",
        colour="#2c2d30",
        finish="finer grain than the case, printing white",
        detail=(
            [
                "17 vent holes: three upright rows of 3, 5 and more holes form a slim diamond (5, 7, 5).",
                "Sockets for headphones, line out, power and the power switch.",
            ]
            if holes
            else ["USB socket, gain knob and stereo input at the front end, model name in the middle."]
        )
        + ["Flat field at the bottom of the side recess; a thin dark line runs along its lower edge."],
        refs=[
            ("M5", "outline, printing and sockets"),
            ("T539" if holes else "T544", "straight photo"),
            ("IRIGHT" if holes else "ILEFT", "close-up"),
        ],
        build=["Flat plate with two rounded upper corners."]
        + (["Cut the 17 round holes, black behind them."] if holes else [])
        + ["Print the words."],
        unknown=["whether it is a loose plate or moulded with the case"],
    )
P.part(
    "jack_635",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=r5(11.4), protrude=r5(1.8, tol=0.3)),
    dims=dict(front_dia=r5(10.3), hole_dia=r5(6.39)),
    profile=sol(
        [
            dict(rz=[[0, 0], [5.7, 0], [5.7, 1.1], [5.15, 1.8], [3.3, 1.8], [3.195, 1.65], [3.195, 0.1], [0, 0.1]]),
            dict(cyl=[6.2, 0.06], at=[0, 0, 0.1], colour="#040404"),
        ],
        "drw",
        "M5",
        0.2,
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-6.35-panel",
    refs=[("M5", "three circles"), ("T539", "ring and contacts"), ("IRIGHT", "close-up at an angle")],
    build=["Shared 6.35 mm socket with this plain black ring."],
)
P.part(
    "jack_35",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=r5(7.45), protrude=r5(0.8, tol=0.3)),
    dims=dict(front_dia=r5(6.96), hole_dia=r5(3.47)),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.725, 0], [3.725, 0.5], [3.48, 0.8], [1.8, 0.8], [1.735, 0.7], [1.735, 0.1], [0, 0.1]]),
            dict(cyl=[3.3, 0.06], at=[0, 0, 0.1], colour="#040404"),
        ],
        "drw",
        "M5",
        0.2,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M5", "three circles"), ("T539", "ring and contacts"), ("IRIGHT", "close-up at an angle")],
    build=["Shared 3.5 mm socket with this plain black ring."],
)
P.part(
    "input_jack",
    "Stereo input socket 3.5 mm",
    "socket",
    dict(dia=r5(7.16), protrude=bo(1.0, "edge seen from below", 0.3)),
    dims=dict(ring_dia=r5(4.62), hole_dia=r5(3.62)),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.58, 0], [3.58, 0.7], [3.3, 1.0], [2.31, 1.0], [2.31, 0.8], [1.81, 0.8], [1.81, 0.1], [0, 0.1]]),
            dict(cyl=[3.4, 0.06], at=[0, 0, 0.1], colour="#040404"),
        ],
        "drw",
        "M5",
        0.2,
    ),
    look=dict(type="socket", style="jack_3_5 black"),
    material="black plastic, metal contacts inside",
    colour="#161617",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("M5", "three circles"), ("T544", "ring and contacts"), ("ILEFT", "close-up at an angle")],
    build=["Shared 3.5 mm socket with this plain black ring."],
)
for n, w, c in (("white", "left", "#e9e9e6"), ("red", "right", "#c8262b")):
    P.part(
        f"rca_{n}",
        f"Line out socket, {n}",
        "socket",
        dict(dia=r5(8.95), protrude=r5(6.6, "top view of the side recess and photo from below agree", 0.3)),
        dims=dict(
            rim_dia=r5(8.25),
            insulator_dia=r5(6.26),
            hole_dia=r5(3.98),
            flange_dia=photo(11.5, "T539", "bright ring in the panel behind the barrel", 0.4),
            flange_tabs=photo(4, "T539+IRIGHT", "four short bent tabs", 0),
        ),
        profile=sol(
            [
                dict(
                    rz=[
                        [0, 0],
                        [5.75, 0],
                        [5.75, 0.35],
                        [5.3, 0.6],
                        [4.6, 0.6],
                        [4.475, 1.0],
                        [4.475, 6.2],
                        [4.125, 6.6],
                        [3.13, 6.6],
                        [3.13, 5.9],
                        [0, 5.9],
                    ],
                    colour="#c9c9c6",
                    metal=True,
                )
            ]
            + [
                dict(
                    box=[1.5, 0.9, 0.9],
                    at=[4.75 * math.cos(math.radians(a)), 4.75 * math.sin(math.radians(a)), 0.3],
                    turn=a + 90,
                    colour="#c9c9c6",
                    metal=True,
                )
                for a in (45, 135, 225, 315)
            ]
            + [
                dict(rz=[[1.99, 5.0], [3.13, 5.0], [3.13, 6.35], [2.2, 6.35], [1.99, 6.1], [1.99, 5.0]], colour=c),
                dict(cyl=[3.98, 0.05], at=[0, 0, 5.92], colour="#040404"),
            ],
            "drw",
            "M5",
            0.3,
        ),
        look=dict(type="socket", style=f"rca_{n}"),
        material="nickel-plated steel, plastic ring",
        colour="#c9c9c6",
        finish="bright metal; the ring round the hole is " + n,
        standard="rca-panel-jack",
        refs=[
            ("M5", "four circles"),
            ("T539", "barrel, ring and bright flange with four tabs"),
            ("IRIGHT", "close-up at an angle"),
            ("T554", "length seen from below"),
        ],
        build=["Shared RCA socket without nut; bright flange with four small tabs behind it.", f"Insulator ring {n}."],
    )
P.part(
    "dc_jack",
    "Power socket 12 V",
    "socket",
    dict(w=r5(9.34), hgt=r5(11.27), protrude=r5(1.3, tol=0.3)),
    dims=dict(hole_dia=r5(5.96), pin_dia=r5(1.98), hole_above_middle=r5(0.99)),
    profile=sol(
        [
            dict(xy=rr(9.34, 11.27, 0.6), holes=[disc(5.96, 0, -0.99)], h=1.3),
            dict(xy=rr(9.0, 10.9, 0.5), h=0.1, colour="#040404"),
            dict(cyl=[1.98, 1.0], at=[0, -0.99, 0.1], colour="#c9c9c6", metal=True),
        ],
        "drw",
        "M5",
        0.2,
    ),
    look=dict(type="socket", style="dc"),
    material="black plastic, metal pin",
    colour="#161617",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("M5", "body, hole and pin"), ("T539", "straight photo"), ("IRIGHT", "close-up at an angle")],
    build=["Shared barrel socket in an upright block, the hole 1 mm above its middle."],
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(w=r5(9.64), hgt=r5(4.94), protrude=bo(4.4, "ribbed knob seen from below", 0.4)),
    dims=dict(
        knob_w=r5(5.1),
        knob_h=r5(3.7),
        travel=r5(4.0, "from the window and the knob: 9.64 less 5.1 less the frame", 0.4),
        frame=photo(0.35, "T539", "bright edge of the metal frame", 0.15),
    ),
    profile=sol(
        [dict(box=[9.64, 4.94, 0.1], colour="#060606")]
        + [
            dict(box=q, at=a, colour="#b9b9b6", metal=True)
            for q, a in (
                ([9.64, 0.35, 0.35], [0, 2.3, 0]),
                ([9.64, 0.35, 0.35], [0, -2.3, 0]),
                ([0.35, 4.94, 0.35], [4.65, 0, 0]),
                ([0.35, 4.94, 0.35], [-4.65, 0, 0]),
            )
        ]
        + [dict(box=[5.1, 3.7, 3.95], r=0.2, at=[1.95, 0, 0.05], colour="#101011")]
        + [dict(box=[0.42, 3.7, 0.45], at=[round(1.95 - 2.2 + 0.88 * k, 3), 0, 3.95], colour="#101011") for k in range(6)],
        "drw",
        "M5",
        0.3,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic knob in a steel frame",
    colour="#101011",
    finish="gloss black, ribbed face",
    detail=["Slide switch in a window; the knob has six upright ribs.", "Shown at ON, as on the photos (the drawing shows OFF)."],
    motion=dict(kind="slide", axis="y", travel_mm=r5(4.0, "window less knob", 0.4), positions=["OFF", "ON"]),
    refs=[
        ("M5", "window and knob at OFF"),
        ("T539", "knob at ON, bright frame"),
        ("IRIGHT", "knob stands out"),
        ("T554", "ribs seen from below"),
    ],
    build=["Dark window with a thin metal frame, block with six ribs."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r5(11.64), hgt=r5(10.29), protrude=bo(1.2, "edge seen from below", 0.3)),
    dims=dict(opening_inner_w=r5(9.28), opening_inner_h=r5(7.69), tongue_w=r5(5.52), tongue_h=r5(3.0)),
    profile=sol(
        [
            dict(
                xy=rr(11.64, 10.29, 0.5),
                holes=[R3([[-4.64, 3.75], [4.64, 3.75], [4.64, -1.9], [2.6, -3.94], [-2.6, -3.94], [-4.64, -1.9]])],
                h=1.2,
            ),
            dict(xy=rr(11.2, 9.9, 0.4), h=0.1, colour="#050505"),
            dict(box=[5.52, 3.0, 0.85], at=[0, -0.12, 0.1], colour="#1d1d1f"),
        ],
        "drw",
        "M5",
        0.2,
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black tongue",
    colour="#c4c4c0",
    finish="plated, bright",
    standard="usb-b-receptacle",
    refs=[("M5", "shell, opening and tongue"), ("T544", "bright shell with black inside"), ("ILEFT", "close-up")],
    build=["Shared USB-B socket; the shell stands out by 1.2 mm."],
)
P.part(
    "gain_knob",
    "GAIN knob",
    "knob",
    dict(dia=r5(5.96, "circle; 5.7 on the photo from below"), protrude=bo(4.9, "seen from below", 0.3)),
    dims=dict(ring_dia=r5(6.96, "opening round the shaft"), groove_w=photo(0.6, "T544", "notch at the edge of the face", 0.3)),
    profile=sol(
        [
            dict(rz=[[0, 0], [2.95, 0], [2.95, 4.4], [2.55, 4.9], [2.3, 4.75], [0, 4.75]]),
            dict(cyl=[6.96, 0.08], colour="#050505"),
        ],
        "drw",
        "M5",
        0.3,
    ),
    look=dict(type="knob", style="fluted"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black, fine ribs",
    motion=dict(kind="rotate", axis="x", range_deg=est(300, "usual small control", 40)),
    refs=[
        ("M5", "two circles"),
        ("T554", "length and ribs seen from below"),
        ("ILEFT", "stands out of the panel"),
        ("T544", "straight photo"),
    ],
    build=["Small ribbed cylinder in its round hole."],
    unknown=["turning range"],
)

# ---- platter --------------------------------------------------------------------------------------------------------------------
PX, PY = m4(102.65, "platter circles"), m4(117.20, "platter circles")
P.part(
    "well_rim",
    "Rim of the platter well",
    "ring",
    dict(dia=ph(176.3, "z 60.4", 0.4), h=est(3.5, "the visible lip is 1.2 high, the rest is hidden", 1)),
    dims=dict(
        inner_dia=ph(173.4, "z 61.5", 0.4),
        lip_above_plate=ph(1.17, tol=0.2),
        opening_dia=ph(177.2, "edge of the face plate", 0.4),
    ),
    profile=dict(
        kind="revolve",
        base="58.0 above the desk",
        rz=[[86.7, 0], [88.15, 0], [88.15, 2.4], [87.9, 2.9], [87.3, 3.35], [86.7, 3.5], [86.7, 0]],
        c="photo",
        src=Q4,
        tol=0.3,
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#1c1c1e",
    finish="satin black, the edge catches the light",
    detail=["A low rounded lip round the platter, 1.2 mm above the face plate; dark gap of 1.4 mm to the platter."],
    refs=[("T509", "lip, gap and platter edge"), ("M4", "circles"), ("BARE", "the same without mat"), ("T454", "front edge")],
    build=["Revolve the profile."],
    unknown=["depth of the well"],
)
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=ph(170.5, "widest edge at z 62.95", 0.3), h=est(5.1, "top at 64.6; the lower edge is hidden in the well", 1)),
    dims=dict(
        ring_outer_dia=ph(168.0),
        ring_inner_dia=ph(165.3),
        edge_z=ph(62.95),
        top_z=ph(64.6),
        mat_floor_z=ph(63.9),
        hub_recess_dia=photo(33.74, "BARE+TL", "round recess in the middle", 0.3),
        hub_recess_depth=est(1.0, "shadow only", 0.5),
        channel_w=photo(6.4, "BARE+TL", "straight channel from the middle to the front", 0.3),
    ),
    profile=sol(
        [
            dict(
                rz=[
                    [0, 0],
                    [84.5, 0],
                    [85.25, 0.7],
                    [85.25, 3.45],
                    [85.1, 4.0],
                    [84.7, 4.6],
                    [84.0, 5.1],
                    [82.65, 5.1],
                    [82.4, 4.4],
                    [0, 4.4],
                ]
            ),
            cut(cyl=[33.74, 3], at=[0, 0, 3.4]),
            cut(box=[6.4, 70, 3], at=[0, 35, 3.4]),
        ],
        "photo",
        Q4,
        0.3,
        base="59.5 above the desk",
    ),
    look=dict(type="turntable_platter"),
    material="plastic or painted metal (not known)",
    colour="#323234",
    finish="satin dark grey",
    detail=[
        "Seven-inch platter without strobe dots. A flat ring 1.35 mm wide surrounds a shallow bed for the mat.",
        "Under the mat: a round recess in the middle and one straight channel from it to the edge.",
        "The older PT01 has a ribbed platter (spare PT0710657); this one is smooth.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("BARE", "bare platter with recess and channel"),
        ("TL", "bare platter straight from above"),
        ("T509", "edge and ring with the mat on"),
        ("M4", "circles"),
    ],
    build=["Revolve the profile, cut the middle recess and the channel."],
    unknown=["underside and belt groove", "material"],
)
P.part(
    "platter_clip",
    "Retaining clip of the platter",
    "ring",
    dict(dia=photo(12.0, "BARE+TL", "bright clip round the spindle", 0.8), h=est(0.8, "usual spring clip", 0.3)),
    dims=dict(inner_dia=ph(6.8, "it grips the spindle")),
    profile=sol(
        [dict(rz=[[3.45, 0], [6.0, 0], [6.0, 0.8], [3.45, 0.8], [3.45, 0]]), cut(box=[5, 5, 4], at=[0, 5.0, -1])],
        "photo",
        "BARE",
        0.6,
        base="63.0 above the desk",
    ),
    look=dict(type="ring"),
    material="spring steel",
    colour="#b8b8ba",
    finish="bright",
    refs=[("BARE", "clip round the spindle"), ("TL", "clip straight from above")],
    build=["Flat ring open on one side. It is hidden once the mat is on."],
    unknown=["exact outline"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(
        dia=ph(164.2, "real mat; the drawing shows a thicker one", 0.4),
        h=ph(1.0, "top at 64.9 on four photos; the drawing has 66.06", 0.2),
    ),
    dims=dict(hole_dia=photo(7.2, "DJ9+T549", "hole just round the spindle", 0.4)),
    profile=sol([dict(xy=disc(164.2, n=96), holes=[disc(7.2, n=24)], h=1.0)], "photo", Q4, 0.3, base="63.9 above the desk"),
    look=dict(type="platter"),
    material="felt",
    colour="#c8242c",
    finish="bright red felt, short fibres stand up at the edge; no printing",
    refs=[("T509", "felt close up"), ("DJ9", "mat drawn off the platter"), ("T549", "straight from above")],
    build=["Flat disc with a hole, fibre noise in the shading."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=ph(6.8, tol=0.2), h=ph(16.1, "top at 79.0; the drawing has 77.37", 0.3)),
    dims=dict(dome_dia=ph(6.06, "small step at z 75.9", 0.2), dome_z=ph(75.9)),
    profile=dict(
        kind="revolve",
        base="62.9 above the desk",
        rz=R3(
            [[0, 0], [3.4, 0], [3.4, 12.75], [3.2, 13.0], [3.03, 13.05]]
            + [[3.03 * math.cos(math.radians(t)), 13.07 + 3.03 * math.sin(math.radians(t))] for t in range(10, 91, 10)]
        ),
        c="photo",
        src=Q4,
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#d6d6d8",
    finish="chrome, mirror",
    refs=[("T509", "chrome pin with its dome"), ("DJ9", "dome close up"), ("M4", "circle")],
    build=["Revolve the profile."],
)
P.part(
    "adapter_seat",
    "Seat of the 45 adapter",
    "ring",
    dict(dia=m4(40.72), h=est(5.7, "floor under the adapter", 1.5)),
    dims=dict(
        opening_dia=m4(40.72, "opening of the face plate"),
        rim_z=ph(59.25, "rim of the case under the plate", 0.3, "T509"),
        hole_dia=photo(38.4, "T509", "the adapter lies in it with a small gap", 0.4),
    ),
    profile=dict(
        kind="revolve",
        base="53.55 above the desk",
        rz=[[0, 0], [20.3, 0], [20.3, 5.7], [19.7, 5.7], [19.2, 5.2], [19.2, 1.0], [0, 1.0]],
        c="photo",
        src="T509+SEAT45",
        tol=1,
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="matt black",
    refs=[
        ("T509", "seat with the adapter"),
        ("SEAT45", "empty seat of the sister unit with a pick under the plate"),
        ("M4", "circles"),
    ],
    build=["Round dish in the upper half of the case."],
    unknown=["depth"],
)
MOON = lambda s: R3([[-14.54, s * 5.89], [14.54, s * 5.89]] + arc(0, 0, 15.69, s * 22.06, s * 157.94, 18))
P.part(
    "adapter",
    "45 rpm adapter",
    "other",
    dict(dia=m4(37.71), h=est(3.5, "seen at an angle on the spare part", 0.8)),
    dims=dict(
        top_dia=m4(35.1),
        top_z=ph(58.5, "top edge, below the face plate", 0.3),
        moon_r=m4(15.69),
        bar_w=m4(11.77, "bar between the two half-moon openings"),
        hole_dia=m4(7.25),
        countersink_dia=m4(9.23),
    ),
    profile=sol(
        [
            dict(xy=disc(37.71, n=64), holes=[MOON(1), MOON(-1), disc(7.25, n=24)], h=2.2),
            dict(rz=[[15.69, 2.2], [18.855, 2.2], [17.55, 3.5], [15.9, 3.5], [15.69, 3.3], [15.69, 2.2]]),
            dict(
                xy=R3([[-14.9, -5.89], [14.9, -5.89], [15.7, 0], [14.9, 5.89], [-14.9, 5.89], [-15.7, 0]]),
                holes=[disc(7.25, n=24)],
                h=1.1,
                at=[0, 0, 2.2],
            ),
            cut(rz=[[0, 2.4], [3.625, 2.4], [4.615, 3.4], [4.615, 5], [0, 5]]),
        ],
        "drw",
        "M4",
        0.3,
        base="55.0 above the desk",
    ),
    look=dict(type="ep_adaptor"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="fine grain, matt",
    detail=["A ring with a flat bar across it; two half-moon openings to lift it out.", "It lies 1.8 mm below the face plate."],
    refs=[("M4", "plan"), ("OADAP", "the piece by itself"), ("T509", "in its seat")],
    build=["Disc with two half-moon openings and a countersunk hole."],
    unknown=["true thickness"],
)
P.part(
    "adapter_post",
    "Post in the 45 adapter",
    "other",
    dict(dia=ph(7.0, tol=0.3, src="T509"), h=est(3.4, "top at 57.9, foot on the floor of the seat", 1)),
    dims=dict(slot_l=m4(6.5), slot_w=ph(0.9, tol=0.2, src="T509")),
    profile=sol(
        [dict(cyl=[7.0, 3.4], bevel=0.3), cut(box=[8, 0.9, 2], at=[0, 0, 2.4])], "photo", "T509", 0.4, base="54.5 above the desk"
    ),
    look=dict(type="spindle"),
    material="ABS (est)",
    colour="#232325",
    finish="matt black",
    refs=[
        ("T509", "slotted post in the middle of the adapter"),
        ("M4", "circle and slot"),
        ("SEAT45", "post without adapter, sister unit"),
    ],
    build=["Short post with a slot from left to right."],
)
PAD4 = [("rl", 28.37, 28.65, 50), ("rr", 176.93, 28.65, -50), ("fl", 28.37, 205.75, -50), ("fr", 176.93, 205.75, 50)]
P.part(
    "pad_frame",
    "Frame of a felt pad",
    "pad",
    dict(w=m4(34.13), d=m4(14.28), h=r5(0.99)),
    dims=dict(corner_r=m4(7.14), slope=m4(1.0)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 0.1], [1.0, 0.99]], c="drw", src="M4+M5", tol=0.2),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="satin black",
    detail=["Long pill with a 45 degree edge; the four pads point to the middle of the platter like spokes."],
    refs=[("M4", "plan and angle"), ("M5", "height"), ("T509", "close-up"), ("CLIP", "close-up")],
    build=["Pill with a bevel."],
)
P.part(
    "pad_felt",
    "Felt of a pad",
    "pad",
    dict(w=m4(28.97), d=m4(9.11), h=ph(1.3, "top at 62.30; about 1 mm stands out", 0.3)),
    dims=dict(corner_r=m4(4.55)),
    profile=dict(kind="inset", inset=[[0, 0], [0, 1.1], [0.3, 1.3]], c="drw", src="M4", tol=0.3, base="61.0 above the desk"),
    look=dict(type="platter"),
    material="felt",
    colour="#c8242c",
    finish="red felt, fibres stand up",
    detail=["They carry a record that is larger than the platter."],
    refs=[("T509", "felt close up"), ("M4", "plan"), ("CLIP", "felt on a used unit")],
    build=["Flat pill, fibre noise in the shading."],
)

# ---- speaker and control strip ---------------------------------------------------------------------------------------------------
GRID = [
    (round(-0.20 + 3.86 * c, 3), round(-0.89 + 4.45 * (k - (n - 1) / 2), 3))
    for c, n in zip(range(-6, 7), (3, 6, 9, 10, 11, 10, 11, 10, 11, 10, 9, 6, 3))
    for k in range(n)
]
P.part(
    "speaker_grille",
    "Speaker grille",
    "grille",
    dict(dia=m4(60.05), h=r5(0.98, "from 60.33 to 61.31")),
    dims=dict(
        flat_dia=m4(57.65),
        hole_dia=photo(3.0, "T482+T464", "round holes", 0.15),
        hole_count=photo(109, "T482+T549", "counted", 0),
        column_pitch=photo(3.86, "T482+T549", None, 0.05),
        row_pitch=photo(4.45, "T482+T549", None, 0.05),
        opening_dia=est(57.0, "hidden under the disc", 2),
    ),
    profile=sol(
        [
            dict(rz=[[27.9, 0], [30.025, 0], [30.025, 0.15], [28.825, 0.98], [27.9, 0.98], [27.9, 0]]),
            dict(xy=disc(56.0, n=72), holes=[disc(3.0, a, b, 14) for a, b in GRID], h=0.98),
        ],
        "drw",
        "M4+M5",
        0.2,
        base="face plate",
    ),
    look=dict(type="grille", style="round holes"),
    material="ABS (est)",
    colour="#242426",
    finish="satin black, fine grain; black behind the holes",
    detail=[
        "109 round holes in 13 upright columns with 3, 6, 9, 10, 11, 10, 11, 10, 11, 10, 9, 6 and 3 holes; neighbours are shifted by half a pitch.",
        "The middle hole lies 0.9 mm behind the middle of the disc.",
        "Low disc with a bevelled edge on the face plate.",
    ],
    refs=[
        ("T482", "holes and bevel"),
        ("M4", "disc from above"),
        ("CLIP", "holes on a used unit"),
        ("T519", "edge at a low angle"),
    ],
    build=["Disc with a bevelled edge.", "Cut the 109 holes from the list, black room behind."],
)
P.part(
    "speaker_cone",
    "Speaker behind the grille",
    "other",
    dict(dia=est(56.0, "fills the opening", 4), h=est(4.0, "only darkness is visible", 3)),
    dims=dict(visible_dia=photo(50.4, "T482+T549", "field of holes", 0.5)),
    profile=dict(
        kind="revolve",
        base="51.5 above the desk",
        rz=[[0, 0], [28.0, 0], [28.0, 4.0], [26.0, 4.0], [12.0, 1.2], [6.0, 1.8], [0, 2.4]],
        c="est",
        src="T482",
        tol=3,
    ),
    look=dict(type="grille"),
    material="paper cone (est)",
    colour="#060607",
    finish="matt black",
    refs=[("T482", "black behind the holes"), ("WIN", "upper half from inside")],
    build=["Plain dark dish under the holes."],
    unknown=["the true speaker: no picture shows it from the front"],
)
SX, SY = 175.81, 272.975
P.part(
    "control_strip",
    "Control strip",
    "plate",
    dict(w=m4(217.04), d=m4(22.11), h=est(1.1, "level with the face plate", 0.4)),
    dims=dict(
        corner_r=m4(11.05),
        border_w=m4(1.33),
        field_w=m4(214.33),
        field_d=m4(19.35),
        field_r=m4(9.67),
        opening_w=ph(217.6, "thin dark gap round it", 0.3, "T482"),
        opening_d=ph(22.7, tol=0.3, src="T482"),
        opening_corner_r=ph(11.35, tol=0.3, src="T482"),
        knob_hole_dia=m4(11.41),
        window_w=m4(11.3),
        window_d=m4(5.0),
        led_hole_dia=m4(2.38),
    ),
    profile=sol(
        [
            dict(
                xy=rr(217.04, 22.11, 11.05, n=12),
                holes=[disc(2.6, 180.58 - SX, 272.96 - SY, 20), rr(11.3, 5.0, 0.4, 201.55 - SX, 272.85 - SY, 4)]
                + [disc(11.41, x - SX, 272.985 - SY, 36) for x in (225.65, 249.46, 273.27)],
                h=1.05,
            ),
            dict(xy=rr(217.04, 22.11, 11.05, n=12), holes=[rr(214.33, 19.35, 9.67, 0, 0, 12)], h=1.1),
        ],
        "drw",
        "M4",
        0.2,
        base="59.23 above the desk",
    ),
    look=dict(type="plate"),
    material="plastic (est)",
    colour="#323336",
    finish="very fine grain, matt; the 1.3 mm border is smooth and catches the light; printing white",
    detail=[
        "A long pill let into the face plate, level with it (within 0.3 mm), a thin dark gap round it.",
        "It carries the lamp, the speed switch and three knobs.",
    ],
    refs=[
        ("T482", "right end with border"),
        ("M4", "outline, holes and printing"),
        ("T454", "whole strip"),
        ("IKNOB", "close-up"),
    ],
    build=[
        "Pill with one long window, one small and three large round holes.",
        "Narrow border with a rounded edge.",
        "White printing from assembly prints.",
    ],
)
P.part(
    "led",
    "Power lamp",
    "led",
    dict(dia=m4(2.38), h=est(0.9, "flush with the strip", 0.4)),
    dims=dict(visible_dia=ph(2.3, tol=0.3, src="T482")),
    profile=dict(
        kind="revolve",
        base="59.45 above the desk",
        rz=[[0, 0], [1.19, 0], [1.19, 0.8], [0.8, 0.95], [0, 1.0]],
        c="drw",
        src="M4",
        tol=0.3,
    ),
    look=dict(type="led", light="#ff3a30"),
    light=dict(colour="#ff3a30", where="whole face, white-hot in the middle"),
    material="clear plastic",
    colour="#ff3a30",
    finish="gloss",
    refs=[("T464", "lit"), ("M4", "circle"), ("HERO", "lit red")],
    build=["Small round lens with a red glow."],
)
P.part(
    "rpm_slot",
    "Slot of the speed switch",
    "bezel",
    dict(w=m4(11.3), d=m4(5.0), h=est(1.0, "dark floor", 0.6)),
    dims=dict(floor_below_strip=est(2.0, "only darkness is visible", 1)),
    look=dict(type="bezel"),
    material="plastic",
    colour="#070707",
    finish="black",
    refs=[("M4", "window"), ("T482", "dark window beside the cap")],
    build=["Dark floor under the window."],
    unknown=["depth"],
)
P.part(
    "rpm_cap",
    "Speed switch, cap",
    "switch",
    dict(w=m4(5.75), d=m4(4.15), h=ph(3.67, "top at 64.0 above the desk", 0.3, "T454+T464")),
    dims=dict(ridges=m4(5), ridge_pitch=m4(0.93), end_h=ph(3.2, "curved top, 63.5 at both ends", 0.3, "T464")),
    profile=sol(
        [
            dict(
                pts=R3(
                    [[-2.875, -2.5], [2.875, -2.5], [2.875, 2.9]]
                    + [
                        q
                        for x in (1.88, 0.93, 0, -0.93, -1.88)
                        for q in ([x + 0.27, 2.9], [x + 0.22, 3.67], [x - 0.22, 3.67], [x - 0.27, 2.9])
                    ]
                    + [[-2.875, 2.9]]
                ),
                d=4.15,
                within=dict(
                    side=R3([[-2.08, -3], [2.08, -3], [2.08, 3.0], [1.3, 3.5], [0, 3.67], [-1.3, 3.5], [-2.08, 3.0]]), w=8
                ),
            )
        ],
        "drw",
        "M4",
        0.3,
        base="strip",
    ),
    look=dict(type="switch", style="slide_3pos", positions=3),
    material="plastic",
    colour="#131314",
    finish="satin black",
    detail=["Low cap with five ridges from front to rear and a curved top.", "Shown at 78 as in the drawing and on the photos."],
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=m4(8.0, "distance of the figures 33 and 78 less the play", 1.5),
        positions=["33", "45", "78"],
    ),
    refs=[("T482", "cap with ridges"), ("M4", "window and cap"), ("IKNOB", "close-up"), ("T464", "height")],
    build=["Block with five ridges, top slightly curved."],
)
KN = [(5.05, 0), (5.21, 0.3), (5.21, 1.03), (4.93, 11.0), (4.86, 11.15), (3.8, 12.0), (0, 12.0)]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=m4(10.42), h=ph(10.97, "top at 71.3 above the desk", 0.25)),
    dims=dict(
        edge_dia=ph(9.86, "at the edge of the bevel, z 70.3", 0.2),
        top_dia=ph(7.6, tol=0.2),
        bevel_h=ph(1.0, tol=0.2),
        pointer_line_w=m4(1.19, "white bar"),
        pointer_line_len=m4(3.64, "from 1 mm beside the middle to the edge of the bevel"),
        flutes=est(60, "fine ribs seen on the spare part", 12),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0]] + [list(q) for q in KN]),
            dict(box=[1.19, 2.8, 0.06], at=[0, -2.4, 12.0], colour="#f2f2f2"),
            dict(side=[[-3.75, 12.06], [-4.78, 11.22], [-4.78, 11.0], [-3.75, 11.8]], w=1.19, colour="#f2f2f2"),
        ],
        "photo",
        Q4,
        0.25,
        base="1.03 below the strip",
    ),
    look=dict(type="knob", style="pointer", cap_color="#1a1a1b", body_color="#0f0f10"),
    material="plastic",
    colour="#0f0f10",
    finish="satin side with fine upright ribs, glossy bevel, fine grained flat top, white pointer",
    detail=[
        "Slim, slightly tapered cylinder; a glossy bevel leads to a flat top.",
        "The white bar starts near the middle and runs over the bevel to the edge.",
        "The maker picture shows silver knobs; the real unit has black ones.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=m4(300, "printed marks from 210 to 150 degrees", 5)),
    refs=[("T482", "three knobs"), ("M4", "circles and pointer"), ("IKNOB", "close-up from above"), ("T454", "height")],
    build=["Revolve the profile, cut the fine ribs into the side.", "White pointer bar on top and bevel."],
)

# ---- scratch switch ----------------------------------------------------------------------------------------------------------------
P.part(
    "scratch_plate",
    "Scratch switch, round plate",
    "plate",
    dict(dia=m4(44.65), h=est(1.0, "usual sheet; its top lies at 60.2", 0.4)),
    dims=dict(
        opening_dia=m4(45.64, "opening of the face plate"),
        top_z=ph(60.2, "just below the face plate", 0.2, "T499+T464"),
        big_seat_dia=m4(5.68),
        small_seat_dia=m4(4.9),
        dot_dia=m4(4.6),
        ring_outer=m4(4.7),
        ring_inner=m4(2.7),
        slot_w=photo(9.0, "DJ14+DJ15", "opening for the switch under the cap", 2),
        slot_l=photo(17.0, "DJ14+DJ15", "opening for the switch under the cap", 3),
    ),
    profile=sol(
        [dict(rz=[[0, 0], [22.325, 0], [22.325, 0.9], [22.2, 1.0], [0, 1.0]])]
        + [
            cut(rz=[[0, -0.2], [1.6, -0.2], [r, 1.0], [r, 2], [0, 2]], at=a)
            for r, a in ((2.84, [0, -18.13, 0]), (2.84, [0, 18.13, 0]), (2.45, [-9.2, 0, 0]), (2.45, [9.2, 0, 0]))
        ],
        "drw",
        "M4",
        0.2,
        base="59.2 above the desk",
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#c02a26",
    finish="red anodised, faint brushing",
    printed=["white dot on the left: sound on or off to this side", "white ring on the right"],
    detail=[
        "The plate can be taken out and put back in eight directions, 45 degrees apart: the ring below it has eight threaded holes.",
        "Drawing, manual and maker picture show the switch moving from left to right; the unit on the shop photos has it turned by 45 degrees.",
    ],
    motion=dict(
        kind="turn by hand after loosening two screws",
        axis="z",
        steps_deg=photo(45, "DJ15", "eight threaded holes in the seat ring", 1),
    ),
    refs=[
        ("M4", "plate, screws and marks"),
        ("T499", "close-up, turned by 45 degrees"),
        ("ISCR", "close-up"),
        ("DJ15", "seat with eight threaded holes"),
        ("BARE", "turned plate"),
    ],
    build=[
        "Thin disc in its round opening with a 0.5 mm gap.",
        "Four countersunk seats.",
        "White dot and white ring from the prints.",
    ],
    unknown=["which way is loud and which is mute: the guide does not say"],
)
LEV = R3(
    [
        [-4.465, 0],
        [4.465, 0],
        [3.155, 13.05],
        [2.95, 13.95],
        [2.45, 14.5],
        [1.7, 14.8],
        [-1.7, 14.8],
        [-2.45, 14.5],
        [-2.95, 13.95],
        [-3.155, 13.05],
    ]
)
P.part(
    "scratch_lever",
    "Scratch switch, cap",
    "lever",
    dict(w=m4(8.93, "at its foot"), d=m4(19.5, "at its foot"), h=ph(17.4, "top at 77.6 above the desk", 0.3, "T464+T469")),
    dims=dict(
        top_w=m4(6.1),
        top_d=m4(18.7),
        foot_z=ph(62.8, "gap to the plate", 0.4, "T499"),
        groove_w=m4(1.98, "groove in both ends and in the top"),
        groove_l=m4(4.5, "on the top"),
        stem_dia=est(5.0, "hidden, the switch lever inside", 2),
    ),
    profile=sol(
        [
            dict(
                pts=LEV,
                d=22,
                at=[0, 0, 2.6],
                within=dict(
                    side=[
                        [-9.75, 2.0],
                        [9.75, 2.0],
                        [9.75, 2.6],
                        [9.35, 16.2],
                        [9.0, 17.4],
                        [-9.0, 17.4],
                        [-9.35, 16.2],
                        [-9.75, 2.6],
                    ],
                    w=20,
                ),
            ),
            cut(box=[1.98, 1.6, 30], at=[0, 9.9, -2]),
            cut(box=[1.98, 1.6, 30], at=[0, -9.9, -2]),
            cut(box=[1.98, 6, 3], at=[0, 8.85, 16.4]),
            cut(box=[1.98, 6, 3], at=[0, -8.85, 16.4]),
            dict(cyl=[5.0, 4.0], at=[0, 0, -0.2], colour="#060606"),
        ],
        "drw",
        "M4",
        0.3,
        base="scratch plate, 60.2 above the desk",
    ),
    look=dict(type="paddle_lever", style="crossfader-type toggle", cap_color="#1a1a1b"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, soft edges",
    detail=[
        "A broad blade that is wider at the foot; it tips to the left and to the right like a crossfader with two ends.",
        "A narrow groove runs down both ends and a short way over the top.",
    ],
    motion=dict(
        kind="tilt",
        axis="y",
        range_deg=est(20, "two end positions seen on the photos", 10),
        positions=["left: white dot", "right: white ring"],
    ),
    refs=[
        ("T499", "close-up"),
        ("M4", "plan with grooves"),
        ("DJ14", "seen from its end"),
        ("DJ6", "switch lifted out"),
        ("HERO", "grooves"),
    ],
    build=[
        "Body shared by the front and the side outline.",
        "Cut the end grooves and the short grooves in the top.",
        "Tip it about its foot for the two positions.",
    ],
    unknown=["angle of the two positions"],
)
cross = lambda w, t, h, z: [cut(box=[w, t, h], at=[0, 0, z]), cut(box=[t, w, h], at=[0, 0, z])]
P.part(
    "scratch_screw",
    "Screw of the scratch plate",
    "screw",
    dict(dia=ph(5.2, "head", 0.3, "T499"), h=est(1.7, "countersunk head with a short piece of the shaft", 0.5)),
    dims=dict(thread=pub(3.0, "M5", "screws have a 3.0 mm diameter"), cross_w=ph(3.2, tol=0.4, src="T499")),
    profile=sol(
        [dict(rz=[[0, 0], [1.5, 0], [1.5, 0.55], [2.6, 1.65], [2.45, 1.7], [0, 1.7]])] + cross(3.2, 0.65, 2, 1.0),
        "photo",
        "T499",
        0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, worn edges show metal",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("T499", "two big heads"), ("ISCR", "close-up"), ("M5", "3.0 mm screws, #5 screwdriver")],
    build=["Countersunk head with a cross recess."],
    unknown=["length"],
)
P.part(
    "scratch_screw_small",
    "Small screw of the scratch switch",
    "screw",
    dict(dia=ph(4.7, "head", 0.3, "T499+DJ15"), h=est(1.6, "countersunk head with a short piece of the shaft", 0.5)),
    dims=dict(cross_w=ph(2.8, tol=0.4, src="T499")),
    profile=sol(
        [dict(rz=[[0, 0], [1.4, 0], [1.4, 0.5], [2.35, 1.5], [2.2, 1.6], [0, 1.6]])] + cross(2.8, 0.6, 2, 0.9),
        "photo",
        "T499",
        0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    standard="screw_countersunk_phillips_iso7046",
    refs=[("T499", "small heads beside the cap"), ("HERO", "both small screws"), ("ISCR", "close-up")],
    build=["Countersunk head with a cross recess."],
    unknown=["length"],
)

# ---- tonearm -------------------------------------------------------------------------------------------------------------------------
AX, AY, TZ = m4(264.38, "middle of the tube and of the base"), m4(58.64, "middle of the base"), r5(79.07, "middle of the tube")
P.part(
    "arm_base",
    "Arm base",
    "tonearm",
    dict(dia=r5(28.41), h=r5(7.41, "from 60.33 to 67.74")),
    dims=dict(edge_dia=r5(26.66, "z 65.29"), top_dia=r5(20.78)),
    profile=dict(
        kind="revolve",
        rz=R3(
            [[0, 0], [14.2, 0], [13.33, 4.96]]
            + [[10.39 + 2.94 * math.cos(math.radians(t)), 4.96 + 2.45 * math.sin(math.radians(t))] for t in range(15, 91, 15)]
            + [[0, 7.41]]
        ),
        c="drw",
        src="M5",
        tol=0.2,
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain",
    detail=["Low round pedestal with a rounded shoulder, a thin dark gap to the face plate."],
    refs=[("M5", "outline from both ends"), ("T534", "pedestal close up"), ("DJ4", "side view"), ("T454", "front")],
    build=["Revolve the profile."],
)
P.part(
    "arm_shaft",
    "Pivot tube of the arm",
    "tonearm",
    dict(
        dia=photo(5.6, "OARM", "brass tube beside the 8.06 mm arm tube", 0.5),
        h=est(12.0, "only the first millimetres above the base are visible; the spare shows about 30", 3),
    ),
    dims=dict(visible_h=r5(2.5, "between the base and the round housing", 0.4)),
    look=dict(type="tonearm"),
    material="brass",
    colour="#b08d4a",
    finish="plain brass, threaded at its lower end",
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "from the clip to the end of the record", 15)),
    refs=[("OARM", "brass tube on the spare arm"), ("ONON", "the same from the side"), ("DJ4", "gap between base and housing")],
    build=["Round brass tube in the middle of the base; the leads run through it."],
    unknown=["true length"],
)
P.part(
    "arm_bracket",
    "Plate under the arm housing",
    "tonearm",
    dict(w=est(14.0, "hidden under the housing", 4), d=r5(24.4, "y 49.7 to 74.1"), h=r5(1.48, "from 68.24 to 69.72")),
    dims=dict(front_y=r5(74.1), rear_y=r5(49.7)),
    profile=sol([dict(xy=rr(14.0, 24.4, 3.0, 0, 3.26), h=1.48)], "drw", "M5", 0.4),
    look=dict(type="tonearm"),
    material="sheet steel (est)",
    colour="#8a8a8c",
    finish="bare metal in the shadow",
    refs=[("M5", "thin plate from both ends"), ("DJ4", "line under the housing"), ("T534", "edge under the housing")],
    build=["Thin plate between base and housing."],
    unknown=["outline from above"],
)
P.part(
    "arm_gimbal",
    "Arm housing (bearing)",
    "tonearm",
    dict(dia=r5(30.76), h=r5(14.24, "from 68.65 to 82.89")),
    dims=dict(
        side_top_z=r5(82.07), boss_w=r5(13.88), boss_out=m4(0.61), boss_r=r5(6.94), screw_hole_dia=r5(4.97), pivot_z=r5(75.16)
    ),
    profile=sol(
        [
            dict(rz=[[0, 1.57], [15.38, 1.57], [15.38, 12.9], [14.9, 13.42], [12, 13.9], [0, 14.24]]),
            dict(pts=R3([[-6.94, 0], [6.94, 0], [6.94, 6.51]] + arc(0, 6.51, 6.94, 0, 180, 14)), d=31.98, turn=90),
            cut(cyl=[4.97, 1.4], at=[14.6, 0, 6.51], axis=[1, 0, 0]),
            cut(cyl=[4.97, 1.4], at=[-14.6, 0, 6.51], axis=[-1, 0, 0]),
        ],
        "drw",
        "M5",
        0.2,
        base="68.65 above the desk",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain",
    detail=["An upright round drum; on its left and right a flat arch-shaped face with the bearing screw in a round hole."],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "from the clip to the end of the record", 15)),
    refs=[
        ("M5", "outline and arch from both ends"),
        ("T534", "arch and screw close up"),
        ("DJ4", "side view"),
        ("T454", "front"),
    ],
    build=["Drum with two flat arches, a round hole in each."],
)
P.part(
    "pivot_screw",
    "Bearing screw",
    "screw",
    dict(dia=r5(2.08), h=est(0.9, "tip of a pointed screw", 0.4)),
    dims=dict(hole_dia=r5(4.97)),
    profile=dict(kind="revolve", rz=[[0, 0], [1.04, 0], [1.04, 0.6], [0.7, 0.85], [0, 0.9]], c="drw", src="M5", tol=0.2),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c9cb",
    finish="bright",
    refs=[("M5", "small circle in the hole"), ("T534", "bright point in the hole"), ("DJ4", "screw in its ring")],
    build=["Small bright cylinder in the hole of the arch."],
    unknown=["slot"],
)
P.part(
    "arm_body",
    "Arm, thick rear part",
    "tonearm",
    dict(w=m4(15.87), d=m4(35.29, "y 41.74 to 77.03"), h=r5(16.31, "from 70.22 to 86.53")),
    dims=dict(waist_w=m4(13.38), waist_y0=m4(45.0), waist_y1=m4(72.0), pivot_z=r5(75.16)),
    profile=sol(
        [
            dict(pts=arch(15.87, 16.31), d=3.3, at=[0, -16.0, 0], round=0.4),
            dict(pts=arch(13.38, 15.06), d=28, at=[0, -0.9, 0]),
            dict(pts=arch(15.87, 16.31), d=4.1, at=[0, 15.0, 0]),
            dict(pts=arch(14.4, 15.58), d=5.03, at=[0, 15.13, 0]),
        ],
        "drw",
        "M4+M5",
        0.3,
        base="70.22 above the desk; the point is y 59.39",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain",
    detail=["Straight sides, half round on top; a thicker collar at each end and a slim waist in the drum between them."],
    motion=dict(kind="rotate", axis="x", range_deg=est(20, "lifting height at the head", 8)),
    refs=[("M4", "from above"), ("M5", "from both ends"), ("T534", "close-up"), ("OARM", "spare arm")],
    build=["Extrude the arch along the arm, three pieces."],
)
P.part(
    "arm_tail",
    "Arm, tail",
    "tonearm",
    dict(w=m4(19.84), d=m4(17.89, "y 23.36 to 41.25"), h=r5(18.29, "from 70.22 to 88.51")),
    dims=dict(chamfer=m4(1.0), slot_l=m4(7.0), slot_w=m4(3.0), neck_w=ph(13.0, "dark gap to the thick part", 1.0, "T459+T534")),
    profile=sol(
        [
            dict(pts=arch(19.84, 18.29), d=15.89, at=[0, 0, 0]),
            dict(pts=move(arch(17.84, 17.29), 0, 0.5), d=17.89),
            dict(pts=arch(13.0, 14.9), d=3.0, at=[0, 9.4, 0], colour="#0c0c0d"),
            cut(xy=rr(7.0, 3.0, 1.45, 0.02, 5.0, 6), h=3, at=[0, 0, 17.2]),
        ],
        "drw",
        "M4+M5",
        0.3,
        base="70.22 above the desk; the point is y 32.305",
    ),
    look=dict(type="counterweight"),
    material="ABS shell with a metal block inside",
    colour="#2b2b2d",
    finish="matt, fine grain",
    detail=[
        "Takes the place of a counterweight: a metal block sits inside (spare MT320160801), the balance is fixed.",
        "Flat rear face with a 1 mm chamfer; a small long hole on top near its front edge.",
    ],
    refs=[("M4", "from above with the long hole"), ("M5", "from both ends"), ("T459", "flat rear face"), ("T534", "close-up")],
    build=["Extrude the arch, chamfer both ends, cut the long hole."],
)
P.part(
    "arm_collar",
    "Arm, collar of the tube",
    "tonearm",
    dict(w=m4(12.4), d=m4(10.2, "y 77.0 to 87.2"), h=r5(12.61, "from 72.19 to 84.80")),
    dims=dict(chamfer=m4(0.9)),
    profile=sol(
        [dict(pts=arch(12.4, 12.61), d=9.3, at=[0, -0.45, 0]), dict(pts=move(arch(10.8, 11.8), 0, 0.4), d=10.2)],
        "drw",
        "M4+M5",
        0.3,
        base="72.19 above the desk; the point is y 82.1",
    ),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain",
    refs=[("M4", "from above"), ("M5", "from both ends"), ("T454", "front"), ("DJ4", "side")],
    build=["Extrude the arch, chamfer its front end."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(
        dia=ph(8.06, "round; section fitted on four photos, the side view draws 7.16", 0.2),
        h=m4(100.4, "visible length, y 87.2 to 187.6"),
    ),
    dims=dict(axis_z=r5(79.07)),
    look=dict(type="tonearm"),
    material="aluminium tube (est)",
    colour="#2e2e30",
    finish="satin black, smoother than the plastic",
    refs=[("M4", "from above"), ("T454", "front"), ("T464", "highlight along it"), ("OARM", "spare arm")],
    build=["Straight round tube along the arm."],
)
P.part(
    "head_collar",
    "Arm, collar at the head",
    "tonearm",
    dict(w=m4(10.08), d=m4(12.4, "y 187.6 to 200"), h=r5(8.17, "from 75.48 to 83.65")),
    dims=dict(top_r=m4(5.04)),
    profile=sol([dict(pts=arch(10.08, 8.17), d=12.4)], "drw", "M4+M5", 0.3, base="75.48 above the desk; the point is y 193.8"),
    look=dict(type="tonearm"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain",
    refs=[("M4", "from above"), ("T519", "close-up"), ("M5", "side"), ("ONON", "spare arm")],
    build=["Extrude the arch; it is one piece with the head."],
)
HEAD = lambda u, v: (
    round(268.3 + 0.90631 * u - 0.42262 * v, 3),
    round(197.2 + 0.42262 * u + 0.90631 * v, 3),
)  # u to the right of the head, v toward its front; it is turned by 25 degrees
P.part(
    "head",
    "Head with finger lift",
    "tonearm",
    dict(w=m4(11.85, "at its rear"), d=ph(41.8, tol=0.4), h=ph(9.7, "from 75.5 to 85.2", 0.4)),
    dims=dict(
        front_w=ph(9.43, tol=0.3),
        hood_front_edge_z=ph(81.6, "lower edge of the front part", 0.5),
        side_wall_l=photo(23.6, "DJ8+IHEAD", "the side is open in front of the lift", 0.8),
        lift_reach=ph(26.8, "from the side of the head", 0.6),
        lift_w=ph(7.0, tol=0.4),
        lift_top_z=ph(91.5, "at the bend", 0.5),
        lift_end_z=ph(90.0, tol=0.5),
        groove_l=ph(5.0, tol=0.6, src="T519+T454"),
        groove_w=ph(1.2, tol=0.3, src="T519+T454"),
        offset_deg=m4(25.0, "against the tube", 0.5),
    ),
    profile=sol(
        [
            dict(xy=[[-5.92, 0], [5.92, 0], [5.28, 23.6], [-5.28, 23.6]], h=9.7, round=0.45),
            dict(xy=[[-5.28, 23.0], [5.28, 23.0], [4.72, 41.8], [-4.72, 41.8]], h=3.6, at=[0, 0, 6.1], round=0.45),
            cut(box=[8.9, 26, 8], at=[0, 14.5, -1.2]),
            cut(box=[1.2, 5.2, 2], r=0.55, at=[0, 39.4, 8.9]),
            dict(
                pts=[[5.0, 0.7], [6.4, 0.7], [6.5, 8.2], [12.7, 13.2], [32.4, 12.6], [32.4, 14.5], [12.2, 16.0], [5.0, 10.0]],
                d=7.0,
                at=[0, 21.2, 0],
                within=dict(
                    xy=R3([[4, 17.7], [28.9, 17.7]] + arc(28.9, 21.2, 3.5, -90, 90, 10) + [[4, 24.7]]), h=30, at=[0, 0, -3]
                ),
            ),
        ],
        "photo",
        Q4,
        0.5,
        base="75.5 above the desk; the point is the middle of its rear edge, y runs to its front",
    ),
    look=dict(type="headshell"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="matt, fine grain, soft edges",
    detail=[
        "Fixed to the arm, turned 25 degrees to the left: this one is no exchangeable shell.",
        "Closed box behind the finger lift; in front of it only a flat hood 3.6 mm thick, so that one sees through between hood and cartridge.",
        "The finger lift is a broad strip: up along the right side, a bend, then flat and rounded at its end.",
        "A short groove in the front edge of the hood shows where the needle is.",
    ],
    refs=[
        ("T519", "whole head from the right"),
        ("IHEAD", "window between hood and cartridge"),
        ("DJ8", "straight from the side"),
        ("M4", "from above"),
        ("OARM", "spare arm"),
    ],
    build=[
        "Tapered box, hollow from below.",
        "Flat hood in front of it with the groove.",
        "Bent strip for the finger lift.",
        "Turn the whole by 25 degrees.",
    ],
    unknown=["inside of the box"],
)
P.part(
    "cartridge",
    "Cartridge",
    "tonearm",
    dict(
        w=photo(8.9, "C549+T519", "against the red part, 8.5 wide", 0.4),
        d=photo(30.0, "DJ8+IHEAD", "pins included", 0.8),
        h=photo(11.2, "DJ8+IHEAD", "black body and its frame", 0.6),
    ),
    dims=dict(
        body_l=photo(26.3, "DJ8", None, 0.6),
        frame_h=photo(3.2, "DJ8+C533", "thin posts at both ends of the window", 0.5),
        pin_l=photo(3.7, "DJ8", None, 0.5),
        pin_dia=photo(1.2, "C548", None, 0.3),
        pins=photo(4, "C548", "two rows of two", 0),
    ),
    profile=sol(
        [
            dict(side=[[13.1, 4.3], [13.0, 4.9], [10.3, 7.6], [-13.2, 7.6], [-13.2, 0.1], [-2.0, 0.1], [-4.2, 4.2]], w=8.9),
            dict(box=[7.6, 1.2, 3.4], at=[0, 9.0, 7.5]),
            dict(box=[7.6, 1.2, 3.4], at=[0, -6.1, 7.5]),
            dict(box=[6.0, 1.4, 0.5], at=[0, 3.4, 7.5]),
        ]
        + [
            dict(cyl=[1.2, 3.9], at=[a, -13.0, b], axis=[0, -1, 0], colour="#c9b27a", metal=True)
            for a in (-2.0, 2.0)
            for b in (1.6, 3.6)
        ],
        "photo",
        "DJ8+IHEAD",
        0.5,
        base="71.4 above the desk; the point is the middle of the body",
    ),
    look=dict(type="headshell", style="cartridge"),
    material="plastic, gilt pins",
    colour="#0e0e0f",
    finish="semi-gloss black",
    detail=[
        "Ceramic cartridge of the CZ-800 kind: a flat black body with a frame on top that snaps into the head.",
        "Four pins at its rear end, two above two.",
    ],
    refs=[
        ("DJ8", "straight from the side"),
        ("C533", "cartridge by itself"),
        ("C548", "four pins"),
        ("C549", "from above"),
        ("IHEAD", "in the head"),
    ],
    build=["Extrude the side outline, add two posts and four pins."],
    unknown=["snap hooks inside the head"],
)
P.part(
    "stylus",
    "Stylus with its red holder",
    "tonearm",
    dict(
        w=ph(8.47, "front edge in four photos", 0.3),
        d=photo(17.4, "DJ8+T519", None, 0.5),
        h=ph(6.6, "from the tip at 69.0 to 75.6", 0.5),
    ),
    dims=dict(
        front_h=ph(3.4, tol=0.4),
        tip_z=ph(69.0, "arm in its clip", 0.4),
        arm_l=photo(7.0, "DJ8+C551", "thin lever that carries the needle", 1),
    ),
    profile=sol(
        [
            dict(side=[[8.7, 6.6], [8.35, 3.3], [-6.5, 2.4], [-8.7, 6.5]], w=8.47, round=0.25),
            dict(path=[[0, -0.4, 2.7], [0, 3.0, 2.2], [0, 6.4, 1.2]], dia=0.9, colour="#7a1d16"),
            dict(rz=[[0, 0], [0.18, 0.5], [0.25, 1.4], [0, 1.5]], at=[0.1, 5.7, 0], colour="#d8d8d8"),
        ],
        "photo",
        "DJ8+T519",
        0.4,
        base="69.0 above the desk; the point is the middle of the red part",
    ),
    look=dict(type="headshell", style="stylus"),
    material="plastic, sapphire or diamond tip (not known)",
    colour="#d8291f",
    finish="bright red, slightly see-through",
    refs=[
        ("DJ8", "straight from the side"),
        ("T519", "in the head"),
        ("C551", "underside with the needle lever"),
        ("C549", "from above"),
    ],
    build=["Extrude the side outline.", "Thin lever with the needle under its front end."],
    unknown=["tip shape and material"],
)
P.part(
    "head_leads",
    "Leads at the cartridge",
    "cable",
    dict(dia=photo(1.1, "T519+IHEAD", None, 0.3), length=photo(14.0, "IHEAD+DJ8", "from the pins to the rear of the head", 3)),
    dims=dict(sleeve_l=photo(3.0, "IHEAD+DJ8", "metal clips with black sleeves", 1)),
    profile=sol(
        [
            dict(
                path=R3([[a, -1.0, b], [a, -5.0, b + 0.1], [a * 0.8, -9.0, b + 1.8], [a * 0.5, -13.0, b + 3.0]]),
                dia=1.1,
                colour=c,
            )
            for a, b, c in ((-2.0, 1.6, "#e8e8e6"), (2.0, 1.6, "#1a1a1b"), (-2.0, 3.6, "#c8262b"), (2.0, 3.6, "#2a7a3c"))
        ],
        "photo",
        "IHEAD+DJ8",
        1.0,
        base="71.4 above the desk; the point is the rear end of the cartridge",
    ),
    look=dict(type="cable"),
    material="thin stranded wire",
    colour="#1a1a1b",
    finish="matt",
    detail=["Four thin wires on clips; they disappear in the rear of the head."],
    refs=[("IHEAD", "clips and wires"), ("DJ8", "wires behind the cartridge"), ("OARM", "lead of the spare arm")],
    build=["Four thin tubes."],
    unknown=["order of the colours"],
)
P.part(
    "clip_post",
    "Arm clip, post",
    "tonearm",
    dict(w=m4(27.8, "at its foot"), d=m4(15.32, "at its foot"), h=r5(23.97, "highest part at 84.3")),
    dims=dict(
        left_top_z=ph(77.83, tol=0.4),
        right_top_z=ph(79.49, tol=0.4),
        tower_x0=m4(274.8),
        tower_x1=m4(278.4),
        channel_w=ph(8.6, "the tube lies in it", 0.4),
        wall=est(1.3, "left half is hollow", 0.4),
        opening_w=m4(28.3),
        opening_d=m4(15.8),
        opening_corner_r=m4(7.9),
    ),
    profile=sol(
        [
            dict(inset=[[0, 0], [0, 0.3], [1.05, 19.16]], w=27.8, d=15.32, r=7.66),
            dict(
                inset=[[1.0, 17.5], [1.05, 23.6], [1.3, 23.97]],
                w=27.8,
                d=15.32,
                r=7.66,
                within=dict(box=[3.6, 12.4, 30], at=[10.94, 0, 0]),
            ),
            cut(cyl=[8.6, 30], at=[-1.28, 15, 18.74], axis=[0, -1, 0]),
            cut(box=[8.6, 30, 12], at=[-1.28, 0, 18.74]),
            cut(box=[14, 30, 10], at=[-12.3, 0, 17.5]),
            cut(box=[6.4, 9.6, 16], r=3, at=[-8.6, 0, 6.0]),
        ],
        "drw",
        "M4+M5",
        0.5,
        base="face plate",
    ),
    look=dict(type="arm_rest"),
    material="ABS (est)",
    colour="#242426",
    finish="satin black",
    detail=[
        "A pill-shaped post, a little slimmer toward the top, with a round channel for the tube.",
        "Left of the channel it is hollow: the tongue of the lid snaps in there. Right of it a narrow tower carries the hinge.",
    ],
    refs=[
        ("M4", "from above"),
        ("M5", "from both ends"),
        ("CLIP", "empty clip"),
        ("T519", "with the arm in it"),
        ("IHEAD", "edge of the channel"),
    ],
    build=["Tapered pill, tower on the right, round channel, hollow on the left."],
    unknown=["inside of the hollow half"],
)
P.part(
    "clip_lid",
    "Arm clip, lid",
    "tonearm",
    dict(w=m4(21.6), d=m4(11.4), h=r5(2.5, "from 81.8 to 84.3")),
    dims=dict(
        notch_r=m4(4.0, "round notch round the tower"), bevel=m4(0.5), hinge_w=m4(8.0), tongue_l=ph(4.1, tol=0.5, src="T464+T459")
    ),
    profile=sol(
        [
            dict(
                xy=R3(
                    [[10.8, -5.7], [10.8, -4.0]] + arc(10.8, 0, 4.0, 270, 90, 12) + [[10.8, 5.7]] + arc(-5.1, 0, 5.7, 90, 270, 16)
                ),
                h=2.5,
                round=0.45,
            ),
            dict(cyl=[2.2, 11.2], at=[10.2, 5.6, 0.5], axis=[0, -1, 0]),
            dict(box=[4.4, 4.4, 1.5], r=0.6, at=[-11.2, 0, -3.3]),
            dict(box=[1.6, 4.4, 3.6], at=[-9.6, 0, -3.3]),
            dict(box=[1.6, 5.0, 2.6], at=[-5.6, 0, -2.4]),
        ],
        "drw",
        "M4",
        0.5,
        base="81.8 above the desk",
    ),
    look=dict(type="arm_clamp"),
    material="ABS (est)",
    colour="#242426",
    finish="satin black",
    detail=[
        "A flat lid, half round on its left end, that folds over the tube; hinge on the right with a round notch round the tower.",
        "A tongue under the left end is pressed to open it.",
    ],
    motion=dict(kind="rotate", axis="y", range_deg=est(110, "opens to the right", 20), pivot=[274.6, 165.7, 82.9]),
    refs=[("OCLIP", "lid by itself"), ("T519", "closed over the tube"), ("M4", "from above"), ("CLIP", "closed on a used unit")],
    build=["Flat outline with the notch, bevelled.", "Hinge pin on the right, tongue on the left."],
)

# ---- underside, handle, feet -----------------------------------------------------------------------------------------------------
P.part(
    "handle_bar",
    "Handle bar",
    "other",
    dict(dia=bo(11.7, tol=0.3), h=bo(100.4, "between the ends of the hand opening", 0.8)),
    dims=dict(axis_y=bo(13.0, tol=0.4), axis_z=ph(13.05, "rear view", 0.4, "T459")),
    look=dict(type="hinge", style="carrying handle"),
    material="aluminium tube (est)",
    colour="#c8323a",
    finish="red anodised, satin, long highlight",
    detail=["A plain round bar across the hand opening; it does not fold."],
    refs=[("T554", "from below"), ("T459", "from the rear through the opening"), ("DJ3", "rear view"), ("WUND", "at an angle")],
    build=["Straight cylinder from left to right."],
    unknown=["how it is held inside the case"],
)
P.part(
    "handle_cheek",
    "Cheek at the end of the handle bar",
    "other",
    dict(w=bo(2.8, tol=0.6), d=bo(15.0, "dark step beside the bar", 2), h=est(10.0, "only its lower edge is visible", 4)),
    dims=dict(low_z=bo(8.0, tol=1.5)),
    look=dict(type="hinge"),
    material="ABS (est)",
    colour="#1b1b1d",
    finish="matt",
    refs=[("T554", "both ends of the bar"), ("WUND", "at an angle")],
    build=["Small block at each end of the opening; it takes the bar."],
    unknown=["true outline"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=bo(12.3, "base", 0.3), h=est(3.96, "2.96 stands out, about 1 lies in its well", 0.5)),
    dims=dict(contact_dia=bo(9.6), stands_out=r5(2.96)),
    profile=dict(
        kind="revolve",
        base="desk",
        rz=[[0, 0], [4.3, 0], [4.8, 0.25], [5.45, 1.6], [5.75, 2.75], [6.15, 3.2], [6.15, 3.96], [0, 3.96]],
        c="photo",
        src="T554+T539",
        tol=0.3,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt, the contact face slightly glossy",
    refs=[("T554", "four feet from below"), ("M5", "height"), ("T539", "outline from the side"), ("OFEET", "spare feet")],
    build=["Revolve the profile, set it into the round well."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=bo(4.9, "head deep in its well", 0.5), h=est(2.0, "usual pan head", 0.6)),
    dims=dict(head_z=bo(33, "from the size of the head in the photo", 4), cross_w=bo(2.8, tol=0.5)),
    profile=sol(
        [dict(rz=[[0, 0], [2.45, 0], [2.45, 0.9], [1.8, 1.8], [0, 2.0]])] + cross(2.8, 0.6, 2, 1.0), "photo", "T554", 0.5
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8f",
    finish="plain zinc, cross recess",
    standard="screw_pan_phillips_iso7045",
    refs=[("T554", "eight wells with heads"), ("WSCREW", "all eight marked")],
    build=["Pan head with a cross recess, 30 mm deep in the well."],
    unknown=["length and thread"],
)
DX, DY = 151.1, 83.65
lines = lambda L, h=0.25: [
    dict(xy=R3([[x0 - DX, DY - y1], [x1 - DX, DY - y1], [x1 - DX, DY - y0], [x0 - DX, DY - y0]]), h=h, at=[0, 0, 2.5])
    for x0, y0, x1, y1 in L
]
frame = lambda x0, y0, x1, y1, t=0.35: dict(
    xy=R3([[x0 - DX, DY - y1], [x1 - DX, DY - y1], [x1 - DX, DY - y0], [x0 - DX, DY - y0]]),
    holes=[R3([[x0 + t - DX, DY - y1 + t], [x1 - t - DX, DY - y1 + t], [x1 - t - DX, DY - y0 - t], [x0 + t - DX, DY - y0 - t]])],
    h=0.25,
    at=[0, 0, 2.5],
)
P.part(
    "battery_door",
    "Battery door",
    "panel",
    dict(w=bo(69.4), d=bo(73.5), h=est(2.5, "usual wall", 0.6)),
    dims=dict(
        gap=bo(0.4, tol=0.2),
        groove_w=bo(24.7),
        groove_t=bo(1.3),
        relief_h=est(0.25, "thin raised lines", 0.15),
        triangle_w=bo(23.8),
        triangle_h=bo(9.6),
    ),
    profile=sol(
        [dict(box=[69.4, 73.5, 2.5], r=0.6)]
        + [
            frame(x0, y0, x1, y1)
            for x0, x1 in ((120.6, 126.8), (127.6, 134.0))
            for y0, y1 in ((53.7, 66.0), (66.9, 79.0), (80.0, 92.4))
        ]
        + lines([(122.6, 52.6, 124.8, 53.5), (129.7, 52.6, 131.9, 53.5)])
        + [dict(xy=R3([[151.3 - DX, DY - 87.0], [139.2 - DX, DY - 96.6], [163.0 - DX, DY - 96.6]]), h=0.25, at=[0, 0, 2.5])]
        + [cut(box=[24.7, 1.3, 2], r=0.6, at=[151.05 - DX, round(DY - y, 2), 1.7]) for y in (103.9, 107.9, 111.9)],
        "photo",
        "T554",
        0.3,
        base="inner side; it points down",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt, as the case",
    printed=[
        dict(
            text='+ "D" "UM1" 1.5V -',
            how="raised letters along the depth, x 135.4 to 139.4, y 55.3 to 89.5; plus and minus stand in circles of 4.1 mm at y 57.5 and 87.2",
            src="T554",
        )
    ],
    detail=[
        "Pushed toward the front to open: triangle and three finger grooves.",
        "Raised picture of six D cells, two rows of three, poles toward the handle.",
        "Its rear edge follows the bevel of the hand recess.",
    ],
    refs=[
        ("T554", "door in place"),
        ("ODOOR", "door by itself, outer side"),
        ("BELOW", "the opening without door, sister unit"),
        ("M3", "six D cells, poles toward the handle"),
    ],
    build=["Flat plate with a 0.4 mm gap all round.", "Raised cell picture, letters and triangle; three grooves."],
    unknown=["hooks on the inner side"],
)
LX, LY = 151.2, 150.9
lab = lambda x0, y0, x1, y1: [round(v, 2) for v in (x0 - LX, LY - y1, x1 - LX, LY - y0)]
RATE = [
    ("PT01 SCRATCH", 188.8, 140.9, 203.0, 143.8),
    ("DC 12V 500mA", 181.0, 147.7, 203.0, 150.0),
    ("CE, crossed-out bin, RCM and FCC marks", 152.7, 136.8, 174.3, 152.0),
    ("FCC text in five lines", 152.7, 153.3, 203.0, 164.0),
    ("EU address, two lines (not written out here)", 152.7, 165.0, 203.0, 169.3),
    ("CAUTION / RISK OF ELECTRIC SHOCK / DO NOT OPEN, white on black between two warning triangles", 98.7, 132.8, 149.5, 141.2),
    ("WARNING and AVIS lines in English and French", 98.7, 142.5, 149.5, 166.5),
    ("MADE IN CHINA", 104.6, 167.2, 120.0, 169.0),
]
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=bo(108.6), d=bo(38.8), h=est(0.1, "sticker", 0.05)),
    dims=dict(corner_r=bo(1.3), recess_w=bo(109.9), recess_d=bo(40.0)),
    profile=sol(
        [
            dict(xy=rr(108.6, 38.8, 1.3), h=0.1),
            dict(box=[50.8, 8.4, 0.03], at=[round((98.7 + 149.5) / 2 - LX, 2), round(LY - 137.0, 2), 0.1], colour="#141414"),
        ],
        "photo",
        "T554",
        0.3,
        base="floor of its shallow recess; it points down",
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#ececec",
    finish="white, satin, black print",
    printed=[dict(text=t, rect=lab(*q), src="T554") for t, *q in RATE]
    + [dict(text="maker logo: leave blank", rect=lab(177.3, 132.9, 203.2, 137.8), src="T554")],
    detail=[
        "Reads upright when the unit lies on its lid with the handle away from you.",
        "Places are given in the label's own mm from its middle: x to the right of the unit, y toward the rear.",
    ],
    refs=[("T554", "readable, 3000 px"), ("WSCREW", "place on the underside")],
    build=["White sticker with black print; leave the logo blank."],
)
P.part(
    "serial_label",
    "Bar code label",
    "label",
    dict(w=bo(69.7), d=bo(15.5), h=est(0.1, "sticker", 0.05)),
    dims=dict(corner_r=bo(2.0), code_w=bo(64.0, tol=1), code_h=bo(8.5, tol=1)),
    profile=sol(
        [dict(xy=rr(69.7, 15.5, 2.0), h=0.1)]
        + [
            dict(box=[w, 8.0, 0.03], at=[x, -1.8 + 3.6 * 0 + 1.8, 0.1], colour="#141414")
            for x, w in (
                (-31, 0.6),
                (-29.6, 0.3),
                (-28, 0.9),
                (-26.2, 0.3),
                (-24.9, 0.6),
                (-23, 0.3),
                (-21.4, 0.9),
                (-19.6, 0.3),
                (-18, 0.6),
                (-16.2, 0.3),
                (-14.8, 0.9),
                (-13, 0.3),
                (-11.3, 0.6),
                (-9.8, 0.3),
                (-8, 0.9),
                (-6.2, 0.3),
                (-4.6, 0.6),
                (-3, 0.3),
                (-1.3, 0.9),
                (0.5, 0.3),
                (2, 0.6),
                (3.7, 0.3),
                (5.3, 0.9),
                (7, 0.3),
                (8.7, 0.6),
                (10.3, 0.3),
                (12, 0.9),
                (13.8, 0.3),
                (15.3, 0.6),
                (17, 0.3),
                (18.6, 0.9),
                (20.4, 0.3),
                (22, 0.6),
                (23.6, 0.3),
                (25.3, 0.9),
                (27, 0.3),
                (28.6, 0.6),
                (30.2, 0.3),
                (31.4, 0.6),
            )
        ],
        "photo",
        "T554",
        0.4,
        base="underside of the case; it points down",
    ),
    look=dict(type="label"),
    material="printed film",
    colour="#f0f0f0",
    finish="white, satin, black print",
    printed=["bar code with a row of figures below it (left out on purpose)"],
    refs=[("T554", "under the rating label"), ("WSCREW", "place on the underside")],
    build=["White sticker with a made-up bar code."],
)

# ---- lid and loose pieces -----------------------------------------------------------------------------------------------------------
zl = lambda z: round(z - 58.4, 3)
TOP_LID = R3(
    [[0, 0], [1.1, 32.7]]
    + [[12.1 - 11.0 * math.cos(math.radians(t)), 32.7 + 11.0 * math.sin(math.radians(t))] for t in range(15, 91, 15)]
)
P.part(
    "lid",
    "Lid",
    "other",
    dict(w=cl(302.0, "level with the case", 0.8), d=cl(301.6, tol=0.8), h=cl(43.7, "from 58.4 to 102.1", 0.6)),
    dims=dict(
        edge_r=cl(11.0, "round between wall and top"),
        field_dia=cl(232.3),
        field_slope_w=cl(2.8, tol=0.5),
        field_depth=cl(2.8, tol=0.5),
        field_x=cl(151.0),
        field_y=cl(141.5),
        bay_x0=cl(98.4),
        bay_x1=cl(203.6),
        bay_rear_y=cl(275.8),
        bay_corner_r=cl(11),
        bay_depth=cl(2.8, tol=0.5),
        pad_top_z=cl(78.4),
        rail_z0=cl(57.0),
        rail_z1=cl(61.0),
        wall=est(2.3, "usual wall of a moulded cover", 0.7),
        corner_r=m4(28.4),
    ),
    profile=sol(
        [dict(inset=TOP_LID, w=302.0, d=301.62, r=28.4)]
        + [
            dict(
                side=R3([[y - CY, zl(z)] for y, z in ((290, 58.4), (304.2, 58.4), (303.7, 75.6), (301.0, 78.4), (290, 78.4))]),
                w=21.7,
                at=A((a + d) / 2, CY),
                within=dict(
                    xy=R3(
                        [
                            [a - CX - 6, 145.0],
                            [a - CX, 150.81],
                            [b - CX, 153.95],
                            [c - CX, 153.95],
                            [d - CX, 150.81],
                            [d - CX + 6, 145.0],
                        ]
                    ),
                    h=60,
                    at=[0, 0, -2],
                ),
            )
            for a, b, c, d in PADS
        ]
        + [
            cut(rz=[[0, zl(99.3)], [113.35, zl(99.3)], [116.15, zl(102.1)], [116.15, 60], [0, 60]], at=A(151.0, 141.5)),
            cut(inset=[[2.8, zl(99.3)], [0, zl(102.1)], [0, 60]], w=105.2, d=60, r=11, at=A(151.0, 305.8)),
            cut(
                xy=R3(
                    [
                        [97.5 - CX, 154.5],
                        [100.7 - CX, 150.6],
                        [103.4 - CX, 147.90],
                        [198.4 - CX, 147.90],
                        [201.3 - CX, 150.6],
                        [204.5 - CX, 154.5],
                    ]
                ),
                h=70,
                at=[0, 0, -2],
            ),
            cut(inset=[[2.3, -5], [2.3, 0], [3.4, 32], [8, 38], [14, 38.6]], w=302.0, d=295.0, r=28.4, at=[0, -3.3, 0]),
        ]
        + [dict(box=[94.1, 3.0, 4.0], at=A(151.95, 300.2, zl(57.0)))]
        + [dict(box=[14.4, 6.0, 5.0], at=A((a + b) / 2, 6.0, -3.2)) for a, b, _, _ in HINGE],
        "photo",
        "T524+SHUT+M4",
        0.8,
        base="58.4 above the desk, the edge that rests on the case",
    ),
    look=dict(type="chassis", style="lid"),
    material="ABS (est)",
    colour="#2a2a2c",
    finish="matt black, same grain as the case; print in the sunk field red",
    printed=[
        dict(text="maker logo in red in the sunk field: leave blank", src="SHUT+ILID"),
        dict(text="PT01 SCRATCH, red, below it", src="SHUT+ILID"),
    ],
    detail=[
        "Lifts off: two hooks at its rear hang in the slots of the case, a slider at the front locks it.",
        "A large round field is sunk into the top by 2.8 mm with a sloped edge.",
        "At the front a flat bay for the slider that also cuts into the top; the two pads of the case go on up to z 78.",
        "Real units carry the red print and this ring; the maker's top picture shows an older version.",
    ],
    motion=dict(
        kind="lift off", hinge_y=m4(6.0, "slots of the case", 1), note="tilt up at the front, then draw out of the two slots"
    ),
    refs=[
        ("T524", "closed unit from the front right, 3000 px"),
        ("SHUT", "closed unit from the front"),
        ("ILID", "from above, red print"),
        ("OLID", "lid by itself"),
        ("RLID", "maker picture from above"),
    ],
    build=[
        "Rounded box with the profile, hollow from below.",
        "Cut the round field with its slope and the front bay.",
        "Add the pads, the rail for the slider and the two hooks.",
        "Leave it off in the normal view (shown = false).",
    ],
    unknown=["inside ribs", "wall thickness"],
)
P.part(
    "lid_slider",
    "Slider of the lid latch",
    "other",
    dict(w=cl(50.3, tol=0.6), d=est(4.6, "from the bay wall to its face at y 303.9", 1), h=cl(17.7, "z 45.9 to 63.6", 0.6)),
    dims=dict(
        grooves=cl(3, tol=0),
        groove_pitch=cl(3.1, tol=0.3),
        groove_l=cl(14.7, tol=0.6),
        triangle_w=cl(5.0, tol=0.5),
        triangle_h=cl(12.0, tol=0.8),
        travel=est(6.0, "to clear the catch", 3),
    ),
    profile=sol(
        [dict(box=[50.3, 4.6, 17.7], r=0.6), cut(box=[52, 3.0, 9.0], at=[0, -2.2, 8.4])]
        + [cut(box=[1.2, 1.2, 14.7], at=[round(x - 150.15, 2), 2.3, 1.0]) for x in (164.1, 167.2, 170.4)]
        + [dict(pts=R3([[127.2 - 150.15, 9.2], [132.2 - 150.15, 15.0], [132.1 - 150.15, 3.0]]), d=0.6, at=[0, 2.3, 0])],
        "photo",
        "T524+OLATCH",
        0.6,
        base="45.9 above the desk; the point is y 301.6",
    ),
    look=dict(type="hinge", style="slide latch"),
    material="ABS (est)",
    colour="#262628",
    finish="satin black",
    printed=[dict(text="OPEN", how="raised letters from x 140.4, middle at z 56.3", src="T524+OLATCH")],
    detail=[
        "Rides on the rail of the lid and grips behind the catch of the case.",
        "Raised triangle that points to the left, the word OPEN, three upright finger grooves.",
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(6.0, "to clear the catch", 3), positions=["shut", "open: to the left"]),
    refs=[
        ("T524", "closed latch"),
        ("OLATCH", "latch cover by itself"),
        ("SHUT2", "low view"),
        ("DJ2", "closed unit from the front"),
    ],
    build=["Flat block that grips the rail.", "Raised triangle and word, three grooves."],
    unknown=["its inner side"],
)
P.part(
    "stylus_guard",
    "Stylus guard",
    "other",
    dict(
        w=photo(9.6, "C550", "just wider than the red part", 0.6),
        d=photo(20.0, "C550", "against the 8.5 mm wide red part", 2),
        h=photo(7.5, "C550", None, 1),
    ),
    dims=dict(wall=est(0.7, "thin moulding", 0.3)),
    profile=sol(
        [dict(box=[9.6, 20.0, 7.5], r=2.0, bevel=0.8, alpha=0.45), cut(box=[8.6, 21, 6.6], r=1.2, at=[0, -1.4, 0.8])],
        "photo",
        "C550",
        1,
    ),
    look=dict(type="headshell", style="stylus guard"),
    material="clear plastic",
    colour="#d9dde0",
    finish="milky, see-through",
    detail=["Slips over the stylus for transport; the guide says to take it off before use."],
    refs=[("C550", "on the cartridge"), ("OARM", "on the spare arm"), ("M4", "take the plastic cover off")],
    build=["Thin open box."],
    unknown=["exact outline"],
)
P.part(
    "usb_cable",
    "USB cable",
    "cable",
    dict(dia=photo(4.8, "T529", "beside the 12 mm wide type A plug", 0.5), length=est(1500, "not published", 500)),
    dims=dict(plug_a_w=photo(12.0, "T529", "standard type A plug", 0.5), coil_w=photo(95, "T529", "as it lies in the box", 15)),
    profile=sol(
        [
            dict(
                path=R3(
                    [
                        [42 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a)), 2.6 + a / 360 * 4.9]
                        for a in range(0, 1081, 20)
                    ]
                ),
                dia=4.8,
            ),
            dict(box=[15.7, 26, 7.5], r=1.5, at=[60, 14, 0]),
            dict(box=[12.0, 14, 4.5], at=[60, 34, 1.5], colour="#c4c4c0", metal=True),
            dict(box=[11.5, 26, 10.5], r=1.5, at=[-60, 6, 0]),
            dict(box=[8.4, 9, 7.7], at=[-60, 23, 1.4], colour="#c4c4c0", metal=True),
        ],
        "photo",
        "T529+IACC",
        5,
    ),
    look=dict(type="cable"),
    material="PVC, plated plugs",
    colour="#161617",
    finish="satin black",
    detail=["Type A to type B, coiled with a tie."],
    refs=[("T529", "coil beside the unit"), ("IACC", "in its bag"), ("M3", "box contents")],
    build=["Coil with one flat and one square plug; lay it beside the unit or leave it out."],
    unknown=["length"],
)
P.part(
    "power_adapter",
    "Power adapter",
    "other",
    dict(
        w=photo(41.0, "T529", "on the same desk as the unit", 4),
        d=photo(66.0, "T529", "on the same desk as the unit", 5),
        h=photo(28.0, "T529", "on the same desk as the unit", 5),
    ),
    dims=dict(cable_dia=photo(3.4, "T529", None, 0.6), plug_dia=photo(5.5, "T529", "barrel", 0.5)),
    profile=sol(
        [
            dict(box=[41.0, 66.0, 28.0], r=4, bevel=1.5),
            dict(cyl=[7, 14], at=[0, 33, 12], axis=[0, 1, 0]),
            dict(cyl=[5, 6], at=[0, 46, 12], axis=[0, 1, 0]),
            dict(path=R3([[0, 50, 12], [0, 62, 6], [10, 76, 2], [40, 84, 2], [80, 70, 2], [96, 40, 2]]), dia=3.4),
            dict(cyl=[9.5, 22], at=[96, 40, 0], axis=[0, -1, 0]),
            dict(cyl=[5.5, 9.5], at=[96, 18, 2], axis=[0, -1, 0], colour="#c4c4c0", metal=True),
        ],
        "photo",
        "T529+IACC",
        6,
    ),
    look=dict(type="other"),
    material="ABS (est)",
    colour="#1b1b1c",
    finish="matt black, ribbed label field",
    detail=["Plug-in adapter 12 V DC 500 mA, centre positive, thin cable and barrel plug.", "The mains plug differs by country."],
    refs=[
        ("T529", "EU version beside the unit"),
        ("IACC", "version with flat pins"),
        ("M18", "12 V DC, 500 mA, centre positive"),
    ],
    build=["Rounded block with a mains plug, thin cable and barrel plug; leave it out in the normal view."],
    unknown=["exact size", "cable length"],
)

# ---- placement: case ------------------------------------------------------------------------------------------------------------------
P.place("case_bottom", "case", m4(151.0), m4(150.81), FOOT)
P.place("case_top", "case.top", m4(151.0), m4(150.81), r5(50.44), parent="case")
P.place("top_cover", "plate", m4(151.0), m4(150.675), ph(59.23, "its top is 60.33", 0.3), parent="case.top")
for i, s in enumerate("lr"):
    P.place(
        f"hinge_frame_{s}",
        f"case.hinge_frame_{s}",
        m4(round(sum(HINGE[i][2:]) / 2, 3)),
        m4(5.77),
        ph(59.23, "top level with the plate", 0.3),
        parent="case.top",
    )
P.place("latch_rim", "case.latch_rim", m4(151.0), m4(295.58), ph(59.23, "top level with the plate", 0.3), parent="case.top")
P.place(
    "catch_tab",
    "case.catch",
    ph(135.9, tol=0.4, src="T464+T454"),
    ph(299.5, tol=0.5, src="T464"),
    ph(53.9, tol=0.4, src="T464"),
    parent="case.top",
)
P.place(
    "side_panel_right",
    "case.panel_right",
    ph(285.9, "its face lies at 287.5", 0.4, "T464"),
    r5(150.8),
    r5(19.28),
    face="right",
    parent="case",
)
P.place(
    "side_panel_left",
    "case.panel_left",
    ph(16.0, "its face lies at 14.4", 0.4, "T469"),
    r5(150.8),
    r5(19.28),
    face="left",
    parent="case",
)
P.place("handle_bar", "handle.bar", bo(100.4), bo(13.0), ph(13.05, tol=0.4, src="T459"), axis=(1, 0, 0), parent="case")
for s, x in (("l", 101.7), ("r", 199.5)):
    P.place("handle_cheek", f"handle.cheek_{s}", bo(x, tol=0.6), bo(14.5, tol=1.5), bo(8.0, tol=1.5), parent="case")
for s, x, y in FEET:
    P.place("foot", f"foot_{s}", bo(x, tol=0.3), r5(y), 0, parent="case")
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case.screw_{i + 1}",
        bo(x),
        bo(y),
        bo(35.0, "its head ends about 30 mm inside", 4),
        face="bottom",
        rot=[20, 65, 10, 40, 75, 30, 50, 5][i],
        parent="case",
    )
P.place(
    "battery_door",
    "battery_door",
    bo(151.1),
    bo(83.65),
    est(5.46, "its outer side is level with the underside", 0.5),
    face="bottom",
    parent="case",
)
P.place(
    "rating_label",
    "label.rating",
    bo(151.2),
    bo(150.9),
    est(3.16, "floor of its shallow recess", 0.1),
    face="bottom",
    parent="case",
)
P.place("serial_label", "label.serial", bo(171.25), bo(179.65), FOOT, face="bottom", parent="case")

# ---- placement: sides -----------------------------------------------------------------------------------------------------------------
side = lambda part, id, y, z, name, s="right", **k: P.put(
    part, id, (r5(y), r5(z)), s, name, face=s, face_x=287.5 if s == "right" else 14.4, **k
)
side("jack_635", "right.headphones_635", 136.90, 21.85, "Headphones 6.35 mm", label="HEADPHONES", manual_ref="4")
side("jack_35", "right.headphones_35", 119.50, 21.85, "Headphones 3.5 mm", manual_ref="4")
side("rca_white", "right.line_out_l", 106.08, 21.85, "Line out, white", label="LINE OUT", manual_ref="3")
side("rca_red", "right.line_out_r", 91.18, 21.85, "Line out, red", manual_ref="3")
side("dc_jack", "right.dc_in", 77.76, 20.865, "Power input 12 V", label="DC12V 500mA", manual_ref="1")
side("power_switch", "right.power", 63.00, 20.37, "Power switch", label="POWER", manual_ref="2")
side("usb_b", "left.usb", 203.66, 21.415, "USB port", "left", label="USB", manual_ref="7")
side("gain_knob", "left.gain", 220.15, 22.31, "Gain", "left", label="GAIN", manual_ref="5")
side("input_jack", "left.stereo_input", 237.05, 22.32, "Stereo input", "left", label="STEREO INPUT", manual_ref="6")

# ---- placement: deck ------------------------------------------------------------------------------------------------------------------
P.place("well_rim", "deck.well_rim", PX, PY, est(58.0, "its lip ends at 61.5", 1), parent="case.top")
P.put(
    "platter",
    "deck.platter",
    (PX, PY),
    "deck",
    "Platter",
    z_base=59.5,
    slipmat=dict(dia=164.2, top_h=4.57, thickness=1.0, color="#c8242c"),
    manual_ref="2",
)
P.place("platter_clip", "deck.platter_clip", PX, PY, est(63.0, "on the floor of the middle recess", 0.5), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", PX, PY, ph(63.9), parent="deck.platter")
P.put("spindle", "deck.spindle", (PX, PY), "deck", "Centre spindle", z_base=62.9)
EX, EY = m4(213.57), m4(77.04)
P.place("adapter_seat", "deck.adapter_seat", EX, EY, est(53.55, "floor not measured", 1.5), parent="case.top")
P.put("adapter", "deck.ep_adaptor", (EX, EY), "deck", "45 rpm adapter", z_base=55.0, h=0.05, manual_ref="6")
P.place("adapter_post", "deck.adapter_post", EX, EY, est(54.5, "its top lies at 57.9", 1), parent="deck.adapter_seat")
for s, x, y, a in PAD4:
    P.place("pad_frame", f"deck.pad_{s}", m4(x), m4(y), H, rot=m4(a, "long axis", 0.5), parent="plate")
    P.place(
        "pad_felt", f"deck.pad_{s}.felt", m4(x), m4(y), ph(61.0, tol=0.3), rot=m4(a, "long axis", 0.5), parent=f"deck.pad_{s}"
    )
P.put("speaker_grille", "deck.speaker", (m4(255.83), m4(217.20)), "deck", "Speaker", manual_ref="10")
P.place("speaker_cone", "deck.speaker.cone", m4(255.83), m4(217.20), est(51.5, "only darkness is visible", 3), parent="case.top")
P.place(
    "control_strip", "strip", m4(SX), m4(SY), ph(59.23, "its top is level with the face plate", 0.3, "T482"), parent="case.top"
)
P.put(
    "led",
    "strip.power_led",
    (m4(180.58), m4(272.96)),
    "strip",
    "Power lamp",
    z_base=59.45,
    label="POWER",
    light_color="#ff3a30",
    manual_ref="1",
)
P.place("rpm_slot", "strip.rpm.slot", m4(201.55), m4(272.85), est(57.0, "dark floor", 1), parent="strip")
P.put("rpm_cap", "strip.rpm", (m4(204.08), m4(272.73)), "strip", "Speed switch", label="RPM", manual_ref="5")
KX = ((225.65, "pitch", "PITCH", "7"), (249.46, "tone", "TONE", "8"), (273.27, "audio", "AUDIO", "9"))
for x, i, t, n in KX:
    P.put("knob", f"strip.{i}", (m4(x), m4(272.985)), "strip", t.capitalize(), z_base=59.3, label=t, manual_ref=n)
QX, QY = m4(37.62), m4(268.01)
P.place("scratch_plate", "scratch.plate", QX, QY, ph(59.2, "its top lies at 60.2", 0.4, "T499"), parent="case.top")
P.put(
    "scratch_lever",
    "scratch.switch",
    (QX, QY),
    "scratch",
    "Scratch switch",
    z_base=60.2,
    orientation="tips left and right",
    manual_ref="11",
)
for n, x, y, a in (("rear", 37.62, 249.88, 25), ("front", 37.62, 286.14, 60)):
    P.place(
        "scratch_screw",
        f"scratch.screw_{n}",
        m4(x),
        m4(y),
        ph(58.45, "head level with the plate", 0.3, "T499"),
        rot=a,
        face="top",
        parent="scratch.plate",
    )
for n, x, y, a in (("left", 28.42, 268.01, 10), ("right", 46.82, 268.01, 40)):
    P.place(
        "scratch_screw_small",
        f"scratch.screw_{n}",
        m4(x),
        m4(y),
        ph(58.55, "head level with the plate", 0.3, "T499"),
        rot=a,
        face="top",
        parent="scratch.plate",
    )

# ---- placement: tonearm, resting in its clip ---------------------------------------------------------------------------------------------
P.place("arm_base", "tonearm.base", AX, AY, H, parent="plate")
P.place("arm_shaft", "tonearm.shaft", AX, AY, est(62.0, "hidden in the base", 3), parent="tonearm.base")
P.place("arm_bracket", "tonearm.bracket", AX, AY, r5(68.24), parent="tonearm.shaft")
P.place("arm_gimbal", "tonearm.gimbal", AX, AY, r5(68.65), parent="tonearm.shaft")
for n, x, f in (("left", 249.75, "left"), ("right", 279.0, "right")):
    P.place(
        "pivot_screw",
        f"tonearm.pivot_screw_{n}",
        m4(x, "in the hole of the arch", 0.5),
        r5(58.64),
        r5(75.16),
        face=f,
        parent="tonearm.gimbal",
    )
P.place("arm_body", "tonearm.body", AX, m4(59.39), r5(70.22), parent="tonearm.gimbal")
P.place("arm_tail", "tonearm.tail", AX, m4(32.305), r5(70.22), parent="tonearm.body")
P.place("arm_collar", "tonearm.collar", AX, m4(82.1), r5(72.19), parent="tonearm.body")
P.place("arm_tube", "tonearm.tube", AX, m4(87.2), TZ, axis=(0, 1, 0), parent="tonearm.body")
P.place("head_collar", "tonearm.head_collar", AX, m4(193.8), r5(75.48), parent="tonearm.tube")
hx, hy = HEAD(0, 0)
P.place("head", "tonearm.head.shell", m4(hx), m4(hy), ph(75.5), rot=m4(25.0, tol=0.5), parent="tonearm.tube")
hx, hy = HEAD(0.2, 31.3)
P.place("cartridge", "tonearm.cartridge", ph(hx), ph(hy), ph(71.4, tol=0.5), rot=m4(25.0, tol=0.5), parent="tonearm.head.shell")
hx, hy = HEAD(0.2, 35.8)
P.place("stylus", "tonearm.stylus", ph(hx), ph(hy), ph(69.0, tol=0.4), rot=m4(25.0, tol=0.5), parent="tonearm.cartridge")
hx, hy = HEAD(0.2, 15.5)
P.place(
    "head_leads",
    "tonearm.leads",
    ph(hx, tol=1),
    ph(hy, tol=1),
    ph(71.4, tol=0.6),
    rot=m4(25.0, tol=0.5),
    parent="tonearm.cartridge",
)
P.place("clip_post", "tonearm.clip.post", m4(265.66), m4(165.37), H, parent="plate")
P.place("clip_lid", "tonearm.clip.lid", m4(264.2), m4(165.7), r5(81.8), parent="tonearm.clip.post")

# ---- tonearm as the studio reads it ------------------------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="M4", **k)
tipx, tipy = 251.07, 234.90
G(
    "tonearm.arm",
    "Tone arm (straight, pre-balanced)",
    "tonearm",
    (AX, AY),
    [
        "tonearm.base",
        "tonearm.shaft",
        "tonearm.bracket",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tail",
        "tonearm.collar",
        "tonearm.tube",
        "tonearm.head_collar",
    ],
    dia=30.76,
    h=28.18,
    manual_ref="3",
    tonearm=dict(
        kind="straight tube, fixed head turned by 25 degrees, pre-balanced, no counterweight",
        pivot=dict(x=264.38, y=58.64),
        effective_length_mm=round(math.hypot(tipx - 264.38, tipy - 58.64), 1),
        offset_angle_deg=25.0,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(264.38 - 102.65, 58.64 - 117.2), 2)),
        rest_stylus=dict(x=tipx, y=tipy),
        arm_axis_h_mm=18.74,
        top_h_mm=28.18,
        tube_dia_mm=8.06,
        tube_path_rest_xy=dict(points=[[264.38, 87.2], [264.38, 187.6]]),
        headshell=dict(
            root_xy=[268.3, 197.2], plate_len_mm=41.8, plate_w_mm=11.85, plate_t_mm=9.7, finger_lift_len_mm=26.8, color="#2b2b2d"
        ),
        arm_rest=dict(x=265.66, y=165.37, h_mm=23.97),
        arm_lift=None,
    ),
)
hx, hy = HEAD(0, 20.9)
G(
    "tonearm.head",
    "Head with cartridge",
    "headshell",
    (ph(hx), ph(hy)),
    ["tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus", "tonearm.leads"],
    w=11.85,
    d=41.8,
    h=24.9,
    rotation_deg=25.0,
    part_of="tonearm.arm",
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (m4(265.66), m4(165.37)),
    ["tonearm.clip.post"],
    w=27.8,
    d=15.32,
    h=23.97,
    manual_ref="4",
)
G(
    "tonearm.clip",
    "Arm clip",
    "arm_clamp",
    (m4(264.2), m4(165.7)),
    ["tonearm.clip.lid"],
    w=21.6,
    d=11.4,
    h=23.97,
    part_of="tonearm.arm_rest",
    manual_ref="4",
)

# ---- placement: loose pieces ---------------------------------------------------------------------------------------------------------------
P.place("lid", "lid", cl(151.0), cl(150.81), cl(58.4), shown=False, note="clipped on for transport; left off in the normal view")
P.place("lid_slider", "lid.slider", cl(150.15), cl(301.6, tol=1), cl(45.9), parent="lid", shown=False)
hx, hy = HEAD(0.2, 38.0)
P.place(
    "stylus_guard",
    "accessory.stylus_guard",
    ph(hx, tol=1),
    ph(hy, tol=1),
    ph(69.0, tol=1),
    rot=25,
    parent="tonearm.cartridge",
    shown=False,
    note="for transport only",
)
P.place("usb_cable", "accessory.usb_cable", 390.0, 90.0, 0, shown=False, note="loose, beside the unit")
P.place("power_adapter", "accessory.power_adapter", 370.0, 220.0, 0, shown=False, note="loose, beside the unit")

# ---- printing --------------------------------------------------------------------------------------------------------------------------------
WHITE, LV = "#ececec", 0.02
say = lambda t, x0, y0, x1, y1, src="M4", **k: P.text(
    t, [x0, y0, x1, y1], src, color=k.pop("color", WHITE), level=k.pop("level", LV), **k
)
P.brand([92.1, 269.4, 131.9, 276.5], "T454", "maker logo on the control strip", level=LV)
say("PT01", 149.6, 271.8, 155.4, 275.3, "T454", note="model name, heavy letters; the drawing has it 4.7 mm further left")
say("SCRATCH", 156.1, 271.8, 166.9, 275.3, "T454", note="model name, thin letters")
say("POWER", 178.51, 266.89, 183.74, 268.87)
say("RPM", 200.22, 266.91, 203.49, 268.86)
say("PITCH", 213.21, 265.38, 217.45, 267.36)
say("TONE", 237.17, 265.53, 240.88, 267.52)
say("AUDIO", 260.62, 265.53, 265.14, 267.52)
for t, a, b in (("33", 196.12, 197.98), ("45", 200.68, 202.54), ("78", 205.21, 206.93)):
    say(t, a, 277.36, b, 279.35)
say("-10%", 217.66, 279.37, 220.16, 280.86)
say("+10%", 230.86, 279.47, 233.62, 280.95)
say("LOW", 241.30, 279.64, 243.68, 281.13)
say("HIGH", 254.80, 279.64, 257.41, 281.13)
say("OFF", 265.89, 279.64, 267.76, 281.13)
for x, i, *_ in KX:
    P.print(
        "printed_ticks",
        [round(x + 0.06 - 7.43, 2), round(272.99 - 7.43, 2), round(x + 0.06 + 7.43, 2), round(272.99 + 6.44, 2)],
        "M4",
        centre=[round(x + 0.06, 2), 272.99],
        r0=5.70,
        r1=7.43,
        marks=[[a, 0.3] for a in (210, 240, 270, 300, 330, 0, 30, 60, 90, 120, 150)],
        color=WHITE,
        level=LV,
        note=f"eleven marks round the {i} knob; degrees from the rear, clockwise",
    )
P.print(
    "printed_dots",
    [19.82, 265.71, 24.42, 270.31],
    "M4",
    points=[[22.12, 268.01]],
    dot_mm=4.6,
    color="#f0f0f0",
    level=-0.02,
    note="white dot on the scratch plate, left of the cap",
)
P.print(
    "printed_arc",
    [50.77, 265.66, 55.47, 270.36],
    "M4",
    centre=[53.12, 268.01],
    r_outer=2.35,
    arcs=[dict(a0=0, a1=360, w0=1.0, w1=1.0)],
    color="#f0f0f0",
    level=-0.02,
    note="white ring on the scratch plate, right of the cap",
)
on = lambda t, y0, z0, y1, z1, s="right", **k: P.text(t, [y0, z0, y1, z1], "M5", face=s, color=k.pop("color", WHITE), **k)
on("POWER", 60.56, 24.29, 65.21, 26.05)
on("OFF", 66.70, 14.31, 68.93, 16.07)
on("ON", 57.30, 14.31, 59.03, 16.07)
on("HEADPHONES", 122.87, 9.38, 133.43, 11.51)
on("LINE OUT", 95.19, 9.38, 102.06, 11.51)
P.brand([210.90, 15.97, 244.91, 21.81], "M5", "maker logo on the right panel", face="right")
on("PT01", 202.31, 16.78, 206.83, 19.5, note="heavy letters")
on("SCRATCH", 192.85, 16.78, 201.55, 19.5, note="thin letters")
P.print(
    "printed_path",
    [123.23, 21.7, 131.18, 22.0],
    "M5",
    face="right",
    points=[[123.23, 21.85], [131.18, 21.85]],
    line_mm=0.3,
    color=WHITE,
    note="line between the two headphone sockets",
)
P.print(
    "printed_path",
    [127.05, 13.10, 127.35, 21.85],
    "M5",
    face="right",
    points=[[127.2, 13.10], [127.2, 21.85]],
    line_mm=0.3,
    color=WHITE,
    note="its stem down to the word",
)
P.print(
    "printed_fill",
    [71.60, 7.85, 83.93, 13.01],
    "M5",
    face="right",
    corner_r=0.1,
    color="#ececea",
    note="white label under the power socket",
)
on("DC12V 500mA", 72.0, 10.62, 83.5, 12.75, color="#161616", note="dark letters on the white label")
P.print(
    "printed_lines",
    [73.9, 8.17, 81.8, 9.87],
    "M5",
    face="right",
    points=[
        [80.6, 9.02, 81.8, 9.02],
        [78.6, 9.02, 80.0, 9.02],
        [75.8, 9.02, 77.6, 9.02],
        [73.9, 9.02, 75.2, 9.02],
        [74.55, 8.4, 74.55, 9.64],
    ],
    line_mm=0.22,
    color="#161616",
    note="sign for centre positive: minus, ring round a dot, plus",
)
P.print(
    "printed_arc",
    [76.75, 8.17, 78.45, 9.87],
    "M5",
    face="right",
    centre=[77.6, 9.02],
    r_outer=0.85,
    arcs=[dict(a0=0, a1=360, w0=0.22, w1=0.22)],
    color="#161616",
    note="ring of the polarity sign",
)
on("USB", 201.87, 11.25, 205.0, 13.38, "left")
on("GAIN", 218.23, 11.25, 221.94, 13.38, "left")
on("STEREO INPUT", 231.63, 11.25, 242.77, 13.38, "left")
P.brand([73.21, 14.3, 129.69, 24.0], "M5", "maker logo on the left panel", face="left")
on("PT01", 147.02, 15.63, 154.53, 20.16, "left", note="heavy letters")
on("SCRATCH", 155.8, 15.63, 170.27, 20.16, "left", note="thin letters")
P.print(
    "printed_path",
    [213.9, 21.0, 226.4, 28.6],
    "M5",
    face="left",
    points=R3([[220.15 + 6.25 * math.cos(math.radians(a)), 22.31 + 6.25 * math.sin(math.radians(a))] for a in range(-6, 187, 8)]),
    line_mm=0.35,
    color=WHITE,
    note="arc over the gain knob",
)
P.print(
    "printed_lines",
    [213.03, 18.21, 227.48, 20.34],
    "M5",
    face="left",
    points=[[213.03, 19.28, 214.5, 19.28], [225.35, 19.28, 227.48, 19.28], [226.42, 18.21, 226.42, 20.34]],
    line_mm=0.3,
    color=WHITE,
    note="minus and plus below the ends of the arc",
)

# ---- pictures and cameras --------------------------------------------------------------------------------------------------------------------
P.camera_file("HERO", "work/cam-hero.json", None, "the arm lies on a record here and the knobs are silver")
P.camera_file("T454", "work/cam-454k.json", None, None)
P.camera_file("T464", "work/cam-464k.json", None, "scratch plate turned by 45 degrees")
P.camera_file("T469", "work/cam-469k.json", None, "scratch plate turned by 45 degrees")
P.camera_file("T459", "work/cam-459k.json", None, None)
P.camera_file("T549", "work/cam-549f11000.json", None, "straight from above")
P.camera_file("TL", "work/cam-tl.json", None, "straight from above, no mat")
P.camera_file("BARE", "work/cam-4cec.json", None, "no mat on the platter, scratch plate turned")

P.gaps = [
    "The unit has no arm lifter, no start button and no strobe light: the platter starts by itself when the arm is moved over the record.",
    "Wall thickness, ribs and the inside of the case were not measured; photos of the opened case (inside view) are linked in images.json.",
    "Depth of the platter well, of the 45 adapter seat, of the speed switch and of the speaker behind its grille are estimates: only darkness is visible.",
    "The lid was measured on one solved photo of the closed unit (+-0.8 mm); its inner side is an estimate.",
    "USB cable and power adapter: sizes from one photo, lengths are not published.",
    "Which end of the scratch switch is loud and which is mute is not said in the guide.",
    "The unit on the shop photos has its scratch plate turned by 45 degrees; the packet shows the position of the drawing and of the maker pictures.",
    "The rating label carries an address and the bar code label a serial number; both are left out on purpose.",
]
P.brief = dict(
    summary="Portable turntable of 302 x 302 mm in matt black with a seven-inch platter, a straight arm with fixed head, a built-in speaker, a red scratch switch at the front left and a red bar in the hand opening at the rear. The clip-on lid is a loose piece.",
    start_from="No finished build is close: take the general belt-drive deck only for the platter and the spindle. Case, face plate, arm, clip and scratch switch follow the profiles here.",
    new_shapes=[
        "Two-part case with a dark seam, a sunk latch bay between two raised pads at the front, long chamfered recesses at both ends and a hand opening that runs through to the underside.",
        "Brushed black face plate with two rear notches and one front cut, level with the rim of the case.",
        "Low plastic tonearm: pedestal, round drum with two flat arches, arch-shaped arm with a block as tail, straight tube, head turned by 25 degrees with an open window and a bent finger lift.",
        "Arm clip: tapered pill post with a folding lid.",
        "Round red plate with a broad black toggle, turnable in steps of 45 degrees.",
        "Four red felt pads round the platter that carry a twelve-inch record.",
        "Lid with a round sunk field and a slide latch.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; it starts when the arm leaves its clip and moves over the record.",
    "The arm turns about its pedestal, the needle is about 177 mm from that point; open the clip first.",
    "The scratch switch tips left and right: one side lets the sound through, the other mutes it.",
    "A twelve-inch record is wider than the platter: it runs above the four pads and covers the 45 adapter.",
]
if __name__ == "__main__":
    P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
