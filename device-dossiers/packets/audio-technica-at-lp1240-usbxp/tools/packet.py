"""AT-LP1240-USB XP packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

P = Packet("audio-technica-at-lp1240-usbxp", raw=os.environ.get("RAW", "/home/user/raw/audio-technica-at-lp1240-usbxp"), kit=KIT)
M = "manual/at_lp1240_usb_um_169502080_3l_v1_web_180109.pdf"
P.source("TOPD", M, page=5, title="User manual (XP edition 2018) p.5: true-to-scale top view, vector", tag="drw", tol=0.2)
P.source("REARD", M, page=5, title="User manual p.5: true-to-scale rear view, vector", tag="drw", tol=0.2)
P.source("ACC", M, page=4, title="User manual p.4: accessories and names of the pieces")
P.source("FRONTD", M, page=7, title="User manual p.7: true-to-scale front view, vector", tag="drw", tol=0.2)
P.source(
    "SHELLD", M, page=7, title="User manual p.7: headshell, cartridge and lock ring from the side, vector", tag="drw", tol=0.3
)
P.source("SIDED", M, page=8, title="User manual p.8: true-to-scale view from the right, vector", tag="drw", tol=0.2)
P.source("LIDD", M, page=8, title="User manual p.8: front view with the dust cover on, vector", tag="drw", tol=0.3)
P.source("SPEC", M, page=15, title="User manual p.15: specifications")
P.source("MAN1", "manual/AT-LP1240USB_Manual_Eng.pdf", title="User manual of the first AT-LP1240-USB (gloss black)")
P.source(
    "HERO",
    "chucklevins_358240ef-2513-4d81-b594-69da927318d7.jpg",
    title="Maker picture, XP from the front left and above, 3800 px",
)
P.source(
    "COVER", "chucklevins_4acba0b3-5f01-4bab-86c1-bd93ad01fcf0.jpg", title="Maker picture, XP with the dust cover on, 3800 px"
)
P.source("HERO2", "djbooth_at_lp1240_usb_xp_1_sq.jpg", title="Maker picture, XP, second copy, 2713 px")
P.source("GLOSS", "djworx_at_lp1240_usb.jpg", title="Maker picture, first gloss version, 1732 px")
P.source("GLOSSC", "positive-feedback_at_lo_res.jpg", title="Maker picture, gloss version with cover, 2958 px")
P.source("ARMCU", "positive-feedback_IMG_0943.jpg", title="Real photo: tonearm base from above, 1280 px")
P.source("ARMCU2", "futurecdn_PtGULfZBa5PgE7Kx6jLJpn.jpg", title="Real close-up: tonearm base")
P.source("POWCU", "futurecdn_8BAo97wUJnftaxFJyDV8Bh.jpg", title="Real close-up: power knob, START/STOP, 33, 45")
P.source("SHELLCU", "futurecdn_Nycek7XDo5C8s6AUwSG8N5.jpg", title="Real close-up: headshell, start and brake knobs, pitch slider")
P.source("TOPP", "positive-feedback_IMG_0948.jpg", title="Real photo: whole unit almost from above")
P.source("USE", "righttechadvice_audio-technica-at-lp1240-usbxp-review.jpg", title="Real photo: XP on a table, seen low")
P.source("USE2", "righttechadvice_audio-technica-at-lp1240-usbxp-photo-1.jpg", title="Real photo: XP in use, blue lamp lit")
P.source(
    "HS1",
    "avlgear_1-ath-aths1_76a8a727-c34d-46b3-9c9b-7d9815bc0423.jpg",
    title="Spare headshell AT-HS1 with wires, screws and plug",
)
P.source("HS2", "avlgear_2-ath-aths1_16dc1570-669c-49ab-939a-fa34d8f18c89.jpg", title="Spare headshell AT-HS1, second view")
P.source(
    "LAMP",
    "avlgear_1-audio-technica-svp-704-dj5500-4329_1704bcd6-b890-43ac-b456-af427da5542d.jpg",
    title="Spare target light, black, with its RCA plug",
)
P.source("LIDSP", "avlgear_0517eb7e-d465-4b4b-a3cf-9a0f116cc982.jpg", title="Spare dust cover alone")
P.source("STANTON", "digitaldjtips_Stanton-ST.150-M2-.jpg", title="Sister model Stanton ST.150 M2: same feet and arm family")
P.source(
    "PAGE",
    url="https://www.audio-technica.com/en-us/at-lp1240-usb",
    title="Maker product page (closed for our tool)",
    kind="page",
)

T, F, R, S = (
    P.drawing("work/top.json", "TOPD"),
    P.drawing("work/front.json", "FRONTD"),
    P.drawing("work/rear.json", "REARD"),
    P.drawing("work/side.json", "SIDED"),
)
tv = lambda v, how=None, tol=0.2: drw(v, "TOPD", how, tol)
fv = lambda v, how=None, tol=0.2: drw(v, "FRONTD", how, tol)
rv = lambda v, how=None, tol=0.2: drw(v, "REARD", how, tol)
sv = lambda v, how=None, tol=0.2: drw(v, "SIDED", how, tol)
hv = lambda v, how="solved camera of the 3800 px picture", tol=0.4: photo(v, "HERO", how, tol)
sind, cosd = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a))
r2 = lambda v: round(float(v), 3)
circle = lambda x, y, r, n=36: [
    [r2(x + r * math.cos(2 * math.pi * i / n)), r2(y + r * math.sin(2 * math.pi * i / n))] for i in range(n)
]

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(450, "SPEC"), tv(353.35, "outline of the top view at a width of 450; published 353")
H = fv(89.51, "flat top face in the front, rear and side view; the three agree within 0.06")
MX, MY = 225.0, 176.675
CX, CY = tv(179.94, "platter circles", 0.1), tv(175.43, "platter circles", 0.1)
PX, PY, AX = (
    tv(377.71, "pivot circles", 0.1),
    tv(90.32, "pivot circles", 0.1),
    sv(125.4, "middle of the arm body and of the weight"),
)
FEET = [
    (tv(40.5, "middle of the foot block in the front view and centre of the corner"), tv(40.5)),
    (tv(409.5), tv(40.5)),
    (tv(40.5), tv(312.85)),
    (tv(409.5), tv(312.85)),
]
P.identity = dict(
    brand="Audio-Technica",
    model="AT-LP1240-USB XP",
    maker="Audio-Technica",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=est(2018, "date of the XP edition of the manual, January 2018", 1),
    status="discontinued (est)",
    naming='Show as "in the style of a direct drive DJ turntable"; never as the maker\'s product.',
    colours=["matt black (XP)", "gloss black (first AT-LP1240-USB, same body, larger word on the mat)"],
)
P.body(
    W,
    D,
    H,
    fv(21.5, "underside of the round corner blocks"),
    corner_r=tv(40.5),
    published=dict(
        width_mm=W,
        depth_mm=pub(353, "SPEC"),
        height_mm=pub(166.5, "SPEC", "with the dust cover"),
        weight_kg=pub(12.5, "SPEC"),
        older_list="352 x 157 mm in the order list does not agree with the maker; the maker's numbers are used",
    ),
    measured=dict(
        overall_height_mm=sv(147.2, "screw on top of the arm bracket"),
        seam_mm=fv(70.5, "line between top case and lower case"),
        edge_radius_mm=fv(5.5, "soft edge of 5.8 across and 5.0 down"),
        belly_mm=fv(26.5),
        lowest_box_mm=fv(15.5),
    ),
    feet=dict(
        count=4,
        dia_mm=68.0,
        centres_mm=[dict(x=float(a), y=float(b)) for a, b in FEET],
        diameter_mm=68.0,
        shape="wide metal ring under a round corner block, rubber pad",
    ),
    engine=dict(
        body_color="#1c1d1f",
        face_color="#1c1d1f",
        top_color="#1c1d1f",
        legend_color="#a8a8a6",
        legend_dim_color="#8c8c8a",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top case",
        material="ABS (est)",
        finish="matt black soft-touch look; gloss on the first version",
        color="#1c1d1f",
        src="HERO",
    ),
    dict(part="lower case", material="moulded resin (est)", finish="matt black", color="#17181a", src="HERO"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned rim and shoulder, black cone with raised bright dots",
        color="#b4b5b7",
        src="HERO",
    ),
    dict(part="arm base and bracket", material="die-cast metal", finish="satin silver paint", color="#a4a6a9", src="ARMCU"),
]
P.specs = dict(
    drive="direct drive, 16-pole 3-phase brushless DC motor",
    speeds="33 1/3, 45, 78 rpm",
    pitch_range_pct="+-10, +-20, +-50",
    starting_torque="more than 4.5 kgf cm",
    wow_flutter="below 0.1 % WRMS",
    signal_to_noise="above 55 dB",
    platter_mm=332,
    tonearm="static balance, S-shaped",
    effective_length_mm=230,
    overhang_mm=15,
    tracking_error="below 3 degrees",
    stylus_pressure="0 to 4 g",
    anti_skate="0 to 3 g",
    arm_height_range_mm=6,
    start_brake_time_s="0.2 to 6.0",
    cartridge="AT-XP5 on AT-HS1 headshell",
    power="13 W",
    usb="type B",
    weight_kg=12.5,
)
P.io = [
    dict(panel="rear", what="IEC C14 power inlet", count=1),
    dict(panel="rear", what="RCA socket R and L", count=2),
    dict(panel="rear", what="GND screw", count=1),
    dict(panel="rear", what="PHONO/LINE switch", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="top", what="RCA jack for the target light", count=1),
]
P.check("body depth at a drawn width of 450", 353.35, 353, "SPEC", 0.3)
P.check("platter diameter", 332.4, 332, "SPEC", 0.3)
P.check(
    "pivot to spindle: effective length less overhang", math.hypot(float(PX) - float(CX), float(PY) - float(CY)), 215, "SPEC", 0.3
)
P.check("top face above the desk, side view against front view", 89.55, 89.51, "SIDED", 0.2)
P.check("total height without cover, rear view (plus 0.06) against side view", 146.84, 147.25, "SIDED", 0.5)
P.check("strobe dots of the big row for 33 1/3 rpm under a 100 Hz lamp", 180, 100 * 60 / 33.3333, "TOPD", 0.1)
P.check("strobe row marked +7.2: 180 against 168 dots, speed in % of 100", 100 * 180 / 168, 107.2, "TOPD", 0.3)
P.check("strobe row marked +3.3: 180 against 174 dots", 100 * 180 / 174, 103.3, "TOPD", 0.3)
P.check("strobe row marked -3.3: 180 against 186 dots", 100 * 180 / 186, 96.7, "TOPD", 0.3)
P.check("distance of the two cartridge screws, half inch standard", 12.71, 12.7, "TOPD", 0.5)

P.check(
    "height with the dust cover on (drawn top 163.06): the drawing does not reach the published height", 163.06, 166.5, "SPEC", 1
)

# ---- case ----------------------------------------------------------------------------------------------------------------
EDGE = [[0, 0], [0, 14.09], [0.13, 15.24], [0.54, 16.38], [1.27, 17.42], [2.37, 18.28], [3.87, 18.86], [5.82, 19.06]]
P.part(
    "case",
    "Top case, edge",
    "chassis",
    dict(w=W, d=D, h=fv(19.06, "from 70.45 to 89.51")),
    dims=dict(
        corner_r=tv(40.5),
        edge_run=fv(5.82),
        edge_drop=fv(4.97),
        pocket_w=fv(438.36, "where the soft edge ends"),
        pocket_d=tv(341.71, "where the soft edge ends"),
        pocket_depth=est(3.0, "usual wall of a moulding", 1),
    ),
    profile=dict(
        kind="solids",
        base="70.45 above the desk",
        solids=[
            dict(inset=EDGE, w=450, d=353.35, r=40.5),
            dict(inset=[[0, 0], [0, 8]], w=438.36, d=341.71, r=34.68, at=[0, 0, 16.06], cut=True),
            dict(inset=[[0, 0], [0, 60]], w=430, d=333.3, r=30.5, at=[0, 0, -5], cut=True),
        ],
        c="drw",
        src="FRONTD",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="matt black",
    detail=[
        "Large 40.5 mm corners; vertical wall of 14 mm, then a soft edge that rolls 5.8 mm in and 5.0 mm down.",
        "Edge and flat top are ONE moulding without any groove: hide the joint between this piece and top_cover.",
        "A fine dark seam at 70.5 parts it from the lower case, which stands 0.57 further in there.",
        "The first version is the same in gloss black.",
    ],
    refs=[
        ("TOPD", "outline and corners"),
        ("FRONTD", "edge and seam"),
        ("SIDED", "the same from the end"),
        ("HERO", "soft edge, seam and matt paint"),
        ("GLOSS", "edge highlights on the gloss version"),
    ],
    build=[
        "Rounded box with the edge of the profile, 6 or more loops for the soft edge.",
        "Join it with top_cover into one skin and smooth over the joint.",
    ],
    unknown=["wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top case, flat face",
    "plate",
    dict(w=fv(438.36), d=tv(341.71), h=est(3.0, "usual wall of a moulding", 1)),
    dims=dict(corner_r=tv(34.68)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1c1d1f",
    finish="matt black, printing light warm grey",
    refs=[("TOPD", "every opening and print"), ("HERO", "paint and prints"), ("TOPP", "prints from above")],
    build=["Flat plate; cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
LOW = [
    [40, 31.5],
    [29.7, 38.5],
    [20.8, 42.0],
    [15.2, 45.0],
    [10.2, 48.7],
    [3.92, 52.2],
    [3.03, 54.99],
    [2.10, 58.55],
    [1.41, 61.79],
    [1.18, 63.27],
    [0.79, 66.57],
    [0.59, 69.46],
    [0.57, 70.45],
]
POD = [[0, 21.5], [30.89, 21.5], [32.69, 27.4], [34.38, 33.9], [35.56, 40.4], [36.4, 48.0], [36.58, 52.2], [0, 52.2]]
dn = lambda L: [[a, r2(b - 15.5)] for a, b in L]
AC = [
    [-134.0, 6],
    [-133.7, 15],
    [-132.6, 41.5],
    [-131.6, 43.3],
    [-129.6, 43.85],
    [-27.5, 43.85],
    [-25.5, 43.3],
    [-24.6, 41.5],
    [-23.5, 15],
    [-23.0, 6],
]
AU = [
    [9.6, 6],
    [10.2, 13],
    [11.7, 41.5],
    [12.7, 43.3],
    [14.7, 43.85],
    [121.0, 43.85],
    [123.0, 43.3],
    [124.0, 41.5],
    [125.3, 13],
    [126.0, 6],
]
RECESS = 18.0
P.part(
    "lower_case",
    "Lower case",
    "chassis",
    dict(w=fv(448.86, "0.57 inside the top case on each side"), d=tv(352.21), h=fv(54.95, "from 15.5 to 70.45")),
    dims=dict(
        corner_r=tv(39.9),
        waist_z=fv(52.2, "line where the round corner blocks begin"),
        waist_inset=fv(3.92),
        pod_dia_top=fv(73.16),
        pod_dia_bottom=fv(61.8),
        pod_bottom_z=fv(21.5),
        belly_z=fv(26.5),
        belly_x0=fv(79.0),
        belly_x1=fv(371.0),
        belly_y0=sv(75.35),
        belly_y1=sv(274.35),
        socket_block_z=rv(24.4),
        power_box_z=fv(15.5),
        power_box_x1=fv(124.0),
        power_box_y0=sv(103.35),
        power_box_y1=sv(190.35),
        power_box_x0=est(64.0, "its left end is hidden by the foot in the front view", 6),
        recess_top_z=rv(59.35),
        recess_depth=est(18.0, "no picture shows the rear from an angle; the sockets must stay inside the outline", 8),
        round_hole_x=rv(363.9),
        round_hole_dia=rv(13.7, "oval in the rear view, so a round hole in the slope"),
    ),
    profile=dict(
        kind="solids",
        base="15.5 above the desk",
        solids=[dict(inset=dn(LOW), w=450, d=353.35, r=40.5)]
        + [dict(rz=dn(POD), at=[a, b, 0]) for a in (-184.5, 184.5) for b in (-136.175, 136.175)]
        + [
            dict(inset=[[4.5, 0], [1.5, 0.8], [0, 3.5], [0, 7.5]], w=292, d=199, r=8, at=[0, -1.82, 11.0]),
            dict(inset=[[3.0, 0], [1.2, 1.0], [0.8, 4], [0, 14.1], [0, 30]], w=121.0, d=84.0, r=4, at=[-76.3, -122.7, 8.9]),
            dict(inset=[[3.0, 0], [1.2, 1.0], [0.8, 4], [0, 14.1], [0, 30]], w=130.8, d=84.0, r=4, at=[67.9, -122.7, 8.9]),
            dict(inset=[[11, 0], [6.0, 1.0], [2.5, 3.6], [0.8, 7.5], [0, 12]], w=60.0, d=87.0, r=12, at=[-131.0, -29.8, 0]),
            dict(pts=AC, d=30, at=[0, RECESS - 15 - 176.675, 0], cut=True),
            dict(pts=AU, d=30, at=[0, RECESS - 15 - 176.675, 0], cut=True),
            dict(
                side=[
                    [RECESS - 1 - 176.675, 8],
                    [RECESS - 1 - 176.675, 16.9],
                    [RECESS - 176.675, 16.9],
                    [RECESS + 7 - 176.675, 8],
                ],
                w=110.0,
                at=[-78.6, 0, 0],
                cut=True,
            ),
            dict(
                side=[
                    [RECESS - 1 - 176.675, 8],
                    [RECESS - 1 - 176.675, 16.9],
                    [RECESS - 176.675, 16.9],
                    [RECESS + 7 - 176.675, 8],
                ],
                w=115.6,
                at=[67.8, 0, 0],
                cut=True,
            ),
            dict(cyl=[13.7, 14], at=[138.9, -153.7, 18], cut=True),
        ],
        c="drw",
        src="FRONTD+REARD+SIDED",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="moulded resin (est)",
    colour="#17181a",
    finish="matt black",
    detail=[
        "It falls in a soft curve from the seam to a line at 52.2; below that line the four corners go on as round blocks that taper down to the feet, and between them the underside slopes up and in.",
        "In the middle a flat belly at 26.5, two socket blocks at the rear at 24.4, and left of the middle a deeper box for the power supply at 15.5.",
        "At the rear two bays with 2 mm corners hold the power inlet and the sockets; their panel is upright, below it a slope leads down to the bottom edge.",
        "Beside the right rear foot is one round hole in the slope.",
    ],
    refs=[
        ("FRONTD", "curve, blocks, belly, power box"),
        ("REARD", "both bays, slope and hole"),
        ("SIDED", "the same along the depth"),
        ("HERO", "round block over the front feet"),
        ("USE", "the slope between the feet"),
    ],
    build=[
        "Rounded box with the profile of the walls and the slope below.",
        "Four turned corner blocks.",
        "Belly, socket blocks and power box.",
        "Cut the two bays and the round hole.",
    ],
    unknown=["plan of the underside: no picture from below was found", "screws, vents and rating label", "depth of the two bays"],
)
P.part(
    "foot_neck",
    "Foot, neck",
    "foot",
    dict(dia=rv(47.4), h=rv(7.8, "from 13.7 to 21.5")),
    dims=dict(top_dia=rv(46.1)),
    profile=dict(kind="revolve", rz=[[0, 0], [23.7, 0], [23.05, 7.8], [0, 7.8]], c="drw", src="REARD", tol=0.2),
    look=dict(type="foot"),
    material="metal or plastic",
    colour="#1a1a1b",
    finish="black",
    refs=[("REARD", "outline"), ("SIDED", "outline from the side"), ("HERO", "dark gap over the ring")],
    build=["Revolve the profile."],
)
P.part(
    "foot",
    "Foot ring",
    "foot",
    dict(dia=rv(68.0), h=rv(12.2, "from 1.5 to 13.7")),
    dims=dict(edge_dia=rv(65.3), side_h=rv(8.0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [32.65, 0], [34.0, 2.1], [34.0, 10.1], [0, 10.1]], metal=True, colour="#c6c7c9"),
            dict(rz=[[0, 10.1], [34.0, 10.1], [32.65, 12.2], [0, 12.2]], colour="#0f0f10"),
        ],
        c="drw",
        src="REARD",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="aluminium",
    colour="#c6c7c9",
    finish="bright turned side; the top bevel is gloss black",
    detail=[
        "Bevel of 1.35 x 2.1 at the top and bottom.",
        "The feet turn to level the unit (manual p.7). The drawing shows them turned out by 7.8; in the maker's pictures they are turned right in, the ring then touches the corner block and the unit stands 7.8 lower.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, travel_mm=rv(7.8, "neck visible in the drawing, none in the picture")),
    refs=[
        ("REARD", "outline"),
        ("SIDED", "outline"),
        ("HERO", "bright ring with a black top"),
        ("USE", "the same in a room"),
        ("STANTON", "same foot in black"),
    ],
    build=["Revolve both profiles."],
    unknown=["thread and travel"],
)
P.part(
    "foot_pad",
    "Foot pad",
    "foot",
    dict(dia=rv(40.2), h=rv(1.5)),
    look=dict(type="foot"),
    material="rubber",
    colour="#1f1f20",
    finish="matt",
    refs=[("REARD", "pad under the ring"), ("FRONTD", "the same")],
    build=["Flat disc."],
)

# ---- rear wall -----------------------------------------------------------------------------------------------------------
P.part(
    "ac_panel",
    "Panel of the power inlet",
    "plate",
    dict(w=rv(108.6), d=rv(26.95, "height, from 32.4 to 59.35"), h=est(1.5, "usual wall", 0.5)),
    dims=dict(corner_r=rv(2.5, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-54.2, -11.5],
                    [-53.2, -13.0],
                    [-51.2, -13.45],
                    [51.2, -13.45],
                    [53.2, -13.0],
                    [54.2, -11.5],
                    [54.9, 13.45],
                    [-54.9, 13.45],
                ],
                h=1.5,
            )
        ],
        c="drw",
        src="REARD",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="as the lower case",
    colour="#17181a",
    finish="matt black, light print",
    refs=[("REARD", "outline, screws and print"), ("MAN1", "the same bay in the first manual")],
    build=["Upright panel at the back of the left bay."],
)
P.part(
    "io_panel",
    "Panel of the sockets",
    "plate",
    dict(w=rv(112.6), d=rv(26.95, "height, from 32.4 to 59.35"), h=est(1.5, "usual wall", 0.5)),
    dims=dict(corner_r=rv(2.5, tol=0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-56.2, -11.5],
                    [-55.2, -13.0],
                    [-53.2, -13.45],
                    [53.2, -13.45],
                    [55.2, -13.0],
                    [56.2, -11.5],
                    [57.2, 13.45],
                    [-57.2, 13.45],
                ],
                h=1.5,
            )
        ],
        c="drw",
        src="REARD",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="as the lower case",
    colour="#17181a",
    finish="matt black, light print",
    refs=[("REARD", "outline, sockets and print"), ("MAN1", "the same bay in the first manual")],
    build=["Upright panel at the back of the right bay."],
)
OCT = [[-12.0, 5.8], [-12.0, -3.4], [-7.4, -8.0], [7.4, -8.0], [12.0, -3.4], [12.0, 5.8], [9.8, 8.0], [-9.8, 8.0]]
P.part(
    "ac_inlet",
    "Power inlet IEC C14",
    "socket",
    dict(w=rv(24.0), hgt=rv(16.0, "from 38.0 to 54.0"), recess=est(15.0, "standard inlet", 3)),
    dims=dict(
        plate_w=rv(30.8),
        plate_h=rv(22.8),
        plate_r=rv(5.0),
        pin_w=rv(2.1),
        pin_h=rv(4.0),
        pin_pitch=rv(15.9, "from 133.9 to 149.8"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[30.8, 22.8, 1.6], r=5.0, bevel=0.4, at=[0, 0, -0.2]), dict(xy=OCT, h=5, at=[0, 0, -0.1], cut=True)]
        + [
            dict(box=[2.1, 4.0, 1.3], at=[a, b, -0.2], colour="#c9c9ca", metal=True)
            for a, b in ((-7.95, 2.0), (7.95, 2.0), (0, -1.9))
        ],
        c="drw",
        src="REARD",
        tol=0.2,
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, metal pins",
    colour="#141415",
    finish="satin",
    standard="iec-c14-inlet",
    refs=[("REARD", "plate, opening and three pins"), ("SPEC", "mains unit")],
    build=["Use the shared IEC C14 inlet; the two cut corners are on top."],
)
P.part(
    "panel_screw",
    "Screw of the socket panels",
    "screw",
    dict(dia=rv(6.0), h=est(1.8, "usual pan head", 0.5)),
    dims=dict(cross_w=rv(3.8)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.0, 0], [2.7, 0.9], [1.6, 1.6], [0, 1.8]]),
            dict(box=[3.8, 0.8, 3], at=[0, 0, 0.9], cut=True),
            dict(box=[0.8, 3.8, 3], at=[0, 0, 0.9], cut=True),
        ],
        c="drw",
        src="REARD",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black",
    refs=[("REARD", "head with cross recess"), ("MAN1", "the same")],
    build=["Pan head with a cross recess."],
    unknown=["thread length"],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=rv(10.2), h=est(8.5, "usual RCA socket", 1.5)),
    dims=dict(shell_dia=rv(8.3), hole_dia=rv(3.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[10.2, 1.2], colour="#1a1a1b"),
            dict(rz=[[3.3, 0], [4.15, 0], [4.15, 8.2], [3.9, 8.5], [3.3, 8.5], [3.3, 0]], colour="#d6b257", metal=True),
            dict(rz=[[1.7, 0], [3.3, 0], [3.3, 7.4], [1.7, 7.4], [1.7, 0]], colour="#e6e6e4"),
        ],
        c="drw",
        src="REARD",
        tol=0.3,
    ),
    look=dict(type="socket", style="rca"),
    material="gilt shell (est), plastic insulator",
    colour="#d6b257",
    finish="bright",
    standard="rca-socket",
    refs=[("REARD", "three circles"), ("SPEC", "phono and line level output")],
    build=["Use the shared RCA socket; R insulator red, L white (est)."],
    unknown=["colour of the insulators and shells"],
)
P.part(
    "gnd_screw",
    "GND screw",
    "terminal",
    dict(dia=rv(7.0), h=est(6.0, "usual ground screw", 2)),
    dims=dict(slot_w=rv(0.9)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.0, 2]),
            dict(cyl=[7.0, 4.2], at=[0, 0, 1.8], bevel=0.4),
            dict(box=[0.9, 9, 2], at=[0, 0, 4.9], cut=True),
        ],
        c="drw",
        src="REARD",
        tol=0.3,
    ),
    look=dict(type="terminal", style="screw"),
    material="metal",
    colour="#c2c3c5",
    finish="nickel, knurled edge",
    refs=[("REARD", "knurled edge and slot"), ("ACC", "ground wire of the RCA cable")],
    build=["Knurled disc with a slot on a thinner shaft."],
)
P.part(
    "phono_switch",
    "PHONO/LINE switch",
    "switch",
    dict(w=rv(6.0), hgt=rv(3.0, "from 42.3 to 45.3"), protrude=est(1.0, "usual slide switch", 0.6)),
    dims=dict(knob_w=rv(2.4), travel=rv(3.0, tol=0.6)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.0, 3.0, 0.3], colour="#050505"), dict(box=[2.4, 2.7, 1.6], at=[-1.6, 0, 0.2], colour="#2a2a2b")],
        c="drw",
        src="REARD",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="plastic",
    colour="#2a2a2b",
    finish="black",
    motion=dict(kind="slide", axis="x", travel_mm=rv(3.0, tol=0.6), positions=["PHONO", "LINE"]),
    refs=[("REARD", "opening, knob on PHONO, two marks below"), ("MAN1", "how it is set")],
    build=["Dark opening with a small knob."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rv(8.6), hgt=rv(7.8), recess=est(8.0, "standard", 2)),
    dims=dict(plate_w=rv(12.6), plate_h=rv(11.5), tongue_w=rv(5.6), tongue_h=rv(3.1)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, light tongue",
    colour="#b4b4b6",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REARD", "plate, shell and tongue"), ("ACC", "USB cable type A to B")],
    build=["Use the shared USB-B socket."],
)

# ---- platter -------------------------------------------------------------------------------------------------------------
PB = 92.35
CONE = lambda r: 3.47 + (164.2 - r) * math.tan(math.radians(40))
ROWS = [
    (153.88, 168, 0.0, 2.05, 1.85, "+7.2 %"),
    (156.64, 174, 0.0, 2.05, 1.85, "+3.3 %"),
    (159.86, 180, 0.0, 3.25, 3.05, "0"),
    (163.08, 186, 0.0, 2.05, 1.85, "-3.3 %"),
]
P.part(
    "platter",
    "Platter",
    "platter",
    dict(dia=pub(332, "SPEC", "drawn 332.4"), h=rv(16.44, "from 92.35 to 108.79")),
    dims=dict(
        drawn_dia=rv(332.4),
        lip_h=rv(3.47),
        cone_angle_deg=rv(40.0),
        cone_top_dia=rv(303.6),
        top_dia=rv(299.0),
        dot_rows=4,
        dot_rise=rv(0.55),
        dot_small_dia=tv(2.0),
        dot_big_dia=tv(3.2),
    ),
    profile=dict(
        kind="solids",
        base="92.35 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [165.6, 0],
                    [166.2, 0.5],
                    [166.2, 2.0],
                    [165.9, 2.75],
                    [165.05, 3.47],
                    [164.2, 3.47],
                    [151.8, 13.85],
                    [151.8, 14.45],
                    [149.5, 16.44],
                    [0, 16.44],
                ],
                metal=True,
            ),
            dict(rz=[[151.9, 13.6], [164.2, 3.3], [164.2, 3.6], [151.9, 13.92]], colour="#0f1011"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r) + 0.1, 3), count=n, first_deg=ph, dia=b, top_dia=t, rise=0.5, lean_deg=40)
            for r, n, ph, b, t, _ in ROWS
        ],
        c="drw",
        src="REARD+TOPD",
        tol=0.2,
    ),
    look=dict(type="turntable_platter", dot_color="#d4d5d7"),
    material="die-cast aluminium",
    colour="#b4b5b7",
    finish="bright turned rim and shoulder; the 40 degree cone between them is satin black with raised bright dots",
    detail=[
        "Four rows of round dots, counted from the spindle: 168 small, 174 small, 180 big, 186 small.",
        "They stand still under the blue 100 Hz lamp at +7.2, +3.3, 0 and -3.3 % pitch.",
        "All four rows have a dot at the same place at the rear (first_deg 0, counted from the rear edge, clockwise from above).",
        "Below the mat the platter has two finger holes (manual p.7).",
    ],
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45, 78]),
    refs=[
        ("TOPD", "708 dots from above"),
        ("REARD", "outline and raised dots"),
        ("HERO", "dots, rim and shoulder"),
        ("SPEC", "die-cast aluminium, 332 mm"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 708 studs from dots."],
    unknown=["underside", "exact place of the finger holes"],
)
P.part(
    "platter_skirt",
    "Motor cover under the platter",
    "other",
    dict(
        dia=est(300.0, "only a dark gap of 2.8 mm is visible under the platter", 15),
        h=rv(2.8, "from the top face to the platter"),
    ),
    look=dict(type="other"),
    material="plastic",
    colour="#0c0c0d",
    finish="matt black",
    refs=[("REARD", "gap between platter and top face"), ("HERO", "dark gap")],
    build=["Dark disc that closes the gap, so that nobody can look under the platter."],
    unknown=["true shape"],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(dia=rv(295.4), h=rv(2.5, "from 108.79 to 111.29")),
    dims=dict(hole_dia=tv(7.3, tol=0.4)),
    look=dict(type="platter"),
    material="felt",
    colour="#232426",
    finish="rough black felt with light fibres; one small light grey word left of the spindle (maker mark, stays blank)",
    refs=[("REARD", "thickness"), ("HERO", "felt and its small word"), ("GLOSS", "first version with a large word")],
    build=["Flat disc with a slightly fuzzy edge."],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=tv(7.2), h=rv(14.3, "from 111.29 to 125.6")),
    profile=dict(
        kind="revolve",
        base="top of the slip mat",
        rz=[[0, 0], [3.55, 0], [3.55, 11.8], [3.2, 13.0], [2.2, 13.9], [1.0, 14.25], [0, 14.3]],
        c="drw",
        src="FRONTD",
        tol=0.2,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#c9cacc",
    finish="polished",
    refs=[("FRONTD", "outline with its round top"), ("TOPD", "circle"), ("HERO", "polished top")],
    build=["Revolve the profile."],
)

# ---- power, start, speed -------------------------------------------------------------------------------------------------
A0, A1 = -36.0, 19.0
WINDOW = lambda r0, r1, a0=A0, a1=A1: [
    [
        r2(r * cosd(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)),
        r2(r * sind(a0 + (a1 - a0) * (k if r == r1 else 14 - k) / 14)),
    ]
    for r in (r1, r0)
    for k in range(15)
]  # degrees from the right side, positive toward the player
P.part(
    "power_sleeve",
    "POWER knob, metal sleeve",
    "knob",
    dict(dia=tv(29.24), h=fv(25.7, "top at 115.2")),
    dims=dict(
        inner_dia=tv(26.0),
        opening_dia=tv(29.9, tol=0.4),
        notch_z=fv(110.6),
        notch_x=fv(19.0, "the sleeve is cut lower left of here"),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(rz=[[13.0, -2], [14.62, -2], [14.62, 25.3], [14.3, 25.7], [13.3, 25.7], [13.0, 25.3], [13.0, -2]]),
            dict(pts=[[-20, 21.1], [-10.6, 21.1], [-8.9, 21.9], [-8.2, 23.8], [-8.0, 30], [-20, 30]], d=40, cut=True),
            dict(xy=WINDOW(11, 17), h=13.2, at=[0, 0, 6.0], cut=True),
        ],
        c="drw",
        src="FRONTD+TOPD",
        tol=0.3,
    ),
    look=dict(type="power_switch_knob", style="metal"),
    material="metal or metallised plastic",
    colour="#b0b2b5",
    finish="satin silver",
    detail=[
        "The left part of the sleeve is 4.6 mm lower, with a round step, so that a finger can turn the black cap.",
        "A window with round corners sits in its side toward the platter.",
    ],
    refs=[
        ("TOPD", "circles"),
        ("FRONTD", "outline and step"),
        ("HERO", "sleeve, step and window"),
        ("POWCU", "the same close up"),
    ],
    build=["Turned sleeve; cut the step and the window with 2 mm corners."],
)
P.part(
    "power_cap",
    "POWER knob, cap",
    "knob",
    dict(dia=tv(24.4), h=fv(25.0, "top at about 114.5")),
    dims=dict(face_dia=tv(22.6, tol=0.4), ribs=est(96, "toothed line in the top view, counted on a quarter", 8)),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[0, 0], [12.2, 0], [12.2, 24.2], [11.6, 25.0], [0, 25.0]],
        c="drw",
        src="FRONTD",
        tol=0.5,
    ),
    look=dict(type="power_switch_knob", style="fluted"),
    material="plastic",
    colour="#17181a",
    finish="satin black, fine teeth round the edge, light print",
    printed=["OFF", "ON", "POWER", "arc with an arrow at each end and a tick in the middle"],
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "arc on the cap between OFF and ON", 20)),
    refs=[("TOPD", "print and teeth"), ("HERO", "cap in its sleeve"), ("POWCU", "print")],
    build=["Revolve the profile, teeth round the edge."],
)
WC = [r2(13.4 * cosd((A0 + A1) / 2)), r2(13.4 * sind((A0 + A1) / 2))]
sh = lambda L: [[r2(a - WC[0]), r2(b - WC[1])] for a, b in L]
P.part(
    "strobe_window",
    "Strobe lamp window",
    "lamp",
    dict(w=hv(8.0, tol=1), d=hv(13.4, tol=1.5), h=hv(13.2, "from 95.5 to 108.8; the front view gives 94.5 to 108.5", 0.7)),
    dims=dict(
        from_deg=hv(A0, "from the right side, minus = toward the rear", 6),
        to_deg=hv(A1, "from the right side toward the player", 4),
    ),
    profile=dict(
        kind="solids",
        base="6.0 above the top face; the point is the middle of the window",
        solids=[
            dict(xy=sh(WINDOW(12.4, 13.2)), h=13.2, colour="#3f63ff", glow=1.0),
            dict(xy=sh(WINDOW(13.3, 14.3)), h=13.2, colour="#a9b8ff", alpha=0.3),
        ],
        c="photo",
        src="HERO",
        tol=0.7,
    ),
    look=dict(type="strobe_light"),
    light=dict(colour="#3a5cff", where="blue lamp behind the window; it lights the dots of the platter beside it"),
    material="clear plastic over a blue lamp",
    colour="#5f7dff",
    finish="gloss",
    refs=[("HERO", "blue window with round corners"), ("POWCU", "blue light on the dots"), ("USE2", "blue light in a room")],
    build=["Clear curved cover flush with the sleeve, glowing face behind it."],
    unknown=["lamp behind the window"],
)


def button(pid, name, ring, cap, edge, top, how, **k):
    P.part(
        pid + "_ring",
        name + ", ring",
        "ring",
        dict(dia=ring, h=est(1.6, "depth of the black ring", 0.6)),
        dims=dict(inner_dia=round(float(cap) + 0.7, 2), opening_dia=ring),
        profile=dict(
            kind="revolve",
            base="1.5 below the top face",
            rz=[
                [float(cap) / 2 + 0.35, 0],
                [float(ring) / 2, 0],
                [float(ring) / 2, 1.5],
                [float(ring) / 2 - 0.35, 1.6],
                [float(cap) / 2 + 0.9, 0.5],
                [float(cap) / 2 + 0.35, 0.3],
                [float(cap) / 2 + 0.35, 0],
            ],
            c="est",
            src="HERO",
            tol=0.6,
        ),
        look=dict(type="ring"),
        material="plastic",
        colour="#0b0b0c",
        finish="gloss black",
        refs=[("TOPD", "two circles"), ("HERO", "dished black ring"), ("POWCU", "gloss ring")],
        build=["Dished ring let into the top."],
        unknown=["depth"],
    )
    c, t = float(cap) / 2, float(top)
    P.part(
        pid,
        name,
        "button",
        dict(dia=cap, h=fv(t, how)),
        dims=dict(
            edge_h=fv(edge, "where the round top begins"), side_below_face=est(1.4, "the side goes down into the ring", 0.7)
        ),
        profile=dict(
            kind="revolve",
            base="top face; the side goes on 1.4 below it",
            rz=[
                [0, -1.4],
                [c, -1.4],
                [c, r2(edge - 0.35)],
                [r2(c - 0.3), edge],
                [r2(c * 0.75), r2(edge + (t - edge) * 0.44)],
                [r2(c * 0.5), r2(edge + (t - edge) * 0.75)],
                [r2(c * 0.25), r2(edge + (t - edge) * 0.94)],
                [0, t],
            ],
            c="drw",
            src="FRONTD",
            tol=0.2,
        ),
        look=dict(type="button", style="metal_top round"),
        material="metal cap",
        colour="#c3c5c7",
        finish="satin silver, gently domed, black lettering",
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "usual push button", 0.5)),
        refs=[
            ("TOPD", "circle and lettering"),
            ("FRONTD", "dome"),
            ("HERO", "satin cap in its ring"),
            k.pop("ref", ("POWCU", "close up")),
        ],
        build=["Revolve the profile."],
        **k,
    )


button(
    "start_cap",
    "START/STOP button",
    tv(34.7, "drawn 34.1 at the front and 35.35 at the rear", 0.7),
    tv(31.05),
    2.26,
    3.30,
    "dome at 92.81",
    printed=["START", "STOP", "thin line between the words"],
)
button(
    "key",
    "Round key",
    tv(17.8),
    tv(14.55),
    1.18,
    1.95,
    "dome at 91.41 to 91.51",
    detail=[
        "Only the lettering of the chosen key lights blue (33, 45, QUARTZ and the pitch range); the cap itself stays silver."
    ],
)
P.parts["key"]["references"].append(P.ref(("SHELLCU", "keys at the right")))
KN = lambda n, r1, r0: [
    [r2((r1 if (k // 2) % 2 else r0) * math.sin(math.pi * k / n)), r2(-(r1 if (k // 2) % 2 else r0) * math.cos(math.pi * k / n))]
    for k in range(2 * n)
]
P.part(
    "time_knob",
    "START / BRAKE time knob",
    "knob",
    dict(dia=tv(8.0), h=sv(5.9, "top at 95.4")),
    dims=dict(ring_dia=tv(11.8), opening_dia=tv(11.8), dot_dia=tv(1.3), dot_r=tv(3.13)),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(cyl=[11.8, 0.5], at=[0, 0, -1.2], colour="#0b0b0c"),
            dict(xy=KN(36, 4.0, 3.75), h=6.3, at=[0, 0, -1.0]),
            dict(rz=[[0, 5.2], [3.7, 5.2], [3.5, 5.75], [0, 5.9]], colour="#d3d4d6", metal=True),
            dict(cyl=[1.3, 0.1], at=[0, -3.13 + 0.35, 5.72], colour="#151516"),
        ],
        c="drw",
        src="TOPD+SIDED",
        tol=0.3,
    ),
    look=dict(type="knob", style="metal"),
    material="metal or metallised plastic",
    colour="#bfc1c3",
    finish="satin silver, fine ribs, black dot on top",
    motion=dict(kind="rotate", axis="z", range_deg=tv(292, "dashed arc from min to max", 6)),
    refs=[("TOPD", "ribs, dot and ring"), ("SIDED", "height"), ("SHELLCU", "both knobs"), ("HERO", "silver top with a dot")],
    build=["Ribbed cylinder in a dark hole."],
)
P.part(
    "target_light",
    "Target light",
    "lamp",
    dict(dia=fv(13.85), h=fv(34.0, "top at 123.5")),
    dims=dict(
        collar_dia=fv(10.4, tol=0.6),
        collar_h=fv(9.2, "from the top face to 98.7"),
        lens_dia=photo(6.4, "LAMP", "silver ring of the lens, scaled on the body", 0.6),
        opening_dia=est(8.5, "RCA jack in the top", 1),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[
            dict(cyl=[10.4, 9.2], colour="#c6c7c9", metal=True, bevel=0.4),
            dict(
                rz=[[0, 9.0], [5.6, 9.0], [5.9, 9.6], [6.3, 18], [6.92, 26.5], [6.7, 32.6], [6.2, 33.8], [5.5, 34.0], [0, 34.0]]
            ),
            dict(cyl=[6.4, 1.1], at=[-2.75, -5.4, 28.2], axis=[-0.45, -0.89, 0], colour="#c6c7c9", metal=True),
            dict(cyl=[4.6, 0.5], at=[-3.1, -6.1, 28.2], axis=[-0.45, -0.89, 0], colour="#fff6dc", glow=0.4),
        ],
        c="drw",
        src="FRONTD",
        tol=0.4,
    ),
    look=dict(type="lamp"),
    light=dict(colour="#fff3d6", where="white lamp in the lens near the top; it points at the stylus"),
    material="plastic, metal plug",
    colour="#151617",
    finish="satin black, bright plug and lens ring",
    detail=[
        "It is loose: its RCA plug goes into a jack in the top, so it can be turned and taken out.",
        "Four tiny marks run down the front below the lens.",
    ],
    refs=[("FRONTD", "outline"), ("TOPD", "place"), ("HERO", "black lamp in place"), ("LAMP", "spare lamp with plug and lens")],
    build=["Turned body on a metal collar, lens ring in its side."],
    unknown=["RCA plug hidden in the jack"],
)
P.spare(
    "target_light",
    "SVP-704-DJ5500-4329",
    "https://avlgear.com/products/audio-technica-replacement-turntable-searchlight-assembly-for-at-lp120xusb-at-lp1240-usbxp-turntables",
    "https://avlgear.com/products/audio-technica-replacement-turntable-searchlight-assembly-for-at-lp120xusb-at-lp1240-usbxp-turntables",
    "lens, body, collar and RCA plug",
)
P.part(
    "ep_adaptor",
    "45 rpm record adapter",
    "other",
    dict(dia=tv(37.9), h=hv(7.4, "rim of the top at 96.9 above the desk", 0.5)),
    dims=dict(hole_dia=tv(7.2), hole_bevel_dia=tv(9.2)),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[3.6, 0], [18.5, 0], [18.95, 0.5], [18.95, 6.9], [18.4, 7.4], [4.6, 7.4], [3.6, 6.4], [3.6, 0]],
        c="photo",
        src="HERO",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="aluminium",
    colour="#b9bbbe",
    finish="turned metal, fine rings on top",
    refs=[("TOPD", "three circles"), ("HERO", "silver disc on its pin"), ("ARMCU2", "beside the arm")],
    build=["Revolve the profile; it lies loose on the pin."],
)
P.part(
    "ep_pin",
    "Pin of the record adapter",
    "other",
    dict(dia=rv(7.0), h=rv(9.9, "top at 99.4")),
    profile=dict(
        kind="revolve",
        base="top face",
        rz=[[0, 0], [3.5, 0], [3.5, 7.0], [3.1, 8.6], [2.0, 9.6], [0.8, 9.9], [0, 9.9]],
        c="drw",
        src="REARD+SIDED",
        tol=0.3,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#d3d4d6",
    finish="polished",
    refs=[("REARD", "post with a round top"), ("SIDED", "the same"), ("HERO", "bright round top in the hole of the adapter")],
    build=["Revolve the profile."],
)

# ---- pitch ---------------------------------------------------------------------------------------------------------------
P.part(
    "pitch_slot",
    "Pitch slider slit",
    "fader_slot",
    dict(w=tv(2.51), d=tv(110.15), h=est(1.5, "dark floor under the slit", 0.8)),
    dims=dict(opening_w=tv(2.51), opening_d=tv(110.15)),
    look=dict(type="fader_slot"),
    material="dust guard",
    colour="#050505",
    finish="matt black",
    refs=[("TOPD", "slit"), ("HERO", "black slit"), ("SHELLCU", "slit and scale")],
    build=["Dark strip 1.5 below the slit."],
)
NAR = [
    [-10.06, 0.7],
    [-10.06, 2.2],
    [-9.3, 2.6],
    [-7.6, 3.6],
    [-6.2, 4.9],
    [-5.1, 6.6],
    [-4.3, 8.6],
    [-3.85, 10.6],
    [-3.6, 11.1],
    [-3.2, 11.3],
    [3.2, 11.3],
    [3.6, 11.1],
    [3.85, 10.6],
    [4.3, 8.6],
    [5.1, 6.6],
    [6.2, 4.9],
    [7.6, 3.6],
    [9.3, 2.6],
    [10.06, 2.2],
    [10.06, 0.7],
]
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=tv(16.39),
            d=tv(20.12),
            h=sv(11.3, "ridge at 100.8"),
            color="#c4c6c8",
            finish="satin silver",
            line=True,
            line_color="#111112",
        )
    ),
    dims=dict(ridge_d=sv(7.2), base_h=sv(1.5), line_d=tv(1.0, tol=0.4)),
    profile=dict(
        kind="two outlines",
        wide=[[-8.2, 0.7], [8.2, 0.7], [8.2, 10.9], [7.9, 11.3], [-7.9, 11.3], [-8.2, 10.9]],
        narrow=NAR,
        c="drw",
        src="SIDED+TOPD",
        tol=0.3,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#c4c6c8",
    finish="satin silver, black line across the ridge",
    detail=["Both flanks are hollow; the ridge is flat."],
    motion=dict(kind="slide", axis="y", travel_mm=est(100.0, "scale of 20 long steps of 5.007", 1)),
    refs=[("SIDED", "hollow flanks"), ("TOPD", "plan"), ("HERO", "silver cap"), ("SHELLCU", "silver cap close up")],
    build=["The body both outlines share.", "Black line over ridge and flanks in the middle."],
)
P.part(
    "zero_light",
    "Zero light",
    "led",
    dict(dia=tv(6.51), h=est(0.4, "nearly flush", 0.3)),
    dims=dict(lens_dia=tv(3.2), opening_dia=tv(6.51)),
    profile=dict(
        kind="solids",
        base=".2 below the top face",
        solids=[
            dict(rz=[[1.6, 0], [3.25, 0], [3.25, 0.3], [3.0, 0.45], [1.6, 0.2], [1.6, 0]], colour="#0a0a0b"),
            dict(rz=[[0, 0], [1.6, 0], [1.6, 0.3], [1.0, 0.55], [0, 0.65]], colour="#4d78ff", glow=1.0),
        ],
        c="est",
        src="HERO",
        tol=0.3,
    ),
    look=dict(type="led", style="round"),
    light=dict(colour="#3f6bff", where="lights blue at zero or with QUARTZ"),
    material="plastic",
    colour="#4d78ff",
    finish="blue lens in a black ring",
    refs=[("TOPD", "two circles"), ("SHELLCU", "blue light"), ("HERO", "blue dot")],
    build=["Small lens in a dished ring."],
)

# ---- tonearm base --------------------------------------------------------------------------------------------------------
V, U = (-0.0864, 0.9963, 0), (0.7986, 0.6018, 0)  # along the arm body toward the player; along the gimbal to the lower right
HS = (-0.5256, 0.8507, 0)
arm = lambda v, u=0.0: (float(PX) + v * V[0] + u * V[1], float(PY) + v * V[1] - u * V[0])
gim = lambda u: (float(PX) + u * U[0], float(PY) + u * U[1])
SX, SY = 361.387, 277.88  # rear hole of the headshell
hs = lambda u, v: (SX + 0.8507 * u - 0.5256 * v, SY + 0.5256 * u + 0.8507 * v)
YAW, SHELL = math.degrees(math.atan2(U[1], U[0])), math.degrees(math.atan2(0.5256, 0.8507))
P.part(
    "base_bezel",
    "Ring in the top round the arm base",
    "bezel",
    dict(dia=tv(97.92), h=est(1.4, "thin ring", 0.6)),
    dims=dict(inner_dia=tv(95.12), opening_dia=tv(97.0)),
    profile=dict(
        kind="revolve",
        base="1.0 below the top face",
        rz=[[47.56, 0], [48.5, 0], [48.5, 1.0], [48.96, 1.0], [48.77, 1.3], [48.0, 1.35], [47.56, 0.7], [47.56, 0]],
        c="est",
        src="TOPD+HERO",
        tol=0.5,
    ),
    look=dict(type="bezel"),
    material="plastic",
    colour="#0b0b0c",
    finish="gloss black",
    refs=[("TOPD", "three circles"), ("HERO", "fine gloss line round the base"), ("ARMCU", "the same on the gloss unit")],
    build=["Thin ring let into the top."],
    unknown=["depth"],
)
SC = [9.4 + 20 * k for k in range(18)]
P.part(
    "height_ring",
    "Arm height ring",
    "dial",
    dict(dia=rv(92.6), h=rv(13.5, "from 86.0, below the top face, to 99.5")),
    dims=dict(
        top_dia=tv(81.2),
        inner_dia=tv(72.8),
        scallops=tv(18, "counted", 0),
        scallop_dia=rv(9.8),
        scallop_depth=est(1.3, "shade in the photo", 0.5),
        first_scallop_deg=tv(9.4, "from the rear edge, clockwise", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="86.0 above the desk",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [46.3, 0],
                    [46.3, 3.5],
                    [45.0, 6.4],
                    [40.9, 13.1],
                    [40.3, 13.5],
                    [36.45, 13.5],
                    [36.45, 5.0],
                    [0, 5.0],
                ]
            )
        ]
        + [dict(ball=20.6, at=[r2(51.7 * sind(a)), r2(-51.7 * cosd(a)), r2(12.7 - 10.3)], cut=True) for a in SC],
        c="drw",
        src="REARD+TOPD",
        tol=0.3,
    ),
    look=dict(type="arm_height_ring"),
    material="plastic",
    colour="#121213",
    finish="satin black, light print on the flat ring",
    detail=[
        "18 round hollows for the fingers in the sloping side, one every 20 degrees.",
        "The flat ring on top carries 0 to 6 mm and HEIGHT ADJ.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(210, "printed scale 0 to 6 mm", 30)),
    refs=[
        ("TOPD", "18 hollows from above"),
        ("REARD", "slope and hollows"),
        ("SIDED", "the same from the right"),
        ("HERO", "black ring with its hollows"),
        ("ARMCU", "print on the flat ring"),
    ],
    build=["Turned ring, 18 ball cuts."],
)
P.part(
    "arm_base",
    "Arm base plate",
    "other",
    dict(
        dia=tv(72.74),
        h=est(8.0, "top at 101.0; with the arm raised the picture shows 4.5 of its side above the ring, so it goes on below", 2),
    ),
    dims=dict(top_dia=tv(70.6), turret_dia=tv(31.46), groove_r=tv(31.3, "middle of the curved groove round the lifter", 0.5)),
    profile=dict(
        kind="solids",
        base="97.0 above the desk; the side goes on 4.0 below it",
        solids=[
            dict(rz=[[0, -4.0], [36.37, -4.0], [36.37, 3.0], [35.3, 4.0], [0, 4.0]]),
            dict(rz=[[0, 3.9], [15.73, 3.9], [15.73, 12.2], [15.0, 13.0], [14.02, 13.0], [14.02, 11.5], [0, 11.5]]),
            dict(rz=[[0, 11.4], [13.03, 11.4], [13.03, 15.4], [0, 15.4]], colour="#8d8f92", metal=True),
            dict(
                pts=[[5.0, 0], [5.0, 4.0], [7.0, 7.0], [11.0, 8.0], [21.5, 8.0], [24.6, 7.2], [26.19, 6.6], [26.19, 0]],
                d=9.0,
                at=[0, 19.4, 0],
            ),
            dict(box=[3.4, 9.0, 12], r=1.6, at=[20.8, 21.9, 1.0], cut=True),
        ],
        c="drw",
        src="TOPD+REARD",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#a4a6a9",
    finish="satin silver paint",
    detail=[
        "The round seat of the bearing stands 9 mm above the plate.",
        "Beside it a rounded block with a slit for the lever of the lifter.",
    ],
    refs=[
        ("TOPD", "circles, block and slit"),
        ("REARD", "steps"),
        ("ARMCU", "silver plate and slit"),
        ("HERO", "rim of the plate"),
    ],
    build=["Turned plate and seat.", "Rounded block with the slit."],
    unknown=["small ribs and pockets under the arm"],
)
P.part(
    "height_lock",
    "Arm height lock",
    "knob",
    dict(dia=tv(10.0), h=est(3.2, "low disc in the photos", 1)),
    dims=dict(lever_len=tv(11.0, "from the middle of the disc"), lever_end_r=tv(1.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[10.0, 3.2], bevel=0.5),
            dict(
                xy=[[1.0, -4.9], [4.2, -10.9], [5.1, -11.3], [6.2, -11.1], [6.9, -10.2], [6.8, -9.2], [3.6, -3.4]],
                h=2.4,
                at=[0, 0, 0.2],
            ),
        ],
        c="drw",
        src="TOPD",
        tol=0.4,
    ),
    look=dict(type="tonearm_lock"),
    material="plastic",
    colour="#111112",
    finish="satin black",
    motion=dict(kind="rotate", axis="z", range_deg=est(60, "lock and free", 30)),
    refs=[("TOPD", "disc with its lever"), ("ARMCU", "black disc"), ("HERO", "black disc and lever behind the arm")],
    build=["Disc with a small lever."],
    unknown=["height"],
)
ASP = [[-26.0, -10.1]] + [[r2(10.3 * sind(a)), r2(-10.3 * cosd(a))] for a in range(0, 181, 12)] + [[-26.0, 10.1]]
P.part(
    "antiskate_arm",
    "Arm under the anti-skating dial",
    "other",
    dict(w=tv(36.3), d=tv(20.2), h=rv(7.0, "from 101.0 to 108.0 near the bearing, 106.2 under the dial")),
    dims=dict(end_radius=rv(10.3), pointer_x=tv(404.3), pointer_w=tv(3.4)),
    profile=dict(
        kind="solids",
        base="101.0 above the desk",
        solids=[
            dict(
                pts=[[-26.0, 0], [-26.0, 7.0], [-12.6, 7.0], [-7.6, 5.3], [10.3, 5.2], [10.3, 0.3], [9.8, 0]],
                d=30,
                within=dict(xy=ASP, h=12, at=[0, 0, -1]),
            ),
            dict(xy=[[-15.0, -1.2], [-11.9, 0], [-15.0, 1.2]], h=0.5, at=[0, 0, 6.6]),
        ],
        c="drw",
        src="TOPD+FRONTD",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#a4a6a9",
    finish="satin silver paint",
    detail=["It reaches out over the black ring; a raised triangle points at the dial."],
    refs=[
        ("TOPD", "outline and triangle"),
        ("FRONTD", "slope and end"),
        ("ARMCU", "triangle"),
        ("HERO", "silver rim under the dial"),
    ],
    build=["Slab with a round end that falls away under the dial."],
    unknown=[
        "The front and rear drawing show a post below its end down to the top face (x 409.5 to 425.5); no photo shows it, so it is left out"
    ],
)
P.part(
    "antiskate_dial",
    "ANTI-SKATING dial",
    "dial",
    dict(dia=rv(22.8), h=rv(6.0, "from 106.4 to 112.4")),
    dims=dict(top_dia=tv(19.22), dimple_dia=tv(8.9), scallops=tv(12, "counted", 0), scallop_dia=rv(3.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [11.4, 0], [11.3, 0.4], [9.75, 5.8], [9.4, 6.0], [4.45, 6.0], [3.0, 5.5], [1.2, 5.2], [0, 5.1]])]
        + [dict(ball=5.4, at=[r2(12.65 * sind(30 * k)), r2(-12.65 * cosd(30 * k)), 3.5 - 2.7], cut=True) for k in range(12)],
        c="drw",
        src="REARD+TOPD",
        tol=0.3,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#151516",
    finish="satin black, light print",
    printed=["ANTI-SKATING", "0 1 2 3", "one dot at 0, fine marks from 1 to 3"],
    motion=dict(kind="rotate", axis="z", range_deg=est(180, "print from 0 to 3", 20)),
    refs=[
        ("TOPD", "circles and 12 hollows"),
        ("REARD", "cone and hollows"),
        ("ARMCU", "print"),
        ("HERO", "dial on its silver arm"),
    ],
    build=["Turned cone with a hollow in the middle, 12 ball cuts."],
)
BR = [
    [-35.6, 0],
    [-34.6, 8],
    [-33.5, 16],
    [-31.7, 24],
    [-28.9, 33.5],
    [-26.8, 38],
    [-24.3, 40.4],
    [-18.6, 42.5],
    [-12, 43.9],
    [-4, 45],
    [0, 45],
    [0, 39.8],
    [-6, 39.6],
    [-13, 38.9],
    [-19, 37.8],
    [-23.1, 35.9],
    [-24.8, 33.4],
    [-25.7, 27],
    [-26.6, 18],
    [-26.8, 12.4],
    [-25.6, 9.8],
    [-22, 9.0],
    [-12, 9.0],
    [-12, 0],
]
P.part(
    "arm_bracket",
    "Arm bracket",
    "other",
    dict(w=tv(40.7), d=tv(11.8), h=rv(45.8, "from 101.0 to 146.8")),
    dims=dict(
        boss_dia=tv(10.1), boss_h=fv(6.0, "from 140.8 to 146.8"), leg_thick=rv(5.5, tol=0.6), width_at_boss=tv(6.8, tol=0.5)
    ),
    profile=dict(
        kind="solids",
        base="101.0 above the desk",
        solids=[
            dict(
                pts=BR,
                d=14,
                within=dict(
                    xy=[[-37, -6.3], [-34.4, -6.3], [-4, -3.4], [1, -3.4], [1, 3.4], [-4, 3.4], [-34.4, 5.5], [-37, 5.5]],
                    h=60,
                    at=[0, 0, -2],
                ),
                round=0.6,
            ),
            dict(cyl=[10.1, 6.0], at=[0, 0, 39.8], bevel=0.4),
        ],
        c="drw",
        src="REARD+TOPD",
        tol=0.4,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#a4a6a9",
    finish="satin silver paint, soft edges",
    detail=["A tall C: a wide leg at the left rear that leans in, bends over and narrows to a round boss over the pivot."],
    refs=[
        ("REARD", "C shape from behind"),
        ("TOPD", "plan: wide leg, narrow at the boss"),
        ("ARMCU", "from above"),
        ("HERO", "from the front"),
    ],
    build=["The body both outlines share, edges rounded 0.6.", "Boss at the end."],
)
OUT = [[0, 27.4], [6, 27.1], [12, 25.4], [17.2, 22.0], [19.2, 19.6], [19.7, 14.0], [19.2, 8.4], [17.2, 5.6], [11, 2.2], [0, 1.0]]
INN = [[0, 23.0], [7, 22.2], [12.3, 19.3], [14.6, 15.5], [14.6, 12.0], [12.3, 8.6], [7, 5.6], [0, 4.8]]
mir = lambda L: L + [[-a, b] for a, b in reversed(L) if a]
P.part(
    "gimbal",
    "Gimbal frame",
    "other",
    dict(w=tv(43.0), d=tv(5.6), h=fv(28.4, "from 111.5 to 139.9")),
    dims=dict(
        collar_dia=fv(10.2), collar_h=fv(4.3, "from 135.6 to 139.9"), boss_dia=fv(9.5), left_boss_dia=rv(8.0), bar_w=tv(5.4)
    ),
    profile=dict(
        kind="solids",
        base="111.5 above the desk",
        solids=[
            dict(pts=mir(OUT), d=5.4, round=1.0),
            dict(pts=mir(INN), d=20, cut=True),
            dict(cyl=[10.2, 4.3], at=[0, 0, 24.1], bevel=0.3),
            dict(cyl=[9.5, 7.6], at=[13.7, 0, 13.9], axis=[1, 0, 0], bevel=0.4),
            dict(cyl=[8.0, 7.5], at=[-13.0, 0, 13.9], axis=[-1, 0, 0], bevel=0.4),
            dict(cyl=[4.0, 2.0], at=[0, 0, 27.6], colour="#8b8b8c", metal=True),
        ],
        c="drw",
        src="FRONTD+TOPD+SIDED",
        tol=0.5,
    ),
    look=dict(type="other"),
    material="die-cast metal",
    colour="#a0a2a5",
    finish="satin silver paint",
    detail=[
        "A closed frame that hangs in the bracket and turns about the upright axis; the arm swings in it about the two side bosses."
    ],
    refs=[
        ("FRONTD", "frame and bosses"),
        ("SIDED", "end of the right boss"),
        ("ARMCU", "bar and boss from above"),
        ("HERO", "bar and boss"),
    ],
    build=["Rounded frame with collar and two bosses."],
    unknown=["lower half is mostly hidden"],
)
P.part(
    "pivot_screw",
    "Bearing screw",
    "screw",
    dict(dia=tv(7.0), h=rv(0.8)),
    dims=dict(ring_dia=tv(7.0), inner_dia=tv(4.1), slot_w=tv(0.6, tol=0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.0, 0.5], bevel=0.2),
            dict(rz=[[0, 0.4], [2.05, 0.4], [2.05, 0.8], [1.3, 1.2], [0, 1.3]]),
            dict(box=[0.6, 5, 2], at=[0, 0, 0.75], cut=True),
            dict(box=[2.0, 0.5, 1], at=[3.2, 0, 0.2], cut=True),
            dict(box=[2.0, 0.5, 1], at=[-3.2, 0, 0.2], cut=True),
        ],
        c="drw",
        src="TOPD",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="nickel plated steel",
    colour="#d9d2c0",
    finish="bright, slightly warm",
    refs=[("TOPD", "nut ring with two slits and slotted screw"), ("ARMCU", "the same close up"), ("HERO", "both screws")],
    build=["Ring nut with two slits, slotted screw in it."],
)

# ---- arm, weight ---------------------------------------------------------------------------------------------------------
P.part(
    "arm_body",
    "Arm body",
    "other",
    dict(dia=sv(15.8), h=tv(48.0, "length along the arm")),
    dims=dict(front_dia=tv(12.15), rear_dia=tv(13.45)),
    profile=dict(
        kind="revolve",
        base="rear end; runs along the arm",
        rz=[
            [0, 0],
            [6.5, 0],
            [6.75, 0.3],
            [7.3, 5.0],
            [7.75, 12.0],
            [7.9, 18.0],
            [7.75, 25.0],
            [7.2, 34.0],
            [6.5, 43.0],
            [6.05, 47.5],
            [5.6, 48.0],
            [4.9, 48.0],
            [0, 47.9],
        ],
        c="drw",
        src="SIDED+TOPD",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#a0a2a5",
    finish="satin silver paint",
    refs=[
        ("TOPD", "outline from above"),
        ("SIDED", "outline from the right"),
        ("ARMCU", "soft swelling at the pivot"),
        ("HERO", "front end"),
    ],
    build=["Revolve the profile."],
)


def arc(p, a0, a1, r, n=9):
    out = []
    for i in range(1, n + 1):
        a = a0 + (a1 - a0) * i / n
        m = math.radians((a + a0) / 2)
        L = 2 * r * math.sin(math.radians(abs(a - a0) / 2))
        out.append((p[0] + L * math.sin(m), p[1] + L * math.cos(m)))
    return out


B0 = (375.35, 120.2)
B1 = (374.98, 124.5)
P1 = arc(B1, -4.96, 11.24, 60.0)
L1 = (388.45, 202.9)
P2 = arc(L1, 11.24, -31.7, 61.2, 14)
END = hs(-0.17, -21.9)
TUBE = [B0, B1] + P1 + [L1] + P2 + [END]
TUBE = [[r2(a - float(PX)), r2(b - float(PY)), 0] for a, b in TUBE]
P.part(
    "arm_tube",
    "Arm tube",
    "other",
    dict(dia=tv(9.7), h=tv(9.7)),
    dims=dict(
        bend_1_deg=tv(16.2),
        bend_1_radius=tv(60, tol=6),
        bend_2_deg=tv(42.9),
        bend_2_radius=tv(61.2, tol=2),
        length=round(sum(math.dist(a, b) for a, b in zip(TUBE, TUBE[1:])), 1),
    ),
    profile=dict(kind="path", dia=9.7, path=TUBE, base="the pivot at the height of the tube axis", c="drw", src="TOPD", tol=0.4),
    look=dict(type="tonearm"),
    material="aluminium or steel tube",
    colour="#c5c1b8",
    finish="satin chrome, slightly warm",
    detail=[
        "The S: out of the body, soft bend to the right, straight, then a bend of 43 degrees to the left into the lock ring."
    ],
    refs=[
        ("TOPD", "both edges from above"),
        ("SIDED", "height"),
        ("HERO", "shine along the tube"),
        ("ARMCU", "where it leaves the body"),
    ],
    build=["Sweep a circle along the path."],
)
P.part(
    "locking_nut",
    "Headshell lock ring",
    "ring",
    dict(dia=sv(14.0), h=tv(13.5, "length along the arm")),
    dims=dict(
        body_dia=tv(13.0),
        knurl_from=tv(2.5),
        knurl_to=tv(6.5),
        ribs=est(48, "squares counted on the visible half in the front view", 6),
    ),
    profile=dict(
        kind="solids",
        base="end of the tube; runs toward the shell",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [6.2, 0],
                    [6.5, 0.3],
                    [6.5, 2.4],
                    [6.8, 2.6],
                    [7.0, 3.0],
                    [7.0, 3.7],
                    [6.75, 3.9],
                    [7.0, 4.1],
                    [7.0, 4.9],
                    [6.75, 5.1],
                    [7.0, 5.3],
                    [7.0, 6.0],
                    [6.8, 6.4],
                    [6.5, 6.6],
                    [6.5, 13.3],
                    [6.2, 13.5],
                    [5.4, 13.5],
                    [5.4, 12.5],
                    [0, 12.5],
                ]
            )
        ]
        + [
            dict(
                box=[0.35, 3, 3.6],
                at=[r2(7.0 * sind(15 * k)), r2(-7.0 * cosd(15 * k)), 2.7],
                turn=15 * k,
                within=dict(rz=[[6.7, 0], [7.25, 0], [7.25, 20], [6.7, 20], [6.7, 0]]),
            )
            for k in range(24)
        ],
        c="drw",
        src="TOPD+SHELLD",
        tol=0.2,
    ),
    look=dict(type="locking_nut"),
    material="metal",
    colour="#b7b9bb",
    finish="satin silver with a knurled band of three rows",
    motion=dict(kind="rotate", axis="arm", range_deg=est(30, "bayonet of the usual SME headshell", 15)),
    refs=[("TOPD", "outline"), ("SHELLD", "band of three rows"), ("HERO", "knurl"), ("SHELLCU", "close up")],
    build=["Revolve the profile.", "Cut the knurl into squares: three rows round the ring."],
)
P.part(
    "rear_shaft",
    "Rear shaft",
    "other",
    dict(dia=tv(13.4), h=tv(12.0, "length to inside the ring")),
    dims=dict(slit_w=tv(0.6)),
    profile=dict(
        kind="solids",
        base="rear end of the body; runs to the rear",
        solids=[
            dict(rz=[[0, 0], [5.9, 0], [5.9, 0.8], [6.7, 0.9], [6.7, 12.0], [0, 12.0]]),
            dict(
                box=[0.6, 2, 10],
                at=[0, 0, 0],
                colour="#0a0a0a",
                within=dict(rz=[[6.6, 1.0], [6.74, 1.0], [6.74, 12.0], [6.6, 12.0], [6.6, 1.0]]),
            ),
        ],
        c="drw",
        src="TOPD",
        tol=0.3,
    ),
    look=dict(type="other"),
    material="metal",
    colour="#a6a8ab",
    finish="satin silver, one black line along the top",
    refs=[("TOPD", "two edges and the line"), ("ARMCU", "black line to read the scale"), ("HERO", "behind the bracket")],
    build=["Turned shaft."],
)
P.part(
    "pressure_ring",
    "Stylus pressure ring",
    "dial",
    dict(dia=sv(20.2), h=tv(3.4, "visible length")),
    dims=dict(front_dia=sv(17.4, tol=0.6), ribs=photo(30, "ARMCU", "about 9 ribs on a quarter turn", 4)),
    profile=dict(
        kind="solids",
        base="its front face; runs to the rear",
        solids=[dict(rz=[[6.75, 0], [8.7, 0], [9.6, 0.5], [10.1, 1.4], [10.1, 3.4], [6.75, 3.4], [6.75, 0]])]
        + [dict(cyl=[1.3, 4], at=[r2(10.5 * sind(12 * k)), r2(-10.5 * cosd(12 * k)), 0.9], cut=True) for k in range(30)],
        c="drw",
        src="SIDED+TOPD",
        tol=0.4,
    ),
    look=dict(type="tonearm_dial"),
    material="plastic",
    colour="#141415",
    finish="satin black, light print on the front face",
    printed=["0 0.5 1.0 1.5 2.0 2.5 3.0 3.5", "long mark at each figure, short marks between"],
    refs=[("ARMCU", "scale and ribs"), ("SIDED", "outline"), ("HERO", "scale")],
    build=["Turned ring with ribs; the scale lies on its front face round the shaft."],
    unknown=["its hidden width"],
)
CW = [
    [6.8, 0],
    [11.4, 0],
    [11.55, 0.2],
    [12.2, 1.6],
    [13.05, 5.9],
    [14.0, 11.5],
    [14.35, 16.0],
    [14.45, 18.8],
    [6.8, 18.8],
    [6.8, 0],
]
P.part(
    "counterweight",
    "Balance weight",
    "other",
    dict(dia=sv(28.92), h=sv(18.8, "silver part, from 26.8 to 45.6 behind the pivot")),
    dims=dict(front_dia=sv(23.1), total_len=sv(33.0)),
    profile=dict(kind="revolve", base="its front face; runs to the rear", rz=CW, c="drw", src="SIDED", tol=0.2),
    look=dict(type="counterweight"),
    material="metal",
    colour="#aaacae",
    finish="satin silver",
    refs=[("SIDED", "barrel shape"), ("TOPD", "the same from above"), ("ARMCU", "satin barrel"), ("HERO", "from the front")],
    build=["Revolve the profile."],
)
CB = [
    [0, 0],
    [14.45, 0],
    [14.46, 1.5],
    [14.3, 3.5],
    [14.05, 5.8],
    [13.6, 7.6],
    [13.15, 8.6],
    [12.0, 9.4],
    [11.4, 9.7],
    [11.2, 11.0],
    [10.4, 12.0],
    [10.2, 12.2],
    [7.95, 12.6],
    [7.9, 13.6],
    [7.4, 14.2],
    [6.3, 14.2],
    [6.0, 13.2],
    [0, 13.2],
]
P.part(
    "weight_cap",
    "Black end of the balance weight",
    "other",
    dict(dia=sv(28.92), h=sv(14.2)),
    dims=dict(flutes=rv(12, "counted", 0), flute_len=sv(9.0), flute_w=sv(3.9)),
    profile=dict(
        kind="solids",
        base="rear end of the silver part; runs to the rear",
        solids=[dict(rz=CB)]
        + [
            dict(
                cyl=[5.0, 16],
                at=[r2(16.75 * sind(30 * k)), r2(-16.75 * cosd(30 * k)), 0.3],
                axis=[r2(-0.24 * sind(30 * k)), r2(0.24 * cosd(30 * k)), 0.97],
                cut=True,
            )
            for k in range(12)
        ],
        c="drw",
        src="SIDED+REARD",
        tol=0.4,
    ),
    look=dict(type="counterweight"),
    material="plastic",
    colour="#121213",
    finish="satin black, 12 drop-shaped hollows",
    refs=[("REARD", "12 hollows and rings"), ("SIDED", "drop shapes"), ("TOPD", "the same from above"), ("HERO", "black end")],
    build=["Turned cap, 12 hollows that begin as a point at the silver part."],
)

# ---- headshell, cartridge ------------------------------------------------------------------------------------------------
slot = lambda x, y0, y1, r, n=6: [
    [r2(x + r * math.cos(math.pi * i / n)), r2(y1 - r + r * math.sin(math.pi * i / n))] for i in range(n + 1)
] + [[r2(x - r * math.cos(math.pi * i / n)), r2(y0 + r - r * math.sin(math.pi * i / n))] for i in range(n + 1)]
HO = [
    [-6.9, -6.7],
    [-7.32, 7.54],
    [-7.65, 22.0],
    [-8.4, 22.9],
    [-9.7, 23.5],
    [-10.3, 24.4],
    [-10.68, 42.49],
    [-10.3, 43.3],
    [-9.38, 43.7],
    [-5, 44.25],
    [-0.93, 44.52],
    [3.5, 44.4],
    [7.42, 44.03],
    [9.3, 43.5],
    [9.81, 42.7],
    [10.0, 29.74],
    [9.76, 24.4],
    [9.2, 23.7],
    [8.15, 23.3],
    [7.35, 21.9],
    [7.2, 20.0],
    [7.3, 5],
    [7.1, -6.7],
]
LIFT = [
    [6.9, 13.0],
    [9, 14.0],
    [14, 15.4],
    [19, 16.4],
    [23.6, 16.8],
    [27.4, 16.6],
    [28.2, 13.7],
    [26.6, 13.7],
    [25.5, 14.9],
    [21.6, 14.9],
    [17.0, 13.5],
    [12, 11.4],
    [9.6, 9.7],
    [8.6, 8.8],
    [6.9, 8.6],
]
P.part(
    "headshell",
    "Headshell AT-HS1",
    "other",
    dict(w=tv(20.7), d=tv(51.3, "from the lock ring side to the front edge"), h=sv(13.1, "from 118.0 to 131.1")),
    dims=dict(
        plate_h=sv(4.5),
        front_edge_h=drw(2.6, "SHELLD", "front edge", 0.3),
        rear_w=tv(14.6),
        hole_dia_1=tv(7.3),
        hole_dia_2=tv(6.8),
        hole_dia_3=tv(6.4),
        screw_hole_v=hv(26.2, "small threaded hole, from the rear hole", 0.5),
        screw_hole_dia=photo(2.6, "HS1", "M3 thread, bevel 4.0", 0.4),
        hole_pitch=tv(9.3),
        slot_w=tv(4.5),
        slot_through_w=tv(2.65),
        slot_len=tv(12.4),
        screw_pitch=tv(12.71),
        lift_reach=tv(28.1, "from the middle line"),
        lift_w=tv(3.0),
    ),
    profile=dict(
        kind="solids",
        base="118.0 above the desk; the point is the middle of the rear hole",
        solids=[
            dict(xy=HO, h=13.1),
            dict(
                side=[[-3.1, -1], [-3.1, 0], [-0.9, 2.4], [2.1, 5.0], [6.2, 7.0], [12.3, 8.5], [50, 8.5], [50, -1]],
                w=40,
                cut=True,
            ),
            dict(side=[[29.3, 13.1], [46, 10.7], [46, 20], [29.3, 20]], w=40, cut=True),
            dict(box=[11.6, 26.0, 14], r=1, at=[-0.1, 8.4, -2.6], cut=True),
        ]
        + [dict(cyl=[a, 8], at=[-0.1, b, 9], cut=True) for a, b in ((7.3, 0), (6.8, 9.5), (6.4, 18.3), (2.6, 26.2))]
        + [dict(rz=[[0, 0], [1.3, 0], [2.0, 0.8], [2.0, 3], [0, 3]], at=[-0.1, 26.2, 12.2], cut=True)]
        + [dict(xy=slot(x, 27.95, 38.45, 1.33), h=9, at=[0, 0, 7], cut=True) for x in (-6.7, 6.03)]
        + [dict(xy=slot(x, 27.05, 39.35, 2.25), h=6, at=[0, 0, 10.0], cut=True) for x in (-6.7, 6.03)]
        + [
            dict(
                pts=LIFT,
                d=5,
                at=[0, 18.4, 0],
                within=dict(
                    xy=[
                        [6.8, 20.6],
                        [9.5, 19.95],
                        [27.3, 19.5],
                        [28.4, 18.9],
                        [28.4, 18.2],
                        [27.6, 17.7],
                        [9.5, 16.9],
                        [6.8, 16.2],
                    ],
                    h=30,
                    at=[0, 0, -1],
                ),
            ),
            dict(cyl=[11.8, 1.7], at=[-0.1, -6.8, 7.1], axis=[0, -1, 0]),
            dict(cyl=[8.3, 2.2], at=[-0.1, -8.2, 7.1], axis=[0, -1, 0], colour="#d9dadb", metal=True),
        ],
        c="drw",
        src="TOPD+SIDED+SHELLD",
        tol=0.3,
    ),
    look=dict(type="headshell"),
    material="aluminium die-cast",
    colour="#c9cbcd",
    finish="satin silver, soft edges",
    detail=[
        "Flat top that slopes down over the front third; wider front plate with two slots, narrow neck with three large holes and one small screw hole behind the slots.",
        "The neck is a channel open below; its two side walls curve down to the rear.",
        "The finger lift leaves the neck at the right, rises 3.6 mm and hooks down at its end.",
        "The maker's sign and name are engraved across the front: leave them blank.",
    ],
    motion=dict(kind="adjust", axis="arm", travel_mm=pub(8, "SPEC", "overhang +-4")),
    refs=[
        ("TOPD", "outline, holes and slots"),
        ("SHELLD", "side view"),
        ("SIDED", "height and lift"),
        ("HERO", "finish and holes"),
        ("HS1", "spare shell alone"),
        ("SHELLCU", "close up"),
    ],
    build=["Outline pulled up, then the cuts of the profile.", "Bevel every edge by 0.4."],
)
P.spare(
    "headshell",
    "AT-HS1",
    "https://avlgear.com/products/audio-technica-at-hs1-1-2-inch-4-pin-universal-headshell",
    "https://avlgear.com/products/audio-technica-at-hs1-1-2-inch-4-pin-universal-headshell",
    "shell, screws, wires and plug",
)
P.part(
    "shell_screw",
    "Cartridge screw with nut",
    "screw",
    dict(dia=tv(3.95), h=fv(13.0, "from the thread end at 117.2 to the head at 130.2")),
    dims=dict(slot_w=tv(0.7), thread_dia=est(2.5, "M2.5, the standard for cartridges", 0.1), nut_z=fv(117.9), nut_dia=fv(4.2)),
    profile=dict(
        kind="solids",
        base="lower end of the thread",
        solids=[
            dict(cyl=[2.5, 11.4], bevel=0.2),
            dict(cyl=[3.95, 1.9], at=[0, 0, 11.1], bevel=0.3),
            dict(box=[0.7, 6, 2], at=[0, 0, 12.2], cut=True),
            dict(cyl=[4.2, 1.9], at=[0, 0, 0.7]),
        ],
        c="drw",
        src="TOPD+FRONTD",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel or aluminium",
    colour="#d5d6d8",
    finish="bright",
    refs=[
        ("TOPD", "heads with a slot"),
        ("FRONTD", "nut and thread below"),
        ("HS1", "both screws"),
        ("HERO", "heads in their slots"),
    ],
    build=["Slotted head, thread and nut."],
)
z0 = 110.0
NOSE = [
    [-5.5, -14],
    [5.5, -14],
    [5.5, 8.5],
    [3.7, 13.3],
    [-3.7, 13.3],
    [-5.5, 8.5],
]  # narrower toward the front: 7.4 at the tip in the rear view
CAR = [
    [-13.6, 4.6],
    [1.0, 3.9],
    [2.0, 6.4],
    [7.6, 7.2],
    [13.0, 9.9],
    [12.2, 11.2],
    [6.0, 14.6],
    [5.2, 16.5],
    [-9.3, 16.5],
    [-12.5, 6.6],
    [-13.6, 6.0],
]
P.part(
    "cartridge",
    "Cartridge body AT-XP5",
    "other",
    dict(
        w=est(17.0, "usual width over the two ears; ears seen from the front 16.6", 0.8),
        d=sv(27.0),
        h=sv(12.6, "from 113.9 to 126.5"),
    ),
    dims=dict(body_w=hv(11.0, tol=1.2), ear_w=fv(6.6, tol=0.5), ear_z=fv(120.0, "lower face of the ears"), pins=4),
    profile=dict(
        kind="solids",
        base="110.0 above the desk; the point is the middle between the two screws, y toward the front",
        solids=[
            dict(side=CAR, w=11.0, within=dict(xy=NOSE, h=30, at=[0, 0, -2])),
            dict(box=[16.8, 6.4, 6.6], r=0.8, at=[0, 0.2, 9.9]),
            dict(side=[[-9.4, 9.0], [-9.4, 14.5], [-10.6, 14.5], [-12.2, 9.0]], w=9.0, colour="#0a0a0a"),
        ],
        c="drw",
        src="SIDED+FRONTD+SHELLD",
        tol=0.6,
    ),
    look=dict(type="cartridge"),
    material="plastic",
    colour="#161718",
    finish="satin black, sloping front",
    refs=[("SHELLD", "side view"), ("SIDED", "side view in place"), ("FRONTD", "half front view"), ("HERO", "black body")],
    build=["Side outline 11 wide, two ears for the screws.", "The sign on the sloping front is the maker's: leave it blank."],
    unknown=["exact width of the lower body"],
)
STY = [[0.8, 1.6], [11.6, 1.1], [13.1, 8.0], [13.2, 9.8], [7.6, 7.2], [2.0, 6.4], [1.0, 3.9]]
P.part(
    "stylus",
    "Stylus",
    "other",
    dict(w=hv(10.6, tol=1.2), d=sv(12.4), h=sv(9.8, "from the needle at 110.0 to 119.8")),
    dims=dict(needle_z=sv(110.0, tol=0.4), needle_v=sv(41.1, "from the rear hole of the shell", 0.5), front_w=fv(8.0, tol=1)),
    profile=dict(
        kind="solids",
        base="tip of the needle, 110.0 above the desk; the point is the middle between the two screws, y toward the front",
        solids=[
            dict(side=STY, w=10.6, within=dict(xy=NOSE, h=30, at=[0, 0, -2])),
            dict(path=[[0, 5.5, 2.2], [0, 9.0, 0.6]], dia=0.7, colour="#c9cacc", metal=True),
            dict(rz=[[0, 0], [0.12, 0.15], [0.3, 0.6], [0.3, 0.9], [0, 0.9]], at=[0, 8.8, 0], colour="#eeeeee"),
        ],
        c="drw",
        src="SIDED",
        tol=0.6,
    ),
    look=dict(type="stylus"),
    material="clear red plastic",
    colour="#b01217",
    finish="gloss, see-through red",
    refs=[("HERO", "red block with a light spot"), ("SIDED", "outline and needle"), ("SHELLD", "side view")],
    build=["Red clear block with bevelled front corners, thin tube and needle below."],
    unknown=["inner shape"],
)
WI = lambda x, z: [
    [x, -12.6, z],
    [x, -17.5, z + 0.2],
    [r2(x * 0.9), -20.5, z + 2.4],
    [r2(x * 0.7), -23.5, 14.6],
    [r2(x * 0.6), -29, 15.8],
    [r2(x * 0.4), -36, 14.6],
]
P.part(
    "lead_wires",
    "Four lead wires with clips",
    "cable",
    dict(dia=photo(1.3, "HS1", "scaled on the holes", 0.2), h=sv(9.0, "from the lower clips up into the shell")),
    dims=dict(clip_dia=sv(1.7), clip_len=sv(7.0), clip_z_low=sv(118.0), clip_z_high=sv(122.4)),
    profile=dict(
        kind="solids",
        base="as the cartridge",
        solids=[
            q
            for a, b, c in ((-2.3, 12.4, "#e6e6e4"), (2.3, 12.4, "#c4262a"), (-2.3, 8.0, "#2456a8"), (2.3, 8.0, "#2f9a45"))
            for q in (
                dict(cyl=[1.7, 6.0], at=[a, -11.4, b], axis=[0, -1, 0], colour="#c9cacc", metal=True),
                dict(path=WI(a, b), dia=1.3, colour=c),
            )
        ],
        c="drw",
        src="SIDED",
        tol=1,
    ),
    look=dict(type="cable"),
    material="thin stranded wire, metal clips",
    colour="#c4262a",
    finish="satin",
    detail=[
        "Red and green show through the holes from above, blue at the side; which pin has which colour follows the usual order (est)."
    ],
    refs=[("SIDED", "four clips and wires"), ("HS1", "colours"), ("HERO", "green, red and blue")],
    build=["Four tubes from the clips into the shell."],
)

# ---- rest, clamp, lifter -------------------------------------------------------------------------------------------------
P.part(
    "rest_foot",
    "Foot of the arm rest",
    "other",
    dict(dia=fv(10.0), h=fv(8.0, "from 101.0 to 109.0")),
    dims=dict(web_w=est(8.0, "joins the base plate under the arm", 2)),
    profile=dict(
        kind="solids",
        base="101.0 above the desk",
        solids=[
            dict(rz=[[0, 1.5], [4.95, 1.5], [4.95, 7.2], [4.4, 8.0], [0, 8.0]]),
            dict(box=[7.0, 20.0, 3.0], r=1, at=[0, -10.0, 0]),
        ],
        c="drw",
        src="FRONTD+TOPD",
        tol=0.5,
    ),
    look=dict(type="arm_rest"),
    material="die-cast metal",
    colour="#a4a6a9",
    finish="satin silver paint",
    refs=[("FRONTD", "round foot"), ("SIDED", "the same"), ("HERO", "silver foot in front of the plate")],
    build=["Round foot with a web back to the base plate."],
    unknown=["shape of the web"],
)
CR = [
    [-3.4, 0],
    [3.4, 0],
    [3.6, 3.0],
    [5.6, 7.5],
    [7.6, 11.0],
    [8.4, 14.0],
    [8.4, 23.2],
    [7.8, 24.0],
    [5.4, 24.0],
    [4.8, 23.2],
    [4.8, 15.5],
    [4.2, 12.6],
    [2.6, 11.1],
    [0, 10.6],
    [-2.6, 11.1],
    [-4.4, 12.6],
    [-5.4, 15.0],
    [-7.2, 15.0],
    [-7.2, 11.5],
    [-5.2, 7.0],
    [-3.3, 3.0],
]
P.part(
    "arm_rest",
    "Arm rest",
    "other",
    dict(w=tv(15.6, tol=1), d=sv(3.6), h=sv(24.0, "from 109.0 to 133.0")),
    dims=dict(post_dia=hv(6.6, tol=0.7)),
    profile=dict(
        kind="solids",
        base="109.0 above the desk",
        solids=[
            dict(rz=[[0, 0], [3.45, 0], [3.1, 1.0], [2.6, 7.0], [0, 7.0]]),
            dict(pts=[[a, b] for a, b in CR], d=3.6, round=0.4),
        ],
        c="photo",
        src="HERO+SIDED",
        tol=1,
    ),
    look=dict(type="arm_rest"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    detail=["A fork with one tall pointed side; the arm lies in it."],
    refs=[("SIDED", "plate seen edge-on"), ("TOPD", "place and slant"), ("HERO", "black fork")],
    build=["Fork from the outline on a short post."],
    unknown=["exact outline: no straight picture of it"],
)
CLR = [[r2(8.0 * cosd(a)), r2(8.3 * sind(a))] for a in range(-120, 121, 12)] + [
    [r2(4.2 * cosd(a)), r2(4.1 * sind(a))] for a in range(120, -121, -12)
]
P.part(
    "arm_clamp",
    "Arm clamp",
    "other",
    dict(w=hv(12.0, tol=1.5), d=sv(3.4), h=hv(16.6, tol=1.5)),
    profile=dict(
        kind="solids", base="middle of the open ring", solids=[dict(pts=CLR, d=3.4, round=0.4)], c="photo", src="HERO", tol=1.5
    ),
    look=dict(type="arm_clamp"),
    material="plastic",
    colour="#101011",
    finish="satin black",
    detail=["An open ring that swings over the tube; in every picture it hangs open at the right."],
    motion=dict(kind="swing", axis="arm", range_deg=est(120, "from open to closed", 40)),
    refs=[("HERO", "open ring beside the tube"), ("ARMCU2", "open ring from above"), ("ACC", "named arm rest with clamp")],
    build=["Open ring, edges rounded."],
    unknown=["hinge"],
)
P.spare(
    "arm_rest",
    "701-ST150-2795",
    "https://www.fullcompass.com/prod/546003-audio-technica-701-st150-2795-at-lp1240-usb-replacement-tone-arm-rest",
    "https://www.fullcompass.com/prod/546003-audio-technica-701-st150-2795-at-lp1240-usb-replacement-tone-arm-rest",
    "the arm rest as a spare",
)
A2, A3 = 204.3, 279.4
BAR = lambda ro, ri, a0=A2, a1=A3, n=18: [
    [r2(r * sind(a0 + (a1 - a0) * (k if r == ro else n - k) / n)), r2(-r * cosd(a0 + (a1 - a0) * (k if r == ro else n - k) / n))]
    for r in (ro, ri)
    for k in range(n + 1)
]
P.part(
    "lifter_bar",
    "Arm lifter bar",
    "other",
    dict(w=tv(4.52), d=tv(41.0, "length along the curve"), h=sv(4.5, "from 113.0 to 117.4")),
    dims=dict(radius=tv(31.8), from_deg=tv(A2, "from the rear edge, clockwise", 2), to_deg=tv(A3, tol=2)),
    profile=dict(
        kind="solids",
        base="113.0 above the desk; the point is the pivot",
        solids=[dict(xy=BAR(34.05, 29.53), h=4.0, round=0.5), dict(xy=BAR(33.04, 30.54, A2 + 2, A3 - 2), h=4.5)]
        + [dict(cyl=[4.52, 4.0], at=[r2(31.8 * sind(a)), r2(-31.8 * cosd(a)), 0]) for a in (A2, A3)],
        c="drw",
        src="TOPD+SIDED",
        tol=0.5,
    ),
    look=dict(type="arm_lift"),
    material="plastic with a rubber strip",
    colour="#111112",
    finish="matt black",
    motion=dict(kind="lift", axis="z", travel_mm=est(8, "usual arm lifter", 3)),
    refs=[("TOPD", "curved bar"), ("SIDED", "height of its end"), ("ARMCU", "black curved bar"), ("HERO", "the same")],
    build=["Curved bar with round ends, thin rubber strip on top."],
)
P.part(
    "lifter_post",
    "Arm lifter post",
    "other",
    dict(dia=tv(9.5), h=rv(8.0, "from 101.0 to 109.0")),
    dims=dict(ring_dia=tv(8.2), hex_w=tv(5.6), pin_dia=tv(3.2)),
    profile=dict(
        kind="solids",
        base="101.0 above the desk",
        solids=[
            dict(cyl=[9.5, 6.2], bevel=0.5),
            dict(cyl=[6.6, 8.0]),
            dict(
                path=[[0, 0, 5], [0, 0, 9.5], [-1.2, -1.0, 11.6], [-4.0, -3.0, 13.2], [-7.6, -4.0, 14.0]],
                dia=3.2,
                colour="#c2c4c6",
                metal=True,
            ),
        ],
        c="drw",
        src="TOPD",
        tol=0.6,
    ),
    look=dict(type="arm_lift"),
    material="metal",
    colour="#a4a6a9",
    finish="satin silver",
    refs=[("TOPD", "circles and hexagon"), ("ARMCU", "silver hook that carries the bar"), ("HERO", "the same")],
    build=["Round post, bent rod up to the bar."],
    unknown=["exact bend of the rod"],
)
P.part(
    "lifter_lever",
    "Arm lifter lever",
    "lever",
    dict(w=sv(6.0), d=tv(36.0), h=fv(20.0, "from 100.0 to 120.0")),
    dims=dict(rod_dia=fv(3.0), ball_dia=fv(6.0, "front and side view; the top view gives 5.1", 0.6)),
    profile=dict(
        kind="solids",
        base="100.0 above the desk; the point is the slit",
        solids=[dict(path=[[0, 0, 1.0], [0.1, 4.0, 2.5], [8.8, 28.0, 16.0]], dia=3.0), dict(ball=6.0, at=[9.7, 30.1, 13.9])],
        c="drw",
        src="TOPD+FRONTD+SIDED",
        tol=0.4,
    ),
    look=dict(type="cue_lever"),
    material="metal",
    colour="#cfd0d2",
    finish="polished",
    motion=dict(kind="swing", axis="x", range_deg=est(60, "usual lifter", 20)),
    refs=[
        ("TOPD", "lever and ball"),
        ("SIDED", "slope"),
        ("FRONTD", "the same"),
        ("HERO", "polished ball"),
        ("ARMCU", "lever in its slit"),
    ],
    build=["Rod with a ball."],
)

# ---- loose pieces --------------------------------------------------------------------------------------------------------
lid = lambda v, how=None, tol=0.5: drw(v, "LIDD", how, tol)
LO = [
    [0, 81.0],
    [0.1, 82.6],
    [0.6, 84.2],
    [1.5, 85.6],
    [2.6, 86.8],
    [4.1, 87.9],
    [5.7, 88.8],
    [6.1, 93.4],
    [6.7, 101.7],
    [7.5, 112.3],
    [8.4, 123.5],
    [9.1, 133.6],
    [9.4, 141.0],
    [10.2, 145.8],
    [12.0, 149.6],
    [14.9, 152.5],
    [18.5, 154.6],
    [23.1, 155.8],
    [28.5, 156.5],
    [53.7, 157.9],
    [84.2, 159.3],
    [119.2, 160.7],
    [158.0, 161.9],
    [178.0, 162.9],
]
LI = [[a + 2.6, b - (2.4 if b > 150 else 0)] for a, b in LO]
P.part(
    "dust_cover",
    "Dust cover",
    "other",
    dict(
        w=lid(456.8),
        d=est(360.2, "as far over the edge at the front and rear as at the sides (3.4)", 2),
        h=lid(82.1, "from 81.0 to 163.06"),
    ),
    dims=dict(
        rim_z=lid(81.0),
        step_z=lid(88.8),
        corner_r=est(43.9, "corner of the case plus 3.4", 2),
        wall=est(2.6, "usual acrylic cover", 0.6),
        published_top=pub(166.5, "SPEC", "3.4 more than drawn; the solved picture of the closed cover agrees with the drawing"),
    ),
    profile=dict(
        kind="solids",
        base="its rim, 81.0 above the desk",
        solids=[
            dict(inset=[[a, r2(b - 81.0)] for a, b in LO], w=456.8, d=360.2, r=43.9),
            dict(inset=[[LI[0][0], -1]] + [[r2(a), r2(b - 81.0)] for a, b in LI if a < 178], w=456.8, d=360.2, r=43.9, cut=True),
        ],
        c="drw",
        src="LIDD",
        tol=1,
    ),
    look=dict(type="other"),
    material="clear acrylic, smoke tint",
    colour="#4a4a52",
    finish="clear, dark smoke grey",
    detail=[
        "No hinges: it is lifted off (manual p.8).",
        "Its rim hangs over the soft edge of the case all round; the walls lean in and the top is slightly domed.",
        "A light sign near the rear in the middle: maker mark, stays blank.",
    ],
    refs=[("LIDD", "front view"), ("COVER", "in place"), ("LIDSP", "spare cover alone"), ("GLOSSC", "on the gloss unit")],
    build=["Hollow shell with 2.6 mm walls from both profiles."],
    unknown=["exact depth"],
)
P.spare(
    "dust_cover",
    "705-LP240-1450",
    "https://avlgear.com/products/audio-technica-replacement-dust-cover-for-at-lp1240-usb-turntables",
    "https://avlgear.com/products/audio-technica-replacement-dust-cover-for-at-lp1240-usb-turntables",
    "the cover alone",
)

# ---- placement: case -----------------------------------------------------------------------------------------------------
P.place("case", "body", MX, MY, fv(70.45))
P.place("top_cover", "cover", MX, MY, H - 3.0)
P.place("lower_case", "lower", MX, MY, fv(15.5), parent="body")
for n, (a, b) in zip(("rl", "rr", "fl", "fr"), FEET):
    P.place("foot_pad", f"foot_{n}.pad", a, b, rv(0.0), parent=f"foot_{n}")
    P.place("foot", f"foot_{n}", a, b, rv(1.5), parent="lower")
    P.place("foot_neck", f"foot_{n}.neck", a, b, rv(13.7), parent=f"foot_{n}")
ry = lambda d=0.0: est(RECESS - 1.4 + d, "depth of the bay is an estimate", 8)
P.place(
    "ac_panel",
    "rear.ac_panel",
    rv(146.4),
    est(RECESS + 0.1, "depth of the bay is an estimate", 8),
    rv(45.875),
    face="rear",
    parent="lower",
)
P.place(
    "io_panel",
    "rear.io_panel",
    rv(292.8),
    est(RECESS + 0.1, "depth of the bay is an estimate", 8),
    rv(45.875),
    face="rear",
    parent="lower",
)
FY = RECESS - 1.4
P.put(
    "ac_inlet",
    "rear.ac_in",
    (rv(141.8), rv(45.9)),
    "rear",
    "Power inlet",
    face="rear",
    label="AC IN",
    face_y=FY,
    manual_ref="AC input",
)
P.put(
    "rca",
    "rear.phono_out_r",
    (rv(330.52), rv(47.86)),
    "rear",
    "RCA output R",
    face="rear",
    label="R",
    group_label="PHONO OUT",
    face_y=FY,
    manual_ref="RCA output",
)
P.put(
    "rca",
    "rear.phono_out_l",
    (rv(316.52), rv(47.86)),
    "rear",
    "RCA output L",
    face="rear",
    label="L",
    group_label="PHONO OUT",
    face_y=FY,
    manual_ref="RCA output",
)
P.put(
    "gnd_screw",
    "rear.gnd",
    (rv(291.5), rv(47.7)),
    "rear",
    "GND screw",
    face="rear",
    label="GND",
    face_y=FY,
    manual_ref="ground terminal",
)
P.put(
    "phono_switch",
    "rear.phono_line",
    (rv(281.0, tol=0.5), rv(43.8)),
    "rear",
    "PHONO/LINE switch",
    face="rear",
    label="PHONO LINE",
    face_y=FY,
    manual_ref="pre-amplifier selector switch",
)
P.put("usb_b", "rear.usb", (rv(255.2), rv(46.8)), "rear", "USB", face="rear", label="USB", face_y=FY, manual_ref="USB output")
for i, (a, b) in enumerate(((121.8, 45.9), (161.8, 45.9), (323.52, 54.85), (242.53, 45.36))):
    P.place(
        "panel_screw",
        f"rear.screw_{i + 1}",
        rv(a),
        ry(),
        rv(b),
        face="rear",
        parent="rear.ac_panel" if i < 2 else "rear.io_panel",
    )

# ---- placement: deck -----------------------------------------------------------------------------------------------------
P.place("platter_skirt", "deck.platter_skirt", CX, CY, H)
P.put(
    "platter",
    "deck.platter",
    (CX, CY),
    "deck",
    "Platter",
    z_base=PB,
    rim=dict(
        bottom_r=165.6,
        bottom_h=2.84,
        lip_r=166.2,
        cone_bottom_h=6.31,
        cone_top_r=151.8,
        cone_top_h=16.69,
        chamfer_top_r=149.5,
        top_h=19.28,
    ),
    strobe=dict(
        rows=[dict(r_top_view=r, count=n, dot_mm=b, first_deg=ph, reads=t) for r, n, ph, b, _, t in ROWS],
        rise_mm=0.55,
        lit="blue beside the power knob",
    ),
    slipmat=dict(dia=295.4, top_h=21.78, thickness=2.5, color="#232426"),
    manual_ref="platter",
)
P.place("slip_mat", "deck.slip_mat", CX, CY, rv(108.79), parent="deck.platter")
P.put("spindle", "deck.spindle", (CX, CY), "deck", "Centre spindle", z_base=111.29)
PWX, PWY = tv(27.23), tv(280.08)
P.put(
    "power_sleeve",
    "deck.power",
    (PWX, PWY),
    "deck",
    "POWER knob",
    face_dia=22.6,
    cap_dia=24.4,
    legend="OFF to ON arc and POWER on the knob",
    manual_ref="power switch",
)
P.place("power_cap", "deck.power.cap", PWX, PWY, H, parent="deck.power")
P.put(
    "strobe_window",
    "deck.strobe_light",
    (hv(round(27.23 + WC[0], 2)), hv(round(280.08 + WC[1], 2))),
    "deck",
    "Strobe light",
    z_base=95.51,
    arc=dict(centre=[27.23, 280.08], r=14.3, from_deg=A0, to_deg=A1),
    manual_ref="strobe light",
)
for n, a, b in (("", 33.74, 323.64), ("_rear", 33.74, 29.23)):
    P.place("start_cap_ring", f"deck.start_ring{n}", tv(a), tv(b), H - 1.5)
    P.put(
        "start_cap",
        f"deck.start_stop{n}",
        (tv(a), tv(b)),
        "deck",
        "START/STOP" + (" at the rear, for use turned by 90 degrees" if n else ""),
        cap_text="START / STOP",
        hole_dia=31.75,
        bezel_dia=34.7,
        rotation_deg=90 if n else 0,
        manual_ref="START/STOP buttons",
    )
KEYS = [
    ("speed_33", "33", 66.78, 331.65, "deck"),
    ("speed_45", "45", 88.81, 331.65, "deck"),
    ("reverse", "REVERSE", 349.17, 331.65, "deck"),
    ("pitch_10", "-/+10", 379.21, 331.65, "pitch"),
    ("pitch_20", "-/+20", 409.25, 331.65, "pitch"),
    ("quartz", "QUARTZ", 388.22, 272.07, "pitch"),
]
for i, t, a, b, g in KEYS:
    P.place("key_ring", f"{g}.{i}.ring", tv(a), tv(b), H - 1.5)
    P.put(
        "key",
        f"{g}.{i}",
        (tv(a), tv(b)),
        g,
        (
            t
            if g == "deck" and not t[0].isdigit()
            else {"33": "Speed 33", "45": "Speed 45", "QUARTZ": "QUARTZ lock"}.get(t, "Pitch range " + t)
        ),
        legend=t,
        legend_light="#2a7fd0",
        manual_ref={"33": "speed", "45": "speed"}.get(t, t),
        **(dict(group_label="78") if t in ("33", "45") else dict(group_label="PITCH -/+50") if "/" in t else {}),
    )
for i, t, a in (("start_time", "START", 304.11), ("brake_time", "BRAKE", 324.14)):
    P.put("time_knob", f"deck.{i}", (tv(a), tv(331.65)), "deck", t + " time", label=t, legend="min to max", manual_ref=t)
P.put("target_light", "deck.target_light", (tv(259.57), tv(334.20)), "deck", "Target light", manual_ref="stylus target light")
P.place("ep_pin", "deck.ep_pin", tv(319.13), tv(36.24), H)
P.put("ep_adaptor", "deck.ep_adaptor", (tv(319.13), tv(36.24)), "deck", "45 rpm record adapter", manual_ref="45 RPM adapter")
P.place("pitch_slot", "pitch.slit", tv(418.265), tv(236.0), H - 3.0)
P.put(
    "pitch_cap",
    "pitch.fader",
    (tv(418.225), tv(235.9)),
    "pitch",
    "Pitch slider",
    label="PITCH",
    slot=dict(x=418.265, y0=180.94, y1=291.09, w=2.51),
    travel_mm=100.0,
    range="+-10, +-20 or +-50 %",
    orientation="vertical",
    manual_ref="pitch slider",
)
P.put(
    "zero_light",
    "pitch.zero_light",
    (tv(402.0), tv(236.0)),
    "pitch",
    "Zero light",
    z_base=H - 0.2,
    light_color="#3f6bff",
    manual_ref="pitch LED",
)

# ---- placement: tonearm --------------------------------------------------------------------------------------------------
on = lambda q, i, x, y, zz, **k: P.place(q, i, tv(r2(x)), tv(r2(y)), sv(zz), **k)
on("base_bezel", "tonearm.bezel", PX, PY, 88.51)
on("height_ring", "tonearm.height_ring.ring", PX, PY, 86.0)
on("arm_base", "tonearm.base", PX, PY, 97.0, parent="tonearm.height_ring.ring")
on("height_lock", "tonearm.height_lock.knob", 396.8, 78.65, 101.0, parent="tonearm.base")
on("antiskate_arm", "tonearm.anti_skating.arm", 417.62, 94.88, 101.0, parent="tonearm.base")
on("antiskate_dial", "tonearm.anti_skating.dial", 417.62, 94.88, 106.4, parent="tonearm.anti_skating.arm")
on("arm_bracket", "tonearm.bracket", PX, PY, 101.0, rot=round(YAW, 2), parent="tonearm.base")
on("gimbal", "tonearm.gimbal", PX, PY, 111.5, rot=round(YAW, 2), parent="tonearm.bracket")
on("pivot_screw", "tonearm.pivot_screw_top", PX, PY, 146.6, rot=95, parent="tonearm.bracket", face="top")
on("pivot_screw", "tonearm.pivot_screw_side", *gim(21.2), 125.4, axis=U, rot=10, parent="tonearm.gimbal")
x, y = arm(-18.0)
on("arm_body", "tonearm.body", x, y, AX, axis=V, parent="tonearm.gimbal")
on("arm_tube", "tonearm.tube", PX, PY, 125.1, parent="tonearm.body")
on("rear_shaft", "tonearm.rear_shaft", x, y, AX, axis=[-q for q in V], parent="tonearm.body")
x, y = arm(-23.4)
on("pressure_ring", "tonearm.pressure_ring", x, y, AX, axis=[-q for q in V], parent="tonearm.counterweight")
x, y = arm(-26.8)
on("counterweight", "tonearm.counterweight", x, y, AX, axis=[-q for q in V], parent="tonearm.rear_shaft")
x, y = arm(-45.6)
on("weight_cap", "tonearm.weight_cap", x, y, AX, axis=[-q for q in V], parent="tonearm.counterweight")
on("locking_nut", "tonearm.locking_nut.nut", *END, 125.1, axis=HS, parent="tonearm.tube")
on("headshell", "tonearm.headshell.shell", SX, SY, 118.0, rot=round(SHELL, 2), parent="tonearm.locking_nut.nut")
for n, u, b in (("l", -6.68, 32.5), ("r", 6.03, 32.33)):
    on("shell_screw", f"tonearm.shell_screw_{n}", *hs(u, b), 117.2, rot=0, parent="tonearm.headshell.shell", face="top")
for q in ("cartridge", "stylus", "lead_wires"):
    on(
        q,
        f"tonearm.{q}",
        *hs(-0.33, 32.4),
        z0,
        rot=round(SHELL, 2),
        parent="tonearm.headshell.shell" if q == "cartridge" else "tonearm.cartridge",
    )
on("rest_foot", "tonearm.rest_foot", 378.2, 144.8, 101.0, parent="tonearm.base")
on("arm_rest", "tonearm.arm_rest.rest", 377.5, 145.0, 109.0, rot=-9, parent="tonearm.rest_foot")
on("arm_clamp", "tonearm.arm_clamp.ring", 383.0, 140.6, 122.7, rot=-9, parent="tonearm.arm_rest.rest")
on("lifter_bar", "tonearm.arm_lifter.bar", PX, PY, 113.0, parent="tonearm.base")
on("lifter_post", "tonearm.arm_lifter.post", 361.3, 111.81, 101.0, parent="tonearm.base")
on("lifter_lever", "tonearm.lifter_lever.lever", 398.5, 110.5, 100.0, parent="tonearm.base")
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="TOPD", **k)
path = [[round(a + float(PX), 1), round(b + float(PY), 1)] for a, b, _ in TUBE]
G(
    "tonearm.arm",
    "Tone arm (S-shaped, static balance)",
    "tonearm",
    (PX, PY),
    ["tonearm.bezel", "tonearm.base", "tonearm.bracket", "tonearm.gimbal", "tonearm.body", "tonearm.tube", "tonearm.rear_shaft"],
    dia=97.9,
    h=57.7,
    tonearm=dict(
        kind="S-shaped, gimbal bearing, static balance, detachable headshell",
        pivot=dict(x=377.71, y=90.32),
        effective_length_mm=230,
        overhang_mm=15,
        pivot_to_spindle_mm=dict(measured=215.3, published_derived=215),
        rest_stylus=dict(x=339.5, y=312.7),
        pivot_to_stylus_line_deg=-9.75,
        headshell_axis_deg=-31.7,
        arm_axis_h_mm=35.9,
        top_h_mm=57.7,
        tube_dia_mm=9.7,
        tube_path_rest_xy=dict(points=[[377.7, 90.3]] + path),
        rear_stub=dict(dir_xy=[0.0864, -0.9963], length_mm=59.8, dia_mm=13.4),
        counterweight=dict(
            centre_behind_pivot_mm=43.3,
            dia_mm=28.9,
            length_mm=33.0,
            end_cap=dict(flutes=12),
            pressure_ring=dict(dia_mm=20.2, len_mm=3.4, scale="0 to 3.5 g"),
        ),
        gimbal_yoke=dict(len_mm=43.0, w_mm=5.4, bottom_h_mm=22.0, yaw_deg=round(YAW, 1), top_h_mm=57.3),
        turret=dict(dia_mm=31.5, h_mm=20.5),
        base_well=dict(dia_mm=97.9, depth_mm=0, rings_dia_mm=[97.9, 92.6, 81.2, 72.7, 31.5]),
        height_ring=dict(dia_mm=92.6, h_mm=10.0, scale="0 to 6 mm", range_mm=6),
        headshell=dict(
            root_xy=[SX, SY],
            plate_len_mm=51.3,
            plate_w_mm=20.7,
            plate_t_mm=4.5,
            nut_dia_mm=13.0,
            nut_len_mm=13.5,
            finger_lift_len_mm=21,
            color="#c9cbcd",
        ),
        arm_rest=dict(x=377.5, y=145.0, h_mm=43.5),
        arm_lift=dict(x=361.3, y=111.8, dia_mm=9.5, h_mm=27.9),
    ),
)
near = lambda q: (tv(round(q[0], 1)), tv(round(q[1], 1)))
G(
    "tonearm.balance_weight",
    "Balance weight",
    "counterweight",
    near(arm(-43)),
    ["tonearm.counterweight", "tonearm.weight_cap"],
    dia=28.9,
    h=50.4,
    part_of="tonearm.arm",
)
G(
    "tonearm.stylus_pressure",
    "Stylus pressure ring",
    "stylus_pressure_ring",
    near(arm(-25)),
    ["tonearm.pressure_ring"],
    dia=20.2,
    h=46.0,
    part_of="tonearm.arm",
)
G(
    "tonearm.headshell",
    "Headshell",
    "headshell",
    near(hs(0, 18.8)),
    [
        "tonearm.headshell.shell",
        "tonearm.shell_screw_l",
        "tonearm.shell_screw_r",
        "tonearm.cartridge",
        "tonearm.stylus",
        "tonearm.lead_wires",
    ],
    w=20.7,
    d=51.3,
    h=41.6,
    rotation_deg=-31.7,
    part_of="tonearm.arm",
)
G(
    "tonearm.locking_nut",
    "Headshell lock ring",
    "locking_nut",
    near(hs(0, -15.1)),
    ["tonearm.locking_nut.nut"],
    dia=14.0,
    h=42.6,
    part_of="tonearm.arm",
)
G(
    "tonearm.height_ring",
    "Arm height ring",
    "arm_height_ring",
    (PX, PY),
    ["tonearm.height_ring.ring"],
    dia=92.6,
    h=10.0,
    scale="0 to 6 mm",
)
G(
    "tonearm.height_lock",
    "Arm height lock",
    "tonearm_lock",
    (tv(396.8), tv(78.65)),
    ["tonearm.height_lock.knob"],
    dia=10.0,
    h=14.7,
    base_z=11.5,
)
G(
    "tonearm.anti_skating",
    "ANTI-SKATING dial",
    "tonearm_dial",
    (tv(417.62), tv(94.88)),
    ["tonearm.anti_skating.dial", "tonearm.anti_skating.arm"],
    dia=22.8,
    h=22.9,
    base_z=16.9,
    legend="ANTI-SKATING, 0 to 3",
)
G(
    "tonearm.lifter_lever",
    "Lifter lever",
    "cue_lever",
    (tv(398.5), tv(110.5)),
    ["tonearm.lifter_lever.lever"],
    tip=dict(x=408.2, y=140.7),
    w=6.0,
    d=36.0,
    h=30.5,
)
G(
    "tonearm.arm_lifter",
    "Arm lifter",
    "arm_lift",
    (tv(361.3), tv(111.8)),
    ["tonearm.arm_lifter.bar", "tonearm.arm_lifter.post"],
    dia=9.5,
    h=27.9,
    curve_r_mm=31.8,
)
G(
    "tonearm.arm_rest",
    "Arm rest",
    "arm_rest",
    (tv(377.5), tv(145.0)),
    ["tonearm.arm_rest.rest", "tonearm.rest_foot"],
    dia=10.0,
    h=43.5,
)
G(
    "tonearm.arm_clamper",
    "Arm clamp",
    "arm_clamp",
    (tv(383.0), tv(140.6)),
    ["tonearm.arm_clamp.ring"],
    w=12.0,
    d=3.4,
    h=41.5,
    part_of="tonearm.arm_rest",
)
P.place("dust_cover", "dust_cover", MX, MY, lid(81.0), shown=False)

# ---- printing ------------------------------------------------------------------------------------------------------------
GREY, INK, BLUE = "#a9a9a7", "#19191a", "#2a7fc4"


def say(t, x0, y0, x1, y1, src="TOPD", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", GREY), **k)


def line(pts, w, src="TOPD", **k):
    P.print(
        "printed_line",
        [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts) + 0.1, max(b for _, b in pts) + 0.1],
        src,
        points=pts,
        line_mm=w,
        color=k.pop("color", GREY),
        **k,
    )


say("START", 26.3, 320.4, 41.9, 322.8, on="deck.start_stop", level=3.31, color=INK)
line([[25.9, 323.64], [41.9, 323.64]], 0.3, on="deck.start_stop", level=3.32, color=INK)
say("STOP", 26.3, 324.9, 41.9, 327.3, on="deck.start_stop", level=3.31, color=INK)
P.print(
    "printed_text",
    [34.8, 21.1, 37.2, 37.1],
    "TOPD",
    text="START",
    size_mm=2.4,
    rotation_deg=90,
    color=INK,
    on="deck.start_stop_rear",
    level=3.31,
    note="reads from the rear toward the player, turned 90 degrees clockwise; the box is the one round the turned word",
)
line([[33.74, 20.9], [33.74, 37.1]], 0.3, on="deck.start_stop_rear", level=3.32, color=INK)
P.print(
    "printed_text",
    [30.2, 21.1, 32.6, 37.1],
    "TOPD",
    text="STOP",
    size_mm=2.4,
    rotation_deg=90,
    color=INK,
    on="deck.start_stop_rear",
    level=3.31,
)
for i, t, box, c in (
    ("deck.speed_33", "33", (63.86, 330.56, 69.88, 332.97), BLUE),
    ("deck.speed_45", "45", (85.87, 330.57, 91.9, 332.95), INK),
    ("deck.reverse", "REVERSE", (343.1, 330.45, 355.0, 332.85), INK),
    ("pitch.pitch_10", "-/+10", (374.38, 330.32, 384.02, 333.21), BLUE),
    ("pitch.pitch_20", "-/+20", (404.05, 330.32, 414.41, 333.21), INK),
    ("pitch.quartz", "QUARTZ", (382.1, 271.0, 394.3, 273.15), BLUE),
):
    say(t, *box, on=i, level=1.97, color=c, **(dict(note="lit blue in the picture") if c == BLUE else {}))
say("78", 76.55, 318.8, 79.2, 320.87)
for a, b in ((66.7, 75.6), (89.0, 80.1)):
    line([[a, 322.0], [a, 319.85], [b, 319.85]], 0.35)
say("PITCH -/+50", 387.4, 319.03, 401.01, 321.04)
for a, b in ((379.3, 386.4), (409.2, 402.1)):
    line([[a, 322.0], [a, 320.05], [b, 320.05]], 0.35)
P.brand([366.5, 296.5, 415.0, 305.0], "TOPD", "maker sign and name")
say(
    "AT-LP1240-USB Direct Drive Professional Turntable",
    366.32,
    307.48,
    414.7,
    309.45,
    note="model line; on the XP the same place, wording as in the drawing",
)
P.brand([62.0, 158.0, 140.0, 176.0], "HERO", "small maker sign and name on the slip mat, left of the spindle", level=21.78)
P.print(
    "printed_dots",
    [46.8, 293.2, 57.1, 303.6],
    "TOPD",
    points=[[56.2, 294.1], [53.4, 297.0], [47.7, 302.7]],
    dot_mm=1.65,
    color=GREY,
)
P.print("printed_dots", [49.3, 298.4, 51.9, 301.0], "TOPD", points=[[50.6, 299.7]], dot_mm=2.6, color=GREY, note="zero")
for t, a, b, w in (
    ("+7.2", 60.05, 297.9, 5.4),
    ("+3.3", 57.2, 300.75, 5.4),
    ("0", 52.4, 301.75, 1.5),
    ("-3.3", 51.2, 306.2, 4.8),
):
    P.print(
        "printed_text",
        [round(a - w / 2, 2), round(b - 0.95, 2), round(a + w / 2, 2), round(b + 0.95, 2)],
        "TOPD",
        text=t,
        size_mm=1.9,
        rotation_deg=45,
        color=GREY,
        note="turned 45 degrees clockwise round its middle",
    )
P.print("printed_text", [57.8, 303.7, 60.4, 305.6], "TOPD", text="%", size_mm=1.9, rotation_deg=-45, color=GREY)
line([[62.2, 299.6], [63.6, 301.1], [60.6, 304.1]], 0.3)
line([[53.4, 308.4], [54.8, 309.9], [57.9, 306.8]], 0.3)
say("START", 300.57, 321.08, 307.59, 323.18)
say("BRAKE", 320.4, 321.16, 327.79, 323.18)
for a in (0, 20.03):
    say("min", round(295.36 + a, 2), 338.82, round(300.28 + a, 2), 340.9)
    say("max", round(307.94 + a, 2), 339.3, round(313.54 + a, 2), 340.9)
    c = [round(304.11 + a, 2), 331.65]
    P.print(
        "printed_arc",
        [c[0] - 7.6, 324.05, c[0] + 7.6, 339.25],
        "TOPD",
        centre=c,
        r_outer=7.5,
        arcs=[
            dict(a0=a0, a1=a1, w0=0.25 + 0.1 * k, w1=0.35 + 0.1 * k)
            for k, (a0, a1) in enumerate(
                ((-140, -98), (-90, -62), (-54, -26), (-19, -2), (5, 22), (29, 46), (53, 70), (77, 94), (101, 118), (125, 140))
            )
        ],
        color=GREY,
        note="broken arc round the knob, open toward the player",
    )
for k in range(21):
    y = round(185.81 + 5.007 * k, 2)
    line([[405.73, y], [415.10, y]], 0.6)
for k in range(20):
    y = round(188.31 + 5.007 * k, 2)
    line([[406.45, y], [415.10, y]], 0.45)
for y, s in ((185.81, "-"), (285.95, "+")):
    P.print(
        "printed_arc",
        [399.5, y - 2.4, 404.4, y + 2.4],
        "TOPD",
        centre=[401.96, y],
        r_outer=2.36,
        arcs=[dict(a0=0, a1=360, w0=0.3, w1=0.3)],
        color=GREY,
    )
    line([[400.8, y], [403.1, y]], 0.45)
    if s == "+":
        line([[401.96, round(y - 1.15, 2)], [401.96, round(y + 1.15, 2)]], 0.45)
line([[397.6, 236.0], [388.1, 236.0], [388.1, 261.4]], 0.3, note="from the zero light to QUARTZ")
PW = (27.23, 280.08)
LV = 25.0


def turned_text(t, r, a0, a1, h, lv, c, src, **k):
    P.print(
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


turned_text("OFF", 8.7, -9, 24, 1.6, LV, PW, "TOPD")
turned_text("POWER", 8.4, 234, 295, 1.6, LV, PW, "TOPD")
turned_text("ON", 10.2, 171, 145, 1.6, LV, PW, "TOPD", reads="from outside")
line(
    [[round(27.23 + 9.8 * sind(a), 2), round(280.08 - 9.8 * cosd(a), 2)] for a in range(42, 134, 7)],
    0.3,
    level=LV,
    note="arc with an arrow head at each end and one tick in the middle, from OFF to ON",
)
line([[36.6, 279.3], [37.5, 279.2]], 0.3, level=LV)
PV = (377.71, 90.32)
rad = lambda r, a, c=PV: [round(c[0] + r * sind(a), 2), round(c[1] - r * cosd(a), 2)]
AK = (417.62, 94.88)
LD = 22.9


def tick(c, r0, r1, a, w, lv, src):
    b, e = rad(r0, a, c), rad(r1, a, c)
    P.print(
        "printed_line",
        [min(b[0], e[0]), min(b[1], e[1]), max(b[0], e[0]) + 0.1, max(b[1], e[1]) + 0.1],
        src,
        points=[b, e],
        line_mm=w,
        level=lv,
        color=GREY,
    )


# height scale on the flat ring: 28.4 degrees for each mm, half marks between; the ring turns, this is how it stands in the maker's picture
for k in range(13):
    a = 345.9 - 14.2 * k
    tick(PV, 36.6, 37.9 if k % 2 == 0 else 37.4, a, 0.3, 10.0, "HERO")
    if k % 2 == 0:
        turned_text(str(k // 2), 40.1, round(a + 1.5, 1), round(a - 1.5, 1), 1.8, 10.0, PV, "HERO", reads="from outside")
turned_text("mm", 40.1, 171.5, 166.0, 1.6, 10.0, PV, "HERO", reads="from outside")
turned_text("HEIGHT ADJ.", 39.8, 162.0, 143.0, 1.6, 10.0, PV, "HERO", reads="from outside")
# anti-skating dial, 0 at the pointer: 57.5 degrees for each unit, ten marks to a unit, from 0.4 to 3
turned_text("ANTI-SKATING", 7.5, 286, 410, 1.5, LD, AK, "HERO")
P.print("printed_dots", [409.3, 94.4, 410.3, 95.4], "HERO", points=[rad(7.9, 270, AK)], dot_mm=0.8, level=LD, color=GREY)
turned_text("0", 5.7, 275, 265, 1.5, LD, AK, "HERO", reads="upright at 270")
for k in range(4, 31):
    tick(AK, 7.3 if k % 5 == 0 else 7.9, 9.1, 240.5 - 5.75 * k, 0.22, LD, "HERO")
for k in (1, 2, 3):
    a = 240.5 - 57.5 * k
    turned_text(str(k), 5.7, round(a + 5, 1), round(a - 5, 1), 1.5, LD, AK, "HERO", reads="upright at 270")
rt = lambda t, x0, z0_, x1, z1, **k: P.print(
    "printed_text", [x0, z0_, x1, z1], "REARD", face="rear", text=t, size_mm=round(z1 - z0_, 2), color=GREY, **k
)
rt("AC IN", 110.95, 37.05, 120.2, 39.6)
P.print(
    "printed_icon",
    [121.3, 37.05, 123.99, 39.63],
    "REARD",
    face="rear",
    icon="triangle that points at the inlet",
    outline=[[121.4, 37.1], [121.4, 39.6], [123.95, 38.35]],
    color=GREY,
)
rt("R", 329.7, 38.79, 331.66, 41.32)
rt("L", 315.76, 38.79, 317.4, 41.32)
rt("PHONO OUT", 312.2, 35.4, 334.6, 37.95)
rt("GND", 287.62, 53.4, 295.47, 55.93)
rt("PHONO", 281.9, 35.3, 292.53, 37.39)
rt("LINE", 271.81, 35.3, 278.3, 37.39)
rt("USB", 251.46, 35.3, 258.64, 37.91)
for a in (278.9, 280.9):
    P.print(
        "printed_line",
        [a - 0.1, 38.2, a + 0.1, 41.4],
        "REARD",
        face="rear",
        points=[[a, 38.2], [a, 41.4]],
        line_mm=0.25,
        color=GREY,
    )

# ---- pictures and cameras ------------------------------------------------------------------------------------------------
for key, f in (("HERO", "hero"), ("COVER", "cover"), ("HERO2", "hero2"), ("GLOSS", "gloss"), ("GLOSSC", "glossc")):
    if os.path.exists(f"{P.raw}/work/cam-{f}.json"):
        P.camera_file(key, f"work/cam-{f}.json", key, None)
P.gaps = [
    "No picture of the underside, of the straight rear or of the inside could be opened: the depth of the two socket bays, the plan of the underside, its screws, vents and the rating label are estimates or missing. The rear is known only from the vector drawing of the manual.",
    "The maker's site and 25 shops, auction and forum sites refuse our tool (see blocked.json); no photos of a used unit were found.",
    "The published height of 166.5 with the cover is 3.4 more than the drawing of the closed cover (163.1); not explained.",
    "Depth of the key rings, of the ring round the arm base and of the hidden part of the height ring are estimates.",
    "Outline of the arm rest and its open clamp comes from one angled picture (+-1.5).",
    "The front and rear drawing show a post below the anti-skating arm that no photo shows.",
    "No service manual and no exploded view were found.",
]
P.gaps += [
    "The maker's pictures show the arm base turned up by about 5 mm and the feet turned in by 7.8 mm; the packet is built as the drawings show it (arm at its lowest, feet out).",
    "No straight picture of the left or right side was found; the right side is known from the vector drawing, the left side only from the angled pictures.",
    "No picture of the bottom was found.",
]
P.brief = dict(
    summary="Heavy matt black direct drive turntable with large round corners on four round corner blocks with bright feet, an S-shaped arm on a silver base, two START/STOP buttons, round silver keys and a blue strobe lamp in the power knob.",
    start_from="The PLX-500 packet for platter, arm order and file layout; nothing else is taken over: body, feet, knobs, keys, arm and headshell are different and are measured here.",
    new_shapes=[
        "Body: soft 5.8 mm edge, 40.5 mm corners, lower case that runs into four turned corner blocks.",
        "Height ring with 18 round hollows, silver base plate with a block and an arm that carries the anti-skating dial.",
        "C-shaped bracket that is wide at the leg and narrow at the boss; closed gimbal frame with a slotted screw at the side.",
        "Barrel-shaped weight with a black end and 12 drop-shaped hollows.",
        "Headshell AT-HS1 with three round holes, two slots and a hooked finger lift; black cartridge with a red stylus.",
        "Power knob with a stepped sleeve and a blue window.",
        "Target light on an RCA plug.",
        "Rear: two bays with upright panels.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above; REVERSE turns it the other way.",
    "33 and 45 pressed together give 78; -/+10 and -/+20 together give -/+50.",
    "START and BRAKE set 0.2 to 6 s.",
    "The arm turns about the gimbal; the ring round its base lifts it by up to 6 mm.",
    "The target light can be turned and pulled out.",
    "The cover has no hinge: it is lifted off.",
]
P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
