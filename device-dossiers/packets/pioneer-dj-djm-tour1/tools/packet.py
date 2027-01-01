"""DJM-TOUR1 packet. Run:  python3 tools/packet.py   (needs the measuring kit and the private raw folder; see sources.json)

Places: x from the left end, y from the rear edge of the panel (= the socket wall) toward the player, z above the desk, h square to the
sloping panel. The two legs with the display hinge stand behind that wall: their y is negative (down to -53.4).
The manual's top drawing looks square onto the panel: its y runs along the slope, y in plan = drawing * cos(5.07 degrees).
The display turns about one axis (y -26.1, z 142.05). Its own places are (u, v): u from the axis along the face, v behind the face. It is
given in the pose of the maker's angle render HERO: face 58.5 degrees up from level.
Case pieces are given as solids in coordinates of the whole unit: x and y from its middle, heights from the desk."""

import json, math, os, re, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-djm-tour1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/DJM-TOUR1_DRI1347B_manual.pdf"
P.source(
    "M8",
    MAN,
    page=8,
    title="Operating instructions p.8: control panel drawing, looks square onto the sloping panel",
    tag="drw",
    tol=0.15,
)
P.source("M6", MAN, page=6, title="Operating instructions p.6: rear view drawing with the display up", tag="drw", tol=0.2)
for n, t in (
    (7, "names of the rear terminals"),
    (9, "names of the controls"),
    (10, "names of the controls, display screen"),
    (15, "connections, inputs"),
    (16, "connections, outputs"),
    (18, "display shade, booth, fader curves"),
):
    P.source(f"M{n}", MAN, page=n, title=f"Operating instructions p.{n}: {t}")
P.source(
    "TP",
    url="https://www.digitaldjtips.com/reviews/pioneer-dj-djm-tour1/",
    title="Review with the maker figures: size with the display closed, weight, month of launch",
)
for k, f, t in (
    ("FLAT", "pioneerdj_djm-tour1_1.png", "Maker render, straight onto the panel, display up"),
    ("HERO", "pioneerdj_djm-tour1_2.png", "Maker render, front right angle, display up, 4674 x 4893 px"),
    ("REAR", "pioneerdj_djm-tour1_3.png", "Maker render, straight rear view"),
    ("SIDE", "pioneerdj_djm-tour1_4.png", "Maker render, straight right side with six poses of the display, 2.492 px per mm"),
    ("SET1", "pioneerdj_djm-tour1_5.png", "Maker render, set with four CDJ-TOUR1 from above"),
    ("C_SEND", "microcms-assets_461699CD-EB2A-4FB5-B4F7-073639D679C9.jpg", "Maker close-up, SEND and RETURN jacks"),
    ("C_FX", "microcms-assets_4233DF43-5611-49EF-A0DA-AE3323BC0FD5.jpg", "Maker close-up, BEAT FX display and X-PAD"),
    ("C_AUX", "microcms-assets_774EDA26-75C3-4C4D-81CF-29E79E4E11C5.jpg", "Maker close-up, AUX combo sockets"),
    ("C_COL", "microcms-assets_F7C3174B-11DD-4CB0-B8B0-D613574BF7AB.jpg", "Maker close-up, SOUND COLOR FX and LINK CUE"),
    ("C_HP2", "microcms-assets_EE4C4458-14BA-47B0-A2F3-92B9BCEA3481.jpg", "Maker close-up, BEAT FX and second headphones"),
    ("C_DIG", "microcms-assets_8DFA62F8-8842-40C6-A26C-D81A7E68F225.jpg", "Maker close-up, WORD CLOCK and digital sockets"),
    ("C_POW", "microcms-assets_C2A0608B-A27B-4B0A-82A0-03BD9FC14A43.jpg", "Maker close-up, POWER switch and AC inlet"),
    ("C_REAR", "microcms-assets_7182E084-55EB-4E34-907C-8D9E10B071A0.jpg", "Maker close-up, rear sockets"),
    ("U_FRONT", "marktplaats_711249d3-80c5-45ae-9332-08336b573d0c.jpg", "Used unit from the front above, display up"),
    ("U_SET", "marktplaats_48030fbe-9ad2-4288-a013-78540137696f.jpg", "Used unit between two CDJ-TOUR1"),
    ("U_CLOSED", "marktplaats_c03f8127-9c9e-4b3c-950f-abc0ba8a9720.jpg", "Used unit with the display closed, from above"),
    ("U_ANGLE", "marktplaats_9e6ab7f0-bdf2-4d6b-846e-8272c26bb83e.jpg", "Used set at an angle"),
):
    P.source(k, "photo/" + f, title=t)

# ---- frame and helpers ---------------------------------------------------------------------------------------------------
LEAN = 5.07
CO, SI = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
Z0 = 122.95


def pl(y):
    return round(float(y) * CO, 2)  # drawing (along the panel) -> plan


def sv(v, how="outline of the straight side render", tol=0.4):
    return photo(v, "SIDE", how, tol)


P.slope(
    [(0, sv(Z0)), (391.6, sv(88.3))],
    "SIDE",
    "straight side render: upper edge of the black panel sheet, 5.07 degrees; both solved places of printed words agree",
)
W, D, H, FOOT = pub(445, "TP"), sv(397.3, "socket wall to the front wall"), sv(Z0), sv(2.8, "desk to the underside")
HX, HY = 222.5, 397.3 / 2
T, R = P.drawing("work/top.json", "M8", along=True), P.drawing("work/rear.json", "M6")
m = lambda v, how=None, tol=0.15: drw(v, "M8", how, tol)
r = lambda v, how=None, tol=0.2: drw(v, "M6", how, tol)
hs = lambda v, how="read in the solved angle render", tol=0.5: photo(v, "HERO", how, tol)
top = lambda y: Z0 - y * SI / CO


def at(x, y, tol=0.12):
    return (m(x, "middle", tol), m(pl(y), "middle, turned into plan", tol))


X, Y = lambda x: round(float(x) - HX, 2), lambda y: round(float(y) - HY, 2)
XZ, YZ, XY = lambda L: [[X(a), b] for a, b in L], lambda L: [[Y(a), b] for a, b in L], lambda L: [[X(a), Y(b)] for a, b in L]
BACK = [0, -1, 0]


def solids(*q, src, tol=0.3, c="drw", **kw):
    return dict(kind="solids", solids=[s for s in q if s], c=c, src=src, tol=tol, **kw)


def flank(L, x0, x1, **k):
    return dict(dict(pts=YZ(L), d=round(x1 - x0, 2), turn=90, at=[X((x0 + x1) / 2), 0, 0]), **k)


def block(x0, x1, y0, y1, z0, z1, rr=0, **k):
    return dict(
        dict(box=[round(x1 - x0, 2), round(y1 - y0, 2), round(z1 - z0, 2)], r=rr, at=[X((x0 + x1) / 2), Y((y0 + y1) / 2), z0]),
        **k,
    )


def around(n, q, first=0):
    return [(q * math.sin(math.radians(first + 360 * k / n)), -q * math.cos(math.radians(first + 360 * k / n))) for k in range(n)]


BUILD = dict(
    screw_panel=["Turn the sunk ring and the head, cut the cross."],
    display_face=["Flat sheet 0.5 mm thick with one rectangular opening."],
    lcd=["Flat rectangle with the picture of the screen as an image."],
    screw_display=["Turn the wide sink with the head in it, cut the cross."],
    key_unlock=["Rounded block with upright ribs."],
    lamp_talkover=["Turn the small dome."],
    hinge_cap=["Turn the ring with its cone."],
    leg_cover=["Flat plate 46.4 x 71.5 mm with small round corners."],
    foot=["Turn the outline."],
    floor_rail=["Two flat strips; only the edge is known."],
    fx_glass=["Pull the end outline across; sink the field of the two displays."],
    fx_lcd=["Flat rectangle with the signs as an image."],
    x_pad=["Frame with a sunk black field; lay the dotted boxes and the bar on it."],
    fader_slot=["Dark strip below the slot."],
    combo_aux=["Turn the ring, bore three pin holes and the jack."],
    combo_mic=["Turn the ring, bore three pin holes and the jack."],
    screw_socket=["Turn the head, cut the cross."],
    screw_case=["Turn the sunk ring and the head, cut the cross."],
    screw_rear=["Turn the head, cut the cross."],
    screw_leg=["Turn ring and head, cut the cross."],
    cable_eye=["Bent strip with a notch."],
    wing_left=["Pull the end outline 31 mm wide, cut the outer corner."],
    wing_right=["Mirror the left shoulder."],
)
_part = P.part


def part(id, *a, **k):
    if not k.get("build"):
        k["build"] = BUILD.get(id) or (
            ["Rounded flat lens, letters printed on it."]
            if id.startswith("lamp")
            else (
                ["Black slot with a row of rounded lenses."]
                if id.startswith("meter")
                else ["Build it from the outlines in the profile; sizes stand beside them."]
            )
        )
    return _part(id, *a, **k)


P.part = part
TOPB, WALL = "height 0 = panel", "height 0 = wall"
BLK, INK, LEG, SHEET = "#1c1c1e", "#0a0a0b", "#ececec", "#19191b"
TACT = dict(kind="press", axis="z", travel_mm=est(0.5, "usual tact switch", 0.3))
# display pose
TH = 58.5
CT, ST = math.cos(math.radians(TH)), math.sin(math.radians(TH))
PY, PZ = -26.1, 142.05


def D3(u, v):
    return [round(PY - u * CT - v * ST, 2), round(PZ + u * ST - v * CT, 2)]  # (u, v) of the display -> (y, z) of the unit


def dflank(L, x0, x1, **k):
    return flank([D3(*q) for q in L], x0, x1, **k)


NORM = [0, round(ST, 5), round(CT, 5)]  # out of the face toward the player


def dbox(x0, x1, u0, u1, v0, v1, rr=0, **k):  # a box on the display, v0 (front) .. v1 (back)
    y, z = D3((u0 + u1) / 2, v1)
    return dict(
        dict(box=[round(x1 - x0, 2), round(u1 - u0, 2), round(v1 - v0, 2)], r=rr, at=[X((x0 + x1) / 2), Y(y), z], axis=NORM), **k
    )


def dcyl(x, u, v0, v1, dia, **k):
    y, z = D3(u, v1)
    return dict(dict(cyl=[dia, round(v1 - v0, 2)], at=[X(x), Y(y), z], axis=NORM), **k)


# ---- unit ----------------------------------------------------------------------------------------------------------------
P.identity = dict(
    brand="Pioneer DJ",
    model="DJM-TOUR1",
    maker="Pioneer DJ Corporation, later AlphaTheta",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=pub(2016, "TP", "launched in August 2016"),
    status="discontinued",
    naming='Show as "in the style of a four-channel tour mixer with a folding display"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.5, "edges look sharp", 0.4),
    published=dict(
        width_mm=pub(445, "TP"),
        depth_mm=pub(451, "TP", "legs with the hinge to the front wall"),
        height_mm=pub(179, "TP", "display closed"),
        weight_kg=pub(16.1, "TP"),
    ),
    measured=dict(
        overall_depth_mm=sv(450.7, "rear of the legs (y -53.4) to the front wall"),
        overall_height_closed_mm=sv(178.6, "desk to the back of the closed display"),
        overall_height_here_mm=hs(379.2, "display at 58.5 degrees", 3),
        panel_lean_deg=sv(5.07, "black edge of the panel", 0.1),
        display=dict(
            axis_y=sv(PY, "middle of the washer on the hinge"),
            axis_z=sv(PZ, "middle of the washer on the hinge"),
            pose_deg=hs(58.5, "face up from level, from the corners of face, frame and screen", 1.0),
            closed_pose_deg=sv(0, "face down, level", 0.3),
            widest_pose_deg=sv(172, "folded to the rear, last of six drawn poses", 1),
        ),
    ),
    feet=dict(
        count=4,
        dia_mm=18,
        centres_mm=[[91, 25.5], [354, 25.5], [91, 363.6], [354, 363.6]],
        note="x of the rear pair from the rear drawing, y of both pairs from the side render; x of the front pair taken from the rear pair (est)",
    ),
    engine=dict(body_color=BLK, face_color="#17171a", top_color=SHEET, legend_color=LEG, top_roughness=0.5, top_metalness=0.35),
    modules=[
        dict(id="aux", x=[0, 58.1], finish="satin black metal", color=SHEET),
        dict(id="mic_headphones", x=[58.1, 115.1], finish="satin black metal", color=SHEET),
        dict(id="channels", x=[115.1, 289.9], finish="satin black metal", color=SHEET),
        dict(id="master", x=[289.9, 321.4], finish="satin black metal", color=SHEET),
        dict(id="beat_fx", x=[321.4, 386.9], finish="satin black metal", color=SHEET),
        dict(id="second_headphones", x=[386.9, 445], finish="satin black metal", color=SHEET),
    ],
)
P.materials = [
    dict(
        part="panel sheets",
        material="aluminium sheet (est)",
        finish="satin black, fine grain, white print",
        color=SHEET,
        src="HERO+U_FRONT",
    ),
    dict(
        part="upper case, base, legs",
        material="steel sheet, painted (est)",
        finish="matt black paint",
        color=BLK,
        src="HERO+SIDE",
    ),
    dict(part="display housing", material="plastic (est)", finish="satin black; gloss face", color="#101012", src="HERO+FLAT"),
    dict(part="CUE keys", material="milky clear plastic", finish="lit orange", color="#ffb01e", src="HERO"),
    dict(part="COLOR knobs", material="plastic with a metal coat (est)", finish="bright silver", color="#c9cbcf", src="HERO"),
]
P.specs = dict(
    weight_kg=16.1,
    display="13-inch class colour touch LCD that folds down over the panel (window measured about 296 x 168 mm)",
    channels="4 channels plus AUX, 2 microphones, RETURN",
    outputs="MASTER1 XLR, MASTER2 RCA, BOOTH XLR, REC OUT RCA, DIGITAL OUT XLR (AES/EBU)",
    inputs="4 PHONO, 4 LINE, 4 DIGITAL IN (RCA), AUX combo, MIC1 combo, MIC2 6.3 mm jack",
    network="LINK for 4 players, EXTENSION, INTERNET (RJ45 in metal shells)",
    clock="WORD CLOCK IN, BNC, 75 ohm end resistor switch",
    usb="2 x USB B under doors on the panel, 1 x USB A for SEND/RETURN",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("PHONO, RCA", 8),
        ("LINE, RCA", 8),
        ("DIGITAL IN, RCA", 4),
        ("MASTER2, RCA", 2),
        ("REC OUT, RCA", 2),
        ("MASTER1, XLR male", 2),
        ("BOOTH, XLR male", 2),
        ("DIGITAL OUT, XLR male", 1),
        ("MIC1, XLR and 6.3 mm combo", 1),
        ("MIC2, 6.3 mm jack", 1),
        ("LINK and EXTENSION, RJ45", 5),
        ("INTERNET, RJ45", 1),
        ("WORD CLOCK IN, BNC", 1),
        ("SIGNAL GND screw", 2),
        ("AC IN, IEC C14", 1),
        ("POWER switch", 1),
        ("security slot", 1),
    )
] + [
    dict(panel="top", what="AUX, XLR and 6.3 mm combo", count=2),
    dict(panel="top", what="SEND, RETURN, 6.3 mm jack", count=4),
    dict(panel="top", what="USB under a door", count=3),
    dict(panel="top", what="PHONES 6.3 mm and 3.5 mm", count=2),
    dict(panel="front", what="PHONES of the second headphones, 6.3 mm", count=1),
]
P.check("overall depth", 450.7, 451, "TP", 0.5)
P.check("height with the display closed", 178.6, 179, "TP", 0.7)
P.check("width : depth of the side and rear drawings, body height at the rear edge", 121.9, 122.95, "SIDE", 1.2)

# ==== case ================================================================================================================
wallz = lambda y: round(top(y) - 2.0, 2)
SIDEU = [[0, 32], [0, wallz(0)], [391.6, wallz(391.6)], [391.6, 32]]
RECESS = [[201, 2], [192.6, 15], [186.5, 23.4], [183, 25.3], [78, 25.3], [74.5, 23.4], [68.8, 15], [60.6, 2]]
BORES = [
    (275.73, 25.82, 21.6),
    (250.08, 25.79, 21.6),
    (183.12, 26.03, 21.6),
    (157.2, 26.03, 21.6),
    (120.48, 26.03, 21.6),
    (309.78, 58.28, 21.0),
    (264.55, 58.91, 21.0),
    (224.72, 58.91, 21.0),
    (184.63, 58.91, 21.0),
    (144.69, 58.91, 21.0),
    (74.16, 58.43, 21.0),
    (84.17, 94.87, 22.8),
    (116.5, 86.7, 11.4),
]  # openings of the rear wall behind the sunk sockets
bores = lambda lo, hi: [
    dict(cyl=[d, 6], at=[X(x), Y(-2), z], axis=[0, 1, 0], cut=True) for x, z, d in BORES if z - d / 2 < hi and z + d / 2 > lo
]
WHOLE = [block(359.29 - 12.4, 359.29 + 12.4, -2, 4, 19.85 - 7.4, 19.85 + 7.4, cut=True)]
upper = [
    flank(SIDEU, 0, 445),
    block(2, 443, 2, 389.6, 20, 200, cut=True),
    *bores(32, 200),
    block(379.46 - 1.55, 379.46 + 1.55, -2, 4, 83.53 - 3.55, 83.53 + 3.55, cut=True),
]
P.part(
    "upper_case",
    "Upper case: both end walls and the rear socket wall above the seam",
    "chassis",
    dict(w=W, d=sv(391.6, "rear wall to the back of the front piece"), h=sv(88.95, "seam to the panel at the rear")),
    material="steel sheet (est)",
    colour=BLK,
    finish="matt black paint",
    dims=dict(seam_z=sv(32.0, "dark line along the end wall"), wall=est(2.0, "sheet as modelled", 0.8)),
    profile=solids(*upper, src="SIDE+M6", tol=0.5, base="desk"),
    look=dict(type="chassis"),
    refs=[("SIDE", "right end"), ("HERO", "right end and front corner"), ("REAR", "rear wall"), ("M6", "rear wall")],
    detail=[
        "The end walls follow the slope of the panel; the panel sheet lies on top of them and shows as a dark edge 2 mm thick.",
        "Seven cross-head screws in sunk rings on each end wall.",
    ],
    build=["Pull the end outline across, hollow it, leave the rear wall standing at y 0."],
)
P.place("upper_case", "body", HX, HY, 0)
low = [
    flank([[0, 2.8], [0, 31.7], [391.6, 31.7], [391.6, 2.8]], 0, 445),
    block(2, 443, 2, 389.6, 4.8, 60, cut=True),
    flank(RECESS, -5, 14, cut=True),
    flank(RECESS, 431, 450, cut=True),
    flank(
        [[205, 2.8], [201, 2.8], [186.5, 24], [183, 26], [78, 26], [74.5, 24], [60.6, 2.8], [57, 2.8], [57, 30], [205, 30]],
        2,
        14.6,
    ),
    flank(
        [[205, 2.8], [201, 2.8], [186.5, 24], [183, 26], [78, 26], [74.5, 24], [60.6, 2.8], [57, 2.8], [57, 30], [205, 30]],
        430.4,
        443,
    ),
    block(13.6, 14.6, 60, 202, 2.8, 26),
    block(430.4, 431.4, 60, 202, 2.8, 26),
    *bores(0, 32),
    *WHOLE,
]
P.part(
    "base",
    "Base with a hand hollow in both ends",
    "chassis",
    dict(w=W, d=sv(391.6), h=sv(29.2, "underside to the seam")),
    material="steel sheet (est)",
    colour=BLK,
    finish="matt black paint",
    dims=dict(
        hollow_top_z=sv(25.3),
        hollow_top_from_y=sv(78),
        hollow_top_to_y=sv(183),
        hollow_foot_from_y=sv(60.6),
        hollow_foot_to_y=sv(201),
        hollow_depth=est(14, "only seen dark in the pictures", 8),
    ),
    profile=solids(*low, src="SIDE+HERO", tol=0.6, base="desk"),
    look=dict(type="chassis"),
    refs=[("SIDE", "hand hollow"), ("HERO", "edge of the hollow"), ("REAR", "lower part of the rear")],
    detail=[
        "The hollow for the hand has a flat top and slanting ends with a bright bevelled edge.",
        "The left hollow is taken as a mirror image; only the right end was found in pictures.",
    ],
    build=["Tray with upright walls.", "Cut a slanted hollow 140 mm long into the lower edge of both ends."],
)
P.place("base", "body.base", HX, HY, 0, parent="body")
FR = [
    [391.6, 2.8],
    [391.6, 87.2],
    [392.4, 87.2],
    [396.8, 82.8],
    [397.3, 81.6],
    [397.3, 32.3],
    [394.8, 32.1],
    [394.0, 4.0],
    [392.6, 2.8],
]
P.part(
    "front_piece",
    "Front wall",
    "panel",
    dict(w=m(443.9, "x 0.6 to 444.5"), d=sv(5.7, "end wall to the front", 0.4), h=sv(84.4, "z 2.8 to 87.2")),
    material="steel or aluminium sheet (est)",
    colour="#17171a",
    finish="matt black",
    dims=dict(top_bevel=sv(4.4, "45 degrees"), lower_set_back=sv(2.5, "below z 32 the front lies further in", 0.5)),
    profile=solids(
        dict(
            flank(FR, 0.6, 444.4),
            within=[dict(xy=XY([[0.6, 380], [0.6, 392.4], [3.4, 397.3], [441.6, 397.3], [444.4, 392.4], [444.4, 380]]), h=120)],
        ),
        *[
            dict(cyl=[9.45, 12], at=[X(x), Y(395.3), z], axis=[0, 1, 0], cut=True)
            for x, z in (
                (11.2, 74.8),
                (105.1, 66.6),
                (340.0, 66.6),
                (433.9, 74.8),
                (11.2, 11.3),
                (105.1, 11.3),
                (340.0, 11.3),
                (433.9, 11.3),
            )
        ],
        dict(cyl=[10.6, 20], at=[X(416.9), Y(388), 55.4], axis=[0, 1, 0], cut=True),
        src="SIDE+HERO+M8",
        tol=0.6,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[("SIDE", "end outline"), ("HERO", "front wall"), ("U_FRONT", "on a used unit")],
    detail=[
        "Upper edge and both upright edges are cut at about 45 degrees.",
        "Eight round sinks of 9.45 mm hold the screws; the middle four sit at x 105 and 340.",
    ],
    build=["Pull the end outline 444 mm wide, cut the corners, bore eight sinks."],
)
P.place("front_piece", "body.front", HX, HY, 0, parent="body")
LEGO = (
    [[0, 2.8], [0, 118], [-6.8, 121], [-8.5, 124], [-10.9, 133], [-12.4, 142.05]]
    + [
        [round(PY + 13.7 * math.cos(math.radians(a)), 2), round(PZ + 13.7 * math.sin(math.radians(a)), 2)]
        for a in range(10, 180, 14)
    ]
    + [
        [-39.9, 142.05],
        [-46.4, 113.5],
        [-48, 110.6],
        [-53.4, 108.6],
        [-53.4, 40.5],
        [-51.6, 40],
        [-50.8, 39],
        [-47.8, 35.3],
        [-40.6, 8],
        [-38.2, 4],
        [-36.1, 2.8],
    ]
)


def leg(L):
    s = (lambda x: x) if L else (lambda x: 445 - x)
    q = lambda a, b: (min(s(a), s(b)), max(s(a), s(b)))
    return [
        flank(LEGO, *q(0, 46.6)),
        block(*q(20.4, 29.0), -45, 2, 117, 170, cut=True),
        block(*q(3.2, 3.7), -60, 2, 118, 170, cut=True),
        block(*q(46.0, 50), -60, 0, -1, 36, cut=True),
    ]


for id, n, L in (("leg_left", "Left leg with its hinge post", True), ("leg_right", "Right leg with its hinge post", False)):
    P.part(
        id,
        n,
        "chassis",
        dict(
            w=r(46.6, "x 0 to 46.6"),
            d=sv(53.4, "socket wall to the rear"),
            h=sv(152.95, "underside to the top of the round post"),
        ),
        material="steel sheet, painted (est)",
        colour=BLK,
        finish="matt black paint",
        dims=dict(
            post_r=sv(13.7, "round top of the post"),
            slot_from_x=m(20.4),
            slot_to_x=m(29.0),
            slot_floor_z=hs(117, None, 3),
            outer_plate_w=m(3.2),
        ),
        profile=solids(*leg(L), src="SIDE+M8+M6", tol=0.6, base="desk"),
        look=dict(type="chassis"),
        refs=[("SIDE", "end outline"), ("M8", "posts from above"), ("HERO", "post with the slot for the arm"), ("REAR", "rear")],
        detail=["A slot in the round post takes the arm of the display.", "The lower end leans in toward the foot."],
        build=["Pull the end outline 46.6 mm wide, cut the slot from above."],
    )
    P.place(id, f"hinge.{id}", HX, HY, 0, parent="body")
P.part(
    "leg_cover",
    "Screwed cover on the rear of a leg",
    "panel",
    dict(w=r(46.4), hgt=r(71.5, "z 36.4 to 107.9"), protrude=sv(1.0, "thin step at the rear of the leg", 0.5)),
    material="steel sheet (est)",
    colour="#222225",
    finish="matt black paint",
    dims=dict(screw_from_edge=r(22, "middle of both screws", 0.6)),
    profile=solids(dict(box=[46.4, 71.5, 1.0], r=1.5), src="M6+REAR", tol=0.4, base="rear of the leg"),
    look=dict(type="chassis"),
    refs=[("M6", "outline"), ("REAR", "with its two screws")],
)
for n, x in (("left", 23.3), ("right", 421.7)):
    P.place("leg_cover", f"hinge.cover_{n}", r(x), -53.4, r(72.15), face="rear", parent=f"hinge.leg_{n}")
P.part(
    "hinge_cap",
    "Hinge screw cap on the outside of a post",
    "other",
    dict(dia=sv(15.1, "bright ring, px 1037 to 1075"), h=est(0.4, "looks nearly flush", 0.4)),
    dims=dict(cone_inner_dia=sv(9.0, "dark flat bottom")),
    profile=solids(
        dict(
            rz=[[0, -2.4], [4.5, -2.4], [7.2, 0], [7.2, 0.4], [7.55, 0.4], [7.55, -3], [0, -3], [0, -2.4]],
            metal=True,
            colour="#2c2c2f",
        ),
        src="SIDE",
        tol=0.4,
        base="end wall",
    ),
    look=dict(type="screw"),
    material="metal, black",
    colour="#2c2c2f",
    finish="satin black, bright rim",
    refs=[("SIDE", "ring on the hinge axis"), ("HERO", "right post")],
)
P.place("hinge_cap", "hinge.cap_right", 445, PY, PZ, face="right", parent="hinge.leg_right")
P.place(
    "hinge_cap",
    "hinge.cap_left",
    0,
    PY,
    PZ,
    face="left",
    parent="hinge.leg_left",
    note="taken as a mirror image of the right one",
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=sv(18.1, "px 62 to 107", 0.5), h=sv(2.8)),
    profile=solids(dict(rz=[[0, 0], [8.6, 0], [9.05, 0.6], [9.05, 2.8], [0, 2.8]]), src="SIDE+M6", tol=0.4, base="desk"),
    look=dict(type="rubber"),
    material="rubber",
    colour="#0c0c0d",
    finish="matt",
    refs=[("SIDE", "front and rear foot"), ("M6", "rear feet")],
)
for n, x, y in (("rear_left", 91, 25.5), ("rear_right", 354, 25.5), ("front_left", 91, 363.6), ("front_right", 354, 363.6)):
    P.place("foot", f"foot.{n}", r(x, "rear pair; the front pair taken as in line", 0.8), sv(y), 0, parent="body.base")
P.part(
    "floor_rail",
    "Thin rail under the hand hollow",
    "other",
    dict(
        w=r(66, "x 373 to 439 on the rear drawing", 1),
        d=sv(185, "y 40 to 225, open at the hollow", 3),
        h=sv(1.6, "z 0.8 to 2.4", 0.4),
    ),
    profile=solids(
        dict(box=[66, 24, 1.6], at=[0, 78, 0]), dict(box=[66, 24, 1.6], at=[0, -78, 0]), src="SIDE+M6", tol=1.5, base="z 0.8"
    ),
    look=dict(type="chassis"),
    material="steel sheet (est)",
    colour="#1a1a1c",
    finish="matt black",
    refs=[("SIDE", "thin strip in front of and behind the hollow"), ("M6", "thin strip beside the feet")],
    detail=["Only its edge is seen; its shape under the unit is not known."],
)
P.place("floor_rail", "body.rail_left", r(39), sv(133), 0.8, parent="body.base")
P.place("floor_rail", "body.rail_right", r(406), sv(133), 0.8, parent="body.base")
cross = [dict(box=[3.1, 0.75, 3], at=[0, 0, 0.75], cut=True), dict(box=[0.75, 3.1, 3], at=[0, 0, 0.75], cut=True)]
P.part(
    "screw_case",
    "Cross-head screw in a sunk ring",
    "screw",
    dict(dia=sv(6.6, "ring on the end wall"), protrude=est(0.3, "nearly flush", 0.3)),
    profile=solids(
        dict(rz=[[0, -2], [3.3, -2], [3.3, 0.1], [2.95, 0.1], [2.8, -0.9], [2.5, -0.6], [2.2, 0.3], [1.2, 0.9], [0, 1.0]]),
        *[dict(q, at=[0, 0, 0.2]) for q in cross],
        src="SIDE+HERO",
        tol=0.4,
        base=WALL,
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#26262a",
    finish="black zinc, a little shiny",
    refs=[("SIDE", "seven of them"), ("HERO", "at an angle")],
)
ES = [
    (-0.8 + (991 - x + 2) / 2.492, (1048 - z) / 2.492)
    for x, z in ((48, 853), (499, 814), (978, 772), (349, 949), (701, 949), (977, 1013), (48, 1013))
]
for k, (y, z) in enumerate(ES):
    for f, x in (("right", 445), ("left", 0)):
        P.place(
            "screw_case",
            f"body.screw_{f}_{k + 1}",
            x,
            sv(round(y, 1)),
            sv(round(z, 1)),
            face=f,
            parent="body",
            **({} if f == "right" else dict(note="left end not photographed: taken as a mirror image")),
        )
for k, (x, z) in enumerate(
    ((11.2, 74.8), (105.1, 66.6), (340.0, 66.6), (433.9, 74.8), (11.2, 11.3), (105.1, 11.3), (340.0, 11.3), (433.9, 11.3))
):
    P.place("screw_case", f"body.screw_front_{k + 1}", m(x), 395.6, hs(z), face="front", parent="body.front")

# ==== panel sheets ========================================================================================================
CR = [("HERO", "panel at an angle"), ("M8", "edges"), ("FLAT", "from above")]
for id, n, x0, y0, x1, y1, real in (
    ("panel_cover_rear_left", "Panel sheet, AUX and MIC fields", 0, 0, 117.6, 237.4, False),
    ("panel_cover_headphones", "Panel sheet, LINK and HEADPHONES fields", 49.8, 237.4, 117.6, 393.1, False),
    ("panel_cover_front_left", "Panel sheet, front left corner", 0, 337.0, 49.8, 393.1, False),
    ("panel_cover_aux_fader", "Aux fader sheet", 0, 237.4, 49.8, 337.0, True),
    ("panel_cover_channels", "Panel sheet, four channel strips", 117.6, 0, 287.5, 244.3, False),
    ("panel_cover_faders", "Fader sheet", 117.6, 244.3, 287.5, 393.1, True),
    ("panel_cover_right", "Panel sheet, MASTER, BEAT FX and SECOND HEADPHONES fields", 287.5, 0, 445, 393.1, False),
):
    P.part(
        id,
        n,
        "plate",
        dict(
            w=m(round(x1 - x0, 2)),
            d=m(round(y1 - y0, 2), "along the slope"),
            h=sv(2.0, "dark edge of the sheet on the side render", 0.5),
            corner_r=est(0.2, "sharp", 0.2),
        ),
        look=dict(type="plate"),
        material="aluminium sheet (est)",
        colour=SHEET,
        finish="satin black, fine grain",
        refs=CR,
        detail=(
            [
                "A sheet of its own, held by screws."
                + (
                    " Its rear and front edge have a shallow step between x 18 and 39, see the printed line."
                    if id.endswith("aux_fader")
                    else ""
                )
            ]
            if real
            else [
                "Not a piece of its own: one large panel sheet covers everything round the two fader sheets. It is cut here into plain rectangles so that openings and print can be made."
            ]
        ),
        build=["Flat sheet on the slope; cut every opening at the place of its key, knob, slot or socket."],
    )
    P.place(
        id,
        id.replace("panel_cover_", "panel."),
        m((x0 + x1) / 2),
        m(pl((y0 + y1) / 2)),
        round(Z0 - 2.0, 2),
        parent="body",
        note="the sheet lies along the slope; z is its underside at the rear edge of the unit",
    )
P.part(
    "screw_panel",
    "Cross-head panel screw in a sunk ring",
    "screw",
    dict(dia=hs(6.8, "ring round the head", 0.4), h=est(0.3, "nearly flush", 0.3)),
    dims=dict(head_dia=hs(5.4, None, 0.4)),
    profile=solids(
        dict(rz=[[0, -1], [3.4, -1], [3.4, 0.05], [2.95, 0.05], [2.8, -0.5], [2.65, 0], [1.6, 0.35], [0, 0.4]]),
        *[dict(box=[2.8, 0.7, 2], at=[0, 0, -0.35], cut=True), dict(box=[0.7, 2.8, 2], at=[0, 0, -0.35], cut=True)],
        src="HERO",
        c="photo",
        tol=0.4,
        base=TOPB,
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#3a3a3d",
    finish="black zinc, shiny",
    refs=[("HERO", "all of them"), ("FLAT", "all of them")],
)
for k, (x, y) in enumerate(
    (
        (10.2, 13.9),
        (63.6, 11.1),
        (159.8, 11.6),
        (282.7, 11.6),
        (382.3, 10.7),
        (435.5, 14.1),
        (435.5, 47.7),
        (9.8, 102.7),
        (63.6, 151.6),
        (202.3, 168.4),
        (435.2, 196.8),
        (435.2, 288.4),
        (9.8, 232.0),
        (9.8, 243.4),
        (43.2, 243.2),
        (123.4, 250.7),
        (281.8, 250.7),
        (382.0, 247.3),
        (382.0, 298.4),
        (62.7, 277.3),
        (9.1, 331.4),
        (43.2, 331.1),
        (9.1, 343.2),
        (202.5, 338.4),
        (9.1, 384.5),
        (62.5, 384.5),
        (111.1, 384.5),
        (122.7, 383.6),
        (281.8, 383.6),
        (293.2, 384.1),
        (382.3, 383.9),
        (435.5, 384.1),
    )
):
    P.place("screw_panel", f"panel.screw_{k + 1}", hs(x), hs(pl(y)), 0.02, on_top=True, face="top", parent="body")

# ==== display =============================================================================================================
FACE = 278.1
P.plane(
    "display",
    (m(33.5), hs(round(D3(FACE, 0)[0], 1), None, 3), hs(round(D3(FACE, 0)[1], 1), None, 3)),
    hs(TH, "corners of the face, of the sunk frame and of the screen in the solved render", 1.0),
    (m(378.0), sv(FACE - 28)),
    "HERO",
    "face of the folding display in the pose of the angle render",
)
dpl = lambda u: round(PY - u * CT, 2)  # u on the face -> y in plan
SECT = [
    [28, 0],
    [278.1, 0],
    [278.9, 16.9],
    [274.9, 17.7],
    [266, 25.2],
    [257.2, 31.7],
    [251.2, 34.5],
    [243.6, 36.5],
    [22.5, 36.7],
    [22.5, 2],
]
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(w=m(378.0, "x 33.5 to 411.5"), d=sv(250.9, "along the face, u 28 to 278.9"), h=sv(36.7, "thickness")),
    material="plastic (est)",
    colour="#121214",
    finish="satin black",
    dims=dict(
        frame_edge_h=sv(16.9, "straight edge round the front half"),
        sunk_frame_w=m(308.34),
        sunk_frame_d=hs(180.7, "along the face", 2),
        corner_r=hs(4, "upper corners", 1.5),
        shade_screw_dia=sv(4.2, "dark hole on the edge, u 250.8 from the axis"),
    ),
    profile=solids(
        dict(dflank(SECT, 33.5, 411.5)),
        dbox(68.4, 376.7, 59.4, 239.6, -3, 3.2, cut=True),
        dbox(69.5, 375.5, 60.5, 238.5, -3, 5.0, cut=True),
        *[
            dict(cyl=[4.2, 8], at=[X(x), Y(D3(250.8, 8.8)[0]), D3(250.8, 8.8)[1]], axis=[a, 0, 0], cut=True)
            for x, a in ((416, -1), (29, 1))
        ],
        dbox(117, 328, 137, 187, 36.1, 40, cut=True),
        *[dflank([[102.6, 17.2], [75.8, 38], [290, 38], [290, 17.2]], a, b, cut=True) for a, b in ((33.0, 36.2), (408.8, 412.0))],
        src="SIDE+M8+M6",
        tol=0.8,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[
        ("SIDE", "closed and in five more poses"),
        ("HERO", "front"),
        ("M6", "back"),
        ("FLAT", "front"),
        ("U_CLOSED", "closed, from above"),
    ],
    detail=[
        "The front half is a frame with straight edges 16.9 mm high; behind it the back is round at the free end.",
        "A small threaded hole on each edge takes the display shade.",
        "On both edges the back is set in by about 3 mm; a slanting line at u 76 to 103 ends that step.",
        "A flat shallow field 211 x 50 mm for the maker name in the middle of the back.",
    ],
    build=[
        "Pull the end outline 378 mm wide.",
        "Cut the sunk frame and the field on the back.",
        "Turn it about the hinge axis to any pose from 0 (closed) to 172 degrees.",
    ],
)
P.place("display_housing", "display.housing", HX, HY, 0, parent="body")
P.part(
    "display_face",
    "Gloss sheet on the face of the display",
    "panel",
    dict(
        w=m(372.2, "thin line inside the edge"),
        d=sv(241.5, "u 29 to 270.5", 1.5),
        h=est(0.5, "flush sheet, thickness hidden", 0.3),
    ),
    material="clear plastic with black print behind (est)",
    colour="#060607",
    finish="mirror-like gloss black",
    dims=dict(opening_w=m(308.34), opening_d=hs(180.7, None, 2)),
    profile=solids(
        dict(box=[372.2, 241.5, 0.5], r=3),
        dict(box=[308.3, 180.2, 3], at=[0, round(149.75 - 149.5, 2), -1], cut=True),
        src="M8+FLAT",
        tol=0.8,
        base="face",
    ),
    look=dict(type="plate"),
    refs=[("FLAT", "strong mirror image"), ("HERO", "whole face"), ("M8", "line inside the edge")],
)
P.place("display_face", "display.face", m(222.5), hs(dpl(149.75), None, 1.5), -0.45, on="display", parent="display.housing")
P.part(
    "display_frame",
    "Sunk sloping frame round the screen",
    "bezel",
    dict(
        w=m(308.0),
        d=hs(180.0, "along the face", 2),
        h=est(3.1, "from the unequal width of the upper and lower slope in the drawing", 0.8),
    ),
    dims=dict(
        opening_w=m(295.84),
        opening_d=hs(168.0, "along the face; 16 : 9 would give 166.4", 1.6),
        glass_below_face=est(3.1, "from the slope widths", 0.8),
    ),
    profile=solids(
        dict(inset=[[0, -3.4], [0, 0]], w=308.0, d=180.0, r=0.6),
        *[
            dict(
                box=[295.84 + 12 * k / 6, 168.0 + 12 * k / 6, 1.2],
                at=[0, 0, round(-3.4 + 3.2 * k / 6 - (0.3 if not k else 0), 3)],
                cut=True,
            )
            for k in range(7)
        ],
        src="M8+HERO",
        tol=0.8,
        base="face",
    ),
    look=dict(type="bezel"),
    material="plastic (est)",
    colour="#1d1d20",
    finish="satin, bright on the edges",
    refs=[("FLAT", "slopes"), ("HERO", "slopes")],
    detail=["Four sides slope down to the screen, about 6 mm wide."],
    build=["Frame with sloping inner sides; in the test build the slope is made in seven steps."],
)
P.place("display_frame", "display.frame", m(222.5), hs(dpl(149.5), None, 1.5), 0, on="display", parent="display.housing")
P.part(
    "lcd",
    "Touch display",
    "display",
    dict(w=m(295.8), d=hs(168.0, "along the face", 1.6), h=est(0.3, "only its surface is seen", 0.2)),
    dims=dict(diagonal_mm=hs(340.2, "from both sides", 2), below_face=est(3.1, "as deep as the sunk frame round it", 0.8)),
    look=dict(type="display", style="touch LCD", color="#050609"),
    material="glass on a colour LCD",
    colour="#050609",
    finish="gloss",
    refs=[
        ("HERO", "WAVEFORM VERTICAL screen"),
        ("FLAT", "the same screen"),
        ("M10", "fields of the screen"),
        ("U_FRONT", "switched on, real unit"),
    ],
    detail=[
        "Screen in the pictures: tabs BROWSE, WAVEFORM (HORIZONTAL), WAVEFORM (VERTICAL) at the upper left; AUX and MIC level bars; four channel strips with blue waveforms running downward; MASTER bars; HISTORY list at the right."
    ],
)
P.put(
    "lcd",
    "display.screen",
    (m(222.5), hs(dpl(149.3), None, 1.5)),
    "display",
    "Tiltable touch display",
    on="display",
    h_seat=-3.4,
    manual_ref="TILTABLE DISPLAY",
)
WING = [[15, 3], [65.6, 3], [65.6, 36.5], [22.5, 36.7], [13.6, 34.5], [-0.8, 26.1], [-1.6, 16.0], [6, 14.6]]


def wing(L):
    a, b = (2.7, 33.4) if L else (411.6, 442.3)
    y, z = D3(38.5, 18)
    q = math.hypot(18.6, 27.1)
    nx, nu = (-1 if L else 1) * 27.1 / q, 18.6 / q  # corner cut away: from (2.7, u 38.5) to (21.3, u 65.6)
    return [
        dflank(WING, a, b),
        dict(
            box=[150, 150, 60],
            at=[X(2.7 if L else 442.3), Y(y), z],
            axis=[round(nx, 5), round(-nu * CT, 5), round(nu * ST, 5)],
            cut=True,
        ),
    ]


for id, n, L in (
    ("wing_left", "Left shoulder beside the display", True),
    ("wing_right", "Right shoulder beside the display", False),
):
    P.part(
        id,
        n,
        "chassis",
        dict(w=m(30.7, "x 2.7 to 33.4"), d=sv(66.4, "along the face, u -0.8 to 65.6"), h=sv(35.5, "thickness")),
        material="plastic (est)",
        colour="#17171a",
        finish="satin black",
        dims=dict(
            corner_cut_x=m(18.6),
            corner_cut_u=hs(27.1, "u 38.5 to 65.6", 1.5),
            front_below_face=est(3, "its front lies a little behind the face of the display", 1.5),
        ),
        profile=solids(*wing(L), src="SIDE+M8", tol=1.0, base="desk"),
        look=dict(type="chassis"),
        refs=[
            ("SIDE", "rear outline in every pose"),
            ("M8", "from the front"),
            ("HERO", "right one large"),
            ("M6", "from the rear"),
        ],
        detail=["Fills the corner between display and hinge; its outer corner is cut away."],
    )
    P.place(id, f"display.{id}", HX, HY, 0, parent="display.housing")
HR = 15.0
ARC = lambda a, b, n=12: [
    (round(HR * math.sin(math.radians(a + (b - a) * k / n)), 2), round(-HR * math.cos(math.radians(a + (b - a) * k / n)), 2))
    for k in range(n + 1)
]
BAR = [[28, 0], [28, 22], [0, 22]] + [
    [u, v]
    for u, v in (
        (-10.6, 10.6),
        (-15, 0),
        (-13.0, -7.5),
        (-7.5, -13.0),
        (0, -15),
        (7.5, -13.0),
        (13.0, -7.5),
        (18.6, -4.6),
        (22.5, -1.8),
    )
]
P.part(
    "hinge_bar",
    "Hinge bar along the lower edge of the display",
    "hinge",
    dict(w=m(439.0, "x 3.0 to 442.0"), d=sv(43, "u -15 to 28"), h=sv(37, "thickness")),
    material="plastic over a metal tube (est)",
    colour="#17171a",
    finish="satin black, bright line of light along the round",
    dims=dict(
        round_r=m(15.0, "front of the round at y -11.1"),
        round_from_x=m(48.1),
        round_to_x=m(396.9),
        arm_from_x=m(20.8),
        arm_to_x=m(28.6),
    ),
    profile=solids(
        dflank(BAR, 48.3, 396.7),
        dflank([[14.6, 1], [28, 0], [28, 22], [14.6, 22]], 3.0, 442.0),
        dflank(BAR, 20.9, 28.5),
        dflank(BAR, 416.5, 424.1),
        src="SIDE+M8+HERO",
        tol=1.0,
        base="desk",
    ),
    look=dict(type="chassis"),
    refs=[("HERO", "bar, arms and slots"), ("SIDE", "end outline"), ("M8", "from above")],
    detail=[
        "Between the posts the bar is round toward the player; an arm at each end runs into the slot of the post.",
        "The display turns with it about the axis in the posts.",
    ],
    build=["Round bar of 30 mm on the hinge axis between the posts, joined to a flat strip along the display."],
)
P.place("hinge_bar", "display.hinge_bar", HX, HY, 0, parent="display.housing")
P.part(
    "screw_display",
    "Screw in a wide sink on the back of the display",
    "screw",
    dict(dia=r(13.0, "outer ring"), h=est(0.2, "sunk", 0.3)),
    dims=dict(head_dia=r(6.0, None, 0.5)),
    profile=solids(
        dict(rz=[[0, -1.5], [6.5, -1.5], [6.5, 0.1], [5.6, 0.1], [3.6, -1.2], [2.9, -0.9], [1.6, -0.3], [0, -0.2]]),
        *[dict(q, at=[0, 0, -0.8]) for q in cross],
        src="M6",
        tol=0.6,
        base="back",
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#2a2a2d",
    finish="black",
    refs=[("M6", "six of them"), ("REAR", "two of them")],
)
for k, (x, u) in enumerate(((94, 215), (351.4, 215), (94, 108), (351.4, 108), (76, 42), (368.8, 42))):
    y, z = D3(u, 36.6)
    P.place(
        "screw_display",
        f"display.screw_{k + 1}",
        r(x),
        photo(y, "HERO+M6", "from the drawn height, turned into this pose", 3),
        photo(z, "HERO+M6", None, 3),
        axis=[-a for a in NORM],
        parent="display.housing",
    )
P.part(
    "key_unlock",
    "Unlock slider of the display",
    "button",
    dict(w=m(5.0), d=m(10.1), h=hs(9, "stands beside the left post", 3)),
    dims=dict(ribs=est(7, "upright ribs seen on the angle render", 2)),
    profile=solids(
        dict(box=[5.0, 10.1, 9.0], r=0.8),
        *[dict(box=[5.2, 0.5, 7], at=[0, round(-3.6 + 1.2 * k, 2), 1], cut=True) for k in range(7)],
        src="M8+HERO",
        tol=1.5,
        base="z 116",
    ),
    look=dict(type="button"),
    material="ABS plastic (est)",
    colour="#1a1a1c",
    finish="satin black, ribbed",
    refs=[("M8", "number 8"), ("HERO", "ribbed piece beside the left post"), ("M9", "what it does")],
    motion=dict(kind="slide", axis="y", travel_mm=est(3, "not seen", 2)),
)
P.place("key_unlock", "display.unlock", m(51.8), m(-6.0), hs(116, None, 3), parent="hinge.leg_left")


# ==== knobs ===============================================================================================================
def flutes(n, q, dia, z0, h, first=0):
    return [dict(cyl=[dia, h], at=[round(a, 2), round(b, 2), z0], cut=True) for a, b in around(n, q, first)]


def line(w, d, y, z, col="#f4f4f4"):
    return dict(box=[w, d, 0.25], at=[0, y, z], colour=col)


def knob(
    id, name, skirt, body, tp, h, colour, line_w, refs, skirt_col=None, skirt_h=2.4, metal=None, detail=None, n=12, tol=0.4, **kw
):
    B = [[0, 0.5], [body / 2, 0.5], [body / 2, skirt_h], [tp / 2 + 0.1, h - 0.5], [tp / 2 - 0.5, h], [0, h]]
    S = (
        [
            [0, 0.4],
            [skirt / 2 - 0.3, 0.4],
            [skirt / 2, 0.8],
            [skirt / 2, 1.5],
            [skirt / 2 - 0.4, skirt_h - 0.2],
            [body / 2 - 0.2, skirt_h],
            [0, skirt_h],
        ]
        if skirt
        else None
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=m(skirt or body), h=sv(h, "silhouette above the panel on the side render", tol), top_dia=m(tp)),
        dims=dict(
            body_dia=m(body),
            ribs=m(n, "wide ribs in the drawing", 0),
            pointer_w=m(line_w),
            opening_dia=est(7, "hidden under the knob", 1.5),
        ),
        profile=solids(
            dict(rz=B, **(dict(metal=True) if metal else {})),
            *flutes(n, (body + tp) / 4 + 0.75, 2.0, skirt_h + 0.3, h),
            dict(rz=S, colour=skirt_col or colour) if S else None,
            line(line_w, tp / 2 - 0.4, -tp / 4 - 0.1, h - 0.12),
            dict(box=[line_w, 0.5, h * 0.55], at=[0, round(-(body + tp) / 4 - 0.02, 2), h * 0.4], colour="#f4f4f4"),
            src="M8+SIDE",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="knob", style="ribbed", indicator="line", indicator_color="#f4f4f4"),
        material=kw.pop("material", "ABS plastic, soft touch (est)"),
        colour=colour,
        finish=kw.pop("finish", "matt black, white line"),
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "print runs from about 7 to 5 o'clock", 15)),
        refs=[("M8", "plan with ribs"), ("SIDE", "height")] + refs,
        detail=detail or ["Twelve wide ribs; a white line runs over the top and down the front."],
        build=["Turn the body, cut twelve shallow flutes, inlay the white line."],
        **kw,
    )


knob(
    "knob_eq",
    "Channel EQ knob with a white skirt",
    15.86,
    12.8,
    10.7,
    19.2,
    "#1b1b1d",
    1.04,
    [("HERO", "twelve of them")],
    skirt_col="#f3f3f3",
    detail=["Black ribbed knob on a white flange.", "Twelve wide ribs; white line."],
    finish="matt black on a glossy white flange",
)
knob(
    "knob_tall", "Tall knob with a black skirt", 15.86, 12.8, 10.7, 19.9, "#1b1b1d", 1.04, [("HERO", "headphones, BEAT FX, SEND")]
)
knob(
    "knob_low",
    "Low knob of MASTER, BALANCE and BOOTH",
    15.5,
    12.8,
    10.7,
    16.2,
    "#1b1b1d",
    1.04,
    [("HERO", "MASTER strip")],
    tol=0.6,
)
knob(
    "knob_param",
    "PARAMETER knob with a bright top",
    None,
    12.5,
    10.45,
    16.2,
    "#202023",
    1.01,
    [("HERO", "spun metal top"), ("C_COL", "close up")],
    detail=["No flange; the flat top shows a spun metal look."],
    finish="matt black, top with spun metal look",
)
knob(
    "knob_trim",
    "TRIM knob, grey",
    13.89,
    10.9,
    8.6,
    15.8,
    "#a9acb0",
    0.9,
    [("HERO", "five of them")],
    finish="satin light grey, white line",
)
knob(
    "knob_mic",
    "MIC LEVEL knob, grey",
    12.9,
    10.6,
    8.4,
    15.8,
    "#a9acb0",
    0.9,
    [("HERO", "two of them")],
    finish="satin light grey, white line",
)
knob("knob_mic_eq", "MIC EQ knob, black", 12.9, 10.6, 8.4, 16.1, "#1b1b1d", 0.9, [("HERO", "two of them")])
knob(
    "knob_color",
    "COLOR knob, silver",
    None,
    17.0,
    14.4,
    17.1,
    "#c9cbcf",
    1.38,
    [("HERO", "four of them"), ("C_COL", "close up")],
    metal=True,
    material="plastic with a metal coat (est)",
    finish="bright silver, spun top, white line",
    skirt_h=1.2,
    detail=["Largest knob of the unit, silver all over, no flange; the ribs look like soft waves."],
)


def selector(id, name, dia, inner, h, refs):
    P.part(
        id,
        name,
        "knob",
        dict(dia=m(dia), h=sv(h, "silhouette on the side render", 0.6)),
        dims=dict(
            body_dia=m(inner),
            handle_w=m(4.4, "ridge at the top", 0.8),
            pointer_w=m(0.9, None, 0.3),
            opening_dia=est(7, "hidden", 1.5),
        ),
        profile=solids(
            dict(
                rz=[
                    [0, 0.4],
                    [dia / 2 - 0.3, 0.4],
                    [dia / 2, 0.8],
                    [dia / 2, 1.5],
                    [inner / 2 + 0.2, 2.4],
                    [inner / 2 - 0.6, h - 1],
                    [inner / 2 - 1.2, h],
                    [0, h],
                ]
            ),
            *[dict(cyl=[24, 30], at=[s * 14.2, -15, h - 0.5], axis=[0, 1, 0], cut=True) for s in (1, -1)],
            line(0.9, 4.6, -3.6, h - 0.12),
            dict(box=[0.9, 0.6, h * 0.35], at=[0, round(-inner / 2 + 0.85, 2), h * 0.6], colour="#f4f4f4"),
            src="M8+HERO+SIDE",
            tol=0.6,
            base=TOPB,
        ),
        look=dict(type="knob", style="blade", indicator="line", indicator_color="#f4f4f4"),
        material="ABS plastic (est)",
        colour="#1a1a1c",
        finish="satin black, white line",
        motion=dict(kind="rotate", axis="z", steps=est(7 if h < 18 else 14, "printed positions", 1)),
        refs=[("M8", "plan"), ("SIDE", "height")] + refs,
        detail=["A ridge for the fingers stands between two hollow sides on a round flange."],
        build=["Turn the body, cut both sides away with a cylinder of 24 mm, inlay the white line."],
    )


selector("selector_input", "Input selector", 16.34, 14.68, 16.3, [("HERO", "four of them")])
selector("selector_fx", "BEAT FX selector", 15.89, 14.27, 19.4, [("HERO", "effect and channel selector"), ("C_HP2", "close up")])
CX = (137.55, 180.75, 223.9, 267.1)
SEL = [(137.42, 35.53), (180.7, 35.6), (224.0, 35.5), (266.6, 35.6)]
for k in range(4):
    n, x = k + 1, CX[k]
    S = f"Channel {n}"
    P.put(
        "selector_input",
        f"ch{n}.input",
        at(*SEL[k]),
        "mixer",
        f"{S} input",
        type="rotary_switch",
        manual_ref="Input selector switches",
    )
    P.put(
        "knob_trim",
        f"ch{n}.trim",
        at((137.5, 180.7, 223.9, 267.0)[k], 63.9),
        "mixer",
        f"{S} trim",
        label="TRIM",
        manual_ref="TRIM",
    )
    for b, y in (("hi", 93.5), ("mid", 123.9), ("low", 154.4)):
        P.put(
            "knob_eq",
            f"ch{n}.{b}",
            at((137.5, 180.7, 223.8, 267.0)[k], y),
            "mixer",
            f"{S} EQ/ISO {b}",
            label=b.upper(),
            manual_ref="EQ/ISO (HI, MID, LOW)",
        )
    P.put(
        "knob_color",
        f"ch{n}.color",
        at((138.1, 181.4, 224.5, 268.2)[k], 192.0),
        "mixer",
        f"{S} color",
        label="COLOR",
        manual_ref="COLOR",
    )
P.put("knob_trim", "aux.trim", at(29.06, 102.54), "mixer", "Aux trim", label="TRIM", manual_ref="TRIM")
for i, x, t in (("mic1", 74.9, "MIC 1"), ("mic2", 98.9, "MIC 2")):
    P.put("knob_mic", f"mic.{i}_level", at(x, 92.4), "mic", f"{t} level", label=t, group_label="LEVEL", manual_ref="MIC LEVEL")
P.put("knob_mic_eq", "mic.eq_hi", at(87.0, 112.6), "mic", "Mic EQ high", label="HI", manual_ref="EQ (HI, LOW)")
P.put("knob_mic_eq", "mic.eq_low", at(87.1, 129.7), "mic", "Mic EQ low", label="LOW", manual_ref="EQ (HI, LOW)")
P.put(
    "knob_param",
    "colorfx.parameter",
    at(87.29, 228.66),
    "effects",
    "Sound color FX parameter",
    label="PARAMETER",
    manual_ref="PARAMETER",
)
for i, x, y, g, t, ref in (
    ("headphones.mixing", 86.8, 300.1, "headphones", "MIXING", "MIXING"),
    ("headphones.level", 87.2, 329.5, "headphones", "LEVEL", "LEVEL"),
    ("headphones2.mixing", 416.0, 326.3, "headphones", "MIXING", "SECOND HEADPHONES MIXING"),
    ("headphones2.level", 415.9, 354.6, "headphones", "LEVEL", "SECOND HEADPHONES LEVEL"),
    ("send.level", 341.5, 66.4, "effects", "LEVEL", "SEND/RETURN LEVEL"),
    ("beatfx.time", 353.7, 303.5, "effects", "TIME", "TIME"),
    ("beatfx.level_depth", 353.5, 337.8, "effects", "LEVEL/DEPTH", "LEVEL/DEPTH"),
):
    P.put("knob_tall", i, at(x, y), g, i.replace(".", " ").replace("_", " ").capitalize(), label=t, manual_ref=ref)
for i, x, y, t in (
    ("level", 307.0, 34.8, "LEVEL"),
    ("balance", 307.1, 192.5, "BALANCE"),
    ("booth", 306.9, 260.7, "BOOTH MONITOR"),
):
    P.put(
        "knob_low",
        f"master.{i}",
        at(x, y),
        "master",
        f"Master {i}" if i != "booth" else "Booth monitor level",
        label=t,
        manual_ref={"level": "MASTER LEVEL", "balance": "BALANCE", "booth": "BOOTH MONITOR"}[i],
    )
P.put(
    "selector_fx",
    "beatfx.effect",
    at(353.52, 244.83),
    "effects",
    "Beat effect",
    type="rotary_switch",
    manual_ref="DELAY to HELIX",
)
P.put(
    "selector_fx",
    "beatfx.channel",
    at(353.6, 273.4),
    "effects",
    "Channel for the beat effect",
    type="rotary_switch",
    manual_ref="CROSS FADER A, B, AUX, MIC, 1 to 4, MASTER",
)


# ==== keys ================================================================================================================
def key(
    id, name, w, d, h, inset, light, txt, refs, body=None, cap=None, detail=None, look="lit block", tol=0.5, op=0.5, rr=1.0, **kw
):
    P.part(
        id,
        name,
        "button",
        dict(w=m(w), d=m(d), h=hs(h, "upper edge in the solved render; the side render shows the same above the panel", tol)),
        dims=dict(
            opening_w=m(round(w + op, 2)),
            opening_d=m(round(d + op, 2)),
            top_w=m(round(w - 2 * inset, 2)),
            top_d=m(round(d - 2 * inset, 2)),
        ),
        profile=solids(
            dict(
                inset=[[0, -3], [0, 0.3], [inset * 0.75, h - 0.35], [inset, h]],
                w=w,
                d=d,
                r=rr,
                **(dict(glow=0.9) if light else {}),
            ),
            dict(cap[0]) if cap else None,
            src="M8+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style=look, **(dict(light=light) if light else {})),
        material=body or "milky clear plastic",
        colour=light or kw.pop("colour"),
        finish=kw.pop("finish", "lit from inside, dark print"),
        motion=TACT,
        refs=[("M8", "plan"), ("HERO", "at an angle")] + refs,
        detail=detail or ["A block with sloping sides, lit all over."],
        build=[f"Rounded box {w} x {d} mm, sides lean in by {inset} mm."],
        **({"light": dict(colour=light, where="whole key")} if light else {}),
        **kw,
    )


OR = "#ffad17"
key("key_cue", "CUE key", 21.5, 9.81, 1.7, 1.42, OR, "CUE", [("C_HP2", "close up"), ("U_FRONT", "on a used unit")])
key(
    "key_midi",
    "MIDI ON/OFF key",
    12.37,
    8.28,
    1.6,
    1.7,
    "#ffe61a",
    None,
    [("C_COL", "same shape")],
    cap=[dict(box=[8.92, 5.21, 0.06], at=[0, 0, 1.6], colour="#3a3a14")],
    tol=0.7,
    detail=["Yellow lit block with a dark field on top and a yellow bar in it."],
)
key(
    "key_color_fx",
    "SOUND COLOR FX key",
    12.01,
    9.15,
    2.0,
    1.2,
    "#f4f6f8",
    None,
    [("C_COL", "close up")],
    cap=[dict(box=[9.6, 6.74, 0.06], r=0.4, at=[0, 0, 2.0], colour="#0c0c0d")],
    tol=0.6,
    detail=["White lit block with a black field on top that carries the name."],
)
key(
    "key_fx_freq",
    "FX FREQUENCY key",
    14.68,
    9.71,
    1.7,
    1.27,
    "#3c8cff",
    None,
    [("C_HP2", "close up")],
    cap=[dict(box=[11.28, 7.17, 0.06], at=[0, 0, 1.7], colour="#0a0d18")],
    tol=0.4,
    detail=["Blue lit block with a dark field on top that carries the name."],
)
key(
    "key_beat",
    "BEAT arrow key",
    18.1,
    8.87,
    2.0,
    0.8,
    None,
    None,
    [("C_HP2", "close up"), ("C_FX", "close up")],
    body="ABS plastic (est)",
    colour="#202022",
    finish="satin black, light grey arrow",
    look="plain",
    detail=["Black block with a triangle on top."],
)
for i, x, y, s, n, ref in (
    [(f"ch{k + 1}.cue", (137.72, 180.9, 223.9, 267.1)[k], 219.11, "mixer", f"Channel {k + 1} cue", "CUE") for k in range(4)]
    + [
        ("master.cue", 306.9, 218.1, "master", "Master cue", "CUE"),
        ("aux.cue", 29.5, 218.9, "mixer", "Aux cue", "CUE"),
        ("link.cue", 87.5, 255.1, "headphones", "Link cue", "LINK CUE"),
    ]
    + [
        (f"headphones2.{a}", 415.9, y, "headphones", f'Second headphones {a.replace("_", " ")}', "SECOND HEADPHONES CUE")
        for a, y in (
            ("ch1_cue", 101.0),
            ("ch2_cue", 129.0),
            ("ch3_cue", 156.8),
            ("ch4_cue", 185.0),
            ("master_cue", 218.9),
            ("link_cue", 247.2),
            ("aux_cue", 274.9),
        )
    ]
):
    P.put("key_cue", i, at(x, y), s, n, cap_text="CUE", light=OR, manual_ref=ref)
for a, x in (("a", 72.64), ("b", 101.6)):
    P.put(
        "key_midi",
        f"usb.midi_{a}",
        at(x, 62.34),
        "usb",
        f"MIDI on/off {a.upper()}",
        label="MIDI ON/OFF",
        light="#ffe61a",
        manual_ref="MIDI ON/OFF",
    )
for t, x, y in (
    ("SPACE", 70.9, 182.92),
    ("DUB ECHO", 87.3, 182.92),
    ("SWEEP", 103.7, 182.92),
    ("NOISE", 70.9, 202.7),
    ("CRUSH", 87.3, 202.7),
    ("FILTER", 103.7, 202.7),
):
    P.put(
        "key_color_fx",
        f'colorfx.{t.lower().replace(" ", "_")}',
        at(x, y),
        "effects",
        f"Sound color FX {t.lower()}",
        cap_text=t,
        group_label="SOUND COLOR FX",
        light="#f4f6f8",
        manual_ref="SOUND COLOR FX",
    )
for t, x in (("LOW", 334.02), ("MID", 353.5), ("HI", 373.0)):
    P.put(
        "key_fx_freq",
        f"beatfx.freq_{t.lower()}",
        at(x, 218.74),
        "effects",
        f"FX frequency {t.lower()}",
        cap_text=t,
        group_label="FX FREQUENCY",
        light="#3c8cff",
        manual_ref="FX FREQUENCY",
    )
P.put("key_beat", "beatfx.beat_left", at(336.2, 176.5), "effects", "Beat, one step down", group_label="BEAT", manual_ref="BEAT")
P.put("key_beat", "beatfx.beat_right", at(370.5, 176.4), "effects", "Beat, one step up", group_label="BEAT", manual_ref="BEAT")


def round_key(id, name, od, d, h, col, refs, cap=None, light=None, dome=0, tol=0.6, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=m(d), h=hs(h, None, tol)),
        dims=dict(opening_dia=m(od), ring_dia=m(od)),
        profile=solids(
            dict(
                rz=[
                    [0, -4],
                    [d / 2, -4],
                    [d / 2, h - 0.8 - dome * 0.5],
                    [d / 2 - 0.7, h - dome * 0.3],
                    [d / 4, h - 0.02],
                    [0, h],
                ],
                **(dict(glow=0.9, colour=light) if light else {}),
            ),
            dict(
                rz=[
                    [d / 2 + 0.15, -4],
                    [od / 2, -4],
                    [od / 2, 0],
                    [od / 2 - 0.4, 0],
                    [d / 2 + 0.3, -1.4],
                    [d / 2 + 0.15, -1.8],
                    [d / 2 + 0.15, -4],
                ],
                colour="#151517",
            ),
            *(cap or []),
            src="M8+HERO",
            tol=0.4,
            base=TOPB,
        ),
        look=dict(type="button", style="round", **(dict(light=light) if light else {})),
        motion=TACT,
        refs=[("M8", "circles"), ("HERO", "at an angle")] + refs,
        colour=col,
        build=["Turn the key and its sloping well."],
        **({"light": dict(colour=light, where="whole key")} if light else {}),
        **kw,
    )


round_key(
    "key_onoff",
    "BEAT FX ON/OFF key",
    19.55,
    15.45,
    2.6,
    "#4aa8ff",
    [("C_HP2", "close up")],
    light="#4aa8ff",
    dome=1,
    tol=1.0,
    material="milky clear plastic",
    finish="lit blue, frosted",
    detail=["Slightly domed blue key in a sloping round well."],
)
round_key(
    "key_send_onoff",
    "SEND/RETURN ON/OFF key",
    18.7,
    14.8,
    2.6,
    "#4aa8ff",
    [("C_SEND", "near the jacks")],
    light="#4aa8ff",
    dome=1,
    tol=1.0,
    material="milky clear plastic",
    finish="lit blue, frosted",
    detail=["As the BEAT FX key, a little smaller."],
)
round_key(
    "key_tap",
    "TAP key",
    17.9,
    11.8,
    1.3,
    "#23232a",
    [("C_HP2", "close up")],
    light="#22b24c",
    cap=[dict(cyl=[9.4, 0.1], at=[0, 0, 1.24], colour="#0c1a10")],
    tol=0.4,
    material="clear plastic with a dark top",
    finish="green lit rim, black top",
    detail=["Dark top with TAP on it, lit green round the rim."],
)
round_key(
    "key_auto",
    "AUTO/TAP key",
    8.9,
    7.08,
    -0.6,
    "#1d1d1f",
    [("C_HP2", "close up")],
    tol=0.4,
    material="ABS plastic (est)",
    finish="satin black",
    detail=["Small black key that lies a little below the panel."],
)
round_key(
    "key_quantize",
    "QUANTIZE key with a red lamp",
    8.9,
    7.08,
    -0.6,
    "#1d1d1f",
    [("C_HP2", "close up")],
    cap=[dict(cyl=[2.6, 0.5], at=[0, 0, -0.8], colour="#ff2b2b", glow=0.8)],
    tol=0.4,
    material="ABS plastic with a lens (est)",
    finish="satin black, red lamp in the middle",
    detail=["Small black key with a red lamp in its middle."],
)
P.put(
    "key_onoff",
    "beatfx.on_off",
    at(353.41, 370.36),
    "effects",
    "Beat FX on/off",
    label="ON/ OFF",
    light="#4aa8ff",
    manual_ref="BEAT FX ON/OFF",
)
P.put(
    "key_send_onoff",
    "send.on_off",
    at(371.0, 66.7),
    "effects",
    "Send/return on/off",
    label="ON/ OFF",
    light="#4aa8ff",
    manual_ref="SEND/RETURN ON/OFF",
)
P.put("key_tap", "beatfx.tap", at(353.6, 194.1), "effects", "Tap the beat", cap_text="TAP", light="#22b24c", manual_ref="TAP")
P.put(
    "key_auto",
    "beatfx.auto_tap",
    at(334.0, 196.8),
    "effects",
    "Tempo by itself or by tapping",
    label="AUTO/TAP",
    manual_ref="AUTO/TAP",
)
P.put(
    "key_quantize",
    "beatfx.quantize",
    at(372.8, 196.6),
    "effects",
    "Quantize, wake up",
    label="QUANTIZE",
    light="#ff2b2b",
    manual_ref="QUANTIZE",
)


# ==== lamps and meters ====================================================================================================
def lens(id, name, w, d, col, txt, refs, rr=0.8, glow=0.6, **kw):
    P.part(
        id,
        name,
        "lens",
        dict(w=m(w), d=m(d), h=est(0.2, "looks flush", 0.2)),
        dims=dict(opening_w=m(w), opening_d=m(d)),
        profile=solids(
            dict(box=[round(w - 0.05, 2), round(d - 0.05, 2), 1.5], r=rr, at=[0, 0, -1.35], **(dict(glow=glow) if glow else {})),
            src="M8+HERO",
            tol=0.3,
            base=TOPB,
        ),
        look=dict(type="led", color=col),
        material="clear plastic with print",
        colour=col,
        refs=[("M8", "outline"), ("HERO", "lit")] + refs,
        light=dict(colour=kw.pop("lit", col), where="whole field"),
        **kw,
    )


lens(
    "lamp_beatfx",
    "BEAT FX lamp",
    19.0,
    4.24,
    "#7fb4ff",
    "BEAT FX",
    [("U_FRONT", "on a used unit")],
    finish="lit light blue, dark blue words",
)
lens("lamp_beatfx_small", "BEAT FX lamp of AUX", 12.0, 3.8, "#7fb4ff", "BEAT FX", [], finish="lit light blue, dark blue words")
lens("lamp_clip", "CLIP lamp", 11.72, 4.24, "#1a0b0c", "CLIP", [], glow=0, lit="#ff2b2b", finish="dark, letters light up red")
lens(
    "lamp_clip_aux",
    "CLIP lamp of AUX",
    12.11,
    3.45,
    "#1a0b0c",
    "CLIP",
    [],
    glow=0,
    lit="#ff2b2b",
    finish="dark, letters light up red",
)
for i, x, y, p in [(f"ch{k + 1}.fx_lamp", (137.8, 181.1, 224.1, 266.9)[k], 233.6, "lamp_beatfx") for k in range(4)] + [
    ("master.fx_lamp", 306.9, 234.0, "lamp_beatfx"),
    ("mic.fx_lamp", 86.9, 162.5, "lamp_beatfx"),
    ("aux.fx_lamp", 29.3, 233.6, "lamp_beatfx_small"),
]:
    P.put(
        p,
        i,
        at(x, y),
        "effects",
        f'Beat FX assigned: {i.split(".")[0]}',
        label="BEAT FX",
        light="#7fb4ff",
        manual_ref="BEAT FX assign lamp",
    )
for i, x, y, p in [(f"ch{k + 1}.clip", (124.41, 167.7, 210.2, 253.0)[k], 52.12, "lamp_clip") for k in range(4)] + [
    ("master.clip", 307.18, 52.46, "lamp_clip"),
    ("aux.clip", 29.14, 119.61, "lamp_clip_aux"),
]:
    P.put(p, i, at(x, y), "mixer", f'Clip lamp: {i.split(".")[0]}', label="CLIP", light="#ff2b2b", manual_ref="CLIP indicator")
P.part(
    "lamp_talkover",
    "Microphone lamp",
    "led",
    dict(dia=m(3.26), h=est(0.8, "small dome", 0.4)),
    dims=dict(opening_dia=m(3.5)),
    profile=solids(
        dict(rz=[[0, -1.5], [1.6, -1.5], [1.6, 0.2], [1.1, 0.65], [0, 0.8]], glow=0.7), src="M8+HERO", tol=0.3, base=TOPB
    ),
    look=dict(type="led", color="#ff2b2b"),
    material="clear red plastic",
    colour="#d81f1f",
    finish="glossy",
    refs=[("M8", "circle"), ("HERO", "red dot")],
    light=dict(colour="#ff2b2b", where="whole lamp"),
)
P.put("lamp_talkover", "mic.lamp", at(108.7, 142.1), "mic", "Microphone lamp", light="#ff2b2b", manual_ref="Microphone indicator")
RED, AMB, GRN = "#ff2a22", "#ff9a16", "#b4e81e"


def meter(id, name, w, L, cols, refs, y0, pitch):
    P.part(
        id,
        name,
        "lens",
        dict(w=m(w), d=m(L), h=est(0.1, "flush or a little sunk", 0.3)),
        dims=dict(
            opening_w=m(w),
            opening_d=m(L),
            segment_w=m(1.99),
            segment_d=m(4.49),
            segment_pitch=m(pitch),
            segments=m(len(cols), "counted", 0),
        ),
        profile=solids(
            dict(box=[w, L, 1.2], r=round(w / 2 - 0.02, 2), at=[0, 0, -1.6]),
            *[
                dict(box=[1.99, 4.49, 0.5], r=0.95, at=[0, round(y0 + pitch * k, 2), -0.5], colour=c, glow=0.8)
                for k, c in enumerate(cols)
            ],
            src="M8+HERO",
            tol=0.3,
            base=TOPB,
        ),
        look=dict(type="led_meter"),
        detail=[f"{cols.count(RED)} red segments at the rear, then {cols.count(AMB)} amber, then {cols.count(GRN)} green."],
        material="clear plastic lenses in a black slot",
        colour="#0b0b0c",
        finish="lit segments, black between them",
        refs=[("M8", "segments"), ("HERO", "colours")] + refs,
        light=dict(colour=GRN, where="each segment"),
    )


meter("meter_channel", "Channel level meter, 15 segments", 3.2, 99.7, [RED] + [AMB] * 4 + [GRN] * 10, [], -45.7, 6.53)
meter("meter_master", "Master level meter, 15 segments", 3.2, 100.7, [RED] * 2 + [AMB] * 4 + [GRN] * 9, [], -46.0, 6.53)
meter("meter_aux", "Aux level meter, 10 segments", 3.0, 67.8, [RED] + [AMB] * 4 + [GRN] * 5, [], -29.5, 6.5)


def leds(x, y, y0, pitch, cols):
    return dict(
        count=len(cols),
        pitch=round(pitch * CT, 3),
        y0=round(pl(y + y0), 2),
        columns=[x],
        w=1.99,
        d=round(4.49 * CT, 2),
        colors=cols,
        shape="rect",
    )


C1, C2, C3 = [RED] + [AMB] * 4 + [GRN] * 10, [RED] * 2 + [AMB] * 4 + [GRN] * 9, [RED] + [AMB] * 4 + [GRN] * 5
for k in range(4):
    P.put(
        "meter_channel",
        f"ch{k + 1}.meter",
        at((119.5, 162.6, 205.8, 248.9)[k], 112.4),
        "mixer",
        f"Channel {k + 1} level",
        type="led_meter",
        leds=leds((119.5, 162.6, 205.8, 248.9)[k], 112.4, -45.7, 6.53, C1),
        manual_ref="Channel level indicator",
    )
P.put(
    "meter_master",
    "master.meter_left",
    at(299.6, 111.75),
    "master",
    "Master level, left",
    type="led_meter",
    leds=leds(299.6, 111.75, -46.0, 6.53, C2),
    manual_ref="Master level indicator",
)
P.put(
    "meter_master",
    "master.meter_right",
    at(314.6, 111.75),
    "master",
    "Master level, right",
    type="led_meter",
    leds=leds(314.6, 111.75, -46.0, 6.53, C2),
    manual_ref="Master level indicator",
)
P.put(
    "meter_aux",
    "aux.meter",
    at(29.3, 163.3),
    "mixer",
    "Aux level",
    type="led_meter",
    leds=leds(29.3, 163.3, -29.5, 6.5, C3),
    manual_ref="AUX level indicator",
)


# ==== slide switches, USB doors ===========================================================================================
def slider(id, name, w, d, bw, bd, h, refs, line_=True, floor=-3.2, detail=None, pos=0):
    P.part(
        id,
        name,
        "switch",
        dict(w=m(w), d=m(d), h=hs(h, "top of the slider", 0.8)),
        dims=dict(opening_w=m(w), opening_d=m(d), slider_w=m(bw), slider_d=m(bd), well_below_panel=est(-floor, "dark well", 1.5)),
        profile=solids(
            dict(box=[w, d, 4.6], r=1.0, at=[0, 0, -4.6]),
            dict(box=[round(w - 2, 2), round(d - 2, 2), 6], r=0.8, at=[0, 0, floor], cut=True),
            dict(inset=[[0, floor], [0, h - 0.5], [0.35, h]], w=bw, d=bd, r=0.4, at=[pos, 0, 0], colour="#2a2a2d"),
            dict(box=[0.7, round(bd - 1.3, 2), 0.1], at=[pos, 0, h - 0.03], colour="#f1f1f1") if line_ else None,
            src="M8+HERO",
            tol=0.5,
            base=TOPB,
        ),
        look=dict(type="switch", style="slide"),
        material="ABS plastic (est)",
        colour="#121214",
        finish="satin black" + (", white line" if line_ else ""),
        motion=dict(kind="slide", axis="x", steps=3 if w > 15 else 2),
        refs=[("M8", "plan"), ("HERO", "at an angle")] + refs,
        detail=detail or ["A small block slides in a rounded well."],
        build=["Rounded well with a block in it."],
    )


slider(
    "switch_assign",
    "Slide switch with three places",
    15.82,
    9.71,
    3.84,
    5.42,
    -0.4,
    [],
    pos=0,
    detail=["Shallow sloping well, dark slot, small block with a white line that lies below the panel."],
)
slider(
    "switch_mono",
    "Small slide switch with two places",
    13.89,
    7.24,
    4.4,
    5.06,
    3.0,
    [],
    line_=False,
    pos=2.2,
    detail=["The block stands out of the panel and has a ridge."],
)
slider(
    "switch_mic",
    "Microphone slide switch",
    20.8,
    7.0,
    5.6,
    5.06,
    3.4,
    [],
    line_=False,
    pos=-1.5,
    detail=["The block stands out of the panel and has a ridge."],
)
for k in range(4):
    P.put(
        "switch_assign",
        f"ch{k + 1}.assign",
        at((138.11, 181.0, 224.0, 267.0)[k], 337.85),
        "mixer",
        f"Channel {k + 1} crossfader side",
        label="A THRU B",
        manual_ref="CROSS FADER ASSIGN",
    )
for i, y, t in (
    ("eq_curve", 291.7, "EQ CURVE"),
    ("ch_fader_curve", 314.7, "CH FADER"),
    ("cross_fader_curve", 338.1, "CROSS FADER"),
):
    P.put("switch_assign", f"master.{i}", at(307.1, y), "master", i.replace("_", " ").capitalize(), manual_ref=t)
P.put(
    "switch_mono",
    "headphones.mono",
    at(87.27, 276.66),
    "headphones",
    "Mono split or stereo",
    label="MONO SPLIT",
    manual_ref="MONO SPLIT, STEREO",
)
P.put(
    "switch_mono",
    "headphones2.mono",
    at(416.1, 301.5),
    "headphones",
    "Second headphones mono split or stereo",
    label="MONO SPLIT",
    manual_ref="SECOND HEADPHONES MONO SPLIT, STEREO",
)
P.put("switch_mono", "send.type", at(341.5, 29.1), "effects", "Send by jack or USB", manual_ref='1/4" JACK, USB')
P.put(
    "switch_mono",
    "send.return_type",
    at(341.5, 43.4),
    "effects",
    "Return type AUX or INSERT",
    label="RETURN TYPE",
    manual_ref="RETURN TYPE",
)
P.put("switch_mic", "mic.switch", at(87.0, 151.1), "mic", "Microphone off, on, talk over", manual_ref="OFF, ON, TALK OVER")


def door(id, name, w, d, iw, ih, iy, ly, lcol, refs):
    P.part(
        id,
        name,
        "socket",
        dict(w=m(w), d=m(d), h=est(0.2, "frame looks flush", 0.3)),
        dims=dict(
            opening_w=m(w), opening_d=m(d), door_w=m(iw), door_d=m(ih), door_below_panel=est(1.2, "lies in the frame", 0.7)
        ),
        profile=solids(
            dict(inset=[[0, -6], [0, -0.2], [0.3, 0.15]], w=w - 0.04, d=d - 0.04, r=1.8),
            dict(box=[round(w - 2.3, 2), round(d - 3.2, 2), 6], r=1.6, at=[0, 0, -1.6], cut=True),
            dict(box=[iw, ih, 1.2], r=0.6, at=[0, iy, -1.8], colour="#19191b"),
            dict(cyl=[6.6, 3], at=[0, round(iy + ih / 2 + 1.0, 2), -1.2], cut=True),
            dict(box=[round(iw - 0.3, 2), 1.6, 0.4], r=0.7, at=[0, ly, -1.6], colour=lcol, glow=0.5),
            src="M8+HERO",
            tol=0.5,
            base=TOPB,
        ),
        look=dict(type="socket", style="usb door"),
        standard="usb-b" if w < 20 else "usb-a",
        material="ABS plastic (est)",
        colour="#1a1a1c",
        finish="glossy black door",
        refs=[("M8", "outline, door, finger notch, lamp"), ("HERO", "closed")] + refs,
        detail=[
            "A door with a round notch for the finger covers the socket; a narrow lamp lies in front of it.",
            "The socket under the door is not seen in any picture.",
        ],
    )


door("usb_door", "Door over a USB type B socket", 18.24, 25.46, 14.13, 16.6, -2.85, 10.1, "#e8d21e", [("M9", "USB terminal")])
door(
    "usb_door_send",
    "Door over the USB socket of SEND/RETURN",
    21.86,
    25.43,
    17.17,
    14.8,
    -4.5,
    6.9,
    "#dfe3e8",
    [("C_SEND", "near the jacks")],
)
for a, x in (("a", 72.7), ("b", 101.7)):
    P.put(
        "usb_door",
        f"usb.port_{a}",
        at(x, 37.87),
        "usb",
        f"USB {a.upper()} for a computer",
        label=a.upper(),
        group_label="USB",
        manual_ref="USB terminal",
    )
P.put(
    "usb_door_send",
    "send.usb",
    at(371.06, 34.26),
    "effects",
    "USB for a device with effects",
    manual_ref="USB port of SEND/RETURN",
)


# ==== faders ==============================================================================================================
def cap(id, name, w, d, h, turn):
    q = dict(turn=90) if turn else {}
    span = w if turn else d
    prof = lambda t: [
        [-t, 0.5],
        [-t, 1.6],
        [-t + 1.35, h - 0.7],
        [-t + 2.0, h],
        [t - 2.0, h],
        [t - 1.35, h - 0.7],
        [t, 1.6],
        [t, 0.5],
    ]
    a = (d if turn else w) / 2
    L = dict(
        box=[round(w - 0.6, 2), 0.94, 0.14] if turn else [0.91, round(d - 0.6, 2), 0.14], at=[0, 0, h - 0.08], colour="#f4f4f4"
    )
    ends = [
        dict(
            box=[0.16, 0.94, h - 2.2] if turn else [0.94, 0.16, h - 2.2],
            at=[s * (w / 2 - 0.02), 0, 1.4] if turn else [0, s * (d / 2 - 0.02), 1.4],
            colour="#f4f4f4",
        )
        for s in (1, -1)
    ]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=m(w),
                d=m(d),
                h=sv(h, "silhouette of the crossfader cap on the side render; the channel caps look equally high", 0.5),
                color="#17171a",
                finish="satin black",
                line=True,
                line_color="#f4f4f4",
            )
        ),
        dims=dict(top_len=est(round(2 * a - 4, 1), "both long sides lean in", 0.8), line_w=m(0.94)),
        profile=solids(dict(pts=prof(a), d=span, **q), L, *ends, src="M8+SIDE+HERO", tol=0.5, base=TOPB),
        look=dict(type="fader_cap", style="tall wedge", line_color="#f4f4f4"),
        material="ABS plastic (est)",
        colour="#17171a",
        finish="satin black, white line over the top and down both ends",
        motion=dict(kind="slide", axis="y" if turn else "x", travel_mm=m(43.5 if turn else 44, "first to last scale line", 0.5)),
        refs=[("M8", "plan"), ("HERO", "large and clear"), ("SIDE", "height of the crossfader cap")],
        detail=[
            "A tall flat wedge; the two broad sides lean in toward the top.",
            "The white line runs over the top and down both narrow ends.",
        ],
        build=["Pull the end outline, inlay the white line."],
    )


cap("fader_cap", "Channel fader cap", 20.45, 9.04, 15.0, True)
cap("cross_cap", "Crossfader cap", 8.77, 19.8, 15.0, False)
for k in range(4):
    P.put(
        "fader_cap",
        f"ch{k + 1}.fader",
        at((137.71, 180.6, 223.5, 266.65)[k], 285.4),
        "mixer",
        f"Channel {k + 1} fader",
        type="channel_fader",
        orientation="vertical",
        slot=dict(x=(137.71, 180.6, 223.5, 266.65)[k], y0=pl(259.9), y1=pl(310.84), w=2.95),
        scale_lines="eleven lines, 4.35 mm apart, on both sides of the slot, figures 10 to 0",
        manual_ref="Channel faders",
    )
P.put(
    "fader_cap",
    "aux.fader",
    at(29.05, 286.2),
    "mixer",
    "Aux fader",
    type="channel_fader",
    orientation="vertical",
    slot=dict(x=29.05, y0=pl(260.7), y1=pl(311.6), w=2.95),
    scale_lines="as on the channel faders",
    manual_ref="AUX fader",
)
P.put(
    "cross_cap",
    "mixer.crossfader",
    at(202.6, 375.39),
    "mixer",
    "Crossfader",
    type="crossfader",
    slot=dict(y=pl(375.39), x0=176.3, x1=228.9, w=2.86),
    scale_lines="eleven upright lines, 4.5 mm apart",
    manual_ref="Crossfader",
)
P.part(
    "fader_slot",
    "Dark slot under a fader cap",
    "other",
    dict(w=m(2.95), d=m(50.94), h=est(3, "depth hidden", 2)),
    profile=solids(dict(box=[2.9, 50.9, 0.4], at=[0, 0, -2.6]), src="M8", tol=0.5, base=TOPB),
    look=dict(type="rubber"),
    material="dust brush or dark plastic (est)",
    colour="#050506",
    finish="matt",
    refs=[("HERO", "slots look black"), ("M8", "slots")],
)
for i, x, y in [(f"ch{k + 1}", (137.71, 180.6, 223.5, 266.65)[k], 285.4) for k in range(4)] + [("aux", 29.05, 286.2)]:
    P.place("fader_slot", f"panel.slot_{i}", m(x), m(pl(y)), 0, on_top=True, parent="body")

# ==== BEAT FX field =======================================================================================================
P.part(
    "fx_glass",
    "Window of the BEAT FX display",
    "panel",
    dict(w=m(56.8), d=m(49.9), h=est(1.5, "thickness hidden", 0.8)),
    dims=dict(
        opening_w=m(56.8), opening_d=m(49.9), upper_edge_below_panel=est(1.5, "the rear edge dips in a shallow curve", 0.8)
    ),
    profile=solids(
        dict(pts=[[-24.9, -3.2], [-24.9, -1.5], [-14, -0.9], [0, -0.25], [24.9, -0.05], [24.9, -3.2]], d=56.7, turn=90),
        dict(box=[40.4, 31.0, 2], r=0.6, at=[0, -1.8, -0.95], cut=True),
        dict(box=[40.4, 31.0, 0.3], at=[0, -1.8, -1.6], colour="#0b0c0f"),
        src="M8+HERO",
        tol=0.8,
        base=TOPB,
    ),
    look=dict(type="bezel"),
    material="clear plastic over black (est)",
    colour="#0b0b0d",
    finish="satin black, sinks toward the rear edge",
    refs=[("M8", "outline"), ("HERO", "rear edge sinks into the panel"), ("C_FX", "close up")],
    detail=["Black field that sinks toward the rear; two blue-white LCD windows lie in it, X-PAD is printed below them."],
)
P.place("fx_glass", "beatfx.window", m(353.5), m(pl(108.6)), 0, on_top=True, parent="panel.right")
P.part(
    "fx_lcd",
    "BEAT FX display, one of two rows",
    "display",
    dict(w=m(34.6), d=m(12.9), h=est(0.3, "only its surface is seen", 0.2)),
    look=dict(type="display", style="segment LCD", color="#8fd0ea"),
    material="LCD",
    colour="#8fd0ea",
    finish="light blue, white signs",
    refs=[("C_FX", "close up"), ("HERO", "SPIRAL, 123 BPM; 1/2 3/4 1")],
    detail=["Upper row: effect name, AUTO, tempo figure, BPM. Lower row: beat fractions with a bar, SHORT, TIME, LONG."],
    light=dict(colour="#8fd0ea", where="whole field"),
)
P.put(
    "fx_lcd",
    "beatfx.display_upper",
    at(353.6, 99.6),
    "effects",
    "Beat FX display, effect and tempo",
    h_seat=-1.25,
    manual_ref="Main unit display",
)
P.put(
    "fx_lcd",
    "beatfx.display_lower",
    at(353.6, 113.9),
    "effects",
    "Beat FX display, beat fraction",
    h_seat=-1.25,
    manual_ref="Main unit display",
)
P.part(
    "x_pad",
    "X-PAD touch strip",
    "strip",
    dict(w=m(54.7), d=m(32.2), h=est(0.3, "nearly flush, in a frame", 0.3)),
    dims=dict(opening_w=m(54.7), opening_d=m(32.2), active_w=m(52.6), active_d=m(27.1), beat_boxes=m(8, "counted", 0)),
    profile=solids(
        dict(inset=[[0, -2], [0, 0.1], [0.3, 0.3]], w=54.66, d=32.16, r=0.8),
        dict(box=[52.6, 27.1, 2], r=0.6, at=[0, -0.55, -0.15], cut=True),
        dict(box=[52.6, 27.1, 0.3], r=0.6, at=[0, -0.55, -0.3], colour="#0a0a0c"),
        dict(box=[51.0, 2.0, 0.06], r=0.9, at=[0, -1.3, 0.0], colour="#e9e9ee", glow=0.5),
        src="M8+HERO",
        tol=0.5,
        base=TOPB,
    ),
    look=dict(type="touch_strip"),
    material="clear plastic over black (est)",
    colour="#0a0a0c",
    finish="gloss black, silver dotted boxes",
    refs=[("M8", "outline"), ("C_FX", "close up"), ("HERO", "light strip between two rows of boxes")],
    detail=["Eight boxes with dotted frames name the beat fractions; a bright bar runs between the two rows."],
    light=dict(colour="#e9e9ee", where="bar"),
)
P.put(
    "x_pad",
    "beatfx.x_pad",
    at(353.6, 151.3),
    "effects",
    "X-PAD: beat fraction by touch",
    type="touch_strip",
    label="X-PAD",
    manual_ref="X-PAD",
)


# ==== sockets on the panel and the front ==================================================================================
def comb(id, name, dia, src, tol, refs, face, n=0.6):
    q = dia / 2
    return P.part(
        id,
        name,
        "socket",
        dict(
            dia=(r if face else m)(dia),
            **(
                dict(protrude=est(n, "ring looks a little raised", 0.4))
                if face
                else dict(h=hs(n, "ring stands a little above the panel", 0.5))
            ),
        ),
        dims=dict(
            inner_dia=(r if face else m)(19.3 if face else 19.4, None, 0.4), jack_dia=est(6.4, "6.3 mm jack in the middle", 0.2)
        ),
        profile=solids(
            dict(rz=[[0, -6], [q, -6], [q, n - 0.3], [q - 0.4, n], [q - 1.6, n], [q - 2.0, -0.6], [q - 2.0, -3], [0, -3]]),
            dict(cyl=[2 * q - 6.6, 3.2], at=[0, 0, -3], colour="#28282b"),
            dict(cyl=[6.4, 8], at=[0, 0, -4.5], cut=True),
            *[dict(cyl=[3.2, 8], at=[a, b, -4.5], cut=True) for a, b in ((-5.0, 0), (5.0, 0), (0, 5.0))],
            dict(cyl=[2 * q - 7, 0.3], at=[0, 0, -4.8], colour="#050505"),
            src=src,
            tol=tol,
            base=TOPB,
        ),
        look=dict(type="socket", style="xlr combo"),
        standard="xlr-combo",
        material="plastic",
        colour="#19191b",
        finish="satin black",
        refs=refs,
        detail=["Round XLR and 6.3 mm combo socket: three pin holes and the jack in the middle."],
    )


comb(
    "combo_aux",
    "AUX combo socket",
    22.9,
    "M8+HERO",
    0.5,
    [("M8", "circles"), ("C_AUX", "close up"), ("HERO", "two of them")],
    False,
)
P.put(
    "combo_aux",
    "aux.in_l",
    at(29.4, 28.7),
    "mixer",
    "Aux in, left or mono",
    label="L (MONO)",
    group_label="AUX",
    manual_ref="AUX terminals",
)
P.put("combo_aux", "aux.in_r", at(29.2, 68.4), "mixer", "Aux in, right", label="R", group_label="AUX", manual_ref="AUX terminals")
P.part(
    "screw_socket",
    "Small cross-head screw of a socket",
    "screw",
    dict(dia=r(5.48), h=est(1.4, "round head", 0.4)),
    profile=solids(
        dict(rz=[[0, -2], [1.4, -2], [1.4, 0], [2.74, 0], [2.7, 0.5], [1.9, 1.15], [0, 1.4]]),
        *[dict(q, at=[0, 0, 0.55]) for q in cross],
        src="M6+M8",
        tol=0.3,
        base="panel or wall",
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#1d1d20",
    finish="black zinc, a little shiny",
    refs=[("M6", "beside every XLR and RJ45 socket"), ("HERO", "beside the AUX sockets")],
)
for k, (x, y) in enumerate(((19.8, 18.0), (39.2, 39.5), (19.5, 57.7), (38.9, 79.1))):
    P.place("screw_socket", f"aux.screw_{k + 1}", m(x), m(pl(y)), 0.02, on_top=True, face="top", parent="panel.rear_left")
JACK = lambda o, i, ring, z: solids(
    dict(rz=[[i, -9], [o, -9], [o, z - 0.25], [o - 0.3, z], [i + 1.1, z], [i + 1.0, -0.5], [i, -0.5], [i, -9]], colour="#19191b"),
    dict(rz=[[i, -1.2], [i + 1.0, -1.2], [i + 1.0, 0.1], [i, 0.1], [i, -1.2]], colour=ring, metal=True),
    dict(cyl=[2 * i, 0.3], at=[0, 0, -8.8], colour="#040404"),
    src="M8+HERO",
    tol=0.4,
    base=TOPB,
)
P.part(
    "jack_send",
    "6.3 mm jack of SEND and RETURN",
    "socket",
    dict(dia=m(10.93), h=hs(0.4, "collar", 0.4)),
    dims=dict(opening_dia=m(10.93), hole_dia=m(6.07)),
    profile=JACK(5.46, 3.03, "#d9b46a", 0.4),
    look=dict(type="socket", style="jack 6.3"),
    standard="jack-6.3",
    material="metal collar in a plastic ring",
    colour="#c9a45c",
    finish="gold ring, black hole",
    refs=[("M8", "circles"), ("C_SEND", "close up"), ("HERO", "four of them")],
    detail=["Gold ring in a black collar."],
)
for i, x, y, t, g in (
    ("send_l", 406.6, 28.6, "L (MONO)", "SEND"),
    ("send_r", 425.4, 28.6, "R", "SEND"),
    ("return_l", 406.3, 62.4, "L (MONO)", "RETURN"),
    ("return_r", 425.2, 62.4, "R", "RETURN"),
):
    P.put(
        "jack_send",
        f"send.{i}",
        at(x, y),
        "effects",
        f'{g.capitalize()} jack, {"left or mono" if "MONO" in t else "right"}',
        label=t,
        group_label=g,
        manual_ref=f"{g} terminals",
    )
P.put("jack_send", "headphones.jack_63", at(87.2, 378.1), "headphones", "Headphones, 6.3 mm", label="PHONES", manual_ref="PHONES")
P.part(
    "jack_mini",
    "3.5 mm headphones jack",
    "socket",
    dict(dia=m(8.95), h=est(0.3, "collar", 0.3)),
    dims=dict(opening_dia=m(8.95), hole_dia=m(3.6, None, 0.5), inner_ring_dia=m(4.97)),
    profile=JACK(4.47, 1.8, "#2a2a2c", 0.3),
    look=dict(type="socket", style="mini jack"),
    standard="mini-jack-3.5",
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[("M8", "circles"), ("HERO", "front left")],
)
P.put("jack_mini", "headphones.jack_35", at(87.0, 360.2), "headphones", "Headphones, 3.5 mm", label="PHONES", manual_ref="PHONES")
P.part(
    "jack_front",
    "6.3 mm jack of the second headphones",
    "socket",
    dict(dia=m(10.9, "width in the front edge drawing", 0.5), protrude=est(0.3, "collar", 0.3)),
    profile=JACK(5.46, 3.03, "#d9b46a", 0.3),
    look=dict(type="socket", style="jack 6.3"),
    standard="jack-6.3",
    material="metal collar in a plastic ring",
    colour="#c9a45c",
    finish="gold ring, black hole",
    refs=[("HERO", "front wall, right"), ("M6", "front corner sketch")],
)
P.put(
    "jack_front",
    "headphones2.jack",
    (m(416.9), hs(55.4)),
    "front",
    "Second headphones",
    face="front",
    label="PHONES",
    manual_ref="SECOND HEADPHONES terminal",
)

# ==== rear ================================================================================================================
RFACE = dict(face="rear")
PUT = ("label", "group_label", "manual_ref")


def rpart(id, name, size, prof, refs, dims=None, look=None, kind="socket", **kw):
    P.part(id, name, kind, size, dims=dims or {}, look=look or dict(type="socket"), profile=prof, refs=refs, **kw)


def rput(id, cid, x, z, title, **kw):
    P.put(id, cid, (r(x, "middle"), r(z, "middle")), "rear", title, **RFACE, **kw)


def rca(col, o=5.56):
    return solids(
        dict(
            rz=[
                [0, -3],
                [o, -3],
                [o, 0.3],
                [o - 0.4, 0.8],
                [4.8, 0.8],
                [4.8, 1.6],
                [4.2, 2.0],
                [4.2, 7.6],
                [3.45, 7.6],
                [3.45, 0.3],
                [0, 0.3],
            ],
            colour="#cda954",
            metal=True,
        ),
        dict(rz=[[1.6, 0.3], [3.45, 0.3], [3.45, 7.2], [1.6, 7.2], [1.6, 0.3]], colour=col),
        src="M6+REAR",
        tol=0.6,
        base=WALL,
    )


for id, n, c, d in (
    ("rca_white", "RCA socket, white", "#efefea", 11.11),
    ("rca_red", "RCA socket, red", "#d3202c", 11.11),
    ("rca_orange", "RCA socket, orange", "#f08030", 11.6),
):
    rpart(
        id,
        n,
        dict(dia=r(d), protrude=est(7.6, "top render shows them 4 to 12 mm behind the edge", 2)),
        rca(c, d / 2),
        [("M6", "circles"), ("REAR", "colour"), ("C_REAR", "close up")],
        dims=dict(shell_dia=r(8.7), hole_dia=r(3.09)),
        look=dict(type="socket", style="rca", color=c),
        standard="rca",
        material="gold-plated shell, coloured plastic",
        colour="#cda954",
        finish="gold, bright",
    )
for k, (xl, xp) in enumerate(((137.6, 151.6), (177.7, 191.7), (217.65, 231.68), (257.52, 271.56))):
    for w, x in (("line", xl), ("phono", xp)):
        rput(
            "rca_white",
            f"rear.ch{k + 1}_{w}_l",
            x,
            100.5,
            f"Channel {k + 1} {w}, left",
            label="L",
            group_label=f"CH{k + 1} {w.upper()}",
            manual_ref=f"{w.upper()} terminals",
        )
        rput(
            "rca_red",
            f"rear.ch{k + 1}_{w}_r",
            x,
            86.8,
            f"Channel {k + 1} {w}, right",
            label="R",
            group_label=f"CH{k + 1} {w.upper()}",
            manual_ref=f"{w.upper()} terminals",
        )
for i, x, t in (("master2", 223.64, "MASTER 2"), ("rec", 209.44, "REC OUT")):
    rput("rca_white", f"rear.{i}_l", x, 34.0, f"{t} left", label="L", group_label=t, manual_ref=f"{t} terminals")
    rput("rca_red", f"rear.{i}_r", x, 19.88, f"{t} right", label="R", group_label=t, manual_ref=f"{t} terminals")
for i, x, z in (("ch2", 94.06, 34.0), ("ch1", 79.86, 34.0), ("ch4", 94.06, 19.88), ("ch3", 79.86, 19.88)):
    rput(
        "rca_orange",
        f"rear.digital_{i}",
        x,
        z,
        f"Digital in, {i.upper()}",
        label=i.upper(),
        group_label="DIGITAL IN",
        manual_ref="DIGITAL IN terminals",
    )
rpart(
    "xlr_out",
    "XLR output socket, three pins",
    dict(dia=r(21.93), protrude=est(0.8, "ring", 0.4)),
    solids(
        dict(
            rz=[[0, -10], [10.96, -10], [10.96, 0.5], [10.6, 0.8], [8.3, 0.8], [8.0, 0.5], [8.0, -9], [0, -9]],
            colour="#4a4a4e",
            metal=True,
        ),
        *[
            dict(rz=[[0, -9], [1.15, -9], [1.15, -1.2], [0.7, -0.8], [0, -0.8]], at=[a, b, 0], colour="#d9b25a", metal=True)
            for a, b in ((-4.05, 0), (4.05, 0), (0, 4.0))
        ],
        dict(box=[6.4, 0.7, 0.3], at=[0, -8.9, 0.75], colour="#c9c9cb"),
        src="M6+REAR",
        tol=0.5,
        base=WALL,
    ),
    [("M6", "circles"), ("REAR", "straight"), ("C_REAR", "close up")],
    dims=dict(inner_dia=r(16.23)),
    look=dict(type="socket", style="xlr male"),
    standard="xlr-3-male",
    material="metal shell, gold pins",
    colour="#4a4a4e",
    finish="dark grey metal",
)
for i, x, z, t, g in (
    ("master1_r", 275.73, 25.82, "R", "MASTER 1"),
    ("master1_l", 250.08, 25.79, "L", "MASTER 1"),
    ("booth_r", 183.12, 26.03, "R", "BOOTH"),
    ("booth_l", 157.2, 26.03, "L", "BOOTH"),
    ("digital_out", 120.48, 26.03, "MASTER OUT", "DIGITAL OUT"),
):
    rput(
        "xlr_out",
        f"rear.{i}",
        x,
        z,
        f"{g.capitalize()} {t}" if t != "MASTER OUT" else "Digital master out, AES/EBU",
        label=t,
        group_label=g,
        manual_ref=f"{g} terminals",
    )
comb("combo_mic", "MIC1 combo socket", 23.16, "M6+REAR", 0.5, [("M6", "circles"), ("REAR", "straight")], True)
rput("combo_mic", "rear.mic1", 84.17, 94.87, "Microphone 1", label="MIC 1", manual_ref="MIC1 terminal")
hexa = [[round(8.3 * math.cos(math.radians(60 * k)), 2), round(8.3 * math.sin(math.radians(60 * k)), 2)] for k in range(6)]
rpart(
    "jack_mic2",
    "MIC2 6.3 mm jack with a six-sided nut",
    dict(dia=r(16.67, "corners of the nut"), protrude=est(4.5, "nut and collar", 1.5)),
    solids(
        dict(
            xy=hexa,
            h=2.4,
            holes=[
                [
                    [round(5.7 * math.cos(math.radians(10 * k)), 2), round(5.7 * math.sin(math.radians(10 * k)), 2)]
                    for k in range(36)
                ]
            ],
            colour="#d6d6d8",
            metal=True,
        ),
        dict(rz=[[3.2, -6], [5.8, -6], [5.8, 4.2], [5.5, 4.5], [4.4, 4.5], [3.2, 4.3], [3.2, -6]], colour="#19191b"),
        dict(rz=[[3.2, 3.6], [4.3, 3.6], [4.3, 4.6], [3.2, 4.6], [3.2, 3.6]], colour="#d9b25a", metal=True),
        dict(cyl=[6.4, 0.3], at=[0, 0, -5.8], colour="#040404"),
        src="M6+REAR",
        tol=0.6,
        base=WALL,
    ),
    [("M6", "nut and circles"), ("REAR", "straight")],
    dims=dict(collar_dia=r(11.77), hole_dia=r(6.4)),
    look=dict(type="socket", style="jack 6.3"),
    standard="jack-6.3",
    material="metal nut, plastic collar",
    colour="#d6d6d8",
    finish="bright nut, black collar, gold ring",
)
rput("jack_mic2", "rear.mic2", 116.5, 86.7, "Microphone 2", label="MIC 2", manual_ref="MIC2 terminal")
tab = [[-3.6, -9.0], [3.6, -9.0], [4.6, -11.5], [4.6, -15.2], [3.2, -16.4], [-3.2, -16.4], [-4.6, -15.2], [-4.6, -11.5]]
rpart(
    "rj45_shell",
    "RJ45 network socket in a round metal shell",
    dict(dia=r(21.3, "metal ring", 0.8), protrude=est(2.0, "ring and release tab", 1)),
    solids(
        dict(
            rz=[[8.4, -8], [10.65, -8], [10.65, 1.4], [10.2, 2.0], [9.0, 2.0], [8.4, 1.2], [8.4, -8]],
            colour="#cfcfd2",
            metal=True,
        ),
        dict(cyl=[16.8, 6.5], at=[0, 0, -6.5], colour="#232326"),
        dict(box=[11.6, 8.2, 9], at=[0, 0.1, -5.6], cut=True),
        dict(box=[6.2, 11.0, 9], at=[0, 1.6, -5.6], cut=True),
        dict(box=[11.8, 10, 0.4], at=[0, 1, -6.2], colour="#070707"),
        *[dict(box=[0.35, 1.8, 3], at=[round(-3.57 + 1.02 * k, 2), -3.0, -5], colour="#c99a3e", metal=True) for k in range(8)],
        dict(xy=[[a, b] for a, b in tab], h=1.3, at=[0, 0, 1.0], colour="#dedee1", metal=True),
        src="M6+REAR",
        tol=0.6,
        base=WALL,
    ),
    [("M6", "circles and tab"), ("REAR", "straight"), ("C_REAR", "close up")],
    dims=dict(inner_dia=r(16.2), port_w=r(12.32), port_h=r(10.42)),
    look=dict(type="socket", style="ethercon"),
    standard="rj45",
    material="metal shell",
    colour="#cfcfd2",
    finish="bright nickel, black inside",
    detail=["Round lockable shell; a wide release tab stands at the top."],
)
for i, x, z, t, g in (
    ("extension", 309.78, 58.28, "EXTENSION", "LINK"),
    ("link_ch4", 264.55, 58.91, "CH4", "LINK"),
    ("link_ch3", 224.72, 58.91, "CH3", "LINK"),
    ("link_ch2", 184.63, 58.91, "CH2", "LINK"),
    ("link_ch1", 144.69, 58.91, "CH1", "LINK"),
    ("internet", 74.16, 58.43, "INTERNET", None),
):
    rput(
        "rj45_shell",
        f"rear.{i}",
        x,
        z,
        f"Network, {t}",
        label=t,
        manual_ref=f"{g or t} terminal",
        **(dict(group_label=g) if g else {}),
    )
rpart(
    "bnc",
    "WORD CLOCK BNC socket",
    dict(dia=r(11.4, "outer ring", 0.6), protrude=est(11, "usual BNC length", 4)),
    solids(
        dict(rz=[[0, 0], [5.7, 0], [5.7, 1.6], [4.8, 1.8], [4.8, 11], [4.1, 11], [4.1, 3], [0, 3]], colour="#d2d2d5", metal=True),
        dict(cyl=[2, 1.4], at=[-4.6, 0, 7.5], axis=[-1, 0, 0], colour="#d2d2d5", metal=True),
        dict(cyl=[2, 1.4], at=[4.6, 0, 7.5], axis=[1, 0, 0], colour="#d2d2d5", metal=True),
        dict(cyl=[4.7, 6.5], at=[0, 0, 3], colour="#e8e8e8"),
        dict(cyl=[1.2, 7.2], at=[0, 0, 3], colour="#d9b25a", metal=True),
        src="M6+REAR",
        tol=1,
        base=WALL,
    ),
    [("M6", "circles"), ("REAR", "straight"), ("C_DIG", "close up")],
    dims=dict(shell_dia=r(9.61)),
    look=dict(type="socket", style="bnc"),
    standard="bnc",
    material="nickel-plated metal",
    colour="#d2d2d5",
    finish="bright",
)
rput(
    "bnc",
    "rear.word_clock",
    114.37,
    50.81,
    "Word clock in",
    label="IN",
    group_label="WORD CLOCK",
    manual_ref="WORD CLOCK IN terminal",
)
rpart(
    "switch_75",
    "75 ohm slide switch",
    dict(w=r(6.05), hgt=r(3.35), protrude=est(0.3, "nearly flush", 0.3)),
    solids(
        dict(box=[6.05, 3.35, 3], r=0.4, at=[0, 0, -2.8]),
        dict(box=[5.2, 2.5, 3], at=[0, 0, -1.5], cut=True),
        dict(box=[2.5, 2.4, 2.0], at=[-1.2, 0, -1.6], colour="#3b3b3e"),
        src="M6+REAR",
        tol=0.4,
        base=WALL,
    ),
    [("M6", "outline"), ("C_DIG", "close up")],
    kind="switch",
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#0f0f10",
    finish="satin black",
)
rput(
    "switch_75",
    "rear.clock_75",
    95.51,
    50.06,
    "75 ohm end resistor, off or on",
    label="75Ω",
    group_label="WORD CLOCK",
    manual_ref="75Ω selector switch",
)
rpart(
    "gnd_screw",
    "SIGNAL GND screw",
    dict(dia=r(12.34), protrude=photo(11.5, "M8", "y -11.1 to 0.4 in the drawing from above", 1.5)),
    solids(
        dict(rz=[[0, 0], [2.5, 0], [2.5, 2.0], [6.17, 2.0], [6.17, 10.6], [5.6, 11.5], [0, 11.5]], colour="#d4d2ca", metal=True),
        *[
            dict(box=[0.35, 0.5, 8.4], at=[round(a, 2), round(b, 2), 2.1], turn=round(360 * k / 30), cut=True)
            for k, (a, b) in enumerate(around(30, 6.2))
        ],
        src="M6+M8",
        tol=0.6,
        base=WALL,
    ),
    [("M6", "circles"), ("REAR", "spun top"), ("HERO", "knurled side")],
    look=dict(type="terminal"),
    standard="ground-terminal",
    material="nickel-plated brass (est)",
    colour="#d4d2ca",
    finish="bright, knurled side, spun top",
    kind="terminal",
)
rput(
    "gnd_screw",
    "rear.gnd_right",
    310.52,
    110.75,
    "Signal ground of CH3 and CH4",
    label="SIGNAL GND",
    manual_ref="SIGNAL GND terminal",
)
rput(
    "gnd_screw",
    "rear.gnd_left",
    119.98,
    110.65,
    "Signal ground of CH1 and CH2",
    label="SIGNAL GND",
    manual_ref="SIGNAL GND terminal",
)
rpart(
    "power_switch",
    "POWER switch in its guard",
    dict(w=r(23.75), hgt=r(21.4), protrude=est(2.5, "the two guard ribs", 1.5)),
    solids(
        dict(box=[23.75, 21.4, 1.0], r=1.2),
        dict(box=[17.3, 21.0, 4], at=[0, 0, -2], cut=True),
        dict(box=[17.3, 21.4, 0.4], at=[0, 0, -2.2], colour="#0d0d0e"),
        dict(box=[1.69, 21.4, 2.5], at=[-9.5, 0, 0]),
        dict(box=[1.69, 21.4, 2.5], at=[9.5, 0, 0]),
        dict(inset=[[0, -2], [0, 1.0], [0.8, 1.8]], w=15.88, d=11.7, r=0.96, at=[0, 0, 0], colour="#39393c"),
        src="M6+REAR",
        tol=0.6,
        base=WALL,
    ),
    [("M6", "outline"), ("REAR", "straight"), ("C_POW", "close up")],
    kind="switch",
    dims=dict(key_w=r(15.88), key_h=r(11.7)),
    look=dict(type="switch", style="push"),
    material="ABS plastic",
    colour="#19191b",
    finish="satin black key",
)
rput("power_switch", "rear.power", 359.03, 44.38, "Power on and off", label="POWER", manual_ref="POWER switch")
IEC = [[-10.6, 5.4], [-6.2, 7.6], [6.2, 7.6], [10.6, 5.4], [10.6, -7.6], [-10.6, -7.6]]
rpart(
    "iec_inlet",
    "Mains inlet, IEC C14, with two ears",
    dict(w=r(48.7, "ear to ear", 0.6), hgt=r(23.36), protrude=est(3.0, "raised collar", 1.5)),
    solids(
        dict(
            xy=[
                [-24.3, 0],
                [-22.6, 3.4],
                [-14.5, 10.6],
                [14.5, 10.6],
                [22.6, 3.4],
                [24.3, 0],
                [22.6, -3.4],
                [14.5, -10.6],
                [-14.5, -10.6],
                [-22.6, -3.4],
            ],
            h=1.6,
            colour="#3a3a3d",
        ),
        dict(inset=[[0, 0], [0, 2.4], [0.6, 3.0]], w=31.2, d=23.36, r=5.1, colour="#3a3a3d"),
        dict(xy=[[-a, -b] for a, b in [(p[0] * 1.13, p[1] * 0.92) for p in IEC]], h=20, at=[0, 0, -12], cut=True),
        dict(box=[26, 16, 0.4], at=[0, 0, -12.4], colour="#101011"),
        *[
            dict(box=[2.0, 4.0, 8], at=[a, b, -12.2], colour="#e0e0e2", metal=True)
            for a, b in ((-7.0, -1.8), (7.0, -1.8), (0, 2.2))
        ],
        *[dict(cyl=[7.26, 1.0], at=[a, 0, 1.4], colour="#1d1d20") for a in (-20.73, 20.73)],
        src="M6+REAR",
        tol=0.8,
        base=WALL,
    ),
    [("M6", "outline"), ("REAR", "straight"), ("C_POW", "close up")],
    dims=dict(ear_screw_pitch=r(41.47), collar_w=r(31.27)),
    look=dict(type="socket", style="iec"),
    standard="iec-c14",
    material="plastic",
    colour="#3a3a3d",
    finish="satin dark grey",
)
rput("iec_inlet", "rear.ac_in", 359.29, 19.85, "AC IN, mains", label="AC IN", manual_ref="AC IN")
rpart(
    "lock_slot",
    "Security slot",
    dict(w=r(3.13), hgt=r(7.17), protrude=est(0, "an opening", 0.3)),
    solids(dict(box=[3.13, 7.17, 0.3], r=1.0, at=[0, 0, -2.3], colour="#020202"), src="M6", tol=0.3, base=WALL),
    [("M6", "outline"), ("REAR", "straight")],
    kind="other",
    look=dict(type="socket", style="security slot"),
    standard="kensington-slot",
    material="opening in the sheet",
    colour="#020202",
    finish="dark hole",
)
rput("lock_slot", "rear.lock", 379.46, 83.53, "Security slot", manual_ref="Kensington security slot")
SOCK = [
    (285.6, 35.69),
    (265.86, 15.95),
    (259.95, 35.66),
    (240.21, 15.92),
    (193.0, 35.9),
    (173.25, 16.16),
    (167.07, 35.9),
    (147.33, 16.16),
    (130.35, 35.9),
    (110.61, 16.16),
    (319.54, 68.38),
    (299.8, 48.64),
    (274.38, 69.0),
    (254.64, 49.26),
    (234.69, 69.0),
    (214.95, 49.26),
    (194.25, 69.0),
    (174.51, 49.26),
    (154.74, 69.0),
    (135.0, 49.26),
    (84.06, 68.52),
    (64.32, 48.78),
    (94.0, 105.7),
    (74.1, 83.0),
]
for k, (x, z) in enumerate(SOCK):
    P.place("screw_socket", f"rear.socket_screw_{k + 1}", r(x), 0.02, r(z), face="rear", parent="body")
P.part(
    "screw_rear",
    "Cross-head screw of the rear wall",
    "screw",
    dict(dia=r(6.3), protrude=est(1.8, "round head", 0.5)),
    profile=solids(
        dict(rz=[[0, -2], [1.6, -2], [1.6, 0], [3.15, 0], [3.1, 0.6], [2.2, 1.5], [0, 1.8]]),
        *[dict(q, at=[0, 0, 0.9]) for q in cross],
        src="M6",
        tol=0.4,
        base="wall",
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#1d1d20",
    finish="black zinc, a little shiny",
    refs=[("M6", "circles"), ("REAR", "straight")],
)
px = lambda x: round(445 - (x - 2) / 7.855, 1)
pz = lambda y: round(58.3 + (940 - y) / 7.9, 1)  # straight rear render, pixels -> mm (checked on six sockets)
RS = [(144.65, 93.68), (184.75, 93.68), (224.61, 93.54), (264.61, 93.65), (287.0, 112.56), (87.0, 26.94), (216.6, 26.6)] + [
    (px(a), pz(b))
    for a, b in (
        (452, 512),
        (409, 1085),
        (515, 1057),
        (843, 1057),
        (457, 1329),
        (1239, 1329),
        (2407, 1329),
        (3043, 1329),
        (3088, 1087),
        (2672, 567),
        (3044, 510),
        (2655, 968),
    )
]
for k, (x, z) in enumerate(RS):
    P.place("screw_rear", f"rear.screw_{k + 1}", r(x, None, 0.5), 0.02, r(z, None, 0.5), face="rear", parent="body")
P.part(
    "screw_leg",
    "Large screw in a sunk ring on the leg cover",
    "screw",
    dict(dia=r(9.9, "ring"), protrude=sv(4.0, "black heads behind the leg on the side render", 0.8)),
    dims=dict(head_dia=r(6.6, None, 0.5)),
    profile=solids(
        dict(rz=[[0, 0], [4.95, 0], [4.95, 0.4], [4.4, 0.4], [3.6, 0.1], [3.3, 0.1], [3.2, 2.6], [2.2, 3.7], [0, 4.0]]),
        *[dict(q, at=[0, 0, 3.0]) for q in cross],
        src="M6+SIDE",
        tol=0.6,
        base="cover",
    ),
    look=dict(type="screw", style="cross"),
    material="steel, black",
    colour="#1d1d20",
    finish="black",
    refs=[("REAR", "two on each leg"), ("SIDE", "they stand out")],
)
for k, (x, z) in enumerate(((420.4, 98.2), (420.4, 45.7), (24.6, 98.2), (24.6, 45.7))):
    P.place(
        "screw_leg",
        f"hinge.screw_{k + 1}",
        r(x, None, 0.5),
        -54.4,
        r(z, None, 0.5),
        face="rear",
        parent="hinge.leg_right" if x > 200 else "hinge.leg_left",
    )
P.part(
    "cable_eye",
    "Hook for a cable tie beside the AC and MASTER sockets",
    "other",
    dict(
        w=photo(7.6, "REAR", "bright piece", 0.5), hgt=photo(6.4, "REAR", None, 0.5), protrude=est(3, "bent out of the sheet", 2)
    ),
    profile=solids(
        dict(box=[7.6, 6.4, 3.0], r=1.0), dict(box=[4.2, 2.6, 5], at=[0, 2.4, -1], cut=True), src="REAR+M6", tol=0.8, base=WALL
    ),
    look=dict(type="chassis"),
    material="steel sheet (est)",
    colour="#efeff0",
    finish="shown white in the render; the drawing shows an open hook",
    refs=[("REAR", "three of them"), ("M6", "outline")],
)
for k, (a, b) in enumerate(((522, 1126), (836, 1126), (1656, 1334))):
    P.place(
        "cable_eye",
        f"rear.eye_{k + 1}",
        photo(px(a), "REAR", None, 0.5),
        0,
        photo(pz(b), "REAR", None, 0.5),
        face="rear",
        parent="body",
    )

# ==== printing ============================================================================================================
RAWT = json.load(open(f"{P.raw}/work/top.json"))
F = RAWT["features"]
TX = [t for t in RAWT["text"] if t["y"] > 0]
FIX = {
    "BALANCE": "BALANCED",
    "UNBALANCE": "UNBALANCED",
    "EQ  CURVE": "EQ CURVE",
    "CH  FADER": "CH FADER",
    "CROSS  FADER": "CROSS FADER",
    "CROSS  FADER ASSIGN": "CROSS FADER ASSIGN",
    "ON/ OFF": "ON/OFF",
    "X- PAD": "X-PAD",
    "MIC1": "MIC 1",
    "MIC2": "MIC 2",
}
HID = [
    (18.4, 5.4),
    (35.1, 5.4),
    (405.2, 5.1),
    (422.0, 5.1),
    (405.3, 40.1),
    (422.1, 40.1),
]  # words of another field that lie under the grey bars of the drawing


def ink(t):
    s, x, y = t["text"], t["x"], t["y"]
    if s == "CUE" and t["size_mm"] > 3.9:
        return dict(level=1.75, color="#a3260c")
    if s in ("SPACE", "DUB", "ECHO", "SWEEP", "NOISE", "CRUSH", "FILTER") and x < 110:
        return dict(level=2.1, color="#f4f6f8")
    if s in ("LOW", "MID", "HI") and 215 < y < 221 and x > 320:
        return dict(level=1.8, color="#d6e6ff")
    if s == "TAP":
        return dict(level=1.4, color="#35e070")
    if s == "BEAT FX" and t["size_mm"] < 3:
        return dict(level=0.2, color="#0b2a8f")
    if s == "CLIP":
        return dict(level=0.2, color="#ff3b30")
    if s in ("ISO", "ISOLATOR"):
        return dict(level=0.03, color="#1a1a1b")
    if 135 < y < 168 and 326 < x < 381:
        return dict(level=0.06, color="#e9e9ee")
    return dict(color=LEG)


seen = set()


def word(s, x, y, w, size, **k):
    h = size * 0.716
    P.text(s, [m(round(x - w / 2, 2)), m(pl(y - h / 2)), m(round(x + w / 2, 2)), m(pl(y + h / 2))], src="M8", **k)


for t in TX:
    k = (t["text"], round(t["x"]), round(t["y"]))
    if (
        "Square" in t["font"]
        or k in seen
        or any(abs(t["x"] - a) < 1 and abs(t["y"] - b) < 1 and t["text"] in ("SEND", "/ RETURN") for a, b in HID)
    ):
        continue
    if t["text"] in ("BALANCE",) and t["x"] > 200:
        s = "BALANCE"
    else:
        s = FIX.get(t["text"], t["text"])
    if t["text"] == "/" or s == "-" or s == "26":
        continue
    seen.add(k)
    word(s.replace("-", "−") if re.fullmatch(r"-\d+", s) else s, t["x"], t["y"], t["w"], t["size_mm"], **ink(t))
for x in CX:
    for y in (104.7, 135.1, 165.7):
        word("−26/", x - 8.4, y, 6.4, 2.7, color=LEG)
for s, x, y, w, z in (
    ("POWER", 350, 6.4, 12.5, 3.0),
    ('1/4" JACK', 332.2, 22.7, 11.5, 2.7),
    ("USB", 346.6, 22.7, 5.0, 2.7),
    ("RETURN TYPE", 340.9, 35.4, 17, 2.7),
    ("AUX", 334.5, 38.2, 5.5, 2.7),
    ("INSERT", 349.5, 38.2, 8.5, 2.7),
    ("OFF", 79.5, 142.5, 5.4, 2.7),
    ("ON", 87.5, 142.5, 4.4, 2.7),
    ("TALK OVER", 99.3, 142.5, 14.0, 2.7),
    ("AUTO", 333.9, 186.3, 8.0, 2.8),
    ("/TAP", 333.9, 189.3, 7.0, 2.8),
    ("QUANTIZE", 373.0, 186.3, 14.0, 2.8),
    ("UTILITY", 373.6, 189.3, 11.0, 2.8),
    ("PROFESSIONAL MIXER", 409.5, 381.1, 38, 3.1),
    ("DJM-TOUR1", 410, 386.8, 36.5, 6.0),
    ("1", 153.9, 43.2, 5, 14),
    ("2", 196.1, 43.2, 7.5, 14),
    ("3", 238.6, 43.2, 7.5, 14),
    ("4", 281.4, 43.2, 7.5, 14),
):
    word(s, x, y, w, z, color=LEG)
P.print("printed_box", [m(366.6), m(pl(201.8)), m(378.8), m(pl(205.4))], "HERO", corner_r=0.3, color="#ececec")
word("WAKE UP", 372.7, 203.6, 10.2, 2.4, color="#1a1a1b", level=0.03)
for x in (154.0, 197.1, 240.3, 283.4):
    P.print("printed_box", [m(x - 3.1), m(pl(123.8)), m(x + 3.1), m(pl(127.2))], "M8", corner_r=0.2, color="#ececec")
P.print("printed_box", [m(291.6), m(pl(280.6)), m(307.4), m(pl(284.4))], "M8", corner_r=0.2, color="#ececec")
# shapes: scales, signs, lines
SKIP = [
    (148, 36, 160, 50.5),
    (190, 36, 203, 50.5),
    (232, 36, 246, 50.5),
    (275, 36, 289, 50.5),
    (180, 3, 260, 16),
    (326, 20, 356, 40),
    (75, 140, 107.0, 145),
    (326, 183, 382, 206),
    (388, 377, 441, 391),
    (160, 354, 246, 362),
    (340, 2, 357, 9),
    (2, 352, 50, 372),
    (324, 79, 383, 172.5),
    (62, 25, 112, 50),
]
KNOBS = [
    (x, y, q)
    for y, q, xs in (
        (35.5, 8.4, [a for a, _ in SEL]),
        (63.9, 7.1, (137.5, 180.7, 223.9, 267.0)),
        (93.5, 8.1, CX),
        (123.9, 8.1, CX),
        (154.4, 8.1, CX),
        (192.0, 8.8, (138.1, 181.4, 224.5, 268.2)),
        (219.1, 11, (137.7, 180.9, 223.9, 267.1, 306.9, 29.5)),
        (337.85, 8.3, (138.1, 181, 224, 267)),
    )
    for x in xs
] + [
    (29.06, 102.5, 7.1),
    (74.9, 92.4, 6.6),
    (98.9, 92.4, 6.6),
    (87, 112.6, 6.6),
    (87.1, 129.7, 6.6),
    (87.3, 226.9, 8.1),
    (86.8, 300.1, 8.1),
    (87.2, 329.5, 8.1),
    (87.0, 360.2, 5),
    (87.2, 378.1, 6),
    (307, 34.8, 8),
    (307.1, 192.5, 8),
    (306.9, 260.7, 8),
    (341.5, 66.4, 8.1),
    (371, 66.7, 9.6),
    (353.5, 244.8, 8.1),
    (353.6, 273.4, 8.1),
    (353.7, 303.5, 8.1),
    (353.5, 337.8, 8.1),
    (353.4, 370.4, 10),
    (416, 326.3, 8.1),
    (415.9, 354.6, 8.1),
    (29.4, 28.7, 12.8),
    (29.2, 68.4, 12.8),
    (307.1, 291.7, 8.1),
    (307.1, 314.7, 8.1),
    (307.1, 338.1, 8.1),
    (87.3, 276.7, 7.2),
    (341.5, 29.1, 7.2),
    (341.5, 43.4, 7.2),
    (416.1, 301.5, 7.2),
    (87, 151.1, 10.5),
    (72.6, 62.3, 6.3),
    (101.6, 62.3, 6.3),
    (87.5, 255.1, 11),
    (371.1, 34.3, 12),
]
CALL = [(t["x"], t["y"]) for t in TX if "Square" in t["font"]]
RECT = [
    (18, 211, 41, 226),
    (401, 94, 431, 107),
    (401, 122, 431, 135),
    (401, 150, 431, 163),
    (401, 178, 431, 191),
    (401, 212, 431, 226),
    (401, 241, 431, 254),
    (401, 268, 431, 281),
    (62, 176, 112, 209.5),
    (325, 211, 382, 225),
    (117.5, 60, 121.6, 163),
    (160.7, 60, 164.6, 163),
    (203.8, 60, 207.8, 163),
    (246.9, 60, 250.9, 163),
    (297.5, 60, 317, 163),
    (27, 129, 31.5, 198),
    (118, 49, 131, 55),
    (161, 49, 174, 55),
    (204, 49, 217, 55),
    (247, 49, 260, 55),
    (300.5, 49, 314, 55),
    (22, 117, 36, 122),
    (126, 230, 149, 237),
    (170, 230, 192, 237),
    (213, 230, 235, 237),
    (256, 230, 278, 237),
    (296, 230, 318, 237),
    (22, 230, 36, 237),
    (76, 159, 98, 166),
    (62, 24, 82, 51),
    (92, 24, 112, 51),
    (127, 302.5, 149.5, 312.5),
    (170, 302.5, 192, 312.5),
    (213, 302.5, 235, 312.5),
    (256, 302.5, 278, 312.5),
    (18, 303, 40, 313),
    (175.5, 365, 185.5, 386),
]


def inside(f, B):
    return any(a <= f["x"] <= c and b <= f["y"] <= d for a, b, c, d in B)


dots, marks, seenF = {}, {}, set()
near = lambda x, y: min(range(len(KNOBS)), key=lambda i: math.hypot(KNOBS[i][0] - x, KNOBS[i][1] - y))
for f in F:
    if f.get("fill") != "#231f20" or f.get("stroke") or f["y"] < 10 or f["y"] > 392 or max(f["w"], f["h"]) > 14.5:
        continue
    if (
        inside(f, SKIP + RECT)
        or any(math.hypot(f["x"] - a, f["y"] - b) < q for a, b, q in KNOBS)
        or any(abs(f["x"] - a) < 3.6 and abs(f["y"] - b) < 3.6 for a, b in CALL)
    ):
        continue
    key_ = (round(f["x"], 1), round(f["y"], 1), round(f["w"], 1))
    if key_ in seenF:
        continue
    seenF.add(key_)
    i = near(f["x"], f["y"])
    if f["kind"] == "circle" and f["w"] < 1.35:
        dots.setdefault((i, round(f["w"], 1)), []).append([round(f["x"], 2), pl(f["y"])])
    elif f.get("pts") and len(f["pts"]) > 2:
        marks.setdefault(i, []).append([[round(a, 2), pl(b)] for a, b in f["pts"]])
    else:
        marks.setdefault(i, []).append(
            [[round(a, 2), pl(b)] for a, b in ((f["x0"], f["y0"]), (f["x1"], f["y0"]), (f["x1"], f["y1"]), (f["x0"], f["y1"]))]
        )
bb = lambda q, e=0: [
    round(min(a for a, _ in q) - e, 2),
    round(min(b for _, b in q) - e, 2),
    round(max(a for a, _ in q) + e, 2),
    round(max(b for _, b in q) + e, 2),
]
for (i, d), q in dots.items():
    P.print("printed_dots", bb(q, d / 2), "M8", points=q, dot_mm=d, color=LEG)
for i, O in marks.items():
    P.print(
        "printed_icon", bb([p for o in O for p in o]), "M8", icon="scale marks and signs round the control", outlines=O, color=LEG
    )


def bar(x0, y0, x1, y1, src="M8", **k):
    P.print("printed_fill", [m(x0), m(pl(y0)), m(x1), m(pl(y1))], src, **dict(dict(color=LEG), **k))


for x in (58.15, 115.15, 289.95, 321.45, 386.9):
    bar(x - 0.55, 14.8, x + 0.55, 372.2)
for x in (159.15, 202.35, 245.25):
    bar(x - 0.35, 30.1, x + 0.35, 161.6 if x == 202.35 else 241.4)
    bar(x - 0.35, 246, x + 0.35, 260.6)
    bar(x - 0.35, 311.5, x + 0.35, 346.5)
bar(202.0, 177.2, 202.7, 241.4)


def hatch(x0, y0, x1, y1, gap=None, col="#a5a6a9", st=1.3):  # white dots of about 0.5 mm in a square grid; the word stands free
    P.print(
        "printed_dots",
        [m(x0), m(pl(y0)), m(x1), m(pl(y1))],
        "HERO+FLAT",
        points=[
            [round(x0 + 0.6 + i * st, 2), pl(y0 + 0.6 + j * st)]
            for j in range(int((y1 - y0 - 0.6) / st) + 1)
            for i in range(int((x1 - x0 - 0.6) / st) + 1)
            if not (gap and gap[0] < x0 + 0.6 + i * st < gap[1])
        ],
        dot_mm=0.5,
        color=col,
    )


for x0, y0, x1, y1, g in (
    (3.1, 2.4, 55, 7.8, (23.6, 34)),
    (61.2, 15, 113.2, 20, (81.5, 92)),
    (61.1, 69, 113.2, 74.1, (83, 92.5)),
    (61.1, 243.3, 113.1, 249.1, (81.5, 92.5)),
    (61.1, 262.3, 113.2, 267.9, (73, 102.5)),
    (323.3, 14.4, 382.2, 19.2, (336, 369.5)),
    (389.9, 2.4, 441.9, 7.5, (409, 422)),
    (390, 37.3, 442, 42.4, (406.5, 425)),
    (390.1, 79.8, 442, 84.9, (391, 440.5)),
    (325, 79.3, 382.3, 83.1, (344, 362.5)),
):
    hatch(x0, y0, x1, y1, g)
for x in CX:
    hatch(x - 20.2, 174.8, x + 20.0, 208.7, None, "#77787b", 1.6)
hatch(61.0, 174.3, 113.0, 241.7, None, "#77787b", 1.6)
P.print(
    "printed_path",
    [m(0.1), m(pl(237.4)), m(49.8), m(pl(337))],
    "M8+HERO",
    points=[
        [x, pl(y)]
        for x, y in (
            (0.4, 237.4),
            (18, 237.4),
            (21.5, 240.9),
            (35.5, 240.9),
            (39, 237.4),
            (49.6, 237.4),
            (49.6, 336.9),
            (39.6, 336.9),
            (36, 333.5),
            (21.3, 333.5),
            (17.7, 336.9),
            (0.4, 336.9),
        )
    ],
    line_mm=0.3,
    color="#050506",
)
P.print("printed_frame", [m(117.6), m(pl(244.3)), m(287.5), m(pl(392.9))], "M8", line_mm=0.35, corner_r=1, color="#050506")
P.print("printed_frame", [m(324.4), m(pl(83.0)), m(382.5), m(pl(208.1))], "M8", line_mm=0.35, corner_r=0.5, color="#050506")
for x, y0, n, st in [(q, 263.6, 11, 4.4) for q in (137.7, 180.6, 223.5, 266.65)] + [(29.05, 264.4, 11, 4.4)]:
    P.print(
        "printed_lines",
        [m(x - 13.8), m(pl(y0 - 0.3)), m(x + 13.8), m(pl(y0 + st * (n - 1) + 0.3))],
        "M8",
        points=[
            [round(a, 2), pl(y0 + st * k), round(b, 2), pl(y0 + st * k)]
            for k in range(n)
            for a, b in ((x - 13.8, x - 1.9), (x + 1.9, x + 13.8))
        ],
        line_mm=0.4,
        color=LEG,
    )
P.print(
    "printed_lines",
    [m(179.8), m(pl(363.8)), m(225.4), m(pl(386.9))],
    "M8",
    points=[
        [round(180.14 + 4.5 * k, 2), pl(a), round(180.14 + 4.5 * k, 2), pl(b)]
        for k in range(11)
        for a, b in ((363.9, 373.5), (377.3, 386.9))
    ],
    line_mm=0.4,
    color=LEG,
)
P.print(
    "printed_lines",
    [m(130.0), m(pl(350)), m(275.2), m(pl(352.2))],
    "M8",
    points=[
        [130.2, pl(351.8), 180, pl(351.8)],
        [226.8, pl(351.8), 275, pl(351.8)],
        [130.2, pl(350.1), 130.2, pl(351.8)],
        [275, pl(350.1), 275, pl(351.8)],
    ],
    line_mm=0.35,
    color=LEG,
)
for x in (138.11, 181.0, 224.0, 267.0):
    P.print(
        "printed_dots",
        [m(x - 4), m(pl(330.7)), m(x + 4), m(pl(331.9))],
        "M8",
        points=[[round(x - 3.3, 2), pl(331.3)], [x, pl(331.3)], [round(x + 3.3, 2), pl(331.3)]],
        dot_mm=1.0,
        color=LEG,
    )
for s in (1, -1):
    P.print(
        "printed_icon",
        [m(353.6 - 17.3 * s - 2), m(pl(174.8)), m(353.6 - 17.3 * s + 2), m(pl(178.1))],
        "M8+HERO",
        icon="triangle",
        outlines=[
            [
                [353.6 - 17.3 * s + 1.7 * s, pl(174.9)],
                [353.6 - 17.3 * s - 1.9 * s, pl(176.45)],
                [353.6 - 17.3 * s + 1.7 * s, pl(178.0)],
            ]
        ],
        level=2.05,
        color="#d9d9da",
    )
for i, (a, b) in enumerate([(x, y) for y in (142.4, 157.5) for x in (333.3, 346.3, 359.6, 372.6)]):
    P.print(
        "printed_frame",
        [m(a - 5.6), m(pl(b - 4.5)), m(a + 5.6), m(pl(b + 4.5))],
        "M8+C_FX",
        line_mm=0.5,
        corner_r=0.2,
        level=0.06,
        color="#b9babd",
    )
P.brand([m(186), m(pl(4)), m(254), m(pl(15))], "HERO", "maker name at the rear of the channel strips")
P.brand([m(180.5), m(pl(356.5)), m(224), m(pl(360))], "HERO", "name of the crossfader system")
P.brand([m(8), m(pl(359)), m(44.5), m(pl(369.5))], "HERO", "round sign and name of the maker's club service")
P.brand(
    [m(196.5), hs(dpl(43), None, 2), m(246), hs(dpl(36), None, 2)],
    "FLAT",
    "software name with its six-sided sign, below the screen",
    on="display",
)
P.brand([hs(135), hs(45), hs(310), hs(66)], "HERO", "large maker name on the front wall", face="front")
P.text("PHONES", [hs(411.2), hs(65.3), hs(422.6), hs(67.6)], src="HERO", face="front", color=LEG)
RR = dict(face="rear", color="#ececec")


def rl(*L, w=0.45):
    P.print(
        "printed_lines",
        [
            min(min(q[0], q[2]) for q in L),
            min(min(q[1], q[3]) for q in L),
            max(max(q[0], q[2]) for q in L),
            max(max(q[1], q[3]) for q in L),
        ],
        "M6+REAR",
        points=[list(q) for q in L],
        line_mm=w,
        **RR,
    )


def rfill(x0, z0, x1, z1):
    P.print("printed_fill", [r(x0), r(z0), r(x1), r(z1)], "M6+REAR", corner_r=0.8, **RR)


def rt(t, x, z, size=2.5, w=None, dark=False):
    w = w or len(t) * size * 0.74
    h = size * 0.72
    P.text(
        t,
        [
            photo(round(x - w / 2, 1), "REAR", None, 0.4),
            photo(round(z - h / 2, 1), "REAR", None, 0.4),
            photo(round(x + w / 2, 1), "REAR", None, 0.4),
            photo(round(z + h / 2, 1), "REAR", None, 0.4),
        ],
        src="REAR",
        face="rear",
        color="#19191b" if dark else "#ececec",
    )


def frame(x0, z0, x1, z1):
    rl((x0, z0, x1, z0), (x0, z0, x0, z1), (x1, z0, x1, z1))


frame(126.0, 80.0, 282.1, 111.9)
rfill(126.0, 111.9, 282.1, 116.5)
rl(*[(x, 80.0, x, 112) for x in (164.7, 205.0, 244.7)])
frame(107.1, 80.2, 125.7, 98.6)
rfill(107.0, 98.6, 125.8, 102.6)
frame(56.3, 80.6, 99.8, 111.0)
rfill(56.3, 111.0, 99.8, 114.5)
frame(124.4, 45.7, 331.2, 69.9)
for a, b in ((124.4, 134.9), (154.6, 174.8), (194.6, 214.9), (234.6, 254.7), (274.5, 299.9), (319.6, 331.2)):
    rfill(a, 69.9, b, 73.9)
rl(*[(x, 47.8, x, 68.5) for x in (163.64, 203.92, 243.64, 281.13)])
frame(89.7, 45.7, 122.9, 69.9)
rfill(89.7, 69.9, 122.9, 73.9)
frame(56.0, 45.7, 88.3, 69.9)
rfill(56.0, 69.9, 70.4, 73.9)
rfill(83.4, 69.9, 88.3, 73.9)
frame(235.9, 9.3, 331.8, 40.0)
rfill(235.9, 40.0, 331.8, 43.8)
frame(200.2, 9.3, 235.9, 40.0)
rfill(216.7, 40.0, 235.3, 43.8)
rfill(200.4, 40.0, 216.1, 43.8)
rl((216.4, 9.3, 216.4, 40))
frame(142.6, 9.3, 199.1, 40.0)
rfill(142.6, 40.0, 199.1, 43.8)
frame(107.8, 9.3, 134.8, 40.0)
rfill(107.9, 40.0, 134.8, 43.8)
frame(56.0, 9.3, 107.2, 40.0)
rfill(56.0, 40.0, 107.3, 43.8)
for k, x in enumerate((145.3, 184.8, 224.8, 263.9)):
    rt(f"CH {k + 1}", x, 114.2, 3.8, 10.5, True)
    rt("PHONO", x + 7.6, 109.3, 2.4, 9.6)
    rt("LINE", x - 6.3, 109.3, 2.4, 6.0)
    rt("L", x + 0.4, 105.7, 2.4, 1.6)
    rt("R", x + 0.3, 83.2, 2.4, 2.0)
for t, x, z, s, w, d in (
    ("SIGNAL", 300.2, 113.6, 2.4, 10.0, 0),
    ("GND", 297.6, 110.8, 2.4, 6.2, 0),
    ("SIGNAL", 109.6, 113.6, 2.4, 10.0, 0),
    ("GND", 107.4, 110.8, 2.4, 6.2, 0),
    ("MIC 2", 116.5, 100.6, 3.0, 8.4, 1),
    ("BALANCED", 116.5, 97.0, 2.4, 13.6, 0),
    ("MIC 1", 78.0, 112.8, 3.2, 8.6, 1),
    ("BALANCED", 65.7, 108.6, 2.4, 13.6, 0),
    ("LINK", 203.9, 71.9, 3.4, 8.1, 1),
    ("EXTENSION", 291.0, 65.8, 3.0, 15.2, 0),
    ("CH4", 249.8, 65.8, 3.2, 6.9, 0),
    ("CH3", 209.6, 65.8, 3.2, 6.9, 0),
    ("CH2", 169.7, 65.8, 3.2, 6.9, 0),
    ("CH1", 129.9, 65.8, 3.2, 6.9, 0),
    ("WORD CLOCK", 106.3, 71.9, 3.4, 23.9, 1),
    ("IN", 114.5, 59.7, 2.7, 2.7, 0),
    ("75Ω", 95.7, 59.6, 2.7, 5.2, 0),
    ("OFF", 99.0, 55.2, 2.7, 5.4, 0),
    ("ON", 93.2, 55.2, 2.7, 4.0, 0),
    ("INTERNET", 63.0, 72.0, 3.0, 13.1, 1),
    ("MASTER 1", 284.3, 42.0, 3.3, 16.8, 1),
    ("MASTER 2", 226.0, 42.0, 3.3, 15.9, 1),
    ("REC OUT", 208.2, 42.0, 3.2, 14.0, 1),
    ("BOOTH", 171.0, 42.0, 3.4, 12.0, 1),
    ("DIGITAL OUT", 120.9, 42.0, 3.3, 21.4, 1),
    ("DIGITAL IN", 81.1, 42.0, 3.4, 17.8, 1),
    ("AES/EBU", 112.6, 38.0, 2.4, 9.2, 0),
    ("MASTER OUT", 124.3, 11.4, 2.6, 17.6, 0),
    ("CH2", 103.2, 38.0, 2.4, 5.7, 0),
    ("CH1", 70.9, 38.0, 2.4, 5.7, 0),
    ("CH4", 103.1, 11.4, 2.4, 5.7, 0),
    ("CH3", 71.0, 11.4, 2.4, 5.7, 0),
    ("POWER", 358.7, 57.6, 3.0, 12.7, 0),
    ("OFF", 374.8, 57.9, 2.5, 5.4, 0),
    ("ON", 375.4, 53.3, 2.5, 4.1, 0),
    ("AC IN", 390.8, 30.2, 3.0, 9.3, 0),
    ("R", 267.1, 36.3, 2.6, 2.0, 0),
    ("L", 241.0, 36.3, 2.6, 1.6, 0),
    ("L", 232.0, 36.3, 2.6, 1.6, 0),
    ("R", 232.0, 14.3, 2.6, 2.0, 0),
    ("L", 202.6, 36.3, 2.6, 1.6, 0),
    ("R", 202.7, 14.3, 2.6, 2.0, 0),
    ("R", 174.4, 36.3, 2.6, 2.0, 0),
    ("L", 148.3, 36.3, 2.6, 1.6, 0),
    ("1GND", 318.3, 26.8, 2.5, 7.7, 0),
    ("2 HOT", 301.7, 26.8, 2.5, 7.8, 0),
    ("3 COLD", 310.4, 20.3, 2.5, 10.2, 0),
):
    rt(t, x, z, s, w, bool(d))
P.brand([r(332.5), r(107.0), r(381.5), r(114.5)], "M6", "maker name", face="rear")
P.print(
    "printed_icon",
    [r(377.6), r(88.5), r(381.4), r(93.8)],
    "REAR",
    icon="padlock with a K",
    outlines=[
        [[377.6, 88.5], [381.4, 88.5], [381.4, 92.0], [377.6, 92.0]],
        [[378.3, 92.0], [380.7, 92.0], [380.7, 93.4], [380.1, 93.8], [378.9, 93.8], [378.3, 93.4]],
    ],
    **RR,
)
for x, z in ((305.7, 111.9), (115.0, 111.9)):
    rl((x, z, x - 2.6, z), (x - 2.6, z, x - 2.6, z - 3.0), (x - 4.2, z - 3.0, x - 1.0, z - 3.0), w=0.3)
P.print(
    "printed_dots",
    [r(90.2), r(46.2), r(122.4), r(69.4)],
    "REAR",
    points=[
        [round(91 + 1.6 * i, 2), round(47 + 1.6 * j, 2)]
        for i in range(20)
        for j in range(14)
        if not (105.5 < 91 + 1.6 * i < 122 and 47 + 1.6 * j < 61.5) and not (91 < 91 + 1.6 * i < 103 and 47 < 47 + 1.6 * j < 62)
    ],
    dot_mm=0.4,
    face="rear",
    color="#b8b8ba",
)


# ==== proof, words ========================================================================================================
def load(p, d):
    if not os.path.exists(p):
        return d
    with open(p) as f:
        return json.load(f)


FL = "work/flat.json"
if os.path.exists(f"{P.raw}/{FL}"):
    P.flat_file("FLAT", FL, note=load(f"{P.raw}/work/flat-note.json", {}).get("note", ""))
for k, n in (("hero", load(f"{P.raw}/work/hero-note.json", {}).get("note", "")),):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json", note=n)
P.gaps = [
    "Bottom picture: looked for (maker pages, shops, used units) and not found.",
    "Inside picture: looked for and not found; the maker shows one bare circuit board only.",
    "Underside: no picture found. Feet and rails are known only from the side render and the rear drawing; x of the front feet, vents, labels and screws of the floor are not known.",
    "Left end: no picture found. Screws, hand hollow and hinge cap are a mirror image of the right end.",
    "The maker's own specification page could not be opened (access refused); width, depth, height and weight come from a review that repeats them. The manual has no page with sizes.",
    "No service manual, no exploded view and no spare part list were found, so there are no maker part numbers.",
    "Depth of the screen below the face of the display (3.1 mm) and its height (168 mm) come from one drawing and one render that differ by about 2 mm.",
    "USB sockets under the doors: not seen open.",
    "Depth of the hand hollow, of the slide switch wells and of the socket holes: only seen dark.",
    "How far the RCA, XLR, BNC and network sockets stand out of the rear wall: from the short pieces seen behind the edge in the drawing from above, or usual size (est).",
    'The manual prints "5 V 2.1 A" on the USB door of SEND/RETURN; the maker\'s render shows no such words there. It was left out.',
    "Colours are read from renders, not measured.",
    "Pose of the display: one of many. The packet gives the pose of the angle render (58.5 degrees); drawing p.6 and p.8 show it at about 46 to 49 degrees.",
]
P.brief = dict(
    summary="A heavy black four-channel mixer for the stage, 445 mm wide, with a panel that slopes 5 degrees and a 13-inch class touch display that folds down over it on two thick hinge posts; orange lit CUE keys, white-skirted EQ knobs, silver COLOR knobs, tall flat fader caps and a rear wall full of XLR, RCA and locking network sockets.",
    start_from="Nothing in the packets shares its case. RCA, XLR, RJ45 and combo sockets are standard pieces that other mixers of the library may already have.",
    new_shapes=[
        "Folding display: housing, sunk frame, shoulders and round hinge bar, all given in a section (u, v) that can be turned about one axis from 0 to 172 degrees.",
        "Leg with a round hinge post and a slot for the arm.",
        "Tall wedge fader cap with a white line over the top and both ends.",
        "Selector knob with a ridge between two hollow sides.",
        "Round lockable network socket with a release tab.",
    ],
)
P.play = [
    "CUE keys send a channel to the first headphones; the orange column on the right does the same for the second headphones.",
    "COLOR knobs work with the lit SOUND COLOR FX key; PARAMETER changes its depth.",
    "BEAT FX: choose the effect and the channel with the two selectors, the beat on the X-PAD or with the arrows, then press ON/OFF.",
    "Display: touch the tabs for browsing or waveforms; slide the unlock piece beside the left post to open it.",
    "CROSS FADER ASSIGN gives each channel to side A, side B or past the crossfader.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
