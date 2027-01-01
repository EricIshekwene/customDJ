"""Akai Professional APC mini mk2 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py            (needs the private raw folder; see sources.json)
x, y and plan sizes come from the vector top view on page 5 of the maker's guide. The guide squeezes it 0.31 % across (its ten
drawn number discs show it); corrected for that and scaled to the published width of 240 mm, its depth is 209.9 mm: published 210.
Heights come from the maker's straight front, rear and end pictures and from angled pictures with solved cameras."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "akai-apc-mini-mk2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
sin, cos = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda L: [[round(float(v), 2) for v in q] for q in L]

# ---- 1. sources ----------------------------------------------------------------------------------------------------------
G = "manual/84199-APCMINI2UserGuide.pdf"
P.source("G3", G, page=3, title="User guide 1.6, p.3: what is in the box")
P.source("G5", G, page=5, title="User guide 1.6, p.5: top view drawing with numbers", tag="drw", tol=0.15)
P.source("G6", G, page=6, title="User guide 1.6, p.6: what the USB port, lock slot and keys do")
P.source("G7", G, page=7, title="User guide 1.6, p.7: faders, clip buttons")
P.source("G8", G, page=8, title="User guide 1.6, p.8: scene launch buttons, Shift")
P.source("G74", G, page=74, title="User guide 1.6, p.74: technical specifications")
HK = "thedjhookup_apcmini_"
P.source("TOP", HK + "ortho_webk.png", title="Maker picture, straight-on top view, 3000 px", tag="photo", tol=0.2)
P.source(
    "HERO_R",
    HK + "angle_left_webk.png",
    title="Maker picture, three-quarter view from the front right, right end visible, 3000 px",
)
P.source(
    "HERO_L",
    HK + "angle_right_webk.png",
    title="Maker picture, three-quarter view from the front left, left end visible, 3000 px",
)
P.source("FRONT", HK + "side_front_webk.png", title="Maker picture, straight front view, 3000 px", tag="photo", tol=0.2)
P.source("REAR", HK + "side_rear_webk.png", title="Maker picture, straight rear view, 3000 px", tag="photo", tol=0.2)
P.source("LEFT", HK + "side_left_webk.png", title="Maker picture, straight view of the left end, 3000 px", tag="photo", tol=0.2)
P.source(
    "RIGHT", HK + "side_right_webk.png", title="Maker picture, straight view of the right end, 3000 px", tag="photo", tol=0.2
)
BN = "bonedo_AKAI_APC_mini_key25_mk2_"
P.source(
    "TEST",
    BN + "XX_apcmini.jpg",
    title="Magazine photo of the whole test unit from the front and above, 4526 px",
    tag="photo",
    tol=0.3,
)
P.source("TEST_D", BN + "XX_apcmini_detail.jpg", title="Magazine photo, lit pads and scene keys close up, 3618 px")
P.source("TEST_S", BN + "XX_Akai_Sizes.jpg", title="Magazine photo, unit switched off, faders and right half close up, 6016 px")
P.source(
    "TEST_U",
    BN + "XX_AKAI_USB_B.jpg",
    title="Magazine photo, rear edge with USB socket and pads very close; behind it the underside of the sister APC Key 25 mk2, 5835 px",
)
P.source("TEST_N", BN + "KEy-Mode-Lights.jpg", title="Magazine photo in the dark, note mode lamps, 7780 px")
P.source("UNDER_A", "imageflux_20261205_165213.jpg", title="Used unit A, whole underside, 1280 px", tag="photo", tol=0.5)
P.source("UNDER_B", "imageflux_20261205_173614.jpg", title="Used unit B, whole underside, 1280 px", tag="photo", tol=0.5)
P.source("USED_T", "imageflux_20261205_173549.jpg", title="Used unit B switched off, from above, 1280 px")
P.source("USED_L", "imageflux_20261205_165201.jpg", title="Used unit A switched off, left end at an angle, 1280 px")
P.source("USED_R", "imageflux_20261205_165206.jpg", title="Used unit A switched off, right end at an angle, 1280 px")
P.source("USED_B", "imageflux_20261205_173559.jpg", title="Used unit B switched off, rear at an angle, 1280 px")
P.source("BOX", "imageflux_IMG_1796460563200.jpg", title="Used unit B: booklets and the USB cable, 1280 px")

T = lambda v, how, tol=0.15: drw(v, "G5", how, tol)  # read off the top drawing
O = lambda v, how, tol=0.2: photo(v, "TOP", how, tol)
U = lambda v, how="mean of both photos from below, laid flat on the outline; they agree within 0.4 mm", tol=0.5: photo(
    v, "UNDER_A+UNDER_B", how, tol
)
Q = lambda v, src, how, tol=0.2: photo(v, src, how, tol)

# ---- 2. body -------------------------------------------------------------------------------------------------------------
W, D = pub(240, "G74", "9.5 in"), pub(210, "G74", "8.3 in")
ALL4 = "LEFT+RIGHT+FRONT+REAR"  # tools/heights.py in the raw folder: one model for the 28 rows read there
FOOT = Q(2.8, ALL4, "desk to the flat red underside, all four side pictures solved together", 0.25)
CHEEK = Q(24.1, ALL4, "desk to the top of the red end walls, solved together", 0.2)
H = Q(23.5, ALL4, "desk to the black top face, solved together", 0.2)
CAP_H = Q(7.55, ALL4, "top face to the raised ends of a fader cap, solved together", 0.2)
CAP_LOW = Q(
    2.6,
    "HERO_L+HERO_R",
    "the skirt of the cap reaches this far below the top face, outline laid over both pictures; 0.3 mm over the trough floor",
    0.4,
)
PAD_H, KEY_H = Q(1.8, ALL4 + "+HERO_L", "top face to the flat top of a pad; 1.85 on the side pictures, 1.7 at an angle", 0.2), Q(
    1.8, "RIGHT+FRONT", "top face to the flat top of a key, level with the pads", 0.2
)
WELL = Q(
    2.9, "HERO_L+HERO_R", "top face to the floor of a fader trough, from the ends of the slits on six troughs; 2.6 to 3.0", 0.3
)
RECESS = Q(1.0, "HERO_L+HERO_R", "depth of the long recess in the end walls: its floor outline laid over both pictures", 0.25)
h, ck, ft, ch, cl, wl = (float(v) for v in (H, CHEEK, FOOT, CAP_H, CAP_LOW, WELL))
FEET = [("rear_left", 19.3, 25.6), ("rear_right", 220.7, 25.6), ("front_left", 19.3, 184.4), ("front_right", 220.7, 184.4)]
SCREWS = [
    (7.8, 9.3),
    (31.8, 9.3),
    (82.1, 9.2),
    (158.1, 9.2),
    (232.4, 9.3),
    (107.5, 78.4),
    (5.2, 106.7),
    (232.6, 106.8),
    (7.7, 199.2),
    (82.0, 199.1),
    (158.0, 199.2),
    (232.3, 199.2),
]
P.identity = dict(
    brand="Akai Professional",
    model="APC mini mk2",
    maker="inMusic Brands",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=est(2022, "the file of guide 1.6 was last changed in April 2022; no launch date was looked up"),
    status="on sale at several shops in December 2026",
    colours=["black with red ends and underside"],
    made_for="the music program Ableton Live",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=T(0.48, "plan corner of the red end walls, almost sharp"),
    published=dict(
        width_mm=W,
        depth_mm=D,
        height_mm=pub(32, "G74", "1.3 in; desk to the top of the fader caps"),
        weight_kg=pub(0.81, "G74", "1.79 lb"),
    ),
    measured=dict(
        end_wall_top_above_desk_mm=CHEEK,
        fader_cap_top_above_desk_mm=H + CAP_H,
        pad_top_above_desk_mm=H + PAD_H,
        black_top_width_mm=T(233.8, "between the red end walls"),
    ),
    feet=dict(
        count=4,
        dia_mm=13.4,
        centres_mm=[[x, y] for _, x, y in FEET],
        note="two photos from below give y 24.3 and 184.5, the end pictures 26.8 and 184.5: the mean, +-1.3 mm",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1a1a1b",
        top_color="#1d1d1e",
        legend_color="#eceeee",
        top_roughness=0.6,
        top_metalness=0.0,
        lower_case_color="#d8202a",
        edge_round_mm=2.5,
    ),
)
RED, BLACK, FACE, WHITE = "#d8202a", "#1a1a1b", "#1d1d1e", "#eceeee"
P.materials = [
    dict(
        part="black upper case",
        material="ABS (est)",
        finish="matt black, fine leather-like grain; front, rear and top share it",
        color=FACE,
        src="TEST",
    ),
    dict(
        part="red tray with both end walls",
        material="ABS (est)",
        finish="satin red, coloured through, fine grain; the floor of the end recess is brushed lengthwise",
        color=RED,
        src="TEST_U",
    ),
    dict(
        part="pads and keys",
        material="translucent silicone rubber (est)",
        finish="matt milky grey-white, soft edges",
        color="#cdd5d8",
        src="TEST_U",
    ),
    dict(part="fader caps", material="plastic (est)", finish="glossy black with a white line", color="#0d0d0e", src="TEST_S"),
]
P.specs = dict(
    power="over USB, 5 V 0.5 A on the label",
    pads="64 in 8 rows of 8, each with its own light in any colour",
    keys="17 square keys: 8 under the pads (red light on the pictures), 8 at the right (light not seen on any picture), Shift",
    faders="9 faders, 30 mm travel",
    weight_kg=0.81,
    in_the_box="APC mini mk2, USB cable, software cards, user guide, safety booklet",
)
P.io = [dict(panel="rear", what="USB type B", count=1), dict(panel="rear", what="security lock slot", count=1)]
P.check(
    "depth of the drawn outline, with the scale set by the width of 240 mm",
    T(209.92, "red end wall, front to rear"),
    210,
    "G74",
    0.5,
)
P.check("height, desk to the top of the fader caps", H + CAP_H, 32, "G74", 2.0)
P.check(
    "width against depth on the pads of the straight picture: 7 columns against 7 rows",
    T(176.75 / 99.764, "drawing", 0.01),
    O(1.7724, "measured on the picture, 64 pads", 0.01),
    "TOP",
    0.6,
)


# ---- 3. pieces -----------------------------------------------------------------------------------------------------------
def bodies(id, solids, assumed=(), c="photo", src="HERO_L+HERO_R", tol=0.25, **k):
    f = P.parts[id]["profile"] = P.parts[id]["profile"] or dict(kind="solids", c=c, src=src, tol=tol)
    f.update(solids=solids, **k)
    if assumed:
        f["assumed"] = list(assumed)


flip = lambda L: [[-a, b] for a, b in L[::-1]]
cx, cy = lambda x: round(float(x) - 120, 3), lambda y: round(float(y) - 105, 3)


def arc(x, y, r, a0, a1, n=6):
    return [[x + r * cos(a0 + (a1 - a0) * i / n), y + r * sin(a0 + (a1 - a0) * i / n)] for i in range(n + 1)]


# the red tray: floor and both end walls are one moulding
CW = T(3.1, "thickness seen from above, 3.04 to 3.10")
EY0, EY1, ER = 0.25, 209.75, 3.4  # ends at the top; 0 and 210 at the bottom (draft)
CHK = r2(
    [
        [a - 105, b]
        for a, b in arc(ER + 0.05, ft + ER, ER, 270, 180)
        + arc(ER + EY0, ck - ER, ER, 180, 90)
        + arc(EY1 - ER, ck - ER, ER, 90, 0)
        + arc(209.95 - ER, ft + ER, ER, 360, 270)
    ]
)
RO, RI = (4.1, 205.9, ft + 4.3, ck - 4.3), (6.7, 203.3, ft + 6.2, ck - 6.2)  # recess: outer and inner edge: y0, y1, z0, z1
rc = float(RECESS)
P.part(
    "lower_case",
    "Red tray: underside and both end walls in one piece",
    "chassis",
    dict(w=W, d=D, h=CHEEK - FOOT),
    dims=dict(
        end_wall_w=CW,
        end_wall_corner_r=T(
            3.4,
            "round corners of the end walls seen from the side; the drawing shows where they start, the end pictures show the same",
        ),
        end_wall_draft=Q(0.25, "LEFT+RIGHT", "the end walls are 0.25 mm shorter at the top than at the bottom at each end", 0.1),
        recess_edge_l=Q(201.8, "LEFT", "long recess, outer edge", 0.4),
        recess_edge_h=Q(12.7, "LEFT", "long recess, outer edge", 0.3),
        recess_floor_l=Q(196.6, "LEFT", "floor of the recess", 0.4),
        recess_floor_h=Q(8.9, "LEFT", "floor of the recess", 0.3),
        recess_depth=RECESS,
        wall_above_top_face=CHEEK - H,
        screw_well_dia=U(5.0, "round wells of the 12 screws"),
        screw_well_depth=est(5.0, "the screw heads are seen in the shade, 4 to 6 mm deep", 2.0),
        foot_seat_dia=U(14.0, "round seat round a foot"),
        foot_seat_depth=est(0.6, "thin shadow round the flange", 0.4),
        floor_thickness=est(2.0, "usual wall of a moulded case", 0.7),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=RED,
    finish="satin, fine grain, coloured through",
    detail=[
        "Seen from below there is no joint between the floor and the end walls: one moulding.",
        "Each end wall stands a little higher than the black top and carries a long shallow recess with sloping sides; its floor is brushed lengthwise.",
        "In the middle of each recess the maker name stands out in relief, same red (leave blank).",
        "The floor carries four rubber feet, 12 screw wells and two labels. It has no vents.",
        "From the front only a thin red line shows under the black wall.",
    ],
    refs=[
        ("UNDER_A", "whole underside"),
        ("UNDER_B", "whole underside"),
        ("LEFT", "left end"),
        ("RIGHT", "right end"),
        ("USED_L", "left end, natural light"),
        ("TEST_U", "corner of the end wall"),
        ("G5", "plan of both end walls"),
    ],
    build=[
        "End walls: rounded outline of the side view, 3.1 mm thick.",
        "Cut the long recess with sloping sides into the outer face of both.",
        "Floor between them, 2 mm thick, open to the black walls at the front and rear.",
        "12 screw wells, four foot seats.",
    ],
    unknown=["wall thickness", "ribs and posts inside", "depth of the screw wells"],
)
RZ, RH = (RO[2] + RO[3]) / 2, RO[3] - RO[2]


def recess(side):  # a flat pyramid: wide at the outer face, narrow at the floor
    x = side * 120
    return dict(
        inset=r2([[2.25, -0.01], [0, rc], [0, rc + 1]]),
        w=RO[1] - RO[0],
        d=RH,
        r=0.4,
        at=[round(x - side * rc, 2), 0, round(RZ, 2)],
        axis=[side, 0, 0],
        cut=True,
    )


SEAT = lambda x, y: dict(cyl=[14.0, 1.6], at=[cx(x), cy(y), round(ft - 1, 2)], cut=True)
SW = lambda x, y: dict(cyl=[5.0, 6.0], at=[cx(x), cy(y), round(ft - 1, 2)], cut=True)
bodies(
    "lower_case",
    [dict(box=[234.2, 205.6, 2.0], at=[0, 0, ft])]
    + [dict(pts=CHK, d=3.1, round=0.35, turn=90, at=[s * 118.45, 0, 0]) for s in (-1, 1)]
    + [recess(-1), recess(1)]
    + [SEAT(x, y) for _, x, y in FEET]
    + [SW(x, y) for x, y in SCREWS],
    ["floor thickness 2.0", "depth of the wells and seats"],
    what="heights from the desk, x and y from the middle of the unit: floor, both end walls, then the recesses, foot seats and screw wells cut away",
)

# the black upper case
WR = 2.5
WRZ = 1.7  # the edge is an ellipse: 2.5 long in plan, 1.7 high


def edge(y, z, a0, a1, n=6):
    return [[y + WR * cos(a0 + (a1 - a0) * i / n), z + WRZ * sin(a0 + (a1 - a0) * i / n)] for i in range(n + 1)]


P.part(
    "upper_walls",
    "Black upper case: front and rear wall with their round edges",
    "chassis",
    dict(
        w=T(233.8, "between the red end walls"),
        d=T(208.9, "outer lines, 0.5 mm inside the end walls at the front and rear"),
        h=H - FOOT - 0.5,
    ),
    dims=dict(
        edge_top_plan=T(2.5, "from the wall to where the flat top starts; 2.5 to 2.9 on the drawing", 0.4),
        edge_top_height=Q(
            1.7,
            "TEST+FRONT",
            "height of the round upper edge; the shaded band on the photo ends 1.3 to 2.0 mm under the top",
            0.4,
        ),
        edge_r_bottom=Q(2.5, "FRONT+TEST_U", "the walls turn in with a round edge at the bottom too", 0.7),
        gap_below=Q(0.5, "FRONT", "the red floor shows this much below the black wall", 0.15),
        wall_thickness=est(2.0, "usual wall of a moulded case", 0.7),
        usb_opening_w=Q(12.5, "REAR", "thin dark line round the metal frame", 0.3),
        usb_opening_h=Q(11.1, "REAR", "thin dark line round the metal frame", 0.3),
        lock_slot_w=Q(7.0, "REAR", "opening"),
        lock_slot_h=Q(3.0, "REAR", "opening"),
        lock_slot_r=Q(0.9, "REAR", "corners"),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour=BLACK,
    finish="matt black, fine grain",
    detail=[
        "In the real unit one moulding with top_cover: no line may show where both meet.",
        "Front: maker name at the left, model name at the right, both white (leave blank). Rear: maker name at the right as seen from above, lock slot, USB socket.",
        "No screw, vent or seam on the top, front and rear.",
    ],
    refs=[
        ("FRONT", "front wall"),
        ("REAR", "rear wall"),
        ("TEST", "front wall, natural finish"),
        ("TEST_U", "rear wall and round edge close up"),
        ("G5", "plan"),
    ],
    build=[
        "Box 233.8 x 208.9 mm between the red end walls.",
        "Round the upper and lower edge of the front and rear wall.",
        "Hollow, open below.",
        "Cut the USB opening and the lock slot in the rear wall.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
zb = ft + 0.5
SIDE = r2(
    [
        [a - 105, b]
        for a, b in [[0.5 + 2.5, zb]]
        + arc(0.5 + 2.5, zb + 2.5, 2.5, 270, 180)[1:]
        + edge(0.55 + WR, h - WRZ, 180, 90)
        + edge(209.45 - WR, h - WRZ, 90, 0)
        + arc(209.5 - 2.5, zb + 2.5, 2.5, 360, 270)
    ]
)
USBX, USBZ, LKX, LKZ = 20.2, 11.93, 55.0, 10.7
bodies(
    "upper_walls",
    [
        dict(side=SIDE, w=233.8),
        dict(box=[240, 203, 40], at=[0, 0, round(ft - 1, 2)], cut=True),
        dict(box=[12.5, 11.1, 8], r=0.2, at=[cx(USBX), -99, round(ft + USBZ, 2)], axis=[0, -1, 0], cut=True),
        dict(box=[7.0, 3.0, 8], r=0.9, at=[cx(LKX), -99, round(ft + LKZ, 2)], axis=[0, -1, 0], cut=True),
    ],
    ["wall thickness: hollowed to 3 mm from the outside so that the round edges stay whole"],
    what="heights from the desk, x and y from the middle of the unit: the side outline pulled across the width, hollowed; then the USB opening and the lock slot",
)
P.part(
    "top_cover",
    "Top face of the black upper case (flat part, one moulding with upper_walls)",
    "plate",
    dict(
        w=T(233.8, "between the red end walls"),
        d=T(203.1, "flat part between the round edges"),
        h=est(2.0, "usual wall of a moulded case", 0.7),
    ),
    dims=dict(
        groove_w=T(0.7, "three engraved lines across the faders"),
        groove_depth=est(0.4, "they show a thin shadow and a thin bright edge", 0.25),
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour=FACE,
    finish="matt black, fine leather-like grain; white print",
    detail=[
        "One opening for each of the 64 pads, 17 keys and 9 fader troughs.",
        "Three engraved lines run across all faders at y 163.9, 172.0 and 193.9, 0.7 mm wide, from x 6.3 to 233.7, broken by the troughs. They mark the top, the 0 dB place and the bottom of the fader travel.",
    ],
    refs=[
        ("G5", "outline, openings, grooves, print"),
        ("TOP", "straight on"),
        ("TEST_S", "natural finish, grooves and troughs"),
        ("TEST_U", "grain close up"),
    ],
    build=[
        "Flat plate, flush in upper_walls and joined with them.",
        "Cut one opening per control from assembly.json.",
        "Cut the three lines (recess entries of the printed layer).",
        "Print the white lettering.",
    ],
    unknown=["thickness", "depth of the lines"],
)

P.part(
    "fader_well",
    "Fader trough: sunk floor with sloping ends (part of the top moulding)",
    "fader_slot",
    dict(
        w=T(18.82, "upper edge"),
        d=T(51.53, "upper edge"),
        h=WELL + est(1.5, "floor thickness", 0.7),
        corner_r=T(1.1, "upper edge"),
    ),
    dims=dict(
        opening_w=T(18.82, "upper edge"),
        opening_d=T(51.53, "upper edge"),
        floor_w=T(17.33, "floor"),
        floor_d=T(45.06, "floor"),
        depth=WELL,
        rear_slope=T(2.9, "plan length of the rear end wall"),
        front_slope=T(3.2, "plan length of the front end wall"),
        slit_w=T(2.74, "slit for the fader lever"),
        slit_d=T(39.0, "slit for the fader lever"),
    ),
    look=dict(type="fader_slot"),
    material="part of the upper case",
    colour="#1b1b1c",
    finish="floor smoother than the top face, matt black",
    detail=[
        "The side walls are almost upright, the front and rear wall lean.",
        "The slit runs along the middle of the floor; under it all is dark.",
        "Listed by itself only so that it can be modelled once: there is no joint to the top face.",
    ],
    refs=[
        ("G5", "plan with floor and slit"),
        ("TOP", "straight on"),
        ("TEST", "at an angle, nine troughs"),
        ("TEST_S", "close up"),
    ],
    build=[
        "Cut the opening 18.8 x 51.5 mm in the cover.",
        "Floor 2.9 mm lower, 17.3 x 45.1 mm, joined by leaning walls.",
        "Slit 2.7 x 39 mm.",
    ],
    unknown=["what lies under the slit"],
)
fz, tz = 1.5, round(1.5 + wl, 2)
bodies(
    "fader_well",
    [
        dict(box=[20.4, 53.1, tz - 0.02], r=1.5),
        dict(
            box=[18.82, 51.53, 30],
            r=1.1,
            at=[0, 0, fz],
            cut=True,
            within=[
                dict(
                    pts=r2(
                        [
                            [-8.67, fz],
                            [-9.09, tz],
                            [-9.41, tz + 0.2],
                            [-9.41, tz + 3],
                            [9.41, tz + 3],
                            [9.41, tz + 0.2],
                            [9.09, tz],
                            [8.67, fz],
                        ]
                    ),
                    d=60,
                ),
                dict(side=r2([[-22.67, fz], [-25.6, tz], [-25.77, tz + 3], [25.77, tz + 3], [25.6, tz], [22.39, fz]]), w=40),
            ],
        ),
        dict(box=[2.74, 39.0, 6], at=[0, round(179.015 - 178.925, 2), -2], cut=True),
        dict(box=[2.6, 38.8, 0.3], at=[0, 0.09, 0], colour="#050505"),
    ],
    ["floor thickness 1.5", "a black strip closes the slit from below"],
    c="drw",
    src="G5+HERO_L",
    tol=0.3,
    what="heights from the underside of the trough; its upper edge lies flush with the top face",
)

GLOW = "the whole pad glows, brightest in a round spot in the middle"


def pad(id, name, cut, refs, detail, same=None):
    w, d, r = 22.1, 11.1, 0.8
    P.part(
        id,
        name,
        "pad",
        dict(
            w=O(w, "eleven unlit pads: 22.15 to 22.2 in the middle columns, more at the sides where a side wall shows"),
            d=O(d, "eleven unlit pads: 11.10 to 11.32"),
            h=PAD_H,
            corner_r=O(r, "plan corner; the close photo of the rear edge shows about 1", 0.3),
        ),
        dims=dict(
            opening_w=T(22.93, "opening in the top"),
            opening_d=T(11.93, "opening in the top"),
            opening_corner_r=T(1.08, "opening in the top"),
            top_w=T(21.32, "inner line: flat top"),
            top_d=T(10.27, "inner line: flat top"),
            pitch_x=T(25.25, "centre to centre"),
            pitch_y=T(14.25, "centre to centre"),
            edge_r=est(0.45, "soft round upper edge, judged between the outer and inner line", 0.2),
            **(
                dict(
                    cut_x=O(3.35, "length of the cut corner along the width", 0.3),
                    cut_y=O(2.35, "length of the cut corner along the depth", 0.3),
                )
                if cut
                else {}
            ),
        ),
        look=dict(type="performance_pad", style="pad_rgb", photo_color="#cdd5d8", hole=dict(w=22.93, d=11.93)),
        material="translucent silicone rubber (est)",
        colour="#cdd5d8 off, any colour lit",
        finish="matt, milky grey-white; soft edges look a little lighter",
        light=dict(colour="RGB", where=GLOW, source="TOP"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft pad, not measured", 0.4)),
        detail=[
            "Upright walls, a flat top and a soft round edge.",
            "Off, it is milky grey-white. Lit, the middle is nearly white and the rim shows the full colour.",
        ]
        + detail,
        refs=refs,
        build=[
            "Rounded box 22.1 x 11.1 mm, upright walls.",
            "Round the upper edge by about 0.45 mm.",
            "Translucent white with a light under its middle.",
        ],
        unknown=["whether all pads are one mat (likely)", "shape below the cover"],
        **({"same_as": same} if same else {}),
    )
    top = float(PAD_H)
    s = [dict(inset=r2([[0, -2], [0, top - 0.45], [0.06, top - 0.28], [0.18, top - 0.12], [0.4, top]]), w=w, d=d, r=r)]
    if cut:
        sx, sy = cut
        a, b = w / 2, d / 2
        L = [
            [sx * (a - 3.35), sy * b],
            [sx * a, sy * (b - 2.35)],
            [sx * (a + 2), sy * (b - 2.35)],
            [sx * (a + 2), sy * (b + 2)],
            [sx * (a - 3.35), sy * (b + 2)],
        ]
        s.append(dict(xy=r2(L if sx * sy > 0 else L[::-1]), h=top + 4, at=[0, 0, -3], cut=True))
        F = [
            [sx * 7.82, sy * 5.98],
            [sx * 11.48, sy * 3.41],
            [sx * 11.48, sy * 5.98],
        ]  # the cover fills this corner of the opening
        s.append(dict(xy=r2(F if sx * sy > 0 else F[::-1]), h=2.0, at=[0, 0, -2.0], colour=FACE))
    bodies(id, s, ["reaches 2.0 below the top face"], c="photo", src="TOP+LEFT", tol=0.25)


PR = [
    ("G5", "plan with three outlines"),
    ("TOP", "lit and off, straight on"),
    ("TEST_U", "off, very close"),
    ("TEST_S", "off, at an angle"),
    ("LEFT", "height"),
    ("TEST_D", "lit, close up"),
]
pad("pad", "Clip pad", None, PR, ["60 of the 64 pads have this plain shape."])
CR = [
    ("TOP", "the four pads round the middle of the field"),
    ("TEST_S", "off, at an angle"),
    ("TEST_U", "off, close up"),
    ("USED_T", "the four cut corners from above"),
]
for id, word, c in (
    ("pad_cut_fr", "front right", (1, 1)),
    ("pad_cut_fl", "front left", (-1, 1)),
    ("pad_cut_rr", "rear right", (1, -1)),
    ("pad_cut_rl", "rear left", (-1, -1)),
):
    pad(
        id,
        f"Clip pad with its {word} corner cut off",
        c,
        CR,
        [
            "The four pads round the middle of the field each have the corner that points to the middle cut off. The cover fills the corner, so a small black diamond of the cover shows between them. The number 6 hides this place in the guide's drawing.",
            "Its opening in the cover is cut in the same way, 0.4 mm away. In the profile the small black triangle is that corner of the cover, level with the top face: in the real unit it is one with the cover, not with the pad.",
        ],
        "pad",
    )

P.part(
    "key",
    "Square key",
    "button",
    dict(
        w=O(7.5, "top of an unlit key, 57.2 px at 7.43 px per mm, less 0.2 mm for the side walls that show"),
        d=O(7.5, "in the same way; 7.47"),
        h=KEY_H,
        corner_r=O(0.8, "plan corner", 0.3),
    ),
    dims=dict(
        opening_w=T(7.98, "opening in the top"),
        opening_d=T(8.01, "opening in the top"),
        opening_corner_r=T(1.0, "opening in the top"),
        top_w=T(6.43, "inner line: flat top"),
        edge_r=est(0.45, "soft round upper edge, as on the pads", 0.2),
    ),
    look=dict(type="button", style="rect", cap_color="#c3ccd2", hole=dict(w=7.98, d=8.01)),
    material="translucent silicone rubber (est)",
    colour="#c3ccd2 off",
    finish="matt, milky grey-white",
    light=dict(
        where="the whole key glows",
        states=dict(
            track_keys="red (looks pink on the maker pictures)", scene_keys="not seen lit on any picture", shift="no light seen"
        ),
        source="TOP",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "soft key, not measured", 0.4)),
    detail=["Upright walls, flat top, soft round edge: the same style as the pads.", "All 17 keys have this shape and size."],
    refs=[
        ("G5", "plan with three outlines"),
        ("TOP", "lit and off, straight on"),
        ("TEST_S", "off, close up"),
        ("TEST", "lit red and off"),
        ("LEFT", "height"),
    ],
    build=["Rounded box 7.5 x 7.5 mm.", "Round the upper edge by about 0.45 mm.", "Opening 0.25 mm larger on every side."],
    unknown=["shape below the cover", "colour of the scene keys when lit was not seen on the pictures"],
)
kt = float(KEY_H)
bodies(
    "key",
    [dict(inset=r2([[0, -2], [0, kt - 0.45], [0.06, kt - 0.28], [0.18, kt - 0.12], [0.4, kt]]), w=7.5, d=7.5, r=0.8)],
    ["reaches 2.0 below the top face"],
    c="photo",
    src="TOP+LEFT",
    tol=0.25,
)

# fader cap: a wedge with a saddle top
DISH = Q(0.75, "FRONT", "the middle of the top lies this much lower than its ends")
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T(15.96, "over the white line; the body is 15.6 wide at the bottom"),
            d=T(9.4, "skirt in the middle; 9.9 at its corners"),
            h=CAP_H,
            color="#0d0d0e",
            line=True,
            line_color="#f2f2f0",
        )
    ),
    dims=dict(
        top_w=T(15.24, "upper edge"),
        top_d=T(6.1, "upper edge in the middle; 6.5 at its corners"),
        line_w=T(1.1, "white line"),
        dish=DISH,
        reach_below_top_face=CAP_LOW,
        face_hollow=T(0.5, "the front and rear face are hollow in plan by this much at the skirt, 0.25 at the top", 0.15),
        wall_lean_deg=Q(
            10, "LEFT", "front and rear face lean in; 11 read on the straight end picture, 10 fits the widths of the drawing", 1.5
        ),
    ),
    look=dict(type="channel_fader"),
    material="plastic (est)",
    colour="#0d0d0e body, #f2f2f0 line",
    finish="glossy black, the skirt more satin",
    motion=dict(
        kind="slide",
        axis="y",
        travel_mm=T(30.0, "between the first and the last engraved line; the slit leaves 39 mm less the lever", 0.5),
    ),
    mount="push fit on the lever of the slide pot (est)",
    detail=[
        "A wedge: narrow on top, wider at the skirt. The top is a saddle, low in the middle and higher at both ends.",
        "The front and rear face are slightly hollow in plan.",
        "A white line 1.1 mm wide runs along the top and turns down over both ends, and stops about 1 mm under the level of the top face, above the skirt.",
        "The skirt reaches down into the trough and nearly fills its width.",
    ],
    refs=[
        ("G5", "plan of nine caps"),
        ("TOP", "nine caps straight on"),
        ("TEST_S", "two caps close up"),
        ("TEST", "nine caps at an angle"),
        ("FRONT", "outline from the front"),
        ("LEFT", "outline from the end"),
    ],
    build=[
        "Body shared by the front and the side outline of the profile.",
        "Hollow the front and rear face by 0.4 mm in the middle.",
        "Add the white line, 0.1 mm proud.",
    ],
    unknown=["underside", "shape of the lever"],
)
top = [[7.62 * u, ch - float(DISH) * (1 - u * u)] for u in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)]
WIDE = r2([[-7.8, -cl], [-7.62, ch - 0.25]] + [[-7.5, ch]] + top[1:-1] + [[7.5, ch], [7.62, ch - 0.25], [7.8, -cl]])
NAR = r2(
    [
        [-4.95, -cl],
        [-3.2, ch - 0.35],
        [-3.0, ch - 0.05],
        [-2.85, ch + 0.1],
        [2.85, ch + 0.1],
        [3.0, ch - 0.05],
        [3.2, ch - 0.35],
        [4.95, -cl],
    ]
)
LEAN = math.atan((4.95 - 3.2) / (ch - 0.35 + cl))


def hollow(s):  # the slightly hollow front and rear face: a thin lens taken away along the leaning face
    L = [[7.8 * u, -s * 0.42 * (1 - u * u)] for u in [k / 8 for k in range(-8, 9)]] + [[7.8, s * 4], [-7.8, s * 4]]
    return dict(
        xy=r2(L if s > 0 else L[::-1]),
        h=16,
        at=[0, round(s * (4.95 + 2 * math.tan(LEAN)), 3), round(-cl - 2, 2)],
        axis=[0, round(-s * math.sin(LEAN), 4), round(math.cos(LEAN), 4)],
        cut=True,
    )


LINE = r2(
    [[-7.98, ch - 8.5], [-7.74, ch - 0.1], [-7.55, ch + 0.1]]
    + [[a, b + 0.1] for a, b in top[1:-1]]
    + [[7.55, ch + 0.1], [7.74, ch - 0.1], [7.98, ch - 8.5]]
)
bodies(
    "fader_cap",
    [
        dict(pts=WIDE, d=12, within=dict(side=NAR, w=20), round=0.25),
        hollow(1),
        hollow(-1),
        dict(pts=LINE, d=1.1, colour="#f2f2f0"),
        dict(box=[1.3, 6.0, 3.0], at=[0, 0, round(-cl - 2.5, 2)], colour="#0a0a0b"),
    ],
    ["the lever below the cap: 1.3 x 6.0 mm, seen only in the drawing (1.37 mm wide)"],
    c="drw",
    src="G5+FRONT+LEFT",
    tol=0.25,
    wide=WIDE,
    narrow=NAR,
    what="heights over the top face; the body that the front and the side outline share",
)

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=U(13.4, "flange at the case", 0.6), h=FOOT),
    dims=dict(cone_top_dia=Q(11.2, "LEFT", "where it leaves the case", 0.4), sole_dia=Q(9.0, "LEFT", "near the desk", 0.4)),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#131314",
    finish="satin black",
    detail=["A cone with a thin round flange that sits in a round seat of the underside.", "No screw is visible in it."],
    refs=[
        ("UNDER_A", "all four feet"),
        ("UNDER_B", "all four feet"),
        ("LEFT", "side outline"),
        ("FRONT", "side outline"),
        ("TEST_U", "the same foot on the sister unit, close up"),
    ],
    build=["Revolve the profile.", "Place it in the seats of the red tray."],
    unknown=["how it is fixed"],
)
bodies(
    "foot",
    [
        dict(
            rz=r2(
                [
                    [0, 0],
                    [4.1, 0],
                    [4.5, 0.35],
                    [5.6, ft - 0.15],
                    [6.4, ft - 0.1],
                    [6.7, ft + 0.15],
                    [6.7, ft + 0.6],
                    [0, ft + 0.6],
                ]
            )
        )
    ],
    ["the root reaches 0.6 into its seat"],
    src="LEFT+UNDER_A",
    tol=0.4,
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=U(4.4, "dark head in its well", 0.6), h=est(1.6, "pan head, not measured", 0.6)),
    dims=dict(well_dia=U(5.0, "round wells in the underside")),
    look=dict(type="screw"),
    material="black steel (est)",
    colour="#1b1b1d",
    finish="black, a little glossy",
    detail=["12 of them hold the red tray to the black upper case. The heads show a cross recess."],
    refs=[("UNDER_A", "all 12 screws"), ("UNDER_B", "all 12 screws")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["length", "thread", "kind of cross recess"],
)
bodies(
    "case_screw",
    [
        dict(rz=[[0, 0], [2.2, 0], [2.2, 0.9], [1.6, 1.4], [0, 1.6]]),
        dict(box=[0.8, 2.6, 2], r=0.3, at=[0, 0, 0.7], cut=True),
        dict(box=[2.6, 0.8, 2], r=0.3, at=[0, 0, 0.7], cut=True),
    ],
    ["every height"],
    c="est",
    src=None,
)


def label(id, name, w, d, r, colour, finish, detail):
    P.part(
        id,
        name,
        "label",
        dict(w=U(w, "label laid flat on both photos"), d=U(d, "label laid flat on both photos"), h=est(0.1, "thin foil", 0.05)),
        dims=dict(corner_r=U(r, "corners", 0.4)),
        look=dict(type="label"),
        material="printed foil (est)",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=[("UNDER_A", "flat, natural light"), ("UNDER_B", "flat, natural light")],
        build=["Flat label. Print only neutral text blocks: no maker mark, no approval marks, no serial number."],
    )


label(
    "label_rating",
    "Rating label",
    74.2,
    50.2,
    0.3,
    "#e02a2c",
    "glossy red foil, white print",
    [
        "Red foil, 74 x 50 mm, a little brighter and glossier than the case. White: name block, a line across, small print, a row of approval marks (leave marks blank)."
    ],
)
label(
    "label_barcode",
    "Bar code label",
    69.8,
    15.1,
    0.8,
    "#eeeeec",
    "white, black print",
    ["White label, 70 x 15 mm, bar code with one line of figures. Use a made-up bar pattern."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=Q(12.1, "REAR", "metal frame"), hgt=Q(10.7, "REAR", "metal frame")),
    dims=dict(
        opening_in_case_w=Q(12.5, "REAR", "dark line round the frame", 0.3),
        mouth_w=Q(9.5, "REAR", "opening for the plug", 0.3),
        mouth_h=Q(8.9, "REAR", "opening for the plug", 0.3),
        tongue_w=Q(5.5, "REAR", "black tongue", 0.3),
        tongue_h=Q(3.3, "REAR", "black tongue", 0.3),
        recess=est(0.3, "its frame looks nearly flush with the wall", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    material="metal shell, black plastic inside",
    colour="#c9c6bf shell, #0f0f10 inside",
    finish="bright metal frame, black mouth",
    detail=["The plug opening has its two upper corners cut at 45 degrees; the tongue stands in its middle."],
    refs=[("REAR", "straight on"), ("TEST_U", "close up"), ("USED_B", "at an angle"), ("G6", "what it does")],
    build=["Standard type B socket, its frame almost flush with the rear wall."],
    unknown=["depth inside"],
)
bodies(
    "usb_b",
    [
        dict(box=[12.1, 10.7, 9.0], at=[0, 0, -9.3], colour="#c9c6bf", metal=True),
        dict(
            xy=[[-4.73, 4.45], [-4.73, -2.55], [-2.75, -4.45], [2.75, -4.45], [4.73, -2.55], [4.73, 4.45]],
            h=9,
            at=[0, 0, -8.0],
            cut=True,
        ),
        dict(box=[9.4, 8.4, 0.4], at=[0, 0, -8.2], colour="#0f0f10"),
        dict(box=[5.5, 3.3, 7.0], at=[0, 0, -8.0], colour="#17171a"),
    ],
    ["depth 9.0"],
    src="REAR",
    tol=0.3,
)
P.part(
    "lock_slot",
    "Security lock slot",
    "other",
    dict(w=Q(7.0, "REAR", "opening"), hgt=Q(3.0, "REAR", "opening")),
    dims=dict(corner_r=Q(0.9, "REAR", "corners")),
    look=dict(type="other", style="kensington_slot"),
    material="opening in the rear wall",
    colour="#050505",
    finish="dark hole",
    detail=["A plain slot with round corners; the red tray shimmers through it at an angle."],
    refs=[("REAR", "straight on"), ("TEST_U", "close up"), ("G6", "the guide names it")],
    build=["Cut from the rear wall; dark inside."],
    unknown=["metal plate behind it"],
)
bodies(
    "lock_slot",
    [dict(box=[7.0, 3.0, 0.2], r=0.9, at=[0, 0, -3.0], colour="#050505")],
    ["a dark plate 3 mm behind the wall"],
    src="REAR",
)
P.part(
    "usb_cable",
    "USB cable, type A to type B",
    "cable",
    dict(l=est(1000, "shown rolled up on the photo, length not printed", 300), dia=est(4.0, "usual cable", 1.0)),
    look=dict(type="cable"),
    material="black PVC (est)",
    colour="#141415",
    finish="satin",
    detail=["Loose in the box."],
    refs=[("BOX", "rolled up"), ("TEST", "plugged in at the rear")],
    build=["Not needed for the normal view."],
    unknown=["length"],
)
bodies("usb_cable", [dict(path=[[-60, 0, 2], [60, 0, 2]], dia=4.0)], ["only a short piece"], c="est", src=None)

# ---- 4. places -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "case.tray", 120, 105, 0)
P.place("upper_walls", "case.upper", 120, 105, 0, parent="case.tray")
P.place("top_cover", "case.top", 120, 105, H - 2.0, parent="case.upper")
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot.{n}",
        Q(x, "UNDER_A+UNDER_B+FRONT+REAR", "mean of four pictures", 1.0),
        Q(y, "UNDER_A+UNDER_B+LEFT+RIGHT", "mean of four pictures", 1.3),
        0,
        parent="case.tray",
    )
for i, (x, y) in enumerate(SCREWS, 1):
    P.place(
        "case_screw",
        f"bottom.screw_{i:02d}",
        U(x),
        U(y),
        FOOT + est(4.6, "deep in its well", 2.0),
        face="bottom",
        parent="case.tray",
    )
P.place("label_rating", "bottom.label_rating", U(119.9), U(108.7), FOOT, face="bottom", parent="case.tray")
P.place("label_barcode", "bottom.label_barcode", U(119.8), U(156.5), FOOT, face="bottom", parent="case.tray")
P.place("usb_cable", "loose.usb_cable", 120, -60, 0, shown=False)
CX = [round(18.965 + 25.25 * i, 2) for i in range(9)]
RY = [round(28.935 + 14.252 * i, 2) for i in range(8)]
CUT = {(3, 3): "pad_cut_fr", (3, 4): "pad_cut_fl", (4, 3): "pad_cut_rr", (4, 4): "pad_cut_rl"}
for r, y in enumerate(RY):
    for c in range(8):
        P.put(
            CUT.get((r, c), "pad"),
            f"pad.{r + 1}_{c + 1}",
            (T(CX[c], "middle of the opening"), T(y, "middle of the opening")),
            "pads",
            f"Clip pad, row {r + 1}, track {c + 1}",
            manual_ref="6",
        )
SC = [
    ("clip_stop", ["CLIP", "STOP"], "Clip stop"),
    ("solo", "SOLO", "Solo"),
    ("mute", "MUTE", "Mute"),
    ("rec_arm", ["REC", "ARM"], "Record arm"),
    ("select", "SELECT", "Select"),
    ("drum", "DRUM", "Drum mode"),
    ("note", "NOTE", "Note mode"),
    ("stop_all", ["STOP", "ALL", "CLIPS"], "Stop all clips"),
]
for (k, lab, name), y in zip(SC, RY):
    P.put(
        "key",
        f"scene.{k}",
        (T(221.0, "middle of the opening"), T(y, "middle of the opening")),
        "scene",
        f"Scene launch; with Shift: {name}",
        label=" ".join(lab) if isinstance(lab, list) else lab,
        manual_ref="7",
    )
TK = [
    ("volume", "VOLUME", "Volume"),
    ("pan", "PAN", "Pan"),
    ("send", "SEND", "Send"),
    ("device", "DEVICE", "Device"),
    ("up", None, "Up"),
    ("down", None, "Down"),
    ("left", None, "Left"),
    ("right", None, "Right"),
]
for i, (k, lab, name) in enumerate(TK):
    P.put(
        "key",
        f"track.{k}",
        (T(CX[i], "middle of the opening"), T(142.92, "middle of the opening")),
        "track_keys",
        f"Clip stop, track {i + 1}; with Shift: {name}",
        manual_ref="3",
        **(dict(label=lab) if lab else dict(cap_icon=None, sublabel=None)),
    )
P.put(
    "key",
    "shift",
    (T(221.0, "middle of the opening"), T(142.92, "middle of the opening")),
    "track_keys",
    "Shift",
    label="SHIFT",
    manual_ref="8",
)
for i in range(9):
    x = CX[i] if i < 8 else 221.0
    y = round(193.95 - 3.75 * i, 2)
    P.place(
        "fader_well",
        f"fader.well_{i + 1}",
        T(x, "middle of the trough"),
        T(178.925, "middle of the trough"),
        H - WELL - 1.5,
        parent="case.top",
    )
    P.put(
        "fader_cap",
        f"fader.{i + 1}" if i < 8 else "fader.master",
        (T(x, "middle of the slit"), O(y, "white line of the cap as set on the maker pictures", 0.4)),
        "faders",
        f"Fader, track {i + 1}" if i < 8 else "Master fader",
        manual_ref="4" if i < 8 else "5",
        slot=dict(x=T(x, "slit"), y0=T(159.51, "slit"), y1=T(198.52, "slit"), w=T(2.74, "slit")),
        travel=dict(y0=163.95, y1=193.95, counts="the white line"),
    )
P.put(
    "usb_b",
    "rear.usb",
    (Q(USBX, "REAR", "middle of the frame", 0.3), Q(ft + USBZ, "REAR", "middle of the frame", 0.3)),
    "rear",
    "USB to the computer, also the power supply",
    face="rear",
    manual_ref="1",
)
P.put(
    "lock_slot",
    "rear.lock",
    (Q(LKX, "REAR", "middle of the slot", 0.3), Q(ft + LKZ, "REAR", "middle of the slot", 0.3)),
    "rear",
    "Security lock slot",
    face="rear",
    manual_ref="2",
)

# ---- 5. printing ---------------------------------------------------------------------------------------------------------
t = lambda s, *b, **k: P.text(s, list(b), "G5", color=WHITE, **k)
t("SOFT", 218.14, 19.29, 223.86, 21.07)
t("KEYS", 218.2, 21.72, 223.8, 23.5)
for s, b in (
    ("CLIP", (226.24, 26.89, 231.01, 28.55)),
    ("STOP", (226.18, 29.32, 231.96, 30.98)),
    ("SOLO", (226.18, 42.32, 232.14, 44.05)),
    ("MUTE", (226.24, 56.57, 232.32, 58.29)),
    ("REC", (226.24, 69.57, 230.65, 71.29)),
    ("ARM", (226.18, 72.12, 231.19, 73.73)),
    ("SELECT", (226.18, 85.07, 234.52, 86.73)),
    ("DRUM", (226.24, 99.55, 232.79, 101.22)),
    ("NOTE", (226.24, 113.33, 232.08, 115.05)),
    ("STOP", (226.18, 125.32, 231.96, 127.04)),
    ("ALL", (226.96, 127.87, 231.13, 129.53)),
    ("CLIPS", (226.0, 130.25, 232.14, 132.03)),
    ("FADER", (53.3, 137.84, 60.51, 139.51)),
    ("CTRL", (54.02, 140.22, 59.73, 142.0)),
    ("VOLUME", (14.41, 149.12, 23.58, 150.9)),
    ("PAN", (42.1, 149.18, 46.33, 150.79)),
    ("SEND", (66.46, 149.12, 72.36, 150.9)),
    ("DEVICE", (90.88, 149.12, 98.74, 150.9)),
    ("SHIFT", (217.85, 149.12, 224.04, 150.9)),
):
    t(s, *b)
P.print(
    "printed_text",
    [212.43, 69.22, 214.45, 88.81],
    "G5",
    text="SCENE LAUNCH",
    size_mm=2.0,
    rot=-90,
    turn_deg=-90,
    reads="bottom to top, letters turned 90 degrees to the left",
    color=WHITE,
    note="letters 2.0 mm tall across the panel, the word is 19.6 mm long",
)
for y0, y1 in ((25.0, 67.6), (90.3, 132.8)):
    P.print("printed_line", [213.08, y0, 213.44, y1], "G5", points=[[213.26, y0], [213.26, y1]], line_mm=0.36, color=WHITE)
for y0, y1 in ((32.94, 39.12), (47.13, 53.42), (61.38, 67.73), (75.63, 81.8)):
    P.print(
        "printed_line",
        [220.88, y0, 221.24, y1],
        "G5",
        points=[[221.06, y0], [221.06, y1]],
        line_mm=0.36,
        color=WHITE,
        note="joins the first five scene keys",
    )
for x0, x1 in ((22.96, 40.23), (48.3, 65.45), (73.49, 90.76)):
    P.print(
        "printed_line",
        [x0, 142.77, x1, 143.13],
        "G5",
        points=[[x0, 142.95], [x1, 142.95]],
        line_mm=0.36,
        color=WHITE,
        note="joins the first four track keys",
    )
for icon, L in (
    ("triangle up", [[121.67, 150.9], [118.27, 150.9], [120.0, 148.65]]),
    ("triangle down", [[143.52, 148.65], [147.04, 148.65], [145.31, 151.08]]),
    ("triangle left", [[171.39, 148.41], [171.39, 151.5], [169.37, 149.9]]),
    ("triangle right", [[194.5, 151.5], [194.5, 148.41], [196.53, 149.9]]),
):
    P.print(
        "printed_icon",
        [min(p[0] for p in L), min(p[1] for p in L), max(p[0] for p in L), max(p[1] for p in L)],
        "G5",
        icon=icon,
        outline=L,
        color=WHITE,
    )
GX = [6.31] + [v for x in CX[:8] + [221.0] for v in (round(x - 9.41, 2), round(x + 9.41, 2))] + [233.63]
for y, what in ((163.95, "top of the fader travel"), (171.98, "second line"), (193.95, "bottom of the fader travel")):
    for a, b in zip(GX[::2], GX[1::2]):
        P.print(
            "recess",
            [a, y - 0.36, b, y + 0.36],
            "G5",
            corner_r=0.05,
            shape="engraved line 0.7 mm wide, about 0.4 mm deep (est), same colour as the cover",
            note=what,
            color="#0c0c0d",
        )
P.brand([8.6, 8.25, 44.7, 18.4], "G5", "maker logo and lettering, white")
P.brand([161.7, 9.7, 206.3, 16.8], "G5", "model name lettering, white")
z = lambda v: round(ft + v, 2)
P.brand([8.25, z(6.1), 40.6, z(15.5)], "FRONT", "maker logo and lettering on the front wall, white", face="front")
P.brand([191.2, z(6.9), 232.5, z(13.7)], "FRONT", "model name lettering on the front wall, white", face="front")
P.brand([199.8, z(6.2), 232.3, z(15.6)], "REAR", "maker logo and lettering on the rear wall, white", face="rear")
P.brand([92.5, z(7.3), 116.7, z(14.1)], "LEFT", "maker name in relief in the recess of the left end wall, same red", face="left")
P.brand(
    [93.0, z(7.3), 117.6, z(14.1)], "RIGHT", "maker name in relief in the recess of the right end wall, same red", face="right"
)

# ---- 6. proof and words --------------------------------------------------------------------------------------------------
for k, f in (("HERO_L", "cam-hero-l"), ("HERO_R", "cam-hero-r"), ("TEST", "cam-test")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Inside: no inside picture, teardown, service manual or exploded view was found (looked at: WebSearch for a teardown and for repair, the shops, magazines and second-hand listings of fetch.py search and used, the two used units, the magazine review). Boards, posts, ribs, the slide pots and the wall thickness are not known; 2.0 mm walls are an estimate.",
    "No spare part page and no single spare part was found for this unit.",
    "The old list says 237 x 200 x 32 mm. The guide of the maker says 240 x 210 x 32 mm (p.74), and its drawing and every picture have that shape, so 240 x 210 is used.",
    "Height: the raised ends of the fader caps come out at 31.05 mm above the desk on four side pictures solved together (28 rows, none off by more than 1.2 px = 0.14 mm); the guide says 32 (1.3 in). The measured value is used.",
    "Feet: their y differs between the photos from below (24.3 mm) and the end pictures (26.8 mm) at the rear; the mean is used, +-1.3 mm.",
    "Estimated, not measured: travel of pads and keys, depth of the three engraved lines (0.4), depth of the screw wells and form of the screw heads, thickness of labels, floor and cover, depth of the USB socket, everything below the cover, all material names, length and thickness of the loose USB cable.",
    "The maker name in the recess of both end walls stands out in relief; how far was not measured.",
    "Light of the eight scene keys and of Shift: no picture shows one lit and the guide names no colour. The track keys are red on every picture that shows them lit.",
    "The faders stand in a slanting row as on the maker pictures; they are free to move.",
    "Colours were judged by eye on the pictures named with each piece.",
    "The first APC mini is another unit; its pictures were kept out.",
]
P.brief = dict(
    summary="Flat black clip controller with bright red ends and underside: 64 rectangular pads that glow in any colour, 17 small square keys and nine short faders in sunk troughs.",
    start_from="The Akai Fire packet for the drawing style of the maker; no measured unit has the same pieces.",
    new_shapes=[
        "Red end walls with a long shallow recess, in one piece with the red floor.",
        "Pads of milky silicone with a soft edge; the four in the middle have one corner cut off.",
        "Nine fader troughs, 2.9 mm deep, with a sloping rear and front wall and a slit in the floor.",
        "Wedge-shaped fader cap with a saddle top and a white line that runs down both ends.",
    ],
)
P.play = [
    "The 64 pads start clips and show their colour; in note and drum mode they play notes.",
    "Scene keys (right): start a row; with Shift they choose what the track keys do, and the drum and note modes.",
    "Track keys (below the pads): stop the clip of a track or do what was chosen; with Shift the first four choose what the faders do and the last four move the view.",
    "Faders 1 to 8: volume, pan, send or device of eight tracks. Fader 9: master volume.",
    "Shift: second function of the other keys, printed beside them.",
]
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TOP",
        "work/flat.json",
        note="The nine caps are given 1.2 to 1.5 mm off to the side: they are glossy, and the search takes the edge of the slit or of the trough. On the angled pictures the drawn caps lie on the real ones.",
    )
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
