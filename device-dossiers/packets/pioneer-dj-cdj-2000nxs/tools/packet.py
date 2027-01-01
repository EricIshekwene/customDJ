"""Pioneer CDJ-2000NXS (2012) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-cdj-2000nxs"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN, SVC = next(f"manual/{f}" for f in sorted(os.listdir(f"{P.raw}/manual")) if f.endswith(".pdf")), "service/CDJ2000NXS.pdf"
for k, p, t in (("M16", 16, "top view drawing"), ("M19", 19, "rear and front view drawings")):
    P.source(k, MAN, page=p, title=f"Operating instructions p.{p}: {t}", tag="drw", tol=0.2)
for k, p, t in (("M12", 12, "names of the rear sockets"), ("M21", 21, "jog dial display"), ("M47", 47, "specifications")):
    P.source(k, MAN, page=p, title=f"Operating instructions p.{p}: {t}")
for k, p, t in (("S1", 1, "exploded view of the exterior, true isometric, to scale"), ("S2", 2, "parts list of the exterior")):
    P.source(k, SVC, page=p, title=f"CDJ-2000NXS spare parts sheet p.{p}: {t}", tag="drw", tol=1.5)
for k, f, t in (
    ("TOP", "pioneerdj_cdj-2000nxs_1.png", "Maker picture from straight above, 1477 px"),
    ("HERO", "pioneerdj_cdj-2000nxs_2.png", "Maker picture, three-quarter view, 1908 px"),
    ("REAR", "pioneerdj_cdj-2000nxs_3.png", "Maker picture, rear, 2996 px"),
    ("SET1", "pioneerdj_cdj-2000nxs_4.png", "Maker picture, two players and a mixer"),
    ("CLINK", "microcms-assets_3A959122-282F-4BDB-8F24-58525AFA7881.jpg", "Maker close-up: LINK socket"),
    ("CSLIP", "microcms-assets_54B2B88C-5C62-486C-B996-367104488AC1.jpg", "Maker close-up: LOOP MODE, SLIP, jog ring"),
    ("CTEMPO", "microcms-assets_856CD571-D62A-480B-9DD4-275CED053CD2.jpg", "Maker close-up: MASTER TEMPO, slider bay"),
    ("CUSB", "microcms-assets_206A5FE8-B1A3-49EC-9B0B-DEED4CF72F2D.jpg", "Maker close-up: USB stick in the top socket"),
    ("CSD", "microcms-assets_619E67FA-D02B-4FA2-ADA1-D50A6F410C33.jpg", "Maker close-up: SD door and USB socket"),
    ("UTOP", "marktplaats_290d9c53-4f64-44b0-b28d-85d058595cce.jpg", "Used unit from above, off"),
    ("ULIT", "marktplaats_533e8dfd-abce-4524-ab26-2164837d6683.jpg", "Used unit from above, switched on"),
    ("UFRONT", "marktplaats_65eba787-dc46-422f-bba6-c5deac14a126.jpg", "Used unit from the front"),
    (
        "ULIP",
        "marktplaats_5273bf44-d6dc-4e42-b605-594bde1b2b31.jpg",
        "Used unit: front lip, slider, left end of a second unit with the maker logo",
    ),
    ("UCUE", "marktplaats_b3533094-99f1-4c8c-bf25-c1b63c54b3a0.jpg", "Used unit: CUE and PLAY, right end of a second unit"),
    ("UPAIR", "marktplaats_63e66c49-fd25-4d09-ba75-caf8b4ed1b1c.jpg", "Two used units at an angle: left end, lit front lens"),
    ("UDISP", "imageflux_20261112_154918.jpg", "Used unit: display housing and needle strip"),
    ("UREARL", "imageflux_20261112_154940.jpg", "Used unit: rear, left half"),
    ("UREARR", "imageflux_20261112_154944.jpg", "Used unit: rear, right half"),
    ("UREARC", "imageflux_20261112_150855.jpg", "Used unit: sockets of the rear"),
):
    f = f if os.path.exists(f"{P.raw}/photo/{f}") else next(n for n in os.listdir(f"{P.raw}/photo") if n.startswith(f[:24]))
    P.source(k, f"photo/{f}", title=t)
T, R, F = P.drawing("work/top.json", "M16"), P.drawing("work/rear.json", "M19"), P.drawing("work/front.json", "M19")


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
        raise SystemExit(f"no shape at {x},{y} w {w}")


hp = lambda v, what, t=0.3: photo(v, "HERO", f"{what}: height where the drawn outline falls on the edge in the solved camera", t)
AW = lambda v, how, t=0.3: photo(v, "REAR", how, t)
ar = lambda f: (f.x, f.y - 0.3)  # rear drawing: the heights read 0.30 too high against the front drawing
WHITE, GREY, BLACK, DARK, RUB = "#e6e6e6", "#a9aaac", "#18181a", "#1d1d1f", "#0d0d0e"

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D, H = pub(320, "M47"), drw(405.72, "M16", "whole depth"), drw(86.72, "M19", "top face in the front drawing")
CX, CY = 160.0, 202.86
P.identity = dict(
    brand="Pioneer",
    model="CDJ-2000NXS",
    maker="Pioneer Corporation",
    category="media player",
    decks=1,
    mixer_channels=0,
    year_released=2012,
    status="discontinued",
    colours=["black"],
    also_called="CDJ-2000nexus",
)
P.body(
    W,
    D,
    H,
    drw(31.2, "M19", "rubber foot"),
    corner_r=drw(1.5, "M19", "corner of the shell"),
    published=dict(width_mm=W, depth_mm=pub(405.7, "M47"), height_mm=pub(106.5, "M47"), weight_kg=pub(4.7, "M47")),
    measured=dict(
        display_top_mm=drw(105.7, "M19", "rear edge of the display housing"),
        browse_dial_top_mm=drw(106.39, "M19", "highest point, rear drawing"),
    ),
    feet=dict(count=4, dia_mm=67, centres_mm=[[37.96, 57], [282.0, 57], [37.96, 366], [282.0, 366]]),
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
    dict(part="upper shell", material="ABS (est)", finish="fine leather grain, matt black", color="#1f1f21", src="UCUE"),
    dict(
        part="centre panel",
        material="sheet with a brushed look under a clear gloss face",
        finish="brushed, dark",
        color="#1a1a1c",
        src="UDISP",
    ),
    dict(part="jog plate", material="aluminium", finish="fine turned, pale grey", color="#a5a5a3", src="UTOP"),
]
P.specs = dict(power="AC 110-240 V, 37 W", weight_kg=4.7, display="6.1 inch colour LCD, 480 x 234")
P.io = [
    dict(panel="rear", what="audio out RCA pair", count=1),
    dict(panel="rear", what="digital out coaxial RCA", count=1),
    dict(panel="rear", what="CONTROL 3.5 mm jack", count=1),
    dict(panel="rear", what="LINK RJ45", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="AC IN IEC C14", count=1),
    dict(panel="top", what="USB type A", count=1),
    dict(panel="top", what="SD card slot", count=1),
    dict(panel="front", what="CD slot", count=1),
]
P.check("depth, top drawing", 405.72, 405.7, "M47", 0.3)
P.check("overall height, rear drawing", 106.39, 106.5, "M47", 0.5)
P.check("height of the display housing, front drawing", 105.7, 106.5, "M47", 1.0)
P.check("jog plate top z in the solved hero camera against the front drawing", 104.7, 104.73, "M19", 0.3)

LEAN = 15.0
P.plane(
    "screen",
    (45.7, 10.7, 105.6),
    LEAN,
    (228.6, 100.8),
    "HERO",
    "face of the display housing (15 degrees: ellipses of the plan drawing, isometric exploded view and two solved pictures)",
)
nz, ny = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
KEYH = 1.4
P.plane(
    "screen_keys",
    (45.7, 10.7 + KEYH * ny, 105.6 + KEYH * nz),
    LEAN,
    (228.6, 100.8),
    "HERO",
    "tops of the keys on the display housing: carries their lettering",
)
P.plane("lip", (0, 386.0, 86.78), 19.8, (320, 13.1), "M19", "sloped front lip with the model name")
P.plane("needle", (91.5, 117.4, 82.2), -14.0, (137.0, 11.2), "HERO", "needle search strip; it leans to the rear")


def shell(L):
    """solids in places of the device -> places of a piece whose middle stands at CX, CY, 0"""
    o = []
    for q in L:
        q = dict(q)
        at = list(q.get("at", (CX, CY, 0)))
        if "side" in q:
            q["side"] = [[round(y - at[1], 2), z] for y, z in q["side"]]
        if "pts" in q:
            q["pts"] = [[round(x - at[0], 2), z] for x, z in q["pts"]]
        if "xy" in q:
            q["xy"] = [[round(x - at[0], 2), round(y - at[1], 2)] for x, y in q["xy"]]
        q["at"] = [round(at[0] - CX, 2), round(at[1] - CY, 2), round(at[2], 2)]
        for k in ("within",):
            if k in q:
                q[k] = shell([q[k]])[0]
        o.append(q)
    return o


FEET = [(37.96, 57.0), (282.0, 57.0), (37.96, 366.0), (282.0, 366.0)]
SIDE = [
    [21.7, 38.7],
    [21.7, 85.5],
    [22.9, 86.72],
    [386.0, 86.72],
    [394.3, 83.75],
    [397.8, 82.47],
    [400.7, 81.3],
    [403.6, 79.2],
    [405.2, 76.9],
    [405.7, 74.7],
    [405.7, 38.7],
]
FRONTV = [[1.55, 38.7], [0.1, 40.2], [0.86, 85.2], [2.3, 86.72], [317.7, 86.72], [319.14, 85.2], [319.9, 40.2], [318.45, 38.7]]
rr = lambda x0, z0, x1, z1, r, n=5: [
    [round(cx + r * math.cos(a), 2), round(cz + r * math.sin(a), 2)]
    for cx, cz, s in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180), (x1 - r, z0 + r, 270))
    for a in [math.radians(s + 90 * k / n) for k in range(n + 1)]
]
CAPS = S(160.0, 122.1, 141.4)
P.part(
    "control_panel",
    "Upper shell (control panel)",
    "chassis",
    dict(w=W, d=drw(384.0, "M16", "shell without the display overhang"), h=drw(48.0, "M19", "from 38.7 to 86.72")),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1f1f21",
    finish="fine leather grain, matt",
    maker_part="DNK6030",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.4,
        base="desk",
        solids=shell(
            [
                dict(side=SIDE, w=330, within=dict(pts=FRONTV, d=420)),
                dict(cyl=[44.6, 14], at=[23.0, 375.7, 72.72], within=dict(box=[60, 12.2, 60], at=[23, 392.1, 50])),
                dict(
                    side=[[-5, 61.5], [112.6, 61.5], [113.2, 80.3], [122.2, 85.4], [125.4, 86.8], [125.4, 120], [-5, 120]],
                    w=230.0,
                    cut=True,
                ),
                dict(
                    inset=[[0, 0], [0, 25]],
                    w=141.45,
                    d=13.3,
                    r=6.6,
                    at=[160, 122.6, 82.3],
                    axis=[0, -math.sin(math.radians(14)), math.cos(math.radians(14))],
                    cut=True,
                ),
                dict(box=[42.65, 363.0, 20], at=[23.63, 204.5, 83.72], cut=True),
                dict(box=[42.65, 363.0, 20], at=[296.37, 204.5, 83.72], cut=True),
                dict(box=[230.05, 252.95, 20], at=[160.0, 258.76, 83.72], cut=True),
                dict(cyl=[217, 20], at=[160.01, 261.71, 80.0], cut=True),
                dict(cyl=[37.4, 20], at=[23.0, 375.7, 83.72], cut=True),
                dict(box=[21.75, 125.75, 20], at=[297, 320.7, 80.2], cut=True),
                dict(box=[17.0, 14.8, 20], at=[17.5, 222.2, 78.0], cut=True),
                dict(pts=rr(70.4, 20, 249.5, 83.0, 9.5), d=30, at=[160, 410.2, 0], cut=True),
                dict(
                    pts=[[96.75, 44.0], [223.2, 49.0], [223.2, 55.0], [160, 57.8], [96.75, 55.0]],
                    d=20,
                    at=[160, 389.5, 0],
                    cut=True,
                ),
                dict(pts=rr(99, 49.0, 221, 54.1, 2.0), d=80, at=[160, 360, 0], cut=True),
                dict(box=[22.0, 9, 22.0], at=[297.1, 22.5, 38.9], cut=True),
                dict(box=[15.4, 4, 15.0], at=[34.2, 21.7, 44.0], cut=True),
            ]
        ),
    ),
    detail=[
        "Walls lean in by 0.8 mm from bottom to top.",
        "Front lip slopes 19.8 degrees and is rounded into the front wall.",
        "Half round boss lifts the PLAY ring out of the slope.",
        "Front recess 179 x 45 mm with the disc slot.",
        "Valley with the needle strip between the display and the deck.",
    ],
    refs=[
        ("M16", "plan"),
        ("M19", "front and rear outlines"),
        ("S1", "the piece on its own, number 33 to 38"),
        ("HERO", "valley, lip"),
        ("UFRONT", "recess"),
    ],
    build=[
        "Pull the end outline 320 mm wide, trim it with the front outline.",
        "Cut the valley, the recess and the slot.",
        "Leather grain about 0.6 mm on the outside only.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.place("control_panel", "body", CX, CY, 0)
P.part(
    "panel_left_cover",
    "Left key column (top of the shell)",
    "plate",
    dict(
        w=drw(42.6, "M16", "from the edge rounding to the centre panel"),
        d=drw(363.0, "M16", "from the edge rounding to the front slope"),
        h=est(3.0, "depth shown round the keys", 1),
    ),
    look=dict(type="plate"),
    colour="#1f1f21",
    finish="fine leather grain, matt",
    same_as="control_panel",
    refs=[("M16", "openings"), ("UCUE", "grain")],
    build=["Part of the upper shell: kept as a plate of its own so that openings and print are cut here."],
)
P.part(
    "panel_right_cover",
    "Right key column (top of the shell)",
    "plate",
    dict(
        w=drw(42.6, "M16", "from the edge rounding to the centre panel"),
        d=drw(363.0, "M16", "from the edge rounding to the front slope"),
        h=est(3.0, "depth shown round the keys", 1),
    ),
    look=dict(type="plate"),
    colour="#1f1f21",
    finish="fine leather grain, matt",
    same_as="control_panel",
    refs=[("M16", "openings"), ("ULIP", "grain")],
    build=["Part of the upper shell, see the left column."],
)
P.part(
    "panel_top_cover",
    "Centre panel",
    "plate",
    dict(
        w=(
            S(160.01, 258.76, 230.0, 252.9, need=False).w
            if S(160.01, 258.76, 230.0, 252.9, need=False)
            else drw(230.0, "M16", "F338")
        ),
        d=drw(252.92, "M16", "F338"),
        h=est(3.0, "sheet on its carrier", 1),
    ),
    look=dict(type="plate"),
    dims=dict(jog_hole_dia=drw(216.1, "M16", "F480")),
    material="printed sheet, brushed look",
    colour="#1a1a1c",
    finish="brushed, satin gloss",
    maker_part="DAH2871",
    refs=[("M16", "outline and jog hole"), ("S1", "the sheet on its own"), ("UDISP", "finish")],
    build=["230.0 x 252.9 mm, jog hole 216.1 mm.", "Brushing runs front to rear."],
)
P.place("panel_left_cover", "column_left", drw(23.65, "M16", "middle"), drw(204.5, "M16", "middle"), H - 3.0, parent="body")
P.place("panel_right_cover", "column_right", drw(296.35, "M16", "middle"), drw(204.5, "M16", "middle"), H - 3.0, parent="body")
P.place("panel_top_cover", "panel_top", drw(160.01, "M16", "middle"), drw(258.76, "M16", "middle"), H - 3.0, parent="body")

RW = AW(
    15.3,
    "depth of the centre rear wall: pitch of its screws against the widths of shell and display housing at their known depths",
    2.0,
)
HULL = [[2.0, 38.7], [2.0, 31.2], [57.9, 2.3], [262.3, 2.3], [318.0, 31.2], [318.0, 38.7]]
RW0, AX0, LOCK = float(RW), 190.8, (103.4, 13.8)
YB, YA = (
    22.0,
    37.0,
)  # rear of the lower block and of the recess with the mains socket: isometric view (6 and 22 behind the wall), used photos of the same chassis shape on the CDJ-2000
PLATE = [
    [227.8, 73.5],
    [89.6, 73.5],
    [59.6, 98.3],
    [60.2, 314.2],
    [92.5, 314.2],
    [92.5, 331.0],
    [117.0, 331.0],
    [117.0, 314.2],
    [203.0, 314.2],
    [203.0, 331.0],
    [227.0, 331.0],
    [227.8, 314.2],
]
SKIRT = [[45.1, 61.6]] + [[q[0], q[1]] for q in R["F47"].pts][::-1] + [[275.1, 61.6]]
SLOTS = [dict(box=[3.0, 60, 6], at=[x, 191, z], cut=True) for x, z in ((14, 18), (20, 15), (26, 12))]
P.part(
    "chassis",
    "Lower chassis",
    "chassis",
    dict(
        w=drw(316, "M19", "rim under the shell", 0.6),
        d=est(389, "rear wall to front nose", 3),
        h=drw(59.2, "M19", "from 2.3 to the top of the rear wall"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="fine texture, matt",
    maker_part="DNK6039",
    profile=dict(
        kind="shell",
        c="drw",
        src="S1",
        tol=3,
        base="desk",
        solids=shell(
            [
                dict(
                    pts=HULL,
                    d=420,
                    within=dict(side=[[YB, 2.3], [YB, 38.7], [402.7, 38.7], [402.7, 31.2], [398.5, 29.2], [337, 2.3]], w=330),
                ),
                *[dict(rz=[[0, -1], [36.9, -1], [34.0, 38.8], [0, 38.8]], at=[x, y, 0], cut=True) for x, y in FEET],
                *[
                    dict(box=[149.4, 60, 42], at=[0 if x < 160 else 320, y + 30 if y > 200 else y - 30, -3], cut=True)
                    for x, y in FEET
                ],
                *[dict(rz=[[0, 31.2], [29.5, 31.2], [33.3, 38.68], [0, 38.68]], at=[x, y, 0]) for x, y in FEET],
                *[dict(box=[96, 34, 30], at=[160 + s * 133.9, 198, 30], axis=[s * 0.46, 0, -0.888], cut=True) for s in (-1, 1)],
                *[
                    dict(
                        box=[72, 2.6, 4],
                        at=[160 + s * (132.9 + t * 0.888), 207, 32 + t * 0.46],
                        axis=[s * 0.46, 0, -0.888],
                        cut=True,
                    )
                    for s in (-1, 1)
                    for t in (-7, 0, 7)
                ],
                dict(pts=SKIRT, d=5, at=[160, RW0 + 2.5, 0]),
                dict(box=[60, 30, 40], at=[AX0 + 30, YA - 15, -1], cut=True),
                dict(box=[90, 40, 60], at=[AX0 + 34.7 + 45, YA - 30, -1], cut=True),
                dict(box=[168.8, 241.6, 6], at=[143.9, 193.9, -1], cut=True),
                dict(box=[25.6, 18, 9], at=[104.8, 323, -1], cut=True),
                dict(box=[25.6, 18, 9], at=[215.2, 323, -1], cut=True),
                dict(box=[11, 15.5, 9], at=[232.6, 175.5, -1], cut=True),
                dict(box=[23.6, 39, 9], at=[245.5, 232.4, -1], cut=True),
                dict(box=[7.0, 54, 9], at=[245.6, 278.6, -1], cut=True),
                dict(box=[13.0, 5, 9], at=[245.6, 262, -1], cut=True),
                dict(box=[13.0, 5, 9], at=[245.6, 284, -1], cut=True),
                dict(box=[24.0, 13, 3.8], at=[160, 396.6, 25.4], cut=True),
                dict(box=[7.1, 14, 3.2], at=[LOCK[0], YB + 5, LOCK[1] - 1.6], cut=True),
            ]
        ),
    ),
    detail=[
        "Flat bottom about 204 mm wide; the sides rise to the rim at about 27 degrees, the front from y 337 to the nose at about 24 degrees.",
        "Round wells for the four feet.",
        "One hand hollow in each side with three slots.",
        "Large opening for the steel bottom plate with three pockets for its screw tabs.",
        "Long pocket beside the plate for the disc release pin.",
        "Shallow pocket 24 mm wide in the front slope with a screw.",
        "The rear wall hangs as a skirt over the lower block; the mains socket stands in a recess 15 mm deeper.",
    ],
    refs=[
        ("S1", "seen from below, number 38; from above, lower left"),
        ("M19", "front and rear outlines"),
        ("UREARL", "rear wall and skirt"),
        ("UREARR", "rear wall"),
        ("UREARC", "mains socket in its recess"),
    ],
    build=[
        "Front outline trimmed with the end outline.",
        "Cut the wells, hollows, the plate opening and the pockets.",
        "Set the rear wall on.",
    ],
    unknown=["depth of the hollows", "wall thickness", "small ribs round the wells"],
)
P.place("chassis", "lower", CX, CY, 0, parent="body")
DEPTH_U = "isometric view of the chassis from below: opening x 64 to 225, y 69 to 331; the finer places come from the photo of the underside of the CDJ-2000, whose chassis is drawn alike"


def bottom_plate(num, colour, src):
    slot = lambda x0, x1, n, y0, y1: [
        dict(box=[1.2, round(y1 - y0, 2), 9], at=[round(x0 + (x1 - x0) * i / (n - 1), 2), (y0 + y1) / 2, -1], cut=True)
        for i in range(n)
    ]
    well = lambda x, y, w, d: [
        dict(box=[w, d, 4.0], at=[x, y, 0], r=5, cut=True),
        dict(box=[w + 2, d + 2, 0.8], at=[x, y, 3.6], r=5),
    ]
    pl = lambda L: [
        dict(
            q,
            at=[
                round(q.get("at", (0, 0, 0))[0] - 143.7, 2),
                round(q.get("at", (0, 0, 0))[1] - 202.2, 2),
                q.get("at", (0, 0, 0))[2],
            ],
        )
        for q in L
    ]
    P.part(
        "bottom_plate",
        "Bottom plate",
        "other",
        dict(w=est(168.2, src, 5), d=est(257.5, src + ", with the screw tabs", 5), h=est(1.0, "sheet steel", 0.3)),
        look=dict(type="plate"),
        material="sheet steel",
        colour=colour,
        finish="matt zinc plated",
        maker_part=num,
        refs=[("S1", "the plate with its vents")] + UND,
        profile=dict(
            kind="shell",
            c="est" if src == DEPTH_U else "photo",
            src="S1" if src == DEPTH_U else "UUND",
            tol=5,
            base="z 2.0",
            solids=[dict(xy=[[round(x - 143.7, 2), round(y - 202.2, 2)] for x, y in PLATE], h=1.0)]
            + pl(
                slot(197, 166.4, 7, 78.5, 97.3)
                + slot(131.8, 126.2, 2, 78.2, 97.4)
                + slot(222.2, 202.0, 6, 103.7, 122.2)
                + slot(221.4, 201.8, 6, 129.7, 148.3)
                + slot(77.0, 64.8, 3, 102.9, 122.3)
                + slot(76.8, 64.8, 3, 129.9, 148.3)
                + well(191.6, 215, 25, 13)
                + well(163.5, 222, 14, 20)
                + well(127.7, 195.4, 28, 22)
                + well(128.2, 238.3, 25, 14)
            ),
        ),
        detail=[
            "Three screw tabs, one cut corner.",
            "Vents: 27 slots of about 1.2 x 19 mm in six groups.",
            "Four pressed wells round the screws of the drive.",
        ],
        build=["Sheet of 1 mm to the outline, slots cut through, wells pressed 3 mm in."],
        unknown=["places to better than 5 mm"],
    )
    P.place(
        "bottom_plate",
        "bottom_plate",
        est(143.7, src, 5),
        est(202.2, src, 5),
        drw(2.02, "M19", "lowest line of the front drawing", 0.3),
        parent="lower",
    )
    P.part(
        "screw_plate",
        "Screw of the bottom plate",
        "screw",
        dict(dia=est(5.6, "pan head M3", 0.4), h=est(1.8, "pan head M3", 0.4)),
        look=dict(type="screw", style="cross"),
        colour="#a9aaac",
        material="steel, zinc plated",
        refs=[("S1", "numbers 52 and 53")] + UND,
    )
    for i, (x, y) in enumerate(((213.6, 89.1), (77.0, 89.4), (232.3, 177.6), (212.9, 325.8), (108.1, 325.2))):
        P.place(
            "screw_plate",
            f"screw_plate_{i + 1}",
            est(x, src, 5),
            est(y, src, 5),
            1.95,
            axis=(0, 0, -1),
            rot=17 * i,
            parent="bottom_plate",
        )
    P.part(
        "screw_shell",
        "Screw that holds the upper shell",
        "screw",
        dict(dia=est(5.6, "pan head M3", 0.4), h=est(1.8, "pan head M3", 0.4)),
        look=dict(type="screw", style="cross"),
        colour="#8a8b8d",
        material="steel, zinc plated",
        refs=[("S1", "holes in the four corners, number 52")] + UND,
    )
    for i, (x, y) in enumerate(((311, 85), (9, 85), (311, 399), (9, 399))):
        P.place(
            "screw_shell",
            f"screw_shell_{i + 1}",
            est(x, src, 5),
            est(y, src, 5),
            38.7,
            axis=(0, 0, -1),
            rot=23 * i,
            parent="lower",
        )
    P.place(
        "screw_shell",
        "screw_nose",
        est(167.5, src, 3),
        est(396.5, src, 3),
        29.1,
        axis=(0, 0, -1),
        parent="lower",
        note="in the pocket of the front slope",
    )


UND = []
bottom_plate("DNH3019", "#a9adb0", DEPTH_U)

P.part(
    "foot",
    "Rubber foot (insulator)",
    "foot",
    dict(dia=drw(67.02, "M19", "F13 rear"), h=drw(31.2, "M19", "desk to chassis")),
    look=dict(type="foot"),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [17.8, 0],
            [24.0, 6.2],
            [32.9, 6.2],
            [33.5, 7.2],
            [33.5, 29.5],
            [32.8, 30.24],
            [23.0, 30.24],
            [23.0, 31.2],
            [0, 31.2],
        ],
        base="desk",
        c="drw",
        src="M19",
        tol=0.3,
    ),
    material="rubber on a plastic core",
    colour=RUB,
    finish="satin",
    maker_part="DXB2057",
    refs=[("M19", "side outline"), ("S1", "number 39"), ("UREARL", "finish")],
    build=["Revolve."],
    mount="one screw BPZ30P100FTB from below",
)
P.part(
    "foot_screw",
    "Foot screw",
    "screw",
    dict(dia=est(5.4, "pan head M3", 0.4), h=est(2.0, "pan head M3", 0.4)),
    look=dict(type="screw"),
    colour="#2a2a2c",
    material="steel",
    maker_part="BPZ30P100FTB",
    refs=[("S1", "number 54")],
)
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        drw(x, "M19", "middle in the front and rear drawings"),
        photo(
            y,
            "REAR",
            "scale of the rear pair in the rear picture gives 56; the isometric view of the chassis gives 61 and 365; the same foot DXB2057 on the CDJ-2000 stands at 56 and 367 in a photo of its underside",
            4,
        ),
        0,
        parent="lower",
    )
    P.place(
        "foot_screw",
        f"foot_screw_{i + 1}",
        drw(x, "M19", "middle of the foot"),
        drw(y, "S1", "middle of the foot", 4),
        -0.0 + 2.4,
        axis=(0, 0, -1),
        parent=f"foot_{i + 1}",
        note="deep in the foot, seen from below",
    )

# ---- display housing ---------------------------------------------------------------------------------------------------------
q = lambda t, d=0.0: [round(10.7 + t * nz - d * ny, 2), round(105.6 - t * ny - d * nz, 2)]  # t down the face, d below it
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(w=drw(230.0, "M16", "F333"), d=drw(112, "M16", "to the lip"), h=drw(44.2, "M19", "from 61.5 to 105.7")),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#121213",
    finish="gloss black rear wall, satin edges",
    maker_part="DNK6037",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="desk",
        solids=shell(
            [
                dict(
                    side=[q(0), q(100.8), [111.0, 77.4], [112.4, 74.5], [112.4, 61.6], [16.0, 61.6], [1.0, 67.4], [0, 70.0]],
                    w=229.96,
                    round=0.8,
                ),
                dict(
                    inset=[[0, 0], [0, 10]],
                    w=228.6,
                    d=100.4,
                    r=3.0,
                    at=[160, q(50.4, 1.5)[0], q(50.4, 1.5)[1]],
                    axis=[0, ny, nz],
                    cut=True,
                ),
                *[
                    dict(box=[w, 8, 0.8], at=[x, 9.0, z], cut=True)
                    for x, w in ((261.9, 15.5), (213.8, 60), (106.8, 100), (55.8, 10.5))
                    for z in (62.6, 63.9, 65.2)
                ],
                *[dict(cyl=[7.6, 5], at=[x, 7.0, 62.0], axis=[0, -0.36, 0.93], cut=True) for x in (246.3, 173.8, 69.4)],
            ]
        ),
    ),
    detail=[
        "Slab that leans 15 degrees; its rear wall stands square to it and overhangs the sockets.",
        "Vent slots in three rows and three screw wells in the sloped underside.",
    ],
    refs=[
        ("M16", "plan"),
        ("M19", "front and rear outline"),
        ("S1", "the housing from the side"),
        ("HERO", "lean"),
        ("REAR", "underside"),
    ],
    build=["Pull the end outline 230 mm wide.", "Let the glass panel in."],
    unknown=["end of the slab below the deck line"],
)
P.place("display_housing", "display_housing", CX, CY, 0, parent="body")
LCD = S(160.0, 67.2, 140.0, 72.0)
lu, lv = P.planes["screen"].uv(float(LCD.x), float(LCD.y0)), P.planes["screen"].uv(float(LCD.x), float(LCD.y1))
P.part(
    "display_panel",
    "Display panel (glass)",
    "panel",
    dict(
        w=drw(228.6, "M16", "F336"),
        d=drw(100.4, "HERO", "F336 laid on the 15 degree face", 0.4),
        h=est(1.5, "acrylic sheet", 0.4),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r=drw(3.25, "M16", "F336.r"),
        window_w=LCD.w,
        window_d=drw(round(float(LCD.h) / nz, 2), "M16", "window laid on the face"),
    ),
    material="acrylic, printed from below",
    colour="#08080a",
    finish="high gloss black",
    maker_part="DAH2874",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="floor of the pocket",
        solids=[
            dict(inset=[[0, 0], [0, 1.2], [0.3, 1.5]], w=228.4, d=100.2, r=3.2),
            dict(box=[140.0, 74.55, 4], at=[0, round((lu[1] + lv[1]) / 2 - 50.4, 2), -1], cut=True),
        ],
    ),
    refs=[("M16", "outline and window"), ("S1", "the panel on its own"), ("UDISP", "gloss")],
    build=["Sheet with the clear window; all keys come through it."],
)
P.place("display_panel", "display_panel", None, None, -1.5, on="screen", uv=(114.3, 50.4), parent="display_housing")
P.part(
    "lcd",
    "Colour LCD 6.1 inch",
    "display",
    dict(w=LCD.w, d=drw(74.5, "M16", "window laid on the face"), h=est(0.6, "thin model of the glass", 0.2)),
    look=dict(type="display", style="lcd"),
    material="glass",
    colour="#0b1016",
    finish="dark grey when off, blue and black pages when on",
    maker_part="CWX3970",
    refs=[("M16", "window"), ("ULIT", "lit"), ("UDISP", "off")],
)
P.place(
    "lcd", "lcd", None, None, -1.3, on="screen", uv=(round((lu[0]), 2), round((lu[1] + lv[1]) / 2, 2)), parent="display_panel"
)
kf = lambda f: dict(w=f.w, d=drw(round(float(f.h) / nz, 2), "M16", "laid on the face"))


def bar_key(id, name, x, y, num, refs, body="#121213", frame="#d7d28a"):
    a, b = S(x, y, 30.8 if x > 100 else 22.4), S(x, y, 28.4 if x > 100 else 20.0)
    w, d, w2, d2 = float(a.w), float(a.h) / nz, float(b.w), float(b.h) / nz
    if id not in P.parts:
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
                base="glass",
                solids=[
                    dict(
                        inset=[[0, 0], [0, 0.9], [0.35, 1.2]],
                        w=round(w - 0.6, 2),
                        d=round(d - 0.6, 2),
                        r=0.9,
                        colour=frame,
                        glow=0.7,
                    ),
                    dict(inset=[[0, 0], [0, 1.2], [0.3, 1.4]], w=w2, d=round(d2, 2), r=0.6, colour=body),
                ],
            ),
            refs=refs,
            build=["Clear frame, black cap 1.4 mm narrower on each side."],
        )
    return a


for i, (y, t, c) in enumerate(
    (
        (25.2, "rekordbox", "#e8e8e8"),
        (39.2, "LINK", "#4a64ff"),
        (53.2, "USB", "#d7d28a"),
        (67.3, "SD", "#d7d28a"),
        (81.3, "DISC", "#d7d28a"),
    )
):
    k = {"#e8e8e8": "key_device_white", "#4a64ff": "key_device_blue"}.get(c, "key_device")
    P.put(
        (
            k
            if bar_key(
                k,
                "Device select key" + (" (white frame)" if "white" in k else " (blue frame)" if "blue" in k else ""),
                68.0,
                y,
                "DAC2808",
                [("M16", "plan"), ("ULIT", "lit frames"), ("UDISP", "off")],
                frame=c,
            )
            else k
        ),
        f"source.{t.lower()}",
        S(68.0, y, 22.4),
        "source",
        f"{t} source",
        on="screen",
        label=t,
    )
for x, t in ((106.6, "BROWSE"), (142.2, "TAG LIST"), (177.8, "INFO"), (213.4, "MENU")):
    bar_key("key_mode", "Browse mode key", x, 23.3, "DAC2807", [("M16", "plan"), ("ULIT", "lit frames")])
    P.put("key_mode", f"display.{t.lower().replace(' ', '_')}", S(x, 23.3, 30.8), "display", f"{t} page", on="screen", label=t)
f = S(245.0, 23.3, 16.3)
P.part(
    "key_back",
    "BACK key",
    "button",
    dict(**kf(S(245.0, 23.3, 14.0)), h=hp(1.4, "key top", 0.4)),
    dims=dict(corner_r=3.6, frame_w=f.w, frame_d=f.h),
    look=dict(type="button", style="oval"),
    colour="#1a1a1c",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="glass",
        solids=[
            dict(inset=[[0, 0], [0, 0.5], [0.4, 0.7]], w=16.1, d=9.2, r=4.5, colour="#77787a", metal=True),
            dict(inset=[[0, 0], [0, 1.1], [0.5, 1.4]], w=14.0, d=7.0, r=3.5),
            dict(box=[8.0, 0.9, 0.06], at=[0, 0, 1.4], r=0.4, colour="#3a3a3c"),
        ],
    ),
    refs=[("M16", "plan"), ("TOP", "thin metal rim")],
    build=["Oval cap with a short raised bar."],
)
P.put("key_back", "display.back", f, "display", "BACK", on="screen", label="BACK")
f = S(264.5, 23.3, 10.2)
P.part(
    "key_tag",
    "TAG TRACK / REMOVE key",
    "button",
    dict(dia=S(264.5, 23.3, 7.8).w, h=hp(1.4, "key top", 0.4)),
    dims=dict(rim_dia=f.w),
    look=dict(type="button", style="round"),
    colour="#1a1a1c",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="glass",
        solids=[
            dict(cyl=[10.0, 0.45], bevel=0.2, colour="#2c2c2e"),
            dict(rz=[[0, 0], [4.45, 0], [4.45, 0.9], [3.6, 1.4], [0, 1.5]]),
        ],
    ),
    refs=[("M16", "plan")],
)
P.put("key_tag", "display.tag_track", f, "display", "TAG TRACK / REMOVE", on="screen", label="TAG TRACK / REMOVE")
P.part(
    "key_quantize",
    "QUANTIZE key",
    "button",
    dict(dia=S(59.5, 98.2, 8.2).w, h=hp(1.4, "key top", 0.4)),
    look=dict(type="button", style="round", light="#ff2a2a"),
    colour="#1a1a1c",
    finish="satin",
    maker_part="DAC2809",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="glass",
        solids=[
            dict(cyl=[9.2, 0.45], bevel=0.2, colour="#2c2c2e"),
            dict(rz=[[0, 0], [4.1, 0], [4.1, 0.9], [3.2, 1.4], [0, 1.5]]),
            dict(cyl=[2.5, 0.08], at=[0, 0, 1.47], colour="#ff2a2a", glow=1.0),
        ],
    ),
    refs=[("M16", "plan"), ("TOP", "red lens")],
)
P.part(
    "key_time",
    "TIME MODE / AUTO CUE key",
    "button",
    dict(dia=S(76.5, 98.2, 8.2).w, h=hp(1.4, "key top", 0.4)),
    look=dict(type="button", style="round"),
    colour="#1a1a1c",
    finish="satin",
    maker_part="DAC2809",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="glass",
        solids=[
            dict(cyl=[9.2, 0.45], bevel=0.2, colour="#2c2c2e"),
            dict(rz=[[0, 0], [4.1, 0], [4.1, 0.9], [3.2, 1.4], [0, 1.5]]),
        ],
    ),
    refs=[("M16", "plan")],
)
P.put("key_quantize", "display.quantize", S(59.5, 98.2, 9.4), "display", "QUANTIZE", on="screen", label="QUANTIZE")
P.put("key_time", "display.time_mode", S(76.5, 98.2, 9.4), "display", "TIME MODE / AUTO CUE", on="screen", label="TIME MODE")
P.part(
    "browse_ring",
    "Lens ring round the browse dial",
    "ring",
    dict(dia=S(251.0, 55.0, 37.3).w, h=hp(1.6, "crown of the ring", 0.4)),
    look=dict(type="ring"),
    light=dict(colour="#f2f6ff", where="inner clear band"),
    colour="#0f0f10",
    finish="gloss black outside, clear band 27 to 31 mm",
    maker_part="DNK5322",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="glass",
        solids=[
            dict(rz=[[15.2, 0], [18.6, 0], [18.4, 0.7], [16.6, 1.6], [15.2, 1.5], [15.2, 0]]),
            dict(rz=[[12.6, 0], [15.2, 0], [15.2, 1.4], [13.5, 1.2], [12.6, 0.3], [12.6, 0]], colour="#f2f6ff", glow=0.8),
        ],
    ),
    refs=[("M16", "circles 37.3, 27 and 25"), ("TOP", "white glow"), ("UDISP", "off")],
)
P.place("browse_ring", "browse_ring", S(251.0, 55.0, 37.3).x, S(251.0, 55.0, 37.3).y, 0, on="screen", parent="display_panel")
bh = 12.1
P.part(
    "browse_dial",
    "Browse dial (rotary selector)",
    "encoder",
    dict(
        dia=S(251.0, 53.2, 19.0).w,
        h=drw(bh, "M19", "top at 106.39 above the desk, through the 15 degree lean", 0.4),
        top_dia=S(251.0, 57.4, 15.0).w,
    ),
    look=dict(type="encoder", style="push", cap_color="#8e8f91", body_color="#141415"),
    colour="#17171a",
    finish="spun aluminium cap in a black grip with scallops",
    maker_part="DAA1246",
    motion=dict(kind="rotate+press", axis="normal", detents=est(24, "usual encoder", 12)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="glass",
        solids=[
            dict(rz=[[0, 0], [9.9, 0], [9.5, 1.0], [9.1, bh - 1.4], [8.3, bh - 0.3], [0, bh - 0.3]]),
            *[
                dict(
                    cyl=[3.6, bh + 1],
                    at=[round(10.35 * math.sin(math.radians(a)), 2), round(-10.35 * math.cos(math.radians(a)), 2), 1.2],
                    cut=True,
                )
                for a in range(0, 360, 24)
            ],
            dict(rz=[[0, bh - 0.4], [7.5, bh - 0.4], [7.5, bh - 0.15], [7.0, bh], [0, bh - 0.25]], colour="#8e8f91", metal=True),
        ],
    ),
    refs=[("M16", "circles 19 and 15"), ("M19", "top at 106.4"), ("TOP", "spun cap")],
)
P.put("browse_dial", "display.browse_dial", S(251.0, 55.0, 37.3), "display", "Rotary selector (turn, push = enter)", on="screen")

# ---- needle search ------------------------------------------------------------------------------------------------------------
N = S(160.0, 122.6, 137.0)
P.part(
    "needle_strip",
    "Needle search touch strip",
    "pad",
    dict(w=N.w, d=drw(11.2, "M16", "F337 laid on the strip", 0.3), h=est(1.2, "cap over the sensor", 0.4)),
    dims=dict(corner_r=drw(5.45, "M16", "F337.r")),
    look=dict(type="touch_strip"),
    colour="#2f2f30",
    finish="fine matt, printed scale",
    profile=dict(kind="inset", inset=[[0, 0], [0, 0.9], [0.4, 1.2]], base="floor of the recess", c="drw", src="M16", tol=0.3),
    refs=[("M16", "outline and marks"), ("HERO", "lean and height"), ("UDISP", "colour")],
)
P.put("needle_strip", "deck.needle_search", N, "deck", "Needle search pad", on="needle", h_seat=-1.2, label="NEEDLE SEARCH")

# ---- jog ------------------------------------------------------------------------------------------------------------------------
JX, JY, JZ = 160.01, 261.71, 86.72
cone = lambda r: (102.2 - r) * 14.94 / 15.15  # height above the panel of the ring's 44.6 degree flank
P.part(
    "jog_ring",
    "Jog dial ring with finger dimples",
    "jog",
    dict(dia=drw(204.4, "M19", "F60 at the panel"), h=drw(14.94, "M19", "panel to rim")),
    dims=dict(dimples=24, dimple_dia=S(JX, JY - 94.6, 17.9, tol=1.2).w, top_dia=drw(174.0, "M19", "F60 top")),
    look=dict(type="jog_ring", dot_color="#3a3a3b"),
    material="ABS (est)",
    colour="#4c4c4a",
    finish="dark translucent grey, satin",
    maker_part="DNK6064",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.3,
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
    refs=[("M16", "dimples and dots"), ("M19", "side outline"), ("CSLIP", "dimples close up"), ("UFRONT", "finish")],
    build=["Revolve the flank.", "Cut 24 balls.", "Set 72 domes."],
    unknown=["depth of the dimples: 1.5 +- 0.5 mm"],
)
P.part(
    "jog_plate",
    "Jog plate",
    "platter",
    dict(dia=drw(170.6, "M19", "F191"), h=drw(18.01, "M19", "panel to plate top")),
    dims=dict(window_dia=S(JX, JY, 80.5).w),
    look=dict(type="jog", cap_color="#a4a4a2"),
    material="aluminium",
    colour="#a4a4a2",
    finish="fine turned, clear lens rim 86.3 mm radius that glows white or red",
    maker_part="DAH2907",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.2,
        base="panel",
        solids=[
            dict(rz=[[40.25, 10], [83.4, 10], [83.4, 18.01], [40.25, 18.01], [40.25, 10]], colour="#a4a4a2", metal=True),
            dict(
                rz=[[83.4, 10], [86.2, 10], [86.2, 15.0], [85.3, 16.63], [83.9, 18.01], [83.4, 18.01], [83.4, 10]],
                colour="#cfe0ea",
                glow=0.45,
            ),
        ],
    ),
    motion=dict(kind="rotate+press", axis="z", range_deg=360),
    refs=[("M16", "circles"), ("M19", "side outline"), ("UTOP", "colour"), ("ULIT", "glowing rim")],
    build=["Turned disc with a clear bevelled rim."],
)
P.part(
    "jog_display",
    "Jog display window",
    "display",
    dict(dia=S(JX, JY, 80.5).w, h=est(1.0, "clear cover", 0.4)),
    look=dict(type="display", style="round"),
    material="clear plate over a round display",
    colour="#060607",
    finish="gloss black",
    maker_part="DAH2609",
    refs=[("M16", "circle 80.5"), ("M21", "what it shows"), ("TOP", "glowing segments")],
)
P.part(
    "jog_well",
    "Bezel round the jog",
    "bezel",
    dict(dia=drw(216.0, "M16", "F480"), h=est(4.25, "step down to the ring", 1)),
    look=dict(type="bezel"),
    colour="#2d2e30",
    finish="satin, bright edge",
    profile=dict(
        kind="revolve",
        rz=[[102.7, 0], [108.0, 0], [108.0, 4.0], [107.6, 4.25], [105.0, 4.0], [103.0, 1.5], [102.7, 0]],
        base="4 below the panel",
        c="drw",
        src="M16",
        tol=0.5,
    ),
    refs=[("M16", "circles 206, 210 and 216"), ("TOP", "bright edge")],
    unknown=["depth of the step"],
)
P.place("jog_well", "jog_well", drw(JX, "M16", "F480"), drw(JY, "M16", "F480"), H - 4.0, parent="body")
P.put("jog_ring", "deck.jog_ring", (drw(JX, "M16", "F480"), drw(JY, "M16", "F480")), "deck", "Jog dial, ring")
P.put("jog_plate", "deck.jog", (drw(JX, "M16", "F480"), drw(JY, "M16", "F480")), "deck", "Jog dial, touch plate")
P.place("jog_display", "jog_display", drw(JX, "M16", "F481"), drw(JY, "M16", "F481"), H + 16.9, parent="deck.jog")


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
    seat=0.0,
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


RING = lambda r0, r1, h: dict(rz=[[r0, -2], [r1, -2], [r1, h - 0.3], [r1 - 0.3, h], [r0 + 0.2, h], [r0, h - 0.2], [r0, -2]])


def big_key(id, name, y, light):
    f = S(23.0, y, 36.4)
    P.part(
        id,
        name,
        "button",
        dict(dia=S(23.0, y, 28.8).w, h=hp(3.4, "cap top")),
        dims=dict(opening_dia=37.0, lens_dia=f.w),
        look=dict(type="button", style="transport", light=light),
        light=dict(colour=light, where="lens ring round the cap"),
        material="aluminium cap on ABS",
        colour="#a9a9a8",
        finish="spun aluminium with a turned rim",
        maker_part="DXB2126 (cap and holder), DNK5315 (lens ring)",
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "tact switch", 0.3)),
        profile=dict(
            kind="shell",
            c="drw",
            src="M16",
            tol=0.3,
            base="panel",
            solids=[
                dict(
                    rz=[[0, -2], [14.4, -2], [14.4, 2.9], [13.9, 3.35], [13.4, 3.4], [13.2, 3.25], [0, 3.25]],
                    colour="#a9a9a8",
                    metal=True,
                ),
                dict(
                    rz=[[15.0, -2], [18.2, -2], [18.2, 0.55], [16.9, 1.5], [15.6, 1.5], [15.0, 0.6], [15.0, -2]],
                    colour=light,
                    glow=0.8,
                ),
            ],
        ),
        detail=["Black gap of 0.6 mm between cap and lens ring."],
        refs=[("M16", "circles"), ("HERO", "heights"), ("UCUE", "lit ring, spun cap")],
        build=["Revolve cap and ring.", "Turned lines from the middle."],
    )


big_key("key_play", "PLAY / PAUSE key", 375.7, "#1fe08a")
big_key("key_cue", "CUE key", 329.7, "#ff8a1a")
P.put("key_play", "deck.play", S(23.0, 375.7, 36.4), "transport", "Play / pause", label="PLAY / PAUSE")
P.put("key_cue", "deck.cue", S(23.0, 329.7, 36.4), "transport", "Cue", label="CUE")
P.part(
    "pair_well",
    "Recess round a pair of search keys",
    "bezel",
    dict(w=S(23.0, 259.2, 37.4).w, d=S(23.0, 259.2, 37.4).h, h=est(1.2, "shallow groove", 0.4)),
    dims=dict(opening_w=S(23.0, 259.2, 37.4).w, opening_d=S(23.0, 259.2, 37.4).h, opening_corner_r=8.6),
    look=dict(type="bezel"),
    colour="#141415",
    finish="satin",
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="0.6 below the panel",
        solids=[
            dict(inset=[[0, 0], [0, 0.9], [0.4, 1.1]], w=37.3, d=17.3, r=8.6),
            dict(cyl=[15.3, 6], at=[-10, 0, -2], cut=True),
            dict(cyl=[15.3, 6], at=[10, 0, -2], cut=True),
        ],
    ),
    refs=[("M16", "outline"), ("CSLIP", "edge")],
)
round_key(
    "key_search",
    "Search key",
    13.0,
    259.2,
    12.2,
    2.1,
    "DAC2468",
    [("M16", "circles"), ("UCUE", "spun face"), ("HERO", "height")],
    colour="#29292b",
    finish="spun black",
    light=dict(colour="#ffae20", where="arrows"),
    hole=14.0,
)
for y, n, i in ((259.2, "Track search", "track"), (289.2, "Search", "search")):
    P.place("pair_well", f"pair_well_{i}", S(23.0, y, 37.4).x, S(23.0, y, 37.4).y, H - 0.9, parent="body")
    for x, s, t in ((13.0, "back", "back"), (33.0, "fwd", "forward")):
        P.put("key_search", f"transport.{i}_{s}", S(x, y, 15.2), "transport", f"{n} {t}", label=n.upper())
P.part(
    "key_hotcue",
    "HOT CUE key",
    "button",
    dict(w=S(23.0, 111.2, 21.8).w, d=S(23.0, 111.2, 21.8).h, h=hp(1.9, "key top")),
    dims=dict(opening_w=S(23.0, 111.2, 24.2).w, opening_d=S(23.0, 111.2, 24.2).h, opening_corner_r=1.0),
    look=dict(type="button", style="framed"),
    colour="#1a1a1c",
    finish="spun gloss black",
    maker_part="DAC2469",
    light=dict(colour="#7ddc4a", where="letter"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="panel",
        solids=[
            dict(inset=[[0, -2], [0, 1.2], [0.7, 1.9]], w=21.8, d=10.8, r=0.8),
            dict(inset=[[0, -2], [0, 0.4]], w=24.1, d=13.1, r=1.0, colour="#0e0e0f"),
        ],
    ),
    refs=[("M16", "plan"), ("HERO", "height"), ("UCUE", "finish")],
)
for y, t in ((111.2, "A"), (136.2, "B"), (161.2, "C")):
    P.put("key_hotcue", f"hotcue.{t.lower()}", S(23.0, y, 24.2), "hot_cue", f"Hot cue {t}", label=t)
P.part(
    "key_rec",
    "REC / CALL mode key",
    "button",
    dict(w=S(23.0, 186.7, 9.2).w, d=S(23.0, 186.7, 9.2).h, h=hp(0.3, "key top")),
    look=dict(type="button", style="square"),
    colour="#3a3a3c",
    finish="satin",
    maker_part="DAC2466",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.3,
        base="panel",
        solids=[dict(inset=[[0, -2], [0, -0.2], [0.65, 0.3]], w=9.2, d=7.7, r=0.7)],
    ),
    refs=[("M16", "plan"), ("TOP", "bevel")],
)
P.part(
    "rec_well",
    "Recess round REC / CALL",
    "bezel",
    dict(w=S(23.0, 186.7, 23.0).w, d=S(23.0, 186.7, 23.0).h, h=est(1.0, "recess", 0.4)),
    dims=dict(opening_w=S(23.0, 186.7, 23.0).w, opening_d=S(23.0, 186.7, 23.0).h, opening_corner_r=1),
    look=dict(type="bezel"),
    colour="#1b1b1d",
    finish="matt",
    refs=[("M16", "outline"), ("TOP", "dark frame")],
)
P.place("rec_well", "rec_well", S(23.0, 186.7, 23.0).x, S(23.0, 186.7, 23.0).y, H - 2.4, parent="body")
P.put("key_rec", "hotcue.rec_call", S(23.0, 186.7, 9.2), "hot_cue", "Hot cue record / call", label="REC / CALL")
round_key(
    "key_loop",
    "Loop IN / OUT key",
    59.0,
    146.7,
    13.1,
    1.2,
    "DAC2470",
    [("M16", "circles"), ("UDISP", "off: silver grey"), ("ULIT", "lit amber")],
    colour="#e9a544",
    finish="clear cap, frosted, lit amber",
    hole=17.7,
    light=dict(colour="#ffb347", where="whole cap"),
    solids=[dict(rz=[[7.1, -2], [8.85, -2], [8.85, 0.2], [8.4, 0.7], [7.4, 0.7], [7.1, 0.3], [7.1, -2]], colour="#17171a")],
)
round_key(
    "key_reloop",
    "RELOOP / EXIT key",
    115.0,
    146.7,
    8.0,
    -0.2,
    "DAC2471",
    [("M16", "circles"), ("TOP", "cone and amber lens")],
    hole=16.5,
    lens=(2.6, "#ffae40"),
    solids=[dict(rz=[[4.6, -2.6], [8.2, -0.4], [8.25, 0.1], [7.7, 0.3], [4.6, -1.5], [4.6, -2.6]], colour="#59595b", metal=True)],
)
P.put("key_loop", "loop.in", S(59.0, 146.7, 17.7), "loop", "Loop in / 4 beat / in adjust", label="IN/-4BEAT")
P.put("key_loop", "loop.out", S(84.5, 146.7, 17.7), "loop", "Loop out / out adjust", label="OUT")
P.put("key_reloop", "loop.reloop", S(115.0, 146.7, 16.5), "loop", "Reloop / exit", label="RELOOP/EXIT")
round_key(
    "key_small",
    "Small round key",
    59.0,
    171.7,
    8.2,
    1.4,
    "DAC2472",
    [("M16", "circles"), ("CSLIP", "domed face, thin rim"), ("HERO", "height")],
    hole=9.2,
    solids=[dict(rz=[[0, 1.35], [2.9, 1.35], [1.6, 1.6], [0, 1.7]])],
)
round_key(
    "key_lens",
    "Small round key with a red lens",
    59.0,
    191.3,
    8.2,
    1.4,
    "DAC2865 (SLIP), DAC2474 (MASTER TEMPO)",
    [("M16", "circles"), ("CSLIP", "red lens"), ("CTEMPO", "red lens")],
    hole=9.2,
    lens=(3.0, "#ff2a20"),
)
P.put("key_small", "loop.loop_mode", S(59.0, 171.7, 9.2), "loop", "LOOP MODE", label="LOOP MODE")
P.put("key_lens", "loop.slip", S(59.0, 191.3, 9.2), "loop", "SLIP", label="SLIP")
for x, i, n, l in (
    (207.5, "call_back", "Cue / loop call back, loop 1/2X", "CALL"),
    (225.3, "call_fwd", "Cue / loop call forward, loop 2X", "CALL"),
    (265.0, "memory", "Cue / loop memory", "MEMORY"),
):
    P.put("key_small", f"cue_loop.{i}", S(x, 146.7, 9.2), "cue_loop", n, label=l)
round_key(
    "key_delete",
    "DELETE key",
    247.0,
    146.7,
    7.9,
    -1.3,
    "DAC2467 (est)",
    [("M16", "circles"), ("TOP", "cone")],
    hole=14.5,
    solids=[
        dict(rz=[[4.6, -2.8], [7.2, -0.6], [7.25, 0.1], [6.7, 0.35], [4.6, -1.7], [4.6, -2.8]], colour="#8a8b8d", metal=True)
    ],
)
P.put("key_delete", "cue_loop.delete", S(247.0, 146.7, 14.5), "cue_loop", "Cue / loop delete", label="DELETE")
round_key(
    "key_tempo_reset",
    "TEMPO RESET key",
    265.2,
    320.7,
    6.7,
    -1.4,
    "DAC2475",
    [("M16", "circles"), ("ULIP", "deep cone")],
    hole=13.1,
    solids=[dict(rz=[[3.9, -2.9], [6.4, -0.7], [6.55, 0.1], [6.0, 0.35], [3.9, -1.8], [3.9, -2.9]], colour="#4a4a4c")],
)
P.put("key_tempo_reset", "tempo.reset", S(265.2, 320.7, 13.1), "tempo", "TEMPO RESET", label="TEMPO RESET")
round_key(
    "key_range",
    "TEMPO range key",
    297.0,
    222.7,
    8.0,
    1.4,
    "DAC2474",
    [("M16", "circles"), ("CTEMPO", "metal look")],
    colour="#77777a",
    metal=True,
    finish="spun grey",
    hole=10.2,
)
P.put("key_range", "tempo.range", S(297.0, 222.7, 10.2), "tempo", "TEMPO range", label="TEMPO")
P.put("key_lens", "tempo.master_tempo", S(297.0, 246.7, 10.2), "tempo", "MASTER TEMPO", label="MASTER TEMPO")
round_key(
    "key_sync",
    "BEAT SYNC key",
    287.0,
    198.7,
    12.9,
    1.8,
    "DAC2810",
    [("M16", "circles"), ("TOP", "spun face with a clear field"), ("ULIT", "lit")],
    colour="#a9a9a8",
    metal=True,
    finish="spun aluminium look",
    hole=13.8,
    light=dict(colour="#dfe9ff", where="field with the word"),
    solids=[dict(box=[10.4, 4.2, 0.08], at=[0, 0, 1.8], r=0.5, colour="#dfe9ff", glow=0.7)],
)
round_key(
    "key_master",
    "BEAT SYNC MASTER key",
    307.0,
    198.7,
    12.9,
    1.8,
    "DAC2810",
    [("M16", "circles"), ("TOP", "spun face with a clear field")],
    colour="#a9a9a8",
    metal=True,
    finish="spun aluminium look",
    hole=13.8,
    light=dict(colour="#ffab2e", where="field with the word"),
    solids=[dict(box=[10.4, 4.2, 0.08], at=[0, 0, 1.8], r=0.5, colour="#ffab2e", glow=0.7)],
)
P.part(
    "sync_well",
    "Recess round SYNC and MASTER",
    "bezel",
    dict(w=S(297.0, 198.7, 37.4).w, d=S(297.0, 198.7, 37.4).h, h=est(1.2, "shallow groove", 0.4)),
    dims=dict(opening_w=S(297.0, 198.7, 37.4).w, opening_d=S(297.0, 198.7, 37.4).h, opening_corner_r=8.6),
    look=dict(type="bezel"),
    colour="#141415",
    finish="satin",
    same_as="pair_well",
    profile=P.parts["pair_well"]["profile"],
    refs=[("M16", "same outline as the pair of search keys")],
)
P.place("sync_well", "sync_well", S(297.0, 198.7, 37.4).x, S(297.0, 198.7, 37.4).y, H - 0.9, parent="body")
P.put("key_sync", "sync.sync", S(287.0, 198.7, 15.2), "sync", "BEAT SYNC", label="SYNC")
P.put("key_master", "sync.master", S(307.0, 198.7, 15.2), "sync", "SYNC MASTER", label="MASTER")
f = S(34.0, 52.7, 11.0)
round_key(
    "key_usb_stop",
    "USB STOP key",
    34.0,
    52.7,
    7.0,
    1.0,
    "DAC2477",
    [("M16", "circles"), ("CSD", "close up")],
    hole=11.0,
    solids=[
        dict(
            rz=[[4.05, -2], [5.5, -2], [5.5, 0.1], [5.0, 0.5], [4.3, 0.5], [4.05, 0.2], [4.05, -2]], colour="#3c3c3e", metal=True
        )
    ],
)
P.put("key_usb_stop", "media.usb_stop", f, "media", "USB STOP", label="USB STOP")
P.part(
    "eject_guard",
    "Guard ring of the eject key",
    "ring",
    dict(dia=S(297.0, 58.7, 23.4).w, h=hp(2.0, "crown of the ring")),
    dims=dict(opening_dia=23.2),
    look=dict(type="ring"),
    material="metal look on ABS",
    colour="#3b3c3e",
    finish="satin metal",
    maker_part="DNK3958",
    profile=dict(
        kind="revolve",
        rz=[[7.6, -2.5], [11.7, -2.5], [11.7, 0.4], [10.6, 1.8], [10.2, 2.0], [9.8, 1.8], [7.6, -1.2], [7.6, -2.5]],
        base="panel",
        c="drw",
        src="M16",
        tol=0.4,
    ),
    refs=[("M16", "circles 23.4 and 14.8"), ("HERO", "height"), ("TOP", "cone")],
)
P.place("eject_guard", "eject_guard", S(297.0, 58.7, 23.4).x, S(297.0, 58.7, 23.4).y, H, parent="body")
round_key(
    "key_eject",
    "DISC EJECT key",
    297.0,
    58.7,
    13.4,
    0.9,
    "DAC2476",
    [("M16", "circles"), ("TOP", "sign")],
    hole=14.8,
    light=dict(colour="#d9e86a", where="eject sign"),
)
P.put("key_eject", "media.eject", S(297.0, 58.7, 14.8), "media", "DISC EJECT", label="DISC EJECT")

# JOG MODE bay
B = S(297.0, 166.2, 39.0)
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
            dict(box=[38.9, 17.9, 0.8], r=1.2),
            dict(inset=[[0, 0.5], [0, 2.3], [0.4, 2.6]], w=38.9, d=17.9, r=1.2),
            dict(box=[36.6, 15.6, 4], at=[0, 0, 0.8], r=0.8, cut=True),
        ],
    ),
    refs=[("M16", "outline"), ("HERO", "lenses 1.8 below the panel")],
)
P.place("mode_bay", "mode_bay", B.x, B.y, H - 2.6, parent="body")
P.part(
    "lens_vinyl",
    "VINYL lens",
    "lens",
    dict(w=S(286.5, 162.5, 13.5).w, d=S(286.5, 162.5, 13.5).h, h=est(1.0, "lens", 0.4)),
    look=dict(type="lens"),
    light=dict(colour="#3d6bff", where="whole lens"),
    colour="#3d6bff",
    finish="clear, lit blue",
    maker_part="DNK5317",
    refs=[("M16", "plan"), ("TOP", "colour"), ("ULIP", "lit")],
)
P.part(
    "lens_cdj",
    "CDJ lens",
    "lens",
    dict(w=S(286.5, 170.0, 13.5).w, d=S(286.5, 170.0, 13.5).h, h=est(1.0, "lens", 0.4)),
    look=dict(type="lens"),
    light=dict(colour="#e9ef4a", where="whole lens"),
    colour="#e9ef4a",
    finish="clear, lit yellow",
    maker_part="DNK5317",
    refs=[("M16", "plan"), ("TOP", "colour")],
)
P.put(
    "lens_vinyl",
    "jog_mode.vinyl_lamp",
    S(286.5, 162.5, 13.5),
    "jog_mode",
    "VINYL lamp",
    h_seat=-1.8,
    label="VINYL",
    z_base=H - 1.8,
)
P.put("lens_cdj", "jog_mode.cdj_lamp", S(286.5, 170.0, 13.5), "jog_mode", "CDJ lamp", h_seat=-1.8, label="CDJ", z_base=H - 1.8)
K = S(305.0, 166.2, 15.2)
P.part(
    "key_jog_mode",
    "JOG MODE key",
    "button",
    dict(w=K.w, d=K.h, h=hp(0.6, "key top against the panel: it stands 0.6 below to level", 0.6)),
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
        solids=[dict(inset=[[0, -2], [0, -0.6], [0.6, 0]], w=15.2, d=12.2, r=0.8)],
    ),
    refs=[("M16", "plan"), ("TOP", "bevel and lettering")],
)
P.put("key_jog_mode", "jog_mode.key", K, "jog_mode", "JOG MODE", label="JOG MODE")

# knobs
KX, KY = 297.0, 111.7
flute = [
    [round(r * math.sin(math.radians(a)), 2), round(-r * math.cos(math.radians(a)), 2)]
    for i in range(18)
    for a, r in ((20 * i - 5.5, 6.75), (20 * i - 3, 6.2), (20 * i + 3, 6.2), (20 * i + 5.5, 6.75))
]
P.part(
    "knob_vinyl",
    "VINYL SPEED ADJUST knob",
    "knob",
    dict(dia=S(KX, KY, 14.0).w, h=drw(15.0, "M19", "top at 101.72"), top_dia=S(KX, KY, 11.0).w),
    dims=dict(pointer_w=drw(1.1, "M16", "F452"), flutes=18),
    look=dict(type="knob", style="pointer", cap_color="#2b2b2d", body_color="#232325"),
    material="soft touch plastic",
    colour="#262628",
    finish="matt, white pointer over the edge",
    maker_part="DAA1303",
    motion=dict(kind="rotate", axis="z", range_deg=drw(270, "M16", "ticks", 6)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.3,
        base="panel",
        solids=[
            dict(cyl=[14.0, 2.1], bevel=0.4),
            dict(xy=flute, h=12.0, at=[0, 0, 2.0]),
            dict(rz=[[0, 13.9], [6.0, 13.9], [5.6, 14.7], [5.0, 15.0], [0, 15.0]]),
            dict(box=[1.1, 6.6, 0.12], at=[0, -2.9, 14.95], colour="#f2f2f2", r=0.3),
            dict(box=[1.1, 0.2, 11], at=[0, -6.72, 3.6], colour="#f2f2f2"),
        ],
    ),
    refs=[("M16", "circles and pointer"), ("M19", "side outline"), ("CTEMPO", "finish"), ("ULIP", "flutes")],
    build=["Skirt, 18 flutes, bevelled top.", "White pointer over top and side."],
    mount="push fit on a D shaft (est)",
)
P.put(
    "knob_vinyl", "jog_mode.touch_brake", S(KX, KY, 14.0), "jog_mode", "Vinyl speed adjust TOUCH / BRAKE", label="TOUCH / BRAKE"
)
P.put(
    "knob_vinyl",
    "jog_mode.release_start",
    S(KX, 139.2, 14.0),
    "jog_mode",
    "Vinyl speed adjust RELEASE / START",
    label="RELEASE / START",
)
J = S(251.0, 174.7, 16.0)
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
        dia=drw(14.26, "M16", "F347"),
        h=hp(6.5, "pointer 93.2, edge of the cap 92.8, in both solved pictures"),
        top_dia=drw(11.46, "M16", "F349"),
    ),
    dims=dict(pointer_w=drw(1.0, "M16", "F382"), base_dia=J.w),
    look=dict(type="knob", style="pointer", cap_color="#6b6c6e", body_color="#1a1a1c"),
    material="plastic with a turned metal cap",
    colour="#1c1c1e",
    finish="turned rings on the cap, knurled side",
    maker_part="DAC2528",
    motion=dict(kind="rotate", axis="z", range_deg=drw(285, "M16", "dots", 8)),
    profile=dict(
        kind="shell",
        c="photo",
        src="HERO",
        tol=0.5,
        base="panel",
        solids=[
            dict(cyl=[16.0, 0.6], bevel=0.3, colour="#101011"),
            dict(xy=jf, h=4.7, at=[0, 0, 0.5]),
            dict(rz=[[0, 5.1], [6.6, 5.1], [5.73, 6.1], [0, 6.1]], colour="#6b6c6e", metal=True),
            *[
                dict(rz=[[r - 0.35, 6.0], [r, 6.0], [r, 6.35], [r - 0.35, 6.35], [r - 0.35, 6.0]], colour="#38393b", metal=True)
                for r in (5.4, 4.6, 3.8, 3.0, 2.2, 1.4)
            ],
            dict(box=[1.0, 7.4, 0.15], at=[0, -3.3, 6.35], colour="#f2f2f2", r=0.3),
        ],
    ),
    refs=[("M16", "circles"), ("HERO", "height"), ("TOP", "rings")],
    build=["Knurled barrel, cap with turned rings, pointer."],
)
P.put("knob_jog_adjust", "jog_mode.jog_adjust", J, "jog_mode", "JOG ADJUST: weight of the jog dial", label="JOG ADJUST")

# direction lever
L = S(17.5, 222.2, 16.8, 14.6)
P.part(
    "lever_direction",
    "DIRECTION FWD / REV lever",
    "lever",
    dict(w=L.w, d=L.h, h=hp(13.6, "top of the lever: 100.2 to 100.5 in the drawings", 0.4)),
    dims=dict(
        opening_w=L.w,
        opening_d=L.h,
        opening_corner_r=0.4,
        top_w=drw(12.3, "M19", "F0 rear"),
        blade_thick=photo(5.0, "HERO", "blade", 0.6),
    ),
    look=dict(type="lever", style="rocker"),
    colour="#4a4a49",
    finish="satin grey, bright front edge",
    maker_part="DAC2478 (lever), DNK5344 (cap), DNK5312 (plate)",
    motion=dict(kind="tilt", axis="x", positions=2, travel_deg=est(50, "leans 25 degrees to either side", 12)),
    profile=dict(
        kind="shell",
        c="photo",
        src="HERO",
        tol=0.8,
        base="panel",
        solids=[
            dict(
                side=[[-3.0, -4], [-1.4, 0], [4.7, 13.0], [5.2, 13.6], [8.5, 12.4], [8.7, 11.8], [5.6, 0], [4.2, -4]],
                w=20,
                within=dict(pts=[[-7.7, -4], [-6.9, 3.6], [-6.15, 13.7], [6.15, 13.7], [6.9, 3.6], [7.7, -4]], d=40),
            )
        ],
    ),
    detail=[
        "Drawn in the place REV: the blade leans 25 degrees to the player; for FWD it leans to the rear.",
        "Dark open well behind and in front of the blade.",
    ],
    refs=[("M16", "opening"), ("M19", "front and rear outline"), ("TOP", "shape"), ("HERO", "shape and lean"), ("UCUE", "shape")],
    build=["Tapered blade 5 mm thick with a sloped flat top."],
    unknown=["side outline: seen only at an angle"],
)
P.put("lever_direction", "transport.direction", L, "transport", "Direction forward / reverse", label="DIRECTION")
P.part(
    "lens_rev",
    "REV lamp",
    "lens",
    dict(w=S(36.3, 226.7, 11.5).w, d=S(36.3, 226.7, 11.5).h, h=est(1.0, "flush lens", 0.4)),
    dims=dict(opening_w=11.6, opening_d=5.6, opening_corner_r=0.5),
    look=dict(type="lens"),
    light=dict(colour="#ff3b4b", where="whole lens"),
    colour="#ff3b4b",
    finish="clear, lit red",
    maker_part="DNK6017",
    refs=[("M16", "plan"), ("TOP", "lit"), ("UCUE", "off")],
)
P.put("lens_rev", "transport.rev_lamp", S(36.3, 226.7, 11.5), "transport", "REV lamp", z_base=H - 1.0, label="REV")

# tempo slider
Y0, Y1 = 270.7, 370.7
P.part(
    "tempo_sheet",
    "Slide sheet of the tempo slider",
    "bezel",
    dict(w=S(297.0, 320.7, 21.7).w, d=S(297.0, 320.7, 21.7).h, h=est(1.0, "floor sheet and rim", 0.3)),
    dims=dict(opening_w=S(297.0, 320.7, 21.7).w, opening_d=S(297.0, 320.7, 21.7).h, opening_corner_r=1.5),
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
        solids=[dict(box=[21.6, 125.6, 0.6], r=1.4), dict(box=[2.0, 106.4, 4], at=[0, 0, -1], r=1.0, cut=True)],
    ),
    refs=[("M16", "outline, slot 2 x 106.4 mm"), ("CTEMPO", "recess with a rounded edge")],
    unknown=["depth of the bay to better than 0.6 mm: 2.8 mm from two pictures"],
)
P.place("tempo_sheet", "tempo_sheet", S(297.0, 320.7, 21.7).x, S(297.0, 320.7, 21.7).y, H - 3.4, parent="body")
C = S(297.0, 320.7, 18.0, 20.0)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(cap=dict(w=C.w, d=C.h, h=hp(9.0, "ridge of the cap", 0.5), color="#2b2b2d", line=True, line_color="#f2f2f2")),
    dims=dict(ridge_d=drw(7.0, "M16", "F209")),
    look=dict(type="pitch_fader"),
    colour="#2b2b2d",
    finish="gloss black, white line",
    maker_part="DNK5981",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100, "M16", "scale from 270.7 to 370.7")),
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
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
            ),
            dict(box=[17.0, 1.0, 0.1], at=[0, 0, 4.36], colour="#f2f2f2"),
            dict(box=[1.6, 8, 6], at=[0, 0, -6]),
        ],
    ),
    refs=[("M16", "plan"), ("M19", "front outline"), ("ULIP", "dish with the white line in the middle"), ("HERO", "ridges")],
    build=["Two ridges with a dish between; white line in the dish."],
    unknown=["depth of the dish: 4 to 5 mm"],
)
P.put(
    "tempo_cap",
    "tempo.slider",
    C,
    "tempo",
    "TEMPO slider",
    slot=dict(x=297.0, y0=267.5, y1=373.9, w=2.0),
    scale=dict(x0=288.0, x1=306.0, y0=Y0, y1=Y1, ticks=51, major_every=5),
    label="TEMPO",
)
P.part(
    "led_zero",
    "Lamp at tempo 0",
    "led",
    dict(w=S(278.7, 320.7, 4.6).w, d=S(278.7, 320.7, 4.6).h, h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_w=4.7, opening_d=2.2, opening_corner_r=0.3),
    look=dict(type="led"),
    light=dict(colour="#c8d840", where="lens"),
    colour="#c8d840",
    maker_part="DNK5316",
    refs=[("M16", "plan"), ("TOP", "colour")],
)
P.put("led_zero", "tempo.zero_lamp", S(278.7, 320.7, 4.6), "tempo", "Lamp: slider at 0", z_base=H - 0.75)

# USB, SD, lamps
U = S(15.5, 34.6, 19.0)
P.part(
    "usb_cover",
    "Cover of the top USB socket",
    "other",
    dict(w=S(15.5, 34.6, 18.4).w, d=S(15.5, 34.6, 18.4).h, h=est(2.2, "slides open", 0.6)),
    dims=dict(opening_w=20.0, opening_d=18.1, opening_corner_r=1.0),
    look=dict(type="cover"),
    colour="#303032",
    finish="matt",
    maker_part="DNK6041",
    motion=dict(kind="slide", axis="y", travel_mm=est(12, "opens the socket", 4)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="2.8 below the panel",
        solids=[
            dict(box=[20.0, 18.0, 0.8], at=[0, 1.8, 0], r=0.9, colour="#141415"),
            dict(inset=[[0, 0.5], [0, 2.0], [0.3, 2.3]], w=18.4, d=12.8, r=0.8),
            dict(rz=[[0, 2.2], [6.0, 2.2], [5.4, 2.9], [0, 3.1]], at=[0, 4.6, 0], within=dict(box=[14, 4.0, 5], at=[0, 4.4, 0])),
        ],
    ),
    refs=[("M16", "plan with the half round grip"), ("CUSB", "open"), ("CSD", "closed")],
)
P.put("usb_cover", "media.usb", U, "media", "USB socket (type A) under its cover", z_base=H - 2.8, label="USB")
O = S(23.0, 73.4, 34.0)
P.part(
    "sd_door",
    "SD card door",
    "other",
    dict(w=S(23.0, 73.4, 33.4).w, d=S(23.0, 73.4, 33.4).h, h=est(2.0, "door", 0.6)),
    dims=dict(opening_w=O.w, opening_d=21.0, opening_corner_r=0.8),
    look=dict(type="door"),
    colour="#303032",
    finish="matt",
    maker_part="DNK5308 (door), DNK5309 (holder)",
    motion=dict(kind="hinge", axis="x", travel_deg=est(90, "flap", 20)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M16",
        tol=0.4,
        base="2.5 below the panel",
        solids=[
            dict(box=[34.0, 20.8, 0.7], at=[0, 2.2, 0], r=0.8, colour="#141415"),
            dict(inset=[[0, 0.5], [0, 1.7], [0.3, 2.0]], w=33.4, d=15.9, r=0.6),
            dict(box=[22.4, 3.2, 1.6], at=[5.6, 10.2, 0.6], r=0.4),
        ],
    ),
    refs=[("M16", "plan"), ("CSD", "finger notch at the front left")],
)
P.put("sd_door", "media.sd", O, "media", "SD memory card slot", z_base=H - 2.5, label="SD")
P.part(
    "led_media",
    "Media lamp",
    "led",
    dict(w=S(15.5, 48.8, 4.4).w, d=S(15.5, 48.8, 4.4).h, h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_w=4.5, opening_d=1.9, opening_corner_r=0.3),
    look=dict(type="led"),
    light=dict(colour="#ff2a2a", where="lens"),
    colour="#ff2a2a",
    maker_part="DNK5318",
    refs=[("M16", "plan"), ("CSD", "red for USB, amber for SD")],
)
P.part(
    "led_media_sd",
    "Media lamp SD",
    "led",
    dict(w=S(23.0, 86.4, 4.4).w, d=S(23.0, 86.4, 4.4).h, h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_w=4.5, opening_d=1.9, opening_corner_r=0.3),
    look=dict(type="led"),
    light=dict(colour="#ffae20", where="lens"),
    colour="#ffae20",
    maker_part="DNK5318",
    same_as="led_media",
    refs=[("M16", "plan"), ("CSD", "amber")],
)
P.put("led_media", "media.usb_lamp", S(15.5, 48.8, 4.4), "media", "USB lamp", z_base=H - 0.75)
P.put("led_media_sd", "media.sd_lamp", S(23.0, 86.4, 4.4), "media", "SD lamp", z_base=H - 0.75)
P.part(
    "led_standby",
    "STANDBY lamp",
    "led",
    dict(dia=photo(1.6, "TOP", "red dot under the word", 0.3), h=est(0.8, "flush lens", 0.3)),
    dims=dict(opening_dia=1.8),
    look=dict(type="led"),
    light=dict(colour="#ff2020", where="lens"),
    colour="#ff2020",
    refs=[("TOP", "red dot"), ("HERO", "place")],
)
P.put(
    "led_standby",
    "power.standby_lamp",
    (photo(297.0, "TOP", "dot under STANDBY", 0.4), photo(38.4, "TOP", "dot under STANDBY", 0.5)),
    "power",
    "STANDBY lamp",
    z_base=H - 0.75,
    label="STANDBY",
)

# ---- front ----------------------------------------------------------------------------------------------------------------------
fz = lambda f: (f.x, f.y)
P.part(
    "lens_front",
    "Lamp over the disc slot",
    "lens",
    dict(w=F["F114"].w, hgt=F["F114"].h, protrude=est(0.8, "proud of the recess wall", 0.4)),
    dims=dict(corner_r=1),
    look=dict(type="lens"),
    light=dict(colour="#7fb4ff", where="whole lens"),
    colour="#7fb4ff",
    finish="clear, lit blue white",
    maker_part="DNK5328",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.3,
        base="recess wall",
        solids=[dict(xy=[[q[0] - 159.98, -(q[1] - 64.71)] for q in F["F114"].pts], h=0.8)],
    ),
    refs=[("M19", "outline"), ("UPAIR", "lit"), ("HERO", "depth")],
)
P.put("lens_front", "front.disc_lamp", fz(F["F114"]), "front", "Disc slot lamp", face="front", face_y=395.2)
P.part(
    "disc_slot",
    "Disc slot with its lips",
    "other",
    dict(w=F["F185"].w, hgt=F["F185"].h, protrude=est(0.3, "felt lips", 0.2)),
    dims=dict(depth=est(120, "disc goes in", 20)),
    look=dict(type="slot"),
    colour="#050505",
    finish="black felt lips",
    refs=[("M19", "outline"), ("UFRONT", "slot")],
)
P.put("disc_slot", "front.disc_slot", fz(F["F185"]), "front", "Disc slot", face="front", face_y=384.9)
P.part(
    "front_floor",
    "Shelf under the disc slot",
    "plate",
    dict(w=drw(178.8, "M19", "F339"), d=drw(18.0, "M16", "recess wall to the nose", 1), h=drw(1.6, "M19", "z 39.1 to 40.7", 0.3)),
    look=dict(type="plate"),
    dims=dict(corner_r=1),
    colour="#1b1b1d",
    finish="satin, pale front edge",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.6,
        base="z 38.7",
        solids=[dict(xy=[[-87.9, -9], [87.9, -9], [87.9, 9], [8.3, 9], [7.15, 6.2], [-7.15, 6.2], [-8.3, 9], [-87.9, 9]], h=2.0)],
    ),
    refs=[("M19", "edge at z 40.7"), ("M16", "finger notch 16.5 mm wide"), ("ULIP", "pale edge")],
)
P.place("front_floor", "front_floor", CX, drw(393.7, "M16", "F343", 1), 38.7, parent="lower")
P.part(
    "eject_hole",
    "Hole for the disc force eject pin",
    "other",
    dict(dia=F["F113"].w, protrude=est(0.15, "dark hole", 0.1)),
    dims=dict(depth=est(40, "pin goes in", 15)),
    look=dict(type="hole"),
    colour="#020202",
    refs=[("M19", "F113")],
)
P.put("eject_hole", "front.force_eject", fz(F["F113"]), "front", "Disc force eject hole", face="front", face_y=390.7)


def eject_pin(refs, num, src):
    P.part(
        "eject_pin",
        "Disc force eject pin",
        "other",
        dict(w=est(21.0, src, 3), d=est(83.0, src, 5), h=est(4.0, "grip", 1)),
        look=dict(type="tool"),
        material="steel wire in a plastic grip",
        colour="#161617",
        finish="satin",
        maker_part=num,
        refs=refs,
        profile=dict(
            kind="shell",
            c="est",
            src="S1",
            tol=4,
            base="floor of its pocket",
            solids=[
                dict(box=[20, 13, 4.0], at=[0, -34, 0], r=5.5),
                dict(box=[9, 24, 4.0], at=[0, -20, 0], r=2),
                dict(cyl=[1.2, 50], at=[0, -9, 2.0], axis=[0, 1, 0], colour="#b5b6b8", metal=True),
            ],
        ),
        unknown=["its shape to better than 4 mm"],
    )
    P.place(
        "eject_pin",
        "eject_pin",
        est(245.6, src, 4),
        est(264.4, src, 5),
        est(3.2, "just below the surface of the chassis", 1.5),
        parent="lower",
        note="clipped into the long pocket on the underside, beside the bottom plate",
    )


eject_pin([("S1", "long pocket with clips in the view from below")], None, DEPTH_U)

# ---- rear ------------------------------------------------------------------------------------------------------------------------
YW = float(RW)
P.part(
    "screw_rear",
    "Rear screw",
    "screw",
    dict(dia=S(265.4, 56.5, 6.3, D=R).w, h=est(1.9, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel, nickel plated",
    colour="#77787a",
    finish="bare",
    maker_part="BPZ30P080FNI",
    refs=[("M19", "heads"), ("REAR", "finish")],
)
P.part(
    "screw_socket",
    "Black screw beside the sockets",
    "screw",
    dict(dia=S(213.1, 41.6, 6.3, D=R).w, h=est(1.9, "pan head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#242426",
    finish="black",
    maker_part="BBZ30P060FTB",
    refs=[("M19", "heads"), ("UREARC", "colour")],
)
for i, x in enumerate((265.4, 180.3, 55.3)):
    P.place(
        "screw_rear",
        f"screw_rear_{i + 1}",
        S(x, 56.5, 6.3, D=R).x,
        RW,
        S(x, 56.5, 6.3, D=R).y - 0.3,
        face="rear",
        rot=11 * i,
        parent="lower",
    )
for i, x in enumerate((241.1, 213.1)):
    P.place(
        "screw_socket",
        f"screw_socket_{i + 1}",
        S(x, 41.6, 6.3, D=R).x,
        RW,
        S(x, 41.6, 6.3, D=R).y - 0.3,
        face="rear",
        rot=30 * i,
        parent="lower",
    )


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(dia=S(248.1, 48.6, 12.0, D=R).w, protrude=est(8.5, "seen on the used units", 1)),
        look=dict(type="socket", style=id),
        material="nickel plated shell",
        colour="#b9babc",
        finish="nickel, coloured core",
        maker_part="DKB1102" if id != "rca_orange" else None,
        profile=dict(
            kind="shell",
            c="drw",
            src="M19",
            tol=0.4,
            base="wall",
            solids=[
                dict(cyl=[12.0, 1.0], colour="#151516"),
                dict(rz=[[3.7, 0], [4.15, 0], [4.15, 8.3], [3.9, 8.5], [3.7, 8.5], [3.7, 0]], colour="#b9babc", metal=True),
                dict(rz=[[1.7, 0], [3.7, 0], [3.7, 7.6], [1.7, 7.6], [1.7, 0]], colour=colour),
                dict(cyl=[3.2, 4.0], colour="#0a0a0a"),
            ],
        ),
        refs=[("M19", "circles"), ("UREARC", "colours"), ("REAR", "colours")],
    )


rca("rca_red", "Phono socket, right", "#c41522")
rca("rca_white", "Phono socket, left", "#e6e6e2")
rca("rca_orange", "Digital output socket", "#e0741e")
P.put(
    "rca_red",
    "rear.audio_r",
    ar(S(248.1, 48.6, 12.0, D=R)),
    "rear",
    "Audio out, right",
    face="rear",
    face_y=YW,
    label="R",
    group_label="AUDIO OUT",
)
P.put(
    "rca_white",
    "rear.audio_l",
    ar(S(234.1, 48.6, 12.0, D=R)),
    "rear",
    "Audio out, left",
    face="rear",
    face_y=YW,
    label="L",
    group_label="AUDIO OUT",
)
P.put(
    "rca_orange",
    "rear.digital",
    ar(S(206.1, 48.6, 12.0, D=R)),
    "rear",
    "Digital out, coaxial",
    face="rear",
    face_y=YW,
    label="DIGITAL OUT",
)
P.part(
    "jack_control",
    "CONTROL jack 3.5 mm",
    "socket",
    dict(dia=S(220.1, 48.6, 10.0, D=R).w, protrude=est(1.2, "collar", 0.5)),
    look=dict(type="socket", style="jack_35"),
    colour="#141415",
    finish="black",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.3,
        base="wall",
        solids=[
            dict(rz=[[1.8, 0], [5.0, 0], [5.0, 0.4], [3.6, 0.5], [3.2, 1.2], [1.8, 1.2], [1.8, 0]]),
            dict(cyl=[3.6, 0.3], colour="#030303"),
        ],
    ),
    refs=[("M19", "circles"), ("UREARC", "finish")],
)
P.put(
    "jack_control",
    "rear.control",
    ar(S(220.1, 48.6, 10.0, D=R)),
    "rear",
    "Control in/out",
    face="rear",
    face_y=YW,
    label="CONTROL",
)
G = S(113.0, 50.3, 21.5, D=R)
P.part(
    "rj45",
    "LINK socket RJ45",
    "socket",
    dict(w=G.w, hgt=G.h, protrude=est(1.0, "frame", 0.5)),
    look=dict(type="socket", style="rj45"),
    colour="#101011",
    finish="black frame, metal shell",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.4,
        base="wall",
        solids=[
            dict(box=[21.4, float(G.h) - 0.1, 1.0], r=0.6),
            dict(box=[17.0, 14.0, 1.3], r=0.3, colour="#b5b6b8", metal=True),
            dict(
                xy=[[-6.0, -4.4], [6.0, -4.4], [6.0, 3.2], [3.2, 3.2], [3.2, 5.4], [-3.2, 5.4], [-3.2, 3.2], [-6.0, 3.2]],
                h=1.35,
                colour="#050505",
            ),
        ],
    ),
    refs=[("M19", "frame"), ("CLINK", "close up")],
)
P.put("rj45", "rear.link", ar(G), "rear", "LINK (LAN)", face="rear", face_y=YW, label="LINK")
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=S(34.2, 51.7, 8.5, D=R, need=False).w, hgt=S(34.2, 51.7, 8.5, D=R).h, protrude=est(0.6, "shell in its frame", 0.5)),
    dims=dict(frame_w=15.4, frame_h=15.0),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="nickel plated shell",
    colour="#b9babc",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="floor of its frame",
        solids=[
            dict(
                xy=[[-4.2, 5.4], [-4.2, -3.6], [-2.6, -5.4], [2.6, -5.4], [4.2, -3.6], [4.2, 5.4]],
                h=1.6,
                colour="#b9babc",
                metal=True,
            ),
            dict(box=[7.0, 9.4, 1.62], at=[0, 0.3, 0], colour="#0a0a0b"),
            dict(box=[5.6, 3.2, 1.66], at=[0, 0, 0], colour="#d8d8d6"),
        ],
    ),
    refs=[("M19", "frame"), ("UREARR", "frame"), ("REAR", "shape")],
)
P.put("usb_b", "rear.usb", ar(S(34.2, 51.7, 8.5, D=R)), "rear", "USB to a computer", face="rear", face_y=23.6, label="CONTROL")
A = S(216.3, 17.8, 48.7, D=R)
P.part(
    "ac_inlet",
    "AC inlet (IEC C14)",
    "socket",
    dict(w=A.w, hgt=A.h, protrude=est(3.0, "collar", 1)),
    look=dict(type="socket", style="iec_c14"),
    colour="#121213",
    finish="black, satin",
    maker_part="DKP3934 / DKP3935",
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.5,
        base="wall",
        solids=[
            dict(xy=[[q[0] - 216.32, -(q[1] - 17.83)] for q in A.pts], h=1.6),
            dict(
                xy=[
                    [q[0], -q[1]] for q in ((-15.2, -11.2), (15.2, -11.2), (15.2, 6.5), (10.5, 11.2), (-10.5, 11.2), (-15.2, 6.5))
                ],
                h=3.4,
            ),
            dict(
                xy=[[q[0], -q[1]] for q in ((-12, -8), (12, -8), (12, 4), (7.5, 8), (-7.5, 8), (-12, 4))], h=3.5, colour="#030303"
            ),
            *[
                dict(box=[2.0, 5.0, 3.7], at=[x, y, 0], colour="#a8a9ab", metal=True)
                for x, y in ((-7, -1.2), (7, -1.2), (0, 3.2))
            ],
        ],
    ),
    refs=[("M19", "outline"), ("UREARC", "collar and pins")],
)
P.put("ac_inlet", "rear.ac_in", (A.x, A.y - 0.3), "rear", "AC IN", face="rear", face_y=YA, label="AC IN")
P.part(
    "screw_ac",
    "Screw of the AC inlet",
    "screw",
    dict(dia=photo(5.6, "REAR", "head", 0.4), h=est(1.6, "flat head", 0.4)),
    look=dict(type="screw", style="cross"),
    material="steel",
    colour="#4a4a4c",
    maker_part="IBZ30P100FTB",
    refs=[("REAR", "heads"), ("UREARC", "heads")],
)
for i, x in enumerate((236.3, 196.4)):
    P.place(
        "screw_ac",
        f"screw_ac_{i + 1}",
        AW(x, "middle of the head", 0.3),
        YA - 1.6,
        AW(17.4, "middle of the head", 0.3),
        face="rear",
        parent="rear.ac_in",
    )
V = S(103.4, 14.1, 7.1, D=R)
P.part(
    "lock_slot",
    "Security slot",
    "other",
    dict(w=V.w, hgt=V.h, protrude=est(0.15, "dark hole", 0.1)),
    look=dict(type="slot"),
    standard="kensington-slot",
    colour="#030303",
    refs=[("M19", "slot"), ("UREARR", "slot")],
)
P.put("lock_slot", "rear.lock", ar(V), "rear", "Kensington security slot", face="rear", face_y=YB + 6)
E = S(297.2, 51.7, 15.5, D=R)
P.part(
    "power_key",
    "Power key",
    "switch",
    dict(w=E.w, hgt=E.h, protrude=est(2.0, "stands proud of its frame when out", 1)),
    look=dict(type="switch", style="push_latch"),
    colour="#1b1b1d",
    finish="satin",
    maker_part="DAC2484",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching mains switch", 1)),
    profile=dict(
        kind="shell",
        c="drw",
        src="M19",
        tol=0.4,
        base="floor of the notch",
        solids=[
            dict(box=[21.8, 21.5, 0.8], at=[0, 1.6, 0], r=0.4, colour="#0c0c0d"),
            dict(inset=[[0, 0], [0, 6.4], [0.6, 7.0]], w=15.5, d=11.9, r=0.6),
        ],
    ),
    refs=[("M19", "plan of the key and frame"), ("REAR", "finish"), ("UREARL", "key pressed in")],
)
P.put("power_key", "rear.power", ar(E), "rear", "POWER on / off", face="rear", face_y=26.9, label="POWER")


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


SEEN, PANEL = {}, []
for t in T.data["text"]:
    n, x, y, w, s = t["text"].strip(), t["x"], t["y"], t["w"], t["size_mm"]
    SEEN.setdefault(n, []).append((x, y, w, s))
    if n in ("6", "10", "16") and 205 < y < 220:
        continue  # printed as one line below
    if y > 385 or n in ("PLAY / PAUSE", "CUE") and y > 325 and n == "CUE" or n == "/":
        continue
    row = [(n.replace("•", "").replace("•", "").replace("  ", " "), x, y, w, s)]
    onkey = {
        "rekordbox": 1,
        "LINK": 1,
        "USB": x > 50,
        "SD": x > 50,
        "DISC": 1,
        "BROWSE": 1,
        "TAG LIST": 1,
        "INFO": 1,
        "MENU": 1,
    }.get(n)
    if 45.7 < x < 274.3 and y < 108.0:
        if onkey:
            words(row, "#e9e9e4", on="screen_keys")
        else:
            words(row, on="screen")
    elif n in ("VINYL", "CDJ") and y > 150:
        words(row, "#101420", level=0.05)
    elif n in ("JOG", "MODE") and x > 290:
        words(row, on="jog_mode.key", level=0.1)
    elif n in ("SYNC", "MASTER") and 195 < y < 203:
        words(row, "#141414", level=1.95)
    elif n == "REV" and x < 50:
        words(row, "#1a0c0e", level=0.06)
    elif n == "TEMPO" and y > 370:
        words([(n, x, y + 1.4, w, s)], src="TOP", level=-2.78)
    elif n in ("IN ADJUST", "OUT ADJUST") or n == "LOOP" and y > 150:
        words(row, "#1b1b1d")
    else:
        words(row, GREY if n in ("LIGHT", "HEAVY") else WHITE)
P.text(
    "±6/±10/±16/",
    [
        284.0,
        round([q for q in T.data["text"] if q["text"].strip() == "WIDE"][0]["y"] - 1.05, 2),
        301.2,
        round([q for q in T.data["text"] if q["text"].strip() == "WIDE"][0]["y"] + 1.05, 2),
    ],
    "M16",
    color=WHITE,
)
words([("CUE", 22.84, 329.64, 8.85, 4.23)], "#1c1c1c", level=3.45)
P.text("/", [257.0, 15.98, 258.2, 17.9], "M16", on="screen", color=WHITE)
box = lambda f, src="M16", **k: P.print("printed_fill", f.rect if hasattr(f, "rect") else f, src, **k)
for f in (S(59.0, 158.6, 17.0), S(84.5, 158.6, 20.0), S(216.5, 154.3, 9.7)):
    box(f, color="#b9babb", corner_r=0.6, note="pale field behind the word")
P.prints["top"] = [q for q in P.prints["top"] if q["kind"] == "printed_fill"] + [
    q for q in P.prints["top"] if q["kind"] != "printed_fill"
]
P.print("printed_frame", S(216.5, 136.6, 20.0).rect, "M16", line_mm=0.3, corner_r=0.8, color=WHITE, note="frame round CUE/LOOP")
P.print("printed_frame", S(306.3, 215.1, 8.4).rect, "M16", line_mm=0.25, corner_r=0.3, color=WHITE, note="frame round WIDE")
rule = lambda x, y, w, h, **k: P.print(
    "printed_line",
    [round(x - w / 2, 2), round(y - h / 2, 2), round(x + w / 2, 2), round(y + h / 2, 2)],
    "M16",
    color=k.pop("color", GREY),
    **k,
)
for x, y, w, h in (
    (71.7, 146.7, 5.0, 0.7),
    (100.0, 146.7, 10.4, 0.7),
    (216.5, 146.7, 7.0, 0.7),
    (235.0, 146.7, 7.0, 0.7),
    (257.4, 146.7, 3.8, 0.7),
    (23.0, 123.7, 0.7, 8.0),
    (23.0, 148.7, 0.7, 8.0),
    (23.0, 171.5, 0.7, 3.5),
    (27.1, 174.8, 3.0, 0.8),
    (34.0, 26.6, 0.7, 3.7),
    (34.0, 37.6, 3.0, 0.8),
    (305.0, 25.7, 4.4, 0.5),
    (305.0, 29.4, 4.4, 0.5),
    (283.0, 270.7, 2.5, 0.4),
    (80.0, 348.2, 2.5, 0.4),
    (283.0, 370.7, 2.5, 0.4),
    (283.0, 370.7, 0.4, 2.5),
    (240.0, 348.2, 2.5, 0.4),
    (240.0, 348.2, 0.4, 2.5),
):
    rule(x, y, w, h)
for y in (32.2, 46.2, 60.2, 74.3):
    rule(68.0, y, 0.7, 4.2, on="screen")
for x, y in ((168.2, 16.2), (206.3, 16.2), (69.0, 105.0)):
    rule(x, y, 3.0, 0.8, on="screen", color=WHITE)
for i in ("F848",):
    P.print(
        "printed_icon",
        S(34.0, 30.8, 5.0).rect,
        "M16",
        icon="laptop",
        line_mm=0.35,
        color=GREY,
        outline=[[31.7, 29.5], [36.3, 29.5], [36.3, 32.1], [31.7, 32.1], [31.7, 29.5]],
    )
    P.print(
        "printed_path",
        [30.8, 32.5, 37.3, 33.5],
        "M16",
        points=[[31.4, 32.5], [30.8, 33.5], [37.3, 33.5], [36.6, 32.5]],
        line_mm=0.3,
        color=GREY,
        note="base of the laptop sign",
    )
P.print(
    "printed_icon",
    S(11.4, 90.7, 4.7).rect,
    "M16",
    icon="SD card with a triangle",
    line_mm=0.3,
    color=GREY,
    outline=[[9.1, 87.9], [12.3, 87.9], [13.7, 89.3], [13.7, 93.5], [9.1, 93.5], [9.1, 87.9]],
)
P.print(
    "printed_icon",
    [10.4, 89.8, 12.4, 91.5],
    "M16",
    icon="triangle",
    color=GREY,
    outline=[[10.4, 91.5], [11.4, 89.8], [12.4, 91.5]],
)
P.text("5V", [7.0, 24.2, 11.2, 26.8], "M16", color=GREY)
P.print(
    "printed_lines",
    [12.2, 24.6, 16.2, 26.1],
    "M16",
    points=[[12.2, 24.8, 16.2, 24.8], [12.2, 25.9, 16.2, 25.9]],
    line_mm=0.3,
    color=GREY,
    note="direct current sign",
)
P.text("2.1A", [17.0, 24.2, 24.4, 26.8], "M16", color=GREY)
P.print(
    "printed_path",
    [293.3, 24.7, 297.5, 28.4],
    "M16",
    points=[[293.3, 28.2], [296.2, 28.2], [296.2, 24.9], [297.2, 24.9]],
    line_mm=0.5,
    color=GREY,
    note="sign: the power key is on the rear",
)
P.print("printed_fill", [303.4, 24.7, 306.6, 25.9], "M16", color=GREY, note="key out sign")
P.print("printed_fill", [303.4, 28.9, 306.6, 29.6], "M16", color=GREY, note="key in sign")
P.print(
    "printed_icon",
    S(240.4, 16.1, 4.3).rect,
    "M16",
    on="screen",
    icon="arrow that turns back",
    line_mm=0.4,
    color=WHITE,
    outline=[[242.4, 17.1], [239.0, 17.1], [240.2, 15.9]],
    note="BACK sign",
)
# eject sign, search arrows, play sign, call arrows
tri = lambda P0, lev, col, note, **k: P.print(
    "printed_icon",
    [min(a for a, _ in P0), min(b for _, b in P0), max(a for a, _ in P0), max(b for _, b in P0)],
    "M16",
    icon="triangle",
    outline=P0,
    color=col,
    level=lev,
    note=note,
    **k,
)
tri([[295.2, 59.15], [297.0, 57.05], [298.8, 59.15]], 1.0, "#d9e86a", "eject sign")
P.print("printed_fill", [295.35, 59.6, 298.65, 60.55], "M16", color="#d9e86a", level=1.0, note="eject sign")
for y, n in ((259.2, 0), (289.2, 1)):
    for cx, s in ((13.0, -1), (33.0, 1)):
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
tri([[17.9, 374.1], [21.8, 375.7], [17.9, 377.3]], 3.45, "#1c1c1c", "play sign")
P.print(
    "printed_lines",
    [22.2, 374.2, 23.8, 377.2],
    "M16",
    points=[[22.3, 377.2, 23.7, 374.2]],
    line_mm=0.35,
    color="#1c1c1c",
    level=3.45,
)
P.print("printed_fill", [24.65, 374.1, 25.95, 377.3], "M16", color="#1c1c1c", level=3.45)
P.print("printed_fill", [26.6, 374.1, 27.8, 377.3], "M16", color="#1c1c1c", level=3.45)
tri([[208.6, 145.4], [206.0, 146.7], [208.6, 148.0]], 1.75, WHITE, "call back arrow")
tri([[224.2, 145.4], [226.8, 146.7], [224.2, 148.0]], 1.75, WHITE, "call forward arrow")
for y, t, c in ((111.2, "A", "#8fe04a"), (136.2, "B", "#ffb52e"), (161.2, "C", "#ff4f62")):
    P.text(t, [21.2, y - 1.5, 24.8, y + 1.5], "M16", color=c, level=1.95)
# valley marks, knob scales, jog arrows
for f in [f for f in T.F.values() if 100 < f["x"] < 219 and 120 < f["y"] < 125 and f["w"] < 3]:
    if f["w"] > 2:
        b = [f["x0"], f["y0"], f["x1"], f["y1"]]
        P.print(
            "printed_icon",
            b,
            "M16",
            on="needle",
            icon="triangle",
            outline=[[b[0], b[3]], [f["x"], b[1]], [b[2], b[3]]],
            color="#d8d8d6",
        )
    else:
        P.print(
            "printed_line",
            [f["x0"], f["y0"], f["x1"], f["y1"]],
            "M16",
            on="needle",
            color="#d8d8d6" if f["w"] < 0.5 else "#77787a",
        )
for y in (KY, 139.2):
    L = [
        [p0["x0"], p0["y0"], p0["x1"], p0["y1"], p0["x"], p0["y"]]
        for p0 in T.F.values()
        if 287 < p0["x"] < 306
        and abs(p0["y"] - y) < 8
        and 7 < math.hypot(p0["x"] - KX, p0["y"] - y) < 10
        and p0["w"] < 3.2
        and p0["h"] < 3.2
    ]
    P.print(
        "printed_ticks",
        [288.0, y - 9.2, 306.0, y + 7.6],
        "M16",
        centre=[KX, y],
        r0=6.9,
        r1=9.3,
        marks=[[round(math.degrees(math.atan2(q[4] - KX, y - q[5])) % 360, 1), 0.35] for q in L],
        color=GREY,
    )
for y in (122.7, 150.2):
    P.print(
        "printed_path",
        [286.9, y - 2, 292.9, y + 2],
        "M16",
        points=(
            [[286.9, y - 1.9], [289.9, y - 1.9], [289.9, y + 1.9], [292.9, y + 1.9]]
            if y < 130
            else [[286.9, y + 1.9], [289.9, y + 1.9], [289.9, y - 1.9], [292.9, y - 1.9]]
        ),
        line_mm=0.4,
        color=GREY,
        note="sharp step: quick",
    )
    P.print(
        "printed_path",
        [299.7, y - 2, 307.7, y + 2],
        "M16",
        points=(
            [[299.7, y - 1.9], [301.8, y - 1.9], [305.6, y + 1.9], [307.7, y + 1.9]]
            if y < 130
            else [[299.7, y + 1.9], [301.8, y + 1.9], [305.6, y - 1.9], [307.7, y - 1.9]]
        ),
        line_mm=0.4,
        color=GREY,
        note="slope: slow",
    )
P.print(
    "printed_dots",
    [240.0, 163.7, 262.0, 182.6],
    "M16",
    points=[
        [round(251.0 + 10.4 * math.sin(math.radians(a)), 2), round(174.7 - 10.4 * math.cos(math.radians(a)), 2)]
        for a in (-120, -96, -72, -48, -24, 24, 48, 72, 96, 120)
    ],
    dot_mm=0.6,
    color=GREY,
)
P.print("printed_dots", [250.3, 163.6, 251.7, 165.0], "M16", points=[[251.0, 164.3]], dot_mm=1.3, color=WHITE)
P.print(
    "printed_lines",
    [244.5, 180.4, 257.5, 183.5],
    "M16",
    points=[[246.9, 180.5, 244.7, 183.4], [255.1, 180.5, 257.3, 183.4]],
    line_mm=0.4,
    color=WHITE,
    note="end marks of the knob",
)
for s, a in ((-1, "REV"), (1, "FWD")):
    P.print(
        "printed_path",
        [72.8, 334.5, 91.0, 353.0] if s < 0 else [229.0, 334.5, 247.2, 353.0],
        "M16",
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
        [85.0, 348.0, 95.1, 354.6] if s < 0 else [224.9, 348.0, 235.0, 354.6],
        "M16",
        icon="arrow head",
        color=WHITE,
        outline=[
            [round(JX + s * r * math.sin(g), 2), round(JY + r * math.cos(g), 2)]
            for r, g in ((112.7, g0), (113.8, g1), (114.9, g0))
        ],
    )
# tempo scale on its sheet and beside it
P.print(
    "printed_lines",
    [289.0, 270.5, 305.0, 370.9],
    "M16",
    points=[[289.0, round(270.7 + 2 * i, 2), 305.0, round(270.7 + 2 * i, 2)] for i in range(51) if i % 5],
    line_mm=0.2,
    color="#d6d6d4",
    level=-2.78,
    note="every 2 mm",
)
P.print(
    "printed_lines",
    [288.0, 270.5, 306.0, 370.9],
    "M16",
    points=[[288.0, round(270.7 + 10 * i, 2), 306.0, round(270.7 + 10 * i, 2)] for i in range(11)],
    line_mm=0.4,
    color="#e6e6e4",
    level=-2.78,
    note="every 10 mm",
)
P.print(
    "printed_dots",
    [282.6, 272.7, 283.4, 368.7],
    "TOP",
    points=[[283.0, round(270.7 + 2 * i, 2)] for i in range(1, 50) if i not in (24, 25, 26)],
    dot_mm=0.6,
    color=GREY,
)
P.text("0", [281.8, 319.3, 284.3, 322.1], "M16", color=WHITE)
# jog display segments, as the maker's picture shows them
LV = round(16.9 + 1.05, 2)
P.print(
    "printed_arc",
    [JX - 20, JY - 20, JX + 20, JY + 20],
    "TOP",
    centre=[JX, JY],
    r_outer=20.0,
    arcs=[dict(a0=44, a1=390, w0=7.6, w1=7.6)],
    color="#dcdcdc",
    level=LV,
    note="playing position: 135 small segments, lit white",
)
P.print(
    "printed_arc",
    [JX - 8, JY - 8, JX + 8, JY + 8],
    "TOP",
    centre=[JX, JY],
    r_outer=8.0,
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
    [JX - 5, JY - 5, JX + 5, JY + 5],
    "TOP",
    points=[[JX, JY]],
    dot_mm=9.6,
    color="#7fb7e8",
    level=LV,
    note="vinyl mode mark, lit pale blue",
)
P.text("Vinyl", [JX - 3.4, JY - 1.1, JX + 3.4, JY + 1.1], "TOP", color="#0d1a26", level=LV + 0.02)
P.print(
    "printed_icon",
    [JX + 5.2, JY - 9.4, JX + 7.8, JY - 6.6],
    "TOP",
    icon="red cue mark",
    outline=[[JX + 5.2, JY - 7.3], [JX + 6.5, JY - 9.4], [JX + 7.8, JY - 8.6], [JX + 6.6, JY - 6.6]],
    color="#ff3a20",
    level=LV,
)
# maker and partner logos: blank zones
P.brand([124.6, 371.2, 195.5, 381.6], "M16", "maker logo on the centre panel")
P.brand([239.4, 81.0, 267.0, 86.0], "TOP", "music software logo", on="screen")
P.brand([239.0, 89.8, 266.8, 98.2], "TOP", "DVD and compact disc logos", on="screen")
P.text("MP3/AAC/WAV/AIFF", [232.2, 101.6, 272.2, 105.0], "TOP", on="screen", color=WHITE)
for x, y in ((59.8, 105.4), (308.1, 186.6)):
    P.brand(
        [round(x - 1.9, 2), y - 2, round(x + 1.9, 2), y + 2],
        "M16",
        "small sign of the music software",
        **({"on": "screen"} if y < 110 else {}),
    )
words(
    [("MULTI PLAYER", 250.2, 390.9, 26.3, 3.53), ("CDJ-2000", 280.7, 391.7, 29.8, 6.5), ("nexus", 305.4, 392.2, 17.2, 6.4)],
    "#d6d6d6",
    on="lip",
)


# ---- print on the rear and the ends ---------------------------------------------------------------------------------------------
def rw(t, x0, z0, x1, z1, c=WHITE, **k):
    P.text(t, [x0, z0, x1, z1], "REAR", "rear", color=c, **k)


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
rfill(197.4, 57.0, 257.4, 60.2, corner_r=0.8, note="white header over the sockets")
rw("AUDIO OUT", 234.9, 57.7, 247.9, 59.5, "#1a1a1b")
rw("CONTROL", 214.6, 57.7, 226.0, 59.5, "#1a1a1b")
rw("DIGITAL OUT", 198.2, 57.7, 212.8, 59.5, "#1a1a1b")
rline([[257.2, 57.2], [257.2, 42.6], [256.0, 41.6], [253.8, 41.6]], 0.5, "frame round the sockets")
rline([[197.6, 57.2], [197.6, 42.6], [198.8, 41.6], [200.8, 41.6]], 0.5, "frame round the sockets")
rline([[226.6, 57.2], [226.6, 41.6]], 0.4, "divider")
rline([[214.1, 57.2], [214.1, 43.6]], 0.4, "divider")
rline([[227.0, 41.6], [236.8, 41.6]], 0.5, "frame")
rline([[217.6, 41.6], [226.2, 41.6]], 0.5, "frame")
rw("R", 254.0, 54.3, 255.6, 56.4)
rw("L", 227.0, 54.3, 228.4, 56.4)
P.print(
    "printed_frame",
    [100.6, 33.9, 125.4, 60.2],
    "REAR",
    face="rear",
    line_mm=0.5,
    corner_r=1.2,
    color=WHITE,
    note="frame round LINK",
)
rfill(100.8, 34.0, 125.2, 37.2, corner_r=0.6, note="white foot of the frame")
rw("LINK", 110.3, 34.7, 115.8, 36.5, "#1a1a1b")
P.print(
    "printed_frame", [141.3, 46.3, 173.7, 60.3], "REAR", face="rear", line_mm=0.4, corner_r=0.1, color=WHITE, note="rating label"
)
P.brand([146, 54.4, 169.4, 58.6], "REAR", "maker logo on the rating label", face="rear")
rw("MULTI PLAYER", 149.0, 50.6, 166.2, 52.4)
rw("MODEL CDJ-2000NXS", 143.6, 48.0, 171.6, 49.9)
for x, s in ((273.0, -1), (47.8, 1)):
    P.print(
        "printed_icon",
        [round(min(x, x - s * -3.4), 2), 55.2, round(max(x, x + s * 3.4), 2), 57.2],
        "REAR",
        face="rear",
        icon="triangle pointing at the screw",
        outline=[[x, 55.2], [x, 57.2], [round(x + s * 3.4, 2), 56.2]],
        color=WHITE,
    )
P.text("DESIGNED BY PIONEER IN JAPAN", [62.0, 47.4, 95.5, 48.8], "UREARR", "rear", color=WHITE)
P.text("POWER", [291.6, 66.9, 302.6, 69.3], "M19", "rear", color="#3a3a3c", note="raised letters in the colour of the shell")
P.text("CONTROL", [27.3, 62.6, 41.7, 65.0], "M19", "rear", color="#3a3a3c", note="raised letters in the colour of the shell")
P.text("AC IN", [172.6, 16.0, 184.6, 19.0], "REAR", "rear", color="#3a3a3c", note="raised letters")
P.print(
    "printed_frame",
    S(297.1, 66.3, 20.4, D=R).rect,
    "M19",
    face="rear",
    line_mm=0.3,
    corner_r=1.0,
    color="#343436",
    note="sunk plate round POWER",
)
P.print(
    "printed_frame",
    S(34.3, 66.6, 15.9, D=R).rect,
    "M19",
    face="rear",
    line_mm=0.3,
    corner_r=1.0,
    color="#343436",
    note="sunk plate round CONTROL",
)
P.print(
    "printed_frame",
    S(98.8, 14.1, 25.0, D=R).rect,
    "M19",
    face="rear",
    line_mm=0.4,
    corner_r=2.2,
    color="#343436",
    note="raised frame round the lock slot",
)
P.print(
    "printed_icon",
    [90.6, 11.5, 94.2, 17.0],
    "REAR",
    face="rear",
    icon="padlock with a K, raised",
    color="#3a3a3c",
    outline=[[90.6, 11.5], [94.2, 11.5], [94.2, 15.0], [90.6, 15.0]],
)
P.brand([87.0, 77.0, 233.0, 97.5], "REAR", "maker logo across the rear wall of the display housing", face="rear")
for s in ("left", "right"):
    P.brand(
        [123, 43, 301, 75],
        "HERO",
        "large maker logo along the end wall in pale grey; "
        + (
            "read in the solved picture, +- 2 mm"
            if s == "right"
            else "only seen at an angle on used units, taken as the same zone, +- 12 mm"
        ),
        face=s,
    )

# ---- proof and words -------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="the maker picture after its perspective was taken out with the solved camera (own script ortho.py, each face at its own height); tops of high pieces still stand a little outward",
    )
for src in ("HERO", "TOP"):
    if os.path.exists(f"{P.raw}/work/cam-{src.lower()}.json"):
        P.camera_file(src, f"work/cam-{src.lower()}.json")
P.gaps = [
    "Underside: no photo of this model found (maker, magazines, two marktplaats and two Hard Off listings, shops). The bottom plate, its vents, screws and the pin pocket are laid out as on the CDJ-2000 (photo of its underside); the isometric view of this model shows the same layout within about 6 mm. Marked as estimates.",
    "Ends (left and right): only seen at an angle on used units; both carry a large pale grey maker logo; its zone is read in the solved picture on the right end, on the left end it is taken over (+- 12 mm).",
    "Inside: no photo looked for beyond the exploded view.",
    "The rear drawing shows a fourth screw at x 140.3; in the maker picture and on both used units the rating label is there and no screw is seen, so it is left out.",
    "Depth of the four feet: 57 and 366 +- 4 mm (rear picture 56, isometric view 61 and 365, same foot on the CDJ-2000 56 and 367).",
    "Depth of the lower rear block 22 +- 3 and of the mains recess 37 +- 4 mm: isometric view and photos of the same chassis shape; the scale of the rear picture gives less.",
    "Depth of the centre rear wall: 15.3 +- 2 mm, from the scale of its screws in the rear picture (isometric view: 13).",
    "Dimples of the jog ring: depth 1.5 +- 0.5 mm is an estimate.",
    "Side outline of the direction lever and dish of the tempo cap: seen only at an angle.",
    "Prints of the rear wall lie on one flat sheet at y 0 in the Blender check, in the unit they lie on the centre wall 15 mm deeper.",
    "The front drawing shows the rows of display keys 1.5 degrees steeper than the 15 degrees used here; plan ellipses, isometric view and both solved pictures agree on 15.",
]
P.brief = dict(
    summary="Black table-top media player 320 x 406 mm: large jog dial, colour display that leans 15 degrees on a raised slab at the rear, key columns left and right, four thick round rubber feet.",
    start_from="Nothing in the library: first full-size CDJ. The CDJ-2000 shares body, jog and most keys.",
    new_shapes=[
        "display slab with overhanging rear wall",
        "jog ring with 24 dimples",
        "needle search strip in its valley",
        "chassis hull with round foot wells",
    ],
)
P.play = [
    "PLAY/PAUSE: starts and stops.",
    "CUE: sets and returns to the cue point.",
    "Jog dial: scratches in VINYL mode, bends pitch in CDJ mode.",
    "Rotary selector: scrolls the list, push to load.",
    "TEMPO slider: speed, 0 in the middle, faster toward the player.",
]
# what the pieces above leave open: the usual stuff for that kind, marked as an estimate, and how its shape is made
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
