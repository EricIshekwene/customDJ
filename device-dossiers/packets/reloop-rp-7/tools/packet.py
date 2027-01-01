"""Reloop RP-7 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
Heights below are written as z(h): h = mm above the printed top face, which lies HT above the desk."""

import os, sys, math, json

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("reloop-rp-7", raw=os.environ.get("RAW", "/home/user/raw/reloop-rp-7"), kit=KIT)
B = "photo/reloop_247563_Reloop_"
P.source(
    "MAN",
    "manual/Reloop-247563_Reloop_IM.pdf",
    page=4,
    title="Instruction manual: parts list and specifications (p.4-5), top and rear view (p.3), headshell template 1:1 (p.5)",
)
P.source("PAGE", url="https://www.reloop.com/reloop-rp-7", title="Maker product page", kind="page")
P.source(
    "TOP",
    B + "TP.jpg",
    title="Maker photo, straight from above, 1800 px, 4.54 px per mm. The file is stretched 2.0 % from top to bottom",
)
P.source("FRONT", B + "FR.jpg", title="Maker photo, high front view, 1800 px")
P.source("HERO", B + "PP.jpg", title="Maker photo, three-quarter view from the front right, 1800 px")
P.source("HERO2", B + "AB3.jpg", title="Maker photo, second three-quarter view from the front right, 1800 px")
P.source("LEFTQ", B + "AB2.jpg", title="Maker photo, three-quarter view from the front left, 1800 px")
P.source("CLOSE", B + "AB1.jpg", title="Maker photo, wide-angle view with record and headshell, 1800 px")
P.source("REAR", B + "BA.jpg", title="Maker photo, rear, 1800 px")
P.source("SIDE", B + "AB5.jpg", title="Maker photo, right end, arm raised about 2 mm, 1800 px")
P.source("LOW", B + "AB6.jpg", title="Maker photo, front from low down, arm raised about 3 mm, 1800 px")
P.source("CORNER", B + "AB4.jpg", title="Maker photo, front right corner from low down, strobe lamp lit, 1800 px")
P.source(
    "PLAT",
    "manual/Reloop-RP-7_Highlights-Overview.pdf",
    page=1,
    title="Maker overview sheet with large renders of platter and tonearm",
)
P.source(
    "WELL", "photo/reloop_248134_Reloop_AB9.png", title="Maker photo of the case 248134: the unit with the platter lifted off"
)
P.source(
    "SEAT",
    "photo/reloop_248134_Reloop_AB3.png",
    title="Maker photo of the case 248134: empty adapter seat and spindle without platter",
)
P.source("REAL1", "photo/digitaldjtips_rp7closeup.jpg", title="Review photo from above, unit switched on")
P.source("REAL2", "photo/digitaldjtips_rp7closeup_4cb42c.jpg", title="Review photo, unit switched on, needle light lit")
P.source("REAL3", "photo/turntablelab_reloop-rp7-7-direct-drive-dj-turntable2.jpg", title="Shop photo in use, 1800 px")
P.source("REAL4", "photo/reloop_248879_Reloop_AB5.png", title="Maker photo of the battle case: unit held in the hand")

ALL = "TOP+FRONT+HERO+HERO2+LEFTQ"
top = lambda v, how="read in the straight-on photo laid out in mm (camera solved, plane of the piece)", tol=0.25: photo(
    v, "TOP", how, tol
)
two = lambda v, how="solved photos: straight-on and three-quarter views together", tol=0.4: photo(v, ALL, how, tol)
sid = lambda v, how="right end photo, laid out in mm in the plane of the arm", tol=0.4: photo(v, "SIDE", how, tol)
low = lambda v, how="low front photo, laid out in mm", tol=0.4: photo(v, "LOW", how, tol)
rear = lambda v, how="rear photo, laid out in mm", tol=0.3: photo(v, "REAR", how, tol)
ov = lambda v, how="maker render of the platter from the side, scaled on its 215 mm", tol=0.3: photo(v, "PLAT", how, tol)
HT = 88.7
z = lambda h: round(HT + h, 3)
W, D = pub(350, "PAGE"), pub(270, "PAGE")
H = two(
    HT,
    "published total height 139 less 50.3 from the face to the pivot cap; feet measured in three low photos give 87.8 to 88.9",
    0.7,
)
CX, CY = two(141.95, "spindle tip and printed ring of the mat in six solved photos", 0.15), two(139.74, "the same", 0.15)
PX, PY = two(286.7, "middle of the pivot cap in five solved photos", 0.25), two(60.93, "the same", 0.25)
px, py, cx, cy = 286.7, 60.93, 141.95, 139.74
AX = 28.7  # middle of the arm tube above the face
FX, FY = 36.3, 36.6
FEET = [(FX, FY), (350 - FX, FY), (FX, 270 - FY), (350 - FX, 270 - FY)]
rad = lambda r, a, c=(px, py): [
    round(c[0] + r * math.sin(math.radians(a)), 2),
    round(c[1] - r * math.cos(math.radians(a)), 2),
]  # a: degrees from the rear edge, clockwise seen from above
rel = lambda r, a: [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
arc = lambda r, a0, a1, n=24: [rel(r, a0 + (a1 - a0) * k / n) for k in range(n + 1)]

sec = lambda r0, r1, a0, a1, n=14: arc(r1, a0, a1, n) + arc(r0, a1, a0, n)
P.identity = dict(
    brand="Reloop",
    model="RP-7",
    maker="Reloop (Global Distribution GmbH)",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=est(2025, "given by the list; maker pages carry no date", 1),
    status="on sale",
    naming='Show as "in the style of a compact 7 inch direct drive DJ turntable"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    two(24.9, "from the desk to the lower edge of the blocks over the feet", 0.8),
    corner_r=top(3.5, tol=0.5),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(139, "PAGE"), weight_kg=pub(5.7, "PAGE")),
    measured=dict(case_lower_edge_above_desk_mm=low(30.0, tol=0.8), overall_height_mm=two(139.0, "pivot cap", 0.7)),
    feet=dict(
        count=4,
        dia_mm=54.6,
        centres_mm=[dict(x=a, y=b) for a, b in FEET],
        diameter_mm=54.6,
        shape="round, bevelled at the top, thin pad below",
    ),
    engine=dict(
        body_color="#151516",
        face_color="#18181a",
        top_color="#18181a",
        legend_color="#c9c9ca",
        legend_dim_color="#9a9a9b",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="metal or ABS (est)",
        finish="fine leather-like grain, satin black",
        color="#18181a",
        src="HERO",
    ),
    dict(part="case", material="moulded ABS (est)", finish="smooth, satin black", color="#151516", src="CORNER"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned edges, black cone with raised metal dots",
        color="#b9b9bb",
        src="PLAT",
    ),
]
P.specs = dict(
    drive="direct drive",
    speeds="33 1/3, 45, 78 rpm",
    tempo_range_pct="+-8, +-16, +-35",
    starting_torque="2.5 kgf cm",
    platter_mm=215,
    tonearm="straight, static balance, height adjustable",
    effective_length_mm=164.5,
    overhang_mm=0,
    offset_deg=9.5,
    arm_height_range_mm=6,
    connector="SME",
    power_w=3,
    weight_kg=5.7,
    supplied="platter, EP adapter, slip mat, slip sheet, needle light, counterweight, RCA cable with ground wire, mains cable; no headshell and no cartridge",
)
P.io = [
    dict(panel="rear", what="PH/LN switch", count=1),
    dict(panel="rear", what="RCA output, red and white", count=1),
    dict(panel="rear", what="GND screw", count=1),
    dict(panel="rear", what="IEC C14 mains inlet", count=1),
]
P.check("pivot to spindle, solved without this number", math.hypot(px - cx, py - cy), 164.5, "MAN", 0.5)
P.check("platter diameter: lip found at radius 107.6 all round", 215.2, 215, "PAGE", 0.3)
P.check("height of the pivot cap: feet 87.8 to 88.9 (middle 88.35) and 49.9 above the face", 88.35 + 49.9, 139, "PAGE", 1)
P.check("tempo travel: printed scale from -8 to +8 (a 100 mm fader)", 100.1, 100, "TOP", 0.5)
P.check("strobe row of the biggest dots for 33 1/3 rpm under 60 Hz light (60 x 60 / 33.33 = 108)", 108, 108, "TOP", 0.1)
P.check("strobe rows against the printed +6.9 %: 108 / 101", 108 / 101, 1.069, "TOP", 0.3)

# ---- body ----------------------------------------------------------------------------------------------------------------
LOFT = [
    (-6.2, 0.5, 3.5),
    (-13, 0.65, 4.6),
    (-20, 0.9, 6.6),
    (-25, 1.05, 9.5),
    (-30, 1.2, 13.4),
    (-35, 1.5, 17.7),
    (-40, 1.8, 22.0),
    (-45, 2.1, 28.0),
    (-50, 2.5, 34.0),
]  # height, how far the wall stands in, corner radius
ROUND = [(-52, 2.75), (-54, 3.6), (-56, 5.3), (-57.6, 7.5), (-58.7, 10.5)]


def at(h):
    for (a, i, r), (b, j, s) in zip(LOFT, LOFT[1:]):
        if a >= h >= b:
            t = (a - h) / (a - b)
            return i + (j - i) * t, r + (s - r) * t


slabs, h, zc = [], -50.0, -63.8
while h < -6.21:
    n = min(h + 1.46, -6.2)
    (i0, r0), (i1, r1) = at(h), at(n)
    r = (r0 + r1) / 2
    slabs.append(
        dict(
            inset=[[round(i0, 3), 0], [round(i1, 3), round(n - h, 3)]],
            w=350,
            d=270,
            r=round(r + (i0 + i1) / 2, 2),
            at=[0, 0, round(h - zc, 3)],
        )
    )
    h = n
low_edge = dict(inset=[[i, round(q - zc, 3)] for q, i in ROUND[::-1]] + [[2.5, round(-50 - zc, 3)]], w=350, d=270, r=36.5)
BLOCK = [[0, 0], [27.0, 0], [27.6, 2.9], [28.4, 5.0], [30.1, 7.7], [31.6, 9.2], [33.0, 11.6], [34.0, 13.9], [0, 13.9]]
P.part(
    "case",
    "Case",
    "chassis",
    dict(
        w=photo(349.0, "LOW+SIDE", "wall 0.5 inside the edge of the top plate", 0.4),
        d=photo(269.0, "LOW+SIDE", "the same", 0.4),
        h=low(57.6, "from 24.9 to 82.5 above the desk", 0.8),
    ),
    dims=dict(
        loft_height_wall_inset_corner_radius=[list(q) for q in LOFT],
        loft_tol_mm=0.8,
        lower_edge_height_inset=[list(q) for q in ROUND],
        block_outline_radius_height=BLOCK,
        bay_w_top=rear(150.0),
        bay_w_bottom=rear(153.5),
        bay_top_below_face=rear(28.0),
        bay_depth=rear(
            30.0,
            "the mains screws are 40.0 and the RCA sockets 14.0 apart by standard; they appear 2.8 % smaller than on the wall",
            3,
        ),
        bay_corner_r=rear(3.5, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="24.9 above the desk",
        solids=[low_edge]
        + slabs
        + [dict(inset=[[1.7, 0], [1.7, 1.2]], w=350, d=270, r=5, at=[0, 0, 57.5], colour="#050505")]
        + [dict(rz=BLOCK, at=[a - 175, b - 135, 0]) for a, b in FEET]
        + [
            dict(box=[334, 254, 20], r=20, at=[0, 0, 50.0], cut=True),
            dict(box=[326, 215, 46], r=22, at=[0, 18.5, 14.0], cut=True),
            dict(xy=[[-76.6, -140], [78.5, -140], [75.0, -105], [-75.0, -105]], h=40, at=[0, 0, -4.2], cut=True),
        ],
        c="photo",
        src="LOW+SIDE",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="moulded ABS (est)",
    colour="#151516",
    finish="smooth satin black, a little glossier than the top plate",
    detail=[
        "The four walls are nearly flat: they stand 0.5 inside the top plate and lean in by 2 mm down to 38.7 above the desk, then round off (radius about 8) to the flat underside at 30.0.",
        "The corners are sharp at the top (radius 3.5) and open like a fan into round blocks of radius 34 over the feet. Build this as one smooth loft through the table loft_height_wall_inset_corner_radius; the steps of the draft shape are only slices of it.",
        "Below the walls each corner runs on as a round block that narrows from radius 34 to 27.",
        "A dark gap 1.1 mm high runs round under the top plate.",
        "The rear wall has a bay 150 wide and 30 deep, open below, with the sockets at its end.",
    ],
    refs=[
        ("LOW", "outline of the front, blocks over the feet"),
        ("SIDE", "outline of the right end"),
        ("CORNER", "how the corner fans out"),
        ("REAR", "the bay with the sockets"),
        ("HERO", "walls seen from above"),
    ],
    build=[
        "Loft the rounded rectangles of the table.",
        "Add the round lower edge and the four blocks, blend them.",
        "Cut the bay from the rear and hollow the inside.",
    ],
    unknown=["wall thickness and ribs inside (no picture)", "true shape where the blocks run into the flat underside"],
)
P.part(
    "top_cover",
    "Top plate",
    "plate",
    dict(w=W, d=D, h=photo(5.1, "LOW+SIDE+REAR", "edge seen from three sides", 0.3)),
    dims=dict(
        corner_r=top(3.5, tol=0.5),
        edge_round=low(1.2, tol=0.3),
        platter_opening_dia=top(221.4),
        platter_opening_step_dia=top(218.6, "inner edge of the fine step"),
        true_sheet=est(2.0, "usual wall; the 5.1 is the skirt that is seen", 0.8),
    ),
    look=dict(type="plate"),
    material="metal or ABS (est)",
    colour="#18181a",
    finish="fine leather-like grain, satin; printing light grey",
    refs=[
        ("TOP", "outline and every opening"),
        ("LOW", "edge from the front"),
        ("HERO", "grain and rounded edge"),
        ("WELL", "openings without the platter"),
    ],
    build=[
        "Plate with a 1.2 mm rounded top edge and a skirt 5.1 high.",
        "Cut one opening for every control from assembly.json; the opening for the tonearm has the outline given in arm_well.",
    ],
    unknown=["sheet thickness"],
)
P.part(
    "under_tray",
    "Bottom tray",
    "chassis",
    dict(
        w=photo(212.0, "LOW+REAR", "upper edge", 2),
        d=sid(143.0, "upper edge", 2),
        h=photo(6.6, "LOW+SIDE+REAR", "from 23.4 to 30.0", 1),
    ),
    dims=dict(bottom_w=photo(202.2, "LOW+REAR", tol=2), bottom_d=sid(137.2, tol=2)),
    profile=dict(
        kind="solids", solids=[dict(inset=[[4.9, 0], [4.3, 0.5], [0, 6.6]], w=212, d=143, r=4)], c="photo", src="LOW+SIDE", tol=1
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#171718",
    finish="matt black",
    detail=["A flat tray with slanting ends hangs under the case and carries motor and electronics."],
    refs=[
        ("LOW", "slanting ends between the feet"),
        ("SIDE", "its length"),
        ("REAR", "its rear edge under the bay"),
        ("CORNER", "tray seen from the corner"),
    ],
    build=["Tray with slanting sides."],
    unknown=["its underside: screws, vents and rating label (no picture from below)"],
)
P.part(
    "under_cap",
    "Round cap under the tray",
    "foot",
    dict(dia=photo(15.8, "LOW+REAR+SIDE", tol=0.6), h=photo(2.3, "LOW+REAR+SIDE", "lower face at 21.1 above the desk", 0.8)),
    look=dict(type="foot"),
    profile=dict(
        kind="solids", solids=[dict(rz=[[0, 0], [7.4, 0], [7.9, 0.5], [7.9, 2.3], [0, 2.3]])], c="photo", src="LOW", tol=0.5
    ),
    material="rubber or plastic (est)",
    colour="#1c1c1d",
    finish="satin",
    refs=[("LOW", "two of them"), ("REAR", "two of them"), ("SIDE", "both along the depth")],
    build=["Flat disc."],
    unknown=["its underside"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=photo(54.6, "LOW+SIDE+REAR", "six outlines in three photos", 0.4), h=low(20.6, "from 1.5 to 22.1", 0.6)),
    dims=dict(top_dia=low(47.5, tol=0.8), bevel_from=low(18.5, "above the desk", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [26.9, 0], [27.3, 0.4], [27.3, 16.8], [27.0, 17.2], [23.75, 20.4], [23.0, 20.6], [0, 20.6]],
        c="photo",
        src="LOW+SIDE",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="plastic or painted metal (est)",
    colour="#1d1d1e",
    finish="satin black",
    detail=["Straight side, wide bevel at the top."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("LOW", "outline"), ("SIDE", "outline from the end"), ("CORNER", "bevel"), ("REAR", "rear pair")],
    build=["Revolve the profile."],
    unknown=["whether it can be turned to level the unit"],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=low(36.0, tol=2), h=low(3.4, "from 21.9 to 25.3", 0.6)),
    profile=dict(kind="revolve", rz=[[0, 0], [18.0, 0], [14.8, 2.6], [14.8, 3.4], [0, 3.4]], c="photo", src="LOW", tol=1),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0b0b0c",
    finish="matt black",
    refs=[("LOW", "dark cone in the gap"), ("REAR", "the same")],
    build=["Short cone between foot and block."],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=low(50.6), h=low(1.5, tol=0.3)),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("LOW", "thin step under the foot"), ("SIDE", "the same")],
    build=["Flat disc."],
)

# ---- rear bay ------------------------------------------------------------------------------------------------------------
BAYY = 30.0
P.part(
    "rear_panel",
    "Socket panel",
    "plate",
    dict(w=rear(153.0), d=rear(25.6, "from 34.8 to 60.4 above the desk", 0.6), h=est(1.6, "usual sheet", 0.6)),
    dims=dict(sunk=rear(30.0, "behind the rear wall", 3), corner_r=rear(3.5, tol=0.8)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[-76.5, 12.8], [-75.3, -9.5], [-72.0, -12.8], [72.0, -12.8], [75.3, -9.5], [76.5, 12.8]], h=1.6)],
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#222223",
    finish="fine grain, black; light grey fields with dark letters",
    printed=["PH / LN", "R", "L", "VINYL OUT", "GND", "AC IN~100-240V"],
    refs=[("REAR", "panel, sockets and fields"), ("SEAT", "the empty bay beside the wall")],
    build=["Sheet at the end of the bay."],
    unknown=["sheet thickness"],
)
P.part(
    "bay_lip",
    "Lower edge of the socket bay",
    "plate",
    dict(w=rear(153.0), d=rear(8.0, "depth not visible", 3), h=rear(3.2, tol=0.5)),
    look=dict(type="plate"),
    material="as the case",
    colour="#1b1b1c",
    finish="satin black",
    refs=[("REAR", "lighter band between the panel and the tray")],
    build=["Plain bar under the socket panel."],
    unknown=["its depth"],
)
P.part(
    "phono_switch",
    "PH/LN switch",
    "switch",
    dict(w=rear(6.1), hgt=rear(2.9), protrude=est(0.8, "knob level with the sheet or a little outside", 0.5)),
    dims=dict(knob_w=est(2.2, "usual slide switch", 0.5), travel=est(2.0, "usual slide switch", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.1, 2.9, 0.4], colour="#050505"), dict(box=[2.4, 2.5, 0.8], at=[1.4, 0, 0], colour="#303032")],
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#303032",
    finish="black, ribbed knob",
    motion=dict(kind="slide", axis="x", travel_mm=est(2.0, "usual slide switch", 0.5), positions=["PH", "LN"]),
    refs=[("REAR", "opening and ribbed knob"), ("MAN", "number 19 in the list")],
    build=["Dark opening, small ribbed knob."],
    unknown=["which end is PH"],
)
for q_, n_, c_ in (("rca_r", "red", "#c8202a"), ("rca_l", "white", "#e9e9e9")):
    P.part(
        q_,
        "RCA socket, " + n_,
        "socket",
        dict(dia=rear(11.9), protrude=est(9.0, "usual RCA socket", 1)),
        dims=dict(ring_dia=rear(11.9), insulator_dia=rear(6.8), hole_dia=rear(3.2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=[[0, 0], [5.95, 0], [5.95, 0.8], [5.6, 1.2], [0, 1.2]], colour="#cfcfd2"),
                dict(
                    rz=[[0, 1.2], [4.9, 1.2], [4.15, 1.9], [4.15, 9.0], [3.5, 9.0], [3.5, 3.0], [0, 3.0]],
                    colour="#c89f63",
                    metal=True,
                ),
                dict(rz=[[1.6, 3.0], [3.45, 3.0], [3.45, 8.6], [1.6, 8.6], [1.6, 3.0]], colour=c_),
                dict(cyl=[3.2, 0.1], at=[0, 0, 3.05], colour="#0a0a0a"),
            ],
            c="photo",
            src="REAR",
            tol=0.5,
        ),
        look=dict(type="socket", style="rca"),
        material="light grey washer, gilt sleeve, " + n_ + " insulator",
        colour="#c8c8c8",
        finish="plated",
        standard="rca-female",
        refs=[("REAR", "ring, sleeve and coloured insulator"), ("PAGE", "gold plated RCA")],
        build=["Use the shared RCA socket with a light washer 11.9 wide round the gilt sleeve."],
    )
P.part(
    "gnd_screw",
    "GND screw",
    "terminal",
    dict(dia=rear(8.0), protrude=est(7.0, "usual thumb screw", 1.5)),
    dims=dict(slot_w=rear(1.7, tol=0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.0, 3.0]),
            dict(cyl=[8.0, 4.0], at=[0, 0, 3.0], bevel=0.5),
            dict(box=[9, 1.7, 2], at=[0, 0, 5.6], turn=60, cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    look=dict(type="terminal", style="ground"),
    material="plated steel",
    colour="#d8d8d8",
    finish="bright",
    refs=[("REAR", "slotted round head"), ("MAN", "number 21 in the list")],
    build=["Slotted thumb screw."],
)
IEC = [[-15.15, -8.4], [-12.6, -10.9], [12.6, -10.9], [15.15, -8.4], [15.15, 8.4], [12.6, 10.9], [-12.6, 10.9], [-15.15, 8.4]]
P.part(
    "ac_inlet",
    "Mains inlet",
    "socket",
    dict(w=rear(50.0, "flange with both ears", 0.8), hgt=rear(21.8), protrude=rear(3.0, "frame before the panel", 1)),
    dims=dict(
        opening_w=rear(24.8),
        opening_h=rear(16.7),
        screw_pitch=pub(40.0, "REAR", "standard distance; used to find the depth of the bay"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-25, -2.6],
                    [-23.2, -4.6],
                    [-15, -10.0],
                    [15, -10.0],
                    [23.2, -4.6],
                    [25, -2.6],
                    [25, 2.6],
                    [23.2, 4.6],
                    [15, 10.0],
                    [-15, 10.0],
                    [-23.2, 4.6],
                    [-25, 2.6],
                ],
                h=2.0,
            ),
            dict(xy=IEC, h=3.0),
            dict(
                xy=[[-12.4, -7.3], [-10.8, -8.8], [10.8, -8.8], [12.4, -7.3], [12.4, 2.9], [7.0, 7.9], [-7.0, 7.9], [-12.4, 2.9]],
                h=12,
                at=[0, 0, 0.4],
                cut=True,
            ),
        ]
        + [
            dict(box=[2.0, 4.0, 1.2], at=[a, b, 0.4], colour="#d9d9da", metal=True)
            for a, b in ((-7.0, -3.2), (7.0, -3.2), (0, 1.6))
        ],
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#161617",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("REAR", "frame, opening, three pins"), ("MAN", "number 20 in the list")],
    detail=["Three pins, the earth pin below; the figures inside the opening stand on their head."],
    build=[
        "Use the shared IEC C14 inlet with side screws; the opening goes about 12 deep behind the sheet, the pins end near the face (usual inlet)."
    ],
)
P.part(
    "panel_screw",
    "Black screw",
    "screw",
    dict(dia=rear(5.8), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=rear(3.0, tol=0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#161617",
    finish="black",
    refs=[("REAR", "five heads with a cross recess")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
P.part(
    "platter_well",
    "Well under the platter",
    "chassis",
    dict(dia=top(221.4), h=photo(11.0, "WELL", "far wall seen over the edge", 2)),
    dims=dict(
        raised_disc_dia=photo(112, "WELL", tol=4),
        hole_dia=photo(34.6, "WELL", tol=2),
        hub_dia=photo(15.4, "WELL", tol=1),
        screw_circle_r=photo(69, "WELL", tol=3),
        screws=8,
        opening_dia=top(221.4),
    ),
    profile=dict(
        kind="solids",
        base="11.0 below the top face",
        solids=[
            dict(rz=[[0, 0], [110.6, 0], [110.6, 10.4], [109.3, 10.4], [109.3, 1.0], [0, 1.0]]),
            dict(rz=[[99, 1.0], [103, 1.0], [103, 2.2], [99, 2.2], [99, 1.0]]),
            dict(rz=[[17.3, 1.0], [56, 1.0], [52, 3.5], [17.3, 3.5], [17.3, 1.0]]),
            dict(cyl=[34.4, 0.1], at=[0, 0, 1.0], colour="#020202"),
            dict(cyl=[15.4, 10.5], at=[0, 0, 1.0], colour="#a99a72", metal=True),
        ]
        + [dict(cyl=[6.0, 2.0], at=[*rel(69, 22.5 + 45 * k), 1.0], colour="#242425") for k in range(8)],
        c="photo",
        src="WELL",
        tol=3,
    ),
    look=dict(type="chassis"),
    material="as the case",
    colour="#131314",
    finish="satin black",
    detail=["Only seen with the platter lifted off: raised round disc over the motor, hole with the bright hub, eight screws."],
    refs=[("WELL", "the open well"), ("SEAT", "hub and spindle")],
    build=["Revolve the outline; hub on the motor shaft."],
    unknown=["exact steps of the floor", "magnet or drive pins"],
)
CONE = lambda r: 7.7 + (106.5 - r) * math.tan(math.radians(30)) - 0.5
ROWS = [
    (93.85, 101, 2.45, 2.5, 2.1),
    (96.95, 104, 1.42, 2.5, 2.1),
    (100.35, 108, 0.03, 3.4, 3.0),
    (103.8, 112, 2.18, 2.5, 2.1),
]  # radius at the foot of the stud
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(215, "PAGE"), h=photo(17.6, "PLAT+REAR", "from 5.8 below to 11.8 above the top face", 0.5)),
    dims=dict(
        lip_h=ov(6.4),
        lip_above_face=rear(1.3),
        cone_angle_deg=ov(29.5, tol=1),
        cone_top_dia=top(178.0),
        top_edge_dia=top(173.0, "inner edge of the bright band"),
        dot_rows=4,
        dot_rise=ov(0.5, tol=0.2),
    ),
    profile=dict(
        kind="solids",
        base="5.8 below the top face",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [105.6, 0],
                    [107.2, 0.8],
                    [107.5, 1.2],
                    [107.5, 6.6],
                    [107.0, 7.1],
                    [106.3, 7.3],
                    [88.9, 17.2],
                    [88.3, 17.6],
                    [0, 17.6],
                ]
            ),
            dict(rz=[[89.9, 16.35], [105.9, 7.3], [105.9, 7.62], [89.9, 16.85], [89.9, 16.35]], colour="#0e0e0f"),
        ],
        dots=[
            dict(r=r, z=round(7.62 + (105.9 - r) * 0.577, 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.5, lean_deg=30)
            for r, n, ph, b, t in ROWS
        ],
        c="photo",
        src="PLAT+TOP",
        tol=0.4,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#b9b9bb",
    finish="bright brushed lip and shoulder; the 30 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of dots, counted from the spindle: 101, 104, 108 (bigger dots) and 112. They read +6.9, +3.8, 0 and -3.4 % as printed beside the platter.",
        "The lip lies in the opening of the top plate; only 1.3 mm of it stand above the face.",
        "The counts were tested on three more photos: with one turn of the platter all four rows fall on their dots within 0.04 to 0.12 degrees (chance would give 0.2). In a fourth photo, the one from the front left, the test was not clear.",
        "first_deg counts from the rear edge, clockwise seen from above; it is where the dots stood in the straight-on photo.",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("TOP", "425 dots from above"),
        ("PLAT", "outline, lip and dots from the side"),
        ("REAR", "height above the top face"),
        ("PAGE", "die-cast aluminium, 215 mm"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 425 studs from dots."],
    unknown=["underside"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=top(172.8), h=rear(1.8, "from 11.8 to 13.6 above the face", 0.3)),
    dims=dict(
        ring_dia=top(158.4, "middle of the printed ring; 158.7 in six photos", 0.3),
        ring_w=top(2.4),
        hole_dia=est(7.4, "fits the spindle", 0.4),
    ),
    look=dict(type="platter"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [86.4, 0], [86.4, 1.8], [0, 1.8]]),
            dict(rz=[[78.0, 1.7], [80.4, 1.7], [80.4, 1.84], [78.0, 1.84], [78.0, 1.7]], colour="#a8a8a8"),
        ],
        c="photo",
        src="TOP+REAR",
        tol=0.3,
    ),
    material="felt",
    colour="#1f1f20",
    finish="woven felt, black",
    refs=[("TOP", "mat with its ring"), ("REAR", "thickness"), ("FRONT", "the same")],
    build=["Flat disc.", "One printed ring; maker name and model name stay blank."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=photo(7.0, "LOW+SIDE+REAR", tol=0.2), h=two(12.4, "from the mat to the tip at 25.9 above the face", 0.3)),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.5, 0], [3.5, 8.0], [1.1, 11.8], [0.6, 12.3], [0, 12.4]],
        c="photo",
        src="LOW+SIDE",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c8c8ca",
    finish="polished",
    refs=[("LOW", "outline"), ("SIDE", "outline"), ("SEAT", "without the platter")],
    build=["Revolve the profile."],
)

# ---- power, start and speed ----------------------------------------------------------------------------------------------
P.part(
    "power_body",
    "POWER knob",
    "knob",
    dict(dia=two(31.0, "at the foot; 28.7 at the top", 0.5), h=two(20.2, "printed letters in five solved photos", 0.4)),
    dims=dict(
        top_dia=top(28.7),
        cap_dia=top(26.6),
        notch_depth=low(4.3),
        notch_chord_x=top(-10.8, "from the middle", 0.5),
        opening_dia=top(31.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [15.5, 0], [14.4, 19.8], [14.1, 20.2], [13.4, 20.2], [13.4, 19.6], [0, 19.6]]),
            dict(box=[8, 34, 10], at=[-14.9, 0, 15.9], cut=True),
            dict(xy=sec(12.0, 18, 32, 103), h=13.3, at=[0, 0, -1], cut=True),
        ],
        c="photo",
        src=ALL,
        tol=0.5,
    ),
    look=dict(type="power_switch_knob", style="plain"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black",
    detail=[
        "The far left of the sleeve is cut down 4.3 mm, so that the ribbed edge of the turning cap can be gripped.",
        "Toward the platter the wall is cut away up to 12.3 above the face: there sits the red strobe lamp.",
    ],
    refs=[
        ("TOP", "plan"),
        ("LOW", "outline, cut and window"),
        ("REAR", "window from behind"),
        ("CLOSE", "cut on the left with the ribs"),
    ],
    build=["Revolve the profile, cut the notch on the left and the window."],
)
P.part(
    "power_cap",
    "POWER knob, turning cap",
    "knob",
    dict(dia=top(26.6), h=two(20.25, tol=0.4)),
    dims=dict(ribs=est(110, "fine teeth, too small to count surely", 20)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 14.0], [13.3, 14.0], [13.3, 19.9], [12.9, 20.3], [0, 20.3]])],
        c="photo",
        src="TOP+CLOSE",
        tol=0.4,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#262627",
    finish="satin dark grey, fine ribs round the edge",
    printed=["OFF", "ON", "POWER", "arc with two arrow heads and a mark in the middle"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc between OFF and ON", 25)),
    refs=[("TOP", "printing and ribs"), ("CLOSE", "ribs in the cut")],
    build=["Revolve the profile, rib the edge."],
)
P.part(
    "strobe_window",
    "Strobe lamp",
    "lamp",
    dict(w=two(13.0, tol=1), d=two(14.0, tol=1.5), h=low(12.2)),
    dims=dict(
        radius=photo(12.6, "LOW+REAR", tol=0.6),
        from_deg=rear(32, "degrees from the rear edge, clockwise", 5),
        to_deg=two(103, "the same", 5),
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=sec(11.6, 12.6, 33, 102), h=12.2, glow=1.0)], c="photo", src="LOW+REAR+FRONT", tol=0.8
    ),
    look=dict(type="strobe_light"),
    light=dict(
        colour="#ff2a22",
        off_colour="#6f6f70",
        where="grey when off (rear photo); on: the whole window glows and lights the dots beside it",
    ),
    material="clear red plastic",
    colour="#e02020",
    finish="gloss",
    refs=[("CORNER", "lit window"), ("LOW", "red edge"), ("REAL1", "red light on the dots"), ("REAR", "window seen from behind")],
    build=["Curved red window in the cut of the knob."],
)
P.part(
    "start_frame",
    "Frame of START/STOP",
    "bezel",
    dict(w=top(44.0), d=top(33.2), h=low(0.9, "above the face", 0.3)),
    dims=dict(opening_w=top(40.2), opening_d=top(29.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-22, -16.6], [22, -16.6], [22, 16.6], [-22, 16.6]],
                holes=[[[-20.1, -14.9], [20.1, -14.9], [20.1, 14.9], [-20.1, 14.9]]],
                h=0.9,
            )
        ],
        c="photo",
        src="TOP+LOW",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    refs=[("TOP", "bright edges"), ("LOW", "step beside the key"), ("LEFTQ", "at an angle")],
    build=["Flat frame round the key."],
)
P.part(
    "start_key",
    "START/STOP key",
    "button",
    dict(w=top(39.4), d=top(28.8), h=two(2.1, "edges in the front and in the straight-on photo; 2.3 in the low photo", 0.4)),
    dims=dict(edge_bevel=top(0.5)),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[dict(inset=[[0, 0], [0, 3.1], [0.5, 3.6]], w=39.4, d=28.8, r=0.4)],
        c="photo",
        src="TOP+FRONT",
        tol=0.4,
    ),
    look=dict(type="button", style="large"),
    material="plastic",
    colour="#2a2a2b",
    finish="satin dark grey",
    printed=["START/STOP"],
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
    refs=[("TOP", "plan"), ("FRONT", "front face"), ("LEFTQ", "corner"), ("REAL2", "real unit")],
    build=["Flat rectangular key."],
)
P.part(
    "speed_frame",
    "Frame of the speed keys",
    "bezel",
    dict(w=top(49.3), d=top(8.9), h=low(0.5, "above the face", 0.3)),
    dims=dict(opening_w=top(46.4), opening_d=top(6.0), web_w=top(2.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-24.65, -4.45], [24.65, -4.45], [24.65, 4.45], [-24.65, 4.45]],
                holes=[
                    [[-23.4, -3.1], [-1.4, -3.1], [-1.4, 2.8], [-23.4, 2.8]],
                    [[0.5, -3.1], [22.8, -3.1], [22.8, 2.8], [0.5, 2.8]],
                ],
                h=0.5,
            )
        ],
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    refs=[("TOP", "frame with two keys"), ("CLOSE", "at an angle"), ("FRONT", "bright front edge")],
    build=["Flat frame with two openings."],
)
P.part(
    "speed_key",
    "Speed key",
    "button",
    dict(w=top(21.6), d=top(5.5), h=two(1.0, "front edge 0.8, printed figure 1.6", 0.5)),
    dims=dict(window_w=top(4.3), window_d=top(1.5), window_x=top(7.2, "middle of the window from the middle of the key")),
    profile=dict(
        kind="solids",
        base="1.5 below the top face",
        solids=[
            dict(inset=[[0, 0], [0, 2.2], [0.3, 2.5]], w=21.6, d=5.5, r=0.3),
            dict(box=[4.3, 1.5, 0.1], r=0.2, at=[7.2, 0.4, 2.46], colour="#ff2a1e", glow=1.0),
        ],
        c="photo",
        src="TOP+FRONT",
        tol=0.3,
    ),
    look=dict(type="button", style="slim"),
    material="plastic",
    colour="#262627",
    finish="satin dark grey",
    light=dict(colour="#ff2a1e", where="small window at the right end; both light for 78"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("TOP", "plan"), ("CLOSE", "window outlines"), ("REAL1", "red light on 33"), ("REAL2", "both keys")],
    build=["Flat key with a red window."],
)

# ---- needle light, reset, tempo ------------------------------------------------------------------------------------------
P.part(
    "light_socket",
    "Socket of the needle light",
    "ring",
    dict(dia=top(14.8), h=est(3.0, "most of it is inside", 1)),
    dims=dict(opening_dia=top(14.8), hole_dia=top(11.6)),
    profile=dict(
        kind="revolve",
        base="2.6 below the top face",
        rz=[[5.8, 0], [7.4, 0], [7.4, 2.6], [7.0, 3.0], [6.1, 2.8], [5.8, 2.4], [5.8, 0]],
        c="photo",
        src="TOP+FRONT",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="metal",
    colour="#2c2c2e",
    finish="black, bright edge",
    refs=[("TOP", "two circles"), ("FRONT", "bright rings round the post")],
    build=["Ring let into the plate."],
)
P.part(
    "stylus_light",
    "Needle light",
    "lamp",
    dict(dia=photo(11.2, "LOW+SIDE+REAR", tol=0.2), h=two(29.5, tol=0.3)),
    dims=dict(
        top_bevel=top(0.6),
        window_w=rear(4.4, "along the curve", 0.5),
        window_top_below_top=rear(1.6, tol=0.4),
        window_len=rear(12.2, tol=0.8),
        window_turned_deg=rear(-28.6, "from the rear edge; read 27, exactly toward the spindle is 28.6", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.2, 29.5], bevel=0.5),
            dict(xy=sec(4.6, 7, -51.6, -5.6), h=12.2, at=[0, 0, 15.7], cut=True),
            dict(xy=sec(4.3, 4.7, -50, -7), h=12.0, at=[0, 0, 15.8], colour="#cdd4e6", glow=0.35),
            dict(cyl=[9.2, 0.06], at=[0, 0, 29.48], colour="#8f8f91", metal=True),
        ],
        c="photo",
        src="LOW+REAR+TOP",
        tol=0.3,
    ),
    look=dict(type="target_light"),
    light=dict(colour="#dfe6ff", where="cold white light from a window high on the rear side"),
    material="metal",
    colour="#1c1c1e",
    finish="glossy black, spun top",
    detail=["The window has round ends and lies in a shallow slot; dark when the lamp is off."],
    motion=dict(kind="rotate", axis="z", range_deg=360, removable=True),
    refs=[("LOW", "outline"), ("REAR", "window with rounded top"), ("TOP", "spun top"), ("REAL2", "lit")],
    build=["Black post with a spun top and one window.", "It pulls out of its socket and turns all round."],
    unknown=["plug below"],
)
P.part(
    "reset_ring",
    "Ring of RESET",
    "ring",
    dict(dia=top(18.7), h=est(3.2, "dished ring", 1)),
    dims=dict(opening_dia=top(18.7), funnel_dia=top(14.2), hole_dia=top(9.2)),
    profile=dict(
        kind="revolve",
        base="3.1 below the top face",
        rz=[[4.6, 0], [9.35, 0], [9.35, 2.9], [9.0, 3.2], [7.4, 3.0], [6.6, 2.3], [4.6, 1.3], [4.6, 0]],
        c="photo",
        src="TOP+HERO2",
        tol=0.5,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("TOP", "three circles"), ("HERO2", "dished ring"), ("FRONT", "the same")],
    build=["Dished ring."],
)
P.part(
    "round_key",
    "Round key",
    "button",
    dict(dia=top(8.6), h=two(0.6, tol=0.6)),
    dims=dict(opening_dia=top(9.0)),
    profile=dict(
        kind="solids",
        base="2.5 below the top of its seat",
        solids=[dict(rz=[[0, 0], [4.3, 0], [4.3, 2.0], [3.9, 2.5], [0, 2.4]])],
        c="photo",
        src="TOP+HERO2",
        tol=0.5,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#222223",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("TOP", "circle"), ("HERO2", "dark gap round it"), ("LEFTQ", "at an angle")],
    build=["Round key with a soft edge."],
)
P.part(
    "range_ring",
    "Ring of the pitch range key",
    "ring",
    dict(dia=top(12.0), h=est(1.4, "low collar", 0.6)),
    dims=dict(opening_dia=top(12.0), hole_dia=top(9.2)),
    profile=dict(
        kind="revolve",
        base="1.0 below the top face",
        rz=[[4.6, 0], [6.0, 0], [6.0, 1.1], [5.7, 1.4], [4.8, 1.3], [4.6, 1.1], [4.6, 0]],
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    refs=[("TOP", "two circles"), ("HERO2", "low collar")],
    build=["Low ring."],
)
P.part(
    "tempo_plate",
    "Pitch fader field",
    "plate",
    dict(w=top(31.7), d=top(125.0), h=est(3.5, "field with its sunk floor", 1)),
    dims=dict(
        opening_w=top(31.8),
        opening_d=top(125.1),
        scale_strip_w=top(9.0),
        floor_below_face=two(2.6, "slot edge in two photos: 2.4 and 2.8", 0.4),
        slot_w=top(2.8),
        slot_len=top(110.3),
        frame_w=top(1.3),
    ),
    profile=dict(
        kind="solids",
        base="3.6 below the top face",
        solids=[
            dict(
                xy=[[-15.85, -62.5], [15.85, -62.5], [15.85, 62.5], [-15.85, 62.5]],
                holes=[[[-14.55, -61.2], [14.15, -61.2], [14.15, 61.1], [-14.55, 61.1]]],
                h=3.7,
            ),
            dict(xy=[[-14.55, -61.2], [-5.45, -61.2], [-5.45, 61.1], [-14.55, 61.1]], h=3.5, colour="#1a1a1b"),
            dict(
                xy=[[-5.45, -61.2], [14.15, -61.2], [14.15, 61.1], [-5.45, 61.1]],
                holes=[[[3.55, -54.9], [6.35, -54.9], [6.35, 55.4], [3.55, 55.4]]],
                h=1.0,
                colour="#131314",
            ),
        ],
        c="photo",
        src="TOP+HERO2",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="plastic",
    colour="#19191a",
    finish="satin black, printing light grey",
    detail=[
        "On the left a strip level with the top plate carries the scale and the zero light; right of it the floor lies 2.6 lower and has the slot."
    ],
    refs=[("TOP", "plan and scale"), ("HERO2", "sunk floor"), ("HERO", "the same")],
    build=["Frame, scale strip and sunk floor with the slot."],
)
NAR = [
    [-10.15, -2.4],
    [10.15, -2.4],
    [10.15, -0.6],
    [8.0, 0.1],
    [6.0, 1.6],
    [4.7, 3.8],
    [4.0, 6.4],
    [3.85, 7.2],
    [-3.85, 7.2],
    [-4.0, 6.4],
    [-4.7, 3.8],
    [-6.0, 1.6],
    [-8.0, 0.1],
    [-10.15, -0.6],
]
P.part(
    "tempo_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=top(17.4),
            d=top(20.3),
            h=two(7.2, "white line in two photos", 0.5),
            color="#1b1b1c",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    dims=dict(ridge_w=top(15.8), ridge_d=top(7.7), line_d=top(1.0), base_below_face=two(2.4, tol=0.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[-8.7, -2.4], [8.7, -2.4], [8.7, -0.4], [7.9, 7.2], [-7.9, 7.2], [-8.7, -0.4]],
                d=30,
                within=dict(pts=NAR, d=40, turn=90),
            ),
            dict(box=[15.8, 1.0, 0.08], at=[0, -0.5, 7.18], colour="#f2f2f2"),
        ],
        c="photo",
        src="TOP+HERO2",
        tol=0.5,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, white line across the ridge",
    motion=dict(kind="slide", axis="y", travel_mm=top(100.1, "printed scale from -8 to +8")),
    refs=[("TOP", "plan"), ("HERO2", "hollow flank toward the player"), ("HERO", "the same")],
    build=["Side outline with hollow flanks, 17.4 wide.", "White line 1.0 wide over the ridge."],
)
P.part(
    "zero_light",
    "Zero light",
    "led",
    dict(w=top(5.6), d=top(1.9), h=est(0.15, "flush window", 0.15)),
    look=dict(type="led"),
    light=dict(colour="#3dff3a", where="window at the 0 of the scale"),
    material="clear plastic",
    colour="#2f7a62",
    finish="gloss",
    refs=[("TOP", "dark green window"), ("REAL1", "bright green when lit")],
    build=["Small rectangular window."],
)
P.part(
    "ep_seat",
    "Seat of the EP adapter",
    "ring",
    dict(dia=top(44.4), h=photo(13.0, "SEAT", "far wall of the empty seat", 3)),
    dims=dict(opening_dia=top(44.4), step_dia=top(41.2)),
    profile=dict(
        kind="revolve",
        base="13.0 below the top face",
        rz=[[0, 0], [22.2, 0], [22.2, 12.9], [21.9, 13.05], [20.6, 12.6], [20.3, 12.0], [19.6, 0.5], [0, 0.5]],
        c="photo",
        src="SEAT+TOP",
        tol=2,
    ),
    look=dict(type="ring"),
    material="as the top plate",
    colour="#131314",
    finish="satin black, bright rim",
    refs=[("SEAT", "empty seat"), ("TOP", "two circles"), ("LEFTQ", "rim")],
    build=["Round well with a rolled rim."],
)
P.part(
    "ep_adaptor",
    "EP record adapter",
    "other",
    dict(dia=two(38.0, "bright disc", 0.4), h=est(6.0, "usual height of a metal adapter", 2)),
    dims=dict(hole_dia=top(7.4), top_below_face=two(0.9, tol=0.4)),
    profile=dict(
        kind="revolve",
        base="6.9 below the top face",
        rz=[[3.7, 0], [19.0, 0], [19.0, 5.4], [18.5, 6.0], [4.0, 6.0], [3.7, 5.7], [3.7, 0]],
        c="photo",
        src="TOP+FRONT",
        tol=0.5,
    ),
    look=dict(type="ep_adaptor"),
    material="aluminium",
    colour="#a9a9ab",
    finish="spun metal",
    refs=[("TOP", "spun disc"), ("FRONT", "sunk in its seat"), ("SEAT", "the same part laid out")],
    build=["Turned disc with a hole; it lies loose in its seat."],
    unknown=["its full height"],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
RO, RI, A0, A1 = 57.9, 48.0, 220.0, 261.0  # the well: wide circle, narrow circle beside the platter, and where it changes


def well(ro, ri):
    P0 = arc(ro, A1 + 4, 360 + A0 - 4, 90)
    return P0 + arc(ro - 4, A0 - 1, A0 - 0.2, 2) + arc(ri, A0 + 1.5, A1 - 1.5, 16) + arc(ro - 4, A1 + 0.2, A1 + 1, 2)


WELL = well(RO, RI)
P.part(
    "arm_well",
    "Well round the tonearm",
    "chassis",
    dict(dia=top(115.8), h=est(5.0, "dark floor under the ring, no depth could be read", 2)),
    dims=dict(
        opening_dia=115.8,
        opening_outline=WELL,
        wide_radius=top(57.9, tol=0.5),
        narrow_radius=top(48.0, tol=0.5),
        narrow_from_deg=top(220, "from the rear edge, clockwise", 2),
        narrow_to_deg=top(261, "the same", 2),
    ),
    profile=dict(
        kind="solids",
        base="5.0 below the top face",
        solids=[dict(xy=WELL, h=0.8), dict(xy=WELL, holes=[well(RO - 1.0, RI - 0.8)], h=5.05, colour="#19191a")],
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="as the top plate",
    colour="#0e0e0f",
    finish="satin black, bright rolled edge",
    detail=[
        "opening_dia is the wide circle; the true opening is opening_outline: a circle of radius 57.9 that steps in to 48.0 beside the platter, between 220 and 261 degrees. The piece well_step fills that part again and belongs to the top plate."
    ],
    refs=[("TOP", "outline"), ("FRONT", "left part with its floor"), ("HERO2", "rolled edge beside the platter")],
    build=["Cut opening_outline out of the top plate, set the floor 5 below."],
    unknown=["depth of the floor"],
)


def out(a):  # from the pivot outward: to the wide circle, or to the edge of the platter opening where that comes first
    u, v = math.sin(math.radians(a)), -math.cos(math.radians(a))
    e, g = px - cx, py - cy
    b = e * u + g * v
    q = b * b - (e * e + g * g - 110.75**2)
    return min(58.0, -b - math.sqrt(q)) if q > 0 else 58.0


A2, A3 = A0 - 4, A1 + 4
STEP = (
    arc(RO - 4, A0 - 1, A0 - 0.2, 2)
    + arc(RI, A0 + 1.5, A1 - 1.5, 20)
    + arc(RO - 4, A1 + 0.2, A1 + 1, 2)
    + [rel(out(A3 - (A3 - A2) * k / 40), A3 - (A3 - A2) * k / 40) for k in range(41)]
)
P.part(
    "well_step",
    "Top plate between tonearm and platter",
    "plate",
    dict(w=top(24.0, tol=1), d=top(36.0, tol=1), h=est(5.0, "as deep as the well", 2)),
    dims=dict(
        inner_radius=top(48.0, tol=0.5),
        from_deg=top(220, tol=2),
        to_deg=top(261, tol=2),
        narrowest_bridge=top(6.1, "distance of the centres less both radii", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="5.0 below the top face; the point is the pivot",
        solids=[dict(xy=STEP, h=5.0)],
        c="photo",
        src="TOP",
        tol=0.6,
    ),
    look=dict(type="plate"),
    material="as the top plate",
    colour="#18181a",
    finish="as the top plate",
    detail=[
        "No separate part: it is the top plate itself, drawn apart because openings are cut as circles here. Join it with the top plate, its corners toward the well rounded by about 5."
    ],
    refs=[("TOP", "bridge between both openings"), ("HERO2", "the same")],
    build=["Join with the top plate without a seam."],
)
TEETH = 180
GEAR = [
    [round(r * math.cos(math.radians((k + f) * 360 / TEETH)), 3), round(r * math.sin(math.radians((k + f) * 360 / TEETH)), 3)]
    for k in range(TEETH)
    for r, f in ((46.0, 0), (46.4, 0.3), (46.4, 0.7))
]
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=photo(92.8, "SIDE+TOP", tol=0.6), h=photo(7.1, "SIDE+REAR", "top at 4.1 above the face, foot in the well", 0.6)),
    dims=dict(
        ribs=est(TEETH, "fine diamond knurl, rows of points", 40),
        knurl_top_above_face=rear(2.2, tol=0.5),
        groove_r0=top(39.0, tol=0.6),
        groove_r1=top(43.0, tol=0.6),
        groove_from_deg=top(-48, "from the rear edge", 4),
        groove_to_deg=top(82, "the same", 5),
    ),
    profile=dict(
        kind="solids",
        base="3.0 below the top face",
        solids=[
            dict(xy=GEAR, h=5.2),
            dict(rz=[[0, 5.2], [45.9, 5.2], [45.9, 6.5], [45.3, 7.1], [0, 7.1]]),
            dict(xy=arc(43.0, -48, 82, 30) + arc(39.0, 82, -48, 30), h=3, at=[0, 0, 5.9], cut=True),
        ],
        c="photo",
        src="SIDE+REAR+TOP",
        tol=0.6,
    ),
    look=dict(type="arm_height_ring", style="knurled"),
    material="plastic",
    colour="#19191a",
    finish="satin black, knurled side",
    printed=["0", "1", "2", "3", "5", "6mm", "HEIGHT ADJUST"],
    motion=dict(kind="rotate", axis="z", range_deg=est(180, "scale of 6 mm at 30 degrees each", 10)),
    refs=[("SIDE", "height and knurl"), ("HERO2", "knurl close up"), ("TOP", "scale and groove"), ("REAR", "height")],
    build=["Knurled ring with a groove on its top face.", "Turning it lifts the whole arm by up to 6 mm."],
)
P.part(
    "arm_deck",
    "Arm base disc",
    "other",
    dict(dia=photo(70.8, "TOP+SIDE", tol=0.6), h=photo(1.0, "REAR+SIDE", "from 4.1 to 5.1", 0.5)),
    dims=dict(arm_to_rest_w=est(9.0, "mostly hidden under the tube", 2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[70.8, 1.0], bevel=0.3),
            dict(box=[9.0, 28.0, 3.6], r=1, at=[-0.2, 42.0, 1.1]),
            dict(xy=arc(34.5, 285, 345, 16) + arc(12, 345, 285, 8), h=1.2, at=[0, 0, 1.0]),
        ],
        c="photo",
        src="TOP+REAR",
        tol=0.8,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black",
    refs=[("TOP", "circle"), ("SIDE", "edge"), ("HERO", "from the front right")],
    build=["Flat disc on the ring.", "A bar runs under the tube to the post of the rest."],
    unknown=["shape of the bar under the tube"],
)
P.part(
    "turret",
    "Arm bearing seat",
    "other",
    dict(dia=rear(23.4, tol=0.6), h=rear(10.9, "from 5.1 to 16.0", 0.5)),
    dims=dict(flange_dia=rear(25.6, tol=0.8)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [11.7, 0], [11.7, 8.2], [12.8, 8.5], [12.8, 10.0], [12.0, 10.9], [0, 10.9]],
        c="photo",
        src="REAR+SIDE",
        tol=0.6,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black",
    refs=[("REAR", "round seat under the arm"), ("LEFTQ", "the same")],
    build=["Revolve the profile."],
)
P.part(
    "lock_arm",
    "Carrier of the lock knob",
    "other",
    dict(w=top(50.0, tol=1.5), d=top(24.0, tol=1.5), h=rear(6.0, "from 5.1 to 11.1", 0.8)),
    profile=dict(
        kind="solids",
        base="5.1 above the top face; the point is the pivot",
        solids=[
            dict(xy=[[10, -3.4], [28, -3.4], [33.5, 4.0], [33.5, 16.6], [10, 16.6]], h=6.0, round=0.4),
            dict(cyl=[23.0, 4.7], at=[40.3, 6.2, 0], bevel=0.4),
            dict(cyl=[10.4, 3.6], at=[20.6, -10.4, 0], bevel=0.3),
        ],
        c="photo",
        src="TOP+REAR+SIDE",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#151516",
    finish="satin black, light mark beside the knob",
    refs=[("TOP", "plan"), ("HERO2", "block between seat and knob"), ("REAR", "heights")],
    build=["Block from the bearing seat to the knob; small round button beside it."],
    unknown=["true outline of the block", "use of the small round button"],
)
K = 60
P.part(
    "lock_knob",
    "Lock of the arm height",
    "knob",
    dict(dia=photo(23.6, "TOP+SIDE+REAR", tol=0.4), h=photo(5.3, "REAR+SIDE", "from 10.0 to 15.3", 0.4)),
    dims=dict(dimple_dia=top(8.0), knurl_rows=est(4, "rows of points on the side", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [
                        round(r * math.cos(math.radians((k + f) * 360 / K)), 3),
                        round(r * math.sin(math.radians((k + f) * 360 / K)), 3),
                    ]
                    for k in range(K)
                    for r, f in ((11.5, 0), (11.8, 0.3), (11.8, 0.7))
                ],
                h=4.6,
            ),
            dict(rz=[[0, 4.6], [11.5, 4.6], [10.9, 5.3], [4.0, 5.3], [3.8, 4.9], [0, 4.9]]),
        ],
        c="photo",
        src="TOP+REAR",
        tol=0.4,
    ),
    look=dict(type="tonearm_lock", style="knurled"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black, diamond knurl",
    motion=dict(kind="rotate", axis="z", range_deg=est(90, "locked and open", 40), positions=["LOCK", "open"]),
    refs=[("TOP", "plan with the round dimple"), ("SIDE", "knurl"), ("REAR", "height"), ("MAN", "number 15, ring lock")],
    build=["Knurled knob with a shallow round dimple."],
)
P.part(
    "lifter_base",
    "Base of the arm lifter",
    "other",
    dict(
        w=two(55.0, "from the curved front to the end of the axle housing", 1.5),
        d=two(28.5, tol=1),
        h=two(5.9, "top at 11.0 above the face: the curved edge meets in the straight-on and in the left photo", 0.6),
    ),
    dims=dict(
        radius=two(33.5, "curved edge", 0.5),
        housing_w=top(15.0, tol=1),
        housing_d=top(8.7),
        slot_w=top(3.5),
        slot_d=top(5.6),
        pointer_dia=photo(3.0, "LEFTQ", tol=0.5),
    ),
    profile=dict(
        kind="solids",
        base="5.1 above the top face; the point is the pivot",
        solids=[
            dict(
                xy=[q for q in arc(33.5, 206.4, 266.2, 20)] + [[-14.0, 2.2], [-9.0, 14.0], [-2.0, 17.0], [-2.0, 30.0]],
                h=5.9,
                round=0.4,
            ),
            dict(
                xy=[[-2.5, 17.5], [25.8, 17.5], [25.8, 26.2], [-2.5, 26.2]],
                holes=[[[19.1, 19.3], [22.6, 19.3], [22.6, 24.9], [19.1, 24.9]]],
                h=5.9,
                round=0.3,
            ),
            dict(cyl=[3.0, 7.0], at=[*rel(34.6, 216.5), 0], bevel=0.4),
        ],
        c="photo",
        src="TOP+LEFTQ",
        tol=1,
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#19191a",
    finish="satin black",
    detail=[
        "Raised floor beside the bearing seat with a curved outer edge; the small upright pin in front of it points at the height scale.",
        "The housing on the right holds the axle of the lifter; the lever comes out of its slot.",
    ],
    refs=[("TOP", "plan, slot and pin"), ("LEFTQ", "curved edge and its height"), ("HERO", "housing with the slot")],
    build=["Raise the floor 5.9, set the housing and the pin on the disc."],
    unknown=["parts under the arm tube"],
)
P.part(
    "lifter_bar",
    "Arm lifter",
    "other",
    dict(w=two(38.0, tol=1.5), d=two(37.0, tol=1.5), h=low(4.8, "from 16.8 to 21.6", 0.6)),
    dims=dict(
        radius=two(32.4, "curve round the pivot", 0.5),
        band_w=top(2.6, tol=0.4),
        from_deg=top(202, "from the rear edge, clockwise", 2),
        to_deg=top(280, "the same", 2),
    ),
    profile=dict(
        kind="solids",
        base="16.8 above the top face; the point is the pivot",
        solids=[
            dict(xy=arc(33.7, 202, 280, 24) + arc(31.1, 280, 202, 24), h=4.8, round=0.5),
            dict(xy=[[-24, 14], [-10, 24], [-8, 31], [-14, 30], [-27, 17]], h=2.6),
            dict(cyl=[9.9, 6.0], at=[-15.4, 21.7, -6.0], bevel=0.3),
            dict(box=[17.0, 4.8, 3.0], r=1.5, at=[-6.5, 26.5, -0.5]),
            dict(cyl=[6.0, 1.4], at=[-15.4, 21.7, 2.4], bevel=0.3, colour="#3a3a3c", metal=True),
        ],
        c="photo",
        src="TOP+LOW+SIDE",
        tol=0.8,
    ),
    look=dict(type="arm_lift"),
    material="plastic",
    colour="#161617",
    finish="satin black",
    motion=dict(kind="lift", axis="z", travel_mm=est(6, "usual lifter", 3)),
    refs=[("TOP", "curve"), ("LEFTQ", "curved bar and its block"), ("LOW", "height"), ("SIDE", "height")],
    build=["Curved bar round the pivot on a block with a cross-head screw."],
    unknown=["block under the bar"],
)
LV0, LV1, LV2 = (306.5, 87.0, 6.0), (316.4, 107.0, 20.3), (321.8, 116.3, 27.2)
d1 = [LV1[k] - LV0[k] for k in range(3)]
d2 = [LV2[k] - LV1[k] for k in range(3)]
L2 = math.sqrt(sum(v * v for v in d2))
P.part(
    "lifter_lever",
    "Lifter lever",
    "switch",
    dict(dia=sid(4.6, "handle", 0.3), h=photo(21.5, "REAR+TOP", "from 6 to 27.5 above the face", 1)),
    dims=dict(handle_len=two(12.7, tol=1), rod_dia=sid(2.2, tol=0.3)),
    profile=dict(
        kind="solids",
        base="6.0 above the top face",
        solids=[
            dict(path=[[0, 0, 0], [round(v, 2) for v in d1]], dia=2.2),
            dict(
                rz=[[0, 0], [2.0, 0], [2.3, 0.6], [2.3, round(L2 - 0.9, 2)], [1.6, round(L2, 2)], [0, round(L2, 2)]],
                at=[round(v, 2) for v in d1],
                axis=[round(d2[0], 2), round(d2[1], 2), round(d2[2], 2)],
            ),
        ],
        c="photo",
        src="REAR+TOP",
        tol=1,
    ),
    look=dict(type="cue_lever"),
    material="plastic handle on a metal rod",
    colour="#1a1a1b",
    finish="satin black",
    motion=dict(
        kind="swing", axis="x", range_deg=est(25, "lower in the rear photo than in the end photo", 10), positions=["up", "down"]
    ),
    refs=[("TOP", "plan"), ("REAR", "low position"), ("SIDE", "raised position"), ("LOW", "raised position")],
    build=["Thin rod with a round handle."],
)
REST = [
    [-7.6, 5.6],
    [-7.0, 1.0],
    [-4.9, -3.6],
    [-2.2, -6.0],
    [-2.6, -9.6],
    [2.6, -9.6],
    [3.6, -6.4],
    [7.0, -2.0],
    [8.3, 3.0],
    [8.3, 13.2],
    [5.6, 13.2],
    [5.6, 1.6],
    [4.6, -1.7],
    [2.6, -4.1],
    [0, -4.9],
    [-2.6, -4.1],
    [-4.6, -1.7],
    [-5.3, 1.4],
    [-6.2, 6.2],
]
P.part(
    "arm_rest",
    "Arm rest with its post",
    "other",
    dict(w=top(15.9, tol=0.8), d=sid(5.8), h=sid(36.4, "from 5.1 to 41.5 above the face", 0.8)),
    dims=dict(
        post_dia=sid(6.1),
        foot_dia=sid(9.7),
        foot_h=sid(6.3),
        saddle_dia=sid(9.5, "the tube lies in it", 0.5),
        window_w=sid(2.4),
        window_h=sid(4.2),
    ),
    profile=dict(
        kind="solids",
        base="5.1 above the top face; the point is the middle of the post",
        solids=[
            dict(cyl=[9.7, 6.3], bevel=0.4),
            dict(cyl=[6.1, 15.0], colour="#5c5c5f", metal=True),
            dict(pts=[[a, b + AX - 5.1] for a, b in REST], d=2.9, round=0.3),
            dict(box=[8, 2.4, 4.2], at=[7, 0, 31.0], cut=True),
        ],
        c="photo",
        src="SIDE+TOP+HERO2",
        tol=1,
    ),
    look=dict(type="arm_rest"),
    material="plastic, metal post",
    colour="#19191a",
    finish="satin black",
    detail=[
        "A fork: low arm on the left, tall plate with a small window on the right. A clip turns on the tall plate and holds the tube."
    ],
    refs=[
        ("SIDE", "tall plate, window, post and foot"),
        ("HERO2", "fork from the front right"),
        ("LEFTQ", "fork from the left"),
        ("TOP", "width"),
    ],
    build=["Fork from the front outline, 5.8 deep, on a round post."],
    unknown=["exact front outline of the fork"],
)
P.part(
    "rest_clip",
    "Clip of the arm rest",
    "other",
    dict(w=top(3.0, tol=0.8), d=sid(2.0), h=sid(12.0, "closed or open, seen edge on", 2)),
    profile=dict(
        kind="solids",
        base="the point is the pin of the clip",
        solids=[dict(box=[2.0, 2.0, 12.0], bevel=0.4)],
        c="photo",
        src="SIDE+HERO2",
        tol=1,
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    motion=dict(kind="swing", axis="along the arm", range_deg=est(90, "swings over the tube", 30)),
    refs=[("HERO2", "small bar inside the tall plate"), ("SIDE", "dark bar in the window")],
    build=["Small bar on a pin."],
    unknown=["its shape when closed"],
)

# ---- tonearm -------------------------------------------------------------------------------------------------------------
YAW = 32.7  # the bracket and the gimbal: from the rear left to the front right
U = (math.cos(math.radians(YAW)), math.sin(math.radians(YAW)))
BR = [
    [-35.4, 0],
    [-34.6, 11.5],
    [-33.2, 22.6],
    [-31.6, 29.3],
    [-29.2, 35.7],
    [-26.1, 39.9],
    [-19.9, 43.2],
    [-13.0, 44.9],
    [-6.0, 45.1],
    [-3.5, 45.2],
    [-3.5, 39.6],
    [-11.6, 38.0],
    [-19.3, 36.0],
    [-22.8, 35.0],
    [-23.3, 32.4],
    [-24.4, 27.5],
    [-25.3, 19.0],
    [-25.7, 11.0],
    [-25.8, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(
        w=two(31.9, "from the outer foot to the pivot cap", 0.8),
        d=top(9.5, "width of the bar", 0.8),
        h=photo(45.2, "REAR+LOW", "from 5.1 to 50.3", 0.5),
    ),
    dims=dict(
        foot_w=photo(11.6, "SIDE+REAR", "rear corner of the foot 23.6 behind the pivot", 1.2),
        leg_thick_low=photo(9.4, "LEFTQ", "inner and outer edge of the front face read through the solved camera", 0.8),
        leg_thick_high=photo(7.4, "LEFTQ", "the same, 39 above the face", 0.8),
        web_top_above_face=photo(17.4, "LEFTQ+TOP", "low block from the leg to the bearing seat", 1.5),
        turned_deg=top(32.7, "the bar points from the pivot to the rear left", 2),
    ),
    profile=dict(
        kind="solids",
        base="5.1 above the top face; the point is the pivot",
        solids=[
            dict(pts=BR, d=4.75, round=0.7),
            dict(xy=[[-35.2, -5.8], [-25.8, -5.8], [-25.8, 5.8], [-35.2, 5.8]], h=10.0, round=1.0),
            dict(xy=[[-27.0, -5.2], [-11.0, -5.2], [-11.0, 5.2], [-27.0, 5.2]], h=12.3, round=0.5),
        ],
        c="photo",
        src="REAR+LOW+TOP",
        tol=1,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1b1b1c",
    finish="satin black",
    detail=[
        "One broad leg at the rear left carries a bar that ends over the pivot; the front right side is open.",
        "The leg follows the edge of the base disc and narrows from 11.6 to 9.5 toward the top.",
        "A low block runs from the leg to the bearing seat.",
    ],
    refs=[
        ("REAR", "outline from behind"),
        ("LOW", "outline from the front"),
        ("LEFTQ", "leg and bar"),
        ("TOP", "direction and width"),
    ],
    build=["Pull the outline 9.5 deep, widen it toward the foot, round all edges."],
    unknown=["inner face of the leg toward the arm"],
)
P.part(
    "pivot_cap",
    "Pivot cap",
    "other",
    dict(dia=photo(9.5, "SIDE+LOW", tol=0.2), h=photo(6.5, "SIDE", "from 43.8 to 50.3 above the face", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[9.5, 6.4], bevel=0.3),
            dict(rz=[[2.7, 6.0], [3.4, 6.0], [3.4, 6.5], [2.7, 6.5], [2.7, 6.0]], colour="#d9d0c8", metal=True),
            dict(cyl=[5.2, 0.3], at=[0, 0, 6.15], colour="#cfc6be", metal=True),
            dict(box=[5.4, 0.6, 0.3], at=[0, 0, 6.3], turn=30, colour="#3a3633"),
            dict(cyl=[2.6, 1.6], at=[0, 0, -1.5], colour="#c8c8ca", metal=True),
        ],
        c="photo",
        src="TOP+SIDE",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#1b1b1c",
    finish="satin black, bright slotted screw in a bright nut",
    refs=[("SIDE", "outline"), ("TOP", "slotted screw and nut"), ("HERO", "at an angle"), ("LOW", "outline")],
    build=["Round cap with nut and slotted screw; a thin bright pin leaves it below."],
)
RINGO = [
    [
        round(20.6 * math.copysign(abs(math.cos(t)) ** 0.75, math.cos(t)), 2),
        round(1 + 13.6 * math.copysign(abs(math.sin(t)) ** 0.75, math.sin(t)), 2),
    ]
    for t in [math.radians(7.5 * k) for k in range(48)]
]
RINGI = [[round(a * 0.79, 2), round((b - 1) * 0.70 + 1, 2)] for a, b in RINGO]
P.part(
    "gimbal",
    "Gimbal ring",
    "other",
    dict(
        w=two(41.2, "from side to side; 24 to the end of the screw", 1.5),
        d=top(6.5, tol=0.8),
        h=sid(27.2, "from 16.1 to 43.3 above the face", 1.2),
    ),
    dims=dict(hub_dia=low(9.0, tol=0.6), hub_h=low(4.9, tol=0.5), side_screw_dia=sid(7.4, tol=0.5)),
    profile=dict(
        kind="solids",
        base="middle of the arm, 28.7 above the top face",
        solids=[
            dict(pts=RINGO, d=3.25, round=0.9),
            dict(pts=RINGI, d=9, cut=True),
            dict(cyl=[9.0, 4.9], at=[0, 0, 9.6], bevel=0.3),
        ]
        + [dict(cyl=[7.4, 3.6], at=[s * 19.6, 0, 0.4], axis=[s, 0, 0], bevel=0.5) for s in (-1, 1)]
        + [dict(cyl=[5.4, 0.4], at=[s * 23.1, 0, 0.4], axis=[s, 0, 0], colour="#d9d0c8", metal=True) for s in (-1, 1)]
        + [dict(cyl=[3.0, 12.0], at=[s * 7.0, 0, 0.4], axis=[s, 0, 0], colour="#c8c8ca", metal=True) for s in (-1, 1)],
        c="photo",
        src="SIDE+REAR+TOP",
        tol=1.2,
    ),
    look=dict(type="other"),
    material="die-cast metal (est)",
    colour="#1a1a1b",
    finish="satin black; two bright slotted bearing screws in bright nuts",
    refs=[
        ("SIDE", "curve down to the side screw"),
        ("HERO", "the right half and its screw"),
        ("LEFTQ", "the left half"),
        ("TOP", "both screws"),
    ],
    build=["Oval ring standing across the arm, hub on top, a bearing screw on each side."],
    unknown=["lower half of the ring"],
)
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=sid(16.0), h=sid(48.5, "length, from y 42.5 to 91.0")),
    dims=dict(rear_dia=sid(13.6), front_dia=sid(11.8)),
    profile=dict(
        kind="solids",
        base="rear end; runs toward the player",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.7, 0],
                    [6.85, 0.4],
                    [7.3, 6],
                    [7.8, 13],
                    [8.0, 20],
                    [7.75, 28],
                    [7.0, 38],
                    [6.1, 46],
                    [5.9, 48.2],
                    [5.6, 48.5],
                    [0, 48.5],
                ]
            )
        ],
        c="photo",
        src="SIDE+TOP",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#242426",
    finish="satin black metallic",
    refs=[("SIDE", "outline"), ("TOP", "outline from above"), ("PLAT", "large render"), ("HERO", "reflections")],
    build=["Revolve the profile and lay it along the arm."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=sid(9.3), h=sid(70.5, "length, from y 91.0 to 161.5")),
    profile=dict(
        kind="solids",
        base="front end of the body; runs toward the player",
        solids=[dict(cyl=[9.3, 70.5])],
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="tonearm"),
    material="copper tube inside, painted (maker text)",
    colour="#232325",
    finish="satin black metallic",
    refs=[("SIDE", "both edges"), ("TOP", "from above"), ("PAGE", "straight copper tonearm")],
    build=["Straight tube."],
)
P.part(
    "tube_screw",
    "Small screw under the tube",
    "screw",
    dict(dia=sid(2.8), h=sid(1.6, tol=0.3)),
    look=dict(type="screw"),
    material="steel",
    colour="#8f8f91",
    finish="bright",
    refs=[("SIDE", "two heads under the tube")],
    build=["Small round head."],
)
P.part(
    "locking_nut",
    "Headshell lock nut",
    "ring",
    dict(dia=sid(13.5), h=sid(13.3, "length, from y 161.2 to 174.5")),
    dims=dict(
        body_dia=sid(12.7), knurl_from=sid(2.8), knurl_to=sid(6.6), knurl_rows=3, socket_dia=est(8.2, "usual SME socket", 0.3)
    ),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the player",
        solids=[
            dict(
                rz=[
                    [4.7, 0],
                    [6.1, 0],
                    [6.35, 0.3],
                    [6.35, 2.7],
                    [6.75, 3.0],
                    [6.75, 3.8],
                    [6.45, 4.0],
                    [6.75, 4.2],
                    [6.75, 5.1],
                    [6.45, 5.3],
                    [6.75, 5.5],
                    [6.75, 6.4],
                    [6.35, 6.7],
                    [6.35, 12.9],
                    [6.0, 13.3],
                    [4.15, 13.3],
                    [4.15, 1.0],
                    [4.7, 0],
                ]
            ),
            dict(rz=[[4.2, 12.9], [5.6, 13.2], [5.6, 13.45], [4.2, 13.45], [4.2, 12.9]], colour="#d8d4d0", metal=True),
            dict(cyl=[8.2, 0.3], at=[0, 0, 6.0], colour="#8a7a70"),
        ]
        + [dict(cyl=[1.0, 2.5], at=[a, b, 6.2], colour="#d8b050", metal=True) for a in (-1.6, 1.6) for b in (-1.6, 1.6)],
        c="photo",
        src="SIDE+FRONT",
        tol=0.4,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#2a2a2c",
    finish="satin black, three knurled rows, bright ring at the open end",
    motion=dict(kind="rotate", axis="along the arm", range_deg=est(30, "bayonet lock", 15)),
    refs=[("SIDE", "outline and knurl"), ("FRONT", "open end with bright ring"), ("HERO2", "the same"), ("PLAT", "large render")],
    build=["Revolve the profile, knurl the band; four spring pins inside."],
)
P.part(
    "rear_shaft",
    "Weight shaft",
    "other",
    dict(dia=sid(13.4), h=sid(41.1, "from y 42.5 to 1.4")),
    profile=dict(
        kind="solids",
        base="rear end of the arm body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [6.7, 0], [6.7, 6.0], [6.9, 6.2], [6.9, 40.3], [6.2, 41.1], [5.0, 41.1], [5.0, 39.5], [0, 39.5]]),
            dict(rz=[[1.8, 39.5], [5.0, 39.5], [5.0, 40.2], [1.8, 40.2], [1.8, 39.5]], colour="#b79a86", metal=True),
            dict(box=[0.5, 0.1, 4.6], at=[0, -6.72, 0.6], colour="#d0d0d0"),
        ],
        c="photo",
        src="SIDE+REAR",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#1f1f21",
    finish="satin black; copper coloured washer in the open end; white line on top before the scale",
    refs=[("SIDE", "outline"), ("REAR", "open end with a keyhole"), ("TOP", "white line")],
    build=["Revolve the profile and lay it along the arm."],
)
TICK = [
    dict(
        path=[
            [
                round(r * math.sin(math.radians(9 * k)), 2),
                round(-r * math.cos(math.radians(9 * k)), 2),
                round(-0.05 + (r - 7.2) / 7.7 * 4.5, 2),
            ]
            for r in (8.0, 10.6 if k % 5 == 0 else 9.8)
        ],
        dia=0.35,
        colour="#d6d6d6",
    )
    for k in range(40)
]
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=sid(30.2), h=sid(9.7, "length, from y 38.0 to 28.3")),
    dims=dict(cone_dia_front=sid(14.4), cone_len=sid(4.5), knurl_len=sid(5.0), ticks=40),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[dict(rz=[[0, 0], [7.2, 0], [14.9, 4.5], [15.1, 4.7], [15.1, 9.5], [14.6, 9.7], [0, 9.7]])] + TICK,
        c="photo",
        src="SIDE+TOP",
        tol=0.4,
    ),
    look=dict(type="stylus_pressure_ring"),
    material="plastic",
    colour="#18181a",
    finish="satin black, light printing on the cone, knurled edge",
    printed=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", "a mark every 0.1"],
    motion=dict(kind="rotate", axis="along the arm", range_deg=None),
    refs=[
        ("SIDE", "outline and knurl"),
        ("HERO", "0 and 3.5 on the cone"),
        ("CORNER", "1.5, 2 and 2.5"),
        ("TOP", "3.5, 0 and 0.5"),
    ],
    build=[
        "Revolve the profile, fine ribs on the edge.",
        "Figures on the cone: 0.5 every 45 degrees clockwise seen from the front, 3.5 lies 45 degrees before 0.",
    ],
)
P.part(
    "counterweight",
    "Counterweight",
    "other",
    dict(dia=sid(31.0), h=sid(19.8, "length, from y 28.3 to 8.5")),
    dims=dict(
        body_dia=sid(29.8),
        knurl_from=sid(10.8),
        knurl_mid=sid(14.4),
        knurl_to=sid(18.8),
        rear_ring_dia=rear(24.0, tol=0.8),
        hole_dia=rear(15.6, tol=0.6),
    ),
    profile=dict(
        kind="solids",
        base="front end; runs to the rear",
        solids=[
            dict(
                rz=[
                    [6.9, 0],
                    [14.6, 0],
                    [14.9, 0.3],
                    [14.9, 10.6],
                    [14.5, 10.8],
                    [15.5, 11.1],
                    [15.5, 14.1],
                    [14.9, 14.4],
                    [15.5, 14.7],
                    [15.5, 18.2],
                    [14.9, 18.8],
                    [14.2, 19.8],
                    [12.2, 19.8],
                    [12.0, 19.3],
                    [11.6, 19.3],
                    [11.4, 19.8],
                    [8.0, 19.8],
                    [7.8, 18.0],
                    [6.9, 18.0],
                    [6.9, 0],
                ]
            )
        ],
        c="photo",
        src="SIDE+REAR",
        tol=0.4,
    ),
    look=dict(type="counterweight"),
    material="metal",
    colour="#1f1f21",
    finish="satin black; two coarse knurled bands at the rear",
    motion=dict(kind="rotate", axis="along the arm", range_deg=None, travel_mm=est(10, "moves on its thread", 5)),
    refs=[
        ("SIDE", "outline and both bands"),
        ("REAR", "rear face with its rings"),
        ("TOP", "from above"),
        ("HERO", "at an angle"),
    ],
    build=["Revolve the profile; about 60 teeth on each band."],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("case", "body", 175, 135, z(-63.8))
P.place("top_cover", "cover", 175, 135, z(-5.1), parent="body")
P.place("under_tray", "tray", photo(175, "LOW+REAR", tol=1.5), sid(135, tol=1.5), z(-65.3), parent="body")
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    P.place(
        "under_cap",
        f"tray.cap_{i + 1}",
        photo(175 + sx * 82.7, "LOW+REAR", tol=1.5),
        sid(135 + sy * 49.6, tol=1.5),
        z(-67.6),
        parent="tray",
    )
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    fx, fy = photo(a, "LOW+REAR+SIDE", "three low photos together", 0.5), photo(
        b, "LOW+REAR+SIDE", "three low photos together", 0.5
    )
    P.place("foot_pad", f"foot_{n}.pad", fx, fy, 0.0, parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", fx, fy, 1.5, parent="body")
    P.place("foot_neck", f"foot_{n}.neck", fx, fy, 21.9, parent=f"foot_{n}")
P.place(
    "rear_panel",
    "rear.panel",
    rear(174.6),
    rear(BAYY + 1.6, "its outer face lies at 30.0", 3),
    rear(47.6),
    face="rear",
    parent="body",
)
P.place("bay_lip", "rear.bay_lip", 174.6, rear(36.0, tol=3), 31.4, parent="body")
rp = lambda x, h: (rear(x, tol=0.5), rear(round(HT + h, 2), tol=0.5))
P.put(
    "phono_switch",
    "rear.ph_ln",
    rp(229.9, -44.0),
    "rear",
    "PH/LN switch",
    face="rear",
    label="PH / LN",
    face_y=BAYY,
    manual_ref="19",
)
P.put(
    "rca_r",
    "rear.out_r",
    rp(211.9, -39.7),
    "rear",
    "Output R",
    face="rear",
    label="R",
    group_label="VINYL OUT",
    face_y=BAYY,
    style="rca red",
    manual_ref="18",
)
P.put(
    "rca_l",
    "rear.out_l",
    rp(197.9, -39.7),
    "rear",
    "Output L",
    face="rear",
    label="L",
    group_label="VINYL OUT",
    face_y=BAYY,
    style="rca white",
    manual_ref="18",
)
P.put("gnd_screw", "rear.gnd", rp(178.5, -42.0), "rear", "Ground screw", face="rear", label="GND", face_y=BAYY, manual_ref="21")
P.put(
    "ac_inlet",
    "rear.ac_in",
    rp(126.8, -41.3),
    "rear",
    "Mains inlet",
    face="rear",
    label="AC IN~100-240V",
    face_y=BAYY,
    manual_ref="20",
)
for i, (a, b, q) in enumerate(
    ((245.4, -41.6, 0), (204.9, -32.9, 0), (156.9, -41.7, 0), (146.6, -41.4, 2.0), (106.8, -41.5, 2.0))
):
    P.place("panel_screw", f"rear.screw_{i + 1}", *[rp(a, b)[0], BAYY - q, rp(a, b)[1]], face="rear", parent="rear.panel")

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.place("platter_well", "deck.well", CX, CY, z(-11.0), parent="cover")
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=z(-5.8),
    rim=dict(
        bottom_r=107.5,
        bottom_h=0,
        lip_r=107.5,
        cone_bottom_h=1.5,
        cone_top_r=88.9,
        cone_top_h=11.4,
        chamfer_top_r=88.3,
        top_h=11.8,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=t, first_deg=ph, reads=s)
            for (r, n, ph, b, t), s in zip(ROWS, ("+6.9", "+3.8", "0", "-3.4"))
        ],
        rise_mm=0.5,
        lit="red beside the power knob",
    ),
    slipmat=dict(dia=172.8, top_h=13.6, thickness=1.8, ring_r=79.2, ring_w=2.4, color="#1f1f20"),
    manual_ref="1",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, z(11.8), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=z(13.6), manual_ref="2")
QX, QY = two(25.7, tol=0.3), two(196.9, tol=0.3)
P.put(
    "power_body",
    "deck.power",
    (QX, QY),
    "deck",
    "POWER knob",
    face_dia=26.6,
    cap_dia=26.6,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="3",
)
P.place("power_cap", "deck.power.cap", QX, QY, HT, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (QX, QY),
    "deck",
    "Strobe light",
    arc=dict(centre=[25.7, 196.9], r=12.6, from_deg=33, to_deg=102),
)
P.place("start_frame", "deck.start_frame", top(33.2), top(242.1), HT)
P.put(
    "start_key",
    "deck.start_stop",
    (top(33.05), top(241.6)),
    "deck",
    "START/STOP",
    z_base=z(-1.5),
    label="START/STOP",
    manual_ref="4",
)
P.place("speed_frame", "deck.speed_frame", top(82.55), top(253.85), HT)
for n, a in ((33, 70.2), (45, 94.2)):
    P.put(
        "speed_key",
        f"deck.speed_{n}",
        (top(a), top(253.5)),
        "deck",
        f"Speed {n}",
        z_base=z(-1.5),
        label=str(n),
        light_color="#ff2a1e",
        group_label="78",
        manual_ref="5",
    )
P.place("light_socket", "deck.light_socket", top(202.1), top(249.7), z(-2.6))
P.put(
    "stylus_light", "deck.stylus_light", (two(202.0), two(249.6)), "deck", "Needle light", raised=True, h_up=29.5, manual_ref="6"
)
P.place("ep_seat", "deck.ep_seat", top(28.9), top(29.3), z(-13.0))
P.put("ep_adaptor", "deck.ep_adaptor", (top(29.2), top(29.3)), "deck", "EP record adapter", z_base=z(-6.9), h=0.2)
P.place("reset_ring", "pitch.reset_ring", top(294.5), top(243.8), z(-3.1))
P.put(
    "round_key", "pitch.reset", (top(294.5), top(243.8)), "pitch", "RESET", z_base=z(-3.0), h=0.2, label="RESET", manual_ref="8"
)
P.place("range_ring", "pitch.range_ring", top(327.6), top(123.4), z(-1.0))
P.put(
    "round_key",
    "pitch.range",
    (top(327.6), top(123.4)),
    "pitch",
    "Pitch range key",
    z_base=z(-1.6),
    label="16% 35%",
    manual_ref="7",
)
P.place("tempo_plate", "pitch.plate", top(322.85), top(198.5), z(-3.6))
P.put(
    "tempo_cap",
    "pitch.fader",
    (top(327.8), top(197.0, "where it stood in the photo; 0 is at 198.3")),
    "pitch",
    "Pitch fader",
    slot=dict(x=327.8, y0=143.6, y1=253.9, w=2.8),
    travel_mm=100.1,
    range="+-8, 16, 35 %",
    orientation="vertical",
    manual_ref="9",
)
P.put("zero_light", "pitch.zero_light", (top(313.4), top(198.5)), "pitch", "Zero light", z_base=z(-0.1), light_color="#3dff3a")

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
F, Bk = (0, 1, 0), (0, -1, 0)
P.place("arm_well", "tonearm.well", PX, PY, z(-5.0), parent="cover")
P.place("well_step", "cover.well_step", PX, PY, z(-5.0), parent="cover")
P.place("height_ring", "tonearm.height_ring.ring", PX, PY, z(-3.0), parent="tonearm.well")
P.place("arm_deck", "tonearm.deck", PX, PY, z(4.1), parent="tonearm.height_ring.ring")
P.place("turret", "tonearm.turret", PX, PY, z(5.1), parent="tonearm.deck")
P.place("lock_arm", "tonearm.lock_carrier", PX, PY, z(5.1), parent="tonearm.deck")
P.place("lock_knob", "tonearm.height_lock.knob", two(327.0, tol=0.4), two(67.1, tol=0.4), z(10.0), parent="tonearm.lock_carrier")
P.place("lifter_base", "tonearm.arm_lifter.base", PX, PY, z(5.1), parent="tonearm.deck")
P.place("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, z(16.8), parent="tonearm.deck")
P.place("lifter_lever", "tonearm.lifter_lever.lever", two(LV0[0], tol=1), two(LV0[1], tol=1), z(LV0[2]), parent="tonearm.deck")
P.place("arm_rest", "tonearm.arm_rest.rest", two(286.5, tol=0.5), sid(115.6), z(5.1), parent="tonearm.deck")
P.place("rest_clip", "tonearm.arm_clamp.clip", two(293.2, tol=1), sid(115.6), z(24.5), parent="tonearm.arm_rest.rest")
P.place("arm_bracket", "tonearm.bracket", PX, PY, z(5.1), rot=YAW, parent="tonearm.deck")
P.place("pivot_cap", "tonearm.pivot_cap", PX, PY, z(43.8), parent="tonearm.bracket")
P.place("gimbal", "tonearm.gimbal", PX, PY, z(AX), rot=YAW, parent="tonearm.bracket")
arm = lambda q, i, y, ax, par, h=AX: P.place(q, i, PX, sid(y), z(h), axis=ax, parent=par)
arm("arm_body", "tonearm.body", 42.5, F, "tonearm.gimbal")
arm("arm_tube", "tonearm.tube", 91.0, F, "tonearm.body")
arm("locking_nut", "tonearm.locking_nut.nut", 161.2, F, "tonearm.tube")
arm("rear_shaft", "tonearm.rear_shaft", 42.5, Bk, "tonearm.body")
arm("pressure_ring", "tonearm.pressure_ring", 38.0, Bk, "tonearm.rear_shaft")
arm("counterweight", "tonearm.counterweight", 28.3, Bk, "tonearm.rear_shaft")
for i, y in enumerate((151.4, 157.5)):
    P.place("tube_screw", f"tonearm.tube_screw_{i + 1}", PX, sid(y), z(AX - 4.55), axis=(0, 0, -1), parent="tonearm.tube")

# ---- tonearm as the studio reads it --------------------------------------------------------------------------------------
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src=ALL, c="photo", **k)
G(
    "tonearm.arm",
    "Tone arm (straight, static balance)",
    "tonearm",
    (PX, PY),
    [
        "tonearm.well",
        "tonearm.deck",
        "tonearm.turret",
        "tonearm.bracket",
        "tonearm.pivot_cap",
        "tonearm.gimbal",
        "tonearm.body",
        "tonearm.tube",
        "tonearm.rear_shaft",
    ],
    dia=115.8,
    h=50.3,
    manual_ref="11",
    tonearm=dict(
        kind="straight, gimbal bearing, static balance, SME connector",
        pivot=dict(x=px, y=py),
        effective_length_mm=164.5,
        overhang_mm=0,
        offset_angle_deg=9.5,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(px - cx, py - cy), 2), published_derived=164.5),
        arm_axis_h_mm=AX,
        top_h_mm=50.3,
        tube_dia_mm=9.3,
        tube_path_rest_xy=dict(points=[[px, py], [px, 161.5]]),
        rear_stub=dict(dir_xy=[0, -1], length_mm=59.5, dia_mm=13.8),
        counterweight=dict(
            centre_behind_pivot_mm=42.5,
            dia_mm=31.0,
            length_mm=19.8,
            pressure_ring=dict(dia_mm=30.2, len_mm=9.7, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(len_mm=41.2, w_mm=6.5, yaw_deg=YAW),
        turret=dict(dia_mm=25.6, h_mm=16.0),
        base_well=dict(dia_mm=115.8, depth_mm=5, rings_dia_mm=[115.8, 92.8, 70.8, 25.6]),
        height_ring=dict(dia_mm=92.8, h_mm=4.1, scale="0 to 6 mm", range_mm=6),
        headshell=dict(supplied=False, note="shown without headshell, as the unit is sold"),
        arm_rest=dict(x=286.5, y=115.6, h_mm=41.5),
        arm_lift=dict(x=264.0, y=84.0, dia_mm=2.6, h_mm=21.6),
    ),
)
G(
    "tonearm.balance_weight",
    "Counterweight",
    "counterweight",
    (PX, sid(18.4)),
    ["tonearm.counterweight"],
    dia=31.0,
    h=44.2,
    part_of="tonearm.arm",
    manual_ref="17",
)
G(
    "tonearm.stylus_pressure",
    "Counterweight scale",
    "stylus_pressure_ring",
    (PX, sid(33.1)),
    ["tonearm.pressure_ring"],
    dia=30.2,
    h=43.8,
    part_of="tonearm.arm",
    manual_ref="16",
)
G(
    "tonearm.locking_nut",
    "SME connector with lock nut",
    "locking_nut",
    (PX, sid(167.8)),
    ["tonearm.locking_nut.nut"],
    dia=13.5,
    h=35.5,
    part_of="tonearm.arm",
    manual_ref="10",
)
G(
    "tonearm.height_ring",
    "Tonearm ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=92.8,
    h=4.1,
    scale="0 to 6 mm",
    manual_ref="12",
)
G(
    "tonearm.height_lock",
    "Ring lock",
    "tonearm_lock",
    (two(327.0), two(67.1)),
    ["tonearm.height_lock.knob", "tonearm.lock_carrier"],
    dia=23.6,
    h=15.3,
    base_z=10.0,
    manual_ref="15",
)
G(
    "tonearm.lifter_lever",
    "Lift lever",
    "cue_lever",
    (two(306.5), two(87.0)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=321.8, y=116.3),
    w=16.0,
    d=30.0,
    h=27.5,
    manual_ref="14",
)
G(
    "tonearm.arm_lifter",
    "Arm lift",
    "arm_lift",
    (two(264.0), two(84.0)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.base"],
    dia=2.6,
    h=21.6,
    curve_r_mm=32.4,
)
G(
    "tonearm.arm_rest",
    "Tonearm rest",
    "arm_rest",
    (two(286.5), sid(115.6)),
    ["tonearm.arm_rest.rest", "tonearm.arm_clamp.clip"],
    dia=9.7,
    h=41.5,
    manual_ref="13",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY = "#c4c4c5"


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


def line(pts, w, src="TOP", **k):
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        [
            min(p[0] for p in pts) - w / 2,
            min(p[1] for p in pts) - w / 2,
            max(p[0] for p in pts) + w / 2,
            max(p[1] for p in pts) + w / 2,
        ],
        src,
        points=pts,
        line_mm=w,
        color=k.pop("color", GREY),
        **k,
    )


for t, y, d in (("+6.9", 211.0, 1.3), ("+3.8", 214.4, 1.2), ("0", 217.9, 2.2), ("-3.4", 221.3, 1.3)):
    x0, x1 = (44.6, 46.0) if t == "0" else (43.1, 48.3)
    say(t, x0, y - 0.9, x1, y + 0.9)
    P.print("printed_dots", [41.3 - d / 2, y - d / 2, 41.3 + d / 2, y + d / 2], "TOP", points=[[41.3, y]], dot_mm=d, color=GREY)
line([[48.6, 210.9], [50.4, 210.9], [50.4, 214.5]], 0.3)
line([[50.4, 218.0], [50.4, 221.4], [48.6, 221.4]], 0.3)
say("%", 49.2, 215.3, 51.6, 217.2)
say("78", 80.6, 244.7, 84.1, 247.1)
line([[69.5, 247.5], [69.5, 245.8], [79.4, 245.8]], 0.3)
line([[85.4, 245.8], [95.3, 245.8], [95.3, 247.5]], 0.3)
P.brand([220.4, 247.5, 269.4, 252.3], "TOP", "maker logo and model name")
line([[220.4, 253.4], [269.4, 253.4]], 0.3)
say('PROFESSIONAL 7" TURNTABLE SYSTEM', 220.4, 254.9, 269.4, 256.4)
say("RESET", 289.4, 255.1, 299.6, 257.6)
line([[294.5, 233.1], [294.5, 198.7], [304.8, 198.7]], 0.35)
P.print("printed_dots", [310.7, 121.3, 311.7, 122.3], "TOP", points=[[311.2, 121.8]], dot_mm=1.0, color=GREY)
say("16%", 313.6, 120.9, 319.8, 122.9)
line([[310.2, 125.8], [312.4, 125.8]], 0.9)
say("35%", 313.6, 124.8, 319.8, 126.8)
line([[317.1, 148.0], [317.1, 248.7]], 0.35, level=0.12, note="scale line")
for k in range(17):
    y = round(148.3 + 100.1 / 16 * k, 2)
    if k != 8:
        line([[313.5 if k % 2 == 0 else 314.9, y], [317.1, y]], 0.5 if k % 2 == 0 else 0.35, level=0.12)
    if k % 2 == 0 and k != 8:
        t = str(abs(8 - k))
        t = "-8" if k == 0 else "+8" if k == 16 else t
        say(t, 309.8 if len(t) == 2 else 311.2, round(y - 1.05, 2), 312.7, round(y + 1.05, 2), level=0.12)
# on the keys and the knob: level = height above the top face
say("START/STOP", 22.9, 240.6, 42.4, 243.4, level=2.15, color="#d2d2d3")
say("33", 61.6, 252.9, 65.1, 255.1, level=1.05, color="#d2d2d3")
say("45", 85.5, 252.9, 89.0, 255.1, level=1.05, color="#d2d2d3")
turned = lambda t, r, a0, a1, h, lv, c, src, **k: P.print(
    "printed_arc_text",
    [round(c[0] - r - h, 2), round(c[1] - r - h, 2), round(c[0] + r + h, 2), round(c[1] + r + h, 2)],
    src,
    text=t,
    centre=[float(c[0]), float(c[1])],
    r_mm=r,
    from_deg=a0,
    to_deg=a1,
    size_mm=h,
    level=lv,
    color=k.pop("color", GREY),
    note="letters stand on a circle; degrees from the rear edge, clockwise seen from above",
    **k,
)
PW = (25.7, 196.9)
turned("OFF", 9.4, -90, -58, 1.9, 20.35, PW, "TOP")
turned("ON", 9.4, 66, 92, 1.9, 20.35, PW, "TOP")
turned("POWER", 11.2, 206, 154, 2.1, 20.35, PW, "TOP", reads="from outside")
PA = [rad(10.4, a, PW) for a in range(-54, 55, 6)]
line(PA, 0.35, level=20.35, note="arc with an arrow head at each end and a short mark in the middle")
line([rad(10.4, 0, PW), rad(11.2, 0, PW)], 0.3, level=20.35)
P.print(
    "printed_arc",
    [cx - 80.4, cy - 80.4, cx + 80.4, cy + 80.4],
    "TOP",
    centre=[cx, cy],
    r_outer=80.4,
    arcs=[dict(a0=0, a1=360, w0=2.4, w1=2.4)],
    level=13.65,
    color="#a8a8a8",
    note="ring on the slip mat",
)
P.brand([67.0, 134.0, 130.0, 144.0], "TOP", "maker logo on the slip mat", level=13.65)
P.brand([176.0, 131.0, 214.0, 146.5], "TOP", "model name on the slip mat, big letters", level=13.65)
for t, a, w, r_, k0, k1, ka in (
    ("0", 217, 2, 41.2, 36.6, 38.4, 217),
    ("1", 187, 2, 41.7, 36.6, 38.4, 187),
    ("2", 158, 2, 42.2, 36.9, 38.6, 158),
    ("3", 129.4, 2, 42.1, 36.9, 38.6, 129.4),
    ("5", 68.7, 2, 38.7, 37.4, 38.4, 72.5),
    ("6mm", 35.6, 8, 38.2, 37.3, 38.3, 41.2),
):
    turned(t, r_, a + w / 2, a - w / 2, 2.0, 4.15, (px, py), "TOP", reads="from outside")
    line([rad(k0, ka), rad(k1, ka)], 0.45, level=4.15)
for a in (202, 172, 142):
    line([rad(36.6, a), rad(37.8, a)], 0.4, level=4.15)
turned("HEIGHT ADJUST", 37.4, 19.5, -5, 1.7, 4.15, (px, py), "HERO2", reads="from outside")
RT = lambda t, x0, h0, x1, h1, **k: P.print(
    "printed_text",
    [x0, round(HT + h0, 2), x1, round(HT + h1, 2)],
    "REAR",
    face="rear",
    text=t,
    size_mm=round(h1 - h0, 2),
    color=k.pop("color", "#d6d6d7"),
    **k,
)
RL = lambda pts, w, **k: P.print(
    "printed_line" if len(pts) == 2 else "printed_path",
    [
        min(p[0] for p in pts) - w / 2,
        round(HT + min(p[1] for p in pts) - w / 2, 2),
        max(p[0] for p in pts) + w / 2,
        round(HT + max(p[1] for p in pts) + w / 2, 2),
    ],
    "REAR",
    face="rear",
    points=[[p[0], round(HT + p[1], 2)] for p in pts],
    line_mm=w,
    color="#d6d6d7",
    **k,
)
P.brand([283.5, z(-15.2), 319.2, z(-10.1)], "REAR", "name of the product line with its sign", face="rear")
P.brand([284.0, z(-20.7), 319.2, z(-17.2)], "REAR", "maker logo and model name", face="rear")
RL([[284.0, -21.5], [319.0, -21.5]], 0.3)
RT('PROFESSIONAL 7" TURNTABLE SYSTEM', 284.0, -23.8, 319.0, -22.5)
RT("WWW.RELOOP.COM", 296.5, -30.5, 319.0, -28.3)
RL([[296.5, -31.2], [319.0, -31.2]], 0.25)
RT("DESIGNED BY", 306.6, -33.7, 319.0, -31.9)
RT("RELOOP GERMANY", 296.5, -36.4, 319.0, -34.3)
RT("ASSEMBLED IN PRC", 301.0, -38.7, 319.0, -37.0)


def box_(x0, h0, x1, h1, r):
    P.print("printed_frame", [x0, z(h0), x1, z(h1)], "REAR", face="rear", line_mm=0.3, corner_r=r, color="#d6d6d7")


box_(116.3, -22.8, 149.5, -9.5, 2)
box_(81.9, -22.8, 114.9, -9.5, 2)
box_(38.9, -29.7, 80.4, -9.4, 2)
RL([[116.3, -14.2], [149.5, -14.2]], 0.3)
RL([[81.9, -14.1], [114.9, -14.1]], 0.3)
RT("Japanese Distributor:", 119.0, -13.0, 146.5, -11.0)
RT("7-inch Turntable", 132.7, -16.8, 148.4, -15.2)
RT("Voltage: AC100-240V, 50/60Hz", 117.4, -19.1, 148.4, -17.5)
RT("Ginza Jujiya Co., Ltd.", 129.3, -21.5, 148.4, -19.9)
RT("UK Distributor:", 94.0, -13.0, 113.1, -11.0)
RT("Henley Designs Ltd.", 95.1, -16.8, 114.3, -15.2)
RT("Unit B, Park 34, Collet", 92.8, -19.1, 114.3, -17.5)
RT("OX11 7WB, Didcot, Oxfordshire, UK", 82.6, -21.5, 114.3, -19.9)
P.brand([70.2, z(-17.2), 78.9, z(-11.0)], "REAR", "FCC mark", face="rear")
for t, x0, x1, h in (
    ("This device complies with Part", 40.4, 69.0, -11.5),
    ("15 of the FCC Rules.", 51.0, 69.2, -13.5),
    ("Operation is subject to the", 40.4, 69.2, -15.9),
    ("following two conditions:", 45.8, 69.2, -18.0),
    ("(1) this device may not cause harmful", 40.4, 78.9, -20.3),
    ("interference, and (2) this device must", 40.4, 78.9, -22.4),
    ("accept any interference received,", 40.4, 78.9, -24.6),
    ("including interference that may cause", 40.4, 78.9, -26.7),
    ("undesired operation.", 60.0, 78.9, -28.8),
):
    RT(t, x0, h, x1, h + 1.35)
for w_, x0, x1 in (("UKCA mark", 73.2, 78.9), ("EAC mark", 62.3, 68.0), ("CE mark", 50.3, 58.1), ("PSE mark", 40.3, 46.2)):
    P.brand([x0, z(-36.9), x1, z(-31.0)], "REAR", w_, face="rear")
sx = lambda x: round(271.1 + (x - 271.1) * 1.0283, 2)
sh = lambda h: round(20.5 + (h - 20.5) * 1.0283, 2)  # what lies on the panel 30 mm behind the wall
for t, a, b, c, e in (
    ("PH / LN", 224.3, 237.2, 226.0, 235.3),
    ("VINYL OUT", 190.4, 222.5, 199.6, 213.2),
    ("GND", 173.8, 188.6, 178.5, 183.8),
    ("AC IN~100-240V", 149.1, 172.0, 150.0, 170.9),
):
    P.print(
        "printed_fill",
        [sx(a), z(sh(-51.0)), sx(b), z(sh(-47.1))],
        "REAR",
        face="rear",
        color="#b9b9ba",
        surface_y_mm=BAYY,
        note="field on the socket panel, 30 behind the wall",
    )
    RT(t, sx(c), sh(-50.0), sx(e), sh(-48.1), color="#1a1a1b", surface_y_mm=BAYY, note="on the socket panel, 30 behind the wall")
for x in (223.4, 189.4, 172.8):
    RL([[sx(x), sh(-51.0)], [sx(x), sh(-31.7)]], 0.4, surface_y_mm=BAYY)
RT("R", sx(212.4), sh(-46.1), sx(213.9), sh(-44.3), surface_y_mm=BAYY)
RT("L", sx(199.0), sh(-46.1), sx(200.3), sh(-44.3), surface_y_mm=BAYY)

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for key, f, note in (
    ("TOP", "top", "file resampled to 1/1.0201 of its height first"),
    ("FRONT", "front", None),
    ("HERO", "hero", None),
    ("HERO2", "hero2", None),
    ("LEFTQ", "leftq", None),
    ("REAR", "rear", None),
    ("LOW", "low", "arm raised about 3 mm"),
    ("SIDE", "side", "arm raised about 2 mm"),
):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json", key, note)
P.gaps = [
    "No picture from below and none of the inside was found (maker pages, manual, reviews, shop pages and used listings were searched): screws, vents and rating label of the bottom tray are missing, and the wall thickness is an estimate. The Thomann page has 15 more pictures; its search showed a bot check, so nothing was taken from there and the links are in images.json.",
    "No straight picture of the left end: it is taken as the mirror image of the right end (the three-quarter view from the left agrees).",
    "All pictures are photographs with some retouching; there is no drawing with dimensions. Heights are good to about 0.5 mm, on the tonearm base to about 1 mm.",
    "Depth of the well round the tonearm, underside of the lifter and the shape of the rest clip are estimates.",
    "Total height: the pivot cap at the lowest arm setting was set to the published 139 mm; three low photos give 138.2 to 139.",
    "The three low cameras (front low, rear, right end) rest on edges, not on printed marks: a left out edge is missed by 0.3 to 0.75 mm.",
    "The platter stands at another angle in every photo, so first_deg fits only the straight-on photo.",
    "The mains cable, the RCA cable with ground wire and the slip sheet are supplied but were not measured.",
]
P.brief = dict(
    summary="Small 7 inch direct drive turntable in satin black: 350 x 270 mm plate, 215 mm platter with four rows of strobe dots, straight black tonearm on a height-adjustable base, big rectangular START/STOP key, 100 mm pitch fader.",
    start_from="No measured relative yet. The arrangement is that of a big Reloop DJ turntable; the numbers here are its own.",
    new_shapes=[
        "Case as a loft: flat walls whose corners open like a fan from radius 3.5 into round blocks of radius 34 over the feet.",
        "Power knob: sleeve with a cut on the left and a red lamp window toward the platter, turning cap with printing on a circle.",
        "Tonearm bracket: one broad leg at the rear left with a bar over the pivot, oval gimbal ring across the arm.",
        "Well round the tonearm with a step beside the platter (outline in arm_well).",
        "Socket bay 30 mm deep in the rear wall.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above.",
    "The arm turns about the gimbal; the needle is 164.5 mm from the pivot and passes over the spindle (no overhang). At rest the arm points straight toward the player.",
    "Turning the ring lifts base, arm and weight together by up to 6 mm.",
    "LEDs: 33 and 45 both lit = 78; range key dark = 8 %, lit = 16 %, flashing = 35 %; the zero light is green, the speed lights are red.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
