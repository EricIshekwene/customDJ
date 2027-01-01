"""Pioneer CDJ-850 (2010) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-cdj-850"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SVC = "manual/323405af-87f8-427d-8baa-ed675360b1e2.pdf", "service/CDJ850.pdf"
for k, p, t in (("M13", 13, "top, rear and front view drawings, to scale"), ("M29", 29, "specifications")):
    P.source(k, MAN, page=p, title=f"Operating instructions p.{p}: {t}", tag="drw" if p == 13 else "pub", tol=0.2)
for k, p, t in (
    ("S3", 3, "exploded view of the exterior, isometric"),
    ("S4", 4, "parts list of the exterior"),
    ("S5", 5, "exploded view of the control panel"),
    ("S6", 6, "parts list of the control panel"),
    ("S8", 8, "parts list of the jog dial"),
):
    P.source(k, SVC, page=p, title=f"CDJ-850 service sheet, {t}", tag="drw", tol=1.5)
for k, f, t in (
    ("TOP", "pioneerdj_cdj-850_1.png", "Maker picture from straight above, 3551 px, silver"),
    ("HERO", "pioneerdj_cdj-850_2.png", "Maker picture, three-quarter view, 3785 px, silver"),
    ("REAR", "pioneerdj_cdj-850_3.png", "Maker picture, straight rear, 4083 px"),
    ("FRONT", "pioneerdj_cdj-850_4.png", "Maker picture, straight front, 4206 px"),
    ("RIGHT", "pioneerdj_cdj-850_5.png", "Maker picture, straight right end, 4722 px"),
    ("HERO2", "pioneerdj_cdj-850_6.png", "Maker picture, three-quarter view, USB stick in place"),
    ("CKEY", "microcms-assets_4CE9DC42", "Maker close-up: TAG LIST key, lit"),
    ("CDIS", "microcms-assets_1437F5EA", "Maker close-up: display lit"),
    ("CLOOP", "microcms-assets_53ACA314", "Maker close-up: auto beat loop keys"),
    ("BLACK", "digitaldjtips_PIoneer", "Black version, three-quarter view from the left"),
    ("UBOT", "imageflux_20261222_153045", "Used black unit from below"),
    ("UBOT2", "imageflux_4103c5eb", "Used silver unit from below"),
    ("UFOOT", "imageflux_b81ea93e", "Used silver unit from below: front foot, pocket with screws"),
    ("UREAR", "imageflux_20261222_152907", "Used black unit from the rear and above"),
    ("UREAR2", "imageflux_ec17a708", "Used silver unit, rear"),
    ("UFRONT", "imageflux_117b41d8", "Used silver unit, front and lip"),
    ("ULEFT", "imageflux_20261222_152818", "Used black unit, left end"),
    ("UEND", "imageflux_6baf1771", "Used silver unit, end wall"),
    ("UTOP", "imageflux_7dd918f9", "Used silver unit from above, off"),
    ("UJOG", "imageflux_aebbb176", "Used silver unit: jog ring close up"),
    ("UDISP", "imageflux_20261222_152953", "Used black unit: display housing and right column"),
):
    P.source(k, "photo/" + next(n for n in sorted(os.listdir(f"{P.raw}/photo")) if n.startswith(f)), title=t)
T, F, R, R2 = (P.drawing(f"work/{n}.json", "M13") for n in ("top", "front", "rear", "rear2"))


def S(x, y, w=None, h=None, D=T, tol=0.7, need=True):
    """the drawn shape with this middle and this width: finds it by place, and stops when nothing is there"""
    L = [
        (abs(f["x"] - x) + abs(f["y"] - y) + 3 * (abs(f["w"] - w) if w else 0) + 3 * (abs(f["h"] - h) if h else 0), f["id"])
        for f in D.F.values()
        if abs(f["x"] - x) < tol
        and abs(f["y"] - y) < tol
        and (w is None or abs(f["w"] - w) < 0.35)
        and (h is None or abs(f["h"] - h) < 0.35)
    ]
    if L:
        return D[min(L)[1]]
    if need:
        raise SystemExit(
            f"no shape at {x},{y} w {w}: "
            + " ".join(
                f"{f['x']:.1f},{f['y']:.1f},{f['w']:.1f}x{f['h']:.1f}"
                for f in D.F.values()
                if abs(f["x"] - x) < 1.5 and abs(f["y"] - y) < 1.5 and f["w"] > 1
            )
        )


hp = lambda v, what, t=0.4: photo(v, "HERO", f"{what}, read in the solved picture", t)
AW = lambda v, how, t=0.4: photo(v, "REAR", how, t)
UB = lambda v, how, t=1.5: photo(v, "UBOT", how + ", camera solved from the shell corners and the feet", t)
ar = lambda f: (f.x, f.y)
WHITE, INK, SILVER, BLACK = "#e6e6e6", "#3b3c41", "#b9bcc2", "#17171a"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D, H = pub(305, "M29"), pub(364.4, "M29"), drw(87.5, "M13", "top face of the control panel")
CX, CY = 152.5, 185.0
P.identity = dict(
    brand="Pioneer",
    model="CDJ-850",
    maker="Pioneer Corporation",
    category="media player",
    decks=1,
    mixer_channels=0,
    year_released=2010,
    status="discontinued",
    colours=["silver", "black"],
    also_called="CDJ-850-K (the black version)",
)
P.body(
    W,
    D,
    H,
    drw(40.0, "M13", "feet that are one piece with the chassis"),
    corner_r=drw(4.0, "M13", "rear corners in plan"),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(105.5, "M29"), weight_kg=pub(3.3, "M29")),
    measured=dict(
        display_top_mm=drw(90.5, "M13", "face of the display housing"),
        jog_top_mm=drw(105.5, "M13", "jog plate, the highest point"),
    ),
    feet=dict(count=4, dia_mm=54.6, centres_mm=[[34.4, 42.5], [270.6, 42.5], [34.4, 330.5], [270.6, 330.5]]),
    engine=dict(
        body_color="#b9bcc2",
        face_color="#b9bcc2",
        top_color="#bfc2c8",
        legend_color="#3b3c41",
        top_roughness=0.55,
        top_metalness=0.25,
    ),
)
P.materials = [
    dict(
        part="upper shell",
        material="ABS (est)",
        finish="fine leather grain, silver paint (black on the -K version)",
        color="#b9bcc2",
        src="HERO",
    ),
    dict(part="centre panel", material="part of the shell", finish="smooth, satin silver", color="#c3c6cc", src="HERO"),
    dict(part="chassis", material="ABS (est)", finish="fine grain, dark grey", color="#3a3b40", src="REAR"),
    dict(part="jog plate", material="aluminium (est)", finish="satin, bluish grey", color="#777a80", src="HERO"),
]
P.specs = dict(weight_kg=3.3, display="fluorescent display, about 80 x 37 mm lit")
P.io = [
    dict(panel="rear", what="audio out RCA pair", count=1),
    dict(panel="rear", what="CONTROL 3.5 mm jack", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN IEC C8", count=1),
    dict(panel="top", what="USB type A", count=1),
    dict(panel="front", what="CD slot", count=1),
]
P.check("depth, top drawing at a width of 305", 364.43, 364.4, "M29", 0.3)
P.check("overall height, front drawing at a width of 305", 105.56, 105.5, "M29", 0.5)
P.check("overall height, rear drawing at a width of 305", 105.54, 105.5, "M29", 0.5)
P.check("width of the hull at the rear edge: photo from below against the rear drawing", 169.6, 169.4, "M13", 2)

SZ, SY0, SY1 = 90.5, 4.07, 87.97
P.plane(
    "screen",
    (44.9, SY0, SZ),
    0,
    (215.2, round(SY1 - SY0, 2)),
    "M13",
    "face of the display housing: level, 3 mm above the deck; its rear edge lies 4.07 mm in front of the lower edge of the leaning rear wall",
    0.5,
)
P.plane(
    "lip",
    (0, 344.6, 87.5),
    19.6,
    (305, 15.2),
    "RIGHT",
    "sloped front lip with the model name: 87.5 at y 344.6 to 82.4 at y 358.9",
)


def shell(L, cx=CX, cy=CY):
    """solids in places of the device -> places of a piece whose middle stands at CX, CY, 0"""
    o = []
    for q in L:
        q = dict(q)
        at = list(q.get("at", (cx, cy, 0)))
        if "side" in q:
            q["side"] = [[round(y - at[1], 2), z] for y, z in q["side"]]
        if "pts" in q:
            q["pts"] = [[round(x - at[0], 2), z] for x, z in q["pts"]]
        if "xy" in q:
            q["xy"] = [[round(x - at[0], 2), round(y - at[1], 2)] for x, y in q["xy"]]
        q["at"] = [round(at[0] - cx, 2), round(at[1] - cy, 2), round(at[2], 2)]
        if "within" in q:
            q["within"] = shell([q["within"]], cx, cy)[0]
        o.append(q)
    return o


rr = lambda x0, z0, x1, z1, r, n=5: [
    [round(cx + r * math.cos(a), 2), round(cz + r * math.sin(a), 2)]
    for cx, cz, s in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for a in [math.radians(s + 90 * k / n) for k in range(n + 1)]
]
FEET = [(34.4, 42.5, 1), (270.6, 42.5, 1), (34.4, 330.5, -1), (270.6, 330.5, -1)]
SIDE = [
    [6.8, 40.0],
    [5.8, 41.4],
    [7.1, 86.0],
    [8.5, 87.5],
    [344.6, 87.5],
    [358.9, 82.4],
    [361.6, 80.9],
    [363.2, 77.3],
    [364.4, 42.5],
    [362.4, 40.0],
]
FRONTV = [[1.5, 40.0], [0, 41.4], [0.8, 86.0], [2.3, 87.5], [302.7, 87.5], [304.2, 86.0], [305, 41.4], [303.5, 40.0]]
SLOT = [
    (90.1, 50.4),
    (90.1, 54.9),
    (91.3, 55.0),
    (152.5, 57.4),
    (213.7, 55.0),
    (214.9, 54.9),
    (214.9, 50.4),
    (213.7, 49.3),
    (164.5, 47.0),
    (161.0, 45.7),
    (157, 44.6),
    (152.5, 44.4),
    (148, 44.6),
    (144.0, 45.7),
    (140.5, 47.0),
    (91.3, 49.3),
]
COL = dict(w=40.68, d=334.9, y=176.0)  # key columns: from the edge rounding to the centre panel, y 8.55 to 343.45
P.part(
    "control_panel",
    "Upper shell (control panel)",
    "chassis",
    dict(w=W, d=drw(358.6, "M13", "y 5.8 to 364.4"), h=drw(59.5, "M13", "from 28.0 (nose) to 87.5")),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=SILVER,
    finish="fine leather grain, silver paint",
    maker_part="DNK5786",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="desk",
        solids=shell(
            [
                dict(side=SIDE, w=330, within=dict(pts=FRONTV, d=440)),
                dict(side=[[-5, 58], [90.9, 58], [90.9, 120], [-5, 120]], w=219.0, cut=True),
                dict(box=[COL["w"] + 0.05, COL["d"] + 0.05, 20], at=[22.64, COL["y"], 84.5], cut=True),
                dict(box=[COL["w"] + 0.05, COL["d"] + 0.05, 20], at=[282.36, COL["y"], 84.5], cut=True),
                dict(box=[219.0, 253.1, 20], at=[152.5, 217.44, 84.5], cut=True),
                dict(cyl=[216.4, 20], at=[152.5, 220.94, 80.5], cut=True),
                *[dict(cyl=[36.0, 20], at=[22.98, y, 84.5], cut=True) for y in (324.92, 280.91)],
                dict(box=[21.8, 126.3, 20], at=[283.25, 278.05, 81.5], cut=True),
                dict(pts=rr(63.0, 20, 242.0, 84.6, 8.5), d=30, at=[152.5, 369.5, 0], cut=True),
                dict(
                    side=[[355.6, 65.6], [354.5, 64.8], [350.0, 57.0], [350.0, 49.4], [354.6, 46.6], [355.6, 46.4]],
                    w=200,
                    at=[152.5, CY, 0],
                    within=dict(
                        xy=[[66, 356], [239, 356], [234.5, 354.5], [215, 350], [90, 350], [70.4, 354.5]], h=100, at=[CX, CY, 0]
                    ),
                    cut=True,
                ),
                dict(
                    side=[[346, 40], [346, 49.2], [350.2, 49.2], [361.4, 41.0], [361.4, 28.0], [355, 28.0], [355, 40]],
                    w=175.8,
                    at=[152.5, CY, 0],
                ),
                dict(box=[22.0, 4.4, 20.6], at=[283.1, 7.0, 41.5], cut=True),
                dict(pts=[[41.5, 38], [42.5, 67.5], [262.5, 67.5], [263.5, 38]], d=12, at=[152.5, 8.0, 0], cut=True),
                dict(pts=SLOT, d=15, at=[152.5, 351.0, 0], cut=True),
            ]
        ),
    ),
    detail=[
        "Walls lean in by 0.8 mm from bottom to top.",
        "Edges rounded over 2.3 mm.",
        "Front lip slopes 19.6 degrees and is rounded into the front wall.",
        "Front recess 179 mm wide and 10 mm deep, with a funnel to the disc slot; the nose below it is 13 mm high and stands 7 mm in front of the recess wall.",
        "Half round finger notch in the middle of the shelf.",
        "Black gap line on the front edge of both end walls.",
    ],
    refs=[
        ("M13", "plan, front and rear outlines"),
        ("RIGHT", "end outline"),
        ("FRONT", "recess, shelf, nose"),
        ("S5", "the piece on its own, number 36"),
        ("HERO", "lip, recess"),
    ],
    build=[
        "Pull the end outline 305 mm wide, trim it with the front outline.",
        "Cut the display bay, the recess, the funnel; add the nose.",
        "Leather grain about 0.6 mm on the outside only, centre panel smooth.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.place("control_panel", "body", CX, CY, 0)
for s, x, n in (("left", 22.64, "Left key column"), ("right", 282.36, "Right key column")):
    P.part(
        f"panel_{s}_cover",
        f"{n} (top of the shell)",
        "plate",
        dict(
            w=drw(COL["w"], "M13", "from the edge rounding to the centre panel"),
            d=drw(COL["d"], "M13", "from the edge rounding to the front slope"),
            h=est(3.0, "depth shown round the keys", 1),
        ),
        look=dict(type="plate"),
        colour=SILVER,
        finish="fine leather grain, silver paint",
        same_as="control_panel",
        refs=[("M13", "openings"), ("HERO", "grain")],
        build=["Part of the upper shell: kept as a plate of its own so that openings and print are cut here."],
    )
    P.place(f"panel_{s}_cover", f"column_{s}", drw(x, "M13", "middle"), drw(COL["y"], "M13", "middle"), H - 3.0, parent="body")
P.part(
    "panel_top_cover",
    "Centre panel (top of the shell)",
    "plate",
    dict(w=drw(218.9, "M13", "F175"), d=drw(253.05, "M13", "F175"), h=est(3.0, "depth shown round the keys", 1)),
    look=dict(type="plate"),
    dims=dict(jog_hole_dia=drw(216.1, "M13", "F247")),
    colour="#c1c4ca",
    finish="smooth, satin silver",
    same_as="control_panel",
    refs=[("M13", "outline and jog hole"), ("HERO", "finish: smooth against the grained columns, thin groove round it")],
    build=["218.9 x 253.05 mm, jog hole 216.1 mm.", "Part of the upper shell."],
)
P.place("panel_top_cover", "panel_top", drw(152.5, "M13", "middle"), drw(217.44, "M13", "middle"), H - 3.0, parent="body")

# ---- chassis with its four feet ------------------------------------------------------------------------------------------------
YW, YV = 7.1, 13.4
RW = AW(
    YW,
    "depth of the socket wall: pitch of its sockets (13.28 px per mm) against the shell (13.32) and the display housing (13.50)",
    2.0,
)
lean = lambda z: 9.0 + (36.3 - z) * 14.3 / 34.1  # rear wall of the lower block
SL = 37.4 / 53.9  # slope of the sides
P.part(
    "chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=drw(302, "M13", "rim under the shell", 2),
        d=UB(354.3, "rear wall y 7.1 to the nose 361.4", 2),
        h=drw(65.3, "M13", "from 2.2 to the top of the rear wall"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#38393e",
    finish="fine grain, matt dark grey",
    maker_part="DNK5785 (SYXJ8)",
    profile=dict(
        kind="shell",
        c="photo",
        src="UBOT",
        tol=1.5,
        base="desk",
        solids=shell(
            [
                dict(
                    pts=[[1.6, 41.0], [1.6, 39.6], [55.4, 2.2], [249.6, 2.2], [303.4, 39.6], [303.4, 41.0]],
                    d=440,
                    within=dict(side=[[23.3, 2.2], [9.0, 36.3], [9.0, 41.0], [361.3, 41.0], [361.3, 27.9], [321.0, 2.2]], w=330),
                ),
                *[dict(cyl=[66.4, 40.6], at=[x, y, -1], cut=True) for x, y, s in FEET],
                *[
                    dict(box=[74, 60, 40.6], at=[(x + 33.1 - 37) if x < 150 else (x - 33.1 + 37), y - s * 30, -1], cut=True)
                    for x, y, s in FEET
                ],
                *[
                    dict(
                        pts=[
                            [152.5 + s * 119.5, 5],
                            [152.5 + s * 119.5, 28.5],
                            [152.5 + s * 151.6, 39.9],
                            [152.5 + s * 151.6, 5],
                        ],
                        d=102,
                        at=[152.5, 185, 0],
                        cut=True,
                    )
                    for s in (-1, 1)
                ],
                *[dict(box=[15, 17, 38.2], at=[152.5 + s * 143.6, 68.5, -1], cut=True) for s in (-1, 1)],
                dict(pts=[[41.5, 40.0], [42.5, 67.5], [262.5, 67.5], [263.5, 40.0]], d=6, at=[CX, YW + 3, 0]),
                dict(pts=[[64.3, 36.3], [64.3, 41], [240.8, 41], [240.8, 36.3]], d=6, at=[CX, YW + 3, 0]),
                dict(box=[25.2, 10.5, 4], at=[152.6, 357.4, 25.0], cut=True),
                dict(box=[6.4, 8, 3], at=[212.55, YW, 49.7], cut=True),
                dict(cyl=[9.4, 1.0], at=[152.7, 213.2, 1.8], cut=True),
                dict(
                    xy=[
                        [74.8, 290.1],
                        [129.6, 290.1],
                        [129.6, 284.5],
                        [150.5, 284.5],
                        [154.9, 280.6],
                        [167.7, 280.6],
                        [167.7, 305.9],
                        [154.9, 305.9],
                        [150.5, 302.0],
                        [129.6, 302.0],
                        [129.6, 296.8],
                        [74.8, 296.8],
                    ],
                    h=5.5,
                    at=[CX, CY, 0],
                    cut=True,
                ),
            ]
        ),
    ),
    detail=[
        "Flat bottom 194 mm wide from y 23 to 321; the sides rise to the rim at 35 degrees, the front at 33 degrees, the rear wall leans 23 degrees.",
        "The four feet are one piece with it, each in a round hollow of 33 mm radius.",
        "One hand hollow about 105 mm long in each side, with three grooves.",
        "Pocket for the eject pin with clips.",
        "Pocket 25 mm wide in the front edge with two screws.",
        "Rear: upright socket wall from z 36.3 to 67.5, below it the leaning wall with the vents.",
    ],
    refs=[
        ("UBOT", "whole underside"),
        ("UBOT2", "the same on a silver unit"),
        ("M13", "front and rear outlines"),
        ("RIGHT", "side slope, hollow, vents"),
        ("REAR", "rear wall"),
        ("S3", "number 21, from above"),
    ],
    build=[
        "Front outline trimmed with the end outline.",
        "Cut the hollows round the feet, the hand hollows, the pin pocket.",
        "Set the socket wall on.",
        "Cut the vent slots (own pieces here).",
    ],
    unknown=["wall thickness", "depth of the hand hollows: 8 +- 3 mm", "depth of the pin pocket"],
)
P.place("chassis", "lower", CX, CY, 0, parent="body")
for i, (dx, dy, n) in enumerate(
    ((11.2, -4.8, "rear left"), (-11.2, -4.8, "rear right"), (11.2, 5.8, "front left"), (-11.2, 5.8, "front right"))
):
    s = 1 if i < 2 else -1
    P.part(
        f"foot_{i + 1}",
        f"Foot, {n} (one piece with the chassis)",
        "foot",
        dict(dia=drw(59.3, "M13", "F20 front: upper end"), h=drw(39.0, "M13", "from 1.0 to the shell")),
        look=dict(type="foot"),
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.4,
            base="desk",
            solids=[
                dict(
                    rz=[
                        [0, 1.5],
                        [20.0, 1.5],
                        [24.0, 6.9],
                        [26.4, 7.0],
                        [26.6, 7.6],
                        [27.3, 28.4],
                        [27.7, 28.6],
                        [27.7, 29.1],
                        [29.6, 39.9],
                        [0, 39.9],
                    ]
                ),
                dict(cyl=[23.0, 0.7], at=[6.2 if dx > 0 else -6.2, 5.9 * s, 1.0]),
                dict(cyl=[9.6, 18], at=[-dx, dy, 0.5], cut=True),
            ],
        ),
        material="ABS (est)",
        colour="#1c1c20",
        finish="gloss black, the top 11 mm fine grain dark grey",
        same_as="chassis",
        detail=[
            "Pad and screw hole are not in the middle: the pad sits 6 mm toward the middle of the unit, the hole (9.6 mm) 12 mm toward the corner."
        ],
        refs=[("M13", "side outline"), ("UFOOT", "pad, hole, gloss"), ("UBOT", "places of pad and hole")],
        build=["Revolve, bore the hole.", "Part of the chassis: kept apart so that its place can be set."],
    )
    x, y, _ = FEET[i]
    P.place(
        f"foot_{i + 1}",
        f"foot_{i + 1}",
        drw(x, "M13", "middle in the front drawing"),
        UB(y, "middle of the foot (43.5 and 331.4); the solved top picture gives 40.5 and 329.5", 2),
        0,
        parent="lower",
    )
P.part(
    "foot_pad",
    "Pad under the foot (cushion)",
    "foot",
    dict(dia=drw(20.0, "M13", "F15 front"), h=drw(1.0, "M13", "F15 front")),
    look=dict(type="foot"),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="desk",
        solids=[dict(cyl=[20.0, 1.2], bevel=0.2), dict(cyl=[4.5, 3], at=[0, 0, -1], cut=True)],
    ),
    material="rubber (est)",
    colour="#2a2a2b",
    finish="matt",
    maker_part="DEC3177",
    refs=[("M13", "lowest step"), ("UFOOT", "ring with a hole"), ("S3", "number 17")],
    build=["Ring stuck under the foot."],
)
for i, (x, y, s) in enumerate(FEET):
    P.place(
        "foot_pad",
        f"foot_pad_{i + 1}",
        drw(x + (6.2 if x < 150 else -6.2), "M13", "middle of the lowest step in the front drawing"),
        UB(y + 5.9 * s, "middle of the pad", 2),
        0,
        parent=f"foot_{i + 1}",
    )
P.part(
    "screw_shell",
    "Screw of the shell",
    "screw",
    dict(dia=photo(5.8, "UFOOT", "pan head M3", 0.5), h=est(1.8, "pan head M3", 0.4)),
    look=dict(type="screw", style="cross"),
    colour="#b5b3ab",
    material="steel",
    maker_part="BPZ30P080FNI",
    refs=[("UFOOT", "heads"), ("UBOT", "places")],
)
for i, (x, y) in enumerate(((295.8, 69.6), (8.6, 69.8), (9.5, 354), (295.5, 354))):
    P.place(
        "screw_shell",
        f"screw_shell_{i + 1}",
        UB(x, "middle of the head") if i < 2 else photo(x, "UFOOT", "beside the front foot", 3),
        UB(y, "middle of the head") if i < 2 else photo(y, "UFOOT", "beside the front foot", 3),
        (40.0 if i > 1 else 37.2),
        axis=(0, 0, -1),
        rot=17 * i,
        parent="lower",
    )
P.place(
    "screw_shell",
    "screw_nose",
    UB(160.7, "middle of the head in the front pocket"),
    UB(354.4, "middle of the head"),
    28.6,
    axis=(0, 0, -1),
    parent="lower",
)
P.part(
    "boss_nose",
    "Bare boss in the front pocket",
    "other",
    dict(dia=photo(4.6, "UFOOT", "beside the screw", 0.6), h=est(1.8, "stands beside the screw", 0.8)),
    look=dict(type="block"),
    colour="#d9d5c9",
    finish="bare plastic",
    profile=dict(
        kind="shell",
        c="photo",
        src="UFOOT",
        tol=0.6,
        base="floor of the pocket",
        solids=[dict(rz=[[1.0, 0], [2.3, 0], [2.3, 1.8], [1.0, 1.8], [1.0, 0]])],
    ),
    refs=[("UFOOT", "pale ring right of the screw")],
    same_as="control_panel",
)
P.place(
    "boss_nose",
    "boss_nose",
    photo(154.5, "UBOT2", "left of the screw from below", 2),
    photo(354.4, "UBOT2", "in line with the screw", 2),
    28.6,
    axis=(0, 0, -1),
    parent="lower",
)
P.part(
    "eject_pin",
    "Disc force eject pin",
    "other",
    dict(w=UB(71.8, "x 90.6 to 162.4"), d=UB(17.6, "loop", 1), h=est(1.8, "bent wire", 0.3)),
    look=dict(type="tool"),
    material="steel wire",
    colour="#b9babc",
    refs=[("UBOT", "pin in its pocket")],
    profile=dict(
        kind="shell",
        c="photo",
        src="UBOT",
        tol=1.0,
        base="floor of its groove",
        solids=[
            dict(cyl=[1.8, 45.2], at=[-35.9, 0, 0.9], axis=[1, 0, 0], metal=True),
            dict(cyl=[1.8, 22.6], at=[9.3, 0, 0.9], axis=[0.905, -0.425, 0], metal=True),
            dict(cyl=[1.8, 3.6], at=[29.6, -9.4, 0.9], axis=[0.9, 0.43, 0], metal=True),
            dict(cyl=[1.8, 14.6], at=[32.6, -8.0, 0.9], axis=[0.03, 1, 0], metal=True),
            dict(cyl=[1.8, 3.6], at=[33.0, 6.6, 0.9], axis=[-0.9, 0.43, 0], metal=True),
            dict(cyl=[1.8, 12.6], at=[29.9, 8.1, 0.9], axis=[-0.93, -0.37, 0], metal=True),
        ],
    ),
    build=["Wire 1.8 mm bent to an open triangle."],
)
P.place("eject_pin", "eject_pin", UB(126.5, "x 90.6 to 162.4", 1), UB(293.4, "shaft", 1), 5.3, axis=(0, 0, -1), parent="lower")


def comb(id, name, n, pitch, slot, length, along, refs, rows=1, gap=0):
    """dark slots side by side, flat on a wall; the openings go through the 2.5 mm wall of the chassis"""
    q = [
        dict(
            box=[slot, length, 0.1] if along == "x" else [length, slot, 0.1],
            at=(
                [round((i - (n - 1) / 2) * pitch, 2), 0, 0]
                if along == "x"
                else [round((j - (rows - 1) / 2) * gap, 2), round((i - (n - 1) / 2) * pitch, 2), 0]
            ),
            colour="#050506",
        )
        for i in range(n)
        for j in range(rows)
    ]
    w, d = ((n - 1) * pitch + slot, length) if along == "x" else ((rows - 1) * gap + length, (n - 1) * pitch + slot)
    P.part(
        id,
        name,
        "other",
        dict(
            w=drw(round(w, 1), "M13", "first to last slot") if id == "vent_rear" else UB(round(w, 1), "first to last slot"),
            d=drw(round(d, 1), "M13", "length of a slot") if id == "vent_rear" else UB(round(d, 1), "slots"),
            h=est(0.1, "only the dark opening", 0.05),
        ),
        dims=dict(slot_w=slot, pitch=pitch, slots=n * rows, depth=est(2.5, "wall of the chassis", 0.7)),
        look=dict(type="vent"),
        colour="#050506",
        finish="open slots",
        profile=dict(
            kind="shell",
            c="drw" if id == "vent_rear" else "photo",
            src="M13" if id == "vent_rear" else "UBOT",
            tol=0.3 if id == "vent_rear" else 1.0,
            base="wall",
            solids=q,
        ),
        refs=refs,
        same_as="chassis",
        build=["Cut these slots through the chassis wall."],
    )


comb("vent_rear", "Rear vent, group of five slots", 5, 4.0, 0.95, 16.4, "x", [("M13", "slots"), ("REAR", "six groups")])
for i in range(6):
    P.place(
        "vent_rear",
        f"vent_rear_{i + 1}",
        drw(80.5 + 24 * i, "M13", "middle of the group"),
        round(lean(25) - 0.1, 2),
        drw(25.0, "M13", "slots from 16.8 to 33.2"),
        axis=(0, -0.922, -0.387),
        parent="lower",
    )
comb("vent_bottom", "Bottom vent, 30 slots across", 30, 4.01, 0.95, 15.9, "x", [("UBOT", "slots"), ("UBOT2", "the same")])
P.place(
    "vent_bottom", "vent_bottom", UB(134.2, "x 76.0 to 192.4"), UB(55.3, "y 47.4 to 63.3"), 2.15, axis=(0, 0, -1), parent="lower"
)
comb("vent_bottom2", "Bottom vent, 20 slots down", 20, 4.05, 0.95, 15.8, "y", [("UBOT", "slots"), ("UBOT2", "the same")])
P.place(
    "vent_bottom2",
    "vent_bottom2",
    UB(74.1, "x 66.2 to 82.0"),
    UB(112.0, "y 73.5 to 150.5"),
    2.15,
    axis=(0, 0, -1),
    parent="lower",
)
fl = lambda x: 28.5 + (abs(x - 152.5) - 119.5) * 11.4 / 32.1  # floor of the hand hollow
for s, n in ((-1, "left"), (1, "right")):
    X = lambda q: 152.5 + s * q
    strip = lambda a, b, z, t=0.12: [[X(a), z(X(a))], [X(b), z(X(b))], [X(b), z(X(b)) - t], [X(a), z(X(a)) - t]]
    slope = lambda x: 2.2 + (abs(x - 152.5) - 97.1) * SL
    P.part(
        f"vent_side_{n}",
        f"Side vent, {n}: two rows of eleven slots",
        "other",
        dict(w=UB(34.6, "x 262.4 to 297"), d=UB(41.3, "y 85.3 to 126.5"), h=est(23.8, "rise of the slope over the slots", 2)),
        dims=dict(slot_w=0.95, pitch=4.03, slots=22, depth=est(2.5, "wall of the chassis", 0.7)),
        look=dict(type="vent"),
        colour="#050506",
        finish="open slots",
        same_as="chassis",
        refs=[("RIGHT", "two rows"), ("UBOT", "both sides")],
        profile=dict(
            kind="shell",
            c="photo",
            src="UBOT",
            tol=1.0,
            base="desk",
            solids=shell(
                [
                    dict(pts=strip(a, b, slope), d=0.95, at=[X(127.2), 105.9 + 4.03 * (i - 5), 0])
                    for i in range(11)
                    for a, b in ((109.9, 124.6), (129.0, 144.5))
                ],
                X(127.2),
                105.9,
            ),
        ),
        build=["Cut these slots through the sloped side of the chassis."],
    )
    P.place(
        f"vent_side_{n}", f"vent_side_{n}", UB(X(127.2), "middle of the slots"), UB(105.9, "y 85.3 to 126.5"), 0, parent="lower"
    )
    P.part(
        f"grip_{n}",
        f"Grooves of the hand hollow, {n}",
        "other",
        dict(w=UB(12.2, "three grooves"), d=UB(82, "y 142.7 to 225"), h=est(4.4, "rise of the floor over the grooves", 1)),
        dims=dict(depth=est(1.5, "groove", 0.7)),
        look=dict(type="groove"),
        colour="#1b1b1e",
        finish="as the chassis",
        same_as="chassis",
        refs=[("UBOT", "three long grooves"), ("UBOT2", "the same")],
        profile=dict(
            kind="shell",
            c="photo",
            src="UBOT",
            tol=1.0,
            base="desk",
            solids=shell(
                [dict(pts=strip(k - 1, k + 1, fl), d=82, at=[X(135.5), 184, 0]) for k in (130.4, 135.5, 140.6)], X(135.5), 184
            ),
        ),
        build=["Round grooves 2 mm wide."],
    )
    P.place(f"grip_{n}", f"grip_{n}", UB(X(135.5), "middle groove", 2), UB(184, "middle", 2), 0, parent="lower")

# ---- display housing ---------------------------------------------------------------------------------------------------------
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(
        w=drw(219.0, "M13", "x 43.0 to 262.0"),
        d=drw(90.9, "M13", "y 0 to the centre panel"),
        h=drw(23.0, "M13", "from 67.5 to 90.5"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=SILVER,
    finish="satin silver",
    same_as="control_panel",
    maker_part="part of DNK5786",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.5,
        base="desk",
        solids=shell(
            [
                dict(
                    side=[
                        [0, 70.5],
                        [3.9, 89.5],
                        [4.4, 90.0],
                        [88.0, 90.0],
                        [90.8, 87.4],
                        [90.8, 62],
                        [12, 67.5],
                        [2, 67.5],
                        [0.6, 68.6],
                    ],
                    w=300,
                    within=dict(pts=[[44.6, 60], [43.1, 87.4], [45.3, 90.5], [259.7, 90.5], [261.9, 87.4], [260.4, 60]], d=900),
                ),
                dict(box=[111, 44.4, 4], at=[152.5, 55.77, 88.5], cut=True),
            ]
        ),
    ),
    detail=[
        "Level slab that stands 3 mm above the deck; the rear wall overhangs the shell by 6 mm and leans about 11 degrees.",
        "Bevel of 3 x 3 mm down to the deck at the player.",
        "One piece with the upper shell.",
    ],
    refs=[
        ("M13", "plan, front and rear outlines"),
        ("RIGHT", "level face, lean of the rear wall"),
        ("HERO", "bevel"),
        ("REAR", "rear wall"),
    ],
    build=["Pull the end outline 219 mm wide, bevel all edges."],
)
P.place("display_housing", "display_housing", CX, CY, 0, parent="body")
P.part(
    "display_sheet",
    "Display window (sheet of the display housing)",
    "panel",
    dict(w=drw(212.5, "M13", "F454"), d=drw(81.3, "M13", "F454"), h=est(0.5, "printed clear sheet", 0.3)),
    look=dict(type="panel"),
    dims=dict(window_w=drw(110.0, "M13", "F429"), window_d=drw(43.4, "M13", "F429")),
    material="clear acrylic printed from behind (est)",
    colour="#171416",
    finish="gloss black, window dark red-brown",
    maker_part="DNK5793",
    refs=[("M13", "outline, window"), ("S5", "number 37: the sheet on its own"), ("HERO", "gloss")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base=".5 below the face",
        solids=[dict(box=[212.5, 81.3, 0.5], r=0.8), dict(box=[110.0, 43.4, 4], at=[0, round(55.77 - 46.15, 2), -1], cut=True)],
    ),
    build=["One sheet; the display window is a clear field of it, kept as its own piece here."],
)
P.place(
    "display_sheet",
    "display_sheet",
    None,
    None,
    -0.5,
    on="screen",
    uv=(round(152.35 - 44.9, 2), round(46.15 - SY0, 2)),
    parent="display_housing",
)
P.part(
    "display",
    "Display behind its window",
    "display",
    dict(w=drw(110.0, "M13", "F429"), d=drw(43.4, "M13", "F429"), h=est(0.4, "thin model of the window", 0.2)),
    dims=dict(lit_w=photo(80, "HERO", "lit field", 3), lit_d=photo(37, "HERO", "lit field", 3), corner_r=2.2),
    look=dict(type="display", style="vfd"),
    material="clear sheet over a fluorescent display",
    colour="#120b0d",
    finish="gloss, black-red when off, white, red and green signs when on",
    maker_part="on DWX3152",
    refs=[("M13", "window"), ("CDIS", "lit"), ("UDISP", "off")],
)
P.place(
    "display",
    "display",
    None,
    None,
    -0.45,
    on="screen",
    uv=(round(152.5 - 44.9, 2), round(55.77 - SY0, 2)),
    parent="display_housing",
)


def bar_key(id, name, x, y, w0, w1, num, refs, colour, ct):
    a, b = S(x, y, w0), S(x, y, w1)
    w, d, w2, d2 = float(a.w), float(a.h), float(b.w), float(b.h)
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=a.h, h=drw(1.5, "M13", "key top 92.0", 0.2)),
        look=dict(type="button", style="framed"),
        light=dict(colour=colour, where="clear frame and the word"),
        colour=colour,
        finish=f"clear key with a black field, frame and word lit {ct}",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.3,
            base="sheet",
            solids=[
                dict(inset=[[0, 0], [0, 1.0], [round((w - w2) / 2, 2), 1.5]], w=w, d=d, r=1.5, colour=colour, glow=0.8),
                dict(box=[round(w2 - 0.5, 2), round(d2 - 0.5, 2), 0.06], at=[0, 0, 1.5], r=0.7, colour="#15160f"),
            ],
        ),
        refs=refs,
        build=["Clear block with a bevel of 0.9 mm, black field printed on top."],
    )


bar_key(
    "key_mode",
    "Browse mode key",
    108.39,
    19.4,
    21.73,
    19.98,
    "DAC2614 or DAC2615",
    [("M13", "plan and height"), ("CKEY", "lit"), ("UDISP", "off")],
    "#b9e61c",
    "yellow-green",
)
bar_key(
    "key_device",
    "Device select key",
    69.48,
    40.41,
    20.76,
    19.02,
    "DAC2614 or DAC2615",
    [("M13", "plan"), ("HERO", "lit")],
    "#b9e61c",
    "yellow-green",
)
bar_key(
    "key_pc",
    "Device select key PC",
    69.48,
    24.9,
    20.76,
    19.02,
    "DAC2614 or DAC2615",
    [("M13", "plan"), ("HERO", "lit orange")],
    "#ffb347",
    "orange",
)
for x, t in ((108.39, "BROWSE"), (137.8, "TAG LIST"), (167.2, "INFO"), (196.61, "MENU")):
    P.put(
        "key_mode",
        f"display.{t.lower().replace(' ', '_')}",
        S(x, 19.4, 21.73),
        "display",
        f"{t} page" + (" / utility" if t == "MENU" else ""),
        on="screen",
        label=t,
    )
for y, t in ((24.9, "PC"), (40.41, "USB"), (55.91, "DISC")):
    P.put(
        "key_pc" if t == "PC" else "key_device",
        f"source.{t.lower()}",
        S(69.48, y, 20.76),
        "source",
        f"{t} source",
        on="screen",
        label=t,
    )
f = S(227.51, 24.9, 13.7)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(w=f.w, d=f.h, h=drw(1.6, "M13", "crown 92.0", 0.2)),
    dims=dict(corner_r=4.0, ring_w=17.63, ring_d=12.0),
    look=dict(type="button", style="oval"),
    colour="#1a1a1c",
    finish="gloss black, domed",
    maker_part="DAC2613",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="sheet",
        solids=[
            dict(inset=[[0, 0], [0, 0.08]], w=17.6, d=12.0, r=5.95, colour="#dcdcdc"),
            dict(inset=[[0, 0], [0, 0.14]], w=16.7, d=11.1, r=5.5, colour="#111112"),
            dict(inset=[[0, 0], [0, 0.8], [0.4, 1.2], [1.2, 1.5]], w=13.7, d=8.0, r=3.95),
            dict(box=[5.5, 1.0, 0.1], at=[0, 0, 1.5], r=0.45, colour="#3a3a3c"),
        ],
    ),
    refs=[("M13", "plan and height"), ("HERO", "pale ring, raised bar")],
    build=["Oval cap with a short raised bar; the ring is print."],
)
P.put("key_back", "display.back", S(227.51, 24.9, 17.63), "display", "BACK", on="screen", label="BACK")


def dome(id, name, x, y, hole, dia, h, num, refs, on=None, lens=None, colour="#19191b", ht=None):
    a, b = S(x, y, hole), S(x, y, dia)
    r = float(b.w) / 2
    z0 = 0 if on else -2
    P.part(
        id,
        name,
        "button",
        dict(dia=b.w, h=ht or hp(h, "crown of the key", 0.5)),
        dims={} if on else dict(opening_dia=a.w),
        look=dict(type="button", style="round", **({"light": lens[1]} if lens else {})),
        colour=colour,
        finish="gloss black, domed",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.3,
            base="sheet" if on else "panel",
            solids=[
                *([dict(cyl=[float(a.w) - 0.1, 0.12], colour="#060607")] if on else []),
                dict(rz=[[0, z0], [r, z0], [r, h - 0.75], [r - 0.35, h - 0.45], [r - 1.0, h - 0.2], [r * 0.5, h - 0.04], [0, h]]),
                *(
                    []
                    if on or float(a.w) - float(b.w) < 0.9
                    else [
                        dict(
                            rz=[
                                [r + 0.2, -2.2],
                                [float(a.w) / 2, -2.2],
                                [float(a.w) / 2, -0.05],
                                [r + 0.2, -1.6],
                                [r + 0.2, -2.2],
                            ],
                            colour=SILVER,
                        )
                    ]
                ),
            ]
            + ([dict(cyl=[lens[0], 0.12], at=[0, 0, h - 0.1], colour=lens[1], glow=1.0)] if lens else []),
        ),
        refs=refs,
        build=["Revolve with a flat dome."] + (["Clear lens in the middle."] if lens else []),
    )
    return a


P.put(
    "key_tag",
    "display.tag_track",
    dome(
        "key_tag",
        "TAG TRACK / REMOVE key",
        247.51,
        24.9,
        9.36,
        8.8,
        1.5,
        "DAC2613",
        [("M13", "plan and height"), ("HERO", "dome")],
        on="screen",
        ht=drw(1.5, "M13", "crown 92.0", 0.2),
    ),
    "display",
    "TAG TRACK / REMOVE",
    on="screen",
    label="TAG TRACK",
)
P.put(
    "key_time",
    "display.time_mode",
    dome(
        "key_time",
        "TIME MODE / AUTO CUE key",
        69.48,
        73.91,
        8.8,
        8.1,
        1.4,
        "DAC2613",
        [("M13", "plan"), ("HERO", "dome")],
        on="screen",
    ),
    "display",
    "TIME MODE / AUTO CUE",
    on="screen",
    label="TIME",
)
BX, BY = 234.51, 55.91
P.part(
    "browse_ring",
    "Dished ring round the browse dial (encoder ring)",
    "ring",
    dict(dia=S(BX, BY, 36.01).w, h=hp(0.9, "rim over the sheet", 0.3)),
    look=dict(type="ring"),
    colour="#2a2a2d",
    finish="satin black, bright rim",
    maker_part="DNK5489",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="sheet",
        solids=[
            dict(
                rz=[[10.95, 0.02], [18.0, 0.02], [18.0, 0.5], [17.6, 0.9], [16.9, 0.9], [12.0, 0.3], [10.95, 0.2], [10.95, 0.02]]
            )
        ],
    ),
    refs=[("M13", "circles 36.0, 24.0 and 21.8"), ("HERO", "dish"), ("S5", "number 35")],
)
P.place("browse_ring", "browse_ring", S(BX, BY, 36.01).x, S(BX, BY, 36.01).y, 0, on="screen", parent="display_sheet")
P.part(
    "browse_dial",
    "Browse dial (rotary selector)",
    "encoder",
    dict(dia=S(BX, BY, 18.76).w, h=drw(10.8, "M13", "top at 101.3", 0.2), top_dia=S(BX, BY, 15.03).w),
    look=dict(type="encoder", style="push", cap_color="#3a3a3d", body_color="#17171a"),
    colour="#17171a",
    finish="gloss black with shallow scallops, spun dark cap",
    maker_part="DAA1194",
    motion=dict(kind="rotate+press", axis="z", detents=est(24, "usual encoder", 12)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="sheet",
        solids=[
            dict(cyl=[21.5, 0.1], colour="#050506"),
            dict(rz=[[0, 0], [9.38, 0], [9.0, 10.0], [7.7, 10.8], [0, 10.7]]),
            *[
                dict(
                    cyl=[3.6, 12],
                    at=[round(10.4 * math.sin(math.radians(a)), 2), round(-10.4 * math.cos(math.radians(a)), 2), 1.4],
                    cut=True,
                )
                for a in range(15, 360, 30)
            ],
            dict(rz=[[0, 10.65], [7.4, 10.65], [7.4, 10.8], [0, 10.7]], colour="#3a3a3d", metal=True),
        ],
    ),
    refs=[("M13", "circles, twelve scallops, side outline"), ("RIGHT", "side"), ("HERO", "spun cap")],
)
P.put("browse_dial", "display.browse_dial", S(BX, BY, 18.76), "display", "Rotary selector (turn, push = enter)", on="screen")

# ---- jog ------------------------------------------------------------------------------------------------------------------------
JX, JY = 152.5, 220.94
cone = lambda r: (102.2 - r) * 15.0 / 15.2  # height above the panel of the ring's 45 degree flank
P.part(
    "jog_ring",
    "Jog dial ring with finger dimples",
    "jog",
    dict(dia=drw(204.3, "M13", "F42 front: flank carried down to the panel"), h=drw(15.0, "M13", "panel to rim at 102.5")),
    dims=dict(
        dimples=24, dimple_dia=drw(17.9, "M13", "F252: long axis of the dimple"), top_dia=drw(174.1, "M13", "F42 front, top")
    ),
    look=dict(type="jog_ring", dot_color="#4a4a4e"),
    material="ABS (est)",
    colour="#46464a",
    finish="satin, dark grey",
    maker_part="DNK5357 (jog dial A), DNK4068 (jog B)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[
            dict(rz=[[86.4, 0], [102.2, 0], [102.2, 0.6], [87.6, 14.6], [87.0, 15.0], [86.4, 15.0], [86.4, 0]]),
            *[
                dict(
                    ball=55.4,
                    at=[
                        round((94.9 + 25.9 * math.sin(math.radians(44.6))) * math.sin(math.radians(a)), 2),
                        round(-(94.9 + 25.9 * math.sin(math.radians(44.6))) * math.cos(math.radians(a)), 2),
                        round(cone(94.9) + 25.9 * math.cos(math.radians(44.6)) - 27.7, 2),
                    ],
                    cut=True,
                )
                for a in range(0, 360, 15)
            ],
        ],
        dots=[
            dict(r=r, count=24, dia=3.5, top_dia=2.5, z=round(cone(r), 2), lean_deg=44.6, rise=0.7, first_deg=a)
            for r, a in ((88.9, 5.6), (94.4, 7.45), (99.9, 9.2))
        ],
    ),
    detail=["24 round dimples, 1.5 mm deep (est), one every 15 degrees.", "Three small round knobs between each two dimples."],
    refs=[("M13", "dimples, dots, side outline"), ("HERO", "dimples"), ("UJOG", "close up")],
    build=["Revolve the flank.", "Cut 24 balls.", "Set 72 domes."],
    unknown=["depth of the dimples: 1.5 +- 0.5 mm"],
)
P.part(
    "jog_plate",
    "Jog plate",
    "platter",
    dict(dia=drw(170.7, "M13", "F47 rear"), h=drw(18.0, "M13", "panel to plate top at 105.5")),
    dims=dict(window_dia=S(JX, JY, 80.49).w),
    look=dict(type="jog", cap_color="#777a80"),
    material="aluminium (est)",
    colour="#777a80",
    finish="satin, bluish grey, black bevelled rim",
    maker_part="DAH2839",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.2,
        base="panel",
        solids=[
            dict(rz=[[40.3, 10], [82.9, 10], [82.9, 18.0], [40.3, 18.0], [40.3, 10]], colour="#777a80", metal=True),
            dict(
                rz=[[82.9, 10], [86.0, 10], [86.0, 15.2], [85.3, 16.6], [83.6, 18.0], [82.9, 18.0], [82.9, 10]], colour="#1c1c1e"
            ),
        ],
    ),
    motion=dict(kind="rotate+press", axis="z", range_deg=360),
    refs=[("M13", "circles, side outline"), ("TOP", "colour"), ("HERO", "black rim")],
    build=["Disc with a black bevelled rim."],
)
P.part(
    "jog_display",
    "Jog display window",
    "display",
    dict(dia=S(JX, JY, 80.49).w, h=est(1.0, "clear cover", 0.4)),
    look=dict(type="display", style="round"),
    material="clear plate over a round display",
    colour="#0b090b",
    finish="gloss black",
    maker_part="DAH2609",
    refs=[("M13", "circle 80.5"), ("HERO", "glowing segments"), ("UTOP", "off")],
)
P.part(
    "jog_well",
    "Bezel round the jog",
    "bezel",
    dict(dia=drw(216.0, "M13", "F247"), h=est(4.25, "step down to the ring", 1)),
    look=dict(type="bezel"),
    colour="#a5a8ae",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="revolve",
        rz=[[102.8, 0], [107.95, 0], [107.95, 4.0], [107.5, 4.2], [104.9, 2.6], [102.9, 1.2], [102.8, 0]],
        base="4.2 below the panel",
        c="drw",
        src="M13",
        tol=0.5,
    ),
    refs=[("M13", "circles 205.9, 209.9 and 216.0"), ("HERO", "silver slope down to the ring")],
    unknown=["depth of the step"],
)
c_ = lambda: (drw(JX, "M13", "F245"), drw(JY, "M13", "F245"))
P.place("jog_well", "jog_well", *c_(), H - 4.25, parent="body")
P.put("jog_ring", "deck.jog_ring", c_(), "deck", "Jog dial, ring")
P.put("jog_plate", "deck.jog", c_(), "deck", "Jog dial, touch plate")
P.place("jog_display", "jog_display", *c_(), H + 16.9, parent="deck.jog")


# ---- keys -----------------------------------------------------------------------------------------------------------------------
def big_key(id, name, y, light):
    f = S(22.98, y, 29.67)
    P.part(
        id,
        name,
        "button",
        dict(dia=f.w, h=drw(1.1, "M13", "F89 front: cap top 88.6", 0.2)),
        dims=dict(opening_dia=36.0, top_dia=S(22.98, y, 28.55).w),
        look=dict(type="button", style="transport", light=light),
        light=dict(colour=light, where="word or sign in the cap"),
        material="metal look on ABS",
        colour="#b4b6ba",
        finish="spun silver, lit sign",
        maker_part="DAC2286",
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.3,
            base="panel",
            solids=[
                dict(
                    rz=[[0, -2.5], [14.83, -2.5], [14.83, 0.3], [14.0, 1.0], [13.8, 1.1], [0, 1.0]], colour="#b4b6ba", metal=True
                ),
                dict(rz=[[15.3, -2.6], [17.95, -2.6], [17.95, -0.05], [15.3, -1.7], [15.3, -2.6]], colour=SILVER),
            ],
        ),
        detail=["Silver groove round the cap: 36.0 mm at the panel, 30.7 mm at the cap."],
        refs=[("M13", "circles and side outline"), ("HERO", "groove, spun face")],
        build=["Revolve cap and groove.", "Turned lines from the middle."],
    )


big_key("key_play", "PLAY / PAUSE key", 324.92, "#d6f03c")
big_key("key_cue", "CUE key", 280.92, "#ffb52e")
P.put("key_play", "deck.play", S(22.98, 324.92, 29.67), "transport", "Play / pause", label="PLAY / PAUSE")
P.put("key_cue", "deck.cue", S(22.98, 280.92, 29.67), "transport", "Cue", label="CUE")
WL = S(22.98, 216.44, 33.01)
P.part(
    "pair_well",
    "Recess round a pair of search keys",
    "bezel",
    dict(w=WL.w, d=WL.h, h=est(1.2, "shallow groove", 0.4)),
    dims=dict(opening_w=WL.w, opening_d=WL.h, opening_corner_r=7.7),
    look=dict(type="bezel"),
    colour="#a9acb2",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="1.3 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 1.0], [0.3, 1.2]], w=32.9, d=15.25, r=7.6),
            dict(inset=[[0, 0.5], [0, 2]], w=31.4, d=13.8, r=6.9, cut=True),
            dict(cyl=[13.4, 6], at=[-8.82, 0, -2], cut=True),
            dict(cyl=[13.4, 6], at=[8.82, 0, -2], cut=True),
        ],
    ),
    refs=[("M13", "outline"), ("HERO", "groove")],
)
f = S(14.16, 216.44, 12.36)
P.part(
    "key_search",
    "Search key",
    "button",
    dict(dia=f.w, h=hp(1.7, "key top 89.2", 0.3)),
    dims=dict(opening_dia=13.42, top_dia=S(14.16, 216.44, 10.74).w),
    look=dict(type="button", style="round"),
    colour="#b4b6ba",
    finish="spun silver",
    material="metal look on ABS",
    maker_part="DAC2627",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[dict(rz=[[0, -2], [6.18, -2], [6.18, 0.8], [5.37, 1.6], [5.1, 1.7], [0, 1.65]], metal=True)],
    ),
    refs=[("M13", "circles"), ("HERO", "height, spun face")],
)
for y, n, i in ((216.44, "Track search", "track"), (241.94, "Search", "search")):
    P.place("pair_well", f"pair_well_{i}", S(22.97, y, 33.0).x, S(22.97, y, 33.0).y, H - 1.3, parent="body")
    for x, s, t in ((14.15, "back", "back"), (31.78, "fwd", "forward")):
        P.put("key_search", f"transport.{i}_{s}", S(x, y, 13.4), "transport", f"{n} {t}", label="SEARCH")
f = S(22.98, 66.41, 12.0)
P.part(
    "key_beat",
    "AUTO BEAT LOOP key",
    "button",
    dict(dia=hp(11.8, "cap fills the drawn opening of 12.0", 0.3), h=hp(0.8, "crown 88.3", 0.4)),
    dims=dict(opening_dia=f.w, cap_dia=S(22.98, 66.41, 11.04).w),
    look=dict(type="button", style="round"),
    light=dict(colour="#ff9a2a", where="figure"),
    colour="#1a1a1c",
    finish="satin black, figure lit orange",
    maker_part="DAC2543",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M13", "circles"), ("CLOOP", "lit figures"), ("HERO", "height")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[dict(rz=[[0, -2], [5.9, -2], [5.9, 0], [5.5, 0.5], [4.9, 0.75], [0, 0.8]])],
    ),
)
for y, t in ((66.41, "1"), (86.42, "2"), (106.42, "4"), (126.42, "8")):
    P.put("key_beat", f"auto_loop.beat_{t}", S(22.98, y, 12.0), "auto_loop", f"Auto beat loop {t}", label=t)
f, g = S(22.97, 152.5, 14.97), S(22.98, 152.49, 14.0)
P.part(
    "key_select",
    "BEAT SELECT key",
    "button",
    dict(w=f.w, d=f.h, h=hp(0.8, "key top 88.3", 0.4)),
    dims=dict(opening_w=15.1, opening_d=8.8, opening_corner_r=0.9, top_w=g.w, top_d=g.h),
    look=dict(type="button", style="block"),
    colour="#1a1a1c",
    finish="satin black",
    maker_part="DAC2546",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[dict(inset=[[0, -2], [0, 0.3], [0.5, 0.8]], w=14.9, d=8.6, r=0.85)],
    ),
    refs=[("M13", "plan"), ("HERO", "height"), ("CLOOP", "close up")],
)
P.put("key_select", "auto_loop.select", f, "auto_loop", "Beat select", label="BEAT")
f = S(58.38, 106.92, 15.0)
P.part(
    "key_loop",
    "Loop IN / OUT key",
    "button",
    dict(dia=hp(14.8, "cap fills the drawn opening of 15.0", 0.3), h=hp(1.0, "key top 88.4", 0.3)),
    dims=dict(opening_dia=f.w, top_dia=S(58.38, 106.92, 12.67).w),
    look=dict(type="button", style="round"),
    light=dict(colour="#ffd27a", where="whole cap"),
    colour="#f3cf80",
    finish="clear cap, frosted, lit amber",
    maker_part="DAC2066",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M13", "circles"), ("CLOOP", "lit"), ("UTOP", "off")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[dict(rz=[[0, -2], [7.4, -2], [7.4, 0.1], [6.9, 0.6], [6.35, 0.95], [0, 1.0]], glow=0.5)],
    ),
)
f = S(111.89, 106.92, 9.57)
P.part(
    "key_reloop",
    "RELOOP / EXIT key",
    "button",
    dict(dia=f.w, h=hp(1.0, "key top", 0.5)),
    dims=dict(opening_dia=S(111.86, 106.92, 13.06).w),
    look=dict(type="button", style="round", light="#ffc040"),
    light=dict(colour="#ffc040", where="lens"),
    colour="#1a1a1c",
    finish="gloss black, amber lens",
    maker_part="DAC2291",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M13", "circles"), ("HERO", "silver cone, lens")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[
            dict(rz=[[0, -2], [4.78, -2], [4.78, 0.5], [4.2, 0.95], [0, 1.0]]),
            dict(cyl=[3.58, 0.1], at=[0, 0, 0.98], colour="#ffc040", glow=1.0),
            dict(rz=[[5.2, -2.6], [6.5, -2.6], [6.5, -0.05], [5.5, -1.3], [5.2, -1.3], [5.2, -2.6]], colour=SILVER),
        ],
    ),
)
P.put("key_loop", "loop.in", S(58.38, 106.92, 15.0), "loop", "Loop in / cue / in adjust", label="IN / CUE")
P.put("key_loop", "loop.out", S(80.39, 106.92, 15.0), "loop", "Loop out / out adjust", label="OUT")
P.put("key_reloop", "loop.reloop", S(111.86, 106.92, 13.06), "loop", "Reloop / exit", label="RELOOP/EXIT")
dome("key_call", "CALL key", 189.01, 107.05, 8.73, 7.74, 1.1, "DAC2497", [("M13", "circles"), ("HERO", "dome with an arrow")])
for x, i, n in ((189.01, "call_back", "Cue / loop call back"), (209.01, "call_fwd", "Cue / loop call forward")):
    P.put("key_call", f"cue_loop.{i}", S(x, 107.05, 8.73), "cue_loop", n, label="CALL")
f = S(249.15, 106.92, 7.75)
P.part(
    "key_memory",
    "MEMORY key",
    "button",
    dict(dia=hp(7.7, "cap fills the drawn opening", 0.3), h=hp(0.7, "crown 88.2", 0.3)),
    dims=dict(opening_dia=8.0),
    look=dict(type="button", style="round"),
    colour="#19191b",
    finish="gloss black, domed",
    maker_part="DAC2545",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M13", "circles"), ("HERO", "dome")],
    profile=dict(
        kind="revolve",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        rz=[[0, -2], [3.85, -2], [3.85, 0.05], [3.4, 0.4], [2.0, 0.65], [0, 0.7], [0, -2]],
    ),
)
P.put("key_memory", "cue_loop.memory", f, "cue_loop", "Cue / loop memory", label="MEMORY")
P.put(
    "key_delete",
    "cue_loop.delete",
    dome("key_delete", "DELETE key", 229.02, 106.92, 9.0, 6.09, 0.2, "DAC2545", [("M13", "circles"), ("HERO", "silver cone")]),
    "cue_loop",
    "Cue / loop delete",
    label="DELETE",
)
P.put(
    "key_range",
    "tempo.range",
    dome("key_range", "TEMPO range key", 283.02, 180.43, 10.0, 8.0, 0.9, "DAC2549", [("M13", "circles"), ("HERO", "dome")]),
    "tempo",
    "TEMPO range",
    label="TEMPO",
)
P.put(
    "key_mt",
    "tempo.master_tempo",
    dome(
        "key_mt",
        "MASTER TEMPO key with a red lens",
        283.02,
        200.44,
        10.0,
        8.21,
        1.6,
        "DAC2549",
        [("M13", "circles"), ("HERO", "red lens")],
        lens=(3.4, "#ff4a3a"),
    ),
    "tempo",
    "MASTER TEMPO",
    label="MASTER",
)
P.put(
    "key_usb_stop",
    "media.usb_stop",
    dome("key_usb_stop", "USB STOP key", 22.97, 42.21, 11.0, 8.1, 0.1, "DAC2550", [("M13", "circles"), ("HERO", "silver cone")]),
    "media",
    "USB STOP",
    label="STOP",
)
EG = S(282.97, 48.38, 23.06)
P.part(
    "eject_guard",
    "Guard ring of the eject key",
    "ring",
    dict(dia=EG.w, h=drw(2.1, "M13", "F87 rear: crown at 89.6", 0.2)),
    dims=dict(opening_dia=22.9),
    look=dict(type="ring"),
    colour="#c6c8cd",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="revolve",
        rz=[[8.05, -2.5], [11.5, -2.5], [11.5, 0.05], [10.1, 2.1], [9.6, 2.1], [8.05, 0.4], [8.05, -2.5]],
        base="panel",
        c="drw",
        src="M13",
        tol=0.4,
    ),
    refs=[("M13", "circles 23.1 and 16.1, side outline"), ("HERO", "cone")],
)
P.place("eject_guard", "eject_guard", EG.x, EG.y, H, parent="body")
f = S(282.93, 48.38, 14.54)
P.part(
    "key_eject",
    "DISC EJECT key",
    "button",
    dict(dia=f.w, h=hp(0.2, "key face below the guard", 0.6)),
    dims=dict(opening_dia=S(282.97, 48.38, 16.11).w),
    look=dict(type="button", style="round"),
    light=dict(colour="#d9f04a", where="ring round the key and the sign"),
    colour="#4a4b50",
    finish="satin dark grey",
    maker_part="DAC2548",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("M13", "circles"), ("HERO", "sunk key"), ("UDISP", "off")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="panel",
        solids=[
            dict(rz=[[0, -2], [7.27, -2], [7.27, -0.2], [6.9, 0.2], [0, 0.2]]),
            dict(rz=[[7.35, -2.2], [8.0, -2.2], [8.0, -0.4], [7.35, -0.4], [7.35, -2.2]], colour="#c9dc5a", glow=0.4),
        ],
    ),
)
P.put("key_eject", "media.eject", S(282.97, 48.38, 16.11), "media", "DISC EJECT", label="DISC EJECT")


# keys in a silver well: DIRECTION REV and JOG MODE VINYL
def lit_key(id, name, x, y, h, num, t, c, face, light):
    B, K = S(x, y, 22.0), S(x, y, 14.97)
    P.part(
        f"{id}_well",
        f"Well of the {t} key",
        "bezel",
        dict(w=B.w, d=B.h, h=est(2.6, "depth shown round the key", 1)),
        dims=dict(opening_w=B.w, opening_d=B.h, opening_corner_r=2.7),
        look=dict(type="bezel"),
        colour="#a9acb2",
        finish="satin silver",
        same_as="control_panel",
        refs=[("M13", "outline"), ("HERO", "silver well")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.3,
            base="2.6 below the panel",
            solids=[
                dict(inset=[[0, 0], [0, 2.4], [0.2, 2.55]], w=21.9, d=13.9, r=2.65),
                dict(inset=[[1.9, 0.6], [1.9, 0.7], [0, 2.7]], w=21.4, d=13.4, r=2.5, cut=True),
            ],
        ),
    )
    P.place(f"{id}_well", f"{id}_well", B.x, B.y, H - 2.6, parent="body")
    P.part(
        id,
        name,
        "button",
        dict(w=hp(16.6, "foot of the key", 0.6), d=hp(10.6, "foot of the key", 0.6), h=hp(h, "key top against the panel", 0.4)),
        dims=dict(top_w=K.w, top_d=K.h),
        look=dict(type="button", style="lit"),
        light=dict(colour=light, where="key" if x < 100 else "word"),
        colour=c,
        finish="clear, frosted" if x < 100 else "satin black, word lit blue",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        refs=[("M13", "plan"), ("HERO", "height and slope of the sides"), ("TOP", "lit")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.5,
            base="panel",
            solids=[
                dict(inset=[[0, -1.95], [0, round(h - 0.8, 2)], [0.8, h]], w=16.6, d=10.6, r=1.0, colour=c),
                dict(box=[14.6, 8.6, 0.05], at=[0, 0, h], r=0.8, colour=face, **({"glow": 0.4} if x < 100 else {})),
            ],
        ),
        build=["Block with bevelled sides."],
    )
    P.put(
        id,
        "transport.direction" if x < 100 else "jog_mode.vinyl",
        K,
        "transport" if x < 100 else "jog_mode",
        name,
        label="REV" if x < 100 else "VINYL",
    )


lit_key("key_rev", "DIRECTION REV key", 22.97, 180.43, 0.4, "DAC2364", "DIRECTION", "#e8674c", "#ff8a6a", "#ff5a3a")
lit_key("key_vinyl", "JOG MODE VINYL key", 283.02, 138.92, 0.1, "DAC2542", "JOG MODE", "#17171a", "#17171a", "#2f7dff")

KX, KY = 283.02, 106.95
flute = [
    [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
    for i in range(20)
    for a, r in ((18 * i - 5, 6.75), (18 * i - 2.6, 6.3), (18 * i + 2.6, 6.3), (18 * i + 5, 6.75))
]
P.part(
    "knob_vinyl",
    "VINYL SPEED ADJUST knob",
    "knob",
    dict(dia=S(KX, KY, 14.03).w, h=drw(15.3, "M13", "F83 rear: crown 102.9"), top_dia=S(KX, KY, 11.03).w),
    dims=dict(pointer_w=drw(1.08, "M13", "F209"), flutes=photo(20, "TOP", "counted on the near half and doubled", 2)),
    look=dict(type="knob", style="pointer", cap_color="#1d1d20", body_color="#1d1d20"),
    material="ABS (est)",
    colour="#1d1d20",
    finish="satin black, white pointer over the edge",
    maker_part="DAA1259",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual pot", 15)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="panel",
        solids=[
            dict(cyl=[14.03, 2.1], bevel=0.4),
            dict(xy=flute, h=12.5, at=[0, 0, 2.0]),
            dict(rz=[[0, 14.4], [6.2, 14.4], [5.9, 14.7], [5.4, 15.1], [0, 15.3]]),
            dict(box=[1.08, 6.2, 0.3], at=[0, -2.9, 15.0], colour="#f2f2f2", r=0.3),
            dict(box=[1.08, 0.2, 12], at=[0, -6.72, 2.6], colour="#f2f2f2"),
        ],
    ),
    refs=[("M13", "circles, pointer, side outline"), ("HERO", "flutes")],
    build=["Skirt, flutes, slightly crowned top.", "White pointer over top and side."],
    mount="push fit on a D shaft (est)",
)
P.put(
    "knob_vinyl", "jog_mode.vinyl_speed", S(KX, KY, 14.03), "jog_mode", "Vinyl speed adjust TOUCH / RELEASE", label="SPEED ADJUST"
)

# tempo slider
Y0, Y1, SX, SY = 227.84, 328.25, 283.28, 278.05
TS = S(283.25, 278.05, 21.79)
P.part(
    "tempo_sheet",
    "Slide sheet of the tempo slider",
    "bezel",
    dict(w=TS.w, d=TS.h, h=est(1.0, "floor sheet", 0.3)),
    dims=dict(opening_w=TS.w, opening_d=TS.h, opening_corner_r=2.2),
    look=dict(type="bezel"),
    colour="#1d1d20",
    finish="matt black, grey scale",
    maker_part="DAH2404",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="3.8 below the panel",
        solids=[dict(box=[21.7, 126.1, 0.6], r=2.1), dict(box=[2.0, 107.0, 4], at=[0.03, -0.05, -1], r=1.0, cut=True)],
    ),
    refs=[("M13", "outline, slot 2 x 107 mm"), ("HERO", "recess with a silver edge")],
)
P.place(
    "tempo_sheet", "tempo_sheet", TS.x, TS.y, hp(round(H - 3.8, 2), "floor of the bay: 3.2 below the panel", 0.5), parent="body"
)
C = S(283.28, 278.05, 18.07, 20.08)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=C.w, d=C.h, h=drw(9.2, "M13", "F50 rear: ridge at 96.7", 0.2), color="#b4b6ba", line=True, line_color="#1a1a1c"
        )
    ),
    dims=dict(ridge_d=S(283.28, 278.05, 18.07, 7.03).h),
    look=dict(type="pitch_fader"),
    colour="#b4b6ba",
    finish="satin silver, black line",
    material="metal look on ABS",
    maker_part="DAC2292",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.4, "M13", "scale from 227.84 to 328.25")),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.5,
        base="panel",
        solids=[
            dict(
                side=[
                    [-10.04, 0],
                    [-10.04, 1.0],
                    [-7.0, 1.5],
                    [-5.0, 2.7],
                    [-3.9, 4.8],
                    [-3.5, 8.8],
                    [-3.1, 9.2],
                    [3.1, 9.2],
                    [3.5, 8.8],
                    [3.9, 4.8],
                    [5.0, 2.7],
                    [7.0, 1.5],
                    [10.04, 1.0],
                    [10.04, 0],
                ],
                w=18.07,
                round=0.3,
            ),
            dict(box=[17.07, 1.01, 0.1], at=[0, 0, 9.15], colour="#1a1a1c"),
            dict(box=[1.6, 8, 6], at=[0, 0, -6]),
        ],
    ),
    refs=[("M13", "plan, height"), ("RIGHT", "side outline"), ("HERO", "high ridge, hollow skirts")],
    build=["Ridge 7 mm wide, skirts hollowed on both sides.", "Black line on the ridge."],
)
P.put(
    "tempo_cap",
    "tempo.slider",
    C,
    "tempo",
    "TEMPO slider",
    slot=dict(x=283.28, y0=224.5, y1=331.5, w=2.0),
    scale=dict(x0=274.24, x1=292.32, y0=Y0, y1=Y1, ticks=51, major_every=5),
    label="TEMPO",
)

U = S(22.98, 20.57, 20.0)
V = S(22.98, 19.07, 18.5)
P.part(
    "usb_cover",
    "Cover of the top USB socket",
    "other",
    dict(w=V.w, d=V.h, h=drw(2.5, "M13", "F91 front: grip at 90.0", 0.3)),
    dims=dict(opening_w=U.w, opening_d=U.h, opening_corner_r=2.8),
    look=dict(type="cover"),
    colour="#1c1c1f",
    finish="matt black",
    maker_part="DNK4999",
    motion=dict(kind="slide", axis="y", travel_mm=est(12, "opens the socket", 4)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="1.6 below the panel",
        solids=[
            dict(box=[19.9, 17.25, 0.6], r=2.7, colour="#0d0d0e"),
            dict(inset=[[0, 0.5], [0, 1.6], [0.3, 1.9]], w=18.5, d=12.82, r=1.5, at=[0, -1.5, 0]),
            dict(
                rz=[[0, 1.8], [6.0, 1.8], [5.1, 3.4], [3.8, 4.1], [0, 4.1]],
                at=[0, 5.2, 0],
                within=dict(box=[14, 4.4, 6], at=[0, 2.9, 0]),
            ),
        ],
    ),
    refs=[("M13", "plan with the half round grip, grip height"), ("HERO", "closed"), ("HERO2", "open with a stick")],
)
P.put("usb_cover", "media.usb", U, "media", "USB socket (type A) under its cover", z_base=H - 1.6, label="USB")
f = S(22.89, 31.75, 4.17)
P.part(
    "led_usb",
    "USB lamp",
    "led",
    dict(w=f.w, d=f.h, h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_w=4.3, opening_d=1.85, opening_corner_r=0.4),
    look=dict(type="led"),
    light=dict(colour="#ff2a2a", where="lens"),
    colour="#5a2224",
    maker_part="DNK5353",
    refs=[("M13", "plan"), ("HERO", "off"), ("TOP", "lit")],
)
P.put("led_usb", "media.usb_lamp", f, "media", "USB lamp", z_base=H - 0.75)
P.part(
    "led_standby",
    "STANDBY lamp",
    "led",
    dict(dia=photo(1.6, "TOP", "dot under the word", 0.4), h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_dia=1.8),
    look=dict(type="led"),
    light=dict(colour="#ff2020", where="lens"),
    colour="#5a1a1c",
    maker_part="DNK5408",
    refs=[("M13", "end of leader 26"), ("HERO", "dark dot")],
)
P.put(
    "led_standby",
    "power.standby_lamp",
    (drw(283.0, "M13", "small circle under STANDBY", 0.5), drw(26.7, "M13", "small circle under STANDBY", 0.5)),
    "power",
    "STANDBY lamp",
    z_base=H - 0.75,
    label="STANDBY",
)
# ---- front ----------------------------------------------------------------------------------------------------------------------
P.part(
    "disc_slot",
    "Disc slot, black opening with the finger notch",
    "other",
    dict(
        w=drw(125.2, "M13", "F10 front: x 89.9 to 215.1"),
        hgt=drw(13.2, "M13", "F10 front: z 44.3 to 57.5"),
        protrude=est(0.3, "thin model of the opening", 0.2),
    ),
    dims=dict(depth=est(120, "disc goes in", 20), lip_w=drw(120.7, "M13", "F11 front"), lip_hgt=drw(4.8, "M13", "F11 front")),
    look=dict(type="slot"),
    colour="#050505",
    finish="black felt lips behind the opening",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="floor of the funnel",
        solids=[dict(xy=[[round(x - 152.5, 2), round(-(z - 50.9), 2)] for x, z in SLOT], h=0.3)],
    ),
    refs=[("M13", "outline"), ("FRONT", "black opening"), ("HERO", "depth")],
)
P.put(
    "disc_slot",
    "front.disc_slot",
    (drw(152.5, "M13", "middle"), drw(50.9, "M13", "middle of the drawn opening")),
    "front",
    "Disc slot",
    face="front",
    face_y=est(344.0, "behind the funnel wall, which stands at 350 in the solved picture", 3),
)
P.part(
    "eject_hole",
    "Hole for the disc force eject pin",
    "other",
    dict(dia=photo(2.6, "FRONT", "dark dot", 0.4), protrude=est(0.15, "dark hole", 0.1)),
    dims=dict(depth=est(40, "pin goes in", 15)),
    look=dict(type="hole"),
    colour="#020202",
    refs=[("M13", "number 45"), ("FRONT", "dark dot")],
)
P.put(
    "eject_hole",
    "front.force_eject",
    (drw(124.6, "M13", "small circle at the leader", 0.5), drw(58.6, "M13", "small circle at the leader", 0.5)),
    "front",
    "Disc force eject hole",
    face="front",
    face_y=351.1,
)

# ---- rear ------------------------------------------------------------------------------------------------------------------------
P.part(
    "screw_rear",
    "Rear screw in its boss",
    "screw",
    dict(dia=AW(5.8, "head", 0.3), h=est(1.6, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#3a3a3c",
    finish="black",
    maker_part="BBZ30P060FTB",
    refs=[("REAR", "heads")],
)
P.part(
    "screw_cup",
    "Pale ring round a rear screw",
    "ring",
    dict(dia=AW(8.0, "pale ring", 0.4), protrude=est(0.6, "end of a boss of the upper shell", 0.5)),
    look=dict(type="ring"),
    colour="#c3c4c8",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="shell",
        c="photo",
        src="REAR",
        tol=0.4,
        base="wall",
        solids=[dict(rz=[[3.0, 0], [4.0, 0], [4.0, 0.4], [3.6, 0.6], [3.0, 0.3], [3.0, 0]])],
    ),
    refs=[("REAR", "ring")],
)
for i, (x, z) in enumerate(((251.4, 61.9), (164.4, 61.9))):
    P.place("screw_cup", f"screw_cup_{i + 1}", AW(x, "middle"), RW, AW(z, "middle"), face="rear", parent="lower")
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        AW(x, "middle of the head"),
        RW,
        AW(z, "middle of the head"),
        face="rear",
        rot=20 * i,
        parent="lower",
    )
P.part(
    "screw_socket",
    "Screw of a socket",
    "screw",
    dict(dia=AW(5.0, "head", 0.3), h=est(1.5, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#4a4a4c",
    finish="black",
    maker_part="BPZ30P080FTB",
    refs=[("REAR", "heads")],
)
for i, (x, z) in enumerate(((117.5, 63.3), (72.7, 63.3))):
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        AW(x, "middle of the head"),
        AW(YW - 0.5, "on the plate of the socket", 2),
        AW(z, "middle of the head"),
        face="rear",
        parent="lower",
    )
P.place(
    "screw_socket",
    "screw_ac",
    AW(221.8, "middle of the head"),
    round(lean(33.3) + 0.4, 2),
    AW(33.3, "middle of the head"),
    axis=(0, -0.922, -0.387),
    parent="lower",
)
P.part(
    "plate_usb",
    "Pale plate round the USB socket",
    "bezel",
    dict(
        w=drw(12.5, "M13", "F711 rear"),
        hgt=drw(17.7, "M13", "F711 rear"),
        protrude=est(0.5, "front edge of the shell behind the wall", 0.4),
    ),
    look=dict(type="bezel"),
    colour="#c3c4c8",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="wall",
        solids=[
            dict(
                xy=[
                    [-6.25, 8.85],
                    [-6.25, -2.4],
                    [-4.1, -2.4],
                    [-4.1, -4.9],
                    *[
                        [round(-4.1 * math.cos(math.radians(a)), 2), round(-4.75 - 4.1 * math.sin(math.radians(a)), 2)]
                        for a in range(15, 180, 15)
                    ],
                    [4.1, -4.9],
                    [4.1, -2.4],
                    [6.25, -2.4],
                    [6.25, 8.85],
                ],
                h=0.5,
            )
        ],
    ),
    refs=[("M13", "outline"), ("REAR", "colour")],
)
P.place("plate_usb", "plate_usb", drw(117.5, "M13", "middle"), RW, drw(57.75, "M13", "middle"), face="rear", parent="lower")
P.part(
    "plate_audio",
    "Pale plate round the AUDIO OUT sockets",
    "bezel",
    dict(
        w=drw(27.6, "M13", "F679 rear"),
        hgt=drw(17.8, "M13", "F679 rear"),
        protrude=est(0.5, "front edge of the shell behind the wall", 0.4),
    ),
    look=dict(type="bezel"),
    colour="#c3c4c8",
    finish="satin silver",
    same_as="control_panel",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="wall",
        solids=[
            dict(cyl=[13.4, 0.5], at=[-7.03, 2.1, 0]),
            dict(cyl=[13.4, 0.5], at=[7.03, 2.1, 0]),
            dict(cyl=[8.2, 0.46], at=[0, -4.8, 0]),
            dict(box=[13, 7.6, 0.44], at=[0, -0.6, 0]),
        ],
    ),
    refs=[("M13", "outline"), ("REAR", "colour")],
)
P.place("plate_audio", "plate_audio", drw(72.3, "M13", "middle"), RW, drw(57.5, "M13", "middle"), face="rear", parent="lower")


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(11.3, "M13", "F242 rear"), protrude=est(8.5, "usual phono socket", 1)),
        look=dict(type="socket", style=id),
        material="nickel plated shell",
        colour="#c2c4c6",
        finish="nickel, coloured core",
        profile=dict(
            kind="shell",
            c="drw",
            src="M13",
            tol=0.4,
            base="plate",
            solids=[
                dict(cyl=[11.3, 0.3], colour="#17171a"),
                dict(rz=[[4.2, 0], [4.9, 0], [4.9, 1.0], [4.2, 1.0], [4.2, 0]], colour="#8a8c90"),
                dict(rz=[[3.65, 0], [4.1, 0], [4.1, 8.3], [3.9, 8.5], [3.65, 8.5], [3.65, 0]], metal=True),
                dict(rz=[[1.7, 0], [3.65, 0], [3.65, 7.6], [1.7, 7.6], [1.7, 0]], colour=colour),
                dict(cyl=[3.4, 4.0], colour="#0a0a0a"),
            ],
        ),
        refs=[("M13", "circles 11.3, 8.2, 7.3 and 4.0"), ("REAR", "colours")],
    )


rca("rca_red", "Phono socket, right", "#c41522")
rca("rca_white", "Phono socket, left", "#ece9e0")
for id, i, x, n, l in (
    ("rca_red", "audio_r", 79.35, "Audio out, right", "R"),
    ("rca_white", "audio_l", 65.3, "Audio out, left", "L"),
):
    P.put(id, f"rear.{i}", ar(S(x, 55.4, 8.2, D=R2)), "rear", n, face="rear", face_y=YW - 0.5, label=l, group_label="AUDIO OUT")
P.part(
    "jack_control",
    "CONTROL jack 3.5 mm",
    "socket",
    dict(dia=S(99.0, 55.45, 9.0, D=R2).w, protrude=est(1.0, "collar", 0.5)),
    look=dict(type="socket", style="jack_35"),
    colour="#0e0e0f",
    finish="gloss black",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.3,
        base="wall",
        solids=[
            dict(cyl=[9.0, 0.2], colour="#070708"),
            dict(rz=[[1.8, 0], [3.5, 0], [3.5, 0.7], [3.0, 1.0], [2.1, 1.0], [1.8, 0.7], [1.8, 0]]),
            dict(cyl=[3.6, 0.3], colour="#030303"),
        ],
    ),
    refs=[("M13", "circles 9.0, 7.0 and 3.4"), ("REAR", "finish")],
)
P.put(
    "jack_control",
    "rear.control",
    ar(S(99.0, 55.45, 9.0, D=R2)),
    "rear",
    "Control in/out",
    face="rear",
    face_y=YW,
    label="CONTROL",
)
f = S(117.5, 54.7, 9.43, 8.6, D=R2, tol=0.9)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=f.w, hgt=f.h, protrude=est(0.8, "shell in its plate", 0.5)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel plated shell",
    colour="#b9babc",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="plate",
        solids=[
            dict(xy=[[-4.7, 4.3], [-4.7, -2.4], [-2.8, -4.3], [2.8, -4.3], [4.7, -2.4], [4.7, 4.3]], h=0.3, colour="#0a0a0b"),
            dict(box=[6.2, 3.4, 0.5], at=[0, -0.05, 0], colour="#4a4a4c"),
            *[dict(box=[1.1, 0.7, 0.55], at=[x, y, 0], colour="#c9b25a", metal=True) for x in (-1.3, 1.3) for y in (-1.1, 1.0)],
        ],
    ),
    refs=[("M13", "outline"), ("REAR", "black opening")],
)
P.put("usb_b", "rear.usb", ar(f), "rear", "USB to a computer", face="rear", face_y=YW - 0.5, label="USB")
A = S(222.15, 22.6, 19.1, D=R, tol=0.9)
N8 = [
    [8.25, -2.2],
    [8.25, 2.2],
    [6.3, 4.05],
    [2.1, 4.05],
    [1.2, 2.6],
    [-1.2, 2.6],
    [-2.1, 4.05],
    [-6.3, 4.05],
    [-8.25, 2.2],
    [-8.25, -2.2],
    [-6.3, -4.05],
    [-2.1, -4.05],
    [-1.2, -2.6],
    [1.2, -2.6],
    [2.1, -4.05],
    [6.3, -4.05],
]
P.part(
    "ac_inlet",
    "AC inlet, two pins (IEC C8)",
    "socket",
    dict(w=A.w, hgt=A.h, protrude=est(1.5, "frame, upright in the leaning wall", 1)),
    look=dict(type="socket", style="iec_c8"),
    colour="#141416",
    finish="black, satin",
    maker_part="board P (ACIN assembly DWX3158)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.5,
        base="upright face",
        solids=[
            dict(box=[19.1, 11.0, 7.0], at=[0, 0, -6], r=0.4),
            dict(xy=N8, h=1.05, colour="#030303"),
            *[
                dict(rz=[[0, 0], [1.2, 0], [1.2, 1.2], [0.6, 1.7], [0, 1.8]], at=[x, 0, 0], colour="#d0d1d3", metal=True)
                for x in (-4.3, 4.3)
            ],
        ],
    ),
    refs=[("M13", "outline"), ("REAR", "pins, frame")],
    unknown=["how far the frame stands out of the leaning wall: 1.5 +- 1 mm at its lower edge"],
)
P.put("ac_inlet", "rear.ac_in", ar(A), "rear", "AC IN", face="rear", face_y=round(lean(22.6), 2), label="AC IN")
V = S(212.55, 51.2, 7.1, D=R, tol=0.9)
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=V.w, hgt=V.h, protrude=est(0.15, "dark hole", 0.1)),
    look=dict(type="slot"),
    standard="kensington-slot",
    colour="#030303",
    refs=[("M13", "slot"), ("REAR", "slot")],
)
P.put("lock_slot", "rear.lock", ar(V), "rear", "Kensington security slot", face="rear", face_y=YW + 3)
E_ = S(283.0, 53.2, 15.6, D=R, tol=0.9)
P.part(
    "power_key",
    "Power key",
    "switch",
    dict(w=E_.w, hgt=E_.h, protrude=drw(3.8, "M13", "F4 top: y 1.6 to 5.4", 0.4)),
    look=dict(type="switch", style="push_latch"),
    colour="#2b2c31",
    finish="satin dark grey",
    maker_part="DAC2306",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching mains switch", 1)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M13",
        tol=0.4,
        base="shell wall",
        solids=[
            dict(box=[22.0, 20.6, 0.4], at=[0, 1.4, -2.8], colour=SILVER),
            dict(box=[18.0, 14.2, 0.5], at=[0, 0, -2.4], r=0.4, colour="#0c0c0d"),
            dict(inset=[[0, -2.4], [0, 3.2], [0.6, 3.8]], w=15.6, d=11.4, r=1.0),
        ],
    ),
    refs=[("M13", "plan and rear view of the key and frame"), ("REAR", "finish"), ("RIGHT", "stands out behind the wall")],
)
P.put("power_key", "rear.power", ar(E_), "rear", "POWER on / off", face="rear", face_y=drw(5.4, "M13", "F4 top", 0.4))
P.part(
    "power_rib",
    "Rib beside the power key",
    "other",
    dict(w=drw(1.3, "M13", "F95 rear"), d=drw(5.2, "M13", "plan: from y 0.8 to the wall", 0.6), h=drw(15.6, "M13", "F95 rear")),
    look=dict(type="block"),
    colour=SILVER,
    finish="as the shell",
    same_as="control_panel",
    refs=[("M13", "F95 and F98 rear, two posts in plan"), ("UREAR", "ribs")],
)
for i, x in enumerate((273.75, 292.35)):
    P.place("power_rib", f"power_rib_{i + 1}", drw(x, "M13", "middle"), 3.7, 45.4, parent="body")

# ---- print on the top ----------------------------------------------------------------------------------------------------------
TX = T.data["text"]


def joined(*names, near=None):
    """box over several pieces of drawn text, found one after the other"""
    B = []
    for n in names:
        q = min(
            (
                t
                for t in TX
                if t["text"].strip() == n and (near is None or abs(t["x"] - near[0]) < 22 and abs(t["y"] - near[1]) < 9)
            ),
            key=lambda t: 0 if near is None else abs(t["x"] - near[0]) + abs(t["y"] - near[1]),
        )
        B.append((q["x"] - q["w"] / 2, q["x"] + q["w"] / 2, q["y"], q["size_mm"]))
    return min(b[0] for b in B), max(b[1] for b in B), sum(b[2] for b in B) / len(B), max(b[3] for b in B)


def word(t, names=None, near=None, colour=INK, src="M13", face="top", dx=0, **k):
    x0, x1, y, s = joined(*(names or [t]), near=near)
    P.text(t, [round(x0, 2), round(y - 0.358 * s, 2), round(x1, 2), round(y + 0.358 * s, 2)], src, face, color=colour, **k)


SC = dict(on="screen", level=0.12, colour=WHITE)
word("UTILITY", **SC)
word("BACK", **SC)
word("TAG TRACK", **SC)
word("/REMOVE", **SC)
word("TIME", near=(60, 74), **SC)
word("MODE", near=(60, 77), **SC)
word("AUTO", near=(79, 74), **SC)
word("CUE", near=(79, 77), **SC)
for t in ("BROWSE", "TAG LIST", "INFO", "MENU"):
    word(t, on="screen", level=1.62, colour="#d9f53c")
for t, c in (("PC", "#ffc46a"), ("USB", "#d9f53c"), ("DISC", "#d9f53c")):
    word(t, near=(69.5, {"PC": 25.2, "USB": 40.7, "DISC": 56.2}[t]), on="screen", level=1.62, colour=c)
for t in (
    "PLAY / PAUSE",
    "DIRECTION",
    "STANDBY",
    "DISC EJECT",
    "JOG MODE",
    "RELOOP/EXIT",
    "IN / CUE",
    "STOP",
    "DELETE",
    "MEMORY",
    "CALL",
    "CUE/LOOP",
    "FWD",
    "SPEED ADJUST",
    "TRACK SEARCH",
    "OUT",
    "BEAT LOOP",
    "WIDE",
    "0",
    "1 / 2",
    "1 / 4",
    "1 / 8",
    "1 / 16",
):
    word(t)
word("REV", near=(72.8, 310.7))
word("SEARCH", near=(23.1, 230.7))
word("USB", near=(9.5, 37.6))
word("AUTO", near=(23.2, 137.1))
word("MASTER", near=(283, 189.2))
word("TEMPO", near=(283, 192.6))
word("TEMPO", near=(283, 169.2))
word("VINYL", near=(283.2, 85.9))
word("TOUCH/RELEASE", ("TOUCH /", "RELEASE"))
word("LOOP", near=(96.4, 102.7))
P.text("±6/±10/±16/", [270.4, 171.9, 287.2, 173.9], "M13", color=INK)
for x, y, w, t in ((58.53, 118.89, 16.73, "IN ADJUST"), (80.58, 118.89, 19.68, "OUT ADJUST")):
    P.print("printed_fill", S(x, y, w).rect, "M13", color="#4a4b50", corner_r=0.99, note="dark field behind the word")
    word(t, colour="#e2e3e6", level=0.12)
P.print("printed_frame", S(199.07, 96.56, 20.98).rect, "M13", line_mm=0.35, corner_r=0.7, color=INK, note="frame round CUE/LOOP")
P.print("printed_frame", S(291.81, 172.87, 7.98).rect, "M13", line_mm=0.25, corner_r=0.1, color=INK, note="frame round WIDE")
word("CUE", near=(22.8, 280.8), colour="#ffc24a", level=1.18)
word("REV", near=(23, 180.5), colour="#7a1a10", level=0.5)
word("VINYL", near=(283.3, 139), colour="#5aa0ff", level=0.2)
for t in "1248":
    word(t, colour="#ffb06a", level=0.88)
word("BEAT", colour="#dcdcdc", level=0.88)
word("SELECT", colour="#dcdcdc", level=0.88)
word("TEMPO", near=(283.1, 334.75), colour="#b9bcc2", level=-3.1)
rule = lambda x, y, w, h, **k: P.print(
    "printed_line",
    [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
    "M13",
    color=k.pop("color", INK),
    **k,
)
for x, y, w, h in (
    (198.99, 106.93, 8.0, 0.38),
    (219.01, 106.93, 8.0, 0.38),
    (239.31, 106.93, 8.6, 0.38),
    (69.38, 106.91, 5.0, 0.38),
    (96.63, 106.93, 14.5, 0.38),
    (8.98, 116.39, 0.4, 12.0),
    (8.98, 96.38, 0.4, 12.0),
    (8.98, 76.38, 0.4, 12.0),
    (22.98, 116.39, 0.4, 5.0),
    (22.98, 96.38, 0.4, 5.0),
    (22.98, 76.38, 0.4, 5.0),
    (9.46, 34.21, 3.2, 0.85),
    (22.98, 35.0, 0.4, 2.6),
    (22.98, 145.0, 0.4, 3.0),
    (269.0, 227.84, 2.6, 0.5),
    (269.0, 328.25, 2.6, 0.5),
    (269.0, 328.25, 0.5, 2.6),
    (72.8, 306.9, 2.5, 0.5),
    (232.0, 306.9, 2.5, 0.5),
    (232.0, 306.9, 0.5, 2.5),
):
    rule(x, y, w, h)
P.print(
    "printed_path",
    [8.78, 130.4, 13.98, 152.6],
    "M13",
    points=[[8.95, 130.4], [8.95, 151.0], [10.3, 152.4], [13.98, 152.4]],
    line_mm=0.4,
    color=INK,
    note="line from 1/2 to BEAT SELECT",
)
rule(189.1, 13.62, 3.0, 0.71, color=WHITE, on="screen", level=0.12)
rule(79.11, 70.96, 3.39, 0.85, color=WHITE, on="screen", level=0.12)
P.print("printed_dots", [59.6, 70.4, 60.6, 71.4], "M13", points=[[60.1, 70.9]], dot_mm=0.9, color=WHITE, on="screen", level=0.12)


def ico(i, note, colour=INK, D=T, face="top", **k):
    f = D.F[i]
    P.print(
        "printed_icon",
        [round(f[a], 2) for a in ("x0", "y0", "x1", "y1")],
        "M13",
        icon=note,
        outline=[[round(a, 2), round(b, 2)] for a, b in f["pts"]],
        color=colour,
        **k,
    )


for i, n in (("F490", "USB sign"), ("F538", "arrow along the jog"), ("F539", "arrow along the jog")):
    ico(i, n)
P.print(
    "printed_path",
    [220.5, 14.0, 224.9, 16.6],
    "M13",
    points=[
        [222.2, 14.1],
        [220.8, 14.9],
        [222.2, 15.7],
        [220.8, 14.9],
        [224.0, 14.9],
        [224.6, 15.5],
        [224.0, 16.3],
        [220.8, 16.3],
    ],
    line_mm=0.35,
    color=WHITE,
    note="BACK sign",
    on="screen",
    level=0.12,
)
P.print(
    "printed_path",
    [272.8, 11.6, 277.2, 15.8],
    "M13",
    points=[
        [round(275.0 + 1.95 * math.sin(math.radians(a)), 2), round(13.75 - 1.95 * math.cos(math.radians(a)), 2)]
        for a in range(30, 331, 20)
    ],
    line_mm=0.35,
    color=INK,
    note="power sign",
)
rule(275.0, 12.3, 0.45, 2.4)
P.print(
    "printed_path",
    [279.5, 10.2, 283.4, 14.1],
    "M13",
    points=[[283.1, 10.3], [283.1, 13.6], [279.6, 13.6]],
    line_mm=0.9,
    color=INK,
    note="corner sign: the power key is on the rear",
)
for x0, xm, x1, a, b in ((271.42, 272.7, 274.02, 116.9, 120.9), (277.36, 278.7, 280.02, 120.9, 116.9)):
    P.print(
        "printed_path",
        [x0, 116.9, x1, 120.9],
        "M13",
        points=[[x0, a], [xm, a], [xm, b], [x1, b]],
        line_mm=0.4,
        color=INK,
        note="sharp step: quick",
    )
P.print(
    "printed_path",
    [283.62, 116.9, 287.62, 120.9],
    "M13",
    points=[[283.62, 117.1], [284.7, 117.1], [286.5, 120.7], [287.62, 120.7]],
    line_mm=0.4,
    color=INK,
    note="slope: slow",
)
P.print(
    "printed_path",
    [290.62, 116.9, 294.62, 120.9],
    "M13",
    points=[[290.62, 120.7], [291.7, 120.7], [293.5, 117.1], [294.62, 117.1]],
    line_mm=0.4,
    color=INK,
    note="slope: slow",
)
for x0, x1 in ((274.98, 276.98), (288.61, 290.61)):
    P.print("printed_path", [x0, 116.9, x1, 120.9], "M13", points=[[x0, 120.9], [x1, 116.9]], line_mm=0.3, color=INK)
tri = lambda P0, lev, col, note, **k: P.print(
    "printed_icon",
    [min(a for a, _ in P0), min(b for _, b in P0), max(a for a, _ in P0), max(b for _, b in P0)],
    "M13",
    icon="triangle",
    outline=P0,
    color=col,
    level=lev,
    note=note,
    **k,
)
tri([[281.16, 48.8], [282.95, 46.7], [284.74, 48.8]], 0.3, "#101011", "eject sign")
P.print("printed_fill", [281.31, 49.28, 284.56, 50.13], "M13", color="#101011", level=0.3, note="eject sign")
for y, n in ((216.44, 0), (241.94, 1)):
    for cx, s in ((14.1, -1), (31.85, 1)):
        for k in (-1.25, 1.2):
            tri(
                [
                    [round(cx + s * (k - 1.2), 2), y - 1.02],
                    [round(cx + s * (k + 1.2), 2), y],
                    [round(cx + s * (k - 1.2), 2), y + 1.02],
                ],
                1.78,
                INK,
                "arrow",
            )
        if n == 0:
            P.print(
                "printed_fill",
                [round(min(cx + s * 2.45, cx + s * 2.8), 2), y - 1.02, round(max(cx + s * 2.45, cx + s * 2.8), 2), y + 1.02],
                "M13",
                color=INK,
                level=1.78,
                note="bar of the arrow",
            )
tri([[17.9, 323.4], [21.8, 324.92], [17.9, 326.4]], 1.18, "#d6f03c", "play sign")
P.print(
    "printed_lines",
    [21.9, 323.3, 23.7, 326.5],
    "M13",
    points=[[22.1, 326.5, 23.5, 323.3]],
    line_mm=0.35,
    color="#d6f03c",
    level=1.18,
)
for x in (25.28, 27.17):
    P.print(
        "printed_fill",
        [round(x - 0.62, 2), 323.36, round(x + 0.62, 2), 326.47],
        "M13",
        color="#d6f03c",
        level=1.18,
        note="pause sign",
    )
tri([[190.3, 105.9], [187.7, 107.05], [190.3, 108.2]], 1.2, WHITE, "call back arrow")
tri([[207.8, 105.9], [210.4, 107.05], [207.8, 108.2]], 1.2, WHITE, "call forward arrow")
P.print(
    "printed_ticks",
    [274.0, 97.9, 292.1, 116.0],
    "M13",
    centre=[KX, KY],
    r0=7.35,
    r1=9.0,
    marks=[[a, 0.37] for a in range(0, 360, 30) if a != 180],
    color=INK,
    note="one every 30 degrees",
)
P.print(
    "printed_lines",
    [275.2, 227.6, 291.4, 328.5],
    "M13",
    points=[[275.2, round(Y0 + 2.0082 * i, 2), 291.4, round(Y0 + 2.0082 * i, 2)] for i in range(51) if i % 5],
    line_mm=0.2,
    color="#9a9ca2",
    level=-3.1,
    note="every 2 mm",
)
P.print(
    "printed_lines",
    [274.24, 227.6, 292.32, 328.5],
    "M13",
    points=[[274.24, round(Y0 + 10.041 * i, 2), 292.32, round(Y0 + 10.041 * i, 2)] for i in range(11)],
    line_mm=0.4,
    color="#b9bcc2",
    level=-3.1,
    note="every 10 mm",
)
P.print(
    "printed_dots",
    [268.6, 231.4, 269.4, 324.6],
    "M13",
    points=[[269.0, round(231.85 + 2.008 * i, 2)] for i in range(47) if abs(231.85 + 2.008 * i - 278.05) > 2.8],
    dot_mm=0.55,
    color=INK,
)
LV = round(16.9 + 1.05, 2)
for r0, w, c, n in (
    (26.0, 13.5, "#cfe0f5", "playing position: ring of small pale blue segments"),
    (10.6, 0.9, "#dfe9f5", "thin ring in four parts"),
):
    P.print(
        "printed_arc",
        [JX - r0, JY - r0, JX + r0, JY + r0],
        "HERO",
        centre=[JX, JY],
        r_outer=r0,
        arcs=[dict(a0=a, a1=a + (88 if r0 < 11 else 120), w0=w, w1=w) for a in ((1, 91, 181, 271) if r0 < 11 else (0, 120, 240))],
        color=c,
        level=LV,
        note=n,
    )
P.print(
    "printed_line",
    [JX - 0.7, JY - 25.5, JX + 0.7, JY - 18.0],
    "HERO",
    color="#e0322a",
    level=LV + 0.03,
    note="position mark, red",
)
P.print(
    "printed_dots",
    [JX - 7, JY - 7, JX + 7, JY + 7],
    "HERO",
    points=[[JX, JY]],
    dot_mm=13.4,
    color="#5a86d8",
    level=LV,
    note="vinyl mode mark, lit blue",
)
P.text("Vinyl", [JX - 4.3, JY - 1.4, JX + 4.3, JY + 1.4], "HERO", color="#e8f0ff", level=LV + 0.03)
P.brand([120.5, 330.8, 184.5, 340.2], "M13", "maker logo on the centre panel")
P.brand([243.5, 76.9, 255.0, 83.7], "HERO", "compact disc logo; read in the solved picture +- 1 mm", on="screen")
P.text("MP3/AAC/WAV/AIFF", [201.7, 81.7, 239.8, 84.9], "HERO", color=WHITE, on="screen", level=0.12)
# the manual drawing has both words 3 to 4 mm further right; the maker's picture shows the made unit, so it wins
P.text("MULTI PLAYER", [241.9, 347.5, 266.2, 350.6], "HERO", on="lip", color=INK, level=0.12)
P.text("CDJ-850", [271.4, 347.4, 296.6, 352.6], "HERO", on="lip", color=INK, level=0.12)


# ---- print on the rear, the ends and the bottom --------------------------------------------------------------------------------
def rw(t, x0, z0, x1, z1, c=WHITE, **k):
    P.text(t, [x0, z0, x1, z1], "REAR", "rear", color=c, **k)


rline = lambda pts, mm, note, c=WHITE: P.print(
    "printed_path",
    [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts), max(b for _, b in pts)],
    "REAR",
    face="rear",
    points=pts,
    line_mm=mm,
    color=c,
    note=note,
)
P.print(
    "printed_fill",
    [65.4, 39.9, 127.3, 42.9],
    "REAR",
    face="rear",
    color=WHITE,
    corner_r=0.8,
    note="white strip under the sockets",
)
rw("USB", 114.6, 40.5, 118.9, 42.3, "#2a2a2c")
rw("CONTROL", 92.7, 40.5, 102.7, 42.3, "#2a2a2c")
rw("AUDIO OUT", 71.4, 40.5, 82.8, 42.3, "#2a2a2c")
rline([[65.4, 43.3], [53.4, 43.3], [52.8, 43.9], [52.8, 60.8], [53.4, 61.4], [58.9, 61.4]], 0.35, "frame round the sockets")
rline([[84.0, 61.4], [111.0, 61.4]], 0.35, "frame round the sockets")
rline([[123.9, 61.4], [126.7, 61.4], [127.3, 60.8], [127.3, 42.0]], 0.35, "frame round the sockets")
rline([[106.4, 61.4], [106.4, 42.9]], 0.35, "divider")
rline([[89.9, 61.4], [89.9, 42.9]], 0.35, "divider")
rw("R", 77.8, 45.3, 79.2, 47.2)
rw("L", 63.8, 45.3, 65.0, 47.2)
(
    ico("F681", "USB sign", WHITE, R2, face="rear")
    if False
    else P.print("printed_icon", S(117.25, 47.1, 5.5, D=R2, tol=0.9).rect, "M13", face="rear", icon="USB sign", color=WHITE)
)
for x, z in ((157.4, 58.4), (244.1, 57.9)):
    P.print(
        "printed_icon",
        [x - 1.2, z - 1.0, x + 1.2, z + 1.0],
        "REAR",
        face="rear",
        icon="triangle pointing at the screw",
        outline=[[x + 1.2, z + 1.0], [x - 1.2, z + 1.0], [x - 0.6, z - 1.0]],
        color=WHITE,
    )
P.print(
    "printed_frame",
    [131.4, 39.9, 191.0, 55.9],
    "REAR",
    face="rear",
    line_mm=0.4,
    corner_r=0.1,
    color=WHITE,
    note="type plate, printed; European version. Its maker logo stays blank",
)
rline([[161.1, 55.9], [161.1, 39.9]], 0.4, "type plate")
rline([[161.1, 47.8], [191.0, 47.8]], 0.4, "type plate")
rw("220 - 240 V  50 / 60 Hz  21 W", 163.0, 49.3, 183.0, 54.6)
rw("MADE IN MALAYSIA", 162.8, 44.4, 189.6, 46.6)
rw("MULTI PLAYER", 137.2, 49.0, 155.0, 51.0)
rw("MODEL CDJ-850", 134.0, 46.1, 158.6, 48.5)
P.brand([134.8, 51.4, 157.4, 54.7], "REAR", "maker logo in the type plate", face="rear")
P.brand([227.0, 40.2, 238.5, 61.3], "REAR", "marks of approval beside the lock slot", face="rear")
P.print(
    "printed_frame",
    S(208.0, 51.2, 25.0, D=R, tol=0.9).rect,
    "M13",
    face="rear",
    line_mm=0.4,
    corner_r=1.8,
    color="#54555b",
    note="raised frame round the lock slot",
)
P.print(
    "printed_icon",
    [200.0, 49.4, 203.5, 54.4],
    "M13",
    face="rear",
    icon="padlock with a K, raised",
    color="#54555b",
    outline=[[200.0, 49.4], [203.5, 49.4], [203.5, 52.6], [200.0, 52.6]],
)
P.print(
    "printed_frame",
    [214.7, 10.8, 229.7, 15.4],
    "M13",
    face="rear",
    line_mm=0.3,
    corner_r=0.2,
    color="#54555b",
    note="raised frame round AC IN",
)
P.text("AC IN", [216.7, 11.5, 228.5, 14.5], "M13", "rear", color="#54555b", note="raised letters")
P.brand([107.0, 73.2, 198.5, 86.4], "M13", "maker logo across the rear wall of the display housing", face="rear")
P.brand([95.4, 51.4, 273.3, 77.5], "RIGHT", "large maker logo along the end wall", face="right")
P.brand(
    [95.4, 51.4, 273.3, 77.5],
    "ULEFT",
    "large maker logo along the end wall, same size as on the right end; place +- 6 mm",
    face="left",
)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
if os.path.exists(f"{P.raw}/work/cam-hero.json"):
    P.camera_file("HERO", "work/cam-hero.json")
P.gaps = [
    "Print on the bottom has no place in this packet format: white maker logo x 98 to 226, y 81 to 100 (stays blank), caution text in a frame x 98.3 to 203.4, y 224.3 to 254.8, white serial label x 147.9 to 197.3, y 185.4 to 205.5; all +- 1.5 mm.",
    "Inside: only the exploded views.",
    "Depths of the rear: socket wall 7 +- 2 mm from the scale of the straight rear picture; the leaning wall below it from the photo from below and the same picture.",
    "Hand hollows: outline measured, depth 8 +- 3 mm estimated.",
    "Dimples of the jog ring: depth 1.5 +- 0.5 mm is an estimate.",
    "Feet: middle in depth 42.5 and 330.5 +- 2 mm (photo from below 43.5 and 331.4, solved picture 40.5 and 329.5).",
    "Height of the sunk keys USB STOP, DELETE and DISC EJECT: +- 0.6 mm.",
    "Silver is the finish of CDJ-850, all black is CDJ-850-K: shell, wells, big keys, search keys and slider cap change colour, on photos of the black unit the slider cap and the big keys stay silver.",
    "Prints of the rear wall lie on one flat sheet in the Blender check; in the unit they lie on walls 7 and 13 to 20 mm deep.",
    "The type plate and marks of approval are those of the European version on the maker picture; Japanese units carry other text.",
]
P.brief = dict(
    summary="Silver table-top media player 305 x 364 mm: large dark jog dial, black display window on a raised slab at the rear, key columns left and right, four thick gloss black feet that are one piece with the dark chassis.",
    start_from="The CDJ-900NXS: jog, slider sheet and body idea are the same; body is narrower and shorter, display is a plain window without a frame.",
    new_shapes=[
        "framed lit keys",
        "high slider cap with hollow skirts",
        "leaning rear wall with vents",
        "eccentric pads under the feet",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops.",
    "CUE: sets and returns to the cue point.",
    "Jog dial: scratches in VINYL mode, bends pitch otherwise.",
    "Rotary selector: scrolls the list, push to load.",
    "TEMPO slider: speed, 0 in the middle, faster toward the player.",
    "AUTO BEAT LOOP 1 to 8: loop of that many beats; BEAT SELECT halves to 1/16 to 1/2.",
]
for p in P.parts.values():
    lens, form = p["kind"] in ("lens", "led"), (p["profile"] or {}).get("solids") or []
    p["material"] = p["material"] or (
        "clear acrylic (est)"
        if lens
        else (
            "steel"
            if p["kind"] == "screw"
            else "black hole, no part" if (p["look"] or {}).get("type") in ("hole", "slot") else "ABS or polycarbonate (est)"
        )
    )
    if not p["build"]:
        cuts = sum(1 for q in form if q.get("cut"))
        p["build"] = (
            [f"Join the {len(form) - cuts} solids of the profile" + (f" and take the {cuts} cut ones away." if cuts else ".")]
            if form
            else (
                ["Revolve the profile."]
                if (p["profile"] or {}).get("rz")
                else ["Block or disc of the given size with the edges rounded by 0.3 mm."]
            )
        )
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
