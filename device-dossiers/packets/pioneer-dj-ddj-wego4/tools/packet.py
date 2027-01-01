"""DDJ-WeGO4 packet. Run:  python tools/packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("pioneer-dj-ddj-wego4", raw=os.environ.get("RAW", "/home/user/raw/pioneer-dj-ddj-wego4"), kit=KIT)
M = "manual/DDJ-WeGO4_DRI1415B_manual.pdf"
P.source(
    "T4",
    M,
    page=4,
    title="Operating instructions DRI1415 p.4: whole unit from above, to scale; the printed words are outlined shapes",
    tag="drw",
    tol=0.1,
)
P.source(
    "R7",
    M,
    page=7,
    title="Operating instructions p.7: rear view drawing (both ends cut off), scaled by the pitch of the HI knobs",
    tag="drw",
    tol=0.2,
)
P.source(
    "L7",
    M,
    page=7,
    title="Operating instructions p.7: drawing of the left end (its front half cut off), scaled by the LOAD and SYNC keys, 0.674 mm per point",
    tag="drw",
    tol=0.25,
)
P.source("D5", M, page=5, title="Operating instructions p.5: deck drawing with the numbers of the controls", kind="drawing")
P.source("X6", M, page=6, title="Operating instructions p.6: mixer drawing and the stand for the tablet", kind="drawing")
P.source(
    "SPEC",
    url="https://www.pioneerdj.com/en-us/news/2016/ddj-wego4-laptop-and-ipad-compatible-portable-dj-controller/",
    title="Maker press release, 8 September 2016: external dimensions 380 x 240 x 59 mm, 1.8 kg, connections",
)
for k, f, t in (
    ("TOP", "pioneerdj_ddj-wego4-k_1.png", "Maker photo from straight above, 3584 px"),
    ("HIGH", "pioneerdj_ddj-wego4-k_2.png", "Maker photo from the front, high, 3500 px"),
    ("REAR", "pioneerdj_ddj-wego4-k_3.png", "Maker photo, straight rear view, 3000 px"),
    ("LEFT", "pioneerdj_ddj-wego4-k_4.png", "Maker photo, straight view of the left end, 3000 px"),
    ("HERO", "pioneerdj_ddj-wego4-k_5.png", "Maker photo, front left at an angle, 3500 px"),
    ("PHONE", "pioneerdj_ddj-wego4-k_9.png", "Maker photo with a phone in the stand"),
    ("C_DECK", "microcms-assets_C107E7C4-F0C0-4D44-BF87-0B9FFE72972B.jpg", "Maker close-up: right deck"),
    ("C_MIX", "microcms-assets_2E5ADB43-593E-42A0-BADA-023B1AE9C851.jpg", "Maker close-up: mixer"),
    ("C_USB", "microcms-assets_5C342407-B20F-4376-824C-4091C3A4396B.jpg", "Maker close-up: DC IN and USB"),
    ("C_RCA", "microcms-assets_0C614558-09E1-41BC-AD4A-A5074BFF0271.jpg", "Maker close-up: MASTER and MIC"),
    ("UBOT", "imageflux_IMG_1783848920218.jpg", "Used white unit: whole underside"),
    ("UREAR", "imageflux_IMG_1783849069468.jpg", "Used white unit: rear wall and part of the underside"),
    ("ULEFT", "imageflux_IMG_1783849098038.jpg", "Used white unit: left end"),
    ("UTOP", "imageflux_IMG_1783848907515.jpg", "Used white unit from above"),
    ("UBLACK", "marktplaats_b2b3b9b1-2d5a-46db-ad12-0bfd4cef7df2.jpg", "Used black unit from above, unlit"),
    ("UBACK", "marktplaats_8ee5d8b2-2997-4225-a997-51ca89c7cb1d.jpg", "Used black unit from the rear at an angle"),
):
    P.source(k, f, title=t)
T = P.drawing("work/top.json", "T4")
PT = 0.674
yy = lambda p: round((p - 5.29) * PT, 2)  # end drawing: points -> mm from the rear edge
rx = lambda p: round(190 - (p - 201.44) * PT, 2)  # rear drawing: points -> x seen from above
rz = lambda p: round((93.96 - p) * PT, 2)  # rear drawing: points -> z above the desk

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = drw(380.0, "T4", "outline; the same as published", 0.3), photo(
    240.0, "LEFT+TOP", "239.7 on the photo from above, as published; the filled outline of the drawing is 241.7 deep", 0.5
)
H = drw(44.2, "L7+R7", "rear end of the top face: 44.2 on the end drawing, 44.3 on the rear drawing", 0.3)
FOOT = drw(2.06, "L7", "flat bottom above the desk", 0.15)
HF = photo(
    33.6,
    "LEFT",
    "front end of the top face, measured to the desk line of the feet; 33.6 too when the drawn line is carried on to the front",
    0.4,
)
P.slope(
    [(0, H), (240, HF)],
    "L7+LEFT",
    "one flat face, 2.5 degrees down toward the player: 0.044 mm per mm on the end drawing, 2.45 degrees on the photo",
    tol=0.3,
)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-WeGO4",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2016, "SPEC", "press release of 8 September 2016"),
    status="discontinued",
    naming='Show as "in the style of a compact 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-WeGO4-K (this packet)", "white DDJ-WeGO4-W"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(10.0, "TOP", "mean value: about 8 at the rear and 15 at the front; the case piece has the measured curves", 3),
    published=dict(
        width_mm=pub(380, "SPEC"),
        depth_mm=pub(240, "SPEC"),
        height_mm=pub(59, "SPEC", "fits the height without the feet"),
        weight_kg=pub(1.8, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_height_mm=drw(60.9, "L7", "top of the BROWSE knob above the desk", 0.3),
        split_line_above_desk_mm=drw(16.7, "L7", "between the two lines at 17.6 and 15.9", 1.0),
        front_height_mm=HF,
        chamfer=dict(
            top_z=drw(15.9, "L7", "below it all four sides run in to the bottom", 0.2),
            rear_run_mm=drw(14.9, "L7", "from 3.8 to 18.7 mm behind the edge", 0.4),
            side_run_mm=photo(14.6, "REAR", "from 5.0 to 19.6 mm", 0.5),
            front_run_mm=photo(17.6, "LEFT", "from 4.8 to 22.4 mm", 0.6),
        ),
    ),
    feet=dict(count=6, w_mm=10.06, shape="round", note="four near the corners, two more in the middle of the rear edge"),
    engine=dict(
        body_color="#0d0d0e",
        face_color="#474844",
        top_color="#474844",
        legend_color="#e6e6e4",
        legend_dim_color="#b0b0ae",
        top_roughness=0.55,
        top_metalness=0.25,
    ),
)
P.specs = dict(
    power="USB bus 5 V or AC adapter DC 12 V",
    audio="S/N 103 dB (USB)",
    weight_kg=1.8,
    jog="touch top, ring of lights under ten windows",
    software="rekordbox dj, WeDJ, djay, Virtual DJ",
)
P.io = [
    dict(panel="rear", what="DC IN 12 V", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="USB type A, 5 V 2.1 A", count=1),
    dict(panel="rear", what="MASTER, RCA pair", count=1),
    dict(panel="rear", what="MIC in, 6.35 mm", count=1),
    dict(panel="left", what="PHONES, 6.35 mm and 3.5 mm", count=2),
]
P.check("overall width", 380.0, 380, "SPEC", 0.3)
P.check("overall depth on the photo from above", 239.7, 240, "SPEC", 0.5)
P.check("height without the feet: top of the BROWSE knob above the flat bottom", 60.9 - 2.06, 59, "SPEC", 1.0)

# ---- case ------------------------------------------------------------------------------------------------------------------
# half outlines: [distance inside the edge, height above the desk]; sides from the rear photo, rear from the end drawing, front from the end photo
SIDEP = [
    [1.0, 44.2],
    [0.25, 43.2],
    [0, 41.3],
    [0.25, 38.9],
    [0.76, 34.1],
    [1.52, 29.3],
    [2.53, 24.4],
    [3.8, 19.6],
    [4.43, 17.2],
    [5.0, 15.9],
]
REARP = [[0.9, 44.2], [0.1, 43.3], [0, 41.0], [0.2, 36.1], [0.64, 31.1], [1.36, 26.2], [2.32, 21.2], [2.9, 17.6], [3.8, 15.9]]
FRONTP = [[4.8, 15.9], [4.2, 17.0], [2.64, 21.2], [1.36, 26.2], [0.3, 31.1], [0, 32.4], [0.3, 33.1], [1.2, 33.7]]
half = lambda L: [[round(190 - a, 2), z] for a, z in L]
FRONTO = [[-x, z] for x, z in half(SIDEP)][::-1] + half(SIDEP)  # seen from the front, above the seam
SIDEO = [[round(a - 120, 2), z] for a, z in REARP][::-1] + [[round(120 - a, 2), z] for a, z in FRONTP][
    ::-1
]  # seen from the end, own y from the middle
LOWF = [[-170.4, 2.06], [-185.0, 15.9], [-185.0, 16.2], [185.0, 16.2], [185.0, 15.9], [170.4, 2.06]]
LOWS = [[-101.3, 2.06], [-116.2, 15.9], [-116.2, 16.2], [115.2, 16.2], [115.2, 15.9], [97.6, 2.06]]
CR = [
    [20, 0],
    [17.7, 0.2],
    [14, 0.5],
    [10.9, 1],
    [7.95, 2],
    [6.1, 3],
    [4.9, 4],
    [3.15, 6],
    [2.15, 8],
    [1.4, 10],
    [0.85, 13],
    [0.5, 16],
    [0.3, 20],
    [0, 28],
]  # front corner on the photo from above: [in from the side, in from the front]
CB = [[9.5, 0], [7.65, 0.2], [5.8, 0.5], [4.05, 1], [2.5, 2], [1.55, 3], [1.0, 4], [0.35, 6], [0, 8.5]]  # rear corner
ROUND = dict(
    xy=[[-190 + a, -120 + b] for a, b in CB[::-1]]
    + [[190 - a, -120 + b] for a, b in CB]
    + [[190 - a, 120 - b] for a, b in CR[::-1]]
    + [[-190 + a, 120 - b] for a, b in CR],
    h=80,
)
BX0, BX1, BZ0, BZ1, PY = rx(386.14), rx(14.64), rz(89.06), rz(46.37), 10.8  # the bay of the rear wall and the depth of its panel


def window(a0, a1, b0, b1, low, high):  # upright rectangle with round corners: radius below, radius above
    o = []
    for ca, cb, q, t in (
        (a0 + low, b0 + low, low, 180),
        (a1 - low, b0 + low, low, 270),
        (a1 - high, b1 - high, high, 0),
        (a0 + high, b1 - high, high, 90),
    ):
        o += (
            [
                [round(ca + q * math.cos(math.radians(t + k * 18)), 2), round(cb + q * math.sin(math.radians(t + k * 18)), 2)]
                for k in range(6)
            ]
            if q
            else [[ca, cb]]
        )
    return o


GX, GY0, GY1, GZ0, GZ1 = 7.6, yy(53.0), yy(119.5), 4.6, 26.4  # the panel of the headphone sockets
P.part(
    "case_top",
    "Top case: four curved walls",
    "chassis",
    dict(w=W, d=D, h=round(44.2 - 15.9, 2)),
    dims=dict(
        wall=est(2.2, "usual wall of such a case", 0.6),
        bay_x0=drw(BX0, "R7", "drawn outline", 0.3),
        bay_x1=drw(BX1, "R7", "drawn outline", 0.3),
        bay_top_z=drw(rz(44.14), "R7", "upper edge of the bay in the rear wall", 0.3),
        bay_depth=drw(PY, "L7", "panel behind the rear edge, read at its foot", 0.5),
        headphone_bay_y0=drw(yy(49.3), "L7", "drawn outline", 0.4),
        headphone_bay_y1=drw(yy(122.4), "L7", "drawn outline", 0.4),
        headphone_bay_top_z=drw(26.4, "L7", "drawn outline", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="body that the outlines from the front and from the end share, with round corners in plan; hollow; a bay in the rear wall and one in the left wall",
        c="drw",
        src="L7+REAR+LEFT",
        tol=0.4,
        base="desk",
        solids=[
            dict(pts=FRONTO, d=240, within=[dict(side=SIDEO, w=400), ROUND]),
            dict(
                side=[[-120, 43.9], [120, 33.3], [120, 60], [-120, 60]],
                w=377.0,
                within=dict(box=[377.0, 237.4, 80], r=9),
                cut=True,
            ),
            dict(side=[[-113, 10], [-113, 60], [111.5, 60], [111.5, 10]], w=364, cut=True),
            dict(pts=window(BX0 - 190, BX1 - 190, -8, BZ1, 0, 5), d=14, at=[0, -115, 0], cut=True),
            dict(side=window(GY0 - 120, GY1 - 120, -5, GZ1, 0, 5), w=12, at=[-187, 0, 0], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour="#0d0d0e",
    finish="high gloss black (white on the -W version)",
    refs=[
        ("L7", "end outline of the rear half"),
        ("LEFT", "whole end outline"),
        ("REAR", "outline from the rear"),
        ("ULEFT", "left end of a used white unit"),
        ("HERO", "front corner"),
    ],
    detail=[
        "All four walls bulge outward: widest just under the top edge, 3 to 5 mm further in at the seam.",
        "A thin bright line runs round the top edge, 1.2 mm inside the outline.",
    ],
    build=["Share body of both outlines.", "Pocket for the top face, hollow inside.", "Cut the two bays."],
)
P.part(
    "case_bottom",
    "Bottom case with chamfered sides and the two socket panels",
    "chassis",
    dict(w=370.0, d=231.4, h=round(16.2 - 2.06, 2)),
    dims=dict(
        flat_w=photo(340.8, "REAR", "flat bottom", 1.0),
        flat_d=photo(198.9, "LEFT+L7", "flat bottom", 1.0),
        rear_panel_z0=drw(BZ0, "R7", "drawn outline", 0.3),
        rear_panel_z1=drw(BZ1, "R7", "drawn outline", 0.3),
        rear_panel_corner_r=drw(4.5, "R7", "drawn outline", 0.5),
        headphone_panel_x=photo(GX, "REAR", "upright line 7.5 mm inside the outline", 0.4),
        screw_well_dia=photo(8.2, "UBOT", "28 px of 3.45 px per mm", 0.6),
    ),
    profile=dict(
        kind="solids",
        what="chamfered tray; a block with an upright face at the rear carries the sockets, a second one at the left end the headphone sockets",
        c="drw",
        src="L7+REAR+LEFT+UBOT",
        tol=0.5,
        base="desk",
        solids=[
            dict(pts=LOWF, d=240, within=[dict(side=LOWS, w=400), ROUND]),
            dict(box=[354, 216, 20], at=[0, 0, 11.0], r=6, cut=True),
            dict(box=[round(BX1 - BX0, 2), 30, 40], at=[round((BX0 + BX1) / 2 - 190, 2), round(PY - 120 - 15, 2), 0], cut=True),
            dict(
                box=[20, round(GY1 - GY0 + 3, 2), 40],
                at=[round(GX - 190 - 10, 2), round((GY0 + GY1) / 2 - 120, 2), GZ0],
                cut=True,
            ),
            dict(pts=window(BX0 - 189.7, BX1 - 190.3, 2.4, 33.0, 4.5, 0), d=9, at=[0, round(PY - 120 + 4.5, 2), 0]),
            dict(
                box=[9, round(GY1 - GY0 + 3, 2), round(GZ1 - GZ0, 2)],
                at=[round(GX - 190 + 4.5, 2), round((GY0 + GY1) / 2 - 120, 2), GZ0],
                r=1,
            ),
        ]
        + [
            dict(cyl=[8.2, 9.0], at=[round(x - 190, 2), round(y - 120, 2), 1.0], cut=True)
            for x, y in ((31.5, 30.6), (348.5, 30.6), (190, 23.4), (39.6, 209.3), (340.4, 209.3), (190, 198.0))
        ],
    ),
    look=dict(type="chassis"),
    material="moulded plastic",
    colour="#101011",
    finish="satin black, the two panels gloss black",
    refs=[
        ("UBOT", "whole underside"),
        ("UREAR", "panel, chamfer and underside"),
        ("REAR", "panel with all sockets"),
        ("LEFT", "headphone panel"),
        ("L7", "foot of the panel"),
    ],
    build=["Share body of both outlines, hollow.", "Join the two blocks.", "Six round wells for the screws."],
    unknown=["depth of the screw wells", "ribs inside"],
)
P.part(
    "top_cover",
    "Top face",
    "plate",
    dict(
        w=drw(377.0, "T4+TOP", "inside the bright line", 0.5),
        d=photo(237.4, "TOP", "inside the bright line", 0.6),
        h=est(2.0, "usual wall", 0.5),
        corner_r=photo(10.0, "TOP", "9 at the rear, about 12 at the front", 2),
    ),
    look=dict(type="plate"),
    material="plastic with a painted face",
    colour="#474844",
    finish="warm dark grey with a fine metallic speckle, satin",
    refs=[
        ("T4", "all openings and printing"),
        ("TOP", "colour and grain"),
        ("HIGH", "grain at an angle"),
        ("UBLACK", "used unit"),
    ],
    detail=["A darker smooth disc of 163.7 mm lies round each jog wheel and runs out at the sides of the unit."],
    build=["Rounded plate, laid along the slope.", "Cut the openings from assembly.json."],
)
FT = [
    [0, 0],
    [2.7, 0.03],
    [3.75, 0.3],
    [3.85, 0.54],
    [4.69, 0.54],
    [5.03, 0.9],
    [5.03, 1.2],
    [5.17, 1.2],
    [5.17, 1.55],
    [5.03, 1.9],
    [0, 1.9],
]
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=drw(10.06, "R7", "plate", 0.15), h=drw(2.0, "R7+L7", "flat bottom to desk", 0.15)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.5, 0.05], [4.5, 0.5], [5.03, 0.55], [5.03, 2.3], [0, 2.3]],
        base="desk; the last part sits in its pocket",
        c="drw",
        src="R7+L7",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#3f4443",
    finish="matt",
    refs=[("R7", "two feet across"), ("L7", "foot from the end"), ("UBOT", "six feet"), ("UREAR", "feet close up")],
    build=["Turned disc with a shallow dome."],
)
P.part(
    "case_screw",
    "Case screw, cross head",
    "screw",
    dict(dia=photo(6.0, "UBOT", "bright head in its well", 0.8), h=est(2.2, "usual head of a 3 mm tapping screw", 0.5)),
    profile=dict(
        kind="solids",
        what="round head with a cross",
        c="photo",
        src="UBOT",
        tol=0.8,
        base="underside of the head",
        solids=[
            dict(cyl=[6.0, 2.2], bevel=0.7, metal=True, colour="#8a7f70"),
            dict(box=[3.6, 0.8, 1.2], at=[0, 0, 1.2], cut=True),
            dict(box=[0.8, 3.6, 1.2], at=[0, 0, 1.2], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#8a7f70",
    finish="plated",
    refs=[("UBOT", "six screws"), ("UREAR", "three of the wells at an angle")],
    build=["Head with a cross slot."],
)

# ---- stand -----------------------------------------------------------------------------------------------------------------
P.part(
    "stand",
    "Groove for a tablet or a phone",
    "panel",
    dict(
        w=drw(246.9, "T4", "drawn opening, x 66.55 to 313.45", 0.15),
        d=drw(20.9, "T4", "drawn opening, y 14.27 to 35.18", 0.2),
        h=est(14.0, "depth of the groove; its floor is in the dark on every photo", 4),
    ),
    dims=dict(
        opening_w=drw(246.9, "T4", "drawn", 0.15),
        opening_d=drw(20.9, "T4", "drawn", 0.2),
        opening_corner_r=drw(5.4, "T4", "drawn corner", 0.5),
        floor_y0=drw(23.4, "T4", "line between the leaning rear wall and the floor", 0.2),
        notch_x0=drw(228.4, "T4", "drawn", 0.15),
        notch_x1=drw(294.93, "T4", "drawn", 0.15),
        notch_y0=drw(27.22, "T4", "drawn", 0.15),
        rim_w=photo(1.7, "TOP", "smooth bevelled edge round the opening", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="long tray: leaning rear wall, flat floor, upright front wall; a low step for the plug of the phone in the right half",
        c="drw",
        src="T4+TOP",
        tol=0.4,
        base="top face; minus = into the case",
        solids=[
            dict(side=[[-11.6, 0.0], [-11.6, -15.5], [11.6, -15.5], [11.6, 0.0]], w=250.0),
            dict(side=[[-10.3, 1], [-10.3, -0.6], [-1.3, -14], [10.3, -14], [10.3, 1]], w=246.4, cut=True),
            dict(box=[66.5, 7.6, 1.4], at=[71.7, 6.3, -15.2], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="moulded plastic",
    colour="#1d1d1f",
    finish="satin black, grey bevel round the edge",
    refs=[
        ("T4", "plan with floor line and step"),
        ("TOP", "groove from above"),
        ("HIGH", "groove from the front"),
        ("PHONE", "phone standing in it"),
        ("UBACK", "groove of a used unit"),
    ],
    build=["Tray under the opening.", "Leaning rear wall: that is where the tablet rests.", "Step for the plug."],
    unknown=["depth"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------
AMBER, RED, BLUE, GREEN = "#f7a21b", "#ff4d45", "#17a2f5", "#c8f000"
pol = lambda r, a: (r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)))
R0, R1, RM = 64.93, 81.64, 73.28


def sector(r0, r1, a0, a1, cx=0.0, cy=0.0, n=9):
    return [
        [round(cx + u, 3), round(cy + v, 3)]
        for u, v in [pol(r0, a0 + (a1 - a0) * k / n) for k in range(n + 1)]
        + [pol(r1, a1 - (a1 - a0) * k / n) for k in range(n + 1)]
    ]


for id, name, half_deg in (
    ("key_arc", "Curved key: loop, pad FX and pads 1 to 4", 6.62),
    ("key_arc_wide", "Curved key: CUE and PLAY/PAUSE", 8.37),
):
    P.part(
        id,
        name,
        "button",
        dict(
            w=round(2 * R1 * math.sin(math.radians(half_deg)), 2),
            d=drw(16.71, "T4", "radius 64.93 to 81.64", 0.05),
            h=drw(0.4, "L7", "edge of the keys above the face: .2 to .4", 0.25),
        ),
        dims=dict(
            inner_r=drw(R0, "T4", "drawn", 0.05),
            outer_r=drw(R1, "T4", "drawn", 0.05),
            span_deg=drw(2 * half_deg, "T4", "drawn", 0.1),
            gap=drw(0.8, "T4", "black joint between two keys", 0.1),
        ),
        profile=dict(
            kind="xy",
            xy=[[x, round(y + RM, 3)] for x, y in sector(R0, R1, -half_deg, half_deg)],
            h=0.4,
            what="piece of a ring; own middle = radius 73.28",
            base="top face",
            c="drw",
            src="T4",
            tol=0.1,
        ),
        look=dict(type="button", style="curved", cap_color="#3a3a3b"),
        material="plastic, letters let through the light",
        colour="#3a3a3b",
        finish="satin dark grey with a fine grain",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=[
            ("T4", "outline"),
            ("L7", "height"),
            ("HERO", "keys at an angle"),
            ("C_DECK", "keys from above"),
            ("UBLACK", "keys unlit"),
        ],
        detail=["Nearly flush with the face; only the letters light up: red, CUE amber, PLAY/PAUSE yellow-green."],
        build=["Piece of a ring, rounded by 0.2 mm on top."],
        **({} if id == "key_arc" else dict(same_as="key_arc")),
    )
DOME = [[0, -2], [3.975, -2], [3.975, 0.3], [3.75, 0.62], [3.0, 1.02], [2.0, 1.3], [1.0, 1.42], [0, 1.44]]
for id, name, light in (("key_dome", "Round key: LOAD, SHIFT, pad mode", None), ("key_sync", "SYNC key", BLUE)):
    P.part(
        id,
        name,
        "button",
        dict(dia=drw(7.95, "T4+L7", "foot of the dome", 0.1), h=drw(1.44, "L7", "top of the dome above the face", 0.2)),
        dims=dict(
            opening_dia=drw(9.35, "T4", "drawn", 0.05),
            dome_dia=drw(7.5, "T4", "drawn", 0.05),
            **({"light_dot_dia": drw(3.0, "T4", "drawn", 0.05)} if light else {}),
        ),
        look=dict(type="button", style="round_dome", hole_dia=9.35, cap_color="#141416", **({"light": light} if light else {})),
        profile=dict(
            kind="solids",
            what="flat dome in a round hole" + ("; a clear body shows as a ring round the black cap" if light else ""),
            c="drw",
            src="L7+T4",
            tol=0.2,
            base="top face; the body goes on down through the opening",
            solids=(
                [
                    dict(cyl=[7.95, 2.9], at=[0, 0, -2], colour=light, glow=1.0),
                    dict(
                        rz=[[0, 0.3], [3.55, 0.3], [3.5, 0.75], [3.0, 1.02], [2.0, 1.3], [1.0, 1.42], [0, 1.44]], colour="#141416"
                    ),
                    dict(cyl=[3.0, 0.12], at=[0, 0, 1.36], colour=light, glow=1.0),
                ]
                if light
                else [dict(rz=DOME)]
            ),
        ),
        material="plastic",
        colour="#141416",
        finish="gloss black",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=[("T4", "circles"), ("L7", "dome from the end"), ("HERO", "keys at an angle"), ("C_DECK", "keys from above")],
        build=["Turn the dome.", "Leave the 0.7 mm black gap round it."],
        detail=["Blue light: a ring at the foot and a dot of 3 mm in the middle."] if light else ["Not lit."],
        **(dict(light=dict(colour=light, where="ring at the foot and dot in the middle")) if light else {}),
    )
KH = photo(1.5, "HERO", "the lit body stands out like the round keys", 0.5)
P.part(
    "key_master",
    "Headphones MASTER key",
    "button",
    dict(
        w=drw(12.5, "T4", "drawn", 0.05), d=drw(7.5, "T4", "drawn", 0.05), h=KH, corner_r=drw(3.7, "T4", "both ends round", 0.1)
    ),
    dims=dict(
        opening_w=drw(13.54, "T4", "drawn", 0.05),
        opening_d=drw(8.53, "T4", "drawn", 0.05),
        opening_corner_r=drw(4.2, "T4", "drawn", 0.1),
        print_w=drw(11.0, "T4", "black top", 0.05),
        print_d=drw(6.0, "T4", "black top", 0.05),
    ),
    look=dict(type="button", style="framed", light=AMBER),
    profile=dict(kind="rounded box", inset=[[0, -2], [0, 1.0], [0.5, 1.5]], base="top face", c="drw", src="T4+HERO", tol=0.3),
    material="clear plastic body, black printed top",
    colour="amber edge, black top",
    finish="gloss",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    light=dict(colour=AMBER, where="edge and word"),
    refs=[("T4", "three outlines"), ("C_MIX", "lit key"), ("HERO", "key at an angle")],
    build=["Rounded body with a black printed top."],
)
P.part(
    "key_cue",
    "Headphones 1 / 2 key",
    "button",
    dict(dia=drw(7.5, "T4", "drawn", 0.05), h=KH),
    dims=dict(
        opening_dia=drw(9.35, "T4", "drawn", 0.05), top_print_dia=drw(6.0, "T4+TOP", "black top inside the amber ring", 0.4)
    ),
    look=dict(type="button", style="round_icon", hole_dia=9.35, light=AMBER),
    profile=dict(
        kind="revolve",
        rz=[[0, -2], [3.75, -2], [3.75, 1.0], [3.3, 1.5], [0, 1.5]],
        base="top face",
        c="drw",
        src="T4+HERO",
        tol=0.3,
    ),
    material="clear plastic body, black printed top",
    colour="amber edge, black top",
    finish="gloss",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    light=dict(colour=AMBER, where="edge and figure"),
    refs=[("T4", "circles"), ("C_MIX", "lit keys"), ("HERO", "keys at an angle")],
    build=["Turn the outline."],
)
P.part(
    "key_power",
    "STANDBY/ON key",
    "button",
    dict(
        w=drw(7.8, "T4", "drawn", 0.05),
        d=drw(2.4, "T4", "drawn", 0.05),
        h=drw(1.0, "L7", "small bump on the end drawing: 1.0 to 1.2 above the face", 0.3),
        corner_r=drw(1.2, "T4", "both ends round", 0.05),
    ),
    dims=dict(
        opening_w=drw(8.6, "T4", "drawn", 0.05),
        opening_d=drw(3.1, "T4", "drawn", 0.05),
        opening_corner_r=drw(1.5, "T4", "drawn", 0.05),
    ),
    look=dict(type="button", style="pill", cap_color="#141416"),
    profile=dict(kind="rounded box", inset=[[0, -2], [0, 0.6], [0.4, 1.0]], base="top face", c="drw", src="T4+L7", tol=0.3),
    material="plastic",
    colour="#141416",
    finish="satin black",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("T4", "outline"), ("L7", "height"), ("TOP", "key from above")],
    build=["Small rounded bar."],
)
P.part(
    "led",
    "Indicator light",
    "led",
    dict(dia=drw(2.0, "T4", "drawn", 0.05), h=est(0.2, "nearly flush", 0.2)),
    dims=dict(opening_dia=drw(2.4, "T4", "drawn", 0.05)),
    look=dict(type="led", style="round"),
    profile=dict(
        kind="revolve", rz=[[0, -1], [1.0, -1], [1.0, 0.05], [0.6, 0.2], [0, 0.2]], base="top face", c="drw", src="T4", tol=0.1
    ),
    material="clear plastic",
    colour="#ff4a30",
    finish="gloss",
    light=dict(colour="#ff4a30", where="whole face"),
    refs=[("T4", "circles"), ("HIGH", "both mode lights"), ("C_DECK", "lights from above")],
    build=["Small lens."],
)


# ---- knobs and caps ------------------------------------------------------------------------------------------------------------
def flutes(n, r0, z0, r1, z1, R):
    lean, out = math.atan2(r0 - r1, z1 - z0), []
    for k in range(n):
        a = math.radians(k * 360 / n)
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
    return dict(pts=L, d=w, turn=90, colour="#ececec")


SK = [[3.5, 0], [3.5, 1.15], [7.5, 1.15], [7.5, 1.75], [7.2, 2.1], [6.5, 2.35], [6.1, 2.9]]
KN = SK + [[5.05, 17.2], [4.7, 18.3], [4.2, 18.75], [0, 18.75]]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=drw(12.3, "T4", "widest of the fluted body", 0.1),
        skirt_dia=drw(15.01, "T4", "drawn", 0.05),
        h=drw(18.75, "L7", "top above the face, square to it: 18.8, 19.1 and 18.7 for HI, BROWSE and LOW", 0.3),
        top_dia=photo(9.4, "TOP", "spun flat top", 0.3),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2c", body_color="#0c0c0d", ribs=12),
    dims=dict(
        skirt_lower_edge=drw(1.15, "L7", "gap between face and skirt", 0.2),
        skirt_h=drw(1.0, "L7", "edge of the skirt", 0.15),
        pointer_top_above_panel=drw(19.1, "L7", "white rib", 0.2),
        pointer_w=photo(1.0, "TOP", "white rib", 0.15),
        flute_count=photo(12, "TOP", "counted on HI, channel 1", 0),
    ),
    profile=dict(
        kind="solids",
        what="turned body with a skirt, 12 hollow flutes and a raised white pointer",
        c="drw",
        src="L7+T4+R7",
        tol=0.25,
        base="top face",
        solids=[dict(rz=KN)]
        + flutes(12, 5.55, 4.6, 4.75, 18.2, 1.8)
        + [
            rib(
                [[0.3, 18.3], [0.3, 19.1], [-4.0, 19.1], [-4.8, 18.8], [-5.35, 18.1], [-6.4, 3.0], [-5.6, 3.0], [-4.4, 18.0]], 1.0
            )
        ],
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, spun metallic top, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "two end marks 150 degrees to each side", 10)),
    refs=[("L7", "side outline"), ("T4", "plan"), ("HERO", "knob close up"), ("C_MIX", "knobs from above")],
    detail=["The top is a spun disc with fan shaped highlights.", "The skirt floats about 1.1 mm above the face."],
    build=["Turn the outline.", "Cut 12 round flutes.", "Add the white rib over the top and down the side."],
    unknown=["maker's part number: the parts list answers with a login"],
)
SMALL = [
    [3.0, 0],
    [3.0, 1.15],
    [6.5, 1.15],
    [6.5, 1.8],
    [6.1, 2.2],
    [5.2, 2.6],
    [4.75, 3.2],
    [4.1, 13.2],
    [3.8, 13.9],
    [3.4, 14.1],
    [0, 14.1],
]
P.part(
    "knob_small",
    "MIC LEVEL and MASTER LEVEL knob",
    "knob",
    dict(
        dia=drw(9.2, "T4", "widest of the fluted body", 0.1),
        skirt_dia=drw(13.0, "T4", "drawn", 0.05),
        h=photo(14.1, "L7+LEFT", "top 10.5 to 11.3 points on the end drawing", 0.4),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2a2c", body_color="#0c0c0d", ribs=12),
    profile=dict(
        kind="solids",
        what="smaller sister of the rotary knob",
        c="drw",
        src="L7+T4+REAR",
        tol=0.4,
        base="top face",
        solids=[dict(rz=SMALL)]
        + flutes(12, 4.25, 4.4, 3.75, 13.6, 1.35)
        + [
            rib(
                [[0.3, 13.7], [0.3, 14.5], [-3.1, 14.5], [-3.8, 14.1], [-4.25, 13.4], [-4.95, 3.2], [-4.2, 3.2], [-3.5, 13.5]],
                0.8,
            )
        ],
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, spun metallic top, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "two end marks", 10)),
    refs=[
        ("T4", "plan"),
        ("L7", "behind the tempo cap"),
        ("REAR", "both knobs from the rear"),
        ("HIGH", "MIC LEVEL at an angle"),
    ],
    build=["As the rotary knob, smaller."],
)
BR = [[3.5, 0], [3.5, 1.15], [6.8, 1.15], [6.8, 1.75], [6.6, 2.2], [6.15, 2.8], [5.2, 17.6], [4.8, 18.7], [4.3, 19.1], [0, 19.1]]
P.part(
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=drw(12.3, "T4", "drawn", 0.05),
        skirt_dia=drw(13.6, "T4", "drawn", 0.05),
        h=drw(19.1, "L7+R7", "top above the face", 0.3),
    ),
    look=dict(type="encoder", style="encoder fluted", cap_color="#2a2a2c", ribs=12),
    profile=dict(
        kind="solids",
        what="fluted knob without a pointer",
        c="drw",
        src="L7+T4+R7",
        tol=0.3,
        base="top face",
        solids=[dict(rz=BR)] + flutes(12, 5.6, 4.6, 4.85, 18.6, 1.8),
    ),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black, spun metallic top",
    motion=dict(kind="rotate + press", axis="z", range_deg=None, travel_mm=est(0.5, "push encoder", 0.3)),
    refs=[("L7", "side outline"), ("R7", "outline from the rear"), ("T4", "plan"), ("C_MIX", "knob from above")],
    build=["As the rotary knob, without the rib."],
)
TCN = [
    [-9.0, 1.2],
    [-9.0, 2.7],
    [-7.35, 3.2],
    [-5.0, 4.1],
    [-3.1, 6.15],
    [-2.45, 9.55],
    [-2.1, 12.8],
    [-1.6, 13.8],
    [-0.8, 14.1],
    [0.8, 14.1],
    [1.6, 13.8],
    [2.1, 12.8],
    [2.45, 9.55],
    [3.1, 6.15],
    [5.0, 4.1],
    [7.35, 3.2],
    [9.0, 2.7],
    [9.0, 1.2],
]
TCW = [[-7.85, 1.2], [-7.6, 9.0], [-7.4, 13.0], [-6.7, 14.1], [6.7, 14.1], [7.4, 13.0], [7.6, 9.0], [7.85, 1.2]]
P.part(
    "tempo_cap",
    "TEMPO slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(15.7, "T4", "drawn", 0.1),
            d=drw(18.0, "T4", "drawn", 0.1),
            h=drw(14.1, "L7", "top above the face", 0.3),
            color="#131314",
            finish="satin",
            line=False,
        )
    ),
    look=dict(type="tempo_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "L7", "lower edge", 0.2),
        lip_h=drw(2.7, "L7", "front and rear lip", 0.2),
        ridge_d=drw(4.2, "L7", "ridge near its top", 0.3),
        line_w=drw(0.8, "T4", "fine groove on the ridge", 0.1),
    ),
    profile=dict(
        kind="two outlines",
        what="seen from the front and from the end",
        wide=TCW,
        narrow=TCN,
        c="drw",
        src="L7+T4+REAR",
        tol=0.25,
        base="top face; the cap starts 1.2 mm above it",
    ),
    material="plastic",
    colour="#131314",
    finish="satin black, polished ridge",
    motion=dict(kind="slide", axis="y", travel_mm=est(34, "slot 48.6 less the shaft", 3)),
    refs=[("L7", "end outline"), ("LEFT", "cap from the end"), ("REAR", "cap from the rear"), ("HIGH", "cap at an angle")],
    detail=["Saddle with a narrow ridge; both sides sweep down in a hollow curve."],
    build=["Share body of both outlines."],
)
FH = drw(14.8, "R7+HERO", "15.3 on the rear drawing, about 14 on the straight photos", 0.7)
FCW = [
    [-8.76, 1.2],
    [-8.2, 6.0],
    [-7.6, 13.2],
    [-7.1, 14.4],
    [-6.2, 14.8],
    [6.2, 14.8],
    [7.1, 14.4],
    [7.6, 13.2],
    [8.2, 6.0],
    [8.76, 1.2],
]
FCN = [[-4.25, 1.2], [-3.1, 13.4], [-2.7, 14.8], [2.7, 14.8], [3.1, 13.4], [4.25, 1.2]]
P.part(
    "fader_cap",
    "Cap of the channel faders and the crossfader",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(17.51, "T4", "drawn", 0.05),
            d=drw(8.5, "T4", "drawn", 0.05),
            h=FH,
            color="#17171a",
            finish="satin",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        top_w=drw(12.35, "T4", "flat top", 0.1),
        top_d=drw(5.5, "T4", "flat top", 0.1),
        line_w=drw(1.2, "T4", "white insert", 0.05),
    ),
    profile=dict(
        kind="two outlines",
        what="seen along its short side and along its long side",
        wide=FCW,
        narrow=FCN,
        c="drw",
        src="T4+R7+HERO",
        tol=0.5,
        base="top face; the cap starts about 1.2 mm above it",
    ),
    material="plastic",
    colour="#17171a",
    finish="satin black, white line over the top and down both ends",
    motion=dict(kind="slide", travel_mm=est(37, "slot less the shaft", 3)),
    refs=[
        ("T4", "plan of all three"),
        ("R7", "upper corner behind the HI knobs"),
        ("HERO", "crossfader close up"),
        ("LEFT", "crossfader from the end"),
    ],
    build=["Share body of both outlines.", "White line across the top and down both sides."],
)

# ---- jog ----------------------------------------------------------------------------------------------------------------------
WINC = [18 + 36 * k for k in range(10)]
JO = [
    [42, 2.0],
    [55.0, 2.0],
    [55.78, 2.4],
    [55.78, 3.0],
    [55.2, 3.3],
    [45.9, 9.3],
    [45.5, 9.5],
    [44.5, 9.5],
    [44.5, 9.0],
    [42, 9.0],
    [42, 2.0],
]
P.part(
    "jog_rim",
    "Jog wheel: rim with ten windows",
    "jog",
    dict(
        dia=drw(111.56, "T4", "drawn", 0.05),
        top_dia=drw(91.33, "T4", "upper edge", 0.05),
        h=drw(9.5, "L7", "top above the face, square to it: 9.7 and 9.3", 0.3),
        recess_dia=drw(128.05, "T4", "drawn", 0.05),
        hub_dia=drw(89.03, "T4", "edge of the plate", 0.05),
    ),
    look=dict(
        type="jog_wheel",
        style="jog_compact ten light windows",
        top_finish="metal",
        top_color="#8f8f92",
        rim_color="#444446",
        hub_color="#8f8f92",
        light=RED,
    ),
    dims=dict(
        opening_dia=drw(128.05, "T4", "drawn", 0.05),
        window_count=drw(10, "T4", "counted", 0),
        window_pitch_deg=drw(36, "T4", "drawn", 0.1),
        window_first_deg=drw(18, "T4", "middle of the first window from the rear", 0.1),
        window_r0=drw(47.46, "T4", "upper edge of a window", 0.05),
        window_r1=drw(52.93, "T4", "lower edge of a window", 0.05),
        window_span_top_deg=drw(26, "T4", "at the upper edge", 0.3),
        window_span_bottom_deg=drw(29.7, "T4", "at the lower edge", 0.3),
        light_r0=drw(49.94, "T4", "lit strip", 0.1),
        light_r1=drw(52.2, "T4", "lit strip", 0.1),
    ),
    profile=dict(
        kind="solids",
        what="cone with ten windows; the lit strip lies at the foot of each",
        c="drw",
        src="L7+T4",
        tol=0.35,
        base="top face",
        solids=[dict(rz=JO)]
        + [dict(xy=sector(47.4, 53.0, a - 13.6, a + 13.6), h=9, at=[0, 0, 4.0], cut=True) for a in WINC]
        + [dict(xy=sector(49.94, 52.2, a - 13.2, a + 13.2), h=0.6, at=[0, 0, 4.0], colour="#ff1420", glow=1.0) for a in WINC],
    ),
    material="plastic",
    colour="#444446",
    finish="satin dark grey",
    light=dict(
        colour="#444446",
        where="ten strips at the foot of the windows: red, with blue in the four windows at 45 degrees on the maker photo; the colours can be set",
    ),
    detail=[
        "The windows are pockets in the sloped side: slanted ends, a dark inner wall, a lit strip 2.3 mm wide along the lower edge.",
        "It stands in a black gloss dish 128 mm wide that slopes down from the keys; a thin bright line runs along the edge of the dish.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.0, "the plate is a touch sensor", 0.2)),
    refs=[
        ("T4", "plan"),
        ("L7", "side outline"),
        ("LEFT", "rim with its windows from the end"),
        ("HERO", "windows close up, lit"),
        ("UBLACK", "unlit"),
    ],
    build=["Turn the outline.", "Cut ten pockets.", "Lit strip in each."],
    unknown=["height of the pocket floor"],
)
P.part(
    "jog_plate",
    "Jog wheel: metal plate",
    "jog",
    dict(dia=drw(89.0, "T4+TOP", "89.03 drawn, 88.9 on the photo", 0.1), h=est(0.5, "thin sheet", 0.2)),
    look=dict(type="jog_plate"),
    material="metal sheet",
    colour="#8f8f92",
    finish="silver grey with a fine sparkling grain, no print",
    refs=[("T4", "circle"), ("TOP", "plate from above"), ("HERO", "grain at an angle"), ("UBLACK", "plate of a used unit")],
    build=["Flat disc, fine grain, low gloss metal."],
)
P.part(
    "jog_dish",
    "Dish round the jog wheel",
    "panel",
    dict(
        dia=drw(128.05, "T4", "drawn", 0.05), h=est(5.1, "depth of the dish is 4; it is seen only from above and at an angle", 2)
    ),
    profile=dict(
        kind="revolve",
        rz=[[42, 0], [57.5, 0], [64.0, 4.0], [64.0, 5.1], [63.3, 5.1], [56.5, 1.2], [42, 1.2], [42, 0]],
        base="its underside, 5.2 mm under the top face",
        c="est",
        src="HERO",
        tol=2,
    ),
    look=dict(type="panel"),
    material="plastic",
    colour="#0a0a0b",
    finish="high gloss black, a bright line along its outer edge",
    refs=[("T4", "two circles, 128.05 and 126.66"), ("HERO", "dish close up"), ("HIGH", "dish from the front")],
    build=["Turned ring that slopes down toward the wheel."],
    unknown=["depth"],
)


# ---- sockets -----------------------------------------------------------------------------------------------------------------------
def rca(id, name, colour, code, **k):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=photo(8.9, "REAR", "metal barrel", 0.2),
            protrude=est(4.2, "as the usual panel socket; the bay hides it in the end drawing", 1.5),
        ),
        look=dict(type="socket", style=f"rca_{colour}"),
        dims=dict(
            wall_hole_dia=drw(11.45, "R7", "drawn", 0.15),
            insert_dia=photo(6.3, "REAR", "coloured insert", 0.2),
            hole_dia=photo(3.2, "REAR", "hole for the pin", 0.2),
        ),
        profile=dict(
            kind="solids",
            what="metal barrel in a dark hole, coloured insert, hole for the pin",
            c="photo",
            src="REAR+R7",
            tol=0.3,
            base="panel of the rear bay",
            solids=[
                dict(cyl=[6.3, 3.0], at=[0, 0, 1.3], colour=code),
                dict(cyl=[11.4, 0.1], at=[0, 0, 0], colour="#050506"),
                dict(cyl=[10.2, 0.7], at=[0, 0, 0], colour="#4a4a4c"),
                dict(cyl=[8.9, 4.2], at=[0, 0, 0], bevel=0.3, metal=True, colour="#cfcfd2"),
                dict(cyl=[6.3, 5], at=[0, 0, 2.6], cut=True),
                dict(cyl=[6.3, 2.6], at=[0, 0, 1.4], colour=code),
                dict(cyl=[3.2, 6], at=[0, 0, 0.3], cut=True),
            ],
        ),
        material="nickel barrel, plastic insert",
        colour=f"#cfcfd2 barrel, {code} insert",
        finish="bright nickel",
        standard="rca-panel-jack",
        maker_part="AKB7181 (the pair)",
        refs=[("REAR", "both sockets straight on"), ("R7", "position"), ("C_RCA", "close up"), ("UREAR", "sockets at an angle")],
        build=["Barrel, insert, hole."],
        **k,
    )


rca("rca_white", "RCA socket, left channel", "white", "#ecebe4")
rca("rca_red", "RCA socket, right channel", "red", "#d0202c", same_as="rca_white")
P.part(
    "jack_mic",
    "6.35 mm microphone socket",
    "socket",
    dict(dia=photo(10.4, "REAR", "nose", 0.2), protrude=est(2.4, "as the same socket in the DDJ-RB", 1.5)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        wall_hole_dia=drw(14.0, "R7+REAR", "drawn", 0.2),
        ring_outer_dia=photo(9.1, "REAR", "gold ring", 0.2),
        hole_dia=photo(6.5, "REAR", "hole", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="black nose with a gold ring in a dark hole",
        c="photo",
        src="REAR",
        tol=0.3,
        base="panel of the rear bay",
        solids=[
            dict(cyl=[10.4, 2.4], bevel=0.3, colour="#3a3a3c"),
            dict(cyl=[14.0, 0.1], colour="#050506"),
            dict(cyl=[9.1, 2.5], metal=True, colour="#c9a24a"),
            dict(cyl=[6.5, 6], at=[0, 0, 0.3], cut=True),
        ],
    ),
    material="black plastic, gold plated ring",
    colour="#3a3a3c",
    finish="satin, bright ring",
    standard="jack-6.35-panel",
    refs=[("REAR", "straight on"), ("C_RCA", "close up"), ("UREAR", "at an angle")],
    build=["Nose, ring, hole."],
)
P.part(
    "jack_635",
    "6.35 mm headphone socket",
    "socket",
    dict(dia=drw(11.6, "L7", "outer ring", 0.15), protrude=est(0.4, "nearly flush", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(ring_outer_dia=drw(9.3, "L7", "drawn", 0.1), hole_dia=photo(6.5, "LEFT", "dark hole", 0.2)),
    profile=dict(
        kind="solids",
        what="black collar, gold ring, hole",
        c="drw",
        src="L7+LEFT",
        tol=0.2,
        base="panel at the left end",
        solids=[
            dict(cyl=[11.6, 0.2], colour="#0a0a0b"),
            dict(cyl=[9.3, 0.4], metal=True, colour="#cdb274"),
            dict(cyl=[6.5, 2], at=[0, 0, 0.15], colour="#020202", cut=True),
        ],
    ),
    material="plastic, gold plated ring",
    colour="#0a0a0b",
    finish="satin, bright ring",
    standard="jack-6.35-panel",
    maker_part="DKN1622",
    refs=[("L7", "four circles"), ("LEFT", "straight on"), ("ULEFT", "used unit")],
    build=["Collar, ring, hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=drw(8.0, "L7", "outer ring", 0.15), protrude=est(0.3, "nearly flush", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(bush_dia=drw(6.4, "L7", "drawn", 0.1), hole_dia=drw(3.7, "L7", "drawn", 0.1)),
    profile=dict(
        kind="solids",
        what="black bush with a hole",
        c="drw",
        src="L7+LEFT",
        tol=0.2,
        base="panel at the left end",
        solids=[
            dict(cyl=[8.0, 0.2], colour="#5a5a5c"),
            dict(cyl=[6.4, 0.3], colour="#1c1c1e"),
            dict(cyl=[3.7, 2], at=[0, 0, 0.1], cut=True),
        ],
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=[("L7", "circles"), ("LEFT", "straight on"), ("ULEFT", "used unit")],
    build=["Bush, hole."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(dia=photo(10.5, "REAR+R7", "dark hole in the panel", 0.2), protrude=est(0.3, "nearly flush", 0.8)),
    look=dict(type="socket", style="dc_barrel"),
    dims=dict(
        nose_dia=photo(8.1, "REAR", "grey ring", 0.2),
        mouth_dia=photo(7.1, "REAR", "inside of the grey ring", 0.2),
        pin_dia=photo(2.9, "REAR", "ring round the pin", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="round socket with a centre pin",
        c="photo",
        src="REAR",
        tol=0.3,
        base="panel of the rear bay",
        solids=[
            dict(cyl=[10.5, 0.1], colour="#050506"),
            dict(rz=[[3.55, 0], [4.05, 0], [4.05, 0.3], [3.55, 0.3], [3.55, 0]], colour="#6a6a6c"),
            dict(cyl=[2.9, 0.25], metal=True, colour="#77777a"),
        ],
    ),
    material="black plastic, metal pin",
    colour="#050506",
    finish="satin",
    standard="dc-barrel-panel",
    maker_part="DKN1649",
    refs=[("REAR", "straight on"), ("C_USB", "close up"), ("UREAR", "used unit")],
    build=["Hole, ring, pin."],
    unknown=["bore of the plug"],
)
P.part(
    "usb_b",
    "USB type B socket with its plate",
    "socket",
    dict(
        w=drw(14.1, "R7", "plate", 0.15), hgt=drw(13.1, "R7", "plate", 0.15), protrude=est(0.1, "plate level with the panel", 0.5)
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(mouth_w=drw(8.8, "R7", "mouth", 0.2), mouth_h=drw(8.1, "R7", "mouth", 0.2)),
    profile=dict(
        kind="solids",
        what="metal plate, mouth with two cut corners, dark tongue; own y runs down",
        c="drw",
        src="R7+REAR",
        tol=0.3,
        base="panel of the rear bay",
        solids=[
            dict(box=[14.1, 13.1, 0.1], metal=True, colour="#b9b9bc"),
            dict(
                xy=[[-4.4, 4.0], [-4.4, -2.0], [-2.4, -4.1], [2.4, -4.1], [4.4, -2.0], [4.4, 4.0]],
                h=0.06,
                at=[0, 0, 0.1],
                colour="#0c0c0d",
            ),
            dict(box=[5.6, 3.0, 0.06], at=[0, 0.3, 0.16], colour="#5a5a5c"),
        ],
    ),
    material="metal shell",
    colour="#b9b9bc",
    finish="satin nickel",
    standard="usb-b-panel",
    maker_part="DKN1237",
    refs=[("R7", "plate and mouth"), ("REAR", "straight on"), ("C_USB", "close up"), ("UREAR", "used unit")],
    build=["Plate, mouth, tongue."],
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=drw(15.8, "R7", "window in the panel", 0.15),
        hgt=drw(8.65, "R7", "window in the panel", 0.15),
        protrude=est(0.1, "level with the panel", 0.5),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(mouth_w=drw(11.6, "R7", "mouth", 0.2), mouth_h=drw(5.15, "R7", "mouth", 0.2)),
    profile=dict(
        kind="solids",
        what="shell in its window, mouth, tongue",
        c="drw",
        src="R7+REAR",
        tol=0.3,
        base="panel of the rear bay",
        solids=[
            dict(box=[15.8, 8.65, 0.06], r=0.8, colour="#050506"),
            dict(box=[13.6, 7.6, 0.1], metal=True, colour="#d8d8da"),
            dict(box=[11.6, 5.15, 0.06], at=[0, 0, 0.1], colour="#111112"),
            dict(box=[10.9, 1.5, 0.05], at=[0, -1.4, 0.16], colour="#454547"),
        ],
    ),
    material="metal shell",
    colour="#d8d8da",
    finish="bright nickel",
    standard="usb-a-panel",
    refs=[("R7", "outlines"), ("REAR", "straight on"), ("UREAR", "used unit")],
    build=["Window, shell, mouth, tongue."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=drw(3.12, "R7", "slot", 0.1), hgt=drw(7.14, "R7", "slot", 0.1), protrude=est(0.05, "a hole in the panel", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(frame_w=drw(4.93, "R7", "frame", 0.1), frame_h=drw(8.95, "R7", "frame", 0.1)),
    profile=dict(
        kind="solids",
        what="slot in a raised frame",
        c="drw",
        src="R7",
        tol=0.15,
        base="panel of the rear bay",
        solids=[
            dict(box=[4.93, 8.95, 0.1], r=0.6, colour="#3a3a3c"),
            dict(box=[3.12, 7.14, 0.05], at=[0, 0, 0.1], r=0.3, colour="#020202"),
        ],
    ),
    material="plastic",
    colour="#3a3a3c",
    finish="satin",
    standard="kensington-slot",
    refs=[("R7", "both outlines"), ("REAR", "straight on")],
    build=["Frame and slot."],
)
HK = [[-8.8, 10.5], [-8.8, 0.4], [-5.7, -10.0], [-4.4, -10.5], [4.4, -10.5], [5.7, -10.0], [8.8, 0.4], [8.8, 10.5]]
P.part(
    "cord_hook",
    "Cord hook",
    "other",
    dict(
        w=drw(17.6, "R7", "drawn", 0.2),
        hgt=drw(21.1, "R7", "drawn", 0.2),
        protrude=drw(6.9, "L7", "from the panel to 3.8 mm behind the rear edge", 0.5),
    ),
    look=dict(type="bracket"),
    profile=dict(
        kind="solids",
        what="wedge shaped hook, narrow at the top, with a sunk seat for its screw; own y runs down",
        c="drw",
        src="R7+L7+REAR",
        tol=0.4,
        base="panel of the rear bay",
        solids=[
            dict(xy=HK, h=6.9),
            dict(box=[13.4, 7.2, 6], at=[0, 6.6, 4.2], r=1, cut=True),
            dict(cyl=[6.3, 1.6], at=[0, 6.6, 4.2], bevel=0.5, metal=True, colour="#77777a"),
            dict(box=[3.8, 0.9, 1], at=[0, 6.6, 5.2], cut=True),
            dict(box=[0.9, 3.8, 1], at=[0, 6.6, 5.2], cut=True),
        ],
    ),
    material="plastic",
    colour="#19191b",
    finish="satin black",
    refs=[
        ("R7", "outline and screw"),
        ("L7", "hook from the end"),
        ("REAR", "hook straight on"),
        ("UREAR", "white hook at an angle"),
    ],
    detail=["The adapter cord and the USB cable are clamped behind it."],
    build=["Wedge from its outline.", "Seat and cross head screw."],
    unknown=["shape of its rear side"],
)

# ---- placement: case ----------------------------------------------------------------------------------------------------------------
P.place("case_top", "case", 190.0, 120.0, 0)
P.place("case_bottom", "case.bottom", 190.0, 120.0, 0, parent="case")
P.place("top_cover", "case.face", 190.0, 120.0, float(H) - 2.0, parent="case")
P.place("stand", "stand", drw(190.0, "T4", None, 0.1), drw(24.72, "T4", None, 0.15), -0.05, on_top=True, parent="case")
un = lambda v, n=None, t=1.5: photo(
    v, "UBOT+LEFT+REAR", n or "photo of the underside, scaled by the two feet that the rear drawing shows", t
)
for n, x, y in (
    ("rear_left", 32.0, 45.9),
    ("rear_right", 348.0, 45.9),
    ("rear_mid_left", 122.1, 19.3),
    ("rear_mid_right", 257.9, 19.3),
    ("front_left", 26.6, 197.3),
    ("front_right", 353.4, 197.3),
):
    P.place(
        "foot",
        f"foot_{n}",
        drw(x, "R7", "drawn", 0.2) if "mid" in n else un(x),
        un(y, "end photo, corrected for the distance; the end drawing has a foot at 30.9, no photo shows one there"),
        0,
        parent="case.bottom",
    )
for i, (x, y) in enumerate(((31.5, 30.6), (348.5, 30.6), (190.0, 23.4), (39.6, 209.3), (340.4, 209.3), (190.0, 198.0))):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        un(x),
        un(y),
        est(9.6, "head at the bottom of its well", 4),
        face="bottom",
        parent="case.bottom",
    )

# ---- placement: decks -------------------------------------------------------------------------------------------------------------------
DX = 225.10
TOPK = (
    ("loop_half", -35.0, "1/2X", "Loop half"),
    ("loop", -21.0, "LOOP", "Auto loop"),
    ("loop_double", -7.0, "2X", "Loop double"),
    ("pad_fx1", 7.0, "FX1", "Pad FX 1"),
    ("pad_fx2", 21.0, "FX2", "Pad FX 2"),
    ("pad_fx3", 35.0, "FX3", "Pad FX 3"),
)
LOWK = (
    ("cue", -139.76, "CUE", "Cue"),
    ("play", -157.26, "▶/❚❚", "Play/pause"),
    ("pad1", -172.93, "1", "Performance button 1"),
    ("pad2", 172.99, "2", "Performance button 2"),
    ("pad3", 158.99, "3", "Performance button 3"),
    ("pad4", 144.99, "4", "Performance button 4"),
)
for s, dx, sx in (("deck_left", 0.0, 15.43), ("deck_right", DX, 364.57)):
    cx, cy = 77.455 + dx, 145.042
    r = dx > 0
    P.put(
        "jog_rim",
        f"{s}.jog",
        (drw(round(cx, 2), "T4", "drawn", 0.05), drw(145.04, "T4", "drawn", 0.05)),
        s,
        "Jog wheel",
        manual_ref="deck 2",
    )
    P.place("jog_plate", f"{s}.jog_plate", round(cx, 2), 145.04, 9.05, on_top=True, parent=f"{s}.jog")
    P.place("jog_dish", f"{s}.jog_dish", round(cx, 2), 145.04, -5.2, on_top=True, parent="case")
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        (drw(sx, "T4", "drawn", 0.05), 41.0),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=sx, y0=17.7, y1=66.31, w=3.0),
        manual_ref="deck 1",
    )
    for id, a, t, n in TOPK + LOWK:
        u, v = pol(RM, a)
        P.put(
            "key_arc_wide" if id in ("cue", "play") else "key_arc",
            f"{s}.{id}",
            (round(cx + u, 2), round(cy + v, 2)),
            s,
            n,
            rot_deg=round(a, 2),
            manual_ref="deck "
            + dict(loop_half="11", loop="12", loop_double="13", cue="8", play="7").get(id, "14" if "fx" in id else "6"),
        )
    P.put("key_sync", f"{s}.sync", (sx, 106.03), s, "Sync", label="SYNC", manual_ref="deck 10")
    P.put("key_dome", f"{s}.shift", (15.43 + dx, 184.06), s, "Shift", label="SHIFT", manual_ref="deck 9")
    P.put("key_dome", f"{s}.pad_mode", (139.48 + dx, 184.06), s, "Hot cue / sampler", manual_ref="deck 3")
    P.put("led", f"{s}.led_hot_cue", (128.85 + dx, 192.97), s, "Hot cue light", label="HOT CUE", manual_ref="deck 4")
    P.put("led", f"{s}.led_sampler", (135.44 + dx, 199.11), s, "Sampler light", label="SAMPLER", manual_ref="deck 5")
# ---- placement: mixer ---------------------------------------------------------------------------------------------------------------------
for c, x, lx, qx, fx in ((1, 159.51, 139.48, 179.75, 170.49), (2, 220.49, 240.52, 200.25, 209.50)):
    for i, y, t, k in (("hi", 67.81, "HI", 3), ("low", 95.32, "LOW", 4), ("filter", 122.83, "FILTER", 5)):
        P.put("knob", f"mixer.{i}_{c}", (x, y), "mixer", f"{t}, channel {c}", label=t, manual_ref=f"mixer {k}")
    P.put("key_dome", f"mixer.load_{c}", (lx, 56.01), "mixer", f"Load, deck {c}", label="LOAD", manual_ref="browser 1")
    P.put("key_cue", f"mixer.phones_{c}", (qx, 131.54), "mixer", f"Headphones cue, channel {c}", manual_ref="mixer 10")
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (fx, 170.45),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=fx, y0=148.84, y1=193.26, w=3.0),
        manual_ref="mixer 6",
    )
P.put(
    "browse_knob",
    "mixer.browse",
    (190.0, 56.01),
    "mixer",
    "Browse, press to go on",
    label="BROWSE",
    sublabel="BACK",
    manual_ref="browser 2",
)
P.put("knob", "mixer.phones_level", (190.0, 95.32), "mixer", "Headphones level", label="LEVEL", manual_ref="mixer 8")
P.put(
    "key_master", "mixer.phones_master", (190.0, 118.03), "mixer", "Headphones cue, master", label="SELECT", manual_ref="mixer 9"
)
P.put("knob_small", "mixer.mic_level", (47.94, 42.0), "mixer", "Microphone level", label="MIC LEVEL", manual_ref="mixer 1")
P.put("knob_small", "mixer.master_level", (332.06, 42.0), "mixer", "Master level", label="MASTER LEVEL", manual_ref="mixer 2")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (190.0, 216.07),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    cap=dict(
        w=drw(8.5, "T4", "turned by 90 degrees", 0.05),
        d=drw(17.5, "T4", "turned by 90 degrees", 0.05),
        h=FH,
        color="#17171a",
        finish="satin",
        line=True,
        line_color="#f2f2f2",
    ),
    slot=dict(y=216.07, x0=167.19, x1=212.8, w=3.0),
    manual_ref="mixer 7",
)
P.put("key_power", "power.standby", (336.56, 16.99), "power", "Standby/on", label="STANDBY/ON", manual_ref="power 2")
P.put("led", "power.led", (325.06, 16.99), "power", "Standby/on light", manual_ref="power 1")
# ---- placement: rear bay and left end ---------------------------------------------------------------------------------------------------------
rr = lambda px, pz, n="drawn": (drw(rx(px), "R7", n, 0.25), drw(rz(pz), "R7", n, 0.25))
fy = dict(face="rear", face_y=PY)
P.put(
    "rca_red", "rear.master_r", rr(291.8, 67.74), "rear", "Master, right", label="R", style="rca_red", manual_ref="rear 6", **fy
)
P.put(
    "rca_white",
    "rear.master_l",
    rr(312.6, 67.78),
    "rear",
    "Master, left",
    label="L",
    style="rca_white",
    manual_ref="rear 6",
    **fy,
)
P.put("jack_mic", "rear.mic", rr(345.1, 67.6), "rear", "Microphone in", label="MIC", manual_ref="rear 7", **fy)
P.put("dc_in", "rear.dc_in", rr(85.0, 67.8), "rear", "DC in", label="DC IN", manual_ref="rear 2", **fy)
P.put("usb_b", "rear.usb_b", rr(114.87, 68.97), "rear", "USB, to the computer", label="USB", manual_ref="rear 3", **fy)
P.put(
    "usb_a", "rear.usb_a", rr(172.03, 71.4), "rear", "USB, to the tablet or phone", label="5 V 2100 mA", manual_ref="rear 4", **fy
)
P.put("kensington", "rear.lock", rr(226.8, 64.62), "rear", "Kensington security slot", manual_ref="rear 5", **fy)
P.place(
    "cord_hook",
    "rear.cord_hook",
    drw(rx(34.27), "R7", "drawn", 0.25),
    PY,
    drw(rz(70.3), "R7", "drawn", 0.25),
    face="rear",
    parent="case.bottom",
)
ll = lambda py, pz: (drw(yy(py), "L7", "drawn", 0.2), drw(round((94.29 - pz) * PT, 2), "L7", "drawn", 0.2))
lx = dict(face="left", face_x=GX)
P.put("jack_635", "left.phones_635", ll(74.12, 70.0), "left", "Headphones, 6.35 mm", manual_ref="side 1", **lx)
P.put("jack_35", "left.phones_35", ll(100.88, 70.0), "left", "Headphones, 3.5 mm", manual_ref="side 1", **lx)

# ---- printing ----------------------------------------------------------------------------------------------------------------------------------
WHITE, INK = "#e8e8e6", "#1c1c1d"


def bx(cx, cy, w, h):
    return [round(cx - w / 2, 2), round(cy - h / 2, 2), round(cx + w / 2, 2), round(cy + h / 2, 2)]


def say(t, cx, cy, w, h, s="T4", **k):
    P.print("printed_text", bx(cx, cy, w, h), s, text=t, size_mm=k.pop("size_mm", h), color=k.pop("color", WHITE), **k)


def field(t, cx, cy, w, h, tw, th, s="T4", **k):
    P.print(
        "printed_box",
        bx(cx, cy, w, h),
        s,
        text=t,
        text_rect=bx(cx, cy, tw, th),
        size_mm=th,
        text_color=INK,
        color=WHITE,
        corner_r=0.1,
        **k,
    )


def around(cx, cy, r):
    return bx(cx, cy, 2 * r, 2 * r)


def poly(pts, icon, s="T4", color=WHITE, **k):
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


def dots(pts, note, d=1.2):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_dots",
        [round(min(xs) - d / 2, 2), round(min(ys) - d / 2, 2), round(max(xs) + d / 2, 2), round(max(ys) + d / 2, 2)],
        "T4",
        points=[[round(x, 2), round(y, 2)] for x, y in pts],
        dot_mm=d,
        color=WHITE,
        note=note,
    )


def arcword(t, cx, cy, r, a0, a1, h, color=WHITE, s="T4", **k):
    P.print(
        "printed_arc_text",
        around(cx, cy, r + h),
        s,
        text=t,
        centre=[round(cx, 2), cy],
        r_mm=r,
        from_deg=a0,
        to_deg=a1,
        size_mm=h,
        color=color,
        **k,
    )


def turned(cx, cy, r, a, pts):
    t = math.radians(a)
    ox, oy = pol(r, a)
    return [[cx + ox + x * math.cos(t) - y * math.sin(t), cy + oy + x * math.sin(t) + y * math.cos(t)] for x, y in pts]


for s, dx in (("deck_left", 0.0), ("deck_right", DX)):
    cx, cy = round(77.455 + dx, 2), 145.04
    r = dx > 0
    f = math.radians
    disc = [[cx + 81.84 * math.sin(f(a)), cy - 81.84 * math.cos(f(a))] for a in range(0, 360, 3)]
    poly(
        [[min(max(x, 1.6), 378.4), y] for x, y in disc],
        "disc",
        color="#313132",
        note="smooth darker disc round the jog, cut off at the side of the unit",
    )
    poly(sector(64.02, 82.55, -42.32, 42.32, cx, cy, 24), "joint", color="#050506", note="black joint round the six upper keys")
    poly(sector(64.02, 82.55, 137.68, 229.24, cx, cy, 26), "joint", color="#050506", note="black joint round the six lower keys")
    P.print(
        "printed_arc",
        around(cx, cy, 64.03),
        "T4+HERO",
        centre=[cx, cy],
        r_outer=64.03,
        r_middle_of_line=63.7,
        arcs=[dict(a0=0, a1=360, w0=0.6, w1=0.6)],
        color="#a8a8aa",
        note="bright edge of the dish",
    )
    for a, b in ((-42.0, -33.3), (-9.4, -0.6), (0.8, 16.4), (26.3, 41.9)):
        poly(sector(85.39, 85.96, a, b, cx, cy, 8), "arc line", note="line beside the heading")
    arcword("AUTO LOOP/", cx, cy, 83.9, -32.4, -17.6, 2.7)
    poly(
        turned(cx, cy, 85.2, -13.5, [[-5.3, -1.65], [5.3, -1.65], [5.3, 1.65], [-5.3, 1.65]]),
        "field",
        note="white field with dark letters",
    )
    arcword("MANUAL", cx, cy, 84.1, -16.7, -10.3, 2.2, INK, note="second use, with SHIFT")
    arcword("PAD FX", cx, cy, 84.3, 17.3, 25.6, 2.7)
    for (id, a, t, _), w, h in zip(TOPK, (6.6, 8.4, 4.7, 6.1, 6.6, 6.6), (3.1,) * 6):
        q = math.degrees(w / 2 / 73.3)
        arcword(t, cx, cy, round(73.3 - h / 2, 2), round(a - q, 2), round(a + q, 2), h, RED, level=0.4, lit=True)
    for (id, a, t, _), w, h, col in zip(
        LOWK, (7.0, 8.6, 1.4, 2.8, 3.1, 3.1), (3.5, 2.9, 4.3, 4.3, 4.3, 4.3), (AMBER, GREEN, RED, RED, RED, RED)
    ):
        q = math.degrees(w / 2 / 73.3)
        if id != "play":
            arcword(
                t,
                cx,
                cy,
                round((72.2 if id == "cue" else 73.3) + h / 2, 2),
                round(a + q, 2),
                round(a - q, 2),
                h,
                col,
                level=0.4,
                lit=True,
                reads="from outside",
            )
        else:
            for icon, pts in (
                ("triangle", [[4.2, -1.45], [4.2, 1.45], [0.9, 0]]),
                ("bar", [[-0.35, 1.5], [0.05, 1.5], [0.75, -1.5], [0.35, -1.5]]),
                ("bar", [[-2.1, -1.45], [-1.1, -1.45], [-1.1, 1.45], [-2.1, 1.45]]),
                ("bar", [[-3.9, -1.45], [-2.9, -1.45], [-2.9, 1.45], [-3.9, 1.45]]),
            ):
                poly(turned(cx, cy, 73.3, a, pts), icon, color=GREEN, level=0.4, lit=True)
    poly(
        turned(cx, cy, 79.6, -139.8, [[-1.75, -1.3], [1.75, -1.3], [1.75, 1.3], [-1.75, 1.3]]),
        "field",
        level=0.4,
        note="small white field on the CUE key: back to the start, with SHIFT",
    )
    poly(turned(cx, cy, 79.6, -139.8, [[-0.9, -0.85], [-0.9, 0.85], [0.75, 0]]), "triangle", color=INK, level=0.45)
    poly(turned(cx, cy, 79.6, -139.8, [[0.85, -0.85], [1.15, -0.85], [1.15, 0.85], [0.85, 0.85]]), "bar", color=INK, level=0.45)
    # SEARCH: white field with a point at each end
    m = -59.4 if r else 59.4
    body = sector(66.75, 70.3, m - 7.6, m + 7.6, cx, cy, 8)
    tip0, tip1 = [[cx + u, cy + v] for u, v in (pol(68.5, m - 9.2), pol(68.5, m + 9.2))]
    poly(
        body[:9] + [tip1] + body[9:] + [tip0],
        "field with a point at each end",
        note="white field; the jog searches when SHIFT is held",
    )
    arcword("− SEARCH +", cx, cy, 67.5, round(m - 7.4, 2), round(m + 7.4, 2), 2.05, INK)
    poly(
        [[11.82 + dx + a, 175.2 + b] for a, b in ((-4.4, -1.6), (4.4, -1.6), (4.4, 1.6), (-4.4, 1.6))],
        "field",
        note="white field with dark letters",
    )
    say("SHIFT", 11.82 + dx, 175.2, 7.9, 2.15, color=INK)
    arcword("HOT CUE", cx, cy, 68.1, 137.2, 125.4, 2.35, reads="from outside")
    arcword("SAMPLER", cx, cy, 77.2, 137.4, 126.2, 2.35, reads="from outside")
    sx = 364.57 if r else 15.43
    tx = 352.85 if r else 27.2
    say("TEMPO", sx, 12.16, 12.18, 2.62)
    say("SYNC", 368.5 if r else 11.6, 113.92, 9.26, 2.61)
    say("−", tx, 20.5, 2.5, 0.5, size_mm=2.5)
    say("0", tx, 41.85, 1.7, 2.54)
    say("+", tx, 63.69, 2.52, 2.52)
    dots([(tx, 31.22), (tx, 52.8)], "between − and 0 and between 0 and +")
say("MIC LEVEL", 47.95, 32.63, 17.75, 2.55)
say("MASTER", 332.06, 29.0, 14.1, 2.55)
say("LEVEL", 332.06, 32.7, 10.4, 2.55)
say("STANDBY/ON", 337.4, 12.2, 20.2, 2.25)
P.print("printed_line", [319.73, 11.83, 322.73, 12.53], "T4", points=[[319.73, 12.18], [322.73, 12.18]], line_mm=0.7, color=WHITE)
P.print(
    "printed_icon",
    [323.94, 10.66, 326.42, 13.45],
    "T4",
    icon="power",
    color=WHITE,
    line_mm=0.3,
    outline=[
        [round(325.18 + 1.1 * math.sin(math.radians(a)), 2), round(12.3 - 1.1 * math.cos(math.radians(a)), 2)]
        for a in range(35, 330, 20)
    ]
    + [
        [round(325.18 + 1.1 * math.sin(math.radians(a)), 2), round(12.3 - 1.1 * math.cos(math.radians(a)), 2)]
        for a in range(315, 34, -20)
    ],
    note="open circle with a bar",
)
P.print("printed_line", [325.05, 10.7, 325.35, 12.2], "T4", points=[[325.2, 10.8], [325.2, 12.1]], line_mm=0.28, color=WHITE)
say("LOAD", 139.86, 46.3, 9.12, 2.63)
say("LOAD", 240.45, 46.4, 9.12, 2.63)
say("1", 159.31, 46.27, 1.24, 2.94)
say("2", 220.44, 46.07, 1.99, 2.99)
say("BROWSE/", 185.35, 46.1, 16.3, 2.66)
field("BACK", 198.65, 46.1, 8.6, 3.0, 7.6, 2.2, note="second use, with SHIFT")
P.brand(bx(190.0, 69.7, 26.0, 3.0), "T4", "model name")
say("DJ CONTROLLER", 190.16, 74.02, 22.47, 2.03)
P.brand([10.5, 226.6, 42.6, 232.0], "T4", "maker logo")


def phones(x, y):
    poly(
        [
            [x - 1.25, y + 0.55],
            [x - 1.25, y - 0.5],
            [x - 0.9, y - 1.25],
            [x, y - 1.6],
            [x + 0.9, y - 1.25],
            [x + 1.25, y - 0.5],
            [x + 1.25, y + 0.55],
            [x + 1.25, y + 1.6],
            [x + 0.75, y + 1.6],
            [x + 0.75, y + 0.5],
            [x + 1.0, y + 0.5],
            [x + 1.0, y - 0.45],
            [x + 0.7, y - 1.05],
            [x, y - 1.33],
            [x - 0.7, y - 1.05],
            [x - 1.0, y - 0.45],
            [x - 1.0, y + 0.5],
            [x - 0.75, y + 0.5],
            [x - 0.75, y + 1.6],
            [x - 1.25, y + 1.6],
        ],
        "headphones",
    )


phones(184.14, 83.2)
say("LEVEL", 191.86, 83.19, 10.33, 2.5)
phones(182.41, 110.5)
say("SELECT", 191.5, 110.42, 13.1, 2.62)
for x, ids in ((159.51, ("F2849", "F2848")), (220.49, None)):
    say("HI", x + 0.03, 55.09, 2.96, 2.5)
    say("LOW", x + 0.2, 82.75, 7.63, 2.64)
    say("FILTER", x + 0.1, 110.44, 11.35, 2.5)
    for y in (67.81, 95.32):
        dots([(x, y - 9.36), (x - 4.55, y + 7.74), (x + 4.55, y + 7.74)], "scale: middle and both ends")
    for i in ("F2849", "F2848"):
        poly(
            [[px + x - 159.51, py] for px, py in T[i].pts],
            "arc of the filter scale",
            note="white arc, thin at the middle, wide at the end",
        )
dots([(185.45, 103.1), (194.55, 103.1)], "both ends of the headphones level")
dots([(43.43, 48.79), (52.45, 48.8)], "both ends of MIC LEVEL")
dots([(327.63, 48.79), (336.69, 48.77)], "both ends of MASTER LEVEL")
dots([(x, 152.13 + 9.4525 * k) for x in (184.76, 195.38) for k in range(5)], "scale of the channel faders")
dots([(170.56 + 9.755 * k, 203.35) for k in range(5)], "scale of the crossfader")
P.print("printed_fill", bx(190.0, 118.03, 11.0, 6.0), "T4", level=1.5, color="#0b0b0c", corner_r=2.9, note="black top of the key")
say("MASTER", 190.05, 118.03, 8.78, 2.06, level=1.55, color=AMBER, lit=True)
[
    P.print(
        "printed_fill",
        bx(x, 131.54, 6.0, 6.0),
        "T4",
        level=1.5,
        color="#0b0b0c",
        corner_r=2.99,
        note="black top of the key inside the lit edge",
    )
    for x in (179.75, 200.25)
]
say("1", 179.6, 131.54, 1.23, 2.92, level=1.55, color=AMBER, lit=True)
say("2", 200.25, 131.55, 1.99, 2.98, level=1.55, color=AMBER, lit=True)
# rear bay (x seen from above, z above the desk); everything lies on the panel, 10.8 mm behind the rear edge
rs = lambda t, x, z, w, h, **k: say(t, x, z, w, h, "REAR", face="rear", face_y=PY, **k)
rs("DC IN", 268.0, 6.6, 9.4, 2.35)
rs("USB", 248.2, 6.6, 7.2, 2.35)
rs("MASTER", 122.4, 6.6, 14.6, 2.5)
rs("MIC", 93.4, 6.6, 6.6, 2.5)
rs("R", 136.0, 10.4, 1.8, 2.1)
rs("L", 108.4, 10.4, 1.5, 2.1)
rs("5 V", 217.4, 22.4, 3.6, 2.3)
rs("2100 mA", 205.7, 22.4, 11.2, 2.3)
rs("12V", 262.8, 26.4, 4.4, 2.0)


def ri(pts, icon, **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_icon",
        [min(xs), min(ys), max(xs), max(ys)],
        "REAR",
        face="rear",
        face_y=PY,
        icon=icon,
        outline=pts,
        color=WHITE,
        **k,
    )


for a, b, z in ((212.1, 214.6, 22.7), (212.1, 212.8, 21.8), (213.0, 213.7, 21.8), (213.9, 214.6, 21.8)):
    ri([[a, z], [b, z], [b, z + 0.3], [a, z + 0.3]], "bar of the direct current sign")
ri([[267.0, 26.4], [268.2, 27.6], [269.4, 26.4], [268.2, 25.2]], "plus pole", line_mm=0.25)
ri([[272.6, 26.4], [273.8, 27.6], [275.0, 26.4], [273.8, 25.2]], "minus pole", line_mm=0.25)
ri(
    [[270.6, 26.4], [270.9, 26.7], [271.2, 26.4], [270.9, 26.1]],
    "centre pole",
    note="polarity sign: minus, socket, plus on one line",
)
ri([[246.5, 25.9], [246.5, 27.8], [249.9, 27.8], [249.9, 25.9]], "laptop screen", line_mm=0.28)
ri([[245.9, 25.1], [250.5, 25.1], [250.1, 25.55], [246.3, 25.55]], "laptop base")
P.print(
    "printed_icon",
    [171.5, 5.1, 174.5, 9.3],
    "REAR",
    face="rear",
    face_y=PY,
    icon="padlock",
    color=WHITE,
    outlines=[
        [[171.5, 5.1], [171.5, 7.5], [174.5, 7.5], [174.5, 5.1]],
        [
            [171.9, 7.5],
            [171.9, 8.2],
            [172.2, 8.9],
            [173.0, 9.3],
            [173.8, 8.9],
            [174.1, 8.2],
            [174.1, 7.5],
            [173.6, 7.5],
            [173.6, 8.1],
            [173.4, 8.6],
            [173.0, 8.8],
            [172.6, 8.6],
            [172.4, 8.1],
            [172.4, 7.5],
        ],
    ],
    note="closed padlock under the slot; plain, without the letter of the lock maker",
)
P.print(
    "printed_line",
    [53.2, 16.2, 59.4, 16.5],
    "L7",
    face="left",
    face_x=GX,
    points=[[53.2, 16.35], [59.4, 16.35]],
    line_mm=0.3,
    color="#77777a",
    note="line between the two sockets",
)
P.print(
    "printed_icon",
    [71.2, 14.3, 74.9, 18.6],
    "L7",
    face="left",
    face_x=GX,
    icon="headphones",
    color="#77777a",
    outline=[
        [71.4, 15.9],
        [71.4, 17.0],
        [71.9, 18.0],
        [73.05, 18.5],
        [74.2, 18.0],
        [74.7, 17.0],
        [74.7, 15.9],
        [74.7, 14.4],
        [74.0, 14.4],
        [74.0, 15.9],
        [74.4, 15.9],
        [74.4, 17.0],
        [74.0, 17.8],
        [73.05, 18.2],
        [72.1, 17.8],
        [71.7, 17.0],
        [71.7, 15.9],
        [72.1, 15.9],
        [72.1, 14.4],
        [71.4, 14.4],
    ],
)

# ---- spare parts ---------------------------------------------------------------------------------------------------------------------------------
SHOP = "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-ddj-xdj-controller-spare-parts/"
IMG = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
for a, n, f, w in (
    (["jack_35"], "XKN3017", "374400/116663/XKN3017__95031.1673029514.png", "the headphone socket on its own"),
    (["dc_in"], "DKN1649", "372419/116810/DKN1649__60070.1677597417.png", "the DC socket on its own"),
    (
        ["usb_b"],
        "DKN1237",
        "372412/114187/usb-b-port-jack-connector-pioneer-ddj-cdj-djm-xdj-8__02917.1556868595.jpg",
        "the USB socket on its own",
    ),
    (
        ["jack_635"],
        "DKN1622",
        "372417/114191/jack-headphone-6-35mm-ja4001-2__86531.1556868597.jpg",
        "the headphone socket on its own",
    ),
    (
        ["rca_white", "rca_red"],
        "AKB7181",
        "370976/113833/jack-master-out-ja702-3__14243.1556868451.jpg",
        "the pair of sockets on its own",
    ),
    (["fader_cap"], "DCV1024", "371947/116265/DCV1024_New__28454.1647961650.jpg", "the channel fader without its cap"),
    (
        ["tempo_cap"],
        "DCV1034",
        "371953/114108/tempo-fader-vr1208-vr2201-2__70911.1556868557.jpg",
        "the tempo fader without its cap",
    ),
):
    P.spare(a, n, IMG + f, SHOP, w)
# ---- cameras ---------------------------------------------------------------------------------------------------------------------------------------
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file("TOP", "work/flat.json", note="Straight-on top view with the drawn outlines laid over it.")
for k, f in (("HERO", "hero"), ("HIGH", "high"), ("PHONE", "k9")):
    if os.path.exists(os.path.join(P.raw, f"work/cam-{f}.json")):
        P.camera_file(k, f"work/cam-{f}.json")
P.gaps = [
    "Inside: nothing measured; the exploded view and the parts list of the service manual ask for a login.",
    "Right end: no picture shows it straight on; the rear photo and the angled photos show a closed wall like the left one, without sockets.",
    "Front wall: no straight picture; its outline comes from the end photo, it carries no socket and no print.",
    "Depth of the groove for the tablet: not readable, taken as 14 mm.",
    "Depth of the dish round the jog wheel: taken as 4 mm.",
    "Feet and screws: from one photo of the underside and the straight end photo, about 1.5 mm; the end drawing shows a foot where no photo has one.",
    "How far the sockets stand out of the rear panel: not drawn.",
    "Height of the fader caps: 15.3 mm on the rear drawing, about 14 on the photos.",
    "White version: seen on photos, colours not measured.",
    "Type plate and print on the bottom: only described.",
]
P.brief = dict(
    summary="Small two-deck controller in black with a warm grey face that slopes toward the player: silver jog wheels with ten lit windows, all keys laid in arcs round them, a groove for a tablet along the rear.",
    start_from="A new case; knob and fader mechanics as on the DDJ-SB family.",
    new_shapes=[
        "Gloss case with curved walls and a chamfered foot.",
        "Curved keys in two arcs of six.",
        "Jog wheel with ten light windows.",
        "Groove for a tablet.",
        "Rear bay with an upright panel, cord hook.",
    ],
)
P.play = [
    "Jog wheel: scratch on the plate, nudge on the rim; with SHIFT it searches.",
    "Arc behind the jog: loop half, loop, loop double and three pad effects.",
    "Arc in front of it: CUE, PLAY/PAUSE and four performance buttons; the round key beside them changes hot cue and sampler.",
    "HI, LOW, FILTER and the channel fader: per channel. Crossfader: between the two sides.",
    "BROWSE turns through the library, press to go on; LOAD puts the track on a deck.",
    "The lights in the jog windows follow the track.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
