"""CASIO XW-J1 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)

Heights: the drawings were read with the underside at z 3.0 above the desk; the level middle of the top cover is z 37.67."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "casio-xw-j1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M = "manual/7062478.pdf"
SIS = "Vestax Spin2 (sister unit from the same maker, same case and layout, other colours)"
P.source("TOP", M, page=6, title="CASIO XW-J1 user's guide p.6: top view drawing", tag="drw", tol=0.25)
P.source("FRONT_D", M, page=8, title="CASIO XW-J1 user's guide p.8: front view drawing", tag="drw", tol=0.2)
P.source("REAR_D", M, page=8, title="CASIO XW-J1 user's guide p.8: rear view drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=17, title="CASIO XW-J1 user's guide p.17: specifications")
P.source("DO", M, page=7, title="CASIO XW-J1 user's guide p.7: what the controls do")
P.source("FLAT", "bonedo_Casio_XW-1J_01_News.jpg", title="CASIO XW-J1, maker render straight from above", tag="photo", tol=0.5)
P.source("HERO", "casio_j1_mainimg.jpg", title="CASIO XW-J1, maker picture from the front")
P.source("ANGLE", "casio_j1_img01.jpg", title="CASIO XW-J1, maker picture, three-quarter view")
P.source("AF", "audiofanzine_casio-xw-j1-203977.jpg", title="CASIO XW-J1 with a tablet stand behind it")
P.source("SHOW", "futurecdn_496ff9d571b05a328a20e93ca188f548.jpg", title="CASIO XW-J1 on a trade show stand, real photo")
P.source("S_TOP", "digitaldjtips_Spin2_front.jpg", title=f"{SIS}: straight-on top render", tag="photo", tol=0.4)
P.source("S_REAR", "digitaldjtips_spin2_rear.png", title=f"{SIS}: straight rear render", tag="photo", tol=0.6)
P.source("S_KNOBS", "digitaldjtips_essenceofmix.png", title=f"{SIS}: knobs, cross pad and tempo cap close up")
P.source(
    "S_UNDER",
    "yimg_i-img1200x1200-17879125327082indh33331682.jpg",
    title=f"{SIS}: used unit, whole underside",
    tag="photo",
    tol=0.8,
)
P.source("S_LABEL", "yimg_i-img1200x1200-17910889704654lrhglw12172.jpg", title=f"{SIS}: used unit, underside label close up")
P.source(
    "S_END",
    "yimg_i-img1200x1200-17879125325652uc8mcj331682.jpg",
    title=f"{SIS}: used unit, right end at desk level",
    tag="photo",
    tol=1.5,
)
P.source("S_FRONT", "yimg_i-img1200x1200-17879125325388dwhkgi331682.jpg", title=f"{SIS}: used unit, front at desk level")
P.source("S_REARL", "yimg_i-img1200x1200-179108897040934akubz12172.jpg", title=f"{SIS}: used unit, rear, dock cable half")
P.source("S_REARR", "yimg_i-img1200x1200-17910889704304zvz27012172.jpg", title=f"{SIS}: used unit, rear, USB half")
P.source("S_REARM", "yimg_i-img1200x1200-17879125326486skecgv331682.jpg", title=f"{SIS}: used unit, rear sockets in the middle")
P.source(
    "S_CORNER",
    "yimg_i-img1200x1200-17950663573110gkwt0g172872.jpg",
    title=f"{SIS}: used unit, front right corner, left end, rear",
)
P.source("S_LIT", "yimg_i-img1200x1200-17950663571629snyn0a172872.jpg", title=f"{SIS}: used unit, switched on")
P.source("S_LIT2", "yimg_i-img1200x1200-17910889703108bcarm312172.jpg", title=f"{SIS}: used unit, switched on, white one")
P.source(
    "S_BOX",
    "yimg_i-img1200x1200-17910889703383lyxn9112172.jpg",
    title=f"{SIS}: unit with dock cable, USB cable, stand and adaptor",
)
P.source("S_JOG", "yimg_i-img1200x1200-17910889703873olukgp12172.jpg", title=f"{SIS}: used unit, right half from above")
P.source("S_CABLE", "yimg_i-img1200x1200-17950663572861xjtwtr172872.jpg", title=f"{SIS}: cables and adaptor")
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT_D"), P.drawing("work/rear.json", "REAR_D")
t = lambda v, how, tol=0.25: drw(v, "TOP", how, tol)
f = lambda v, how, tol=0.2: drw(v, "FRONT_D", how, tol)
r = lambda v, how, tol=0.2: drw(v, "REAR_D", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(354, "SPEC"), t(242.0, "body outline, without the MASTER LEVEL knob", 0.5)
H, FOOT = f(37.67, "level middle of the top cover"), f(3.0, "underside of the case")
up = lambda z, how, fn=f, tol=0.2: fn(z - 37.67, f"z {z:g} above the desk: {how}", tol)  # height above the top face
P.identity = dict(
    brand="Casio",
    model="XW-J1",
    maker='Casio Computer Co., Ltd., built by Vestax (printed "powered by" on the unit; "Made in Malaysia" on the rear label)',
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2014, "manual dated 26 July 2013, first shown to the public in January 2014", 1),
    status="discontinued",
    colours=["white / silver-white with black controls"],
    naming='Show as "in the style of a 2-channel tablet DJ controller"; never as the maker\'s product.',
    sister="Vestax Spin2",
)
CROWN = [
    [0, 35.77],
    [2.4, 36.08],
    [4.4, 36.38],
    [6.2, 36.6],
    [9, 36.93],
    [11.2, 37.14],
    [14.2, 37.38],
    [17.5, 37.57],
    [21, 37.67],
]  # from the edge in, z above the desk; the same at all four edges
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t(15.2, "corner arc", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(250, "SPEC", "with the MASTER LEVEL knob at the rear"),
        height_mm=pub(47, "SPEC", '"with knobs"'),
        weight_kg=pub(1.45, "SPEC"),
    ),
    measured=dict(
        underside_above_desk_mm=FOOT,
        body_depth_mm=D,
        cover_lower_edge_z_mm=f(31.5, "lower edge of the white cover"),
        case_upper_edge_z_mm=f(30.5, "upper edge of the black case"),
        platter_top_z_mm=f(46.4, "top of the platter plate"),
        highest_point_z_mm=f(54.4, "top of the EQ knobs"),
        crown=dict(
            points=CROWN,
            note="the cover is level in the middle and falls off softly toward all four edges: [mm in from the edge, z above the desk]",
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=20,
        centres_mm=[[40, 34.1], [314, 34.1], [40, 200.1], [314, 200.1]],
        note="round rubber feet on moulded round bases",
    ),
    engine=dict(
        body_color="#101011",
        face_color="#141415",
        top_color="#e9e9ea",
        legend_color="#3a3a3c",
        legend_dim_color="#8a8a8c",
        top_roughness=0.38,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top cover",
        material="ABS (est)",
        finish="white with a silver-pearl shimmer, satin",
        color="#e9e9ea",
        src="FLAT+HERO",
    ),
    dict(part="case", material="ABS (est)", finish="black, fine leather-like grain", color="#111112", src="HERO+S_LABEL"),
    dict(part="platter ring", material="clear acrylic", finish="polished, frosted edge that glows", color="#dfe2ea", src="HERO"),
    dict(
        part="platter plate",
        material="printed metal sheet",
        finish="black gloss, fine silver circles, bright rim",
        color="#0b0b0c",
        src="HERO",
    ),
]
P.specs = dict(
    power="AC adaptor AD-59300S, DC 5.9 V 3 A; or USB 5 V 500 mA",
    power_consumption_w=17,
    weight_kg=1.45,
    connection="captive 30-pin dock cable for iPad/iPhone; USB type B for a computer",
    platter="touch plate, two sensor level knobs at the rear",
    headphones="stereo standard jack, 47 ohm",
)
P.io = [
    dict(panel="rear", what="captive dock cable with a stowing slot", count=1),
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="DC in 5.9 V", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES, 6.35 mm stereo jack", count=1),
]
P.check("depth: drawn body plus the MASTER LEVEL knob seen on the straight top picture (7 mm)", 249, 250, "SPEC", 1)
P.check(
    "platter screws above the desk: mean of six read in four angled pictures (front and rear drawing: 46.6)",
    46.72,
    47,
    "SPEC",
    1.5,
)
P.check('height: drawing, desk to platter screws (the knobs reach 54.4; the maker calls it "with knobs")', 46.6, 47, "SPEC", 1.5)
P.check("body depth on the maker's straight top picture, scaled by the published width of 354", 242.0, 242.0, "FLAT", 0.5)
P.check(
    "body depth plus knob: published 250 less the drawn body leaves 8 mm for the knob; on the picture it stands out 7",
    7.0,
    8.0,
    "FLAT",
    15,
)

# ---- case ----------------------------------------------------------------------------------------------------------------
BASE = 1.5  # the lowest point of the case: the round bases of the feet
z = lambda v: round(v - BASE, 2)
END = [(19, 3.0), (16.6, 3.2), (14.1, 3.7), (11.7, 4.8), (9.6, 6.2), (7.7, 8), (6.1, 10), (4.9, 12.3), (4.2, 14.7), (0.24, 30.5)]
FRO = [(17, 3.0), (12, 3.5), (9.5, 5), (6.8, 8), (4.8, 12), (2.8, 18), (0.2, 30.5)]
REA = [(7, 3.0), (6, 3.5), (4.5, 5), (3, 8), (2.2, 12), (1.7, 18), (0.3, 30.5)]
hw, hd = 177.0, 121.0
ends = [[-hw + i, z(h)] for i, h in END[::-1]] + [[hw - i, z(h)] for i, h in END]
side = [[-hd + i, z(h)] for i, h in REA[::-1]] + [[hd - i, z(h)] for i, h in FRO]
at = lambda L, h: next(a[0] + (b[0] - a[0]) * (h - a[1]) / (b[1] - a[1]) for a, b in zip(L, L[1:]) if a[1] <= h <= b[1])
DR = 2.0  # how deep the rear field is sunk
FLOOR = [
    (8.6, 5),
    (8.4, 6.5),
    (5.0, 28.6),
]  # floor of the front field: [mm in from the front edge, z]; deep under the cover, level with the wall at its lower edge
wallf = [[hd - i, z(h)] for i, h in FLOOR]
wallr = [[-hd + at(REA, h) + DR, z(h)] for h in (5, 6.5, 8, 12, 18, 28.6)]
arc = lambda cx, cz, rad, a0, a1, n=6: [
    [
        round(cx + rad * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        round(cz + rad * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
    ]
    for i in range(n + 1)
]
half = [
    [147.3, z(6.5)],
    [151, z(8.0)],
    [154, z(11)],
    [155.4, z(14.3)],
    [158, z(22)],
    [157.6, z(25.2)],
    [155.6, z(27.4)],
    [152.6, z(28.2)],
]
FIELD = half + [[-x, h] for x, h in half[::-1]]
rr = (
    lambda x0, x1, z0, z1, q: arc(x1 - q, z1 - q, q, 0, 90)
    + arc(x0 + q, z1 - q, q, 90, 180)
    + arc(x0 + q, z0 + q, q, 180, 270)
    + arc(x1 - q, z0 + q, q, 270, 360)
)
FIELDR = rr(27.5 - hw, 326.5 - hw, z(6.4), z(27.5), 6.5)
slot = lambda x, w, h, zc: rr(x - w / 2 - hw, x + w / 2 - hw, z(zc) - h / 2, z(zc) + h / 2, h / 2 - 0.02)
WELLS = [
    (14, 15.6),
    (340, 15.6),
    (14, 121),
    (340, 121),
    (14, 207.4),
    (340, 207.4),
    (244, 31),
    (77.9, 15.8),
    (114.2, 121.3),
    (239.8, 121.3),
    (177, 153.2),
    (123, 217.3),
    (231, 217.3),
]
PINS = [
    (190.5, 38.9),
    (140.4, 39.1),
    (240.6, 69.1),
    (88.8, 69.5),
    (88.8, 28.0),
    (326.8, 172.7),
    (284.6, 172.6),
    (68.8, 171.7),
    (27.8, 171.6),
    (284.9, 206.7),
    (68.4, 205.7),
    (326.7, 219.4),
    (27.4, 217.6),
]
FEET = [(40, 34.1), (314, 34.1), (40, 200.1), (314, 200.1)]
HS = [3.0, 3.2, 3.5, 3.7, 4.8, 5, 6.2, 8, 10, 12, 14.7, 18, 24, 30.5]


def corner(
    turn,
):  # the round plan corner at every height: a prism across the diagonal, one of 14 that together give the 15.2 mm radius
    c, q = math.cos(math.radians(turn)), abs(math.sin(math.radians(turn)))
    reach = lambda h, wall: (hw - at(END, h) - 15.2) * c + (hd - at(wall, h) - 15.2) * q + 15.2
    a, b = (FRO, REA) if turn > 0 else (REA, FRO)  # which wall the right end of this prism looks at
    return dict(
        pts=[[round(reach(h, a), 2), z(h)] for h in HS] + [[round(-reach(h, b), 2), z(h)] for h in HS[::-1]], d=800, turn=turn
    )


ROUND = [corner(g * 11.25) for g in (1, 2, 3, 4, 5, 6, 7, -1, -2, -3, -4, -5, -6, -7)]
shell = [
    dict(inset=[[0, z(3.0)], [0, z(30.5)]], w=354, d=242, r=15.2, within=[dict(pts=ends, d=300), dict(side=side, w=400)] + ROUND),
    dict(pts=FIELD, d=40, at=[0, hd, 0], cut=True),
    dict(pts=FIELDR, d=30, at=[0, -hd, 0], cut=True),
    dict(side=wallf + [[hd - 22, z(28.6)], [hd - 22, z(5)]], w=400, within=dict(pts=FIELD, d=300)),
    dict(side=wallr + [[-hd + 17, z(28.6)], [-hd + 17, z(5)]], w=400, within=dict(pts=FIELDR, d=300)),
    dict(inset=[[0, z(30.0)], [0, z(31.5)]], w=352, d=240, r=14.2),
]
shell += [dict(rz=[[0, 0], [13.5, 0], [15.2, 1.5], [15.2, 2.5], [0, 2.5]], at=[x - hw, y - hd, 0]) for x, y in FEET]
shell += [
    dict(pts=slot(305.28, 28.23, 8.33, 13.85), d=20, at=[0, -hd, 0], cut=True),
    dict(pts=slot(268.65, 37.83, 8.39, 13.85), d=20, at=[0, -hd, 0], cut=True),
]
shell += [
    dict(cyl=[6.7, 22], at=[315.5 - hw, hd - 25, z(17.25)], axis=[0, 1, 0], cut=True),
    dict(cyl=[6.5, 14], at=[136.5 - hw, -hd + 14, z(16.76)], axis=[0, -1, 0], cut=True),
    dict(pts=rr(96.5 - hw - 4.7, 96.5 - hw + 4.7, z(15.65) - 4.4, z(15.65) + 4.4, 0.5), d=26, at=[0, -hd, 0], cut=True),
    dict(pts=rr(68.55 - hw - 2.14, 68.55 - hw + 2.14, z(18.75) - 4.09, z(18.75) + 4.09, 1.2), d=20, at=[0, -hd, 0], cut=True),
]
shell += [dict(cyl=[1.9, 5], at=[x - hw, y - hd, z(3) - 1], cut=True) for x, y in PINS] + [
    dict(cyl=[7, 11], at=[x - hw, y - hd, z(3) - 1], cut=True) for x, y in WELLS
]
P.part(
    "bottom_case",
    "Black case: walls and floor in one",
    "chassis",
    dict(w=W, d=D, h=f(31.5 - 1.5, "bases of the feet to the lower edge of the cover")),
    dims=dict(
        corner_r=t(15.2, "plan corner", 0.3),
        gap_h=f(1.0, "dark joint under the cover, z 30.5 to 31.5"),
        gap_depth=f(1.0, "the case steps in at the joint", 0.3),
        front_field_depth_top=est(4.7, "deep shadow under the upper edge on S_CORNER and HERO", 1.5),
        front_field_depth_bottom=est(0.3, "no step to be seen at the lower edge on S_CORNER", 0.5),
        rear_field_depth=est(DR, "dark step seen at an angle on S_REARR", 1.0),
        front_field_rim_w=f(0.95, "bevel round the front field"),
        rear_field_rim_w=r(3.0, "bevel round the rear field at the ends and the top"),
        screw_well_dia=photo(7.0, "S_UNDER", "mean of 13", 0.5),
        screw_well_depth=est(10, "black in every photo", 4),
        guide_hole_dia=photo(1.9, "S_UNDER", "mean of 13", 0.4),
        foot_base_dia_bottom=f(27.0, "moulded base of the foot"),
        foot_base_dia_top=f(30.4, "moulded base of the foot"),
        foot_base_h=f(1.5, "moulded base of the foot"),
        slot_bevel_w=r(0.77, "edge round both cable slots"),
        slot_depth=est(6, "takes the plug, 6 to 7 mm thick", 2),
        wall=est(2.2, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        what="rounded box cut to the front outline and the end outline, with the plan corner of 15.2 mm kept at every height (the 14 turned prisms); sunk fields in the front and rear wall; heights from the bases of the feet (1.5 mm above the desk)",
        c="drw",
        src="FRONT_D+REAR_D+S_END+S_UNDER",
        tol=0.4,
        solids=shell,
        note="The outline of both ends (from the front) is drawn, +-0.3. The front and rear wall lines (seen from the end) were read on a photo of the sister unit, +-2 mm.",
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#111112",
    finish="black, fine grain; the sunk fields are smoother",
    detail=[
        "The plan corner keeps its radius of about 15 mm all the way down: every level cut through the case is a rounded rectangle.",
        "Boat shape: both ends lean in by 4 mm down to z 14.7 and then curve under in one big round, 19 mm in at the floor.",
        "The front wall leans in more than the rear wall.",
        "A long flat field is sunk into the front wall (x 18.6 to 335.4) and into the rear wall (x 27.5 to 326.5).",
        "Two stadium-shaped slots in the rear wall hold the dock plug and the loop of its cable.",
        "13 deep screw wells and 13 small guide holes in the floor.",
        "No separate bottom plate: floor and walls are one moulding.",
    ],
    refs=[
        ("FRONT_D", "front outline, front field and feet"),
        ("REAR_D", "rear field, slots and feet"),
        ("S_END", "right end"),
        ("S_UNDER", "whole underside"),
        ("HERO", "front wall and grain"),
        ("S_CORNER", "front right corner close up"),
    ],
    build=[
        "Rounded box 354 x 242, corner radius 15.2.",
        "Intersect it with the front outline and the end outline.",
        "Sink the front and rear fields, with the bevel round them.",
        "Step the upper edge in by 1 mm for the dark joint.",
        "Add the four round foot bases; cut wells and guide holes.",
        "Cut the two cable slots.",
    ],
    unknown=["depth of the screw wells", "true depth of the sunk fields", "ribs on the inside"],
)
NOTCH = 6.17
P.part(
    "top_cover",
    "White top cover with its rim",
    "plate",
    dict(w=W, d=D, h=f(NOTCH, "z 31.5 to 37.67")),
    dims=dict(
        corner_r=t(15.2, "plan corner", 0.3),
        rim_h=f(4.27, "upright rim, z 31.5 to 35.77"),
        rim_inner_line=f(35.5, "a fine line runs round the rim just under its upper edge (z)"),
        crown=CROWN,
        wall=est(2.2, "usual wall of a moulded cover", 0.7),
        rear_crease_y0=t(26.44, "soft step across the cover, x 27.4 to 326.6"),
        rear_crease_y1=t(28.38, "soft step"),
        front_crease_y0=t(207.91, "soft step across the cover, x 23.6 to 330.4"),
        front_crease_y1=t(209.85, "soft step"),
        centre_groove_x0=t(176.1, "groove from the badge field to the front step"),
        centre_groove_x1=t(177.9, "groove"),
        groove_depth=est(0.4, "thin soft shadow line on every picture", 0.25),
        strip_frame_outer=[t(83.8, "raised field round each touch strip, width"), t(16.25, "depth")],
        strip_frame_top_z=f(37.7, "flat top of the field round the strips"),
        strip_frame_corner_r=t(5.0, "outer corner", 1),
        gain_boss_dia_top=t(12.85, "small level boss under each GAIN knob"),
        gain_boss_dia_bottom=t(14.35, "boss"),
        cross_opening_w=t(25.98, "cross-shaped opening 0.5 mm larger than the pad all round"),
    ),
    profile=dict(
        kind="outline",
        what="rounded box whose upper edge falls off softly to all four sides; heights from the lower edge of the rim",
        inset=[[0, 0]] + [[i, round(h - 31.5, 2)] for i, h in CROWN],
        c="drw",
        src="FRONT_D+REAR_D+TOP",
        tol=0.2,
        note="hollow from below, wall as given in dims",
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#e9e9ea",
    finish="white with a fine silver-pearl shimmer, satin",
    detail=[
        "Rises softly by 1.9 mm from each edge to the level middle, within 21 mm.",
        "Two soft steps run across it (y 27 and y 209) and part a rear strip and a front strip.",
        "A shallow field with slanted ends at the rear centre carries a partner logo: corners (150, 27), (161, 37.8), (193, 37.8), (204, 28).",
        "A fine groove runs down the middle from that field to the front step.",
        "Each touch strip lies in a level raised field with rounded corners.",
        "Key openings show as a dark line 0.35 to 0.5 mm wide.",
    ],
    refs=[
        ("TOP", "outline, creases and every opening"),
        ("FRONT_D", "rim and crown"),
        ("REAR_D", "crown at the ends and the strip fields"),
        ("FLAT", "colour"),
        ("HERO", "shimmer, steps and rim"),
    ],
    build=[
        "Make the crowned rounded box from the profile and hollow it from below.",
        "Press in the two cross steps, the centre groove and the badge field.",
        "Raise the strip fields and the two GAIN bosses.",
        "Cut one opening for every control from assembly.json; the cross pad needs its own cross-shaped opening.",
    ],
    unknown=["true wall thickness", "depth of the soft steps"],
)
P.part(
    "foot",
    "Rubber foot, round",
    "foot",
    dict(dia=f(20.0, "rubber disc under the base"), h=f(1.5, "rubber disc")),
    dims=dict(top_bevel=est(0.3, "soft edge on the photo", 0.2)),
    look=dict(type="foot"),
    material="rubber",
    colour="#2a2b2d",
    finish="matt",
    refs=[("FRONT_D", "width and height"), ("S_UNDER", "four round feet")],
    build=["Low disc with a small bevel, on the moulded base of the case."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=est(5.5, "must pass the 7 mm well", 0.8), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("S_UNDER", "13 screw wells"), ("S_LABEL", "three wells close up")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["the head itself is too dark to see"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=photo(93.0, "S_UNDER", "label edge", 0.8),
        d=photo(44.3, "S_UNDER", "label edge", 0.8),
        h=est(0.15, "printed sheet", 0.1),
    ),
    look=dict(type="label"),
    material="printed plastic sheet",
    colour="#0c0c0d",
    finish="matt black, white print",
    refs=[("S_UNDER", "place and size"), ("S_LABEL", "print")],
    build=["Thin sheet; blank zones for maker name and approval marks."],
    unknown=["the XW-J1's own label print; seen only on the sister unit"],
)

# ---- platter --------------------------------------------------------------------------------------------------------------
P.part(
    "jog_hub",
    "Platter hub",
    "jog",
    dict(dia=f(54.0, "dark hub in the gap under the ring", 0.6), h=up(40.4, "underside of the ring")),
    look=dict(type="jog_plate"),
    material="plastic (est)",
    colour="#101011",
    finish="matt black",
    refs=[("FRONT_D", "hub line under the ring"), ("S_CORNER", "dark gap under the clear ring")],
    build=["Low black cylinder; the ring floats 2.7 mm above the cover."],
    unknown=["everything below the cover"],
)
P.part(
    "jog_ring",
    "Platter ring, clear",
    "jog",
    dict(dia=t(115.0, "outer circle; front drawing 115.0"), h=f(5.0, "z 40.4 to 45.4")),
    look=dict(
        type="jog_wheel",
        style="jog_compact clear",
        top_finish="clear acrylic",
        top_color="#dfe2ea",
        rim_color="#c9ccdb",
        hub_color="#0b0b0c",
    ),
    dims=dict(top_bevel=f(0.3, "upper edge")),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [57.5, 0], [57.5, 4.7], [57.2, 5.0], [0, 5.0]],
        base="underside of the ring, z 40.4",
        c="drw",
        src="FRONT_D",
        tol=0.2,
    ),
    material="clear acrylic, slightly frosted",
    colour="#d5d8e4",
    finish="polished top, frosted edge with a violet-grey tint",
    light=dict(
        colour="#a9baff",
        where="the whole ring glows, brightest at two sides",
        states=[
            "blue-white: ready, seen on the XW-J1 itself (SHOW)",
            "blue: ready, by the sticker",
            "red: plate touched",
            "white: other colour choice",
        ],
        source="SHOW for the XW-J1; sticker and lit photos of the sister unit (S_LIT, S_LIT2)",
        note="off: clear, pale grey-violet",
    ),
    detail=[
        "Plain round edge, no finger marks.",
        "Faint upright divisions are visible inside the edge.",
        "It stands 6.5 mm wider than the plate all round.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("FRONT_D", "side outline"),
        ("TOP", "outer circle"),
        ("HERO", "clear ring and shadow under it"),
        ("S_CORNER", "ring edge from the side"),
        ("S_LIT", "ring lit"),
    ],
    build=["Clear disc 115 x 5 mm with a 0.3 mm bevel.", "Emissive light from below its edge.", "Black hub under it."],
    unknown=["whether it is a ring or a full disc under the plate"],
)
CIRC = [
    90.2,
    87.1,
    84.0,
    80.9,
    77.8,
    74.6,
    71.5,
    68.4,
    65.3,
    62.2,
    59.1,
    55.9,
    52.8,
]  # read on FLAT, corrected for the platter standing nearer to the lens (0.9 %)
P.part(
    "jog_plate",
    "Platter plate, black",
    "jog",
    dict(dia=t(102.0, "plate edge"), h=f(1.0, "z 45.4 to 46.4")),
    look=dict(type="jog_plate"),
    dims=dict(
        circle_dias=[
            photo(
                c,
                "FLAT",
                "fine silver circle; the drawing shows the same 13 circles 13 % too large, as it does with the print of the screws",
                0.4,
            )
            for c in CIRC
        ],
        black_dia=photo(96.6, "FLAT", "edge of the black print", 0.5),
        circle_line_w=est(0.35, "one pixel on the pictures", 0.15),
        bright_rim_w=photo(2.7, "FLAT", "from the black print to the drawn plate edge", 0.5),
        screw_circle_r=t(13.5, "three screws, 120 degrees apart"),
        logo_gap=[photo(69, "FLAT", "the circles stop for the maker print, x from", 0.7), photo(109.5, "FLAT", "x to", 0.7)],
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [51, 0], [51, 0.8], [50.8, 1.0], [0, 1.0]],
        base="top of the ring, z 45.4",
        c="drw",
        src="FRONT_D",
        tol=0.2,
    ),
    material="metal sheet, printed",
    colour="#0b0b0c",
    finish="black, glossy, 13 fine silver circles and a bright metal rim",
    detail=[
        "13 thin silver circles between 52.8 and 90.2 mm; the middle and the outer 3 mm are plain black.",
        "Touch sensitive: laying a hand on it starts scratching.",
        "The print at the right (x +5 to +45.5 from the centre) is a partner logo: leave it blank.",
    ],
    refs=[
        ("TOP", "plate, circles and screws"),
        ("FLAT", "print and rim"),
        ("HERO", "rim and gloss"),
        ("S_JOG", "the same plate in silver"),
    ],
    build=[
        "Flat disc 1 mm thick.",
        "Bright spun rim 2.7 mm wide round the black print.",
        "Print the 13 circles, leave the logo zone empty.",
        "Three screw holes.",
    ],
    unknown=["how the rim is made"],
)
P.part(
    "jog_screw",
    "Platter screw",
    "screw",
    dict(dia=t(6.0, "head", 0.4), h=f(0.5, "z 46.1 to 46.6", 0.3)),
    look=dict(type="screw"),
    dims=dict(inner_ring_dia=t(4.0, "inner circle")),
    material="steel",
    colour="#bfc1c4",
    finish="bright, cross recess",
    refs=[("TOP", "three places"), ("HERO", "bright cross heads"), ("S_JOG", "close up")],
    build=["Low pan head with a cross recess, half sunk into the plate."],
)

# ---- control pieces ------------------------------------------------------------------------------------------------------
press = dict(kind="press", axis="z", travel_mm=est(0.5, "soft key over a contact", 0.3))
OFFK = "Off, the key is milky white-grey (about #dcdcdd)."


def round_key(id, name, colour, light, where, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=t(8.7, "key circle"), h=up(38.9, "top of the keys in the front and rear drawing")),
        dims=dict(opening_dia=t(9.7, "opening"), top_bevel=f(0.4, "soft shoulder, z 38.5 to 38.9"), **kw.pop("dims", {})),
        look=dict(
            type="button",
            style="rubber lit_full" if light else "rubber",
            hole_dia=9.7,
            cap_color=colour,
            **({"light": light} if light else {}),
        ),
        material="milky plastic (est)",
        colour=colour,
        finish="satin",
        motion=press,
        light=dict(colour=light, where=where, note=OFFK) if light else None,
        detail=kw.pop("detail", []) + ([OFFK] if light else []),
        refs=refs,
        build=["Low cylinder with a soft 0.4 mm shoulder.", "Opening 1 mm larger, dark."],
        **kw,
    )


KR = [("TOP", "circles"), ("FRONT_D", "height"), ("FLAT", "colour off")]
round_key(
    "key_round",
    "Round key (loop, SCRATCH, headphones)",
    "#dcdcdd",
    "#ff5a48",
    "the whole key, warm red",
    KR + [("S_LIT", "lit red"), ("HERO", "key height")],
)
round_key("key_fx_on", "Round key FX ON", "#dcdcdd", "#3f63ff", "the whole key, blue", KR + [("S_LIT", "lit blue")])
round_key("key_sampler", "Round key SAMPLER", "#dcdcdd", "#4fd05a", "the whole key, green", KR + [("S_LIT", "lit green")])
round_key("key_shift", "Round key SHIFT", "#dcdcdd", None, None, KR + [("S_LIT", "stays dark when the unit is on")])
round_key(
    "key_rec",
    "Round key REC with a red dot",
    "#dcdcdd",
    "#ff3030",
    "the edge round the dot glows red",
    KR + [("S_LIT", "lit red")],
    dims=dict(dot_dia=t(4.62, "red dot")),
)
P.part(
    "key_dot",
    "Small round key, tempo - and +",
    "button",
    dict(dia=t(5.82, "key circle"), h=up(38.9, "top of the small keys")),
    dims=dict(opening_dia=t(6.8, "opening"), top_bevel=f(0.6, "domed top", 0.3)),
    look=dict(type="button", style="rubber", cap_color="#17171a", hole_dia=6.8),
    material="black plastic",
    colour="#17171a",
    finish="satin black",
    motion=press,
    detail=["The cover is already 0.4 mm lower here (12 to 24 mm from the end), so more of the key shows."],
    refs=[("TOP", "circles"), ("REAR_D", "height"), ("HERO", "black domed keys")],
    build=["Small cylinder with a domed top."],
)


def rect_key(id, name, w, d, colour, printed, refs, **kw):
    P.part(
        id,
        name,
        "button",
        dict(
            w=t(w, "key"),
            d=t(d, "key"),
            h=up(38.9, "top of the keys in the front and rear drawing"),
            corner_r=t(2.65, "key corner", 0.5),
        ),
        dims=dict(
            opening_w=t(w + 0.8, "opening"),
            opening_d=t(d + 0.8, "opening"),
            opening_corner_r=t(1.45, "opening corner", 0.6),
            top_bevel=f(0.4, "soft shoulder, z 38.5 to 38.9"),
            **kw.pop("dims", {}),
        ),
        look=dict(type="button", style="rubber lit_full", cap_color=colour, light="#ffb83d"),
        material="milky plastic with a printed top (est)",
        colour=colour,
        finish="satin",
        motion=press,
        light=dict(colour="#ffb83d", where="the whole key glows warm yellow, its edge orange; the print stays dark", note=OFFK),
        detail=[OFFK, printed],
        refs=refs,
        build=["Rounded box with a soft 0.4 mm shoulder.", "Print the top.", "Opening 0.4 mm larger all round, dark."],
        **kw,
    )


RR = [("TOP", "plan"), ("FRONT_D", "height"), ("FLAT", "print off"), ("S_LIT", "lit")]
rect_key("key_cue", "Rectangular key (1/8 to 1/2, CUE 1 to 3)", 18.0, 9.0, "#dcdcdd", "Dark grey letters on the white key.", RR)
rect_key(
    "key_play", "PLAY key", 20.0, 11.0, "#dcdcdd", "Dark grey triangle on the white key.", RR + [("HERO", "side of the key")]
)
rect_key(
    "key_trans",
    "Transport key with a dark field (SET, cue play, SYNC)",
    20.0,
    11.0,
    "#dcdcdd",
    "A dark grey field 17.1 x 8.6 mm covers most of the top; letters and sign are left out of it and light up.",
    RR + [("HERO", "white edge round the dark field")],
    dims=dict(field_w=T["F1890"].w, field_d=T["F1890"].h, field_corner_r=t(0.67, "field corner", 0.4)),
)
CROSS = [[round(a - 176.99, 2), round(b - 63.9, 2)] for a, b in simplify(T["F1450"].pts, 0.05)]
P.part(
    "key_cross",
    "Cross pad",
    "button",
    dict(w=t(24.95, "cross"), d=t(24.95, "cross"), h=up(38.9, "top of the keys")),
    dims=dict(
        arm_w=t(7.05, "width of an arm"),
        opening_note_w=t(25.98, "the opening is the same cross, 0.5 mm larger all round"),
        dish_depth=est(0.3, "soft hollow on the arms", 0.2),
    ),
    look=dict(type="button", style="rubber", cap_color="#1b1b1d"),
    profile=dict(kind="outline_xy", what="cross seen from above, pulled up", xy=CROSS, c="drw", src="TOP", tol=0.25),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin black",
    motion=dict(kind="rock to four sides", axis="z", travel_mm=est(0.7, "usual for a cross pad", 0.4)),
    detail=[
        "One piece that rocks to four sides: up, down, load left, load right.",
        "Inner corners are rounded with a radius of about 2.7 mm.",
    ],
    refs=[("TOP", "outline"), ("FLAT", "black cross"), ("HERO", "height"), ("S_KNOBS", "close up")],
    build=["Pull the outline up.", "Round the upper edges 0.4 mm.", "Cut the cross-shaped opening."],
)
kn = lambda L: [[a, round(b - 37.67, 2)] for a, b in L]
EQ = kn(
    [
        [3.0, 37.67],
        [3.0, 38.7],
        [7.3, 38.7],
        [7.07, 40.4],
        [6.3, 41.6],
        [5.6, 42.9],
        [5.2, 44.2],
        [5.05, 49.6],
        [4.78, 53.55],
        [4.5, 53.95],
        [2.5, 54.25],
        [0, 54.4],
    ]
)


def knob(id, name, dot, dotname, refs):
    P.part(
        id,
        name,
        "knob",
        dict(dia=t(14.05, "widest circle"), h=up(54.4, "top of the knob")),
        look=dict(type="knob", style="smooth cap", cap_color="#1a1a1c", body_color="#151517", cap_marker=dot),
        dims=dict(
            opening_dia=t(16.0, "dark well round the knob"),
            skirt_dia_bottom=f(14.6, "lower edge of the skirt"),
            body_dia=f(10.1, "upright part at z 49.6"),
            top_dia=f(9.5, "below the domed top"),
            flat_distance=f(7.9, "across the two flats"),
            flat_z0=r(5.8, "the flats begin 5.8 mm above the cover", 0.8),
            dot_dia=photo(1.3, "FLAT", "dot", 0.5),
            dot_from_centre=t(3.3, "dot centre", 0.3),
            gap_under=f(1.03, "cover to the lower edge"),
        ),
        profile=dict(
            kind="revolve",
            what="flared knob with two upright flats beside the dot; heights from the cover",
            c="drw",
            src="FRONT_D",
            tol=0.2,
            rz=EQ,
            solids=[dict(rz=EQ)]
            + [dict(box=[4, 14, 14], at=[s * (3.95 + 2), 0, 5.8], cut=True) for s in (-1, 1)]
            + [dict(cyl=[1.3, 0.3], at=[0, -3.3, 16.25], colour=dot)],
        ),
        material="hard rubber-like plastic (est)",
        colour="#151517",
        finish="satin black",
        detail=[
            "Bell shape: wide skirt, then a slim upright grip.",
            "Two flats left and right of the dot run from the top down into the skirt and end in a round arch.",
            f"One {dotname} dot at the rear edge of the top is the only pointer.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual pot travel; no end marks are printed", 20)),
        mount="push fit on a pot shaft (est)",
        refs=refs,
        build=["Revolve the profile.", "Cut the two flats with a round lower end.", "Set the coloured dot."],
        unknown=["shaft bore"],
    )


KRF = [
    ("FRONT_D", "side outline"),
    ("REAR_D", "the flats"),
    ("TOP", "plan"),
    ("HERO", "row of knobs"),
    ("S_KNOBS", "the same knob in white, close up"),
]
knob("knob_eq", "EQ and FX PARAM knob, blue-green dot", "#4fb7b0", "blue-green", KRF)
knob("knob_filter", "FILTER knob, orange dot", "#e8642c", "orange", KRF)
GA = kn([[2.5, 37.67], [2.5, 39.7], [4.85, 39.7], [4.75, 41.0], [4.05, 49.9], [3.7, 50.8], [2.6, 51.2], [0, 51.2]])
P.part(
    "knob_gain",
    "GAIN knob, slim",
    "knob",
    dict(dia=f(9.7, "lower edge"), h=up(51.2, "top line")),
    look=dict(type="knob", style="smooth cap", cap_color="#1a1a1c", body_color="#151517"),
    dims=dict(
        opening_dia=t(11.0, "dark well"),
        top_dia=f(8.1, "below the top edge"),
        pointer_w=t(0.95, "ridge from the centre to the rear edge"),
        pointer_len=t(3.1, "ridge"),
        pointer_rises_above_cap=f(0.15, "ridge", 0.1),
        gap_under=f(2.0, "cover to the lower edge"),
    ),
    profile=dict(kind="revolve", rz=GA, base="top cover", c="drw", src="FRONT_D", tol=0.25),
    material="plastic",
    colour="#151517",
    finish="satin black",
    detail=["Stands on a small level boss, 12.9 mm wide.", "A fine ridge on the top is the pointer."],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual pot travel", 20)),
    refs=[
        ("FRONT_D", "side outline"),
        ("TOP", "plan and ridge"),
        ("HERO", "two slim knobs at the rear"),
        ("S_LIT", "the same knob in white"),
    ],
    build=["Revolve the profile.", "Add the pointer ridge."],
    unknown=["shaft bore"],
)
wide = kn(
    [
        [-10.1, 39.9],
        [10.1, 39.9],
        [10.05, 41.0],
        [9.3, 50.6],
        [9.05, 51.2],
        [5, 51.7],
        [0, 51.9],
        [-5, 51.7],
        [-9.05, 51.2],
        [-9.3, 50.6],
        [-10.05, 41.0],
    ]
)
narrow = kn([[-4.88, 39.9], [4.88, 39.9], [4.8, 41.0], [3.7, 51.2], [3.3, 51.9], [-3.3, 51.9], [-3.7, 51.2], [-4.8, 41.0]])
scoop = [[round(x, 2), round(49.9 - 37.67 - 9.6 * (x / 7.5) ** 2, 2)] for x in (-7.5, -6.5, -5.5, -4, -2, 0, 2, 4, 5.5, 6.5, 7.5)]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(cap=dict(w=T["F1441"].w, d=T["F1441"].h, h=up(51.9, "top of the cap"), color="#19191b", finish="satin", line=False)),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=up(39.9, "lower edge"),
        base_w=f(20.2, "lower edge", 0.4),
        top_w=f(18.1, "upper edge"),
        side_base_d=f(9.76, "lower edge"),
        side_top_d=f(7.0, "upper edge"),
        corner_r=t(2.13, "plan corner", 0.3),
        groove_w=t(1.4, "groove along the middle of the top and down both ends"),
        groove_depth=est(0.9, "dark line on HERO and SHOW", 0.4),
        scoop_w=f(15, "arched hollow in both long faces"),
        scoop_top=up(49.9, "top of the arch"),
        scoop_depth=est(1.0, "soft shadow", 0.5),
        stem_w=f(3.4, "stem", 0.4),
    ),
    profile=dict(
        what="cap seen from the front and from the end, with an arched hollow in both long faces; heights from the cover",
        wide=wide,
        narrow=narrow,
        c="drw",
        src="FRONT_D+REAR_D",
        tol=0.25,
        solids=[
            dict(pts=wide, d=12, within=dict(side=narrow, w=30)),
            dict(pts=scoop, d=2.4, at=[0, 5.1, 0], cut=True),
            dict(pts=scoop, d=2.4, at=[0, -5.1, 0], cut=True),
            dict(box=[30, 1.4, 30], at=[0, 0, -5], cut=True),
            dict(pts=[[round(a * 0.91, 2), round(b - (0.9 if b > 5 else 0), 2)] for a, b in wide], d=1.5),
            dict(box=[2.4, 5, 2.4], at=[0, 0, 0]),
        ],
    ),
    material="plastic",
    colour="#19191b",
    finish="satin black, no line",
    detail=[
        "The long faces are hollowed in one wide arch, so the cap looks like a small saddle bag.",
        "A groove 1.4 mm wide runs along the middle of the top and down both ends.",
        "The top is slightly crowned from end to end.",
    ],
    motion=dict(kind="slide", travel_mm=t(45, "scale marks, first to last")),
    refs=[
        ("FRONT_D", "wide face with the arch"),
        ("REAR_D", "cap behind the knobs"),
        ("TOP", "plan"),
        ("HERO", "two caps and the crossfader"),
        ("FLAT", "groove and waist"),
        ("SHOW", "real caps close up"),
    ],
    build=[
        "Intersect the front and end outlines.",
        "Cut the arched hollow into both long faces.",
        "Cut the groove over the top and both ends.",
        "Round all edges 0.5 mm; add the stem.",
    ],
    unknown=["stem below the slot"],
)
TS = kn([[7.88, 39.4], [7.88, 40.9], [7.2, 41.4], [5.2, 42.6], [3.95, 44.5], [3.2, 46.75], [2.7, 48.9], [2.3, 49.9]])
TSIDE = [[-a, b] for a, b in TS] + [[0, 12.73]] + [[a, b] for a, b in TS[::-1]]
TW = kn(
    [[-7.85, 39.4], [7.85, 39.4], [7.8, 40.6], [7.05, 48.9], [6.6, 49.76], [0, 50.4], [-6.6, 49.76], [-7.05, 48.9], [-7.8, 40.6]]
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=T["F1444"].w, d=T["F1444"].h, h=up(50.4, "top of the cap"), color="#19191b", finish="satin", line=False)),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=up(39.4, "lower edge"),
        base_w=f(15.7, "lower edge"),
        top_w=f(14.1, "upper edge"),
        corner_r=t(2.81, "plan corner", 0.4),
        ridge_d=photo(5.0, "S_END", "thickness of the upright ridge near its top", 0.8),
        lip_h=photo(1.5, "S_END", "thickness of the flat lip in front and behind", 0.6),
        stem_w=f(2.6, "stem", 0.4),
        centre_groove_w=t(0.6, "groove across the ridge", 0.3),
    ),
    profile=dict(
        what="cap seen from the front and from the end; heights from the cover",
        wide=TW,
        narrow=TSIDE,
        c="photo",
        src="FRONT_D+S_END",
        tol=0.6,
        note="front outline drawn (+-0.2); end outline read on a photo of the sister unit (+-0.6)",
        solids=[dict(pts=TW, d=20, within=dict(side=TSIDE, w=30)), dict(box=[2.0, 5, 2.0], at=[0, 0, 0])],
    ),
    material="plastic",
    colour="#19191b",
    finish="satin black, no line",
    detail=["Square foot with an upright ridge in the middle; both sides sweep up to it in one curve."],
    motion=dict(kind="slide", axis="y", travel_mm=t(45, "scale marks, first to last")),
    refs=[
        ("FRONT_D", "front outline"),
        ("TOP", "plan"),
        ("HERO", "cap from the front"),
        ("S_END", "end outline"),
        ("S_KNOBS", "the same cap in white"),
    ],
    build=["Pull the end outline along the width.", "Cut it to the front outline.", "Round the edges 0.5 mm; add the stem."],
    unknown=["stem below the slot"],
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(
        w=t(78.0, "dark field"),
        d=t(11.0, "dark field"),
        h=est(0.05, "flat sheet, sunk below its field", 0.3),
        corner_r=t(2.0, "corner", 0.7),
    ),
    dims=dict(
        opening_w=t(78.6, "edge of the opening", 0.4),
        opening_d=t(11.6, "edge of the opening", 0.4),
        opening_corner_r=t(2.2, "corner", 0.7),
        sunk_below_field=est(0.9, "dark edge at the rear and left in every picture", 0.5),
    ),
    look=dict(type="touch_strip", cap_color="#555557"),
    profile=dict(
        what="flat plate, sunk; heights from the cover",
        c="est",
        src="FLAT",
        tol=0.5,
        solids=[dict(inset=[[0, -2.0], [0, -0.85]], w=78.5, d=11.5, r=2.0)],
    ),
    material="smooth plastic",
    colour="#555557",
    finish="matt dark grey",
    detail=["No print and no lights on it."],
    motion=dict(kind="touch", axis="x"),
    refs=[("TOP", "plan"), ("FLAT", "colour"), ("HERO", "sunk between raised edges"), ("S_LIT", "seen at an angle")],
    build=["Flat plate 0.9 mm below its raised field, with a dark edge."],
    unknown=["exact depth"],
)
P.part(
    "level_led",
    "Level light",
    "led",
    dict(dia=t(1.7, "dot"), h=est(0.05, "flush hole with a light behind it", 0.2)),
    dims=dict(opening_dia=t(1.7, "hole")),
    look=dict(type="led", light="#66e03c"),
    material="clear plastic",
    colour="#2f2f31",
    finish="smooth",
    light=dict(
        colour="#66e03c",
        where="the whole dot",
        states=["top one red, seven green (S_LIT)"],
        note="off: a small dark dot; the manual names the red one at the top; on SHOW four lower dots of the XW-J1 are lit yellow-green",
    ),
    refs=[("TOP", "eight dots per channel"), ("FLAT", "dots off"), ("S_LIT", "dots lit")],
    build=["Hole 1.7 mm wide with a clear lens just below the cover."],
)

# ---- front and rear pieces ----------------------------------------------------------------------------------------------
YF = lambda h: 242 - round(at(FLOOR, h), 2)
YR = lambda h: round(at(REA, h) + DR, 2)
P.part(
    "phones_knob",
    "Headphone level knob",
    "knob",
    dict(
        dia=f(9.87, "widest circle"),
        protrude=est(
            7.0, "tip lies on the maker picture HERO; does not reach past the cover edge on the straight top picture", 1.5
        ),
    ),
    look=dict(type="knob", style="smooth", body_color="#2b2b2d"),
    dims=dict(
        end_dia=f(8.16, "end face edge"),
        end_flat_dia=f(5.18, "level part of the end face"),
        hole_dia=f(11.27, "hole in the field"),
        notch_w=f(0.8, "pointer notch", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[4.94, 0], [4.8, 1.2], [4.08, 6.0], [3.6, 6.8], [2.6, 7.0], [0, 7.0]],
        base="floor of the sunk field",
        c="est",
        src="FRONT_D",
        tol=1.5,
        note="widths drawn, length estimated",
    ),
    material="soft plastic",
    colour="#2b2b2d",
    finish="matt dark grey, dark notch as pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot travel", 20)),
    refs=[("FRONT_D", "circles"), ("HERO", "grey knob in the front field"), ("S_CORNER", "close up")],
    build=["Tapered barrel with a rounded end.", "Cut the pointer notch from the centre to the edge."],
)
P.part(
    "phones_jack",
    "6.35 mm headphone jack",
    "socket",
    dict(dia=f(10.46, "ring"), protrude=est(1.0, "low ring on HERO, almost level with the field", 0.7)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(recess_dia=f(11.26, "hole in the field"), hole_dia=f(6.7, "plug hole")),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="FRONT_D",
        tol=0.7,
        solids=[
            dict(
                rz=[[3.35, -10], [3.35, 0.7], [3.65, 1.0], [4.9, 1.0], [5.23, 0.6], [5.23, 0], [4.2, 0], [4.2, -10], [3.35, -10]]
            )
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="black, glossy edge",
    standard="jack-6.35-panel",
    refs=[("FRONT_D", "three circles"), ("HERO", "black ring"), ("S_FRONT", "the same jack"), ("SPEC", '"stereo standard jack"')],
    detail=[
        "On S_CORNER a black knurled plug adapter (6.35 to 3.5 mm, gold end) sits in this jack: that is not a part of the unit."
    ],
    build=["Low black ring with a dark plug hole."],
)
P.part(
    "master_knob",
    "MASTER LEVEL knob",
    "knob",
    dict(
        dia=R["F787"].w,
        protrude=photo(
            11.8,
            "FLAT",
            "published depth 250 less the drawn body 242: it ends 8 mm behind the cover edge (7 on the picture)",
            1.3,
        ),
    ),
    look=dict(type="knob", style="smooth", body_color="#1b1b1d"),
    dims=dict(end_dia=R["F788"].w, hole_dia=R["F748"].w, pointer_w=R["F789"].w, pointer_len=R["F789"].h),
    profile=dict(
        kind="revolve",
        rz=[[4.8, 0], [4.7, 1.5], [3.9, 10.6], [3.47, 11.6], [0, 11.8]],
        base="floor of the sunk field",
        c="photo",
        src="REAR_D+FLAT",
        tol=1.3,
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black",
    detail=["The only piece that stands out behind the unit.", "Ridge as pointer on the end face."],
    motion=dict(kind="rotate", axis="y", range_deg=r(300, "end marks at MIN and MAX", 10)),
    refs=[
        ("REAR_D", "circles and pointer"),
        ("FLAT", "seen from above behind the cover"),
        ("S_REARM", "on a used unit"),
        ("S_REARL", "close up"),
    ],
    build=["Slim tapered barrel.", "Pointer ridge on the end face."],
)
P.part(
    "sensor_knob",
    "Touch sensor level knob",
    "knob",
    dict(dia=R["F783"].w, protrude=photo(5.4, "S_REARR", "ends 1 to 2 mm behind the cover edge", 1.2)),
    look=dict(type="knob", style="smooth", body_color="#1b1b1d"),
    dims=dict(hole_dia=R["F744"].w, pointer_w=r(0.9, "pointer"), pointer_len=r(2.62, "pointer")),
    profile=dict(
        kind="revolve",
        rz=[[3.3, 0], [3.1, 4.8], [2.7, 5.4], [0, 5.4]],
        base="floor of the sunk field",
        c="photo",
        src="REAR_D+S_REARR",
        tol=1.2,
    ),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black, pointer notch",
    motion=dict(kind="rotate", axis="y", range_deg=r(300, "end marks at MIN and MAX", 10)),
    refs=[("REAR_D", "circles and pointer"), ("S_REARR", "close up")],
    build=["Small barrel with a pointer notch."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=R["F765"].w, protrude=photo(5.8, "S_UNDER+S_REARM", "ends about 2 mm behind the cover edge", 1.2)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(recess_dia=R["F746"].w, insert_dia=R["F766"].w, pitch=R["F765"].x - R["F769"].x),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=1.2,
        solids=[
            dict(rz=[[1.6, 0], [1.6, 5.2], [3.17, 5.2], [3.17, 0], [1.6, 0]], colour="#e8e8e4"),
            dict(
                rz=[[3.17, 0], [3.17, 5.0], [4.1, 5.8], [4.43, 5.6], [4.43, 0.8], [4.74, 0.8], [4.74, 0], [3.17, 0]],
                colour="#b9bbbe",
                metal=True,
            ),
        ],
    ),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("REAR_D", "circles"), ("S_REARM", "red and white insert"), ("S_REARL", "close up")],
    build=["Metal barrel with a coloured insert.", "Both sockets and the screw belong to one block."],
)
P.part(
    "rca_screw",
    "Screw of the RCA block",
    "screw",
    dict(dia=R["F781"].w, h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(inner_dia=R["F782"].w),
    material="steel",
    colour="#1a1a1b",
    finish="black, cross recess",
    refs=[("REAR_D", "cross-head screw between the sockets"), ("S_REARM", "on a used unit")],
    build=["Pan head with a cross recess."],
)
P.part(
    "dc_jack",
    "DC power socket",
    "socket",
    dict(w=R["F778"].w, hgt=R["F778"].h, recess=est(0.5, "nearly flush", 0.5)),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=R["F779"].w, pin_dia=r(1.86, "centre pin")),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=0.4,
        solids=[
            dict(box=[9.13, 10.99, 0.5], r=0.3),
            dict(cyl=[6.53, 3], at=[0, -1.08, -1], cut=True),
            dict(cyl=[1.86, 6.5], at=[0, -1.08, -7], colour="#c9cbce", metal=True),
        ],
    ),
    material="plastic, metal pin",
    colour="#0c0c0d",
    finish="satin",
    refs=[("REAR_D", "housing, hole and pin"), ("S_REARR", "close up")],
    build=["Black block with a round hole and a pin."],
    unknown=["plug size: only the hole is drawn, 6.5 mm"],
)
P.part(
    "power_switch",
    "POWER slide switch",
    "switch",
    dict(w=R["F749"].w, hgt=R["F749"].h, protrude=est(1.5, "short lever on the photo", 0.8)),
    look=dict(type="switch", style="slide"),
    dims=dict(lever_w=R["F773"].w, lever_h=R["F773"].h),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=0.6,
        solids=[dict(box=[9.8, 5.34, 0.15], r=0.3), dict(box=[4.18, 4.08, 1.5], r=0.3, at=[1.63, 0, 0], colour="#242426")],
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=r(3.3, "lever left or right in its window", 0.5), positions=2),
    refs=[("REAR_D", "window and lever"), ("S_REARR", "close up")],
    build=["Dark window with a square lever."],
)
P.part(
    "mode_switch",
    "iOS mode slide switch, three positions",
    "switch",
    dict(w=R["F750"].w, hgt=R["F750"].h, protrude=est(1.5, "short lever on the photo", 0.8)),
    look=dict(type="switch", style="slide"),
    dims=dict(lever_w=R["F775"].w, lever_h=R["F775"].h),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=0.6,
        solids=[dict(box=[9.18, 5.28, 0.15], r=0.3), dict(box=[3.74, 3.65, 1.5], r=0.3, at=[1.19, 0.24, 0], colour="#242426")],
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=r(7.2, "three marks", 0.6), positions=3),
    refs=[("REAR_D", "window, lever and three marks"), ("S_REARL", "on a used unit")],
    build=["Dark window with a square lever."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["F777"].w, hgt=R["F777"].h, recess=est(0.5, "nearly flush", 0.5)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(recess_w=R["F751"].w, recess_h=R["F751"].h, tongue_w=R["F776"].w, tongue_h=R["F776"].h),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=0.4,
        solids=[
            dict(box=[9.6, 9.0, 8.0], r=0.6, at=[0, 0, -7.7]),
            dict(box=[8.8, 8.2, 12], r=0.5, at=[0, 0, -7], cut=True),
            dict(box=[6.25, 4.05, 6.5], at=[0, 0, -7], colour="#0c0c0d"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#a9abad",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REAR_D", "recess, shell and tongue"), ("S_REARR", "close up")],
    build=["Use the shared USB-B socket."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=R["F752"].w, hgt=R["F752"].h, recess=est(4, "usual depth of the standard slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r(1.2, "corner", 0.4)),
    profile=dict(
        what="built from the drawn circles and boxes; heights from the floor of the sunk field",
        c="drw",
        src="REAR_D",
        tol=1.5,
        solids=[dict(box=[4.28, 8.18, 0.5], r=1.2, at=[0, 0, -4.5])],
    ),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_D", "slot"), ("S_REARR", "slot beside the lock sign")],
    build=["Rounded slot cut into the wall."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=R["F967"].w, hgt=R["F967"].h, protrude=est(0.12, "printed sheet", 0.1)),
    look=dict(type="label"),
    material="printed sheet",
    colour="#1a1a1b",
    finish="black with a white line frame, white lower field for the number",
    refs=[("REAR_D", "frame and words"), ("S_REARR", "the same label on the sister unit")],
    build=["Thin sheet; draw frame and blank lines, no maker name."],
)
P.part(
    "cable_hole",
    "Cable outlet",
    "grille",
    dict(dia=R["F792"].w, protrude=est(1.5, "ring round the cable", 1)),
    look=dict(type="label"),
    dims=dict(outer_dia=R["F755"].w, cable_dia=R["F793"].w * 0.8),
    material="rubber",
    colour="#0f0f10",
    finish="matt",
    refs=[("REAR_D", "rings round the cable"), ("S_REARL", "where the cable leaves")],
    build=["Ring with the cable through it."],
)
CY = -2.6  # how far the cable stands in front of the floor of the rear field
P.part(
    "dock_cable",
    "Captive dock cable with a 30-pin plug, stowed",
    "cable",
    dict(
        w=r(65, "outlet to the end of the plug", 1),
        d=est(7, "plug in its slot", 2),
        h=r(9, "lowest to highest point of the loop", 1),
    ),
    dims=dict(
        cable_dia=R["F791"].w * 0.69,
        plug_w=R["F790"].w,
        plug_h=R["F790"].h,
        length=est(200, "reaches the tablet stand behind the unit on S_BOX", 80),
    ),
    profile=dict(
        what="cable and plug as stowed in the drawing; x to the right as on the top, heights from the lowest point of the loop",
        c="drw",
        src="REAR_D",
        tol=0.6,
        solids=[
            dict(
                path=[
                    [-51.2, 2, 5.4],
                    [-51.2, -2.2, 5.2],
                    [-47, -3.4, 3.8],
                    [-40, -3.5, 2.1],
                    [-33, -3.2, 2.2],
                    [-24, -2.6, 4.2],
                    [-12, -1.6, 5.4],
                    [1, -0.6, 5.4],
                ],
                dia=4.2,
            ),
            dict(box=[26.1, 6.0, 7.4], r=1.5, at=[0, 1.0, 1.7]),
        ],
    ),
    look=dict(type="label"),
    material="rubber cable, plastic plug",
    colour="#0d0d0e",
    finish="satin black",
    refs=[
        ("REAR_D", "cable stowed in its two slots"),
        ("S_REARL", "cable on a used unit"),
        ("S_CABLE", "plug close up"),
        ("FLAT", "cable leaves behind the unit"),
    ],
    build=["Sweep the cable.", "Plug block 26 x 7.4 x 6 mm in the left slot (seen from behind)."],
    unknown=["true length", "depth of the plug"],
)

# ---- placement: chassis --------------------------------------------------------------------------------------------------
P.place("bottom_case", "body", hw, hd, BASE)
P.place("top_cover", "cover", hw, hd, 31.5)
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", f(x, "foot in the front drawing"), photo(y, "S_UNDER", "foot centre", 1), 0, parent="body")
for i, (x, y) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        photo(x, "S_UNDER", "centre of the well", 1),
        photo(y, "S_UNDER", "centre of the well", 1),
        est(12.8, "on the floor of the well", 4),
        parent="body",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    photo(176.2, "S_UNDER", "label centre", 0.8),
    photo(113.05, "S_UNDER", "label centre", 0.8),
    3.0,
    parent="body",
    face="bottom",
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
INK, GREY, PALE = "#3a3a3c", "#8d8d90", "#f2f2f3"


def say(w, b, dx=0.0, **k):
    P.text(w, [round(b[0] + dx, 2), b[1], round(b[2] + dx, 2), b[3]], "TOP", color=k.pop("color", INK), **k)


def bar(x, y, w, d, word, box, dx=0.0, **k):
    P.print(
        "printed_box",
        [round(x - w / 2 + dx, 2), round(y - d / 2, 2), round(x + w / 2 + dx, 2), round(y + d / 2, 2)],
        "TOP",
        color=GREY,
        corner_r=0.4,
        note="grey field with white letters: second use of the key with SHIFT",
    )
    if word:
        say(word, box, dx, color=PALE, **k)


def icon(kind, pts, dx=0.0, color=INK, mirror=None, src="TOP", **k):
    q = [[round((mirror - a if mirror else a) + dx, 2), round(b, 2)] for a, b in pts]
    P.print(
        "printed_icon",
        [min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)],
        src,
        icon=kind,
        outline=q,
        color=color,
        **k,
    )


for s, n, k in (("deck_left", 1, 0), ("deck_right", 2, 1)):
    kx, px = (0.0, 170.0)[k], (0.0, 226.0)[k]
    mir = lambda x: 354 - x if k else x
    M_ = lambda q: dict(manual_ref=q)
    for i, (x, w) in enumerate(((12, "−"), (24, "+"))):
        P.put(
            "key_dot",
            f'{s}.pitch_{("down", "up")[i]}',
            (t(x + (318 if k else 0), "key"), t(26.98, "key")),
            s,
            ("Pitch bend down", "Pitch bend up")[i],
            label=w,
        )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (t(mir(16), "slot"), t(66.99, "drawn in the middle")),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=mir(16), y0=39.02, y1=94.97, w=3.0),
    )
    P.put("knob_eq", f"{s}.fx_param", (t(mir(41), "knob"), t(42, "knob")), s, "FX parameter", label="FX PARAM")
    P.put("key_fx_on", f"{s}.fx_on", (t(mir(41), "key"), t(64, "key")), s, "FX on", label="FX ON")
    for x, w, nm in ((67, "HALF", "Loop half"), (92, "AUTO LOOP", "Auto loop"), (117, "DOUBLE", "Loop double")):
        P.put("key_round", f'{s}.{w.lower().replace(" ", "_")}', (t(x + kx, "key"), t(42, "key")), s, nm, label=w)
    for i, x in enumerate((67, 92, 117)):
        P.put(
            "key_cue",
            f"{s}.beat_{(8, 4, 2)[i]}",
            (t(x + kx, "key"), t(56.5, "key")),
            s,
            f"Loop 1/{(8, 4, 2)[i]} beat; with SHIFT: FX",
            sublabel="FX",
        )
        P.put("key_cue", f"{s}.cue_{i + 1}", (t(x + kx, "key"), t(72, "key")), s, f"Cue point {i + 1}", sublabel="CLEAR")
    P.put("key_sampler", f"{s}.sampler", (t(mir(124), "key"), t(94, "key")), s, "Sampler", label="SAMPLER")
    P.put("key_round", f"{s}.scratch", (t(mir(124), "key"), t(194.99, "key")), s, "Scratch mode", label="SCRATCH")
    for i, (w, p_, nm, sub) in enumerate(
        (
            ("play", "key_play", "Play / pause", None),
            ("set", "key_trans", "Set the cue point", None),
            ("cue_play", "key_trans", "Jump to the cue point", None),
            ("sync", "key_trans", "Sync", "MATCH"),
        )
    ):
        P.put(p_, f"{s}.{w}", (t(28 + 24 * i + px, "key"), t(220.59, "key")), s, nm, **({"sublabel": sub} if sub else {}))
    P.put("touch_strip", f"{s}.strip", (t(88 + (178 if k else 0), "strip"), t(14.91, "strip")), s, "Touch strip")
    jx, jy = 64 + px, 148.49
    P.put("jog_ring", f"{s}.jog", (t(jx, "platter centre"), t(jy, "platter centre")), s, "Platter", z_base=40.4)
    P.place("jog_hub", f"{s}.jog_hub", t(jx, "platter centre"), t(jy, "platter centre"), 37.67, parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", t(jx, "platter centre"), t(jy, "platter centre"), 45.4, parent=f"{s}.jog")
    for i, (a, b) in enumerate(((50.5, 148.49), (70.75, 136.8), (70.75, 160.18))):
        P.place(
            "jog_screw", f"{s}.jog_screw_{i + 1}", t(a + px, "screw"), t(b, "screw"), 46.1, parent=f"{s}.jog_plate", face="top"
        )
    # printing of this deck
    say("−", (10.61, 32.68, 13.34, 33.04), 318.0 * k)
    say("+", (22.66, 31.49, 25.39, 34.22), 318.0 * k)
    say("TEMPO", (10.61, 98.65, 21.25, 100.73), 322.14 * k)
    say("FX PARAM", (33.33, 50.99, 48.65, 53.0), 272.0 * k)
    say("FX ON", (36.55, 70.66, 45.43, 72.74), 272.0 * k)
    say("HALF", (63.39, 33.49, 70.76, 35.5), kx)
    say("AUTO LOOP", (82.97, 33.45, 100.98, 35.53), kx)
    say("DOUBLE", (111.04, 33.45, 122.99, 35.53), kx)
    say(
        "SAMPLER", ((114.04, 127.84), (226.16, 239.96))[k][:1] + (85.33,) + ((114.04, 127.84), (226.16, 239.96))[k][1:] + (87.41,)
    )
    say("SCRATCH", ((104.15, 193.99, 117.33, 196.06), (236.67, 193.99, 249.85, 196.06))[k])
    P.print(
        "printed_path",
        [round(min(mir(125.17), mir(129.35)), 2), 52.4, round(max(mir(125.17), mir(129.35)), 2), 92.98],
        "TOP",
        points=[
            [round(mir(a), 2), b] for a, b in ((129.35, 52.4), (129.35, 87.74), (129.15, 88.45), (128.84, 89.1), (125.17, 92.88))
        ],
        line_mm=0.3,
        color=INK,
        note="line that ties the six keys to SAMPLER",
    )
    icon("double arrow along the platter", T["F1267"].pts, mirror=354 if k else None)
    for x, w, b in (
        (67, "1/8", (64.79, 54.14, 69.44, 58.74)),
        (92, "1/4", (89.83, 54.14, 94.24, 58.67)),
        (117, "1/2", (114.85, 54.14, 119.37, 58.67)),
    ):
        say(w, b, kx, color="#77787b", on=f"{s}.beat_{w[-1]}")
        bar(x, 64.0, 15.0, 2.9, "FX", (x - 1.66, 63.08, x + 1.96, 64.97), kx, italic=True)
    for i, x in enumerate((67, 92, 117)):
        say(f"CUE {i + 1}", (x - 5.34, 70.68, x + 5.36, 73.33), kx, color="#77787b", on=f"{s}.cue_{i + 1}")
        bar(x, 79.5, 15.0, 2.9, "CLEAR", (x - 4.45, 78.47, x + 4.35, 80.42), kx)
    icon("play triangle", T["F1839"].pts, px, "#77787b", on=f"{s}.play")
    for i, w in ((1, "set"), (2, "cue_play"), (3, "sync")):
        P.print(
            "printed_box",
            [round(28 + 24 * i + px - 8.53, 2), 216.32, round(28 + 24 * i + px + 8.53, 2), 224.87],
            "TOP",
            color="#66676a",
            corner_r=0.67,
            on=f"{s}.{w}",
            note="dark field on the key; the sign in it is left clear",
        )
    say("SET", (49.63, 219.12, 57.96, 222.12), px, color=PALE, on=f"{s}.set")
    P.print(
        "printed_dots",
        [round(45.9 + px, 2), 219.8, round(47.6 + px, 2), 221.5],
        "FLAT",
        points=[[round(46.75 + px, 2), 220.65]],
        dot_mm=1.7,
        color=PALE,
        on=f"{s}.set",
    )
    say("SYNC", (94.16, 219.12, 105.83, 222.13), px, color=PALE, on=f"{s}.sync")
    icon("curved arrow to a dot", T["F1888"].pts, px, PALE, on=f"{s}.cue_play")
    for i, (w, b) in enumerate(
        (
            ("|◄", (26.62, 228.25, 29.38, 230.62)),
            ("◄◄", (50.08, 228.34, 53.89, 230.53)),
            ("►►", (74.1, 228.34, 77.91, 230.53)),
            ("MATCH", (95.03, 228.44, 104.97, 230.39)),
        )
    ):
        bar(28 + 24 * i, 229.43, 17.4, 3.1, w, b, px)
    ticks = [round(44.49 + 7.5 * i, 2) for i in range(7)]
    P.print(
        "printed_lines",
        [round(min(mir(8.63), mir(26.83)), 2), 44.49, round(max(mir(8.63), mir(26.83)), 2), 89.49],
        "TOP",
        points=[
            [round(mir(a), 2), y, round(mir(26.83 if y == 66.99 and a > 16 else b), 2), y]
            for y in ticks
            for a, b in ((8.63, 13.96), (18.11, 23.44))
        ],
        line_mm=0.18,
        color=INK,
        note="tempo scale; the middle mark is longer on the inner side",
    )
    for c in CIRC:
        g = round(math.degrees(math.asin(3.6 / (c / 2))), 1)
        P.print(
            "printed_arc",
            [round(jx - c / 2, 2), round(jy - c / 2, 2), round(jx + c / 2, 2), round(jy + c / 2, 2)],
            "TOP",
            centre=[jx, jy],
            r_outer=c / 2,
            arcs=[dict(a0=90 + g, a1=450 - g)],
            w_centre=0.35,
            w_ends=0.35,
            color="#b9babd",
            level=8.75,
            note="fine circle of the platter plate, open at the right for the logo zone",
        )
    P.print(
        "printed_arc",
        [round(jx - 51, 2), round(jy - 51, 2), round(jx + 51, 2), round(jy + 51, 2)],
        "FLAT",
        centre=[jx, jy],
        r_outer=51.0,
        arcs=[dict(a0=0, a1=360)],
        w_centre=2.7,
        w_ends=2.7,
        color="#c9cace",
        level=8.75,
        note="bright metal rim of the plate",
    )
    P.brand(
        [round(69 + px, 1), 145, round(109.5 + px, 1), 152.3], "FLAT", "software partner logo on the platter plate", level=8.75
    )

# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, x in ((1, 147.0), (2, 207.0)):
    d = x - 147
    P.put("knob_gain", f"mixer.gain_{c}", (t(x, "knob"), t(16, "knob")), "mixer", f"Gain, channel {c}", label="GAIN")
    for y, w, p_ in ((40, "HIGH", "knob_eq"), (64, "MID", "knob_eq"), (88, "LOW", "knob_eq"), (112, "FILTER", "knob_filter")):
        P.put(p_, f"mixer.{w.lower()}_{c}", (t(x, "knob"), t(y, "knob")), "mixer", f"{w.title()}, channel {c}", label=w)
    for w, b in (
        ("HIGH", (143.38, 48.95, 150.6, 51.03)),
        ("MID", (144.28, 72.99, 150.02, 75.0)),
        ("LOW", (143.66, 96.95, 150.66, 99.03)),
        ("FILTER", (142.57, 120.98, 151.64, 122.99)),
    ):
        say(w, b, d - (0.1 if d and w != "HIGH" else 0))
    P.print(
        "printed_arc",
        [round(x - 9.6, 2), 102.4, round(x + 9.6, 2), 118.75],
        "TOP",
        centre=[x, 112.0],
        r_outer=9.6,
        arcs=[dict(a0=5, a1=135), dict(a0=-135, a1=-5)],
        w_centre=0.3,
        w_ends=0.3,
        color=INK,
        note="two arcs, open at the rear",
    )
    P.print(
        "printed_dots",
        [round(x - 0.45, 2), 101.95, round(x + 0.45, 2), 102.85],
        "FLAT",
        points=[[x, 102.4]],
        dot_mm=0.9,
        color=INK,
        note="mark at the middle position",
    )
    fx = 154.02 if c == 1 else 199.98
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (t(fx, "slot"), t((156.09, 165.11)[c - 1], "as drawn")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=fx, y0=137.25, y1=193.24, w=3.0),
    )
    e = 0 if c == 1 else 46.0
    P.print(
        "printed_lines",
        [round(145.85 + e, 2), 142.75, round(162.15 + e, 2), 187.75],
        "TOP",
        points=[
            [round(a + e, 2), round(142.75 + 7.5 * i, 2), round(b + e, 2), round(142.75 + 7.5 * i, 2)]
            for i in range(7)
            for a, b in ((145.85, 151.72), (156.28, 162.15))
        ],
        line_mm=0.18,
        color=INK,
        note="fader scale",
    )
    lx = 170.3 if c == 1 else 183.7
    for i in range(8):
        P.put(
            "level_led",
            f"mixer.led_{c}_{i + 1}",
            (t(lx, "dot"), t(round(142.89 + 6.4 * i, 2), "dot")),
            "mixer",
            f"Level light {i + 1} from the top, channel {c}",
            **({"light": "#ff3434"} if i == 0 else {}),
        )
    P.put(
        "key_round",
        f"mixer.phones_{c}",
        (t(167.0 if c == 1 else 187.0, "key"), t(114, "key")),
        "mixer",
        f"Headphones, channel {c}",
    )
    icon("headphones", T["F1139"].pts, -20.0 if c == 1 else 0.0)
    P.print(
        "printed_lines",
        [165.13 + (20 if c == 2 else 0), 105.25, 168.87 + (20 if c == 2 else 0), 107.82],
        "TOP",
        points=[
            [round(a + (20 if c == 2 else 0), 2), y0, round(a + (20 if c == 2 else 0), 2), y1]
            for a, y0, y1 in (
                (165.32, 105.6, 107.45),
                (166.19, 105.25, 107.82),
                (167.81, 105.25, 107.82),
                (168.68, 105.6, 107.45),
            )
        ],
        line_mm=0.45,
        color=INK,
        note="ear pads of the headphone sign",
    )
say("GAIN", (156.41, 21.7, 163.78, 23.78))
say("GAIN", (191.33, 21.7, 198.7, 23.78))
P.put("key_rec", "mixer.rec", (t(177, "key"), t(16, "key")), "mixer", "Record")
P.print(
    "printed_dots",
    [174.7, 13.69, 179.32, 18.31],
    "TOP",
    points=[[177.01, 16.0]],
    dot_mm=4.62,
    color="#e5362c",
    on="mixer.rec",
    note="red dot",
)
P.put(
    "key_cross",
    "mixer.cursor",
    (t(176.99, "cross"), t(63.9, "cross")),
    "mixer",
    "Cross pad: list up and down, load left and right",
)
say("UP", (180.47, 47.9, 184.18, 49.95))
say("DOWN", (180.34, 78.14, 190.1, 80.22))
say("◄LOAD", (159.6, 56.07, 171.01, 58.15))
say("LOAD►", (183.3, 56.07, 194.4, 58.15))
P.put("key_shift", "mixer.shift", (t(176.97, "key"), t(93.99, "key")), "mixer", "Shift", label="SHIFT")
bar(190.13, 93.99, 13.18, 3.1, "SHIFT", (186.13, 93.02, 194.28, 95.1))
P.put(
    "fader_cap",
    "mixer.crossfader",
    (t(177.0, "as drawn, in the middle"), t(219.71, "slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=219.69, x0=149.0, x1=205.0, w=2.97),
)
P.print(
    "printed_lines",
    [154.5, 212.03, 199.5, 228.61],
    "TOP",
    points=[[x, a, x, b] for x in (154.5, 177.0, 199.5) for a, b in ((212.03, 217.26), (222.42, 228.61))],
    line_mm=0.18,
    color=INK,
    note="crossfader scale",
)
icon("arrow left", [[141.61, 219.69], [144.61, 218.04], [144.61, 221.34]])
icon("arrow right", [[212.87, 219.69], [209.88, 218.04], [209.88, 221.34]])
icon("headphones", T["F1144"].pts, color="#a9aaad")
P.print(
    "printed_lines",
    [312.13, 232.06, 315.88, 234.64],
    "TOP",
    points=[
        [a, y0, a, y1]
        for a, y0, y1 in ((312.32, 232.44, 234.27), (313.19, 232.06, 234.64), (314.81, 232.06, 234.64), (315.68, 232.44, 234.27))
    ],
    line_mm=0.45,
    color="#a9aaad",
    note="ear pads of the headphone sign",
)
P.brand([10.8, 14.7, 38.4, 19.9], "TOP", "maker logo")
P.brand([314.3, 14.8, 346.6, 19.6], "FLAT", "model logo, red")
P.brand([161, 29.5, 192, 37], "TOP", "software partner logo")
P.brand([155.9, 232.5, 198.3, 237.6], "TOP", "build partner line and logo")

# ---- placement: front and rear -------------------------------------------------------------------------------------------
P.put(
    "phones_knob",
    "front.phones_level",
    (f(288.5, "circle"), f(17.25, "circle")),
    "front",
    "Headphone level",
    face="front",
    face_y=YF(17.25),
)
P.put(
    "phones_jack", "front.phones", (f(315.5, "circle"), f(17.25, "circle")), "front", "Headphones", face="front", face_y=YF(17.25)
)
rear = lambda p_, i, s_, n, **k: P.put(p_, f"rear.{i}", s_, "rear", n, face="rear", face_y=YR(float(s_.z)), **k)
rear("mode_switch", "ios_mode", R["F750"], "iOS mode: stereo, split, multi", label="iOS mode")
rear("master_knob", "master_level", R["F787"], "Master level", label="LEVEL")
rear("rca", "master_r", R["F765"], "Master out, right", label="R", style="rca_red")
rear("rca", "master_l", R["F769"], "Master out, left", label="L", style="rca_white")
rear("sensor_knob", "sensor_right", R["F783"], "Touch sensor level, right platter")
rear("sensor_knob", "sensor_left", R["F785"], "Touch sensor level, left platter")
rear("dc_jack", "dc_in", R["F778"], "DC in", label="DC5.9V 3A")
rear("power_switch", "power", R["F749"], "Power")
rear("usb_b", "usb", R["F777"], "USB", label="(DC5V-500mA)")
rear("kensington", "lock", R["F752"], "Security slot")
P.place("rca_screw", "rear.rca_screw", R["F781"].x, YR(20.3), R["F781"].z, face="rear")
P.place("serial_label", "rear.serial_label", R["F967"].x, YR(15.1), R["F967"].z, face="rear")
P.place("cable_hole", "rear.cable_hole", R["F792"].x, YR(13.8), R["F792"].z, face="rear")
P.place(
    "dock_cable",
    "rear.dock_cable",
    R["F790"].x,
    est(YR(13.7), "in the slots of the rear field", 1.5),
    r(8.4, "lowest point of the loop", 0.4),
    parent="body",
)
WH = "#d9d9da"


def back(w, b, **k):
    P.text(w, [b[0], b[1], b[2], b[3]], "REAR_D", face="rear", color=WH, **k)


for w, b in (
    ("iOS mode", (230.58, 21.04, 242.58, 23.14)),
    ("stereo split multi", (228.34, 18.11, 247.13, 20.68)),
    ("MIN", (225.0, 9.96, 230.38, 12.27)),
    ("MAX", (213.8, 9.96, 219.0, 12.27)),
    ("LEVEL", (218.37, 7.24, 226.51, 9.18)),
    ("R", (209.89, 9.91, 211.27, 11.6)),
    ("MASTER OUT", (191.62, 7.19, 209.08, 9.23)),
    ("L", (189.96, 9.91, 191.03, 11.6)),
    ("MIN", (179.73, 9.96, 183.57, 11.6)),
    ("MAX", (168.03, 9.96, 172.77, 11.6)),
    ("MIN", (159.62, 9.96, 163.46, 11.6)),
    ("MAX", (147.92, 9.96, 152.66, 11.6)),
    ("TOUCH SENSOR LEVEL", (150.61, 7.19, 181.36, 9.23)),
    ("DC5.9V", (135.99, 7.14, 145.47, 9.23)),
    ("3A", (127.92, 7.13, 131.26, 9.2)),
    ("OFF", (115.94, 20.82, 121.29, 22.92)),
    ("ON", (110.39, 20.82, 114.22, 22.92)),
    ("(DC5V-500mA)", (85.84, 6.83, 105.18, 9.41)),
):
    back(w, b)
P.print(
    "printed_line",
    [209.9, 7.99, 217.9, 8.27],
    "REAR_D",
    face="rear",
    color=WH,
    line_mm=0.27,
    note="line between LEVEL and MASTER OUT",
)
P.print(
    "printed_lines",
    [131.95, 7.6, 135.45, 8.57],
    "REAR_D",
    face="rear",
    points=[[131.95, 8.44, 135.45, 8.44], [131.95, 7.75, 132.9, 7.75], [133.2, 7.75, 134.2, 7.75], [134.5, 7.75, 135.45, 7.75]],
    line_mm=0.25,
    color=WH,
    note="sign for direct current",
)
P.print(
    "printed_icon",
    [121.6, 10.2, 131.9, 13.3],
    "REAR_D",
    face="rear",
    icon="plug polarity: plus outside or inside as drawn, ring with a dot",
    outlines=[
        [[128.6, 11.6], [128.6, 11.85], [130.1, 11.85], [130.1, 11.6]],
        [[129.23, 11.0], [129.23, 12.45], [129.47, 12.45], [129.47, 11.0]],
        [[121.7, 11.6], [121.7, 11.85], [123.0, 11.85], [123.0, 11.6]],
        [[round(125.4 + 0.55 * math.cos(q / 2), 2), round(11.75 + 0.55 * math.sin(q / 2), 2)] for q in range(13)],
    ],
    ring=dict(centre=[125.4, 11.75], dia=3.1, line_mm=0.25, note="open toward the plus"),
    color=WH,
)
P.print(
    "printed_dots",
    [231.4, 17.1, 241.0, 18.1],
    "REAR_D",
    face="rear",
    points=[[240.0, 17.56], [236.4, 17.56], [232.8, 17.56]],
    dot_mm=1.0,
    color=WH,
    note="three positions of the mode switch; short lines lead to the outer words",
)
P.print(
    "printed_dots",
    [112.2, 18.2, 119.0, 19.2],
    "REAR_D",
    face="rear",
    points=[[118.5, 19.0], [112.8, 19.0]],
    dot_mm=1.0,
    color=WH,
    note="two positions of the power switch",
)
for x, zc, q0, q1 in ((222.5, 16.76, 5.3, 6.72), (176.5, 16.73, 4.1, 5.55), (156.5, 16.73, 4.1, 5.55)):
    P.print(
        "printed_ticks",
        [x - 5.6, zc - 5.6, x + 5.6, zc + 5.6],
        "REAR_D",
        face="rear",
        centre=[x, zc],
        r0=q0,
        r1=q1,
        marks=[[-150, 0.27], [0, 0.27], [150, 0.27]],
        color=WH,
    )
P.print(
    "printed_icon",
    [78.0, 11.6, 85.1, 20.0],
    "REAR_D",
    face="rear",
    icon="crossed-out bin",
    color=WH,
    line_mm=0.22,
    outlines=[
        [[80.0, 13.0], [83.2, 13.0], [83.7, 18.4], [79.5, 18.4]],
        [[79.0, 18.7], [84.2, 18.7], [83.2, 19.5], [80.0, 19.5]],
        [[78.1, 12.5], [85.1, 20.0], [78.1, 12.5]],
        [[85.1, 12.5], [78.1, 20.0], [85.1, 12.5]],
    ],
)
P.print("printed_line", [78.56, 9.7, 84.6, 11.2], "REAR_D", face="rear", color=WH, note="bar under the bin")
P.print(
    "printed_icon",
    [71.0, 12.5, 76.5, 20.0],
    "REAR_D",
    face="rear",
    icon="padlock (draw a plain one)",
    color=WH,
    outlines=[
        [[71.1, 12.5], [76.5, 12.5], [76.5, 16.6], [71.1, 16.6]],
        [
            [72.1, 16.6],
            [72.1, 18.6],
            [72.8, 19.7],
            [73.8, 20.0],
            [74.8, 19.7],
            [75.5, 18.6],
            [75.5, 16.6],
            [74.7, 16.6],
            [74.7, 18.4],
            [74.3, 19.0],
            [73.8, 19.2],
            [73.3, 19.0],
            [72.9, 18.4],
            [72.9, 16.6],
        ],
    ],
)
P.brand([299.5, 19.3, 318.0, 22.8], "REAR_D", "maker logo", face="rear")
P.brand([242.5, 7.4, 248.6, 12.0], "REAR_D", "CE mark", face="rear")

# ---- proof and words -----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="")
for k_, f_ in (("HERO", "hero"), ("ANGLE", "angle"), ("AF", "af"), ("SHOW", "show"), ("S_UNDER", "under")):
    if os.path.exists(f"{P.raw}/work/cam-{f_}.json"):
        P.camera_file(k_, f"work/cam-{f_}.json")
P.gaps = [
    "Case screws: only their wells can be seen, so the size of the head is an estimate.",
    "Heights were checked by reading 27 marks in four pictures of the XW-J1 at once: platter screws 46.7 (drawn 46.6), key tops 38.75 on average (drawn 38.9), places within 0.5 mm.",
    "The size in the task list (450 x 240 x 55 mm) is wrong. CASIO's own user's guide, page 17, says 354 x 250 x 47 mm (with knobs), 1.45 kg; the top drawing has exactly these proportions.",
    "The published height of 47 mm fits the top of the platter (46.4 to 46.6), not the knobs: the maker's front and rear drawings put the tops of the EQ knobs at 54.4 mm. The straight rear picture of the sister unit shows the same proportions, so the drawing is kept.",
    "No photo of the XW-J1's own rear, underside or ends was found. The Vestax Spin2 is the same unit from the same maker in other colours (same published size, same layout, same drawing); 30 photos of three used Spin2 units fill these views. They are marked S_ in the sources. The bottom label of the XW-J1 itself was not seen.",
    "Left end: no straight picture; the drawing shows both ends as mirror images, and S_CORNER shows the left end at an angle.",
    "Inside: no picture, no service manual and no spare part page was found for the XW-J1 or the Spin2.",
    "Estimates: depth of the sunk fields in the front and rear wall, length of the headphone knob, depth of the touch strips, depth of the screw wells, wall thickness. The lines of the front and rear wall seen from the end were read on one angled photo (+-2 mm).",
    "Light colours come from photos of two switched-on Spin2 units; the XW-J1 was only seen in dim red light on a trade show photo.",
    "Supplied loose parts that are not modelled: AC adaptor AD-59300S (SDC-6), USB cable and a tablet stand (AF shows a black folding stand behind the unit). No measured picture of them was found.",
    "The shared Blender check draws the top as a level plate; the true cover falls off by 1.9 mm toward all four edges (profile of top_cover, dims.crown). A copy of the check that bends the cover this way fits all the pictures.",
]
P.brief = dict(
    summary="Small white two-deck controller on a black boat-shaped case, black knobs and caps, black vinyl-look platters floating on clear rings.",
    start_from="No finished sibling. The Vestax Spin2 is the same piece in other colours; the Vestax VCI-380 packet has the same maker's way of building.",
    new_shapes=[
        "Clear 5 mm platter ring that floats 2.7 mm above the cover, with a 1 mm black plate and three bright screws.",
        "Bell-shaped knobs with two flats and one coloured dot.",
        "Cover that is crowned toward all four edges.",
        "Case that curves under in one large round at both ends, with sunk fields front and rear.",
        "Stowed dock cable in two rear slots.",
    ],
)
P.play = [
    "Platter: touch the plate to scratch, turn the ring edge to nudge; the ring changes colour when touched.",
    "Touch strip: slide to search through the track.",
    "- and +: pitch bend. TEMPO: speed.",
    "HALF, AUTO LOOP, DOUBLE and 1/8, 1/4, 1/2: loops; with SHIFT: effects.",
    "CUE 1 to 3: cue points; with SHIFT: clear.",
    "SAMPLER: the six keys play samples. SCRATCH: scratch mode of the platter.",
    "PLAY, SET, cue play, SYNC: transport; with SHIFT: previous, back, forward, match.",
    "GAIN, HIGH, MID, LOW, FILTER, fader: per channel. Crossfader between the decks.",
    "Cross pad: up and down in the list, left and right loads a deck. REC records.",
    "Rear: iOS mode switch, master level, sensor level for each platter, power.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
