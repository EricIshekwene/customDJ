"""Numark Orbit packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/numark-orbit/ (see fetch.py of the kit).

Directions, seen from above with the words upright: x = 0 at the left end, y = 0 at the rear (shoulder keys K1 to K4 side), the hooks are at the
front, z = 0 on the desk; all in mm. The right end holds charging light, mini USB and power switch.
The case is concentric: every curve of it is a circle round the wheel axis, x 90.5, y 55.32. The outlines come from the two line drawings of the
manual (page 4), scaled to the published width of 181 mm; every height comes from photos with solved cameras.
In the shapes below X and Y count from the wheel axis (X to the right, Y toward the player)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-orbit"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- outlines read from the manual drawings, X and Y from the wheel axis ------------------------------------------------------------
PAD = {  # openings of the four pads of the rear left quarter; the other quarters are mirror images
    "outer_corner": [
        [-50.0, -32.86],
        [-49.82, -33.22],
        [-49.75, -33.61],
        [-49.78, -33.99],
        [-49.91, -34.36],
        [-50.12, -34.68],
        [-50.43, -34.95],
        [-50.76, -35.11],
        [-51.11, -35.19],
        [-68.1, -35.19],
        [-68.46, -35.13],
        [-68.83, -34.97],
        [-69.15, -34.7],
        [-69.39, -34.36],
        [-70.9, -31.11],
        [-72.26, -27.81],
        [-73.47, -24.44],
        [-74.52, -21.0],
        [-74.57, -20.65],
        [-74.55, -20.34],
        [-74.46, -20.04],
        [-74.31, -19.77],
        [-74.09, -19.51],
        [-73.84, -19.32],
        [-73.53, -19.18],
        [-73.22, -19.11],
        [-57.77, -19.1],
        [-57.31, -19.18],
        [-57.03, -19.3],
        [-56.67, -19.58],
        [-56.41, -19.96],
        [-55.5, -22.33],
        [-55.05, -23.43],
        [-54.07, -25.6],
        [-53.01, -27.73],
        [-51.87, -29.82],
        [-50.64, -31.86],
    ],
    "outer_mid": [
        [-57.86, -15.2],
        [-57.83, -15.4],
        [-57.83, -15.8],
        [-57.93, -16.17],
        [-58.13, -16.51],
        [-58.4, -16.78],
        [-58.57, -16.89],
        [-58.94, -17.05],
        [-59.16, -17.09],
        [-74.31, -17.09],
        [-74.76, -17.02],
        [-75.09, -16.87],
        [-75.4, -16.62],
        [-75.61, -16.34],
        [-75.75, -16.0],
        [-76.0, -14.8],
        [-76.39, -12.59],
        [-76.87, -9.26],
        [-77.2, -5.92],
        [-77.38, -2.46],
        [-77.31, -2.05],
        [-77.16, -1.73],
        [-76.91, -1.41],
        [-76.55, -1.17],
        [-76.22, -1.04],
        [-75.88, -1.01],
        [-61.28, -1.01],
        [-60.89, -1.06],
        [-60.54, -1.2],
        [-60.38, -1.3],
        [-60.11, -1.56],
        [-59.91, -1.89],
        [-59.8, -2.25],
        [-59.56, -5.67],
        [-59.16, -8.88],
        [-58.6, -12.06],
    ],
    "inner_corner": [
        [-51.86, -19.11],
        [-36.28, -19.11],
        [-36.02, -19.13],
        [-35.76, -19.2],
        [-35.52, -19.31],
        [-35.31, -19.46],
        [-35.05, -19.75],
        [-33.98, -21.51],
        [-33.46, -22.32],
        [-32.92, -23.11],
        [-31.78, -24.66],
        [-31.18, -25.41],
        [-29.93, -26.87],
        [-29.28, -27.57],
        [-27.8, -29.09],
        [-27.6, -29.42],
        [-27.49, -29.79],
        [-27.48, -30.16],
        [-27.56, -30.53],
        [-27.73, -30.88],
        [-27.85, -31.04],
        [-31.21, -34.77],
        [-31.46, -34.97],
        [-31.74, -35.1],
        [-31.95, -35.16],
        [-32.26, -35.2],
        [-44.49, -35.2],
        [-44.95, -35.12],
        [-45.16, -35.04],
        [-45.45, -34.85],
        [-45.7, -34.6],
        [-46.46, -33.56],
        [-47.92, -31.44],
        [-49.29, -29.25],
        [-49.93, -28.14],
        [-51.15, -25.87],
        [-51.71, -24.71],
        [-52.26, -23.55],
        [-53.26, -21.17],
        [-53.33, -20.98],
        [-53.37, -20.58],
        [-53.31, -20.2],
        [-53.16, -19.84],
        [-52.92, -19.54],
        [-52.6, -19.3],
        [-52.24, -19.15],
    ],
    "inner_mid": [
        [-38.71, -17.1],
        [-53.59, -17.1],
        [-54.07, -17.02],
        [-54.36, -16.88],
        [-54.61, -16.69],
        [-54.91, -16.31],
        [-55.03, -16.01],
        [-55.63, -13.81],
        [-56.13, -11.6],
        [-56.55, -9.36],
        [-56.87, -7.11],
        [-57.0, -5.98],
        [-57.19, -3.72],
        [-57.25, -2.38],
        [-57.22, -2.18],
        [-57.09, -1.81],
        [-56.86, -1.5],
        [-56.57, -1.25],
        [-56.22, -1.08],
        [-55.75, -1.01],
        [-41.65, -1.01],
        [-41.46, -1.02],
        [-41.09, -1.12],
        [-40.92, -1.2],
        [-40.62, -1.42],
        [-40.49, -1.55],
        [-40.29, -1.87],
        [-40.17, -2.23],
        [-39.96, -4.58],
        [-39.82, -5.65],
        [-39.46, -7.78],
        [-38.99, -9.89],
        [-38.4, -11.97],
        [-37.7, -14.02],
        [-37.31, -15.02],
        [-37.21, -15.42],
        [-37.22, -15.81],
        [-37.26, -16.0],
        [-37.41, -16.35],
        [-37.65, -16.66],
        [-37.96, -16.9],
        [-38.15, -16.99],
        [-38.38, -17.06],
    ],
}
KEY = {  # opening and foot of the keys K1 and K2; the other six are mirror images
    "open_K1": [
        [-14.91, -45.89],
        [-15.03, -46.14],
        [-15.2, -46.34],
        [-15.53, -46.53],
        [-15.78, -46.59],
        [-16.18, -46.54],
        [-17.49, -46.06],
        [-18.77, -45.56],
        [-20.67, -44.73],
        [-21.91, -44.13],
        [-23.74, -43.17],
        [-23.96, -43.02],
        [-24.12, -42.81],
        [-24.22, -42.58],
        [-24.26, -42.32],
        [-24.23, -42.06],
        [-24.14, -41.81],
        [-20.53, -35.58],
        [-20.35, -35.4],
        [-20.01, -35.23],
        [-19.63, -35.2],
        [-19.38, -35.26],
        [-17.82, -36.06],
        [-16.36, -36.75],
        [-14.87, -37.37],
        [-13.23, -37.99],
        [-13.02, -38.14],
        [-12.79, -38.44],
        [-12.69, -38.81],
        [-12.73, -39.2],
    ],
    "foot_K1": [
        [-16.11, -46.3],
        [-18.67, -45.32],
        [-21.18, -44.21],
        [-23.61, -42.96],
        [-23.84, -42.76],
        [-23.97, -42.51],
        [-24.0, -42.22],
        [-23.9, -41.92],
        [-20.39, -35.82],
        [-20.19, -35.6],
        [-19.94, -35.47],
        [-19.65, -35.45],
        [-19.37, -35.54],
        [-17.93, -36.28],
        [-16.46, -36.98],
        [-14.96, -37.61],
        [-13.34, -38.22],
        [-13.12, -38.4],
        [-12.97, -38.64],
        [-12.94, -38.83],
        [-12.97, -39.12],
        [-15.14, -45.82],
        [-15.29, -46.08],
        [-15.52, -46.26],
        [-15.8, -46.34],
    ],
    "open_K2": [
        [-1.71, -41.13],
        [-1.71, -48.18],
        [-1.75, -48.45],
        [-1.85, -48.69],
        [-2.0, -48.9],
        [-2.21, -49.05],
        [-2.45, -49.15],
        [-2.75, -49.19],
        [-5.48, -48.96],
        [-8.17, -48.58],
        [-10.84, -48.06],
        [-11.2, -47.9],
        [-11.47, -47.61],
        [-11.61, -47.26],
        [-11.6, -46.86],
        [-9.39, -40.04],
        [-9.21, -39.71],
        [-8.94, -39.48],
        [-8.6, -39.36],
        [-8.35, -39.35],
        [-6.84, -39.63],
        [-5.45, -39.84],
        [-4.05, -40.01],
        [-2.52, -40.14],
        [-2.17, -40.29],
        [-1.9, -40.54],
        [-1.74, -40.88],
    ],
    "foot_K2": [
        [-2.76, -48.94],
        [-5.45, -48.72],
        [-8.13, -48.34],
        [-10.78, -47.82],
        [-11.06, -47.7],
        [-11.25, -47.49],
        [-11.36, -47.22],
        [-11.34, -46.88],
        [-9.15, -40.12],
        [-9.02, -39.88],
        [-8.81, -39.7],
        [-8.56, -39.61],
        [-8.28, -39.62],
        [-6.89, -39.88],
        [-5.48, -40.1],
        [-4.08, -40.27],
        [-2.57, -40.4],
        [-2.31, -40.51],
        [-2.17, -40.62],
        [-2.06, -40.77],
        [-1.99, -40.95],
        [-1.96, -41.14],
        [-1.97, -48.29],
        [-2.07, -48.57],
        [-2.26, -48.79],
        [-2.52, -48.92],
    ],
}
STRIP = [
    [-57.18, 36.2],
    [-60.38, 30.55],
    [-63.01, 24.7],
    [-65.05, 18.67],
    [-66.5, 12.52],
    [-67.38, 6.28],
    [-67.67, 0.0],
    [-67.38, -6.28],
    [-66.5, -12.52],
    [-65.05, -18.67],
    [-63.01, -24.7],
    [-60.38, -30.55],
    [-57.18, -36.2],
    [-56.89, -36.58],
    [-56.72, -36.75],
    [-56.16, -37.16],
    [-55.5, -37.42],
    [-54.8, -37.51],
    [-49.77, -37.51],
    [-49.55, -37.48],
    [-49.36, -37.4],
    [-49.2, -37.27],
    [-49.07, -37.11],
    [-48.99, -36.92],
    [-48.97, -36.7],
    [-48.98, -36.53],
    [-49.12, -36.23],
    [-52.76, -30.69],
    [-55.74, -24.88],
    [-58.06, -18.85],
    [-59.71, -12.66],
    [-60.7, -6.35],
    [-61.03, 0.0],
    [-60.7, 6.36],
    [-59.71, 12.66],
    [-58.06, 18.85],
    [-55.74, 24.88],
    [-52.76, 30.69],
    [-49.06, 36.32],
    [-48.99, 36.51],
    [-48.97, 36.82],
    [-49.08, 37.11],
    [-49.21, 37.28],
    [-49.44, 37.44],
    [-49.68, 37.5],
    [-55.04, 37.5],
    [-55.5, 37.42],
    [-55.73, 37.35],
    [-55.95, 37.26],
    [-56.35, 37.04],
    [-56.55, 36.9],
    [-56.89, 36.58],
]

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
PIC = lambda key, file, title, tol=0.4: P.source(key, file, title=title, tag="photo", tol=tol)
P.source("TOPD", "Orbit_-_User_Guide_-_v1.1.pdf", page=4, title="Manual p.4: drawing of the top", tag="drw", tol=0.15)
P.source("BOTD", "Orbit_-_User_Guide_-_v1.1.pdf", page=4, title="Manual p.4: drawing of the underside", tag="drw", tol=0.15)
P.source("GUIDE", "Orbit_-_User_Guide_-_v1.1.pdf", page=5, title="Manual p.5: names of all controls and connections")
P.source("BOX_LIST", "Orbit_-_User_Guide_-_v1.1.pdf", page=3, title="Manual p.3: box contents, first steps, battery")
P.source("SPEC", "Orbit_-_User_Guide_-_v1.1.pdf", page=23, title="Manual p.23: specifications")
P.source("EDITOR", "Orbit_Editor_-_User_Guide.pdf", page=3, title="Orbit Editor manual p.3: pads, banks and lights")
P.source("PRODUCT", url="https://www.numark.com/product/orbit", title="Maker's product page: size, weight, features", kind="page")
PIC(
    "HOOKS", "bonedo_Numark_Orbit_3_Laschen.jpg", "Review photo 3, 2700 px: top from the front left, pads unlit, both hooks", 0.15
)
PIC("BOX", "bonedo_Numark_Orbit_2_Lieferumfang-2048x1205.jpg", "Review photo 2: everything in the box, the unit from above", 0.4)
PIC(
    "END",
    "cloudfront_NumarkOrbit_02-nOQyL2ykBmHsEd522K6ZZXve0xHafEIN.jpg",
    "Review photo: right end straight on, light, socket, switch",
    0.2,
)
PIC("UNDER4", "bonedo_Numark_Orbit_4_Schultertasten-2048x1205.jpg", "Review photo 4: right end and underside from below", 0.25)
PIC("UNDER5", "bonedo_Numark_Orbit_5_USB-2048x1205.jpg", "Review photo 5: right end and underside from below, closer", 0.25)
PIC(
    "MOUNT1",
    "bonedo_Numark_Orbit_Montage_1-2048x1205.jpg",
    "Review photo, mounting 1: underside with buckle and screw knob",
    0.25,
)
PIC(
    "MOUNT2",
    "bonedo_Numark_Orbit_Montage_2-2048x1205.jpg",
    "Review photo, mounting 2: underside with the strap parts taken off",
    0.35,
)
PIC(
    "MOUNT3",
    "bonedo_Numark_Orbit_Montage_3-2048x1205.jpg",
    "Review photo, mounting 3: hand turning the screw knob, strap in the buckle",
)
PIC("WHEEL", "bonedo_Numark_Orbit_6_Jogwheel-2048x1205.jpg", "Review photo 6: wheel under a thumb, pads lit")
PIC("KKEYS", "bonedo_Numark_Orbit_7_K-Buttons-2048x1205.jpg", "Review photo 7: keys K1 to K4 from close by", 0.3)
PIC("BANKS", "bonedo_Numark_Orbit_8_Pad_Bank-2048x1205.jpg", "Review photo 8: pad bank keys, wheel notches, case edge", 0.3)
PIC("HANDS", "bonedo_Numark_Orbit_1_Teaser_Zweihaendig.jpg", "Review photo 1, 3874 px: unit in both hands, pads lit")
PIC(
    "MTOP",
    "djresource_3c4492-numarkorbit_ortho_layered_8x10_media.jpg",
    "Maker's picture, 2400 px: top straight from above and the rear side",
    0.2,
)
PIC("MFRONT", "numark_Orbit_detail2_Web_LG.jpg", "Maker's picture: low from the front with mirror image")
PIC("MREAR", "numark_Orbit_Top_WebLG.jpg", "Maker's picture: rear side with the shoulder keys")
PIC("MBACK", "numark_Orbit_Back_WebLG.jpg", "Maker's picture: the underside")
PIC("MANGLE", "djresource_fdf742-numarkorbit_media.jpg", "Maker's picture, 2225 px: from the front right")
PIC("MPADS", "numark_Orbit_detail3_Web_LG.jpg", "Maker's picture: lit pads from close by")
PIC("WHEEL2", "djworx_numark_orbit_12.jpg", "Review photo: wheel from close by, spun metal, notches, lit ring")
PIC("END2", "djworx_numark_orbit_22.jpg", "Review photo: right end from below, switch, socket, light")
PIC("UNDER6", "djworx_numark_orbit_23.jpg", "Review photo: underside from the front, hooks, buckle, screw knob")
PIC("DONGLE", "djworx_numark_orbit_1.jpg", "Review photo, 2000 px: the wireless receiver in a laptop")
PIC(
    "DONGLE_S",
    "bigcommerce_numark-orbit-usb-dongle-transmitter-3__37491.1544686074.webp",
    "Parts shop: the wireless receiver on its own",
)
PIC("STRAP_S", "bigcommerce_velcro-strap-orbit-2__99111.1544686531.jpg", "Parts shop: the hook-and-loop strap on its own")
PIC("CABLE", "audiofanzine_numark-orbit-4309169.jpg", "Used unit: a mini USB cable with ferrite beside the unit")
PIC("USED", "audiofanzine_numark-orbit-4972912.jpg", "Used unit from above, pads unlit")

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
CX, CY = 90.5, 55.32  # wheel axis
TOP = 23.85  # top face above the desk; the levels below are counted from the top face
Z = lambda below: round(TOP + below, 3)
W = pub(181.0, "SPEC", "end to end")
D = drw(110.64, "TOPD", "round middle part, rear to front; the maker says 110", 0.2)
H = photo(TOP, "END+HOOKS+UNDER4+UNDER5", "flat top face above the desk: 21.76 mm of case and 2.09 mm of rubber strip", 0.2)
FOOT = photo(2.09, "END+UNDER4+UNDER5", "underside of the case above the desk, on the two rubber strips", 0.2)

P.identity = dict(
    brand="Numark",
    model="Orbit",
    maker="inMusic (Numark)",
    category="pad-controller",
    decks=0,
    mixer_channels=0,
    year_released=pub(2013, "SPEC", "shown in January 2013, manual v1.1 of 2013"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(
        44.0,
        "TOPD",
        "no rounded box: the outline is made of circles round the wheel axis (piece top_case); this number only serves plain previews",
        5,
    ),
    published=dict(
        width_mm=pub(181, "SPEC", "7.1 in"),
        depth_mm=pub(110, "SPEC", "4.3 in"),
        height_mm=pub(27, "SPEC", "1.1 in, over pads and wheel; the product page says 0.9 in"),
        weight_kg=pub(0.29, "SPEC", "0.65 lb; the product page says 11.2 oz = 0.317 kg"),
    ),
    measured=dict(
        depth_of_the_two_grips=drw(92.52, "TOPD", "front and rear walls of the two side parts", 0.2),
        depth_over_shoulder_keys_and_hooks=photo(
            104.4, "HOOKS+TOPD", "from the outside of the shoulder keys to the outside of the hooks", 0.5
        ),
        height_without_strips=photo(21.76, "UNDER4+UNDER5+END", "case alone, top face to underside", 0.2),
        height_to_pad_tops=photo(27.25, "HOOKS+END", "pads", 0.35),
        height_to_wheel_rim=photo(27.6, "MTOP+END", "highest point of the unit", 0.4),
    ),
    feet=dict(count=2, size_mm=[18.7, 75.0], centres_mm=[[32.18, 55.32], [148.82, 55.32]]),
    engine=dict(
        body_color="#1c1c1e",
        face_color="#1c1c1e",
        top_color="#1c1c1e",
        legend_color="#e4e6ea",
        top_roughness=0.62,
        body_roughness=0.62,
        top_metalness=0.0,
    ),
    outline_top=dict(
        note="seen from above: two circles and four straight walls, all round the wheel axis",
        wheel_axis_mm=[CX, CY],
        end_arcs_r_mm=drw(90.5, "TOPD", "left and right end", 0.05),
        grip_walls_from_axis_mm=drw(46.26, "TOPD", "straight front and rear walls of the two side parts", 0.1),
        middle_disc_r_mm=drw(55.31, "TOPD", "round middle part", 0.05),
        end_wall_corner_x_mm=drw(
            12.72, "TOPD", "where the end arc meets the straight wall, sharp corner; mirrored at 168.28", 0.1
        ),
        disc_meets_wall_x_mm=drw(60.18, "TOPD", "mirrored at 120.82", 0.1),
    ),
)
P.materials = [
    dict(
        part="upper and lower case",
        material="plastic (est ABS) with a soft-touch coat",
        finish="matt, velvety, no texture to be seen; takes scratches that shine",
        color="#1c1c1e",
        src="HOOKS",
    ),
    dict(
        part="pads and keys",
        material="translucent silicone or plastic",
        finish="smooth, milky white, glows evenly",
        color="#d9e2e6",
        src="HOOKS",
    ),
    dict(
        part="wheel",
        material="plastic with a spun aluminium disc",
        finish="rim matt black, disc black with fine turned grooves that give two bright fans",
        color="#141415",
        src="WHEEL2",
    ),
    dict(part="shoulder keys", material="plastic, chrome plated", finish="mirror", color="#c9ccd0", src="UNDER5"),
    dict(part="hooks", material="steel wire, plated", finish="bright", color="#c9ccd0", src="HOOKS"),
    dict(part="strips under the case", material="rubber", finish="matt dark grey", color="#2b2b2e", src="MOUNT2"),
    dict(
        part="plate under the case, buckle",
        material="plastic film; painted metal",
        finish="gloss black",
        color="#0b0b0c",
        src="MOUNT1",
    ),
]
P.specs = dict(
    power="lithium-ion battery inside, charged over mini USB: 3 hours to charge, about 8 hours of use",
    connection="wireless at 2.4 GHz to the USB receiver, about 30 m in the open; or mini USB",
    weight_kg=pub(0.29, "SPEC", "0.65 lb"),
    controls="16 pads in 4 banks, wheel, 4 K keys, 4 pad bank keys, 2 shoulder keys that switch on the motion sensor for left-right and up-down",
    lights="pads in many colours, blue ring round the wheel, red K and bank keys, charging light",
)
P.io = [
    dict(panel="right", what="USB mini-B (charging and data)", count=1),
    dict(panel="right", what="power switch", count=1),
    dict(panel="right", what="charging light", count=1),
]
P.check("depth over the round middle part against 110 mm", 110.64, 110.0, "SPEC", 1.0)
P.check("height with pads against 27 mm", 27.25, 27.0, "SPEC", 2.0)
P.check("width of the drawing against 181 mm (scale of the drawing)", 181.0, 181.0, "SPEC", 0.1)
P.check("height of the case without wheel and pads against 0.9 in (product page)", 23.85, 22.86, "PRODUCT", 5.0)

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
pol = lambda r, a: [
    round(r * math.sin(math.radians(a)), 3),
    round(-r * math.cos(math.radians(a)), 3),
]  # degrees from the rear, clockwise from above
arc = lambda r, a0, a1, n=24: [pol(r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
mx = lambda L: [[-x, y] for x, y in L][::-1]  # mirror left and right
my = lambda L: [[x, -y] for x, y in L][::-1]  # mirror front and rear
turn = lambda L: [[-x, -y] for x, y in L]


def shrink(L, d, step=0.25):
    """closed outline moved inward by d (no corner is tighter than d)"""
    pts = []
    for (x0, y0), (x1, y1) in zip(L, L[1:] + L[:1]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        pts += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    s = 1 if area > 0 else -1
    out = []
    for i, (x, y) in enumerate(pts):
        (a, b), (c, e) = pts[i - 2], pts[(i + 2) % len(pts)]
        t = math.hypot(c - a, e - b) or 1
        out.append((x - s * d * (e - b) / t, y + s * d * (c - a) / t))
    keep, k = [out[0]], 0  # thin out: drop points that lie on a straight run
    for i in range(1, len(out)):
        j = (i + 1) % len(out)
        (x0, y0), (x1, y1) = keep[-1], out[j]
        t = math.hypot(x1 - x0, y1 - y0) or 1
        far = max(abs((x1 - x0) * (q[1] - y0) - (y1 - y0) * (q[0] - x0)) / t for q in out[k + 1 : i + 1])
        if far > 0.012 or t > 6:
            keep.append(out[i])
            k = i
    return [[round(x, 3), round(y, 3)] for x, y in keep]


def middle(L):
    x, y = [q[0] for q in L], [q[1] for q in L]
    return (max(x) + min(x)) / 2, (max(y) + min(y)) / 2, max(x) - min(x), max(y) - min(y)


own = lambda L, cx, cy: [[round(x - cx, 3), round(y - cy, 3)] for x, y in L]

# the four slopes of the case, height counted from the top face
END_TOP = [
    [90.5, -3.01],
    [90.2, -2.78],
    [89.9, -2.58],
    [89.6, -2.40],
    [89.2, -2.15],
    [88.8, -1.92],
    [88.2, -1.64],
    [87.6, -1.39],
    [86.9, -1.12],
    [86.2, -0.90],
    [85.4, -0.71],
    [84.5, -0.54],
    [83.6, -0.40],
    [82.5, -0.29],
    [81.6, -0.21],
    [79.6, -0.09],
    [77.6, -0.03],
    [74.4, 0.0],
]
END_LOW = [
    [68.38, -21.76],
    [70.74, -21.55],
    [72.19, -21.24],
    [73.41, -20.90],
    [75.13, -20.29],
    [77.55, -19.24],
    [79.93, -18.0],
    [82.27, -16.58],
    [84.58, -15.0],
    [86.8, -13.27],
    [88.5, -11.78],
    [89.52, -10.79],
    [90.5, -9.73],
]
SEAM = -6.30
GAP = 0.12  # half of the dark joint between the two halves
up = lambda L, base: [[r, round(z - base, 3)] for r, z in L]
open_ = {}  # openings of the top: pads and keys, X and Y from the wheel axis
for n, L in PAD.items():
    open_[f"{n}_rl"], open_[f"{n}_rr"], open_[f"{n}_fl"], open_[f"{n}_fr"] = L, mx(L), my(L), turn(L)
for n, (L, F) in {"outer": (KEY["open_K1"], KEY["foot_K1"]), "inner": (KEY["open_K2"], KEY["foot_K2"])}.items():
    open_[f"key_{n}_rl"], open_[f"key_{n}_rr"], open_[f"key_{n}_fl"], open_[f"key_{n}_fr"] = L, mx(L), my(L), turn(L)

TB = SEAM + GAP  # base of the upper case, from the top face
P.part(
    "top_case",
    "Upper case",
    "chassis",
    dict(w=W, d=D, h=photo(6.18, "END+HOOKS", "top face to the joint line at 6.30, less half the joint", 0.15)),
    look=dict(type="chassis"),
    dims=dict(
        end_arc_r=drw(90.5, "TOPD", "both ends, round the wheel axis", 0.05),
        grip_wall_from_axis=drw(46.26, "TOPD", "front and rear walls of the side parts", 0.1),
        middle_disc_r=drw(55.31, "TOPD", "round middle part; its wall is upright up to the top face, no bevel", 0.05),
        upright_band_top=photo(3.01, "HOOKS+END", "lower end of the sloping edges below the top face", 0.1),
        bevel_width=drw(3.02, "TOPD", "45 degree edge along the straight walls: from 43.24 to 46.26 from the axis", 0.1),
        end_slope_starts_r=drw(74.4, "TOPD", "from here the top falls to the ends in a soft curve, 3.01 lower at 90.5", 0.3),
        joint_below_top=photo(6.30, "END+HOOKS", "line between upper and lower case", 0.12),
        joint_width=photo(0.25, "END+BANKS", "thin dark line all round", 0.1),
        wheel_opening_dia_top=drw(74.42, "TOPD", "upper edge of the sloping lip round the wheel", 0.1),
        wheel_opening_dia_low=photo(
            68.2, "HOOKS+MTOP", "lower edge of the lip, 1.9 below the top face, where the light ring starts", 0.2
        ),
        pad_opening_corner_r=drw(1.5, "TOPD", "corners of the pad openings", 0.2),
        key_opening_corner_r=drw(1.25, "TOPD", "corners of the key openings", 0.2),
        between_pads=drw(2.0, "TOPD", "bar between two pads of one column", 0.1),
        wall=est(2.0, "usual wall of a moulded hand-held case; nothing shows it", 0.7),
    ),
    profile=dict(
        kind="two side parts with curved ends and a round middle part, all turned round the wheel axis",
        base="joint line, 6.18 mm below the top face",
        c="drw",
        src="TOPD",
        tol=0.15,
        solids=[
            dict(
                rz=[[0, 0]] + up([[90.5, TB]] + END_TOP, TB) + [[0, -TB]],
                within=dict(
                    side=[
                        [-46.26, 0],
                        [-46.26, round(-3.01 - TB, 3)],
                        [-43.24, -TB],
                        [43.24, -TB],
                        [46.26, round(-3.01 - TB, 3)],
                        [46.26, 0],
                    ],
                    w=200,
                ),
            ),
            dict(rz=[[0, -3], [55.31, -3], [55.31, 12], [0, 12]], cut=True),
            dict(rz=[[0, 0], [55.31, 0], [55.31, -TB], [0, -TB]]),
            dict(
                rz=[
                    [0, -3],
                    [34.1, -3],
                    [34.1, round(-1.9 - TB, 3)],
                    [37.21, -TB],
                    [38.85, round(1 - TB, 3)],
                    [0, round(1 - TB, 3)],
                ],
                cut=True,
            ),
            *[dict(xy=L, h=12, at=[0, 0, -3], cut=True) for L in open_.values()],
        ],
    ),
    material="plastic (est ABS) with a soft-touch coat",
    colour="#1c1c1e",
    finish="matt black, velvety; no texture, no screws and no feet to be seen from above",
    detail=[
        "Every curve is a circle round the wheel axis, also the inner and outer edges of the pads.",
        "The flat top runs out to 74.4 mm from the axis, then rolls down to the ends without any edge; along the straight front and rear walls it ends in a plain 45 degree bevel, 3 mm wide.",
        "The corners between the end arcs and the straight walls are sharp.",
        "The round middle part has an upright wall and a sharp upper edge; it cuts the bevels of the side parts.",
        "A flat ring-shaped lip slopes down round the wheel, 3.1 mm wide and 1.9 mm deep.",
    ],
    mount="lies on the lower case; four screws from below (piece case_screw)",
    refs=[
        ("TOPD", "outline, openings, lines of the slopes"),
        ("HOOKS", "slopes, edges and openings from the front left, 2700 px"),
        ("MTOP", "straight from above"),
        ("END", "right end: slope, band and joint line"),
        ("BANKS", "upright wall of the round middle part, joint line"),
    ],
    build=[
        "Turn the end profile once round the wheel axis (radius, height) and keep only what lies between the two straight walls with their 45 degree bevels.",
        "Take out a cylinder of radius 55.31 and put the round middle part, an upright disc of the same radius, in its place: both share the flat top face.",
        "Cut the wheel opening with its sloping lip, the 16 pad openings and the 8 key openings straight down.",
        "Leave a dark joint of 0.25 mm to the lower case.",
    ],
    unknown=["wall thickness and everything inside", "how the halves catch each other at the joint"],
)

LB = -21.76  # underside of the lower case, from the top face
FLOOR, SIDE_FLOOR = -15.10, -17.75
low = lambda z: round(z - LB, 3)
TROUGH = [[-34.18, low(SIDE_FLOOR)], [-38.19, 0], [-40.19, -2], [40.19, -2], [38.19, 0], [34.18, low(SIDE_FLOOR)]]
LOW_ENDS = [[r, low(z)] for r, z in END_LOW] + [[90.5, low(SEAM - GAP)]]
CONE_IN, CONE_OUT = 55.79, 59.80  # end walls of the tray at its floor and at the underside
arc_z = lambda cx, cz, r, a0, a1, n=8: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
# the step from the side floors to the deeper middle: a rounded shoulder, radius 4.8 (its outline in x and height)
SHOULDER = (
    [[31.8, low(-15.1)], [32.63, low(-15.1)]]
    + [
        [
            round(37.1 - 4.47 * math.sin(math.radians(a)), 3),
            round(low(-15.1) - 2.65 * (1 - math.cos(math.radians(90 - a))) - 0.0, 3),
        ]
        for a in range(90, -1, -10)
    ][1:]
    + [[37.1, -2], [31.8, -2]]
)
P.part(
    "bottom_case",
    "Lower case with the tray for the strap",
    "chassis",
    dict(w=W, d=D, h=photo(15.34, "END+UNDER4+UNDER5", "underside to the joint line at 6.30, less half the joint", 0.2)),
    look=dict(type="chassis"),
    dims=dict(
        upright_band_low=photo(9.73, "END+UNDER4", "lower end of the upright band below the top face", 0.12),
        grip_wall_foot_from_axis=drw(
            41.23, "BOTD", "the straight walls lean in: 46.26 at the band, 41.23 at the underside", 0.15
        ),
        disc_foot_r=drw(50.30, "BOTD", "the round middle part leans in the same way: 55.31 to 50.30", 0.15),
        end_slope_foot_r=drw(68.38, "BOTD", "the ends roll in to here", 0.2),
        underside_below_top=photo(21.76, "UNDER4+UNDER5+END", "flat underside", 0.15),
        tray_rim_r_middle=drw(47.17, "BOTD", "round part of the tray at the underside", 0.15),
        tray_rim_from_axis=drw(38.13, "BOTD", "straight front and rear edges of the tray at the underside", 0.15),
        tray_rim_r_ends=drw(59.75, "BOTD", "left and right ends of the tray at the underside", 0.15),
        tray_floor_r_middle=drw(40.52, "BOTD", "the same round part at its floor", 0.15),
        tray_floor_below_top=photo(15.10, "UNDER5+MOUNT2", "deep middle floor, carries the gloss plate", 0.25),
        side_floor_below_top=photo(17.75, "UNDER5+MOUNT2", "the two flat side floors", 0.4),
        shoulder_x_from_axis=drw(32.63, "BOTD", "rounded shoulder between middle floor and side floor, from 32.63 to 37.1", 0.2),
        screw_well_dia=drw(5.02, "BOTD", "four wells in the corners of the tray", 0.15),
        screw_well_rim_dia=drw(7.04, "BOTD", "round collar of each well", 0.15),
        recess_back_wall_x=drw(162.4, "BOTD", "back wall of the port recess in the right end", 0.15),
        recess_width_at_wall=drw(46.26, "BOTD", "flat part of the back wall", 0.2),
        recess_width_open=drw(52.74, "BOTD", "between its side walls at the underside", 0.2),
        recess_roof_below_top=photo(10.7, "END+UNDER5", "roof of the port recess, 1 mm under the upright band", 0.3),
        wall=est(2.0, "usual wall of a moulded hand-held case; nothing shows it", 0.7),
    ),
    profile=dict(
        kind="lower shell turned round the wheel axis, with a tray, four screw wells and the port recess",
        base="flat underside, 2.09 mm above the desk",
        c="drw",
        src="BOTD",
        tol=0.25,
        solids=[
            dict(
                rz=[[0, 0]] + LOW_ENDS + [[0, low(SEAM - GAP)]],
                within=dict(
                    side=[
                        [-41.23, 0],
                        [-46.26, low(-9.73)],
                        [-46.26, low(SEAM - GAP)],
                        [46.26, low(SEAM - GAP)],
                        [46.26, low(-9.73)],
                        [41.23, 0],
                    ],
                    w=200,
                ),
            ),
            dict(rz=[[0, -1.0], [49.88, -1.0], [50.30, 0], [55.31, low(-9.73)], [55.31, 20], [0, 20]], cut=True),
            dict(rz=[[0, 0], [50.30, 0], [55.31, low(-9.73)], [55.31, low(SEAM - GAP)], [0, low(SEAM - GAP)]]),
            dict(side=TROUGH, w=200, cut=True),
            dict(
                rz=[[CONE_IN, low(SIDE_FLOOR)], [CONE_OUT, 0]]
                + LOW_ENDS
                + [[CONE_IN, low(SEAM - GAP)], [CONE_IN, low(SIDE_FLOOR)]],
                within=dict(side=TROUGH[:1] + [[-38.19, 0], [38.19, 0]] + TROUGH[-1:], w=200),
            ),
            dict(
                side=[[-31.46, low(FLOOR)], [-38.12, 0], [-40.12, -2], [40.12, -2], [38.12, 0], [31.46, low(FLOOR)]],
                w=63.6,
                cut=True,
            ),
            dict(rz=[[0, low(FLOOR)], [40.52, low(FLOOR)], [47.17, 0], [49.17, -2], [0, -2]], cut=True),
            dict(pts=SHOULDER, d=68.0, cut=True),
            dict(pts=mx(SHOULDER), d=68.0, cut=True),
            *[
                dict(rz=[[0, low(-16.4)], [3.52, low(-16.4)], [3.52, low(-14)], [0, low(-14)]], at=[sx * 24.13, sy * 33.19, 0])
                for sx in (-1, 1)
                for sy in (-1, 1)
            ],
            *[dict(cyl=[5.02, 6.5], at=[sx * 24.13, sy * 33.19, low(-16.5)], cut=True) for sx in (-1, 1) for sy in (-1, 1)],
            dict(rz=[[0, low(-16.8)], [16.72, low(-16.8)], [16.72, low(-12.3)], [0, low(-12.3)]], cut=True),
            dict(inset=[[0, 0], [0.71, 13.06]], w=60, d=52.74, r=3.6, at=[71.24 + 30, 0, -2], cut=True),
            dict(box=[11.3, 5.5, 4.0], r=2.7, at=[70.45, 12.18, low(-14.1)], axis=[1, 0, 0], cut=True),
            dict(box=[7.75, 3.95, 7.0], r=0.4, at=[66.8, -4.94, low(-14.89)], axis=[1, 0, 0], cut=True),
            *[dict(xy=[[s * x, y] for x, y in shrink(STRIP, -0.25)][::s], h=2.34, at=[0, 0, -2], cut=True) for s in (1, -1)],
        ],
    ),
    material="plastic (est ABS) with a soft-touch coat",
    colour="#1c1c1e",
    finish="matt black, velvety; the tray is smoother and shows light scratches",
    detail=[
        "An upright band, 3.4 mm high, runs all round under the joint line; below it every wall leans in: 23 degrees at the straight walls and the round part, a soft curve at the two ends.",
        "The tray for the strap: a round middle, 81 mm wide at its deep floor, with two shallower wings to the left and right; its walls slope at about 45 degrees.",
        "The step between the deep floor and the side floors is a soft shoulder.",
        "The right end has a recess that is open toward the desk: roof 10.7 mm below the top face, back wall at x 162.4.",
    ],
    mount="carries the boss for the strap, the gloss plate, the two rubber strips; screwed to the upper case from below",
    refs=[
        ("BOTD", "outline and all lines of the tray"),
        ("MOUNT2", "tray with the strap parts taken off"),
        ("UNDER5", "right end, recess and leaning walls"),
        ("UNDER4", "right end and underside"),
        ("MBACK", "whole underside straight on"),
        ("END", "end slope, recess"),
    ],
    build=[
        "Turn the end profile round the wheel axis and keep what lies between the two leaning walls; put the round middle part, a cone, in place of the same volume.",
        "Cut the shallow tray right through from end to end, then close it again at both ends with the same turned profile (inner cone 55.8 to 59.8).",
        "Cut the deep middle: straight part 63.6 wide and round part of radius 40.5, both with 45 degree walls, then the soft shoulders.",
        "Add the four round collars and drill the wells.",
        "Cut the port recess into the right end.",
    ],
    unknown=[
        "wall thickness and everything inside",
        "exact depth of the two side floors: 17.3 to 18.3 below the top face, by three different ways",
    ],
)

RING_TOP = -1.83
P.part(
    "light_ring",
    "Light ring round the wheel",
    "ring",
    dict(
        dia=photo(68.1, "HOOKS+MTOP", "outer edge, where the sloping lip of the case ends", 0.3),
        h=est(2.2, "only its upper face can be seen", 1.0),
    ),
    look=dict(type="ring"),
    dims=dict(
        inner_dia=photo(62.7, "HOOKS+MTOP", "inner edge beside the wheel", 0.5),
        top_below_top_face=photo(1.83, "HOOKS+MTOP", "its face lies 1.8 mm below the top face", 0.25),
    ),
    profile=dict(
        kind="flat ring",
        base="2.2 mm below its own face",
        c="photo",
        src="HOOKS",
        tol=0.3,
        solids=[
            dict(
                rz=[[31.35, 0], [34.05, 0], [34.05, 2.05], [33.9, 2.2], [31.5, 2.2], [31.35, 2.05], [31.35, 0]], colour="#e3e6f2"
            )
        ],
    ),
    material="translucent white plastic",
    colour="#e3e6f2",
    finish="satin, milky; unlit it is white with a slight violet tint",
    light=dict(
        colour="#2a55ff",
        where="the whole ring glows evenly, nearly white in the middle of its width and blue at both edges",
        off="milky white",
    ),
    detail=[
        "The wheel leaves a dark gap of about 0.5 mm at its inner edge.",
        "It shines on the leaning side of the wheel, which looks blue then.",
    ],
    mount="lies in the wheel opening of the upper case",
    refs=[
        ("HOOKS", "ring unlit, from the front left"),
        ("WHEEL2", "ring lit"),
        ("KKEYS", "ring from close by, inner edge"),
        ("MTOP", "straight from above"),
    ],
    build=[
        "Flat ring 62.7 to 68.1 mm across, its face 1.83 mm below the top face.",
        "Glow for the lit state: core #cfd8ff, edges #2a55ff.",
    ],
    unknown=["how thick it is and how the light gets in"],
)

NOTCHES, NOTCH0 = 19, 17.8
WHEEL_RZ = [
    [0, -4.0],
    [31.8, -4.0],
    [30.95, -2.0],
    [30.05, 0.0],
    [29.2, 2.0],
    [28.72, 3.0],
    [28.4, 3.35],
    [27.85, 3.6],
    [27.2, 3.55],
    [26.5, 3.2],
    [25.9, 2.75],
    [25.5, 2.4],
    [25.42, 1.3],
    [0, 1.3],
]
lean = math.hypot(3.08, 7.0)
R_CUT, DEEP = 2.78, 0.85  # cutter radius and depth of a notch
along, across = (3.08 / lean, -7.0 / lean), (
    7.0 / lean,
    3.08 / lean,
)  # down the side of the wheel, and square to it (radius, height)


def notch(a):
    r0, z0 = 28.72 + 0.77 * 3.08 + (R_CUT - DEEP) * across[0], 3.0 - 0.77 * 7.0 + (R_CUT - DEEP) * across[1]
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
    return [
        dict(
            cyl=[2 * R_CUT, 9],
            at=[round(r0 * s, 3), round(-r0 * c, 3), round(z0, 3)],
            axis=[round(-along[0] * s, 5), round(along[0] * c, 5), round(-along[1], 5)],
            cut=True,
        ),
        dict(ball=2 * R_CUT, at=[round(r0 * s, 3), round(-r0 * c, 3), round(z0 - R_CUT, 3)], cut=True),
    ]


P.part(
    "wheel",
    "Wheel body with grip notches",
    "wheel",
    dict(
        dia=photo(63.6, "MTOP+HOOKS", "at its foot beside the light ring", 0.4),
        h=photo(3.6, "MTOP+HOOKS", "top of the rim over the top face; the photo of the right end gives 4.1", 0.5),
    ),
    look=dict(type="jog_wheel", style="plain", top_dia=50.8),
    dims=dict(
        rim_dia_top=photo(57.4, "MTOP+HOOKS", "outer edge of the rim where the leaning side begins", 0.4),
        side_lean_deg=photo(23.7, "MTOP+HOOKS", "the side leans in toward the top, from upright", 2),
        foot_below_top_face=photo(4.0, "MTOP", "as deep as one can see beside the ring", 0.6),
        inner_edge_dia=photo(50.9, "HOOKS+MTOP", "where the rim meets the metal disc", 0.3),
        notches=photo(19, "HOOKS", "counted on the unrolled picture: 19.0 degrees from notch to notch", 0),
        notch_pitch_deg=photo(18.95, "HOOKS", "360 / 19", 0.15),
        notch_width=photo(4.1, "HOOKS+BANKS", "at the upper edge", 0.4),
        notch_depth=photo(0.85, "HOOKS+BANKS", "square to the side", 0.2),
        notch_end_above_foot=photo(1.5, "BANKS", "the notches end in a round hollow above the foot", 0.5),
        face_below_rim=photo(2.0, "END+HOOKS+BANKS", "metal disc below the highest line of the rim", 0.5),
    ),
    profile=dict(
        kind="turned body with a leaning side and 19 notches",
        base="top face of the case; the foot reaches 4 mm below it",
        c="photo",
        src="HOOKS",
        tol=0.35,
        solids=[dict(rz=WHEEL_RZ)] + [q for i in range(NOTCHES) for q in notch(NOTCH0 + 360 / NOTCHES * i)],
    ),
    material="plastic, soft-touch coat (est)",
    colour="#1d1d20",
    finish="matt black like the case",
    detail=[
        "The side leans inward by 24 degrees; the rim is rounded and falls off gently to the metal disc.",
        "19 shallow round notches for the finger run down the side and end in a small round hollow just above the light ring, which catches its light.",
        "The wheel can stand at any turn: the notch nearest to the rear stood at 358.5 degrees on the photo.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=360, detents="none known"),
    mount="turns freely round the middle of the unit",
    refs=[
        ("HOOKS", "whole wheel, notches at the rear edge against the ring"),
        ("BANKS", "notches and side from close by"),
        ("WHEEL2", "rim and notches, lit"),
        ("WHEEL", "wheel under a thumb"),
        ("MTOP", "straight from above"),
    ],
    build=[
        "Turn the outline.",
        "Cut 19 notches with a round cutter of radius 2.8 that runs parallel to the leaning side, 0.85 deep, and ends in a ball.",
        "Put the metal disc into the hollow.",
    ],
    unknown=["what lies below the ring", "whether the wheel has a soft stop or a touch sensor"],
)
P.part(
    "wheel_face",
    "Metal disc of the wheel",
    "wheel",
    dict(dia=photo(50.8, "HOOKS+MTOP", "visible disc", 0.3), h=est(0.5, "usual thin disc glued into a hollow", 0.3)),
    look=dict(type="disc", style="spun metal"),
    dims=dict(
        top_above_top_face=photo(1.6, "HOOKS+END+BANKS", "flat face, about 2 mm below the rim", 0.5),
        groove_pitch=photo(0.2, "WHEEL2+KKEYS", "fine turned grooves, seen as rings from the rim to the middle", 0.1),
    ),
    profile=dict(
        kind="flat disc",
        base="its underside, 1.1 above the top face",
        c="photo",
        src="HOOKS",
        tol=0.3,
        solids=[dict(rz=[[0, 0], [25.4, 0], [25.4, 0.45], [25.35, 0.5], [0, 0.5]], colour="#17171a", metal=True)],
    ),
    material="aluminium, spun and dyed black",
    colour="#17171a",
    finish="fine turned rings down to the very middle; reflects two opposite bright fans that turn with the light, not with the disc",
    detail=[
        "No mark, no hole and no print on it.",
        "The fans are a reflection: use a strongly anisotropic metal with the direction along the rings.",
    ],
    mount="glued into the wheel body",
    refs=[
        ("WHEEL2", "disc from close by with its rings and fans"),
        ("KKEYS", "rings of the disc"),
        ("BANKS", "disc and rim"),
        ("MTOP", "straight from above"),
    ],
    build=[
        "Flat disc of 50.8 mm.",
        "Blender: metallic 1, roughness 0.3, anisotropic 0.9, tangent radial; fine rings of 0.2 mm as a bump map.",
    ],
    unknown=["thickness"],
)

# ---- pads: four shapes and their mirror images; the other two quarters are the same pieces turned by 180 degrees
PAD_TOP = photo(3.4, "HOOKS+END", "top of the pad over the top face: 2.7 to 3.2 on one photo, 3.5 to 3.8 on the other", 0.35)
PAD_WORDS = dict(
    outer_corner="outer pad beside a corner",
    outer_mid="outer pad in the middle rows",
    inner_corner="inner pad beside a key",
    inner_mid="inner pad in the middle rows",
)
spots = {}
for n, L in PAD.items():
    for letter, shape, quarters in (("a", L, (("rl", 0), ("fr", 180))), ("b", mx(L), (("rr", 0), ("fl", 180)))):
        foot = shrink(shape, 0.5)
        cx, cy, w0, d0 = middle(foot)
        _, _, w1, d1 = middle(shape)
        id = f"pad_{n}_{letter}"
        P.part(
            id,
            f"Pad: {PAD_WORDS[n]}, {'rear left and front right' if letter == 'a' else 'rear right and front left'}",
            "pad",
            dict(
                w=drw(round(w0, 2), "TOPD", "foot of the pad", 0.15),
                d=drw(round(d0, 2), "TOPD", "foot of the pad", 0.15),
                h=PAD_TOP,
            ),
            look=dict(type="performance_pad", light="#ffffff", cap_color="#d9e2e6", style="lit_full"),
            dims=dict(
                case_opening_w=drw(round(w1, 2), "TOPD", "opening in the case", 0.1),
                case_opening_d=drw(round(d1, 2), "TOPD", "opening in the case", 0.1),
                gap=drw(0.5, "TOPD", "dark gap to the case all round", 0.1),
                corner_r=drw(1.0, "TOPD", "corners in plan", 0.2),
                upper_edge_r=drw(0.5, "TOPD", "rounding between side and top", 0.15),
            ),
            profile=dict(
                kind="outline seen from above, pulled up, upper edge rounded",
                base="top face of the case; the foot reaches 1.5 mm below it",
                c="drw",
                src="TOPD",
                tol=0.15,
                solids=[dict(xy=own(foot, cx, cy), h=round(3.4 + 1.5, 2), at=[0, 0, -1.5], round=0.5)],
            ),
            material="translucent silicone or plastic (est)",
            colour="#d9e2e6",
            finish="smooth, satin, milky white with a cool tint; nothing is printed on it",
            light=dict(
                colour="#ffffff",
                where="the whole pad glows evenly, brightest in the middle; any colour set in the editor (red, orange, yellow, green, cyan, blue, violet, pink, white)",
                off="milky white, slightly bluish",
            ),
            detail=[
                "Its two curved sides are circles round the wheel axis, its other sides are straight and run left to right.",
                "Flat top, upright sides, a small rounding all round the upper edge.",
            ],
            motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual travel of a soft key over a contact", 0.5)),
            mount="stands in its opening of the upper case",
            refs=[
                ("TOPD", "outline of opening, foot and upper edge"),
                ("HOOKS", "pads unlit, height"),
                ("MPADS", "lit pads from close by, side walls"),
                ("END", "height from the right end"),
                ("MTOP", "straight from above"),
            ],
            build=[
                "Pull the outline up to 3.4 mm over the top face, round the upper edge with 0.5 mm.",
                "Use the same piece turned by 180 degrees for the opposite quarter.",
                "Blender: subsurface material for the unlit state, even emission for the lit state.",
            ],
            unknown=["foot under the case", "whether all pads are one silicone mat"],
        )
        for q, rot in quarters:
            s = -1 if rot else 1
            spots[f"{n}_{q}"] = (id, round(CX + s * cx, 3), round(CY + s * cy, 3), rot)

# ---- keys: two shapes and their mirror images
KEY_TOP = photo(2.63, "HOOKS+KKEYS", "top of the key over the top face, solved on the printed black squares", 0.1)
for n, F in (("outer", "foot_K1"), ("inner", "foot_K2")):
    for letter, foot, quarters in (("a", KEY[F], (("rl", 0), ("fr", 180))), ("b", mx(KEY[F]), (("rr", 0), ("fl", 180)))):
        cx, cy, w0, d0 = middle(foot)
        id = f"key_{n}_{letter}"
        who = {"outer_a": "K1 and bank 4", "outer_b": "K4 and bank 1", "inner_a": "K2 and bank 3", "inner_b": "K3 and bank 2"}[
            f"{n}_{letter}"
        ]
        P.part(
            id,
            f"Small key, shape of {who}",
            "button",
            dict(
                w=drw(round(w0, 2), "TOPD", "foot of the key", 0.12),
                d=drw(round(d0, 2), "TOPD", "foot of the key", 0.12),
                h=KEY_TOP,
            ),
            look=dict(type="button", style="rect lit_full", light="#ff2a1e", cap_color="#cfd8dc"),
            dims=dict(
                gap=drw(0.25, "TOPD", "gap to the case all round", 0.08),
                corner_r=drw(1.0, "TOPD", "corners in plan", 0.2),
                upper_edge_r=drw(0.5, "TOPD", "rounding between side and top", 0.15),
                black_square_from_edge=drw(0.95, "TOPD", "printed black field to the foot line, on all four sides", 0.15),
            ),
            profile=dict(
                kind="four-sided key, two sides curved round the wheel axis, upper edge rounded",
                base="top face of the case; the foot reaches 1.5 mm below it",
                c="drw",
                src="TOPD",
                tol=0.12,
                solids=[dict(xy=own([list(q) for q in foot], cx, cy), h=4.13, at=[0, 0, -1.5], round=0.5)],
            ),
            material="translucent silicone or plastic (est)",
            colour="#cfd8dc",
            finish="satin, milky white; black field printed on its top with the sign left clear",
            light=dict(
                colour="#ff2a1e",
                where="the whole key and its sign glow red through the milky body; the black field stays dark",
                off="milky grey-white, the sign shows light grey",
            ),
            detail=[
                f"The same shape serves {who}, turned by 180 degrees.",
                "Rear and front edge are circles round the wheel axis, the other two sides are straight and lean toward each other.",
            ],
            motion=dict(kind="press", axis="z", travel_mm=est(0.6, "usual travel of a soft key over a contact", 0.4)),
            mount="stands in its opening of the upper case",
            refs=[
                ("KKEYS", "K1 to K4 from close by"),
                ("BANKS", "bank keys 1 to 4 from close by"),
                ("TOPD", "outlines"),
                ("HOOKS", "height and prints"),
            ],
            build=[
                "Pull the outline up to 2.63 mm over the top face, round the upper edge with 0.5 mm.",
                "Print the black field 0.95 mm inside the foot line, leave the sign clear.",
            ],
            unknown=["foot under the case"],
        )
        for q, rot in quarters:
            s = -1 if rot else 1
            spots[f"key_{n}_{q}"] = (id, round(CX + s * cx, 3), round(CY + s * cy, 3), rot)

# ---- rear and front: shoulder keys and hooks
SK_R = 8.05
SK = (
    [[-14.835, 0], [-14.835, 2.49]]
    + [
        [round(-13.335 - 1.5 * math.cos(math.radians(a)), 3), round(2.49 + 1.5 * math.sin(math.radians(a)), 3)]
        for a in range(15, 91, 15)
    ]
    + [
        [round(7.885 + SK_R * math.sin(math.radians(a)), 3), round(3.99 - SK_R + SK_R * math.cos(math.radians(a)), 3)]
        for a in (0, 6, 12, 18, 24, 30, 36, 42, 48, 54, 59.7)
    ]
)
SK[-1] = [14.835, 0]
P.part(
    "shoulder_key",
    "Shoulder key, chrome",
    "button",
    dict(
        w=drw(29.67, "TOPD", "along the rear wall", 0.2),
        d=photo(5.5, "UNDER5+END+MREAR", "upright: from 3.7 to 9.2 below the top face", 0.4),
        protrude=drw(3.99, "TOPD", "out of the rear wall", 0.15),
    ),
    look=dict(type="button", style="chrome unlit", cap_color="#c9ccd0"),
    dims=dict(
        inner_corner_r=drw(1.5, "TOPD", "corner at the end toward the middle", 0.2),
        outer_curve_r=drw(8.05, "TOPD", "long curve at the outer end that runs back to the wall", 0.6),
        edge_chamfer=drw(0.48, "TOPD", "narrow edge all round the outer face", 0.12),
    ),
    profile=dict(
        kind="bar with one square and one curved end, seen from above",
        base="rear wall of the case",
        c="drw",
        src="TOPD",
        tol=0.2,
        solids=[dict(pts=SK, d=5.5, round=0.45)],
    ),
    material="plastic, chrome plated (est)",
    colour="#c9ccd0",
    finish="mirror: reflects the surroundings on every face; no sign on it",
    detail=[
        "Left key: holding it switches on the motion sensor for tilting left and right. Right key: for tilting up and down.",
        "The curved end points to the outside, the square end to the middle.",
        "The joint line of the case runs behind it.",
    ],
    motion=dict(kind="press", axis="toward the player", travel_mm=est(0.8, "usual travel of a small side key", 0.5)),
    mount="stands in the rear wall, half in the upper and half in the lower case",
    refs=[
        ("TOPD", "both keys from above"),
        ("UNDER5", "right key from below"),
        ("UNDER4", "right key"),
        ("MREAR", "rear side with both keys"),
        ("END", "height at the right end"),
        ("GUIDE", "what it does"),
    ],
    build=[
        "Pull the outline seen from above to a height of 5.5 mm, small rounding of 0.45 mm on all edges.",
        "The right key is the same piece turned by 180 degrees round the axis that points to the rear.",
        "Metal, roughness 0.05.",
    ],
    unknown=["whether the end toward the middle is open inside", "exact opening behind it"],
)
WIRE = photo(2.6, "HOOKS+END", "real wire: 2.35 to 2.75 mm on the photo; the manual drawing shows 3.0", 0.3)
HOOK = [
    [-73.75, 44.2],
    [-73.0, 46.26],
    [-72.35, 47.75],
    [-71.3, 49.2],
    [-69.8, 50.35],
    [-68.0, 51.08],
    [-66.0, 51.31],
    [-56, 51.31],
    [-45.6, 51.31],
    [-44.55, 51.1],
    [-43.67, 50.5],
    [-43.07, 49.62],
    [-42.86, 48.57],
    [-42.86, 44.2],
]
P.part(
    "hook",
    "Hook for a lanyard, bent wire",
    "other",
    dict(
        w=drw(33.0, "TOPD", "over the wire, along the front wall", 0.3),
        d=drw(6.6, "TOPD", "outside of the wire over the front wall", 0.3),
        h=WIRE,
    ),
    look=dict(type="hook"),
    dims=dict(
        wire_dia=WIRE,
        wire_dia_in_drawing=drw(3.02, "TOPD", "the drawing shows it thicker than the photo", 0.1),
        bar_from_wall=drw(5.05, "TOPD", "middle of the straight bar to the front wall", 0.2),
        clear_opening=photo(3.75, "HOOKS+TOPD", "between wall and bar", 0.3),
        height_below_top=photo(6.5, "HOOKS+END", "middle of the wire below the top face, on the joint line of the case", 0.3),
        inner_bend_r=drw(2.7, "TOPD", "middle line of the bend toward the middle", 0.5),
        outer_bend_r=drw(6.5, "TOPD", "middle line of the wide bend toward the corner", 1.0),
    ),
    profile=dict(
        kind="round wire along a line",
        base="lowest line of the wire, 1.3 mm under its middle",
        c="drw",
        src="TOPD",
        tol=0.3,
        solids=[dict(path=[[round(x + 58, 3), round(y - 46.26, 3), 1.3] for x, y in HOOK], dia=2.6)],
    ),
    material="steel wire, nickel or chrome plated (est)",
    colour="#c9ccd0",
    finish="bright, polished",
    detail=[
        "A flat loop, level with the desk: straight bar, a tight bend toward the middle, a wide one toward the corner of the case.",
        "It sits in the joint between the two halves of the case.",
    ],
    mount="its two legs go into the front wall on the joint line",
    refs=[
        ("TOPD", "both hooks from above"),
        ("HOOKS", "both hooks from close by"),
        ("END", "end view of the loop"),
        ("UNDER6", "hooks from below"),
        ("GUIDE", "for a lanyard, which is not in the box"),
    ],
    build=["Bend a round tube of 2.6 mm along the points, all in one level.", "The right hook is the mirror image."],
    unknown=["how far the legs go into the case"],
)

# ---- underside
sx0, sy0, sw, sd = middle(STRIP)
P.part(
    "rubber_strip",
    "Rubber strip under the case",
    "foot",
    dict(
        w=drw(round(sw, 2), "BOTD", "widest", 0.15),
        d=drw(round(sd, 2), "BOTD", "front to rear", 0.15),
        h=photo(2.43, "UNDER4+UNDER5+END", "sits 0.34 deep in the case and stands 2.09 proud", 0.25),
    ),
    look=dict(type="foot"),
    dims=dict(
        inner_r=drw(61.04, "BOTD", "edge toward the tray, round the wheel axis", 0.15),
        outer_r=drw(67.67, "BOTD", "edge toward the end, round the wheel axis", 0.15),
        proud=photo(2.09, "UNDER4+UNDER5+END", "over the underside of the case", 0.2),
    ),
    profile=dict(
        kind="curved strip",
        base="desk",
        c="drw",
        src="BOTD",
        tol=0.15,
        solids=[dict(xy=own(STRIP, sx0, sy0), h=2.43, round=0.25)],
    ),
    material="rubber",
    colour="#2b2b2e",
    finish="matt, dark grey, a little lighter than the case; collects dust",
    detail=["The unit stands on these two strips.", "Its ends are cut parallel to the front and rear walls."],
    mount="glued into a shallow hollow of the underside",
    refs=[
        ("BOTD", "outline"),
        ("MOUNT2", "both strips"),
        ("UNDER5", "height at the right end"),
        ("UNDER6", "strips from the front"),
        ("MBACK", "whole underside"),
    ],
    build=["Pull the outline 2.43 mm high.", "The right strip is the left one turned by 180 degrees."],
    unknown=["exact hollow under it"],
)


def plate_outline():
    """gloss plate: rectangle 60.7 x 60.6 and disc of radius 39.0 joined, with round notches at the four screw wells"""
    hx, hy, r, n = 30.35, 30.3, 39.0, 4.4
    wx, wy = 24.13, 33.19
    q = [[hx, 0], [hx, hy]]
    # from the corner along the front edge to the notch, round the notch, then along the disc to the middle
    x_in = wx + math.sqrt(n * n - (hy - wy) ** 2)
    q.append([x_in, hy])
    start = math.degrees(math.atan2(hy - wy, x_in - wx))
    best = None
    for i in range(0, 3600):
        t = math.radians(start - i / 10)
        x, y = wx + n * math.cos(t), wy + n * math.sin(t)
        if x < wx and math.hypot(x, y) >= r - 0.02 and i > 200:
            best = i / 10
            break
    m = 14
    q += [
        [wx + n * math.cos(math.radians(start - best * i / m)), wy + n * math.sin(math.radians(start - best * i / m))]
        for i in range(1, m + 1)
    ]
    b = math.atan2(q[-1][0], q[-1][1])
    q += [[r * math.sin(b * (1 - i / 8)), r * math.cos(b * (1 - i / 8))] for i in range(1, 9)]
    q = [[round(x, 3), round(y, 3)] for x, y in q]
    left = [[-x, y] for x, y in q[::-1]][1:]
    half = q + left  # front half, right to left
    return half + [[-x, -y] for x, y in half[1:]][:-1]


PLATE = plate_outline()
sector = lambda r0, r1, a0, a1, n=10, x=0.0, y=0.0: [
    [
        round(x + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(y + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
] + [
    [
        round(x + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), 3),
        round(y + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
bar = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
INK = lambda L: dict(xy=L, h=0.02, at=[0, 0, -0.02], colour="#d5d7da")
P.part(
    "tray_plate",
    "Gloss black plate in the tray",
    "label",
    dict(
        w=drw(60.7, "BOTD", "straight left and right edges", 0.2),
        d=drw(78.0, "BOTD", "over the round front and rear edges", 0.2),
        h=est(0.2, "a printed plastic film or thin plate; its edge is not to be seen", 0.15),
    ),
    look=dict(type="label"),
    dims=dict(
        round_edge_r=drw(39.0, "BOTD", "front and rear edge, round the wheel axis", 0.15),
        corner_y_from_axis=drw(30.3, "BOTD", "straight part beside the wells", 0.2),
        notch_r=drw(4.4, "BOTD", "round notches at the four screw wells", 0.2),
        maker_word_zone_w=photo(
            28.6, "MOUNT2", "one silver word, x 76.0 to 104.6, y 22.0 to 27.3 seen from above: leave it blank", 0.6
        ),
        maker_word_zone_h=photo(5.3, "MOUNT2", "height of that zone", 0.4),
        bin_sign_w=photo(7.4, "MOUNT2+MOUNT1", "crossed-out bin, x 62.6 to 70.0, y 40.1 to 46.0", 0.5),
        fcc_sign_h=photo(9.6, "MOUNT2+MOUNT1", "FCC sign, x 62.6 to 68.0, y 48.5 to 58.1", 0.5),
        ce_sign_h=photo(9.6, "MOUNT2+MOUNT1", "CE sign, x 62.6 to 70.0, y 60.5 to 70.1", 0.5),
        frame_line=photo(0.3, "MOUNT2", "thin frame on the right, x 110.6 to 119.3, y 42.5 to 68.3, partly under the boss", 0.1),
    ),
    profile=dict(
        kind="flat plate: rectangle and disc joined, four round notches",
        base="its lower face toward the desk; the prints lie on that face",
        c="drw",
        src="BOTD",
        tol=0.2,
        solids=[
            dict(xy=PLATE, holes=[[pol(17.0, i * 7.5) for i in range(48)]], h=0.2),
            *[
                INK(q) for q in (bar(20.1, -12.8, 28.8, -12.5), bar(20.1, 12.7, 28.8, 13.0), bar(28.5, -12.8, 28.8, 13.0))
            ],  # empty frame
            *[
                INK(q)
                for q in (
                    sector(2.75, 3.7, 180, 360, x=-24.2, y=8.9),
                    sector(2.75, 3.7, 180, 360, x=-24.2, y=14.8),
                    bar(-24.65, 12.0, -23.75, 14.6),
                )
            ],  # CE
            *[
                INK(q)
                for q in (
                    bar(-27.9, -6.8, -22.5, -5.9),
                    bar(-27.9, -5.9, -27.0, -3.2),
                    bar(-25.6, -5.9, -24.7, -3.8),
                    sector(2.0, 2.7, 180, 360, x=-25.2, y=2.7),
                    sector(0.7, 1.4, 180, 360, x=-25.2, y=2.7),
                )
            ],  # FCC
            *[
                INK(q)
                for q in (
                    bar(-21.3, -15.2, -20.5, -10.6),
                    [[-27.9, -15.2], [-27.4, -15.2], [-22.4, -9.8], [-22.4, -9.3], [-22.9, -9.3], [-27.9, -14.7]],
                    [[-22.4, -15.2], [-22.4, -14.7], [-27.4, -9.3], [-27.9, -9.3], [-27.9, -9.8], [-22.9, -15.2]],
                )
            ],  # crossed-out bin
        ],
    ),
    material="plastic film or thin plastic plate (est)",
    colour="#0b0b0c",
    finish="gloss black, mirror-like, with silver prints",
    detail=[
        "All prints read from below with the hooks toward the reader: one maker word near the shoulder keys, the crossed-out bin, the FCC sign and the CE sign in a column at the left, a thin empty frame at the right.",
        "The black boss for the strap covers part of the signs and of the frame.",
        "On the photographed unit the plate sits 0.5 to 0.9 mm off to the left.",
    ],
    mount="lies in the deep middle of the tray, 15.1 mm below the top face",
    refs=[
        ("MOUNT2", "plate with all its prints"),
        ("BOTD", "outline and notches"),
        ("MOUNT1", "plate with the buckle on it"),
        ("MBACK", "whole underside"),
    ],
    build=[
        "Join a rectangle 60.7 x 60.6 and a disc of radius 39.0, cut four round notches of radius 4.4 at the screw wells.",
        "Print the signs in silver-grey; leave the zone of the maker's word blank.",
    ],
    unknown=["thickness"],
)
P.part(
    "code_label",
    "White label with bar code",
    "label",
    dict(
        w=photo(13.3, "MOUNT2+MOUNT1", "left to right", 0.4),
        d=photo(65.0, "MOUNT2+MOUNT1", "front to rear", 0.6),
        h=est(0.1, "paper or film label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(corner_r=photo(2.0, "MOUNT2", "rounded corners", 0.5)),
    profile=dict(
        kind="flat label",
        base="its lower face toward the desk",
        c="photo",
        src="MOUNT2",
        tol=0.4,
        solids=[dict(box=[13.3, 65.0, 0.1], r=2.0, colour="#eceef0")],
    ),
    material="paper or plastic film (est)",
    colour="#eceef0",
    finish="white, satin, with black bar code and small print that differ from unit to unit: leave it blank",
    detail=["It fills the left side floor of the tray from front to rear."],
    mount="glued on the left side floor of the tray",
    refs=[("MOUNT2", "whole label"), ("MOUNT1", "label beside the buckle"), ("UNDER6", "label from the front")],
    build=["Rounded rectangle 13.3 x 65, 0.1 thick, on the left side floor."],
    unknown=["its text: too small on every picture"],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=est(4.6, "a head that fits the 5.02 mm well with little room", 0.4), h=est(1.8, "usual pan head of this size", 0.5)),
    look=dict(type="screw"),
    dims=dict(
        well_dia=drw(5.02, "BOTD", "well above it", 0.15),
        head_depth=est(4.5, "deep in the well: the photos show only a dark hole", 2.5),
        length=est(10, "through the lower into the upper case", 4),
    ),
    profile=dict(
        kind="round head with a cross slot",
        base="the seat of the head",
        c="est",
        src="BOTD",
        tol=0.5,
        solids=[
            dict(rz=[[0, 0], [2.3, 0], [2.3, 0.9], [1.9, 1.5], [1.1, 1.75], [0, 1.8]]),
            dict(box=[2.6, 0.6, 3], at=[0, 0, 0.8], cut=True),
            dict(box=[0.6, 2.6, 3], at=[0, 0, 0.8], cut=True),
            dict(cyl=[2.2, 8], at=[0, 0, -8]),
        ],
    ),
    material="steel, black or zinc plated (est)",
    colour="#5a5b5e",
    finish="dark in the well",
    detail=["Four of them, in the corners of the tray."],
    mount="closes the two halves of the case from below",
    refs=[("BOTD", "four wells"), ("MOUNT2", "wells as dark holes"), ("MBACK", "wells on the maker's picture")],
    build=["Head at the bottom of each well, about 4.5 mm deep."],
    unknown=["head type and size: no picture shows more than a dark hole"],
)
P.part(
    "strap_boss",
    "Black boss for the buckle with eight teeth",
    "ring",
    dict(dia=photo(46.8, "MOUNT2+MOUNT1", "outside", 0.4), h=photo(1.15, "MOUNT2+UNDER5", "over the gloss plate", 0.4)),
    look=dict(type="ring"),
    dims=dict(
        groove_outer_dia=photo(38.4, "MOUNT2", "outer edge of the dark groove", 0.5),
        groove_inner_dia=photo(33.8, "MOUNT2", "inner edge, at the metal ring", 0.5),
        teeth=photo(8, "MOUNT2", "every 45 degrees across the groove; the notches of the buckle sit on them", 0),
        tooth_w=photo(3.0, "MOUNT2", "width of a tooth", 0.5),
        groove_depth=est(1.0, "dark on every picture; at least as deep as the buckle is thick", 0.5),
    ),
    profile=dict(
        kind="flat ring with a groove and eight teeth",
        base="its face toward the desk",
        c="photo",
        src="MOUNT2",
        tol=0.4,
        solids=[
            dict(rz=[[19.2, 0], [23.25, 0], [23.4, 0.15], [23.4, 1.15], [19.2, 1.15], [19.2, 0]]),
            dict(rz=[[16.7, 1.0], [19.2, 1.0], [19.2, 1.15], [16.7, 1.15], [16.7, 1.0]], colour="#0a0a0b"),
            *[dict(box=[3.0, 2.5, 1.1], at=[*pol(18.05, 45 * i), 0], turn=45 * i) for i in range(8)],
        ],
    ),
    material="plastic (est)",
    colour="#1f1f22",
    finish="matt black",
    detail=[
        "Eight teeth stand in the groove, so the buckle can be set in steps of 45 degrees: the strap runs along, across or at an angle."
    ],
    mount="part of the lower case or screwed to it from inside",
    refs=[
        ("MOUNT2", "boss with the strap parts taken off"),
        ("BOTD", "circles of the boss"),
        ("MOUNT1", "with the buckle on it"),
    ],
    build=["Ring 38.4 to 46.8 mm, groove down to 33.8 mm, eight teeth 3 mm wide."],
    unknown=["depth of the groove", "how it is fixed"],
)
P.part(
    "thread_ring",
    "Metal cup in the middle of the boss",
    "ring",
    dict(
        dia=photo(33.3, "MOUNT2", "outer edge of the bright ring", 0.4),
        h=photo(4.05, "MOUNT2", "from its rim up to the dark floor", 0.8),
    ),
    look=dict(type="ring"),
    dims=dict(
        floor_dia=photo(25.3, "MOUNT2", "dark floor inside", 0.6),
        rim_below_top=photo(16.45, "MOUNT2+UNDER5", "rim, level with the boss", 0.4),
    ),
    profile=dict(
        kind="cup with a leaning inner wall",
        base="its rim toward the desk",
        c="photo",
        src="MOUNT2",
        tol=0.5,
        solids=[
            dict(rz=[[16.3, 0], [16.65, 0], [16.65, 4.05], [12.63, 4.05], [16.3, 0]]),
            dict(rz=[[0, 3.9], [12.7, 3.9], [12.7, 4.05], [0, 4.05]], colour="#121214"),
        ],
    ),
    material="aluminium or zinc casting (est)",
    colour="#d2d4d6",
    finish="bright, brushed; black floor",
    detail=["The knob is screwed into the middle of this cup."],
    mount="sits in the boss",
    refs=[("MOUNT2", "bright ring with black floor and brass screw"), ("BOTD", "circles")],
    build=["Cone from radius 16.3 at the rim to 12.63 at the floor, 4 mm deep; black floor."],
    unknown=["whether its wall is threaded: no turn of a thread can be made out"],
)
P.part(
    "boss_screw",
    "Brass thread in the middle of the cup",
    "screw",
    dict(dia=photo(5.84, "MOUNT2", "bright brass part", 0.5), h=photo(2.1, "MOUNT2", "it stands up from the dark floor", 0.8)),
    look=dict(type="screw"),
    dims=dict(
        top_below_top=photo(14.5, "MOUNT2", "its end below the top face", 0.8),
        dark_ring_dia=photo(8.0, "MOUNT2", "dark ring round it", 0.8),
    ),
    profile=dict(
        kind="short round stud with a hole for the knob's bolt",
        base="dark floor of the cup",
        c="photo",
        src="MOUNT2",
        tol=0.5,
        solids=[
            dict(rz=[[0, 0], [2.92, 0], [2.92, 1.85], [2.7, 2.1], [1.7, 2.1], [1.5, 1.9], [1.5, 0.3], [0, 0.3]]),
            dict(rz=[[2.95, 0], [4.0, 0], [4.0, 0.3], [2.95, 0.3], [2.95, 0]], colour="#060607"),
        ],
    ),
    material="brass",
    colour="#c9a24a",
    finish="bright, turned",
    detail=["It takes the bolt of the strap knob."],
    mount="fixed in the lower case",
    refs=[("MOUNT2", "brass part in the middle"), ("BOTD", "small circles in the middle")],
    build=["Turned brass stud of 5.8 mm, 2.1 mm high, with a dark ring round it."],
    unknown=["thread size; whether the hole goes through (only a bright face with a darker middle can be seen)"],
)
EAR = [[23.0, 6.65], [25.34, 6.65], [28.3, 1.2], [39.72, 1.2], [39.72, 0], [27.5, 0], [24.6, 5.5], [23.0, 5.5], [23.0, 6.65]]
SLOT = lambda s: [
    [s * (32.83 + x), y]
    for x, y in (
        [[2.01 * math.cos(math.radians(a)), 12.57 + 2.01 * math.sin(math.radians(a))] for a in range(0, 181, 15)]
        + [[-2.01 * math.cos(math.radians(a)), -12.57 - 2.01 * math.sin(math.radians(a))] for a in range(0, 181, 15)]
    )
]
P.part(
    "buckle",
    "Buckle plate for the strap",
    "other",
    dict(
        w=drw(79.44, "BOTD", "over both ears", 0.2),
        d=photo(47.3, "BOTD+MOUNT2", "round middle part; the loose part measures 48.8 on one photo", 0.7),
        h=photo(6.65, "UNDER5+MOUNT1", "from the boss to the outer face of the ears", 0.4),
    ),
    look=dict(type="buckle"),
    dims=dict(
        ear_width=drw(34.2, "BOTD", "front to rear", 0.15),
        ear_end_r=drw(39.72, "BOTD", "outer edge, round the axis", 0.15),
        slot_w=drw(4.02, "BOTD", "for the strap", 0.1),
        slot_d=drw(29.16, "BOTD", "for the strap", 0.15),
        slot_middle_from_axis=drw(32.83, "BOTD", "left and right", 0.1),
        thickness=photo(1.2, "MOUNT1+MOUNT2", "sheet", 0.3),
        hole_dia=photo(36.2, "MOUNT2", "middle hole", 0.6),
        hole_notches=photo(8, "MOUNT2", "3.4 wide and 1.0 deep, every 45 degrees", 0),
        step=photo(5.45, "UNDER5+MOUNT1", "the ears stand this much closer to the desk than the middle", 0.4),
        bend_r_1=drw(25.34, "BOTD", "bend lines, round the axis", 0.15),
        bend_r_2=drw(28.82, "BOTD", "bend lines, round the axis", 0.15),
    ),
    profile=dict(
        kind="pressed sheet: ring in the middle, two ears bent down toward the desk with a slot each",
        base="outer face of the ears, 0.75 mm above the desk",
        c="drw",
        src="BOTD",
        tol=0.4,
        solids=[
            dict(rz=[[18.1, 5.5], [23.65, 5.5], [23.65, 6.65], [18.1, 6.65], [18.1, 5.5]]),
            *[dict(box=[3.4, 1.6, 4], at=[*pol(18.4, 45 * i), 4.5], turn=45 * i, cut=True) for i in range(8)],
            dict(rz=[[r + (0.02 if r == 23.0 else 0), z] for r, z in EAR], within=dict(box=[90, 34.2, 12], at=[0, 0, -2])),
            dict(xy=SLOT(1), h=6, at=[0, 0, -2], cut=True),
            dict(xy=SLOT(-1), h=6, at=[0, 0, -2], cut=True),
        ],
    ),
    material="steel sheet, painted (est)",
    colour="#0d0d0e",
    finish="gloss black",
    detail=[
        "The strap runs through both slots and over the knob side.",
        "Eight small notches in the hole fit the teeth of the boss.",
    ],
    mount="held on the boss by the strap knob; can be set in steps of 45 degrees",
    refs=[
        ("MOUNT2", "buckle lying loose beside the unit"),
        ("MOUNT1", "buckle in place"),
        ("BOTD", "outline, slots and bend lines"),
        ("MOUNT3", "strap in the slots"),
        ("MBACK", "straight on"),
    ],
    build=[
        "Press one sheet of 1.2 mm: flat ring, then a slope between the two bend circles, then flat ears 5.45 mm closer to the desk.",
        "Cut the two round-ended slots and the notched hole.",
    ],
    unknown=["whether the slope is straight or S-shaped"],
)
FLUTES = 32
P.part(
    "strap_knob",
    "Knob that holds the buckle",
    "knob",
    dict(dia=photo(47.2, "MOUNT1+BOTD", "skirt", 0.4), h=photo(3.6, "UNDER5+MOUNT1", "from the buckle to its flat face", 0.4)),
    look=dict(type="knob", style="plain", cap_color="#1b1b1d", body_color="#1b1b1d"),
    dims=dict(
        face_dia=photo(37.8, "MOUNT1+BOTD", "flat face toward the desk", 0.5),
        skirt_h=photo(1.5, "MOUNT1+UNDER5", "upright skirt next to the buckle", 0.4),
        flutes=drw(32, "BOTD", "grip notches, one every 11.25 degrees", 0),
        flute_w=drw(2.4, "BOTD", "width; the inner end is round", 0.2),
        flute_inner_r=drw(18.3, "BOTD", "inner end of the flutes", 0.2),
        pocket_edge_r=drw(16.28, "BOTD", "two half-moon hollows for the fingers, outer edge", 0.2),
        pocket_from_middle=drw(3.5, "BOTD", "straight edge of each hollow to the middle line", 0.2),
        pocket_depth=est(2.6, "the walls of the hollows are seen at an angle only", 0.8),
        pocket_floor_r=drw(13.07, "BOTD", "floor of the hollows", 0.3),
        groove_w=drw(3.0, "BOTD", "shallow groove along the grip bar between the hollows", 0.3),
        turned_deg=photo(7.5, "MOUNT1", "how it stood on the photos; it can stand at any turn", 3),
    ),
    profile=dict(
        kind="flat round knob: cone with 32 flutes, two half-moon hollows, a grip bar between them",
        base="its flat face, 2.7 mm above the desk",
        c="photo",
        src="MOUNT1",
        tol=0.4,
        solids=[
            dict(rz=[[0, 0], [18.9, 0], [23.12, 2.1], [23.6, 2.2], [23.6, 3.6], [0, 3.6]]),
            *[
                dict(
                    box=[2.4, 7.0, 4.1],
                    r=1.19,
                    at=[*pol(21.8, 360 / FLUTES * i), -2.0],
                    turn=round(360 / FLUTES * i, 3),
                    cut=True,
                )
                for i in range(FLUTES)
            ],
            *[
                dict(
                    xy=[
                        [round(x, 3), round(s * y, 3)]
                        for x, y in [[-15.9, 3.5]]
                        + [[16.28 * math.cos(math.radians(a)), 16.28 * math.sin(math.radians(a))] for a in range(165, 14, -10)]
                        + [[15.9, 3.5]]
                    ],
                    h=4.6,
                    at=[0, 0, -2.0],
                    cut=True,
                )
                for s in (1, -1)
            ],
            dict(box=[32.2, 2.0, 2.0], r=0.9, at=[0, 0, -1.5], cut=True),
        ],
    ),
    material="plastic (est)",
    colour="#1b1b1d",
    finish="matt black",
    detail=[
        "The grip bar between the two hollows is 7 mm wide and has a shallow groove along its middle.",
        "The flutes run from the leaning edge into the flat face.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=1080, detents="screw thread"),
    mount="its bolt goes into the brass thread of the lower case",
    refs=[
        ("MOUNT1", "knob in place"),
        ("MOUNT3", "a hand turning it"),
        ("BOTD", "flutes, hollows and bar"),
        ("MOUNT2", "knob taken off"),
        ("MBACK", "straight on"),
    ],
    build=[
        "Turn the body.",
        "Cut 32 flutes 2.4 mm wide with round inner ends.",
        "Sink the two half-moon hollows and leave the bar between them.",
    ],
    unknown=["its bolt", "depth of the hollows"],
)

# ---- right end: light, socket, switch
P.part(
    "charge_led",
    "Charging light",
    "led",
    dict(
        dia=photo(3.1, "END+BOTD", "milky dome; 3.02 in the drawing", 0.2),
        protrude=drw(1.8, "BOTD", "out of the back wall of the recess", 0.2),
    ),
    look=dict(type="led", light="#ff3020", style="round dome"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [1.55, 0], [1.55, 0.3]]
        + [
            [round(1.55 * math.cos(math.radians(a)), 3), round(0.3 + 1.5 * math.sin(math.radians(a)), 3)]
            for a in range(15, 90, 15)
        ]
        + [[0, 1.8]],
        base="back wall of the port recess",
        c="drw",
        src="BOTD",
        tol=0.2,
    ),
    material="milky plastic",
    colour="#d8d6c8",
    finish="satin, milky with a yellow tint",
    light=dict(
        colour="#ff3020",
        where="the whole dome while the battery is charged; the manual names no colour (est red)",
        off="milky, cream",
    ),
    detail=["A plain 3 mm light that stands half out of the wall."],
    mount="in the back wall of the port recess, nearest to the shoulder key",
    refs=[("END", "straight on"), ("END2", "from below"), ("UNDER5", "from below, closer"), ("GUIDE", "what it does")],
    build=["Half ball of 3.1 mm on the back wall."],
    unknown=["its colour when lit: no picture shows it"],
)
TRAP = lambda w, w2, h, c: [
    [-w / 2, -h / 2],
    [w / 2, -h / 2],
    [w / 2, h / 2 - c],
    [w2 / 2, h / 2],
    [-w2 / 2, h / 2],
    [-w / 2, h / 2 - c],
]
P.part(
    "usb_mini",
    "Mini USB socket",
    "socket",
    dict(w=photo(7.64, "END+BOTD", "metal shell", 0.2), hgt=photo(3.8, "END", "metal shell", 0.2)),
    look=dict(type="socket", style="usb_mini"),
    dims=dict(
        lower_w=photo(6.5, "END", "narrower side, toward the desk", 0.3),
        shell_t=est(0.35, "usual sheet of this socket", 0.1),
        tongue_w=est(4.6, "plastic tongue with five contacts, read off the picture at an angle", 0.5),
        tongue_h=est(1.1, "the same", 0.3),
        contacts=photo(5, "END", "five contacts on the upper side of the opening", 0),
    ),
    profile=dict(
        kind="metal shell with bent lower corners and a tongue",
        base="back wall of the port recess",
        c="photo",
        src="END",
        tol=0.2,
        solids=[
            dict(
                xy=TRAP(7.64, 6.5, 3.8, 0.9),
                holes=[TRAP(6.94, 5.85, 3.1, 0.75)],
                h=5.2,
                at=[0, 0, -5.0],
                colour="#c9cacc",
                metal=True,
            ),
            dict(xy=TRAP(7.0, 5.9, 3.15, 0.75), h=0.4, at=[0, 0, -5.0], colour="#0a0a0b"),
            dict(box=[4.6, 1.1, 4.0], r=0.1, at=[0, -0.55, -4.6], colour="#141416"),
            *[dict(box=[0.35, 0.12, 3.6], at=[-1.6 + 0.8 * i, 0.06, -4.5], colour="#c8a24a", metal=True) for i in range(5)],
        ],
    ),
    material="steel, tin or nickel plated; black plastic inside",
    colour="#c9cacc",
    finish="bright metal rim, dark inside",
    detail=["Standard mini-B socket, wide side up."],
    mount="behind the back wall of the port recess, level with it",
    refs=[
        ("END", "straight on, contacts to be seen"),
        ("END2", "from below"),
        ("UNDER5", "from below, closer"),
        ("SPEC", "named as mini USB"),
    ],
    build=["Shell 7.64 x 3.8 with cut lower corners, 0.35 thick, black inside, tongue with five gold contacts."],
    standard="usb-mini-b-receptacle",
    unknown=["depth of the socket"],
)
STAD = lambda w, h, n=8: [
    [
        round((w / 2 - h / 2) + h / 2 * math.cos(math.radians(-90 + 180 * i / n)), 3),
        round(h / 2 * math.sin(math.radians(-90 + 180 * i / n)), 3),
    ]
    for i in range(n + 1)
] + [
    [
        round(-(w / 2 - h / 2) + h / 2 * math.cos(math.radians(90 + 180 * i / n)), 3),
        round(h / 2 * math.sin(math.radians(90 + 180 * i / n)), 3),
    ]
    for i in range(n + 1)
]
SLIDE = 1.75  # the knob stands at the rear end of its slot on the photos
P.part(
    "power_switch",
    "Power switch, sliding",
    "switch",
    dict(
        w=photo(11.2, "END+UNDER5", "slot, front to rear", 0.3),
        hgt=photo(5.4, "END+UNDER5", "slot height", 0.3),
        protrude=drw(1.5, "BOTD", "ribbed knob out of the back wall", 0.2),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(
        knob_w=drw(7.7, "BOTD+END", "sliding knob, round ends", 0.3),
        knob_h=photo(5.0, "END", "sliding knob", 0.3),
        ribs=photo(5, "END", "upright round ribs on the knob", 0),
        rib_pitch=photo(1.1, "END", "from rib to rib", 0.2),
        travel=photo(3.5, "END+UNDER5", "slot less knob", 0.4),
    ),
    profile=dict(
        kind="ribbed knob with round ends in a slot with round ends",
        base="back wall of the port recess",
        c="photo",
        src="END",
        tol=0.3,
        solids=[
            dict(xy=STAD(11.2, 5.4), h=0.2, at=[0, 0, -1.4], colour="#060607"),
            dict(xy=STAD(7.7, 5.0), h=2.4, at=[SLIDE, 0, -1.3]),
            *[
                dict(
                    cyl=[0.8, 4.2 if abs(i) < 2 else 3.4],
                    at=[round(SLIDE + 1.1 * i, 3), 2.1 if abs(i) < 2 else 1.7, 1.1],
                    axis=[0, -1, 0],
                )
                for i in (-2, -1, 0, 1, 2)
            ],
        ],
    ),
    material="plastic (est)",
    colour="#1a1a1d",
    finish="satin black",
    detail=["Five upright ribs give grip.", "No word is printed beside it."],
    motion=dict(
        kind="slide", axis="along the end wall, front to rear", travel_mm=photo(3.5, "END+UNDER5", "slot less knob", 0.4)
    ),
    mount="in the back wall of the port recess, nearest to the hooks",
    refs=[
        ("END", "straight on"),
        ("END2", "from below"),
        ("UNDER5", "from below, closer"),
        ("BOTD", "knob from below"),
        ("GUIDE", "what it does"),
    ],
    build=[
        "Dark slot 11.2 x 5.4 with round ends, 1.4 deep.",
        "Knob 7.7 x 5.0 with round ends and five round ribs, 1.5 proud, at one end of the slot.",
    ],
    unknown=["which end is ON"],
)

# ---- loose pieces in the box (not shown on the assembled unit)
P.source(
    "TRAY",
    "audiofanzine_numark-orbit-6566632.jpg",
    title="Used unit in its plastic tray with receiver and short cable",
    tag="photo",
    tol=1.0,
)
P.part(
    "receiver",
    "Wireless receiver, USB stick",
    "other",
    dict(
        w=photo(57.4, "BOX+DONGLE_S", "with its plug", 1.0),
        d=photo(20.8, "BOX+DONGLE_S", "body", 0.6),
        h=photo(9.4, "DONGLE_S+BOX", "body, solved on the plug of known size", 0.6),
    ),
    look=dict(type="usb_stick"),
    dims=dict(
        body_l=photo(46.2, "BOX+DONGLE_S", "body without plug", 0.8),
        corner_r=photo(4.0, "BOX+DONGLE", "corners seen from above", 0.8),
        joint_above_foot=photo(4.6, "DONGLE_S", "line between its two halves", 0.4),
        edge_r=photo(0.8, "DONGLE_S+DONGLE", "rounding of the upper edge", 0.3),
        plug_w=pub(12.0, "std:usb_a_plug", "USB-A plug", 0.1),
        plug_h=pub(4.5, "std:usb_a_plug", "USB-A plug", 0.1),
        plug_out=photo(11.2, "BOX+DONGLE_S", "metal shell out of the body", 0.6),
        plug_above_foot=photo(3.0, "DONGLE_S", "lower side of the shell", 0.4),
        maker_sign_zone=photo(
            11.0, "DONGLE+DONGLE_S", "raised sign in a sunk field, 11 x 10 mm, 4 mm from the plug end: leave it blank", 1.0
        ),
    ),
    profile=dict(
        kind="flat box of two halves with rounded corners, USB-A plug at one end",
        base="its underside",
        c="photo",
        src="DONGLE_S",
        tol=0.6,
        solids=[
            dict(inset=[[0.6, 0], [0.1, 0.5], [0, 1.0], [0, 4.5]], w=46.2, d=20.8, r=4.0, at=[5.6, 0, 0]),
            dict(inset=[[0.35, 4.45], [0.35, 4.75]], w=46.2, d=20.8, r=4.0, at=[5.6, 0, 0], colour="#030303"),
            dict(inset=[[0, 4.7], [0, 8.6], [0.25, 9.15], [0.8, 9.4]], w=46.2, d=20.8, r=4.0, at=[5.6, 0, 0]),
            dict(box=[13.2, 12.0, 4.5], r=0.4, at=[-22.1, 0, 3.0], colour="#cfcdc6", metal=True),
            dict(box=[14.0, 11.4, 3.9], r=0.2, at=[-22.4, 0, 3.3], cut=True),
            dict(box=[10.6, 11.3, 1.9], at=[-22.6, 0, 3.35], colour="#17171a"),
        ],
    ),
    material="plastic; steel plug",
    colour="#0c0c0e",
    finish="gloss black like piano lacquer, shows finger marks; bright metal plug",
    detail=[
        "Two square holes in the wide side of the plug, as on every USB-A plug.",
        "A maker's sign is moulded in a sunk field near the plug: leave it blank.",
    ],
    refs=[
        ("DONGLE_S", "on its own, three-quarter view"),
        ("DONGLE", "plugged into a laptop, from above"),
        ("BOX", "from above beside the unit"),
        ("SPEC", "2.4 GHz receiver, about 30 m"),
    ],
    build=[
        "Two rounded boxes with a fine dark line between them, upper edge rounded by 0.8 mm.",
        "Add the plug 12 x 4.5, 11.2 mm out.",
    ],
    unknown=["whether a light shows through the case"],
)
P.part(
    "usb_cable",
    "Mini USB cable",
    "cable",
    dict(
        w=photo(236.0, "BOX", "as it lies bundled in the box picture", 8),
        d=photo(58.0, "BOX", "bundled", 8),
        h=est(14.0, "three layers of cable", 5),
    ),
    look=dict(type="cable"),
    dims=dict(
        cable_dia=photo(4.6, "BOX", "black round cable", 0.4),
        length=est(1400, "six strands of about 200 mm are bundled in the box picture, plus the ends", 300),
        a_plug_body_l=photo(23.5, "BOX", "grip of the USB-A plug", 1.0),
        a_plug_body_w=photo(14.7, "BOX", "grip of the USB-A plug", 1.0),
        mini_plug_body_l=photo(21.9, "BOX", "grip of the mini plug", 1.0),
        mini_plug_body_w=photo(10.0, "BOX", "grip of the mini plug", 0.8),
        mini_shell_l=photo(11.3, "BOX", "metal end", 0.8),
        relief_l=photo(7.6, "BOX", "ribbed end at both plugs", 1.0),
    ),
    profile=dict(
        kind="round cable laid in loops, two plugs",
        base="the table",
        c="photo",
        src="BOX",
        tol=3,
        solids=[
            dict(
                path=[
                    [98, 22, 5],
                    [40, 16, 5],
                    [-40, 20, 5],
                    [-100, 22, 4],
                    [-114, 10, 3],
                    [-104, -8, 2.5],
                    [-60, -14, 2.5],
                    [0, -4, 2.5],
                    [60, 6, 2.5],
                    [92, 4, 2.5],
                    [96, -10, 2.5],
                    [60, -16, 2.5],
                    [0, 2, 7],
                    [-60, 10, 7],
                    [-92, 4, 7],
                    [-88, -14, 7],
                    [-40, -18, 6],
                    [20, -10, 6],
                    [70, -28, 4],
                    [104, -26, 2.5],
                    [112, -4, 3],
                    [100, 6, 4],
                    [96, 6, 5],
                ],
                dia=4.6,
            ),
            dict(box=[23.5, 14.7, 8.0], r=2.0, bevel=1.0, at=[110, 22, 1]),
            dict(box=[12.0, 12.0, 4.5], r=0.3, at=[127.7, 22, 2.75], colour="#cfcdc6", metal=True),
            dict(box=[21.9, 10.0, 7.5], r=1.0, bevel=0.6, at=[107, 6, 1.2]),
            dict(box=[11.3, 6.8, 3.0], r=0.4, at=[123.6, 6, 3.4], colour="#cfcdc6", metal=True),
        ],
    ),
    material="PVC jacket; steel plug ends",
    colour="#121214",
    finish="satin black",
    detail=[
        "Held by a black wire tie when new.",
        "Another owner's cable (picture CABLE) has a ferrite core 26 mm long near the mini plug; the one in the box picture has none.",
    ],
    refs=[
        ("BOX", "new cable beside the unit"),
        ("CABLE", "cable beside a used unit, plugs from close by"),
        ("BOX_LIST", "listed as a mini USB cable"),
    ],
    build=["Only needed for a picture of the whole box: a tube of 4.6 mm along a loose loop with both plugs."],
    unknown=["exact length"],
)
P.part(
    "usb_extension",
    "Short USB extension lead for the receiver",
    "cable",
    dict(
        w=photo(66.0, "BOX", "as it lies in the box picture, plug to socket", 3),
        d=photo(58.0, "BOX", "the same", 3),
        h=est(8.0, "thickness of a usual USB-A grip", 1.0),
    ),
    look=dict(type="cable"),
    dims=dict(
        cable_dia=photo(3.4, "BOX", "thin round cable", 0.5),
        free_length=photo(41.3, "BOX", "cable between the two grips", 3),
        plug_grip_l=photo(31.9, "BOX", "grip of the plug with its ribbed end", 1.5),
        socket_grip_l=photo(34.9, "BOX", "grip of the socket with its ribbed end", 1.5),
        grip_w=photo(14.0, "BOX", "both grips", 1.5),
        shell_out=photo(10.4, "BOX", "metal plug out of its grip", 0.8),
    ),
    profile=dict(
        kind="short bent cable with a USB-A plug and a USB-A socket",
        base="the table",
        c="photo",
        src="BOX",
        tol=2,
        solids=[
            dict(path=[[-16, 4, 4], [-13, -6, 4], [-7, -13, 4], [0, -16, 4], [7, -13, 4], [13, -6, 4], [16, 4, 4]], dia=3.4),
            dict(box=[14.0, 31.9, 8.0], r=2.0, bevel=0.8, at=[-22.5, 18, 0], turn=24),
            dict(box=[12.0, 10.4, 4.5], r=0.3, at=[-31.0, 37.4, 1.75], turn=24, colour="#cfcdc6", metal=True),
            dict(box=[14.0, 34.9, 8.0], r=2.0, bevel=0.8, at=[23.4, 20, 0], turn=-22),
            dict(box=[13.2, 9.8, 5.8], r=0.4, at=[31.8, 40.8, 1.1], turn=-22, colour="#cfcdc6", metal=True),
        ],
    ),
    material="PVC; steel ends",
    colour="#121214",
    finish="satin black",
    detail=["It lets the receiver hang away from the computer."],
    refs=[("BOX", "beside the unit"), ("TRAY", "its socket end in the plastic tray")],
    build=["Only needed for a picture of the whole box."],
    unknown=["it is not named in the manual"],
)
P.part(
    "strap",
    "Hook-and-loop strap",
    "strip",
    dict(
        w=photo(190.0, "BOX", "folded once, as it lies in the box picture", 4),
        d=photo(25.0, "BOX", "24.4 at one end, 28.8 where two layers lie side by side", 1.0),
        h=est(7.0, "two layers of 2 mm and the fold", 2.0),
    ),
    look=dict(type="strap"),
    dims=dict(
        length=photo(385.0, "BOX", "twice the folded length and the bend", 15),
        thickness=est(2.0, "usual woven hook-and-loop band", 0.5),
        slot_it_fits=drw(29.16, "BOTD", "slot of the buckle", 0.15),
    ),
    profile=dict(
        kind="flat band folded once",
        base="the table",
        c="photo",
        src="BOX",
        tol=3,
        solids=[
            dict(side=[[-12.5, 0], [12.5, 0], [12.5, 2.0], [-12.5, 2.0]], w=184, at=[-3, 0, 0]),
            dict(side=[[-12.5, 5.0], [12.5, 5.0], [12.5, 7.0], [-12.5, 7.0]], w=184, at=[-3, 0, 0]),
            dict(
                rz=[[1.5, -12.5], [3.5, -12.5], [3.5, 12.5], [1.5, 12.5], [1.5, -12.5]],
                at=[89, 0, 3.5],
                axis=[0, 1, 0],
                within=dict(box=[20, 40, 20], at=[99, 0, -5]),
            ),
        ],
    ),
    material="woven nylon with hooks on one end and loops on the other (est)",
    colour="#101113",
    finish="matt black, fibrous edges, two fine seams along the edges",
    detail=["It runs through both slots of the buckle and round the hand or the wrist."],
    mount="threaded through the buckle",
    refs=[("STRAP_S", "on its own"), ("BOX", "folded, beside the unit"), ("MOUNT3", "in the slots of the buckle")],
    build=["For a unit in use: a band 25 x 2 mm in a loop through both slots, about 385 mm long."],
    unknown=["exact length"],
)
P.spare(
    ["strap"],
    "30080003-N",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/379579/111899/velcro-strap-orbit-2__99111.1544686531.jpg",
    "https://instrumentalparts.com/velcro-strap-orbit/",
    "the strap on its own",
)
P.spare(
    ["receiver"],
    "DR001513",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/376371/111002/numark-orbit-usb-dongle-transmitter-3__37491.1544686074.jpg",
    "https://instrumentalparts.com/numark-orbit-usb-dongle-transmitter/",
    "the receiver on its own, three-quarter view",
)
P.part(
    "pouch",
    "Storage pouch",
    "other",
    dict(
        w=photo(182.0, "BOX", "as it lies in the box picture, partly folded", 6),
        d=photo(117.0, "BOX", "the same", 6),
        h=est(5.0, "two layers of cloth, folded once", 3),
    ),
    look=dict(type="pouch"),
    dims=dict(cord_knot=photo(9.0, "BOX", "knots of the draw cord at both ends of the opening", 2)),
    profile=dict(
        kind="flat cloth bag",
        base="the table",
        c="photo",
        src="BOX",
        tol=6,
        solids=[dict(box=[182, 117, 5], r=5, bevel=1.5), dict(ball=9, at=[88, 62, -1]), dict(ball=9, at=[-85, 62, -1])],
    ),
    material="black non-woven cloth (est)",
    colour="#141416",
    finish="matt, fine cloth grain, soft folds",
    detail=["Closed with a draw cord, one knot at each end."],
    refs=[("BOX", "beside the unit"), ("PRODUCT", "named on the product page")],
    build=["Only needed for a picture of the whole box: a flat dark cloth bag with a draw cord."],
    unknown=["its full size when unfolded"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("bottom_case", "bottom_case", CX, CY, FOOT)
P.place("top_case", "top_case", CX, CY, Z(TB), parent="bottom_case")
P.place("light_ring", "light_ring", CX, CY, Z(RING_TOP - 2.2), parent="top_case")
P.put(
    "wheel",
    "wheel",
    (drw(CX, "TOPD", "middle of all circles", 0.05), drw(CY, "TOPD", "middle of all circles", 0.05)),
    "wheel",
    "Wheel",
)
P.place("wheel_face", "wheel_face", CX, CY, Z(1.1), parent="wheel")
T = P.drawing("work/top181.json", "TOPD")
at = lambda x, y: (
    drw(round(x, 2), "TOPD", "middle of the drawn shape", 0.1),
    drw(round(y, 2), "TOPD", "middle of the drawn shape", 0.1),
)
ROWS = {"rear": ("corner", "mid"), "front": ("mid", "corner")}
k = 0
for row, (y_side, kind) in enumerate((("r", "corner"), ("r", "mid"), ("f", "mid"), ("f", "corner")), 1):
    for col, (n, x_side) in enumerate((("outer", "l"), ("inner", "l"), ("inner", "r"), ("outer", "r")), 1):
        part, x, y, rot = spots[f"{n}_{kind}_{y_side}{x_side}"]
        P.put(
            part,
            f"pad_{row}_{col}",
            at(x, y),
            "pads",
            f"Pad, row {row} from the rear, column {col} from the left",
            rot_deg=rot or None,
        )
for word, n, q in (("K1", "outer", "rl"), ("K2", "inner", "rl"), ("K3", "inner", "rr"), ("K4", "outer", "rr")):
    part, x, y, rot = spots[f"key_{n}_{q}"]
    P.put(part, f"key_{word.lower()}", at(x, y), "k_keys", f"Key {word}", label=word, rot_deg=rot or None)
for word, n, q in (("1", "outer", "fl"), ("2", "inner", "fl"), ("3", "inner", "fr"), ("4", "outer", "fr")):
    part, x, y, rot = spots[f"key_{n}_{q}"]
    P.put(part, f"bank_{word}", at(x, y), "pad_bank", f"Pad bank {word}", label=word, group_label="PAD BANK", rot_deg=rot or None)
SK_Z = photo(Z(-6.45), "UNDER5+END+MREAR", "middle of the key above the desk", 0.3)
P.put(
    "shoulder_key",
    "shoulder_left",
    (drw(30.54, "TOPD", "middle of the key", 0.15), SK_Z),
    "shoulder",
    "Left shoulder key: motion left and right",
    face="rear",
    face_y=round(CY - 46.26, 2),
)
P.put(
    "shoulder_key",
    "shoulder_right",
    (drw(150.46, "TOPD", "middle of the key", 0.15), SK_Z),
    "shoulder",
    "Right shoulder key: motion up and down",
    face="rear",
    face_y=round(CY - 46.26, 2),
    rot_deg=180,
)
HZ = photo(round(Z(-6.5) - 1.3, 2), "HOOKS+END", "lowest line of the wire above the desk", 0.3)
P.place(
    "hook",
    "hook_left",
    drw(32.5, "TOPD", "x 58 from the axis", 0.2),
    drw(round(CY + 46.26, 2), "TOPD", "front wall", 0.1),
    HZ,
    parent="bottom_case",
)
P.place(
    "hook",
    "hook_right",
    drw(148.5, "TOPD", "x 58 from the axis", 0.2),
    drw(round(CY + 46.26, 2), "TOPD", "front wall", 0.1),
    HZ,
    mirror=True,
    parent="bottom_case",
)
P.place(
    "rubber_strip",
    "strip_left",
    drw(round(CX + sx0, 2), "BOTD", "middle", 0.1),
    drw(CY, "BOTD", "middle", 0.1),
    0,
    parent="bottom_case",
)
P.place(
    "rubber_strip",
    "strip_right",
    drw(round(CX - sx0, 2), "BOTD", "middle", 0.1),
    drw(CY, "BOTD", "middle", 0.1),
    0,
    rot=180,
    parent="bottom_case",
)
P.place("tray_plate", "tray_plate", CX, CY, Z(FLOOR - 0.2), parent="bottom_case")
P.place(
    "code_label",
    "code_label",
    photo(48.65, "MOUNT2+MOUNT1", "middle", 0.4),
    photo(CY, "MOUNT2", "middle", 0.5),
    Z(SIDE_FLOOR - 0.1),
    parent="bottom_case",
)
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)), 1):
    P.place(
        "case_screw",
        f"case_screw_{i}",
        drw(CX + sx * 24.13, "BOTD", "middle of the well", 0.1),
        drw(round(CY + sy * 33.19, 2), "BOTD", "middle of the well", 0.1),
        est(Z(-10.1), "seat of the head deep in the well", 2.5),
        face="bottom",
        parent="bottom_case",
    )
P.place(
    "strap_boss", "strap_boss", CX, CY, photo(Z(-16.45), "MOUNT2+UNDER5", "its face above the desk", 0.3), parent="bottom_case"
)
P.place("thread_ring", "thread_ring", CX, CY, photo(Z(-16.45), "MOUNT2", "its rim above the desk", 0.4), parent="strap_boss")
P.place(
    "boss_screw",
    "boss_screw",
    CX,
    CY,
    photo(Z(-12.4), "MOUNT2", "dark floor of the cup above the desk", 0.8),
    face="bottom",
    parent="thread_ring",
)
P.place(
    "buckle",
    "buckle",
    CX,
    CY,
    photo(Z(-23.1), "UNDER5+MOUNT1", "outer face of the ears above the desk", 0.25),
    parent="strap_boss",
)
P.place(
    "strap_knob",
    "strap_knob",
    CX,
    CY,
    photo(Z(-21.15), "UNDER5+MOUNT1", "flat face above the desk", 0.25),
    parent="buckle",
    rot=7.5,
)
BACK = 162.4
P.put(
    "charge_led",
    "charge_led",
    (photo(round(CY - 17.45, 2), "END+BOTD", "middle", 0.2), photo(Z(-14.17), "END", "middle above the desk", 0.25)),
    "ports",
    "Charging light",
    face="right",
    face_x=BACK,
)
P.put(
    "usb_mini",
    "usb",
    (photo(round(CY - 4.94, 2), "END+BOTD", "middle", 0.2), photo(Z(-14.89), "END", "middle above the desk", 0.25)),
    "ports",
    "Mini USB socket",
    face="right",
    face_x=BACK,
)
P.put(
    "power_switch",
    "power",
    (photo(round(CY + 12.18, 2), "END+UNDER5", "middle of the slot", 0.3), photo(Z(-14.1), "END", "middle above the desk", 0.3)),
    "ports",
    "Power switch",
    face="right",
    face_x=BACK,
)
for i, (part, y) in enumerate((("receiver", 10), ("usb_extension", 60), ("strap", 130), ("usb_cable", 190), ("pouch", 300))):
    P.place(part, part, 330, y, 0, shown=False, note="loose piece in the box")

# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
WHITE, SIGN, BLACK = "#e6e8ec", "#cfd8dc", "#121214"
SQUARE = {
    "key_k1": "F1172",
    "key_k2": "F1171",
    "key_k3": "F1169",
    "key_k4": "F1170",
    "bank_1": "F1174",
    "bank_2": "F1173",
    "bank_3": "F1175",
    "bank_4": "F1176",
}
for id, f in SQUARE.items():
    q = T[f]
    P.print(
        "printed_icon",
        [q.x0, q.y0, q.x1, q.y1],
        "TOPD",
        icon="black field with the sign left clear",
        outline=[[round(x, 2), round(y, 2)] for x, y in q.pts[:: max(1, len(q.pts) // 28)]],
        on=id,
        color=BLACK,
    )
for id, word, deg in (
    ("key_k1", "K1", -24.3),
    ("key_k2", "K2", -8.5),
    ("key_k3", "K3", 8.5),
    ("key_k4", "K4", 24.3),
    ("bank_1", "1", 204.2),
    ("bank_2", "2", 188.5),
    ("bank_3", "3", 171.5),
    ("bank_4", "4", 155.8),
):
    r, tall = 44.85, 3.0
    half = (2.45 if len(word) == 2 else 0.95) / r * 57.3
    x, y = CX + pol(r, deg)[0], CY + pol(r, deg)[1]
    kind = (
        dict(r_mm=r - tall / 2, from_deg=round(deg - half, 2), to_deg=round(deg + half, 2))
        if len(word) == 2
        else dict(r_mm=r + tall / 2, from_deg=round(deg + half, 2), to_deg=round(deg - half, 2), reads="from outside")
    )
    P.print(
        "printed_arc_text",
        [round(x - 2.6, 2), round(y - 1.7, 2), round(x + 2.6, 2), round(y + 1.7, 2)],
        "HOOKS",
        text=word,
        centre=[CX, CY],
        size_mm=tall,
        on=id,
        color=SIGN,
        **kind,
    )
for id, a0, a1 in (("K1", -28.1, -19.65), ("K2", -11.5, -4.2), ("K3", 4.2, 11.5), ("K4", 19.65, 28.1)):
    for r in (39.40, 38.35):
        L = arc(r, a0, a1, 8)
        P.print(
            "printed_path",
            [
                round(CX + min(q[0] for q in L), 2),
                round(CY + min(q[1] for q in L), 2),
                round(CX + max(q[0] for q in L), 2),
                round(CY + max(q[1] for q in L), 2),
            ],
            "HOOKS",
            points=[[round(CX + x, 3), round(CY + y, 3)] for x, y in L],
            line_mm=0.4,
            color=WHITE,
            level=0.05,
        )


def inside(x, y, L):
    hit = False
    for (x0, y0), (x1, y1) in zip(L, L[1:] + L[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            hit = not hit
    return hit


for r in (42.59, 43.60, 44.60, 45.61):  # four lines that join the bank keys and the inner corner pads; they stop at every opening
    run = []
    for i in range(0, 1101):
        a = 125 + i / 10
        free = 136.5 < a < 223.5 and not any(inside(*pol(r, a), L) for L in open_.values())
        if free:
            run.append(a)
        if run and (not free or i == 1100):
            if run[-1] - run[0] > 0.6:
                L = arc(r, run[0], run[-1], 6)
                P.print(
                    "printed_path",
                    [
                        round(CX + min(q[0] for q in L), 2),
                        round(CY + min(q[1] for q in L), 2),
                        round(CX + max(q[0] for q in L), 2),
                        round(CY + max(q[1] for q in L), 2),
                    ],
                    "HOOKS+TOPD",
                    points=[[round(CX + x, 3), round(CY + y, 3)] for x, y in L],
                    line_mm=0.4,
                    color=WHITE,
                    level=0.05,
                )
            run = []
P.text("PAD BANK", [83.6, 106.42, 97.0, 108.92], src="HOOKS", color=WHITE, level=0.05)
P.brand([28.2, 13.42, 53.6, 18.02], "HOOKS", "maker's word mark, white, 25.4 mm wide and 4.6 high")
P.brand([132.4, 14.02, 148.3, 18.42], "HOOKS", "product word mark, white, 15.9 mm wide and 4.4 high")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
for key in ("HOOKS", "BOX", "END", "UNDER5", "UNDER4", "MOUNT1", "MOUNT2", "MTOP"):
    if os.path.exists(f"{P.raw}/work/cam-{key.lower()}.json"):
        P.camera_file(key, f"work/cam-{key.lower()}.json")
P.gaps = [
    "left: no picture of the left end was found. Looked for pictures on numark.com, bonedo.de, djworx.com, digitaldjtips.com, delamar.de, amazona.de, audiofanzine.com, musicradar.com, djtechtools.com, reverb.com, djresource.eu, long-mcquade.com, bajaao.com, manualslib.com and by picture search. The drawings of the manual and the pictures from the front left show a plain, closed end, the mirror image of the right one without the port recess.",
    "inside: no picture of the open unit was found. Not known: circuit board, battery (lithium-ion, size not stated), walls, how pads and keys are carried.",
    "FCC filing: fccid.io, device.report and apps.fcc.gov turned the reader away, so the inside and outside photos with a ruler could not be used. inMusic files under the codes Y4O and others; the grantee's list was not opened.",
    "Prints: the manual drawing shows the two word marks 2 to 3 mm away from their real places and three short lines at every K key. The sold unit has two lines; the packet has the real places, read on the HOOKS picture (0.04 mm).",
    "Hooks: the drawing shows a wire of 3.0 mm, the photos 2.35 to 2.75 mm. The packet takes 2.6 mm.",
    "Pad height: 2.7 to 3.2 mm on one photo, 3.5 to 3.8 mm on another; the packet takes 3.4 mm.",
    "Wheel rim: 3.6 mm over the top face on the maker's pictures, 4.1 on the photo of the right end.",
    "Published height: 27 mm in the manual, 0.9 in (22.9 mm) on the product page. Measured: 23.85 to the flat top, 27.3 to the pads.",
    "Published weight: 0.65 lb in the manual, 11.2 oz (0.70 lb) on the product page.",
    "Not measurable: thickness of the walls, depth of the screw wells, screw heads, thickness of the gloss plate, depth of the pockets in the strap knob, colour of the charging light.",
    "Lanyard: the hooks are made for one, but none is in the box; the manual and the box picture list none.",
    "The maker's word marks on the top, under the case and on the receiver are kept as blank zones.",
]
P.brief = dict(
    summary="A flat matt black hand-held case, 181 x 110.6 mm and 24 mm thick, shaped like a disc between two grips with round ends, with 16 milky pads in four curved columns, a 64 mm wheel with a black spun metal disc in a glowing ring, eight small keys on arcs above and below the wheel, two chrome shoulder keys at the rear, two wire hooks at the front and a strap mount in a tray underneath.",
    start_from="No measured device shares its shapes: build it from the turned profiles in top_case and bottom_case. Everything is a circle round the wheel axis (x 90.5, y 55.32).",
    new_shapes=[
        "Case halves: one end profile turned round the wheel axis, cut by two straight walls, with an upright disc in the middle (words rz within side, then rz).",
        "Tray under the case with 45 degree walls and soft shoulders.",
        "Buckle plate with ears that are bent down, and its fluted knob.",
        "Pads and keys whose long sides are circles round the wheel axis.",
    ],
)
P.play = [
    "Pads: play notes or start samples and effects; light up in the colour set in the editor.",
    "PAD BANK 1 to 4: choose one of four sets of 16 pads; the chosen key is lit red.",
    "K1 to K4: choose what the wheel controls; the chosen key is lit red.",
    "Wheel: endless, controls the value chosen with K1 to K4; its ring glows blue.",
    "Shoulder keys: hold the left one and tilt the unit left and right, hold the right one and tilt it up and down.",
    "Power switch, charging light and mini USB: in the right end.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
