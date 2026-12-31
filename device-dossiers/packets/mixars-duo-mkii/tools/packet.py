"""Mixars Duo MKII, 2 channel battle mixer for Serato DJ (2017).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/mixars-duo-mkii)
Places and most outlines come from the maker's own line drawings (hardware guide p.4 and p.6: top, front, rear; one scale each, fitted on the
published width of 265 mm), checked on straight photos of the top, the front and the rear. The first Duo has the same top panel and front: its printed marks lie on
the MKII pictures within 0.5 px, so its straight photos are used for these two sides. The crossfader is the MKII's own (Galileo).
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "mixars-duo-mkii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN = "manual/duo-hardware-guide-en-fr-d-it-es.pdf"
P.source(
    "MTOP",
    MAN,
    page=6,
    title="Hardware guide p.6: top view, line drawing, with everything that stands out at the front and the rear",
    tag="drw",
    tol=0.3,
)
P.source("MFR", MAN, page=4, title="Hardware guide p.4: front and rear, line drawings", tag="drw", tol=0.3)
P.source("SPEC", MAN, page=6, title="Hardware guide p.6: dimensions, weight, power")
P.source("MCTL", MAN, page=5, title="Hardware guide p.5: what every control does")
P.source(
    "SPEC2", "manual/n_20190110151922_DUO-Tech-Details.pdf", page=2, title="Tech details p.2: the same dimensions and weight"
)
P.source("MIDI", "manual/mixer-duo-audio-routing-and-midi-map.pdf", title="Audio routing and MIDI map: lights and pad colours")
for k, f, t in (
    ("TOP", "gear4music_preview_bd377f.jpg", "Straight from above, first Duo (same panel), 3.2 px per mm"),
    ("MK2TOP", "photo/gear4music_preview.jpg", "MKII straight from above"),
    ("MK2", "djworx_mixars-duo-mk2.jpg", "MKII: right end, front and top, 2048 px"),
    (
        "LMQ",
        "photo/long-mcquade_xl_1592d5af82dee4e5eaa0aa33fc4595f6.webp",
        "Shop picture on the MKII page, front and top at an angle, 1800 px",
    ),
    ("LMQR", "photo/long-mcquade_xl_0643083cab3ddaaa0fd0ef0a10567700.webp", "Shop picture on the MKII page: rear, 1800 px"),
    ("MK2R", "mixars_duo_back.png", "Maker page of the MKII: the rear"),
    ("MK2R2", "gear4music_preview_33d249.jpg", "MKII shop page: the rear"),
    ("MK2A", "gear4music_preview_d46d82.jpg", "MKII shop page: front and top at an angle"),
    ("MK2M", "mixars_duomkii.png", "Maker page of the MKII: front, top and right end"),
    ("FRONT", "digitaldjtips_Mixars-Front.jpg", "Front straight on, 4.4 px per mm"),
    ("REAR", "digitaldjtips_Mixars-Rear.jpg", "Rear straight on, first Duo, 4.4 px per mm"),
    ("CLOSE", "photo/mixars_DUO.jpg", "Maker page: pads, knobs, meters and fader close up"),
    ("XF", "mixars_duo-mkii-fader-galileo.jpg", "Maker page of the MKII: crossfader close up"),
    ("GAL", "djworx_galileo-essential-1.jpg", "Galileo Essential crossfader module of the MKII"),
    ("GAL2", "mixars_galileo-no-cap-2.jpg", "Galileo crossfader without cap"),
    (
        "USED",
        "photo/long-mcquade_lg_69_70dd801aa74a82b57e07e19e9be421cd_IMG_5162.webp",
        "Used MKII in a shop, real photo from above: true colours and surfaces, lights off",
    ),
    ("DECK", "shopify_03_1.jpg", "Duo under a dust cover: left end and front"),
):
    P.source(k, f, title=t)
P.source("GALP", url="https://mixars.com/product/galileo/", title="Maker page of the Galileo crossfader", kind="page")
P.source("SHOP", url="https://mixars.com/product/duo-mkii/", title="Maker page of the MKII", kind="page")
dt = lambda v, what="", tol=0.3: drw(v, "MTOP", what, tol)
df = lambda v, what="", tol=0.5: drw(v, "MFR", what, tol)
top = lambda v, what="", tol=0.4: photo(v, "TOP", what, tol)
front = lambda v, what="", tol=0.4: photo(v, "FRONT", what, tol)
rear = lambda v, what="", tol=0.4: photo(v, "REAR", what, tol)
lmq = lambda v, what="", tol=0.5: photo(v, "LMQ", what, tol)
mk2 = lambda v, what="", tol=0.5: photo(v, "MK2", what, tol)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(265.0, "SPEC", "width of the top plate"), dt(
    347.5, "the plate alone: drawn 347.4 to 347.55; the published 369 counts the ground posts and the front knobs", 0.5
)
FOOT, H = df(3.2, "foot"), df(85.4, "printed face above the desk", 0.4)
Y0, Y1 = 0.9, 347.2
PT = 1.8
CB = 3.2
CH = R2(85.4 - PT - CB)
CX, CY = 132.5, 173.75
P.identity = dict(
    brand="Mixars",
    model="Duo MKII",
    maker="Mixars",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=tp(2017, "MK2", "news of 2017"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black"],
    editions=[
        "Duo (first version) and Duo MKII share housing, top panel, printing and front (proved on 45 printed marks). The panel still says DUO.",
        "Shop pictures from above, also on MKII pages, show the first Duo with a pattern of small dots behind both FX groups. The MKII studio photos and a used MKII have no dots: none are drawn here.",
        "The MKII has the Galileo Essential crossfader; its rear has a large maker word under the mains inlet and AC IN between rocker and inlet, the first Duo a small type label with AC IN above it.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(1.0, "corner of the plate; the drawing has 2.4", 0.8),
    wall_y=dict(rear=Y0, front=Y1),
    published=dict(
        width_mm=W,
        depth_mm=pub(369.0, "SPEC", "with sockets, ground posts and front knobs"),
        height_mm=pub(104.1, "SPEC", "desk to the top of the knobs"),
        weight_kg=pub(4.15, "SPEC"),
    ),
    measured=dict(
        case_width_mm=df(263.6, "below the plate"),
        case_front_y_mm=dt(Y1, "front wall; two solved pictures say 347.1 to 347.5", 0.4),
        case_rear_y_mm=dt(
            Y0,
            "rear wall: the RCA sockets stand 0.6 less out of the plate edge here than at the front; two pictures of the right end say about 1.5",
            0.8,
        ),
        case_bottom_above_desk_mm=FOOT,
        plate_thickness_mm=mk2(PT, "edge of the plate: 1.5 to 1.75 on two pictures, 2.0 as drawn", 0.3),
        overhang=dict(left=df(0.7), right=df(0.7), rear=dt(Y0, "", 0.8), front=dt(0.3, "", 0.4)),
        depth_over_all_mm=dt(366.6, "ground post to front knob", 0.8),
        overall_height_mm=df(104.0, "desk to the pointer on the knobs, drawn 103.8 to 104.1", 0.4),
    ),
    feet=dict(
        count=4,
        dia_mm=20.2,
        centres_mm=[[42.4, 40], [223.2, 40], [42.4, 307.5], [223.2, 307.5]],
        note="x from the front view, y estimated",
    ),
    engine=dict(
        body_color="#1b1b1d",
        face_color="#1b1b1d",
        top_color="#232325",
        legend_color="#e6e7e7",
        legend_dim_color="#8f9193",
        top_roughness=0.55,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="steel sheet, painted",
        finish="powder coat, satin black with a fine leather-like grain (about 0.5 mm)",
        color="#232325",
        src="USED",
    ),
    dict(
        part="middle field of the top",
        material="print",
        finish="clear gloss coat over the grain: deep blue-black, it mirrors the light; scratches show",
        color="#151518",
        src="USED",
    ),
    dict(
        part="case, front and rear",
        material="steel sheet, painted",
        finish="satin black, very fine grain",
        color="#1b1b1d",
        src="MK2",
    ),
]
P.specs = dict(
    power="100 to 240 V AC, 50/60 Hz, 13 W",
    weight_kg=4.15,
    usb="one USB B for the computer, two USB A for controllers",
    software="Serato DJ",
    faders="Galileo Essential contact-free crossfader, two 45 mm channel faders",
)
P.io = [
    dict(panel="rear", what="BALANCED OUTPUT, XLR male", count=2),
    dict(panel="rear", what="BOOTH, 1/4 in TRS", count=2),
    dict(panel="rear", what="MASTER, RCA pair", count=1),
    dict(panel="rear", what="RECORD, RCA pair", count=1),
    dict(panel="rear", what="LINE, RCA pair", count=2),
    dict(panel="rear", what="PH/LN, RCA pair", count=2),
    dict(panel="rear", what="GROUND post", count=2),
    dict(panel="rear", what="PHONO / LINE switch", count=2),
    dict(panel="rear", what="USB B, TO PC", count=1),
    dict(panel="rear", what="USB A", count=2),
    dict(panel="rear", what="mains switch", count=1),
    dict(panel="rear", what="mains inlet", count=1),
    dict(panel="front", what="MIC, XLR and 1/4 in combination socket", count=1),
    dict(panel="front", what="AUX, RCA pair", count=1),
    dict(panel="front", what="HEADPHONES 1/4 in", count=1),
    dict(panel="front", what="HEADPHONES 3.5 mm", count=1),
]

# ---- shapes ----------------------------------------------------------------------------------------------------------------
sn, cs = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))


def arc(cx, cy, r, a0, a1, n=8):
    return [[R2(cx + r * cs(a0 + (a1 - a0) * i / n)), R2(cy + r * sn(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=36):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


def hexa(flats, turn=0):
    return [[R2(flats / 2 / cs(30) * sn(60 * i + turn)), R2(flats / 2 / cs(30) * cs(60 * i + turn))] for i in range(6)]


CROSS = lambda s, w, z, h: [
    dict(box=[s, w, h], at=[0, 0, R2(z - h)], cut=True),
    dict(box=[w, s, h], at=[0, 0, R2(z - h)], cut=True),
]

# ---- case ------------------------------------------------------------------------------------------------------------------
SH = est(1.2, "usual sheet for such a case; no cut edge can be measured", 0.4)
hw, st, ro = 131.8, 1.2, 1.8
FL = mk2(14.7, "the front panel turns the corner and runs this far along each end", 0.7)
YS = 327.5
SEAM = 332.5  # front end of the side walls; rear edge of the turned front panel
U = (
    [[-hw, CH]]
    + arc(-hw + ro, ro, ro, 180, 270, 6)
    + arc(hw - ro, ro, ro, 270, 360, 6)
    + [[hw, CH], [R2(hw - st), CH]]
    + arc(hw - ro, ro, ro - st, 360, 270, 4)
    + arc(-hw + ro, ro, ro - st, 270, 180, 4)
    + [[R2(-hw + st), CH]]
)
RN = [(51.6, 18.6), (212.2, 18.6)]
FN = [(25.3, 17.1), (240.35, 17.1)]
SIDES = [(318.6, 73.4), (173.5, 73.4), (27.2, 73.4)]  # y, z of the dished screws in the ends
P.part(
    "case_tray",
    "Case: bottom, both ends and rear wall",
    "chassis",
    dict(
        w=df(263.6),
        d=mk2(R2(YS - Y0), "rear wall to the sunk strip behind the front panel", 1.0),
        h=df(CH, "case bottom to the underside of the plate"),
    ),
    dims=dict(
        sheet=SH,
        fold_r=rear(1.8, "lower corners on the rear photo", 0.6),
        rear_notch_w=df(18.6, "two shallow notches in the top edge of the rear wall"),
        rear_notch_h=df(1.4, "below the plate"),
        rear_notch_x=[df(51.6), df(212.2)],
        dish_dia=df(10.35, "pressed dish round the large screws", 0.3),
        dish_deep=est(0.8, "read from its shade", 0.4),
        side_screw_y=[mk2(q[0], "dished screw in the end", 1.0) for q in SIDES],
        side_screw_z=mk2(73.4, "dished screws above the desk", 0.8),
        strip_w=mk2(5.0, "sunk strip between side wall and front panel", 0.8),
        strip_deep=est(1.2, "read from its shade: one sheet", 0.5),
        hole_dia=df(4.05, "two open holes over the XLR sockets"),
        hole_x=[df(174.35), df(209.49)],
        hole_z=df(58.09, "above the desk"),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.5,
        base="case bottom, 3.2 above the desk; x and y from the middle of the top plate",
        solids=[
            dict(pts=U, d=R2(YS - Y0), at=[0, R2((YS + Y0) / 2 - CY), 0]),
            dict(box=[261.0, 1.2, CH - 0.6], at=[0, R2(Y0 + 0.6 - CY), 0.6]),
        ]
        + [dict(box=[1.2, 10.0, CH - 1.4], at=[R2(s * (hw - 1.8)), R2(330.5 - CY), 1.2]) for s in (1, -1)]
        + [dict(cyl=[4.4, 4], at=[R2(s * (hw - 1.8)), R2(330.0 - CY), 1.2], axis=[s, 0, 0], cut=True) for s in (1, -1)]
        + [dict(box=[w, 4, 1.45], at=[R2(x - CX), R2(Y0 - CY), R2(CH - 1.4)], cut=True) for x, w in RN]
        + [
            dict(cyl=[4.05, 6], at=[R2(x - CX), R2(Y0 + 3 - CY), R2(58.09 - CB)], axis=[0, -1, 0], cut=True)
            for x in (174.35, 209.49)
        ]
        + [
            dict(
                rz=[[0, 0], [3.4, 0], [5.17, 0.8], [5.17, 1.4], [0, 1.4], [0, 0]],
                at=[R2(x - CX), R2(Y0 + 0.8 - CY), R2(z - CB)],
                axis=[0, -1, 0],
                cut=True,
            )
            for x, z in ((239.34, 73.3), (131.94, 73.3), (24.53, 73.3))
        ]
        + [
            dict(
                rz=[[0, 0], [3.4, 0], [5.17, 0.8], [5.17, 1.4], [0, 1.4], [0, 0]],
                at=[R2(s * (hw - 0.8)), R2(y - CY), R2(z - CB)],
                axis=[s, 0, 0],
                cut=True,
            )
            for s in (1, -1)
            for y, z in SIDES
        ],
    ),
    material="steel sheet, painted",
    colour="#1b1b1d",
    finish="satin black, very fine grain",
    detail=[
        "One tray: bottom, two ends and rear wall, the long lower edges rounded.",
        "The front panel is its own piece and turns the corner: 14.7 mm behind the front it ends at a sunk strip 5 mm wide that runs down both ends, with a small half-round notch at its foot; behind the strip the side wall begins.",
        "Three large screws sit in pressed dishes along the top of the rear wall and three along the top of each end.",
        "Two shallow notches in the top edge of the rear wall, bright metal shows in them.",
        "Two open 4 mm holes over the XLR sockets.",
    ],
    refs=[
        ("MFR", "rear wall: outline, screws, holes"),
        ("REAR", "rear wall straight on"),
        ("MK2", "right end with seam and dished screws"),
        ("MK2M", "right end"),
        ("MK2R", "rear wall of the MKII"),
        ("DECK", "left end: plain, seen small"),
    ],
    build=[
        "Pull the U outline along the depth, close it with the rear wall.",
        "Press the dishes, cut notches and holes.",
        "Set the 5 mm strip behind the front panel one sheet deeper and cut the notch at its foot.",
    ],
    unknown=[
        "openings, screws and labels in the bottom",
        "left end was seen on one small picture only: built as the mirror image of the right one",
        "real sheet thickness",
    ],
)
P.place("case_tray", "case", CX, CY, CB, note="x and y are the middle of the top plate; z is the case bottom")
P.part(
    "front_panel",
    "Front panel, turned round both corners",
    "plate",
    dict(w=df(263.6), d=FL, h=df(CH)),
    dims=dict(
        sheet=SH,
        slot_w=df(17.1, "slit under the plate, left and right", 0.3),
        slot_h=df(1.0, "height of the slit", 0.4),
        slot_leg=df(2.6, "its two ends turn down", 0.5),
        slot_x=[df(25.3), df(240.35)],
        lower_corner=front(1.2, "both lower corners are cut off at 45 degrees", 0.4),
        seam_y=mk2(SEAM, "rear edge of the turned part", 0.7),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.5,
        base="case bottom, 3.2 above the desk; y from the middle of the flanges",
        solids=[dict(pts=[[-hw + 1.2, 0], [hw - 1.2, 0], [hw, 1.2], [hw, CH], [-hw, CH], [-hw, 1.2]], d=1.2, at=[0, 6.75, 0])]
        + [dict(box=[1.2, 13.52, CH - 1.2], at=[R2(s * (hw - 0.6)), -0.59, 1.2]) for s in (1, -1)]
        + [dict(box=[w, 4, 1.0], at=[R2(x - CX), 7, R2(82.2 - CB)], cut=True) for x, w in FN]
        + [
            dict(box=[1.1, 4, 2.2], at=[R2(x - CX + s * (w / 2 - 0.55)), 7, R2(80.6 - CB)], cut=True)
            for x, w in FN
            for s in (1, -1)
        ],
    ),
    material="steel sheet, painted",
    colour="#1b1b1d",
    finish="satin black, very fine grain, white printing",
    detail=[
        "Two long slits right under the top plate, left and right, their ends turn down: the hooks of the plate sit in them.",
        "It turns the corner with a sharp edge and ends 14.7 mm behind the front.",
        "One pan head screw on each turned-in end holds it to the case.",
    ],
    refs=[
        ("MFR", "outline, slits, holes"),
        ("FRONT", "straight on"),
        ("MK2", "right corner, seam and slit"),
        ("CLOSE", "slit and front edge close up"),
    ],
    build=["Sheet with two flanges of 14.7 mm.", "Cut the slits.", "Openings behind the controls are hidden by them."],
    unknown=["how the slits and the plate hook together"],
)
P.place("front_panel", "front_panel", CX, mk2(R2(Y1 - 7.35), "middle of the flanges", 0.5), CB)
P.part(
    "top_plate",
    "Top plate with all printing",
    "plate",
    dict(w=W, d=D, h=mk2(PT, "edge: 1.5 to 1.75 on two pictures, 2.0 as drawn", 0.3)),
    dims=dict(corner_r=top(1.0, "upright corners", 0.8), edge_r=lmq(0.4, "upper edge, a thin bright line", 0.2)),
    look=dict(type="plate"),
    material="steel sheet, painted and printed",
    colour="#232325",
    finish="satin black, very fine grain; the middle field smoother and glossier; white and blue printing",
    detail=[
        "Lies on the case like a lid and stands 0.3 to 0.7 mm over it on all four sides.",
        "The middle field, x 104.4 to 160.6 from the rear edge to y 292, is print: no step, but it mirrors the light differently.",
    ],
    refs=[
        ("USED", "grain, gloss field and printing on a used MKII"),
        ("MTOP", "outline and openings"),
        ("TOP", "straight from above"),
        ("MK2TOP", "the same on the MKII"),
        ("CLOSE", "surface and edge close up"),
        ("MK2", "edge from the right"),
    ],
    build=["Rounded plate.", "Cut one opening for every control.", "Print the middle field first, then lines and words."],
    unknown=["depth of its fold, if there is one"],
)
P.place("top_plate", "top_plate", CX, CY, H - PT)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=df(20.2, "both front feet"), h=FOOT),
    dims=dict(edge_r=est(0.5, "usual for a flat foot", 0.3)),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve", c="drw", src="MFR", tol=0.3, base="the desk", rz=[[0, 0], [9.6, 0], [10.1, 0.5], [10.1, 3.2], [0, 3.2]]
    ),
    material="rubber (est)",
    colour="#0e0e0f",
    finish="matt black",
    refs=[("MFR", "two feet in the front view"), ("FRONT", "both front feet from the front"), ("MK2M", "dark under the case")],
    build=["Flat disc."],
    unknown=["round or square: only seen from the front", "its screw"],
)
for i, (x, y) in enumerate(((42.4, 40), (223.2, 40), (42.4, 307.5), (223.2, 307.5)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        df(x, "front view", 0.4),
        est(y, "no picture shows the underside; set 40 mm in from both ends", 20),
        0,
    )


# ---- screws ----------------------------------------------------------------------------------------------------------------
def screw(id, nm, dia, hh, cr, refs, detail, src, sunk=0):
    r = dia / 2
    L = 6.0
    P.part(
        id,
        nm,
        "screw",
        dict(dia=src(dia, "head", 0.3), h=est(R2(L + hh), "head and thread", 2)),
        dims=dict(
            head_h=est(hh, "usual for this head; read from its shade", 0.5),
            cross_w=photo(cr, "FRONT", "cross", 0.4),
            thread_len=est(L, "not visible", 2),
            **(dict(opening_dia=dt(6.7, "dark ring round the head", 0.3)) if sunk else {}),
        ),
        look=dict(type="screw"),
        profile=dict(
            kind="solids",
            c="drw",
            src="MFR" if not sunk else "MTOP",
            tol=0.4,
            base="tip of the thread",
            solids=[
                dict(
                    rz=(
                        [
                            [0, 0],
                            [1.1, 0.4],
                            [1.45, 0.9],
                            [1.45, L],
                            [R2(r - 0.1), L],
                            [R2(r), R2(L + 0.15 * hh)],
                            [R2(0.97 * r), R2(L + 0.45 * hh)],
                            [R2(0.8 * r), R2(L + 0.8 * hh)],
                            [R2(0.5 * r), R2(L + 0.97 * hh)],
                            [0, R2(L + hh)],
                        ]
                        if not sunk
                        else [
                            [0, 0],
                            [1.1, 0.4],
                            [1.45, 0.9],
                            [1.45, L - 1.5],
                            [R2(r), L],
                            [R2(r), R2(L + 0.15)],
                            [0, R2(L + hh)],
                        ]
                    )
                )
            ]
            + (
                [dict(rz=[[r - 0.1, L - 1.2], [3.33, L - 1.2], [3.33, L - 0.25], [r - 0.1, L - 0.25]], colour="#070708")]
                if sunk
                else []
            )
            + CROSS(cr, 0.8, R2(L + hh), 1.3),
        ),
        material="steel, black zinc",
        colour="#1a1a1c",
        finish="satin black, cross recess",
        detail=detail,
        refs=refs,
        build=["Turn the head, cut the cross."],
        unknown=["screw type and length"],
    )


screw(
    "panel_screw",
    "Screw of the top plate",
    5.8,
    0.3,
    3.3,
    [("MTOP", "all thirteen"), ("TOP", "crosses and dark rings"), ("CLOSE", "four of them close up")],
    ["Flat head in a countersunk hole: a dark ring shows round it, the head ends about level with the plate."],
    top,
    1,
)
for i, (x, y) in enumerate(
    (
        (10, 28.5),
        (255, 28.5),
        (62.5, 10),
        (202.5, 10),
        (132.5, 10),
        (10, 173.55),
        (255, 173.55),
        (97.5, 165.5),
        (167.5, 165.5),
        (10, 318.9),
        (255, 318.9),
        (47.5, 338.35),
        (217.5, 338.35),
    ),
    1,
):
    P.place(
        "panel_screw",
        f"panel_screw_{i}",
        dt(x, "middle"),
        dt(y, "middle"),
        est(R2(85.4 - 6.4), "head level with the plate", 0.3),
        face="top",
        rot=(29 * i) % 90,
    )
screw(
    "wall_screw",
    "Pan head screw, front and rear",
    6.35,
    1.9,
    3.6,
    [("MFR", "places and size"), ("FRONT", "twelve in the front"), ("REAR", "the ones in the rear"), ("MK2", "close up")],
    ["A round pan head with a cross recess, it shines a little."],
    df,
)
FS = [
    (47.38, 73.69),
    (218.26, 73.69),
    (33.29, 50.17),
    (61.46, 50.16),
    (8.19, 45.56),
    (28.25, 22.59),
    (47.38, 32.56),
    (108.69, 23.66),
    (171.02, 23.66),
    (222.79, 50.17),
    (250.93, 50.17),
    (254.44, 23.66),
]
for i, (x, z) in enumerate(FS, 1):
    P.place("wall_screw", f"front_screw_{i}", df(x), Y1 - 6.0, df(z), face="front", rot=(31 * i) % 90)
RS = [
    (258.91, 52.3),
    (258.92, 12.28),
    (248.37, 29.99),
    (208.23, 29.99),
    (180.25, 54.47),
    (200.06, 34.73),
    (145.12, 54.47),
    (164.92, 34.74),
    (126.42, 26.0),
    (98.3, 25.98),
    (52.13, 25.99),
    (114.38, 6.88),
    (87.77, 51.7),
    (17.0, 51.7),
    (4.95, 52.3),
    (14.24, 17.1),
    (4.95, 12.28),
]
for i, (x, z) in enumerate(RS, 1):
    P.place("wall_screw", f"rear_screw_{i}", df(x), Y0 + 6.0, df(z), face="rear", rot=(37 * i) % 90)
for i, (s, x) in enumerate((("right", 264.3), ("left", 0.7)), 1):
    P.place(
        "wall_screw",
        f"corner_screw_{s}",
        R2(x - 6 if s == "right" else x + 6),
        mk2(338.3, "in the turned end of the front panel", 0.8),
        mk2(61.5, "above the desk", 0.8),
        face=s,
        rot=15 * i,
    )
screw(
    "dish_screw",
    "Large screw in a pressed dish",
    6.6,
    1.9,
    3.8,
    [
        ("MFR", "three in the rear wall"),
        ("REAR", "dish and screw straight on"),
        ("MK2", "three in the right end"),
        ("LMQR", "the same, second picture"),
    ],
    ["The head sinks into a round dish of 10.35 mm that is pressed into the sheet."],
    rear,
)
for i, x in enumerate((24.53, 131.94, 239.34), 1):
    P.place(
        "dish_screw",
        f"dish_screw_rear_{i}",
        df(x),
        est(Y0 + 6.8, "on the floor of the dish", 0.5),
        df(73.3),
        face="rear",
        rot=(41 * i) % 90,
    )
for s, x in (("right", R2(264.3 - 6.8)), ("left", R2(0.7 + 6.8))):
    for i, (y, z) in enumerate(SIDES, 1):
        P.place(
            "dish_screw",
            f"dish_screw_{s}_{i}",
            x,
            mk2(y, "seen on the right end; the left one is taken as its mirror image", 1.0),
            mk2(z, "above the desk", 0.8),
            face=s,
            rot=(23 * i) % 90,
        )
P.part(
    "screw_small",
    "Small screw beside the USB B socket",
    "screw",
    dict(dia=df(3.72, "head"), h=est(6.0, "length not visible", 2)),
    dims=dict(head_h=est(1.0, "usual for this size", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.3,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [0.9, 0.5], [0.9, 5.0], [1.86, 5.0], [1.8, 5.5], [1.2, 5.9], [0, 6.0]])]
        + CROSS(2.2, 0.5, 6.0, 0.8),
    ),
    material="steel, black zinc",
    colour="#1a1a1c",
    finish="satin black",
    refs=[("MFR", "place and size"), ("REAR", "straight on"), ("LMQR", "second picture")],
    build=["Turn the head, cut the cross."],
    unknown=["type and length"],
)
P.place("screw_small", "rear_screw_usb", df(64.94), Y0 + 5.0, df(52.6), face="rear")


# ---- knobs -----------------------------------------------------------------------------------------------------------------
def flutes(n, rb, zb, rt, zt, dia=2.3, deep=0.75, first=0):
    """n grooves down a tapering flank, round at their lower end"""
    t = math.degrees(math.atan((rb - rt) / (zt - zb)))
    out = []
    for i in range(n):
        a = first + 360 / n * i
        r = rb + dia / 2 - deep
        out.append(
            dict(
                cyl=[dia, 20],
                at=[R2(r * sn(a)), R2(-r * cs(a)), zb],
                axis=[R2(-sn(t) * sn(a)), R2(sn(t) * cs(a)), R2(cs(t))],
                cut=True,
            )
        )
    return out


WHITE, GREY, BLUE = "#e8e8e4", "#8c8c95", "#1c72d2"
FL14 = flutes(14, 8.35, 3.6, 7.48, 16.4, first=360 / 28)
SLIM = [
    [0, 1.6],
    [6.65, 1.6],
    [6.7, 2.6],
    [6.55, 5.0],
    [6.25, 9.0],
    [5.95, 13.0],
    [5.7, 16.6],
    [5.6, 17.6],
    [5.3, 18.0],
    [0, 18.0],
]
MIDB = [[0, 1.6], [6.95, 1.6], [7.0, 2.6], [6.9, 5.0], [6.75, 9.0], [6.6, 13.0], [6.5, 15.6], [6.4, 16.3], [6.1, 16.6], [0, 16.6]]
FL12 = flutes(12, 6.7, 3.6, 5.7, 16.6, dia=2.0, deep=0.6)[1:]
FL15 = flutes(15, 7.0, 3.6, 6.5, 15.6, dia=1.7, deep=0.5)[1:]


def knob(id, nm, collar, line, refs, extra=(), note=()):
    P.part(
        id,
        nm,
        "knob",
        dict(
            dia=rear(16.4, "coloured foot; 17.4 as drawn from above", 0.7),
            h=mk2(18.35, "pointer; the flat top ends at 18.0: 18.1 and 17.2 in two solved pictures, 18.35 as drawn", 0.6),
        ),
        dims=dict(
            opening_dia=est(11.0, "hidden under the foot", 3),
            foot_h=df(2.3, "coloured cone", 0.3),
            body_dia_bottom=rear(13.4, "at 2.6; 13.5 on the drawing", 0.4),
            body_dia_top=rear(11.4, "at 16.6", 0.5),
            top_dia=mk2(11.0, "the flat top is nearly as wide as the body", 0.5),
            top_edge_r=est(0.4, "small round edge", 0.2),
            flutes=lmq(12, "counted from their spacing of 28 to 30 degrees; the pointer takes the place of one", 1),
            flute_from=df(3.4, "round lower ends", 0.3),
            flute_w=lmq(1.9, "one groove", 0.5),
            flute_deep=est(0.6, "read from the scalloped top edge", 0.3),
            pointer_w=rear(1.4, "line on the flank; 1.1 on the top", 0.3),
            pointer_up=est(0.35, "line above the flat top", 0.2),
        ),
        look=dict(
            type="knob",
            style="slim fluted taper with a coloured foot",
            cap_color="#1a1a1c",
            body_color="#1a1a1c",
            skirt_color=collar,
            line_color=line,
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="REAR",
            tol=0.4,
            base="printed face; the pointer points to the rear at rotation 0",
            solids=[dict(rz=SLIM)]
            + FL12
            + [
                dict(rz=[[0, 0.1], [8.2, 0.1], [8.1, 0.5], [7.7, 1.0], [6.9, 2.3], [0, 2.3]], colour=collar),
                dict(box=[1.1, 5.5, 0.4], at=[0, -2.75, 17.95], round=0.15, colour=line),
                dict(
                    pts=[
                        [-6.95, 2.2],
                        [-6.2, 2.2],
                        [-5.4, 16.6],
                        [-5.0, 17.9],
                        [-5.0, 18.35],
                        [-5.5, 18.35],
                        [-5.8, 18.0],
                        [-5.95, 16.6],
                    ],
                    d=1.3,
                    turn=90,
                    colour=line,
                ),
            ],
        ),
        material="plastic, soft satin",
        colour="#1a1a1c",
        finish="satin black, foot in " + ("white" if collar == WHITE else "blue" if collar == BLUE else "grey"),
        detail=[
            "Slim tapering body with 12 places round it: 11 round grooves and the pointer; the grooves end in round tips 3.4 mm over the panel.",
            "The top is flat and nearly as wide as the body, with a small round edge; the grooves make its outline wavy.",
            "A raised line runs from the middle of the top over the edge and down the flank to the coloured foot.",
            "The foot is a cone of another colour.",
        ]
        + list(note),
        motion=dict(
            kind="rotate", axis="z", range_deg=dt(301, "between the two printed end marks at 209.5 and 150.5 degrees", 4)
        ),
        mount="push fit on the shaft of the pot",
        refs=refs,
        build=[
            "Turn body and foot.",
            "Cut 11 grooves parallel to the flank, 30 degrees apart.",
            "Lay the raised line over the top and down the flank.",
        ],
        unknown=["inside of the knob"],
    )


KR = [
    ("MFR", "side outline"),
    ("MTOP", "plan"),
    ("TOP", "colours from above"),
    ("LMQ", "close from the side"),
    ("MK2", "on the MKII, 11 px per mm"),
    ("MK2R", "TRIM, MASTER and BOOTH from behind"),
]
knob("knob_grey", "Knob, small, grey foot", GREY, WHITE, KR)
knob("knob_white", "Knob, small, white foot (TRIM)", WHITE, WHITE, KR)
knob("knob_blue", "Knob, small, blue foot and blue line (MASTER)", BLUE, BLUE, KR)


def midknob(id, nm, line, refs):
    P.part(
        id,
        nm,
        "knob",
        dict(
            dia=lmq(20.5, "thin glossy ring on the panel; 20.3 in the second picture", 0.5),
            h=mk2(16.95, "pointer; the flat top ends at 16.6, the same in two solved pictures", 0.5),
        ),
        dims=dict(
            opening_dia=est(12.0, "hidden under the ring", 3),
            ring_h=est(0.4, "read from its bright edge", 0.3),
            foot_dia=mk2(16.8, "black cone; 16.1 in the second picture", 0.6),
            foot_h=df(2.3, "as the small knobs", 0.4),
            body_dia_bottom=mk2(14.0, "at 2.6, the same in two solved pictures", 0.3),
            body_dia_top=mk2(13.0, "at 15.6, the same in two solved pictures", 0.3),
            top_dia=mk2(12.2, "flat top", 0.4),
            top_edge_r=est(0.4, "small round edge", 0.2),
            flutes=lmq(15, "counted from their spacing of 23 to 24 degrees; the pointer takes the place of one", 1),
            flute_from=lmq(3.0, "round lower ends", 0.5),
            flute_deep=est(0.5, "read from the scalloped top edge", 0.3),
            pointer_w=lmq(1.1, "line", 0.3),
        ),
        look=dict(
            type="knob",
            style="fluted taper with a black foot on a thin ring",
            cap_color="#1a1a1c",
            body_color="#1a1a1c",
            line_color=line,
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="MK2",
            tol=0.4,
            base="printed face; the pointer points to the rear at rotation 0",
            solids=[dict(rz=MIDB)]
            + FL15
            + [
                dict(rz=[[0, 0.3], [8.4, 0.3], [8.3, 0.8], [7.9, 1.2], [7.1, 2.3], [0, 2.3]], colour="#141416"),
                dict(rz=[[0, 0], [10.25, 0], [10.25, 0.25], [10.0, 0.45], [9.6, 0.45], [9.4, 0.3], [0, 0.3]], colour="#0d0d0f"),
                dict(box=[1.1, 6.2, 0.4], at=[0, -3.1, 16.55], round=0.15, colour=line),
                dict(
                    pts=[
                        [-7.25, 2.4],
                        [-6.5, 2.4],
                        [-6.1, 15.6],
                        [-5.8, 16.5],
                        [-5.8, 16.95],
                        [-6.3, 16.95],
                        [-6.6, 16.5],
                        [-6.75, 15.6],
                    ],
                    d=1.2,
                    turn=90,
                    colour=line,
                ),
            ],
        ),
        material="plastic, soft satin",
        colour="#1a1a1c",
        finish="satin black, glossy ring",
        detail=[
            "Thicker than the small knobs and 1.4 mm lower, with 14 finer grooves and the pointer.",
            "Flat top nearly as wide as the body.",
            "The raised line runs from the middle of the top over the edge and down the flank.",
            "Its black foot stands on a thin glossy ring on the panel.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=dt(301, "between the printed end marks", 6)),
        mount="push fit on the shaft",
        refs=refs,
        build=[
            "Turn body, foot and ring.",
            "Cut 14 grooves parallel to the flank, 24 degrees apart.",
            "Lay the raised line over the top and down the flank.",
        ],
        unknown=["inside of the knob", "whether the thin ring belongs to the knob or lies on the panel"],
    )


def encoder(id, nm, refs):
    P.part(
        id,
        nm,
        "encoder",
        dict(dia=df(20.2, "flange; 20.4 and 20.6 in two solved pictures", 0.4), h=df(18.2, "rim of the hollow top", 0.4)),
        dims=dict(
            opening_dia=est(12.0, "hidden under the flange", 3),
            flange_h=df(2.0),
            body_dia_bottom=df(16.7, "at 2.6"),
            body_dia_top=df(14.95, "at 16.4"),
            rim_w=mk2(1.1, "flat rim round the hollow", 0.3),
            dish_deep=lmq(1.1, "hollow top", 0.5),
            flutes=df(14, "counted from their spacing of 25.5 degrees", 1),
            flute_from=df(3.4, "round lower ends", 0.3),
        ),
        look=dict(
            type="encoder", style="fluted taper on a glossy black flange, hollow top", cap_color="#1a1a1c", body_color="#1a1a1c"
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="MFR",
            tol=0.35,
            base="printed face",
            solids=[
                dict(
                    rz=[
                        [0, 1.6],
                        [8.3, 1.6],
                        [8.35, 2.6],
                        [8.2, 5.0],
                        [7.9, 9.0],
                        [7.65, 13.0],
                        [7.48, 16.4],
                        [7.35, 17.8],
                        [7.05, 18.2],
                        [6.3, 18.2],
                        [5.7, 17.75],
                        [4.4, 17.35],
                        [2.5, 17.1],
                        [0, 17.0],
                    ]
                )
            ]
            + FL14
            + [dict(rz=[[0, 0], [10.1, 0], [10.1, 0.4], [9.8, 0.9], [9.2, 1.5], [8.4, 2.3], [0, 2.3]], colour="#0f0f11")],
        ),
        material="plastic, soft satin",
        colour="#1a1a1c",
        finish="satin black, glossy flange",
        detail=[
            "The top is hollow like a shallow dish inside a flat rim and has no pointer.",
            "It turns without end and can be pressed.",
            "Tapering body with 14 round grooves with round lower tips.",
            "Round glossy flange at its foot.",
        ],
        motion=dict(kind="rotate", axis="z", endless=True, press_mm=est(0.5, "usual for such an encoder", 0.3)),
        mount="push fit on the shaft",
        refs=refs,
        build=["Turn body and flange.", "Cut 14 grooves parallel to the flank.", "Hollow the top."],
        unknown=["inside of the knob"],
    )


midknob(
    "knob_filter",
    "Knob on a thin ring, white line (FILTER)",
    WHITE,
    [
        ("LMQ", "close from the side"),
        ("MK2", "on the MKII"),
        ("USED", "top and line of a used MKII"),
        ("MTOP", "plan"),
        ("TOP", "from above"),
    ],
)
midknob(
    "knob_fx",
    "Knob on a thin ring, blue line (FX1, FX2)",
    BLUE,
    [
        ("USED", "line of a used MKII"),
        ("MTOP", "plan"),
        ("TOP", "from above"),
        ("LMQ", "close from the side"),
        ("MK2", "on the MKII"),
    ],
)
encoder(
    "encoder",
    "Encoder knob with a hollow top",
    [
        ("USED", "hollow top of a used MKII"),
        ("MFR", "side outline of LOOP and LIBRARY"),
        ("MTOP", "plan"),
        ("CLOSE", "close up"),
        ("LMQ", "three of them"),
    ],
)
for part, id, x, y, sec, nm, lab, sc in (
    ("knob_grey", "mic.level", 32.5, 25, "mic", "Mic or aux level", "LEVEL", "n"),
    ("knob_grey", "mic.tone", 32.5, 55, "mic", "Mic or aux tone", "TONE", "n"),
    ("knob_white", "ch1.trim", 82.5, 25, "channel 1", "Channel 1 trim", "TRIM", "n"),
    ("knob_grey", "ch1.hi", 82.5, 57, "channel 1", "Channel 1 high", "HI", "n"),
    ("knob_grey", "ch1.mid", 82.5, 87, "channel 1", "Channel 1 mid", "MID", "n"),
    ("knob_grey", "ch1.low", 82.5, 117, "channel 1", "Channel 1 low", "LOW", "n"),
    ("knob_filter", "ch1.filter", 82.5, 153, "channel 1", "Channel 1 filter", "FILTER", "f"),
    ("knob_white", "ch2.trim", 182.5, 25, "channel 2", "Channel 2 trim", "TRIM", "n"),
    ("knob_grey", "ch2.hi", 182.5, 57, "channel 2", "Channel 2 high", "HI", "n"),
    ("knob_grey", "ch2.mid", 182.5, 87, "channel 2", "Channel 2 mid", "MID", "n"),
    ("knob_grey", "ch2.low", 182.5, 117, "channel 2", "Channel 2 low", "LOW", "n"),
    ("knob_filter", "ch2.filter", 182.5, 153, "channel 2", "Channel 2 filter", "FILTER", "f"),
    ("knob_grey", "phones.mix", 132.5, 72, "phones", "Phones mix, cue to master", "MIX", "n"),
    ("knob_grey", "phones.level", 132.5, 102, "phones", "Phones level", "HEADPHONES", "n"),
    ("knob_grey", "sampler.level", 132.5, 138, "sampler", "Sampler level", "SAMPLER", "n"),
    ("knob_blue", "out.master", 232.5, 25, "out", "Master level", "MASTER", "n"),
    ("knob_grey", "out.booth", 232.5, 55, "out", "Booth level", "BOOTH", "n"),
    ("knob_fx", "fx1.depth", 32.5, 107, "fx 1", "FX 1 depth", "FX1", "x"),
    ("knob_fx", "fx2.depth", 232.5, 107, "fx 2", "FX 2 depth", "FX2", "x"),
    ("encoder", "deck1.loop", 32.5, 158.05, "pads 1", "Deck 1 loop length, press for loop", "LOOP", None),
    ("encoder", "deck2.loop", 232.5, 158.05, "pads 2", "Deck 2 loop length, press for loop", "LOOP", None),
    ("encoder", "library", 132.5, 33, "library", "Library scroll, press to change panel", "LIBRARY", None),
):
    P.put(
        part,
        id,
        (dt(x, "middle"), dt(y, "middle")),
        sec,
        nm,
        label=lab,
        sublabel={"deck1.loop": "ROLL", "deck2.loop": "ROLL", "library": "BACK"}.get(id),
        manual_ref="p.5",
    )
    if sc in "nx" if sc else False:
        r0, r1 = (9.4, 11.1) if sc == "n" else (11.0, 12.6)
        P.print(
            "printed_ticks",
            [x - r1, y - r1, x + r1, y + r1],
            "TOP",
            centre=[x, y],
            r0=r0,
            r1=r1,
            marks=[[0, 0.6], [150.5, 0.8], [209.5, 0.8]],
            color="#e6e7e7",
            what="start, middle and end mark of the knob",
        )

# ---- keys and pads ---------------------------------------------------------------------------------------------------------
LIT, OFF = "#1f63ff", "#a4a8a5"


def key(id, nm, w, d, ow, od, r, refs, detail, extra=(), light=True, colour=OFF, kind="button", style="translucent key", h=1.3):
    P.part(
        id,
        nm,
        kind,
        dict(w=dt(w, "foot of the key", 0.4), d=dt(d, "foot of the key", 0.4), h=df(h, "flat top", 0.4)),
        dims=dict(
            opening_w=dt(ow, "outer line", 0.4),
            opening_d=dt(od, "outer line", 0.4),
            opening_corner_r=dt(r + 0.3, "", 0.5),
            corner_r=dt(r, "", 0.5),
            top_w=lmq(w - 1.9, "raised field inside the bevel", 0.6),
            top_d=lmq(d - 1.9, "raised field inside the bevel", 0.6),
        ),
        look=dict(type="button", style=style, cap_color=colour, light=LIT if light else "#ffffff"),
        profile=dict(
            kind="solids",
            c="drw",
            src="MFR",
            tol=0.4,
            base="printed face; the key goes on below it",
            solids=[
                dict(
                    inset=[[0, -2.0], [0, 0.2], [0.25, 0.65], [0.75, 0.9], [0.95, 1.15], [1.05, R2(h - 0.08)], [1.2, h]],
                    w=w,
                    d=d,
                    r=r,
                )
            ]
            + list(extra),
        ),
        light=dict(colour=LIT if light else "#ffffff", where="the whole key"),
        material="translucent plastic (est)",
        colour=colour,
        finish="clear and glossy, grey when it is off",
        detail=detail,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "usual for a tact switch", 0.3)),
        refs=refs,
        build=["Box with a round step near its upper edge.", "Opening a little wider, dark gap round it."],
        unknown=["how far it goes on below the panel"],
    )


KREF = [
    ("USED", "off, on a used MKII"),
    ("MTOP", "plan"),
    ("MFR", "height"),
    ("LMQ", "close from the side, off"),
    ("MK2", "lit on the MKII"),
    ("TOP", "lit from above"),
]
tri = lambda s: dict(xy=[[-s * 1.35, 0], [s * 1.35, -1.25], [s * 1.35, 1.25]], h=0.03, at=[0, 0, 1.3], colour="#2b3b52")
key(
    "key_square",
    "Small square key, plain (LOAD, SYNC)",
    9.6,
    8.9,
    10.4,
    9.7,
    2.0,
    KREF,
    ["Plain translucent cap with a raised field, lit blue.", "Dim light = ready, full light = on."],
)
key(
    "key_left",
    "Small square key with an arrow to the left (BEATS)",
    9.6,
    8.9,
    10.4,
    9.7,
    2.0,
    KREF,
    ["Dark triangle that points left, on a translucent cap."],
    [tri(1)],
)
key(
    "key_right",
    "Small square key with an arrow to the right (BEATS)",
    9.6,
    8.9,
    10.4,
    9.7,
    2.0,
    KREF,
    ["Dark triangle that points right, on a translucent cap."],
    [tri(-1)],
)
glyph = [dict(xy=arc(0, 0, 2.05, 160, 380, 14) + arc(0, 0, 1.5, 380, 160, 14), h=0.03, at=[0, 0.1, 1.3], colour="#2b3b52")] + [
    dict(box=[0.95, 1.75, 0.03], r=0.4, at=[s * 1.75, 1.15, 1.3], colour="#2b3b52") for s in (1, -1)
]
key(
    "key_cue",
    "Wide key with a headphone sign (CUE)",
    14.6,
    8.9,
    15.4,
    9.7,
    2.0,
    KREF,
    ["Dark headphone sign on a translucent cap."],
    glyph,
)
key("key_on", "Wide key, ON", 14.6, 8.9, 15.4, 9.7, 2.0, KREF, ["Dark word ON on a translucent cap."])
key(
    "key_shift",
    "SHIFT key, white with a black field",
    14.6,
    8.9,
    15.4,
    9.7,
    2.0,
    KREF[:4] + [("CLOSE", "close up")],
    ["White rim, dark grey printed field on the top with the word SHIFT left white."],
    [dict(box=[12.3, 6.6, 0.03], r=0.8, at=[0, 0, 1.3], colour="#3c3b38")],
    light=False,
    colour="#e4e4e2",
    style="white key with a black field",
)
for part, id, x, y, sec, nm, lab, sub in (
    ("key_square", "deck1.load", 112.98, 22.5, "library", "Load to deck 1", "LOAD", None),
    ("key_square", "deck2.load", 152.0, 22.5, "library", "Load to deck 2", "LOAD", None),
    ("key_square", "deck1.sync", 112.98, 45.45, "library", "Sync deck 1", "SYNC", "OFF"),
    ("key_square", "deck2.sync", 152.0, 45.45, "library", "Sync deck 2", "SYNC", "OFF"),
    ("key_left", "fx1.beats_down", 19.98, 77.46, "fx 1", "FX 1 beats shorter", "BEATS", None),
    ("key_right", "fx1.beats_up", 45.0, 77.46, "fx 1", "FX 1 beats longer", "BEATS", None),
    ("key_left", "fx2.beats_down", 220.05, 77.46, "fx 2", "FX 2 beats shorter", "BEATS", None),
    ("key_right", "fx2.beats_up", 245.02, 77.46, "fx 2", "FX 2 beats longer", "BEATS", None),
    ("key_on", "fx1.on", 32.5, 128.55, "fx 1", "FX 1 on", "ON", "FX SELECT"),
    ("key_on", "fx2.on", 232.5, 128.55, "fx 2", "FX 2 on", "ON", "FX SELECT"),
    ("key_cue", "ch1.cue", 82.5, 185.2, "channel 1", "Channel 1 in the phones", None, None),
    ("key_cue", "ch2.cue", 182.5, 185.2, "channel 2", "Channel 2 in the phones", None, None),
    ("key_shift", "shift", 132.5, 185.2, "sampler", "Shift", "SHIFT", None),
):
    P.put(
        part,
        id,
        (dt(x, "middle"), dt(y, "middle")),
        sec,
        nm,
        label=lab,
        sublabel=sub,
        icon="headphones" if "cue" in id else None,
        light=LIT if part != "key_shift" else "#ffffff",
        light_src="MK2",
        manual_ref="p.5",
    )
PADH = 2.1


def pad(id, nm, w, d, ow, od, det, refs):
    P.part(
        id,
        nm,
        "pad",
        dict(w=top(w, "cap", 0.4), d=top(d, "cap", 0.4), h=lmq(PADH, "flat top", 0.4)),
        dims=dict(
            opening_w=dt(ow, "drawn outline", 0.4),
            opening_d=dt(od, "drawn outline", 0.4),
            opening_corner_r=top(0.8, "corners of the opening", 0.4),
            corner_r=top(0.9, "upright corners", 0.4),
            edge_r=lmq(0.6, "round upper edge", 0.3),
        ),
        look=dict(type="performance_pad", style="white translucent", cap_color="#dfe2e2"),
        profile=dict(
            kind="solids",
            c="photo",
            src="LMQ",
            tol=0.4,
            base="printed face; the pad goes on below it",
            solids=[
                dict(
                    inset=[[0, -2.0], [0, R2(PADH - 0.6)], [0.08, R2(PADH - 0.35)], [0.25, R2(PADH - 0.12)], [0.6, PADH]],
                    w=w,
                    d=d,
                    r=0.9,
                )
            ],
        ),
        light=dict(colour="RGB, see the pad", where="the whole pad, brightest in the middle"),
        material="translucent silicone (est)",
        colour="#dfe2e2",
        finish="matt white, even",
        detail=det,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "soft pad", 0.4)),
        refs=refs,
        build=["Box with a soft upper edge in a slightly wider opening."],
        unknown=["depth below the panel"],
    )


pad(
    "pad",
    "Performance pad",
    20.4,
    20.1,
    21.2,
    20.95,
    ["Eight equal pads, milky white when off, lit in any colour."],
    [("MTOP", "plan"), ("LMQ", "from the side"), ("CLOSE", "four of them close up"), ("MK2", "lit on the MKII")],
)
pad(
    "key_bank",
    "BANK key",
    20.4,
    9.2,
    21.2,
    9.9,
    ["The same material as the pads, black word BANK."],
    [("MTOP", "plan"), ("LMQ", "from the side"), ("CLOSE", "close up"), ("MK2", "on the MKII")],
)
for s, x in ((1, 32.5), (2, 232.5)):
    for i, (y, c) in enumerate(((191.7, "#ff3b4e"), (217.8, "#ff9a3c"), (243.9, "#3f8cff"), (269.9, "#ffe63b")), 1):
        P.put(
            "pad",
            f"deck{s}.pad_{i}",
            (dt(x, "middle"), dt(y, "middle")),
            f"pads {s}",
            f"Deck {s} pad {i}: cue or sample",
            light=c,
            light_src="TOP",
            manual_ref="p.5",
        )
    P.put(
        "key_bank",
        f"deck{s}.bank",
        (dt(x, "middle"), dt(293.4, "middle")),
        f"pads {s}",
        f"Deck {s} pad bank",
        label="BANK",
        light="#ffffff",
        light_src="TOP",
        manual_ref="p.5",
    )

# ---- switches on the top ---------------------------------------------------------------------------------------------------
P.part(
    "source_switch",
    "Source switch: three-way slider in a frame",
    "button",
    dict(
        w=dt(10.4, "frame, outside", 0.3),
        d=dt(14.8, "frame, outside", 0.3),
        h=df(1.6, "slider; the drawing shows it as a low block", 0.8),
    ),
    dims=dict(
        opening_w=dt(9.4, "under the frame", 0.5),
        opening_d=dt(13.8, "under the frame", 0.5),
        window_w=top(6.5, "dark window"),
        window_d=top(11.8, "dark window"),
        slider_w=top(5.6, "slider", 0.4),
        slider_d=top(4.4, "slider", 0.5),
        line_w=top(1.2, "white line on the slider", 0.3),
        frame_h=lmq(0.6, "frame above the panel", 0.3),
    ),
    look=dict(type="switch", positions=3, cap_color="#2a2a2c"),
    profile=dict(
        kind="solids",
        c="photo",
        src="TOP",
        tol=0.5,
        base="printed face",
        solids=[
            dict(xy=rrect(-5.2, -7.4, 5.2, 7.4, 1.3), holes=[rrect(-3.25, -5.9, 3.25, 5.9, 0.3)], h=0.6, round=0.2),
            dict(box=[8.4, 13.0, 0.4], at=[0, 0, -3.2], colour="#050505"),
            dict(
                xy=rrect(-4.2, -6.7, 4.2, 6.7, 0.5),
                holes=[rrect(-3.25, -5.9, 3.25, 5.9, 0.3)],
                h=2.8,
                at=[0, 0, -2.8],
                colour="#101011",
            ),
            dict(
                pts=[[-2.2, -2.8], [2.2, -2.8], [2.0, 0.9], [0.9, 1.5], [-0.9, 1.5], [-2.0, 0.9]],
                d=5.6,
                turn=90,
                colour="#2a2a2c",
            ),
            dict(box=[5.4, 1.2, 0.1], at=[0, 0, 1.5], colour="#f0f0f0"),
        ],
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin black, white line on the slider",
    detail=[
        "A low frame round a dark window; the slider inside has a white line across its middle.",
        "Three places: PHONO / LINE, LINE, SERATO (USB).",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=top(6.6, "from word to word: 3.3 each", 0.6)),
    refs=[
        ("MTOP", "plan"),
        ("TOP", "straight from above"),
        ("MFR", "height"),
        ("MK2", "from the side"),
        ("LMQ", "from the side"),
    ],
    build=["Frame, dark well, ridge-shaped slider with a white line."],
    unknown=["depth of the well"],
)
for s, x in ((1, 62.5), (2, 202.5)):
    P.put(
        "source_switch",
        f"ch{s}.source",
        (dt(x, "middle"), dt(25.0, "middle")),
        f"channel {s}",
        f"Channel {s} source",
        positions=["PHONO / LINE", "LINE", "SERATO (USB)"],
        manual_ref="p.5",
    )
P.part(
    "toggle",
    "Round lever in a slot (CUES or SAMPLER)",
    "lever",
    dict(
        w=dt(15.4, "slot", 0.3),
        d=dt(6.7, "slot", 0.3),
        h=mk2(11.9, "tip of the lever: its middle is at 11.5, the same point in two solved pictures (0.07 mm apart)", 0.5),
    ),
    dims=dict(
        opening_w=dt(15.4),
        opening_d=dt(6.7),
        opening_corner_r=dt(3.3, "round ends", 0.2),
        lever_dia=top(4.3, "flat round tip", 0.3),
        foot_from_middle=lmq(-1.0, "where it comes out of the slot", 0.4),
        tip_from_middle=mk2(-3.7, "middle of the tip on CUES", 0.4),
        lean_deg=mk2(13, "to CUES; the same to SAMPLER taken", 3),
    ),
    look=dict(type="switch", style="round lever", positions=2, cap_color="#1b1b1d"),
    profile=dict(
        kind="solids",
        c="photo",
        src="MK2",
        tol=0.5,
        base="printed face; drawn on CUES",
        solids=[
            dict(box=[17.5, 8.4, 0.5], at=[0, 0, -5.5], colour="#050505"),
            dict(
                rz=[[0, -5.0], [2.15, -5.0], [2.15, 11.5], [2.0, 11.75], [1.75, 11.8], [0, 11.8]],
                at=[-1.0, 0, 0],
                axis=[-0.225, 0, 0.974],
            ),
        ],
    ),
    material="metal, black nickel, or glossy black plastic (est)",
    colour="#1b1b1d",
    finish="mirror gloss, almost black",
    detail=[
        "A straight smooth round pin, 4.3 mm thick, with a flat tip.",
        "It leans to CUES or to SAMPLER.",
        "Dark slot with round ends.",
    ],
    motion=dict(kind="tilt", max_deg=mk2(13, "", 3), steps=2),
    refs=[("LMQ", "from the front, close up"), ("MK2", "on the MKII"), ("TOP", "from above, on CUES"), ("MTOP", "slot")],
    build=["Turn the pin, lean it 13 degrees.", "Slot with round ends, black inside."],
    unknown=["what is inside the slot", "metal or plastic"],
)
P.put(
    "toggle",
    "pads.mode",
    (dt(132.65, "middle of the slot"), dt(162.5, "middle of the slot")),
    "sampler",
    "Pads play cues or samples",
    label="CUES",
    sublabel="SAMPLER",
    manual_ref="p.5",
)

# ---- faders ----------------------------------------------------------------------------------------------------------------
WIDE = [
    [-10.1, 1.4],
    [10.1, 1.4],
    [10.0, 6.0],
    [9.65, 15.2],
    [9.4, 16.2],
    [8.7, 16.7],
    [-8.7, 16.7],
    [-9.4, 16.2],
    [-9.65, 15.2],
    [-10.0, 6.0],
]
NAR = [[-4.9, 1.4], [4.9, 1.4], [2.7, 15.6], [2.2, 16.4], [1.5, 16.7], [-1.5, 16.7], [-2.2, 16.4], [-2.7, 15.6]]
LW = "#f1f2f2"


def cap(id, nm, refs, det, build, h=16.7):
    P.part(
        id,
        nm,
        "fader_cap",
        dict(
            cap=dict(
                w=df(20.2, "long side"),
                d=dt(9.8, "foot across", 0.5),
                h=df(h, "top of the cap"),
                color="#131314",
                finish="satin",
                line=True,
                line_color=LW,
            )
        ),
        dims=dict(
            base_above_panel=df(1.4, "lower edge", 0.3),
            long_top=df(19.3, "long side near the top"),
            across_top=lmq(5.0, "top across", 0.6),
            line_w=lmq(1.0, "white line", 0.2),
            blade_w=(
                photo(8.0, "GALP", "stem of the crossfader: 8 mm type", 0.3)
                if id == "cap_cross"
                else lmq(4.0, "bright metal blade under the cap", 1.5)
            ),
        ),
        look=dict(type="channel_fader"),
        profile=dict(
            kind="solids",
            c="drw",
            src="MFR",
            tol=0.4,
            base="printed face; long side along x",
            solids=[
                dict(pts=WIDE, d=14, within=dict(pts=NAR, d=26, turn=90), round=0.3),
                dict(box=[18.2, 1.0, 0.12], at=[0, 0, h - 0.06], colour=LW),
            ]
            + [
                dict(
                    pts=[
                        [R2(s * a), b]
                        for a, b in ((9.95, 1.5), (10.2, 1.5), (10.1, 6.0), (9.75, 15.2), (9.5, 16.25), (8.8, 16.8), (8.6, 16.7))
                    ],
                    d=1.0,
                    colour=LW,
                )
                for s in (1, -1)
            ]
            + [
                dict(
                    box=[4.0 if id != "cap_cross" else 1.2, 1.2 if id != "cap_cross" else 8.0, 9.0],
                    at=[0, 0, -6.5],
                    colour="#a9a9a6",
                    metal=True,
                )
            ],
        ),
        material="ABS (est)",
        colour="#131314",
        finish="satin black, white line",
        detail=det,
        motion=dict(
            kind="slide",
            axis="along the slot",
            travel_mm=(
                top(45.0, "first to last scale line", 0.5)
                if id == "cap_channel"
                else photo(41.5, "USED", "between the two printed end lines; the slot allows about 3 more", 3)
            ),
        ),
        mount="pushed on the blade of the fader",
        refs=refs,
        build=build,
        unknown=["inside of the cap"],
    )


cap(
    "cap_channel",
    "Channel fader cap",
    [("MFR", "from the front"), ("MTOP", "plan"), ("LMQ", "both close from the side"), ("CLOSE", "close up")],
    [
        "A roof with two steep long sides and nearly upright ends.",
        "A white line runs along the ridge and down both ends.",
        "It rides 1.4 mm over the panel on a bright metal blade.",
    ],
    ["Take the body that the wide and the narrow outline share.", "Lay the white line along the ridge and down both ends."],
)
cap(
    "cap_cross",
    "Crossfader cap (Galileo)",
    [
        ("XF", "close up on the MKII"),
        ("LMQ", "from the side"),
        ("MTOP", "plan"),
        ("GAL", "on the module"),
        ("GAL2", "stem without the cap"),
    ],
    [
        "Same roof shape as the channel caps, turned by 90 degrees: its long side points to the player.",
        "White line along the ridge and down both ends.",
        "It sits on a metal stem 8 mm wide.",
    ],
    ["As the channel cap; the long side runs from the rear to the front."],
)
for s, x, y in ((1, 82.5, 221.3), (2, 182.5, 225.8)):
    P.put(
        "cap_channel",
        f"ch{s}.fader",
        (top(x, "as in the photo, any place is right", 0.5), top(y, "as in the photo, any place is right", 1.0)),
        f"channel {s}",
        f"Channel {s} fader",
        slot=dict(x=x, y0=217.9, y1=269.8, w=3.2, r=0.8),
        scale=dict(ticks=21, y0=221.3, y1=266.35),
        manual_ref="p.5",
    )
P.put(
    "cap_cross",
    "crossfader",
    (top(133.3, "as in the photo, any place is right", 1.0), dt(313.95, "middle of the slot")),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=313.95, x0=106.9, x1=158.0, w=3.0, r=0.8),
    manual_ref="p.5",
)

# ---- level lights ----------------------------------------------------------------------------------------------------------
P.part(
    "meter",
    "Level strip: clear smoked bar with ten windows",
    "lens",
    dict(
        w=dt(4.7, "outside of the drawn outline", 0.4),
        d=dt(71.4, "outside of the drawn outline", 0.4),
        h=photo(0.3, "CLOSE", "about level with the panel", 0.3),
    ),
    dims=dict(
        opening_w=dt(5.2, "", 0.5),
        opening_d=dt(72.0, "", 0.6),
        opening_corner_r=dt(2.5, "round ends", 0.3),
        segments=dt(10, "counted", 0),
        pitch=dt(7.0, "light to light", 0.05),
        light_l=photo(4.2, "CLOSE", "oval as it shines", 0.8),
        light_w=photo(1.8, "CLOSE", "oval as it shines", 0.5),
        drawn_l=dt(5.3, "light as drawn"),
        drawn_w=dt(2.0, "light as drawn", 0.5),
    ),
    look=dict(type="led_meter", style="slim black strip with round ends"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MTOP",
        tol=0.4,
        base="1.5 below the printed face",
        solids=[dict(xy=rrect(-2.35, -35.7, 2.35, 35.7, 2.3, 8), h=1.8, colour="#3a3a38")]
        + [
            dict(
                xy=arc(0, R2(-31.5 + 7 * i - 1.55), 1.0, 180, 360, 8)
                + [[1.0, R2(-31.5 + 7 * i + 2.6)], [-1.0, R2(-31.5 + 7 * i + 2.6)]],
                h=0.05,
                at=[0, 0, 1.8],
                colour=c,
            )
            for i, c in enumerate(["#2b2524"] * 2 + ["#2b2822"] * 2 + ["#242924"] * 6)
        ],
    ),
    light=dict(colour="two red, two amber, six green from the rear"),
    material="smoked clear plastic (est)",
    colour="#3a3a38",
    finish="clear and glossy over a dark ground: grey when off",
    detail=[
        "One clear smoked strip with round ends; ten small windows are moulded into it, round at their rear end and square at the front end.",
        "From the rear: 2 red, 2 amber, 6 green; in the light only a small oval shines in each window.",
    ],
    refs=[
        ("USED", "off, close up on a used MKII"),
        ("MTOP", "four strips"),
        ("CLOSE", "lit, close up"),
        ("TOP", "lit from above"),
        ("LMQ", "off"),
    ],
    build=["Smoked strip with round ends in its slot.", "Ten windows in it."],
    unknown=["depth below the panel"],
)
for id, sec, nm, x, y in (
    ("ch1.meter", "channel 1", "Channel 1 level", 97.5, 87.0),
    ("ch2.meter", "channel 2", "Channel 2 level", 167.6, 87.0),
    ("out.meter_l", "out", "Master level, left", 123.5, 243.85),
    ("out.meter_r", "out", "Master level, right", 141.5, 243.85),
):
    P.place("meter", id + ".strip", dt(x, "middle"), dt(y, "middle"), H - 1.5, face="top")
    P.control_of(
        [id + ".strip"],
        id,
        (dt(x), dt(y)),
        sec,
        nm,
        "led_meter",
        w=4.7,
        d=71.4,
        h=0.3,
        leds=dict(
            count=10,
            pitch=7.0,
            y0=R2(y - 31.5),
            columns=[x],
            w=1.9,
            h=4.4,
            colors=["#ff3322"] * 2 + ["#ffab22"] * 2 + ["#48d93a"] * 6,
            shape="rounded",
        ),
        label={"out.meter_l": "L", "out.meter_r": "R"}.get(id),
        manual_ref="p.5",
    )
P.part(
    "crossfader_module",
    "Galileo Essential crossfader module (under the plate)",
    "other",
    dict(
        w=est(110.0, "only seen at an angle; a 45 mm fader for this opening", 25),
        d=est(32.0, "only seen at an angle", 10),
        h=est(24.0, "only seen at an angle", 8),
    ),
    dims=dict(stem_w=photo(8.0, "GALP", "maker text: 8 mm stem", 0.3), stem_t=photo(1.2, "GAL2", "against the 8 mm width", 0.3)),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="est",
        src="GAL",
        tol=10,
        base="underside of the module",
        solids=[
            dict(box=[110, 32, 22.8], r=0.8),
            dict(
                xy=rrect(-55, -16, 55, 16, 0.8), holes=[rrect(-26, -4.8, 26, 4.8, 0.5)], h=1.2, at=[0, 0, 22.8], colour="#222224"
            ),
        ],
    ),
    material="folded steel box with two round rods inside",
    colour="#222224",
    finish="satin black",
    detail=[
        "Contact-free crossfader: a carriage on two rods inside a black metal box.",
        "Hidden under the plate; only the slot and the stem show.",
    ],
    refs=[("GAL", "the module of the MKII"), ("GAL2", "without cap"), ("GALP", "maker page")],
    build=["Only needed for an open view: a dark box under the slot."],
    unknown=["its size: the pictures have no straight view and no scale"],
)
P.place("crossfader_module", "crossfader.module", 132.45, 313.95, est(58.0, "under the plate", 4), shown=False)

# ---- front -----------------------------------------------------------------------------------------------------------------
F_ = dict(face="front", face_y=Y1)
R_ = dict(face="rear", face_y=Y0)
P.part(
    "mic_combo",
    "Mic input: XLR and 1/4 in combination socket",
    "socket",
    dict(
        dia=df(24.2, "black ring"),
        protrude=mk2(
            4.6,
            "front edge of the ring, fitted on 15 points in two solved pictures; the drawing from above shows a longer one, 8",
            0.5,
        ),
    ),
    dims=dict(
        ring_front_dia=mk2(23.6, "front edge, same fit", 0.4),
        ring_inner=mk2(19.6, "inside of the ring", 0.6),
        plug_dia=front(15.6, "inner face", 0.7),
        jack_hole=front(6.6, "middle hole", 0.6),
        pin_hole_dia=front(3.2, "three holes that run into the middle one", 0.5),
        pin_from_middle=front(4.6, "left, right and below", 0.5),
    ),
    look=dict(type="socket", style="xlr_combo"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MTOP",
        tol=0.5,
        base="face of the front panel",
        solids=[
            dict(rz=[[9.8, 0], [12.1, 0], [12.05, 2.0], [11.8, 4.2], [11.5, 4.6], [11.0, 4.6], [9.8, 3.6], [9.8, 0]]),
            dict(cyl=[20.0, 0.4], colour="#050505"),
            dict(cyl=[16.6, 3.6], at=[0, 0, 0.3], bevel=0.3, colour="#1d1d1f"),
            dict(cyl=[6.6, 0.06], at=[0, 0, 3.88], colour="#020202"),
        ]
        + [dict(cyl=[3.2, 0.06], at=[a, b, 3.88], colour="#020202") for a, b in ((-4.6, 0), (4.6, 0), (0, 4.6))]
        + [dict(box=[1.6, 1.2, 1.2], at=[a, -10.7, 3.6], cut=True) for a in (-2.6, 2.6)],
    ),
    material="black plastic",
    colour="#151517",
    finish="satin black",
    detail=[
        "Ring that stands 4.6 mm out of the panel, its front slopes inwards; inside it a face just below the rim with a clover hole: 1/4 in in the middle, three XLR holes run into it.",
        "Small release tab at the top of the ring.",
    ],
    refs=[
        ("MFR", "place and size"),
        ("MTOP", "stand-out"),
        ("FRONT", "straight on"),
        ("MK2", "at an angle"),
        ("LMQ", "second angle"),
    ],
    build=["Ring, sunk black face with the clover hole."],
    standard="XLR / 1/4 in combination socket",
)
P.put(
    "mic_combo",
    "mic.input",
    (df(18.22, "middle"), df(34.06, "middle, above the desk")),
    "mic",
    "Mic input, XLR or 1/4 in",
    label="MIC",
    manual_ref="p.4",
    **F_,
)
for id, nm, c in (
    ("rca_white", "RCA socket, gold, white insert (left)", "#eef0f0"),
    ("rca_red", "RCA socket, gold, red insert (right)", "#c8322f"),
):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=dt(8.35, "barrel"), protrude=dt(6.4, "front edge of the barrel", 0.4)),
        dims=dict(
            wall_hole=df(11.75, "ring as drawn"),
            hole_dia=rear(3.3, "pin hole", 0.4),
            insert_dia=rear(6.2, "coloured insert", 0.4),
        ),
        look=dict(type="socket", style="rca", insert_color=c),
        profile=dict(
            kind="solids",
            c="drw",
            src="MTOP",
            tol=0.4,
            base="face of the wall",
            solids=[
                dict(rz=[[0, 0], [5.87, 0], [5.87, 0.04], [0, 0.04]], colour="#0a0a0b"),
                dict(
                    rz=[[3.9, 0.02], [5.2, 0.02], [5.2, 0.7], [4.9, 1.0], [3.9, 1.0], [3.9, 0.02]], colour="#b7b2a6", metal=True
                ),
                dict(
                    rz=[[3.1, 0.02], [4.175, 0.02], [4.175, 5.9], [3.95, 6.3], [3.6, 6.4], [3.2, 6.25], [3.1, 5.9], [3.1, 0.02]],
                    colour="#cba75f",
                    metal=True,
                ),
                dict(rz=[[1.65, 0.02], [3.1, 0.02], [3.1, 5.5], [2.8, 5.8], [1.9, 5.8], [1.65, 5.5], [1.65, 0.02]], colour=c),
                dict(cyl=[3.3, 0.4], at=[0, 0, 1.4], colour="#030303"),
            ],
        ),
        material="gold-plated barrel, plastic insert",
        colour="#cba75f",
        finish="polished gold, glossy insert",
        detail=["White for left, red for right.", "Dark round hole in the wall behind it."],
        refs=[
            ("MFR", "places"),
            ("MTOP", "stand-out"),
            ("REAR", "twelve sockets straight on"),
            ("MK2R", "on the MKII"),
            ("MK2", "the two in the front"),
        ],
        build=["Turn collar and barrel, put the insert in, leave the pin hole black."],
        standard="RCA",
    )
P.put(
    "rca_white",
    "aux.in_l",
    (df(40.35, "middle"), df(25.55, "middle, above the desk")),
    "mic",
    "Aux in, left",
    label="L",
    manual_ref="p.4",
    **F_,
)
P.put(
    "rca_red",
    "aux.in_r",
    (df(54.39, "middle"), df(25.54, "middle, above the desk")),
    "mic",
    "Aux in, right",
    label="R",
    manual_ref="p.4",
    **F_,
)


def lever(id, nm, n):
    P.part(
        id,
        nm,
        "lever",
        dict(w=df(10.45, "slot", 0.3), hgt=df(6.5, "slot", 0.4), protrude=dt(3.5, "round lever, from above", 0.4)),
        dims=dict(
            lever_dia=dt(5.2, "round lever"),
            slot_r=front(3.0, "round ends", 0.4),
            travel=front(5.6 if n == 3 else 3.6, "from end to end", 0.8),
        ),
        look=dict(type="switch", style="round metal lever in a slot", positions=n, cap_color="#c9cacb"),
        profile=dict(
            kind="solids",
            c="drw",
            src="MFR",
            tol=0.4,
            base="face of the front panel",
            solids=[
                dict(xy=rrect(-5.2, -3.2, 5.2, 3.2, 3.1, 8), h=0.04, colour="#050506"),
                dict(
                    rz=[[0, 0], [2.5, 0], [2.6, 0.3], [2.6, 3.1], [2.3, 3.45], [0, 3.5]],
                    at=[0 if n == 3 else -1.8, 0, 0.02],
                    colour="#c9cacb",
                    metal=True,
                ),
            ],
        ),
        material="metal lever (aluminium, est) in a black slot",
        colour="#c9cacb",
        finish="turned metal, bright rays on its face",
        detail=[
            "A round bright lever in a black slot with round ends.",
            f"{n} places: " + ("MIC, OFF, AUX" if n == 3 else "OFF and ON") + ".",
        ],
        motion=dict(kind="slide", axis="x", travel_mm=front(5.6 if n == 3 else 3.6, "", 0.8)),
        refs=[("MFR", "slot and lever"), ("MTOP", "stand-out"), ("FRONT", "straight on"), ("MK2", "at an angle")],
        build=["Black slot, turned lever in it."],
        unknown=["depth of the slot"],
    )


lever("lever_3", "Slide switch with a round lever, three places", 3)
lever("lever_2", "Slide switch with a round lever, two places", 2)
P.put(
    "lever_3",
    "mic.source",
    (df(47.36, "middle of the slot"), df(50.2, "middle, above the desk")),
    "mic",
    "Mic, off or aux",
    positions=["MIC", "OFF", "AUX"],
    manual_ref="p.4",
    **F_,
)
for id, x, z, nm, lab in (
    ("ch1.reverse", 94.15, 24.6, "Channel 1 fader reverse", "REVERSE"),
    ("crossfader.reverse", 139.3, 24.6, "Crossfader reverse", "REVERSE"),
    ("ch2.reverse", 184.6, 24.6, "Channel 2 fader reverse", "REVERSE"),
    ("phones.split", 236.35, 50.2, "Split cue", "SPLIT CUE"),
):
    P.put(
        "lever_2",
        id,
        (df(x, "middle of the slot", 0.4), df(z, "middle, above the desk", 0.4)),
        "fader settings" if z < 40 else "phones",
        nm,
        label=lab,
        positions=["OFF", "ON"],
        manual_ref="p.4",
        **F_,
    )
P.part(
    "knob_curve",
    "Small knob in the front (fader curves)",
    "knob",
    dict(dia=dt(10.3, "from above"), protrude=dt(9.3, "front of the cap", 0.4)),
    dims=dict(
        shaft_part=dt(8.3, "straight part", 0.4),
        cap_dia=front(8.6, "front face", 0.5),
        line_l=front(3.4, "white line", 0.4),
        line_w=front(1.2, "white line", 0.3),
        wall_gap=est(0.4, "dark line between knob and panel", 0.3),
    ),
    look=dict(type="knob", style="small black knob with a white line", cap_color="#141416", body_color="#141416", line_color=LW),
    profile=dict(
        kind="solids",
        c="drw",
        src="MTOP",
        tol=0.4,
        base="face of the front panel; the line points up at rotation 0",
        solids=[
            dict(rz=[[0, 0.3], [5.05, 0.3], [5.15, 1.0], [5.15, 7.9], [4.9, 8.4], [4.35, 9.2], [4.1, 9.3], [0, 9.3]]),
            dict(box=[1.2, 3.4, 0.08], at=[0, -2.4, 9.26], colour=LW),
        ]
        + [dict(cyl=[1.0, 12], at=[R2(5.45 * sn(20 * i)), R2(5.45 * cs(20 * i)), 1.2], cut=True) for i in range(18)],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black, fine ribs, white line",
    detail=["Finely ribbed side, smooth bevelled front with a short white line at its edge.", "It has a printed scale round it."],
    motion=dict(kind="rotate", axis="y", range_deg=front(300, "ends of the printed scale", 6)),
    mount="push fit",
    refs=[("MTOP", "from above: outline"), ("MFR", "places"), ("FRONT", "straight on"), ("MK2", "at an angle")],
    build=["Turn the body, bevel its front.", "Fine ribs on the side, white line on the face."],
    unknown=["number of ribs"],
)
for id, x, nm, lab, rot in (
    ("ch1.curve", 74.51, "Channel 1 fader curve", "CH1 CURVE", -150),
    ("crossfader.cut_in", 119.75, "Crossfader cut-in", "CF CUT-IN", -75),
    ("crossfader.curve", 159.96, "Crossfader curve", "CF CURVE", -150),
    ("ch2.curve", 205.2, "Channel 2 fader curve", "CH2 CURVE", -150),
):
    P.put(
        "knob_curve",
        id,
        (df(x, "middle"), df(25.52, "middle, above the desk")),
        "fader settings",
        nm,
        label=lab,
        rot_deg=rot,
        manual_ref="p.4",
        **F_,
    )


def jack(id, nm, pro, src, washer, hexf, refs):
    P.part(
        id,
        nm,
        "socket",
        dict(dia=src(18.3, "washer", 0.3), protrude=dt(pro, "nose, from above", 0.4)),
        dims=dict(
            washer_h=est(0.9, "usual washer", 0.4),
            nut_flats=rear(hexf, "hexagon across the flats", 0.5),
            nut_h=est(2.0, "usual for this nut", 0.6),
            nose_dia=dt(10.6, "thread"),
            hole_dia=rear(6.5, "hole", 0.4),
        ),
        look=dict(type="socket", style="jack_6.35 hex"),
        profile=dict(
            kind="solids",
            c="drw",
            src="MTOP",
            tol=0.4,
            base="face of the wall",
            solids=[
                dict(xy=circle(0, 0, 18.3, 48), holes=[circle(0, 0, 10.0, 30)], h=0.9, round=0.2, metal=True),
                dict(xy=hexa(hexf, 12), holes=[circle(0, 0, 10.0, 30)], h=2.0, at=[0, 0, 0.9], round=0.3, metal=True),
                dict(
                    rz=[[3.25, 0], [5.3, 0], [5.3, R2(pro - 0.5)], [4.8, pro], [3.7, pro], [3.25, R2(pro - 0.4)], [3.25, 0]],
                    colour="#b9b3a6",
                    metal=True,
                ),
                dict(cyl=[6.5, 0.4], at=[0, 0, 0.6], colour="#030303"),
            ],
        ),
        material="nickel-plated metal",
        colour="#c6c3bd",
        finish="polished nickel",
        detail=["Round washer, hexagon nut and threaded nose, all bright metal.", "Every nut stands at its own angle."],
        refs=refs,
        build=["Washer, nut, threaded nose; black inside."],
        standard="1/4 in TRS socket",
    )


jack(
    "jack_phones",
    "Headphones socket 1/4 in with nut and washer",
    7.7,
    df,
    18.3,
    14.6,
    [("MFR", "place and size"), ("MTOP", "stand-out"), ("FRONT", "straight on"), ("LMQ", "at an angle")],
)
jack(
    "jack_booth",
    "Booth socket 1/4 in with nut and washer",
    6.0,
    df,
    18.3,
    15.0,
    [("MFR", "places and size"), ("MTOP", "stand-out"), ("REAR", "straight on"), ("MK2R", "on the MKII")],
)
P.put(
    "jack_phones",
    "phones.jack_quarter",
    (df(227.3, "middle"), df(25.82, "middle, above the desk")),
    "phones",
    "Headphones 1/4 in",
    label="HEADPHONES",
    manual_ref="p.4",
    **F_,
)
P.part(
    "jack_mini",
    "Headphones socket 3.5 mm",
    "socket",
    dict(dia=df(7.82, "black ring"), protrude=front(0.5, "about level with the panel", 0.4)),
    dims=dict(hole_dia=front(3.6, "hole", 0.3), ring_inner=front(5.4, "dished ring", 0.5)),
    look=dict(type="socket", style="jack_3.5"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.3,
        base="face of the front panel",
        solids=[
            dict(rz=[[1.8, -1.0], [3.91, -1.0], [3.91, 0.3], [3.6, 0.5], [2.8, 0.5], [1.8, 0.1], [1.8, -1.0]]),
            dict(cyl=[3.6, 0.3], at=[0, 0, -0.9], colour="#020202"),
        ],
    ),
    material="black plastic",
    colour="#141416",
    finish="satin black",
    refs=[("MFR", "place and size"), ("FRONT", "straight on"), ("MK2M", "at an angle")],
    build=["Ring with a dished middle, black hole."],
    standard="3.5 mm TRS socket",
)
P.put(
    "jack_mini",
    "phones.jack_mini",
    (df(242.38, "middle"), df(25.55, "middle, above the desk")),
    "phones",
    "Headphones 3.5 mm",
    label="HEADPHONES",
    manual_ref="p.4",
    **F_,
)

# ---- rear ------------------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR output, male, three gold pins",
    "socket",
    dict(dia=df(22.7, "black ring"), protrude=dt(3.7, "flange, from above", 0.5)),
    dims=dict(
        cup_dia=rear(17.0, "inside", 0.5),
        cup_deep=est(12.0, "usual for this socket", 3),
        pin_dia=est(2.4, "usual XLR pin; the photo gives 1.3 for the tip", 0.3),
        pin_from_middle=rear(4.0, "above, below and left", 0.4),
    ),
    look=dict(type="socket", style="xlr_male"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(rz=[[8.5, -7], [9.5, -7], [9.5, 0], [11.35, 0], [11.35, 2.9], [10.8, 3.7], [9.0, 3.7], [8.5, 3.2], [8.5, -7]]),
            dict(cyl=[17.4, 0.4], at=[0, 0, -7], colour="#070708"),
        ]
        + [
            dict(rz=[[0, -6.8], [1.2, -6.8], [1.2, 1.2], [0.7, 1.9], [0, 2.0]], at=[a, b, 0], colour="#cda85c", metal=True)
            for a, b in ((0, -4.0), (0, 4.0), (-4.0, 0))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour="#161618",
    finish="satin black, gold pins",
    detail=["Stands on its side: pins above, below and at the left, the key at the right.", "Held by two wall screws."],
    refs=[("MFR", "places and size"), ("REAR", "straight on"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Ring with a deep cup, three pins."],
    standard="XLR-3 male",
    unknown=["depth of the cup"],
)
P.put(
    "xlr_male",
    "out.xlr_r",
    (df(190.15, "middle"), df(44.6, "middle, above the desk")),
    "balanced output",
    "Balanced output, right",
    label="R",
    manual_ref="p.4",
    **R_,
)
P.put(
    "xlr_male",
    "out.xlr_l",
    (df(155.02, "middle"), df(44.6, "middle, above the desk")),
    "balanced output",
    "Balanced output, left",
    label="L",
    manual_ref="p.4",
    **R_,
)
P.put(
    "jack_booth",
    "booth.out_r",
    (df(171.58, "middle"), df(19.25, "middle, above the desk")),
    "booth",
    "Booth out, right",
    label="R",
    manual_ref="p.4",
    **R_,
)
P.put(
    "jack_booth",
    "booth.out_l",
    (df(151.5, "middle"), df(19.23, "middle, above the desk")),
    "booth",
    "Booth out, left",
    label="L",
    manual_ref="p.4",
    **R_,
)
for x, a, sec, nm in (
    (133.43, "out.master", "master", "Master out"),
    (119.4, "out.record", "record", "Record out"),
    (105.32, "ch2.line", "channel 2 in", "Channel 2 line in"),
    (91.31, "ch2.phono", "channel 2 in", "Channel 2 phono or line in"),
    (59.17, "ch1.line", "channel 1 in", "Channel 1 line in"),
    (45.12, "ch1.phono", "channel 1 in", "Channel 1 phono or line in"),
):
    P.put(
        "rca_white",
        a + "_l",
        (df(x, "middle"), df(33.0, "middle, above the desk")),
        sec,
        nm + ", left",
        label="L",
        manual_ref="p.4",
        **R_,
    )
    P.put(
        "rca_red",
        a + "_r",
        (df(x, "middle"), df(19.0, "middle, above the desk")),
        sec,
        nm + ", right",
        label="R",
        manual_ref="p.4",
        **R_,
    )
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=df(8.34, "knurled nut"), protrude=dt(10.8, "top of the screw, from above", 0.4)),
    dims=dict(
        nut_h=dt(9.5, "knurled part", 0.4),
        slot_w=rear(2.6, "slot across the screw", 0.4),
        drawn_dia_above=dt(7.2, "from above", 0.4),
    ),
    look=dict(type="terminal", style="knurled nut with a slotted screw"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MTOP",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [2.6, 0],
                    [2.6, 1.2],
                    [3.9, 1.2],
                    [4.17, 1.5],
                    [4.17, 9.2],
                    [3.9, 9.5],
                    [3.5, 9.6],
                    [2.4, 10.4],
                    [0, 10.8],
                ],
                metal=True,
            ),
            dict(box=[2.6, 9, 3], at=[0, 0, 9.4], turn=40, cut=True),
        ],
    ),
    material="nickel-plated metal",
    colour="#bdbab6",
    finish="bright nickel, knurled side",
    detail=["Fine knurl on the side, domed front with a wide slot."],
    refs=[
        ("MFR", "places and size"),
        ("MTOP", "outline from above"),
        ("REAR", "slot straight on"),
        ("LMQR", "knurl at an angle"),
    ],
    build=["Turn the outline, knurl the side, cut the slot."],
    unknown=["number of ridges"],
)
for s, x in ((2, 75.22), (1, 29.05)):
    P.put(
        "ground_post",
        f"ch{s}.ground",
        (df(x, "middle"), df(32.99, "middle, above the desk")),
        f"channel {s} in",
        f"Channel {s} ground",
        label="GROUND",
        manual_ref="p.4",
        **R_,
    )
P.part(
    "phono_switch",
    "PHONO / LINE slide switch",
    "button",
    dict(w=rear(7.3, "dark window", 0.5), hgt=df(4.4, "dark window", 0.5), protrude=rear(1.0, "slider", 0.8)),
    dims=dict(slider_w=rear(3.4, "slider", 0.4)),
    look=dict(type="switch", positions=2, cap_color="#1a1a1c"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.5,
        base="face of the rear wall",
        solids=[dict(box=[7.3, 4.4, 0.04], colour="#040404"), dict(box=[3.4, 4.0, 1.0], at=[1.5, 0, 0.02], colour="#1f1f21")]
        + [dict(box=[0.4, 3.6, 0.3], at=[a, 0, 1.0], colour="#2b2b2e") for a in (0.4, 1.5, 2.6)],
    ),
    material="black plastic",
    colour="#1a1a1c",
    finish="satin black",
    detail=["Small ribbed slider in a window, left PHONO, right LINE as you look at the rear."],
    motion=dict(kind="slide", axis="x", travel_mm=rear(3.0, "window less slider", 0.8)),
    refs=[("REAR", "both straight on"), ("MFR", "places"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Dark window, small ribbed slider."],
    unknown=["how far the slider stands out"],
)
for s, x in ((2, 75.22), (1, 29.05)):
    P.put(
        "phono_switch",
        f"ch{s}.phono_line",
        (df(x, "middle", 0.4), df(16.7, "middle, above the desk", 0.4)),
        f"channel {s} in",
        f"Channel {s} phono or line",
        positions=["PHONO", "LINE"],
        manual_ref="p.4",
        **R_,
    )
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rear(11.8, "metal shell", 0.4), hgt=rear(10.6, "metal shell", 0.4), protrude=est(0.6, "about level with the wall", 0.5)
    ),
    dims=dict(
        mouth_w=rear(8.6, "opening", 0.4),
        mouth_h=rear(7.7, "opening", 0.4),
        tongue_w=rear(5.8, "white tongue", 0.3),
        tongue_h=rear(3.5, "white tongue", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-5.9, -5.3, 5.9, 5.3, 0.4, 2),
                holes=[[[-4.3, 3.9], [4.3, 3.9], [4.3, -2.2], [2.7, -3.8], [-2.7, -3.8], [-4.3, -2.2]]],
                h=0.6,
                metal=True,
            ),
            dict(box=[8.6, 7.7, 0.05], colour="#b9ab93"),
            dict(box=[5.8, 3.5, 0.5], colour="#f2f0ea"),
        ],
    ),
    material="nickel-plated steel shell, white plastic inside",
    colour="#b8b3ad",
    finish="bright nickel, white inside",
    detail=["The two upper corners of the mouth are cut."],
    refs=[("REAR", "straight on"), ("MFR", "place"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Shell with the usual type B opening, white tongue."],
    standard="USB type B",
)
P.put(
    "usb_b",
    "usb.pc",
    (df(75.2, "middle", 0.4), df(52.7, "middle, above the desk", 0.4)),
    "usb",
    "USB to the computer",
    label="TO PC",
    manual_ref="p.4",
    **R_,
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(w=df(14.6, "metal shell", 0.4), hgt=df(7.2, "metal shell", 0.4), protrude=est(0.5, "about level with the wall", 0.5)),
    dims=dict(
        wall_opening_w=df(15.9, "dark cut-out in the wall", 0.5),
        wall_opening_h=df(8.4, "dark cut-out in the wall", 0.5),
        tongue_h=rear(2.0, "tongue", 0.4),
    ),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.4,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-7.95, -4.2, 7.95, 4.2, 1.0), h=0.03, colour="#050506"),
            dict(xy=rrect(-7.3, -3.6, 7.3, 3.6, 0.5), holes=[rrect(-6.5, -2.8, 6.5, 2.8, 0.3)], h=0.5, metal=True),
            dict(box=[13.0, 5.6, 0.06], colour="#070708"),
            dict(box=[11.4, 2.0, 0.3], at=[0, -1.2, 0.04], colour="#19191b"),
        ],
    ),
    material="nickel-plated steel shell, black plastic inside",
    colour="#b5b0a8",
    finish="bright nickel, black inside",
    refs=[("MFR", "places and size"), ("REAR", "straight on"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Flat shell in a dark cut-out, black tongue in its upper half."],
    standard="USB type A",
)
for n, x in ((2, 52.75), (1, 34.1)):
    P.put(
        "usb_a",
        f"usb.a{n}",
        (df(x, "middle", 0.4), df(51.5, "middle, above the desk", 0.4)),
        "usb",
        f"USB for controllers {n}",
        label=f"USB {n}",
        manual_ref="p.4",
        **R_,
    )
P.part(
    "power_switch",
    "Mains rocker switch",
    "button",
    dict(
        w=df(21.1, "frame", 0.4),
        hgt=df(15.1, "frame", 0.4),
        protrude=est(4.5, "high side of the rocker; seen in the pictures only as shade", 1.5),
    ),
    dims=dict(
        frame_h=est(1.6, "low frame", 0.5),
        rocker_w=rear(15.8, "rocker", 0.5),
        rocker_h=rear(10.6, "rocker", 0.5),
        dot_dia=rear(1.9, "white dot", 0.3),
    ),
    look=dict(type="switch", style="rocker", positions=2, cap_color="#141416"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(xy=rrect(-10.55, -7.55, 10.55, 7.55, 0.5), holes=[rrect(-8.1, -5.5, 8.1, 5.5, 0.3)], h=1.6),
            dict(box=[16.2, 11, 0.3], colour="#050505"),
            dict(pts=[[-7.9, 0.3], [7.9, 0.3], [7.9, 1.5], [3.9, 2.2], [-7.9, 4.5]], d=10.6),
            dict(cyl=[1.9, 0.3], at=[1.6, 0, 2.55], axis=[0.19, 0, 0.98], colour="#f0f0f0"),
        ],
    ),
    material="black plastic",
    colour="#141416",
    finish="satin black, white dot",
    detail=[
        "Rocker in a low frame; a white dot near its middle, no signs on it.",
        "OFF at the left, ON at the right as you look at the rear.",
    ],
    motion=dict(kind="rocker", max_deg=est(12, "usual for this switch", 4)),
    refs=[("MFR", "place and size"), ("REAR", "straight on"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Frame, tilted rocker, white dot."],
    unknown=["real height of the rocker"],
)
P.put(
    "power_switch",
    "power.switch",
    (df(235.45, "middle", 0.4), df(53.7, "middle, above the desk", 0.4)),
    "power",
    "Mains switch",
    label="POWER",
    positions=["OFF", "ON"],
    manual_ref="p.4",
    **R_,
)
P.part(
    "mains_inlet",
    "Mains inlet",
    "socket",
    dict(w=df(31.0, "black frame", 0.4), hgt=df(22.1, "black frame", 0.4), protrude=est(2.5, "low frame", 1.2)),
    dims=dict(
        frame_r=rear(3.6, "corners", 0.5),
        opening_w=rear(24.6, "opening for the plug", 0.5),
        opening_h=rear(16.8, "opening for the plug", 0.5),
        corner_cut=rear(5.4, "both upper corners", 0.6),
        pin_w=est(2.0, "IEC 60320 C14", 0.2),
        pin_h=est(4.0, "IEC 60320 C14", 0.4),
        pin_pitch=est(14.0, "IEC 60320 C14", 0.3),
    ),
    look=dict(type="socket", style="iec"),
    profile=dict(
        kind="solids",
        c="drw",
        src="MFR",
        tol=0.5,
        base="face of the rear wall",
        solids=[
            dict(
                xy=rrect(-15.5, -11.05, 15.5, 11.05, 3.6),
                holes=[[[-12.3, 8.2], [12.3, 8.2], [12.3, -3.2], [6.9, -8.6], [-6.9, -8.6], [-12.3, -3.2]]],
                h=2.5,
                round=0.4,
            ),
            dict(box=[25, 17.2, 0.3], colour="#050505"),
        ]
        + [
            dict(box=[2.0, 4.0, 2.0], at=[a, b, 0.3], colour="#b9b6ae", metal=True)
            for a, b in ((0, -2.4), (-7.0, 1.8), (7.0, 1.8))
        ],
    ),
    material="black plastic, metal pins",
    colour="#151517",
    finish="satin black",
    detail=[
        "Three-pin inlet with two cut upper corners, earth pin on top in the middle.",
        "Held by two wall screws left and right.",
    ],
    refs=[("MFR", "place and size"), ("REAR", "straight on"), ("MK2R", "on the MKII"), ("LMQR", "second picture")],
    build=["Frame with the opening, three flat pins on a dark floor."],
    standard="IEC 60320 C14 inlet",
)
P.put(
    "mains_inlet",
    "power.inlet",
    (df(228.31, "middle", 0.4), df(30.0, "middle, above the desk", 0.4)),
    "power",
    "Mains inlet",
    label="AC IN ~",
    manual_ref="p.4",
    **R_,
)

# ---- printing on the top ---------------------------------------------------------------------------------------------------
INK, DIM, FIELD, BLUEP = "#e6e7e7", "#a9abad", "#151518", "#1f82cc"
P.print(
    "printed_fill",
    [104.45, 0.3, 160.6, 292.1],
    "TOP",
    color=FIELD,
    corner_r=0,
    what="middle field: smoother and more glossy than the paint round it, no step",
)
P.print(
    "printed_frame",
    [104.45, 0.3, 160.6, 292.1],
    "MTOP",
    line_mm=0.1,
    corner_r=0,
    color="#0f0f10",
    what="edge of the middle field",
)
for w_, b in (
    ("MIC/AUX", [25.62, 10.7, 39.38, 13.0]),
    ("OUT", [229.0, 10.38, 235.75, 12.75]),
    ("PHONO / LINE", [45.12, 21.25, 56.38, 22.62]),
    ("PHONO / LINE", [208.75, 21.25, 219.88, 22.62]),
    ("LINE", [52.5, 24.62, 56.38, 25.95]),
    ("LINE", [208.62, 24.62, 212.5, 26.0]),
    ("SERATO (USB)", [44.25, 27.88, 56.5, 29.38]),
    ("SERATO (USB)", [208.88, 28.0, 221.0, 29.5]),
    ("LOAD", [108.88, 29.5, 117.38, 31.7]),
    ("LOAD", [148.12, 29.5, 156.5, 31.75]),
    ("TRIM", [78.88, 36.5, 86.62, 38.88]),
    ("TRIM", [178.75, 36.5, 186.62, 38.88]),
    ("LEVEL", [27.75, 36.62, 37.38, 39.0]),
    ("MASTER", [225.88, 36.62, 238.88, 39.0]),
    ("LIBRARY", [125.88, 45.62, 139.38, 47.88]),
    ("SYNC", [148.0, 52.25, 156.38, 54.62]),
    ("SYNC", [108.88, 52.38, 117.38, 54.75]),
    ("LOW", [21.38, 64.6, 26.4, 66.12]),
    ("HI", [38.75, 64.6, 40.88, 66.0]),
    ("TONE", [28.25, 67.12, 36.75, 69.5]),
    ("BOOTH", [226.88, 67.12, 238.0, 69.5]),
    ("HI", [81.0, 68.5, 84.25, 70.75]),
    ("HI", [181.12, 68.5, 184.25, 70.75]),
    ("BEATS", [27.5, 76.38, 37.5, 78.75]),
    ("BEATS", [227.5, 76.5, 237.38, 78.88]),
    ("MASTER", [138.7, 81.4, 147.5, 82.75]),
    ("CUE", [122.12, 81.5, 125.88, 82.88]),
    ("MIX", [129.75, 83.5, 135.25, 85.62]),
    ("MID", [79.38, 98.5, 85.75, 100.75]),
    ("MID", [179.5, 98.5, 185.75, 100.75]),
    ("HEADPHONES", [121.5, 113.5, 143.62, 115.75]),
    ("FX2", [229.62, 119.0, 235.25, 121.38]),
    ("FX1", [29.75, 119.12, 34.88, 121.38]),
    ("LOW", [78.75, 128.5, 86.25, 130.9]),
    ("LOW", [178.75, 128.5, 186.25, 130.9]),
    ("SAMPLER", [125.12, 149.75, 140.12, 151.88]),
    ("CUES", [114.5, 161.75, 123.0, 163.88]),
    ("SAMPLER", [142.25, 161.62, 157.38, 163.88]),
    ("FILTER", [77.38, 167.12, 87.75, 169.5]),
    ("FILTER", [177.38, 167.12, 187.75, 169.5]),
    ("LOOP", [227.75, 169.25, 237.0, 171.6]),
    ("LOOP", [27.75, 169.38, 37.0, 171.75]),
    ("L", [122.62, 282.25, 124.38, 284.65]),
    ("R", [140.62, 282.12, 142.5, 284.62]),
):
    P.text(w_, [top(v, tol=0.3) for v in b], src="TOP", color=INK, font="wide bold sans")
for w_, b in (
    ("BACK", [127.25, 50.5, 138.12, 55.0]),
    ("OFF", [108.75, 55.88, 117.62, 60.38]),
    ("OFF", [147.88, 55.88, 156.75, 60.38]),
    ("FX SELECT", [24.0, 134.0, 40.75, 138.75]),
    ("FX SELECT", [224.0, 134.0, 240.75, 138.75]),
    ("ROLL", [27.25, 172.62, 37.38, 177.3]),
    ("ROLL", [227.25, 172.62, 237.38, 177.25]),
):
    P.print("printed_fill", b, "TOP", color=INK, corner_r=0.3, what="light field behind a word")
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    ww = {"BACK": 6.9, "OFF": 5.0, "FX SELECT": 13.4, "ROLL": 6.7}[w_]
    P.text(
        w_, [R2(cx - ww / 2), R2(cy - 0.95), R2(cx + ww / 2), R2(cy + 0.95)], src="TOP", color="#2a2a2c", font="thin wide sans"
    )
for x in (32.5, 232.5):
    P.text("BANK", [R2(x - 3.8), 292.3, R2(x + 3.8), 294.3], src="MTOP", color="#1c1c1e", level=PADH + 0.02)
    P.text("ON", [R2(x - 2.4), 127.5, R2(x + 2.4), 129.5], src="TOP", color="#2b3b52", level=1.32)
P.text("SHIFT", [128.0, 184.1, 137.0, 186.3], src="TOP", color=INK, level=1.35)
for x in (82.5, 182.5):
    P.print(
        "printed_arc",
        [x - 12.2, 153 - 12.2, x + 12.2, 153 + 12.2],
        "TOP",
        centre=[x, 153.0],
        r_outer=12.2,
        arcs=[dict(a0=-148, a1=148, w0=1.4, w1=1.4)],
        color=BLUEP,
        what="blue ring round the FILTER knob, open toward the player",
    )
    L = [
        [R2(a + x - 82.5), R2(221.3 + 2.2525 * i), R2(b + x - 82.5), R2(221.3 + 2.2525 * i)]
        for i in range(21)
        for a, b in ((70.2 if i % 2 == 0 else 70.55, 80.75), (84.5, 95.0 if i % 2 == 0 else 94.6))
    ]
    P.print(
        "printed_lines",
        [x - 12.3, 221.1, x + 12.5, 266.6],
        "TOP",
        points=L,
        line_mm=0.4,
        color=INK,
        what="21 lines left and right of the channel fader, every second one 0.4 shorter",
    )
for x in (111.9, 153.4):
    P.print(
        "printed_lines",
        [x - 0.2, 302.8, x + 0.2, 325.6],
        "USED",
        points=[[x, 302.8, x, 312.2], [x, 315.5, x, 325.6]],
        line_mm=0.4,
        color=INK,
        what="end line of the crossfader; 41.5 apart in three solved pictures (the shop picture from above shows 45: a retouched place)",
    )
P.print(
    "printed_lines",
    [132.35, 302.8, 132.75, 325.5],
    "USED",
    points=[[132.6, 302.8, 132.6, 305.2], [132.6, 322.7, 132.6, 325.5]],
    line_mm=0.4,
    color=INK,
    what="middle marks of the crossfader",
)
P.brand([15.25, 316.12, 52.25, 334.62], "TOP", "maker word, line and model word")
P.brand([204.5, 319.0, 243.25, 328.5], "TOP", "partner logo")


# ---- printing on the front -------------------------------------------------------------------------------------------------
def ftxt(w_, b, face="front", src="FRONT", color=INK, **k):
    P.text(w_, [photo(v, src, tol=0.4) for v in b], src=src, face=face, color=color, font="bold sans", **k)


for w_, b in (
    ("SPLIT CUE", [228.69, 55.17, 243.68, 57.17]),
    ("MIC", [14.43, 47.47, 20.8, 49.84]),
    ("OFF", [229.83, 44.21, 234.83, 46.08]),
    ("ON", [238.96, 44.09, 242.7, 46.0]),
    ("MIC", [37.69, 43.62, 42.56, 45.49]),
    ("OFF", [44.69, 43.62, 49.69, 45.49]),
    ("AUX", [51.82, 43.63, 57.31, 45.5]),
    ("CF CURVE", [152.72, 34.96, 166.59, 36.9]),
    ("CH1 CURVE", [66.96, 34.92, 81.96, 36.79]),
    ("CF CUT-IN", [112.71, 34.94, 126.46, 36.81]),
    ("CH2 CURVE", [197.1, 34.98, 212.84, 36.85]),
    ("REVERSE", [88.47, 29.07, 100.72, 31.0]),
    ("REVERSE", [133.6, 29.09, 145.72, 31.0]),
    ("REVERSE", [178.6, 29.12, 190.85, 31.0]),
    ("OFF", [133.0, 18.13, 137.87, 20.01]),
    ("ON", [141.25, 18.14, 144.99, 20.01]),
    ("OFF", [87.99, 17.99, 92.99, 19.86]),
    ("ON", [96.37, 17.99, 99.99, 19.86]),
    ("OFF", [178.0, 18.1, 183.0, 19.95]),
    ("ON", [186.38, 18.04, 190.12, 19.91]),
    ("L", [39.49, 16.22, 40.86, 17.97]),
    ("R", [53.62, 16.35, 55.11, 18.1]),
    ("HEADPHONES", [222.89, 9.9, 247.02, 12.2]),
):
    ftxt(w_, b)
ftxt("AUX", [43.9, 12.25, 51.0, 14.2], src="MK2")  # only on the MKII
P.print(
    "printed_frame",
    [63.0, 12.5, 216.46, 39.35],
    "FRONT",
    face="front",
    line_mm=0.55,
    corner_r=1.8,
    color=INK,
    what="frame round the fader settings",
)
P.print(
    "printed_lines",
    [108.2, 12.8, 171.8, 39.1],
    "FRONT",
    face="front",
    points=[[108.55, 12.8, 108.55, 39.1], [171.35, 12.8, 171.35, 39.1]],
    line_mm=0.5,
    color=INK,
    what="two dividers; a screw sits on each",
)
for x in (74.51, 119.75, 159.96, 205.2):
    P.print(
        "printed_arc",
        [x - 7.3, 18.2, x + 7.3, 32.8],
        "FRONT",
        face="front",
        centre=[x, 25.52],
        r_outer=7.25,
        arcs=[dict(a0=-147, a1=147, w0=0.45, w1=0.45)],
        color=INK,
        what="scale of the small knob",
    )
    P.print(
        "printed_ticks",
        [x - 8, 17.5, x + 8, 33.5],
        "FRONT",
        face="front",
        centre=[x, 25.52],
        r0=6.9,
        r1=7.9,
        marks=[[a, 0.45] for a in (-147, -98, -65, -33, 0, 33, 65, 98, 147)],
        color=INK,
        what="marks of the scale",
    )
SOFT = lambda x: [[x, 15.0], [x + 0.9, 16.4], [x + 2.4, 17.4], [x + 4.5, 17.8]]
HARD = lambda x: [[x, 15.0], [x + 1.4, 17.8], [x + 5.1, 17.8]]
for f, x, w_, what in (
    (SOFT, 66.8, 4.5, "soft curve"),
    (HARD, 74.9, 5.1, "steep curve"),
    (SOFT, 197.15, 4.5, "soft curve"),
    (HARD, 205.3, 5.1, "steep curve"),
):
    P.print(
        "printed_path",
        [x, 14.9, x + w_, 17.95],
        "FRONT",
        face="front",
        points=[[R2(a), b] for a, b in f(x)],
        line_mm=0.4,
        color=INK,
        what=what,
    )
for x, w_, pts, what in (
    (113.4, 4.5, [[0, 15.0, 4.5, 17.8], [0, 17.8, 4.5, 15.0]], "crossing lines"),
    (
        121.75,
        4.5,
        [
            [0, 15.0, 1.3, 15.0],
            [1.3, 15.0, 3.2, 17.8],
            [3.2, 17.8, 4.5, 17.8],
            [0, 17.8, 1.3, 17.8],
            [1.3, 17.8, 3.2, 15.0],
            [3.2, 15.0, 4.5, 15.0],
        ],
        "crossing lines with flat ends",
    ),
    (
        152.25,
        4.6,
        [[0, 17.8, 1.4, 17.3], [1.4, 17.3, 4.6, 15.0], [4.6, 17.8, 3.2, 17.3], [3.2, 17.3, 0, 15.0]],
        "crossing curves",
    ),
    (162.5, 5.5, [[0, 15.0, 1.3, 17.8], [0, 17.8, 5.5, 17.8], [5.5, 15.0, 4.2, 17.8]], "steep sides under one line"),
):
    P.print(
        "printed_lines",
        [x, 14.9, x + w_, 18.0],
        "FRONT",
        face="front",
        points=[[R2(x + a), b, R2(x + c), d] for a, b, c, d in pts],
        line_mm=0.4,
        color=INK,
        what=what,
    )
P.print(
    "printed_path",
    [227.1, 14.4, 242.7, 21.4],
    "FRONT",
    face="front",
    points=[[227.3, 16.4], [227.3, 14.7], [242.38, 14.7], [242.38, 21.4]],
    line_mm=0.45,
    color=INK,
    what="line that ties both headphone sockets",
)
P.brand([96.94, 48.76, 181.55, 63.08], "FRONT", "maker sign and word", face="front")

# ---- printing on the rear (MKII) -------------------------------------------------------------------------------------------
for w_, b, h_ in (
    ("CAUTION", [90.59, 77.97, 103.93, 80.2], 0),
    ("WARNING", [50.42, 77.96, 64.76, 80.2], 0),
    ("TO REDUCE THE RISK OF FIRE OR", [76.6, 75.4, 103.92, 76.8], 1),
    ("ELECTRIC SHOCK, DO NOT EXPOSE THIS", [70.85, 72.85, 103.9, 74.25], 1),
    ("APPLIANCE TO RAIN OR MOISTURE. THIS", [70.84, 70.3, 104.02, 71.7], 1),
    ("PRODUCT IS NOT INTENDED FOR USE", [73.57, 67.77, 104.01, 69.15], 1),
    ("OTHER THAN STATED.", [86.78, 65.29, 103.99, 66.65], 1),
    ("TO PREVENT ELECTRIC SHOCK DO NOT", [32.56, 75.5, 64.74, 76.9], 1),
    ("REMOVE COVER. NO USER SERVICABLE", [32.43, 72.9, 64.73, 74.3], 1),
    ("PARTS INSIDE. LEAVE SERVICING TO", [35.28, 70.4, 64.72, 71.8], 1),
    ("QUALIFIED SERVICE PERSONAL.", [39.64, 67.8, 64.83, 69.2], 1),
    ("BALANCED OUTPUT", [160.12, 61.09, 184.69, 63.1], 0),
    ("TO PC", [71.04, 59.93, 78.89, 61.85], 0),
    ("R", [189.05, 57.74, 190.66, 59.65], 0),
    ("L", [154.12, 57.72, 155.48, 59.6], 0),
    ("USB 2", [49.19, 56.75, 56.79, 58.67], 0),
    ("USB 1", [30.73, 56.8, 38.08, 58.7], 0),
    ("GROUND", [70.75, 25.98, 80.1, 27.59], 0),
    ("GROUND", [24.59, 25.96, 34.07, 27.57], 0),
    ("L", [139.78, 31.97, 141.51, 34.21], 0),
    ("R", [139.71, 17.35, 141.57, 19.6], 0),
    ("MASTER", [128.94, 10.25, 137.66, 11.9], 0),
    ("RECORD", [114.72, 10.33, 123.82, 11.94], 0),
    ("LINE", [103.24, 10.32, 107.72, 11.94], 0),
    ("PH/LN", [88.14, 10.32, 94.62, 11.93], 0),
    ("PHONO", [75.79, 10.31, 83.52, 11.93], 0),
    ("LINE", [69.68, 10.31, 74.29, 11.92], 0),
    ("LINE", [57.2, 10.3, 61.81, 11.92], 0),
    ("PH/LN", [42.23, 10.3, 48.59, 11.91], 0),
    ("PHONO", [29.63, 10.25, 37.48, 11.91], 0),
    ("LINE", [23.52, 10.25, 28.13, 11.91], 0),
    ("R", [170.59, 6.99, 172.08, 8.86], 0),
    ("BOOTH", [156.87, 6.99, 165.59, 8.85], 0),
    ("L", [150.63, 6.98, 151.87, 8.85], 0),
):
    ftxt(w_, b, "rear", "REAR")
for w_, b in (
    ("POWER", [231.0, 64.9, 240.4, 66.9]),
    ("OFF", [241.1, 62.2, 245.3, 63.9]),
    ("ON", [226.0, 62.2, 229.4, 63.9]),
    ("AC IN ~", [222.28, 42.1, 232.09, 44.2]),
):
    ftxt(w_, b, "rear", "MK2R")
for a, b, n in ((22.0, 66.45, 1), (68.2, 112.36, 2)):
    P.print("printed_fill", [a, 40.54, b, 44.0], "REAR", face="rear", color=INK, corner_r=0.1, what="light bar behind a word")
    m = (a + b) / 2
    P.text(
        f"CHANNEL {n}", [R2(m - 8.95), 41.1, R2(m + 8.95), 43.3], src="REAR", face="rear", color="#1c1c1e", font="thin wide sans"
    )
    P.print(
        "printed_frame",
        [a, 5.2, R2(a + 29.7), 40.0],
        "REAR",
        face="rear",
        line_mm=0.45,
        corner_r=1.6,
        color=INK,
        what="frame round PH/LN and GROUND",
    )
    P.print(
        "printed_frame",
        [R2(a + 30.35), 8.9, b, 40.0],
        "REAR",
        face="rear",
        line_mm=0.45,
        corner_r=1.6,
        color=INK,
        what="frame round LINE",
    )
    P.print(
        "printed_fill",
        [a, 5.2, R2(a + 29.7), 9.2],
        "MFR",
        face="rear",
        color=INK,
        corner_r=1.4,
        what="light bar at the foot of the frame",
    )
    P.text("SERATO INPUT", [R2(a + 7.1), 6.4, R2(a + 22.6), 8.1], src="REAR", face="rear", color="#1c1c1e", font="thin wide sans")
P.print("printed_icon", [250.9, 69.46, 261.21, 79.52], "REAR", face="rear", icon="crossed-out wheeled bin", color=INK)
P.print("printed_fill", [251.59, 65.35, 260.31, 67.59], "REAR", face="rear", color=INK, corner_r=0, what="bar under the bin")
P.print("printed_icon", [224.69, 70.93, 232.15, 76.16], "REAR", face="rear", icon="approval letters CE", color=INK)
P.brand([156.09, 67.07, 216.41, 81.47], "REAR", "partner logo", face="rear")
P.brand([186.68, 5.57, 243.3, 16.82], "MK2R", "large maker word of the MKII", face="rear")

# ---- checks ----------------------------------------------------------------------------------------------------------------
P.check("desk to the pointer of the knobs, front drawing", 104.0, 104.1, "SPEC", 1.0)
P.check("drawn depth from ground post to front knob against the published depth", 366.6, 369.0, "SPEC", 1.0)
P.check("travel of the channel fader between the first and the last line", 45.05, 45.0, "TOP", 0.5)

# ---- words, cameras ---------------------------------------------------------------------------------------------------------
P.gaps = [
    "Places on front and rear come from the maker drawing; the straight photos of the first Duo agree within 0.5 mm. Heads of the rear wall screws look about 0.6 mm smaller in the photo than drawn.",
    "bottom: no picture of the underside was found anywhere (maker, shops, used offers, dust cover makers). Bottom screws, openings and labels are not known. Four round feet are drawn in the front view: their x, size and height are measured, their y is an estimate (+-20 mm); round or square cannot be told.",
    "inside: no picture of the open unit was found; only the Galileo crossfader module is shown on its own.",
    "Right end: no straight picture was found. It is measured from two solved angled pictures of the MKII (seam, sunk strip, four screws), good to about 1 mm.",
    "Left end: seen only on one small picture (Duo under a dust cover): plain, with the same screws as far as one can see. It is built as the mirror image of the right end.",
    "Rear wall: how far it lies in front of the rear edge of the plate is not sure: 0.9 +-0.8 mm. The MKII rear photo does not fix it (all values from 0.7 to 2.5 fit equally).",
    "Rear of the MKII: only angled pictures of the MKII itself. The straight rear photo and drawing are of the first Duo; sockets, screws and words are at the same places on the MKII pictures. The label under the mains inlet differs: here is the MKII's large maker word.",
    "The front drawing shows one general knob for all. Real knobs come in three bodies (small, FILTER / FX, encoder), measured in the photos; their heights spread by up to 0.9 mm between two solved pictures.",
    "Microphone socket: the maker drawing shows a ring 8 mm long; two solved photos agree on 4.6 mm: the photos were taken.",
    "Crossfader end lines: 41.5 mm apart on the used unit and on both angled pictures; the shop picture straight from above shows them 45 apart, so that place of the picture is retouched and was not used.",
    "Crossfader module: hidden under the plate; no straight view and no scale. Its width, depth and height are estimates; only the 8 mm stem is published.",
    "Depth of switches, inlet and rocker, length of screws and thickness of the case sheet cannot be seen: estimates, marked so.",
    "Colours of lit pads are free (RGB); those given are the ones on the maker's pictures. Level lights: colours from the first Duo's pictures with the lights on.",
]
P.brief = dict(
    summary="Two-channel battle mixer for Serato DJ: a black steel box, 265 x 347.5 mm plate, 85.4 mm high at the panel, vertical walls; the front panel turns both corners. Grainy powder coat with one clear glossy field down the middle. 22 fluted knobs in three bodies (white, grey, blue or black foot), eight milky lit pads, thirteen clear keys, four slim level strips, two channel faders and the Galileo crossfader; front with fader settings and sockets, rear with sockets.",
    start_from="The DJM-S9 and TTM57mkII packets give the same kind of parts: RCA, XLR, 1/4 in and USB sockets, inlet, wall screws, wedge fader caps. The first Mixars Duo is the same housing, panel and front with another crossfader and another rear label.",
    new_shapes=[
        "Tray case whose front panel turns the corner 14.7 mm deep, then a sunk strip 5 mm wide with a half-round notch at its foot.",
        "Slim fluted knob on a coloured cone, with a raised line over the top and down the flank.",
        "FILTER / FX knob: thicker, 1.4 mm lower, black cone on a thin glossy ring.",
        "Hollow-topped encoder with a flat rim on a glossy flange.",
        "Clear key with a rounded step and a raised field; dark sign printed on it.",
        "Smoked level strip with ten moulded windows, round at one end.",
        "Leaning round pin in a round-ended slot (CUES / SAMPLER).",
        "Large screws in dishes pressed into the sheet along the top of the rear and both ends.",
    ],
)
P.play = [
    "Source switch for each channel: PHONO / LINE, LINE or SERATO (USB).",
    "TRIM sets the level of the channel, HI, MID and LOW its equalizer; FILTER is off in the middle. The strips beside the knobs show the level.",
    "Channel faders set the volume, the crossfader goes from channel 1 to channel 2; the small knobs and switches in the front set their curves, the cut-in and reverse.",
    "Pads play cue points or samples: the CUES / SAMPLER lever chooses. BANK changes between cues 1 to 4 and 5 to 8.",
    "LOOP: turn for the length, press for loop on or off; with SHIFT held it is loop roll.",
    "FX 1 and FX 2: the knob sets the depth, ON switches it, SHIFT with ON selects the effect, BEATS changes the beat fraction.",
    "LIBRARY scrolls and goes one level in when pressed, with SHIFT one level back; LOAD puts the track on a deck, SYNC joins the tempo, with SHIFT off.",
    "Headphone keys send a channel to the phones; MIX goes from cue to master, SPLIT CUE in the front parts them left and right.",
    "MASTER, BOOTH, HEADPHONES and SAMPLER are the volumes; the two strips L and R show the master level.",
]
for src, f in (("TOP", "flat"),):
    if os.path.exists(f"{RAW}/work/{f}.json"):
        P.flat_file(
            src,
            f"work/{f}.json",
            note="Most of the pieces counted as off are knobs, faders and lit keys: the camera sees their tops in perspective and light blurs the key edges; the drawn outlines sit on the feet (looked at). First Duo, same panel; its dots behind the FX groups are not on the MKII, and its crossfader end lines are retouched",
        )
for k, f in (("MK2", "mk2"), ("LMQ", "lmq"), ("USED", "used")):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
