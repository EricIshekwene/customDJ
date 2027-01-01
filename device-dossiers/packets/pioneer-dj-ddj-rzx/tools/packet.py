"""Pioneer DJ DDJ-RZX packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
The maker's line drawing of the whole unit is loose (deck keys 1 to 2 mm off), so places are measured on the maker's straight photo (work/flat.png,
work/snap.json), sizes come from the identical DDJ-RZ pieces, heights from the front and rear line drawings."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from quick import borrow, paint, see, rings, Photo

ID = "pioneer-dj-ddj-rzx"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
f2 = lambda v: round(float(v), 2)

# ==== 1. SOURCES
M = "manual/37508-DDJRZXQuickStartGuide.pdf"
for k, pg, t, tol in (
    ("G7", 7, "line drawing of the whole unit, the display area and the browser keys", 0.6),
    ("G8", 8, "line drawing of a deck", 0.4),
    ("G9", 9, "line drawing of the mixer", 0.4),
    ("G10", 10, "line drawings of the rear, the front and the effect keys", 0.3),
):
    P.source(k, M, page=pg, title=f"DDJ-RZX quick start guide p.{pg}: {t}", tag="drw", tol=tol)
P.source("G16", M, page=16, title="DDJ-RZX quick start guide p.16: specifications")
P.source("SM", "service/DDJ-RZX.pdf", title="DDJ-RZX service parts list with exploded views", kind="manual")
P.source(
    "TOP", "photo/pcdn_DDJ-RZX_top_low_0516.jpg", title="Maker picture, straight from above, 3.69 px per mm", tag="photo", tol=0.3
)
P.source("REAR", "photo/pioneerdj_ddj-rzx_3.png", title="Maker picture, straight from the rear, 3500 px", tag="photo", tol=0.4)
P.source(
    "ANGLE",
    "photo/pioneerdj_ddj-rzx_4.png",
    title="Maker picture, from the front left above, right end seen, 3500 px",
    tag="photo",
    tol=0.5,
)
P.source("FRONTUP", "photo/pioneerdj_ddj-rzx_2.png", title="Maker picture, from the front and above", tag="photo", tol=0.6)
B = "photo/bonedo_"
E = "-2048x1229.jpg"
for k, f, t in (
    ("R_REAR", "05_Pioneer_DDJ-RZX_hinten" + E, "rear wall under the display housing"),
    ("R_ALL", "04_Pioneer_DDJ-RZX_Totale" + E, "whole unit"),
    ("R_ANGLE", "Teaser_Preview_Pioneer_DDJ-RZX.jpg", "whole unit at an angle, lit"),
    ("R_CFX", "06_Pioneer_DDJ-RZX_CFX" + E, "colour effect keys and knobs"),
    ("R_OSC", "07_Pioneer_DDJ-RZX_OSC" + E, "sampler keys and knobs"),
    ("R_MFX", "08_Pioneer_DDJ-RZX_MFX" + E, "microphone effect keys"),
    ("R_JOG", "Jogwheel_RZX" + E, "jog wheel"),
    ("R_TOP", "Draufsicht_Pioneer_DDJ-RZX" + E, "from above"),
    ("R_SIZE", "Size_Pioneer_DDJ-RZX" + E, "size beside another unit"),
    ("R_SCREEN", "Singledeck_Pioneer_DDJ-RZX" + E, "deck display"),
):
    P.source(k, B + f, title="Real unit, test photo: " + t, tag="photo", tol=0.6)
borrow(
    P,
    "pioneer-dj-ddj-rz",
    "DDJ-RZ",
    "knob_fx knob_trim knob_eq knob_color color_light knob_small knob_browse browse_ring key_on key_panel key_back key_shift key_flip key_autoloop key_loop key_param key_mode key_usb key_assign key_cue_mix key_colorfx key_osc pad key_transport key_sync key_quantize key_deck key_slot key_grid key_beat key_sampler tempo_cap fader_cap switch_3 switch_assign usb_led mic_led takeover_led screw_rear xlr_out rca jack_635 gnd_post combo usb_b power_switch iec kensington jack_phones jack_35".split(),
    "RZ",
)
borrow(
    P,
    "pioneer-dj-djm-s9",
    "DJM-S9",
    [("knob_small", "knob_mic"), ("knob_trim", "knob_gain"), ("knob_select", "knob_center")],
    "S9",
)
borrow(P, "pioneer-dj-cdj-tour1", "CDJ-TOUR1", ["jog_ring", ("jog_plate", "jog_light"), "lever_direction"], "T1")

# ==== 2. WHAT IT IS
W, D, H = pub(945, "G16"), pub(547, "G16"), drw(79.0, "G10", "front drawing: line of the top face", 0.2)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-RZX",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2016, "G16", "shown on 30 June 2016"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller with three screens"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    drw(3.04, "G10", "line under the feet strips", 0.2),
    corner_r=photo(2.5, "TOP", "front corners", 0.6),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(119.7, "G16"), weight_kg=pub(15.9, "G16")),
    feet=dict(count=4, dia_mm=None, centres_mm=None),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#161617",
        top_color="#222223",
        legend_color="#f2f2f2",
        top_roughness=0.45,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="three top plates",
        material="aluminium, brushed along the width",
        finish="black anodised",
        color="#222223",
        src="TOP",
    ),
    dict(part="display panel", material="plastic, gloss", finish="gloss black", color="#0a0a0b", src="TOP"),
    dict(part="case", material="ABS (est)", finish="fine matt texture", color="#1a1a1b", src="ANGLE"),
]
P.specs = dict(
    power="mains, built-in supply", weight_kg=15.9, software="rekordbox dj", displays="three 7-inch touch colour displays"
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("mains inlet", 1),
        ("MIC combo socket", 2),
        ("USB type B", 2),
        ("ground post", 2),
        ("RCA input pair", 6),
        ("BOOTH 6.35 mm", 2),
        ("MASTER 2 RCA pair", 1),
        ("MASTER 1 XLR", 2),
    )
] + [dict(panel="front", what="headphones 6.35 mm and 3.5 mm", count=2)]
P.check("overall height, desk to the rear edge of the display housing", 119.6, 119.7, "G16", 0.3)
P.check("depth on the straight photo when its width is 945", 547.55, 547, "G16", 0.3)
P.check("middle of the left jog to the middle of the right jog, photo against drawing", 637.94 / 0.9983, 639.05, "G7", 0.2)
P.check("performance pad width on the photo against the DDJ-RZ pad", 29.95 / 0.9983, 30.0, "RZ_Z6", 0.5)

# the straight photo sees the display housing (40 mm higher) a little larger than the deck: 945 mm is the housing, the deck is 0.9983 of its true size
SC, CEN = 0.9983, (472.5, 273.8)
V = {"a": (0.2798, -6, -6), "b": (0.28, 309.75, -6), "c": (0.28, 620.75, -6)}
PH = {k: Photo(f"{P.raw}/work/flat.png", "TOP", v, SC, CEN) for k, v in V.items()}
PD = {k: Photo(f"{P.raw}/work/flat.png", "TOP", v, 0.9991, CEN) for k, v in V.items()}
SN = {f["id"]: f for f in json.load(open(f"{P.raw}/work/snap.json"))["features"]}
ph = lambda v, how="place on the straight photo", tol=0.3: photo(v, "TOP", how, tol)


def true(x, y):
    a, b = PH["a"].true(x, y)
    return ph(f2(a)), ph(f2(b))


def S(i):
    return true(SN[i]["x"], SN[i]["y"])


def at(v, x, y):
    return true(*PH[v].raw(x, y))


mid = lambda b: (ph((b[0] + b[2]) / 2), ph((b[1] + b[3]) / 2))
DX = drw(639.05, "G7", "distance of the two decks", 0.1)
WHT, INK, TAGC, GRY = "#f4f4f4", "#161615", "#b0b0b0", "#9a9a9a"
RED, BLU, ORA, YEL, GRN, VIO = "#ff2a1f", "#3f8dff", "#ff9a3a", "#c6e01e", "#17d98a", "#7a5cf0"

# ==== 3. CASE
LEAN = photo(19.76, "TOP", "from the rear edge (y 20, z 119.6) and the fold (y 133, z 79)", 0.5)
R0 = est(42, "depth of the wall with the sockets under the overhang: seen only at an angle on the rear photo of a real unit", 12)
blk = dict(colour="#1a1a1b", finish="fine matt texture", material="ABS (est)")
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(w=W, d=f2(D - 42), h=drw(56.2, "G10", "z 22.8 to 79", 0.3)),
    look=dict(type="chassis"),
    dims=dict(wall=est(3, "usual wall", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-472.5, -192.0],
                    [-400, -252.5],
                    [400, -252.5],
                    [472.5, -192.0],
                    [472.5, 250.0],
                    [470.0, 252.5],
                    [-470.0, 252.5],
                    [-472.5, 250.0],
                ],
                h=54.7,
            )
        ],
        base="z 22.8",
        c="est",
        src="R_REAR",
        tol=8,
    ),
    refs=[("G10", "front and rear"), ("R_REAR", "the slanted cheeks beside the rear wall"), ("ANGLE", "right end")],
    build=["Flat box with the two rear corners cut off at a slant.", "Its top is the three plates."],
    unknown=["how far the socket wall stands in: 42 mm is an estimate"],
    **blk,
)
P.part(
    "bottom_tray",
    "Bottom tray",
    "chassis",
    dict(w=931.9, d=est(480, "a little in from the walls", 20), h=drw(19.8, "G10", "z 3 to 22.8", 0.3)),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-436.5, 0], [436.5, 0], [466.0, 19.8], [-466.0, 19.8]], d=480)],
        base="z 3",
        c="drw",
        src="G10",
        tol=1.0,
    ),
    refs=[("G10", "front view: the slanting lower edge"), ("REAR", "from the rear")],
    build=["Trapezium from the front drawing, pulled along the depth."],
    **dict(blk, colour="#151516"),
)
cutb = lambda x: dict(box=[163.2, 95.7, 9], at=[x - 472.5, -6.5 + 0.0, 0], cut=True)
HY = 66.5
nz, ny = math.cos(math.radians(19.76)), math.sin(math.radians(19.76))


def hole(x, y, w, l, deep=6.0):
    zc = 119.6 - (y - 20) * math.tan(math.radians(19.76)) - 67
    return dict(
        box=[w, l, 40],
        r=0.5,
        at=[x - 472.5, f2(y - HY - ny * deep), f2(zc - nz * deep)],
        axis=[0, round(ny, 5), round(nz, 5)],
        cut=True,
    )


SCR = [(D_ := PD["a"].true(*PD["a"].raw(569, 306))), PD["b"].true(*PD["b"].raw(583, 307)), PD["c"].true(*PD["c"].raw(614, 306))]
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(w=W, d=ph(133.0, "rear edge to the fold"), h=drw(52.6, "G10", "rear view: z 67 to 119.6", 0.3)),
    look=dict(type="chassis"),
    dims=dict(corner_r=ph(5.5, "rear corners", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[[-66.5, 0], [-46.5, 52.15], [66.5, 11.55], [66.5, 0]],
                w=945,
                within=dict(xy=[[-472.5, 66.5], [-472.5, -60], [-467, -66.5], [467, -66.5], [472.5, -60], [472.5, 66.5]], h=60),
            )
        ]
        + [hole(x, y, 162.9, 95.7) for x, y in SCR],
        base="z 67, zero point in the middle of its depth",
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    refs=[
        ("REAR", "rear face, leaning out toward its lower edge"),
        ("G10", "rear view"),
        ("ANGLE", "slope and right end"),
        ("TOP", "plan"),
    ],
    detail=[
        "The rear face leans: its lower edge stands 20 mm further back than its top edge.",
        "Two thin upright seams divide the slope into three fields, in line with the seams of the deck.",
    ],
    build=["Triangle-like outline seen from the end, pulled along the width.", "Cut three windows square to the slope."],
    **blk,
)
P.plane(
    "screen",
    (0, ph(20.0, "rear edge of the slope"), drw(119.6, "G10", "rear view", 0.2)),
    LEAN,
    (W, ph(120.0, "length down the slope")),
    "TOP",
    "the sloping display panel",
)
P.part(
    "screen_sheet",
    "Gloss sheet of the display panel",
    "panel",
    dict(w=f2(944), d=f2(118.5), h=est(0.4, "thin sheet", 0.2)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-472, -59.2], [472, -59.2], [472, 59.2], [-472, 59.2]],
                holes=[
                    [
                        [x - 472.5 - 81.45, v - 47.85 - 60],
                        [x - 472.5 + 81.45, v - 47.85 - 60],
                        [x - 472.5 + 81.45, v + 47.85 - 60],
                        [x - 472.5 - 81.45, v + 47.85 - 60],
                    ]
                    for x, v in ((q[0], (q[1] - 20) / nz) for q in SCR)
                ],
                h=0.4,
            )
        ],
        base="the slope",
        c="photo",
        src="TOP",
        tol=0.5,
    ),
    material="plastic (est)",
    colour="#0a0a0b",
    finish="gloss black",
    refs=[("TOP", "light falling over the gloss"), ("ANGLE", "reflections")],
    build=["Flat sheet with three windows."],
)
for i, n in enumerate(("left", "middle", "right")):
    P.part(
        f"plate_{n}",
        f"Top plate, {n}",
        "plate",
        dict(
            w=drw((302.2, 333.7, 302.2)[i], "G7", "plate outline", 0.3),
            d=ph(413.2, "fold to the front edge"),
            h=est(1.5, "aluminium sheet on a frame", 0.5),
        ),
        look=dict(type="plate"),
        material="aluminium (est)",
        colour="#222223",
        finish="black, brushed along the width",
        refs=[("G7", "outline"), ("TOP", "brushed finish"), ("ANGLE", "seams")],
        detail=["A seam about 1 mm wide runs between the plates."],
        build=["Sheet with one opening for every control.", "Fine brushed lines from left to right."],
    )
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(w=drw(65, "G10", "rear view", 2), d=est(14, "long thin feet as on the DDJ-RZ", 5), h=drw(3.0, "G10", "z 0 to 3", 0.2)),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0d0d",
    finish="matt",
    refs=[("G10", "front and rear")],
    build=["Long flat block."],
    unknown=["their depth: no picture of the bottom was found"],
)
P.part(
    "rear_sheet",
    "Rear socket panel",
    "panel",
    dict(
        w=drw(799, "G10", "rear view: x 73 to 872", 0.5),
        hgt=drw(58.1, "G10", "z 5.5 to 63.6", 0.5),
        d=est(0.8, "sheet metal", 0.3),
    ),
    look=dict(type="panel"),
    material="steel sheet (est)",
    colour="#131314",
    finish="satin black, white print",
    refs=[("REAR", "the whole panel"), ("R_REAR", "real unit")],
    build=["Flat sheet, all sockets stand in it."],
)

# ==== 4. PIECES OF THIS UNIT
both = ("deck_left", 0.0), ("deck_right", DX)
BALL = P.parts["jog_ring"]["profile"]
paint(
    P,
    "jog_ring",
    "#232324",
    "satin black rubber, 24 round dimples, three small knobs between each pair",
    "rubber (est)",
    refs=[("TOP", "from above"), ("R_JOG", "real unit"), ("ANGLE", "height")],
)
P.parts["jog_ring"]["look"].update(
    type="jog_wheel", style="dimpled display_centre", rim_color="#232324", top_color="#0b0b0c", scallops=24
)
P.parts["jog_ring"]["dims"]["dimple_dia"] = ph(17.9, "dimple seen from above", 0.6)
P.part(
    "jog_bezel",
    "Silver ring round the jog",
    "bezel",
    dict(dia=ph(217.1, "outer edge"), h=est(1.6, "low ring, edges seen on the angled photo", 0.8)),
    look=dict(type="bezel"),
    dims=dict(opening_dia=ph(217.1, "outer edge")),
    profile=dict(
        kind="revolve",
        rz=[[103.0, 0], [108.55, 0], [108.55, 0.9], [107.9, 1.6], [105.2, 1.3], [103.0, 0.2], [103.0, 0]],
        base="top face",
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    material="aluminium (est)",
    colour="#8f9194",
    finish="brushed silver, darker toward the inside",
    refs=[("TOP", "plan"), ("ANGLE", "bright edge")],
    build=["Revolve the section."],
)
P.parts["jog_light"]["name"] = "Jog light ring"
paint(
    P,
    "jog_light",
    "#dfeaf2",
    "clear ring, lit from below",
    "clear plastic",
    light="#4fa0ff",
    where="whole ring, white or blue",
    refs=[("TOP", "left ring blue, right ring white"), ("R_ANGLE", "lit")],
    dia=ph(171.5, "outer edge of the light", 0.5),
    h=18.0,
)
P.parts["jog_light"].update(
    kind="ring",
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[82.9, 10], [85.7, 10], [85.7, 15.0], [85.0, 16.6], [83.6, 18.0], [82.9, 18.0], [82.9, 10]],
                colour="#cfe0f4",
                glow=0.6,
            )
        ],
        base="top face",
        c="drw",
        src="G10",
        tol=0.5,
    ),
)
P.parts["jog_light"]["look"] = dict(type="ring", light="#4fa0ff")
P.parts["jog_light"]["dims"] = {}
P.part(
    "jog_plate",
    "Jog plate",
    "jog",
    dict(dia=ph(165.6, "inside of the light ring", 0.5), h=drw(18.0, "G10", "z 79 to 97", 0.3)),
    look=dict(type="jog"),
    dims=dict(window_dia=ph(80.6, "black window", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[40.3, 12], [82.8, 12], [82.8, 18.0], [40.3, 18.0], [40.3, 12]], colour="#101011", metal=True)],
        base="top face",
        c="drw",
        src="G10",
        tol=0.4,
    ),
    material="aluminium (est)",
    colour="#101011",
    finish="black with fine circular lines, fan-shaped highlights",
    refs=[("TOP", "plan"), ("R_JOG", "real unit")],
    build=["Ring with a round window in the middle."],
)
P.part(
    "jog_window",
    "Jog display window",
    "display",
    dict(dia=ph(80.6, "window", 0.5), h=est(1.0, "clear cover", 0.4)),
    look=dict(type="display", style="round"),
    material="clear plate over a round display",
    colour="#070708",
    finish="gloss black",
    light=dict(colour="#e8f0ff", where="ring of fine dashes, marker and middle disc"),
    refs=[("TOP", "lit picture"), ("R_JOG", "real unit")],
    build=["Flat disc; the picture is print on it."],
)
paint(
    P,
    "lever_direction",
    "#3a3a3b",
    "satin dark grey",
    "plastic",
    name="DIRECTION lever",
    refs=[("TOP", "from above"), ("R_ALL", "standing up")],
)
P.parts["lever_direction"]["dims"].update(opening_w=ph(22.1, "frame", 0.3), opening_d=ph(22.1, "frame", 0.3))
P.parts["lever_direction"]["look"] = dict(type="switch", style="lever", hole=dict(w=22.1, d=22.1))
P.part(
    "lever_release",
    "RELEASE FX lever",
    "lever",
    dict(
        w=ph(13.0, "top of the lever", 0.4), d=ph(5.5, "top of the lever", 0.4), h=drw(13.8, "G10", "as the direction lever", 1.5)
    ),
    look=dict(type="switch", style="lever", hole=dict(w=17.9, d=22.4)),
    dims=dict(opening_w=ph(17.9, "frame", 0.4), opening_d=ph(22.4, "frame", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[[-3.6, -4], [-3.6, 2], [-2.75, 13.2], [-2.2, 13.8], [2.2, 13.8], [2.75, 13.2], [3.6, 2], [3.6, -4]],
                w=20,
                within=dict(pts=[[-7.2, -4], [-7.2, 2], [-6.5, 13.8], [6.5, 13.8], [7.2, 2], [7.2, -4]], d=40),
            )
        ],
        base="top face",
        c="photo",
        src="TOP",
        tol=1.2,
    ),
    material="plastic",
    colour="#3a3a3b",
    finish="satin dark grey",
    motion=dict(kind="tilt", axis="x", range_deg=est(40, "springs back to the middle", 10)),
    refs=[("TOP", "from above"), ("R_ANGLE", "standing up"), ("G10", "its name")],
    build=["Blunt wedge with a rounded top.", "It stands in a deep window with round corners."],
)
for i, w, d, r, t in (
    ("frame_direction", 22.1, 22.1, 2.0, "silver-edged window, sides slope down to the lever"),
    ("frame_release", 17.9, 22.4, 2.0, "black window with a thin bright edge"),
):
    P.part(
        i,
        f'Window of the {"DIRECTION" if "dir" in i else "RELEASE FX"} lever',
        "bezel",
        dict(w=ph(w, "outer edge", 0.3), d=ph(d, "outer edge", 0.3), h=est(5, "the window goes down; depth not seen", 2)),
        look=dict(type="bezel"),
        profile=dict(
            kind="solids",
            solids=[
                dict(inset=[[0, 0], [0, 5.3], [0.3, 5.5]], w=w, d=d, r=r),
                dict(inset=[[3.0, 1.0], [1.0, 5.6]], w=w, d=d, r=r, cut=True),
            ],
            base="5 mm below the top face",
            c="est",
            src="TOP",
            tol=2,
        ),
        material="plastic",
        colour="#3c3c3e" if "dir" in i else "#1a1a1b",
        finish="satin",
        refs=[("TOP", "plan")],
        detail=[t],
        build=["Box with a pocket whose sides slope."],
    )
P.part(
    "sign_rev",
    "REV lamp",
    "lens",
    dict(w=ph(10.9, "edge", 0.3), d=ph(5.0, "edge", 0.3), h=est(0.2, "flush window", 0.1)),
    look=dict(type="led", style="window", light=RED),
    material="red lens",
    colour="#c01810",
    finish="gloss",
    light=dict(colour=RED, where="whole window"),
    refs=[("TOP", "lit")],
    build=["Flat window."],
)
P.part(
    "strip_release",
    "RELEASE FX light strip",
    "led",
    dict(w=ph(2.1, "strip", 0.2), d=ph(23.9, "strip", 0.3), h=est(0.2, "flush", 0.1)),
    look=dict(type="led", style="bar", light="#1f9dff"),
    material="clear plastic",
    colour="#1f9dff",
    finish="gloss",
    light=dict(colour="#1f9dff", where="whole strip"),
    refs=[("TOP", "lit")],
    build=["Thin bar."],
)
P.part(
    "deck_bar",
    "DECK select panel",
    "panel",
    dict(w=ph(22.8, "edge", 0.2), d=ph(77.2, "edge", 0.2), h=est(0.5, "thin gloss plate", 0.3)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.35], [0.15, 0.5]], w=22.8, d=77.2, r=2.6)],
        base="top face",
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="gloss black",
    refs=[("TOP", "plan"), ("ANGLE", "gloss")],
    build=["Thin plate with round corners; two holes for the keys."],
)
P.part(
    "sync_well",
    "Field of the SYNC and MASTER keys",
    "bezel",
    dict(w=ph(37.6, "edge", 0.4), d=ph(18.5, "edge", 0.4), h=est(0.5, "low rim", 0.3)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0, 0], [0, 0.35], [0.15, 0.5]], w=37.6, d=18.5, r=9.2)],
        base="top face",
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="gloss black",
    refs=[("TOP", "plan")],
    build=["Flat plate with round ends."],
)
P.parts["key_panel"].update(name="Key in a sunk well: FX MODE, MASTER TEMPO, UTILITY")
P.part(
    "key_sign",
    "Lit key in a sunk well: JOG MODE, SLIP",
    "button",
    dict(P.parts["key_panel"]["size"]),
    dims=dict(P.parts["key_panel"]["dims"]),
    look=dict(type="button", style="framed", hole=dict(P.parts["key_panel"]["look"]["hole"])),
    material="clear plastic, printed top",
    colour="black top",
    finish="gloss black print on a clear moulding",
    light=dict(colour=BLU, where="edge and lettering"),
    motion=P.parts["key_panel"].get("motion"),
    refs=[("TOP", "lit"), ("G8", "plan")],
    detail=["The edge shines round a black field; the word shines too."],
    build=["Rounded box in a well with sloping sides."],
)
P.parts["key_back"]["name"] = "BACK and TAG TRACK key"
p = P.parts["key_back"]
p["size"].update(w=ph(12.2, "key", 0.4), d=ph(8.3, "key", 0.4))
[p["dims"].pop(k, None) for k in list(p["dims"])]
p["dims"].update(opening_w=ph(13.2, "opening", 0.4), opening_d=ph(9.3, "opening", 0.4))
p["look"] = dict(type="button", style="rubber", hole=dict(w=13.2, d=9.3))
p["light"] = None
p["detail"] = []
p["colour"] = "#1a1a1b"
see(P, "key_back", ("TOP", "plan"))
p = P.parts["key_sampler"]
p["size"].update(w=ph(14.0, "key", 0.4), d=ph(7.9, "key", 0.3))
p["dims"].update(opening_w=ph(15.4, "opening", 0.3), opening_d=ph(9.0, "opening", 0.3))
p["look"]["hole"] = dict(w=15.4, d=9.0)
p["name"] = "Sampler SYNC and MASTER key"
p = P.parts["key_beat"]
p["name"] = "BEAT left and right key"
paint(
    P,
    "key_beat",
    "#1a1a1b",
    "satin black, the arrow lights",
    "plastic, lit sign",
    light=WHT,
    where="the arrow only",
    refs=[("TOP", "plan")],
    detail=["Both keys stand in one opening with a dark bridge 5.6 mm wide between them."],
    w=ph(13.4, "key", 0.5),
    d=ph(7.5, "key", 0.5),
)
p["look"].update(style="rubber", hole=dict(w=14.4, d=8.5))
p["dims"].update(opening_w=ph(14.4, "half of the opening", 0.5), opening_d=ph(8.5, "opening", 0.4))
P.part(
    "key_tap",
    "TAP key",
    "button",
    dict(dia=ph(14.3, "key", 0.4), h=est(1.5, "as the keys beside it", 0.4)),
    dims=dict(opening_dia=ph(16.8, "silver collar", 0.2), top_print_dia=ph(11.5, "black face", 0.4)),
    look=dict(type="button", style="round", hole_dia=16.8, light=YEL),
    material="clear plastic, black face",
    colour="black top, lit ring",
    finish="gloss",
    light=dict(colour=YEL, where="ring and word"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
    refs=[("TOP", "lit"), ("ANGLE", "collar")],
    detail=["It stands in a silver collar."],
    build=["Short cylinder with a clear edge and a black face."],
)
P.part(
    "key_screen",
    "Key beside a display",
    "button",
    dict(
        w=ph(29.6, "key", 0.3), d=ph(8.9, "key, measured along the slope", 0.3), h=est(1.0, "seen at an angle", 0.4), corner_r=0.5
    ),
    dims=dict(opening_w=ph(30.9, "opening", 0.3), opening_d=ph(10.0, "opening", 0.3)),
    look=dict(type="button", style="framed", hole=dict(w=30.9, d=10.0)),
    material="plastic",
    colour="#141415",
    finish="gloss black",
    light=None,
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
    refs=[("TOP", "six keys"), ("ANGLE", "at an angle")],
    build=["Low rounded box in a slightly larger opening."],
)
P.part(
    "key_time",
    "TIME MODE key",
    "button",
    dict(dia=ph(6.9, "key", 0.3), h=est(0.8, "seen at an angle", 0.4)),
    dims=dict(opening_dia=ph(8.6, "opening", 0.3)),
    look=dict(type="button", style="round", hole_dia=8.6),
    material="plastic",
    colour="#101011",
    finish="gloss black, domed",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.2)),
    refs=[("TOP", "plan")],
    build=["Small dome."],
)
P.part(
    "screen_frame",
    "Display frame",
    "bezel",
    dict(
        w=ph(162.9, "outer edge", 0.3),
        d=ph(95.7, "outer edge along the slope", 0.4),
        h=est(5.0, "slanting inner sides, read at an angle", 1.2),
    ),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 5.0], [0.3, 5.2]], w=162.9, d=95.7, r=0.6),
            dict(inset=[[4.9, 1.0], [1.2, 5.3]], w=162.9, d=95.7, r=0.4, cut=True),
        ],
        base="5 mm under the slope",
        c="photo",
        src="TOP",
        tol=0.8,
    ),
    material="plastic",
    colour="#3a3b3d",
    finish="satin dark grey, the front side catches the light",
    refs=[("TOP", "slanting sides"), ("ANGLE", "depth"), ("R_SCREEN", "real unit")],
    build=["Frame with sides that slope down to the glass."],
)
P.part(
    "screen_glass",
    "7-inch touch display",
    "display",
    dict(
        w=ph(153.3, "inside of the frame", 0.4), d=ph(85.3, "inside of the frame along the slope", 0.5), h=est(0.8, "glass", 0.3)
    ),
    look=dict(type="display", style="touch"),
    material="glass",
    colour="#060608",
    finish="gloss",
    light=dict(colour="#3f8dff", where="colour picture"),
    refs=[("TOP", "pictures on"), ("R_SCREEN", "real unit")],
    detail=["Visible picture about 153 x 84 mm: fill it with your own drawing."],
    build=["Flat glass at the bottom of the frame."],
)
P.part(
    "tempo_well",
    "Tempo fader plate",
    "fader_slot",
    dict(w=ph(23.2, "edge", 0.2), d=ph(129.2, "edge", 0.2), h=est(3, "sunk plate", 1)),
    dims=dict(opening_w=ph(23.2, "edge", 0.2), opening_d=ph(129.2, "edge", 0.2), slot_w=ph(2.0, "slot", 0.3)),
    look=dict(type="fader_slot"),
    material="plastic",
    colour="#161617",
    finish="satin black, white lines",
    refs=[("TOP", "plan"), ("G8", "lines")],
    build=["Long plate a little below the top face."],
)
paint(P, "tempo_cap", refs=[("TOP", "plan"), ("ANGLE", "height")])
P.parts["tempo_cap"]["size"]["cap"].update(h=drw(11.1, "G10", "z 79 to 90.1", 0.3), d=ph(21.6, "edge", 0.4))
for key_ in ("pts", "wide", "narrow"):
    if P.parts["tempo_cap"]["profile"].get(key_):
        P.parts["tempo_cap"]["profile"][key_] = [
            [u_[0], f2(float(u_[1]) + (2.5 if float(u_[1]) > 0.8 else 0))] for u_ in P.parts["tempo_cap"]["profile"][key_]
        ]
P.part(
    "led_zero",
    "Tempo zero lamp",
    "led",
    dict(w=ph(3.4, "lamp", 0.3), d=ph(1.5, "lamp", 0.3), h=est(0.1, "flush", 0.1)),
    look=dict(type="led", style="bar", light="#a8e01e"),
    material="clear plastic",
    colour="#a8e01e",
    finish="gloss",
    light=dict(colour="#a8e01e", where="whole"),
    refs=[("TOP", "lit")],
    build=["Small bar."],
)
P.part(
    "meter",
    "Level meter window",
    "lens",
    dict(w=drw(3.2, "G7", "outline", 0.2), d=drw(100.2, "G7", "outline", 0.3), h=est(0.2, "flush window", 0.1)),
    dims=dict(opening_w=drw(3.2, "G7", "outline", 0.2), opening_d=drw(100.2, "G7", "outline", 0.3)),
    look=dict(type="led_meter", style="gloss window"),
    material="clear plastic over lamps",
    colour="#050505",
    finish="gloss black",
    light=dict(colour="red, orange, green", where="fifteen lamps with round ends"),
    refs=[("TOP", "all lamps lit"), ("G9", "outline")],
    build=["Narrow strip with fifteen round-ended lamps."],
)
P.part(
    "switch_mono",
    "MONO SPLIT switch",
    "switch",
    dict(w=ph(13.5, "opening", 0.3), d=ph(7.1, "opening", 0.3), h=est(0.4, "rim", 0.2)),
    dims=dict(opening_w=ph(13.5, "opening", 0.3), opening_d=ph(7.1, "opening", 0.3), slot_w=ph(12.0, "slot", 0.4)),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    motion=dict(kind="slide", positions=2),
    refs=[("TOP", "plan"), ("R_CFX", "near by")],
    build=["Small window with a slide."],
)
p = P.parts["switch_assign"]
p["size"].update(w=ph(18.2, "outer edge", 0.3), d=ph(11.9, "outer edge", 0.3))
p["dims"].update(opening_w=ph(18.2, "outer edge", 0.3), opening_d=ph(11.9, "outer edge", 0.3))
p["name"] = "Crossfader assign, curve and source switch"
see(P, "switch_assign", ("TOP", "seven of them"))
paint(P, "knob_gain", refs=[("TOP", "five grey knobs"), ("R_OSC", "real unit")], name="TRIM knob")
paint(
    P,
    "knob_center",
    refs=[("TOP", "BALANCE and colour effect knob"), ("R_CFX", "real unit")],
    name="BALANCE and colour effect PARAMETER knob",
)
paint(P, "knob_mic", refs=[("TOP", "three black ones"), ("R_MFX", "real unit")], name="MIC EQ knob")
P.parts["knob_miclevel"] = json.loads(json.dumps(P.parts["knob_mic"], default=float))
P.parts["knob_miclevel"] = {
    **P.parts["knob_mic"],
    "id": "knob_miclevel",
    "name": "MIC 1 and MIC 2 level knob",
    "colour": "#8e8e90",
    "finish": "satin silver grey, white bar",
    "look": dict(P.parts["knob_mic"]["look"], cap_color="#a0a0a2", body_color="#8e8e90"),
    "references": list(P.parts["knob_mic"]["references"]),
    "profile": json.loads(
        json.dumps(P.parts["knob_mic"]["profile"])
        .replace("#1a1a1b", "#8e8e90")
        .replace("#1c1c1d", "#8e8e90")
        .replace("#2a2a2c", "#9a9a9c")
    ),
}
P.parts["knob_mic"] = {**P.parts["knob_mic"]}
for k in (
    "knob_trim",
    "knob_eq",
    "knob_color",
    "knob_fx",
    "knob_small",
    "knob_browse",
    "key_on",
    "key_mode",
    "pad",
    "key_transport",
    "key_sync",
    "key_deck",
    "key_osc",
    "key_colorfx",
    "fader_cap",
    "switch_3",
    "key_usb",
    "key_cue_mix",
    "key_loop",
    "key_autoloop",
    "key_grid",
    "key_slot",
    "key_flip",
    "key_quantize",
):
    see(P, k, ("TOP", "the same piece on this unit"))
for k in ("combo", "usb_b", "iec", "power_switch", "gnd_post", "rca", "xlr_out", "jack_635", "kensington"):
    see(P, k, ("REAR", "on this unit"), ("R_REAR", "real unit"))
paint(P, "key_on", light=BLU)
paint(P, "key_assign", light=BLU)
paint(P, "key_osc", light=YEL)
paint(P, "key_usb", light=YEL)
import copy

for a_, b_, n_, c_ in (
    ("key_sign", "key_slip", "SLIP key in a sunk well", RED),
    ("key_colorfx", "key_micfx", "MIC FX key", BLU),
    ("key_usb", "key_samplerusb", "Sampler USB key", ORA),
    ("key_on", "key_load", "LOAD key, white for decks 3 and 4, blue for 1 and 2", WHT),
):
    P.parts[b_] = {**copy.deepcopy(P.parts[a_]), "id": b_}
    paint(P, b_, name=n_, light=c_)
paint(P, "key_colorfx", name="SOUND COLOR FX key", light=WHT)
P.parts["key_sign"]["name"] = "JOG MODE key in a sunk well"
paint(P, "jack_phones", refs=[("FRONTUP", "front wall"), ("G10", "front view")])
paint(P, "jack_35", refs=[("FRONTUP", "front wall"), ("G10", "front view")])

# ==== 5. PLACES
pl = P.place
pl("bottom_tray", "tray", 472.5, est(305, "middle of the lower case", 10), 3.04, parent="body")
pl("lower_case", "body", 472.5, f2(42 + 252.5), 22.8)
pl("display_housing", "housing", 472.5, HY, 67.0, parent="body")
pl("screen_sheet", "housing_sheet", None, None, -0.4, parent="housing", on="screen", uv=(472.5, 60.0))
for n, x in (("left", 1.4 + 151.1), ("middle", 305.3 + 166.85), ("right", 640.8 + 151.1)):
    pl(f"plate_{n}", f"plate_{n}", drw(x, "G7", "plate outline", 0.3), ph(133.3 + 206.6), 77.5, parent="body")
pl("rear_sheet", "rear_sheet", 472.5, 41.6, 5.5, parent="body")
for i, (x, y) in enumerate(((84.5, 90), (859.5, 90), (84.5, 515), (859.5, 515))):
    pl(
        "foot",
        f"foot_{i + 1}",
        drw(x, "G10", "rear view", 3),
        est(y, "near the front and rear edge; no picture of the bottom", 20),
        0,
        parent="tray",
    )
LT = {}


def put(part, id, pos, sec, name, **k):
    P.put(part, f"{sec}.{id}", pos, sec, name, **k)


JX, JY = S("L.jog")
a = "a"
for s, dx in both:
    L = s == "deck_left"
    d = lambda p: (p[0] + dx, p[1])
    g = lambda i: d(S("L." + i))
    q = lambda x, y: d(at("a", x, y))
    pl("jog_bezel", f"{s}.jog_bezel", JX + dx, JY, 79.0, parent="plate_left" if L else "plate_right")
    put("jog_ring", "jog", (JX + dx, JY), s, "Jog wheel", manual_ref="deck 2")
    pl("jog_light", f"{s}.jog_light", JX + dx, JY, 79.0, parent=f"{s}.jog")
    pl("jog_plate", f"{s}.jog_plate", JX + dx, JY, 79.0, parent=f"{s}.jog")
    pl("jog_window", f"{s}.jog_window", JX + dx, JY, 95.9, parent=f"{s}.jog")
    put(
        "key_grid",
        "grid_adjust",
        g("grid_adjust"),
        s,
        "Grid adjust",
        cap_text="—",
        label="ADJUST",
        sublabel="1/2X",
        group_label="GRID",
    )
    put(
        "key_grid", "grid_slide", g("grid_slide"), s, "Grid slide", cap_text="—", label="SLIDE", sublabel="2X", group_label="GRID"
    )
    put("key_panel", "fx_mode", g("fx_mode"), s, "FX mode", label="FX MODE", light=None)
    for n, (x, x2) in enumerate(((368, 0), (502, 0), (636, 0))):
        put("knob_fx", f"fx_{n + 1}", q(x + 0.3, 569.5), s, f"Effect {n + 1} parameter", label=str(n + 1))
        put("key_on", f"fx_{n + 1}_on", q(x, 658), s, f"Effect {n + 1} on", cap_text="ON", sublabel="FX SELECT")
    pl("strip_release", f"{s}.release_strip", *q(725.5, 585), 79.0, parent="plate_left" if L else "plate_right")
    pl("frame_release", f"{s}.release_frame", *q(771, 585), 74.0, parent="plate_left" if L else "plate_right")
    put("lever_release", "release_fx", q(770, 582), s, "Release FX lever", label="RELEASE FX")
    put("knob_fx", "time", q(910, 569.5), s, "Effect time", label="TIME", style="encoder fluted")
    put("key_tap", "tap", g("tap"), s, "Tap tempo", cap_text="TAP", sublabel="AUTO")
    for n, x, ic in (("left", 874, "arrow_left"), ("right", 945.5, "arrow_right")):
        put(
            "key_beat",
            f"beat_{n}",
            q(x, 658),
            s,
            f'Beat, {"shorter" if n == "left" else "longer"}',
            cap_icon=ic,
            group_label="BEAT",
        )
    pl("frame_direction", f"{s}.direction_frame", *g("direction"), 74.0, parent="plate_left" if L else "plate_right")
    put("lever_direction", "direction", g("direction"), s, "Direction lever: slip reverse, forward, reverse", label="DIRECTION")
    put("sign_rev", "rev_lamp", g("rev_led"), s, "Reverse lamp", label="REV")
    put("knob_small", "jog_feeling", g("feeling"), s, "Jog feeling adjust", label="JOG FEELING ADJUST", sublabel="LIGHT HEAVY")
    put("knob_small", "vinyl_speed", g("speed"), s, "Vinyl speed adjust", label="VINYL SPEED ADJUST TOUCH / BRAKE")
    wx = S("L.jog_mode")[0] + dx
    put("key_sign", "jog_mode", (wx, q(0, 925)[1]), s, "Jog mode", cap_text="VINYL", label="JOG MODE", light=BLU)
    put(
        "key_panel",
        "master_tempo",
        (wx, q(0, 1019)[1]),
        s,
        "Master tempo",
        cap_text="—",
        label="MASTER TEMPO",
        sublabel="TEMPO RANGE",
        light=RED,
    )
    put("key_slip", "slip", (S("L.deckbox")[0] + dx, q(0, 1335)[1]), s, "Slip", cap_text="SLIP", light=RED)
    put("key_shift", "shift", (S("L.deckbox")[0] + dx, q(0, 1418)[1]), s, "Shift", cap_text="SHIFT")
    bx, by = g("deckbox")
    pl("deck_bar", f"{s}.deck_bar", bx, by, 79.0, parent="plate_left" if L else "plate_right")
    for n, y, c in ((1 if L else 2, 1030, BLU), (3 if L else 4, 1225, WHT)):
        put("key_deck", f"deck_{n}", (bx, q(0, y)[1]), s, f"Deck {n}", cap_text=str(n), light=c, h_seat=0.5)
    sx, sy = S("L.sync"), S("L.master")
    pl("sync_well", f"{s}.sync_well", (sx[0] + sy[0]) / 2 + dx, sx[1], 79.0, parent="plate_left" if L else "plate_right")
    put("key_sync", "sync", g("sync"), s, "Sync", cap_text="SYNC", group_label="BEAT SYNC", h_seat=0.5)
    put("key_sync", "master", g("master"), s, "Sync master", cap_text="MASTER", light="#ffb020", h_seat=0.5)
    put("key_quantize", "quantize", g("quantize"), s, "Quantize", cap_text="●", label="QUANTIZE", sublabel="SEQUENCE LOAD")
    put("key_slot", "tempo_reset", g("reset"), s, "Tempo reset", label="TEMPO RESET")
    put("key_slot", "capture", g("capture"), s, "Capture", label="CAPTURE", sublabel="SLICER CAPTURE")
    put("key_transport", "cue", g("cue"), s, "Cue", cap_text="CUE", cap_icon="track_start", light=ORA)
    put("key_transport", "play", g("play"), s, "Play / pause", cap_icon="play_pause", label="PLAY/PAUSE", light="#22e62a")
    put(
        "key_flip",
        "overdub",
        g("seq_rec"),
        s,
        "Sequencer overdub",
        cap_icon="record",
        label="OVERDUB",
        sublabel="SAVE",
        group_label="SEQUENCER",
        light=RED,
    )
    put(
        "key_flip",
        "seq_start",
        g("seq_play"),
        s,
        "Sequencer start",
        cap_icon="play",
        label="START",
        sublabel="SLOT",
        group_label="SEQUENCER",
        light=WHT,
    )
    my = S("L.m1")[1]
    for n, (i, t, sub, c) in enumerate(
        (
            ("hot_cue", "HOT CUE", "BEAT JUMP", WHT),
            ("pad_fx", "PAD FX 1", "PAD FX 2", BLU),
            ("slicer", "SLICER", "SLICER LOOP", GRN),
            ("sampler", "SAMPLER", "VELOCITY SAMPLER", VIO),
        )
    ):
        put(
            "key_mode",
            f"mode_{i}",
            (S(f"L.pad{n + 1}")[0] + dx, my),
            s,
            f"Pad mode: {t.lower()}",
            cap_text=t,
            sublabel=sub,
            light=c,
            group_label="PAD MODE",
        )
    for n, c in enumerate(("#0f7dff", "#1be38a", "#b58cff", "#35dce4", "#19c8dc", "#7a14ff", "#2ee8b4", "#0a3cff")):
        put("pad", f"pad_{n + 1}", g(f"pad{n + 1}"), s, f"Performance pad {n + 1}", light=c)
    put(
        "key_autoloop",
        "auto_loop",
        q(996, 1599),
        s,
        "Auto beat loop",
        cap_text="AUTO BEAT LOOP",
        sublabel="ACTIVE LOOP",
        group_label="LOOP",
        light=ORA,
    )
    for i, t, x, y, sub in (
        ("loop_half", "1/2X", 959, 1682, "LOOP MOVE"),
        ("loop_double", "2X", 1033.5, 1682, "LOOP MOVE"),
        ("loop_in", "IN", 959, 1746, "RE-TRIGGER"),
        ("loop_out", "OUT", 1033.5, 1746, "RELOOP/EXIT"),
    ):
        put("key_loop", i, q(x, y), s, t, cap_text=t, sublabel=sub, light=ORA)
    for n, x in (("left", 959), ("right", 1033.5)):
        put(
            "key_param",
            f"param_{n}",
            q(x, 1849),
            s,
            f"Parameter {n}",
            cap_icon=f"arrow_{n}",
            label="PARAMETER1",
            sublabel="PARAMETER2",
        )
    tx, ty = g("tempo")
    pl("tempo_well", f"{s}.tempo_well", tx, ty, 76.0, parent="plate_left" if L else "plate_right")
    y0, y1 = q(0, 1113)[1], q(0, 1494)[1]
    put(
        "tempo_cap",
        "tempo",
        (tx, q(0, 1304)[1]),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=f2(tx), y0=f2(y0), y1=f2(y1), w=2.0),
        scale=dict(x0=f2(tx - 9), x1=f2(tx + 9), y0=f2(q(0, 1124)[1]), y1=f2(q(0, 1483)[1]), ticks=21, major_every=2),
    )
    put("led_zero", "tempo_zero", q(967, 1303.5), s, "Tempo zero lamp")
    put("takeover_led", "takeover_minus", q(983, 1137), s, "Takeover lamp, minus side", light=RED)
    put("takeover_led", "takeover_plus", q(983, 1470), s, "Takeover lamp, plus side", light=RED)
    # displays
    for n, (x, y) in ((("l", SCR[0]) if L else ("r", SCR[2])),):
        pl("screen_frame", f"{s}.screen_frame", ph(x), ph(y), -5.0, parent="housing", on="screen")
        P.put("screen_glass", f"{s}.screen", (ph(x), ph(y)), s, "Touch display", on="screen", h_seat=-4.0)
    v = "a" if L else "c"
    o = (0, 0) if L else None
    z = lambda xa, xc, y: tuple(ph(f2(t)) for t in PD[v].true(*PD[v].raw(xa if L else xc, y)))
    for i, t, xa, xc, y, lab, sub, c in (
        ("view", "VIEW", 150.5, 196, 205, "PAD INFO / DECK VIDEO", None, None),
        ("track_info", "TRACK INFO", 151, 196.5, 307, None, "MEMORY CUE", None),
        ("combo_fx", "COMBO FX", 984.5, 1029.5, 205, None, "FX SETTING", BLU),
        ("sampler_repeat", "SAMPLER REPEAT", 984.5, 1029.5, 307, "XY CONTROL", "FX SETTING", WHT),
    ):
        P.put(
            "key_screen",
            f"{s}.{i}",
            z(xa, xc, y),
            s,
            t.capitalize(),
            on="screen",
            cap_text=t,
            label=lab,
            sublabel=sub,
            **(dict(light=c) if c else {}),
        )
    P.put("key_time", f"{s}.time_mode", z(153, 196.5, 407.5), s, "Time mode", on="screen", label="TIME MODE", sublabel="AUTO CUE")
# mixer
b = lambda x, y: at("b", x, y)
cx = {
    "s": S("M.cue_s")[0],
    "3": S("M.cue3")[0],
    "1": S("M.cue1")[0],
    "2": S("M.cue2")[0],
    "4": S("M.cue4")[0],
    "m": S("M.cue_m")[0],
}
Y = lambda y: b(0, y)[1]
m = lambda part, i, pos, name, **k: put(part, i, pos, "mixer", name, **k)
m("switch_3", "mic_switch", S("M.mic_sw"), "Mic off, on, talk over", label="OFF ON TALK OVER", group_label="MIC")
m("mic_led", "mic_lamp", b(68, 560.5), "Mic lamp", light=RED)
for c, t in (("3", "LINE PHONO USB"), ("1", "CD USB"), ("2", "CD USB"), ("4", "LINE PHONO USB")):
    m("switch_3", f"input_{c}", S(f"M.in{c}"), f"Input switch, channel {c}", label=t)
for c, x0, x1 in (("3", 404, 464), ("4", 697, 757)):
    for l, x in (("a", x0), ("b", x1)):
        m(
            "key_usb",
            f"usb_{l}{c}",
            S(f"M.usb_{l}{c}"),
            f"USB {l.upper()} select",
            cap_text=l.upper(),
            group_label="USB",
            light=YEL,
        )
        m("usb_led", f"usb_led_{l}{c}", b(x, 524), f"USB {l.upper()} lamp")
mx = b(67.5, 0)[0]
for i, y, t, part in (
    ("mic1_level", 690, "MIC1", "knob_miclevel"),
    ("mic2_level", 750.5, "MIC2", "knob_miclevel"),
    ("mic_hi", 823, "HI", "knob_mic"),
    ("mic_mid", 884, "MID", "knob_mic"),
    ("mic_low", 945, "LOW", "knob_mic"),
):
    m(part, i, (mx, Y(y)), f"Mic: {t.lower()}", label=t, group_label="LEVEL" if "level" in i else "EQ")
for s_, x in (("s", "s"), ("m", "m")):
    n = "left" if s_ == "s" else "right"
    X = cx[s_]
    m("knob_browse", f"browse_{n}", (X, S("M.browse_l")[1]), "Browse dial, press to load", sublabel="ZOOM")
    pl("browse_ring", f"mixer.browse_ring_{n}", X, S("M.browse_l")[1], 79.0, parent=f"mixer.browse_{n}")
    for i, dx_, t, sub in (("back", -8.3, "BACK", "AREA"), ("tag", 8.3, "TAG TRACK", "RELATED LIST")):
        m("key_back", f"{i}_{n}", (X + dx_, Y(690)), t.capitalize(), label=t, sublabel=sub)
for c, sub, l in (("3", "TRACK#", WHT), ("1", "BPM", BLU), ("2", "TRACK TITLE", BLU), ("4", "ARTIST", WHT)):
    m(
        "key_load",
        f"load_{c}",
        (cx[c], S("M.load3")[1]),
        f"Load to deck {c}",
        cap_text="LOAD",
        label="INST. DOUBLES",
        sublabel=sub,
        light=l,
    )
for c in "s3124m":
    for n, o in ((1, -8.3), (2, 8.3)):
        m(
            "key_assign",
            f"fx{n}_{c}",
            (cx[c] + o, S("M.fx1_3")[1]),
            f'Effect {n} to {dict(s="sampler", m="master").get(c, "channel " + c)}',
            cap_text=str(n),
            group_label="FX",
            light=BLU,
        )
    m(
        "knob_color",
        f"color_{c}",
        (cx[c], Y(1289)),
        f'Color, {dict(s="sampler", m="master").get(c, "channel " + c)}',
        label="COLOR",
        sublabel="LOW HI",
    )
    pl("color_light", f"mixer.color_light_{c}", cx[c], Y(1289), 79.0, parent=f"mixer.color_{c}")
    m(
        "key_cue_mix",
        f"cue_{c}",
        (cx[c], S("M.cue1")[1]),
        f'Headphone cue, {dict(s="sampler", m="master").get(c, "channel " + c)}',
        cap_text="CUE",
        sublabel=None if c == "m" else "TAP",
        light=ORA,
    )
for c in "3124":
    m("knob_gain", f"trim_{c}", (cx[c], Y(867.5)), f"Trim, channel {c}", label="TRIM")
    for i, y in (("hi", 968.5), ("mid", 1068.5), ("low", 1169.5)):
        m("knob_eq", f"{i}_{c}", (cx[c], Y(y)), f"{i.capitalize()}, channel {c}", label=i.upper(), group_label="ISO /EQ")
    m(
        "switch_assign",
        f"assign_{c}",
        (cx[c], Y(1767.5)),
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        group_label="CROSS FADER ASSIGN",
    )
for c in "s3124":
    m(
        "fader_cap",
        f"fader_{c}",
        (cx[c], Y(1578)),
        "Sampler fader" if c == "s" else f"Channel fader {c}",
        slot=dict(x=f2(cx[c]), y0=f2(Y(1487)), y1=f2(Y(1668)), w=3.0),
        scale=dict(x0=f2(cx[c] - 12.9), x1=f2(cx[c] + 12.9), y0=f2(Y(1499)), y1=f2(Y(1657)), ticks=11, major_every=5),
        sublabel=None if c == "s" else "CH FADER START",
    )
xx, xy = b(580.5, 1890)
m(
    "fader_cap",
    "crossfader",
    (xx, xy),
    "Crossfader",
    cap=dict(
        P.parts["fader_cap"]["size"]["cap"],
        w=P.parts["fader_cap"]["size"]["cap"]["d"],
        d=P.parts["fader_cap"]["size"]["cap"]["w"],
    ),
    orientation="horizontal",
    slot=dict(y=f2(xy), x0=f2(b(484, 0)[0]), x1=f2(b(678, 0)[0]), w=3.0),
    scale=dict(x0=f2(b(501, 0)[0]), x1=f2(b(661, 0)[0]), y0=f2(Y(1845)), y1=f2(Y(1936)), ticks=11, major_every=5),
)
m("key_samplerusb", "sampler_usb_a", S("M.samp_a"), "Sampler USB A", cap_text="A", group_label="USB CONTROL", light=ORA)
m("key_samplerusb", "sampler_usb_b", S("M.samp_b"), "Sampler USB B", cap_text="B", group_label="USB CONTROL", light=ORA)
m(
    "key_sampler",
    "sampler_sync",
    S("M.samp_sync"),
    "Sampler sync",
    cap_text="SYNC",
    sublabel="BPM DOWN",
    group_label="BEAT SYNC",
    light=WHT,
)
m(
    "key_sampler",
    "sampler_master",
    S("M.samp_master"),
    "Sampler sync master",
    cap_text="MASTER",
    sublabel="BPM UP",
    group_label="BEAT SYNC",
    light="#ffb020",
)
m("key_quantize", "sampler_quantize", (cx["s"], S("M.samp_quantize")[1]), "Sampler quantize", cap_text="●", label="QUANTIZE")
m("knob_gain", "sampler_trim", (cx["s"], Y(1169)), "Sampler trim", label="TRIM")
for i, t in (("mf1", "ECHO"), ("mf2", "REVERB"), ("mf3", "PITCH"), ("mf4", "V TUNE")):
    m(
        "key_micfx",
        f'micfx_{t.lower().replace(" ", "_")}',
        (S("M.mf1" if i in ("mf1", "mf3") else "M.mf2")[0], S("M." + i)[1]),
        f"Mic FX: {t.lower()}",
        cap_text=t,
        group_label="MIC FX",
        light=BLU,
    )
for i, t in (("sf1", "SPACE"), ("sf2", "DUB ECHO"), ("sf3", "CRUSH"), ("sf4", "JET"), ("sf5", "PITCH"), ("sf6", "FILTER")):
    m(
        "key_colorfx",
        f'colorfx_{t.lower().replace(" ", "_")}',
        S("M." + i),
        f"Sound color FX: {t.lower()}",
        cap_text=t,
        group_label="SOUND COLOR FX",
        light=WHT,
    )
m("knob_trim", "micfx_parameter", (mx, Y(1187)), "Mic FX parameter", label="PARAMETER", sublabel="LOW HI")
m("knob_center", "colorfx_parameter", (mx, Y(1553)), "Sound color FX parameter", label="PARAMETER", sublabel="MIN MAX")
m(
    "switch_mono",
    "mono_split",
    b(69, 1661),
    "Headphones mono split or stereo",
    label="MONO SPLIT STEREO",
    group_label="HEADPHONES",
)
m("knob_trim", "phones_mixing", (mx, Y(1739)), "Headphones mixing", label="MIXING", sublabel="CUE MASTER")
m("knob_trim", "phones_level", (mx, Y(1862)), "Headphones level", label="LEVEL")
rx = b(1093.5, 0)[0]
m("key_panel", "utility", (rx, S("M.utility")[1]), "Utility", cap_text="—", label="UTILITY", sublabel="WAKE UP", light=RED)
for i, y, t, gl, part in (
    ("master_level", 866, "LEVEL", "MASTER", "knob_trim"),
    ("balance", 1016.5, "BALANCE", "MASTER", "knob_center"),
    ("booth_level", 1168, "LEVEL", "BOOTH MONITOR", "knob_trim"),
    ("osc_volume", 1517, "VOLUME", "OSC SAMPLER", "knob_trim"),
    ("osc_parameter", 1643.5, "PARAMETER", "OSC SAMPLER", "knob_trim"),
):
    m(part, i, (rx, Y(y)), t.capitalize() + f", {gl.lower()}", label=t, group_label=gl)
for i, t in ((1, "NOISE"), (2, "SINE"), (3, "SIREN"), (4, "HORN")):
    m(
        "key_osc",
        f"osc_{t.lower()}",
        S(f"M.osc{i}"),
        f"Osc sampler: {t.lower()}",
        cap_text=t,
        group_label="OSC SAMPLER",
        light=YEL,
    )
qx = b(951, 0)[0]
for i, y, t, sub in (
    ("eq_curve", 1516.5, "EQ CURVE", "ISOLATOR EQ"),
    ("ch_curve", 1642.5, "CHANNEL FADER CURVE", None),
    ("xf_curve", 1767.5, "CROSS FADER CURVE", None),
):
    m("switch_assign", i, (qx, Y(y)), t.capitalize(), label=t, sublabel=sub)
m("switch_assign", "osc_source", (rx, Y(1767.5)), "Osc sampler source", label="SOURCE", sublabel="USB A / INT. / USB B")
LC = [RED] * 2 + [ORA] * 4 + [YEL] * 9
for i, n in (("me3", "3"), ("me1", "1"), ("me2", "2"), ("me4", "4"), ("mel", "left"), ("mer", "right")):
    x, y = S("M." + i)
    m(
        "meter",
        f"meter_{n}",
        (x, y),
        f'Level, {"master " if len(n) > 1 else "channel "}{n}',
        leds=dict(
            count=15, y0=f2(Y(855)), pitch=f2((Y(1182) - Y(855)) / 14), w=1.5, d=4.0, shape="round", colors=LC, columns=[f2(x)]
        ),
        sublabel="dB",
    )
# mixer display
x, y = SCR[1]
pl("screen_frame", "mixer.screen_frame", ph(x), ph(y), -5.0, parent="housing", on="screen")
P.put("screen_glass", "mixer.screen", (ph(x), ph(y)), "mixer", "Touch display", on="screen", h_seat=-4.0)
for i, t, x, y, lab, sub, c in (
    ("view", "VIEW", 164, 205, "WAVEFORM / MASTER VIDEO", "ALL VIDEO", None),
    ("deck_24", "2DECK/4DECK", 164, 307, None, "DISPLAY SW A/B", None),
    ("fx_single", "SINGLE", 997.5, 205, None, "SOUND COLOR FX", WHT),
    ("fx_multi", "MULTI", 997.5, 307, "SOUND COLOR FX", None, WHT),
):
    P.put(
        "key_screen",
        f"mixer.{i}",
        tuple(ph(f2(t_)) for t_ in PD["b"].true(*PD["b"].raw(x, y))),
        "mixer",
        t.capitalize(),
        on="screen",
        cap_text=t,
        label=lab,
        sublabel=sub,
        **(dict(light=c) if c else {}),
    )
# screws seen on the plates: none. Front
G = lambda v: drw(v, "G10", "front or rear view", 0.5)
P.put("jack_phones", "front.phones", (G(365.4), G(48.9)), "front", "Headphones 6.35 mm", face="front", label="PHONES")
P.put("jack_35", "front.phones_mini", (G(392.5), G(48.9)), "front", "Headphones 3.5 mm", face="front")
RY = dict(face="rear")


def rear(part, i, x, z, name, **k):
    P.put(part, f"rear.{i}", (G(x), G(z)), "rear", name, face="rear", face_y=41.2, **k)


rear("power_switch", "power", 107, 36, "Power switch")
rear("iec", "ac_in", 153.5, 36, "Mains inlet", label="AC IN")
rear("kensington", "lock", 206, 36, "Lock slot")
rear("combo", "mic_1", 256, 38, "Microphone 1", label="MIC 1")
rear("combo", "mic_2", 300, 38, "Microphone 2", label="MIC 2")
rear("gnd_post", "gnd_a", 342, 36.5, "Ground post", label="SIGNAL GND")
rear("gnd_post", "gnd_b", 602, 36.5, "Ground post", label="SIGNAL GND")
rear("usb_b", "usb_a", 370, 29, "USB A", label="USB A")
rear("usb_b", "usb_b", 575, 29, "USB B", label="USB B")
for c, xs in (("ch3", (404, 418)), ("ch4", (527, 541)), ("ch1", (452,)), ("ch2", (493,))):
    for n, x in enumerate(xs):
        for l, z in (("l", 43.5), ("r", 29.5)):
            rear(
                "rca",
                f'{c}_{("line" if (n == 0) == (c == "ch3") else "phono") if len(xs) > 1 else "cd"}_{l}',
                x,
                z,
                f"Input {c.upper()} {l.upper()}",
                label=c.upper(),
            )
for i, x in (("booth_l", 644), ("booth_r", 663)):
    rear("jack_635", i, x, 29.5, "Booth out " + i[-1].upper(), label="BOOTH OUT")
for i, x in (("master2_l", 700), ("master2_r", 714)):
    rear("rca", i, x, 29.5, "Master out 2 " + i[-1].upper(), label="MASTER OUT 2")
for i, x in (("master1_l", 756), ("master1_r", 782)):
    rear("xlr_out", i, x, 35, "Master out 1 " + i[-1].upper(), label="MASTER OUT 1")
for i, x in enumerate((86, 387, 557, 858)):
    P.place(
        "screw_rear",
        f"rear_screw_{i + 1}",
        G(x),
        41.2,
        est(20 if i in (0, 3) else 33, "seen on the rear picture", 3),
        parent="rear_sheet",
        face="rear",
    )
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prints.py")).read())
from quick import sockets

sockets(P)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
