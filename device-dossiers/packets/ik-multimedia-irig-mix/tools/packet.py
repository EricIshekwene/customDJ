"""iRig MIX packet.  Run:  MEASURE_KIT=<kit folder> python3 -I tools/packet.py [out folder]   (needs the private raw folder; see sources.json)

How it was measured
  1. The quick start guide of the maker holds a vector drawing of the top (page 3): all printing, knobs, slots, keys and lamps. Its units
     ("g") are turned into mm by one factor, S. The printing of the drawing lies on the maker's straight picture within 0.05 mm.
  2. The case in that picture is 111.2 g wide and is published as 110 mm: S = 0.9905.
  3. Heights come from outlines fitted in up to seven solved pictures: the maker's angled picture, five frames of a video of a real unit and a
     photo of a used unit. Each camera was solved on the printed letters.
  4. The underside comes from one real photo, laid flat on the outline of the case.
Levels: z counts from the desk, h from the top face. Order: 1 sources, 2 body, 3 shapes, 4 pieces, 5 places, 6 printing, 7 proof and words.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "ik-multimedia-irig-mix"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ==== 1. SOURCES ====================================================================================================================
GUIDE = "manual/37917-iRigMIXQuickstartGuide.pdf"
P.source("TOP", GUIDE, page=3, title="Quick start guide p.3: vector drawing of the top", tag="drw", tol=0.3)
P.source("BOXP", GUIDE, page=2, title="Quick start guide p.2: what is in the box, how to set it up")
P.source("LIST", GUIDE, page=6, title="Quick start guide p.6: list of all controls and sockets")
P.source(
    "SPEC",
    url=next(r["url"] for r in P.saved if "iRig-Mix-DJ-Style" in r["url"]),
    kind="page",
    title="Long & McQuade shop page: 110 x 217 x 46 mm, 230 g, the maker's data",
)
P.source(
    "DDJT",
    url=next(r["url"] for r in P.saved if "review-irig-mix" in r["url"]),
    kind="page",
    title="Digital DJ Tips review: 217 x 110 mm, depth 46 mm, white plastic case",
)
P.source(
    "ENG",
    url=next(r["url"] for r in P.saved if "ik-multimedia-irig-mix-review" in r["url"] and "engadget" in r["url"]),
    kind="page",
    title="Engadget review: 217 x 110 x 46 mm, about 500 g, smooth white plastic",
)
for k, f, t in (
    ("FLAT", "long-mcquade_xl_e4b95fb72d0e1096d07812033e6b216a.jpg", "Maker picture straight from above, 1800 px"),
    ("HERO", "long-mcquade_xl_a8a1fe4897788a4d9e21ab97af210518.jpg", "Maker picture, three-quarter view from the front left"),
    ("SWITCH", "digitaldjtips_centre-section.jpg", "Close-up of the INPUT and X-SYNC slides"),
    ("BOX", "co_21303-original.jpg", "Picture of the box"),
    ("REAR1", "appjudgment384_a0112.png", "Video frame, real unit, rear wall from behind right"),
    ("REAR2", "appjudgment384_a0214.png", "Video frame, real unit, from behind and above"),
    ("REAR3", "appjudgment384_a0192.png", "Video frame, real unit, from behind, lamps lit"),
    ("FR1", "appjudgment384_b0057.png", "Video frame, real unit, from the front right"),
    ("FR2", "appjudgment384_b0067.png", "Video frame, real unit, from the front right, both volume knobs"),
    ("SIDE1", "appjudgment384_c0035.png", "Video frame, real unit, right side wall, rear half"),
    ("SIDE2", "appjudgment384_c0240.png", "Video frame, real unit, whole right side wall"),
    ("USED", "marktplaats_3fb4a867-c18f-4ce7-84ed-3a02fb4354a9.jpg", "Photo of a used unit from above"),
    ("UNDER", "marktplaats_be8be588-ee75-49de-af02-79e0cfc9b064.jpg", "Photo of a used unit straight from below"),
):
    P.source(k, f, title=t)

# ==== 2. BODY =======================================================================================================================
S = 0.9905  # mm for one unit of the drawing
DR = {f["id"]: f for f in json.load(open(f"{RAW}/work/top.json"))["features"]}
X = lambda g: round(55 + (g - 54.7) * S, 3)
Y = lambda g: round((g + 1.0) * S, 3)  # the rear wall stands at -1.0 in the drawing
B = lambda x0, y0, x1, y1: [X(x0), Y(y0), X(x1), Y(y1)]  # a box of the drawing in mm
OFF = -0.3  # openings, slots and lamps of the real top lie 0.3 nearer to the rear than drawn


def gx(v, how="read off the drawing", tol=0.2):
    return drw(X(v), "TOP", how, tol)


def gy(v, how="read off the drawing", tol=0.2):
    return drw(Y(v), "TOP", how, tol)


def py(v, how, src="FLAT", tol=0.3):
    return photo(Y(v), src, how, tol)


def px_(v, how, src="FLAT", tol=0.3):
    return photo(X(v), src, how, tol)


ALL = "HERO+REAR1+REAR2+FR1+SIDE1"
W = pub(110, "SPEC", "Dimensions 110 mm; the scale of everything here")
D = photo(202.3, "FLAT+HERO", "case alone, without sockets and knobs", 1.0)
CASE_H = photo(20.0, "REAR1+REAR2+FR1+SIDE1+HERO", "underside to top face, edges of the case in five solved pictures", 0.6)
FOOT = est(1.5, "the feet are seen only from below; in the side frames the gap under the case is about this", 1.0)
H = photo(21.5, "REAR1+FR1+SIDE1+HERO", "case 20.0 +-0.6 and feet about 1.5 +-1", 1.2)
HF, FF, WF, DF, CH = float(H), float(FOOT), 110.0, 202.3, 20.0
R_CORNER = photo(7.4, "FLAT+UNDER", "vertical corners, seen from above and from below", 0.4)
R_TOP = photo(4.0, "REAR1+REAR2+HERO", "rounded edge all round the top face, read from its highlight", 1.0)
FIELD_R = round(float(R_CORNER) - float(R_TOP), 2)  # corner of the flat field: corner of the case less its rounded edge = 3.4
R_LOW = photo(1.35, "SIDE1+SIDE2+UNDER", "rounded lower edge", 0.4)
SEAM = photo(8.9, "SIDE1+SIDE2", "joint of the two halves on the side walls, above the underside of the case", 0.5)
SEAM_HI = photo(11.6, "SIDE1+SIDE2+REAR1", "the joint near the four corners, above the underside of the case", 0.6)
down = lambda g, src, how, tol: photo(
    round(HF + g * S, 2), src, how, tol
)  # a height given as distance from the top face, as height above the desk

P.identity = dict(
    brand="IK Multimedia",
    model="iRig MIX",
    maker="IK Multimedia",
    category="mixer",
    decks=2,
    mixer_channels=2,
    year_released=tp(2012, "ENG", "in the shops since May 2012", 0),
    status="discontinued",
    product_no="IK000015 (P/N on the label)",
    colours=["white with black controls"],
    naming="Show as a small white 2-channel mixer for phones; never with the maker's logo.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R_CORNER,
    published=dict(
        width_mm=W,
        depth_mm=pub(217, "SPEC", "with the phono sockets at the rear and the knobs at the front"),
        height_mm=pub(46, "SPEC", "no part measured here reaches it, see gaps"),
        weight_kg=pub(0.23, "SPEC", "230 g; Engadget writes about 500 g"),
    ),
    measured=dict(
        case_height_mm=CASE_H,
        overall_height_mm=photo(37.9, "HERO+REAR1+FR1", "desk to the top of the fader caps", 1.3),
        overall_depth_mm=photo(216.4, "FLAT+HERO", "phono sockets to front knobs", 1.0),
        top_edge_round_mm=R_TOP,
        lower_edge_round_mm=R_LOW,
        seam_above_case_bottom_mm=SEAM,
        seam_near_corners_mm=SEAM_HI,
        front_wall_lean_in_mm=photo(0.7, "FR1+HERO", "the front wall stands back by this much at its foot", 0.4),
    ),
    feet=dict(count=4, dia_mm=13, centres_mm=[[13.9, 12.6], [96.1, 12.6], [13.9, 190.3], [96.1, 190.3]]),
    engine=dict(
        body_color="#f4f4f2",
        face_color="#f4f4f2",
        top_color="#f6f6f6",
        legend_color="#111111",
        legend_dim_color="#111111",
        top_roughness=0.22,
        top_metalness=0.0,
        body_roughness=0.22,
        edge_round_mm=4.0,
    ),
)
P.materials = [
    dict(part="both halves of the case", material="ABS (est)", finish="glossy, smooth", color="#f6f6f6", src="FLAT"),
    dict(
        part="underside after years",
        material="ABS (est)",
        finish="yellowed at the front, #d8bd9f in the photo",
        color="#ebebe9",
        src="UNDER",
    ),
    dict(part="knobs, caps, keys, slides", material="black plastic", finish="satin to glossy", color="#1e1e1e", src="FLAT"),
]
P.specs = dict(
    power="micro-USB, power supply in the box; 5 W typical, 10 W with full headphones",
    line_in="2 x 3.5 mm TRRS, -10 dBV nominal, 47 kOhm, 3 Vrms at most",
    mic_in="6.35 mm mono, 1 MOhm, 10 mVrms to 3 Vrms",
    line_out="2 x phono (RCA)",
    headphones="6.35 mm stereo, 125 mW into 32 Ohm",
    tone="+-15 dB at 80 Hz and 8 kHz",
    trim="+-15 dB",
    weight_kg=0.23,
)
P.io = [
    dict(panel="rear", what="3.5 mm TRRS socket, inputs 1 and 2", count=2),
    dict(panel="rear", what="phono socket, main out", count=2),
    dict(panel="rear", what="micro-USB, power only", count=1),
    dict(panel="front", what="6.35 mm socket, input 3 (microphone or guitar)", count=1),
    dict(panel="front", what="6.35 mm socket, headphones", count=1),
]
P.check("overall depth: phono sockets 5.6 + case 202.3 + front knobs 8.5", 216.4, 217, "SPEC", 1.0)
P.check(
    "depth of the case on the straight picture against the drawing of the guide, both at a width of 110",
    202.3,
    203.07,
    "TOP",
    1.0,
)
P.check(
    "overall height, desk to the top of the fader caps (the published figure is not reached, see gaps)", 37.9, 46, "SPEC", 1.0
)

# ==== references with the part of the picture that shows the place ==================================================================
CAMF = dict(HERO="hero", REAR1="a112", REAR2="a214", FR1="b57", SIDE1="c35", USED="m1")
CAM = {k: json.load(open(f"{RAW}/work/cam-{v}.json")) for k, v in CAMF.items()}


def see(key, shows, x, y, r, z0=None, z1=None):
    c, (z0, z1), q = CAM[key], (HF if z0 is None else z0, HF if z1 is None else z1), []
    for u in (-r, r):
        for v in (-r, r):
            for z in (z0, z1):
                w = [
                    x + u - 55 - c["camera_position_mm"][0],
                    DF / 2 - y - v - c["camera_position_mm"][1],
                    z - c["camera_position_mm"][2],
                ]
                a, b, t = (sum(m[i] * w[i] for i in range(3)) for m in c["rotation"])
                q.append((c["focal_px"] * a / t + c["centre_px"][0], c["focal_px"] * b / t + c["centre_px"][1]))
    w, h = c["frame"]
    return (
        key,
        shows,
        [
            max(0, round(min(a for a, _ in q))),
            max(0, round(min(b for _, b in q))),
            min(w, round(max(a for a, _ in q))),
            min(h, round(max(b for _, b in q))),
        ],
    )


# ==== 3. SHAPES =====================================================================================================================
def rr(w, d, r, n=8, at=(0, 0)):
    L = []
    for x, y, a in (
        (w / 2 - r, -d / 2 + r, 270),
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
    ):
        L += [
            [
                round(at[0] + x + r * math.cos(math.radians(a + 90 * i / n)), 3),
                round(at[1] + y + r * math.sin(math.radians(a + 90 * i / n)), 3),
            ]
            for i in range(n + 1)
        ]
    return L


arc = lambda r, z, up, n=8: [
    [
        round(r - r * math.cos(math.radians(90 * i / n)), 3) if up else round(r - r * math.sin(math.radians(90 * i / n)), 3),
        round(z + r * math.sin(math.radians(90 * i / n)) if up else z + r - r * math.cos(math.radians(90 * i / n)), 3),
    ]
    for i in range(n + 1)
]
OUTER = dict(
    inset=arc(1.35, 0, False) + arc(float(R_TOP), CH - float(R_TOP), True), w=WF, d=DF, r=float(R_CORNER)
)  # the whole case, both halves together
WALL = 2.0
ROOM = lambda z0, z1: dict(box=[WF - 2 * WALL, DF - 2 * WALL, z1 - z0], r=5.4, bevel=0.01, at=[0, 0, z0], cut=True)
E = DF / 2


def low(gap=0.0):  # what belongs to the lower half on a side wall, seen from the end [y, height]
    a, b = 8.9 - gap, 11.6 - gap
    return [[-E - 3, -2], [-E - 3, b], [-E + 11.4, b], [-E + 14.0, a], [E - 14.0, a], [E - 11.4, b], [E + 3, b], [E + 3, -2]]


side = lambda s, gap=0.0, **k: dict(side=low(gap), w=14.2, at=[s * 50.1, 0, 0], **k)
bore = lambda x, z, dia, front: dict(
    cyl=[dia, 9],
    at=[round(x - 55, 3), (E - 5) if front else -(E - 5), round(z - FF, 3)],
    axis=[0, 1 if front else -1, 0],
    cut=True,
)
slit = lambda x, z, w, h, front: dict(
    box=[w, 9, h], at=[round(x - 55, 3), (E - 1) if front else -(E - 1), round(z - FF - h / 2, 3)], cut=True
)

# where the sockets stand on the walls (x as on the top, z above the desk)
Z35 = down(-7.7, "REAR1+REAR2+USED", "centre of the plugs in the two 3.5 mm sockets", 0.7)
ZRCA = down(-8.6, "REAR1+REAR2", "centre of the phono plugs; 8.2 to 9.0 below the top face in single frames", 0.7)
ZPOW = down(-7.6, "REAR1+REAR2+REAR3", "slide fitted in four frames", 0.5)
ZUSB = est(12.1, "hidden by the plug in every frame; taken as level with the row of sockets", 1.5)
ZVOL = down(-7.5, "FR1+FR2+HERO", "centre of the volume knobs", 1.0)
Z635 = down(-7.75, "FR1+SIDE2+HERO", "centre of the plugs in the 6.35 mm sockets", 1.0)
X1, X2 = gx(12.37, "F437"), gx(96.93, "F438")
XR, XL = gx(65.20, "F453"), gx(80.71, "F460")
XPOW, XUSB = photo(X(32.75), "REAR1+REAR2", "middle of the window, its ends at 28.0 and 37.5 of the drawing", 0.5), photo(
    X(49.7), "USED+REAR1", "middle of the plug, 44.5 to 55.5; the label stands at 49.6", 1.0
)
XV3, XVH = gx(32.52, "F439"), gx(76.80, "F446")
XJ3, XJH = gx(10.90, "F436"), photo(X(98.0), "FLAT+TOP", "97.5 in the straight picture, 98.46 in the drawing", 0.6)
REAR_CUTS = [
    bore(float(X1), float(Z35), 5.5, False),
    bore(float(X2), float(Z35), 5.5, False),
    bore(float(XR), float(ZRCA), 10.0, False),
    bore(float(XL), float(ZRCA), 10.0, False),
    slit(float(XPOW), float(ZPOW), 9.4, 4.5, False),
    slit(float(XUSB), float(ZUSB), 8.4, 3.4, False),
]
FRONT_CUTS = [
    bore(float(XJ3), float(Z635), 10.6, True),
    bore(float(XJH), float(Z635), 10.6, True),
    bore(float(XV3), float(ZVOL), 6.8, True),
    bore(float(XVH), float(ZVOL), 6.8, True),
]
SCREWS = [(9.2, 23.7), (100.8, 23.7), (35.2, 173.5), (74.8, 173.5)]
FEET = [(13.9, 12.6), (96.1, 12.6), (13.9, 190.3), (96.1, 190.3)]

BLACK, WHITE, RED = "#1e1e1e", "#efefee", "#c01818"

# ==== 4. PIECES =====================================================================================================================
P.part(
    "upper_case",
    "Upper half of the case with its four walls",
    "chassis",
    dict(w=W, d=D, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=R_CORNER,
        top_edge_r=R_TOP,
        lower_edge_r=R_LOW,
        wall=est(WALL, "usual for a moulded case this size; no picture of the inside", 0.7),
        joint_x_from_each_end=photo(12, "REAR1+REAR2", "upright joint in the rear wall under the 3.5 mm sockets", 1.5),
        seam_z=SEAM,
        seam_z_near_corners=SEAM_HI,
        rear_wall_ends_z=est(
            2.0,
            "the video shows this wall down to the lower edge, the photo from below shows no joint on the underside, so it ends just above the rounded edge",
            1.0,
        ),
    ),
    profile=dict(
        kind="shell",
        base="underside of the case",
        c="photo",
        src=ALL,
        tol=0.8,
        solids=[
            OUTER,
            dict(box=[WF - 2 * float(R_TOP), DF - 2 * float(R_TOP), 30], r=FIELD_R, bevel=0.01, at=[0, 0, 5], cut=True),
            ROOM(-3, CH - 3),
            dict(box=[90, DF + 6, 3.15], r=0.01, bevel=0.001, at=[0, 0, -1.0], cut=True),
            side(1, cut=True),
            side(-1, cut=True),
        ]
        + REAR_CUTS
        + FRONT_CUTS,
    ),
    material="ABS (est)",
    colour="#f6f6f6",
    finish="glossy white, smooth",
    detail=[
        "One moulding with the top face; the flat field of the top is a piece of its own here (top_field) only so that its openings and print can be cut and laid by program.",
        "The rear wall between x 12 and x 98 belongs to this half down to about 2 above the underside (est, +-1); the front wall is taken to be the same (est).",
        "On each side wall the joint runs 8.9 above the underside and steps up to 11.6 in the last 11 to 14 mm before each corner.",
        "The rounded edge of the top is large and soft: R about 4.",
    ],
    refs=[
        see("REAR1", "rear right corner: edge, joint and step", 105, 5, 14, 1.5),
        see("SIDE1", "right side wall with its joint", 108, 40, 40, 1.5),
        ("FLAT", "outline and corners"),
        see("HERO", "front wall and rounded edges", 55, 200, 50, 1.5),
    ],
    build=[
        "Rounded box 110 x 202.3 x 20, corners R 7.4, top edge R 4, lower edge R 1.35.",
        "Hollow it to 2 mm.",
        "Take away the side strips below the joint line; leave a gap of 0.15.",
        "Bore the rear and front openings.",
        "Keep the top field flat inside the R 4.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside", "whether the front wall is divided like the rear wall"],
)
P.part(
    "top_field",
    "Top cover, flat field with all openings and the print",
    "plate",
    dict(
        w=photo(102, ALL, "width of the case less the rounded edges", 2),
        d=photo(194.3, ALL, "depth of the case less the rounded edges", 2),
        h=est(2.0, "usual wall of a moulded case", 0.7),
    ),
    look=dict(type="plate"),
    dims=dict(
        corner_r=photo(
            FIELD_R,
            "FLAT+UNDER+REAR1+REAR2+HERO",
            "corner of the case 7.4 less its rounded edge 4.0, so the field ends where the rounding begins, on all four corners",
            1.1,
        )
    ),
    material="ABS (est), one moulding with the upper half",
    colour="#f6f6f6",
    finish="glossy white, black screen print",
    detail=[
        "The field meets the rounded edge of the upper half without a step or line; join both.",
        "Openings: 3 slots 2.4 wide, 2 stadium holes for the CUE keys, 2 windows for the slides, 11 lamp holes, 7 shaft holes under the knobs.",
    ],
    refs=[("TOP", "every opening and all printing"), ("FLAT", "places of the openings on the real top"), ("HERO", "gloss")],
    build=[
        "Join it to the upper half; it is not a separate part on the unit.",
        "Cut one opening for every control.",
        "Print in one pass, black.",
    ],
    unknown=["thickness"],
)
P.part(
    "lower_case",
    "Lower half of the case",
    "chassis",
    dict(w=W, d=D, h=SEAM_HI),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=R_CORNER,
        lower_edge_r=R_LOW,
        label_field_w=photo(84.1, "UNDER", "sunk field round the label", 0.5),
        label_field_d=photo(56.2, "UNDER", "sunk field round the label", 0.5),
        label_field_depth=est(0.4, "a shallow step with a fine raised line round it", 0.3),
        screw_recess_dia=photo(6.5, "UNDER", "four round recesses", 0.4),
        screw_recess_depth=est(1.2, "the heads lie below the surface", 0.6),
        foot_rim_dia=photo(15, "UNDER", "raised ring round each foot", 0.4),
        foot_rim_h=est(1.0, "the clear foot stands a little proud of it", 0.6),
    ),
    profile=dict(
        kind="tray",
        base="underside of the case",
        c="photo",
        src="UNDER+SIDE1+SIDE2",
        tol=0.8,
        solids=[
            dict(OUTER, within=side(1, 0.15)),
            dict(OUTER, within=side(-1, 0.15)),
            ROOM(2, CH),
            dict(OUTER, within=dict(box=[86.0, DF + 6, 2.0], r=0.01, bevel=0.001)),
        ]  # the floor between the two side strips
        + [
            dict(box=[0.15, 3.0, 12.0], r=0.01, bevel=0.001, at=[q * 43.08, t * (E - 1.0), 2.0], cut=True)
            for q in (1, -1)
            for t in (1, -1)
        ]  # the upright joint
        + REAR_CUTS[:2]
        + FRONT_CUTS[:2]
        + [dict(cyl=[6.5, 2.2], at=[x - 55, round(y - E, 2), -1.0], cut=True) for x, y in SCREWS]
        + [dict(box=[84.1, 56.2, 2.4], r=1.2, bevel=0.01, at=[-0.33, round(140.75 - E, 2), -2.0], cut=True)]
        + [
            dict(
                rz=[[6.6, 0.1], [6.6, -0.8], [6.8, -1.0], [7.2, -1.0], [7.5, -0.7], [7.5, 0.1], [6.6, 0.1]],
                at=[x - 55, round(y - E, 2), 0],
            )
            for x, y in FEET
        ],
    ),
    material="ABS (est)",
    colour="#f3f3f0",
    finish="satin white",
    detail=[
        "The underside runs over its rounded edge without a joint; the photo from below shows none.",
        "Four raised rings hold the feet.",
        "Four screws in round recesses, two near the rear feet, two in front of the label.",
        "A sunk field with a fine raised line round it holds the label.",
        "The front third of the used unit has yellowed.",
    ],
    refs=[
        ("UNDER", "the whole underside"),
        see("SIDE1", "lower strip of the right side wall", 108, 40, 40, 1.5),
        ("SIDE2", "steps of the joint at both ends"),
    ],
    build=[
        "Take the lower part of the same rounded box: a floor 2 thick and a strip up to the joint on each side.",
        "Sink the label field and the screw recesses.",
        "Add the four rings.",
    ],
    unknown=["vents: none seen", "wall thickness"],
)
P.part(
    "foot",
    "Clear rubber foot",
    "foot",
    dict(dia=photo(13, "UNDER", "clear disc inside its ring", 0.3), h=FOOT),
    look=dict(type="foot"),
    dims=dict(ring_line_dia=photo(9.6, "UNDER", "faint ring in the disc", 0.6)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [6.5, 0], [6.5, 1.1], [6.1, 1.4], [5.0, 1.5], [0, 1.5]],
        base="underside of the case",
        c="est",
        src=None,
        tol=1.0,
    ),
    material="clear soft rubber (est)",
    colour="#e0ddba",
    finish="glossy, see-through, yellowed",
    refs=[("UNDER", "all four feet"), ("SIDE2", "thin gap under the case")],
    build=["Low disc with a soft edge, slightly see-through."],
    unknown=["height"],
)
P.part(
    "case_screw",
    "Case screw, six-lobe drive",
    "screw",
    dict(dia=photo(4.8, "UNDER", "head", 0.3), h=est(1.0, "low head", 0.5)),
    look=dict(type="screw"),
    dims=dict(drive_dia=photo(2.4, "UNDER", "six-lobe hole", 0.3)),
    profile=dict(
        kind="head",
        base="floor of the recess",
        c="photo",
        src="UNDER",
        tol=0.4,
        solids=[dict(rz=[[0, 0], [2.4, 0], [2.4, 0.5], [2.1, 0.85], [1.5, 1.0], [0, 1.0]])]
        + [dict(box=[2.3, 0.62, 1.2], at=[0, 0, 0.35], turn=t, cut=True) for t in (0, 60, 120)],
    ),
    material="zinc-plated steel",
    colour="#99a9a4",
    finish="bright",
    refs=[("UNDER", "all four heads"), ("SIDE2", "nothing of them is seen from the side")],
    build=["Turn the head, cut the star with three bars at 60 degrees."],
    unknown=["thread and length"],
)
INK = "#20201f"
LX = lambda u: round(
    -(99 - u / 20.8 - 54.25), 2
)  # label sheet: px of the enlarged flat photo -> mm from the middle of the label, as it is read
LY = lambda v: round(110 + v / 20.8 - 140.55, 2)
lbox = lambda a, b, c, d: [LX(a), LY(b), LX(c), LY(d)]
bar = lambda a, b, c, d, t=0.25: dict(
    box=[max(t, round(LX(c) - LX(a), 2)), max(t, round(LY(d) - LY(b), 2)), 0.03],
    r=0.05,
    bevel=0.005,
    at=[round((LX(a) + LX(c)) / 2, 2), round((LY(b) + LY(d)) / 2, 2), 0.1],
    colour=INK,
)


def frame(a, b, c, d, r=0.5, t=0.2):
    w, h, m = LX(c) - LX(a), LY(d) - LY(b), (round((LX(a) + LX(c)) / 2, 2), round((LY(b) + LY(d)) / 2, 2))
    return dict(xy=rr(w, h, r, 3), holes=[rr(w - 2 * t, h - 2 * t, max(0.1, r - t), 3)], h=0.03, at=[m[0], m[1], 0.1], colour=INK)


LABEL_TEXT = [
    ("INPUT", 182, 145, 338, 185),
    ("1", 253, 284, 266, 302),
    ("2 mono signals from Device 1 feed Input 1", 177, 408, 838, 441),
    ("and Input 2 - with compatible apps", 177, 447, 750, 478),
    ("INPUT", 993, 145, 1150, 185),
    ("1   2", 1043, 288, 1101, 307),
    ("2 stereo signals from Devices 1 and 2 feed", 985, 408, 1655, 441),
    ("Input 1 and Input 2", 985, 447, 1282, 478),
    ("X-SYNC", 158, 553, 355, 594),
    ("OFF", 208, 608, 306, 648),
    ("3 (filled triangle down, open triangle up) 1", 207, 680, 303, 698),
    ("Input 3 feeds Device 1 for real time audio", 153, 855, 797, 886),
    ("processing - with compatible apps - Input 2", 153, 892, 872, 925),
    ("feeds Channel 2", 153, 930, 410, 960),
    ("X-SYNC", 969, 553, 1167, 594),
    ("ON", 1030, 608, 1107, 648),
    ("1 (triangles) 2", 1019, 680, 1118, 698),
    ("2 (triangles) 1", 1019, 710, 1116, 728),
    ("Input 1 feeds Device 2 and Input 2 feeds", 975, 855, 1612, 886),
    ("Device 1 to allow cross-sync - with", 975, 892, 1530, 925),
    ("compatible apps - Input 3 feeds Master", 975, 930, 1614, 960),
    ("N12553", 618, 1070, 720, 1095),
    ("P/N: IK000015", 776, 1020, 1032, 1050),
    ("U/N: (six-digit unit number)", 776, 1065, 1003, 1095),
    ("Made in Italy", 776, 1107, 1008, 1140),
]
P.part(
    "type_label",
    "Label on the underside",
    "label",
    dict(w=photo(80.8, "UNDER", "silver sheet", 0.5), d=photo(52.9, "UNDER", "silver sheet", 0.5), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="sticker",
        base="floor of the sunk field",
        c="photo",
        src="UNDER",
        tol=0.5,
        solids=[
            dict(xy=rr(80.8, 52.9, 1.2, 4), h=0.1),
            bar(135, 499, 1688, 504),
            bar(140, 987, 1688, 991),
            bar(917, 122, 920, 475),
            bar(920, 530, 923, 970),
        ]
        + [
            frame(*q)
            for q in (
                (459, 177, 517, 277),
                (591, 177, 700, 377),
                (1239, 177, 1297, 277),
                (1372, 178, 1483, 378),
                (1557, 178, 1615, 279),
                (449, 590, 508, 691),
                (583, 591, 692, 789),
                (767, 590, 825, 691),
                (1272, 590, 1330, 691),
                (1406, 591, 1515, 789),
                (1589, 590, 1648, 691),
            )
        ]
        + [frame(*q, r=0.3) for q in ((241, 202, 278, 271), (1031, 208, 1067, 277), (1076, 208, 1112, 277))],
    ),
    material="silver polyester film (est)",
    colour="#c4c5c0",
    finish="satin silver, black print",
    printed=dict(
        how="boxes in mm from the middle of the label, as it is read: x right, y down",
        color=INK,
        words=[dict(text=t, box=lbox(*q)) for t, *q in LABEL_TEXT],
        signs=[
            dict(what="CE mark", box=lbox(168, 1027, 320, 1133)),
            dict(what="crossed-out wheeled bin with bar", box=lbox(374, 1012, 483, 1152)),
            dict(what="C-tick mark", box=lbox(531, 1048, 597, 1117)),
            dict(what="microphone and guitar, twice", box=lbox(420, 730, 528, 790)),
            dict(what="microphone and guitar, second", box=lbox(1241, 730, 1352, 790)),
        ],
        leave_blank=[
            dict(what="maker logo iRig MIX", box=lbox(1094, 1022, 1397, 1155)),
            dict(what="maker logo, black field", box=lbox(1451, 1010, 1667, 1147)),
        ],
    ),
    detail=[
        "Four small line drawings show the unit as a frame with 1, 2, 3 and two faders, phones as rounded frames, and thin arrows between them."
    ],
    refs=[("UNDER", "the whole label", [420, 1000, 1130, 1420]), ("LIST", "the same four set-ups in words")],
    build=["Flat sheet, R 1.2.", "Print the words, frames and rules; leave both logos and the unit number blank."],
    unknown=["smallest signs are blurred in the photo"],
)

GROOVES = [180 + k * 360 / 7 for k in range(7)]


def knob_solids(rib):
    L = [
        dict(rz=[[0, 0.4], [5.3, 0.4], [5.5, 0.6], [5.05, 12.3], [4.95, 12.9], [4.6, 13.2], [4.3, 13.2], [4.22, 13.0], [0, 13.0]])
    ]
    for a in GROOVES:
        t = math.radians(a)
        L.append(
            dict(
                box=[1.38, 1.0, 11.2],
                r=0.3,
                bevel=0.01,
                at=[round(5.62 * math.sin(t), 3), round(-5.62 * math.cos(t), 3), 0.3],
                turn=round(a, 2),
                cut=True,
            )
        )
    return L + [
        dict(
            side=[[-5.95, 0.5], [-5.55, 13.3], [-5.3, 13.65], [-0.35, 13.65], [-0.35, 12.5], [-4.4, 12.5], [-4.9, 0.5]],
            w=1.38,
            colour=rib,
        )
    ]


for pid, name, rib, code in (
    ("knob_red", "Knob with a red rib (GAIN, MASTER)", RED, "red"),
    ("knob_white", "Knob with a white rib (TREBLE, BASS)", WHITE, "white"),
):
    P.part(
        pid,
        name,
        "knob",
        dict(
            dia=photo(11.0, "HERO+REAR1+REAR2+FR1", "foot, seven outlines fitted", 0.3),
            h=photo(13.3, "HERO+REAR1+REAR2+FR1+SIDE1", "views at 16 to 51 degrees agree on 13.0 to 13.4", 0.4),
            top_dia=photo(10.0, "HERO+REAR1+REAR2", "upper edge", 0.3),
        ),
        look=dict(type="knob", style="pointer", cap_color=BLACK, body_color=BLACK, line_color=rib),
        dims=dict(
            opening_dia=est(7.0, "shaft hole hidden under the knob", 1.0),
            top_disc_dia=drw(8.5, "TOP", "F608", 0.2),
            pointer_w=drw(1.37, "TOP", "F629", 0.1),
            rib_rise=est(0.4, "the rib stands a little above the disc in the close views", 0.2),
            groove_w=drw(1.37, "TOP", "F611", 0.15),
            groove_depth=est(0.35, "shallow", 0.2),
            gap_to_panel=est(0.4, "dark line under the knob", 0.3),
        ),
        profile=dict(
            kind="turned and grooved",
            base="top face of the case",
            c="photo",
            src="HERO+REAR1+REAR2+FR1",
            tol=0.3,
            solids=knob_solids(rib),
        ),
        material="hard plastic",
        colour=f"{BLACK} body, {rib} rib",
        finish="satin black",
        printed=None,
        detail=[
            "Seven shallow grooves, 51.4 degrees apart, first one opposite the rib; broad flats between them.",
            "The disc on top lies a little lower than its rim.",
            f"The {code} rib runs from the middle of the top over the edge and down the side to the foot.",
        ],
        motion=dict(
            kind="rotate", axis="z", range_deg=drw(306, "TOP", "from the dot at 207.6 to the dot at 153.5 degrees", 4), rest_deg=0
        ),
        mount="push fit on a pot shaft (est)",
        refs=[
            ("TOP", "plan: disc, grooves, rib"),
            see("REAR2", "MASTER from behind", 55, Y(25.28), 7, HF, HF + 13.5),
            see("REAR1", "TREBLE and GAIN of channel 2", X(84.83), Y(35), 12, HF, HF + 13.5),
            see("HERO", "GAIN of channel 1", X(24.38), Y(25.28), 7, HF, HF + 13.5),
            see("USED", "MASTER on the used unit", 55, Y(25.28), 7, HF, HF + 13.5),
        ],
        build=[
            "Turn the body: 11.0 at the foot, 10.0 at the top.",
            "Cut seven grooves.",
            "Sink the top disc by 0.2.",
            "Add the rib as a piece of its own colour.",
        ],
        unknown=["shaft"],
        **(dict(same_as="knob_red") if code == "white" else {}),
    )

WIDE = [
    [-9.45, 0.7],
    [-9.2, 5.0],
    [-8.95, 12.0],
    [-8.85, 15.9],
    [-8.4, 16.4],
    [8.4, 16.4],
    [8.85, 15.9],
    [8.95, 12.0],
    [9.2, 5.0],
    [9.45, 0.7],
]
NARROW = [
    [-4.38, 0.7],
    [-3.6, 5.0],
    [-2.85, 10.0],
    [-2.3, 15.2],
    [-1.9, 16.4],
    [1.9, 16.4],
    [2.3, 15.2],
    [2.85, 10.0],
    [3.6, 5.0],
    [4.38, 0.7],
]
grown = [[round(x + (0.06 if x > 0 else -0.06), 2), round(z + (0.05 if z > 16 else 0), 2)] for x, z in WIDE]
CAPS = "HERO+REAR1+FR1+USED"
P.part(
    "fader_cap",
    "Fader cap (both channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(18.9, CAPS, "foot, long side; top 17.7", 0.4),
            d=photo(8.8, CAPS, "foot, short side; top 4.2", 0.4),
            h=photo(16.4, CAPS, "corners of five caps in four pictures, 0.5 mm rms", 0.5),
            color=BLACK,
            line=True,
            line_color="#f5f5f5",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=photo(17.7, CAPS, "upper edge, long side", 0.4),
        top_d=photo(4.2, CAPS, "upper edge, short side", 0.4),
        line_w=photo(17.7, CAPS, "whole length of the top and down both ends", 0.4),
        line_d=photo(1.5, "FLAT+REAR1", "white stripe", 0.2),
        gap_to_panel=photo(0.7, CAPS, "foot above the top face", 0.4),
    ),
    profile=dict(
        kind="wedge",
        base="top face of the case",
        c="photo",
        src=CAPS,
        tol=0.5,
        solids=[
            dict(pts=WIDE, d=8.8, within=dict(side=NARROW, w=20)),
            dict(pts=grown, d=1.5, colour="#f5f5f5"),
            dict(box=[4.0, 1.2, 3.2], r=0.2, at=[0, 0, -2.0], colour="#2a2a2a"),
        ],
    ),
    material="plastic",
    colour=BLACK,
    finish="glossy black, white stripe",
    detail=[
        "Wedge with slightly hollow long sides: 4.2 deep at the top, 8.8 at the foot.",
        "The white stripe lies between two black halves and runs over the top and down both ends.",
        "Corners are crisp, about R 0.4.",
    ],
    motion=dict(kind="slide", travel_mm=drw(60, "TOP", "first to last scale line, 60.6 units", 0.5)),
    mount="push fit on the tongue of the fader (est)",
    refs=[
        ("TOP", "plan"),
        see("REAR1", "cap of channel 2, end and face", X(84.83), Y(125.9), 12, HF, HF + 16.4),
        see("HERO", "crossfader cap", X(54.62), Y(183.1), 12, HF, HF + 16.4),
        see("SIDE1", "cap from the side: the wedge", X(84.83), Y(125.9), 14, HF, HF + 16.4),
        see("FR1", "caps from the front right", X(84.83), Y(125.9), 14, HF, HF + 16.4),
    ],
    build=["Pull both outlines and keep what they share.", "Lay the white stripe in, flush.", "Round the edges by 0.4."],
    unknown=["tongue under the cap"],
)
P.part(
    "slot_backing",
    "Dark strip under a fader slot",
    "panel",
    dict(
        w=est(6.0, "only black is seen through the slot", 2),
        d=drw(72, "TOP", "a little longer than the slot F655", 1),
        h=est(1.0, "stands for the body of the slide fader", 0.5),
    ),
    look=dict(type="other"),
    material="not visible",
    colour="#131313",
    finish="matt black",
    refs=[("FLAT", "black slots"), see("HERO", "slot of channel 1", X(24.4), Y(150), 14)],
    build=["Plain dark strip 3 mm below the top face, so that the slot looks black."],
    unknown=["the real fader"],
)
P.part(
    "key_cue",
    "CUE key",
    "button",
    dict(
        w=photo(10.5, "HERO+REAR1+FLAT", "foot", 0.3),
        d=photo(6.15, "HERO+REAR1+FLAT", "foot", 0.3),
        h=photo(3.9, "HERO+REAR1+REAR2+FR1", "outline fitted", 0.4),
    ),
    look=dict(type="button", style="transport", shape="stadium", cap_color=BLACK),
    dims=dict(
        opening_w=drw(11.0, "TOP", "F456", 0.2),
        opening_d=drw(6.6, "TOP", "F456", 0.2),
        opening_corner_r=drw(3.0, "TOP", "F456", 0.2),
        top_edge_r=photo(1.1, "REAR1+REAR3", "soft upper edge with a long highlight", 0.4),
        corner_r=drw(3.0, "TOP", "F456", 0.2),
    ),
    profile=dict(
        kind="rounded key",
        base="top face of the case",
        c="photo",
        src="HERO+REAR1+REAR3",
        tol=0.4,
        solids=[
            dict(
                inset=[[0.05, -1.5], [0.05, 2.6]] + [[round(0.05 + q[0], 3), q[1]] for q in arc(1.2, 2.7, True)],
                w=10.5,
                d=6.15,
                r=3.0,
            )
        ],
    ),
    material="plastic",
    colour=BLACK,
    finish="glossy black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "small push key that locks or toggles", 0.6)),
    refs=[
        ("TOP", "plan and opening"),
        see("REAR1", "CUE key of channel 2", X(84.75), Y(85.6), 9, HF, HF + 4),
        see("HERO", "CUE key of channel 1", X(24.2), Y(85.6), 9, HF, HF + 4),
    ],
    build=["Stadium 10.5 x 6.15, sides upright, upper edge R 1.2."],
    unknown=["travel", "whether the lamp shows a locked key"],
)


def slide_top(w, d, sw, sd, h, x, ribs):
    """a window with a dark frame, a grey floor and the ribbed slide; heights from the top face"""
    L = [
        dict(xy=rr(w - 0.1, d - 0.1, 0.2, 2), holes=[rr(w - 1.2, d - 1.0, 0.1, 2)], h=2.2, at=[0, 0, -2.4], colour="#151515"),
        dict(box=[w - 0.4, d - 0.4, 0.6], r=0.2, bevel=0.01, at=[0, 0, -3.0], colour="#4a4a4b"),
    ]
    L.append(dict(box=[sw, sd, h + 2.3], r=0.25, bevel=0.2, at=[x, 0, -2.3], colour="#232323"))
    p = sw / ribs
    return L + [
        dict(
            box=[p * 0.45, sd - 0.3, 0.25],
            r=0.05,
            bevel=0.05,
            at=[round(x - sw / 2 + p * (i + 0.5), 3), 0, h - 0.05],
            colour="#1a1a1a",
        )
        for i in range(ribs)
    ]


P.part(
    "slide_input",
    "INPUT slide switch",
    "switch",
    dict(
        w=photo(13.0, "FLAT+SWITCH", "window; the drawing gives 13.0 too", 0.3),
        d=photo(6.0, "FLAT+SWITCH", "window", 0.3),
        h=photo(3.8, "HERO+FR1+REAR1", "top of the slide, six outlines fitted", 0.4),
    ),
    look=dict(type="switch", style="slide", positions=2, lever_color="#232323"),
    dims=dict(
        opening_w=photo(13.0, "FLAT", "window", 0.3),
        opening_d=photo(6.0, "FLAT", "window", 0.3),
        opening_corner_r=est(0.3, "sharp corners", 0.2),
        slider_w=photo(6.75, "HERO+FR1+REAR1", "ribbed slide", 0.3),
        slider_d=photo(3.95, "HERO+FR1+REAR1", "ribbed slide", 0.3),
        frame_w=drw(0.6, "TOP", "F454 and F464", 0.15),
        floor_below=est(2.4, "in the shade", 1.0),
    ),
    profile=dict(
        kind="slide in a window",
        base="top face of the case",
        c="photo",
        src="HERO+FR1+REAR1+SWITCH",
        tol=0.4,
        solids=slide_top(13.0, 6.0, 6.75, 3.95, 3.8, 2.3, 7),
    ),
    material="plastic",
    colour="#232323 slide, #4a4a4b floor",
    finish="satin black",
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=photo(5.0, "SWITCH+HERO", "left and right place of the slide", 0.4),
        shown="right (two devices)",
    ),
    detail=["The slide has fine ribs across; drawn in the right position."],
    refs=[
        ("SWITCH", "both slides from above"),
        ("TOP", "window and ribs"),
        see("REAR2", "slide from behind", X(56.7), Y(45.3), 8, HF, HF + 4),
    ],
    build=["Window 13 x 6 with a dark frame.", "Slide 6.75 x 3.95, 3.8 high, seven ribs."],
    unknown=["depth of the window"],
)
P.part(
    "slide_xsync",
    "X-SYNC slide switch",
    "switch",
    dict(
        w=photo(9.6, "FLAT+SWITCH", "window; the drawing gives 9.5", 0.3),
        d=photo(4.95, "FLAT+SWITCH", "window", 0.3),
        h=photo(4.5, "HERO+FR1+REAR1", "top of the slide, outlines fitted", 0.5),
    ),
    look=dict(type="switch", style="slide", positions=2, lever_color="#232323"),
    dims=dict(
        opening_w=photo(9.6, "FLAT", "window", 0.3),
        opening_d=photo(4.95, "FLAT", "window", 0.3),
        opening_corner_r=est(0.3, "sharp corners", 0.2),
        slider_w=photo(4.1, "HERO+FR1+REAR1", "ribbed slide", 0.3),
        slider_d=photo(3.7, "HERO+FR1+REAR1", "ribbed slide", 0.3),
        frame_w=drw(0.6, "TOP", "F455 and F475", 0.15),
        floor_below=est(2.4, "in the shade", 1.0),
    ),
    profile=dict(
        kind="slide in a window",
        base="top face of the case",
        c="photo",
        src="HERO+FR1+REAR1+SWITCH",
        tol=0.4,
        solids=slide_top(9.6, 4.95, 4.1, 3.7, 4.5, 2.15, 6),
    ),
    material="plastic",
    colour="#232323 slide, #4a4a4b floor",
    finish="satin black",
    motion=dict(
        kind="slide", axis="x", travel_mm=photo(3.7, "SWITCH+HERO", "left and right place of the slide", 0.4), shown="right (ON)"
    ),
    refs=[
        ("SWITCH", "both slides from above"),
        ("TOP", "window and ribs"),
        see("REAR2", "slide from behind", X(56.5), Y(65.3), 8, HF, HF + 5),
    ],
    build=["Window 9.6 x 4.95 with a dark frame.", "Slide 4.1 x 3.7, 4.5 high, six ribs."],
    unknown=["depth of the window"],
)
for pid, code, glow in (("led_red", "red", "#e01010"), ("led_yellow", "yellow", "#e4bd0c"), ("led_green", "green", "#52b03f")):
    P.part(
        pid,
        f"Lamp, {code}, 3 mm",
        "led",
        dict(
            dia=drw(3.17, "TOP", "F694 to F704; six lamps fitted in the angled picture give 3.3", 0.2),
            h=photo(0.55, "HERO", "dome above the top face, six lamps fitted", 0.25),
        ),
        look=dict(type="led", color=glow),
        dims=dict(opening_dia=drw(3.25, "TOP", "F694", 0.2)),
        profile=dict(
            kind="revolve",
            rz=[[0, -1.0], [1.55, -1.0], [1.55, 0.02], [1.42, 0.25], [1.05, 0.44], [0.55, 0.53], [0, 0.55]],
            base="top face of the case",
            c="photo",
            src="HERO",
            tol=0.25,
        ),
        material="tinted clear plastic",
        colour=glow,
        finish="glossy",
        light=dict(colour=glow, where="the whole dome"),
        refs=[("TOP", "all eleven places"), ("REAR3", "lit lamps on a real unit"), ("FLAT", "colours")],
        build=["Low dome, light from inside, tinted."],
        **(dict(same_as="led_red") if code != "red" else {}),
    )
P.part(
    "phono",
    "Phono socket",
    "socket",
    dict(
        dia=drw(8.27, "TOP", "F453, outer wall of the sleeve", 0.2),
        protrude=photo(5.5, "FLAT+HERO", "end of the sleeve in front of the wall; the drawing gives 4.7", 0.5),
    ),
    look=dict(type="socket", style="rca"),
    dims=dict(
        collar_dia=photo(9.9, "REAR1+REAR2", "dark ring round the sleeve", 0.6),
        sleeve_wall=est(0.4, "rolled metal", 0.2),
        centre_hole_dia=est(3.4, "for the pin of a phono plug", 0.3),
    ),
    profile=dict(
        kind="sleeve",
        base="rear wall",
        c="drw",
        src="TOP+FLAT",
        tol=0.5,
        solids=[
            dict(rz=[[0, -1.5], [4.95, -1.5], [4.95, 0.3], [4.7, 0.5], [0, 0.5]], colour="#161616"),
            dict(
                rz=[[3.7, 0], [4.13, 0], [4.13, 4.9], [3.75, 5.5], [3.45, 5.5], [3.7, 4.9], [3.7, 0]],
                colour="#b9b4aa",
                metal=True,
            ),
            dict(rz=[[1.7, 0.4], [3.6, 0.4], [3.6, 4.6], [1.7, 4.6], [1.7, 0.4]], colour="#191919"),
        ],
    ),
    material="nickel-plated sleeve, plastic inside",
    colour="#b9b4aa sleeve, #161616 collar",
    finish="bright metal",
    refs=[("TOP", "plan"), ("FLAT", "both sleeves from above"), see("REAR1", "both sockets with plugs in", X(73), 0, 14, 3, 22)],
    build=["Sleeve 8.3 outside with a rounded end.", "Dark collar behind it.", "Plastic core with the centre hole."],
    unknown=["colour of the core: plugs cover it in every picture"],
)
P.part(
    "jack_35",
    "3.5 mm socket",
    "socket",
    dict(dia=drw(5.26, "TOP", "F437", 0.2), protrude=drw(0.4, "TOP", "F437", 0.15)),
    look=dict(type="socket", style="minijack"),
    dims=dict(hole_dia=est(3.6, "takes a 3.5 mm plug", 0.1)),
    profile=dict(
        kind="bush",
        base="rear wall",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[
            dict(rz=[[1.8, -4], [2.63, -4], [2.63, 0.3], [2.5, 0.4], [1.8, 0.4], [1.8, -4]]),
            dict(cyl=[3.7, 0.4], at=[0, 0, -4.2], colour="#050505"),
        ],
    ),
    material="black plastic",
    colour="#141414",
    finish="satin black",
    refs=[
        ("TOP", "width and how far it stands out"),
        see("REAR1", "socket 2 with a plug in", X(96.9), 0, 9, 5, 22),
        see("REAR2", "socket 1 with a plug in", X(12.4), 0, 9, 5, 22),
    ],
    build=["Short black bush with a hole of 3.6."],
    unknown=["face without a plug"],
)
P.part(
    "micro_usb",
    "Micro-USB socket (DC IN)",
    "socket",
    dict(
        w=est(7.6, "usual width of a micro-USB B shell; the plug hides it", 0.4),
        hgt=est(2.6, "usual height of a micro-USB B shell", 0.4),
        protrude=est(0.1, "about level with the wall", 0.6),
    ),
    look=dict(type="socket", style="usb_micro"),
    dims=dict(wall_opening_w=est(8.4, "shell and a little air", 1.0), wall_opening_h=est(3.4, "shell and a little air", 1.0)),
    profile=dict(
        kind="shell",
        base="rear wall",
        c="est",
        src=None,
        tol=1.0,
        solids=[
            dict(
                pts=[[-3.8, 0.7], [-3.8, 1.3], [3.8, 1.3], [3.8, 0.7], [2.9, -1.3], [-2.9, -1.3]],
                d=5,
                axis=[0, 1, 0],
                at=[0, 0, -2.4],
                colour="#b9b9b6",
                metal=True,
            ),
            dict(box=[6.0, 1.2, 0.3], at=[0, -0.15, -0.05], r=0.1, colour="#0b0b0b"),
        ],
    ),
    material="steel shell",
    colour="#b9b9b6",
    finish="bright",
    refs=[
        ("LIST", "names it: micro-USB power socket"),
        ("USED", "plug in the socket"),
        see("REAR1", "black plug left of the POWER slide", X(50), 0, 9, 5, 22),
    ],
    build=["Shared part for micro-USB B."],
    unknown=["height on the wall", "which way up"],
)
P.part(
    "slide_power",
    "POWER slide switch",
    "switch",
    dict(
        w=photo(9.4, "REAR1+REAR2", "window in the rear wall, 28.0 to 37.5 of the drawing", 0.6),
        hgt=photo(4.5, "REAR1+REAR2", "window, 5.5 to about 10 below the top face", 0.8),
        protrude=photo(2.45, "REAR1+REAR2+REAR3", "slide, four outlines fitted", 0.4),
    ),
    look=dict(type="switch", style="slide", positions=2, lever_color="#1a1a1a"),
    dims=dict(
        slider_w=photo(4.05, "REAR1+REAR2+TOP", "slide; the drawing gives 4.0", 0.3),
        slider_h=photo(3.05, "REAR1+REAR2", "slide", 0.3),
    ),
    profile=dict(
        kind="slide in a window",
        base="rear wall",
        c="photo",
        src="REAR1+REAR2+REAR3",
        tol=0.5,
        solids=[
            dict(box=[9.2, 4.3, 0.6], r=0.2, bevel=0.01, at=[0, 0, -1.6], colour="#111111"),
            dict(box=[4.05, 3.05, 3.9], r=0.25, bevel=0.2, at=[1.95, 0, -1.45], colour="#1a1a1a"),
        ]
        + [
            dict(box=[0.35, 2.7, 0.25], r=0.05, bevel=0.05, at=[round(1.95 + (i - 2) * 0.75, 2), 0, 2.4], colour="#111111")
            for i in range(5)
        ],
    ),
    material="plastic",
    colour="#1a1a1a",
    finish="satin black",
    motion=dict(
        kind="slide",
        axis="x",
        travel_mm=photo(3.2, "REAR1+TOP", "place in the video less the place in the drawing", 0.8),
        shown="off: at x 31.3, to the right as you look at the rear wall",
    ),
    detail=[
        "Five fine ribs at its end, as in the drawing.",
        "The guide: slide it to the right to turn it on (seen from above, toward DC IN).",
    ],
    refs=[
        ("TOP", "plan with ribs"),
        see("REAR1", "slide and window", X(33), 0, 7, 8, 20),
        see("REAR2", "slide and window", X(33), 0, 7, 8, 20),
    ],
    build=["Window 9.4 x 4.5 in the rear wall, dark floor.", "Slide 4.05 x 3.05, 2.45 proud."],
    unknown=["marks for on and off: none seen"],
)
TOOTH = [
    [round(q * math.sin(2 * math.pi * (i + s) / 18), 3), round(-q * math.cos(2 * math.pi * (i + s) / 18), 3)]
    for i in range(18)
    for q, s in ((3.03, -0.22), (3.03, 0.22), (2.78, 0.34), (2.78, 0.66))
]
P.part(
    "knob_volume",
    "Volume knob in the front wall",
    "knob",
    dict(
        dia=drw(6.1, "TOP", "F439; the angled picture gives 5.95", 0.2),
        protrude=photo(8.4, "HERO+TOP+FLAT", "end face in front of the wall; the drawing gives 8.0", 0.4),
    ),
    look=dict(type="knob", style="knurled", cap_color=BLACK, body_color=BLACK),
    dims=dict(wall_hole_dia=est(6.8, "a little air round the knob", 0.4), rib_pitch=drw(1.02, "TOP", "F440 to F445", 0.1)),
    profile=dict(
        kind="fluted rod",
        base="front wall",
        c="drw",
        src="TOP+HERO",
        tol=0.3,
        solids=[dict(xy=TOOTH, h=11.0, at=[0, 0, -3.0]), dict(rz=[[0, 7.9], [2.7, 7.9], [2.7, 8.2], [2.5, 8.4], [0, 8.4]])],
    ),
    material="plastic",
    colour=BLACK,
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual for a pot", 20)),
    detail=["Fine ribs along its whole length.", "No pointer seen."],
    refs=[
        ("TOP", "plan with ribs"),
        see("HERO", "both knobs from above", X(54.6), 205, 28, 8, 20),
        ("FR2", "both knobs in the front wall"),
        ("FLAT", "length"),
    ],
    build=["Rod 6.1 thick with about 18 ribs, 8.4 proud, end edge broken."],
    unknown=["exact number of ribs", "pointer"],
)
P.part(
    "jack_635",
    "6.35 mm socket",
    "socket",
    dict(dia=drw(10.1, "TOP", "F435; frames give 10.1 to 10.6", 0.4), protrude=drw(0.45, "TOP", "F435", 0.15)),
    look=dict(type="socket", style="jack"),
    dims=dict(hole_dia=est(6.6, "takes a 6.35 mm plug", 0.2)),
    profile=dict(
        kind="bush",
        base="front wall",
        c="drw",
        src="TOP",
        tol=0.3,
        solids=[
            dict(rz=[[3.3, -5], [5.05, -5], [5.05, 0.3], [4.9, 0.45], [3.6, 0.45], [3.3, 0.1], [3.3, -5]]),
            dict(cyl=[6.8, 0.4], at=[0, 0, -5.2], colour="#050505"),
        ],
    ),
    material="black plastic",
    colour="#141414",
    finish="satin black",
    refs=[
        ("TOP", "width and how far it stands out"),
        see("HERO", "both sockets with red plugs in", X(54.6), 203, 48, 4, 22),
        ("SIDE2", "socket for headphones with a plug in"),
    ],
    build=["Round black bush with a hole of 6.6."],
    unknown=["face without a plug"],
)

# ==== 5. PLACES =====================================================================================================================
P.place("lower_case", "case.lower", 55, DF / 2, FOOT, note="z = underside of the case; the rings of the feet reach 1.0 below it")
P.place("upper_case", "case.upper", 55, DF / 2, FOOT, parent="case.lower")
P.place("top_field", "case.top_field", 55, DF / 2, HF - 2.0, parent="case.upper")
for i, (x, y) in enumerate(FEET, 1):
    P.place(
        "foot",
        f"bottom.foot_{i}",
        photo(x, "UNDER", "middle of the disc", 0.6),
        photo(y, "UNDER", "middle of the disc", 0.8),
        FOOT,
        face="bottom",
        parent="case.lower",
        note="z = level it is stuck on",
    )
for i, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"bottom.screw_{i}",
        photo(x, "UNDER", "middle of the head", 0.6),
        photo(y, "UNDER", "middle of the head", 0.8),
        FF + 1.2,
        face="bottom",
        parent="case.lower",
        note="z = floor of its recess",
    )
P.place(
    "type_label",
    "bottom.label",
    photo(54.25, "UNDER", "middle of the sheet", 0.6),
    photo(140.55, "UNDER", "middle of the sheet", 0.8),
    FF + 0.4,
    face="bottom",
    rot=180,
    parent="case.lower",
    note="read with the rear wall up; z = floor of the sunk field",
)

KN = dict(gain=25.28, treble=45.44, bass=65.58)
for ch, x in ((1, 24.38), (2, 84.83)):
    for w, y in KN.items():
        P.put(
            "knob_red" if w == "gain" else "knob_white",
            f"ch{ch}.{w}",
            (gx(x), gy(y)),
            f"channel_{ch}",
            f"{w.upper()}, channel {ch}",
            label=w.upper(),
            manual_ref="7" if w == "gain" else "8",
            sweep_deg=[207.6 - 360, 153.5],
        )
P.put(
    "knob_red", "master.level", (gx(54.67), gy(25.28)), "master", "MASTER level", label="MASTER", sweep_deg=[207.6 - 360, 153.5]
)
for ch, x, xs in ((1, 24.39, 24.2), (2, 84.83, 84.75)):
    P.put(
        "key_cue",
        f"ch{ch}.cue",
        (px_(xs, "foot of the key"), py(85.6, "foot of the key")),
        f"channel_{ch}",
        f"CUE, channel {ch}",
        label="CUE",
    )
    P.put(
        "fader_cap",
        f"ch{ch}.fader",
        (gx(x), py(125.9, "where the cap stands in the straight picture; the middle of its way is 130.6", tol=0.5)),
        f"channel_{ch}",
        f"Channel fader {ch}",
        slot=dict(x=X(x), y0=Y(95.82 + OFF), y1=Y(166.4 + OFF), w=2.4),
        travel=dict(y0=Y(100.59 + OFF), y1=Y(161.18 + OFF)),
    )
    P.place("slot_backing", f"ch{ch}.slot_backing", X(x), Y(131.11 + OFF), HF - 5.0, parent="case.upper")
P.put(
    "fader_cap",
    "crossfader",
    (gx(54.62), py(183.1, "middle of the slot")),
    "crossfader",
    "Crossfader",
    orientation="horizontal",
    type="crossfader",
    slot=dict(y=Y(183.1), x0=X(54.62 - 35.28), x1=X(54.62 + 35.28), w=2.4),
    travel=dict(x0=X(24.28), x1=X(84.86)),
)
P.place("slot_backing", "crossfader_slot_backing", X(54.62), Y(183.1), HF - 5.0, rot=90, parent="case.upper")
P.put(
    "slide_input",
    "input_select",
    (px_(54.4, "middle of the window"), py(45.28, "middle of the window")),
    "master",
    "INPUT: one or two devices",
    label="INPUT",
)
P.put(
    "slide_xsync",
    "x_sync",
    (px_(54.35, "middle of the window"), py(65.28, "middle of the window")),
    "master",
    "X-SYNC off / on",
    label="X-SYNC",
)
for i, x, y, k, s, n in (
    ("ch1.cue_led", 36.56, 85.9, "led_red", "channel_1", "CUE lamp 1"),
    ("power_led", 54.55, 85.9, "led_green", "master", "POWER lamp"),
    ("ch2.cue_led", 72.53, 85.9, "led_red", "channel_2", "CUE lamp 2"),
):
    P.put(
        k,
        i,
        (gx(x), py(y + OFF, "drawing, moved by the 0.3 seen on the straight picture", "TOP+FLAT")),
        s,
        n,
        **(dict(label="POWER") if i == "power_led" else {}),
    )
for ch, x in ((1, 45.12), (2, 64.10)):
    for n, y, k, t in (
        (4, 100.89, "led_red", "CLIP"),
        (3, 110.88, "led_yellow", "+6"),
        (2, 120.88, "led_green", "0"),
        (1, 130.87, "led_green", "-24"),
    ):
        P.put(
            k,
            f"meter_{ch}.led_{n}",
            (gx(x), py(y + OFF, "drawing, moved by the 0.3 seen on the straight picture", "TOP+FLAT")),
            "meter",
            f"Meter {ch}, {t}",
            label=t,
        )
P.put("jack_35", "rear.input_1", (X1, Z35), "rear", "Input 1, 3.5 mm", face="rear", top_label="1")
P.put("slide_power", "rear.power", (XPOW, ZPOW), "rear", "POWER on / off", face="rear", top_label="POWER")
P.put("micro_usb", "rear.dc_in", (XUSB, ZUSB), "rear", "DC IN, micro-USB", face="rear", top_label="DC IN")
P.put("phono", "rear.out_r", (XR, ZRCA), "rear", "Line out, right", face="rear", top_label="R OUT")
P.put("phono", "rear.out_l", (XL, ZRCA), "rear", "Line out, left", face="rear", top_label="L OUT")
P.put("jack_35", "rear.input_2", (X2, Z35), "rear", "Input 2, 3.5 mm", face="rear", top_label="2")
P.put("jack_635", "front.input_3", (XJ3, Z635), "front", "Input 3, microphone or guitar", face="front", face_y=DF, top_label="3")
P.put("knob_volume", "front.input_3_level", (XV3, ZVOL), "front", "Level of input 3", face="front", face_y=DF)
P.put("knob_volume", "front.phones_level", (XVH, ZVOL), "front", "Headphones level", face="front", face_y=DF)
P.put("jack_635", "front.phones", (XJH, Z635), "front", "Headphones", face="front", face_y=DF, top_label="headphones sign")

# ==== 6. PRINTING, all black on the top face ========================================================================================
K_ = dict(color="#111111")
pts = lambda i: [[X(a), Y(b)] for a, b in DR[f"F{i}"]["pts"]]
txt = lambda t, *b, **k: P.text(t, B(*b), "TOP", **K_, **k)
for t, *b in (
    ("1", 11.57, 6.21, 12.93, 9.20),
    ("POWER", 26.68, 6.00, 37.99, 8.29),
    ("DC IN", 45.53, 5.95, 53.65, 8.34),
    ("R", 64.81, 6.00, 66.78, 8.29),
    ("L", 80.31, 6.00, 81.92, 8.29),
    ("OUT", 70.98, 10.27, 77.01, 12.60),
    ("2", 95.88, 6.16, 98.07, 9.20),
    ("MASTER", 48.36, 33.94, 61.05, 36.33),
    ("-\u221e", 43.34, 30.54, 47.14, 31.85),
    ("+24", 60.96, 29.81, 66.05, 32.09),
    ("INPUT", 50.18, 50.09, 59.31, 52.43),
    ("X-SYNC", 48.68, 70.07, 60.49, 72.46),
    ("OFF", 40.52, 62.10, 45.92, 64.39),
    ("ON", 64.87, 62.10, 68.80, 64.39),
    ("CUE", 8.97, 84.25, 15.35, 86.64),
    ("CUE", 93.83, 84.25, 100.22, 86.64),
    ("POWER", 49.05, 89.41, 60.36, 91.70),
    ("CLIP", 51.24, 99.37, 58.09, 101.76),
    ("+6", 52.97, 109.52, 56.39, 111.84),
    ("0", 53.82, 118.78, 55.46, 121.10),
    ("-24", 52.43, 129.71, 56.95, 132.00),
    ("1", 11.79, 168.61, 13.83, 173.10),
    ("2", 93.72, 168.53, 97.02, 173.10),
    ("3", 9.56, 193.47, 11.78, 196.57),
    ("1", 41.91, 47.79, 42.59, 49.28),
    ("1", 64.54, 47.78, 65.22, 49.27),
    ("2", 67.69, 47.75, 68.79, 49.27),
    ("3", 38.79, 66.89, 39.90, 68.44),
    ("1", 45.07, 66.92, 45.75, 68.42),
    ("1", 63.11, 66.73, 63.79, 68.22),
    ("2", 69.16, 66.70, 70.25, 68.22),
    ("2", 63.00, 69.38, 64.09, 70.90),
    ("1", 69.27, 69.41, 69.95, 70.90),
):
    txt(t, *b)
for x, dx in ((24.38, 0), (84.83, 60.56)):
    for w, y, a, b in (("GAIN", 25.28, 20.59, 28.00), ("TREBLE", 45.44, 18.26, 30.35), ("BASS", 65.58, 20.36, 28.47)):
        txt(w, a + dx, y + 8.6, b + dx, y + 10.95)
        txt("-15", 13.00 + dx, y + 4.60, 17.00 + dx, y + 6.85)
        txt("+15", 30.90 + dx, y + 4.60, 35.53 + dx, y + 6.85)
        # ticks and end dots: centre of the scale = centre of the three marks at the rear, 0.18 behind the middle of the knob
        cx, cy = X(x - 0.03), Y(y + 0.0)
        P.print(
            "printed_ticks",
            [cx - 7.6, cy - 7.6, cx + 7.6, cy + 7.6],
            "TOP",
            centre=[cx, cy],
            r0=5.0,
            r1=7.3,
            marks=[[a_, 0.52] for a_ in (259.9, 310.1, 359.3, 48.9, 100.3)],
            **K_,
        )
        P.print(
            "printed_dots",
            [X(x - 3.7), Y(y + 5.4), X(x + 3.6), Y(y + 6.6)],
            "TOP",
            points=[[X(x - 3.15), Y(y + 6.01)], [X(x + 3.0), Y(y + 6.01)]],
            dot_mm=1.02,
            **K_,
        )
cx, cy = X(54.62), Y(25.12)
P.print(
    "printed_ticks",
    [cx - 7.6, cy - 7.6, cx + 7.6, cy + 7.6],
    "TOP",
    centre=[cx, cy],
    r0=5.0,
    r1=7.35,
    marks=[[round(-135 + i * 270 / 16, 2) % 360, 0.52] for i in range(17)],
    **K_,
)
P.print(
    "printed_dots",
    [X(51.0), Y(30.77), X(58.18), Y(31.82)],
    "TOP",
    points=[[X(51.52), Y(31.29)], [X(57.67), Y(31.29)]],
    dot_mm=1.02,
    **K_,
)
P.print(
    "printed_icon",
    [min(p[0] for p in pts(370)), min(p[1] for p in pts(370)), max(p[0] for p in pts(370)), max(p[1] for p in pts(370))],
    "TOP",
    icon="arc round the MASTER knob, 0.5 wide, open at the front",
    outline=pts(370),
    **K_,
)
P.print("printed_line", B(64.84, 8.85, 81.93, 9.12), "TOP", title="joins R and L", **K_)
P.print("printed_line", B(81.30, 196.07, 94.59, 196.34), "TOP", title="from the wedge to the headphones sign", **K_)
P.print("printed_line", B(15.83, 196.07, 28.41, 196.34), "TOP", title="from 3 to the wedge", **K_)
for lo, hi, wide in ((0.6, 0.8, 0.70), (0.45, 0.6, 0.53), (0.2, 0.32, 0.26)):
    flat_ = [f for f in DR.values() if f["kind"] == "rrect" and lo < f["h"] < hi and f["w"] > 9 and 99 < f["y"] < 163]
    up_ = [f for f in DR.values() if f["kind"] == "rrect" and lo < f["w"] < hi and f["h"] > 5 and 172 < f["y"] < 195]
    for sect, L in (("channel 1", [f for f in flat_ if f["x"] < 50]), ("channel 2", [f for f in flat_ if f["x"] > 50])):
        Q = [[X(f["x0"] + f["h"] / 2), Y(f["y"]), X(f["x1"] - f["h"] / 2), Y(f["y"])] for f in L]
        P.print(
            "printed_lines",
            [min(q[0] for q in Q), min(q[1] for q in Q), max(q[2] for q in Q), max(q[3] for q in Q)],
            "TOP",
            points=Q,
            line_mm=wide,
            title=f"fader scale, {sect}",
            **K_,
        )
    Q = [[X(f["x"]), Y(f["y0"] + f["w"] / 2), X(f["x"]), Y(f["y1"] - f["w"] / 2)] for f in up_]
    P.print(
        "printed_lines",
        [min(q[0] for q in Q), min(q[1] for q in Q), max(q[2] for q in Q), max(q[3] for q in Q)],
        "TOP",
        points=Q,
        line_mm=wide,
        title="crossfader scale",
        **K_,
    )
DOTS = [f for f in DR.values() if f["kind"] == "circle" and f["fill"] == "#030505" and 0.95 < f["w"] < 1.1 and f["y"] > 98]
for sect, L in (
    ("beside fader 1", [f for f in DOTS if f["y"] < 165 and f["x"] < 50]),
    ("beside fader 2", [f for f in DOTS if f["y"] < 165 and f["x"] > 50]),
    ("behind the crossfader", [f for f in DOTS if f["y"] > 165]),
):
    P.print(
        "printed_dots",
        [min(X(f["x0"]) for f in L), min(Y(f["y0"]) for f in L), max(X(f["x1"]) for f in L), max(Y(f["y1"]) for f in L)],
        "TOP",
        points=[[X(f["x"]), Y(f["y"])] for f in L],
        dot_mm=1.02,
        title=f"13 dots {sect}",
        **K_,
    )


def icon(what, *ids, holes=()):
    """true outlines of a sign; holes = (outer, inner) pairs drawn as one outline with a cut to its inside"""
    O = [pts(i) for i in ids]
    for a, b in holes:
        p, q = pts(a), pts(b)
        turn = lambda L: sum(L[i][0] * L[i - 1][1] - L[i - 1][0] * L[i][1] for i in range(len(L)))
        q = q if turn(p) * turn(q) < 0 else q[::-1]
        i, j = min(
            ((i, j) for i in range(len(p)) for j in range(len(q))), key=lambda t: math.dist(p[t[0]], q[t[1]])
        )  # cut at the narrowest spot
        p, q = p[i:] + p[:i], q[j:] + q[:j]
        O.append(p + [p[0]] + q + [q[0]])
    xs, ys = [p[0] for o in O for p in o], [p[1] for o in O for p in o]
    P.print("printed_icon", [round(v, 3) for v in (min(xs), min(ys), max(xs), max(ys))], "TOP", icon=what, outlines=O, **K_)


near = lambda x0, y0, x1, y1: [
    int(i[1:])
    for i, f in DR.items()
    if f.get("pts") and f["fill"] and x0 <= f["x0"] and f["x1"] <= x1 and y0 <= f["y0"] and f["y1"] <= y1
]


def tri(what, x0, y0, x1, y1):
    """filled triangles as they are; an open triangle is drawn as two outlines, the outer and the inner edge of its line"""
    L = sorted(near(x0 - 0.05, y0 - 0.05, x1 + 0.05, y1 + 0.05), key=lambda i: -DR[f"F{i}"]["w"])
    done, solo, pair = set(), [], []
    for i in L:
        if i in done:
            continue
        same = [
            j
            for j in L
            if j != i
            and j not in done
            and abs(DR[f"F{j}"]["x"] - DR[f"F{i}"]["x"]) < 0.05
            and abs(DR[f"F{j}"]["y"] - DR[f"F{i}"]["y"]) < 0.05
        ]
        done |= {i, *same}
        if len(same) == 1:
            pair.append((i, same[0]))  # outer and inner edge only: open
        else:
            solo.append(i)
    icon(what, *solo, holes=pair)


tri("filled triangle down and open triangle up", 9.81, 10.30, 14.82, 12.74)
tri("filled triangle down and open triangle up", 94.47, 10.30, 99.47, 12.74)
tri("two filled triangles down", 40.16, 50.09, 44.59, 51.65)
tri("filled triangle down", 64.11, 50.09, 65.84, 51.65)
tri("filled triangle down", 67.36, 50.09, 69.09, 51.65)
for b in ((40.79, 66.95, 44.17, 68.51), (64.99, 66.76, 68.38, 68.32), (64.99, 69.44, 68.38, 71.00)):
    tri("filled triangle down and open triangle up", *b)
tri("filled triangle up: input 3", 9.41, 190.17, 11.93, 192.42)
for a in (406, 417, 421):
    icon("phone: black frame, white screen", holes=[(a, a + 1)])
icon("microphone", *near(6.2, 183.2, 11.1, 188.3))
icon("electric guitar", 361)
icon("headphones", 357, 358, 359)
icon("wedge: volume of input 3", 369)
icon("wedge: volume of the headphones", 368)
P.brand(B(41.6, 139.0, 69.0, 151.5), "TOP", "maker logo iRig MIX")

# ==== 7. PROOF AND WORDS ============================================================================================================
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file(
        "FLAT",
        "work/flat.json",
        note="The maker straightened this picture himself; knobs and caps lean outward in it. The two channel caps are movable; the search caught another edge of them (0.9 mm), their foot outline was checked by eye.",
    )
for k, v in CAMF.items():
    P.camera_file(
        k,
        f"work/cam-{v}.json",
        note={"HERO": "cropped picture: its centre was solved too", "USED": "cropped, taken by hand from close by"}.get(k),
    )
P.gaps = [
    "HEIGHT: the page of a shop and two reviews give 46 mm. The case measures 20.0 +-0.6 without feet, the fader caps end 16.4 +-0.5 above it: 37.9 with feet of 1.5. Views at 16, 32, 36 and 51 degrees agree, so the measured figure is used. A caliper on a real unit would settle it.",
    "WEIGHT: 230 g on the shop page (the maker's data), about 500 g in the Engadget review. 230 g is used.",
    "The batch list said 210 x 110 x 35 mm; three pages say 110 x 217 x 46. 217 includes the phono sockets and the front knobs; the case alone is 202.3.",
    "Feet: seen only from below. Their height of 1.5 is an estimate (+-1), and with it every height above the desk.",
    "micro_usb: width, height and its place above the desk are estimates, a plug hides the socket in every picture (+-1.5).",
    "Rear and front: no straight-on picture found; both walls come from angled video frames and from the plan. No print was seen on the rear, front, left or right wall; the words for the sockets stand on the top.",
    "Left side: no picture. It is taken as the mirror image of the right side.",
    "Front wall: the frames do not show whether it is divided like the rear wall; taken as the same.",
    "Inside: no picture and no service manual found. Wall thickness, posts, ribs and boards are not known.",
    "Phono sockets: the colour of the plastic core is not seen, plugs cover it; shown black.",
    "slot_backing stands for the slide faders under the slots; only black is seen there.",
    "Bottom: the smallest signs of the label are blurred; its unit number is left out on purpose.",
    "Exploded view and spare parts: none found.",
    "Looked for pictures on: Long & McQuade, Surplustronics, Digital DJ Tips, Audiofanzine, MusicRadar, Computerwoche, Marktplaats, archive.org (video of a real unit), Engadget (pictures refused), KVR, Reverb, eBay, OLX, Thomann, Sweetwater, B&H, Adorama, Gear4music (all refused); digitec.ch did not answer the tool.",
]
P.brief = dict(
    summary="A slim white slab the size of a hand with soft edges, black knobs with red and white ribs, three tall wedge caps with a white stripe, two CUE keys, two small slides and eleven round lamps.",
    start_from="No measured sibling. The case is a plain rounded box in two halves; the caps are close to the wedge caps of other small mixers.",
    new_shapes=[
        "Joint line that steps up near each corner while the rear wall stays in one piece.",
        "Knob with seven shallow grooves and a coloured rib that folds over the edge.",
        "Clear feet inside raised rings.",
    ],
    pose=dict(
        note="how the pieces stand in the straight picture",
        channel_caps_y=[float(Y(125.9))] * 2,
        crossfader="middle",
        knobs_deg=0,
        input="right",
        x_sync="right",
        power="off",
    ),
    logos="leave the iRig MIX logo on the top and both logos on the label blank",
)
P.play = [
    "GAIN, TREBLE, BASS: turn, 306 degrees; middle = 0 dB.",
    "MASTER: level of the phono outputs.",
    "INPUT: left = one device feeds both channels, right = two devices.",
    "X-SYNC: off / on, sends the audio across to the other device.",
    "CUE: sends the channel to the headphones, its red lamp lights.",
    "Channel faders: 60 mm. Crossfader: 60 mm.",
    "Lamps from the front to the rear: -24 and 0 green, +6 yellow, CLIP red.",
    "POWER: slide at the rear, green lamp in the middle of the top.",
    "Front: level of input 3 on the left, headphones level on the right.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
