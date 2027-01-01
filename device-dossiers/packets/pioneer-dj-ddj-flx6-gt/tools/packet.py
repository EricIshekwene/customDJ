"""DDJ-FLX6-GT packet. Run:  python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("pioneer-dj-ddj-flx6-gt", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-flx6-gt"), kit=KIT)
M = "manual/DDJ-FLX6-GT_DRI1673B_manual.pdf"
P.source(
    "T1",
    M,
    page=1,
    title="Instruction manual DRI1673B p.1: whole unit from above, to scale (one manual for the FLX6 and the FLX6-GT); the printed words are outlined shapes",
    tag="drw",
    tol=0.15,
)
P.source("F26", M, page=26, title="Instruction manual p.26: whole front view, to scale", tag="drw", tol=0.25)
P.source("R28", M, page=28, title="Instruction manual p.28: whole rear view, to scale", tag="drw", tol=0.25)
P.source("SPEC", M, page=116, title="Instruction manual p.116: max. dimensions 676.0 x 345.7 x 68.7 mm, 3.8 kg", kind="manual")
P.source("D12", M, page=12, title="Instruction manual p.12: deck drawing with the numbers of the controls", kind="drawing")
P.source(
    "SPARE",
    url="https://www.bopdj.com/pioneer-dj-ddj-flx6-ddj-flx6-gt-deck1-pad-tempo-pcb-padl-assy-dwx4495.html",
    title="Spare part shop: pad and tempo board DWX4495, the same for the DDJ-FLX6 and the DDJ-FLX6-GT",
    kind="page",
)
for k, f, t in (
    ("TOP", "pioneerdj_ddj-flx6-gt_3.png", "FLX6-GT: maker picture from straight above, 1792 px"),
    ("HERO", "pioneerdj_ddj-flx6-gt_1.png", "FLX6-GT: maker picture, front left at an angle"),
    ("HIGH", "pioneerdj_ddj-flx6-gt_2.png", "FLX6-GT: maker picture from the front, high"),
    ("FRONT", "pioneerdj_ddj-flx6-gt_4.png", "FLX6-GT: maker picture, front straight on"),
    ("REAR", "pioneerdj_ddj-flx6-gt_5.png", "FLX6-GT: maker picture, rear straight on"),
    (
        "C_FRONT",
        "microcms-assets_6593C759-4FC8-41B2-B794-BB8BB5D6B73F.png",
        "FLX6-GT: maker picture, left half of the front, 5.17 px per mm",
    ),
    (
        "C_REAR",
        "microcms-assets_62099B43-F9E2-442B-9096-55E3AAEECFDE.png",
        "FLX6-GT: maker picture, middle of the rear, 5.16 px per mm",
    ),
    (
        "C_TOP",
        "microcms-assets_88525D62-7E17-4E48-9703-2B39B02A0751.png",
        "FLX6-GT: maker picture, left deck and mixer from above",
    ),
    ("C_JOG", "microcms-assets_58EBE036-64E6-4C03-B9A0-06262352F176.jpg", "Maker close-up of the dark FLX6: keys and jog rim"),
    (
        "C_MERGE",
        "microcms-assets_BD040B5B-EDE1-4788-ADA9-52C4D6F25FC8.jpg",
        "Maker close-up of the dark FLX6: MERGE FX knob and rear wall",
    ),
    (
        "UBOT",
        "marktplaats_7a3fb331-183a-4cf3-826d-cb34dd9e5098.jpg",
        "Used FLX6-GT: rear middle of the underside straight on, model name readable",
    ),
    ("UPLATE", "marktplaats_0773d8e3-8b0f-425e-897f-85fd4f6edbc3.jpg", "Used FLX6-GT: type plate and a screw well"),
    ("UREAR", "marktplaats_873c1e53-2851-4f06-b19d-8cbf812b6dc7.jpg", "Used FLX6-GT: rear wall straight on"),
    ("UFRONT", "marktplaats_70271520-83e9-428d-960e-80ed570137b0.jpg", "Used FLX6-GT: left half of the front wall"),
    ("UTOP", "marktplaats_7fddbf6f-ef47-4244-a10f-86cc9f2ecb63.jpg", "Used FLX6-GT from above, unlit"),
    ("UMIX", "marktplaats_5a037bf1-59ce-439a-9eca-1f904381f0c6.jpg", "Used FLX6-GT: mixer close up, unlit"),
    ("UDECK", "marktplaats_002d6929-fe38-4d18-9570-718f2fd56950.jpg", "Used FLX6-GT: left deck close up, unlit"),
    ("NREAR", "marktplaats_d13fc08f-740d-432a-aa0b-de6a265d9ee5.jpg", "New FLX6-GT: rear wall and left deck at an angle"),
    ("NREAR2", "marktplaats_f440a52d-c90e-4569-beb5-1b3cd131b08e.jpg", "New FLX6-GT: rear wall and right deck at an angle"),
    ("UREAR6", "marktplaats_7200f137-d3db-4ad8-a971-c186b371b9f4.jpg", "Used dark FLX6: MIC, USB and lock slot close up"),
    ("DIAG6", "diagram_DDJ-FLX6_p1.jpg", "Dark FLX6: maker's hardware diagram, top, rear and front"),
):
    P.source(k, f, title=t)
T = P.drawing("work/top.json", "T1")
t1 = lambda v, n="drawn", t=0.1: drw(v, "T1", n, t)

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = drw(676.0, "T1", "outline; the same as published", 0.3), drw(
    333.8, "T1", "outline without the sockets and knobs that stand out; 333.5 on the maker picture", 0.4
)
H = drw(49.5, "F26+R28", "top face above the desk on both drawings", 0.3)
FOOT = photo(1.9, "FRONT+REAR", "4.5 px of 2.41 px per mm, 10 px of 5.17 on the close picture; the drawings show 1.36", 0.3)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-FLX6-GT",
    maker="AlphaTheta Corporation",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=est(2022, "news of a review site dated November 2022", 1),
    status="on sale",
    naming='Show as "in the style of a wide 4-channel DJ controller"; never as the maker\'s product.',
    colours=["grey DDJ-FLX6-GT (this packet)", "dark DDJ-FLX6, the same layout"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(4.5, "TOP", "plan corner, from the edge at 1 to 4 mm depth", 0.7),
    published=dict(
        width_mm=pub(676.0, "SPEC"),
        depth_mm=pub(345.7, "SPEC", "with the rear sockets and the front knobs"),
        height_mm=pub(68.7, "SPEC", "with the knobs"),
        weight_kg=pub(3.8, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(68.7, "F26", "pointer of a knob above the desk", 0.3),
        overall_depth_mm=drw(345.2, "T1", "from the RCA sockets to the front knobs", 0.4),
        chamfer=dict(
            top_z=drw(19.5, "F26", "both ends run in below it", 0.3),
            end_run_mm=drw(34.5, "F26", "from the end to the flat bottom", 0.5),
        ),
    ),
    feet=dict(count=5, w_mm=39.6, shape="flat rectangle", note="four near the corners, one in the middle"),
    engine=dict(
        body_color="#4b4c4e",
        face_color="#4f5052",
        top_color="#4f5052",
        legend_color="#e2e2e0",
        legend_dim_color="#a8a8a6",
        top_roughness=0.6,
        top_metalness=0.2,
    ),
)
P.specs = dict(
    power="USB bus 5 V, 500 mA",
    weight_kg=3.8,
    jog="206 mm, touch top, round display with a position mark in the middle",
    software="rekordbox, Serato DJ Pro, Traktor, Virtual DJ",
)
P.io = [
    dict(panel="rear", what="MASTER, RCA pair", count=1),
    dict(panel="rear", what="BOOTH, RCA pair", count=1),
    dict(panel="rear", what="MIC in, 6.35 mm, with ATT. knob", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="PHONES, 6.35 mm and 3.5 mm", count=2),
]
P.check("overall width", 676.0, 676.0, "SPEC", 0.3)
P.check("overall depth, sockets to front knobs", 345.2, 345.7, "SPEC", 0.5)
P.check("overall height, knob pointer above the desk", 68.7, 68.7, "SPEC", 0.5)

# ---- case ------------------------------------------------------------------------------------------------------------------
half = [[338, 49.5], [338, 19.5], [331.0, 19.5], [329.4, 19.1], [328.4, 18.6], [306.0, 3.1], [304.6, 2.2], [303.5, 1.9]]
FRONTO = [[-x, z] for x, z in half][::-1] + half[::-1][::-1][:0] + []
FRONTO = [[x, z] for x, z in half] + [[-x, z] for x, z in half[::-1]]
CORN = dict(box=[676, 333.8, 120], r=4.5)
WELL = ((338.2, 11.1), (186.9, 11.3), (478.7, 84.4), (191.8, 82.9), (319.8, 156.0), (479.6, 183.8), (191.6, 180.9))


# slanted corner between front wall, end chamfer and black edge; the front wall itself ends on a line 20.05 to 36.5 mm from the end (close picture of the front)
def slant(
    q,
):  # wedge below z = 19.45, turned so that its slanted side goes through both ends of that line and through the rear end of the black edge
    return dict(
        side=[[0, 19.45], [-16.3, -2], [60, -2], [60, 19.45]],
        w=200,
        at=[q * 317.95, 166.9, 0],
        turn=round(-26.57 * q, 2),
        cut=True,
    )


GREY, DGREY = "#4f5052", "#141415"
P.part(
    "case_top",
    "Upper case: grey walls with chamfered ends",
    "chassis",
    dict(w=W, d=D, h=round(47.5 - 1.9, 2)),
    dims=dict(
        wall=est(2.5, "usual wall of such a case", 0.6),
        front_corner_x0=photo(20.05, "C_FRONT", "the front wall is full height to here, from the end", 0.5),
        front_corner_x1=photo(36.5, "C_FRONT", "and reaches its lower edge here", 0.5),
        front_wall_lower_edge_z=photo(9.8, "FRONT+C_FRONT", "7.7 to 7.9 mm above the flat bottom; 10.2 drawn", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="body of the front outline, hollow, open below between the end chamfers",
        c="drw",
        src="F26+R28+T1",
        tol=0.3,
        base="desk",
        solids=[
            dict(pts=FRONTO, d=333.8, within=CORN),
            dict(box=[700, 360, 20], at=[0, 0, 47.5], cut=True),
            slant(-1),
            slant(1),
            dict(box=[671, 328, 48], at=[0, 0, 22], cut=True),
            dict(
                pts=[
                    [-335.5, 22.5],
                    [335.5, 22.5],
                    [335.5, 22],
                    [329, 21.6],
                    [304, 4.4],
                    [-304, 4.4],
                    [-329, 21.6],
                    [-335.5, 22],
                ],
                d=310.0,
                at=[0, -9.0, 0],
                cut=True,
            ),
            dict(side=[[-164.4, -1], [-164.4, 20], [164.4, 20], [164.4, 9.8], [180, 9.8], [180, -1]], w=607.0, cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour=GREY,
    finish="satin grey, fine grain; the FLX6 is a dark blue grey",
    refs=[
        ("F26", "front outline"),
        ("R28", "rear outline"),
        ("FRONT", "front wall and black lower edge"),
        ("REAR", "rear wall down to the bottom"),
        ("HERO", "front corner and right end"),
        ("NREAR", "new unit from the rear"),
    ],
    detail=[
        "The end walls are 30 mm high; below them the ends run in at 35 degrees to the flat bottom.",
        "The front wall ends 9.8 mm above the desk; the black bottom case shows below it. A slanted corner face joins the front wall, the end chamfer and the black edge.",
        "Leave the places of the partners' signs on the front and rear walls and of the maker's sign on the right end blank.",
    ],
    build=["Front outline pulled along the depth, small plan corners.", "Hollow it from above, open it below."],
)
P.part(
    "case_bottom",
    "Black bottom case",
    "chassis",
    dict(
        w=drw(607, "F26", "between the end chamfers", 0.6),
        d=est(330.7, "inside the rear wall to the front edge", 1),
        h=round(9.8 - 1.9, 2),
    ),
    dims=dict(
        front_chamfer_run=est(8, "the front edge runs in below the grey wall; how far is on no picture", 4),
        well_dia=photo(9.1, "UBOT", "41 px of 4.5 px per mm", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="flat tray with a chamfered front edge and wells for the screws",
        c="photo",
        src="F26+UBOT+UFRONT",
        tol=1.5,
        base="desk",
        solids=[
            dict(
                side=[[-164.3, 1.9], [-164.3, 4.4], [155.4, 4.4], [162.0, 11.4], [164.3, 11.4], [166.6, 9.7], [158.9, 1.9]],
                w=606.6,
            )
        ]
        + [dict(cyl=[11.6, 8.0], at=[round(x - 338, 2), round(y - 166.9, 2), 2.4]) for x, y in WELL]
        + [dict(cyl=[9.1, 7.5], at=[round(x - 338, 2), round(y - 166.9, 2), 1.0], cut=True) for x, y in WELL],
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour=DGREY,
    finish="fine grained black",
    refs=[
        ("UBOT", "middle of the underside"),
        ("UPLATE", "grain, well, type plate"),
        ("FRONT", "black edge below the front wall"),
        ("UFRONT", "black edge of a used unit"),
    ],
    build=["Flat plate with a raised front lip.", "Seven wells."],
    unknown=["wells near the corners", "depth of the wells", "vents"],
)
P.part(
    "top_cover",
    "Top face",
    "plate",
    dict(
        w=drw(
            676.0,
            "T1",
            "outline of the case; the parting 2 mm below the face is ours, face and walls are one piece on the pictures",
            0.3,
        ),
        d=drw(333.8, "T1", "as the width", 0.4),
        h=est(2.0, "usual wall", 0.5),
        corner_r=photo(4.5, "TOP", "plan corner", 0.7),
    ),
    look=dict(type="plate"),
    material="moulded plastic",
    colour=GREY,
    finish="satin grey, fine grain",
    refs=[("T1", "all openings and printing"), ("TOP", "colour"), ("C_TOP", "left deck and mixer"), ("UTOP", "used unit")],
    build=["Rounded plate, openings from assembly.json."],
)
P.part(
    "foot",
    "Flat rubber foot",
    "foot",
    dict(
        w=drw(39.6, "F26+R28", "all drawn feet", 0.3),
        d=photo(21.1, "UBOT", "95 px of 4.5 px per mm; the scale comes from the width", 0.8),
        h=round(1.9 + 0.5, 2),
    ),
    dims=dict(corner_r=photo(1.0, "UBOT", "small round corners", 0.5)),
    profile=dict(
        kind="rounded box",
        inset=[[0.3, 0], [0, 0.3], [0, 2.4]],
        base="desk; the last .5 mm sits in a recess",
        c="photo",
        src="UBOT+F26",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#1a1a1b",
    finish="smooth, a little shinier than the case",
    refs=[("UBOT", "middle foot from below"), ("F26", "two feet from the front"), ("C_FRONT", "left and middle foot")],
    build=["Thin rounded block."],
)
P.part(
    "type_plate",
    "Type plate on the underside",
    "label",
    dict(
        w=photo(127.0, "UBOT", "570 px of 4.5 px per mm", 2),
        d=photo(64.0, "UBOT", "288 px", 1.5),
        h=est(0.15, "printed sheet", 0.1),
    ),
    look=dict(type="label"),
    material="printed sheet",
    colour="#1b1b1d",
    finish="satin black, white print; our model leaves it empty",
    refs=[("UBOT", "whole plate"), ("UPLATE", "close up")],
    build=["Thin sheet, no words."],
)

# ---- fields of the top --------------------------------------------------------------------------------------------------------
P.part(
    "fx_strip",
    "Gloss strip with MASTER, BOOTH and BEAT FX",
    "panel",
    dict(w=t1(37.7), d=t1(329.2), h=est(0.3, "level with the face or a little above", 0.2)),
    dims=dict(groove_w=t1(39.5, "outer edge of the joint"), corner_r=t1(0.7, "drawn", 0.2)),
    profile=dict(kind="rounded box", inset=[[0, -0.5], [0, 0.2], [0.1, 0.3]], r=0.7, base="top face", c="drw", src="T1", tol=0.2),
    look=dict(type="panel"),
    material="plastic, mirror finish",
    colour="#0b0b0c",
    finish="high gloss black",
    refs=[("T1", "outline"), ("TOP", "strip from above"), ("UMIX", "strip of a used unit")],
    build=["Thin plate in a groove of 0.9 mm."],
)


def arc(cx, cy, r, a0, a1, n=12):
    return [
        [
            round(cx + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3),
            round(cy - r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3),
        ]
        for k in range(n + 1)
    ]


def rrect(w, h, r, x=0.0, y=0.0):
    return (
        arc(x - w / 2 + r, y - h / 2 + r, r, -90, 0, 6)
        + arc(x + w / 2 - r, y - h / 2 + r, r, 0, 90, 6)
        + arc(x + w / 2 - r, y + h / 2 - r, r, 90, 180, 6)
        + arc(x - w / 2 + r, y + h / 2 - r, r, 180, 270, 6)
    )


# own axes of the MERGE FX field: middle of its box (50.27 x 67.78); the round lower end has r = 25.13
MF = arc(-21.13, -29.89, 4.0, -90, 0, 6) + arc(21.13, -29.89, 4.0, 0, 90, 6) + arc(0, 8.76, 25.13, 90, 270, 32)
P.part(
    "merge_field",
    "Gloss field under the MERGE FX knob",
    "panel",
    dict(w=t1(50.27), d=t1(67.78), h=est(0.3, "level with the face or a little above", 0.2)),
    dims=dict(lower_r=t1(25.1, "round lower end", 0.2), upper_corner_r=t1(4.0, "drawn", 0.5)),
    profile=dict(kind="outline from above", xy=MF, h=0.3, base="top face", c="drw", src="T1", tol=0.2),
    look=dict(type="panel"),
    material="plastic, mirror finish",
    colour="#0b0b0c",
    finish="high gloss black",
    refs=[("T1", "outline"), ("TOP", "field from above"), ("C_MERGE", "field close up"), ("NREAR", "new unit")],
    build=["Flat piece with a round lower end."],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
AMBER, RED, BLUE, CYAN, GREEN, WHITE = "#ff9e1e", "#ff3a3a", "#1f6bff", "#22b8ff", "#22e04a", "#e6e6e4"
press = dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3))
P.part(
    "key_loop",
    "IN and OUT key",
    "button",
    dict(dia=t1(13.73), h=drw(2.3, "R28", "dome above the face", 0.2)),
    dims=dict(opening_dia=t1(15.56), rim_dia=t1(16.73, "edge round the hole")),
    look=dict(type="button", style="round_dome_lit", hole_dia=15.56, light=AMBER),
    profile=dict(
        kind="revolve",
        rz=[[0, -2], [6.86, -2], [6.86, 1.0], [6.4, 1.6], [4.0, 2.1], [0, 2.3]],
        base="top face",
        c="drw",
        src="T1+R28",
        tol=0.25,
    ),
    material="milky plastic",
    colour="#e4e4e0",
    finish="satin, milky white when unlit",
    motion=press,
    light=dict(colour=AMBER, where="whole dome"),
    refs=[("T1", "circles"), ("R28", "dome from the rear"), ("C_JOG", "lit keys close up"), ("UDECK", "unlit")],
    build=["Turned dome."],
)
P.part(
    "key_dome",
    "RELOOP/EXIT, FX SELECT and CH SELECT key",
    "button",
    dict(
        dia=t1(10.06, "RELOOP/EXIT; FX SELECT and CH SELECT are 8.4", 0.1),
        h=drw(1.5, "R28", "as the smaller keys beside it", 0.3),
    ),
    dims=dict(opening_dia=t1(11.39)),
    look=dict(type="button", style="round_rubber", hole_dia=11.39),
    profile=dict(
        kind="revolve",
        rz=[[0, -2], [5.03, -2], [5.03, 0.6], [4.5, 1.05], [2.6, 1.4], [0, 1.5]],
        base="top face",
        c="drw",
        src="T1+R28",
        tol=0.3,
    ),
    material="rubber-like plastic",
    colour="#1a1a1b",
    finish="satin black",
    motion=press,
    refs=[("T1", "circles"), ("C_JOG", "close up"), ("UDECK", "used unit")],
    build=["Turned dome."],
)
P.part(
    "key_dome_small",
    "CUE/LOOP CALL, MEMORY, FX SELECT and CH SELECT key",
    "button",
    dict(
        dia=t1(8.22, "CUE/LOOP CALL and MEMORY; FX SELECT and CH SELECT 8.44", 0.1),
        h=drw(1.45, "R28", "dome above the face", 0.2),
    ),
    dims=dict(opening_dia=t1(9.2, "edge of the hole", 0.4)),
    look=dict(type="button", style="round_icon", hole_dia=9.2),
    profile=dict(
        kind="revolve",
        rz=[[0, -2], [4.11, -2], [4.11, 0.6], [3.7, 1.05], [2.2, 1.38], [0, 1.45]],
        base="top face",
        c="drw",
        src="T1+R28",
        tol=0.25,
    ),
    material="rubber-like plastic",
    colour="#1a1a1b",
    finish="satin black",
    motion=press,
    refs=[("T1", "circles"), ("R28", "three domes"), ("UDECK", "used unit"), ("UMIX", "FX SELECT and CH SELECT")],
    build=["Turned dome."],
)
RK = dict(rz=[[0, -2], [6.1, -2], [6.1, 0.7], [5.6, 1.1], [0, 1.1]])
BEZ = dict(rz=[[6.4, -1], [7.5, -1], [7.5, 0.1], [7.2, 0.5], [6.7, 0.5], [6.4, 0.2], [6.4, -1]], metal=True, colour="#2a2a2c")


def ringkey(id, name, glow, extra, **k):
    P.part(
        id,
        name,
        "button",
        dict(dia=t1(12.22), h=photo(1.1, "HERO", "a little above its bright rim", 0.5)),
        dims=dict(opening_dia=t1(15.0, "outer edge of the rim"), rim_inner_dia=t1(12.8, "joint", 0.4)),
        look=dict(type="button", style="round_icon", hole_dia=15.0, **(dict(icon_light=glow) if glow else {})),
        profile=dict(
            kind="solids",
            what="flat round cap in a bevelled gloss rim",
            c="drw",
            src="T1+HERO",
            tol=0.4,
            base="top face",
            solids=[RK, BEZ] + extra,
        ),
        material="plastic, clear parts for the light",
        colour="#111112",
        finish="gloss black in a dark chromed rim",
        motion=press,
        build=["Turned cap.", "Turned rim."],
        **k,
    )


glowring = lambda c: [dict(rz=[[4.75, 1.1], [5.55, 1.1], [5.55, 1.14], [4.75, 1.14], [4.75, 1.1]], colour=c, glow=1.0)]
ringkey(
    "key_jogcut",
    "JOG CUTTER key",
    CYAN,
    glowring(CYAN),
    light=dict(colour="#111112", where="ring at the edge and the sign, blue"),
    refs=[("T1", "circles and sign"), ("C_JOG", "lit key close up"), ("UDECK", "unlit")],
)
ringkey(
    "key_deck",
    "DECK key",
    RED,
    glowring(RED),
    light=dict(colour="#111112", where="ring at the edge and the figure, red"),
    refs=[("T1", "circles and figure"), ("C_JOG", "lit key close up"), ("UDECK", "unlit")],
)
ringkey("key_shift", "SHIFT key", None, [], refs=[("T1", "circles"), ("TOP", "spun black top"), ("UDECK", "used unit")])
P.part(
    "key_play",
    "CUE and PLAY/PAUSE key",
    "button",
    dict(dia=t1(25.5, "cap inside the dark rim"), h=drw(1.7, "F26", "top above the face", 0.2)),
    dims=dict(opening_dia=t1(31.7, "outer edge of the rim"), top_dia=t1(22.81, "spun top"), rim_dia=t1(30.5)),
    look=dict(type="button", style="round_icon", hole_dia=31.7, icon_light=AMBER),
    profile=dict(
        kind="solids",
        what="large flat cap with a bevel, gloss rim round it",
        c="drw",
        src="T1+F26",
        tol=0.3,
        base="top face",
        solids=[
            dict(rz=[[0, -2], [12.75, -2], [12.75, 1.0], [11.4, 1.7], [0, 1.7]]),
            dict(
                rz=[[13.2, -1], [15.6, -1], [15.6, 0.1], [15.0, 0.5], [13.8, 0.5], [13.2, 0.1], [13.2, -1]],
                metal=True,
                colour="#232325",
            ),
        ],
    ),
    material="plastic",
    colour="#0d0d0e",
    finish="spun gloss black",
    motion=press,
    light=dict(colour="#0d0d0e", where="only the word or sign: CUE amber, PLAY/PAUSE green"),
    refs=[("T1", "circles"), ("F26", "from the front"), ("HERO", "at an angle"), ("UDECK", "used unit")],
    build=["Turned cap with a bevel.", "Turned rim."],
)
P.part(
    "key_onoff",
    "BEAT FX ON/OFF key",
    "button",
    dict(dia=t1(16.58), h=drw(1.9, "F26+R28", "height of its rim; the key is about level", 0.4)),
    dims=dict(opening_dia=t1(22.95, "outer edge of the rim"), rim_h=drw(1.7, "F26+R28", "rim above the face", 0.2)),
    look=dict(type="button", style="round_dome_lit", hole_dia=22.95, light=CYAN),
    profile=dict(
        kind="solids",
        what="round lit cap in a stepped black rim",
        c="drw",
        src="T1+F26",
        tol=0.3,
        base="top face",
        solids=[
            dict(rz=[[0, -2], [8.29, -2], [8.29, 1.3], [7.8, 1.8], [0, 1.95]], colour=CYAN, glow=1.0),
            dict(rz=[[8.74, -1], [11.5, -1], [11.5, 0.8], [10.9, 1.5], [9.6, 1.7], [8.74, 1.2], [8.74, -1]], colour="#121213"),
        ],
    ),
    material="milky plastic, black rim",
    colour="#e4e4e0",
    finish="satin, milky white when unlit",
    motion=press,
    light=dict(colour=CYAN, where="whole cap"),
    refs=[("T1", "circles"), ("F26", "rim from the front"), ("TOP", "lit key"), ("UMIX", "unlit")],
    build=["Turned cap.", "Turned rim."],
)


def flat(id, name, w, d, hw, hd, h, tone, r=0.8, **k):
    lt = k.pop("lit", None)
    src = k.pop("hs", "HERO")
    hn = k.pop("hn", "at an angle, as the mode keys")
    ht = k.pop("ht", 0.5)
    P.part(
        id,
        name,
        "button",
        dict(w=t1(w), d=t1(d), h=(drw if src in ("F26", "R28") else photo)(h, src, hn, ht), corner_r=t1(r, "drawn", 0.3)),
        dims=dict(opening_w=t1(hw), opening_d=t1(hd), opening_corner_r=t1(1.2, "drawn", 0.3)),
        look=dict(type="button", style="framed" if lt else "flat", **(dict(light=lt) if lt else dict(cap_color=tone))),
        profile=dict(
            kind="rounded box",
            inset=[[0, -2], [0, round(h - 0.35, 2)], [0.35, h]],
            base="top face",
            c="drw",
            src="T1+" + src,
            tol=0.3,
        ),
        motion=press,
        build=["Rounded cap, small bevel."],
        **k,
    )


flat(
    "key_load",
    "LOAD key",
    18.62,
    6.29,
    20.2,
    7.8,
    1.5,
    "#161617",
    material="plastic",
    colour="#161617",
    finish="satin black, white word",
    refs=[("T1", "outlines"), ("TOP", "from above"), ("HERO", "at an angle"), ("UMIX", "used unit")],
)
flat(
    "key_cue",
    "Headphones CUE key",
    18.62,
    6.29,
    20.2,
    7.8,
    1.5,
    AMBER,
    lit=AMBER,
    material="clear plastic with a black printed top",
    colour="#7d7d7b",
    finish="gloss",
    light=dict(colour=AMBER, where="border and word"),
    refs=[("T1", "outlines"), ("TOP", "lit"), ("HERO", "lit sides"), ("UMIX", "unlit: grey border")],
)
flat(
    "key_small",
    "BACK, VIEW and BEAT key",
    10.4,
    6.9,
    11.6,
    8.1,
    1.5,
    "#161617",
    material="plastic",
    colour="#161617",
    finish="satin black",
    refs=[("T1", "outlines"), ("TOP", "from above"), ("UMIX", "used unit")],
)
flat(
    "key_merge",
    "MERGE FX key",
    10.57,
    4.25,
    11.87,
    5.54,
    1.0,
    "#161617",
    r=2.0,
    hs="R28",
    hn="small bump beside the knob, 0.9 to 1.2",
    ht=0.3,
    material="plastic",
    colour="#161617",
    finish="gloss black",
    refs=[("T1", "outlines"), ("R28", "from the rear"), ("TOP", "from above"), ("NREAR", "new unit")],
)
flat(
    "key_mode",
    "Pad mode key",
    21.6,
    6.0,
    23.0,
    7.4,
    2.0,
    BLUE,
    lit=BLUE,
    hn="lit sides; the solved picture gives 2.0 +- .15 from marks",
    ht=0.4,
    material="clear plastic with a black printed top",
    colour="#8a8a8a",
    finish="gloss",
    light=dict(colour=BLUE, where="border and word"),
    refs=[("T1", "outlines"), ("HERO", "lit sides"), ("UDECK", "unlit: grey border")],
)
flat(
    "pad",
    "Performance pad",
    21.6,
    18.4,
    23.0,
    19.8,
    1.85,
    BLUE,
    r=1.3,
    lit=BLUE,
    hs="F26",
    hn="top above the face",
    ht=0.15,
    material="rubber on a clear frame",
    colour="#8a8a8a",
    finish="black satin top, clear border",
    light=dict(colour=BLUE, where="border"),
    refs=[("T1", "outlines"), ("F26", "four pads from the front"), ("HERO", "lit borders"), ("UDECK", "unlit")],
)
P.part(
    "key_sync",
    "BEAT SYNC key",
    "button",
    dict(dia=t1(11.07), h=photo(1.8, "HERO", "lit sides stand out of the oval field", 0.5)),
    dims=dict(opening_dia=t1(12.25), print_dia=t1(8.9, "black top inside the lit border")),
    look=dict(type="button", style="round_dome_lit", hole_dia=12.25, icon_light=WHITE, light="#e6e6e4"),
    profile=dict(
        kind="solids",
        what="turned cap",
        solids=[dict(rz=[[0, -2], [5.53, -2], [5.53, 1.4], [5.1, 1.8], [0, 1.8]], colour="#e6e6e4", glow=1.0)],
        base="top face",
        c="drw",
        src="T1+HERO",
        tol=0.4,
    ),
    material="clear plastic with a black printed top",
    colour="#8f8f8d",
    finish="gloss",
    motion=press,
    light=dict(colour="#8f8f8d", where="border and words, white"),
    refs=[("T1", "circles"), ("TOP", "lit"), ("HERO", "lit sides"), ("UDECK", "unlit")],
    build=["Turned cap with a printed top."],
)
P.part(
    "key_sync_master",
    "MASTER key of the deck",
    "button",
    dict(dia=t1(11.07), h=photo(1.8, "HERO", "lit sides stand out of the oval field", 0.5)),
    dims=dict(opening_dia=t1(12.25), print_dia=t1(8.9, "black top inside the lit border")),
    look=dict(type="button", style="round_dome_lit", hole_dia=12.25, icon_light=AMBER, light=AMBER),
    profile=dict(
        kind="solids",
        what="turned cap",
        solids=[dict(rz=[[0, -2], [5.53, -2], [5.53, 1.4], [5.1, 1.8], [0, 1.8]], colour=AMBER, glow=1.0)],
        base="top face",
        c="drw",
        src="T1+HERO",
        tol=0.4,
    ),
    material="clear plastic with a black printed top",
    colour="#8f8f8d",
    finish="gloss",
    motion=press,
    light=dict(colour="#8f8f8d", where="border and word, amber"),
    refs=[("T1", "circles"), ("TOP", "lit"), ("HERO", "lit sides"), ("UDECK", "unlit")],
    build=["Turned cap with a printed top."],
    same_as="key_sync",
)
P.part(
    "sync_field",
    "Oval field round BEAT SYNC and MASTER",
    "panel",
    dict(w=t1(31.3, "drawn", 0.3), d=t1(15.2, "drawn", 0.3), h=est(0.15, "shallow recess on the pictures", 0.3)),
    profile=dict(kind="outline from above", xy=rrect(31.3, 15.2, 7.55), h=0.1, base="top face", c="drw", src="T1", tol=0.3),
    look=dict(type="panel"),
    material="plastic",
    colour="#3c3d3f",
    finish="smooth darker grey, thin edge",
    refs=[("T1", "outline"), ("TOP", "from above"), ("HERO", "edge of the recess")],
    build=["Thin oval."],
)
P.part(
    "tempo_field",
    "Long field round the TEMPO slider",
    "panel",
    dict(w=t1(24.2), d=t1(82.9), h=est(0.1, "shallow recess on the pictures", 0.3)),
    dims=dict(outer_w=t1(25.1), outer_d=t1(83.7), corner_r=t1(3.0, "drawn", 0.3)),
    profile=dict(
        kind="outline from above",
        xy=rrect(24.2, 82.9, 3.0),
        holes=[rrect(3.1, 65.4, 0.3, 0.1, 0.16)],
        h=0.08,
        base="top face",
        c="drw",
        src="T1",
        tol=0.3,
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#48494b",
    finish="as the face, thin edge",
    refs=[("T1", "two outlines"), ("TOP", "from above"), ("HERO", "edge of the recess"), ("UDECK", "used unit")],
    build=["Thin rounded plate."],
)
P.part(
    "deck_switch",
    "Slide switch DECK 4 / SAMPLER",
    "switch",
    dict(w=t1(10.4, "window", 0.1), d=t1(6.9, "window", 0.1), h=drw(1.8, "F26+R28", "small part behind the knobs, unsure", 1.0)),
    dims=dict(opening_w=t1(10.4), opening_d=t1(6.9), knob_w=t1(4.8), knob_d=t1(4.9)),
    look=dict(type="switch", style="slide"),
    profile=dict(
        kind="solids",
        what="sunk window with a small block",
        c="drw",
        src="T1+TOP",
        tol=0.6,
        base="top face",
        solids=[
            dict(box=[10.3, 6.8, 0.4], at=[0, 0, -1.6], colour="#060607"),
            dict(box=[4.8, 4.9, 3.2], at=[-1.0, 0, -1.4], bevel=0.3),
            dict(box=[0.6, 3.0, 0.15], at=[-1.0, 0, 1.75], colour="#3c3c3e"),
        ],
    ),
    material="plastic",
    colour="#1c1c1d",
    finish="satin black",
    motion=dict(kind="slide", axis="x", travel_mm=est(3.5, "window less the block", 1)),
    refs=[("T1", "outlines"), ("TOP", "from above"), ("UMIX", "used unit"), ("NREAR", "at an angle")],
    build=["Window, block."],
)
P.part(
    "led_red",
    "Level light, red",
    "led",
    dict(w=t1(1.7, "lens between the two outlines", 0.3), d=t1(6.0, "lens", 0.3), h=est(0.1, "level with the face", 0.2)),
    dims=dict(opening_w=t1(2.42), opening_d=t1(6.72)),
    look=dict(type="led", style="bar", light="#ff3a3a"),
    profile=dict(kind="rounded box", inset=[[0, -0.6], [0, 0.1]], r=0.3, base="top face", c="drw", src="T1", tol=0.2),
    material="clear plastic",
    colour="#8a8d86",
    finish="satin",
    light=dict(colour="#ff3a3a", where="whole bar, red, the top one"),
    refs=[("T1", "outlines"), ("TOP", "lit"), ("UMIX", "unlit")],
    build=["Small bar."],
)
P.part(
    "led_amber",
    "Level light, amber",
    "led",
    dict(w=t1(1.7, "lens between the two outlines", 0.3), d=t1(6.0, "lens", 0.3), h=est(0.1, "level with the face", 0.2)),
    dims=dict(opening_w=t1(2.42), opening_d=t1(6.72)),
    look=dict(type="led", style="bar", light="#ff9e1e"),
    profile=dict(kind="rounded box", inset=[[0, -0.6], [0, 0.1]], r=0.3, base="top face", c="drw", src="T1", tol=0.2),
    material="clear plastic",
    colour="#8a8d86",
    finish="satin",
    light=dict(colour="#ff9e1e", where="whole bar, amber, the second and third"),
    refs=[("T1", "outlines"), ("TOP", "lit"), ("UMIX", "unlit")],
    build=["Small bar."],
    same_as="led_red",
)
P.part(
    "led_green",
    "Level light, green",
    "led",
    dict(w=t1(1.7, "lens between the two outlines", 0.3), d=t1(6.0, "lens", 0.3), h=est(0.1, "level with the face", 0.2)),
    dims=dict(opening_w=t1(2.42), opening_d=t1(6.72)),
    look=dict(type="led", style="bar", light="#b6f22a"),
    profile=dict(kind="rounded box", inset=[[0, -0.6], [0, 0.1]], r=0.3, base="top face", c="drw", src="T1", tol=0.2),
    material="clear plastic",
    colour="#8a8d86",
    finish="satin",
    light=dict(colour="#b6f22a", where="whole bar, green, the two lowest"),
    refs=[("T1", "outlines"), ("TOP", "lit"), ("UMIX", "unlit")],
    build=["Small bar."],
    same_as="led_red",
)


# ---- knobs and caps ------------------------------------------------------------------------------------------------------------
def flutes(n, r0, z0, r1, z1, R):
    lean, out = math.atan2(r0 - r1, z1 - z0), []
    for k in range(n):
        a = math.radians((k + 0.5) * 360 / n)
        u = (math.sin(a), -math.cos(a))
        out += [
            dict(
                cyl=[2 * R, round(z1 - z0 + 3, 2)],
                at=[round(u[0] * (r0 + R), 3), round(u[1] * (r0 + R), 3), z0],
                axis=[round(-u[0] * math.sin(lean), 4), round(-u[1] * math.sin(lean), 4), round(math.cos(lean), 4)],
                cut=True,
            )
        ]
    return out


def rib(L, w):
    return dict(pts=L, d=w, turn=90, colour="#ececea")


KN = [
    [3.5, 0],
    [7.4, 0],
    [7.8, 0.4],
    [7.8, 1.2],
    [7.45, 1.5],
    [7.45, 1.9],
    [7.2, 2.2],
    [6.95, 2.6],
    [6.1, 2.95],
    [5.75, 3.3],
    [5.3, 17.2],
    [4.95, 18.0],
    [4.5, 18.5],
    [0, 18.5],
]
KD = dict(material="plastic", colour="#0e0e0f", finish="satin black, spun metallic top, white pointer")
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(11.5, "F26", "fluted body near its foot", 0.3),
        skirt_dia=t1(15.62),
        h=drw(18.5, "F26+R28", "top above the face", 0.3),
        top_dia=drw(10.55, "F26", "fluted body near the top", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2c2c2e", body_color="#0e0e0f", ribs=12),
    dims=dict(
        pointer_top_above_panel=drw(19.2, "F26", "white rib", 0.2),
        pointer_w=t1(0.8, "drawn", 0.15),
        pointer_l=t1(6.8, "drawn", 0.2),
        flute_count=photo(12, "C_TOP", "scallops of the outline", 1),
    ),
    profile=dict(
        kind="solids",
        what="turned body on a stepped skirt, 12 hollow flutes, raised white pointer",
        c="drw",
        src="F26+R28+T1",
        tol=0.3,
        base="top face",
        solids=[dict(rz=KN)]
        + flutes(12, 5.3, 4.6, 5.0, 17.8, 1.5)
        + [
            rib(
                [[0.2, 18.2], [0.2, 19.2], [-4.0, 19.2], [-4.9, 18.7], [-5.5, 17.5], [-6.5, 3.0], [-5.6, 3.0], [-4.6, 17.9]], 0.85
            )
        ],
    ),
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "T1", "end marks 150 degrees to each side", 3)),
    refs=[
        ("F26", "side outline"),
        ("R28", "side outline from the rear"),
        ("T1", "plan"),
        ("HERO", "at an angle"),
        ("UMIX", "used unit"),
    ],
    detail=["The skirt is thin and lies almost on the face."],
    build=["Turn the outline.", "Cut 12 round flutes.", "Add the white rib over the top and down the side."],
    **KD,
)
FKN = [
    [2.0, 0],
    [2.0, 0.4],
    [7.84, 0.4],
    [7.84, 1.3],
    [7.2, 1.8],
    [6.1, 2.2],
    [5.75, 2.6],
    [5.4, 6.4],
    [5.0, 7.0],
    [4.6, 7.2],
    [0, 7.2],
]
P.part(
    "knob_front",
    "Knob on the front wall",
    "knob",
    dict(
        dia=drw(11.4, "F26", "fluted body", 0.3),
        skirt_dia=drw(15.68, "F26", "drawn", 0.1),
        protrude=t1(7.4, "in front of the wall, seen from above", 0.2),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2c2c2e", body_color="#0e0e0f", ribs=12),
    profile=dict(
        kind="solids",
        what="low knob with a skirt, 12 flutes and a white pointer",
        c="drw",
        src="F26+T1",
        tol=0.3,
        base="front wall",
        solids=[dict(rz=FKN)]
        + flutes(12, 5.1, 2.6, 4.9, 7.0, 1.4)
        + [dict(box=[0.8, 5.6, 0.25], at=[0, -2.9, 7.15], colour="#ececea")],
    ),
    motion=dict(kind="rotate", axis="y", range_deg=drw(300, "F26", "end marks", 3)),
    refs=[("F26", "from the front"), ("T1", "from above: 7.4 mm high"), ("C_FRONT", "maker picture"), ("UFRONT", "used unit")],
    build=["As the rotary knob, lower."],
    **KD,
)
BR = [[4, 0], [4, 0.5], [10.3, 0.5], [10.3, 1.1], [9.8, 1.5], [9.3, 11.0], [8.6, 11.9], [7.8, 12.2], [0, 12.2]]
P.part(
    "browse_knob",
    "Rotary selector",
    "encoder",
    dict(dia=t1(20.61, "foot"), h=drw(12.2, "F26+R28", "top above the face", 0.3), top_dia=t1(17.19)),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2c2c2e", ribs=16),
    dims=dict(opening_dia=t1(23.2, "dark ring round it"), rim_dia=t1(24.05)),
    profile=dict(
        kind="solids",
        what="wide fluted knob without a pointer",
        c="drw",
        src="F26+R28+T1",
        tol=0.35,
        base="top face",
        solids=[dict(rz=BR)] + flutes(16, 9.1, 3.0, 8.85, 11.6, 1.5),
    ),
    material="plastic",
    colour="#0e0e0f",
    finish="satin black, spun metallic top",
    motion=dict(kind="rotate + press", axis="z", range_deg=None, travel_mm=est(0.5, "push encoder", 0.3)),
    refs=[("F26", "between the faders"), ("R28", "from the rear"), ("T1", "plan"), ("UMIX", "used unit")],
    build=["Turn the outline, cut shallow flutes."],
)
MK = [
    [5, 0.2],
    [17.3, 0.2],
    [17.2, 0.8],
    [15.5, 15.4],
    [15.1, 16.5],
    [14.1, 17.1],
    [13.2, 17.1],
    [12.6, 16.5],
    [11.0, 16.1],
    [0, 15.7],
]
P.part(
    "merge_knob",
    "MERGE FX knob",
    "encoder",
    dict(
        dia=t1(34.6, "foot, between the circles 34.96 and 33.28", 0.5),
        h=drw(17.1, "F26+R28", "top above the face", 0.3),
        top_dia=drw(30.6, "F26", "edge near the top", 0.4),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#1a1a1b", ribs=40),
    dims=dict(dish_dia=t1(22.25, "sunk top"), dish_depth=est(1.2, "only seen as a highlight", 0.8)),
    profile=dict(
        kind="solids",
        what="large knob with fine ribs and a dished gloss top",
        c="drw",
        src="F26+R28+T1",
        tol=0.35,
        base="top face",
        solids=[dict(rz=MK)] + flutes(40, 16.65, 2.0, 15.3, 15.2, 0.8),
    ),
    material="plastic",
    colour="#121213",
    finish="satin black sides, gloss dished top",
    motion=dict(kind="rotate + press", axis="z", range_deg=None, travel_mm=est(0.8, "push encoder", 0.4)),
    refs=[
        ("F26", "behind the tempo cap"),
        ("R28", "from the rear"),
        ("T1", "plan"),
        ("C_MERGE", "close up"),
        ("NREAR", "new unit"),
    ],
    build=["Turn the outline, cut about 40 fine flutes."],
    unknown=["exact number of flutes"],
)
P.part(
    "merge_ring",
    "Light ring round the MERGE FX knob",
    "ring",
    dict(dia=t1(38.4), h=est(0.7, "low clear ring", 0.4)),
    dims=dict(inner_dia=t1(35.2, "foot of the knob", 0.4), black_edge_dia=t1(40.64)),
    profile=dict(
        kind="solids",
        what="clear ring in a black edge",
        c="drw",
        src="T1",
        tol=0.3,
        base="gloss field",
        solids=[
            dict(rz=[[17.5, 0], [19.2, 0], [19.2, 0.4], [18.7, 0.7], [17.5, 0.7], [17.5, 0]], colour="#2a5cff", glow=1.0),
            dict(rz=[[19.25, 0], [20.3, 0], [20.3, 0.2], [19.25, 0.4], [19.25, 0]], colour="#050506"),
        ],
    ),
    look=dict(type="ring"),
    material="milky plastic",
    colour="#b9bcc0",
    finish="satin",
    light=dict(colour="#2a5cff", where="whole ring"),
    refs=[("T1", "circles"), ("TOP", "lit"), ("C_MERGE", "lit, close up"), ("NREAR", "unlit")],
    build=["Turned ring."],
)
TCW = [
    [-8.5, 0.6],
    [-8.35, 3.0],
    [-7.2, 3.6],
    [-6.75, 11.6],
    [-6.2, 12.6],
    [6.2, 12.6],
    [6.75, 11.6],
    [7.2, 3.6],
    [8.35, 3.0],
    [8.5, 0.6],
]
TCN = [
    [-9.5, 0.6],
    [-9.5, 2.3],
    [-7.6, 3.2],
    [-5.2, 4.8],
    [-4.0, 7.2],
    [-3.1, 11.6],
    [-2.4, 12.6],
    [2.4, 12.6],
    [3.1, 11.6],
    [4.0, 7.2],
    [5.2, 4.8],
    [7.6, 3.2],
    [9.5, 2.3],
    [9.5, 0.6],
]
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=t1(17.06),
            d=t1(19.07),
            h=drw(12.6, "F26", "top above the face, right part free behind the pads", 0.4),
            color="#141416",
            finish="satin",
            line=True,
            line_color="#d8d8da",
        )
    ),
    look=dict(type="tempo_fader"),
    dims=dict(
        ridge_w=drw(13.4, "F26", "upper part", 0.4),
        foot_w=t1(17.06),
        ridge_d=photo(6.1, "T1+TOP", "flat middle, drawn 6.12", 0.5),
        line_w=photo(0.8, "TOP", "bright line across the ridge", 0.2),
    ),
    profile=dict(
        kind="two outlines",
        what="seen from the front and from the end; the hollow of the sides is read from the angled picture",
        wide=TCW,
        narrow=TCN,
        c="drw",
        src="F26+T1+HERO",
        tol=0.6,
        base="top face; the cap starts .6 mm above it",
    ),
    material="plastic",
    colour="#141416",
    finish="satin black, bright line",
    motion=dict(kind="slide", axis="y", travel_mm=drw(60, "T1", "end marks of the scale, 253.1 to 313.1", 0.3)),
    refs=[("F26", "from the front"), ("T1", "plan"), ("HERO", "at an angle"), ("UDECK", "used unit")],
    build=["Share body of both outlines."],
)
FH = drw(16.3, "F26", "front view: 65.65 to 66.0 above the desk", 0.3)
FCW = [
    [-10.3, 0.5],
    [-10.3, 0.9],
    [-10.15, 1.0],
    [-9.7, 15.4],
    [-9.2, 16.3],
    [9.2, 16.3],
    [9.7, 15.4],
    [10.15, 1.0],
    [10.3, 0.9],
    [10.3, 0.5],
]
FCN = [[-4.5, 0.5], [-3.1, 14.2], [-2.6, 16.3], [2.6, 16.3], [3.1, 14.2], [4.5, 0.5]]
P.part(
    "fader_cap",
    "Cap of the channel faders and the crossfader",
    "fader_cap",
    dict(cap=dict(w=t1(20.68), d=t1(9.06), h=FH, color="#161618", finish="satin", line=True, line_color="#f0f0ee")),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=drw(19.6, "F26", "near the top", 0.3), top_d=photo(5.2, "HERO", "flat top", 0.8), line_w=t1(1.05, "white insert")
    ),
    profile=dict(
        kind="two outlines",
        what="wide side from the front view, narrow side from plan and angled picture",
        wide=FCW,
        narrow=FCN,
        c="drw",
        src="F26+T1+HERO",
        tol=0.5,
        base="top face; the cap starts .5 mm above it",
    ),
    material="plastic",
    colour="#161618",
    finish="satin black, white line over the top and down both sides",
    motion=dict(kind="slide", travel_mm=drw(39, "T1", "scale 0 to 10: 237.1 to 276.1", 0.2)),
    refs=[("F26", "four caps from the front"), ("T1", "plan"), ("HERO", "at an angle"), ("UMIX", "used unit")],
    build=["Share body of both outlines.", "White line across the top and down both sides."],
)

# ---- jog ----------------------------------------------------------------------------------------------------------------------
# rim of the first pocket on the drawing: [turned from its middle in degrees, distance from the middle of the jog]
CX, CY = 124.67, 146.16
_q = [(math.degrees(math.atan2(x - CX, -(y - CY))), math.hypot(x - CX, y - CY)) for x, y in T["F5736"].pts]
_q = _q[:: max(1, len(_q) // 26)]
POCK = [(a, r) for a, r in _q]


def pocket(k, n=24):
    """a cutter square to the 45 degree side: a prism whose height runs up the slope and whose depth points into the rim"""
    a = math.radians(k * 360 / n)
    q = 1 / math.sqrt(2)
    lift = 5 - 2.6
    pts = [[round(r * math.sin(math.radians(t)), 3), round((94.0 - r * math.cos(math.radians(t))) / q, 3)] for t, r in POCK]
    R0, z0 = 94.0 + lift * q, 7.06 + lift * q
    return dict(
        pts=pts,
        d=10,
        at=[round(R0 * math.sin(a), 3), round(-R0 * math.cos(a), 3), round(z0, 3)],
        axis=[round(-math.sin(a) * q, 5), round(math.cos(a) * q, 5), round(q, 5)],
        cut=True,
    )


JR = [
    [72, -2.2],
    [103.0, -2.2],
    [103.6, -1.7],
    [103.6, -1.2],
    [102.3, -0.7],
    [101.06, 0],
    [86.9, 14.2],
    [86.4, 14.4],
    [72, 14.4],
    [72, -2.2],
]
P.part(
    "jog_rim",
    "Jog wheel: rim with 24 finger dents",
    "jog",
    dict(
        dia=t1(207.2, "foot of the rim; reviews say 206"),
        top_dia=drw(173.8, "F26+R28", "upper edge; 174.2 from above", 0.4),
        h=drw(16.9, "F26+R28", "top of the platter above the face", 0.3),
        recess_dia=t1(215.2),
        hub_dia=t1(80.5, "gloss window in the middle"),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_large dented rim",
        top_finish="grooved black",
        top_color="#262524",
        rim_color="#1c1b1d",
        hub_color="#050506",
        light="#e8e8ea",
    ),
    dims=dict(
        opening_dia=t1(215.2),
        dent_count=t1(24, "counted", 0),
        dent_pitch_deg=t1(15, "drawn", 0.1),
        dent_r0=t1(88.4),
        dent_r1=t1(101.4),
        dent_span_deg=t1(12.7, "drawn", 0.2),
        dent_depth=est(2.6, "read from light and shade", 1),
        slope_deg=drw(45, "F26+R28", "side of the rim", 1),
    ),
    profile=dict(
        kind="solids",
        what="45 degree cone with 24 dents",
        c="drw",
        src="F26+R28+T1",
        tol=0.4,
        base="top face",
        solids=[dict(rz=JR)] + [pocket(k) for k in range(24)],
    ),
    material="plastic",
    colour="#1c1b1d",
    finish="satin black, also in the dents; on the dark FLX6 the floors of the dents are bright gloss",
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "the platter is a touch sensor", 0.2)),
    refs=[
        ("F26", "side outline with the dents"),
        ("R28", "side outline"),
        ("T1", "plan"),
        ("HERO", "dents at an angle"),
        ("NREAR2", "new unit"),
        ("C_JOG", "dents of the dark FLX6"),
    ],
    build=["Turn the outline.", "Cut 24 dents with one slanted outline."],
)
P.part(
    "jog_plate",
    "Jog wheel: platter",
    "jog",
    dict(
        dia=drw(169.9, "F26+R28", "from the front; 170.7 from above", 0.5), h=drw(2.5, "F26+R28", "from the rim to the top", 0.2)
    ),
    dims=dict(top_dia=t1(168.1), window_dia=t1(80.5)),
    profile=dict(
        kind="solids",
        what="flat platter with a bright bevelled edge",
        c="drw",
        src="F26+R28+T1",
        tol=0.3,
        base="upper edge of the rim",
        solids=[
            dict(rz=[[0, 0], [84.6, 0], [84.6, 1.2], [84.0, 2.5], [0, 2.5]]),
            dict(rz=[[84.0, 0], [84.95, 0], [84.95, 1.4], [84.3, 2.1], [84.0, 2.1], [84.0, 0]], metal=True, colour="#8c8c8e"),
        ],
    ),
    look=dict(type="jog_plate"),
    material="clear sheet over a grooved print",
    colour="#242322",
    finish="gloss over fine record grooves",
    refs=[
        ("F26", "from the front"),
        ("T1", "circles"),
        ("TOP", "grooves and light"),
        ("UDECK", "used unit"),
        ("NREAR2", "new unit"),
    ],
    build=["Flat disc, bright edge, fine turned grooves in the material."],
)


def bar(r0, r1, w, a):
    t = math.radians(a)
    return [
        [round(x * math.cos(t) + y * math.sin(t), 3), round(x * math.sin(t) - y * math.cos(t), 3)]
        for x, y in ((-w / 2, r0), (w / 2, r0), (w / 2, r1), (-w / 2, r1))
    ]


def sector(r0, r1, a0, a1, cx=0.0, cy=0.0, n=9):
    return arc(cx, cy, r0, a0, a1, n) + arc(cx, cy, r1, a1, a0, n)


P.part(
    "jog_window",
    "Jog wheel: round window with the position marks",
    "display",
    dict(dia=t1(80.5), h=est(0.1, "flush", 0.1)),
    dims=dict(
        mark_count=t1(72, "counted from the pitch of 5 degrees", 0),
        mark_r0=t1(18.8),
        mark_r1=t1(31.8),
        ring_1=t1(16.6, "six arcs, 1.7 wide, middle radius", 0.1),
        ring_2=t1(11.1, "six arcs, 2.5 wide, middle radius", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="gloss disc with 72 fine marks and two broken rings",
        c="drw",
        src="T1",
        tol=0.15,
        base="platter",
        solids=[dict(cyl=[80.5, 0.06])]
        + [
            dict(
                xy=bar(18.8, 31.8, 1.0, 2.5 + 5 * k),
                h=0.03,
                at=[0, 0, 0.06],
                colour=RED if k in (65, 66) else "#8d8d90",
                glow=1.0 if k in (65, 66) else 0.25,
            )
            for k in range(72)
        ]
        + [
            dict(xy=sector(q0, q1, 60 * k - w, 60 * k + w), h=0.03, at=[0, 0, 0.06], colour="#b6b6b8", glow=0.3)
            for q0, q1, w in ((15.7, 17.3, 27.3), (9.8, 12.4, 26.2))
            for k in range(6)
        ],
    ),
    look=dict(type="display", style="round window"),
    material="clear sheet",
    colour="#050506",
    finish="high gloss black",
    light=dict(colour="#050506", where="72 marks: grey when idle, two red ones show the place of the record"),
    refs=[("T1", "all marks"), ("TOP", "window with two red marks"), ("HERO", "at an angle"), ("UDECK", "unlit")],
    build=["Black disc, marks a hair above it."],
)
P.part(
    "jog_dish",
    "Dish round the jog wheel",
    "panel",
    dict(dia=t1(216.06), h=est(4.4, "dark on every picture", 2)),
    profile=dict(
        kind="solids",
        what="black ring that slopes down to the rim, with a bright edge",
        c="est",
        src="TOP+HERO",
        tol=2,
        base="its underside, 4.2 mm under the face",
        solids=[
            dict(rz=[[88, 0], [103.9, 0], [107.0, 3.6], [107.0, 4.2], [106.4, 4.2], [103.0, 0.9], [88, 0.9], [88, 0]]),
            dict(
                rz=[[107.0, 3.4], [108.0, 3.4], [108.0, 4.3], [107.4, 4.4], [107.0, 4.2], [107.0, 3.4]],
                metal=True,
                colour="#5c5d60",
            ),
        ],
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#09090a",
    finish="gloss black, bright edge at the front",
    refs=[("T1", "circles 216.06 and 215.2"), ("TOP", "dark ring"), ("HERO", "bright edge")],
    build=["Turned ring."],
    unknown=["depth"],
)


# ---- sockets -------------------------------------------------------------------------------------------------------------------
def rca(id, name, colour, code, **k):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(8.52, "R28", "metal barrel", 0.15), protrude=t1(3.75, "behind the wall, seen from above", 0.2)),
        look=dict(type="socket", style=f"rca_{colour}"),
        dims=dict(
            wall_hole_dia=drw(11.99, "R28", "drawn", 0.15),
            insert_dia=drw(6.67, "R28", "coloured insert", 0.15),
            hole_dia=drw(4.4, "R28", "hole for the pin", 0.3),
        ),
        profile=dict(
            kind="solids",
            what="metal barrel in a dark hole, coloured insert, hole for the pin",
            c="drw",
            src="R28+T1",
            tol=0.3,
            base="rear wall",
            solids=[
                dict(rz=[[1.8, 0.6], [3.32, 0.6], [3.32, 3.5], [1.8, 3.5], [1.8, 0.6]], colour=code),
                dict(cyl=[11.9, 0.1], colour="#050506"),
                dict(
                    rz=[[3.32, 0], [4.26, 0], [4.26, 3.5], [4.0, 3.75], [3.45, 3.75], [3.32, 3.6], [3.32, 0]],
                    metal=True,
                    colour="#cfcfd2",
                ),
                dict(cyl=[4.4, 0.1], at=[0, 0, 0.9], colour="#050506"),
            ],
        ),
        material="nickel plated barrel, plastic insert",
        colour=code,
        finish="bright metal",
        standard="rca-panel",
        refs=[("R28", "circles"), ("T1", "how far it stands out"), ("C_REAR", "straight on"), ("UREAR", "used unit")],
        build=["Barrel, insert, hole."],
        **k,
    )


rca("rca_white", "RCA socket, left channel", "white", "#ecebe4")
rca("rca_red", "RCA socket, right channel", "red", "#d0202c", same_as="rca_white")


def blob(pts):
    return pts


PL = arc(-7.09, 0, 6.6, 180, 330, 12) + arc(0, -7.24, 3.6, -60, 60, 8) + arc(7.09, 0, 6.6, 30, 180, 12)
P.part(
    "rca_plate",
    "Plate of an RCA pair with its screw",
    "plate",
    dict(
        w=drw(27.4, "R28", "drawn", 0.3),
        hgt=drw(17.7, "R28", "drawn", 0.3),
        protrude=est(0.1, "a flush metal plate or a shallow recess", 0.5),
    ),
    look=dict(type="bracket"),
    dims=dict(
        screw_dia=drw(4.4, "R28", "drawn", 0.15),
        pair_pitch=drw(14.18, "R28", "between the two sockets", 0.1),
        screw_above_sockets=drw(7.04, "R28", "drawn", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="clover shaped plate; own y runs down",
        c="drw",
        src="R28+C_REAR",
        tol=0.4,
        base="rear wall",
        solids=[
            dict(xy=PL, h=0.06),
            dict(cyl=[5.2, 0.05], at=[0, -7.04, 0.06], colour="#0a0a0b"),
            dict(cyl=[4.4, 0.5], at=[0, -7.04, 0.06], bevel=0.3, metal=True, colour="#3a3a3c"),
            dict(box=[2.8, 0.7, 1], at=[0, -7.04, 0.35], cut=True),
            dict(box=[0.7, 2.8, 1], at=[0, -7.04, 0.35], cut=True),
        ],
    ),
    material="plastic or metal plate",
    colour="#8f9294",
    finish="light grey",
    refs=[("R28", "outline"), ("C_REAR", "straight on"), ("UREAR", "used unit")],
    build=["Outline, screw."],
)
P.part(
    "jack_mic",
    "6.35 mm microphone socket",
    "socket",
    dict(dia=drw(10.8, "R28", "nose", 0.2), protrude=t1(2.55, "behind the wall, seen from above", 0.2)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        wall_hole_dia=drw(12.6, "R28", "drawn", 0.15),
        ring_outer_dia=photo(9.3, "C_REAR", "gold ring", 0.3),
        hole_dia=drw(7.0, "R28", "hole", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="black nose with a gold ring in a dark hole",
        c="drw",
        src="R28+T1+C_REAR",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(cyl=[10.8, 2.4], bevel=0.3, colour="#2a2a2c"),
            dict(cyl=[12.6, 0.1], colour="#050506"),
            dict(cyl=[9.3, 2.5], metal=True, colour="#c9a24a"),
            dict(cyl=[6.6, 6], at=[0, 0, 0.3], cut=True),
        ],
    ),
    material="black plastic, gold plated ring",
    colour="#2a2a2c",
    finish="satin, bright ring",
    standard="jack-6.35-panel",
    refs=[("R28", "circles"), ("C_REAR", "straight on"), ("UREAR6", "close up"), ("UREAR", "used unit")],
    build=["Nose, ring, hole."],
)
P.part(
    "knob_att",
    "MIC ATT. knob",
    "knob",
    dict(dia=drw(6.5, "R28", "drawn", 0.2), protrude=t1(3.75, "behind the wall, seen from above", 0.2)),
    look=dict(type="knob", style="slotted shaft", cap_color="#1a1a1b"),
    dims=dict(wall_hole_dia=drw(8.1, "R28", "drawn", 0.15)),
    profile=dict(
        kind="solids",
        what="small shaft with a slot at its edge",
        c="drw",
        src="R28+T1",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(cyl=[8.1, 0.1], colour="#050506"),
            dict(cyl=[6.4, 3.75], bevel=0.4),
            dict(box=[0.7, 2.0, 0.6], at=[1.0, 1.6, 3.4], turn=-30, cut=True),
        ],
    ),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black",
    motion=dict(kind="rotate", axis="y", range_deg=drw(295, "R28", "ends of the printed arc", 8)),
    refs=[("R28", "circles and pointer"), ("T1", "how far it stands out"), ("C_REAR", "straight on"), ("UREAR6", "close up")],
    build=["Short cylinder with a slot."],
)
US = (
    [[-6.9, 9.0], [-6.9, -3.0], [-6.5, -3.4], [-3.4, -3.4]]
    + arc(0, -5.43, 3.6, -100, 100, 10)
    + [[3.4, -3.4], [6.5, -3.4], [6.9, -3.0], [6.9, 9.0]]
)
P.part(
    "usb_b",
    "USB type B socket with its plate",
    "socket",
    dict(
        w=drw(13.9, "R28", "plate", 0.15),
        hgt=drw(18.0, "R28", "plate with the ear for its screw", 0.15),
        protrude=est(0.15, "plate level with the wall", 0.5),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        mouth_w=drw(9.0, "R28", "mouth", 0.15), mouth_h=drw(8.5, "R28", "mouth", 0.15), screw_dia=drw(5.0, "R28", "drawn", 0.15)
    ),
    profile=dict(
        kind="solids",
        what="plate with a round ear, screw, mouth with two cut corners, tongue; own y runs down",
        c="drw",
        src="R28+C_REAR",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(xy=US, h=0.1),
            dict(
                xy=[[-4.5, 6.9], [-4.5, 0.5], [-2.2, -1.6], [2.2, -1.6], [4.5, 0.5], [4.5, 6.9]],
                h=0.05,
                at=[0, 0, 0.1],
                colour="#0c0c0d",
            ),
            dict(box=[6.0, 3.5, 0.04], at=[0, 2.7, 0.15], colour="#4a4a4c"),
            dict(cyl=[5.0, 0.5], at=[0, -5.43, 0.1], bevel=0.3, metal=True, colour="#3a3a3c"),
            dict(box=[3.0, 0.7, 1], at=[0, -5.43, 0.4], cut=True),
            dict(box=[0.7, 3.0, 1], at=[0, -5.43, 0.4], cut=True),
        ],
    ),
    material="plate, metal shell",
    colour="#aab0b2",
    finish="light grey",
    standard="usb-b-panel",
    refs=[("R28", "plate, screw and mouth"), ("C_REAR", "straight on"), ("UREAR", "used unit"), ("NREAR", "at an angle")],
    build=["Plate, screw, mouth, tongue."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=drw(2.9, "R28", "slot", 0.1), hgt=drw(6.9, "R28", "slot", 0.1), protrude=est(0.05, "a hole in the wall", 0.1)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        what="slot",
        c="drw",
        src="R28",
        tol=0.15,
        base="rear wall",
        solids=[dict(box=[2.9, 6.9, 0.05], r=0.2, colour="#020202")],
    ),
    material="hole",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("R28", "outline"), ("C_REAR", "straight on"), ("UREAR6", "close up")],
    build=["Dark slot."],
)
P.part(
    "rear_screw",
    "Screw in the rear wall",
    "screw",
    dict(dia=drw(6.1, "R28", "head", 0.15), protrude=est(0.3, "sunk in a hole of 7.3 mm", 0.6)),
    dims=dict(hole_dia=drw(7.3, "R28", "drawn", 0.15)),
    profile=dict(
        kind="solids",
        what="round head with a cross in a sunk hole",
        c="drw",
        src="R28",
        tol=0.3,
        base="rear wall",
        solids=[
            dict(cyl=[7.4, 0.05], colour="#050506"),
            dict(cyl=[6.1, 0.6], bevel=0.4, metal=True, colour="#3f3f41"),
            dict(box=[3.8, 0.9, 1], at=[0, 0, 0.3], cut=True),
            dict(box=[0.9, 3.8, 1], at=[0, 0, 0.3], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3f3f41",
    finish="black plated",
    refs=[("R28", "two screws"), ("C_REAR", "straight on"), ("UREAR", "used unit")],
    build=["Head with a cross."],
)
P.part(
    "jack_635",
    "6.35 mm headphone socket",
    "socket",
    dict(dia=drw(10.9, "F26", "outer ring", 0.15), protrude=t1(1.3, "in front of the wall, seen from above", 0.2)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(ring_outer_dia=photo(9.9, "C_FRONT", "gold ring", 0.3), hole_dia=drw(7.0, "F26", "dark hole", 0.3)),
    profile=dict(
        kind="solids",
        what="black collar, gold ring, hole",
        c="drw",
        src="F26+T1+C_FRONT",
        tol=0.25,
        base="front wall",
        solids=[
            dict(cyl=[10.9, 1.3], bevel=0.3),
            dict(cyl=[9.9, 1.4], bevel=0.2, metal=True, colour="#cdb274"),
            dict(cyl=[7.0, 4], at=[0, 0, 0.2], cut=True),
        ],
    ),
    material="plastic, gold plated ring",
    colour="#111112",
    finish="satin, bright ring",
    standard="jack-6.35-panel",
    refs=[("F26", "circles"), ("T1", "how far it stands out"), ("C_FRONT", "straight on"), ("UFRONT", "used unit")],
    build=["Collar, ring, hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=drw(7.2, "F26", "outer ring", 0.15), protrude=est(0.3, "nearly flush", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=drw(3.8, "F26", "drawn", 0.2)),
    profile=dict(
        kind="solids",
        what="black bush with a hole",
        c="drw",
        src="F26+C_FRONT",
        tol=0.2,
        base="front wall",
        solids=[
            dict(cyl=[7.2, 0.3], bevel=0.1, colour="#3a3a3c"),
            dict(cyl=[5.6, 0.35], colour="#4c4c4e"),
            dict(cyl=[3.7, 2], at=[0, 0, 0.1], cut=True),
        ],
    ),
    material="black plastic",
    colour="#3a3a3c",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("F26", "circles"), ("C_FRONT", "straight on"), ("UFRONT", "used unit")],
    build=["Bush, hole."],
)

# ---- placement ----------------------------------------------------------------------------------------------------------------
P.place("case_top", "case", 338.0, 166.9, 0)
P.place("case_bottom", "case.bottom", 338.0, 166.9, 0, parent="case")
P.place("top_cover", "case.face", 338.0, 166.9, float(H) - 2.0, parent="case")
un = lambda v, n="photo of the underside, 4.5 px per mm from the width of the middle foot", t=3: photo(v, "UBOT", n, t)
P.place("foot", "foot_middle", drw(338.0, "C_FRONT", "middle of the unit", 1), un(135.6), 0, parent="case.bottom")
FY = "near the edge: seen from the front and from the rear the corner feet stand out in full (1.9 mm), the middle one, 136 mm in, only .6 to .8 mm; the exact place is on no picture"
for n, x, y in (
    ("rear_left", 64.4, 24.0),
    ("rear_right", 611.6, 24.0),
    ("front_left", 64.4, 300.0),
    ("front_right", 611.6, 300.0),
):
    P.place("foot", f"foot_{n}", drw(x, "F26+R28", "drawn", 0.3), est(y, FY, 15), 0, parent="case.bottom")
P.place("type_plate", "bottom.plate", un(338.4), un(66.7), round(1.9 - 0.15, 2), parent="case.bottom")
P.place("fx_strip", "top.fx_strip", t1(411.09), t1(167.04), 0, on_top=True, parent="case")
DX = 426.25
KO = dict(reloop=("RELOOP/EXIT", 3), call_back=("CUE/LOOP CALL", 4), call_next=("CUE/LOOP CALL", 5), memory=("MEMORY", 6))
for s, dx, nn in (("deck_left", 0.0, "3"), ("deck_right", DX, "4")):
    X = lambda v: t1(round(v + dx, 2))
    L = lambda v: round(v + dx, 2)
    P.put("key_loop", f"{s}.in", (X(22.10), t1(20.48)), s, "Loop in, 4 beat loop", label="IN", manual_ref="deck 1")
    P.put("key_loop", f"{s}.out", (X(47.62), t1(20.48)), s, "Loop out", label="OUT", manual_ref="deck 2")
    P.put("key_dome", f"{s}.reloop", (X(72.94), t1(20.48)), s, "Reloop/exit", label="RELOOP/EXIT", manual_ref="deck 3")
    for id, x, n, k in (
        ("call_back", 103.86, "Cue/loop call, back", 4),
        ("call_next", 124.88, "Cue/loop call, forward", 5),
        ("memory", 145.89, "Memory", 6),
    ):
        P.put(
            "key_dome_small",
            f"{s}.{id}",
            (X(x), t1(20.48)),
            s,
            n,
            manual_ref=f"deck {k}",
            **(dict(label="MEMORY") if id == "memory" else {}),
        )
    P.put("key_jogcut", f"{s}.jog_cutter", (X(47.57), t1(49.22)), s, "Jog cutter", label="JOG CUTTER", manual_ref="deck 22")
    P.put("key_deck", f"{s}.deck", (X(22.07), t1(76.86)), s, f"Deck {nn}", label="DECK", manual_ref="deck 21")
    P.put("key_shift", f"{s}.shift", (X(22.07), t1(227.64)), s, "Shift", label="SHIFT", manual_ref="deck 19")
    P.put("jog_rim", f"{s}.jog", (X(124.67), t1(146.16)), s, "Jog wheel", manual_ref="deck 20")
    P.place("jog_plate", f"{s}.jog_plate", L(124.67), 146.16, 14.4, on_top=True, parent=f"{s}.jog")
    P.place("jog_window", f"{s}.jog_window", L(124.67), 146.16, 16.9, on_top=True, parent=f"{s}.jog")
    P.place("jog_dish", f"{s}.jog_dish", L(124.67), 146.16, -4.2, on_top=True, parent="case")
    P.place("merge_field", f"{s}.merge_field", X(220.39), t1(37.23), 0, on_top=True, parent="case")
    P.place("merge_ring", f"{s}.merge_ring", L(220.38), 45.99, 0.3, on_top=True, parent="case")
    P.put("key_merge", f"{s}.merge_select", (X(204.88), t1(15.02)), s, "Merge FX select", manual_ref="deck 7")
    P.put(
        "merge_knob",
        f"{s}.merge",
        (X(220.38), t1(45.99)),
        s,
        "Merge FX: press to start, turn",
        label="MERGE FX",
        manual_ref="deck 8",
    )
    P.put("key_play", f"{s}.cue", (X(31.41), t1(267.93)), s, "Cue", manual_ref="deck 18")
    P.put("key_play", f"{s}.play", (X(31.41), t1(307.74)), s, "Play/pause", label="PLAY/PAUSE", manual_ref="deck 17")
    for k, (x, n, o) in enumerate(
        (
            (84.26, "HOT CUE", "KEYBOARD"),
            (111.16, "PAD FX", "KEY SHIFT"),
            (138.07, "BEAT JUMP", "BEAT LOOP"),
            (164.97, "SAMPLER", "SP. SCRATCH"),
        )
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{k + 1}",
            (X(x), t1(268.30)),
            s,
            n.capitalize() + " mode",
            sublabel=o,
            manual_ref=f"deck {12 + k}",
        )
        for j, y in enumerate((286.65, 310.63)):
            P.put("pad", f"{s}.pad_{k + 1 + 4 * j}", (X(x), t1(y)), s, f"Pad {k + 1 + 4 * j}", manual_ref="deck 16")
    P.place("sync_field", f"{s}.sync_field", L(224.2), 227.8, 0, on_top=True, parent="case")
    P.place("tempo_field", f"{s}.tempo_field", L(224.08), 283.14, 0, on_top=True, parent="case")
    P.put("key_sync", f"{s}.beat_sync", (X(216.15), t1(227.77)), s, "Beat sync", manual_ref="deck 9")
    P.put("key_sync_master", f"{s}.sync_master", (X(232.29), t1(227.77)), s, "Sync master", manual_ref="deck 10")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (X(224.18), t1(283.03)),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=L(224.18), y0=250.6, y1=316.0, w=3.1),
        manual_ref="deck 11",
    )
CH = ((3, 266.05), (1, 302.03), (2, 338.02), (4, 374.01))
for c, x in CH:
    P.put("key_load", f"mixer.load_{c}", (t1(round(x + 0.15, 2)), t1(53.52)), "mixer", f"Load, deck {c}", manual_ref="browser")
    for i, y, n in (
        ("trim", 76.72, "TRIM"),
        ("hi", 103.39, "HI"),
        ("mid", 130.07, "MID"),
        ("low", 156.75, "LOW"),
        ("filter", 184.42, "FILTER"),
    ):
        P.put("knob", f"mixer.{i}_{c}", (t1(x), t1(y)), "mixer", f"{n}, channel {c}", label=n, manual_ref="mixer")
    P.put(
        "key_cue",
        f"mixer.cue_{c}",
        (t1(round(x + 0.12, 2)), t1(216.59)),
        "mixer",
        f"Headphones cue, channel {c}",
        manual_ref="mixer",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (t1(round(x - 0.04, 2)), t1(256.6)),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=x, y0=234.1, y1=278.6, w=3.1),
        manual_ref="mixer",
    )
    for k, (pc, col) in enumerate(
        (("led_red", RED), ("led_amber", AMBER), ("led_amber", AMBER), ("led_green", "#b6f22a"), ("led_green", "#b6f22a"))
    ):
        P.put(
            pc,
            f"mixer.level_{c}_{5 - k}",
            (t1(round(x - 14.18, 2)), t1(round(92.19 + 8.5075 * k, 2))),
            "mixer",
            f"Level light {5 - k}, channel {c}",
            light=col,
            manual_ref="mixer",
        )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (t1(319.99), t1(313.5)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=t1(9.06, "turned by 90 degrees"),
        d=t1(20.68, "turned by 90 degrees"),
        h=FH,
        color="#161618",
        finish="satin",
        line=True,
        line_color="#f0f0ee",
    ),
    slot=dict(y=313.57, x0=297.7, x1=342.8, w=3.1),
    manual_ref="mixer",
)
P.put("browse_knob", "browser.select", (t1(320.15), t1(24.23)), "browser", "Browse, press to go on", manual_ref="browser")
P.put("key_small", "browser.back", (t1(291.7), t1(23.8)), "browser", "Back", manual_ref="browser")
P.put("key_small", "browser.view", (t1(348.28), t1(23.95)), "browser", "View", manual_ref="browser")
P.put("deck_switch", "browser.deck4", (t1(373.6), t1(24.06)), "browser", "Channel 4: deck or sampler", manual_ref="mixer")
P.put("knob", "fx.master_level", (t1(411.0), t1(28.78)), "fx", "Master level", label="LEVEL", manual_ref="mixer")
P.put("key_cue", "fx.master_cue", (t1(411.2), t1(53.53)), "fx", "Headphones cue, master", manual_ref="mixer")
P.put("knob", "fx.booth_level", (t1(410.92), t1(76.72)), "fx", "Booth level", label="BOOTH LEVEL", manual_ref="mixer")
P.put("key_dome_small", "fx.fx_select", (t1(410.89), t1(137.65)), "fx", "Beat FX select", label="FX SELECT", manual_ref="effects")
P.put(
    "key_dome_small",
    "fx.ch_select",
    (t1(410.89), t1(173.01)),
    "fx",
    "Beat FX channel select",
    label="CH SELECT",
    manual_ref="effects",
)
P.put("key_small", "fx.beat_down", (t1(403.5), t1(216.35)), "fx", "Beat, shorter", sublabel="AUTO", manual_ref="effects")
P.put("key_small", "fx.beat_up", (t1(418.32), t1(216.35)), "fx", "Beat, longer", sublabel="TAP", manual_ref="effects")
P.put("knob", "fx.level_depth", (t1(410.92), t1(247.89)), "fx", "Beat FX level/depth", label="LEVEL/DEPTH", manual_ref="effects")
P.put(
    "key_onoff",
    "fx.on_off",
    (t1(410.89), t1(283.29)),
    "fx",
    "Beat FX on/off",
    label="ON/OFF",
    sublabel="RELEASE FX",
    manual_ref="effects",
)
rr = lambda x, z: (
    drw(round(676 - x, 2), "R28", "drawn", 0.2),
    drw(round(z + 0.15, 2), "R28", "drawn; heights fitted to the top face", 0.25),
)
for n, a, b in (("master", 259.06, 273.24), ("booth", 294.72, 308.91)):
    P.put(
        "rca_red",
        f"rear.{n}_r",
        rr(a, 20.71),
        "rear",
        f"{n.capitalize()}, right",
        face="rear",
        label="R",
        style="rca_red",
        manual_ref="rear",
    )
    P.put(
        "rca_white",
        f"rear.{n}_l",
        rr(b, 20.71),
        "rear",
        f"{n.capitalize()}, left",
        face="rear",
        label="L",
        style="rca_white",
        manual_ref="rear",
    )
    P.place(
        "rca_plate",
        f"rear.{n}_plate",
        drw(round(676 - (a + b) / 2, 2), "R28", "drawn", 0.2),
        0,
        drw(20.86, "R28", "drawn", 0.25),
        face="rear",
        parent="case",
    )
P.put("knob_att", "rear.mic_att", rr(374.1, 20.71), "rear", "Microphone attenuator", face="rear", label="ATT.", manual_ref="rear")
P.put(
    "jack_mic", "rear.mic", rr(396.44, 20.71), "rear", "Microphone in, balanced", face="rear", label="BALANCED", manual_ref="rear"
)
P.put("usb_b", "rear.usb", rr(427.94, 22.51), "rear", "USB, to the computer", face="rear", label="USB", manual_ref="rear")
P.put("kensington", "rear.lock", rr(465.88, 25.19), "rear", "Kensington security slot", face="rear", manual_ref="rear")
for i, x in enumerate((236.97, 450.23)):
    P.place(
        "rear_screw",
        f"rear.screw_{i + 1}",
        drw(round(676 - x, 2), "R28", "drawn", 0.2),
        0,
        drw(20.86, "R28", "drawn", 0.25),
        face="rear",
        parent="case",
    )
ff = lambda x, z: (drw(x, "F26", "drawn", 0.2), drw(z, "F26", "drawn", 0.25))
P.put("jack_635", "front.phones_635", ff(124.74, 22.98), "front", "Headphones, 6.35 mm", face="front", manual_ref="front 1")
P.put("jack_35", "front.phones_35", ff(151.63, 22.98), "front", "Headphones, 3.5 mm", face="front", manual_ref="front 1")
for id, x, n, l, k in (
    ("phones_level", 186.57, "Headphones level", "LEVEL", 2),
    ("phones_mix", 212.52, "Headphones mix", "MIX", 3),
    ("mic_level", 245.71, "Microphone level", "LEVEL", 4),
):
    P.put("knob_front", f"front.{id}", ff(x, 22.95), "front", n, face="front", label=l, manual_ref=f"front {k}")

# ---- printing ----------------------------------------------------------------------------------------------------------------------------------
PW, INK, GL = "#e2e2e0", "#232324", dict(level=0.35)


def bx(cx, cy, w, h):
    return [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)]


def say(t, cx, cy, w, h, s="T1", **k):
    P.print("printed_text", bx(cx, cy, w, h), s, text=t, size_mm=k.pop("size_mm", h), color=k.pop("color", PW), **k)


def around(cx, cy, r):
    return bx(cx, cy, 2 * r, 2 * r)


def poly(pts, icon, s="T1", color=PW, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_icon",
        [round(min(xs), 2), round(min(ys), 2), round(max(xs), 2), round(max(ys), 2)],
        s,
        icon=icon,
        outline=[[round(x, 2), round(y, 2)] for x, y in pts],
        color=color,
        **k,
    )


def rr_(cx, cy, w, h, r):
    return (
        arc(cx - w / 2 + r, cy - h / 2 + r, r, -90, 0, 4)
        + arc(cx + w / 2 - r, cy - h / 2 + r, r, 0, 90, 4)
        + arc(cx + w / 2 - r, cy + h / 2 - r, r, 90, 180, 4)
        + arc(cx - w / 2 + r, cy + h / 2 - r, r, 180, 270, 4)
    )


def field(t, cx, cy, w, h, tw, th, **k):
    poly(rr_(cx, cy, w, h, 0.9), "field", note="white field with dark letters")
    say(t, cx, cy, tw, th, color=INK, **k)


def frame(t, cx, cy, w, h, tw, th, icon=None, **k):
    P.print("printed_frame", bx(cx, cy, w, h), "T1", line_mm=0.27, corner_r=0.35, color=PW, **k)
    if t:
        say(t, cx, cy, tw, th, **k)


def line(x0, y0, x1, y1, w=0.5, s="T1", **k):
    P.print(
        "printed_line",
        [
            round(min(x0, x1) - (w / 2 if x0 == x1 else 0), 2),
            round(min(y0, y1) - (w / 2 if y0 == y1 else 0), 2),
            round(max(x0, x1) + (w / 2 if x0 == x1 else 0), 2),
            round(max(y0, y1) + (w / 2 if y0 == y1 else 0), 2),
        ],
        s,
        points=[[x0, y0], [x1, y1]],
        line_mm=w,
        color=k.pop("color", PW),
        **k,
    )


def path(pts, w=0.3, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_path",
        [round(min(xs), 2), round(min(ys), 2), round(max(xs), 2), round(max(ys), 2)],
        "T1",
        points=[[round(a, 2), round(b, 2)] for a, b in pts],
        line_mm=w,
        color=k.pop("color", PW),
        **k,
    )


def dots(cx, cy, r, angs, d=1.0, s="T1", **k):
    p = [arc(cx, cy, r, a, a, 1)[0] for a in angs]
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    P.print(
        "printed_dots",
        [round(min(xs) - d / 2, 2), round(min(ys) - d / 2, 2), round(max(xs) + d / 2, 2), round(max(ys) + d / 2, 2)],
        s,
        points=[[round(a, 2), round(b, 2)] for a, b in p],
        dot_mm=d,
        color=PW,
        **k,
    )


def ticks(cx, cy, r0, r1, marks, s="T1", **k):
    P.print("printed_ticks", around(cx, cy, r1), s, centre=[cx, cy], r0=r0, r1=r1, marks=marks, color=PW, **k)


def halves(cx, cy, r0, r1, a0, a1, grow=0.0, **k):
    for q in (1, -1):
        poly(
            [
                [cx + q * (x - cx), y]
                for x, y in arc(cx, cy, r0, a0, a1, 16)
                + [
                    arc(cx, cy, r1 - grow * (1 - u / 16), a, a, 1)[0]
                    for u, a in [(16 - j, a1 + (a0 - a1) * j / 16) for j in range(17)]
                ]
            ],
            "half ring",
            note="scale round the knob",
            **k,
        )


EQA = [-119, -89, -59, -29, 30, 59, 89, 119]
poly(
    [[243.9, 3.4], [246.4, 3.4], [246.4, 332.4], [243.9, 332.4]][:0]
    or [[245.95, 3.4], [246.45, 3.4], [246.45, 332.4], [245.95, 332.4]],
    "joint",
    color="#161617",
    note="fine joint between the left deck and the mixer",
)
P.print(
    "printed_frame",
    bx(411.09, 167.04, 39.5, 331.0),
    "T1",
    line_mm=0.9,
    corner_r=1.2,
    color="#161617",
    note="joint round the gloss strip",
)
for s, dx, nn in (("deck_left", 0.0, "3"), ("deck_right", DX, "4")):
    x = lambda v: round(v + dx, 2)
    poly(rr_(x(9.6), 8.02, 0.85, 0.85, 0.1), "small square")
    say("IN", x(13.45), 8.02, 2.6, 2.56)
    say("/", x(17.32), 8.02, 1.42, 2.68)
    line(x(19.6), 8.1, x(21.9), 8.1, 0.55, note="long press")
    say("4 BEAT", x(28.2), 8.02, 12.3, 2.56)
    say("OUT", x(47.52), 8.0, 7.37, 2.6)
    say("RELOOP/EXIT", x(73.0), 10.4, 23.59, 2.62)
    say("CUE/LOOP", x(114.27), 11.71, 18.72, 2.61)
    say("CALL", x(114.27), 16.52, 8.69, 2.62)
    say("MEMORY", x(146.39), 11.71, 15.57, 2.62)
    for a, b in ((30.2, 39.6), (55.6, 66.9), (108.2, 120.4), (129.5, 141.4)):
        line(x(a), 20.34, x(b), 20.34)
    field("IN ADJUST", x(22.05), 33.39, 16.1, 4.0, 14.14, 2.05, reads="upright")
    field("OUT ADJUST", x(47.52), 33.39, 19.58, 4.0, 16.94, 2.05)
    frame("ACTIVE LOOP", x(73.0), 30.64, 18.77, 2.96, 15.9, 2.05)
    say("1/2X", x(103.78), 29.02, 5.49, 1.99)
    field("LOOP", x(114.27), 29.02, 9.92, 3.91, 7.13, 2.05)
    say("2X", x(124.76), 29.07, 3.11, 1.9)
    frame("DELETE", x(146.19), 29.02, 13.57, 2.96, 10.27, 2.0)
    for q, cx in ((-1, 103.5), (1, 125.1)):
        poly([[x(cx) + q * 1.0, 20.55], [x(cx) - q * 1.0, 19.54], [x(cx) - q * 1.0, 21.56]], "triangle", level=1.5)
    say("JOG CUTTER", x(24.4), 46.6, 21.6, 2.62)
    frame("VINYL", x(29.22), 51.52, 11.57, 2.96, 7.91, 2.0)
    say("DECK", x(22.05), 66.21, 9.23, 2.59)
    frame("DUAL", x(22.05), 87.53, 9.58, 2.96, 7.27, 2.05)
    path([[x(51.9), 55.2], [x(57.3), 61.9]], 0.35, color="#161617", note="line from the JOG CUTTER key to the jog")
    c = x(47.52)
    P.print(
        "printed_icon",
        around(c, 49.21, 3.65),
        "T1",
        icon="turning record",
        color=CYAN,
        lit=True,
        level=1.15,
        outlines=[
            arc(c, 49.21, 1.65, 0, 360, 20),
            sector(2.0, 3.65, -5, 95, c, 49.21, 10),
            sector(2.0, 3.65, 175, 275, c, 49.21, 10),
        ],
    )
    poly(arc(c, 49.21, 0.45, 0, 360, 12), "dot", color="#111112", level=1.2)
    say(nn, x(22.12), 76.83, 2.75, 4.04, color=RED, lit=True, level=1.15)
    frame("SHIFT", x(37.48), 227.74, 10.09, 3.1, 7.85, 2.06)
    # SEARCH sign beside the jog: a thin arc with an arrow at each end and a hump that holds the word
    path(
        [
            [x(150.2), 38.2],
            [x(154.0), 38.3],
            [x(157.8), 39.4],
            [x(159.9), 37.4],
            [x(161.6), 37.0],
            [x(170.0), 39.9],
            [x(178.0), 43.8],
            [x(184.2), 47.4],
            [x(185.2), 48.9],
            [x(184.9), 52.2],
            [x(189.4), 56.4],
        ],
        0.4,
        note="frame of the SEARCH sign",
    )
    poly([[x(149.9), 38.1], [x(154.0), 37.7], [x(153.9), 38.9]], "arrow head")
    poly([[x(191.3), 57.4], [x(188.2), 55.1], [x(189.3), 54.1]], "arrow head")
    P.print(
        "printed_arc_text",
        around(x(124.67), 146.16, 114.6),
        "T1",
        text="− SEARCH +",
        centre=[x(124.67), 146.16],
        r_mm=112.0,
        from_deg=18.6,
        to_deg=30.8,
        size_mm=2.6,
        color=PW,
    )
    say("MERGE FX", x(209.05), 8.24, 19.8, 2.62, **GL)
    for t, cx in (("1", 219.53), ("2", 225.61), ("3", 231.73), ("4", 237.53)):
        say(t, x(cx), 14.79, 1.7 if t != "1" else 1.03, 2.43, color=RED, lit=True, **GL)
    say("CUE", x(31.35), 267.8, 8.7, 3.2, color=AMBER, lit=True, level=1.75)
    say("PLAY/PAUSE", x(31.34), 288.94, 21.54, 2.64)
    for icon, pts in (
        ("triangle", [[25.9, 305.7], [25.9, 309.7], [30.2, 307.69]]),
        ("bar", [[30.4, 309.4], [31.1, 309.4], [32.75, 306.0], [32.05, 306.0]]),
        ("bar", [[33.3, 305.95], [34.8, 305.95], [34.8, 309.45], [33.3, 309.45]]),
        ("bar", [[35.25, 305.95], [36.75, 305.95], [36.75, 309.45], [35.25, 309.45]]),
    ):
        poly([[x(a), b] for a, b in pts], icon, color=GREEN, lit=True, level=1.75)
    line(x(73.6), 261.3, x(114.1), 261.3)
    line(x(135.2), 261.3, x(175.7), 261.3)
    say("PAD", x(119.01), 261.31, 6.74, 2.48)
    say("MODE", x(128.74), 261.31, 10.03, 2.58)
    for cx, t, w, o, ow in (
        (84.24, "HOT CUE", 15.1, "KEYBOARD", 15.14),
        (111.21, "PAD FX", 12.0, "KEY SHIFT", 14.07),
        (138.2, "BEAT JUMP", 17.84, "BEAT LOOP", 15.5),
        (165.12, "SAMPLER", 16.27, "SP. SCRATCH", 18.7),
    ):
        P.print(
            "printed_fill",
            bx(x(cx), 268.3, 19.3, 4.2),
            "T1",
            level=2.0,
            color="#0b0b0c",
            corner_r=0.3,
            note="black top inside the lit border",
        )
        say(t, x(cx), 268.32, w, 2.5, color=CYAN, lit=True, level=2.05)
        frame(o, x(cx), 274.31, 21.28, 3.1, ow, 2.05)
        for y in (286.87, 310.7):
            P.print(
                "printed_fill",
                bx(x(cx), y, 19.66, 16.7),
                "T1",
                level=1.85,
                color="#121213",
                corner_r=0.5,
                note="black rubber top inside the lit border",
            )
    for cx, col in ((216.15, PW), (232.29, AMBER)):
        P.print(
            "printed_fill",
            around(x(cx), 227.77, 4.45),
            "T1",
            level=1.8,
            color="#0b0b0c",
            corner_r=4.44,
            note="black top inside the lit border",
        )
    say("BEAT", x(216.24), 226.52, 6.33, 1.82, color=PW, lit=True, level=1.85)
    say("SYNC", x(216.19), 229.02, 6.64, 1.85, color=PW, lit=True, level=1.85)
    say("MASTER", x(232.34), 227.78, 7.68, 1.85, color=AMBER, lit=True, level=1.85)
    frame("TEMPO RANGE", x(224.1), 238.29, 21.4, 2.96, 18.8, 2.0)
    path([[x(234.8), 238.3], [x(237.7), 238.3], [x(237.7), 234.9]], 0.5)
    path(
        [[x(224.08) + a, 283.14 + b] for a, b in (lambda q: q + q[:1])(rrect(24.9, 83.5, 3.3))],
        0.35,
        color="#2c2d2f",
        note="edge of the TEMPO field",
    )
    P.print(
        "printed_lines",
        [x(214.6), 252.9, x(233.6), 313.3],
        "T1",
        points=[
            [x(q), round(253.12 + 4.9945 * k, 2), x(q + 5.8), round(253.12 + 4.9945 * k, 2)]
            for q in (214.6, 227.8)
            for k in range(13)
        ],
        line_mm=0.35,
        color=PW,
        note="13 lines on each side of the TEMPO slider, the middle one thicker",
        level=0.1,
    )
    P.print(
        "printed_dots",
        [x(207.6), 257.8, x(208.2), 308.4],
        "T1",
        points=[[x(207.88), round(253.12 + 4.9945 * k, 2)] for k in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)],
        dot_mm=0.6,
        color=PW,
    )
    line(x(206.64), 253.12, x(209.13), 253.12, 0.5)
    say("0", x(207.88), 283.09, 1.69, 2.53)
    say("+", x(207.88), 313.06, 2.49, 2.49, size_mm=3.4)
    say("TEMPO", x(224.05), 320.34, 12.09, 2.61, level=0.1)
# mixer
P.brand([254.5, 14.0, 278.5, 18.0], "T1", "model name")
P.brand([302.8, 292.8, 344.0, 299.4], "T1", "maker logo")
say("PERFORMANCE", 266.06, 22.54, 21.18, 2.05)
say("DJ CONTROLLER", 266.2, 26.1, 23.0, 2.05)
poly(
    [
        [289.65, 23.35],
        [290.95, 22.55],
        [290.95, 23.1],
        [293.0, 23.1],
        [293.8, 23.7],
        [293.8, 24.4],
        [293.0, 25.0],
        [289.7, 25.0],
        [289.7, 24.6],
        [292.9, 24.6],
        [293.4, 24.2],
        [293.4, 23.9],
        [292.9, 23.55],
        [290.95, 23.55],
        [290.95, 24.15],
    ],
    "back arrow",
    level=1.55,
)
frame(None, 291.74, 31.37, 9.2, 4.2, 0, 0)
P.print(
    "printed_lines",
    [289.3, 30.1, 293.5, 32.6],
    "T1",
    points=[[a, y, b, y] for y in (30.37, 31.37, 32.37) for a, b in ((289.4, 290.0), (290.99, 293.49))],
    line_mm=0.45,
    color=PW,
    note="sign for a list",
)
say("TAG", 350.0, 15.25, 5.6, 2.05)
line(344.0, 15.4, 346.2, 15.4, 0.5, note="long press")
say("TRACK", 348.28, 18.05, 9.43, 2.05)
say("VIEW", 348.28, 23.95, 7.38, 2.1, level=1.55)
frame(None, 348.28, 31.37, 9.2, 4.2, 0, 0)
path([[347.2, 32.4], [349.4, 30.3]], 0.5, note="two linked points")
P.print("printed_dots", [346.7, 29.8, 349.9, 32.9], "T1", points=[[347.2, 32.4], [349.4, 30.3]], dot_mm=1.0, color=PW)
say("DECK 4", 367.54, 15.25, 9.75, 2.05)
say("SAMPLER", 380.95, 15.25, 10.28, 2.05)
P.print("printed_dots", [371.7, 17.6, 375.9, 18.4], "T1", points=[[372.2, 18.0], [375.4, 18.0]], dot_mm=0.85, color=PW)
line(374.0, 31.4, 374.0, 42.3, 0.3)
path([[257.1, 47.6], [257.1, 46.03], [305.3, 46.03]], 0.3)
path([[334.7, 46.03], [382.9, 46.03], [382.9, 47.6]], 0.3)
poly(rr_(307.6, 46.1, 0.57, 0.56, 0.05), "small square")
poly(rr_(309.1, 46.1, 0.57, 0.56, 0.05), "small square")
say("INST. DOUBLES", 321.1, 46.13, 21.0, 2.05)
for c, cx in CH:
    say("LOAD", cx + 0.01, 53.41, 8.91, 2.5, level=1.55)
    say("TRIM", cx, 64.16, 8.29, 2.48)
    halves(cx, 76.72, 8.65, 9.33, 3 if False else 0.0, 152.5)
    say("-∞", cx - 7.6, 86.14, 5.2, 2.0)
    say("+9", cx + 7.7, 86.16, 4.3, 2.02)
    say("HI", cx, 90.17, 2.94, 2.48)
    say("MID", cx - 0.04, 116.69, 6.09, 2.48)
    say("LOW", cx - 0.02, 143.83, 7.52, 2.55)
    say("FILTER", cx + 0.15, 172.75, 11.33, 2.48)
    for y in (103.39, 130.07, 156.75):
        dots(cx, y, 9.85, EQA)
        ticks(cx, y, 7.8, 10.6, [[0, 0.5]])
        ticks(cx, y, 7.75, 9.8, [[-150, 0.5], [150, 0.5]])
        say("-26", cx - 8.55, y + 9.35, 5.0, 2.0)
        say("+6", cx + 8.1, y + 9.37, 3.9, 2.0)
    halves(cx, 184.42, 8.55, 9.75, 4, 150, grow=0.85)
    say("LPF", cx - 9.28, 195.09, 4.8, 1.95)
    say("HPF", cx + 9.02, 195.08, 5.22, 1.95)
    say(str(c), cx, 204.1, 3.6, 5.0)
    P.print(
        "printed_fill",
        bx(cx + 0.12, 216.59, 16.3, 4.4),
        "T1",
        level=1.5,
        color="#0b0b0c",
        corner_r=0.3,
        note="black top inside the lit border",
    )
    say("CUE", cx + 0.1, 216.59, 6.96, 2.5, color=AMBER, lit=True, level=1.55)
    path([[cx + 12.3, 103.1], [cx + 13.9, 103.1], [cx + 13.9, 127.4]], 0.3)
    path([[cx + 13.9, 132.6], [cx + 13.9, 156.7], [cx + 12.3, 156.7]], 0.3)
    say("EQ", cx + 14.17, 129.96, 4.56, 2.5)
    P.print(
        "printed_lines",
        [round(cx - 11.45, 2), 236.9, round(cx + 11.45, 2), 276.3],
        "T1",
        points=[
            [round(cx + q, 2), round(237.1 + 3.9 * k, 2), round(cx + q + 5.6, 2), round(237.1 + 3.9 * k, 2)]
            for q in (-11.45, 5.85)
            for k in range(11)
        ],
        line_mm=0.3,
        color=PW,
        note="11 lines on each side of the channel fader",
    )
for X3 in (284.0, 320.0, 356.0):
    line(X3, 50.5, X3, 233.7, 0.3)
    line(X3, 279.6, X3, 289.6, 0.3)
    for k in range(11):
        say(str(10 - k), X3 - 0.05, round(237.15 + 3.9 * k, 2), 3.0 if k == 0 else 1.4, 2.0)
for X3 in (300.0, 340.0):
    line(X3, 302.2, X3, 324.7, 0.5)
# gloss strip
G = GL
say("MASTER", 410.93, 8.24, 16.93, 2.9, **G)
say("LEVEL", 410.94, 15.35, 10.26, 2.48, **G)
dots(411.0, 28.78, 9.9, [-118, -88, -58, -29, 0, 29, 88, 118], 0.8, **G)
dots(411.0, 28.78, 9.9, [58, 58.01], 1.6, **G)
ticks(411.0, 28.78, 7.75, 9.8, [[-149, 0.5], [150, 0.5]], **G)
say("0 dB", 422.6, 22.05, 5.6, 1.7, **G)
say("-∞", 402.7, 37.93, 5.2, 2.0, **G)
say("+5 dB", 419.6, 37.97, 7.6, 1.8, **G)
P.print(
    "printed_fill",
    bx(411.2, 53.53, 16.3, 4.4),
    "T1",
    level=1.5,
    color="#0b0b0c",
    corner_r=0.3,
    note="black top inside the lit border",
)
say("CUE", 411.21, 53.53, 6.96, 2.5, color=AMBER, lit=True, level=1.55)
say("BOOTH LEVEL", 411.2, 64.15, 23.7, 2.55, **G)
halves(410.92, 76.72, 8.65, 9.33, 0.0, 152.5, **G)
say("-∞", 402.7, 86.92, 5.2, 2.0, **G)
say("0", 417.89, 86.98, 1.35, 2.0, **G)
say("BEAT FX", 411.0, 99.17, 17.1, 2.95, **G)
say("FX SELECT", 411.05, 111.45, 18.0, 2.5, **G)
for t, y in (("FX 1", 119.03), ("FX 2", 125.98)):
    say(t, 401.35, y, 6.1, 2.15, **G)
    for d, q in (("1", 410.8), ("2", 417.12), ("3", 423.48)):
        say(d, q, y, 1.35 if d != "1" else 0.82, 1.97, color=RED, lit=True, **G)
say("CH SELECT", 411.0, 153.75, 19.0, 2.5, **G)
for d, q, w in (("3", 398.95, 1.37), ("1", 404.76, 0.82), ("2", 410.84, 1.31), ("4", 416.69, 1.37), ("MST", 423.2, 4.51)):
    say(d, q, 161.1, w, 1.98, color=RED, lit=True, **G)
say("BEAT", 410.99, 189.56, 8.73, 2.48, **G)
for y, L4 in (
    (197.13, (("1/4", 401.54, 3.8), ("1/2", 407.89, 3.99), ("3/4", 414.14, 4.06), ("1", 420.22, 0.82))),
    (203.34, (("4", 401.74, 1.36), ("8", 408.08, 1.34), ("16", 414.1, 2.63), ("32", 420.31, 2.9))),
):
    for d, q, w in L4:
        say(d, q, y, w, 2.0, color=RED, lit=True, **G)
for q, cx in ((-1, 403.51), (1, 418.32)):
    poly([[cx + q * 1.15, 216.35], [cx - q * 1.15, 215.43], [cx - q * 1.15, 217.27]], "triangle", level=1.55)
line(409.4, 216.35, 412.4, 216.35, 0.5, **G)
frame("AUTO", 403.68, 223.83, 9.2, 3.0, 7.59, 2.05, **G)
frame("TAP", 418.16, 223.83, 9.2, 3.0, 5.08, 2.0, **G)
say("LEVEL/DEPTH", 411.12, 235.4, 23.76, 2.5, **G)
halves(410.92, 247.89, 8.65, 9.33, 3.0, 152.5, **G)
say("MIN", 402.19, 258.54, 4.76, 1.95, **G)
say("MAX", 420.19, 258.54, 5.92, 1.95, **G)
say("ON/OFF", 410.92, 268.56, 13.7, 2.55, **G)
frame("RELEASE FX", 410.93, 298.01, 19.57, 3.0, 16.5, 2.05, **G)
# front wall (x seen from the front, z above the desk)
fz = lambda y: round(69.5 - y, 2)
fk = dict(s="F26", face="front")
line(118.8, 43.3, 156.8, 43.3, 0.5, **fk)
line(184.7, 43.3, 222.95, 43.3, 0.5, **fk)
line(233.4, 43.3, 240.5, 43.3, 0.5, **fk)
line(250.7, 43.3, 257.8, 43.3, 0.5, **fk)
say("HEADPHONES", 170.75, 43.27, 23.9, 2.6, **fk)
say("MIC", 245.62, 43.26, 6.21, 2.6, **fk)
line(132.2, 23.08, 145.7, 23.08, 0.5, **fk)
for t, x, w in (("LEVEL", 186.75, 10.35), ("MIX", 212.56, 6.05), ("LEVEL", 245.77, 10.35)):
    say(t, x, 36.2, w, 2.48, **fk)
for x, m in ((186.57, 0), (212.52, 1), (245.71, 0)):
    dots(x, 22.95, 9.9, [180 - a for a in EQA + ([] if m else [0])], 1.0, **fk)
    ticks(x, 22.95, 7.3, 10.2, [[-150, 0.5], [150, 0.5]] + ([[0, 0.5]] if m else []), **fk)
for t, x, w in (
    ("-∞", 178.1, 5.6),
    ("0", 193.83, 1.35),
    ("CUE", 202.92, 5.54),
    ("MASTER", 225.03, 11.19),
    ("-∞", 237.1, 5.6),
    ("0", 252.84, 1.35),
):
    say(t, x, 13.95, w, 2.0, **fk)
P.print(
    "printed_icon",
    [136.9, 32.6, 141.1, 37.5],
    "F26",
    face="front",
    icon="headphones",
    color=PW,
    outlines=[
        [
            [136.88, 34.0],
            [137.1, 35.9],
            [137.9, 37.0],
            [138.97, 37.42],
            [140.1, 37.0],
            [140.85, 35.9],
            [141.06, 34.0],
            [140.6, 34.0],
            [140.4, 35.7],
            [139.8, 36.6],
            [138.97, 36.95],
            [138.15, 36.6],
            [137.55, 35.7],
            [137.35, 34.0],
        ],
        [[137.1, 32.4], [138.13, 32.4], [138.13, 34.0], [137.1, 34.0]],
        [[139.8, 32.4], [140.84, 32.4], [140.84, 34.0], [139.8, 34.0]],
    ],
)
# rear wall (x seen from above, z above the desk)
rk = dict(s="R28", face="rear")
rs = lambda t, x, y, w, h: say(t, round(676 - x, 2), round(69.1 - y, 2), w, h, **rk)
rs("MASTER", 266.24, 33.51, 13.96, 2.6)
rs("BOOTH", 301.46, 33.51, 11.86, 2.6)
rs("MIC", 385.15, 33.52, 6.17, 2.58)
rs("USB", 430.35, 33.59, 6.88, 2.6)
for x in (255.08, 290.72):
    rs("R", x, 38.44, 1.67, 1.98)
for x in (277.08, 312.73):
    rs("L", x, 38.44, 1.35, 1.98)
rs("BALANCED", 396.33, 38.43, 14.91, 2.05)
rs("ATT.", 374.05, 40.55, 5.32, 2.0)
rs("-∞", 369.1, 54.86, 5.4, 2.0)
rs("0", 378.44, 54.89, 1.35, 2.0)
line(295.9, 35.65, 309.3, 35.65, 0.5, **rk) if False else None
for a, b in ((366.6, 380.1), (390.2, 403.7)):
    line(round(676 - b, 2), 35.65, round(676 - a, 2), 35.65, 0.5, **rk)


def rpoly(pts, icon, **k):
    P.print(
        "printed_icon",
        [
            round(676 - max(p[0] for p in pts), 2),
            round(min(p[1] for p in pts), 2),
            round(676 - min(p[0] for p in pts), 2),
            round(max(p[1] for p in pts), 2),
        ],
        "R28",
        face="rear",
        icon=icon,
        color=PW,
        outline=[[round(676 - a, 2), round(b, 2)] for a, b in pts],
        **k,
    )


rpoly(
    [
        [a, z]
        for a, z in [
            (374.1 + q * math.sin(math.radians(t)), 20.86 - q * -math.cos(math.radians(t)))
            for q, T0, T1_ in ((4.7, -146, 146), (5.4, 146, -146))
            for t in [T0 + (T1_ - T0) * k / 24 for k in range(25)]
        ]
    ],
    "ring round ATT.",
)
rpoly([[422.55, 34.95], [425.3, 34.95], [425.3, 36.75], [422.55, 36.75]], "laptop screen", line_mm=0.25)
rpoly([[422.0, 34.3], [425.85, 34.3], [425.5, 34.7], [422.35, 34.7]], "laptop base")
P.print(
    "printed_icon",
    [208.6, 33.3, 211.8, 37.8],
    "R28",
    face="rear",
    icon="padlock",
    color=PW,
    outlines=[
        [[208.6, 33.3], [208.6, 36.0], [211.75, 36.0], [211.75, 33.3]],
        [
            [209.0, 36.0],
            [209.0, 36.9],
            [209.4, 37.5],
            [210.2, 37.8],
            [211.0, 37.5],
            [211.35, 36.9],
            [211.35, 36.0],
            [210.9, 36.0],
            [210.9, 36.8],
            [210.6, 37.2],
            [210.2, 37.35],
            [209.75, 37.2],
            [209.45, 36.8],
            [209.45, 36.0],
        ],
    ],
)

# ---- cameras ---------------------------------------------------------------------------------------------------------------------------------------
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="Straight-on picture of the FLX6-GT with the drawn outlines laid over it: the drawing of the shared manual fits the GT.",
    )
for k, f, n in (
    ("HERO", "hero", "Checked at the four corners of the unit: controls lie within about 1 mm."),
    (
        "HIGH",
        "high",
        "Left half and pads within about 1 mm; at the far right (BEAT SYNC, TEMPO) the outlines lie 1.5 to 2 mm too far back: do not measure there. No size was taken from this picture.",
    ),
    ("UDECK", "002d6929", "Shows the left deck; good there, no use for the rest."),
):
    if os.path.exists(os.path.join(P.raw, f"work/cam-{f}.json")):
        P.camera_file(k, f"work/cam-{f}.json", note=n)
P.gaps = [
    "Inside: nothing measured. A shop sells the pad and tempo board DWX4495 for both units; the other shop with parts of the FLX6 refused the page.",
    "Both ends: no picture shows them straight on; their outline comes from the front and rear drawings, the right end is seen at an angle and carries only the maker's sign.",
    "Underside: one photo shows the rear middle, about 300 by 300 mm; the wells near the corners and the place of the four corner feet (front to rear) are not on it.",
    "How far the black front edge, and with it the slanted corner faces, runs in below the front wall: taken as 8 mm.",
    "Depth of the dish round the jog wheel and of the finger dents: taken from light and shade.",
    "Height of the keys that no side view shows (JOG CUTTER, DECK, SHIFT, LOAD, CUE, mode keys, BEAT SYNC): read from the angled picture, about half a millimetre.",
    "Slide switch DECK 4 / SAMPLER: height unsure.",
    "The dark FLX6 has the same layout; its colours are not measured here.",
    "Signs of the maker and of its partners on the top, front, rear and right end: left out on purpose.",
]
P.brief = dict(
    summary="Wide grey four-channel controller with two very large jog wheels: 45 degree rims with 24 finger dents, a round position display in the middle, gloss black fields for MERGE FX and BEAT FX.",
    start_from="A new case; knob, fader cap and RCA pair in the style of the DDJ-RB and DDJ-400 packets, with their own sizes.",
    new_shapes=[
        "Flat case with ends that run in below the end walls.",
        "Jog wheel of 207 mm with dents.",
        "MERGE FX knob with a light ring.",
        "Clear keys and pads with a lit border and a black top.",
        "Low knobs on the front wall.",
    ],
)
P.play = [
    "Jog wheel: scratch on the platter, nudge on the rim; the two red marks in the middle turn with the record.",
    "MERGE FX: press the big knob to start the effect, turn it to build it up, press again to drop.",
    "Eight pads per deck; the four keys above them choose hot cue, pad FX, beat jump and sampler, with SHIFT the second word below.",
    "Mixer: TRIM, HI, MID, LOW, FILTER, CUE and fader for channels 3, 1, 2, 4.",
    "BEAT FX: choose effect, channel and beat, then LEVEL/DEPTH and the big ON/OFF key.",
    "JOG CUTTER turns the jog wheel into a scratch machine.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
