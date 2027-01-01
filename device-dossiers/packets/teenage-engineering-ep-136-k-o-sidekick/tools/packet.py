"""EP-136 K.O. Sidekick (Teenage Engineering, 2026) packet.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
Numbers: T(...) L(...) R(...) V(...) = read on the maker's straight pictures of the top, left side, rear edge, front edge; B = photo from below;
U = photo with the battery cover off. FRONT EDGE = the 88 mm edge with FX, SELECT and the headphone socket: the unit stands upright (portrait).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "teenage-engineering-ep-136-k-o-sidekick"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------
pic = lambda key, name, title, tol=None: P.source(key, name, title=title, tag="photo", tol=tol)
pic(
    "TOP",
    "photo/teenage_54aed2a0de3f1528597f1456cb281eef76fbbc63e6a15f08f48fee5e06f2bb91.webp",
    "Maker picture from straight above, 10.806 px per mm",
    0.1,
)
pic(
    "LEFT",
    "photo/teenage_8b78138626972443e6d6232dabad4f2c44ad0bfffc2d37bf4fadf522a2eb47cf.webp",
    "Maker picture, left side straight on, 10.8 px per mm",
    0.1,
)
pic(
    "REAR",
    "photo/teenage_38f0992e7dd00ad534807ac59b1b9337d353b56a895e5f3291e0b6eb213f4474.webp",
    "Maker picture, rear edge straight on, 14.825 px per mm",
    0.07,
)
pic(
    "FRONT",
    "photo/teenage_bf54d40262146d2f6528ca05aedc28b7d6ffdcf4eac244bd1876b0ec470a7385.webp",
    "Maker picture, front edge straight on, 14.825 px per mm",
    0.07,
)
pic(
    "HERO",
    "photo/teenage_69fb20b58697de2093f7eab5_5120.webp",
    "Maker picture, 5120 x 8839 px: whole unit from an angle, right side and front edge, hard light",
    0.2,
)
pic("UNDER", "photo/imageflux_IMG_1796694328404.jpg", "Used unit, underside straight on", 0.5)
pic("USEDTOP", "photo/imageflux_IMG_1796694133694.jpg", "Used unit from above", 0.5)
pic("BAT", "photo/media-platform_EP_BAT.jpg", "Press photo: brand cover off, two AAA cells, clips, studs, system button", 0.5)
pic(
    "FR",
    "photo/media-platform_EP_1362.jpg",
    "Press photo from the front right: right side with its peg holes, headphone socket, mod stick, force pad",
)
pic("OFF", "photo/media-platform_IMG_7905.jpg", "Press photo from above, unit switched off")
pic("CLOSE", "photo/media-platform_EP_1363.jpg", "Press photo, close-up of the controls")
pic("LCD1", "photo/media-platform_EP136_effect.jpg", "Press photo, display with an effect page")
pic("LCD2", "photo/media-platform_EP1360_EQ.jpg", "Press photo, display with the equaliser page")
pic("LCD3", "photo/media-platform_TEMPO_mt.jpg", "Press photo, display with a tempo page")
pic("DUO", "photo/gearnews_teenage-engineering-ep-136-ko-sidekick-setup.jpg", "Unit between two EP-133, from an angle, 2026")
pic("GN2", "photo/gearnews_ep-136-setup-2.jpg", "Review photo, unit in use")
pic("GN3", "photo/gearnews_ep-136-setup-3.jpg", "Review photo, unit in use")
pic("ENS", "photo/energyson_ep-136-ko-sidekick_c5a589.jpg", "Shop copy of the angled maker picture")
P.source(
    "DRAW",
    "drawing/teenage_69eb12e1244f095313a345af_opt.svg",
    title="Maker's vector drawing of the whole top in the online guide: places, printed words as outlines",
    tag="drw",
    tol=0.3,
)
P.source(
    "PAGE",
    url="https://teenage.engineering/products/ep-136",
    title="Maker's product page: size 240 x 88 x 16 mm, weight, functions",
    kind="page",
)
P.source(
    "STORE",
    url="https://teenage.engineering/store/ep-136",
    title="Maker's shop page: size, what is in the box, straight pictures",
    kind="page",
)
P.source(
    "GUIDE",
    url="https://teenage.engineering/guides/ep-136",
    title="Maker's guide: names of controls and sockets, batteries, system button",
    kind="page",
)
P.source("PRESS", "manual/69fc44ea5b1c121ccd623258_original.pdf", page=1, title="Maker's press release, 7 May 2026")
P.source(
    "USED",
    url="https://netmall.hardoff.co.jp/product/6781086/",
    title="Used unit for sale, five photos with the underside",
    kind="page",
)
P.source(
    "GIZ",
    url="https://www.gizmodo.jp/2026/05/teenage_ep_136.html",
    title="Press test with real photos, battery cover off",
    kind="page",
)
P.source(
    "REVIEW",
    url="https://www.gearnews.com/review-teenage-engineering-ep-136-k-o-sidekick/",
    title="Review with photos",
    kind="page",
)

mk = lambda src, t: lambda v, how=None, tol=t: photo(v, src, how, tol)
T, L, R, V, B, U, A = (
    mk("TOP", 0.1),
    mk("LEFT", 0.1),
    mk("REAR", 0.07),
    mk("FRONT", 0.07),
    mk("UNDER", 0.5),
    mk("BAT", 0.5),
    mk("HERO", 0.25),
)

SHELL, COVER, WHITE, ORANGE, GREY, KEYGREY, BLACK, INK = (
    "#a09e9f",
    "#dbd6d6",
    "#e7e3e4",
    "#ed470d",
    "#5e5e60",
    "#a39d9e",
    "#131313",
    "#0b0809",
)
ABS = "injection moulded plastic (ABS or PC/ABS, est; the maker does not name it)"

# ---- 2. body ---------------------------------------------------------------------------------------------------------
W, D = pub(88, "PAGE", "gives the scale of the four straight pictures"), pub(240, "PAGE", "240.26 read at the scale of the width")
FOOT = R(1.15, "feet stand out of the bottom shell")
H = R(13.89, "top face of the controls above the desk, with the feet")
Wf, Df, Hf, Z0 = 88.0, 240.0, float(H), float(FOOT)
SEAM, CT = 4.37, 3.18  # seam of the two shells above the desk; cover and socket blocks stand 3.18 above the top face
P.identity = dict(
    brand="Teenage Engineering",
    model="EP-136 K.O. Sidekick",
    maker="Teenage Engineering AB, Sweden (print on the underside: made in Spain)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2026, "PRESS", "announced 7 May 2026"),
    status="current",
    colours=["light grey, white, orange, dark grey"],
    type_no="TE032AS101 (print on the underside)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T(1.0, "outline from above", 0.2),
    published=dict(
        width_mm=pub(88, "PAGE", "maker lists 240 x 88 x 16; the unit is used upright, so 88 is the width"),
        depth_mm=pub(240, "PAGE"),
        height_mm=pub(16, "PAGE", "case without feet and controls"),
        weight_kg=pub(0.3, "PAGE"),
    ),
    measured=dict(
        height_cover_without_feet_mm=R(15.92, "underside to the top of the brand cover and the socket blocks"),
        height_cover_above_desk_mm=R(17.07),
        height_to_knob_tops_mm=R(26.22),
        height_to_mod_stick_mm=V(22.9),
        seam_above_desk_mm=R(SEAM),
        width_at_seam_mm=R(88.0),
        width_at_top_face_mm=R(87.75, "side walls lean in a little"),
        width_at_underside_mm=R(87.8),
    ),
    feet=dict(
        count=4,
        diameter_mm=6.6,
        centres=[[8, 8], [80, 8], [8, 232], [80, 232]],
        note="round pads on a square rubber base that is let into the bottom shell",
    ),
    engine=dict(body_color=SHELL, face_color=SHELL, top_color="#a2a0a1", legend_color=INK, top_roughness=0.6, top_metalness=0.0),
    front_edge="the 88 mm edge with the FX and SELECT keys and the 3.5 mm headphone socket; the edge with OUTPUT, AUX, INPUT, USB and the power switch is the rear",
    grid=dict(
        pitch_mm=T(8.0, "knobs, keys, openings, peg holes, cover, sockets and underside all lie on it", 0.05),
        columns=11,
        rows=30,
        height_steps_mm=[3.2, 9.6, 3.2],
        note="same pitch as building bricks; the peg holes in both sides take such pegs (their use is our reading, not the maker's words)",
    ),
)
P.materials = [
    dict(part="top shell", material=ABS, finish="very fine even grain, matt", color=SHELL, src="TOP"),
    dict(
        part="bottom shell",
        material=ABS,
        finish="fine matt grain with mirror-smooth fields on the underside",
        color="#2f2f2f",
        src="LEFT",
    ),
    dict(part="brand cover", material=ABS, finish="very fine even grain, matt, warm white-grey", color=COVER, src="TOP"),
    dict(part="socket blocks", material=ABS, finish="very fine grain", color=ORANGE, src="TOP"),
    dict(part="knob tops", material=ABS, finish="smooth, satin to glossy", color=ORANGE, src="TOP"),
]
P.specs = dict(
    power="2 AAA cells or USB-C",
    weight_kg=pub(0.3, "PAGE"),
    display="custom colour LCD (maker)",
    channels=2,
    usb_audio="8 in, 4 out (maker)",
)
P.io = [
    dict(panel="rear", what="3.5 mm stereo main output", count=1),
    dict(panel="rear", what="3.5 mm aux input", count=1),
    dict(panel="rear", what="3.5 mm stereo input, channel 1 and 2", count=2),
    dict(panel="rear", what="USB-C", count=1),
    dict(panel="front", what="3.5 mm cue / headphone output", count=1),
]
P.check("height of the case without feet (cover)", 15.92, 16, "PAGE", 1.0)
P.check("depth at the scale of the width", 240.26, 240, "PAGE", 1.0)
P.check("width in the rear picture at the scale of the front picture", 88.0, 88, "PAGE", 1.0)


# ---- helpers ---------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=6):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    "rounded rectangle, clockwise seen from above (y toward the player)"
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    x, y = w / 2 - r, d / 2 - r
    return (
        arc(cx + x, cy - y, r, -90, 0, n)
        + arc(cx + x, cy + y, r, 0, 90, n)
        + arc(cx - x, cy + y, r, 90, 180, n)
        + arc(cx - x, cy - y, r, 180, 270, n)
    )


def clip(poly, x0, y0, x1, y1):
    "the part of a convex outline inside a rectangle"
    for ax, lim, keep in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for a, b in zip(poly, poly[1:] + poly[:1]):
            ia, ib = keep * (a[ax] - lim) >= 0, keep * (b[ax] - lim) >= 0
            if ia:
                out.append(a)
            if ia != ib:
                t = (lim - a[ax]) / (b[ax] - a[ax])
                out.append([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
        poly = out
        if not poly:
            break
    return poly


r3 = lambda *v: [round(float(q), 3) for q in v]
sol = lambda base, src, solids, tol=0.1, c="photo": dict(kind="solids", base=base, c=c, src=src, tol=tol, solids=solids)
at = lambda x, y, z=0.0: r3(x - Wf / 2, y - Df / 2, z)  # a place on the plan -> the axes of a body piece
WALL, TW = 1.6, 1.6  # side walls and top wall (est)
PEG_Y, PEG_Z = (16.03, 23.98, 47.95, 216.05, 224.04), 9.17
ZT = Hf - SEAM  # 9.52: height of the top shell

# ---- 3. pieces: case -------------------------------------------------------------------------------------------------
side_holes = []
for y in PEG_Y:
    for s in (-1, 1):
        side_holes += [
            dict(cyl=[4.95, 6], at=r3(s * 40, y - 120, PEG_Z - SEAM), axis=[s, 0, 0], cut=True),
            dict(cyl=[6.31, 3], at=r3(s * (44 - 0.8), y - 120, PEG_Z - SEAM), axis=[s, 0, 0], cut=True),
        ]
CUE_X, CUE_Z = 72.04, 8.63
P.part(
    "top_shell",
    "Top shell: walls of the case",
    "chassis",
    dict(w=W, d=D, h=R(9.52, "seam at 4.37 to the top face at 13.89")),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=T(1.0, tol=0.2),
        draft_each_side=R(0.12, "88.0 at the seam, 87.75 at the top"),
        top_edge_r=est(0.3, "a thin bright line on the edge in the straight pictures", 0.15),
        wall=est(WALL, "usual wall of such a case; no picture of the inside", 0.5),
        peg_hole_dia=L(4.95),
        peg_recess_dia=L(6.31),
        peg_recess_depth=est(0.8, "the step in the hole is seen, its depth is not; usual for a brick of this pitch", 0.3),
        cue_recess_dia=V(6.2, "6.07 to 6.28"),
        cue_hole_dia=V(3.69),
        notch_w=R(64.0, "rear left corner cut out for the three socket blocks"),
        notch_d=T(7.95),
    ),
    profile=sol(
        "seam between the shells, 4.37 above the desk",
        "REAR+FRONT+LEFT",
        [
            dict(inset=[[0, 0], [0.11, 9.1], [0.2, 9.36], [0.41, 9.52]], w=88, d=240, r=1.0),
            dict(box=[88 - 2 * WALL, 240 - 2 * WALL, ZT - TW + 1], r=0.6, at=[0, 0, -1], cut=True),
            dict(box=[87.2, 239.2, 5], r=0.7, at=[0, 0, round(ZT - TW, 3)], cut=True),
            dict(box=[70, 14, 14], at=at(64.05 - 35, 7.95 - 7, -1), cut=True),
            *side_holes,
            dict(cyl=[3.69, 6], at=at(CUE_X, 236, CUE_Z - SEAM), axis=[0, 1, 0], cut=True),
            dict(cyl=[6.2, 3], at=at(CUE_X, 239.4, CUE_Z - SEAM), axis=[0, 1, 0], cut=True),
        ],
    ),
    material=ABS,
    colour=SHELL,
    finish="matt, very fine even grain; crisp edges with a very small round",
    detail=[
        "Five round peg holes with a wider step in the left wall and five in the right wall: three near the rear, two near the front, on the 8 mm grid.",
        "Headphone socket in a shallow round recess in the front wall, on the right under SELECT.",
        "Left wall only: engraved arrow and battery sign beside the finger recess of the brand cover, tone on tone.",
        "The upper wall is one piece with it on the real unit; for the test build it is the plate 'top_face'.",
    ],
    printed="left wall, engraved: arrow up, battery with X2",
    refs=[
        ("LEFT", "whole left side"),
        ("FRONT", "front wall with the socket"),
        ("REAR", "right part of the rear wall"),
        ("HERO", "right wall and front wall, grain"),
        ("FR", "right wall in a real photo"),
    ],
    build=[
        "Box 88 x 240 x 9.52, corner r 1.0, sides leaning in by 0.12.",
        "Cut the notch 64 x 7.95 out of the rear left corner for the socket blocks.",
        "Ten peg holes 4.95 with a step 6.31, centres 9.17 above the desk.",
        "Headphone recess 6.2 with bore 3.69 at x 72.04, z 8.63.",
        "Join with 'top_face'; round the upper edge 0.3.",
    ],
    unknown=["wall thickness, ribs and screw posts: no picture of an opened unit was found"],
)
P.part(
    "top_face",
    "Top cover: upper wall of the top shell",
    "plate",
    dict(
        w=T(87.2, "just inside the rounded edge; test build only"),
        d=T(239.2),
        h=est(TW, "as thick as the walls", 0.5),
        corner_r=T(0.7, tol=0.2),
    ),
    look=dict(type="plate"),
    material=ABS,
    colour="#a2a0a1",
    finish="matt, very fine even grain; black and white printed words with crisp edges",
    detail=[
        "One piece with 'top_shell' on the real unit: no seam.",
        "Its rear part (y 8 to 56) is hidden under the brand cover and carries studs, the battery well and the clips.",
    ],
    refs=[
        ("TOP", "every opening and word"),
        ("DRAW", "every place again, words as outlines"),
        ("HERO", "surface and print from an angle"),
        ("OFF", "real photo from above"),
        ("BAT", "the part under the cover"),
    ],
    build=[
        "Cut one opening for every control as listed in the places.",
        "All openings have sharp corners except the display (r 0.9) and the round ones.",
    ],
)
gloss = []
FIELDS = (
    [[0, 92], [16, 100], [16, 155], [0, 164]],
    [[48, 136], [80, 136], [80, 176], [48, 176]],
    [[48, 176], [68, 176], [68, 192], [48, 192]],
    [[48, 192], [80, 192], [80, 224], [48, 224]],
    [[48, 224], [72, 224], [72, 232], [48, 232]],
    [[0, 169.5], [5, 168], [48, 168], [48, 200], [6, 200], [0, 198]],
)
for poly in FIELDS:
    for i in range(11):
        for j in range(30):
            q = clip(poly, max(0.4, 8 * i + 0.15), 8 * j + 0.15, 8 * i + 7.85, 8 * j + 7.85)
            if (
                len(q) > 2
                and max(p[0] for p in q) - min(p[0] for p in q) > 0.3
                and max(p[1] for p in q) - min(p[1] for p in q) > 0.3
            ):
                gloss.append(dict(xy=[r3(p[0] - 44, p[1] - 120) for p in q], h=0.03))
FEET, SCREWS = ((8, 8), (80, 8), (8, 232), (80, 232)), ((4, 36), (84, 36), (4, 204), (84, 204))
P.part(
    "bottom_shell",
    "Bottom shell",
    "chassis",
    dict(w=R(88.0), d=D, h=R(3.22, "underside at 1.15 to the seam at 4.37")),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=T(1.0, tol=0.2),
        draft_each_side=R(0.1),
        floor=est(2.0, "deep enough for the foot wells and the strip", 0.6),
        wall=est(WALL, "as the top shell", 0.5),
        foot_well_w=B(12.8),
        foot_well_depth=est(0.4, "the square foot base lies sunk; a shadow shows on two sides", 0.2),
        strip_y0=B(56.0),
        strip_y1=B(64.0),
        strip_depth=L(0.48, "notch in the lower edge of the side picture"),
        screw_hole_dia=B(4.3),
        driver_sign_depth=est(0.3, "engraved, shaded", 0.15),
    ),
    profile=sol(
        "underside, 1.15 above the desk",
        "REAR+LEFT+UNDER",
        [
            dict(inset=[[0.3, 0], [0.1, 0.2], [0, 3.22]], w=88, d=240, r=1.0),
            dict(box=[88 - 2 * WALL, 240 - 2 * WALL, 5], r=0.6, at=[0, 0, 2.0], cut=True),
            *[dict(box=[12.8, 12.8, 2.25], r=0.2, at=at(x, y, -1), cut=True) for x, y in FEET],
            dict(box=[100, 8, 2], at=at(44, 60, 0.48 - 2), cut=True),
            *[dict(cyl=[4.3, 2.2], at=at(x, y, -1), cut=True) for x, y in SCREWS],
            dict(box=[10.0, 0.6, 1.3], r=0.1, at=at(74.5, 36, -1), cut=True),
            dict(box=[10.7, 3.8, 1.3], r=1.7, at=at(64.15, 36, -1), cut=True),
        ],
        0.3,
    ),
    material=ABS,
    colour="#2f2f2f",
    finish="matt fine grain, nearly black; mirror-smooth fields and a warm-grey sunk strip across the underside",
    detail=[
        "Plain underside with four square feet, four small Phillips screws, a sunk strip across the whole width at y 56 to 64 and engraved screwdriver sign 'PH 00' that points at the screw at (84, 36).",
        "Large mirror-smooth fields, split into 8 mm squares by thin matt lines (piece 'gloss_fields').",
        "The batteries are NOT reached from here: their cover is the light brand cover on the top.",
    ],
    printed="strip: EP SERIES in raised letters; white print TE032AS101, MADE IN SPAIN, square code",
    refs=[
        ("UNDER", "whole underside"),
        ("USED", "listing with the underside"),
        ("LEFT", "its side and the notch of the strip"),
        ("REAR", "height and draft"),
    ],
    build=[
        "Box 88 x 240 x 3.22 below the seam.",
        "Four wells 12.8 square, centres 8 from both edges.",
        "Strip 8 wide, 0.48 deep over the full width.",
        "Four screw holes at x 4 and 84, y 36 and 204.",
    ],
    unknown=["inside, ribs, posts", "exact depth of the wells"],
)
P.part(
    "gloss_fields",
    "Mirror-smooth fields of the underside",
    "panel",
    dict(
        w=B(79.6), d=B(140), h=est(0.03, "same level as the matt surface; a film only so that the build can show the shine", 0.02)
    ),
    look=dict(type="panel"),
    dims=dict(cell=B(7.7), line=B(0.3, "matt line between the cells", 0.15), pitch=B(8.0)),
    profile=sol("underside", "UNDER", gloss, 0.5),
    material=ABS,
    colour="#1c1d1f",
    finish="polished, reflects like a mirror; roughness about 0.05",
    detail=[
        "Not a piece of its own on the real unit: polished areas of the mould. Outline of the fields in unit coordinates: "
        + "; ".join(str(f) for f in FIELDS)
        + "."
    ],
    refs=[("UNDER", "fields and lines"), ("USED", "listing")],
    build=["Give these cells a polished material in the face of the bottom shell; no height."],
)
P.part(
    "label_strip",
    "Strip across the underside with its raised letters",
    "label",
    dict(w=B(87.0), d=B(7.9), h=est(0.05, "film for its colour", 0.03)),
    look=dict(type="label"),
    dims=dict(
        letters_h=L(0.21, "letters stand out of the strip, seen in the side picture"),
        code_w=B(6.2),
        words_x0=B(60.0),
        words_x1=B(79.0),
    ),
    profile=sol(
        "bottom of the strip",
        "UNDER+LEFT",
        [
            dict(box=[87.0, 7.9, 0.05], at=[0, 0, 0]),
            dict(box=[8.4, 0.9, 0.04], at=r3(12.8 - 44, 62.95 - 60, -0.03), colour="#e9dfd6"),
            dict(box=[5.9, 0.9, 0.04], at=r3(14.05 - 44, 57.6 - 60, -0.03), colour="#e9dfd6"),
        ]
        + [
            dict(box=[1.45, 1.45, 0.04], at=r3(8.6 + 0.84 + 1.68 * i - 44, 59.45 + 1.6 * j - 60, -0.03), colour="#e9dfd6")
            for i in range(5)
            for j in range(2)
        ],
        0.5,
    ),
    material=ABS,
    colour="#4b4544",
    finish="matt, a little warmer than the shell",
    printed="EP SERIES (raised) | one unreadable word | TE032 AS101 in ten boxes | MADE IN SPAIN | square code",
    detail=[
        "Read it from below with the rear edge up: raised EP SERIES at the viewer's left in the colour of the strip, white print at the viewer's right.",
        "The square code at x 18.7 to 24.9, y 57.2 to 63.4 is a blank placeholder: its dots are not copied.",
        "The bars of the test build only mark the lines of print.",
    ],
    refs=[("UNDER", "strip and print"), ("USED", "listing"), ("LEFT", "strip and letters from the side")],
    build=["Colour the sunk strip.", "Raise EP SERIES 0.21, print the small words white."],
    unknown=["first word of the white print (about eight letters, too small to read)"],
)
P.part(
    "foot",
    "Foot: round pad on a square base",
    "foot",
    dict(w=B(12.7), d=B(12.7), h=R(1.95, "1.15 out of the shell, the base is let in (est)", 0.4)),
    look=dict(type="foot"),
    dims=dict(pad_dia=B(6.6), stands_out=R(1.15)),
    profile=sol(
        "the desk",
        "UNDER+REAR",
        [dict(rz=[[0, 0], [3.1, 0], [3.3, 0.2], [3.3, 1.7], [0, 1.7]]), dict(box=[12.7, 12.7, 0.4], r=0.2, at=[0, 0, 1.55])],
        0.4,
    ),
    material="rubber or soft plastic (est)",
    colour="#161616",
    finish="glossy black, reflects like wet rubber",
    refs=[("UNDER", "all four"), ("REAR", "height"), ("LEFT", "height"), ("USED", "listing")],
    build=["Square 12.7 let into the well, round pad 6.6 on it, 1.15 out of the case."],
    unknown=["how it is glued or clipped"],
)
P.part(
    "case_screw",
    "Phillips screw",
    "screw",
    dict(dia=B(4.1), h=est(1.2, "head height is not visible", 0.4)),
    look=dict(type="screw"),
    dims=dict(
        drive=B(2.0, "cross PH 00, named by the sign on the underside"), sunk=est(0.4, "head lies below the face, shaded", 0.2)
    ),
    profile=sol(
        "the underside; the head points down",
        "UNDER",
        [
            dict(cyl=[4.1, 1.2], bevel=0.25, at=[0, 0, -1.6]),
            dict(box=[2.0, 0.42, 1], at=[0, 0, -0.9], cut=True),
            dict(box=[0.42, 2.0, 1], at=[0, 0, -0.9], cut=True),
        ],
        0.4,
    ),
    material="steel",
    colour="#8a8887",
    finish="satin steel",
    refs=[("UNDER", "all four"), ("USED", "listing")],
    build=["Pan head 4.1 with a PH 00 cross, a little sunk."],
    unknown=["thread and length"],
)
FR0, FR1 = 19.9, 44.0
P.part(
    "brand_cover",
    "Brand cover: also the battery lid",
    "panel",
    dict(w=T(87.78, "x 0.12 to 87.9"), d=T(48.0, "y 8.0 to 56.0"), h=R(CT, "13.89 to 17.07")),
    look=dict(type="panel"),
    dims=dict(
        corner_r=T(1.0, tol=0.3),
        edge_r=est(0.25, "thin bright line on the edge", 0.15),
        disc_dia=T(4.91),
        disc_groove=est(0.1, "only a fine round line shows", 0.05),
        recess_y0=L(FR0),
        recess_y1=L(FR1),
        recess_h=L(2.1, "z 13.9 to 16.0"),
        recess_top_flat=L(20.0, "y 22 to 42"),
        recess_depth=est(2.5, "deep enough for a finger nail; shaded in every picture", 1.0),
        wall=est(1.2, "not visible", 0.4),
    ),
    profile=sol(
        "top face of the unit",
        "TOP+LEFT+REAR",
        [
            dict(inset=[[0, 0], [0, 2.95], [0.07, 3.11], [0.23, 3.18]], w=87.78, d=48.0, r=1.0),
            dict(box=[84.2, 45.6, 3.0], r=0.5, at=[0.9, 0, -1.1], cut=True),
            dict(box=[4.0, 22.8, 2.6], r=0.3, at=r3(-43.89 + 2.0, 31.98 - 32, -0.6), colour=COVER),
            dict(
                side=[
                    r3(20.0 - 32, -0.2),
                    r3(20.09 - 32, 0.61),
                    r3(20.37 - 32, 1.11),
                    r3(21.3 - 32, 1.91),
                    r3(22.0 - 32, 2.11),
                    r3(42.0 - 32, 2.11),
                    r3(42.76 - 32, 1.91),
                    r3(43.6 - 32, 1.11),
                    r3(43.87 - 32, 0.61),
                    r3(44.0 - 32, -0.2),
                ],
                w=5.0,
                at=[-43.89, 0, 0],
                cut=True,
            ),
            *[
                dict(
                    rz=[[2.40, 3.08], [2.50, 3.08], [2.50, 3.4], [2.40, 3.4], [2.40, 3.08]], at=r3(x - 44.01, y - 32, 0), cut=True
                )
                for x in (3.94, 84.15)
                for y in (12.0, 52.0)
            ],
        ],
    ),
    material=ABS,
    colour=COVER,
    finish="matt, very fine even grain, warm white-grey; black and orange print",
    printed="K.O.–SIDEKICK, ミキサー, 2 CH STEREO MIXER",
    detail=[
        "Lifts off without tools: a finger recess in its LEFT edge only. Under it lie two AAA cells and the small system button.",
        "Four round discs near the corners, flush, drawn by a fine circle; they stand over the studs below.",
        "It fits close to the socket blocks (gap about 0.1) and ends level with them.",
    ],
    motion=dict(kind="lift off", axis="z"),
    mount="pressed on the ring studs of the top face (est)",
    refs=[
        ("TOP", "outline, discs, print"),
        ("LEFT", "finger recess and height"),
        ("REAR", "height"),
        ("HERO", "right edge without a recess"),
        ("BAT", "unit with this cover taken off"),
        ("GUIDE", "changing the batteries"),
    ],
    build=[
        "Box 87.78 x 48 x 3.18 with a 0.25 edge round.",
        "Cut the finger recess out of the left edge.",
        "Engrave four circles 4.91.",
        "Hollow it from below.",
    ],
    unknown=["its underside: no picture shows the cover from below"],
)

# ---- socket blocks ---------------------------------------------------------------------------------------------------
BD, BH = 7.9, 12.7


def block(id, name, x0, x1, colour, cname, word, sockets, corner=False):
    w, cx = x1 - x0, (x0 + x1) / 2
    outer = (
        ([[w / 2, -BD / 2], [w / 2, BD / 2], [-w / 2, BD / 2]] + arc(-w / 2 + 1.0, -BD / 2 + 1.0, 1.0, 180, 270))
        if corner
        else rr(w, BD, 0.1)
    )
    solids = [
        dict(xy=[r3(*q) for q in outer], h=BH),
        dict(box=[w - 2.6, 9.0, BH - 1.3 + 1], at=r3(0, 9.0 / 2 - BD / 2 + 1.3, -1), cut=True),
    ]
    for kind, x, z in sockets:
        if kind == "jack":
            solids += [
                dict(cyl=[3.74, 5], at=r3(x - cx, -1.5, z - SEAM), axis=[0, -1, 0], cut=True),
                dict(cyl=[6.28, 3], at=r3(x - cx, -BD / 2 + 0.6, z - SEAM), axis=[0, -1, 0], cut=True),
            ]
        else:
            solids += [dict(box=[8.45, 2.5, 5], r=1.24, at=r3(x - cx, -1.5, z - SEAM), axis=[0, -1, 0], cut=True)]
    opening = (
        dict(opening_w=R(63.95, "the three blocks share one notch in the top face"), opening_d=T(7.9), opening_corner_r=0.1)
        if id == "block_input"
        else {}
    )
    dims = dict(wall=est(1.3, "not visible", 0.4), seam=T(0.08, "dark line between the blocks", 0.04), **opening)
    if any(k == "jack" for k, *_ in sockets):
        dims.update(hole_dia=R(3.74), recess_ring_dia=R(6.28), recess_depth=est(0.6, "a soft shadow ring", 0.3))
    else:
        dims.update(usb_opening_w=R(8.45), usb_opening_h=R(2.5))
    P.part(
        id,
        name,
        "panel",
        dict(w=R(w), d=T(BD), h=R(BH, "seam at 4.37 to 17.07")),
        look=dict(type="panel"),
        dims=dims,
        profile=sol("seam between the shells, 4.37 above the desk", "REAR+TOP", solids),
        material=ABS,
        colour=colour,
        finish="matt, very fine grain",
        printed=word,
        detail=[
            f"{cname}. A block of its own that wraps the rear edge: rear wall and top in one piece, level with the brand cover.",
            *(["It also forms the rounded rear left corner of the unit."] if corner else []),
        ],
        refs=[
            ("REAR", "rear wall and holes"),
            ("TOP", "top and words"),
            ("OFF", "real photo from above"),
            ("USEDTOP", "used unit"),
        ],
        build=[f"Block {w:.2f} x {BD} x {BH}, edges nearly sharp.", "Cut the socket holes in the rear wall."],
        unknown=["how it is held", "wall thickness"],
    )
    return cx


JZ = 8.57
CX_OUT = block("block_output", "Output block", 0.0, 16.07, WHITE, "White", "OUTPUT", [("jack", 11.81, JZ)], True)
CX_IN = block(
    "block_input",
    "Input block",
    16.15,
    48.07,
    ORANGE,
    "Orange",
    "AUX, CH1, CH2, INPUT",
    [("jack", x, JZ) for x in (24.29, 32.25, 40.23)],
)
CX_USB = block("block_usb", "USB block", 48.15, 64.0, GREY, "Dark grey", "USB", [("usb", 55.98, 7.96)])
P.parts["block_input"]["dims"]["opening_w"] = R(63.9, "the three blocks share one notch in the top face")
P.part(
    "jack_35",
    "3.5 mm stereo socket",
    "socket",
    dict(dia=R(3.74, "dark hole in the wall"), protrude=est(0.0, "sits behind the wall, nothing stands out", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        bore_dia=tp(3.58, "std:jack_3_5_plain_samesky_sj1_353", "usual bore of such a socket"),
        depth_seen=est(12, "a 3.5 mm plug is 14 mm long", 2),
    ),
    profile=sol(
        "the wall face",
        "REAR+FRONT",
        [
            dict(rz=[[1.79, -12], [3.0, -12], [3.0, -1.7], [1.79, -1.7], [1.79, -12]], colour="#0b0b0c"),
            dict(cyl=[6.0, 0.4], at=[0, 0, -12.4], colour="#050506"),
            dict(box=[0.5, 0.35, 1.6], r=0.1, at=[0, -1.6, -5], colour="#b08a4a", metal=True),
        ],
    ),
    material="black plastic socket with metal springs inside (est)",
    colour="#0b0b0c",
    finish="black inside",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("REAR", "four sockets straight on"),
        ("FRONT", "headphone socket"),
        ("FR", "headphone socket in a real photo"),
        ("GN2", "sockets in use"),
    ],
    build=["Black tube, bore 3.58, behind the wall."],
    unknown=["maker and type of the socket"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=R(8.45, "opening in the block"), hgt=R(2.5), protrude=est(0.0, "sits behind the wall", 0.1)),
    look=dict(type="socket", style="usb_c"),
    dims=dict(
        opening_w=tp(8.34, "std:usb_c_receptacle"),
        opening_h=tp(2.56, "std:usb_c_receptacle"),
        tongue_w=tp(6.7, "std:usb_c_receptacle"),
        tongue_h=tp(0.7, "std:usb_c_receptacle"),
    ),
    profile=sol(
        "the wall face",
        "REAR",
        [
            dict(xy=rr(8.94, 3.16, 1.57), holes=[rr(8.34, 2.56, 1.27)], h=6.0, at=[0, 0, -7.4], colour="#8f9093", metal=True),
            dict(box=[8.9, 3.1, 0.3], r=1.5, at=[0, 0, -7.6], colour="#0b0b0c"),
            dict(box=[6.7, 0.7, 5.6], r=0.1, at=[0, 0, -7.4], colour="#141415"),
        ],
    ),
    material="steel shell, black tongue",
    colour="#8f9093",
    finish="satin steel, dark inside",
    standard="usb_c_receptacle",
    refs=[("REAR", "straight on"), ("GUIDE", "name and use")],
    build=["Standard USB-C receptacle behind the opening."],
)

# ---- power switch ----------------------------------------------------------------------------------------------------
P.part(
    "power_slot",
    "Slot of the power switch with its orange floor",
    "panel",
    dict(w=T(9.5), d=T(4.85), h=est(0.4, "only the floor shows", 0.2)),
    look=dict(type="panel"),
    dims=dict(
        opening_w=T(9.5, "x 71.35 to 80.85"),
        opening_d=T(4.85, "y 1.55 to 6.4"),
        opening_corner_r=T(2.42, "fully round ends"),
        depth=est(1.2, "shaded floor below the top face", 0.5),
    ),
    profile=sol(
        "its underside",
        "TOP",
        [
            dict(box=[10.6, 5.6, 0.4], r=2.7),
            dict(
                xy=arc(-2.4, 0, 0.75, -50, 230, 12) + arc(-2.4, 0, 0.6, 230, -50, 12), h=0.02, at=[0, 0, 0.395], colour="#ffe3cf"
            ),
            dict(box=[0.15, 0.8, 0.02], at=[-2.4, -0.55, 0.395], colour="#ffe3cf"),
        ],
    ),
    material=ABS,
    colour="#f33f01",
    finish="satin orange",
    printed="power sign (circle with a bar) at the left end, light",
    detail=["The sign shows at the left end when the switch stands at the right (on)."],
    refs=[("TOP", "slot and sign, on"), ("OFF", "knob at the left, off"), ("HERO", "from an angle")],
    build=["Stadium opening 9.5 x 4.85, orange floor below it."],
    unknown=["depth of the floor"],
)
P.part(
    "power_knob",
    "Power switch knob",
    "switch",
    dict(dia=T(4.65), h=R(3.16, "top at 17.05, level with the blocks")),
    look=dict(type="switch", style="slide", cap_color="#f33f01"),
    dims=dict(edge_r=est(0.25, "soft bright edge", 0.15)),
    profile=dict(
        kind="revolve",
        rz=[[0, -0.8], [2.3, -0.8], [2.325, 0], [2.325, 2.9], [2.25, 3.09], [2.08, 3.16], [0, 3.16]],
        base="top face of the unit",
        c="photo",
        src="TOP+REAR",
        tol=0.1,
    ),
    material=ABS,
    colour="#f33f01",
    finish="satin orange",
    motion=dict(kind="slide", axis="x", travel_mm=T(4.8, "between the two round ends of the slot", 0.3), on="right", off="left"),
    refs=[("TOP", "on"), ("REAR", "height"), ("OFF", "off"), ("GUIDE", "name")],
    build=["Pin 4.65 dia, 3.16 out of the top face."],
    unknown=["foot of the pin inside"],
)

# ---- side peg sockets ------------------------------------------------------------------------------------------------
P.part(
    "peg_socket",
    "Tube behind a peg hole",
    "other",
    dict(
        dia=est(6.7, "wall about 0.9 round the bore; hidden", 0.5),
        h=est(6.4, "deep enough for half a peg; the bottom is dark in every picture", 1.5),
    ),
    look=dict(type="other"),
    dims=dict(bore_dia=L(4.95), mouth_dia=L(6.31)),
    profile=sol(
        "the wall face; it runs inward",
        "LEFT",
        [
            dict(rz=[[2.475, -8.0], [3.35, -8.0], [3.35, -1.62], [2.475, -1.62], [2.475, -8.0]]),
            dict(cyl=[6.7, 0.4], at=[0, 0, -8.4], colour="#4a4848"),
        ],
    ),
    material=ABS,
    colour="#8f8d8e",
    finish="matt, dark inside",
    refs=[("LEFT", "five holes, left"), ("HERO", "three rear holes, right"), ("FR", "two front holes, right")],
    build=["Tube with bore 4.95 behind each hole."],
    unknown=["depth and bottom of the holes"],
)

# ---- under the cover -------------------------------------------------------------------------------------------------
P.part(
    "stud",
    "Ring stud under the brand cover",
    "other",
    dict(dia=U(4.7), h=est(1.6, "one stud height of such bricks; must fit under the 3.18 cover", 0.4)),
    look=dict(type="other"),
    dims=dict(bore_dia=U(2.6)),
    profile=sol(
        "top face of the unit",
        "BAT",
        [dict(rz=[[1.3, 0], [2.35, 0], [2.35, 1.5], [2.25, 1.6], [1.35, 1.6], [1.3, 1.55], [1.3, 0]])],
        0.4,
    ),
    material=ABS,
    colour=SHELL,
    finish="matt like the top face",
    detail=["One piece with the top shell. Eight of them, on the 8 mm grid. Hidden when the cover is on."],
    refs=[("BAT", "eight studs"), ("GIZ", "article with the photo")],
    build=["Ring 4.7 outside, 2.6 inside."],
)
P.part(
    "battery_well",
    "Battery well",
    "panel",
    dict(w=U(44.4), d=U(21.0), h=est(9.4, "a cell of 10.5 lies in it and must stay below the cover", 1.5)),
    look=dict(type="panel"),
    dims=dict(opening_w=U(44.4), opening_d=U(21.0), opening_corner_r=0.3),
    profile=sol(
        "its floor", "BAT", [dict(box=[45.6, 22.2, 0.8]), dict(xy=rr(45.6, 22.2, 0.3), holes=[rr(44.4, 21.0, 0.3)], h=7.7)], 0.5
    ),
    material=ABS,
    colour="#8f8d8e",
    finish="matt",
    printed="+ and - discs beside it, engraved (est)",
    detail=[
        "Two AAA cells side by side, along x. Plus and minus discs left and right of it show how they lie: in the rear row and in the front row minus is at the left."
    ],
    refs=[("BAT", "with both cells"), ("GUIDE", "changing the batteries")],
    build=["Tray 44.4 x 21.0 below the top face."],
    unknown=["depth, contacts and springs"],
)
P.part(
    "battery_clip",
    "Clip opening at the battery well",
    "panel",
    dict(w=U(15.6), d=U(3.8), h=est(1.6, "as thick as the top wall", 0.6)),
    look=dict(type="panel"),
    dims=dict(opening_w=U(15.6), opening_d=U(3.8), opening_corner_r=0.2, tongue_w=U(7.0)),
    profile=sol(
        "underside of the top wall",
        "BAT",
        [
            dict(xy=rr(15.5, 3.7, 0.2), holes=[rr(14.3, 2.5, 0.2)], h=1.65),
            dict(box=[7.0, 3.0, 1.0], r=0.2, at=[0, 0, 0.3], colour="#8f8d8e"),
            dict(box=[15.5, 3.7, 0.2], colour="#050505"),
        ],
        0.5,
    ),
    material=ABS,
    colour="#1a1a1a",
    finish="black edge, grey tongue in the middle",
    detail=["A black edged opening with a grey tongue behind and in front of the cells."],
    refs=[("BAT", "both"), ("GIZ", "article with the photo")],
    build=["Opening 15.6 x 3.8, tongue 7 wide."],
    unknown=["what the black frame is made of"],
)
P.part(
    "aaa_cell",
    "AAA cell",
    "other",
    dict(dia=U(10.5, "half the width of the well"), h=U(44.2)),
    look=dict(type="other"),
    dims=dict(pole_dia=est(3.6, "usual plus pole", 0.4)),
    profile=sol(
        "its minus end",
        "BAT",
        [
            dict(cyl=[10.4, 43.0], bevel=0.3, colour="#c9c9cb", metal=True),
            dict(cyl=[3.6, 1.1], at=[0, 0, 43.0], colour="#d5d5d6", metal=True),
        ],
        0.5,
    ),
    material="steel can with a plain sleeve",
    colour="#c9c9cb",
    finish="satin; draw a blank sleeve without any maker's print",
    refs=[("BAT", "both cells"), ("GUIDE", "2 AAA")],
    build=["Plain cylinder. Supplied by the user, hidden under the cover."],
)
P.part(
    "system_tab",
    "System button: spring tab",
    "button",
    dict(w=U(4.7), d=U(6.9), h=est(1.4, "cut out of the top wall", 0.4)),
    look=dict(type="button"),
    dims=dict(opening_w=U(5.5), opening_d=U(7.3), opening_corner_r=U(2.0), dot_dia=U(1.6)),
    profile=sol(
        "its underside, its face level with the top face",
        "BAT",
        [dict(xy=rr(4.7, 6.9, 1.6), h=1.4), dict(cyl=[1.6, 0.25], at=[0, 0.4, 1.4])],
        0.5,
    ),
    material=ABS,
    colour=SHELL,
    finish="matt like the top face",
    detail=[
        "A tongue cut out of the top wall with a U-shaped gap and a round dot to press; it lies under the lower right disc of the cover."
    ],
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "small dome switch", 0.2)),
    refs=[("BAT", "tab and dot"), ("GUIDE", "name: system button under the cover")],
    build=["U-shaped gap 0.4 wide, dot 1.6."],
)

# ---- knobs -----------------------------------------------------------------------------------------------------------
KH = R(12.33, "26.22 - 13.89")
BODY = [[0, 1.0], [3.215, 1.0], [3.215, 2.35], [4.025, 2.35], [3.965, 9.93], [0, 9.93]]
CAP = [[0, 9.93], [3.965, 9.93], [3.95, 11.5], [3.93, 12.03], [3.84, 12.24], [3.62, 12.33], [0, 12.33]]


def knob(id, name, colour, cname, pointer, first=False):
    solids = [
        dict(rz=[[0, 0], [7.935, 0], [7.935, 1.36], [7.89, 1.48], [7.77, 1.52], [0, 1.52]], colour=colour),
        dict(rz=BODY, colour=KEYGREY),
        dict(rz=CAP, colour=colour),
    ]
    if pointer:
        solids.append(dict(xy=[[1.04, -6.0], [1.04, 0], [-1.04, 0], [-1.04, -6.0]], h=7.52, at=[0, 0, 2.33], colour=KEYGREY))
    P.part(
        id,
        name,
        "knob",
        dict(dia=T(15.87, "round flange at its foot"), h=KH, top_dia=T(7.84, "coloured top")),
        look=dict(
            type="knob",
            style="smooth cap" + ("" if pointer else " no_pointer"),
            cap_color=colour,
            body_color=KEYGREY,
            skirt_color=colour,
            pointer_color=KEYGREY,
        ),
        dims=dict(
            opening_dia=est(8.4, "hidden under the flange; wide enough for the neck", 1.5),
            flange_h=R(1.52),
            neck_dia=R(6.43),
            neck_top=R(2.35),
            body_dia_low=R(8.05),
            body_dia_high=R(7.93),
            body_top=R(9.93),
            cap_h=R(2.4),
            cap_edge_r=R(0.3),
            **(
                dict(pointer_w=T(2.08), pointer_len=T(6.0, "tip from the centre"), pointer_z0=R(2.33), pointer_z1=R(9.85))
                if pointer
                else {}
            ),
        ),
        profile=sol("top face of the unit", "REAR+TOP+LEFT", solids, 0.07),
        material=ABS + "; light grey shaft with a coloured top and flange",
        colour=colour,
        finish=f"flange matt, shaft matt light grey, top {cname} and smoother, satin to glossy",
        detail=[
            "From the bottom: thin wide flange in the colour of the top, narrow neck, light grey shaft 8 mm thick, coloured top.",
            (
                "Light grey bar 2.08 wide that runs from the shaft to 6.0 mm from the centre: the pointer, one piece with the shaft."
                if pointer
                else "No pointer and no line: it is plain round."
            ),
            "All knobs share this shape; only the colour and the pointer change.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual small pot; the maker shows no scale", 20)),
        mount="pushed on the shaft of a pot (est)",
        refs=[
            ("TOP", "plan and pointer"),
            ("REAR", "side outline"),
            ("LEFT", "side outline"),
            ("HERO", "from an angle, close"),
            ("CLOSE", "real photo"),
            ("FR", "real photo"),
        ],
        build=["Turn the three parts.", *(["Add the pointer bar toward the rear edge."] if pointer else [])],
        unknown=["whether flange and top are one piece", "shaft and bore"],
        same_as=None if first else "knob_gain",
    )


knob("knob_gain", "Gain knob, orange", ORANGE, "orange", False, True)
knob("knob_high", "High knob, white, with pointer", "#dedbde", "white", True)
knob("knob_mid", "Mid knob, dark grey, with pointer", "#5e5b5c", "dark grey", True)
knob("knob_low", "Low knob, black, with pointer", BLACK, "black", True)
knob("knob_volume", "Volume knob, white", "#dedbde", "white", False)
knob("knob_phones", "Phones knob, dark grey", "#5e5b5c", "dark grey", False)

# ---- faders ----------------------------------------------------------------------------------------------------------
SL0, SL1 = 174.44, 209.61
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(cap=dict(w=T(7.93), d=T(7.93), h=KH, color="#5e5b5c", line=False)),
    look=dict(type="channel_fader", style="round"),
    dims=dict(
        body_dia=T(7.93),
        neck_dia=L(6.4),
        stem_len=T(5.45, "along the slot", 0.2),
        stem_w=est(1.9, "a little less than the slot", 0.2),
        cap_h=R(2.4),
    ),
    profile=sol(
        "top face of the unit",
        "LEFT+TOP+FRONT",
        [
            dict(box=[1.9, 5.45, 3.0], r=0.5, at=[0, 0, -1.9], colour="#0c0c0c"),
            dict(rz=[[0, 1.05]] + BODY[1:], colour=KEYGREY),
            dict(rz=CAP, colour="#5e5b5c"),
        ],
    ),
    material=ABS + "; light grey shaft, dark grey top, black stem",
    colour="#5e5b5c",
    finish="shaft matt light grey, top smoother, satin",
    detail=[
        "The same round shaft and top as the knobs, without a flange: a round fader cap. No line, no pointer.",
        "A black stem goes down into the slot.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=T(29.7, "slot length less the stem", 0.4)),
    mount="on the lever of a 30 mm slide pot (est)",
    refs=[("TOP", "plan"), ("LEFT", "side outline"), ("FRONT", "side outline"), ("FR", "real photo"), ("CLOSE", "real photo")],
    build=["Turn shaft and top like the knobs.", "Black stem 5.45 x 1.9 below."],
    unknown=["how far the stem reaches down"],
)
P.part(
    "slot_floor",
    "Dark inside of a fader slot",
    "fader_slot",
    dict(w=T(2.21), d=T(35.17, "y 174.44 to 209.61"), h=est(0.4, "only a dark floor shows", 0.2)),
    look=dict(type="fader_slot"),
    dims=dict(slot_end_r=T(1.1, "fully round ends"), depth=est(3.0, "black in every picture", 1.5)),
    profile=sol("its underside", "TOP", [dict(box=[5.0, 38.0, 0.4], r=1.0)]),
    material="black fader dust strip or the pot itself (est)",
    colour="#070707",
    finish="matt black",
    detail=[
        "The slot is a plain cut in the top face with fully round ends and no bevel. The test build draws its ends with r 0.3."
    ],
    refs=[("TOP", "both slots"), ("HERO", "from an angle"), ("CLOSE", "real photo")],
    build=["Slot 2.21 x 35.17, ends r 1.1.", "Dark floor below."],
    unknown=["what lies below the slot"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------
KEYH = V(1.47, "FX and SELECT key seen from the front; CUE taken as the same, it fits on the angled pictures")


def key(id, name, colour, word, w, words, first=False):
    P.part(
        id,
        name,
        "button",
        dict(w=T(w), d=T(7.0), h=KEYH),
        look=dict(type="button", style="rect", cap_color=colour),
        dims=dict(
            opening_w=T(16.0),
            opening_d=T(8.0),
            opening_corner_r=est(0.1, "sharp corners in the picture", 0.1),
            corner_r=T(1.1),
            edge_r=est(0.3, "soft edge line", 0.15),
            gap=T(0.5, "dark gap all round"),
            base_w=V(15.1),
            top_w=V(14.8, "side walls lean in a little"),
        ),
        profile=sol(
            "top face of the unit",
            "TOP+FRONT",
            [
                dict(box=[15.8, 7.8, 0.5], r=0.1, at=[0, 0, -1.6], colour="#0a0a0a"),
                dict(inset=[[-0.05, -1.2], [-0.05, 0], [0.09, 1.25], [0.16, 1.4], [0.32, 1.47]], w=w, d=7.0, r=1.1),
            ],
        ),
        material="soft plastic or silicone rubber (est)",
        colour=colour,
        finish="matt, fine grain, white print",
        printed=word,
        detail=[
            words,
            "Stands in a sharp cornered opening 16 x 8 with a dark gap of about half a millimetre.",
            "A dark base shows in the gap (est).",
        ],
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual rubber key", 0.4)),
        refs=[
            ("TOP", "plan and word"),
            ("FRONT", "height and leaning sides of FX and SELECT"),
            ("FR", "real photo from the front right"),
            ("HERO", "from an angle"),
            ("CLOSE", "real photo"),
            ("GUIDE", "name and use"),
        ],
        build=[f"Rounded bar {w} x 7.0, r 1.1, 1.47 out of the face.", f"Print {word} in white."],
        same_as=None if first else "key_cue",
    )


key("key_cue", "Cue key", "#262626", "CUE", 15.0, "Black, one above each fader.", True)
key("key_fx", "FX key", "#5c5a5b", "FX", 15.0, "Dark grey, one below each fader.")
key(
    "key_select",
    "Select key",
    "#7d7878",
    "SELECT",
    15.1,
    "Mid grey in the maker's picture; real photos show it lighter (#969897 in the press photo).",
)

# ---- mod stick, force pad, display -----------------------------------------------------------------------------------
SX, SY = 72.05, 164.05
stick = [
    [-3.45, -1.5],
    [-3.475, 0],
    [-3.4, 7.6],
    [-3.2, 8.4],
    [-2.75, 8.85],
    [-2.1, 9.0],
    [2.1, 9.0],
    [2.75, 8.85],
    [3.2, 8.4],
    [3.4, 7.6],
    [3.475, 0],
    [3.45, -1.5],
]
P.part(
    "mod_stick",
    "Mod stick: tilting lever on a drum",
    "lever",
    dict(w=V(6.95, "x 68.6 to 75.5"), d=T(7.2, "7.0 to 7.3", 0.2), h=V(9.0, "22.9 - 13.89")),
    look=dict(type="joystick", style="lever", cap_color="#e13f06"),
    dims=dict(
        opening_w=T(16.0),
        opening_d=T(8.0),
        opening_corner_r=est(0.1, "sharp corners in the picture", 0.1),
        drum_r=est(8.2, "only the upper part of the drum shows in the opening", 1.5),
        top_corner_r=V(1.2, tol=0.3),
        plan_corner_r=photo(1.1, "OFF+HERO", "upright edges are round too", 0.3),
        ledge_w=T(0.95, "light side ledges left and right in the opening"),
    ),
    profile=sol(
        "top face of the unit",
        "FRONT+TOP+LEFT",
        [
            dict(pts=stick, d=7.1, within=dict(box=[7.0, 7.1, 12.0], r=1.1, at=[0, 0, -2.0])),
            dict(cyl=[16.4, 7.5], at=[0, -3.75, -8.6], axis=[0, 1, 0], within=dict(box=[17.0, 8.0, 9.0], at=[0, 0, -8.8])),
            dict(box=[14.15, 7.9, 0.3], at=[0, 0, -9.0], colour="#101010"),
        ]
        + [dict(box=[0.95, 7.95, 0.8], at=[s * 7.5, 0, -1.4], colour=SHELL) for s in (-1, 1)],
        0.2,
    ),
    material=ABS,
    colour="#e13f06",
    finish="satin orange, fine grain",
    detail=[
        "An upright lever that grows out of a drum lying along y; the drum fills the opening like a thumb wheel.",
        "Tilts left (-) and right (+) and springs back to the middle.",
    ],
    motion=dict(
        kind="tilt",
        axis="y",
        spring_back=True,
        range_deg=est(50, "about 25 to each side until the drum end shows; not stated by the maker", 20),
    ),
    printed="- MOD + above it",
    refs=[
        ("TOP", "plan and opening"),
        ("FRONT", "side outline"),
        ("LEFT", "height"),
        ("HERO", "from an angle"),
        ("FR", "real photo"),
        ("GUIDE", "name: mod stick"),
    ],
    build=[
        "Lever 6.95 x 7.1, 9.0 high, upper corners r 1.2.",
        "Upper part of a drum r 8.2 with its axis along y, 8.6 below the face; end it inside the case.",
        "Opening 16 x 8 with a narrow grey ledge at both ends.",
    ],
    unknown=["radius and centre of the drum", "tilt angle"],
)
P.part(
    "force_pad",
    "Force pad",
    "pad",
    dict(
        dia=T(15.62),
        h=est(0.6, "outline fits 0.3 at its outer edge on the angled maker picture, the rim is rounded and a little higher", 0.3),
    ),
    look=dict(type="performance_pad", style="unlit rubber_grey", cap_color="#adaaab"),
    dims=dict(
        opening_dia=T(16.0), dish_dia=T(13.4, tol=0.4), dish_depth=est(0.45, "soft shading of a shallow bowl", 0.25), gap=T(0.2)
    ),
    profile=sol(
        "top face of the unit",
        "TOP+HERO",
        [
            dict(
                rz=[
                    [0, -1.4],
                    [7.9, -1.4],
                    [7.9, -1.1],
                    [7.81, -1.1],
                    [7.81, 0.3],
                    [7.7, 0.5],
                    [7.45, 0.6],
                    [7.1, 0.58],
                    [6.7, 0.46],
                    [5.5, 0.31],
                    [4.0, 0.2],
                    [2.0, 0.16],
                    [0, 0.15],
                ]
            )
        ],
        0.3,
        "est",
    ),
    material="silicone rubber (est)",
    colour="#adaaab",
    finish="matt, soft, light grey",
    detail=["Round pad with a raised soft rim and a shallow bowl. Pressing harder gives more effect (maker)."],
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "force sensor, hardly moves", 0.2)),
    refs=[
        ("TOP", "plan and shading"),
        ("HERO", "rim from an angle"),
        ("FR", "real photo"),
        ("CLOSE", "real photo"),
        ("GUIDE", "name: force pad"),
    ],
    build=["Disc 15.62 in an opening of 16.0.", "Raise the rim 0.6, sink the bowl 0.45 below it."],
    unknown=["exact height of the rim"],
)
DX, DY = 72.075, 80.065
lcd = [
    dict(box=[13.0, 0.12, 0.01], at=[0, -11.2, 0.81], colour="#ff5a1a", glow=1.0),
    dict(box=[13.0, 0.12, 0.01], at=[0, 11.2, 0.81], colour="#ff5a1a", glow=1.0),
]
for s, n in ((-1, 9), (1, 7)):
    lcd += [
        dict(
            box=[2.4, 0.8, 0.01],
            at=[s * 4.6, 9.8 - 1.25 * k, 0.81],
            colour="#ff5a1a" if k < n else "#331208",
            glow=1.0 if k < n else 0.2,
        )
        for k in range(14)
    ]
lcd += [
    dict(box=[4.2, 0.35, 0.01], at=[0, y, 0.81], colour=c, glow=1.0)
    for y, c in ((-6.5, "#ffb08a"), (0, "#4a7bff"), (6.5, "#ffb08a"))
]
P.part(
    "display_glass",
    "Display",
    "display",
    dict(w=T(15.9), d=T(31.86), h=est(0.8, "usual cover glass", 0.4)),
    look=dict(type="display", style="lcd", accent="#ff5a1a"),
    dims=dict(
        opening_w=T(16.01, "x 64.07 to 80.08"),
        opening_d=T(31.97, "y 64.08 to 96.05"),
        opening_corner_r=T(0.9),
        corner_r=T(0.85),
        sunk=est(0.2, "a thin shadow along the rear and left edge", 0.1),
        bevel=T(0.3),
        active_w=T(13.2, "x 65.6 to 78.8", 0.3),
        active_d=T(28.9, "y 65.7 to 94.6", 0.3),
    ),
    profile=sol("its underside", "TOP", [dict(inset=[[0, 0], [0, 0.6], [0.2, 0.8]], w=15.9, d=31.86, r=0.85), *lcd]),
    material="clear plastic or glass over a colour LCD (maker: high resolution custom LCD)",
    colour="#07060b",
    finish="glossy black; picture in orange, some blue and white",
    light=dict(colour="#ff5a1a", off="#07060b", also=["#4a7bff", "#ffffff"], where="active area"),
    detail=[
        "Portrait format. Off = plain glossy black.",
        "The bars in the test build are our own generic drawing: two level columns. Never copy the maker's screens.",
    ],
    refs=[
        ("TOP", "outline"),
        ("OFF", "switched off"),
        ("LCD1", "switched on, close"),
        ("LCD2", "switched on, close"),
        ("LCD3", "switched on, close"),
        ("PAGE", "words on the display"),
    ],
    build=["Opening 16.01 x 31.97, r 0.9.", "Glass a hair below the top face with a 0.2 to 0.3 bevel."],
    unknown=["number of pixels", "type of the panel"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------
P.place("bottom_shell", "case.bottom", Wf / 2, Df / 2, Z0)
P.place("top_shell", "case.top", Wf / 2, Df / 2, R(SEAM), parent="case.bottom")
P.place("top_face", "case.top_face", Wf / 2, Df / 2, Hf - TW, parent="case.top")
P.place(
    "gloss_fields",
    "case.gloss",
    Wf / 2,
    Df / 2,
    Z0 - 0.02,
    parent="case.bottom",
    note="own outlines are given from the middle of the unit",
)
P.place("label_strip", "case.label_strip", Wf / 2, B(60.0), Z0 + 0.45, parent="case.bottom")
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"case.foot_{i + 1}", B(x), B(y), 0, parent="case.bottom")
for i, (x, y) in enumerate(SCREWS):
    P.place("case_screw", f"case.screw_{i + 1}", B(x), B(y), Z0, face="bottom", parent="case.bottom")
P.place("brand_cover", "case.brand_cover", T(44.01), T(32.0), Hf, parent="case.top_face")
P.place("block_output", "rear.block_output", R(CX_OUT), T(BD / 2), R(SEAM), parent="case.top")
P.place("block_input", "rear.block_input", R(32.08), T(BD / 2), R(SEAM), parent="case.top")
P.place("block_usb", "rear.block_usb", R(CX_USB), T(BD / 2), R(SEAM), parent="case.top")
for i, y in enumerate(PEG_Y):
    P.place("peg_socket", f"left.peg_{i + 1}", 0, L(y), L(PEG_Z), face="left", parent="case.top")
    P.place(
        "peg_socket",
        f"right.peg_{i + 1}",
        Wf,
        A(y, "same place as on the left; checked on the angled pictures"),
        A(PEG_Z),
        face="right",
        parent="case.top",
    )
for i, x in enumerate((4, 28, 60, 84)):
    for j, y in enumerate((12, 52)):
        P.place("stud", f"under_cover.stud_{i + 1}{'ab'[j]}", U(x), U(y), Hf, parent="case.top_face")
P.place("battery_well", "under_cover.battery_well", U(44.2), U(36.1), Hf - 9.4, parent="case.top_face")
P.place("battery_clip", "under_cover.clip_rear", U(44.2), U(23.6), Hf - TW, parent="case.top_face")
P.place("battery_clip", "under_cover.clip_front", U(44.2), U(48.9), Hf - TW, parent="case.top_face")
P.place("aaa_cell", "under_cover.cell_rear", U(22.1), U(30.85), Hf - 3.4, axis=(1, 0, 0), parent="under_cover.battery_well")
P.place("aaa_cell", "under_cover.cell_front", U(22.1), U(41.35), Hf - 3.4, axis=(1, 0, 0), parent="under_cover.battery_well")
P.place("system_tab", "under_cover.system_button", U(76.1), U(51.0), Hf - 1.4, parent="case.top_face")

P.place("power_slot", "power.slot", T(76.1), T(3.98), Hf - 1.6, parent="case.top_face")
P.put("power_knob", "power.switch", (T(78.6), T(3.98)), "power", "Power switch, right = on")
CH = ((16.04, "ch1", "channel 1"), (40.05, "ch2", "channel 2"))
for x, c, n in CH:
    for part, y, word in (
        ("knob_gain", 72.04, "GAIN"),
        ("knob_high", 96.06, "HIGH"),
        ("knob_mid", 120.03, "MID"),
        ("knob_low", 144.08, "LOW"),
    ):
        P.put(part, f"{c}.{word.lower()}", (T(x), T(y)), n, f"{word.capitalize()}, {n}", label=word)
    P.put("key_cue", f"{c}.cue", (T(x - 0.03), T(164.05)), n, f"Cue key, {n}", label="CUE")
    P.place("slot_floor", f"{c}.slot", T(x), T((SL0 + SL1) / 2), Hf - 3.4, parent="case.top_face")
    P.put(
        "fader_cap",
        f"{c}.fader",
        (T(x), T(192.05)),
        n,
        f"Fader, {n}",
        slot=dict(x=T(x), y0=T(SL0), y1=T(SL1), w=T(2.21)),
        travel_y=[177.2, 206.9],
    )
    P.put("key_fx", f"{c}.fx", (T(x), T(220.05)), n, f"FX key, {n}", label="FX")
P.put("display_glass", "display", (T(DX), T(DY)), "main", "Display", z_base=Hf - 1.0)
P.put("force_pad", "fx.force_pad", (T(72.1), T(120.02)), "effects", "Force pad")
P.put("knob_volume", "main.volume", (T(72.1), T(144.04)), "main", "Main volume", label="VOLUME")
P.put("mod_stick", "fx.mod_stick", (T(SX), T(SY)), "effects", "Mod stick, - left, + right", label="MOD")
P.put("knob_phones", "cue.phones", (T(72.1), T(200.05)), "cue", "Phones volume", label="PHONES")
P.put("key_select", "main.select", (T(72.1), T(220.05)), "main", "Select key", label="SELECT")
P.put("jack_35", "rear.output", (R(11.81), R(JZ)), "rear", "Main output, 3.5 mm stereo", face="rear")
P.put("jack_35", "rear.aux", (R(24.29), R(JZ)), "rear", "Aux input, 3.5 mm stereo", face="rear")
P.put("jack_35", "rear.ch1", (R(32.25), R(JZ)), "rear", "Input channel 1, 3.5 mm stereo", face="rear")
P.put("jack_35", "rear.ch2", (R(40.23), R(JZ)), "rear", "Input channel 2, 3.5 mm stereo", face="rear")
P.put("usb_c", "rear.usb", (R(55.98), R(7.96)), "rear", "USB-C", face="rear")
P.put("jack_35", "front.cue", (V(CUE_X), V(CUE_Z)), "front", "Cue / headphone output, 3.5 mm stereo", face="front")

# ---- 5. printing -----------------------------------------------------------------------------------------------------
FONT = "plain wide grotesque capitals, medium weight"
GLYPHS = json.load(
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "glyphs.json"))
)  # letter shapes of the maker's vector drawing, laid on the boxes read in the photo
txt = lambda t, r, color=INK, **kw: P.text(
    t,
    r,
    "TOP",
    color=color,
    font=FONT,
    glyph_outlines=GLYPHS[",".join(f"{q:g}" for q in r)],
    glyph_rule="closed outlines in mm on the plan, filled even-odd (inner outlines are holes); draw these, not a font",
    **kw,
)
up = dict(level=CT)
txt("OUTPUT", [2.72, 3.05, 13.36, 5.09], **up)
txt("AUX", [21.14, 3.05, 26.69, 5.09], "#fff1e3", **up)
txt("CH1", [30.76, 1.02, 33.35, 2.13], "#ffe5c2", **up)
txt("CH2", [38.44, 1.02, 41.77, 2.13], "#ffe8c6", **up)
txt("INPUT", [32.33, 3.05, 40.48, 5.09], "#fff4e3", **up)
txt("USB", [53.34, 3.05, 58.89, 5.09], "#fbfafc", **up)
txt("K.O.", [8.46, 16.47, 22.99, 23.51], **up)
P.print("printed_line", [23.26, 18.14, 27.52, 18.51], "TOP", color=INK, **up)
txt("SIDEKICK", [29.0, 16.56, 50.66, 20.17], **up)
KANA = [
    [
        [21.12, 27.18],
        [22.17, 27.18],
        [22.17, 27.61],
        [21.12, 27.61],
        [21.12, 27.91],
        [21.1, 28.32],
        [21.04, 28.69],
        [20.94, 29.03],
        [20.8, 29.34],
        [20.58, 29.67],
        [20.31, 29.97],
        [19.98, 30.22],
        [19.6, 30.45],
        [19.4, 30.54],
        [19.22, 30.16],
        [19.41, 30.06],
        [19.74, 29.87],
        [20.02, 29.66],
        [20.25, 29.41],
        [20.43, 29.14],
        [20.54, 28.88],
        [20.63, 28.59],
        [20.67, 28.26],
        [20.69, 27.91],
        [20.69, 27.61],
        [19.14, 27.61],
        [19.14, 28.87],
        [18.71, 28.87],
        [18.71, 27.61],
        [17.7, 27.61],
        [17.7, 27.18],
        [18.71, 27.18],
        [18.71, 26.08],
        [19.14, 26.08],
        [19.14, 27.18],
        [20.69, 27.18],
        [20.69, 26.01],
        [21.12, 26.01],
        [21.12, 27.18],
    ],
    [[23.29, 27.95], [27.52, 27.95], [27.52, 28.38], [23.29, 28.38]],
    [
        [16.71, 28.19],
        [14.83, 28.43],
        [14.71, 27.39],
        [16.24, 27.19],
        [16.18, 26.76],
        [14.66, 26.96],
        [14.55, 26.0],
        [14.13, 26.05],
        [14.24, 27.01],
        [12.68, 27.22],
        [12.73, 27.64],
        [14.29, 27.44],
        [14.41, 28.49],
        [12.53, 28.73],
        [12.58, 29.15],
        [14.46, 28.91],
        [14.64, 30.45],
        [15.06, 30.4],
        [14.88, 28.86],
        [16.76, 28.62],
        [16.71, 28.19],
    ],
    [
        [11.42, 26.68],
        [10.84, 26.49],
        [10.1, 26.32],
        [9.35, 26.19],
        [8.73, 26.12],
        [8.7, 26.55],
        [9.29, 26.62],
        [10.0, 26.74],
        [10.7, 26.9],
        [11.25, 27.08],
        [11.42, 26.68],
    ],
    [
        [8.27, 29.66],
        [8.95, 29.74],
        [9.85, 29.91],
        [10.72, 30.14],
        [11.33, 30.38],
        [11.55, 30.0],
        [10.85, 29.73],
        [9.91, 29.48],
        [8.97, 29.31],
        [8.28, 29.23],
        [8.27, 29.66],
    ],
    [
        [11.19, 28.19],
        [10.63, 28.01],
        [9.97, 27.86],
        [9.31, 27.75],
        [8.73, 27.68],
        [8.7, 28.11],
        [9.26, 28.17],
        [9.89, 28.28],
        [10.51, 28.43],
        [11.03, 28.59],
        [11.19, 28.19],
    ],
]
P.print(
    "printed_icon",
    [8.27, 26.0, 27.52, 30.54],
    "TOP",
    color="#f14b20",
    icon="the word ミキサー (mixer) in thin katakana",
    outlines=KANA,
    **up,
)
txt("2 CH STEREO MIXER", [8.46, 50.25, 56.12, 53.86], **up)
for w, a, b in (
    ("GAIN", [12.99, 59.13, 19.1, 61.08], [37.05, 59.13, 43.07, 61.08]),
    ("HIGH", [13.18, 83.19, 19.01, 85.14], [37.15, 83.19, 42.98, 85.14]),
    ("MID", [13.92, 107.16, 18.18, 109.2], [37.98, 107.16, 42.24, 109.2]),
    ("LOW", [13.46, 131.22, 18.64, 133.17], [37.52, 131.22, 42.7, 133.17]),
):
    txt(w, a), txt(w, b)
txt("VOLUME", [66.67, 131.22, 77.59, 133.17])
txt("PHONES", [66.85, 187.21, 77.4, 189.25])
LIGHT = "#fff2f1"
P.print("printed_line", [66.02, 156.02, 67.5, 156.3], "TOP", color=LIGHT)
txt("MOD", [69.44, 155.19, 74.9, 157.23], LIGHT)
P.print(
    "printed_lines",
    [76.57, 155.38, 78.14, 156.95],
    "TOP",
    color=LIGHT,
    line_mm=0.28,
    points=[[76.57, 156.16, 78.14, 156.16], [77.355, 155.38, 77.355, 156.95]],
)
P.print(
    "printed_lines",
    [59.91, 120.12, 63.15, 164.35],
    "TOP",
    color="#f5f3f5",
    line_mm=0.18,
    points=[[60.0, 120.17, 63.15, 120.17], [60.0, 120.17, 60.0, 164.22], [60.0, 164.22, 63.15, 164.22]],
    what="bracket that ties the force pad to the mod stick",
)
txt("1", [10.68, 174.9, 10.96, 178.42], what="channel number, a plain upright bar")
txt("2", [32.61, 174.9, 35.48, 178.42], what="channel number")
P.print(
    "printed_lines",
    [9.01, 192.12, 47.14, 192.39],
    "TOP",
    color=INK,
    line_mm=0.2,
    points=[
        [9.01, 192.22, 11.51, 192.22],
        [20.21, 192.24, 23.08, 192.24],
        [33.07, 192.22, 35.67, 192.22],
        [44.27, 192.24, 47.14, 192.24],
    ],
    what="middle of the fader travel, left and right of each slot",
)
txt("CUE", [13.18, 163.06, 18.27, 165.0], "#f0f0f0", on="ch1.cue", level=1.45)
txt("CUE", [37.24, 163.06, 42.33, 165.0], "#f0f0f0", on="ch2.cue", level=1.45)
txt("FX", [14.57, 218.95, 17.8, 220.99], "#f3f3f2", on="ch1.fx", level=1.45)
txt("FX", [38.63, 218.95, 41.87, 220.99], "#f3f3f2", on="ch2.fx", level=1.45)
txt("SELECT", [67.13, 218.95, 77.22, 220.9], "#eae8e9", on="main.select", level=1.45)
ENG = "#858384"  # engraved, tone on tone
note = "engraved into the top face under the brand cover, tone on tone"
for (x, y), plus in (((12.4, 30.8), 0), ((12.3, 41.8), 0), ((76.3, 30.4), 1), ((76.2, 41.3), 1)):
    P.print(
        "printed_icon",
        [x - 2.4, y - 2.4, x + 2.4, y + 2.4],
        "BAT",
        color=ENG,
        icon="plus in a disc" if plus else "minus in a disc",
        line_mm=0.25,
        note=note,
        outlines=[
            arc(x, y, 2.4, 0, 345, 23),
            [[x - 1.2, y - 0.12], [x + 1.2, y - 0.12], [x + 1.2, y + 0.12], [x - 1.2, y + 0.12]],
        ]
        + ([[[x - 0.12, y - 1.2], [x + 0.12, y - 1.2], [x + 0.12, y + 1.2], [x - 0.12, y + 1.2]]] if plus else []),
    )
P.print(
    "printed_icon",
    [65.9, 48.6, 71.2, 51.4],
    "BAT",
    color=ENG,
    icon="battery",
    line_mm=0.25,
    note=note,
    outlines=[[[65.9, 48.6], [70.6, 48.6], [70.6, 51.4], [65.9, 51.4]], [[70.6, 49.5], [71.2, 49.5], [71.2, 50.5], [70.6, 50.5]]],
)
P.print(
    "printed_icon",
    [30.4, 7.25, 34.1, 10.7],
    "LEFT",
    face="left",
    color="#969495",
    icon="arrow up: lift the cover here (engraved, filled shape)",
    outlines=[[[32.25, 10.7], [34.1, 8.85], [33.0, 8.85], [33.0, 7.25], [31.5, 7.25], [31.5, 8.85], [30.4, 8.85]]],
)
P.print(
    "printed_icon",
    [35.6, 7.16, 43.6, 11.2],
    "LEFT",
    face="left",
    color="#969495",
    icon="battery with X2 inside (engraved, filled shape)",
    outlines=[[[35.6, 7.16], [43.0, 7.16], [43.0, 11.2], [35.6, 11.2]], [[43.0, 8.4], [43.6, 8.4], [43.6, 9.95], [43.0, 9.95]]],
)
P.text("X2", [37.4, 8.2, 41.2, 10.2], "LEFT", face="left", color="#a6a4a5", how="letters left standing in the engraved battery")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------
P.extra["underside_prints"] = dict(
    how_to_read="x and y as on the top (x from the left edge, y from the rear edge, seen through the unit from above); letters are upright for someone who looks at the underside with the rear edge up; x = 0 is then at that viewer's right",
    source="UNDER",
    tol_mm=0.5,
    prints=[
        dict(text="EP SERIES", rect=[60, 58.1, 79, 62.3], how="raised 0.21, colour of the strip"),
        dict(text="(one word, about eight letters, unreadable)", rect=[11.1, 57.15, 17.0, 58.05], color="#e9dfd6"),
        dict(text=["TE032", "AS101"], rect=[8.6, 58.65, 17.0, 62.05], how="dark letters in ten white boxes", color="#e9dfd6"),
        dict(text="MADE IN SPAIN", rect=[8.6, 62.5, 17.0, 63.4], color="#e9dfd6"),
        dict(text=None, what="square code, leave blank", rect=[18.7, 57.2, 24.9, 63.4]),
        dict(text="PH 00", what="screwdriver sign, engraved", rect=[58.8, 34.1, 79.5, 37.9]),
    ],
)
P.gaps = [
    "right: no straight picture of the right side was found; the maker's angled picture and a press photo show it. It has the same five peg holes and no engraving and no finger recess.",
    "inside: no picture of an opened unit was found; walls, posts, pots and boards are estimates or left out.",
    "The battery cover is not on the back: the cells lie under the light brand cover on the top. The back is one closed shell with four screws.",
    "The straight maker picture and the maker's vector drawing of the guide agree: after one common shift every printed word lies within 0.35 mm in both.",
    "Underside and the parts under the brand cover were read from one photo each (0.5 mm).",
    "The maker's picture of the left side leaves out the keys and the flange of the PHONES knob; the front picture, the top picture and real photos show them. The fader stands at y 199.6 in it.",
    "The first word of the white print on the underside is too small to read in the only photo.",
]
P.brief = dict(
    summary="Slim two-channel pocket mixer in portrait format, 88 wide x 240 deep x 16 mm, in the light grey, white, orange and black plastic of the maker's EP series; everything sits on an 8 mm grid.",
    start_from="No measured device shares its shapes. The TX-6 of the same maker is a metal unit; nothing was taken over from it but the standard sockets.",
    lettering="Every word has glyph_outlines: the true letter shapes. Draw those; the check build in Blender uses a stand-in font.",
    new_shapes=[
        "knob with a wide flange, thin neck, grey shaft and coloured top",
        "round fader cap made like the knobs",
        "lever on a drum (mod stick)",
        "coloured socket blocks that wrap the rear edge",
        "brand cover that is the battery lid",
        "peg holes in both sides",
        "polished fields with 8 mm squares on the underside",
    ],
)
P.play = [
    "GAIN, HIGH, MID, LOW: level and equaliser of each channel.",
    "CUE keys: send a channel to the headphones.",
    "Faders: level of each channel, up = louder.",
    "FX keys: send a channel to the effect.",
    "Force pad: press harder for more effect.",
    "Mod stick: tilt left or right to change the effect; it springs back.",
    "VOLUME: main output. PHONES: headphones.",
    "SELECT: choose what the display shows.",
    "Power switch at the rear right: right = on.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", "layout on the maker's picture from above")
for key_, file in (("HERO", "work/cam-hero.json"), ("OFF", "work/cam-off.json"), ("FR", "work/cam-fr.json")):
    if os.path.exists(f"{P.raw}/{file}"):
        P.camera_file(key_, file)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
