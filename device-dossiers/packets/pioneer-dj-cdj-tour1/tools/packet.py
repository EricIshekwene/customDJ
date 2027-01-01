"""Pioneer DJ CDJ-TOUR1 (2016) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-cdj-tour1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SVC, PRS = "manual/CDJ-TOUR1_DRI1357A_manual.pdf", "service/CDJTOUR1.pdf", "manual/att_102679_1.pdf"
for k, p, t in (
    ("M16", 16, "top view drawing"),
    ("M19", 19, "rear view drawing, display up"),
    ("M20", 20, "front view drawing, display up"),
):
    P.source(k, MAN, page=p, title=f"Operating instructions p.{p}: {t}", tag="drw", tol=0.2)
P.source("M24", MAN, page=24, title="Operating instructions p.24: lower screen")
P.source("PRESS", PRS, page=4, title="Maker press release, table of dimensions in the three positions of the display")
for k, p, t in (
    ("S0", 1, "packing: the unit with the display closed, isometric"),
    ("S1", 3, "exploded view of the exterior and the tilting display, isometric, also from below"),
    ("S2", 4, "parts list of the exterior"),
    ("S3", 5, "chassis from below"),
    ("S4", 8, "parts list of the control panel"),
    ("S7", 13, "display housing"),
):
    P.source(k, SVC, page=p, title=f"CDJ-TOUR1 spare parts sheet p.{p}: {t}", tag="drw", tol=1.5)
for k, f, t in (
    ("TOP", "pioneerdj_cdj-tour1_1.png", "Maker picture from straight above, display folded flat to the rear, 2017 px"),
    ("HERO", "pioneerdj_cdj-tour1_2.png", "Maker picture, three-quarter view, 4606 px"),
    ("REAR", "pioneerdj_cdj-tour1_3.png", "Maker picture, straight rear, display closed, 3500 px"),
    ("SIDE", "pioneerdj_cdj-tour1_4.png", "Maker picture, straight right end, with the display in four places"),
    ("SETF", "pioneerdj_cdj-tour1_5.png", "Maker picture, four players and the mixer from the front"),
    ("CLINK", "microcms-assets_1B513D07", "Maker close-up: locking LINK socket"),
    ("CCUE", "microcms-assets_F1689461", "Maker close-up: HOT CUE keys"),
    ("CSHADE", "microcms-assets_3A9B5866", "Maker close-up: display shade"),
    ("UHIGH", "marktplaats_48030fbe", "Used set from high above, on"),
    ("UANGLE", "marktplaats_9e6ab7f0", "Used set at an angle, on"),
    ("UCLOSED", "marktplaats_c03f8127", "Used set, displays closed"),
    ("UONE", "marktplaats_d1a3ceb2", "Used unit"),
    ("UTWO", "marktplaats_d724fab5", "Used unit, second view"),
):
    P.source(k, "photo/" + next(n for n in sorted(os.listdir(f"{P.raw}/photo")) if n.startswith(f)), title=t)
T, R, F = P.drawing("work/top.json", "M16"), P.drawing("work/rear.json", "M19"), P.drawing("work/front.json", "M20")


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


hp = lambda v, what, t=0.4: photo(
    v, "HERO", f"{what}: shape of the CDJ-2000NXS (same part number or same drawn circles), looked at in the solved picture", t
)
AW = lambda v, how, t=0.3: photo(v, "REAR", how, t)
ar = lambda f: (f.x, f.y - 0.7)  # rear drawing: heights read 0.7 too high against the front drawing (feet, deck, slab)
SLAB = lambda x: dict(
    on="screen", level=0.3 if x > 273 else 0.16
)  # lettering stands on the key sheet or on the plate round the dial
WHITE, GREY, BLACK = "#e6e6e6", "#a9aaac", "#18181a"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D, H = pub(385, "PRESS"), pub(451, "PRESS"), drw(87.4, "M20", "top face of the control panel")
CX, CY = 192.5, 225.5
P.identity = dict(
    brand="Pioneer DJ",
    model="CDJ-TOUR1",
    maker="Pioneer DJ Corporation",
    category="media player",
    decks=1,
    mixer_channels=0,
    year_released=2016,
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    drw(31.4, "M20", "metal foot with its neck"),
    corner_r=drw(1.0, "M16", "corner"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(178, "PRESS"),
        height_display_90deg_mm=pub(418, "PRESS"),
        depth_display_90deg_mm=pub(457.2, "PRESS"),
        height_display_flat_mm=pub(203.1, "PRESS"),
        depth_display_flat_mm=pub(693.9, "PRESS"),
        weight_kg=pub(11.2, "PRESS"),
    ),
    measured=dict(
        slab_top_mm=drw(112.8, "M20", "rear edge of the display housing"), tower_top_mm=drw(154.9, "M20", "hinge towers")
    ),
    feet=dict(count=4, dia_mm=67, centres_mm=[[36.3, 69.5], [348.8, 69.5], [36.3, 410.8], [348.8, 410.8]]),
    engine=dict(
        body_color="#1b1b1d",
        face_color="#1b1b1d",
        top_color="#232325",
        legend_color="#d9d9d9",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="upper shell and end covers",
        material="ABS with steel side frames",
        finish="fine texture, matt black",
        color="#232325",
        src="HERO",
    ),
    dict(part="centre panel", material="sheet with a brushed look", finish="brushed, dark", color="#1a1a1c", src="TOP"),
    dict(part="jog plate", material="aluminium", finish="fine turned, pale grey", color="#a5a5a3", src="TOP"),
    dict(part="feet", material="aluminium", finish="diamond knurl, bare metal", color="#b4b6b8", src="REAR"),
]
P.specs = dict(
    power="AC 100 V version: 51 W",
    weight_kg=11.2,
    display="7 inch colour touch LCD on the slab and 13 inch touch LCD in the folding display",
)
P.io = [
    dict(panel="rear", what="audio out RCA pair", count=1),
    dict(panel="rear", what="digital out coaxial RCA", count=1),
    dict(panel="rear", what="LINK locking RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN IEC C14", count=1),
    dict(panel="top", what="USB type A", count=1),
    dict(panel="top", what="SD card slot", count=1),
    dict(panel="front", what="CD slot", count=1),
]

# folding display: closed it lies over the slab; r = mm from its axis toward the far end, n = mm above the axis when closed
PY, PZ, OPEN = 30.5, 141.0, 128.9
co, so = math.cos(math.radians(OPEN)), math.sin(math.radians(OPEN))
LD = lambda r, n: [round(PY + r * co - n * so, 2), round(PZ + r * so + n * co, 2)]
P.check("depth, side picture", 451.1, 451, "PRESS", 0.5)
P.check(
    "height with the display closed: axis 141.2 and back of the display 35.8 above it, side picture", 177.0, 178, "PRESS", 1.5
)
P.check("height with the display at 90 degrees: axis 141.0 + display length 276.8", 417.8, 418, "PRESS", 1.0)
P.check("depth with the display flat: 451 - 30.5 + 273.6 to its rear edge", 694.1, 693.9, "PRESS", 3.5)

LEAN = 13.1
nz, ny = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
tn = math.tan(math.radians(LEAN))
SX0, SX1, SY0, SY1, SZ = 77.6, 307.1, 46.7, 168.9, 112.8
sz = lambda y: SZ - (y - SY0) * tn
P.plane(
    "screen",
    (SX0, SY0, SZ),
    LEAN,
    (SX1 - SX0, round((SY1 - SY0) / nz, 2)),
    "SIDE",
    "face of the display housing: 112.0 at y 49.7 and 88.4 at y 150.2 in the straight side picture; the browse ring is an ellipse 36.0/37.0 in plan",
)
KEYH = 1.4
P.plane(
    "screen_keys",
    (SX0, SY0 + KEYH * ny, SZ + KEYH * nz),
    LEAN,
    (SX1 - SX0, round((SY1 - SY0) / nz, 2)),
    "HERO",
    "tops of the keys on the display housing: carries their lettering",
)
P.plane(
    "lid",
    (5.3, LD(271.0, -0.5)[0], LD(271.0, -0.5)[1]),
    round(180 - OPEN, 2),
    (374.6, 244.5),
    "HERO",
    "face of the folding display, opened 128.9 degrees as in the maker picture: angle solved from eight corners in the solved camera (rest 6 px = 0.8 mm)",
    1.5,
)
lu = lambda x, r: (round(x - 5.3, 2), round(271.0 - r, 2))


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


mx = lambda x: 385 - x
FEET = [(36.3, 69.5), (348.8, 69.5), (36.3, 410.8), (348.8, 410.8)]
PLAN = [
    [2.6, 40.0],
    [2.6, 171.9],
    [14.9, 187.2],
    [14.9, 310.7],
    [2.6, 325.3],
    [2.6, 451.0],
    [382.4, 451.0],
    [382.4, 325.3],
    [370.1, 310.7],
    [370.1, 187.2],
    [382.4, 171.9],
    [382.4, 40.0],
]
YR = 40.0
P.part(
    "control_panel",
    "Upper shell (control panel) with the end covers",
    "chassis",
    dict(
        w=drw(379.8, "M20", "between the side frames"),
        d=est(411, "rear wall to front", 6),
        h=drw(56.0, "M20", "from 31.4 to 87.4"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#232325",
    finish="fine texture, matt",
    maker_part="DNK6589 (panel), DNK6583, DNK6584, DNK6586, DNK6587 (covers)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M20",
        tol=0.5,
        base="desk",
        solids=shell(
            [
                dict(
                    side=[
                        [YR, 31.4],
                        [YR, 86.0],
                        [YR + 0.5, 86.4],
                        [444.6, 86.4],
                        [450.6, 81.6],
                        [451, 80.8],
                        [451, 32.4],
                        [450.4, 31.4],
                    ],
                    w=400,
                    within=dict(xy=PLAN, h=120, at=[CX, CY, 0]),
                ),
                dict(xy=[[32.5, YR + 2], [32.5, 444.7], [352.4, 444.7], [352.4, YR + 2]], h=1.0, at=[CX, CY, 86.4]),
                *[dict(box=[0.6, 5, 52], at=[x, 451, 33], cut=True) for x in (32.7, 352.2)],
                dict(
                    side=[[-5, 60], [169.0, 60], [169.2, 84.3], [171.0, 85.2], [175.1, 86.9], [175.1, 130], [-5, 130]],
                    w=229.9,
                    at=[192.35, CY, 0],
                    cut=True,
                ),
                dict(xy=[[112.2, 441.8], [272.9, 441.8], [282.4, 452.5], [102.6, 452.5]], h=80, at=[CX, CY, 20], cut=True),
                dict(
                    side=[[443, 66.9], [441.7, 66.5], [429, 55.0], [429, 49.9], [441.7, 45.6], [443, 45.2]],
                    w=200,
                    at=[192.5, CY, 0],
                    within=dict(xy=[[111.6, 442.5], [273.5, 442.5], [253.6, 429], [131.5, 429]], h=100, at=[CX, CY, 0]),
                    cut=True,
                ),
                dict(
                    pts=[[131.5, 49.9], [131.5, 52.5], [192.5, 55.0], [253.6, 52.5], [253.6, 49.9]],
                    d=80,
                    at=[192.5, 395, 0],
                    cut=True,
                ),
                dict(xy=[[112.2, 441.0], [272.9, 441.0], [279.0, 447.7], [105.9, 447.7]], h=8.6, at=[CX, CY, 31.4]),
                dict(side=[[441, 40], [441, 45.4], [447.7, 40.0]], w=161, at=[192.5, CY, 0]),
                dict(cyl=[20, 12], at=[192.5, 444, 40.8], cut=True),
                dict(box=[44.5, 387.4, 20], at=[54.65, 251.0, 84.4], cut=True),
                dict(box=[44.5, 387.4, 20], at=[330.1, 251.0, 84.4], cut=True),
                dict(box=[230.1, 265.4, 20], at=[192.35, 308.3, 84.4], cut=True),
                dict(cyl=[217, 20], at=[192.35, 306.92, 80.7], cut=True),
                dict(box=[21.9, 126.0, 20], at=[329.4, 365.9, 80.8], cut=True),
                dict(box=[17.0, 19.2, 20], at=[50.3, 276.4, 78.0], cut=True),
                *[dict(cyl=[37.4, 20], at=[55.3, y, 84.0], cut=True) for y in (424.6, 378.6)],
                dict(box=[16.4, 8, 13.6], at=[329.0, YR + 1, 41.7], cut=True),
                dict(box=[12.4, 8, 11.2], at=[66.9, YR + 1, 46.0], cut=True),
            ]
        ),
    ),
    detail=[
        "Both ends step in by 12.3 mm between y 187 and 311, joined by slanted pieces.",
        "Front edge bevelled 6.4 x 5.6 mm.",
        "Middle of the front stands back 9 mm between slanted sides; under it a shelf.",
        "Funnel from 161 mm to the 122 mm wide disc slot.",
        "Valley between the display housing and the deck, rising to the deck edge at y 175.",
        "Seam lines at x 32.7 and 352.2 in the front.",
    ],
    refs=[("M16", "plan"), ("M20", "front outline, funnel and slot"), ("SIDE", "end outline, bevel"), ("HERO", "funnel, seams")],
    build=["Extrude the end outline, trim it with the plan.", "Cut the front recess, funnel, slot, valley."],
    unknown=["wall thickness", "depth of the funnel: 13 +- 4 mm", "depth of its rear wall: 40 +- 6 mm"],
)
P.place("control_panel", "body", CX, CY, 0)
for s, x, n in (("left", 54.65, "Left key column"), ("right", 330.1, "Right key column")):
    P.part(
        f"panel_{s}_cover",
        f"{n} (top of the shell)",
        "plate",
        dict(
            w=drw(44.4, "M16", "seam to the centre panel"),
            d=drw(387.3, "M16", "y 57.3 to 444.6"),
            h=est(3.0, "depth shown round the keys", 1),
        ),
        look=dict(type="plate"),
        colour="#232325",
        finish="fine texture, matt",
        same_as="control_panel",
        refs=[("M16", "openings"), ("HERO", "finish")],
        build=["Part of the upper shell: kept as a plate of its own so that openings and print are cut here."],
    )
    P.place(f"panel_{s}_cover", f"column_{s}", drw(x, "M16", "middle"), drw(251.0, "M16", "middle"), H - 3.0, parent="body")
P.part(
    "panel_top_cover",
    "Centre panel",
    "plate",
    dict(w=drw(230.0, "M16", "F940 to F834"), d=drw(265.4, "M16", "y 175.6 to 441"), h=est(3.0, "sheet on its carrier", 1)),
    look=dict(type="plate"),
    dims=dict(jog_hole_dia=S(192.35, 306.92, 216.0).w),
    material="printed sheet, brushed look",
    colour="#1a1a1c",
    finish="brushed, satin",
    maker_part="DAH3044 (est)",
    refs=[("M16", "outline and jog hole"), ("TOP", "finish")],
    build=["230.0 x 265.4 mm, jog hole 216 mm.", "Brushing runs front to rear."],
)
P.place("panel_top_cover", "panel_top", drw(192.35, "M16", "middle"), drw(308.3, "M16", "middle"), H - 3.0, parent="body")

# steel side frames
EAR = (
    [[52.6, 90.6], [49.8, 112.0]]
    + [
        [
            round(PY + 19.4 * math.cos(math.radians(a)) * (0.71 if a > 90 else 0.95), 2),
            round(141.2 + 13.7 * math.sin(math.radians(a)), 2),
        ]
        for a in (0, 30, 60, 90, 120, 150, 180)
    ]
    + [[8.4, 110.5], [3.7, 108.4]]
)


def side_frame(s):
    X = (lambda a: a) if s == "left" else mx
    A = [[3.7, 108.4], [3.7, 37.0], [8.4, 36.1], [27.1, 31.7], [171.9, 31.7], [171.9, 87.6], [56.0, 87.6]] + EAR[:-1]
    o = [
        dict(side=A, w=2.6, at=[X(1.3), CY, 0]),
        dict(
            side=[[325.1, 31.7], [325.1, 87.6], [444.4, 87.6], [450.8, 81.8], [450.8, 32.2], [450.2, 31.7]],
            w=2.6,
            at=[X(1.3), CY, 0],
        ),
        dict(box=[2.6, 123.3, 55.9], at=[X(13.6), 248.95, 31.7]),
    ]
    for y0, y1, a, b in ((171.7, 187.5, 0, 12.3), (325.3, 310.3, 0, 12.3)):
        o.append(dict(xy=[[X(a), y0], [X(a + 2.6), y0], [X(b + 2.6), y1], [X(b), y1]], h=55.9, at=[CX, CY, 31.7]))
    P.part(
        f"side_frame_{s}",
        f"Side frame, {s}",
        "chassis",
        dict(
            w=drw(14.9, "M16", "with the step", 0.3),
            d=photo(447.1, "SIDE", "y 3.7 to 450.8", 0.5),
            h=photo(123.2, "SIDE", "z 31.7 to 154.9", 0.5),
        ),
        look=dict(type="chassis"),
        material="steel sheet 2.6 mm",
        colour="#1c1c1e",
        finish="matt black paint",
        maker_part="DNH3243" if s == "left" else "DNH3244",
        profile=dict(kind="shell", c="photo", src="SIDE", tol=0.5, base="desk", solids=shell(o)),
        detail=["Sheet follows the step of the end; its rear end rises to a round ear that carries the hinge."],
        refs=[("SIDE", "outline"), ("M16", "sheet in plan, 2.6 mm thick"), ("S1", "numbers 13 and 14")],
        build=["Three plane pieces joined by two slanted ones."],
    )
    P.place(f"side_frame_{s}", f"side_frame_{s}", CX, CY, 0, parent="body")


side_frame("left")
side_frame("right")
P.part(
    "screw_side",
    "Screw of the side frame",
    "screw",
    dict(dia=photo(7.0, "SIDE", "heads", 0.3), h=est(1.6, "flat pan head", 0.5)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#3b3b3d",
    finish="black",
    refs=[("SIDE", "heads"), ("HERO", "heads")],
)
n = 0
for s, x, ax in (("left", 0.0, -1), ("right", 385.0, 1)):
    for y in (434.8, 336.9, 302.9, 195.0, 161.3, 63.4):
        for z in (77.6, 41.5):
            n += 1
            xx = x if not 187 < y < 311 else (12.3 if s == "left" else mx(12.3))
            P.place(
                "screw_side",
                f"screw_side_{n}",
                xx,
                photo(y, "SIDE", "middle of the head", 0.4),
                photo(z, "SIDE", "middle of the head", 0.4),
                axis=(ax, 0, 0),
                rot=17 * n % 90,
                parent=f"side_frame_{s}",
            )


# hinge towers
def tower(s):
    X = (lambda a: a) if s == "left" else mx
    P.part(
        f"tower_{s}",
        f"Hinge tower, {s}",
        "chassis",
        dict(
            w=drw(44.4, "M20", "x 2.6 to 47.0"),
            d=photo(49.8, "SIDE", "y 3.1 to 52.9", 0.6),
            h=photo(118.8, "SIDE", "z 36.1 to 154.9", 0.6),
        ),
        look=dict(type="chassis"),
        material="ABS over a steel hinge",
        colour="#232325",
        finish="fine texture, matt",
        maker_part="DNK6584 / DNK6586 (est which)",
        profile=dict(
            kind="shell",
            c="drw",
            src="M20",
            tol=0.6,
            base="desk",
            solids=shell(
                [
                    dict(side=EAR[:-2] + [[8.4, 108.4], [8.4, 86.0], [52.9, 86.0]], w=43.0, at=[X(25.3), CY, 0], round=0.3),
                    dict(box=[44.4, 40, 71.9], at=[X(24.8), 23.1, 36.1], r=0),
                    dict(box=[10.8, 60, 40], at=[X(25.3), 30.5, 129.4], cut=True),
                ]
            ),
        ),
        detail=[
            "Slot 10.8 mm wide from z 129.4 up: the tongue of the display turns in it.",
            "Round top about the hinge axis (radius 13.7 mm).",
        ],
        refs=[("M20", "front outline and slot"), ("SIDE", "end outline"), ("REAR", "rear"), ("HERO", "fillet into the deck")],
        build=["Pull the end outline 43 mm wide, cut the slot.", "Flat rear box from z 36 to 108."],
        unknown=["how far the slot goes down at the rear: z 113 in the rear picture"],
    )
    P.place(f"tower_{s}", f"tower_{s}", CX, CY, 0, parent=f"side_frame_{s}")


tower("left")
tower("right")
P.part(
    "screw_tower",
    "Screw at the rear of the tower",
    "screw",
    dict(dia=AW(9.4, "head with its dish", 0.4), h=est(2.2, "dome head", 0.5)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#4a4a4c",
    refs=[("REAR", "heads"), ("SIDE", "stand 3 mm out of the rear face")],
)
for i, (x, z) in enumerate(((359.9, 97.9), (359.9, 45.5), (25.1, 97.9), (25.1, 45.5))):
    P.place(
        "screw_tower",
        f"screw_tower_{i + 1}",
        AW(x, "middle"),
        3.1,
        AW(z, "middle"),
        face="rear",
        rot=9 * i,
        parent="tower_right" if x > 200 else "tower_left",
    )

# lower chassis
YW = 35.5
RW = photo(
    YW,
    "SIDE",
    "lower rear edge of the chassis and collar of the mains socket seen between the feet; the isometric view from below gives 39",
    3,
)
P.part(
    "chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=drw(242.0, "M20", "x 71.5 to 313.5"),
        d=est(405, "rear wall to the front slope", 5),
        h=drw(74.0, "M20", "from 1.9 to the top of the rear wall"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1b",
    finish="fine texture, matt",
    maker_part="DNK6588",
    profile=dict(
        kind="shell",
        c="drw",
        src="S1",
        tol=4,
        base="desk",
        solids=shell(
            [
                dict(
                    side=[[YW + 0.4, 2.8], [YW + 0.4, 31.5], [440.0, 31.5], [418.0, 1.9], [YW + 0.7, 1.9]],
                    w=400,
                    within=dict(pts=[[71.0, 31.5], [72.0, 4.9], [80.7, 1.9], [304.3, 1.9], [313.0, 4.9], [314.0, 31.5]], d=1000),
                ),
                dict(pts=[[77.9, 2.6], [77.9, 75.7], [307.3, 75.7], [307.3, 2.6]], d=6, at=[192.6, YW + 2.9, 0]),
                dict(xy=[[14, 60], [14, 430], [371, 430], [371, 60]], h=1.4, at=[CX, CY, 30.2]),
                *[dict(rz=[[0, 26.7], [28.3, 26.7], [30.2, 31.5], [0, 31.5]], at=[x, y, 0]) for x, y in FEET],
                dict(
                    xy=[
                        [76, 370.5],
                        [313, 370.5],
                        [313, 330],
                        [300, 318],
                        [300, 128],
                        [281, 113],
                        [281, 78],
                        [111, 78],
                        [111, 113],
                        [84, 128],
                        [84, 318],
                        [76, 330],
                    ],
                    h=4,
                    at=[CX, CY, -1.1],
                    cut=True,
                ),
                dict(box=[92, 15, 9], at=[191, 392, -1], cut=True),
                dict(box=[7.0, 8, 3.2], at=[100.3, YW + 3, 12.0], cut=True),
            ]
        ),
    ),
    detail=[
        "Box about 242 mm wide between the feet; front slopes up to the shell.",
        "Large opening for the bottom panel, narrowed at the feet.",
        "Pocket for the disc release pin in front of the panel.",
        "Upright rear wall up to the display housing.",
    ],
    refs=[
        ("S1", "seen from below"),
        ("S3", "seen from below without its panel"),
        ("M20", "front outline"),
        ("M19", "rear outline"),
        ("REAR", "rear wall"),
    ],
    build=["Front outline trimmed with the end outline.", "Cut the opening and the pocket.", "Set the rear wall on."],
    unknown=["side wings behind the feet and the slots in them", "wall thickness"],
)
P.place("chassis", "lower", CX, CY, 0, parent="body")
hexa = lambda x, y, r=5.0: [
    [round(x + r * math.cos(math.radians(60 * k)), 2), round(y + r * math.sin(math.radians(60 * k)), 2)] for k in range(6)
]
VENT = (
    [(101 + 14.9 * i, 353.0) for i in range(14)]
    + [(108 + 14.9 * i, 340.0) for i in range(13)]
    + [(121 + 15.2 * i, 110.5) for i in range(11)]
    + [(128.6 + 15.2 * i, 97.5) for i in range(10)]
)
ISO = "isometric view from below, scaled on the four feet"
P.part(
    "bottom_plate",
    "Bottom panel",
    "other",
    dict(w=est(236, ISO, 4), d=est(291.5, ISO, 4), h=est(1.0, "sheet steel", 0.3)),
    look=dict(type="plate"),
    material="sheet steel",
    colour="#26262a",
    finish="matt black (est)",
    maker_part="DAH3109",
    refs=[("S1", "the panel with its vents"), ("S3", "number 41")],
    profile=dict(
        kind="shell",
        c="est",
        src="S1",
        tol=5,
        base="z 2.0",
        solids=[
            dict(
                xy=[
                    [round(x - 194.5, 2), round(y - 224.25, 2)]
                    for x, y in (
                        (76.5, 370),
                        (312.5, 370),
                        (312.5, 330.4),
                        (299.5, 318.4),
                        (299.5, 128.4),
                        (280.5, 113.4),
                        (280.5, 78.5),
                        (111.5, 78.5),
                        (111.5, 113.4),
                        (84.5, 128.4),
                        (84.5, 318.4),
                        (76.5, 330.4),
                    )
                ],
                h=1.0,
            )
        ]
        + [
            dict(xy=[[round(x - 194.5, 2), round(y - 224.25, 2)] for x, y in hexa(*v)], h=6, at=[0, 0, -2], cut=True)
            for v in VENT
        ],
    ),
    detail=[f"{len(VENT)} six-sided vents of about 10 mm in two double rows."],
    build=["Sheet of 1 mm to the outline, vents cut through."],
    unknown=["places to better than 5 mm", "colour: no photo of the underside"],
)
P.place(
    "bottom_plate",
    "bottom_plate",
    est(194.5, ISO, 4),
    est(224.25, ISO, 4),
    drw(2.0, "M20", "lowest line between the feet", 0.3),
    parent="lower",
)
P.part(
    "screw_plate",
    "Screw of the bottom panel",
    "screw",
    dict(dia=est(5.6, "pan head M3", 0.4), h=est(1.8, "pan head M3", 0.4)),
    look=dict(type="screw", style="cross"),
    colour="#4a4a4c",
    material="steel",
    refs=[("S1", "heads"), ("S3", "numbers 59 and 66")],
)
for i, (x, y) in enumerate(
    ((308, 366), (81, 366), (117, 84), (275, 84), (294, 158), (90.5, 160), (251.4, 295.1), (106.4, 296.2))
):
    P.place(
        "screw_plate",
        f"screw_plate_{i + 1}",
        est(x, ISO, 5),
        est(y, ISO, 5),
        1.95,
        axis=(0, 0, -1),
        rot=17 * i,
        parent="bottom_plate",
    )
P.part(
    "eject_pin",
    "Disc force eject pin",
    "other",
    dict(w=est(86.0, ISO, 5), d=est(11.0, ISO, 3), h=est(3.0, "wire in a grip", 1)),
    look=dict(type="tool"),
    material="steel wire in a plastic grip",
    colour="#161617",
    maker_part="DEX1024",
    refs=[("S0", "number 4"), ("S1", "pocket")],
    profile=dict(
        kind="shell",
        c="est",
        src="S0",
        tol=4,
        base="floor of its pocket",
        solids=[
            dict(box=[24, 10, 3.0], at=[-31, 0, 0], r=4),
            dict(cyl=[1.2, 60], at=[-20, 0, 1.5], axis=[1, 0, 0], colour="#b5b6b8", metal=True),
        ],
    ),
    unknown=["its shape to better than 4 mm"],
)
P.place(
    "eject_pin",
    "eject_pin",
    est(191, ISO, 5),
    est(392, ISO, 5),
    est(3.2, "just inside the underside", 1.5),
    parent="lower",
    note="clipped into the pocket in front of the bottom panel",
)

star = lambda off, n=72: [
    [round(r * math.sin(math.radians((k + off) * 360 / n)), 2), round(-r * math.cos(math.radians((k + off) * 360 / n)), 2)]
    for i in range(n)
    for k, r in ((i, 33.45), (i + 0.5, 32.3))
]
P.part(
    "foot",
    "Metal foot (insulator)",
    "foot",
    dict(dia=drw(66.9, "M20", "x 2.7 to 69.6"), h=drw(26.7, "M20", "desk to the neck")),
    look=dict(type="foot"),
    material="aluminium with a rubber cushion below",
    colour="#b4b6b8",
    finish="diamond knurl, turned upper band",
    maker_part="DNK6593 (foot), DEC3686 (cushion)",
    profile=dict(
        kind="shell",
        c="drw",
        src="M20",
        tol=0.4,
        base="desk",
        solids=[
            dict(rz=[[0, 0], [24.8, 0], [26.3, 0.8], [26.3, 2.2], [0, 2.2]], colour="#141415"),
            dict(
                rz=[
                    [0, 0.8],
                    [26.6, 0.8],
                    [33.2, 4.0],
                    [33.2, 4.4],
                    [32.3, 4.5],
                    [32.3, 20.2],
                    [33.2, 20.3],
                    [33.4, 20.8],
                    [33.4, 25.4],
                    [32.6, 26.7],
                    [0, 26.7],
                ],
                colour="#b4b6b8",
                metal=True,
            ),
            *[
                dict(xy=star(0.5 * (k % 2)), h=2.62, at=[0, 0, round(4.45 + 2.62 * k, 2)], colour="#b4b6b8", metal=True)
                for k in range(6)
            ],
        ],
    ),
    detail=["Knurl from z 4.4 to 20.2, plain band above.", "Knurl made of six rows of 72 points, each row half a point on."],
    refs=[("M20", "side outline"), ("REAR", "knurl and bands"), ("S1", "number 8 and 10")],
    build=["Revolve, then set the knurl rows on."],
    mount="one bolt from below (number 51)",
    unknown=["number of points round the knurl: 72 +- 10"],
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        drw(x, "M20", "middle in the front and rear drawings"),
        photo(y, "SIDE", "middle of the foot", 0.5),
        0,
        parent="lower",
    )

# ---- display housing on the deck ----------------------------------------------------------------------------------------------
q = lambda y, d=0.0: [round(y - d * ny, 2), round(sz(y) - d * nz, 2)]  # place on the face over plan y, d below it
LCD, BZ = S(192.4, 117.4, 152.7, need=False), S(192.4, 118.3, 160.9)
LX0, LX1, LY0, LY1 = 116.0, 268.7, 76.2, 158.5
BD = 4.0
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(w=drw(234.0, "M16", "x 77.6 to 311.6"), d=drw(122.2, "M16", "y 46.7 to 168.9"), h=drw(52.0, "M20", "up to 112.8")),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#141416",
    finish="gloss black rear wall, satin face",
    maker_part="DNK6628",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="desk",
        solids=shell(
            [
                dict(side=[q(SY0 + 0.6, 0.5), q(SY1, 0.5), [SY1, 62], [SY0, 62], [SY0, SZ - 1.3]], w=229.5, at=[192.35, CY, 0]),
                dict(side=[q(47.6, 2.0), q(88.3, 2.0), [88.3, 84], [47.6, 84]], w=6, at=[308.6, CY, 0]),
                dict(side=[q(116.5, 2.0), q(166.0, 2.0), [166.0, 84], [116.5, 84]], w=6, at=[308.6, CY, 0]),
                dict(side=[q(47.6, 5.0), q(166.0, 5.0), [166.0, 80], [47.6, 80]], w=2, at=[308.0, CY, 0]),
                dict(
                    side=[q(BZ.y0, -0.5), q(LY0, BD), q(LY1, BD), q(BZ.y1, -0.5)],
                    w=300,
                    at=[192.35, CY, 0],
                    within=dict(pts=[[111.6, 0], [268.7 + 4.4, 0], [268.7 + 4.4, 200], [111.6, 200]], d=1000, at=[192.35, CY, 0]),
                    cut=True,
                ),
            ]
        ),
    ),
    detail=[
        "Slab that leans 13.1 degrees; at the player it runs 3 mm below the deck.",
        "Sunk frame 160.9 x 95.5 mm in plan round the LCD.",
        "Right edge steps out by 4.5 mm above and below the browse ring.",
    ],
    refs=[
        ("M16", "plan"),
        ("M20", "front outline"),
        ("SIDE", "lean"),
        ("S7", "the housing alone, with its open lower end"),
        ("HERO", "frame"),
        ("REAR", "rear wall"),
    ],
    build=["Pull the end outline 229.5 mm wide.", "Sink the frame."],
    unknown=["depth of the LCD below the face: 4 +- 1 mm"],
)
P.place("display_housing", "display_housing", CX, CY, 0, parent="body")
vv = lambda y: (y - SY0) / nz
P.part(
    "lcd_bezel",
    "Sloped frame round the LCD",
    "bezel",
    dict(
        w=drw(161.0, "M16", "F1270"),
        d=drw(round(95.5 / nz, 2), "M16", "F1270 laid on the face"),
        h=est(BD, "sinks to the LCD", 1),
    ),
    look=dict(type="bezel"),
    colour="#19191b",
    finish="satin",
    refs=[("M16", "outline and window"), ("HERO", "slopes")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="floor of the housing",
        solids=[
            dict(box=[160.8, round(95.3 / nz, 2), BD]),
            dict(
                side=[
                    [round(vv(LY0) - vv(118.35) - 5.6, 2), BD + 0.01],
                    [round(vv(LY0) - vv(118.35), 2), 0],
                    [round(vv(LY0) - vv(118.35), 2), -1],
                    [round(vv(LY1) - vv(118.35), 2), -1],
                    [round(vv(LY1) - vv(118.35), 2), 0],
                    [round(vv(LY1) - vv(118.35) + 7.6, 2), BD + 0.01],
                ],
                w=300,
                within=dict(
                    pts=[[-80.2, BD + 0.01], [-76.35, 0], [-76.35, -1], [76.35, -1], [76.35, 0], [80.2, BD + 0.01]], d=300
                ),
                cut=True,
            ),
        ],
    ),
)
P.place(
    "lcd_bezel",
    "lcd_bezel",
    None,
    None,
    -BD,
    on="screen",
    uv=(round(192.35 - SX0, 2), round(vv(118.35), 2)),
    parent="display_housing",
)
P.part(
    "lcd",
    "Colour touch LCD 7 inch",
    "display",
    dict(
        w=drw(152.7, "M16", "window F1224, F1234"),
        d=drw(round(82.3 / nz, 2), "M16", "window laid on the face"),
        h=est(0.6, "thin model of the glass", 0.2),
    ),
    look=dict(type="display", style="lcd"),
    material="glass",
    colour="#0b1016",
    finish="black when off, blue and black pages when on",
    maker_part="CWX4352 (LCD), DSX1130 (touch panel)",
    refs=[("M16", "window"), ("M24", "what it shows"), ("HERO", "lit")],
)
P.place(
    "lcd", "lcd", None, None, -BD, on="screen", uv=(round(192.35 - SX0, 2), round((vv(LY0) + vv(LY1)) / 2, 2)), parent="lcd_bezel"
)
P.part(
    "display_sheet",
    "Key sheet of the display housing",
    "panel",
    dict(
        w=drw(227.2, "M16", "F1591"),
        d=drw(round(118.9 / nz, 2), "M16", "F1590 laid on the face"),
        h=est(0.5, "printed sheet", 0.2),
    ),
    look=dict(type="panel"),
    material="printed sheet",
    colour="#101012",
    finish="satin black",
    maker_part="DAH3078 (est)",
    refs=[("M16", "outline"), ("S7", "number 13: shape of an L round the LCD")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="0.5 below the face",
        solids=[
            dict(
                xy=[
                    [round(x - 192.2, 2), round(vv(y) - vv(106.3), 2)]
                    for x, y in (
                        (78.6, 47.1),
                        (305.8, 47.1),
                        (305.8, 69.3),
                        (111.2, 69.3),
                        (110.7, 69.8),
                        (110.7, 165.8),
                        (78.6, 165.8),
                    )
                ],
                h=0.5,
            )
        ],
    ),
)
P.place(
    "display_sheet",
    "display_sheet",
    None,
    None,
    -0.5,
    on="screen",
    uv=(round(192.2 - SX0, 2), round(vv(106.3), 2)),
    parent="display_housing",
)


def bar_key(id, name, x, y, w0, w1, num, refs, body="#121213", frame="#d7d28a"):
    a = S(x, y, w0)
    w, d = float(a.w), float(a.h) / nz
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=drw(round(d, 2), "M16", "laid on the face"), h=hp(KEYH, "key top")),
        look=dict(type="button", style="framed"),
        light=dict(colour=frame, where="clear frame round the key"),
        colour=body,
        finish="satin cap in a clear lit frame",
        maker_part=num,
        motion=dict(kind="press", axis="normal", travel_mm=est(0.4, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.3,
            base="sheet",
            solids=[
                dict(inset=[[0, 0], [0, 0.9], [0.35, 1.2]], w=round(w, 2), d=round(d, 2), r=0.9, colour=frame, glow=0.7),
                dict(inset=[[0, 0], [0, 1.2], [0.3, 1.4]], w=round(w - w1, 2), d=round(d - w1, 2), r=0.6, colour=body),
            ],
        ),
        refs=refs,
        build=["Clear frame, black cap inside it."],
    )


R1 = [("M16", "plan"), ("HERO", "lit frames"), ("TOP", "lit frames")]
for y, t, k, c in (
    (59.7, "rekordbox", "key_device_white", "#e8e8e8"),
    (74.7, "LINK", "key_device_blue", "#4a64ff"),
    (89.0, "USB", "key_device", "#d7d28a"),
    (103.7, "SD", "key_device", "#d7d28a"),
    (118.2, "DISC", "key_device", "#d7d28a"),
):
    if k not in P.parts:
        bar_key(
            k,
            "Device select key (" + {"#e8e8e8": "white", "#4a64ff": "blue"}.get(c, "yellow") + " frame)",
            95.0,
            y,
            13.0,
            1.6,
            "DAC3113 to DAC3118 (display keys)",
            R1,
            frame=c,
        )
    P.put(k, f"source.{t.lower()}", S(95.0, y, 13.0), "source", f"{t} source", on="screen", label=t)
bar_key("key_mode", "Browse mode key", 139.5, 59.7, 30.0, 1.8, "DAC2807", R1)
for x, t in ((139.5, "BROWSE"), (175.1, "TAG LIST"), (210.7, "INFO"), (246.2, "MENU")):
    P.put("key_mode", f"display.{t.lower().replace(' ', '_')}", S(x, 59.7, 30.0), "display", f"{t} page", on="screen", label=t)
dome = [dict(cyl=[9.7, 0.45], bevel=0.2, colour="#2c2c2e"), dict(rz=[[0, 0], [4.15, 0], [4.15, 0.9], [3.3, 1.5], [0, 1.8]])]
P.part(
    "key_time",
    "TIME MODE / AUTO CUE key",
    "button",
    dict(dia=S(95.1, 138.1, 8.3).w, h=hp(1.8, "key top")),
    look=dict(type="button", style="round"),
    colour="#1a1a1c",
    finish="satin",
    profile=dict(kind="shell", c="drw", src="M16", tol=0.3, base="sheet", solids=dome),
    refs=[("M16", "plan"), ("HERO", "domed")],
)
P.part(
    "key_quantize",
    "QUANTIZE key",
    "button",
    dict(dia=S(95.2, 155.5, 7.3).w, h=hp(1.8, "key top")),
    look=dict(type="button", style="round", light="#ff2a2a"),
    colour="#1a1a1c",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="sheet",
        solids=[
            dict(cyl=[9.0, 0.45], bevel=0.2, colour="#2c2c2e"),
            dict(rz=[[0, 0], [3.65, 0], [3.65, 0.9], [2.9, 1.5], [0, 1.8]]),
            dict(cyl=[2.7, 0.1], at=[0, 0, 1.78], colour="#ff2a2a", glow=1.0),
        ],
    ),
    refs=[("M16", "plan"), ("TOP", "red lens")],
)
P.put("key_time", "display.time_mode", S(95.1, 138.1, 8.3), "display", "TIME MODE / AUTO CUE", on="screen", label="TIME")
P.put("key_quantize", "display.quantize", S(95.2, 155.5, 7.3), "display", "QUANTIZE", on="screen", label="QUANTIZE")
BRX, BRY = 290.2, 102.5
P.part(
    "browse_plate",
    "Dished plate round the browse dial",
    "bezel",
    dict(
        w=drw(33.0, "M16", "x 273.8 to 306.4", 0.5),
        d=drw(round(96.5 / nz, 1), "M16", "y 69.6 to 166.1"),
        h=est(0.5, "sheet over the housing", 0.3),
    ),
    look=dict(type="bezel"),
    colour="#2a2a2c",
    finish="brushed dark metal look",
    maker_part="DAH3079 (est)",
    refs=[("M16", "outline"), ("HERO", "plate"), ("S7", "number 14")],
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.6,
        base="face of the housing",
        solids=[dict(box=[32.6, round(96.5 / nz, 2), 0.5], r=0.8)],
    ),
)
P.place(
    "browse_plate",
    "browse_plate",
    None,
    None,
    -0.5,
    on="screen",
    uv=(round(290.1 - SX0, 2), round(vv(117.85), 2)),
    parent="display_housing",
)


def quarter(id, x, y, sx, sy, num, name):
    f = S(x, y, 12.6)
    w, d = float(f.w), float(f.h) / nz
    ox, oy = round(BRX - float(f.x), 2), round((BRY - float(f.y)) / nz, 2)
    P.part(
        id,
        name,
        "button",
        dict(w=f.w, d=drw(round(d, 2), "M16", "laid on the face"), h=hp(2.2, "key top", 0.7)),
        look=dict(type="button", style="square"),
        colour="#4b4c4f",
        finish="brushed grey",
        maker_part=num,
        motion=dict(kind="press", axis="normal", travel_mm=est(0.5, "tact switch", 0.3)),
        refs=[("M16", "outline"), ("HERO", "shape"), ("S7", "numbers 6, 10 and 11")],
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.5,
            base="face of the housing",
            solids=[
                dict(inset=[[0, 0], [0, 1.7], [0.5, 2.2]], w=round(w, 2), d=round(d, 2), r=0.6),
                dict(cyl=[37.6, 8], at=[ox, oy, -1], cut=True),
            ],
        ),
    )
    return f


for id, x, y, n, l, num in (
    ("key_back", 282.9, 79.6, "BACK", "BACK", "DAC3113 to DAC3118 (display keys)"),
    ("key_tag", 297.4, 79.6, "TAG TRACK / REMOVE", "TAG TRACK", "DAC3113 to DAC3118 (display keys)"),
    ("key_filter", 282.9, 125.0, "TRACK FILTER / EDIT", "TRACK FILTER", "DAC3113 to DAC3118 (display keys)"),
    ("key_shortcut", 297.4, 125.0, "SHORTCUT", "SHORT", "DAC3113 to DAC3118 (display keys)"),
):
    P.put(id, "display." + id[4:], quarter(id, x, y, 0, 0, num, n + " key"), "display", n, on="screen", label=l)
P.part(
    "browse_ring",
    "Lens ring round the browse dial",
    "ring",
    dict(dia=S(BRX, BRY, 37.0).w, h=hp(2.4, "crown of the ring", 0.7)),
    look=dict(type="ring"),
    light=dict(colour="#f2f6ff", where="inner clear band"),
    colour="#0f0f10",
    finish="gloss black outside, clear band inside",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="face of the housing",
        solids=[
            dict(rz=[[15.2, 0], [18.5, 0], [18.3, 1.4], [16.6, 2.4], [15.2, 2.3], [15.2, 0]]),
            dict(rz=[[12.6, 0], [15.2, 0], [15.2, 2.2], [13.5, 1.9], [12.6, 0.6], [12.6, 0]], colour="#f2f6ff", glow=0.8),
        ],
    ),
    refs=[("M16", "ellipses 37.0 and 27.0"), ("HERO", "white band")],
)
P.place("browse_ring", "browse_ring", S(BRX, BRY, 37.0).x, S(BRX, BRY, 37.0).y, 0, on="screen", parent="browse_plate")
bh = 14.3
P.part(
    "browse_dial",
    "Browse dial (rotary selector)",
    "encoder",
    dict(
        dia=drw(21.6, "M16", "F1428"),
        h=drw(bh, "M20", "middle of its top at z 110.6 over y 105.7, through the lean", 0.8),
        top_dia=S(290.2, 104.8, 15.0).w,
    ),
    look=dict(type="encoder", style="push", cap_color="#9c9da0", body_color="#8d8e90"),
    colour="#8d8e90",
    finish="spun aluminium with scallops",
    maker_part="DAA1365",
    motion=dict(kind="rotate+press", axis="normal", detents=est(24, "usual encoder", 12)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="face of the housing",
        solids=[
            dict(rz=[[0, 0], [10.8, 0], [10.3, 1.0], [9.7, bh - 1.4], [8.6, bh - 0.3], [0, bh - 0.3]], metal=True),
            *[
                dict(
                    cyl=[3.4, bh + 1],
                    at=[round(11.2 * math.sin(math.radians(a)), 2), round(-11.2 * math.cos(math.radians(a)), 2), 1.2],
                    cut=True,
                )
                for a in range(0, 360, 24)
            ],
            dict(rz=[[0, bh - 0.4], [7.5, bh - 0.4], [7.5, bh - 0.15], [7.0, bh], [0, bh - 0.25]], colour="#a4a5a8", metal=True),
        ],
    ),
    refs=[("M16", "outlines"), ("M20", "top ellipse"), ("HERO", "all metal, scallops")],
)
P.put("browse_dial", "display.browse_dial", S(BRX, BRY, 37.0), "display", "Rotary selector (turn, push = enter)", on="screen")

# ---- jog ------------------------------------------------------------------------------------------------------------------------
JX, JY = 192.35, 306.92
C0 = S(JX, JY, 216.0)
cone = lambda r: (102.2 - r) * 14.94 / 15.15
NX = "same part number as on the CDJ-2000NXS; its drawn circles 166.6, 208 and 216 mm are the same here"
P.part(
    "jog_ring",
    "Jog dial ring with finger dimples",
    "jog",
    dict(dia=photo(204.4, "HERO", NX, 0.5), h=photo(14.94, "HERO", NX, 0.5)),
    dims=dict(dimples=24, dimple_dia=est(17.9, NX, 0.4), top_dia=174.0),
    look=dict(type="jog_ring", dot_color="#3a3a3b"),
    material="ABS (est)",
    colour="#4c4c4a",
    finish="dark translucent grey, satin",
    maker_part="DNK4068 (Jog B)",
    profile=dict(
        kind="shell",
        c="photo",
        src="HERO",
        tol=0.5,
        base="panel",
        solids=[
            dict(rz=[[86.4, 0], [102.2, 0], [102.2, 0.6], [87.4, 14.5], [86.9, 14.94], [86.4, 14.94], [86.4, 0]]),
            *[
                dict(
                    ball=55.4,
                    at=[
                        round((94.6 + 25.9 * math.sin(math.radians(44.6))) * math.sin(math.radians(a)), 2),
                        round(-(94.6 + 25.9 * math.sin(math.radians(44.6))) * math.cos(math.radians(a)), 2),
                        round(cone(94.6) + 25.9 * math.cos(math.radians(44.6)) - 27.7, 2),
                    ],
                    cut=True,
                )
                for a in range(0, 360, 15)
            ],
        ],
        dots=[
            dict(r=r, count=24, dia=3.5, top_dia=2.5, z=round(cone(r), 2), lean_deg=44.6, rise=0.7, first_deg=a)
            for r, a in ((88.8, 5.6), (94.3, 7.45), (99.8, 9.25))
        ],
    ),
    detail=[
        "24 round dimples of 17.9 mm, 1.5 mm deep (est), one every 15 degrees.",
        "Three small round knobs between each two dimples.",
    ],
    refs=[
        ("TOP", "dimples and dots, counted: 24 round, one straight below"),
        ("HERO", "shape"),
        ("M20", "dimples seen from the front"),
    ],
    build=["Revolve the flank.", "Cut 24 balls.", "Set 72 domes."],
    unknown=["depth of the dimples: 1.5 +- 0.5 mm"],
)
P.part(
    "jog_plate",
    "Jog plate",
    "platter",
    dict(dia=photo(170.6, "HERO", NX, 0.5), h=photo(18.01, "SIDE", "top at z 105.3 +- 0.4 in the side picture", 0.4)),
    dims=dict(window_dia=S(JX, JY, 79.4).w),
    look=dict(type="jog", cap_color="#a4a4a2"),
    material="aluminium",
    colour="#a4a4a2",
    finish="fine turned, clear rim that glows white or red",
    maker_part="DAH2609 (panel), DXA2159 (dial A)",
    profile=dict(
        kind="shell",
        c="photo",
        src="SIDE",
        tol=0.4,
        base="panel",
        solids=[
            dict(rz=[[39.7, 10], [83.4, 10], [83.4, 18.01], [39.7, 18.01], [39.7, 10]], colour="#a4a4a2", metal=True),
            dict(
                rz=[[83.4, 10], [86.2, 10], [86.2, 15.0], [85.3, 16.63], [83.9, 18.01], [83.4, 18.01], [83.4, 10]],
                colour="#cfe0ea",
                glow=0.45,
            ),
        ],
    ),
    motion=dict(kind="rotate+press", axis="z", range_deg=360),
    refs=[("M16", "circles 166.6 and 79.4"), ("SIDE", "height"), ("TOP", "colour"), ("SETF", "red rim")],
    build=["Turned disc with a clear bevelled rim."],
)
P.part(
    "jog_display",
    "Jog display window",
    "display",
    dict(dia=S(JX, JY, 79.4).w, h=est(1.0, "clear cover", 0.4)),
    look=dict(type="display", style="round"),
    material="clear plate over a round display",
    colour="#060607",
    finish="gloss black",
    maker_part="DAH2609",
    refs=[("M16", "circle 79.4"), ("TOP", "glowing segments")],
)
P.part(
    "jog_well",
    "Bezel round the jog",
    "bezel",
    dict(dia=C0.w, h=est(4.25, "step down to the ring", 1)),
    look=dict(type="bezel"),
    colour="#8f9194",
    finish="bright satin metal look",
    profile=dict(
        kind="revolve",
        rz=[[102.7, 0], [108.0, 0], [108.0, 4.0], [107.6, 4.25], [105.0, 4.0], [103.0, 1.5], [102.7, 0]],
        base="4 below the panel",
        c="drw",
        src="M16",
        tol=0.5,
    ),
    refs=[("M16", "circles 216 and 208"), ("HERO", "bright ring")],
    unknown=["depth of the step"],
)
P.place("jog_well", "jog_well", C0.x, C0.y, H - 4.0, parent="body")
P.put("jog_ring", "deck.jog_ring", C0, "deck", "Jog dial, ring")
P.put("jog_plate", "deck.jog", C0, "deck", "Jog dial, touch plate")
P.place("jog_display", "jog_display", C0.x, C0.y, H + 16.9, parent="deck.jog")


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
        profile=dict(kind="shell", c="drw", src="M16", tol=0.3, base="panel", solids=base),
        refs=refs,
        **k,
    )


def big_key(id, name, y, light):
    f = S(55.3, y, 36.9)
    P.part(
        id,
        name,
        "button",
        dict(dia=S(55.3, y, 29.4).w, h=hp(3.4, "cap top")),
        dims=dict(opening_dia=37.2, lens_dia=f.w),
        look=dict(type="button", style="transport", light=light),
        light=dict(colour=light, where="lens ring round the cap"),
        material="aluminium cap on ABS",
        colour="#a9a9a8",
        finish="spun aluminium with a turned rim",
        maker_part="DXB2170 (key), DNK5315 (lens ring)",
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.3,
            base="panel",
            solids=[
                dict(
                    rz=[[0, -2], [14.7, -2], [14.7, 2.9], [14.2, 3.35], [13.7, 3.4], [13.5, 3.25], [0, 3.25]],
                    colour="#a9a9a8",
                    metal=True,
                ),
                dict(
                    rz=[[15.2, -2], [18.4, -2], [18.4, 0.55], [17.0, 1.5], [15.8, 1.5], [15.2, 0.6], [15.2, -2]],
                    colour=light,
                    glow=0.8,
                ),
            ],
        ),
        detail=["Black gap of 0.5 mm between cap and lens ring."],
        refs=[("M16", "circles"), ("HERO", "lit ring, spun cap")],
        build=["Revolve cap and ring.", "Turned lines from the middle."],
    )


big_key("key_play", "PLAY / PAUSE key", 424.6, "#1fe08a")
big_key("key_cue", "CUE key", 378.6, "#ff8a1a")
P.put("key_play", "deck.play", S(55.3, 424.6, 36.9), "transport", "Play / pause", label="PLAY / PAUSE")
P.put("key_cue", "deck.cue", S(55.3, 378.6, 36.9), "transport", "Cue", label="CUE")
PWD = dict(w=drw(37.9, "M16", "recess"), d=drw(17.6, "M16", "recess"))


def pair_well(id, name, refs):
    P.part(
        id,
        name,
        "bezel",
        dict(**PWD, h=est(1.2, "shallow groove", 0.4)),
        dims=dict(opening_w=37.9, opening_d=17.6, opening_corner_r=8.7),
        look=dict(type="bezel"),
        colour="#1b1b1d",
        finish="satin",
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.4,
            base="0.9 below the panel",
            solids=[
                dict(inset=[[0, 0], [0, 0.8], [0.4, 1.0]], w=37.8, d=17.5, r=8.7),
                dict(cyl=[15.4, 6], at=[-10.15, 0, -2], cut=True),
                dict(cyl=[15.4, 6], at=[10.15, 0, -2], cut=True),
            ],
        ),
        refs=refs,
    )


pair_well("pair_well", "Recess round a pair of search keys", [("M16", "outline"), ("HERO", "edge")])
round_key(
    "key_search",
    "Search key",
    45.6,
    313.5,
    12.2,
    2.1,
    "DAC3129 or DAC3130 (est)",
    [("M16", "circles"), ("HERO", "spun black face")],
    colour="#29292b",
    finish="spun black",
    light=dict(colour="#ffae20", where="arrows"),
    hole=14.0 if S(45.6, 313.5, 14.0, need=False) else 15.4,
)
for y, n, i in ((313.5, "Track search", "track"), (340.3, "Search", "search")):
    P.place("pair_well", f"pair_well_{i}", drw(55.75, "M16", "middle of the pair"), S(45.6, y, 15.4).y, H - 0.9, parent="body")
    for x, s, t in ((45.6, "back", "back"), (65.9, "fwd", "forward")):
        P.put("key_search", f"transport.{i}_{s}", S(x, y, 15.4), "transport", f"{n} {t}", label=n.upper())
f = S(55.9, 146.8, 18.0)
P.part(
    "key_hotcue",
    "HOT CUE key",
    "button",
    dict(w=f.w, d=f.h, h=hp(3.0, "key top", 0.6)),
    dims=dict(opening_w=22.0, opening_d=12.4, opening_corner_r=1.0),
    look=dict(type="button", style="framed"),
    colour="#2b2b2d",
    finish="satin top with a lit line round it",
    maker_part="DAC3134 (est)",
    light=dict(colour="#7ddc4a", where="line round the top, colour by cue"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="panel",
        solids=[
            dict(inset=[[0, -2], [0, 0.5], [1.6, 2.8]], w=21.2, d=11.6, r=1.0, colour="#101011"),
            dict(inset=[[0, 1], [0, 2.9]], w=18.0, d=8.7, r=0.6, colour="#5fc8d8", glow=0.6),
            dict(inset=[[0, 1], [0, 3.0]], w=17.0, d=7.7, r=0.5),
        ],
    ),
    refs=[("M16", "top outline 18.0 x 8.7"), ("CCUE", "close up"), ("HERO", "lit line, dark flanks")],
    unknown=["outline of the foot of the key: 21 x 11.6 +- 0.8 mm"],
)
for y, t, u_ in ((146.8, "A", "E"), (171.9, "B", "F"), (196.6, "C", "G"), (221.5, "D", "H")):
    P.put("key_hotcue", f"hotcue.{t.lower()}", S(55.9, y, 18.0), "hot_cue", f"Hot cue {t} / {u_}", label=t)
P.part(
    "bank_well",
    "Recess of the BANK keys",
    "bezel",
    dict(w=photo(37.2, "TOP", "recess", 0.5), d=photo(11.6, "TOP", "recess", 0.5), h=est(1.2, "shallow groove", 0.4)),
    dims=dict(opening_w=37.2, opening_d=11.6, opening_corner_r=5.8),
    look=dict(type="bezel"),
    colour="#1b1b1d",
    finish="satin",
    profile=dict(
        kind="shell",
        c="photo",
        src="TOP",
        tol=0.5,
        base="0.9 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [0.4, 1.0]], w=37.1, d=11.5, r=5.7),
            dict(cyl=[9.1, 6], at=[-13.2, 0, -2], cut=True),
            dict(cyl=[9.1, 6], at=[13.0, 0, -2], cut=True),
            dict(box=[7.6, 9.4, 6], at=[0, 0, -2], cut=True),
        ],
    ),
    refs=[("TOP", "outline"), ("HERO", "recess")],
)
P.place("bank_well", "bank_well", photo(56.1, "TOP", "middle", 0.4), S(42.9, 246.4, 9.0).y, H - 0.9, parent="body")
round_key(
    "key_bank",
    "BANK key",
    42.9,
    246.4,
    6.5,
    2.2,
    "DAC3147 to DAC3149 (est)",
    [("M16", "circles 9.0, 6.5 and lens 2.9"), ("HERO", "dome with a blue lens")],
    hole=9.0,
    lens=(2.9, "#3f7dff"),
    solids=[dict(rz=[[3.3, -2], [4.45, -2], [4.45, 0.1], [3.9, 1.2], [3.3, 1.6], [3.3, -2]], colour="#141416")],
)
P.put("key_bank", "hotcue.bank_a_d", S(42.9, 246.4, 9.0), "hot_cue", "Hot cue bank A to D", label="BANK")
P.put(
    "key_bank",
    "hotcue.bank_e_h",
    (photo(69.1, "TOP", "middle, 26.2 mm from the left one", 0.3), S(42.9, 246.4, 9.0).y),
    "hot_cue",
    "Hot cue bank E to H",
    label="BANK",
)
P.part(
    "key_call_delete",
    "CALL / DELETE key",
    "button",
    dict(w=photo(7.4, "TOP", "key", 0.3), d=photo(9.2, "TOP", "key", 0.3), h=hp(1.6, "key top", 0.6)),
    look=dict(type="button", style="square"),
    colour="#1f1f21",
    finish="gloss black, bevelled",
    profile=dict(
        kind="shell",
        c="photo",
        src="TOP",
        tol=0.4,
        base="panel",
        solids=[dict(inset=[[0, -2], [0, 0.9], [0.8, 1.6]], w=7.4, d=9.2, r=0.7)],
    ),
    refs=[("TOP", "plan"), ("HERO", "shape")],
)
P.put(
    "key_call_delete",
    "hotcue.call_delete",
    (photo(56.2, "TOP", "middle", 0.3), S(42.9, 246.4, 9.0).y),
    "hot_cue",
    "Hot cue call / delete",
    label="CALL/",
)
round_key(
    "key_loop",
    "Loop IN / OUT key",
    91.5,
    192.1,
    13.2,
    1.2,
    "DAC2470",
    [("M16", "circles"), ("HERO", "lit amber")],
    colour="#e9a544",
    finish="clear cap, frosted, lit amber",
    hole=17.9,
    light=dict(colour="#ffb347", where="whole cap"),
    solids=[dict(rz=[[7.2, -2], [8.9, -2], [8.9, 0.2], [8.4, 0.7], [7.5, 0.7], [7.2, 0.3], [7.2, -2]], colour="#17171a")],
)
round_key(
    "key_reloop",
    "RELOOP / EXIT key",
    147.5,
    192.1,
    8.1,
    -0.2,
    "DAC2471",
    [("M16", "circles"), ("HERO", "cone and amber lens")],
    hole=16.7,
    lens=(3.0, "#ffae40"),
    solids=[
        dict(rz=[[4.65, -2.6], [8.3, -0.4], [8.35, 0.1], [7.8, 0.3], [4.65, -1.5], [4.65, -2.6]], colour="#59595b", metal=True)
    ],
)
P.put("key_loop", "loop.in", S(91.5, 192.1, 17.9), "loop", "Loop in / in adjust", label="IN/CUE")
P.put("key_loop", "loop.out", S(117.4, 192.1, 17.9), "loop", "Loop out / out adjust", label="OUT")
P.put("key_reloop", "loop.reloop", S(147.5, 192.1, 16.7), "loop", "Reloop / exit", label="RELOOP/EXIT")
round_key(
    "key_small",
    "Small round key",
    91.8,
    217.0,
    8.1,
    1.7,
    "DAC2472",
    [("M16", "circles"), ("HERO", "domed face")],
    hole=9.2,
    dish=-0.3,
)
round_key(
    "key_slip",
    "SLIP key with a red lens",
    91.8,
    236.6,
    8.1,
    1.7,
    "DAC2865",
    [("M16", "circles"), ("HERO", "red lens")],
    hole=9.2,
    lens=(3.0, "#ff2a20"),
)
round_key(
    "key_mt",
    "MASTER TEMPO key with a red lens",
    329.5,
    292.0,
    8.9,
    1.7,
    "DAC2474",
    [("M16", "circles"), ("HERO", "red lens")],
    hole=10.3,
    lens=(3.0, "#ff2a20"),
)
SM = lambda x, y: S(x, y, 9.2, tol=1.0, need=False) or S(x, y, 9.3, tol=1.0)
P.put("key_small", "loop.beat", SM(91.8, 217.0), "loop", "4 / 8 BEAT, loop cutter", label="LOOP CUTTER")
P.put("key_slip", "loop.slip", SM(91.8, 236.6), "loop", "SLIP", label="SLIP")
for x, i, n, l in (
    (240.0, "call_back", "Cue / loop call back, loop 1/2X", "CALL"),
    (258.0, "call_fwd", "Cue / loop call forward, loop 2X", "CALL"),
    (297.6, "memory", "Cue / loop memory", "MEMORY"),
):
    P.put("key_small", f"cue_loop.{i}", SM(x, 192.1), "cue_loop", n, label=l)
round_key(
    "key_delete",
    "DELETE key",
    279.5,
    192.1,
    8.1,
    -1.0,
    "DAC2467 (est)",
    [("M16", "circles"), ("HERO", "cone")],
    hole=14.7,
    solids=[
        dict(rz=[[4.6, -2.8], [7.3, -0.6], [7.35, 0.1], [6.8, 0.35], [4.6, -1.7], [4.6, -2.8]], colour="#5a5b5d", metal=True)
    ],
)
P.put("key_delete", "cue_loop.delete", S(279.5, 192.1, 14.7), "cue_loop", "Cue / loop delete", label="DELETE")
round_key(
    "key_tempo_reset",
    "TEMPO RESET key",
    297.7,
    365.9,
    6.8,
    -1.4,
    "DAC2475",
    [("M16", "circles"), ("HERO", "deep cone")],
    hole=13.3,
    solids=[dict(rz=[[3.95, -2.9], [6.5, -0.7], [6.65, 0.1], [6.1, 0.35], [3.95, -1.8], [3.95, -2.9]], colour="#4a4a4c")],
)
P.put("key_tempo_reset", "tempo.reset", S(297.7, 365.9, 13.3), "tempo", "TEMPO RESET", label="TEMPO")
round_key(
    "key_range",
    "TEMPO range key",
    329.5,
    267.9,
    8.1,
    1.4,
    "DAC2474",
    [("M16", "circles"), ("HERO", "metal look")],
    colour="#77777a",
    metal=True,
    finish="spun grey",
    hole=10.3,
)
P.put("key_range", "tempo.range", S(329.5, 267.9, 10.3), "tempo", "TEMPO range", label="TEMPO")
P.put("key_mt", "tempo.master_tempo", S(329.5, 292.0, 10.3), "tempo", "MASTER TEMPO", label="MASTER")
for id, n, x, c in (("key_sync", "BEAT SYNC key", 319.4, "#dfe9ff"), ("key_master", "BEAT SYNC MASTER key", 339.6, "#ffab2e")):
    round_key(
        id,
        n,
        x,
        243.9,
        13.0,
        1.8,
        "DAC2810",
        [("M16", "circles"), ("HERO", "spun face with a clear field, lit")],
        colour="#a9a9a8",
        metal=True,
        finish="spun aluminium look",
        hole=14.0 if S(x, 243.9, 14.0, need=False) else 15.4,
        light=dict(colour=c, where="field with the word"),
        solids=[dict(box=[10.6, 4.3, 0.08], at=[0, 0, 1.8], r=0.5, colour=c, glow=0.7)],
    )
pair_well("sync_well", "Recess round SYNC and MASTER", [("M16", "same outline as the pair of search keys")])
P.place("sync_well", "sync_well", drw(329.5, "M16", "middle of the pair"), S(319.4, 243.9, 15.4).y, H - 0.9, parent="body")
P.put("key_sync", "sync.sync", S(319.4, 243.9, 15.4), "sync", "BEAT SYNC", label="SYNC")
P.put("key_master", "sync.master", S(339.6, 243.9, 15.4), "sync", "SYNC MASTER", label="MASTER")
f = S(66.7, 84.1, 11.2)
round_key(
    "key_usb_stop",
    "USB STOP key",
    66.7,
    84.1,
    7.1,
    1.0,
    "DAC2477 (est)",
    [("M16", "circles"), ("TOP", "metal ring")],
    hole=11.2,
    solids=[
        dict(
            rz=[[4.1, -2], [5.55, -2], [5.55, 0.1], [5.0, 0.5], [4.35, 0.5], [4.1, 0.2], [4.1, -2]], colour="#3c3c3e", metal=True
        )
    ],
)
P.put("key_usb_stop", "media.usb_stop", f, "media", "USB STOP", label="STOP")
P.part(
    "eject_guard",
    "Guard ring of the eject key",
    "ring",
    dict(dia=S(329.5, 91.4, 23.7).w, h=hp(2.0, "crown of the ring")),
    dims=dict(opening_dia=23.5),
    look=dict(type="ring"),
    material="metal look on ABS",
    colour="#5b5c5e",
    finish="satin metal",
    maker_part="DNK3958 (est)",
    profile=dict(
        kind="revolve",
        rz=[[7.7, -2.5], [11.85, -2.5], [11.85, 0.4], [10.7, 1.8], [10.3, 2.0], [9.9, 1.8], [7.7, -1.2], [7.7, -2.5]],
        base="panel",
        c="drw",
        src="M16",
        tol=0.4,
    ),
    refs=[("M16", "circles 23.7 and 15.0"), ("HERO", "bright ring")],
)
P.place("eject_guard", "eject_guard", S(329.5, 91.4, 23.7).x, S(329.5, 91.4, 23.7).y, H, parent="body")
round_key(
    "key_eject",
    "DISC EJECT key",
    329.5,
    91.4,
    13.5,
    0.9,
    "DAC2476",
    [("M16", "circles"), ("HERO", "sign")],
    hole=15.0,
    light=dict(colour="#d9e86a", where="eject sign"),
    colour="#4a4b4d",
    metal=True,
    finish="spun dark metal",
)
P.put("key_eject", "media.eject", S(329.5, 91.4, 15.0), "media", "DISC EJECT", label="DISC EJECT")

# JOG MODE bay
B = S(329.4, 212, 39.5)
P.part(
    "mode_bay",
    "Bay of the JOG MODE key",
    "bezel",
    dict(w=B.w, d=B.h, h=est(1.5, "floor plate", 0.4)),
    dims=dict(opening_w=B.w, opening_d=B.h, opening_corner_r=1.2),
    look=dict(type="bezel"),
    colour="#161618",
    finish="satin, bright edge",
    maker_part="DNK5317",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="2.6 below the panel",
        solids=[
            dict(box=[39.4, 18.2, 0.8], r=1.2),
            dict(inset=[[0, 0.5], [0, 2.3], [0.4, 2.6]], w=39.4, d=18.2, r=1.2),
            dict(box=[37.0, 15.9, 4], at=[0, 0, 0.8], r=0.8, cut=True),
        ],
    ),
    refs=[("M16", "outline"), ("HERO", "frame")],
)
P.place("mode_bay", "mode_bay", B.x, B.y, H - 2.6, parent="body")
for id, n, y, c, i in (("lens_vinyl", "VINYL", 207.8, "#3d6bff", "vinyl"), ("lens_cdj", "CDJ", 215.5, "#e9ef4a", "cdj")):
    f = S(319.1, y, 14.5)
    P.part(
        id,
        f"{n} lens",
        "lens",
        dict(w=f.w, d=f.h, h=est(1.0, "lens", 0.4)),
        look=dict(type="lens"),
        light=dict(colour=c, where="whole lens"),
        colour=c,
        finish="clear, lit",
        maker_part="DNK5317",
        refs=[("M16", "plan"), ("HERO", "lit")],
    )
    P.put(id, f"jog_mode.{i}_lamp", f, "jog_mode", f"{n} lamp", h_seat=-1.8, label=n, z_base=H - 1.8)
K = S(337.7, 211.8, 15.4)
P.part(
    "key_jog_mode",
    "JOG MODE key",
    "button",
    dict(w=K.w, d=K.h, h=hp(0.6, "key top against the panel", 0.6)),
    look=dict(type="button", style="square"),
    colour="#1a1a1c",
    finish="gloss black with a bevel",
    maker_part="DAC2473",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="panel",
        solids=[dict(inset=[[0, -2], [0, -0.1], [0.6, 0.6]], w=15.4, d=12.4, r=0.8)],
    ),
    refs=[("M16", "plan"), ("HERO", "bevel and lettering")],
)
P.put("key_jog_mode", "jog_mode.key", K, "jog_mode", "JOG MODE", label="JOG")

# knobs
KX, KY, KY2 = 329.5, 157.2, 184.8
flute = [
    [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
    for i in range(18)
    for a, r in ((20 * i - 5.5, 6.75), (20 * i - 3, 6.2), (20 * i + 3, 6.2), (20 * i + 5.5, 6.75))
]
P.part(
    "knob_vinyl",
    "VINYL SPEED ADJUST knob",
    "knob",
    dict(dia=S(KX, KY, 14.2).w, h=photo(14.8, "SIDE", "top at z 102", 0.5), top_dia=S(KX, KY, 11.2).w),
    dims=dict(pointer_w=1.1, flutes=18),
    look=dict(type="knob", style="pointer", cap_color="#2b2b2d", body_color="#232325"),
    material="soft touch plastic",
    colour="#262628",
    finish="matt, white pointer over the edge",
    maker_part="DAA1303",
    motion=dict(kind="rotate", axis="z", range_deg=est(270, "as on the CDJ-2000NXS", 10)),
    profile=dict(
        kind="shell",
        c="photo",
        src="SIDE",
        tol=0.5,
        base="panel",
        solids=[
            dict(cyl=[14.2, 2.1], bevel=0.4),
            dict(xy=flute, h=11.9, at=[0, 0, 2.0]),
            dict(rz=[[0, 13.8], [6.0, 13.8], [5.6, 14.5], [5.0, 14.8], [0, 14.8]]),
            dict(box=[1.1, 6.6, 0.12], at=[0, -2.9, 14.75], colour="#f2f2f2", r=0.3),
            dict(box=[1.1, 0.2, 10.8], at=[0, -6.72, 3.6], colour="#f2f2f2"),
        ],
    ),
    refs=[("M16", "circles and pointer"), ("SIDE", "height"), ("HERO", "flutes")],
    build=["Skirt, 18 flutes, bevelled top.", "White pointer over top and side."],
    mount="push fit on a D shaft (est)",
)
P.put(
    "knob_vinyl", "jog_mode.touch_brake", S(KX, KY, 14.2), "jog_mode", "Vinyl speed adjust TOUCH / BRAKE", label="TOUCH / BRAKE"
)
P.put(
    "knob_vinyl",
    "jog_mode.release_start",
    S(KX, KY2, 14.2),
    "jog_mode",
    "Vinyl speed adjust RELEASE / START",
    label="RELEASE / START",
)
J = S(283.6, 220.1, 16.2)
jf = [
    [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
    for i in range(24)
    for a, r in ((15 * i - 4, 7.05), (15 * i, 6.6), (15 * i + 4, 7.05))
]
P.part(
    "knob_jog_adjust",
    "JOG ADJUST knob",
    "knob",
    dict(
        dia=drw(14.1, "M16", "F2361"),
        h=photo(12.0, "HERO", "the cap stands 59 px over its foot, 7.0 px per mm of height at this place", 1.2),
        top_dia=drw(11.6, "M16", "F2364"),
    ),
    dims=dict(pointer_w=1.0, base_dia=J.w),
    look=dict(type="knob", style="pointer", cap_color="#6b6c6e", body_color="#1a1a1c"),
    material="plastic with a turned metal cap",
    colour="#1c1c1e",
    finish="turned rings on the cap, knurled side",
    maker_part="DAC2528",
    motion=dict(kind="rotate", axis="z", range_deg=est(285, "dots", 12)),
    profile=dict(
        kind="shell",
        c="photo",
        src="HERO",
        tol=1.2,
        base="panel",
        solids=[
            dict(cyl=[16.0, 0.6], bevel=0.3, colour="#101011"),
            dict(xy=jf, h=10.2, at=[0, 0, 0.5]),
            dict(rz=[[0, 10.6], [6.6, 10.6], [5.8, 11.6], [0, 11.6]], colour="#6b6c6e", metal=True),
            *[
                dict(
                    rz=[[r - 0.35, 11.5], [r, 11.5], [r, 11.85], [r - 0.35, 11.85], [r - 0.35, 11.5]],
                    colour="#38393b",
                    metal=True,
                )
                for r in (5.4, 4.6, 3.8, 3.0, 2.2, 1.4)
            ],
            dict(box=[1.0, 7.4, 0.15], at=[0, -3.3, 11.85], colour="#f2f2f2", r=0.3),
        ],
    ),
    refs=[("M16", "circles"), ("HERO", "height, rings")],
    build=["Knurled barrel, cap with turned rings, pointer."],
)
P.put("knob_jog_adjust", "jog_mode.jog_adjust", J, "jog_mode", "JOG ADJUST: weight of the jog dial", label="JOG  ADJUST")

# direction lever
L = S(50.3, 276.4, 16.8, 19.0)
P.part(
    "lever_direction",
    "DIRECTION lever SLIP REV / FWD / REV",
    "lever",
    dict(w=drw(14.7, "M16", "F2494"), d=drw(7.3, "M16", "F2494"), h=drw(13.4, "M20", "top of the lever at z 100.8", 0.5)),
    dims=dict(opening_w=L.w, opening_d=L.h, opening_corner_r=0.4, top_w=drw(10.3, "M16", "F2496")),
    look=dict(type="lever", style="rocker"),
    colour="#1f1f21",
    finish="satin black",
    maker_part="DAC3097 (lever), DNK5344 (cap)",
    motion=dict(kind="tilt", axis="x", positions=3, travel_deg=est(40, "three places", 12)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.6,
        base="panel",
        solids=[
            dict(
                side=[[-3.65, -4], [-3.65, 2], [-2.5, 13.0], [-2.0, 13.4], [2.0, 13.4], [2.5, 13.0], [3.65, 2], [3.65, -4]],
                w=20,
                within=dict(pts=[[-7.35, -4], [-7.35, 2], [-5.4, 13.4], [5.4, 13.4], [7.35, 2], [7.35, -4]], d=40),
            )
        ],
    ),
    detail=["Drawn upright in the middle place FWD.", "Dark open well in front of and behind the blade."],
    refs=[("M16", "opening, foot and top"), ("M20", "front outline"), ("HERO", "shape")],
    build=["Tapered blade."],
    unknown=["curve of its sides"],
)
P.put("lever_direction", "transport.direction", L, "transport", "Direction: slip reverse / forward / reverse", label="DIRECTION")
f = S(68.8, 283.4, 11.1, tol=1.2, need=False) or S(68.8, 283.4, None, tol=1.2)
P.part(
    "lens_rev",
    "REV lamp",
    "lens",
    dict(w=photo(11.0, "TOP", "red lens", 0.3), d=photo(5.0, "TOP", "red lens", 0.3), h=est(1.0, "flush lens", 0.4)),
    dims=dict(opening_w=11.1, opening_d=5.1, opening_corner_r=0.5),
    look=dict(type="lens"),
    light=dict(colour="#ff3b4b", where="whole lens"),
    colour="#ff3b4b",
    finish="clear, lit red",
    maker_part="DNK6491 to DNK6493 (lenses)",
    refs=[("M16", "word"), ("TOP", "lit")],
)
P.put(
    "lens_rev",
    "transport.rev_lamp",
    (drw(68.8, "M16", "middle of the word"), drw(283.4, "M16", "middle of the word")),
    "transport",
    "REV lamp",
    z_base=H - 1.0,
    label="REV",
)

# tempo slider
Y0, Y1 = 315.9, 415.9
SHT = dict(w=drw(21.8, "M16", "F890 to F891", 0.4), d=drw(125.7, "M16", "F890"))
P.part(
    "tempo_sheet",
    "Slide sheet of the tempo slider",
    "bezel",
    dict(**SHT, h=est(1.0, "floor sheet and rim", 0.3)),
    dims=dict(opening_w=21.8, opening_d=125.7, opening_corner_r=1.5),
    look=dict(type="bezel"),
    colour="#3a3a3b",
    finish="matt dark grey, white scale",
    maker_part="DAH2404",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="3.4 below the panel",
        solids=[dict(box=[21.7, 125.6, 0.6], r=1.4), dict(box=[2.0, 106.4, 4], at=[0, 0, -1], r=1.0, cut=True)],
    ),
    refs=[("M16", "outline, slot 2 x 106.4 mm"), ("HERO", "recess with a rounded edge")],
    unknown=["depth of the bay to better than 0.6 mm: 2.8 mm as on the CDJ-2000NXS (same sheet DAH2404)"],
)
P.place("tempo_sheet", "tempo_sheet", drw(329.4, "M16", "middle"), drw(365.9, "M16", "middle"), H - 3.4, parent="body")
C = S(329.4, 365.9, 18.0, 20.0)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=C.w, d=C.h, h=hp(9.0, "ridge of the cap", 0.6), color="#b9babc", line=True, line_color="#2a2a2c")),
    dims=dict(ridge_d=drw(7.0, "M16", "F990 to F991")),
    look=dict(type="pitch_fader"),
    colour="#b9babc",
    finish="bright silver",
    maker_part="DNK6188",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "TOP", "scale: 50 steps of 2 mm")),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.6,
        base="panel",
        solids=[
            dict(
                side=[
                    [-10, 0],
                    [-10, 8.6],
                    [-9.2, 9.0],
                    [-6.0, 7.6],
                    [-3.5, 5.0],
                    [-2.2, 4.4],
                    [2.2, 4.4],
                    [3.5, 5.0],
                    [6.0, 7.4],
                    [9.2, 8.6],
                    [10, 8.0],
                    [10, 0],
                ],
                w=18.0,
                round=0.4,
                metal=True,
            ),
            dict(box=[17.0, 1.0, 0.1], at=[0, 0, 4.36], colour="#2a2a2c"),
            dict(box=[1.6, 8, 6], at=[0, 0, -6], colour="#1a1a1c"),
        ],
    ),
    refs=[("M16", "plan"), ("HERO", "silver, dish between two ridges")],
    build=["Two ridges with a dish between."],
    unknown=["depth of the dish: 4 to 5 mm"],
)
P.put(
    "tempo_cap",
    "tempo.slider",
    C,
    "tempo",
    "TEMPO slider",
    slot=dict(x=329.4, y0=312.7, y1=419.1, w=2.0),
    scale=dict(x0=320.4, x1=338.4, y0=Y0, y1=Y1, ticks=51, major_every=5),
    label="TEMPO",
)
P.part(
    "led_zero",
    "Lamp at tempo 0",
    "led",
    dict(w=photo(4.6, "HERO", "lamp", 0.4), d=photo(2.1, "HERO", "lamp", 0.4), h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_w=4.7, opening_d=2.2, opening_corner_r=0.3),
    look=dict(type="led"),
    light=dict(colour="#c8d840", where="lens"),
    colour="#c8d840",
    maker_part="DNK5316",
    refs=[("HERO", "yellow, left of the 0")],
)
P.put(
    "led_zero",
    "tempo.zero_lamp",
    (photo(311.1, "HERO", "same place beside the slider as on the CDJ-2000NXS (18.3 mm left of it)", 0.6), 365.9),
    "tempo",
    "Lamp: slider at 0",
    z_base=H - 0.75,
)

# USB, SD, lamp
U = S(48.3, 70.4, 19.3)
P.part(
    "usb_cover",
    "Cover of the top USB socket in its lit frame",
    "other",
    dict(w=U.w, d=U.h, h=est(2.3, "slides open", 0.6)),
    dims=dict(opening_w=19.4, opening_d=17.2, opening_corner_r=1.0),
    look=dict(type="cover"),
    light=dict(colour="#e8f4ff", where="frame"),
    colour="#303032",
    finish="clear cover, white lit frame",
    maker_part="DNK6041 (est)",
    motion=dict(kind="slide", axis="y", travel_mm=est(12, "opens the socket", 4)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="2.4 below the panel",
        solids=[
            dict(box=[19.2, 17.0, 2.6], r=1.0, colour="#e8f4ff", glow=0.6),
            dict(box=[16.6, 14.4, 4], at=[0, 0, 1.0], r=0.6, cut=True),
            dict(box=[16.5, 14.3, 1.0], at=[0, 0, 0.6], r=0.6, colour="#39393c"),
            dict(rz=[[0, 1.5], [4.6, 1.5], [4.2, 2.1], [0, 2.3]], at=[0, 5.6, 0], within=dict(box=[14, 4.0, 5], at=[0, 5.0, 0])),
        ],
    ),
    refs=[("M16", "plan with the half round grip"), ("HERO", "lit frame"), ("SETF", "stick in it")],
)
P.put("usb_cover", "media.usb", U, "media", "USB socket (type A) under its cover", z_base=H - 2.4, label="USB")
O = S(55.3, 106.4, 35.0)
P.part(
    "sd_door",
    "SD card door",
    "other",
    dict(w=drw(34.4, "M16", "F960 less its gap"), d=drw(16.0, "M16", "F960 less its gap"), h=est(2.0, "door", 0.6)),
    dims=dict(opening_w=O.w, opening_d=19.4, opening_corner_r=0.8),
    look=dict(type="door"),
    colour="#303032",
    finish="matt",
    maker_part="DNK5308 (door), DNK6496 to DNK6498 (holder)",
    motion=dict(kind="hinge", axis="x", travel_deg=est(90, "flap", 20)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.5,
        base="2.5 below the panel",
        solids=[
            dict(box=[34.9, 19.3, 0.7], at=[0, 1.4, 0], r=0.8, colour="#141415"),
            dict(inset=[[0, 0.5], [0, 2.0], [0.3, 2.3]], w=34.3, d=15.8, r=0.6),
            dict(box=[23.6, 2.2, 1.9], at=[0.2, 9.6, 0.6], r=0.4, colour="#e6e8ea", glow=0.5),
        ],
    ),
    refs=[("M16", "plan"), ("HERO", "white lit bar in front of the door")],
)
P.put("sd_door", "media.sd", O, "media", "SD memory card slot", z_base=H - 2.5, label="SD")
P.part(
    "led_standby",
    "STANDBY lamp",
    "led",
    dict(dia=photo(1.5, "HERO", "red dot under the word", 0.3), h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_dia=1.7),
    look=dict(type="led"),
    light=dict(colour="#ff2020", where="lens"),
    colour="#ff2020",
    refs=[("TOP", "red dot"), ("HERO", "place")],
)
P.put(
    "led_standby",
    "power.standby_lamp",
    (photo(329.9, "TOP", "dot under STANDBY", 0.4), photo(70.6, "TOP", "dot between STANDBY and DISC EJECT", 0.6)),
    "power",
    "STANDBY lamp",
    z_base=H - 0.75,
    label="STANDBY",
)

# ---- front ----------------------------------------------------------------------------------------------------------------------
LF = S(192.55, 66.5, 79.7, D=F)
P.part(
    "lens_front",
    "Lamp over the disc slot",
    "lens",
    dict(w=LF.w, hgt=LF.h, protrude=est(0.8, "proud of the recess wall", 0.4)),
    look=dict(type="lens"),
    light=dict(colour="#e8f0ff", where="whole lens"),
    colour="#e8f0ff",
    finish="clear, lit white",
    profile=dict(
        kind="shell",
        c="drw",
        src="M20",
        tol=0.3,
        base="recess wall",
        solids=[dict(xy=[[round(a - float(LF.x), 2), round(-(b - float(LF.y)), 2)] for a, b in LF.pts], h=0.8)],
    ),
    refs=[("M20", "outline"), ("HERO", "lit"), ("SETF", "lit")],
)
P.put("lens_front", "front.disc_lamp", (LF.x, LF.y), "front", "Disc slot lamp", face="front", face_y=441.8)
SL = S(192.55, 52.4, 122.1, D=F)
P.part(
    "disc_slot",
    "Disc slot with its lips",
    "other",
    dict(w=SL.w, hgt=SL.h, protrude=est(0.3, "felt lips", 0.2)),
    dims=dict(depth=est(120, "disc goes in", 20)),
    look=dict(type="slot"),
    colour="#050505",
    finish="black felt lips",
    profile=dict(
        kind="shell",
        c="drw",
        src="M20",
        tol=0.3,
        base="floor of the funnel",
        solids=[dict(xy=[[round(a - float(SL.x), 2), round(-(b - float(SL.y)), 2)] for a, b in SL.pts], h=0.3)],
    ),
    refs=[("M20", "outline"), ("HERO", "slot")],
)
P.put("disc_slot", "front.disc_slot", (SL.x, SL.y), "front", "Disc slot", face="front", face_y=426.0)
P.part(
    "eject_hole",
    "Hole for the disc force eject pin",
    "other",
    dict(dia=drw(2.2, "M20", "small circle", 0.3), protrude=est(0.15, "dark hole", 0.1)),
    dims=dict(depth=est(40, "pin goes in", 15)),
    look=dict(type="hole"),
    colour="#020202",
    refs=[("M20", "number 2")],
)
P.put(
    "eject_hole",
    "front.force_eject",
    (drw(164.0, "M20", "small circle", 0.4), drw(58.7, "M20", "small circle", 0.4)),
    "front",
    "Disc force eject hole",
    face="front",
    face_y=433.2,
)

# ---- rear ------------------------------------------------------------------------------------------------------------------------
P.part(
    "screw_rear",
    "Rear screw",
    "screw",
    dict(dia=AW(6.4, "head", 0.3), h=est(1.9, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#2c2c2e",
    finish="black",
    refs=[("REAR", "heads")],
)
for i, (x, z) in enumerate(((297.3, 64.9), (192.5, 64.9), (87.8, 64.9), (297.3, 49.2), (234.5, 49.2), (133.7, 49.2))):
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        AW(x, "middle of the head"),
        RW,
        AW(z, "middle of the head"),
        face="rear",
        rot=11 * i,
        parent="lower",
    )
P.part(
    "screw_socket",
    "Black screw beside the sockets",
    "screw",
    dict(dia=drw(5.5, "M19", "F438"), h=est(1.9, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#242426",
    finish="black",
    refs=[("M19", "heads"), ("REAR", "colour")],
)
for i, (x, y) in enumerate(((287.6, 37.7), (267.4, 37.7), (224.5, 37.7), (197.7, 52.1), (177.9, 32.3))):
    f = S(x, y, 5.5, D=R)
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        f.x,
        YW - (1.4 if i > 2 else 0),
        f.y - 0.7,
        face="rear",
        rot=30 * i,
        parent="lower",
    )
P.part(
    "screw_link",
    "Screw at the side of the LINK socket",
    "screw",
    dict(dia=S(203.3, 42.2, 6.1, D=R).w, h=est(1.9, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#2c2c2e",
    finish="black",
    refs=[("M19", "heads"), ("REAR", "heads")],
)
for i, x in enumerate((203.3, 172.3)):
    f = S(x, 42.2, 6.1, D=R)
    P.place("screw_link", f"screw_link_{i + 1}", f.x, RW, f.y - 0.7, face="rear", rot=20 * i, parent="lower")


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(dia=S(280.6, 46.7, 14.2, D=R).w, protrude=est(8.5, "as on the CDJ-2000NXS", 1)),
        look=dict(type="socket", style=id),
        material="gold plated shell",
        colour="#c9a45a",
        finish="gold, coloured core",
        profile=dict(
            kind="shell",
            c="drw",
            src="M19",
            tol=0.4,
            base="wall",
            solids=[
                dict(cyl=[14.2, 0.6], colour="#0d0d0e"),
                dict(rz=[[4.1, 0], [6.1, 0], [6.6, 0.8], [6.0, 1.6], [4.1, 1.6], [4.1, 0]], colour="#c9a45a", metal=True),
                dict(rz=[[3.7, 0], [4.15, 0], [4.15, 8.3], [3.9, 8.5], [3.7, 8.5], [3.7, 0]], colour="#c9a45a", metal=True),
                dict(rz=[[1.7, 0], [3.7, 0], [3.7, 7.6], [1.7, 7.6], [1.7, 0]], colour=colour),
                dict(cyl=[3.2, 4.0], colour="#0a0a0a"),
            ],
        ),
        refs=[("M19", "circles 14.2, 12.1, 8.3 and 6.5"), ("REAR", "gold, colours")],
    )


rca("rca_red", "Phono socket, right", "#c41522")
rca("rca_white", "Phono socket, left", "#e6e6e2")
rca("rca_orange", "Digital output socket", "#e0741e")
for id, i, x, n, l, g in (
    ("rca_red", "audio_r", 280.6, "Audio out, right", "R", "AUDIO OUT"),
    ("rca_white", "audio_l", 260.4, "Audio out, left", "L", "AUDIO OUT"),
    ("rca_orange", "digital", 217.5, "Digital out, coaxial", "DIGITAL OUT", None),
):
    P.put(
        id,
        f"rear.{i}",
        ar(S(x, 46.7, 14.2, D=R)),
        "rear",
        n,
        face="rear",
        face_y=YW,
        label=l,
        **(dict(group_label=g) if g else {}),
    )
G = S(187.8, 42.2, 19.4, D=R)
P.part(
    "rj45",
    "LINK socket: locking RJ45 in a round shell",
    "socket",
    dict(dia=AW(21.6, "bright ring", 0.3), protrude=est(1.8, "flange and ring", 0.6)),
    dims=dict(round_inner_dia=G.w),
    look=dict(type="socket", style="ethercon"),
    standard="neutrik-d-size-flange",
    material="nickel plated shell",
    colour="#c2c4c6",
    finish="nickel ring, black inside",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="wall",
        solids=[
            dict(box=[26.0, 31.0, 1.4], r=2.5, colour="#1b1b1d"),
            dict(rz=[[9.7, 0], [10.8, 0], [10.8, 2.2], [10.4, 2.6], [9.7, 2.2], [9.7, 0]], metal=True),
            dict(cyl=[19.4, 1.5], colour="#0a0a0b"),
            dict(
                xy=[
                    [-5.9, 3.6],
                    [5.9, 3.6],
                    [5.9, -2.4],
                    [3.2, -2.4],
                    [3.2, -4.6],
                    [1.6, -4.6],
                    [1.6, -5.9],
                    [-1.6, -5.9],
                    [-1.6, -4.6],
                    [-3.2, -4.6],
                    [-3.2, -2.4],
                    [-5.9, -2.4],
                ],
                h=1.6,
                colour="#2a2b2e",
            ),
            *[dict(box=[0.6, 1.6, 1.8], at=[round(-4.0 + 1.14 * i, 2), 2.6, 0], colour="#c9a45a", metal=True) for i in range(8)],
            dict(inset=[[0, 0], [0, 3.0], [0.8, 3.6]], w=9.6, d=6.4, r=2.4, at=[0, 13.4, 0], metal=True),
        ],
    ),
    detail=["Round shell of the lockable cable plug, thumb latch below."],
    refs=[("M19", "circles, flange and latch"), ("CLINK", "close up"), ("REAR", "ring, contacts, latch")],
    unknown=["height of the flange"],
)
P.put("rj45", "rear.link", ar(G), "rear", "LINK (LAN)", face="rear", face_y=YW, label="LINK")
f = S(66.7, 52.7, 14.1, D=R)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=f.w, hgt=f.h, protrude=est(0.8, "bright frame", 0.5)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel plated shell",
    colour="#b9babc",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="wall",
        solids=[
            dict(box=[12.3, 11.0, 0.8], r=0.3, colour="#c9cbcd", metal=True),
            dict(xy=[[-4.2, 4.6], [-4.2, -3.0], [-2.6, -4.8], [2.6, -4.8], [4.2, -3.0], [4.2, 4.6]], h=0.9, colour="#0a0a0b"),
            dict(box=[5.6, 3.0, 1.0], at=[0, 0, 0], colour="#3a3a3c"),
        ],
    ),
    refs=[("M19", "frame"), ("REAR", "bright frame 12.3 x 11 mm")],
)
P.put(
    "usb_b",
    "rear.usb",
    (AW(67.2, "middle"), AW(51.6, "middle")),
    "rear",
    "USB to a computer",
    face="rear",
    face_y=YR,
    label="USB",
)
P.part(
    "ac_inlet",
    "AC inlet (IEC C14)",
    "socket",
    dict(
        w=S(234.55, 19.95, 50.5, D=R).w, hgt=S(234.55, 19.95, 50.5, D=R).h, protrude=photo(4.2, "SIDE", "collar at y 31.3", 0.8)
    ),
    look=dict(type="socket", style="iec_c14"),
    colour="#19191b",
    finish="black, satin",
    maker_part="DKP3983",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="wall",
        solids=[
            dict(
                xy=[
                    [-25.2, -2.6],
                    [-23.6, -4.8],
                    [-15.5, -11.6],
                    [15.5, -11.6],
                    [23.6, -4.8],
                    [25.2, -2.6],
                    [25.2, 2.6],
                    [23.6, 4.8],
                    [15.5, 11.6],
                    [-15.5, 11.6],
                    [-23.6, 4.8],
                    [-25.2, 2.6],
                ],
                h=2.0,
            ),
            dict(
                xy=[
                    [-15.8, -8.9],
                    [-13.0, -11.6],
                    [13.0, -11.6],
                    [15.8, -8.9],
                    [15.8, 6.6],
                    [10.8, 11.6],
                    [-10.8, 11.6],
                    [-15.8, 6.6],
                ],
                h=4.2,
            ),
            dict(xy=[[-12.4, -8.3], [12.4, -8.3], [12.4, 4.6], [8.6, 8.3], [-8.6, 8.3], [-12.4, 4.6]], h=4.3, colour="#030303"),
            *[
                dict(box=[1.8, 4.6, 4.5], at=[x, y, 0], colour="#b8b9bb", metal=True)
                for x, y in ((-7, -1.6), (7, -1.6), (0, 2.3))
            ],
        ],
    ),
    refs=[("M19", "outline"), ("REAR", "collar and pins")],
)
P.put("ac_inlet", "rear.ac_in", ar(S(234.55, 19.95, 50.5, D=R)), "rear", "AC IN", face="rear", face_y=YW, label="AC IN")
P.part(
    "screw_ac",
    "Screw of the AC inlet",
    "screw",
    dict(dia=AW(5.6, "head", 0.4), h=est(1.6, "flat head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#4a4a4c",
    refs=[("REAR", "heads")],
)
for i, x in enumerate((254.2, 214.6)):
    P.place(
        "screw_ac",
        f"screw_ac_{i + 1}",
        AW(x, "middle of the head"),
        YW - 2.0,
        AW(19.0, "middle of the head"),
        face="rear",
        parent="rear.ac_in",
    )
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=AW(6.6, "slot"), hgt=AW(2.8, "slot"), protrude=est(0.15, "dark hole", 0.1)),
    look=dict(type="slot"),
    standard="kensington-slot",
    colour="#030303",
    refs=[("M19", "number 2"), ("REAR", "slot")],
)
P.put(
    "lock_slot",
    "rear.lock",
    (AW(100.3, "middle"), AW(14.0, "middle")),
    "rear",
    "Kensington security slot",
    face="rear",
    face_y=YW + 6,
)
E = S(329.05, 49.2, 15.9, D=R)
P.part(
    "power_key",
    "Power key",
    "switch",
    dict(w=E.w, hgt=E.h, protrude=est(2.0, "stands proud of its frame when out", 1)),
    look=dict(type="switch", style="push_latch"),
    colour="#1b1b1d",
    finish="satin",
    maker_part="DAC2306",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching mains switch", 1)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[18.4, 14.8, 0.5], r=0.4, colour="#0c0c0d"),
            dict(inset=[[0, 0], [0, 1.5], [0.6, 2.0]], w=15.9, d=11.6, r=0.6),
        ],
    ),
    refs=[("M19", "plan of the key and frame"), ("REAR", "finish")],
)
P.put("power_key", "rear.power", ar(E), "rear", "POWER on / off", face="rear", face_y=YR)


def rear_block(s, x):
    P.part(
        f"rear_block_{s}",
        f"Rear wall beside the tower, {s}",
        "other",
        dict(w=AW(30.2, "panel to tower", 0.4), d=est(6, "thickness shown", 3), h=AW(25.7, "ledge at z 60.3 down to 34.6", 0.5)),
        look=dict(type="block"),
        colour="#1f1f21",
        finish="fine texture, matt",
        refs=[("REAR", "step lines at z 60.3 and 34.6"), ("M19", "same lines")],
        profile=dict(
            kind="shell",
            c="photo",
            src="REAR",
            tol=0.5,
            base="z 34.6",
            solids=[dict(box=[30.2, 3, 25.7])]
            + (
                [dict(box=[19.0, 9, 15.6], at=[329.05 - x, 0, 6.2], cut=True)]
                if s == "power"
                else [dict(box=[12.6, 9, 11.4], at=[67.2 - x, 0, 11.4], cut=True)]
            ),
        ),
        unknown=["how far it stands out: 2 +- 2 mm"],
    )
    P.place(
        f"rear_block_{s}",
        f"rear_block_{s}",
        AW(x, "middle", 0.3),
        est(YR - 0.5, "just proud of the wall above", 3),
        AW(34.6, "lower edge", 0.3),
        parent="body",
    )


rear_block("power", 322.6)
rear_block("usb", 62.4)

# ---- the folding display -----------------------------------------------------------------------------------------------------------
closed = lambda L: [LD(r, n) for r, n in L]
NRM = [0, -so, co]  # away from the screen side
LIDW = drw(376.8, "M20", "x 4.0 to 380.8")
xw = lambda r0, r1, x0, x1, n0, n1: dict(
    side=closed([(r0, n0), (r1, n0), (r1, n1), (r0, n1)]), w=round(x1 - x0, 2), at=[round((x0 + x1) / 2, 2), CY, 0]
)
WR = (57.6, 235.3)
WX = (38.0, 347.9)
GR = (64.5, 229.7)
GX = (44.4, 342.0)
P.part(
    "lid",
    "Folding display: case",
    "chassis",
    dict(w=LIDW, d=photo(276.8, "SIDE", "axis to far end", 0.8), h=photo(36.3, "SIDE", "screen side to the back", 0.6)),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1d1d1f",
    finish="fine texture, matt",
    maker_part="DNK6585 (case), DNK6582 (frame), DNK6583 (hinge cover)",
    profile=dict(
        kind="shell",
        c="photo",
        src="SIDE",
        tol=1.0,
        base="desk",
        solids=shell(
            [
                dict(
                    side=closed(
                        [
                            (18, -5.0),
                            (26.4, -0.4),
                            (271.0, 0.5),
                            (274.0, 0.9),
                            (276.3, 3.0),
                            (276.8, 6.0),
                            (276.8, 16.0),
                            (275.5, 17.9),
                            (18, 17.9),
                        ]
                    ),
                    w=376.8,
                    at=[192.4, CY, 0],
                ),
                dict(
                    side=closed([(8, 17.0), (8, 19.0), (32, 35.8), (243.8, 35.8), (252, 33.6), (262, 27.6), (274.0, 17.0)]),
                    w=376.8,
                    at=[192.4, CY, 0],
                    within=dict(inset=[[0, 0], [0, 1.0], [18.0, 19.0]], w=370.0, d=560, at=[192.4] + LD(140, 16.9), axis=NRM),
                ),
                dict(cyl=[26.4, 288.2], at=[48.4, PY, PZ], axis=[1, 0, 0]),
                dict(
                    side=closed([(0, -13.2), (6, -11.6), (20, -4.0), (20, 17.9), (8, 17.9), (-2, 13.1)]),
                    w=288.2,
                    at=[192.5, CY, 0],
                ),
                *[
                    dict(
                        side=closed(
                            [(0, -13.2), (20, -4.0), (20, 17.9), (0, 13.2)]
                            + [
                                (round(13.2 * math.cos(math.radians(a)), 2), round(13.2 * math.sin(math.radians(a)), 2))
                                for a in (120, 150, 180, 210, 240)
                            ]
                        ),
                        w=8.2,
                        at=[x, CY, 0],
                    )
                    for x in (25.3, 359.7)
                ],
                dict(xw(WR[0], WR[1], WX[0], WX[1], -3, 9.0), cut=True),
                dict(
                    side=closed([(238, 40), (238, 34.0), (264, 21.5), (278, 21.0), (278, 40)]),
                    w=214,
                    at=[192.5, CY, 0],
                    within=dict(xy=[[73, -400], [73, 400], [312, 400], [312, -400]], h=900, at=[CX, CY, -200]),
                    cut=True,
                ),
                dict(side=closed([(-6, 40), (-6, 15), (14, 15.5), (55, 28.0), (57, 40)]), w=222, at=[192.5, CY, 0], cut=True),
            ]
        ),
    ),
    detail=[
        "Drawn opened 128.9 degrees as in the maker picture; it turns about the axis at y 30.5, z 141.0.",
        "Closed: far end at y 307, back 36 mm above the axis (177 mm above the desk).",
        "Back has bevels of about 18 mm on both ends and at the far end, and a flat hollow at each long edge.",
        "Round bar 26.4 mm thick between the towers; a tongue 8.2 mm wide in each tower slot.",
    ],
    refs=[
        ("SIDE", "outline in four places"),
        ("TOP", "screen side, straight"),
        ("M19", "back"),
        ("M20", "front"),
        ("S0", "back, closed"),
        ("S1", "numbers 26 to 29"),
        ("HERO", "opened"),
    ],
    build=["Draw the closed outline, turn it 128.9 degrees about the axis.", "Cut the window and the hollows of the back."],
    motion=dict(kind="hinge", axis="x", range_deg=est(180, "closed to flat", 5)),
    unknown=["depth of the two hollows in the back: 5 to 8 mm"],
)
P.place("lid", "lid", CX, CY, 0, parent="body")
pw, pd = 373.6, 243.6
P.part(
    "lid_panel",
    "Folding display: front panel",
    "panel",
    dict(w=photo(pw, "TOP", "gloss face", 0.8), d=photo(pd, "TOP", "gloss face", 0.8), h=est(1.0, "sheet", 0.4)),
    look=dict(type="panel"),
    dims=dict(
        window_w=photo(309.9, "TOP", "outer edge of the sloped frame", 0.5),
        window_d=photo(177.7, "TOP", "outer edge of the sloped frame", 0.5),
    ),
    material="acrylic",
    colour="#0b0b0d",
    finish="high gloss black",
    maker_part="DAH3108 (est)",
    refs=[("TOP", "outline and window"), ("S1", "number 15"), ("HERO", "gloss")],
    profile=dict(
        kind="shell",
        c="photo",
        src="TOP",
        tol=0.8,
        base="face of the case",
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [0.2, 1.0]], w=pw, d=pd, r=4.0),
            dict(
                box=[309.9, 177.7, 4],
                at=[round(192.95 - 192.1, 2), round((271.0 - 146.45) - (271.0 - 148.7), 2), -1],
                r=0.5,
                cut=True,
            ),
        ],
    ),
)
P.place("lid_panel", "lid_panel", None, None, -0.6, on="lid", uv=lu(192.1, 148.7), parent="lid")
P.part(
    "lid_bezel",
    "Folding display: sloped frame",
    "bezel",
    dict(w=photo(309.7, "TOP", "outer edge", 0.5), d=photo(177.5, "TOP", "outer edge", 0.5), h=est(6.0, "sinks to the glass", 2)),
    look=dict(type="bezel"),
    dims=dict(window_w=photo(297.6, "TOP", "inner edge", 0.5), window_d=photo(165.2, "TOP", "inner edge", 0.5)),
    colour="#5d5f62",
    finish="satin, dark metal look",
    maker_part="DNK6582",
    refs=[("TOP", "both edges"), ("HERO", "slopes")],
    profile=dict(
        kind="shell",
        c="photo",
        src="TOP",
        tol=0.6,
        base="6 below the face",
        solids=[
            dict(box=[309.7, 177.5, 6.0], r=0.5),
            dict(inset=[[5.6, -1], [5.6, 0.4], [0, 6.01]], w=308.8, d=176.6, r=0.8, cut=True),
        ],
    ),
    unknown=["depth: 6 +- 2 mm"],
)
P.place("lid_bezel", "lid_bezel", None, None, -6.0, on="lid", uv=lu(192.95, 146.45), parent="lid")
P.part(
    "lid_lcd",
    "Folding display: 13 inch touch LCD",
    "display",
    dict(
        w=photo(297.6, "TOP", "glass inside the frame", 0.6),
        d=photo(165.2, "TOP", "glass inside the frame", 0.6),
        h=est(0.6, "thin model of the glass", 0.2),
    ),
    look=dict(type="display", style="lcd"),
    material="glass",
    colour="#0b1016",
    finish="black when off",
    maker_part="DWX3918",
    refs=[("TOP", "glass"), ("HERO", "lit")],
)
P.place("lid_lcd", "lid_lcd", None, None, -6.2, on="lid", uv=lu(193.2, 147.1), parent="lid_bezel")
P.part(
    "lid_badge",
    "Plate on the back of the display",
    "plate",
    dict(
        w=drw(210.0, "M19", "x 87.3 to 297.9", 0.6),
        d=drw(50.2, "M19", "43.4 high in the rear view, display 30 degrees from upright", 1.0),
        h=est(0.8, "sheet", 0.4),
    ),
    look=dict(type="plate"),
    colour="#0b0b0d",
    finish="gloss black, maker logo cut out and lit from behind",
    maker_part="DAH3051 (est)",
    refs=[("M19", "outline"), ("UCLOSED", "lit logo"), ("S1", "number 16")],
    profile=dict(kind="inset", inset=[[0, 0], [0, 0.6], [0.2, 0.8]], base="back of the case", c="drw", src="M19", tol=0.8),
)
P.place("lid_badge", "lid_badge", 192.6, *LD(162.0, 35.7), axis=tuple(round(a, 4) for a in NRM), parent="lid")
P.part(
    "screw_lid",
    "Screw in the back of the display",
    "screw",
    dict(dia=est(6.0, "heads in the packing view", 0.8), h=est(1.6, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#3b3b3d",
    finish="black",
    refs=[("S0", "eight heads"), ("S1", "number 50"), ("UCLOSED", "heads")],
)
for i, (x, r) in enumerate(((62, 205), (323, 205), (62, 105), (323, 105))):
    P.place(
        "screw_lid",
        f"screw_lid_{i + 1}",
        est(x, "packing view and rear view on spare parts sheet p.1", 5),
        *LD(r, 35.7),
        axis=tuple(round(a, 4) for a in NRM),
        rot=13 * i,
        parent="lid",
    )
P.part(
    "unlock_button",
    "TILTABLE DISPLAY unlock button",
    "other",
    dict(w=AW(8.2, "pin and plate", 0.4), d=est(17.0, "seen at an angle", 4), h=AW(17.2, "plate", 0.5)),
    look=dict(type="lever"),
    colour="#2a2a2c",
    finish="satin",
    refs=[("M19", "number 3"), ("REAR", "plate and pin"), ("HERO", "plate with a screw")],
    profile=dict(
        kind="shell",
        c="photo",
        src="REAR",
        tol=0.6,
        base="z 109.4",
        solids=[
            dict(box=[4.6, 17.0, 17.2], at=[1.8, 0, 0], r=1.5),
            dict(cyl=[7.4, 3.7], at=[-4.1, 0, 8.4], axis=[1, 0, 0], colour="#77787a", metal=True),
        ],
    ),
    motion=dict(kind="press", axis="x", travel_mm=est(3, "frees the display", 2)),
    unknown=["its depth and place from front to rear: +- 5 mm"],
)
P.place(
    "unlock_button",
    "unlock_button",
    AW(51.1, "middle"),
    est(41.0, "top picture: v 1480 with the display flat", 5),
    AW(109.4, "lower end"),
    parent="tower_left",
)


# ---- print on the top ----------------------------------------------------------------------------------------------------------
def words(items, colour=WHITE, src="M16", face="top", **k):
    """each word stands where the drawing has it: middle and width from the text list, height = capital of the font size"""
    for t, x, y, w, s in items:
        P.text(
            t,
            [round(x - w / 2, 2), round(y - 0.358 * s, 2), round(x + w / 2, 2), round(y + 0.358 * s, 2)],
            src,
            face,
            color=colour,
            **k,
        )


for t in T.data["text"]:
    n, x, y, w, s = t["text"].strip(), t["x"], t["y"], t["w"], t["size_mm"]
    if n in ("6", "10", "16") and 255 < y < 265 or n == "/":
        continue  # printed as one line below
    n = " ".join(n.replace("•", "").split())
    n = {"4 / 8BEAT": "4/8BEAT", "PLAY / PAUSE": "PLAY/PAUSE"}.get(n, n)
    row = [(n, x, y, w, s)]
    if SX0 < x < SX1 and y < SY1:
        if n in ("rekordbox", "LINK", "USB", "SD", "DISC", "BROWSE", "TAG LIST", "INFO", "MENU"):
            words(row, "#e9e9e4", on="screen_keys")
        else:
            words(row, **SLAB(x))
    elif n in ("VINYL", "CDJ") and 204 < y < 220:
        words(row, "#101420", level=0.05)
    elif n in ("JOG", "MODE") and x > 330:
        words(row, level=0.68)
    elif n in ("SYNC", "MASTER") and 240 < y < 248:
        words(row, "#141414", level=1.95)
    elif n == "REV" and x < 80:
        words(row, "#1a0c0e", level=0.06)
    elif n == "TEMPO" and y > 415:
        words(row, level=-2.78)
    elif n in ("IN ADJUST", "OUT ADJUST", "LOOP CUTTER") or n == "LOOP" and y > 195:
        words(row, "#1b1b1d")
    else:
        words(row, GREY if n in ("LIGHT", "HEAVY") else WHITE)
P.text("±6/±10/±16/", [315.3, 259.05, 334.0, 261.15], "M16", color=WHITE)
words(
    [
        ("IN/CUE", 91.5, 180.9, 14.0, 3.58),
        ("SLIP", 69.5, 267.3, 7.8, 3.58),
        ("REV", 69.5, 270.5, 7.2, 3.58),
        ("FWD", 69.6, 275.6, 7.8, 3.58),
    ],
    src="TOP",
)
P.text("/", [288.6, 66.2, 289.9, 68.1], "M16", **SLAB(289), color=WHITE)
P.text("TIME", [82.0, 135.4, 89.0, 137.4], "TOP", **SLAB(90), color=WHITE)
P.text("MODE", [80.8, 138.2, 89.6, 140.2], "TOP", **SLAB(90), color=WHITE)
P.text("AUTO", [101.0, 135.4, 108.8, 137.4], "TOP", **SLAB(90), color=WHITE)
P.text("CUE", [101.6, 138.2, 107.8, 140.2], "TOP", **SLAB(90), color=WHITE)
words([("CUE", 55.3, 378.6, 8.6, 4.2)], "#1c1c1c", "TOP", level=3.45)
for r in ([83.3, 202.6, 100.7, 205.7], [107.2, 202.6, 127.6, 205.7], [80.7, 224.1, 103.1, 227.2], [244.6, 198.4, 254.6, 201.6]):
    P.print("printed_fill", r, "M16", color="#b9babb", corner_r=0.6, note="pale field behind the word")
P.prints["top"] = [q for q in P.prints["top"] if q["kind"] == "printed_fill"] + [
    q for q in P.prints["top"] if q["kind"] != "printed_fill"
]
P.print("printed_frame", [333.9, 258.7, 342.5, 261.6], "M16", line_mm=0.25, corner_r=0.3, color=WHITE, note="frame round WIDE")
P.print("printed_frame", [55.3, 235.6, 68.0, 239.1], "TOP", line_mm=0.3, corner_r=0.5, color=WHITE, note="frame round DELETE")
rule = lambda x, y, w, h, **k: P.print(
    "printed_line",
    [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
    k.pop("src", "HERO"),
    color=k.pop("color", GREY),
    **k,
)
for x, y, w, h in (
    (104.4, 192.1, 5.4, 0.7),
    (132.0, 192.1, 11.0, 0.7),
    (249.0, 192.1, 7.6, 0.7),
    (267.6, 192.1, 7.4, 0.7),
    (290.0, 192.1, 4.6, 0.7),
):
    rule(x, y, w, h)
for y in (159.3, 184.2, 209.0):
    for x in (41.6, 70.2):
        rule(x, y, 0.5, 14.0)
for x in (41.6, 70.2):
    rule(x, 232.5, 0.5, 10.0, src="TOP")
    P.print(
        "printed_path",
        [min(x, x + (7.2 if x < 55 else -7.2)), 253.6, max(x, x + (7.2 if x < 55 else -7.2)), 255.4],
        "TOP",
        points=[[x, 253.6], [x, 255.2], [x + (7.2 if x < 55 else -7.2), 255.2]],
        line_mm=0.4,
        color=GREY,
        note="bracket of BANK",
    )
for y in (67.0, 81.8, 96.3, 110.9):
    rule(95.0, y, 0.7, 5.0, **SLAB(90))
for x in (131.6, 201.2, 239.2):
    rule(x, 52.4, 2.6, 0.7, **SLAB(90), color=WHITE)
rule(108.7 - 3.6, 133.6, 3.0, 0.8, **SLAB(90), src="TOP", color=WHITE)
for x, y, w, h in (
    (66.8, 57.6, 0.7, 3.4),
    (66.8, 68.7, 2.8, 0.7),
    (112.4, 392.7, 2.5, 0.4),
    (272.4, 392.7, 2.5, 0.4),
    (272.4, 392.7, 0.4, 2.5),
    (315.8, 315.9, 2.5, 0.4),
    (315.8, 415.9, 2.5, 0.4),
    (315.8, 415.9, 0.4, 2.5),
):
    rule(x, y, w, h, src="TOP")
P.print(
    "printed_icon",
    [64.5, 61.1, 69.1, 63.9],
    "TOP",
    icon="laptop",
    line_mm=0.35,
    color=GREY,
    outline=[[64.5, 61.1], [69.1, 61.1], [69.1, 63.9], [64.5, 63.9], [64.5, 61.1]],
)
P.print(
    "printed_path",
    [63.6, 64.2, 70.0, 65.2],
    "TOP",
    points=[[64.2, 64.2], [63.6, 65.2], [70.0, 65.2], [69.4, 64.2]],
    line_mm=0.3,
    color=GREY,
    note="base of the laptop sign",
)
P.text("5V", [41.9, 81.7, 45.1, 83.7], "M16", color=GREY)
P.print(
    "printed_lines",
    [45.7, 82.0, 48.7, 83.3],
    "M16",
    points=[[45.7, 82.2, 48.7, 82.2], [45.7, 83.1, 48.7, 83.1]],
    line_mm=0.3,
    color=GREY,
    note="direct current sign",
)
P.text("2.1A", [49.2, 81.7, 54.9, 83.7], "M16", color=GREY)
P.print(
    "printed_path",
    [44.2, 85.2, 52.6, 88.4],
    "TOP",
    points=[[44.4, 86.8], [51.6, 86.8]],
    line_mm=0.45,
    color=GREY,
    note="USB sign, stem",
)
P.print("printed_dots", [43.6, 86.0, 45.2, 87.6], "TOP", points=[[44.4, 86.8]], dot_mm=1.5, color=GREY)
P.print(
    "printed_path",
    [46.0, 85.4, 50.6, 88.2],
    "TOP",
    points=[[46.0, 86.8], [47.4, 85.5], [49.2, 85.5]],
    line_mm=0.4,
    color=GREY,
    note="USB sign, branch",
)
P.print(
    "printed_path",
    [47.2, 86.8, 51.0, 88.2],
    "TOP",
    points=[[47.2, 86.8], [48.6, 88.1], [50.2, 88.1]],
    line_mm=0.4,
    color=GREY,
    note="USB sign, branch",
)
P.print(
    "printed_icon",
    [51.0, 121.8, 55.6, 125.8],
    "HERO",
    icon="SD card",
    line_mm=0.3,
    color=GREY,
    outline=[[51.0, 121.8], [54.2, 121.8], [55.6, 123.2], [55.6, 125.8], [51.0, 125.8], [51.0, 121.8]],
)
P.print(
    "printed_arc",
    [319.3, 59.4, 323.9, 64.0],
    "TOP",
    centre=[321.6, 61.7],
    r_outer=2.3,
    arcs=[dict(a0=35, a1=325, w0=0.5, w1=0.5)],
    color=GREY,
    note="power sign",
)
rule(321.6, 60.2, 0.5, 2.6, src="TOP")
P.print(
    "printed_path",
    [325.0, 59.4, 330.0, 62.8],
    "TOP",
    points=[[325.0, 62.6], [329.8, 62.6], [329.8, 59.4]],
    line_mm=0.6,
    color=GREY,
    note="sign: the power key is on the rear",
)
P.print(
    "printed_icon",
    [279.4, 63.3, 283.8, 65.4],
    "TOP",
    **SLAB(290),
    icon="arrow that turns back",
    line_mm=0.4,
    color=WHITE,
    outline=[[283.6, 65.2], [280.0, 65.2], [281.2, 63.8]],
    note="BACK sign",
)
tri = lambda P0, lev, col, note, **k: P.print(
    "printed_icon",
    [min(a for a, _ in P0), min(b for _, b in P0), max(a for a, _ in P0), max(b for _, b in P0)],
    k.pop("src", "M16"),
    icon="triangle",
    outline=P0,
    color=col,
    level=lev,
    note=note,
    **k,
)
tri([[327.65, 91.75], [329.5, 89.65], [331.35, 91.75]], 1.0, "#d9e86a", "eject sign")
P.print("printed_fill", [327.85, 92.25, 331.15, 93.15], "M16", color="#d9e86a", level=1.0, note="eject sign")
for y, n in ((313.5, 0), (340.3, 1)):
    for cx, s in ((45.6, -1), (65.9, 1)):
        for k in (-1.0, 1.35) if n == 0 else (-1.4, 1.4):
            tri(
                [
                    [round(cx + s * (k - 1.3) if n == 0 else cx + s * (k - 1.4), 2), y - 1.15],
                    [round(cx + s * (k + 1.2) if n == 0 else cx + s * (k + 1.4), 2), y],
                    [round(cx + s * (k - 1.3) if n == 0 else cx + s * (k - 1.4), 2), y + 1.15],
                ],
                2.15,
                "#ffae20",
                "lit arrow",
            )
        if n == 0:
            P.print(
                "printed_fill",
                [round(min(cx + s * 2.5, cx + s * 2.85), 2), y - 1.15, round(max(cx + s * 2.5, cx + s * 2.85), 2), y + 1.15],
                "M16",
                color="#ffae20",
                level=2.15,
                note="bar of the arrow",
            )
q0 = 424.6
tri([[50.2, q0 - 1.6], [54.1, q0], [50.2, q0 + 1.6]], 3.45, "#1c1c1c", "play sign", src="TOP")
P.print(
    "printed_lines",
    [54.5, q0 - 1.5, 56.1, q0 + 1.5],
    "TOP",
    points=[[54.6, q0 + 1.5, 56.0, q0 - 1.5]],
    line_mm=0.35,
    color="#1c1c1c",
    level=3.45,
)
P.print("printed_fill", [56.95, q0 - 1.6, 58.25, q0 + 1.6], "TOP", color="#1c1c1c", level=3.45)
P.print("printed_fill", [58.9, q0 - 1.6, 60.1, q0 + 1.6], "TOP", color="#1c1c1c", level=3.45)
tri([[241.2, 190.8], [238.6, 192.1], [241.2, 193.4]], 2.05, "#ffae20", "call back arrow, lit", src="HERO")
tri([[256.8, 190.8], [259.4, 192.1], [256.8, 193.4]], 2.05, "#ffae20", "call forward arrow, lit", src="HERO")
for y in (KY, KY2):
    L = [
        [p0["x"], p0["y"]]
        for p0 in T.F.values()
        if 319 < p0["x"] < 340
        and abs(p0["y"] - y) < 8.5
        and 7.2 < math.hypot(p0["x"] - KX, p0["y"] - y) < 10
        and p0["w"] < 3.2
        and p0["h"] < 3.2
    ]
    if L:
        P.print(
            "printed_ticks",
            [320.0, y - 9.2, 339.0, y + 7.8],
            "M16",
            centre=[KX, y],
            r0=7.2,
            r1=9.3,
            marks=[[a, 0.35] for a in sorted({round(math.degrees(math.atan2(a - KX, y - b)) % 360 / 3) * 3 for a, b in L})],
            color=GREY,
        )
for y in (168.0, 195.6):
    P.print(
        "printed_path",
        [319.4, y - 2, 325.4, y + 2],
        "HERO",
        points=(
            [[319.4, y - 1.9], [322.4, y - 1.9], [322.4, y + 1.9], [325.4, y + 1.9]]
            if y < 180
            else [[319.4, y + 1.9], [322.4, y + 1.9], [322.4, y - 1.9], [325.4, y - 1.9]]
        ),
        line_mm=0.4,
        color=GREY,
        note="sharp step: quick",
    )
    P.print(
        "printed_path",
        [332.2, y - 2, 340.2, y + 2],
        "HERO",
        points=(
            [[332.2, y - 1.9], [334.3, y - 1.9], [338.1, y + 1.9], [340.2, y + 1.9]]
            if y < 180
            else [[332.2, y + 1.9], [334.3, y + 1.9], [338.1, y - 1.9], [340.2, y - 1.9]]
        ),
        line_mm=0.4,
        color=GREY,
        note="slope: slow",
    )
P.print(
    "printed_dots",
    [272.6, 209.1, 294.6, 228.0],
    "HERO",
    points=[
        [round(283.6 + 10.4 * math.sin(math.radians(a)), 2), round(220.1 - 10.4 * math.cos(math.radians(a)), 2)]
        for a in (-120, -96, -72, -48, -24, 24, 48, 72, 96, 120)
    ],
    dot_mm=0.6,
    color=GREY,
)
P.print(
    "printed_lines",
    [277.1, 225.8, 290.1, 228.9],
    "HERO",
    points=[[279.5, 225.9, 277.3, 228.8], [287.7, 225.9, 289.9, 228.8]],
    line_mm=0.4,
    color=WHITE,
    note="end marks of the knob",
)
for s, a in ((-1, "REV"), (1, "FWD")):
    P.print(
        "printed_path",
        [105.1, 379.7, 123.4, 398.3] if s < 0 else [261.3, 379.7, 279.6, 398.3],
        "TOP",
        points=[
            [round(JX + s * 113.8 * math.sin(math.radians(g)), 2), round(JY + 113.8 * math.cos(math.radians(g)), 2)]
            for g in (50, 47, 44, 41, 38)
        ],
        line_mm=0.45,
        color=WHITE,
        note="arc along the jog",
    )
    g0, g1 = math.radians(38.2), math.radians(35.2)
    P.print(
        "printed_icon",
        [117.3, 393.2, 127.4, 399.8] if s < 0 else [257.3, 393.2, 267.4, 399.8],
        "TOP",
        icon="arrow head",
        color=WHITE,
        outline=[
            [round(JX + s * r * math.sin(g), 2), round(JY + r * math.cos(g), 2)]
            for r, g in ((112.7, g0), (113.8, g1), (114.9, g0))
        ],
    )
P.print(
    "printed_lines",
    [321.4, 315.7, 337.4, 416.1],
    "TOP",
    points=[[321.4, round(Y0 + 2 * i, 2), 337.4, round(Y0 + 2 * i, 2)] for i in range(51) if i % 5],
    line_mm=0.2,
    color="#d6d6d4",
    level=-2.78,
    note="every 2 mm",
)
P.print(
    "printed_lines",
    [320.4, 315.7, 338.4, 416.1],
    "TOP",
    points=[[320.4, round(Y0 + 10 * i, 2), 338.4, round(Y0 + 10 * i, 2)] for i in range(11)],
    line_mm=0.4,
    color="#e6e6e4",
    level=-2.78,
    note="every 10 mm",
)
P.print(
    "printed_dots",
    [315.4, 317.9, 316.2, 413.9],
    "TOP",
    points=[[315.8, round(Y0 + 2 * i, 2)] for i in range(1, 50) if i not in (24, 25, 26)],
    dot_mm=0.6,
    color=GREY,
)
P.text("0", [314.6, 364.5, 317.1, 367.3], "TOP", color=WHITE)
LV = round(16.9 + 1.05, 2)
P.print(
    "printed_arc",
    [JX - 25, JY - 25, JX + 25, JY + 25],
    "TOP",
    centre=[JX, JY],
    r_outer=24.7,
    arcs=[dict(a0=44, a1=390, w0=9.6, w1=9.6)],
    color="#dcdcdc",
    level=LV,
    note="playing position: 135 small segments, lit white",
)
P.print(
    "printed_arc",
    [JX - 10, JY - 10, JX + 10, JY + 10],
    "TOP",
    centre=[JX, JY],
    r_outer=9.9,
    arcs=[
        dict(a0=2, a1=88, w0=1.0, w1=1.0),
        dict(a0=92, a1=178, w0=1.0, w1=1.0),
        dict(a0=182, a1=268, w0=1.0, w1=1.0),
        dict(a0=272, a1=358, w0=1.0, w1=1.0),
    ],
    color="#dcdcdc",
    level=LV,
    note="touch and sound memory ring",
)
P.print(
    "printed_dots",
    [JX - 6, JY - 6, JX + 6, JY + 6],
    "TOP",
    points=[[JX, JY]],
    dot_mm=11.8,
    color="#7fb7e8",
    level=LV,
    note="vinyl mode mark, lit pale blue",
)
P.text("Vinyl", [JX - 4.2, JY - 1.3, JX + 4.2, JY + 1.3], "TOP", color="#0d1a26", level=LV + 0.02)
P.brand([152.5, 423.0, 232.2, 432.6], "TOP", "maker logo on the centre panel")
P.brand([279.4, 53.4, 305.6, 58.6], "TOP", "music software logo", on="screen")
P.brand([274.8, 142.6, 305.4, 152.0], "HERO", "DVD and compact disc logos", on="screen")
P.text("MP3/AAC/WAV/", [275.4, 153.4, 304.6, 156.6], "HERO", **SLAB(290), color=WHITE)
P.text("AIFF/FLAC/ALAC", [275.4, 157.4, 304.6, 160.6], "HERO", **SLAB(290), color=WHITE)
words([("MULTI PLAYER", 330.2, 434.0, 25.4, 3.9), ("CDJ-TOUR1", 330.4, 439.4, 35.2, 6.7)], "#d6d6d6", "TOP")
P.brand(None, "TOP", "music software logo on the folding display, under the screen", on="lid", uv=[161.5, 229.0, 214.5, 237.5])


# ---- print on the rear and the ends ---------------------------------------------------------------------------------------------
def rw(t, x0, z0, x1, z1, c=WHITE, **k):
    P.text(t, [x0, z0, x1, z1], "REAR", "rear", color=c, **k)


rfill = lambda x0, z0, x1, z1, **k: P.print(
    "printed_fill", [x0, z0, x1, z1], "REAR", face="rear", color=k.pop("color", WHITE), **k
)
X_, Z_ = (lambda u: round(385 - u / 9.09, 2)), (lambda v: round((1607 - v) / 9.09, 2))
for u0, u1, v1, t, w in (
    (842, 1231, 1317, "AUDIO OUT", 172),
    (1414, 1602, 1317, "DIGITAL OUT", 150),
    (1651, 1932, 1416, "LINK", 70),
):
    P.print(
        "printed_frame",
        [X_(u1), Z_(v1), X_(u0), Z_(1064)],
        "REAR",
        face="rear",
        line_mm=0.4,
        corner_r=1.0,
        color=WHITE,
        note=f"frame round {t}",
    )
    rfill(X_(u1), Z_(1105), X_(u0), Z_(1063), corner_r=0.8, note="white head of the frame")
    rw(t, X_((u0 + u1) / 2 + w / 2), Z_(1097), X_((u0 + u1) / 2 - w / 2), Z_(1071), "#1a1a1b")
rw("R", X_(874), Z_(1139), X_(858), Z_(1119))
rw("L", X_(1212), Z_(1139), X_(1200), Z_(1119))
rw("AC IN", X_(1248), Z_(1571), X_(1150), Z_(1544))
rw("USB", X_(2912), Z_(1025), X_(2850), Z_(1002))
P.print(
    "printed_frame",
    [X_(2648), Z_(1079), X_(2332), Z_(938)],
    "REAR",
    face="rear",
    line_mm=0.4,
    corner_r=0.1,
    color=WHITE,
    note="rating label",
)
P.brand([X_(2610), Z_(980), X_(2370), Z_(946)], "REAR", "maker logo on the rating label", face="rear")
for t, v, w in (
    ("MULTI PLAYER", 996, 134),
    ("MODEL CDJ-TOUR1", 1018, 180),
    ("LECTEUR DE MULTI", 1041, 180),
    ("MODELE CDJ-TOUR1", 1063, 190),
):
    rw(t, X_(2492 + w / 2), Z_(v + 9), X_(2492 - w / 2), Z_(v - 9))
for u in (798, 1748, 2698):
    P.print(
        "printed_icon",
        [X_(u + 13), Z_(972), X_(u - 13), Z_(938)],
        "REAR",
        face="rear",
        icon="triangle pointing at the screw",
        outline=[[X_(u + 13), Z_(938)], [X_(u - 13), Z_(938)], [X_(u), Z_(972)]],
        color=WHITE,
    )
P.print(
    "printed_icon",
    [X_(2718), Z_(1507), X_(2682), Z_(1475)],
    "REAR",
    face="rear",
    icon="padlock with a K",
    color=WHITE,
    outline=[[X_(2718), Z_(1507)], [X_(2682), Z_(1507)], [X_(2682), Z_(1475)], [X_(2718), Z_(1475)]],
)
P.print(
    "printed_arc",
    [X_(2714), Z_(1475), X_(2686), Z_(1458)],
    "REAR",
    face="rear",
    centre=[X_(2700), Z_(1475)],
    r_outer=1.5,
    arcs=[dict(a0=270, a1=450, w0=0.4, w1=0.4)],
    color=WHITE,
    note="bow of the padlock",
)
P.print(
    "printed_arc",
    [X_(530), Z_(1028), X_(488), Z_(986)],
    "REAR",
    face="rear",
    centre=[X_(509), Z_(1007)],
    r_outer=2.3,
    arcs=[dict(a0=35, a1=325, w0=0.4, w1=0.4)],
    color=WHITE,
    note="power sign",
)
P.print("printed_line", [X_(511), Z_(1008), X_(507), Z_(984)], "REAR", face="rear", color=WHITE)
P.print(
    "printed_icon",
    [X_(2902), Z_(976), X_(2860), Z_(956)],
    "REAR",
    face="rear",
    icon="laptop",
    line_mm=0.35,
    color=WHITE,
    outline=[[X_(2902), Z_(976)], [X_(2860), Z_(976)], [X_(2860), Z_(956)], [X_(2902), Z_(956)], [X_(2902), Z_(976)]],
)
P.print("printed_line", [X_(2910), Z_(984), X_(2852), Z_(980)], "REAR", face="rear", color=WHITE, note="base of the laptop sign")
P.brand([68.0, 52.9, 157.6, 65.9], "SIDE", "maker logo in white on the right end", face="right")
P.brand(
    [68.0, 52.9, 157.6, 65.9],
    "HERO",
    "maker logo on the left end: not seen on any picture, taken as on the right end",
    face="left",
)

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="the display part of this picture lies higher and is not compared")
P.camera_file("HERO", "work/cam-hero.json")
P.gaps = [
    "Underside: no photo found (maker, magazines, marktplaats). The opening, the bottom panel with its vents, its screws and the pin pocket are read out of the isometric view from below, scaled on the four feet: +- 5 mm, marked as estimates; the colour of the bottom panel is not known.",
    "Left end: seen only at an angle on used units; drawn as the mirror of the right end, whether it carries a logo is not known.",
    "Front: no straight photo, the maker picture of the whole set shows it a little from above; the front drawing is to scale.",
    "Depths of the rear walls: 35.5 +- 3 mm (centre) from the side picture between the feet, 40 +- 6 mm (beside the towers) is an estimate.",
    "Folding display: the depth of its sloped frame (6 +- 2 mm) and of the two hollows in its back are estimates; opened 128.9 +- 1 degrees in the maker picture.",
    "Wings of the chassis behind the feet with their slots are left out: only seen in the isometric view.",
    "Heights of the small keys are those of the CDJ-2000NXS, where part numbers or drawn circles agree; checked by eye in the solved picture, +- 0.5 mm.",
    "A mixer DJM-TOUR1 and boxes in the same listing were left out of the pictures of this unit.",
    "The display shade that comes with the unit is not modelled.",
    "Prints of the rear wall lie on one flat sheet at y 0 in the Blender check, in the unit they lie on the wall 35 mm deeper.",
]
P.brief = dict(
    summary="Large black media player 385 x 451 mm on four knurled metal feet: jog dial and keys of the CDJ-2000NXS2, a leaning 7 inch touch display and a second 13 inch display that folds up on two hinge towers.",
    start_from="CDJ-2000NXS: jog, small keys, knobs, slider sheet. New: wide shell with steel side frames, towers, folding display, metal feet.",
    new_shapes=[
        "folding display with its bar",
        "hinge towers with slots",
        "steel side frames with ears",
        "knurled feet",
        "funnel over the disc slot",
    ],
)
P.play = [
    "Folding display: from closed over 90 degrees to flat; the unlock button on the left tower frees it.",
    "PLAY/PAUSE: starts and stops.",
    "CUE: sets and returns to the cue point.",
    "Jog dial: scratches in VINYL mode, bends pitch in CDJ mode.",
    "Rotary selector: scrolls the list, push to load.",
    "TEMPO slider: speed, 0 in the middle, faster toward the player.",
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
