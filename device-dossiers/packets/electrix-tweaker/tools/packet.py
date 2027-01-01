"""Electrix Tweaker packet. Run in the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/electrix-tweaker/ (work/nav.json = outlines of the navigation keys out of the maker's drawing, work/cam-*.json = solved photos).
Plan numbers come from the maker's own CAD top view (Traktor guide p.7, 0.727104 mm per point, every number falls on a 0.5 mm grid; the LED figure on
page 11 of the user manual is drawn 1 point = 1 mm). Heights come from two photos solved together, relative to the face plate."""

import os, sys, json, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "electrix-tweaker"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
S = P.source
S(
    "CAD",
    "manual/Traktor_Reference_Guide.pdf",
    page=7,
    title="Traktor guide p.7: top view out of the maker's CAD, about 9,000 paths, checked on five pitches and two published sizes",
    tag="drw",
    tol=0.1,
)
S(
    "CAD11",
    "manual/Tweaker_User_Manual.pdf",
    page=11,
    title="User manual p.11: encoder rings with every LED slot, 1 point = 1 mm",
    tag="drw",
    tol=0.1,
)
S(
    "REARD",
    "manual/Tweaker_User_Manual.pdf",
    page=8,
    title="User manual p.8: drawing of the rear socket panel",
    tag="drw",
    tol=0.3,
)
S("MAN", "manual/Tweaker_User_Manual.pdf", title="User manual, September 2012: controls, lamps, what is in the box")
S("OVER", "drawing/electrixpro_Tweaker_Blank_Template.pdf", title="Maker template for overlays, the same drawing at 0.8")
S("HERO", "1g5Iqx.webp", title="Maker photo from the front right, 1500 px, bare plate", tag="photo", tol=0.3)
S("TOPB", "pcdn_Tweaker2.jpg", title="Maker photo straight from above, bare plate with all printing", tag="photo", tol=0.4)
S(
    "TOPLE",
    "googleapis_tweaker_6.jpg",
    title="Review unit straight from above with the Traktor LE overlay, 1280 px",
    tag="photo",
    tol=0.3,
)
S("REAR", "googleapis_tweaker_5.jpg", title="Review unit straight on the rear, on its legs, 1280 px", tag="photo", tol=0.4)
S("RCORN", "bonedo_tweaker_3.jpg", title="Review unit from the rear corner")
S("BOT", "bonedo_tweaker_1.jpg", title="Review unit, the whole underside", tag="photo", tol=1.0)
S("BOTL", "bonedo_tweaker_2.jpg", title="Review unit, underside with the four legs screwed in")
S("BOX", "bonedo_tweaker_4.jpg", title="Contents of the box")
S("C7", "bonedo_tweaker_7.jpg", title="Close-up, rear right corner: encoders, pot, pads, end grooves")
S("C8", "bonedo_tweaker_8.jpg", title="Close-up, front left: fader cap, slot, scale, keys, front wall")
S("DARK", "googleapis_tweaker_9.jpg", title="Review unit in the dark, all lamps lit")
S("CORNER", "corner-knob.jpg", title="Close-up, rear left corner: encoders, pot with its scale, big encoder")
S("FADER", "tweaker-fader.jpg", title="Close-up, channel fader cap and slot")
S("NAV", "navigation2.jpg", title="Close-up, the five navigation keys, two of them lit")
S("KEYS", "buttons-square.jpg", title="Close-up, small keys lit")
S("LOW", "djworx_IMG_9168.jpg", title="Review unit, low view of the front left corner")
S("LEGS", "korn_232864_4.jpg", title="Shop picture of the four extension legs on their own")
S("REARM", "pcdn_tweaker4.jpg", title="Maker photo straight on the rear, on its legs")
S("FRONT", "8thstreet_66382_hr3.jpg", title="Maker photo straight on the front, on its legs")
S(
    "BONEDO",
    url="https://www.bonedo.de/artikel/electrix-tweaker-test",
    title="bonedo review: 28 cm deep, 26.5 cm wide, 45 mm high, 88 mm on the legs, faders 60 and 45 mm",
    kind="page",
)
S(
    "DJTT",
    url="https://djtechtools.com/2012/09/27/review-electrix-tweaker-midi-performance-controller/",
    title="DJ TechTools review: 11 x 10.5 x 1.75 in, about 2 lbs, plastic frame, metal top and bottom",
    kind="page",
)
S(
    "SHOP",
    url="https://www.musikhaus-korn.de/en/electrix-tweaker/pd/53107",
    title="Shop page: same size, list of controls",
    kind="page",
)
S("MAKER", url="https://electrixpro.com/tweaker", title="Maker page: manuals, overlays, firmware", kind="page")
c = lambda v, how, tol=0.1: drw(v, "CAD", how, tol)
c11 = lambda v, how, tol=0.05: drw(v, "CAD11", how, tol)
rd = lambda v, how, tol=0.3: drw(v, "REARD", how, tol)
ph = lambda v, src, how, tol=0.3: photo(v, src, how, tol)
f2 = lambda v: round(float(v), 2) + 0.0

# ---- 1. body ---------------------------------------------------------------------------------------------------------------
W, D = c(267.0, "outline; published 10.5 in = 266.7"), c(280.0, "outline; published 11 in = 279.4 and 28 cm")
FOOT = ph(
    2.1,
    "HERO+DJTT",
    "published height 44.5 minus the measured 42.4 from rim to underside; the bonedo figure of 45 gives 2.6",
    0.5,
)
UNDER, RIM = 40.4, 2.0  # underside and rim against the face plate, solved photos, +- 0.3
H = ph(float(FOOT) + UNDER, "HERO+REAR+DJTT", "desk to the face plate: foot + 40.4", 0.5)
H0 = float(H)
P.identity = dict(
    brand="Electrix",
    model="Tweaker",
    maker="Electrix, engineered with Livid Instruments",
    category="controller",
    decks=None,
    mixer_channels=2,
    year_released=pub(2012, "MAN", "manual of September 2012, shown at NAMM in January 2012"),
    status="discontinued",
    colours=["grey with a silver plate"],
    naming='Show as "in the style of a square 2-channel pad controller"; never as the maker\'s product.',
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=c(1.0, "plan corners of the middle body", 0.3),
    published=dict(
        width_mm=tp(266.7, "DJTT", "10.5 in"),
        depth_mm=tp(279.4, "DJTT", "11 in"),
        height_mm=tp(44.5, "DJTT", "1.75 in, desk to the rim, no knobs"),
        weight_kg=tp(0.9, "DJTT", "about 2 lbs"),
    ),
    measured=dict(
        rim_above_desk_mm=ph(H0 + RIM, "HERO+REAR", "rim 2.0 above the face plate", 0.5),
        underside_above_desk_mm=FOOT,
        overall_height_mm=ph(H0 + 18.0, "HERO+REAR", "desk to the top of the encoder knobs", 0.6),
        height_on_the_legs_mm=tp(88, "BONEDO", "desk to the rim with the four extension legs"),
    ),
    feet=dict(count=4, dia_mm=22, centres_mm=[[31.7, 45.0], [234.0, 45.0], [31.7, 234.0], [234.0, 234.0]]),
    engine=dict(
        body_color="#a6a59d",
        face_color="#a6a59d",
        top_color="#cfcfca",
        legend_color="#1a1a1b",
        top_roughness=0.36,
        top_metalness=0.8,
    ),
)
P.materials = [
    dict(part="case_top, case_lower", material="hard plastic", finish="rough fine texture", color="#a6a59d", src="C7"),
    dict(part="face_plate", material="aluminium", finish="brushed from left to right, black print", color="#cfcfca", src="TOPB"),
    dict(part="bottom_plate", material="sheet metal", finish="grey paint, fine texture", color="#9fa5a4", src="BOT"),
    dict(part="keys and pads", material="translucent silicone or soft-touch plastic", finish="matt", color="#cdd6db", src="C7"),
]
P.specs = dict(
    power="USB bus",
    interface="USB type B, class compliant MIDI; MIDI in and out, 5-pin DIN",
    weight_kg=0.9,
    controls="43 keys with lamps (32 small, 6 side, 5 navigation), 8 velocity and pressure pads, 7 push encoders (6 with a ring of 14 lamps), 2 pots, 2 channel faders, 1 crossfader",
    lamps="38 RGB keys, 13 red (navigation and pads), rings of 13 red and 1 blue",
    encoder_steps_per_turn="about 30",
    firmware="5.2 (last)",
    packed_with="4 extension legs, USB cable, quick start poster, disc, overlays for Traktor LE and Ableton Live",
)
P.io = [
    dict(panel="rear", what="MIDI in, 5-pin DIN", count=1),
    dict(panel="rear", what="MIDI out, 5-pin DIN", count=1),
    dict(panel="rear", what="USB type B", count=1),
]
P.check("width of the CAD drawing against the published 10.5 in", W, 266.7, "DJTT", 0.5)
P.check("depth of the CAD drawing against the published 11 in", D, 279.4, "DJTT", 0.5)
P.check("depth of the CAD drawing against the 28 cm of bonedo", D, 280, "BONEDO", 0.5)
P.check(
    "channel fader scale, end line to end line on the solved hero photo, against the published 60 mm travel",
    60.1,
    60,
    "BONEDO",
    1,
)
P.check("diameter of an encoder disc: Traktor guide against the 1:1 figure of the user manual", 31.5, 31.5, "CAD11", 0.5)
P.check("height on the legs: photo (rim to leg end 86.5) against the published 88", 86.5, 88, "BONEDO", 2.5)

# ---- 2. case ---------------------------------------------------------------------------------------------------------------
CX, CY = 133.5, 140.0
SEAM = -4.9
L = UNDER + SEAM  # L = height of the lower frame
up = lambda h: f2(h + UNDER)  # height above the underside for a height against the face plate


def flank(e, bottom):
    """steps of a wall [inset, height above the underside]: three grooves with one sloping and one square flank"""
    q = list(bottom)
    for low in (-26.4, -21.6, -16.9):
        q += [[e, up(low)], [e + 1.3, up(low) + 0.02], [e, up(low + 2.4)]]
    return q + [[e, f2(L)]]


arc = lambda cx, cy, r, a0, a1, n: [
    [f2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n))), f2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))]
    for k in range(n + 1)
]
GATE = (
    [[-35.5, 0], [35.5, 0]] + arc(30, up(-12.7) - 5.5, 5.5, 0, 90, 6) + arc(-30, up(-12.7) - 5.5, 5.5, 90, 180, 6)
)  # opening of the socket panel, seen from behind
gate = dict(pts=[[-x, z if z else -3] for x, z in GATE], d=12, at=[170.5 - CX, -CY, 0], cut=True)
GREY = dict(material="hard plastic", colour="#a6a59d", finish="rough fine texture, warm light grey")
groove = dict(
    groove_pitch=ph(4.8, "HERO+LOW", "three grooves", 0.2),
    groove_w=ph(2.4, "HERO", "mouth of a groove", 0.3),
    groove_deep=ph(1.3, "HERO+REAR", "at its lower corner", 0.4),
    first_groove_below_plate=ph(14.5, "HERO", "upper edge of the first groove", 0.3),
    last_groove_below_plate=ph(26.4, "HERO", "lower corner of the third groove", 0.3),
)
P.part(
    "case_lower",
    "Lower frame with the end cheeks",
    "chassis",
    dict(w=W, d=D, h=ph(L, "HERO+REAR", "underside to the seam", 0.4)),
    dims=dict(
        middle_body_w=c(256.0, "x 5.5 to 261.5"),
        cheek_w=c(5.5, "each side"),
        cheek_y0=c(2.5, "rear end of a cheek"),
        cheek_y1=c(277.5, "front end of a cheek"),
        cheek_plan_r=c(3.0, "plan corner of a cheek", 0.4),
        cheek_lower_edge_above_underside=ph(2.4, "REAR", "cheeks end higher than the middle body", 0.5),
        seam_below_plate=ph(4.9, "HERO+REAR", "line all round", 0.2),
        wall=est(3.0, "usual wall of a moulded frame of this size", 1.0),
        bottom_pocket_deep=est(1.05, "the bottom plate lies level with the edge", 0.4),
        rear_opening_w=rd(71.0, "opening of the socket panel, x 135 to 206"),
        rear_opening_top_below_plate=ph(12.7, "REAR", "upper edge; the manual draws it 1 higher", 0.4),
        rear_opening_corner_r=rd(5.5, "upper corners", 0.5),
        rear_plain_field_x0=ph(129.8, "REAR", "grooves stop with a square end", 0.5),
        rear_plain_field_x1=ph(211.0, "REAR", "grooves stop with a square end", 0.5),
        **groove,
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 2.1 above the desk",
        c="photo",
        src="HERO+REAR+CAD",
        tol=0.3,
        solids=[
            dict(inset=flank(0, [[1.0, 0], [0, 0.8]]), w=256.0, d=280.0, r=1.0),
            dict(inset=flank(0, [[2.0, 2.4], [0.5, 3.0], [0, 4.4]]), w=267.0, d=275.0, r=3.0),
            dict(box=[248.0, 272.0, 60], r=2.0, at=[0, 0, -10], cut=True),
            dict(box=[254.4, 276.2, 6.05], r=1.0, at=[0, -0.4, -5], cut=True),
            gate,
        ]
        + [
            dict(box=[b - a, 3.4, f2(up(-14) - up(-27))], at=[f2((a + b) / 2 - CX), -CY + 1.73, up(-27)], r=0.02)
            for a, b in ((129.8, 134.98), (206.02, 211.0))
        ],
    ),
    look=dict(type="chassis"),
    detail=[
        "One grey ring: a middle body 256 wide and on each end a cheek 5.5 mm wide that is 2.5 mm shorter at the front and at the rear.",
        "Three grooves run round all four sides; the lower flank of a groove is square, the upper one slopes.",
        "On the rear the grooves stop on both sides of the socket panel with square ends.",
        "The step between cheek and body is seen at every corner as an upright line.",
    ],
    refs=[
        ("CAD", "plan outline of body and cheeks"),
        ("HERO", "front and right end with seam and grooves"),
        ("LOW", "front left corner, best view of the groove shape"),
        ("C7", "right end close up"),
        ("REAR", "rear wall, end of the grooves"),
        ("BOT", "lower edges"),
    ],
    build=[
        "Build the stepped ring from the solids.",
        "Fill the plain field round the socket panel.",
        "Cut the opening for the socket panel, 71 mm wide, open at the lower edge.",
        "Break all edges 0.3 mm and give the surface a fine cast texture.",
    ],
    unknown=["whether the cheeks are pieces of their own", "wall thickness and the inside", "exact angle of the sloping flank"],
    **GREY,
)
t = lambda h: f2(h - SEAM)  # height above the seam
CHK = (
    [[-133.5, 0]]
    + [[f2(-130.5 - 3 * math.cos(math.radians(a))), t(-1.7 + 3 * math.sin(math.radians(a)))] for a in range(0, 91, 15)]
    + [[130.5 + 3 * math.sin(math.radians(a)), t(-1.7 + 3 * math.cos(math.radians(a)))] for a in range(0, 91, 15)]
    + [[133.5, 0]]
)
CHK = [[f2(x), z] for x, z in CHK]
P.part(
    "case_top",
    "Upper frame with the raised rim",
    "other",
    dict(w=W, d=D, h=ph(RIM - SEAM, "HERO", "seam to the top of the rim", 0.3)),
    dims=dict(
        rim_above_plate=ph(RIM, "HERO", "flat top of the rim", 0.3),
        window_w=c(247.6, "x 9.7 to 257.3"),
        window_d=c(265.0, "y 7.5 to 272.5"),
        rim_flat_x0=c(6.64, "flat top begins, both ends"),
        rim_flat_y0=c(3.77, "flat top begins, front and rear"),
        bevel_foot_below_plate=ph(0.95, "HERO+REAR", "the bevel of the front and rear meets the wall", 0.2),
        cheek_top_above_plate=ph(1.3, "HERO", "beside the body", 0.3),
        cheek_top_r=ph(3.0, "HERO+CAD", "round upper edge of a cheek", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="seam, 4.9 below the face plate",
        c="photo",
        src="HERO+CAD",
        tol=0.3,
        solids=[
            dict(
                pts=[[-128, 0.15], [-128, t(1.4)], [-126.86, t(2)], [126.86, t(2)], [128, t(1.4)], [128, 0.15]],
                d=280.0,
                within=[
                    dict(side=[[-140, 0], [-140, t(-0.95)], [-136.23, t(2)], [136.23, t(2)], [140, t(-0.95)], [140, 0]], w=270)
                ],
            ),
            dict(pts=[[x, max(z, 0.15)] for x, z in CHK], d=275.0),
            dict(box=[248.0, 272.0, 5], at=[0, 0, -4.2], cut=True),
            dict(box=[247.6, 265.0, 30], r=0.5, at=[0, 0, -5], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    detail=[
        "The face plate lies 2 mm deep inside this frame.",
        "Front and rear edge fall off in a flat bevel, the ends are round.",
        "The rim is 2.2 mm wide at the ends and 3.7 mm at the front and rear.",
    ],
    refs=[
        ("CAD", "all rim lines in plan"),
        ("HERO", "bevel, seam and depth of the plate"),
        ("C7", "rear right corner close up"),
        ("CORNER", "rear left corner"),
        ("LOW", "front bevel"),
    ],
    build=[
        "Build the frame from the solids.",
        "Leave a dark gap of 0.15 mm at the seam.",
        "Break the inner edge of the rim 0.2 mm.",
    ],
    unknown=["how it is fixed to the lower frame"],
    **GREY,
)
P.part(
    "face_plate",
    "Face plate (top cover)",
    "plate",
    dict(
        w=c(247.4, "window minus a gap of 0.1"),
        d=c(264.8, "window minus a gap of 0.1"),
        h=est(1.2, "usual sheet for a brushed front plate", 0.4),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#cfcfca",
    finish="brushed from left to right, clear; black print",
    dims=dict(openings=61, below_the_rim=ph(RIM, "HERO", "depth", 0.3)),
    detail=[
        "Brushed lines run from left to right.",
        "A black band 8 mm deep runs along the rear edge.",
        "The plate carries only lines and scales; all words lie on loose overlay sheets that are laid between the rims.",
        "No screw is seen from above.",
    ],
    refs=[
        ("CAD", "window and every opening"),
        ("TOPB", "whole plate with its print"),
        ("HERO", "plate at an angle"),
        ("FADER", "brushing close up"),
        ("CORNER", "corner of the plate below the rim"),
    ],
    build=[
        "Flat sheet, square corners.",
        "Cut every opening from assembly.json.",
        "Print from dossier.json, brushed anisotropic highlight from left to right.",
    ],
    unknown=["true thickness"],
)


# openings: outer line = plate, inner line = edge of the black frame that stands in it (0.25 mm inside)
def rr(x, y, w, d, r, n=5):
    return [
        [
            f2(x + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * k / n))),
            f2(y + sy * (d / 2 - r) + r * math.sin(math.radians(a0 + 90 * k / n))),
        ]
        for sx, sy, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180))
        for k in range(n + 1)
    ]


def ring(x, y, dia, n=48):
    return [[f2(x + dia / 2 * math.cos(2 * math.pi * k / n)), f2(y + dia / 2 * math.sin(2 * math.pi * k / n))] for k in range(n)]


KX, KY, PX, PY, EX, EY = (
    [61.4 + 20.6 * i for i in range(8)],
    [164 + 20.6 * i for i in range(4)],
    [73.5 + 40 * i for i in range(4)],
    [86, 126],
    [31.5, 235.5],
    [34, 69, 104],
)
raw = json.load(open(f"{RAW}/work/nav.json"))
NC = (158.5, 37.0)


def lap(q, e):
    """closed outline moved inward by e mm"""
    n = len(q)
    area = sum(q[i][0] * q[(i + 1) % n][1] - q[(i + 1) % n][0] * q[i][1] for i in range(n))
    s, out = (1 if area > 0 else -1), []
    for i in range(n):
        a, b = q[i - 1], q[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = math.hypot(dx, dy)
        out.append([f2(q[i][0] - s * e * dy / l), f2(q[i][1] + s * e * dx / l)])
    return out


def thin(q):
    return [p for i, p in enumerate(q) if i == 0 or math.dist(p, q[i - 1]) > 0.12]


big = lambda x0, y0, h: thin(
    next(
        q
        for q in raw
        if abs(min(p[0] for p in q) - x0) < 0.05
        and abs(min(p[1] for p in q) - y0) < 0.05
        and abs(max(p[1] for p in q) - y0 - h) < 0.05
    )[:-1]
)
SECT = dict(up=big(146.66, 16.65, 12.34), left=big(138.15, 25.17, 23.66))
SECT["down"] = [[x, f2(74 - y)] for x, y in SECT["up"]]
SECT["right"] = [[f2(317 - x), y] for x, y in SECT["left"]]
OPEN = (
    [(rr(x, y, 16.5, 16.5, 3.25), rr(x, y, 16.0, 16.0, 3.0)) for y in KY for x in KX]
    + [(rr(x, y, 31.9, 31.9, 3.45), rr(x, y, 31.4, 31.4, 3.2)) for y in PY for x in PX]
    + [(rr(x, y, 20, 12, 3.25), rr(x, y, 19.5, 11.5, 3.0)) for x in EX for y in (130.5, 146.5, 254)]
    + [(rr(x, 200, 5, 70.5, 1.75), rr(x, 200, 4.5, 70.0, 1.5)) for x in EX]
    + [
        (rr(133.5, 254, 60.5, 5, 1.75), rr(133.5, 254, 60.0, 4.5, 1.5)),
        (ring(108.5, 37, 41.9, 72), ring(108.5, 37, 41.4, 72)),
        (ring(158.5, 37, 13.5), ring(158.5, 37, 13.0)),
    ]
    + [(q, lap(q, 0.25)) for q in SECT.values()]
    + [(ring(x, 34, 20.55), ring(x, 34, 20.05)) for x in (63.5, 203.5)]
)
mv = lambda q: [[f2(x - CX), f2(y - CY)] for x, y in q]
P.part(
    "black_frame",
    "Black frame behind the face plate",
    "other",
    dict(
        w=est(247.0, "fills the window of the case below the plate", 1),
        d=est(264.4, "fills the window of the case below the plate", 1),
        h=est(3.0, "sheet plus the lips that stand in the openings", 1),
    ),
    dims=dict(
        lip_w=c(0.25, "double line round every opening", 0.1),
        lip_below_plate=ph(0.1, "FADER+NAV", "about level with the plate", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="lower side of the frame, 3.1 below the face plate",
        c="drw",
        src="CAD",
        tol=0.2,
        solids=[
            dict(
                xy=mv(rr(CX, CY, 247.0, 264.4, 0.5)),
                holes=[mv(i) for _, i in OPEN] + [mv(ring(x, y, 31.6)) for x in EX for y in EY],
                h=1.8,
            )
        ]
        + [dict(xy=mv(lap(o, 0.02)), holes=[mv(i)], h=1.2, at=[0, 0, 1.8]) for o, i in OPEN],
    ),
    look=dict(type="bezel"),
    material="black plastic",
    colour="#19191b",
    finish="satin",
    detail=["Every key, pad, slot and knob opening shows a narrow black edge inside the metal; keys never touch bare metal."],
    refs=[
        ("CAD", "double line round every opening"),
        ("FADER", "grey-black edge round the slot"),
        ("NAV", "black edge round the navigation keys"),
        ("KEYS", "black field round the keys"),
    ],
    build=[
        "Sheet with all openings 0.25 mm smaller than those of the plate.",
        "A lip round each opening up to the level of the plate.",
    ],
    unknown=["its true shape below the plate: only the lips can be seen"],
)
CH = lambda b, x, y: dict(box=b, at=[x - CX, y - CY, -0.01], r=min(b[:2]) / 2 - 0.05, cut=True)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=ph(254.0, "BOT", "x 5 to 262 read; it can not be wider than the middle body of 256", 1.5),
        hgt=ph(275.8, "BOT", "y 1.5 to 277.3", 1.5),
        protrude=est(1.0, "usual steel sheet", 0.3),
    ),
    dims=dict(
        pressed_field_w=ph(20, "BOT", "four long pressed fields in the shape of a #", 1.5),
        pressed_deep=est(0.4, "shadow lines only", 0.3),
        rear_notch_x0=ph(135.5, "BOT", "gap for the socket panel", 1),
        rear_notch_x1=ph(205.8, "BOT", "gap for the socket panel", 1),
        small_hole_dia=ph(3, "BOT", "two holes near the front", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="inner side; the visible side is 1.0 further out",
        c="photo",
        src="BOT",
        tol=1.0,
        solids=[dict(box=[254.0, 275.8, 1.0], r=1.0)]
        + [
            dict(box=[w, d, 1], at=[f2(x - 133.5), f2(139.6 - y), 0.6], r=min(w, d) / 2 - 0.1, cut=True)
            for w, d, x, y in (
                (20, 216.5, 72, 140.7),
                (21, 216.5, 193.5, 140.7),
                (210.5, 18.5, 134.2, 76.7),
                (210.5, 19.5, 134.2, 202.2),
            )
        ]
        + [dict(cyl=[3, 3], at=[f2(x - 133.5), f2(139.6 - y), -1], cut=True) for x, y in ((45.3, 271.2), (218.2, 271.7))]
        + [dict(box=[70.3, 5, 4], at=[f2(170.65 - 133.5), f2(139.6 - 1.5), -1], cut=True)],
    ),
    look=dict(type="label", style="plate"),
    material="steel sheet, painted",
    colour="#9fa5a4",
    finish="grey paint with a fine texture",
    detail=[
        "A plate of its own, let into the plastic frame.",
        "Four long fields with round ends are pressed into it and cross like a #.",
        "Fourteen screws sit in shallow round dimples.",
        "Four nuts take the extension legs.",
    ],
    refs=[("BOT", "whole underside"), ("BOTL", "the same with the legs"), ("DJTT", "review names the metal bottom")],
    build=["Flat sheet with small steps at the corners.", "Press the four crossing fields.", "Dimple below each screw."],
    unknown=["whether the crossing fields are pressed in or out", "sheet thickness"],
)
P.part(
    "foot",
    "Round foot",
    "foot",
    dict(dia=ph(22, "BOT", "four black discs", 0.8), h=FOOT),
    profile=dict(kind="revolve", rz=[[10.4, 0], [10.8, 0.2], [11, 0.6], [11, 2.1]], base="desk", c="photo", src="BOT", tol=0.8),
    look=dict(type="foot"),
    material="rubber or foam",
    colour="#111112",
    finish="matt black",
    refs=[("BOT", "four discs"), ("BOTL", "four discs beside the legs")],
    build=["Flat disc glued to the bottom plate."],
    unknown=["thickness: only from the published height"],
)
cross = lambda z, l, w=0.9: [dict(box=[l, w, 2], at=[0, 0, z], cut=True), dict(box=[w, l, 2], at=[0, 0, z], cut=True)]
P.part(
    "bottom_screw",
    "Pan head screw of the bottom",
    "screw",
    dict(dia=ph(5.6, "BOT", "silver head", 0.6), h=est(1.4, "low pan head in its dimple", 0.5)),
    profile=dict(
        kind="solids",
        base="bottom plate",
        c="photo",
        src="BOT",
        tol=0.6,
        solids=[dict(cyl=[5.6, 1.4], bevel=0.6)] + cross(0.5, 3.2),
    ),
    look=dict(type="screw"),
    material="steel, nickel-plated",
    colour="#cfd2d2",
    finish="bright",
    dims=dict(recess="cross"),
    refs=[("BOT", "fourteen heads"), ("BOTL", "fourteen heads")],
    build=["Pan head with a cross recess, in a dimple 9 mm wide."],
    unknown=["thread and length"],
)
P.part(
    "rear_edge_screw",
    "Screw at the rear edge of the bottom",
    "screw",
    dict(dia=ph(5.2, "BOT", "yellowish head", 0.6), h=est(1.0, "flat head", 0.4)),
    profile=dict(
        kind="solids",
        base="bottom plate",
        c="photo",
        src="BOT",
        tol=0.6,
        solids=[dict(cyl=[5.2, 1.0], bevel=0.4)] + cross(0.3, 3.0),
    ),
    look=dict(type="screw"),
    material="steel, nickel-plated",
    colour="#c9c3ae",
    finish="satin, a little yellow",
    dims=dict(recess="cross"),
    refs=[("BOT", "two heads beside the serial label"), ("BOTL", "the same")],
    build=["Flat head with a cross recess."],
    unknown=["thread: it holds the socket panel, most likely"],
)
hexa = lambda af: [
    [
        f2(af / 2 / math.cos(math.pi / 6) * math.sin(math.radians(a))),
        f2(af / 2 / math.cos(math.pi / 6) * math.cos(math.radians(a))),
    ]
    for a in range(0, 360, 60)
]
P.part(
    "leg_nut",
    "Hex nut for an extension leg",
    "other",
    dict(dia=ph(10.6, "BOT", "across the corners", 0.6), h=est(1.6, "press nut, stands a little out of the plate", 0.6)),
    dims=dict(across_flats=ph(9.3, "BOT", "pale hexagon", 0.6), bore_dia=ph(6.3, "BOT", "dark hole", 0.6)),
    profile=dict(
        kind="solids",
        base="bottom plate",
        c="photo",
        src="BOT",
        tol=0.6,
        solids=[dict(xy=hexa(9.3), holes=[ring(0, 0, 6.3, 24)], h=1.6)],
    ),
    look=dict(type="nut"),
    material="steel, zinc-plated",
    colour="#dadcd8",
    finish="pale, satin",
    refs=[("BOT", "four nuts, one straight on"), ("LEGS", "the threaded studs that go in")],
    build=["Hexagon with a threaded bore."],
    unknown=["thread: M6 or 1/4 in fits the hole"],
)
P.part(
    "extension_leg",
    "Extension leg",
    "foot",
    dict(
        dia=ph(24.2, "REAR", "at the case", 0.7),
        h=ph(44.5, "REAR+BONEDO", "photo 44.1, published 88 minus 44.5 = 43.5, plus the thickness of the foot", 1.2),
    ),
    dims=dict(
        lower_dia=ph(20.4, "REAR", "above the end step", 0.6),
        end_dia=ph(17.4, "REAR", "last 3 mm", 0.6),
        stud_dia=est(6.0, "fits the 6.3 hole of the nut", 0.5),
        stud_len=est(9, "proportion on the shop picture", 2),
    ),
    profile=dict(
        kind="solids",
        base="desk side",
        c="photo",
        src="REAR+LEGS",
        tol=0.8,
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [8.0, 0],
                    [8.7, 0.7],
                    [8.7, 2.8],
                    [10.0, 3.0],
                    [10.25, 3.6],
                    [12.1, 44.5],
                    [10.2, 44.5],
                    [10.0, 38],
                    [0, 38],
                ]
            ),
            dict(cyl=[9, 5.5], at=[0, 0, 38]),
            dict(cyl=[6, 15], at=[0, 0, 38.5], colour="#c2a45c", metal=True),
        ],
    ),
    look=dict(type="foot"),
    material="black plastic, brass stud",
    colour="#1b1a1a",
    finish="satin",
    detail=[
        "Loose in the box, screwed in by hand to lift the unit to the height of a turntable.",
        "Hollow at the upper end with a brass stud in the middle.",
    ],
    refs=[
        ("LEGS", "four legs on their own"),
        ("REAR", "two legs from behind"),
        ("BOTL", "four legs in place"),
        ("BOX", "legs in the box"),
        ("FRONT", "two legs from the front"),
    ],
    build=["Turn the tapered body.", "Hollow the upper end, set the stud."],
    unknown=["thread"],
)
LAB = lambda id, n, w, h, col, txt: P.part(
    id,
    n,
    "label",
    dict(w=ph(w, "BOT", "underside", 1), hgt=ph(h, "BOT", "underside", 1), protrude=est(0.1, "film", 0.05)),
    look=dict(type="label"),
    material="printed film",
    colour=col,
    finish="satin",
    detail=[txt],
    refs=[("BOT", "place and size"), ("BOTL", "the same")],
    build=["Thin rectangle with neutral lines."],
)
LAB("label_rules", "Label with the radio rules", 40, 20.3, "#e9ebea", "Small black text on white: use neutral lines.")
LAB("label_origin", "Label with the country of origin", 28, 4, "#1a1a1a", "White capitals MADE IN CHINA on black.")
LAB("label_serial", "Serial number label", 36, 8.6, "#f0f0ee", "Black number on white: do not copy the number, use neutral text.")
P.part(
    "socket_panel",
    "Socket panel of the rear",
    "panel",
    dict(
        w=rd(70.8, "opening minus a small gap"),
        hgt=ph(27.0, "REAR", "visible part; the manual draws 28.5", 0.5),
        protrude=est(1.0, "steel sheet", 0.3),
    ),
    dims=dict(
        behind_the_wall=ph(2.0, "REAR", "recessed", 1.0),
        corner_r=rd(5.5, "upper corners", 0.5),
        lower_lip_h=rd(1.1, "dark line and lip along the lower edge", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="back of the sheet; seen from behind the unit",
        c="drw",
        src="REARD",
        tol=0.4,
        solids=[
            dict(
                xy=[
                    [f2(x), f2(-(z - 14.2))]
                    for x, z in [[-35.4, 0.7], [35.4, 0.7]] + arc(29.9, 22.2, 5.5, 0, 90, 6) + arc(-29.9, 22.2, 5.5, 90, 180, 6)
                ],
                holes=[ring(-22.0, -2.7, 15.8), ring(2.0, -2.7, 15.8), rr(23.0, 1.8, 12.3, 10.9, 0.3)],
                h=1.0,
            )
        ],
    ),
    look=dict(type="label", style="panel"),
    material="steel sheet, painted",
    colour="#b3b4ae",
    finish="satin grey, a little lighter than the frame; black print",
    refs=[
        ("REARD", "outline, sockets, screws and words"),
        ("REAR", "the same straight on"),
        ("RCORN", "recess at an angle"),
        ("REARM", "maker photo"),
    ],
    build=[
        "Sheet with two round upper corners, 2 mm behind the wall.",
        "Dark line 1 mm above its lower edge.",
        "Print MIDI IN and MIDI OUT.",
    ],
    unknown=["exact depth of the recess (1 to 3 mm)"],
)

# ---- 3. knobs --------------------------------------------------------------------------------------------------------------
ZE, ZP, ZB = (
    ph(18.0, "HERO+REAR", "top of the encoder knob above the plate", 0.4),
    ph(16.4, "HERO+REAR", "top of the pot knob above the plate", 0.4),
    ph(14.3, "HERO+REAR", "top of the big knob above the plate", 0.4),
)


def knob(top, skirt, cap, flat):
    s, r, q = skirt / 2, cap / 2, flat / 2
    return [
        [0, 0.3],
        [s - 1.0, 0.3],
        [s, 0.5],
        [s, 1.1],
        [s - 0.5, 1.6],
        [s - 1.25, 2.1],
        [r + 0.75, 2.75],
        [r + 0.35, 3.5],
        [r + 0.28, 3.8],
        [r + 0.02, f2(top - 0.95)],
        [r - 0.15, f2(top - 0.6)],
        [q, f2(top - 0.3)],
        [q * 0.6, f2(top - 0.08)],
        [0, top],
    ]


def flutes(rz, top, cap, n=54):
    a = [
        [
            f2((cap / 2 + (0.45 if k % 2 else 0.12)) * math.cos(math.pi * k / n)),
            f2((cap / 2 + (0.45 if k % 2 else 0.12)) * math.sin(math.pi * k / n)),
        ]
        for k in range(2 * n)
    ]
    core = [[min(r, cap / 2 + 0.1), z] if 3.4 < z < top - 0.9 else [r, z] for r, z in rz]
    return [dict(rz=core), dict(xy=a, h=f2(top - 1.0 - 3.6), at=[0, 0, 3.6], within=[dict(rz=rz)])]


E_, P_ = knob(18.0, 20.0, 14.5, 13.45), knob(16.4, 19.4, 14.3, 12.95)
BLK = dict(material="black plastic", colour="#19191b", finish="satin side, smooth top; the skirt shines")
FL = dict(
    flutes=est(54, "counted by the spacing on the solved hero photo: 50 to 58", 4),
    flute_from=ph(3.6, "HERO+C7", "foot of the fluted part", 0.5),
)
P.part(
    "encoder_knob",
    "Push encoder knob",
    "encoder",
    dict(dia=c(14.5, "cap at the top; 15.1 at its foot on the photo"), skirt_dia=c(20.0, "foot"), h=ZE),
    dims=dict(
        top_dia=c(13.45, "flat top"),
        skirt_step_dia=c(19.0, "inner line of the foot"),
        foot_dia_of_cap=ph(15.1, "HERO", "cap just above the skirt", 0.3),
        disc_hole_dia=est(20.6, "as the pot opening", 0.5),
        **FL,
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the plate] with a fine fluted belt",
        rz=E_,
        base="face plate",
        c="photo",
        src="HERO+CAD",
        tol=0.4,
        solids=flutes(E_, 18.0, 14.5),
    ),
    look=dict(type="encoder", style="encoder_small fluted", cap_color="#19191b", body_color="#19191b", ribs=54),
    motion=dict(kind="rotate and push", axis="z", range_deg=None, travel_mm=est(0.5, "usual push switch of an encoder", 0.3)),
    detail=[
        "Six pieces, all the same. Smooth top with a very low dome and no line.",
        "Fine upright flutes on the side, smooth band below the top edge.",
        "The skirt is a shallow cup with a bright edge.",
        "The real knobs lean up to 0.7 mm off their axis.",
    ],
    refs=[
        ("CAD", "five circles"),
        ("CAD11", "the same circles at 1:1"),
        ("HERO", "six knobs at an angle"),
        ("C7", "three knobs close up"),
        ("CORNER", "three knobs from the side"),
        ("REAR", "height from behind"),
    ],
    build=["Turn the outline.", "Cut 54 fine flutes.", "Polish the skirt."],
    unknown=["maker part number"],
    **BLK,
)
LN = lambda rz, w, r0: [
    dict(
        box=[w, 8, 6],
        at=[0, -(r0 + 4), 12.0],
        within=[dict(rz=[[r + 0.05 if r else 0, z + 0.05] for r, z in rz])],
        colour="#f1f1ee",
    )
]
P.part(
    "pot_knob",
    "Rotary knob with white line",
    "knob",
    dict(dia=c(14.3, "cap at the top"), skirt_dia=c(19.4, "foot"), h=ZP),
    dims=dict(
        opening_dia=c(20.55, "round hole of the plate"),
        top_dia=c(12.95, "flat top"),
        line_w=ph(0.9, "C7+HERO", "white line", 0.2),
        line_r0=ph(2.0, "C7", "inner end of the line", 0.5),
        **FL,
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the plate], fluted belt and white line",
        rz=P_,
        base="face plate",
        c="photo",
        src="HERO+CAD",
        tol=0.4,
        solids=flutes(P_, 16.4, 14.3) + LN(P_, 0.9, 2.0),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#19191b", body_color="#19191b", ribs=54),
    motion=dict(kind="rotate", axis="z", range_deg=ph(300, "TOPB+HERO", "end marks at 210 and 150 degrees", 6)),
    detail=[
        "Same shape as the encoder knob, 1.6 mm lower and a little narrower.",
        "White line from near the middle over the top edge and a short way down the side.",
        "Click in the middle position.",
        "A small notch is seen in the foot of the skirt on the hero photo.",
    ],
    refs=[
        ("CAD", "five circles"),
        ("C7", "line and flutes close up"),
        ("HERO", "two knobs at an angle"),
        ("CORNER", "side view"),
        ("TOPB", "straight from above"),
    ],
    build=["Turn the outline.", "Cut 54 fine flutes.", "Lay the white line on the surface."],
    unknown=["maker part number"],
    **BLK,
)
B_ = [[0, 0.4], [19.0, 0.4], [19.7, 0.8], [19.7, 1.2], [19.3, 13.2], [19.2, 13.5], [18.4, 14.25], [0, 14.3]]
P.part(
    "big_knob",
    "Large push encoder knob",
    "encoder",
    dict(dia=c(39.4, "foot"), h=ZB),
    dims=dict(
        opening_dia=c(41.9, "round hole of the plate"),
        top_dia=c(38.4, "top edge"),
        flat_top_dia=c(36.8, "inside the bevel"),
        grub_hole_dia=ph(2.5, "FRONT", "small hole in the side, seen from the front", 1),
    ),
    profile=dict(
        kind="solids",
        what="turned outline [radius, height above the plate]",
        rz=B_,
        base="face plate",
        c="photo",
        src="HERO+CAD",
        tol=0.4,
        solids=[dict(rz=B_), dict(cyl=[2.5, 6], at=[14.5, 14.5, 6.0], axis=[1, 1, 0], cut=True)],
    ),
    look=dict(type="encoder", style="large metal", cap_color="#1c1c1e", body_color="#1a1a1c"),
    material="aluminium, black (looks spun)",
    colour="#1c1c1e",
    finish="satin side, top with fine turned circles: cone-shaped highlights",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, travel_mm=est(0.5, "usual push switch of an encoder", 0.3)),
    detail=[
        "Smooth, no line, no lamps.",
        "A narrow bright bevel runs round the top.",
        "Small hole for a grub screw in the side.",
    ],
    refs=[
        ("CAD", "five circles"),
        ("HERO", "side and top"),
        ("CORNER", "turned circles close up"),
        ("TOPB", "straight from above"),
        ("REAR", "height from behind"),
    ],
    build=["Turn the outline.", "Anisotropic highlight in circles on the top.", "Drill the grub screw hole."],
    unknown=["metal or plastic: no text says it", "exact place of the grub screw"],
)
SL = [[f2(12.75 * math.sin(2 * math.pi * k / 14)), f2(-12.75 * math.cos(2 * math.pi * k / 14)), 360 * k / 14] for k in range(14)]


def slot(x, y, deg, w, l):
    a = math.radians(deg)
    q = [[w / 2 * math.cos(math.radians(b)), -(l - w) / 2 - w / 2 * math.sin(math.radians(b))] for b in range(0, 181, 30)] + [
        [-w / 2 * math.cos(math.radians(b)), (l - w) / 2 + w / 2 * math.sin(math.radians(b))] for b in range(0, 181, 30)
    ]
    return [[f2(x + u * math.cos(a) - v * math.sin(a)), f2(y + u * math.sin(a) + v * math.cos(a))] for u, v in q]


P.part(
    "led_disc",
    "Black disc with 14 lamp slots",
    "ring",
    dict(dia=c11(31.4, "fills the opening of 31.5"), h=est(2.0, "part of the black frame, most likely", 1)),
    dims=dict(
        opening_dia=c11(31.5, "round hole of the plate"),
        inner_line_dia=c11(31.0, "edge"),
        hole_dia=est(20.6, "as the pot opening", 0.5),
        slots=14,
        slot_circle_r=c11(12.75, "middle of the slots"),
        slot_len=c11(3.5, "radial"),
        slot_w=c11(1.8, "across, round ends"),
    ),
    profile=dict(
        kind="solids",
        base="2.0 below the face plate",
        c="drw",
        src="CAD11",
        tol=0.1,
        solids=[dict(xy=ring(0, 0, 31.4, 72), holes=[ring(0, 0, 20.6)] + [slot(x, y, a, 1.8, 3.5) for x, y, a in SL], h=2.0)],
    ),
    look=dict(type="ring"),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin",
    detail=[
        "Level with the plate.",
        "The slot at the front (180 degrees) is the blue one, the other thirteen are red.",
        "Slots stand every 25.7 degrees, the first one at the rear.",
    ],
    refs=[
        ("CAD11", "all slots at 1:1"),
        ("C7", "three discs close up"),
        ("CORNER", "lamps off"),
        ("TOPB", "straight from above"),
    ],
    build=["Flat ring.", "Cut 14 slots with round ends."],
    unknown=["whether it is one piece with the black frame"],
)
for k, n, off, on, w in (
    ("led_red", "Lamp slot, red", "#8b8f92", "#ff1f2e", "thirteen in each ring"),
    ("led_blue", "Lamp slot, blue", "#8b8f92", "#2f8bff", "one in each ring, at the front"),
):
    P.part(
        k,
        n,
        "led",
        dict(w=c11(1.6, "inner line"), d=c11(3.3, "inner line"), h=est(1.8, "light pipe", 0.6)),
        profile=dict(
            kind="solids",
            base="1.9 below the face plate",
            c="drw",
            src="CAD11",
            tol=0.1,
            solids=[dict(xy=slot(0, 0, 0, 1.6, 3.3), h=1.8, colour=on, glow=1.0)],
        ),
        look=dict(type="led", light=on),
        light=dict(colour=on, where="the whole slot; grey-white when off"),
        material="milky plastic",
        colour=off,
        finish="satin",
        detail=[w[0].upper() + w[1:] + "."],
        refs=[("CAD11", "shape"), ("C7", "lit and unlit slots"), ("DARK", "all lit")],
        build=["Round-ended pipe, 0.1 mm below the disc."],
    )

# ---- 4. keys, pads, fader cap ----------------------------------------------------------------------------------------------
RGB = dict(
    colour="#5aa8ff",
    where="the whole key glows; RGB lamp, seen in white, pink, blue, cyan, yellow, green; a soft bright spot in the middle",
)
RED = dict(colour="#ff4a6e", where="the whole key glows red to pink, brighter in the middle")
SOFT = dict(material="translucent soft-touch plastic or silicone", colour="#cdd6db", finish="matt; cool light grey when off")
KZ = ph(2.0, "HERO+C8", "flat top above the plate", 0.4)


def cap(id, name, kind, w, d, o, r, mid, flat, light, style, refs, detail, **kw):
    P.part(
        id,
        name,
        kind,
        dict(w=c(w, "foot of the key"), d=c(d, "foot of the key"), h=KZ, corner_r=est(r, "opening radius minus the gap", 0.4)),
        dims=dict(
            opening_w=c(o[0], "outer line"),
            opening_d=c(o[1], "outer line"),
            opening_corner_r=c(o[2], "corner", 0.2),
            top_w=c(w - 2 * flat, "flat top"),
            top_d=c(d - 2 * flat, "flat top"),
            shoulder_w=c(w - 2 * mid, "middle line"),
        ),
        profile=dict(
            kind="solids",
            base="face plate",
            c="drw",
            src="CAD+HERO",
            tol=0.3,
            solids=[dict(inset=[[0, -1.6], [0, 0.1], [mid, 1.5], [(mid + flat) / 2, 1.85], [flat, 2.0]], w=w, d=d, r=r)],
        ),
        look=dict(type="performance_pad" if kind == "pad" else "button", style=style, light=light["colour"], cap_color="#cdd6db"),
        light=light,
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "soft key on a rubber mat", 0.6)),
        refs=refs,
        detail=detail,
        build=[
            "Rounded block whose sides lean in a little.",
            "Round the upper edge.",
            "Milky material with an even glow from below.",
        ],
        unknown=["how far it sinks when pressed"],
        **SOFT,
        **kw,
    )


cap(
    "key",
    "Small key",
    "button",
    14.0,
    14.0,
    (16.5, 16.5, 3.25),
    2.0,
    0.5,
    1.0,
    RGB,
    "rect lit_full",
    [
        ("CAD", "five outlines"),
        ("KEYS", "close up, lit"),
        ("C8", "close up at a low angle"),
        ("HERO", "all 32 keys"),
        ("DARK", "colours"),
    ],
    ["Thirty-two pieces in four rows of eight, 20.6 mm apart.", "No print on the key."],
)
cap(
    "side_key",
    "Side key",
    "button",
    17.5,
    9.5,
    (20.0, 12.0, 3.25),
    2.0,
    0.5,
    1.0,
    RGB,
    "rect lit_full",
    [("CAD", "five outlines"), ("C8", "three keys close up"), ("FADER", "two keys, off"), ("HERO", "six keys")],
    ["Six pieces, three on each side."],
)
cap(
    "pad",
    "Drum pad",
    "pad",
    29.0,
    29.0,
    (31.9, 31.9, 3.45),
    2.1,
    0.5,
    1.5,
    RED,
    "pad_rgb",
    [
        ("CAD", "five outlines"),
        ("C7", "five pads close up, off"),
        ("CORNER", "two pads, off"),
        ("HERO", "all eight, lit"),
        ("C8", "two pads, lit"),
    ],
    ["Eight pieces in two rows of four, 40 mm apart.", "Feels how hard it is struck and pressed."],
)
P.part(
    "nav_centre",
    "Navigation key, middle",
    "button",
    dict(dia=c(11.0, "foot"), h=KZ),
    dims=dict(opening_dia=c(13.5, "outer line"), top_dia=c(9.0, "flat top"), shoulder_dia=c(10.0, "middle line")),
    profile=dict(
        kind="solids",
        rz=[[0, -1.6], [5.5, -1.6], [5.5, 0.1], [5.0, 1.5], [4.75, 1.85], [4.5, 2.0], [0, 2.0]],
        base="face plate",
        c="drw",
        src="CAD+HERO",
        tol=0.3,
        solids=[dict(rz=[[0, -1.6], [5.5, -1.6], [5.5, 0.1], [5.0, 1.5], [4.75, 1.85], [4.5, 2.0], [0, 2.0]])],
    ),
    look=dict(type="button", style="round lit_full", light="#ff4a6e", cap_color="#cdd6db"),
    light=RED,
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "soft key on a rubber mat", 0.6)),
    refs=[("CAD", "five circles"), ("NAV", "close up, off"), ("HERO", "lit")],
    build=["Low round button with a soft upper edge."],
    unknown=["how far it sinks when pressed"],
    **SOFT,
)
for k, n, q, w, d in (
    ("nav_wide", "Navigation key, up or down", SECT["up"], 21.36, 10.04),
    ("nav_tall", "Navigation key, left or right", SECT["left"], 10.04, 21.36),
):
    x0, x1, y0, y1 = min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    q0 = [[f2(x - mx), f2(y - my)] for x, y in q]
    P.part(
        k,
        n,
        "button",
        dict(w=c(w, "foot"), d=c(d, "foot"), h=KZ),
        dims=dict(
            opening_xy=q0,
            opening_box_w=c(f2(x1 - x0), "outer line"),
            opening_box_d=c(f2(y1 - y0), "outer line"),
            gap=c(1.15, "opening to the foot of the key"),
            top_inset=c(1.1, "foot to the flat top"),
        ),
        profile=dict(
            kind="solids",
            what="four-sided piece of a ring with round corners; the outline is moved inward step by step",
            base="face plate",
            c="drw",
            src="CAD+HERO",
            tol=0.3,
            solids=[
                dict(xy=lap(q0, 1.15 + e), h=f2(z + 1.6), at=[0, 0, -1.6])
                for e, z in ((0, 0.1), (0.12, 0.5), (0.25, 0.85), (0.38, 1.2), (0.5, 1.5), (0.65, 1.7), (0.8, 1.85), (1.0, 2.0))
            ],
        ),
        look=dict(type="button", style="rect lit_full", light="#ff4a6e", cap_color="#cdd6db"),
        light=RED,
        motion=dict(kind="press", axis="z", travel_mm=est(1.0, "soft key on a rubber mat", 0.6)),
        detail=[
            "Outline from the maker's curves: opening_xy, counted from the middle of its box.",
            "Its flat ends lie at 45 degrees; the inner side is hollow, round the middle key.",
        ],
        refs=[("CAD", "four outlines"), ("NAV", "close up, lit and off"), ("C7", "two keys"), ("HERO", "all lit")],
        build=["Pull up the outline, 1.15 mm smaller than the opening.", "Lean and round the upper edge."],
        unknown=["how far it sinks when pressed"],
        **SOFT,
    )
XO = [[-10, 2.2], [-9.55, 15.9], [-9.3, 16.7], [-8.83, 17.0], [8.83, 17.0], [9.3, 16.7], [9.55, 15.9], [10, 2.2]]
YO = [
    [-4.5, 2.2],
    [-4.3, 3.6],
    [-4.1, 5.2],
    [-3.7, 7.8],
    [-3.35, 10.2],
    [-3.05, 13.2],
    [-2.82, 16.0],
    [-2.55, 16.7],
    [-2.13, 17.0],
]
YO += [[-y, z] for y, z in reversed(YO)]
sh = lambda q, e: [[f2(x - math.copysign(e, x)), f2(z - (e if z > 10 else 0))] for x, z in q]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=c(20.0, "long side at the foot"),
            d=c(9.0, "short side at the foot"),
            h=ph(17.0, "HERO+REAR", "top above the plate", 0.4),
            color="#151517",
            finish="gloss",
            shape="fin",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(
        underside_above_plate=ph(2.2, "HERO", "lower edge", 0.4),
        body_h=ph(14.8, "HERO", "lower edge to top", 0.3),
        top_w=c(17.65, "flat top"),
        top_d=c(4.26, "flat top"),
        shoulder_w=c(19.05, "below the edge"),
        shoulder_d=c(5.64, "below the edge"),
        line_w=c(1.0, "white groove over the top and down both ends", 0.15),
        line_deep=ph(0.5, "FADER+C8", "groove", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="body shared by the front outline and the hollow side outline; white groove in the middle",
        side_outline=YO,
        front_outline=XO,
        base="face plate; the cap starts 2.2 above it",
        c="photo",
        src="HERO+CAD",
        tol=0.4,
        solids=[
            dict(pts=XO, d=9.2, within=[dict(side=YO, w=22)]),
            dict(box=[24, 1.0, 20], at=[0, 0, 0], cut=True),
            dict(pts=sh(XO, 0.45), d=1.0, colour="#f2f2f0"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="black plastic",
    colour="#151517",
    finish="high gloss: it mirrors the keys",
    motion=dict(kind="slide", axis="along the slot", travel_mm=tp(60, "BONEDO", "channel fader; crossfader 45")),
    detail=[
        "Slim fin with hollow flanks, the same piece on all three faders.",
        "White groove over the top and down both short ends.",
        "Pulled off by hand to lay an overlay on the plate.",
    ],
    mount="pushed onto the lever of the fader",
    refs=[
        ("CAD", "plan with all edges"),
        ("FADER", "close up"),
        ("C8", "close up, end and flank"),
        ("HERO", "three caps"),
        ("REAR", "height from behind"),
    ],
    build=["Share the two outlines.", "Cut the groove and fill it white.", "Edges 0.2 mm, high gloss."],
    unknown=["maker part number"],
)
P.part(
    "fader_lever",
    "Lever of the fader",
    "lever",
    dict(
        w=est(1.2, "usual lever of a 60 mm fader", 0.4),
        d=est(4.0, "usual lever of a 60 mm fader", 1.0),
        h=est(6.0, "ends inside the cap", 2.0),
    ),
    dims=dict(seen_below_cap=ph(2.2, "HERO", "gap between plate and cap", 0.4)),
    profile=dict(kind="solids", base="face plate", c="est", src="FADER", tol=1, solids=[dict(box=[1.2, 4.0, 11], at=[0, 0, -5])]),
    look=dict(type="lever"),
    material="steel or black plastic",
    colour="#2a2a2c",
    finish="satin",
    refs=[("FADER", "dark gap below the cap"), ("C8", "the same")],
    build=["Flat bar."],
    unknown=["true size: the cap hides it"],
)

# ---- 5. rear ---------------------------------------------------------------------------------------------------------------
pin = lambda a, r=3.75: dict(
    cyl=[1.5, 0.4], at=[f2(r * math.sin(math.radians(a))), f2(r * math.cos(math.radians(a))), -5.2], colour="#000000"
)
P.part(
    "din",
    "MIDI socket, 5-pin DIN",
    "socket",
    dict(dia=rd(16.0, "bright ring"), protrude=ph(0.6, "REAR+RCORN", "ring stands a little out of the panel", 0.4)),
    dims=dict(
        ring_inner_dia=rd(13.6, "black insert"),
        pin_circle_dia=est(7.5, "standard 5-pin DIN socket, 45 degrees apart", 0.3),
        pins=5,
    ),
    profile=dict(
        kind="solids",
        base="socket panel",
        c="drw",
        src="REARD+REAR",
        tol=0.4,
        solids=[
            dict(rz=[[6.8, 0.6], [7.7, 0.6], [8.0, 0.3], [8.0, -0.5], [6.8, -0.5], [6.8, 0.6]], colour="#c9c8bd", metal=True),
            dict(cyl=[13.7, 6.0], at=[0, 0, -5.8]),
            dict(cyl=[12.2, 6.0], at=[0, 0, -5.0], cut=True),
            dict(box=[3.2, 1.6, 4.8], at=[0, -5.6, -5.0], colour="#101011"),
        ]
        + [pin(a) for a in (-90, -45, 0, 45, 90)],
    ),
    look=dict(type="socket", style="din"),
    material="nickel-plated ring, black plastic insert",
    colour="#141415",
    finish="satin ring",
    detail=["Bright ring round a black insert; the key notch is at the upper side."],
    standard="din-5-180-receptacle",
    refs=[
        ("REARD", "circles and place"),
        ("REAR", "both sockets straight on"),
        ("REARM", "maker photo"),
        ("RCORN", "at an angle"),
    ],
    build=["Shared 5-pin DIN socket with a metal ring."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rd(12.4, "metal frame"),
        hgt=rd(11.0, "metal frame"),
        protrude=ph(0.4, "REAR+RCORN", "frame stands a little out of the panel", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="socket panel",
        c="drw",
        src="REARD",
        tol=0.4,
        solids=[
            dict(box=[12.4, 11.0, 6], at=[0, 0, -5.6], colour="#c9cac7", metal=True),
            dict(box=[8.6, 7.9, 6], r=1.3, at=[0, 0, -4.6], cut=True),
            dict(box=[8.6, 7.9, 0.3], at=[0, 0, -4.8], colour="#0b0b0c"),
            dict(box=[5.6, 3.2, 3.8], at=[0, 0, -4.5], colour="#f0f0ee"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="tinned steel shell, white tongue",
    colour="#c9cac7",
    finish="bright shell",
    standard="usb-b-receptacle",
    refs=[("REARD", "frame and place"), ("REAR", "straight on"), ("RCORN", "at an angle"), ("REARM", "maker photo")],
    build=["Shared USB type B socket, bevelled corners up, white tongue."],
    unknown=["depth"],
)
P.part(
    "socket_screw",
    "Black screw of the socket panel",
    "screw",
    dict(dia=rd(3.4, "four beside the MIDI sockets, one beside USB"), h=est(0.8, "low head", 0.4)),
    dims=dict(recess="cross"),
    profile=dict(
        kind="solids",
        base="socket panel",
        c="drw",
        src="REARD",
        tol=0.3,
        solids=[dict(cyl=[3.4, 0.8], bevel=0.35)] + cross(0.3, 2.0, 0.6),
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#19191a",
    finish="black, satin",
    refs=[("REARD", "five circles"), ("REAR", "five heads"), ("REARM", "maker photo")],
    build=["Low head with a cross recess."],
    unknown=["thread and length"],
)

# ---- 6. places -------------------------------------------------------------------------------------------------------------
P.place("case_lower", "body", CX, CY, FOOT)
P.place("case_top", "frame_top", CX, CY, f2(H0 + SEAM), parent="body")
P.place("face_plate", "cover", CX, CY, f2(H0 - 1.2), parent="frame_top")
P.place("black_frame", "frame_black", CX, CY, f2(H0 - 3.1), parent="cover")
ZU = f2(float(FOOT))
b1 = lambda v, how="read on the underside laid flat": ph(v, "BOT", how, 1.0)
P.place(
    "bottom_plate",
    "bottom",
    b1(133.5, "middle of the body"),
    b1(139.6),
    f2(ZU + 1.0),
    face="bottom",
    parent="body",
    note="its outer side is level with the lower edge of the frame",
)
for i, (x, y) in enumerate(((31.7, 45.0), (234.0, 45.0), (31.7, 234.0), (234.0, 234.0))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        ph(x, "BOT", "centre, corrected for the thickness of the disc", 1.5),
        ph(y, "BOT", "centre, corrected for the thickness of the disc", 1.5),
        0,
        parent="bottom",
    )
for i, (x, y) in enumerate(
    (
        (14.8, 17),
        (58, 17),
        (208.7, 17),
        (252.8, 17),
        (14.2, 84),
        (252.5, 84.3),
        (133.2, 154),
        (13.5, 210),
        (252.8, 210.5),
        (13.2, 262.7),
        (56.5, 262.7),
        (208.7, 263.2),
        (252.8, 263.2),
        (133, 267.8),
    )
):
    P.place("bottom_screw", f"bottom_screw_{i + 1}", b1(x), b1(y), ZU, face="bottom", parent="bottom")
for i, (x, y) in enumerate(((146.2, 8.2), (191.7, 8.0))):
    P.place("rear_edge_screw", f"rear_edge_screw_{i + 1}", b1(x), b1(y), ZU, face="bottom", parent="bottom")
for i, (x, y) in enumerate(((35.5, 16.7), (230.3, 16.2), (33.5, 262), (230.5, 262.5))):
    P.place("leg_nut", f"leg_nut_{i + 1}", b1(x), b1(y), ZU, face="bottom", parent="bottom")
    P.place(
        "extension_leg",
        f"leg_{i + 1}",
        b1(x),
        b1(y),
        f2(ZU - 44.5),
        parent=f"leg_nut_{i + 1}",
        shown=False,
        note="loose in the box; with the legs on, the desk is 42.4 mm lower than z 0",
    )
P.place("label_rules", "label_rules", b1(89), b1(13.8), ZU, face="bottom", parent="bottom")
P.place("label_origin", "label_origin", b1(129), b1(7), ZU, face="bottom", parent="bottom")
P.place("label_serial", "label_serial", b1(170), b1(8), ZU, face="bottom", parent="bottom")
KEY = {}
for j, y in enumerate(EY):
    for x, n in zip(EX, ("left", "right")):
        e = f"encoder_{n}_{j + 1}"
        P.put(
            "encoder_knob",
            e,
            (c(x, "centre of all circles"), c(y, "centre of all circles")),
            "encoders",
            f"Encoder {j + 1}, {n} side, turn and push",
            manual_ref="p.11",
        )
        P.place("led_disc", f"disc_{n}_{j + 1}", c(x, "centre"), c(y, "centre"), f2(H0 - 2.02), parent="cover")
        for k, (u, v, a) in enumerate(SL):
            P.place(
                "led_blue" if k == 7 else "led_red",
                f"lamp_{n}_{j + 1}_{k + 1}",
                c11(x + u, "every 25.7 degrees"),
                c11(y + v, "every 25.7 degrees"),
                f2(H0 - 1.9),
                rot=round(a, 2),
                parent=f"disc_{n}_{j + 1}",
                face="top",
            )
for x, n in ((63.5, "left"), (203.5, "right")):
    P.put("pot_knob", f"pot_{n}", (c(x, "centre"), c(34.0, "centre")), "pots", f"Pot, {n} side", angle_deg=0, manual_ref="p.19")
P.put(
    "big_knob",
    "big_encoder",
    (c(108.5, "centre"), c(37.0, "centre")),
    "browse",
    "Large encoder, turn and push",
    manual_ref="p.11",
)
P.put("nav_centre", "nav_centre", (c(158.5, "centre"), c(37.0, "centre")), "browse", "Navigation, middle", manual_ref="p.9")
for n, part in (("up", "nav_wide"), ("down", "nav_wide"), ("left", "nav_tall"), ("right", "nav_tall")):
    q = SECT[n]
    x, y = (min(p[0] for p in q) + max(p[0] for p in q)) / 2, (min(p[1] for p in q) + max(p[1] for p in q)) / 2
    P.put(
        part,
        f"nav_{n}",
        (c(f2(x), "middle of its box"), c(f2(y), "middle of its box")),
        "browse",
        f"Navigation, {n}",
        rot_deg=180 if n in ("down", "right") else 0,
        manual_ref="p.9",
    )
for j, y in enumerate(PY):
    for i, x in enumerate(PX):
        P.put("pad", f"pad_{j * 4 + i + 1}", (c(x, "centre"), c(y, "centre")), "pads", f"Pad {j * 4 + i + 1}", manual_ref="p.18")
GRID = (
    ("#e58cf0", "#35dbe8"),
    ("#e58cf0", "#35dbe8"),
    ("#f0f04a", "#f0f04a"),
    ("#3fe84f", "#3fe84f"),
)  # colours of the maker's own photos, read off HERO and TOPB
for j, y in enumerate(KY):
    for i, x in enumerate(KX):
        P.put(
            "key",
            f"key_{j + 1}_{i + 1}",
            (c(f2(x), "centre"), c(f2(y), "centre")),
            "grid",
            f"Key, row {j + 1}, column {i + 1}",
            manual_ref="p.9",
            light=GRID[j][i > 3],
            photo_color=GRID[j][i > 3],
        )
for x, n in zip(EX, ("left", "right")):
    for y, k, w in ((130.5, 1, "upper"), (146.5, 2, "second"), (254.0, 3, "front")):
        P.put(
            "side_key",
            f"side_key_{n}_{k}",
            (c(x, "centre"), c(y, "centre")),
            "channels",
            f"Side key, {w}, {n} side",
            manual_ref="p.9",
            light="#2f7bf2" if n == "left" else "#f4f6f8",
            photo_color="#2f7bf2" if n == "left" else "#f4f6f8",
        )
    P.put(
        "fader_cap",
        f"fader_{n}",
        (c(x, "middle of the slot"), c(200.0, "cap as drawn, middle of the travel")),
        "channels",
        f"Channel fader, {n} side",
        slot=dict(x=x, y0=c(164.75, "slot"), y1=c(235.25, "slot"), w=c(5.0, "slot"), corner_r=1.75),
        manual_ref="p.19",
    )
    P.place("fader_lever", f"lever_{n}", c(x, "middle of the slot"), c(200.0, "below its cap"), H, parent=f"fader_{n}")
P.put(
    "fader_cap",
    "crossfader",
    (c(133.5, "middle of the slot"), c(254.0, "middle of the slot")),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(w=9.0, d=20.0, h=17.0, color="#151517", finish="gloss", shape="fin", line=True, line_color="#f2f2f0"),
    slot=dict(y=254.0, x0=c(103.25, "slot"), x1=c(163.75, "slot"), w=c(5.0, "slot"), corner_r=1.75),
    motion=dict(kind="slide", axis="x", travel_mm=45),
    manual_ref="p.19",
)
P.place("fader_lever", "lever_cross", c(133.5, "middle of the slot"), c(254.0, "below its cap"), H, rot=90, parent="crossfader")
zr = lambda h: f2(H0 + h)
BACK = 2.0
P.place(
    "socket_panel",
    "socket_panel",
    rd(170.5, "x 135 to 206"),
    f2(BACK + 1.0),
    zr(-12.7 - 13.3),
    face="rear",
    parent="body",
    note="front of the sheet is 2 mm behind the rear wall",
)
rp = lambda v, how: ph(v, "REAR+REARD", how, 0.5)
for id, part, x, h, n, lab in (
    ("rear.midi_in", "din", 192.5, -23.3, "MIDI in", "MIDI IN"),
    ("rear.midi_out", "din", 168.5, -23.3, "MIDI out", "MIDI OUT"),
    ("rear.usb", "usb_b", 147.5, -27.8, "USB, computer and power", None),
):
    P.put(
        part,
        id,
        (rp(x, "place across from the manual, proved on the photo"), rp(zr(h), "height from the photo")),
        "rear",
        n,
        face="rear",
        face_y=BACK,
        **({"label": lab} if lab else {}),
        manual_ref="p.8",
    )
for i, (x, h) in enumerate(((200.0, -30.7), (185.0, -30.7), (176.0, -30.7), (161.0, -30.7), (137.75, -27.9))):
    P.place(
        "socket_screw",
        f"socket_screw_{i + 1}",
        rp(x, "manual and photo"),
        BACK,
        rp(zr(h), "photo"),
        face="rear",
        parent="socket_panel",
    )

# ---- 7. printing -----------------------------------------------------------------------------------------------------------
INK = "#1a1a1b"
P.print(
    "printed_fill",
    [9.75, 7.55, 257.25, 15.4],
    "HERO+TOPB",
    color="#161617",
    conf="photo",
    tol_mm=0.3,
    note="black band along the rear edge; the two names overlap its lower edge by up to 2 mm",
)
P.brand([11.8, 9.6, 62.2, 17.4], "TOPB", "model name, silver letters with a black outline")
P.brand([203.6, 9.6, 252.8, 17.8], "TOPB", "maker name with an orange wedge")
for x in (63.5, 203.5):
    P.print(
        "printed_arc",
        [x - 11.9, 34 - 11.9, x + 11.9, 34 + 11.9],
        "HERO+TOPB",
        centre=[x, 34.0],
        r_outer=11.87,
        arcs=[dict(a0=-150, a1=150, w0=0.6, w1=0.6)],
        color=INK,
        conf="photo",
        tol_mm=0.2,
        note="ring round the pot, open at the front",
    )
    P.print(
        "printed_ticks",
        [x - 14.6, 34 - 14.6, x + 14.6, 34 + 14.6],
        "HERO+TOPB",
        centre=[x, 34.0],
        r0=11.8,
        r1=14.5,
        marks=[[a, 0.6 if a in (0, 45, -45, 90, -90, 150, -150) else 0.18] for a in range(-150, 151, 15)],
        color=INK,
        conf="photo",
        tol_mm=0.3,
        note="21 marks, one every 15 degrees; thick at 0, 45 and 90 degrees and at both ends",
    )
for x in EX:
    for s in (-1, 1):
        a, b, t_ = f2(x + s * 6.45), f2(x + s * 13.2), f2(x + s * 12.1)
        lo, hi = min(a, b), max(a, b)
        P.print(
            "printed_path",
            [f2(lo - 0.3), 169.8, f2(hi + 0.3), 230.4],
            "HERO",
            points=[
                [b, 170.05],
                [f2(a + s * 0.8), 170.05],
                [f2(a + s * 0.2), 170.3],
                [a, 170.85],
                [a, 229.35],
                [f2(a + s * 0.2), 229.9],
                [f2(a + s * 0.8), 230.15],
                [b, 230.15],
            ],
            line_mm=0.55,
            color=INK,
            conf="photo",
            tol_mm=0.2,
            note="bracket beside the slot",
        )
        P.print(
            "printed_lines",
            [min(a, t_), 173.7, max(a, t_), 226.5],
            "HERO",
            points=[[a, f2(170.1 + 3.75 * k), t_, f2(170.1 + 3.75 * k)] for k in range(1, 16) if k != 8],
            line_mm=0.18,
            color=INK,
            conf="photo",
            tol_mm=0.2,
            note="fine marks every 3.75 mm",
        )
        P.print(
            "printed_lines",
            [min(a, f2(x + s * 12.8)), 199.7, max(a, f2(x + s * 12.8)), 200.5],
            "HERO",
            points=[[a, 200.1, f2(x + s * 12.8), 200.1]],
            line_mm=0.8,
            color=INK,
            conf="photo",
            tol_mm=0.2,
            note="thick mark in the middle",
        )
P.print(
    "printed_path",
    [50.0, 151.2, 217.0, 158.3],
    "HERO",
    points=[[50.2, 158.2], [50.2, 152.0], [50.9, 151.35], [216.1, 151.35], [216.8, 152.0], [216.8, 158.2]],
    line_mm=0.35,
    color=INK,
    conf="photo",
    tol_mm=0.2,
    note="bracket over the 32 keys",
)
P.print(
    "printed_lines",
    [133.3, 151.35, 133.7, 154.8],
    "HERO",
    points=[[133.5, 151.35, 133.5, 154.8]],
    line_mm=0.35,
    color=INK,
    conf="photo",
    tol_mm=0.2,
    note="short mark in the middle",
)
P.print(
    "printed_path",
    [50.0, 233.5, 217.0, 240.6],
    "HERO",
    points=[[50.2, 233.6], [50.2, 239.75], [50.9, 240.4], [216.1, 240.4], [216.8, 239.75], [216.8, 233.6]],
    line_mm=0.35,
    color=INK,
    conf="photo",
    tol_mm=0.2,
    note="bracket below the 32 keys",
)
P.print(
    "printed_lines",
    [133.3, 236.9, 133.7, 240.4],
    "TOPB",
    points=[[133.5, 236.9, 133.5, 240.4]],
    line_mm=0.35,
    color=INK,
    conf="photo",
    tol_mm=0.4,
    note="short mark in the middle",
)
for tx, x, w in (("MIDI IN", 192.5, 12.2), ("MIDI OUT", 168.5, 16.3)):
    P.print(
        "printed_text",
        [f2(x - w / 2), 6.0, f2(x + w / 2), 8.0],
        "REARD+REAR",
        face="rear",
        text=tx,
        size_mm=2.0,
        text_size=2.79,
        color=INK,
        font="wide extended sans, bold capitals",
        conf="photo",
        tol_mm=0.4,
    )
P.brand([210.3, 3.4, 230.5, 15.0], "REAR", "framed partner mark (engineering partner)", face="rear")
P.brand([57.0, 3.4, 129.8, 15.2], "REAR", "large maker name, black with an orange wedge", face="rear")
P.brand([8.0, 6.7, 55.5, 9.9], "REAR", "web address of the maker, grey and orange, letters about 2.5 mm high", face="rear")

# ---- 8. proof and words ----------------------------------------------------------------------------------------------------
for k, n in (("hero", "HERO"), ("top", "TOPLE"), ("rear", "REAR")):
    if os.path.exists(f"{RAW}/work/cam-{k}.json"):
        P.camera_file(
            n,
            f"work/cam-{k}.json",
            note="solved from the edges of the openings"
            + (
                " and wall lines; the photo is 3.8 % too tall and was evened to 1280 x 740 first"
                if k == "rear"
                else " and wall lines" if k == "hero" else ""
            ),
        )
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TOPB", "work/flat.json", note="bare plate, 2.3 px per mm")
P.gaps = [
    "Inside: no picture of the opened unit, its boards or fader types was found; wall and sheet thickness are estimates.",
    "Foot thickness (2.1 mm) follows from the published height of 44.5 mm; bonedo gives 45 mm, so every height above the desk can be 0.5 mm higher. Heights against the face plate do not depend on it.",
    "Left end: no straight picture; it is seen at a low angle on the djWORX photo and matches the right end.",
    "Socket panel: the photo shows its upper edge 1 mm lower and the sockets 0.6 mm higher than the drawing in the manual; the packet follows the photo. The depth of its recess is 1 to 3 mm.",
    "Underside: read off one angled photo, good to 1 mm; whether the crossing fields are pressed in or out can not be told.",
    "Colours of lit keys are free (RGB); the packet gives those of the maker photos (rows pink and cyan, yellow, green; sides blue and white).",
    "The shared builder cuts only round and rectangular openings: the four navigation openings are given as an outline (opening_xy) and need to be cut from it.",
    "Used units: `fetch.py used` found none, a search on Yahoo Auctions Japan gave no listing of this model. Pages at zZounds, Thomann, Juno, B&H, Equipboard, Gearspace, DJ Mag and the Mixxx wiki turned the tool away and were left alone. No review at Sound on Sound or Create Digital Music was found.",
    "The boxes round the four curved navigation keys overlap, the keys do not: see their outlines.",
    "Black frame behind the plate and the levers of the faders: only their edges can be seen, so their sizes are estimates.",
    "Loose overlay sheets with all words (Traktor LE, Ableton Live) are not measured as pieces; the maker offers a template for them.",
]
P.brief = dict(
    summary="Square light grey 2-channel pad controller: a brushed silver plate 2 mm deep inside a plastic rim with three grooves round the sides, 32 small and 8 large milky keys that glow, six black encoders in black discs with lamps, one large black encoder and three gloss black fader caps.",
    start_from="No sibling is measured. Keys and pads: any milky lit key with a stepped inset outline. The encoder and pot knobs share one shape.",
    new_shapes=[
        "Stepped side walls with three grooves and cheeks that stand back 2.5 mm at both ends.",
        "Four navigation keys cut from a ring.",
        "Black disc with 14 round-ended lamp slots.",
        "Slim gloss fader cap with hollow flanks.",
        "Tapered extension leg with a brass stud (loose).",
    ],
)
P.play = [
    "ENCODERS: turn without end stops (about 30 steps a turn) and push; the ring shows the value with red lamps, the blue lamp shows the push state.",
    "LARGE ENCODER: turns and pushes, no lamps.",
    "POTS: turn 300 degrees with a click in the middle.",
    "PADS: glow red, feel velocity and pressure.",
    "KEYS: 32 small and 6 side keys glow in any RGB colour, the five navigation keys only red.",
    "FADERS: slide 60 mm with a click in the middle; the crossfader slides 45 mm without one.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
