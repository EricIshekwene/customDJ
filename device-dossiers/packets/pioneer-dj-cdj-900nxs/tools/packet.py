"""Pioneer CDJ-900NXS (2013) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-cdj-900nxs"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SV1, SV2 = "manual/CDJ-900NXS_DRI1168_manual.pdf", "service/cdj900nxs_part_1.pdf", "service/cdj900nxs_part_2.pdf"
for k, p, t in (("M14", 14, "top view drawing"), ("M16", 16, "rear and front view drawings")):
    P.source(k, MAN, page=p, title=f"Operating instructions p.{p}: {t}", tag="drw", tol=0.2)
for k, f, p, t in (
    ("S1", SV1, 1, "exploded view of the exterior, isometric, also from below"),
    ("S2", SV1, 2, "parts list of the exterior"),
    ("S3", SV1, 3, "exploded view of the control panel"),
    ("S4", SV1, 4, "parts list of the control panel"),
    ("S5", SV2, 1, "jog dial"),
):
    P.source(k, f, page=p, title=f"CDJ-900NXS service sheet, {t}", tag="drw", tol=1.5)
P.source(
    "SPEC",
    url="https://zzounds.com/item--PNRCDJ900NXS",
    title="Shop page with the maker specification: 320 x 105.5 x 401.8 mm, 4.3 kg",
    tag="pub",
)
P.source(
    "SPEC2",
    url="https://www.pmtonline.co.uk/pioneer-cdj-900nxs-digital-dj-player",
    title="Second shop page with the same figures",
    tag="pub",
)
P.source(
    "SPEC3",
    url="https://www.hifitest.de/test/ausstattungsliste/profi-_musiker-equipment/pioneer-cdj-900nxs_32775",
    title="Test magazine, table of equipment: the same figures",
    tag="pub",
)
for k, f, t in (
    ("TOP", "pioneerdj_cdj-900nxs_1.png", "Maker picture from straight above, 2775 px"),
    ("HERO", "pioneerdj_cdj-900nxs_2.png", "Maker picture, three-quarter view, 5760 px"),
    ("FRONT", "pioneerdj_cdj-900nxs_3.png", "Maker picture from the front, high"),
    ("REAR", "pioneerdj_cdj-900nxs_4.png", "Maker picture, straight rear, 3276 px"),
    ("LEFT", "pioneerdj_cdj-900nxs_5.png", "Maker picture from the left end"),
    ("CSYNC", "microcms-assets_0DFAB7FD", "Maker close-up: BEAT SYNC keys"),
    ("CDIV", "microcms-assets_230D2145", "Maker close-up: BEAT DIVIDE keys, IN/CUE"),
    ("MIRR", "djworx_PEE_CDJ-900-Nexus_HERO_", "Maker picture from the front with a mirror image of the front slope and feet"),
    ("MIRL", "djworx_PEE_CDJ-900-Nexus_HERO2", "Maker picture, left end"),
    ("MIR3", "djworx_PEE_CDJ-900-Nexus_3QUARTER", "Maker picture, three-quarter view with the whole front foot"),
    ("UTOP", "marktplaats_19a03ca5", "Two used units from above, off"),
    ("ULEFT", "marktplaats_5c3b4c47", "Used unit at an angle: front lip, right column"),
    ("URIGHT", "marktplaats_fddca41d", "Used unit at an angle: front lip, left column"),
    ("UCASE", "marktplaats_8a2c7e9e", "Two used units on cases, on"),
    ("UDARK", "marktplaats_8edb1f2a", "Two used units, on, in the dark"),
):
    P.source(k, "photo/" + next(n for n in sorted(os.listdir(f"{P.raw}/photo")) if n.startswith(f)), title=t)
T, R, F = P.drawing("work/top.json", "M14"), P.drawing("work/rear.json", "M16"), P.drawing("work/front.json", "M16")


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
AW = lambda v, how, t=0.3: photo(v, "REAR", how, t)
ar = lambda f: (f.x, f.y)
WHITE, GREY, BLACK, DARK, RUB = "#e6e6e6", "#a9aaac", "#18181a", "#1d1d1f", "#0d0d0e"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D, H = pub(320, "SPEC"), pub(401.8, "SPEC"), drw(87.5, "M16", "top face of the control panel")
CX, CY = 160.0, 209.7
P.identity = dict(
    brand="Pioneer DJ",
    model="CDJ-900NXS",
    maker="Pioneer Corporation",
    category="media player",
    decks=1,
    mixer_channels=0,
    year_released=2013,
    status="discontinued",
    colours=["black"],
    also_called="CDJ-900nexus",
)
P.body(
    W,
    D,
    H,
    drw(39.7, "M16", "feet that are one piece with the chassis"),
    corner_r=drw(2.3, "M14", "rounded edge of the shell"),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(105.5, "SPEC"), weight_kg=pub(4.3, "SPEC")),
    measured=dict(
        display_top_mm=drw(90.5, "M16", "face of the display housing"),
        jog_top_mm=drw(105.6, "M16", "jog plate, the highest point"),
    ),
    feet=dict(count=4, dia_mm=59, centres_mm=[[37.95, 54], [282.0, 54], [37.95, 365], [282.0, 365]]),
    engine=dict(
        body_color="#1b1b1d",
        face_color="#1b1b1d",
        top_color="#1f1f21",
        legend_color="#d9d9d9",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="upper shell", material="ABS (est)", finish="fine leather grain, matt black", color="#1f1f21", src="HERO"),
    dict(part="centre panel", material="printed sheet", finish="smooth, satin dark grey", color="#1c1c1e", src="HERO"),
    dict(part="jog plate", material="aluminium", finish="fine blasted, mid grey", color="#8d8d8c", src="TOP"),
]
P.specs = dict(weight_kg=4.3, display="colour LCD, about 131 x 64 mm lit")
P.io = [
    dict(panel="rear", what="audio out RCA pair", count=1),
    dict(panel="rear", what="digital out coaxial RCA", count=1),
    dict(panel="rear", what="CONTROL 3.5 mm jack", count=1),
    dict(panel="rear", what="LINK RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN IEC C8", count=1),
    dict(panel="top", what="USB type A", count=1),
    dict(panel="front", what="CD slot", count=1),
]
P.check("depth, top drawing at a width of 320", 401.81, 401.8, "SPEC", 0.3)
P.check("overall height, front drawing at a width of 320", 105.6, 105.5, "SPEC", 0.5)
P.check("overall height, rear drawing at a width of 320", 105.67, 105.5, "SPEC", 0.5)
P.check("jog plate top in the rear drawing against the front drawing", 105.6, 105.6, "M16", 0.3)

SZ, SY0, SY1 = 90.5, 3.24, 124.9
P.plane(
    "screen",
    (46.9, SY0, SZ),
    0,
    (226.0, round(SY1 - SY0, 2)),
    "M16",
    "face of the display housing: level, 3 mm above the deck; its rear edge is the inner of two lines in the top drawing (y 3.24), the outer one (y 0) is the lower edge of the leaning rear wall",
    0.6,
)
P.plane(
    "lip", (0, 382.0, 87.5), 19.4, (320, 15.4), "M16", "sloped front lip with the model name: 87.5 at y 382 to 82.4 at y 396.5"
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
FEET = [(37.95, 54.0), (282.0, 54.0), (37.95, 365.0), (282.0, 365.0)]
SIDE = [
    [17.5, 39.7],
    [17.5, 86.0],
    [19.3, 87.5],
    [382.0, 87.5],
    [396.5, 82.4],
    [399.6, 80.6],
    [401.2, 78.4],
    [401.8, 75.7],
    [401.8, 41.7],
    [400.3, 39.7],
]
FRONTV = [[1.6, 39.7], [0, 41.4], [0.8, 86.0], [2.3, 87.5], [317.7, 87.5], [319.2, 86.0], [320, 41.4], [318.4, 39.7]]
COL = dict(w=42.55, d=361.5, y=200.95)  # key columns: from the edge rounding to the centre panel, y 20.2 to 381.7
P.part(
    "control_panel",
    "Upper shell (control panel)",
    "chassis",
    dict(w=W, d=drw(384.3, "M14", "shell without the display overhang"), h=drw(47.8, "M16", "from 39.7 to 87.5")),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1f1f21",
    finish="fine leather grain, matt",
    maker_part="DNK6266",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="desk",
        solids=shell(
            [
                dict(side=SIDE, w=330, within=dict(pts=FRONTV, d=440)),
                dict(side=[[-5, 58], [128.9, 58], [128.9, 120], [-5, 120]], w=230.2, cut=True),
                dict(box=[COL["w"] + 0.05, COL["d"] + 0.05, 20], at=[23.57, COL["y"], 84.5], cut=True),
                dict(box=[COL["w"] + 0.05, COL["d"] + 0.05, 20], at=[296.43, COL["y"], 84.5], cut=True),
                dict(box=[230.2, 252.1, 20], at=[159.96, 254.98, 84.5], cut=True),
                dict(cyl=[217, 20], at=[160.1, 257.75, 80.5], cut=True),
                *[dict(cyl=[34.6, 20], at=[22.94, y, 84.5], cut=True) for y in (361.85, 317.71)],
                dict(box=[22.2, 125.8, 20], at=[296.97, 316.71, 81.0], cut=True),
                dict(pts=rr(70.2, 20, 250.0, 84.8, 8.5), d=30, at=[160, 406.9, 0], cut=True),
                dict(
                    side=[[393, 65.8], [391.9, 65.2], [386.0, 55.4], [386.0, 49.2], [391.9, 45.6], [393, 45.2]],
                    w=200,
                    at=[160, CY, 0],
                    within=dict(xy=[[76.2, 393], [243.9, 393], [222.5, 385], [97.5, 385]], h=100, at=[CX, CY, 0]),
                    cut=True,
                ),
                dict(
                    side=[[380, 39.7], [380, 49.2], [386.2, 49.2], [396.9, 42.5], [397.2, 41.9], [397.2, 39.7]],
                    w=179.7,
                    at=[160.1, CY, 0],
                ),
                dict(rz=[[0, 0], [9.6, 0], [9.6, 3.2], [0, 3.2]], at=[160, 399.6, 43.0], cut=True),
                dict(box=[18.8, 5, 14.4], at=[297.2, 17.5, 44.8], cut=True),
                dict(box=[16.0, 5, 16.0], at=[30.1, 17.5, 48.26], cut=True),
            ]
        ),
    ),
    detail=[
        "Walls lean in by 0.8 mm from bottom to top.",
        "Edges rounded over 2.3 mm.",
        "Front lip slopes 19.4 degrees and is rounded into the front wall.",
        "Front recess 180 mm wide and 10 mm deep, open at the bottom, with a funnel to the disc slot and a shelf below it.",
        "Half round finger notch in the shelf.",
    ],
    refs=[("M14", "plan"), ("M16", "front and rear outlines"), ("S3", "the piece on its own"), ("HERO", "lip, recess, shelf")],
    build=[
        "Pull the end outline 320 mm wide, trim it with the front outline.",
        "Cut the display bay, the recess, the funnel.",
        "Leather grain about 0.6 mm on the outside only.",
    ],
    unknown=["wall thickness", "ribs inside", "depth of the funnel: 6 +- 2 mm"],
)
P.place("control_panel", "body", CX, CY, 0)
for s, x, n in (("left", 23.57, "Left key column"), ("right", 296.43, "Right key column")):
    P.part(
        f"panel_{s}_cover",
        f"{n} (top of the shell)",
        "plate",
        dict(
            w=drw(COL["w"], "M14", "from the edge rounding to the centre panel"),
            d=drw(COL["d"], "M14", "from the edge rounding to the front slope"),
            h=est(3.0, "depth shown round the keys", 1),
        ),
        look=dict(type="plate"),
        colour="#1f1f21",
        finish="fine leather grain, matt",
        same_as="control_panel",
        refs=[("M14", "openings"), ("HERO", "grain")],
        build=["Part of the upper shell: kept as a plate of its own so that openings and print are cut here."],
    )
    P.place(f"panel_{s}_cover", f"column_{s}", drw(x, "M14", "middle"), drw(COL["y"], "M14", "middle"), H - 3.0, parent="body")
P.part(
    "panel_top_cover",
    "Centre panel",
    "plate",
    dict(w=drw(230.1, "M14", "F102"), d=drw(252.05, "M14", "F102"), h=est(3.0, "sheet on its carrier", 1)),
    look=dict(type="plate"),
    dims=dict(jog_hole_dia=drw(215.9, "M14", "F137")),
    material="printed sheet",
    colour="#1c1c1e",
    finish="smooth, satin",
    refs=[("M14", "outline and jog hole"), ("HERO", "finish")],
    build=["230.1 x 252.05 mm, jog hole 215.9 mm."],
)
P.place("panel_top_cover", "panel_top", drw(159.96, "M14", "middle"), drw(254.98, "M14", "middle"), H - 3.0, parent="body")

# ---- chassis with its four feet ------------------------------------------------------------------------------------------------
YW = 12.0
YB, YA = 20.0, 32.0
RW = AW(
    YW,
    "depth of the centre rear wall: pitch of its sockets (9.43 px per mm) against the shell (9.36) and the display housing (9.555) at their known depths",
    3.0,
)
HULL = [[4.5, 41.0], [4.5, 39.6], [61.5, 3.0], [258.6, 3.0], [315.5, 39.6], [315.5, 41.0]]
SKIRT = [
    [45.0, 61.6],
    [45.0, 41.0],
    [65.2, 40.9],
    [67.6, 39.6],
    [68.2, 37.2],
    [69.6, 23.4],
    [205.75, 23.4],
    [215.2, 32.8],
    [251.4, 32.8],
    [252.7, 33.6],
    [252.9, 37.2],
    [253.6, 39.2],
    [255.3, 39.8],
    [275.0, 39.9],
    [275.0, 61.6],
]
ISO = "isometric view from below, scaled on the four foot pads"
P.part(
    "chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=drw(311, "S1", "rim under the shell", 4),
        d=est(387, "rear wall to front nose", 4),
        h=drw(58.6, "M16", "from 3.0 to the top of the rear wall"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="fine texture, matt",
    maker_part="DNK6263",
    profile=dict(
        kind="shell",
        c="drw",
        src="S1",
        tol=4,
        base="desk",
        solids=shell(
            [
                dict(pts=HULL, d=440, within=dict(side=[[YB, 3.0], [YB, 41.0], [380, 41.0], [380, 23.0], [337, 3.0]], w=330)),
                dict(
                    side=[[337.4, 2.6], [380, 22.4], [397.0, 30.2], [397.0, 42.0], [380, 42.0], [337.4, 30]],
                    w=179.2,
                    at=[160.1, CY, 0],
                ),
                dict(
                    side=[[336.8, 3.4], [380, 23.4], [397.0, 31.2], [399.8, 40.5], [380, 40.5], [336.8, 30]],
                    w=330,
                    at=[160, CY, 0],
                    within=dict(pts=HULL, d=900),
                ),
                *[dict(box=[96, 118, 30], at=[160 + s * 133.9, 219, 30], axis=[s * 0.46, 0, -0.888], cut=True) for s in ()],
                *[dict(rz=[[0, -1], [31.6, -1], [31.6, 38.6], [0, 38.6]], at=[x, y, 0], cut=True) for x, y in FEET],
                *[
                    dict(
                        box=[2 * 44.0, 62, 42],
                        at=[(x - 44 + 26) if x < 160 else (x + 44 - 26), y + (24 if y > 200 else -24), -3.4],
                        cut=True,
                    )
                    for x, y in FEET
                ],
                *[dict(box=[50, 86, 13], at=[160 + s * 138, 219, 21.5], axis=[s * 0.54, 0, -0.842], cut=True) for s in (-1, 1)],
                *[
                    dict(
                        box=[1.8, 68, 5],
                        at=[160 + s * (138 + t * 0.842), 228, 26.5 + t * 0.54],
                        axis=[s * 0.54, 0, -0.842],
                        cut=True,
                    )
                    for s in (-1, 1)
                    for t in (4, 8, 12)
                ],
                dict(pts=SKIRT, d=6, at=[160, YW + 3.2, 0]),
                dict(side=[[YW + 6, 22.9], [YW + 6, 26], [YB + 1, 26], [YB + 1, 22.9]], w=136.0, at=[137.7, CY, 0]),
                dict(xy=[[206.9, YA], [206.9, 16], [258, 16], [258, YA]], h=29.8, at=[CX, CY, 2.0], cut=True),
                dict(xy=[[250.4, YA + 0.4], [250.4, 16], [262, 16], [262, YA + 0.4]], h=36, at=[CX, CY, 2.0], cut=True),
                dict(
                    xy=[
                        [62.5, 214],
                        [75, 214],
                        [75, 78],
                        [246, 78],
                        [246, 98],
                        [257.5, 103],
                        [257, 215],
                        [246, 215],
                        [246, 327],
                        [91.5, 327],
                        [91.5, 222],
                        [62.5, 222],
                    ],
                    h=6,
                    at=[CX, CY, 0],
                    cut=True,
                ),
                dict(box=[24.8, 14, 8], at=[160, 392.5, 21.9], cut=True),
                dict(box=[37, 8, 4], at=[113, 56, 0], cut=True),
                dict(box=[7.2, 12, 3.0], at=[86.15, YB + 4, 32.0], cut=True),
                dict(box=[7.2, 12, 3.0], at=[86.15, YW + 4, 32.0], cut=True),
            ]
        ),
    ),
    detail=[
        "Flat bottom about 197 mm wide; the sides rise to the rim at about 33 degrees, the front from y 337 to the nose at about 25 degrees.",
        "The four feet are one piece with it.",
        "One hand hollow in each side with three slots.",
        "Large opening for the steel bottom plate.",
        "Shallow pocket 25 mm wide in the front slope with a screw.",
        "The rear wall hangs as a skirt over the lower block; the mains socket stands in a recess about 12 mm deeper.",
    ],
    refs=[
        ("S1", "seen from below, number 29; from above, lower left"),
        ("M16", "front and rear outlines"),
        ("REAR", "rear wall and skirt"),
        ("MIRR", "mirror image of the front slope with its pocket"),
    ],
    build=[
        "Front outline trimmed with the end outline.",
        "Cut the wells, hollows, the plate opening and the pockets.",
        "Set the rear wall on.",
    ],
    unknown=["depth of the hollows", "wall thickness", "side slope: from the isometric view only"],
)
P.place("chassis", "lower", CX, CY, 0, parent="body")
P.part(
    "foot",
    "Foot (one piece with the chassis)",
    "foot",
    dict(dia=drw(59.6, "M16", "upper end of the lower part"), h=drw(39.7, "M16", "desk to the shell")),
    look=dict(type="foot"),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="desk",
        solids=[
            dict(cyl=[27.1, 1.2], at=[0, 0, 1.0]),
            dict(
                rz=[
                    [0, 2.1],
                    [22.0, 2.1],
                    [25.9, 5.7],
                    [28.4, 6.4],
                    [29.9, 28.7],
                    [29.4, 28.9],
                    [29.4, 29.3],
                    [30.2, 29.5],
                    [32.3, 38.4],
                    [33.6, 39.7],
                    [0, 39.7],
                ]
            ),
        ],
    ),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="satin, a fine groove at 29 mm",
    same_as="chassis",
    refs=[("M16", "side outline"), ("REAR", "groove, bevel and pad"), ("MIR3", "whole foot"), ("S1", "seen from below")],
    build=["Revolve.", "Part of the chassis: kept apart so that its place can be set."],
)
P.part(
    "foot_pad",
    "Pad under the foot (cushion)",
    "foot",
    dict(dia=drw(20.0, "M16", "F136 rear"), h=drw(1.1, "M16", "F136 rear")),
    look=dict(type="foot"),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="desk",
        solids=[dict(cyl=[20.0, 1.3], bevel=0.3), dict(cyl=[4.0, 3], at=[0, 0, -1], cut=True)],
    ),
    material="rubber (est)",
    colour="#5a5b5d",
    finish="matt",
    maker_part="number 19 of the exterior",
    refs=[("M16", "lowest step"), ("S1", "number 19: ring with a hole"), ("REAR", "lighter strip")],
    build=["Ring stuck under the foot."],
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        drw(x, "M16", "middle in the front and rear drawings"),
        hp(
            y,
            "outline of the foot against circles of the drawn size: front 365, rear 58; the isometric view gives 311 between front and rear",
            4,
        ),
        0,
        parent="lower",
    )
    P.place(
        "foot_pad",
        f"foot_pad_{i + 1}",
        drw(x, "M16", "middle of the foot"),
        hp(y, "middle of the foot", 4),
        0,
        parent=f"foot_{i + 1}",
    )
PLATE = [
    [240.5, 328],
    [90, 328],
    [90, 221],
    [74, 221],
    [64.4, 199],
    [64.4, 113],
    [74, 113],
    [74, 93.5],
    [239.6, 93.5],
    [239.6, 114.5],
    [254, 114.5],
    [254, 190.5],
    [240.5, 195.6],
]
c0 = (159.2, 210.7)
P.part(
    "bottom_plate",
    "Bottom plate",
    "other",
    dict(w=est(189.6, ISO, 5), d=est(251, ISO + ", with the screw tabs", 5), h=est(1.0, "sheet steel", 0.3)),
    look=dict(type="plate"),
    material="sheet steel",
    colour="#a9adb0",
    finish="matt zinc plated (est)",
    maker_part="DNH3118",
    refs=[("S1", "number 23: the plate on its own")],
    profile=dict(
        kind="shell",
        c="est",
        src="S1",
        tol=5,
        base="z 3.2",
        solids=[
            dict(xy=[[round(x - c0[0], 2), round(y - c0[1], 2)] for x, y in PLATE], h=1.0),
            *[
                dict(box=[14, 12, 1.0], at=[round(x - c0[0], 2), round(y - c0[1], 2), 0.1], r=1.5)
                for x, y in ((204.9, 331), (106.2, 331), (232.4, 90.5), (80.2, 90.5))
            ],
            *[
                dict(cyl=[d, 4], at=[round(x - c0[0], 2), round(y - c0[1], 2), 0], cut=True)
                for x, y, d in ((220.3, 203.9, 18), (189.9, 110.5, 18), (103.9, 204, 18), (131.1, 193.4, 13))
            ],
            *[
                dict(cyl=[d + 2, 0.8], at=[round(x - c0[0], 2), round(y - c0[1], 2), 3.2])
                for x, y, d in ((220.3, 203.9, 18), (189.9, 110.5, 18), (103.9, 204, 18), (131.1, 193.4, 13))
            ],
            *[
                dict(box=[w, d, 0.8], at=[round(x - c0[0], 2), round(y - c0[1], 2), -0.7], r=5)
                for x, y, w, d in ((209.4, 174.2, 20, 13), (168.7, 142.8, 28, 22))
            ],
        ],
    ),
    detail=[
        "Screw tabs on the front, rear and low side.",
        "Four round wells round the screws of the drive.",
        "Two pressed fields.",
    ],
    build=["Sheet of 1 mm to the outline, wells pressed 3 mm in."],
    unknown=["places to better than 5 mm", "colour: no photo of the underside"],
)
P.place(
    "bottom_plate",
    "bottom_plate",
    est(c0[0], ISO, 5),
    est(c0[1], ISO, 5),
    drw(3.2, "M16", "lowest line between the feet is 3.0", 0.4),
    parent="lower",
)
P.part(
    "screw_plate",
    "Screw of the bottom plate and shell",
    "screw",
    dict(dia=est(5.6, "pan head M3", 0.4), h=est(1.8, "pan head M3", 0.4)),
    look=dict(type="screw", style="cross"),
    colour="#a9aaac",
    material="steel",
    maker_part="BBZ30P060FTB",
    refs=[("S1", "numbers 41 to 43")],
)
for i, (x, y) in enumerate(((204.9, 333), (106.2, 333), (80.2, 89.0), (232.4, 89.0))):
    P.place(
        "screw_plate",
        f"screw_plate_{i + 1}",
        est(x, ISO, 5),
        est(y, ISO, 5),
        3.25,
        axis=(0, 0, -1),
        rot=17 * i,
        parent="bottom_plate",
    )
for i, (x, y) in enumerate(((311, 392), (9, 392), (311, 29), (9, 29))):
    P.place(
        "screw_plate",
        f"screw_shell_{i + 1}",
        est(x, ISO, 5),
        est(y, ISO, 5),
        39.7,
        axis=(0, 0, -1),
        rot=23 * i,
        parent="lower",
        note="holds the shell; the front pair is seen in the mirror image of a maker picture",
    )
P.place(
    "screw_plate",
    "screw_nose",
    photo(162, "MIRR", "a little right of the middle of the pocket", 3),
    est(393, "in the pocket of the front slope", 3),
    29.6,
    axis=(0, 0, -1),
    parent="lower",
)
P.part(
    "eject_pin",
    "Disc force eject pin",
    "other",
    dict(w=est(50.0, ISO, 6), d=est(9.0, ISO, 3), h=est(1.6, "bent wire", 0.5)),
    look=dict(type="tool"),
    material="steel wire (est)",
    colour="#8a8b8d",
    maker_part="DEX1023",
    refs=[("S1", "number 36: wire bent to a loop")],
    profile=dict(
        kind="shell",
        c="est",
        src="S1",
        tol=4,
        base="floor of its groove",
        solids=[
            dict(cyl=[1.4, 38], at=[-25, 1.5, 0.8], axis=[1, 0, 0], metal=True),
            dict(cyl=[1.4, 12], at=[13, 1.5, 0.8], axis=[0.9, -0.43, 0], metal=True),
            dict(cyl=[1.4, 12], at=[13, 1.5, 0.8], axis=[0.9, 0.43, 0], metal=True),
            dict(cyl=[1.4, 10.4], at=[23.5, -3.7, 0.8], axis=[0, 1, 0], metal=True),
        ],
    ),
    unknown=["its shape to better than 4 mm"],
)
P.place("eject_pin", "eject_pin", est(113, ISO, 5), est(56, ISO, 5), est(2.0, "in its groove in the bottom", 1.5), parent="lower")

# ---- display housing ---------------------------------------------------------------------------------------------------------
WIN = S(156.45, 71.7, 148.7, 75.8)
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(
        w=drw(230.0, "M14", "x 45.0 to 275.0"),
        d=drw(128.3, "M14", "y 0 to the centre panel"),
        h=drw(28.9, "M16", "from 61.6 to 90.5"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#121213",
    finish="gloss black rear wall, satin edges, bright bevel in front",
    maker_part="DNK6266 (shell), DAH2978 (sheet)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="desk",
        solids=shell(
            [
                dict(
                    side=[[0, 67.3], [3.1, 89.6], [3.5, 90.0], [124.9, 90.0], [128.4, 86.9], [128.4, 61.6], [11.5, 61.6]],
                    w=300,
                    within=dict(
                        pts=[[45.4, 61.6], [45.4, 87.5], [47.1, 90.5], [272.9, 90.5], [274.6, 87.5], [274.6, 61.6]], d=900
                    ),
                ),
                dict(box=[148.7, 75.8, 6], at=[156.45, 71.7, 88.5], cut=True),
            ]
        ),
    ),
    detail=[
        "Level slab that stands 3 mm above the deck; its rear end overhangs the shell by 17.5 mm at the lower and 14.3 mm at the upper edge: the rear wall leans about 8 degrees.",
        "Bevel of 3.4 x 3 mm down to the deck at the player.",
        "Underside slopes from z 67.3 at the rear to 61.6 over the sockets.",
    ],
    refs=[
        ("M14", "plan"),
        ("M16", "rear and front outline"),
        ("LEFT", "level face, side wall"),
        ("HERO", "bevel"),
        ("REAR", "rear wall"),
    ],
    build=["Pull the end outline 230 mm wide, bevel both ends.", "Cut the window."],
    unknown=["depth of the LCD below the face: 1.5 +- 0.6 mm", "end of the sloped underside"],
)
P.place("display_housing", "display_housing", CX, CY, 0, parent="body")
P.part(
    "display_sheet",
    "Sheet of the display housing",
    "panel",
    dict(w=drw(223.9, "M14", "F331"), d=drw(120.2, "M14", "F331: y 4.5 to 124.7"), h=est(0.5, "printed sheet", 0.2)),
    look=dict(type="panel"),
    dims=dict(window_w=WIN.w, window_d=WIN.h),
    material="printed sheet",
    colour="#0d0d0e",
    finish="gloss black",
    maker_part="DAH2978",
    refs=[("M14", "outline and window"), ("S3", "the sheet on its own"), ("HERO", "gloss")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.4,
        base=".5 below the face",
        solids=[
            dict(box=[223.9, 120.2, 0.5], r=0.6),
            dict(box=[148.7, 75.8, 4], at=[round(156.45 - 160.05, 2), round(71.7 - 64.6, 2), -1], cut=True),
        ],
    ),
    build=["Sheet with the window; all keys come through it."],
)
P.place(
    "display_sheet",
    "display_sheet",
    None,
    None,
    -0.5,
    on="screen",
    uv=(round(160.05 - 46.9, 2), round(64.6 - SY0, 2)),
    parent="display_housing",
)
P.part(
    "lcd",
    "Display window with the colour LCD",
    "display",
    dict(w=WIN.w, d=WIN.h, h=est(0.6, "thin model of the glass", 0.2)),
    dims=dict(lit_w=photo(131.5, "TOP", "lit field", 1), lit_d=photo(64, "TOP", "lit field", 1)),
    look=dict(type="display", style="lcd"),
    material="glass",
    colour="#0a0b0e",
    finish="black when off, blue and black pages when on",
    maker_part="CWX4352",
    refs=[("M14", "window"), ("TOP", "lit"), ("UTOP", "off")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.4,
        base="floor of the window",
        solids=[dict(box=[148.5, 75.6, 0.6]), dict(box=[131.5, 64.0, 0.05], at=[8.6, 2.9, 0.6], colour="#101a30")],
    ),
)
P.place("lcd", "lcd", None, None, -1.6, on="screen", uv=(round(156.45 - 46.9, 2), round(71.7 - SY0, 2)), parent="display_housing")


def bar_key(id, name, x, y, w0, w1, num, refs):
    a, b = S(x, y, w0), S(x, y, w1)
    w, d, w2, d2 = float(a.w), float(a.h), float(b.w), float(b.h)
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=a.h, h=drw(1.5, "M16", "key top 92.0", 0.2)),
        look=dict(type="button", style="bevelled"),
        light=dict(colour="#f4f4f0", where="dash in the middle"),
        colour="#1a1a1c",
        finish="gloss black, bevelled",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="sheet",
            solids=[
                dict(inset=[[0, 0], [0, 1.0], [round((w - w2) / 2, 2), 1.5]], w=w, d=d, r=1.4),
                dict(box=[4.3, 1.3, 0.06], at=[0, -0.1, 1.5], r=0.3, colour="#f4f4f0", glow=0.8),
            ],
        ),
        refs=refs,
        build=["Cap with a bevel of 1 mm, white lit dash."],
    )
    return a


bar_key(
    "key_mode", "Browse mode key", 106.6, 17.0, 29.7, 27.66, "DAC2936", [("M14", "plan"), ("M16", "height"), ("HERO", "finish")]
)
bar_key("key_device", "Device select key", 63.7, 43.7, 15.2, 13.08, "DAC2937", [("M14", "plan"), ("HERO", "finish")])
for x, t in ((106.6, "BROWSE"), (142.26, "TAG LIST"), (177.91, "INFO"), (213.57, "MENU")):
    P.put("key_mode", f"display.{t.lower().replace(' ', '_')}", S(x, 17.0, 29.7), "display", f"{t} page", on="screen", label=t)
for y, t in ((43.7, "rekordbox"), (57.29, "LINK"), (70.88, "USB"), (84.46, "DISC")):
    P.put("key_device", f"source.{t.lower()}", S(63.7, y, 15.2), "source", f"{t} source", on="screen", label=t)
f = S(244.99, 17.08, 15.13)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(w=f.w, d=f.h, h=hp(1.2, "key top", 0.5)),
    dims=dict(corner_r=4.2, ring_w=18.36, ring_d=11.31),
    look=dict(type="button", style="oval"),
    colour="#1a1a1c",
    finish="satin",
    maker_part="number in the list of the control panel",
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.3,
        base="sheet",
        solids=[
            dict(inset=[[0, 0], [0, 0.1]], w=18.3, d=11.3, r=5.6, colour="#e6e6e6"),
            dict(inset=[[0, 0], [0, 0.16]], w=17.1, d=10.1, r=5.0, colour="#101011"),
            dict(inset=[[0, 0], [0, 0.9], [0.6, 1.2]], w=15.1, d=8.4, r=4.1),
            dict(box=[8.0, 1.05, 0.1], at=[0, 0, 1.2], r=0.5, colour="#3a3a3c"),
        ],
    ),
    refs=[("M14", "plan"), ("TOP", "white ring round the key")],
    build=["Oval cap with a short raised bar; the white ring is print."],
)
P.put("key_back", "display.back", S(244.99, 17.09, 18.36), "display", "BACK", on="screen", label="BACK")


def dome(id, name, x, y, hole, dia, h, num, refs, on=None, lens=None, colour="#1d1d1f"):
    a, b = S(x, y, hole), S(x, y, dia)
    r = float(b.w) / 2
    z0 = 0 if on else -2
    P.part(
        id,
        name,
        "button",
        dict(dia=b.w, h=hp(h, "crown of the key")),
        dims={} if on else dict(opening_dia=a.w),
        look=dict(type="button", style="round", **({"light": lens[1]} if lens else {})),
        colour=colour,
        finish="gloss black, domed",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="sheet" if on else "panel",
            solids=[
                *([dict(cyl=[float(a.w) - 0.1, 0.12], colour="#060607")] if on else []),
                dict(rz=[[0, z0], [r, z0], [r, h - 0.75], [r - 0.35, h - 0.45], [r - 1.0, h - 0.2], [r * 0.5, h - 0.04], [0, h]]),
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
        264.45,
        16.95,
        9.38,
        8.26,
        1.4,
        "DAC2480 (est)",
        [("M14", "plan"), ("HERO", "dome")],
        on="screen",
    ),
    "display",
    "TAG TRACK / REMOVE",
    on="screen",
    label="TAG TRACK",
)
f = dome(
    "key_display",
    "Small round key of the display housing",
    63.65,
    100.08,
    8.38,
    6.37,
    1.3,
    "DAC2483",
    [("M14", "plan"), ("HERO", "dome")],
    on="screen",
)
P.put("key_display", "display.time_mode", f, "display", "TIME MODE / AUTO CUE", on="screen", label="TIME")
P.put("key_display", "display.quantize", S(63.65, 115.42, 8.38), "display", "QUANTIZE", on="screen", label="QUANTIZE")
BX, BY, bh = 253.96, 59.85, 13.7
P.part(
    "browse_ring",
    "Dished ring round the browse dial",
    "ring",
    dict(dia=S(BX, BY, 29.26).w, h=drw(1.0, "M16", "top at 91.5", 0.2)),
    look=dict(type="ring"),
    colour="#0f0f10",
    finish="gloss black",
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.3,
        base="sheet",
        solids=[dict(rz=[[10.6, 0], [14.6, 0], [14.6, 0.6], [14.1, 1.0], [13.4, 1.0], [11.4, 0.35], [10.6, 0.3], [10.6, 0]])],
    ),
    refs=[("M14", "circles 29.26 and 22.85"), ("M16", "side"), ("HERO", "dish")],
)
P.place("browse_ring", "browse_ring", S(BX, BY, 29.26).x, S(BX, BY, 29.26).y, 0, on="screen", parent="display_sheet")
P.part(
    "browse_dial",
    "Browse dial (rotary selector)",
    "encoder",
    dict(dia=S(BX, BY, 18.67).w, h=drw(bh, "M16", "top at 104.2", 0.2), top_dia=S(BX, BY, 14.3).w),
    look=dict(type="encoder", style="push", cap_color="#8e8f91", body_color="#141415"),
    colour="#17171a",
    finish="spun aluminium cap in a black grip with scallops",
    maker_part="DAA1259",
    motion=dict(kind="rotate+press", axis="z", detents=est(24, "usual encoder", 12)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="sheet",
        solids=[
            dict(rz=[[0, 0], [9.33, 0], [9.0, 12.2], [8.1, 13.5], [0, 13.5]]),
            *[
                dict(
                    cyl=[3.6, bh + 1],
                    at=[round(10.1 * math.sin(math.radians(a)), 2), round(-10.1 * math.cos(math.radians(a)), 2), 1.2],
                    cut=True,
                )
                for a in range(15, 360, 30)
            ],
            dict(rz=[[0, 13.4], [7.15, 13.4], [7.15, 13.55], [6.7, 13.7], [0, 13.45]], colour="#8e8f91", metal=True),
        ],
    ),
    refs=[("M14", "circles 18.67 and 14.3, twelve scallops"), ("M16", "side outline"), ("HERO", "spun cap")],
)
P.put("browse_dial", "display.browse_dial", S(BX, BY, 18.67), "display", "Rotary selector (turn, push = enter)", on="screen")

# ---- jog ------------------------------------------------------------------------------------------------------------------------
JX, JY = 160.1, 257.75
cone = lambda r: (102.2 - r) * 14.94 / 15.15  # height above the panel of the ring's 44.6 degree flank
P.part(
    "jog_ring",
    "Jog dial ring with finger dimples",
    "jog",
    dict(dia=drw(204.4, "M16", "flank carried down to the panel"), h=drw(15.1, "M16", "panel to rim at 102.6")),
    dims=dict(dimples=24, dimple_dia=S(160.07, 352.64, 17.16).w, top_dia=drw(173.5, "M16", "F188 top")),
    look=dict(type="jog_ring", dot_color="#2a2a2b"),
    material="ABS (est)",
    colour="#2b2b2d",
    finish="black, satin",
    maker_part="DNK5357 (jog dial A), DNK4068 (jog B)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="panel",
        solids=[
            dict(rz=[[86.4, 0], [102.2, 0], [102.2, 0.6], [87.4, 14.6], [86.75, 15.1], [86.4, 15.1], [86.4, 0]]),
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
            for r, a in ((89.7, 5.9), (94.75, 7.45), (99.9, 9.1))
        ],
    ),
    detail=[
        "24 round dimples of 17.2 mm, 1.5 mm deep (est), one every 15 degrees.",
        "Three small round knobs between each two dimples.",
    ],
    refs=[("M14", "dimples and dots"), ("M16", "side outline"), ("HERO", "dimples")],
    build=["Revolve the flank.", "Cut 24 balls.", "Set 72 domes."],
    unknown=["depth of the dimples: 1.5 +- 0.5 mm"],
)
P.part(
    "jog_plate",
    "Jog plate",
    "platter",
    dict(dia=drw(170.6, "M16", "F266"), h=drw(18.1, "M16", "panel to plate top at 105.6")),
    dims=dict(window_dia=S(160.15, 257.75, 80.37).w),
    look=dict(type="jog", cap_color="#8d8d8c"),
    material="aluminium",
    colour="#8d8d8c",
    finish="fine blasted, black bevelled rim",
    maker_part="DAH2839",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.2,
        base="panel",
        solids=[
            dict(rz=[[40.2, 10], [83.6, 10], [83.6, 18.1], [40.2, 18.1], [40.2, 10]], colour="#8d8d8c", metal=True),
            dict(
                rz=[[83.6, 10], [85.9, 10], [85.9, 15.1], [85.3, 16.8], [83.9, 18.1], [83.6, 18.1], [83.6, 10]], colour="#19191b"
            ),
        ],
    ),
    motion=dict(kind="rotate+press", axis="z", range_deg=360),
    refs=[("M14", "circles"), ("M16", "side outline"), ("TOP", "colour"), ("HERO", "black rim")],
    build=["Disc with a black bevelled rim."],
)
P.part(
    "jog_display",
    "Jog display window",
    "display",
    dict(dia=S(160.15, 257.75, 80.37).w, h=est(1.0, "clear cover", 0.4)),
    look=dict(type="display", style="round"),
    material="clear plate over a round display",
    colour="#060607",
    finish="gloss black",
    maker_part="DAH2609",
    refs=[("M14", "circle 80.4"), ("TOP", "glowing segments"), ("UTOP", "off")],
)
P.part(
    "jog_well",
    "Bezel round the jog",
    "bezel",
    dict(dia=drw(215.7, "M14", "F137"), h=est(4.25, "step down to the ring", 1)),
    look=dict(type="bezel"),
    colour="#1f2022",
    finish="satin, bright edge",
    profile=dict(
        kind="revolve",
        rz=[[102.7, 0], [107.8, 0], [107.8, 4.0], [107.4, 4.25], [104.0, 4.0], [102.9, 1.5], [102.7, 0]],
        base="4 below the panel",
        c="drw",
        src="M14",
        tol=0.5,
    ),
    refs=[("M14", "circles 205.3, 208 and 215.7"), ("HERO", "bright edge")],
    unknown=["depth of the step"],
)
c_ = lambda: (drw(JX, "M14", "F137"), drw(JY, "M14", "F137"))
P.place("jog_well", "jog_well", *c_(), H - 4.0, parent="body")
P.put("jog_ring", "deck.jog_ring", c_(), "deck", "Jog dial, ring")
P.put("jog_plate", "deck.jog", c_(), "deck", "Jog dial, touch plate")
P.place("jog_display", "jog_display", *c_(), H + 17.0, parent="deck.jog")


# ---- keys -----------------------------------------------------------------------------------------------------------------------
def round_key(
    id,
    name,
    x,
    y,
    dia,
    h,
    num,
    refs,
    colour="#232325",
    finish="satin",
    hole=None,
    lens=None,
    light=None,
    dish=0.0,
    metal=False,
    solids=None,
    **k,
):
    f = S(x, y, dia)
    r = float(f.w) / 2
    base = [dict(rz=[[0, -2], [r, -2], [r, h - 0.5], [r - 0.5, h - 0.05], [r - 0.9, h], [0, h - dish]])] + (solids or [])
    if lens:
        base.append(dict(cyl=[lens[0], 0.1], at=[0, 0, h - dish - 0.03], colour=lens[1], glow=1.0))
    P.part(
        id,
        name,
        "button",
        dict(dia=f.w, h=hp(h, "key top")),
        dims=dict(opening_dia=S(x, y, hole).w if hole else round(2 * r + 0.5, 2)),
        look=dict(type="button", style="round", **({"light": lens[1]} if lens else {})),
        colour=colour,
        finish=finish,
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        light=light,
        material="metal look on ABS" if metal else None,
        profile=dict(kind="shell", c="drw", src="M14", tol=0.3, base="panel", solids=base),
        refs=refs,
        **k,
    )


def big_key(id, name, y, light):
    f = S(23.0, y, 28.95)
    P.part(
        id,
        name,
        "button",
        dict(dia=f.w, h=hp(1.6, "cap top 89.0", 0.3)),
        dims=dict(opening_dia=34.6, top_dia=S(23.0, y, 26.32, tol=0.9).w),
        look=dict(type="button", style="transport", light=light),
        light=dict(colour=light, where="word or sign in the cap"),
        material="metal look on ABS",
        colour="#1b1b1d",
        finish="spun black, lit sign",
        maker_part="DAC2596",
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="panel",
            solids=[
                dict(rz=[[0, -2], [14.45, -2], [14.45, 0.9], [13.15, 1.5], [12.9, 1.6], [0, 1.45]], colour="#1b1b1d", metal=True),
                dict(rz=[[14.9, -2.6], [17.25, -2.6], [17.25, 0.05], [16.9, 0.05], [14.9, -1.4], [14.9, -2.6]], colour="#0a0a0b"),
            ],
        ),
        detail=["Black groove round the cap; the white ring of 35.1 mm on the panel is print."],
        refs=[("M14", "circles"), ("HERO", "heights, spun face"), ("URIGHT", "off")],
        build=["Revolve cap and groove.", "Turned lines from the middle."],
    )


big_key("key_play", "PLAY / PAUSE key", 361.98, "#d6f03c")
big_key("key_cue", "CUE key", 317.84, "#ffb52e")
P.put("key_play", "deck.play", S(23.0, 361.98, 28.95), "transport", "Play / pause", label="PLAY / PAUSE")
P.put("key_cue", "deck.cue", S(23.0, 317.84, 28.95), "transport", "Cue", label="CUE")
WL = S(23.17, 253.31, 32.95)
P.part(
    "pair_well",
    "Recess round a pair of search keys",
    "bezel",
    dict(w=WL.w, d=WL.h, h=est(1.2, "shallow groove", 0.4)),
    dims=dict(opening_w=WL.w, opening_d=WL.h, opening_corner_r=8.0),
    look=dict(type="bezel"),
    colour="#141415",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.4,
        base="0.9 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [0.3, 0.9]], w=32.85, d=15.95, r=7.95),
            dict(cyl=[13.9, 6], at=[-8.5, 0, -2], cut=True),
            dict(cyl=[13.9, 6], at=[8.5, 0, -2], cut=True),
        ],
    ),
    refs=[("M14", "outline"), ("HERO", "edge")],
)
round_key(
    "key_search",
    "Search key",
    14.51,
    253.31,
    12.47,
    1.6,
    "DAC2495",
    [("M14", "circles"), ("HERO", "spun face and height")],
    colour="#1b1b1d",
    finish="spun black",
    metal=True,
    hole=13.89,
)
for y, n, i in ((253.31, "Track search", "track"), (278.81, "Search", "search")):
    P.place("pair_well", f"pair_well_{i}", S(23.17, y, 32.95).x, S(23.17, y, 32.95).y, H - 0.9, parent="body")
    for x, s, t in ((14.51, "back", "back"), (31.5, "fwd", "forward")):
        P.put("key_search", f"transport.{i}_{s}", S(x, y, 13.89), "transport", f"{n} {t}", label="SEARCH")
for id, n, y in (("key_divide", "BEAT DIVIDE key", 87.68),):
    f = S(23.0, y, 9.94)
    P.part(
        id,
        n,
        "button",
        dict(dia=S(23.0, y, 12.36).w, h=hp(1.0, "key top 88.3", 0.4)),
        dims=dict(opening_dia=12.5, cap_dia=f.w),
        look=dict(type="button", style="round"),
        light=dict(colour="#ff8a1a", where="ring round the cap and the figures"),
        colour="#19191b",
        finish="satin black cap in a clear ring, lit orange",
        maker_part="DAC2940",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=[("M14", "circles 12.4 and 9.9"), ("CDIV", "lit ring"), ("HERO", "height")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="panel",
            solids=[
                dict(rz=[[4.8, -2], [6.0, -2], [6.0, 0.3], [5.0, 0.75], [4.8, 0.75], [4.8, -2]], colour="#ff8a1a", glow=0.8),
                dict(rz=[[0, -2], [4.95, -2], [4.95, 0.7], [4.6, 0.95], [0, 1.0]]),
            ],
        ),
        build=["Black cap, clear ring round it."],
    )
for y, t in ((87.68, "3/4"), (107.81, "1/3"), (127.64, "1/2"), (147.81, "1/4"), (167.8, "1/8")):
    P.put("key_divide", f"beat_divide.{t.replace('/', '_')}", S(23.0, y, 12.36), "beat_divide", f"Beat divide {t}", label=t)
round_key(
    "key_loop",
    "Loop IN / OUT key",
    59.01,
    142.93,
    13.87,
    1.4,
    "DAC2470",
    [("M14", "circles"), ("CDIV", "lit"), ("UTOP", "off")],
    colour="#f0c36a",
    finish="clear cap, frosted, lit amber",
    hole=15.95,
    light=dict(colour="#ffd27a", where="whole cap"),
    solids=[dict(rz=[[7.05, -2], [7.9, -2], [7.9, 0.1], [7.5, 0.3], [7.05, 0.1], [7.05, -2]], colour="#17171a")],
)
round_key(
    "key_reloop",
    "RELOOP / EXIT key",
    115.03,
    142.81,
    8.35,
    1.0,
    "DAC2471 (est)",
    [("M14", "circles"), ("HERO", "cone and amber lens")],
    hole=14.97,
    lens=(2.6, "#ffc040"),
    solids=[dict(rz=[[4.7, -2.6], [7.4, -0.5], [7.45, 0.1], [6.9, 0.3], [4.7, -1.5], [4.7, -2.6]], colour="#1a1a1c")],
)
P.put("key_loop", "loop.in", S(59.01, 142.93, 15.95), "loop", "Loop in / cue / in adjust", label="IN / CUE")
P.put("key_loop", "loop.out", S(84.67, 142.93, 15.95), "loop", "Loop out / out adjust", label="OUT")
P.put("key_reloop", "loop.reloop", S(115.03, 142.81, 14.97), "loop", "Reloop / exit", label="RELOOP/EXIT")
A4 = dome(
    "key_small",
    "Small round key",
    58.9,
    167.81,
    9.29,
    8.24,
    1.6,
    "DAC2946 (4 beat loop), DAC2945 (call)",
    [("M14", "circles"), ("HERO", "dome")],
)
AS = dome(
    "key_slip",
    "SLIP key with a red lens",
    58.97,
    187.31,
    9.29,
    8.24,
    1.6,
    "DAC2943 (est)",
    [("M14", "circles"), ("HERO", "red lens")],
    lens=(2.6, "#ff4a2a"),
)
P.put("key_small", "loop.beat4", A4, "loop", "4-BEAT LOOP / loop cutter", label="4-BEAT LOOP")
P.put("key_slip", "loop.slip", AS, "loop", "SLIP", label="SLIP")
for x, i, n, l in (
    (207.46, "call_back", "Cue / loop call back, loop 1/2X", "CALL"),
    (225.51, "call_fwd", "Cue / loop call forward, loop 2X", "CALL"),
):
    P.put("key_small", f"cue_loop.{i}", S(x, 142.85, 9.13), "cue_loop", n, label=l)
P.put(
    "key_memory",
    "cue_loop.memory",
    dome("key_memory", "MEMORY key", 265.0, 142.8, 9.02, 7.11, 1.5, "DAC2945 (est)", [("M14", "circles"), ("HERO", "dome")]),
    "cue_loop",
    "Cue / loop memory",
    label="MEMORY",
)
round_key(
    "key_delete",
    "DELETE key",
    247.0,
    142.76,
    7.44,
    0.4,
    "DAC2467 (est)",
    [("M14", "circles"), ("HERO", "cone")],
    hole=13.17,
    solids=[dict(rz=[[4.2, -2.4], [6.5, -0.4], [6.55, 0.1], [6.1, 0.3], [4.2, -1.3], [4.2, -2.4]], colour="#1a1a1c")],
)
P.put("key_delete", "cue_loop.delete", S(247.0, 142.95, 13.17), "cue_loop", "Cue / loop delete", label="DELETE")
P.put(
    "key_range",
    "tempo.range",
    dome(
        "key_range", "TEMPO range key", 297.02, 214.66, 10.16, 8.13, 1.6, "DAC2942", [("M14", "circles"), ("CSYNC", "black dome")]
    ),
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
        297.11,
        238.81,
        10.45,
        8.58,
        1.7,
        "DAC2942",
        [("M14", "circles"), ("HERO", "red lens")],
        lens=(3.08, "#ff4a3a"),
    ),
    "tempo",
    "MASTER TEMPO",
    label="MASTER",
)
for id, n, x, y, c, ct in (
    ("key_sync", "BEAT SYNC key", 287.26, 186.63, "#dfe9ff", "white"),
    ("key_master", "BEAT SYNC MASTER key", 307.01, 186.81, "#ff8a1a", "orange"),
):
    P.part(
        id,
        n,
        "button",
        dict(dia=S(x, y, 12.89).w, h=hp(1.3, "key top 88.8", 0.4)),
        dims=dict(opening_dia=S(x, y, 14.16).w, cap_dia=S(x, y, 11.39).w),
        look=dict(type="button", style="round"),
        light=dict(colour=c, where="ring round the cap and the word"),
        colour="#141415",
        finish=f"satin black cap in a clear ring, lit {ct}",
        maker_part="DAC2934",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=[("M14", "circles"), ("CSYNC", "close up"), ("HERO", "height")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="panel",
            solids=[
                dict(rz=[[5.5, -2], [6.45, -2], [6.45, 0.3], [5.95, 1.0], [5.5, 1.05], [5.5, -2]], colour=c, glow=0.8),
                dict(rz=[[0, -2], [5.7, -2], [5.7, 1.05], [5.3, 1.3], [0, 1.3]]),
            ],
        ),
        build=["Black cap, clear ring round it."],
    )
f = S(297.13, 186.72, 35.96)
P.part(
    "sync_well",
    "Recess round SYNC and MASTER",
    "bezel",
    dict(w=f.w, d=f.h, h=est(0.9, "shallow groove", 0.4)),
    dims=dict(opening_w=f.w, opening_d=f.h, opening_corner_r=8.1),
    look=dict(type="bezel"),
    colour="#19191b",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.4,
        base="0.9 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.75], [0.3, 0.85]], w=35.85, d=16.3, r=8.1),
            dict(cyl=[14.2, 6], at=[-9.87, 0, -2], cut=True),
            dict(cyl=[14.2, 6], at=[9.88, 0, -2], cut=True),
        ],
    ),
    refs=[("M14", "outline"), ("CSYNC", "shallow recess")],
)
P.place("sync_well", "sync_well", f.x, f.y, H - 0.9, parent="body")
P.put("key_sync", "sync.sync", S(287.26, 186.63, 14.16), "sync", "BEAT SYNC", label="SYNC")
P.put("key_master", "sync.master", S(307.01, 186.81, 14.16), "sync", "SYNC MASTER", label="MASTER")
f = S(22.92, 62.18, 11.3)
round_key(
    "key_usb_stop",
    "USB STOP key",
    22.92,
    62.18,
    7.2,
    1.0,
    "DAC2477 (est)",
    [("M14", "circles"), ("HERO", "black ring")],
    hole=11.3,
    solids=[dict(rz=[[4.15, -2], [5.6, -2], [5.6, 0.1], [5.1, 0.5], [4.4, 0.5], [4.15, 0.2], [4.15, -2]], colour="#1c1c1e")],
)
P.put("key_usb_stop", "media.usb_stop", f, "media", "USB STOP", label="STOP")
EG = S(297.01, 59.71, 23.12)
P.part(
    "eject_guard",
    "Guard ring of the eject key",
    "ring",
    dict(dia=EG.w, h=drw(2.1, "M16", "crown at 89.6", 0.2)),
    dims=dict(opening_dia=23.0),
    look=dict(type="ring"),
    colour="#19191b",
    finish="satin black",
    maker_part="DNK3958 (est)",
    profile=dict(
        kind="revolve",
        rz=[[7.95, -2.5], [11.55, -2.5], [11.55, 0.1], [10.75, 2.1], [10.1, 2.1], [7.95, -0.6], [7.95, -2.5]],
        base="panel",
        c="drw",
        src="M14",
        tol=0.4,
    ),
    refs=[("M14", "circles 23.1 and 15.7"), ("M16", "side outline"), ("HERO", "cone")],
)
P.place("eject_guard", "eject_guard", EG.x, EG.y, H, parent="body")
round_key(
    "key_eject",
    "DISC EJECT key",
    297.02,
    59.76,
    12.33,
    -0.6,
    "DAC2943",
    [("M14", "circles"), ("HERO", "lit ring and sign")],
    hole=15.66,
    light=dict(colour="#d9f04a", where="ring round the key and the sign"),
    solids=[dict(rz=[[6.2, -2.4], [7.7, -2.4], [7.7, -1.0], [6.2, -0.8], [6.2, -2.4]], colour="#d9f04a", glow=0.8)],
)
P.put("key_eject", "media.eject", S(296.9, 59.6, 15.66), "media", "DISC EJECT", label="DISC EJECT")


# lit keys in a well: DIRECTION REV and JOG MODE VINYL
def lit_key(id, name, x, y, h, num, c, face, t):
    B, K = S(x, y, 22.5), S(x, y, 15.3)
    P.part(
        f"{id}_well",
        f"Well of the {t} key",
        "bezel",
        dict(w=B.w, d=B.h, h=est(2.6, "depth shown round the key", 1)),
        dims=dict(opening_w=B.w, opening_d=B.h, opening_corner_r=2.7),
        look=dict(type="bezel"),
        colour="#0e0e0f",
        finish="satin black",
        refs=[("M14", "outline"), ("HERO", "dark well")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.3,
            base="2.6 below the panel",
            solids=[
                dict(box=[float(B.w) - 0.1, float(B.h) - 0.1, 0.5], r=2.6),
                dict(inset=[[0, 0], [0, 2.4], [0.3, 2.6]], w=float(B.w) - 0.1, d=float(B.h) - 0.1, r=2.6),
                dict(box=[20.4, 12.2, 5], at=[0, 0, 0.5], r=1.9, cut=True),
            ],
        ),
    )
    P.place(f"{id}_well", f"{id}_well", B.x, B.y, H - 2.6, parent="body")
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(18.6, "M14", "between the two drawn outlines", 1),
            d=drw(10.9, "M14", "between the two drawn outlines", 1),
            h=hp(h, "key top against the panel", 0.5),
        ),
        dims=dict(top_w=K.w, top_d=K.h),
        look=dict(type="button", style="lit"),
        light=dict(colour=c, where="whole key"),
        colour=c,
        finish="clear, frosted, lit",
        maker_part=num,
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        refs=[("M14", "plan"), ("HERO", "height and slope of the sides"), ("TOP", "lit"), ("ULEFT", "off")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M14",
            tol=0.5,
            base="panel",
            solids=[
                dict(inset=[[0, -2.05], [0, round(h - 1.5, 2)], [1.6, h]], w=18.6, d=10.9, r=1.2, colour=c, glow=0.7),
                dict(box=[15.0, 8.9, 0.05], at=[0, 0, h], r=0.8, colour=face, glow=0.35),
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


lit_key("key_rev", "DIRECTION REV key", 22.96, 217.23, 0.4, "DAC2938", "#ff6a4a", "#ff8a6a", "DIRECTION")
lit_key("key_vinyl", "JOG MODE VINYL key", 297.0, 151.75, 0.1, "DAC2939", "#2f7dff", "#123a9a", "JOG MODE")

# knob
KX, KY = 296.93, 114.79
flute = [
    [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
    for i in range(18)
    for a, r in ((20 * i - 5.5, 6.85), (20 * i - 3, 6.3), (20 * i + 3, 6.3), (20 * i + 5.5, 6.85))
]
P.part(
    "knob_vinyl",
    "VINYL SPEED ADJUST knob",
    "knob",
    dict(dia=S(KX, KY, 14.24).w, h=drw(15.0, "M16", "top at 102.5"), top_dia=S(KX, KY, 11.2).w),
    dims=dict(pointer_w=drw(1.1, "M14", "F135"), flutes=18),
    look=dict(type="knob", style="pointer", cap_color="#2b2b2d", body_color="#232325"),
    material="soft touch plastic",
    colour="#262628",
    finish="matt, white pointer over the edge",
    maker_part="DAA1303",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M14", "ticks", 8)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="panel",
        solids=[
            dict(cyl=[14.24, 2.1], bevel=0.4),
            dict(xy=flute, h=12.0, at=[0, 0, 2.0]),
            dict(rz=[[0, 13.9], [6.1, 13.9], [5.65, 14.7], [5.1, 15.0], [0, 15.0]]),
            dict(box=[1.1, 6.6, 0.12], at=[0, -2.95, 14.95], colour="#f2f2f2", r=0.3),
            dict(box=[1.1, 0.2, 11], at=[0, -6.82, 3.6], colour="#f2f2f2"),
        ],
    ),
    refs=[("M14", "circles and pointer"), ("M16", "side outline"), ("HERO", "flutes")],
    build=["Skirt, 18 flutes, bevelled top.", "White pointer over top and side."],
    mount="push fit on a D shaft (est)",
)
P.put(
    "knob_vinyl", "jog_mode.vinyl_speed", S(KX, KY, 14.24), "jog_mode", "Vinyl speed adjust TOUCH / RELEASE", label="SPEED ADJUST"
)

# tempo slider
Y0, Y1, SX, SY = 266.9, 366.8, 297.0, 316.75
TS = S(296.97, 316.71, 22.13)
P.part(
    "tempo_sheet",
    "Slide sheet of the tempo slider",
    "bezel",
    dict(w=TS.w, d=TS.h, h=est(1.0, "floor sheet and rim", 0.3)),
    dims=dict(opening_w=TS.w, opening_d=TS.h, opening_corner_r=1.5),
    look=dict(type="bezel"),
    colour="#2c2c2e",
    finish="matt dark grey, white scale",
    maker_part="DAH2404",
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.3,
        base="3.4 below the panel",
        solids=[dict(box=[22.05, 125.7, 0.6], r=1.4), dict(box=[2.0, 106.4, 4], at=[0, 0, -1], r=1.0, cut=True)],
    ),
    refs=[("M14", "outline, slot 2 x 106.4 mm"), ("HERO", "recess with a rounded edge")],
    unknown=["depth of the bay to better than 0.6 mm: 2.8 mm as on the CDJ-2000NXS (same sheet DAH2404)"],
)
P.place("tempo_sheet", "tempo_sheet", TS.x, TS.y, H - 3.4, parent="body")
C = S(297.01, 316.81, 18.0, 20.0)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=C.w, d=C.h, h=drw(9.2, "M16", "ridge at 96.7", 0.3), color="#2b2b2d", line=True, line_color="#f2f2f2")),
    dims=dict(ridge_d=drw(6.57, "M14", "F582 to F583")),
    look=dict(type="pitch_fader"),
    colour="#2b2b2d",
    finish="gloss black, white line",
    maker_part="DNK5981",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "M14", "scale from 266.9 to 366.8")),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="panel",
        solids=[
            dict(
                side=[
                    [-10, 0],
                    [-10, 8.8],
                    [-9.2, 9.2],
                    [-6.0, 7.8],
                    [-3.5, 5.2],
                    [-2.2, 4.6],
                    [2.2, 4.6],
                    [3.5, 5.2],
                    [6.0, 7.6],
                    [9.2, 8.8],
                    [10, 8.2],
                    [10, 0],
                ],
                w=18.0,
                round=0.4,
            ),
            dict(box=[17.0, 1.0, 0.1], at=[0, 0, 4.56], colour="#f2f2f2"),
            dict(box=[1.6, 8, 6], at=[0, 0, -6]),
        ],
    ),
    refs=[("M14", "plan"), ("M16", "front outline"), ("HERO", "dish with the white line in the middle")],
    build=["Two ridges with a dish between; white line in the dish."],
    unknown=["depth of the dish: 4 to 5 mm"],
)
P.put(
    "tempo_cap",
    "tempo.slider",
    C,
    "tempo",
    "TEMPO slider",
    slot=dict(x=297.0, y0=263.6, y1=370.0, w=2.0),
    scale=dict(x0=288.6, x1=305.4, y0=Y0, y1=Y1, ticks=51, major_every=5),
    label="TEMPO",
)

# USB, lamps
U = S(23.03, 37.54, 20.0)
P.part(
    "usb_cover",
    "Cover of the top USB socket",
    "other",
    dict(w=S(23.02, 35.62, 18.74).w, d=S(23.02, 35.62, 18.74).h, h=drw(2.4, "M16", "grip at 89.9", 0.3)),
    dims=dict(opening_w=U.w, opening_d=U.h, opening_corner_r=0.8),
    look=dict(type="cover"),
    colour="#303032",
    finish="matt",
    maker_part="DNK6041",
    motion=dict(kind="slide", axis="y", travel_mm=est(12, "opens the socket", 4)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M14",
        tol=0.4,
        base="1.6 below the panel",
        solids=[
            dict(box=[19.9, 18.0, 0.6], at=[0, 0, 0], r=0.7, colour="#0d0d0e"),
            dict(inset=[[0, 0.5], [0, 1.5], [0.3, 1.8]], w=18.7, d=13.0, r=1.6, at=[0, -1.9, 0]),
            dict(
                rz=[[0, 1.7], [6.0, 1.7], [5.4, 3.4], [4.2, 4.0], [0, 4.0]],
                at=[0, 4.6, 0],
                within=dict(box=[14, 4.2, 6], at=[0, 2.6, 0]),
            ),
        ],
    ),
    refs=[("M14", "plan with the half round grip"), ("M16", "grip"), ("HERO", "closed")],
)
P.put("usb_cover", "media.usb", U, "media", "USB socket (type A) under its cover", z_base=H - 1.6, label="USB")
for id, n, y, c in (("led_usb", "USB lamp", 49.8, "#ff2a2a"), ("led_slip", "SLIP LOOP lamp", 183.32, "#ff3a20")):
    f = S(22.95, y, 4.18)
    P.part(
        id,
        n,
        "led",
        dict(w=f.w, d=f.h, h=est(0.8, "flush lens", 0.3)),
        dims=dict(opening_w=4.3, opening_d=1.8, opening_corner_r=0.4),
        look=dict(type="led"),
        light=dict(colour=c, where="lens"),
        colour=c,
        maker_part="DNK5318",
        refs=[("M14", "plan"), ("TOP", "colour")],
    )
    P.put(
        id,
        "media.usb_lamp" if y < 100 else "beat_divide.slip_loop_lamp",
        f,
        "media" if y < 100 else "beat_divide",
        n,
        z_base=H - 0.75,
    )
P.part(
    "led_standby",
    "STANDBY lamp",
    "led",
    dict(dia=photo(1.4, "TOP", "red dot under the word", 0.3), h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_dia=1.7),
    look=dict(type="led"),
    light=dict(colour="#ff2020", where="lens"),
    colour="#ff2020",
    refs=[("M14", "small circle"), ("TOP", "red dot")],
)
P.put(
    "led_standby",
    "power.standby_lamp",
    (drw(297.2, "M14", "small circle under STANDBY", 0.4), drw(38.4, "M14", "small circle under STANDBY", 0.4)),
    "power",
    "STANDBY lamp",
    z_base=H - 0.75,
    label="STANDBY",
)

# ---- front ----------------------------------------------------------------------------------------------------------------------
SL = F["F142"]
P.part(
    "disc_slot",
    "Disc slot with its lips",
    "other",
    dict(w=drw(121.9, "M16", "x 99.1 to 221.0"), hgt=drw(5.2, "M16", "z 49.5 to 54.7"), protrude=est(0.3, "felt lips", 0.2)),
    dims=dict(depth=est(120, "disc goes in", 20)),
    look=dict(type="slot"),
    colour="#050505",
    finish="black felt lips",
    maker_part="number 25: slot plate behind it",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="floor of the funnel",
        solids=[dict(xy=[[-61, 2.4], [-61, -2.1], [0, -2.7], [61, -2.1], [61, 2.4], [0, 2.7]], h=0.3)],
    ),
    refs=[("M16", "outline"), ("FRONT", "slot")],
)
P.put(
    "disc_slot",
    "front.disc_slot",
    (drw(160.05, "M16", "middle"), drw(52.1, "M16", "line in the middle of the slot")),
    "front",
    "Disc slot",
    face="front",
    face_y=386.0,
)
P.part(
    "eject_hole",
    "Hole for the disc force eject pin",
    "other",
    dict(dia=est(1.6, "as on the CDJ-2000NXS", 0.5), protrude=est(0.15, "dark hole", 0.1)),
    dims=dict(depth=est(40, "pin goes in", 15)),
    look=dict(type="hole"),
    colour="#020202",
    refs=[("M16", "number 2"), ("MIRR", "dark dot over the slot")],
)
P.put(
    "eject_hole",
    "front.force_eject",
    (drw(132.1, "M16", "end of the leader", 0.8), drw(58.7, "M16", "end of the leader", 0.8)),
    "front",
    "Disc force eject hole",
    face="front",
    face_y=388.4,
)

# ---- rear ------------------------------------------------------------------------------------------------------------------------
P.part(
    "screw_rear",
    "Rear screw",
    "screw",
    dict(dia=AW(7.0, "head in its dish", 0.3), h=est(1.6, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#2c2c2e",
    finish="black",
    maker_part="BBZ30P060FTB (est)",
    refs=[("REAR", "heads")],
)
for i, x in enumerate((263.2, 138.0, 57.2)):
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        AW(x, "middle of the head"),
        RW,
        AW(55.2, "middle of the head"),
        face="rear",
        rot=0,
        parent="lower",
    )
P.part(
    "screw_socket",
    "Screw between the sockets",
    "screw",
    dict(dia=AW(6.1, "head", 0.3), h=est(1.6, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#6a6b6d",
    maker_part="PPZ30P080FTB (est)",
    refs=[("REAR", "heads")],
)
for i, x in enumerate((235.65, 207.65)):
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        AW(x, "middle of the head"),
        RW,
        AW(40.0, "middle of the head"),
        face="rear",
        parent="lower",
    )
P.place(
    "screw_socket",
    "screw_ac",
    AW(231.2, "middle of the head"),
    est(YA - 0.1, "wall of the mains recess", 5),
    AW(27.6, "middle of the head", 0.4),
    face="rear",
    parent="lower",
)


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(dia=AW(12.6, "grey collar", 0.4), protrude=est(8.5, "as on the CDJ-2000NXS", 1)),
        look=dict(type="socket", style=id),
        material="nickel plated shell",
        colour="#c2c4c6",
        finish="nickel, coloured core",
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.4,
            base="wall",
            solids=[
                dict(cyl=[14.2, 0.4], colour="#0d0d0e"),
                dict(rz=[[4.3, 0], [6.3, 0], [6.3, 0.9], [5.6, 1.4], [4.3, 1.4], [4.3, 0]], colour="#6d6f78"),
                dict(rz=[[3.75, 0], [4.17, 0], [4.17, 8.3], [3.95, 8.5], [3.75, 8.5], [3.75, 0]], metal=True),
                dict(rz=[[1.7, 0], [3.75, 0], [3.75, 7.6], [1.7, 7.6], [1.7, 0]], colour=colour),
                dict(cyl=[3.2, 4.0], colour="#0a0a0a"),
            ],
        ),
        refs=[("M16", "circles 8.3 and 7.2"), ("REAR", "collar, colours")],
    )


rca("rca_red", "Phono socket, right", "#c41522")
rca("rca_white", "Phono socket, left", "#e6e6e2")
rca("rca_orange", "Digital output socket", "#e0741e")
for id, i, x, n, l, g in (
    ("rca_red", "audio_r", 242.97, "Audio out, right", "R", "AUDIO OUT"),
    ("rca_white", "audio_l", 228.98, "Audio out, left", "L", "AUDIO OUT"),
    ("rca_orange", "digital", 200.98, "Digital out, coaxial", "DIGITAL OUT", None),
):
    P.put(
        id,
        f"rear.{i}",
        ar(S(x, 46.87, 8.33, D=R)),
        "rear",
        n,
        face="rear",
        face_y=YW,
        label=l,
        **(dict(group_label=g) if g else {}),
    )
P.part(
    "jack_control",
    "CONTROL jack 3.5 mm",
    "socket",
    dict(dia=S(214.9, 46.89, 8.72, D=R).w, protrude=est(1.2, "collar", 0.5)),
    look=dict(type="socket", style="jack_35"),
    colour="#141415",
    finish="black",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="wall",
        solids=[
            dict(rz=[[1.8, 0], [4.36, 0], [4.36, 0.8], [3.6, 1.2], [2.9, 1.2], [1.8, 0.7], [1.8, 0]]),
            dict(cyl=[3.6, 0.3], colour="#030303"),
        ],
    ),
    refs=[("M16", "circles"), ("REAR", "finish")],
)
P.put(
    "jack_control",
    "rear.control",
    ar(S(214.9, 46.89, 8.72, D=R)),
    "rear",
    "Control in/out",
    face="rear",
    face_y=YW,
    label="CONTROL",
)
G = S(168.38, 37.11, 20.99, D=R)
P.part(
    "rj45",
    "LINK socket RJ45",
    "socket",
    dict(w=G.w, hgt=G.h, protrude=est(1.0, "frame", 0.5)),
    look=dict(type="socket", style="rj45"),
    standard="rj45-8p8c",
    colour="#101011",
    finish="black frame, metal shell",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[20.9, 17.6, 0.6], r=0.5),
            dict(box=[16.65, 13.5, 1.0], r=0.3, colour="#d4d6d8", metal=True),
            dict(
                xy=[[-6.25, -4.0], [6.25, -4.0], [6.25, 3.2], [3.0, 3.2], [3.0, 5.4], [-3.0, 5.4], [-3.0, 3.2], [-6.25, 3.2]],
                h=1.06,
                colour="#050505",
            ),
            *[dict(box=[0.5, 1.6, 1.12], at=[round(-3.5 + i, 2), -3.0, 0], colour="#b8923a", metal=True) for i in range(8)],
        ],
    ),
    refs=[("M16", "frame"), ("REAR", "shell, contacts")],
)
P.put("rj45", "rear.link", ar(G), "rear", "LINK (LAN)", face="rear", face_y=YW, label="LINK")
f = S(30.1, 56.25, 16.0, D=R)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=f.w, hgt=f.h, protrude=est(0.6, "shell in its frame", 0.5)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel plated shell",
    colour="#b9babc",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="floor of its frame",
        solids=[
            dict(box=[15.8, 15.8, 0.4], r=1.4, colour="#0c0c0d"),
            dict(box=[12.6, 12.6, 1.6], r=0.4, colour="#c9cbcd", metal=True),
            dict(
                xy=[[-4.75, 4.4], [-4.75, -2.3], [-2.7, -4.4], [2.7, -4.4], [4.75, -2.3], [4.75, 4.4]], h=1.66, colour="#0a0a0b"
            ),
            dict(box=[5.6, 3.0, 1.75], at=[0, -0.6, 0], colour="#5a5a5c"),
        ],
    ),
    refs=[("M16", "frame"), ("REAR", "bright frame")],
)
P.put("usb_b", "rear.usb", ar(f), "rear", "USB to a computer", face="rear", face_y=20.0, label="CONTROL")
A = S(231.12, 18.65, 20.71, D=R)
N8 = [
    [8.0, -2.6],
    [8.0, 2.6],
    [6.6, 3.9],
    [2.3, 4.05],
    [1.2, 2.4],
    [-1.2, 2.4],
    [-2.3, 4.05],
    [-8.2, 4.05],
    [-8.2, -4.05],
    [-2.3, -4.05],
    [-1.2, -2.4],
    [1.2, -2.4],
    [2.3, -4.05],
    [6.6, -3.9],
]
P.part(
    "ac_inlet",
    "AC inlet, two pins (IEC C8)",
    "socket",
    dict(w=A.w, hgt=A.h, protrude=est(1.0, "frame", 0.6)),
    look=dict(type="socket", style="iec_c8"),
    colour="#121213",
    finish="black, satin",
    maker_part="board P (AC inlet assembly)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="wall",
        solids=[
            dict(box=[20.6, 12.4, 1.0], r=0.3),
            dict(xy=N8, h=1.05, colour="#030303"),
            *[
                dict(rz=[[0, 0], [1.2, 0], [1.2, 1.2], [0.6, 1.7], [0, 1.8]], at=[x, 0, 0], colour="#d0d1d3", metal=True)
                for x in (-4.3, 4.3)
            ],
        ],
    ),
    refs=[("M16", "outline"), ("REAR", "pins, frame")],
)
P.put("ac_inlet", "rear.ac_in", ar(A), "rear", "AC IN", face="rear", face_y=YA, label="AC IN")
V = S(86.15, 33.52, 7.22, D=R)
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=V.w, hgt=V.h, protrude=est(0.15, "dark hole", 0.1)),
    look=dict(type="slot"),
    standard="kensington-slot",
    colour="#030303",
    refs=[("M16", "slot"), ("REAR", "slot")],
)
P.put("lock_slot", "rear.lock", ar(V), "rear", "Kensington security slot", face="rear", face_y=YW + 3)
E = S(297.21, 52.09, 15.86, D=R)
P.part(
    "power_key",
    "Power key",
    "switch",
    dict(w=E.w, hgt=E.h, protrude=est(1.6, "stands proud of its frame when out", 1)),
    look=dict(type="switch", style="push_latch"),
    colour="#1f1f21",
    finish="satin",
    maker_part="DAC2306",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching mains switch", 1)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="floor of the notch",
        solids=[
            dict(box=[18.7, 14.3, 0.5], r=0.4, colour="#0c0c0d"),
            dict(inset=[[0, 0], [0, 2.8], [0.7, 3.6]], w=15.86, d=11.66, r=1.0),
        ],
    ),
    refs=[("M16", "plan of the key and frame"), ("REAR", "finish")],
)
P.put("power_key", "rear.power", ar(E), "rear", "POWER on / off", face="rear", face_y=20.0)
P.part(
    "power_rib",
    "Rib beside the power key",
    "other",
    dict(w=drw(1.3, "M16", "F280"), d=est(1.6, "stands out", 0.8), h=drw(15.87, "M16", "F280")),
    look=dict(type="block"),
    colour="#1f1f21",
    finish="as the shell",
    same_as="control_panel",
    refs=[("M16", "F280 and F83"), ("REAR", "shadow")],
)
for i, x in enumerate((287.6, 306.8)):
    P.place("power_rib", f"power_rib_{i + 1}", drw(x, "M16", "middle"), 17.2, 44.15, parent="body")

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


def word(t, names=None, near=None, colour=WHITE, src="M14", face="top", dx=0, **k):
    x0, x1, y, s = joined(*(names or [t]), near=near)
    P.text(t, [round(x0, 2), round(y - 0.358 * s, 2), round(x1, 2), round(y + 0.358 * s, 2)], src, face, color=colour, **k)


SC = dict(on="screen", level=0.12)
for t in ("QUANTIZE", "UTILITY", "LINK INFO", "BACK"):
    word(t, **SC)
word("TAG TRACK", **SC)
word("/ REMOVE", **SC)
word("TIME", ("TIM", "E"), (54, 98.5), **SC)
word("MODE", ("M", "ODE"), (53, 101.4), **SC)
word("AUTO", **SC)
word("CUE", near=(72.8, 101.5), **SC)
for t in (
    "PLAY / PAUSE",
    "BEAT DIVIDE",
    "DIRECTION",
    "STANDBY",
    "DISC EJECT",
    "JOG MODE",
    "BEAT SYNC",
    "RELOOP/EXIT",
    "4-BEAT LOOP",
    "SLIP",
    "IN / CUE",
    "OUT",
    "USB",
    "STOP",
    "DELETE",
    "MEMORY",
    "CALL",
    "CUE/LOOP",
    "FWD",
    "SPEED ADJUST",
):
    word(t, near={"OUT": (84.4, 132.4)}.get(t))
word("REV", near=(79.6, 348.3))
word("TRACK SEARCH", ("TRACK", "SEARCH"), (23, 242.5))
word("SEARCH", near=(23.06, 268))
word("MASTER", near=(297.2, 227.4))
word("TEMPO", near=(297.2, 231))
word("TEMPO", near=(297.2, 203))
word("VINYL", ("VIN", "YL"), (297, 94))
word("TOUCH/RELEASE", ("TO", "U", "CH", "/", "RELEASE"), (297, 103.2))
word("LOOP", near=(100.2, 138))
word("1/2X", ("1/", "2X"), (206, 150.8))
word("2X", near=(225.5, 150.8))
word("0", near=(283.2, 316.8))
word("WIDE")
P.text("±6/±10/±16/", [284.0, 205.7, 301.6, 207.8], "M14", color=WHITE)
box = lambda f, src="M14", **k: P.print("printed_fill", f.rect if hasattr(f, "rect") else f, src, **k)
for x, y, w in (
    (59.0, 153.91, 17.17),
    (84.52, 153.81, 20.2),
    (58.93, 175.32, 22.01),
    (23.07, 187.81, 17.17),
    (216.5, 150.84, 9.99),
):
    box(S(x, y, w), color="#d4d5d6", corner_r=0.8, note="pale field behind the word")
for t, n in (("IN ADJUST", None), ("OUT ADJUST", None), ("LOOP CUTTER", None), ("SLIP LOOP", None), ("LOOP", (216.5, 150.8))):
    word(t, near=n, colour="#1b1b1d", level=0.12)
P.print(
    "printed_frame", S(216.46, 133.05, 20.73).rect, "M14", line_mm=0.35, corner_r=0.8, color=WHITE, note="frame round CUE/LOOP"
)
P.print("printed_frame", S(306.23, 206.84, 8.25).rect, "M14", line_mm=0.25, corner_r=0.1, color=WHITE, note="frame round WIDE")
for x, t, w in ((106.6, "BROWSE", 12.4), (142.26, "TAG LIST", 13.6), (177.91, "INFO", 7.2), (213.57, "MENU", 9.4)):
    P.text(
        t,
        [round(x - w / 2, 2), 36.9, round(x + w / 2, 2), 39.1],
        "TOP",
        on="screen",
        level=-0.9,
        color="#e8e8e8",
        note="lit word in the glass, only when on",
    )
for y, t, w in ((43.7, "rekordbox", 12.0), (57.29, "LINK", 6.4), (70.88, "USB", 5.4), (84.46, "DISC", 6.4)):
    P.text(
        t,
        [round(90.3 - w / 2, 2), round(y - 1.1, 2), round(90.3 + w / 2, 2), round(y + 1.1, 2)],
        "TOP",
        on="screen",
        level=-0.9,
        color="#e8e8e8",
        note="lit word in the glass, only when on",
    )
# lettering on the keys: level = key top above the panel
word("SYNC", near=(287.1, 186.8), colour="#dfe9ff", level=1.36)
word("MASTER", near=(307.0, 186.8), colour="#ffa04a", level=1.36)
word("REV", near=(22.9, 217.3), colour="#7a1a10", level=0.5)
word("VINYL", near=(297.1, 151.7), colour="#cfe6ff", level=0.2)
word("CUE", near=(23, 317.8), colour="#ffc24a", level=1.66)
for t, y in (("3/4", 87.75), ("1/3", 107.88), ("1/2", 127.5), ("1/4", 147.88), ("1/8", 167.88)):
    word(t, colour="#ffb06a", level=1.06)
word("TEMPO", near=(297.0, 373.9), level=-2.78)
rule = lambda x, y, w, h, **k: P.print(
    "printed_line",
    [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
    "M14",
    color=k.pop("color", WHITE),
    **k,
)
for x, y, w, h in (
    (71.68, 142.81, 5.15, 0.4),
    (100.05, 142.81, 10.5, 0.4),
    (216.47, 142.81, 7.07, 0.4),
    (235.45, 142.81, 7.07, 0.4),
    (256.96, 142.81, 3.76, 0.4),
    (23.0, 97.69, 0.4, 5.5),
    (23.0, 117.25, 0.4, 4.6),
    (23.0, 137.71, 0.4, 3.7),
    (23.0, 157.72, 0.4, 3.7),
    (23.0, 178.52, 0.4, 5.3),
    (34.8, 57.4, 3.0, 0.8),
    (283.2, 266.9, 2.6, 0.5),
    (283.2, 366.8, 2.6, 0.5),
    (283.2, 366.8, 0.5, 2.6),
    (79.4, 344.6, 2.5, 0.4),
    (239.6, 344.6, 2.5, 0.4),
    (239.6, 344.6, 0.4, 2.5),
):
    rule(x, y, w, h)
for x in (106.53, 142.16, 177.79, 213.42):
    rule(x, 27.6, 0.4, 7.77, **SC)
for y in (43.57, 57.18, 70.78, 84.37):
    rule(76.71, y, 4.8, 0.4, **SC)
for x, y, w in ((168.2, 9.6, 3.0), (204.9, 9.6, 3.0), (72.9, 95.9, 3.0)):
    rule(x, y, w, 0.8, **SC)
P.print("printed_dots", [54.0, 95.7, 55.0, 96.7], "M14", points=[[54.4, 96.2]], dot_mm=0.8, color=WHITE, **SC)
for y in (361.85, 317.71):
    P.print(
        "printed_arc",
        [22.94 - 17.95, y - 17.95, 22.94 + 17.95, y + 17.95],
        "TOP",
        centre=[22.94, y],
        r_outer=17.95,
        arcs=[dict(a0=a, a1=a + 180, w0=0.6, w1=0.6) for a in (0, 180)],
        color=WHITE,
        note="white ring round the key",
    )
for y in (127.64, 147.71, 167.8):
    P.print(
        "printed_arc",
        [23.0 - 7.1, y - 7.1, 23.0 + 7.1, y + 7.1],
        "TOP",
        centre=[23.0, y],
        r_outer=7.1,
        arcs=[dict(a0=a, a1=a + 180, w0=0.45, w1=0.45) for a in (0, 180)],
        color=WHITE,
        note="white ring: these three also set the slip loop",
    )
ico = lambda i, note, colour=WHITE, D=T, **k: P.print(
    "printed_icon",
    D.F[i]["pts"] and [D.F[i]["x0"], D.F[i]["y0"], D.F[i]["x1"], D.F[i]["y1"]],
    "M14",
    icon=note,
    outline=[[round(a, 2), round(b, 2)] for a, b in D.F[i]["pts"]],
    color=colour,
    **k,
)
for i, n in (
    ("F571", "corner sign: the socket is on the rear"),
    ("F573", "base of the laptop sign"),
    ("F379", "corner sign: the power key is on the rear"),
    ("F433", "sharp step: quick"),
    ("F436", "sharp step: quick"),
    ("F434", "slope: slow"),
    ("F435", "slope: slow"),
    ("F429", "arrow along the jog"),
    ("F430", "arrow along the jog"),
):
    ico(i, n)
P.print("printed_frame", [35.3, 21.7, 40.1, 24.4], "M14", line_mm=0.4, corner_r=0.1, color=WHITE, note="laptop sign")
P.print(
    "printed_path",
    [287.4, 21.5, 291.7, 25.6],
    "M14",
    points=[
        [round(289.58 + 1.95 * math.sin(math.radians(a)), 2), round(23.55 - 1.95 * math.cos(math.radians(a)), 2)]
        for a in range(30, 331, 20)
    ],
    line_mm=0.35,
    color=WHITE,
    note="power sign",
)
rule(289.58, 22.1, 0.45, 2.6)
for x0, x1 in ((289.1, 291.1), (302.8, 304.8)):
    P.print("printed_path", [x0, 124.9, x1, 128.9], "M14", points=[[x0, 128.9], [x1, 124.9]], line_mm=0.3, color=WHITE)
P.text("5V", [16.6, 24.9, 20.0, 27.0], "M14", color=WHITE)
P.print(
    "printed_lines",
    [20.6, 25.3, 23.7, 26.7],
    "M14",
    points=[[20.6, 25.5, 23.7, 25.5], [20.6, 26.5, 23.7, 26.5]],
    line_mm=0.3,
    color=WHITE,
    note="direct current sign",
)
P.text("2.1A", [24.2, 24.9, 29.6, 27.0], "M14", color=WHITE)
P.print(
    "printed_path",
    [237.8, 8.0, 242.4, 10.9],
    "M14",
    points=[[239.6, 8.1], [238.0, 8.9], [239.6, 9.7], [238.0, 8.9], [241.4, 8.9], [242.1, 9.6], [241.4, 10.5], [237.9, 10.5]],
    line_mm=0.35,
    color=WHITE,
    note="BACK sign",
    **SC,
)
tri = lambda P0, lev, col, note, **k: P.print(
    "printed_icon",
    [min(a for a, _ in P0), min(b for _, b in P0), max(a for a, _ in P0), max(b for _, b in P0)],
    "M14",
    icon="triangle",
    outline=P0,
    color=col,
    level=lev,
    note=note,
    **k,
)
tri([[295.2, 59.9], [297.0, 57.8], [298.8, 59.9]], -0.5, "#d9f04a", "eject sign")
box([295.35, 60.4, 298.6, 61.25], color="#d9f04a", level=-0.5, note="eject sign")
for y, n in ((253.31, 0), (278.81, 1)):
    for cx, s in ((14.55, -1), (31.45, 1)):
        for k in (-1.4, 1.4):
            tri(
                [
                    [round(cx + s * (k - 1.4), 2), y - 1.15],
                    [round(cx + s * (k + 1.4), 2), y],
                    [round(cx + s * (k - 1.4), 2), y + 1.15],
                ],
                1.68,
                WHITE,
                "arrow",
            )
        if n == 0:
            box(
                [round(min(cx + s * 2.6, cx + s * 2.95), 2), y - 1.15, round(max(cx + s * 2.6, cx + s * 2.95), 2), y + 1.15],
                color=WHITE,
                level=1.68,
                note="bar of the arrow",
            )
tri([[17.9, 360.2], [22.1, 361.85], [17.9, 363.5]], 1.66, "#d6f03c", "play sign")
P.print(
    "printed_lines",
    [22.1, 360.2, 23.9, 363.5],
    "M14",
    points=[[22.25, 363.5, 23.75, 360.2]],
    line_mm=0.35,
    color="#d6f03c",
    level=1.66,
)
for x in (25.45, 27.59):
    box([round(x - 0.7, 2), 360.0, round(x + 0.7, 2), 363.55], color="#d6f03c", level=1.66, note="pause sign")
tri([[208.6, 141.7], [206.0, 142.9], [208.6, 144.1]], 1.7, WHITE, "call back arrow")
tri([[224.3, 141.6], [226.9, 142.8], [224.3, 144.0]], 1.7, WHITE, "call forward arrow")
L = [
    q
    for q in T.F.values()
    if 286 < q["x"] < 308
    and abs(q["y"] - KY) < 9.5
    and 6.9 < math.hypot(q["x"] - KX, q["y"] - KY) < 10
    and q["kind"] in ("shape", "rrect")
    and max(q["w"], q["h"]) > 1.7
]
P.print(
    "printed_ticks",
    [287.7, KY - 9.3, 306.2, KY + 9.0],
    "M14",
    centre=[KX, KY],
    r0=7.4,
    r1=9.2,
    marks=[[round(math.degrees(math.atan2(q["x"] - KX, KY - q["y"])) % 360, 1), 0.37] for q in L],
    color=WHITE,
)
P.print(
    "printed_lines",
    [288.6, 266.7, 305.4, 367.0],
    "M14",
    points=[[288.6, round(266.9 + 1.998 * i, 2), 305.4, round(266.9 + 1.998 * i, 2)] for i in range(51) if i % 5],
    line_mm=0.2,
    color="#d6d6d4",
    level=-2.78,
    note="every 2 mm",
)
P.print(
    "printed_lines",
    [287.9, 266.7, 306.4, 367.0],
    "M14",
    points=[[287.9, round(266.9 + 9.99 * i, 2), 306.4, round(266.9 + 9.99 * i, 2)] for i in range(11)],
    line_mm=0.4,
    color="#e6e6e4",
    level=-2.78,
    note="every 10 mm",
)
P.print(
    "printed_dots",
    [282.8, 270.4, 283.6, 363.3],
    "M14",
    points=[[283.2, round(270.8 + 2 * i, 2)] for i in range(47) if abs(270.8 + 2 * i - 316.75) > 2.6],
    dot_mm=0.6,
    color=WHITE,
)
# jog display segments, as the maker's picture shows them
LV = round(17.0 + 1.05, 2)
for r0, w, c, n in (
    (25.6, 10.0, "#c9cacc", "playing position: ring of small white segments"),
    (15.4, 3.9, "#b3202c", "cue position: red ring"),
    (10.3, 2.0, "#dcdcdc", "ring in four parts"),
    (7.6, 0.9, "#dcdcdc", "ring in four parts"),
):
    P.print(
        "printed_arc",
        [JX - r0, JY - r0, JX + r0, JY + r0],
        "TOP",
        centre=[JX, JY],
        r_outer=r0,
        arcs=[dict(a0=a, a1=a + (89 if r0 < 11 else 120), w0=w, w1=w) for a in ((1, 91, 181, 271) if r0 < 11 else (0, 120, 240))],
        color=c,
        level=LV,
        note=n,
    )
P.print(
    "printed_dots",
    [JX - 6.2, JY - 6.2, JX + 6.2, JY + 6.2],
    "TOP",
    points=[[JX, JY]],
    dot_mm=12.4,
    color="#4f7fd8",
    level=LV,
    note="vinyl mode mark, lit blue",
)
P.text("Vinyl", [JX - 4.3, JY - 1.4, JX + 4.3, JY + 1.4], "TOP", color="#e8f0ff", level=LV + 0.02)
# maker and partner logos: blank zones
P.brand(
    [124.5, 367.5, 195.0, 377.7],
    "M14",
    "maker logo on the centre panel (two versions: PIONEER at first, later with DJ; same zone within 6 mm)",
)
for z, n in (
    ([53.7, 34.2, 74.0, 38.2], "music software name over the device keys"),
    ([239.6, 91.4, 267.5, 96.2], "music software logo"),
    ([248.0, 98.0, 258.8, 107.2], "compact disc logo"),
    ([70.2, 107.1, 74.0, 111.3], "small sign of the music software"),
):
    P.brand(z, "TOP", n, on="screen")
P.brand([306.0, 173.8, 309.8, 177.9], "M14", "small sign of the music software")
P.text("MP3/AAC", [244.0, 109.6, 262.8, 113.4], "TOP", color=WHITE, **SC)
P.text("WAV/AIFF", [243.6, 114.7, 262.8, 118.5], "TOP", color=WHITE, **SC)
P.text("MULTI PLAYER", [240.3, 385.5, 265.6, 388.0], "M14", on="lip", color="#d6d6d6", level=0.12)
P.text("CDJ-900", [268.4, 385.5, 294.0, 389.9], "M14", on="lip", color="#e2e2e2", level=0.12)
P.text("nexus", [295.5, 385.5, 312.7, 389.9], "M14", on="lip", color="#e2e2e2", level=0.12)


# ---- print on the rear and the ends ---------------------------------------------------------------------------------------------
def rw(t, x0, z0, x1, z1, c=WHITE, **k):
    P.text(t, [x0, z0, x1, z1], "M16", "rear", color=c, **k)


rfill = lambda x0, z0, x1, z1, **k: P.print(
    "printed_fill", [x0, z0, x1, z1], "REAR", face="rear", color=k.pop("color", WHITE), **k
)
rline = lambda pts, mm, note: P.print(
    "printed_path",
    [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts), max(b for _, b in pts)],
    "REAR",
    face="rear",
    points=pts,
    line_mm=mm,
    color=WHITE,
    note=note,
)
rfill(192.0, 55.6, 252.0, 58.9, corner_r=0.8, note="white header over the sockets")
rw("AUDIO OUT", 229.4, 56.6, 242.4, 58.5, "#1a1a1b")
rw("CONTROL", 209.4, 56.6, 220.7, 58.5, "#1a1a1b")
rw("DIGITAL OUT", 192.8, 56.6, 207.6, 58.5, "#1a1a1b")
rline([[251.8, 55.6], [251.8, 41.4], [250.8, 40.5], [248.0, 40.5]], 0.4, "frame round the sockets")
rline([[192.2, 55.6], [192.2, 41.4], [193.2, 40.5], [196.0, 40.5]], 0.4, "frame round the sockets")
rline([[220.6, 55.6], [220.6, 40.5]], 0.4, "divider")
rline([[209.2, 55.3], [209.2, 45.4]], 0.4, "divider")
rline([[213.3, 40.5], [223.8, 40.5]], 0.4, "frame")
rw("R", 248.5, 53.0, 250.3, 55.1)
rw("L", 221.7, 53.0, 223.2, 55.1)
P.print(
    "printed_frame",
    S(168.51, 40.16, 25.24, D=R).rect,
    "M16",
    face="rear",
    line_mm=0.5,
    corner_r=2.2,
    color=WHITE,
    note="frame round LINK",
)
rfill(156.1, 48.3, 180.9, 53.8, corner_r=1.6, note="white head of the frame")
rw("LINK", 165.1, 50.0, 172.0, 52.4, "#1a1a1b")
for x0, x1 in ((271.6, 268.4), (146.1, 142.9), (49.0, 52.2)):
    P.print(
        "printed_icon",
        [min(x0, x1), 54.1, max(x0, x1), 56.3],
        "REAR",
        face="rear",
        icon="triangle pointing at the screw",
        outline=[[x0, 54.1], [x0, 56.3], [x1, 55.2]],
        color=WHITE,
    )
P.text("CONTROL", [23.0, 67.4, 37.6, 70.0], "M16", "rear", color="#3a3a3c", note="raised letters in the colour of the shell")
P.text("AC IN", [224.5, 6.3, 237.8, 9.7], "M16", "rear", color="#3a3a3c", note="raised letters")
P.print(
    "printed_frame",
    S(231.07, 7.87, 15.0, D=R).rect,
    "M16",
    face="rear",
    line_mm=0.3,
    corner_r=0.1,
    color="#343436",
    note="sunk plate round AC IN",
)
P.print(
    "printed_frame",
    [292.7, 66.6, 301.7, 75.7],
    "M16",
    face="rear",
    line_mm=0.3,
    corner_r=1.0,
    color="#343436",
    note="sunk plate with the power sign",
)
P.print(
    "printed_frame",
    [22.0, 66.4, 38.2, 75.5],
    "M16",
    face="rear",
    line_mm=0.3,
    corner_r=1.0,
    color="#343436",
    note="sunk plate round CONTROL",
)
P.print(
    "printed_frame",
    S(82.14, 33.53, 22.95, D=R).rect,
    "M16",
    face="rear",
    line_mm=0.4,
    corner_r=2.0,
    color="#343436",
    note="raised frame round the lock slot",
)
P.print(
    "printed_path",
    [294.6, 68.0, 299.8, 74.0],
    "M16",
    face="rear",
    points=[
        [round(297.2 + 2.6 * math.sin(math.radians(a)), 2), round(70.7 + 2.6 * math.cos(math.radians(a)), 2)]
        for a in range(30, 331, 20)
    ],
    line_mm=0.4,
    color="#3a3a3c",
    note="power sign, raised",
)
P.print(
    "printed_frame",
    [28.0, 71.6, 32.6, 74.6],
    "M16",
    face="rear",
    line_mm=0.4,
    corner_r=0.2,
    color="#3a3a3c",
    note="laptop sign, raised",
)
P.print(
    "printed_icon",
    S(76.44, 33.59, 4.03, D=R).rect,
    "M16",
    face="rear",
    icon="padlock with a K, raised",
    color="#3a3a3c",
    outline=[[74.5, 30.8], [78.4, 30.8], [78.4, 34.4], [74.5, 34.4]],
)
P.brand([103.0, 69.7, 217.7, 86.4], "M16", "maker logo across the rear wall of the display housing", face="rear")
for s in ("left", "right"):
    P.brand(
        [120, 55, 294, 92 if s == "x" else 86],
        "HERO" if s == "right" else "LEFT",
        "large maker logo along the end wall in pale grey; "
        + ("read in the solved picture, +- 3 mm" if s == "right" else "seen at an angle, taken as the same zone, +- 12 mm"),
        face=s,
    )

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json")
for src in ("HERO", "ULEFT"):
    if os.path.exists(f"{P.raw}/work/cam-{src.lower()}.json"):
        P.camera_file(src, f"work/cam-{src.lower()}.json")
P.gaps = [
    "Lean of the rear wall of the display housing (3.24 mm over 23 mm) is read from two lines of the top drawing; the two maker pictures place the upper edge at 3.3 and 3 to 5 mm, no picture shows the wall from the side.",
    "The solved picture HERO has a slight barrel distortion (a free fit gives k1 -0.12, rest 2.6 instead of 3.5 px); the packet format has no field for it, so the camera is the best one without it.",
    "Underside: no photo found (maker, magazines, marktplaats, shops); only the mirror image of the front slope in a maker picture. Bottom plate, its wells, screws, pin and the hollows in the sides come from the isometric view, scaled on the four foot pads: +- 5 mm, marked as estimates.",
    "Ends (left and right): no straight picture; both are seen at an angle in maker pictures and carry a large pale grey maker logo. Its zone is read in the solved picture on the right end, taken over on the left end (+- 12 mm).",
    "Inside: only the exploded view.",
    "The manual and the maker web page give no size; 320 x 105.5 x 401.8 mm and 4.3 kg come from three shop and test pages. The three drawings fit them within 0.2 mm once the width is set to 320.",
    "Depth of the feet: front 365 and rear 54 +- 4 mm (solved picture 365 and 58, isometric view 311 between them).",
    "Depths of the rear: centre wall 12 +- 3, lower block 20 +- 3, wall of the mains recess 32 +- 5 mm, from the scale of the sockets in the straight rear picture.",
    "Dimples of the jog ring: depth 1.5 +- 0.5 mm is an estimate.",
    "Dish of the tempo cap, depth of the slider bay and of the display window: seen only at an angle.",
    "Prints of the rear wall lie on one flat sheet at y 0 in the Blender check, in the unit they lie on walls 12 to 32 mm deeper.",
    "Maker part numbers with (est) are matched by the short names in the parts list, not by a picture of the part.",
]
P.brief = dict(
    summary="Black table-top media player 320 x 402 mm: large jog dial, level colour display on a raised slab at the rear, key columns left and right, four thick round feet that are one piece with the chassis.",
    start_from="The CDJ-2000NXS: jog, knob, slider and body shape are close; display slab is level here, no needle strip, no SD slot.",
    new_shapes=[
        "level display slab with overhanging rear wall",
        "lit ring keys BEAT DIVIDE and BEAT SYNC",
        "lit keys in a well (REV, VINYL)",
        "feet as part of the chassis",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops.",
    "CUE: sets and returns to the cue point.",
    "Jog dial: scratches in VINYL mode, bends pitch otherwise.",
    "Rotary selector: scrolls the list, push to load.",
    "TEMPO slider: speed, 0 in the middle, faster toward the player.",
    "BEAT DIVIDE: cuts the sound in time with the beat.",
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
