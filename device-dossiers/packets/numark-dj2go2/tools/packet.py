"""Numark DJ2GO2 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-dj2go2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/DJ2GO2_UserGuide_v1.2.pdf"
P.source("TOPD", MAN, page=4, title="Guide p.4: the unit drawn from above", tag="drw", tol=0.3)
P.source("SPEC", MAN, page=27, title="Guide p.27: specifications")
for k, f, t in (
    ("FLAT", "sera_numark-dj2go2-top-down-flat-xl.jpg", "Serato hardware page, straight from above, final print, 1800 px"),
    ("FRONT", "sera_numark-dj2go2-front-xl.jpg", "Serato hardware page, front, 1800 px"),
    ("REAR", "sera_numark-dj2go2-reverse-xl.jpg", "Serato hardware page, rear, 1800 px"),
    ("LEFT", "numark_DJ2GO2_Left_Web.jpg", "Maker picture, left end"),
    ("RIGHT", "numark_DJ2GO2_Right_Web.jpg", "Maker picture, right end"),
    ("ANGLE", "numark_DJ2GO2_Lifestyle_Angle_Web.jpg", "Maker studio photo, whole unit"),
    ("FADER", "numark_DJ2GO2_Lifestyle_Fader_Web.jpg", "Maker studio photo, middle part from the front"),
    ("PADS", "numark_DJ2GO2_Lifestyle_Pads_Web.jpg", "Maker studio photo, left pads and front rail"),
    ("PLATTER", "numark_DJ2GO2_Lifestyle_Platter_Web.jpg", "Maker studio photo, left jog wheel and pitch fader"),
    ("PORTS", "numark_DJ2GO2_Lifestyle_Ports_Web.jpg", "Maker studio photo, sockets"),
    ("ORTHO", "djworx_DJ2GO2_ortho_media1.jpg", "Maker picture from above, early print, 2048 px"),
):
    P.source(k, "photo/" + f, title=t, tag="photo", tol=0.5)
P.source(
    "TUNDER",
    url="https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201360/2026_12_25_17_10_46.jpg",
    title="Sister unit in the same case (DJ2GO2 Touch), used: the underside",
    kind="photo",
)
T = P.drawing("work/top.json", "TOPD")
FE = {f["id"]: f for f in json.load(open(f"{P.raw}/work/top.json"))["features"]}
d = lambda v, how, tol=0.3: drw(v, "TOPD", how, tol)
ph = lambda v, s, how, tol=0.5: photo(v, s, how, tol)
r2 = lambda v: round(float(v), 2)
WHITE, RED, AMB, PINK, BLUE, GREEN, ORG = "#f2f2f2", "#d9303c", "#ff9450", "#ff4f7d", "#a9b6ff", "#46f06a", "#ff5a2c"
FACE = "#2c2f35"
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(314.0, "SPEC", "12.37 in", 0.5), d(86.4, "both rails included; published 86", 0.4)
H, FOOT = ph(22.4, "FRONT+REAR", "top face above the desk, 5.07 px a mm, camera at about half that height", 0.5), ph(
    2.3, "FRONT+LEFT", "feet under the case", 0.4
)
XC, YC, TH, F0 = 157.0, 43.2, 22.4, 2.3
P.identity = dict(
    brand="Numark",
    model="DJ2GO2",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2016, "pictures and first reviews are of 2016", 1),
    status="discontinued, followed by the DJ2GO2 Touch",
    naming='Show as "in the style of a pocket DJ controller"; never as the maker\'s product.',
    colours=["dark brushed metal look with black rails"],
)
FEET = [(28.8, 12.4), (285.2, 12.4), (28.8, 73.6), (285.2, 73.6)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(0.8, "plan corners are nearly sharp", 0.5),
    published=dict(
        width_mm=pub(314, "SPEC", "12.37 in"),
        depth_mm=pub(86, "SPEC", "3.39 in"),
        height_mm=pub(
            16, "SPEC", "0.63 in; cannot be right for the whole unit: the case alone is about 20 mm on every straight picture"
        ),
        weight_kg=pub(0.34, "SPEC", "0.74 lb"),
    ),
    measured=dict(
        joint_z_mm=ph(12.4, "LEFT+RIGHT", "joint of both shells, through the middle of the sockets"),
        overall_height_mm=ph(34.4, "FRONT+REAR", "desk to the top of the fader caps", 0.8),
        end_slope_run_mm=ph(13.0, "FRONT", "lower corner of both ends", 0.6),
        rail_depth_mm=ph(2.5, "FLAT", "front and rear rail", 0.3),
    ),
    feet=dict(
        count=4,
        size_mm=[9.6, 9.6],
        centres_mm=[list(q) for q in FEET],
        note="round; places from the underside of the sister unit in the same case",
    ),
    engine=dict(
        body_color="#26282c",
        face_color=FACE,
        top_color=FACE,
        legend_color=WHITE,
        legend_dim_color="#cfcfd0",
        top_roughness=0.42,
        top_metalness=0.55,
    ),
    modules=[
        dict(id="deck_left", x=[0, 122.5], finish="brushed"),
        dict(id="middle", x=[122.5, 191.5], finish="brushed"),
        dict(id="deck_right", x=[191.5, 314], finish="brushed"),
    ],
)
P.materials = [
    dict(
        part="shells",
        material="ABS with a printed or painted brushed metal look (est)",
        finish="satin, fine lines along the width",
        color=FACE,
        src="PADS+FADER",
    ),
    dict(
        part="rails",
        material="ABS (est)",
        finish="satin black, lozenge relief on the outer face",
        color="#17181a",
        src="PADS+FRONT",
    ),
    dict(part="jog wheel", material="ABS", finish="semi-gloss black, silver painted upper edge", color="#121315", src="PLATTER"),
    dict(
        part="keys and pads", material="translucent milky plastic, black printed top", finish="satin", color="#e6e2dc", src="PADS"
    ),
    dict(part="caps and knobs", material="ABS", finish="semi-gloss black, white line", color="#141416", src="PLATTER+FADER"),
]
P.specs = dict(
    power="USB, bus powered",
    audio_out="3.5 mm MAIN, 3.5 mm headphones",
    audio="44.1 kHz, 16 bit",
    jog="not touch sensitive (this version)",
    usb="mini-USB",
    weight_kg=0.34,
)
P.io = [
    dict(panel="left", what="3.5 mm MAIN out", count=1),
    dict(panel="right", what="mini-USB", count=1),
    dict(panel="right", what="3.5 mm headphones", count=1),
]
P.check("depth on the drawing with the width as scale", 86.37, 86.0, "TOPD", 1.0)
P.check("left jog to right jog, drawing against the straight picture", 258.39 - 55.6, 203.0, "FLAT", 0.8)
P.check("pad pitch along the width, drawing against the straight picture", 23.1, 22.9, "FLAT", 1.5)
P.check("pad pitch front to rear, drawing against the straight picture", 72.69 - 54.61, 18.0, "FLAT", 1.5)
P.check("crossfader first to last mark, drawing against the straight picture", 179.51 - 134.55, 44.5, "FLAT", 1.5)
# ---- case ----------------------------------------------------------------------------------------------------------------
J, DI = 12.4, 81.4
z_ = lambda v: round(v - F0, 2)
RT = [[-157 + 2.0 - 2.0 * math.sin(math.radians(a)), 20.4 + 2.0 * math.cos(math.radians(a))] for a in range(90, -1, -15)]


def both(q):
    return [[r2(a), r2(b)] for a, b in q] + [[r2(-a), r2(b)] for a, b in q[::-1]]


UPPER = both([[-157, J]] + RT)
LOWER = [[-144, F0], [-157, 7.6], [-157, J], [157, J], [157, 7.6], [144, F0]]
up = lambda q, z0: [[a, r2(b - z0)] for a, b in q]
P.part(
    "upper_shell",
    "Upper shell with both ends",
    "chassis",
    dict(w=W, d=ph(81.4, "FLAT", "between the rails", 0.4), h=ph(10.0, "LEFT+RIGHT", "joint to the top face", 0.5)),
    dims=dict(
        edge_r=ph(2.0, "FRONT", "rounding along both ends", 0.5),
        gap_y0=ph(2.65, "FLAT", "dark line between rail and top", 0.3),
        gap_y1=ph(83.75, "FLAT", "dark line between rail and top", 0.3),
        gap_w=ph(0.3, "PADS", "dark line", 0.15),
        wall=est(2.0, "usual wall", 0.8),
    ),
    profile=dict(
        kind="solids",
        what="heights from the joint, 12.4 above the desk",
        c="photo",
        src="FRONT+LEFT+RIGHT",
        tol=0.5,
        solids=[
            dict(pts=up(UPPER, J), d=DI),
            dict(box=[309.0, 80.2, 10], r=0.4, at=[0, 0, TH - J - 1.0], cut=True),
            dict(box=[309, 77, TH - J - 1.6], r=1, at=[0, 0, -0.6], cut=True),
            dict(box=[330, 0.3, 2], at=[0, -40.55, TH - J - 0.7], cut=True),
            dict(box=[330, 0.3, 2], at=[0, 40.55, TH - J - 0.7], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS, brushed metal look (est)",
    colour=FACE,
    finish="satin, fine lines along the width",
    detail=[
        "Top and ends are one piece; the ends are rounded over by 2 mm.",
        "A dark line of 0.3 mm parts the top from the front and rear rail.",
    ],
    refs=[
        ("FRONT", "outline of the ends"),
        ("LEFT", "joint and left end"),
        ("RIGHT", "joint and right end"),
        ("ANGLE", "top and front together"),
        ("PADS", "gap line and brushed top"),
    ],
    build=["Front outline pulled along the depth.", "Round both upper ends by 2 mm.", "Keep a fine gap line to each rail."],
    unknown=["wall thickness"],
)
P.part(
    "top_skin",
    "Top face of the upper shell",
    "plate",
    dict(
        w=ph(309.0, "FLAT", "flat part between the rounded ends", 0.8),
        d=ph(80.2, "FLAT", "between the gap lines", 0.5),
        h=est(1.0, "modelled as its own sheet so that the openings are clean", 0.8),
    ),
    dims=dict(corner_r=est(0.4, "no seam is visible", 0.4)),
    look=dict(type="plate", texture="brushed"),
    material="part of the upper shell",
    colour=FACE,
    finish="brushed dark metal look, lines along the width, white and red print",
    detail=["No seam to the upper shell can be seen on any picture: blend it in."],
    refs=[("TOPD", "plan and all printing"), ("FLAT", "print and colours"), ("PADS", "surface close up")],
    build=["Flat sheet level with the shell, same material."],
)
P.part(
    "lower_shell",
    "Lower shell with sloping ends",
    "panel",
    dict(w=W, d=ph(81.4, "FLAT", "between the rails", 0.4), h=ph(10.1, "LEFT+RIGHT", "case bottom to the joint", 0.5)),
    dims=dict(
        slope_run=ph(13.0, "FRONT", "lower corner", 0.6),
        slope_top_z=ph(7.6, "FRONT+LEFT", "where the slope meets the end wall", 0.6),
        well_dia=ph(6.0, "TUNDER", "four screw wells along the rear edge", 1.0),
        end_well_dia=ph(5.3, "TUNDER", "two wells in each sloping end", 1.0),
    ),
    profile=dict(
        kind="solids",
        what="heights from the case bottom, 2.3 above the desk",
        c="photo",
        src="FRONT+TUNDER",
        tol=0.7,
        solids=[dict(pts=up(LOWER, F0), d=DI)]
        + [dict(cyl=[6.0, 4.5], at=[r2(x - XC), 6.7 - YC, -1.0], cut=True) for x in (67.2, 117.7, 197.3, 247.4)]
        + [dict(cyl=[5.3, 6.0], at=[r2(x - XC), r2(y - YC), 0.2], cut=True) for x in (7.0, 307.0) for y in (17.3, 54.6)],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#2a2c30",
    finish="satin dark grey",
    detail=[
        "The underside follows the used sister unit in the same case: four screws along the rear edge, two in each sloping end, large sunk maker lettering in the middle (left blank)."
    ],
    refs=[
        ("FRONT", "sloping ends and the notch in the middle"),
        ("LEFT", "end wall"),
        ("TUNDER", "underside of the sister unit"),
    ],
    build=["Front outline pulled along the depth.", "Eight screw wells."],
    unknown=["underside of this very unit: only the sister unit was found"],
)
# rail: own x right, y down as one looks at the wall; middle of the piece at z 12.45
ZM = 12.45
RAIL = both([[-156.2, 22.4], [-157, 21.6], [-157, 7.9], [-156, 7.2], [-144, 2.5], [-45, 2.5], [-32.0, 8.0]])
FIELD = both([[-154.5, 20.0], [-154.5, 9.5], [-144, 4.8], [-45.4, 4.8], [-32.4, 9.6]])
flip = lambda q: [[a, r2(ZM - b)] for a, b in q]
CW, CH, RIB = 1.618, 3.03, 0.42


def inside(x, z):
    if not -153.9 < x < 153.9 or z > 19.5:
        return False
    ax = abs(x)
    lo = 10.2 if ax < 33 else 10.2 - (ax - 33) * 4.8 / 13 if ax < 46 else 5.4 if ax < 143.5 else 5.4 + (ax - 143.5) * 0.45
    return z > lo


LOZ = []
for j in range(-1, 14):
    for i in range(-196, 197):
        x, z = (i / 2) * CW, 4.0 + j * CH / 2
        if (i + j) % 2:
            continue
        a, b = CW / 2 - RIB * 0.6, CH / 2 - RIB * 1.05
        q = [[x - a, z], [x, z + b], [x + a, z], [x, z - b]]
        if all(inside(*p) for p in q):
            LOZ.append([[r2(p[0]), r2(ZM - p[1])] for p in q])
P.part(
    "rail",
    "Front and rear rail with lozenge relief",
    "strip",
    dict(w=W, hgt=ph(19.9, "FRONT", "lower to upper edge", 0.5), protrude=ph(2.5, "FLAT", "in front of the shells", 0.3)),
    dims=dict(
        border=ph(2.4, "FRONT", "plain border round the relief", 0.4),
        relief_pitch_x=ph(1.62, "FRONT", "spectrum of three fields of the relief: 0.618 a mm", 0.03),
        relief_pitch_z=ph(3.03, "FRONT", "the same spectrum: 0.33 a mm, every other row half a pitch aside", 0.1),
        relief_depth=est(0.4, "shadow in the grooves", 0.2),
        notch_x0=ph(112.0, "FRONT", "lower edge starts to rise", 0.8),
        notch_x1=ph(125.0, "FRONT", "lower edge level again", 0.8),
        notch_z=ph(8.0, "FRONT", "lower edge in the middle", 0.5),
    ),
    profile=dict(
        kind="solids",
        what="lying on its back, y down the wall",
        c="photo",
        src="FRONT+PADS",
        tol=0.5,
        solids=[
            dict(xy=flip(RAIL), h=2.05),
            dict(xy=flip(RAIL), holes=[flip(FIELD)], h=0.45, at=[0, 0, 2.05]),
            dict(xy=flip(FIELD), holes=LOZ, h=0.35, at=[0, 0, 2.05]),
        ],
    ),
    look=dict(type="strip"),
    material="ABS (est)",
    colour="#1b1c1f",
    finish="satin black, plain gloss upper edge",
    detail=[
        "The relief is a net of fine ridges round upright lozenges, 1.62 by 3.03 mm.",
        "The lower edge rises in the middle between x 112 and 202 so that fingers can lift the unit.",
        "Maker lettering (left) and model name (right) stand raised in the front relief; both stay blank.",
    ],
    refs=[
        ("FRONT", "outline and relief"),
        ("REAR", "rear rail"),
        ("PADS", "relief close up"),
        ("FADER", "front rail from above"),
        ("ANGLE", "whole front"),
    ],
    build=["Plate with the rail outline.", "Raised border.", "Net of lozenges in between."],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=ph(9.6, "FRONT+LEFT", "width of the feet; 11 on the sister unit photo", 0.8), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#101010",
    finish="matt",
    refs=[("FRONT", "two feet under the left end"), ("LEFT", "feet from the side"), ("TUNDER", "places")],
    build=["Low round pad."],
)
P.part(
    "case_screw",
    "Case screw, cross head",
    "screw",
    dict(dia=ph(4.6, "TUNDER", "head in its well", 1.0), h=est(1.4, "usual pan head", 0.5)),
    look=dict(type="screw", style="phillips"),
    material="black steel (est)",
    colour="#1a1a1b",
    finish="satin",
    refs=[("TUNDER", "eight screws")],
    build=["Pan head with a cross."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=ph(56.0, "TUNDER", "white print field", 3),
        d=ph(29.0, "TUNDER", "white print field", 3),
        h=est(0.1, "sticker or print", 0.08),
    ),
    look=dict(type="label"),
    material="sticker or print (est)",
    colour="#26282b",
    finish="matt, small light print that is not legible",
    refs=[("TUNDER", "place and size")],
    build=["Thin field, no readable text."],
    unknown=["wording on this unit"],
)
P.place("upper_shell", "case", XC, YC, J)
P.place("lower_shell", "bottom", XC, YC, FOOT, parent="case")
P.place("top_skin", "top", XC, YC, TH - 1.0, parent="case")
P.place("rail", "front_rail", XC, 83.9, ZM, face="front", parent="case")
P.place("rail", "rear_rail", XC, 2.5, ZM, face="rear", parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot", f"foot_{i + 1}", ph(x, "TUNDER+FRONT", "centre", 1.5), ph(y, "TUNDER+LEFT", "centre", 1.5), 0, parent="bottom"
    )
for i, x in enumerate((67.2, 117.7, 197.3, 247.4)):
    P.place(
        "case_screw",
        f"screw_{i + 1}",
        ph(x, "TUNDER", "centre", 1.5),
        ph(6.7, "TUNDER", "centre", 1.5),
        F0 + 3.4,
        axis=(0, 0, -1),
        parent="bottom",
    )
for i, (x, y) in enumerate(((7.0, 17.3), (7.0, 54.6), (307.0, 17.3), (307.0, 54.6))):
    P.place(
        "case_screw",
        f"end_screw_{i + 1}",
        ph(x, "TUNDER", "centre", 1.5),
        ph(y, "TUNDER", "centre", 1.5),
        F0 + 6.1,
        axis=(0, 0, -1),
        parent="bottom",
    )
P.place("rating_label", "label", ph(62.0, "TUNDER", "middle", 3), ph(40.5, "TUNDER", "middle", 3), F0 - 0.1, parent="bottom")


# ---- controls ------------------------------------------------------------------------------------------------------------
def slots(n, r0, z0, r1, z1, w, dp):
    o, lean = [], math.atan2(r0 - r1, z1 - z0)
    L = math.hypot(r0 - r1, z1 - z0)
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        q = math.degrees(a)
        o.append(
            dict(
                cyl=[w, L],
                at=[r2(r0 * math.cos(a)), r2(r0 * math.sin(a)), z0],
                axis=[-math.sin(lean) * math.cos(a), -math.sin(lean) * math.sin(a), math.cos(lean)],
                cut=True,
            )
        )
    return o


KN = [[5.98, 0], [5.98, 0.8], [5.75, 1.3], [4.75, 3.1], [4.45, 3.6], [4.3, 4.2], [4.0, 11.2], [3.6, 11.7], [0, 11.7]]
P.part(
    "knob",
    "Small knob (MASTER GAIN, GAIN, CUE GAIN)",
    "knob",
    dict(
        dia=d(11.97, "flange at the foot"),
        h=ph(11.7, "FRONT+REAR", "top above the top face, 11.8 on two solved photos; the left end picture gives 9.3", 0.4),
    ),
    look=dict(type="knob", style="flanged", cap_color="#141416", body_color="#141416", ribs=12),
    dims=dict(
        opening_dia=d(13.06, "circle round the flange"),
        body_dia=ph(8.6, "FRONT", "body above the cone", 0.4),
        top_dia=ph(8.0, "FRONT", "upper end", 0.4),
        pointer_w=d(0.7, "white bar"),
        pointer_len=d(4.3, "white bar"),
        flutes=est(12, "light lines on the side show wide shallow flutes", 4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FRONT+REAR+TOPD",
        tol=0.5,
        solids=[dict(rz=KN)]
        + slots(12, 4.3, 4.4, 4.02, 12.0, 0.8, 0.4)
        + [
            dict(box=[0.7, 4.2, 0.06], r=0.3, at=[0, -1.85, 11.68], colour=WHITE),
            dict(box=[0.7, 0.12, 1.8], at=[0, -4.02, 9.6], colour=WHITE),
        ],
    ),
    material="ABS",
    colour="#141416",
    finish="semi-gloss black, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=d(300, "printed ring from 210 to 150 degrees", 6)),
    refs=[
        ("TOPD", "plan and pointer"),
        ("FRONT", "side outline"),
        ("REAR", "height"),
        ("PLATTER", "cone and flange close up"),
        ("ANGLE", "four knobs at an angle"),
    ],
    detail=["A wide flange fills the round opening; a cone leads to the slim fluted body."],
    build=["Revolve the outline.", "Shallow flutes above the cone.", "White pointer over the top and a little down the side."],
)
P.part(
    "browse_knob",
    "BROWSE knob, large, press",
    "encoder",
    dict(dia=d(19.5, "at the foot"), h=ph(11.0, "FRONT+REAR", "top above the top face", 0.7)),
    look=dict(type="encoder", style="large", cap_color="#1a1b1d", ribs=28),
    dims=dict(
        opening_dia=d(20.54, "circle round the knob"),
        top_dia=ph(16.0, "FRONT", "upper end", 0.6),
        top_flat_dia=d(12.05, "flat plate on top"),
        rib_count=ph(28, "FLAT", "teeth on the lit side, 1.8 to 2 mm apart", 4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FRONT+TOPD",
        tol=0.6,
        solids=[
            dict(
                rz=[
                    [9.75, 0],
                    [9.75, 0.5],
                    [9.5, 1.4],
                    [8.25, 10.0],
                    [7.8, 10.7],
                    [7.0, 11.0],
                    [6.1, 11.0],
                    [6.02, 10.75],
                    [0, 10.75],
                ]
            )
        ]
        + slots(28, 9.55, 1.2, 8.1, 11.4, 0.8, 0.4),
    ),
    material="ABS",
    colour="#18191b",
    finish="semi-gloss black, flat satin plate on top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("TOPD", "plan"), ("FRONT", "side outline"), ("FADER", "from the front"), ("ANGLE", "at an angle")],
    build=["Revolve the outline.", "Cut the flutes."],
    unknown=["detents"],
)
P.part(
    "load_key",
    "LOAD key, round",
    "button",
    dict(dia=d(8.03, "key"), h=ph(1.9, "FRONT+REAR", "top above the top face", 0.4)),
    look=dict(type="button", style="round", color="#121214"),
    dims=dict(opening_dia=d(8.38, "circle round the key"), travel=est(0.4, "tact switch", 0.3)),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD+FRONT",
        tol=0.4,
        solids=[dict(rz=[[4.0, -1.5], [4.0, 1.4], [3.8, 1.75], [3.4, 1.9], [0, 1.9]])],
    ),
    material="ABS",
    colour="#121214",
    finish="gloss black, white figure",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[("TOPD", "plan"), ("FLAT", "gloss edge"), ("REAR", "height")],
    build=["Low disc with a rounded edge."],
)
P.part(
    "pfl_key",
    "Headphone key, round, lit",
    "button",
    dict(dia=d(10.04, "key"), h=ph(2.4, "PADS+PLATTER", "top above the top face", 0.5)),
    look=dict(type="button", style="round", light=PINK),
    dims=dict(opening_dia=d(10.38, "circle round the key"), top_dia=d(8.0, "black field"), travel=est(0.4, "tact switch", 0.3)),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD+PADS",
        tol=0.4,
        solids=[
            dict(rz=[[5.0, -1.5], [5.0, 1.6], [4.6, 2.1], [4.05, 2.36], [0, 2.36]], colour="#ff86a6", glow=0.35),
            dict(cyl=[8.0, 0.06], at=[0, 0, 2.34], colour="#15090d"),
        ],
    ),
    material="translucent milky plastic, black printed top",
    colour="#ffa9be",
    finish="satin",
    light=dict(colour=PINK, where="ring and headphone sign"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[("TOPD", "plan"), ("PADS", "close up"), ("PLATTER", "close up"), ("FLAT", "lit, from above")],
    build=["Low round key with a black top disc."],
)


def key(id, name, w, dd, tw, td, h, col, tint, r, refs, cv="h"):
    ow, od, b = r2(float(w) + 0.4), r2(float(dd) + 0.4), r2((float(w) - float(tw)) / 2 - 0.05)
    P.part(
        id,
        name,
        "pad" if id == "pad" else "button",
        dict(w=w, d=dd, h=h, corner_r=ph(r, "PADS", "corner of the key", 0.3)),
        dims=dict(
            opening_w=est(ow, "narrow gap round the key", 0.3),
            opening_d=est(od, "narrow gap round the key", 0.3),
            opening_corner_r=est(r + 0.1, "follows the key", 0.3),
            top_w=tw,
            top_d=td,
            bevel=ph(1.4, "PADS", "slanting edge between side and black field", 0.3),
            travel=est(0.5, "rubber or tact switch", 0.3),
        ),
        look=dict(type="performance_pad" if id == "pad" else "button", style="framed", light=col),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="PADS+FRONT+TOPD",
            tol=0.4,
            solids=[
                dict(
                    inset=[
                        [0, -1.5],
                        [0, r2(float(h) - 0.85)],
                        [0.12, r2(float(h) - 0.7)],
                        [r2(b - 0.1), r2(float(h) - 0.06)],
                        [b, float(h)],
                    ],
                    w=float(w),
                    d=float(dd),
                    r=r,
                    colour=tint,
                    glow=0.45,
                ),
                dict(box=[float(tw), float(td), 0.06], r=0.3, at=[0, 0, r2(float(h) - 0.02)], colour="#120c0d"),
            ],
        ),
        material="translucent milky plastic, black printed top",
        colour=tint,
        finish="satin",
        light=dict(colour=col, where="rim, sides and the sign on the black field"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber or tact switch", 0.3)),
        refs=refs,
        detail=["Upright sides, a slanting edge all round and a flat black field; the whole rim lights."],
        build=["Rounded block with a slanting upper edge.", "Thin black field on top."],
    )


KR = [
    ("TOPD", "plan"),
    ("PADS", "sides and slanting edge close up"),
    ("PLATTER", "close up"),
    ("FRONT", "height"),
    ("FLAT", "lit, from above"),
]
hk = lambda v=2.5: ph(v, "FRONT+PADS", "top above the top face", 0.4)
key(
    "pad",
    "Pad",
    d(16.0, "outer edge"),
    d(11.24, "outer edge"),
    ph(12.9, "FLAT+PADS+PLATTER", "black field, 1.2 mm smaller than on the drawing; two solved photos agree", 0.3),
    ph(8.2, "FLAT+PADS+PLATTER", "black field, 1.2 mm smaller than on the drawing; two solved photos agree", 0.3),
    ph(2.7, "PADS+PLATTER", "two solved photos fitted together: 2.71 above the top face", 0.3),
    AMB,
    "#ffb27a",
    0.7,
    KR,
)
for n, col, tint in (("sync", BLUE, "#cdd4ff"), ("cue", PINK, "#ff9db8"), ("play", GREEN, "#a6ffb8")):
    key(
        f"key_{n}",
        f"{n.upper()} key",
        d(17.9, "outer edge"),
        d(8.8, "outer edge"),
        ph(15.5, "FLAT+PLATTER", "black field; drawing 16.07", 0.4),
        ph(5.9, "FLAT+PLATTER", "black field; drawing 7.03", 0.4),
        hk(),
        col,
        tint,
        0.7,
        KR,
    )
key(
    "key_mode",
    "PAD MODE key",
    d(17.9, "outer edge"),
    d(7.33, "outer edge"),
    ph(15.4, "FLAT+PADS", "black field; drawing 16.57", 0.4),
    ph(4.9, "FLAT+PADS", "black field; drawing 6.03", 0.4),
    hk(),
    ORG,
    "#ff9a78",
    0.6,
    [("TOPD", "plan"), ("PADS", "at an angle"), ("FADER", "from the front"), ("FLAT", "lit, from above")],
)
P.part(
    "mode_lamp",
    "Pad mode lamp",
    "led",
    dict(w=d(5.02, "window"), d=d(2.01, "window"), h=est(0.06, "level with the top or a little sunk", 0.3)),
    look=dict(type="led"),
    light=dict(colour=AMB, where="one of four, or two for the loop modes"),
    profile=dict(
        kind="solids", c="drw", src="TOPD+PADS", tol=0.3, solids=[dict(box=[5.02, 2.01, 0.06], r=0.2, colour="#ff9a5c", glow=0.6)]
    ),
    material="window in the top",
    colour="#ff9a5c",
    finish="satin",
    refs=[("TOPD", "plan"), ("PADS", "close up"), ("FLAT", "lit")],
    build=["Flat window."],
)
CAP = [
    [8.95, 0.8],
    [8.95, 3.2],
    [8.2, 3.5],
    [6.5, 3.9],
    [5.4, 4.5],
    [4.6, 5.2],
    [3.95, 6.1],
    [3.5, 7.2],
    [3.15, 8.2],
    [2.9, 9.0],
    [2.5, 11.0],
    [2.2, 11.6],
    [1.6, 12.0],
]
SIDE = [[-a, b] for a, b in CAP] + [[a, b] for a, b in CAP[::-1]]
capk = lambda: dict(
    w=d(17.1, "along the ridge"),
    d=d(18.1, "across the ridge"),
    h=ph(12.0, "FRONT+LEFT", "top above the top face", 0.6),
    color="#17181a",
    finish="satin",
    shape="ridge",
    line=True,
    line_color=WHITE,
)
P.part(
    "fader_cap",
    "Fader cap (both pitch faders and the crossfader)",
    "fader_cap",
    dict(cap=capk()),
    look=dict(type="pitch_fader"),
    dims=dict(
        ridge_d=ph(5.0, "FRONT", "ridge near its top", 0.4),
        flank_z=ph(3.2, "FRONT", "upright edge at the foot", 0.4),
        clearance=ph(0.8, "FRONT", "gap to the top face", 0.4),
        line_w=ph(0.9, "FLAT", "white line on the ridge", 0.2),
        line_len=ph(15.4, "FLAT", "white line on the ridge", 0.5),
        stem_w=est(1.6, "metal or plastic stem in the slot", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FRONT+LEFT+TOPD",
        tol=0.5,
        solids=[
            dict(side=SIDE, w=17.1),
            dict(box=[15.4, 0.9, 0.06], r=0.42, at=[0, 0, 11.98], colour=WHITE),
            dict(box=[1.6, 6.0, 4.0], at=[0, 0, -3.0], colour="#3a3b3e"),
        ],
    ),
    material="ABS",
    colour="#17181a",
    finish="satin black, white line along the ridge",
    motion=dict(
        kind="slide", axis="y (x for the crossfader)", travel_mm=d(31.4, "pitch: first to last mark; the crossfader has 45", 1)
    ),
    refs=[
        ("FRONT", "crossfader outline"),
        ("LEFT", "pitch cap outline"),
        ("TOPD", "plan"),
        ("PLATTER", "pitch cap close up"),
        ("PADS", "crossfader close up"),
    ],
    detail=["Two hollow flanks rise to a narrow finger ridge."],
    build=["Pull the side outline along the ridge.", "White line with round ends on the ridge."],
)
RB = [
    (
        22.0 * math.sin(math.radians(8.18 + 16.3636 * i)),
        -22.0 * math.cos(math.radians(8.18 + 16.3636 * i)),
        r2(8.18 + 16.3636 * i),
    )
    for i in range(22)
]
SIL = "#d8d8dc"
P.part(
    "jog_wheel",
    "Jog wheel",
    "jog",
    dict(dia=d(46.03, "widest, at the foot", 0.4), h=ph(7.0, "FRONT+REAR", "silver edge above the top face", 0.5)),
    look=dict(type="jog_wheel", style="ribbed", top_finish="gloss", top_color="#141518", rim_color=SIL, hub_color="#141518"),
    dims=dict(
        gap_dia=d(47.2, "opening round the wheel", 0.4),
        opening_dia=d(47.2, "opening round the wheel", 0.4),
        rim_outer_dia=d(43.8, "silver edge between the ribs", 0.4),
        rim_inner_dia=d(41.2, "inside the silver edge", 0.6),
        rib_count=d(22, "ribs counted on the drawing, one every 16.36 degrees", 0),
        rib_w=d(1.45, "rib", 0.2),
        rib_reach_dia=d(45.8, "outer end of the ribs", 0.4),
        hub_dia=ph(19.2, "PLATTER", "flat sunk disc for the maker sign", 0.8),
        dish_depth=est(1.9, "finger hollow below the silver edge, by its shading", 1.0),
        hub_sunk=est(1.3, "maker disc below the silver edge, by its shading", 0.8),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="drw",
        src="TOPD+FRONT+PLATTER",
        tol=0.7,
        solids=[
            dict(
                rz=[
                    [23.0, -1.8],
                    [23.0, 1.2],
                    [22.75, 2.4],
                    [22.3, 3.6],
                    [22.0, 5.0],
                    [21.9, 6.75],
                    [20.65, 6.75],
                    [20.4, 6.55],
                    [19.4, 5.9],
                    [18.0, 5.35],
                    [16.4, 5.1],
                    [14.8, 5.3],
                    [13.2, 5.8],
                    [11.8, 6.25],
                    [10.7, 6.4],
                    [9.95, 6.25],
                    [9.65, 5.9],
                    [9.6, 5.7],
                    [0, 5.7],
                ]
            )
        ]
        + [dict(box=[1.45, 1.75, 4.9], at=[r2(x), r2(y), 1.9], turn=a) for x, y, a in RB]
        + [dict(rz=[[20.6, 6.7], [21.9, 6.7], [21.9, 7.0], [20.6, 7.0], [20.6, 6.7]], colour=SIL, metal=True)]
        + [dict(box=[1.45, 1.75, 0.3], at=[r2(x), r2(y), 6.7], turn=a, colour=SIL, metal=True) for x, y, a in RB],
    ),
    material="ABS",
    colour="#141518",
    finish="semi-gloss black, silver painted upper edge",
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("PLATTER", "dish, silver edge and ribs close up"),
        ("TOPD", "plan and rib count"),
        ("FRONT", "height and side outline"),
        ("FLAT", "from above"),
        ("ANGLE", "both wheels at an angle"),
    ],
    detail=[
        "The silver edge runs out over 22 upright ribs, so it looks like a fine gear.",
        "A ring-shaped finger hollow lies between the edge and a soft raised shoulder; the disc inside the shoulder is flat.",
        "The silver maker sign on that disc stays blank.",
    ],
    build=["Revolve the outline.", "Set 22 ribs round the side.", "Silver layer of 0.3 mm on edge and ribs."],
)
P.part(
    "jack_35",
    "3.5 mm jack",
    "socket",
    dict(dia=ph(5.3, "LEFT+RIGHT", "ring", 0.4), protrude=est(0.2, "level with the wall", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=pub(3.5, "SPEC", "1/8 inch")),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+RIGHT",
        tol=0.4,
        solids=[
            dict(
                rz=[[1.8, 0.02], [2.65, 0.02], [2.65, 0.15], [2.55, 0.2], [1.95, 0.2], [1.8, 0.1], [1.8, 0.02]], colour="#2b2c2f"
            ),
            dict(cyl=[3.7, 0.04], colour="#020202"),
        ],
    ),
    material="black plastic",
    colour="#0d0d0e",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("LEFT", "MAIN"), ("RIGHT", "headphones"), ("PORTS", "close up")],
    build=["Shared 3.5 mm jack without a nut."],
)
P.part(
    "usb_mini",
    "Mini-USB socket",
    "socket",
    dict(
        w=ph(8.0, "RIGHT", "opening", 0.4), hgt=ph(4.2, "RIGHT", "opening", 0.4), recess=est(0.4, "a little behind the wall", 0.4)
    ),
    look=dict(type="socket", style="usb_mini_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="RIGHT+PORTS",
        tol=0.5,
        solids=[
            dict(box=[8.0, 4.2, 0.1], r=0.7, colour="#070708"),
            dict(pts=None) if False else dict(box=[7.4, 3.6, 0.14], r=0.5, colour="#9a9ca0", metal=True),
            dict(box=[6.8, 3.0, 0.18], r=0.4, colour="#050506"),
            dict(box=[5.0, 1.0, 0.22], at=[0, 0.1, 0], colour="#1c1c1e"),
        ],
    ),
    material="plated shell, black tongue",
    colour="#9a9ca0",
    finish="plated",
    refs=[("RIGHT", "socket"), ("PORTS", "close up")],
    build=["Shared mini-USB-B socket, narrow side down."],
)
at = lambda v, tol=0.3: d(v, "centre", tol)
for x, i, n in (
    (89.73, "middle.master_gain", "Main volume"),
    (114.47, "left.gain", "Gain, deck 1"),
    (199.52, "right.gain", "Gain, deck 2"),
    (224.26, "middle.cue_gain", "Headphone volume"),
):
    P.put("knob", i, (at(x), at(17.93)), i.split(".")[0], n)
P.put("browse_knob", "middle.browse", (at(157.0), at(17.93)), "middle", "Browse, press to open")
for n, x in ((1, 137.63), (2, 176.3)):
    P.put("load_key", f"middle.load_{n}", (at(x), at(17.93)), "middle", f"Load to deck {n}")
P.put("key_mode", "middle.pad_mode", (at(157.0), at(46.56)), "middle", "Pad mode", photo_color=ORG)
for x, n in ((142.31, "cues"), (152.10, "auto"), (161.89, "manual"), (171.68, "sampler")):
    P.put("mode_lamp", f"middle.lamp_{n}", (at(x), at(55.91)), "middle", f"Pad mode {n}")
P.put(
    "fader_cap",
    "middle.crossfader",
    (at(157.0), at(72.56)),
    "middle",
    "Crossfader",
    rot=90,
    cap=dict(capk(), w=d(18.07, "cap outline"), d=d(17.1, "cap outline")),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=72.58, x0=131.0, x1=183.0, w=2.51),
    scale=dict(x0=134.55, x1=179.51, y0=63.2, y1=81.8, ticks=3, major_every=1),
)
for s, n, jx, px, pads, keys, pfl in (
    ("left", 1, 55.6, 15.55, (89.02, 112.12), (18.57, 41.8, 64.95), 89.73),
    ("right", 2, 258.39, 298.75, (201.9, 225.0), (249.2, 272.45, 295.5), 224.27),
):
    P.put("jog_wheel", f"{s}.jog", (at(jx), at(34.37)), s, "Jog wheel")
    P.put(
        "fader_cap",
        f"{s}.pitch",
        (at(px, 0.5), at(34.45)),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=px, y0=15.8, y1=52.95, w=2.51),
        scale=dict(x0=r2(px - 9.0), x1=r2(px + 9.05), y0=18.75, y1=50.16, ticks=11, major_every=5),
    )
    P.put("pfl_key", f"{s}.pfl", (at(pfl), at(35.92)), s, "Headphone cue", photo_color=PINK)
    for i in range(4):
        P.put("pad", f"{s}.pad{i + 1}", (at(pads[i % 2]), at((54.61, 72.69)[i // 2])), s, f"Pad {i + 1}", photo_color=AMB)
    for k, x, nm, col in zip(("sync", "cue", "play"), keys, ("Sync", "Cue", "Play / pause"), (BLUE, PINK, GREEN)):
        P.put(f"key_{k}", f"{s}.{k}", (at(x), at(72.69)), s, nm, photo_color=col)
P.put(
    "jack_35",
    "left_end.main",
    (ph(7.6, "LEFT", "centre", 0.5), ph(12.4, "LEFT", "centre", 0.5)),
    "left_end",
    "Main out",
    face="left",
)
P.put(
    "usb_mini",
    "right_end.usb",
    (ph(8.05, "RIGHT", "centre", 0.5), ph(11.8, "RIGHT", "centre", 0.5)),
    "right_end",
    "USB",
    face="right",
)
P.put(
    "jack_35",
    "right_end.phones",
    (ph(60.1, "RIGHT", "centre", 0.5), ph(12.4, "RIGHT", "centre", 0.5)),
    "right_end",
    "Headphones",
    face="right",
)


# ---- printing on the top: outlines and places straight from the drawing --------------------------------------------------
def say(t, x0, y0, x1, y1, c=WHITE, **k):
    P.text(t, [x0, y0, x1, y1], "TOPD", color=c, **k)


def shape(name, ids, c=WHITE, **k):
    q = [[[r2(a), r2(b)] for a, b in FE[i]["pts"]] for i in ids]
    xs, ys = [p[0] for o in q for p in o], [p[1] for o in q for p in o]
    P.print("printed_icon", [min(xs), min(ys), max(xs), max(ys)], "TOPD", icon=name, outlines=q, color=c, **k)


def line(x0, y0, x1, y1, w, c=WHITE):
    P.print(
        "printed_line",
        [
            r2(min(x0, x1) - (w / 2 if x0 == x1 else 0)),
            r2(min(y0, y1) - (w / 2 if y0 == y1 else 0)),
            r2(max(x0, x1) + (w / 2 if x0 == x1 else 0)),
            r2(max(y0, y1) + (w / 2 if y0 == y1 else 0)),
        ],
        "TOPD",
        points=[[x0, y0], [x1, y1]],
        line_mm=w,
        color=c,
    )


def frame(xc, yc, w, h, lw, r, c):
    P.print(
        "printed_frame", [r2(xc - w / 2), r2(yc - h / 2), r2(xc + w / 2), r2(yc + h / 2)], "TOPD", line_mm=lw, corner_r=r, color=c
    )


say("MASTER", 80.9, 4.6, 91.6, 7.0)
say("GAIN", 92.7, 4.6, 98.7, 7.0)
say("GAIN", 111.5, 4.6, 117.4, 7.0)
say("BROWSE", 151.0, 3.2, 163.0, 5.6)
say("GAIN", 196.6, 4.6, 202.5, 7.0)
say("CUE GAIN", 218.3, 4.2, 230.5, 6.6)
say("MAIN", 8.0, 7.7, 15.1, 10.2)
say("USB", 299.9, 7.8, 306.0, 10.2)
say("LOAD", 134.6, 10.0, 140.8, 12.2)
say("LOAD", 173.2, 10.0, 179.4, 12.2)
say("1", 136.5, 16.1, 138.1, 19.3, on="middle.load_1", level=1.92)
say("2", 175.1, 16.0, 177.7, 19.3, on="middle.load_2", level=1.92)
for x in (89.73, 114.47, 199.52, 224.26):
    say("MIN", r2(x - 6.95), 26.9, r2(x - 3.5), 28.6)
    say("MAX", r2(x + 2.8), 26.9, r2(x + 6.8), 28.6)
RING = dict(
    a=[92, 93, 95, 91, 90, 94, 98, 99, 96, 97],
    b=[78, 74, 73, 77, 75, 76, 81, 82, 79, 80],
    c=[157, 158, 160, 163, 156, 164, 155, 161, 159, 162],
    e=[179, 180, 182, 185, 178, 177, 181, 184, 186, 183],
)
for k in RING.values():
    shape("ring of ten segments round the knob", [f"F{i}" for i in k])
P.print(
    "printed_arc",
    [145.1, 6.03, 168.9, 29.83],
    "TOPD",
    centre=[157.0, 17.93],
    r_outer=11.9,
    arcs=[dict(a0=0, a1=360, w0=1.1, w1=1.1)],
    color=RED,
)
for a, b in ((141.9, 143.0), (143.6, 144.7), (169.3, 170.4), (171.0, 172.1)):
    line(a, 17.93, b, 17.93, 0.4)
for i in ([202, 203, 204, 205], [198, 199, 200, 201], [210, 211, 212, 213], [206, 207, 208, 209]):
    shape("crescent with three bars along the jog rim", [f"F{j}" for j in i])
for x0, x1, mir, xs in ((6.77, 24.81, 0, 15.55), (289.72, 307.76, 1, 298.75)):
    for i in range(11):
        y = r2(18.75 + 3.141 * i)
        w = 0.73 if i in (0, 5, 10) else 0.28
        line(x0, y, r2(xs - 1.27), y, w)
        line(r2(xs + 1.27), y, x1, y, w)
    say("-%", *((25.7, 17.7, 29.5, 19.6) if not mir else (284.9, 17.7, 288.7, 19.6)))
    say("0%", *((25.7, 33.6, 29.5, 35.4) if not mir else (284.9, 33.6, 288.7, 35.4)))
    say("+%", *((25.7, 49.3, 29.5, 51.2) if not mir else (284.9, 49.3, 288.7, 51.2)))
shape("red triangles beside 0%", ["F250", "F251"], RED)
shape("red triangles beside 0%", ["F252", "F253"], RED)
shape("triangle to the left end", ["F6"])
shape("triangle to the right end", ["F7"])
shape("headphone sign", ["F0"])
shape("triangle to the right end", ["F8"])
for x, y, i, x0 in ((112.92, 38.39, "F234", 0), (201.6, 37.72, "F235", 0)):
    frame(x, y, 17.46, 13.92, 0.98, 1.9, RED)
    shape("large deck number", [i])
for x in (100.62, 213.45):
    line(x, 48.0, x, 61.8, 0.68)
    line(x, 65.4, x, 79.1, 0.68)
for a, b in ((80.45, 98.8), (102.4, 120.8), (193.3, 211.7), (215.2, 233.6)):
    line(a, 63.57, b, 63.57, 0.68)
for x in (41.79, 272.45):
    frame(x, 72.67, 68.28, 14.41, 0.7, 2.6, RED)
frame(157.03, 51.18, 43.41, 20.35, 0.7, 1.0, WHITE)
say("LOOP", 154.4, 51.9, 159.6, 53.4)
for a in (149.6, 151.1, 152.5, 160.4, 161.9, 163.4):
    line(a, 52.65, r2(a + 0.9), 52.65, 0.35)
say("CUES", 140.0, 58.3, 144.9, 59.9)
say("AUTO", 150.3, 58.3, 154.9, 59.9)
say("MANUAL", 158.8, 58.3, 166.0, 59.9)
say("SAMPLER", 168.0, 58.3, 176.2, 59.9)
shape("two red chevrons to the left", ["F240", "F241"], RED)
shape("two red chevrons to the right", ["F4805", "F4806"], RED)
for x in (134.55, 157.03, 179.51):
    line(x, 63.2, x, 71.3, 1.04)
    line(x, 73.85, x, 81.8, 1.04)
KT = 2.56
KP = 2.76
for s, x in (("left", (12.2, 25.1, 37.3, 46.5)), ("right", (242.8, 255.7, 267.9, 277.1))):
    say("SYNC", x[0], 70.3, x[1], 74.7, "#eef0ff", on=f"{s}.sync", level=KT)
    say("CUE", x[2], 70.2, x[3], 74.6, "#ffc2d2", on=f"{s}.cue", level=KT)
for s, tri, bx in (("left", "F262", 66.6), ("right", "F272", 297.2)):
    shape("play triangle", [tri], "#d2ffda", on=f"{s}.play", level=KT)
    P.print(
        "printed_icon",
        [bx, 70.2, r2(bx + 2.9), 74.7],
        "TOPD",
        icon="pause: two bars",
        on=f"{s}.play",
        level=KT,
        color="#d2ffda",
        outlines=[[[r2(bx + o), 70.2], [r2(bx + o + 1.0), 70.2], [r2(bx + o + 1.0), 74.7], [r2(bx + o), 74.7]] for o in (0, 1.9)],
    )
for s, i in (("left", "F279"), ("right", "F254")):
    shape("headphone sign", [i], "#ffc2d2", on=f"{s}.pfl", level=2.44)
for s, x in (("left", (83.2, 106.4)), ("right", (196.1, 219.2))):
    for i in range(4):
        say(
            str(i + 1),
            r2(x[i % 2] + (0.4 if i == 0 else 0)),
            (50.9, 68.9)[i // 2],
            r2(x[i % 2] + (2.1 if i == 0 else 3.2)),
            (54.3, 72.4)[i // 2],
            "#ffd9b0",
            on=f"{s}.pad{i + 1}",
            level=KP,
        )
say("PAD MODE", 150.0, 45.1, 164.0, 47.9, "#ff7a50", on="middle.pad_mode", level=KT)
P.brand([21.0, 5.3, 42.0, 10.7], "TOPD", "model name")
P.brand([272.5, 5.8, 294.2, 11.0], "TOPD", "partner logo")
P.brand([137.3, 31.8, 176.5, 38.3], "TOPD", "maker logo")
for s, jx in (("left", 55.6), ("right", 258.39)):
    P.brand([r2(jx - 8.5), 25.9, r2(jx + 8.5), 42.9], "PLATTER", "silver round maker sign on the jog disc", level=5.75)
P.brand([41.0, 9.5, 83.5, 16.5], "FRONT", "raised maker lettering in the relief", face="front")
P.brand([232.0, 9.0, 267.0, 16.0], "FRONT", "raised model name in the relief", face="front")
# ---- the rest ------------------------------------------------------------------------------------------------------------
P.gaps = [
    "The black fields of pads and keys are up to 1.2 mm smaller on every photo than on the drawing; the photos were followed.",
    "Looked for pictures on numark.com, serato.com, digitaldjtips, djworx, audiofanzine, marktplaats, hardoff, thomann, recordcase, bopdj, woodbrass, jrrshop, wikimedia, ifixit, flickr and archive.org. No photo of a used unit of this model was found; five maker studio photos are the only real ones.",
    "No bottom picture of this unit was found. The underside (feet, eight screws, label field, sunk lettering) follows a used sister unit in the same case, the DJ2GO2 Touch; places are good to about 1.5 mm.",
    "The published height of 16 mm does not fit: the straight front, rear and end pictures give about 20 mm for the case and 34 mm with the fader caps.",
    "The straight left end picture gives 9.3 mm for the small knobs, front and rear pictures give 11.7; the front and rear value was used.",
    "The studio photos print LEVEL over the knobs beside the pads, guide and maker pictures print GAIN; GAIN was used.",
    "The hollow of the jog wheel is read from its shading only: depth 1.9 mm below the silver edge, plus or minus 1.",
    "No service manual, inside picture or spare part listing of this unit was found.",
    "How deep the relief of both rails is cut is estimated (0.4 mm).",
]
P.brief = dict(
    summary="Pocket controller, 314 by 86 mm: dark brushed top, black rails with a lozenge relief at the front and rear, two small jog wheels with a silver geared edge, lit keys and pads.",
    start_from="Nothing comparable in size; jog wheel, caps and rails are new.",
    new_shapes=[
        "Rails with a net of 1.62 by 3.03 mm lozenges and a raised notch in the middle.",
        "Jog wheel with 22 ribs under a silver edge, a ring hollow and a flat sunk disc.",
        "Fader cap with hollow flanks and a narrow finger ridge, the same piece three times.",
        "Keys and pads as lit blocks with a slanting edge and a black field.",
        "Slim knobs on a wide flange that fills the opening.",
    ],
)
P.play = [
    "Jog wheels: scratch or bend. Pitch faders: tempo, zero in the middle.",
    "SYNC, CUE, PLAY for each deck.",
    "PAD MODE steps through CUES, AUTO loop, MANUAL loop and SAMPLER; four pads for each deck.",
    "BROWSE turns through the library, LOAD 1 and LOAD 2 load the track.",
    "GAIN for each deck, MASTER GAIN and CUE GAIN; headphone keys pick the deck to hear.",
    "Crossfader mixes both decks.",
]
R = P.raw
for k, f in (("ANGLE", "angle"), ("FADER", "fader"), ("PADS", "pads"), ("PLATTER", "platter")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
